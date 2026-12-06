# Devirtualized pseudocode — chain driver_14049cfbf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049cfbf` |
| seed | `0x491cdf1010b11ab1` |
| insns_emulated | `4000` |
| expected_insns | `2254` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1c18dc8517cfaa13` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2095 |
| raw mem_writes | 4850 |
| stmts after lifting | 3657 |
| constant-only writes before fold | 2342 |
| constant-only writes after fold  | 2342 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 1676 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.00 |

## Final register state (meta.final_regs)

```
   rax = 0x1c18dc8517cf9ceb
   rcx = 0x7fff001ff060
   rdx = 0x7fff001ff130
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1c18dc8517cfaa15
```

## CSE common sub-expressions

```
    t1 = (v3085 ^ v3083)
    t2 = (v3087 * v3083)
    t3 = (v3098 >> 0x3c)
    t4 = (v3107 >> 0x3a)
    t5 = zext<?>(v3118)
    t6 = (v3111 >> (zext<64>(extract<7:0>(v3100)) & 0x3f))
    t7 = (v3121 ^ v3094)
    t8 = (v3139 ^ v3137)
    t9 = (v3141 * v3137)
   t10 = (v3152 >> 0x3c)
   t11 = (v3161 >> 0x3a)
   t12 = zext<?>(v3172)
   t13 = (v3165 >> (zext<64>(extract<7:0>(v3154)) & 0x3f))
   t14 = (v3135 * v3083)
   t15 = (v3175 ^ v3148)
   t16 = (v3186 * v3137)
   t17 = (v3193 ^ v3182)
   t18 = (v3206 ^ v3204)
   t19 = (v3219 * v3204)
   t20 = (v3230 >> 0x3c)
   t21 = (v3239 >> 0x3a)
   t22 = zext<?>(v3254)
   t23 = (v3247 >> (zext<64>(extract<7:0>(v3232)) & 0x3f))
   t24 = (v3264 ^ v3197)
   t25 = (v3257 ^ v3226)
   t26 = (v3273 * v3204)
   t27 = (v3280 ^ v3182)
   t28 = (v3302 ^ v3284)
   t29 = (v3304 | v3266)
   t30 = concat(0x0, ((v3323 == 1) ? 0x1 : 0x0))
   t31 = (v3329 ^ v3327)
   t32 = (v3331 * v3327)
   t33 = (v3342 >> 0x3c)
   t34 = (v3351 >> 0x3a)
   t35 = zext<?>(v3362)
   t36 = (v3355 >> (zext<64>(extract<7:0>(v3344)) & 0x3f))
   t37 = (v3365 ^ v3338)
   t38 = (v3372 * v3327)
   t39 = (v3379 ^ v3182)
   t40 = concat(0x0, ((v3398 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v3404)
   t42 = (v3405 * v3447)
   t43 = (v3487 * v3485)
   t44 = (v3489 + v3481)
   t45 = (v3576 + v3501)
   t46 = zext<?>(v4013)
   t47 = (v9106 - v9099)
   t48 = (v9118 + v9099)
   t49 = zext<?>(v9338)
   t50 = zext<?>(v9343)
   t51 = zext<?>(v9352)
   t52 = zext<?>(v9361)
   t53 = zext<?>(v9371)
   t54 = concat(extract<63:8>(v9379), (extract<7:0>(v9371) & extract<7:0>(v9361)))
   t55 = concat(extract<63:8>(v9379), ((extract<7:0>(v9371) & extract<7:0>(v9361)) ^ extract<7:0>(v9361)))
   t56 = (v9397 ^ v9395)
   t57 = (v9401 * v9395)
   t58 = (v9412 >> 0x3c)
   t59 = (v9421 >> 0x3a)
   t60 = zext<?>(v9434)
   t61 = (v9427 >> (zext<64>(extract<7:0>(v9414)) & 0x3f))
   t62 = (v9437 ^ v9408)
   t63 = (v9453 ^ v9451)
   t64 = (v9455 * v9451)
   t65 = (v9466 >> 0x3c)
   t66 = (v9475 >> 0x3a)
   t67 = zext<?>(v9486)
   t68 = (v9479 >> (zext<64>(extract<7:0>(v9468)) & 0x3f))
   t69 = (v9444 * v9395)
   t70 = (v9489 ^ v9462)
   t71 = (v9500 * v9451)
   t72 = (v9507 ^ v9496)
   t73 = (v9520 ^ v9518)
   t74 = (v9524 * v9518)
   t75 = (v9535 >> 0x3c)
   t76 = (v9544 >> 0x3a)
   t77 = zext<?>(v9555)
   t78 = (v9548 >> (zext<64>(extract<7:0>(v9537)) & 0x3f))
   t79 = (v9565 ^ v9511)
   t80 = (v9558 ^ v9531)
   t81 = (v9574 * v9518)
   t82 = (v9581 ^ v9496)
   t83 = (v9594 ^ v9592)
   t84 = (v9596 * v9592)
   t85 = (v9607 >> 0x3c)
   t86 = (v9616 >> 0x3a)
   t87 = zext<?>(v9627)
   t88 = (v9620 >> (zext<64>(extract<7:0>(v9609)) & 0x3f))
   t89 = (v9637 ^ v9585)
   t90 = (v9639 | v9567)
   t91 = (v9630 ^ v9603)
   t92 = (v9653 * v9592)
   t93 = (v9660 ^ v9496)
   t94 = (v9671 ^ v9664)
   t95 = zext<?>(v9682)
   t96 = zext<?>(v9691)
   t97 = (v9673 | v9646)
   t98 = concat(extract<63:8>(v9379), ~(((extract<7:0>(v9371) & extract<7:0>(v9361)) ^ extract<7:0>(v9361))))
   t99 = concat(extract<63:8>(v9700), ((v9705 == 0) ? 0x1 : 0x0))
  t100 = concat(extract<63:8>(v9700), (((v9705 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9371) & extract<7:0>(v9361)) ^ extract<7:0>(v9361)))))
  t101 = concat(extract<63:8>(v9372), (extract<7:0>(v9371) & (((v9705 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9371) & extract<7:0>(v9361)) ^ extract<7:0>(v9361))))))
  t102 = concat(extract<63:8>(v9372), ((extract<7:0>(v9371) & (((v9705 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9371) & extract<7:0>(v9361)) ^ extract<7:0>(v9361))))) ^ (((v9705 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9371) & extract<7:0>(v9361)) ^ extract<7:0>(v9361))))))
  t103 = zext<?>(v9733)
  t104 = zext<?>(v9736)
  t105 = zext<?>(v9741)
  t106 = zext<?>(v9750)
  t107 = (v9801 - v9751)
  t108 = (v9817 - v9751)
  t109 = (v9751 + v9813)
  t110 = (v9819 - v9813)
  t111 = (v9845 + v9827)
  t112 = (v11010 ^ v11008)
  t113 = (v11012 * v11008)
  t114 = (v11023 >> 0x3c)
  t115 = concat(extract<63:8>(v11019), 0xba)
  t116 = (v11032 >> 0x3a)
  t117 = zext<?>(v11045)
  t118 = (v11038 >> (zext<64>(extract<7:0>(v11025)) & 0x3f))
  t119 = (v11048 ^ v11034)
  t120 = (v11067 * v11008)
  t121 = (v11074 ^ v3182)
  t122 = (v11318 + v11085)
  t123 = (v11320 * v3405)
  t124 = (v11354 - v11328)
  t125 = concat(v9860, v9861, v9862, v9863, v10865, v10866, v10867, v10868)
  t126 = (v11364 + v11328)
  t127 = (v11604 - v11596)
  t128 = (v11614 + v11606)
  t129 = (v11628 ^ v11624)
  t130 = (v11630 * v11624)
  t131 = (v11641 >> 0x3c)
  t132 = (v11667 >> 0x2)
  t133 = zext<?>(v11678)
  t134 = (v11671 >> (zext<64>(extract<7:0>(v11643)) & 0x3f))
  t135 = (v11681 ^ v11637)
  t136 = (v11702 * v11624)
  t137 = (v11715 ^ v11713)
  t138 = (v11717 * v11713)
  t139 = (v11728 >> 0x3c)
  t140 = (v11737 >> 0x2)
  t141 = zext<?>(v11748)
  t142 = (v11741 >> (zext<64>(extract<7:0>(v11730)) & 0x3f))
  t143 = (v11751 ^ v11724)
  t144 = (v11758 * v11713)
  t145 = (v11765 ^ v11709)
  t146 = (v11776 ^ v11769)
  t147 = (v11787 ^ v11785)
  t148 = (v11789 * v11785)
  t149 = (v11800 >> 0x3c)
  t150 = (v11809 >> 0x2)
  t151 = zext<?>(v11820)
  t152 = (v11813 >> (zext<64>(extract<7:0>(v11802)) & 0x3f))
  t153 = (v11823 ^ v11796)
  t154 = (v11830 * v11785)
  t155 = (v11837 ^ v11709)
  t156 = (v11848 ^ v11841)
  t157 = (v11868 - v11700)
  t158 = (v11850 | v11778)
  t159 = concat(extract<63:8>(v11841), ((v11911 == 1) ? 0x1 : 0x0))
  t160 = concat(extract<63:8>(v11841), (((v11911 == 1) ? 0x1 : 0x0) & 0x1))
  t161 = (v11924 ^ v11922)
  t162 = (v11926 * v11922)
  t163 = (v11937 >> 0x3c)
  t164 = (v11946 >> 0x2)
  t165 = zext<?>(v11957)
  t166 = (v11950 >> (zext<64>(extract<7:0>(v11939)) & 0x3f))
  t167 = (v11960 ^ v11933)
  t168 = (v11967 * v11922)
  t169 = (v11974 ^ v11709)
  t170 = concat(0x0, ((v11993 == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v12000)
  t172 = zext<?>(v12003)
  t173 = (v12026 ^ v12024)
  t174 = (v12028 * v12024)
  t175 = (v12039 >> 0x3c)
  t176 = (v12048 >> 0x2)
  t177 = zext<?>(v12061)
  t178 = (v12054 >> (zext<64>(extract<7:0>(v12041)) & 0x3f))
  t179 = (v12064 ^ v12050)
  t180 = (v12071 * v12024)
  t181 = (v12078 ^ v11709)
  t182 = (v12082 - v11700)
  t183 = (v12089 - v11902)
  t184 = (v12118 + v12097)
  t185 = (v12120 * v12011)
  t186 = (v12105 + v12344)
  t187 = (v12370 + v12372)
  t188 = (v12382 - v12374)
  t189 = (v12641 - v12372)
  t190 = (v12643 - v11902)
  t191 = (v12651 - v12344)
  t192 = (v12659 - v12405)
  t193 = (v12675 + v12667)
  t194 = (v12374 + v3935)
  t195 = (v12685 + v12405)
  t196 = (v12701 + v12693)
  t197 = (v12762 * v3462)
  t198 = (v12769 + v12756)
  t199 = (v12781 + v12783)
  t200 = (v12793 - v12789)
  t201 = (v12781 + v2794)
  t202 = (v12813 + v12820)
  t203 = (v12828 - v12789)
  t204 = (v12852 + v12844)
  t205 = (v12864 + v12820)
  t206 = (v12773 + v12789)
  t207 = (v12871 - v12789)
  t208 = (v12895 | v11889)
  t209 = (v12854 * v12897)
  t210 = (v12919 - v12915)
  t211 = (v12943 + v12935)
  t212 = (v12879 + v12927)
  t213 = (v12961 - v12927)
  t214 = (v12953 + v12973)
  t215 = (v12963 - v12973)
  t216 = (v13036 - v13038)
  t217 = (v12783 - v13076)
  t218 = (v13084 * v13092)
  t219 = (v13040 - v13098)
  t220 = (v13116 - v13076)
  t221 = (v13118 - v13094)
  t222 = (v13094 + v13076)
  t223 = (v13106 - v13142)
  t224 = (v13134 + v13142)
  t225 = (v13210 | v13092)
  t226 = (v13226 * v13191)
  t227 = (v13258 - v13114)
  t228 = (v13282 - v13274)
  t229 = (v13250 + v13284)
  t230 = (v13292 * v13224)
  t231 = (v13306 - v13274)
  t232 = (v13313 - v13300)
  t233 = (v13329 + v13321)
  t234 = (v13260 - v13339)
  t235 = (v13300 + v13274)
  t236 = (v13347 - v13363)
  t237 = (v13355 + v13363)
  t238 = (v13706 + v11078)
  t239 = (v13708 * v13724)
  t240 = (v13730 * v13724)
  t241 = (v13736 * v13724)
  t242 = (v13724 * v13699)
  t243 = (v13748 * v13742)
  t244 = (v13750 + v13720)
  t245 = (v13742 * v13716)
  t246 = (v13766 + v13762)
  t247 = (v13778 + v13770)
  t248 = (v13796 + v13770)
  t249 = (v13770 + v10972)
  t250 = (v13754 + v13816)
  t251 = (v13788 - v13816)
  t252 = (v13798 - v13816)
  t253 = (v13806 - v13816)
  t254 = (v13852 - v13726)
  t255 = (v13862 + v13854)
  t256 = (v13872 + v13738)
  t257 = (v13908 | v13915)
  t258 = (v13738 - v13882)
  t259 = (v13945 + v13937)
  t260 = (v13963 * v13915)
  t261 = (v13975 - v13971)
  t262 = (v13820 + v13983)
  t263 = (v13828 - v13983)
  t264 = (v13999 + v14015)
  t265 = (v14007 - v14015)
  t266 = (v14071 - v14064)
  t267 = (v14073 + v14081)
  t268 = (v13926 * v14083)
  t269 = (v14091 + v14097)
  t270 = (v14124 - v14064)
  t271 = (v14126 + v14081)
  t272 = (v14175 * v12897)
  t273 = (v14206 - v14183)
  t274 = (v14222 + v14214)
  t275 = (v14232 - v14183)
  t276 = (v14252 + v14183)
  t277 = (v14244 - v14270)
  t278 = (v14260 + v14270)
  t279 = (v14315 - v13726)
  t280 = (v14335 + v14333)
  t281 = (v13726 + v3935)
  t282 = (v14361 + v14353)
  t283 = (v14402 + v14394)
  t284 = (v14394 - v14412)
  t285 = (v14424 + v14416)
  t286 = (v14426 * v12004)
  t287 = (v14416 - v14434)
  t288 = (v14446 + v14438)
  t289 = (v14438 - v14456)
  t290 = (v14468 + v14460)
  t291 = (v13732 + v3974)
  t292 = (v14482 + v13882)
  t293 = (v14498 + v14412)
  t294 = (v14506 + v14434)
  t295 = (v14514 + v14456)
  t296 = (v14538 + v14530)
  t297 = (v14540 + v12728)
  t298 = extract<63:56>(v2048)
  t299 = extract<55:48>(v2048)
  t300 = extract<47:40>(v2048)
  t301 = extract<39:32>(v2048)
  t302 = extract<31:24>(v2048)
  t303 = extract<23:16>(v2048)
  t304 = extract<15:8>(v2048)
  t305 = extract<63:56>(v2050)
  t306 = extract<55:48>(v2050)
  t307 = extract<47:40>(v2050)
  t308 = extract<39:32>(v2050)
  t309 = extract<31:24>(v2050)
  t310 = extract<23:16>(v2050)
  t311 = extract<15:8>(v2050)
  t312 = extract<63:56>(v2054)
  t313 = extract<55:48>(v2054)
  t314 = extract<47:40>(v2054)
  t315 = extract<39:32>(v2054)
  t316 = extract<31:24>(v2054)
  t317 = extract<23:16>(v2054)
  t318 = extract<15:8>(v2054)
  t319 = extract<63:56>(v2058)
  t320 = extract<55:48>(v2058)
  t321 = extract<47:40>(v2058)
  t322 = extract<39:32>(v2058)
  t323 = extract<31:24>(v2058)
  t324 = extract<23:16>(v2058)
  t325 = extract<15:8>(v2058)
  t326 = extract<63:56>(v2056)
  t327 = extract<55:48>(v2056)
  t328 = extract<47:40>(v2056)
  t329 = extract<39:32>(v2056)
  t330 = extract<31:24>(v2056)
  t331 = extract<23:16>(v2056)
  t332 = extract<15:8>(v2056)
  t333 = extract<63:56>(v2051)
  t334 = extract<55:48>(v2051)
  t335 = extract<47:40>(v2051)
  t336 = extract<39:32>(v2051)
  t337 = extract<31:24>(v2051)
  t338 = extract<23:16>(v2051)
  t339 = extract<15:8>(v2051)
  t340 = extract<63:56>(v2053)
  t341 = extract<55:48>(v2053)
  t342 = extract<47:40>(v2053)
  t343 = extract<39:32>(v2053)
  t344 = extract<31:24>(v2053)
  t345 = extract<23:16>(v2053)
  t346 = extract<15:8>(v2053)
  t347 = extract<63:56>(v2055)
  t348 = extract<55:48>(v2055)
  t349 = extract<47:40>(v2055)
  t350 = extract<39:32>(v2055)
  t351 = extract<31:24>(v2055)
  t352 = extract<23:16>(v2055)
  t353 = extract<15:8>(v2055)
  t354 = extract<63:56>(v2057)
  t355 = extract<55:48>(v2057)
  t356 = extract<47:40>(v2057)
  t357 = extract<39:32>(v2057)
  t358 = extract<31:24>(v2057)
  t359 = extract<23:16>(v2057)
  t360 = extract<15:8>(v2057)
  t361 = extract<63:56>(v2403)
  t362 = extract<55:48>(v2403)
  t363 = extract<47:40>(v2403)
  t364 = extract<39:32>(v2403)
  t365 = extract<31:24>(v2403)
  t366 = extract<23:16>(v2403)
  t367 = extract<15:8>(v2403)
  t368 = extract<63:56>(v2059)
  t369 = extract<55:48>(v2059)
  t370 = extract<47:40>(v2059)
  t371 = extract<39:32>(v2059)
  t372 = extract<31:24>(v2059)
  t373 = extract<23:16>(v2059)
  t374 = extract<15:8>(v2059)
  t375 = extract<63:56>(v2049)
  t376 = extract<55:48>(v2049)
  t377 = extract<47:40>(v2049)
  t378 = extract<39:32>(v2049)
  t379 = extract<31:24>(v2049)
  t380 = extract<23:16>(v2049)
  t381 = extract<15:8>(v2049)
  t382 = extract<31:0>(v3100)
  t383 = extract<31:0>(v3154)
  t384 = extract<63:56>(v2792)
  t385 = extract<55:48>(v2792)
  t386 = extract<47:40>(v2792)
  t387 = extract<39:32>(v2792)
  t388 = extract<31:24>(v2792)
  t389 = extract<23:16>(v2792)
  t390 = extract<15:8>(v2792)
  t391 = extract<31:0>(v3232)
  t392 = extract<63:56>(v3182)
  t393 = extract<55:48>(v3182)
  t394 = extract<47:40>(v3182)
  t395 = extract<39:32>(v3182)
  t396 = extract<31:24>(v3182)
  t397 = extract<23:16>(v3182)
  t398 = extract<15:8>(v3182)
  t399 = extract<31:0>(v3344)
  t400 = (v3383 - v3390)
  t401 = (extract<31:0>(v3402) & extract<31:0>(v3325))
  t402 = extract<63:56>(v3405)
  t403 = extract<55:48>(v3405)
  t404 = extract<47:40>(v3405)
  t405 = extract<39:32>(v3405)
  t406 = extract<31:24>(v3404)
  t407 = extract<23:16>(v3404)
  t408 = extract<15:8>(v3404)
  t409 = extract<63:56>(v3462)
  t410 = extract<55:48>(v3462)
  t411 = extract<47:40>(v3462)
  t412 = extract<39:32>(v3462)
  t413 = extract<31:24>(v3462)
  t414 = extract<23:16>(v3462)
  t415 = extract<15:8>(v3462)
  t416 = extract<63:56>(v3493)
  t417 = extract<55:48>(v3493)
  t418 = extract<47:40>(v3493)
  t419 = extract<39:32>(v3493)
  t420 = extract<31:24>(v3493)
  t421 = extract<23:16>(v3493)
  t422 = extract<15:8>(v3493)
  t423 = extract<63:56>(v3578)
  t424 = extract<55:48>(v3578)
  t425 = extract<47:40>(v3578)
  t426 = extract<39:32>(v3578)
  t427 = extract<31:24>(v3578)
  t428 = extract<23:16>(v3578)
  t429 = extract<15:8>(v3578)
  t430 = extract<63:56>(v3948)
  t431 = extract<55:48>(v3948)
  t432 = extract<47:40>(v3948)
  t433 = extract<39:32>(v3948)
  t434 = extract<31:24>(v3948)
  t435 = extract<23:16>(v3948)
  t436 = extract<15:8>(v3948)
  t437 = extract<63:56>(v3961)
  t438 = extract<55:48>(v3961)
  t439 = extract<47:40>(v3961)
  t440 = extract<39:32>(v3961)
  t441 = extract<31:24>(v3961)
  t442 = extract<23:16>(v3961)
  t443 = extract<15:8>(v3961)
  t444 = extract<63:56>(v3987)
  t445 = extract<55:48>(v3987)
  t446 = extract<47:40>(v3987)
  t447 = extract<39:32>(v3987)
  t448 = extract<31:24>(v3987)
  t449 = extract<23:16>(v3987)
  t450 = extract<15:8>(v3987)
  t451 = extract<31:0>(v2055)
  t452 = extract<63:56>(v4014)
  t453 = extract<55:48>(v4014)
  t454 = extract<47:40>(v4014)
  t455 = extract<39:32>(v4014)
  t456 = extract<63:56>(v4027)
  t457 = extract<55:48>(v4027)
  t458 = extract<47:40>(v4027)
  t459 = extract<39:32>(v4027)
  t460 = extract<31:24>(v4027)
  t461 = extract<23:16>(v4027)
  t462 = extract<15:8>(v4027)
  t463 = extract<63:56>(v4040)
  t464 = extract<55:48>(v4040)
  t465 = extract<47:40>(v4040)
  t466 = extract<39:32>(v4040)
  t467 = extract<31:24>(v4040)
  t468 = extract<23:16>(v4040)
  t469 = extract<15:8>(v4040)
  t470 = extract<63:56>(v4053)
  t471 = extract<55:48>(v4053)
  t472 = extract<47:40>(v4053)
  t473 = extract<39:32>(v4053)
  t474 = extract<31:24>(v4053)
  t475 = extract<23:16>(v4053)
  t476 = extract<15:8>(v4053)
  t477 = extract<63:56>(v9122)
  t478 = extract<55:48>(v9122)
  t479 = extract<47:40>(v9122)
  t480 = extract<39:32>(v9122)
  t481 = extract<31:24>(v9122)
  t482 = extract<23:16>(v9122)
  t483 = extract<15:8>(v9122)
  t484 = (0x15805589 * v4013)
  t485 = (v9338 + 0x25e223e5)
  t486 = (v9343 + 0xb59d81c1)
  t487 = (v9352 >> 0x1f)
  t488 = (v4013 >> 0x1f)
  t489 = extract<31:0>(v9414)
  t490 = extract<31:0>(v9468)
  t491 = extract<31:0>(v9537)
  t492 = extract<31:0>(v9609)
  t493 = (v4013 - 0x25e223e5)
  t494 = (v9682 + 0x4a627e3f)
  t495 = ((extract<7:0>(v9371) & (((v9705 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9371) & extract<7:0>(v9361)) ^ extract<7:0>(v9361))))) ^ (((v9705 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9371) & extract<7:0>(v9361)) ^ extract<7:0>(v9361)))))
  t496 = zext<?>(v9732)
  t497 = (v9733 * v9691)
  t498 = (v9736 + 0x25e223e5)
  t499 = (v9741 + 0xb59d81c1)
  t500 = extract<63:56>(v9849)
  t501 = extract<55:48>(v9849)
  t502 = extract<47:40>(v9849)
  t503 = extract<39:32>(v9849)
  t504 = extract<31:24>(v9849)
  t505 = extract<23:16>(v9849)
  t506 = extract<15:8>(v9849)
  t507 = extract<31:0>(v11025)
  t508 = extract<63:56>(v11078)
  t509 = extract<55:48>(v11078)
  t510 = extract<47:40>(v11078)
  t511 = extract<39:32>(v11078)
  t512 = extract<31:24>(v11078)
  t513 = extract<23:16>(v11078)
  t514 = extract<15:8>(v11078)
  t515 = extract<31:0>(v11643)
  t516 = extract<31:0>(v11730)
  t517 = extract<31:0>(v11802)
  t518 = extract<63:56>(v11700)
  t519 = extract<55:48>(v11700)
  t520 = extract<47:40>(v11700)
  t521 = extract<39:32>(v11700)
  t522 = extract<31:24>(v11700)
  t523 = extract<23:16>(v11700)
  t524 = extract<15:8>(v11700)
  t525 = extract<31:0>(v11939)
  t526 = (v11978 - v11985)
  t527 = (((v11911 == 1) ? 0x1 : 0x0) & 0x1)
  t528 = zext<?>(v11999)
  t529 = (extract<31:0>(v11997) & v12000)
  t530 = extract<63:56>(v12004)
  t531 = extract<55:48>(v12004)
  t532 = extract<47:40>(v12004)
  t533 = extract<39:32>(v12004)
  t534 = extract<31:24>(v12003)
  t535 = extract<23:16>(v12003)
  t536 = extract<15:8>(v12003)
  t537 = extract<31:0>(v12041)
  t538 = extract<63:56>(v11902)
  t539 = extract<55:48>(v11902)
  t540 = extract<47:40>(v11902)
  t541 = extract<39:32>(v11902)
  t542 = extract<31:24>(v11902)
  t543 = extract<23:16>(v11902)
  t544 = extract<15:8>(v11902)
  t545 = extract<63:56>(v12344)
  t546 = extract<55:48>(v12344)
  t547 = extract<47:40>(v12344)
  t548 = extract<39:32>(v12344)
  t549 = extract<31:24>(v12344)
  t550 = extract<23:16>(v12344)
  t551 = extract<15:8>(v12344)
  t552 = extract<63:56>(v12728)
  t553 = extract<55:48>(v12728)
  t554 = extract<47:40>(v12728)
  t555 = extract<39:32>(v12728)
  t556 = extract<31:24>(v12728)
  t557 = extract<23:16>(v12728)
  t558 = extract<15:8>(v12728)
  t559 = extract<63:56>(v12897)
  t560 = extract<55:48>(v12897)
  t561 = extract<47:40>(v12897)
  t562 = extract<39:32>(v12897)
  t563 = extract<31:24>(v12897)
  t564 = extract<23:16>(v12897)
  t565 = extract<15:8>(v12897)
  t566 = extract<63:56>(v12997)
  t567 = extract<55:48>(v12997)
  t568 = extract<47:40>(v12997)
  t569 = extract<39:32>(v12997)
  t570 = extract<31:24>(v12997)
  t571 = extract<23:16>(v12997)
  t572 = extract<15:8>(v12997)
  t573 = extract<63:56>(v13168)
  t574 = extract<55:48>(v13168)
  t575 = extract<47:40>(v13168)
  t576 = extract<39:32>(v13168)
  t577 = extract<31:24>(v13168)
  t578 = extract<23:16>(v13168)
  t579 = extract<15:8>(v13168)
  t580 = extract<63:56>(v13594)
  t581 = extract<55:48>(v13594)
  t582 = extract<47:40>(v13594)
  t583 = extract<39:32>(v13594)
  t584 = extract<31:24>(v13594)
  t585 = extract<23:16>(v13594)
  t586 = extract<15:8>(v13594)
  t587 = extract<63:56>(v13607)
  t588 = extract<55:48>(v13607)
  t589 = extract<47:40>(v13607)
  t590 = extract<39:32>(v13607)
  t591 = extract<31:24>(v13607)
  t592 = extract<23:16>(v13607)
  t593 = extract<15:8>(v13607)
  t594 = extract<63:56>(v13620)
  t595 = extract<55:48>(v13620)
  t596 = extract<47:40>(v13620)
  t597 = extract<39:32>(v13620)
  t598 = extract<31:24>(v13620)
  t599 = extract<23:16>(v13620)
  t600 = extract<15:8>(v13620)
  t601 = extract<63:56>(v13395)
  t602 = extract<55:48>(v13395)
  t603 = extract<47:40>(v13395)
  t604 = extract<39:32>(v13395)
  t605 = extract<31:24>(v13395)
  t606 = extract<23:16>(v13395)
  t607 = extract<15:8>(v13395)
  t608 = extract<63:56>(v13387)
  t609 = extract<55:48>(v13387)
  t610 = extract<47:40>(v13387)
  t611 = extract<39:32>(v13387)
  t612 = extract<31:24>(v13387)
  t613 = extract<23:16>(v13387)
  t614 = extract<15:8>(v13387)
  t615 = extract<63:56>(v13882)
  t616 = extract<55:48>(v13882)
  t617 = extract<47:40>(v13882)
  t618 = extract<39:32>(v13882)
  t619 = extract<31:24>(v13882)
  t620 = extract<23:16>(v13882)
  t621 = extract<15:8>(v13882)
  t622 = extract<63:56>(v14039)
  t623 = extract<55:48>(v14039)
  t624 = extract<47:40>(v14039)
  t625 = extract<39:32>(v14039)
  t626 = extract<31:24>(v14039)
  t627 = extract<23:16>(v14039)
  t628 = extract<15:8>(v14039)
  t629 = extract<63:56>(v14105)
  t630 = extract<55:48>(v14105)
  t631 = extract<47:40>(v14105)
  t632 = extract<39:32>(v14105)
  t633 = extract<31:24>(v14105)
  t634 = extract<23:16>(v14105)
  t635 = extract<15:8>(v14105)
  t636 = extract<63:56>(v14296)
  t637 = extract<55:48>(v14296)
  t638 = extract<47:40>(v14296)
  t639 = extract<39:32>(v14296)
  t640 = extract<31:24>(v14296)
  t641 = extract<23:16>(v14296)
  t642 = extract<15:8>(v14296)
  t643 = extract<63:56>(v14375)
  t644 = extract<55:48>(v14375)
  t645 = extract<47:40>(v14375)
  t646 = extract<39:32>(v14375)
  t647 = extract<31:24>(v14375)
  t648 = extract<23:16>(v14375)
  t649 = extract<15:8>(v14375)
  t650 = extract<7:0>(v14614)
  t651 = (0x2 * extract<7:0>(v14614))
  t652 = (0x3 * extract<7:0>(v14614))
  t653 = (0x4 * extract<7:0>(v14614))
  t654 = (0x5 * extract<7:0>(v14614))
  t655 = (0x6 * extract<7:0>(v14614))
  t656 = (0x7 * extract<7:0>(v14614))
  t657 = (0x8 * extract<7:0>(v14614))
  t658 = (0x9 * extract<7:0>(v14614))
  t659 = (0xa * extract<7:0>(v14614))
  t660 = (0xb * extract<7:0>(v14614))
  t661 = (0xc * extract<7:0>(v14614))
  t662 = (0xd * extract<7:0>(v14614))
  t663 = (0xe * extract<7:0>(v14614))
  t664 = (0xf * extract<7:0>(v14614))
  t665 = (0x10 * extract<7:0>(v14614))
  t666 = (0x11 * extract<7:0>(v14614))
  t667 = (0x12 * extract<7:0>(v14614))
  t668 = (0x13 * extract<7:0>(v14614))
  t669 = (0x14 * extract<7:0>(v14614))
  t670 = (0x15 * extract<7:0>(v14614))
  t671 = (0x16 * extract<7:0>(v14614))
  t672 = (0x17 * extract<7:0>(v14614))
  t673 = (0x18 * extract<7:0>(v14614))
  t674 = (0x19 * extract<7:0>(v14614))
  t675 = (0x1a * extract<7:0>(v14614))
  t676 = (0x1b * extract<7:0>(v14614))
  t677 = (0x1c * extract<7:0>(v14614))
  t678 = (0x1d * extract<7:0>(v14614))
  t679 = (0x1e * extract<7:0>(v14614))
  t680 = (0x1f * extract<7:0>(v14614))
  t681 = (0x20 * extract<7:0>(v14614))
  t682 = (0x21 * extract<7:0>(v14614))
  t683 = (0x22 * extract<7:0>(v14614))
  t684 = (0x23 * extract<7:0>(v14614))
  t685 = (0x24 * extract<7:0>(v14614))
  t686 = (0x25 * extract<7:0>(v14614))
  t687 = (0x26 * extract<7:0>(v14614))
  t688 = (0x27 * extract<7:0>(v14614))
  t689 = (0x28 * extract<7:0>(v14614))
  t690 = (0x29 * extract<7:0>(v14614))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1415f9b6f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142079dc1: mov rbp, rsp
    rbp = v2770;

    // 0x142079dcb: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2054;

    // 0x142079dd0: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x142079dd8: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x142079e3a: imul rcx, rdx
    rcx = v2898;

    // 0x142079eb6: mov r13, rdi
    r13 = v2796;

    // 0x142079ec7: mov rsi, rbx
    rsi = v2792;

    // 0x142079eca: xor rsi, rax
    rsi = t1;

    // 0x142079ecd: imul rsi, rax
    rsi = t2;

    // 0x142079ed1: mov rdx, rsi
    rdx = v3094;

    // 0x142079ed4: shr rdx, 0x3c
    rdx = t3;

    // 0x142079ed8: mov rdi, rsi
    rdi = v3094;

    // 0x142079ede: shr rdi, cl
    rdi = t4;

    // 0x142079ee1: mov ecx, edx
    rcx = t5;

    // 0x142079ee3: shr rdi, cl
    rdi = t6;

    // 0x142079ee6: xor rdi, rsi
    rdi = t7;

    // 0x142079ee9: mov r14, rdi
    r14 = v3128;

    // 0x142079ef6: mov r10, rbx
    r10 = v2792;

    // 0x142079ef9: xor r10, rdi
    r10 = t8;

    // 0x142079efc: imul r10, rdi
    r10 = t9;

    // 0x142079f00: mov rdx, r10
    rdx = v3148;

    // 0x142079f03: shr rdx, 0x3c
    rdx = t10;

    // 0x142079f07: mov rsi, r10
    rsi = v3148;

    // 0x142079f0d: shr rsi, cl
    rsi = t11;

    // 0x142079f10: mov ecx, edx
    rcx = t12;

    // 0x142079f12: shr rsi, cl
    rsi = t13;

    // 0x142079f15: imul r14, rax
    r14 = t14;

    // 0x142079f19: xor rsi, r10
    rsi = t15;

    // 0x142079f1c: imul rsi, rdi
    rsi = t16;

    // 0x142079f20: xor rsi, r14
    rsi = t17;

    // 0x142079f2d: mov rdi, rbx
    rdi = v2792;

    // 0x142079f37: xor rdi, rax
    rdi = t18;

    // 0x142079f3a: imul rdi, rax
    rdi = t19;

    // 0x142079f3e: mov rdx, rdi
    rdx = v3226;

    // 0x142079f41: shr rdx, 0x3c
    rdx = t20;

    // 0x142079f45: mov r10, rdi
    r10 = v3226;

    // 0x142079f4f: shr r10, cl
    r10 = t21;

    // 0x142079f52: mov ecx, edx
    rcx = t22;

    // 0x142079f54: shr r10, cl
    r10 = t23;

    // 0x142079f61: xor rcx, rsi
    rcx = t24;

    // 0x142079f64: xor r10, rdi
    r10 = t25;

    // 0x142079f67: imul r10, rax
    r10 = t26;

    // 0x142079f6b: xor r10, r14
    r10 = t27;

    // 0x142079f7f: xor rdx, r10
    rdx = t28;

    // 0x142079f84: or rdx, rcx
    rdx = t29;

    // 0x142079f87: sete al
    rax = t30;

    // 0x142079f94: mov rdi, rbx
    rdi = v2792;

    // 0x142079f97: xor rdi, rsi
    rdi = t31;

    // 0x142079f9a: imul rdi, rsi
    rdi = t32;

    // 0x142079f9e: mov rdx, rdi
    rdx = v3338;

    // 0x142079fa1: shr rdx, 0x3c
    rdx = t33;

    // 0x142079fa5: mov r10, rdi
    r10 = v3338;

    // 0x142079fab: shr r10, cl
    r10 = t34;

    // 0x142079fae: mov ecx, edx
    rcx = t35;

    // 0x142079fb0: shr r10, cl
    r10 = t36;

    // 0x142079fb3: xor r10, rdi
    r10 = t37;

    // 0x142079fb6: imul r10, rsi
    r10 = t38;

    // 0x142079fba: xor r10, r14
    r10 = t39;

    // 0x142079fcf: sete cl
    rcx = t40;

    // 0x142079fd2: and ecx, eax
    rcx = t41;

    // 0x142079ff7: imul rcx, r11
    rcx = t42;

    // 0x14207a00c: mov rax, r11
    rax = v3447;

    // 0x14207a01d: mov rdx, rcx
    rdx = v3462;

    // 0x14207a020: imul rdx, rsi
    rdx = t43;

    // 0x14207a024: add rdx, rax
    rdx = t44;

    // 0x14207a027: mov rsi, rdx
    rsi = v3493;

    // 0x14207a03e: mov r15, r13
    r15 = v3074;

    // 0x14207a045: mov rax, qword ptr [rbp - 0x10]
    rax = v2869;

    // 0x14207a059: imul rcx, qword ptr [rbp - 0x20]
    rcx = v3548;

    // 0x14207a065: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14207a06a: add rax, rsi
    rax = t45;

    // 0x14207a0a9: mov rsi, rdi
    rsi = v3597;

    // 0x14207a0b2: mov r14, rsi
    r14 = v3680;

    // 0x14207a0bf: mov rcx, rdi
    rcx = v3597;

    // 0x14207a0c2: mov r13, rdi
    r13 = v3597;

    // 0x14207a106: mov rax, r13
    rax = v3718;

    // 0x14207a10d: mov r14, rax
    r14 = v3838;

    // 0x14207a114: mov rax, r13
    rax = v3718;

    // 0x14207a144: mov r10, qword ptr [r12]
    r10 = v2710;

    // 0x14207a14f: mov r10, qword ptr [r12 + 0x30]
    r10 = v2050;

    // 0x14207a15b: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x14207a16a: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x14207a179: mov r10, qword ptr [r12 + 0xe8]
    r10 = v2051;

    // 0x14207a188: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x14207a197: mov r10d, dword ptr [r12 + 0x100]
    r10 = t46;

    // 0x14207a1a6: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x14207a1b5: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x14207a1c4: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x14207a1dd: mov r8, qword ptr [rbp - 0x38]
    r8 = v2929;

    // 0x14207a242: mov r10, qword ptr [rbp - 0x10]
    r10 = v2869;

    // 0x14207a246: mov rax, r10
    rax = v4217;

    // 0x14207a259: mov r14, qword ptr [rbp - 0x20]
    r14 = v2854;

    // 0x14207a25d: imul rcx, r14
    rcx = v4231;

    // 0x14207a261: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2794;

    // 0x14207a270: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3718;

    // 0x14207a293: mov r12, qword ptr [rbp - 0x50]
    r12 = v3720;

    // 0x14207a2ab: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3680;

    // 0x14207a2dd: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3860;

    // 0x14207a30f: mov rax, qword ptr [rbp - 0x58]
    rax = v3838;

    // 0x14207a340: mov rax, r10
    rax = v4217;

    // 0x14207a353: imul rcx, r14
    rcx = v4597;

    // 0x14207a35d: mov rax, qword ptr [rbp - 0x18]
    rax = v3718;

    // 0x14207a371: mov rcx, rax
    rcx = v4625;

    // 0x14207a392: mov r12, rcx
    r12 = v4646;

    // 0x14207a3a5: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3680;

    // 0x14207a474: or rdi, rax
    rdi = v5018;

    // 0x14207a48f: mov r9, qword ptr [rbp - 0x28]
    r9 = v3074;

    // 0x14207a496: mov rax, qword ptr [rbp - 0x10]
    rax = v2869;

    // 0x14207a4aa: mov r12, qword ptr [rbp - 0x20]
    r12 = v2854;

    // 0x14207a4ae: imul rcx, r12
    rcx = v5068;

    // 0x14207a4c9: mov rax, qword ptr [rbp - 0x60]
    rax = v3860;

    // 0x14207a529: mov r14, qword ptr [rbp - 0x58]
    r14 = v3838;

    // 0x14207a55c: mov r13, qword ptr [rbp - 0x10]
    r13 = v2869;

    // 0x14207a560: mov rax, r13
    rax = v5340;

    // 0x14207a573: imul rcx, r12
    rcx = v5354;

    // 0x14207a577: mov r12, qword ptr [rbp - 0x30]
    r12 = v2794;

    // 0x14207a581: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3718;

    // 0x14207a5ab: mov r11, qword ptr [rbp - 0x50]
    r11 = v3720;

    // 0x14207a5c3: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3680;

    // 0x14207a5f3: mov r15, qword ptr [rbp - 0x60]
    r15 = v3860;

    // 0x14207a65f: mov rax, r13
    rax = v5340;

    // 0x14207a672: imul rsi, qword ptr [rbp - 0x20]
    rsi = v5711;

    // 0x14207a67d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3718;

    // 0x14207a6c6: mov r14, qword ptr [rbp - 0x40]
    r14 = v3680;

    // 0x14207a749: mov r13, qword ptr [rbp - 0x58]
    r13 = v3838;

    // 0x14207a77b: mov rax, qword ptr [rbp - 0x10]
    rax = v2869;

    // 0x14207a78f: mov r12, qword ptr [rbp - 0x20]
    r12 = v2854;

    // 0x14207a793: imul rsi, r12
    rsi = v6096;

    // 0x14207a7a3: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3718;

    // 0x14207a7c8: mov rax, qword ptr [rbp - 0x50]
    rax = v3720;

    // 0x14207a7f3: mov r14, qword ptr [rbp - 0x40]
    r14 = v3680;

    // 0x14207a821: mov r10, qword ptr [rbp - 0x60]
    r10 = v3860;

    // 0x14207a8a5: mov r15, qword ptr [rbp - 0x10]
    r15 = v2869;

    // 0x14207a8a9: mov rax, r15
    rax = v6499;

    // 0x14207a8bc: imul rsi, r12
    rsi = v6513;

    // 0x14207a8cc: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3718;

    // 0x14207a8ee: mov rax, qword ptr [rbp - 0x50]
    rax = v3720;

    // 0x14207a907: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3680;

    // 0x14207a939: mov r12, qword ptr [rbp - 0x60]
    r12 = v3860;

    // 0x14207a986: mov rax, qword ptr [rbp - 0x58]
    rax = v3838;

    // 0x14207a9c2: mov r14, qword ptr [rbp - 0x28]
    r14 = v3074;

    // 0x14207a9c9: mov rax, r15
    rax = v6499;

    // 0x14207a9dc: imul rdx, qword ptr [rbp - 0x20]
    rdx = v6912;

    // 0x14207a9e1: mov r15, qword ptr [rbp - 0x30]
    r15 = v2794;

    // 0x14207a9f0: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3718;

    // 0x14207aa15: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3720;

    // 0x14207aa2c: mov r13, qword ptr [rbp - 0x40]
    r13 = v3680;

    // 0x14207aa86: mov rax, qword ptr [rbp - 0x58]
    rax = v3838;

    // 0x14207aab7: mov rax, qword ptr [rbp - 0x10]
    rax = v2869;

    // 0x14207aacb: imul rsi, qword ptr [rbp - 0x20]
    rsi = v7269;

    // 0x14207aadc: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3718;

    // 0x14207aaff: mov rax, qword ptr [rbp - 0x50]
    rax = v3720;

    // 0x14207abab: mov r15, qword ptr [rbp - 0x58]
    r15 = v3838;

    // 0x14207abe9: mov rax, qword ptr [rbp - 0x10]
    rax = v2869;

    // 0x14207abfd: imul rdx, qword ptr [rbp - 0x20]
    rdx = v7690;

    // 0x14207ac09: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3718;

    // 0x14207ac2c: mov r12, qword ptr [rbp - 0x50]
    r12 = v3720;

    // 0x14207ac4c: mov r13, qword ptr [rbp - 0x40]
    r13 = v3680;

    // 0x14207ac79: mov r9, qword ptr [rbp - 0x60]
    r9 = v3860;

    // 0x14207acff: mov rax, qword ptr [rbp - 0x10]
    rax = v2869;

    // 0x14207ad13: imul rsi, qword ptr [rbp - 0x20]
    rsi = v8087;

    // 0x14207ad24: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3718;

    // 0x14207ad8e: mov r13, qword ptr [rbp - 0x60]
    r13 = v3860;

    // 0x14207ae28: mov r8, qword ptr [rbp - 0x28]
    r8 = v3074;

    // 0x14207ae2f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2869;

    // 0x14207ae33: mov rax, rsi
    rax = v8486;

    // 0x14207ae59: mov rax, qword ptr [rbp - 0xa0]
    rax = v2824;

    // 0x14207ae60: or rax, rdi
    rax = v8525;

    // 0x14207ae63: mov r11, rdi
    r11 = v8525;

    // 0x14207ae6a: imul rdx, rax
    rdx = v8500;

    // 0x14207ae6e: mov r10, rax
    r10 = v8529;

    // 0x14207ae75: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2794;

    // 0x14207ae8c: mov rax, rsi
    rax = v8486;

    // 0x14207ae8f: mov rbx, rsi
    rbx = v8486;

    // 0x14207aea2: imul rdx, r10
    rdx = v8607;

    // 0x14207aea9: mov r10, rdi
    r10 = v8566;

    // 0x14207aed9: mov r8, qword ptr [rbp - 0x20]
    r8 = v2854;

    // 0x14207aedd: imul rsi, r8
    rsi = v8665;

    // 0x14207aee1: mov rax, rbx
    rax = v8595;

    // 0x14207aefd: imul rdi, r11
    rdi = v8699;

    // 0x14207af09: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3718;

    // 0x14207af2b: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3720;

    // 0x14207af47: mov r11, qword ptr [rbp - 0x40]
    r11 = v3680;

    // 0x14207afc3: mov rcx, qword ptr [rcx + r9]
    rcx = v8455;

    // 0x14207b00a: mov rax, qword ptr [rbp - 0x88]
    rax = v2792;

    // 0x14207b011: sub rax, rsi
    rax = t47;

    // 0x14207b014: mov rdi, r8
    rdi = v8673;

    // 0x14207b017: imul rax, r8
    rax = v9108;

    // 0x14207b01b: add rax, rsi
    rax = t48;

    // 0x14207b036: mov r8, qword ptr [rbp - 0x28]
    r8 = v3074;

    // 0x14207b05a: imul r11, rdi
    r11 = v9173;

    // 0x14207b07e: imul rcx, qword ptr [rbp - 0x38]
    rcx = v9212;

    // 0x14207b095: mov rsi, rdx
    rsi = v9241;

    // 0x14207b09c: mov rax, qword ptr [rbp - 0x10]
    rax = v2869;

    // 0x14207b0ba: imul rdx, rsi
    rdx = v9276;

    // 0x14207b0c1: mov rax, r8
    rax = v9145;

    // 0x14207b0d5: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4014;

    // 0x14207b0dc: imul eax, ecx
    rax = t49;

    // 0x14207b0df: add eax, r8d
    rax = t50;

    // 0x14207b0e2: add eax, 0xb59d81c1
    rax = t51;

    // 0x14207b0e7: shr eax, 0x1f
    rax = t52;

    // 0x14207b0ea: mov r14d, ecx
    r14 = t46;

    // 0x14207b0ed: shr r14d, 0x1f
    r14 = t53;

    // 0x14207b0f1: mov r15d, r14d
    r15 = t53;

    // 0x14207b0f4: and r15b, al
    r15 = t54;

    // 0x14207b0f7: xor r15b, al
    r15 = t55;

    // 0x14207b104: mov rdi, rcx
    rdi = v9336;

    // 0x14207b107: mov rax, rcx
    rax = v9336;

    // 0x14207b10a: xor rdi, r9
    rdi = t56;

    // 0x14207b10d: imul rdi, r9
    rdi = t57;

    // 0x14207b111: mov rdx, rdi
    rdx = v9408;

    // 0x14207b114: shr rdx, 0x3c
    rdx = t58;

    // 0x14207b118: mov rsi, rdi
    rsi = v9408;

    // 0x14207b120: shr rsi, cl
    rsi = t59;

    // 0x14207b123: mov ecx, edx
    rcx = t60;

    // 0x14207b125: shr rsi, cl
    rsi = t61;

    // 0x14207b128: xor rsi, rdi
    rsi = t62;

    // 0x14207b135: mov r12, rax
    r12 = v9399;

    // 0x14207b138: xor r12, r10
    r12 = t63;

    // 0x14207b13b: imul r12, r10
    r12 = t64;

    // 0x14207b13f: mov rdx, r12
    rdx = v9462;

    // 0x14207b142: shr rdx, 0x3c
    rdx = t65;

    // 0x14207b146: mov rdi, r12
    rdi = v9462;

    // 0x14207b14b: shr rdi, cl
    rdi = t66;

    // 0x14207b14e: mov ecx, edx
    rcx = t67;

    // 0x14207b150: shr rdi, cl
    rdi = t68;

    // 0x14207b153: imul rsi, r9
    rsi = t69;

    // 0x14207b157: xor rdi, r12
    rdi = t70;

    // 0x14207b15a: imul rdi, r10
    rdi = t71;

    // 0x14207b15e: xor rdi, rsi
    rdi = t72;

    // 0x14207b16b: mov r13, rax
    r13 = v9399;

    // 0x14207b16e: mov r9, rax
    r9 = v9399;

    // 0x14207b171: xor r13, r12
    r13 = t73;

    // 0x14207b174: imul r13, r12
    r13 = t74;

    // 0x14207b178: mov rdx, r13
    rdx = v9531;

    // 0x14207b17b: shr rdx, 0x3c
    rdx = t75;

    // 0x14207b17f: mov rax, r13
    rax = v9531;

    // 0x14207b184: shr rax, cl
    rax = t76;

    // 0x14207b187: mov ecx, edx
    rcx = t77;

    // 0x14207b189: shr rax, cl
    rax = t78;

    // 0x14207b196: xor r10, rdi
    r10 = t79;

    // 0x14207b199: xor rax, r13
    rax = t80;

    // 0x14207b19c: imul rax, r12
    rax = t81;

    // 0x14207b1a0: xor rax, rsi
    rax = t82;

    // 0x14207b1ad: mov r12, r9
    r12 = v9522;

    // 0x14207b1b0: xor r12, rdi
    r12 = t83;

    // 0x14207b1b3: imul r12, rdi
    r12 = t84;

    // 0x14207b1b7: mov rdx, r12
    rdx = v9603;

    // 0x14207b1ba: shr rdx, 0x3c
    rdx = t85;

    // 0x14207b1be: mov r13, r12
    r13 = v9603;

    // 0x14207b1c3: shr r13, cl
    r13 = t86;

    // 0x14207b1c6: mov ecx, edx
    rcx = t87;

    // 0x14207b1c8: shr r13, cl
    r13 = t88;

    // 0x14207b1d5: xor rcx, rax
    rcx = t89;

    // 0x14207b1d8: or rcx, r10
    rcx = t90;

    // 0x14207b1db: xor r13, r12
    r13 = t91;

    // 0x14207b1de: imul r13, rdi
    r13 = t92;

    // 0x14207b1e2: xor r13, rsi
    r13 = t93;

    // 0x14207b1ef: xor rax, r13
    rax = t94;

    // 0x14207b1f2: mov edx, r9d
    rdx = t46;

    // 0x14207b1f5: sub edx, r8d
    rdx = t95;

    // 0x14207b1f8: add edx, 0x4a627e3f
    rdx = t96;

    // 0x14207b1fe: or rax, rcx
    rax = t97;

    // 0x14207b201: not r15b
    r15 = t98;

    // 0x14207b204: setne al
    rax = t99;

    // 0x14207b207: and al, r15b
    rax = t100;

    // 0x14207b20a: and r14b, al
    r14 = t101;

    // 0x14207b20d: xor r14b, al
    r14 = t102;

    // 0x14207b210: movzx eax, r14b
    rax = t103;

    // 0x14207b214: imul eax, edx
    rax = t104;

    // 0x14207b217: add eax, r8d
    rax = t105;

    // 0x14207b21a: add eax, 0xb59d81c1
    rax = t106;

    // 0x14207b229: mov r10, qword ptr [rbp - 0x28]
    r10 = v3074;

    // 0x14207b23a: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2794;

    // 0x14207b24b: mov rdi, qword ptr [rbp - 0x78]
    rdi = v8993;

    // 0x14207b24f: sub rdi, rax
    rdi = t107;

    // 0x14207b252: mov r14, qword ptr [rbp - 0x20]
    r14 = v2854;

    // 0x14207b256: imul rdi, r14
    rdi = v9803;

    // 0x14207b25a: mov rcx, rdx
    rcx = v9782;

    // 0x14207b25d: sub rcx, rax
    rcx = t108;

    // 0x14207b260: add rax, rdi
    rax = t109;

    // 0x14207b263: sub rcx, rdi
    rcx = t110;

    // 0x14207b266: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8525;

    // 0x14207b26a: imul rcx, rdi
    rcx = v9835;

    // 0x14207b26e: add rcx, rax
    rcx = t111;

    // 0x14207b28c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2869;

    // 0x14207b2a0: imul rax, qword ptr [rbp - 0x70]
    rax = v9891;

    // 0x14207b2ab: mov rax, rsi
    rax = v9772;

    // 0x14207b2e5: imul rdx, r14
    rdx = v9950;

    // 0x14207b2f9: imul r11, rdi
    r11 = v9989;

    // 0x14207b32a: imul r8, r14
    r8 = v10037;

    // 0x14207b34e: imul rcx, rdi
    rcx = v10076;

    // 0x14207b378: mov rax, qword ptr [rbp - 0x68]
    rax = v9241;

    // 0x14207b37c: imul rdx, rax
    rdx = v10115;

    // 0x14207b399: imul r11, rax
    r11 = v10185;

    // 0x14207b3a4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3718;

    // 0x14207b3d1: mov rax, qword ptr [rbp - 0x50]
    rax = v3720;

    // 0x14207b3e7: mov rax, qword ptr [rbp - 0x40]
    rax = v3680;

    // 0x14207b402: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3860;

    // 0x14207b43a: mov rax, qword ptr [rbp - 0x58]
    rax = v3838;

    // 0x14207b478: mov rax, qword ptr [rbp - 0xe8]
    rax = v3974;

    // 0x14207b495: imul rcx, r14
    rcx = v10529;

    // 0x14207b4b1: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4000;

    // 0x14207b4b8: mov rdx, r13
    rdx = v10586;

    // 0x14207b4be: mov rax, r13
    rax = v10586;

    // 0x14207b4cf: mov r8, rcx
    r8 = v10613;

    // 0x14207b4e1: add r8, rsi
    r8 = v10626;

    // 0x14207b4eb: mov rsi, r15
    rsi = v10649;

    // 0x14207b4f2: add rsi, r8
    rsi = v10641;

    // 0x14207b50f: mov r10, rsi
    r10 = v10662;

    // 0x14207b515: mov r14, rsi
    r14 = v10662;

    // 0x14207b518: add rsi, r9
    rsi = v10686;

    // 0x14207b51b: add r10, r10
    r10 = v10690;

    // 0x14207b51e: mov r9, rsi
    r9 = v10699;

    // 0x14207b521: sub rsi, r10
    rsi = v10699;

    // 0x14207b537: imul r11, qword ptr [rbp - 0x38]
    r11 = v10576;

    // 0x14207b56f: mov rdx, rbx
    rdx = v10679;

    // 0x14207b589: mov r13, qword ptr [rbp - 0x98]
    r13 = v8978;

    // 0x14207b5b4: mov r12, rdx
    r12 = v10836;

    // 0x14207b5e3: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2792;

    // 0x14207b5ea: xor rcx, rsi
    rcx = t112;

    // 0x14207b5ed: imul rcx, rsi
    rcx = t113;

    // 0x14207b5f1: mov rdx, rcx
    rdx = v11019;

    // 0x14207b5f4: shr rdx, 0x3c
    rdx = t114;

    // 0x14207b5f8: mov r8, rcx
    r8 = v11019;

    // 0x14207b5fb: mov rdi, rcx
    rdi = v11019;

    // 0x14207b5fe: mov cl, byte ptr [rbp - 0x80]
    rcx = t115;

    // 0x14207b601: shr r8, cl
    r8 = t116;

    // 0x14207b604: mov ecx, edx
    rcx = t117;

    // 0x14207b606: shr r8, cl
    r8 = t118;

    // 0x14207b609: imul r12, qword ptr [rbp - 0x68]
    r12 = v11000;

    // 0x14207b611: xor r8, rdi
    r8 = t119;

    // 0x14207b614: imul r8, rsi
    r8 = t120;

    // 0x14207b618: xor r8, qword ptr [rbp - 0x90]
    r8 = t121;

    // 0x14207b61f: mov r10, r8
    r10 = v11078;

    // 0x14207b633: mov r9, r13
    r9 = v10862;

    // 0x14207b636: mov r8, r13
    r8 = v10862;

    // 0x14207b640: mov rdx, r8
    rdx = v11111;

    // 0x14207b647: mov r13, qword ptr [rbp - 0x28]
    r13 = v3074;

    // 0x14207b654: mov rsi, r8
    rsi = v11111;

    // 0x14207b672: mov r8, r9
    r8 = v11100;

    // 0x14207b67c: mov rdx, r8
    rdx = v11185;

    // 0x14207b683: mov r14, r8
    r14 = v11185;

    // 0x14207b6b1: mov r8, r9
    r8 = v11100;

    // 0x14207b6b4: mov r11, r9
    r11 = v11100;

    // 0x14207b6be: mov rdx, r8
    rdx = v11258;

    // 0x14207b6c5: mov r9, r8
    r9 = v11258;

    // 0x14207b6f3: add rsi, r10
    rsi = t122;

    // 0x14207b6f6: imul rsi, qword ptr [rbp - 0xd8]
    rsi = t123;

    // 0x14207b701: mov rax, qword ptr [rbp - 0x20]
    rax = v2854;

    // 0x14207b718: sub r15, rsi
    r15 = t124;

    // 0x14207b71b: imul r15, rdx
    r15 = v11356;

    // 0x14207b722: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10166;

    // 0x14207b726: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v10193;

    // 0x14207b72d: mov rcx, qword ptr [rdx + rcx]
    rcx = t125;

    // 0x14207b743: mov r10, r11
    r10 = v11249;

    // 0x14207b746: mov rdi, r11
    rdi = v11249;

    // 0x14207b750: mov rdx, r10
    rdx = v11407;

    // 0x14207b757: mov r11, r10
    r11 = v11407;

    // 0x14207b76e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v10145;

    // 0x14207b795: mov r10, rdx
    r10 = v11497;

    // 0x14207b7a2: mov r9, rdi
    r9 = v11398;

    // 0x14207b7ac: mov rdx, r9
    rdx = v11512;

    // 0x14207b7b3: mov rdi, r9
    rdi = v11512;

    // 0x14207b7c6: mov r11, r10
    r11 = v11547;

    // 0x14207b7de: add r15, rsi
    r15 = t126;

    // 0x14207b7e1: mov rax, rdi
    rax = v11578;

    // 0x14207b7e4: sub rax, r15
    rax = t127;

    // 0x14207b7f1: add r8, rax
    r8 = t128;

    // 0x14207b7fe: mov r14, qword ptr [rbp - 0xb0]
    r14 = v4027;

    // 0x14207b805: mov r10, r14
    r10 = v11626;

    // 0x14207b808: xor r10, rdi
    r10 = t129;

    // 0x14207b80b: imul r10, rdi
    r10 = t130;

    // 0x14207b80f: mov rdx, r10
    rdx = v11637;

    // 0x14207b812: shr rdx, 0x3c
    rdx = t131;

    // 0x14207b81d: mov rsi, r10
    rsi = v11637;

    // 0x14207b822: shr rsi, cl
    rsi = t132;

    // 0x14207b825: mov ecx, edx
    rcx = t133;

    // 0x14207b827: shr rsi, cl
    rsi = t134;

    // 0x14207b82e: add r8, r15
    r8 = v11596;

    // 0x14207b831: mov r9, r8
    r9 = v11692;

    // 0x14207b834: xor rsi, r10
    rsi = t135;

    // 0x14207b837: imul rsi, rdi
    rsi = t136;

    // 0x14207b845: mov r10, r14
    r10 = v11626;

    // 0x14207b848: xor r10, rdi
    r10 = t137;

    // 0x14207b84b: imul r10, rdi
    r10 = t138;

    // 0x14207b84f: mov rdx, r10
    rdx = v11724;

    // 0x14207b852: shr rdx, 0x3c
    rdx = t139;

    // 0x14207b856: mov r11, r10
    r11 = v11724;

    // 0x14207b85b: shr r11, cl
    r11 = t140;

    // 0x14207b85e: mov ecx, edx
    rcx = t141;

    // 0x14207b860: shr r11, cl
    r11 = t142;

    // 0x14207b863: xor r11, r10
    r11 = t143;

    // 0x14207b866: imul r11, rdi
    r11 = t144;

    // 0x14207b86a: xor r11, rsi
    r11 = t145;

    // 0x14207b877: xor rdi, r11
    rdi = t146;

    // 0x14207b884: mov r11, r14
    r11 = v11626;

    // 0x14207b887: xor r11, r10
    r11 = t147;

    // 0x14207b88a: imul r11, r10
    r11 = t148;

    // 0x14207b88e: mov rdx, r11
    rdx = v11796;

    // 0x14207b891: shr rdx, 0x3c
    rdx = t149;

    // 0x14207b895: mov rbx, r11
    rbx = v11796;

    // 0x14207b89a: shr rbx, cl
    rbx = t150;

    // 0x14207b89d: mov ecx, edx
    rcx = t151;

    // 0x14207b89f: shr rbx, cl
    rbx = t152;

    // 0x14207b8a2: xor rbx, r11
    rbx = t153;

    // 0x14207b8a5: imul rbx, r10
    rbx = t154;

    // 0x14207b8a9: xor rbx, rsi
    rbx = t155;

    // 0x14207b8b6: xor rcx, rbx
    rcx = t156;

    // 0x14207b8bc: mov r10, qword ptr [rbp - 0x38]
    r10 = v8525;

    // 0x14207b8cd: sub r8, r9
    r8 = t157;

    // 0x14207b8e1: imul r8, rdx
    r8 = v11870;

    // 0x14207b8e5: or rcx, rdi
    rcx = t158;

    // 0x14207b8e8: sete bl
    rbx = t159;

    // 0x14207b8eb: and bl, r10b
    rbx = t160;

    // 0x14207b8f8: mov r10, r14
    r10 = v11626;

    // 0x14207b8fb: xor r10, rdi
    r10 = t161;

    // 0x14207b8fe: imul r10, rdi
    r10 = t162;

    // 0x14207b902: mov rdx, r10
    rdx = v11933;

    // 0x14207b905: shr rdx, 0x3c
    rdx = t163;

    // 0x14207b909: mov r11, r10
    r11 = v11933;

    // 0x14207b90e: shr r11, cl
    r11 = t164;

    // 0x14207b911: mov ecx, edx
    rcx = t165;

    // 0x14207b913: shr r11, cl
    r11 = t166;

    // 0x14207b916: xor r11, r10
    r11 = t167;

    // 0x14207b919: imul r11, rdi
    r11 = t168;

    // 0x14207b91d: xor r11, rsi
    r11 = t169;

    // 0x14207b932: sete dl
    rdx = t170;

    // 0x14207b935: movzx ecx, bl
    rcx = t171;

    // 0x14207b938: and edx, ecx
    rdx = t172;

    // 0x14207b93a: mov r15, rdx
    r15 = v12004;

    // 0x14207b94b: mov rcx, r14
    rcx = v11626;

    // 0x14207b94e: xor rcx, rdi
    rcx = t173;

    // 0x14207b951: imul rcx, rdi
    rcx = t174;

    // 0x14207b955: mov rdx, rcx
    rdx = v12035;

    // 0x14207b958: shr rdx, 0x3c
    rdx = t175;

    // 0x14207b95c: mov r10, rcx
    r10 = v12035;

    // 0x14207b95f: mov r11, rcx
    r11 = v12035;

    // 0x14207b964: shr r10, cl
    r10 = t176;

    // 0x14207b967: mov ecx, edx
    rcx = t177;

    // 0x14207b969: shr r10, cl
    r10 = t178;

    // 0x14207b96c: xor r10, r11
    r10 = t179;

    // 0x14207b96f: imul r10, rdi
    r10 = t180;

    // 0x14207b973: xor r10, rsi
    r10 = t181;

    // 0x14207b976: sub r10, r9
    r10 = t182;

    // 0x14207b979: sub r10, r8
    r10 = t183;

    // 0x14207b97c: mov r9, r8
    r9 = v11902;

    // 0x14207b990: add r12, r10
    r12 = t184;

    // 0x14207b99d: mov r8, qword ptr [rbp - 0x18]
    r8 = v3718;

    // 0x14207b9a1: mov r10, r8
    r10 = v12130;

    // 0x14207b9ab: mov rdx, r10
    rdx = v12141;

    // 0x14207b9bd: mov r11, r10
    r11 = v12141;

    // 0x14207b9d7: mov r14, r8
    r14 = v12130;

    // 0x14207b9e1: mov rdx, r14
    rdx = v12209;

    // 0x14207b9e8: mov r10, r14
    r10 = v12209;

    // 0x14207ba0d: mov rbx, r8
    rbx = v12130;

    // 0x14207ba17: mov rdx, rbx
    rdx = v12275;

    // 0x14207ba1e: mov r14, rbx
    r14 = v12275;

    // 0x14207ba4f: imul r12, r15
    r12 = t185;

    // 0x14207ba5d: mov rax, qword ptr [rbp - 0x68]
    rax = v9241;

    // 0x14207ba63: lea r14, [r9 + r12]
    r14 = t186;

    // 0x14207ba67: mov r9, qword ptr [rbp - 0xf8]
    r9 = v11700;

    // 0x14207ba6e: add r14, r9
    r14 = t187;

    // 0x14207ba7b: sub r15, r14
    r15 = t188;

    // 0x14207ba85: imul r15, rdi
    r15 = v12384;

    // 0x14207ba99: mov r10, r8
    r10 = v12130;

    // 0x14207baa3: mov rdx, r10
    rdx = v12429;

    // 0x14207baaa: mov r12, r10
    r12 = v12429;

    // 0x14207badd: mov r10, rdx
    r10 = v12503;

    // 0x14207bb03: mov rdi, r8
    rdi = v12130;

    // 0x14207bb17: mov rdx, rdi
    rdx = v12579;

    // 0x14207bb1e: mov r8, rdi
    r8 = v12579;

    // 0x14207bb3c: mov rax, r8
    rax = v12623;

    // 0x14207bb3f: sub rax, r9
    rax = t189;

    // 0x14207bb42: sub rax, qword ptr [rbp - 0x108]
    rax = t190;

    // 0x14207bb49: sub rax, qword ptr [rbp - 0x110]
    rax = t191;

    // 0x14207bb50: sub rax, r15
    rax = t192;

    // 0x14207bb5d: add rcx, rax
    rcx = t193;

    // 0x14207bb60: add r14, qword ptr [rbp - 0xe0]
    r14 = t194;

    // 0x14207bb67: add r14, r15
    r14 = t195;

    // 0x14207bb74: add rax, r14
    rax = t196;

    // 0x14207bb77: mov r14, r10
    r14 = v12510;

    // 0x14207bb82: add rax, rcx
    rax = v12703;

    // 0x14207bbab: imul r9, qword ptr [rbp - 0x148]
    r9 = t197;

    // 0x14207bbb3: add r9, rax
    r9 = t198;

    // 0x14207bbb6: mov rax, qword ptr [rbp - 0x140]
    rax = v3493;

    // 0x14207bbbd: mov r15, qword ptr [rbp - 0x10]
    r15 = v11379;

    // 0x14207bbc1: lea rcx, [rax + r15]
    rcx = t199;

    // 0x14207bbc5: mov rbx, qword ptr [rbp - 0x90]
    rbx = v11336;

    // 0x14207bbcc: imul rcx, rbx
    rcx = v12785;

    // 0x14207bbd0: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3578;

    // 0x14207bbd7: sub r10, rcx
    r10 = t200;

    // 0x14207bbda: mov r8, qword ptr [rbp - 0x70]
    r8 = v11547;

    // 0x14207bbde: mov rdx, r8
    rdx = v12803;

    // 0x14207bbf2: add rax, qword ptr [rbp - 0x30]
    rax = t201;

    // 0x14207bbf6: add rsi, rax
    rsi = t202;

    // 0x14207bbf9: sub rsi, rcx
    rsi = t203;

    // 0x14207bbfc: sub rsi, rdx
    rsi = v12836;

    // 0x14207bc09: add rdi, rsi
    rdi = t204;

    // 0x14207bc19: add rsi, rax
    rsi = t205;

    // 0x14207bc1c: add r9, rcx
    r9 = t206;

    // 0x14207bc1f: sub rsi, rcx
    rsi = t207;

    // 0x14207bc22: mov rax, qword ptr [rbp - 0x80]
    rax = v12004;

    // 0x14207bc26: or rax, qword ptr [rbp - 0x88]
    rax = t208;

    // 0x14207bc31: imul rdi, rax
    rdi = t209;

    // 0x14207bc35: sub rsi, rdx
    rsi = v12887;

    // 0x14207bc38: add rdx, rdi
    rdx = v12915;

    // 0x14207bc3b: sub rsi, rdi
    rsi = t210;

    // 0x14207bc48: add rdi, rsi
    rdi = t211;

    // 0x14207bc4b: add r9, rdx
    r9 = t212;

    // 0x14207bc4e: mov rax, r10
    rax = v12795;

    // 0x14207bc51: sub rax, rdx
    rax = t213;

    // 0x14207bc54: mov r11, qword ptr [rbp - 0x20]
    r11 = v12392;

    // 0x14207bc58: imul rdi, r11
    rdi = v12945;

    // 0x14207bc5c: add r9, rdi
    r9 = t214;

    // 0x14207bc5f: sub rax, rdi
    rax = t215;

    // 0x14207bc66: add rax, r9
    rax = v12977;

    // 0x14207bc7d: or r13, qword ptr [rbp - 0xa0]
    r13 = v2824;

    // 0x14207bc84: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3948;

    // 0x14207bc8b: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4014;

    // 0x14207bc92: sub rcx, rdx
    rcx = t216;

    // 0x14207bc95: mov r14, r13
    r14 = v13029;

    // 0x14207bc98: mov r10, r8
    r10 = v12803;

    // 0x14207bc9b: or r14, r8
    r14 = v12803;

    // 0x14207bc9e: mov rdi, r14
    rdi = v13052;

    // 0x14207bcac: add rdx, rdi
    rdx = v13038;

    // 0x14207bcaf: sub r15, rdx
    r15 = t217;

    // 0x14207bcb2: mov rsi, qword ptr [rbp - 0x18]
    rsi = v12897;

    // 0x14207bcb6: imul r15, rsi
    r15 = t218;

    // 0x14207bcba: add rdi, r15
    rdi = v13094;

    // 0x14207bcbd: sub rcx, rdi
    rcx = t219;

    // 0x14207bcc0: mov rax, qword ptr [rbp - 0x130]
    rax = v3961;

    // 0x14207bcc7: mov rdi, rax
    rdi = v13114;

    // 0x14207bcca: sub rdi, rdx
    rdi = t220;

    // 0x14207bccd: sub rdi, r15
    rdi = t221;

    // 0x14207bcd0: add r15, rdx
    r15 = t222;

    // 0x14207bcd3: imul rdi, r11
    rdi = v13126;

    // 0x14207bcd7: sub rcx, rdi
    rcx = t223;

    // 0x14207bcda: add r15, rdi
    r15 = t224;

    // 0x14207bcdd: mov rdx, qword ptr [rbp - 0x38]
    rdx = v12510;

    // 0x14207bce5: add r15, rcx
    r15 = v13154;

    // 0x14207bcec: mov rdi, rax
    rdi = v13114;

    // 0x14207bcef: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4000;

    // 0x14207bcf6: sub rdi, r8
    rdi = v13187;

    // 0x14207bcf9: mov r9, rbx
    r9 = v12787;

    // 0x14207bcff: mov rbx, r11
    rbx = v12971;

    // 0x14207bd02: or r9, rdx
    r9 = v13201;

    // 0x14207bd05: or r9, rsi
    r9 = t225;

    // 0x14207bd08: mov r15, rsi
    r15 = v13092;

    // 0x14207bd0b: or r9, r10
    r9 = v13217;

    // 0x14207bd0e: imul r9, rdi
    r9 = t226;

    // 0x14207bd1c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3074;

    // 0x14207bd30: mov r10, qword ptr [rbp - 0x138]
    r10 = v3987;

    // 0x14207bd37: sub r10, rax
    r10 = t227;

    // 0x14207bd3a: mov rdi, r14
    rdi = v13052;

    // 0x14207bd41: add rax, rdi
    rax = v13114;

    // 0x14207bd44: mov r14, qword ptr [rbp - 0x30]
    r14 = v2794;

    // 0x14207bd48: sub r14, rax
    r14 = t228;

    // 0x14207bd4b: add r11, r14
    r11 = t229;

    // 0x14207bd4e: imul r11, r15
    r11 = t230;

    // 0x14207bd5f: sub r14, rax
    r14 = t231;

    // 0x14207bd62: sub r14, r11
    r14 = t232;

    // 0x14207bd6f: add r15, r14
    r15 = t233;

    // 0x14207bd72: add rdi, r11
    rdi = v13300;

    // 0x14207bd75: sub r10, rdi
    r10 = t234;

    // 0x14207bd78: add r11, rax
    r11 = t235;

    // 0x14207bd7b: imul r15, rbx
    r15 = v13331;

    // 0x14207bd7f: sub r10, r15
    r10 = t236;

    // 0x14207bd82: add r11, r15
    r11 = t237;

    // 0x14207bd89: add r11, r10
    r11 = v13375;

    // 0x14207bd8c: add r9, r8
    r9 = v13233;

    // 0x14207bd8f: mov rbx, r8
    rbx = v13189;

    // 0x14207bd9a: mov r8, qword ptr [rbp - 0x100]
    r8 = v12549;

    // 0x14207bda9: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3720;

    // 0x14207bdc0: mov rax, qword ptr [rbp - 0x40]
    rax = v3680;

    // 0x14207bde1: mov r12, qword ptr [rbp - 0x60]
    r12 = v3860;

    // 0x14207be0e: mov rax, qword ptr [rbp - 0xd0]
    rax = v2673;

    // 0x14207be15: mov rcx, qword ptr [rbp - 0x68]
    rcx = v12728;

    // 0x14207be1c: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v12997;

    // 0x14207be27: mov rcx, qword ptr [rbp - 0x10]
    rcx = v13168;

    // 0x14207be3d: mov rax, qword ptr [rbp - 0x58]
    rax = v3838;

    // 0x14207be57: mov rcx, r8
    rcx = v13496;

    // 0x14207be6e: add r10, qword ptr [rbp - 0x118]
    r10 = t238;

    // 0x14207be87: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3405;

    // 0x14207be8e: imul r10, rdi
    r10 = t239;

    // 0x14207be9c: imul r8, rdi
    r8 = t240;

    // 0x14207beaa: imul r11, rdi
    r11 = t241;

    // 0x14207beae: imul rdi, rcx
    rdi = t242;

    // 0x14207bec0: imul r12, rdi
    r12 = t243;

    // 0x14207bec4: add r12, r15
    r12 = t244;

    // 0x14207becb: imul rdi, r14
    rdi = t245;

    // 0x14207becf: add rdi, rcx
    rdi = t246;

    // 0x14207bed2: mov rax, qword ptr [rbp - 0x98]
    rax = v8978;

    // 0x14207bed9: add rax, rdi
    rax = t247;

    // 0x14207bedc: add rbx, rdi
    rbx = v13770;

    // 0x14207bedf: mov rcx, qword ptr [rbp - 0x120]
    rcx = v9782;

    // 0x14207bee6: add rcx, rdi
    rcx = t248;

    // 0x14207bee9: add rdi, qword ptr [rbp - 0x78]
    rdi = t249;

    // 0x14207beed: mov rsi, qword ptr [rbp - 0x90]
    rsi = v11336;

    // 0x14207bef4: imul rax, rsi
    rax = v13780;

    // 0x14207bef8: add r12, rax
    r12 = t250;

    // 0x14207befb: sub rbx, rax
    rbx = t251;

    // 0x14207befe: sub rcx, rax
    rcx = t252;

    // 0x14207bf01: sub rdi, rax
    rdi = t253;

    // 0x14207bf04: mov rax, qword ptr [rbp - 0xa8]
    rax = v11578;

    // 0x14207bf0b: sub rax, r10
    rax = t254;

    // 0x14207bf18: add r15, rax
    r15 = t255;

    // 0x14207bf25: add r14, r11
    r14 = t256;

    // 0x14207bf28: imul r14, rsi
    r14 = v13874;

    // 0x14207bf30: mov rsi, qword ptr [rbp - 0x20]
    rsi = v12392;

    // 0x14207bf34: or r13, rsi
    r13 = v13897;

    // 0x14207bf37: mov r9, qword ptr [rbp - 0x38]
    r9 = v12510;

    // 0x14207bf3b: or r13, r9
    r13 = v13899;

    // 0x14207bf3e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v12897;

    // 0x14207bf42: or r13, rdx
    r13 = t257;

    // 0x14207bf45: mov rax, qword ptr [rbp - 0x70]
    rax = v11547;

    // 0x14207bf49: or r13, rax
    r13 = v13917;

    // 0x14207bf50: sub r11, r14
    r11 = t258;

    // 0x14207bf5d: add r14, r11
    r14 = t259;

    // 0x14207bf68: sub rcx, rax
    rcx = v13836;

    // 0x14207bf6b: imul rcx, rdx
    rcx = t260;

    // 0x14207bf6f: sub rdi, rax
    rdi = v13844;

    // 0x14207bf72: add rax, rcx
    rax = v13971;

    // 0x14207bf75: sub rdi, rcx
    rdi = t261;

    // 0x14207bf78: add r12, rax
    r12 = t262;

    // 0x14207bf7b: sub rbx, rax
    rbx = t263;

    // 0x14207bf7e: imul rdi, rsi
    rdi = v13991;

    // 0x14207bf82: add r12, rdi
    r12 = t264;

    // 0x14207bf85: sub rbx, rdi
    rbx = t265;

    // 0x14207bf8c: add rbx, r12
    rbx = v14019;

    // 0x14207bf8f: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x14207bfa8: mov r9, qword ptr [rbp - 0x28]
    r9 = v3074;

    // 0x14207bfaf: mov rdx, qword ptr [rbp - 0x158]
    rdx = v4040;

    // 0x14207bfb6: sub rdx, rax
    rdx = t266;

    // 0x14207bfc3: add rdx, rdi
    rdx = t267;

    // 0x14207bfc6: imul r13, rdx
    r13 = t268;

    // 0x14207bfd7: add r13, rbx
    r13 = t269;

    // 0x14207bfe2: mov rdx, qword ptr [rbp - 0x160]
    rdx = v4053;

    // 0x14207bfe9: sub rdx, rax
    rdx = t270;

    // 0x14207bfec: add rdx, rdi
    rdx = t271;

    // 0x14207bfef: mov r13, qword ptr [rbp - 0xa0]
    r13 = v13052;

    // 0x14207c007: add rax, r13
    rax = v14064;

    // 0x14207c01a: imul rdi, qword ptr [rbp - 0x18]
    rdi = t272;

    // 0x14207c02c: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2794;

    // 0x14207c036: sub rsi, rdi
    rsi = t273;

    // 0x14207c043: add rax, rsi
    rax = t274;

    // 0x14207c046: mov rcx, rdx
    rcx = v14134;

    // 0x14207c049: sub rcx, rdi
    rcx = t275;

    // 0x14207c04c: mov rdx, r13
    rdx = v14144;

    // 0x14207c04f: sub rcx, r13
    rcx = v14234;

    // 0x14207c052: add rdx, rbx
    rdx = v14097;

    // 0x14207c055: add rdx, rdi
    rdx = t276;

    // 0x14207c058: mov rsi, qword ptr [rbp - 0x20]
    rsi = v12392;

    // 0x14207c05c: imul rax, rsi
    rax = v14224;

    // 0x14207c060: sub rcx, rax
    rcx = t277;

    // 0x14207c063: add rdx, rax
    rdx = t278;

    // 0x14207c066: mov rdi, qword ptr [rbp - 0x38]
    rdi = v12510;

    // 0x14207c06e: add rdx, rcx
    rdx = v14282;

    // 0x14207c079: mov rax, qword ptr [rbp - 0xb0]
    rax = v12623;

    // 0x14207c080: sub rax, r10
    rax = t279;

    // 0x14207c083: sub rax, r15
    rax = v14317;

    // 0x14207c086: mov rcx, rax
    rcx = v14325;

    // 0x14207c093: add rax, rcx
    rax = t280;

    // 0x14207c096: add r10, qword ptr [rbp - 0xe0]
    r10 = t281;

    // 0x14207c09d: add r10, r15
    r10 = v14345;

    // 0x14207c0aa: add rcx, r10
    rcx = t282;

    // 0x14207c0b1: add rcx, rax
    rcx = v14363;

    // 0x14207c0bc: sub r11, r14
    r11 = v13937;

    // 0x14207c0c9: add rcx, r11
    rcx = t283;

    // 0x14207c0cc: imul rcx, qword ptr [rbp - 0x88]
    rcx = v14404;

    // 0x14207c0d4: sub r11, rcx
    r11 = t284;

    // 0x14207c0e1: add rax, r11
    rax = t285;

    // 0x14207c0e4: imul rax, qword ptr [rbp - 0x80]
    rax = t286;

    // 0x14207c0e9: sub r11, rax
    r11 = t287;

    // 0x14207c0f6: add rdx, r11
    rdx = t288;

    // 0x14207c0f9: imul rdx, rsi
    rdx = v14448;

    // 0x14207c0fd: sub r11, rdx
    r11 = t289;

    // 0x14207c10a: add rsi, r11
    rsi = t290;

    // 0x14207c111: add r8, qword ptr [rbp - 0xe8]
    r8 = t291;

    // 0x14207c118: add r8, qword ptr [rbp - 0x10]
    r8 = t292;

    // 0x14207c11c: add r8, r14
    r8 = v14490;

    // 0x14207c11f: add r8, rcx
    r8 = t293;

    // 0x14207c122: add r8, rax
    r8 = t294;

    // 0x14207c125: add r8, rdx
    r8 = t295;

    // 0x14207c128: add r8, rsi
    r8 = v14522;

    // 0x14207c135: add rax, r8
    rax = t296;

    // 0x14207c138: add rax, qword ptr [rbp - 0x68]
    rax = t297;

    // 0x14207c143: pop rbp
    rbp = v2057;

    // 0x14048a8f9: mov rsp, r12
    rsp = v14047;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13607;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13620;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v13395;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13387;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14039;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v14105;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14296;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048a909: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t298;
    *(uint8_t*)0x7fff001fee4e = t299;
    *(uint8_t*)0x7fff001fee4d = t300;
    *(uint8_t*)0x7fff001fee4c = t301;
    *(uint8_t*)0x7fff001fee4b = t302;
    *(uint8_t*)0x7fff001fee4a = t303;
    *(uint8_t*)0x7fff001fee49 = t304;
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
    *(uint8_t*)0x7fff001fee77 = t305;
    *(uint8_t*)0x7fff001fee76 = t306;
    *(uint8_t*)0x7fff001fee75 = t307;
    *(uint8_t*)0x7fff001fee74 = t308;
    *(uint8_t*)0x7fff001fee73 = t309;
    *(uint8_t*)0x7fff001fee72 = t310;
    *(uint8_t*)0x7fff001fee71 = t311;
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
    *(uint8_t*)0x7fff001fee97 = t312;
    *(uint8_t*)0x7fff001fee96 = t313;
    *(uint8_t*)0x7fff001fee95 = t314;
    *(uint8_t*)0x7fff001fee94 = t315;
    *(uint8_t*)0x7fff001fee93 = t316;
    *(uint8_t*)0x7fff001fee92 = t317;
    *(uint8_t*)0x7fff001fee91 = t318;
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
    *(uint8_t*)0x7fff001feecf = t319;
    *(uint8_t*)0x7fff001feece = t320;
    *(uint8_t*)0x7fff001feecd = t321;
    *(uint8_t*)0x7fff001feecc = t322;
    *(uint8_t*)0x7fff001feecb = t323;
    *(uint8_t*)0x7fff001feeca = t324;
    *(uint8_t*)0x7fff001feec9 = t325;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t326;
    *(uint8_t*)0x7fff001fee26 = t327;
    *(uint8_t*)0x7fff001fee25 = t328;
    *(uint8_t*)0x7fff001fee24 = t329;
    *(uint8_t*)0x7fff001fee23 = t330;
    *(uint8_t*)0x7fff001fee22 = t331;
    *(uint8_t*)0x7fff001fee21 = t332;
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
    *(uint8_t*)0x7fff001fef2f = t333;
    *(uint8_t*)0x7fff001fef2e = t334;
    *(uint8_t*)0x7fff001fef2d = t335;
    *(uint8_t*)0x7fff001fef2c = t336;
    *(uint8_t*)0x7fff001fef2b = t337;
    *(uint8_t*)0x7fff001fef2a = t338;
    *(uint8_t*)0x7fff001fef29 = t339;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t340;
    *(uint8_t*)0x7fff001fef3e = t341;
    *(uint8_t*)0x7fff001fef3d = t342;
    *(uint8_t*)0x7fff001fef3c = t343;
    *(uint8_t*)0x7fff001fef3b = t344;
    *(uint8_t*)0x7fff001fef3a = t345;
    *(uint8_t*)0x7fff001fef39 = t346;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t347;
    *(uint8_t*)0x7fff001fef46 = t348;
    *(uint8_t*)0x7fff001fef45 = t349;
    *(uint8_t*)0x7fff001fef44 = t350;
    *(uint8_t*)0x7fff001fef43 = t351;
    *(uint8_t*)0x7fff001fef42 = t352;
    *(uint8_t*)0x7fff001fef41 = t353;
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
    *(uint8_t*)0x7fff001fef67 = t354;
    *(uint8_t*)0x7fff001fef66 = t355;
    *(uint8_t*)0x7fff001fef65 = t356;
    *(uint8_t*)0x7fff001fef64 = t357;
    *(uint8_t*)0x7fff001fef63 = t358;
    *(uint8_t*)0x7fff001fef62 = t359;
    *(uint8_t*)0x7fff001fef61 = t360;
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
    *(uint8_t*)0x7fff001fef97 = t361;
    *(uint8_t*)0x7fff001fef96 = t362;
    *(uint8_t*)0x7fff001fef95 = t363;
    *(uint8_t*)0x7fff001fef94 = t364;
    *(uint8_t*)0x7fff001fef93 = t365;
    *(uint8_t*)0x7fff001fef92 = t366;
    *(uint8_t*)0x7fff001fef91 = t367;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t368;
    *(uint8_t*)0x7fff001fef9e = t369;
    *(uint8_t*)0x7fff001fef9d = t370;
    *(uint8_t*)0x7fff001fef9c = t371;
    *(uint8_t*)0x7fff001fef9b = t372;
    *(uint8_t*)0x7fff001fef9a = t373;
    *(uint8_t*)0x7fff001fef99 = t374;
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
    *(uint8_t*)0x7fff001fefb7 = t375;
    *(uint8_t*)0x7fff001fefb6 = t376;
    *(uint8_t*)0x7fff001fefb5 = t377;
    *(uint8_t*)0x7fff001fefb4 = t378;
    *(uint8_t*)0x7fff001fefb3 = t379;
    *(uint8_t*)0x7fff001fefb2 = t380;
    *(uint8_t*)0x7fff001fefb1 = t381;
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

    // 0x14049cfd6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1415f9b80: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1415f9b91: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142079dc0: push rbp
    *(uint8_t*)0x7fff001fee37 = t354;
    *(uint8_t*)0x7fff001fee36 = t355;
    *(uint8_t*)0x7fff001fee35 = t356;
    *(uint8_t*)0x7fff001fee34 = t357;
    *(uint8_t*)0x7fff001fee33 = t358;
    *(uint8_t*)0x7fff001fee32 = t359;
    *(uint8_t*)0x7fff001fee31 = t360;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142079df9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x948c2cb26d81ff5f;

    // 0x142079dff: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v2824;

    // 0x142079e12: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x948c2cb26d81ff60;

    // 0x142079e18: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2854;

    // 0x142079e26: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2869;

    // 0x142079e41: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xf0;
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x142079e48: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2929;

    // 0x142079ee1: mov ecx, edx
    *(bytes<0>*)<sym> = t382;

    // 0x142079f10: mov ecx, edx
    *(bytes<0>*)<sym> = t383;

    // 0x142079f30: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t384;
    *(uint8_t*)0x7fff001fedae = t385;
    *(uint8_t*)0x7fff001fedad = t386;
    *(uint8_t*)0x7fff001fedac = t387;
    *(uint8_t*)0x7fff001fedab = t388;
    *(uint8_t*)0x7fff001fedaa = t389;
    *(uint8_t*)0x7fff001feda9 = t390;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x142079f52: mov ecx, edx
    *(bytes<0>*)<sym> = t391;

    // 0x142079f6e: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t392;
    *(uint8_t*)0x7fff001feda6 = t393;
    *(uint8_t*)0x7fff001feda5 = t394;
    *(uint8_t*)0x7fff001feda4 = t395;
    *(uint8_t*)0x7fff001feda3 = t396;
    *(uint8_t*)0x7fff001feda2 = t397;
    *(uint8_t*)0x7fff001feda1 = t398;
    *(uint64_t*)0x7fff001feda0 = v3182;

    // 0x142079fae: mov ecx, edx
    *(bytes<0>*)<sym> = t399;

    // 0x142079fc7: cmp r10, rcx
    *(bytes<0>*)<sym> = t400;

    // 0x142079fd2: and ecx, eax
    *(bytes<0>*)<sym> = t401;

    // 0x142079fd4: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t402;
    *(uint8_t*)0x7fff001fed5e = t403;
    *(uint8_t*)0x7fff001fed5d = t404;
    *(uint8_t*)0x7fff001fed5c = t405;
    *(uint8_t*)0x7fff001fed5b = t406;
    *(uint8_t*)0x7fff001fed5a = t407;
    *(uint8_t*)0x7fff001fed59 = t408;
    *(uint64_t*)0x7fff001fed58 = v3405;

    // 0x142079ff0: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x1;
    *(uint8_t*)0x7fff001fece2 = 0xac;
    *(uint8_t*)0x7fff001fece1 = 0x79;
    *(uint64_t*)0x7fff001fece0 = v3447;

    // 0x142079ffb: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t409;
    *(uint8_t*)0x7fff001fecee = t410;
    *(uint8_t*)0x7fff001feced = t411;
    *(uint8_t*)0x7fff001fecec = t412;
    *(uint8_t*)0x7fff001feceb = t413;
    *(uint8_t*)0x7fff001fecea = t414;
    *(uint8_t*)0x7fff001fece9 = t415;
    *(uint64_t*)0x7fff001fece8 = v3462;

    // 0x14207a02a: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t416;
    *(uint8_t*)0x7fff001fecf6 = t417;
    *(uint8_t*)0x7fff001fecf5 = t418;
    *(uint8_t*)0x7fff001fecf4 = t419;
    *(uint8_t*)0x7fff001fecf3 = t420;
    *(uint8_t*)0x7fff001fecf2 = t421;
    *(uint8_t*)0x7fff001fecf1 = t422;
    *(uint64_t*)0x7fff001fecf0 = v3493;

    // 0x14207a041: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0xdc;
    *(uint8_t*)0x7fff001fee0e = 0x6e;
    *(uint8_t*)0x7fff001fee0d = 0xf6;
    *(uint8_t*)0x7fff001fee0c = 0x5e;
    *(uint8_t*)0x7fff001fee0b = 0x9e;
    *(uint8_t*)0x7fff001fee0a = 0x6b;
    *(uint8_t*)0x7fff001fee09 = 0x5f;
    *(uint64_t*)0x7fff001fee08 = v3074;

    // 0x14207a06d: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t423;
    *(uint8_t*)0x7fff001fed7e = t424;
    *(uint8_t*)0x7fff001fed7d = t425;
    *(uint8_t*)0x7fff001fed7c = t426;
    *(uint8_t*)0x7fff001fed7b = t427;
    *(uint8_t*)0x7fff001fed7a = t428;
    *(uint8_t*)0x7fff001fed79 = t429;
    *(uint64_t*)0x7fff001fed78 = v3578;

    // 0x14207a086: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint8_t*)0x7fff001fede8 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x400;

    // 0x14207a0b5: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x60;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3680;

    // 0x14207a0bc: mov dword ptr [rbp - 0x44], ecx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x60;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x600000;

    // 0x14207a0c9: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0xc0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3720;

    // 0x14207a0d7: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14207a0de: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x51ab5b;

    // 0x14207a102: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3718;

    // 0x14207a110: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3838;

    // 0x14207a11b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3860;

    // 0x14207a136: mov dword ptr [rbp - 4], ebx
    *(uint8_t*)0x7fff001fee2f = 0x9e;
    *(uint8_t*)0x7fff001fee2e = 0x6a;
    *(uint8_t*)0x7fff001fee2d = 0xb5;
    *(uint8_t*)0x7fff001fee2c = 0x89;
    *(uint32_t*)0x7fff001fee2c = 0x9e6ab589;

    // 0x14207a13e: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x800000;

    // 0x14207a148: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x26;
    *(uint8_t*)0x7fff001fed56 = 0x66;
    *(uint8_t*)0x7fff001fed55 = 0x9e;
    *(uint8_t*)0x7fff001fed54 = 0x89;
    *(uint8_t*)0x7fff001fed53 = 0x97;
    *(uint8_t*)0x7fff001fed52 = 0x5f;
    *(uint8_t*)0x7fff001fed51 = 0xd7;
    *(uint64_t*)0x7fff001fed50 = v3935;

    // 0x14207a154: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t430;
    *(uint8_t*)0x7fff001fed0e = t431;
    *(uint8_t*)0x7fff001fed0d = t432;
    *(uint8_t*)0x7fff001fed0c = t433;
    *(uint8_t*)0x7fff001fed0b = t434;
    *(uint8_t*)0x7fff001fed0a = t435;
    *(uint8_t*)0x7fff001fed09 = t436;
    *(uint64_t*)0x7fff001fed08 = v3948;

    // 0x14207a163: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t437;
    *(uint8_t*)0x7fff001fed06 = t438;
    *(uint8_t*)0x7fff001fed05 = t439;
    *(uint8_t*)0x7fff001fed04 = t440;
    *(uint8_t*)0x7fff001fed03 = t441;
    *(uint8_t*)0x7fff001fed02 = t442;
    *(uint8_t*)0x7fff001fed01 = t443;
    *(uint64_t*)0x7fff001fed00 = v3961;

    // 0x14207a172: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3974;

    // 0x14207a181: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t444;
    *(uint8_t*)0x7fff001fecfe = t445;
    *(uint8_t*)0x7fff001fecfd = t446;
    *(uint8_t*)0x7fff001fecfc = t447;
    *(uint8_t*)0x7fff001fecfb = t448;
    *(uint8_t*)0x7fff001fecfa = t449;
    *(uint8_t*)0x7fff001fecf9 = t450;
    *(uint64_t*)0x7fff001fecf8 = v3987;

    // 0x14207a190: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4000;

    // 0x14207a197: mov r10d, dword ptr [r12 + 0x100]
    *(bytes<0>*)<sym> = t451;

    // 0x14207a19f: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t452;
    *(uint8_t*)0x7fff001fed76 = t453;
    *(uint8_t*)0x7fff001fed75 = t454;
    *(uint8_t*)0x7fff001fed74 = t455;
    *(uint8_t*)0x7fff001fed73 = t351;
    *(uint8_t*)0x7fff001fed72 = t352;
    *(uint8_t*)0x7fff001fed71 = t353;
    *(uint64_t*)0x7fff001fed70 = v4014;

    // 0x14207a1ae: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t456;
    *(uint8_t*)0x7fff001fed86 = t457;
    *(uint8_t*)0x7fff001fed85 = t458;
    *(uint8_t*)0x7fff001fed84 = t459;
    *(uint8_t*)0x7fff001fed83 = t460;
    *(uint8_t*)0x7fff001fed82 = t461;
    *(uint8_t*)0x7fff001fed81 = t462;
    *(uint64_t*)0x7fff001fed80 = v4027;

    // 0x14207a1bd: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = t463;
    *(uint8_t*)0x7fff001fecde = t464;
    *(uint8_t*)0x7fff001fecdd = t465;
    *(uint8_t*)0x7fff001fecdc = t466;
    *(uint8_t*)0x7fff001fecdb = t467;
    *(uint8_t*)0x7fff001fecda = t468;
    *(uint8_t*)0x7fff001fecd9 = t469;
    *(uint64_t*)0x7fff001fecd8 = v4040;

    // 0x14207a1cc: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = t470;
    *(uint8_t*)0x7fff001fecd6 = t471;
    *(uint8_t*)0x7fff001fecd5 = t472;
    *(uint8_t*)0x7fff001fecd4 = t473;
    *(uint8_t*)0x7fff001fecd3 = t474;
    *(uint8_t*)0x7fff001fecd2 = t475;
    *(uint8_t*)0x7fff001fecd1 = t476;
    *(uint64_t*)0x7fff001fecd0 = v4053;

    // 0x14207a1e1: mov qword ptr [r10 + r8], r9
    *(uint64_t*)0x7fff001fed40 = v3065;

    // 0x14207a1ec: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x800000;

    // 0x14207a207: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0xffc1f8ee;

    // 0x14207a22d: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x14207a2a1: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0xfffff800;

    // 0x14207a2a8: cmp ecx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x67ddcf;

    // 0x14207a2c1: mov qword ptr [rcx + rdx], r11
    *(uint64_t*)0x7fff001fed40 = v4190;

    // 0x14207a2ed: cmp edx, esi
    *(bytes<0>*)<sym> = 0xffc00000;

    // 0x14207a2f9: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0xc00000;

    // 0x14207a30c: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x37db84;

    // 0x14207a399: cmp eax, 0xe7bb51
    *(bytes<0>*)<sym> = 0x400;

    // 0x14207a3a1: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4716;

    // 0x14207a3b2: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14207a3bd: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x14207a3d5: mov dword ptr [rbp - 0x98], eax
    *(uint32_t*)0x7fff001fed98 = 0x8293a5;

    // 0x14207a40e: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x1;

    // 0x14207a426: test eax, 0xff0001
    *(bytes<0>*)<sym> = 0x7d0000;

    // 0x14207a434: cmp esi, edx
    *(bytes<0>*)<sym> = 0xff7d0000;

    // 0x14207a443: mov qword ptr [rcx + r13], r9
    *(uint64_t*)0x7fff001fed40 = v4569;

    // 0x14207a459: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x10000;

    // 0x14207a481: mov qword ptr [rax + r15], rdi
    *(uint64_t*)0x7fff001fed40 = v5025;

    // 0x14207a4d4: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0x600000;

    // 0x14207a4f4: cmp r11d, 0xe293a5
    *(bytes<0>*)<sym> = 0xff600000;

    // 0x14207a502: cmp r13d, r11d
    *(bytes<0>*)<sym> = 0x400000;

    // 0x14207a514: test ebx, 0xffffff
    *(bytes<0>*)<sym> = 0x400000;

    // 0x14207a5ba: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0xfffff800;

    // 0x14207a5c0: cmp ecx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0xa09fa9;

    // 0x14207a5d7: mov qword ptr [rdi + r15], r8
    *(uint64_t*)0x7fff001fed40 = v5324;

    // 0x14207a606: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xff400000;

    // 0x14207a613: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x400000;

    // 0x14207a62b: cmp ecx, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = 0x7462c6;

    // 0x14207a6b3: cmp ebx, 0xc6fc68
    *(bytes<0>*)<sym> = 0x400;

    // 0x14207a6bf: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0xfffff800;

    // 0x14207a701: cmp ebx, 0xde2f5b
    *(bytes<0>*)<sym> = 0xff600000;

    // 0x14207a712: test r12d, 0xffffff
    *(bytes<0>*)<sym> = 0x600000;

    // 0x14207a72a: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x800000;

    // 0x14207a739: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x800000;

    // 0x14207a7d6: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x400;

    // 0x14207a7de: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0xfffff800;

    // 0x14207a7ef: mov qword ptr [r10 + rdx], r9
    *(uint64_t*)0x7fff001fed40 = v5683;

    // 0x14207a832: test r14d, 0xffffff
    *(bytes<0>*)<sym> = 0x600000;

    // 0x14207a842: cmp edx, 0xbfb29a
    *(bytes<0>*)<sym> = 0xff600000;

    // 0x14207a855: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0xc00000;

    // 0x14207a864: cmp r9d, edx
    *(bytes<0>*)<sym> = 0xc00000;

    // 0x14207a8fa: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14207a904: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x7cd189;

    // 0x14207a91b: mov qword ptr [r10 + rcx], r8
    *(uint64_t*)0x7fff001fed40 = v6068;

    // 0x14207a94c: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x400000;

    // 0x14207a95d: mov qword ptr [r8 + r11], rbx
    *(uint64_t*)0x7fff001fed40 = v6483;

    // 0x14207a969: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x400000;

    // 0x14207a983: cmp edi, r11d
    *(bytes<0>*)<sym> = 0xfff7208b;

    // 0x14207a9b4: mov qword ptr [rax + rdx], rsi
    *(uint64_t*)0x7fff001fed40 = v6869;

    // 0x14207aa23: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14207aa29: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x14f05c;

    // 0x14207aa5e: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xff800000;

    // 0x14207aa6b: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x800000;

    // 0x14207aa83: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x4f2e32;

    // 0x14207ab0d: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x400;

    // 0x14207ab15: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14207ab5b: test r14d, 0xffffff
    *(bytes<0>*)<sym> = 0x600000;

    // 0x14207ab6b: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x600000;

    // 0x14207ab77: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0xff400000;

    // 0x14207ab88: mov qword ptr [r10 + rcx], rdx
    *(uint64_t*)0x7fff001fed40 = v7241;

    // 0x14207ab92: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x400000;

    // 0x14207abd7: mov qword ptr [rax + r8], rsi
    *(uint64_t*)0x7fff001fed40 = v7649;

    // 0x14207ac3b: cmp ebx, 0x959663
    *(bytes<0>*)<sym> = 0x400;

    // 0x14207ac46: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xfffff800;

    // 0x14207ac8d: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x600000;

    // 0x14207ac9d: cmp r8d, 0xa7510b
    *(bytes<0>*)<sym> = 0xff600000;

    // 0x14207acad: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0xc00000;

    // 0x14207acbb: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0xc00000;

    // 0x14207ad52: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x400;

    // 0x14207ad5b: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14207ad9f: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x600000;

    // 0x14207ada9: test r15d, 0xffffff
    *(bytes<0>*)<sym> = 0x600000;

    // 0x14207adc1: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x800000;

    // 0x14207add0: cmp eax, r10d
    *(bytes<0>*)<sym> = 0xff800000;

    // 0x14207ade1: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001fed40 = v8059;

    // 0x14207ae1a: mov qword ptr [rax + r8], rsi
    *(uint64_t*)0x7fff001fed40 = v8455;

    // 0x14207ae52: cmp r8, rax
    *(bytes<0>*)<sym> = 0x3da075f0042ed4ac;

    // 0x14207ae66: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v8525;

    // 0x14207ae71: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v8529;

    // 0x14207af38: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x400;

    // 0x14207af41: cmp esi, r11d
    *(bytes<0>*)<sym> = 0xfffff800;

    // 0x14207af7b: cmp r14d, 0xacf6d2
    *(bytes<0>*)<sym> = 0xff600000;

    // 0x14207af8d: test r13d, 0xffffff
    *(bytes<0>*)<sym> = 0x600000;

    // 0x14207afa1: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0xc00000;

    // 0x14207afb2: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x1f;
    *(uint8_t*)0x7fff001fed9a = 0x2f;
    *(uint8_t*)0x7fff001fed99 = 0xd5;
    *(uint64_t*)0x7fff001fed98 = v8978;

    // 0x14207afc7: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v8993;

    // 0x14207afd5: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0xc00000;

    // 0x14207b028: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001fed47 = t477;
    *(uint8_t*)0x7fff001fed46 = t478;
    *(uint8_t*)0x7fff001fed45 = t479;
    *(uint8_t*)0x7fff001fed44 = t480;
    *(uint8_t*)0x7fff001fed43 = t481;
    *(uint8_t*)0x7fff001fed42 = t482;
    *(uint8_t*)0x7fff001fed41 = t483;
    *(uint64_t*)0x7fff001fed40 = v9122;

    // 0x14207b08f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1728212174cb8936;

    // 0x14207b098: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v9241;

    // 0x14207b0dc: imul eax, ecx
    *(bytes<0>*)<sym> = t484;

    // 0x14207b0df: add eax, r8d
    *(bytes<0>*)<sym> = t485;

    // 0x14207b0e2: add eax, 0xb59d81c1
    *(bytes<0>*)<sym> = t486;

    // 0x14207b0e7: shr eax, 0x1f
    *(bytes<0>*)<sym> = t487;

    // 0x14207b0ed: shr r14d, 0x1f
    *(bytes<0>*)<sym> = t488;

    // 0x14207b123: mov ecx, edx
    *(bytes<0>*)<sym> = t489;

    // 0x14207b14e: mov ecx, edx
    *(bytes<0>*)<sym> = t490;

    // 0x14207b187: mov ecx, edx
    *(bytes<0>*)<sym> = t491;

    // 0x14207b1c6: mov ecx, edx
    *(bytes<0>*)<sym> = t492;

    // 0x14207b1f5: sub edx, r8d
    *(bytes<0>*)<sym> = t493;

    // 0x14207b1f8: add edx, 0x4a627e3f
    *(bytes<0>*)<sym> = t494;

    // 0x14207b210: movzx eax, r14b
    *(bytes<0>*)<sym> = t495;
    *(bytes<0>*)<sym> = t496;

    // 0x14207b214: imul eax, edx
    *(bytes<0>*)<sym> = t497;

    // 0x14207b217: add eax, r8d
    *(bytes<0>*)<sym> = t498;

    // 0x14207b21a: add eax, 0xb59d81c1
    *(bytes<0>*)<sym> = t499;

    // 0x14207b244: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x22;
    *(uint8_t*)0x7fff001fed16 = 0x57;
    *(uint8_t*)0x7fff001fed15 = 0xde;
    *(uint8_t*)0x7fff001fed14 = 0x12;
    *(uint8_t*)0x7fff001fed13 = 0xb6;
    *(uint8_t*)0x7fff001fed12 = 0x92;
    *(uint8_t*)0x7fff001fed11 = 0x2f;
    *(uint64_t*)0x7fff001fed10 = v9782;

    // 0x14207b27b: mov qword ptr [rax + r11], rcx
    *(uint8_t*)0x7fff001fed47 = t500;
    *(uint8_t*)0x7fff001fed46 = t501;
    *(uint8_t*)0x7fff001fed45 = t502;
    *(uint8_t*)0x7fff001fed44 = t503;
    *(uint8_t*)0x7fff001fed43 = t504;
    *(uint8_t*)0x7fff001fed42 = t505;
    *(uint8_t*)0x7fff001fed41 = t506;
    *(uint64_t*)0x7fff001fed40 = v9849;

    // 0x14207b383: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v10145;

    // 0x14207b392: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v10166;

    // 0x14207b39d: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v10193;

    // 0x14207b3df: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14207b3e4: cmp esi, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0xc1802f;

    // 0x14207b412: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x400000;

    // 0x14207b41f: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x400000;

    // 0x14207b437: cmp eax, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = 0xfff55f58;

    // 0x14207b4dd: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v10626;

    // 0x14207b53f: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x14207b578: cmp qword ptr [rbp - 0x78], r8
    *(bytes<0>*)<sym> = v10626;

    // 0x14207b590: mov dword ptr [rcx + r12], r13d
    *(uint8_t*)0x7fff001fed43 = 0x1f;
    *(uint8_t*)0x7fff001fed42 = 0x2f;
    *(uint8_t*)0x7fff001fed41 = 0xd5;
    *(uint32_t*)0x7fff001fed40 = 0x1f2fd539;

    // 0x14207b594: cmp rbx, r8
    *(bytes<0>*)<sym> = v10679;

    // 0x14207b5b1: cmp r9, r14
    *(bytes<0>*)<sym> = v10734;

    // 0x14207b5cb: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x1c;
    *(uint8_t*)0x7fff001fedbe = 0x18;
    *(uint8_t*)0x7fff001fedbd = 0xdc;
    *(uint8_t*)0x7fff001fedbc = 0x85;
    *(uint8_t*)0x7fff001fedbb = 0x17;
    *(uint8_t*)0x7fff001fedba = 0xcf;
    *(uint8_t*)0x7fff001fedb9 = 0x9c;
    *(uint64_t*)0x7fff001fedb8 = v10972;

    // 0x14207b604: mov ecx, edx
    *(bytes<0>*)<sym> = t507;

    // 0x14207b622: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t508;
    *(uint8_t*)0x7fff001fed1e = t509;
    *(uint8_t*)0x7fff001fed1d = t510;
    *(uint8_t*)0x7fff001fed1c = t511;
    *(uint8_t*)0x7fff001fed1b = t512;
    *(uint8_t*)0x7fff001fed1a = t513;
    *(uint8_t*)0x7fff001fed19 = t514;
    *(uint64_t*)0x7fff001fed18 = v11078;

    // 0x14207b707: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v11336;

    // 0x14207b731: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = v9860;
    *(uint8_t*)0x7fff001fee26 = v9861;
    *(uint8_t*)0x7fff001fee25 = v9862;
    *(uint8_t*)0x7fff001fee24 = v9863;
    *(uint8_t*)0x7fff001fee23 = v10865;
    *(uint8_t*)0x7fff001fee22 = v10866;
    *(uint8_t*)0x7fff001fee21 = v10867;
    *(uint64_t*)0x7fff001fee20 = v11379;

    // 0x14207b772: mov qword ptr [rcx + rdx], r12
    *(uint8_t*)0x7fff001ff00f = 0x1c;
    *(uint8_t*)0x7fff001ff00e = 0x18;
    *(uint8_t*)0x7fff001ff00d = 0xdc;
    *(uint8_t*)0x7fff001ff00c = 0x85;
    *(uint8_t*)0x7fff001ff00b = 0x17;
    *(uint8_t*)0x7fff001ff00a = 0xcf;
    *(uint8_t*)0x7fff001ff009 = 0x9c;
    *(uint64_t*)0x7fff001ff008 = v11059;

    // 0x14207b78f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x74f051e5d7f12fb;

    // 0x14207b7c9: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11547;

    // 0x14207b7d7: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x8;
    *(uint8_t*)0x7fff001fed8e = 0xd3;
    *(uint8_t*)0x7fff001fed8d = 0x40;
    *(uint8_t*)0x7fff001fed8c = 0x7f;
    *(uint8_t*)0x7fff001fed8b = 0x17;
    *(uint8_t*)0x7fff001fed8a = 0xb1;
    *(uint8_t*)0x7fff001fed89 = 0xb0;
    *(uint64_t*)0x7fff001fed88 = v11578;

    // 0x14207b825: mov ecx, edx
    *(bytes<0>*)<sym> = t515;

    // 0x14207b85e: mov ecx, edx
    *(bytes<0>*)<sym> = t516;

    // 0x14207b89d: mov ecx, edx
    *(bytes<0>*)<sym> = t517;

    // 0x14207b8d0: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t518;
    *(uint8_t*)0x7fff001fed3e = t519;
    *(uint8_t*)0x7fff001fed3d = t520;
    *(uint8_t*)0x7fff001fed3c = t521;
    *(uint8_t*)0x7fff001fed3b = t522;
    *(uint8_t*)0x7fff001fed3a = t523;
    *(uint8_t*)0x7fff001fed39 = t524;
    *(uint64_t*)0x7fff001fed38 = v11700;

    // 0x14207b8da: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11889;

    // 0x14207b911: mov ecx, edx
    *(bytes<0>*)<sym> = t525;

    // 0x14207b92a: cmp r11, rcx
    *(bytes<0>*)<sym> = t526;

    // 0x14207b935: movzx ecx, bl
    *(bytes<0>*)<sym> = t527;
    *(bytes<0>*)<sym> = t528;

    // 0x14207b938: and edx, ecx
    *(bytes<0>*)<sym> = t529;

    // 0x14207b93d: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t530;
    *(uint8_t*)0x7fff001fedb6 = t531;
    *(uint8_t*)0x7fff001fedb5 = t532;
    *(uint8_t*)0x7fff001fedb4 = t533;
    *(uint8_t*)0x7fff001fedb3 = t534;
    *(uint8_t*)0x7fff001fedb2 = t535;
    *(uint8_t*)0x7fff001fedb1 = t536;
    *(uint64_t*)0x7fff001fedb0 = v12004;

    // 0x14207b967: mov ecx, edx
    *(bytes<0>*)<sym> = t537;

    // 0x14207b97f: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t538;
    *(uint8_t*)0x7fff001fed2e = t539;
    *(uint8_t*)0x7fff001fed2d = t540;
    *(uint8_t*)0x7fff001fed2c = t541;
    *(uint8_t*)0x7fff001fed2b = t542;
    *(uint8_t*)0x7fff001fed2a = t543;
    *(uint8_t*)0x7fff001fed29 = t544;
    *(uint64_t*)0x7fff001fed28 = v11902;

    // 0x14207ba53: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = t545;
    *(uint8_t*)0x7fff001fed26 = t546;
    *(uint8_t*)0x7fff001fed25 = t547;
    *(uint8_t*)0x7fff001fed24 = t548;
    *(uint8_t*)0x7fff001fed23 = t549;
    *(uint8_t*)0x7fff001fed22 = t550;
    *(uint8_t*)0x7fff001fed21 = t551;
    *(uint64_t*)0x7fff001fed20 = v12344;

    // 0x14207ba81: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12392;

    // 0x14207bacd: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x48eeeef67b8f1d1;

    // 0x14207bafc: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x30;
    *(uint8_t*)0x7fff001fed31 = 0x98;
    *(uint64_t*)0x7fff001fed30 = v12549;

    // 0x14207bb35: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0xa8;
    *(uint8_t*)0x7fff001fed86 = 0x91;
    *(uint8_t*)0x7fff001fed85 = 0x8;
    *(uint8_t*)0x7fff001fed84 = 0xae;
    *(uint8_t*)0x7fff001fed83 = 0x73;
    *(uint8_t*)0x7fff001fed82 = 0x2b;
    *(uint8_t*)0x7fff001fed81 = 0xb2;
    *(uint64_t*)0x7fff001fed80 = v12623;

    // 0x14207bb7a: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12510;

    // 0x14207bb85: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t552;
    *(uint8_t*)0x7fff001fedce = t553;
    *(uint8_t*)0x7fff001fedcd = t554;
    *(uint8_t*)0x7fff001fedcc = t555;
    *(uint8_t*)0x7fff001fedcb = t556;
    *(uint8_t*)0x7fff001fedca = t557;
    *(uint8_t*)0x7fff001fedc9 = t558;
    *(uint64_t*)0x7fff001fedc8 = v12728;

    // 0x14207bc2d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t559;
    *(uint8_t*)0x7fff001fee1e = t560;
    *(uint8_t*)0x7fff001fee1d = t561;
    *(uint8_t*)0x7fff001fee1c = t562;
    *(uint8_t*)0x7fff001fee1b = t563;
    *(uint8_t*)0x7fff001fee1a = t564;
    *(uint8_t*)0x7fff001fee19 = t565;
    *(uint64_t*)0x7fff001fee18 = v12897;

    // 0x14207bc69: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t566;
    *(uint8_t*)0x7fff001fed7e = t567;
    *(uint8_t*)0x7fff001fed7d = t568;
    *(uint8_t*)0x7fff001fed7c = t569;
    *(uint8_t*)0x7fff001fed7b = t570;
    *(uint8_t*)0x7fff001fed7a = t571;
    *(uint8_t*)0x7fff001fed79 = t572;
    *(uint64_t*)0x7fff001fed78 = v12997;

    // 0x14207bca1: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v13052;

    // 0x14207bce8: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t573;
    *(uint8_t*)0x7fff001fee26 = t574;
    *(uint8_t*)0x7fff001fee25 = t575;
    *(uint8_t*)0x7fff001fee24 = t576;
    *(uint8_t*)0x7fff001fee23 = t577;
    *(uint8_t*)0x7fff001fee22 = t578;
    *(uint8_t*)0x7fff001fee21 = t579;
    *(uint64_t*)0x7fff001fee20 = v13168;

    // 0x14207bdb5: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0xfffff800;

    // 0x14207bdbc: cmp r12d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x309c4d;

    // 0x14207bdfa: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14207be0b: cmp eax, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = 0x111b73;

    // 0x14207be19: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t580;
    *(uint8_t*)0x7fff001fee46 = t581;
    *(uint8_t*)0x7fff001fee45 = t582;
    *(uint8_t*)0x7fff001fee44 = t583;
    *(uint8_t*)0x7fff001fee43 = t584;
    *(uint8_t*)0x7fff001fee42 = t585;
    *(uint8_t*)0x7fff001fee41 = t586;
    *(uint64_t*)0x7fff001fee40 = v13594;

    // 0x14207be23: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t587;
    *(uint8_t*)0x7fff001fee4e = t588;
    *(uint8_t*)0x7fff001fee4d = t589;
    *(uint8_t*)0x7fff001fee4c = t590;
    *(uint8_t*)0x7fff001fee4b = t591;
    *(uint8_t*)0x7fff001fee4a = t592;
    *(uint8_t*)0x7fff001fee49 = t593;
    *(uint64_t*)0x7fff001fee48 = v13607;

    // 0x14207be2b: mov qword ptr [rax + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t594;
    *(uint8_t*)0x7fff001fee76 = t595;
    *(uint8_t*)0x7fff001fee75 = t596;
    *(uint8_t*)0x7fff001fee74 = t597;
    *(uint8_t*)0x7fff001fee73 = t598;
    *(uint8_t*)0x7fff001fee72 = t599;
    *(uint8_t*)0x7fff001fee71 = t600;
    *(uint64_t*)0x7fff001fee70 = v13620;

    // 0x14207be2f: mov qword ptr [rax + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t601;
    *(uint8_t*)0x7fff001feece = t602;
    *(uint8_t*)0x7fff001feecd = t603;
    *(uint8_t*)0x7fff001feecc = t604;
    *(uint8_t*)0x7fff001feecb = t605;
    *(uint8_t*)0x7fff001feeca = t606;
    *(uint8_t*)0x7fff001feec9 = t607;
    *(uint64_t*)0x7fff001feec8 = v13395;

    // 0x14207be36: mov qword ptr [rax + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t608;
    *(uint8_t*)0x7fff001fef2e = t609;
    *(uint8_t*)0x7fff001fef2d = t610;
    *(uint8_t*)0x7fff001fef2c = t611;
    *(uint8_t*)0x7fff001fef2b = t612;
    *(uint8_t*)0x7fff001fef2a = t613;
    *(uint8_t*)0x7fff001fef29 = t614;
    *(uint64_t*)0x7fff001fef28 = v13387;

    // 0x14207bf2c: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t615;
    *(uint8_t*)0x7fff001fee26 = t616;
    *(uint8_t*)0x7fff001fee25 = t617;
    *(uint8_t*)0x7fff001fee24 = t618;
    *(uint8_t*)0x7fff001fee23 = t619;
    *(uint8_t*)0x7fff001fee22 = t620;
    *(uint8_t*)0x7fff001fee21 = t621;
    *(uint64_t*)0x7fff001fee20 = v13882;

    // 0x14207bf96: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t622;
    *(uint8_t*)0x7fff001fef36 = t623;
    *(uint8_t*)0x7fff001fef35 = t624;
    *(uint8_t*)0x7fff001fef34 = t625;
    *(uint8_t*)0x7fff001fef33 = t626;
    *(uint8_t*)0x7fff001fef32 = t627;
    *(uint8_t*)0x7fff001fef31 = t628;
    *(uint64_t*)0x7fff001fef30 = v14039;

    // 0x14207bfda: mov qword ptr [r12 + 0x158], r13
    *(uint8_t*)0x7fff001fef9f = t629;
    *(uint8_t*)0x7fff001fef9e = t630;
    *(uint8_t*)0x7fff001fef9d = t631;
    *(uint8_t*)0x7fff001fef9c = t632;
    *(uint8_t*)0x7fff001fef9b = t633;
    *(uint8_t*)0x7fff001fef9a = t634;
    *(uint8_t*)0x7fff001fef99 = t635;
    *(uint64_t*)0x7fff001fef98 = v14105;

    // 0x14207c071: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t636;
    *(uint8_t*)0x7fff001fefb6 = t637;
    *(uint8_t*)0x7fff001fefb5 = t638;
    *(uint8_t*)0x7fff001fefb4 = t639;
    *(uint8_t*)0x7fff001fefb3 = t640;
    *(uint8_t*)0x7fff001fefb2 = t641;
    *(uint8_t*)0x7fff001fefb1 = t642;
    *(uint64_t*)0x7fff001fefb0 = v14296;

    // 0x14207c0b4: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t643;
    *(uint8_t*)0x7fff001fefde = t644;
    *(uint8_t*)0x7fff001fefdd = t645;
    *(uint8_t*)0x7fff001fefdc = t646;
    *(uint8_t*)0x7fff001fefdb = t647;
    *(uint8_t*)0x7fff001fefda = t648;
    *(uint8_t*)0x7fff001fefd9 = t649;
    *(uint64_t*)0x7fff001fefd8 = v14375;

    // 0x14048a8fc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xa9;
    *(uint64_t*)0x7fff001fee38 = 0x14048a901;

    // 0x14048a909: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xa9;
    *(uint64_t*)0x7fff001feff8 = 0x14048a90d;

    // 0x1c18dc8517cf9ceb: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t650;
    *(uint8_t*)0x1c18dc8517cf9ceb = t650;

    // 0x1c18dc8517cf9ced: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t651;
    *(uint8_t*)0x1c18dc8517cf9ceb = t651;

    // 0x1c18dc8517cf9cef: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t652;
    *(uint8_t*)0x1c18dc8517cf9ceb = t652;

    // 0x1c18dc8517cf9cf1: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t653;
    *(uint8_t*)0x1c18dc8517cf9ceb = t653;

    // 0x1c18dc8517cf9cf3: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t654;
    *(uint8_t*)0x1c18dc8517cf9ceb = t654;

    // 0x1c18dc8517cf9cf5: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t655;
    *(uint8_t*)0x1c18dc8517cf9ceb = t655;

    // 0x1c18dc8517cf9cf7: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t656;
    *(uint8_t*)0x1c18dc8517cf9ceb = t656;

    // 0x1c18dc8517cf9cf9: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t657;
    *(uint8_t*)0x1c18dc8517cf9ceb = t657;

    // 0x1c18dc8517cf9cfb: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t658;
    *(uint8_t*)0x1c18dc8517cf9ceb = t658;

    // 0x1c18dc8517cf9cfd: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t659;
    *(uint8_t*)0x1c18dc8517cf9ceb = t659;

    // 0x1c18dc8517cf9cff: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t660;
    *(uint8_t*)0x1c18dc8517cf9ceb = t660;

    // 0x1c18dc8517cf9d01: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t661;
    *(uint8_t*)0x1c18dc8517cf9ceb = t661;

    // 0x1c18dc8517cf9d03: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t662;
    *(uint8_t*)0x1c18dc8517cf9ceb = t662;

    // 0x1c18dc8517cf9d05: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t663;
    *(uint8_t*)0x1c18dc8517cf9ceb = t663;

    // 0x1c18dc8517cf9d07: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t664;
    *(uint8_t*)0x1c18dc8517cf9ceb = t664;

    // 0x1c18dc8517cf9d09: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t665;
    *(uint8_t*)0x1c18dc8517cf9ceb = t665;

    // 0x1c18dc8517cf9d0b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t666;
    *(uint8_t*)0x1c18dc8517cf9ceb = t666;

    // 0x1c18dc8517cf9d0d: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t667;
    *(uint8_t*)0x1c18dc8517cf9ceb = t667;

    // 0x1c18dc8517cf9d0f: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t668;
    *(uint8_t*)0x1c18dc8517cf9ceb = t668;

    // 0x1c18dc8517cf9d11: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t669;
    *(uint8_t*)0x1c18dc8517cf9ceb = t669;

    // 0x1c18dc8517cf9d13: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t670;
    *(uint8_t*)0x1c18dc8517cf9ceb = t670;

    // 0x1c18dc8517cf9d15: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t671;
    *(uint8_t*)0x1c18dc8517cf9ceb = t671;

    // 0x1c18dc8517cf9d17: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t672;
    *(uint8_t*)0x1c18dc8517cf9ceb = t672;

    // 0x1c18dc8517cf9d19: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t673;
    *(uint8_t*)0x1c18dc8517cf9ceb = t673;

    // 0x1c18dc8517cf9d1b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t674;
    *(uint8_t*)0x1c18dc8517cf9ceb = t674;

    // 0x1c18dc8517cf9d1d: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t675;
    *(uint8_t*)0x1c18dc8517cf9ceb = t675;

    // 0x1c18dc8517cf9d1f: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t676;
    *(uint8_t*)0x1c18dc8517cf9ceb = t676;

    // 0x1c18dc8517cf9d21: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t677;
    *(uint8_t*)0x1c18dc8517cf9ceb = t677;

    // 0x1c18dc8517cf9d23: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t678;
    *(uint8_t*)0x1c18dc8517cf9ceb = t678;

    // 0x1c18dc8517cf9d25: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t679;
    *(uint8_t*)0x1c18dc8517cf9ceb = t679;

    // 0x1c18dc8517cf9d27: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t680;
    *(uint8_t*)0x1c18dc8517cf9ceb = t680;

    // 0x1c18dc8517cf9d29: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t681;
    *(uint8_t*)0x1c18dc8517cf9ceb = t681;

    // 0x1c18dc8517cf9d2b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t682;
    *(uint8_t*)0x1c18dc8517cf9ceb = t682;

    // 0x1c18dc8517cf9d2d: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t683;
    *(uint8_t*)0x1c18dc8517cf9ceb = t683;

    // 0x1c18dc8517cf9d2f: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t684;
    *(uint8_t*)0x1c18dc8517cf9ceb = t684;

    // 0x1c18dc8517cf9d31: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t685;
    *(uint8_t*)0x1c18dc8517cf9ceb = t685;

    // 0x1c18dc8517cf9d33: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t686;
    *(uint8_t*)0x1c18dc8517cf9ceb = t686;

    // 0x1c18dc8517cf9d35: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t687;
    *(uint8_t*)0x1c18dc8517cf9ceb = t687;

    // 0x1c18dc8517cf9d37: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t688;
    *(uint8_t*)0x1c18dc8517cf9ceb = t688;

    // 0x1c18dc8517cf9d39: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t689;
    *(uint8_t*)0x1c18dc8517cf9ceb = t689;

    // 0x1c18dc8517cf9d3b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t690;
    *(uint8_t*)0x1c18dc8517cf9ceb = t690;
```
