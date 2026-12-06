# Devirtualized pseudocode — chain driver_14047ddc5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047ddc5` |
| seed | `0x461edafd582167ef` |
| insns_emulated | `4000` |
| expected_insns | `4090` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14124df5e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3617 |
| raw mem_writes | 2908 |
| stmts after lifting | 6525 |
| constant-only writes before fold | 3766 |
| constant-only writes after fold  | 3766 |
| byte-stores coalesced | 294 |
| stmts killed by DCE | 2915 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x25938b8dc4c53933
   rcx = 0xe95f9f5d60c63042
   rdx = 0x0
   r12 = 0x0
   r13 = 0x16a060a29f39cf32
   rsp = 0x7fff001fecd0
   rip = 0x14124df61
```

## CSE common sub-expressions

```
    t1 = (v3269 * v3256)
    t2 = zext<?>(v3277)
    t3 = zext<?>(v3280)
    t4 = zext<?>(v3290)
    t5 = zext<?>(v3301)
    t6 = zext<?>(v3306)
    t7 = zext<?>(v3314)
    t8 = zext<?>(v3332)
    t9 = zext<?>(v3342)
   t10 = zext<?>(v3353)
   t11 = (v3374 >> 0x18)
   t12 = (v3396 >> 0x18)
   t13 = zext<?>(v3405)
   t14 = zext<?>(v3408)
   t15 = zext<?>(v3416)
   t16 = zext<?>(v3425)
   t17 = zext<?>(v3428)
   t18 = zext<?>(v3436)
   t19 = zext<?>(v3444)
   t20 = concat(0x0, (((~(v3463) & ~(v3467)) == 1) ? 0x1 : 0x0))
   t21 = concat(0x0, (((~(v3480) & ~(v3484)) == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v3490)
   t23 = zext<?>(v3493)
   t24 = zext<?>(v3512)
   t25 = zext<?>(v3515)
   t26 = zext<?>(v3524)
   t27 = zext<?>(v3546)
   t28 = zext<?>(v3559)
   t29 = (v3547 << 0x18)
   t30 = (v3583 >> 0x30)
   t31 = zext<?>(v3592)
   t32 = concat(0x0, ((v3624 == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v3628)
   t34 = zext<?>(v3636)
   t35 = zext<?>(v3645)
   t36 = zext<?>(v3655)
   t37 = concat(0x0, (((~(v3672) & ~(v3676)) == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3680)
   t39 = zext<?>(v3688)
   t40 = zext<?>(v3706)
   t41 = zext<?>(v3722)
   t42 = zext<?>(v3730)
   t43 = (v3738 >> 0x30)
   t44 = zext<?>(v3758)
   t45 = zext<?>(v3763)
   t46 = zext<?>(v3771)
   t47 = concat(0x0, (((~(v3788) & ~(v3792)) == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v3804)
   t49 = zext<?>(v3807)
   t50 = zext<?>(v3810)
   t51 = (v3576 + v3826)
   t52 = zext<?>(v3838)
   t53 = (v3839 << 0x30)
   t54 = (v3828 & v3854)
   t55 = (v3856 | v3847)
   t56 = (v3870 - v3863)
   t57 = zext<?>(v3919)
   t58 = zext<?>(v3922)
   t59 = zext<?>(v3933)
   t60 = zext<?>(v3942)
   t61 = concat(0x0, (((~(v3977) & ~(v3981)) == 1) ? 0x1 : 0x0))
   t62 = concat(0x0, ((v3997 == 0) ? 0x1 : 0x0))
   t63 = zext<?>(v4001)
   t64 = zext<?>(v4004)
   t65 = zext<?>(v4007)
   t66 = (v4016 << 0x18)
   t67 = (v3943 | v4026)
   t68 = zext<?>(v4040)
   t69 = zext<?>(v4049)
   t70 = concat(0x0, ((v4102 == 0) ? 0x1 : 0x0))
   t71 = concat(0x0, ((v4102 == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v4108)
   t73 = zext<?>(v4116)
   t74 = concat(0x0, (((~(v4133) & ~(v4137)) == 1) ? 0x1 : 0x0))
   t75 = concat(0x0, ((v4153 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v4157)
   t77 = zext<?>(v4165)
   t78 = zext<?>(v4173)
   t79 = zext<?>(v4182)
   t80 = zext<?>(v4195)
   t81 = (v4196 << 0x30)
   t82 = (v4033 & v4211)
   t83 = (v4213 | v4204)
   t84 = (v4229 ^ v4227)
   t85 = (v4231 * v4227)
   t86 = (v4242 >> 0x3c)
   t87 = (v4251 >> 0x20)
   t88 = (v4253 >> (zext<64>(extract<7:0>(v4244)) & 0x3f))
   t89 = (v4260 ^ v4238)
   t90 = (v4267 * v4227)
   t91 = (v4280 ^ v4278)
   t92 = (v4284 * v4278)
   t93 = (v4295 >> 0x3c)
   t94 = (v4304 >> 0x20)
   t95 = (v4306 >> (zext<64>(extract<7:0>(v4297)) & 0x3f))
   t96 = (v4313 ^ v4291)
   t97 = (v4320 * v4278)
   t98 = (v4274 ^ v4327)
   t99 = (v4340 ^ v4331)
  t100 = (v4351 ^ v4349)
  t101 = (v4364 * v4349)
  t102 = (v4375 >> 0x3c)
  t103 = (v4384 >> 0x20)
  t104 = (v4386 >> (zext<64>(extract<7:0>(v4377)) & 0x3f))
  t105 = (v4393 ^ v4371)
  t106 = (v4400 * v4349)
  t107 = (v4407 ^ v4338)
  t108 = (v4429 ^ v4411)
  t109 = (v4431 | v4342)
  t110 = concat(0x0, ((v4450 == 1) ? 0x1 : 0x0))
  t111 = (v4456 ^ v4454)
  t112 = (v4458 * v4454)
  t113 = (v4469 >> 0x3c)
  t114 = (v4478 >> 0x20)
  t115 = (v4480 >> (zext<64>(extract<7:0>(v4471)) & 0x3f))
  t116 = (v4487 ^ v4465)
  t117 = (v4494 * v4454)
  t118 = (v4501 ^ v4338)
  t119 = concat(0x0, ((v4520 == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v4526)
  t121 = (v4546 + v3863)
  t122 = (v4562 * v4527)
  t123 = (v4554 + v4564)
  t124 = zext<?>(v5141)
  t125 = zext<?>(v5144)
  t126 = zext<?>(v5172)
  t127 = zext<?>(v5190)
  t128 = (v5191 << 0x18)
  t129 = (v5173 | v5201)
  t130 = zext<?>(v5215)
  t131 = concat(extract<63:16>(v5231), ((extract<15:0>(v3810) + extract<15:0>(v3688)) + zext<?>(v5225)))
  t132 = zext<?>(v5242)
  t133 = (v5243 << 0x30)
  t134 = (v5208 & v5252)
  t135 = (v5254 | v5245)
  t136 = (v5268 - v5261)
  t137 = (v5270 * v4527)
  t138 = (v5278 + v5261)
  t139 = (v5282 + v5300)
  t140 = (v7927 ^ v7925)
  t141 = (v7929 * v7925)
  t142 = (v7940 >> 0x3c)
  t143 = (v7949 >> 0x20)
  t144 = (v7951 >> (zext<64>(extract<7:0>(v7942)) & 0x3f))
  t145 = (v7958 ^ v7936)
  t146 = (v7974 * v7925)
  t147 = (v7981 ^ v4338)
  t148 = (v7985 - v6768)
  t149 = (v8003 - v6855)
  t150 = (v8011 - v7897)
  t151 = (v8047 + v8039)
  t152 = (v8176 * v8178)
  t153 = (v8196 - v8192)
  t154 = (v8243 * v8245)
  t155 = (v8247 + v8251)
  t156 = (v8263 * v8245)
  t157 = (v8291 * v8251)
  t158 = (v8299 * v8297)
  t159 = (v8247 - v8283)
  t160 = (v8293 + v8311)
  t161 = (v8301 + v8283)
  t162 = (v8253 - v8283)
  t163 = -(v8283)
  t164 = (v8349 + v8375)
  t165 = (v8357 - v8375)
  t166 = (v8319 - v8375)
  t167 = (v8333 - v8375)
  t168 = (v8341 - v8375)
  t169 = (v8379 + v8419)
  t170 = (v8395 - v8419)
  t171 = (v8403 - v8419)
  t172 = (v8411 - v8419)
  t173 = (v8548 * v8550)
  t174 = (v8976 * v8978)
  t175 = (v9109 - v9105)
  t176 = (v9125 + v9117)
  t177 = (v9011 + v9223)
  t178 = (v9237 - v9227)
  t179 = (v9239 + v9018)
  t180 = zext<?>(v9383)
  t181 = zext<?>(v9403)
  t182 = concat(0x0, (((~(v9438) & ~(v9442)) == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v9448)
  t184 = zext<?>(v9465)
  t185 = (v9457 << 0x18)
  t186 = (v9404 | v9473)
  t187 = zext<?>(v9494)
  t188 = concat(0x0, (((~(v9512) & ~(v9516)) == 1) ? 0x1 : 0x0))
  t189 = concat(0x0, ((v9634 == 1) ? 0x1 : 0x0))
  t190 = zext<?>(v9638)
  t191 = zext<?>(v9646)
  t192 = zext<?>(v9654)
  t193 = (v9480 & v9663)
  t194 = (v9655 << 0x30)
  t195 = (v9665 | v9672)
  t196 = (v9686 * v9679)
  t197 = -(v9223)
  t198 = (v9700 + v9688)
  t199 = (v9951 - v9829)
  t200 = (v9953 - v9849)
  t201 = (v9961 - v9883)
  t202 = (v9997 + v9989)
  t203 = (v10701 * v10476)
  t204 = (v10750 * v10556)
  t205 = (v10767 << 0x14)
  t206 = (v10769 + v10720)
  t207 = (v10791 - v10400)
  t208 = (v10793 + v10803)
  t209 = (v11065 * v10707)
  t210 = (v11067 + v11071)
  t211 = (v11081 - v10789)
  t212 = (v11073 + v11440)
  t213 = (v11482 - v10789)
  t214 = (v11641 + v11469)
  t215 = (v11643 + v11645)
  t216 = (v11663 * v10543)
  t217 = (v10789 + v11665)
  t218 = (v11680 - v11699)
  t219 = (v11701 + v10803)
  t220 = zext<?>(v12228)
  t221 = zext<?>(v12231)
  t222 = zext<?>(v12241)
  t223 = zext<?>(v12244)
  t224 = zext<?>(v12294)
  t225 = zext<?>(v12435)
  t226 = zext<?>(v12438)
  t227 = zext<?>(v12457)
  t228 = zext<?>(v12460)
  t229 = zext<?>(v12469)
  t230 = (v12477 >> 0x18)
  t231 = (v12523 >> 0x18)
  t232 = zext<?>(v12532)
  t233 = zext<?>(v12535)
  t234 = zext<?>(v12545)
  t235 = zext<?>(v12581)
  t236 = zext<?>(v12639)
  t237 = zext<?>(v12657)
  t238 = zext<?>(v12669)
  t239 = zext<?>(v12702)
  t240 = zext<?>(v12716)
  t241 = zext<?>(v12795)
  t242 = concat(0x0, (((~(v12904) & ~(v12908)) == 1) ? 0x1 : 0x0))
  t243 = zext<?>(v12929)
  t244 = zext<?>(v12965)
  t245 = zext<?>(v12981)
  t246 = zext<?>(v13006)
  t247 = zext<?>(v13028)
  t248 = concat(0x0, ((v13047 == 1) ? 0x1 : 0x0))
  t249 = zext<?>(v13055)
  t250 = (v13058 << 0x18)
  t251 = (v12470 | v13060)
  t252 = (v13074 >> 0x30)
  t253 = zext<?>(v13085)
  t254 = concat(0x0, ((v13106 == 1) ? 0x1 : 0x0))
  t255 = zext<?>(v13110)
  t256 = zext<?>(v13146)
  t257 = zext<?>(v13180)
  t258 = concat(0x0, (((~(v13204) & ~(v13208)) == 1) ? 0x1 : 0x0))
  t259 = zext<?>(v13212)
  t260 = zext<?>(v13220)
  t261 = concat(0x0, ((v13252 == 1) ? 0x1 : 0x0))
  t262 = zext<?>(v13256)
  t263 = (v13277 >> 0x30)
  t264 = zext<?>(v13286)
  t265 = zext<?>(v13291)
  t266 = zext<?>(v13315)
  t267 = zext<?>(v13327)
  t268 = zext<?>(v13364)
  t269 = zext<?>(v13380)
  t270 = zext<?>(v13396)
  t271 = zext<?>(v13408)
  t272 = zext<?>(v13465)
  t273 = zext<?>(v13477)
  t274 = zext<?>(v13550)
  t275 = zext<?>(v13563)
  t276 = zext<?>(v13582)
  t277 = zext<?>(v13585)
  t278 = zext<?>(v13641)
  t279 = zext<?>(v13668)
  t280 = concat(0x0, (((~(v13685) & ~(v13689)) == 1) ? 0x1 : 0x0))
  t281 = zext<?>(v13709)
  t282 = zext<?>(v13718)
  t283 = zext<?>(v13727)
  t284 = zext<?>(v13768)
  t285 = zext<?>(v13777)
  t286 = zext<?>(v13780)
  t287 = zext<?>(v13789)
  t288 = zext<?>(v13798)
  t289 = zext<?>(v13807)
  t290 = zext<?>(v13823)
  t291 = zext<?>(v13842)
  t292 = zext<?>(v13851)
  t293 = zext<?>(v13868)
  t294 = (v13067 & v13884)
  t295 = (v13886 - v13903)
  t296 = zext<?>(v13921)
  t297 = zext<?>(v13943)
  t298 = (v13944 << 0x30)
  t299 = (v13911 + v13952)
  t300 = (v14176 * v10543)
  t301 = (v14178 + v14182)
  t302 = (v14186 - v14188)
  t303 = (v14352 << 0x18)
  t304 = (v14361 | v14354)
  t305 = (v14370 << 0x30)
  t306 = (v14363 & v14379)
  t307 = (v14381 | v14372)
  t308 = (v14406 - v14188)
  t309 = (v14408 - v14348)
  t310 = (v14424 - v14388)
  t311 = (v14438 + v14416)
  t312 = (v14454 - v14456)
  t313 = (v14458 + v14348)
  t314 = (v14184 + v14677)
  t315 = (v14679 - v14188)
  t316 = zext<?>(v14815)
  t317 = zext<?>(v14824)
  t318 = zext<?>(v14835)
  t319 = concat(0x0, ((v14852 == 1) ? 0x1 : 0x0))
  t320 = zext<?>(v14862)
  t321 = (v14871 << 0x18)
  t322 = (v14836 | v14873)
  t323 = concat(0x0, ((v14899 == 1) ? 0x1 : 0x0))
  t324 = zext<?>(v14903)
  t325 = zext<?>(v14911)
  t326 = (v14912 << 0x30)
  t327 = (v14880 & v14927)
  t328 = (v14929 | v14920)
  t329 = (v14178 + v14677)
  t330 = (v14953 - v14936)
  t331 = (v14943 - v14188)
  t332 = (v14975 - v14807)
  t333 = (v14967 + v14983)
  t334 = (v14999 + v11680)
  t335 = (v15001 + v14807)
  t336 = (v15009 + v15017)
  t337 = (v16771 & v16773)
  t338 = (v16775 + v16775)
  t339 = (v16773 + v16769)
  t340 = (v16790 - v16782)
  t341 = (v16802 >> 0x23)
  t342 = (v16773 >> 0x23)
  t343 = zext<?>(v16831)
  t344 = (v16845 & v16843)
  t345 = (v16792 & v16843)
  t346 = (v16769 >> 0x24)
  t347 = (v16822 >> 0x24)
  t348 = zext<?>(v16883)
  t349 = (v16794 & v16843)
  t350 = zext<?>(v16907)
  t351 = (v16908 << 0x24)
  t352 = (v16916 | v16892)
  t353 = (v16939 - v16923)
  t354 = (v16955 + v16947)
  t355 = (v17940 ^ v17936)
  t356 = (v17942 * v17936)
  t357 = (v17953 >> 0x3c)
  t358 = (v17962 >> 0x20)
  t359 = (v17964 >> (zext<64>(extract<7:0>(v17955)) & 0x3f))
  t360 = (v17971 ^ v17949)
  t361 = (v17986 * v17936)
  t362 = (v17999 ^ v17997)
  t363 = (v18001 * v17997)
  t364 = (v18012 >> 0x3c)
  t365 = (v18021 >> 0x20)
  t366 = (v18023 >> (zext<64>(extract<7:0>(v18014)) & 0x3f))
  t367 = (v18030 ^ v18008)
  t368 = (v18037 * v17997)
  t369 = (v18044 ^ v17993)
  t370 = (v18055 ^ v18048)
  t371 = (v18066 ^ v18064)
  t372 = (v18068 * v18064)
  t373 = (v18079 >> 0x3c)
  t374 = (v18088 >> 0x20)
  t375 = (v18090 >> (zext<64>(extract<7:0>(v18081)) & 0x3f))
  t376 = (v18097 ^ v18075)
  t377 = (v18104 * v18064)
  t378 = (v18111 ^ v17993)
  t379 = (v18122 ^ v18115)
  t380 = (v18133 ^ v18131)
  t381 = (v18135 * v18131)
  t382 = (v18146 >> 0x3c)
  t383 = (v18142 >> 0x20)
  t384 = (v18157 >> (zext<64>(extract<7:0>(v18150)) & 0x3f))
  t385 = (v18124 | v18057)
  t386 = (v18164 ^ v18148)
  t387 = (v18178 * v18131)
  t388 = (v18185 ^ v17993)
  t389 = (v18196 ^ v18189)
  t390 = (v18198 | v18171)
  t391 = concat(0x0, ((v18237 == 0) ? 0x1 : 0x0))
  t392 = (v18561 - v18554)
  t393 = (v18589 + v18554)
  t394 = (v18614 * v18616)
  t395 = (v18659 * v18657)
  t396 = (v18661 + v18618)
  t397 = (v18653 * v18612)
  t398 = (v18677 * v18616)
  t399 = (v18679 + v18673)
  t400 = (v18683 + v16769)
  t401 = (v18616 * v18657)
  t402 = (v18699 + v18673)
  t403 = (v18833 - v18831)
  t404 = (v18857 * v10543)
  t405 = (v18865 * v18863)
  t406 = (v18859 - v18855)
  t407 = (v18871 + v18867)
  t408 = (v18899 * v18863)
  t409 = (v18901 - v18891)
  t410 = (v18903 - v18891)
  t411 = (v18966 * v18968)
  t412 = (v18970 + v18974)
  t413 = (v19041 * v18968)
  t414 = (v19043 - v19037)
  t415 = (v19047 + v18974)
  t416 = (v19063 * v18968)
  t417 = (v19037 + v19065)
  t418 = (v19077 + v19069)
  t419 = (v19159 - v19152)
  t420 = (v19169 + v19152)
  t421 = (v19479 - v19477)
  t422 = (v19501 * v10476)
  t423 = (v19509 * v19507)
  t424 = (v19503 - v19493)
  t425 = (v19515 + v19511)
  t426 = (v19545 >> 0x18)
  t427 = zext<?>(v19556)
  t428 = zext<?>(v19575)
  t429 = zext<?>(v19584)
  t430 = zext<?>(v19589)
  t431 = zext<?>(v19597)
  t432 = zext<?>(v19605)
  t433 = zext<?>(v19608)
  t434 = zext<?>(v19633)
  t435 = zext<?>(v19650)
  t436 = zext<?>(v19683)
  t437 = (v19675 << 0x18)
  t438 = (v19598 | v19691)
  t439 = (v19543 >> 0x30)
  t440 = concat(0x0, (((~(v19721) & ~(v19725)) == 1) ? 0x1 : 0x0))
  t441 = concat(0x0, ((v19840 == 1) ? 0x1 : 0x0))
  t442 = zext<?>(v19851)
  t443 = zext<?>(v19859)
  t444 = zext<?>(v19868)
  t445 = (v19877 & v19879)
  t446 = (v19869 << 0x30)
  t447 = (v19881 | v19888)
  t448 = (v19895 * v19507)
  t449 = (v19902 - v19535)
  t450 = (v19904 - v19535)
  t451 = (v19980 * v19982)
  t452 = (v19984 - v19973)
  t453 = (v19996 + v19988)
  t454 = (v20022 - v20008)
  t455 = (v20056 - v20008)
  t456 = (v20064 - v20042)
  t457 = (v20080 + v20042)
  t458 = (v20133 - v20129)
  t459 = (v20180 - v20182)
  t460 = (v20192 + v20182)
  t461 = extract<63:56>(v2048)
  t462 = extract<55:48>(v2048)
  t463 = extract<47:40>(v2048)
  t464 = extract<39:32>(v2048)
  t465 = extract<31:24>(v2048)
  t466 = extract<23:16>(v2048)
  t467 = extract<15:8>(v2048)
  t468 = extract<63:56>(v2050)
  t469 = extract<55:48>(v2050)
  t470 = extract<47:40>(v2050)
  t471 = extract<39:32>(v2050)
  t472 = extract<31:24>(v2050)
  t473 = extract<23:16>(v2050)
  t474 = extract<15:8>(v2050)
  t475 = extract<63:56>(v2054)
  t476 = extract<55:48>(v2054)
  t477 = extract<47:40>(v2054)
  t478 = extract<39:32>(v2054)
  t479 = extract<31:24>(v2054)
  t480 = extract<23:16>(v2054)
  t481 = extract<15:8>(v2054)
  t482 = extract<63:56>(v2058)
  t483 = extract<55:48>(v2058)
  t484 = extract<47:40>(v2058)
  t485 = extract<39:32>(v2058)
  t486 = extract<31:24>(v2058)
  t487 = extract<23:16>(v2058)
  t488 = extract<15:8>(v2058)
  t489 = extract<63:56>(v2056)
  t490 = extract<55:48>(v2056)
  t491 = extract<47:40>(v2056)
  t492 = extract<39:32>(v2056)
  t493 = extract<31:24>(v2056)
  t494 = extract<23:16>(v2056)
  t495 = extract<15:8>(v2056)
  t496 = extract<63:56>(v2051)
  t497 = extract<55:48>(v2051)
  t498 = extract<47:40>(v2051)
  t499 = extract<39:32>(v2051)
  t500 = extract<31:24>(v2051)
  t501 = extract<23:16>(v2051)
  t502 = extract<15:8>(v2051)
  t503 = extract<63:56>(v2053)
  t504 = extract<55:48>(v2053)
  t505 = extract<47:40>(v2053)
  t506 = extract<39:32>(v2053)
  t507 = extract<31:24>(v2053)
  t508 = extract<23:16>(v2053)
  t509 = extract<15:8>(v2053)
  t510 = extract<63:56>(v2055)
  t511 = extract<55:48>(v2055)
  t512 = extract<47:40>(v2055)
  t513 = extract<39:32>(v2055)
  t514 = extract<31:24>(v2055)
  t515 = extract<23:16>(v2055)
  t516 = extract<15:8>(v2055)
  t517 = extract<63:56>(v2057)
  t518 = extract<55:48>(v2057)
  t519 = extract<47:40>(v2057)
  t520 = extract<39:32>(v2057)
  t521 = extract<31:24>(v2057)
  t522 = extract<23:16>(v2057)
  t523 = extract<15:8>(v2057)
  t524 = extract<63:56>(v2403)
  t525 = extract<55:48>(v2403)
  t526 = extract<47:40>(v2403)
  t527 = extract<39:32>(v2403)
  t528 = extract<31:24>(v2403)
  t529 = extract<23:16>(v2403)
  t530 = extract<15:8>(v2403)
  t531 = extract<63:56>(v2059)
  t532 = extract<55:48>(v2059)
  t533 = extract<47:40>(v2059)
  t534 = extract<39:32>(v2059)
  t535 = extract<31:24>(v2059)
  t536 = extract<23:16>(v2059)
  t537 = extract<15:8>(v2059)
  t538 = extract<63:56>(v2049)
  t539 = extract<55:48>(v2049)
  t540 = extract<47:40>(v2049)
  t541 = extract<39:32>(v2049)
  t542 = extract<31:24>(v2049)
  t543 = extract<23:16>(v2049)
  t544 = extract<15:8>(v2049)
  t545 = extract<63:56>(v3256)
  t546 = extract<55:48>(v3256)
  t547 = extract<47:40>(v3256)
  t548 = extract<39:32>(v3256)
  t549 = extract<31:24>(v3256)
  t550 = extract<23:16>(v3256)
  t551 = extract<15:8>(v3256)
  t552 = extract<31:0>(v3271)
  t553 = (v3277 & 0xfff)
  t554 = (v3280 + v3280)
  t555 = (v3301 & 0xfffff000)
  t556 = extract<31:0>((v3291 + (v3307 * 0x2)))
  t557 = extract<63:56>(v3315)
  t558 = extract<55:48>(v3315)
  t559 = extract<47:40>(v3315)
  t560 = extract<39:32>(v3315)
  t561 = extract<31:24>((v3291 + (v3307 * 0x2)))
  t562 = extract<23:16>((v3291 + (v3307 * 0x2)))
  t563 = extract<15:8>((v3291 + (v3307 * 0x2)))
  t564 = (v3314 & 0xfffffe)
  t565 = (v3314 + extract<31:0>(v3340))
  t566 = (v3342 & 0xffffff)
  t567 = extract<63:56>(v3354)
  t568 = extract<55:48>(v3354)
  t569 = extract<47:40>(v3354)
  t570 = extract<39:32>(v3354)
  t571 = extract<31:24>(v3353)
  t572 = extract<23:16>(v3353)
  t573 = extract<15:8>(v3353)
  t574 = extract<63:56>(v3340)
  t575 = extract<55:48>(v3340)
  t576 = extract<47:40>(v3340)
  t577 = extract<39:32>(v3340)
  t578 = extract<31:24>(v3340)
  t579 = extract<23:16>(v3340)
  t580 = extract<15:8>(v3340)
  t581 = extract<31:0>(v3398)
  t582 = (v3405 & 0xfff)
  t583 = (v3408 + v3408)
  t584 = extract<31:0>(v3304)
  t585 = (v3425 >> 0x17)
  t586 = (v3428 & 0x1)
  t587 = (0xfffff000 & extract<31:0>(v3398))
  t588 = (v3290 - v3332)
  t589 = (v3332 - v3353)
  t590 = extract<31:0>((v3417 + (v3445 * 0x2)))
  t591 = (0xfffffe & v3490)
  t592 = extract<31:0>((v3389 + v3437))
  t593 = (v3512 + v3490)
  t594 = (v3515 + extract<31:0>(v3469))
  t595 = extract<63:56>(v3525)
  t596 = extract<55:48>(v3525)
  t597 = extract<47:40>(v3525)
  t598 = extract<39:32>(v3525)
  t599 = extract<31:24>(v3524)
  t600 = extract<23:16>(v3524)
  t601 = extract<15:8>(v3524)
  t602 = (v3524 + extract<31:0>(v3488))
  t603 = (v3546 & 0xffffff)
  t604 = extract<31:24>(v3559)
  t605 = extract<23:16>(v3559)
  t606 = extract<15:8>(v3559)
  t607 = (extract<31:0>(v3389) + extract<31:0>(v3544))
  t608 = (v3592 & 0xffffff)
  t609 = (v3436 | v3490)
  t610 = (v3628 + extract<31:0>(v3469))
  t611 = (extract<31:0>(v3626) & extract<31:0>(v3544))
  t612 = (v3636 & 0xffffff)
  t613 = (v3655 - v3559)
  t614 = (extract<31:0>(v3678) | v3645)
  t615 = (v3680 + extract<31:0>(v3585))
  t616 = extract<31:24>(v3688)
  t617 = extract<23:16>(v3688)
  t618 = extract<15:8>(v3688)
  t619 = extract<31:0>(v3452)
  t620 = extract<63:56>(v3452)
  t621 = extract<55:48>(v3452)
  t622 = extract<47:40>(v3452)
  t623 = extract<39:32>(v3452)
  t624 = extract<31:24>(v3452)
  t625 = extract<23:16>(v3452)
  t626 = extract<15:8>(v3452)
  t627 = (v3706 >> 0x17)
  t628 = (v3722 & 0x1)
  t629 = extract<63:56>(v3740)
  t630 = extract<55:48>(v3740)
  t631 = extract<47:40>(v3740)
  t632 = extract<39:32>(v3740)
  t633 = extract<31:24>(v3740)
  t634 = extract<23:16>(v3740)
  t635 = extract<15:8>(v3740)
  t636 = extract<31:0>(v3740)
  t637 = (v3758 & 0xfff)
  t638 = (extract<31:0>(v3740) & 0x7000)
  t639 = (v3416 - v3493)
  t640 = (v3655 - v3493)
  t641 = extract<31:0>((v3731 + (v3764 * 0x2)))
  t642 = extract<31:0>((v3805 + (v3772 * 0x2)))
  t643 = ((extract<31:0>(v3794) + v3807) + zext<?>(v3798))
  t644 = extract<31:24>(v3810)
  t645 = extract<23:16>(v3810)
  t646 = extract<15:8>(v3810)
  t647 = (v3810 + v3688)
  t648 = extract<63:56>(v3872)
  t649 = extract<55:48>(v3872)
  t650 = extract<47:40>(v3872)
  t651 = extract<39:32>(v3872)
  t652 = extract<31:24>(v3872)
  t653 = extract<23:16>(v3872)
  t654 = extract<15:8>(v3872)
  t655 = extract<63:56>(v3304)
  t656 = extract<55:48>(v3304)
  t657 = extract<47:40>(v3304)
  t658 = extract<39:32>(v3304)
  t659 = extract<31:24>(v3304)
  t660 = extract<23:16>(v3304)
  t661 = extract<15:8>(v3304)
  t662 = -(v3919)
  t663 = -(extract<31:0>(v3304))
  t664 = (v3933 & 0xffffff)
  t665 = -(v3942)
  t666 = (v3922 & 0xffffff)
  t667 = extract<31:0>((v3709 + v3999))
  t668 = extract<31:0>(v3983)
  t669 = (v4004 - v4001)
  t670 = -(v4001)
  t671 = (v4007 & 0xffffff)
  t672 = (v4040 & 0xffffff)
  t673 = (extract<31:0>(v4106) & extract<31:0>(v3999))
  t674 = (v4108 | extract<31:0>(v4104))
  t675 = -(v4049)
  t676 = (extract<31:0>(v4155) & extract<31:0>(v3983))
  t677 = (v4157 | extract<31:0>(v4139))
  t678 = (v4116 + extract<31:0>(v3740))
  t679 = (v4173 * 0x380c0b1d)
  t680 = (v4165 + v4182)
  t681 = extract<63:56>(v4282)
  t682 = extract<55:48>(v4282)
  t683 = extract<47:40>(v4282)
  t684 = extract<39:32>(v4282)
  t685 = extract<31:24>(v4282)
  t686 = extract<23:16>(v4282)
  t687 = extract<15:8>(v4282)
  t688 = extract<63:56>(v4338)
  t689 = extract<55:48>(v4338)
  t690 = extract<47:40>(v4338)
  t691 = extract<39:32>(v4338)
  t692 = extract<31:24>(v4338)
  t693 = extract<23:16>(v4338)
  t694 = extract<15:8>(v4338)
  t695 = (v4505 - v4512)
  t696 = (extract<31:0>(v4524) & extract<31:0>(v4452))
  t697 = extract<63:56>(v4527)
  t698 = extract<55:48>(v4527)
  t699 = extract<47:40>(v4527)
  t700 = extract<39:32>(v4527)
  t701 = extract<31:24>(v4526)
  t702 = extract<23:16>(v4526)
  t703 = extract<15:8>(v4526)
  t704 = extract<63:56>(v4636)
  t705 = extract<55:48>(v4636)
  t706 = extract<47:40>(v4636)
  t707 = extract<39:32>(v4636)
  t708 = extract<31:24>(v4636)
  t709 = extract<23:16>(v4636)
  t710 = extract<15:8>(v4636)
  t711 = extract<63:56>(v4675)
  t712 = extract<55:48>(v4675)
  t713 = extract<47:40>(v4675)
  t714 = extract<39:32>(v4675)
  t715 = extract<31:24>(v4675)
  t716 = extract<23:16>(v4675)
  t717 = extract<15:8>(v4675)
  t718 = extract<63:56>(v4688)
  t719 = extract<55:48>(v4688)
  t720 = extract<47:40>(v4688)
  t721 = extract<39:32>(v4688)
  t722 = extract<31:24>(v4688)
  t723 = extract<23:16>(v4688)
  t724 = extract<15:8>(v4688)
  t725 = extract<63:56>(v4701)
  t726 = extract<55:48>(v4701)
  t727 = extract<47:40>(v4701)
  t728 = extract<39:32>(v4701)
  t729 = extract<31:24>(v4701)
  t730 = extract<23:16>(v4701)
  t731 = extract<15:8>(v4701)
  t732 = extract<31:0>((v5137 + v5139))
  t733 = (v5141 + 0x2)
  t734 = (v5144 & 0xffffff)
  t735 = (v5172 - v3353)
  t736 = ((v3524 + concat(v3606, v3607, v3608, v3609)) + zext<?>(v5182))
  t737 = (v5190 & 0xffffff)
  t738 = (v5215 - v3559)
  t739 = ((extract<15:0>(v3810) + extract<15:0>(v3688)) + zext<?>(v5225))
  t740 = zext<?>(v5241)
  t741 = extract<63:56>(v7985)
  t742 = extract<55:48>(v7985)
  t743 = extract<47:40>(v7985)
  t744 = extract<39:32>(v7985)
  t745 = extract<31:24>(v7985)
  t746 = extract<23:16>(v7985)
  t747 = extract<15:8>(v7985)
  t748 = extract<63:56>(v8224)
  t749 = extract<55:48>(v8224)
  t750 = extract<47:40>(v8224)
  t751 = extract<39:32>(v8224)
  t752 = extract<31:24>(v8224)
  t753 = extract<23:16>(v8224)
  t754 = extract<15:8>(v8224)
  t755 = extract<63:56>(v8560)
  t756 = extract<55:48>(v8560)
  t757 = extract<47:40>(v8560)
  t758 = extract<39:32>(v8560)
  t759 = extract<31:24>(v8560)
  t760 = extract<23:16>(v8560)
  t761 = extract<15:8>(v8560)
  t762 = extract<63:56>(v8988)
  t763 = extract<55:48>(v8988)
  t764 = extract<47:40>(v8988)
  t765 = extract<39:32>(v8988)
  t766 = extract<31:24>(v8988)
  t767 = extract<23:16>(v8988)
  t768 = extract<15:8>(v8988)
  t769 = extract<31:0>((v9375 + v9235))
  t770 = (v9383 & 0xffffff)
  t771 = (0x1 - v9403)
  t772 = (extract<31:0>(v9446) + extract<31:0>(v9444))
  t773 = (0xffffff & v9448)
  t774 = -(v9465)
  t775 = extract<63:56>(v9533)
  t776 = extract<55:48>(v9533)
  t777 = extract<47:40>(v9533)
  t778 = extract<39:32>(v9533)
  t779 = extract<31:24>(v9533)
  t780 = extract<23:16>(v9533)
  t781 = extract<15:8>(v9533)
  t782 = extract<63:56>(v8509)
  t783 = extract<55:48>(v8509)
  t784 = extract<47:40>(v8509)
  t785 = extract<39:32>(v8509)
  t786 = extract<31:24>(v8509)
  t787 = extract<23:16>(v8509)
  t788 = extract<15:8>(v8509)
  t789 = extract<63:56>(v9570)
  t790 = extract<55:48>(v9570)
  t791 = extract<47:40>(v9570)
  t792 = extract<39:32>(v9570)
  t793 = extract<31:24>(v9570)
  t794 = extract<23:16>(v9570)
  t795 = extract<15:8>(v9570)
  t796 = extract<63:56>(v9594)
  t797 = extract<55:48>(v9594)
  t798 = extract<47:40>(v9594)
  t799 = extract<39:32>(v9594)
  t800 = extract<31:24>(v9594)
  t801 = extract<23:16>(v9594)
  t802 = extract<15:8>(v9594)
  t803 = extract<63:56>(v9205)
  t804 = extract<55:48>(v9205)
  t805 = extract<47:40>(v9205)
  t806 = extract<39:32>(v9205)
  t807 = extract<31:24>(v9205)
  t808 = extract<23:16>(v9205)
  t809 = extract<15:8>(v9205)
  t810 = (v9448 & 0xffffff)
  t811 = (extract<31:0>(v9636) & extract<31:0>(v9444))
  t812 = (v9638 | extract<31:0>(v9607))
  t813 = (v9646 + v9494)
  t814 = extract<63:56>(v9768)
  t815 = extract<55:48>(v9768)
  t816 = extract<47:40>(v9768)
  t817 = extract<39:32>(v9768)
  t818 = extract<31:24>(v9768)
  t819 = extract<23:16>(v9768)
  t820 = extract<15:8>(v9768)
  t821 = extract<63:56>(v10288)
  t822 = extract<55:48>(v10288)
  t823 = extract<47:40>(v10288)
  t824 = extract<39:32>(v10288)
  t825 = extract<31:24>(v10288)
  t826 = extract<23:16>(v10288)
  t827 = extract<15:8>(v10288)
  t828 = extract<63:56>(v10328)
  t829 = extract<55:48>(v10328)
  t830 = extract<47:40>(v10328)
  t831 = extract<39:32>(v10328)
  t832 = extract<31:24>(v10328)
  t833 = extract<23:16>(v10328)
  t834 = extract<15:8>(v10328)
  t835 = extract<63:56>(v10341)
  t836 = extract<55:48>(v10341)
  t837 = extract<47:40>(v10341)
  t838 = extract<39:32>(v10341)
  t839 = extract<31:24>(v10341)
  t840 = extract<23:16>(v10341)
  t841 = extract<15:8>(v10341)
  t842 = extract<63:56>(v10478)
  t843 = extract<55:48>(v10478)
  t844 = extract<47:40>(v10478)
  t845 = extract<39:32>(v10478)
  t846 = extract<31:24>(v10478)
  t847 = extract<23:16>(v10478)
  t848 = extract<15:8>(v10478)
  t849 = extract<63:56>(v10504)
  t850 = extract<55:48>(v10504)
  t851 = extract<47:40>(v10504)
  t852 = extract<39:32>(v10504)
  t853 = extract<31:24>(v10504)
  t854 = extract<23:16>(v10504)
  t855 = extract<15:8>(v10504)
  t856 = extract<63:56>(v10530)
  t857 = extract<55:48>(v10530)
  t858 = extract<47:40>(v10530)
  t859 = extract<39:32>(v10530)
  t860 = extract<31:24>(v10530)
  t861 = extract<23:16>(v10530)
  t862 = extract<15:8>(v10530)
  t863 = extract<63:56>(v10543)
  t864 = extract<55:48>(v10543)
  t865 = extract<47:40>(v10543)
  t866 = extract<39:32>(v10543)
  t867 = extract<31:24>(v10543)
  t868 = extract<23:16>(v10543)
  t869 = extract<15:8>(v10543)
  t870 = extract<63:56>(v10556)
  t871 = extract<55:48>(v10556)
  t872 = extract<47:40>(v10556)
  t873 = extract<39:32>(v10556)
  t874 = extract<31:24>(v10556)
  t875 = extract<23:16>(v10556)
  t876 = extract<15:8>(v10556)
  t877 = extract<63:56>(v10569)
  t878 = extract<55:48>(v10569)
  t879 = extract<47:40>(v10569)
  t880 = extract<39:32>(v10569)
  t881 = extract<31:24>(v10569)
  t882 = extract<23:16>(v10569)
  t883 = extract<15:8>(v10569)
  t884 = extract<63:56>(v10582)
  t885 = extract<55:48>(v10582)
  t886 = extract<47:40>(v10582)
  t887 = extract<39:32>(v10582)
  t888 = extract<31:24>(v10582)
  t889 = extract<23:16>(v10582)
  t890 = extract<15:8>(v10582)
  t891 = extract<63:56>(v10476)
  t892 = extract<55:48>(v10476)
  t893 = extract<47:40>(v10476)
  t894 = extract<39:32>(v10476)
  t895 = extract<31:24>(v10476)
  t896 = extract<23:16>(v10476)
  t897 = extract<15:8>(v10476)
  t898 = extract<63:56>(v10703)
  t899 = extract<55:48>(v10703)
  t900 = extract<47:40>(v10703)
  t901 = extract<39:32>(v10703)
  t902 = extract<31:24>(v10703)
  t903 = extract<23:16>(v10703)
  t904 = extract<15:8>(v10703)
  t905 = extract<63:56>(v10752)
  t906 = extract<55:48>(v10752)
  t907 = extract<47:40>(v10752)
  t908 = extract<39:32>(v10752)
  t909 = extract<31:24>(v10752)
  t910 = extract<23:16>(v10752)
  t911 = extract<15:8>(v10752)
  t912 = extract<63:56>(v10776)
  t913 = extract<55:48>(v10776)
  t914 = extract<47:40>(v10776)
  t915 = extract<39:32>(v10776)
  t916 = extract<31:24>(v10776)
  t917 = extract<23:16>(v10776)
  t918 = extract<15:8>(v10776)
  t919 = extract<63:56>(v10789)
  t920 = extract<55:48>(v10789)
  t921 = extract<47:40>(v10789)
  t922 = extract<39:32>(v10789)
  t923 = extract<31:24>(v10789)
  t924 = extract<23:16>(v10789)
  t925 = extract<15:8>(v10789)
  t926 = extract<63:56>(v11665)
  t927 = extract<55:48>(v11665)
  t928 = extract<47:40>(v11665)
  t929 = extract<39:32>(v11665)
  t930 = extract<31:24>(v11665)
  t931 = extract<23:16>(v11665)
  t932 = extract<15:8>(v11665)
  t933 = extract<63:56>(v11680)
  t934 = extract<55:48>(v11680)
  t935 = extract<47:40>(v11680)
  t936 = extract<39:32>(v11680)
  t937 = extract<31:24>(v11680)
  t938 = extract<23:16>(v11680)
  t939 = extract<15:8>(v11680)
  t940 = extract<31:0>(v12226)
  t941 = (v12228 & 0xfff000)
  t942 = (v12241 & 0xfff)
  t943 = extract<31:24>(v12244)
  t944 = extract<23:16>(v12244)
  t945 = extract<15:8>(v12244)
  t946 = (v12231 >> 0xc)
  t947 = extract<31:0>(v12433)
  t948 = (v12435 & 0xffffff)
  t949 = extract<63:56>(v12439)
  t950 = extract<55:48>(v12439)
  t951 = extract<47:40>(v12439)
  t952 = extract<39:32>(v12439)
  t953 = extract<31:24>(v12438)
  t954 = extract<23:16>(v12438)
  t955 = extract<15:8>(v12438)
  t956 = (v12457 + 0x8)
  t957 = (v12460 & 0xffffff)
  t958 = extract<63:56>(v12479)
  t959 = extract<55:48>(v12479)
  t960 = extract<47:40>(v12479)
  t961 = extract<39:32>(v12479)
  t962 = extract<31:24>(v12479)
  t963 = extract<23:16>(v12479)
  t964 = extract<15:8>(v12479)
  t965 = extract<31:0>(v12525)
  t966 = (v12532 & 0xfff000)
  t967 = (extract<31:0>(v12525) & 0xfff)
  t968 = extract<63:56>(v12546)
  t969 = extract<55:48>(v12546)
  t970 = extract<47:40>(v12546)
  t971 = extract<39:32>(v12546)
  t972 = extract<31:24>(v12545)
  t973 = extract<23:16>(v12545)
  t974 = extract<15:8>(v12545)
  t975 = extract<31:0>(v12486)
  t976 = (0xa88 * v12244)
  t977 = extract<63:56>(v12640)
  t978 = extract<55:48>(v12640)
  t979 = extract<47:40>(v12640)
  t980 = extract<39:32>(v12640)
  t981 = extract<31:24>(v12639)
  t982 = extract<23:16>(v12639)
  t983 = extract<15:8>(v12639)
  t984 = (0xa88 * v12294)
  t985 = extract<31:24>(v12657)
  t986 = extract<23:16>(v12657)
  t987 = extract<15:8>(v12657)
  t988 = (v12657 << 0xc)
  t989 = extract<63:56>(v12670)
  t990 = extract<55:48>(v12670)
  t991 = extract<47:40>(v12670)
  t992 = extract<39:32>(v12670)
  t993 = extract<31:24>(v12669)
  t994 = extract<23:16>(v12669)
  t995 = extract<15:8>(v12669)
  t996 = (0x86d * v12244)
  t997 = extract<31:24>(v12702)
  t998 = extract<23:16>(v12702)
  t999 = extract<15:8>(v12702)
  t1000 = extract<7:0>(v12702)
  t1001 = (v12702 << 0xc)
  t1002 = extract<63:56>(v12717)
  t1003 = extract<55:48>(v12717)
  t1004 = extract<47:40>(v12717)
  t1005 = extract<39:32>(v12717)
  t1006 = extract<31:24>(v12716)
  t1007 = extract<23:16>(v12716)
  t1008 = extract<15:8>(v12716)
  t1009 = (v12535 >> 0xc)
  t1010 = extract<31:24>(v12795)
  t1011 = extract<23:16>(v12795)
  t1012 = extract<15:8>(v12795)
  t1013 = -(v12438)
  t1014 = (v12581 + v12639)
  t1015 = (v12669 + v12716)
  t1016 = extract<31:24>(v12965)
  t1017 = extract<23:16>(v12965)
  t1018 = extract<15:8>(v12965)
  t1019 = (v12929 + v12965)
  t1020 = (v12981 + extract<31:0>(v12910))
  t1021 = extract<63:56>(v13007)
  t1022 = extract<55:48>(v13007)
  t1023 = extract<47:40>(v13007)
  t1024 = extract<39:32>(v13007)
  t1025 = extract<31:24>(v13006)
  t1026 = extract<23:16>(v13006)
  t1027 = extract<15:8>(v13006)
  t1028 = (v13006 & 0xffffff)
  t1029 = (v12469 - 0x8)
  t1030 = extract<31:0>((v13007 + v13053))
  t1031 = (extract<31:0>(v13083) + extract<31:0>(v12910))
  t1032 = (v13085 & 0xffffff)
  t1033 = (extract<31:0>(v13108) & extract<31:0>(v12910))
  t1034 = (v12639 + v12965)
  t1035 = extract<31:24>(v13146)
  t1036 = extract<23:16>(v13146)
  t1037 = extract<15:8>(v13146)
  t1038 = extract<7:0>(v13146)
  t1039 = (v13146 & 0xffffff)
  t1040 = extract<31:24>(v13180)
  t1041 = extract<23:16>(v13180)
  t1042 = extract<15:8>(v13180)
  t1043 = extract<7:0>(v13180)
  t1044 = (v13180 - v13028)
  t1045 = (extract<31:0>(v13210) | v13110)
  t1046 = (v13212 + extract<31:0>(v13076))
  t1047 = extract<63:56>(v13221)
  t1048 = extract<55:48>(v13221)
  t1049 = extract<47:40>(v13221)
  t1050 = extract<39:32>(v13221)
  t1051 = extract<31:24>(v13220)
  t1052 = extract<23:16>(v13220)
  t1053 = extract<15:8>(v13220)
  t1054 = (v13055 & 0xffffff)
  t1055 = (extract<31:0>(v13254) & extract<31:0>(v13053))
  t1056 = extract<63:56>(v13257)
  t1057 = extract<55:48>(v13257)
  t1058 = extract<47:40>(v13257)
  t1059 = extract<39:32>(v13257)
  t1060 = extract<31:24>(v13256)
  t1061 = extract<23:16>(v13256)
  t1062 = extract<15:8>(v13256)
  t1063 = extract<31:0>(v13279)
  t1064 = (v13286 & 0xfff)
  t1065 = (0xf6e * v12244)
  t1066 = extract<31:24>(v13315)
  t1067 = extract<23:16>(v13315)
  t1068 = extract<15:8>(v13315)
  t1069 = (extract<31:0>(v13279) >> 0xc)
  t1070 = (v12795 * 0x6e86da88)
  t1071 = extract<31:24>(v13364)
  t1072 = extract<23:16>(v13364)
  t1073 = extract<15:8>(v13364)
  t1074 = (0xa88 * v12545)
  t1075 = extract<31:24>(v13380)
  t1076 = extract<23:16>(v13380)
  t1077 = extract<15:8>(v13380)
  t1078 = (0x86d * v12545)
  t1079 = extract<31:24>(v13396)
  t1080 = extract<23:16>(v13396)
  t1081 = extract<15:8>(v13396)
  t1082 = (0x86d * v12294)
  t1083 = extract<31:24>(v13408)
  t1084 = extract<23:16>(v13408)
  t1085 = extract<15:8>(v13408)
  t1086 = extract<31:24>((v12702 >> 0xc))
  t1087 = extract<23:16>((v12702 >> 0xc))
  t1088 = extract<15:8>((v12702 >> 0xc))
  t1089 = extract<7:0>((v12702 >> 0xc))
  t1090 = (v12702 >> 0xc)
  t1091 = extract<31:24>((v12657 >> 0xc))
  t1092 = extract<23:16>((v12657 >> 0xc))
  t1093 = extract<15:8>((v12657 >> 0xc))
  t1094 = (v12657 >> 0xc)
  t1095 = (v12294 * 0xef6e)
  t1096 = (0xe * extract<31:0>(v13275))
  t1097 = extract<63:56>(v13478)
  t1098 = extract<55:48>(v13478)
  t1099 = extract<47:40>(v13478)
  t1100 = extract<39:32>(v13478)
  t1101 = extract<31:24>(v13477)
  t1102 = extract<23:16>(v13477)
  t1103 = extract<15:8>(v13477)
  t1104 = (v12669 + v12639)
  t1105 = (v13550 & 0xffffff)
  t1106 = extract<31:0>((v13551 + v13580))
  t1107 = (v13582 & 0xffffff)
  t1108 = (v13550 + v12716)
  t1109 = (v13641 & 0xffffff)
  t1110 = (v13585 - v13668)
  t1111 = (v13465 + v13364)
  t1112 = (v13709 + v13477)
  t1113 = (v13718 + v13396)
  t1114 = (v13380 + v13408)
  t1115 = (v13777 + v13315)
  t1116 = (v13780 + v13768)
  t1117 = (v13789 + (v12657 >> 0xc))
  t1118 = (v13727 << 0xc)
  t1119 = (v13563 - v12639)
  t1120 = (v13798 + zext<?>(v13817))
  t1121 = (v13585 - v13563)
  t1122 = (v13823 + zext<?>(v13834))
  t1123 = (v13842 + v13807)
  t1124 = ((v13851 + extract<31:0>(v13691)) + zext<?>(v13862))
  t1125 = extract<31:24>(v13868)
  t1126 = extract<23:16>(v13868)
  t1127 = extract<15:8>(v13868)
  t1128 = (v13220 + v13868)
  t1129 = extract<63:56>(v13922)
  t1130 = extract<55:48>(v13922)
  t1131 = extract<47:40>(v13922)
  t1132 = extract<39:32>(v13922)
  t1133 = extract<31:24>(v13921)
  t1134 = extract<23:16>(v13921)
  t1135 = extract<15:8>(v13921)
  t1136 = (v13256 + v13921)
  t1137 = extract<63:56>(v14388)
  t1138 = extract<55:48>(v14388)
  t1139 = extract<47:40>(v14388)
  t1140 = extract<39:32>(v14388)
  t1141 = extract<31:24>(v14388)
  t1142 = extract<23:16>(v14388)
  t1143 = extract<15:8>(v14388)
  t1144 = extract<31:0>(v14811)
  t1145 = (v14815 + 0x2)
  t1146 = (v14824 & 0xffffff)
  t1147 = (v14835 - 0x2)
  t1148 = (v13006 + extract<31:0>(v14858))
  t1149 = (v14862 & 0xffffff)
  t1150 = (extract<31:0>(v14901) & extract<31:0>(v14858))
  t1151 = (v14903 + v13921)
  t1152 = extract<63:56>(v16769)
  t1153 = extract<55:48>(v16769)
  t1154 = extract<47:40>(v16769)
  t1155 = extract<39:32>(v16769)
  t1156 = extract<31:24>(v16769)
  t1157 = extract<23:16>(v16769)
  t1158 = extract<15:8>(v16769)
  t1159 = (extract<31:0>(v16824) & extract<31:0>(v16815))
  t1160 = (v16854 - v16847)
  t1161 = ((extract<31:0>(v16868) + extract<31:0>(v16861)) + zext<?>(v16877))
  t1162 = (v16854 - v16892)
  t1163 = (v16883 - (v16831 + zext<?>(v16901)))
  t1164 = extract<63:56>(v17007)
  t1165 = extract<55:48>(v17007)
  t1166 = extract<47:40>(v17007)
  t1167 = extract<39:32>(v17007)
  t1168 = extract<31:24>(v17007)
  t1169 = extract<23:16>(v17007)
  t1170 = extract<15:8>(v17007)
  t1171 = extract<63:56>(v18593)
  t1172 = extract<55:48>(v18593)
  t1173 = extract<47:40>(v18593)
  t1174 = extract<39:32>(v18593)
  t1175 = extract<31:24>(v18593)
  t1176 = extract<23:16>(v18593)
  t1177 = extract<15:8>(v18593)
  t1178 = extract<63:56>(v18812)
  t1179 = extract<55:48>(v18812)
  t1180 = extract<47:40>(v18812)
  t1181 = extract<39:32>(v18812)
  t1182 = extract<31:24>(v18812)
  t1183 = extract<23:16>(v18812)
  t1184 = extract<15:8>(v18812)
  t1185 = extract<63:56>(v19173)
  t1186 = extract<55:48>(v19173)
  t1187 = extract<47:40>(v19173)
  t1188 = extract<39:32>(v19173)
  t1189 = extract<31:24>(v19173)
  t1190 = extract<23:16>(v19173)
  t1191 = extract<15:8>(v19173)
  t1192 = extract<31:0>(v19547)
  t1193 = extract<31:0>(v19543)
  t1194 = (v19584 & 0xffffff)
  t1195 = (v19575 & 0xffffff)
  t1196 = (v19605 & 0xffffff)
  t1197 = (v19556 + v12639)
  t1198 = (v19633 + v12965)
  t1199 = (0xffffff & v19650)
  t1200 = (v19608 - v19683)
  t1201 = extract<63:56>(v19740)
  t1202 = extract<55:48>(v19740)
  t1203 = extract<47:40>(v19740)
  t1204 = extract<39:32>(v19740)
  t1205 = extract<31:24>(v19740)
  t1206 = extract<23:16>(v19740)
  t1207 = extract<15:8>(v19740)
  t1208 = extract<63:56>(v19753)
  t1209 = extract<55:48>(v19753)
  t1210 = extract<47:40>(v19753)
  t1211 = extract<39:32>(v19753)
  t1212 = extract<31:24>(v19753)
  t1213 = extract<23:16>(v19753)
  t1214 = extract<15:8>(v19753)
  t1215 = extract<63:56>(v19107)
  t1216 = extract<55:48>(v19107)
  t1217 = extract<47:40>(v19107)
  t1218 = extract<39:32>(v19107)
  t1219 = extract<31:24>(v19107)
  t1220 = extract<23:16>(v19107)
  t1221 = extract<15:8>(v19107)
  t1222 = extract<63:56>(v19790)
  t1223 = extract<55:48>(v19790)
  t1224 = extract<47:40>(v19790)
  t1225 = extract<39:32>(v19790)
  t1226 = extract<31:24>(v19790)
  t1227 = extract<23:16>(v19790)
  t1228 = extract<15:8>(v19790)
  t1229 = extract<31:0>(v19816)
  t1230 = (v19851 + extract<31:0>(v19705))
  t1231 = (v19859 + v13868)
  t1232 = extract<63:56>(v19952)
  t1233 = extract<55:48>(v19952)
  t1234 = extract<47:40>(v19952)
  t1235 = extract<39:32>(v19952)
  t1236 = extract<31:24>(v19952)
  t1237 = extract<23:16>(v19952)
  t1238 = extract<15:8>(v19952)
  t1239 = extract<63:56>(v20100)
  t1240 = extract<55:48>(v20100)
  t1241 = extract<47:40>(v20100)
  t1242 = extract<39:32>(v20100)
  t1243 = extract<31:24>(v20100)
  t1244 = extract<23:16>(v20100)
  t1245 = extract<15:8>(v20100)
  t1246 = extract<63:56>(v20161)
  t1247 = extract<55:48>(v20161)
  t1248 = extract<47:40>(v20161)
  t1249 = extract<39:32>(v20161)
  t1250 = extract<31:24>(v20161)
  t1251 = extract<23:16>(v20161)
  t1252 = extract<15:8>(v20161)
  t1253 = extract<63:56>(v20196)
  t1254 = extract<55:48>(v20196)
  t1255 = extract<47:40>(v20196)
  t1256 = extract<39:32>(v20196)
  t1257 = extract<31:24>(v20196)
  t1258 = extract<23:16>(v20196)
  t1259 = extract<15:8>(v20196)
  t1260 = extract<63:56>(v20538)
  t1261 = extract<55:48>(v20538)
  t1262 = extract<47:40>(v20538)
  t1263 = extract<39:32>(v20538)
  t1264 = extract<31:24>(v20538)
  t1265 = extract<23:16>(v20538)
  t1266 = extract<15:8>(v20538)
  t1267 = extract<63:56>(v20578)
  t1268 = extract<55:48>(v20578)
  t1269 = extract<47:40>(v20578)
  t1270 = extract<39:32>(v20578)
  t1271 = extract<31:24>(v20578)
  t1272 = extract<23:16>(v20578)
  t1273 = extract<15:8>(v20578)
  t1274 = extract<63:56>(v20591)
  t1275 = extract<55:48>(v20591)
  t1276 = extract<47:40>(v20591)
  t1277 = extract<39:32>(v20591)
  t1278 = extract<31:24>(v20591)
  t1279 = extract<23:16>(v20591)
  t1280 = extract<15:8>(v20591)
  t1281 = extract<63:56>(v20604)
  t1282 = extract<55:48>(v20604)
  t1283 = extract<47:40>(v20604)
  t1284 = extract<39:32>(v20604)
  t1285 = extract<31:24>(v20604)
  t1286 = extract<23:16>(v20604)
  t1287 = extract<15:8>(v20604)
  t1288 = extract<63:56>(v20765)
  t1289 = extract<55:48>(v20765)
  t1290 = extract<47:40>(v20765)
  t1291 = extract<39:32>(v20765)
  t1292 = extract<31:24>(v20765)
  t1293 = extract<23:16>(v20765)
  t1294 = extract<15:8>(v20765)
  t1295 = extract<63:56>(v20778)
  t1296 = extract<55:48>(v20778)
  t1297 = extract<47:40>(v20778)
  t1298 = extract<39:32>(v20778)
  t1299 = extract<31:24>(v20778)
  t1300 = extract<23:16>(v20778)
  t1301 = extract<15:8>(v20778)
  t1302 = extract<63:56>(v20791)
  t1303 = extract<55:48>(v20791)
  t1304 = extract<47:40>(v20791)
  t1305 = extract<39:32>(v20791)
  t1306 = extract<31:24>(v20791)
  t1307 = extract<23:16>(v20791)
  t1308 = extract<15:8>(v20791)
  t1309 = extract<63:56>(v20804)
  t1310 = extract<55:48>(v20804)
  t1311 = extract<47:40>(v20804)
  t1312 = extract<39:32>(v20804)
  t1313 = extract<31:24>(v20804)
  t1314 = extract<23:16>(v20804)
  t1315 = extract<15:8>(v20804)
  t1316 = extract<63:56>(v20817)
  t1317 = extract<55:48>(v20817)
  t1318 = extract<47:40>(v20817)
  t1319 = extract<39:32>(v20817)
  t1320 = extract<31:24>(v20817)
  t1321 = extract<23:16>(v20817)
  t1322 = extract<15:8>(v20817)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14023bd42: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142bc8052: mov rbp, rsp
    rbp = v2770;

    // 0x142bc805c: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x142bc8068: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142bc8074: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x142bc8089: mov rbx, rdx
    rbx = v2822;

    // 0x142bc80a0: mov rsi, rax
    rsi = v2853;

    // 0x142bc80a3: mov rdi, rax
    rdi = v2853;

    // 0x142bc80a6: xor rsi, rdx
    rsi = v2855;

    // 0x142bc80ad: mov rcx, rsi
    rcx = v2868;

    // 0x142bc80b4: mov rax, rsi
    rax = v2868;

    // 0x142bc80bb: shr rax, cl
    rax = v2883;

    // 0x142bc80d6: mov rsi, rdi
    rsi = v2859;

    // 0x142bc80d9: mov r9, rdi
    r9 = v2859;

    // 0x142bc80dc: xor rsi, rdx
    rsi = v2910;

    // 0x142bc80e3: mov rcx, rsi
    rcx = v2923;

    // 0x142bc80ea: mov rdi, rsi
    rdi = v2923;

    // 0x142bc80fe: mov r10, rdi
    r10 = v2959;

    // 0x142bc8118: mov rsi, r9
    rsi = v2914;

    // 0x142bc811f: xor rsi, rax
    rsi = v2981;

    // 0x142bc8126: mov rcx, rsi
    rcx = v3003;

    // 0x142bc812d: mov rdi, rsi
    rdi = v3003;

    // 0x142bc8137: mov rcx, r11
    rcx = v2897;

    // 0x142bc813d: mov r11, rcx
    r11 = v3034;

    // 0x142bc8171: or rcx, rdx
    rcx = v2974;

    // 0x142bc8181: mov rsi, r9
    rsi = v2914;

    // 0x142bc8184: xor rsi, rdx
    rsi = v3119;

    // 0x142bc818b: mov rcx, rsi
    rcx = v3130;

    // 0x142bc8192: mov rdi, rsi
    rdi = v3130;

    // 0x142bc81c6: imul rdx, rcx
    rdx = v3187;

    // 0x142bc81e4: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x142bc81fd: imul rcx, rax
    rcx = t1;

    // 0x142bc8206: mov edx, ecx
    rdx = t2;

    // 0x142bc8208: and edx, eax
    rdx = t3;

    // 0x142bc820f: add edx, edx
    rdx = t4;

    // 0x142bc8217: mov eax, ecx
    rax = t5;

    // 0x142bc8219: mov r10, rcx
    r10 = v3271;

    // 0x142bc821c: and eax, r14d
    rax = t6;

    // 0x142bc821f: lea esi, [rdx + rax*2]
    rsi = t7;

    // 0x142bc822b: mov r8d, esi
    r8 = t7;

    // 0x142bc822e: and r8d, ecx
    r8 = t8;

    // 0x142bc8231: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142bc8236: add esi, eax
    rsi = t9;

    // 0x142bc823d: and esi, edi
    rsi = t10;

    // 0x142bc823f: mov r15, rsi
    r15 = v3354;

    // 0x142bc8246: mov rdi, rax
    rdi = v3340;

    // 0x142bc8249: mov r9, rax
    r9 = v3340;

    // 0x142bc8250: shr rdi, 0x18
    rdi = t11;

    // 0x142bc8254: mov rax, r10
    rax = v3304;

    // 0x142bc8257: shr rax, 0x18
    rax = t12;

    // 0x142bc825b: mov esi, eax
    rsi = t13;

    // 0x142bc825d: and esi, ebx
    rsi = t14;

    // 0x142bc825f: add esi, esi
    rsi = t15;

    // 0x142bc8261: mov ebx, r10d
    rbx = t16;

    // 0x142bc8264: shr ebx, 0x17
    rbx = t17;

    // 0x142bc8267: and ebx, 1
    rbx = t18;

    // 0x142bc826a: and r14d, eax
    r14 = t19;

    // 0x142bc826d: mov r11, rax
    r11 = v3398;

    // 0x142bc8275: seta al
    rax = t20;

    // 0x142bc827d: seta dl
    rdx = t21;

    // 0x142bc8280: mov r8, rdx
    r8 = v3486;

    // 0x142bc8283: lea edx, [rsi + r14*2]
    rdx = t22;

    // 0x142bc8287: and ecx, edx
    rcx = t23;

    // 0x142bc8290: lea r15d, [rdi + rbx]
    r15 = t24;

    // 0x142bc8294: add r15d, edx
    r15 = t25;

    // 0x142bc8297: add r15d, eax
    r15 = t26;

    // 0x142bc82a1: mov r14, r8
    r14 = v3488;

    // 0x142bc82a4: add r15d, r8d
    r15 = t27;

    // 0x142bc82a7: mov r8d, r15d
    r8 = t27;

    // 0x142bc82b0: and r8d, r12d
    r8 = t28;

    // 0x142bc82b3: mov r12d, r8d
    r12 = t28;

    // 0x142bc82bd: shl r15, 0x18
    r15 = t29;

    // 0x142bc82c1: mov r8, r9
    r8 = v3376;

    // 0x142bc82c4: shr r8, 0x30
    r8 = t30;

    // 0x142bc82c8: add edi, r14d
    rdi = t31;

    // 0x142bc82db: sete r9b
    r9 = t32;

    // 0x142bc82df: or ebx, edx
    rbx = t33;

    // 0x142bc82e1: add ebx, eax
    rbx = t34;

    // 0x142bc82e3: and r9d, r14d
    r9 = t35;

    // 0x142bc82eb: and ebx, eax
    rbx = t36;

    // 0x142bc82f2: seta al
    rax = t37;

    // 0x142bc82f5: or eax, r9d
    rax = t38;

    // 0x142bc82f8: add eax, r8d
    rax = t39;

    // 0x142bc82fb: mov r9d, eax
    r9 = t39;

    // 0x142bc8301: mov eax, r11d
    rax = t40;

    // 0x142bc8304: mov r12, r11
    r12 = v3452;

    // 0x142bc830e: shr eax, 0x17
    rax = t41;

    // 0x142bc8311: and eax, 1
    rax = t42;

    // 0x142bc8314: mov rdi, r10
    rdi = v3304;

    // 0x142bc8317: shr rdi, 0x30
    rdi = t43;

    // 0x142bc8322: mov edx, edi
    rdx = t44;

    // 0x142bc832a: and edx, r8d
    rdx = t45;

    // 0x142bc832d: and edi, 0x7000
    rdi = t46;

    // 0x142bc8338: seta r8b
    r8 = t47;

    // 0x142bc833e: lea eax, [rax + rdx*2]
    rax = t48;

    // 0x142bc8341: lea eax, [rax + rdi*2]
    rax = t49;

    // 0x142bc8344: adc r8d, eax
    r8 = t50;

    // 0x142bc834b: mov rax, qword ptr [rbp - 0x18]
    rax = v3354;

    // 0x142bc834f: add r15, rax
    r15 = t51;

    // 0x142bc8352: mov eax, r8d
    rax = t50;

    // 0x142bc8355: add eax, r9d
    rax = t52;

    // 0x142bc8358: shl rax, 0x30
    rax = t53;

    // 0x142bc8366: and r15, rcx
    r15 = t54;

    // 0x142bc8369: or r15, rax
    r15 = t55;

    // 0x142bc8373: sub rax, r15
    rax = t56;

    // 0x142bc839a: mov edi, r10d
    rdi = t57;

    // 0x142bc839d: neg edi
    rdi = t58;

    // 0x142bc83a2: sub r8d, r10d
    r8 = t59;

    // 0x142bc83a5: and r8d, edx
    r8 = t60;

    // 0x142bc83a8: mov rax, r9
    rax = v3893;

    // 0x142bc83bb: seta r11b
    r11 = t61;

    // 0x142bc83c8: setne r10b
    r10 = t62;

    // 0x142bc83cc: lea esi, [r12 + r10]
    rsi = t63;

    // 0x142bc83d0: mov ebx, r11d
    rbx = t64;

    // 0x142bc83d3: sub ebx, esi
    rbx = t65;

    // 0x142bc83d5: add eax, ebx
    rax = t65;

    // 0x142bc83d7: mov edi, eax
    rdi = t65;

    // 0x142bc83d9: shl rax, 0x18
    rax = t66;

    // 0x142bc83dd: or r8, rax
    r8 = t67;

    // 0x142bc83e0: neg esi
    rsi = t68;

    // 0x142bc83e2: and edi, edx
    rdi = t69;

    // 0x142bc83e8: mov r12, qword ptr [rbp - 0x60]
    r12 = v2818;

    // 0x142bc8405: setne cl
    rcx = t70;

    // 0x142bc8408: sete al
    rax = t71;

    // 0x142bc840b: and eax, r10d
    rax = t72;

    // 0x142bc840e: or eax, ecx
    rax = t73;

    // 0x142bc8415: seta cl
    rcx = t74;

    // 0x142bc8420: sete sil
    rsi = t75;

    // 0x142bc8424: and esi, r11d
    rsi = t76;

    // 0x142bc8427: or esi, ecx
    rsi = t77;

    // 0x142bc8429: add eax, dword ptr [rbp - 0xd8]
    rax = t78;

    // 0x142bc842f: imul eax, edx
    rax = t79;

    // 0x142bc8432: add esi, r9d
    rsi = t77;

    // 0x142bc8435: add esi, eax
    rsi = t80;

    // 0x142bc8437: shl rsi, 0x30
    rsi = t81;

    // 0x142bc8445: and r8, rax
    r8 = t82;

    // 0x142bc8448: or r8, rsi
    r8 = t83;

    // 0x142bc8455: mov rsi, r8
    rsi = v4220;

    // 0x142bc8458: xor rsi, rdx
    rsi = t84;

    // 0x142bc845b: imul rsi, rdx
    rsi = t85;

    // 0x142bc845f: mov rcx, rsi
    rcx = v4238;

    // 0x142bc8462: shr rcx, 0x3c
    rcx = t86;

    // 0x142bc8466: mov rax, rsi
    rax = v4238;

    // 0x142bc8469: shr rax, 0x20
    rax = t87;

    // 0x142bc846d: shr rax, cl
    rax = t88;

    // 0x142bc8470: xor rax, rsi
    rax = t89;

    // 0x142bc8473: imul rax, rdx
    rax = t90;

    // 0x142bc8481: mov rsi, r8
    rsi = v4220;

    // 0x142bc8484: mov r9, r8
    r9 = v4220;

    // 0x142bc8487: xor rsi, rdx
    rsi = t91;

    // 0x142bc848a: imul rsi, rdx
    rsi = t92;

    // 0x142bc848e: mov rcx, rsi
    rcx = v4291;

    // 0x142bc8491: shr rcx, 0x3c
    rcx = t93;

    // 0x142bc8495: mov rdi, rsi
    rdi = v4291;

    // 0x142bc8498: shr rdi, 0x20
    rdi = t94;

    // 0x142bc849c: shr rdi, cl
    rdi = t95;

    // 0x142bc849f: xor rdi, rsi
    rdi = t96;

    // 0x142bc84a2: imul rdi, rdx
    rdi = t97;

    // 0x142bc84a6: xor rax, rdi
    rax = t98;

    // 0x142bc84a9: mov r8, rdi
    r8 = v4327;

    // 0x142bc84b6: xor rdx, rax
    rdx = t99;

    // 0x142bc84c3: mov rsi, r9
    rsi = v4282;

    // 0x142bc84cd: xor rsi, rax
    rsi = t100;

    // 0x142bc84d0: imul rsi, rax
    rsi = t101;

    // 0x142bc84d4: mov rcx, rsi
    rcx = v4371;

    // 0x142bc84d7: shr rcx, 0x3c
    rcx = t102;

    // 0x142bc84db: mov rdi, rsi
    rdi = v4371;

    // 0x142bc84de: shr rdi, 0x20
    rdi = t103;

    // 0x142bc84e2: shr rdi, cl
    rdi = t104;

    // 0x142bc84e5: xor rdi, rsi
    rdi = t105;

    // 0x142bc84e8: imul rdi, rax
    rdi = t106;

    // 0x142bc84ec: xor rdi, r8
    rdi = t107;

    // 0x142bc8500: xor rcx, rdi
    rcx = t108;

    // 0x142bc8505: or rcx, rdx
    rcx = t109;

    // 0x142bc8508: sete al
    rax = t110;

    // 0x142bc8515: mov rsi, r9
    rsi = v4282;

    // 0x142bc8518: xor rsi, rdx
    rsi = t111;

    // 0x142bc851b: imul rsi, rdx
    rsi = t112;

    // 0x142bc851f: mov rcx, rsi
    rcx = v4465;

    // 0x142bc8522: shr rcx, 0x3c
    rcx = t113;

    // 0x142bc8526: mov rdi, rsi
    rdi = v4465;

    // 0x142bc8529: shr rdi, 0x20
    rdi = t114;

    // 0x142bc852d: shr rdi, cl
    rdi = t115;

    // 0x142bc8530: xor rdi, rsi
    rdi = t116;

    // 0x142bc8533: imul rdi, rdx
    rdi = t117;

    // 0x142bc8537: xor rdi, r8
    rdi = t118;

    // 0x142bc854d: sete r11b
    r11 = t119;

    // 0x142bc8551: and r11d, eax
    r11 = t120;

    // 0x142bc8554: mov rax, qword ptr [rbp - 0x10]
    rax = v2792;

    // 0x142bc855b: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3211;

    // 0x142bc8562: add r13, r15
    r13 = t121;

    // 0x142bc8565: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3872;

    // 0x142bc8569: imul rsi, r11
    rsi = t122;

    // 0x142bc8571: add r13, rsi
    r13 = t123;

    // 0x142bc8574: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2822;

    // 0x142bc857e: mov r15, qword ptr [rbp - 0x20]
    r15 = v3243;

    // 0x142bc8586: add rcx, r13
    rcx = v4597;

    // 0x142bc8589: mov rdx, rcx
    rdx = v4611;

    // 0x142bc858c: mov rax, qword ptr [rbp - 0xc0]
    rax = v2673;

    // 0x142bc8593: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x142bc859a: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x142bc85b0: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x142bc85be: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x142bc85cc: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x142bc85da: mov rax, qword ptr [rax + 0x120]
    rax = v2057;

    // 0x142bc860e: mov rcx, r14
    rcx = v4716;

    // 0x142bc8619: sub rdi, r14
    rdi = v4747;

    // 0x142bc8635: mov r8, r14
    r8 = v4716;

    // 0x142bc8638: xor r8, rdi
    r8 = v4790;

    // 0x142bc863f: mov rcx, r8
    rcx = v4801;

    // 0x142bc8646: mov rbx, r8
    rbx = v4801;

    // 0x142bc865d: mov r10, r14
    r10 = v4716;

    // 0x142bc8660: xor r10, r9
    r10 = v4837;

    // 0x142bc8667: mov rcx, r10
    rcx = v4848;

    // 0x142bc866e: mov r8, r10
    r8 = v4848;

    // 0x142bc8690: mov r9, r14
    r9 = v4716;

    // 0x142bc8693: xor r9, rdi
    r9 = v4899;

    // 0x142bc869a: mov rcx, r9
    rcx = v4910;

    // 0x142bc86a1: mov r10, r9
    r10 = v4910;

    // 0x142bc86d2: mov r10, rdi
    r10 = v4975;

    // 0x142bc86e6: mov r8, r14
    r8 = v4716;

    // 0x142bc86e9: xor r8, rdi
    r8 = v4995;

    // 0x142bc86f0: mov rcx, r8
    rcx = v5006;

    // 0x142bc86f7: mov r9, r8
    r9 = v5006;

    // 0x142bc8742: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3340;

    // 0x142bc8746: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3315;

    // 0x142bc874a: lea r8d, [rdx + rdi]
    r8 = t124;

    // 0x142bc874e: add r8d, 2
    r8 = t125;

    // 0x142bc8752: mov rbx, rcx
    rbx = v5119;

    // 0x142bc8759: mov r9, qword ptr [rbp - 8]
    r9 = v3034;

    // 0x142bc8761: imul rcx, rbx
    rcx = v5164;

    // 0x142bc876b: and r8d, r10d
    r8 = t126;

    // 0x142bc8772: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3525;

    // 0x142bc8779: adc edx, dword ptr [rbp - 0x88]
    rdx = t127;

    // 0x142bc877f: mov edi, edx
    rdi = t127;

    // 0x142bc8781: shl rdx, 0x18
    rdx = t128;

    // 0x142bc8785: or r8, rdx
    r8 = t129;

    // 0x142bc8788: and edi, r10d
    rdi = t130;

    // 0x142bc8791: mov edx, dword ptr [rbp - 0x28]
    rdx = t50;

    // 0x142bc8794: adc dx, word ptr [rbp - 0x80]
    rdx = t131;

    // 0x142bc8798: movzx edi, dx
    rdi = t132;

    // 0x142bc879b: shl rdi, 0x30
    rdi = t133;

    // 0x142bc87a9: and r8, rdx
    r8 = t134;

    // 0x142bc87ac: or r8, rdi
    r8 = t135;

    // 0x142bc87b6: sub rdi, r8
    rdi = t136;

    // 0x142bc87b9: imul rdi, r11
    rdi = t137;

    // 0x142bc87bd: add rdi, r8
    rdi = t138;

    // 0x142bc87c0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2792;

    // 0x142bc87ca: add rdi, rsi
    rdi = t139;

    // 0x142bc87d7: add rax, rdi
    rax = v5324;

    // 0x142bc8815: mov r9, r14
    r9 = v4716;

    // 0x142bc891e: mov r10, rsi
    r10 = v5825;

    // 0x142bc8921: xor r10, r8
    r10 = v5832;

    // 0x142bc8928: mov rcx, r10
    rcx = v5843;

    // 0x142bc892f: mov r14, r10
    r14 = v5843;

    // 0x142bc894a: mov r15, rsi
    r15 = v5825;

    // 0x142bc894d: xor r15, r10
    r15 = v5883;

    // 0x142bc8954: mov rcx, r15
    rcx = v5894;

    // 0x142bc895b: mov r8, r15
    r8 = v5894;

    // 0x142bc8984: or rcx, rbx
    rcx = v5155;

    // 0x142bc8987: mov r12, rcx
    r12 = v5954;

    // 0x142bc899b: mov r14, rsi
    r14 = v5825;

    // 0x142bc899e: xor r14, rbx
    r14 = v5974;

    // 0x142bc89a5: mov rcx, r14
    rcx = v5985;

    // 0x142bc89ac: mov r15, r14
    r15 = v5985;

    // 0x142bc89d8: mov r13, rbx
    r13 = v6058;

    // 0x142bc89ec: mov r14, rsi
    r14 = v5825;

    // 0x142bc89ef: xor r14, rbx
    r14 = v6073;

    // 0x142bc89f6: mov rcx, r14
    rcx = v6084;

    // 0x142bc89fd: mov r15, r14
    r15 = v6084;

    // 0x142bc8a23: mov r15, rcx
    r15 = v6147;

    // 0x142bc8a34: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2792;

    // 0x142bc8a3b: mov r14, rdx
    r14 = v5350;

    // 0x142bc8a41: mov rcx, r13
    rcx = v6060;

    // 0x142bc8a44: or rcx, r15
    rcx = v6149;

    // 0x142bc8a47: or rcx, r12
    rcx = v5961;

    // 0x142bc8a51: mov rdx, qword ptr [rbp - 8]
    rdx = v5367;

    // 0x142bc8a55: imul rdx, rcx
    rdx = v6219;

    // 0x142bc8a64: add r14, rax
    r14 = v6233;

    // 0x142bc8a78: mov r15, r9
    r15 = v5407;

    // 0x142bc8a7b: xor r15, r14
    r15 = v6264;

    // 0x142bc8a82: mov rcx, r15
    rcx = v6275;

    // 0x142bc8a89: mov rax, r15
    rax = v6275;

    // 0x142bc8a9d: mov r13, r9
    r13 = v5407;

    // 0x142bc8aa0: xor r13, r12
    r13 = v6304;

    // 0x142bc8aa7: mov rcx, r13
    rcx = v6315;

    // 0x142bc8aae: mov rdx, r13
    rdx = v6315;

    // 0x142bc8ad0: mov r12, r9
    r12 = v5407;

    // 0x142bc8ad3: xor r12, r15
    r12 = v6366;

    // 0x142bc8ada: mov rcx, r12
    rcx = v6377;

    // 0x142bc8ae1: mov r14, r12
    r14 = v6377;

    // 0x142bc8aff: mov r12, r9
    r12 = v5407;

    // 0x142bc8b02: xor r12, r15
    r12 = v6424;

    // 0x142bc8b09: mov rcx, r12
    rcx = v6435;

    // 0x142bc8b10: mov r13, r12
    r13 = v6435;

    // 0x142bc8b69: mov rdx, r9
    rdx = v5407;

    // 0x142bc8b6c: xor rdx, r12
    rdx = v6544;

    // 0x142bc8b73: mov rcx, rdx
    rcx = v6555;

    // 0x142bc8b7a: mov r13, rdx
    r13 = v6555;

    // 0x142bc8baa: xor rsi, rax
    rsi = v6621;

    // 0x142bc8bb1: mov rcx, rsi
    rcx = v6630;

    // 0x142bc8bb8: mov r12, rsi
    r12 = v6630;

    // 0x142bc8bde: mov rax, r12
    rax = v6688;

    // 0x142bc8be1: sub rax, r14
    rax = v6710;

    // 0x142bc8bf3: or rbx, r10
    rbx = v5943;

    // 0x142bc8bff: imul r15, rdi
    r15 = v6722;

    // 0x142bc8c03: add r15, r14
    r15 = v6764;

    // 0x142bc8c10: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2914;

    // 0x142bc8c14: xor rdx, rax
    rdx = v6776;

    // 0x142bc8c1b: mov rcx, rdx
    rcx = v6787;

    // 0x142bc8c22: mov rsi, rdx
    rsi = v6787;

    // 0x142bc8c41: mov r13, r15
    r13 = v6768;

    // 0x142bc8c47: imul r13, qword ptr [rbp - 0x30]
    r13 = v6847;

    // 0x142bc8c4c: mov rdx, rsi
    rdx = v6827;

    // 0x142bc8c5f: mov rsi, r9
    rsi = v5407;

    // 0x142bc8c62: mov rbx, r9
    rbx = v5407;

    // 0x142bc8c65: xor rbx, r8
    rbx = v6877;

    // 0x142bc8c6c: mov rcx, rbx
    rcx = v6890;

    // 0x142bc8c73: mov r10, rbx
    r10 = v6890;

    // 0x142bc8c9b: mov rbx, r9
    rbx = v5407;

    // 0x142bc8c9e: xor rbx, rdx
    rbx = v6940;

    // 0x142bc8ca5: mov rcx, rbx
    rcx = v6951;

    // 0x142bc8cac: mov r8, rbx
    r8 = v6951;

    // 0x142bc8cca: mov rbx, r9
    rbx = v5407;

    // 0x142bc8ccd: xor rbx, rdx
    rbx = v6998;

    // 0x142bc8cd4: mov rcx, rbx
    rcx = v7009;

    // 0x142bc8cdb: mov r14, rbx
    r14 = v7009;

    // 0x142bc8d16: mov rbx, r9
    rbx = v5407;

    // 0x142bc8d19: xor rbx, rdx
    rbx = v7081;

    // 0x142bc8d20: mov rcx, rbx
    rcx = v7092;

    // 0x142bc8d27: mov r14, rbx
    r14 = v7092;

    // 0x142bc8d48: imul rax, qword ptr [rbp - 0x40]
    rax = v6921;

    // 0x142bc8d5f: mov r9, qword ptr [rbp - 0x20]
    r9 = v3243;

    // 0x142bc8d86: mov r8, qword ptr [rbp - 0x18]
    r8 = v5500;

    // 0x142bc8e30: mov rdi, r8
    rdi = v7500;

    // 0x142bc8e33: xor rdi, rdx
    rdi = v7507;

    // 0x142bc8e3a: mov rcx, rdi
    rcx = v7518;

    // 0x142bc8e41: mov r11, rdi
    r11 = v7518;

    // 0x142bc8e5c: mov r10, r8
    r10 = v7500;

    // 0x142bc8e5f: xor r10, rdx
    r10 = v7558;

    // 0x142bc8e66: mov rcx, r10
    rcx = v7569;

    // 0x142bc8e6d: mov rdi, r10
    rdi = v7569;

    // 0x142bc8e8b: mov r10, r8
    r10 = v7500;

    // 0x142bc8e8e: xor r10, rdx
    r10 = v7616;

    // 0x142bc8e95: mov rcx, r10
    rcx = v7627;

    // 0x142bc8e9c: mov rbx, r10
    rbx = v7627;

    // 0x142bc8eca: or rdx, rcx
    rdx = v7658;

    // 0x142bc8eda: mov r10, r8
    r10 = v7500;

    // 0x142bc8ee1: xor r10, rdi
    r10 = v7701;

    // 0x142bc8ee8: mov rcx, r10
    rcx = v7723;

    // 0x142bc8eef: mov rbx, r10
    rbx = v7723;

    // 0x142bc8f00: mov r10, r9
    r10 = v7174;

    // 0x142bc8f22: mov rdi, qword ptr [rbp - 0x100]
    rdi = v6245;

    // 0x142bc8f3a: mov r14, rdx
    r14 = v7803;

    // 0x142bc8f47: xor r8, rdx
    r8 = v7812;

    // 0x142bc8f4e: mov rcx, r8
    rcx = v7821;

    // 0x142bc8f55: mov rax, r8
    rax = v7821;

    // 0x142bc8f6d: mov rcx, rax
    rcx = v7861;

    // 0x142bc8f76: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v7148;

    // 0x142bc8f80: sub rcx, r12
    rcx = v7899;

    // 0x142bc8f9a: mov rax, qword ptr [rbp - 0x118]
    rax = v4282;

    // 0x142bc8fa1: xor rax, rdx
    rax = t140;

    // 0x142bc8fa4: imul rax, rdx
    rax = t141;

    // 0x142bc8fa8: mov rcx, rax
    rcx = v7936;

    // 0x142bc8fab: shr rcx, 0x3c
    rcx = t142;

    // 0x142bc8faf: mov r11, rax
    r11 = v7936;

    // 0x142bc8fb2: shr r11, 0x20
    r11 = t143;

    // 0x142bc8fb6: shr r11, cl
    r11 = t144;

    // 0x142bc8fb9: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4527;

    // 0x142bc8fc0: xor r11, rax
    r11 = t145;

    // 0x142bc8fc3: imul r11, rdx
    r11 = t146;

    // 0x142bc8fc7: xor r11, qword ptr [rbp - 0xa8]
    r11 = t147;

    // 0x142bc8fd5: sub r11, r15
    r11 = t148;

    // 0x142bc8fd8: sub r11, r13
    r11 = t149;

    // 0x142bc8fdb: sub r11, rsi
    r11 = t150;

    // 0x142bc8fe2: sub r11, r12
    r11 = v8019;

    // 0x142bc8fe5: sub r11, r9
    r11 = v8031;

    // 0x142bc8ff2: add rax, r11
    rax = t151;

    // 0x142bc9000: add r15, r12
    r15 = v8065;

    // 0x142bc9003: add r15, r9
    r15 = v8073;

    // 0x142bc901b: add r15, rax
    r15 = v8106;

    // 0x142bc9022: mov r11, qword ptr [rbp - 8]
    r11 = v7176;

    // 0x142bc9026: mov rax, r11
    rax = v8133;

    // 0x142bc9029: or rax, r14
    rax = v7810;

    // 0x142bc9030: or rax, qword ptr [rbp - 0x108]
    rax = v6058;

    // 0x142bc9037: or rax, qword ptr [rbp - 0x110]
    rax = v5954;

    // 0x142bc903e: or rax, qword ptr [rbp - 0x80]
    rax = v8162;

    // 0x142bc904c: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3340;

    // 0x142bc9050: imul rdx, rcx
    rdx = t152;

    // 0x142bc9054: sub rcx, rdi
    rcx = v8178;

    // 0x142bc9057: imul rax, rcx
    rax = v8184;

    // 0x142bc905b: sub rdx, rdi
    rdx = v8180;

    // 0x142bc905e: sub rdx, rax
    rdx = t153;

    // 0x142bc9065: add rdx, rax
    rdx = v8192;

    // 0x142bc9068: add rdx, rdi
    rdx = v8216;

    // 0x142bc9079: mov r9, qword ptr [rbp - 0x58]
    r9 = v4701;

    // 0x142bc907d: imul rcx, r9
    rcx = t154;

    // 0x142bc9081: mov rdi, qword ptr [rbp - 0x120]
    rdi = v4636;

    // 0x142bc9088: lea rax, [rcx + rdi]
    rax = t155;

    // 0x142bc908c: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6659;

    // 0x142bc9090: mov rdx, rbx
    rdx = v8255;

    // 0x142bc90a1: imul rsi, r9
    rsi = t156;

    // 0x142bc90a5: sub rsi, rdx
    rsi = v8265;

    // 0x142bc90a8: mov r15, qword ptr [rbp - 0x50]
    r15 = v6746;

    // 0x142bc90ac: imul rsi, r15
    rsi = v8269;

    // 0x142bc90b0: add rsi, rdx
    rsi = v8279;

    // 0x142bc90bd: imul r13, rdi
    r13 = t157;

    // 0x142bc90cb: mov rdi, r9
    rdi = v8245;

    // 0x142bc90ce: imul rdi, r8
    rdi = t158;

    // 0x142bc90d2: mov r10, qword ptr [rbp - 0xf8]
    r10 = v6879;

    // 0x142bc90dd: sub rcx, rsi
    rcx = t159;

    // 0x142bc90e0: add r8, rcx
    r8 = v8311;

    // 0x142bc90f1: add r9, rcx
    r9 = v8311;

    // 0x142bc90f4: add r13, rcx
    r13 = t160;

    // 0x142bc90f7: add rdi, rsi
    rdi = t161;

    // 0x142bc90fa: sub rax, rsi
    rax = t162;

    // 0x142bc90fd: neg rsi
    rsi = t163;

    // 0x142bc9100: mov r12, qword ptr [rbp - 0x30]
    r12 = v5119;

    // 0x142bc9104: imul rsi, r12
    rsi = v8365;

    // 0x142bc9108: add rdi, rsi
    rdi = t164;

    // 0x142bc910b: sub rax, rsi
    rax = t165;

    // 0x142bc910e: sub r8, rsi
    r8 = t166;

    // 0x142bc9111: sub r9, rsi
    r9 = t167;

    // 0x142bc9114: sub r13, rsi
    r13 = t168;

    // 0x142bc9117: imul rax, qword ptr [rbp - 0x40]
    rax = v8387;

    // 0x142bc911c: add rdi, rax
    rdi = t169;

    // 0x142bc911f: sub r8, rax
    r8 = t170;

    // 0x142bc9122: sub r9, rax
    r9 = t171;

    // 0x142bc9125: sub r13, rax
    r13 = t172;

    // 0x142bc912c: add rdi, r8
    rdi = v8423;

    // 0x142bc912f: sub r9, r8
    r9 = v8439;

    // 0x142bc9132: sub r13, r8
    r13 = v8447;

    // 0x142bc9139: add rdi, r9
    rdi = v8459;

    // 0x142bc913c: sub r13, r9
    r13 = v8475;

    // 0x142bc913f: mov rax, qword ptr [rbp - 0x38]
    rax = v7967;

    // 0x142bc9147: add r13, rdi
    r13 = v8487;

    // 0x142bc9154: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4649;

    // 0x142bc9163: add rdx, rcx
    rdx = v8519;

    // 0x142bc9177: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4675;

    // 0x142bc917e: imul rdx, rcx
    rdx = t173;

    // 0x142bc9186: add rdx, rcx
    rdx = v8550;

    // 0x142bc919e: mov r14, qword ptr [rbp - 0x78]
    r14 = v2805;

    // 0x142bc91a6: mov rsi, rbx
    rsi = v8255;

    // 0x142bc91b7: mov rax, rsi
    rax = v8591;

    // 0x142bc91be: add rax, rdx
    rax = v8585;

    // 0x142bc91c9: mov r9, r10
    r9 = v8305;

    // 0x142bc91df: mov r10, r9
    r10 = v8644;

    // 0x142bc9234: add r9, r8
    r9 = v8762;

    // 0x142bc923b: add r9, rsi
    r9 = v8766;

    // 0x142bc923e: mov rdi, r15
    rdi = v8277;

    // 0x142bc9241: imul r9, r15
    r9 = v8778;

    // 0x142bc9245: add rax, r9
    rax = v8788;

    // 0x142bc926b: add rcx, rsi
    rcx = v8800;

    // 0x142bc926e: add rdx, rsi
    rdx = v8800;

    // 0x142bc9271: add r10, rsi
    r10 = v8800;

    // 0x142bc9274: imul rsi, r12
    rsi = v8800;

    // 0x142bc927e: mov r8, rcx
    r8 = v8860;

    // 0x142bc9281: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3193;

    // 0x142bc928c: sub rdx, r8
    rdx = v8876;

    // 0x142bc928f: mov r14, qword ptr [rbp - 8]
    r14 = v7176;

    // 0x142bc929b: add rax, r9
    rax = v8898;

    // 0x142bc929e: sub rcx, r9
    rcx = v8860;

    // 0x142bc92a4: sub r10, r8
    r10 = v8916;

    // 0x142bc92a7: sub r10, rdx
    r10 = v8924;

    // 0x142bc92aa: mov r15, qword ptr [rbp - 0x48]
    r15 = v7810;

    // 0x142bc92b2: add rax, rcx
    rax = v8942;

    // 0x142bc92b5: sub r10, rcx
    r10 = v8932;

    // 0x142bc92b8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7967;

    // 0x142bc92c0: add r10, rax
    r10 = v8946;

    // 0x142bc92cd: mov rax, qword ptr [rbp - 0x130]
    rax = v4688;

    // 0x142bc92d4: imul rdx, rax
    rdx = t174;

    // 0x142bc92dc: add rdx, rax
    rdx = v8978;

    // 0x142bc92ed: mov r8, qword ptr [rbp - 0x60]
    r8 = v2818;

    // 0x142bc92fe: mov r11, r12
    r11 = v9018;

    // 0x142bc9304: mov r9, qword ptr [rbp - 0x58]
    r9 = v4701;

    // 0x142bc9308: add r9, r11
    r9 = v9030;

    // 0x142bc933a: mov rdx, r9
    rdx = v9032;

    // 0x142bc933d: imul rdi, r9
    rdi = v9032;

    // 0x142bc9344: sub rsi, rdi
    rsi = t175;

    // 0x142bc9351: add r9, rsi
    r9 = t176;

    // 0x142bc9358: mov rsi, r15
    rsi = v8940;

    // 0x142bc935b: or rsi, rcx
    rsi = v8962;

    // 0x142bc9361: sub rdx, r9
    rdx = v9148;

    // 0x142bc9379: add rdi, rcx
    rdi = v9105;

    // 0x142bc937c: add rdi, r9
    rdi = v9189;

    // 0x142bc937f: add rdi, rdx
    rdi = v9197;

    // 0x142bc9382: mov r15, qword ptr [rbp - 0x150]
    r15 = v3256;

    // 0x142bc9389: add r15, r11
    r15 = v9213;

    // 0x142bc938c: imul r15, qword ptr [rbp - 0x88]
    r15 = v9215;

    // 0x142bc9394: add rax, r15
    rax = t177;

    // 0x142bc9397: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3304;

    // 0x142bc939e: mov r8, rsi
    r8 = v9235;

    // 0x142bc93a1: sub r8, rax
    r8 = t178;

    // 0x142bc93a4: add r8, r12
    r8 = t179;

    // 0x142bc93b1: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7500;

    // 0x142bc93b5: mov rbx, rdx
    rbx = v9257;

    // 0x142bc93b8: xor rbx, r14
    rbx = v9255;

    // 0x142bc93bf: mov rcx, rbx
    rcx = v9268;

    // 0x142bc93c6: mov r9, rbx
    r9 = v9268;

    // 0x142bc93dd: xor rdx, rbx
    rdx = v9304;

    // 0x142bc93e4: mov rcx, rdx
    rcx = v9313;

    // 0x142bc93eb: mov rax, rdx
    rax = v9313;

    // 0x142bc941d: lea ecx, [rdx + rsi]
    rcx = t180;

    // 0x142bc9420: mov r12, qword ptr [rbp - 8]
    r12 = v7176;

    // 0x142bc9433: and ecx, esi
    rcx = t181;

    // 0x142bc9435: mov rax, rdx
    rax = v9375;

    // 0x142bc9446: seta r9b
    r9 = t182;

    // 0x142bc944a: mov r14, qword ptr [rbp - 0x148]
    r14 = v3452;

    // 0x142bc9451: add r14d, r9d
    r14 = t183;

    // 0x142bc9454: add eax, r14d
    rax = t183;

    // 0x142bc9457: and esi, eax
    rsi = t184;

    // 0x142bc9459: shl rax, 0x18
    rax = t185;

    // 0x142bc945d: or rcx, rax
    rcx = t186;

    // 0x142bc9464: add edx, dword ptr [rbp - 0xd8]
    rdx = t187;

    // 0x142bc946e: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2673;

    // 0x142bc9475: mov rbx, qword ptr [rbp - 0x20]
    rbx = v8114;

    // 0x142bc947c: mov rbx, qword ptr [rbp - 0x68]
    rbx = v8224;

    // 0x142bc9488: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v8529;

    // 0x142bc9493: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v8560;

    // 0x142bc94a8: mov r10, qword ptr [rbp - 0x78]
    r10 = v8988;

    // 0x142bc94b3: seta al
    rax = t188;

    // 0x142bc94bd: mov rdi, rsi
    rdi = v9518;

    // 0x142bc94c9: sete sil
    rsi = t189;

    // 0x142bc94cd: and esi, r9d
    rsi = t190;

    // 0x142bc94d0: or esi, eax
    rsi = t191;

    // 0x142bc94d2: add esi, edx
    rsi = t192;

    // 0x142bc94de: and rcx, rax
    rcx = t193;

    // 0x142bc94e1: shl rsi, 0x30
    rsi = t194;

    // 0x142bc94e5: or rcx, rsi
    rcx = t195;

    // 0x142bc94f2: imul rax, rcx
    rax = t196;

    // 0x142bc94f6: sub r11, r12
    r11 = v9022;

    // 0x142bc94f9: sub r11, r15
    r11 = t197;

    // 0x142bc94fc: add r11, rax
    r11 = t198;

    // 0x142bc94ff: add r15, qword ptr [rbp - 0x60]
    r15 = v9223;

    // 0x142bc9503: sub r8, r12
    r8 = v9247;

    // 0x142bc9506: add r15, r12
    r15 = v9716;

    // 0x142bc9509: mov r12, qword ptr [rbp - 0x48]
    r12 = v7810;

    // 0x142bc9511: sub r8, r11
    r8 = v9724;

    // 0x142bc9514: add r15, r11
    r15 = v9732;

    // 0x142bc9517: mov r13, qword ptr [rbp - 0x38]
    r13 = v7967;

    // 0x142bc951f: add r15, r8
    r15 = v9754;

    // 0x142bc953a: mov r11, qword ptr [rbp - 0x10]
    r11 = v6659;

    // 0x142bc9542: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6688;

    // 0x142bc9549: sub rdx, rcx
    rdx = v9803;

    // 0x142bc9559: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6746;

    // 0x142bc955d: imul rax, rbx
    rax = v9815;

    // 0x142bc9561: add rax, rcx
    rax = v9825;

    // 0x142bc9564: mov rsi, rax
    rsi = v9829;

    // 0x142bc956a: mov r9, qword ptr [rbp - 0x30]
    r9 = v5119;

    // 0x142bc956e: imul rsi, r9
    rsi = v9839;

    // 0x142bc9572: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6827;

    // 0x142bc958c: mov r15, qword ptr [rbp - 0x40]
    r15 = v3193;

    // 0x142bc9590: imul rdi, r15
    rdi = v9873;

    // 0x142bc959f: mov r10, qword ptr [rbp - 8]
    r10 = v7176;

    // 0x142bc95a7: mov r8, qword ptr [rbp - 0x28]
    r8 = v7861;

    // 0x142bc95b4: sub r8, rcx
    r8 = v9923;

    // 0x142bc95b7: mov r14, r8
    r14 = v9931;

    // 0x142bc95c7: mov r14, qword ptr [rbp - 0xa8]
    r14 = v7985;

    // 0x142bc95ce: sub r14, rax
    r14 = t199;

    // 0x142bc95d1: sub r14, rsi
    r14 = t200;

    // 0x142bc95d4: sub r14, rdi
    r14 = t201;

    // 0x142bc95db: sub r14, rcx
    r14 = v9969;

    // 0x142bc95de: sub r14, r8
    r14 = v9981;

    // 0x142bc95eb: add rsi, r14
    rsi = t202;

    // 0x142bc95f5: add rax, rcx
    rax = v10015;

    // 0x142bc95f8: add rax, r8
    rax = v10023;

    // 0x142bc9608: mov r14, r13
    r14 = v9762;

    // 0x142bc960f: add rcx, rsi
    rcx = v10041;

    // 0x142bc9612: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2673;

    // 0x142bc962e: add rcx, qword ptr [rbp - 0x140]
    rcx = v4662;

    // 0x142bc964d: add rax, rdx
    rax = v10096;

    // 0x142bc9650: imul rax, rbx
    rax = v10098;

    // 0x142bc9657: mov rsi, r9
    rsi = v9847;

    // 0x142bc965a: imul rsi, rdx
    rsi = v10110;

    // 0x142bc9661: mov r9, rsi
    r9 = v10120;

    // 0x142bc966e: add rsi, rdx
    rsi = v10134;

    // 0x142bc9671: imul rsi, r15
    rsi = v10136;

    // 0x142bc967c: sub rdx, r10
    rdx = v10148;

    // 0x142bc9697: sub rdx, rdi
    rdx = v10160;

    // 0x142bc96b4: add rax, r10
    rax = v10228;

    // 0x142bc96b7: add rax, rdi
    rax = v10236;

    // 0x142bc96ba: add rax, r8
    rax = v10244;

    // 0x142bc96ce: mov r12, r13
    r12 = v10063;

    // 0x142bc96d8: pop rbp
    rbp = v2057;

    // 0x1418eb167: mov rbp, rsp
    rbp = v10293;

    // 0x1418eb171: mov rax, qword ptr [r12]
    rax = v9520;

    // 0x1418eb17c: mov rax, qword ptr [r12 + 8]
    rax = v9533;

    // 0x1418eb188: mov rax, qword ptr [r12 + 0x30]
    rax = v8509;

    // 0x1418eb194: mov rdi, qword ptr [r12 + 0x198]
    rdi = v10055;

    // 0x1418eb1ce: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1418eb1dd: mov rcx, r11
    rcx = v10400;

    // 0x1418eb1e3: mov rdx, rcx
    rdx = v10404;

    // 0x1418eb1f6: mov rdx, qword ptr [r12 + 0x48]
    rdx = v9557;

    // 0x1418eb210: add rax, rsi
    rax = v10449;

    // 0x1418eb213: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x1418eb218: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1418eb227: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1418eb236: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v9570;

    // 0x1418eb245: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v8968;

    // 0x1418eb254: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v9594;

    // 0x1418eb263: mov rdx, qword ptr [r12 + 0x120]
    rdx = v9205;

    // 0x1418eb272: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1418eb281: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1418eb290: mov rdx, qword ptr [r12 + 0x170]
    rdx = v9768;

    // 0x1418eb2d7: add rax, rdx
    rax = v10641;

    // 0x1418eb2fe: mov r10, rax
    r10 = v10681;

    // 0x1418eb312: imul rax, r8
    rax = t203;

    // 0x1418eb316: mov r9, r8
    r9 = v10476;

    // 0x1418eb320: mov rdx, rax
    rdx = v10703;

    // 0x1418eb33c: imul rax, rsi
    rax = t204;

    // 0x1418eb347: mov rsi, rax
    rsi = v10752;

    // 0x1418eb34a: shl rsi, cl
    rsi = t205;

    // 0x1418eb34d: lea rax, [rsi + rdx]
    rax = t206;

    // 0x1418eb358: mov r13, rsi
    r13 = v10769;

    // 0x1418eb35b: mov rsi, rax
    rsi = v10776;

    // 0x1418eb35e: sub rsi, r11
    rsi = t207;

    // 0x1418eb372: lea rcx, [rsi + rax]
    rcx = t208;

    // 0x1418eb37a: mov rax, qword ptr [rcx + r11]
    rax = v6827;

    // 0x1418eb388: mov r8, rax
    r8 = v10828;

    // 0x1418eb392: mov rcx, r8
    rcx = v10841;

    // 0x1418eb399: mov rdx, r8
    rdx = v10841;

    // 0x1418eb3b4: mov r8, rax
    r8 = v10828;

    // 0x1418eb3b7: mov r11, rax
    r11 = v10828;

    // 0x1418eb3c1: mov rcx, r8
    rcx = v10894;

    // 0x1418eb3c8: mov r10, r8
    r10 = v10894;

    // 0x1418eb3fa: mov rdi, r11
    rdi = v10885;

    // 0x1418eb3fd: mov r14, r11
    r14 = v10885;

    // 0x1418eb40e: mov rcx, rdi
    rcx = v10985;

    // 0x1418eb415: mov r8, rdi
    r8 = v10985;

    // 0x1418eb429: mov r11, r10
    r11 = v10930;

    // 0x1418eb451: imul rdx, r9
    rdx = t209;

    // 0x1418eb45c: add rdx, rcx
    rdx = t210;

    // 0x1418eb45f: mov rdi, rdx
    rdi = v11073;

    // 0x1418eb462: sub rdi, r13
    rdi = t211;

    // 0x1418eb467: mov rcx, r10
    rcx = v11047;

    // 0x1418eb47a: mov r9, r14
    r9 = v10965;

    // 0x1418eb484: mov rcx, r9
    rcx = v11120;

    // 0x1418eb48b: mov r10, r9
    r10 = v11120;

    // 0x1418eb4c8: add rdi, rsi
    rdi = v10793;

    // 0x1418eb4e8: mov rdi, rsi
    rdi = v11238;

    // 0x1418eb4f2: mov rcx, rdi
    rcx = v11251;

    // 0x1418eb4f9: mov r8, rdi
    r8 = v11251;

    // 0x1418eb510: mov r11, rsi
    r11 = v11238;

    // 0x1418eb51a: mov rcx, r11
    rcx = v11298;

    // 0x1418eb521: mov rdi, r11
    rdi = v11298;

    // 0x1418eb543: mov r10, rsi
    r10 = v11238;

    // 0x1418eb54d: mov rcx, r10
    rcx = v11360;

    // 0x1418eb554: mov r11, r10
    r11 = v11360;

    // 0x1418eb55b: shr r11, cl
    r11 = v11375;

    // 0x1418eb582: mov r9, rax
    r9 = v11418;

    // 0x1418eb58f: mov r8, qword ptr [rbp - 0x48]
    r8 = v10354;

    // 0x1418eb5aa: mov r10, rbx
    r10 = v11236;

    // 0x1418eb5b0: mov r11, rax
    r11 = v11461;

    // 0x1418eb5ba: add rdx, r8
    rdx = t212;

    // 0x1418eb5c4: sub rdx, r13
    rdx = t213;

    // 0x1418eb5e7: mov rcx, rsi
    rcx = v11545;

    // 0x1418eb5ee: mov r9, rsi
    r9 = v11545;

    // 0x1418eb627: mov rax, qword ptr [rbp - 0x160]
    rax = v10776;

    // 0x1418eb62e: lea rdx, [rax + r11]
    rdx = t214;

    // 0x1418eb63c: add rdx, rax
    rdx = t215;

    // 0x1418eb63f: add rdx, rcx
    rdx = v11647;

    // 0x1418eb64c: imul rax, qword ptr [rbp - 0xe8]
    rax = t216;

    // 0x1418eb65b: add r13, rax
    r13 = t217;

    // 0x1418eb66c: sub r13, r11
    r13 = t218;

    // 0x1418eb66f: add r13, qword ptr [rbp - 0x40]
    r13 = t219;

    // 0x1418eb67c: mov r14, r10
    r14 = v11459;

    // 0x1418eb689: mov r8, rax
    r8 = v11721;

    // 0x1418eb693: mov rcx, r8
    rcx = v11736;

    // 0x1418eb69a: mov rdx, r8
    rdx = v11736;

    // 0x1418eb6b1: mov r10, rax
    r10 = v11721;

    // 0x1418eb6bb: mov rcx, r10
    rcx = v11783;

    // 0x1418eb6c2: mov r8, r10
    r8 = v11783;

    // 0x1418eb6e4: mov r9, rax
    r9 = v11721;

    // 0x1418eb6ee: mov rcx, r9
    rcx = v11845;

    // 0x1418eb6f5: mov r10, r9
    r10 = v11845;

    // 0x1418eb6fc: shr r10, cl
    r10 = v11860;

    // 0x1418eb747: mov rcx, rax
    rcx = v11954;

    // 0x1418eb74e: mov r9, rax
    r9 = v11954;

    // 0x1418eb790: mov r8, qword ptr [rbp - 0xd8]
    r8 = v10885;

    // 0x1418eb797: mov rsi, r8
    rsi = v12052;

    // 0x1418eb7a1: mov rcx, rsi
    rcx = v12063;

    // 0x1418eb7a8: mov rdi, rsi
    rdi = v12063;

    // 0x1418eb7c3: mov rcx, r8
    rcx = v12101;

    // 0x1418eb7ca: mov r9, r8
    r9 = v12101;

    // 0x1418eb816: mov r14, qword ptr [rbp - 0x120]
    r14 = v10752;

    // 0x1418eb81d: mov r15d, r14d
    r15 = t220;

    // 0x1418eb820: and r15d, ecx
    r15 = t221;

    // 0x1418eb828: mov edi, r14d
    rdi = t222;

    // 0x1418eb82b: and edi, ebx
    rdi = t223;

    // 0x1418eb83f: mov r9d, edi
    r9 = t223;

    // 0x1418eb845: shr r15d, 0xc
    r15 = t224;

    // 0x1418eb88c: add r11, r13
    r11 = v11910;

    // 0x1418eb89f: mov rax, qword ptr [rbp - 0xe0]
    rax = v11665;

    // 0x1418eb8a6: lea edx, [rsi + rax]
    rdx = t225;

    // 0x1418eb8a9: and edx, r9d
    rdx = t226;

    // 0x1418eb8b0: lea r12d, [rax + rsi]
    r12 = t227;

    // 0x1418eb8b4: add r12d, 8
    r12 = t228;

    // 0x1418eb8b8: and r12d, r9d
    r12 = t229;

    // 0x1418eb8bb: mov rdx, rax
    rdx = v12433;

    // 0x1418eb8be: shr rdx, 0x18
    rdx = t230;

    // 0x1418eb8c2: mov r11, rdx
    r11 = v12479;

    // 0x1418eb8da: mov rsi, r14
    rsi = v12226;

    // 0x1418eb8dd: shr rsi, 0x18
    rsi = t231;

    // 0x1418eb8e1: mov r13d, esi
    r13 = t232;

    // 0x1418eb8e4: and r13d, ecx
    r13 = t233;

    // 0x1418eb8ed: and esi, r14d
    rsi = t234;

    // 0x1418eb904: lea eax, [r11 + rdx]
    rax = t235;

    // 0x1418eb908: add eax, r9d
    rax = t235;

    // 0x1418eb90b: mov rdx, qword ptr [rbp - 0x20]
    rdx = v12206;

    // 0x1418eb929: mov r9d, dword ptr [rbp - 0x28]
    r9 = t223;

    // 0x1418eb92d: imul edx, r9d
    rdx = t236;

    // 0x1418eb93b: imul edx, r15d
    rdx = t237;

    // 0x1418eb945: shl edx, 0xc
    rdx = t238;

    // 0x1418eb952: imul ecx, r9d
    rcx = t239;

    // 0x1418eb95c: mov r9d, ecx
    r9 = t239;

    // 0x1418eb95f: shl r9d, 0xc
    r9 = t240;

    // 0x1418eb96e: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v12337;

    // 0x1418eb993: mov ecx, r13d
    rcx = t233;

    // 0x1418eb996: shr ecx, 0xc
    rcx = t241;

    // 0x1418eb9bf: mov rcx, qword ptr [rbp - 0x128]
    rcx = v12371;

    // 0x1418eb9df: seta bl
    rbx = t242;

    // 0x1418eb9e2: mov rcx, qword ptr [rbp - 0x98]
    rcx = v12640;

    // 0x1418eb9e9: add ecx, r10d
    rcx = t236;

    // 0x1418eb9f2: add eax, ecx
    rax = t243;

    // 0x1418eb9fe: add eax, ecx
    rax = t243;

    // 0x1418eba00: mov rcx, qword ptr [rbp - 0x78]
    rcx = v12670;

    // 0x1418eba04: add ecx, edi
    rcx = t238;

    // 0x1418eba06: add ecx, r9d
    rcx = t244;

    // 0x1418eba0f: add eax, ecx
    rax = t245;

    // 0x1418eba11: add eax, r14d
    rax = t245;

    // 0x1418eba14: add eax, esi
    rax = t245;

    // 0x1418eba16: add eax, ebx
    rax = t246;

    // 0x1418eba18: mov esi, eax
    rsi = t246;

    // 0x1418eba21: and esi, r11d
    rsi = t247;

    // 0x1418eba30: setb cl
    rcx = t248;

    // 0x1418eba33: lea r9d, [rax + rcx]
    r9 = t249;

    // 0x1418eba37: mov r14, r9
    r14 = v13056;

    // 0x1418eba3a: shl r14, 0x18
    r14 = t250;

    // 0x1418eba3e: or r12, r14
    r12 = t251;

    // 0x1418eba41: mov r14, qword ptr [rbp - 0xe0]
    r14 = v11665;

    // 0x1418eba48: shr r14, 0x30
    r14 = t252;

    // 0x1418eba4c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v12479;

    // 0x1418eba50: add edx, ebx
    rdx = t253;

    // 0x1418eba5a: sete al
    rax = t254;

    // 0x1418eba5d: and eax, ebx
    rax = t255;

    // 0x1418eba5f: mov rdx, qword ptr [rbp - 0x130]
    rdx = v12508;

    // 0x1418eba66: mov rdi, qword ptr [rbp - 0x118]
    rdi = v12555;

    // 0x1418eba6f: add edx, dword ptr [rbp - 0xc8]
    rdx = t236;

    // 0x1418eba75: add edx, dword ptr [rbp - 0xc4]
    rdx = t236;

    // 0x1418eba7b: add edx, dword ptr [rbp - 0xc0]
    rdx = t256;

    // 0x1418eba81: add edx, dword ptr [rbp - 0x14]
    rdx = t256;

    // 0x1418eba84: add edx, dword ptr [rbp - 0x70]
    rdx = t256;

    // 0x1418eba8d: mov edi, edx
    rdi = t256;

    // 0x1418eba8f: and edi, r8d
    rdi = t257;

    // 0x1418eba9c: seta dl
    rdx = t258;

    // 0x1418eba9f: or edx, eax
    rdx = t259;

    // 0x1418ebaa1: add edx, r14d
    rdx = t260;

    // 0x1418ebab1: sete al
    rax = t261;

    // 0x1418ebab4: and eax, ecx
    rax = t262;

    // 0x1418ebabd: mov rdx, qword ptr [rbp - 0x120]
    rdx = v10752;

    // 0x1418ebac4: mov r8, rdx
    r8 = v13275;

    // 0x1418ebac7: shr r8, 0x30
    r8 = t263;

    // 0x1418ebacb: mov r11d, r8d
    r11 = t264;

    // 0x1418ebad3: and r11d, eax
    r11 = t265;

    // 0x1418ebad6: mov rbx, qword ptr [rbp - 0x20]
    rbx = v12206;

    // 0x1418ebae0: imul eax, dword ptr [rbp - 0x28]
    rax = t266;

    // 0x1418ebae7: shr r8d, 0xc
    r8 = t267;

    // 0x1418ebafe: mov eax, dword ptr [rbp - 0x50]
    rax = t241;

    // 0x1418ebb07: imul eax, dword ptr [rbp - 0xf8]
    rax = t268;

    // 0x1418ebb14: mov rax, qword ptr [rbp - 0xf0]
    rax = v12546;

    // 0x1418ebb1b: imul esi, eax
    rsi = t269;

    // 0x1418ebb26: imul edi, eax
    rdi = t270;

    // 0x1418ebb2c: imul esi, r15d
    rsi = t271;

    // 0x1418ebb4c: mov rax, rbx
    rax = v13301;

    // 0x1418ebb4f: imul r15d, eax
    r15 = t272;

    // 0x1418ebb56: imul eax, edx
    rax = t273;

    // 0x1418ebb5d: mov rdx, qword ptr [rbp - 0x118]
    rdx = v12555;

    // 0x1418ebb64: mov rsi, qword ptr [rbp - 0x180]
    rsi = v12818;

    // 0x1418ebb89: mov rdx, qword ptr [rbp - 0x78]
    rdx = v12670;

    // 0x1418ebb8d: add edx, dword ptr [rbp - 0x98]
    rdx = t274;

    // 0x1418ebb93: mov r14d, edx
    r14 = t274;

    // 0x1418ebb9b: and r14d, edi
    r14 = t275;

    // 0x1418ebba5: mov rcx, qword ptr [rbp - 0x190]
    rcx = v12717;

    // 0x1418ebbac: lea edi, [rdx + rcx]
    rdi = t276;

    // 0x1418ebbaf: and edi, eax
    rdi = t277;

    // 0x1418ebbc9: add r10d, edx
    r10 = t274;

    // 0x1418ebbcc: add r10d, ecx
    r10 = t278;

    // 0x1418ebbcf: add r10d, dword ptr [rbp - 0x14]
    r10 = t278;

    // 0x1418ebbd3: add r10d, dword ptr [rbp - 0x70]
    r10 = t278;

    // 0x1418ebbdc: and r10d, ebx
    r10 = t279;

    // 0x1418ebbe4: seta bl
    rbx = t280;

    // 0x1418ebbea: add r8d, dword ptr [rbp - 0x58]
    r8 = t270;

    // 0x1418ebbee: add r15d, dword ptr [rbp - 0x50]
    r15 = t281;

    // 0x1418ebbf2: add r15d, dword ptr [rbp - 0x20]
    r15 = t282;

    // 0x1418ebbf6: add r15d, r8d
    r15 = t283;

    // 0x1418ebbfd: add r9d, dword ptr [rbp - 0xf8]
    r9 = t271;

    // 0x1418ebc04: add r13d, dword ptr [rbp - 0x30]
    r13 = t269;

    // 0x1418ebc08: add r13d, dword ptr [rbp - 0x80]
    r13 = t269;

    // 0x1418ebc0c: add r13d, r9d
    r13 = t284;

    // 0x1418ebc0f: mov eax, dword ptr [rbp - 0xbc]
    rax = t285;

    // 0x1418ebc15: add eax, dword ptr [rbp - 0x28]
    rax = t286;

    // 0x1418ebc18: add eax, r13d
    rax = t287;

    // 0x1418ebc1b: add eax, dword ptr [rbp - 0x88]
    rax = t288;

    // 0x1418ebc21: shl r15d, 0xc
    r15 = t289;

    // 0x1418ebc2c: adc eax, dword ptr [rbp - 0xf0]
    rax = t290;

    // 0x1418ebc39: adc r13d, eax
    r13 = t291;

    // 0x1418ebc3c: add r13d, r15d
    r13 = t292;

    // 0x1418ebc45: adc r13d, ebx
    r13 = t293;

    // 0x1418ebc56: and r12, rax
    r12 = t294;

    // 0x1418ebc59: mov rax, qword ptr [rbp - 0x198]
    rax = v12390;

    // 0x1418ebc60: add rax, rbp
    rax = v10305;

    // 0x1418ebc69: sub r12, rax
    r12 = t295;

    // 0x1418ebc6c: mov rax, qword ptr [rbp - 0x10]
    rax = v13221;

    // 0x1418ebc70: add eax, r13d
    rax = t296;

    // 0x1418ebc77: mov rcx, qword ptr [rbp - 0x178]
    rcx = v13257;

    // 0x1418ebc7e: add ecx, eax
    rcx = t297;

    // 0x1418ebc80: shl rcx, 0x30
    rcx = t298;

    // 0x1418ebc84: add r12, rcx
    r12 = t299;

    // 0x1418ebc87: mov r14, qword ptr [rbp - 0x68]
    r14 = v11191;

    // 0x1418ebc8f: add r12, qword ptr [rbp - 0x1a0]
    r12 = v12405;

    // 0x1418ebc96: mov r13, qword ptr [rbp - 0x38]
    r13 = v10396;

    // 0x1418ebca5: mov rdx, qword ptr [r12 + rax]
    rdx = v6827;

    // 0x1418ebcb3: mov rdi, rdx
    rdi = v13989;

    // 0x1418ebcbd: mov rcx, rdi
    rcx = v14002;

    // 0x1418ebcc4: mov rax, rdi
    rax = v14002;

    // 0x1418ebcdf: mov r8, rdx
    r8 = v13989;

    // 0x1418ebce9: mov rcx, r8
    rcx = v14053;

    // 0x1418ebcf0: mov rdi, r8
    rdi = v14053;

    // 0x1418ebd1b: mov rsi, rdx
    rsi = v13989;

    // 0x1418ebd25: mov rcx, rsi
    rcx = v14120;

    // 0x1418ebd2c: mov r9, rsi
    r9 = v14120;

    // 0x1418ebd57: imul rax, qword ptr [rbp - 0xe8]
    rax = t300;

    // 0x1418ebd66: lea rsi, [rax + r15]
    rsi = t301;

    // 0x1418ebd6a: mov r9, rsi
    r9 = v14184;

    // 0x1418ebd6d: mov r12, qword ptr [rbp - 0x100]
    r12 = v10789;

    // 0x1418ebd74: sub r9, r12
    r9 = t302;

    // 0x1418ebd90: mov rcx, rdx
    rcx = v14223;

    // 0x1418ebd97: mov r10, rdx
    r10 = v14223;

    // 0x1418ebdc4: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v11601;

    // 0x1418ebdd7: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v12003;

    // 0x1418ebdea: mov rcx, rdx
    rcx = v14332;

    // 0x1418ebded: or rcx, r8
    rcx = v14339;

    // 0x1418ebdf0: imul rcx, r9
    rcx = v14190;

    // 0x1418ebdf4: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v13007;

    // 0x1418ebdfb: shl rdi, 0x18
    rdi = t303;

    // 0x1418ebdff: mov r10, qword ptr [rbp - 0x40]
    r10 = v12439;

    // 0x1418ebe03: or r10, rdi
    r10 = t304;

    // 0x1418ebe06: mov rdi, qword ptr [rbp - 0x10]
    rdi = v13922;

    // 0x1418ebe0a: shl rdi, 0x30
    rdi = t305;

    // 0x1418ebe18: and r10, r9
    r10 = t306;

    // 0x1418ebe1b: or r10, rdi
    r10 = t307;

    // 0x1418ebe22: mov rdi, rax
    rdi = v14178;

    // 0x1418ebe25: sub rdi, r12
    rdi = t308;

    // 0x1418ebe28: sub rdi, rcx
    rdi = t309;

    // 0x1418ebe2b: mov r9, r15
    r9 = v14182;

    // 0x1418ebe2e: sub r9, r10
    r9 = t310;

    // 0x1418ebe35: add r9, r10
    r9 = v14388;

    // 0x1418ebe38: add r9, rdi
    r9 = t311;

    // 0x1418ebe3b: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v11680;

    // 0x1418ebe49: sub rdi, r10
    rdi = t312;

    // 0x1418ebe4c: add rdi, rcx
    rdi = t313;

    // 0x1418ebe53: add rdi, r9
    rdi = v14466;

    // 0x1418ebe69: mov rbx, rdi
    rbx = v14490;

    // 0x1418ebe73: mov rcx, rbx
    rcx = v14503;

    // 0x1418ebe7a: mov r10, rbx
    r10 = v14503;

    // 0x1418ebe8e: mov r15, rdi
    r15 = v14490;

    // 0x1418ebe98: mov rcx, r15
    rcx = v14543;

    // 0x1418ebe9f: mov r9, r15
    r9 = v14543;

    // 0x1418ebed1: mov rbx, rdi
    rbx = v14490;

    // 0x1418ebedb: mov rcx, rbx
    rcx = v14621;

    // 0x1418ebee2: mov r14, rbx
    r14 = v14621;

    // 0x1418ebf03: mov r14, qword ptr [rbp - 0x1c8]
    r14 = v11440;

    // 0x1418ebf0a: add rsi, r14
    rsi = t314;

    // 0x1418ebf0d: sub rsi, r12
    rsi = t315;

    // 0x1418ebf29: mov rcx, rdi
    rcx = v14720;

    // 0x1418ebf30: mov r11, rdi
    r11 = v14720;

    // 0x1418ebf5c: or rdx, rdi
    rdx = v14332;

    // 0x1418ebf5f: imul rdx, rsi
    rdx = v14687;

    // 0x1418ebf63: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v11665;

    // 0x1418ebf6a: mov rsi, qword ptr [rbp - 0x128]
    rsi = v12371;

    // 0x1418ebf71: add ecx, esi
    rcx = t316;

    // 0x1418ebf73: add ecx, 2
    rcx = t317;

    // 0x1418ebf7b: and ecx, esi
    rcx = t318;

    // 0x1418ebf82: setb sil
    rsi = t319;

    // 0x1418ebf86: mov r9, qword ptr [rbp - 0xd0]
    r9 = v13007;

    // 0x1418ebf8d: add r9d, esi
    r9 = t320;

    // 0x1418ebf90: mov r8, r9
    r8 = v14863;

    // 0x1418ebf93: shl r8, 0x18
    r8 = t321;

    // 0x1418ebf97: or rcx, r8
    rcx = t322;

    // 0x1418ebfa4: sete r8b
    r8 = t323;

    // 0x1418ebfa8: and r8d, esi
    r8 = t324;

    // 0x1418ebfab: add r8d, dword ptr [rbp - 0x10]
    r8 = t325;

    // 0x1418ebfaf: shl r8, 0x30
    r8 = t326;

    // 0x1418ebfbd: and rcx, rsi
    rcx = t327;

    // 0x1418ebfc0: or rcx, r8
    rcx = t328;

    // 0x1418ebfc3: add rax, r14
    rax = t329;

    // 0x1418ebfcd: mov rsi, r8
    rsi = v14951;

    // 0x1418ebfd0: sub rsi, rcx
    rsi = t330;

    // 0x1418ebfd7: add rsi, rcx
    rsi = v14936;

    // 0x1418ebfda: sub rax, r12
    rax = t331;

    // 0x1418ebfdd: sub rax, rdx
    rax = t332;

    // 0x1418ebfe0: add rsi, rax
    rsi = t333;

    // 0x1418ebfe3: mov rax, qword ptr [rbp - 0x1d0]
    rax = v11461;

    // 0x1418ebfea: add rax, qword ptr [rbp - 0xb0]
    rax = t334;

    // 0x1418ebff1: add rax, rdx
    rax = t335;

    // 0x1418ebffe: add rax, rcx
    rax = t336;

    // 0x1418ec001: mov r13, qword ptr [rbp - 0x68]
    r13 = v11191;

    // 0x1418ec009: add rax, rsi
    rax = v15019;

    // 0x1418ec00c: mov rcx, rax
    rcx = v15033;

    // 0x1418ec01d: mov rdx, r8
    rdx = v14951;

    // 0x1418ec020: mov r12, qword ptr [rbp - 0x110]
    r12 = v10491;

    // 0x1418ec02a: mov rax, rdx
    rax = v15056;

    // 0x1418ec057: mov rbx, rax
    rbx = v15090;

    // 0x1418ec061: mov rcx, rbx
    rcx = v15103;

    // 0x1418ec068: mov r9, rbx
    r9 = v15103;

    // 0x1418ec07c: mov r15, rax
    r15 = v15090;

    // 0x1418ec086: mov rcx, r15
    rcx = v15143;

    // 0x1418ec08d: mov r10, r15
    r10 = v15143;

    // 0x1418ec0bf: mov rbx, rax
    rbx = v15090;

    // 0x1418ec0c9: mov rcx, rbx
    rcx = v15221;

    // 0x1418ec0d0: mov r14, rbx
    r14 = v15221;

    // 0x1418ec0f1: mov r9, r12
    r9 = v15054;

    // 0x1418ec117: mov rcx, rax
    rcx = v15314;

    // 0x1418ec11e: mov r14, rax
    r14 = v15314;

    // 0x1418ec153: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v11169;

    // 0x1418ec177: mov rcx, qword ptr [rbp - 0x60]
    rcx = v12032;

    // 0x1418ec19f: add rax, r8
    rax = v15488;

    // 0x1418ec1a2: mov r8, rax
    r8 = v15500;

    // 0x1418ec1af: mov rsi, qword ptr [rbp - 0x48]
    rsi = v10354;

    // 0x1418ec1da: add r10, rcx
    r10 = v15549;

    // 0x1418ec221: mov r9, qword ptr [rbp - 0x108]
    r9 = v10597;

    // 0x1418ec228: mov rsi, r9
    rsi = v15641;

    // 0x1418ec22b: xor rsi, rax
    rsi = v15639;

    // 0x1418ec232: mov rcx, rsi
    rcx = v15652;

    // 0x1418ec239: mov rdx, rsi
    rdx = v15652;

    // 0x1418ec250: mov rbx, r9
    rbx = v15641;

    // 0x1418ec253: xor rbx, r11
    rbx = v15688;

    // 0x1418ec25a: mov rcx, rbx
    rcx = v15699;

    // 0x1418ec261: mov rsi, rbx
    rsi = v15699;

    // 0x1418ec283: mov r11, r9
    r11 = v15641;

    // 0x1418ec286: xor r11, rax
    r11 = v15750;

    // 0x1418ec28d: mov rcx, r11
    rcx = v15761;

    // 0x1418ec294: mov rbx, r11
    rbx = v15761;

    // 0x1418ec2c2: mov rax, qword ptr [rbp - 0x38]
    rax = v10396;

    // 0x1418ec2d4: or rsi, rcx
    rsi = v15792;

    // 0x1418ec2e4: mov r11, r9
    r11 = v15641;

    // 0x1418ec2e7: xor r11, rsi
    r11 = v15863;

    // 0x1418ec2ee: mov rcx, r11
    rcx = v15874;

    // 0x1418ec2f5: mov rbx, r11
    rbx = v15874;

    // 0x1418ec34f: mov rdi, rcx
    rdi = v16002;

    // 0x1418ec378: mov r13, rdi
    r13 = v16011;

    // 0x1418ec3e5: mov rdx, rdi
    rdx = v16257;

    // 0x1418ec3e8: xor rdx, rax
    rdx = v16264;

    // 0x1418ec3ef: mov rcx, rdx
    rcx = v16275;

    // 0x1418ec3f6: mov r14, rdx
    r14 = v16275;

    // 0x1418ec411: mov rdx, rdi
    rdx = v16257;

    // 0x1418ec414: xor rdx, rax
    rdx = v16315;

    // 0x1418ec41b: mov rcx, rdx
    rcx = v16326;

    // 0x1418ec422: mov rbx, rdx
    rbx = v16326;

    // 0x1418ec440: mov r13, rdi
    r13 = v16257;

    // 0x1418ec443: xor r13, rdx
    r13 = v16373;

    // 0x1418ec44a: mov rcx, r13
    rcx = v16384;

    // 0x1418ec451: mov rsi, r13
    rsi = v16384;

    // 0x1418ec492: mov r14, rdi
    r14 = v16257;

    // 0x1418ec495: xor r14, rsi
    r14 = v16469;

    // 0x1418ec49c: mov rcx, r14
    rcx = v16480;

    // 0x1418ec4a3: mov r13, r14
    r13 = v16480;

    // 0x1418ec4b4: mov rcx, qword ptr [rbp - 0x20]
    rcx = v15828;

    // 0x1418ec4b8: mov rcx, qword ptr [rcx + r8]
    rcx = v6827;

    // 0x1418ec4c3: mov rcx, qword ptr [r10 + r8]
    rcx = v6827;

    // 0x1418ec4e5: or r14, rax
    r14 = v16415;

    // 0x1418ec4ea: or rdx, r14
    rdx = v16566;

    // 0x1418ec4f4: or r11, rax
    r11 = v15940;

    // 0x1418ec4f7: imul r11, qword ptr [rbp - 0x78]
    r11 = v15620;

    // 0x1418ec50d: mov r15, qword ptr [rbp - 0x48]
    r15 = v10354;

    // 0x1418ec514: mov rsi, qword ptr [rbp - 0x58]
    rsi = v15591;

    // 0x1418ec518: mov rax, rsi
    rax = v16630;

    // 0x1418ec53f: add rax, rdx
    rax = v16662;

    // 0x1418ec553: mov r8, rcx
    r8 = v16684;

    // 0x1418ec556: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v10681;

    // 0x1418ec58b: add r12, rcx
    r12 = v16747;

    // 0x1418ec58e: mov r11, qword ptr [rbp - 0x38]
    r11 = v10396;

    // 0x1418ec596: mov r13, qword ptr [rax + r8]
    r13 = v8560;

    // 0x1418ec59a: mov rax, r13
    rax = v16769;

    // 0x1418ec59d: mov r10, qword ptr [rbp - 0x1f8]
    r10 = v10478;

    // 0x1418ec5a4: and rax, r10
    rax = t337;

    // 0x1418ec5a7: add rax, rax
    rax = t338;

    // 0x1418ec5aa: lea rcx, [r10 + r13]
    rcx = t339;

    // 0x1418ec5ae: mov rdx, rcx
    rdx = v16790;

    // 0x1418ec5b1: sub rcx, rax
    rcx = t340;

    // 0x1418ec5b4: mov rsi, r13
    rsi = v16769;

    // 0x1418ec5be: shr rsi, 0x23
    rsi = t341;

    // 0x1418ec5c2: mov rax, r10
    rax = v16773;

    // 0x1418ec5c5: shr r10, 0x23
    r10 = t342;

    // 0x1418ec5c9: and r10d, esi
    r10 = t343;

    // 0x1418ec5da: mov r9, r13
    r9 = v16769;

    // 0x1418ec5dd: and r9, rsi
    r9 = t344;

    // 0x1418ec5e0: and rdx, rsi
    rdx = t345;

    // 0x1418ec5e3: shr r13, 0x24
    r13 = t346;

    // 0x1418ec5e7: shr rax, 0x24
    rax = t347;

    // 0x1418ec5ee: adc eax, r13d
    rax = t348;

    // 0x1418ec5f1: and rcx, rsi
    rcx = t349;

    // 0x1418ec5f7: sbb eax, r10d
    rax = t350;

    // 0x1418ec5fa: shl rax, 0x24
    rax = t351;

    // 0x1418ec5fe: or rax, rcx
    rax = t352;

    // 0x1418ec615: sub rcx, rax
    rcx = t353;

    // 0x1418ec622: add r9, rcx
    r9 = t354;

    // 0x1418ec633: xor rdi, rdx
    rdi = v16969;

    // 0x1418ec63a: mov rcx, rdi
    rcx = v16978;

    // 0x1418ec641: mov rsi, rdi
    rsi = v16978;

    // 0x1418ec64b: add r9, rax
    r9 = v16923;

    // 0x1418ec671: mov r8, qword ptr [rbp - 0x10]
    r8 = v16456;

    // 0x1418ec67c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v15972;

    // 0x1418ec684: mov r14, qword ptr [rbp - 0x108]
    r14 = v10597;

    // 0x1418ec68b: or rcx, r14
    rcx = v17099;

    // 0x1418ec68e: mov rdx, rcx
    rdx = v17101;

    // 0x1418ec69e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v16082;

    // 0x1418ec6a6: or rcx, rdx
    rcx = v17121;

    // 0x1418ec6b6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v16230;

    // 0x1418ec6be: or rdx, rcx
    rdx = v17146;

    // 0x1418ec6cb: mov rbx, rdx
    rbx = v17153;

    // 0x1418ec6ce: xor rbx, r11
    rbx = v17160;

    // 0x1418ec6d5: mov rcx, rbx
    rcx = v17171;

    // 0x1418ec6dc: mov r10, rbx
    r10 = v17171;

    // 0x1418ec6f0: mov r15, rdx
    r15 = v17153;

    // 0x1418ec6f3: xor r15, rdi
    r15 = v17200;

    // 0x1418ec6fa: mov rcx, r15
    rcx = v17211;

    // 0x1418ec701: mov rsi, r15
    rsi = v17211;

    // 0x1418ec733: mov r11, rdx
    r11 = v17153;

    // 0x1418ec736: xor r11, r10
    r11 = v17278;

    // 0x1418ec73d: mov rcx, r11
    rcx = v17289;

    // 0x1418ec744: mov rbx, r11
    rbx = v17289;

    // 0x1418ec765: imul rax, r8
    rax = v17046;

    // 0x1418ec76b: or rcx, rdi
    rcx = v17271;

    // 0x1418ec77b: mov r10, rdx
    r10 = v17153;

    // 0x1418ec77e: xor r10, rdi
    r10 = v17365;

    // 0x1418ec785: mov rcx, r10
    rcx = v17376;

    // 0x1418ec78c: mov r11, r10
    r11 = v17376;

    // 0x1418ec793: shr r11, cl
    r11 = v17391;

    // 0x1418ec796: mov rcx, qword ptr [rbp - 0x90]
    rcx = v16718;

    // 0x1418ec7be: mov r8, rdi
    r8 = v17453;

    // 0x1418ec7cb: xor rdx, rdi
    rdx = v17457;

    // 0x1418ec7d2: mov rcx, rdx
    rcx = v17466;

    // 0x1418ec7d9: mov r9, rdx
    r9 = v17466;

    // 0x1418ec7e6: mov rbx, r8
    rbx = v17495;

    // 0x1418ec7fe: mov rcx, r9
    rcx = v17526;

    // 0x1418ec81b: mov r8, r14
    r8 = v17099;

    // 0x1418ec81e: xor r8, rdi
    r8 = v17564;

    // 0x1418ec825: mov rcx, r8
    rcx = v17575;

    // 0x1418ec82c: mov rsi, r8
    rsi = v17575;

    // 0x1418ec840: mov r10, r14
    r10 = v17099;

    // 0x1418ec843: xor r10, r9
    r10 = v17604;

    // 0x1418ec84a: mov rcx, r10
    rcx = v17615;

    // 0x1418ec851: mov r11, r10
    r11 = v17615;

    // 0x1418ec883: mov r9, r14
    r9 = v17099;

    // 0x1418ec886: xor r9, rdi
    r9 = v17682;

    // 0x1418ec88d: mov rcx, r9
    rcx = v17693;

    // 0x1418ec894: mov r10, r9
    r10 = v17693;

    // 0x1418ec8b5: imul rdx, rbx
    rdx = v17556;

    // 0x1418ec8cc: mov r9, r14
    r9 = v17099;

    // 0x1418ec8cf: xor r9, r8
    r9 = v17769;

    // 0x1418ec8d6: mov rcx, r9
    rcx = v17780;

    // 0x1418ec8dd: mov r10, r9
    r10 = v17780;

    // 0x1418ec915: mov r8, r14
    r8 = v17099;

    // 0x1418ec918: xor r8, rdi
    r8 = v17848;

    // 0x1418ec91f: mov rcx, r8
    rcx = v17859;

    // 0x1418ec926: mov r10, r8
    r10 = v17859;

    // 0x1418ec92d: shr r10, cl
    r10 = v17874;

    // 0x1418ec93d: sub r10, rdx
    r10 = v17899;

    // 0x1418ec95b: mov r10, qword ptr [rbp - 0x208]
    r10 = v10569;

    // 0x1418ec962: mov rdi, r10
    rdi = v17938;

    // 0x1418ec965: xor rdi, rsi
    rdi = t355;

    // 0x1418ec968: imul rdi, rsi
    rdi = t356;

    // 0x1418ec96c: mov rcx, rdi
    rcx = v17949;

    // 0x1418ec96f: shr rcx, 0x3c
    rcx = t357;

    // 0x1418ec973: mov rax, rdi
    rax = v17949;

    // 0x1418ec976: shr rax, 0x20
    rax = t358;

    // 0x1418ec97a: shr rax, cl
    rax = t359;

    // 0x1418ec97d: add r15, rdx
    r15 = v17906;

    // 0x1418ec980: xor rax, rdi
    rax = t360;

    // 0x1418ec983: imul rax, rsi
    rax = t361;

    // 0x1418ec991: mov rsi, r10
    rsi = v17938;

    // 0x1418ec994: xor rsi, rdx
    rsi = t362;

    // 0x1418ec997: imul rsi, rdx
    rsi = t363;

    // 0x1418ec99b: mov rcx, rsi
    rcx = v18008;

    // 0x1418ec99e: shr rcx, 0x3c
    rcx = t364;

    // 0x1418ec9a2: mov rdi, rsi
    rdi = v18008;

    // 0x1418ec9a5: shr rdi, 0x20
    rdi = t365;

    // 0x1418ec9a9: shr rdi, cl
    rdi = t366;

    // 0x1418ec9ac: xor rdi, rsi
    rdi = t367;

    // 0x1418ec9af: imul rdi, rdx
    rdi = t368;

    // 0x1418ec9b3: xor rdi, rax
    rdi = t369;

    // 0x1418ec9c0: xor rdx, rdi
    rdx = t370;

    // 0x1418ec9cd: mov rdi, r10
    rdi = v17938;

    // 0x1418ec9d0: xor rdi, rsi
    rdi = t371;

    // 0x1418ec9d3: imul rdi, rsi
    rdi = t372;

    // 0x1418ec9d7: mov rcx, rdi
    rcx = v18075;

    // 0x1418ec9da: shr rcx, 0x3c
    rcx = t373;

    // 0x1418ec9de: mov r8, rdi
    r8 = v18075;

    // 0x1418ec9e1: shr r8, 0x20
    r8 = t374;

    // 0x1418ec9e5: shr r8, cl
    r8 = t375;

    // 0x1418ec9e8: xor r8, rdi
    r8 = t376;

    // 0x1418ec9eb: imul r8, rsi
    r8 = t377;

    // 0x1418ec9ef: xor r8, rax
    r8 = t378;

    // 0x1418ec9fc: xor rdi, r8
    rdi = t379;

    // 0x1418eca09: mov r8, r10
    r8 = v17938;

    // 0x1418eca0c: xor r8, rsi
    r8 = t380;

    // 0x1418eca0f: imul r8, rsi
    r8 = t381;

    // 0x1418eca13: mov rcx, r8
    rcx = v18142;

    // 0x1418eca16: mov r10, r8
    r10 = v18142;

    // 0x1418eca19: shr rcx, 0x3c
    rcx = t382;

    // 0x1418eca1d: shr r8, 0x20
    r8 = t383;

    // 0x1418eca21: shr r8, cl
    r8 = t384;

    // 0x1418eca24: or rdi, rdx
    rdi = t385;

    // 0x1418eca27: xor r8, r10
    r8 = t386;

    // 0x1418eca2a: imul r8, rsi
    r8 = t387;

    // 0x1418eca2e: xor r8, rax
    r8 = t388;

    // 0x1418eca3b: xor rcx, r8
    rcx = t389;

    // 0x1418eca3e: mov r9, qword ptr [rbp - 0x48]
    r9 = v10354;

    // 0x1418eca45: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10396;

    // 0x1418eca56: sub rax, r15
    rax = v18218;

    // 0x1418eca5d: or rcx, rdi
    rcx = t390;

    // 0x1418eca65: setne bl
    rbx = t391;

    // 0x1418eca77: sub r8, r15
    r8 = v18257;

    // 0x1418eca7a: sub r8, rax
    r8 = v18259;

    // 0x1418eca7d: mov rsi, qword ptr [rbp - 0x68]
    rsi = v11191;

    // 0x1418eca91: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v10885;

    // 0x1418eca9f: mov rcx, rdi
    rcx = v18306;

    // 0x1418ecaa6: mov r10, rdi
    r10 = v18306;

    // 0x1418ecacd: mov rdi, rcx
    rdi = v18366;

    // 0x1418ecad4: mov rcx, r10
    rcx = v18346;

    // 0x1418ecad7: sub rcx, r15
    rcx = v18379;

    // 0x1418ecada: sub rcx, rax
    rcx = v18381;

    // 0x1418ecadd: sub rcx, r8
    rcx = v18389;

    // 0x1418ecaf1: sub rcx, rdx
    rcx = v18397;

    // 0x1418ecb01: add r15, qword ptr [rbp - 0x170]
    r15 = v10315;

    // 0x1418ecb08: add r15, rax
    r15 = v18437;

    // 0x1418ecb0b: add r15, r8
    r15 = v18445;

    // 0x1418ecb0e: add r15, rdx
    r15 = v18453;

    // 0x1418ecb15: mov r10, rdi
    r10 = v18373;

    // 0x1418ecb25: add r15, rsi
    r15 = v18477;

    // 0x1418ecb31: mov rdx, r9
    rdx = v18205;

    // 0x1418ecb4d: mov rax, qword ptr [rbp - 0x98]
    rax = v16513;

    // 0x1418ecb54: shr rax, cl
    rax = v18552;

    // 0x1418ecb57: mov rcx, qword ptr [rbp - 0x138]
    rcx = v10328;

    // 0x1418ecb5e: sub rcx, rax
    rcx = t392;

    // 0x1418ecb68: imul rcx, rsi
    rcx = v18563;

    // 0x1418ecb6c: add rcx, rax
    rcx = t393;

    // 0x1418ecb84: mov r8, qword ptr [rbp - 0x140]
    r8 = v10341;

    // 0x1418ecb8b: imul rdx, r8
    rdx = t394;

    // 0x1418ecb8f: mov r14, qword ptr [rbp - 0x30]
    r14 = v17495;

    // 0x1418ecb93: mov rax, r14
    rax = v18622;

    // 0x1418ecb96: or rax, r13
    rax = v18624;

    // 0x1418ecb9d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v17072;

    // 0x1418ecba4: imul rsi, r8
    rsi = v18616;

    // 0x1418ecbb2: mov rax, rsi
    rax = v18653;

    // 0x1418ecbb5: imul rax, rdi
    rax = t395;

    // 0x1418ecbb9: add rax, rdx
    rax = t396;

    // 0x1418ecbbc: imul rsi, rcx
    rsi = t397;

    // 0x1418ecbc4: imul rcx, r8
    rcx = t398;

    // 0x1418ecbc8: add rcx, rsi
    rcx = t399;

    // 0x1418ecbcb: add rcx, qword ptr [rbp - 0x88]
    rcx = t400;

    // 0x1418ecbd2: imul r8, rdi
    r8 = t401;

    // 0x1418ecbd6: add r8, rsi
    r8 = t402;

    // 0x1418ecbd9: mov rdx, rcx
    rdx = v18691;

    // 0x1418ecbe0: add rax, rdx
    rax = v18665;

    // 0x1418ecbe3: sub r8, rdx
    r8 = v18703;

    // 0x1418ecbe6: sub rcx, rdx
    rcx = v18691;

    // 0x1418ecbe9: mov rdx, r8
    rdx = v18725;

    // 0x1418ecbec: mov r9, rbx
    r9 = v18250;

    // 0x1418ecbf3: add rax, rdx
    rax = v18717;

    // 0x1418ecbf6: sub rcx, rdx
    rcx = v18733;

    // 0x1418ecbf9: sub r8, rdx
    r8 = v18725;

    // 0x1418ecbfc: mov rdi, qword ptr [rbp - 0x68]
    rdi = v18277;

    // 0x1418ecc04: add rax, rcx
    rax = v18749;

    // 0x1418ecc07: mov rdx, r8
    rdx = v18765;

    // 0x1418ecc0a: sub rdx, rcx
    rdx = v18787;

    // 0x1418ecc15: add rdx, rax
    rdx = v18779;

    // 0x1418ecc1f: mov rax, qword ptr [rbp - 0x218]
    rax = v10432;

    // 0x1418ecc26: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v11680;

    // 0x1418ecc2d: sub rcx, rax
    rcx = t403;

    // 0x1418ecc34: add rcx, rax
    rcx = v18831;

    // 0x1418ecc37: mov rsi, rcx
    rsi = v18847;

    // 0x1418ecc44: imul rax, qword ptr [rbp - 0xe8]
    rax = t404;

    // 0x1418ecc56: mov rdx, qword ptr [rbp - 0x100]
    rdx = v10789;

    // 0x1418ecc5d: imul rdx, rcx
    rdx = t405;

    // 0x1418ecc61: sub rax, rsi
    rax = t406;

    // 0x1418ecc64: add rax, rdx
    rax = t407;

    // 0x1418ecc6b: add rax, rsi
    rax = v18855;

    // 0x1418ecc6e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v14388;

    // 0x1418ecc72: mov rdx, rsi
    rdx = v18899;

    // 0x1418ecc75: imul rsi, rcx
    rsi = t408;

    // 0x1418ecc79: sub rdx, rax
    rdx = t409;

    // 0x1418ecc80: sub rsi, rax
    rsi = t410;

    // 0x1418ecc83: add rax, rdx
    rax = v18891;

    // 0x1418ecc86: sub rsi, rdx
    rsi = v18919;

    // 0x1418ecc8d: add rsi, rax
    rsi = v18927;

    // 0x1418ecc9e: mov rsi, qword ptr [rbp - 0x168]
    rsi = v10476;

    // 0x1418ecca5: imul rax, rsi
    rax = t411;

    // 0x1418eccb3: add rax, rcx
    rax = t412;

    // 0x1418eccb6: mov rdx, qword ptr [rbp - 0x20]
    rdx = v16587;

    // 0x1418eccba: mov r8, r14
    r8 = v18622;

    // 0x1418eccbd: or rdx, r14
    rdx = v18622;

    // 0x1418eccc4: or rdx, r13
    rdx = v18988;

    // 0x1418eccce: mov r14, r13
    r14 = v17841;

    // 0x1418eccd5: imul rax, rdx
    rax = v18976;

    // 0x1418ecce3: imul rdx, rsi
    rdx = t413;

    // 0x1418ecce7: sub rdx, rax
    rdx = t414;

    // 0x1418eccea: add rdx, rcx
    rdx = t415;

    // 0x1418eccf7: imul rcx, rsi
    rcx = t416;

    // 0x1418eccfb: add rax, rcx
    rax = t417;

    // 0x1418ecd08: add rbx, rax
    rbx = t418;

    // 0x1418ecd0b: mov r13, rdi
    r13 = v18773;

    // 0x1418ecd0e: or r13, r11
    r13 = v18211;

    // 0x1418ecd11: or r13, r9
    r13 = v18743;

    // 0x1418ecd18: add rbx, rdx
    rbx = v19079;

    // 0x1418ecd1b: mov r10, qword ptr [rbp - 0x48]
    r10 = v10354;

    // 0x1418ecd3a: mov rdx, qword ptr [rbp - 0x98]
    rdx = v16513;

    // 0x1418ecd47: mov rax, qword ptr [rbp - 0x148]
    rax = v10504;

    // 0x1418ecd4e: sub rax, rdx
    rax = t419;

    // 0x1418ecd51: imul rax, qword ptr [rbp - 0x38]
    rax = v19161;

    // 0x1418ecd56: add rax, rdx
    rax = t420;

    // 0x1418ecd6a: mov rsi, qword ptr [rbp - 0x108]
    rsi = v10597;

    // 0x1418ecd75: mov rcx, qword ptr [rbp - 0x10]
    rcx = v17072;

    // 0x1418ecd8b: add rdx, rax
    rdx = v19196;

    // 0x1418ecdb8: add rcx, rax
    rcx = v19222;

    // 0x1418ecdbb: add rdi, rax
    rdi = v19222;

    // 0x1418ecdc2: mov r8, qword ptr [rbp - 0x220]
    r8 = v10517;

    // 0x1418ecdcd: sub rsi, rcx
    rsi = v19260;

    // 0x1418ecde1: add r14, rdi
    r14 = v19276;

    // 0x1418ecde4: sub r14, rcx
    r14 = v19283;

    // 0x1418ecde7: sub r14, rsi
    r14 = v19291;

    // 0x1418ece05: add r14, rdi
    r14 = v19246;

    // 0x1418ece08: add rdx, rcx
    rdx = v19254;

    // 0x1418ece0b: sub r14, rcx
    r14 = v19323;

    // 0x1418ece0e: add rdx, rsi
    rdx = v19270;

    // 0x1418ece11: sub r14, rsi
    r14 = v19339;

    // 0x1418ece14: mov rcx, rax
    rcx = v19309;

    // 0x1418ece1f: add rdx, rcx
    rdx = v19376;

    // 0x1418ece22: sub r14, rcx
    r14 = v19355;

    // 0x1418ece25: sub rax, rcx
    rax = v19309;

    // 0x1418ece28: mov rcx, r14
    rcx = v19388;

    // 0x1418ece33: add rdx, rcx
    rdx = v19417;

    // 0x1418ece36: sub rax, rcx
    rax = v19396;

    // 0x1418ece39: sub r14, rcx
    r14 = v19388;

    // 0x1418ece41: add rdx, rax
    rdx = v19445;

    // 0x1418ece44: sub r14, rax
    r14 = v19437;

    // 0x1418ece4c: add r14, rdx
    r14 = v19449;

    // 0x1418ece4f: mov rax, qword ptr [rbp - 0x230]
    rax = v10530;

    // 0x1418ece56: mov rcx, qword ptr [rbp - 0x160]
    rcx = v10776;

    // 0x1418ece5d: sub rcx, rax
    rcx = t421;

    // 0x1418ece64: add rcx, rax
    rcx = v19477;

    // 0x1418ece71: imul rax, qword ptr [rbp - 0x168]
    rax = t422;

    // 0x1418ece83: mov rdx, qword ptr [rbp - 0x100]
    rdx = v10789;

    // 0x1418ece8a: imul rdx, r11
    rdx = t423;

    // 0x1418ece8e: sub rax, rcx
    rax = t424;

    // 0x1418ece91: add rax, rdx
    rax = t425;

    // 0x1418ece98: add rax, rcx
    rax = v19493;

    // 0x1418ece9b: mov r10, qword ptr [rbp - 0x228]
    r10 = v10703;

    // 0x1418ecea2: mov rcx, r10
    rcx = v19543;

    // 0x1418ecea5: shr rcx, 0x18
    rcx = t426;

    // 0x1418ecea9: mov r9, qword ptr [rbp - 0x118]
    r9 = v12555;

    // 0x1418eceb0: add r9d, ecx
    r9 = t427;

    // 0x1418eceb3: add r9d, dword ptr [rbp - 0x130]
    r9 = t427;

    // 0x1418eceba: mov r8, qword ptr [rbp - 0x128]
    r8 = v12371;

    // 0x1418ecec1: add r8d, r10d
    r8 = t428;

    // 0x1418ecec4: mov esi, r10d
    rsi = t429;

    // 0x1418ececc: and esi, edx
    rsi = t430;

    // 0x1418ecece: and r8d, edx
    r8 = t431;

    // 0x1418eced1: mov edi, ecx
    rdi = t432;

    // 0x1418eced3: and edi, edx
    rdi = t433;

    // 0x1418ecedd: add r9d, dword ptr [rbp - 0xc8]
    r9 = t434;

    // 0x1418ecee4: add r9d, dword ptr [rbp - 0xc4]
    r9 = t434;

    // 0x1418eceeb: add r9d, dword ptr [rbp - 0xc0]
    r9 = t435;

    // 0x1418ecef2: add r9d, dword ptr [rbp - 0x14]
    r9 = t435;

    // 0x1418ecef6: add r9d, dword ptr [rbp - 0x70]
    r9 = t435;

    // 0x1418ecefa: add r9d, ecx
    r9 = t435;

    // 0x1418ecefd: and edx, r9d
    rdx = t436;

    // 0x1418ecf00: shl r9, 0x18
    r9 = t437;

    // 0x1418ecf04: or r8, r9
    r8 = t438;

    // 0x1418ecf07: shr r10, 0x30
    r10 = t439;

    // 0x1418ecf0f: mov rdx, qword ptr [rbp - 0x210]
    rdx = v10278;

    // 0x1418ecf19: mov rdi, qword ptr [rbp - 0x138]
    rdi = v18593;

    // 0x1418ecf24: mov rdi, qword ptr [rbp - 0x140]
    rdi = v18812;

    // 0x1418ecf2f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v18947;

    // 0x1418ecf3b: mov rdi, qword ptr [rbp - 0x148]
    rdi = v19173;

    // 0x1418ecf50: mov rbx, rdx
    rbx = v19727;

    // 0x1418ecf53: seta sil
    rsi = t440;

    // 0x1418ecf57: mov edi, dword ptr [rbp - 0x154]
    rdi = t256;

    // 0x1418ecf5d: add edi, ecx
    rdi = t256;

    // 0x1418ecf67: sete dl
    rdx = t441;

    // 0x1418ecf6c: or edx, esi
    rdx = t442;

    // 0x1418ecf6e: add edx, r10d
    rdx = t443;

    // 0x1418ecf71: add edx, dword ptr [rbp - 8]
    rdx = t444;

    // 0x1418ecf74: mov rsi, r8
    rsi = v19698;

    // 0x1418ecf81: and rsi, rcx
    rsi = t445;

    // 0x1418ecf84: shl rdx, 0x30
    rdx = t446;

    // 0x1418ecf88: or rsi, rdx
    rsi = t447;

    // 0x1418ecf8b: mov rcx, rsi
    rcx = v19895;

    // 0x1418ecf8e: imul rsi, r11
    rsi = t448;

    // 0x1418ecf92: sub rcx, rax
    rcx = t449;

    // 0x1418ecf95: mov r10, qword ptr [rbp - 0x68]
    r10 = v18277;

    // 0x1418ecf9d: sub rsi, rax
    rsi = t450;

    // 0x1418ecfa0: add rax, rcx
    rax = v19535;

    // 0x1418ecfa3: sub rsi, rcx
    rsi = v19922;

    // 0x1418ecfa6: mov r9, qword ptr [rbp - 0x60]
    r9 = v18473;

    // 0x1418ecfae: add rsi, rax
    rsi = v19930;

    // 0x1418ecfd0: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v10543;

    // 0x1418ecfd7: imul rax, rsi
    rax = t451;

    // 0x1418ecfdb: sub rax, rdx
    rax = t452;

    // 0x1418ecfe8: add rcx, rax
    rcx = t453;

    // 0x1418ecfeb: mov r8, qword ptr [rbp - 0x10]
    r8 = v17072;

    // 0x1418ecfef: imul rcx, r8
    rcx = v19998;

    // 0x1418ed000: add rsi, rax
    rsi = v19982;

    // 0x1418ed003: sub rsi, rcx
    rsi = t454;

    // 0x1418ed006: imul rsi, qword ptr [rbp - 0x50]
    rsi = v20030;

    // 0x1418ed00b: mov rdi, rsi
    rdi = v20038;

    // 0x1418ed01b: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v11665;

    // 0x1418ed022: add rdx, rax
    rdx = v20054;

    // 0x1418ed025: sub rdx, rcx
    rdx = t455;

    // 0x1418ed028: sub rdx, rdi
    rdx = t456;

    // 0x1418ed02b: add rcx, rsi
    rcx = v20008;

    // 0x1418ed02e: add rcx, rdi
    rcx = t457;

    // 0x1418ed035: add rcx, rdx
    rcx = v20088;

    // 0x1418ed03f: mov rcx, qword ptr [rbp - 0x238]
    rcx = v10556;

    // 0x1418ed046: add rcx, rax
    rcx = v20119;

    // 0x1418ed049: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v20121;

    // 0x1418ed051: add rax, qword ptr [rbp - 0x120]
    rax = v10752;

    // 0x1418ed058: sub rax, rcx
    rax = t458;

    // 0x1418ed05f: add rcx, rsi
    rcx = v20129;

    // 0x1418ed062: add rcx, rax
    rcx = v20153;

    // 0x1418ed06c: mov rax, qword ptr [rbp - 0x240]
    rax = v10582;

    // 0x1418ed073: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v16526;

    // 0x1418ed07a: sub rax, rcx
    rax = t459;

    // 0x1418ed07d: imul rax, qword ptr [rbp - 0x38]
    rax = v20184;

    // 0x1418ed082: add rax, rcx
    rax = t460;

    // 0x1418ed09a: imul rax, r8
    rax = v20217;

    // 0x1418ed09e: mov rdx, qword ptr [rbp - 0x90]
    rdx = v17526;

    // 0x1418ed0b5: imul rcx, qword ptr [rbp - 0x30]
    rcx = v20241;

    // 0x1418ed0ca: mov r14, qword ptr [rbp - 0x28]
    r14 = v18743;

    // 0x1418ed0d2: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v18346;

    // 0x1418ed0dc: sub rdx, rax
    rdx = v20279;

    // 0x1418ed0df: mov rsi, rdx
    rsi = v20287;

    // 0x1418ed0fa: add rcx, rax
    rcx = v20307;

    // 0x1418ed10a: add rax, rdx
    rax = v20329;

    // 0x1418ed11e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v18988;

    // 0x1418ed122: imul rax, rcx
    rax = v20356;

    // 0x1418ed12d: imul r12, rcx
    r12 = v20364;

    // 0x1418ed143: sub r12, rcx
    r12 = v20372;

    // 0x1418ed159: sub r12, rsi
    r12 = v20390;

    // 0x1418ed16e: sub r12, r8
    r12 = v20406;

    // 0x1418ed178: sub r12, rdx
    r12 = v20422;

    // 0x1418ed189: add rax, rcx
    rax = v20462;

    // 0x1418ed18c: add rax, rsi
    rax = v20470;

    // 0x1418ed18f: add rax, r8
    rax = v20478;

    // 0x1418ed192: add rax, rdx
    rax = v20486;

    // 0x1418ed195: add rax, r12
    rax = v20494;

    // 0x1418ed1a8: mov r12, rbx
    r12 = v19814;

    // 0x1418ed1b2: pop rbp
    rbp = v10288;

    // 0x14124d53c: mov rbp, rsp
    rbp = v20543;

    // 0x14124d53f: sub rsp, 0x160
    rsp = 0x7fff001fecd0;

    // 0x14124d546: mov rax, qword ptr [r12]
    rax = v18485;

    // 0x14124d551: mov rax, qword ptr [r12 + 8]
    rax = v19740;

    // 0x14124d55d: mov rax, qword ptr [r12 + 0x30]
    rax = v19753;

    // 0x14124d569: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14124d578: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14124d580: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14124d588: mov r10, r12
    r10 = v20528;

    // 0x14124d592: mov r11, qword ptr [r12 + 0x198]
    r11 = v20337;

    // 0x14124d5bf: mov rcx, r8
    rcx = v20664;

    // 0x14124d5d5: imul rdx, r12
    rdx = v20686;

    // 0x14124d603: mov rcx, qword ptr [r10 + 0xf0]
    rcx = v19469;

    // 0x14124d611: mov rcx, qword ptr [r10 + 0x100]
    rcx = v2055;

    // 0x14124d61f: mov rcx, qword ptr [r10 + 0x120]
    rcx = v20100;

    // 0x14124d62d: mov rcx, qword ptr [r10 + 0x150]
    rcx = v20161;

    // 0x14124d63b: mov rcx, qword ptr [r10 + 0x158]
    rcx = v2059;

    // 0x14124d646: mov rcx, qword ptr [r10 + 0x170]
    rcx = v20196;

    // 0x14124d662: mov rcx, r9
    rcx = v20617;

    // 0x14124d678: mov rdx, rcx
    rdx = v20845;

    // 0x14124d6b0: mov rdx, r9
    rdx = v20617;

    // 0x14124d6b3: mov r15, r9
    r15 = v20617;

    // 0x14124d6dd: imul rcx, r12
    rcx = v20885;

    // 0x14124d6e5: imul rsi, r12
    rsi = v20912;

    // 0x14124d6ed: mov rsi, r10
    rsi = v20920;

    // 0x14124d73b: mov r8, r13
    r8 = v21104;

    // 0x14124d73e: xor r8, rdi
    r8 = v21111;

    // 0x14124d745: mov rcx, r8
    rcx = v21122;

    // 0x14124d74c: mov r14, r8
    r14 = v21122;

    // 0x14124d767: mov r8, r13
    r8 = v21104;

    // 0x14124d76a: xor r8, rdi
    r8 = v21162;

    // 0x14124d771: mov rcx, r8
    rcx = v21173;

    // 0x14124d778: mov r9, r8
    r9 = v21173;

    // 0x14124d7a3: mov r9, r13
    r9 = v21104;

    // 0x14124d7a6: xor r9, rdi
    r9 = v21229;

    // 0x14124d7ad: mov rcx, r9
    rcx = v21240;

    // 0x14124d7b4: mov r10, r9
    r10 = v21240;

    // 0x14124d7db: or rcx, r8
    rcx = v21222;

    // 0x14124d7ec: mov r9, r13
    r9 = v21104;

    // 0x14124d7f3: xor r9, r8
    r9 = v21323;

    // 0x14124d7fa: mov rcx, r9
    rcx = v21345;

    // 0x14124d801: mov r10, r9
    r10 = v21345;

    // 0x14124d851: imul rax, r8
    rax = v20964;

    // 0x14124d858: imul rdi, r8
    rdi = v21448;

    // 0x14124d88a: imul rax, r12
    rax = v21471;

    // 0x14124d89d: imul rdi, r12
    rdi = v21483;

    // 0x14124d8bf: mov r15, rax
    r15 = v21596;

    // 0x14124d8c6: or r15, r13
    r15 = v21104;

    // 0x14124d8e4: mov rcx, r8
    rcx = v21673;

    // 0x14124d8e7: mov r11, r8
    r11 = v21673;

    // 0x14124d8fb: or r15, rcx
    r15 = v21685;

    // 0x14124d908: mov r9, r15
    r9 = v21701;

    // 0x14124d90b: xor r9, r8
    r9 = v21708;

    // 0x14124d912: mov rcx, r9
    rcx = v21719;

    // 0x14124d919: mov rdi, r9
    rdi = v21719;

    // 0x14124d934: mov r9, r15
    r9 = v21701;

    // 0x14124d937: xor r9, r8
    r9 = v21759;

    // 0x14124d93e: mov rcx, r9
    rcx = v21770;

    // 0x14124d945: mov r10, r9
    r10 = v21770;

    // 0x14124d959: mov r14, r10
    r14 = v21806;

    // 0x14124d966: mov r10, r15
    r10 = v21701;

    // 0x14124d969: xor r10, r9
    r10 = v21819;

    // 0x14124d970: mov rcx, r10
    rcx = v21830;

    // 0x14124d977: mov rbx, r10
    rbx = v21830;

    // 0x14124d9bf: mov r10, r15
    r10 = v21701;

    // 0x14124d9c2: xor r10, r9
    r10 = v21926;

    // 0x14124d9c9: mov rcx, r10
    rcx = v21937;

    // 0x14124d9d0: mov rbx, r10
    rbx = v21937;

    // 0x14124d9f1: or r9, r8
    r9 = v21861;

    // 0x14124d9fa: or rdi, r9
    rdi = v21993;

    // 0x14124da00: mov r9, qword ptr [rbp - 8]
    r9 = v20845;

    // 0x14124da18: add r10, rsi
    r10 = v22039;

    // 0x14124da25: mov r13, qword ptr [rbp - 0x38]
    r13 = v20634;

    // 0x14124da2c: mov rbx, qword ptr [rbp - 0x20]
    rbx = v21502;

    // 0x14124da30: mov rdx, rbx
    rdx = v22070;

    // 0x14124da57: add rdx, rdi
    rdx = v22106;

    // 0x14124da6e: mov rsi, rbx
    rsi = v22070;

    // 0x14124da7e: mov rbx, r11
    rbx = v22129;

    // 0x14124da81: mov r8, r11
    r8 = v22129;

    // 0x14124da84: xor rbx, rdi
    rbx = v22155;

    // 0x14124da8b: mov rcx, rbx
    rcx = v22168;

    // 0x14124da92: mov rax, rbx
    rax = v22168;

    // 0x14124daba: mov rbx, r8
    rbx = v22159;

    // 0x14124dabd: xor rbx, rdi
    rbx = v22218;

    // 0x14124dac4: mov rcx, rbx
    rcx = v22229;

    // 0x14124dacb: mov rsi, rbx
    rsi = v22229;

    // 0x14124dae0: imul r10, r12
    r10 = v22051;

    // 0x14124dae4: imul rdx, r12
    rdx = v22114;

    // 0x14124db06: mov rdi, r8
    rdi = v22159;

    // 0x14124db09: mov r14, r8
    r14 = v22159;

    // 0x14124db10: xor rdi, rax
    rdi = v22309;

    // 0x14124db17: mov rcx, rdi
    rcx = v22333;

    // 0x14124db1e: mov rbx, rdi
    rbx = v22333;

    // 0x14124db4d: mov rbx, r14
    rbx = v22313;

    // 0x14124db50: xor rbx, rdi
    rbx = v22392;

    // 0x14124db57: mov rcx, rbx
    rcx = v22403;

    // 0x14124db5e: mov r14, rbx
    r14 = v22403;

    // 0x14124dbb3: mov rax, rbx
    rax = v22513;

    // 0x14124dbba: mov rdi, rax
    rdi = v22523;

    // 0x14124dbe3: sub r12d, ecx
    r12 = 0x0;

    // 0x14124dbe6: mov rcx, r12
    rcx = v22609;

    // 0x14124dbf1: mov rax, qword ptr [rbp - 0x10]
    rax = v21104;

    // 0x14124dbf5: add rax, rdi
    rax = v22530;

    // 0x14124dc05: or rax, rcx
    rax = v22619;

    // 0x14124dc12: mov rdi, rax
    rdi = v22656;

    // 0x14124dc15: xor rdi, rsi
    rdi = v22663;

    // 0x14124dc1c: mov rcx, rdi
    rcx = v22674;

    // 0x14124dc23: mov rbx, rdi
    rbx = v22674;

    // 0x14124dc3e: mov r14, rax
    r14 = v22656;

    // 0x14124dc41: xor r14, rdi
    r14 = v22714;

    // 0x14124dc48: mov rcx, r14
    rcx = v22725;

    // 0x14124dc4f: mov rsi, r14
    rsi = v22725;

    // 0x14124dc7a: mov rdx, rax
    rdx = v22656;

    // 0x14124dc7d: xor rdx, rbx
    rdx = v22781;

    // 0x14124dc84: mov rcx, rdx
    rcx = v22792;

    // 0x14124dc8b: mov r14, rdx
    r14 = v22792;

    // 0x14124dcb6: xor rax, rbx
    rax = v22848;

    // 0x14124dcbd: mov rcx, rax
    rcx = v22857;

    // 0x14124dcc4: mov r14, rax
    r14 = v22857;

    // 0x14124dccb: shr r14, cl
    r14 = v22872;

    // 0x14124dcee: or rdx, rdi
    rdx = v22774;

    // 0x14124dcf4: mov r10, qword ptr [rbp - 8]
    r10 = v20845;

    // 0x14124dd21: add rcx, r11
    rcx = v22941;

    // 0x14124dd2e: mov r8, r13
    r8 = v22061;

    // 0x14124dd34: mov r13, qword ptr [rbp - 0x20]
    r13 = v21502;

    // 0x14124dd38: mov rsi, r13
    rsi = v23002;

    // 0x14124dd5f: add rax, rdi
    rax = v23038;

    // 0x14124dd6f: mov rdx, r13
    rdx = v23002;

    // 0x14124dd82: mov rsi, qword ptr [rbp - 0x18]
    rsi = v20662;

    // 0x14124dd86: imul rcx, rsi
    rcx = v22983;

    // 0x14124dd99: imul rax, rsi
    rax = v23046;

    // 0x14124dde6: mov rax, qword ptr [rbp - 0x50]
    rax = v22159;

    // 0x14124ddfb: or rsi, r11
    rsi = v23229;

    // 0x14124de08: mov rax, rsi
    rax = v23260;

    // 0x14124de0b: xor rax, r14
    rax = v23267;

    // 0x14124de12: mov rcx, rax
    rcx = v23278;

    // 0x14124de19: mov rdi, rax
    rdi = v23278;

    // 0x14124de30: mov rdx, rsi
    rdx = v23260;

    // 0x14124de33: xor rdx, r11
    rdx = v23314;

    // 0x14124de3a: mov rcx, rdx
    rcx = v23325;

    // 0x14124de41: mov rax, rdx
    rax = v23325;

    // 0x14124de74: mov rdi, rsi
    rdi = v23260;

    // 0x14124de77: xor rdi, rdx
    rdi = v23388;

    // 0x14124de7e: mov rcx, rdi
    rcx = v23399;

    // 0x14124de85: mov r11, rdi
    r11 = v23399;

    // 0x14124dea6: setne dil
    rdi = 0x40a597cf28959900;

    // 0x14124deb4: xor rsi, rdx
    rsi = v23458;

    // 0x14124debb: mov rcx, rsi
    rcx = v23467;

    // 0x14124dec2: mov r11, rsi
    r11 = v23467;

    // 0x14124dec9: shr r11, cl
    r11 = v23482;

    // 0x14124dee6: mov r11, qword ptr [rbp - 8]
    r11 = v20845;

    // 0x14124deea: add r9, r11
    r9 = 0x897559dbe935e304;

    // 0x14124df0b: imul r8, rax
    r8 = 0x0;

    // 0x14124df0f: add r10, r8
    r10 = v23538;

    // 0x14124df1c: mov rbx, qword ptr [rbp - 0x38]
    rbx = v20634;

    // 0x14124df23: sub r13, rcx
    r13 = 0x16a060a29f39cf32;

    // 0x14124df37: add rcx, r11
    rcx = 0xe95f9f5d60c63042;

    // 0x14124df47: add rax, rdx
    rax = v23631;

    // 0x14124df4a: mov r14, rax
    r14 = v23639;

    // 0x14124df4d: movabs rax, 0x25938b8dc4c53933
    rax = 0x25938b8dc4c53933;

    // 0x14124df57: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v20817;

    // 0x14124df5e: mov rsi, rdx
    rsi = v23651;

    // 0x14047ddcd: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xdd;
    *(uint64_t*)0x7fff001fee38 = 0x14047ddd2;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t461;
    *(uint8_t*)0x7fff001fee4e = t462;
    *(uint8_t*)0x7fff001fee4d = t463;
    *(uint8_t*)0x7fff001fee4c = t464;
    *(uint8_t*)0x7fff001fee4b = t465;
    *(uint8_t*)0x7fff001fee4a = t466;
    *(uint8_t*)0x7fff001fee49 = t467;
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
    *(uint8_t*)0x7fff001fee77 = t468;
    *(uint8_t*)0x7fff001fee76 = t469;
    *(uint8_t*)0x7fff001fee75 = t470;
    *(uint8_t*)0x7fff001fee74 = t471;
    *(uint8_t*)0x7fff001fee73 = t472;
    *(uint8_t*)0x7fff001fee72 = t473;
    *(uint8_t*)0x7fff001fee71 = t474;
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
    *(uint8_t*)0x7fff001fee97 = t475;
    *(uint8_t*)0x7fff001fee96 = t476;
    *(uint8_t*)0x7fff001fee95 = t477;
    *(uint8_t*)0x7fff001fee94 = t478;
    *(uint8_t*)0x7fff001fee93 = t479;
    *(uint8_t*)0x7fff001fee92 = t480;
    *(uint8_t*)0x7fff001fee91 = t481;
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
    *(uint8_t*)0x7fff001feecf = t482;
    *(uint8_t*)0x7fff001feece = t483;
    *(uint8_t*)0x7fff001feecd = t484;
    *(uint8_t*)0x7fff001feecc = t485;
    *(uint8_t*)0x7fff001feecb = t486;
    *(uint8_t*)0x7fff001feeca = t487;
    *(uint8_t*)0x7fff001feec9 = t488;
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
    *(uint8_t*)0x7fff001fee27 = t489;
    *(uint8_t*)0x7fff001fee26 = t490;
    *(uint8_t*)0x7fff001fee25 = t491;
    *(uint8_t*)0x7fff001fee24 = t492;
    *(uint8_t*)0x7fff001fee23 = t493;
    *(uint8_t*)0x7fff001fee22 = t494;
    *(uint8_t*)0x7fff001fee21 = t495;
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
    *(uint8_t*)0x7fff001fef2f = t496;
    *(uint8_t*)0x7fff001fef2e = t497;
    *(uint8_t*)0x7fff001fef2d = t498;
    *(uint8_t*)0x7fff001fef2c = t499;
    *(uint8_t*)0x7fff001fef2b = t500;
    *(uint8_t*)0x7fff001fef2a = t501;
    *(uint8_t*)0x7fff001fef29 = t502;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t503;
    *(uint8_t*)0x7fff001fef3e = t504;
    *(uint8_t*)0x7fff001fef3d = t505;
    *(uint8_t*)0x7fff001fef3c = t506;
    *(uint8_t*)0x7fff001fef3b = t507;
    *(uint8_t*)0x7fff001fef3a = t508;
    *(uint8_t*)0x7fff001fef39 = t509;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t510;
    *(uint8_t*)0x7fff001fef46 = t511;
    *(uint8_t*)0x7fff001fef45 = t512;
    *(uint8_t*)0x7fff001fef44 = t513;
    *(uint8_t*)0x7fff001fef43 = t514;
    *(uint8_t*)0x7fff001fef42 = t515;
    *(uint8_t*)0x7fff001fef41 = t516;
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
    *(uint8_t*)0x7fff001fef67 = t517;
    *(uint8_t*)0x7fff001fef66 = t518;
    *(uint8_t*)0x7fff001fef65 = t519;
    *(uint8_t*)0x7fff001fef64 = t520;
    *(uint8_t*)0x7fff001fef63 = t521;
    *(uint8_t*)0x7fff001fef62 = t522;
    *(uint8_t*)0x7fff001fef61 = t523;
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
    *(uint8_t*)0x7fff001fef97 = t524;
    *(uint8_t*)0x7fff001fef96 = t525;
    *(uint8_t*)0x7fff001fef95 = t526;
    *(uint8_t*)0x7fff001fef94 = t527;
    *(uint8_t*)0x7fff001fef93 = t528;
    *(uint8_t*)0x7fff001fef92 = t529;
    *(uint8_t*)0x7fff001fef91 = t530;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t531;
    *(uint8_t*)0x7fff001fef9e = t532;
    *(uint8_t*)0x7fff001fef9d = t533;
    *(uint8_t*)0x7fff001fef9c = t534;
    *(uint8_t*)0x7fff001fef9b = t535;
    *(uint8_t*)0x7fff001fef9a = t536;
    *(uint8_t*)0x7fff001fef99 = t537;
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
    *(uint8_t*)0x7fff001fefb7 = t538;
    *(uint8_t*)0x7fff001fefb6 = t539;
    *(uint8_t*)0x7fff001fefb5 = t540;
    *(uint8_t*)0x7fff001fefb4 = t541;
    *(uint8_t*)0x7fff001fefb3 = t542;
    *(uint8_t*)0x7fff001fefb2 = t543;
    *(uint8_t*)0x7fff001fefb1 = t544;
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

    // 0x14047dddc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14023bd53: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14023bd64: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142bc8051: push rbp
    *(uint8_t*)0x7fff001fee37 = t517;
    *(uint8_t*)0x7fff001fee36 = t518;
    *(uint8_t*)0x7fff001fee35 = t519;
    *(uint8_t*)0x7fff001fee34 = t520;
    *(uint8_t*)0x7fff001fee33 = t521;
    *(uint8_t*)0x7fff001fee32 = t522;
    *(uint8_t*)0x7fff001fee31 = t523;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142bc8064: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x142bc8070: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x142bc808c: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2822;

    // 0x142bc8090: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x142bc811b: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v2914;

    // 0x142bc8140: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3034;

    // 0x142bc8158: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v2970;

    // 0x142bc81b0: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc81c2: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3193;

    // 0x142bc81ca: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3211;

    // 0x142bc81da: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc336d7ce1309697c;

    // 0x142bc81e0: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3243;

    // 0x142bc81ec: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t545;
    *(uint8_t*)0x7fff001fece6 = t546;
    *(uint8_t*)0x7fff001fece5 = t547;
    *(uint8_t*)0x7fff001fece4 = t548;
    *(uint8_t*)0x7fff001fece3 = t549;
    *(uint8_t*)0x7fff001fece2 = t550;
    *(uint8_t*)0x7fff001fece1 = t551;
    *(uint64_t*)0x7fff001fece0 = v3256;

    // 0x142bc8206: mov edx, ecx
    *(bytes<0>*)<sym> = t552;

    // 0x142bc8208: and edx, eax
    *(bytes<0>*)<sym> = t553;

    // 0x142bc820f: add edx, edx
    *(bytes<0>*)<sym> = t554;

    // 0x142bc8217: mov eax, ecx
    *(bytes<0>*)<sym> = t552;

    // 0x142bc821c: and eax, r14d
    *(bytes<0>*)<sym> = t555;

    // 0x142bc821f: lea esi, [rdx + rax*2]
    *(bytes<0>*)<sym> = t556;

    // 0x142bc8222: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t557;
    *(uint8_t*)0x7fff001fede6 = t558;
    *(uint8_t*)0x7fff001fede5 = t559;
    *(uint8_t*)0x7fff001fede4 = t560;
    *(uint8_t*)0x7fff001fede3 = t561;
    *(uint8_t*)0x7fff001fede2 = t562;
    *(uint8_t*)0x7fff001fede1 = t563;
    *(uint64_t*)0x7fff001fede0 = v3315;

    // 0x142bc822e: and r8d, ecx
    *(bytes<0>*)<sym> = t564;

    // 0x142bc8236: add esi, eax
    *(bytes<0>*)<sym> = t565;

    // 0x142bc823d: and esi, edi
    *(bytes<0>*)<sym> = t566;

    // 0x142bc8242: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t567;
    *(uint8_t*)0x7fff001fee1e = t568;
    *(uint8_t*)0x7fff001fee1d = t569;
    *(uint8_t*)0x7fff001fee1c = t570;
    *(uint8_t*)0x7fff001fee1b = t571;
    *(uint8_t*)0x7fff001fee1a = t572;
    *(uint8_t*)0x7fff001fee19 = t573;
    *(uint64_t*)0x7fff001fee18 = v3354;

    // 0x142bc824c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t574;
    *(uint8_t*)0x7fff001fedce = t575;
    *(uint8_t*)0x7fff001fedcd = t576;
    *(uint8_t*)0x7fff001fedcc = t577;
    *(uint8_t*)0x7fff001fedcb = t578;
    *(uint8_t*)0x7fff001fedca = t579;
    *(uint8_t*)0x7fff001fedc9 = t580;
    *(uint64_t*)0x7fff001fedc8 = v3340;

    // 0x142bc825b: mov esi, eax
    *(bytes<0>*)<sym> = t581;

    // 0x142bc825d: and esi, ebx
    *(bytes<0>*)<sym> = t582;

    // 0x142bc825f: add esi, esi
    *(bytes<0>*)<sym> = t583;

    // 0x142bc8261: mov ebx, r10d
    *(bytes<0>*)<sym> = t584;

    // 0x142bc8264: shr ebx, 0x17
    *(bytes<0>*)<sym> = t585;

    // 0x142bc8267: and ebx, 1
    *(bytes<0>*)<sym> = t586;

    // 0x142bc826a: and r14d, eax
    *(bytes<0>*)<sym> = t587;

    // 0x142bc8272: cmp edx, r8d
    *(bytes<0>*)<sym> = t588;

    // 0x142bc827a: cmp r8d, r15d
    *(bytes<0>*)<sym> = t589;

    // 0x142bc8283: lea edx, [rsi + r14*2]
    *(bytes<0>*)<sym> = t590;

    // 0x142bc8287: and ecx, edx
    *(bytes<0>*)<sym> = t591;

    // 0x142bc8289: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x142bc8290: lea r15d, [rdi + rbx]
    *(bytes<0>*)<sym> = t592;

    // 0x142bc8294: add r15d, edx
    *(bytes<0>*)<sym> = t593;

    // 0x142bc8297: add r15d, eax
    *(bytes<0>*)<sym> = t594;

    // 0x142bc829a: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t595;
    *(uint8_t*)0x7fff001fed9e = t596;
    *(uint8_t*)0x7fff001fed9d = t597;
    *(uint8_t*)0x7fff001fed9c = t598;
    *(uint8_t*)0x7fff001fed9b = t599;
    *(uint8_t*)0x7fff001fed9a = t600;
    *(uint8_t*)0x7fff001fed99 = t601;
    *(uint64_t*)0x7fff001fed98 = v3525;

    // 0x142bc82a4: add r15d, r8d
    *(bytes<0>*)<sym> = t602;

    // 0x142bc82b0: and r8d, r12d
    *(bytes<0>*)<sym> = t603;

    // 0x142bc82b6: mov dword ptr [rbp - 0x90], r8d
    *(uint8_t*)0x7fff001feda3 = t604;
    *(uint8_t*)0x7fff001feda2 = t605;
    *(uint8_t*)0x7fff001feda1 = t606;
    *(uint32_t*)0x7fff001feda0 = v3559;

    // 0x142bc82c8: add edi, r14d
    *(bytes<0>*)<sym> = t607;

    // 0x142bc82cb: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v3544;

    // 0x142bc82d5: test edi, 0xffffff
    *(bytes<0>*)<sym> = t608;

    // 0x142bc82df: or ebx, edx
    *(bytes<0>*)<sym> = t609;

    // 0x142bc82e1: add ebx, eax
    *(bytes<0>*)<sym> = t610;

    // 0x142bc82e3: and r9d, r14d
    *(bytes<0>*)<sym> = t611;

    // 0x142bc82eb: and ebx, eax
    *(bytes<0>*)<sym> = t612;

    // 0x142bc82ef: cmp ebx, r12d
    *(bytes<0>*)<sym> = t613;

    // 0x142bc82f5: or eax, r9d
    *(bytes<0>*)<sym> = t614;

    // 0x142bc82f8: add eax, r8d
    *(bytes<0>*)<sym> = t615;

    // 0x142bc82fe: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = t616;
    *(uint8_t*)0x7fff001fedb2 = t617;
    *(uint8_t*)0x7fff001fedb1 = t618;
    *(uint32_t*)0x7fff001fedb0 = v3688;

    // 0x142bc8301: mov eax, r11d
    *(bytes<0>*)<sym> = t619;

    // 0x142bc8307: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = t620;
    *(uint8_t*)0x7fff001fecee = t621;
    *(uint8_t*)0x7fff001feced = t622;
    *(uint8_t*)0x7fff001fecec = t623;
    *(uint8_t*)0x7fff001feceb = t624;
    *(uint8_t*)0x7fff001fecea = t625;
    *(uint8_t*)0x7fff001fece9 = t626;
    *(uint64_t*)0x7fff001fece8 = v3452;

    // 0x142bc830e: shr eax, 0x17
    *(bytes<0>*)<sym> = t627;

    // 0x142bc8311: and eax, 1
    *(bytes<0>*)<sym> = t628;

    // 0x142bc831b: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t629;
    *(uint8_t*)0x7fff001fed5e = t630;
    *(uint8_t*)0x7fff001fed5d = t631;
    *(uint8_t*)0x7fff001fed5c = t632;
    *(uint8_t*)0x7fff001fed5b = t633;
    *(uint8_t*)0x7fff001fed5a = t634;
    *(uint8_t*)0x7fff001fed59 = t635;
    *(uint64_t*)0x7fff001fed58 = v3740;

    // 0x142bc8322: mov edx, edi
    *(bytes<0>*)<sym> = t636;

    // 0x142bc832a: and edx, r8d
    *(bytes<0>*)<sym> = t637;

    // 0x142bc832d: and edi, 0x7000
    *(bytes<0>*)<sym> = t638;

    // 0x142bc8336: cmp esi, ecx
    *(bytes<0>*)<sym> = t639;

    // 0x142bc833c: cmp ebx, ecx
    *(bytes<0>*)<sym> = t640;

    // 0x142bc833e: lea eax, [rax + rdx*2]
    *(bytes<0>*)<sym> = t641;

    // 0x142bc8341: lea eax, [rax + rdi*2]
    *(bytes<0>*)<sym> = t642;

    // 0x142bc8344: adc r8d, eax
    *(bytes<0>*)<sym> = t643;

    // 0x142bc8347: mov dword ptr [rbp - 0x28], r8d
    *(uint8_t*)0x7fff001fee0b = t644;
    *(uint8_t*)0x7fff001fee0a = t645;
    *(uint8_t*)0x7fff001fee09 = t646;
    *(uint32_t*)0x7fff001fee08 = v3810;

    // 0x142bc8355: add eax, r9d
    *(bytes<0>*)<sym> = t647;

    // 0x142bc8376: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t648;
    *(uint8_t*)0x7fff001fedde = t649;
    *(uint8_t*)0x7fff001feddd = t650;
    *(uint8_t*)0x7fff001feddc = t651;
    *(uint8_t*)0x7fff001feddb = t652;
    *(uint8_t*)0x7fff001fedda = t653;
    *(uint8_t*)0x7fff001fedd9 = t654;
    *(uint64_t*)0x7fff001fedd8 = v3872;

    // 0x142bc8393: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t655;
    *(uint8_t*)0x7fff001fecfe = t656;
    *(uint8_t*)0x7fff001fecfd = t657;
    *(uint8_t*)0x7fff001fecfc = t658;
    *(uint8_t*)0x7fff001fecfb = t659;
    *(uint8_t*)0x7fff001fecfa = t660;
    *(uint8_t*)0x7fff001fecf9 = t661;
    *(uint64_t*)0x7fff001fecf8 = v3304;

    // 0x142bc839a: mov edi, r10d
    *(bytes<0>*)<sym> = t584;

    // 0x142bc839d: neg edi
    *(bytes<0>*)<sym> = t662;

    // 0x142bc83a2: sub r8d, r10d
    *(bytes<0>*)<sym> = t663;

    // 0x142bc83a5: and r8d, edx
    *(bytes<0>*)<sym> = t664;

    // 0x142bc83b8: cmp ecx, r8d
    *(bytes<0>*)<sym> = t665;

    // 0x142bc83c2: test edi, 0xffffff
    *(bytes<0>*)<sym> = t666;

    // 0x142bc83cc: lea esi, [r12 + r10]
    *(bytes<0>*)<sym> = t667;

    // 0x142bc83d0: mov ebx, r11d
    *(bytes<0>*)<sym> = t668;

    // 0x142bc83d3: sub ebx, esi
    *(bytes<0>*)<sym> = t669;

    // 0x142bc83e0: neg esi
    *(bytes<0>*)<sym> = t670;

    // 0x142bc83e2: and edi, edx
    *(bytes<0>*)<sym> = t671;

    // 0x142bc83ff: test esi, 0xffffff
    *(bytes<0>*)<sym> = t672;

    // 0x142bc840b: and eax, r10d
    *(bytes<0>*)<sym> = t673;

    // 0x142bc840e: or eax, ecx
    *(bytes<0>*)<sym> = t674;

    // 0x142bc8412: cmp r14d, edi
    *(bytes<0>*)<sym> = t675;

    // 0x142bc841a: test ebx, 0xffffff
    *(bytes<0>*)<sym> = t671;

    // 0x142bc8424: and esi, r11d
    *(bytes<0>*)<sym> = t676;

    // 0x142bc8427: or esi, ecx
    *(bytes<0>*)<sym> = t677;

    // 0x142bc8429: add eax, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t678;

    // 0x142bc842f: imul eax, edx
    *(bytes<0>*)<sym> = t679;

    // 0x142bc8435: add esi, eax
    *(bytes<0>*)<sym> = t680;

    // 0x142bc84c6: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t681;
    *(uint8_t*)0x7fff001fed1e = t682;
    *(uint8_t*)0x7fff001fed1d = t683;
    *(uint8_t*)0x7fff001fed1c = t684;
    *(uint8_t*)0x7fff001fed1b = t685;
    *(uint8_t*)0x7fff001fed1a = t686;
    *(uint8_t*)0x7fff001fed19 = t687;
    *(uint64_t*)0x7fff001fed18 = v4282;

    // 0x142bc84ef: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t688;
    *(uint8_t*)0x7fff001fed8e = t689;
    *(uint8_t*)0x7fff001fed8d = t690;
    *(uint8_t*)0x7fff001fed8c = t691;
    *(uint8_t*)0x7fff001fed8b = t692;
    *(uint8_t*)0x7fff001fed8a = t693;
    *(uint8_t*)0x7fff001fed89 = t694;
    *(uint64_t*)0x7fff001fed88 = v4338;

    // 0x142bc8544: cmp rdi, rcx
    *(bytes<0>*)<sym> = t695;

    // 0x142bc8551: and r11d, eax
    *(bytes<0>*)<sym> = t696;

    // 0x142bc856d: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t697;
    *(uint8_t*)0x7fff001fedfe = t698;
    *(uint8_t*)0x7fff001fedfd = t699;
    *(uint8_t*)0x7fff001fedfc = t700;
    *(uint8_t*)0x7fff001fedfb = t701;
    *(uint8_t*)0x7fff001fedfa = t702;
    *(uint8_t*)0x7fff001fedf9 = t703;
    *(uint64_t*)0x7fff001fedf8 = v4527;

    // 0x142bc8596: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4623;

    // 0x142bc859e: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t704;
    *(uint8_t*)0x7fff001fed16 = t705;
    *(uint8_t*)0x7fff001fed15 = t706;
    *(uint8_t*)0x7fff001fed14 = t707;
    *(uint8_t*)0x7fff001fed13 = t708;
    *(uint8_t*)0x7fff001fed12 = t709;
    *(uint8_t*)0x7fff001fed11 = t710;
    *(uint64_t*)0x7fff001fed10 = v4636;

    // 0x142bc85a9: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4649;

    // 0x142bc85b7: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v4662;

    // 0x142bc85c5: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t711;
    *(uint8_t*)0x7fff001fed7e = t712;
    *(uint8_t*)0x7fff001fed7d = t713;
    *(uint8_t*)0x7fff001fed7c = t714;
    *(uint8_t*)0x7fff001fed7b = t715;
    *(uint8_t*)0x7fff001fed7a = t716;
    *(uint8_t*)0x7fff001fed79 = t717;
    *(uint64_t*)0x7fff001fed78 = v4675;

    // 0x142bc85d3: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t718;
    *(uint8_t*)0x7fff001fed06 = t719;
    *(uint8_t*)0x7fff001fed05 = t720;
    *(uint8_t*)0x7fff001fed04 = t721;
    *(uint8_t*)0x7fff001fed03 = t722;
    *(uint8_t*)0x7fff001fed02 = t723;
    *(uint8_t*)0x7fff001fed01 = t724;
    *(uint64_t*)0x7fff001fed00 = v4688;

    // 0x142bc85e1: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t725;
    *(uint8_t*)0x7fff001fedde = t726;
    *(uint8_t*)0x7fff001feddd = t727;
    *(uint8_t*)0x7fff001feddc = t728;
    *(uint8_t*)0x7fff001feddb = t729;
    *(uint8_t*)0x7fff001fedda = t730;
    *(uint8_t*)0x7fff001fedd9 = t731;
    *(uint64_t*)0x7fff001fedd8 = v4701;

    // 0x142bc861e: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x142bc8624: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x142bc86d5: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v4975;

    // 0x142bc870e: mov dword ptr [rbp - 0xcc], edx
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x142bc873e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5119;

    // 0x142bc874a: lea r8d, [rdx + rdi]
    *(bytes<0>*)<sym> = t732;

    // 0x142bc874e: add r8d, 2
    *(bytes<0>*)<sym> = t733;

    // 0x142bc876b: and r8d, r10d
    *(bytes<0>*)<sym> = t734;

    // 0x142bc876e: cmp r8d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t735;

    // 0x142bc8779: adc edx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t736;

    // 0x142bc8788: and edi, r10d
    *(bytes<0>*)<sym> = t737;

    // 0x142bc878b: cmp edi, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t738;

    // 0x142bc8798: movzx edi, dx
    *(bytes<0>*)<sym> = t739;
    *(bytes<0>*)<sym> = t740;

    // 0x142bc8806: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v5367;

    // 0x142bc8833: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc8839: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc8857: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5500;

    // 0x142bc8871: test r10b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc8883: cmp r14b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc8890: test r14b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc88d1: cmp cl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc88db: test r8b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc88e9: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc898a: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v5954;

    // 0x142bc89ce: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc89db: mov qword ptr [rbp - 0x108], rbx
    *(uint64_t*)0x7fff001fed28 = v6058;

    // 0x142bc8a26: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v6147;

    // 0x142bc8a4a: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v6201;

    // 0x142bc8a67: mov qword ptr [rbp - 0x100], r14
    *(uint64_t*)0x7fff001fed30 = v6245;

    // 0x142bc8b41: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v6500;

    // 0x142bc8b9a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2ee07493588c2dbd;

    // 0x142bc8bc5: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6659;

    // 0x142bc8bd3: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v6688;

    // 0x142bc8bfb: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v6746;

    // 0x142bc8c3a: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v6827;

    // 0x142bc8d4d: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v7148;

    // 0x142bc8d66: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v7176;

    // 0x142bc8d6e: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v7194;

    // 0x142bc8d90: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v6879;

    // 0x142bc8da4: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc8daa: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc8ddc: test r10b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc8ded: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc8df7: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc8edd: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v7500;

    // 0x142bc8f15: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc8f69: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7861;

    // 0x142bc8fce: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t741;
    *(uint8_t*)0x7fff001fed8e = t742;
    *(uint8_t*)0x7fff001fed8d = t743;
    *(uint8_t*)0x7fff001fed8c = t744;
    *(uint8_t*)0x7fff001fed8b = t745;
    *(uint8_t*)0x7fff001fed8a = t746;
    *(uint8_t*)0x7fff001fed89 = t747;
    *(uint64_t*)0x7fff001fed88 = v7985;

    // 0x142bc900a: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v7967;

    // 0x142bc901e: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v8114;

    // 0x142bc902c: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v7810;

    // 0x142bc906b: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t748;
    *(uint8_t*)0x7fff001fedce = t749;
    *(uint8_t*)0x7fff001fedcd = t750;
    *(uint8_t*)0x7fff001fedcc = t751;
    *(uint8_t*)0x7fff001fedcb = t752;
    *(uint8_t*)0x7fff001fedca = t753;
    *(uint8_t*)0x7fff001fedc9 = t754;
    *(uint64_t*)0x7fff001fedc8 = v8224;

    // 0x142bc9166: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v8529;

    // 0x142bc9189: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t755;
    *(uint8_t*)0x7fff001fed7e = t756;
    *(uint8_t*)0x7fff001fed7d = t757;
    *(uint8_t*)0x7fff001fed7c = t758;
    *(uint8_t*)0x7fff001fed7b = t759;
    *(uint8_t*)0x7fff001fed7a = t760;
    *(uint8_t*)0x7fff001fed79 = t761;
    *(uint64_t*)0x7fff001fed78 = v8560;

    // 0x142bc91e5: cmp bx, r10w
    *(bytes<0>*)<sym> = 0xf801;

    // 0x142bc9206: cmp bx, dx
    *(bytes<0>*)<sym> = 0xf801;

    // 0x142bc92df: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t762;
    *(uint8_t*)0x7fff001fedbe = t763;
    *(uint8_t*)0x7fff001fedbd = t764;
    *(uint8_t*)0x7fff001fedbc = t765;
    *(uint8_t*)0x7fff001fedbb = t766;
    *(uint8_t*)0x7fff001fedba = t767;
    *(uint8_t*)0x7fff001fedb9 = t768;
    *(uint64_t*)0x7fff001fedb8 = v8988;

    // 0x142bc930d: cmp qword ptr [rbp - 0x128], 0
    *(bytes<0>*)<sym> = v4975;

    // 0x142bc9375: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v9170;

    // 0x142bc941d: lea ecx, [rdx + rsi]
    *(bytes<0>*)<sym> = t769;

    // 0x142bc9433: and ecx, esi
    *(bytes<0>*)<sym> = t770;

    // 0x142bc9443: cmp r14d, ecx
    *(bytes<0>*)<sym> = t771;

    // 0x142bc9451: add r14d, r9d
    *(bytes<0>*)<sym> = t772;

    // 0x142bc9457: and esi, eax
    *(bytes<0>*)<sym> = t773;

    // 0x142bc9464: add edx, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t636;

    // 0x142bc946c: cmp ebx, esi
    *(bytes<0>*)<sym> = t774;

    // 0x142bc9479: mov qword ptr [rsi], rbx
    *(uint64_t*)0x7fff001fee40 = v9520;

    // 0x142bc9480: mov qword ptr [rsi + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t775;
    *(uint8_t*)0x7fff001fee4e = t776;
    *(uint8_t*)0x7fff001fee4d = t777;
    *(uint8_t*)0x7fff001fee4c = t778;
    *(uint8_t*)0x7fff001fee4b = t779;
    *(uint8_t*)0x7fff001fee4a = t780;
    *(uint8_t*)0x7fff001fee49 = t781;
    *(uint64_t*)0x7fff001fee48 = v9533;

    // 0x142bc9484: mov qword ptr [rsi + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t782;
    *(uint8_t*)0x7fff001fee76 = t783;
    *(uint8_t*)0x7fff001fee75 = t784;
    *(uint8_t*)0x7fff001fee74 = t785;
    *(uint8_t*)0x7fff001fee73 = t786;
    *(uint8_t*)0x7fff001fee72 = t787;
    *(uint8_t*)0x7fff001fee71 = t788;
    *(uint64_t*)0x7fff001fee70 = v8509;

    // 0x142bc948f: mov qword ptr [rsi + 0x48], rbx
    *(uint64_t*)0x7fff001fee88 = v9557;

    // 0x142bc949a: mov qword ptr [rsi + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = t789;
    *(uint8_t*)0x7fff001fef2e = t790;
    *(uint8_t*)0x7fff001fef2d = t791;
    *(uint8_t*)0x7fff001fef2c = t792;
    *(uint8_t*)0x7fff001fef2b = t793;
    *(uint8_t*)0x7fff001fef2a = t794;
    *(uint8_t*)0x7fff001fef29 = t795;
    *(uint64_t*)0x7fff001fef28 = v9570;

    // 0x142bc94a1: mov qword ptr [rsi + 0xf0], r10
    *(uint64_t*)0x7fff001fef30 = v8968;

    // 0x142bc94ac: mov qword ptr [rsi + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t796;
    *(uint8_t*)0x7fff001fef3e = t797;
    *(uint8_t*)0x7fff001fef3d = t798;
    *(uint8_t*)0x7fff001fef3c = t799;
    *(uint8_t*)0x7fff001fef3b = t800;
    *(uint8_t*)0x7fff001fef3a = t801;
    *(uint8_t*)0x7fff001fef39 = t802;
    *(uint64_t*)0x7fff001fef38 = v9594;

    // 0x142bc94b6: mov qword ptr [rsi + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t803;
    *(uint8_t*)0x7fff001fef66 = t804;
    *(uint8_t*)0x7fff001fef65 = t805;
    *(uint8_t*)0x7fff001fef64 = t806;
    *(uint8_t*)0x7fff001fef63 = t807;
    *(uint8_t*)0x7fff001fef62 = t808;
    *(uint8_t*)0x7fff001fef61 = t809;
    *(uint64_t*)0x7fff001fef60 = v9205;

    // 0x142bc94c2: test r14d, 0xffffff
    *(bytes<0>*)<sym> = t810;

    // 0x142bc94cd: and esi, r9d
    *(bytes<0>*)<sym> = t811;

    // 0x142bc94d0: or esi, eax
    *(bytes<0>*)<sym> = t812;

    // 0x142bc94d2: add esi, edx
    *(bytes<0>*)<sym> = t813;

    // 0x142bc9522: mov qword ptr [rdi + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t814;
    *(uint8_t*)0x7fff001fefb6 = t815;
    *(uint8_t*)0x7fff001fefb5 = t816;
    *(uint8_t*)0x7fff001fefb4 = t817;
    *(uint8_t*)0x7fff001fefb3 = t818;
    *(uint8_t*)0x7fff001fefb2 = t819;
    *(uint8_t*)0x7fff001fefb1 = t820;
    *(uint64_t*)0x7fff001fefb0 = v9768;

    // 0x142bc9619: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10055;

    // 0x1418eb166: push rbp
    *(uint8_t*)0x7fff001fee37 = t821;
    *(uint8_t*)0x7fff001fee36 = t822;
    *(uint8_t*)0x7fff001fee35 = t823;
    *(uint8_t*)0x7fff001fee34 = t824;
    *(uint8_t*)0x7fff001fee33 = t825;
    *(uint8_t*)0x7fff001fee32 = t826;
    *(uint8_t*)0x7fff001fee31 = t827;
    *(uint64_t*)0x7fff001fee30 = v10288;

    // 0x1418eb175: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x37;
    *(uint8_t*)0x7fff001fecc6 = 0xd9;
    *(uint8_t*)0x7fff001fecc5 = 0x50;
    *(uint8_t*)0x7fff001fecc4 = 0x5e;
    *(uint8_t*)0x7fff001fecc3 = 0xf;
    *(uint8_t*)0x7fff001fecc2 = 0x79;
    *(uint8_t*)0x7fff001fecc1 = 0x36;
    *(uint64_t*)0x7fff001fecc0 = v10315;

    // 0x1418eb181: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t828;
    *(uint8_t*)0x7fff001fecfe = t829;
    *(uint8_t*)0x7fff001fecfd = t830;
    *(uint8_t*)0x7fff001fecfc = t831;
    *(uint8_t*)0x7fff001fecfb = t832;
    *(uint8_t*)0x7fff001fecfa = t833;
    *(uint8_t*)0x7fff001fecf9 = t834;
    *(uint64_t*)0x7fff001fecf8 = v10328;

    // 0x1418eb18d: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t835;
    *(uint8_t*)0x7fff001fecf6 = t836;
    *(uint8_t*)0x7fff001fecf5 = t837;
    *(uint8_t*)0x7fff001fecf4 = t838;
    *(uint8_t*)0x7fff001fecf3 = t839;
    *(uint8_t*)0x7fff001fecf2 = t840;
    *(uint8_t*)0x7fff001fecf1 = t841;
    *(uint64_t*)0x7fff001fecf0 = v10341;

    // 0x1418eb1b3: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd8c2507d222226d1;

    // 0x1418eb1c7: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd8c2507d222226d2;

    // 0x1418eb1fb: mov qword ptr [rbp - 0x218], rdx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x60;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x4;
    *(uint64_t*)0x7fff001fec18 = v10432;

    // 0x1418eb209: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v10398;

    // 0x1418eb220: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = t842;
    *(uint8_t*)0x7fff001fec3e = t843;
    *(uint8_t*)0x7fff001fec3d = t844;
    *(uint8_t*)0x7fff001fec3c = t845;
    *(uint8_t*)0x7fff001fec3b = t846;
    *(uint8_t*)0x7fff001fec3a = t847;
    *(uint8_t*)0x7fff001fec39 = t848;
    *(uint64_t*)0x7fff001fec38 = v10478;

    // 0x1418eb22f: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v10491;

    // 0x1418eb23e: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t849;
    *(uint8_t*)0x7fff001fecee = t850;
    *(uint8_t*)0x7fff001feced = t851;
    *(uint8_t*)0x7fff001fecec = t852;
    *(uint8_t*)0x7fff001feceb = t853;
    *(uint8_t*)0x7fff001fecea = t854;
    *(uint8_t*)0x7fff001fece9 = t855;
    *(uint64_t*)0x7fff001fece8 = v10504;

    // 0x1418eb24d: mov qword ptr [rbp - 0x220], rdx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v10517;

    // 0x1418eb25c: mov qword ptr [rbp - 0x230], rdx
    *(uint8_t*)0x7fff001fec07 = t856;
    *(uint8_t*)0x7fff001fec06 = t857;
    *(uint8_t*)0x7fff001fec05 = t858;
    *(uint8_t*)0x7fff001fec04 = t859;
    *(uint8_t*)0x7fff001fec03 = t860;
    *(uint8_t*)0x7fff001fec02 = t861;
    *(uint8_t*)0x7fff001fec01 = t862;
    *(uint64_t*)0x7fff001fec00 = v10530;

    // 0x1418eb26b: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t863;
    *(uint8_t*)0x7fff001fed4e = t864;
    *(uint8_t*)0x7fff001fed4d = t865;
    *(uint8_t*)0x7fff001fed4c = t866;
    *(uint8_t*)0x7fff001fed4b = t867;
    *(uint8_t*)0x7fff001fed4a = t868;
    *(uint8_t*)0x7fff001fed49 = t869;
    *(uint64_t*)0x7fff001fed48 = v10543;

    // 0x1418eb27a: mov qword ptr [rbp - 0x238], rsi
    *(uint8_t*)0x7fff001febff = t870;
    *(uint8_t*)0x7fff001febfe = t871;
    *(uint8_t*)0x7fff001febfd = t872;
    *(uint8_t*)0x7fff001febfc = t873;
    *(uint8_t*)0x7fff001febfb = t874;
    *(uint8_t*)0x7fff001febfa = t875;
    *(uint8_t*)0x7fff001febf9 = t876;
    *(uint64_t*)0x7fff001febf8 = v10556;

    // 0x1418eb289: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = t877;
    *(uint8_t*)0x7fff001fec2e = t878;
    *(uint8_t*)0x7fff001fec2d = t879;
    *(uint8_t*)0x7fff001fec2c = t880;
    *(uint8_t*)0x7fff001fec2b = t881;
    *(uint8_t*)0x7fff001fec2a = t882;
    *(uint8_t*)0x7fff001fec29 = t883;
    *(uint64_t*)0x7fff001fec28 = v10569;

    // 0x1418eb298: mov qword ptr [rbp - 0x240], rdx
    *(uint8_t*)0x7fff001febf7 = t884;
    *(uint8_t*)0x7fff001febf6 = t885;
    *(uint8_t*)0x7fff001febf5 = t886;
    *(uint8_t*)0x7fff001febf4 = t887;
    *(uint8_t*)0x7fff001febf3 = t888;
    *(uint8_t*)0x7fff001febf2 = t889;
    *(uint8_t*)0x7fff001febf1 = t890;
    *(uint64_t*)0x7fff001febf0 = v10582;

    // 0x1418eb2ac: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10597;

    // 0x1418eb2e7: mov dword ptr [rbp - 0x150], eax
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x1418eb2f7: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v10354;

    // 0x1418eb301: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0xec;
    *(uint8_t*)0x7fff001fec46 = 0x20;
    *(uint8_t*)0x7fff001fec45 = 0xe1;
    *(uint8_t*)0x7fff001fec44 = 0x2b;
    *(uint8_t*)0x7fff001fec43 = 0x57;
    *(uint8_t*)0x7fff001fec42 = 0x9a;
    *(uint8_t*)0x7fff001fec41 = 0x56;
    *(uint64_t*)0x7fff001fec40 = v10681;

    // 0x1418eb319: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t891;
    *(uint8_t*)0x7fff001fecce = t892;
    *(uint8_t*)0x7fff001feccd = t893;
    *(uint8_t*)0x7fff001feccc = t894;
    *(uint8_t*)0x7fff001feccb = t895;
    *(uint8_t*)0x7fff001fecca = t896;
    *(uint8_t*)0x7fff001fecc9 = t897;
    *(uint64_t*)0x7fff001fecc8 = v10476;

    // 0x1418eb323: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = t898;
    *(uint8_t*)0x7fff001fec0e = t899;
    *(uint8_t*)0x7fff001fec0d = t900;
    *(uint8_t*)0x7fff001fec0c = t901;
    *(uint8_t*)0x7fff001fec0b = t902;
    *(uint8_t*)0x7fff001fec0a = t903;
    *(uint8_t*)0x7fff001fec09 = t904;
    *(uint64_t*)0x7fff001fec08 = v10703;

    // 0x1418eb340: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t905;
    *(uint8_t*)0x7fff001fed16 = t906;
    *(uint8_t*)0x7fff001fed15 = t907;
    *(uint8_t*)0x7fff001fed14 = t908;
    *(uint8_t*)0x7fff001fed13 = t909;
    *(uint8_t*)0x7fff001fed12 = t910;
    *(uint8_t*)0x7fff001fed11 = t911;
    *(uint64_t*)0x7fff001fed10 = v10752;

    // 0x1418eb351: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t912;
    *(uint8_t*)0x7fff001fecd6 = t913;
    *(uint8_t*)0x7fff001fecd5 = t914;
    *(uint8_t*)0x7fff001fecd4 = t915;
    *(uint8_t*)0x7fff001fecd3 = t916;
    *(uint8_t*)0x7fff001fecd2 = t917;
    *(uint8_t*)0x7fff001fecd1 = t918;
    *(uint64_t*)0x7fff001fecd0 = v10776;

    // 0x1418eb36e: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v10803;

    // 0x1418eb3e9: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x7e;
    *(uint8_t*)0x7fff001fec4e = 0xda;
    *(uint8_t*)0x7fff001fec4d = 0x91;
    *(uint8_t*)0x7fff001fec4c = 0x8e;
    *(uint8_t*)0x7fff001fec4b = 0xc6;
    *(uint8_t*)0x7fff001fec4a = 0x9e;
    *(uint8_t*)0x7fff001fec49 = 0x28;
    *(uint64_t*)0x7fff001fec48 = v10943;

    // 0x1418eb400: mov qword ptr [rbp - 0xd8], r11
    *(uint64_t*)0x7fff001fed58 = v10885;

    // 0x1418eb42c: mov qword ptr [rbp - 0x200], r10
    *(uint8_t*)0x7fff001fec37 = 0x6;
    *(uint8_t*)0x7fff001fec36 = 0x98;
    *(uint8_t*)0x7fff001fec35 = 0x93;
    *(uint8_t*)0x7fff001fec34 = 0xe0;
    *(uint8_t*)0x7fff001fec33 = 0x9a;
    *(uint8_t*)0x7fff001fec32 = 0x15;
    *(uint8_t*)0x7fff001fec31 = 0x5e;
    *(uint64_t*)0x7fff001fec30 = v10930;

    // 0x1418eb440: mov qword ptr [rbp - 0x1e0], r10
    *(uint8_t*)0x7fff001fec57 = 0xc4;
    *(uint8_t*)0x7fff001fec56 = 0xe7;
    *(uint8_t*)0x7fff001fec55 = 0x59;
    *(uint8_t*)0x7fff001fec54 = 0x52;
    *(uint8_t*)0x7fff001fec53 = 0xaa;
    *(uint8_t*)0x7fff001fec52 = 0x2c;
    *(uint8_t*)0x7fff001fec51 = 0x9f;
    *(uint64_t*)0x7fff001fec50 = v11047;

    // 0x1418eb4ac: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0xda;
    *(uint8_t*)0x7fff001fec5e = 0xa5;
    *(uint8_t*)0x7fff001fec5d = 0xb0;
    *(uint8_t*)0x7fff001fec5c = 0xeb;
    *(uint8_t*)0x7fff001fec5b = 0xd5;
    *(uint8_t*)0x7fff001fec5a = 0xd8;
    *(uint8_t*)0x7fff001fec59 = 0xfb;
    *(uint64_t*)0x7fff001fec58 = v11169;

    // 0x1418eb4c4: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v11191;

    // 0x1418eb4cf: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v10396;

    // 0x1418eb5a3: mov qword ptr [rbp - 0x1c8], r8
    *(uint8_t*)0x7fff001fec6f = 0x7;
    *(uint8_t*)0x7fff001fec6e = 0x3;
    *(uint8_t*)0x7fff001fec6d = 0xd8;
    *(uint8_t*)0x7fff001fec6c = 0x82;
    *(uint8_t*)0x7fff001fec6b = 0x11;
    *(uint8_t*)0x7fff001fec6a = 0xee;
    *(uint8_t*)0x7fff001fec69 = 0xfb;
    *(uint64_t*)0x7fff001fec68 = v11440;

    // 0x1418eb5b3: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x39;
    *(uint8_t*)0x7fff001fec66 = 0x13;
    *(uint8_t*)0x7fff001fec65 = 0x40;
    *(uint8_t*)0x7fff001fec64 = 0x61;
    *(uint8_t*)0x7fff001fec63 = 0x49;
    *(uint8_t*)0x7fff001fec62 = 0x8d;
    *(uint8_t*)0x7fff001fec61 = 0xb6;
    *(uint64_t*)0x7fff001fec60 = v11461;

    // 0x1418eb5bd: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = t919;
    *(uint8_t*)0x7fff001fed36 = t920;
    *(uint8_t*)0x7fff001fed35 = t921;
    *(uint8_t*)0x7fff001fed34 = t922;
    *(uint8_t*)0x7fff001fed33 = t923;
    *(uint8_t*)0x7fff001fed32 = t924;
    *(uint8_t*)0x7fff001fed31 = t925;
    *(uint64_t*)0x7fff001fed30 = v10789;

    // 0x1418eb5cc: mov qword ptr [rbp - 0x1c0], r9
    *(uint8_t*)0x7fff001fec77 = 0x67;
    *(uint8_t*)0x7fff001fec76 = 0xee;
    *(uint8_t*)0x7fff001fec75 = 0xea;
    *(uint8_t*)0x7fff001fec74 = 0xe7;
    *(uint8_t*)0x7fff001fec73 = 0xff;
    *(uint8_t*)0x7fff001fec72 = 0xfd;
    *(uint8_t*)0x7fff001fec71 = 0xbb;
    *(uint64_t*)0x7fff001fec70 = v11516;

    // 0x1418eb611: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x2;
    *(uint8_t*)0x7fff001fec7e = 0x6a;
    *(uint8_t*)0x7fff001fec7d = 0x27;
    *(uint8_t*)0x7fff001fec7c = 0x8f;
    *(uint8_t*)0x7fff001fec7b = 0x73;
    *(uint8_t*)0x7fff001fec7a = 0xe8;
    *(uint8_t*)0x7fff001fec79 = 0xa2;
    *(uint64_t*)0x7fff001fec78 = v11601;

    // 0x1418eb654: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t926;
    *(uint8_t*)0x7fff001fed56 = t927;
    *(uint8_t*)0x7fff001fed55 = t928;
    *(uint8_t*)0x7fff001fed54 = t929;
    *(uint8_t*)0x7fff001fed53 = t930;
    *(uint8_t*)0x7fff001fed52 = t931;
    *(uint8_t*)0x7fff001fed51 = t932;
    *(uint64_t*)0x7fff001fed50 = v11665;

    // 0x1418eb65e: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t933;
    *(uint8_t*)0x7fff001fed86 = t934;
    *(uint8_t*)0x7fff001fed85 = t935;
    *(uint8_t*)0x7fff001fed84 = t936;
    *(uint8_t*)0x7fff001fed83 = t937;
    *(uint8_t*)0x7fff001fed82 = t938;
    *(uint8_t*)0x7fff001fed81 = t939;
    *(uint64_t*)0x7fff001fed80 = v11680;

    // 0x1418eb72b: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = 0x8d;
    *(uint8_t*)0x7fff001fec86 = 0xff;
    *(uint8_t*)0x7fff001fec85 = 0xef;
    *(uint8_t*)0x7fff001fec84 = 0xcf;
    *(uint8_t*)0x7fff001fec83 = 0x3b;
    *(uint8_t*)0x7fff001fec82 = 0xfa;
    *(uint8_t*)0x7fff001fec81 = 0xfa;
    *(uint64_t*)0x7fff001fec80 = v11925;

    // 0x1418eb76f: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0xb8;
    *(uint8_t*)0x7fff001fec8e = 0x22;
    *(uint8_t*)0x7fff001fec8d = 0x7b;
    *(uint8_t*)0x7fff001fec8c = 0xbf;
    *(uint8_t*)0x7fff001fec8b = 0xed;
    *(uint8_t*)0x7fff001fec8a = 0x1b;
    *(uint8_t*)0x7fff001fec89 = 0xd8;
    *(uint64_t*)0x7fff001fec88 = v12003;

    // 0x1418eb782: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v12032;

    // 0x1418eb7f0: mov qword ptr [rbp - 0x210], r12
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x7f;
    *(uint8_t*)0x7fff001fec24 = 0xff;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x1f;
    *(uint8_t*)0x7fff001fec21 = 0xee;
    *(uint64_t*)0x7fff001fec20 = v10278;

    // 0x1418eb80d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v12206;

    // 0x1418eb81d: mov r15d, r14d
    *(bytes<0>*)<sym> = t940;

    // 0x1418eb820: and r15d, ecx
    *(bytes<0>*)<sym> = t941;

    // 0x1418eb828: mov edi, r14d
    *(bytes<0>*)<sym> = t940;

    // 0x1418eb82b: and edi, ebx
    *(bytes<0>*)<sym> = t942;

    // 0x1418eb842: mov dword ptr [rbp - 0x28], edi
    *(uint8_t*)0x7fff001fee0b = t943;
    *(uint8_t*)0x7fff001fee0a = t944;
    *(uint8_t*)0x7fff001fee09 = t945;
    *(uint32_t*)0x7fff001fee08 = v12244;

    // 0x1418eb845: shr r15d, 0xc
    *(bytes<0>*)<sym> = t946;

    // 0x1418eb867: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v12337;

    // 0x1418eb879: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v12371;

    // 0x1418eb885: mov qword ptr [rbp - 0x198], r13
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v12390;

    // 0x1418eb88f: mov qword ptr [rbp - 0x1a0], r11
    *(uint8_t*)0x7fff001fec97 = 0xff;
    *(uint8_t*)0x7fff001fec96 = 0xff;
    *(uint8_t*)0x7fff001fec95 = 0xff;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0xff;
    *(uint8_t*)0x7fff001fec92 = 0xff;
    *(uint8_t*)0x7fff001fec91 = 0xff;
    *(uint64_t*)0x7fff001fec90 = v12405;

    // 0x1418eb8a6: lea edx, [rsi + rax]
    *(bytes<0>*)<sym> = t947;

    // 0x1418eb8a9: and edx, r9d
    *(bytes<0>*)<sym> = t948;

    // 0x1418eb8ac: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t949;
    *(uint8_t*)0x7fff001fedf6 = t950;
    *(uint8_t*)0x7fff001fedf5 = t951;
    *(uint8_t*)0x7fff001fedf4 = t952;
    *(uint8_t*)0x7fff001fedf3 = t953;
    *(uint8_t*)0x7fff001fedf2 = t954;
    *(uint8_t*)0x7fff001fedf1 = t955;
    *(uint64_t*)0x7fff001fedf0 = v12439;

    // 0x1418eb8b0: lea r12d, [rax + rsi]
    *(bytes<0>*)<sym> = t947;

    // 0x1418eb8b4: add r12d, 8
    *(bytes<0>*)<sym> = t956;

    // 0x1418eb8b8: and r12d, r9d
    *(bytes<0>*)<sym> = t957;

    // 0x1418eb8c5: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t958;
    *(uint8_t*)0x7fff001fee26 = t959;
    *(uint8_t*)0x7fff001fee25 = t960;
    *(uint8_t*)0x7fff001fee24 = t961;
    *(uint8_t*)0x7fff001fee23 = t962;
    *(uint8_t*)0x7fff001fee22 = t963;
    *(uint8_t*)0x7fff001fee21 = t964;
    *(uint64_t*)0x7fff001fee20 = v12479;

    // 0x1418eb8d3: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v12508;

    // 0x1418eb8e1: mov r13d, esi
    *(bytes<0>*)<sym> = t965;

    // 0x1418eb8e4: and r13d, ecx
    *(bytes<0>*)<sym> = t966;

    // 0x1418eb8ed: and esi, r14d
    *(bytes<0>*)<sym> = t967;

    // 0x1418eb8f6: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v12555;

    // 0x1418eb8fd: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t968;
    *(uint8_t*)0x7fff001fed46 = t969;
    *(uint8_t*)0x7fff001fed45 = t970;
    *(uint8_t*)0x7fff001fed44 = t971;
    *(uint8_t*)0x7fff001fed43 = t972;
    *(uint8_t*)0x7fff001fed42 = t973;
    *(uint8_t*)0x7fff001fed41 = t974;
    *(uint64_t*)0x7fff001fed40 = v12546;

    // 0x1418eb904: lea eax, [r11 + rdx]
    *(bytes<0>*)<sym> = t975;

    // 0x1418eb913: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v12594;

    // 0x1418eb92d: imul edx, r9d
    *(bytes<0>*)<sym> = t976;

    // 0x1418eb931: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t977;
    *(uint8_t*)0x7fff001fed9e = t978;
    *(uint8_t*)0x7fff001fed9d = t979;
    *(uint8_t*)0x7fff001fed9c = t980;
    *(uint8_t*)0x7fff001fed9b = t981;
    *(uint8_t*)0x7fff001fed9a = t982;
    *(uint8_t*)0x7fff001fed99 = t983;
    *(uint64_t*)0x7fff001fed98 = v12640;

    // 0x1418eb93b: imul edx, r15d
    *(bytes<0>*)<sym> = t984;

    // 0x1418eb93f: mov dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fedab = t985;
    *(uint8_t*)0x7fff001fedaa = t986;
    *(uint8_t*)0x7fff001feda9 = t987;
    *(uint32_t*)0x7fff001feda8 = v12657;

    // 0x1418eb945: shl edx, 0xc
    *(bytes<0>*)<sym> = t988;

    // 0x1418eb948: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t989;
    *(uint8_t*)0x7fff001fedbe = t990;
    *(uint8_t*)0x7fff001fedbd = t991;
    *(uint8_t*)0x7fff001fedbc = t992;
    *(uint8_t*)0x7fff001fedbb = t993;
    *(uint8_t*)0x7fff001fedba = t994;
    *(uint8_t*)0x7fff001fedb9 = t995;
    *(uint64_t*)0x7fff001fedb8 = v12670;

    // 0x1418eb952: imul ecx, r9d
    *(bytes<0>*)<sym> = t996;

    // 0x1418eb956: mov dword ptr [rbp - 0xbc], ecx
    *(uint8_t*)0x7fff001fed77 = t997;
    *(uint8_t*)0x7fff001fed76 = t998;
    *(uint8_t*)0x7fff001fed75 = t999;
    *(uint8_t*)0x7fff001fed74 = t1000;
    *(uint32_t*)0x7fff001fed74 = v12702;

    // 0x1418eb95f: shl r9d, 0xc
    *(bytes<0>*)<sym> = t1001;

    // 0x1418eb963: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = t1002;
    *(uint8_t*)0x7fff001feca6 = t1003;
    *(uint8_t*)0x7fff001feca5 = t1004;
    *(uint8_t*)0x7fff001feca4 = t1005;
    *(uint8_t*)0x7fff001feca3 = t1006;
    *(uint8_t*)0x7fff001feca2 = t1007;
    *(uint8_t*)0x7fff001feca1 = t1008;
    *(uint64_t*)0x7fff001feca0 = v12717;

    // 0x1418eb978: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v12744;

    // 0x1418eb98c: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v12775;

    // 0x1418eb996: shr ecx, 0xc
    *(bytes<0>*)<sym> = t1009;

    // 0x1418eb999: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = t1010;
    *(uint8_t*)0x7fff001fede2 = t1011;
    *(uint8_t*)0x7fff001fede1 = t1012;
    *(uint32_t*)0x7fff001fede0 = v12795;

    // 0x1418eb9aa: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v12818;

    // 0x1418eb9b4: cmp dword ptr [rbp - 0x14], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418eb9bb: mov dword ptr [rbp - 0x14], r14d
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x1418eb9d1: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418eb9d7: mov dword ptr [rbp - 0x70], esi
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1418eb9dc: cmp ecx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t1013;

    // 0x1418eb9ec: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001fed6b = t981;
    *(uint8_t*)0x7fff001fed6a = t982;
    *(uint8_t*)0x7fff001fed69 = t983;
    *(uint32_t*)0x7fff001fed68 = v12639;

    // 0x1418eb9f2: add eax, ecx
    *(bytes<0>*)<sym> = t1014;

    // 0x1418eb9f8: mov dword ptr [rbp - 0xc4], ecx
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x1418eba06: add ecx, r9d
    *(bytes<0>*)<sym> = t1015;

    // 0x1418eba09: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = t1016;
    *(uint8_t*)0x7fff001fed72 = t1017;
    *(uint8_t*)0x7fff001fed71 = t1018;
    *(uint32_t*)0x7fff001fed70 = v12965;

    // 0x1418eba0f: add eax, ecx
    *(bytes<0>*)<sym> = t1019;

    // 0x1418eba16: add eax, ebx
    *(bytes<0>*)<sym> = t1020;

    // 0x1418eba1a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t1021;
    *(uint8_t*)0x7fff001fed66 = t1022;
    *(uint8_t*)0x7fff001fed65 = t1023;
    *(uint8_t*)0x7fff001fed64 = t1024;
    *(uint8_t*)0x7fff001fed63 = t1025;
    *(uint8_t*)0x7fff001fed62 = t1026;
    *(uint8_t*)0x7fff001fed61 = t1027;
    *(uint64_t*)0x7fff001fed60 = v13007;

    // 0x1418eba21: and esi, r11d
    *(bytes<0>*)<sym> = t1028;

    // 0x1418eba2c: cmp r12d, 8
    *(bytes<0>*)<sym> = t1029;

    // 0x1418eba33: lea r9d, [rax + rcx]
    *(bytes<0>*)<sym> = t1030;

    // 0x1418eba50: add edx, ebx
    *(bytes<0>*)<sym> = t1031;

    // 0x1418eba54: test edx, 0xffffff
    *(bytes<0>*)<sym> = t1032;

    // 0x1418eba5d: and eax, ebx
    *(bytes<0>*)<sym> = t1033;

    // 0x1418eba7b: add edx, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t1034;

    // 0x1418eba87: mov dword ptr [rbp - 0x154], edx
    *(uint8_t*)0x7fff001fecdf = t1035;
    *(uint8_t*)0x7fff001fecde = t1036;
    *(uint8_t*)0x7fff001fecdd = t1037;
    *(uint8_t*)0x7fff001fecdc = t1038;
    *(uint32_t*)0x7fff001fecdc = v13146;

    // 0x1418eba8f: and edi, r8d
    *(bytes<0>*)<sym> = t1039;

    // 0x1418eba92: mov dword ptr [rbp - 0x14c], edi
    *(uint8_t*)0x7fff001fece7 = t1040;
    *(uint8_t*)0x7fff001fece6 = t1041;
    *(uint8_t*)0x7fff001fece5 = t1042;
    *(uint8_t*)0x7fff001fece4 = t1043;
    *(uint32_t*)0x7fff001fece4 = v13180;

    // 0x1418eba9a: cmp edi, esi
    *(bytes<0>*)<sym> = t1044;

    // 0x1418eba9f: or edx, eax
    *(bytes<0>*)<sym> = t1045;

    // 0x1418ebaa1: add edx, r14d
    *(bytes<0>*)<sym> = t1046;

    // 0x1418ebaa4: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t1047;
    *(uint8_t*)0x7fff001fee26 = t1048;
    *(uint8_t*)0x7fff001fee25 = t1049;
    *(uint8_t*)0x7fff001fee24 = t1050;
    *(uint8_t*)0x7fff001fee23 = t1051;
    *(uint8_t*)0x7fff001fee22 = t1052;
    *(uint8_t*)0x7fff001fee21 = t1053;
    *(uint64_t*)0x7fff001fee20 = v13221;

    // 0x1418ebaaa: test r9d, 0xffffff
    *(bytes<0>*)<sym> = t1054;

    // 0x1418ebab4: and eax, ecx
    *(bytes<0>*)<sym> = t1055;

    // 0x1418ebab6: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t1056;
    *(uint8_t*)0x7fff001fecbe = t1057;
    *(uint8_t*)0x7fff001fecbd = t1058;
    *(uint8_t*)0x7fff001fecbc = t1059;
    *(uint8_t*)0x7fff001fecbb = t1060;
    *(uint8_t*)0x7fff001fecba = t1061;
    *(uint8_t*)0x7fff001fecb9 = t1062;
    *(uint64_t*)0x7fff001fecb8 = v13257;

    // 0x1418ebacb: mov r11d, r8d
    *(bytes<0>*)<sym> = t1063;

    // 0x1418ebad3: and r11d, eax
    *(bytes<0>*)<sym> = t1064;

    // 0x1418ebae0: imul eax, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t1065;

    // 0x1418ebae4: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = t1066;
    *(uint8_t*)0x7fff001fee0a = t1067;
    *(uint8_t*)0x7fff001fee09 = t1068;
    *(uint32_t*)0x7fff001fee08 = v13315;

    // 0x1418ebae7: shr r8d, 0xc
    *(bytes<0>*)<sym> = t1069;

    // 0x1418ebb04: mov dword ptr [rbp - 0x6c], esi
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x1418ebb07: imul eax, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = t1070;

    // 0x1418ebb0e: mov dword ptr [rbp - 0x50], eax
    *(uint8_t*)0x7fff001fede3 = t1071;
    *(uint8_t*)0x7fff001fede2 = t1072;
    *(uint8_t*)0x7fff001fede1 = t1073;
    *(uint32_t*)0x7fff001fede0 = v13364;

    // 0x1418ebb1b: imul esi, eax
    *(bytes<0>*)<sym> = t1074;

    // 0x1418ebb1e: mov dword ptr [rbp - 0x30], esi
    *(uint8_t*)0x7fff001fee03 = t1075;
    *(uint8_t*)0x7fff001fee02 = t1076;
    *(uint8_t*)0x7fff001fee01 = t1077;
    *(uint32_t*)0x7fff001fee00 = v13380;

    // 0x1418ebb26: imul edi, eax
    *(bytes<0>*)<sym> = t1078;

    // 0x1418ebb29: mov dword ptr [rbp - 0x58], edi
    *(uint8_t*)0x7fff001feddb = t1079;
    *(uint8_t*)0x7fff001fedda = t1080;
    *(uint8_t*)0x7fff001fedd9 = t1081;
    *(uint32_t*)0x7fff001fedd8 = v13396;

    // 0x1418ebb2c: imul esi, r15d
    *(bytes<0>*)<sym> = t1082;

    // 0x1418ebb30: mov dword ptr [rbp - 0xf8], esi
    *(uint8_t*)0x7fff001fed3b = t1083;
    *(uint8_t*)0x7fff001fed3a = t1084;
    *(uint8_t*)0x7fff001fed39 = t1085;
    *(uint32_t*)0x7fff001fed38 = v13408;

    // 0x1418ebb3a: shr dword ptr [rbp - 0xbc], 0xc
    *(uint8_t*)0x7fff001fed77 = t1086;
    *(uint8_t*)0x7fff001fed76 = t1087;
    *(uint8_t*)0x7fff001fed75 = t1088;
    *(uint8_t*)0x7fff001fed74 = t1089;
    *(uint32_t*)0x7fff001fed74 = t1090;

    // 0x1418ebb41: shr dword ptr [rbp - 0x88], 0xc
    *(uint8_t*)0x7fff001fedab = t1091;
    *(uint8_t*)0x7fff001fedaa = t1092;
    *(uint8_t*)0x7fff001feda9 = t1093;
    *(uint32_t*)0x7fff001feda8 = t1094;

    // 0x1418ebb48: shr dword ptr [rbp - 0x80], 0xc
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1418ebb4f: imul r15d, eax
    *(bytes<0>*)<sym> = t1095;

    // 0x1418ebb56: imul eax, edx
    *(bytes<0>*)<sym> = t1096;

    // 0x1418ebb59: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t1097;
    *(uint8_t*)0x7fff001fee16 = t1098;
    *(uint8_t*)0x7fff001fee15 = t1099;
    *(uint8_t*)0x7fff001fee14 = t1100;
    *(uint8_t*)0x7fff001fee13 = t1101;
    *(uint8_t*)0x7fff001fee12 = t1102;
    *(uint8_t*)0x7fff001fee11 = t1103;
    *(uint64_t*)0x7fff001fee10 = v13478;

    // 0x1418ebb78: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ebb7d: mov dword ptr [rbp - 0xf0], eax
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1418ebb8d: add edx, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t1104;

    // 0x1418ebb9b: and r14d, edi
    *(bytes<0>*)<sym> = t1105;

    // 0x1418ebbac: lea edi, [rdx + rcx]
    *(bytes<0>*)<sym> = t1106;

    // 0x1418ebbaf: and edi, eax
    *(bytes<0>*)<sym> = t1107;

    // 0x1418ebbb3: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ebbcc: add r10d, ecx
    *(bytes<0>*)<sym> = t1108;

    // 0x1418ebbdc: and r10d, ebx
    *(bytes<0>*)<sym> = t1109;

    // 0x1418ebbe1: cmp edi, r10d
    *(bytes<0>*)<sym> = t1110;

    // 0x1418ebbee: add r15d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t1111;

    // 0x1418ebbf2: add r15d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t1112;

    // 0x1418ebbf6: add r15d, r8d
    *(bytes<0>*)<sym> = t1113;

    // 0x1418ebc0c: add r13d, r9d
    *(bytes<0>*)<sym> = t1114;

    // 0x1418ebc0f: mov eax, dword ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = t1090;

    // 0x1418ebc15: add eax, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t1115;

    // 0x1418ebc18: add eax, r13d
    *(bytes<0>*)<sym> = t1116;

    // 0x1418ebc1b: add eax, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t1117;

    // 0x1418ebc21: shl r15d, 0xc
    *(bytes<0>*)<sym> = t1118;

    // 0x1418ebc25: cmp r14d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t1119;

    // 0x1418ebc2c: adc eax, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = t1120;

    // 0x1418ebc32: cmp edi, r14d
    *(bytes<0>*)<sym> = t1121;

    // 0x1418ebc39: adc r13d, eax
    *(bytes<0>*)<sym> = t1122;

    // 0x1418ebc3c: add r13d, r15d
    *(bytes<0>*)<sym> = t1123;

    // 0x1418ebc3f: cmp dword ptr [rbp - 0x14c], esi
    *(bytes<0>*)<sym> = v13180;

    // 0x1418ebc45: adc r13d, ebx
    *(bytes<0>*)<sym> = t1124;

    // 0x1418ebc48: mov dword ptr [rbp - 8], r13d
    *(uint8_t*)0x7fff001fee2b = t1125;
    *(uint8_t*)0x7fff001fee2a = t1126;
    *(uint8_t*)0x7fff001fee29 = t1127;
    *(uint32_t*)0x7fff001fee28 = v13868;

    // 0x1418ebc70: add eax, r13d
    *(bytes<0>*)<sym> = t1128;

    // 0x1418ebc73: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t1129;
    *(uint8_t*)0x7fff001fee26 = t1130;
    *(uint8_t*)0x7fff001fee25 = t1131;
    *(uint8_t*)0x7fff001fee24 = t1132;
    *(uint8_t*)0x7fff001fee23 = t1133;
    *(uint8_t*)0x7fff001fee22 = t1134;
    *(uint8_t*)0x7fff001fee21 = t1135;
    *(uint64_t*)0x7fff001fee20 = v13922;

    // 0x1418ebc7e: add ecx, eax
    *(bytes<0>*)<sym> = t1136;

    // 0x1418ebdb8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xda2fac93ce7b6226;

    // 0x1418ebe1e: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t1137;
    *(uint8_t*)0x7fff001fedf6 = t1138;
    *(uint8_t*)0x7fff001fedf5 = t1139;
    *(uint8_t*)0x7fff001fedf4 = t1140;
    *(uint8_t*)0x7fff001fedf3 = t1141;
    *(uint8_t*)0x7fff001fedf2 = t1142;
    *(uint8_t*)0x7fff001fedf1 = t1143;
    *(uint64_t*)0x7fff001fedf0 = v14388;

    // 0x1418ebf50: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x273110ef9da04db1;

    // 0x1418ebf71: add ecx, esi
    *(bytes<0>*)<sym> = t1144;

    // 0x1418ebf73: add ecx, 2
    *(bytes<0>*)<sym> = t1145;

    // 0x1418ebf7b: and ecx, esi
    *(bytes<0>*)<sym> = t1146;

    // 0x1418ebf7f: cmp ecx, 2
    *(bytes<0>*)<sym> = t1147;

    // 0x1418ebf8d: add r9d, esi
    *(bytes<0>*)<sym> = t1148;

    // 0x1418ebf9d: test r9d, 0xffffff
    *(bytes<0>*)<sym> = t1149;

    // 0x1418ebfa8: and r8d, esi
    *(bytes<0>*)<sym> = t1150;

    // 0x1418ebfab: add r8d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t1151;

    // 0x1418ec13f: cmp r14, rax
    *(bytes<0>*)<sym> = 0xbc744483dd09c81a;

    // 0x1418ec14c: mov dword ptr [rbp - 0xd0], r10d
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1418ec174: mov dword ptr [rbp - 0x50], edi
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x1418ec17e: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v15444;

    // 0x1418ec1ea: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v15571;

    // 0x1418ec1ff: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v15591;

    // 0x1418ec213: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v15620;

    // 0x1418ec2ca: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v15828;

    // 0x1418ec316: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ec33e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v15972;

    // 0x1418ec35e: test ebx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ec369: cmp r13w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ec37e: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v16082;

    // 0x1418ec39a: cmp si, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ec3a2: test eax, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ec3af: test r15d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ec3cc: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v16230;

    // 0x1418ec484: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v16456;

    // 0x1418ec4bc: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x13;
    *(uint8_t*)0x7fff001fed9e = 0xb6;
    *(uint8_t*)0x7fff001fed9d = 0xeb;
    *(uint8_t*)0x7fff001fed9c = 0x38;
    *(uint8_t*)0x7fff001fed9b = 0xda;
    *(uint8_t*)0x7fff001fed9a = 0xd7;
    *(uint8_t*)0x7fff001fed99 = 0xb3;
    *(uint64_t*)0x7fff001fed98 = v16513;

    // 0x1418ec4c7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x13;
    *(uint8_t*)0x7fff001fed8e = 0xb6;
    *(uint8_t*)0x7fff001fed8d = 0xeb;
    *(uint8_t*)0x7fff001fed8c = 0x38;
    *(uint8_t*)0x7fff001fed8b = 0xda;
    *(uint8_t*)0x7fff001fed8a = 0xd7;
    *(uint8_t*)0x7fff001fed89 = 0xb3;
    *(uint64_t*)0x7fff001fed88 = v16526;

    // 0x1418ec4f0: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v16587;

    // 0x1418ec574: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v16718;

    // 0x1418ec5b7: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t1152;
    *(uint8_t*)0x7fff001fedae = t1153;
    *(uint8_t*)0x7fff001fedad = t1154;
    *(uint8_t*)0x7fff001fedac = t1155;
    *(uint8_t*)0x7fff001fedab = t1156;
    *(uint8_t*)0x7fff001fedaa = t1157;
    *(uint8_t*)0x7fff001feda9 = t1158;
    *(uint64_t*)0x7fff001feda8 = v16769;

    // 0x1418ec5c9: and r10d, esi
    *(bytes<0>*)<sym> = t1159;

    // 0x1418ec5eb: cmp rdx, r9
    *(bytes<0>*)<sym> = t1160;

    // 0x1418ec5ee: adc eax, r13d
    *(bytes<0>*)<sym> = t1161;

    // 0x1418ec5f4: cmp rdx, rcx
    *(bytes<0>*)<sym> = t1162;

    // 0x1418ec5f7: sbb eax, r10d
    *(bytes<0>*)<sym> = t1163;

    // 0x1418ec658: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x8d;
    *(uint8_t*)0x7fff001fedde = 0x60;
    *(uint8_t*)0x7fff001feddd = 0xb4;
    *(uint8_t*)0x7fff001feddc = 0xe3;
    *(uint8_t*)0x7fff001feddb = 0x10;
    *(uint8_t*)0x7fff001fedda = 0x95;
    *(uint8_t*)0x7fff001fedd9 = 0x5;
    *(uint64_t*)0x7fff001fedd8 = v17026;

    // 0x1418ec66b: test r14, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ec678: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v17072;

    // 0x1418ec79d: mov qword ptr [r12 + rcx], r9
    *(uint8_t*)0x7fff001fed7f = t1164;
    *(uint8_t*)0x7fff001fed7e = t1165;
    *(uint8_t*)0x7fff001fed7d = t1166;
    *(uint8_t*)0x7fff001fed7c = t1167;
    *(uint8_t*)0x7fff001fed7b = t1168;
    *(uint8_t*)0x7fff001fed7a = t1169;
    *(uint8_t*)0x7fff001fed79 = t1170;
    *(uint64_t*)0x7fff001fed78 = v17007;

    // 0x1418ec7b7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ec7e9: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v17495;

    // 0x1418ec7f7: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v17526;

    // 0x1418ec8fb: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xccf58b3b5b6f2f6;

    // 0x1418eca83: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v18277;

    // 0x1418ecabe: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v18346;

    // 0x1418ecb64: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v18571;

    // 0x1418ecb6f: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t1171;
    *(uint8_t*)0x7fff001fecfe = t1172;
    *(uint8_t*)0x7fff001fecfd = t1173;
    *(uint8_t*)0x7fff001fecfc = t1174;
    *(uint8_t*)0x7fff001fecfb = t1175;
    *(uint8_t*)0x7fff001fecfa = t1176;
    *(uint8_t*)0x7fff001fecf9 = t1177;
    *(uint64_t*)0x7fff001fecf8 = v18593;

    // 0x1418ecb99: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v18626;

    // 0x1418ecc0d: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v18473;

    // 0x1418ecc18: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t1178;
    *(uint8_t*)0x7fff001fecf6 = t1179;
    *(uint8_t*)0x7fff001fecf5 = t1180;
    *(uint8_t*)0x7fff001fecf4 = t1181;
    *(uint8_t*)0x7fff001fecf3 = t1182;
    *(uint8_t*)0x7fff001fecf2 = t1183;
    *(uint8_t*)0x7fff001fecf1 = t1184;
    *(uint64_t*)0x7fff001fecf0 = v18812;

    // 0x1418ecc90: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v18947;

    // 0x1418eccc0: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v18988;

    // 0x1418eccc7: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v19006;

    // 0x1418eccd1: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v17841;

    // 0x1418ecd59: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t1185;
    *(uint8_t*)0x7fff001fecee = t1186;
    *(uint8_t*)0x7fff001feced = t1187;
    *(uint8_t*)0x7fff001fecec = t1188;
    *(uint8_t*)0x7fff001feceb = t1189;
    *(uint8_t*)0x7fff001fecea = t1190;
    *(uint8_t*)0x7fff001fece9 = t1191;
    *(uint64_t*)0x7fff001fece8 = v19173;

    // 0x1418ece17: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v18211;

    // 0x1418ece2b: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v18743;

    // 0x1418eceb0: add r9d, ecx
    *(bytes<0>*)<sym> = t1192;

    // 0x1418ecec1: add r8d, r10d
    *(bytes<0>*)<sym> = t1193;

    // 0x1418ecec4: mov esi, r10d
    *(bytes<0>*)<sym> = t1193;

    // 0x1418ececc: and esi, edx
    *(bytes<0>*)<sym> = t1194;

    // 0x1418ecece: and r8d, edx
    *(bytes<0>*)<sym> = t1195;

    // 0x1418eced1: mov edi, ecx
    *(bytes<0>*)<sym> = t1192;

    // 0x1418eced3: and edi, edx
    *(bytes<0>*)<sym> = t1196;

    // 0x1418eced7: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ecedd: add r9d, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t1197;

    // 0x1418eceeb: add r9d, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t1198;

    // 0x1418ecefd: and edx, r9d
    *(bytes<0>*)<sym> = t1199;

    // 0x1418ecf0d: cmp edi, edx
    *(bytes<0>*)<sym> = t1200;

    // 0x1418ecf16: mov qword ptr [rdx], r15
    *(uint8_t*)0x7fff001fee47 = 0xc8;
    *(uint8_t*)0x7fff001fee46 = 0xea;
    *(uint8_t*)0x7fff001fee45 = 0x2;
    *(uint8_t*)0x7fff001fee44 = 0xeb;
    *(uint8_t*)0x7fff001fee43 = 0xaf;
    *(uint8_t*)0x7fff001fee42 = 0x89;
    *(uint8_t*)0x7fff001fee41 = 0xb2;
    *(uint64_t*)0x7fff001fee40 = v18485;

    // 0x1418ecf20: mov qword ptr [rdx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t1201;
    *(uint8_t*)0x7fff001fee4e = t1202;
    *(uint8_t*)0x7fff001fee4d = t1203;
    *(uint8_t*)0x7fff001fee4c = t1204;
    *(uint8_t*)0x7fff001fee4b = t1205;
    *(uint8_t*)0x7fff001fee4a = t1206;
    *(uint8_t*)0x7fff001fee49 = t1207;
    *(uint64_t*)0x7fff001fee48 = v19740;

    // 0x1418ecf2b: mov qword ptr [rdx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t1208;
    *(uint8_t*)0x7fff001fee76 = t1209;
    *(uint8_t*)0x7fff001fee75 = t1210;
    *(uint8_t*)0x7fff001fee74 = t1211;
    *(uint8_t*)0x7fff001fee73 = t1212;
    *(uint8_t*)0x7fff001fee72 = t1213;
    *(uint8_t*)0x7fff001fee71 = t1214;
    *(uint64_t*)0x7fff001fee70 = v19753;

    // 0x1418ecf33: mov qword ptr [rdx + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v19766;

    // 0x1418ecf37: mov qword ptr [rdx + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = t1215;
    *(uint8_t*)0x7fff001fee96 = t1216;
    *(uint8_t*)0x7fff001fee95 = t1217;
    *(uint8_t*)0x7fff001fee94 = t1218;
    *(uint8_t*)0x7fff001fee93 = t1219;
    *(uint8_t*)0x7fff001fee92 = t1220;
    *(uint8_t*)0x7fff001fee91 = t1221;
    *(uint64_t*)0x7fff001fee90 = v19107;

    // 0x1418ecf42: mov qword ptr [rdx + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t1222;
    *(uint8_t*)0x7fff001fef2e = t1223;
    *(uint8_t*)0x7fff001fef2d = t1224;
    *(uint8_t*)0x7fff001fef2c = t1225;
    *(uint8_t*)0x7fff001fef2b = t1226;
    *(uint8_t*)0x7fff001fef2a = t1227;
    *(uint8_t*)0x7fff001fef29 = t1228;
    *(uint64_t*)0x7fff001fef28 = v19790;

    // 0x1418ecf49: mov qword ptr [rdx + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v19469;

    // 0x1418ecf61: test edi, 0xffffff
    *(bytes<0>*)<sym> = t1039;

    // 0x1418ecf6c: or edx, esi
    *(bytes<0>*)<sym> = t1229;

    // 0x1418ecf6e: add edx, r10d
    *(bytes<0>*)<sym> = t1230;

    // 0x1418ecf71: add edx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t1231;

    // 0x1418ecfb1: mov qword ptr [rbx + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t1232;
    *(uint8_t*)0x7fff001fef3e = t1233;
    *(uint8_t*)0x7fff001fef3d = t1234;
    *(uint8_t*)0x7fff001fef3c = t1235;
    *(uint8_t*)0x7fff001fef3b = t1236;
    *(uint8_t*)0x7fff001fef3a = t1237;
    *(uint8_t*)0x7fff001fef39 = t1238;
    *(uint64_t*)0x7fff001fef38 = v19952;

    // 0x1418ed038: mov qword ptr [rbx + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t1239;
    *(uint8_t*)0x7fff001fef66 = t1240;
    *(uint8_t*)0x7fff001fef65 = t1241;
    *(uint8_t*)0x7fff001fef64 = t1242;
    *(uint8_t*)0x7fff001fef63 = t1243;
    *(uint8_t*)0x7fff001fef62 = t1244;
    *(uint8_t*)0x7fff001fef61 = t1245;
    *(uint64_t*)0x7fff001fef60 = v20100;

    // 0x1418ed065: mov qword ptr [rbx + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t1246;
    *(uint8_t*)0x7fff001fef96 = t1247;
    *(uint8_t*)0x7fff001fef95 = t1248;
    *(uint8_t*)0x7fff001fef94 = t1249;
    *(uint8_t*)0x7fff001fef93 = t1250;
    *(uint8_t*)0x7fff001fef92 = t1251;
    *(uint8_t*)0x7fff001fef91 = t1252;
    *(uint64_t*)0x7fff001fef90 = v20161;

    // 0x1418ed085: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1253;
    *(uint8_t*)0x7fff001fefb6 = t1254;
    *(uint8_t*)0x7fff001fefb5 = t1255;
    *(uint8_t*)0x7fff001fefb4 = t1256;
    *(uint8_t*)0x7fff001fefb3 = t1257;
    *(uint8_t*)0x7fff001fefb2 = t1258;
    *(uint8_t*)0x7fff001fefb1 = t1259;
    *(uint64_t*)0x7fff001fefb0 = v20196;

    // 0x1418ed10d: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xfe;
    *(uint8_t*)0x7fff001fefde = 0x8e;
    *(uint8_t*)0x7fff001fefdd = 0x64;
    *(uint8_t*)0x7fff001fefdc = 0xd4;
    *(uint8_t*)0x7fff001fefdb = 0x27;
    *(uint8_t*)0x7fff001fefda = 0xfd;
    *(uint8_t*)0x7fff001fefd9 = 0xad;
    *(uint64_t*)0x7fff001fefd8 = v20337;

    // 0x14124d53b: push rbp
    *(uint8_t*)0x7fff001fee37 = t1260;
    *(uint8_t*)0x7fff001fee36 = t1261;
    *(uint8_t*)0x7fff001fee35 = t1262;
    *(uint8_t*)0x7fff001fee34 = t1263;
    *(uint8_t*)0x7fff001fee33 = t1264;
    *(uint8_t*)0x7fff001fee32 = t1265;
    *(uint8_t*)0x7fff001fee31 = t1266;
    *(uint64_t*)0x7fff001fee30 = v20538;

    // 0x14124d54a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xc8;
    *(uint8_t*)0x7fff001fed3e = 0xea;
    *(uint8_t*)0x7fff001fed3d = 0x2;
    *(uint8_t*)0x7fff001fed3c = 0xeb;
    *(uint8_t*)0x7fff001fed3b = 0xaf;
    *(uint8_t*)0x7fff001fed3a = 0x89;
    *(uint8_t*)0x7fff001fed39 = 0xb2;
    *(uint64_t*)0x7fff001fed38 = v20565;

    // 0x14124d556: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t1267;
    *(uint8_t*)0x7fff001fed86 = t1268;
    *(uint8_t*)0x7fff001fed85 = t1269;
    *(uint8_t*)0x7fff001fed84 = t1270;
    *(uint8_t*)0x7fff001fed83 = t1271;
    *(uint8_t*)0x7fff001fed82 = t1272;
    *(uint8_t*)0x7fff001fed81 = t1273;
    *(uint64_t*)0x7fff001fed80 = v20578;

    // 0x14124d562: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t1274;
    *(uint8_t*)0x7fff001fed6e = t1275;
    *(uint8_t*)0x7fff001fed6d = t1276;
    *(uint8_t*)0x7fff001fed6c = t1277;
    *(uint8_t*)0x7fff001fed6b = t1278;
    *(uint8_t*)0x7fff001fed6a = t1279;
    *(uint8_t*)0x7fff001fed69 = t1280;
    *(uint64_t*)0x7fff001fed68 = v20591;

    // 0x14124d571: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t1281;
    *(uint8_t*)0x7fff001fed46 = t1282;
    *(uint8_t*)0x7fff001fed45 = t1283;
    *(uint8_t*)0x7fff001fed44 = t1284;
    *(uint8_t*)0x7fff001fed43 = t1285;
    *(uint8_t*)0x7fff001fed42 = t1286;
    *(uint8_t*)0x7fff001fed41 = t1287;
    *(uint64_t*)0x7fff001fed40 = v20604;

    // 0x14124d58b: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x40;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x3d;
    *(uint64_t*)0x7fff001fecd0 = v20619;

    // 0x14124d5b4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x500b901c2d14d2c4;

    // 0x14124d5fc: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v20621;

    // 0x14124d60a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v20752;

    // 0x14124d618: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t1288;
    *(uint8_t*)0x7fff001fed56 = t1289;
    *(uint8_t*)0x7fff001fed55 = t1290;
    *(uint8_t*)0x7fff001fed54 = t1291;
    *(uint8_t*)0x7fff001fed53 = t1292;
    *(uint8_t*)0x7fff001fed52 = t1293;
    *(uint8_t*)0x7fff001fed51 = t1294;
    *(uint64_t*)0x7fff001fed50 = v20765;

    // 0x14124d626: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t1295;
    *(uint8_t*)0x7fff001fed4e = t1296;
    *(uint8_t*)0x7fff001fed4d = t1297;
    *(uint8_t*)0x7fff001fed4c = t1298;
    *(uint8_t*)0x7fff001fed4b = t1299;
    *(uint8_t*)0x7fff001fed4a = t1300;
    *(uint8_t*)0x7fff001fed49 = t1301;
    *(uint64_t*)0x7fff001fed48 = v20778;

    // 0x14124d634: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t1302;
    *(uint8_t*)0x7fff001fecde = t1303;
    *(uint8_t*)0x7fff001fecdd = t1304;
    *(uint8_t*)0x7fff001fecdc = t1305;
    *(uint8_t*)0x7fff001fecdb = t1306;
    *(uint8_t*)0x7fff001fecda = t1307;
    *(uint8_t*)0x7fff001fecd9 = t1308;
    *(uint64_t*)0x7fff001fecd8 = v20791;

    // 0x14124d642: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t1309;
    *(uint8_t*)0x7fff001fee0e = t1310;
    *(uint8_t*)0x7fff001fee0d = t1311;
    *(uint8_t*)0x7fff001fee0c = t1312;
    *(uint8_t*)0x7fff001fee0b = t1313;
    *(uint8_t*)0x7fff001fee0a = t1314;
    *(uint8_t*)0x7fff001fee09 = t1315;
    *(uint64_t*)0x7fff001fee08 = v20804;

    // 0x14124d64d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t1316;
    *(uint8_t*)0x7fff001fed5e = t1317;
    *(uint8_t*)0x7fff001fed5d = t1318;
    *(uint8_t*)0x7fff001fed5c = t1319;
    *(uint8_t*)0x7fff001fed5b = t1320;
    *(uint8_t*)0x7fff001fed5a = t1321;
    *(uint8_t*)0x7fff001fed59 = t1322;
    *(uint64_t*)0x7fff001fed58 = v20817;

    // 0x14124d65e: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x6a;
    *(uint8_t*)0x7fff001fedf6 = 0x9a;
    *(uint8_t*)0x7fff001fedf5 = 0xd4;
    *(uint8_t*)0x7fff001fedf4 = 0x25;
    *(uint8_t*)0x7fff001fedf3 = 0x89;
    *(uint8_t*)0x7fff001fedf2 = 0x69;
    *(uint8_t*)0x7fff001fedf1 = 0x70;
    *(uint64_t*)0x7fff001fedf0 = v20733;

    // 0x14124d67b: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x2;
    *(uint64_t*)0x7fff001fee28 = v20845;

    // 0x14124d6b6: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v20617;

    // 0x14124d700: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v20976;

    // 0x14124d716: cmp edi, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x14124d720: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14124d7c8: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x43;
    *(uint8_t*)0x7fff001fedee = 0x51;
    *(uint8_t*)0x7fff001feded = 0x18;
    *(uint8_t*)0x7fff001fedec = 0xab;
    *(uint8_t*)0x7fff001fedeb = 0xdb;
    *(uint8_t*)0x7fff001fedea = 0xc7;
    *(uint8_t*)0x7fff001fede9 = 0xaf;
    *(uint64_t*)0x7fff001fede8 = v21158;

    // 0x14124d7ef: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v21104;

    // 0x14124d822: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14124d836: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0xfe;
    *(uint8_t*)0x7fff001fedfe = 0x8e;
    *(uint8_t*)0x7fff001fedfd = 0x64;
    *(uint8_t*)0x7fff001fedfc = 0xd4;
    *(uint8_t*)0x7fff001fedfb = 0x27;
    *(uint8_t*)0x7fff001fedfa = 0xfd;
    *(uint8_t*)0x7fff001fedf9 = 0xad;
    *(uint64_t*)0x7fff001fedf8 = v20634;

    // 0x14124d84d: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v21411;

    // 0x14124d876: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0xff;
    *(uint8_t*)0x7fff001fee16 = 0xff;
    *(uint8_t*)0x7fff001fee15 = 0xff;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0xff;
    *(uint8_t*)0x7fff001fee12 = 0xff;
    *(uint8_t*)0x7fff001fee11 = 0xfd;
    *(uint64_t*)0x7fff001fee10 = v21502;

    // 0x14124d896: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v21545;

    // 0x14124d8d0: cmp ebx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x14124d8da: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14124d998: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0xe5;
    *(uint8_t*)0x7fff001feda6 = 0x40;
    *(uint8_t*)0x7fff001feda5 = 0xeb;
    *(uint8_t*)0x7fff001feda4 = 0xc3;
    *(uint8_t*)0x7fff001feda3 = 0x15;
    *(uint8_t*)0x7fff001feda2 = 0xbe;
    *(uint8_t*)0x7fff001feda1 = 0xb;
    *(uint64_t*)0x7fff001feda0 = v21817;

    // 0x14124d9b1: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v21913;

    // 0x14124d9f4: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v21993;

    // 0x14124dadc: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v20662;

    // 0x14124daf5: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14124db0c: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v22159;

    // 0x14124db3c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14124db7c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14124db87: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v22462;

    // 0x14124dbbd: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v22523;

    // 0x14124dbcb: cmp esi, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x14124dbd5: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v22575;

    // 0x14124dbdc: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14124dbed: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v22619;

    // 0x14124dce2: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14124dd92: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v23091;

    // 0x14124ddbf: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v23157;

    // 0x14124ddcd: cmp edx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x14124ddd4: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14124dde2: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v23229;

    // 0x14124de63: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14124dea3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14124dee0: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;
```
