# Devirtualized pseudocode — chain driver_140447e00

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140447e00` |
| seed | `0x247eb02b8147ac34` |
| insns_emulated | `4000` |
| expected_insns | `4277` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1406d2a91` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3485 |
| raw mem_writes | 3680 |
| stmts after lifting | 7165 |
| constant-only writes before fold | 5196 |
| constant-only writes after fold  | 5196 |
| byte-stores coalesced | 388 |
| stmts killed by DCE | 3529 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x3fffffffff
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fe560
   rip = 0x1406d2a94
```

## CSE common sub-expressions

```
    t1 = (v2818 - v2794)
    t2 = (v2828 - v2811)
    t3 = (v2851 + v2843)
    t4 = (v3263 - v3256)
    t5 = (v3273 + v3265)
    t6 = (v3627 + v3623)
    t7 = (v3635 - v3181)
    t8 = (v3653 + v3645)
    t9 = (v2811 + v3663)
   t10 = (v3665 + v3643)
   t11 = (v3673 + v3683)
   t12 = (v3880 - v3871)
   t13 = (v3890 + v3882)
   t14 = (v3909 - v3902)
   t15 = (v3919 + v3911)
   t16 = (v3946 + v3929)
   t17 = (v3954 - v3975)
   t18 = (v3987 + v3979)
   t19 = (v3871 + v3663)
   t20 = (v3997 + v3975)
   t21 = (v4005 + v4015)
   t22 = (v2794 + v6353)
   t23 = (v7777 * v7779)
   t24 = (v7785 + v7779)
   t25 = (v7821 * v7823)
   t26 = (v7829 + v7823)
   t27 = -(v7974)
   t28 = (v7974 + v8019)
   t29 = (v7964 - v8023)
   t30 = (v8115 + v8099)
   t31 = -(v8324)
   t32 = (v8324 + v8354)
   t33 = (v8314 - v8358)
   t34 = (v8450 + v8434)
   t35 = -(v8555)
   t36 = (v8555 + v8583)
   t37 = (v8540 - v8587)
   t38 = (v8679 + v8661)
   t39 = zext<?>(v10606)
   t40 = zext<?>(v10609)
   t41 = zext<?>(v10617)
   t42 = zext<?>(v10620)
   t43 = (v10628 >> 0x16)
   t44 = zext<?>(v10648)
   t45 = zext<?>(v10651)
   t46 = zext<?>(v10667)
   t47 = zext<?>(v10676)
   t48 = (v10668 << 0x16)
   t49 = (v10621 | v10684)
   t50 = (v10698 >> 0x2c)
   t51 = zext<?>(v10715)
   t52 = (v10724 & v10691)
   t53 = (v10726 - v10590)
   t54 = (v10716 << 0x2c)
   t55 = (v10733 + v10741)
   t56 = (v10756 + v10594)
   t57 = (v10788 + v10781)
   t58 = -(v10790)
   t59 = (v10798 + v9340)
   t60 = (v10806 + 0xffffffffffffff38)
   t61 = (v10822 + v10814)
   t62 = (v11221 - v11223)
   t63 = (v11225 + v10781)
   t64 = (v11233 + v11241)
   t65 = (v11301 + v11253)
   t66 = (v11832 ^ v11828)
   t67 = (v11834 * v11828)
   t68 = (v11845 >> 0x3c)
   t69 = (v11854 >> 0x20)
   t70 = (v11856 >> (zext<64>(extract<7:0>(v11847)) & 0x3f))
   t71 = (v11872 ^ v11870)
   t72 = (v11876 * v11870)
   t73 = (v11887 >> 0x3c)
   t74 = (v11896 >> 0x20)
   t75 = (v11898 >> (zext<64>(extract<7:0>(v11889)) & 0x3f))
   t76 = (v11863 ^ v11841)
   t77 = (v11912 * v11828)
   t78 = (v11905 ^ v11883)
   t79 = (v11923 * v11870)
   t80 = (v11930 ^ v11919)
   t81 = (v11941 ^ v11934)
   t82 = (v11952 ^ v11950)
   t83 = (v11954 * v11950)
   t84 = (v11965 >> 0x3c)
   t85 = (v11974 >> 0x20)
   t86 = (v11976 >> (zext<64>(extract<7:0>(v11967)) & 0x3f))
   t87 = (v11983 ^ v11961)
   t88 = (v11990 * v11950)
   t89 = (v11997 ^ v11919)
   t90 = (v12008 ^ v12001)
   t91 = (v12019 ^ v12017)
   t92 = (v12021 * v12017)
   t93 = (v12032 >> 0x3c)
   t94 = (v12041 >> 0x20)
   t95 = (v12043 >> (zext<64>(extract<7:0>(v12034)) & 0x3f))
   t96 = (v12010 | v11943)
   t97 = (v12050 ^ v12028)
   t98 = (v12064 * v12017)
   t99 = (v12071 ^ v11919)
  t100 = (v12082 ^ v12075)
  t101 = (v12084 | v12057)
  t102 = concat(0x0, ((v12129 == 1) ? 0x1 : 0x0))
  t103 = (v12135 ^ v12133)
  t104 = (v12137 * v12133)
  t105 = (v12148 >> 0x3c)
  t106 = (v12157 >> 0x20)
  t107 = (v12159 >> (zext<64>(extract<7:0>(v12150)) & 0x3f))
  t108 = (v12166 ^ v12144)
  t109 = (v12173 * v12133)
  t110 = (v12180 ^ v11919)
  t111 = (v12222 + v12214)
  t112 = (v12986 * v12988)
  t113 = (v13024 * v12988)
  t114 = (v13008 * v12988)
  t115 = (v13022 * v12988)
  t116 = (v13088 + v13076)
  t117 = (v13124 * v12988)
  t118 = (v13265 * v13267)
  t119 = (v13309 * v13307)
  t120 = (v13303 + v13311)
  t121 = (v13323 + v13315)
  t122 = (v13335 + v13311)
  t123 = (v13347 + v13339)
  t124 = (v13357 * v13267)
  t125 = (v13267 * v13285)
  t126 = (v14751 + v12184)
  t127 = (v14753 + v14743)
  t128 = zext<?>(v15259)
  t129 = zext<?>(v15470)
  t130 = zext<?>(v15501)
  t131 = zext<?>(v15532)
  t132 = zext<?>(v15863)
  t133 = zext<?>(v15954)
  t134 = (v16091 + 0x60)
  t135 = (v16177 >> 0x26)
  t136 = (v16190 & v16205)
  t137 = zext<?>(v16222)
  t138 = (v16223 << 0x26)
  t139 = (v16207 - v16156)
  t140 = (v16251 + v16244)
  t141 = extract<63:56>(v2048)
  t142 = extract<55:48>(v2048)
  t143 = extract<47:40>(v2048)
  t144 = extract<39:32>(v2048)
  t145 = extract<31:24>(v2048)
  t146 = extract<23:16>(v2048)
  t147 = extract<15:8>(v2048)
  t148 = extract<63:56>(v2050)
  t149 = extract<55:48>(v2050)
  t150 = extract<47:40>(v2050)
  t151 = extract<39:32>(v2050)
  t152 = extract<31:24>(v2050)
  t153 = extract<23:16>(v2050)
  t154 = extract<15:8>(v2050)
  t155 = extract<63:56>(v2054)
  t156 = extract<55:48>(v2054)
  t157 = extract<47:40>(v2054)
  t158 = extract<39:32>(v2054)
  t159 = extract<31:24>(v2054)
  t160 = extract<23:16>(v2054)
  t161 = extract<15:8>(v2054)
  t162 = extract<63:56>(v2058)
  t163 = extract<55:48>(v2058)
  t164 = extract<47:40>(v2058)
  t165 = extract<39:32>(v2058)
  t166 = extract<31:24>(v2058)
  t167 = extract<23:16>(v2058)
  t168 = extract<15:8>(v2058)
  t169 = extract<63:56>(v2056)
  t170 = extract<55:48>(v2056)
  t171 = extract<47:40>(v2056)
  t172 = extract<39:32>(v2056)
  t173 = extract<31:24>(v2056)
  t174 = extract<23:16>(v2056)
  t175 = extract<15:8>(v2056)
  t176 = extract<63:56>(v2051)
  t177 = extract<55:48>(v2051)
  t178 = extract<47:40>(v2051)
  t179 = extract<39:32>(v2051)
  t180 = extract<31:24>(v2051)
  t181 = extract<23:16>(v2051)
  t182 = extract<15:8>(v2051)
  t183 = extract<63:56>(v2053)
  t184 = extract<55:48>(v2053)
  t185 = extract<47:40>(v2053)
  t186 = extract<39:32>(v2053)
  t187 = extract<31:24>(v2053)
  t188 = extract<23:16>(v2053)
  t189 = extract<15:8>(v2053)
  t190 = extract<63:56>(v2055)
  t191 = extract<55:48>(v2055)
  t192 = extract<47:40>(v2055)
  t193 = extract<39:32>(v2055)
  t194 = extract<31:24>(v2055)
  t195 = extract<23:16>(v2055)
  t196 = extract<15:8>(v2055)
  t197 = extract<63:56>(v2057)
  t198 = extract<55:48>(v2057)
  t199 = extract<47:40>(v2057)
  t200 = extract<39:32>(v2057)
  t201 = extract<31:24>(v2057)
  t202 = extract<23:16>(v2057)
  t203 = extract<15:8>(v2057)
  t204 = extract<63:56>(v2403)
  t205 = extract<55:48>(v2403)
  t206 = extract<47:40>(v2403)
  t207 = extract<39:32>(v2403)
  t208 = extract<31:24>(v2403)
  t209 = extract<23:16>(v2403)
  t210 = extract<15:8>(v2403)
  t211 = extract<63:56>(v2059)
  t212 = extract<55:48>(v2059)
  t213 = extract<47:40>(v2059)
  t214 = extract<39:32>(v2059)
  t215 = extract<31:24>(v2059)
  t216 = extract<23:16>(v2059)
  t217 = extract<15:8>(v2059)
  t218 = extract<63:56>(v2049)
  t219 = extract<55:48>(v2049)
  t220 = extract<47:40>(v2049)
  t221 = extract<39:32>(v2049)
  t222 = extract<31:24>(v2049)
  t223 = extract<23:16>(v2049)
  t224 = extract<15:8>(v2049)
  t225 = extract<63:56>(v2794)
  t226 = extract<55:48>(v2794)
  t227 = extract<47:40>(v2794)
  t228 = extract<39:32>(v2794)
  t229 = extract<31:24>(v2794)
  t230 = extract<23:16>(v2794)
  t231 = extract<15:8>(v2794)
  t232 = extract<63:56>(v2820)
  t233 = extract<55:48>(v2820)
  t234 = extract<47:40>(v2820)
  t235 = extract<39:32>(v2820)
  t236 = extract<31:24>(v2820)
  t237 = extract<23:16>(v2820)
  t238 = extract<15:8>(v2820)
  t239 = extract<63:56>(v3735)
  t240 = extract<55:48>(v3735)
  t241 = extract<47:40>(v3735)
  t242 = extract<39:32>(v3735)
  t243 = extract<31:24>(v3735)
  t244 = extract<23:16>(v3735)
  t245 = extract<15:8>(v3735)
  t246 = extract<63:56>(v3748)
  t247 = extract<55:48>(v3748)
  t248 = extract<47:40>(v3748)
  t249 = extract<39:32>(v3748)
  t250 = extract<31:24>(v3748)
  t251 = extract<23:16>(v3748)
  t252 = extract<15:8>(v3748)
  t253 = extract<63:56>(v3761)
  t254 = extract<55:48>(v3761)
  t255 = extract<47:40>(v3761)
  t256 = extract<39:32>(v3761)
  t257 = extract<31:24>(v3761)
  t258 = extract<23:16>(v3761)
  t259 = extract<15:8>(v3761)
  t260 = extract<63:56>(v3774)
  t261 = extract<55:48>(v3774)
  t262 = extract<47:40>(v3774)
  t263 = extract<39:32>(v3774)
  t264 = extract<31:24>(v3774)
  t265 = extract<23:16>(v3774)
  t266 = extract<15:8>(v3774)
  t267 = extract<63:56>(v3787)
  t268 = extract<55:48>(v3787)
  t269 = extract<47:40>(v3787)
  t270 = extract<39:32>(v3787)
  t271 = extract<31:24>(v3787)
  t272 = extract<23:16>(v3787)
  t273 = extract<15:8>(v3787)
  t274 = extract<63:56>(v3800)
  t275 = extract<55:48>(v3800)
  t276 = extract<47:40>(v3800)
  t277 = extract<39:32>(v3800)
  t278 = extract<31:24>(v3800)
  t279 = extract<23:16>(v3800)
  t280 = extract<15:8>(v3800)
  t281 = extract<63:56>(v3813)
  t282 = extract<55:48>(v3813)
  t283 = extract<47:40>(v3813)
  t284 = extract<39:32>(v3813)
  t285 = extract<31:24>(v3813)
  t286 = extract<23:16>(v3813)
  t287 = extract<15:8>(v3813)
  t288 = extract<63:56>((v2794 + v6353))
  t289 = extract<55:48>((v2794 + v6353))
  t290 = extract<47:40>((v2794 + v6353))
  t291 = extract<39:32>((v2794 + v6353))
  t292 = extract<31:24>((v2794 + v6353))
  t293 = extract<23:16>((v2794 + v6353))
  t294 = extract<15:8>((v2794 + v6353))
  t295 = extract<63:56>(v7789)
  t296 = extract<55:48>(v7789)
  t297 = extract<47:40>(v7789)
  t298 = extract<39:32>(v7789)
  t299 = extract<31:24>(v7789)
  t300 = extract<23:16>(v7789)
  t301 = extract<15:8>(v7789)
  t302 = extract<63:56>(v7833)
  t303 = extract<55:48>(v7833)
  t304 = extract<47:40>(v7833)
  t305 = extract<39:32>(v7833)
  t306 = extract<31:24>(v7833)
  t307 = extract<23:16>(v7833)
  t308 = extract<15:8>(v7833)
  t309 = extract<63:56>(v8119)
  t310 = extract<55:48>(v8119)
  t311 = extract<47:40>(v8119)
  t312 = extract<39:32>(v8119)
  t313 = extract<31:24>(v8119)
  t314 = extract<23:16>(v8119)
  t315 = extract<15:8>(v8119)
  t316 = extract<63:56>(v8203)
  t317 = extract<55:48>(v8203)
  t318 = extract<47:40>(v8203)
  t319 = extract<39:32>(v8203)
  t320 = extract<31:24>(v8203)
  t321 = extract<23:16>(v8203)
  t322 = extract<15:8>(v8203)
  t323 = extract<63:56>(v8454)
  t324 = extract<55:48>(v8454)
  t325 = extract<47:40>(v8454)
  t326 = extract<39:32>(v8454)
  t327 = extract<31:24>(v8454)
  t328 = extract<23:16>(v8454)
  t329 = extract<15:8>(v8454)
  t330 = extract<63:56>(v8683)
  t331 = extract<55:48>(v8683)
  t332 = extract<47:40>(v8683)
  t333 = extract<39:32>(v8683)
  t334 = extract<31:24>(v8683)
  t335 = extract<23:16>(v8683)
  t336 = extract<15:8>(v8683)
  t337 = extract<63:56>(v8739)
  t338 = extract<55:48>(v8739)
  t339 = extract<47:40>(v8739)
  t340 = extract<39:32>(v8739)
  t341 = extract<31:24>(v8739)
  t342 = extract<23:16>(v8739)
  t343 = extract<15:8>(v8739)
  t344 = extract<63:56>(v9323)
  t345 = extract<55:48>(v9323)
  t346 = extract<47:40>(v9323)
  t347 = extract<39:32>(v9323)
  t348 = extract<31:24>(v9323)
  t349 = extract<23:16>(v9323)
  t350 = extract<15:8>(v9323)
  t351 = extract<63:56>(v9896)
  t352 = extract<55:48>(v9896)
  t353 = extract<47:40>(v9896)
  t354 = extract<39:32>(v9896)
  t355 = extract<31:24>(v9896)
  t356 = extract<23:16>(v9896)
  t357 = extract<15:8>(v9896)
  t358 = extract<63:56>(v9909)
  t359 = extract<55:48>(v9909)
  t360 = extract<47:40>(v9909)
  t361 = extract<39:32>(v9909)
  t362 = extract<31:24>(v9909)
  t363 = extract<23:16>(v9909)
  t364 = extract<15:8>(v9909)
  t365 = extract<63:56>(v9922)
  t366 = extract<55:48>(v9922)
  t367 = extract<47:40>(v9922)
  t368 = extract<39:32>(v9922)
  t369 = extract<31:24>(v9922)
  t370 = extract<23:16>(v9922)
  t371 = extract<15:8>(v9922)
  t372 = extract<63:56>(v9935)
  t373 = extract<55:48>(v9935)
  t374 = extract<47:40>(v9935)
  t375 = extract<39:32>(v9935)
  t376 = extract<31:24>(v9935)
  t377 = extract<23:16>(v9935)
  t378 = extract<15:8>(v9935)
  t379 = extract<63:56>(v9961)
  t380 = extract<55:48>(v9961)
  t381 = extract<47:40>(v9961)
  t382 = extract<39:32>(v9961)
  t383 = extract<31:24>(v9961)
  t384 = extract<23:16>(v9961)
  t385 = extract<15:8>(v9961)
  t386 = extract<63:56>(v9974)
  t387 = extract<55:48>(v9974)
  t388 = extract<47:40>(v9974)
  t389 = extract<39:32>(v9974)
  t390 = extract<31:24>(v9974)
  t391 = extract<23:16>(v9974)
  t392 = extract<15:8>(v9974)
  t393 = extract<63:56>(v9987)
  t394 = extract<55:48>(v9987)
  t395 = extract<47:40>(v9987)
  t396 = extract<39:32>(v9987)
  t397 = extract<31:24>(v9987)
  t398 = extract<23:16>(v9987)
  t399 = extract<15:8>(v9987)
  t400 = extract<31:0>(v10604)
  t401 = (v10606 & 0x3fffff)
  t402 = extract<31:0>((0x2a + v10604))
  t403 = (v10617 & 0x3fffff)
  t404 = extract<31:0>(v10630)
  t405 = (v10648 & 0x3fffff)
  t406 = (v10620 - v10609)
  t407 = (extract<31:0>(v10630) + zext<?>(v10661))
  t408 = (0x3fffff & v10667)
  t409 = (v10676 - v10651)
  t410 = (extract<31:0>(v10700) + zext<?>(v10709))
  t411 = extract<63:56>(v10760)
  t412 = extract<55:48>(v10760)
  t413 = extract<47:40>(v10760)
  t414 = extract<39:32>(v10760)
  t415 = extract<31:24>(v10760)
  t416 = extract<23:16>(v10760)
  t417 = extract<15:8>(v10760)
  t418 = extract<63:56>(v12184)
  t419 = extract<55:48>(v12184)
  t420 = extract<47:40>(v12184)
  t421 = extract<39:32>(v12184)
  t422 = extract<31:24>(v12184)
  t423 = extract<23:16>(v12184)
  t424 = extract<15:8>(v12184)
  t425 = extract<63:56>(v13204)
  t426 = extract<55:48>(v13204)
  t427 = extract<47:40>(v13204)
  t428 = extract<39:32>(v13204)
  t429 = extract<31:24>(v13204)
  t430 = extract<23:16>(v13204)
  t431 = extract<15:8>(v13204)
  t432 = extract<63:56>(v13518)
  t433 = extract<55:48>(v13518)
  t434 = extract<47:40>(v13518)
  t435 = extract<39:32>(v13518)
  t436 = extract<31:24>(v13518)
  t437 = extract<23:16>(v13518)
  t438 = extract<15:8>(v13518)
  t439 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t440 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v8463, v8464, v8465, v8466, v8467, v8468, v8469, v8470)
  t441 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v14457, v14458, v14459, v14460, v14461, v14462, v14463, v14464)
  t442 = concat(v8214, v8215, v8216, v8217, v8218, v8219, v8220, v8221, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t443 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v13529, v13530, v13531, v13532, v13533, v13534, v13535, v13536)
  t444 = concat(v13255, v13256, v13257, v13258, v13259, v13260, v13261, v13262, v13244, v13245, v13246, v13247, v13248, v13249, v13250, v13251)
  t445 = extract<63:56>(v15169)
  t446 = extract<55:48>(v15169)
  t447 = extract<47:40>(v15169)
  t448 = extract<39:32>(v15169)
  t449 = extract<31:24>(v15169)
  t450 = extract<23:16>(v15169)
  t451 = extract<15:8>(v15169)
  t452 = extract<63:56>(v16091)
  t453 = extract<55:48>(v16091)
  t454 = extract<47:40>(v16091)
  t455 = extract<39:32>(v16091)
  t456 = extract<31:24>(v16091)
  t457 = extract<23:16>(v16091)
  t458 = extract<15:8>(v16091)
  t459 = (v16207 - 0x60)
  t460 = (extract<31:0>(v16198) + zext<?>(v16216))
  t461 = extract<63:56>(v16940)
  t462 = extract<55:48>(v16940)
  t463 = extract<47:40>(v16940)
  t464 = extract<39:32>(v16940)
  t465 = extract<31:24>(v16940)
  t466 = extract<23:16>(v16940)
  t467 = extract<15:8>(v16940)
  t468 = extract<63:56>(v16953)
  t469 = extract<55:48>(v16953)
  t470 = extract<47:40>(v16953)
  t471 = extract<39:32>(v16953)
  t472 = extract<31:24>(v16953)
  t473 = extract<23:16>(v16953)
  t474 = extract<15:8>(v16953)
  t475 = extract<63:56>(v17018)
  t476 = extract<55:48>(v17018)
  t477 = extract<47:40>(v17018)
  t478 = extract<39:32>(v17018)
  t479 = extract<31:24>(v17018)
  t480 = extract<23:16>(v17018)
  t481 = extract<15:8>(v17018)
  t482 = extract<63:56>(v17031)
  t483 = extract<55:48>(v17031)
  t484 = extract<47:40>(v17031)
  t485 = extract<39:32>(v17031)
  t486 = extract<31:24>(v17031)
  t487 = extract<23:16>(v17031)
  t488 = extract<15:8>(v17031)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14010f793: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1421643ff: mov rbp, rsp
    rbp = v2770;

    // 0x142164409: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x142164411: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14216441d: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x142164439: sub rax, rcx
    rax = t1;

    // 0x14216443c: mov rcx, rax
    rcx = v2820;

    // 0x14216443f: mov r15, rax
    r15 = v2820;

    // 0x142164446: sub rcx, r14
    rcx = t2;

    // 0x142164453: add r13, rcx
    r13 = t3;

    // 0x142164460: mov rdi, r11
    rdi = v2792;

    // 0x142164463: xor rdi, rsi
    rdi = v2861;

    // 0x14216446a: mov rcx, rdi
    rcx = v2872;

    // 0x142164471: mov rax, rdi
    rax = v2872;

    // 0x142164488: mov r8, r11
    r8 = v2792;

    // 0x14216448b: xor r8, rdi
    r8 = v2908;

    // 0x142164492: mov rcx, r8
    rcx = v2919;

    // 0x142164499: mov r9, r8
    r9 = v2919;

    // 0x1421644ce: mov r8, r11
    r8 = v2792;

    // 0x1421644d1: xor r8, rdi
    r8 = v2989;

    // 0x1421644d8: mov rcx, r8
    rcx = v3000;

    // 0x1421644df: mov r9, r8
    r9 = v3000;

    // 0x142164516: mov r8, r11
    r8 = v2792;

    // 0x142164519: xor r8, rdi
    r8 = v3079;

    // 0x142164520: mov rcx, r8
    rcx = v3090;

    // 0x142164527: mov r9, r8
    r9 = v3090;

    // 0x142164560: imul r13, rcx
    r13 = v2853;

    // 0x142164564: mov rbx, rcx
    rbx = v3174;

    // 0x1421645a7: mov rcx, r15
    rcx = v2830;

    // 0x1421645aa: sub rcx, rsi
    rcx = t4;

    // 0x1421645b7: add rdi, rcx
    rdi = t5;

    // 0x1421645c4: mov rax, r11
    rax = v2792;

    // 0x1421645c7: mov r9, r11
    r9 = v2792;

    // 0x1421645ca: xor r9, r8
    r9 = v3283;

    // 0x1421645d1: mov rcx, r9
    rcx = v3296;

    // 0x1421645d8: mov rdx, r9
    rdx = v3296;

    // 0x1421645ef: mov r10, r11
    r10 = v2792;

    // 0x1421645f2: xor r10, r9
    r10 = v3332;

    // 0x1421645f9: mov rcx, r10
    rcx = v3343;

    // 0x142164600: mov r11, r10
    r11 = v3343;

    // 0x142164640: mov r9, rax
    r9 = v3285;

    // 0x142164647: xor r9, r8
    r9 = v3422;

    // 0x14216464e: mov rcx, r9
    rcx = v3444;

    // 0x142164655: mov r10, r9
    r10 = v3444;

    // 0x142164698: xor rax, r8
    rax = v3530;

    // 0x14216469f: mov rcx, rax
    rcx = v3539;

    // 0x1421646a6: mov r10, rax
    r10 = v3539;

    // 0x1421646de: imul rdi, r8
    rdi = v3275;

    // 0x1421646e5: add rsi, rdi
    rsi = t6;

    // 0x1421646e8: mov rax, r13
    rax = v3181;

    // 0x1421646eb: sub rsi, r13
    rsi = t7;

    // 0x1421646f8: add rcx, rsi
    rcx = t8;

    // 0x1421646fb: mov r13, qword ptr [rbp - 0x30]
    r13 = v2794;

    // 0x1421646ff: add r14, r13
    r14 = t9;

    // 0x142164702: add r14, rax
    r14 = t10;

    // 0x142164705: mov r9, qword ptr [rbp - 0x40]
    r9 = v3241;

    // 0x142164709: imul rcx, r9
    rcx = v3655;

    // 0x142164717: mov rdx, rbx
    rdx = v3185;

    // 0x14216471a: imul rdx, rsi
    rdx = v3687;

    // 0x14216472d: add r14, rcx
    r14 = t11;

    // 0x142164730: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14216473b: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x142164747: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142164753: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14216475f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14216476e: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14216477d: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14216478c: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1421647d8: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2807;

    // 0x1421647e2: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2820;

    // 0x1421647e6: mov rdx, rdi
    rdx = v3878;

    // 0x1421647e9: sub rdx, rax
    rdx = t12;

    // 0x1421647f6: add rcx, rdx
    rcx = t13;

    // 0x142164806: mov rsi, rdi
    rsi = v3878;

    // 0x142164809: sub rsi, rdx
    rsi = t14;

    // 0x142164816: add rdi, rsi
    rdi = t15;

    // 0x142164819: imul rdi, r8
    rdi = v3921;

    // 0x14216481d: mov r10, r8
    r10 = v3616;

    // 0x142164827: add rdx, rdi
    rdx = t16;

    // 0x14216482a: mov rdi, rbx
    rdi = v3185;

    // 0x142164831: imul rcx, rbx
    rcx = v3892;

    // 0x142164835: sub rdx, rcx
    rdx = t17;

    // 0x142164842: add rsi, rdx
    rsi = t18;

    // 0x142164845: add rax, r13
    rax = t19;

    // 0x142164848: add rax, rcx
    rax = t20;

    // 0x14216484b: mov r8, r9
    r8 = v3681;

    // 0x14216484e: imul rsi, r9
    rsi = v3989;

    // 0x142164852: add rax, rsi
    rax = t21;

    // 0x14216485f: mov r14, qword ptr [rbp - 0x48]
    r14 = v3285;

    // 0x142164863: mov rcx, r14
    rcx = v4029;

    // 0x14216486d: mov r15, r14
    r15 = v4029;

    // 0x142164878: mov rsi, rdx
    rsi = v4060;

    // 0x14216488c: or rcx, rsi
    rcx = v4064;

    // 0x142164896: mov rsi, r11
    rsi = v4103;

    // 0x14216489c: imul rsi, rdi
    rsi = v4107;

    // 0x1421648aa: mov r9, r14
    r9 = v4029;

    // 0x1421648be: mov r12, r14
    r12 = v4029;

    // 0x1421648e8: or rdi, rdx
    rdi = v4141;

    // 0x1421648eb: mov rax, r11
    rax = v4103;

    // 0x1421648ee: mov r13, r11
    r13 = v4103;

    // 0x1421648f7: imul rax, r10
    rax = v4219;

    // 0x1421648fb: add rax, rdi
    rax = v4235;

    // 0x142164916: mov rdi, r11
    rdi = v4267;

    // 0x142164919: xor rdi, rdx
    rdi = v4269;

    // 0x142164920: mov rcx, rdi
    rcx = v4280;

    // 0x142164927: mov rsi, rdi
    rsi = v4280;

    // 0x142164942: mov r9, r11
    r9 = v4267;

    // 0x142164945: xor r9, rdi
    r9 = v4320;

    // 0x14216494c: mov rcx, r9
    rcx = v4331;

    // 0x142164953: mov rdx, r9
    rdx = v4331;

    // 0x142164971: mov r9, r11
    r9 = v4267;

    // 0x142164974: xor r9, rdi
    r9 = v4378;

    // 0x14216497b: mov rcx, r9
    rcx = v4389;

    // 0x142164982: mov r10, r9
    r10 = v4389;

    // 0x1421649b8: mov rsi, r13
    rsi = v4217;

    // 0x1421649bb: sub rsi, r14
    rsi = v4476;

    // 0x1421649c0: or rcx, rax
    rcx = v4420;

    // 0x1421649d1: mov r10, r11
    r10 = v4267;

    // 0x1421649d4: xor r10, r9
    r10 = v4502;

    // 0x1421649db: mov rcx, r10
    rcx = v4513;

    // 0x1421649e2: mov r13, r10
    r13 = v4513;

    // 0x142164a11: mov r8, rax
    r8 = v4584;

    // 0x142164a25: mov r10, r11
    r10 = v4267;

    // 0x142164a28: xor r10, rdi
    r10 = v4604;

    // 0x142164a2f: mov rcx, r10
    rcx = v4615;

    // 0x142164a36: mov r9, r10
    r9 = v4615;

    // 0x142164a4a: mov rdx, r11
    rdx = v4267;

    // 0x142164a4d: xor rdx, r13
    rdx = v4644;

    // 0x142164a54: mov rcx, rdx
    rcx = v4655;

    // 0x142164a5b: mov rax, rdx
    rax = v4655;

    // 0x142164a73: mov r13, r8
    r13 = v4591;

    // 0x142164a7a: mov rdi, r13
    rdi = v4708;

    // 0x142164a7d: imul rdi, rsi
    rdi = v4478;

    // 0x142164a9f: mov r8, r11
    r8 = v4267;

    // 0x142164aa2: xor r8, rdx
    r8 = v4741;

    // 0x142164aa9: mov rcx, r8
    rcx = v4752;

    // 0x142164ab0: mov r9, r8
    r9 = v4752;

    // 0x142164ad8: or rcx, r10
    rcx = v4730;

    // 0x142164ae9: xor r11, rdx
    r11 = v4828;

    // 0x142164af0: mov rcx, r11
    rcx = v4837;

    // 0x142164af7: mov r8, r11
    r8 = v4837;

    // 0x142164b31: imul rsi, r9
    rsi = v4478;

    // 0x142164b48: lea rax, [rdi + r14]
    rax = v4717;

    // 0x142164b59: or r15, rbx
    r15 = v4943;

    // 0x142164b66: mov rdx, r14
    rdx = v4968;

    // 0x142164b69: xor rdx, rax
    rdx = v4984;

    // 0x142164b70: mov rcx, rdx
    rcx = v4995;

    // 0x142164b77: mov r8, rdx
    r8 = v4995;

    // 0x142164b8e: mov r11, r14
    r11 = v4968;

    // 0x142164b91: xor r11, rdx
    r11 = v5031;

    // 0x142164b98: mov rcx, r11
    rcx = v5042;

    // 0x142164b9f: mov rdi, r11
    rdi = v5042;

    // 0x142164bc1: mov rdx, r14
    rdx = v4968;

    // 0x142164bc4: xor rdx, rax
    rdx = v5093;

    // 0x142164bcb: mov rcx, rdx
    rcx = v5104;

    // 0x142164bd2: mov r11, rdx
    r11 = v5104;

    // 0x142164c0c: or r8, rcx
    r8 = v5135;

    // 0x142164c1c: mov rsi, r14
    rsi = v4968;

    // 0x142164c1f: xor rsi, r11
    rsi = v5195;

    // 0x142164c26: mov rcx, rsi
    rcx = v5206;

    // 0x142164c2d: mov rbx, rsi
    rbx = v5206;

    // 0x142164c5c: or r13, rcx
    r13 = v4708;

    // 0x142164c5f: imul r13, rdx
    r13 = v5171;

    // 0x142164c82: mov rdx, r14
    rdx = v4968;

    // 0x142164c85: xor rdx, rax
    rdx = v5320;

    // 0x142164c8c: mov rcx, rdx
    rcx = v5331;

    // 0x142164c93: mov rbx, rdx
    rbx = v5331;

    // 0x142164ca1: or r12, r10
    r12 = v5297;

    // 0x142164cb5: mov rdx, r14
    rdx = v4968;

    // 0x142164cb8: xor rdx, rax
    rdx = v5385;

    // 0x142164cbf: mov rcx, rdx
    rcx = v5396;

    // 0x142164cc6: mov rsi, rdx
    rsi = v5396;

    // 0x142164d02: mov rsi, r14
    rsi = v4968;

    // 0x142164d05: xor rsi, rax
    rsi = v5474;

    // 0x142164d0c: mov rcx, rsi
    rcx = v5485;

    // 0x142164d13: mov rdi, rsi
    rdi = v5485;

    // 0x142164d1a: shr rdi, cl
    rdi = v5500;

    // 0x142164d3a: or rcx, rdx
    rcx = v5463;

    // 0x142164d4a: mov rsi, r14
    rsi = v4968;

    // 0x142164d4d: xor rsi, rdx
    rsi = v5561;

    // 0x142164d54: mov rcx, rsi
    rcx = v5572;

    // 0x142164d5b: mov rdi, rsi
    rdi = v5572;

    // 0x142164d8a: imul r9, r10
    r9 = v5438;

    // 0x142164d8e: add r9, r12
    r9 = v5656;

    // 0x142164d91: mov rax, qword ptr [rbp - 0x58]
    rax = v4562;

    // 0x142164d95: or rax, qword ptr [rbp - 0x60]
    rax = v4420;

    // 0x142164d9c: mov r12, qword ptr [rbp - 0x40]
    r12 = v3241;

    // 0x142164da4: or rax, qword ptr [rbp - 0x20]
    rax = v4458;

    // 0x142164dac: or r11, r8
    r11 = v5186;

    // 0x142164dc6: mov r8, rax
    r8 = v5709;

    // 0x142164dc9: xor r8, rsi
    r8 = v5713;

    // 0x142164dd0: mov rcx, r8
    rcx = v5724;

    // 0x142164dd7: mov r10, r8
    r10 = v5724;

    // 0x142164df2: mov r9, rax
    r9 = v5709;

    // 0x142164df5: xor r9, rsi
    r9 = v5764;

    // 0x142164dfc: mov rcx, r9
    rcx = v5775;

    // 0x142164e03: mov r8, r9
    r8 = v5775;

    // 0x142164e2e: mov r10, rax
    r10 = v5709;

    // 0x142164e31: xor r10, rsi
    r10 = v5831;

    // 0x142164e38: mov rcx, r10
    rcx = v5842;

    // 0x142164e3f: mov r11, r10
    r11 = v5842;

    // 0x142164e79: mov rdi, rax
    rdi = v5709;

    // 0x142164e7c: xor rdi, rsi
    rdi = v5925;

    // 0x142164e83: mov rcx, rdi
    rcx = v5936;

    // 0x142164e8a: mov r11, rdi
    r11 = v5936;

    // 0x142164eab: or rcx, r9
    rcx = v5824;

    // 0x142164eb7: or r10, rcx
    r10 = v5992;

    // 0x142164ec8: mov r8, rax
    r8 = v5709;

    // 0x142164ecb: xor r8, rsi
    r8 = v6026;

    // 0x142164ed2: mov rcx, r8
    rcx = v6037;

    // 0x142164ed9: mov r9, r8
    r9 = v6037;

    // 0x142164f02: mov rdi, rax
    rdi = v5709;

    // 0x142164f05: xor rdi, rsi
    rdi = v6095;

    // 0x142164f0c: mov rcx, rdi
    rcx = v6106;

    // 0x142164f13: mov rdx, rdi
    rdx = v6106;

    // 0x142164f3e: mov rdi, rax
    rdi = v5709;

    // 0x142164f41: xor rdi, rsi
    rdi = v6162;

    // 0x142164f48: mov rcx, rdi
    rcx = v6173;

    // 0x142164f4f: mov r9, rdi
    r9 = v6173;

    // 0x142164f56: shr r9, cl
    r9 = v6188;

    // 0x142164f7a: xor rax, rsi
    rax = v6229;

    // 0x142164f81: mov rcx, rax
    rcx = v6238;

    // 0x142164f88: mov r9, rax
    r9 = v6238;

    // 0x142164f92: or rdi, r8
    rdi = v6155;

    // 0x142164fc0: mov r10, qword ptr [rbp - 0x78]
    r10 = v3185;

    // 0x142164fca: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2820;

    // 0x142164fce: imul rcx, rsi
    rcx = v6351;

    // 0x142164fd9: or rax, rdi
    rax = v6267;

    // 0x142164ffb: imul rax, rsi
    rax = v6351;

    // 0x14216500c: mov r8, qword ptr [rbp - 0x48]
    r8 = v3285;

    // 0x142165010: mov rsi, r8
    rsi = v6440;

    // 0x142165013: xor rsi, rdx
    rsi = v6438;

    // 0x14216501a: mov rcx, rsi
    rcx = v6451;

    // 0x142165021: mov rdi, rsi
    rdi = v6451;

    // 0x142165036: mov r15, rdi
    r15 = v6491;

    // 0x14216504a: mov rdx, r8
    rdx = v6440;

    // 0x14216504d: mov r13, r8
    r13 = v6440;

    // 0x142165050: xor rdx, rdi
    rdx = v6511;

    // 0x142165057: mov rcx, rdx
    rcx = v6524;

    // 0x14216505e: mov r8, rdx
    r8 = v6524;

    // 0x142165065: shr r8, cl
    r8 = v6539;

    // 0x142165075: mov r9, r13
    r9 = v6515;

    // 0x142165078: xor r9, rsi
    r9 = v6560;

    // 0x14216507f: mov rcx, r9
    rcx = v6571;

    // 0x142165086: mov rdx, r9
    rdx = v6571;

    // 0x1421650ac: imul rdi, r10
    rdi = v6621;

    // 0x1421650ce: mov r8, r13
    r8 = v6515;

    // 0x1421650d1: xor r8, rsi
    r8 = v6653;

    // 0x1421650d8: mov rcx, r8
    rcx = v6664;

    // 0x1421650df: mov r10, r8
    r10 = v6664;

    // 0x142165118: mov r9, r13
    r9 = v6515;

    // 0x14216511b: xor r9, rsi
    r9 = v6740;

    // 0x142165122: mov rcx, r9
    rcx = v6751;

    // 0x142165129: mov r10, r9
    r10 = v6751;

    // 0x142165150: mov r15, rsi
    r15 = v6815;

    // 0x142165161: mov r9, r13
    r9 = v6515;

    // 0x142165164: xor r9, rsi
    r9 = v6823;

    // 0x14216516b: mov rcx, r9
    rcx = v6834;

    // 0x142165172: mov r10, r9
    r10 = v6834;

    // 0x1421651a7: add rdx, rdi
    rdx = v6629;

    // 0x1421651b4: mov rsi, r14
    rsi = v4968;

    // 0x1421651b7: xor rsi, r8
    rsi = v6943;

    // 0x1421651be: mov rcx, rsi
    rcx = v6954;

    // 0x1421651c5: mov rdi, rsi
    rdi = v6954;

    // 0x1421651dc: mov r9, r14
    r9 = v4968;

    // 0x1421651df: xor r9, rsi
    r9 = v6990;

    // 0x1421651e6: mov rcx, r9
    rcx = v7001;

    // 0x1421651ed: mov r15, r9
    r15 = v7001;

    // 0x142165202: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2807;

    // 0x14216520c: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3241;

    // 0x142165220: or r11, rsi
    r11 = v7069;

    // 0x142165227: mov r9, rdx
    r9 = v6935;

    // 0x14216522d: imul r9, r11
    r9 = v7107;

    // 0x142165259: mov rdi, r14
    rdi = v4968;

    // 0x14216525c: xor rdi, rsi
    rdi = v7151;

    // 0x142165263: mov rcx, rdi
    rcx = v7162;

    // 0x14216526a: mov r10, rdi
    r10 = v7162;

    // 0x1421652aa: mov r8, r14
    r8 = v4968;

    // 0x1421652ad: xor r8, rsi
    r8 = v7243;

    // 0x1421652b4: mov rcx, r8
    rcx = v7254;

    // 0x1421652bb: mov r10, r8
    r10 = v7254;

    // 0x1421652e1: mov rcx, qword ptr [rbp - 0x30]
    rcx = t22;

    // 0x14216531e: xor r14, rsi
    r14 = v7375;

    // 0x142165325: mov rcx, r14
    rcx = v7384;

    // 0x14216532c: mov rax, r14
    rax = v7384;

    // 0x142165350: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3285;

    // 0x142165354: xor rdi, rsi
    rdi = v7447;

    // 0x14216535b: mov rcx, rdi
    rcx = v7458;

    // 0x142165362: mov r14, rdi
    r14 = v7458;

    // 0x142165392: mov rax, r14
    rax = v7508;

    // 0x14216539b: sub rax, rcx
    rax = v7540;

    // 0x1421653b5: add rdx, rcx
    rdx = v7574;

    // 0x1421653c5: mov rax, qword ptr [rbp - 0x28]
    rax = v3616;

    // 0x1421653cb: imul rsi, rax
    rsi = v7558;

    // 0x1421653cf: mov rbx, rax
    rbx = v7602;

    // 0x1421653d5: mov r9, rcx
    r9 = v7615;

    // 0x142165438: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3735;

    // 0x14216543f: imul rax, rcx
    rax = t23;

    // 0x142165443: imul rax, rsi
    rax = v7781;

    // 0x142165447: add rax, rcx
    rax = t24;

    // 0x14216544a: mov r11, qword ptr [rbp - 0x108]
    r11 = v2673;

    // 0x142165462: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3748;

    // 0x142165469: imul rax, rcx
    rax = t25;

    // 0x14216546d: imul rax, rsi
    rax = v7825;

    // 0x142165471: add rax, rcx
    rax = t26;

    // 0x142165482: mov r10, qword ptr [rbp - 0x110]
    r10 = v4188;

    // 0x14216549a: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5912;

    // 0x1421654a3: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5266;

    // 0x1421654ae: or rdi, rdx
    rdi = v7888;

    // 0x1421654c3: mov r15, rdi
    r15 = v7913;

    // 0x1421654ca: add r15, rax
    r15 = v7856;

    // 0x1421654d7: mov rdx, r10
    rdx = v7854;

    // 0x1421654de: add rdx, qword ptr [rbp - 0x128]
    rdx = v3761;

    // 0x1421654f3: mov r9, qword ptr [rbp - 0x68]
    r9 = v6863;

    // 0x1421654f7: or r9, qword ptr [rbp - 0x78]
    r9 = v3185;

    // 0x1421654fb: add rdx, rcx
    rdx = v7941;

    // 0x1421654fe: mov r12, rdx
    r12 = v7964;

    // 0x142165501: imul r12, r9
    r12 = v7972;

    // 0x142165505: sub rcx, r12
    rcx = t27;

    // 0x14216550c: add r13, rcx
    r13 = v7978;

    // 0x142165516: add rax, rcx
    rax = v7978;

    // 0x142165519: mov r14, qword ptr [rbp - 0x18]
    r14 = v7051;

    // 0x14216551d: imul rcx, r14
    rcx = v7978;

    // 0x142165521: add r12, rcx
    r12 = t28;

    // 0x14216552a: add r15, r12
    r15 = v8023;

    // 0x14216552d: sub rdx, r12
    rdx = t29;

    // 0x142165530: mov r12, qword ptr [rbp - 0xe0]
    r12 = v7069;

    // 0x14216553b: add r15, r13
    r15 = v8047;

    // 0x14216553e: sub rax, r13
    rax = v8039;

    // 0x142165541: sub rdx, r13
    rdx = v8055;

    // 0x142165544: mov r13, qword ptr [rbp - 0xd0]
    r13 = v7357;

    // 0x14216554f: add r15, rax
    r15 = v8069;

    // 0x142165552: sub rdx, rax
    rdx = v8085;

    // 0x142165555: imul rdx, rbx
    rdx = v8107;

    // 0x142165559: add rdx, r15
    rdx = t30;

    // 0x14216556a: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7327;

    // 0x142165583: add rcx, qword ptr [rbp - 0x130]
    rcx = v3774;

    // 0x142165596: mov r14, r13
    r14 = v8093;

    // 0x142165599: or r14, rbx
    r14 = v7613;

    // 0x14216559f: or rdx, r14
    rdx = v8178;

    // 0x1421655a2: imul rdx, rcx
    rdx = v8152;

    // 0x1421655a6: add rdx, r15
    rdx = v8199;

    // 0x1421655a9: mov r14, r11
    r14 = v7797;

    // 0x1421655bd: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3285;

    // 0x1421655c9: add rax, rcx
    rax = v8226;

    // 0x1421655e1: mov r15, rdi
    r15 = v7913;

    // 0x142165600: add r15, rax
    r15 = v8265;

    // 0x14216560d: mov rax, r10
    rax = v7854;

    // 0x142165614: add rax, qword ptr [rbp - 0x138]
    rax = v3787;

    // 0x142165626: add rax, rsi
    rax = v8291;

    // 0x142165629: mov rdi, rax
    rdi = v8314;

    // 0x14216562c: imul rdi, r9
    rdi = v8322;

    // 0x142165630: sub rsi, rdi
    rsi = t31;

    // 0x142165633: add rdx, rsi
    rdx = v8328;

    // 0x142165636: add rcx, rsi
    rcx = v8328;

    // 0x142165639: mov r11, qword ptr [rbp - 0x18]
    r11 = v7051;

    // 0x14216563d: imul rsi, r11
    rsi = v8328;

    // 0x142165641: add rdi, rsi
    rdi = t32;

    // 0x14216564a: add r15, rdi
    r15 = v8358;

    // 0x14216564d: sub rax, rdi
    rax = t33;

    // 0x142165650: mov r10, r12
    r10 = v8063;

    // 0x142165657: add r15, rdx
    r15 = v8382;

    // 0x14216565a: sub rcx, rdx
    rcx = v8374;

    // 0x14216565d: sub rax, rdx
    rax = v8390;

    // 0x142165660: mov rdi, r13
    rdi = v8093;

    // 0x142165667: add r15, rcx
    r15 = v8404;

    // 0x14216566a: sub rax, rcx
    rax = v8420;

    // 0x14216566d: imul rax, rbx
    rax = v8442;

    // 0x142165671: add rax, r15
    rax = t34;

    // 0x142165685: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3854;

    // 0x142165690: mov r12, qword ptr [rbp - 0x38]
    r12 = v7895;

    // 0x142165694: mov rcx, r12
    rcx = v8481;

    // 0x1421656b7: add rcx, rax
    rcx = v8477;

    // 0x1421656c4: mov r15, rsi
    r15 = v8475;

    // 0x1421656cb: add r15, qword ptr [rbp - 0x148]
    r15 = v3800;

    // 0x1421656dd: add r15, rdx
    r15 = v8517;

    // 0x1421656e3: imul r9, r15
    r9 = v8540;

    // 0x1421656e7: sub rdx, r9
    rdx = t35;

    // 0x1421656ea: add r13, rdx
    r13 = v8559;

    // 0x1421656ed: add rax, rdx
    rax = v8559;

    // 0x1421656f0: imul rdx, r11
    rdx = v8559;

    // 0x1421656f4: add r9, rdx
    r9 = t36;

    // 0x1421656fd: add rcx, r9
    rcx = v8587;

    // 0x142165700: sub r15, r9
    r15 = t37;

    // 0x142165707: add rcx, r13
    rcx = v8611;

    // 0x14216570a: sub rax, r13
    rax = v8603;

    // 0x14216570d: sub r15, r13
    r15 = v8619;

    // 0x142165714: mov r13, rdi
    r13 = v8428;

    // 0x142165717: add rcx, rax
    rcx = v8631;

    // 0x14216571a: sub r15, rax
    r15 = v8647;

    // 0x14216571d: mov rdx, rbx
    rdx = v7613;

    // 0x142165720: imul r15, rbx
    r15 = v8669;

    // 0x142165724: add r15, rcx
    r15 = t38;

    // 0x142165736: mov rax, qword ptr [rbp - 0x150]
    rax = v3813;

    // 0x14216573d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3285;

    // 0x142165741: sub rax, rcx
    rax = v8716;

    // 0x142165747: imul r8, rax
    r8 = v8720;

    // 0x14216574b: add r8, rcx
    r8 = v8735;

    // 0x1421657bf: mov r8, qword ptr [rbp - 0x158]
    r8 = v3826;

    // 0x1421657c6: mov rax, r8
    rax = v8913;

    // 0x1421657cc: mov rcx, rdx
    rcx = v8918;

    // 0x1421657cf: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3839;

    // 0x1421657d6: mov rdx, rdi
    rdx = v8924;

    // 0x1421657dd: or rcx, rdx
    rcx = v8928;

    // 0x1421657ff: add rdx, rsi
    rdx = v8947;

    // 0x142165802: add rdx, rcx
    rdx = v8941;

    // 0x142165805: add rax, r8
    rax = v8913;

    // 0x142165834: mov rcx, r12
    rcx = v8481;

    // 0x142165837: imul rdx, r12
    rdx = v9020;

    // 0x14216583e: mov r9, qword ptr [rbp - 0x78]
    r9 = v3185;

    // 0x142165842: imul rax, r9
    rax = v9028;

    // 0x142165849: mov rsi, rdx
    rsi = v9042;

    // 0x14216584c: imul rsi, qword ptr [rbp - 0x18]
    rsi = v9050;

    // 0x14216585b: imul rcx, rdi
    rcx = v9056;

    // 0x14216585f: mov r8, rdx
    r8 = v9042;

    // 0x142165865: add r8, rdi
    r8 = v9056;

    // 0x142165868: imul r8, r10
    r8 = v9072;

    // 0x1421658a3: imul rdi, rbx
    rdi = v9110;

    // 0x1421658bb: imul rcx, r9
    rcx = v9183;

    // 0x1421658d1: sub rcx, rax
    rcx = v9185;

    // 0x1421658d4: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7087;

    // 0x1421658d8: imul rdx, rcx
    rdx = v9203;

    // 0x1421658df: mov rdi, rdx
    rdi = v9213;

    // 0x1421658ec: add rdx, rcx
    rdx = v9227;

    // 0x1421658f3: sub rcx, rdx
    rcx = v9217;

    // 0x142165900: add rcx, rsi
    rcx = v9249;

    // 0x142165903: imul rcx, rbx
    rcx = v9251;

    // 0x142165907: add rax, qword ptr [rbp - 0x168]
    rax = v3695;

    // 0x142165911: add rax, rdx
    rax = v9271;

    // 0x142165928: mov r12, r14
    r12 = v8211;

    // 0x142165932: pop rbp
    rbp = v2057;

    // 0x142ab0a8a: mov rbp, rsp
    rbp = v9328;

    // 0x142ab0a94: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x142ab0a9c: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v8236;

    // 0x142ab0aaf: mov rax, r14
    rax = v9350;

    // 0x142ab0ab5: mov r10, qword ptr [r12 + 0x198]
    r10 = v9164;

    // 0x142ab0ae8: mov rdi, rcx
    rdi = v9406;

    // 0x142ab0aeb: mov r9, rcx
    r9 = v9406;

    // 0x142ab0aee: xor rdi, rsi
    rdi = v9408;

    // 0x142ab0af5: mov rcx, rdi
    rcx = v9421;

    // 0x142ab0afc: mov r8, rdi
    r8 = v9421;

    // 0x142ab0b09: mov r11, r8
    r11 = v9450;

    // 0x142ab0b16: mov r8, r9
    r8 = v9412;

    // 0x142ab0b19: mov r15, r9
    r15 = v9412;

    // 0x142ab0b1c: xor r8, rdi
    r8 = v9459;

    // 0x142ab0b23: mov rcx, r8
    rcx = v9472;

    // 0x142ab0b2a: mov r9, r8
    r9 = v9472;

    // 0x142ab0b65: mov rdi, r15
    rdi = v9463;

    // 0x142ab0b68: xor rdi, rsi
    rdi = v9544;

    // 0x142ab0b6f: mov rcx, rdi
    rcx = v9566;

    // 0x142ab0b76: mov r8, rdi
    r8 = v9566;

    // 0x142ab0bb3: mov rdi, r15
    rdi = v9463;

    // 0x142ab0bb6: xor rdi, rsi
    rdi = v9657;

    // 0x142ab0bbd: mov rcx, rdi
    rcx = v9668;

    // 0x142ab0bc4: mov r8, rdi
    r8 = v9668;

    // 0x142ab0bf8: imul rdx, rsi
    rdx = v9398;

    // 0x142ab0bfc: mov r8, rsi
    r8 = v9742;

    // 0x142ab0c3d: mov r9, rsi
    r9 = v9783;

    // 0x142ab0c4e: mov rsi, r15
    rsi = v9836;

    // 0x142ab0c51: mov rbx, r13
    rbx = v9365;

    // 0x142ab0c5d: imul rsi, rcx
    rsi = v9850;

    // 0x142ab0c74: mov rdi, qword ptr [r12]
    rdi = v7623;

    // 0x142ab0c7f: mov rdi, qword ptr [r12 + 8]
    rdi = v7789;

    // 0x142ab0c88: mov rdi, qword ptr [r12 + 0x30]
    rdi = v7833;

    // 0x142ab0c94: mov rdi, qword ptr [r12 + 0x50]
    rdi = v8119;

    // 0x142ab0ca0: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x142ab0cac: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142ab0cbb: mov rdi, qword ptr [r12 + 0x120]
    rdi = v8683;

    // 0x142ab0cca: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x142ab0cd6: mov rdi, qword ptr [r12 + 0x158]
    rdi = v8739;

    // 0x142ab0ce5: mov rdi, qword ptr [r12 + 0x168]
    rdi = v8980;

    // 0x142ab0cf4: mov rdi, qword ptr [r12 + 0x160]
    rdi = v8972;

    // 0x142ab0d31: imul rax, r8
    rax = v10050;

    // 0x142ab0d50: mov r8, r15
    r8 = v9836;

    // 0x142ab0d59: sub rdx, rsi
    rdx = v10113;

    // 0x142ab0d5f: add r13, rsi
    r13 = v10129;

    // 0x142ab0d66: add r13, rdx
    r13 = v10137;

    // 0x142ab0d83: mov rdi, r10
    rdi = v9377;

    // 0x142ab0da7: add rcx, rsi
    rcx = v10205;

    // 0x142ab0dbb: mov rax, r8
    rax = v10105;

    // 0x142ab0dd5: add rcx, rdx
    rcx = v10261;

    // 0x142ab0de9: mov rsi, rdi
    rsi = v10175;

    // 0x142ab0dec: mov rax, r8
    rax = v10105;

    // 0x142ab0e06: add r10, rdx
    r10 = v10323;

    // 0x142ab0e16: mov rax, r8
    rax = v10105;

    // 0x142ab0e30: add r9, rdx
    r9 = v10372;

    // 0x142ab0e3d: mov rdx, rsi
    rdx = v10297;

    // 0x142ab0e43: mov rax, r8
    rax = v10105;

    // 0x142ab0e5d: add rdi, rsi
    rdi = v10423;

    // 0x142ab0e6d: mov rcx, r8
    rcx = v10105;

    // 0x142ab0e92: add rax, rsi
    rax = v10483;

    // 0x142ab0ec1: add rcx, rax
    rcx = v10563;

    // 0x142ab0ecf: mov rcx, r8
    rcx = v10590;

    // 0x142ab0eda: mov r11, qword ptr [rbp - 0x38]
    r11 = v9935;

    // 0x142ab0ede: mov ebx, r11d
    rbx = t39;

    // 0x142ab0ee1: and ebx, eax
    rbx = t40;

    // 0x142ab0ee3: lea esi, [r11 + 0x2a]
    rsi = t41;

    // 0x142ab0ee7: and esi, eax
    rsi = t42;

    // 0x142ab0ee9: mov r14, r11
    r14 = v10604;

    // 0x142ab0eec: shr r14, 0x16
    r14 = t43;

    // 0x142ab0ef7: mov r12d, r14d
    r12 = t44;

    // 0x142ab0efa: and r12d, eax
    r12 = t45;

    // 0x142ab0eff: adc r14d, 0
    r14 = t46;

    // 0x142ab0f03: and eax, r14d
    rax = t47;

    // 0x142ab0f06: shl r14, 0x16
    r14 = t48;

    // 0x142ab0f0a: or rsi, r14
    rsi = t49;

    // 0x142ab0f0d: mov rbx, r11
    rbx = v10604;

    // 0x142ab0f10: shr rbx, 0x2c
    rbx = t50;

    // 0x142ab0f17: adc ebx, 0
    rbx = t51;

    // 0x142ab0f24: and rax, rsi
    rax = t52;

    // 0x142ab0f27: sub rax, r8
    rax = t53;

    // 0x142ab0f2a: shl rbx, 0x2c
    rbx = t54;

    // 0x142ab0f2e: add rax, rbx
    rax = t55;

    // 0x142ab0f31: imul rax, qword ptr [rbp - 0x30]
    rax = v10748;

    // 0x142ab0f36: add rax, rcx
    rax = t56;

    // 0x142ab0f4a: mov rax, qword ptr [rbp - 0x40]
    rax = v9974;

    // 0x142ab0f4e: add rax, rbx
    rax = t57;

    // 0x142ab0f51: neg rax
    rax = t58;

    // 0x142ab0f54: add rax, rbp
    rax = t59;

    // 0x142ab0f57: add rax, -0xc8
    rax = t60;

    // 0x142ab0f67: add r14, rax
    r14 = t61;

    // 0x142ab0f74: mov r15, qword ptr [rbp - 0x28]
    r15 = v9352;

    // 0x142ab0f78: mov rdx, r15
    rdx = v10834;

    // 0x142ab0f7b: xor rdx, r8
    rdx = v10832;

    // 0x142ab0f82: mov rcx, rdx
    rcx = v10845;

    // 0x142ab0f89: mov r12, rdx
    r12 = v10845;

    // 0x142ab0f9d: mov rax, r15
    rax = v10834;

    // 0x142ab0fa0: xor rax, rsi
    rax = v10874;

    // 0x142ab0fa7: mov rcx, rax
    rcx = v10885;

    // 0x142ab0fae: mov r11, rax
    r11 = v10885;

    // 0x142ab0fc9: mov r8, r11
    r8 = v10932;

    // 0x142ab0fe3: mov rsi, r15
    rsi = v10834;

    // 0x142ab0fe6: xor rsi, rdx
    rsi = v10954;

    // 0x142ab0fed: mov rcx, rsi
    rcx = v10965;

    // 0x142ab0ff4: mov r11, rsi
    r11 = v10965;

    // 0x142ab1019: mov r11, qword ptr [rbp - 8]
    r11 = v10760;

    // 0x142ab1029: or rcx, rax
    rcx = v10947;

    // 0x142ab103a: mov rdx, r15
    rdx = v10834;

    // 0x142ab103d: xor rdx, rax
    rdx = v11065;

    // 0x142ab1044: mov rcx, rdx
    rcx = v11076;

    // 0x142ab104b: mov rsi, rdx
    rsi = v11076;

    // 0x142ab105f: mov r15, qword ptr [rbp - 0x18]
    r15 = v10209;

    // 0x142ab1088: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10269;

    // 0x142ab10de: mov rax, qword ptr [rbp - 0x40]
    rax = v9974;

    // 0x142ab10e9: sub rax, rcx
    rax = t62;

    // 0x142ab10ec: add rax, rbx
    rax = t63;

    // 0x142ab10ef: imul r14, rdx
    r14 = v10824;

    // 0x142ab10f3: add rax, r14
    rax = t64;

    // 0x142ab10f6: sub rax, r11
    rax = v11245;

    // 0x142ab1103: mov rdi, r8
    rdi = v11197;

    // 0x142ab1106: xor rdi, rdx
    rdi = v11261;

    // 0x142ab110d: mov rcx, rdi
    rcx = v11272;

    // 0x142ab1114: mov rsi, rdi
    rsi = v11272;

    // 0x142ab1128: add rcx, rax
    rcx = t65;

    // 0x142ab112b: mov r11, rcx
    r11 = v11303;

    // 0x142ab113f: mov rdi, r8
    rdi = v11197;

    // 0x142ab1142: mov r10, r8
    r10 = v11197;

    // 0x142ab1145: xor rdi, rdx
    rdi = v11324;

    // 0x142ab114c: mov rcx, rdi
    rcx = v11337;

    // 0x142ab1153: mov rax, rdi
    rax = v11337;

    // 0x142ab1171: mov r9, r10
    r9 = v11328;

    // 0x142ab1174: xor r9, r8
    r9 = v11384;

    // 0x142ab117b: mov rcx, r9
    rcx = v11395;

    // 0x142ab1182: mov rdi, r9
    rdi = v11395;

    // 0x142ab11ad: mov r8, r10
    r8 = v11328;

    // 0x142ab11b7: xor r8, rsi
    r8 = v11452;

    // 0x142ab11be: mov rcx, r8
    rcx = v11474;

    // 0x142ab11c5: mov r9, r8
    r9 = v11474;

    // 0x142ab11f3: mov r13, qword ptr [rbp - 0xb0]
    r13 = v9783;

    // 0x142ab1215: mov r8, r10
    r8 = v11328;

    // 0x142ab1218: xor r8, rsi
    r8 = v11572;

    // 0x142ab121f: mov rcx, r8
    rcx = v11583;

    // 0x142ab1226: mov r9, r8
    r9 = v11583;

    // 0x142ab125d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9463;

    // 0x142ab1261: xor rdi, rax
    rdi = v11660;

    // 0x142ab1268: mov rcx, rdi
    rcx = v11671;

    // 0x142ab126f: mov rdx, rdi
    rdx = v11671;

    // 0x142ab1284: mov rcx, rdx
    rcx = v11711;

    // 0x142ab128e: mov rbx, qword ptr [rbp - 0x50]
    rbx = v9802;

    // 0x142ab1294: mov r14, qword ptr [rbp - 0x80]
    r14 = v10390;

    // 0x142ab12a5: sub rdx, rsi
    rdx = v11744;

    // 0x142ab12bd: mov rax, qword ptr [rbp - 0xc0]
    rax = v9883;

    // 0x142ab12c4: add rax, rsi
    rax = v11779;

    // 0x142ab12cb: add rsi, rdx
    rsi = v11775;

    // 0x142ab12ce: mov rax, rcx
    rax = v11718;

    // 0x142ab12d1: sub rax, rsi
    rax = v11808;

    // 0x142ab12eb: mov r11, qword ptr [rbp - 0x38]
    r11 = v9935;

    // 0x142ab12ef: mov r8, r11
    r8 = v11830;

    // 0x142ab12f2: xor r8, rdi
    r8 = t66;

    // 0x142ab12f5: imul r8, rdi
    r8 = t67;

    // 0x142ab12f9: mov rcx, r8
    rcx = v11841;

    // 0x142ab12fc: shr rcx, 0x3c
    rcx = t68;

    // 0x142ab1300: mov rax, r8
    rax = v11841;

    // 0x142ab1303: shr rax, 0x20
    rax = t69;

    // 0x142ab1307: shr rax, cl
    rax = t70;

    // 0x142ab1314: mov r10, r11
    r10 = v11830;

    // 0x142ab1317: mov r12, r11
    r12 = v11830;

    // 0x142ab131a: xor r10, r9
    r10 = t71;

    // 0x142ab131d: imul r10, r9
    r10 = t72;

    // 0x142ab1321: mov rcx, r10
    rcx = v11883;

    // 0x142ab1324: shr rcx, 0x3c
    rcx = t73;

    // 0x142ab1328: mov r11, r10
    r11 = v11883;

    // 0x142ab132b: shr r11, 0x20
    r11 = t74;

    // 0x142ab132f: shr r11, cl
    r11 = t75;

    // 0x142ab1332: xor rax, r8
    rax = t76;

    // 0x142ab1335: imul rax, rdi
    rax = t77;

    // 0x142ab1339: xor r11, r10
    r11 = t78;

    // 0x142ab133c: imul r11, r9
    r11 = t79;

    // 0x142ab1340: xor r11, rax
    r11 = t80;

    // 0x142ab134d: xor rdi, r11
    rdi = t81;

    // 0x142ab135a: mov r9, r12
    r9 = v11874;

    // 0x142ab135d: xor r9, r8
    r9 = t82;

    // 0x142ab1360: imul r9, r8
    r9 = t83;

    // 0x142ab1364: mov rcx, r9
    rcx = v11961;

    // 0x142ab1367: shr rcx, 0x3c
    rcx = t84;

    // 0x142ab136b: mov r10, r9
    r10 = v11961;

    // 0x142ab136e: shr r10, 0x20
    r10 = t85;

    // 0x142ab1372: shr r10, cl
    r10 = t86;

    // 0x142ab1375: xor r10, r9
    r10 = t87;

    // 0x142ab1378: imul r10, r8
    r10 = t88;

    // 0x142ab137c: xor r10, rax
    r10 = t89;

    // 0x142ab1389: xor r9, r10
    r9 = t90;

    // 0x142ab1396: mov r10, r12
    r10 = v11874;

    // 0x142ab1399: xor r10, r8
    r10 = t91;

    // 0x142ab139c: imul r10, r8
    r10 = t92;

    // 0x142ab13a0: mov rcx, r10
    rcx = v12028;

    // 0x142ab13a3: shr rcx, 0x3c
    rcx = t93;

    // 0x142ab13a7: mov r11, r10
    r11 = v12028;

    // 0x142ab13aa: shr r11, 0x20
    r11 = t94;

    // 0x142ab13ae: shr r11, cl
    r11 = t95;

    // 0x142ab13b1: or r9, rdi
    r9 = t96;

    // 0x142ab13b4: xor r11, r10
    r11 = t97;

    // 0x142ab13b7: imul r11, r8
    r11 = t98;

    // 0x142ab13bb: xor r11, rax
    r11 = t99;

    // 0x142ab13c8: xor rcx, r11
    rcx = t100;

    // 0x142ab13cb: mov rdi, qword ptr [rbp - 0x30]
    rdi = v9742;

    // 0x142ab13cf: mov r10, rbx
    r10 = v11731;

    // 0x142ab13e0: or rcx, r9
    rcx = t101;

    // 0x142ab13e3: sete r11b
    r11 = t102;

    // 0x142ab13f1: mov r8, r12
    r8 = v11874;

    // 0x142ab13f4: xor r8, rdi
    r8 = t103;

    // 0x142ab13f7: imul r8, rdi
    r8 = t104;

    // 0x142ab13fb: mov rcx, r8
    rcx = v12144;

    // 0x142ab13fe: shr rcx, 0x3c
    rcx = t105;

    // 0x142ab1402: mov r9, r8
    r9 = v12144;

    // 0x142ab1405: shr r9, 0x20
    r9 = t106;

    // 0x142ab1409: shr r9, cl
    r9 = t107;

    // 0x142ab140c: xor r9, r8
    r9 = t108;

    // 0x142ab140f: imul r9, rdi
    r9 = t109;

    // 0x142ab1413: xor r9, rax
    r9 = t110;

    // 0x142ab141d: add rsi, r15
    rsi = v12113;

    // 0x142ab1420: mov rbx, r15
    rbx = v12113;

    // 0x142ab1423: mov rax, r9
    rax = v12184;

    // 0x142ab1426: sub rax, rsi
    rax = v12212;

    // 0x142ab1433: add rdi, rax
    rdi = t111;

    // 0x142ab144b: sub r10, rsi
    r10 = v12254;

    // 0x142ab144e: sub r10, rdi
    r10 = v12256;

    // 0x142ab145b: mov r12, qword ptr [rbp - 0x28]
    r12 = v9352;

    // 0x142ab145f: mov r8, r12
    r8 = v12274;

    // 0x142ab1462: xor r8, rax
    r8 = v12272;

    // 0x142ab1469: mov rcx, r8
    rcx = v12285;

    // 0x142ab1470: mov r9, r8
    r9 = v12285;

    // 0x142ab149a: mov r8, r9
    r8 = v12325;

    // 0x142ab149d: sub r8, rsi
    r8 = v12369;

    // 0x142ab14a0: sub r8, rdi
    r8 = v12371;

    // 0x142ab14a3: sub r8, r10
    r8 = v12379;

    // 0x142ab14b0: mov r14, r12
    r14 = v12274;

    // 0x142ab14b3: xor r14, r11
    r14 = v12395;

    // 0x142ab14ba: mov rcx, r14
    rcx = v12406;

    // 0x142ab14c1: mov rax, r14
    rax = v12406;

    // 0x142ab14e9: mov r11, r12
    r11 = v12274;

    // 0x142ab14ec: xor r11, r8
    r11 = v12456;

    // 0x142ab14f3: mov rcx, r11
    rcx = v12467;

    // 0x142ab14fa: mov r14, r11
    r14 = v12467;

    // 0x142ab150b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11203;

    // 0x142ab1516: mov r15, r13
    r15 = v11539;

    // 0x142ab1534: mov r13, r8
    r13 = v12557;

    // 0x142ab1548: mov r11, r12
    r11 = v12274;

    // 0x142ab154b: xor r11, r8
    r11 = v12572;

    // 0x142ab1552: mov rcx, r11
    rcx = v12583;

    // 0x142ab1559: mov r14, r11
    r14 = v12583;

    // 0x142ab159b: mov r14, r12
    r14 = v12274;

    // 0x142ab159e: xor r14, r8
    r14 = v12667;

    // 0x142ab15a5: mov rcx, r14
    rcx = v12678;

    // 0x142ab15ac: mov r15, r14
    r15 = v12678;

    // 0x142ab15d7: mov r8, qword ptr [rbp - 0x68]
    r8 = v10502;

    // 0x142ab15f0: mov r8, qword ptr [rbp - 0x60]
    r8 = v10571;

    // 0x142ab1603: mov r8, qword ptr [rbp - 8]
    r8 = v11034;

    // 0x142ab1607: lea rcx, [r8 + rcx]
    rcx = v12769;

    // 0x142ab160b: mov r8, qword ptr [rbp - 0x58]
    r8 = v11541;

    // 0x142ab162b: mov r15, rcx
    r15 = v12799;

    // 0x142ab1638: mov r14, r12
    r14 = v12274;

    // 0x142ab163b: xor r14, r11
    r14 = v12808;

    // 0x142ab1642: mov rcx, r14
    rcx = v12819;

    // 0x142ab1649: mov r13, r14
    r13 = v12819;

    // 0x142ab1661: mov rax, r13
    rax = v12859;

    // 0x142ab1664: sub rax, rsi
    rax = v12877;

    // 0x142ab1667: sub rax, rdi
    rax = v12879;

    // 0x142ab166a: sub rax, r10
    rax = v12887;

    // 0x142ab166d: sub rax, r9
    rax = v12895;

    // 0x142ab167d: add rdx, qword ptr [rbp - 0x48]
    rdx = v11781;

    // 0x142ab1681: add rdx, rbx
    rdx = v12921;

    // 0x142ab1684: add rdx, rdi
    rdx = v12929;

    // 0x142ab1687: add rdx, r10
    rdx = v12937;

    // 0x142ab168a: add rdx, r9
    rdx = v12945;

    // 0x142ab1691: mov r14, r15
    r14 = v12806;

    // 0x142ab1698: add rdx, rcx
    rdx = v12953;

    // 0x142ab16a5: mov rbx, qword ptr [rbp - 0x78]
    rbx = v9896;

    // 0x142ab16a9: imul rax, rbx
    rax = t112;

    // 0x142ab16ad: mov r13, qword ptr [rbp - 0xa8]
    r13 = v11762;

    // 0x142ab16b4: mov rdi, r13
    rdi = v12994;

    // 0x142ab16d7: add rdi, rax
    rdi = v12990;

    // 0x142ab16e8: imul rax, rbx
    rax = t113;

    // 0x142ab16ec: add rax, r9
    rax = v13026;

    // 0x142ab16ef: mov r12, qword ptr [rbp - 0x30]
    r12 = v12095;

    // 0x142ab16f7: imul rcx, rbx
    rcx = t114;

    // 0x142ab16fb: sub r9, rax
    r9 = v13004;

    // 0x142ab16fe: add rcx, r9
    rcx = v13044;

    // 0x142ab1701: mov r10, rcx
    r10 = v13056;

    // 0x142ab1709: imul rsi, rbx
    rsi = t115;

    // 0x142ab171b: add rsi, r9
    rsi = v13070;

    // 0x142ab171e: sub rsi, r10
    rsi = v13080;

    // 0x142ab1721: add rsi, r11
    rsi = t116;

    // 0x142ab1729: sub rcx, r10
    rcx = v13056;

    // 0x142ab172c: sub rcx, rsi
    rcx = v13108;

    // 0x142ab1739: imul r11, rbx
    r11 = t117;

    // 0x142ab173d: add r11, r9
    r11 = v13126;

    // 0x142ab1740: add rax, rdi
    rax = v13014;

    // 0x142ab1743: sub r11, r10
    r11 = v13130;

    // 0x142ab1746: add rax, r10
    rax = v13138;

    // 0x142ab1749: mov r15, qword ptr [rbp - 0x18]
    r15 = v12509;

    // 0x142ab1751: sub r11, rcx
    r11 = v13146;

    // 0x142ab1754: sub r11, rsi
    r11 = v13168;

    // 0x142ab1757: add rax, rsi
    rax = v13154;

    // 0x142ab175a: add rax, rcx
    rax = v13184;

    // 0x142ab1761: add rax, r11
    rax = v13192;

    // 0x142ab177c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v9313;

    // 0x142ab1794: mov rbx, qword ptr [rbp - 0x120]
    rbx = v9909;

    // 0x142ab179b: imul rax, rbx
    rax = t118;

    // 0x142ab179f: mov rdx, r13
    rdx = v12994;

    // 0x142ab17c2: add rdx, rax
    rdx = v13269;

    // 0x142ab17cf: mov r14, qword ptr [rbp - 0xf8]
    r14 = v9350;

    // 0x142ab17e4: mov r10, rbx
    r10 = v13267;

    // 0x142ab17e7: imul r10, rax
    r10 = t119;

    // 0x142ab17eb: add rdi, r10
    rdi = t120;

    // 0x142ab17f8: add rcx, rdi
    rcx = t121;

    // 0x142ab1809: add r11, r10
    r11 = t122;

    // 0x142ab1816: add rdi, r11
    rdi = t123;

    // 0x142ab181c: imul rax, rbx
    rax = t124;

    // 0x142ab1820: imul rbx, r9
    rbx = t125;

    // 0x142ab1824: add rcx, rsi
    rcx = v13325;

    // 0x142ab1827: mov r9, r12
    r9 = v13038;

    // 0x142ab182e: sub rsi, rcx
    rsi = v13281;

    // 0x142ab1831: add rdi, rsi
    rdi = v13349;

    // 0x142ab1834: add rax, rsi
    rax = v13364;

    // 0x142ab1837: add rbx, rsi
    rbx = v13368;

    // 0x142ab183a: add rcx, rdx
    rcx = v13291;

    // 0x142ab183d: mov r10, qword ptr [rbp - 0x10]
    r10 = v12232;

    // 0x142ab1845: sub rax, rdi
    rax = v13402;

    // 0x142ab1848: mov rsi, rbx
    rsi = v13410;

    // 0x142ab184b: sub rsi, rdi
    rsi = v13440;

    // 0x142ab184e: add rcx, rdi
    rcx = v13418;

    // 0x142ab1851: mov rdx, rax
    rdx = v13432;

    // 0x142ab1854: mov rdi, qword ptr [rbp - 0x20]
    rdi = v12352;

    // 0x142ab185c: sub rsi, rdx
    rsi = v13442;

    // 0x142ab185f: sub rax, rdx
    rax = v13432;

    // 0x142ab1862: add rcx, rdx
    rcx = v13450;

    // 0x142ab1865: mov rdx, r15
    rdx = v13162;

    // 0x142ab186c: sub rax, rsi
    rax = v13474;

    // 0x142ab186f: add rcx, rsi
    rcx = v13482;

    // 0x142ab1872: mov r15, qword ptr [rbp - 8]
    r15 = v12806;

    // 0x142ab187a: add rcx, rax
    rcx = v13504;

    // 0x142ab187d: mov r12, qword ptr [rbp - 0x88]
    r12 = v9313;

    // 0x142ab1889: mov rcx, qword ptr [rbp - 0x128]
    rcx = v9922;

    // 0x142ab1890: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v12739;

    // 0x142ab1897: sub rcx, rsi
    rcx = v13539;

    // 0x142ab189a: mov rax, rdi
    rax = v13460;

    // 0x142ab189d: mov rbx, rdi
    rbx = v13460;

    // 0x142ab18a0: or rax, r13
    rax = v12994;

    // 0x142ab18a3: or rax, r15
    rax = v13512;

    // 0x142ab18a6: or rax, r10
    rax = v13426;

    // 0x142ab18a9: or rax, rdx
    rax = v13490;

    // 0x142ab18ac: mov r14, rdx
    r14 = v13490;

    // 0x142ab18af: or rax, r9
    rax = v13380;

    // 0x142ab18b2: mov r11, r9
    r11 = v13380;

    // 0x142ab18b9: add rcx, rsi
    rcx = v13541;

    // 0x142ab18c1: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9935;

    // 0x142ab18c5: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v11328;

    // 0x142ab18cc: sub rcx, rdx
    rcx = v13617;

    // 0x142ab18d3: add rcx, rdx
    rcx = v13619;

    // 0x142ab18da: mov r12, qword ptr [rbp - 0x80]
    r12 = v10390;

    // 0x142ab18f1: mov r9, qword ptr [rbp - 0x28]
    r9 = v9352;

    // 0x142ab1903: or rdx, rsi
    rdx = v13686;

    // 0x142ab1910: mov rcx, r9
    rcx = v13673;

    // 0x142ab192c: mov rdi, rcx
    rdi = v13713;

    // 0x142ab1933: add rdx, rdi
    rdx = v13688;

    // 0x142ab1943: add rdx, rsi
    rdx = v13727;

    // 0x142ab1946: sub r8, rsi
    r8 = v13747;

    // 0x142ab1949: sub r9, rsi
    r9 = v13755;

    // 0x142ab194c: add rsi, rdi
    rsi = v13723;

    // 0x142ab194f: sub rcx, rsi
    rcx = v13713;

    // 0x142ab1956: add rdx, r8
    rdx = v13763;

    // 0x142ab1959: sub r9, r8
    r9 = v13779;

    // 0x142ab195c: sub rcx, r8
    rcx = v13795;

    // 0x142ab195f: mov rsi, r9
    rsi = v13815;

    // 0x142ab1966: add rdx, rsi
    rdx = v13807;

    // 0x142ab1969: sub rcx, rsi
    rcx = v13823;

    // 0x142ab196c: sub r9, rsi
    r9 = v13815;

    // 0x142ab1973: add rdx, rcx
    rdx = v13837;

    // 0x142ab1976: mov rsi, r9
    rsi = v13853;

    // 0x142ab1979: sub rsi, rcx
    rsi = v13873;

    // 0x142ab1980: add rsi, rdx
    rsi = v13865;

    // 0x142ab1987: mov rcx, qword ptr [rbp - 0x90]
    rcx = v9961;

    // 0x142ab198e: mov rdx, qword ptr [rbp - 0x100]
    rdx = v11167;

    // 0x142ab1995: sub rcx, rdx
    rcx = v13906;

    // 0x142ab199c: add rcx, rdx
    rcx = v13908;

    // 0x142ab19a6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9974;

    // 0x142ab19aa: mov rdx, qword ptr [rbp - 0x108]
    rdx = v11152;

    // 0x142ab19b1: sub rcx, rdx
    rcx = v13941;

    // 0x142ab19b8: add rcx, rdx
    rcx = v13943;

    // 0x142ab19bf: mov rcx, qword ptr [rbp - 0x98]
    rcx = v9987;

    // 0x142ab19c6: mov rdx, qword ptr [rbp - 0x110]
    rdx = v11182;

    // 0x142ab19cd: sub rcx, rdx
    rcx = v13976;

    // 0x142ab19d4: add rcx, rdx
    rcx = v13978;

    // 0x142ab19e8: mov r15, qword ptr [rbp - 0x130]
    r15 = v10013;

    // 0x142ab19fd: mov rax, r15
    rax = v14013;

    // 0x142ab1a03: mov rdi, rax
    rdi = v14023;

    // 0x142ab1a06: add rdx, rsi
    rdx = v14015;

    // 0x142ab1a09: mov r13, qword ptr [rbp - 0xb8]
    r13 = v10000;

    // 0x142ab1a14: add rcx, rdx
    rcx = v14030;

    // 0x142ab1a1d: mov r8, qword ptr [rbp - 0x50]
    r8 = v9802;

    // 0x142ab1a24: mov r9, r8
    r9 = v14063;

    // 0x142ab1a35: mov rax, r8
    rax = v14072;

    // 0x142ab1a3b: mov r11, rax
    r11 = v14080;

    // 0x142ab1a48: mov rax, r8
    rax = v14072;

    // 0x142ab1a4f: add rdx, rax
    rdx = v14091;

    // 0x142ab1a56: mov r10, r9
    r10 = v14103;

    // 0x142ab1a5d: add r10, rdx
    r10 = v14095;

    // 0x142ab1a60: add r11, rdi
    r11 = v14028;

    // 0x142ab1a70: mov rax, r15
    rax = v14013;

    // 0x142ab1a76: mov rdi, rax
    rdi = v14141;

    // 0x142ab1a87: add rdx, rax
    rdx = v14150;

    // 0x142ab1a8e: add rcx, rdx
    rcx = v14154;

    // 0x142ab1aa9: mov rax, r8
    rax = v14072;

    // 0x142ab1aaf: mov r13, rax
    r13 = v14184;

    // 0x142ab1ab2: add rdx, rsi
    rdx = v14176;

    // 0x142ab1ab9: add r9, rdx
    r9 = v14191;

    // 0x142ab1abc: add rdi, rax
    rdi = v14184;

    // 0x142ab1ac2: mov rax, qword ptr [rbp - 0x138]
    rax = v9727;

    // 0x142ab1ad2: mov r8, rax
    r8 = v14236;

    // 0x142ab1add: add r11, rax
    r11 = v14249;

    // 0x142ab1ae0: mov r12, rax
    r12 = v14249;

    // 0x142ab1aea: mov rax, r15
    rax = v14013;

    // 0x142ab1afa: add rdx, r14
    rdx = v14271;

    // 0x142ab1afd: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v10000;

    // 0x142ab1b08: add rsi, rdx
    rsi = v14284;

    // 0x142ab1b0b: add rax, r13
    rax = v14189;

    // 0x142ab1b11: mov r13, qword ptr [rbp - 0x88]
    r13 = v9313;

    // 0x142ab1b18: mov rdx, qword ptr [rbp - 0x38]
    rdx = v13633;

    // 0x142ab1b23: sub rax, r12
    rax = v14306;

    // 0x142ab1b26: sbb rsi, r8
    rsi = v14314;

    // 0x142ab1b29: mov r9, rsi
    r9 = v14345;

    // 0x142ab1b2c: mov r14, rsi
    r14 = v14345;

    // 0x142ab1b2f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v12232;

    // 0x142ab1b37: mov rsi, rax
    rsi = v14337;

    // 0x142ab1b3e: add r11, rsi
    r11 = v14365;

    // 0x142ab1b44: mov r15, qword ptr [rbp - 0xb0]
    r15 = v9783;

    // 0x142ab1b4e: sub rdi, r12
    rdi = v14211;

    // 0x142ab1b51: sbb rcx, r8
    rcx = v14219;

    // 0x142ab1b54: sub rdi, rsi
    rdi = v14394;

    // 0x142ab1b57: sbb rcx, r9
    rcx = v14402;

    // 0x142ab1b5a: mov rdx, rcx
    rdx = v14418;

    // 0x142ab1b65: add r11, rbx
    r11 = v14432;

    // 0x142ab1b6b: mov r12, r13
    r12 = v14322;

    // 0x142ab1b6e: mov r8, qword ptr [rbp - 0x28]
    r8 = v13887;

    // 0x142ab1b79: sub rax, rsi
    rax = v14337;

    // 0x142ab1b7c: sbb r14, r9
    r14 = v14355;

    // 0x142ab1b7f: mov rsi, qword ptr [rbp - 0x90]
    rsi = v13922;

    // 0x142ab1b8d: sub rax, rbx
    rax = v14467;

    // 0x142ab1b90: sbb r14, rdx
    r14 = v14475;

    // 0x142ab1b93: mov rsi, qword ptr [rbp - 0x40]
    rsi = v13957;

    // 0x142ab1b9e: mov r13, qword ptr [rbp - 0x18]
    r13 = v12509;

    // 0x142ab1baa: add r11, rax
    r11 = v14531;

    // 0x142ab1bba: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v12557;

    // 0x142ab1bc7: sub rdi, rbx
    rdi = v14410;

    // 0x142ab1bca: sbb rcx, rdx
    rcx = v14418;

    // 0x142ab1bcd: sub rdi, rax
    rdi = v14576;

    // 0x142ab1bd0: sbb rcx, r14
    rcx = v14584;

    // 0x142ab1bdb: add rdi, r11
    rdi = v14535;

    // 0x142ab1be1: mov rax, qword ptr [rbp - 0x98]
    rax = v13992;

    // 0x142ab1c00: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v9883;

    // 0x142ab1c07: mov r8, qword ptr [rbp - 0x60]
    r8 = v12756;

    // 0x142ab1c0b: sub rsi, r8
    rsi = v14667;

    // 0x142ab1c1b: mov r9, qword ptr [rbp - 0xa8]
    r9 = v11762;

    // 0x142ab1c26: add r8, rax
    r8 = v14691;

    // 0x142ab1c29: sub rsi, rax
    rsi = v14671;

    // 0x142ab1c40: mov r10, qword ptr [rbp - 0x30]
    r10 = v12095;

    // 0x142ab1c48: add r8, rax
    r8 = v14731;

    // 0x142ab1c4b: sub rsi, rax
    rsi = v14703;

    // 0x142ab1c58: add rax, qword ptr [rbp - 0xf0]
    rax = t126;

    // 0x142ab1c5f: add rax, rsi
    rax = t127;

    // 0x142ab1c62: mov r14, qword ptr [rbp - 0x10]
    r14 = v12232;

    // 0x142ab1c6a: mov rcx, rsi
    rcx = v14743;

    // 0x142ab1c6d: sub rcx, rax
    rcx = v14775;

    // 0x142ab1c7d: mov rbx, qword ptr [rbp - 0x20]
    rbx = v12352;

    // 0x142ab1c85: mov rcx, qword ptr [rbp - 0x70]
    rcx = v12325;

    // 0x142ab1c8c: sub rcx, rax
    rcx = v14803;

    // 0x142ab1c8f: sub rcx, rdx
    rcx = v14811;

    // 0x142ab1c92: mov rdi, rcx
    rdi = v14819;

    // 0x142ab1ca6: mov rdi, r8
    rdi = v14735;

    // 0x142ab1ca9: add rdi, rax
    rdi = v14771;

    // 0x142ab1cac: sub rsi, rax
    rsi = v14839;

    // 0x142ab1caf: add rdi, rdx
    rdi = v14797;

    // 0x142ab1cb2: sub rsi, rdx
    rsi = v14857;

    // 0x142ab1cb9: add rdi, rcx
    rdi = v14881;

    // 0x142ab1cbc: sub rsi, rcx
    rsi = v14873;

    // 0x142ab1ccc: mov r11, qword ptr [rbp - 8]
    r11 = v12806;

    // 0x142ab1cd4: add rax, rdi
    rax = v14885;

    // 0x142ab1d0c: mov r8, qword ptr [rbp - 0x140]
    r8 = v9948;

    // 0x142ab1d22: mov rax, r9
    rax = v14689;

    // 0x142ab1d3d: add rcx, r9
    rcx = v15005;

    // 0x142ab1d44: sub r9, rcx
    r9 = v15001;

    // 0x142ab1d51: lea rdx, [r9 + r10]
    rdx = v15027;

    // 0x142ab1d59: sub r9, rdx
    r9 = v15019;

    // 0x142ab1d66: lea rdi, [r9 + rsi]
    rdi = v15043;

    // 0x142ab1d72: sub r9, rdi
    r9 = v15035;

    // 0x142ab1d75: add r10, r9
    r10 = v15027;

    // 0x142ab1d7c: sub r9, r10
    r9 = v15055;

    // 0x142ab1d7f: add r9, rsi
    r9 = v15043;

    // 0x142ab1d86: add rax, r8
    rax = v14968;

    // 0x142ab1d89: add rax, rcx
    rax = v15095;

    // 0x142ab1d8c: add rax, rdx
    rax = v15103;

    // 0x142ab1d8f: add rax, rdi
    rax = v15111;

    // 0x142ab1d92: add rax, r10
    rax = v15119;

    // 0x142ab1d95: add rax, r9
    rax = v15127;

    // 0x142ab1db0: pop rbp
    rbp = v9323;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v14947;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v14978;

    // 0x14038d65a: mov rsp, r12
    rsp = v14452;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t128;
    zmm0 = t129;
    zmm0 = t130;
    zmm0 = t131;
    zmm0 = t132;
    zmm0 = t133;

    // 0x14038d691: mov r12, rsp
    r12 = v15977;

    // 0x1406d158e: mov rbp, rsp
    rbp = v16069;

    // 0x1406d1591: sub rsp, 0x970
    rsp = 0x7fff001fe560;

    // 0x1406d1598: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1406d15a0: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v16030;

    // 0x1406d15eb: mov r13, rcx
    r13 = v16152;

    // 0x1406d15ee: mov rdi, rcx
    rdi = v16152;

    // 0x1406d15f8: mov rsi, rdx
    rsi = v16091;

    // 0x1406d1602: add rdx, 0x60
    rdx = t134;

    // 0x1406d1606: shr rsi, 0x26
    rsi = t135;

    // 0x1406d1614: and rdx, rax
    rdx = t136;

    // 0x1406d161b: adc esi, 0
    rsi = t137;

    // 0x1406d162d: shl rsi, 0x26
    rsi = t138;

    // 0x1406d1631: sub rdx, rdi
    rdx = t139;

    // 0x1406d1644: mov r8, rdi
    r8 = v16259;

    // 0x1406d1647: mov r14, rdi
    r14 = v16259;

    // 0x1406d1651: mov rcx, r8
    rcx = v16276;

    // 0x1406d1658: mov rdi, r8
    rdi = v16276;

    // 0x1406d166c: mov r10, r14
    r10 = v16267;

    // 0x1406d1676: mov rcx, r10
    rcx = v16316;

    // 0x1406d167d: mov rbx, r10
    rbx = v16316;

    // 0x1406d1687: add rdx, rsi
    rdx = t140;

    // 0x1406d16b2: mov rdi, r14
    rdi = v16267;

    // 0x1406d16bc: mov rcx, rdi
    rcx = v16402;

    // 0x1406d16c3: mov r9, rdi
    r9 = v16402;

    // 0x1406d1705: mov r8, r14
    r8 = v16267;

    // 0x1406d170f: mov rcx, r8
    rcx = v16507;

    // 0x1406d1716: mov r9, r8
    r9 = v16507;

    // 0x1406d1752: mov r8, r14
    r8 = v16267;

    // 0x1406d175c: mov rcx, r8
    rcx = v16596;

    // 0x1406d1763: mov rsi, r8
    rsi = v16596;

    // 0x1406d1777: mov r10, r14
    r10 = v16267;

    // 0x1406d1781: mov rcx, r10
    rcx = v16636;

    // 0x1406d1788: mov r11, r10
    r11 = v16636;

    // 0x1406d17ba: mov r9, r14
    r9 = v16267;

    // 0x1406d17c4: mov rcx, r9
    rcx = v16714;

    // 0x1406d17cb: mov r10, r9
    r10 = v16714;

    // 0x1406d17ee: mov rcx, rdi
    rcx = v16763;

    // 0x1406d1801: mov r10, r14
    r10 = v16267;

    // 0x1406d1804: mov r15, r14
    r15 = v16267;

    // 0x1406d1815: mov rcx, r10
    rcx = v16812;

    // 0x1406d181c: mov r11, r10
    r11 = v16812;

    // 0x1406d184e: add rsi, r13
    rsi = v16158;

    // 0x1406d1851: mov r10, qword ptr [rbp - 0xc0]
    r10 = v16137;

    // 0x1406d1863: mov rdx, qword ptr [r12]
    rdx = v16009;

    // 0x1406d186e: mov rdx, qword ptr [r12 + 8]
    rdx = v13204;

    // 0x1406d187a: mov rdx, qword ptr [r12 + 0x30]
    rdx = v13518;

    // 0x1406d18bf: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v8203;

    // 0x1406d18ce: mov rdx, qword ptr [r12 + 0x100]
    rdx = v8454;

    // 0x1406d192b: mov rdx, r9
    rdx = v17098;

    // 0x1406d193f: mov rsi, r11
    rsi = v17132;

    // 0x1406d1942: sub rsi, r9
    rsi = v17134;

    // 0x1406d1956: or r8, rax
    r8 = v17169;

    // 0x1406d1960: imul r8, rsi
    r8 = v17136;

    // 0x1406d196b: mov r14, r9
    r14 = v17098;

    // 0x1406d1982: mov rdi, r9
    rdi = v17098;

    // 0x1406d198e: mov r13, rdi
    r13 = v17227;

    // 0x1406d199f: add rsi, rcx
    rsi = v17272;

    // 0x1406d19b8: lea r9, [rdi + r15]
    r9 = v17301;

    // 0x1406d19c6: mov r8, r9
    r8 = v17319;

    // 0x1406d19c9: mov r10, r9
    r10 = v17319;

    // 0x1406d19d3: mov rcx, r8
    rcx = v17334;

    // 0x1406d19da: mov r9, r8
    r9 = v17334;

    // 0x1406d19e7: mov r11, r9
    r11 = v17363;

    // 0x1406d19f4: mov r9, r10
    r9 = v17325;

    // 0x1406d19f7: mov r15, r10
    r15 = v17325;

    // 0x1406d1a01: mov rcx, r9
    rcx = v17385;

    // 0x1406d1a08: mov r10, r9
    r10 = v17385;

    // 0x1406d1a44: mov r9, r15
    r9 = v17376;

    // 0x1406d1a47: mov r12, r15
    r12 = v17376;

    // 0x1406d1a58: mov rcx, r9
    rcx = v17487;

    // 0x1406d1a5f: mov r10, r9
    r10 = v17487;

    // 0x1406d1a73: mov r15, r11
    r15 = v17414;

    // 0x1406d1a8f: mov r11, rcx
    r11 = v17563;

    // 0x1406d1aa3: mov r9, r12
    r9 = v17467;

    // 0x1406d1aad: mov rcx, r9
    rcx = v17589;

    // 0x1406d1ab4: mov r10, r9
    r10 = v17589;

    // 0x1406d1ae9: mov r8, r9
    r8 = v17631;

    // 0x1406d1afd: mov r11, qword ptr [rbp - 0x60]
    r11 = v16158;

    // 0x1406d1b01: add rsi, r11
    rsi = v17696;

    // 0x1406d1b04: mov r10, qword ptr [rbp - 0xc0]
    r10 = v16137;

    // 0x1406d1b16: movdqu xmm0, xmmword ptr [rsi + rax]
    zmm0 = 0x0;

    // 0x1406d1b5c: add rsi, r11
    rsi = v17696;

    // 0x1406d1b63: movdqu xmm1, xmmword ptr [rsi + rax]
    zmm1 = 0x0;

    // 0x1406d1b68: mov rsi, rax
    rsi = v17712;

    // 0x1406d1b6b: mov rax, qword ptr [rbp - 0x1c0]
    rax = v17098;

    // 0x1406d1b8e: or r13, rax
    r13 = v17807;

    // 0x1406d1baf: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x1406d1bb4: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x1406d1c6d: mov rax, r13
    rax = v17915;

    // 0x1406d1c80: mov rax, r8
    rax = v18240;

    // 0x1406d1c87: mov rdx, r15
    rdx = v17926;

    // 0x1406d1c97: mov rdx, rdi
    rdx = v18271;

    // 0x1406d1caa: mov r10, rax
    r10 = v18305;

    // 0x1406d1cc3: mov rax, r13
    rax = v17915;

    // 0x1406d1cd1: mov r9, r8
    r9 = v18240;

    // 0x1406d1cd8: mov rax, r15
    rax = v17926;

    // 0x1406d1ce6: mov rcx, rdi
    rcx = v18271;

    // 0x1406d1d2b: mov rax, r13
    rax = v17915;

    // 0x1406d1d39: mov r11, r8
    r11 = v18240;

    // 0x1406d1d40: mov rax, r15
    rax = v17926;

    // 0x1406d1d4e: mov r14, rdi
    r14 = v18271;

    // 0x1406d1da9: mov r9, rax
    r9 = v18721;

    // 0x1406d1de3: mov r12, rdi
    r12 = v18271;

    // 0x1406d1deb: mov r11, rax
    r11 = v18817;

    // 0x1406d1e0d: mov r10, rax
    r10 = v18868;

    // 0x1406d1eeb: mov r9, rax
    r9 = v19227;

    // 0x1406d1f1d: mov r10, rax
    r10 = v19304;

    // 0x1406d1f2f: mov rdi, rcx
    rdi = v19326;

    // 0x1406d1f56: mov r11, rdi
    r11 = v19335;

    // 0x1406d1fe7: mov rax, r13
    rax = v17915;

    // 0x1406d1ff5: mov rdx, r15
    rdx = v17926;

    // 0x1406d200a: mov rcx, rax
    rcx = v19679;

    // 0x1406d2018: or rsi, rcx
    rsi = v19694;

    // 0x1406d2020: mov rcx, r13
    rcx = v17915;

    // 0x1406d2027: mov r10, rcx
    r10 = v19725;

    // 0x1406d2031: mov rcx, r15
    rcx = v17926;

    // 0x1406d2038: mov r11, rcx
    r11 = v19747;

    // 0x1406d207c: or rsi, r10
    rsi = v19830;

    // 0x1406d2082: mov rax, r13
    rax = v17915;

    // 0x1406d2089: mov r10, rax
    r10 = v19862;

    // 0x1406d2093: mov rax, r15
    rax = v17926;

    // 0x1406d20f1: or rsi, rcx
    rsi = v20014;

    // 0x1406d20f4: mov rax, r12
    rax = v18815;

    // 0x1406d2102: mov rdi, r8
    rdi = v18240;

    // 0x1406d2111: mov rcx, rax
    rcx = v20076;

    // 0x1406d2114: mov rdx, rax
    rdx = v20076;

    // 0x1406d2128: or rsi, rcx
    rsi = v20082;

    // 0x1406d212b: mov rcx, r12
    rcx = v18815;

    // 0x1406d2141: mov rcx, r15
    rcx = v17926;

    // 0x1406d214f: mov rcx, r13
    rcx = v17915;

    // 0x1406d2176: mov rdi, r13
    rdi = v17915;

    // 0x1406d217e: mov rcx, r15
    rcx = v17926;

    // 0x1406d218c: mov rcx, r13
    rcx = v17915;

    // 0x1406d21c4: mov rdx, rdi
    rdx = v20224;

    // 0x1406d21ed: or rsi, r14
    rsi = v20367;

    // 0x1406d21f4: mov r14, r12
    r14 = v18815;

    // 0x1406d21fb: mov rax, r13
    rax = v17915;

    // 0x1406d220a: mov rdi, r15
    rdi = v17926;

    // 0x1406d2218: mov r9, r13
    r9 = v17915;

    // 0x1406d221b: mov rdi, r13
    rdi = v17915;

    // 0x1406d2286: or rsi, rcx
    rsi = v20589;

    // 0x1406d2289: mov rax, r12
    rax = v18815;

    // 0x1406d2297: mov rdx, r8
    rdx = v18240;

    // 0x1406d22a2: mov r9, rdx
    r9 = v20634;

    // 0x1406d22af: mov rcx, rax
    rcx = v20664;

    // 0x1406d22b2: mov rdx, rax
    rdx = v20664;

    // 0x1406d22cd: or rsi, rcx
    rsi = v20681;

    // 0x1406d22d8: mov rax, r12
    rax = v18815;

    // 0x1406d22e3: mov r9, rax
    r9 = v20734;

    // 0x1406d22ed: mov rax, r8
    rax = v18240;

    // 0x1406d22f4: mov r14, rax
    r14 = v20756;

    // 0x1406d2310: mov r9, r14
    r9 = v20763;

    // 0x1406d233c: or rsi, r14
    rsi = v20843;

    // 0x1406d2343: mov rax, r12
    rax = v18815;

    // 0x1406d234a: mov rdx, rax
    rdx = v20875;

    // 0x1406d2354: mov rax, r8
    rax = v18240;

    // 0x1406d23b4: or rsi, rcx
    rsi = v21027;

    // 0x1406d23d4: mov rcx, rax
    rcx = v21093;

    // 0x1406d23d7: mov rdx, rax
    rdx = v21093;

    // 0x1406d23f9: or rsi, rcx
    rsi = v21110;

    // 0x1406d23fc: mov rcx, r15
    rcx = v17926;

    // 0x1406d240a: mov rbx, r13
    rbx = v17915;

    // 0x1406d2445: mov rdx, rax
    rdx = v21237;

    // 0x1406d2460: or rsi, rdx
    rsi = v21259;

    // 0x1406d2463: mov r12, r15
    r12 = v17926;

    // 0x1406d246a: mov rdx, rdi
    rdx = v20448;

    // 0x1406d24a2: mov rcx, rax
    rcx = v21393;

    // 0x1406d24bd: or rsi, rcx
    rsi = v21408;

    // 0x1406d24ca: mov rax, rsi
    rax = v21435;

    // 0x1406d24cd: xor rax, r10
    rax = v21442;

    // 0x1406d24d4: mov rcx, rax
    rcx = v21453;

    // 0x1406d24db: mov r13, rax
    r13 = v21453;

    // 0x1406d24f2: mov rax, rsi
    rax = v21435;

    // 0x1406d24f5: xor rax, r9
    rax = v21489;

    // 0x1406d24fc: mov rcx, rax
    rcx = v21500;

    // 0x1406d2503: mov rdx, rax
    rdx = v21500;

    // 0x1406d253d: mov rdx, rsi
    rdx = v21435;

    // 0x1406d2540: xor rdx, rax
    rdx = v21577;

    // 0x1406d2547: mov rcx, rdx
    rcx = v21588;

    // 0x1406d254e: mov r10, rdx
    r10 = v21588;

    // 0x1406d2584: xor rsi, rax
    rsi = v21661;

    // 0x1406d258b: mov rcx, rsi
    rcx = v21670;

    // 0x1406d2592: mov rdx, rsi
    rdx = v21670;

    // 0x1406d25bf: mov rax, r15
    rax = v17926;

    // 0x1406d25cd: mov r10, qword ptr [rbp - 0x18]
    r10 = v18815;

    // 0x1406d25d1: mov rcx, r10
    rcx = v21767;

    // 0x1406d25dc: mov r11, rdi
    r11 = v20448;

    // 0x1406d25df: mov rdx, rdi
    rdx = v20448;

    // 0x1406d25ea: mov r9, r8
    r9 = v18240;

    // 0x1406d25ed: mov rdx, r8
    rdx = v18240;

    // 0x1406d25f6: mov rsi, rcx
    rsi = v21820;

    // 0x1406d2602: mov rcx, r15
    rcx = v17926;

    // 0x1406d2605: mov r13, r15
    r13 = v17926;

    // 0x1406d261a: mov rdi, r10
    rdi = v21767;

    // 0x1406d261d: mov r12, r10
    r12 = v21767;

    // 0x1406d2629: mov r8, r11
    r8 = v21787;

    // 0x1406d262c: mov r15, r11
    r15 = v21787;

    // 0x1406d2637: mov r11, r9
    r11 = v21809;

    // 0x1406d2677: mov rsi, r13
    rsi = v21851;

    // 0x1406d2685: mov rsi, r12
    rsi = v21884;

    // 0x1406d268c: mov rdi, r15
    rdi = v21904;

    // 0x1406d2697: mov r12, r9
    r12 = v21809;

    // 0x1406d26c1: add r13b, r12b
    r13 = 0x0;

    // 0x1406d26d9: mov rsi, qword ptr [rbp - 0x48]
    rsi = v18253;

    // 0x1406d26e2: mov rcx, qword ptr [rbp - 0x178]
    rcx = v18222;

    // 0x1406d26ee: mov rdi, rcx
    rdi = v22223;

    // 0x1406d26f8: mov rsi, rcx
    rsi = v22233;

    // 0x1406d2713: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v18380;

    // 0x1406d2736: mov rsi, qword ptr [rbp - 0x168]
    rsi = v18351;

    // 0x1406d2745: mov rdi, rsi
    rdi = v22322;

    // 0x1406d27b9: mov r14, qword ptr [rbp - 0x158]
    r14 = v17926;

    // 0x1406d27ce: mov rdx, rcx
    rdx = v22549;

    // 0x1406d2881: mov r12, qword ptr [rbp - 0x60]
    r12 = v21809;

    // 0x1406d288b: mov r11, qword ptr [rbp - 0x18]
    r11 = v18815;

    // 0x1406d28be: mov rsi, rdx
    rsi = v22920;

    // 0x1406d28df: mov rdi, r12
    rdi = v22870;

    // 0x1406d28e8: mov r10, rdi
    r10 = v23006;

    // 0x1406d28f5: mov rdi, r11
    rdi = v22881;

    // 0x1406d2944: mov rsi, r12
    rsi = v22870;

    // 0x1406d2952: mov r10, r11
    r10 = v22881;

    // 0x1406d299e: mov rcx, r11
    rcx = v22881;

    // 0x1406d29a6: mov r8, r12
    r8 = v22870;

    // 0x1406d29b9: mov rdi, rax
    rdi = v23357;

    // 0x1406d29bc: mov rsi, rax
    rsi = v23357;

    // 0x1406d29ce: or r9, rdi
    r9 = v23374;

    // 0x1406d29d3: mov r10, r11
    r10 = v22881;

    // 0x1406d29dc: mov r11, r12
    r11 = v22870;

    // 0x1406d2a0a: mov r8, rsi
    r8 = v23479;

    // 0x1406d2a25: or r9, r8
    r9 = v23501;

    // 0x1406d2a2b: shr r8d, 0xe
    r8 = 0x0;

    // 0x1406d2a32: shr r10d, 0xe
    r10 = 0x0;

    // 0x1406d2a3e: and dil, dl
    rdi = 0x0;

    // 0x1406d2a5b: add bl, r10b
    rbx = 0x0;

    // 0x1406d2a70: mov rsi, r14
    rsi = v22530;

    // 0x1406d2a76: movzx edx, al
    rdx = 0x0;

    // 0x1406d2a79: shl rcx, 0x26
    rcx = 0x0;

    // 0x1406d2a84: movabs rax, 0x3fffffffff
    rax = 0x3fffffffff;

    // 0x1406d2a91: or r9, rcx
    r9 = v23685;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t141;
    *(uint8_t*)0x7fff001fee4e = t142;
    *(uint8_t*)0x7fff001fee4d = t143;
    *(uint8_t*)0x7fff001fee4c = t144;
    *(uint8_t*)0x7fff001fee4b = t145;
    *(uint8_t*)0x7fff001fee4a = t146;
    *(uint8_t*)0x7fff001fee49 = t147;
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
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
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
    *(uint8_t*)0x7fff001fee77 = t148;
    *(uint8_t*)0x7fff001fee76 = t149;
    *(uint8_t*)0x7fff001fee75 = t150;
    *(uint8_t*)0x7fff001fee74 = t151;
    *(uint8_t*)0x7fff001fee73 = t152;
    *(uint8_t*)0x7fff001fee72 = t153;
    *(uint8_t*)0x7fff001fee71 = t154;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t155;
    *(uint8_t*)0x7fff001fee96 = t156;
    *(uint8_t*)0x7fff001fee95 = t157;
    *(uint8_t*)0x7fff001fee94 = t158;
    *(uint8_t*)0x7fff001fee93 = t159;
    *(uint8_t*)0x7fff001fee92 = t160;
    *(uint8_t*)0x7fff001fee91 = t161;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t162;
    *(uint8_t*)0x7fff001feece = t163;
    *(uint8_t*)0x7fff001feecd = t164;
    *(uint8_t*)0x7fff001feecc = t165;
    *(uint8_t*)0x7fff001feecb = t166;
    *(uint8_t*)0x7fff001feeca = t167;
    *(uint8_t*)0x7fff001feec9 = t168;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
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
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t169;
    *(uint8_t*)0x7fff001fee26 = t170;
    *(uint8_t*)0x7fff001fee25 = t171;
    *(uint8_t*)0x7fff001fee24 = t172;
    *(uint8_t*)0x7fff001fee23 = t173;
    *(uint8_t*)0x7fff001fee22 = t174;
    *(uint8_t*)0x7fff001fee21 = t175;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t176;
    *(uint8_t*)0x7fff001fef2e = t177;
    *(uint8_t*)0x7fff001fef2d = t178;
    *(uint8_t*)0x7fff001fef2c = t179;
    *(uint8_t*)0x7fff001fef2b = t180;
    *(uint8_t*)0x7fff001fef2a = t181;
    *(uint8_t*)0x7fff001fef29 = t182;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t183;
    *(uint8_t*)0x7fff001fef3e = t184;
    *(uint8_t*)0x7fff001fef3d = t185;
    *(uint8_t*)0x7fff001fef3c = t186;
    *(uint8_t*)0x7fff001fef3b = t187;
    *(uint8_t*)0x7fff001fef3a = t188;
    *(uint8_t*)0x7fff001fef39 = t189;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t190;
    *(uint8_t*)0x7fff001fef46 = t191;
    *(uint8_t*)0x7fff001fef45 = t192;
    *(uint8_t*)0x7fff001fef44 = t193;
    *(uint8_t*)0x7fff001fef43 = t194;
    *(uint8_t*)0x7fff001fef42 = t195;
    *(uint8_t*)0x7fff001fef41 = t196;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t197;
    *(uint8_t*)0x7fff001fef66 = t198;
    *(uint8_t*)0x7fff001fef65 = t199;
    *(uint8_t*)0x7fff001fef64 = t200;
    *(uint8_t*)0x7fff001fef63 = t201;
    *(uint8_t*)0x7fff001fef62 = t202;
    *(uint8_t*)0x7fff001fef61 = t203;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t204;
    *(uint8_t*)0x7fff001fef96 = t205;
    *(uint8_t*)0x7fff001fef95 = t206;
    *(uint8_t*)0x7fff001fef94 = t207;
    *(uint8_t*)0x7fff001fef93 = t208;
    *(uint8_t*)0x7fff001fef92 = t209;
    *(uint8_t*)0x7fff001fef91 = t210;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t211;
    *(uint8_t*)0x7fff001fef9e = t212;
    *(uint8_t*)0x7fff001fef9d = t213;
    *(uint8_t*)0x7fff001fef9c = t214;
    *(uint8_t*)0x7fff001fef9b = t215;
    *(uint8_t*)0x7fff001fef9a = t216;
    *(uint8_t*)0x7fff001fef99 = t217;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t218;
    *(uint8_t*)0x7fff001fefb6 = t219;
    *(uint8_t*)0x7fff001fefb5 = t220;
    *(uint8_t*)0x7fff001fefb4 = t221;
    *(uint8_t*)0x7fff001fefb3 = t222;
    *(uint8_t*)0x7fff001fefb2 = t223;
    *(uint8_t*)0x7fff001fefb1 = t224;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140447e17: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14010f7a4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14010f7b5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1421643fe: push rbp
    *(uint8_t*)0x7fff001fee37 = t197;
    *(uint8_t*)0x7fff001fee36 = t198;
    *(uint8_t*)0x7fff001fee35 = t199;
    *(uint8_t*)0x7fff001fee34 = t200;
    *(uint8_t*)0x7fff001fee33 = t201;
    *(uint8_t*)0x7fff001fee32 = t202;
    *(uint8_t*)0x7fff001fee31 = t203;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142164419: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t225;
    *(uint8_t*)0x7fff001fee06 = t226;
    *(uint8_t*)0x7fff001fee05 = t227;
    *(uint8_t*)0x7fff001fee04 = t228;
    *(uint8_t*)0x7fff001fee03 = t229;
    *(uint8_t*)0x7fff001fee02 = t230;
    *(uint8_t*)0x7fff001fee01 = t231;
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x142164442: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t232;
    *(uint8_t*)0x7fff001fee1e = t233;
    *(uint8_t*)0x7fff001fee1d = t234;
    *(uint8_t*)0x7fff001fee1c = t235;
    *(uint8_t*)0x7fff001fee1b = t236;
    *(uint8_t*)0x7fff001fee1a = t237;
    *(uint8_t*)0x7fff001fee19 = t238;
    *(uint64_t*)0x7fff001fee18 = v2820;

    // 0x1421644bd: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421644f3: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2948;

    // 0x142164503: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14216454d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142164573: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v2807;

    // 0x14216457a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2d92df9729ee32d;

    // 0x142164581: mov dword ptr [rbp - 0x4c], esi
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x142164590: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2d92df9729ee32e;

    // 0x142164596: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3241;

    // 0x142164625: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14216462f: mov dword ptr [rbp - 0xb4], r8d
    *(uint32_t*)0x7fff001fed7c = 0x1;

    // 0x142164643: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3285;

    // 0x142164669: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3372;

    // 0x14216467d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142164687: mov dword ptr [rbp - 0xb0], r8d
    *(uint32_t*)0x7fff001fed80 = 0x1;

    // 0x1421646ca: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421646d5: mov dword ptr [rbp - 0xac], ecx
    *(uint32_t*)0x7fff001fed84 = 0x1;

    // 0x142164726: mov qword ptr [rbp - 0x168], rdx
    *(uint64_t*)0x7fff001fecc8 = v3695;

    // 0x142164734: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3722;

    // 0x142164740: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t239;
    *(uint8_t*)0x7fff001fed1e = t240;
    *(uint8_t*)0x7fff001fed1d = t241;
    *(uint8_t*)0x7fff001fed1c = t242;
    *(uint8_t*)0x7fff001fed1b = t243;
    *(uint8_t*)0x7fff001fed1a = t244;
    *(uint8_t*)0x7fff001fed19 = t245;
    *(uint64_t*)0x7fff001fed18 = v3735;

    // 0x14216474c: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t246;
    *(uint8_t*)0x7fff001fed16 = t247;
    *(uint8_t*)0x7fff001fed15 = t248;
    *(uint8_t*)0x7fff001fed14 = t249;
    *(uint8_t*)0x7fff001fed13 = t250;
    *(uint8_t*)0x7fff001fed12 = t251;
    *(uint8_t*)0x7fff001fed11 = t252;
    *(uint64_t*)0x7fff001fed10 = v3748;

    // 0x142164758: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t253;
    *(uint8_t*)0x7fff001fed0e = t254;
    *(uint8_t*)0x7fff001fed0d = t255;
    *(uint8_t*)0x7fff001fed0c = t256;
    *(uint8_t*)0x7fff001fed0b = t257;
    *(uint8_t*)0x7fff001fed0a = t258;
    *(uint8_t*)0x7fff001fed09 = t259;
    *(uint64_t*)0x7fff001fed08 = v3761;

    // 0x142164767: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t260;
    *(uint8_t*)0x7fff001fed06 = t261;
    *(uint8_t*)0x7fff001fed05 = t262;
    *(uint8_t*)0x7fff001fed04 = t263;
    *(uint8_t*)0x7fff001fed03 = t264;
    *(uint8_t*)0x7fff001fed02 = t265;
    *(uint8_t*)0x7fff001fed01 = t266;
    *(uint64_t*)0x7fff001fed00 = v3774;

    // 0x142164776: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t267;
    *(uint8_t*)0x7fff001fecfe = t268;
    *(uint8_t*)0x7fff001fecfd = t269;
    *(uint8_t*)0x7fff001fecfc = t270;
    *(uint8_t*)0x7fff001fecfb = t271;
    *(uint8_t*)0x7fff001fecfa = t272;
    *(uint8_t*)0x7fff001fecf9 = t273;
    *(uint64_t*)0x7fff001fecf8 = v3787;

    // 0x142164785: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t274;
    *(uint8_t*)0x7fff001fecee = t275;
    *(uint8_t*)0x7fff001feced = t276;
    *(uint8_t*)0x7fff001fecec = t277;
    *(uint8_t*)0x7fff001feceb = t278;
    *(uint8_t*)0x7fff001fecea = t279;
    *(uint8_t*)0x7fff001fece9 = t280;
    *(uint64_t*)0x7fff001fece8 = v3800;

    // 0x142164794: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t281;
    *(uint8_t*)0x7fff001fece6 = t282;
    *(uint8_t*)0x7fff001fece5 = t283;
    *(uint8_t*)0x7fff001fece4 = t284;
    *(uint8_t*)0x7fff001fece3 = t285;
    *(uint8_t*)0x7fff001fece2 = t286;
    *(uint8_t*)0x7fff001fece1 = t287;
    *(uint64_t*)0x7fff001fece0 = v3813;

    // 0x1421647a3: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v3826;

    // 0x1421647b2: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v3839;

    // 0x1421647c7: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v3854;

    // 0x142164820: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3616;

    // 0x14216482d: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v3185;

    // 0x142164869: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4033;

    // 0x14216487e: cmp rsi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421648b0: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v4123;

    // 0x1421648b7: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x1421648c5: cmp rdx, r9
    *(bytes<0>*)<sym> = v4141;

    // 0x1421648dd: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v4188;

    // 0x142164999: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4420;

    // 0x1421649b4: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4458;

    // 0x142164a03: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4562;

    // 0x142164a14: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v4584;

    // 0x142164b15: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142164b27: mov dword ptr [rbp - 0x80], eax
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x142164b44: cmp rbx, qword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = v4943;

    // 0x142164c58: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5266;

    // 0x142164c70: cmp r10, qword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = v5297;

    // 0x142164d7b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142164e68: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v5912;

    // 0x142164eae: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v5992;

    // 0x142164fd2: add qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t288;
    *(uint8_t*)0x7fff001fee06 = t289;
    *(uint8_t*)0x7fff001fee05 = t290;
    *(uint8_t*)0x7fff001fee04 = t291;
    *(uint8_t*)0x7fff001fee03 = t292;
    *(uint8_t*)0x7fff001fee02 = t293;
    *(uint8_t*)0x7fff001fee01 = t294;
    *(uint64_t*)0x7fff001fee00 = t22;

    // 0x142164fe8: mov dword ptr [rbp - 0xa4], eax
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x142165039: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v6491;

    // 0x142165149: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc733f5a43939aeed;

    // 0x14216517f: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v6863;

    // 0x142165212: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v7051;

    // 0x142165219: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v7069;

    // 0x142165223: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v7087;

    // 0x142165248: mov dword ptr [rbp - 0x94], r13d
    *(uint32_t*)0x7fff001fed9c = 0x1;

    // 0x142165292: mov dword ptr [rbp - 0x98], r11d
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x1421652de: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb3803c712388bb66;

    // 0x1421652e8: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v7327;

    // 0x14216530d: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v7357;

    // 0x142165387: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v7508;

    // 0x1421653d8: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7615;

    // 0x1421653fb: mov dword ptr [rbp - 0xc], eax
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x142165419: mov dword ptr [rbp - 0x20], edi
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x142165425: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x142165451: mov qword ptr [r11], r9
    *(uint64_t*)0x7fff001fee40 = v7623;

    // 0x142165454: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t295;
    *(uint8_t*)0x7fff001fee4e = t296;
    *(uint8_t*)0x7fff001fee4d = t297;
    *(uint8_t*)0x7fff001fee4c = t298;
    *(uint8_t*)0x7fff001fee4b = t299;
    *(uint8_t*)0x7fff001fee4a = t300;
    *(uint8_t*)0x7fff001fee49 = t301;
    *(uint64_t*)0x7fff001fee48 = v7789;

    // 0x142165474: mov qword ptr [r11 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t302;
    *(uint8_t*)0x7fff001fee76 = t303;
    *(uint8_t*)0x7fff001fee75 = t304;
    *(uint8_t*)0x7fff001fee74 = t305;
    *(uint8_t*)0x7fff001fee73 = t306;
    *(uint8_t*)0x7fff001fee72 = t307;
    *(uint8_t*)0x7fff001fee71 = t308;
    *(uint64_t*)0x7fff001fee70 = v7833;

    // 0x14216548f: cmp qword ptr [rbp - 0xe8], 0
    *(bytes<0>*)<sym> = v5992;

    // 0x1421654b1: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v7895;

    // 0x14216555c: mov qword ptr [r11 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t309;
    *(uint8_t*)0x7fff001fee96 = t310;
    *(uint8_t*)0x7fff001fee95 = t311;
    *(uint8_t*)0x7fff001fee94 = t312;
    *(uint8_t*)0x7fff001fee93 = t313;
    *(uint8_t*)0x7fff001fee92 = t314;
    *(uint8_t*)0x7fff001fee91 = t315;
    *(uint64_t*)0x7fff001fee90 = v8119;

    // 0x1421655ac: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t316;
    *(uint8_t*)0x7fff001fef2e = t317;
    *(uint8_t*)0x7fff001fef2d = t318;
    *(uint8_t*)0x7fff001fef2c = t319;
    *(uint8_t*)0x7fff001fef2b = t320;
    *(uint8_t*)0x7fff001fef2a = t321;
    *(uint8_t*)0x7fff001fef29 = t322;
    *(uint64_t*)0x7fff001fef28 = v8203;

    // 0x1421655cc: mov qword ptr [r11 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v8236;

    // 0x142165674: mov qword ptr [r14 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t323;
    *(uint8_t*)0x7fff001fef46 = t324;
    *(uint8_t*)0x7fff001fef45 = t325;
    *(uint8_t*)0x7fff001fef44 = t326;
    *(uint8_t*)0x7fff001fef43 = t327;
    *(uint8_t*)0x7fff001fef42 = t328;
    *(uint8_t*)0x7fff001fef41 = t329;
    *(uint64_t*)0x7fff001fef40 = v8454;

    // 0x142165727: mov qword ptr [r14 + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t330;
    *(uint8_t*)0x7fff001fef66 = t331;
    *(uint8_t*)0x7fff001fef65 = t332;
    *(uint8_t*)0x7fff001fef64 = t333;
    *(uint8_t*)0x7fff001fef63 = t334;
    *(uint8_t*)0x7fff001fef62 = t335;
    *(uint8_t*)0x7fff001fef61 = t336;
    *(uint64_t*)0x7fff001fef60 = v8683;

    // 0x14216574e: mov qword ptr [r14 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t337;
    *(uint8_t*)0x7fff001fef9e = t338;
    *(uint8_t*)0x7fff001fef9d = t339;
    *(uint8_t*)0x7fff001fef9c = t340;
    *(uint8_t*)0x7fff001fef9b = t341;
    *(uint8_t*)0x7fff001fef9a = t342;
    *(uint8_t*)0x7fff001fef99 = t343;
    *(uint64_t*)0x7fff001fef98 = v8739;

    // 0x14216580b: mov qword ptr [r14 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v8972;

    // 0x142165812: mov qword ptr [r14 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v8980;

    // 0x1421658aa: mov qword ptr [r14 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9164;

    // 0x142ab0a89: push rbp
    *(uint8_t*)0x7fff001fee37 = t344;
    *(uint8_t*)0x7fff001fee36 = t345;
    *(uint8_t*)0x7fff001fee35 = t346;
    *(uint8_t*)0x7fff001fee34 = t347;
    *(uint8_t*)0x7fff001fee33 = t348;
    *(uint8_t*)0x7fff001fee32 = t349;
    *(uint8_t*)0x7fff001fee31 = t350;
    *(uint64_t*)0x7fff001fee30 = v9323;

    // 0x142ab0aa4: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v9352;

    // 0x142ab0b4e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab0b61: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v9463;

    // 0x142ab0b8a: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v9501;

    // 0x142ab0b9a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab0ba3: mov dword ptr [rbp - 0xa0], ebx
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x142ab0be2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab0bed: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v9727;

    // 0x142ab0bff: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v9742;

    // 0x142ab0c0f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xaf4b47ae397f7d14;

    // 0x142ab0c23: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfb1d3ee7d0c04ed8;

    // 0x142ab0c34: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfb1d3ee7d0c04ed7;

    // 0x142ab0c40: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v9783;

    // 0x142ab0c78: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v9883;

    // 0x142ab0c84: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t351;
    *(uint8_t*)0x7fff001fedbe = t352;
    *(uint8_t*)0x7fff001fedbd = t353;
    *(uint8_t*)0x7fff001fedbc = t354;
    *(uint8_t*)0x7fff001fedbb = t355;
    *(uint8_t*)0x7fff001fedba = t356;
    *(uint8_t*)0x7fff001fedb9 = t357;
    *(uint64_t*)0x7fff001fedb8 = v9896;

    // 0x142ab0c8d: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t358;
    *(uint8_t*)0x7fff001fed16 = t359;
    *(uint8_t*)0x7fff001fed15 = t360;
    *(uint8_t*)0x7fff001fed14 = t361;
    *(uint8_t*)0x7fff001fed13 = t362;
    *(uint8_t*)0x7fff001fed12 = t363;
    *(uint8_t*)0x7fff001fed11 = t364;
    *(uint64_t*)0x7fff001fed10 = v9909;

    // 0x142ab0c99: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t365;
    *(uint8_t*)0x7fff001fed0e = t366;
    *(uint8_t*)0x7fff001fed0d = t367;
    *(uint8_t*)0x7fff001fed0c = t368;
    *(uint8_t*)0x7fff001fed0b = t369;
    *(uint8_t*)0x7fff001fed0a = t370;
    *(uint8_t*)0x7fff001fed09 = t371;
    *(uint64_t*)0x7fff001fed08 = v9922;

    // 0x142ab0ca8: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t372;
    *(uint8_t*)0x7fff001fedfe = t373;
    *(uint8_t*)0x7fff001fedfd = t374;
    *(uint8_t*)0x7fff001fedfc = t375;
    *(uint8_t*)0x7fff001fedfb = t376;
    *(uint8_t*)0x7fff001fedfa = t377;
    *(uint8_t*)0x7fff001fedf9 = t378;
    *(uint64_t*)0x7fff001fedf8 = v9935;

    // 0x142ab0cb4: mov qword ptr [rbp - 0x140], rdi
    *(uint64_t*)0x7fff001fecf0 = v9948;

    // 0x142ab0cc3: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t379;
    *(uint8_t*)0x7fff001feda6 = t380;
    *(uint8_t*)0x7fff001feda5 = t381;
    *(uint8_t*)0x7fff001feda4 = t382;
    *(uint8_t*)0x7fff001feda3 = t383;
    *(uint8_t*)0x7fff001feda2 = t384;
    *(uint8_t*)0x7fff001feda1 = t385;
    *(uint64_t*)0x7fff001feda0 = v9961;

    // 0x142ab0cd2: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t386;
    *(uint8_t*)0x7fff001fedf6 = t387;
    *(uint8_t*)0x7fff001fedf5 = t388;
    *(uint8_t*)0x7fff001fedf4 = t389;
    *(uint8_t*)0x7fff001fedf3 = t390;
    *(uint8_t*)0x7fff001fedf2 = t391;
    *(uint8_t*)0x7fff001fedf1 = t392;
    *(uint64_t*)0x7fff001fedf0 = v9974;

    // 0x142ab0cde: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t393;
    *(uint8_t*)0x7fff001fed9e = t394;
    *(uint8_t*)0x7fff001fed9d = t395;
    *(uint8_t*)0x7fff001fed9c = t396;
    *(uint8_t*)0x7fff001fed9b = t397;
    *(uint8_t*)0x7fff001fed9a = t398;
    *(uint8_t*)0x7fff001fed99 = t399;
    *(uint64_t*)0x7fff001fed98 = v9987;

    // 0x142ab0ced: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v10000;

    // 0x142ab0cfc: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v10013;

    // 0x142ab0d03: mov word ptr [rsi + rcx], dx
    *(uint16_t*)0x7fff001fed60 = 0xd944;

    // 0x142ab0daa: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v10209;

    // 0x142ab0dd8: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v10269;

    // 0x142ab0e84: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v9802;

    // 0x142ab0e8b: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v9350;

    // 0x142ab0e95: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v10502;

    // 0x142ab0ea6: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v10390;

    // 0x142ab0ec4: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v10571;

    // 0x142ab0ede: mov ebx, r11d
    *(bytes<0>*)<sym> = t400;

    // 0x142ab0ee1: and ebx, eax
    *(bytes<0>*)<sym> = t401;

    // 0x142ab0ee3: lea esi, [r11 + 0x2a]
    *(bytes<0>*)<sym> = t402;

    // 0x142ab0ee7: and esi, eax
    *(bytes<0>*)<sym> = t403;

    // 0x142ab0ef0: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v9313;

    // 0x142ab0ef7: mov r12d, r14d
    *(bytes<0>*)<sym> = t404;

    // 0x142ab0efa: and r12d, eax
    *(bytes<0>*)<sym> = t405;

    // 0x142ab0efd: cmp esi, ebx
    *(bytes<0>*)<sym> = t406;

    // 0x142ab0eff: adc r14d, 0
    *(bytes<0>*)<sym> = t407;

    // 0x142ab0f03: and eax, r14d
    *(bytes<0>*)<sym> = t408;

    // 0x142ab0f14: cmp eax, r12d
    *(bytes<0>*)<sym> = t409;

    // 0x142ab0f17: adc ebx, 0
    *(bytes<0>*)<sym> = t410;

    // 0x142ab0f39: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t411;
    *(uint8_t*)0x7fff001fee2e = t412;
    *(uint8_t*)0x7fff001fee2d = t413;
    *(uint8_t*)0x7fff001fee2c = t414;
    *(uint8_t*)0x7fff001fee2b = t415;
    *(uint8_t*)0x7fff001fee2a = t416;
    *(uint8_t*)0x7fff001fee29 = t417;
    *(uint64_t*)0x7fff001fee28 = v10760;

    // 0x142ab1005: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v10943;

    // 0x142ab1022: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v11034;

    // 0x142ab1063: mov qword ptr [rcx + r13], r15
    *(uint64_t*)0x7fff001ff070 = v11107;

    // 0x142ab107b: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab1090: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v11152;

    // 0x142ab10a5: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v11167;

    // 0x142ab10ba: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v11182;

    // 0x142ab10da: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v11203;

    // 0x142ab11b0: mov qword ptr [rbp - 0xe8], r10
    *(uint64_t*)0x7fff001fed48 = v11328;

    // 0x142ab11fe: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v11541;

    // 0x142ab1246: cmp r9, rax
    *(bytes<0>*)<sym> = 0x9d9deddfe7285c61;

    // 0x142ab1287: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v11711;

    // 0x142ab12b2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11762;

    // 0x142ab12c7: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v11781;

    // 0x142ab13d5: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12095;

    // 0x142ab1416: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t418;
    *(uint8_t*)0x7fff001fed46 = t419;
    *(uint8_t*)0x7fff001fed45 = t420;
    *(uint8_t*)0x7fff001fed44 = t421;
    *(uint8_t*)0x7fff001fed43 = t422;
    *(uint8_t*)0x7fff001fed42 = t423;
    *(uint8_t*)0x7fff001fed41 = t424;
    *(uint64_t*)0x7fff001fed40 = v12184;

    // 0x142ab1439: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v12232;

    // 0x142ab1485: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v12325;

    // 0x142ab1492: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v12352;

    // 0x142ab1512: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v12509;

    // 0x142ab152d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa357a7d81db44f81;

    // 0x142ab1537: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v12557;

    // 0x142ab1580: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7ebe8de1fae5830b;

    // 0x142ab158a: mov dword ptr [rbp - 0x9c], r8d
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x142ab15ca: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb583735d7a451787;

    // 0x142ab15df: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v12739;

    // 0x142ab15f8: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v12756;

    // 0x142ab161e: mov dword ptr [rbp - 0x58], r14d
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x142ab165d: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0xeb;
    *(uint8_t*)0x7fff001fedce = 0x38;
    *(uint8_t*)0x7fff001fedcd = 0x2c;
    *(uint8_t*)0x7fff001fedcc = 0xae;
    *(uint8_t*)0x7fff001fedcb = 0x85;
    *(uint8_t*)0x7fff001fedca = 0xd1;
    *(uint8_t*)0x7fff001fedc9 = 0x8c;
    *(uint64_t*)0x7fff001fedc8 = v12859;

    // 0x142ab1694: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v12806;

    // 0x142ab1778: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v13222;

    // 0x142ab1783: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = 0x62;
    *(uint8_t*)0x7fff001fee46 = 0x36;
    *(uint8_t*)0x7fff001fee45 = 0x7f;
    *(uint8_t*)0x7fff001fee44 = 0xab;
    *(uint8_t*)0x7fff001fee43 = 0xeb;
    *(uint8_t*)0x7fff001fee42 = 0xc9;
    *(uint8_t*)0x7fff001fee41 = 0xb3;
    *(uint64_t*)0x7fff001fee40 = v13222;

    // 0x142ab1786: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t425;
    *(uint8_t*)0x7fff001fee4e = t426;
    *(uint8_t*)0x7fff001fee4d = t427;
    *(uint8_t*)0x7fff001fee4c = t428;
    *(uint8_t*)0x7fff001fee4b = t429;
    *(uint8_t*)0x7fff001fee4a = t430;
    *(uint8_t*)0x7fff001fee49 = t431;
    *(uint64_t*)0x7fff001fee48 = v13204;

    // 0x142ab1884: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t432;
    *(uint8_t*)0x7fff001fee76 = t433;
    *(uint8_t*)0x7fff001fee75 = t434;
    *(uint8_t*)0x7fff001fee74 = t435;
    *(uint8_t*)0x7fff001fee73 = t436;
    *(uint8_t*)0x7fff001fee72 = t437;
    *(uint8_t*)0x7fff001fee71 = t438;
    *(uint64_t*)0x7fff001fee70 = v13518;

    // 0x142ab18bc: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v13598;

    // 0x142ab18d6: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v13633;

    // 0x142ab1983: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v13887;

    // 0x142ab199f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v13922;

    // 0x142ab19bb: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v13957;

    // 0x142ab19d7: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v13992;

    // 0x142ab1b1c: mov qword ptr [r13 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v14324;

    // 0x142ab1b72: mov qword ptr [r13 + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v14454;

    // 0x142ab1b86: mov qword ptr [r13 + 0x120], rsi
    *(uint64_t*)0x7fff001fef60 = v14483;

    // 0x142ab1b97: mov qword ptr [r13 + 0x150], rsi
    *(uint64_t*)0x7fff001fef90 = v14512;

    // 0x142ab1be8: mov qword ptr [r12 + 0x158], rax
    *(uint64_t*)0x7fff001fef98 = v14632;

    // 0x142ab1bf0: mov qword ptr [r12 + 0x168], rcx
    *(uint64_t*)0x7fff001fefa8 = v14624;

    // 0x142ab1bf8: mov qword ptr [r12 + 0x160], rdi
    *(uint64_t*)0x7fff001fefa0 = v14616;

    // 0x142ab1cd7: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v14917;

    // 0x142ab1cfa: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v14947;

    // 0x142ab1d1a: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v14978;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v15173;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t439;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = v2644;
    *(uint8_t*)0x7fff001ff066 = v2645;
    *(uint8_t*)0x7fff001ff065 = v2646;
    *(uint8_t*)0x7fff001ff064 = v2647;
    *(uint8_t*)0x7fff001ff063 = v2648;
    *(uint8_t*)0x7fff001ff062 = v2649;
    *(uint8_t*)0x7fff001ff061 = v2650;
    *(uint8_t*)0x7fff001ff060 = v2651;
    *(uint8_t*)0x7fff001ff05f = v2625;
    *(uint8_t*)0x7fff001ff05e = v2626;
    *(uint8_t*)0x7fff001ff05d = v2627;
    *(uint8_t*)0x7fff001ff05c = v2628;
    *(uint8_t*)0x7fff001ff05b = v2629;
    *(uint8_t*)0x7fff001ff05a = v2630;
    *(uint8_t*)0x7fff001ff059 = v2631;
    *(uint128_t*)0x7fff001ff058 = v15259;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t440;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2494;
    *(uint8_t*)0x7fff001feff6 = v2495;
    *(uint8_t*)0x7fff001feff5 = v2496;
    *(uint8_t*)0x7fff001feff4 = v2497;
    *(uint8_t*)0x7fff001feff3 = v2498;
    *(uint8_t*)0x7fff001feff2 = v2499;
    *(uint8_t*)0x7fff001feff1 = v2500;
    *(uint8_t*)0x7fff001feff0 = v2501;
    *(uint8_t*)0x7fff001fefef = v8463;
    *(uint8_t*)0x7fff001fefee = v8464;
    *(uint8_t*)0x7fff001fefed = v8465;
    *(uint8_t*)0x7fff001fefec = v8466;
    *(uint8_t*)0x7fff001fefeb = v8467;
    *(uint8_t*)0x7fff001fefea = v8468;
    *(uint8_t*)0x7fff001fefe9 = v8469;
    *(uint128_t*)0x7fff001fefe8 = v15470;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t441;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v2472;
    *(uint8_t*)0x7fff001fefe6 = v2473;
    *(uint8_t*)0x7fff001fefe5 = v2474;
    *(uint8_t*)0x7fff001fefe4 = v2475;
    *(uint8_t*)0x7fff001fefe3 = v2476;
    *(uint8_t*)0x7fff001fefe2 = v2477;
    *(uint8_t*)0x7fff001fefe1 = v2478;
    *(uint8_t*)0x7fff001fefdf = v14457;
    *(uint8_t*)0x7fff001fefde = v14458;
    *(uint8_t*)0x7fff001fefdd = v14459;
    *(uint8_t*)0x7fff001fefdc = v14460;
    *(uint8_t*)0x7fff001fefdb = v14461;
    *(uint8_t*)0x7fff001fefda = v14462;
    *(uint8_t*)0x7fff001fefd9 = v14463;
    *(uint128_t*)0x7fff001fefd8 = v15501;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t442;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v8214;
    *(uint8_t*)0x7fff001fefd6 = v8215;
    *(uint8_t*)0x7fff001fefd5 = v8216;
    *(uint8_t*)0x7fff001fefd4 = v8217;
    *(uint8_t*)0x7fff001fefd3 = v8218;
    *(uint8_t*)0x7fff001fefd2 = v8219;
    *(uint8_t*)0x7fff001fefd1 = v8220;
    *(uint8_t*)0x7fff001fefd0 = v8221;
    *(uint8_t*)0x7fff001fefcf = v2431;
    *(uint8_t*)0x7fff001fefce = v2432;
    *(uint8_t*)0x7fff001fefcd = v2433;
    *(uint8_t*)0x7fff001fefcc = v2434;
    *(uint8_t*)0x7fff001fefcb = v2435;
    *(uint8_t*)0x7fff001fefca = v2436;
    *(uint8_t*)0x7fff001fefc9 = v2437;
    *(uint128_t*)0x7fff001fefc8 = v15532;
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
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x3d;
    *(uint128_t*)0x7fff001fefa8 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x7f;
    *(uint8_t*)0x7fff001fef94 = 0xff;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x1f;
    *(uint8_t*)0x7fff001fef91 = 0xf0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef78 = 0x2;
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
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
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
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x60;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x4;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t443;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v2143;
    *(uint8_t*)0x7fff001fef26 = v2144;
    *(uint8_t*)0x7fff001fef25 = v2145;
    *(uint8_t*)0x7fff001fef24 = v2146;
    *(uint8_t*)0x7fff001fef23 = v2147;
    *(uint8_t*)0x7fff001fef22 = v2148;
    *(uint8_t*)0x7fff001fef21 = v2149;
    *(uint8_t*)0x7fff001fef20 = v2150;
    *(uint8_t*)0x7fff001fef1f = v13529;
    *(uint8_t*)0x7fff001fef1e = v13530;
    *(uint8_t*)0x7fff001fef1d = v13531;
    *(uint8_t*)0x7fff001fef1c = v13532;
    *(uint8_t*)0x7fff001fef1b = v13533;
    *(uint8_t*)0x7fff001fef1a = v13534;
    *(uint8_t*)0x7fff001fef19 = v13535;
    *(uint128_t*)0x7fff001fef18 = v15863;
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
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t444;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v13255;
    *(uint8_t*)0x7fff001feef6 = v13256;
    *(uint8_t*)0x7fff001feef5 = v13257;
    *(uint8_t*)0x7fff001feef4 = v13258;
    *(uint8_t*)0x7fff001feef3 = v13259;
    *(uint8_t*)0x7fff001feef2 = v13260;
    *(uint8_t*)0x7fff001feef1 = v13261;
    *(uint8_t*)0x7fff001feeef = v13244;
    *(uint8_t*)0x7fff001feeee = v13245;
    *(uint8_t*)0x7fff001feeed = v13246;
    *(uint8_t*)0x7fff001feeec = v13247;
    *(uint8_t*)0x7fff001feeeb = v13248;
    *(uint8_t*)0x7fff001feeea = v13249;
    *(uint8_t*)0x7fff001feee9 = v13250;
    *(uint128_t*)0x7fff001feee8 = v15954;

    // 0x140137e88: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feeef = 0xff;
    *(uint8_t*)0x7fff001feeee = 0xeb;
    *(uint8_t*)0x7fff001feeed = 0x71;
    *(uint8_t*)0x7fff001feeec = 0x74;
    *(uint8_t*)0x7fff001feeeb = 0x1f;
    *(uint8_t*)0x7fff001feeea = 0xea;
    *(uint8_t*)0x7fff001feee9 = 0x62;
    *(uint64_t*)0x7fff001feee8 = v16009;

    // 0x140137e99: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff08f = 0x9f;
    *(uint8_t*)0x7fff001ff08e = 0xc9;
    *(uint8_t*)0x7fff001ff08d = 0xab;
    *(uint8_t*)0x7fff001ff08c = 0xa9;
    *(uint8_t*)0x7fff001ff08b = 0x78;
    *(uint8_t*)0x7fff001ff08a = 0x5;
    *(uint8_t*)0x7fff001ff089 = 0x4b;
    *(uint64_t*)0x7fff001ff088 = v16030;

    // 0x1406d158d: push rbp
    *(uint8_t*)0x7fff001feed7 = t445;
    *(uint8_t*)0x7fff001feed6 = t446;
    *(uint8_t*)0x7fff001feed5 = t447;
    *(uint8_t*)0x7fff001feed4 = t448;
    *(uint8_t*)0x7fff001feed3 = t449;
    *(uint8_t*)0x7fff001feed2 = t450;
    *(uint8_t*)0x7fff001feed1 = t451;
    *(uint64_t*)0x7fff001feed0 = v15169;

    // 0x1406d15a8: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001fec0f = 0x9f;
    *(uint8_t*)0x7fff001fec0e = 0xc9;
    *(uint8_t*)0x7fff001fec0d = 0xab;
    *(uint8_t*)0x7fff001fec0c = 0xa9;
    *(uint8_t*)0x7fff001fec0b = 0x78;
    *(uint8_t*)0x7fff001fec0a = 0x5;
    *(uint8_t*)0x7fff001fec09 = 0x4b;
    *(uint64_t*)0x7fff001fec08 = v16093;

    // 0x1406d15b9: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf37b26774f365b1b;

    // 0x1406d15bc: setb byte ptr [rbp - 0x488]
    *(uint8_t*)0x7fff001fea48 = 0x1;

    // 0x1406d15cf: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf37b26774f365b1c;

    // 0x1406d15d6: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v16137;

    // 0x1406d15f4: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fee70 = v16158;

    // 0x1406d15fb: mov qword ptr [rbp - 0x970], rdx
    *(uint8_t*)0x7fff001fe567 = t452;
    *(uint8_t*)0x7fff001fe566 = t453;
    *(uint8_t*)0x7fff001fe565 = t454;
    *(uint8_t*)0x7fff001fe564 = t455;
    *(uint8_t*)0x7fff001fe563 = t456;
    *(uint8_t*)0x7fff001fe562 = t457;
    *(uint8_t*)0x7fff001fe561 = t458;
    *(uint64_t*)0x7fff001fe560 = v16091;

    // 0x1406d1617: cmp rdx, 0x60
    *(bytes<0>*)<sym> = t459;

    // 0x1406d161b: adc esi, 0
    *(bytes<0>*)<sym> = t460;

    // 0x1406d1626: mov qword ptr [rbp - 0x690], rcx
    *(uint8_t*)0x7fff001fe847 = 0x0;
    *(uint8_t*)0x7fff001fe846 = 0x0;
    *(uint8_t*)0x7fff001fe845 = 0x0;
    *(uint8_t*)0x7fff001fe844 = 0x0;
    *(uint8_t*)0x7fff001fe843 = 0x0;
    *(uint8_t*)0x7fff001fe842 = 0x0;
    *(uint8_t*)0x7fff001fe841 = 0x0;
    *(uint64_t*)0x7fff001fe840 = v16231;

    // 0x1406d16d7: mov qword ptr [rbp - 0x8f8], rbx
    *(uint8_t*)0x7fff001fe5df = 0x22;
    *(uint8_t*)0x7fff001fe5de = 0x5;
    *(uint8_t*)0x7fff001fe5dd = 0xd3;
    *(uint8_t*)0x7fff001fe5dc = 0x29;
    *(uint8_t*)0x7fff001fe5db = 0x31;
    *(uint8_t*)0x7fff001fe5da = 0xe5;
    *(uint8_t*)0x7fff001fe5d9 = 0xcf;
    *(uint64_t*)0x7fff001fe5d8 = v16367;

    // 0x1406d16f0: mov qword ptr [rbp - 0x968], rcx
    *(uint8_t*)0x7fff001fe56f = 0xbb;
    *(uint8_t*)0x7fff001fe56e = 0xfa;
    *(uint8_t*)0x7fff001fe56d = 0x7a;
    *(uint8_t*)0x7fff001fe56c = 0xee;
    *(uint8_t*)0x7fff001fe56b = 0xf7;
    *(uint8_t*)0x7fff001fe56a = 0xee;
    *(uint8_t*)0x7fff001fe569 = 0xfc;
    *(uint64_t*)0x7fff001fe568 = v16476;

    // 0x1406d1737: mov qword ptr [rbp - 0x960], rcx
    *(uint8_t*)0x7fff001fe577 = 0xee;
    *(uint8_t*)0x7fff001fe576 = 0x2f;
    *(uint8_t*)0x7fff001fe575 = 0xec;
    *(uint8_t*)0x7fff001fe574 = 0x16;
    *(uint8_t*)0x7fff001fe573 = 0x60;
    *(uint8_t*)0x7fff001fe572 = 0x16;
    *(uint8_t*)0x7fff001fe571 = 0x33;
    *(uint64_t*)0x7fff001fe570 = v16556;

    // 0x1406d1807: mov qword ptr [rbp - 0x1b8], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x1a;
    *(uint8_t*)0x7fff001fed1a = 0x46;
    *(uint8_t*)0x7fff001fed19 = 0x8c;
    *(uint64_t*)0x7fff001fed18 = v16267;

    // 0x1406d185c: mov qword ptr [rbp - 0x6a8], r12
    *(uint8_t*)0x7fff001fe82f = 0x0;
    *(uint8_t*)0x7fff001fe82e = 0x0;
    *(uint8_t*)0x7fff001fe82d = 0x7f;
    *(uint8_t*)0x7fff001fe82c = 0xff;
    *(uint8_t*)0x7fff001fe82b = 0x0;
    *(uint8_t*)0x7fff001fe82a = 0x1f;
    *(uint8_t*)0x7fff001fe829 = 0xee;
    *(uint64_t*)0x7fff001fe828 = v15986;

    // 0x1406d1867: mov qword ptr [rbp - 0x6b0], rdx
    *(uint8_t*)0x7fff001fe827 = 0xff;
    *(uint8_t*)0x7fff001fe826 = 0xeb;
    *(uint8_t*)0x7fff001fe825 = 0x71;
    *(uint8_t*)0x7fff001fe824 = 0x74;
    *(uint8_t*)0x7fff001fe823 = 0x1f;
    *(uint8_t*)0x7fff001fe822 = 0xea;
    *(uint8_t*)0x7fff001fe821 = 0x62;
    *(uint64_t*)0x7fff001fe820 = v16927;

    // 0x1406d1873: mov qword ptr [rbp - 0x900], rdx
    *(uint8_t*)0x7fff001fe5d7 = t461;
    *(uint8_t*)0x7fff001fe5d6 = t462;
    *(uint8_t*)0x7fff001fe5d5 = t463;
    *(uint8_t*)0x7fff001fe5d4 = t464;
    *(uint8_t*)0x7fff001fe5d3 = t465;
    *(uint8_t*)0x7fff001fe5d2 = t466;
    *(uint8_t*)0x7fff001fe5d1 = t467;
    *(uint64_t*)0x7fff001fe5d0 = v16940;

    // 0x1406d187f: mov qword ptr [rbp - 0x490], rdx
    *(uint8_t*)0x7fff001fea47 = t468;
    *(uint8_t*)0x7fff001fea46 = t469;
    *(uint8_t*)0x7fff001fea45 = t470;
    *(uint8_t*)0x7fff001fea44 = t471;
    *(uint8_t*)0x7fff001fea43 = t472;
    *(uint8_t*)0x7fff001fea42 = t473;
    *(uint8_t*)0x7fff001fea41 = t474;
    *(uint64_t*)0x7fff001fea40 = v16953;

    // 0x1406d188b: mov qword ptr [rbp - 0x3f0], rdx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v16966;

    // 0x1406d189a: mov qword ptr [rbp - 0x608], rdx
    *(uint8_t*)0x7fff001fe8cf = 0x0;
    *(uint8_t*)0x7fff001fe8ce = 0x0;
    *(uint8_t*)0x7fff001fe8cd = 0x0;
    *(uint8_t*)0x7fff001fe8cc = 0x0;
    *(uint8_t*)0x7fff001fe8cb = 0x0;
    *(uint8_t*)0x7fff001fe8ca = 0x0;
    *(uint8_t*)0x7fff001fe8c9 = 0x0;
    *(uint64_t*)0x7fff001fe8c8 = v16979;

    // 0x1406d18a9: mov qword ptr [rbp - 0x3e8], rdx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x7f;
    *(uint8_t*)0x7fff001feaec = 0xff;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x1f;
    *(uint8_t*)0x7fff001feae9 = 0xf0;
    *(uint64_t*)0x7fff001feae8 = v16992;

    // 0x1406d18b8: mov qword ptr [rbp - 0x498], rdx
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x1;
    *(uint8_t*)0x7fff001fea3b = 0x40;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x3d;
    *(uint64_t*)0x7fff001fea38 = v17005;

    // 0x1406d18c7: mov qword ptr [rbp - 0x908], rdx
    *(uint8_t*)0x7fff001fe5cf = t475;
    *(uint8_t*)0x7fff001fe5ce = t476;
    *(uint8_t*)0x7fff001fe5cd = t477;
    *(uint8_t*)0x7fff001fe5cc = t478;
    *(uint8_t*)0x7fff001fe5cb = t479;
    *(uint8_t*)0x7fff001fe5ca = t480;
    *(uint8_t*)0x7fff001fe5c9 = t481;
    *(uint64_t*)0x7fff001fe5c8 = v17018;

    // 0x1406d18d6: mov qword ptr [rbp - 0x618], rdx
    *(uint8_t*)0x7fff001fe8bf = t482;
    *(uint8_t*)0x7fff001fe8be = t483;
    *(uint8_t*)0x7fff001fe8bd = t484;
    *(uint8_t*)0x7fff001fe8bc = t485;
    *(uint8_t*)0x7fff001fe8bb = t486;
    *(uint8_t*)0x7fff001fe8ba = t487;
    *(uint8_t*)0x7fff001fe8b9 = t488;
    *(uint64_t*)0x7fff001fe8b8 = v17031;

    // 0x1406d18e5: mov qword ptr [rbp - 0x958], rdx
    *(uint8_t*)0x7fff001fe57f = 0x0;
    *(uint8_t*)0x7fff001fe57e = 0x0;
    *(uint8_t*)0x7fff001fe57d = 0x0;
    *(uint8_t*)0x7fff001fe57c = 0x0;
    *(uint8_t*)0x7fff001fe57b = 0x0;
    *(uint8_t*)0x7fff001fe57a = 0x0;
    *(uint8_t*)0x7fff001fe579 = 0x0;
    *(uint64_t*)0x7fff001fe578 = v17044;

    // 0x1406d18f4: mov qword ptr [rbp - 0x698], rdx
    *(uint8_t*)0x7fff001fe83f = 0x0;
    *(uint8_t*)0x7fff001fe83e = 0x0;
    *(uint8_t*)0x7fff001fe83d = 0x0;
    *(uint8_t*)0x7fff001fe83c = 0x0;
    *(uint8_t*)0x7fff001fe83b = 0x0;
    *(uint8_t*)0x7fff001fe83a = 0x0;
    *(uint8_t*)0x7fff001fe839 = 0x0;
    *(uint64_t*)0x7fff001fe838 = v17057;

    // 0x1406d1903: mov qword ptr [rbp - 0x6a0], rdx
    *(uint8_t*)0x7fff001fe837 = 0x0;
    *(uint8_t*)0x7fff001fe836 = 0x0;
    *(uint8_t*)0x7fff001fe835 = 0x0;
    *(uint8_t*)0x7fff001fe834 = 0x0;
    *(uint8_t*)0x7fff001fe833 = 0x0;
    *(uint8_t*)0x7fff001fe832 = 0x0;
    *(uint8_t*)0x7fff001fe831 = 0x0;
    *(uint64_t*)0x7fff001fe830 = v17070;

    // 0x1406d1912: mov qword ptr [rbp - 0x950], rdx
    *(uint8_t*)0x7fff001fe587 = 0x0;
    *(uint8_t*)0x7fff001fe586 = 0x0;
    *(uint8_t*)0x7fff001fe585 = 0x0;
    *(uint8_t*)0x7fff001fe584 = 0x0;
    *(uint8_t*)0x7fff001fe583 = 0x0;
    *(uint8_t*)0x7fff001fe582 = 0x0;
    *(uint8_t*)0x7fff001fe581 = 0x0;
    *(uint64_t*)0x7fff001fe580 = v17083;

    // 0x1406d1924: mov qword ptr [rbp - 0x1c0], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v17098;

    // 0x1406d1931: mov qword ptr [rbp - 0x418], rdx
    *(uint8_t*)0x7fff001feabf = 0xff;
    *(uint8_t*)0x7fff001feabe = 0xff;
    *(uint8_t*)0x7fff001feabd = 0x80;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0xff;
    *(uint8_t*)0x7fff001feaba = 0xe0;
    *(uint8_t*)0x7fff001feab9 = 0x14;
    *(uint64_t*)0x7fff001feab8 = v17113;

    // 0x1406d1945: mov qword ptr [rbp - 0x410], rsi
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x7f;
    *(uint8_t*)0x7fff001feac4 = 0xff;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x1f;
    *(uint8_t*)0x7fff001feac1 = 0xe8;
    *(uint64_t*)0x7fff001feac0 = v17136;

    // 0x1406d1959: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v16578;

    // 0x1406d1989: cmp rsi, r14
    *(bytes<0>*)<sym> = v17218;

    // 0x1406d1991: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v17227;

    // 0x1406d19a6: mov qword ptr [rbp - 0x8e8], rdi
    *(uint8_t*)0x7fff001fe5ef = 0x0;
    *(uint8_t*)0x7fff001fe5ee = 0x0;
    *(uint8_t*)0x7fff001fe5ed = 0x0;
    *(uint8_t*)0x7fff001fe5ec = 0x0;
    *(uint8_t*)0x7fff001fe5eb = 0x0;
    *(uint8_t*)0x7fff001fe5ea = 0x0;
    *(uint8_t*)0x7fff001fe5e9 = 0x0;
    *(uint64_t*)0x7fff001fe5e8 = v17288;

    // 0x1406d19b1: mov qword ptr [rbp - 0x1f8], r15
    *(uint8_t*)0x7fff001fecdf = 0x1a;
    *(uint8_t*)0x7fff001fecde = 0x46;
    *(uint8_t*)0x7fff001fecdd = 0x8c;
    *(uint8_t*)0x7fff001fecdc = 0x6b;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v17301;

    // 0x1406d1a34: mov dword ptr [rbp - 0x648], ecx
    *(uint8_t*)0x7fff001fe88b = 0x0;
    *(uint8_t*)0x7fff001fe88a = 0x0;
    *(uint8_t*)0x7fff001fe889 = 0x0;
    *(uint8_t*)0x7fff001fe888 = 0x0;
    *(uint32_t*)0x7fff001fe888 = 0x0;

    // 0x1406d1a4a: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fede7 = 0x1a;
    *(uint8_t*)0x7fff001fede6 = 0x46;
    *(uint8_t*)0x7fff001fede5 = 0x8c;
    *(uint8_t*)0x7fff001fede4 = 0x6b;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v17376;

    // 0x1406d1a76: mov qword ptr [rbp - 0x8e0], r11
    *(uint8_t*)0x7fff001fe5f7 = 0x95;
    *(uint8_t*)0x7fff001fe5f6 = 0xf9;
    *(uint8_t*)0x7fff001fe5f5 = 0x6f;
    *(uint8_t*)0x7fff001fe5f4 = 0x2b;
    *(uint8_t*)0x7fff001fe5f3 = 0xd6;
    *(uint8_t*)0x7fff001fe5f2 = 0xdf;
    *(uint8_t*)0x7fff001fe5f1 = 0xca;
    *(uint64_t*)0x7fff001fe5f0 = v17414;

    // 0x1406d1a92: mov qword ptr [rbp - 0x948], rcx
    *(uint8_t*)0x7fff001fe58f = 0x0;
    *(uint8_t*)0x7fff001fe58e = 0x0;
    *(uint8_t*)0x7fff001fe58d = 0x0;
    *(uint8_t*)0x7fff001fe58c = 0x0;
    *(uint8_t*)0x7fff001fe58b = 0x0;
    *(uint8_t*)0x7fff001fe58a = 0x0;
    *(uint8_t*)0x7fff001fe589 = 0x0;
    *(uint64_t*)0x7fff001fe588 = v17563;

    // 0x1406d1ae3: mov dword ptr [rbp - 0x644], ebx
    *(uint8_t*)0x7fff001fe88f = 0x0;
    *(uint8_t*)0x7fff001fe88e = 0x0;
    *(uint8_t*)0x7fff001fe88d = 0x0;
    *(uint8_t*)0x7fff001fe88c = 0x0;
    *(uint32_t*)0x7fff001fe88c = 0x0;

    // 0x1406d1aef: mov qword ptr [rbp - 0x2d0], r8
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v17667;

    // 0x1406d1b2c: mov qword ptr [rbp - 0x2a8], r9
    *(uint8_t*)0x7fff001fec2f = 0x44;
    *(uint8_t*)0x7fff001fec2e = 0xd;
    *(uint8_t*)0x7fff001fec2d = 0x34;
    *(uint8_t*)0x7fff001fec2c = 0xf2;
    *(uint8_t*)0x7fff001fec2b = 0x7;
    *(uint8_t*)0x7fff001fec2a = 0x7;
    *(uint8_t*)0x7fff001fec29 = 0x1d;
    *(uint64_t*)0x7fff001fec28 = v17718;

    // 0x1406d1b40: mov qword ptr [rbp - 0x2b0], rsi
    *(uint8_t*)0x7fff001fec27 = 0x42;
    *(uint8_t*)0x7fff001fec26 = 0xb2;
    *(uint8_t*)0x7fff001fec25 = 0xaf;
    *(uint8_t*)0x7fff001fec24 = 0xbe;
    *(uint8_t*)0x7fff001fec23 = 0x52;
    *(uint8_t*)0x7fff001fec22 = 0x56;
    *(uint8_t*)0x7fff001fec21 = 0x77;
    *(uint64_t*)0x7fff001fec20 = v17738;

    // 0x1406d1b83: cmp rax, r14
    *(bytes<0>*)<sym> = v17807;

    // 0x1406d1b97: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x7f;
    *(uint8_t*)0x7fff001feeac = 0xff;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x1f;
    *(uint8_t*)0x7fff001feea9 = 0xe8;
    *(uint64_t*)0x7fff001feea8 = v17851;

    // 0x1406d1b9e: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fee1f = 0xff;
    *(uint8_t*)0x7fff001fee1e = 0xff;
    *(uint8_t*)0x7fff001fee1d = 0x80;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0xff;
    *(uint8_t*)0x7fff001fee1a = 0xe0;
    *(uint8_t*)0x7fff001fee19 = 0x14;
    *(uint64_t*)0x7fff001fee18 = v17870;

    // 0x1406d1ba8: mov qword ptr [rbp - 0x2c0], rdx
    *(uint8_t*)0x7fff001fec17 = 0xb7;
    *(uint8_t*)0x7fff001fec16 = 0xff;
    *(uint8_t*)0x7fff001fec15 = 0x9b;
    *(uint8_t*)0x7fff001fec14 = 0xfd;
    *(uint8_t*)0x7fff001fec13 = 0xbb;
    *(uint8_t*)0x7fff001fec12 = 0xe7;
    *(uint8_t*)0x7fff001fec11 = 0xf7;
    *(uint64_t*)0x7fff001fec10 = v17889;

    // 0x1406d1bb9: setne byte ptr [rbp - 0x400]
    *(uint8_t*)0x7fff001fead0 = 0x1;

    // 0x1406d1bda: mov dword ptr [rbp - 0x2a0], eax
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint8_t*)0x7fff001fec30 = 0x0;
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x1406d1bf6: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1bfc: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1c0c: mov qword ptr [rbp - 0x298], rdi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v18033;

    // 0x1406d1c2e: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1c3f: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1c48: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1c74: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fed58 = v18222;

    // 0x1406d1c8e: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fee88 = v18253;

    // 0x1406d1cad: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v18305;

    // 0x1406d1cba: mov qword ptr [rbp - 0x930], rax
    *(uint8_t*)0x7fff001fe5a7 = 0x0;
    *(uint8_t*)0x7fff001fe5a6 = 0x0;
    *(uint8_t*)0x7fff001fe5a5 = 0x0;
    *(uint8_t*)0x7fff001fe5a4 = 0x0;
    *(uint8_t*)0x7fff001fe5a3 = 0x0;
    *(uint8_t*)0x7fff001fe5a2 = 0x0;
    *(uint8_t*)0x7fff001fe5a1 = 0x0;
    *(uint64_t*)0x7fff001fe5a0 = v18329;

    // 0x1406d1cca: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fed68 = v18351;

    // 0x1406d1cdf: mov qword ptr [rbp - 0x1b0], rax
    *(uint64_t*)0x7fff001fed20 = v18380;

    // 0x1406d1cf2: mov byte ptr [rbp - 0x85], al
    *(uint8_t*)0x7fff001fee4b = 0x0;

    // 0x1406d1cf8: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1cfe: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1d10: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v18465;

    // 0x1406d1d32: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fed60 = v18512;

    // 0x1406d1d47: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fed70 = v18541;

    // 0x1406d1d55: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1d67: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1d6f: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1d8a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v18673;

    // 0x1406d1dac: mov qword ptr [rbp - 0x8d0], rax
    *(uint8_t*)0x7fff001fe607 = 0x0;
    *(uint8_t*)0x7fff001fe606 = 0x0;
    *(uint8_t*)0x7fff001fe605 = 0x0;
    *(uint8_t*)0x7fff001fe604 = 0x0;
    *(uint8_t*)0x7fff001fe603 = 0x0;
    *(uint8_t*)0x7fff001fe602 = 0x0;
    *(uint8_t*)0x7fff001fe601 = 0x0;
    *(uint64_t*)0x7fff001fe600 = v18721;

    // 0x1406d1dda: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v18795;

    // 0x1406d1dee: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v18817;

    // 0x1406d1dfe: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v18848;

    // 0x1406d1e10: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v18868;

    // 0x1406d1e24: mov byte ptr [rbp - 0x7e], al
    *(uint8_t*)0x7fff001fee52 = 0x0;

    // 0x1406d1e27: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1e2c: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1e44: mov qword ptr [rbp - 0x370], rax
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v18953;

    // 0x1406d1e68: mov dword ptr [rbp - 0x40], eax
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint32_t*)0x7fff001fee90 = 0x0;

    // 0x1406d1e73: mov dword ptr [rbp - 0x388], eax
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint8_t*)0x7fff001feb48 = 0x0;
    *(uint32_t*)0x7fff001feb48 = 0x0;

    // 0x1406d1e7f: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint32_t*)0x7fff001fee98 = 0x0;

    // 0x1406d1e88: mov dword ptr [rbp - 0x390], eax
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint8_t*)0x7fff001feb40 = 0x0;
    *(uint32_t*)0x7fff001feb40 = 0x0;

    // 0x1406d1e8e: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1e9e: cmp cl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1ea4: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1ebb: mov qword ptr [rbp - 0x368], rax
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v19154;

    // 0x1406d1ed6: mov dword ptr [rbp - 0x278], eax
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x1406d1eee: mov qword ptr [rbp - 0x8c8], rax
    *(uint8_t*)0x7fff001fe60f = 0x0;
    *(uint8_t*)0x7fff001fe60e = 0x0;
    *(uint8_t*)0x7fff001fe60d = 0x0;
    *(uint8_t*)0x7fff001fe60c = 0x0;
    *(uint8_t*)0x7fff001fe60b = 0x0;
    *(uint8_t*)0x7fff001fe60a = 0x0;
    *(uint8_t*)0x7fff001fe609 = 0x0;
    *(uint64_t*)0x7fff001fe608 = v19227;

    // 0x1406d1f01: mov dword ptr [rbp - 0x270], edx
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x1406d1f20: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v19304;

    // 0x1406d1f34: mov byte ptr [rbp - 0x2b8], al
    *(uint8_t*)0x7fff001fec18 = 0x0;

    // 0x1406d1f3a: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1f44: mov byte ptr [rbp - 0x7f], al
    *(uint8_t*)0x7fff001fee51 = 0x0;

    // 0x1406d1f47: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1f59: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v19335;

    // 0x1406d1f65: mov qword ptr [rbp - 0x460], rax
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v19413;

    // 0x1406d1f88: mov dword ptr [rbp - 0x100], eax
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1406d1f94: mov dword ptr [rbp - 0x148], eax
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1406d1f9a: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1fae: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1fb6: test r9b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1fd2: mov qword ptr [rbp - 0x448], rax
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v19591;

    // 0x1406d1fee: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v19631;

    // 0x1406d1ffc: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v19651;

    // 0x1406d200d: mov qword ptr [rbp - 0x8c0], rax
    *(uint8_t*)0x7fff001fe617 = 0x0;
    *(uint8_t*)0x7fff001fe616 = 0x0;
    *(uint8_t*)0x7fff001fe615 = 0x0;
    *(uint8_t*)0x7fff001fe614 = 0x0;
    *(uint8_t*)0x7fff001fe613 = 0x0;
    *(uint8_t*)0x7fff001fe612 = 0x0;
    *(uint8_t*)0x7fff001fe611 = 0x0;
    *(uint64_t*)0x7fff001fe610 = v19679;

    // 0x1406d202a: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v19725;

    // 0x1406d203b: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2048: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2057: mov qword ptr [rbp - 0x280], r11
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v19754;

    // 0x1406d2064: mov qword ptr [rbp - 0x480], r10
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v19817;

    // 0x1406d208c: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v19862;

    // 0x1406d209a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v19884;

    // 0x1406d20a1: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d20b5: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d20bd: test r9b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d20d9: mov qword ptr [rbp - 0x478], rcx
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v20001;

    // 0x1406d20fb: mov qword ptr [rbp - 0x438], rax
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v20039;

    // 0x1406d213a: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v20123;

    // 0x1406d2148: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v20143;

    // 0x1406d2156: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v20163;

    // 0x1406d215d: mov qword ptr [rbp - 0x328], rdi
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v20059;

    // 0x1406d2169: mov byte ptr [rbp - 0x340], cl
    *(uint8_t*)0x7fff001feb90 = 0x0;

    // 0x1406d2185: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v20233;

    // 0x1406d2193: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v20253;

    // 0x1406d219f: mov byte ptr [rbp - 0x430], cl
    *(uint8_t*)0x7fff001feaa0 = 0x0;

    // 0x1406d21a5: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d21ad: mov qword ptr [rbp - 0x5f0], rdx
    *(uint8_t*)0x7fff001fe8e7 = 0x0;
    *(uint8_t*)0x7fff001fe8e6 = 0x0;
    *(uint8_t*)0x7fff001fe8e5 = 0x0;
    *(uint8_t*)0x7fff001fe8e4 = 0x0;
    *(uint8_t*)0x7fff001fe8e3 = 0x0;
    *(uint8_t*)0x7fff001fe8e2 = 0x0;
    *(uint8_t*)0x7fff001fe8e1 = 0x0;
    *(uint64_t*)0x7fff001fe8e0 = v20293;

    // 0x1406d21b4: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d21c7: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v20224;

    // 0x1406d21d5: mov qword ptr [rbp - 0x5e8], r14
    *(uint8_t*)0x7fff001fe8ef = 0x0;
    *(uint8_t*)0x7fff001fe8ee = 0x0;
    *(uint8_t*)0x7fff001fe8ed = 0x0;
    *(uint8_t*)0x7fff001fe8ec = 0x0;
    *(uint8_t*)0x7fff001fe8eb = 0x0;
    *(uint8_t*)0x7fff001fe8ea = 0x0;
    *(uint8_t*)0x7fff001fe8e9 = 0x0;
    *(uint64_t*)0x7fff001fe8e8 = v20354;

    // 0x1406d2203: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v20408;

    // 0x1406d2211: mov qword ptr [rbp - 0x260], rdi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v20428;

    // 0x1406d2222: mov qword ptr [rbp - 0x258], r9
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v20450;

    // 0x1406d2229: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d223d: cmp r11b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2247: test r11b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d225b: mov dword ptr [rbp - 0x130], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1406d226e: mov qword ptr [rbp - 0x5d8], rcx
    *(uint8_t*)0x7fff001fe8ff = 0x0;
    *(uint8_t*)0x7fff001fe8fe = 0x0;
    *(uint8_t*)0x7fff001fe8fd = 0x0;
    *(uint8_t*)0x7fff001fe8fc = 0x0;
    *(uint8_t*)0x7fff001fe8fb = 0x0;
    *(uint8_t*)0x7fff001fe8fa = 0x0;
    *(uint8_t*)0x7fff001fe8f9 = 0x0;
    *(uint64_t*)0x7fff001fe8f8 = v20576;

    // 0x1406d2290: mov qword ptr [rbp - 0x380], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v20614;

    // 0x1406d22a5: mov qword ptr [rbp - 0x348], rdx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v20634;

    // 0x1406d22b5: mov qword ptr [rbp - 0x5e0], rax
    *(uint8_t*)0x7fff001fe8f7 = 0x0;
    *(uint8_t*)0x7fff001fe8f6 = 0x0;
    *(uint8_t*)0x7fff001fe8f5 = 0x0;
    *(uint8_t*)0x7fff001fe8f4 = 0x0;
    *(uint8_t*)0x7fff001fe8f3 = 0x0;
    *(uint8_t*)0x7fff001fe8f2 = 0x0;
    *(uint8_t*)0x7fff001fe8f1 = 0x0;
    *(uint64_t*)0x7fff001fe8f0 = v20664;

    // 0x1406d22db: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v18815;

    // 0x1406d22e6: mov qword ptr [rbp - 0x358], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v20734;

    // 0x1406d22f7: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2303: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2313: mov qword ptr [rbp - 0x320], r14
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v20763;

    // 0x1406d2324: mov qword ptr [rbp - 0x468], r14
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v20830;

    // 0x1406d234d: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v20875;

    // 0x1406d235b: mov qword ptr [rbp - 0x338], rax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v20897;

    // 0x1406d236d: cmp r14b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2374: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2380: test r14b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d239c: mov qword ptr [rbp - 0x450], rcx
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v21014;

    // 0x1406d23da: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v21093;

    // 0x1406d23e5: mov qword ptr [rbp - 0x408], rcx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v21110;

    // 0x1406d2415: mov byte ptr [rbp - 0x84], al
    *(uint8_t*)0x7fff001fee4c = 0x0;

    // 0x1406d241b: cmp r11b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2422: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d243b: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v21237;

    // 0x1406d244c: mov qword ptr [rbp - 0x3f8], rdx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v21259;

    // 0x1406d2471: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d247f: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2485: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d249b: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v21393;

    // 0x1406d24a9: mov qword ptr [rbp - 0x3e0], rcx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v21408;

    // 0x1406d2527: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d252d: mov dword ptr [rbp - 0x2e0], ecx
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint8_t*)0x7fff001febf0 = 0x0;
    *(uint32_t*)0x7fff001febf0 = 0x0;

    // 0x1406d256e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2574: mov dword ptr [rbp - 0x2dc], ecx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint32_t*)0x7fff001febf4 = 0x0;

    // 0x1406d25b2: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d25b8: mov qword ptr [rbp - 0x610], rcx
    *(uint8_t*)0x7fff001fe8c7 = 0x0;
    *(uint8_t*)0x7fff001fe8c6 = 0x0;
    *(uint8_t*)0x7fff001fe8c5 = 0x0;
    *(uint8_t*)0x7fff001fe8c4 = 0x0;
    *(uint8_t*)0x7fff001fe8c3 = 0x0;
    *(uint8_t*)0x7fff001fe8c2 = 0x0;
    *(uint8_t*)0x7fff001fe8c1 = 0x0;
    *(uint64_t*)0x7fff001fe8c0 = v21734;

    // 0x1406d25c6: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v21749;

    // 0x1406d25e6: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v21791;

    // 0x1406d25f9: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v21820;

    // 0x1406d2608: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v17926;

    // 0x1406d2613: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v21864;

    // 0x1406d2633: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v21906;

    // 0x1406d263a: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v21809;

    // 0x1406d2642: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d264d: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d265f: mov qword ptr [rbp - 0x360], rdi
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v21990;

    // 0x1406d267e: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v22037;

    // 0x1406d2693: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v22066;

    // 0x1406d269e: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d26b0: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d26b5: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d26ca: mov byte ptr [rbp - 0x378], dl
    *(uint8_t*)0x7fff001feb58 = 0x0;

    // 0x1406d26fb: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v22233;

    // 0x1406d2709: mov qword ptr [rbp - 0x920], rax
    *(uint8_t*)0x7fff001fe5b7 = 0x0;
    *(uint8_t*)0x7fff001fe5b6 = 0x0;
    *(uint8_t*)0x7fff001fe5b5 = 0x0;
    *(uint8_t*)0x7fff001fe5b4 = 0x0;
    *(uint8_t*)0x7fff001fe5b3 = 0x0;
    *(uint8_t*)0x7fff001fe5b2 = 0x0;
    *(uint8_t*)0x7fff001fe5b1 = 0x0;
    *(uint64_t*)0x7fff001fe5b0 = v22257;

    // 0x1406d2724: mov byte ptr [rbp - 0x86], al
    *(uint8_t*)0x7fff001fee4a = 0x0;

    // 0x1406d272a: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d272f: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d274f: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v22350;

    // 0x1406d276f: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2775: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d277f: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d279e: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v22485;

    // 0x1406d27d1: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v22549;

    // 0x1406d27fc: mov byte ptr [rbp - 0x82], dl
    *(uint8_t*)0x7fff001fee4e = 0x0;

    // 0x1406d2802: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2808: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d281b: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v22678;

    // 0x1406d283a: mov qword ptr [rbp - 0x230], r15
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v21904;

    // 0x1406d2853: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2858: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2862: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d287a: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v22857;

    // 0x1406d2899: mov dword ptr [rbp - 0x310], esi
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint8_t*)0x7fff001febc0 = 0x0;
    *(uint32_t*)0x7fff001febc0 = 0x0;

    // 0x1406d28a3: mov dword ptr [rbp - 0x308], edx
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint8_t*)0x7fff001febc8 = 0x0;
    *(uint32_t*)0x7fff001febc8 = 0x0;

    // 0x1406d28c1: mov qword ptr [rbp - 0x8b8], rdx
    *(uint8_t*)0x7fff001fe61f = 0x0;
    *(uint8_t*)0x7fff001fe61e = 0x0;
    *(uint8_t*)0x7fff001fe61d = 0x0;
    *(uint8_t*)0x7fff001fe61c = 0x0;
    *(uint8_t*)0x7fff001fe61b = 0x0;
    *(uint8_t*)0x7fff001fe61a = 0x0;
    *(uint8_t*)0x7fff001fe619 = 0x0;
    *(uint64_t*)0x7fff001fe618 = v22920;

    // 0x1406d28eb: mov qword ptr [rbp - 0x300], rdi
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v23006;

    // 0x1406d28fc: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v23037;

    // 0x1406d2903: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d290d: mov byte ptr [rbp - 0x7a], bl
    *(uint8_t*)0x7fff001fee56 = 0x0;

    // 0x1406d2910: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2925: mov qword ptr [rbp - 0x428], rsi
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v23101;

    // 0x1406d294b: mov qword ptr [rbp - 0x318], rsi
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v23156;

    // 0x1406d2959: mov qword ptr [rbp - 0x1e0], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v23176;

    // 0x1406d2960: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2965: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2970: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2989: mov qword ptr [rbp - 0x420], rax
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v23276;

    // 0x1406d29bf: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v23357;

    // 0x1406d29c7: mov qword ptr [rbp - 0x228], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v23374;

    // 0x1406d29e2: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d29ec: mov byte ptr [rbp - 0x79], bl
    *(uint8_t*)0x7fff001fee57 = 0x0;

    // 0x1406d29ef: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2a00: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v23479;

    // 0x1406d2a11: mov qword ptr [rbp - 0x220], r8
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v23501;

    // 0x1406d2a36: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2a47: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2a4f: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2a66: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v23658;

    // 0x1406d2a7d: mov qword ptr [rbp - 0x2f8], rcx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v23685;
```
