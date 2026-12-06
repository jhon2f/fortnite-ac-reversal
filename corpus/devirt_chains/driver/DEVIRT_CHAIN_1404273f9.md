# Devirtualized pseudocode — chain driver_1404273f9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404273f9` |
| seed | `0x615501241390d16b` |
| insns_emulated | `4000` |
| expected_insns | `18438` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140072881` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3657 |
| raw mem_writes | 2148 |
| stmts after lifting | 5805 |
| constant-only writes before fold | 4393 |
| constant-only writes after fold  | 4393 |
| byte-stores coalesced | 194 |
| stmts killed by DCE | 3201 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0xcfc14bac06bc9f61
   rcx = 0x2
   rdx = 0xc82b236d9fc96989
   r12 = 0xd718f1f22948e3e4
   r13 = 0x40bd32e4
   rsp = 0x7fff001feaf0
   rip = 0x140072884
```

## CSE common sub-expressions

```
    t1 = (v11798 & v11588)
    t2 = (v11807 & v11588)
    t3 = (v11796 >> 0x28)
    t4 = zext<?>(v11838)
    t5 = (v11839 << 0x28)
    t6 = (v11847 | v11809)
    t7 = (v11872 - v11854)
    t8 = (v11897 - v11854)
    t9 = (v11899 - v11882)
   t10 = (v12904 ^ v12900)
   t11 = (v12906 * v12900)
   t12 = (v12917 >> 0x3c)
   t13 = (v12941 >> 0x4)
   t14 = zext<?>(v12952)
   t15 = (v12945 >> (zext<64>(extract<7:0>(v12919)) & 0x3f))
   t16 = (v12955 ^ v12913)
   t17 = (v12962 * v12900)
   t18 = (v12975 ^ v12973)
   t19 = (v12977 * v12973)
   t20 = (v12988 >> 0x3c)
   t21 = (v12997 >> 0x4)
   t22 = zext<?>(v13008)
   t23 = (v13001 >> (zext<64>(extract<7:0>(v12990)) & 0x3f))
   t24 = (v13011 ^ v12984)
   t25 = (v13018 * v12973)
   t26 = (v12969 ^ v13025)
   t27 = concat(0x0, ((v13143 == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v13147)
   t29 = (v13159 ^ v13157)
   t30 = (v13161 * v13157)
   t31 = (v13172 >> 0x3c)
   t32 = (v13181 >> 0x4)
   t33 = zext<?>(v13192)
   t34 = (v13185 >> (zext<64>(extract<7:0>(v13174)) & 0x3f))
   t35 = (v13195 ^ v13168)
   t36 = (v13202 * v13157)
   t37 = (v13209 ^ v13025)
   t38 = concat(0x0, ((v13235 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v13239)
   t40 = (v13251 ^ v13249)
   t41 = (v13253 * v13249)
   t42 = (v13264 >> 0x3c)
   t43 = (v13273 >> 0x4)
   t44 = zext<?>(v13284)
   t45 = (v13277 >> (zext<64>(extract<7:0>(v13266)) & 0x3f))
   t46 = (v13287 ^ v13260)
   t47 = (v13294 * v13249)
   t48 = concat(extract<63:8>(v13305), (((v13143 == 1) ? 0x1 : 0x0) & ((v13235 == 1) ? 0x1 : 0x0)))
   t49 = concat(extract<63:8>(v13305), ((((v13143 == 1) ? 0x1 : 0x0) & ((v13235 == 1) ? 0x1 : 0x0)) & 0x1))
   t50 = (v13301 ^ v13025)
   t51 = concat(0x0, ((v13343 == 1) ? 0x1 : 0x0))
   t52 = (v13356 ^ v13354)
   t53 = (v13358 * v13354)
   t54 = (v13369 >> 0x3c)
   t55 = (v13378 >> 0x4)
   t56 = zext<?>(v13391)
   t57 = (v13384 >> (zext<64>(extract<7:0>(v13371)) & 0x3f))
   t58 = (v13394 ^ v13380)
   t59 = (v13401 * v13354)
   t60 = (v13408 ^ v13025)
   t61 = (v13412 - v12319)
   t62 = (v13430 - v12574)
   t63 = (v13446 - v13106)
   t64 = zext<?>(v13462)
   t65 = (v13467 ^ v13465)
   t66 = (v13471 * v13465)
   t67 = (v13482 >> 0x3c)
   t68 = (v13491 >> 0x4)
   t69 = zext<?>(v13502)
   t70 = (v13495 >> (zext<64>(extract<7:0>(v13484)) & 0x3f))
   t71 = (v13512 + v13454)
   t72 = (v13524 ^ v13522)
   t73 = (v13526 * v13522)
   t74 = (v13537 >> 0x3c)
   t75 = (v13546 >> 0x4)
   t76 = zext<?>(v13557)
   t77 = (v13550 >> (zext<64>(extract<7:0>(v13539)) & 0x3f))
   t78 = (v13505 ^ v13478)
   t79 = (v13567 * v13465)
   t80 = (v13560 ^ v13533)
   t81 = (v13578 * v13522)
   t82 = zext<?>(v13590)
   t83 = zext<?>(v13593)
   t84 = (v13514 * v13594)
   t85 = (v13585 ^ v13574)
   t86 = concat(0x0, ((v13638 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v13642)
   t88 = (v13658 ^ v13656)
   t89 = (v13660 * v13656)
   t90 = (v13671 >> 0x3c)
   t91 = (v13680 >> 0x4)
   t92 = zext<?>(v13693)
   t93 = (v13686 >> (zext<64>(extract<7:0>(v13673)) & 0x3f))
   t94 = (v13696 ^ v13667)
   t95 = (v13703 * v13656)
   t96 = (v13710 ^ v13574)
   t97 = concat(0x0, ((v13736 == 1) ? 0x1 : 0x0))
   t98 = (v13759 ^ v13757)
   t99 = (v13772 * v13757)
  t100 = (v13783 >> 0x3c)
  t101 = (v13792 >> 0x4)
  t102 = zext<?>(v13807)
  t103 = (v13800 >> (zext<64>(extract<7:0>(v13785)) & 0x3f))
  t104 = (v13810 ^ v13779)
  t105 = (v13817 * v13757)
  t106 = concat(extract<63:8>(v13828), (((v13638 == 1) ? 0x1 : 0x0) & ((v13736 == 1) ? 0x1 : 0x0)))
  t107 = concat(extract<63:8>(v13828), ((((v13638 == 1) ? 0x1 : 0x0) & ((v13736 == 1) ? 0x1 : 0x0)) & v2934))
  t108 = (v13824 ^ v13574)
  t109 = concat(0x0, ((v13866 == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v13870)
  t111 = (v13886 ^ v13884)
  t112 = (v13888 * v13884)
  t113 = (v13899 >> 0x3c)
  t114 = (v13908 >> 0x4)
  t115 = zext<?>(v13919)
  t116 = (v13912 >> (zext<64>(extract<7:0>(v13901)) & 0x3f))
  t117 = (v13922 ^ v13895)
  t118 = (v13929 * v13884)
  t119 = (v13936 ^ v13574)
  t120 = (v13958 - v12319)
  t121 = (v13960 - v12574)
  t122 = (v13976 - v13984)
  t123 = (v13986 - v13612)
  t124 = (v14015 + v14007)
  t125 = zext<?>(v14026)
  t126 = zext<?>(v14029)
  t127 = (v14017 * v14030)
  t128 = (v13984 + v13994)
  t129 = (v13077 + v14052)
  t130 = (v14065 + v14048)
  t131 = (v14081 - v14073)
  t132 = (v14572 - v13612)
  t133 = (v14580 - v14048)
  t134 = (v14588 - v14246)
  t135 = (v14604 + v14596)
  t136 = (v14616 + v14052)
  t137 = (v14624 + v14048)
  t138 = (v14632 + v14246)
  t139 = (v14650 + v14648)
  t140 = zext<?>(v16167)
  t141 = zext<?>(v16170)
  t142 = zext<?>(v16178)
  t143 = zext<?>(v16181)
  t144 = zext<?>(v16254)
  t145 = zext<?>(v16257)
  t146 = zext<?>(v16265)
  t147 = zext<?>(v16273)
  t148 = zext<?>(v16290)
  t149 = zext<?>(v16298)
  t150 = zext<?>(v16306)
  t151 = (v16366 * v16321)
  t152 = (v16358 * v16321)
  t153 = extract<127:64>((0x92cf511900000000 * zext<?>(v16321)))
  t154 = (v16390 + v16385)
  t155 = (v16389 + v16137)
  t156 = ((v16394 + v16157) + zext<?>(v16404))
  t157 = (v16444 ^ v16440)
  t158 = (v16446 * v16440)
  t159 = (v16457 >> 0x3c)
  t160 = (v16466 >> 0x4)
  t161 = zext<?>(v16479)
  t162 = (v16472 >> (zext<64>(extract<7:0>(v16459)) & 0x3f))
  t163 = (v16482 ^ v16453)
  t164 = (v16498 ^ v16496)
  t165 = (v16500 * v16496)
  t166 = (v16511 >> 0x3c)
  t167 = (v16520 >> 0x4)
  t168 = zext<?>(v16533)
  t169 = (v16526 >> (zext<64>(extract<7:0>(v16513)) & 0x3f))
  t170 = (v16489 * v16440)
  t171 = (v16536 ^ v16522)
  t172 = (v16547 * v16496)
  t173 = (v16554 ^ v16543)
  t174 = (v16565 ^ v16558)
  t175 = (v16567 + v2831)
  t176 = (v16582 + v2953)
  t177 = (v16592 * v16574)
  t178 = (v16584 + v16594)
  t179 = concat(0x0, (0x1 | ((v13736 == 0) ? 0x1 : 0x0)))
  t180 = concat(0x0, ((v13866 == 0) ? 0x1 : 0x0))
  t181 = concat(0x0, (((v13866 == 0) ? 0x1 : 0x0) | ((v13638 == 0) ? 0x1 : 0x0)))
  t182 = concat(0x0, ((((v13866 == 0) ? 0x1 : 0x0) | ((v13638 == 0) ? 0x1 : 0x0)) | (0x1 | ((v13736 == 0) ? 0x1 : 0x0))))
  t183 = zext<?>(v16639)
  t184 = (v16642 * v16598)
  t185 = (v16653 * v16574)
  t186 = (v16659 + v16655)
  t187 = (v16661 + v16649)
  t188 = (v17928 + v17926)
  t189 = concat(extract<63:8>(v17928), 0x0)
  t190 = extract<63:56>(v2048)
  t191 = extract<55:48>(v2048)
  t192 = extract<47:40>(v2048)
  t193 = extract<39:32>(v2048)
  t194 = extract<31:24>(v2048)
  t195 = extract<23:16>(v2048)
  t196 = extract<15:8>(v2048)
  t197 = extract<63:56>(v2050)
  t198 = extract<55:48>(v2050)
  t199 = extract<47:40>(v2050)
  t200 = extract<39:32>(v2050)
  t201 = extract<31:24>(v2050)
  t202 = extract<23:16>(v2050)
  t203 = extract<15:8>(v2050)
  t204 = extract<63:56>(v2054)
  t205 = extract<55:48>(v2054)
  t206 = extract<47:40>(v2054)
  t207 = extract<39:32>(v2054)
  t208 = extract<31:24>(v2054)
  t209 = extract<23:16>(v2054)
  t210 = extract<15:8>(v2054)
  t211 = extract<63:56>(v2058)
  t212 = extract<55:48>(v2058)
  t213 = extract<47:40>(v2058)
  t214 = extract<39:32>(v2058)
  t215 = extract<31:24>(v2058)
  t216 = extract<23:16>(v2058)
  t217 = extract<15:8>(v2058)
  t218 = extract<63:56>(v2056)
  t219 = extract<55:48>(v2056)
  t220 = extract<47:40>(v2056)
  t221 = extract<39:32>(v2056)
  t222 = extract<31:24>(v2056)
  t223 = extract<23:16>(v2056)
  t224 = extract<15:8>(v2056)
  t225 = extract<63:56>(v2051)
  t226 = extract<55:48>(v2051)
  t227 = extract<47:40>(v2051)
  t228 = extract<39:32>(v2051)
  t229 = extract<31:24>(v2051)
  t230 = extract<23:16>(v2051)
  t231 = extract<15:8>(v2051)
  t232 = extract<63:56>(v2053)
  t233 = extract<55:48>(v2053)
  t234 = extract<47:40>(v2053)
  t235 = extract<39:32>(v2053)
  t236 = extract<31:24>(v2053)
  t237 = extract<23:16>(v2053)
  t238 = extract<15:8>(v2053)
  t239 = extract<63:56>(v2055)
  t240 = extract<55:48>(v2055)
  t241 = extract<47:40>(v2055)
  t242 = extract<39:32>(v2055)
  t243 = extract<31:24>(v2055)
  t244 = extract<23:16>(v2055)
  t245 = extract<15:8>(v2055)
  t246 = extract<63:56>(v2057)
  t247 = extract<55:48>(v2057)
  t248 = extract<47:40>(v2057)
  t249 = extract<39:32>(v2057)
  t250 = extract<31:24>(v2057)
  t251 = extract<23:16>(v2057)
  t252 = extract<15:8>(v2057)
  t253 = extract<63:56>(v2403)
  t254 = extract<55:48>(v2403)
  t255 = extract<47:40>(v2403)
  t256 = extract<39:32>(v2403)
  t257 = extract<31:24>(v2403)
  t258 = extract<23:16>(v2403)
  t259 = extract<15:8>(v2403)
  t260 = extract<63:56>(v2059)
  t261 = extract<55:48>(v2059)
  t262 = extract<47:40>(v2059)
  t263 = extract<39:32>(v2059)
  t264 = extract<31:24>(v2059)
  t265 = extract<23:16>(v2059)
  t266 = extract<15:8>(v2059)
  t267 = extract<63:56>(v2049)
  t268 = extract<55:48>(v2049)
  t269 = extract<47:40>(v2049)
  t270 = extract<39:32>(v2049)
  t271 = extract<31:24>(v2049)
  t272 = extract<23:16>(v2049)
  t273 = extract<15:8>(v2049)
  t274 = extract<63:56>(v2953)
  t275 = extract<55:48>(v2953)
  t276 = extract<47:40>(v2953)
  t277 = extract<39:32>(v2953)
  t278 = extract<31:24>(v2953)
  t279 = extract<23:16>(v2953)
  t280 = extract<15:8>(v2953)
  t281 = extract<63:56>(v2992)
  t282 = extract<55:48>(v2992)
  t283 = extract<47:40>(v2992)
  t284 = extract<39:32>(v2992)
  t285 = extract<31:24>(v2992)
  t286 = extract<23:16>(v2992)
  t287 = extract<15:8>(v2992)
  t288 = extract<63:56>(v3005)
  t289 = extract<55:48>(v3005)
  t290 = extract<47:40>(v3005)
  t291 = extract<39:32>(v3005)
  t292 = extract<31:24>(v3005)
  t293 = extract<23:16>(v3005)
  t294 = extract<15:8>(v3005)
  t295 = extract<63:56>(v3044)
  t296 = extract<55:48>(v3044)
  t297 = extract<47:40>(v3044)
  t298 = extract<39:32>(v3044)
  t299 = extract<31:24>(v3044)
  t300 = extract<23:16>(v3044)
  t301 = extract<15:8>(v3044)
  t302 = extract<31:0>(v11816)
  t303 = extract<63:56>(v11854)
  t304 = extract<55:48>(v11854)
  t305 = extract<47:40>(v11854)
  t306 = extract<39:32>(v11854)
  t307 = extract<31:24>(v11854)
  t308 = extract<23:16>(v11854)
  t309 = extract<15:8>(v11854)
  t310 = extract<63:56>(v11882)
  t311 = extract<55:48>(v11882)
  t312 = extract<47:40>(v11882)
  t313 = extract<39:32>(v11882)
  t314 = extract<31:24>(v11882)
  t315 = extract<23:16>(v11882)
  t316 = extract<15:8>(v11882)
  t317 = extract<63:56>(v11915)
  t318 = extract<55:48>(v11915)
  t319 = extract<47:40>(v11915)
  t320 = extract<39:32>(v11915)
  t321 = extract<31:24>(v11915)
  t322 = extract<23:16>(v11915)
  t323 = extract<15:8>(v11915)
  t324 = extract<31:0>(v12919)
  t325 = extract<31:0>(v12990)
  t326 = (v13121 - v13128)
  t327 = extract<31:0>(v13145)
  t328 = ((v13143 == 1) ? 0x1 : 0x0)
  t329 = extract<31:0>(v13174)
  t330 = (v13213 - v13220)
  t331 = extract<31:0>(v13237)
  t332 = ((v13235 == 1) ? 0x1 : 0x0)
  t333 = extract<31:0>(v13266)
  t334 = (v13321 - v13328)
  t335 = extract<31:0>(v13345)
  t336 = extract<31:0>(v13371)
  t337 = extract<63:56>(v13412)
  t338 = extract<55:48>(v13412)
  t339 = extract<47:40>(v13412)
  t340 = extract<39:32>(v13412)
  t341 = extract<31:24>(v13412)
  t342 = extract<23:16>(v13412)
  t343 = extract<15:8>(v13412)
  t344 = zext<?>(v2963)
  t345 = extract<31:0>(v13484)
  t346 = extract<31:0>(v13539)
  t347 = ((((v13143 == 1) ? 0x1 : 0x0) & ((v13235 == 1) ? 0x1 : 0x0)) & 0x1)
  t348 = zext<?>(v13589)
  t349 = (v13590 & extract<31:0>(v13345))
  t350 = extract<63:56>(v13594)
  t351 = extract<55:48>(v13594)
  t352 = extract<47:40>(v13594)
  t353 = extract<39:32>(v13594)
  t354 = extract<31:24>(v13593)
  t355 = extract<23:16>(v13593)
  t356 = extract<15:8>(v13593)
  t357 = (v13616 - v13623)
  t358 = extract<31:0>(v13640)
  t359 = ((v13638 == 1) ? 0x1 : 0x0)
  t360 = ((v13638 == 0) ? 0x1 : 0x0)
  t361 = extract<31:0>(v13673)
  t362 = (v13714 - v13721)
  t363 = ((v13736 == 0) ? 0x1 : 0x0)
  t364 = extract<63:56>(v13469)
  t365 = extract<55:48>(v13469)
  t366 = extract<47:40>(v13469)
  t367 = extract<39:32>(v13469)
  t368 = extract<31:24>(v13462)
  t369 = extract<23:16>(v13462)
  t370 = extract<15:8>(v13462)
  t371 = extract<31:0>(v13785)
  t372 = (v13844 - v13851)
  t373 = extract<31:0>(v13868)
  t374 = ((v13866 == 1) ? 0x1 : 0x0)
  t375 = ((v13866 == 0) ? 0x1 : 0x0)
  t376 = extract<31:0>(v13901)
  t377 = extract<63:56>(v13940)
  t378 = extract<55:48>(v13940)
  t379 = extract<47:40>(v13940)
  t380 = extract<39:32>(v13940)
  t381 = extract<31:24>(v13940)
  t382 = extract<23:16>(v13940)
  t383 = extract<15:8>(v13940)
  t384 = extract<63:56>(v13612)
  t385 = extract<55:48>(v13612)
  t386 = extract<47:40>(v13612)
  t387 = extract<39:32>(v13612)
  t388 = extract<31:24>(v13612)
  t389 = extract<23:16>(v13612)
  t390 = extract<15:8>(v13612)
  t391 = ((((v13638 == 1) ? 0x1 : 0x0) & ((v13736 == 1) ? 0x1 : 0x0)) & v2934)
  t392 = zext<?>(v14025)
  t393 = (v14026 & v13870)
  t394 = extract<63:56>(v14030)
  t395 = extract<55:48>(v14030)
  t396 = extract<47:40>(v14030)
  t397 = extract<39:32>(v14030)
  t398 = extract<31:24>(v14029)
  t399 = extract<23:16>(v14029)
  t400 = extract<15:8>(v14029)
  t401 = extract<63:56>(v14052)
  t402 = extract<55:48>(v14052)
  t403 = extract<47:40>(v14052)
  t404 = extract<39:32>(v14052)
  t405 = extract<31:24>(v14052)
  t406 = extract<23:16>(v14052)
  t407 = extract<15:8>(v14052)
  t408 = extract<63:56>(v14686)
  t409 = extract<55:48>(v14686)
  t410 = extract<47:40>(v14686)
  t411 = extract<39:32>(v14686)
  t412 = extract<31:24>(v14686)
  t413 = extract<23:16>(v14686)
  t414 = extract<15:8>(v14686)
  t415 = (v16167 & 0x1)
  t416 = (v16178 & 0x1)
  t417 = (v16254 & extract<31:0>(v13345))
  t418 = (v16257 & v16170)
  t419 = (v16265 | 0x1)
  t420 = (extract<31:0>(v16288) & extract<31:0>(v13640))
  t421 = (v16290 & v16181)
  t422 = (v16298 | v16273)
  t423 = extract<63:56>(v16321)
  t424 = extract<55:48>(v16321)
  t425 = extract<47:40>(v16321)
  t426 = extract<39:32>(v16321)
  t427 = extract<31:24>(v16306)
  t428 = extract<23:16>(v16306)
  t429 = extract<15:8>(v16306)
  t430 = extract<63:56>(v16402)
  t431 = extract<55:48>(v16402)
  t432 = extract<47:40>(v16402)
  t433 = extract<39:32>(v16402)
  t434 = extract<31:24>(v16402)
  t435 = extract<23:16>(v16402)
  t436 = extract<15:8>(v16402)
  t437 = extract<63:56>(v16421)
  t438 = extract<55:48>(v16421)
  t439 = extract<47:40>(v16421)
  t440 = extract<39:32>(v16421)
  t441 = extract<31:24>(v16421)
  t442 = extract<23:16>(v16421)
  t443 = extract<15:8>(v16421)
  t444 = extract<31:0>(v16459)
  t445 = extract<31:0>(v16513)
  t446 = ((((v13866 == 0) ? 0x1 : 0x0) | ((v13638 == 0) ? 0x1 : 0x0)) | (0x1 | ((v13736 == 0) ? 0x1 : 0x0)))
  t447 = zext<?>(v16638)
  t448 = extract<63:56>(v16669)
  t449 = extract<55:48>(v16669)
  t450 = extract<47:40>(v16669)
  t451 = extract<39:32>(v16669)
  t452 = extract<31:24>(v16669)
  t453 = extract<23:16>(v16669)
  t454 = extract<15:8>(v16669)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ebaa95: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14006ed32: mov rbp, rsp
    rbp = v2770;

    // 0x14006ed35: sub rsp, 0x340
    rsp = 0x7fff001feaf0;

    // 0x14006ed48: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14006ed5f: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14006ed67: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x14006edad: mov rcx, rdx
    rcx = v2879;

    // 0x14006edb0: mov r9, rdx
    r9 = v2879;

    // 0x14006edcf: imul rdx, rdi
    rdx = v2901;

    // 0x14006ede0: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14006edef: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14006edfe: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14006ee0d: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14006ee1c: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14006ee46: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14006ee8f: mov rcx, r9
    rcx = v2889;

    // 0x14006eea2: imul rdx, rdi
    rdx = v3108;

    // 0x14006eec7: mov rcx, r9
    rcx = v2889;

    // 0x14006eede: imul rdx, rdi
    rdx = v3172;

    // 0x14006ef0a: mov rax, r9
    rax = v2889;

    // 0x14006ef1d: imul rdx, rdi
    rdx = v3236;

    // 0x14006ef61: mov rsi, r11
    rsi = v3202;

    // 0x14006ef6d: mov r8, r10
    r8 = v3138;

    // 0x14006ef90: mov r10, rdx
    r10 = v3406;

    // 0x14006ef9a: mov r14, r8
    r14 = v3357;

    // 0x14006f000: movdqu xmm1, xmmword ptr [r8 + rcx]
    zmm1 = 0x0;

    // 0x14006f02a: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x14006f034: mov rdx, rcx
    rdx = v3635;

    // 0x14006f037: mov r9, rcx
    r9 = v3635;

    // 0x14006f045: mov r15, rsi
    r15 = v3648;

    // 0x14006f04d: pshufd xmm0, xmm1, 0xee
    zmm0 = 0x0;

    // 0x14006f057: mov rdx, r10
    rdx = v3670;

    // 0x14006f07b: mov rdx, rsi
    rdx = v3648;

    // 0x14006f089: mov rdx, r9
    rdx = v3639;

    // 0x14006f08c: mov r14, r9
    r14 = v3639;

    // 0x14006f0a4: mov r12, r13
    r12 = v3681;

    // 0x14006f0ab: mov r11, r10
    r11 = v3670;

    // 0x14006f0cf: mov rax, r15
    rax = v3652;

    // 0x14006f0e3: mov rax, r13
    rax = v3681;

    // 0x14006f12c: mov r11, r14
    r11 = v3756;

    // 0x14006f133: mov rax, r15
    rax = v3652;

    // 0x14006f141: mov r14, r10
    r14 = v3670;

    // 0x14006f148: mov rax, r13
    rax = v3681;

    // 0x14006f1bd: mov rcx, r13
    rcx = v3681;

    // 0x14006f1c4: mov rax, r15
    rax = v3652;

    // 0x14006f205: mov rdi, r13
    rdi = v3681;

    // 0x14006f20c: mov r9, r15
    r9 = v3652;

    // 0x14006f317: mov rdi, r8
    rdi = v4863;

    // 0x14006f31a: xor rdi, rdx
    rdi = v4870;

    // 0x14006f321: mov rax, rdi
    rax = v4881;

    // 0x14006f328: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2833;

    // 0x14006f337: mov rsi, rdi
    rsi = v4881;

    // 0x14006f355: mov rdi, r8
    rdi = v4863;

    // 0x14006f358: mov r11, r8
    r11 = v4863;

    // 0x14006f35b: xor rdi, rdx
    rdi = v4944;

    // 0x14006f362: mov rax, rdi
    rax = v4957;

    // 0x14006f369: mov r8, rdi
    r8 = v4957;

    // 0x14006f380: mov r9, r8
    r9 = v4997;

    // 0x14006f39a: mov rdi, r11
    rdi = v4948;

    // 0x14006f3a4: xor rdi, rsi
    rdi = v5019;

    // 0x14006f3ab: mov rax, rdi
    rax = v5041;

    // 0x14006f3b2: mov r8, rdi
    r8 = v5041;

    // 0x14006f3ea: mov r8, r11
    r8 = v4948;

    // 0x14006f3ed: xor r8, rdi
    r8 = v5116;

    // 0x14006f3f4: mov rax, r8
    rax = v5127;

    // 0x14006f3fb: mov r11, r8
    r11 = v5127;

    // 0x14006f42c: mov rdi, r15
    rdi = v3652;

    // 0x14006f42f: mov rax, r15
    rax = v3652;

    // 0x14006f43a: mov r15, qword ptr [rbp - 0x20]
    r15 = v3639;

    // 0x14006f43e: mov rsi, r15
    rsi = v5234;

    // 0x14006f445: mov rax, r13
    rax = v3681;

    // 0x14006f453: mov rdx, r10
    rdx = v3670;

    // 0x14006f456: mov rax, r10
    rax = v3670;

    // 0x14006f464: mov rcx, rdi
    rcx = v5212;

    // 0x14006f467: mov r10, rdi
    r10 = v5212;

    // 0x14006f479: mov rdi, r15
    rdi = v5234;

    // 0x14006f480: mov rcx, r13
    rcx = v3681;

    // 0x14006f48b: mov rcx, rdx
    rcx = v5265;

    // 0x14006f48e: mov r9, rdx
    r9 = v5265;

    // 0x14006f4bb: mov rsi, r10
    rsi = v5301;

    // 0x14006f4c6: mov rsi, r15
    rsi = v5234;

    // 0x14006f4cd: mov rbx, r13
    rbx = v3681;

    // 0x14006f4d8: mov r14, r9
    r14 = v5363;

    // 0x14006f523: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3736;

    // 0x14006f52f: mov rdx, rcx
    rdx = v5650;

    // 0x14006f54a: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v3892;

    // 0x14006f56d: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3863;

    // 0x14006f577: mov rdi, r8
    rdi = v5691;

    // 0x14006f57d: mov r8, rsi
    r8 = v5737;

    // 0x14006f587: mov r10, rdi
    r10 = v5757;

    // 0x14006f5f9: mov rdi, r15
    rdi = v5234;

    // 0x14006f604: mov rsi, rcx
    rsi = v5952;

    // 0x14006f62f: mov r15, r9
    r15 = v5363;

    // 0x14006f635: mov r14, qword ptr [rbp - 0x130]
    r14 = v5212;

    // 0x14006f647: mov r9, rdi
    r9 = v5942;

    // 0x14006f6e0: mov rax, r15
    rax = v6027;

    // 0x14006f6e7: mov rsi, r9
    rsi = v6056;

    // 0x14006f707: mov rax, r13
    rax = v3681;

    // 0x14006f719: mov rcx, r14
    rcx = v6036;

    // 0x14006f72a: mov rcx, r13
    rcx = v3681;

    // 0x14006f738: mov rcx, r15
    rcx = v6027;

    // 0x14006f744: mov rdi, r14
    rdi = v6036;

    // 0x14006f747: mov r8, r14
    r8 = v6036;

    // 0x14006f755: mov r14, r9
    r14 = v6056;

    // 0x14006f79d: mov rax, r13
    rax = v3681;

    // 0x14006f7ab: mov rax, r15
    rax = v6027;

    // 0x14006f7b2: mov rdx, r8
    rdx = v6467;

    // 0x14006f7c0: mov rdx, r9
    rdx = v6056;

    // 0x14006f808: mov rsi, r9
    rsi = v6056;

    // 0x14006f810: mov r9, r15
    r9 = v6027;

    // 0x14006f820: mov rax, rcx
    rax = v6806;

    // 0x14006f823: mov r11, rcx
    r11 = v6806;

    // 0x14006f831: or r12, rax
    r12 = v6823;

    // 0x14006f839: mov rcx, rsi
    rcx = v6774;

    // 0x14006f83c: mov r15, rsi
    r15 = v6774;

    // 0x14006f849: mov rsi, r9
    rsi = v6785;

    // 0x14006f88e: or r12, rbx
    r12 = v6952;

    // 0x14006f897: mov rbx, r15
    rbx = v6854;

    // 0x14006f89e: mov r14, r9
    r14 = v6785;

    // 0x14006f8ef: or r12, rax
    r12 = v7103;

    // 0x14006f906: mov rax, rdx
    rax = v7154;

    // 0x14006f909: mov rdi, rdx
    rdi = v7154;

    // 0x14006f91d: or r12, rax
    r12 = v7160;

    // 0x14006f929: mov r14, r8
    r14 = v6467;

    // 0x14006f977: or r12, rdi
    r12 = v7303;

    // 0x14006f9cc: or r12, rax
    r12 = v7454;

    // 0x14006f9cf: mov rax, r9
    rax = v6785;

    // 0x14006f9d6: mov rdi, r15
    rdi = v6854;

    // 0x14006f9d9: mov r10, r15
    r10 = v6854;

    // 0x14006f9e6: mov rax, rcx
    rax = v7505;

    // 0x14006f9e9: mov rsi, rcx
    rsi = v7505;

    // 0x14006f9fd: or r12, rax
    r12 = v7511;

    // 0x14006fa00: mov rax, r13
    rax = v3681;

    // 0x14006fa0e: mov r15, r14
    r15 = v7200;

    // 0x14006fa11: mov rax, r14
    rax = v7200;

    // 0x14006fa26: mov r11, r13
    r11 = v3681;

    // 0x14006fa2d: mov rdx, r9
    rdx = v6785;

    // 0x14006fa30: mov rbx, r9
    rbx = v6785;

    // 0x14006fa3e: mov rax, r14
    rax = v7200;

    // 0x14006fa4c: mov rax, rdi
    rax = v7486;

    // 0x14006fa4f: mov r9, rdi
    r9 = v7486;

    // 0x14006fa94: or r12, rdi
    r12 = v7729;

    // 0x14006fa9e: mov rdi, r13
    rdi = v3681;

    // 0x14006faac: mov rdi, rbx
    rdi = v7602;

    // 0x14006fab3: mov r8, r14
    r8 = v7200;

    // 0x14006fac1: mov rbx, r9
    rbx = v7644;

    // 0x14006fb0a: or r12, rax
    r12 = v7935;

    // 0x14006fb0d: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v3357;

    // 0x14006fb16: mov r14, qword ptr [rbp - 0x88]
    r14 = v3202;

    // 0x14006fb23: mov rax, rdi
    rax = v7972;

    // 0x14006fb37: or r12, rax
    r12 = v7976;

    // 0x14006fb45: mov r8, rcx
    r8 = v7958;

    // 0x14006fb8d: or r12, rsi
    r12 = v8112;

    // 0x14006fbe6: mov rcx, r12
    rcx = v8128;

    // 0x14006fbec: or rcx, rax
    rcx = v8278;

    // 0x14006fbf9: mov rsi, rcx
    rsi = v8296;

    // 0x14006fbfc: mov rdx, rcx
    rdx = v8296;

    // 0x14006fbff: xor rsi, r8
    rsi = v8303;

    // 0x14006fc06: mov rax, rsi
    rax = v8316;

    // 0x14006fc0d: mov r10, rsi
    r10 = v8316;

    // 0x14006fc29: mov r12, rdx
    r12 = v8307;

    // 0x14006fc2c: xor r12, rdi
    r12 = v8351;

    // 0x14006fc33: mov rax, r12
    rax = v8362;

    // 0x14006fc3a: mov rbx, r12
    rbx = v8362;

    // 0x14006fc63: mov r8, rdx
    r8 = v8307;

    // 0x14006fc6d: mov rdi, rdx
    rdi = v8307;

    // 0x14006fc70: xor rdi, rsi
    rdi = v8424;

    // 0x14006fc77: mov rax, rdi
    rax = v8448;

    // 0x14006fc7e: mov rdx, rdi
    rdx = v8448;

    // 0x14006fcbe: mov rdi, r8
    rdi = v8426;

    // 0x14006fcc1: xor rdi, rsi
    rdi = v8532;

    // 0x14006fcc8: mov rax, rdi
    rax = v8543;

    // 0x14006fccf: mov r10, rdi
    r10 = v8543;

    // 0x14006fd14: mov r8, r15
    r8 = v7554;

    // 0x14006fd9a: mov rdx, qword ptr [rbp - 0x148]
    rdx = v6374;

    // 0x14006fda5: mov rcx, qword ptr [rbp - 0x150]
    rcx = v6401;

    // 0x14006fdb0: mov rsi, rcx
    rsi = v8901;

    // 0x14006fdcb: mov r9, qword ptr [rbp - 0x160]
    r9 = v6429;

    // 0x14006fdea: mov rsi, qword ptr [rbp - 0x170]
    rsi = v6469;

    // 0x14006fdf9: mov r8, rsi
    r8 = v8988;

    // 0x14006fe3f: mov rax, qword ptr [rbp - 0x198]
    rax = v6604;

    // 0x14006fe61: mov r13, qword ptr [rbp - 0x100]
    r13 = v6785;

    // 0x14006fe6e: mov r15, qword ptr [rbp - 0x20]
    r15 = v3639;

    // 0x14006ff3a: mov r8, r14
    r8 = v7962;

    // 0x14006ff43: mov r14, qword ptr [rbp - 0x1c0]
    r14 = v3357;

    // 0x14006ff6f: mov r9, r8
    r9 = v9528;

    // 0x140070007: mov rcx, qword ptr [rbp - 0x108]
    rcx = v7536;

    // 0x140070010: mov rsi, qword ptr [rbp - 0x110]
    rsi = v7558;

    // 0x14007001d: mov rcx, rdx
    rcx = v9889;

    // 0x140070024: or r10, rcx
    r10 = v9893;

    // 0x140070055: mov rdi, qword ptr [rbp - 0x158]
    rdi = v7624;

    // 0x140070076: or r10, rsi
    r10 = v10018;

    // 0x1400700b6: mov rax, qword ptr [rbp - 0x180]
    rax = v7776;

    // 0x1400700d0: or r10, rax
    r10 = v10153;

    // 0x1400700d3: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5216;

    // 0x1400700d7: mov rax, qword ptr [rbp - 0x188]
    rax = v5247;

    // 0x1400700e3: mov rax, rcx
    rax = v10179;

    // 0x1400700f7: or r10, rax
    r10 = v10183;

    // 0x1400700fa: mov rax, rdx
    rax = v10167;

    // 0x140070122: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5314;

    // 0x140070129: mov r8, qword ptr [rbp - 0x68]
    r8 = v5343;

    // 0x140070143: or r10, rsi
    r10 = v10312;

    // 0x140070156: mov rsi, r8
    rsi = v10279;

    // 0x140070197: or r10, rax
    r10 = v10462;

    // 0x1400701ab: mov rax, rsi
    rax = v10502;

    // 0x1400701bf: or r10, rax
    r10 = v10506;

    // 0x14007020e: or r10, rsi
    r10 = v10647;

    // 0x140070261: or r10, rax
    r10 = v10809;

    // 0x140070276: mov rax, rcx
    rax = v10849;

    // 0x140070279: mov rdi, rcx
    rdi = v10849;

    // 0x140070294: or r10, rax
    r10 = v10866;

    // 0x1400702e0: or r10, rdi
    r10 = v11002;

    // 0x140070335: or r10, rax
    r10 = v11168;

    // 0x140070342: mov rdi, r10
    rdi = v11175;

    // 0x140070345: xor rdi, rsi
    rdi = v11182;

    // 0x14007034c: mov rax, rdi
    rax = v11193;

    // 0x140070353: mov rdx, rdi
    rdx = v11193;

    // 0x140070372: mov rdi, r10
    rdi = v11175;

    // 0x140070375: xor rdi, rsi
    rdi = v11237;

    // 0x14007037c: mov rax, rdi
    rax = v11248;

    // 0x140070383: mov r8, rdi
    r8 = v11248;

    // 0x1400703b2: mov r9, r10
    r9 = v11175;

    // 0x1400703b5: xor r9, r8
    r9 = v11308;

    // 0x1400703bc: mov rax, r9
    rax = v11319;

    // 0x1400703c3: mov rdi, r9
    rdi = v11319;

    // 0x1400703f0: mov r9, r10
    r9 = v11175;

    // 0x1400703f3: xor r9, r8
    r9 = v11388;

    // 0x1400703fa: mov rax, r9
    rax = v11399;

    // 0x140070401: mov r11, r9
    r11 = v11399;

    // 0x140070456: mov r15, qword ptr [rbp - 0x28]
    r15 = v3297;

    // 0x14007045a: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3318;

    // 0x140070465: imul rax, rcx
    rax = v11511;

    // 0x140070469: mov r8, rcx
    r8 = v11505;

    // 0x14007046c: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2889;

    // 0x140070476: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2831;

    // 0x14007047d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3277;

    // 0x140070487: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2875;

    // 0x14007048e: imul rsi, rdx
    rsi = v11529;

    // 0x1400704aa: mov rax, rsi
    rax = v11573;

    // 0x1400704cf: or rsi, rcx
    rsi = v11599;

    // 0x1400704dc: imul rax, r8
    rax = v11645;

    // 0x1400704e7: mov rcx, r9
    rcx = v11657;

    // 0x1400704f3: imul rcx, rdx
    rcx = v11677;

    // 0x14007050c: mov r13, qword ptr [rbp - 0x98]
    r13 = v2833;

    // 0x140070529: imul r15, r8
    r15 = v11723;

    // 0x140070534: mov rsi, r11
    rsi = v11537;

    // 0x14007053d: imul rcx, rdx
    rcx = v11754;

    // 0x140070552: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3005;

    // 0x140070556: mov rax, rdi
    rax = v11796;

    // 0x140070559: and rax, r14
    rax = t1;

    // 0x14007055c: lea rcx, [r11 + rdi]
    rcx = v11796;

    // 0x140070560: and rcx, r14
    rcx = t2;

    // 0x140070563: shr rdi, 0x28
    rdi = t3;

    // 0x14007056e: adc r11d, edi
    r11 = t4;

    // 0x140070571: shl r11, 0x28
    r11 = t5;

    // 0x140070575: or r11, rcx
    r11 = t6;

    // 0x140070586: sub rax, r11
    rax = t7;

    // 0x140070589: imul rax, r8
    rax = v11874;

    // 0x140070594: mov rdi, r9
    rdi = v11657;

    // 0x140070597: sub rdi, r11
    rdi = t8;

    // 0x14007059a: sub rdi, rax
    rdi = t9;

    // 0x14007059d: imul rdi, rdx
    rdi = v11907;

    // 0x1400705cb: mov rdi, rsi
    rdi = v11762;

    // 0x14007063a: xor r10, r9
    r10 = v12074;

    // 0x140070641: mov rax, r10
    rax = v12083;

    // 0x140070648: mov rsi, r10
    rsi = v12083;

    // 0x140070663: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4948;

    // 0x14007066a: xor rcx, r11
    rcx = v12124;

    // 0x140070671: mov rax, rcx
    rax = v12135;

    // 0x140070678: mov rdi, rcx
    rdi = v12135;

    // 0x14007067b: mov r15, rcx
    r15 = v12135;

    // 0x140070696: mov r14, rax
    r14 = v12172;

    // 0x1400706cc: mov rcx, qword ptr [rbp - 0x168]
    rcx = v8307;

    // 0x1400706d3: xor rcx, r8
    rcx = v12241;

    // 0x1400706da: mov rdx, rcx
    rdx = v12252;

    // 0x1400706e1: mov r15, rcx
    r15 = v12252;

    // 0x1400706e4: mov r9, rcx
    r9 = v12252;

    // 0x140070715: mov r10, qword ptr [rbp - 0x88]
    r10 = v3202;

    // 0x14007071c: mov rdx, r10
    rdx = v12329;

    // 0x14007071f: xor rdx, rdi
    rdx = v12327;

    // 0x140070726: mov rax, rdx
    rax = v12340;

    // 0x14007072d: mov rsi, rdx
    rsi = v12340;

    // 0x140070738: shr rsi, cl
    rsi = v12357;

    // 0x140070748: mov r9, r10
    r9 = v12329;

    // 0x14007074b: xor r9, r8
    r9 = v12380;

    // 0x140070752: mov rax, r9
    rax = v12391;

    // 0x140070759: mov rdx, r9
    rdx = v12391;

    // 0x140070775: mov rdi, qword ptr [rbp - 0x30]
    rdi = v11947;

    // 0x140070779: imul rbx, rdi
    rbx = v11989;

    // 0x140070784: mov rax, qword ptr [rbp - 0x38]
    rax = v12046;

    // 0x140070788: imul rax, rdi
    rax = v12458;

    // 0x140070790: mov rax, r13
    rax = v11704;

    // 0x1400707a7: imul r14, rdi
    r14 = v12180;

    // 0x1400707b4: mov r12, r13
    r12 = v11704;

    // 0x1400707d6: imul rcx, qword ptr [rbp - 0x80]
    rcx = v12544;

    // 0x1400707db: mov rax, qword ptr [rbp - 0x218]
    rax = v2805;

    // 0x1400707e8: mov r14, rcx
    r14 = v12552;

    // 0x140070812: mov rdi, r10
    rdi = v12329;

    // 0x140070815: xor rdi, rsi
    rdi = v12610;

    // 0x14007081c: mov rax, rdi
    rax = v12621;

    // 0x140070823: mov r9, rdi
    r9 = v12621;

    // 0x140070860: mov rdi, r10
    rdi = v12329;

    // 0x140070863: xor rdi, rsi
    rdi = v12700;

    // 0x14007086a: mov rax, rdi
    rax = v12711;

    // 0x140070871: mov r9, rdi
    r9 = v12711;

    // 0x1400708b3: mov rcx, r10
    rcx = v12329;

    // 0x1400708b6: xor rcx, rdi
    rcx = v12799;

    // 0x1400708bd: mov rax, rcx
    rax = v12810;

    // 0x1400708c4: mov r10, rcx
    r10 = v12810;

    // 0x1400708c7: mov r8, rcx
    r8 = v12810;

    // 0x140070900: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2992;

    // 0x140070907: mov rdi, r8
    rdi = v12902;

    // 0x14007090a: xor rdi, rdx
    rdi = t10;

    // 0x14007090d: imul rdi, rdx
    rdi = t11;

    // 0x140070911: mov rax, rdi
    rax = v12913;

    // 0x140070914: shr rax, 0x3c
    rax = t12;

    // 0x140070920: mov r10, rdi
    r10 = v12913;

    // 0x140070926: shr r10, cl
    r10 = t13;

    // 0x140070929: mov ecx, eax
    rcx = t14;

    // 0x14007092b: shr r10, cl
    r10 = t15;

    // 0x14007092e: xor r10, rdi
    r10 = t16;

    // 0x140070931: imul r10, rdx
    r10 = t17;

    // 0x14007093f: mov r11, r8
    r11 = v12902;

    // 0x140070942: xor r11, rdx
    r11 = t18;

    // 0x140070945: imul r11, rdx
    r11 = t19;

    // 0x140070949: mov rax, r11
    rax = v12984;

    // 0x14007094c: shr rax, 0x3c
    rax = t20;

    // 0x140070950: mov rdi, r11
    rdi = v12984;

    // 0x140070956: shr rdi, cl
    rdi = t21;

    // 0x140070959: mov ecx, eax
    rcx = t22;

    // 0x14007095b: shr rdi, cl
    rdi = t23;

    // 0x14007095e: xor rdi, r11
    rdi = t24;

    // 0x140070961: imul rdi, rdx
    rdi = t25;

    // 0x140070979: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2875;

    // 0x14007098d: add rdx, r9
    rdx = v13075;

    // 0x1400709a1: imul rcx, rax
    rcx = v13098;

    // 0x1400709a9: xor r10, rdi
    r10 = t26;

    // 0x1400709bb: sete cl
    rcx = t27;

    // 0x1400709be: mov r14d, ecx
    r14 = t28;

    // 0x1400709d1: mov r11, r8
    r11 = v12902;

    // 0x1400709d4: xor r11, r10
    r11 = t29;

    // 0x1400709d7: imul r11, r10
    r11 = t30;

    // 0x1400709db: mov rax, r11
    rax = v13168;

    // 0x1400709de: shr rax, 0x3c
    rax = t31;

    // 0x1400709e2: mov rbx, r11
    rbx = v13168;

    // 0x1400709e8: shr rbx, cl
    rbx = t32;

    // 0x1400709eb: mov ecx, eax
    rcx = t33;

    // 0x1400709ed: shr rbx, cl
    rbx = t34;

    // 0x1400709f0: xor rbx, r11
    rbx = t35;

    // 0x1400709f3: imul rbx, r10
    rbx = t36;

    // 0x1400709f7: xor rbx, rdi
    rbx = t37;

    // 0x140070a09: sete cl
    rcx = t38;

    // 0x140070a0c: mov r12d, ecx
    r12 = t39;

    // 0x140070a1f: mov r11, r8
    r11 = v12902;

    // 0x140070a22: xor r11, r10
    r11 = t40;

    // 0x140070a25: imul r11, r10
    r11 = t41;

    // 0x140070a29: mov rax, r11
    rax = v13260;

    // 0x140070a2c: shr rax, 0x3c
    rax = t42;

    // 0x140070a30: mov rbx, r11
    rbx = v13260;

    // 0x140070a36: shr rbx, cl
    rbx = t43;

    // 0x140070a39: mov ecx, eax
    rcx = t44;

    // 0x140070a3b: shr rbx, cl
    rbx = t45;

    // 0x140070a3e: xor rbx, r11
    rbx = t46;

    // 0x140070a41: imul rbx, r10
    rbx = t47;

    // 0x140070a45: mov r10d, r14d
    r10 = t28;

    // 0x140070a48: and r10b, r12b
    r10 = t48;

    // 0x140070a4b: and r10b, sil
    r10 = t49;

    // 0x140070a4e: xor rbx, rdi
    rbx = t50;

    // 0x140070a60: sete cl
    rcx = t51;

    // 0x140070a70: mov rcx, r8
    rcx = v12902;

    // 0x140070a73: xor rcx, r11
    rcx = t52;

    // 0x140070a76: imul rcx, r11
    rcx = t53;

    // 0x140070a7a: mov rax, rcx
    rax = v13365;

    // 0x140070a7d: shr rax, 0x3c
    rax = t54;

    // 0x140070a81: mov r12, rcx
    r12 = v13365;

    // 0x140070a84: mov rsi, rcx
    rsi = v13365;

    // 0x140070a8a: shr r12, cl
    r12 = t55;

    // 0x140070a8d: mov ecx, eax
    rcx = t56;

    // 0x140070a8f: shr r12, cl
    r12 = t57;

    // 0x140070a92: xor r12, rsi
    r12 = t58;

    // 0x140070a95: imul r12, r11
    r12 = t59;

    // 0x140070a99: xor r12, rdi
    r12 = t60;

    // 0x140070aa3: sub r12, r15
    r12 = t61;

    // 0x140070aa6: sub r12, qword ptr [rbp - 0x18]
    r12 = t62;

    // 0x140070aaa: sub r12, r9
    r12 = v13438;

    // 0x140070aad: sub r12, qword ptr [rbp - 0x28]
    r12 = t63;

    // 0x140070ab1: movzx eax, byte ptr [rbp - 0xd0]
    rax = t64;

    // 0x140070ac2: mov r14, rax
    r14 = v13463;

    // 0x140070ac5: mov rsi, rax
    rsi = v13463;

    // 0x140070ac8: xor r14, r11
    r14 = t65;

    // 0x140070acb: imul r14, r11
    r14 = t66;

    // 0x140070acf: mov rax, r14
    rax = v13478;

    // 0x140070ad2: shr rax, 0x3c
    rax = t67;

    // 0x140070ad6: mov rdi, r14
    rdi = v13478;

    // 0x140070adc: shr rdi, cl
    rdi = t68;

    // 0x140070adf: mov ecx, eax
    rcx = t69;

    // 0x140070ae1: shr rdi, cl
    rdi = t70;

    // 0x140070aee: add r9, r12
    r9 = t71;

    // 0x140070afb: mov rax, rsi
    rax = v13469;

    // 0x140070afe: xor rax, rbx
    rax = t72;

    // 0x140070b01: imul rax, rbx
    rax = t73;

    // 0x140070b05: mov r8, rax
    r8 = v13533;

    // 0x140070b08: shr r8, 0x3c
    r8 = t74;

    // 0x140070b0c: mov r12, rax
    r12 = v13533;

    // 0x140070b12: shr r12, cl
    r12 = t75;

    // 0x140070b15: mov ecx, r8d
    rcx = t76;

    // 0x140070b18: shr r12, cl
    r12 = t77;

    // 0x140070b1b: xor rdi, r14
    rdi = t78;

    // 0x140070b1e: imul rdi, r11
    rdi = t79;

    // 0x140070b22: xor r12, rax
    r12 = t80;

    // 0x140070b25: imul r12, rbx
    r12 = t81;

    // 0x140070b29: movzx eax, r10b
    rax = t82;

    // 0x140070b2d: and eax, dword ptr [rbp - 0x68]
    rax = t83;

    // 0x140070b37: imul r9, rax
    r9 = t84;

    // 0x140070b3b: xor r12, rdi
    r12 = t85;

    // 0x140070b4d: sete cl
    rcx = t86;

    // 0x140070b50: mov r12d, ecx
    r12 = t87;

    // 0x140070b67: mov r10, rsi
    r10 = v13469;

    // 0x140070b6a: xor r10, r8
    r10 = t88;

    // 0x140070b6d: imul r10, r8
    r10 = t89;

    // 0x140070b71: mov rax, r10
    rax = v13667;

    // 0x140070b74: shr rax, 0x3c
    rax = t90;

    // 0x140070b78: mov r11, r10
    r11 = v13667;

    // 0x140070b81: shr r11, cl
    r11 = t91;

    // 0x140070b84: mov ecx, eax
    rcx = t92;

    // 0x140070b86: shr r11, cl
    r11 = t93;

    // 0x140070b89: xor r11, r10
    r11 = t94;

    // 0x140070b8c: imul r11, r8
    r11 = t95;

    // 0x140070b90: xor r11, rdi
    r11 = t96;

    // 0x140070ba2: sete cl
    rcx = t97;

    // 0x140070ba5: mov r13, rcx
    r13 = v13738;

    // 0x140070bba: mov r10, rsi
    r10 = v13469;

    // 0x140070bc4: xor r10, r8
    r10 = t98;

    // 0x140070bc7: imul r10, r8
    r10 = t99;

    // 0x140070bcb: mov rax, r10
    rax = v13779;

    // 0x140070bce: shr rax, 0x3c
    rax = t100;

    // 0x140070bd2: mov r11, r10
    r11 = v13779;

    // 0x140070bdc: shr r11, cl
    r11 = t101;

    // 0x140070bdf: mov ecx, eax
    rcx = t102;

    // 0x140070be1: shr r11, cl
    r11 = t103;

    // 0x140070be4: xor r11, r10
    r11 = t104;

    // 0x140070be7: imul r11, r8
    r11 = t105;

    // 0x140070beb: mov r10d, r12d
    r10 = t87;

    // 0x140070bee: and r10b, r13b
    r10 = t106;

    // 0x140070bf1: and r10b, byte ptr [rbp - 0x90]
    r10 = t107;

    // 0x140070bf8: xor r11, rdi
    r11 = t108;

    // 0x140070c0a: sete cl
    rcx = t109;

    // 0x140070c0d: mov r12d, ecx
    r12 = t110;

    // 0x140070c24: mov r11, rsi
    r11 = v13469;

    // 0x140070c27: xor r11, r8
    r11 = t111;

    // 0x140070c2a: imul r11, r8
    r11 = t112;

    // 0x140070c2e: mov rax, r11
    rax = v13895;

    // 0x140070c31: shr rax, 0x3c
    rax = t113;

    // 0x140070c35: mov rbx, r11
    rbx = v13895;

    // 0x140070c3b: shr rbx, cl
    rbx = t114;

    // 0x140070c3e: mov ecx, eax
    rcx = t115;

    // 0x140070c40: shr rbx, cl
    rbx = t116;

    // 0x140070c43: xor rbx, r11
    rbx = t117;

    // 0x140070c46: imul rbx, r8
    rbx = t118;

    // 0x140070c4a: xor rbx, rdi
    rbx = t119;

    // 0x140070c54: mov rax, rbx
    rax = v13940;

    // 0x140070c57: sub rax, r15
    rax = t120;

    // 0x140070c5a: sub rax, qword ptr [rbp - 0x18]
    rax = t121;

    // 0x140070c5e: sub rax, qword ptr [rbp - 0x60]
    rax = v13968;

    // 0x140070c62: mov rcx, qword ptr [rbp - 0x28]
    rcx = v13106;

    // 0x140070c66: sub rax, rcx
    rax = t122;

    // 0x140070c69: mov rsi, r9
    rsi = v13612;

    // 0x140070c73: sub rax, r9
    rax = t123;

    // 0x140070c80: add r9, rax
    r9 = t124;

    // 0x140070c83: movzx eax, r10b
    rax = t125;

    // 0x140070c87: and eax, r12d
    rax = t126;

    // 0x140070c91: imul r9, rax
    r9 = t127;

    // 0x140070c95: lea rax, [rcx + rsi]
    rax = t128;

    // 0x140070ca0: add rdx, rax
    rdx = t129;

    // 0x140070ca3: add rdx, r9
    rdx = t130;

    // 0x140070cb0: sub r10, rdx
    r10 = t131;

    // 0x140070cbd: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2909;

    // 0x140070cc4: mov r8, rsi
    r8 = v14093;

    // 0x140070cce: mov rdx, r8
    rdx = v14104;

    // 0x140070cd5: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2833;

    // 0x140070ce2: mov r14, r8
    r14 = v14104;

    // 0x140070cfc: mov rbx, rsi
    rbx = v14093;

    // 0x140070d06: mov rdx, rbx
    rdx = v14174;

    // 0x140070d0d: mov r11, rbx
    r11 = v14174;

    // 0x140070d27: mov r13, qword ptr [rbp - 0x30]
    r13 = v11947;

    // 0x140070d38: imul r10, rcx
    r10 = v14083;

    // 0x140070d62: mov rbx, rsi
    rbx = v14093;

    // 0x140070d65: mov r12, rsi
    r12 = v14093;

    // 0x140070d6f: mov rdx, rbx
    rdx = v14296;

    // 0x140070d76: mov r14, rbx
    r14 = v14296;

    // 0x140070dac: mov rbx, r12
    rbx = v14287;

    // 0x140070db6: mov rdx, rbx
    rdx = v14374;

    // 0x140070dbd: mov r12, rbx
    r12 = v14374;

    // 0x140070e01: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2909;

    // 0x140070e0f: mov rdx, rcx
    rdx = v14480;

    // 0x140070e16: mov rbx, rcx
    rbx = v14480;

    // 0x140070e19: mov r12, rcx
    r12 = v14480;

    // 0x140070e37: mov rax, rbx
    rax = v14526;

    // 0x140070e41: mov rdx, qword ptr [rbp - 0x60]
    rdx = v13049;

    // 0x140070e45: sub rax, rdx
    rax = v14554;

    // 0x140070e4c: sub rax, qword ptr [rbp - 0x228]
    rax = t132;

    // 0x140070e53: sub rax, r9
    rax = t133;

    // 0x140070e56: sub rax, r10
    rax = t134;

    // 0x140070e63: add rcx, rax
    rcx = t135;

    // 0x140070e66: mov rax, rdx
    rax = v14562;

    // 0x140070e69: add rax, qword ptr [rbp - 0xd8]
    rax = v12566;

    // 0x140070e70: add rax, qword ptr [rbp - 0x230]
    rax = t136;

    // 0x140070e77: add rax, r9
    rax = t137;

    // 0x140070e7a: add rax, r10
    rax = t138;

    // 0x140070e7d: mov rdx, rax
    rdx = v14640;

    // 0x140070e8a: add rax, rdx
    rax = t139;

    // 0x140070e97: mov r14, rdx
    r14 = v14662;

    // 0x140070e9e: add rax, rcx
    rax = v14652;

    // 0x140070ea5: mov rax, qword ptr [rbp - 0x268]
    rax = v8099;

    // 0x140070eb5: mov rcx, qword ptr [rbp - 0x250]
    rcx = v8265;

    // 0x140070ed1: mov rdx, r15
    rdx = v14745;

    // 0x140070ed4: xor rdx, rdi
    rdx = v14747;

    // 0x140070edb: mov rax, rdx
    rax = v14758;

    // 0x140070ee2: mov rsi, rdx
    rsi = v14758;

    // 0x140070f01: mov r9, r15
    r9 = v14745;

    // 0x140070f04: xor r9, r8
    r9 = v14800;

    // 0x140070f0b: mov rax, r9
    rax = v14811;

    // 0x140070f12: mov rdx, r9
    rdx = v14811;

    // 0x140070f38: mov r10, r15
    r10 = v14745;

    // 0x140070f3b: xor r10, r9
    r10 = v14866;

    // 0x140070f42: mov rax, r10
    rax = v14877;

    // 0x140070f49: mov rdi, r10
    rdi = v14877;

    // 0x140070f78: mov r9, r15
    r9 = v14745;

    // 0x140070f7b: xor r9, rsi
    r9 = v14937;

    // 0x140070f82: mov rax, r9
    rax = v14948;

    // 0x140070f89: mov r10, r9
    r10 = v14948;

    // 0x140070fc4: mov rax, qword ptr [rbp - 0x78]
    rax = v10989;

    // 0x140070fd2: mov rcx, qword ptr [rbp - 0x70]
    rcx = v11155;

    // 0x140070fea: mov r9, rsi
    r9 = v15068;

    // 0x140070fed: xor r9, r8
    r9 = v15070;

    // 0x140070ff4: mov rax, r9
    rax = v15081;

    // 0x140070ffb: mov rdi, r9
    rdi = v15081;

    // 0x14007101a: mov r9, rsi
    r9 = v15068;

    // 0x14007101d: xor r9, r8
    r9 = v15125;

    // 0x140071024: mov rax, r9
    rax = v15136;

    // 0x14007102b: mov r10, r9
    r10 = v15136;

    // 0x14007105a: mov r10, rsi
    r10 = v15068;

    // 0x14007105d: xor r10, r8
    r10 = v15196;

    // 0x140071064: mov rax, r10
    rax = v15207;

    // 0x14007106b: mov r11, r10
    r11 = v15207;

    // 0x14007109d: xor rsi, r9
    rsi = v15274;

    // 0x1400710a4: mov rax, rsi
    rax = v15283;

    // 0x1400710ab: mov r10, rsi
    r10 = v15283;

    // 0x1400710ee: mov r10, qword ptr [rbp - 0x2a0]
    r10 = v3841;

    // 0x1400710f5: mov rdi, r10
    rdi = v15386;

    // 0x1400710f8: xor rdi, rsi
    rdi = v15384;

    // 0x1400710ff: mov rax, rdi
    rax = v15397;

    // 0x140071106: mov rdx, rdi
    rdx = v15397;

    // 0x140071125: mov rdi, r10
    rdi = v15386;

    // 0x140071128: xor rdi, rsi
    rdi = v15441;

    // 0x14007112f: mov rax, rdi
    rax = v15452;

    // 0x140071136: mov r8, rdi
    r8 = v15452;

    // 0x140071165: mov r8, r10
    r8 = v15386;

    // 0x140071168: xor r8, rsi
    r8 = v15512;

    // 0x14007116f: mov rax, r8
    rax = v15523;

    // 0x140071176: mov r9, r8
    r9 = v15523;

    // 0x1400711a8: mov rcx, r10
    rcx = v15386;

    // 0x1400711ab: xor rcx, rdi
    rcx = v15590;

    // 0x1400711b2: mov rax, rcx
    rax = v15601;

    // 0x1400711b9: mov r8, rcx
    r8 = v15601;

    // 0x1400711bc: mov r9, rcx
    r9 = v15601;

    // 0x140071221: mov rdx, r13
    rdx = v15743;

    // 0x140071224: xor rdx, rdi
    rdx = v15745;

    // 0x14007122b: mov rax, rdx
    rax = v15756;

    // 0x140071232: mov rsi, rdx
    rsi = v15756;

    // 0x14007124d: mov r9, r13
    r9 = v15743;

    // 0x140071250: xor r9, r8
    r9 = v15796;

    // 0x140071257: mov rax, r9
    rax = v15807;

    // 0x14007125e: mov rdx, r9
    rdx = v15807;

    // 0x140071284: mov r10, r13
    r10 = v15743;

    // 0x140071287: xor r10, r9
    r10 = v15862;

    // 0x14007128e: mov rax, r10
    rax = v15873;

    // 0x140071295: mov rdi, r10
    rdi = v15873;

    // 0x1400712c4: mov r9, r13
    r9 = v15743;

    // 0x1400712c7: xor r9, rsi
    r9 = v15933;

    // 0x1400712ce: mov rax, r9
    rax = v15944;

    // 0x1400712d5: mov r10, r9
    r10 = v15944;

    // 0x14007132e: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2833;

    // 0x140071354: or r9, r11
    r9 = v16114;

    // 0x140071361: mov rax, r9
    rax = v16121;

    // 0x140071367: mov rcx, rax
    rcx = v16132;

    // 0x140071382: mov rax, qword ptr [rbp - 0x90]
    rax = v2875;

    // 0x140071389: mov r10d, dword ptr [rbp - 0x1d4]
    r10 = t140;

    // 0x140071390: and r10d, eax
    r10 = t141;

    // 0x140071393: mov r11d, dword ptr [rbp - 0x1cc]
    r11 = t142;

    // 0x14007139a: and r11d, eax
    r11 = t143;

    // 0x14007139d: mov r8, qword ptr [rbp - 0x30]
    r8 = v11947;

    // 0x1400713d6: mov edx, dword ptr [rbp - 0x1d8]
    rdx = t144;

    // 0x1400713dc: and edx, dword ptr [rbp - 0x68]
    rdx = t145;

    // 0x1400713df: and edx, r10d
    rdx = t146;

    // 0x1400713e2: or edx, eax
    rdx = t147;

    // 0x1400713e4: or edx, r8d
    rdx = t147;

    // 0x1400713e7: mov rax, qword ptr [rbp - 0x20]
    rax = v13738;

    // 0x1400713eb: and eax, dword ptr [rbp - 0x1d0]
    rax = t148;

    // 0x1400713f1: and eax, r11d
    rax = t149;

    // 0x1400713f4: or eax, edx
    rax = t150;

    // 0x1400713f6: or eax, ebx
    rax = t150;

    // 0x1400713f8: mov r10, rax
    r10 = v16314;

    // 0x140071417: mov rax, r9
    rax = v16121;

    // 0x140071423: add rax, qword ptr [rbp - 0x2b8]
    rax = v16337;

    // 0x14007142a: adc rsi, qword ptr [rbp - 0x2c0]
    rsi = v16350;

    // 0x140071435: imul rsi, r10
    rsi = t151;

    // 0x140071439: mul r10
    rax = t152;
    rdx = t153;

    // 0x14007143c: add rdx, rsi
    rdx = t154;

    // 0x14007143f: add rax, rcx
    rax = t155;

    // 0x140071449: adc rdx, rdi
    rdx = t156;

    // 0x14007145d: mov rdi, qword ptr [rbp - 0x238]
    rdi = v13469;

    // 0x140071464: mov rsi, rdi
    rsi = v16442;

    // 0x140071467: xor rsi, rax
    rsi = t157;

    // 0x14007146a: imul rsi, rax
    rsi = t158;

    // 0x14007146e: mov r9, rsi
    r9 = v16453;

    // 0x140071471: shr r9, 0x3c
    r9 = t159;

    // 0x140071475: mov rdx, rsi
    rdx = v16453;

    // 0x14007147d: shr rdx, cl
    rdx = t160;

    // 0x140071480: mov ecx, r9d
    rcx = t161;

    // 0x140071483: shr rdx, cl
    rdx = t162;

    // 0x140071486: xor rdx, rsi
    rdx = t163;

    // 0x140071493: mov rcx, rdi
    rcx = v16442;

    // 0x140071496: xor rcx, rsi
    rcx = t164;

    // 0x140071499: imul rcx, rsi
    rcx = t165;

    // 0x14007149d: mov r9, rcx
    r9 = v16507;

    // 0x1400714a0: shr r9, 0x3c
    r9 = t166;

    // 0x1400714a4: mov rdi, rcx
    rdi = v16507;

    // 0x1400714a7: mov r8, rcx
    r8 = v16507;

    // 0x1400714ac: shr rdi, cl
    rdi = t167;

    // 0x1400714af: mov ecx, r9d
    rcx = t168;

    // 0x1400714b2: shr rdi, cl
    rdi = t169;

    // 0x1400714b5: imul rdx, rax
    rdx = t170;

    // 0x1400714b9: xor rdi, r8
    rdi = t171;

    // 0x1400714bc: imul rdi, rsi
    rdi = t172;

    // 0x1400714c0: xor rdi, rdx
    rdi = t173;

    // 0x1400714cd: xor rax, rdi
    rax = t174;

    // 0x1400714d0: add rax, qword ptr [rbp - 0xa0]
    rax = t175;

    // 0x1400714e1: add rcx, qword ptr [rbp - 0xd0]
    rcx = t176;

    // 0x1400714f2: imul rdx, rax
    rdx = t177;

    // 0x1400714f6: add rcx, rdx
    rcx = t178;

    // 0x1400714f9: mov rdx, qword ptr [rbp - 0x88]
    rdx = v14233;

    // 0x140071506: or dl, byte ptr [rbp - 5]
    rdx = t179;

    // 0x140071509: mov bl, byte ptr [rbp - 4]
    rbx = t180;

    // 0x14007150c: or bl, byte ptr [rbp - 6]
    rbx = t181;

    // 0x14007150f: or bl, dl
    rbx = t182;

    // 0x140071511: movzx edx, bl
    rdx = t183;

    // 0x140071514: or rdx, r14
    rdx = v16640;

    // 0x140071517: imul rdx, rcx
    rdx = t184;

    // 0x140071525: imul rcx, rax
    rcx = t185;

    // 0x140071533: add rax, rcx
    rax = t186;

    // 0x140071536: add rax, rdx
    rax = t187;

    // 0x14007153d: mov r14, qword ptr [rbp - 0x288]
    r14 = v5952;

    // 0x140071587: mov rsi, r14
    rsi = v16756;

    // 0x14007158a: xor rsi, rdx
    rsi = v16763;

    // 0x140071591: mov r8, rsi
    r8 = v16774;

    // 0x140071598: mov rax, rsi
    rax = v16774;

    // 0x1400715b8: mov rsi, r14
    rsi = v16756;

    // 0x1400715bb: xor rsi, rdx
    rsi = v16818;

    // 0x1400715c2: mov r8, rsi
    r8 = v16829;

    // 0x1400715c9: mov rdi, rsi
    rdi = v16829;

    // 0x1400715f9: mov rdi, r14
    rdi = v16756;

    // 0x1400715fc: xor rdi, rdx
    rdi = v16889;

    // 0x140071603: mov r8, rdi
    r8 = v16900;

    // 0x14007160a: mov r9, rdi
    r9 = v16900;

    // 0x14007163d: xor r14, rsi
    r14 = v16967;

    // 0x140071644: mov r8, r14
    r8 = v16976;

    // 0x14007164b: mov rdi, r14
    rdi = v16976;

    // 0x140071671: mov rdi, qword ptr [rbp - 0x248]
    rdi = v11573;

    // 0x14007167f: mov rsi, qword ptr [rbp - 0x240]
    rsi = v11689;

    // 0x140071686: or rdi, rsi
    rdi = v17045;

    // 0x14007169e: mov rcx, rdi
    rcx = v17047;

    // 0x1400716d5: mov r14, qword ptr [rbp - 0x278]
    r14 = v10849;

    // 0x1400716ed: mov rax, qword ptr [rbp - 0x78]
    rax = v10989;

    // 0x140071700: mov rax, qword ptr [rbp - 0x70]
    rax = v11155;

    // 0x14007171a: mov r9, r14
    r9 = v17216;

    // 0x14007171d: xor r9, rdi
    r9 = v17223;

    // 0x140071724: mov r8, r9
    r8 = v17234;

    // 0x14007172b: mov rax, r9
    rax = v17234;

    // 0x14007174b: mov r9, r14
    r9 = v17216;

    // 0x14007174e: xor r9, rdi
    r9 = v17278;

    // 0x140071755: mov r8, r9
    r8 = v17289;

    // 0x14007175c: mov r10, r9
    r10 = v17289;

    // 0x14007178c: mov r10, r14
    r10 = v17216;

    // 0x14007178f: xor r10, rdi
    r10 = v17349;

    // 0x140071796: mov r8, r10
    r8 = v17360;

    // 0x14007179d: mov r11, r10
    r11 = v17360;

    // 0x1400717d0: xor r14, r9
    r14 = v17427;

    // 0x1400717d7: mov r8, r14
    r8 = v17436;

    // 0x1400717de: mov r10, r14
    r10 = v17436;

    // 0x14007180a: mov rcx, qword ptr [rbp - 0x108]
    rcx = v10634;

    // 0x14007181a: mov rdi, qword ptr [rbp - 0x100]
    rdi = v10796;

    // 0x14007182b: mov r8, rcx
    r8 = v17538;

    // 0x140071873: mov r11, rdi
    r11 = v17624;

    // 0x140071876: xor r11, r10
    r11 = v17631;

    // 0x14007187d: mov r8, r11
    r8 = v17642;

    // 0x140071884: mov r9, r11
    r9 = v17642;

    // 0x1400718a4: mov r11, rdi
    r11 = v17624;

    // 0x1400718a7: xor r11, r10
    r11 = v17686;

    // 0x1400718ae: mov r8, r11
    r8 = v17697;

    // 0x1400718b5: mov rbx, r11
    rbx = v17697;

    // 0x1400718e5: mov rbx, rdi
    rbx = v17624;

    // 0x1400718e8: xor rbx, r10
    rbx = v17757;

    // 0x1400718ef: mov r8, rbx
    r8 = v17768;

    // 0x1400718f6: mov r14, rbx
    r14 = v17768;

    // 0x140071929: xor rdi, r11
    rdi = v17835;

    // 0x140071930: mov r8, rdi
    r8 = v17844;

    // 0x140071937: mov rbx, rdi
    rbx = v17844;

    // 0x140071964: mov rcx, qword ptr [rbp - 0x260]
    rcx = v11854;

    // 0x14007196b: mov rdx, qword ptr [rbp - 0x258]
    rdx = v11882;

    // 0x140071972: lea r9, [rdx + rcx]
    r9 = t188;

    // 0x140071976: sete dl
    rdx = t189;

    // 0x140071979: mov rdi, qword ptr [rbp - 0x2b0]
    rdi = v6806;

    // 0x140071989: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6939;

    // 0x14007199c: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v7090;

    // 0x1400719b9: mov r11, rdi
    r11 = v18000;

    // 0x1400719bc: mov r15, rdi
    r15 = v18000;

    // 0x1400719bf: xor r11, r10
    r11 = v18007;

    // 0x1400719c6: mov r8, r11
    r8 = v18020;

    // 0x1400719cd: mov rdi, r11
    rdi = v18020;

    // 0x1400719d9: shr rdi, cl
    rdi = v18037;

    // 0x1400719dc: mov rcx, qword ptr [rbp - 0x280]
    rcx = v11915;

    // 0x1400719f1: mov rbx, r15
    rbx = v18011;

    // 0x1400719f4: xor rbx, r9
    rbx = v18059;

    // 0x1400719fb: mov r8, rbx
    r8 = v18070;

    // 0x140071a02: mov r14, rbx
    r14 = v18070;

    // 0x140071a2c: mov rbx, r15
    rbx = v18011;

    // 0x140071a2f: xor rbx, r11
    rbx = v18132;

    // 0x140071a36: mov r8, rbx
    r8 = v18143;

    // 0x140071a3d: mov r9, rbx
    r9 = v18143;

    // 0x140071a6d: xor r15, r11
    r15 = v18203;

    // 0x140071a74: mov r8, r15
    r8 = v18212;

    // 0x140071a7b: mov rbx, r15
    rbx = v18212;

    // 0x140071ab1: shl dl, 2
    rdx = t189;

    // 0x140071ab4: or dl, al
    rdx = t189;

    // 0x140071abc: mov rcx, qword ptr [rbp - 0x298]
    rcx = v7716;

    // 0x140071acc: mov rdi, qword ptr [rbp - 0x290]
    rdi = v7922;

    // 0x140071aea: mov r11, rdi
    r11 = v18351;

    // 0x140071aed: xor r11, r10
    r11 = v18353;

    // 0x140071af4: mov r8, r11
    r8 = v18364;

    // 0x140071afb: mov r9, r11
    r9 = v18364;

    // 0x140071b17: mov r14, rdi
    r14 = v18351;

    // 0x140071b1a: xor r14, rbx
    r14 = v18404;

    // 0x140071b21: mov r8, r14
    r8 = v18415;

    // 0x140071b28: mov r11, r14
    r11 = v18415;

    // 0x140071b4f: mov rbx, rdi
    rbx = v18351;

    // 0x140071b52: xor rbx, r10
    rbx = v18470;

    // 0x140071b59: mov r8, rbx
    r8 = v18481;

    // 0x140071b60: mov r14, rbx
    r14 = v18481;

    // 0x140071b9d: xor rdi, r11
    rdi = v18550;

    // 0x140071ba4: mov r8, rdi
    r8 = v18559;

    // 0x140071bab: mov rbx, rdi
    rbx = v18559;

    // 0x140071be1: mov rsi, rdx
    rsi = v18654;

    // 0x140071c12: mov r10, rdx
    r10 = v18709;

    // 0x140071c15: xor r10, r9
    r10 = v18711;

    // 0x140071c1c: mov r8, r10
    r8 = v18722;

    // 0x140071c23: mov rdi, r10
    rdi = v18722;

    // 0x140071c26: mov r13d, r12d
    r13 = 0x40bd32e4;

    // 0x140071c42: mov rbx, rdx
    rbx = v18709;

    // 0x140071c45: xor rbx, r11
    rbx = v18764;

    // 0x140071c4c: mov r8, rbx
    r8 = v18775;

    // 0x140071c53: mov r10, rbx
    r10 = v18775;

    // 0x140071c7a: mov r11, rdx
    r11 = v18709;

    // 0x140071c7d: xor r11, r9
    r11 = v18830;

    // 0x140071c84: mov r8, r11
    r8 = v18841;

    // 0x140071c8b: mov rbx, r11
    rbx = v18841;

    // 0x140071c97: shr rbx, cl
    rbx = v18858;

    // 0x140071cc8: xor rdx, r10
    rdx = v18910;

    // 0x140071ccf: mov r8, rdx
    r8 = v18919;

    // 0x140071cd6: mov r11, rdx
    r11 = v18919;

    // 0x140071d0e: mov rsi, rax
    rsi = v19016;

    // 0x140071d1f: mov rbx, qword ptr [rbp - 0x2e0]
    rbx = v5671;

    // 0x140071d26: mov r9, rbx
    r9 = v19033;

    // 0x140071d29: xor r9, rax
    r9 = v19031;

    // 0x140071d30: mov r8, r9
    r8 = v19044;

    // 0x140071d37: mov rdi, r9
    rdi = v19044;

    // 0x140071d57: mov r10, rbx
    r10 = v19033;

    // 0x140071d5a: xor r10, r9
    r10 = v19088;

    // 0x140071d61: mov r8, r10
    r8 = v19099;

    // 0x140071d68: mov rax, r10
    rax = v19099;

    // 0x140071d98: mov r10, rbx
    r10 = v19033;

    // 0x140071d9b: xor r10, rdi
    r10 = v19159;

    // 0x140071da2: mov r8, r10
    r8 = v19170;

    // 0x140071da9: mov r11, r10
    r11 = v19170;

    // 0x140071ddc: mov rcx, rbx
    rcx = v19033;

    // 0x140071ddf: xor rcx, r9
    rcx = v19237;

    // 0x140071de6: mov r8, rcx
    r8 = v19248;

    // 0x140071ded: mov r10, rcx
    r10 = v19248;

    // 0x140071df0: mov r11, rcx
    r11 = v19248;

    // 0x140071e25: mov rsi, rdx
    rsi = v19340;

    // 0x140071e50: mov r10, rdx
    r10 = v19395;

    // 0x140071e53: xor r10, rdi
    r10 = v19397;

    // 0x140071e5a: mov r8, r10
    r8 = v19408;

    // 0x140071e61: mov r9, r10
    r9 = v19408;

    // 0x140071e77: mov rcx, qword ptr [rbp - 0x128]
    rcx = v12008;

    // 0x140071e7e: mov r8, qword ptr [rbp - 0x120]
    r8 = v12443;

    // 0x140071e89: mov rcx, qword ptr [rbp - 0x38]
    rcx = v12460;

    // 0x140071ea8: mov r11, rdx
    r11 = v19395;

    // 0x140071eab: xor r11, r10
    r11 = v19480;

    // 0x140071eb2: mov r8, r11
    r8 = v19491;

    // 0x140071eb9: mov rdi, r11
    rdi = v19491;

    // 0x140071ee9: mov r11, rdx
    r11 = v19395;

    // 0x140071eec: xor r11, r9
    r11 = v19551;

    // 0x140071ef3: mov r8, r11
    r8 = v19562;

    // 0x140071efa: mov rbx, r11
    rbx = v19562;

    // 0x140071f2d: xor rdx, r10
    rdx = v19629;

    // 0x140071f34: mov r8, rdx
    r8 = v19638;

    // 0x140071f3b: mov r11, rdx
    r11 = v19638;

    // 0x140071f7d: mov r12, qword ptr [rbp - 0x148]
    r12 = v8922;

    // 0x140071f84: mov r10, r12
    r10 = v19736;

    // 0x140071f87: xor r10, r9
    r10 = v19734;

    // 0x140071f8e: mov r8, r10
    r8 = v19747;

    // 0x140071f95: mov rdi, r10
    rdi = v19747;

    // 0x140071fb1: mov rbx, r12
    rbx = v19736;

    // 0x140071fb4: xor rbx, r11
    rbx = v19787;

    // 0x140071fbb: mov r8, rbx
    r8 = v19798;

    // 0x140071fc2: mov r10, rbx
    r10 = v19798;

    // 0x140071fe9: mov r11, r12
    r11 = v19736;

    // 0x140071fec: xor r11, r9
    r11 = v19853;

    // 0x140071ff3: mov r8, r11
    r8 = v19864;

    // 0x140071ffa: mov rbx, r11
    rbx = v19864;

    // 0x140072037: mov rcx, r12
    rcx = v19736;

    // 0x14007203a: xor rcx, r10
    rcx = v19933;

    // 0x140072041: mov r8, rcx
    r8 = v19944;

    // 0x140072048: mov r11, rcx
    r11 = v19944;

    // 0x14007204b: mov rbx, rcx
    rbx = v19944;

    // 0x14007208d: mov rax, qword ptr [rbp - 0x2d0]
    rax = v7290;

    // 0x14007209d: mov rcx, qword ptr [rbp - 0x2c8]
    rcx = v7441;

    // 0x1400720bb: mov r10, rax
    r10 = v20108;

    // 0x1400720be: xor r10, r9
    r10 = v20110;

    // 0x1400720c5: mov r8, r10
    r8 = v20121;

    // 0x1400720cc: mov rdx, r10
    rdx = v20121;

    // 0x1400720d8: shr rdx, cl
    rdx = v20138;

    // 0x1400720f5: mov r9, rax
    r9 = v20108;

    // 0x1400720f8: xor r9, rdi
    r9 = v20181;

    // 0x1400720ff: mov r8, r9
    r8 = v20192;

    // 0x140072106: mov r10, r9
    r10 = v20192;

    // 0x140072136: mov r10, rax
    r10 = v20108;

    // 0x140072139: xor r10, rdi
    r10 = v20252;

    // 0x140072140: mov r8, r10
    r8 = v20263;

    // 0x140072147: mov r11, r10
    r11 = v20263;

    // 0x14007217a: xor rax, r9
    rax = v20330;

    // 0x140072181: mov r8, rax
    r8 = v20339;

    // 0x140072188: mov r10, rax
    r10 = v20339;

    // 0x1400721b6: mov esi, ecx
    rsi = 0x0;

    // 0x1400721e4: mov r10, rax
    r10 = v20464;

    // 0x1400721e7: xor r10, rdx
    r10 = v20466;

    // 0x1400721ee: mov r8, r10
    r8 = v20477;

    // 0x1400721f5: mov rdi, r10
    rdi = v20477;

    // 0x140072204: mov rcx, qword ptr [rbp - 0x140]
    rcx = v12501;

    // 0x140072220: mov rbx, rax
    rbx = v20464;

    // 0x140072223: xor rbx, r9
    rbx = v20519;

    // 0x14007222a: mov r8, rbx
    r8 = v20530;

    // 0x140072231: mov r11, rbx
    r11 = v20530;

    // 0x14007223d: shr r11, cl
    r11 = v20547;

    // 0x14007225b: mov rbx, rax
    rbx = v20464;

    // 0x14007225e: xor rbx, r10
    rbx = v20592;

    // 0x140072265: mov r8, rbx
    r8 = v20603;

    // 0x14007226c: mov rdx, rbx
    rdx = v20603;

    // 0x14007229c: xor rax, r10
    rax = v20663;

    // 0x1400722a3: mov r8, rax
    r8 = v20672;

    // 0x1400722aa: mov r11, rax
    r11 = v20672;

    // 0x14007231d: mov rdx, rdi
    rdx = v20833;

    // 0x140072320: xor rdx, r11
    rdx = v20835;

    // 0x140072327: mov r8, rdx
    r8 = v20846;

    // 0x14007232e: mov r10, rdx
    r10 = v20846;

    // 0x14007234a: mov rbx, rdi
    rbx = v20833;

    // 0x14007234d: xor rbx, r9
    rbx = v20886;

    // 0x140072354: mov r8, rbx
    r8 = v20897;

    // 0x14007235b: mov rdx, rbx
    rdx = v20897;

    // 0x140072382: mov r11, rdi
    r11 = v20833;

    // 0x140072385: xor r11, r9
    r11 = v20952;

    // 0x14007238c: mov r8, r11
    r8 = v20963;

    // 0x140072393: mov rbx, r11
    rbx = v20963;

    // 0x1400723d0: xor rdi, r10
    rdi = v21032;

    // 0x1400723d7: mov r8, rdi
    r8 = v21041;

    // 0x1400723de: mov r11, rdi
    r11 = v21041;

    // 0x140072415: mov rcx, qword ptr [rbp - 0x158]
    rcx = v10005;

    // 0x140072425: mov rdx, qword ptr [rbp - 0x150]
    rdx = v10140;

    // 0x140072445: mov r14, rdi
    r14 = v21180;

    // 0x140072448: xor r14, rdx
    r14 = v21182;

    // 0x14007244f: mov r8, r14
    r8 = v21193;

    // 0x140072456: mov r10, r14
    r10 = v21193;

    // 0x140072472: mov r9, rdi
    r9 = v21180;

    // 0x140072475: xor r9, rax
    r9 = v21233;

    // 0x14007247c: mov r8, r9
    r8 = v21244;

    // 0x140072483: mov r15, r9
    r15 = v21244;

    // 0x1400724a0: xor r15, r10
    r15 = 0xd45361237051dd5;

    // 0x1400724ad: mov rbx, rdi
    rbx = v21180;

    // 0x1400724b0: xor rbx, r9
    rbx = v21306;

    // 0x1400724b7: mov r8, rbx
    r8 = v21317;

    // 0x1400724be: mov rax, rbx
    rax = v21317;

    // 0x1400724ca: shr rax, cl
    rax = v21334;

    // 0x1400724ee: xor rdi, r9
    rdi = v21377;

    // 0x1400724f5: mov r8, rdi
    r8 = v21386;

    // 0x1400724fc: mov rbx, rdi
    rbx = v21386;

    // 0x140072563: mov r9, rax
    r9 = v21527;

    // 0x140072566: xor r9, rdi
    r9 = v21529;

    // 0x14007256d: mov r8, r9
    r8 = v21540;

    // 0x140072574: mov rdx, r9
    rdx = v21540;

    // 0x14007259b: mov r9, rax
    r9 = v21527;

    // 0x14007259e: xor r9, rdi
    r9 = v21598;

    // 0x1400725a5: mov r8, r9
    r8 = v21609;

    // 0x1400725ac: mov r11, r9
    r11 = v21609;

    // 0x1400725dc: mov r11, rax
    r11 = v21527;

    // 0x1400725df: xor r11, rdi
    r11 = v21669;

    // 0x1400725e6: mov r8, r11
    r8 = v21680;

    // 0x1400725ed: mov rbx, r11
    rbx = v21680;

    // 0x1400725f9: shr rbx, cl
    rbx = v21697;

    // 0x140072620: xor rax, r9
    rax = v21747;

    // 0x140072627: mov r8, rax
    r8 = v21756;

    // 0x14007262e: mov r11, rax
    r11 = v21756;

    // 0x140072668: mov rcx, qword ptr [rbp - 0x178]
    rcx = v10299;

    // 0x140072678: mov rdx, qword ptr [rbp - 0x170]
    rdx = v10449;

    // 0x140072695: mov r9, r10
    r9 = v21888;

    // 0x140072698: xor r9, rdi
    r9 = v21890;

    // 0x14007269f: mov r8, r9
    r8 = v21901;

    // 0x1400726a6: mov rdx, r9
    rdx = v21901;

    // 0x1400726c6: mov r9, r10
    r9 = v21888;

    // 0x1400726c9: xor r9, rdi
    r9 = v21945;

    // 0x1400726d0: mov r8, r9
    r8 = v21956;

    // 0x1400726d7: mov r11, r9
    r11 = v21956;

    // 0x140072707: mov r11, r10
    r11 = v21888;

    // 0x14007270a: xor r11, rdi
    r11 = v22016;

    // 0x140072711: mov r8, r11
    r8 = v22027;

    // 0x140072718: mov rbx, r11
    rbx = v22027;

    // 0x14007274b: xor r10, r9
    r10 = v22094;

    // 0x140072752: mov r8, r10
    r8 = v22103;

    // 0x140072759: mov r11, r10
    r11 = v22103;

    // 0x140072798: or r14d, eax
    r14 = 0x0;

    // 0x1400727c4: mov rdi, rax
    rdi = v22241;

    // 0x1400727c7: xor rdi, rdx
    rdi = v22243;

    // 0x1400727ce: mov r8, rdi
    r8 = v22254;

    // 0x1400727d5: mov r10, rdi
    r10 = v22254;

    // 0x1400727d8: mov r11d, r13d
    r11 = 0x40bd32e4;

    // 0x1400727f4: mov rbx, rax
    rbx = v22241;

    // 0x1400727f7: xor rbx, r9
    rbx = v22296;

    // 0x1400727fe: mov r8, rbx
    r8 = v22307;

    // 0x140072805: mov rdi, rbx
    rdi = v22307;

    // 0x140072814: imul r10, rdx
    r10 = 0xcbf8afbd68576ff4;

    // 0x14007282c: mov r9, rax
    r9 = v22241;

    // 0x14007282f: xor r9, rdx
    r9 = v22362;

    // 0x140072832: imul r9, rdx
    r9 = 0x2270a2b02d871b61;

    // 0x140072836: mov r8, r9
    r8 = v22373;

    // 0x14007283d: mov rbx, r9
    rbx = v22373;

    // 0x140072846: mov ecx, r8d
    rcx = 0x2;

    // 0x140072856: xor r12, rdi
    r12 = 0xd718f1f22948e3e4;

    // 0x140072860: xor rbx, r10
    rbx = 0xd73e2951e26f070f;

    // 0x14007286d: xor rdx, rbx
    rdx = 0xc82b236d9fc96989;

    // 0x140072870: movabs rdi, 0xa58addcc964ebb31
    rdi = 0xa58addcc964ebb31;

    // 0x14007287a: xor rax, rdi
    rax = v22442;

    // 0x14007287d: imul rax, rdi
    rax = 0xcfc14bac06bc9f61;

    // 0x140072881: mov r8, rax
    r8 = v22451;

    // 0x140427401: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x74;
    *(uint64_t*)0x7fff001fee38 = 0x140427406;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t190;
    *(uint8_t*)0x7fff001fee4e = t191;
    *(uint8_t*)0x7fff001fee4d = t192;
    *(uint8_t*)0x7fff001fee4c = t193;
    *(uint8_t*)0x7fff001fee4b = t194;
    *(uint8_t*)0x7fff001fee4a = t195;
    *(uint8_t*)0x7fff001fee49 = t196;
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
    *(uint8_t*)0x7fff001fee77 = t197;
    *(uint8_t*)0x7fff001fee76 = t198;
    *(uint8_t*)0x7fff001fee75 = t199;
    *(uint8_t*)0x7fff001fee74 = t200;
    *(uint8_t*)0x7fff001fee73 = t201;
    *(uint8_t*)0x7fff001fee72 = t202;
    *(uint8_t*)0x7fff001fee71 = t203;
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
    *(uint8_t*)0x7fff001fee97 = t204;
    *(uint8_t*)0x7fff001fee96 = t205;
    *(uint8_t*)0x7fff001fee95 = t206;
    *(uint8_t*)0x7fff001fee94 = t207;
    *(uint8_t*)0x7fff001fee93 = t208;
    *(uint8_t*)0x7fff001fee92 = t209;
    *(uint8_t*)0x7fff001fee91 = t210;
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
    *(uint8_t*)0x7fff001feecf = t211;
    *(uint8_t*)0x7fff001feece = t212;
    *(uint8_t*)0x7fff001feecd = t213;
    *(uint8_t*)0x7fff001feecc = t214;
    *(uint8_t*)0x7fff001feecb = t215;
    *(uint8_t*)0x7fff001feeca = t216;
    *(uint8_t*)0x7fff001feec9 = t217;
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
    *(uint8_t*)0x7fff001fee27 = t218;
    *(uint8_t*)0x7fff001fee26 = t219;
    *(uint8_t*)0x7fff001fee25 = t220;
    *(uint8_t*)0x7fff001fee24 = t221;
    *(uint8_t*)0x7fff001fee23 = t222;
    *(uint8_t*)0x7fff001fee22 = t223;
    *(uint8_t*)0x7fff001fee21 = t224;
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
    *(uint8_t*)0x7fff001fef2f = t225;
    *(uint8_t*)0x7fff001fef2e = t226;
    *(uint8_t*)0x7fff001fef2d = t227;
    *(uint8_t*)0x7fff001fef2c = t228;
    *(uint8_t*)0x7fff001fef2b = t229;
    *(uint8_t*)0x7fff001fef2a = t230;
    *(uint8_t*)0x7fff001fef29 = t231;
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
    *(uint8_t*)0x7fff001fef3f = t232;
    *(uint8_t*)0x7fff001fef3e = t233;
    *(uint8_t*)0x7fff001fef3d = t234;
    *(uint8_t*)0x7fff001fef3c = t235;
    *(uint8_t*)0x7fff001fef3b = t236;
    *(uint8_t*)0x7fff001fef3a = t237;
    *(uint8_t*)0x7fff001fef39 = t238;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t239;
    *(uint8_t*)0x7fff001fef46 = t240;
    *(uint8_t*)0x7fff001fef45 = t241;
    *(uint8_t*)0x7fff001fef44 = t242;
    *(uint8_t*)0x7fff001fef43 = t243;
    *(uint8_t*)0x7fff001fef42 = t244;
    *(uint8_t*)0x7fff001fef41 = t245;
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
    *(uint8_t*)0x7fff001fef67 = t246;
    *(uint8_t*)0x7fff001fef66 = t247;
    *(uint8_t*)0x7fff001fef65 = t248;
    *(uint8_t*)0x7fff001fef64 = t249;
    *(uint8_t*)0x7fff001fef63 = t250;
    *(uint8_t*)0x7fff001fef62 = t251;
    *(uint8_t*)0x7fff001fef61 = t252;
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
    *(uint8_t*)0x7fff001fef97 = t253;
    *(uint8_t*)0x7fff001fef96 = t254;
    *(uint8_t*)0x7fff001fef95 = t255;
    *(uint8_t*)0x7fff001fef94 = t256;
    *(uint8_t*)0x7fff001fef93 = t257;
    *(uint8_t*)0x7fff001fef92 = t258;
    *(uint8_t*)0x7fff001fef91 = t259;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t260;
    *(uint8_t*)0x7fff001fef9e = t261;
    *(uint8_t*)0x7fff001fef9d = t262;
    *(uint8_t*)0x7fff001fef9c = t263;
    *(uint8_t*)0x7fff001fef9b = t264;
    *(uint8_t*)0x7fff001fef9a = t265;
    *(uint8_t*)0x7fff001fef99 = t266;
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
    *(uint8_t*)0x7fff001fefb7 = t267;
    *(uint8_t*)0x7fff001fefb6 = t268;
    *(uint8_t*)0x7fff001fefb5 = t269;
    *(uint8_t*)0x7fff001fefb4 = t270;
    *(uint8_t*)0x7fff001fefb3 = t271;
    *(uint8_t*)0x7fff001fefb2 = t272;
    *(uint8_t*)0x7fff001fefb1 = t273;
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

    // 0x140427410: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ebaaa6: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x30;
    *(uint8_t*)0x7fff001fee46 = 0xe9;
    *(uint8_t*)0x7fff001fee45 = 0x50;
    *(uint8_t*)0x7fff001fee44 = 0x33;
    *(uint8_t*)0x7fff001fee43 = 0xca;
    *(uint8_t*)0x7fff001fee42 = 0xa;
    *(uint8_t*)0x7fff001fee41 = 0x94;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ebaab7: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xee;
    *(uint8_t*)0x7fff001fefde = 0x1d;
    *(uint8_t*)0x7fff001fefdd = 0xd9;
    *(uint8_t*)0x7fff001fefdc = 0x19;
    *(uint8_t*)0x7fff001fefdb = 0x19;
    *(uint8_t*)0x7fff001fefda = 0x73;
    *(uint8_t*)0x7fff001fefd9 = 0x97;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14006ed31: push rbp
    *(uint8_t*)0x7fff001fee37 = t246;
    *(uint8_t*)0x7fff001fee36 = t247;
    *(uint8_t*)0x7fff001fee35 = t248;
    *(uint8_t*)0x7fff001fee34 = t249;
    *(uint8_t*)0x7fff001fee33 = t250;
    *(uint8_t*)0x7fff001fee32 = t251;
    *(uint8_t*)0x7fff001fee31 = t252;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14006ed41: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v2792;

    // 0x14006ed4c: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x30;
    *(uint8_t*)0x7fff001fec1e = 0xe9;
    *(uint8_t*)0x7fff001fec1d = 0x50;
    *(uint8_t*)0x7fff001fec1c = 0x33;
    *(uint8_t*)0x7fff001fec1b = 0xca;
    *(uint8_t*)0x7fff001fec1a = 0xa;
    *(uint8_t*)0x7fff001fec19 = 0x94;
    *(uint64_t*)0x7fff001fec18 = v2805;

    // 0x14006ed58: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v2818;

    // 0x14006ed86: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x8eb811d14736d419;

    // 0x14006ed9c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x8eb811d14736d41a;

    // 0x14006edc8: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v2909;

    // 0x14006edd3: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v2875;

    // 0x14006ede8: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t274;
    *(uint8_t*)0x7fff001fed66 = t275;
    *(uint8_t*)0x7fff001fed65 = t276;
    *(uint8_t*)0x7fff001fed64 = t277;
    *(uint8_t*)0x7fff001fed63 = t278;
    *(uint8_t*)0x7fff001fed62 = t279;
    *(uint8_t*)0x7fff001fed61 = t280;
    *(uint64_t*)0x7fff001fed60 = v2953;

    // 0x14006edf7: mov qword ptr [rbp - 0x328], rcx
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x1;
    *(uint8_t*)0x7fff001feb0b = 0x40;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x3d;
    *(uint64_t*)0x7fff001feb08 = v2966;

    // 0x14006ee06: mov qword ptr [rbp - 0x2f0], rcx
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v2979;

    // 0x14006ee15: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t281;
    *(uint8_t*)0x7fff001fed7e = t282;
    *(uint8_t*)0x7fff001fed7d = t283;
    *(uint8_t*)0x7fff001fed7c = t284;
    *(uint8_t*)0x7fff001fed7b = t285;
    *(uint8_t*)0x7fff001fed7a = t286;
    *(uint8_t*)0x7fff001fed79 = t287;
    *(uint64_t*)0x7fff001fed78 = v2992;

    // 0x14006ee24: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t288;
    *(uint8_t*)0x7fff001fedfe = t289;
    *(uint8_t*)0x7fff001fedfd = t290;
    *(uint8_t*)0x7fff001fedfc = t291;
    *(uint8_t*)0x7fff001fedfb = t292;
    *(uint8_t*)0x7fff001fedfa = t293;
    *(uint8_t*)0x7fff001fedf9 = t294;
    *(uint64_t*)0x7fff001fedf8 = v3005;

    // 0x14006ee30: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v3018;

    // 0x14006ee3f: mov qword ptr [rbp - 0x300], rcx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v3031;

    // 0x14006ee4e: mov qword ptr [rbp - 0x310], rcx
    *(uint8_t*)0x7fff001feb27 = t295;
    *(uint8_t*)0x7fff001feb26 = t296;
    *(uint8_t*)0x7fff001feb25 = t297;
    *(uint8_t*)0x7fff001feb24 = t298;
    *(uint8_t*)0x7fff001feb23 = t299;
    *(uint8_t*)0x7fff001feb22 = t300;
    *(uint8_t*)0x7fff001feb21 = t301;
    *(uint64_t*)0x7fff001feb20 = v3044;

    // 0x14006ee5d: mov qword ptr [rbp - 0x320], rcx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v3057;

    // 0x14006ee6c: mov qword ptr [rbp - 0x318], rcx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v3070;

    // 0x14006eeca: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v2889;

    // 0x14006ef03: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v2833;

    // 0x14006ef21: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v2831;

    // 0x14006ef3b: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3277;

    // 0x14006ef49: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3297;

    // 0x14006ef5a: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3318;

    // 0x14006ef7a: mov dword ptr [rbp - 0x1a0], edx
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x14006ef84: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v3202;

    // 0x14006ef9d: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3357;

    // 0x14006efae: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006efb5: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006efc6: mov qword ptr [rbp - 0x2e8], r10
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v3492;

    // 0x14006efef: cmp sil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f006: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f014: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f071: mov byte ptr [rbp - 9], dl
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x14006f082: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3736;

    // 0x14006f08f: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3639;

    // 0x14006f09d: mov qword ptr [rbp - 0x2f8], r12
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x7f;
    *(uint8_t*)0x7fff001feb3c = 0xff;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x1f;
    *(uint8_t*)0x7fff001feb39 = 0xee;
    *(uint64_t*)0x7fff001feb38 = v2673;

    // 0x14006f0c5: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v3841;

    // 0x14006f0d6: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v3863;

    // 0x14006f0ea: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3892;

    // 0x14006f0f7: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f0fe: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f13a: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4027;

    // 0x14006f14f: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4056;

    // 0x14006f156: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f164: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f16a: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f1d2: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f1d8: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f213: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f21c: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f227: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f285: mov dword ptr [rbp - 0x1b0], esi
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x14006f28b: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f291: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f2a4: mov dword ptr [rbp - 0x1a8], esi
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x14006f2d0: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f2d7: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f2e2: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f2f9: mov dword ptr [rbp - 0x204], eax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint32_t*)0x7fff001fec2c = 0x0;

    // 0x14006f39d: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v4948;

    // 0x14006f3b7: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xe4;

    // 0x14006f3cc: mov qword ptr [rbp - 0xc8], r9
    *(uint64_t*)0x7fff001fed68 = v5008;

    // 0x14006f425: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v5194;

    // 0x14006f436: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v5216;

    // 0x14006f44c: mov qword ptr [rbp - 0x188], rax
    *(uint64_t*)0x7fff001feca8 = v5247;

    // 0x14006f46a: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5212;

    // 0x14006f475: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v5314;

    // 0x14006f487: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5343;

    // 0x14006f495: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f49e: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f4c2: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v5449;

    // 0x14006f4d4: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v5478;

    // 0x14006f4df: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f4f1: cmp cl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f4fb: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f540: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v5671;

    // 0x14006f557: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f561: mov dword ptr [rbp - 0x210], edi
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint8_t*)0x7fff001fec20 = 0x0;
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x14006f567: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f58a: mov dword ptr [rbp - 0x20c], esi
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint32_t*)0x7fff001fec24 = 0x0;

    // 0x14006f5a8: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f5ba: cmp cl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f5c5: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f5e2: mov dword ptr [rbp - 0x208], eax
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint8_t*)0x7fff001fec28 = 0x0;
    *(uint32_t*)0x7fff001fec28 = 0x0;

    // 0x14006f607: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v5952;

    // 0x14006f652: mov byte ptr [rbp - 0xa], bl
    *(uint8_t*)0x7fff001fee26 = 0x0;

    // 0x14006f655: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f65b: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f66f: mov dword ptr [rbp - 0xe8], r10d
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x14006f69c: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f6a6: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f6b1: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f6cc: mov dword ptr [rbp - 0xe0], eax
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x14006f70e: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v6374;

    // 0x14006f720: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v6401;

    // 0x14006f731: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v6429;

    // 0x14006f74e: mov qword ptr [rbp - 0x170], rdi
    *(uint64_t*)0x7fff001fecc0 = v6469;

    // 0x14006f75f: mov dword ptr [rbp - 0x200], edx
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint8_t*)0x7fff001fec30 = 0x0;
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x14006f765: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f76c: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f783: mov dword ptr [rbp - 0x1fc], eax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint32_t*)0x7fff001fec34 = 0x0;

    // 0x14006f7a4: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint64_t*)0x7fff001fec98 = v6604;

    // 0x14006f7b9: mov qword ptr [rbp - 0x178], rdx
    *(uint64_t*)0x7fff001fecb8 = v6633;

    // 0x14006f7c7: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f7cc: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f7d8: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f7f4: mov dword ptr [rbp - 0x1f8], eax
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x14006f826: mov qword ptr [rbp - 0x2b0], rcx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v6806;

    // 0x14006f850: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f862: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f876: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6939;

    // 0x14006f8a5: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f8b6: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f8bc: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f8d7: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7090;

    // 0x14006f93b: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f945: mov qword ptr [rbp - 0x2d8], rdi
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v7236;

    // 0x14006f94c: cmp r10b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f95f: mov qword ptr [rbp - 0x2d0], rdi
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v7290;

    // 0x14006f98c: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f992: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f99d: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006f9b4: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v7441;

    // 0x14006fa07: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v7536;

    // 0x14006fa18: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v7558;

    // 0x14006fa33: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v6785;

    // 0x14006fa45: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v7624;

    // 0x14006fa5a: mov qword ptr [rbp - 0x2a8], rsi
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v7653;

    // 0x14006fa61: cmp r10b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006fa68: test r10b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006fa7c: mov qword ptr [rbp - 0x298], rdi
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v7716;

    // 0x14006faa5: mov qword ptr [rbp - 0x180], rdi
    *(uint64_t*)0x7fff001fecb0 = v7776;

    // 0x14006faba: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7805;

    // 0x14006facb: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006fad4: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006fadb: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006faf2: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v7922;

    // 0x14006fb52: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006fb5b: mov qword ptr [rbp - 0x270], rdi
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v8045;

    // 0x14006fb62: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006fb75: mov qword ptr [rbp - 0x268], rsi
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v8099;

    // 0x14006fba5: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006fbaa: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006fbb8: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006fbd1: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v8265;

    // 0x14006fc66: mov qword ptr [rbp - 0x168], rdx
    *(uint64_t*)0x7fff001fecc8 = v8307;

    // 0x14006fc9c: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xe0;
    *(uint8_t*)0x7fff001fecfe = 0xca;
    *(uint8_t*)0x7fff001fecfd = 0xe0;
    *(uint8_t*)0x7fff001fecfc = 0xaf;
    *(uint64_t*)0x7fff001fecf8 = v8485;

    // 0x14006fcad: mov qword ptr [rbp - 0x140], rbx
    *(uint64_t*)0x7fff001fecf0 = v8413;

    // 0x14006fcea: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v8578;

    // 0x14006fd08: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v8616;

    // 0x14006fd2f: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006fd34: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006fd64: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006fd75: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006fd7b: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006fdc1: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v8922;

    // 0x14006fddb: mov dword ptr [rbp - 0x40], edx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x14006fdde: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006fde3: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006fe03: mov dword ptr [rbp - 0x3c], esi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x14006fe1b: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006fe21: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006fe2b: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006fe4d: mov dword ptr [rbp - 0x198], eax
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x14006fea7: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006feb1: mov dword ptr [rbp - 0x130], esi
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x14006feb7: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006fed2: mov dword ptr [rbp - 0x1f4], edx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint32_t*)0x7fff001fec3c = 0x0;

    // 0x14006fef2: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006fefe: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006ff0c: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006ff2e: mov dword ptr [rbp - 0x1f0], eax
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec40 = 0x0;
    *(uint32_t*)0x7fff001fec40 = 0x0;

    // 0x14006ff7b: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006ff84: mov dword ptr [rbp - 0x1ec], esi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint32_t*)0x7fff001fec44 = 0x0;

    // 0x14006ff8a: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006ffa5: mov dword ptr [rbp - 0x1e8], edx
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x14006ffc7: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006ffcc: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006ffda: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006fffb: mov dword ptr [rbp - 0x1e4], eax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint32_t*)0x7fff001fec4c = 0x0;

    // 0x140070035: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v9931;

    // 0x14007003c: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140070041: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14007006b: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v10005;

    // 0x140070080: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140070092: cmp cl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140070098: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400700c5: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v10140;

    // 0x140070104: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v10223;

    // 0x14007010b: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140070110: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140070138: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v10299;

    // 0x140070150: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14007015c: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140070167: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14007018c: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v10449;

    // 0x1400701d7: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v10562;

    // 0x1400701de: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400701e5: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140070203: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10634;

    // 0x140070222: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140070227: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140070232: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140070256: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10796;

    // 0x14007027c: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v10849;

    // 0x1400702aa: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400702b8: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400702d8: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v10989;

    // 0x1400702f3: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140070302: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140070309: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14007032d: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v11155;

    // 0x1400703e2: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v11233;

    // 0x1400704a3: mov qword ptr [rbp - 0x248], rsi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v11573;

    // 0x1400704c5: cmp rcx, rax
    *(bytes<0>*)<sym> = v11599;

    // 0x1400704fb: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v11689;

    // 0x14007052d: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11517;

    // 0x14007056b: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14007056e: adc r11d, edi
    *(bytes<0>*)<sym> = t302;

    // 0x140070578: mov qword ptr [rbp - 0x260], r11
    *(uint8_t*)0x7fff001febd7 = t303;
    *(uint8_t*)0x7fff001febd6 = t304;
    *(uint8_t*)0x7fff001febd5 = t305;
    *(uint8_t*)0x7fff001febd4 = t306;
    *(uint8_t*)0x7fff001febd3 = t307;
    *(uint8_t*)0x7fff001febd2 = t308;
    *(uint8_t*)0x7fff001febd1 = t309;
    *(uint64_t*)0x7fff001febd0 = v11854;

    // 0x14007058d: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = t310;
    *(uint8_t*)0x7fff001febde = t311;
    *(uint8_t*)0x7fff001febdd = t312;
    *(uint8_t*)0x7fff001febdc = t313;
    *(uint8_t*)0x7fff001febdb = t314;
    *(uint8_t*)0x7fff001febda = t315;
    *(uint8_t*)0x7fff001febd9 = t316;
    *(uint64_t*)0x7fff001febd8 = v11882;

    // 0x1400705a1: mov qword ptr [rbp - 0x280], rdi
    *(uint8_t*)0x7fff001febb7 = t317;
    *(uint8_t*)0x7fff001febb6 = t318;
    *(uint8_t*)0x7fff001febb5 = t319;
    *(uint8_t*)0x7fff001febb4 = t320;
    *(uint8_t*)0x7fff001febb3 = t321;
    *(uint8_t*)0x7fff001febb2 = t322;
    *(uint8_t*)0x7fff001febb1 = t323;
    *(uint64_t*)0x7fff001febb0 = v11915;

    // 0x1400705b4: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa647827e87454c0;

    // 0x1400705ba: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v11947;

    // 0x1400705fb: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v12008;

    // 0x14007061f: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v12046;

    // 0x14007077d: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x6;
    *(uint64_t*)0x7fff001fed10 = v12443;

    // 0x14007078c: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v12460;

    // 0x1400707a1: mov dword ptr [rbp - 0x118], ecx
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x1400707ab: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x6;
    *(uint64_t*)0x7fff001fecf0 = v12501;

    // 0x1400707c3: mov dword ptr [rbp - 0x138], ecx
    *(uint8_t*)0x7fff001fecfb = 0xe6;
    *(uint8_t*)0x7fff001fecfa = 0x8c;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0xe68c0000;

    // 0x1400707eb: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x83;
    *(uint8_t*)0x7fff001fed5e = 0x36;
    *(uint8_t*)0x7fff001fed5d = 0xe;
    *(uint8_t*)0x7fff001fed5c = 0xd6;
    *(uint8_t*)0x7fff001fed5b = 0xd3;
    *(uint8_t*)0x7fff001fed5a = 0xb7;
    *(uint8_t*)0x7fff001fed59 = 0x79;
    *(uint64_t*)0x7fff001fed58 = v12566;

    // 0x1400707ff: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x3331cb734229558b;

    // 0x140070805: mov byte ptr [rbp - 7], bl
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x140070847: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf81eee3a1d940019;

    // 0x140070850: mov dword ptr [rbp - 0x1e0], ecx
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint8_t*)0x7fff001fec50 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x14007089b: cmp r9, rax
    *(bytes<0>*)<sym> = 0xae2db4ff7c39aa65;

    // 0x1400708a3: mov dword ptr [rbp - 0x1dc], ecx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint32_t*)0x7fff001fec54 = 0x0;

    // 0x1400708e2: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v12574;

    // 0x140070929: mov ecx, eax
    *(bytes<0>*)<sym> = t324;

    // 0x140070959: mov ecx, eax
    *(bytes<0>*)<sym> = t325;

    // 0x14007096b: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v13031;

    // 0x140070982: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v13057;

    // 0x140070990: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v13049;

    // 0x1400709a5: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v13106;

    // 0x1400709b8: cmp r10, rax
    *(bytes<0>*)<sym> = t326;

    // 0x1400709be: mov r14d, ecx
    *(bytes<0>*)<sym> = t327;

    // 0x1400709c1: mov dword ptr [rbp - 0x1d8], ecx
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = t328;
    *(uint32_t*)0x7fff001fec58 = t327;

    // 0x1400709eb: mov ecx, eax
    *(bytes<0>*)<sym> = t329;

    // 0x140070a06: cmp rbx, rax
    *(bytes<0>*)<sym> = t330;

    // 0x140070a0c: mov r12d, ecx
    *(bytes<0>*)<sym> = t331;

    // 0x140070a0f: mov dword ptr [rbp - 0x1d4], ecx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = t332;
    *(uint32_t*)0x7fff001fec5c = t331;

    // 0x140070a39: mov ecx, eax
    *(bytes<0>*)<sym> = t333;

    // 0x140070a5d: cmp rbx, rax
    *(bytes<0>*)<sym> = t334;

    // 0x140070a63: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = t335;

    // 0x140070a8d: mov ecx, eax
    *(bytes<0>*)<sym> = t336;

    // 0x140070a9c: mov qword ptr [rbp - 0x188], r12
    *(uint8_t*)0x7fff001fecaf = t337;
    *(uint8_t*)0x7fff001fecae = t338;
    *(uint8_t*)0x7fff001fecad = t339;
    *(uint8_t*)0x7fff001fecac = t340;
    *(uint8_t*)0x7fff001fecab = t341;
    *(uint8_t*)0x7fff001fecaa = t342;
    *(uint8_t*)0x7fff001feca9 = t343;
    *(uint64_t*)0x7fff001feca8 = v13412;

    // 0x140070ab1: movzx eax, byte ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t344;

    // 0x140070adf: mov ecx, eax
    *(bytes<0>*)<sym> = t345;

    // 0x140070b15: mov ecx, r8d
    *(bytes<0>*)<sym> = t346;

    // 0x140070b29: movzx eax, r10b
    *(bytes<0>*)<sym> = t347;
    *(bytes<0>*)<sym> = t348;

    // 0x140070b2d: and eax, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t349;

    // 0x140070b30: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t350;
    *(uint8_t*)0x7fff001fed7e = t351;
    *(uint8_t*)0x7fff001fed7d = t352;
    *(uint8_t*)0x7fff001fed7c = t353;
    *(uint8_t*)0x7fff001fed7b = t354;
    *(uint8_t*)0x7fff001fed7a = t355;
    *(uint8_t*)0x7fff001fed79 = t356;
    *(uint64_t*)0x7fff001fed78 = v13594;

    // 0x140070b4a: cmp r12, rax
    *(bytes<0>*)<sym> = t357;

    // 0x140070b50: mov r12d, ecx
    *(bytes<0>*)<sym> = t358;

    // 0x140070b53: mov dword ptr [rbp - 0x1d0], ecx
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = t359;
    *(uint32_t*)0x7fff001fec60 = t358;

    // 0x140070b59: setne byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = t360;
    *(uint8_t*)0x7fff001fee2a = t360;

    // 0x140070b84: mov ecx, eax
    *(bytes<0>*)<sym> = t361;

    // 0x140070b9f: cmp r11, rax
    *(bytes<0>*)<sym> = t362;

    // 0x140070ba8: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v13738;

    // 0x140070bac: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = t363;
    *(uint8_t*)0x7fff001fee2b = t363;

    // 0x140070bbd: mov qword ptr [rbp - 0x238], rsi
    *(uint8_t*)0x7fff001febff = t364;
    *(uint8_t*)0x7fff001febfe = t365;
    *(uint8_t*)0x7fff001febfd = t366;
    *(uint8_t*)0x7fff001febfc = t367;
    *(uint8_t*)0x7fff001febfb = t368;
    *(uint8_t*)0x7fff001febfa = t369;
    *(uint8_t*)0x7fff001febf9 = t370;
    *(uint64_t*)0x7fff001febf8 = v13469;

    // 0x140070bd8: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = 0x44;

    // 0x140070bdf: mov ecx, eax
    *(bytes<0>*)<sym> = t371;

    // 0x140070c07: cmp r11, rax
    *(bytes<0>*)<sym> = t372;

    // 0x140070c0d: mov r12d, ecx
    *(bytes<0>*)<sym> = t373;

    // 0x140070c10: mov dword ptr [rbp - 0x1cc], ecx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = t374;
    *(uint32_t*)0x7fff001fec64 = t373;

    // 0x140070c16: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = t375;
    *(uint8_t*)0x7fff001fee2c = t375;

    // 0x140070c3e: mov ecx, eax
    *(bytes<0>*)<sym> = t376;

    // 0x140070c4d: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = t377;
    *(uint8_t*)0x7fff001fecce = t378;
    *(uint8_t*)0x7fff001feccd = t379;
    *(uint8_t*)0x7fff001feccc = t380;
    *(uint8_t*)0x7fff001feccb = t381;
    *(uint8_t*)0x7fff001fecca = t382;
    *(uint8_t*)0x7fff001fecc9 = t383;
    *(uint64_t*)0x7fff001fecc8 = v13940;

    // 0x140070c6c: mov qword ptr [rbp - 0x228], r9
    *(uint8_t*)0x7fff001fec0f = t384;
    *(uint8_t*)0x7fff001fec0e = t385;
    *(uint8_t*)0x7fff001fec0d = t386;
    *(uint8_t*)0x7fff001fec0c = t387;
    *(uint8_t*)0x7fff001fec0b = t388;
    *(uint8_t*)0x7fff001fec0a = t389;
    *(uint8_t*)0x7fff001fec09 = t390;
    *(uint64_t*)0x7fff001fec08 = v13612;

    // 0x140070c83: movzx eax, r10b
    *(bytes<0>*)<sym> = t391;
    *(bytes<0>*)<sym> = t392;

    // 0x140070c87: and eax, r12d
    *(bytes<0>*)<sym> = t393;

    // 0x140070c8a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t394;
    *(uint8_t*)0x7fff001fed86 = t395;
    *(uint8_t*)0x7fff001fed85 = t396;
    *(uint8_t*)0x7fff001fed84 = t397;
    *(uint8_t*)0x7fff001fed83 = t398;
    *(uint8_t*)0x7fff001fed82 = t399;
    *(uint8_t*)0x7fff001fed81 = t400;
    *(uint64_t*)0x7fff001fed80 = v14030;

    // 0x140070c99: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = t401;
    *(uint8_t*)0x7fff001fec06 = t402;
    *(uint8_t*)0x7fff001fec05 = t403;
    *(uint8_t*)0x7fff001fec04 = t404;
    *(uint8_t*)0x7fff001fec03 = t405;
    *(uint8_t*)0x7fff001fec02 = t406;
    *(uint8_t*)0x7fff001fec01 = t407;
    *(uint64_t*)0x7fff001fec00 = v14052;

    // 0x140070d31: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v14233;

    // 0x140070d4b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6c77428de770b7ff;

    // 0x140070d52: mov dword ptr [rbp - 0x1c8], edi
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x140070d97: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa4a17a874882350e;

    // 0x140070d9e: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140070de9: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xbb75212e60d52a90;

    // 0x140070df1: mov dword ptr [rbp - 0x1c4], edx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint32_t*)0x7fff001fec6c = 0x0;

    // 0x140070e30: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0xd6;
    *(uint8_t*)0x7fff001fed8e = 0xa;
    *(uint8_t*)0x7fff001fed8d = 0x4;
    *(uint8_t*)0x7fff001fed8c = 0x9c;
    *(uint8_t*)0x7fff001fed8b = 0x3b;
    *(uint8_t*)0x7fff001fed8a = 0x6c;
    *(uint8_t*)0x7fff001fed89 = 0xf7;
    *(uint64_t*)0x7fff001fed88 = v14526;

    // 0x140070e9a: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v14662;

    // 0x140070ea1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t408;
    *(uint8_t*)0x7fff001fee0e = t409;
    *(uint8_t*)0x7fff001fee0d = t410;
    *(uint8_t*)0x7fff001fee0c = t411;
    *(uint8_t*)0x7fff001fee0b = t412;
    *(uint8_t*)0x7fff001fee0a = t413;
    *(uint8_t*)0x7fff001fee09 = t414;
    *(uint64_t*)0x7fff001fee08 = v14686;

    // 0x140071320: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v16052;

    // 0x140071389: mov r10d, dword ptr [rbp - 0x1d4]
    *(bytes<0>*)<sym> = t331;

    // 0x140071390: and r10d, eax
    *(bytes<0>*)<sym> = t415;

    // 0x140071393: mov r11d, dword ptr [rbp - 0x1cc]
    *(bytes<0>*)<sym> = t373;

    // 0x14007139a: and r11d, eax
    *(bytes<0>*)<sym> = t416;

    // 0x1400713d6: mov edx, dword ptr [rbp - 0x1d8]
    *(bytes<0>*)<sym> = t327;

    // 0x1400713dc: and edx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t417;

    // 0x1400713df: and edx, r10d
    *(bytes<0>*)<sym> = t418;

    // 0x1400713e2: or edx, eax
    *(bytes<0>*)<sym> = t419;

    // 0x1400713eb: and eax, dword ptr [rbp - 0x1d0]
    *(bytes<0>*)<sym> = t420;

    // 0x1400713f1: and eax, r11d
    *(bytes<0>*)<sym> = t421;

    // 0x1400713f4: or eax, edx
    *(bytes<0>*)<sym> = t422;

    // 0x140071431: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t423;
    *(uint8_t*)0x7fff001fee16 = t424;
    *(uint8_t*)0x7fff001fee15 = t425;
    *(uint8_t*)0x7fff001fee14 = t426;
    *(uint8_t*)0x7fff001fee13 = t427;
    *(uint8_t*)0x7fff001fee12 = t428;
    *(uint8_t*)0x7fff001fee11 = t429;
    *(uint64_t*)0x7fff001fee10 = v16321;

    // 0x140071442: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t430;
    *(uint8_t*)0x7fff001fed9e = t431;
    *(uint8_t*)0x7fff001fed9d = t432;
    *(uint8_t*)0x7fff001fed9c = t433;
    *(uint8_t*)0x7fff001fed9b = t434;
    *(uint8_t*)0x7fff001fed9a = t435;
    *(uint8_t*)0x7fff001fed99 = t436;
    *(uint64_t*)0x7fff001fed98 = v16402;

    // 0x14007144c: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t437;
    *(uint8_t*)0x7fff001feda6 = t438;
    *(uint8_t*)0x7fff001feda5 = t439;
    *(uint8_t*)0x7fff001feda4 = t440;
    *(uint8_t*)0x7fff001feda3 = t441;
    *(uint8_t*)0x7fff001feda2 = t442;
    *(uint8_t*)0x7fff001feda1 = t443;
    *(uint64_t*)0x7fff001feda0 = v16421;

    // 0x140071480: mov ecx, r9d
    *(bytes<0>*)<sym> = t444;

    // 0x1400714af: mov ecx, r9d
    *(bytes<0>*)<sym> = t445;

    // 0x140071511: movzx edx, bl
    *(bytes<0>*)<sym> = t446;
    *(bytes<0>*)<sym> = t447;

    // 0x140071539: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t448;
    *(uint8_t*)0x7fff001fee06 = t449;
    *(uint8_t*)0x7fff001fee05 = t450;
    *(uint8_t*)0x7fff001fee04 = t451;
    *(uint8_t*)0x7fff001fee03 = t452;
    *(uint8_t*)0x7fff001fee02 = t453;
    *(uint8_t*)0x7fff001fee01 = t454;
    *(uint64_t*)0x7fff001fee00 = v16669;

    // 0x140071697: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v17056;

    // 0x1400716af: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v17075;

    // 0x1400716e3: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v17148;

    // 0x140071843: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v17558;

    // 0x1400719e3: mov byte ptr [rcx + r9], sil
    *(uint8_t*)0x7fff001feaf0 = 0x0;

    // 0x140071be4: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v18654;

    // 0x140071d11: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v19016;

    // 0x140071e28: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v19340;

    // 0x140071e85: mov qword ptr [r8 + r15], rcx
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint64_t*)0x7fff001ff130 = v19443;

    // 0x140071e93: mov dword ptr [rcx + r15], ebx
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint8_t*)0x7fff001ff138 = 0x0;
    *(uint32_t*)0x7fff001ff138 = 0x0;

    // 0x140071f6f: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v19721;

    // 0x14007208a: mov dword ptr [rbp - 0x4c], eax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x1400720e1: mov dword ptr [rbp - 0x44], ecx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x1400721b8: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x140072211: mov word ptr [rcx + r15], bx
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint16_t*)0x7fff001ff13c = 0x0;

    // 0x1400722f0: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v20766;

    // 0x140072412: mov dword ptr [rbp - 0x58], edx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x14007253d: mov dword ptr [rbp - 0x54], edx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x14007265f: mov dword ptr [rbp - 0x50], eax
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x14007278a: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v22172;
```
