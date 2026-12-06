# Devirtualized pseudocode — chain bdll_1803e168a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e168a` |
| seed | `0x180e56acdabd1fb6` |
| insns_emulated | `4000` |
| expected_insns | `1963` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd1e4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1804 |
| raw mem_writes | 5873 |
| stmts after lifting | 3907 |
| constant-only writes before fold | 2546 |
| constant-only writes after fold  | 2546 |
| byte-stores coalesced | 261 |
| stmts killed by DCE | 1628 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.57 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd1e6
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = (v3516 - v3623)
    t3 = (v3666 + v3645)
    t4 = (v3673 - v3641)
    t5 = (v3689 + v3681)
    t6 = (v6593 >> 0x2)
    t7 = zext<?>(v6602)
    t8 = (v6585 * v6603)
    t9 = zext<?>(v6631)
   t10 = zext<?>(v6676)
   t11 = zext<?>(v6679)
   t12 = zext<?>(v6716)
   t13 = zext<?>(v6774)
   t14 = zext<?>(v6777)
   t15 = zext<?>(v6792)
   t16 = zext<?>(v6802)
   t17 = zext<?>(v6812)
   t18 = zext<?>(v6820)
   t19 = zext<?>(v6829)
   t20 = zext<?>(v6832)
   t21 = zext<?>(v6840)
   t22 = concat(extract<63:16>(v6857), (extract<15:0>(v6679) + zext<?>(v6851)))
   t23 = zext<?>(v6867)
   t24 = zext<?>(v6876)
   t25 = zext<?>(v6887)
   t26 = zext<?>(v6911)
   t27 = zext<?>(v6914)
   t28 = zext<?>(v6922)
   t29 = concat(extract<63:16>(v6915), (extract<15:0>(v6914) + zext<?>(v6943)))
   t30 = concat(extract<63:16>(v6857), ((extract<15:0>(v6679) + zext<?>(v6851)) + zext<?>(v6970)))
   t31 = zext<?>(v6984)
   t32 = (v7006 - v7008)
   t33 = (v7010 + v6997)
   t34 = (v7026 + v7018)
   t35 = zext<?>(v7036)
   t36 = (v7055 + v7008)
   t37 = (v7118 - v7067)
   t38 = (v7210 + v7004)
   t39 = (v7225 - v7217)
   t40 = (v7235 + v7227)
   t41 = (v7277 - v3516)
   t42 = (v7279 - v7270)
   t43 = (v7306 + v7298)
   t44 = (v7270 + v3645)
   t45 = (v7324 + v7316)
   t46 = zext<?>(v7644)
   t47 = zext<?>(v7780)
   t48 = zext<?>(v7790)
   t49 = zext<?>(v7799)
   t50 = zext<?>(v7810)
   t51 = zext<?>(v8064)
   t52 = zext<?>(v8079)
   t53 = zext<?>(v8094)
   t54 = zext<?>(v8113)
   t55 = zext<?>(v8128)
   t56 = concat(extract<63:16>(v9228), extract<15:0>(v6679))
   t57 = zext<?>(v9415)
   t58 = zext<?>(v9434)
   t59 = zext<?>(v9442)
   t60 = zext<?>(v9464)
   t61 = zext<?>(v9485)
   t62 = concat(0x0, (((~(v9504) & ~(v9508)) == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v9520)
   t64 = concat(extract<63:16>(v9452), (extract<15:0>(v6679) + zext<?>(v9514)))
   t65 = zext<?>(v9531)
   t66 = (v9551 - v9544)
   t67 = (v9561 + v9553)
   t68 = (v9544 + v3645)
   t69 = (v9579 + v9571)
   t70 = concat(extract<63:8>(v9571), 0x6c)
   t71 = zext<?>(v9676)
   t72 = zext<?>(v10531)
   t73 = (v11576 - v11517)
   t74 = (v11586 + v11517)
   t75 = (v11622 - v11624)
   t76 = (v11685 - v11656)
   t77 = (v11675 + v11687)
   t78 = (v11835 + v11683)
   t79 = (v11858 & v11849)
   t80 = (v11683 >> 0x21)
   t81 = zext<?>(v11889)
   t82 = (v11890 << 0x21)
   t83 = (v11860 - v11656)
   t84 = (v11905 + v11898)
   t85 = (v11955 - v11962)
   t86 = (v11972 + v11964)
   t87 = (v11986 * v11962)
   t88 = (v11992 - v11962)
   t89 = (v11962 + v11982)
   t90 = (v11988 - v11982)
   t91 = (v11994 - v11982)
   t92 = (v12110 >> 0x3e)
   t93 = (v12108 - v12112)
   t94 = (v12129 + v12112)
   t95 = zext<?>(v12152)
   t96 = zext<?>(v12202)
   t97 = (v12203 + v12203)
   t98 = (v12177 + v12220)
   t99 = (v12222 - v12210)
  t100 = (v12218 & v12240)
  t101 = (v12230 & v12240)
  t102 = concat(0x0, ((v12265 == 1) ? 0x1 : 0x0))
  t103 = (v12232 & v12240)
  t104 = concat(0x0, (((~(v12289) & ~(v12293)) == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v12305)
  t106 = zext<?>(v12326)
  t107 = zext<?>(v12329)
  t108 = (v12330 << 0x21)
  t109 = (v12338 | v12273)
  t110 = (v12352 - v12345)
  t111 = (v12362 + v12345)
  t112 = (v12387 & 0xffffffffffff0000)
  t113 = (v12378 | v12389)
  t114 = (v12385 - v12396)
  t115 = (v13239 * v13237)
  t116 = (v13245 >> 0x20)
  t117 = (v13254 >> 0x3c)
  t118 = (v13247 >> (zext<64>(extract<7:0>(v13256)) & 0x3f))
  t119 = (v13263 ^ v13241)
  t120 = (v13270 * v13237)
  t121 = (v13277 ^ v13235)
  t122 = (v13288 * v13281)
  t123 = -(v13290)
  t124 = (v13306 * v13281)
  t125 = -(v13308)
  t126 = (v13324 * v13281)
  t127 = -(v13326)
  t128 = (v13342 * v13281)
  t129 = -(v13344)
  t130 = (v13360 * v13281)
  t131 = (v13366 ^ v13235)
  t132 = (v13368 ^ v13362)
  t133 = (v13382 * v13281)
  t134 = (v13388 - v13384)
  t135 = extract<63:56>(v2059)
  t136 = extract<55:48>(v2059)
  t137 = extract<47:40>(v2059)
  t138 = extract<39:32>(v2059)
  t139 = extract<31:24>(v2059)
  t140 = extract<23:16>(v2059)
  t141 = extract<15:8>(v2059)
  t142 = extract<63:56>(v2050)
  t143 = extract<55:48>(v2050)
  t144 = extract<47:40>(v2050)
  t145 = extract<39:32>(v2050)
  t146 = extract<31:24>(v2050)
  t147 = extract<23:16>(v2050)
  t148 = extract<15:8>(v2050)
  t149 = extract<63:56>(v2056)
  t150 = extract<55:48>(v2056)
  t151 = extract<47:40>(v2056)
  t152 = extract<39:32>(v2056)
  t153 = extract<31:24>(v2056)
  t154 = extract<23:16>(v2056)
  t155 = extract<15:8>(v2056)
  t156 = extract<63:56>(v2048)
  t157 = extract<55:48>(v2048)
  t158 = extract<47:40>(v2048)
  t159 = extract<39:32>(v2048)
  t160 = extract<31:24>(v2048)
  t161 = extract<23:16>(v2048)
  t162 = extract<15:8>(v2048)
  t163 = extract<63:56>(v2049)
  t164 = extract<55:48>(v2049)
  t165 = extract<47:40>(v2049)
  t166 = extract<39:32>(v2049)
  t167 = extract<31:24>(v2049)
  t168 = extract<23:16>(v2049)
  t169 = extract<15:8>(v2049)
  t170 = extract<63:56>(v2055)
  t171 = extract<55:48>(v2055)
  t172 = extract<47:40>(v2055)
  t173 = extract<39:32>(v2055)
  t174 = extract<31:24>(v2055)
  t175 = extract<23:16>(v2055)
  t176 = extract<15:8>(v2055)
  t177 = extract<63:56>(v2054)
  t178 = extract<55:48>(v2054)
  t179 = extract<47:40>(v2054)
  t180 = extract<39:32>(v2054)
  t181 = extract<31:24>(v2054)
  t182 = extract<23:16>(v2054)
  t183 = extract<15:8>(v2054)
  t184 = extract<63:56>(v2051)
  t185 = extract<55:48>(v2051)
  t186 = extract<47:40>(v2051)
  t187 = extract<39:32>(v2051)
  t188 = extract<31:24>(v2051)
  t189 = extract<23:16>(v2051)
  t190 = extract<15:8>(v2051)
  t191 = extract<63:56>(v2247)
  t192 = extract<55:48>(v2247)
  t193 = extract<47:40>(v2247)
  t194 = extract<39:32>(v2247)
  t195 = extract<31:24>(v2247)
  t196 = extract<23:16>(v2247)
  t197 = extract<15:8>(v2247)
  t198 = extract<63:56>(v2058)
  t199 = extract<55:48>(v2058)
  t200 = extract<47:40>(v2058)
  t201 = extract<39:32>(v2058)
  t202 = extract<31:24>(v2058)
  t203 = extract<23:16>(v2058)
  t204 = extract<15:8>(v2058)
  t205 = extract<63:56>(v2053)
  t206 = extract<55:48>(v2053)
  t207 = extract<47:40>(v2053)
  t208 = extract<39:32>(v2053)
  t209 = extract<31:24>(v2053)
  t210 = extract<23:16>(v2053)
  t211 = extract<15:8>(v2053)
  t212 = extract<63:56>(v2057)
  t213 = extract<55:48>(v2057)
  t214 = extract<47:40>(v2057)
  t215 = extract<39:32>(v2057)
  t216 = extract<31:24>(v2057)
  t217 = extract<23:16>(v2057)
  t218 = extract<15:8>(v2057)
  t219 = extract<63:56>(v3451)
  t220 = extract<55:48>(v3451)
  t221 = extract<47:40>(v3451)
  t222 = extract<39:32>(v3451)
  t223 = extract<31:24>(v3451)
  t224 = extract<23:16>(v3451)
  t225 = extract<15:8>(v3451)
  t226 = extract<63:56>(v3464)
  t227 = extract<55:48>(v3464)
  t228 = extract<47:40>(v3464)
  t229 = extract<39:32>(v3464)
  t230 = extract<31:24>(v3464)
  t231 = extract<23:16>(v3464)
  t232 = extract<15:8>(v3464)
  t233 = extract<63:56>(v3477)
  t234 = extract<55:48>(v3477)
  t235 = extract<47:40>(v3477)
  t236 = extract<39:32>(v3477)
  t237 = extract<31:24>(v3477)
  t238 = extract<23:16>(v3477)
  t239 = extract<15:8>(v3477)
  t240 = extract<63:56>(v3490)
  t241 = extract<55:48>(v3490)
  t242 = extract<47:40>(v3490)
  t243 = extract<39:32>(v3490)
  t244 = extract<31:24>(v3490)
  t245 = extract<23:16>(v3490)
  t246 = extract<15:8>(v3490)
  t247 = extract<63:56>(v3503)
  t248 = extract<55:48>(v3503)
  t249 = extract<47:40>(v3503)
  t250 = extract<39:32>(v3503)
  t251 = extract<31:24>(v3503)
  t252 = extract<23:16>(v3503)
  t253 = extract<15:8>(v3503)
  t254 = extract<63:56>(v3516)
  t255 = extract<55:48>(v3516)
  t256 = extract<47:40>(v3516)
  t257 = extract<39:32>(v3516)
  t258 = extract<31:24>(v3516)
  t259 = extract<23:16>(v3516)
  t260 = extract<15:8>(v3516)
  t261 = extract<63:56>(v3529)
  t262 = extract<55:48>(v3529)
  t263 = extract<47:40>(v3529)
  t264 = extract<39:32>(v3529)
  t265 = extract<31:24>(v3529)
  t266 = extract<23:16>(v3529)
  t267 = extract<15:8>(v3529)
  t268 = extract<63:56>(v3542)
  t269 = extract<55:48>(v3542)
  t270 = extract<47:40>(v3542)
  t271 = extract<39:32>(v3542)
  t272 = extract<31:24>(v3542)
  t273 = extract<23:16>(v3542)
  t274 = extract<15:8>(v3542)
  t275 = extract<63:56>(v3555)
  t276 = extract<55:48>(v3555)
  t277 = extract<47:40>(v3555)
  t278 = extract<39:32>(v3555)
  t279 = extract<31:24>(v3555)
  t280 = extract<23:16>(v3555)
  t281 = extract<15:8>(v3555)
  t282 = extract<63:56>(v3568)
  t283 = extract<55:48>(v3568)
  t284 = extract<47:40>(v3568)
  t285 = extract<39:32>(v3568)
  t286 = extract<31:24>(v3568)
  t287 = extract<23:16>(v3568)
  t288 = extract<15:8>(v3568)
  t289 = extract<63:56>(v3645)
  t290 = extract<55:48>(v3645)
  t291 = extract<47:40>(v3645)
  t292 = extract<39:32>(v3645)
  t293 = extract<31:24>(v3645)
  t294 = extract<23:16>(v3645)
  t295 = extract<15:8>(v3645)
  t296 = extract<31:0>(v6595)
  t297 = extract<31:0>(v6605)
  t298 = extract<31:0>(v6674)
  t299 = (v6676 >> 0x15)
  t300 = extract<63:56>(v6605)
  t301 = extract<55:48>(v6605)
  t302 = extract<47:40>(v6605)
  t303 = extract<39:32>(v6605)
  t304 = extract<31:24>(v6605)
  t305 = extract<23:16>(v6605)
  t306 = extract<15:8>(v6605)
  t307 = (extract<31:0>(v6605) >> 0x14)
  t308 = extract<31:24>(v6716)
  t309 = extract<23:16>(v6716)
  t310 = extract<15:8>(v6716)
  t311 = extract<7:0>(v6716)
  t312 = extract<31:0>(v6703)
  t313 = (v6774 & 0x1fffff)
  t314 = extract<31:24>(v6777)
  t315 = extract<23:16>(v6777)
  t316 = extract<15:8>(v6777)
  t317 = extract<7:0>(v6777)
  t318 = (v6631 & 0x1fffff)
  t319 = (v6631 & 0xd00f7)
  t320 = (v6812 + v6812)
  t321 = extract<31:0>((0x1d00f7 + v6646))
  t322 = (v6829 & 0x1fffff)
  t323 = -(v6820)
  t324 = (v6840 + v6631)
  t325 = (v6867 + 0x1d00f7)
  t326 = (v6802 >> 0x14)
  t327 = extract<31:0>((v6888 + (v6903 * 0x2)))
  t328 = (v6911 & 0x783)
  t329 = (v6876 & 0x1fffff)
  t330 = extract<63:56>(v6923)
  t331 = extract<55:48>(v6923)
  t332 = extract<47:40>(v6923)
  t333 = extract<39:32>(v6923)
  t334 = extract<31:24>(v6922)
  t335 = extract<23:16>(v6922)
  t336 = extract<15:8>(v6922)
  t337 = (v6832 - v6922)
  t338 = (v6832 - v6802)
  t339 = (extract<31:0>(v6976) - extract<31:0>(v6949))
  t340 = (v6984 << 0x15)
  t341 = extract<63:56>(v7037)
  t342 = extract<55:48>(v7037)
  t343 = extract<47:40>(v7037)
  t344 = extract<39:32>(v7037)
  t345 = extract<31:24>(v7036)
  t346 = extract<23:16>(v7036)
  t347 = extract<15:8>(v7036)
  t348 = extract<63:56>(v7059)
  t349 = extract<55:48>(v7059)
  t350 = extract<47:40>(v7059)
  t351 = extract<39:32>(v7059)
  t352 = extract<31:24>(v7059)
  t353 = extract<23:16>(v7059)
  t354 = extract<15:8>(v7059)
  t355 = extract<63:56>(v7151)
  t356 = extract<55:48>(v7151)
  t357 = extract<47:40>(v7151)
  t358 = extract<39:32>(v7151)
  t359 = extract<31:24>(v7151)
  t360 = extract<23:16>(v7151)
  t361 = extract<15:8>(v7151)
  t362 = extract<63:56>(v7249)
  t363 = extract<55:48>(v7249)
  t364 = extract<47:40>(v7249)
  t365 = extract<39:32>(v7249)
  t366 = extract<31:24>(v7249)
  t367 = extract<23:16>(v7249)
  t368 = extract<15:8>(v7249)
  t369 = extract<63:56>(v7279)
  t370 = extract<55:48>(v7279)
  t371 = extract<47:40>(v7279)
  t372 = extract<39:32>(v7279)
  t373 = extract<31:24>(v7279)
  t374 = extract<23:16>(v7279)
  t375 = extract<15:8>(v7279)
  t376 = extract<63:56>(v7338)
  t377 = extract<55:48>(v7338)
  t378 = extract<47:40>(v7338)
  t379 = extract<39:32>(v7338)
  t380 = extract<31:24>(v7338)
  t381 = extract<23:16>(v7338)
  t382 = extract<15:8>(v7338)
  t383 = extract<31:0>(v7642)
  t384 = (v7644 & 0x74b5c)
  t385 = (v7644 + 0x74b5c)
  t386 = (v7780 + v7780)
  t387 = (v7790 - v7799)
  t388 = extract<63:56>(v7811)
  t389 = extract<55:48>(v7811)
  t390 = extract<47:40>(v7811)
  t391 = extract<39:32>(v7811)
  t392 = extract<31:24>(v7810)
  t393 = extract<23:16>(v7810)
  t394 = extract<15:8>(v7810)
  t395 = (v7644 & 0x1fffff)
  t396 = extract<31:24>(v8064)
  t397 = extract<23:16>(v8064)
  t398 = extract<15:8>(v8064)
  t399 = extract<7:0>(v8064)
  t400 = extract<31:24>(v8079)
  t401 = extract<23:16>(v8079)
  t402 = extract<15:8>(v8079)
  t403 = extract<7:0>(v8079)
  t404 = extract<63:56>(v8095)
  t405 = extract<55:48>(v8095)
  t406 = extract<47:40>(v8095)
  t407 = extract<39:32>(v8095)
  t408 = extract<31:24>(v8094)
  t409 = extract<23:16>(v8094)
  t410 = extract<15:8>(v8094)
  t411 = extract<31:24>(v8113)
  t412 = extract<23:16>(v8113)
  t413 = extract<15:8>(v8113)
  t414 = extract<7:0>(v8113)
  t415 = (v7790 & 0x1fffff)
  t416 = extract<31:24>(v8128)
  t417 = extract<23:16>(v8128)
  t418 = extract<15:8>(v8128)
  t419 = extract<7:0>(v8128)
  t420 = extract<31:0>(v9282)
  t421 = (v8094 >> 0x14)
  t422 = extract<31:0>((v9435 + (v9424 * 0x2)))
  t423 = (v7810 & 0x1fffff)
  t424 = extract<63:56>(v9465)
  t425 = extract<55:48>(v9465)
  t426 = extract<47:40>(v9465)
  t427 = extract<39:32>(v9465)
  t428 = extract<31:24>(v9464)
  t429 = extract<23:16>(v9464)
  t430 = extract<15:8>(v9464)
  t431 = (v9415 & 0xe1)
  t432 = (v9464 - v8128)
  t433 = (v8128 - v8113)
  t434 = extract<31:0>((v9510 + (v9486 * 0x2)))
  t435 = (extract<31:0>(v9523) - v9520)
  t436 = (v9531 << 0x15)
  t437 = extract<63:56>(v9677)
  t438 = extract<55:48>(v9677)
  t439 = extract<47:40>(v9677)
  t440 = extract<39:32>(v9677)
  t441 = extract<31:24>(v9676)
  t442 = extract<23:16>(v9676)
  t443 = extract<15:8>(v9676)
  t444 = extract<31:0>((0xfffffffff8200000 + (v10529 + v10527)))
  t445 = extract<31:24>((0xfffffffff8200000 + (v10529 + v10527)))
  t446 = extract<23:16>((0xfffffffff8200000 + (v10529 + v10527)))
  t447 = extract<15:8>((0xfffffffff8200000 + (v10529 + v10527)))
  t448 = extract<7:0>((0xfffffffff8200000 + (v10529 + v10527)))
  t449 = extract<63:56>(v11590)
  t450 = extract<55:48>(v11590)
  t451 = extract<47:40>(v11590)
  t452 = extract<39:32>(v11590)
  t453 = extract<31:24>(v11590)
  t454 = extract<23:16>(v11590)
  t455 = extract<15:8>(v11590)
  t456 = (v11860 - v11851)
  t457 = ((0x76670ae5 + extract<31:0>(v11867)) + zext<?>(v11883))
  t458 = extract<63:56>(v12070)
  t459 = extract<55:48>(v12070)
  t460 = extract<47:40>(v12070)
  t461 = extract<39:32>(v12070)
  t462 = extract<31:24>(v12070)
  t463 = extract<23:16>(v12070)
  t464 = extract<15:8>(v12070)
  t465 = extract<63:56>(v12133)
  t466 = extract<55:48>(v12133)
  t467 = extract<47:40>(v12133)
  t468 = extract<39:32>(v12133)
  t469 = extract<31:24>(v12133)
  t470 = extract<23:16>(v12133)
  t471 = extract<15:8>(v12133)
  t472 = (0x843e7373 & v12152)
  t473 = (v12249 - v12220)
  t474 = (v12273 - v12249)
  t475 = (v12157 - v12153)
  t476 = (extract<31:0>(v12271) + zext<?>(v12299))
  t477 = (v12157 - v12242)
  t478 = extract<31:0>((0xffffffff9c200000 + (v12324 + v12322)))
  t479 = (v12305 - (extract<31:0>(v12295) + zext<?>(v12316)))
  t480 = extract<31:24>((0xffffffff9c200000 + (v12324 + v12322)))
  t481 = extract<23:16>((0xffffffff9c200000 + (v12324 + v12322)))
  t482 = extract<15:8>((0xffffffff9c200000 + (v12324 + v12322)))
  t483 = extract<7:0>((0xffffffff9c200000 + (v12324 + v12322)))
  t484 = extract<63:56>(v12641)
  t485 = extract<55:48>(v12641)
  t486 = extract<47:40>(v12641)
  t487 = extract<39:32>(v12641)
  t488 = extract<31:24>(v12641)
  t489 = extract<23:16>(v12641)
  t490 = extract<15:8>(v12641)
  t491 = extract<63:56>(v11943)
  t492 = extract<55:48>(v11943)
  t493 = extract<47:40>(v11943)
  t494 = extract<39:32>(v11943)
  t495 = extract<31:24>(v11943)
  t496 = extract<23:16>(v11943)
  t497 = extract<15:8>(v11943)
  t498 = extract<63:56>(v12665)
  t499 = extract<55:48>(v12665)
  t500 = extract<47:40>(v12665)
  t501 = extract<39:32>(v12665)
  t502 = extract<31:24>(v12665)
  t503 = extract<23:16>(v12665)
  t504 = extract<15:8>(v12665)
  t505 = extract<63:56>(v12678)
  t506 = extract<55:48>(v12678)
  t507 = extract<47:40>(v12678)
  t508 = extract<39:32>(v12678)
  t509 = extract<31:24>(v12678)
  t510 = extract<23:16>(v12678)
  t511 = extract<15:8>(v12678)
  t512 = extract<63:56>(v12366)
  t513 = extract<55:48>(v12366)
  t514 = extract<47:40>(v12366)
  t515 = extract<39:32>(v12366)
  t516 = extract<31:24>(v12366)
  t517 = extract<23:16>(v12366)
  t518 = extract<15:8>(v12366)
  t519 = extract<63:56>(v12429)
  t520 = extract<55:48>(v12429)
  t521 = extract<47:40>(v12429)
  t522 = extract<39:32>(v12429)
  t523 = extract<31:24>(v12429)
  t524 = extract<23:16>(v12429)
  t525 = extract<15:8>(v12429)
  t526 = extract<63:56>(v13097)
  t527 = extract<55:48>(v13097)
  t528 = extract<47:40>(v13097)
  t529 = extract<39:32>(v13097)
  t530 = extract<31:24>(v13097)
  t531 = extract<23:16>(v13097)
  t532 = extract<15:8>(v13097)
  t533 = extract<63:56>(v13101)
  t534 = extract<55:48>(v13101)
  t535 = extract<47:40>(v13101)
  t536 = extract<39:32>(v13101)
  t537 = extract<31:24>(v13101)
  t538 = extract<23:16>(v13101)
  t539 = extract<15:8>(v13101)
  t540 = extract<63:56>(v13117)
  t541 = extract<55:48>(v13117)
  t542 = extract<47:40>(v13117)
  t543 = extract<39:32>(v13117)
  t544 = extract<31:24>(v13117)
  t545 = extract<23:16>(v13117)
  t546 = extract<15:8>(v13117)
  t547 = extract<63:56>(v13075)
  t548 = extract<55:48>(v13075)
  t549 = extract<47:40>(v13075)
  t550 = extract<39:32>(v13075)
  t551 = extract<31:24>(v13075)
  t552 = extract<23:16>(v13075)
  t553 = extract<15:8>(v13075)
  t554 = extract<63:56>(v13109)
  t555 = extract<55:48>(v13109)
  t556 = extract<47:40>(v13109)
  t557 = extract<39:32>(v13109)
  t558 = extract<31:24>(v13109)
  t559 = extract<23:16>(v13109)
  t560 = extract<15:8>(v13109)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d39afc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805aa91f: mov rbp, rsp
    rbp = v2770;

    // 0x1805aa929: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x1805aa931: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1805aa940: sub r10, rsi
    r10 = v2796;

    // 0x1805aa996: setb bl
    rbx = t1;

    // 0x1805aa9a6: mov rdi, rsi
    rdi = v2792;

    // 0x1805aa9a9: xor rdi, rdx
    rdi = v2901;

    // 0x1805aa9b0: mov rax, rdi
    rax = v2912;

    // 0x1805aa9c2: mov r8, rdi
    r8 = v2912;

    // 0x1805aa9d7: mov r9, r8
    r9 = v2969;

    // 0x1805aa9e4: mov rdi, rsi
    rdi = v2792;

    // 0x1805aa9e7: xor rdi, rdx
    rdi = v2975;

    // 0x1805aa9ee: mov rax, rdi
    rax = v2986;

    // 0x1805aa9f5: mov r8, rdi
    r8 = v2986;

    // 0x1805aaa0d: mov r11, r9
    r11 = v2973;

    // 0x1805aaa27: mov r8, rsi
    r8 = v2792;

    // 0x1805aaa2a: xor r8, rdx
    r8 = v3048;

    // 0x1805aaa31: mov rax, r8
    rax = v3059;

    // 0x1805aaa38: mov r9, r8
    r9 = v3059;

    // 0x1805aaa94: mov r8, rsi
    r8 = v2792;

    // 0x1805aaa97: xor r8, rdi
    r8 = v3187;

    // 0x1805aaa9e: mov rax, r8
    rax = v3198;

    // 0x1805aaaa5: mov r9, r8
    r9 = v3198;

    // 0x1805aaae9: add rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1805aab03: mov rax, rsi
    rax = v2792;

    // 0x1805aab06: mov r11, rsi
    r11 = v2792;

    // 0x1805aab23: or rcx, rdi
    rcx = v3319;

    // 0x1805aab29: mov rax, rsi
    rax = v2792;

    // 0x1805aab45: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x1805aab50: mov r8, qword ptr [r12 + 8]
    r8 = v2059;

    // 0x1805aab5c: mov rdi, qword ptr [r12 + 0x38]
    rdi = v2050;

    // 0x1805aab68: mov rdi, qword ptr [r12 + 0x78]
    rdi = v2048;

    // 0x1805aab74: mov r8, qword ptr [r12 + 0x80]
    r8 = v2049;

    // 0x1805aab83: mov r8, qword ptr [r12 + 0xa0]
    r8 = v2055;

    // 0x1805aab92: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x1805aaba1: mov r8, qword ptr [r12 + 0xc8]
    r8 = v2051;

    // 0x1805aabb0: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1805aabbc: mov r8, qword ptr [r12 + 0x120]
    r8 = v2058;

    // 0x1805aabcb: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x1805aac0b: add rcx, rsi
    rcx = v3625;

    // 0x1805aac0e: imul rcx, qword ptr [rbp - 0x88]
    rcx = v3633;

    // 0x1805aac16: sub rdi, rax
    rdi = t2;

    // 0x1805aac2d: add rsi, rdi
    rsi = t3;

    // 0x1805aac30: sub rsi, rcx
    rsi = t4;

    // 0x1805aac3d: add r9, rsi
    r9 = t5;

    // 0x1805aac47: mov rdx, r11
    rdx = v3328;

    // 0x1805aac58: mov r8, r13
    r8 = v2794;

    // 0x1805aac65: mov rcx, r13
    rcx = v3735;

    // 0x1805aac82: mov r14, r11
    r14 = v3328;

    // 0x1805aac85: xor r14, rbx
    r14 = v3757;

    // 0x1805aac8c: mov rsi, r14
    rsi = v3768;

    // 0x1805aac9a: mov r11, r14
    r11 = v3768;

    // 0x1805aacb4: mov r15, rdx
    r15 = v3711;

    // 0x1805aacb7: xor r15, r14
    r15 = v3825;

    // 0x1805aacbe: mov rsi, r15
    rsi = v3836;

    // 0x1805aacc5: mov rdi, r15
    rdi = v3836;

    // 0x1805aacea: mov r14, rdx
    r14 = v3711;

    // 0x1805aacf1: xor r14, rbx
    r14 = v3891;

    // 0x1805aacf8: mov rsi, r14
    rsi = v3913;

    // 0x1805aacff: mov r15, r14
    r15 = v3913;

    // 0x1805aad4c: xor rdx, r11
    rdx = v4013;

    // 0x1805aad53: mov rsi, rdx
    rsi = v4022;

    // 0x1805aad5a: mov r15, rdx
    r15 = v4022;

    // 0x1805aada4: add rcx, r10
    rcx = v4106;

    // 0x1805aadb4: mov rsi, r13
    rsi = v3735;

    // 0x1805aadca: mov rsi, rax
    rsi = v4094;

    // 0x1805aadde: add rax, r10
    rax = v4167;

    // 0x1805aadee: mov r9, r13
    r9 = v3735;

    // 0x1805aae15: add r9, r11
    r9 = v4226;

    // 0x1805aae25: mov r10, r13
    r10 = v3735;

    // 0x1805aae4c: add r10, rbx
    r10 = v4285;

    // 0x1805aae60: mov r11, r13
    r11 = v3735;

    // 0x1805aae87: add r11, r14
    r11 = v4355;

    // 0x1805aaebf: add rbx, r15
    rbx = v4412;

    // 0x1805aaec2: mov r8, qword ptr [rbp - 0x90]
    r8 = v2853;

    // 0x1805aaee1: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3711;

    // 0x1805aaf03: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3330;

    // 0x1805aaf0b: mov r13, r12
    r13 = v4512;

    // 0x1805aaf12: or r14, r13
    r14 = v4475;

    // 0x1805aaf46: add r14, r15
    r14 = v4574;

    // 0x1805aaf49: imul r14, qword ptr [rbp - 0x88]
    r14 = v4582;

    // 0x1805aaf51: mov r15, rsi
    r15 = v4469;

    // 0x1805aaf5e: sub r12, rsi
    r12 = v4604;

    // 0x1805aaf68: add r15, r12
    r15 = v4618;

    // 0x1805aaf75: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3726;

    // 0x1805aaf7c: sub r12, rsi
    r12 = v4638;

    // 0x1805aaf8c: mov r12, rdx
    r12 = v4572;

    // 0x1805aafd9: mov rbx, r8
    rbx = v4443;

    // 0x1805aafdc: add r13, rsi
    r13 = v4469;

    // 0x1805aaff8: mov rax, qword ptr [rbp - 0x40]
    rax = v3330;

    // 0x1805aaffe: mov rdx, rax
    rdx = v4810;

    // 0x1805ab005: or r8, rdx
    r8 = v4784;

    // 0x1805ab029: or r8, rax
    r8 = v4860;

    // 0x1805ab033: mov rax, r12
    rax = v4663;

    // 0x1805ab045: mov r10, rdi
    r10 = v4636;

    // 0x1805ab066: mov rax, rsi
    rax = v4469;

    // 0x1805ab070: mov r14, rsi
    r14 = v4469;

    // 0x1805ab07b: mov r9, rsi
    r9 = v4469;

    // 0x1805ab08f: or rcx, rax
    rcx = v4984;

    // 0x1805ab099: mov rax, rsi
    rax = v5023;

    // 0x1805ab0a2: mov r13, qword ptr [rbp - 0x68]
    r13 = v4087;

    // 0x1805ab0aa: add rax, rcx
    rax = v5035;

    // 0x1805ab0de: or rcx, rax
    rcx = v5098;

    // 0x1805ab0e1: mov rax, rsi
    rax = v5023;

    // 0x1805ab0ee: add rax, rcx
    rax = v5158;

    // 0x1805ab0f1: mov rsi, rax
    rsi = v5170;

    // 0x1805ab0f4: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4678;

    // 0x1805ab0fe: mov rax, qword ptr [rbp - 0x128]
    rax = v4665;

    // 0x1805ab112: mov rdx, rcx
    rdx = v5180;

    // 0x1805ab115: mov r10, rax
    r10 = v5184;

    // 0x1805ab133: mov r9, rdx
    r9 = v5206;

    // 0x1805ab1ed: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3711;

    // 0x1805ab210: or rcx, rax
    rcx = v5552;

    // 0x1805ab22b: add rax, rcx
    rax = v5603;

    // 0x1805ab22e: mov r8, rax
    r8 = v5615;

    // 0x1805ab231: mov rax, rsi
    rax = v5546;

    // 0x1805ab24d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3726;

    // 0x1805ab269: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4691;

    // 0x1805ab282: mov r14, qword ptr [rbp - 0x90]
    r14 = v2853;

    // 0x1805ab296: mov r9, rdx
    r9 = v5713;

    // 0x1805ab34d: mov r8, qword ptr [rbp - 0x30]
    r8 = v3711;

    // 0x1805ab362: mov r13, qword ptr [rbp - 8]
    r13 = v4953;

    // 0x1805ab369: mov r10, qword ptr [rbp - 0x40]
    r10 = v4973;

    // 0x1805ab377: or rcx, rax
    rcx = v6080;

    // 0x1805ab393: add rax, rcx
    rax = v6135;

    // 0x1805ab396: mov r9, rax
    r9 = v6147;

    // 0x1805ab399: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4717;

    // 0x1805ab3a2: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4704;

    // 0x1805ab3b0: mov rbx, rsi
    rbx = v6157;

    // 0x1805ab3b3: mov rdi, rcx
    rdi = v6161;

    // 0x1805ab3c6: mov r11, rdx
    r11 = v6205;

    // 0x1805ab48c: or rcx, rax
    rcx = v6499;

    // 0x1805ab4a8: add rax, rcx
    rax = v6550;

    // 0x1805ab4ab: mov rbx, rax
    rbx = v6562;

    // 0x1805ab4b8: mov r13, qword ptr [rbp - 0x60]
    r13 = v3726;

    // 0x1805ab4cc: mov rax, qword ptr [rbp - 0x100]
    rax = v3503;

    // 0x1805ab4d3: shr rax, 2
    rax = t6;

    // 0x1805ab4d7: mov eax, eax
    rax = t7;

    // 0x1805ab4d9: imul rcx, rax
    rcx = t8;

    // 0x1805ab4dd: mov rax, qword ptr [rbp - 0x120]
    rax = v4730;

    // 0x1805ab4ef: lea edx, [rax + rcx]
    rdx = t9;

    // 0x1805ab4f2: mov r9, rax
    r9 = v6609;

    // 0x1805ab4f5: mov r11d, edx
    r11 = t9;

    // 0x1805ab4f8: sub edx, edi
    rdx = t9;

    // 0x1805ab4fa: sub edx, edi
    rdx = t9;

    // 0x1805ab509: mov rax, rcx
    rax = v6605;

    // 0x1805ab50c: mov r10d, eax
    r10 = t10;

    // 0x1805ab50f: shr r10d, 0x15
    r10 = t11;

    // 0x1805ab51e: mov rdi, rcx
    rdi = v6605;

    // 0x1805ab528: shr ecx, 0x14
    rcx = t12;

    // 0x1805ab536: lea ecx, [rsi + r10]
    rcx = t11;

    // 0x1805ab53a: sub ecx, eax
    rcx = t11;

    // 0x1805ab54d: mov eax, edi
    rax = t13;

    // 0x1805ab54f: and eax, r12d
    rax = t14;

    // 0x1805ab558: and r11d, r12d
    r11 = t15;

    // 0x1805ab55b: mov eax, edx
    rax = t9;

    // 0x1805ab55d: and eax, r12d
    rax = t16;

    // 0x1805ab560: mov r9d, edx
    r9 = t9;

    // 0x1805ab563: and r9d, 0xd00f7
    r9 = t17;

    // 0x1805ab56a: add r9d, r9d
    r9 = t18;

    // 0x1805ab56d: lea r14d, [rdx + 0x1d00f7]
    r14 = t19;

    // 0x1805ab574: and r14d, r12d
    r14 = t20;

    // 0x1805ab577: neg r9d
    r9 = t21;

    // 0x1805ab57d: mov rdi, rcx
    rdi = v6742;

    // 0x1805ab580: adc di, 0
    rdi = t22;

    // 0x1805ab584: add r9d, edx
    r9 = t23;

    // 0x1805ab587: add r9d, 0x1d00f7
    r9 = t24;

    // 0x1805ab58e: mov edx, eax
    rdx = t16;

    // 0x1805ab590: shr edx, 0x14
    rdx = t25;

    // 0x1805ab596: sbb di, 0
    rdi = t22;

    // 0x1805ab59a: lea ecx, [rdx + rdi*2]
    rcx = t26;

    // 0x1805ab59d: and ecx, 0x783
    rcx = t27;

    // 0x1805ab5a3: and r9d, r12d
    r9 = t28;

    // 0x1805ab5b0: adc cx, 0
    rcx = t29;

    // 0x1805ab5b4: mov rdx, qword ptr [rbp - 0x198]
    rdx = v4930;

    // 0x1805ab5bb: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4876;

    // 0x1805ab5c2: mov r8, qword ptr [rbp - 0x18]
    r8 = v4904;

    // 0x1805ab5ce: adc di, 0
    rdi = t30;

    // 0x1805ab5d2: sub edi, ecx
    rdi = t31;

    // 0x1805ab5d4: mov rdx, rdi
    rdx = v6985;

    // 0x1805ab5e4: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3542;

    // 0x1805ab5e8: mov rcx, rdi
    rcx = v7004;

    // 0x1805ab5f2: sub rcx, r12
    rcx = t32;

    // 0x1805ab5f5: add rcx, rax
    rcx = t33;

    // 0x1805ab602: add rax, rcx
    rax = t34;

    // 0x1805ab605: shl edx, 0x15
    rdx = t35;

    // 0x1805ab60f: imul rax, qword ptr [rbp - 0x88]
    rax = v7028;

    // 0x1805ab617: add rax, r12
    rax = t36;

    // 0x1805ab61a: mov rdx, rax
    rdx = v7059;

    // 0x1805ab624: mov r8, qword ptr [rbp - 0x30]
    r8 = v3711;

    // 0x1805ab63d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4973;

    // 0x1805ab648: or rcx, rax
    rcx = v7086;

    // 0x1805ab652: mov rax, r9
    rax = v7125;

    // 0x1805ab658: sub rcx, rdx
    rcx = t37;

    // 0x1805ab65b: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4087;

    // 0x1805ab663: add rax, rcx
    rax = v7137;

    // 0x1805ab677: sub rax, r8
    rax = v7172;

    // 0x1805ab69b: add rax, rdi
    rax = t38;

    // 0x1805ab69e: mov rcx, r12
    rcx = v7008;

    // 0x1805ab6a1: sub rcx, rax
    rcx = t39;

    // 0x1805ab6ae: add rdx, rcx
    rdx = t40;

    // 0x1805ab6b9: add rdx, rax
    rdx = v7217;

    // 0x1805ab6d0: mov rcx, r9
    rcx = v7125;

    // 0x1805ab6d3: sub rcx, qword ptr [rbp - 0x1a0]
    rcx = t41;

    // 0x1805ab6e1: sub rcx, rax
    rcx = t42;

    // 0x1805ab6ee: add rdx, rcx
    rdx = t43;

    // 0x1805ab6f1: add rax, qword ptr [rbp - 0x190]
    rax = t44;

    // 0x1805ab702: add rcx, rax
    rcx = t45;

    // 0x1805ab709: add rcx, rdx
    rcx = v7326;

    // 0x1805ab713: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4691;

    // 0x1805ab71a: mov r9, qword ptr [rbp - 0x130]
    r9 = v4678;

    // 0x1805ab725: mov r12, qword ptr [rbp - 0x128]
    r12 = v4665;

    // 0x1805ab72c: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4717;

    // 0x1805ab739: mov r8, qword ptr [rbp - 0x120]
    r8 = v4730;

    // 0x1805ab740: mov rbx, qword ptr [rbp - 0x110]
    rbx = v4704;

    // 0x1805ab756: mov rax, r9
    rax = v7359;

    // 0x1805ab792: mov rdx, r12
    rdx = v7363;

    // 0x1805ab7c9: mov rsi, qword ptr [rbp - 0x188]
    rsi = v6605;

    // 0x1805ab7d0: lea edx, [rcx + rsi]
    rdx = t46;

    // 0x1805ab7d5: sub edx, ebx
    rdx = t46;

    // 0x1805ab7d9: sub edx, eax
    rdx = t46;

    // 0x1805ab7e7: sub edx, r12d
    rdx = t46;

    // 0x1805ab7f1: mov rax, qword ptr [rbp - 0x180]
    rax = v5703;

    // 0x1805ab7f8: lea esi, [rdx + rax]
    rsi = t46;

    // 0x1805ab7fb: sub esi, ecx
    rsi = t46;

    // 0x1805ab7fd: mov r12d, edx
    r12 = t46;

    // 0x1805ab800: sub edx, ecx
    rdx = t46;

    // 0x1805ab802: mov r14d, edx
    r14 = t46;

    // 0x1805ab809: mov r9d, esi
    r9 = t46;

    // 0x1805ab80c: sub esi, edx
    rsi = t46;

    // 0x1805ab813: mov ecx, esi
    rcx = t46;

    // 0x1805ab815: and ecx, eax
    rcx = t47;

    // 0x1805ab817: mov edx, esi
    rdx = t46;

    // 0x1805ab819: add esi, eax
    rsi = t48;

    // 0x1805ab81b: add ecx, ecx
    rcx = t49;

    // 0x1805ab81d: mov edi, esi
    rdi = t48;

    // 0x1805ab81f: sub esi, ecx
    rsi = t50;

    // 0x1805ab830: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v6656;

    // 0x1805ab83d: mov rax, qword ptr [rbp - 0x90]
    rax = v2853;

    // 0x1805ab844: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7151;

    // 0x1805ab850: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7189;

    // 0x1805ab85b: add rcx, qword ptr [rbp - 0x30]
    rcx = v3711;

    // 0x1805ab866: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7338;

    // 0x1805ab887: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7437;

    // 0x1805ab899: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7482;

    // 0x1805ab8a6: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7579;

    // 0x1805ab8b3: mov rcx, qword ptr [rbp - 8]
    rcx = v7622;

    // 0x1805ab8cd: and r9d, eax
    r9 = t51;

    // 0x1805ab8d7: and r12d, eax
    r12 = t52;

    // 0x1805ab8e1: and r14d, eax
    r14 = t53;

    // 0x1805ab8eb: and edx, eax
    rdx = t54;

    // 0x1805ab8f0: and edi, eax
    rdi = t55;

    // 0x1805ab8f8: mov rax, qword ptr [rbp - 0x38]
    rax = v5852;

    // 0x1805ab902: mov rdx, rbx
    rdx = v7841;

    // 0x1805ab905: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6205;

    // 0x1805ab93d: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5057;

    // 0x1805ab947: add r10d, ebx
    r10 = t11;

    // 0x1805ab94a: add r10d, r15d
    r10 = t11;

    // 0x1805ab94d: add r10d, ecx
    r10 = t11;

    // 0x1805ab952: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7923;

    // 0x1805ab975: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5467;

    // 0x1805ab97c: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v5528;

    // 0x1805ab9a5: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7952;

    // 0x1805ab9ca: mov r14, qword ptr [rbp - 0x78]
    r14 = v7984;

    // 0x1805ab9da: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8145;

    // 0x1805aba09: mov rsi, qword ptr [rbp - 8]
    rsi = v8016;

    // 0x1805aba28: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v5228;

    // 0x1805aba39: mov rdi, r14
    rdi = v8457;

    // 0x1805aba44: mov rsi, qword ptr [rbp - 0x80]
    rsi = v8168;

    // 0x1805aba7f: mov r14d, dword ptr [rbp - 0x14c]
    r14 = t52;

    // 0x1805abaa3: mov rdi, qword ptr [rbp - 0x178]
    rdi = v5359;

    // 0x1805abaaf: mov rax, qword ptr [rbp - 8]
    rax = v8016;

    // 0x1805abb09: mov rax, qword ptr [rbp - 0xf0]
    rax = v8046;

    // 0x1805abb61: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5883;

    // 0x1805abb6a: add edx, r10d
    rdx = t11;

    // 0x1805abb6d: add edx, r11d
    rdx = t11;

    // 0x1805abb70: sub edx, edi
    rdx = t11;

    // 0x1805abb72: add edx, r9d
    rdx = t11;

    // 0x1805abb7c: sub edx, r9d
    rdx = t11;

    // 0x1805abb7f: sub edx, r13d
    rdx = t11;

    // 0x1805abb82: sub edx, ebx
    rdx = t11;

    // 0x1805abb84: add edx, esi
    rdx = t11;

    // 0x1805abb8b: sub edx, ecx
    rdx = t11;

    // 0x1805abb8d: sub edx, r14d
    rdx = t11;

    // 0x1805abb93: add edx, edi
    rdx = t11;

    // 0x1805abb95: sub edx, r8d
    rdx = t11;

    // 0x1805abb98: sub edx, r12d
    rdx = t11;

    // 0x1805abb9e: mov r15, rdx
    r15 = v9218;

    // 0x1805abba1: mov eax, dword ptr [rbp - 0x94]
    rax = t51;

    // 0x1805abba7: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v8095;

    // 0x1805abbb0: mov r8, rdx
    r8 = v9232;

    // 0x1805abbb3: adc r15w, 0
    r15 = t56;

    // 0x1805abbb8: mov rdx, qword ptr [rbp - 0x1d0]
    rdx = v5998;

    // 0x1805abbbf: mov r13, qword ptr [rbp - 0x1c8]
    r13 = v6056;

    // 0x1805abbd5: sbb r15w, ax
    r15 = t56;

    // 0x1805abbd9: mov r13, qword ptr [rbp - 0x1e0]
    r13 = v5755;

    // 0x1805abbec: sub r10d, dword ptr [rbp - 0x44]
    r10 = t11;

    // 0x1805abbf0: add r10d, r11d
    r10 = t11;

    // 0x1805abbf3: sub r10d, dword ptr [rbp - 0x70]
    r10 = t11;

    // 0x1805abbf7: add r10d, dword ptr [rbp - 0x4c]
    r10 = t11;

    // 0x1805abbfb: sub r10d, r9d
    r10 = t11;

    // 0x1805abbfe: sub r10d, dword ptr [rbp - 0x18]
    r10 = t11;

    // 0x1805abc02: sub r10d, dword ptr [rbp - 0x38]
    r10 = t11;

    // 0x1805abc06: add r10d, ebx
    r10 = t11;

    // 0x1805abc09: sub r10d, ecx
    r10 = t11;

    // 0x1805abc0c: sub r10d, r14d
    r10 = t11;

    // 0x1805abc0f: add r10d, edi
    r10 = t11;

    // 0x1805abc12: sub r10d, dword ptr [rbp - 0x28]
    r10 = t11;

    // 0x1805abc16: sub r10d, esi
    r10 = t11;

    // 0x1805abc19: sub r10d, eax
    r10 = t11;

    // 0x1805abc1f: sub r15d, eax
    r15 = t57;

    // 0x1805abc22: sub r10d, eax
    r10 = t11;

    // 0x1805abc25: mov rax, r8
    rax = v9242;

    // 0x1805abc28: shr eax, 0x14
    rax = t58;

    // 0x1805abc2b: lea eax, [rax + r10*2]
    rax = t59;

    // 0x1805abc35: sub r15d, eax
    r15 = t57;

    // 0x1805abc38: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7811;

    // 0x1805abc44: and edx, eax
    rdx = t60;

    // 0x1805abc4d: mov eax, r15d
    rax = t57;

    // 0x1805abc50: and eax, 0xe1
    rax = t61;

    // 0x1805abc57: mov esi, dword ptr [rbp - 0x98]
    rsi = t55;

    // 0x1805abc5f: seta cl
    rcx = t62;

    // 0x1805abc65: lea eax, [rcx + rax*2]
    rax = t63;

    // 0x1805abc68: adc r15w, 0
    r15 = t64;

    // 0x1805abc6d: sub r15d, eax
    r15 = t65;

    // 0x1805abc7a: mov r10, qword ptr [rbp - 0x60]
    r10 = v3726;

    // 0x1805abc81: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v7279;

    // 0x1805abc88: sub rdx, rcx
    rdx = t66;

    // 0x1805abc95: add rax, rdx
    rax = t67;

    // 0x1805abc98: add rcx, qword ptr [rbp - 0x190]
    rcx = t68;

    // 0x1805abca9: add r9, rcx
    r9 = t69;

    // 0x1805abcb6: mov r12, qword ptr [rbp - 0x30]
    r12 = v3711;

    // 0x1805abcba: mov rdi, r12
    rdi = v9591;

    // 0x1805abcbd: xor rdi, rdx
    rdi = v9589;

    // 0x1805abcc4: mov rsi, rdi
    rsi = v9602;

    // 0x1805abccb: mov r8, rdi
    r8 = v9602;

    // 0x1805abcce: mov cl, byte ptr [rbp - 9]
    rcx = t70;

    // 0x1805abcde: add r9, rax
    r9 = v9581;

    // 0x1805abcf3: shl r15d, 0x15
    r15 = t71;

    // 0x1805abd0a: mov rdx, r10
    rdx = v9542;

    // 0x1805abd40: mov rcx, r10
    rcx = v9542;

    // 0x1805abd51: mov r8, r12
    r8 = v9591;

    // 0x1805abd54: xor r8, r10
    r8 = v9771;

    // 0x1805abd5b: mov rsi, r8
    rsi = v9782;

    // 0x1805abd64: mov r14, rcx
    r14 = v9767;

    // 0x1805abd6d: mov r9, r8
    r9 = v9782;

    // 0x1805abd87: mov rbx, r12
    rbx = v9591;

    // 0x1805abd8a: xor rbx, r11
    rbx = v9841;

    // 0x1805abd91: mov rsi, rbx
    rsi = v9852;

    // 0x1805abd98: mov r8, rbx
    r8 = v9852;

    // 0x1805abdbd: mov r11, r12
    r11 = v9591;

    // 0x1805abdc0: xor r11, r10
    r11 = v9907;

    // 0x1805abdc7: mov rsi, r11
    rsi = v9918;

    // 0x1805abdce: mov rbx, r11
    rbx = v9918;

    // 0x1805abe13: sub r11, rax
    r11 = v10007;

    // 0x1805abe16: imul r11, r8
    r11 = v10009;

    // 0x1805abe2a: mov r10, r12
    r10 = v9591;

    // 0x1805abe2d: xor r10, r8
    r10 = v10030;

    // 0x1805abe34: mov rsi, r10
    rsi = v10041;

    // 0x1805abe3b: mov r14, r10
    r14 = v10041;

    // 0x1805abe48: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v6419;

    // 0x1805abe4f: mov rsi, qword ptr [rbp - 0x1f0]
    rsi = v6477;

    // 0x1805abe65: mov rsi, qword ptr [rbp - 0x208]
    rsi = v6274;

    // 0x1805abe99: mov r14, rsi
    r14 = v10146;

    // 0x1805abeaa: mov r8, r12
    r8 = v9591;

    // 0x1805abead: xor r8, rdi
    r8 = v10166;

    // 0x1805abeb4: mov rsi, r8
    rsi = v10177;

    // 0x1805abebb: mov rbx, r8
    rbx = v10177;

    // 0x1805abed2: add r11, rax
    r11 = v10017;

    // 0x1805abeef: mov r9, r12
    r9 = v9591;

    // 0x1805abef2: xor r9, r8
    r9 = v10254;

    // 0x1805abef9: mov rsi, r9
    rsi = v10265;

    // 0x1805abf00: mov r10, qword ptr [rbp - 0x60]
    r10 = v3726;

    // 0x1805abf0d: mov rdi, r9
    rdi = v10265;

    // 0x1805abf1e: add r15, r11
    r15 = v10228;

    // 0x1805abf32: mov r9, r12
    r9 = v9591;

    // 0x1805abf35: xor r9, r8
    r9 = v10340;

    // 0x1805abf3c: mov rsi, r9
    rsi = v10351;

    // 0x1805abf43: mov rbx, r9
    rbx = v10351;

    // 0x1805abf71: mov r9, r12
    r9 = v9591;

    // 0x1805abf74: xor r9, rdi
    r9 = v10411;

    // 0x1805abf7b: mov rsi, r9
    rsi = v10422;

    // 0x1805abf82: mov r11, r9
    r11 = v10422;

    // 0x1805abfa6: mov rax, qword ptr [rbp - 0x88]
    rax = v2872;

    // 0x1805abfc7: imul r10, rsi
    r10 = v10495;

    // 0x1805abfce: mov rcx, qword ptr [rbp - 0x200]
    rcx = v6923;

    // 0x1805abfd5: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v7037;

    // 0x1805abfdc: lea r8d, [rsi + rcx - 0x7e00000]
    r8 = t72;

    // 0x1805abff2: mov rdi, r12
    rdi = v9591;

    // 0x1805abff5: mov r11, r12
    r11 = v9591;

    // 0x1805abff8: xor r11, r9
    r11 = v10536;

    // 0x1805abfff: mov rsi, r11
    rsi = v10549;

    // 0x1805ac006: mov r12, r11
    r12 = v10549;

    // 0x1805ac013: mov rcx, qword ptr [rbp - 0x210]
    rcx = v6750;

    // 0x1805ac047: mov r12, rdi
    r12 = v10538;

    // 0x1805ac04a: xor r12, r8
    r12 = v10635;

    // 0x1805ac051: mov rsi, r12
    rsi = v10646;

    // 0x1805ac058: mov rdi, r12
    rdi = v10646;

    // 0x1805ac06b: mov r11, rax
    r11 = v10681;

    // 0x1805ac083: mov r8, rdi
    r8 = v10712;

    // 0x1805ac096: mov rax, qword ptr [rbp - 0x110]
    rax = v4704;

    // 0x1805ac09d: mov r12, rax
    r12 = v10750;

    // 0x1805ac0a0: xor r12, rdi
    r12 = v10748;

    // 0x1805ac0a7: mov rdx, r12
    rdx = v10761;

    // 0x1805ac0ae: mov rbx, r12
    rbx = v10761;

    // 0x1805ac0d7: mov rdx, rax
    rdx = v10750;

    // 0x1805ac0da: xor rdx, r13
    rdx = v10806;

    // 0x1805ac0e1: mov r14, rdx
    r14 = v10817;

    // 0x1805ac0e8: mov r8, rdx
    r8 = v10817;

    // 0x1805ac112: mov r14, rax
    r14 = v10750;

    // 0x1805ac115: xor r14, rdi
    r14 = v10879;

    // 0x1805ac11c: mov rdx, r14
    rdx = v10890;

    // 0x1805ac123: mov r12, r14
    r12 = v10890;

    // 0x1805ac16c: mov rcx, rax
    rcx = v10750;

    // 0x1805ac16f: xor rcx, rdi
    rcx = v10983;

    // 0x1805ac176: mov rdx, rcx
    rdx = v10994;

    // 0x1805ac17d: mov rax, rcx
    rax = v10994;

    // 0x1805ac180: mov r12, rcx
    r12 = v10994;

    // 0x1805ac18e: mov rcx, qword ptr [rbp - 0x218]
    rcx = v7059;

    // 0x1805ac195: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7853;

    // 0x1805ac199: mov r11, qword ptr [rbp - 0xd8]
    r11 = v7874;

    // 0x1805ac1c6: mov rax, qword ptr [rbp - 0x90]
    rax = v2853;

    // 0x1805ac1cf: mov r13, qword ptr [rbp - 0x68]
    r13 = v4087;

    // 0x1805ac1e0: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3711;

    // 0x1805ac1e4: xor rdi, rax
    rdi = v11114;

    // 0x1805ac1eb: mov rdx, rdi
    rdx = v11125;

    // 0x1805ac1f2: mov r14, rdi
    r14 = v11125;

    // 0x1805ac20e: lea rax, [r10 + rsi]
    rax = v10516;

    // 0x1805ac21b: sub r14, rsi
    r14 = v11194;

    // 0x1805ac22f: sub r14, rcx
    r14 = v11202;

    // 0x1805ac246: add rax, rcx
    rax = v11242;

    // 0x1805ac25e: add rcx, rdx
    rcx = v11260;

    // 0x1805ac268: mov rcx, qword ptr [rbp - 0x180]
    rcx = v5703;

    // 0x1805ac26f: mov r11, qword ptr [rbp - 0x118]
    r11 = v4691;

    // 0x1805ac276: add rcx, r11
    rcx = v11304;

    // 0x1805ac279: mov rdx, qword ptr [rbp - 0x230]
    rdx = v5715;

    // 0x1805ac280: add rdx, rdx
    rdx = v11314;

    // 0x1805ac283: mov rax, rcx
    rax = v11306;

    // 0x1805ac286: mov r14, rcx
    r14 = v11306;

    // 0x1805ac289: sub rax, rdx
    rax = v11324;

    // 0x1805ac28c: mov r15, qword ptr [rbp - 0x60]
    r15 = v3726;

    // 0x1805ac2a1: add rcx, rcx
    rcx = v11355;

    // 0x1805ac2a7: add rcx, rax
    rcx = v11328;

    // 0x1805ac2b8: mov rdi, rax
    rdi = v11328;

    // 0x1805ac2ea: mov rsi, qword ptr [rbp - 0x220]
    rsi = v7249;

    // 0x1805ac305: or rax, rcx
    rax = v11431;

    // 0x1805ac310: mov rdx, qword ptr [rbp - 0x70]
    rdx = v10970;

    // 0x1805ac316: mov rsi, qword ptr [rbp - 0x148]
    rsi = v2823;

    // 0x1805ac31d: or rsi, r13
    rsi = v11549;

    // 0x1805ac320: or rsi, rdx
    rsi = v11551;

    // 0x1805ac32a: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3464;

    // 0x1805ac331: sub rcx, rax
    rcx = t73;

    // 0x1805ac334: imul rcx, rsi
    rcx = v11578;

    // 0x1805ac338: add rcx, rax
    rcx = t74;

    // 0x1805ac342: mov rdx, r15
    rdx = v11336;

    // 0x1805ac34c: mov r13, qword ptr [rbp - 0x260]
    r13 = v3477;

    // 0x1805ac353: mov rcx, qword ptr [rbp - 0x258]
    rcx = v3555;

    // 0x1805ac35a: sub r13, rcx
    r13 = t75;

    // 0x1805ac365: mov rax, qword ptr [rbp - 0x88]
    rax = v10681;

    // 0x1805ac36c: or r11, rax
    r11 = v11643;

    // 0x1805ac373: add r13, rcx
    r13 = v11624;

    // 0x1805ac390: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3516;

    // 0x1805ac397: mov r10, rsi
    r10 = v11683;

    // 0x1805ac39a: sub r10, r13
    r10 = t76;

    // 0x1805ac3a7: mov r12, qword ptr [rbp - 0x30]
    r12 = v3711;

    // 0x1805ac3ab: mov r15, r12
    r15 = v11697;

    // 0x1805ac3ae: xor r15, rdi
    r15 = v11695;

    // 0x1805ac3b5: mov rdx, r15
    rdx = v11708;

    // 0x1805ac3bc: mov r8, r15
    r8 = v11708;

    // 0x1805ac3ca: add r14, r10
    r14 = t77;

    // 0x1805ac3da: mov rcx, r12
    rcx = v11697;

    // 0x1805ac3dd: xor rcx, r10
    rcx = v11756;

    // 0x1805ac3e4: mov rdx, rcx
    rdx = v11767;

    // 0x1805ac3eb: mov r15, rcx
    r15 = v11767;

    // 0x1805ac3ee: mov r12, rcx
    r12 = v11767;

    // 0x1805ac428: mov rcx, rdx
    rcx = v11835;

    // 0x1805ac438: lea rdi, [rdx + rsi]
    rdi = t78;

    // 0x1805ac43c: and rdi, r9
    rdi = t79;

    // 0x1805ac43f: shr rsi, 0x21
    rsi = t80;

    // 0x1805ac44a: adc edx, esi
    rdx = t81;

    // 0x1805ac44c: shl rdx, 0x21
    rdx = t82;

    // 0x1805ac450: sub rdi, r13
    rdi = t83;

    // 0x1805ac453: add rdi, rdx
    rdi = t84;

    // 0x1805ac456: sub rdi, r14
    rdi = v11913;

    // 0x1805ac459: mov r9, qword ptr [rbp - 0x68]
    r9 = v11107;

    // 0x1805ac461: add rdi, r13
    rdi = v11656;

    // 0x1805ac464: add rdi, r14
    rdi = v11935;

    // 0x1805ac471: mov r10, qword ptr [rbp - 0x60]
    r10 = v3726;

    // 0x1805ac478: mov r8, qword ptr [rbp - 0x268]
    r8 = v3490;

    // 0x1805ac47f: sub rcx, r8
    rcx = t85;

    // 0x1805ac48c: add rdx, rcx
    rdx = t86;

    // 0x1805ac48f: imul rdx, qword ptr [rbp - 8]
    rdx = v11974;

    // 0x1805ac49e: imul rcx, r8
    rcx = t87;

    // 0x1805ac4a2: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3451;

    // 0x1805ac4a9: sub rsi, r8
    rsi = t88;

    // 0x1805ac4ac: add r8, rdx
    r8 = t89;

    // 0x1805ac4af: sub rcx, rdx
    rcx = t90;

    // 0x1805ac4b2: sub rsi, rdx
    rsi = t91;

    // 0x1805ac4b9: add r8, rcx
    r8 = v12002;

    // 0x1805ac4bc: sub rsi, rcx
    rsi = v12018;

    // 0x1805ac4bf: mov rax, rbx
    rax = v11098;

    // 0x1805ac4c2: or rax, r9
    rax = v11929;

    // 0x1805ac4cd: add rsi, r8
    rsi = v12030;

    // 0x1805ac4d7: mov rax, r10
    rax = v11953;

    // 0x1805ac4e2: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3503;

    // 0x1805ac4e9: mov r8, rsi
    r8 = v12108;

    // 0x1805ac4ec: shr r8, cl
    r8 = t92;

    // 0x1805ac4ef: sub rsi, r8
    rsi = t93;

    // 0x1805ac4f2: mov rdx, qword ptr [rbp - 0x148]
    rdx = v11558;

    // 0x1805ac4f9: imul rsi, rdx
    rsi = v12119;

    // 0x1805ac4fd: add rsi, r8
    rsi = t94;

    // 0x1805ac507: mov ecx, dword ptr [rbp - 0x188]
    rcx = t95;

    // 0x1805ac50d: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4730;

    // 0x1805ac514: add rsi, rcx
    rsi = v12153;

    // 0x1805ac517: mov r8, qword ptr [rbp - 0x228]
    r8 = v6613;

    // 0x1805ac51e: add r8, r8
    r8 = v12165;

    // 0x1805ac521: mov r14, rsi
    r14 = v12157;

    // 0x1805ac524: sub r14, r8
    r14 = v12175;

    // 0x1805ac538: and r8d, r14d
    r8 = t96;

    // 0x1805ac53b: add r8, r8
    r8 = t97;

    // 0x1805ac53e: mov r10, r14
    r10 = v12177;

    // 0x1805ac547: add r14, r15
    r14 = t98;

    // 0x1805ac54a: mov r12, r14
    r12 = v12222;

    // 0x1805ac54d: sub r14, r8
    r14 = t99;

    // 0x1805ac55a: and r10, r13
    r10 = t100;

    // 0x1805ac55d: and r12, r13
    r12 = t101;

    // 0x1805ac566: setb r8b
    r8 = t102;

    // 0x1805ac56a: and r14, r13
    r14 = t103;

    // 0x1805ac573: seta r15b
    r15 = t104;

    // 0x1805ac57a: adc r8d, 0
    r8 = t105;

    // 0x1805ac581: mov rax, qword ptr [rbp - 0xa8]
    rax = v9465;

    // 0x1805ac588: mov rcx, qword ptr [rbp - 0x108]
    rcx = v9677;

    // 0x1805ac58f: lea ecx, [rcx + rax - 0x63e00000]
    rcx = t106;

    // 0x1805ac596: sbb r8d, r15d
    r8 = t107;

    // 0x1805ac599: shl r8, 0x21
    r8 = t108;

    // 0x1805ac59d: or r8, r14
    r8 = t109;

    // 0x1805ac5a0: mov r12, qword ptr [rbp - 0x270]
    r12 = v3529;

    // 0x1805ac5a7: sub r12, r8
    r12 = t110;

    // 0x1805ac5aa: imul r12, rdx
    r12 = v12354;

    // 0x1805ac5ae: add r12, r8
    r12 = t111;

    // 0x1805ac5b1: mov rsi, qword ptr [rbp - 0x198]
    rsi = v4930;

    // 0x1805ac5c1: mov r10, qword ptr [rbp - 0x278]
    r10 = v3568;

    // 0x1805ac5c8: mov r8, r10
    r8 = v12385;

    // 0x1805ac5cb: and r8, 0xffffffffffff0000
    r8 = t112;

    // 0x1805ac5d2: or rsi, r8
    rsi = t113;

    // 0x1805ac5d5: or r11, r9
    r11 = v11929;

    // 0x1805ac5d8: or r11, rbx
    r11 = v11098;

    // 0x1805ac5db: sub r10, rsi
    r10 = t114;

    // 0x1805ac5e2: add r11, rsi
    r11 = v12396;

    // 0x1805ac5e5: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4665;

    // 0x1805ac5ec: mov rax, qword ptr [rbp - 0x130]
    rax = v4678;

    // 0x1805ac5f3: add rsi, rax
    rsi = v12439;

    // 0x1805ac5f6: mov r9, qword ptr [rbp - 0x248]
    r9 = v5186;

    // 0x1805ac5fd: add r9, r9
    r9 = v12449;

    // 0x1805ac600: mov r8, rsi
    r8 = v12441;

    // 0x1805ac603: sub r8, r9
    r8 = v12459;

    // 0x1805ac606: mov r10, qword ptr [rbp - 0x60]
    r10 = v3726;

    // 0x1805ac61b: add r10, r10
    r10 = v12486;

    // 0x1805ac632: lea r15, [r8 + r10]
    r15 = v12519;

    // 0x1805ac664: mov r15, qword ptr [rbp - 0xb0]
    r15 = v7895;

    // 0x1805ac676: mov rax, qword ptr [rbp - 0x80]
    rax = v9695;

    // 0x1805ac684: mov rcx, qword ptr [rbp - 0x250]
    rcx = v2673;

    // 0x1805ac68b: mov r15, qword ptr [rbp - 0x90]
    r15 = v11283;

    // 0x1805ac695: mov rax, qword ptr [rbp - 0x138]
    rax = v11590;

    // 0x1805ac6a4: mov rax, qword ptr [rbp - 0x140]
    rax = v12070;

    // 0x1805ac6b2: mov rax, qword ptr [rbp - 0x100]
    rax = v12133;

    // 0x1805ac6ce: mov r12, rcx
    r12 = v12626;

    // 0x1805ac6d8: or r14, rbx
    r14 = v12556;

    // 0x1805ac6db: mov rax, qword ptr [rbp - 0x280]
    rax = v3581;

    // 0x1805ac6e5: imul rax, rdx
    rax = v12739;

    // 0x1805ac701: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v3263;

    // 0x1805ac716: sub rcx, rax
    rcx = v12786;

    // 0x1805ac719: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9989;

    // 0x1805ac71d: imul rcx, rsi
    rcx = v12788;

    // 0x1805ac721: mov rdi, qword ptr [rbp - 0x78]
    rdi = v10712;

    // 0x1805ac725: sub rdi, rax
    rdi = v12802;

    // 0x1805ac72b: mov r9, rdi
    r9 = v12812;

    // 0x1805ac73b: add rax, qword ptr [rbp - 0x1a8]
    rax = v3438;

    // 0x1805ac752: mov r9, qword ptr [rbp - 0x88]
    r9 = v10681;

    // 0x1805ac75d: add rcx, rdi
    rcx = v12850;

    // 0x1805ac780: add rax, rcx
    rax = v12889;

    // 0x1805ac783: imul rax, rsi
    rax = v12891;

    // 0x1805ac79c: sub rcx, rdi
    rcx = v12903;

    // 0x1805ac7ac: imul r8, qword ptr [rbp - 8]
    r8 = v12935;

    // 0x1805ac7c5: sub rcx, r10
    rcx = v12947;

    // 0x1805ac7e1: add rax, rdi
    rax = v12991;

    // 0x1805ac7e7: add rax, r10
    rax = v13007;

    // 0x1805ac7ea: add rax, r9
    rax = v13015;

    // 0x1805ac804: pop rbp
    rbp = v2057;

    // 0x1803d6598: mov rsp, r12
    rsp = v12713;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12641;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11943;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12665;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v12678;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v12366;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v12429;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v12751;

    // 0x180185a9d: mov rsi, rdx
    rsi = v13091;

    // 0x180185aa0: mov rbx, rcx
    rbx = v13089;

    // 0x180185aad: mov rdx, rcx
    rdx = v13089;

    // 0x180185ab0: imul rdx, rax
    rdx = t115;

    // 0x180185ab4: mov r15, rdx
    r15 = v13241;

    // 0x180185ab7: shr r15, 0x20
    r15 = t116;

    // 0x180185abb: mov rcx, rdx
    rcx = v13241;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t117;

    // 0x180185ac2: shr r15, cl
    r15 = t118;

    // 0x180185ac5: xor r15, rdx
    r15 = t119;

    // 0x180185ac8: imul r15, rax
    r15 = t120;

    // 0x180185acc: xor r15, rbx
    r15 = t121;

    // 0x180185ad9: imul rax, r15
    rax = t122;

    // 0x180185ae4: neg rax
    rax = t123;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t124;

    // 0x180185b00: neg rax
    rax = t125;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t126;

    // 0x180185b1c: neg rax
    rax = t127;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t128;

    // 0x180185b38: neg rax
    rax = t129;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t130;

    // 0x180185b57: xor r8, rbx
    r8 = t131;

    // 0x180185b5a: xor r8, rax
    r8 = t132;

    // 0x180185b67: imul rax, r15
    rax = t133;

    // 0x180185b72: sub r9, rax
    r9 = t134;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t135;
    *(uint8_t*)0x7fff001fee4e = t136;
    *(uint8_t*)0x7fff001fee4d = t137;
    *(uint8_t*)0x7fff001fee4c = t138;
    *(uint8_t*)0x7fff001fee4b = t139;
    *(uint8_t*)0x7fff001fee4a = t140;
    *(uint8_t*)0x7fff001fee49 = t141;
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
    *(uint8_t*)0x7fff001fee7f = t142;
    *(uint8_t*)0x7fff001fee7e = t143;
    *(uint8_t*)0x7fff001fee7d = t144;
    *(uint8_t*)0x7fff001fee7c = t145;
    *(uint8_t*)0x7fff001fee7b = t146;
    *(uint8_t*)0x7fff001fee7a = t147;
    *(uint8_t*)0x7fff001fee79 = t148;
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
    *(uint8_t*)0x7fff001fee27 = t149;
    *(uint8_t*)0x7fff001fee26 = t150;
    *(uint8_t*)0x7fff001fee25 = t151;
    *(uint8_t*)0x7fff001fee24 = t152;
    *(uint8_t*)0x7fff001fee23 = t153;
    *(uint8_t*)0x7fff001fee22 = t154;
    *(uint8_t*)0x7fff001fee21 = t155;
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
    *(uint8_t*)0x7fff001feebf = t156;
    *(uint8_t*)0x7fff001feebe = t157;
    *(uint8_t*)0x7fff001feebd = t158;
    *(uint8_t*)0x7fff001feebc = t159;
    *(uint8_t*)0x7fff001feebb = t160;
    *(uint8_t*)0x7fff001feeba = t161;
    *(uint8_t*)0x7fff001feeb9 = t162;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t163;
    *(uint8_t*)0x7fff001feec6 = t164;
    *(uint8_t*)0x7fff001feec5 = t165;
    *(uint8_t*)0x7fff001feec4 = t166;
    *(uint8_t*)0x7fff001feec3 = t167;
    *(uint8_t*)0x7fff001feec2 = t168;
    *(uint8_t*)0x7fff001feec1 = t169;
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
    *(uint8_t*)0x7fff001feee7 = t170;
    *(uint8_t*)0x7fff001feee6 = t171;
    *(uint8_t*)0x7fff001feee5 = t172;
    *(uint8_t*)0x7fff001feee4 = t173;
    *(uint8_t*)0x7fff001feee3 = t174;
    *(uint8_t*)0x7fff001feee2 = t175;
    *(uint8_t*)0x7fff001feee1 = t176;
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
    *(uint8_t*)0x7fff001feeff = t177;
    *(uint8_t*)0x7fff001feefe = t178;
    *(uint8_t*)0x7fff001feefd = t179;
    *(uint8_t*)0x7fff001feefc = t180;
    *(uint8_t*)0x7fff001feefb = t181;
    *(uint8_t*)0x7fff001feefa = t182;
    *(uint8_t*)0x7fff001feef9 = t183;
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
    *(uint8_t*)0x7fff001fef0f = t184;
    *(uint8_t*)0x7fff001fef0e = t185;
    *(uint8_t*)0x7fff001fef0d = t186;
    *(uint8_t*)0x7fff001fef0c = t187;
    *(uint8_t*)0x7fff001fef0b = t188;
    *(uint8_t*)0x7fff001fef0a = t189;
    *(uint8_t*)0x7fff001fef09 = t190;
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
    *(uint8_t*)0x7fff001fef37 = t191;
    *(uint8_t*)0x7fff001fef36 = t192;
    *(uint8_t*)0x7fff001fef35 = t193;
    *(uint8_t*)0x7fff001fef34 = t194;
    *(uint8_t*)0x7fff001fef33 = t195;
    *(uint8_t*)0x7fff001fef32 = t196;
    *(uint8_t*)0x7fff001fef31 = t197;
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
    *(uint8_t*)0x7fff001fef67 = t198;
    *(uint8_t*)0x7fff001fef66 = t199;
    *(uint8_t*)0x7fff001fef65 = t200;
    *(uint8_t*)0x7fff001fef64 = t201;
    *(uint8_t*)0x7fff001fef63 = t202;
    *(uint8_t*)0x7fff001fef62 = t203;
    *(uint8_t*)0x7fff001fef61 = t204;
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
    *(uint8_t*)0x7fff001fef7f = t205;
    *(uint8_t*)0x7fff001fef7e = t206;
    *(uint8_t*)0x7fff001fef7d = t207;
    *(uint8_t*)0x7fff001fef7c = t208;
    *(uint8_t*)0x7fff001fef7b = t209;
    *(uint8_t*)0x7fff001fef7a = t210;
    *(uint8_t*)0x7fff001fef79 = t211;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t212;
    *(uint8_t*)0x7fff001fefbe = t213;
    *(uint8_t*)0x7fff001fefbd = t214;
    *(uint8_t*)0x7fff001fefbc = t215;
    *(uint8_t*)0x7fff001fefbb = t216;
    *(uint8_t*)0x7fff001fefba = t217;
    *(uint8_t*)0x7fff001fefb9 = t218;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e16a1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d39b0d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d39b1e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805aa91e: push rbp
    *(uint8_t*)0x7fff001fee37 = t212;
    *(uint8_t*)0x7fff001fee36 = t213;
    *(uint8_t*)0x7fff001fee35 = t214;
    *(uint8_t*)0x7fff001fee34 = t215;
    *(uint8_t*)0x7fff001fee33 = t216;
    *(uint8_t*)0x7fff001fee32 = t217;
    *(uint8_t*)0x7fff001fee31 = t218;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805aa94f: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc6ff1a3c82184bf5;

    // 0x1805aa955: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v2823;

    // 0x1805aa969: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc6ff1a3c82184bf6;

    // 0x1805aa97c: cmp r13, rax
    *(bytes<0>*)<sym> = 0x55c1634b27038ae;

    // 0x1805aa982: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v2872;

    // 0x1805aa993: cmp r13, rax
    *(bytes<0>*)<sym> = 0x55c1634b27038ad;

    // 0x1805aa999: mov byte ptr [rbp - 0xb], bl
    *(uint8_t*)0x7fff001fee25 = 0x0;

    // 0x1805aaa3e: mov byte ptr [rbp - 9], r14b
    *(uint8_t*)0x7fff001fee27 = 0x6c;

    // 0x1805aaa54: mov qword ptr [rbp - 0x238], r11
    *(uint8_t*)0x7fff001febff = 0x77;
    *(uint8_t*)0x7fff001febfe = 0x24;
    *(uint8_t*)0x7fff001febfd = 0x9c;
    *(uint8_t*)0x7fff001febfc = 0x5d;
    *(uint8_t*)0x7fff001febfb = 0xfb;
    *(uint8_t*)0x7fff001febfa = 0xd5;
    *(uint8_t*)0x7fff001febf9 = 0xf;
    *(uint64_t*)0x7fff001febf8 = v3037;

    // 0x1805aaa6b: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v2853;

    // 0x1805aaa77: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3154;

    // 0x1805aaac7: cmp r9, rax
    *(bytes<0>*)<sym> = 0x480d90adc514d975;

    // 0x1805aaad4: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3263;

    // 0x1805aaaee: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x1;
    *(uint8_t*)0x7fff001febab = 0x7f;
    *(uint8_t*)0x7fff001febaa = 0xff;
    *(uint8_t*)0x7fff001feba9 = 0xb6;
    *(uint64_t*)0x7fff001feba8 = v3287;

    // 0x1805aab0d: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3330;

    // 0x1805aab15: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x8;

    // 0x1805aab30: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3400;

    // 0x1805aab34: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805aab49: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = 0xca;
    *(uint8_t*)0x7fff001fec8e = 0x4e;
    *(uint8_t*)0x7fff001fec8d = 0x8d;
    *(uint8_t*)0x7fff001fec8c = 0x6e;
    *(uint8_t*)0x7fff001fec8b = 0x4e;
    *(uint8_t*)0x7fff001fec8a = 0xd8;
    *(uint8_t*)0x7fff001fec89 = 0x41;
    *(uint64_t*)0x7fff001fec88 = v3438;

    // 0x1805aab55: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t219;
    *(uint8_t*)0x7fff001fecf6 = t220;
    *(uint8_t*)0x7fff001fecf5 = t221;
    *(uint8_t*)0x7fff001fecf4 = t222;
    *(uint8_t*)0x7fff001fecf3 = t223;
    *(uint8_t*)0x7fff001fecf2 = t224;
    *(uint8_t*)0x7fff001fecf1 = t225;
    *(uint64_t*)0x7fff001fecf0 = v3451;

    // 0x1805aab61: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t226;
    *(uint8_t*)0x7fff001fecfe = t227;
    *(uint8_t*)0x7fff001fecfd = t228;
    *(uint8_t*)0x7fff001fecfc = t229;
    *(uint8_t*)0x7fff001fecfb = t230;
    *(uint8_t*)0x7fff001fecfa = t231;
    *(uint8_t*)0x7fff001fecf9 = t232;
    *(uint64_t*)0x7fff001fecf8 = v3464;

    // 0x1805aab6d: mov qword ptr [rbp - 0x260], rdi
    *(uint8_t*)0x7fff001febd7 = t233;
    *(uint8_t*)0x7fff001febd6 = t234;
    *(uint8_t*)0x7fff001febd5 = t235;
    *(uint8_t*)0x7fff001febd4 = t236;
    *(uint8_t*)0x7fff001febd3 = t237;
    *(uint8_t*)0x7fff001febd2 = t238;
    *(uint8_t*)0x7fff001febd1 = t239;
    *(uint64_t*)0x7fff001febd0 = v3477;

    // 0x1805aab7c: mov qword ptr [rbp - 0x268], r8
    *(uint8_t*)0x7fff001febcf = t240;
    *(uint8_t*)0x7fff001febce = t241;
    *(uint8_t*)0x7fff001febcd = t242;
    *(uint8_t*)0x7fff001febcc = t243;
    *(uint8_t*)0x7fff001febcb = t244;
    *(uint8_t*)0x7fff001febca = t245;
    *(uint8_t*)0x7fff001febc9 = t246;
    *(uint64_t*)0x7fff001febc8 = v3490;

    // 0x1805aab8b: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t247;
    *(uint8_t*)0x7fff001fed36 = t248;
    *(uint8_t*)0x7fff001fed35 = t249;
    *(uint8_t*)0x7fff001fed34 = t250;
    *(uint8_t*)0x7fff001fed33 = t251;
    *(uint8_t*)0x7fff001fed32 = t252;
    *(uint8_t*)0x7fff001fed31 = t253;
    *(uint64_t*)0x7fff001fed30 = v3503;

    // 0x1805aab9a: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = t254;
    *(uint8_t*)0x7fff001fec96 = t255;
    *(uint8_t*)0x7fff001fec95 = t256;
    *(uint8_t*)0x7fff001fec94 = t257;
    *(uint8_t*)0x7fff001fec93 = t258;
    *(uint8_t*)0x7fff001fec92 = t259;
    *(uint8_t*)0x7fff001fec91 = t260;
    *(uint64_t*)0x7fff001fec90 = v3516;

    // 0x1805aaba9: mov qword ptr [rbp - 0x270], r8
    *(uint8_t*)0x7fff001febc7 = t261;
    *(uint8_t*)0x7fff001febc6 = t262;
    *(uint8_t*)0x7fff001febc5 = t263;
    *(uint8_t*)0x7fff001febc4 = t264;
    *(uint8_t*)0x7fff001febc3 = t265;
    *(uint8_t*)0x7fff001febc2 = t266;
    *(uint8_t*)0x7fff001febc1 = t267;
    *(uint64_t*)0x7fff001febc0 = v3529;

    // 0x1805aabb8: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t268;
    *(uint8_t*)0x7fff001fee0e = t269;
    *(uint8_t*)0x7fff001fee0d = t270;
    *(uint8_t*)0x7fff001fee0c = t271;
    *(uint8_t*)0x7fff001fee0b = t272;
    *(uint8_t*)0x7fff001fee0a = t273;
    *(uint8_t*)0x7fff001fee09 = t274;
    *(uint64_t*)0x7fff001fee08 = v3542;

    // 0x1805aabc4: mov qword ptr [rbp - 0x258], r8
    *(uint8_t*)0x7fff001febdf = t275;
    *(uint8_t*)0x7fff001febde = t276;
    *(uint8_t*)0x7fff001febdd = t277;
    *(uint8_t*)0x7fff001febdc = t278;
    *(uint8_t*)0x7fff001febdb = t279;
    *(uint8_t*)0x7fff001febda = t280;
    *(uint8_t*)0x7fff001febd9 = t281;
    *(uint64_t*)0x7fff001febd8 = v3555;

    // 0x1805aabd3: mov qword ptr [rbp - 0x278], r8
    *(uint8_t*)0x7fff001febbf = t282;
    *(uint8_t*)0x7fff001febbe = t283;
    *(uint8_t*)0x7fff001febbd = t284;
    *(uint8_t*)0x7fff001febbc = t285;
    *(uint8_t*)0x7fff001febbb = t286;
    *(uint8_t*)0x7fff001febba = t287;
    *(uint8_t*)0x7fff001febb9 = t288;
    *(uint64_t*)0x7fff001febb8 = v3568;

    // 0x1805aabe2: mov qword ptr [rbp - 0x280], r8
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v3581;

    // 0x1805aabe9: mov qword ptr [r10 + rsi], rsi
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v2792;

    // 0x1805aac19: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = t289;
    *(uint8_t*)0x7fff001feca6 = t290;
    *(uint8_t*)0x7fff001feca5 = t291;
    *(uint8_t*)0x7fff001feca4 = t292;
    *(uint8_t*)0x7fff001feca3 = t293;
    *(uint8_t*)0x7fff001feca2 = t294;
    *(uint8_t*)0x7fff001feca1 = t295;
    *(uint64_t*)0x7fff001feca0 = v3645;

    // 0x1805aac4a: mov qword ptr [r9 + rcx], r11
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint64_t*)0x8 = v3328;

    // 0x1805aaced: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3711;

    // 0x1805aad04: mov byte ptr [rbp - 0xa], al
    *(uint8_t*)0x7fff001fee26 = 0xa4;

    // 0x1805aad26: mov qword ptr [rbp - 0x240], rdi
    *(uint8_t*)0x7fff001febf7 = 0x98;
    *(uint8_t*)0x7fff001febf6 = 0xfa;
    *(uint8_t*)0x7fff001febf5 = 0xf4;
    *(uint8_t*)0x7fff001febf4 = 0xab;
    *(uint8_t*)0x7fff001febf3 = 0x7e;
    *(uint8_t*)0x7fff001febf2 = 0xb8;
    *(uint8_t*)0x7fff001febf1 = 0x39;
    *(uint64_t*)0x7fff001febf0 = v3880;

    // 0x1805aad7b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7aed9100c1c16103;

    // 0x1805aae59: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x7f;
    *(uint8_t*)0x7fff001fedd6 = 0x4;
    *(uint8_t*)0x7fff001fedd5 = 0xcd;
    *(uint8_t*)0x7fff001fedd4 = 0xc5;
    *(uint8_t*)0x7fff001fedd3 = 0xe9;
    *(uint8_t*)0x7fff001fedd2 = 0x5e;
    *(uint8_t*)0x7fff001fedd1 = 0x4f;
    *(uint64_t*)0x7fff001fedd0 = v3726;

    // 0x1805aaebb: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v4087;

    // 0x1805aaef4: cmp r14d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805aaefc: mov qword ptr [rbp - 0x250], r12
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x7f;
    *(uint8_t*)0x7fff001febe4 = 0xff;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x1f;
    *(uint8_t*)0x7fff001febe1 = 0xee;
    *(uint64_t*)0x7fff001febe0 = v2673;

    // 0x1805aaf15: test r12d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805aaf92: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4665;

    // 0x1805aaf9c: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4678;

    // 0x1805aafa7: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4691;

    // 0x1805aafb2: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4704;

    // 0x1805aafbd: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4717;

    // 0x1805aafc7: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4730;

    // 0x1805aafdf: mov qword ptr [r15 + r14], r13
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v4761;

    // 0x1805aaff1: cmp r8d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab008: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab02c: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v4876;

    // 0x1805ab041: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4904;

    // 0x1805ab055: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0xe9;
    *(uint8_t*)0x7fff001fec9a = 0x5e;
    *(uint8_t*)0x7fff001fec99 = 0x1;
    *(uint64_t*)0x7fff001fec98 = v4930;

    // 0x1805ab06c: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4953;

    // 0x1805ab081: cmp rax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab0b1: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5057;

    // 0x1805ab0cc: cmp rax, 0xc
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab0d3: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v4973;

    // 0x1805ab108: mov qword ptr [rbp - 0x248], r9
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v5186;

    // 0x1805ab124: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v5228;

    // 0x1805ab145: mov dword ptr [rbp - 0x164], eax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint32_t*)0x7fff001feccc = 0x0;

    // 0x1805ab178: mov dword ptr [rbp - 0xf8], eax
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x1805ab184: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5359;

    // 0x1805ab19b: mov dword ptr [rbp - 0x168], r9d
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x1805ab1a5: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab1ab: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab1c4: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5467;

    // 0x1805ab1cd: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab1d4: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab1e6: mov qword ptr [rbp - 0x1c0], r9
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v5528;

    // 0x1805ab202: cmp rax, qword ptr [rbp - 8]
    *(bytes<0>*)<sym> = v5552;

    // 0x1805ab272: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v5715;

    // 0x1805ab28d: mov qword ptr [rbp - 0x1e0], r8
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v5755;

    // 0x1805ab2d2: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5852;

    // 0x1805ab2d6: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v5703;

    // 0x1805ab2e4: mov qword ptr [rbp - 0x108], r10
    *(uint64_t*)0x7fff001fed28 = v5883;

    // 0x1805ab2f2: mov dword ptr [rbp - 0x15c], r8d
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint32_t*)0x7fff001fecd4 = 0x0;

    // 0x1805ab2fe: mov dword ptr [rbp - 0x16c], ebx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint32_t*)0x7fff001fecc4 = 0x0;

    // 0x1805ab307: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab30d: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab329: mov qword ptr [rbp - 0x1d0], r11
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x19;
    *(uint8_t*)0x7fff001fec61 = 0xdf;
    *(uint64_t*)0x7fff001fec60 = v5998;

    // 0x1805ab330: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab337: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab346: mov qword ptr [rbp - 0x1c8], r9
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v6056;

    // 0x1805ab366: cmp rax, r13
    *(bytes<0>*)<sym> = v6080;

    // 0x1805ab3c9: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v6205;

    // 0x1805ab3d2: mov dword ptr [rbp - 0x158], esi
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x1805ab3dd: mov dword ptr [rbp - 0x160], edx
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint8_t*)0x7fff001fecd0 = 0x0;
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x1805ab3ef: mov qword ptr [rbp - 0x208], r9
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v6274;

    // 0x1805ab425: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab433: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab44e: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x14;
    *(uint8_t*)0x7fff001fec39 = 0xe4;
    *(uint64_t*)0x7fff001fec38 = v6419;

    // 0x1805ab455: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab45b: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab467: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v6477;

    // 0x1805ab47f: cmp rax, r13
    *(bytes<0>*)<sym> = v6499;

    // 0x1805ab4d7: mov eax, eax
    *(bytes<0>*)<sym> = t296;

    // 0x1805ab4e8: mov qword ptr [rbp - 0x228], rdi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v6613;

    // 0x1805ab4ef: lea edx, [rax + rcx]
    *(bytes<0>*)<sym> = t297;

    // 0x1805ab502: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v6656;

    // 0x1805ab50c: mov r10d, eax
    *(bytes<0>*)<sym> = t298;

    // 0x1805ab50f: shr r10d, 0x15
    *(bytes<0>*)<sym> = t299;

    // 0x1805ab521: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t300;
    *(uint8_t*)0x7fff001fecae = t301;
    *(uint8_t*)0x7fff001fecad = t302;
    *(uint8_t*)0x7fff001fecac = t303;
    *(uint8_t*)0x7fff001fecab = t304;
    *(uint8_t*)0x7fff001fecaa = t305;
    *(uint8_t*)0x7fff001feca9 = t306;
    *(uint64_t*)0x7fff001feca8 = v6605;

    // 0x1805ab528: shr ecx, 0x14
    *(bytes<0>*)<sym> = t307;

    // 0x1805ab52b: mov dword ptr [rbp - 0x154], ecx
    *(uint8_t*)0x7fff001fecdf = t308;
    *(uint8_t*)0x7fff001fecde = t309;
    *(uint8_t*)0x7fff001fecdd = t310;
    *(uint8_t*)0x7fff001fecdc = t311;
    *(uint32_t*)0x7fff001fecdc = v6716;

    // 0x1805ab540: mov qword ptr [rbp - 0x210], rbx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v6750;

    // 0x1805ab54d: mov eax, edi
    *(bytes<0>*)<sym> = t312;

    // 0x1805ab54f: and eax, r12d
    *(bytes<0>*)<sym> = t313;

    // 0x1805ab552: mov dword ptr [rbp - 0x150], eax
    *(uint8_t*)0x7fff001fece3 = t314;
    *(uint8_t*)0x7fff001fece2 = t315;
    *(uint8_t*)0x7fff001fece1 = t316;
    *(uint8_t*)0x7fff001fece0 = t317;
    *(uint32_t*)0x7fff001fece0 = v6777;

    // 0x1805ab558: and r11d, r12d
    *(bytes<0>*)<sym> = t318;

    // 0x1805ab55d: and eax, r12d
    *(bytes<0>*)<sym> = t318;

    // 0x1805ab563: and r9d, 0xd00f7
    *(bytes<0>*)<sym> = t319;

    // 0x1805ab56a: add r9d, r9d
    *(bytes<0>*)<sym> = t320;

    // 0x1805ab56d: lea r14d, [rdx + 0x1d00f7]
    *(bytes<0>*)<sym> = t321;

    // 0x1805ab574: and r14d, r12d
    *(bytes<0>*)<sym> = t322;

    // 0x1805ab577: neg r9d
    *(bytes<0>*)<sym> = t323;

    // 0x1805ab57a: cmp r11d, ebx
    *(bytes<0>*)<sym> = v6792;

    // 0x1805ab584: add r9d, edx
    *(bytes<0>*)<sym> = t324;

    // 0x1805ab587: add r9d, 0x1d00f7
    *(bytes<0>*)<sym> = t325;

    // 0x1805ab590: shr edx, 0x14
    *(bytes<0>*)<sym> = t326;

    // 0x1805ab593: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab59a: lea ecx, [rdx + rdi*2]
    *(bytes<0>*)<sym> = t327;

    // 0x1805ab59d: and ecx, 0x783
    *(bytes<0>*)<sym> = t328;

    // 0x1805ab5a3: and r9d, r12d
    *(bytes<0>*)<sym> = t329;

    // 0x1805ab5a6: mov qword ptr [rbp - 0x200], r9
    *(uint8_t*)0x7fff001fec37 = t330;
    *(uint8_t*)0x7fff001fec36 = t331;
    *(uint8_t*)0x7fff001fec35 = t332;
    *(uint8_t*)0x7fff001fec34 = t333;
    *(uint8_t*)0x7fff001fec33 = t334;
    *(uint8_t*)0x7fff001fec32 = t335;
    *(uint8_t*)0x7fff001fec31 = t336;
    *(uint64_t*)0x7fff001fec30 = v6923;

    // 0x1805ab5ad: cmp r14d, r9d
    *(bytes<0>*)<sym> = t337;

    // 0x1805ab5c6: mov word ptr [r8 + rsi], dx
    *(uint8_t*)0x19 = 0x1;
    *(uint8_t*)0x18 = 0x1;
    *(uint16_t*)0x18 = 0x101;

    // 0x1805ab5cb: cmp r14d, eax
    *(bytes<0>*)<sym> = t338;

    // 0x1805ab5d2: sub edi, ecx
    *(bytes<0>*)<sym> = t339;

    // 0x1805ab605: shl edx, 0x15
    *(bytes<0>*)<sym> = t340;

    // 0x1805ab608: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = t341;
    *(uint8_t*)0x7fff001fec4e = t342;
    *(uint8_t*)0x7fff001fec4d = t343;
    *(uint8_t*)0x7fff001fec4c = t344;
    *(uint8_t*)0x7fff001fec4b = t345;
    *(uint8_t*)0x7fff001fec4a = t346;
    *(uint8_t*)0x7fff001fec49 = t347;
    *(uint64_t*)0x7fff001fec48 = v7037;

    // 0x1805ab61d: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = t348;
    *(uint8_t*)0x7fff001fec1e = t349;
    *(uint8_t*)0x7fff001fec1d = t350;
    *(uint8_t*)0x7fff001fec1c = t351;
    *(uint8_t*)0x7fff001fec1b = t352;
    *(uint8_t*)0x7fff001fec1a = t353;
    *(uint8_t*)0x7fff001fec19 = t354;
    *(uint64_t*)0x7fff001fec18 = v7059;

    // 0x1805ab639: cmp rax, qword ptr [rbp - 8]
    *(bytes<0>*)<sym> = v7086;

    // 0x1805ab666: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t355;
    *(uint8_t*)0x7fff001fedf6 = t356;
    *(uint8_t*)0x7fff001fedf5 = t357;
    *(uint8_t*)0x7fff001fedf4 = t358;
    *(uint8_t*)0x7fff001fedf3 = t359;
    *(uint8_t*)0x7fff001fedf2 = t360;
    *(uint8_t*)0x7fff001fedf1 = t361;
    *(uint64_t*)0x7fff001fedf0 = v7151;

    // 0x1805ab687: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v7189;

    // 0x1805ab6bc: mov qword ptr [rbp - 0x220], rdx
    *(uint8_t*)0x7fff001fec17 = t362;
    *(uint8_t*)0x7fff001fec16 = t363;
    *(uint8_t*)0x7fff001fec15 = t364;
    *(uint8_t*)0x7fff001fec14 = t365;
    *(uint8_t*)0x7fff001fec13 = t366;
    *(uint8_t*)0x7fff001fec12 = t367;
    *(uint8_t*)0x7fff001fec11 = t368;
    *(uint64_t*)0x7fff001fec10 = v7249;

    // 0x1805ab6da: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t369;
    *(uint8_t*)0x7fff001fec7e = t370;
    *(uint8_t*)0x7fff001fec7d = t371;
    *(uint8_t*)0x7fff001fec7c = t372;
    *(uint8_t*)0x7fff001fec7b = t373;
    *(uint8_t*)0x7fff001fec7a = t374;
    *(uint8_t*)0x7fff001fec79 = t375;
    *(uint64_t*)0x7fff001fec78 = v7279;

    // 0x1805ab70c: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t376;
    *(uint8_t*)0x7fff001fed86 = t377;
    *(uint8_t*)0x7fff001fed85 = t378;
    *(uint8_t*)0x7fff001fed84 = t379;
    *(uint8_t*)0x7fff001fed83 = t380;
    *(uint8_t*)0x7fff001fed82 = t381;
    *(uint8_t*)0x7fff001fed81 = t382;
    *(uint64_t*)0x7fff001fed80 = v7338;

    // 0x1805ab76f: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v7437;

    // 0x1805ab787: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v7482;

    // 0x1805ab7b0: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v7579;

    // 0x1805ab7c2: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v7622;

    // 0x1805ab7d0: lea edx, [rcx + rsi]
    *(bytes<0>*)<sym> = t383;

    // 0x1805ab815: and ecx, eax
    *(bytes<0>*)<sym> = t384;

    // 0x1805ab819: add esi, eax
    *(bytes<0>*)<sym> = t385;

    // 0x1805ab81b: add ecx, ecx
    *(bytes<0>*)<sym> = t386;

    // 0x1805ab81f: sub esi, ecx
    *(bytes<0>*)<sym> = t387;

    // 0x1805ab821: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t388;
    *(uint8_t*)0x7fff001fed8e = t389;
    *(uint8_t*)0x7fff001fed8d = t390;
    *(uint8_t*)0x7fff001fed8c = t391;
    *(uint8_t*)0x7fff001fed8b = t392;
    *(uint8_t*)0x7fff001fed8a = t393;
    *(uint8_t*)0x7fff001fed89 = t394;
    *(uint64_t*)0x7fff001fed88 = v7811;

    // 0x1805ab84c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7853;

    // 0x1805ab85f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7874;

    // 0x1805ab871: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7895;

    // 0x1805ab88d: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7923;

    // 0x1805ab89f: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v7952;

    // 0x1805ab8ac: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v7984;

    // 0x1805ab8b9: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v8016;

    // 0x1805ab8bd: and dword ptr [rbp - 0xdc], eax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x1805ab8c6: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8046;

    // 0x1805ab8cd: and r9d, eax
    *(bytes<0>*)<sym> = t395;

    // 0x1805ab8d0: mov dword ptr [rbp - 0x94], r9d
    *(uint8_t*)0x7fff001fed9f = t396;
    *(uint8_t*)0x7fff001fed9e = t397;
    *(uint8_t*)0x7fff001fed9d = t398;
    *(uint8_t*)0x7fff001fed9c = t399;
    *(uint32_t*)0x7fff001fed9c = v8064;

    // 0x1805ab8d7: and r12d, eax
    *(bytes<0>*)<sym> = t395;

    // 0x1805ab8da: mov dword ptr [rbp - 0x14c], r12d
    *(uint8_t*)0x7fff001fece7 = t400;
    *(uint8_t*)0x7fff001fece6 = t401;
    *(uint8_t*)0x7fff001fece5 = t402;
    *(uint8_t*)0x7fff001fece4 = t403;
    *(uint32_t*)0x7fff001fece4 = v8079;

    // 0x1805ab8e1: and r14d, eax
    *(bytes<0>*)<sym> = t395;

    // 0x1805ab8e4: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t404;
    *(uint8_t*)0x7fff001fed3e = t405;
    *(uint8_t*)0x7fff001fed3d = t406;
    *(uint8_t*)0x7fff001fed3c = t407;
    *(uint8_t*)0x7fff001fed3b = t408;
    *(uint8_t*)0x7fff001fed3a = t409;
    *(uint8_t*)0x7fff001fed39 = t410;
    *(uint64_t*)0x7fff001fed38 = v8095;

    // 0x1805ab8eb: and edx, eax
    *(bytes<0>*)<sym> = t395;

    // 0x1805ab8ed: mov dword ptr [rbp - 0x54], edx
    *(uint8_t*)0x7fff001feddf = t411;
    *(uint8_t*)0x7fff001fedde = t412;
    *(uint8_t*)0x7fff001feddd = t413;
    *(uint8_t*)0x7fff001feddc = t414;
    *(uint32_t*)0x7fff001feddc = v8113;

    // 0x1805ab8f0: and edi, eax
    *(bytes<0>*)<sym> = t415;

    // 0x1805ab8f2: mov dword ptr [rbp - 0x98], edi
    *(uint8_t*)0x7fff001fed9b = t416;
    *(uint8_t*)0x7fff001fed9a = t417;
    *(uint8_t*)0x7fff001fed99 = t418;
    *(uint8_t*)0x7fff001fed98 = t419;
    *(uint32_t*)0x7fff001fed98 = v8128;

    // 0x1805ab8fe: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v8145;

    // 0x1805ab90b: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v8168;

    // 0x1805ab921: cmp dword ptr [rbp - 0x48], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab92a: cmp dword ptr [rbp - 0x44], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab933: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1805ab956: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab965: cmp dword ptr [rbp - 0x9c], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab96f: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1805ab9a9: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab9b2: mov dword ptr [rbp - 0x70], edi
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1805ab9bb: cmp dword ptr [rbp - 0x164], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab9c5: mov dword ptr [rbp - 0x4c], ecx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x1805ab9ce: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ab9d4: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1805ab9f4: mov dword ptr [rbp - 0xe8], r8d
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1805aba04: mov dword ptr [rbp - 0x38], edx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1805aba14: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805aba1a: mov dword ptr [rbp - 0x50], edx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1805aba1f: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805aba25: mov dword ptr [rbp - 0x1c], edx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x1805aba4f: mov dword ptr [rbp - 0x44], r9d
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x1805aba86: cmp dword ptr [rbp - 0x150], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805aba91: mov dword ptr [rbp - 0x78], edi
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1805aba96: cmp dword ptr [rbp - 0xf0], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805abaa0: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1805abaf6: cmp dword ptr [rbp - 0xf8], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805abb00: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1805abb5e: mov dword ptr [rbp - 0x80], eax
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1805abbae: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805abbcf: cmp eax, dword ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805abc1f: sub r15d, eax
    *(bytes<0>*)<sym> = t420;

    // 0x1805abc28: shr eax, 0x14
    *(bytes<0>*)<sym> = t421;

    // 0x1805abc2b: lea eax, [rax + r10*2]
    *(bytes<0>*)<sym> = t422;

    // 0x1805abc44: and edx, eax
    *(bytes<0>*)<sym> = t423;

    // 0x1805abc46: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t424;
    *(uint8_t*)0x7fff001fed8e = t425;
    *(uint8_t*)0x7fff001fed8d = t426;
    *(uint8_t*)0x7fff001fed8c = t427;
    *(uint8_t*)0x7fff001fed8b = t428;
    *(uint8_t*)0x7fff001fed8a = t429;
    *(uint8_t*)0x7fff001fed89 = t430;
    *(uint64_t*)0x7fff001fed88 = v9465;

    // 0x1805abc50: and eax, 0xe1
    *(bytes<0>*)<sym> = t431;

    // 0x1805abc5d: cmp edx, esi
    *(bytes<0>*)<sym> = t432;

    // 0x1805abc62: cmp esi, dword ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = t433;

    // 0x1805abc65: lea eax, [rcx + rax*2]
    *(bytes<0>*)<sym> = t434;

    // 0x1805abc6d: sub r15d, eax
    *(bytes<0>*)<sym> = t435;

    // 0x1805abcef: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x74;
    *(uint8_t*)0x7fff001fedfe = 0x6a;
    *(uint8_t*)0x7fff001fedfd = 0xf2;
    *(uint8_t*)0x7fff001fedfc = 0x59;
    *(uint8_t*)0x7fff001fedfb = 0x8b;
    *(uint8_t*)0x7fff001fedfa = 0xd3;
    *(uint8_t*)0x7fff001fedf9 = 0x22;
    *(uint64_t*)0x7fff001fedf8 = v9658;

    // 0x1805abcf3: shl r15d, 0x15
    *(bytes<0>*)<sym> = t436;

    // 0x1805abcf7: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t437;
    *(uint8_t*)0x7fff001fed2e = t438;
    *(uint8_t*)0x7fff001fed2d = t439;
    *(uint8_t*)0x7fff001fed2c = t440;
    *(uint8_t*)0x7fff001fed2b = t441;
    *(uint8_t*)0x7fff001fed2a = t442;
    *(uint8_t*)0x7fff001fed29 = t443;
    *(uint64_t*)0x7fff001fed28 = v9677;

    // 0x1805abd06: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9695;

    // 0x1805abd19: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = 0x6c;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x6c;
    *(uint8_t*)0x7fff001fee10 = 0xa0;
    *(uint32_t*)0x7fff001fee10 = 0x6c006ca0;

    // 0x1805abd3d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x497c251c3d951bbc;

    // 0x1805abe05: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9989;

    // 0x1805abe87: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9ea6bddcc9ebc565;

    // 0x1805abe9c: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10146;

    // 0x1805abfc3: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v10503;

    // 0x1805abfdc: lea r8d, [rsi + rcx - 0x7e00000]
    *(bytes<0>*)<sym> = t444;

    // 0x1805ac01a: mov dword ptr [rcx + r13], r8d
    *(uint8_t*)0x7fff001fed63 = t445;
    *(uint8_t*)0x7fff001fed62 = t446;
    *(uint8_t*)0x7fff001fed61 = t447;
    *(uint8_t*)0x7fff001fed60 = t448;
    *(uint32_t*)0x7fff001fed60 = v10531;

    // 0x1805ac037: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2d6b3157c5552ddb;

    // 0x1805ac06e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10681;

    // 0x1805ac07f: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0xb6;
    *(uint8_t*)0x7fff001fedbe = 0xf5;
    *(uint8_t*)0x7fff001fedbd = 0xbd;
    *(uint8_t*)0x7fff001fedbc = 0xc7;
    *(uint8_t*)0x7fff001fedbb = 0xd2;
    *(uint8_t*)0x7fff001fedba = 0x37;
    *(uint8_t*)0x7fff001fedb9 = 0xa6;
    *(uint64_t*)0x7fff001fedb8 = v10712;

    // 0x1805ac15e: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10970;

    // 0x1805ac1a0: mov qword ptr [rdx + rcx], r11
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint64_t*)0x20 = v11033;

    // 0x1805ac25a: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11107;

    // 0x1805ac261: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x36;
    *(uint8_t*)0x7fff001feda6 = 0x83;
    *(uint8_t*)0x7fff001feda5 = 0x7a;
    *(uint8_t*)0x7fff001feda4 = 0x48;
    *(uint8_t*)0x7fff001feda3 = 0x68;
    *(uint8_t*)0x7fff001feda2 = 0x60;
    *(uint8_t*)0x7fff001feda1 = 0x7d;
    *(uint64_t*)0x7fff001feda0 = v11283;

    // 0x1805ac2cd: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xffffffff86c620c7;

    // 0x1805ac2d9: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ac2f1: movups xmmword ptr [rdx + rsi], xmm0
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint8_t*)0x38 = 0x0;
    *(uint8_t*)0x37 = 0x0;
    *(uint8_t*)0x36 = 0x0;
    *(uint8_t*)0x35 = 0x0;
    *(uint8_t*)0x34 = 0x0;
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint128_t*)0x30 = 0x0;

    // 0x1805ac2f5: cmp r14, r11
    *(bytes<0>*)<sym> = v11326;

    // 0x1805ac2fb: cmp r14, rdi
    *(bytes<0>*)<sym> = v11326;

    // 0x1805ac30a: test r12, r12
    *(bytes<0>*)<sym> = v11073;

    // 0x1805ac323: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v11558;

    // 0x1805ac33b: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t449;
    *(uint8_t*)0x7fff001fecfe = t450;
    *(uint8_t*)0x7fff001fecfd = t451;
    *(uint8_t*)0x7fff001fecfc = t452;
    *(uint8_t*)0x7fff001fecfb = t453;
    *(uint8_t*)0x7fff001fecfa = t454;
    *(uint8_t*)0x7fff001fecf9 = t455;
    *(uint64_t*)0x7fff001fecf8 = v11590;

    // 0x1805ac447: cmp rdi, rcx
    *(bytes<0>*)<sym> = t456;

    // 0x1805ac44a: adc edx, esi
    *(bytes<0>*)<sym> = t457;

    // 0x1805ac4c5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12048;

    // 0x1805ac4d0: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t458;
    *(uint8_t*)0x7fff001fecf6 = t459;
    *(uint8_t*)0x7fff001fecf5 = t460;
    *(uint8_t*)0x7fff001fecf4 = t461;
    *(uint8_t*)0x7fff001fecf3 = t462;
    *(uint8_t*)0x7fff001fecf2 = t463;
    *(uint8_t*)0x7fff001fecf1 = t464;
    *(uint64_t*)0x7fff001fecf0 = v12070;

    // 0x1805ac500: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t465;
    *(uint8_t*)0x7fff001fed36 = t466;
    *(uint8_t*)0x7fff001fed35 = t467;
    *(uint8_t*)0x7fff001fed34 = t468;
    *(uint8_t*)0x7fff001fed33 = t469;
    *(uint8_t*)0x7fff001fed32 = t470;
    *(uint8_t*)0x7fff001fed31 = t471;
    *(uint64_t*)0x7fff001fed30 = v12133;

    // 0x1805ac507: mov ecx, dword ptr [rbp - 0x188]
    *(bytes<0>*)<sym> = t297;

    // 0x1805ac538: and r8d, r14d
    *(bytes<0>*)<sym> = t472;

    // 0x1805ac563: cmp r12, r15
    *(bytes<0>*)<sym> = t473;

    // 0x1805ac570: cmp r14, r12
    *(bytes<0>*)<sym> = t474;

    // 0x1805ac577: cmp rsi, rcx
    *(bytes<0>*)<sym> = t475;

    // 0x1805ac57a: adc r8d, 0
    *(bytes<0>*)<sym> = t476;

    // 0x1805ac57e: cmp rsi, r10
    *(bytes<0>*)<sym> = t477;

    // 0x1805ac58f: lea ecx, [rcx + rax - 0x63e00000]
    *(bytes<0>*)<sym> = t478;

    // 0x1805ac596: sbb r8d, r15d
    *(bytes<0>*)<sym> = t479;

    // 0x1805ac649: cmp r15, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ac656: cmp rbx, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ac66b: mov dword ptr [r15 + r9], ecx
    *(uint8_t*)0x7fff001fed63 = t480;
    *(uint8_t*)0x7fff001fed62 = t481;
    *(uint8_t*)0x7fff001fed61 = t482;
    *(uint8_t*)0x7fff001fed60 = t483;
    *(uint32_t*)0x7fff001fed60 = v12326;

    // 0x1805ac66f: cmp rsi, rax
    *(bytes<0>*)<sym> = v12441;

    // 0x1805ac67d: mov dword ptr [rax + r9], ecx
    *(uint8_t*)0x7fff001fed63 = 0x6c;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x6c;
    *(uint8_t*)0x7fff001fed60 = 0xa0;
    *(uint32_t*)0x7fff001fed60 = 0x6c006ca0;

    // 0x1805ac681: cmp rsi, r8
    *(bytes<0>*)<sym> = v12441;

    // 0x1805ac692: mov qword ptr [rcx], r15
    *(uint8_t*)0x7fff001fee47 = 0x36;
    *(uint8_t*)0x7fff001fee46 = 0x83;
    *(uint8_t*)0x7fff001fee45 = 0x7a;
    *(uint8_t*)0x7fff001fee44 = 0x48;
    *(uint8_t*)0x7fff001fee43 = 0x68;
    *(uint8_t*)0x7fff001fee42 = 0x60;
    *(uint8_t*)0x7fff001fee41 = 0x7d;
    *(uint64_t*)0x7fff001fee40 = v12628;

    // 0x1805ac69c: mov qword ptr [rcx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t484;
    *(uint8_t*)0x7fff001fee7e = t485;
    *(uint8_t*)0x7fff001fee7d = t486;
    *(uint8_t*)0x7fff001fee7c = t487;
    *(uint8_t*)0x7fff001fee7b = t488;
    *(uint8_t*)0x7fff001fee7a = t489;
    *(uint8_t*)0x7fff001fee79 = t490;
    *(uint64_t*)0x7fff001fee78 = v12641;

    // 0x1805ac6a0: mov qword ptr [rcx + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t491;
    *(uint8_t*)0x7fff001feebe = t492;
    *(uint8_t*)0x7fff001feebd = t493;
    *(uint8_t*)0x7fff001feebc = t494;
    *(uint8_t*)0x7fff001feebb = t495;
    *(uint8_t*)0x7fff001feeba = t496;
    *(uint8_t*)0x7fff001feeb9 = t497;
    *(uint64_t*)0x7fff001feeb8 = v11943;

    // 0x1805ac6ab: mov qword ptr [rcx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t498;
    *(uint8_t*)0x7fff001feec6 = t499;
    *(uint8_t*)0x7fff001feec5 = t500;
    *(uint8_t*)0x7fff001feec4 = t501;
    *(uint8_t*)0x7fff001feec3 = t502;
    *(uint8_t*)0x7fff001feec2 = t503;
    *(uint8_t*)0x7fff001feec1 = t504;
    *(uint64_t*)0x7fff001feec0 = v12665;

    // 0x1805ac6b9: mov qword ptr [rcx + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t505;
    *(uint8_t*)0x7fff001feee6 = t506;
    *(uint8_t*)0x7fff001feee5 = t507;
    *(uint8_t*)0x7fff001feee4 = t508;
    *(uint8_t*)0x7fff001feee3 = t509;
    *(uint8_t*)0x7fff001feee2 = t510;
    *(uint8_t*)0x7fff001feee1 = t511;
    *(uint64_t*)0x7fff001feee0 = v12678;

    // 0x1805ac6c0: mov qword ptr [rcx + 0xc8], r12
    *(uint8_t*)0x7fff001fef0f = t512;
    *(uint8_t*)0x7fff001fef0e = t513;
    *(uint8_t*)0x7fff001fef0d = t514;
    *(uint8_t*)0x7fff001fef0c = t515;
    *(uint8_t*)0x7fff001fef0b = t516;
    *(uint8_t*)0x7fff001fef0a = t517;
    *(uint8_t*)0x7fff001fef09 = t518;
    *(uint64_t*)0x7fff001fef08 = v12366;

    // 0x1805ac6c7: mov qword ptr [rcx + 0x178], r11
    *(uint8_t*)0x7fff001fefbf = t519;
    *(uint8_t*)0x7fff001fefbe = t520;
    *(uint8_t*)0x7fff001fefbd = t521;
    *(uint8_t*)0x7fff001fefbc = t522;
    *(uint8_t*)0x7fff001fefbb = t523;
    *(uint8_t*)0x7fff001fefba = t524;
    *(uint8_t*)0x7fff001fefb9 = t525;
    *(uint64_t*)0x7fff001fefb8 = v12429;

    // 0x1805ac6ec: mov qword ptr [rcx + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v12751;

    // 0x1805ac760: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v12864;

    // 0x1803d659b: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x65;
    *(uint64_t*)0x7fff001fee38 = 0x1803d65a0;

    // 0x1803d65a8: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x65;
    *(uint64_t*)0x7fff001feff8 = 0x1803d65ad;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t526;
    *(uint8_t*)0x7fff001feff6 = t527;
    *(uint8_t*)0x7fff001feff5 = t528;
    *(uint8_t*)0x7fff001feff4 = t529;
    *(uint8_t*)0x7fff001feff3 = t530;
    *(uint8_t*)0x7fff001feff2 = t531;
    *(uint8_t*)0x7fff001feff1 = t532;
    *(uint64_t*)0x7fff001feff0 = v13097;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t533;
    *(uint8_t*)0x7fff001fefee = t534;
    *(uint8_t*)0x7fff001fefed = t535;
    *(uint8_t*)0x7fff001fefec = t536;
    *(uint8_t*)0x7fff001fefeb = t537;
    *(uint8_t*)0x7fff001fefea = t538;
    *(uint8_t*)0x7fff001fefe9 = t539;
    *(uint64_t*)0x7fff001fefe8 = v13101;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v13111;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t540;
    *(uint8_t*)0x7fff001fefde = t541;
    *(uint8_t*)0x7fff001fefdd = t542;
    *(uint8_t*)0x7fff001fefdc = t543;
    *(uint8_t*)0x7fff001fefdb = t544;
    *(uint8_t*)0x7fff001fefda = t545;
    *(uint8_t*)0x7fff001fefd9 = t546;
    *(uint64_t*)0x7fff001fefd8 = v13117;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t547;
    *(uint8_t*)0x7fff001fefd6 = t548;
    *(uint8_t*)0x7fff001fefd5 = t549;
    *(uint8_t*)0x7fff001fefd4 = t550;
    *(uint8_t*)0x7fff001fefd3 = t551;
    *(uint8_t*)0x7fff001fefd2 = t552;
    *(uint8_t*)0x7fff001fefd1 = t553;
    *(uint64_t*)0x7fff001fefd0 = v13075;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t554;
    *(uint8_t*)0x7fff001fefce = t555;
    *(uint8_t*)0x7fff001fefcd = t556;
    *(uint8_t*)0x7fff001fefcc = t557;
    *(uint8_t*)0x7fff001fefcb = t558;
    *(uint8_t*)0x7fff001fefca = t559;
    *(uint8_t*)0x7fff001fefc9 = t560;
    *(uint64_t*)0x7fff001fefc8 = v13109;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;
```
