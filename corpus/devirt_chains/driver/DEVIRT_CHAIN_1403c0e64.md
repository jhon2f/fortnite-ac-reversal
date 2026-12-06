# Devirtualized pseudocode — chain driver_1403c0e64

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c0e64` |
| seed | `0x52b25ffbee9c696d` |
| insns_emulated | `2340` |
| expected_insns | `2197` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2099 |
| raw mem_writes | 2313 |
| stmts after lifting | 4412 |
| constant-only writes before fold | 2347 |
| constant-only writes after fold  | 2347 |
| byte-stores coalesced | 245 |
| stmts killed by DCE | 1825 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fee80
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v2894 + v2054)
    t2 = (v2941 ^ v2974)
    t3 = (v2994 * v2976)
    t4 = (v2996 + v2057)
    t5 = (v3150 + v2403)
    t6 = (v3361 ^ v2974)
    t7 = (v3429 ^ v2974)
    t8 = (v3497 ^ v2974)
    t9 = (v3565 ^ v2974)
   t10 = (v3633 ^ v2974)
   t11 = (v3701 ^ v2974)
   t12 = (v3769 ^ v2974)
   t13 = (v3837 ^ v2974)
   t14 = (v3905 ^ v2974)
   t15 = (v3973 ^ v2974)
   t16 = (v4041 ^ v2974)
   t17 = (v4109 ^ v2974)
   t18 = (v4351 ^ v2974)
   t19 = (v4423 ^ v2974)
   t20 = (v4522 - v4504)
   t21 = (v5208 ^ v2974)
   t22 = (v5220 - v5227)
   t23 = (v5235 - v5216)
   t24 = (v5251 + v5243)
   t25 = (v7284 - v7286)
   t26 = (v7286 + v7303)
   t27 = (v7317 - v7307)
   t28 = (v7276 + v7319)
   t29 = (v7303 + v7337)
   t30 = (v7288 - v7341)
   t31 = (v7416 - v7307)
   t32 = (v7307 + v7337)
   t33 = (v7420 - v7337)
   t34 = (v7428 + v7442)
   t35 = (v7430 - v7442)
   t36 = (v7349 - v7442)
   t37 = (v7526 - v7315)
   t38 = (v7528 - v7519)
   t39 = (v7544 + v7536)
   t40 = (v7564 + v7649)
   t41 = (v7672 + v2898)
   t42 = (v7699 + v7716)
   t43 = (v7802 ^ v7810)
   t44 = (v7819 * v7812)
   t45 = (v8090 * v7810)
   t46 = (v8113 * v2976)
   t47 = (v8121 + v8115)
   t48 = (v8150 + v8146)
   t49 = (v8182 * v8184)
   t50 = (v8186 - v8175)
   t51 = (v8190 + v8198)
   t52 = (v8210 + v8175)
   t53 = (v8184 - v8214)
   t54 = (v8222 + v8198)
   t55 = (v8247 - v8214)
   t56 = (v8249 + v8240)
   t57 = (v8339 + v8331)
   t58 = (v8364 - v8351)
   t59 = (v8384 + v8351)
   t60 = (v8400 + v8392)
   t61 = (v8402 + v8380)
   t62 = (v10744 ^ v10740)
   t63 = (v10746 * v10740)
   t64 = (v10757 >> 0x3c)
   t65 = (v10766 >> 0x20)
   t66 = (v10768 >> (zext<64>(extract<7:0>(v10759)) & 0x3f))
   t67 = (v10775 ^ v10753)
   t68 = (v10782 * v10740)
   t69 = (v10795 ^ v10793)
   t70 = (v10797 * v10793)
   t71 = (v10808 >> 0x3c)
   t72 = (v10817 >> 0x20)
   t73 = (v10819 >> (zext<64>(extract<7:0>(v10810)) & 0x3f))
   t74 = (v10826 ^ v10804)
   t75 = (v10833 * v10793)
   t76 = (v10789 ^ v10840)
   t77 = (v10885 ^ v10878)
   t78 = concat(0x0, ((v10899 == 0) ? 0x1 : 0x0))
   t79 = (v10916 ^ v10914)
   t80 = (v10918 * v10914)
   t81 = (v10929 >> 0x3c)
   t82 = (v10938 >> 0x20)
   t83 = (v10940 >> (zext<64>(extract<7:0>(v10931)) & 0x3f))
   t84 = (v10947 ^ v10925)
   t85 = (v10954 * v10914)
   t86 = (v10961 ^ v10840)
   t87 = (v10972 ^ v10965)
   t88 = concat(0x0, ((v10986 == 0) ? 0x1 : 0x0))
   t89 = (v11003 ^ v11001)
   t90 = (v11005 * v11001)
   t91 = (v11016 >> 0x3c)
   t92 = (v11025 >> 0x20)
   t93 = (v11027 >> (zext<64>(extract<7:0>(v11018)) & 0x3f))
   t94 = (v11034 ^ v11012)
   t95 = (v11041 * v11001)
   t96 = (v11048 ^ v10840)
   t97 = (v11059 ^ v11052)
   t98 = concat(0x0, ((v11073 == 0) ? 0x1 : 0x0))
   t99 = (v10981 | v10894)
  t100 = (v11088 | v11068)
  t101 = concat(0x0, ((v11107 == 1) ? 0x1 : 0x0))
  t102 = (v10742 ^ v11113)
  t103 = (v11115 * v11113)
  t104 = (v11126 >> 0x3c)
  t105 = (v11135 >> 0x20)
  t106 = (v11137 >> (zext<64>(extract<7:0>(v11128)) & 0x3f))
  t107 = zext<?>(v11151)
  t108 = (v11144 ^ v11122)
  t109 = (v11170 * v11113)
  t110 = (v11177 ^ v10840)
  t111 = (v11207 - v11199)
  t112 = (v11217 + v11209)
  t113 = (v11219 * v11152)
  t114 = (v11227 + v11199)
  t115 = (v11245 ^ v11241)
  t116 = (v11247 * v11241)
  t117 = (v11258 >> 0x3c)
  t118 = (v11267 >> 0x20)
  t119 = (v11269 >> (zext<64>(extract<7:0>(v11260)) & 0x3f))
  t120 = (v11276 ^ v11254)
  t121 = (v11292 ^ v11290)
  t122 = (v11294 * v11290)
  t123 = (v11305 >> 0x3c)
  t124 = (v11314 >> 0x20)
  t125 = (v11316 >> (zext<64>(extract<7:0>(v11307)) & 0x3f))
  t126 = (v11283 * v11241)
  t127 = (v11323 ^ v11301)
  t128 = (v11334 * v11290)
  t129 = (v11341 ^ v11330)
  t130 = (v11354 ^ v11352)
  t131 = (v11356 * v11352)
  t132 = (v11367 >> 0x3c)
  t133 = (v11376 >> 0x20)
  t134 = (v11378 >> (zext<64>(extract<7:0>(v11369)) & 0x3f))
  t135 = (v11392 ^ v11345)
  t136 = (v11385 ^ v11363)
  t137 = (v11414 * v11352)
  t138 = (v11421 ^ v11330)
  t139 = (v11432 ^ v11425)
  t140 = (v11456 ^ v11454)
  t141 = (v11458 * v11454)
  t142 = (v11469 >> 0x3c)
  t143 = (v11478 >> 0x20)
  t144 = (v11480 >> (zext<64>(extract<7:0>(v11471)) & 0x3f))
  t145 = (v11487 ^ v11465)
  t146 = (v11494 * v11454)
  t147 = (v11501 ^ v11330)
  t148 = (v11512 ^ v11505)
  t149 = (v11569 - v11239)
  t150 = (v11598 | v11401)
  t151 = (v11600 | v11521)
  t152 = concat(0x0, ((v11619 == 1) ? 0x1 : 0x0))
  t153 = (v11625 ^ v11623)
  t154 = (v11627 * v11623)
  t155 = (v11638 >> 0x3c)
  t156 = (v11647 >> 0x20)
  t157 = (v11649 >> (zext<64>(extract<7:0>(v11640)) & 0x3f))
  t158 = zext<?>(v11663)
  t159 = (v11656 ^ v11634)
  t160 = (v11682 * v11623)
  t161 = (v11689 ^ v11330)
  t162 = (v11693 - v11239)
  t163 = (v11700 - v11594)
  t164 = (v11731 ^ v11727)
  t165 = (v11733 * v11727)
  t166 = (v11744 >> 0x3c)
  t167 = (v11753 >> 0x20)
  t168 = (v11755 >> (zext<64>(extract<7:0>(v11746)) & 0x3f))
  t169 = (v11769 + v11719)
  t170 = (v11762 ^ v11740)
  t171 = (v11779 * v11727)
  t172 = (v11792 ^ v11790)
  t173 = (v11794 * v11790)
  t174 = (v11805 >> 0x3c)
  t175 = (v11814 >> 0x20)
  t176 = (v11816 >> (zext<64>(extract<7:0>(v11807)) & 0x3f))
  t177 = (v11823 ^ v11801)
  t178 = (v11830 * v11790)
  t179 = (v11786 ^ v11837)
  t180 = (v11848 ^ v11841)
  t181 = (v11859 ^ v11857)
  t182 = (v11861 * v11857)
  t183 = (v11872 >> 0x3c)
  t184 = (v11881 >> 0x20)
  t185 = (v11883 >> (zext<64>(extract<7:0>(v11874)) & 0x3f))
  t186 = (v11890 ^ v11868)
  t187 = (v11897 * v11857)
  t188 = (v11904 ^ v11837)
  t189 = (v11915 ^ v11908)
  t190 = (v11771 * v11664)
  t191 = (v11594 + v11924)
  t192 = (v11941 + v11571)
  t193 = (v11951 - v11943)
  t194 = (v11917 | v11850)
  t195 = concat(extract<63:8>(v11850), ((v11983 == 1) ? 0x1 : 0x0))
  t196 = (v11989 ^ v11987)
  t197 = (v11991 * v11987)
  t198 = (v12002 >> 0x3c)
  t199 = (v12011 >> 0x20)
  t200 = (v12013 >> (zext<64>(extract<7:0>(v12004)) & 0x3f))
  t201 = concat(extract<63:8>(v11850), (((v11983 == 1) ? 0x1 : 0x0) & 0x1))
  t202 = (v12020 ^ v11998)
  t203 = (v12051 * v11987)
  t204 = (v12058 ^ v11837)
  t205 = concat(0x0, ((v12077 == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v12084)
  t207 = zext<?>(v12087)
  t208 = (v11729 ^ v12097)
  t209 = (v12099 * v12097)
  t210 = (v12110 >> 0x3c)
  t211 = (v12119 >> 0x20)
  t212 = (v12121 >> (zext<64>(extract<7:0>(v12112)) & 0x3f))
  t213 = (v12128 ^ v12106)
  t214 = (v12135 * v12097)
  t215 = (v12142 ^ v11837)
  t216 = (v12164 - v11239)
  t217 = (v12166 - v11594)
  t218 = (v12174 - v11924)
  t219 = (v12182 - v11974)
  t220 = (v12198 + v12190)
  t221 = (v11943 + v8763)
  t222 = (v12208 + v11974)
  t223 = (v12224 + v12216)
  t224 = (v12200 * v12095)
  t225 = (v12226 + v12234)
  t226 = (v12261 * v12263)
  t227 = (v12269 * v12265)
  t228 = (v12275 * v12265)
  t229 = (v12277 - v12263)
  t230 = (v12289 + v12297)
  t231 = (v12319 + v12297)
  t232 = (v12321 - v12315)
  t233 = (v12329 * v12337)
  t234 = (v12356 + v12297)
  t235 = (v12364 - v12315)
  t236 = (v12372 - v12339)
  t237 = (v12388 + v12380)
  t238 = (v12400 + v12297)
  t239 = (v12404 - v12315)
  t240 = (v12418 - v12339)
  t241 = (v12426 - v12414)
  t242 = (v12442 + v12434)
  t243 = (v12271 + v12263)
  t244 = (v12452 + v12315)
  t245 = (v12460 + v12339)
  t246 = (v12468 + v12414)
  t247 = (v12444 * v12238)
  t248 = (v12476 + v12486)
  t249 = (v12498 | v10901)
  t250 = (v12507 | v12500)
  t251 = (v12525 * v12527)
  t252 = (v12533 | v12313)
  t253 = (v12516 | v12535)
  t254 = (v12549 * v12527)
  t255 = (v12561 * v12553)
  t256 = (v12563 + v12529)
  t257 = (v12553 * v12523)
  t258 = (v12559 * v12557)
  t259 = (v12575 + v12579)
  t260 = zext<?>(v12591)
  t261 = (v12594 * v12592)
  t262 = (v12583 + v12592)
  t263 = (v12596 + v12583)
  t264 = (v12602 - v12610)
  t265 = (v12610 + v12567)
  t266 = (v12614 * v12484)
  t267 = (v12622 + v12630)
  t268 = (v12671 | v12412)
  t269 = (v12691 | v12259)
  t270 = (v12693 | v12484)
  t271 = (v12713 | v12673)
  t272 = (v12720 * v12663)
  t273 = (v12733 + v12727)
  t274 = (v12749 | v12484)
  t275 = (v12551 | v12751)
  t276 = (v12776 * v12758)
  t277 = (v12782 + v12778)
  t278 = (v12784 * v8987)
  t279 = (v12796 | v11434)
  t280 = (v12807 - v12805)
  t281 = (v12798 | v11394)
  t282 = concat(extract<63:8>(v12792), ((v12842 == 0) ? 0x1 : 0x0))
  t283 = concat(extract<63:8>(v12792), (((v12842 == 0) ? 0x1 : 0x0) & 0x7e))
  t284 = (v12928 * v12930)
  t285 = (v12949 - v12930)
  t286 = (v12959 * v12936)
  t287 = (v12951 + v12961)
  t288 = (v12975 * v12930)
  t289 = (v12977 + v12961)
  t290 = (v13031 * v13039)
  t291 = (v13041 + v13017)
  t292 = (v13053 | v12751)
  t293 = (v12973 * v12535)
  t294 = (v12981 - v13067)
  t295 = (v13082 * v12751)
  t296 = -(v13045)
  t297 = (v13113 * v12751)
  t298 = zext<?>(v13137)
  t299 = (v12751 | v13138)
  t300 = (v13140 * v12809)
  t301 = (v13147 + v9130)
  t302 = (v13060 * v13184)
  t303 = (v13198 + v13192)
  t304 = (v13259 * v12535)
  t305 = -(v13267)
  t306 = (v13279 + v13311)
  t307 = (v13496 | v13331)
  t308 = (v13488 * v13498)
  t309 = (v13528 * v12932)
  t310 = (v13530 + v9065)
  t311 = (v13534 + v13067)
  t312 = (v13090 + v13542)
  t313 = (v13569 + v13094)
  t314 = (v13590 * v12758)
  t315 = (v13596 + v13592)
  t316 = (v13598 * v9104)
  t317 = (v13621 * v13623)
  t318 = (v13623 - v13629)
  t319 = (v13138 | v13309)
  t320 = (v13641 * v13631)
  t321 = (v13625 - v13629)
  t322 = (v13652 - v13648)
  t323 = (v13660 * v13331)
  t324 = (v13668 + v13648)
  t325 = (v13672 + v13629)
  t326 = (v13707 + v11181)
  t327 = (v13715 * v13474)
  t328 = (v13753 * v13474)
  t329 = (v13727 * v13765)
  t330 = (v13771 * v13767)
  t331 = (v13777 * v13767)
  t332 = (v13773 + v13765)
  t333 = (v13779 - v13765)
  t334 = (v13808 + v13791)
  t335 = (v13783 + v13820)
  t336 = (v13791 - v13820)
  t337 = (v13842 + v13832)
  t338 = (v13850 * v13858)
  t339 = (v13824 + v13860)
  t340 = (v13832 - v13860)
  t341 = (v13864 + v13904)
  t342 = (v13896 - v13904)
  t343 = (v13916 * v13331)
  t344 = (v13926 + v13908)
  t345 = (v13701 - v13723)
  t346 = (v13965 + v13957)
  t347 = (v13957 + v12146)
  t348 = (v13975 - v13983)
  t349 = (v13995 + v13987)
  t350 = (v14005 + v13723)
  t351 = (v14013 + v13983)
  t352 = (v14029 + v14021)
  t353 = (v13997 * v13924)
  t354 = (v14031 + v14039)
  t355 = (v13743 - v13761)
  t356 = (v14070 + v14062)
  t357 = (v14062 - v14080)
  t358 = (v14092 + v14084)
  t359 = (v14094 * v13858)
  t360 = (v14084 - v14102)
  t361 = (v14114 + v14106)
  t362 = (v14106 - v14124)
  t363 = (v14136 + v14128)
  t364 = (v14138 * v13924)
  t365 = (v14158 + v13761)
  t366 = (v14166 + v14080)
  t367 = (v14174 + v14102)
  t368 = (v14182 + v14124)
  t369 = (v14190 + v14146)
  t370 = (v14206 + v14198)
  t371 = (v14208 + v12240)
  t372 = (v14454 * v14452)
  t373 = (v14460 >> 0x20)
  t374 = (v14469 >> 0x3c)
  t375 = (v14462 >> (zext<64>(extract<7:0>(v14471)) & 0x3f))
  t376 = (v14478 ^ v14456)
  t377 = (v14487 * v14452)
  t378 = (v14494 ^ v14306)
  t379 = (v14516 * v14509)
  t380 = (v14522 ^ v14485)
  t381 = concat(extract<63:8>(v14524), 0x0)
  t382 = concat(extract<63:8>(v14524), 0x8)
  t383 = extract<63:56>(v2048)
  t384 = extract<55:48>(v2048)
  t385 = extract<47:40>(v2048)
  t386 = extract<39:32>(v2048)
  t387 = extract<31:24>(v2048)
  t388 = extract<23:16>(v2048)
  t389 = extract<15:8>(v2048)
  t390 = extract<63:56>(v2050)
  t391 = extract<55:48>(v2050)
  t392 = extract<47:40>(v2050)
  t393 = extract<39:32>(v2050)
  t394 = extract<31:24>(v2050)
  t395 = extract<23:16>(v2050)
  t396 = extract<15:8>(v2050)
  t397 = extract<63:56>(v2054)
  t398 = extract<55:48>(v2054)
  t399 = extract<47:40>(v2054)
  t400 = extract<39:32>(v2054)
  t401 = extract<31:24>(v2054)
  t402 = extract<23:16>(v2054)
  t403 = extract<15:8>(v2054)
  t404 = extract<63:56>(v2058)
  t405 = extract<55:48>(v2058)
  t406 = extract<47:40>(v2058)
  t407 = extract<39:32>(v2058)
  t408 = extract<31:24>(v2058)
  t409 = extract<23:16>(v2058)
  t410 = extract<15:8>(v2058)
  t411 = extract<63:56>(v2056)
  t412 = extract<55:48>(v2056)
  t413 = extract<47:40>(v2056)
  t414 = extract<39:32>(v2056)
  t415 = extract<31:24>(v2056)
  t416 = extract<23:16>(v2056)
  t417 = extract<15:8>(v2056)
  t418 = extract<63:56>(v2051)
  t419 = extract<55:48>(v2051)
  t420 = extract<47:40>(v2051)
  t421 = extract<39:32>(v2051)
  t422 = extract<31:24>(v2051)
  t423 = extract<23:16>(v2051)
  t424 = extract<15:8>(v2051)
  t425 = extract<63:56>(v2053)
  t426 = extract<55:48>(v2053)
  t427 = extract<47:40>(v2053)
  t428 = extract<39:32>(v2053)
  t429 = extract<31:24>(v2053)
  t430 = extract<23:16>(v2053)
  t431 = extract<15:8>(v2053)
  t432 = extract<63:56>(v2055)
  t433 = extract<55:48>(v2055)
  t434 = extract<47:40>(v2055)
  t435 = extract<39:32>(v2055)
  t436 = extract<31:24>(v2055)
  t437 = extract<23:16>(v2055)
  t438 = extract<15:8>(v2055)
  t439 = extract<63:56>(v2057)
  t440 = extract<55:48>(v2057)
  t441 = extract<47:40>(v2057)
  t442 = extract<39:32>(v2057)
  t443 = extract<31:24>(v2057)
  t444 = extract<23:16>(v2057)
  t445 = extract<15:8>(v2057)
  t446 = extract<63:56>(v2403)
  t447 = extract<55:48>(v2403)
  t448 = extract<47:40>(v2403)
  t449 = extract<39:32>(v2403)
  t450 = extract<31:24>(v2403)
  t451 = extract<23:16>(v2403)
  t452 = extract<15:8>(v2403)
  t453 = extract<63:56>(v2059)
  t454 = extract<55:48>(v2059)
  t455 = extract<47:40>(v2059)
  t456 = extract<39:32>(v2059)
  t457 = extract<31:24>(v2059)
  t458 = extract<23:16>(v2059)
  t459 = extract<15:8>(v2059)
  t460 = extract<63:56>(v2049)
  t461 = extract<55:48>(v2049)
  t462 = extract<47:40>(v2049)
  t463 = extract<39:32>(v2049)
  t464 = extract<31:24>(v2049)
  t465 = extract<23:16>(v2049)
  t466 = extract<15:8>(v2049)
  t467 = extract<63:56>(v2898)
  t468 = extract<55:48>(v2898)
  t469 = extract<47:40>(v2898)
  t470 = extract<39:32>(v2898)
  t471 = extract<31:24>(v2898)
  t472 = extract<23:16>(v2898)
  t473 = extract<15:8>(v2898)
  t474 = extract<63:56>(v2955)
  t475 = extract<55:48>(v2955)
  t476 = extract<47:40>(v2955)
  t477 = extract<39:32>(v2955)
  t478 = extract<31:24>(v2955)
  t479 = extract<23:16>(v2955)
  t480 = extract<15:8>(v2955)
  t481 = extract<63:56>(v2976)
  t482 = extract<55:48>(v2976)
  t483 = extract<47:40>(v2976)
  t484 = extract<39:32>(v2976)
  t485 = extract<31:24>(v2976)
  t486 = extract<23:16>(v2976)
  t487 = extract<15:8>(v2976)
  t488 = extract<63:56>(v3000)
  t489 = extract<55:48>(v3000)
  t490 = extract<47:40>(v3000)
  t491 = extract<39:32>(v3000)
  t492 = extract<31:24>(v3000)
  t493 = extract<23:16>(v3000)
  t494 = extract<15:8>(v3000)
  t495 = extract<63:56>(v3154)
  t496 = extract<55:48>(v3154)
  t497 = extract<47:40>(v3154)
  t498 = extract<39:32>(v3154)
  t499 = extract<31:24>(v3154)
  t500 = extract<23:16>(v3154)
  t501 = extract<15:8>(v3154)
  t502 = extract<63:56>(v3186)
  t503 = extract<55:48>(v3186)
  t504 = extract<47:40>(v3186)
  t505 = extract<39:32>(v3186)
  t506 = extract<31:24>(v3186)
  t507 = extract<23:16>(v3186)
  t508 = extract<15:8>(v3186)
  t509 = extract<63:56>(v3199)
  t510 = extract<55:48>(v3199)
  t511 = extract<47:40>(v3199)
  t512 = extract<39:32>(v3199)
  t513 = extract<31:24>(v3199)
  t514 = extract<23:16>(v3199)
  t515 = extract<15:8>(v3199)
  t516 = extract<63:56>(v3212)
  t517 = extract<55:48>(v3212)
  t518 = extract<47:40>(v3212)
  t519 = extract<39:32>(v3212)
  t520 = extract<31:24>(v3212)
  t521 = extract<23:16>(v3212)
  t522 = extract<15:8>(v3212)
  t523 = extract<63:56>(v3238)
  t524 = extract<55:48>(v3238)
  t525 = extract<47:40>(v3238)
  t526 = extract<39:32>(v3238)
  t527 = extract<31:24>(v3238)
  t528 = extract<23:16>(v3238)
  t529 = extract<15:8>(v3238)
  t530 = extract<63:56>(v3251)
  t531 = extract<55:48>(v3251)
  t532 = extract<47:40>(v3251)
  t533 = extract<39:32>(v3251)
  t534 = extract<31:24>(v3251)
  t535 = extract<23:16>(v3251)
  t536 = extract<15:8>(v3251)
  t537 = extract<63:56>(v3373)
  t538 = extract<55:48>(v3373)
  t539 = extract<47:40>(v3373)
  t540 = extract<39:32>(v3373)
  t541 = extract<31:24>(v3373)
  t542 = extract<23:16>(v3373)
  t543 = extract<15:8>(v3373)
  t544 = extract<63:56>(v3441)
  t545 = extract<55:48>(v3441)
  t546 = extract<47:40>(v3441)
  t547 = extract<39:32>(v3441)
  t548 = extract<31:24>(v3441)
  t549 = extract<23:16>(v3441)
  t550 = extract<15:8>(v3441)
  t551 = extract<63:56>(v3509)
  t552 = extract<55:48>(v3509)
  t553 = extract<47:40>(v3509)
  t554 = extract<39:32>(v3509)
  t555 = extract<31:24>(v3509)
  t556 = extract<23:16>(v3509)
  t557 = extract<15:8>(v3509)
  t558 = extract<63:56>(v3577)
  t559 = extract<55:48>(v3577)
  t560 = extract<47:40>(v3577)
  t561 = extract<39:32>(v3577)
  t562 = extract<31:24>(v3577)
  t563 = extract<23:16>(v3577)
  t564 = extract<15:8>(v3577)
  t565 = extract<63:56>(v3645)
  t566 = extract<55:48>(v3645)
  t567 = extract<47:40>(v3645)
  t568 = extract<39:32>(v3645)
  t569 = extract<31:24>(v3645)
  t570 = extract<23:16>(v3645)
  t571 = extract<15:8>(v3645)
  t572 = extract<63:56>(v3713)
  t573 = extract<55:48>(v3713)
  t574 = extract<47:40>(v3713)
  t575 = extract<39:32>(v3713)
  t576 = extract<31:24>(v3713)
  t577 = extract<23:16>(v3713)
  t578 = extract<15:8>(v3713)
  t579 = extract<63:56>(v3781)
  t580 = extract<55:48>(v3781)
  t581 = extract<47:40>(v3781)
  t582 = extract<39:32>(v3781)
  t583 = extract<31:24>(v3781)
  t584 = extract<23:16>(v3781)
  t585 = extract<15:8>(v3781)
  t586 = extract<63:56>(v3849)
  t587 = extract<55:48>(v3849)
  t588 = extract<47:40>(v3849)
  t589 = extract<39:32>(v3849)
  t590 = extract<31:24>(v3849)
  t591 = extract<23:16>(v3849)
  t592 = extract<15:8>(v3849)
  t593 = extract<63:56>(v3917)
  t594 = extract<55:48>(v3917)
  t595 = extract<47:40>(v3917)
  t596 = extract<39:32>(v3917)
  t597 = extract<31:24>(v3917)
  t598 = extract<23:16>(v3917)
  t599 = extract<15:8>(v3917)
  t600 = extract<63:56>(v3985)
  t601 = extract<55:48>(v3985)
  t602 = extract<47:40>(v3985)
  t603 = extract<39:32>(v3985)
  t604 = extract<31:24>(v3985)
  t605 = extract<23:16>(v3985)
  t606 = extract<15:8>(v3985)
  t607 = extract<63:56>(v4053)
  t608 = extract<55:48>(v4053)
  t609 = extract<47:40>(v4053)
  t610 = extract<39:32>(v4053)
  t611 = extract<31:24>(v4053)
  t612 = extract<23:16>(v4053)
  t613 = extract<15:8>(v4053)
  t614 = extract<63:56>(v4121)
  t615 = extract<55:48>(v4121)
  t616 = extract<47:40>(v4121)
  t617 = extract<39:32>(v4121)
  t618 = extract<31:24>(v4121)
  t619 = extract<23:16>(v4121)
  t620 = extract<15:8>(v4121)
  t621 = extract<63:56>(v2974)
  t622 = extract<55:48>(v2974)
  t623 = extract<47:40>(v2974)
  t624 = extract<39:32>(v2974)
  t625 = extract<31:24>(v2974)
  t626 = extract<23:16>(v2974)
  t627 = extract<15:8>(v2974)
  t628 = extract<63:56>(v4504)
  t629 = extract<55:48>(v4504)
  t630 = extract<47:40>(v4504)
  t631 = extract<39:32>(v4504)
  t632 = extract<31:24>(v4504)
  t633 = extract<23:16>(v4504)
  t634 = extract<15:8>(v4504)
  t635 = extract<63:56>(v4541)
  t636 = extract<55:48>(v4541)
  t637 = extract<47:40>(v4541)
  t638 = extract<39:32>(v4541)
  t639 = extract<31:24>(v4541)
  t640 = extract<23:16>(v4541)
  t641 = extract<15:8>(v4541)
  t642 = extract<63:56>(v7498)
  t643 = extract<55:48>(v7498)
  t644 = extract<47:40>(v7498)
  t645 = extract<39:32>(v7498)
  t646 = extract<31:24>(v7498)
  t647 = extract<23:16>(v7498)
  t648 = extract<15:8>(v7498)
  t649 = extract<63:56>(v7653)
  t650 = extract<55:48>(v7653)
  t651 = extract<47:40>(v7653)
  t652 = extract<39:32>(v7653)
  t653 = extract<31:24>(v7653)
  t654 = extract<23:16>(v7653)
  t655 = extract<15:8>(v7653)
  t656 = extract<63:56>(v7949)
  t657 = extract<55:48>(v7949)
  t658 = extract<47:40>(v7949)
  t659 = extract<39:32>(v7949)
  t660 = extract<31:24>(v7949)
  t661 = extract<23:16>(v7949)
  t662 = extract<15:8>(v7949)
  t663 = extract<63:56>(v7962)
  t664 = extract<55:48>(v7962)
  t665 = extract<47:40>(v7962)
  t666 = extract<39:32>(v7962)
  t667 = extract<31:24>(v7962)
  t668 = extract<23:16>(v7962)
  t669 = extract<15:8>(v7962)
  t670 = extract<63:56>(v7720)
  t671 = extract<55:48>(v7720)
  t672 = extract<47:40>(v7720)
  t673 = extract<39:32>(v7720)
  t674 = extract<31:24>(v7720)
  t675 = extract<23:16>(v7720)
  t676 = extract<15:8>(v7720)
  t677 = extract<63:56>(v7753)
  t678 = extract<55:48>(v7753)
  t679 = extract<47:40>(v7753)
  t680 = extract<39:32>(v7753)
  t681 = extract<31:24>(v7753)
  t682 = extract<23:16>(v7753)
  t683 = extract<15:8>(v7753)
  t684 = extract<63:56>(v7781)
  t685 = extract<55:48>(v7781)
  t686 = extract<47:40>(v7781)
  t687 = extract<39:32>(v7781)
  t688 = extract<31:24>(v7781)
  t689 = extract<23:16>(v7781)
  t690 = extract<15:8>(v7781)
  t691 = extract<63:56>(v7910)
  t692 = extract<55:48>(v7910)
  t693 = extract<47:40>(v7910)
  t694 = extract<39:32>(v7910)
  t695 = extract<31:24>(v7910)
  t696 = extract<23:16>(v7910)
  t697 = extract<15:8>(v7910)
  t698 = extract<63:56>(v8098)
  t699 = extract<55:48>(v8098)
  t700 = extract<47:40>(v8098)
  t701 = extract<39:32>(v8098)
  t702 = extract<31:24>(v8098)
  t703 = extract<23:16>(v8098)
  t704 = extract<15:8>(v8098)
  t705 = extract<63:56>(v8125)
  t706 = extract<55:48>(v8125)
  t707 = extract<47:40>(v8125)
  t708 = extract<39:32>(v8125)
  t709 = extract<31:24>(v8125)
  t710 = extract<23:16>(v8125)
  t711 = extract<15:8>(v8125)
  t712 = extract<63:56>(v8154)
  t713 = extract<55:48>(v8154)
  t714 = extract<47:40>(v8154)
  t715 = extract<39:32>(v8154)
  t716 = extract<31:24>(v8154)
  t717 = extract<23:16>(v8154)
  t718 = extract<15:8>(v8154)
  t719 = extract<63:56>(v8410)
  t720 = extract<55:48>(v8410)
  t721 = extract<47:40>(v8410)
  t722 = extract<39:32>(v8410)
  t723 = extract<31:24>(v8410)
  t724 = extract<23:16>(v8410)
  t725 = extract<15:8>(v8410)
  t726 = extract<63:56>(v8736)
  t727 = extract<55:48>(v8736)
  t728 = extract<47:40>(v8736)
  t729 = extract<39:32>(v8736)
  t730 = extract<31:24>(v8736)
  t731 = extract<23:16>(v8736)
  t732 = extract<15:8>(v8736)
  t733 = extract<63:56>(v8776)
  t734 = extract<55:48>(v8776)
  t735 = extract<47:40>(v8776)
  t736 = extract<39:32>(v8776)
  t737 = extract<31:24>(v8776)
  t738 = extract<23:16>(v8776)
  t739 = extract<15:8>(v8776)
  t740 = extract<63:56>(v8970)
  t741 = extract<55:48>(v8970)
  t742 = extract<47:40>(v8970)
  t743 = extract<39:32>(v8970)
  t744 = extract<31:24>(v8970)
  t745 = extract<23:16>(v8970)
  t746 = extract<15:8>(v8970)
  t747 = extract<63:56>(v8987)
  t748 = extract<55:48>(v8987)
  t749 = extract<47:40>(v8987)
  t750 = extract<39:32>(v8987)
  t751 = extract<31:24>(v8987)
  t752 = extract<23:16>(v8987)
  t753 = extract<15:8>(v8987)
  t754 = extract<63:56>(v9000)
  t755 = extract<55:48>(v9000)
  t756 = extract<47:40>(v9000)
  t757 = extract<39:32>(v9000)
  t758 = extract<31:24>(v9000)
  t759 = extract<23:16>(v9000)
  t760 = extract<15:8>(v9000)
  t761 = extract<63:56>(v9026)
  t762 = extract<55:48>(v9026)
  t763 = extract<47:40>(v9026)
  t764 = extract<39:32>(v9026)
  t765 = extract<31:24>(v9026)
  t766 = extract<23:16>(v9026)
  t767 = extract<15:8>(v9026)
  t768 = extract<63:56>(v9052)
  t769 = extract<55:48>(v9052)
  t770 = extract<47:40>(v9052)
  t771 = extract<39:32>(v9052)
  t772 = extract<31:24>(v9052)
  t773 = extract<23:16>(v9052)
  t774 = extract<15:8>(v9052)
  t775 = extract<63:56>(v9065)
  t776 = extract<55:48>(v9065)
  t777 = extract<47:40>(v9065)
  t778 = extract<39:32>(v9065)
  t779 = extract<31:24>(v9065)
  t780 = extract<23:16>(v9065)
  t781 = extract<15:8>(v9065)
  t782 = extract<63:56>(v9078)
  t783 = extract<55:48>(v9078)
  t784 = extract<47:40>(v9078)
  t785 = extract<39:32>(v9078)
  t786 = extract<31:24>(v9078)
  t787 = extract<23:16>(v9078)
  t788 = extract<15:8>(v9078)
  t789 = extract<63:56>(v9104)
  t790 = extract<55:48>(v9104)
  t791 = extract<47:40>(v9104)
  t792 = extract<39:32>(v9104)
  t793 = extract<31:24>(v9104)
  t794 = extract<23:16>(v9104)
  t795 = extract<15:8>(v9104)
  t796 = extract<63:56>(v9117)
  t797 = extract<55:48>(v9117)
  t798 = extract<47:40>(v9117)
  t799 = extract<39:32>(v9117)
  t800 = extract<31:24>(v9117)
  t801 = extract<23:16>(v9117)
  t802 = extract<15:8>(v9117)
  t803 = extract<63:56>(v9130)
  t804 = extract<55:48>(v9130)
  t805 = extract<47:40>(v9130)
  t806 = extract<39:32>(v9130)
  t807 = extract<31:24>(v9130)
  t808 = extract<23:16>(v9130)
  t809 = extract<15:8>(v9130)
  t810 = extract<63:56>(v9519)
  t811 = extract<55:48>(v9519)
  t812 = extract<47:40>(v9519)
  t813 = extract<39:32>(v9519)
  t814 = extract<31:24>(v9519)
  t815 = extract<23:16>(v9519)
  t816 = extract<15:8>(v9519)
  t817 = (extract<31:0>(v11111) & 0x1)
  t818 = extract<63:56>(v11152)
  t819 = extract<55:48>(v11152)
  t820 = extract<47:40>(v11152)
  t821 = extract<39:32>(v11152)
  t822 = extract<31:24>(v11151)
  t823 = extract<23:16>(v11151)
  t824 = extract<15:8>(v11151)
  t825 = extract<63:56>(v11181)
  t826 = extract<55:48>(v11181)
  t827 = extract<47:40>(v11181)
  t828 = extract<39:32>(v11181)
  t829 = extract<31:24>(v11181)
  t830 = extract<23:16>(v11181)
  t831 = extract<15:8>(v11181)
  t832 = extract<63:56>(v11394)
  t833 = extract<55:48>(v11394)
  t834 = extract<47:40>(v11394)
  t835 = extract<39:32>(v11394)
  t836 = extract<31:24>(v11394)
  t837 = extract<23:16>(v11394)
  t838 = extract<15:8>(v11394)
  t839 = extract<63:56>(v11434)
  t840 = extract<55:48>(v11434)
  t841 = extract<47:40>(v11434)
  t842 = extract<39:32>(v11434)
  t843 = extract<31:24>(v11434)
  t844 = extract<23:16>(v11434)
  t845 = extract<15:8>(v11434)
  t846 = extract<63:56>(v11514)
  t847 = extract<55:48>(v11514)
  t848 = extract<47:40>(v11514)
  t849 = extract<39:32>(v11514)
  t850 = extract<31:24>(v11514)
  t851 = extract<23:16>(v11514)
  t852 = extract<15:8>(v11514)
  t853 = (extract<31:0>(v11621) & 0x1)
  t854 = extract<63:56>(v11664)
  t855 = extract<55:48>(v11664)
  t856 = extract<47:40>(v11664)
  t857 = extract<39:32>(v11664)
  t858 = extract<31:24>(v11663)
  t859 = extract<23:16>(v11663)
  t860 = extract<15:8>(v11663)
  t861 = extract<63:56>(v11239)
  t862 = extract<55:48>(v11239)
  t863 = extract<47:40>(v11239)
  t864 = extract<39:32>(v11239)
  t865 = extract<31:24>(v11239)
  t866 = extract<23:16>(v11239)
  t867 = extract<15:8>(v11239)
  t868 = (v12062 - v12069)
  t869 = (((v11983 == 1) ? 0x1 : 0x0) & 0x1)
  t870 = zext<?>(v12083)
  t871 = (extract<31:0>(v12081) & v12084)
  t872 = extract<63:56>(v12146)
  t873 = extract<55:48>(v12146)
  t874 = extract<47:40>(v12146)
  t875 = extract<39:32>(v12146)
  t876 = extract<31:24>(v12146)
  t877 = extract<23:16>(v12146)
  t878 = extract<15:8>(v12146)
  t879 = extract<63:56>(v12240)
  t880 = extract<55:48>(v12240)
  t881 = extract<47:40>(v12240)
  t882 = extract<39:32>(v12240)
  t883 = extract<31:24>(v12240)
  t884 = extract<23:16>(v12240)
  t885 = extract<15:8>(v12240)
  t886 = extract<31:0>(v9052)
  t887 = extract<63:56>(v12673)
  t888 = extract<55:48>(v12673)
  t889 = extract<47:40>(v12673)
  t890 = extract<39:32>(v12673)
  t891 = extract<31:24>(v12673)
  t892 = extract<23:16>(v12673)
  t893 = extract<15:8>(v12673)
  t894 = extract<63:56>(v12484)
  t895 = extract<55:48>(v12484)
  t896 = extract<47:40>(v12484)
  t897 = extract<39:32>(v12484)
  t898 = extract<31:24>(v12087)
  t899 = extract<23:16>(v12087)
  t900 = extract<15:8>(v12087)
  t901 = extract<63:56>(v12758)
  t902 = extract<55:48>(v12758)
  t903 = extract<47:40>(v12758)
  t904 = extract<39:32>(v12758)
  t905 = extract<31:24>(v12758)
  t906 = extract<23:16>(v12758)
  t907 = extract<15:8>(v12758)
  t908 = extract<63:56>(v12846)
  t909 = extract<55:48>(v12846)
  t910 = extract<47:40>(v12846)
  t911 = extract<39:32>(v12846)
  t912 = extract<31:24>(v12846)
  t913 = extract<23:16>(v12846)
  t914 = extract<15:8>(v12846)
  t915 = extract<63:56>(v12490)
  t916 = extract<55:48>(v12490)
  t917 = extract<47:40>(v12490)
  t918 = extract<39:32>(v12490)
  t919 = extract<31:24>(v12490)
  t920 = extract<23:16>(v12490)
  t921 = extract<15:8>(v12490)
  t922 = extract<63:56>(v12634)
  t923 = extract<55:48>(v12634)
  t924 = extract<47:40>(v12634)
  t925 = extract<39:32>(v12634)
  t926 = extract<31:24>(v12634)
  t927 = extract<23:16>(v12634)
  t928 = extract<15:8>(v12634)
  t929 = extract<63:56>(v12741)
  t930 = extract<55:48>(v12741)
  t931 = extract<47:40>(v12741)
  t932 = extract<39:32>(v12741)
  t933 = extract<31:24>(v12741)
  t934 = extract<23:16>(v12741)
  t935 = extract<15:8>(v12741)
  t936 = extract<63:56>(v12792)
  t937 = extract<55:48>(v12792)
  t938 = extract<47:40>(v12792)
  t939 = extract<39:32>(v12792)
  t940 = extract<31:24>(v12792)
  t941 = extract<23:16>(v12792)
  t942 = extract<15:8>(v12792)
  t943 = extract<63:56>(v12932)
  t944 = extract<55:48>(v12932)
  t945 = extract<47:40>(v12932)
  t946 = extract<39:32>(v12932)
  t947 = extract<31:24>(v12932)
  t948 = extract<23:16>(v12932)
  t949 = extract<15:8>(v12932)
  t950 = extract<63:56>(v13067)
  t951 = extract<55:48>(v13067)
  t952 = extract<47:40>(v13067)
  t953 = extract<39:32>(v13067)
  t954 = extract<31:24>(v13067)
  t955 = extract<23:16>(v13067)
  t956 = extract<15:8>(v13067)
  t957 = extract<63:56>(v13094)
  t958 = extract<55:48>(v13094)
  t959 = extract<47:40>(v13094)
  t960 = extract<39:32>(v13094)
  t961 = extract<31:24>(v13094)
  t962 = extract<23:16>(v13094)
  t963 = extract<15:8>(v13094)
  t964 = extract<63:56>(v13121)
  t965 = extract<55:48>(v13121)
  t966 = extract<47:40>(v13121)
  t967 = extract<39:32>(v13121)
  t968 = extract<31:24>(v13121)
  t969 = extract<23:16>(v13121)
  t970 = extract<15:8>(v13121)
  t971 = (((v12842 == 0) ? 0x1 : 0x0) & 0x7e)
  t972 = zext<?>(v13136)
  t973 = extract<63:56>(v13151)
  t974 = extract<55:48>(v13151)
  t975 = extract<47:40>(v13151)
  t976 = extract<39:32>(v13151)
  t977 = extract<31:24>(v13151)
  t978 = extract<23:16>(v13151)
  t979 = extract<15:8>(v13151)
  t980 = extract<63:56>(v13206)
  t981 = extract<55:48>(v13206)
  t982 = extract<47:40>(v13206)
  t983 = extract<39:32>(v13206)
  t984 = extract<31:24>(v13206)
  t985 = extract<23:16>(v13206)
  t986 = extract<15:8>(v13206)
  t987 = extract<63:56>(v13337)
  t988 = extract<55:48>(v13337)
  t989 = extract<47:40>(v13337)
  t990 = extract<39:32>(v13337)
  t991 = extract<31:24>(v13337)
  t992 = extract<23:16>(v13337)
  t993 = extract<15:8>(v13337)
  t994 = extract<63:56>(v13509)
  t995 = extract<55:48>(v13509)
  t996 = extract<47:40>(v13509)
  t997 = extract<39:32>(v13509)
  t998 = extract<31:24>(v13509)
  t999 = extract<23:16>(v13509)
  t1000 = extract<15:8>(v13509)
  t1001 = extract<63:56>(v13550)
  t1002 = extract<55:48>(v13550)
  t1003 = extract<47:40>(v13550)
  t1004 = extract<39:32>(v13550)
  t1005 = extract<31:24>(v13550)
  t1006 = extract<23:16>(v13550)
  t1007 = extract<15:8>(v13550)
  t1008 = extract<63:56>(v13571)
  t1009 = extract<55:48>(v13571)
  t1010 = extract<47:40>(v13571)
  t1011 = extract<39:32>(v13571)
  t1012 = extract<31:24>(v13571)
  t1013 = extract<23:16>(v13571)
  t1014 = extract<15:8>(v13571)
  t1015 = extract<63:56>(v13606)
  t1016 = extract<55:48>(v13606)
  t1017 = extract<47:40>(v13606)
  t1018 = extract<39:32>(v13606)
  t1019 = extract<31:24>(v13606)
  t1020 = extract<23:16>(v13606)
  t1021 = extract<15:8>(v13606)
  t1022 = extract<63:56>(v13680)
  t1023 = extract<55:48>(v13680)
  t1024 = extract<47:40>(v13680)
  t1025 = extract<39:32>(v13680)
  t1026 = extract<31:24>(v13680)
  t1027 = extract<23:16>(v13680)
  t1028 = extract<15:8>(v13680)
  t1029 = extract<63:56>(v13930)
  t1030 = extract<55:48>(v13930)
  t1031 = extract<47:40>(v13930)
  t1032 = extract<39:32>(v13930)
  t1033 = extract<31:24>(v13930)
  t1034 = extract<23:16>(v13930)
  t1035 = extract<15:8>(v13930)
  t1036 = extract<63:56>(v14043)
  t1037 = extract<55:48>(v14043)
  t1038 = extract<47:40>(v14043)
  t1039 = extract<39:32>(v14043)
  t1040 = extract<31:24>(v14043)
  t1041 = extract<23:16>(v14043)
  t1042 = extract<15:8>(v14043)
  t1043 = extract<63:56>(v14286)
  t1044 = extract<55:48>(v14286)
  t1045 = extract<47:40>(v14286)
  t1046 = extract<39:32>(v14286)
  t1047 = extract<31:24>(v14286)
  t1048 = extract<23:16>(v14286)
  t1049 = extract<15:8>(v14286)
  t1050 = extract<63:56>(v14262)
  t1051 = extract<55:48>(v14262)
  t1052 = extract<47:40>(v14262)
  t1053 = extract<39:32>(v14262)
  t1054 = extract<31:24>(v14262)
  t1055 = extract<23:16>(v14262)
  t1056 = extract<15:8>(v14262)
  t1057 = extract<63:56>(v14284)
  t1058 = extract<55:48>(v14284)
  t1059 = extract<47:40>(v14284)
  t1060 = extract<39:32>(v14284)
  t1061 = extract<31:24>(v14284)
  t1062 = extract<23:16>(v14284)
  t1063 = extract<15:8>(v14284)
  t1064 = extract<63:56>(v14260)
  t1065 = extract<55:48>(v14260)
  t1066 = extract<47:40>(v14260)
  t1067 = extract<39:32>(v14260)
  t1068 = extract<31:24>(v14260)
  t1069 = extract<23:16>(v14260)
  t1070 = extract<15:8>(v14260)
  t1071 = extract<63:56>(v14270)
  t1072 = extract<55:48>(v14270)
  t1073 = extract<47:40>(v14270)
  t1074 = extract<39:32>(v14270)
  t1075 = extract<31:24>(v14270)
  t1076 = extract<23:16>(v14270)
  t1077 = extract<15:8>(v14270)
  t1078 = extract<63:56>(v14302)
  t1079 = extract<55:48>(v14302)
  t1080 = extract<47:40>(v14302)
  t1081 = extract<39:32>(v14302)
  t1082 = extract<31:24>(v14302)
  t1083 = extract<23:16>(v14302)
  t1084 = extract<15:8>(v14302)
  t1085 = extract<63:56>(v14292)
  t1086 = extract<55:48>(v14292)
  t1087 = extract<47:40>(v14292)
  t1088 = extract<39:32>(v14292)
  t1089 = extract<31:24>(v14292)
  t1090 = extract<23:16>(v14292)
  t1091 = extract<15:8>(v14292)
  t1092 = extract<63:56>(v14300)
  t1093 = extract<55:48>(v14300)
  t1094 = extract<47:40>(v14300)
  t1095 = extract<39:32>(v14300)
  t1096 = extract<31:24>(v14300)
  t1097 = extract<23:16>(v14300)
  t1098 = extract<15:8>(v14300)
  t1099 = extract<31:24>(v14256)
  t1100 = extract<23:16>(v14256)
  t1101 = extract<15:8>(v14256)
  t1102 = extract<7:0>(v14256)
  t1103 = extract<31:0>(v14256)
  t1104 = extract<63:56>(v14250)
  t1105 = extract<55:48>(v14250)
  t1106 = extract<47:40>(v14250)
  t1107 = extract<39:32>(v14250)
  t1108 = extract<31:24>(v14250)
  t1109 = extract<23:16>(v14250)
  t1110 = extract<15:8>(v14250)
  t1111 = extract<63:56>(v14306)
  t1112 = extract<55:48>(v14306)
  t1113 = extract<47:40>(v14306)
  t1114 = extract<39:32>(v14306)
  t1115 = extract<31:24>(v14306)
  t1116 = extract<23:16>(v14306)
  t1117 = extract<15:8>(v14306)
  t1118 = extract<63:56>(v14524)
  t1119 = extract<55:48>(v14524)
  t1120 = extract<47:40>(v14524)
  t1121 = extract<39:32>(v14524)
  t1122 = extract<31:24>(v14524)
  t1123 = extract<23:16>(v14524)
  t1124 = extract<15:8>(v14524)
  t1125 = (v14524 - 0x40)
  t1126 = (v14524 - 0x320)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14187cc9c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1404b9635: mov rbp, rsp
    rbp = v2770;

    // 0x1404b963f: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1404b9647: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1404b964f: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1404b9682: mov r10, rcx
    r10 = v2845;

    // 0x1404b9699: mov rcx, r8
    rcx = v2792;

    // 0x1404b96c1: add rdx, qword ptr [r12 + 0x50]
    rdx = t1;

    // 0x1404b96ff: add rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x1404b970e: mov r14, qword ptr [r12 + 0x100]
    r14 = v2055;

    // 0x1404b9716: xor rdx, r14
    rdx = t2;

    // 0x1404b972a: imul rsi, rdx
    rsi = t3;

    // 0x1404b972e: add rsi, qword ptr [r12 + 0x120]
    rsi = t4;

    // 0x1404b973d: mov rdx, r9
    rdx = v2794;

    // 0x1404b975f: or rsi, r9
    rsi = v3027;

    // 0x1404b9764: mov r9, rdx
    r9 = v3019;

    // 0x1404b9767: mov rbx, rdx
    rbx = v3019;

    // 0x1404b978a: or rdx, rsi
    rdx = v3114;

    // 0x1404b979e: imul rsi, rdx
    rsi = v3148;

    // 0x1404b97a2: add rsi, qword ptr [r12 + 0x150]
    rsi = t5;

    // 0x1404b97b1: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1404b97bc: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x1404b97c5: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1404b97ce: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1404b97dd: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1404b97e9: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1404b97f8: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1404b980b: mov rax, rbx
    rax = v3087;

    // 0x1404b980e: mov r9, rbx
    r9 = v3087;

    // 0x1404b9864: xor rdi, r14
    rdi = t6;

    // 0x1404b98a6: xor rdi, r14
    rdi = t7;

    // 0x1404b98e8: xor rdi, r14
    rdi = t8;

    // 0x1404b992a: xor rdi, r14
    rdi = t9;

    // 0x1404b996c: xor rdi, r14
    rdi = t10;

    // 0x1404b99ae: xor rdi, r14
    rdi = t11;

    // 0x1404b99f0: xor rdi, r14
    rdi = t12;

    // 0x1404b9a32: xor rdi, r14
    rdi = t13;

    // 0x1404b9a74: xor rdi, r14
    rdi = t14;

    // 0x1404b9ab6: xor rdi, r14
    rdi = t15;

    // 0x1404b9af8: xor rdi, r14
    rdi = t16;

    // 0x1404b9b3a: xor rsi, r14
    rsi = t17;

    // 0x1404b9b76: mov rdx, rcx
    rdx = v4195;

    // 0x1404b9b7d: mov rax, r11
    rax = v2858;

    // 0x1404b9b97: imul rcx, rdx
    rcx = v4241;

    // 0x1404b9bbe: mov r11, r8
    r11 = v2792;

    // 0x1404b9bd0: add rbx, rsi
    rbx = v4309;

    // 0x1404b9c0f: mov r12, r9
    r12 = v4368;

    // 0x1404b9c12: xor r12, rsi
    r12 = v4370;

    // 0x1404b9c19: mov rcx, r12
    rcx = v4392;

    // 0x1404b9c20: mov r8, r12
    r8 = v4392;

    // 0x1404b9c48: mov r12, r9
    r12 = v4368;

    // 0x1404b9c4b: xor r12, rax
    r12 = v4442;

    // 0x1404b9c52: mov rcx, r12
    rcx = v4453;

    // 0x1404b9c59: mov rsi, r12
    rsi = v4453;

    // 0x1404b9c6e: xor rdx, r14
    rdx = t18;

    // 0x1404b9c78: xor rdi, r14
    rdi = t19;

    // 0x1404b9c7b: sub rdi, rdx
    rdi = t20;

    // 0x1404b9c82: add rdi, rdx
    rdi = v4504;

    // 0x1404b9cda: mov rax, r9
    rax = v4368;

    // 0x1404b9cdd: xor rax, rsi
    rax = v4624;

    // 0x1404b9ce4: mov rcx, rax
    rcx = v4646;

    // 0x1404b9ceb: mov r14, rax
    r14 = v4646;

    // 0x1404b9d2d: xor r9, rax
    r9 = v4743;

    // 0x1404b9d34: mov rcx, r9
    rcx = v4752;

    // 0x1404b9d3b: mov r14, r9
    r14 = v4752;

    // 0x1404b9d83: imul rax, rcx
    rax = v4863;

    // 0x1404b9dc0: mov rsi, rdi
    rsi = v4918;

    // 0x1404b9dc3: mov r8, qword ptr [rbp - 0x10]
    r8 = v2847;

    // 0x1404b9dc7: or rsi, r8
    rsi = v4933;

    // 0x1404b9dca: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4212;

    // 0x1404b9dd8: mov r9, qword ptr [rbp - 0x58]
    r9 = v2792;

    // 0x1404b9de2: add r12, rdx
    r12 = v4974;

    // 0x1404b9e00: mov rsi, rdi
    rsi = v4942;

    // 0x1404b9e30: imul rdi, rcx
    rdi = v5042;

    // 0x1404b9e34: mov r14, qword ptr [rbp - 0x28]
    r14 = v4195;

    // 0x1404b9e38: imul rax, r14
    rax = v5015;

    // 0x1404b9e52: imul rcx, r13
    rcx = v5086;

    // 0x1404b9e80: add rax, rsi
    rax = v5141;

    // 0x1404b9ec7: imul rsi, r13
    rsi = v5189;

    // 0x1404b9ecb: xor rdi, qword ptr [rbp - 0x80]
    rdi = t21;

    // 0x1404b9ed3: sub rdi, rcx
    rdi = t22;

    // 0x1404b9ed6: sub rdi, rsi
    rdi = t23;

    // 0x1404b9ee3: add rdx, rdi
    rdx = t24;

    // 0x1404b9efa: add rsi, rdx
    rsi = v5271;

    // 0x1404b9f15: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3087;

    // 0x1404b9f19: mov rdi, rdx
    rdi = v5306;

    // 0x1404b9f1c: xor rdi, rax
    rdi = v5304;

    // 0x1404b9f23: mov rcx, rdi
    rcx = v5317;

    // 0x1404b9f2a: mov rsi, rdi
    rsi = v5317;

    // 0x1404b9f3e: mov r10, rdx
    r10 = v5306;

    // 0x1404b9f41: mov r12, rdx
    r12 = v5306;

    // 0x1404b9f44: xor r10, r8
    r10 = v5346;

    // 0x1404b9f4b: mov rcx, r10
    rcx = v5359;

    // 0x1404b9f52: mov rdx, r10
    rdx = v5359;

    // 0x1404b9f84: mov rdi, r12
    rdi = v5350;

    // 0x1404b9f87: xor rdi, rsi
    rdi = v5427;

    // 0x1404b9f8e: mov rcx, rdi
    rcx = v5438;

    // 0x1404b9f95: mov r8, rdi
    r8 = v5438;

    // 0x1404b9fc0: mov r8, r12
    r8 = v5350;

    // 0x1404b9fc3: xor r8, rsi
    r8 = v5494;

    // 0x1404b9fca: mov rcx, r8
    rcx = v5505;

    // 0x1404b9fd1: mov r10, r8
    r10 = v5505;

    // 0x1404ba005: mov r8, r12
    r8 = v5350;

    // 0x1404ba008: xor r8, rdi
    r8 = v5577;

    // 0x1404ba00f: mov rcx, r8
    rcx = v5588;

    // 0x1404ba016: mov r10, r8
    r10 = v5588;

    // 0x1404ba01d: shr r10, cl
    r10 = v5603;

    // 0x1404ba041: mov r9, rcx
    r9 = v5649;

    // 0x1404ba055: mov rdi, r12
    rdi = v5350;

    // 0x1404ba058: xor rdi, rdx
    rdi = v5669;

    // 0x1404ba05f: mov rcx, rdi
    rcx = v5680;

    // 0x1404ba066: mov rsi, rdi
    rsi = v5680;

    // 0x1404ba07a: mov r10, r12
    r10 = v5350;

    // 0x1404ba07d: xor r10, r8
    r10 = v5709;

    // 0x1404ba084: mov rcx, r10
    rcx = v5720;

    // 0x1404ba08b: mov rbx, r10
    rbx = v5720;

    // 0x1404ba0bd: mov r8, r12
    r8 = v5350;

    // 0x1404ba0c0: xor r8, rdx
    r8 = v5787;

    // 0x1404ba0c7: mov rcx, r8
    rcx = v5798;

    // 0x1404ba0ce: mov r10, r8
    r10 = v5798;

    // 0x1404ba107: sub rdx, rax
    rdx = v5878;

    // 0x1404ba10a: imul rdx, r8
    rdx = v5880;

    // 0x1404ba11e: mov r8, r12
    r8 = v5350;

    // 0x1404ba121: xor r8, rdi
    r8 = v5901;

    // 0x1404ba128: mov rcx, r8
    rcx = v5912;

    // 0x1404ba12f: mov r10, r8
    r10 = v5912;

    // 0x1404ba159: mov r10, rdi
    r10 = v5983;

    // 0x1404ba166: mov r8, r12
    r8 = v5350;

    // 0x1404ba169: xor r8, rdi
    r8 = v5987;

    // 0x1404ba170: mov rcx, r8
    rcx = v5998;

    // 0x1404ba177: mov r9, r8
    r9 = v5998;

    // 0x1404ba19d: add rdx, rax
    rdx = v5888;

    // 0x1404ba1a0: mov rax, r9
    rax = v6058;

    // 0x1404ba1b7: add rbx, rdx
    rbx = v6076;

    // 0x1404ba1c4: mov rsi, r11
    rsi = v4992;

    // 0x1404ba1c7: mov rdi, r11
    rdi = v4992;

    // 0x1404ba1ca: xor rdi, rdx
    rdi = v6116;

    // 0x1404ba1d1: mov rcx, rdi
    rcx = v6129;

    // 0x1404ba1d8: mov rax, rdi
    rax = v6129;

    // 0x1404ba1ec: mov r10, r11
    r10 = v4992;

    // 0x1404ba1ef: xor r10, r8
    r10 = v6158;

    // 0x1404ba1f6: mov rcx, r10
    rcx = v6169;

    // 0x1404ba1fd: mov r14, r10
    r14 = v6169;

    // 0x1404ba21b: mov r11, r15
    r11 = v2796;

    // 0x1404ba239: imul r15, rcx
    r15 = v6244;

    // 0x1404ba26a: mov r8, rsi
    r8 = v6118;

    // 0x1404ba26d: xor r8, rdi
    r8 = v6305;

    // 0x1404ba274: mov rcx, r8
    rcx = v6327;

    // 0x1404ba27b: mov r10, r8
    r10 = v6327;

    // 0x1404ba29c: mov r9, rcx
    r9 = v6376;

    // 0x1404ba2b0: mov r8, rsi
    r8 = v6118;

    // 0x1404ba2b3: xor r8, rdi
    r8 = v6396;

    // 0x1404ba2ba: mov rcx, r8
    rcx = v6407;

    // 0x1404ba2c1: mov r10, r8
    r10 = v6407;

    // 0x1404ba2ff: mov rsi, rax
    rsi = v6511;

    // 0x1404ba310: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4368;

    // 0x1404ba314: xor rdi, rax
    rdi = v6531;

    // 0x1404ba31b: mov rcx, rdi
    rcx = v6542;

    // 0x1404ba322: mov rdx, rdi
    rdx = v6542;

    // 0x1404ba33b: mov rax, rdx
    rax = v6582;

    // 0x1404ba358: imul rcx, rsi
    rcx = v6631;

    // 0x1404ba37e: mov rsi, r12
    rsi = v5350;

    // 0x1404ba381: mov rdx, r12
    rdx = v5350;

    // 0x1404ba384: xor rdx, rax
    rdx = v6674;

    // 0x1404ba38b: mov rcx, rdx
    rcx = v6687;

    // 0x1404ba392: mov rdi, rdx
    rdi = v6687;

    // 0x1404ba3a6: xor r12, r14
    r12 = v6716;

    // 0x1404ba3ad: mov rcx, r12
    rcx = v6725;

    // 0x1404ba3b4: mov r13, r12
    r13 = v6725;

    // 0x1404ba3e6: mov r14, rsi
    r14 = v6676;

    // 0x1404ba3e9: xor r14, rdx
    r14 = v6792;

    // 0x1404ba3f0: mov rcx, r14
    rcx = v6803;

    // 0x1404ba3f7: mov r12, r14
    r12 = v6803;

    // 0x1404ba41b: mov r8, qword ptr [rbp - 0x10]
    r8 = v2847;

    // 0x1404ba443: mov rdx, rsi
    rdx = v6676;

    // 0x1404ba446: xor rdx, rax
    rdx = v6905;

    // 0x1404ba44d: mov rcx, rdx
    rcx = v6916;

    // 0x1404ba454: mov r11, rdx
    r11 = v6916;

    // 0x1404ba47a: mov rax, rcx
    rax = v6980;

    // 0x1404ba47d: mov r9, qword ptr [rbp - 0x70]
    r9 = v5860;

    // 0x1404ba481: mov rcx, r9
    rcx = v6984;

    // 0x1404ba4a4: mov r14, rsi
    r14 = v6676;

    // 0x1404ba4a7: add r13, rsi
    r13 = v6676;

    // 0x1404ba4b8: add rcx, r11
    rcx = v7000;

    // 0x1404ba4bb: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6029;

    // 0x1404ba4ca: sub r11, rcx
    r11 = v7000;

    // 0x1404ba4cd: mov r10, r11
    r10 = v7045;

    // 0x1404ba4d0: sub r10, r14
    r10 = v7053;

    // 0x1404ba4dd: xor r14, rdx
    r14 = v7063;

    // 0x1404ba4e4: mov rcx, r14
    rcx = v7072;

    // 0x1404ba4eb: mov r12, r14
    r12 = v7072;

    // 0x1404ba50d: mov rcx, r12
    rcx = v7132;

    // 0x1404ba513: mov r14, qword ptr [rbp - 0xa0]
    r14 = v6265;

    // 0x1404ba51d: sub rcx, r15
    rcx = v7162;

    // 0x1404ba520: mov rdi, qword ptr [rbp - 8]
    rdi = v6639;

    // 0x1404ba541: add rbx, r15
    rbx = v7214;

    // 0x1404ba555: add rcx, rdx
    rcx = v7232;

    // 0x1404ba566: mov r15, qword ptr [rbp - 0x98]
    r15 = v2796;

    // 0x1404ba57d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3186;

    // 0x1404ba581: mov rax, qword ptr [rbp - 0xd8]
    rax = v4504;

    // 0x1404ba588: sub rcx, rax
    rcx = t25;

    // 0x1404ba58b: or rsi, r9
    rsi = v6984;

    // 0x1404ba58e: imul rsi, rcx
    rsi = v7288;

    // 0x1404ba592: add rax, rsi
    rax = t26;

    // 0x1404ba595: mov r9, qword ptr [rbp - 0x60]
    r9 = v3225;

    // 0x1404ba599: mov r8, r9
    r8 = v7315;

    // 0x1404ba59c: sub r8, rax
    r8 = t27;

    // 0x1404ba59f: add rdi, r8
    rdi = t28;

    // 0x1404ba5a2: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6252;

    // 0x1404ba5a6: imul rdi, rbx
    rdi = v7327;

    // 0x1404ba5aa: add rsi, rdi
    rsi = t29;

    // 0x1404ba5ad: sub rcx, rsi
    rcx = t30;

    // 0x1404ba5c2: mov r12, qword ptr [rbp - 0x58]
    r12 = v2792;

    // 0x1404ba5f1: sub rdx, rax
    rdx = t31;

    // 0x1404ba5f4: lea r8, [rax + rdi]
    r8 = t32;

    // 0x1404ba5f8: sub rdx, rdi
    rdx = t33;

    // 0x1404ba5fb: mov r14, qword ptr [rbp - 0x30]
    r14 = v6511;

    // 0x1404ba5ff: mov rdi, r14
    rdi = v7438;

    // 0x1404ba602: imul rdi, rcx
    rdi = v7349;

    // 0x1404ba606: add r8, rdi
    r8 = t34;

    // 0x1404ba609: sub rdx, rdi
    rdx = t35;

    // 0x1404ba60c: sub rcx, rdi
    rcx = t36;

    // 0x1404ba60f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6870;

    // 0x1404ba617: add r8, rdx
    r8 = v7446;

    // 0x1404ba61a: sub rcx, rdx
    rcx = v7462;

    // 0x1404ba61d: mov rax, qword ptr [rbp - 0x10]
    rax = v7103;

    // 0x1404ba625: add rcx, r8
    rcx = v7476;

    // 0x1404ba639: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3199;

    // 0x1404ba63d: sub rcx, r9
    rcx = t37;

    // 0x1404ba640: sub rcx, rdx
    rcx = t38;

    // 0x1404ba64d: add r8, rcx
    r8 = t39;

    // 0x1404ba66b: or rax, rsi
    rax = v7470;

    // 0x1404ba672: or rax, rdx
    rax = v7578;

    // 0x1404ba675: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4165;

    // 0x1404ba679: or rdi, rbx
    rdi = v7335;

    // 0x1404ba67c: or rdi, qword ptr [rbp - 0x20]
    rdi = v7612;

    // 0x1404ba680: or rdi, rax
    rdi = v7619;

    // 0x1404ba683: mov r9, rax
    r9 = v7603;

    // 0x1404ba686: or r9, qword ptr [rbp - 0x78]
    r9 = v4918;

    // 0x1404ba68a: or r9, r14
    r9 = v7438;

    // 0x1404ba68d: imul r8, r9
    r8 = v7546;

    // 0x1404ba691: add rcx, r8
    rcx = t40;

    // 0x1404ba6a2: add r8, qword ptr [rbp - 0x110]
    r8 = t41;

    // 0x1404ba6a9: mov rcx, qword ptr [rbp - 0x118]
    rcx = v2815;

    // 0x1404ba6b0: or rcx, rdx
    rcx = v7682;

    // 0x1404ba6ce: mov r12, qword ptr [rbp - 0x10]
    r12 = v7103;

    // 0x1404ba6d2: or rcx, r12
    rcx = v7684;

    // 0x1404ba6d5: imul r8, rcx
    r8 = v7674;

    // 0x1404ba6d9: add rdx, r8
    rdx = t42;

    // 0x1404ba6df: mov rax, r14
    rax = v7438;

    // 0x1404ba6ec: imul r8, rdi
    r8 = v7737;

    // 0x1404ba6fd: imul rbx, qword ptr [rbp - 0x100]
    rbx = v3212;

    // 0x1404ba705: mov r8, qword ptr [rbp - 0x108]
    r8 = v3238;

    // 0x1404ba70c: mov r14, qword ptr [rbp - 0xa8]
    r14 = v6118;

    // 0x1404ba713: sub r8, r14
    r8 = v7757;

    // 0x1404ba716: imul r8, r9
    r8 = v7761;

    // 0x1404ba71a: add r8, r14
    r8 = v7769;

    // 0x1404ba71d: mov r14, r8
    r14 = v7773;

    // 0x1404ba720: add r13, qword ptr [rbp - 0x90]
    r13 = v7030;

    // 0x1404ba741: mov r9, qword ptr [rbp - 0x80]
    r9 = v2974;

    // 0x1404ba745: xor r8, r9
    r8 = t43;

    // 0x1404ba752: imul rsi, r8
    rsi = t44;

    // 0x1404ba756: add r10, rsi
    r10 = v7821;

    // 0x1404ba761: add r13, rax
    r13 = v7840;

    // 0x1404ba764: sub r10, rax
    r10 = v7825;

    // 0x1404ba767: sub r11, rax
    r11 = v7045;

    // 0x1404ba76f: add r13, r10
    r13 = v7868;

    // 0x1404ba772: sub r11, r10
    r11 = v7860;

    // 0x1404ba779: add r11, r13
    r11 = v7872;

    // 0x1404ba78e: imul rdi, qword ptr [rbp - 0x128]
    rdi = v2955;

    // 0x1404ba796: add rdi, rsi
    rdi = v7906;

    // 0x1404ba79b: mov rax, qword ptr [rbp - 0xb0]
    rax = v6456;

    // 0x1404ba7a9: mov r13, qword ptr [rbp - 0xf8]
    r13 = v2673;

    // 0x1404ba7b0: mov rax, qword ptr [rbp - 8]
    rax = v7244;

    // 0x1404ba7b8: mov rax, qword ptr [rbp - 0x68]
    rax = v7498;

    // 0x1404ba7c0: mov rax, qword ptr [rbp - 0x48]
    rax = v7653;

    // 0x1404ba7ec: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v6292;

    // 0x1404ba7f5: mov rax, qword ptr [rbp - 0xf0]
    rax = v4609;

    // 0x1404ba7fc: or rax, qword ptr [rbp - 0x78]
    rax = v4918;

    // 0x1404ba800: or rax, qword ptr [rbp - 0xe8]
    rax = v4728;

    // 0x1404ba807: or rax, qword ptr [rbp - 0xe0]
    rax = v4830;

    // 0x1404ba80e: mov r14, qword ptr [rbp - 0x50]
    r14 = v7585;

    // 0x1404ba812: or rax, r14
    rax = v8064;

    // 0x1404ba815: or rax, rdx
    rax = v8034;

    // 0x1404ba818: mov rdx, rax
    rdx = v8073;

    // 0x1404ba833: add rdx, rax
    rdx = v8088;

    // 0x1404ba836: imul rdx, r9
    rdx = t45;

    // 0x1404ba84b: imul rax, qword ptr [rbp - 0x150]
    rax = t46;

    // 0x1404ba853: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3000;

    // 0x1404ba85a: imul rdx, rcx
    rdx = v8119;

    // 0x1404ba85e: add rdx, rax
    rdx = t47;

    // 0x1404ba872: imul rax, qword ptr [rbp - 0x138]
    rax = v8144;

    // 0x1404ba87a: imul rcx, qword ptr [rbp - 0x130]
    rcx = v3154;

    // 0x1404ba882: add rcx, rax
    rcx = t48;

    // 0x1404ba8a3: mov r11, qword ptr [rbp - 0x140]
    r11 = v3251;

    // 0x1404ba8aa: imul rax, r11
    rax = t49;

    // 0x1404ba8ae: sub rax, rdx
    rax = t50;

    // 0x1404ba8bb: add rax, rsi
    rax = t51;

    // 0x1404ba8be: mov r9, qword ptr [rbp - 0x70]
    r9 = v5860;

    // 0x1404ba8c2: imul rax, r9
    rax = v8200;

    // 0x1404ba8c6: add rax, rdx
    rax = t52;

    // 0x1404ba8c9: sub r11, rax
    r11 = t53;

    // 0x1404ba8cc: add r11, rsi
    r11 = t54;

    // 0x1404ba8dc: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2792;

    // 0x1404ba8e0: sub rbx, rax
    rbx = t55;

    // 0x1404ba8e3: add rbx, rdx
    rbx = t56;

    // 0x1404ba901: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5649;

    // 0x1404ba916: add rdx, rdi
    rdx = v8283;

    // 0x1404ba919: imul rdx, r9
    rdx = v8285;

    // 0x1404ba91d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6029;

    // 0x1404ba939: mov r15, r11
    r15 = v8230;

    // 0x1404ba940: sub rbx, rsi
    rbx = v8257;

    // 0x1404ba94d: add r11, rbx
    r11 = t57;

    // 0x1404ba950: mov r12, qword ptr [rbp - 0x28]
    r12 = v6252;

    // 0x1404ba954: imul r11, r12
    r11 = v8341;

    // 0x1404ba958: mov r10, qword ptr [rbp - 0x30]
    r10 = v6511;

    // 0x1404ba95c: or r14, r10
    r14 = v8355;

    // 0x1404ba95f: sub r15, rsi
    r15 = v8325;

    // 0x1404ba962: sub r15, r11
    r15 = t58;

    // 0x1404ba965: imul r15, r14
    r15 = v8372;

    // 0x1404ba969: add rsi, rax
    rsi = v8214;

    // 0x1404ba96c: add rsi, r11
    rsi = t59;

    // 0x1404ba979: add rax, rsi
    rax = t60;

    // 0x1404ba97c: add rax, r15
    rax = t61;

    // 0x1404ba986: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6582;

    // 0x1404ba98a: sub rsi, r8
    rsi = v8429;

    // 0x1404ba99a: imul rax, r10
    rax = v8441;

    // 0x1404ba99e: add rax, r8
    rax = v8449;

    // 0x1404ba9ae: mov r15, qword ptr [rbp - 0x18]
    r15 = v6870;

    // 0x1404ba9b6: mov r8, qword ptr [rbp - 0x38]
    r8 = v7132;

    // 0x1404ba9bd: sub r8, rsi
    r8 = v8479;

    // 0x1404ba9c0: mov r11, r8
    r11 = v8487;

    // 0x1404ba9d7: add rax, rsi
    rax = v8507;

    // 0x1404ba9e7: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7103;

    // 0x1404ba9ef: add rsi, r8
    rsi = v8525;

    // 0x1404baa07: sub rdi, r9
    rdi = v8303;

    // 0x1404baa17: imul rsi, r12
    rsi = v8574;

    // 0x1404baa2b: imul r8, r10
    r8 = v8596;

    // 0x1404baa43: sub rdi, r10
    rdi = v8608;

    // 0x1404baa57: add rax, qword ptr [rbp - 0x60]
    rax = v3225;

    // 0x1404baa5e: add rax, r9
    rax = v8660;

    // 0x1404baa67: add rax, r10
    rax = v8684;

    // 0x1404baa6a: add rax, r11
    rax = v8692;

    // 0x1404baa7e: mov r12, r13
    r12 = v7934;

    // 0x1404baa88: pop rbp
    rbp = v2057;

    // 0x140e79aba: mov rbp, rsp
    rbp = v8741;

    // 0x140e79ac4: mov rax, qword ptr [r12]
    rax = v7936;

    // 0x140e79acf: mov rax, qword ptr [r12 + 8]
    rax = v7949;

    // 0x140e79ad8: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x140e79ae0: mov r8, r12
    r8 = v8726;

    // 0x140e79ae3: mov r12, qword ptr [r12 + 0x198]
    r12 = v8539;

    // 0x140e79b0a: mov r9, rcx
    r9 = v8821;

    // 0x140e79b39: mov rdi, rcx
    rdi = v8883;

    // 0x140e79b4d: mov rcx, rax
    rcx = v8900;

    // 0x140e79b60: mov rcx, rdi
    rcx = v8885;

    // 0x140e79b63: or rcx, r9
    rcx = v8823;

    // 0x140e79b66: imul rdx, rcx
    rdx = v8920;

    // 0x140e79b70: mov rbx, r8
    rbx = v8791;

    // 0x140e79b7a: mov rdx, qword ptr [r8 + 0x30]
    rdx = v7962;

    // 0x140e79b91: mov r14, qword ptr [r8 + 0x50]
    r14 = v7720;

    // 0x140e79b9c: mov r10, qword ptr [r8 + 0x88]
    r10 = v7753;

    // 0x140e79ba7: mov rdx, qword ptr [r8 + 0xc0]
    rdx = v2390;

    // 0x140e79bb5: mov rdx, qword ptr [r8 + 0xe8]
    rdx = v7781;

    // 0x140e79bc0: mov rdx, qword ptr [r8 + 0xf0]
    rdx = v7892;

    // 0x140e79bce: mov r11, qword ptr [r8 + 0xf8]
    r11 = v7910;

    // 0x140e79bdc: mov r9, qword ptr [r8 + 0x100]
    r9 = v8098;

    // 0x140e79bea: mov rdx, qword ptr [r8 + 0x120]
    rdx = v8125;

    // 0x140e79c00: mov r15, qword ptr [rbx + 0x150]
    r15 = v8154;

    // 0x140e79c0e: mov rdx, qword ptr [rbx + 0x158]
    rdx = v2059;

    // 0x140e79c1c: mov r8, qword ptr [rbx + 0x170]
    r8 = v8410;

    // 0x140e79c42: mov r8, rax
    r8 = v8900;

    // 0x140e79c55: imul r9, rcx
    r9 = v9177;

    // 0x140e79c7a: mov r8, rax
    r8 = v8900;

    // 0x140e79c8d: imul r9, rcx
    r9 = v9239;

    // 0x140e79cb2: mov r8, rax
    r8 = v8900;

    // 0x140e79cc5: imul r9, rcx
    r9 = v9301;

    // 0x140e79cdd: mov r11, rdi
    r11 = v8985;

    // 0x140e79ced: mov r8, rax
    r8 = v8900;

    // 0x140e79d00: imul r9, rcx
    r9 = v9365;

    // 0x140e79d25: mov r8, rax
    r8 = v8900;

    // 0x140e79d38: imul r9, rcx
    r9 = v9427;

    // 0x140e79d5d: mov r8, rax
    r8 = v8900;

    // 0x140e79d70: imul r9, rcx
    r9 = v9489;

    // 0x140e79d84: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9078;

    // 0x140e79d99: mov rsi, rax
    rsi = v8900;

    // 0x140e79dac: imul r8, rcx
    r8 = v9553;

    // 0x140e79dd1: mov rsi, rax
    rsi = v8900;

    // 0x140e79de4: imul r8, rcx
    r8 = v9615;

    // 0x140e79e09: mov rsi, rax
    rsi = v8900;

    // 0x140e79e29: mov r10, r13
    r10 = v8789;

    // 0x140e79e49: imul r8, rcx
    r8 = v9685;

    // 0x140e79e5e: mov rdi, qword ptr [rbp - 0x88]
    rdi = v9013;

    // 0x140e79e6f: mov r8, rbx
    r8 = v9766;

    // 0x140e79e82: imul r9, rcx
    r9 = v9780;

    // 0x140e79ea4: mov rsi, rax
    rsi = v8900;

    // 0x140e79eb7: imul r8, rcx
    r8 = v9834;

    // 0x140e79ee9: mov r9, r8
    r9 = v9873;

    // 0x140e79f00: mov rsi, rax
    rsi = v8900;

    // 0x140e79f13: imul r8, rcx
    r8 = v9928;

    // 0x140e79f4c: imul r8, rcx
    r8 = v9999;

    // 0x140e79f92: mov rax, r13
    rax = v8789;

    // 0x140e79f9c: mov r8, rbx
    r8 = v9766;

    // 0x140e79fdf: mov r14, qword ptr [rbp - 0x20]
    r14 = v8821;

    // 0x140e79fe3: imul rsi, r14
    rsi = v10120;

    // 0x140e79ff2: imul r9, qword ptr [rbp - 0x10]
    r9 = v10147;

    // 0x140e7a01b: mov r9, rdi
    r9 = v9756;

    // 0x140e7a031: mov rdi, r11
    rdi = v9342;

    // 0x140e7a034: mov rdx, r11
    rdx = v9342;

    // 0x140e7a03e: mov rcx, rdx
    rcx = v10280;

    // 0x140e7a045: mov rsi, rdx
    rsi = v10280;

    // 0x140e7a06d: mov rdx, r11
    rdx = v9342;

    // 0x140e7a077: mov rcx, rdx
    rcx = v10341;

    // 0x140e7a07e: mov r9, rdx
    r9 = v10341;

    // 0x140e7a0a9: mov r10, r11
    r10 = v9342;

    // 0x140e7a0b3: mov rcx, r10
    rcx = v10409;

    // 0x140e7a0ba: mov rax, r10
    rax = v10409;

    // 0x140e7a0d8: mov r10, r11
    r10 = v9342;

    // 0x140e7a0e9: mov rcx, r10
    rcx = v10478;

    // 0x140e7a0f0: mov r11, r10
    r11 = v10478;

    // 0x140e7a11e: imul r13, r14
    r13 = v10224;

    // 0x140e7a126: imul rbx, r14
    rbx = v10311;

    // 0x140e7a147: mov r10, rdi
    r10 = v10269;

    // 0x140e7a151: mov rcx, r10
    rcx = v10608;

    // 0x140e7a158: mov r11, r10
    r11 = v10608;

    // 0x140e7a15f: shr r11, cl
    r11 = v10623;

    // 0x140e7a1c3: mov rsi, qword ptr [rbp - 0x30]
    rsi = v9000;

    // 0x140e7a1c7: mov r9, rsi
    r9 = v10742;

    // 0x140e7a1ca: xor r9, rax
    r9 = t62;

    // 0x140e7a1cd: imul r9, rax
    r9 = t63;

    // 0x140e7a1d1: mov rcx, r9
    rcx = v10753;

    // 0x140e7a1d4: shr rcx, 0x3c
    rcx = t64;

    // 0x140e7a1d8: mov r14, r9
    r14 = v10753;

    // 0x140e7a1db: shr r14, 0x20
    r14 = t65;

    // 0x140e7a1df: shr r14, cl
    r14 = t66;

    // 0x140e7a1e2: xor r14, r9
    r14 = t67;

    // 0x140e7a1e5: imul r14, rax
    r14 = t68;

    // 0x140e7a1f3: mov r9, rsi
    r9 = v10742;

    // 0x140e7a1f6: xor r9, rax
    r9 = t69;

    // 0x140e7a1f9: imul r9, rax
    r9 = t70;

    // 0x140e7a1fd: mov rcx, r9
    rcx = v10804;

    // 0x140e7a200: shr rcx, 0x3c
    rcx = t71;

    // 0x140e7a204: mov r11, r9
    r11 = v10804;

    // 0x140e7a207: shr r11, 0x20
    r11 = t72;

    // 0x140e7a20b: shr r11, cl
    r11 = t73;

    // 0x140e7a20e: xor r11, r9
    r11 = t74;

    // 0x140e7a211: imul r11, rax
    r11 = t75;

    // 0x140e7a228: sub r9, r8
    r9 = v10864;

    // 0x140e7a22b: imul r9, rax
    r9 = v10866;

    // 0x140e7a22f: xor r14, r11
    r14 = t76;

    // 0x140e7a23e: xor rdx, r14
    rdx = t77;

    // 0x140e7a241: setne al
    rax = t78;

    // 0x140e7a255: mov rax, rsi
    rax = v10742;

    // 0x140e7a258: xor rax, r10
    rax = t79;

    // 0x140e7a25b: imul rax, r10
    rax = t80;

    // 0x140e7a25f: mov rcx, rax
    rcx = v10925;

    // 0x140e7a262: shr rcx, 0x3c
    rcx = t81;

    // 0x140e7a266: mov r14, rax
    r14 = v10925;

    // 0x140e7a269: shr r14, 0x20
    r14 = t82;

    // 0x140e7a26d: shr r14, cl
    r14 = t83;

    // 0x140e7a270: xor r14, rax
    r14 = t84;

    // 0x140e7a273: imul r14, r10
    r14 = t85;

    // 0x140e7a277: xor r14, r11
    r14 = t86;

    // 0x140e7a286: xor r10, r14
    r10 = t87;

    // 0x140e7a289: setne al
    rax = t88;

    // 0x140e7a29d: mov rax, rsi
    rax = v10742;

    // 0x140e7a2a0: xor rax, rdi
    rax = t89;

    // 0x140e7a2a3: imul rax, rdi
    rax = t90;

    // 0x140e7a2a7: mov rcx, rax
    rcx = v11012;

    // 0x140e7a2aa: shr rcx, 0x3c
    rcx = t91;

    // 0x140e7a2ae: mov r14, rax
    r14 = v11012;

    // 0x140e7a2b1: shr r14, 0x20
    r14 = t92;

    // 0x140e7a2b5: shr r14, cl
    r14 = t93;

    // 0x140e7a2b8: xor r14, rax
    r14 = t94;

    // 0x140e7a2bb: imul r14, rdi
    r14 = t95;

    // 0x140e7a2bf: xor r14, r11
    r14 = t96;

    // 0x140e7a2ce: xor rax, r14
    rax = t97;

    // 0x140e7a2d1: setne cl
    rcx = t98;

    // 0x140e7a2d8: or r10, rdx
    r10 = t99;

    // 0x140e7a2dd: or r10, rax
    r10 = t100;

    // 0x140e7a2e0: sete cl
    rcx = t101;

    // 0x140e7a2e3: mov rdi, rcx
    rdi = v11109;

    // 0x140e7a2f0: xor rsi, rax
    rsi = t102;

    // 0x140e7a2f3: imul rsi, rax
    rsi = t103;

    // 0x140e7a2f7: mov rcx, rsi
    rcx = v11122;

    // 0x140e7a2fa: shr rcx, 0x3c
    rcx = t104;

    // 0x140e7a2fe: mov r10, rsi
    r10 = v11122;

    // 0x140e7a301: shr r10, 0x20
    r10 = t105;

    // 0x140e7a305: shr r10, cl
    r10 = t106;

    // 0x140e7a308: and edi, ebx
    rdi = t107;

    // 0x140e7a311: xor r10, rsi
    r10 = t108;

    // 0x140e7a314: imul r10, rax
    r10 = t109;

    // 0x140e7a318: xor r10, r11
    r10 = t110;

    // 0x140e7a322: add r9, r8
    r9 = v10874;

    // 0x140e7a325: mov rax, r10
    rax = v11181;

    // 0x140e7a328: sub rax, r9
    rax = t111;

    // 0x140e7a335: add rcx, rax
    rcx = t112;

    // 0x140e7a338: imul rcx, rdi
    rcx = t113;

    // 0x140e7a33c: add rcx, r9
    rcx = t114;

    // 0x140e7a33f: mov r11, rcx
    r11 = v11231;

    // 0x140e7a34c: mov r10, qword ptr [rbp - 0x28]
    r10 = v9026;

    // 0x140e7a350: mov rdx, r10
    rdx = v11243;

    // 0x140e7a353: xor rdx, rax
    rdx = t115;

    // 0x140e7a356: imul rdx, rax
    rdx = t116;

    // 0x140e7a35a: mov rcx, rdx
    rcx = v11254;

    // 0x140e7a35d: shr rcx, 0x3c
    rcx = t117;

    // 0x140e7a361: mov rsi, rdx
    rsi = v11254;

    // 0x140e7a364: shr rsi, 0x20
    rsi = t118;

    // 0x140e7a368: shr rsi, cl
    rsi = t119;

    // 0x140e7a36b: xor rsi, rdx
    rsi = t120;

    // 0x140e7a378: mov r8, r10
    r8 = v11243;

    // 0x140e7a37b: xor r8, rdi
    r8 = t121;

    // 0x140e7a37e: imul r8, rdi
    r8 = t122;

    // 0x140e7a382: mov rcx, r8
    rcx = v11301;

    // 0x140e7a385: shr rcx, 0x3c
    rcx = t123;

    // 0x140e7a389: mov rdx, r8
    rdx = v11301;

    // 0x140e7a38c: shr rdx, 0x20
    rdx = t124;

    // 0x140e7a390: shr rdx, cl
    rdx = t125;

    // 0x140e7a393: imul rsi, rax
    rsi = t126;

    // 0x140e7a397: xor rdx, r8
    rdx = t127;

    // 0x140e7a39a: imul rdx, rdi
    rdx = t128;

    // 0x140e7a39e: xor rdx, rsi
    rdx = t129;

    // 0x140e7a3ab: mov rdi, r10
    rdi = v11243;

    // 0x140e7a3ae: xor rdi, rax
    rdi = t130;

    // 0x140e7a3b1: imul rdi, rax
    rdi = t131;

    // 0x140e7a3b5: mov rcx, rdi
    rcx = v11363;

    // 0x140e7a3b8: shr rcx, 0x3c
    rcx = t132;

    // 0x140e7a3bc: mov r8, rdi
    r8 = v11363;

    // 0x140e7a3bf: shr r8, 0x20
    r8 = t133;

    // 0x140e7a3c3: shr r8, cl
    r8 = t134;

    // 0x140e7a3d0: xor rcx, rdx
    rcx = t135;

    // 0x140e7a3d3: mov r9, rcx
    r9 = v11394;

    // 0x140e7a3dd: xor r8, rdi
    r8 = t136;

    // 0x140e7a3e0: imul r8, rax
    r8 = t137;

    // 0x140e7a3e4: xor r8, rsi
    r8 = t138;

    // 0x140e7a3f1: xor rax, r8
    rax = t139;

    // 0x140e7a3f4: mov r8, rax
    r8 = v11434;

    // 0x140e7a408: mov rdx, r10
    rdx = v11243;

    // 0x140e7a40b: xor rdx, rax
    rdx = t140;

    // 0x140e7a40e: imul rdx, rax
    rdx = t141;

    // 0x140e7a412: mov rcx, rdx
    rcx = v11465;

    // 0x140e7a415: shr rcx, 0x3c
    rcx = t142;

    // 0x140e7a419: mov rdi, rdx
    rdi = v11465;

    // 0x140e7a41c: shr rdi, 0x20
    rdi = t143;

    // 0x140e7a420: shr rdi, cl
    rdi = t144;

    // 0x140e7a423: xor rdi, rdx
    rdi = t145;

    // 0x140e7a426: imul rdi, rax
    rdi = t146;

    // 0x140e7a42a: xor rdi, rsi
    rdi = t147;

    // 0x140e7a437: xor rax, rdi
    rax = t148;

    // 0x140e7a43a: mov rdx, rax
    rdx = v11514;

    // 0x140e7a450: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8853;

    // 0x140e7a463: mov r12, r11
    r12 = v11239;

    // 0x140e7a466: sub r14, r11
    r14 = t149;

    // 0x140e7a470: imul r14, rax
    r14 = v11573;

    // 0x140e7a474: mov rax, r8
    rax = v11441;

    // 0x140e7a477: or rax, r9
    rax = t150;

    // 0x140e7a47d: or rax, rdx
    rax = t151;

    // 0x140e7a480: sete r13b
    r13 = t152;

    // 0x140e7a48e: mov r9, r10
    r9 = v11243;

    // 0x140e7a491: xor r9, rdx
    r9 = t153;

    // 0x140e7a494: imul r9, rdx
    r9 = t154;

    // 0x140e7a498: mov rcx, r9
    rcx = v11634;

    // 0x140e7a49b: shr rcx, 0x3c
    rcx = t155;

    // 0x140e7a49f: mov rax, r9
    rax = v11634;

    // 0x140e7a4a2: shr rax, 0x20
    rax = t156;

    // 0x140e7a4a6: shr rax, cl
    rax = t157;

    // 0x140e7a4a9: and r13d, edi
    r13 = t158;

    // 0x140e7a4b0: xor rax, r9
    rax = t159;

    // 0x140e7a4b3: imul rax, rdx
    rax = t160;

    // 0x140e7a4b7: xor rax, rsi
    rax = t161;

    // 0x140e7a4ba: sub rax, r11
    rax = t162;

    // 0x140e7a4c4: sub rax, r14
    rax = t163;

    // 0x140e7a4d1: mov rbx, qword ptr [rbp - 0x98]
    rbx = v9117;

    // 0x140e7a4d8: mov rdi, rbx
    rdi = v11729;

    // 0x140e7a4db: xor rdi, rdx
    rdi = t164;

    // 0x140e7a4de: imul rdi, rdx
    rdi = t165;

    // 0x140e7a4e2: mov rcx, rdi
    rcx = v11740;

    // 0x140e7a4e5: shr rcx, 0x3c
    rcx = t166;

    // 0x140e7a4e9: mov r15, rdi
    r15 = v11740;

    // 0x140e7a4ec: shr r15, 0x20
    r15 = t167;

    // 0x140e7a4f0: shr r15, cl
    r15 = t168;

    // 0x140e7a4fd: add r10, rax
    r10 = t169;

    // 0x140e7a500: xor r15, rdi
    r15 = t170;

    // 0x140e7a503: imul r15, rdx
    r15 = t171;

    // 0x140e7a511: mov rdx, rbx
    rdx = v11729;

    // 0x140e7a514: xor rdx, rax
    rdx = t172;

    // 0x140e7a517: imul rdx, rax
    rdx = t173;

    // 0x140e7a51b: mov rcx, rdx
    rcx = v11801;

    // 0x140e7a51e: shr rcx, 0x3c
    rcx = t174;

    // 0x140e7a522: mov r11, rdx
    r11 = v11801;

    // 0x140e7a525: shr r11, 0x20
    r11 = t175;

    // 0x140e7a529: shr r11, cl
    r11 = t176;

    // 0x140e7a52c: xor r11, rdx
    r11 = t177;

    // 0x140e7a52f: imul r11, rax
    r11 = t178;

    // 0x140e7a533: xor r15, r11
    r15 = t179;

    // 0x140e7a540: xor rdx, r15
    rdx = t180;

    // 0x140e7a54d: mov rdi, rbx
    rdi = v11729;

    // 0x140e7a550: xor rdi, rax
    rdi = t181;

    // 0x140e7a553: imul rdi, rax
    rdi = t182;

    // 0x140e7a557: mov rcx, rdi
    rcx = v11868;

    // 0x140e7a55a: shr rcx, 0x3c
    rcx = t183;

    // 0x140e7a55e: mov r8, rdi
    r8 = v11868;

    // 0x140e7a561: shr r8, 0x20
    r8 = t184;

    // 0x140e7a565: shr r8, cl
    r8 = t185;

    // 0x140e7a568: xor r8, rdi
    r8 = t186;

    // 0x140e7a56b: imul r8, rax
    r8 = t187;

    // 0x140e7a56f: xor r8, r11
    r8 = t188;

    // 0x140e7a57c: xor rcx, r8
    rcx = t189;

    // 0x140e7a57f: imul r10, r13
    r10 = t190;

    // 0x140e7a583: mov rax, qword ptr [rbp - 0x60]
    rax = v8793;

    // 0x140e7a589: mov r9, qword ptr [rbp - 0x20]
    r9 = v8821;

    // 0x140e7a590: lea r15, [r14 + r10]
    r15 = t191;

    // 0x140e7a594: add r15, r12
    r15 = t192;

    // 0x140e7a5a1: sub rsi, r15
    rsi = t193;

    // 0x140e7a5ac: imul rsi, rax
    rsi = v11953;

    // 0x140e7a5b0: or rcx, rdx
    rcx = t194;

    // 0x140e7a5b3: sete dl
    rdx = t195;

    // 0x140e7a5c0: mov rax, rbx
    rax = v11729;

    // 0x140e7a5c3: xor rax, rdi
    rax = t196;

    // 0x140e7a5c6: imul rax, rdi
    rax = t197;

    // 0x140e7a5ca: mov rcx, rax
    rcx = v11998;

    // 0x140e7a5cd: shr rcx, 0x3c
    rcx = t198;

    // 0x140e7a5d1: mov r8, rax
    r8 = v11998;

    // 0x140e7a5d4: shr r8, 0x20
    r8 = t199;

    // 0x140e7a5d8: shr r8, cl
    r8 = t200;

    // 0x140e7a5db: mov rcx, qword ptr [rbp - 0x50]
    rcx = v10195;

    // 0x140e7a5df: mov r12, qword ptr [rbp - 0x40]
    r12 = v10543;

    // 0x140e7a5e3: mov r13, qword ptr [rbp - 0xf0]
    r13 = v10562;

    // 0x140e7a5ee: and dl, r9b
    rdx = t201;

    // 0x140e7a5f1: xor r8, rax
    r8 = t202;

    // 0x140e7a5f4: imul r8, rdi
    r8 = t203;

    // 0x140e7a5f8: xor r8, r11
    r8 = t204;

    // 0x140e7a60d: sete cl
    rcx = t205;

    // 0x140e7a610: movzx eax, dl
    rax = t206;

    // 0x140e7a613: and ecx, eax
    rcx = t207;

    // 0x140e7a615: mov r8, rcx
    r8 = v12088;

    // 0x140e7a622: xor rbx, rax
    rbx = t208;

    // 0x140e7a625: imul rbx, rax
    rbx = t209;

    // 0x140e7a629: mov rcx, rbx
    rcx = v12106;

    // 0x140e7a62c: shr rcx, 0x3c
    rcx = t210;

    // 0x140e7a630: mov rdi, rbx
    rdi = v12106;

    // 0x140e7a633: shr rdi, 0x20
    rdi = t211;

    // 0x140e7a637: shr rdi, cl
    rdi = t212;

    // 0x140e7a63a: xor rdi, rbx
    rdi = t213;

    // 0x140e7a63d: imul rdi, rax
    rdi = t214;

    // 0x140e7a641: xor rdi, r11
    rdi = t215;

    // 0x140e7a648: mov rax, rdi
    rax = v12146;

    // 0x140e7a64b: sub rax, qword ptr [rbp - 0xc8]
    rax = t216;

    // 0x140e7a652: sub rax, r14
    rax = t217;

    // 0x140e7a655: sub rax, r10
    rax = t218;

    // 0x140e7a658: sub rax, rsi
    rax = t219;

    // 0x140e7a665: add rcx, rax
    rcx = t220;

    // 0x140e7a668: add r15, qword ptr [rbp - 0xc0]
    r15 = t221;

    // 0x140e7a66f: add r15, rsi
    r15 = t222;

    // 0x140e7a67c: add rax, r15
    rax = t223;

    // 0x140e7a67f: imul rcx, r8
    rcx = t224;

    // 0x140e7a683: mov r13, r8
    r13 = v12095;

    // 0x140e7a686: add rax, rcx
    rax = t225;

    // 0x140e7a68d: mov r15, qword ptr [rbp - 0xd0]
    r15 = v11152;

    // 0x140e7a694: mov rax, r15
    rax = v12259;

    // 0x140e7a697: mov r11, qword ptr [rbp - 0x38]
    r11 = v8776;

    // 0x140e7a69b: imul rax, r11
    rax = t226;

    // 0x140e7a6a9: imul rcx, rax
    rcx = t227;

    // 0x140e7a6b7: imul rsi, rax
    rsi = t228;

    // 0x140e7a6da: sub rsi, r11
    rsi = t229;

    // 0x140e7a6dd: add rax, rsi
    rax = t230;

    // 0x140e7a6e0: mov r9, qword ptr [rbp - 0x68]
    r9 = v11581;

    // 0x140e7a6e4: imul rax, r9
    rax = v12305;

    // 0x140e7a6e8: mov rbx, qword ptr [rbp - 0x48]
    rbx = v10046;

    // 0x140e7a6ec: add rbx, rsi
    rbx = t231;

    // 0x140e7a6ef: sub rbx, rax
    rbx = t232;

    // 0x140e7a6f2: mov r14, qword ptr [rbp - 0x10]
    r14 = v11664;

    // 0x140e7a6f6: imul rbx, r14
    rbx = t233;

    // 0x140e7a704: mov r10, qword ptr [rbp - 0x60]
    r10 = v8793;

    // 0x140e7a70b: mov rdi, qword ptr [rbp - 0x90]
    rdi = v8789;

    // 0x140e7a715: add r8, rsi
    r8 = t234;

    // 0x140e7a718: sub r8, rax
    r8 = t235;

    // 0x140e7a71b: sub r8, rbx
    r8 = t236;

    // 0x140e7a728: add rdx, r8
    rdx = t237;

    // 0x140e7a739: add r8, rsi
    r8 = t238;

    // 0x140e7a73c: mov r12, qword ptr [rbp - 0x28]
    r12 = v11961;

    // 0x140e7a740: imul rdx, r12
    rdx = v12390;

    // 0x140e7a744: sub r8, rax
    r8 = t239;

    // 0x140e7a747: sub r8, rbx
    r8 = t240;

    // 0x140e7a74a: sub r8, rdx
    r8 = t241;

    // 0x140e7a757: add rsi, r8
    rsi = t242;

    // 0x140e7a75a: add rcx, r11
    rcx = t243;

    // 0x140e7a75d: add rcx, rax
    rcx = t244;

    // 0x140e7a760: add rcx, rbx
    rcx = t245;

    // 0x140e7a763: add rcx, rdx
    rcx = t246;

    // 0x140e7a766: mov rbx, r13
    rbx = v12238;

    // 0x140e7a769: imul rsi, r13
    rsi = t247;

    // 0x140e7a76d: add rcx, rsi
    rcx = t248;

    // 0x140e7a770: mov rax, qword ptr [rbp - 0xf8]
    rax = v10988;

    // 0x140e7a777: or rax, qword ptr [rbp - 0x100]
    rax = t249;

    // 0x140e7a77e: mov rdi, qword ptr [rbp - 0x58]
    rdi = v11075;

    // 0x140e7a782: or rdi, rax
    rdi = t250;

    // 0x140e7a785: or rdi, qword ptr [rbp - 0x108]
    rdi = v12509;

    // 0x140e7a79a: mov rax, qword ptr [rbp - 0xa8]
    rax = v8970;

    // 0x140e7a7a1: imul rsi, rax
    rsi = t251;

    // 0x140e7a7a5: mov r13, r14
    r13 = v12337;

    // 0x140e7a7a8: or r13, r9
    r13 = t252;

    // 0x140e7a7ab: or rdi, r13
    rdi = t253;

    // 0x140e7a7ae: mov r8, rdi
    r8 = v12542;

    // 0x140e7a7b1: mov r14, rdi
    r14 = v12542;

    // 0x140e7a7b4: imul r8, rax
    r8 = t254;

    // 0x140e7a7b8: mov rdi, rax
    rdi = v12527;

    // 0x140e7a7c9: imul rax, r8
    rax = t255;

    // 0x140e7a7cd: add rax, rsi
    rax = t256;

    // 0x140e7a7d0: imul r8, rdx
    r8 = t257;

    // 0x140e7a7d4: imul r9, rdi
    r9 = t258;

    // 0x140e7a7d8: add r8, r9
    r8 = t259;

    // 0x140e7a7db: mov edx, dword ptr [rbp - 0xb8]
    rdx = t260;

    // 0x140e7a7eb: imul r9, rdx
    r9 = t261;

    // 0x140e7a7ef: lea rsi, [r8 + rdx]
    rsi = t262;

    // 0x140e7a7f3: add r9, r8
    r9 = t263;

    // 0x140e7a7f6: imul rsi, r12
    rsi = v12600;

    // 0x140e7a7fa: sub r9, rsi
    r9 = t264;

    // 0x140e7a7fd: add rsi, rax
    rsi = t265;

    // 0x140e7a800: imul r9, rbx
    r9 = t266;

    // 0x140e7a804: add rsi, r9
    rsi = t267;

    // 0x140e7a814: mov rdi, qword ptr [rbp - 0x110]
    rdi = v9342;

    // 0x140e7a82b: mov rdi, r13
    rdi = v12535;

    // 0x140e7a82e: or rdi, r12
    rdi = t268;

    // 0x140e7a835: mov r10, qword ptr [rbp - 0x70]
    r10 = v10846;

    // 0x140e7a839: or r10, r15
    r10 = t269;

    // 0x140e7a83c: mov r9, r15
    r9 = v12259;

    // 0x140e7a843: or r10, rbx
    r10 = t270;

    // 0x140e7a846: or r10, rdi
    r10 = t271;

    // 0x140e7a849: imul r10, rdx
    r10 = t272;

    // 0x140e7a85a: add r8, r10
    r8 = t273;

    // 0x140e7a85d: mov r15, r12
    r15 = v12412;

    // 0x140e7a860: or r15, rbx
    r15 = t274;

    // 0x140e7a863: or r14, r15
    r14 = t275;

    // 0x140e7a874: imul rax, r14
    rax = t276;

    // 0x140e7a882: add rdx, rax
    rdx = t277;

    // 0x140e7a885: imul rdx, qword ptr [rbp - 0x128]
    rdx = t278;

    // 0x140e7a88d: mov r14, qword ptr [rbp - 0xd8]
    r14 = v11514;

    // 0x140e7a894: or r14, qword ptr [rbp - 0xe0]
    r14 = t279;

    // 0x140e7a89b: mov rax, qword ptr [rbp - 0x78]
    rax = v9130;

    // 0x140e7a89f: mov rbx, qword ptr [rbp - 0x30]
    rbx = v9000;

    // 0x140e7a8a3: sub rbx, rax
    rbx = t280;

    // 0x140e7a8b2: mov rdi, qword ptr [rbp - 0x138]
    rdi = v8883;

    // 0x140e7a8bc: or r14, qword ptr [rbp - 0xe8]
    r14 = t281;

    // 0x140e7a8c3: mov r12, qword ptr [rbp - 0xa0]
    r12 = v8791;

    // 0x140e7a8ca: mov r14, qword ptr [rbp - 0x20]
    r14 = v12240;

    // 0x140e7a8e6: setne dl
    rdx = t282;

    // 0x140e7a8e9: or dl, dil
    rdx = t282;

    // 0x140e7a8ec: and dl, r10b
    rdx = t283;

    // 0x140e7a8ef: or r11, rdi
    r11 = v12828;

    // 0x140e7a8f2: mov r10, r9
    r10 = v12700;

    // 0x140e7a8f5: mov rsi, r9
    rsi = v12700;

    // 0x140e7a8f8: mov r9, qword ptr [rbp - 0xb0]
    r9 = v9065;

    // 0x140e7a8ff: imul rsi, r9
    rsi = t284;

    // 0x140e7a903: mov r8, rsi
    r8 = v12932;

    // 0x140e7a90a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8776;

    // 0x140e7a90e: sub rdi, r9
    rdi = t285;

    // 0x140e7a91b: imul rsi, r8
    rsi = t286;

    // 0x140e7a91f: add rdi, rsi
    rdi = t287;

    // 0x140e7a922: mov rcx, rdi
    rcx = v12965;

    // 0x140e7a92f: imul rdi, r9
    rdi = t288;

    // 0x140e7a933: add rdi, rsi
    rdi = t289;

    // 0x140e7a940: mov r14, qword ptr [rbp - 0x90]
    r14 = v8789;

    // 0x140e7a94b: mov rax, qword ptr [rbp - 0x80]
    rax = v9091;

    // 0x140e7a94f: sub rsi, rax
    rsi = v12993;

    // 0x140e7a95f: imul r8, qword ptr [rbp - 0x68]
    r8 = v13009;

    // 0x140e7a964: mov rsi, qword ptr [rbp - 0x18]
    rsi = v9950;

    // 0x140e7a968: sub rsi, rax
    rsi = v13021;

    // 0x140e7a96e: mov r9, qword ptr [rbp - 0x10]
    r9 = v11664;

    // 0x140e7a972: imul rsi, r9
    rsi = t290;

    // 0x140e7a976: add rsi, r8
    rsi = t291;

    // 0x140e7a979: or r11, r9
    r11 = v13039;

    // 0x140e7a97c: or r11, r15
    r11 = t292;

    // 0x140e7a97f: imul rcx, r13
    rcx = t293;

    // 0x140e7a987: sub rdi, rcx
    rdi = t294;

    // 0x140e7a98a: imul rdi, r15
    rdi = t295;

    // 0x140e7a98e: add rax, rsi
    rax = v13045;

    // 0x140e7a995: neg rsi
    rsi = t296;

    // 0x140e7a998: imul rsi, r15
    rsi = t297;

    // 0x140e7a9a0: movzx r9d, dl
    r9 = t298;

    // 0x140e7a9a4: or r15, r9
    r15 = t299;

    // 0x140e7a9a7: imul r15, rbx
    r15 = t300;

    // 0x140e7a9ab: add r15, qword ptr [rbp - 0x78]
    r15 = t301;

    // 0x140e7a9e0: imul r11, r8
    r11 = t302;

    // 0x140e7a9f1: add rsi, r11
    rsi = t303;

    // 0x140e7a9fc: mov rbx, r12
    rbx = v12844;

    // 0x140e7a9ff: mov rax, r10
    rax = v12926;

    // 0x140e7aa02: mov r8, r10
    r8 = v12926;

    // 0x140e7aa05: mov rcx, qword ptr [rbp - 0x148]
    rcx = v9039;

    // 0x140e7aa2c: mov rax, qword ptr [rbp - 0x130]
    rax = v9873;

    // 0x140e7aa33: sub rax, rcx
    rax = v13249;

    // 0x140e7aa36: add rax, rsi
    rax = v13251;

    // 0x140e7aa39: imul rax, r13
    rax = t304;

    // 0x140e7aa3d: add rdx, rcx
    rdx = v13231;

    // 0x140e7aa40: add rdx, rax
    rdx = v13267;

    // 0x140e7aa43: sub rsi, rax
    rsi = t305;

    // 0x140e7aa54: add rax, rsi
    rax = v13287;

    // 0x140e7aa57: mov r11, qword ptr [rbp - 0x28]
    r11 = v11961;

    // 0x140e7aa5b: imul rsi, r11
    rsi = v13287;

    // 0x140e7aa5f: add rdx, rsi
    rdx = t306;

    // 0x140e7aa65: mov r12, qword ptr [rbp - 0x40]
    r12 = v12484;

    // 0x140e7aa6d: add rax, rdx
    rax = v13315;

    // 0x140e7aa95: mov r10, qword ptr [rbp - 0x120]
    r10 = v10669;

    // 0x140e7aac4: add rax, rsi
    rax = v13362;

    // 0x140e7aad9: add rsi, r10
    rsi = v13400;

    // 0x140e7aadc: mov r15, qword ptr [rbp - 0x70]
    r15 = v10846;

    // 0x140e7aae4: add rax, rsi
    rax = v13420;

    // 0x140e7aae7: sub r10, rsi
    r10 = v13400;

    // 0x140e7aafc: add rdx, qword ptr [rbp - 0xb8]
    rdx = v9052;

    // 0x140e7ab03: add rsi, r10
    rsi = v13432;

    // 0x140e7ab06: add rdx, r10
    rdx = v13450;

    // 0x140e7ab09: mov r10, r8
    r10 = v13229;

    // 0x140e7ab10: add rax, rsi
    rax = v13476;

    // 0x140e7ab13: sub rdx, rsi
    rdx = v13466;

    // 0x140e7ab16: mov rsi, qword ptr [rbp - 0x48]
    rsi = v12673;

    // 0x140e7ab1a: or rsi, r12
    rsi = t307;

    // 0x140e7ab1d: imul rdx, rsi
    rdx = t308;

    // 0x140e7ab21: add rdx, rax
    rdx = v13505;

    // 0x140e7ab35: imul rax, qword ptr [rbp - 0x30]
    rax = t309;

    // 0x140e7ab3a: add rax, qword ptr [rbp - 0xb0]
    rax = t310;

    // 0x140e7ab41: add rax, qword ptr [rbp - 0x38]
    rax = t311;

    // 0x140e7ab45: add rdi, rax
    rdi = t312;

    // 0x140e7ab4f: mov rax, qword ptr [rbp - 0x18]
    rax = v13121;

    // 0x140e7ab53: add rax, qword ptr [rbp - 0x80]
    rax = t313;

    // 0x140e7ab68: imul rax, qword ptr [rbp - 0x58]
    rax = t314;

    // 0x140e7ab77: add rdx, rax
    rdx = t315;

    // 0x140e7ab7a: imul rdx, qword ptr [rbp - 0x150]
    rdx = t316;

    // 0x140e7ab93: mov rdx, qword ptr [rbp - 0x98]
    rdx = v9117;

    // 0x140e7ab9a: imul rax, rdx
    rax = t317;

    // 0x140e7ab9e: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8970;

    // 0x140e7aba5: sub rdx, rsi
    rdx = t318;

    // 0x140e7aba8: mov r13, r11
    r13 = v13309;

    // 0x140e7abab: or r9, r11
    r9 = t319;

    // 0x140e7abae: imul r9, rdx
    r9 = t320;

    // 0x140e7abb2: sub rax, rsi
    rax = t321;

    // 0x140e7abb5: sub rax, r9
    rax = t322;

    // 0x140e7abb8: imul rax, r12
    rax = t323;

    // 0x140e7abbc: add rax, r9
    rax = t324;

    // 0x140e7abbf: add rax, rsi
    rax = t325;

    // 0x140e7abd3: imul r8, r15
    r8 = v13699;

    // 0x140e7abe4: add rsi, qword ptr [rbp - 0x118]
    rsi = t326;

    // 0x140e7abeb: imul rsi, r10
    rsi = t327;

    // 0x140e7abef: mov rdi, r10
    rdi = v13474;

    // 0x140e7abfc: add rax, r14
    rax = v13729;

    // 0x140e7abff: imul rax, r15
    rax = v13731;

    // 0x140e7ac13: imul rdx, r10
    rdx = t328;

    // 0x140e7ac17: mov r11, qword ptr [rbp - 0x78]
    r11 = v9130;

    // 0x140e7ac1b: imul rdi, r11
    rdi = t329;

    // 0x140e7ac29: imul r9, rdi
    r9 = t330;

    // 0x140e7ac37: imul r10, rdi
    r10 = t331;

    // 0x140e7ac3b: add r9, r11
    r9 = t332;

    // 0x140e7ac3e: sub r10, r11
    r10 = t333;

    // 0x140e7ac59: add r11, r10
    r11 = t334;

    // 0x140e7ac5c: mov rbx, qword ptr [rbp - 0x68]
    rbx = v11581;

    // 0x140e7ac60: imul r11, rbx
    r11 = v13810;

    // 0x140e7ac64: add r9, r11
    r9 = t335;

    // 0x140e7ac67: sub r10, r11
    r10 = t336;

    // 0x140e7ac77: add r11, r10
    r11 = t337;

    // 0x140e7ac7a: mov r15, qword ptr [rbp - 0x10]
    r15 = v11664;

    // 0x140e7ac7e: imul r11, r15
    r11 = t338;

    // 0x140e7ac82: add r9, r11
    r9 = t339;

    // 0x140e7ac85: sub r10, r11
    r10 = t340;

    // 0x140e7ac92: mov r11, qword ptr [rbp - 0x140]
    r11 = v10178;

    // 0x140e7ac9d: add r11, r10
    r11 = v13872;

    // 0x140e7aca0: add rdi, r10
    rdi = v13872;

    // 0x140e7aca3: imul r11, r13
    r11 = v13888;

    // 0x140e7aca7: add r9, r11
    r9 = t341;

    // 0x140e7acaa: sub rdi, r11
    rdi = t342;

    // 0x140e7acad: mov r11, r12
    r11 = v13331;

    // 0x140e7acb0: imul rdi, r12
    rdi = t343;

    // 0x140e7acb4: add rdi, r9
    rdi = t344;

    // 0x140e7acb7: mov r12, qword ptr [rbp - 0xa0]
    r12 = v8791;

    // 0x140e7acd0: imul rdi, qword ptr [rbp - 0x70]
    rdi = v13951;

    // 0x140e7acd5: sub r8, rsi
    r8 = t345;

    // 0x140e7ace2: add r9, r8
    r9 = t346;

    // 0x140e7ace5: add r8, qword ptr [rbp - 0x50]
    r8 = t347;

    // 0x140e7ace9: imul r9, rbx
    r9 = v13967;

    // 0x140e7aced: sub r8, r9
    r8 = t348;

    // 0x140e7acfa: add r10, r8
    r10 = t349;

    // 0x140e7ad04: add rdi, rsi
    rdi = t350;

    // 0x140e7ad07: add rdi, r9
    rdi = t351;

    // 0x140e7ad14: add rsi, rdi
    rsi = t352;

    // 0x140e7ad17: imul r10, r11
    r10 = t353;

    // 0x140e7ad1b: add rsi, r10
    rsi = t354;

    // 0x140e7ad26: sub r14, rdx
    r14 = t355;

    // 0x140e7ad33: add rsi, r14
    rsi = t356;

    // 0x140e7ad36: imul rsi, rbx
    rsi = v14072;

    // 0x140e7ad3a: sub r14, rsi
    r14 = t357;

    // 0x140e7ad47: add rdi, r14
    rdi = t358;

    // 0x140e7ad4a: imul rdi, r15
    rdi = t359;

    // 0x140e7ad4e: sub r14, rdi
    r14 = t360;

    // 0x140e7ad5b: add r8, r14
    r8 = t361;

    // 0x140e7ad5e: imul r8, r13
    r8 = v14116;

    // 0x140e7ad62: sub r14, r8
    r14 = t362;

    // 0x140e7ad6f: add r9, r14
    r9 = t363;

    // 0x140e7ad72: imul r9, r11
    r9 = t364;

    // 0x140e7ad76: add rcx, qword ptr [rbp - 0x88]
    rcx = v9013;

    // 0x140e7ad80: add rcx, rdx
    rcx = t365;

    // 0x140e7ad83: add rcx, rsi
    rcx = t366;

    // 0x140e7ad86: add rcx, rdi
    rcx = t367;

    // 0x140e7ad89: add rcx, r8
    rcx = t368;

    // 0x140e7ad8c: add rcx, r9
    rcx = t369;

    // 0x140e7ad99: add rax, rcx
    rax = t370;

    // 0x140e7ad9c: add rax, qword ptr [rbp - 0x20]
    rax = t371;

    // 0x140e7ada7: pop rbp
    rbp = v8736;

    // 0x14044095d: mov rsp, r12
    rsp = v13938;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12490;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12634;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12741;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12792;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v13151;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7781;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13337;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v13509;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13550;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8125;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v13571;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13606;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13680;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13930;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c4eed: movabs r14, 0xd1597c55d916a29a
    r14 = 0xd1597c55d916a29a;

    // 0x1401c4f01: mov r8, rdx
    r8 = v14306;

    // 0x1401c4f04: imul r8, rax
    r8 = t372;

    // 0x1401c4f08: mov rsi, r8
    rsi = v14456;

    // 0x1401c4f0b: shr rsi, 0x20
    rsi = t373;

    // 0x1401c4f0f: mov rcx, r8
    rcx = v14456;

    // 0x1401c4f12: shr rcx, 0x3c
    rcx = t374;

    // 0x1401c4f16: shr rsi, cl
    rsi = t375;

    // 0x1401c4f23: xor rsi, r8
    rsi = t376;

    // 0x1401c4f26: imul rsi, rax
    rsi = t377;

    // 0x1401c4f2f: xor rsi, rdx
    rsi = t378;

    // 0x1401c4f3c: imul r13, rsi
    r13 = t379;

    // 0x1401c4f40: mov r8, r13
    r8 = v14518;

    // 0x1401c4f43: xor r8, rcx
    r8 = t380;

    // 0x1401c4f48: lea rdi, [rsp + 0x8e]
    rdi = 0x7fff001fef9e;

    // 0x1401c4f50: mov rcx, rdi
    rcx = v14538;

    // 0x14027c200: mov rax, rcx
    rax = v14540;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee80;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t381;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t382;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t383;
    *(uint8_t*)0x7fff001fee4e = t384;
    *(uint8_t*)0x7fff001fee4d = t385;
    *(uint8_t*)0x7fff001fee4c = t386;
    *(uint8_t*)0x7fff001fee4b = t387;
    *(uint8_t*)0x7fff001fee4a = t388;
    *(uint8_t*)0x7fff001fee49 = t389;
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
    *(uint8_t*)0x7fff001fee77 = t390;
    *(uint8_t*)0x7fff001fee76 = t391;
    *(uint8_t*)0x7fff001fee75 = t392;
    *(uint8_t*)0x7fff001fee74 = t393;
    *(uint8_t*)0x7fff001fee73 = t394;
    *(uint8_t*)0x7fff001fee72 = t395;
    *(uint8_t*)0x7fff001fee71 = t396;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t397;
    *(uint8_t*)0x7fff001fee96 = t398;
    *(uint8_t*)0x7fff001fee95 = t399;
    *(uint8_t*)0x7fff001fee94 = t400;
    *(uint8_t*)0x7fff001fee93 = t401;
    *(uint8_t*)0x7fff001fee92 = t402;
    *(uint8_t*)0x7fff001fee91 = t403;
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
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t404;
    *(uint8_t*)0x7fff001feece = t405;
    *(uint8_t*)0x7fff001feecd = t406;
    *(uint8_t*)0x7fff001feecc = t407;
    *(uint8_t*)0x7fff001feecb = t408;
    *(uint8_t*)0x7fff001feeca = t409;
    *(uint8_t*)0x7fff001feec9 = t410;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t411;
    *(uint8_t*)0x7fff001fee26 = t412;
    *(uint8_t*)0x7fff001fee25 = t413;
    *(uint8_t*)0x7fff001fee24 = t414;
    *(uint8_t*)0x7fff001fee23 = t415;
    *(uint8_t*)0x7fff001fee22 = t416;
    *(uint8_t*)0x7fff001fee21 = t417;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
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
    *(uint8_t*)0x7fff001fef2f = t418;
    *(uint8_t*)0x7fff001fef2e = t419;
    *(uint8_t*)0x7fff001fef2d = t420;
    *(uint8_t*)0x7fff001fef2c = t421;
    *(uint8_t*)0x7fff001fef2b = t422;
    *(uint8_t*)0x7fff001fef2a = t423;
    *(uint8_t*)0x7fff001fef29 = t424;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t425;
    *(uint8_t*)0x7fff001fef3e = t426;
    *(uint8_t*)0x7fff001fef3d = t427;
    *(uint8_t*)0x7fff001fef3c = t428;
    *(uint8_t*)0x7fff001fef3b = t429;
    *(uint8_t*)0x7fff001fef3a = t430;
    *(uint8_t*)0x7fff001fef39 = t431;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t432;
    *(uint8_t*)0x7fff001fef46 = t433;
    *(uint8_t*)0x7fff001fef45 = t434;
    *(uint8_t*)0x7fff001fef44 = t435;
    *(uint8_t*)0x7fff001fef43 = t436;
    *(uint8_t*)0x7fff001fef42 = t437;
    *(uint8_t*)0x7fff001fef41 = t438;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t439;
    *(uint8_t*)0x7fff001fef66 = t440;
    *(uint8_t*)0x7fff001fef65 = t441;
    *(uint8_t*)0x7fff001fef64 = t442;
    *(uint8_t*)0x7fff001fef63 = t443;
    *(uint8_t*)0x7fff001fef62 = t444;
    *(uint8_t*)0x7fff001fef61 = t445;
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
    *(uint8_t*)0x7fff001fef97 = t446;
    *(uint8_t*)0x7fff001fef96 = t447;
    *(uint8_t*)0x7fff001fef95 = t448;
    *(uint8_t*)0x7fff001fef94 = t449;
    *(uint8_t*)0x7fff001fef93 = t450;
    *(uint8_t*)0x7fff001fef92 = t451;
    *(uint8_t*)0x7fff001fef91 = t452;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t453;
    *(uint8_t*)0x7fff001fef9e = t454;
    *(uint8_t*)0x7fff001fef9d = t455;
    *(uint8_t*)0x7fff001fef9c = t456;
    *(uint8_t*)0x7fff001fef9b = t457;
    *(uint8_t*)0x7fff001fef9a = t458;
    *(uint8_t*)0x7fff001fef99 = t459;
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
    *(uint8_t*)0x7fff001fefb7 = t460;
    *(uint8_t*)0x7fff001fefb6 = t461;
    *(uint8_t*)0x7fff001fefb5 = t462;
    *(uint8_t*)0x7fff001fefb4 = t463;
    *(uint8_t*)0x7fff001fefb3 = t464;
    *(uint8_t*)0x7fff001fefb2 = t465;
    *(uint8_t*)0x7fff001fefb1 = t466;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403c0e7b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14187ccad: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14187ccbe: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1404b9634: push rbp
    *(uint8_t*)0x7fff001fee37 = t439;
    *(uint8_t*)0x7fff001fee36 = t440;
    *(uint8_t*)0x7fff001fee35 = t441;
    *(uint8_t*)0x7fff001fee34 = t442;
    *(uint8_t*)0x7fff001fee33 = t443;
    *(uint8_t*)0x7fff001fee32 = t444;
    *(uint8_t*)0x7fff001fee31 = t445;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1404b9663: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf247cb3fc4b00793;

    // 0x1404b9669: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v2815;

    // 0x1404b967c: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf247cb3fc4b00794;

    // 0x1404b96c6: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t467;
    *(uint8_t*)0x7fff001fed26 = t468;
    *(uint8_t*)0x7fff001fed25 = t469;
    *(uint8_t*)0x7fff001fed24 = t470;
    *(uint8_t*)0x7fff001fed23 = t471;
    *(uint8_t*)0x7fff001fed22 = t472;
    *(uint8_t*)0x7fff001fed21 = t473;
    *(uint64_t*)0x7fff001fed20 = v2898;

    // 0x1404b96d0: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v2917;

    // 0x1404b9707: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t474;
    *(uint8_t*)0x7fff001fed0e = t475;
    *(uint8_t*)0x7fff001fed0d = t476;
    *(uint8_t*)0x7fff001fed0c = t477;
    *(uint8_t*)0x7fff001fed0b = t478;
    *(uint8_t*)0x7fff001fed0a = t479;
    *(uint8_t*)0x7fff001fed09 = t480;
    *(uint64_t*)0x7fff001fed08 = v2955;

    // 0x1404b9719: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t481;
    *(uint8_t*)0x7fff001fece6 = t482;
    *(uint8_t*)0x7fff001fece5 = t483;
    *(uint8_t*)0x7fff001fece4 = t484;
    *(uint8_t*)0x7fff001fece3 = t485;
    *(uint8_t*)0x7fff001fece2 = t486;
    *(uint8_t*)0x7fff001fece1 = t487;
    *(uint64_t*)0x7fff001fece0 = v2976;

    // 0x1404b9736: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t488;
    *(uint8_t*)0x7fff001fecee = t489;
    *(uint8_t*)0x7fff001feced = t490;
    *(uint8_t*)0x7fff001fecec = t491;
    *(uint8_t*)0x7fff001feceb = t492;
    *(uint8_t*)0x7fff001fecea = t493;
    *(uint8_t*)0x7fff001fece9 = t494;
    *(uint64_t*)0x7fff001fece8 = v3000;

    // 0x1404b9751: cmp esi, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404b976e: cmp edi, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404b978d: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v3130;

    // 0x1404b97aa: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t495;
    *(uint8_t*)0x7fff001fed06 = t496;
    *(uint8_t*)0x7fff001fed05 = t497;
    *(uint8_t*)0x7fff001fed04 = t498;
    *(uint8_t*)0x7fff001fed03 = t499;
    *(uint8_t*)0x7fff001fed02 = t500;
    *(uint8_t*)0x7fff001fed01 = t501;
    *(uint64_t*)0x7fff001fed00 = v3154;

    // 0x1404b97b5: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3173;

    // 0x1404b97c1: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t502;
    *(uint8_t*)0x7fff001fedce = t503;
    *(uint8_t*)0x7fff001fedcd = t504;
    *(uint8_t*)0x7fff001fedcc = t505;
    *(uint8_t*)0x7fff001fedcb = t506;
    *(uint8_t*)0x7fff001fedca = t507;
    *(uint8_t*)0x7fff001fedc9 = t508;
    *(uint64_t*)0x7fff001fedc8 = v3186;

    // 0x1404b97ca: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t509;
    *(uint8_t*)0x7fff001fede6 = t510;
    *(uint8_t*)0x7fff001fede5 = t511;
    *(uint8_t*)0x7fff001fede4 = t512;
    *(uint8_t*)0x7fff001fede3 = t513;
    *(uint8_t*)0x7fff001fede2 = t514;
    *(uint8_t*)0x7fff001fede1 = t515;
    *(uint64_t*)0x7fff001fede0 = v3199;

    // 0x1404b97d6: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t516;
    *(uint8_t*)0x7fff001fed36 = t517;
    *(uint8_t*)0x7fff001fed35 = t518;
    *(uint8_t*)0x7fff001fed34 = t519;
    *(uint8_t*)0x7fff001fed33 = t520;
    *(uint8_t*)0x7fff001fed32 = t521;
    *(uint8_t*)0x7fff001fed31 = t522;
    *(uint64_t*)0x7fff001fed30 = v3212;

    // 0x1404b97e5: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3225;

    // 0x1404b97f1: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t523;
    *(uint8_t*)0x7fff001fed2e = t524;
    *(uint8_t*)0x7fff001fed2d = t525;
    *(uint8_t*)0x7fff001fed2c = t526;
    *(uint8_t*)0x7fff001fed2b = t527;
    *(uint8_t*)0x7fff001fed2a = t528;
    *(uint8_t*)0x7fff001fed29 = t529;
    *(uint64_t*)0x7fff001fed28 = v3238;

    // 0x1404b9800: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t530;
    *(uint8_t*)0x7fff001fecf6 = t531;
    *(uint8_t*)0x7fff001fecf5 = t532;
    *(uint8_t*)0x7fff001fecf4 = t533;
    *(uint8_t*)0x7fff001fecf3 = t534;
    *(uint8_t*)0x7fff001fecf2 = t535;
    *(uint8_t*)0x7fff001fecf1 = t536;
    *(uint64_t*)0x7fff001fecf0 = v3251;

    // 0x1404b9807: mov qword ptr [rax + r11], rsi
    *(uint8_t*)0x7fff001fecd7 = t516;
    *(uint8_t*)0x7fff001fecd6 = t517;
    *(uint8_t*)0x7fff001fecd5 = t518;
    *(uint8_t*)0x7fff001fecd4 = t519;
    *(uint8_t*)0x7fff001fecd3 = t520;
    *(uint8_t*)0x7fff001fecd2 = t521;
    *(uint8_t*)0x7fff001fecd1 = t522;
    *(uint64_t*)0x7fff001fecd0 = v3212;

    // 0x1404b9811: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3087;

    // 0x1404b9867: mov qword ptr [rsi + r11], rdi
    *(uint8_t*)0x7fff001fecd7 = t537;
    *(uint8_t*)0x7fff001fecd6 = t538;
    *(uint8_t*)0x7fff001fecd5 = t539;
    *(uint8_t*)0x7fff001fecd4 = t540;
    *(uint8_t*)0x7fff001fecd3 = t541;
    *(uint8_t*)0x7fff001fecd2 = t542;
    *(uint8_t*)0x7fff001fecd1 = t543;
    *(uint64_t*)0x7fff001fecd0 = v3373;

    // 0x1404b98a9: mov qword ptr [rsi + r11], rdi
    *(uint8_t*)0x7fff001fecd7 = t544;
    *(uint8_t*)0x7fff001fecd6 = t545;
    *(uint8_t*)0x7fff001fecd5 = t546;
    *(uint8_t*)0x7fff001fecd4 = t547;
    *(uint8_t*)0x7fff001fecd3 = t548;
    *(uint8_t*)0x7fff001fecd2 = t549;
    *(uint8_t*)0x7fff001fecd1 = t550;
    *(uint64_t*)0x7fff001fecd0 = v3441;

    // 0x1404b98eb: mov qword ptr [rsi + r11], rdi
    *(uint8_t*)0x7fff001fecd7 = t551;
    *(uint8_t*)0x7fff001fecd6 = t552;
    *(uint8_t*)0x7fff001fecd5 = t553;
    *(uint8_t*)0x7fff001fecd4 = t554;
    *(uint8_t*)0x7fff001fecd3 = t555;
    *(uint8_t*)0x7fff001fecd2 = t556;
    *(uint8_t*)0x7fff001fecd1 = t557;
    *(uint64_t*)0x7fff001fecd0 = v3509;

    // 0x1404b992d: mov qword ptr [rsi + r11], rdi
    *(uint8_t*)0x7fff001fecd7 = t558;
    *(uint8_t*)0x7fff001fecd6 = t559;
    *(uint8_t*)0x7fff001fecd5 = t560;
    *(uint8_t*)0x7fff001fecd4 = t561;
    *(uint8_t*)0x7fff001fecd3 = t562;
    *(uint8_t*)0x7fff001fecd2 = t563;
    *(uint8_t*)0x7fff001fecd1 = t564;
    *(uint64_t*)0x7fff001fecd0 = v3577;

    // 0x1404b996f: mov qword ptr [rsi + r11], rdi
    *(uint8_t*)0x7fff001fecd7 = t565;
    *(uint8_t*)0x7fff001fecd6 = t566;
    *(uint8_t*)0x7fff001fecd5 = t567;
    *(uint8_t*)0x7fff001fecd4 = t568;
    *(uint8_t*)0x7fff001fecd3 = t569;
    *(uint8_t*)0x7fff001fecd2 = t570;
    *(uint8_t*)0x7fff001fecd1 = t571;
    *(uint64_t*)0x7fff001fecd0 = v3645;

    // 0x1404b99b1: mov qword ptr [rsi + r11], rdi
    *(uint8_t*)0x7fff001fecd7 = t572;
    *(uint8_t*)0x7fff001fecd6 = t573;
    *(uint8_t*)0x7fff001fecd5 = t574;
    *(uint8_t*)0x7fff001fecd4 = t575;
    *(uint8_t*)0x7fff001fecd3 = t576;
    *(uint8_t*)0x7fff001fecd2 = t577;
    *(uint8_t*)0x7fff001fecd1 = t578;
    *(uint64_t*)0x7fff001fecd0 = v3713;

    // 0x1404b99f3: mov qword ptr [rsi + r11], rdi
    *(uint8_t*)0x7fff001fecd7 = t579;
    *(uint8_t*)0x7fff001fecd6 = t580;
    *(uint8_t*)0x7fff001fecd5 = t581;
    *(uint8_t*)0x7fff001fecd4 = t582;
    *(uint8_t*)0x7fff001fecd3 = t583;
    *(uint8_t*)0x7fff001fecd2 = t584;
    *(uint8_t*)0x7fff001fecd1 = t585;
    *(uint64_t*)0x7fff001fecd0 = v3781;

    // 0x1404b9a35: mov qword ptr [rsi + r11], rdi
    *(uint8_t*)0x7fff001fecd7 = t586;
    *(uint8_t*)0x7fff001fecd6 = t587;
    *(uint8_t*)0x7fff001fecd5 = t588;
    *(uint8_t*)0x7fff001fecd4 = t589;
    *(uint8_t*)0x7fff001fecd3 = t590;
    *(uint8_t*)0x7fff001fecd2 = t591;
    *(uint8_t*)0x7fff001fecd1 = t592;
    *(uint64_t*)0x7fff001fecd0 = v3849;

    // 0x1404b9a77: mov qword ptr [rsi + r11], rdi
    *(uint8_t*)0x7fff001fecd7 = t593;
    *(uint8_t*)0x7fff001fecd6 = t594;
    *(uint8_t*)0x7fff001fecd5 = t595;
    *(uint8_t*)0x7fff001fecd4 = t596;
    *(uint8_t*)0x7fff001fecd3 = t597;
    *(uint8_t*)0x7fff001fecd2 = t598;
    *(uint8_t*)0x7fff001fecd1 = t599;
    *(uint64_t*)0x7fff001fecd0 = v3917;

    // 0x1404b9ab9: mov qword ptr [rsi + r11], rdi
    *(uint8_t*)0x7fff001fecd7 = t600;
    *(uint8_t*)0x7fff001fecd6 = t601;
    *(uint8_t*)0x7fff001fecd5 = t602;
    *(uint8_t*)0x7fff001fecd4 = t603;
    *(uint8_t*)0x7fff001fecd3 = t604;
    *(uint8_t*)0x7fff001fecd2 = t605;
    *(uint8_t*)0x7fff001fecd1 = t606;
    *(uint64_t*)0x7fff001fecd0 = v3985;

    // 0x1404b9afb: mov qword ptr [rsi + r11], rdi
    *(uint8_t*)0x7fff001fecd7 = t607;
    *(uint8_t*)0x7fff001fecd6 = t608;
    *(uint8_t*)0x7fff001fecd5 = t609;
    *(uint8_t*)0x7fff001fecd4 = t610;
    *(uint8_t*)0x7fff001fecd3 = t611;
    *(uint8_t*)0x7fff001fecd2 = t612;
    *(uint8_t*)0x7fff001fecd1 = t613;
    *(uint64_t*)0x7fff001fecd0 = v4053;

    // 0x1404b9b3d: mov qword ptr [rcx + r11], rsi
    *(uint8_t*)0x7fff001fecd7 = t614;
    *(uint8_t*)0x7fff001fecd6 = t615;
    *(uint8_t*)0x7fff001fecd5 = t616;
    *(uint8_t*)0x7fff001fecd4 = t617;
    *(uint8_t*)0x7fff001fecd3 = t618;
    *(uint8_t*)0x7fff001fecd2 = t619;
    *(uint8_t*)0x7fff001fecd1 = t620;
    *(uint64_t*)0x7fff001fecd0 = v4121;

    // 0x1404b9b5a: cmp r15, rax
    *(bytes<0>*)<sym> = 0x72fce12fedf6ae25;

    // 0x1404b9b60: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4165;

    // 0x1404b9b70: cmp r15, rax
    *(bytes<0>*)<sym> = 0x72fce12fedf6ae26;

    // 0x1404b9b79: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4195;

    // 0x1404b9b83: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4212;

    // 0x1404b9bc1: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x1404b9bcc: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2847;

    // 0x1404b9c08: mov qword ptr [rbp - 0xf8], r12
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x1404b9c6a: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t621;
    *(uint8_t*)0x7fff001fedb6 = t622;
    *(uint8_t*)0x7fff001fedb5 = t623;
    *(uint8_t*)0x7fff001fedb4 = t624;
    *(uint8_t*)0x7fff001fedb3 = t625;
    *(uint8_t*)0x7fff001fedb2 = t626;
    *(uint8_t*)0x7fff001fedb1 = t627;
    *(uint64_t*)0x7fff001fedb0 = v2974;

    // 0x1404b9c71: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t628;
    *(uint8_t*)0x7fff001fed5e = t629;
    *(uint8_t*)0x7fff001fed5d = t630;
    *(uint8_t*)0x7fff001fed5c = t631;
    *(uint8_t*)0x7fff001fed5b = t632;
    *(uint8_t*)0x7fff001fed5a = t633;
    *(uint8_t*)0x7fff001fed59 = t634;
    *(uint64_t*)0x7fff001fed58 = v4504;

    // 0x1404b9cbb: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404b9cc1: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v4609;

    // 0x1404b9cd6: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v4368;

    // 0x1404b9cff: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v4438;

    // 0x1404b9d12: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404b9d18: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v4728;

    // 0x1404b9d48: mov dword ptr [rbp - 0x30], r11d
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x1404b9d62: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404b9d68: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v4830;

    // 0x1404b9d77: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x1404b9d94: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x9e058132123b982;

    // 0x1404b9da5: mov qword ptr [rsi + rbx], rdi
    *(uint8_t*)0x7fff001fecd7 = t635;
    *(uint8_t*)0x7fff001fecd6 = t636;
    *(uint8_t*)0x7fff001fecd5 = t637;
    *(uint8_t*)0x7fff001fecd4 = t638;
    *(uint8_t*)0x7fff001fecd3 = t639;
    *(uint8_t*)0x7fff001fecd2 = t640;
    *(uint8_t*)0x7fff001fecd1 = t641;
    *(uint64_t*)0x7fff001fecd0 = v4541;

    // 0x1404b9db5: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x9e058132123b981;

    // 0x1404b9dbc: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v4918;

    // 0x1404b9f07: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001fecd8 = v5283;

    // 0x1404ba034: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x729c458abeacf647;

    // 0x1404ba044: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v5649;

    // 0x1404ba0f9: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v5860;

    // 0x1404ba152: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1d682ccd0789c103;

    // 0x1404ba188: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v6029;

    // 0x1404ba196: mov qword ptr [rbp - 0xc8], r9
    *(uint64_t*)0x7fff001fed68 = v6058;

    // 0x1404ba21e: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v2796;

    // 0x1404ba235: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6252;

    // 0x1404ba252: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v6292;

    // 0x1404ba263: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v6118;

    // 0x1404ba29f: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v6376;

    // 0x1404ba2e2: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v6456;

    // 0x1404ba302: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6511;

    // 0x1404ba337: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v6582;

    // 0x1404ba341: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v6265;

    // 0x1404ba35c: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6639;

    // 0x1404ba425: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v6870;

    // 0x1404ba474: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb73afdc857cd04d4;

    // 0x1404ba4c3: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v7030;

    // 0x1404ba4fb: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7103;

    // 0x1404ba509: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v7132;

    // 0x1404ba558: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2e = 0x5f;
    *(uint8_t*)0x7fff001fee2d = 0xb4;
    *(uint8_t*)0x7fff001fee2c = 0xed;
    *(uint8_t*)0x7fff001fee2b = 0xce;
    *(uint8_t*)0x7fff001fee2a = 0x1f;
    *(uint8_t*)0x7fff001fee29 = 0x55;
    *(uint64_t*)0x7fff001fee28 = v7244;

    // 0x1404ba628: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t642;
    *(uint8_t*)0x7fff001fedce = t643;
    *(uint8_t*)0x7fff001fedcd = t644;
    *(uint8_t*)0x7fff001fedcc = t645;
    *(uint8_t*)0x7fff001fedcb = t646;
    *(uint8_t*)0x7fff001fedca = t647;
    *(uint8_t*)0x7fff001fedc9 = t648;
    *(uint64_t*)0x7fff001fedc8 = v7498;

    // 0x1404ba66e: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v7585;

    // 0x1404ba694: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t649;
    *(uint8_t*)0x7fff001fedee = t650;
    *(uint8_t*)0x7fff001feded = t651;
    *(uint8_t*)0x7fff001fedec = t652;
    *(uint8_t*)0x7fff001fedeb = t653;
    *(uint8_t*)0x7fff001fedea = t654;
    *(uint8_t*)0x7fff001fede9 = t655;
    *(uint64_t*)0x7fff001fede8 = v7653;

    // 0x1404ba7b4: mov qword ptr [r13], rax
    *(uint64_t*)0x7fff001fee40 = v7936;

    // 0x1404ba7bc: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t656;
    *(uint8_t*)0x7fff001fee4e = t657;
    *(uint8_t*)0x7fff001fee4d = t658;
    *(uint8_t*)0x7fff001fee4c = t659;
    *(uint8_t*)0x7fff001fee4b = t660;
    *(uint8_t*)0x7fff001fee4a = t661;
    *(uint8_t*)0x7fff001fee49 = t662;
    *(uint64_t*)0x7fff001fee48 = v7949;

    // 0x1404ba7c4: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t663;
    *(uint8_t*)0x7fff001fee76 = t664;
    *(uint8_t*)0x7fff001fee75 = t665;
    *(uint8_t*)0x7fff001fee74 = t666;
    *(uint8_t*)0x7fff001fee73 = t667;
    *(uint8_t*)0x7fff001fee72 = t668;
    *(uint8_t*)0x7fff001fee71 = t669;
    *(uint64_t*)0x7fff001fee70 = v7962;

    // 0x1404ba7c8: mov qword ptr [r13 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t670;
    *(uint8_t*)0x7fff001fee96 = t671;
    *(uint8_t*)0x7fff001fee95 = t672;
    *(uint8_t*)0x7fff001fee94 = t673;
    *(uint8_t*)0x7fff001fee93 = t674;
    *(uint8_t*)0x7fff001fee92 = t675;
    *(uint8_t*)0x7fff001fee91 = t676;
    *(uint64_t*)0x7fff001fee90 = v7720;

    // 0x1404ba7cc: mov qword ptr [r13 + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t677;
    *(uint8_t*)0x7fff001feece = t678;
    *(uint8_t*)0x7fff001feecd = t679;
    *(uint8_t*)0x7fff001feecc = t680;
    *(uint8_t*)0x7fff001feecb = t681;
    *(uint8_t*)0x7fff001feeca = t682;
    *(uint8_t*)0x7fff001feec9 = t683;
    *(uint64_t*)0x7fff001feec8 = v7753;

    // 0x1404ba7d3: mov qword ptr [r13 + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t684;
    *(uint8_t*)0x7fff001fef2e = t685;
    *(uint8_t*)0x7fff001fef2d = t686;
    *(uint8_t*)0x7fff001fef2c = t687;
    *(uint8_t*)0x7fff001fef2b = t688;
    *(uint8_t*)0x7fff001fef2a = t689;
    *(uint8_t*)0x7fff001fef29 = t690;
    *(uint64_t*)0x7fff001fef28 = v7781;

    // 0x1404ba7da: mov qword ptr [r13 + 0xf0], r11
    *(uint64_t*)0x7fff001fef30 = v7892;

    // 0x1404ba7e1: mov qword ptr [r13 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t691;
    *(uint8_t*)0x7fff001fef3e = t692;
    *(uint8_t*)0x7fff001fef3d = t693;
    *(uint8_t*)0x7fff001fef3c = t694;
    *(uint8_t*)0x7fff001fef3b = t695;
    *(uint8_t*)0x7fff001fef3a = t696;
    *(uint8_t*)0x7fff001fef39 = t697;
    *(uint64_t*)0x7fff001fef38 = v7910;

    // 0x1404ba83a: mov qword ptr [r13 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t698;
    *(uint8_t*)0x7fff001fef46 = t699;
    *(uint8_t*)0x7fff001fef45 = t700;
    *(uint8_t*)0x7fff001fef44 = t701;
    *(uint8_t*)0x7fff001fef43 = t702;
    *(uint8_t*)0x7fff001fef42 = t703;
    *(uint8_t*)0x7fff001fef41 = t704;
    *(uint64_t*)0x7fff001fef40 = v8098;

    // 0x1404ba861: mov qword ptr [r13 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t705;
    *(uint8_t*)0x7fff001fef66 = t706;
    *(uint8_t*)0x7fff001fef65 = t707;
    *(uint8_t*)0x7fff001fef64 = t708;
    *(uint8_t*)0x7fff001fef63 = t709;
    *(uint8_t*)0x7fff001fef62 = t710;
    *(uint8_t*)0x7fff001fef61 = t711;
    *(uint64_t*)0x7fff001fef60 = v8125;

    // 0x1404ba885: mov qword ptr [r13 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t712;
    *(uint8_t*)0x7fff001fef96 = t713;
    *(uint8_t*)0x7fff001fef95 = t714;
    *(uint8_t*)0x7fff001fef94 = t715;
    *(uint8_t*)0x7fff001fef93 = t716;
    *(uint8_t*)0x7fff001fef92 = t717;
    *(uint8_t*)0x7fff001fef91 = t718;
    *(uint64_t*)0x7fff001fef90 = v8154;

    // 0x1404ba97f: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t719;
    *(uint8_t*)0x7fff001fefb6 = t720;
    *(uint8_t*)0x7fff001fefb5 = t721;
    *(uint8_t*)0x7fff001fefb4 = t722;
    *(uint8_t*)0x7fff001fefb3 = t723;
    *(uint8_t*)0x7fff001fefb2 = t724;
    *(uint8_t*)0x7fff001fefb1 = t725;
    *(uint64_t*)0x7fff001fefb0 = v8410;

    // 0x1404ba9f2: mov qword ptr [r13 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v8539;

    // 0x140e79ab9: push rbp
    *(uint8_t*)0x7fff001fee37 = t726;
    *(uint8_t*)0x7fff001fee36 = t727;
    *(uint8_t*)0x7fff001fee35 = t728;
    *(uint8_t*)0x7fff001fee34 = t729;
    *(uint8_t*)0x7fff001fee33 = t730;
    *(uint8_t*)0x7fff001fee32 = t731;
    *(uint8_t*)0x7fff001fee31 = t732;
    *(uint64_t*)0x7fff001fee30 = v8736;

    // 0x140e79ac8: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x80;
    *(uint8_t*)0x7fff001fed76 = 0x5f;
    *(uint8_t*)0x7fff001fed75 = 0xb4;
    *(uint8_t*)0x7fff001fed74 = 0xed;
    *(uint8_t*)0x7fff001fed73 = 0xce;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0x55;
    *(uint64_t*)0x7fff001fed70 = v8763;

    // 0x140e79ad4: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t733;
    *(uint8_t*)0x7fff001fedfe = t734;
    *(uint8_t*)0x7fff001fedfd = t735;
    *(uint8_t*)0x7fff001fedfc = t736;
    *(uint8_t*)0x7fff001fedfb = t737;
    *(uint8_t*)0x7fff001fedfa = t738;
    *(uint8_t*)0x7fff001fedf9 = t739;
    *(uint64_t*)0x7fff001fedf8 = v8776;

    // 0x140e79b04: cmp r12, rax
    *(bytes<0>*)<sym> = 0x65b554077cd917a;

    // 0x140e79b0d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8821;

    // 0x140e79b1d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2aca245564dadd1c;

    // 0x140e79b23: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8853;

    // 0x140e79b33: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2aca245564dadd1b;

    // 0x140e79b3c: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8883;

    // 0x140e79b73: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v8791;

    // 0x140e79b7e: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t740;
    *(uint8_t*)0x7fff001fed8e = t741;
    *(uint8_t*)0x7fff001fed8d = t742;
    *(uint8_t*)0x7fff001fed8c = t743;
    *(uint8_t*)0x7fff001fed8b = t744;
    *(uint8_t*)0x7fff001fed8a = t745;
    *(uint8_t*)0x7fff001fed89 = t746;
    *(uint64_t*)0x7fff001fed88 = v8970;

    // 0x140e79b95: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = t747;
    *(uint8_t*)0x7fff001fed0e = t748;
    *(uint8_t*)0x7fff001fed0d = t749;
    *(uint8_t*)0x7fff001fed0c = t750;
    *(uint8_t*)0x7fff001fed0b = t751;
    *(uint8_t*)0x7fff001fed0a = t752;
    *(uint8_t*)0x7fff001fed09 = t753;
    *(uint64_t*)0x7fff001fed08 = v8987;

    // 0x140e79ba3: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t754;
    *(uint8_t*)0x7fff001fee06 = t755;
    *(uint8_t*)0x7fff001fee05 = t756;
    *(uint8_t*)0x7fff001fee04 = t757;
    *(uint8_t*)0x7fff001fee03 = t758;
    *(uint8_t*)0x7fff001fee02 = t759;
    *(uint8_t*)0x7fff001fee01 = t760;
    *(uint64_t*)0x7fff001fee00 = v9000;

    // 0x140e79bae: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v9013;

    // 0x140e79bbc: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t761;
    *(uint8_t*)0x7fff001fee0e = t762;
    *(uint8_t*)0x7fff001fee0d = t763;
    *(uint8_t*)0x7fff001fee0c = t764;
    *(uint8_t*)0x7fff001fee0b = t765;
    *(uint8_t*)0x7fff001fee0a = t766;
    *(uint8_t*)0x7fff001fee09 = t767;
    *(uint64_t*)0x7fff001fee08 = v9026;

    // 0x140e79bc7: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v9039;

    // 0x140e79bd5: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t768;
    *(uint8_t*)0x7fff001fed7e = t769;
    *(uint8_t*)0x7fff001fed7d = t770;
    *(uint8_t*)0x7fff001fed7c = t771;
    *(uint8_t*)0x7fff001fed7b = t772;
    *(uint8_t*)0x7fff001fed7a = t773;
    *(uint8_t*)0x7fff001fed79 = t774;
    *(uint64_t*)0x7fff001fed78 = v9052;

    // 0x140e79be3: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t775;
    *(uint8_t*)0x7fff001fed86 = t776;
    *(uint8_t*)0x7fff001fed85 = t777;
    *(uint8_t*)0x7fff001fed84 = t778;
    *(uint8_t*)0x7fff001fed83 = t779;
    *(uint8_t*)0x7fff001fed82 = t780;
    *(uint8_t*)0x7fff001fed81 = t781;
    *(uint64_t*)0x7fff001fed80 = v9065;

    // 0x140e79bf1: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t782;
    *(uint8_t*)0x7fff001fee1e = t783;
    *(uint8_t*)0x7fff001fee1d = t784;
    *(uint8_t*)0x7fff001fee1c = t785;
    *(uint8_t*)0x7fff001fee1b = t786;
    *(uint8_t*)0x7fff001fee1a = t787;
    *(uint8_t*)0x7fff001fee19 = t788;
    *(uint64_t*)0x7fff001fee18 = v9078;

    // 0x140e79bfc: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v9091;

    // 0x140e79c07: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = t789;
    *(uint8_t*)0x7fff001fece6 = t790;
    *(uint8_t*)0x7fff001fece5 = t791;
    *(uint8_t*)0x7fff001fece4 = t792;
    *(uint8_t*)0x7fff001fece3 = t793;
    *(uint8_t*)0x7fff001fece2 = t794;
    *(uint8_t*)0x7fff001fece1 = t795;
    *(uint64_t*)0x7fff001fece0 = v9104;

    // 0x140e79c15: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t796;
    *(uint8_t*)0x7fff001fed9e = t797;
    *(uint8_t*)0x7fff001fed9d = t798;
    *(uint8_t*)0x7fff001fed9c = t799;
    *(uint8_t*)0x7fff001fed9b = t800;
    *(uint8_t*)0x7fff001fed9a = t801;
    *(uint8_t*)0x7fff001fed99 = t802;
    *(uint64_t*)0x7fff001fed98 = v9117;

    // 0x140e79c23: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t803;
    *(uint8_t*)0x7fff001fedbe = t804;
    *(uint8_t*)0x7fff001fedbd = t805;
    *(uint8_t*)0x7fff001fedbc = t806;
    *(uint8_t*)0x7fff001fedbb = t807;
    *(uint8_t*)0x7fff001fedba = t808;
    *(uint8_t*)0x7fff001fedb9 = t809;
    *(uint64_t*)0x7fff001fedb8 = v9130;

    // 0x140e79c31: mov qword ptr [r8 + rsi], r9
    *(uint8_t*)0x7fff001fecd7 = t775;
    *(uint8_t*)0x7fff001fecd6 = t776;
    *(uint8_t*)0x7fff001fecd5 = t777;
    *(uint8_t*)0x7fff001fecd4 = t778;
    *(uint8_t*)0x7fff001fecd3 = t779;
    *(uint8_t*)0x7fff001fecd2 = t780;
    *(uint8_t*)0x7fff001fecd1 = t781;
    *(uint64_t*)0x7fff001fecd0 = v9065;

    // 0x140e79c69: mov qword ptr [r8 + rsi], r14
    *(uint8_t*)0x7fff001fecd7 = t747;
    *(uint8_t*)0x7fff001fecd6 = t748;
    *(uint8_t*)0x7fff001fecd5 = t749;
    *(uint8_t*)0x7fff001fecd4 = t750;
    *(uint8_t*)0x7fff001fecd3 = t751;
    *(uint8_t*)0x7fff001fecd2 = t752;
    *(uint8_t*)0x7fff001fecd1 = t753;
    *(uint64_t*)0x7fff001fecd0 = v8987;

    // 0x140e79ca1: mov qword ptr [r8 + rsi], r11
    *(uint8_t*)0x7fff001fecd7 = t768;
    *(uint8_t*)0x7fff001fecd6 = t769;
    *(uint8_t*)0x7fff001fecd5 = t770;
    *(uint8_t*)0x7fff001fecd4 = t771;
    *(uint8_t*)0x7fff001fecd3 = t772;
    *(uint8_t*)0x7fff001fecd2 = t773;
    *(uint8_t*)0x7fff001fecd1 = t774;
    *(uint64_t*)0x7fff001fecd0 = v9052;

    // 0x140e79cd9: mov qword ptr [r8 + rsi], rdi
    *(uint64_t*)0x7fff001fecd0 = v8985;

    // 0x140e79d14: mov qword ptr [r8 + rsi], r10
    *(uint8_t*)0x7fff001fecd7 = t754;
    *(uint8_t*)0x7fff001fecd6 = t755;
    *(uint8_t*)0x7fff001fecd5 = t756;
    *(uint8_t*)0x7fff001fecd4 = t757;
    *(uint8_t*)0x7fff001fecd3 = t758;
    *(uint8_t*)0x7fff001fecd2 = t759;
    *(uint8_t*)0x7fff001fecd1 = t760;
    *(uint64_t*)0x7fff001fecd0 = v9000;

    // 0x140e79d4c: mov qword ptr [r8 + rsi], rdx
    *(uint8_t*)0x7fff001fecd7 = t796;
    *(uint8_t*)0x7fff001fecd6 = t797;
    *(uint8_t*)0x7fff001fecd5 = t798;
    *(uint8_t*)0x7fff001fecd4 = t799;
    *(uint8_t*)0x7fff001fecd3 = t800;
    *(uint8_t*)0x7fff001fecd2 = t801;
    *(uint8_t*)0x7fff001fecd1 = t802;
    *(uint64_t*)0x7fff001fecd0 = v9117;

    // 0x140e79d88: mov qword ptr [r8 + rsi], rdx
    *(uint8_t*)0x7fff001fecd7 = t810;
    *(uint8_t*)0x7fff001fecd6 = t811;
    *(uint8_t*)0x7fff001fecd5 = t812;
    *(uint8_t*)0x7fff001fecd4 = t813;
    *(uint8_t*)0x7fff001fecd3 = t814;
    *(uint8_t*)0x7fff001fecd2 = t815;
    *(uint8_t*)0x7fff001fecd1 = t816;
    *(uint64_t*)0x7fff001fecd0 = v9519;

    // 0x140e79dc0: mov qword ptr [rsi + rdx], r15
    *(uint8_t*)0x7fff001fecd7 = t789;
    *(uint8_t*)0x7fff001fecd6 = t790;
    *(uint8_t*)0x7fff001fecd5 = t791;
    *(uint8_t*)0x7fff001fecd4 = t792;
    *(uint8_t*)0x7fff001fecd3 = t793;
    *(uint8_t*)0x7fff001fecd2 = t794;
    *(uint8_t*)0x7fff001fecd1 = t795;
    *(uint64_t*)0x7fff001fecd0 = v9104;

    // 0x140e79df8: movups xmmword ptr [rsi + rdx], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x140e79e4d: mov qword ptr [r8 + rsi], r9
    *(uint64_t*)0x7fff001fecd0 = v9724;

    // 0x140e79e93: mov qword ptr [rdx + r9], rsi
    *(uint64_t*)0x7fff001fecd0 = v9705;

    // 0x140e79ee5: mov qword ptr [rsi + rdx], r8
    *(uint64_t*)0x7fff001fecd0 = v9873;

    // 0x140e79eec: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0xf7;
    *(uint8_t*)0x7fff001fed06 = 0xb8;
    *(uint8_t*)0x7fff001fed05 = 0x54;
    *(uint8_t*)0x7fff001fed04 = 0x36;
    *(uint8_t*)0x7fff001fed03 = 0x98;
    *(uint8_t*)0x7fff001fed02 = 0x2a;
    *(uint8_t*)0x7fff001fed01 = 0x2;
    *(uint64_t*)0x7fff001fed00 = v9873;

    // 0x140e79f27: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v9950;

    // 0x140e79f2b: mov qword ptr [r8 + rsi], r9
    *(uint64_t*)0x7fff001fecd0 = v9894;

    // 0x140e79f73: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v10046;

    // 0x140e79f81: mov qword ptr [rax + rsi], rcx
    *(uint8_t*)0x7fff001fecd7 = 0xf8;
    *(uint8_t*)0x7fff001fecd6 = 0xc7;
    *(uint8_t*)0x7fff001fecd5 = 0x8c;
    *(uint8_t*)0x7fff001fecd4 = 0xfa;
    *(uint8_t*)0x7fff001fecd3 = 0x68;
    *(uint8_t*)0x7fff001fecd2 = 0x6d;
    *(uint8_t*)0x7fff001fecd1 = 0xbd;
    *(uint64_t*)0x7fff001fecd0 = v10046;

    // 0x140e79f95: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v8789;

    // 0x140e79feb: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v10178;

    // 0x140e79ffa: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v10195;

    // 0x140e7a0db: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v9342;

    // 0x140e7a122: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v10543;

    // 0x140e7a12e: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x1c;
    *(uint8_t*)0x7fff001fed41 = 0x4e;
    *(uint64_t*)0x7fff001fed40 = v10562;

    // 0x140e7a176: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6b1ddb2fa6e9be12;

    // 0x140e7a183: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v10669;

    // 0x140e7a19a: cmp r12, rax
    *(bytes<0>*)<sym> = 0x75eb84fc9329caaf;

    // 0x140e7a1a0: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10708;

    // 0x140e7a1b3: cmp r12, rax
    *(bytes<0>*)<sym> = 0x75eb84fc9329cab0;

    // 0x140e7a21a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10846;

    // 0x140e7a244: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10901;

    // 0x140e7a28c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v10988;

    // 0x140e7a2d4: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v11075;

    // 0x140e7a308: and edi, ebx
    *(bytes<0>*)<sym> = t817;

    // 0x140e7a30a: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t818;
    *(uint8_t*)0x7fff001fed66 = t819;
    *(uint8_t*)0x7fff001fed65 = t820;
    *(uint8_t*)0x7fff001fed64 = t821;
    *(uint8_t*)0x7fff001fed63 = t822;
    *(uint8_t*)0x7fff001fed62 = t823;
    *(uint8_t*)0x7fff001fed61 = t824;
    *(uint64_t*)0x7fff001fed60 = v11152;

    // 0x140e7a31b: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t825;
    *(uint8_t*)0x7fff001fed1e = t826;
    *(uint8_t*)0x7fff001fed1d = t827;
    *(uint8_t*)0x7fff001fed1c = t828;
    *(uint8_t*)0x7fff001fed1b = t829;
    *(uint8_t*)0x7fff001fed1a = t830;
    *(uint8_t*)0x7fff001fed19 = t831;
    *(uint64_t*)0x7fff001fed18 = v11181;

    // 0x140e7a3d6: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t832;
    *(uint8_t*)0x7fff001fed4e = t833;
    *(uint8_t*)0x7fff001fed4d = t834;
    *(uint8_t*)0x7fff001fed4c = t835;
    *(uint8_t*)0x7fff001fed4b = t836;
    *(uint8_t*)0x7fff001fed4a = t837;
    *(uint8_t*)0x7fff001fed49 = t838;
    *(uint64_t*)0x7fff001fed48 = v11394;

    // 0x140e7a3f7: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t839;
    *(uint8_t*)0x7fff001fed56 = t840;
    *(uint8_t*)0x7fff001fed55 = t841;
    *(uint8_t*)0x7fff001fed54 = t842;
    *(uint8_t*)0x7fff001fed53 = t843;
    *(uint8_t*)0x7fff001fed52 = t844;
    *(uint8_t*)0x7fff001fed51 = t845;
    *(uint64_t*)0x7fff001fed50 = v11434;

    // 0x140e7a43d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t846;
    *(uint8_t*)0x7fff001fed5e = t847;
    *(uint8_t*)0x7fff001fed5d = t848;
    *(uint8_t*)0x7fff001fed5c = t849;
    *(uint8_t*)0x7fff001fed5b = t850;
    *(uint8_t*)0x7fff001fed5a = t851;
    *(uint8_t*)0x7fff001fed59 = t852;
    *(uint64_t*)0x7fff001fed58 = v11514;

    // 0x140e7a444: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0xfb;
    *(uint8_t*)0x7fff001fedd6 = 0x89;
    *(uint8_t*)0x7fff001fedd5 = 0xb;
    *(uint8_t*)0x7fff001fedd4 = 0x34;
    *(uint8_t*)0x7fff001fedd3 = 0x72;
    *(uint8_t*)0x7fff001fedd2 = 0x3;
    *(uint8_t*)0x7fff001fedd1 = 0x5e;
    *(uint64_t*)0x7fff001fedd0 = v8793;

    // 0x140e7a44d: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x7e;

    // 0x140e7a46c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11581;

    // 0x140e7a4a9: and r13d, edi
    *(bytes<0>*)<sym> = t853;

    // 0x140e7a4ac: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t854;
    *(uint8_t*)0x7fff001fee26 = t855;
    *(uint8_t*)0x7fff001fee25 = t856;
    *(uint8_t*)0x7fff001fee24 = t857;
    *(uint8_t*)0x7fff001fee23 = t858;
    *(uint8_t*)0x7fff001fee22 = t859;
    *(uint8_t*)0x7fff001fee21 = t860;
    *(uint64_t*)0x7fff001fee20 = v11664;

    // 0x140e7a4bd: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t861;
    *(uint8_t*)0x7fff001fed6e = t862;
    *(uint8_t*)0x7fff001fed6d = t863;
    *(uint8_t*)0x7fff001fed6c = t864;
    *(uint8_t*)0x7fff001fed6b = t865;
    *(uint8_t*)0x7fff001fed6a = t866;
    *(uint8_t*)0x7fff001fed69 = t867;
    *(uint64_t*)0x7fff001fed68 = v11239;

    // 0x140e7a5a8: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11961;

    // 0x140e7a5ea: mov qword ptr [r12 + rcx], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x4e;
    *(uint64_t*)0x7fff001ff008 = v12031;

    // 0x140e7a605: cmp r8, rax
    *(bytes<0>*)<sym> = t868;

    // 0x140e7a610: movzx eax, dl
    *(bytes<0>*)<sym> = t869;
    *(bytes<0>*)<sym> = t870;

    // 0x140e7a613: and ecx, eax
    *(bytes<0>*)<sym> = t871;

    // 0x140e7a644: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t872;
    *(uint8_t*)0x7fff001fede6 = t873;
    *(uint8_t*)0x7fff001fede5 = t874;
    *(uint8_t*)0x7fff001fede4 = t875;
    *(uint8_t*)0x7fff001fede3 = t876;
    *(uint8_t*)0x7fff001fede2 = t877;
    *(uint8_t*)0x7fff001fede1 = t878;
    *(uint64_t*)0x7fff001fede0 = v12146;

    // 0x140e7a689: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t879;
    *(uint8_t*)0x7fff001fee16 = t880;
    *(uint8_t*)0x7fff001fee15 = t881;
    *(uint8_t*)0x7fff001fee14 = t882;
    *(uint8_t*)0x7fff001fee13 = t883;
    *(uint8_t*)0x7fff001fee12 = t884;
    *(uint8_t*)0x7fff001fee11 = t885;
    *(uint64_t*)0x7fff001fee10 = v12240;

    // 0x140e7a7db: mov edx, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t886;

    // 0x140e7a831: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t887;
    *(uint8_t*)0x7fff001fedee = t888;
    *(uint8_t*)0x7fff001feded = t889;
    *(uint8_t*)0x7fff001fedec = t890;
    *(uint8_t*)0x7fff001fedeb = t891;
    *(uint8_t*)0x7fff001fedea = t892;
    *(uint8_t*)0x7fff001fede9 = t893;
    *(uint64_t*)0x7fff001fede8 = v12673;

    // 0x140e7a83f: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t894;
    *(uint8_t*)0x7fff001fedf6 = t895;
    *(uint8_t*)0x7fff001fedf5 = t896;
    *(uint8_t*)0x7fff001fedf4 = t897;
    *(uint8_t*)0x7fff001fedf3 = t898;
    *(uint8_t*)0x7fff001fedf2 = t899;
    *(uint8_t*)0x7fff001fedf1 = t900;
    *(uint64_t*)0x7fff001fedf0 = v12484;

    // 0x140e7a866: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t901;
    *(uint8_t*)0x7fff001fedde = t902;
    *(uint8_t*)0x7fff001feddd = t903;
    *(uint8_t*)0x7fff001feddc = t904;
    *(uint8_t*)0x7fff001feddb = t905;
    *(uint8_t*)0x7fff001fedda = t906;
    *(uint8_t*)0x7fff001fedd9 = t907;
    *(uint64_t*)0x7fff001fedd8 = v12758;

    // 0x140e7a8ce: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t908;
    *(uint8_t*)0x7fff001fee46 = t909;
    *(uint8_t*)0x7fff001fee45 = t910;
    *(uint8_t*)0x7fff001fee44 = t911;
    *(uint8_t*)0x7fff001fee43 = t912;
    *(uint8_t*)0x7fff001fee42 = t913;
    *(uint8_t*)0x7fff001fee41 = t914;
    *(uint64_t*)0x7fff001fee40 = v12846;

    // 0x140e7a8d2: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t915;
    *(uint8_t*)0x7fff001fee4e = t916;
    *(uint8_t*)0x7fff001fee4d = t917;
    *(uint8_t*)0x7fff001fee4c = t918;
    *(uint8_t*)0x7fff001fee4b = t919;
    *(uint8_t*)0x7fff001fee4a = t920;
    *(uint8_t*)0x7fff001fee49 = t921;
    *(uint64_t*)0x7fff001fee48 = v12490;

    // 0x140e7a8d7: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t922;
    *(uint8_t*)0x7fff001fee76 = t923;
    *(uint8_t*)0x7fff001fee75 = t924;
    *(uint8_t*)0x7fff001fee74 = t925;
    *(uint8_t*)0x7fff001fee73 = t926;
    *(uint8_t*)0x7fff001fee72 = t927;
    *(uint8_t*)0x7fff001fee71 = t928;
    *(uint64_t*)0x7fff001fee70 = v12634;

    // 0x140e7a8dc: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t929;
    *(uint8_t*)0x7fff001fee8e = t930;
    *(uint8_t*)0x7fff001fee8d = t931;
    *(uint8_t*)0x7fff001fee8c = t932;
    *(uint8_t*)0x7fff001fee8b = t933;
    *(uint8_t*)0x7fff001fee8a = t934;
    *(uint8_t*)0x7fff001fee89 = t935;
    *(uint64_t*)0x7fff001fee88 = v12741;

    // 0x140e7a8e1: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t936;
    *(uint8_t*)0x7fff001fee96 = t937;
    *(uint8_t*)0x7fff001fee95 = t938;
    *(uint8_t*)0x7fff001fee94 = t939;
    *(uint8_t*)0x7fff001fee93 = t940;
    *(uint8_t*)0x7fff001fee92 = t941;
    *(uint8_t*)0x7fff001fee91 = t942;
    *(uint64_t*)0x7fff001fee90 = v12792;

    // 0x140e7a906: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t943;
    *(uint8_t*)0x7fff001fee06 = t944;
    *(uint8_t*)0x7fff001fee05 = t945;
    *(uint8_t*)0x7fff001fee04 = t946;
    *(uint8_t*)0x7fff001fee03 = t947;
    *(uint8_t*)0x7fff001fee02 = t948;
    *(uint8_t*)0x7fff001fee01 = t949;
    *(uint64_t*)0x7fff001fee00 = v12932;

    // 0x140e7a983: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t950;
    *(uint8_t*)0x7fff001fedfe = t951;
    *(uint8_t*)0x7fff001fedfd = t952;
    *(uint8_t*)0x7fff001fedfc = t953;
    *(uint8_t*)0x7fff001fedfb = t954;
    *(uint8_t*)0x7fff001fedfa = t955;
    *(uint8_t*)0x7fff001fedf9 = t956;
    *(uint64_t*)0x7fff001fedf8 = v13067;

    // 0x140e7a991: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t957;
    *(uint8_t*)0x7fff001fedb6 = t958;
    *(uint8_t*)0x7fff001fedb5 = t959;
    *(uint8_t*)0x7fff001fedb4 = t960;
    *(uint8_t*)0x7fff001fedb3 = t961;
    *(uint8_t*)0x7fff001fedb2 = t962;
    *(uint8_t*)0x7fff001fedb1 = t963;
    *(uint64_t*)0x7fff001fedb0 = v13094;

    // 0x140e7a99c: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t964;
    *(uint8_t*)0x7fff001fee1e = t965;
    *(uint8_t*)0x7fff001fee1d = t966;
    *(uint8_t*)0x7fff001fee1c = t967;
    *(uint8_t*)0x7fff001fee1b = t968;
    *(uint8_t*)0x7fff001fee1a = t969;
    *(uint8_t*)0x7fff001fee19 = t970;
    *(uint64_t*)0x7fff001fee18 = v13121;

    // 0x140e7a9a0: movzx r9d, dl
    *(bytes<0>*)<sym> = t971;
    *(bytes<0>*)<sym> = t972;

    // 0x140e7a9af: mov qword ptr [r12 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t973;
    *(uint8_t*)0x7fff001feece = t974;
    *(uint8_t*)0x7fff001feecd = t975;
    *(uint8_t*)0x7fff001feecc = t976;
    *(uint8_t*)0x7fff001feecb = t977;
    *(uint8_t*)0x7fff001feeca = t978;
    *(uint8_t*)0x7fff001feec9 = t979;
    *(uint64_t*)0x7fff001feec8 = v13151;

    // 0x140e7a9f4: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t980;
    *(uint8_t*)0x7fff001feeee = t981;
    *(uint8_t*)0x7fff001feeed = t982;
    *(uint8_t*)0x7fff001feeec = t983;
    *(uint8_t*)0x7fff001feeeb = t984;
    *(uint8_t*)0x7fff001feeea = t985;
    *(uint8_t*)0x7fff001feee9 = t986;
    *(uint64_t*)0x7fff001feee8 = v13206;

    // 0x140e7aa70: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t987;
    *(uint8_t*)0x7fff001fef36 = t988;
    *(uint8_t*)0x7fff001fef35 = t989;
    *(uint8_t*)0x7fff001fef34 = t990;
    *(uint8_t*)0x7fff001fef33 = t991;
    *(uint8_t*)0x7fff001fef32 = t992;
    *(uint8_t*)0x7fff001fef31 = t993;
    *(uint64_t*)0x7fff001fef30 = v13337;

    // 0x140e7ab24: mov qword ptr [rbx + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t994;
    *(uint8_t*)0x7fff001fef3e = t995;
    *(uint8_t*)0x7fff001fef3d = t996;
    *(uint8_t*)0x7fff001fef3c = t997;
    *(uint8_t*)0x7fff001fef3b = t998;
    *(uint8_t*)0x7fff001fef3a = t999;
    *(uint8_t*)0x7fff001fef39 = t1000;
    *(uint64_t*)0x7fff001fef38 = v13509;

    // 0x140e7ab48: mov qword ptr [rbx + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t1001;
    *(uint8_t*)0x7fff001fef46 = t1002;
    *(uint8_t*)0x7fff001fef45 = t1003;
    *(uint8_t*)0x7fff001fef44 = t1004;
    *(uint8_t*)0x7fff001fef43 = t1005;
    *(uint8_t*)0x7fff001fef42 = t1006;
    *(uint8_t*)0x7fff001fef41 = t1007;
    *(uint64_t*)0x7fff001fef40 = v13550;

    // 0x140e7ab57: mov qword ptr [rbx + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = t1008;
    *(uint8_t*)0x7fff001fef6e = t1009;
    *(uint8_t*)0x7fff001fef6d = t1010;
    *(uint8_t*)0x7fff001fef6c = t1011;
    *(uint8_t*)0x7fff001fef6b = t1012;
    *(uint8_t*)0x7fff001fef6a = t1013;
    *(uint8_t*)0x7fff001fef69 = t1014;
    *(uint64_t*)0x7fff001fef68 = v13571;

    // 0x140e7ab82: mov qword ptr [rbx + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t1015;
    *(uint8_t*)0x7fff001fef96 = t1016;
    *(uint8_t*)0x7fff001fef95 = t1017;
    *(uint8_t*)0x7fff001fef94 = t1018;
    *(uint8_t*)0x7fff001fef93 = t1019;
    *(uint8_t*)0x7fff001fef92 = t1020;
    *(uint8_t*)0x7fff001fef91 = t1021;
    *(uint64_t*)0x7fff001fef90 = v13606;

    // 0x140e7abc2: mov qword ptr [rbx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t1022;
    *(uint8_t*)0x7fff001fef9e = t1023;
    *(uint8_t*)0x7fff001fef9d = t1024;
    *(uint8_t*)0x7fff001fef9c = t1025;
    *(uint8_t*)0x7fff001fef9b = t1026;
    *(uint8_t*)0x7fff001fef9a = t1027;
    *(uint8_t*)0x7fff001fef99 = t1028;
    *(uint64_t*)0x7fff001fef98 = v13680;

    // 0x140e7acbe: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t1029;
    *(uint8_t*)0x7fff001fefb6 = t1030;
    *(uint8_t*)0x7fff001fefb5 = t1031;
    *(uint8_t*)0x7fff001fefb4 = t1032;
    *(uint8_t*)0x7fff001fefb3 = t1033;
    *(uint8_t*)0x7fff001fefb2 = t1034;
    *(uint8_t*)0x7fff001fefb1 = t1035;
    *(uint64_t*)0x7fff001fefb0 = v13930;

    // 0x140e7ad1e: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t1036;
    *(uint8_t*)0x7fff001fefde = t1037;
    *(uint8_t*)0x7fff001fefdd = t1038;
    *(uint8_t*)0x7fff001fefdc = t1039;
    *(uint8_t*)0x7fff001fefdb = t1040;
    *(uint8_t*)0x7fff001fefda = t1041;
    *(uint8_t*)0x7fff001fefd9 = t1042;
    *(uint64_t*)0x7fff001fefd8 = v14043;

    // 0x140440960: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x9;
    *(uint64_t*)0x7fff001fee38 = 0x140440965;

    // 0x14044096d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x9;
    *(uint64_t*)0x7fff001feff8 = 0x140440971;

    // 0x1401c4ed0: push r15
    *(uint8_t*)0x7fff001feff7 = t1043;
    *(uint8_t*)0x7fff001feff6 = t1044;
    *(uint8_t*)0x7fff001feff5 = t1045;
    *(uint8_t*)0x7fff001feff4 = t1046;
    *(uint8_t*)0x7fff001feff3 = t1047;
    *(uint8_t*)0x7fff001feff2 = t1048;
    *(uint8_t*)0x7fff001feff1 = t1049;
    *(uint64_t*)0x7fff001feff0 = v14286;

    // 0x1401c4ed2: push r14
    *(uint8_t*)0x7fff001fefef = t1050;
    *(uint8_t*)0x7fff001fefee = t1051;
    *(uint8_t*)0x7fff001fefed = t1052;
    *(uint8_t*)0x7fff001fefec = t1053;
    *(uint8_t*)0x7fff001fefeb = t1054;
    *(uint8_t*)0x7fff001fefea = t1055;
    *(uint8_t*)0x7fff001fefe9 = t1056;
    *(uint64_t*)0x7fff001fefe8 = v14262;

    // 0x1401c4ed4: push r13
    *(uint8_t*)0x7fff001fefe7 = t1057;
    *(uint8_t*)0x7fff001fefe6 = t1058;
    *(uint8_t*)0x7fff001fefe5 = t1059;
    *(uint8_t*)0x7fff001fefe4 = t1060;
    *(uint8_t*)0x7fff001fefe3 = t1061;
    *(uint8_t*)0x7fff001fefe2 = t1062;
    *(uint8_t*)0x7fff001fefe1 = t1063;
    *(uint64_t*)0x7fff001fefe0 = v14284;

    // 0x1401c4ed6: push r12
    *(uint8_t*)0x7fff001fefdf = t1064;
    *(uint8_t*)0x7fff001fefde = t1065;
    *(uint8_t*)0x7fff001fefdd = t1066;
    *(uint8_t*)0x7fff001fefdc = t1067;
    *(uint8_t*)0x7fff001fefdb = t1068;
    *(uint8_t*)0x7fff001fefda = t1069;
    *(uint8_t*)0x7fff001fefd9 = t1070;
    *(uint64_t*)0x7fff001fefd8 = v14260;

    // 0x1401c4ed8: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1071;
    *(uint8_t*)0x7fff001fefd6 = t1072;
    *(uint8_t*)0x7fff001fefd5 = t1073;
    *(uint8_t*)0x7fff001fefd4 = t1074;
    *(uint8_t*)0x7fff001fefd3 = t1075;
    *(uint8_t*)0x7fff001fefd2 = t1076;
    *(uint8_t*)0x7fff001fefd1 = t1077;
    *(uint64_t*)0x7fff001fefd0 = v14270;

    // 0x1401c4ed9: push rdi
    *(uint8_t*)0x7fff001fefcf = t1078;
    *(uint8_t*)0x7fff001fefce = t1079;
    *(uint8_t*)0x7fff001fefcd = t1080;
    *(uint8_t*)0x7fff001fefcc = t1081;
    *(uint8_t*)0x7fff001fefcb = t1082;
    *(uint8_t*)0x7fff001fefca = t1083;
    *(uint8_t*)0x7fff001fefc9 = t1084;
    *(uint64_t*)0x7fff001fefc8 = v14302;

    // 0x1401c4eda: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1085;
    *(uint8_t*)0x7fff001fefc6 = t1086;
    *(uint8_t*)0x7fff001fefc5 = t1087;
    *(uint8_t*)0x7fff001fefc4 = t1088;
    *(uint8_t*)0x7fff001fefc3 = t1089;
    *(uint8_t*)0x7fff001fefc2 = t1090;
    *(uint8_t*)0x7fff001fefc1 = t1091;
    *(uint64_t*)0x7fff001fefc0 = v14292;

    // 0x1401c4edb: push rbx
    *(uint8_t*)0x7fff001fefbf = t1092;
    *(uint8_t*)0x7fff001fefbe = t1093;
    *(uint8_t*)0x7fff001fefbd = t1094;
    *(uint8_t*)0x7fff001fefbc = t1095;
    *(uint8_t*)0x7fff001fefbb = t1096;
    *(uint8_t*)0x7fff001fefba = t1097;
    *(uint8_t*)0x7fff001fefb9 = t1098;
    *(uint64_t*)0x7fff001fefb8 = v14300;

    // 0x1401c4ee3: mov dword ptr [rsp + 0x34], r8d
    *(uint8_t*)0x7fff001fef47 = t1099;
    *(uint8_t*)0x7fff001fef46 = t1100;
    *(uint8_t*)0x7fff001fef45 = t1101;
    *(uint8_t*)0x7fff001fef44 = t1102;
    *(uint32_t*)0x7fff001fef44 = t1103;

    // 0x1401c4ee8: mov qword ptr [rsp + 0x38], rcx
    *(uint8_t*)0x7fff001fef4f = t1104;
    *(uint8_t*)0x7fff001fef4e = t1105;
    *(uint8_t*)0x7fff001fef4d = t1106;
    *(uint8_t*)0x7fff001fef4c = t1107;
    *(uint8_t*)0x7fff001fef4b = t1108;
    *(uint8_t*)0x7fff001fef4a = t1109;
    *(uint8_t*)0x7fff001fef49 = t1110;
    *(uint64_t*)0x7fff001fef48 = v14250;

    // 0x1401c4f2a: mov qword ptr [rsp + 0x40], rdx
    *(uint8_t*)0x7fff001fef57 = t1111;
    *(uint8_t*)0x7fff001fef56 = t1112;
    *(uint8_t*)0x7fff001fef55 = t1113;
    *(uint8_t*)0x7fff001fef54 = t1114;
    *(uint8_t*)0x7fff001fef53 = t1115;
    *(uint8_t*)0x7fff001fef52 = t1116;
    *(uint8_t*)0x7fff001fef51 = t1117;
    *(uint64_t*)0x7fff001fef50 = v14306;

    // 0x1401c4f55: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fef6f = t1118;
    *(uint8_t*)0x7fff001fef6e = t1119;
    *(uint8_t*)0x7fff001fef6d = t1120;
    *(uint8_t*)0x7fff001fef6c = t1121;
    *(uint8_t*)0x7fff001fef6b = t1122;
    *(uint8_t*)0x7fff001fef6a = t1123;
    *(uint8_t*)0x7fff001fef69 = t1124;
    *(uint64_t*)0x7fff001fef68 = v14524;

    // 0x1401c4f5a: call 0x14027c200
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0x1c;
    *(uint8_t*)0x7fff001fef09 = 0x4f;
    *(uint64_t*)0x7fff001fef08 = 0x1401c4f5f;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t1125;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t1126;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xef;
    *(uint64_t*)0x7fff001fef00 = v14538;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x40;
    *(uint8_t*)0x7fff001feefa = 0x27;
    *(uint8_t*)0x7fff001feef9 = 0xc3;
    *(uint64_t*)0x7fff001feef8 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001feef7 = 0x1;
    *(uint8_t*)0x7fff001feef6 = 0x1;
    *(uint8_t*)0x7fff001feef5 = 0x1;
    *(uint8_t*)0x7fff001feef4 = 0x1;
    *(uint8_t*)0x7fff001feef3 = 0x1;
    *(uint8_t*)0x7fff001feef2 = 0x1;
    *(uint8_t*)0x7fff001feef1 = 0x1;
    *(uint64_t*)0x7fff001feef0 = v14576;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001feeef = t1118;
    *(uint8_t*)0x7fff001feeee = t1119;
    *(uint8_t*)0x7fff001feeed = t1120;
    *(uint8_t*)0x7fff001feeec = t1121;
    *(uint8_t*)0x7fff001feeeb = t1122;
    *(uint8_t*)0x7fff001feeea = t1123;
    *(uint8_t*)0x7fff001feee9 = t1124;
    *(uint64_t*)0x7fff001feee8 = v14524;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v14578;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x7f;
    *(uint8_t*)0x7fff001feedc = 0xff;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x1f;
    *(uint8_t*)0x7fff001feed9 = 0xef;
    *(uint64_t*)0x7fff001feed8 = v14540;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x7f;
    *(uint8_t*)0x7fff001feed4 = 0xff;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x1f;
    *(uint8_t*)0x7fff001feed1 = 0xef;
    *(uint64_t*)0x7fff001feed0 = v14572;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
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

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x27;
    *(uint8_t*)0x7fff001fee99 = 0xc3;
    *(uint64_t*)0x7fff001fee98 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v14531;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x3;
    *(uint8_t*)0x7fff001fee81 = 0x6;
    *(uint8_t*)0x7fff001fee80 = 0xa9;
    *(uint32_t*)0x7fff001fee80 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee87 = 0x2;
    *(uint8_t*)0x7fff001fee86 = 0x10;
    *(uint8_t*)0x7fff001fee85 = 0x8;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint32_t*)0x7fff001fee84 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee8b = 0x7f;
    *(uint8_t*)0x7fff001fee8a = 0xba;
    *(uint8_t*)0x7fff001fee89 = 0xe3;
    *(uint32_t*)0x7fff001fee88 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee8f = 0xbf;
    *(uint8_t*)0x7fff001fee8e = 0xeb;
    *(uint8_t*)0x7fff001fee8d = 0xfb;
    *(uint8_t*)0x7fff001fee8c = 0xff;
    *(uint32_t*)0x7fff001fee8c = 0xbfebfbff;
```
