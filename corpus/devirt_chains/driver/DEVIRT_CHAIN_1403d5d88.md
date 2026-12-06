# Devirtualized pseudocode — chain driver_1403d5d88

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d5d88` |
| seed | `0x21e0dc830db5d47e` |
| insns_emulated | `4000` |
| expected_insns | `6408` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x141b93b20` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3592 |
| raw mem_writes | 2580 |
| stmts after lifting | 6172 |
| constant-only writes before fold | 4421 |
| constant-only writes after fold  | 4421 |
| byte-stores coalesced | 260 |
| stmts killed by DCE | 3035 |
| CSE duplicate RHS avoided | 34 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x35416b87d1f5d2ba
   rcx = 0x0
   rdx = 0x35416b87d1f5d2ba
   r12 = 0xef149a8ce8886a99
   r13 = 0x2b7d83
   rsp = 0x7fff001fe980
   rip = 0x141b93b24
```

## CSE common sub-expressions

```
    t1 = (v2879 - v2831)
    t2 = (v2891 - v2837)
    t3 = (v2901 + v2893)
    t4 = (v2837 + v2831)
    t5 = (v2915 + v2911)
    t6 = (v2940 + v2831)
    t7 = (v2942 + v2933)
    t8 = (v3183 + v2883)
    t9 = (v2883 - v3221)
   t10 = (v3236 + v3228)
   t11 = (v3221 + v2831)
   t12 = (v3250 + v3246)
   t13 = (v3344 ^ v3342)
   t14 = (v3346 * v3342)
   t15 = (v3357 >> 0x3c)
   t16 = (v3366 >> 0x20)
   t17 = (v3368 >> (zext<64>(extract<7:0>(v3359)) & 0x3f))
   t18 = (v3384 ^ v3382)
   t19 = (v3386 * v3382)
   t20 = (v3397 >> 0x3c)
   t21 = (v3406 >> 0x20)
   t22 = (v3408 >> (zext<64>(extract<7:0>(v3399)) & 0x3f))
   t23 = (v3375 ^ v3353)
   t24 = (v3422 * v3342)
   t25 = (v3415 ^ v3393)
   t26 = (v3433 * v3382)
   t27 = (v3429 ^ v3440)
   t28 = (v3451 ^ v3444)
   t29 = (v3475 ^ v3473)
   t30 = (v3488 * v3473)
   t31 = (v3499 >> 0x3c)
   t32 = (v3508 >> 0x20)
   t33 = (v3510 >> (zext<64>(extract<7:0>(v3501)) & 0x3f))
   t34 = (v3517 ^ v3495)
   t35 = (v3524 * v3473)
   t36 = (v3531 ^ v3440)
   t37 = (v3553 ^ v3535)
   t38 = (v3155 + v3616)
   t39 = (v3701 | v3460)
   t40 = concat(0x0, ((v3708 == 1) ? 0x1 : 0x0))
   t41 = (v3340 ^ v3712)
   t42 = (v3714 * v3712)
   t43 = (v3725 >> 0x3c)
   t44 = (v3734 >> 0x20)
   t45 = (v3736 >> (zext<64>(extract<7:0>(v3727)) & 0x3f))
   t46 = (v3743 ^ v3721)
   t47 = (v3750 * v3712)
   t48 = (v3757 ^ v3440)
   t49 = (v3768 ^ v3761)
   t50 = concat(0x0, ((v3775 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v3792)
   t52 = (v3811 * v3793)
   t53 = (v3817 - v3813)
   t54 = (v3833 + v3813)
   t55 = (v3852 + v3860)
   t56 = zext<?>(v3875)
   t57 = (v3880 ^ v3878)
   t58 = (v3882 * v3878)
   t59 = (v3893 >> 0x3c)
   t60 = (v3902 >> 0x20)
   t61 = (v3904 >> (zext<64>(extract<7:0>(v3895)) & 0x3f))
   t62 = (v3911 ^ v3889)
   t63 = (v3918 * v3878)
   t64 = (v3931 ^ v3929)
   t65 = (v3933 * v3929)
   t66 = (v3944 >> 0x3c)
   t67 = (v3953 >> 0x20)
   t68 = (v3955 >> (zext<64>(extract<7:0>(v3946)) & 0x3f))
   t69 = (v3962 ^ v3940)
   t70 = (v3969 * v3929)
   t71 = (v3976 ^ v3925)
   t72 = (v3987 ^ v3980)
   t73 = (v3998 ^ v3996)
   t74 = (v4011 * v3996)
   t75 = (v4022 >> 0x3c)
   t76 = (v4031 >> 0x20)
   t77 = (v4033 >> (zext<64>(extract<7:0>(v4024)) & 0x3f))
   t78 = (v4040 ^ v4018)
   t79 = (v4047 * v3996)
   t80 = (v4054 ^ v3925)
   t81 = (v4076 ^ v4058)
   t82 = (v4078 | v3989)
   t83 = concat(0x0, ((v4118 == 1) ? 0x1 : 0x0))
   t84 = (v4135 ^ v4133)
   t85 = (v4137 * v4133)
   t86 = (v4148 >> 0x3c)
   t87 = (v4157 >> 0x20)
   t88 = (v4159 >> (zext<64>(extract<7:0>(v4150)) & 0x3f))
   t89 = (v4166 ^ v4144)
   t90 = (v4173 * v4133)
   t91 = (v4180 ^ v3925)
   t92 = (v4191 ^ v4184)
   t93 = concat(0x0, ((v4198 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v4215)
   t95 = (v4216 | v3793)
   t96 = (v4236 * v4246)
   t97 = (v4238 - v4264)
   t98 = (v4276 + v4264)
   t99 = (v4284 + v4292)
  t100 = zext<?>(v4307)
  t101 = (v4310 - v4312)
  t102 = (v4341 + v4314)
  t103 = (v4356 + v4348)
  t104 = (v4474 ^ v4472)
  t105 = (v4476 * v4472)
  t106 = (v4487 >> 0x3c)
  t107 = (v4496 >> 0x20)
  t108 = (v4498 >> (zext<64>(extract<7:0>(v4489)) & 0x3f))
  t109 = (v4514 ^ v4512)
  t110 = (v4516 * v4512)
  t111 = (v4527 >> 0x3c)
  t112 = (v4547 >> 0x20)
  t113 = (v4549 >> (zext<64>(extract<7:0>(v4529)) & 0x3f))
  t114 = (v4505 ^ v4483)
  t115 = (v4563 * v4472)
  t116 = (v4556 ^ v4523)
  t117 = (v4574 * v4512)
  t118 = (v4581 ^ v4570)
  t119 = (v4626 ^ v4619)
  t120 = concat(0x0, ((v4640 == 0) ? 0x1 : 0x0))
  t121 = (v4668 ^ v4655)
  t122 = (v4670 * v4655)
  t123 = (v4681 >> 0x3c)
  t124 = (v4690 >> 0x20)
  t125 = (v4692 >> (zext<64>(extract<7:0>(v4683)) & 0x3f))
  t126 = (v4699 ^ v4677)
  t127 = (v4706 * v4655)
  t128 = (v4713 ^ v4570)
  t129 = (v4735 ^ v4728)
  t130 = concat(0x0, ((v4749 == 0) ? 0x1 : 0x0))
  t131 = (v4744 | v4635)
  t132 = concat(0x0, ((v4776 == 1) ? 0x1 : 0x0))
  t133 = (v4308 ^ v4780)
  t134 = (v4782 * v4780)
  t135 = (v4793 >> 0x3c)
  t136 = (v4802 >> 0x20)
  t137 = (v4804 >> (zext<64>(extract<7:0>(v4795)) & 0x3f))
  t138 = (v4811 ^ v4789)
  t139 = (v4818 * v4780)
  t140 = (v4825 ^ v4570)
  t141 = concat(0x0, ((v4851 == 0) ? 0x1 : 0x0))
  t142 = concat(0x0, ((v4851 == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v4887)
  t144 = (v4906 | v4888)
  t145 = (v4908 * v4464)
  t146 = (v14183 ^ v14181)
  t147 = (v14185 * v14181)
  t148 = (v14196 >> 0x3c)
  t149 = (v14205 >> 0x20)
  t150 = (v14207 >> (zext<64>(extract<7:0>(v14198)) & 0x3f))
  t151 = (v14225 ^ v14221)
  t152 = (v14227 * v14221)
  t153 = (v14238 >> 0x3c)
  t154 = (v14247 >> 0x20)
  t155 = (v14249 >> (zext<64>(extract<7:0>(v14240)) & 0x3f))
  t156 = (v14265 ^ v14263)
  t157 = (v14267 * v14263)
  t158 = (v14278 >> 0x3c)
  t159 = (v14287 >> 0x20)
  t160 = (v14289 >> (zext<64>(extract<7:0>(v14280)) & 0x3f))
  t161 = (v14223 ^ v14303)
  t162 = (v14305 * v14303)
  t163 = (v14316 >> 0x3c)
  t164 = (v14325 >> 0x20)
  t165 = (v14327 >> (zext<64>(extract<7:0>(v14318)) & 0x3f))
  t166 = (v14411 - v14419)
  t167 = (v14399 + v14421)
  t168 = (v14437 + v14419)
  t169 = (v14445 + v14455)
  t170 = (v14214 ^ v14192)
  t171 = (v14557 * v14564)
  t172 = (v14566 ^ v4570)
  t173 = (v14256 ^ v14234)
  t174 = (v14588 * v14595)
  t175 = (v14296 ^ v14274)
  t176 = (v14601 * v14608)
  t177 = (v14597 ^ v14610)
  t178 = (v14621 ^ v14614)
  t179 = (v14334 ^ v14312)
  t180 = (v14643 * v14650)
  t181 = (v14652 ^ v14610)
  t182 = (v14674 ^ v14656)
  t183 = (v14694 + v14570)
  t184 = (v14696 * v4888)
  t185 = (v14676 | v14630)
  t186 = concat(0x0, ((v14731 == 1) ? 0x1 : 0x0))
  t187 = (v14746 ^ v14742)
  t188 = (v14748 * v14742)
  t189 = (v14759 >> 0x3c)
  t190 = (v14768 >> 0x20)
  t191 = (v14770 >> (zext<64>(extract<7:0>(v14761)) & 0x3f))
  t192 = (v14777 ^ v14755)
  t193 = (v14784 * v14742)
  t194 = (v14791 ^ v14610)
  t195 = (v14802 ^ v14795)
  t196 = concat(0x0, ((v14816 == 1) ? 0x1 : 0x0))
  t197 = (v14833 ^ v14831)
  t198 = (v14835 * v14831)
  t199 = (v14846 >> 0x3c)
  t200 = (v14855 >> 0x20)
  t201 = (v14857 >> (zext<64>(extract<7:0>(v14848)) & 0x3f))
  t202 = (v14873 ^ v14871)
  t203 = (v14875 * v14871)
  t204 = (v14886 >> 0x3c)
  t205 = (v14895 >> 0x20)
  t206 = (v14897 >> (zext<64>(extract<7:0>(v14888)) & 0x3f))
  t207 = (v14744 ^ v14911)
  t208 = (v14913 * v14911)
  t209 = (v14924 >> 0x3c)
  t210 = (v14933 >> 0x20)
  t211 = (v14935 >> (zext<64>(extract<7:0>(v14926)) & 0x3f))
  t212 = zext<?>(v15051)
  t213 = (v14864 ^ v14842)
  t214 = (v15070 * v15077)
  t215 = (v15079 ^ v14610)
  t216 = (v15083 - v15090)
  t217 = (v15100 + v15092)
  t218 = (v14904 ^ v14882)
  t219 = (v15110 * v15117)
  t220 = (v15119 ^ v3925)
  t221 = (v15102 * v15052)
  t222 = (v15141 + v15090)
  t223 = (v15123 - v15145)
  t224 = (v15161 + v15153)
  t225 = (v14942 ^ v14920)
  t226 = (v15171 * v15178)
  t227 = (v15180 ^ v3440)
  t228 = (v15163 * v4216)
  t229 = (v15202 + v15145)
  t230 = (v15184 - v15206)
  t231 = (v15222 + v15214)
  t232 = (v15224 * v3793)
  t233 = (v15232 + v15206)
  t234 = (v15270 - v15236)
  t235 = zext<?>(v15732)
  t236 = (v15280 + v15236)
  t237 = (v15753 - v15760)
  t238 = (v15776 + v15768)
  t239 = (v15946 - v15760)
  t240 = (v15966 + v15956)
  t241 = (v15760 + v2792)
  t242 = (v15998 + v15990)
  t243 = (v16062 | v4870)
  t244 = (v16071 | v15052)
  t245 = (v16064 | v16073)
  t246 = (v16100 * v16098)
  t247 = (v16106 * v15728)
  t248 = (v15733 + v16108)
  t249 = (v16112 * v16080)
  t250 = (v16098 * v16124)
  t251 = (v16108 - v16120)
  t252 = (v16126 + v16130)
  t253 = (v16130 + v16146)
  t254 = (v16130 + v16124)
  t255 = (v16120 + v16102)
  t256 = (v16138 * v16166)
  t257 = (v16148 - v16168)
  t258 = (v16150 - v16168)
  t259 = (v16158 + v16168)
  t260 = (v16180 - v16198)
  t261 = (v16188 + v16198)
  t262 = (v16261 | v14623)
  t263 = (v16263 | v14676)
  t264 = concat(0x0, ((v16301 == 0) ? 0x1 : 0x0))
  t265 = (v16309 ^ v16307)
  t266 = (v16311 * v16307)
  t267 = (v16322 >> 0x3c)
  t268 = (v16331 >> 0x20)
  t269 = (v16333 >> (zext<64>(extract<7:0>(v16324)) & 0x3f))
  t270 = (v16349 ^ v16347)
  t271 = (v16351 * v16347)
  t272 = (v16362 >> 0x3c)
  t273 = (v16371 >> 0x20)
  t274 = (v16373 >> (zext<64>(extract<7:0>(v16364)) & 0x3f))
  t275 = (v16387 - v16146)
  t276 = (v16399 + v16389)
  t277 = (v16401 + v16389)
  t278 = zext<?>(v16421)
  t279 = (v16447 | v16429)
  t280 = (v16449 | v16422)
  t281 = (v16405 - v16476)
  t282 = (v16483 * v16456)
  t283 = (v16413 - v16476)
  t284 = (v16506 - v16491)
  t285 = (v16476 + v16146)
  t286 = (v16522 + v16491)
  t287 = (v16538 + v16530)
  t288 = (v16575 * v16573)
  t289 = (v16579 - v2933)
  t290 = (v16591 + v16583)
  t291 = (v16601 | v4216)
  t292 = (v16603 * v16593)
  t293 = (v16340 ^ v16318)
  t294 = (v16614 * v16621)
  t295 = (v16380 ^ v16358)
  t296 = (v16627 * v16347)
  t297 = (v16634 ^ v16623)
  t298 = (v16645 ^ v16638)
  t299 = (v16654 + v16647)
  t300 = (v16668 & v16664)
  t301 = (v16656 + v16577)
  t302 = (v16677 & v16664)
  t303 = (v2818 - v16270)
  t304 = (v16704 * v16686)
  t305 = (v16706 + v16270)
  t306 = (v16666 >> 0x24)
  t307 = (v16656 >> 0x24)
  t308 = zext<?>(v16768)
  t309 = (v16769 << 0x24)
  t310 = (v17065 | v16679)
  t311 = (v17079 * v17072)
  t312 = (v3183 - v16577)
  t313 = (v17086 + v17090)
  t314 = (v17090 + v2997)
  t315 = (v17092 - v16610)
  t316 = (v17100 - v16610)
  t317 = (v16610 + v2982)
  t318 = (v17108 * v3793)
  t319 = (v17116 - v17132)
  t320 = (v17124 + v17132)
  t321 = (v17144 + v17172)
  t322 = (v17204 - v17197)
  t323 = (v17214 + v17206)
  t324 = (v17216 * v16686)
  t325 = (v17230 + v17224)
  t326 = (v23002 ^ v22998)
  t327 = (v23004 * v22998)
  t328 = (v23015 >> 0x3c)
  t329 = (v23024 >> 0x20)
  t330 = (v23026 >> (zext<64>(extract<7:0>(v23017)) & 0x3f))
  t331 = (v23000 ^ v23053)
  t332 = (v23055 * v23053)
  t333 = (v23066 >> 0x3c)
  t334 = (v23075 >> 0x20)
  t335 = (v23077 >> (zext<64>(extract<7:0>(v23068)) & 0x3f))
  t336 = (v23095 ^ v23091)
  t337 = (v23097 * v23091)
  t338 = (v23108 >> 0x3c)
  t339 = (v23117 >> 0x20)
  t340 = (v23119 >> (zext<64>(extract<7:0>(v23110)) & 0x3f))
  t341 = (v23093 ^ v23135)
  t342 = (v23137 * v23135)
  t343 = (v23148 >> 0x3c)
  t344 = (v23157 >> 0x20)
  t345 = (v23159 >> (zext<64>(extract<7:0>(v23150)) & 0x3f))
  t346 = (v23287 + v23285)
  t347 = (v23289 * v16456)
  t348 = (v23295 * v23285)
  t349 = extract<63:56>(v2048)
  t350 = extract<55:48>(v2048)
  t351 = extract<47:40>(v2048)
  t352 = extract<39:32>(v2048)
  t353 = extract<31:24>(v2048)
  t354 = extract<23:16>(v2048)
  t355 = extract<15:8>(v2048)
  t356 = extract<63:56>(v2050)
  t357 = extract<55:48>(v2050)
  t358 = extract<47:40>(v2050)
  t359 = extract<39:32>(v2050)
  t360 = extract<31:24>(v2050)
  t361 = extract<23:16>(v2050)
  t362 = extract<15:8>(v2050)
  t363 = extract<63:56>(v2054)
  t364 = extract<55:48>(v2054)
  t365 = extract<47:40>(v2054)
  t366 = extract<39:32>(v2054)
  t367 = extract<31:24>(v2054)
  t368 = extract<23:16>(v2054)
  t369 = extract<15:8>(v2054)
  t370 = extract<63:56>(v2058)
  t371 = extract<55:48>(v2058)
  t372 = extract<47:40>(v2058)
  t373 = extract<39:32>(v2058)
  t374 = extract<31:24>(v2058)
  t375 = extract<23:16>(v2058)
  t376 = extract<15:8>(v2058)
  t377 = extract<63:56>(v2056)
  t378 = extract<55:48>(v2056)
  t379 = extract<47:40>(v2056)
  t380 = extract<39:32>(v2056)
  t381 = extract<31:24>(v2056)
  t382 = extract<23:16>(v2056)
  t383 = extract<15:8>(v2056)
  t384 = extract<63:56>(v2051)
  t385 = extract<55:48>(v2051)
  t386 = extract<47:40>(v2051)
  t387 = extract<39:32>(v2051)
  t388 = extract<31:24>(v2051)
  t389 = extract<23:16>(v2051)
  t390 = extract<15:8>(v2051)
  t391 = extract<63:56>(v2053)
  t392 = extract<55:48>(v2053)
  t393 = extract<47:40>(v2053)
  t394 = extract<39:32>(v2053)
  t395 = extract<31:24>(v2053)
  t396 = extract<23:16>(v2053)
  t397 = extract<15:8>(v2053)
  t398 = extract<63:56>(v2055)
  t399 = extract<55:48>(v2055)
  t400 = extract<47:40>(v2055)
  t401 = extract<39:32>(v2055)
  t402 = extract<31:24>(v2055)
  t403 = extract<23:16>(v2055)
  t404 = extract<15:8>(v2055)
  t405 = extract<63:56>(v2057)
  t406 = extract<55:48>(v2057)
  t407 = extract<47:40>(v2057)
  t408 = extract<39:32>(v2057)
  t409 = extract<31:24>(v2057)
  t410 = extract<23:16>(v2057)
  t411 = extract<15:8>(v2057)
  t412 = extract<63:56>(v2403)
  t413 = extract<55:48>(v2403)
  t414 = extract<47:40>(v2403)
  t415 = extract<39:32>(v2403)
  t416 = extract<31:24>(v2403)
  t417 = extract<23:16>(v2403)
  t418 = extract<15:8>(v2403)
  t419 = extract<63:56>(v2059)
  t420 = extract<55:48>(v2059)
  t421 = extract<47:40>(v2059)
  t422 = extract<39:32>(v2059)
  t423 = extract<31:24>(v2059)
  t424 = extract<23:16>(v2059)
  t425 = extract<15:8>(v2059)
  t426 = extract<63:56>(v2049)
  t427 = extract<55:48>(v2049)
  t428 = extract<47:40>(v2049)
  t429 = extract<39:32>(v2049)
  t430 = extract<31:24>(v2049)
  t431 = extract<23:16>(v2049)
  t432 = extract<15:8>(v2049)
  t433 = extract<63:56>(v2805)
  t434 = extract<55:48>(v2805)
  t435 = extract<47:40>(v2805)
  t436 = extract<39:32>(v2805)
  t437 = extract<31:24>(v2805)
  t438 = extract<23:16>(v2805)
  t439 = extract<15:8>(v2805)
  t440 = extract<63:56>(v2818)
  t441 = extract<55:48>(v2818)
  t442 = extract<47:40>(v2818)
  t443 = extract<39:32>(v2818)
  t444 = extract<31:24>(v2818)
  t445 = extract<23:16>(v2818)
  t446 = extract<15:8>(v2818)
  t447 = extract<63:56>(v2831)
  t448 = extract<55:48>(v2831)
  t449 = extract<47:40>(v2831)
  t450 = extract<39:32>(v2831)
  t451 = extract<31:24>(v2831)
  t452 = extract<23:16>(v2831)
  t453 = extract<15:8>(v2831)
  t454 = extract<63:56>(v2997)
  t455 = extract<55:48>(v2997)
  t456 = extract<47:40>(v2997)
  t457 = extract<39:32>(v2997)
  t458 = extract<31:24>(v2997)
  t459 = extract<23:16>(v2997)
  t460 = extract<15:8>(v2997)
  t461 = extract<63:56>(v3025)
  t462 = extract<55:48>(v3025)
  t463 = extract<47:40>(v3025)
  t464 = extract<39:32>(v3025)
  t465 = extract<31:24>(v3025)
  t466 = extract<23:16>(v3025)
  t467 = extract<15:8>(v3025)
  t468 = extract<63:56>(v3051)
  t469 = extract<55:48>(v3051)
  t470 = extract<47:40>(v3051)
  t471 = extract<39:32>(v3051)
  t472 = extract<31:24>(v3051)
  t473 = extract<23:16>(v3051)
  t474 = extract<15:8>(v3051)
  t475 = extract<63:56>(v3064)
  t476 = extract<55:48>(v3064)
  t477 = extract<47:40>(v3064)
  t478 = extract<39:32>(v3064)
  t479 = extract<31:24>(v3064)
  t480 = extract<23:16>(v3064)
  t481 = extract<15:8>(v3064)
  t482 = extract<63:56>(v3077)
  t483 = extract<55:48>(v3077)
  t484 = extract<47:40>(v3077)
  t485 = extract<39:32>(v3077)
  t486 = extract<31:24>(v3077)
  t487 = extract<23:16>(v3077)
  t488 = extract<15:8>(v3077)
  t489 = extract<63:56>(v3090)
  t490 = extract<55:48>(v3090)
  t491 = extract<47:40>(v3090)
  t492 = extract<39:32>(v3090)
  t493 = extract<31:24>(v3090)
  t494 = extract<23:16>(v3090)
  t495 = extract<15:8>(v3090)
  t496 = extract<63:56>(v2982)
  t497 = extract<55:48>(v2982)
  t498 = extract<47:40>(v2982)
  t499 = extract<39:32>(v2982)
  t500 = extract<31:24>(v2982)
  t501 = extract<23:16>(v2982)
  t502 = extract<15:8>(v2982)
  t503 = extract<63:56>(v3453)
  t504 = extract<55:48>(v3453)
  t505 = extract<47:40>(v3453)
  t506 = extract<39:32>(v3453)
  t507 = extract<31:24>(v3453)
  t508 = extract<23:16>(v3453)
  t509 = extract<15:8>(v3453)
  t510 = extract<63:56>(v3340)
  t511 = extract<55:48>(v3340)
  t512 = extract<47:40>(v3340)
  t513 = extract<39:32>(v3340)
  t514 = extract<31:24>(v3340)
  t515 = extract<23:16>(v3340)
  t516 = extract<15:8>(v3340)
  t517 = extract<63:56>(v3440)
  t518 = extract<55:48>(v3440)
  t519 = extract<47:40>(v3440)
  t520 = extract<39:32>(v3440)
  t521 = extract<31:24>(v3440)
  t522 = extract<23:16>(v3440)
  t523 = extract<15:8>(v3440)
  t524 = extract<63:56>(v3555)
  t525 = extract<55:48>(v3555)
  t526 = extract<47:40>(v3555)
  t527 = extract<39:32>(v3555)
  t528 = extract<31:24>(v3555)
  t529 = extract<23:16>(v3555)
  t530 = extract<15:8>(v3555)
  t531 = extract<63:56>(v3635)
  t532 = extract<55:48>(v3635)
  t533 = extract<47:40>(v3635)
  t534 = extract<39:32>(v3635)
  t535 = extract<31:24>(v3635)
  t536 = extract<23:16>(v3635)
  t537 = extract<15:8>(v3635)
  t538 = extract<63:56>(v3770)
  t539 = extract<55:48>(v3770)
  t540 = extract<47:40>(v3770)
  t541 = extract<39:32>(v3770)
  t542 = extract<31:24>(v3770)
  t543 = extract<23:16>(v3770)
  t544 = extract<15:8>(v3770)
  t545 = (extract<31:0>(v3790) & extract<31:0>(v3710))
  t546 = extract<63:56>(v3793)
  t547 = extract<55:48>(v3793)
  t548 = extract<47:40>(v3793)
  t549 = extract<39:32>(v3793)
  t550 = extract<31:24>(v3792)
  t551 = extract<23:16>(v3792)
  t552 = extract<15:8>(v3792)
  t553 = extract<15:0>(v3090)
  t554 = zext<?>(v3874)
  t555 = extract<63:56>(v3876)
  t556 = extract<55:48>(v3876)
  t557 = extract<47:40>(v3876)
  t558 = extract<39:32>(v3876)
  t559 = extract<31:24>(v3875)
  t560 = extract<23:16>(v3875)
  t561 = extract<63:56>(v3925)
  t562 = extract<55:48>(v3925)
  t563 = extract<47:40>(v3925)
  t564 = extract<39:32>(v3925)
  t565 = extract<31:24>(v3925)
  t566 = extract<23:16>(v3925)
  t567 = extract<15:8>(v3925)
  t568 = extract<63:56>(v4113)
  t569 = extract<55:48>(v4113)
  t570 = extract<47:40>(v4113)
  t571 = extract<39:32>(v4113)
  t572 = extract<31:24>(v4113)
  t573 = extract<23:16>(v4113)
  t574 = extract<15:8>(v4113)
  t575 = extract<63:56>(v4193)
  t576 = extract<55:48>(v4193)
  t577 = extract<47:40>(v4193)
  t578 = extract<39:32>(v4193)
  t579 = extract<31:24>(v4193)
  t580 = extract<23:16>(v4193)
  t581 = extract<15:8>(v4193)
  t582 = (extract<31:0>(v4213) & extract<31:0>(v4131))
  t583 = extract<63:56>(v4216)
  t584 = extract<55:48>(v4216)
  t585 = extract<47:40>(v4216)
  t586 = extract<39:32>(v4216)
  t587 = extract<31:24>(v4215)
  t588 = extract<23:16>(v4215)
  t589 = extract<15:8>(v4215)
  t590 = extract<63:56>(v4246)
  t591 = extract<55:48>(v4246)
  t592 = extract<47:40>(v4246)
  t593 = extract<39:32>(v4246)
  t594 = extract<31:24>(v4246)
  t595 = extract<23:16>(v4246)
  t596 = extract<15:8>(v4246)
  t597 = zext<?>(v4306)
  t598 = extract<63:56>(v4324)
  t599 = extract<55:48>(v4324)
  t600 = extract<47:40>(v4324)
  t601 = extract<39:32>(v4324)
  t602 = extract<31:24>(v4324)
  t603 = extract<23:16>(v4324)
  t604 = extract<15:8>(v4324)
  t605 = extract<63:56>(v4308)
  t606 = extract<55:48>(v4308)
  t607 = extract<47:40>(v4308)
  t608 = extract<39:32>(v4308)
  t609 = extract<31:24>(v4307)
  t610 = extract<23:16>(v4307)
  t611 = extract<63:56>(v4570)
  t612 = extract<55:48>(v4570)
  t613 = extract<47:40>(v4570)
  t614 = extract<39:32>(v4570)
  t615 = extract<31:24>(v4570)
  t616 = extract<23:16>(v4570)
  t617 = extract<15:8>(v4570)
  t618 = (v4829 - v4836)
  t619 = (extract<31:0>(v4885) & extract<31:0>(v4778))
  t620 = extract<63:56>(v4888)
  t621 = extract<55:48>(v4888)
  t622 = extract<47:40>(v4888)
  t623 = extract<39:32>(v4888)
  t624 = extract<31:24>(v4887)
  t625 = extract<23:16>(v4887)
  t626 = extract<15:8>(v4887)
  t627 = extract<63:56>(v4915)
  t628 = extract<55:48>(v4915)
  t629 = extract<47:40>(v4915)
  t630 = extract<39:32>(v4915)
  t631 = extract<31:24>(v4915)
  t632 = extract<23:16>(v4915)
  t633 = extract<15:8>(v4915)
  t634 = extract<63:56>(v14459)
  t635 = extract<55:48>(v14459)
  t636 = extract<47:40>(v14459)
  t637 = extract<39:32>(v14459)
  t638 = extract<31:24>(v14459)
  t639 = extract<23:16>(v14459)
  t640 = extract<15:8>(v14459)
  t641 = extract<63:56>(v14570)
  t642 = extract<55:48>(v14570)
  t643 = extract<47:40>(v14570)
  t644 = extract<39:32>(v14570)
  t645 = extract<31:24>(v14570)
  t646 = extract<23:16>(v14570)
  t647 = extract<15:8>(v14570)
  t648 = extract<63:56>(v14623)
  t649 = extract<55:48>(v14623)
  t650 = extract<47:40>(v14623)
  t651 = extract<39:32>(v14623)
  t652 = extract<31:24>(v14623)
  t653 = extract<23:16>(v14623)
  t654 = extract<15:8>(v14623)
  t655 = extract<63:56>(v14610)
  t656 = extract<55:48>(v14610)
  t657 = extract<47:40>(v14610)
  t658 = extract<39:32>(v14610)
  t659 = extract<31:24>(v14610)
  t660 = extract<23:16>(v14610)
  t661 = extract<15:8>(v14610)
  t662 = extract<63:56>(v14676)
  t663 = extract<55:48>(v14676)
  t664 = extract<47:40>(v14676)
  t665 = extract<39:32>(v14676)
  t666 = extract<31:24>(v14676)
  t667 = extract<23:16>(v14676)
  t668 = extract<15:8>(v14676)
  t669 = extract<63:56>(v14704)
  t670 = extract<55:48>(v14704)
  t671 = extract<47:40>(v14704)
  t672 = extract<39:32>(v14704)
  t673 = extract<31:24>(v14704)
  t674 = extract<23:16>(v14704)
  t675 = extract<15:8>(v14704)
  t676 = extract<31:0>(v14733)
  t677 = extract<63:56>(v14811)
  t678 = extract<55:48>(v14811)
  t679 = extract<47:40>(v14811)
  t680 = extract<39:32>(v14811)
  t681 = extract<31:24>(v14811)
  t682 = extract<23:16>(v14811)
  t683 = extract<15:8>(v14811)
  t684 = (extract<31:0>(v14829) & extract<31:0>(v14733))
  t685 = extract<63:56>(v15052)
  t686 = extract<55:48>(v15052)
  t687 = extract<47:40>(v15052)
  t688 = extract<39:32>(v15052)
  t689 = extract<31:24>(v15051)
  t690 = extract<23:16>(v15051)
  t691 = extract<15:8>(v15051)
  t692 = extract<63:56>(v15123)
  t693 = extract<55:48>(v15123)
  t694 = extract<47:40>(v15123)
  t695 = extract<39:32>(v15123)
  t696 = extract<31:24>(v15123)
  t697 = extract<23:16>(v15123)
  t698 = extract<15:8>(v15123)
  t699 = extract<63:56>(v15184)
  t700 = extract<55:48>(v15184)
  t701 = extract<47:40>(v15184)
  t702 = extract<39:32>(v15184)
  t703 = extract<31:24>(v15184)
  t704 = extract<23:16>(v15184)
  t705 = extract<15:8>(v15184)
  t706 = (v3875 >> 0x1b)
  t707 = extract<63:56>(v16043)
  t708 = extract<55:48>(v16043)
  t709 = extract<47:40>(v16043)
  t710 = extract<39:32>(v16043)
  t711 = extract<31:24>(v16043)
  t712 = extract<23:16>(v16043)
  t713 = extract<15:8>(v16043)
  t714 = extract<63:56>(v16080)
  t715 = extract<55:48>(v16080)
  t716 = extract<47:40>(v16080)
  t717 = extract<39:32>(v16080)
  t718 = extract<31:24>(v16080)
  t719 = extract<23:16>(v16080)
  t720 = extract<15:8>(v16080)
  t721 = extract<63:56>(v16242)
  t722 = extract<55:48>(v16242)
  t723 = extract<47:40>(v16242)
  t724 = extract<39:32>(v16242)
  t725 = extract<31:24>(v16242)
  t726 = extract<23:16>(v16242)
  t727 = extract<15:8>(v16242)
  t728 = extract<63:56>((v2818 - v16270))
  t729 = extract<55:48>((v2818 - v16270))
  t730 = extract<47:40>((v2818 - v16270))
  t731 = extract<39:32>((v2818 - v16270))
  t732 = extract<31:24>((v2818 - v16270))
  t733 = extract<23:16>((v2818 - v16270))
  t734 = extract<15:8>((v2818 - v16270))
  t735 = (extract<31:0>(v16305) & v4887)
  t736 = extract<63:56>(v16422)
  t737 = extract<55:48>(v16422)
  t738 = extract<47:40>(v16422)
  t739 = extract<39:32>(v16422)
  t740 = extract<31:24>(v16421)
  t741 = extract<23:16>(v16421)
  t742 = extract<15:8>(v16421)
  t743 = extract<63:56>(v16456)
  t744 = extract<55:48>(v16456)
  t745 = extract<47:40>(v16456)
  t746 = extract<39:32>(v16456)
  t747 = extract<31:24>(v16456)
  t748 = extract<23:16>(v16456)
  t749 = extract<15:8>(v16456)
  t750 = extract<63:56>(v16554)
  t751 = extract<55:48>(v16554)
  t752 = extract<47:40>(v16554)
  t753 = extract<39:32>(v16554)
  t754 = extract<31:24>(v16554)
  t755 = extract<23:16>(v16554)
  t756 = extract<15:8>(v16554)
  t757 = extract<63:56>(v16686)
  t758 = extract<55:48>(v16686)
  t759 = extract<47:40>(v16686)
  t760 = extract<39:32>(v16686)
  t761 = extract<31:24>(v16686)
  t762 = extract<23:16>(v16686)
  t763 = extract<15:8>(v16686)
  t764 = extract<63:56>(v16710)
  t765 = extract<55:48>(v16710)
  t766 = extract<47:40>(v16710)
  t767 = extract<39:32>(v16710)
  t768 = extract<31:24>(v16710)
  t769 = extract<23:16>(v16710)
  t770 = extract<15:8>(v16710)
  t771 = extract<63:56>((v3183 - v16577))
  t772 = extract<55:48>((v3183 - v16577))
  t773 = extract<47:40>((v3183 - v16577))
  t774 = extract<39:32>((v3183 - v16577))
  t775 = extract<31:24>((v3183 - v16577))
  t776 = extract<23:16>((v3183 - v16577))
  t777 = extract<15:8>((v3183 - v16577))
  t778 = (v16679 - v16670)
  t779 = ((extract<31:0>(v16753) + extract<31:0>(v16746)) + zext<?>(v16762))
  t780 = extract<63:56>(v17176)
  t781 = extract<55:48>(v17176)
  t782 = extract<47:40>(v17176)
  t783 = extract<39:32>(v17176)
  t784 = extract<31:24>(v17176)
  t785 = extract<23:16>(v17176)
  t786 = extract<15:8>(v17176)
  t787 = extract<63:56>(v17238)
  t788 = extract<55:48>(v17238)
  t789 = extract<47:40>(v17238)
  t790 = extract<39:32>(v17238)
  t791 = extract<31:24>(v17238)
  t792 = extract<23:16>(v17238)
  t793 = extract<15:8>(v17238)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f4a779: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b8fc50: mov rbp, rsp
    rbp = v2770;

    // 0x141b8fc53: sub rsp, 0x4b0
    rsp = 0x7fff001fe980;

    // 0x141b8fc5a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141b8fc65: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141b8fc71: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141b8fc7d: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x141b8fc85: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141b8fcc6: mov rcx, rax
    rcx = v2877;

    // 0x141b8fcc9: mov r14, rax
    r14 = v2877;

    // 0x141b8fccc: sub rcx, r10
    rcx = t1;

    // 0x141b8fccf: mov rsi, rcx
    rsi = v2883;

    // 0x141b8fcd2: sub rsi, rdx
    rsi = t2;

    // 0x141b8fcdf: add rdi, rsi
    rdi = t3;

    // 0x141b8fce2: imul rdi, r13
    rdi = v2903;

    // 0x141b8fce6: add rdx, r10
    rdx = t4;

    // 0x141b8fce9: add rdx, rdi
    rdx = t5;

    // 0x141b8fd03: add rax, r10
    rax = t6;

    // 0x141b8fd0d: add rax, rsi
    rax = t7;

    // 0x141b8fd10: mov r9, rsi
    r9 = v2933;

    // 0x141b8fd1a: mov r8, rax
    r8 = v2961;

    // 0x141b8fd29: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141b8fd35: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141b8fd3d: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141b8fd4c: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141b8fd5b: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141b8fd6a: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x141b8fd79: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141b8fd88: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x141b8fd97: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x141b8fde2: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x141b8fe13: lea rdx, [rax + rcx]
    rdx = t8;

    // 0x141b8fe17: imul rdx, r13
    rdx = v3202;

    // 0x141b8fe2c: sub rcx, rdx
    rcx = t9;

    // 0x141b8fe39: add rsi, rcx
    rsi = t10;

    // 0x141b8fe3c: imul rsi, r13
    rsi = v3238;

    // 0x141b8fe40: add rdx, r10
    rdx = t11;

    // 0x141b8fe43: add rdx, rsi
    rdx = t12;

    // 0x141b8fe61: mov rsi, r14
    rsi = v2881;

    // 0x141b8fe67: mov rdx, rsi
    rdx = v3290;

    // 0x141b8fe7a: imul rdi, r13
    rdi = v3310;

    // 0x141b8fe8e: mov r14, qword ptr [rdx + rcx]
    r14 = v3090;

    // 0x141b8fe9c: mov r8, r14
    r8 = v3340;

    // 0x141b8fe9f: xor r8, rdi
    r8 = t13;

    // 0x141b8fea2: imul r8, rdi
    r8 = t14;

    // 0x141b8fea6: mov rcx, r8
    rcx = v3353;

    // 0x141b8fea9: shr rcx, 0x3c
    rcx = t15;

    // 0x141b8fead: mov rdx, r8
    rdx = v3353;

    // 0x141b8feb0: shr rdx, 0x20
    rdx = t16;

    // 0x141b8feb4: shr rdx, cl
    rdx = t17;

    // 0x141b8fec1: mov r10, r14
    r10 = v3340;

    // 0x141b8fec4: xor r10, r9
    r10 = t18;

    // 0x141b8fec7: imul r10, r9
    r10 = t19;

    // 0x141b8fecb: mov rcx, r10
    rcx = v3393;

    // 0x141b8fece: shr rcx, 0x3c
    rcx = t20;

    // 0x141b8fed2: mov rax, r10
    rax = v3393;

    // 0x141b8fed5: shr rax, 0x20
    rax = t21;

    // 0x141b8fed9: shr rax, cl
    rax = t22;

    // 0x141b8fedc: xor rdx, r8
    rdx = t23;

    // 0x141b8fedf: imul rdx, rdi
    rdx = t24;

    // 0x141b8fee3: xor rax, r10
    rax = t25;

    // 0x141b8fee6: imul rax, r9
    rax = t26;

    // 0x141b8feea: xor rdx, rax
    rdx = t27;

    // 0x141b8fef7: xor rcx, rdx
    rcx = t28;

    // 0x141b8fefa: mov r9, rcx
    r9 = v3453;

    // 0x141b8ff0e: mov rdi, r14
    rdi = v3340;

    // 0x141b8ff15: xor rdi, rdx
    rdi = t29;

    // 0x141b8ff18: imul rdi, rdx
    rdi = t30;

    // 0x141b8ff1c: mov rcx, rdi
    rcx = v3495;

    // 0x141b8ff1f: shr rcx, 0x3c
    rcx = t31;

    // 0x141b8ff23: mov r8, rdi
    r8 = v3495;

    // 0x141b8ff26: shr r8, 0x20
    r8 = t32;

    // 0x141b8ff2a: shr r8, cl
    r8 = t33;

    // 0x141b8ff2d: xor r8, rdi
    r8 = t34;

    // 0x141b8ff30: imul r8, rdx
    r8 = t35;

    // 0x141b8ff34: xor r8, rax
    r8 = t36;

    // 0x141b8ff48: xor rcx, r8
    rcx = t37;

    // 0x141b8ff4b: mov r10, rcx
    r10 = v3555;

    // 0x141b8ff84: add r11, rdx
    r11 = t38;

    // 0x141b8ffb8: mov rcx, r10
    rcx = v3562;

    // 0x141b8ffbb: or rcx, r9
    rcx = t39;

    // 0x141b8ffbe: sete bl
    rbx = t40;

    // 0x141b8ffcb: xor r14, r9
    r14 = t41;

    // 0x141b8ffce: imul r14, r9
    r14 = t42;

    // 0x141b8ffd2: mov rcx, r14
    rcx = v3721;

    // 0x141b8ffd5: shr rcx, 0x3c
    rcx = t43;

    // 0x141b8ffd9: mov r11, r14
    r11 = v3721;

    // 0x141b8ffdc: shr r11, 0x20
    r11 = t44;

    // 0x141b8ffe0: shr r11, cl
    r11 = t45;

    // 0x141b8ffe3: xor r11, r14
    r11 = t46;

    // 0x141b8ffe6: imul r11, r9
    r11 = t47;

    // 0x141b8ffea: xor r11, rax
    r11 = t48;

    // 0x141b8fff7: xor rcx, r11
    rcx = t49;

    // 0x141b90006: sete al
    rax = t50;

    // 0x141b90009: and eax, ebx
    rax = t51;

    // 0x141b90016: imul rcx, rax
    rcx = t52;

    // 0x141b9001d: sub r8, rcx
    r8 = t53;

    // 0x141b9002a: add rdi, rcx
    rdi = t54;

    // 0x141b9002d: imul r8, r13
    r8 = v3825;

    // 0x141b90031: add rdi, r8
    rdi = t55;

    // 0x141b9003e: movzx eax, word ptr [rcx + rdi]
    rax = t56;

    // 0x141b9004c: mov r8, rax
    r8 = v3876;

    // 0x141b9004f: xor r8, rdi
    r8 = t57;

    // 0x141b90052: imul r8, rdi
    r8 = t58;

    // 0x141b90056: mov rcx, r8
    rcx = v3889;

    // 0x141b90059: shr rcx, 0x3c
    rcx = t59;

    // 0x141b9005d: mov rdx, r8
    rdx = v3889;

    // 0x141b90060: shr rdx, 0x20
    rdx = t60;

    // 0x141b90064: shr rdx, cl
    rdx = t61;

    // 0x141b90067: xor rdx, r8
    rdx = t62;

    // 0x141b9006a: imul rdx, rdi
    rdx = t63;

    // 0x141b90078: mov r8, rax
    r8 = v3876;

    // 0x141b9007b: xor r8, rdi
    r8 = t64;

    // 0x141b9007e: imul r8, rdi
    r8 = t65;

    // 0x141b90082: mov rcx, r8
    rcx = v3940;

    // 0x141b90085: shr rcx, 0x3c
    rcx = t66;

    // 0x141b90089: mov r10, r8
    r10 = v3940;

    // 0x141b9008c: shr r10, 0x20
    r10 = t67;

    // 0x141b90090: shr r10, cl
    r10 = t68;

    // 0x141b90093: xor r10, r8
    r10 = t69;

    // 0x141b90096: imul r10, rdi
    r10 = t70;

    // 0x141b9009a: xor r10, rdx
    r10 = t71;

    // 0x141b900a7: xor r9, r10
    r9 = t72;

    // 0x141b900b4: mov r8, rax
    r8 = v3876;

    // 0x141b900be: xor r8, rdi
    r8 = t73;

    // 0x141b900c1: imul r8, rdi
    r8 = t74;

    // 0x141b900c5: mov rcx, r8
    rcx = v4018;

    // 0x141b900c8: shr rcx, 0x3c
    rcx = t75;

    // 0x141b900cc: mov r10, r8
    r10 = v4018;

    // 0x141b900cf: shr r10, 0x20
    r10 = t76;

    // 0x141b900d3: shr r10, cl
    r10 = t77;

    // 0x141b900d6: xor r10, r8
    r10 = t78;

    // 0x141b900d9: imul r10, rdi
    r10 = t79;

    // 0x141b900dd: xor r10, rdx
    r10 = t80;

    // 0x141b900f1: xor rcx, r10
    rcx = t81;

    // 0x141b900fe: mov r14, qword ptr [rbp - 0x50]
    r14 = v2833;

    // 0x141b90114: or rcx, r9
    rcx = t82;

    // 0x141b9011e: sete bl
    rbx = t83;

    // 0x141b9012b: mov r10, rax
    r10 = v3876;

    // 0x141b9012e: xor r10, r9
    r10 = t84;

    // 0x141b90131: imul r10, r9
    r10 = t85;

    // 0x141b90135: mov rcx, r10
    rcx = v4144;

    // 0x141b90138: shr rcx, 0x3c
    rcx = t86;

    // 0x141b9013c: mov r11, r10
    r11 = v4144;

    // 0x141b9013f: shr r11, 0x20
    r11 = t87;

    // 0x141b90143: shr r11, cl
    r11 = t88;

    // 0x141b90146: xor r11, r10
    r11 = t89;

    // 0x141b90149: imul r11, r9
    r11 = t90;

    // 0x141b9014d: xor r11, rdx
    r11 = t91;

    // 0x141b9015a: xor rcx, r11
    rcx = t92;

    // 0x141b90169: sete al
    rax = t93;

    // 0x141b9016c: and eax, ebx
    rax = t94;

    // 0x141b90175: mov r11, qword ptr [rbp - 0x18]
    r11 = v3665;

    // 0x141b90180: or rax, qword ptr [rbp - 0xb8]
    rax = t95;

    // 0x141b9018e: imul rcx, rax
    rcx = t96;

    // 0x141b90192: sub r8, rcx
    r8 = t97;

    // 0x141b90198: add rdi, rcx
    rdi = t98;

    // 0x141b9019b: imul r8, r13
    r8 = v4268;

    // 0x141b9019f: add rdi, r8
    rdi = t99;

    // 0x141b901ac: movzx edi, word ptr [rcx + rdi]
    rdi = t100;

    // 0x141b901b0: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2997;

    // 0x141b901be: sub rcx, rdx
    rcx = t101;

    // 0x141b901c1: mov rax, r13
    rax = v2875;

    // 0x141b901c4: imul rax, rcx
    rax = v4314;

    // 0x141b901d9: add rsi, rcx
    rsi = t102;

    // 0x141b901e6: add r8, rsi
    r8 = t103;

    // 0x141b901e9: mov rcx, qword ptr [rbp - 0x258]
    rcx = v3012;

    // 0x141b90241: mov rsi, r14
    rsi = v4087;

    // 0x141b90244: mov rcx, r11
    rcx = v4234;

    // 0x141b90261: mov rbx, rdi
    rbx = v4308;

    // 0x141b90264: xor rbx, r11
    rbx = t104;

    // 0x141b90267: imul rbx, r11
    rbx = t105;

    // 0x141b9026b: mov rcx, rbx
    rcx = v4483;

    // 0x141b9026e: shr rcx, 0x3c
    rcx = t106;

    // 0x141b90272: mov rdx, rbx
    rdx = v4483;

    // 0x141b90275: shr rdx, 0x20
    rdx = t107;

    // 0x141b90279: shr rdx, cl
    rdx = t108;

    // 0x141b90286: mov r15, rdi
    r15 = v4308;

    // 0x141b90289: xor r15, r14
    r15 = t109;

    // 0x141b9028c: imul r15, r14
    r15 = t110;

    // 0x141b90290: mov rcx, r15
    rcx = v4523;

    // 0x141b90293: shr rcx, 0x3c
    rcx = t111;

    // 0x141b9029e: mov r12, r15
    r12 = v4523;

    // 0x141b902a1: shr r12, 0x20
    r12 = t112;

    // 0x141b902a5: shr r12, cl
    r12 = t113;

    // 0x141b902a8: xor rdx, rbx
    rdx = t114;

    // 0x141b902ab: imul rdx, r11
    rdx = t115;

    // 0x141b902af: xor r12, r15
    r12 = t116;

    // 0x141b902b2: imul r12, r14
    r12 = t117;

    // 0x141b902bd: imul r8, r13
    r8 = v4358;

    // 0x141b902c1: imul r9, r13
    r9 = v4395;

    // 0x141b902c5: imul rax, r13
    rax = v4422;

    // 0x141b902cd: xor r12, rdx
    r12 = t118;

    // 0x141b902dc: xor r11, r12
    r11 = t119;

    // 0x141b902df: setne cl
    rcx = t120;

    // 0x141b902fa: mov r14, rdi
    r14 = v4308;

    // 0x141b902fd: xor r14, rbx
    r14 = t121;

    // 0x141b90300: imul r14, rbx
    r14 = t122;

    // 0x141b90304: mov rcx, r14
    rcx = v4677;

    // 0x141b90307: shr rcx, 0x3c
    rcx = t123;

    // 0x141b9030b: mov r15, r14
    r15 = v4677;

    // 0x141b9030e: shr r15, 0x20
    r15 = t124;

    // 0x141b90312: shr r15, cl
    r15 = t125;

    // 0x141b90315: xor r15, r14
    r15 = t126;

    // 0x141b90318: imul r15, rbx
    r15 = t127;

    // 0x141b90323: xor r15, rdx
    r15 = t128;

    // 0x141b90332: xor rcx, r15
    rcx = t129;

    // 0x141b90335: setne bl
    rbx = t130;

    // 0x141b9033e: or rcx, r11
    rcx = t131;

    // 0x141b90341: sete bl
    rbx = t132;

    // 0x141b9034e: xor rdi, r11
    rdi = t133;

    // 0x141b90351: imul rdi, r11
    rdi = t134;

    // 0x141b90355: mov rcx, rdi
    rcx = v4789;

    // 0x141b90358: shr rcx, 0x3c
    rcx = t135;

    // 0x141b9035c: mov r15, rdi
    r15 = v4789;

    // 0x141b9035f: shr r15, 0x20
    r15 = t136;

    // 0x141b90363: shr r15, cl
    r15 = t137;

    // 0x141b90366: xor r15, rdi
    r15 = t138;

    // 0x141b90369: imul r15, r11
    r15 = t139;

    // 0x141b9036d: xor r15, rdx
    r15 = t140;

    // 0x141b90386: mov rcx, qword ptr [rbp - 8]
    rcx = v4324;

    // 0x141b9038a: movdqu xmm0, xmmword ptr [rcx + r14]
    zmm0 = 0x0;

    // 0x141b9039d: setne al
    rax = t141;

    // 0x141b903ac: sete cl
    rcx = t142;

    // 0x141b903af: and ecx, ebx
    rcx = t143;

    // 0x141b903b8: mov rax, qword ptr [rbp - 0x240]
    rax = v4246;

    // 0x141b903bf: or rax, rcx
    rax = t144;

    // 0x141b903c2: imul rax, r10
    rax = t145;

    // 0x141b903e1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3665;

    // 0x141b90406: mov rdi, rax
    rdi = v4983;

    // 0x141b90414: mov rcx, rax
    rcx = v4983;

    // 0x141b90417: mov r12, rax
    r12 = v4983;

    // 0x141b90439: mov rdx, r12
    rdx = v5007;

    // 0x141b90453: mov rcx, r12
    rcx = v5007;

    // 0x141b90473: mov rcx, r11
    rcx = v5095;

    // 0x141b90485: or rax, rcx
    rax = v5162;

    // 0x141b90488: mov rcx, r12
    rcx = v5007;

    // 0x141b904a7: or rax, rcx
    rax = v5196;

    // 0x141b904aa: mov rcx, r11
    rcx = v5095;

    // 0x141b904c9: or rax, rcx
    rax = v5239;

    // 0x141b904cc: mov rcx, r12
    rcx = v5007;

    // 0x141b904e0: or rax, rcx
    rax = v5264;

    // 0x141b904ed: mov rdx, rax
    rdx = v5280;

    // 0x141b904f0: mov rsi, rax
    rsi = v5280;

    // 0x141b904f3: xor rdx, r15
    rdx = v5287;

    // 0x141b904fa: mov rcx, rdx
    rcx = v5300;

    // 0x141b90501: mov r13, rdx
    r13 = v5300;

    // 0x141b90515: mov r8, rax
    r8 = v5280;

    // 0x141b90518: xor r8, rdi
    r8 = v5329;

    // 0x141b9051f: mov rcx, r8
    rcx = v5340;

    // 0x141b90526: mov r9, r8
    r9 = v5340;

    // 0x141b9053a: mov rax, r11
    rax = v5095;

    // 0x141b90548: mov rcx, r12
    rcx = v5007;

    // 0x141b9054f: mov r10, rcx
    r10 = v5409;

    // 0x141b9055e: mov rdx, r12
    rdx = v5007;

    // 0x141b9059b: mov rdi, rsi
    rdi = v5291;

    // 0x141b9059e: xor rdi, rdx
    rdi = v5490;

    // 0x141b905a5: mov rcx, rdi
    rcx = v5512;

    // 0x141b905ac: mov r8, rdi
    r8 = v5512;

    // 0x141b905b6: mov rax, qword ptr [rbp - 0x10]
    rax = v4604;

    // 0x141b905ba: movdqu xmm1, xmmword ptr [rax + r14]
    zmm1 = 0xfa4e8e866e1117bb7897ed1c35c4de52;

    // 0x141b905f0: mov rdx, rsi
    rdx = v5291;

    // 0x141b905f3: xor rdx, rax
    rdx = v5590;

    // 0x141b905fa: mov rcx, rdx
    rcx = v5601;

    // 0x141b90601: mov rsi, rdx
    rsi = v5601;

    // 0x141b9062f: mov rcx, r12
    rcx = v5007;

    // 0x141b9063d: mov rax, r12
    rax = v5007;

    // 0x141b90677: mov rax, r12
    rax = v5007;

    // 0x141b90691: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x141b90696: pshufd xmm3, xmm1, 0xee
    zmm3 = 0xfa4e8e866e1117bbfa4e8e866e1117bb;

    // 0x141b906a0: mov rax, rcx
    rax = v5842;

    // 0x141b906a3: mov r12, rcx
    r12 = v5842;

    // 0x141b906af: mov r14, r15
    r14 = v5855;

    // 0x141b906be: mov rax, rcx
    rax = v5876;

    // 0x141b906c1: mov r10, rcx
    r10 = v5876;

    // 0x141b906cf: or rdi, rax
    rdi = v5893;

    // 0x141b906ee: mov rdx, r12
    rdx = v5846;

    // 0x141b906fb: mov rcx, r15
    rcx = v5855;

    // 0x141b90744: mov r9, r12
    r9 = v5846;

    // 0x141b9074b: mov r10, r15
    r10 = v5855;

    // 0x141b907a0: mov r10, rax
    r10 = v6232;

    // 0x141b907ad: mov r13, rax
    r13 = v6245;

    // 0x141b907bc: mov rcx, rax
    rcx = v6268;

    // 0x141b90801: mov rdx, r10
    rdx = v6236;

    // 0x141b90820: mov rcx, r13
    rcx = v6249;

    // 0x141b90876: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5855;

    // 0x141b90889: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5846;

    // 0x141b908ea: mov rax, rsi
    rax = v6549;

    // 0x141b908f1: mov rbx, rdx
    rbx = v6576;

    // 0x141b90901: mov rax, r9
    rax = v6749;

    // 0x141b90904: mov r12, r9
    r12 = v6749;

    // 0x141b90928: mov r10, rsi
    r10 = v6549;

    // 0x141b90936: mov r9, rdx
    r9 = v6576;

    // 0x141b90988: mov r13, rdx
    r13 = v6576;

    // 0x141b909e8: mov rax, r9
    rax = v7084;

    // 0x141b90aa3: or rdi, rax
    rdi = v7369;

    // 0x141b90ab0: mov rdx, rdi
    rdx = v7376;

    // 0x141b90ab3: mov r8, rdi
    r8 = v7376;

    // 0x141b90abd: mov rcx, rdx
    rcx = v7396;

    // 0x141b90ac4: mov rsi, rdx
    rsi = v7396;

    // 0x141b90ad5: mov rdi, rsi
    rdi = v7432;

    // 0x141b90ae2: mov rdx, r8
    rdx = v7387;

    // 0x141b90ae5: mov r9, r8
    r9 = v7387;

    // 0x141b90aef: mov rcx, rdx
    rcx = v7451;

    // 0x141b90af6: mov rsi, rdx
    rsi = v7451;

    // 0x141b90b0a: mov r8, rdi
    r8 = v7436;

    // 0x141b90b31: mov rdx, r9
    rdx = v7442;

    // 0x141b90b3f: mov rcx, rdx
    rcx = v7550;

    // 0x141b90b46: mov rsi, rdx
    rsi = v7550;

    // 0x141b90b8b: mov rdx, r9
    rdx = v7442;

    // 0x141b90b95: mov rcx, rdx
    rcx = v7656;

    // 0x141b90b9c: mov rsi, rdx
    rsi = v7656;

    // 0x141b90bd4: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5095;

    // 0x141b90bfa: mov r9, rsi
    r9 = v7744;

    // 0x141b90c8a: mov r15, qword ptr [rbp - 0x10]
    r15 = v5846;

    // 0x141b90c94: mov r12, qword ptr [rbp - 0x18]
    r12 = v5855;

    // 0x141b90cb0: mov r9, rcx
    r9 = v8100;

    // 0x141b90cba: mov rdx, r15
    rdx = v8051;

    // 0x141b90cc1: mov rcx, r12
    rcx = v8062;

    // 0x141b90d1b: mov rdi, r15
    rdi = v8051;

    // 0x141b90d22: mov r8, r12
    r8 = v8062;

    // 0x141b90d71: mov r8, qword ptr [rbp - 0x98]
    r8 = v6249;

    // 0x141b90d78: mov rax, r8
    rax = v8420;

    // 0x141b90d7f: mov r11, qword ptr [rbp - 0x100]
    r11 = v6236;

    // 0x141b90d86: mov rsi, r11
    rsi = v8431;

    // 0x141b90dab: mov rax, r15
    rax = v8051;

    // 0x141b90db9: mov rax, r12
    rax = v8062;

    // 0x141b90dce: mov rax, r15
    rax = v8051;

    // 0x141b90dd1: mov r10, r15
    r10 = v8051;

    // 0x141b90ddf: mov rdx, r8
    rdx = v8420;

    // 0x141b90de2: mov r15, r8
    r15 = v8420;

    // 0x141b90de9: mov rax, r12
    rax = v8062;

    // 0x141b90df7: mov rax, r11
    rax = v8431;

    // 0x141b90e39: mov rsi, r10
    rsi = v8543;

    // 0x141b90e47: mov rsi, r15
    rsi = v8565;

    // 0x141b90e59: mov r8, r11
    r8 = v8431;

    // 0x141b90ea3: mov r12, qword ptr [rbp - 0x38]
    r12 = v5095;

    // 0x141b90f79: mov rax, r8
    rax = v9254;

    // 0x141b91035: mov rdx, r15
    rdx = v8565;

    // 0x141b9103a: mov r13, r11
    r13 = v8431;

    // 0x141b91043: mov rax, rcx
    rax = v9586;

    // 0x141b91046: mov r8, rcx
    r8 = v9586;

    // 0x141b9106f: mov r15, qword ptr [rbp - 0x10]
    r15 = v5846;

    // 0x141b9107f: mov r11, rdx
    r11 = v9572;

    // 0x141b9108a: mov r12, qword ptr [rbp - 0x18]
    r12 = v5855;

    // 0x141b9114a: mov rdx, r11
    rdx = v9669;

    // 0x141b9114d: mov rax, r11
    rax = v9669;

    // 0x141b91154: mov rdi, r13
    rdi = v9576;

    // 0x141b91163: mov rax, rsi
    rax = v10019;

    // 0x141b91166: mov r8, rsi
    r8 = v10019;

    // 0x141b9118a: mov rax, r11
    rax = v9669;

    // 0x141b91196: mov rsi, r13
    rsi = v9576;

    // 0x141b911e2: mov r9, r11
    r9 = v9669;

    // 0x141b911e9: mov r10, r13
    r10 = v9576;

    // 0x141b91239: mov rax, rdx
    rax = v9989;

    // 0x141b91240: mov rsi, r13
    rsi = v9576;

    // 0x141b9124f: mov rax, rcx
    rax = v10372;

    // 0x141b91252: mov r8, rcx
    r8 = v10372;

    // 0x141b91270: mov rax, r13
    rax = v9576;

    // 0x141b91277: mov r11, r12
    r11 = v9687;

    // 0x141b91282: mov rax, r15
    rax = v9645;

    // 0x141b91293: mov rax, r12
    rax = v9687;

    // 0x141b912a1: mov rax, r15
    rax = v9645;

    // 0x141b912ac: mov r9, r15
    r9 = v9645;

    // 0x141b912c0: mov r9, r12
    r9 = v9687;

    // 0x141b91317: mov r9, r15
    r9 = v9645;

    // 0x141b91325: mov r12, r13
    r12 = v9576;

    // 0x141b9132c: mov r9, r11
    r9 = v10421;

    // 0x141b91395: mov rsi, r14
    rsi = v10830;

    // 0x141b913a3: mov rcx, rsi
    rcx = v10859;

    // 0x141b913aa: mov rdi, rsi
    rdi = v10859;

    // 0x141b913b1: shr rdi, cl
    rdi = v10874;

    // 0x141b913bb: mov r8, rdi
    r8 = v10895;

    // 0x141b913d6: mov rcx, r14
    rcx = v10921;

    // 0x141b913dd: mov rdi, r14
    rdi = v10921;

    // 0x141b9140f: mov r14, r15
    r14 = v9645;

    // 0x141b9141a: mov rsi, r11
    rsi = v10421;

    // 0x141b91428: mov r15, qword ptr [rbp - 0x60]
    r15 = v9649;

    // 0x141b914a3: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5095;

    // 0x141b914d2: mov rcx, rdi
    rcx = v11248;

    // 0x141b914d5: mov r9, rdi
    r9 = v11248;

    // 0x141b9156f: mov r8, qword ptr [rbp - 0x98]
    r8 = v6249;

    // 0x141b91585: mov rsi, rdx
    rsi = v11625;

    // 0x141b9159d: mov r9, r11
    r9 = v10421;

    // 0x141b9162a: mov r9, r8
    r9 = v11604;

    // 0x141b9166d: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v10468;

    // 0x141b91676: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v10441;

    // 0x141b9169f: mov r8, qword ptr [rbp - 0xe8]
    r8 = v10534;

    // 0x141b916c6: mov rdi, qword ptr [rbp - 0x140]
    rdi = v10505;

    // 0x141b916e8: mov rsi, r8
    rsi = v12174;

    // 0x141b91713: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v10697;

    // 0x141b91735: mov rax, r13
    rax = v9576;

    // 0x141b9173c: mov r8, r9
    r8 = v11914;

    // 0x141b9173f: mov rsi, r9
    rsi = v11914;

    // 0x141b9174e: mov rax, rcx
    rax = v12368;

    // 0x141b91751: mov rdi, rcx
    rdi = v12368;

    // 0x141b91768: mov rax, r13
    rax = v9576;

    // 0x141b917ba: mov rsi, r13
    rsi = v9576;

    // 0x141b917c1: mov r14, r8
    r14 = v12347;

    // 0x141b91818: mov r9, r8
    r9 = v12347;

    // 0x141b91829: mov rax, rcx
    rax = v12714;

    // 0x141b9182c: mov r8, rcx
    r8 = v12714;

    // 0x141b91851: mov rcx, r13
    rcx = v9576;

    // 0x141b9185d: mov rdx, r9
    rdx = v12693;

    // 0x141b91860: mov r14, r9
    r14 = v12693;

    // 0x141b9190d: mov rax, rcx
    rax = v13061;

    // 0x141b91910: mov rdx, rcx
    rdx = v13061;

    // 0x141b919c7: mov rsi, qword ptr [rbp - 0x128]
    rsi = v8488;

    // 0x141b919ce: mov rax, qword ptr [rbp - 0x220]
    rax = v8508;

    // 0x141b919db: mov rax, rcx
    rax = v13378;

    // 0x141b919de: mov rdx, rcx
    rdx = v13378;

    // 0x141b919fc: mov rcx, rsi
    rcx = v13366;

    // 0x141b91a10: mov rax, rcx
    rax = v13428;

    // 0x141b91a28: mov rdi, qword ptr [rbp - 0x130]
    rdi = v8545;

    // 0x141b91a32: mov r8, qword ptr [rbp - 0x230]
    r8 = v8576;

    // 0x141b91a62: mov rsi, r8
    rsi = v13488;

    // 0x141b91ab6: mov rsi, r15
    rsi = v13678;

    // 0x141b91ac0: mov rcx, rsi
    rcx = v13696;

    // 0x141b91ac7: mov rax, rsi
    rax = v13696;

    // 0x141b91adb: mov r9, r15
    r9 = v13678;

    // 0x141b91ae5: mov rcx, r9
    rcx = v13736;

    // 0x141b91aec: mov r8, r9
    r8 = v13736;

    // 0x141b91b07: mov r10, r8
    r10 = v13783;

    // 0x141b91b31: mov r9, qword ptr [rbp - 8]
    r9 = v10830;

    // 0x141b91b35: mov rax, r9
    rax = v13839;

    // 0x141b91b3f: mov rcx, rax
    rcx = v13850;

    // 0x141b91b46: mov rdx, rax
    rdx = v13850;

    // 0x141b91b57: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v10895;

    // 0x141b91b86: mov rdx, r15
    rdx = v13678;

    // 0x141b91b90: mov rcx, rdx
    rcx = v13938;

    // 0x141b91b97: mov rsi, rdx
    rsi = v13938;

    // 0x141b91bcd: mov rdx, r15
    rdx = v13678;

    // 0x141b91bd7: mov rcx, rdx
    rcx = v14022;

    // 0x141b91bde: mov rsi, rdx
    rsi = v14022;

    // 0x141b91c11: mov rdx, r9
    rdx = v13839;

    // 0x141b91c1b: mov rcx, rdx
    rcx = v14106;

    // 0x141b91c22: mov rsi, rdx
    rsi = v14106;

    // 0x141b91c5a: mov rbx, qword ptr [rbp - 0x110]
    rbx = v4308;

    // 0x141b91c61: xor rbx, rcx
    rbx = t146;

    // 0x141b91c64: imul rbx, rcx
    rbx = t147;

    // 0x141b91c68: mov rcx, rbx
    rcx = v14192;

    // 0x141b91c6b: shr rcx, 0x3c
    rcx = t148;

    // 0x141b91c6f: mov rdi, rbx
    rdi = v14192;

    // 0x141b91c72: shr rdi, 0x20
    rdi = t149;

    // 0x141b91c76: shr rdi, cl
    rdi = t150;

    // 0x141b91c83: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3340;

    // 0x141b91c87: mov r9, rsi
    r9 = v14223;

    // 0x141b91c8a: xor r9, rcx
    r9 = t151;

    // 0x141b91c8d: imul r9, rcx
    r9 = t152;

    // 0x141b91c91: mov rcx, r9
    rcx = v14234;

    // 0x141b91c94: shr rcx, 0x3c
    rcx = t153;

    // 0x141b91c98: mov r10, r9
    r10 = v14234;

    // 0x141b91c9b: shr r10, 0x20
    r10 = t154;

    // 0x141b91c9f: shr r10, cl
    r10 = t155;

    // 0x141b91cac: mov r14, rsi
    r14 = v14223;

    // 0x141b91caf: xor r14, rcx
    r14 = t156;

    // 0x141b91cb2: imul r14, rcx
    r14 = t157;

    // 0x141b91cb6: mov rcx, r14
    rcx = v14274;

    // 0x141b91cb9: shr rcx, 0x3c
    rcx = t158;

    // 0x141b91cbd: mov r11, r14
    r11 = v14274;

    // 0x141b91cc0: shr r11, 0x20
    r11 = t159;

    // 0x141b91cc4: shr r11, cl
    r11 = t160;

    // 0x141b91cd1: xor rsi, rcx
    rsi = t161;

    // 0x141b91cd4: imul rsi, rcx
    rsi = t162;

    // 0x141b91cd8: mov rcx, rsi
    rcx = v14312;

    // 0x141b91cdb: shr rcx, 0x3c
    rcx = t163;

    // 0x141b91cdf: mov r13, rsi
    r13 = v14312;

    // 0x141b91ce2: shr r13, 0x20
    r13 = t164;

    // 0x141b91ce6: shr r13, cl
    r13 = t165;

    // 0x141b91cf1: mov rax, qword ptr [rbp - 0x98]
    rax = v13824;

    // 0x141b91d26: add r12, rcx
    r12 = v14397;

    // 0x141b91d29: mov rax, qword ptr [rbp - 0xb0]
    rax = v4432;

    // 0x141b91d30: mov rdx, qword ptr [rbp - 0x200]
    rdx = v4932;

    // 0x141b91d3a: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4915;

    // 0x141b91d41: sub rdx, rcx
    rdx = t166;

    // 0x141b91d44: add r12, rdx
    r12 = t167;

    // 0x141b91d4e: add rax, rcx
    rax = t168;

    // 0x141b91d51: mov rdx, qword ptr [rbp - 0x190]
    rdx = v2875;

    // 0x141b91d58: imul r12, rdx
    r12 = v14429;

    // 0x141b91d5c: add rax, r12
    rax = t169;

    // 0x141b91d70: mov rax, qword ptr [rbp - 0x50]
    rax = v2833;

    // 0x141b91da8: imul rax, rdx
    rax = v14508;

    // 0x141b91db6: xor rdi, rbx
    rdi = t170;

    // 0x141b91dc3: imul rdi, rax
    rdi = t171;

    // 0x141b91dc7: xor rdi, qword ptr [rbp - 0x238]
    rdi = t172;

    // 0x141b91dd5: xor r10, r9
    r10 = t173;

    // 0x141b91de2: imul r10, rax
    r10 = t174;

    // 0x141b91de6: xor r11, r14
    r11 = t175;

    // 0x141b91df3: imul r11, rax
    r11 = t176;

    // 0x141b91df7: xor r10, r11
    r10 = t177;

    // 0x141b91e04: xor rax, r10
    rax = t178;

    // 0x141b91e07: mov rcx, rax
    rcx = v14623;

    // 0x141b91e11: xor r13, rsi
    r13 = t179;

    // 0x141b91e1e: imul r13, rax
    r13 = t180;

    // 0x141b91e22: xor r13, r11
    r13 = t181;

    // 0x141b91e36: xor rax, r13
    rax = t182;

    // 0x141b91e4a: add rdx, rdi
    rdx = t183;

    // 0x141b91e4d: imul rdx, qword ptr [rbp - 0x250]
    rdx = t184;

    // 0x141b91e5b: or rax, rcx
    rax = t185;

    // 0x141b91e5e: sete dl
    rdx = t186;

    // 0x141b91e6e: mov r8, qword ptr [rbp - 0x78]
    r8 = v3340;

    // 0x141b91e72: mov rdx, r8
    rdx = v14744;

    // 0x141b91e75: xor rdx, rax
    rdx = t187;

    // 0x141b91e78: imul rdx, rax
    rdx = t188;

    // 0x141b91e7c: mov rcx, rdx
    rcx = v14755;

    // 0x141b91e7f: shr rcx, 0x3c
    rcx = t189;

    // 0x141b91e83: mov rsi, rdx
    rsi = v14755;

    // 0x141b91e86: shr rsi, 0x20
    rsi = t190;

    // 0x141b91e8a: shr rsi, cl
    rsi = t191;

    // 0x141b91e8d: xor rsi, rdx
    rsi = t192;

    // 0x141b91e90: imul rsi, rax
    rsi = t193;

    // 0x141b91e94: xor rsi, r11
    rsi = t194;

    // 0x141b91ea3: xor rcx, rsi
    rcx = t195;

    // 0x141b91ead: sete dl
    rdx = t196;

    // 0x141b91eba: mov rbx, r8
    rbx = v14744;

    // 0x141b91ebd: xor rbx, rax
    rbx = t197;

    // 0x141b91ec0: imul rbx, rax
    rbx = t198;

    // 0x141b91ec4: mov rcx, rbx
    rcx = v14842;

    // 0x141b91ec7: shr rcx, 0x3c
    rcx = t199;

    // 0x141b91ecb: mov r9, rbx
    r9 = v14842;

    // 0x141b91ece: shr r9, 0x20
    r9 = t200;

    // 0x141b91ed2: shr r9, cl
    r9 = t201;

    // 0x141b91edf: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3876;

    // 0x141b91ee6: xor rdi, rax
    rdi = t202;

    // 0x141b91ee9: imul rdi, rax
    rdi = t203;

    // 0x141b91eed: mov rcx, rdi
    rcx = v14882;

    // 0x141b91ef0: shr rcx, 0x3c
    rcx = t204;

    // 0x141b91ef4: mov r14, rdi
    r14 = v14882;

    // 0x141b91ef7: shr r14, 0x20
    r14 = t205;

    // 0x141b91efb: shr r14, cl
    r14 = t206;

    // 0x141b91f08: xor r8, rax
    r8 = t207;

    // 0x141b91f0b: imul r8, rax
    r8 = t208;

    // 0x141b91f0f: mov rcx, r8
    rcx = v14920;

    // 0x141b91f12: shr rcx, 0x3c
    rcx = t209;

    // 0x141b91f16: mov r10, r8
    r10 = v14920;

    // 0x141b91f19: shr r10, 0x20
    r10 = t210;

    // 0x141b91f1d: shr r10, cl
    r10 = t211;

    // 0x141b91f2a: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3038;

    // 0x141b91f31: mov r11, rsi
    r11 = v14951;

    // 0x141b91f34: xor r11, rcx
    r11 = v14949;

    // 0x141b91f3b: mov rcx, r11
    rcx = v14962;

    // 0x141b91f42: mov r13, r11
    r13 = v14962;

    // 0x141b91f56: xor rsi, rax
    rsi = v14991;

    // 0x141b91f5d: mov rcx, rsi
    rcx = v15000;

    // 0x141b91f64: mov rax, rsi
    rax = v15000;

    // 0x141b91f6e: mov rcx, qword ptr [rbp - 0x190]
    rcx = v2875;

    // 0x141b91f83: and edx, dword ptr [rbp - 0x58]
    rdx = t212;

    // 0x141b91f8a: xor r9, rbx
    r9 = t213;

    // 0x141b91f97: imul r9, rcx
    r9 = t214;

    // 0x141b91f9b: xor r9, qword ptr [rbp - 0x88]
    r9 = t215;

    // 0x141b91fa2: mov rbx, qword ptr [rbp - 0x10]
    rbx = v14704;

    // 0x141b91fa6: sub r9, rbx
    r9 = t216;

    // 0x141b91fb3: add rcx, r9
    rcx = t217;

    // 0x141b91fb6: xor r14, rdi
    r14 = t218;

    // 0x141b91fc3: imul r14, rdi
    r14 = t219;

    // 0x141b91fc7: xor r14, qword ptr [rbp - 0x218]
    r14 = t220;

    // 0x141b91fd5: imul rcx, rdx
    rcx = t221;

    // 0x141b91fd9: add rcx, rbx
    rcx = t222;

    // 0x141b91fdc: sub r14, rcx
    r14 = t223;

    // 0x141b91fe9: add r9, r14
    r9 = t224;

    // 0x141b91fec: xor r10, r8
    r10 = t225;

    // 0x141b91ff9: imul r10, rdx
    r10 = t226;

    // 0x141b91ffd: xor r10, qword ptr [rbp - 0x210]
    r10 = t227;

    // 0x141b9200b: imul r9, qword ptr [rbp - 0x198]
    r9 = t228;

    // 0x141b92013: add r9, rcx
    r9 = t229;

    // 0x141b92016: sub r10, r9
    r10 = t230;

    // 0x141b92023: add r14, r10
    r14 = t231;

    // 0x141b92026: imul r14, qword ptr [rbp - 0xb8]
    r14 = t232;

    // 0x141b9202e: add r14, r9
    r14 = t233;

    // 0x141b9205d: sub rbx, r14
    rbx = t234;

    // 0x141b92060: imul rbx, r12
    rbx = v15272;

    // 0x141b9207e: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3038;

    // 0x141b92085: mov rdx, r8
    rdx = v15303;

    // 0x141b92093: xor rdx, rax
    rdx = v15301;

    // 0x141b9209a: mov rcx, rdx
    rcx = v15320;

    // 0x141b920a1: mov rdi, rdx
    rdi = v15320;

    // 0x141b920cc: mov rdx, r8
    rdx = v15303;

    // 0x141b920da: xor rdx, rax
    rdx = v15377;

    // 0x141b920e1: mov rcx, rdx
    rcx = v15394;

    // 0x141b920e8: mov rdi, rdx
    rdi = v15394;

    // 0x141b92113: mov rax, r8
    rax = v15303;

    // 0x141b92121: xor rax, rcx
    rax = v15451;

    // 0x141b92128: mov rcx, rax
    rcx = v15468;

    // 0x141b9212f: mov rdx, rax
    rdx = v15468;

    // 0x141b92143: mov r8, qword ptr [rbp - 0x70]
    r8 = v5291;

    // 0x141b92147: xor r8, rcx
    r8 = v15497;

    // 0x141b92152: mov rcx, r8
    rcx = v15508;

    // 0x141b9216a: mov r9, qword ptr [rbp - 0x48]
    r9 = v7442;

    // 0x141b92179: mov rcx, r9
    rcx = v15557;

    // 0x141b92191: mov rdi, qword ptr [rbp - 8]
    rdi = v10830;

    // 0x141b921a0: mov rcx, rdi
    rcx = v15606;

    // 0x141b921cf: mov rcx, r15
    rcx = v15682;

    // 0x141b921d6: mov rsi, r15
    rsi = v15682;

    // 0x141b921e0: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2833;

    // 0x141b921ea: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3876;

    // 0x141b921f1: mov r10d, r12d
    r10 = t56;

    // 0x141b921f4: shr r10d, cl
    r10 = t235;

    // 0x141b9220b: add rbx, r14
    rbx = t236;

    // 0x141b9220e: sub rdx, rbx
    rdx = t237;

    // 0x141b9221b: add rax, rdx
    rax = t238;

    // 0x141b92269: mov rcx, rsi
    rcx = v15704;

    // 0x141b9228a: mov rsi, qword ptr [rbp - 0x190]
    rsi = v2875;

    // 0x141b92291: mov rdx, qword ptr [rbp - 0x10]
    rdx = v15660;

    // 0x141b9229a: mov rdi, rcx
    rdi = v15912;

    // 0x141b922a8: mov r9, rdx
    r9 = v15905;

    // 0x141b922af: mov rcx, r8
    rcx = v15799;

    // 0x141b922b2: sub rcx, rbx
    rcx = t239;

    // 0x141b922b5: sub rcx, rax
    rcx = v15948;

    // 0x141b922c5: add rdx, rcx
    rdx = t240;

    // 0x141b922c8: add rbx, qword ptr [rbp - 0x310]
    rbx = t241;

    // 0x141b922cf: add rbx, rax
    rbx = v15982;

    // 0x141b922dc: add rax, rbx
    rax = t242;

    // 0x141b922f2: mov r8, rcx
    r8 = v16019;

    // 0x141b922f9: add rax, rdx
    rax = v16000;

    // 0x141b92300: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4751;

    // 0x141b92304: or rdi, qword ptr [rbp - 0x1d8]
    rdi = t243;

    // 0x141b9230b: mov rax, qword ptr [rbp - 0x1e0]
    rax = v4642;

    // 0x141b92312: or rax, qword ptr [rbp - 0x58]
    rax = t244;

    // 0x141b92316: or rdi, rax
    rdi = t245;

    // 0x141b92327: mov rdx, r12
    rdx = v15728;

    // 0x141b9232a: imul rdx, rcx
    rdx = t246;

    // 0x141b92338: imul rax, r12
    rax = t247;

    // 0x141b9233c: add r10, rax
    r10 = t248;

    // 0x141b9233f: imul r10, rdi
    r10 = t249;

    // 0x141b92343: mov rdi, qword ptr [rbp - 0x1f0]
    rdi = v2805;

    // 0x141b9234a: imul rcx, rdi
    rcx = t250;

    // 0x141b9234e: sub rax, r10
    rax = t251;

    // 0x141b92351: add rcx, rax
    rcx = t252;

    // 0x141b92354: mov rbx, qword ptr [rbp - 0x1b0]
    rbx = v2831;

    // 0x141b9235b: lea rsi, [rax + rbx]
    rsi = t253;

    // 0x141b9235f: add rax, rdi
    rax = t254;

    // 0x141b92362: add r10, rdx
    r10 = t255;

    // 0x141b92365: mov r12, qword ptr [rbp - 0x240]
    r12 = v4246;

    // 0x141b9236c: imul rcx, r12
    rcx = t256;

    // 0x141b92370: sub rsi, rcx
    rsi = t257;

    // 0x141b92373: sub rax, rcx
    rax = t258;

    // 0x141b92376: add r10, rcx
    r10 = t259;

    // 0x141b92379: mov r15, qword ptr [rbp - 0x118]
    r15 = v15038;

    // 0x141b92380: imul rsi, r15
    rsi = v16172;

    // 0x141b92384: sub rax, rsi
    rax = t260;

    // 0x141b92387: add r10, rsi
    r10 = t261;

    // 0x141b9238a: mov rcx, r8
    rcx = v16030;

    // 0x141b9238d: or rcx, r9
    rcx = v15933;

    // 0x141b9239b: add r10, rax
    r10 = v16210;

    // 0x141b923a5: mov rcx, qword ptr [rbp - 0x318]
    rcx = v14811;

    // 0x141b923ac: or rcx, qword ptr [rbp - 0x320]
    rcx = t262;

    // 0x141b923b3: mov r13, qword ptr [rbp - 0x78]
    r13 = v3340;

    // 0x141b923c0: or rcx, qword ptr [rbp - 0x328]
    rcx = t263;

    // 0x141b923c7: setne al
    rax = t264;

    // 0x141b923ca: mov r14, rax
    r14 = v16303;

    // 0x141b923d7: mov rdi, r13
    rdi = v16270;

    // 0x141b923da: xor rdi, rax
    rdi = t265;

    // 0x141b923dd: imul rdi, rax
    rdi = t266;

    // 0x141b923e1: mov rcx, rdi
    rcx = v16318;

    // 0x141b923e4: shr rcx, 0x3c
    rcx = t267;

    // 0x141b923e8: mov rdx, rdi
    rdx = v16318;

    // 0x141b923eb: shr rdx, 0x20
    rdx = t268;

    // 0x141b923ef: shr rdx, cl
    rdx = t269;

    // 0x141b923fc: mov r10, r13
    r10 = v16270;

    // 0x141b923ff: xor r10, rax
    r10 = t270;

    // 0x141b92402: imul r10, rax
    r10 = t271;

    // 0x141b92406: mov rcx, r10
    rcx = v16358;

    // 0x141b92409: shr rcx, 0x3c
    rcx = t272;

    // 0x141b9240d: mov r9, r10
    r9 = v16358;

    // 0x141b92410: shr r9, 0x20
    r9 = t273;

    // 0x141b92414: shr r9, cl
    r9 = t274;

    // 0x141b92421: sub rcx, rbx
    rcx = t275;

    // 0x141b9242e: mov r11, qword ptr [rbp - 0x1e8]
    r11 = v2984;

    // 0x141b92439: add r11, rcx
    r11 = t276;

    // 0x141b9243c: add rsi, rcx
    rsi = t277;

    // 0x141b9243f: and r14d, dword ptr [rbp - 0x250]
    r14 = t278;

    // 0x141b92446: or r15, qword ptr [rbp - 0x10]
    r15 = v16196;

    // 0x141b9244e: mov r8, r12
    r8 = v16166;

    // 0x141b92451: or r8, r15
    r8 = t279;

    // 0x141b92454: or r8, r14
    r8 = t280;

    // 0x141b9246c: sub r11, rcx
    r11 = t281;

    // 0x141b9246f: imul r11, r8
    r11 = t282;

    // 0x141b9247a: sub rsi, rcx
    rsi = t283;

    // 0x141b9247d: sub rsi, r11
    rsi = t284;

    // 0x141b92480: add rcx, rbx
    rcx = t285;

    // 0x141b92483: add rcx, r11
    rcx = t286;

    // 0x141b92490: add r11, rcx
    r11 = t287;

    // 0x141b92493: mov r12, qword ptr [rbp - 0x18]
    r12 = v16019;

    // 0x141b9249b: add r11, rsi
    r11 = v16540;

    // 0x141b924af: mov rcx, rbx
    rcx = v16146;

    // 0x141b924b2: mov r15, rbx
    r15 = v16146;

    // 0x141b924b5: imul rcx, rsi
    rcx = t288;

    // 0x141b924b9: sub rcx, qword ptr [rbp - 0x1b8]
    rcx = t289;

    // 0x141b924ca: add r11, rcx
    r11 = t290;

    // 0x141b924cd: mov rbx, r14
    rbx = v16422;

    // 0x141b924d0: or rbx, qword ptr [rbp - 0x198]
    rbx = t291;

    // 0x141b924d7: imul rbx, r11
    rbx = t292;

    // 0x141b924db: xor rdx, rdi
    rdx = t293;

    // 0x141b924e8: imul rdx, rcx
    rdx = t294;

    // 0x141b924ec: xor r9, r10
    r9 = t295;

    // 0x141b924ef: imul r9, rax
    r9 = t296;

    // 0x141b924f3: xor r9, rdx
    r9 = t297;

    // 0x141b92500: xor rax, r9
    rax = t298;

    // 0x141b9250d: add rdi, rax
    rdi = t299;

    // 0x141b9251a: mov rdx, r15
    rdx = v16577;

    // 0x141b9251d: mov rcx, r15
    rcx = v16577;

    // 0x141b92520: and rcx, rax
    rcx = t300;

    // 0x141b92523: lea r10, [rdi + r15]
    r10 = t301;

    // 0x141b92527: and r10, rax
    r10 = t302;

    // 0x141b9252a: or r12, r8
    r12 = v16456;

    // 0x141b92531: mov rax, qword ptr [rbp - 0x188]
    rax = t303;

    // 0x141b92538: imul rax, r12
    rax = t304;

    // 0x141b9253c: add rax, r13
    rax = t305;

    // 0x141b9254d: shr rdx, 0x24
    rdx = t306;

    // 0x141b92551: shr rdi, 0x24
    rdi = t307;

    // 0x141b92558: adc edi, edx
    rdi = t308;

    // 0x141b92576: mov r12, qword ptr [rbp - 0x340]
    r12 = v9586;

    // 0x141b9258e: mov rax, qword ptr [rbp - 0x2c0]
    rax = v9770;

    // 0x141b925a3: mov rax, qword ptr [rbp - 0x2b8]
    rax = v9953;

    // 0x141b925ca: mov r11, r12
    r11 = v16898;

    // 0x141b925d4: mov rcx, r11
    rcx = v16916;

    // 0x141b925db: mov r9, r11
    r9 = v16916;

    // 0x141b925e2: shr r9, cl
    r9 = v16931;

    // 0x141b925ef: mov r14, r12
    r14 = v16898;

    // 0x141b925f9: mov rcx, r14
    rcx = v16956;

    // 0x141b92600: mov r15, r14
    r15 = v16956;

    // 0x141b92614: mov r8, r12
    r8 = v16898;

    // 0x141b9261e: mov rcx, r8
    rcx = v16996;

    // 0x141b92625: mov rdx, r8
    rdx = v16996;

    // 0x141b9262c: shr rdx, cl
    rdx = v17011;

    // 0x141b92640: mov rcx, r12
    rcx = v17034;

    // 0x141b92647: mov rax, r12
    rax = v17034;

    // 0x141b92656: shl rdi, 0x24
    rdi = t309;

    // 0x141b9265a: or rdi, r10
    rdi = t310;

    // 0x141b92660: imul rsi, rdi
    rsi = t311;

    // 0x141b92664: mov rcx, qword ptr [rbp - 0x90]
    rcx = t312;

    // 0x141b9266b: add rsi, rcx
    rsi = t313;

    // 0x141b9266e: add rcx, qword ptr [rbp - 0xd0]
    rcx = t314;

    // 0x141b92675: sub rsi, rbx
    rsi = t315;

    // 0x141b92678: sub rcx, rbx
    rcx = t316;

    // 0x141b9267b: add rbx, qword ptr [rbp - 0x1c0]
    rbx = t317;

    // 0x141b92682: imul rsi, qword ptr [rbp - 0xb8]
    rsi = t318;

    // 0x141b9268a: sub rcx, rsi
    rcx = t319;

    // 0x141b9268d: add rbx, rsi
    rbx = t320;

    // 0x141b92690: mov rsi, qword ptr [rbp - 0x18]
    rsi = v16019;

    // 0x141b92694: or rsi, qword ptr [rbp - 0x48]
    rsi = v16429;

    // 0x141b9269f: imul rcx, rsi
    rcx = v17136;

    // 0x141b926a3: add rbx, rcx
    rbx = t321;

    // 0x141b926bb: mov rdi, qword ptr [rbp - 0x1d0]
    rdi = v3025;

    // 0x141b926c2: sub rdi, rcx
    rdi = t322;

    // 0x141b926cf: add rsi, rdi
    rsi = t323;

    // 0x141b926d2: imul rsi, qword ptr [rbp - 8]
    rsi = t324;

    // 0x141b926e4: add rdi, rsi
    rdi = t325;

    // 0x141b9276c: mov rax, qword ptr [rbp - 0x358]
    rax = v9375;

    // 0x141b9277c: mov rcx, qword ptr [rbp - 0x350]
    rcx = v9536;

    // 0x141b9278a: mov rsi, qword ptr [rbp - 0x338]
    rsi = v11625;

    // 0x141b927cf: mov rdi, rsi
    rdi = v17496;

    // 0x141b927d9: mov rcx, rdi
    rcx = v17514;

    // 0x141b927e0: mov rdx, rdi
    rdx = v17514;

    // 0x141b927f4: mov r9, rsi
    r9 = v17496;

    // 0x141b927fe: mov rcx, r9
    rcx = v17554;

    // 0x141b92805: mov r10, r9
    r10 = v17554;

    // 0x141b92819: mov r11, rsi
    r11 = v17496;

    // 0x141b92823: mov rcx, r11
    rcx = v17594;

    // 0x141b9282a: mov rbx, r11
    rbx = v17594;

    // 0x141b92845: mov rcx, rsi
    rcx = v17632;

    // 0x141b9284c: mov r15, rsi
    r15 = v17632;

    // 0x141b928ab: mov rax, qword ptr [rbp - 0x398]
    rax = v6498;

    // 0x141b928bb: mov rcx, qword ptr [rbp - 0x390]
    rcx = v6685;

    // 0x141b928c9: mov rcx, rax
    rcx = v17802;

    // 0x141b9291b: mov rax, r10
    rax = v17890;

    // 0x141b92925: mov rcx, rax
    rcx = v17908;

    // 0x141b9292c: mov r11, rax
    r11 = v17908;

    // 0x141b92940: mov rbx, r10
    rbx = v17890;

    // 0x141b9294a: mov rcx, rbx
    rcx = v17948;

    // 0x141b92951: mov rsi, rbx
    rsi = v17948;

    // 0x141b92965: mov r15, r10
    r15 = v17890;

    // 0x141b9296f: mov rcx, r15
    rcx = v17988;

    // 0x141b92976: mov r12, r15
    r12 = v17988;

    // 0x141b92991: mov rcx, r10
    rcx = v18026;

    // 0x141b92998: mov r8, r10
    r8 = v18026;

    // 0x141b92a1d: mov rsi, qword ptr [rbp - 0x330]
    rsi = v12714;

    // 0x141b92a33: mov rax, qword ptr [rbp - 0xe0]
    rax = v12863;

    // 0x141b92a46: mov rax, qword ptr [rbp - 0xd8]
    rax = v13013;

    // 0x141b92a6a: mov rax, rsi
    rax = v18314;

    // 0x141b92a74: mov rcx, rax
    rcx = v18332;

    // 0x141b92a7b: mov rdx, rax
    rdx = v18332;

    // 0x141b92a8f: mov rdi, rsi
    rdi = v18314;

    // 0x141b92a99: mov rcx, rdi
    rcx = v18372;

    // 0x141b92aa0: mov r9, rdi
    r9 = v18372;

    // 0x141b92ab4: mov r11, rsi
    r11 = v18314;

    // 0x141b92abe: mov rcx, r11
    rcx = v18412;

    // 0x141b92ac5: mov r14, r11
    r14 = v18412;

    // 0x141b92ae0: mov rcx, rsi
    rcx = v18450;

    // 0x141b92ae7: mov r12, rsi
    r12 = v18450;

    // 0x141b92b46: mov rcx, qword ptr [rbp - 0x370]
    rcx = v10019;

    // 0x141b92b50: mov r11, qword ptr [rbp - 0x138]
    r11 = v5221;

    // 0x141b92b62: mov rax, qword ptr [rbp - 0x2d0]
    rax = v10157;

    // 0x141b92b77: mov rax, qword ptr [rbp - 0x2c8]
    rax = v10308;

    // 0x141b92b9e: mov rax, r11
    rax = v18666;

    // 0x141b92ba8: mov rcx, rax
    rcx = v18684;

    // 0x141b92baf: mov r9, rax
    r9 = v18684;

    // 0x141b92bc3: mov rsi, r11
    rsi = v18666;

    // 0x141b92bcd: mov rcx, rsi
    rcx = v18724;

    // 0x141b92bd4: mov rdi, rsi
    rdi = v18724;

    // 0x141b92be8: mov r15, r11
    r15 = v18666;

    // 0x141b92bf2: mov rcx, r15
    rcx = v18764;

    // 0x141b92bf9: mov r12, r15
    r12 = v18764;

    // 0x141b92c14: mov rcx, r11
    rcx = v18802;

    // 0x141b92c1b: mov r8, r11
    r8 = v18802;

    // 0x141b92c8a: mov rax, qword ptr [rbp - 0x348]
    rax = v12368;

    // 0x141b92c94: mov r9, qword ptr [rbp - 0x148]
    r9 = v5144;

    // 0x141b92ca6: mov rax, qword ptr [rbp - 0xf0]
    rax = v12506;

    // 0x141b92cbb: mov rax, qword ptr [rbp - 0xe8]
    rax = v12657;

    // 0x141b92ce2: mov r11, r9
    r11 = v19034;

    // 0x141b92cec: mov rcx, r11
    rcx = v19052;

    // 0x141b92cf3: mov rbx, r11
    rbx = v19052;

    // 0x141b92d07: mov rdi, r9
    rdi = v19034;

    // 0x141b92d11: mov rcx, rdi
    rcx = v19092;

    // 0x141b92d18: mov rax, rdi
    rax = v19092;

    // 0x141b92d2c: mov r15, r9
    r15 = v19034;

    // 0x141b92d36: mov rcx, r15
    rcx = v19132;

    // 0x141b92d3d: mov r12, r15
    r12 = v19132;

    // 0x141b92d5f: mov rcx, r9
    rcx = v19184;

    // 0x141b92d66: mov r13, r9
    r13 = v19184;

    // 0x141b92dcf: mov rbx, qword ptr [rbp - 0x3a8]
    rbx = v5927;

    // 0x141b92e14: mov r9, rbx
    r9 = v19402;

    // 0x141b92e1e: mov rcx, r9
    rcx = v19420;

    // 0x141b92e25: mov r10, r9
    r10 = v19420;

    // 0x141b92e39: mov rdi, rbx
    rdi = v19402;

    // 0x141b92e43: mov rcx, rdi
    rcx = v19460;

    // 0x141b92e4a: mov rax, rdi
    rax = v19460;

    // 0x141b92e5e: mov r14, rbx
    r14 = v19402;

    // 0x141b92e68: mov rcx, r14
    rcx = v19500;

    // 0x141b92e6f: mov r15, r14
    r15 = v19500;

    // 0x141b92e8a: mov rcx, rbx
    rcx = v19538;

    // 0x141b92e91: mov r13, rbx
    r13 = v19538;

    // 0x141b92efc: mov rax, qword ptr [rbp - 0x378]
    rax = v10372;

    // 0x141b92f06: mov r15, qword ptr [rbp - 0x3c0]
    r15 = v5389;

    // 0x141b92f10: mov rax, qword ptr [rbp - 0x2e0]
    rax = v10608;

    // 0x141b92f25: mov rax, qword ptr [rbp - 0x2d8]
    rax = v10801;

    // 0x141b92f4c: mov r11, r15
    r11 = v19765;

    // 0x141b92f56: mov rcx, r11
    rcx = v19783;

    // 0x141b92f5d: mov rdx, r11
    rdx = v19783;

    // 0x141b92f71: mov r8, r15
    r8 = v19765;

    // 0x141b92f7b: mov rcx, r8
    rcx = v19823;

    // 0x141b92f82: mov r12, r8
    r12 = v19823;

    // 0x141b92f96: mov rsi, r15
    rsi = v19765;

    // 0x141b92fa0: mov rcx, rsi
    rcx = v19863;

    // 0x141b92fa7: mov rax, rsi
    rax = v19863;

    // 0x141b92fc2: mov rcx, r15
    rcx = v19901;

    // 0x141b92fc9: mov rdi, r15
    rdi = v19901;

    // 0x141b93046: mov r13, qword ptr [rbp - 0x3c8]
    r13 = v5007;

    // 0x141b9308b: mov rax, r13
    rax = v20140;

    // 0x141b93095: mov rcx, rax
    rcx = v20158;

    // 0x141b9309c: mov r8, rax
    r8 = v20158;

    // 0x141b930b0: mov rdi, r13
    rdi = v20140;

    // 0x141b930ba: mov rcx, rdi
    rcx = v20198;

    // 0x141b930c1: mov r11, rdi
    r11 = v20198;

    // 0x141b930d5: mov r14, r13
    r14 = v20140;

    // 0x141b930df: mov rcx, r14
    rcx = v20238;

    // 0x141b930e6: mov r15, r14
    r15 = v20238;

    // 0x141b93104: mov rcx, r13
    rcx = v20283;

    // 0x141b9310b: mov r12, r13
    r12 = v20283;

    // 0x141b9316e: mov rsi, qword ptr [rbp - 0x360]
    rsi = v13061;

    // 0x141b9317e: mov rax, qword ptr [rbp - 0x100]
    rax = v13191;

    // 0x141b93191: mov rax, qword ptr [rbp - 0xf8]
    rax = v13330;

    // 0x141b931b5: mov r11, rsi
    r11 = v20496;

    // 0x141b931bf: mov rcx, r11
    rcx = v20514;

    // 0x141b931c6: mov r14, r11
    r14 = v20514;

    // 0x141b931cd: shr r14, cl
    r14 = v20529;

    // 0x141b931da: mov rdi, rsi
    rdi = v20496;

    // 0x141b931e4: mov rcx, rdi
    rcx = v20554;

    // 0x141b931eb: mov rax, rdi
    rax = v20554;

    // 0x141b931ff: mov r15, rsi
    r15 = v20496;

    // 0x141b93209: mov rcx, r15
    rcx = v20594;

    // 0x141b93210: mov r12, r15
    r12 = v20594;

    // 0x141b9322b: mov rcx, rsi
    rcx = v20632;

    // 0x141b93232: mov r9, rsi
    r9 = v20632;

    // 0x141b93239: shr r9, cl
    r9 = v20647;

    // 0x141b932ac: mov rdx, qword ptr [rbp - 0x3b8]
    rdx = v7084;

    // 0x141b932bc: mov rax, qword ptr [rbp - 0x160]
    rax = v7197;

    // 0x141b932cf: mov rax, qword ptr [rbp - 0x158]
    rax = v7347;

    // 0x141b932f3: mov rsi, rdx
    rsi = v20870;

    // 0x141b932fd: mov rcx, rsi
    rcx = v20888;

    // 0x141b93304: mov r8, rsi
    r8 = v20888;

    // 0x141b93318: mov r10, rdx
    r10 = v20870;

    // 0x141b93322: mov rcx, r10
    rcx = v20928;

    // 0x141b93329: mov r11, r10
    r11 = v20928;

    // 0x141b9333d: mov r14, rdx
    r14 = v20870;

    // 0x141b93347: mov rcx, r14
    rcx = v20968;

    // 0x141b9334e: mov r15, r14
    r15 = v20968;

    // 0x141b93369: mov rcx, rdx
    rcx = v21006;

    // 0x141b93370: mov r12, rdx
    r12 = v21006;

    // 0x141b933d7: mov rax, qword ptr [rbp - 0x150]
    rax = v5178;

    // 0x141b93416: mov rdx, rax
    rdx = v21212;

    // 0x141b93420: mov rcx, rdx
    rcx = v21230;

    // 0x141b93427: mov r11, rdx
    r11 = v21230;

    // 0x141b9343b: mov rdi, rax
    rdi = v21212;

    // 0x141b93445: mov rcx, rdi
    rcx = v21270;

    // 0x141b9344c: mov r15, rdi
    r15 = v21270;

    // 0x141b93460: mov r12, rax
    r12 = v21212;

    // 0x141b9346a: mov rcx, r12
    rcx = v21310;

    // 0x141b93471: mov r13, r12
    r13 = v21310;

    // 0x141b9348c: mov rcx, rax
    rcx = v21348;

    // 0x141b93493: mov r8, rax
    r8 = v21348;

    // 0x141b93507: mov rcx, qword ptr [rbp - 0x3d0]
    rcx = v6749;

    // 0x141b93511: mov rax, qword ptr [rbp - 0x170]
    rax = v5061;

    // 0x141b93521: mov rcx, qword ptr [rbp - 0x2f0]
    rcx = v6889;

    // 0x141b93534: mov rcx, qword ptr [rbp - 0x2e8]
    rcx = v7038;

    // 0x141b93558: mov rsi, rax
    rsi = v21587;

    // 0x141b93562: mov rcx, rsi
    rcx = v21605;

    // 0x141b93569: mov r11, rsi
    r11 = v21605;

    // 0x141b9357d: mov rdi, rax
    rdi = v21587;

    // 0x141b93587: mov rcx, rdi
    rcx = v21645;

    // 0x141b9358e: mov r15, rdi
    r15 = v21645;

    // 0x141b935a2: mov r12, rax
    r12 = v21587;

    // 0x141b935ac: mov rcx, r12
    rcx = v21685;

    // 0x141b935b3: mov r13, r12
    r13 = v21685;

    // 0x141b935ce: mov rcx, rax
    rcx = v21723;

    // 0x141b935d5: mov rdx, rax
    rdx = v21723;

    // 0x141b93649: mov rcx, qword ptr [rbp - 0x3d8]
    rcx = v5876;

    // 0x141b93653: mov rax, qword ptr [rbp - 0x168]
    rax = v5409;

    // 0x141b93663: mov rcx, qword ptr [rbp - 0x300]
    rcx = v6045;

    // 0x141b93676: mov rcx, qword ptr [rbp - 0x2f8]
    rcx = v6196;

    // 0x141b9369a: mov rdi, rax
    rdi = v21962;

    // 0x141b936a4: mov rcx, rdi
    rcx = v21980;

    // 0x141b936ab: mov r14, rdi
    r14 = v21980;

    // 0x141b936bf: mov r15, rax
    r15 = v21962;

    // 0x141b936c9: mov rcx, r15
    rcx = v22020;

    // 0x141b936d0: mov rsi, r15
    rsi = v22020;

    // 0x141b936e4: mov r12, rax
    r12 = v21962;

    // 0x141b936ee: mov rcx, r12
    rcx = v22060;

    // 0x141b936f5: mov r13, r12
    r13 = v22060;

    // 0x141b93710: mov rcx, rax
    rcx = v22098;

    // 0x141b93717: mov rdx, rax
    rdx = v22098;

    // 0x141b9378b: mov rax, qword ptr [rbp - 0x388]
    rax = v13378;

    // 0x141b93795: mov rdx, qword ptr [rbp - 0x178]
    rdx = v5709;

    // 0x141b937a5: mov rax, qword ptr [rbp - 0x128]
    rax = v13508;

    // 0x141b937b8: mov rax, qword ptr [rbp - 0x120]
    rax = v13649;

    // 0x141b937dc: mov rax, rdx
    rax = v22337;

    // 0x141b937e6: mov rcx, rax
    rcx = v22355;

    // 0x141b937ed: mov r14, rax
    r14 = v22355;

    // 0x141b93801: mov r15, rdx
    r15 = v22337;

    // 0x141b9380b: mov rcx, r15
    rcx = v22395;

    // 0x141b93812: mov rsi, r15
    rsi = v22395;

    // 0x141b93826: mov rbx, rdx
    rbx = v22337;

    // 0x141b93830: mov rcx, rbx
    rcx = v22435;

    // 0x141b93837: mov r12, rbx
    r12 = v22435;

    // 0x141b93852: mov rcx, rdx
    rcx = v22473;

    // 0x141b93859: mov r13, rdx
    r13 = v22473;

    // 0x141b938cd: mov rsi, qword ptr [rbp - 0x3a0]
    rsi = v12051;

    // 0x141b9390f: mov rax, rsi
    rax = v22702;

    // 0x141b93919: mov rcx, rax
    rcx = v22720;

    // 0x141b93920: mov rdx, rax
    rdx = v22720;

    // 0x141b93934: mov rdi, rsi
    rdi = v22702;

    // 0x141b9393e: mov rcx, rdi
    rcx = v22760;

    // 0x141b93945: mov r15, rdi
    r15 = v22760;

    // 0x141b93959: mov rbx, rsi
    rbx = v22702;

    // 0x141b93963: mov rcx, rbx
    rcx = v22800;

    // 0x141b9396a: mov r12, rbx
    r12 = v22800;

    // 0x141b93985: mov rcx, rsi
    rcx = v22838;

    // 0x141b9398c: mov r13, rsi
    r13 = v22838;

    // 0x141b93a08: mov r9, qword ptr [rbp - 0x110]
    r9 = v4308;

    // 0x141b93a0f: mov r14, r9
    r14 = v23000;

    // 0x141b93a12: xor r14, rax
    r14 = t326;

    // 0x141b93a15: imul r14, rax
    r14 = t327;

    // 0x141b93a19: mov rcx, r14
    rcx = v23011;

    // 0x141b93a1c: shr rcx, 0x3c
    rcx = t328;

    // 0x141b93a20: mov r15, r14
    r15 = v23011;

    // 0x141b93a23: shr r15, 0x20
    r15 = t329;

    // 0x141b93a27: shr r15, cl
    r15 = t330;

    // 0x141b93a2a: mov r12, qword ptr [rbp - 0x50]
    r12 = v2833;

    // 0x141b93a40: xor r9, rcx
    r9 = t331;

    // 0x141b93a43: imul r9, rcx
    r9 = t332;

    // 0x141b93a47: mov rcx, r9
    rcx = v23062;

    // 0x141b93a4a: shr rcx, 0x3c
    rcx = t333;

    // 0x141b93a4e: mov r13, r9
    r13 = v23062;

    // 0x141b93a51: shr r13, 0x20
    r13 = t334;

    // 0x141b93a55: shr r13, cl
    r13 = t335;

    // 0x141b93a62: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3876;

    // 0x141b93a69: mov r8, r11
    r8 = v23093;

    // 0x141b93a6c: xor r8, rcx
    r8 = t336;

    // 0x141b93a6f: imul r8, rcx
    r8 = t337;

    // 0x141b93a73: mov rcx, r8
    rcx = v23104;

    // 0x141b93a76: shr rcx, 0x3c
    rcx = t338;

    // 0x141b93a7a: mov rsi, r8
    rsi = v23104;

    // 0x141b93a7d: shr rsi, 0x20
    rsi = t339;

    // 0x141b93a81: shr rsi, cl
    rsi = t340;

    // 0x141b93a91: xor r11, rax
    r11 = t341;

    // 0x141b93a94: imul r11, rax
    r11 = t342;

    // 0x141b93a98: mov rcx, r11
    rcx = v23144;

    // 0x141b93a9b: shr rcx, 0x3c
    rcx = t343;

    // 0x141b93a9f: mov rdi, r11
    rdi = v23144;

    // 0x141b93aa2: shr rdi, 0x20
    rdi = t344;

    // 0x141b93aa6: shr rdi, cl
    rdi = t345;

    // 0x141b93ac0: mov rax, qword ptr [rbp - 0x10]
    rax = v15905;

    // 0x141b93ac4: or rax, rdx
    rax = v23203;

    // 0x141b93ac7: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3038;

    // 0x141b93ace: sub r10, rbx
    r10 = v23230;

    // 0x141b93ae7: sub rax, r10
    rax = v23246;

    // 0x141b93aea: mov rbx, qword ptr [rbp - 0x18]
    rbx = v16019;

    // 0x141b93af2: add rax, rcx
    rax = v23250;

    // 0x141b93afc: mov r10, qword ptr [rbp - 0x418]
    r10 = v3051;

    // 0x141b93b03: mov rdx, qword ptr [rbp - 0x3f8]
    rdx = v3616;

    // 0x141b93b0a: lea rax, [rdx + r10]
    rax = t346;

    // 0x141b93b0e: imul rax, qword ptr [rbp - 0x1a0]
    rax = t347;

    // 0x141b93b20: imul rcx, r10
    rcx = t348;

    // 0x1403d5d90: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x5d;
    *(uint64_t*)0x7fff001fee38 = 0x1403d5d95;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t349;
    *(uint8_t*)0x7fff001fee4e = t350;
    *(uint8_t*)0x7fff001fee4d = t351;
    *(uint8_t*)0x7fff001fee4c = t352;
    *(uint8_t*)0x7fff001fee4b = t353;
    *(uint8_t*)0x7fff001fee4a = t354;
    *(uint8_t*)0x7fff001fee49 = t355;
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
    *(uint8_t*)0x7fff001fee77 = t356;
    *(uint8_t*)0x7fff001fee76 = t357;
    *(uint8_t*)0x7fff001fee75 = t358;
    *(uint8_t*)0x7fff001fee74 = t359;
    *(uint8_t*)0x7fff001fee73 = t360;
    *(uint8_t*)0x7fff001fee72 = t361;
    *(uint8_t*)0x7fff001fee71 = t362;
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
    *(uint8_t*)0x7fff001fee97 = t363;
    *(uint8_t*)0x7fff001fee96 = t364;
    *(uint8_t*)0x7fff001fee95 = t365;
    *(uint8_t*)0x7fff001fee94 = t366;
    *(uint8_t*)0x7fff001fee93 = t367;
    *(uint8_t*)0x7fff001fee92 = t368;
    *(uint8_t*)0x7fff001fee91 = t369;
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
    *(uint8_t*)0x7fff001feecf = t370;
    *(uint8_t*)0x7fff001feece = t371;
    *(uint8_t*)0x7fff001feecd = t372;
    *(uint8_t*)0x7fff001feecc = t373;
    *(uint8_t*)0x7fff001feecb = t374;
    *(uint8_t*)0x7fff001feeca = t375;
    *(uint8_t*)0x7fff001feec9 = t376;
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
    *(uint8_t*)0x7fff001fee27 = t377;
    *(uint8_t*)0x7fff001fee26 = t378;
    *(uint8_t*)0x7fff001fee25 = t379;
    *(uint8_t*)0x7fff001fee24 = t380;
    *(uint8_t*)0x7fff001fee23 = t381;
    *(uint8_t*)0x7fff001fee22 = t382;
    *(uint8_t*)0x7fff001fee21 = t383;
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
    *(uint8_t*)0x7fff001fef2f = t384;
    *(uint8_t*)0x7fff001fef2e = t385;
    *(uint8_t*)0x7fff001fef2d = t386;
    *(uint8_t*)0x7fff001fef2c = t387;
    *(uint8_t*)0x7fff001fef2b = t388;
    *(uint8_t*)0x7fff001fef2a = t389;
    *(uint8_t*)0x7fff001fef29 = t390;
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
    *(uint8_t*)0x7fff001fef3f = t391;
    *(uint8_t*)0x7fff001fef3e = t392;
    *(uint8_t*)0x7fff001fef3d = t393;
    *(uint8_t*)0x7fff001fef3c = t394;
    *(uint8_t*)0x7fff001fef3b = t395;
    *(uint8_t*)0x7fff001fef3a = t396;
    *(uint8_t*)0x7fff001fef39 = t397;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t398;
    *(uint8_t*)0x7fff001fef46 = t399;
    *(uint8_t*)0x7fff001fef45 = t400;
    *(uint8_t*)0x7fff001fef44 = t401;
    *(uint8_t*)0x7fff001fef43 = t402;
    *(uint8_t*)0x7fff001fef42 = t403;
    *(uint8_t*)0x7fff001fef41 = t404;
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
    *(uint8_t*)0x7fff001fef67 = t405;
    *(uint8_t*)0x7fff001fef66 = t406;
    *(uint8_t*)0x7fff001fef65 = t407;
    *(uint8_t*)0x7fff001fef64 = t408;
    *(uint8_t*)0x7fff001fef63 = t409;
    *(uint8_t*)0x7fff001fef62 = t410;
    *(uint8_t*)0x7fff001fef61 = t411;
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
    *(uint8_t*)0x7fff001fef97 = t412;
    *(uint8_t*)0x7fff001fef96 = t413;
    *(uint8_t*)0x7fff001fef95 = t414;
    *(uint8_t*)0x7fff001fef94 = t415;
    *(uint8_t*)0x7fff001fef93 = t416;
    *(uint8_t*)0x7fff001fef92 = t417;
    *(uint8_t*)0x7fff001fef91 = t418;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t419;
    *(uint8_t*)0x7fff001fef9e = t420;
    *(uint8_t*)0x7fff001fef9d = t421;
    *(uint8_t*)0x7fff001fef9c = t422;
    *(uint8_t*)0x7fff001fef9b = t423;
    *(uint8_t*)0x7fff001fef9a = t424;
    *(uint8_t*)0x7fff001fef99 = t425;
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
    *(uint8_t*)0x7fff001fefb7 = t426;
    *(uint8_t*)0x7fff001fefb6 = t427;
    *(uint8_t*)0x7fff001fefb5 = t428;
    *(uint8_t*)0x7fff001fefb4 = t429;
    *(uint8_t*)0x7fff001fefb3 = t430;
    *(uint8_t*)0x7fff001fefb2 = t431;
    *(uint8_t*)0x7fff001fefb1 = t432;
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

    // 0x1403d5d9f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f4a78a: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xb;
    *(uint8_t*)0x7fff001fee46 = 0xad;
    *(uint8_t*)0x7fff001fee45 = 0x4b;
    *(uint8_t*)0x7fff001fee44 = 0x2c;
    *(uint8_t*)0x7fff001fee43 = 0x2f;
    *(uint8_t*)0x7fff001fee42 = 0xd6;
    *(uint8_t*)0x7fff001fee41 = 0x88;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f4a79b: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xef;
    *(uint8_t*)0x7fff001fefde = 0x14;
    *(uint8_t*)0x7fff001fefdd = 0x9a;
    *(uint8_t*)0x7fff001fefdc = 0x8c;
    *(uint8_t*)0x7fff001fefdb = 0xe8;
    *(uint8_t*)0x7fff001fefda = 0x88;
    *(uint8_t*)0x7fff001fefd9 = 0x6a;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b8fc4f: push rbp
    *(uint8_t*)0x7fff001fee37 = t405;
    *(uint8_t*)0x7fff001fee36 = t406;
    *(uint8_t*)0x7fff001fee35 = t407;
    *(uint8_t*)0x7fff001fee34 = t408;
    *(uint8_t*)0x7fff001fee33 = t409;
    *(uint8_t*)0x7fff001fee32 = t410;
    *(uint8_t*)0x7fff001fee31 = t411;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b8fc5e: mov qword ptr [rbp - 0x310], rax
    *(uint8_t*)0x7fff001feb27 = 0xb;
    *(uint8_t*)0x7fff001feb26 = 0xad;
    *(uint8_t*)0x7fff001feb25 = 0x4b;
    *(uint8_t*)0x7fff001feb24 = 0x2c;
    *(uint8_t*)0x7fff001feb23 = 0x2f;
    *(uint8_t*)0x7fff001feb22 = 0xd6;
    *(uint8_t*)0x7fff001feb21 = 0x88;
    *(uint64_t*)0x7fff001feb20 = v2792;

    // 0x141b8fc6a: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = t433;
    *(uint8_t*)0x7fff001fec46 = t434;
    *(uint8_t*)0x7fff001fec45 = t435;
    *(uint8_t*)0x7fff001fec44 = t436;
    *(uint8_t*)0x7fff001fec43 = t437;
    *(uint8_t*)0x7fff001fec42 = t438;
    *(uint8_t*)0x7fff001fec41 = t439;
    *(uint64_t*)0x7fff001fec40 = v2805;

    // 0x141b8fc76: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t440;
    *(uint8_t*)0x7fff001fecae = t441;
    *(uint8_t*)0x7fff001fecad = t442;
    *(uint8_t*)0x7fff001fecac = t443;
    *(uint8_t*)0x7fff001fecab = t444;
    *(uint8_t*)0x7fff001fecaa = t445;
    *(uint8_t*)0x7fff001feca9 = t446;
    *(uint64_t*)0x7fff001feca8 = v2818;

    // 0x141b8fca4: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x18b9a3c137e151e7;

    // 0x141b8fca7: setb byte ptr [rbp - 0x23]
    *(uint8_t*)0x7fff001fee0d = 0x0;

    // 0x141b8fcb8: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x18b9a3c137e151e8;

    // 0x141b8fd06: mov qword ptr [rbp - 0x1b0], r10
    *(uint8_t*)0x7fff001fec87 = t447;
    *(uint8_t*)0x7fff001fec86 = t448;
    *(uint8_t*)0x7fff001fec85 = t449;
    *(uint8_t*)0x7fff001fec84 = t450;
    *(uint8_t*)0x7fff001fec83 = t451;
    *(uint8_t*)0x7fff001fec82 = t452;
    *(uint8_t*)0x7fff001fec81 = t453;
    *(uint64_t*)0x7fff001fec80 = v2831;

    // 0x141b8fd13: mov qword ptr [rbp - 0x1b8], rsi
    *(uint64_t*)0x7fff001fec78 = v2933;

    // 0x141b8fd22: mov qword ptr [rbp - 0x1e8], rax
    *(uint64_t*)0x7fff001fec48 = v2984;

    // 0x141b8fd2e: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t454;
    *(uint8_t*)0x7fff001fed66 = t455;
    *(uint8_t*)0x7fff001fed65 = t456;
    *(uint8_t*)0x7fff001fed64 = t457;
    *(uint8_t*)0x7fff001fed63 = t458;
    *(uint8_t*)0x7fff001fed62 = t459;
    *(uint8_t*)0x7fff001fed61 = t460;
    *(uint64_t*)0x7fff001fed60 = v2997;

    // 0x141b8fd45: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x1;
    *(uint8_t*)0x7fff001febdb = 0x40;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x3d;
    *(uint64_t*)0x7fff001febd8 = v3012;

    // 0x141b8fd54: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = t461;
    *(uint8_t*)0x7fff001fec66 = t462;
    *(uint8_t*)0x7fff001fec65 = t463;
    *(uint8_t*)0x7fff001fec64 = t464;
    *(uint8_t*)0x7fff001fec63 = t465;
    *(uint8_t*)0x7fff001fec62 = t466;
    *(uint8_t*)0x7fff001fec61 = t467;
    *(uint64_t*)0x7fff001fec60 = v3025;

    // 0x141b8fd63: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3038;

    // 0x141b8fd72: mov qword ptr [rbp - 0x418], rsi
    *(uint8_t*)0x7fff001fea1f = t468;
    *(uint8_t*)0x7fff001fea1e = t469;
    *(uint8_t*)0x7fff001fea1d = t470;
    *(uint8_t*)0x7fff001fea1c = t471;
    *(uint8_t*)0x7fff001fea1b = t472;
    *(uint8_t*)0x7fff001fea1a = t473;
    *(uint8_t*)0x7fff001fea19 = t474;
    *(uint64_t*)0x7fff001fea18 = v3051;

    // 0x141b8fd81: mov qword ptr [rbp - 0x420], rsi
    *(uint8_t*)0x7fff001fea17 = t475;
    *(uint8_t*)0x7fff001fea16 = t476;
    *(uint8_t*)0x7fff001fea15 = t477;
    *(uint8_t*)0x7fff001fea14 = t478;
    *(uint8_t*)0x7fff001fea13 = t479;
    *(uint8_t*)0x7fff001fea12 = t480;
    *(uint8_t*)0x7fff001fea11 = t481;
    *(uint64_t*)0x7fff001fea10 = v3064;

    // 0x141b8fd90: mov qword ptr [rbp - 0x430], rsi
    *(uint8_t*)0x7fff001fea07 = t482;
    *(uint8_t*)0x7fff001fea06 = t483;
    *(uint8_t*)0x7fff001fea05 = t484;
    *(uint8_t*)0x7fff001fea04 = t485;
    *(uint8_t*)0x7fff001fea03 = t486;
    *(uint8_t*)0x7fff001fea02 = t487;
    *(uint8_t*)0x7fff001fea01 = t488;
    *(uint64_t*)0x7fff001fea00 = v3077;

    // 0x141b8fd9f: mov qword ptr [rbp - 0x248], rdi
    *(uint8_t*)0x7fff001febef = t489;
    *(uint8_t*)0x7fff001febee = t490;
    *(uint8_t*)0x7fff001febed = t491;
    *(uint8_t*)0x7fff001febec = t492;
    *(uint8_t*)0x7fff001febeb = t493;
    *(uint8_t*)0x7fff001febea = t494;
    *(uint8_t*)0x7fff001febe9 = t495;
    *(uint64_t*)0x7fff001febe8 = v3090;

    // 0x141b8fdae: mov qword ptr [rbp - 0x478], rsi
    *(uint8_t*)0x7fff001fe9bf = 0x0;
    *(uint8_t*)0x7fff001fe9be = 0x0;
    *(uint8_t*)0x7fff001fe9bd = 0x0;
    *(uint8_t*)0x7fff001fe9bc = 0x0;
    *(uint8_t*)0x7fff001fe9bb = 0x0;
    *(uint8_t*)0x7fff001fe9ba = 0x0;
    *(uint8_t*)0x7fff001fe9b9 = 0x0;
    *(uint64_t*)0x7fff001fe9b8 = v3103;

    // 0x141b8fdbd: mov qword ptr [rbp - 0x470], rsi
    *(uint8_t*)0x7fff001fe9c7 = 0x0;
    *(uint8_t*)0x7fff001fe9c6 = 0x0;
    *(uint8_t*)0x7fff001fe9c5 = 0x0;
    *(uint8_t*)0x7fff001fe9c4 = 0x0;
    *(uint8_t*)0x7fff001fe9c3 = 0x0;
    *(uint8_t*)0x7fff001fe9c2 = 0x0;
    *(uint8_t*)0x7fff001fe9c1 = 0x0;
    *(uint64_t*)0x7fff001fe9c0 = v3116;

    // 0x141b8fdcc: mov qword ptr [rbp - 0x488], rsi
    *(uint8_t*)0x7fff001fe9af = 0x0;
    *(uint8_t*)0x7fff001fe9ae = 0x0;
    *(uint8_t*)0x7fff001fe9ad = 0x0;
    *(uint8_t*)0x7fff001fe9ac = 0x0;
    *(uint8_t*)0x7fff001fe9ab = 0x0;
    *(uint8_t*)0x7fff001fe9aa = 0x0;
    *(uint8_t*)0x7fff001fe9a9 = 0x0;
    *(uint64_t*)0x7fff001fe9a8 = v3129;

    // 0x141b8fddb: mov qword ptr [rbp - 0x480], rsi
    *(uint8_t*)0x7fff001fe9b7 = 0x0;
    *(uint8_t*)0x7fff001fe9b6 = 0x0;
    *(uint8_t*)0x7fff001fe9b5 = 0x0;
    *(uint8_t*)0x7fff001fe9b4 = 0x0;
    *(uint8_t*)0x7fff001fe9b3 = 0x0;
    *(uint8_t*)0x7fff001fe9b2 = 0x0;
    *(uint8_t*)0x7fff001fe9b1 = 0x0;
    *(uint64_t*)0x7fff001fe9b0 = v3142;

    // 0x141b8fdf4: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = t496;
    *(uint8_t*)0x7fff001fec76 = t497;
    *(uint8_t*)0x7fff001fec75 = t498;
    *(uint8_t*)0x7fff001fec74 = t499;
    *(uint8_t*)0x7fff001fec73 = t500;
    *(uint8_t*)0x7fff001fec72 = t501;
    *(uint8_t*)0x7fff001fec71 = t502;
    *(uint64_t*)0x7fff001fec70 = v2982;

    // 0x141b8fdfb: mov qword ptr [rsi + rdx], r8
    *(uint8_t*)0x7fff001fe997 = t496;
    *(uint8_t*)0x7fff001fe996 = t497;
    *(uint8_t*)0x7fff001fe995 = t498;
    *(uint8_t*)0x7fff001fe994 = t499;
    *(uint8_t*)0x7fff001fe993 = t500;
    *(uint8_t*)0x7fff001fe992 = t501;
    *(uint8_t*)0x7fff001fe991 = t502;
    *(uint64_t*)0x7fff001fe990 = v2982;

    // 0x141b8fe0c: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3183;

    // 0x141b8fe1b: mov qword ptr [rdx + r8], r8
    *(uint8_t*)0x7fff001fe997 = t496;
    *(uint8_t*)0x7fff001fe996 = t497;
    *(uint8_t*)0x7fff001fe995 = t498;
    *(uint8_t*)0x7fff001fe994 = t499;
    *(uint8_t*)0x7fff001fe993 = t500;
    *(uint8_t*)0x7fff001fe992 = t501;
    *(uint8_t*)0x7fff001fe991 = t502;
    *(uint64_t*)0x7fff001fe990 = v2982;

    // 0x141b8fe50: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001fe997 = t489;
    *(uint8_t*)0x7fff001fe996 = t490;
    *(uint8_t*)0x7fff001fe995 = t491;
    *(uint8_t*)0x7fff001fe994 = t492;
    *(uint8_t*)0x7fff001fe993 = t493;
    *(uint8_t*)0x7fff001fe992 = t494;
    *(uint8_t*)0x7fff001fe991 = t495;
    *(uint64_t*)0x7fff001fe990 = v3090;

    // 0x141b8fefd: mov qword ptr [rbp - 0x408], rcx
    *(uint8_t*)0x7fff001fea2f = t503;
    *(uint8_t*)0x7fff001fea2e = t504;
    *(uint8_t*)0x7fff001fea2d = t505;
    *(uint8_t*)0x7fff001fea2c = t506;
    *(uint8_t*)0x7fff001fea2b = t507;
    *(uint8_t*)0x7fff001fea2a = t508;
    *(uint8_t*)0x7fff001fea29 = t509;
    *(uint64_t*)0x7fff001fea28 = v3453;

    // 0x141b8ff11: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t510;
    *(uint8_t*)0x7fff001fedbe = t511;
    *(uint8_t*)0x7fff001fedbd = t512;
    *(uint8_t*)0x7fff001fedbc = t513;
    *(uint8_t*)0x7fff001fedbb = t514;
    *(uint8_t*)0x7fff001fedba = t515;
    *(uint8_t*)0x7fff001fedb9 = t516;
    *(uint64_t*)0x7fff001fedb8 = v3340;

    // 0x141b8ff37: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = t517;
    *(uint8_t*)0x7fff001fec26 = t518;
    *(uint8_t*)0x7fff001fec25 = t519;
    *(uint8_t*)0x7fff001fec24 = t520;
    *(uint8_t*)0x7fff001fec23 = t521;
    *(uint8_t*)0x7fff001fec22 = t522;
    *(uint8_t*)0x7fff001fec21 = t523;
    *(uint64_t*)0x7fff001fec20 = v3440;

    // 0x141b8ff4e: mov qword ptr [rbp - 0x410], rcx
    *(uint8_t*)0x7fff001fea27 = t524;
    *(uint8_t*)0x7fff001fea26 = t525;
    *(uint8_t*)0x7fff001fea25 = t526;
    *(uint8_t*)0x7fff001fea24 = t527;
    *(uint8_t*)0x7fff001fea23 = t528;
    *(uint8_t*)0x7fff001fea22 = t529;
    *(uint8_t*)0x7fff001fea21 = t530;
    *(uint64_t*)0x7fff001fea20 = v3555;

    // 0x141b8ff5f: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0xef;
    *(uint8_t*)0x7fff001fede6 = 0x14;
    *(uint8_t*)0x7fff001fede5 = 0x9a;
    *(uint8_t*)0x7fff001fede4 = 0x8c;
    *(uint8_t*)0x7fff001fede3 = 0xe8;
    *(uint8_t*)0x7fff001fede2 = 0x88;
    *(uint8_t*)0x7fff001fede1 = 0x6a;
    *(uint64_t*)0x7fff001fede0 = v2833;

    // 0x141b8ff69: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feb2f = 0xbc;
    *(uint8_t*)0x7fff001feb2e = 0x8;
    *(uint8_t*)0x7fff001feb2d = 0x67;
    *(uint8_t*)0x7fff001feb2c = 0x45;
    *(uint8_t*)0x7fff001feb2b = 0xfa;
    *(uint8_t*)0x7fff001feb2a = 0x10;
    *(uint8_t*)0x7fff001feb29 = 0x4e;
    *(uint64_t*)0x7fff001feb28 = v3595;

    // 0x141b8ff7d: mov qword ptr [rbp - 0x3f8], rdx
    *(uint8_t*)0x7fff001fea3f = 0x35;
    *(uint8_t*)0x7fff001fea3e = 0x41;
    *(uint8_t*)0x7fff001fea3d = 0x6b;
    *(uint8_t*)0x7fff001fea3c = 0x87;
    *(uint8_t*)0x7fff001fea3b = 0xd1;
    *(uint8_t*)0x7fff001fea3a = 0xf5;
    *(uint8_t*)0x7fff001fea39 = 0xd2;
    *(uint64_t*)0x7fff001fea38 = v3616;

    // 0x141b8ff87: mov qword ptr [rbp - 0x468], r11
    *(uint8_t*)0x7fff001fe9cf = t531;
    *(uint8_t*)0x7fff001fe9ce = t532;
    *(uint8_t*)0x7fff001fe9cd = t533;
    *(uint8_t*)0x7fff001fe9cc = t534;
    *(uint8_t*)0x7fff001fe9cb = t535;
    *(uint8_t*)0x7fff001fe9ca = t536;
    *(uint8_t*)0x7fff001fe9c9 = t537;
    *(uint64_t*)0x7fff001fe9c8 = v3635;

    // 0x141b8ffa5: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3665;

    // 0x141b8fffa: mov qword ptr [rbp - 0x400], rcx
    *(uint8_t*)0x7fff001fea37 = t538;
    *(uint8_t*)0x7fff001fea36 = t539;
    *(uint8_t*)0x7fff001fea35 = t540;
    *(uint8_t*)0x7fff001fea34 = t541;
    *(uint8_t*)0x7fff001fea33 = t542;
    *(uint8_t*)0x7fff001fea32 = t543;
    *(uint8_t*)0x7fff001fea31 = t544;
    *(uint64_t*)0x7fff001fea30 = v3770;

    // 0x141b90009: and eax, ebx
    *(bytes<0>*)<sym> = t545;

    // 0x141b9000b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t546;
    *(uint8_t*)0x7fff001fed7e = t547;
    *(uint8_t*)0x7fff001fed7d = t548;
    *(uint8_t*)0x7fff001fed7c = t549;
    *(uint8_t*)0x7fff001fed7b = t550;
    *(uint8_t*)0x7fff001fed7a = t551;
    *(uint8_t*)0x7fff001fed79 = t552;
    *(uint64_t*)0x7fff001fed78 = v3793;

    // 0x141b90023: mov qword ptr [rbp - 0x118], r15
    *(uint64_t*)0x7fff001fed18 = v3010;

    // 0x141b9003e: movzx eax, word ptr [rcx + rdi]
    *(bytes<0>*)<sym> = t553;
    *(bytes<0>*)<sym> = t554;

    // 0x141b900b7: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t555;
    *(uint8_t*)0x7fff001fed8e = t556;
    *(uint8_t*)0x7fff001fed8d = t557;
    *(uint8_t*)0x7fff001fed8c = t558;
    *(uint8_t*)0x7fff001fed8b = t559;
    *(uint8_t*)0x7fff001fed8a = t560;
    *(uint8_t*)0x7fff001fed89 = t495;
    *(uint64_t*)0x7fff001fed88 = v3876;

    // 0x141b900e0: mov qword ptr [rbp - 0x218], rdx
    *(uint8_t*)0x7fff001fec1f = t561;
    *(uint8_t*)0x7fff001fec1e = t562;
    *(uint8_t*)0x7fff001fec1d = t563;
    *(uint8_t*)0x7fff001fec1c = t564;
    *(uint8_t*)0x7fff001fec1b = t565;
    *(uint8_t*)0x7fff001fec1a = t566;
    *(uint8_t*)0x7fff001fec19 = t567;
    *(uint64_t*)0x7fff001fec18 = v3925;

    // 0x141b90117: mov qword ptr [rbp - 0x3f0], rcx
    *(uint8_t*)0x7fff001fea47 = t568;
    *(uint8_t*)0x7fff001fea46 = t569;
    *(uint8_t*)0x7fff001fea45 = t570;
    *(uint8_t*)0x7fff001fea44 = t571;
    *(uint8_t*)0x7fff001fea43 = t572;
    *(uint8_t*)0x7fff001fea42 = t573;
    *(uint8_t*)0x7fff001fea41 = t574;
    *(uint64_t*)0x7fff001fea40 = v4113;

    // 0x141b9015d: mov qword ptr [rbp - 0x3e8], rcx
    *(uint8_t*)0x7fff001fea4f = t575;
    *(uint8_t*)0x7fff001fea4e = t576;
    *(uint8_t*)0x7fff001fea4d = t577;
    *(uint8_t*)0x7fff001fea4c = t578;
    *(uint8_t*)0x7fff001fea4b = t579;
    *(uint8_t*)0x7fff001fea4a = t580;
    *(uint8_t*)0x7fff001fea49 = t581;
    *(uint64_t*)0x7fff001fea48 = v4193;

    // 0x141b9016c: and eax, ebx
    *(bytes<0>*)<sym> = t582;

    // 0x141b9016e: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t583;
    *(uint8_t*)0x7fff001fec9e = t584;
    *(uint8_t*)0x7fff001fec9d = t585;
    *(uint8_t*)0x7fff001fec9c = t586;
    *(uint8_t*)0x7fff001fec9b = t587;
    *(uint8_t*)0x7fff001fec9a = t588;
    *(uint8_t*)0x7fff001fec99 = t589;
    *(uint64_t*)0x7fff001fec98 = v4216;

    // 0x141b90187: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = t590;
    *(uint8_t*)0x7fff001febf6 = t591;
    *(uint8_t*)0x7fff001febf5 = t592;
    *(uint8_t*)0x7fff001febf4 = t593;
    *(uint8_t*)0x7fff001febf3 = t594;
    *(uint8_t*)0x7fff001febf2 = t595;
    *(uint8_t*)0x7fff001febf1 = t596;
    *(uint64_t*)0x7fff001febf0 = v4246;

    // 0x141b901ac: movzx edi, word ptr [rcx + rdi]
    *(bytes<0>*)<sym> = t553;
    *(bytes<0>*)<sym> = t597;

    // 0x141b901c8: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t598;
    *(uint8_t*)0x7fff001fee2e = t599;
    *(uint8_t*)0x7fff001fee2d = t600;
    *(uint8_t*)0x7fff001fee2c = t601;
    *(uint8_t*)0x7fff001fee2b = t602;
    *(uint8_t*)0x7fff001fee2a = t603;
    *(uint8_t*)0x7fff001fee29 = t604;
    *(uint64_t*)0x7fff001fee28 = v4324;

    // 0x141b9023a: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v4432;

    // 0x141b90297: mov qword ptr [rbp - 0x460], r12
    *(uint8_t*)0x7fff001fe9d7 = 0x0;
    *(uint8_t*)0x7fff001fe9d6 = 0x0;
    *(uint8_t*)0x7fff001fe9d5 = 0x7f;
    *(uint8_t*)0x7fff001fe9d4 = 0xff;
    *(uint8_t*)0x7fff001fe9d3 = 0x0;
    *(uint8_t*)0x7fff001fe9d2 = 0x1f;
    *(uint8_t*)0x7fff001fe9d1 = 0xee;
    *(uint64_t*)0x7fff001fe9d0 = v2673;

    // 0x141b902b6: mov qword ptr [rbp - 0x190], r13
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v2875;

    // 0x141b902c9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4604;

    // 0x141b902e2: mov qword ptr [rbp - 0x1e0], rcx
    *(uint64_t*)0x7fff001fec50 = v4642;

    // 0x141b902f3: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t605;
    *(uint8_t*)0x7fff001fed26 = t606;
    *(uint8_t*)0x7fff001fed25 = t607;
    *(uint8_t*)0x7fff001fed24 = t608;
    *(uint8_t*)0x7fff001fed23 = t609;
    *(uint8_t*)0x7fff001fed22 = t610;
    *(uint8_t*)0x7fff001fed21 = t495;
    *(uint64_t*)0x7fff001fed20 = v4308;

    // 0x141b9031c: mov qword ptr [rbp - 0x238], rdx
    *(uint8_t*)0x7fff001febff = t611;
    *(uint8_t*)0x7fff001febfe = t612;
    *(uint8_t*)0x7fff001febfd = t613;
    *(uint8_t*)0x7fff001febfc = t614;
    *(uint8_t*)0x7fff001febfb = t615;
    *(uint8_t*)0x7fff001febfa = t616;
    *(uint8_t*)0x7fff001febf9 = t617;
    *(uint64_t*)0x7fff001febf8 = v4570;

    // 0x141b90338: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v4751;

    // 0x141b9037c: cmp r15, rcx
    *(bytes<0>*)<sym> = t618;

    // 0x141b903a0: mov qword ptr [rbp - 0x1d8], rax
    *(uint64_t*)0x7fff001fec58 = v4870;

    // 0x141b903af: and ecx, ebx
    *(bytes<0>*)<sym> = t619;

    // 0x141b903b1: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = t620;
    *(uint8_t*)0x7fff001febe6 = t621;
    *(uint8_t*)0x7fff001febe5 = t622;
    *(uint8_t*)0x7fff001febe4 = t623;
    *(uint8_t*)0x7fff001febe3 = t624;
    *(uint8_t*)0x7fff001febe2 = t625;
    *(uint8_t*)0x7fff001febe1 = t626;
    *(uint64_t*)0x7fff001febe0 = v4888;

    // 0x141b903c6: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t627;
    *(uint8_t*)0x7fff001fedae = t628;
    *(uint8_t*)0x7fff001fedad = t629;
    *(uint8_t*)0x7fff001fedac = t630;
    *(uint8_t*)0x7fff001fedab = t631;
    *(uint8_t*)0x7fff001fedaa = t632;
    *(uint8_t*)0x7fff001feda9 = t633;
    *(uint64_t*)0x7fff001feda8 = v4915;

    // 0x141b903da: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x31;
    *(uint8_t*)0x7fff001fec36 = 0xb8;
    *(uint8_t*)0x7fff001fec35 = 0x3e;
    *(uint8_t*)0x7fff001fec34 = 0x69;
    *(uint8_t*)0x7fff001fec33 = 0x47;
    *(uint8_t*)0x7fff001fec32 = 0x48;
    *(uint8_t*)0x7fff001fec31 = 0x14;
    *(uint64_t*)0x7fff001fec30 = v4932;

    // 0x141b903f5: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0xff;
    *(uint8_t*)0x7fff001fec3e = 0xff;
    *(uint8_t*)0x7fff001fec3d = 0xff;
    *(uint8_t*)0x7fff001fec3c = 0xff;
    *(uint8_t*)0x7fff001fec3b = 0xff;
    *(uint8_t*)0x7fff001fec3a = 0xff;
    *(uint8_t*)0x7fff001fec39 = 0xf9;
    *(uint64_t*)0x7fff001fec38 = v4962;

    // 0x141b9040d: mov qword ptr [rbp - 0x458], rdi
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x0;
    *(uint8_t*)0x7fff001fe9da = 0x0;
    *(uint8_t*)0x7fff001fe9d9 = 0x0;
    *(uint64_t*)0x7fff001fe9d8 = v4987;

    // 0x141b9041e: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v5009;

    // 0x141b90431: mov dword ptr [rbp - 0x28c], eax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint32_t*)0x7fff001feba4 = 0x0;

    // 0x141b90440: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5061;

    // 0x141b9045b: mov qword ptr [rbp - 0x440], rcx
    *(uint8_t*)0x7fff001fe9f7 = 0x0;
    *(uint8_t*)0x7fff001fe9f6 = 0x0;
    *(uint8_t*)0x7fff001fe9f5 = 0x0;
    *(uint8_t*)0x7fff001fe9f4 = 0x0;
    *(uint8_t*)0x7fff001fe9f3 = 0x0;
    *(uint8_t*)0x7fff001fe9f2 = 0x0;
    *(uint8_t*)0x7fff001fe9f1 = 0x0;
    *(uint64_t*)0x7fff001fe9f0 = v5099;

    // 0x141b9047a: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5144;

    // 0x141b9048f: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5178;

    // 0x141b904b1: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5221;

    // 0x141b90541: mov qword ptr [rbp - 0x3c0], rax
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v5389;

    // 0x141b90552: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5409;

    // 0x141b90564: mov qword ptr [rbp - 0x448], rdx
    *(uint8_t*)0x7fff001fe9ef = 0x0;
    *(uint8_t*)0x7fff001fe9ee = 0x0;
    *(uint8_t*)0x7fff001fe9ed = 0x0;
    *(uint8_t*)0x7fff001fe9ec = 0x0;
    *(uint8_t*)0x7fff001fe9eb = 0x0;
    *(uint8_t*)0x7fff001fe9ea = 0x0;
    *(uint8_t*)0x7fff001fe9e9 = 0x0;
    *(uint64_t*)0x7fff001fe9e8 = v5433;

    // 0x141b9057e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90587: mov dword ptr [rbp - 0x2b0], edx
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint8_t*)0x7fff001feb80 = 0x1;
    *(uint32_t*)0x7fff001feb80 = 0x1;

    // 0x141b90597: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v5291;

    // 0x141b905c7: mov qword ptr [rbp - 0x208], r13
    *(uint64_t*)0x7fff001fec28 = v5451;

    // 0x141b905db: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b905e2: mov byte ptr [rbp - 0x27], r8b
    *(uint8_t*)0x7fff001fee09 = 0x1;

    // 0x141b90621: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90629: mov dword ptr [rbp - 0x2ac], ecx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x1;
    *(uint32_t*)0x7fff001feb84 = 0x1;

    // 0x141b90636: mov qword ptr [rbp - 0x450], rcx
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x0;
    *(uint8_t*)0x7fff001fe9e3 = 0x0;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x0;
    *(uint64_t*)0x7fff001fe9e0 = v5678;

    // 0x141b90640: mov qword ptr [rbp - 0x3c8], r12
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v5007;

    // 0x141b9064b: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5709;

    // 0x141b90660: mov dword ptr [rbp - 0x288], eax
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint8_t*)0x7fff001feba8 = 0x0;
    *(uint32_t*)0x7fff001feba8 = 0x0;

    // 0x141b9067a: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5095;

    // 0x141b90683: mov qword ptr [rbp - 0x438], rax
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x0;
    *(uint8_t*)0x7fff001fe9fc = 0x0;
    *(uint8_t*)0x7fff001fe9fb = 0x0;
    *(uint8_t*)0x7fff001fe9fa = 0x0;
    *(uint8_t*)0x7fff001fe9f9 = 0x0;
    *(uint64_t*)0x7fff001fe9f8 = v5799;

    // 0x141b906c4: mov qword ptr [rbp - 0x3d8], rcx
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v5876;

    // 0x141b906e1: mov qword ptr [rbp - 0x3a8], r11
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v5927;

    // 0x141b90707: mov byte ptr [rbp - 0x26], al
    *(uint8_t*)0x7fff001fee0a = 0x2;

    // 0x141b9070a: cmp bl, al
    *(bytes<0>*)<sym> = 0xfe;

    // 0x141b90710: test r14b, 7
    *(bytes<0>*)<sym> = 0x2;

    // 0x141b90724: mov qword ptr [rbp - 0x300], r9
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v6045;

    // 0x141b90752: cmp sil, dl
    *(bytes<0>*)<sym> = 0xfa;

    // 0x141b90758: test al, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x141b90764: test cl, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x141b9077e: mov qword ptr [rbp - 0x2f8], rcx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v6196;

    // 0x141b907d3: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v5855;

    // 0x141b907dd: mov dword ptr [rbp - 0x160], ecx
    *(uint32_t*)0x7fff001fecd0 = 0x6e11;

    // 0x141b907e7: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v5846;

    // 0x141b907fb: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0xdc2;

    // 0x141b90804: mov qword ptr [rbp - 0x100], r10
    *(uint64_t*)0x7fff001fed30 = v6236;

    // 0x141b90823: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v6249;

    // 0x141b9082f: mov qword ptr [rbp - 0x1a8], rax
    *(uint64_t*)0x7fff001fec88 = v6435;

    // 0x141b90836: cmp r14b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b9083d: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90855: mov qword ptr [rbp - 0x398], rsi
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v6498;

    // 0x141b9087f: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x1b8;

    // 0x141b90892: mov dword ptr [rbp - 0x158], eax
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x141b9089d: cmp r10b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b908a4: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b908b2: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b908cf: mov qword ptr [rbp - 0x390], rax
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v6685;

    // 0x141b90907: mov qword ptr [rbp - 0x3d0], r9
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v6749;

    // 0x141b90942: mov byte ptr [rbp - 0x25], al
    *(uint8_t*)0x7fff001fee0b = 0x6;

    // 0x141b90945: cmp r15b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b9094c: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90962: mov qword ptr [rbp - 0x2f0], r12
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v6889;

    // 0x141b9098f: cmp r14b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90996: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b909a1: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b909c0: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v7038;

    // 0x141b909eb: mov qword ptr [rbp - 0x3b8], r9
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v7084;

    // 0x141b90a12: mov byte ptr [rbp - 0x24], al
    *(uint8_t*)0x7fff001fee0c = 0x1;

    // 0x141b90a15: cmp r8b, al
    *(bytes<0>*)<sym> = 0xff;

    // 0x141b90a1c: test r8b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90a35: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v7197;

    // 0x141b90a60: test al, 7
    *(bytes<0>*)<sym> = 0x2;

    // 0x141b90a68: cmp r11b, r8b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x141b90a70: test r11b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90a8b: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v7347;

    // 0x141b90b19: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xd452140ed455d317;

    // 0x141b90b21: mov dword ptr [rbp - 0x2a8], ecx
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint8_t*)0x7fff001feb88 = 0x0;
    *(uint32_t*)0x7fff001feb88 = 0x0;

    // 0x141b90b34: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v7442;

    // 0x141b90b60: mov qword ptr [rbp - 0x1a0], r8
    *(uint64_t*)0x7fff001fec90 = v7498;

    // 0x141b90b73: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x1df20981dc27d82b;

    // 0x141b90b7b: mov dword ptr [rbp - 0x2a4], ecx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint32_t*)0x7fff001feb8c = 0x0;

    // 0x141b90bba: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x6f52a2c2870deeaf;

    // 0x141b90bc5: mov dword ptr [rbp - 0x2a0], eax
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint8_t*)0x7fff001feb90 = 0x0;
    *(uint32_t*)0x7fff001feb90 = 0x0;

    // 0x141b90bef: mov dword ptr [rbp - 0x278], edx
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x5b;
    *(uint8_t*)0x7fff001febb8 = 0xba;
    *(uint32_t*)0x7fff001febb8 = 0x5bba;

    // 0x141b90c0d: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90c18: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90c27: mov qword ptr [rbp - 0x380], r8
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0xb;
    *(uint64_t*)0x7fff001feab0 = v7871;

    // 0x141b90c4d: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90c5f: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90c6a: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90c7e: mov byte ptr [rbp - 0x19], dl
    *(uint8_t*)0x7fff001fee17 = 0x6e;

    // 0x141b90cb3: mov qword ptr [rbp - 0x3b0], rcx
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x92;
    *(uint64_t*)0x7fff001fea80 = v8100;

    // 0x141b90ccc: mov dword ptr [rbp - 0x29c], esi
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x2;
    *(uint32_t*)0x7fff001feb94 = 0x2;

    // 0x141b90cd2: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90cd9: test dil, dil
    *(bytes<0>*)<sym> = 0x2;

    // 0x141b90ce0: mov qword ptr [rbp - 0x428], r8
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x0;
    *(uint8_t*)0x7fff001fea0c = 0x0;
    *(uint8_t*)0x7fff001fea0b = 0x0;
    *(uint8_t*)0x7fff001fea0a = 0x0;
    *(uint8_t*)0x7fff001fea09 = 0x0;
    *(uint64_t*)0x7fff001fea08 = v8169;

    // 0x141b90cf7: mov dword ptr [rbp - 0x298], r10d
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint8_t*)0x7fff001feb98 = 0x32;
    *(uint32_t*)0x7fff001feb98 = 0x32;

    // 0x141b90d05: mov dword ptr [rbp - 0x284], r10d
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x1;
    *(uint8_t*)0x7fff001febad = 0x90;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint32_t*)0x7fff001febac = 0x19000;

    // 0x141b90d29: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90d39: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90d40: test cl, cl
    *(bytes<0>*)<sym> = 0x2;

    // 0x141b90d57: mov dword ptr [rbp - 0x290], ecx
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint8_t*)0x7fff001feba0 = 0xe6;
    *(uint32_t*)0x7fff001feba0 = 0xe6;

    // 0x141b90d60: mov dword ptr [rbp - 0x280], ecx
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x39;
    *(uint8_t*)0x7fff001febb1 = 0x80;
    *(uint8_t*)0x7fff001febb0 = 0x0;
    *(uint32_t*)0x7fff001febb0 = 0x398000;

    // 0x141b90d97: mov dword ptr [rbp - 0x27c], ecx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x69;
    *(uint32_t*)0x7fff001febb4 = 0x69;

    // 0x141b90db2: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v8488;

    // 0x141b90dc0: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0xfa;
    *(uint64_t*)0x7fff001fec10 = v8508;

    // 0x141b90dd8: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v8545;

    // 0x141b90df0: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v8576;

    // 0x141b90dfe: test sil, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x141b90e09: mov byte ptr [rbp - 0x22], bl
    *(uint8_t*)0x7fff001fee0e = 0x1;

    // 0x141b90e0c: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90e20: mov dword ptr [rbp - 0x108], esi
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0xed;
    *(uint32_t*)0x7fff001fed28 = 0xed;

    // 0x141b90e40: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v8702;

    // 0x141b90e52: mov qword ptr [rbp - 0x228], r12
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint64_t*)0x7fff001fec08 = v8729;

    // 0x141b90e66: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90e6d: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90e78: test al, al
    *(bytes<0>*)<sym> = 0x5;

    // 0x141b90e8f: mov dword ptr [rbp - 0xbc], eax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1d;
    *(uint32_t*)0x7fff001fed74 = 0x1d;

    // 0x141b90edb: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90ee4: mov dword ptr [rbp - 0x274], esi
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x7;
    *(uint32_t*)0x7fff001febbc = 0x7;

    // 0x141b90eea: cmp bl, sil
    *(bytes<0>*)<sym> = 0xf9;

    // 0x141b90efe: mov dword ptr [rbp - 0x270], edi
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint8_t*)0x7fff001febc0 = 0xf9;
    *(uint32_t*)0x7fff001febc0 = 0xf9;

    // 0x141b90f2a: test dl, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x141b90f32: cmp al, sil
    *(bytes<0>*)<sym> = 0xff;

    // 0x141b90f3a: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90f51: mov dword ptr [rbp - 0x26c], eax
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0xbf;
    *(uint32_t*)0x7fff001febc4 = 0xbf;

    // 0x141b90f9a: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90fa5: mov qword ptr [rbp - 0x368], r8
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v9323;

    // 0x141b90fac: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90fbc: mov qword ptr [rbp - 0x358], rdi
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v9375;

    // 0x141b90fe9: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b90ffb: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91004: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b9101a: mov qword ptr [rbp - 0x350], rax
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v9536;

    // 0x141b91049: mov qword ptr [rbp - 0x340], rcx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v9586;

    // 0x141b91079: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v9649;

    // 0x141b9109d: test cl, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x141b910a7: mov byte ptr [rbp - 0x1f], r8b
    *(uint8_t*)0x7fff001fee11 = 0x6;

    // 0x141b910ab: cmp dil, r8b
    *(bytes<0>*)<sym> = 0xfa;

    // 0x141b910c1: mov qword ptr [rbp - 0x2c0], r9
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v9770;

    // 0x141b910f8: mov dword ptr [rbp - 0x68], edx
    *(uint8_t*)0x7fff001fedcb = 0x1;
    *(uint8_t*)0x7fff001fedca = 0xb8;
    *(uint8_t*)0x7fff001fedc9 = 0x44;
    *(uint32_t*)0x7fff001fedc8 = 0x1b8445e;

    // 0x141b91102: cmp bl, sil
    *(bytes<0>*)<sym> = 0xfb;

    // 0x141b91108: test r8b, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x141b91116: test al, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x141b9112f: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v9953;

    // 0x141b91169: mov qword ptr [rbp - 0x370], rsi
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v10019;

    // 0x141b911a1: mov byte ptr [rbp - 0x20], r8b
    *(uint8_t*)0x7fff001fee10 = 0x4;

    // 0x141b911a5: cmp cl, r8b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x141b911ab: test dil, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x141b911c2: mov qword ptr [rbp - 0x2d0], r9
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v10157;

    // 0x141b911f0: test sil, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x141b91202: cmp bl, al
    *(bytes<0>*)<sym> = 0xfc;

    // 0x141b91207: test dil, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x141b9121e: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v10308;

    // 0x141b91255: mov qword ptr [rbp - 0x378], rcx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v10372;

    // 0x141b91289: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v10441;

    // 0x141b9129a: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v10468;

    // 0x141b912b3: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v10505;

    // 0x141b912c7: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v10534;

    // 0x141b912ce: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b912da: mov byte ptr [rbp - 0x21], r8b
    *(uint8_t*)0x7fff001fee0f = 0x0;

    // 0x141b912de: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b912f4: mov qword ptr [rbp - 0x2e0], r10
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v10608;

    // 0x141b9131e: mov qword ptr [rbp - 0xf8], r9
    *(uint64_t*)0x7fff001fed38 = v10668;

    // 0x141b91333: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v10697;

    // 0x141b9133a: cmp dil, al
    *(bytes<0>*)<sym> = 0xff;

    // 0x141b91340: test r8b, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x141b9134e: test cl, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x141b91370: mov qword ptr [rbp - 0x2d8], rax
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v10801;

    // 0x141b91398: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v10830;

    // 0x141b913be: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v10895;

    // 0x141b913fb: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xca583329ecc05cbe;

    // 0x141b91406: mov dword ptr [rbp - 0x294], eax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint32_t*)0x7fff001feb9c = 0x0;

    // 0x141b91420: mov byte ptr [rbp - 0x1b], dil
    *(uint8_t*)0x7fff001fee15 = 0x45;

    // 0x141b91432: test cl, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x141b9143d: cmp al, dil
    *(bytes<0>*)<sym> = 0xfb;

    // 0x141b91454: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11094;

    // 0x141b9146c: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b9147c: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91482: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91497: mov byte ptr [rbp - 0x1a], bl
    *(uint8_t*)0x7fff001fee16 = 0xa1;

    // 0x141b914c8: mov qword ptr [rbp - 0x3e0], rax
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v11304;

    // 0x141b914e8: mov dword ptr [rbp - 0x268], esi
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint8_t*)0x7fff001febc8 = 0x3;
    *(uint32_t*)0x7fff001febc8 = 0x3;

    // 0x141b914ee: cmp dl, sil
    *(bytes<0>*)<sym> = 0xfd;

    // 0x141b914f4: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91507: mov dword ptr [rbp - 0x264], edi
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0xb;
    *(uint32_t*)0x7fff001febcc = 0xb;

    // 0x141b9152e: test cl, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x141b91536: cmp al, sil
    *(bytes<0>*)<sym> = 0xfd;

    // 0x141b9153e: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91555: mov dword ptr [rbp - 0x260], eax
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint8_t*)0x7fff001febd0 = 0x1;
    *(uint32_t*)0x7fff001febd0 = 0x1;

    // 0x141b91588: mov qword ptr [rbp - 0x338], rdx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v11625;

    // 0x141b915a6: mov dword ptr [rbp - 0x1c8], edx
    *(uint32_t*)0x7fff001fec68 = 0x6e1117;

    // 0x141b915b4: mov dword ptr [rbp - 0x64], edx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x141b915dc: mov byte ptr [rbp - 0x1d], sil
    *(uint8_t*)0x7fff001fee13 = 0x6;

    // 0x141b915e0: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b915e7: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91603: mov dword ptr [rbp - 0x40], eax
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = 0x9b;
    *(uint32_t*)0x7fff001fedf0 = 0x9b;

    // 0x141b91615: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v11867;

    // 0x141b91623: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v11894;

    // 0x141b91630: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91636: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91644: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91664: mov dword ptr [rbp - 0x3c], eax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x13;
    *(uint32_t*)0x7fff001fedf4 = 0x13;

    // 0x141b91685: mov qword ptr [rbp - 0x3a0], rdx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v12051;

    // 0x141b916af: mov byte ptr [rbp - 0x68], dl
    *(uint8_t*)0x7fff001fedc8 = 0x2;

    // 0x141b916b2: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b916b7: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b916dc: mov dword ptr [rbp - 0x2c], esi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1f;
    *(uint32_t*)0x7fff001fee04 = 0x1f;

    // 0x141b916ef: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b916f5: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b916ff: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91729: mov dword ptr [rbp - 0x140], eax
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x3;

    // 0x141b91754: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v12368;

    // 0x141b9177d: mov byte ptr [rbp - 0x1e], bl
    *(uint8_t*)0x7fff001fee12 = 0x5;

    // 0x141b91780: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91785: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b917a7: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v12506;

    // 0x141b917c8: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b917da: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b917df: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91804: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v12657;

    // 0x141b9182f: mov qword ptr [rbp - 0x330], rcx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v12714;

    // 0x141b91867: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91875: mov byte ptr [rbp - 0x1c], dil
    *(uint8_t*)0x7fff001fee14 = 0x5;

    // 0x141b91879: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91897: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v12863;

    // 0x141b918b5: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b918bf: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b918ca: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b918e3: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v13013;

    // 0x141b91913: mov qword ptr [rbp - 0x360], rcx
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v13061;

    // 0x141b91934: test al, al
    *(bytes<0>*)<sym> = 0x1;

    // 0x141b91940: mov byte ptr [rbp - 0x64], cl
    *(uint8_t*)0x7fff001fedcc = 0x1;

    // 0x141b91943: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91968: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v13191;

    // 0x141b91979: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b9198c: cmp r11b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91994: test r11b, r11b
    *(bytes<0>*)<sym> = 0x5;

    // 0x141b919ac: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v13330;

    // 0x141b919e1: mov qword ptr [rbp - 0x388], rcx
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v13378;

    // 0x141b91a0e: cmp cl, al
    *(bytes<0>*)<sym> = 0xfa;

    // 0x141b91a16: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91a44: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v13508;

    // 0x141b91a5c: cmp dil, dl
    *(bytes<0>*)<sym> = 0xff;

    // 0x141b91a68: test sil, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x141b91a73: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b91a91: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v13649;

    // 0x141b91b0a: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v13783;

    // 0x141b91b1a: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x5a9c2e6ed93dfd8d;

    // 0x141b91b20: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v13824;

    // 0x141b91b6d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x730e475638ec6b14;

    // 0x141b91b76: mov dword ptr [rbp - 0x228], ecx
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint32_t*)0x7fff001fec08 = 0x0;

    // 0x141b91bb7: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5d908a063751376d;

    // 0x141b91bbd: mov dword ptr [rbp - 0x130], ecx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x141b91bfe: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf2d7710ad44d6fd7;

    // 0x141b91c04: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x141b91c42: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x7370decbfbe0871a;

    // 0x141b91c4a: mov dword ptr [rbp - 0x230], ecx
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x141b91d09: mov dword ptr [rbp - 0x25c], eax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint32_t*)0x7fff001febd4 = 0x0;

    // 0x141b91d5f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t634;
    *(uint8_t*)0x7fff001fed86 = t635;
    *(uint8_t*)0x7fff001fed85 = t636;
    *(uint8_t*)0x7fff001fed84 = t637;
    *(uint8_t*)0x7fff001fed83 = t638;
    *(uint8_t*)0x7fff001fed82 = t639;
    *(uint8_t*)0x7fff001fed81 = t640;
    *(uint64_t*)0x7fff001fed80 = v14459;

    // 0x141b91daf: mov qword ptr [rbp - 0x1c8], r8
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x1;
    *(uint8_t*)0x7fff001fec6b = 0x40;
    *(uint8_t*)0x7fff001fec6a = 0x1b;
    *(uint8_t*)0x7fff001fec69 = 0x8;
    *(uint64_t*)0x7fff001fec68 = v14538;

    // 0x141b91dce: mov qword ptr [rbp - 0x238], rdi
    *(uint8_t*)0x7fff001febff = t641;
    *(uint8_t*)0x7fff001febfe = t642;
    *(uint8_t*)0x7fff001febfd = t643;
    *(uint8_t*)0x7fff001febfc = t644;
    *(uint8_t*)0x7fff001febfb = t645;
    *(uint8_t*)0x7fff001febfa = t646;
    *(uint8_t*)0x7fff001febf9 = t647;
    *(uint64_t*)0x7fff001febf8 = v14570;

    // 0x141b91e0a: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = t648;
    *(uint8_t*)0x7fff001feb16 = t649;
    *(uint8_t*)0x7fff001feb15 = t650;
    *(uint8_t*)0x7fff001feb14 = t651;
    *(uint8_t*)0x7fff001feb13 = t652;
    *(uint8_t*)0x7fff001feb12 = t653;
    *(uint8_t*)0x7fff001feb11 = t654;
    *(uint64_t*)0x7fff001feb10 = v14623;

    // 0x141b91e25: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t655;
    *(uint8_t*)0x7fff001fedae = t656;
    *(uint8_t*)0x7fff001fedad = t657;
    *(uint8_t*)0x7fff001fedac = t658;
    *(uint8_t*)0x7fff001fedab = t659;
    *(uint8_t*)0x7fff001fedaa = t660;
    *(uint8_t*)0x7fff001feda9 = t661;
    *(uint64_t*)0x7fff001feda8 = v14610;

    // 0x141b91e39: mov qword ptr [rbp - 0x328], rax
    *(uint8_t*)0x7fff001feb0f = t662;
    *(uint8_t*)0x7fff001feb0e = t663;
    *(uint8_t*)0x7fff001feb0d = t664;
    *(uint8_t*)0x7fff001feb0c = t665;
    *(uint8_t*)0x7fff001feb0b = t666;
    *(uint8_t*)0x7fff001feb0a = t667;
    *(uint8_t*)0x7fff001feb09 = t668;
    *(uint64_t*)0x7fff001feb08 = v14676;

    // 0x141b91e55: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t669;
    *(uint8_t*)0x7fff001fee26 = t670;
    *(uint8_t*)0x7fff001fee25 = t671;
    *(uint8_t*)0x7fff001fee24 = t672;
    *(uint8_t*)0x7fff001fee23 = t673;
    *(uint8_t*)0x7fff001fee22 = t674;
    *(uint8_t*)0x7fff001fee21 = t675;
    *(uint64_t*)0x7fff001fee20 = v14704;

    // 0x141b91e61: mov dword ptr [rbp - 0x58], edx
    *(uint32_t*)0x7fff001fedd8 = t676;

    // 0x141b91ea6: mov qword ptr [rbp - 0x318], rcx
    *(uint8_t*)0x7fff001feb1f = t677;
    *(uint8_t*)0x7fff001feb1e = t678;
    *(uint8_t*)0x7fff001feb1d = t679;
    *(uint8_t*)0x7fff001feb1c = t680;
    *(uint8_t*)0x7fff001feb1b = t681;
    *(uint8_t*)0x7fff001feb1a = t682;
    *(uint8_t*)0x7fff001feb19 = t683;
    *(uint64_t*)0x7fff001feb18 = v14811;

    // 0x141b91f7c: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v15038;

    // 0x141b91f83: and edx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t684;

    // 0x141b91f86: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t685;
    *(uint8_t*)0x7fff001fedde = t686;
    *(uint8_t*)0x7fff001feddd = t687;
    *(uint8_t*)0x7fff001feddc = t688;
    *(uint8_t*)0x7fff001feddb = t689;
    *(uint8_t*)0x7fff001fedda = t690;
    *(uint8_t*)0x7fff001fedd9 = t691;
    *(uint64_t*)0x7fff001fedd8 = v15052;

    // 0x141b91fce: mov qword ptr [rbp - 0x218], r14
    *(uint8_t*)0x7fff001fec1f = t692;
    *(uint8_t*)0x7fff001fec1e = t693;
    *(uint8_t*)0x7fff001fec1d = t694;
    *(uint8_t*)0x7fff001fec1c = t695;
    *(uint8_t*)0x7fff001fec1b = t696;
    *(uint8_t*)0x7fff001fec1a = t697;
    *(uint8_t*)0x7fff001fec19 = t698;
    *(uint64_t*)0x7fff001fec18 = v15123;

    // 0x141b92004: mov qword ptr [rbp - 0x210], r10
    *(uint8_t*)0x7fff001fec27 = t699;
    *(uint8_t*)0x7fff001fec26 = t700;
    *(uint8_t*)0x7fff001fec25 = t701;
    *(uint8_t*)0x7fff001fec24 = t702;
    *(uint8_t*)0x7fff001fec23 = t703;
    *(uint8_t*)0x7fff001fec22 = t704;
    *(uint8_t*)0x7fff001fec21 = t705;
    *(uint64_t*)0x7fff001fec20 = v15184;

    // 0x141b92071: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xde797a1e7eb8f9d;

    // 0x141b920bf: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xad4ee58f02144380;

    // 0x141b92106: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xca11b085d6117583;

    // 0x141b9214e: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v15508;

    // 0x141b92175: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v15557;

    // 0x141b9219c: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v15606;

    // 0x141b921ba: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v15660;

    // 0x141b921f4: shr r10d, cl
    *(bytes<0>*)<sym> = t706;

    // 0x141b92237: mov qword ptr [rbp - 0x208], r8
    *(uint8_t*)0x7fff001fec2f = 0xba;
    *(uint8_t*)0x7fff001fec2e = 0xaa;
    *(uint8_t*)0x7fff001fec2d = 0x80;
    *(uint8_t*)0x7fff001fec2c = 0x3a;
    *(uint8_t*)0x7fff001fec2b = 0xc3;
    *(uint8_t*)0x7fff001fec2a = 0x35;
    *(uint8_t*)0x7fff001fec29 = 0x2;
    *(uint64_t*)0x7fff001fec28 = v15799;

    // 0x141b9229d: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x63;
    *(uint8_t*)0x7fff001fed6e = 0x3f;
    *(uint8_t*)0x7fff001fed6d = 0x7a;
    *(uint8_t*)0x7fff001fed6c = 0x33;
    *(uint8_t*)0x7fff001fed6b = 0x42;
    *(uint8_t*)0x7fff001fed6a = 0x43;
    *(uint8_t*)0x7fff001fed69 = 0x7f;
    *(uint64_t*)0x7fff001fed68 = v15912;

    // 0x141b922ab: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v15905;

    // 0x141b922f5: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v16019;

    // 0x141b922fc: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t707;
    *(uint8_t*)0x7fff001fedc6 = t708;
    *(uint8_t*)0x7fff001fedc5 = t709;
    *(uint8_t*)0x7fff001fedc4 = t710;
    *(uint8_t*)0x7fff001fedc3 = t711;
    *(uint8_t*)0x7fff001fedc2 = t712;
    *(uint8_t*)0x7fff001fedc1 = t713;
    *(uint64_t*)0x7fff001fedc0 = v16043;

    // 0x141b92319: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t714;
    *(uint8_t*)0x7fff001fedb6 = t715;
    *(uint8_t*)0x7fff001fedb5 = t716;
    *(uint8_t*)0x7fff001fedb4 = t717;
    *(uint8_t*)0x7fff001fedb3 = t718;
    *(uint8_t*)0x7fff001fedb2 = t719;
    *(uint8_t*)0x7fff001fedb1 = t720;
    *(uint64_t*)0x7fff001fedb0 = v16080;

    // 0x141b92390: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v16220;

    // 0x141b9239e: mov qword ptr [rbp - 0x1e0], r10
    *(uint8_t*)0x7fff001fec57 = t721;
    *(uint8_t*)0x7fff001fec56 = t722;
    *(uint8_t*)0x7fff001fec55 = t723;
    *(uint8_t*)0x7fff001fec54 = t724;
    *(uint8_t*)0x7fff001fec53 = t725;
    *(uint8_t*)0x7fff001fec52 = t726;
    *(uint8_t*)0x7fff001fec51 = t727;
    *(uint64_t*)0x7fff001fec50 = v16242;

    // 0x141b923b7: sub qword ptr [rbp - 0x188], r13
    *(uint8_t*)0x7fff001fecaf = t728;
    *(uint8_t*)0x7fff001fecae = t729;
    *(uint8_t*)0x7fff001fecad = t730;
    *(uint8_t*)0x7fff001fecac = t731;
    *(uint8_t*)0x7fff001fecab = t732;
    *(uint8_t*)0x7fff001fecaa = t733;
    *(uint8_t*)0x7fff001feca9 = t734;
    *(uint64_t*)0x7fff001feca8 = t303;

    // 0x141b9243f: and r14d, dword ptr [rbp - 0x250]
    *(bytes<0>*)<sym> = t735;

    // 0x141b9244a: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v16429;

    // 0x141b92457: mov qword ptr [rbp - 0x1e8], r14
    *(uint8_t*)0x7fff001fec4f = t736;
    *(uint8_t*)0x7fff001fec4e = t737;
    *(uint8_t*)0x7fff001fec4d = t738;
    *(uint8_t*)0x7fff001fec4c = t739;
    *(uint8_t*)0x7fff001fec4b = t740;
    *(uint8_t*)0x7fff001fec4a = t741;
    *(uint8_t*)0x7fff001fec49 = t742;
    *(uint64_t*)0x7fff001fec48 = v16422;

    // 0x141b92473: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = t743;
    *(uint8_t*)0x7fff001fec96 = t744;
    *(uint8_t*)0x7fff001fec95 = t745;
    *(uint8_t*)0x7fff001fec94 = t746;
    *(uint8_t*)0x7fff001fec93 = t747;
    *(uint8_t*)0x7fff001fec92 = t748;
    *(uint8_t*)0x7fff001fec91 = t749;
    *(uint64_t*)0x7fff001fec90 = v16456;

    // 0x141b9249e: mov qword ptr [rbp - 0x1d8], r11
    *(uint8_t*)0x7fff001fec5f = t750;
    *(uint8_t*)0x7fff001fec5e = t751;
    *(uint8_t*)0x7fff001fec5d = t752;
    *(uint8_t*)0x7fff001fec5c = t753;
    *(uint8_t*)0x7fff001fec5b = t754;
    *(uint8_t*)0x7fff001fec5a = t755;
    *(uint8_t*)0x7fff001fec59 = t756;
    *(uint64_t*)0x7fff001fec58 = v16554;

    // 0x141b9252d: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = t757;
    *(uint8_t*)0x7fff001fee2e = t758;
    *(uint8_t*)0x7fff001fee2d = t759;
    *(uint8_t*)0x7fff001fee2c = t760;
    *(uint8_t*)0x7fff001fee2b = t761;
    *(uint8_t*)0x7fff001fee2a = t762;
    *(uint8_t*)0x7fff001fee29 = t763;
    *(uint64_t*)0x7fff001fee28 = v16686;

    // 0x141b9253f: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t764;
    *(uint8_t*)0x7fff001fecae = t765;
    *(uint8_t*)0x7fff001fecad = t766;
    *(uint8_t*)0x7fff001fecac = t767;
    *(uint8_t*)0x7fff001fecab = t768;
    *(uint8_t*)0x7fff001fecaa = t769;
    *(uint8_t*)0x7fff001feca9 = t770;
    *(uint64_t*)0x7fff001feca8 = v16710;

    // 0x141b92546: sub qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t771;
    *(uint8_t*)0x7fff001feda6 = t772;
    *(uint8_t*)0x7fff001feda5 = t773;
    *(uint8_t*)0x7fff001feda4 = t774;
    *(uint8_t*)0x7fff001feda3 = t775;
    *(uint8_t*)0x7fff001feda2 = t776;
    *(uint8_t*)0x7fff001feda1 = t777;
    *(uint64_t*)0x7fff001feda0 = t312;

    // 0x141b92555: cmp r10, rcx
    *(bytes<0>*)<sym> = t778;

    // 0x141b92558: adc edi, edx
    *(bytes<0>*)<sym> = t779;

    // 0x141b92584: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v16826;

    // 0x141b92698: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v17154;

    // 0x141b926a6: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t780;
    *(uint8_t*)0x7fff001fed66 = t781;
    *(uint8_t*)0x7fff001fed65 = t782;
    *(uint8_t*)0x7fff001fed64 = t783;
    *(uint8_t*)0x7fff001fed63 = t784;
    *(uint8_t*)0x7fff001fed62 = t785;
    *(uint8_t*)0x7fff001fed61 = t786;
    *(uint64_t*)0x7fff001fed60 = v17176;

    // 0x141b926e7: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = t787;
    *(uint8_t*)0x7fff001fec66 = t788;
    *(uint8_t*)0x7fff001fec65 = t789;
    *(uint8_t*)0x7fff001fec64 = t790;
    *(uint8_t*)0x7fff001fec63 = t791;
    *(uint8_t*)0x7fff001fec62 = t792;
    *(uint8_t*)0x7fff001fec61 = t793;
    *(uint64_t*)0x7fff001fec60 = v17238;

    // 0x141b92797: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v17424;

    // 0x141b928e2: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v17822;

    // 0x141b92a2a: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v18242;

    // 0x141b93246: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x141b93abc: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v23203;

    // 0x141b93af5: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v23266;
```
