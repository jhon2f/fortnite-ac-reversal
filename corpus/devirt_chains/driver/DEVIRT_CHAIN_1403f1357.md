# Devirtualized pseudocode — chain driver_1403f1357

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f1357` |
| seed | `0x853c50f3ac396407` |
| insns_emulated | `4000` |
| expected_insns | `897` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa58138fe62a0a97a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2258 |
| raw mem_writes | 6481 |
| stmts after lifting | 6107 |
| constant-only writes before fold | 3534 |
| constant-only writes after fold  | 3534 |
| byte-stores coalesced | 411 |
| stmts killed by DCE | 2869 |
| CSE duplicate RHS avoided | 85 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.11 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x9ea5db0b580d91c2
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef38
   rip = 0xa58138fe62a0a97c
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = concat(extract<63:8>(v2403), 0x1)
    t3 = (v3252 - v3076)
    t4 = (v3265 - v3224)
    t5 = (v3281 + v3273)
    t6 = (v3224 + v3076)
    t7 = (v3337 - v3250)
    t8 = (v3349 + v3339)
    t9 = (v3364 + v3356)
   t10 = (v3380 + v3339)
   t11 = (v3387 - v3374)
   t12 = (v3403 + v3395)
   t13 = (v3413 + v3374)
   t14 = (v3417 + v2782)
   t15 = (v3425 + 0xffffffffffffffe0)
   t16 = -(v3417)
   t17 = (v3462 + v3339)
   t18 = (v3477 + v3469)
   t19 = (v3489 + v3339)
   t20 = (v3496 - v3504)
   t21 = (v3527 + v3519)
   t22 = (v3537 + v3504)
   t23 = (v3541 + v2782)
   t24 = (v3549 + 0xffffffffffffffe0)
   t25 = -(v3541)
   t26 = (v3867 ^ v3863)
   t27 = (v3869 * v3863)
   t28 = (v3880 >> 0x3c)
   t29 = (v3906 >> 0x12)
   t30 = zext<?>(v3917)
   t31 = (v3910 >> (zext<64>(extract<7:0>(v3882)) & 0x3f))
   t32 = (v3920 ^ v3876)
   t33 = (v3927 * v3863)
   t34 = (v3940 ^ v3938)
   t35 = (v3942 * v3938)
   t36 = (v3953 >> 0x3c)
   t37 = (v3962 >> 0x12)
   t38 = zext<?>(v3973)
   t39 = (v3966 >> (zext<64>(extract<7:0>(v3955)) & 0x3f))
   t40 = (v3976 ^ v3949)
   t41 = (v3983 * v3938)
   t42 = (v3934 ^ v3990)
   t43 = (v4001 + v3994)
   t44 = (v4013 ^ v4011)
   t45 = (v4015 * v4011)
   t46 = (v4026 >> 0x3c)
   t47 = (v4035 >> 0x12)
   t48 = zext<?>(v4046)
   t49 = (v4039 >> (zext<64>(extract<7:0>(v4028)) & 0x3f))
   t50 = (v4049 ^ v4022)
   t51 = (v4056 * v4011)
   t52 = (v4063 ^ v3990)
   t53 = (v4074 ^ v4067)
   t54 = (v4085 ^ v4083)
   t55 = (v4087 * v4083)
   t56 = (v4098 >> 0x3c)
   t57 = (v4118 >> 0x12)
   t58 = zext<?>(v4129)
   t59 = (v4122 >> (zext<64>(extract<7:0>(v4100)) & 0x3f))
   t60 = (v4132 ^ v4094)
   t61 = (v4139 * v4083)
   t62 = (v4146 ^ v3990)
   t63 = (v4157 ^ v4150)
   t64 = (v4159 | v4076)
   t65 = concat(0x0, ((v4193 == 1) ? 0x1 : 0x0))
   t66 = (v4199 ^ v4197)
   t67 = (v4201 * v4197)
   t68 = (v4212 >> 0x3c)
   t69 = (v4221 >> 0x12)
   t70 = zext<?>(v4232)
   t71 = (v4225 >> (zext<64>(extract<7:0>(v4214)) & 0x3f))
   t72 = (v4235 ^ v4208)
   t73 = (v4242 * v4197)
   t74 = (v4249 ^ v3990)
   t75 = concat(0x0, ((v4268 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v4274)
   t77 = (v4003 * v4282)
   t78 = (v4574 - v4533)
   t79 = (v4584 + v4533)
   t80 = (v4769 - v4776)
   t81 = (v4792 + v4784)
   t82 = (v4967 - v4806)
   t83 = (v5320 - v4806)
   t84 = (v5322 - v4990)
   t85 = (v5362 + v5341)
   t86 = (v5376 ^ v5372)
   t87 = (v5378 * v5372)
   t88 = (v5389 >> 0x3c)
   t89 = (v5417 >> 0x26)
   t90 = zext<?>(v5428)
   t91 = (v5421 >> (zext<64>(extract<7:0>(v5391)) & 0x3f))
   t92 = (v5431 ^ v5385)
   t93 = (v5447 ^ v5445)
   t94 = (v5451 * v5445)
   t95 = (v5462 >> 0x3c)
   t96 = (v5471 >> 0x26)
   t97 = zext<?>(v5482)
   t98 = (v5475 >> (zext<64>(extract<7:0>(v5464)) & 0x3f))
   t99 = (v5438 * v5372)
  t100 = (v5485 ^ v5458)
  t101 = (v5496 * v5445)
  t102 = (v5522 + v4806)
  t103 = (v5532 - v5524)
  t104 = (v5492 ^ v5503)
  t105 = concat(0x0, ((v5581 == 1) ? 0x1 : 0x0))
  t106 = (v5587 ^ v5585)
  t107 = (v5589 * v5585)
  t108 = (v5600 >> 0x3c)
  t109 = (v5609 >> 0x26)
  t110 = zext<?>(v5620)
  t111 = (v5613 >> (zext<64>(extract<7:0>(v5602)) & 0x3f))
  t112 = (v5623 ^ v5596)
  t113 = (v5637 * v5585)
  t114 = (v5644 ^ v5503)
  t115 = concat(0x0, ((v5670 == 1) ? 0x1 : 0x0))
  t116 = (v5676 ^ v5674)
  t117 = (v5680 * v5674)
  t118 = (v5691 >> 0x3c)
  t119 = (v5700 >> 0x26)
  t120 = zext<?>(v5711)
  t121 = (v5704 >> (zext<64>(extract<7:0>(v5693)) & 0x3f))
  t122 = (v5714 ^ v5687)
  t123 = (v5738 * v5674)
  t124 = (v5745 ^ v5503)
  t125 = concat(0x0, ((v5771 == 1) ? 0x1 : 0x0))
  t126 = (v5777 ^ v5775)
  t127 = (v5779 * v5775)
  t128 = (v5790 >> 0x3c)
  t129 = (v5799 >> 0x26)
  t130 = zext<?>(v5810)
  t131 = (v5803 >> (zext<64>(extract<7:0>(v5792)) & 0x3f))
  t132 = zext<?>(v5820)
  t133 = (v5813 ^ v5786)
  t134 = (v5835 * v5775)
  t135 = (v5842 ^ v5503)
  t136 = (v5853 - v4806)
  t137 = (v5855 - v4990)
  t138 = (v5887 + v5879)
  t139 = (v5524 + v2891)
  t140 = (v5913 + v5905)
  t141 = (v5950 - v5957)
  t142 = (v5967 + v5959)
  t143 = (v5957 + v5986)
  t144 = -(v5990)
  t145 = (v5986 + v6012)
  t146 = -(v6016)
  t147 = (v6049 - v6008)
  t148 = (v6051 - v6012)
  t149 = (v6012 + v6008)
  t150 = (v6105 - v6103)
  t151 = -(v6103)
  t152 = (v6121 - v6115)
  t153 = (v6137 + v6115)
  t154 = (v6149 * v6103)
  t155 = (v6141 + v6103)
  t156 = (v6151 - v6141)
  t157 = -(v6141)
  t158 = (v6232 - v3076)
  t159 = (v6234 + v6242)
  t160 = (v6244 - v6216)
  t161 = concat(extract<63:8>(v6103), 0x2c)
  t162 = zext<?>(v6256)
  t163 = concat(extract<63:8>(v6257), 0x2c)
  t164 = concat(extract<63:8>(v6095), 0x1)
  t165 = concat(extract<63:8>(v6095), 0x0)
  t166 = (v6366 * v6242)
  t167 = (v6368 + v6234)
  t168 = (v6372 - v6216)
  t169 = (v6216 + v3076)
  t170 = (v6380 - v6362)
  t171 = (v6388 + v6362)
  t172 = (v6412 + v6404)
  t173 = (v6538 * v6540)
  t174 = (v6602 * v6604)
  t175 = (v6782 + v5846)
  t176 = zext<?>(v6798)
  t177 = zext<?>(v6809)
  t178 = (v6790 >> 0x20)
  t179 = zext<?>(v6862)
  t180 = (v6904 * v6906)
  t181 = (v6912 * v6906)
  t182 = (v6918 + v6914)
  t183 = (v6914 - v6928)
  t184 = (v6940 + v6932)
  t185 = (v6962 + v6954)
  t186 = (v6954 - v6972)
  t187 = (v6984 + v6976)
  t188 = (v7006 + v6998)
  t189 = (v7028 + v7020)
  t190 = (v6908 + v3024)
  t191 = (v7042 + v6928)
  t192 = (v7058 + v6972)
  t193 = (v7098 + v7090)
  t194 = (v7100 + v5927)
  t195 = (v7324 << 0x7)
  t196 = (v7344 * v7342)
  t197 = (v7350 >> 0x20)
  t198 = (v7359 >> 0x3c)
  t199 = (v7352 >> (zext<64>(extract<7:0>(v7361)) & 0x3f))
  t200 = concat(extract<63:8>(v7400), 0x0)
  t201 = (v8299 - v8297)
  t202 = (v8311 + v8301)
  t203 = (v8326 + v8318)
  t204 = zext<?>(v8356)
  t205 = concat(extract<63:8>(v8357), 0x1)
  t206 = -(v8366)
  t207 = (v8381 - v8349)
  t208 = (v8410 + v8400)
  t209 = (v8434 + v8400)
  t210 = (v8464 * v8449)
  t211 = (v8441 + v8471)
  t212 = (v8475 - v8428)
  t213 = (v8491 + v8483)
  t214 = (v8349 + v8368)
  t215 = (v8501 + v8428)
  t216 = (v8531 + v8301)
  t217 = (v8546 + v8538)
  t218 = (v8558 + v8301)
  t219 = (v8565 - v8586)
  t220 = (v8598 + v8590)
  t221 = (v8471 - v8297)
  t222 = (v8635 + v8608)
  t223 = (v8642 - v8586)
  t224 = (v8586 + v8297)
  t225 = (v8658 + v8660)
  t226 = (v8650 - v8660)
  t227 = (v8691 + v8683)
  t228 = (v10587 ^ v10583)
  t229 = (v10589 * v10583)
  t230 = (v10600 >> 0x3c)
  t231 = (v10626 >> 0x20)
  t232 = zext<?>(v10637)
  t233 = (v10630 >> (zext<64>(extract<7:0>(v10602)) & 0x3f))
  t234 = (v10640 ^ v10596)
  t235 = (v10647 * v10583)
  t236 = (v10660 ^ v10658)
  t237 = (v10664 * v10658)
  t238 = (v10675 >> 0x3c)
  t239 = (v10684 >> 0x20)
  t240 = zext<?>(v10695)
  t241 = (v10688 >> (zext<64>(extract<7:0>(v10677)) & 0x3f))
  t242 = (v10698 ^ v10671)
  t243 = (v10705 * v10658)
  t244 = (v10712 ^ v10654)
  t245 = (v10723 ^ v10716)
  t246 = (v10734 ^ v10732)
  t247 = (v10736 * v10732)
  t248 = (v10747 >> 0x3c)
  t249 = (v10756 >> 0x20)
  t250 = zext<?>(v10767)
  t251 = (v10760 >> (zext<64>(extract<7:0>(v10749)) & 0x3f))
  t252 = (v10770 ^ v10743)
  t253 = (v10777 * v10732)
  t254 = (v10784 ^ v10654)
  t255 = (v10795 ^ v10788)
  t256 = (v10797 | v10725)
  t257 = concat(0x8faaf6c8e4f6a3, ((v10849 == 1) ? 0x1 : 0x0))
  t258 = (v10855 ^ v10853)
  t259 = (v10857 * v10853)
  t260 = (v10868 >> 0x3c)
  t261 = (v10877 >> 0x20)
  t262 = zext<?>(v10888)
  t263 = (v10881 >> (zext<64>(extract<7:0>(v10870)) & 0x3f))
  t264 = concat(0x8faaf6c8e4f6a3, (((v10849 == 1) ? 0x1 : 0x0) & 0x1))
  t265 = (v10891 ^ v10864)
  t266 = (v10905 * v10853)
  t267 = (v10912 ^ v10654)
  t268 = concat(0x0, ((v10938 == 1) ? 0x1 : 0x0))
  t269 = (v10946 ^ v10944)
  t270 = (v10948 * v10944)
  t271 = (v10959 >> 0x3c)
  t272 = (v10968 >> 0x20)
  t273 = zext<?>(v10979)
  t274 = (v10972 >> (zext<64>(extract<7:0>(v10961)) & 0x3f))
  t275 = zext<?>(v10990)
  t276 = zext<?>(v10993)
  t277 = (v10982 ^ v10955)
  t278 = (v11012 * v10944)
  t279 = (v11019 ^ v10654)
  t280 = (v11041 - v10575)
  t281 = (v11043 - v10842)
  t282 = (v11072 + v11051)
  t283 = (v11074 * v10994)
  t284 = (v11059 + v11300)
  t285 = (v11315 + v10575)
  t286 = (v11325 - v11317)
  t287 = (v11541 - v11300)
  t288 = (v11565 + v11557)
  t289 = (v11317 + v9465)
  t290 = (v11591 + v11583)
  t291 = (v11637 * v11639)
  t292 = (v11645 * v11639)
  t293 = concat(extract<63:8>(v11300), 0x40)
  t294 = (v11733 * v11781)
  t295 = (v11749 - v11783)
  t296 = (v11765 - v11783)
  t297 = (v11854 - v11847)
  t298 = (v11864 + v11856)
  t299 = concat(extract<63:8>(v11856), 0x0)
  t300 = concat(extract<63:8>(v11856), 0x40)
  t301 = (v11899 + v11866)
  t302 = (v11892 * v11901)
  t303 = (v12274 * v9491)
  t304 = (v11866 - v11909)
  t305 = (v12276 + v12280)
  t306 = (v11847 + v8276)
  t307 = (v12304 + v11909)
  t308 = (v12342 + v12334)
  t309 = (v12388 * v12390)
  t310 = (v12430 * v12432)
  t311 = -(v12461)
  t312 = (v12477 * v12461)
  t313 = (v12615 | v12694)
  t314 = (v12712 * v12540)
  t315 = (v12519 + v12719)
  t316 = (v13201 - v12719)
  t317 = (v13217 - v12719)
  t318 = (v13276 * v13278)
  t319 = concat(extract<63:8>(v13278), 0x33)
  t320 = concat(extract<63:8>(v13290), 0x40)
  t321 = concat(extract<63:8>(v13290), 0x41)
  t322 = (v13444 * v13446)
  t323 = (v13590 * v13592)
  t324 = (v13600 - v13638)
  t325 = (v13646 * v13656)
  t326 = (v13667 - v13634)
  t327 = (v13675 - v13663)
  t328 = (v13683 + v13663)
  t329 = (v13823 - v13821)
  t330 = (v13867 * v13875)
  t331 = (v13857 + v13877)
  t332 = (v13883 - v13877)
  t333 = (v13793 - v13907)
  t334 = (v13915 + v11513)
  t335 = (v13899 + v13931)
  t336 = (v13933 + 0x855c9)
  t337 = (v13963 + v13955)
  t338 = (v14000 * v13875)
  t339 = (v14012 + v14008)
  t340 = (v14052 + v13825)
  t341 = (v14054 * v14062)
  t342 = (v14070 + v14064)
  t343 = (v14169 * v14062)
  t344 = (v14161 - v14177)
  t345 = (v14189 + v14181)
  t346 = (v14211 + v14203)
  t347 = (v14249 + v14177)
  t348 = (v14281 + v14273)
  t349 = (v14283 + v11618)
  t350 = zext<?>(v15105)
  t351 = zext<?>(v15182)
  t352 = zext<?>(v15259)
  t353 = zext<?>(v15412)
  t354 = zext<?>(v15641)
  t355 = zext<?>(v15680)
  t356 = zext<?>(v15757)
  t357 = zext<?>(v15872)
  t358 = zext<?>(v15911)
  t359 = zext<?>(v15950)
  t360 = (0x20 + v16119)
  t361 = ((v16232 == 1) ? v16234 : v16225)
  t362 = concat(extract<63:8>(v16151), ((v16232 == 1) ? 0x1 : 0x0))
  t363 = concat(0x140400b, ((v16232 == 1) ? 0x1 : 0x0))
  t364 = (v16106 ^ v16272)
  t365 = ((v16286 == 0) ? v16238 : v16272)
  t366 = ((v16286 == 0) ? v16292 : v16290)
  t367 = ((v16286 == 0) ? v16309 : v16307)
  t368 = ((v16286 == 0) ? v16309 : v16313)
  t369 = ((v16286 == 1) ? v16119 : v16164)
  t370 = ((v16286 == 1) ? v16274 : v16166)
  t371 = ((v16286 == 0) ? v16168 : v16325)
  t372 = ((v16345 == 0) ? v16317 : v16274)
  t373 = ((v16345 == 0) ? v16121 : v16329)
  t374 = ((v16345 == 0) ? v16134 : v16168)
  t375 = ((v16345 == 0) ? v16151 : v16333)
  t376 = ((v16367 == 0) ? v16106 : v16355)
  t377 = ((v16376 == 0) ? v16380 : v16378)
  t378 = (v16689 * v16687)
  t379 = (v16695 >> 0x20)
  t380 = (v16704 >> 0x3c)
  t381 = (v16697 >> (zext<64>(extract<7:0>(v16706)) & 0x3f))
  t382 = (v16713 ^ v16691)
  t383 = (v16722 * v16687)
  t384 = (v16729 ^ v16683)
  t385 = (v16685 << 0x30)
  t386 = (v16740 | v16579)
  t387 = (v16754 * v16733)
  t388 = -(v16756)
  t389 = (v16772 * v16733)
  t390 = (v16778 ^ v16683)
  t391 = (v16780 ^ v16774)
  t392 = (v16794 * v16733)
  t393 = (v16800 - v16796)
  t394 = extract<63:56>(v2048)
  t395 = extract<55:48>(v2048)
  t396 = extract<47:40>(v2048)
  t397 = extract<39:32>(v2048)
  t398 = extract<31:24>(v2048)
  t399 = extract<23:16>(v2048)
  t400 = extract<15:8>(v2048)
  t401 = extract<63:56>(v2050)
  t402 = extract<55:48>(v2050)
  t403 = extract<47:40>(v2050)
  t404 = extract<39:32>(v2050)
  t405 = extract<31:24>(v2050)
  t406 = extract<23:16>(v2050)
  t407 = extract<15:8>(v2050)
  t408 = extract<63:56>(v2054)
  t409 = extract<55:48>(v2054)
  t410 = extract<47:40>(v2054)
  t411 = extract<39:32>(v2054)
  t412 = extract<31:24>(v2054)
  t413 = extract<23:16>(v2054)
  t414 = extract<15:8>(v2054)
  t415 = extract<63:56>(v2058)
  t416 = extract<55:48>(v2058)
  t417 = extract<47:40>(v2058)
  t418 = extract<39:32>(v2058)
  t419 = extract<31:24>(v2058)
  t420 = extract<23:16>(v2058)
  t421 = extract<15:8>(v2058)
  t422 = extract<63:56>(v2056)
  t423 = extract<55:48>(v2056)
  t424 = extract<47:40>(v2056)
  t425 = extract<39:32>(v2056)
  t426 = extract<31:24>(v2056)
  t427 = extract<23:16>(v2056)
  t428 = extract<15:8>(v2056)
  t429 = extract<63:56>(v2051)
  t430 = extract<55:48>(v2051)
  t431 = extract<47:40>(v2051)
  t432 = extract<39:32>(v2051)
  t433 = extract<31:24>(v2051)
  t434 = extract<23:16>(v2051)
  t435 = extract<15:8>(v2051)
  t436 = extract<63:56>(v2053)
  t437 = extract<55:48>(v2053)
  t438 = extract<47:40>(v2053)
  t439 = extract<39:32>(v2053)
  t440 = extract<31:24>(v2053)
  t441 = extract<23:16>(v2053)
  t442 = extract<15:8>(v2053)
  t443 = extract<63:56>(v2055)
  t444 = extract<55:48>(v2055)
  t445 = extract<47:40>(v2055)
  t446 = extract<39:32>(v2055)
  t447 = extract<31:24>(v2055)
  t448 = extract<23:16>(v2055)
  t449 = extract<15:8>(v2055)
  t450 = extract<63:56>(v2057)
  t451 = extract<55:48>(v2057)
  t452 = extract<47:40>(v2057)
  t453 = extract<39:32>(v2057)
  t454 = extract<31:24>(v2057)
  t455 = extract<23:16>(v2057)
  t456 = extract<15:8>(v2057)
  t457 = extract<63:56>(v2403)
  t458 = extract<55:48>(v2403)
  t459 = extract<47:40>(v2403)
  t460 = extract<39:32>(v2403)
  t461 = extract<31:24>(v2403)
  t462 = extract<23:16>(v2403)
  t463 = extract<15:8>(v2403)
  t464 = extract<63:56>(v2059)
  t465 = extract<55:48>(v2059)
  t466 = extract<47:40>(v2059)
  t467 = extract<39:32>(v2059)
  t468 = extract<31:24>(v2059)
  t469 = extract<23:16>(v2059)
  t470 = extract<15:8>(v2059)
  t471 = extract<63:56>(v2049)
  t472 = extract<55:48>(v2049)
  t473 = extract<47:40>(v2049)
  t474 = extract<39:32>(v2049)
  t475 = extract<31:24>(v2049)
  t476 = extract<23:16>(v2049)
  t477 = extract<15:8>(v2049)
  t478 = extract<63:56>(v2983)
  t479 = extract<55:48>(v2983)
  t480 = extract<47:40>(v2983)
  t481 = extract<39:32>(v2983)
  t482 = extract<31:24>(v2983)
  t483 = extract<23:16>(v2983)
  t484 = extract<15:8>(v2983)
  t485 = extract<63:56>(v2996)
  t486 = extract<55:48>(v2996)
  t487 = extract<47:40>(v2996)
  t488 = extract<39:32>(v2996)
  t489 = extract<31:24>(v2996)
  t490 = extract<23:16>(v2996)
  t491 = extract<15:8>(v2996)
  t492 = extract<63:56>(v3011)
  t493 = extract<55:48>(v3011)
  t494 = extract<47:40>(v3011)
  t495 = extract<39:32>(v3011)
  t496 = extract<31:24>(v3011)
  t497 = extract<23:16>(v3011)
  t498 = extract<15:8>(v3011)
  t499 = extract<63:56>(v3037)
  t500 = extract<55:48>(v3037)
  t501 = extract<47:40>(v3037)
  t502 = extract<39:32>(v3037)
  t503 = extract<31:24>(v3037)
  t504 = extract<23:16>(v3037)
  t505 = extract<15:8>(v3037)
  t506 = extract<63:56>(v3091)
  t507 = extract<55:48>(v3091)
  t508 = extract<47:40>(v3091)
  t509 = extract<39:32>(v3091)
  t510 = extract<31:24>(v3091)
  t511 = extract<23:16>(v3091)
  t512 = extract<15:8>(v3091)
  t513 = extract<63:56>(v3104)
  t514 = extract<55:48>(v3104)
  t515 = extract<47:40>(v3104)
  t516 = extract<39:32>(v3104)
  t517 = extract<31:24>(v3104)
  t518 = extract<23:16>(v3104)
  t519 = extract<15:8>(v3104)
  t520 = extract<63:56>(v3117)
  t521 = extract<55:48>(v3117)
  t522 = extract<47:40>(v3117)
  t523 = extract<39:32>(v3117)
  t524 = extract<31:24>(v3117)
  t525 = extract<23:16>(v3117)
  t526 = extract<15:8>(v3117)
  t527 = extract<63:56>(v3076)
  t528 = extract<55:48>(v3076)
  t529 = extract<47:40>(v3076)
  t530 = extract<39:32>(v3076)
  t531 = extract<31:24>(v3076)
  t532 = extract<23:16>(v3076)
  t533 = extract<15:8>(v3076)
  t534 = extract<31:0>(v3882)
  t535 = extract<31:0>(v3955)
  t536 = extract<31:0>(v4028)
  t537 = extract<31:0>(v4100)
  t538 = extract<31:0>(v4214)
  t539 = (v4253 - v4260)
  t540 = (extract<31:0>(v4272) & extract<31:0>(v4195))
  t541 = extract<63:56>(v4275)
  t542 = extract<55:48>(v4275)
  t543 = extract<47:40>(v4275)
  t544 = extract<39:32>(v4275)
  t545 = extract<31:24>(v4274)
  t546 = extract<23:16>(v4274)
  t547 = extract<15:8>(v4274)
  t548 = extract<63:56>(v4806)
  t549 = extract<55:48>(v4806)
  t550 = extract<47:40>(v4806)
  t551 = extract<39:32>(v4806)
  t552 = extract<31:24>(v4806)
  t553 = extract<23:16>(v4806)
  t554 = extract<15:8>(v4806)
  t555 = extract<63:56>(v4990)
  t556 = extract<55:48>(v4990)
  t557 = extract<47:40>(v4990)
  t558 = extract<39:32>(v4990)
  t559 = extract<31:24>(v4990)
  t560 = extract<23:16>(v4990)
  t561 = extract<15:8>(v4990)
  t562 = extract<31:0>(v5391)
  t563 = extract<31:0>(v5464)
  t564 = (v5559 - v5566)
  t565 = extract<31:0>(v5602)
  t566 = (v5648 - v5655)
  t567 = extract<31:0>(v5693)
  t568 = (v5749 - v5756)
  t569 = extract<31:0>(v5792)
  t570 = (extract<31:0>(v5773) & extract<31:0>(v5672))
  t571 = extract<63:56>(v5927)
  t572 = extract<55:48>(v5927)
  t573 = extract<47:40>(v5927)
  t574 = extract<39:32>(v5927)
  t575 = extract<31:24>(v5927)
  t576 = extract<23:16>(v5927)
  t577 = extract<15:8>(v5927)
  t578 = extract<31:0>(v6254)
  t579 = extract<63:56>(v6277)
  t580 = extract<55:48>(v6277)
  t581 = extract<47:40>(v6277)
  t582 = extract<39:32>(v6277)
  t583 = extract<31:24>(v6277)
  t584 = extract<23:16>(v6277)
  t585 = extract<15:8>(v6277)
  t586 = extract<63:56>(v6095)
  t587 = extract<55:48>(v6095)
  t588 = extract<47:40>(v6095)
  t589 = extract<39:32>(v6095)
  t590 = extract<31:24>(v6095)
  t591 = extract<23:16>(v6095)
  t592 = extract<15:8>(v6095)
  t593 = extract<63:56>(v6206)
  t594 = extract<55:48>(v6206)
  t595 = extract<47:40>(v6206)
  t596 = extract<39:32>(v6206)
  t597 = extract<31:24>(v6206)
  t598 = extract<23:16>(v6206)
  t599 = extract<15:8>(v6206)
  t600 = extract<63:56>(v6426)
  t601 = extract<55:48>(v6426)
  t602 = extract<47:40>(v6426)
  t603 = extract<39:32>(v6426)
  t604 = extract<31:24>(v6426)
  t605 = extract<23:16>(v6426)
  t606 = extract<15:8>(v6426)
  t607 = extract<63:56>(v6550)
  t608 = extract<55:48>(v6550)
  t609 = extract<47:40>(v6550)
  t610 = extract<39:32>(v6550)
  t611 = extract<31:24>(v6550)
  t612 = extract<23:16>(v6550)
  t613 = extract<15:8>(v6550)
  t614 = extract<31:0>(v6790)
  t615 = (v6798 + 0xa5d92b31)
  t616 = (extract<31:0>(v6855) - 0xa6508dab)
  t617 = extract<63:56>(v7178)
  t618 = extract<55:48>(v7178)
  t619 = extract<47:40>(v7178)
  t620 = extract<39:32>(v7178)
  t621 = extract<31:24>(v7178)
  t622 = extract<23:16>(v7178)
  t623 = extract<15:8>(v7178)
  t624 = extract<63:56>(v7154)
  t625 = extract<55:48>(v7154)
  t626 = extract<47:40>(v7154)
  t627 = extract<39:32>(v7154)
  t628 = extract<31:24>(v7154)
  t629 = extract<23:16>(v7154)
  t630 = extract<15:8>(v7154)
  t631 = extract<63:56>(v7176)
  t632 = extract<55:48>(v7176)
  t633 = extract<47:40>(v7176)
  t634 = extract<39:32>(v7176)
  t635 = extract<31:24>(v7176)
  t636 = extract<23:16>(v7176)
  t637 = extract<15:8>(v7176)
  t638 = extract<63:56>(v7162)
  t639 = extract<55:48>(v7162)
  t640 = extract<47:40>(v7162)
  t641 = extract<39:32>(v7162)
  t642 = extract<31:24>(v7162)
  t643 = extract<23:16>(v7162)
  t644 = extract<15:8>(v7162)
  t645 = extract<63:56>(v7194)
  t646 = extract<55:48>(v7194)
  t647 = extract<47:40>(v7194)
  t648 = extract<39:32>(v7194)
  t649 = extract<31:24>(v7194)
  t650 = extract<23:16>(v7194)
  t651 = extract<15:8>(v7194)
  t652 = extract<63:56>(v7184)
  t653 = extract<55:48>(v7184)
  t654 = extract<47:40>(v7184)
  t655 = extract<39:32>(v7184)
  t656 = extract<31:24>(v7184)
  t657 = extract<23:16>(v7184)
  t658 = extract<15:8>(v7184)
  t659 = extract<63:56>(v7192)
  t660 = extract<55:48>(v7192)
  t661 = extract<47:40>(v7192)
  t662 = extract<39:32>(v7192)
  t663 = extract<31:24>(v7192)
  t664 = extract<23:16>(v7192)
  t665 = extract<15:8>(v7192)
  t666 = extract<63:56>(v7361)
  t667 = extract<55:48>(v7361)
  t668 = extract<47:40>(v7361)
  t669 = extract<39:32>(v7361)
  t670 = extract<31:24>(v7361)
  t671 = extract<23:16>(v7361)
  t672 = extract<15:8>(v7361)
  t673 = extract<63:56>(v7148)
  t674 = extract<55:48>(v7148)
  t675 = extract<47:40>(v7148)
  t676 = extract<39:32>(v7148)
  t677 = extract<31:24>(v7148)
  t678 = extract<23:16>(v7148)
  t679 = extract<15:8>(v7148)
  t680 = extract<63:56>(v7409)
  t681 = extract<55:48>(v7409)
  t682 = extract<47:40>(v7409)
  t683 = extract<39:32>(v7409)
  t684 = extract<31:24>(v7409)
  t685 = extract<23:16>(v7409)
  t686 = extract<15:8>(v7409)
  t687 = extract<63:56>(v7400)
  t688 = extract<55:48>(v7400)
  t689 = extract<47:40>(v7400)
  t690 = extract<39:32>(v7400)
  t691 = extract<31:24>(v7400)
  t692 = extract<23:16>(v7400)
  t693 = extract<15:8>(v7400)
  t694 = extract<63:56>(v7391)
  t695 = extract<55:48>(v7391)
  t696 = extract<47:40>(v7391)
  t697 = extract<39:32>(v7391)
  t698 = extract<31:24>(v7391)
  t699 = extract<23:16>(v7391)
  t700 = extract<15:8>(v7391)
  t701 = extract<63:56>(v7172)
  t702 = extract<55:48>(v7172)
  t703 = extract<47:40>(v7172)
  t704 = extract<39:32>(v7172)
  t705 = extract<31:24>(v7172)
  t706 = extract<23:16>(v7172)
  t707 = extract<15:8>(v7172)
  t708 = extract<63:56>(v7406)
  t709 = extract<55:48>(v7406)
  t710 = extract<47:40>(v7406)
  t711 = extract<39:32>(v7406)
  t712 = extract<31:24>(v7406)
  t713 = extract<23:16>(v7406)
  t714 = extract<15:8>(v7406)
  t715 = extract<63:56>(v7412)
  t716 = extract<55:48>(v7412)
  t717 = extract<47:40>(v7412)
  t718 = extract<39:32>(v7412)
  t719 = extract<31:24>(v7412)
  t720 = extract<23:16>(v7412)
  t721 = extract<15:8>(v7412)
  t722 = extract<63:56>(v7394)
  t723 = extract<55:48>(v7394)
  t724 = extract<47:40>(v7394)
  t725 = extract<39:32>(v7394)
  t726 = extract<31:24>(v7394)
  t727 = extract<23:16>(v7394)
  t728 = extract<15:8>(v7394)
  t729 = extract<63:56>(v7760)
  t730 = extract<55:48>(v7760)
  t731 = extract<47:40>(v7760)
  t732 = extract<39:32>(v7760)
  t733 = extract<31:24>(v7760)
  t734 = extract<23:16>(v7760)
  t735 = extract<15:8>(v7760)
  t736 = extract<63:56>(v7397)
  t737 = extract<55:48>(v7397)
  t738 = extract<47:40>(v7397)
  t739 = extract<39:32>(v7397)
  t740 = extract<31:24>(v7397)
  t741 = extract<23:16>(v7397)
  t742 = extract<15:8>(v7397)
  t743 = extract<63:56>(v7368)
  t744 = extract<55:48>(v7368)
  t745 = extract<47:40>(v7368)
  t746 = extract<39:32>(v7368)
  t747 = extract<31:24>(v7368)
  t748 = extract<23:16>(v7368)
  t749 = extract<15:8>(v7368)
  t750 = extract<63:56>(v8328)
  t751 = extract<55:48>(v8328)
  t752 = extract<47:40>(v8328)
  t753 = extract<39:32>(v8328)
  t754 = extract<31:24>(v8328)
  t755 = extract<23:16>(v8328)
  t756 = extract<15:8>(v8328)
  t757 = extract<31:0>(v8249)
  t758 = extract<63:56>(v8276)
  t759 = extract<55:48>(v8276)
  t760 = extract<47:40>(v8276)
  t761 = extract<39:32>(v8276)
  t762 = extract<31:24>(v8276)
  t763 = extract<23:16>(v8276)
  t764 = extract<15:8>(v8276)
  t765 = extract<63:56>(v8381)
  t766 = extract<55:48>(v8381)
  t767 = extract<47:40>(v8381)
  t768 = extract<39:32>(v8381)
  t769 = extract<31:24>(v8381)
  t770 = extract<23:16>(v8381)
  t771 = extract<15:8>(v8381)
  t772 = extract<63:56>(v8449)
  t773 = extract<55:48>(v8449)
  t774 = extract<47:40>(v8449)
  t775 = extract<39:32>(v8449)
  t776 = extract<31:24>(v8449)
  t777 = extract<23:16>(v8449)
  t778 = extract<15:8>(v8449)
  t779 = extract<63:56>(v8664)
  t780 = extract<55:48>(v8664)
  t781 = extract<47:40>(v8664)
  t782 = extract<39:32>(v8664)
  t783 = extract<31:24>(v8664)
  t784 = extract<23:16>(v8664)
  t785 = extract<15:8>(v8664)
  t786 = extract<63:56>(v8693)
  t787 = extract<55:48>(v8693)
  t788 = extract<47:40>(v8693)
  t789 = extract<39:32>(v8693)
  t790 = extract<31:24>(v8693)
  t791 = extract<23:16>(v8693)
  t792 = extract<15:8>(v8693)
  t793 = extract<63:56>(v9478)
  t794 = extract<55:48>(v9478)
  t795 = extract<47:40>(v9478)
  t796 = extract<39:32>(v9478)
  t797 = extract<31:24>(v9478)
  t798 = extract<23:16>(v9478)
  t799 = extract<15:8>(v9478)
  t800 = extract<63:56>(v9491)
  t801 = extract<55:48>(v9491)
  t802 = extract<47:40>(v9491)
  t803 = extract<39:32>(v9491)
  t804 = extract<31:24>(v9491)
  t805 = extract<23:16>(v9491)
  t806 = extract<15:8>(v9491)
  t807 = extract<63:56>(v9517)
  t808 = extract<55:48>(v9517)
  t809 = extract<47:40>(v9517)
  t810 = extract<39:32>(v9517)
  t811 = extract<31:24>(v9517)
  t812 = extract<23:16>(v9517)
  t813 = extract<15:8>(v9517)
  t814 = extract<63:56>(v9530)
  t815 = extract<55:48>(v9530)
  t816 = extract<47:40>(v9530)
  t817 = extract<39:32>(v9530)
  t818 = extract<31:24>(v9530)
  t819 = extract<23:16>(v9530)
  t820 = extract<15:8>(v9530)
  t821 = extract<63:56>(v9545)
  t822 = extract<55:48>(v9545)
  t823 = extract<47:40>(v9545)
  t824 = extract<39:32>(v9545)
  t825 = extract<31:24>(v9545)
  t826 = extract<23:16>(v9545)
  t827 = extract<15:8>(v9545)
  t828 = extract<63:56>(v9584)
  t829 = extract<55:48>(v9584)
  t830 = extract<47:40>(v9584)
  t831 = extract<39:32>(v9584)
  t832 = extract<31:24>(v9584)
  t833 = extract<23:16>(v9584)
  t834 = extract<15:8>(v9584)
  t835 = extract<63:56>(v9623)
  t836 = extract<55:48>(v9623)
  t837 = extract<47:40>(v9623)
  t838 = extract<39:32>(v9623)
  t839 = extract<31:24>(v9623)
  t840 = extract<23:16>(v9623)
  t841 = extract<15:8>(v9623)
  t842 = extract<31:0>(v10602)
  t843 = extract<31:0>(v10677)
  t844 = extract<31:0>(v10749)
  t845 = extract<31:0>(v10870)
  t846 = (v10916 - v10923)
  t847 = extract<31:0>(v10961)
  t848 = (((v10849 == 1) ? 0x1 : 0x0) & 0x1)
  t849 = zext<?>(v10989)
  t850 = (extract<31:0>(v10942) & v10990)
  t851 = extract<63:56>(v10994)
  t852 = extract<55:48>(v10994)
  t853 = extract<47:40>(v10994)
  t854 = extract<39:32>(v10994)
  t855 = extract<31:24>(v10993)
  t856 = extract<23:16>(v10993)
  t857 = extract<15:8>(v10993)
  t858 = extract<63:56>(v11023)
  t859 = extract<55:48>(v11023)
  t860 = extract<47:40>(v11023)
  t861 = extract<39:32>(v11023)
  t862 = extract<31:24>(v11023)
  t863 = extract<23:16>(v11023)
  t864 = extract<15:8>(v11023)
  t865 = extract<63:56>(v11618)
  t866 = extract<55:48>(v11618)
  t867 = extract<47:40>(v11618)
  t868 = extract<39:32>(v11618)
  t869 = extract<31:24>(v11618)
  t870 = extract<23:16>(v11618)
  t871 = extract<15:8>(v11618)
  t872 = extract<63:56>(v12358)
  t873 = extract<55:48>(v12358)
  t874 = extract<47:40>(v12358)
  t875 = extract<39:32>(v12358)
  t876 = extract<31:24>(v12358)
  t877 = extract<23:16>(v12358)
  t878 = extract<15:8>(v12358)
  t879 = extract<63:56>(v12411)
  t880 = extract<55:48>(v12411)
  t881 = extract<47:40>(v12411)
  t882 = extract<39:32>(v12411)
  t883 = extract<31:24>(v12411)
  t884 = extract<23:16>(v12411)
  t885 = extract<15:8>(v12411)
  t886 = extract<63:56>(v12442)
  t887 = extract<55:48>(v12442)
  t888 = extract<47:40>(v12442)
  t889 = extract<39:32>(v12442)
  t890 = extract<31:24>(v12442)
  t891 = extract<23:16>(v12442)
  t892 = extract<15:8>(v12442)
  t893 = extract<63:56>(v12694)
  t894 = extract<55:48>(v12694)
  t895 = extract<47:40>(v12694)
  t896 = extract<39:32>(v12694)
  t897 = extract<63:56>(v12723)
  t898 = extract<55:48>(v12723)
  t899 = extract<47:40>(v12723)
  t900 = extract<39:32>(v12723)
  t901 = extract<31:24>(v12723)
  t902 = extract<23:16>(v12723)
  t903 = extract<15:8>(v12723)
  t904 = extract<63:56>(v13100)
  t905 = extract<55:48>(v13100)
  t906 = extract<47:40>(v13100)
  t907 = extract<39:32>(v13100)
  t908 = extract<31:24>(v13100)
  t909 = extract<23:16>(v13100)
  t910 = extract<15:8>(v13100)
  t911 = extract<63:56>(v11835)
  t912 = extract<55:48>(v11835)
  t913 = extract<47:40>(v11835)
  t914 = extract<39:32>(v11835)
  t915 = extract<31:24>(v11835)
  t916 = extract<23:16>(v11835)
  t917 = extract<15:8>(v11835)
  t918 = extract<63:56>(v13124)
  t919 = extract<55:48>(v13124)
  t920 = extract<47:40>(v13124)
  t921 = extract<39:32>(v13124)
  t922 = extract<31:24>(v13124)
  t923 = extract<23:16>(v13124)
  t924 = extract<15:8>(v13124)
  t925 = extract<63:56>(v13137)
  t926 = extract<55:48>(v13137)
  t927 = extract<47:40>(v13137)
  t928 = extract<39:32>(v13137)
  t929 = extract<31:24>(v13137)
  t930 = extract<23:16>(v13137)
  t931 = extract<15:8>(v13137)
  t932 = extract<63:56>(v13150)
  t933 = extract<55:48>(v13150)
  t934 = extract<47:40>(v13150)
  t935 = extract<39:32>(v13150)
  t936 = extract<31:24>(v13150)
  t937 = extract<23:16>(v13150)
  t938 = extract<15:8>(v13150)
  t939 = extract<63:56>(v12503)
  t940 = extract<55:48>(v12503)
  t941 = extract<47:40>(v12503)
  t942 = extract<39:32>(v12503)
  t943 = extract<31:24>(v12503)
  t944 = extract<23:16>(v12503)
  t945 = extract<15:8>(v12503)
  t946 = extract<63:56>(v13257)
  t947 = extract<55:48>(v13257)
  t948 = extract<47:40>(v13257)
  t949 = extract<39:32>(v13257)
  t950 = extract<31:24>(v13257)
  t951 = extract<23:16>(v13257)
  t952 = extract<15:8>(v13257)
  t953 = extract<63:56>(v13290)
  t954 = extract<55:48>(v13290)
  t955 = extract<47:40>(v13290)
  t956 = extract<39:32>(v13290)
  t957 = extract<31:24>(v13290)
  t958 = extract<23:16>(v13290)
  t959 = extract<15:8>(v13290)
  t960 = extract<63:56>(v13456)
  t961 = extract<55:48>(v13456)
  t962 = extract<47:40>(v13456)
  t963 = extract<39:32>(v13456)
  t964 = extract<31:24>(v13456)
  t965 = extract<23:16>(v13456)
  t966 = extract<15:8>(v13456)
  t967 = extract<63:56>(v13711)
  t968 = extract<55:48>(v13711)
  t969 = extract<47:40>(v13711)
  t970 = extract<39:32>(v13711)
  t971 = extract<31:24>(v13711)
  t972 = extract<23:16>(v13711)
  t973 = extract<15:8>(v13711)
  t974 = extract<63:56>(v13979)
  t975 = extract<55:48>(v13979)
  t976 = extract<47:40>(v13979)
  t977 = extract<39:32>(v13979)
  t978 = extract<31:24>(v13979)
  t979 = extract<23:16>(v13979)
  t980 = extract<15:8>(v13979)
  t981 = extract<63:56>(v14020)
  t982 = extract<55:48>(v14020)
  t983 = extract<47:40>(v14020)
  t984 = extract<39:32>(v14020)
  t985 = extract<31:24>(v14020)
  t986 = extract<23:16>(v14020)
  t987 = extract<15:8>(v14020)
  t988 = extract<63:56>(v14078)
  t989 = extract<55:48>(v14078)
  t990 = extract<47:40>(v14078)
  t991 = extract<39:32>(v14078)
  t992 = extract<31:24>(v14078)
  t993 = extract<23:16>(v14078)
  t994 = extract<15:8>(v14078)
  t995 = extract<63:56>(v14325)
  t996 = extract<55:48>(v14325)
  t997 = extract<47:40>(v14325)
  t998 = extract<39:32>(v14325)
  t999 = extract<31:24>(v14325)
  t1000 = extract<23:16>(v14325)
  t1001 = extract<15:8>(v14325)
  t1002 = extract<63:56>(v14331)
  t1003 = extract<55:48>(v14331)
  t1004 = extract<47:40>(v14331)
  t1005 = extract<39:32>(v14331)
  t1006 = extract<31:24>(v14331)
  t1007 = extract<23:16>(v14331)
  t1008 = extract<15:8>(v14331)
  t1009 = extract<63:56>(v14337)
  t1010 = extract<55:48>(v14337)
  t1011 = extract<47:40>(v14337)
  t1012 = extract<39:32>(v14337)
  t1013 = extract<31:24>(v14337)
  t1014 = extract<23:16>(v14337)
  t1015 = extract<15:8>(v14337)
  t1016 = extract<63:56>(v14345)
  t1017 = extract<55:48>(v14345)
  t1018 = extract<47:40>(v14345)
  t1019 = extract<39:32>(v14345)
  t1020 = extract<31:24>(v14345)
  t1021 = extract<23:16>(v14345)
  t1022 = extract<15:8>(v14345)
  t1023 = extract<63:56>(v14357)
  t1024 = extract<55:48>(v14357)
  t1025 = extract<47:40>(v14357)
  t1026 = extract<39:32>(v14357)
  t1027 = extract<31:24>(v14357)
  t1028 = extract<23:16>(v14357)
  t1029 = extract<15:8>(v14357)
  t1030 = extract<63:56>(v14625)
  t1031 = extract<55:48>(v14625)
  t1032 = extract<47:40>(v14625)
  t1033 = extract<39:32>(v14625)
  t1034 = extract<31:24>(v14625)
  t1035 = extract<23:16>(v14625)
  t1036 = extract<15:8>(v14625)
  t1037 = extract<63:56>(v14672)
  t1038 = extract<55:48>(v14672)
  t1039 = extract<47:40>(v14672)
  t1040 = extract<39:32>(v14672)
  t1041 = extract<31:24>(v14672)
  t1042 = extract<23:16>(v14672)
  t1043 = extract<15:8>(v14672)
  t1044 = extract<63:56>(v14375)
  t1045 = extract<55:48>(v14375)
  t1046 = extract<47:40>(v14375)
  t1047 = extract<39:32>(v14375)
  t1048 = extract<31:24>(v14375)
  t1049 = extract<23:16>(v14375)
  t1050 = extract<15:8>(v14375)
  t1051 = extract<63:56>(v14355)
  t1052 = extract<55:48>(v14355)
  t1053 = extract<47:40>(v14355)
  t1054 = extract<39:32>(v14355)
  t1055 = extract<31:24>(v14355)
  t1056 = extract<23:16>(v14355)
  t1057 = extract<15:8>(v14355)
  t1058 = extract<63:56>(v14750)
  t1059 = extract<55:48>(v14750)
  t1060 = extract<47:40>(v14750)
  t1061 = extract<39:32>(v14750)
  t1062 = extract<31:24>(v14750)
  t1063 = extract<23:16>(v14750)
  t1064 = extract<15:8>(v14750)
  t1065 = extract<63:56>(v14359)
  t1066 = extract<55:48>(v14359)
  t1067 = extract<47:40>(v14359)
  t1068 = extract<39:32>(v14359)
  t1069 = extract<31:24>(v14359)
  t1070 = extract<23:16>(v14359)
  t1071 = extract<15:8>(v14359)
  t1072 = extract<63:56>(v14361)
  t1073 = extract<55:48>(v14361)
  t1074 = extract<47:40>(v14361)
  t1075 = extract<39:32>(v14361)
  t1076 = extract<31:24>(v14361)
  t1077 = extract<23:16>(v14361)
  t1078 = extract<15:8>(v14361)
  t1079 = extract<63:56>(v14367)
  t1080 = extract<55:48>(v14367)
  t1081 = extract<47:40>(v14367)
  t1082 = extract<39:32>(v14367)
  t1083 = extract<31:24>(v14367)
  t1084 = extract<23:16>(v14367)
  t1085 = extract<15:8>(v14367)
  t1086 = extract<63:56>(v14747)
  t1087 = extract<55:48>(v14747)
  t1088 = extract<47:40>(v14747)
  t1089 = extract<39:32>(v14747)
  t1090 = extract<31:24>(v14747)
  t1091 = extract<23:16>(v14747)
  t1092 = extract<15:8>(v14747)
  t1093 = extract<63:56>(v14377)
  t1094 = extract<55:48>(v14377)
  t1095 = extract<47:40>(v14377)
  t1096 = extract<39:32>(v14377)
  t1097 = extract<31:24>(v14377)
  t1098 = extract<23:16>(v14377)
  t1099 = extract<15:8>(v14377)
  t1100 = extract<63:56>(v14381)
  t1101 = extract<55:48>(v14381)
  t1102 = extract<47:40>(v14381)
  t1103 = extract<39:32>(v14381)
  t1104 = extract<31:24>(v14381)
  t1105 = extract<23:16>(v14381)
  t1106 = extract<15:8>(v14381)
  t1107 = concat(v14438, v14439, v14440, v14441, v14442, v14443, v14444, v14445, v14419, v14420, v14421, v14422, v14423, v14424, v14425, v14426)
  t1108 = concat(v14468, v14469, v14470, v14471, v14472, v14473, v14474, v14475, v14449, v14450, v14451, v14452, v14453, v14454, v14455, v14456)
  t1109 = concat(v14509, v14510, v14511, v14512, v14513, v14514, v14515, v14516, v14498, v14499, v14500, v14501, v14502, v14503, v14504, v14505)
  t1110 = concat(v14615, v14616, v14617, v14618, v14619, v14620, v14621, v14622, v14577, v14578, v14579, v14580, v14581, v14582, v14583, v14584)
  t1111 = concat(v14805, v14806, v14807, v14808, v14809, v14810, v14811, v14812, v14794, v14795, v14796, v14797, v14798, v14799, v14800, v14801)
  t1112 = concat(v14827, v14828, v14829, v14830, v14831, v14832, v14833, v14834, v14816, v14817, v14818, v14819, v14820, v14821, v14822, v14823)
  t1113 = concat(v14868, v14869, v14870, v14871, v14872, v14873, v14874, v14875, v14849, v14850, v14851, v14852, v14853, v14854, v14855, v14856)
  t1114 = concat(v14928, v14929, v14930, v14931, v14932, v14933, v14934, v14935, v14909, v14910, v14911, v14912, v14913, v14914, v14915, v14916)
  t1115 = concat(v14958, v14959, v14960, v14961, v14962, v14963, v14964, v14965, v14939, v14940, v14941, v14942, v14943, v14944, v14945, v14946)
  t1116 = concat(v14969, v14970, v14971, v14972, v14973, v14974, v14975, v14976, v14950, v14951, v14952, v14953, v14954, v14955, v14956, v14957)
  t1117 = extract<63:56>(v16106)
  t1118 = extract<55:48>(v16106)
  t1119 = extract<47:40>(v16106)
  t1120 = extract<39:32>(v16106)
  t1121 = extract<31:24>(v16106)
  t1122 = extract<23:16>(v16106)
  t1123 = extract<15:8>(v16106)
  t1124 = extract<63:56>(v16121)
  t1125 = extract<55:48>(v16121)
  t1126 = extract<47:40>(v16121)
  t1127 = extract<39:32>(v16121)
  t1128 = extract<31:24>(v16121)
  t1129 = extract<23:16>(v16121)
  t1130 = extract<15:8>(v16121)
  t1131 = extract<63:56>(v16134)
  t1132 = extract<55:48>(v16134)
  t1133 = extract<47:40>(v16134)
  t1134 = extract<39:32>(v16134)
  t1135 = extract<31:24>(v16134)
  t1136 = extract<23:16>(v16134)
  t1137 = extract<15:8>(v16134)
  t1138 = extract<63:56>(v16151)
  t1139 = extract<55:48>(v16151)
  t1140 = extract<47:40>(v16151)
  t1141 = extract<39:32>(v16151)
  t1142 = extract<31:24>(v16151)
  t1143 = extract<23:16>(v16151)
  t1144 = extract<15:8>(v16151)
  t1145 = extract<63:56>(v16166)
  t1146 = extract<55:48>(v16166)
  t1147 = extract<47:40>(v16166)
  t1148 = extract<39:32>(v16166)
  t1149 = extract<31:24>(v16166)
  t1150 = extract<23:16>(v16166)
  t1151 = extract<15:8>(v16166)
  t1152 = extract<63:56>(v16164)
  t1153 = extract<55:48>(v16164)
  t1154 = extract<47:40>(v16164)
  t1155 = extract<39:32>(v16164)
  t1156 = extract<31:24>(v16164)
  t1157 = extract<23:16>(v16164)
  t1158 = extract<15:8>(v16164)
  t1159 = ((v16232 == 1) ? 0x1 : 0x0)
  t1160 = extract<63:56>(v16294)
  t1161 = extract<55:48>(v16294)
  t1162 = extract<47:40>(v16294)
  t1163 = extract<39:32>(v16294)
  t1164 = extract<31:24>(v16294)
  t1165 = extract<23:16>(v16294)
  t1166 = extract<15:8>(v16294)
  t1167 = extract<63:56>(v16369)
  t1168 = extract<55:48>(v16369)
  t1169 = extract<47:40>(v16369)
  t1170 = extract<39:32>(v16369)
  t1171 = extract<31:24>(v16369)
  t1172 = extract<23:16>(v16369)
  t1173 = extract<15:8>(v16369)
  t1174 = extract<63:56>(v16347)
  t1175 = extract<55:48>(v16347)
  t1176 = extract<47:40>(v16347)
  t1177 = extract<39:32>(v16347)
  t1178 = extract<31:24>(v16347)
  t1179 = extract<23:16>(v16347)
  t1180 = extract<15:8>(v16347)
  t1181 = extract<63:56>(v16349)
  t1182 = extract<55:48>(v16349)
  t1183 = extract<47:40>(v16349)
  t1184 = extract<39:32>(v16349)
  t1185 = extract<31:24>(v16349)
  t1186 = extract<23:16>(v16349)
  t1187 = extract<15:8>(v16349)
  t1188 = extract<63:56>(v16351)
  t1189 = extract<55:48>(v16351)
  t1190 = extract<47:40>(v16351)
  t1191 = extract<39:32>(v16351)
  t1192 = extract<31:24>(v16351)
  t1193 = extract<23:16>(v16351)
  t1194 = extract<15:8>(v16351)
  t1195 = extract<63:56>(v16353)
  t1196 = extract<55:48>(v16353)
  t1197 = extract<47:40>(v16353)
  t1198 = extract<39:32>(v16353)
  t1199 = extract<31:24>(v16353)
  t1200 = extract<23:16>(v16353)
  t1201 = extract<15:8>(v16353)
  t1202 = extract<63:56>(v16288)
  t1203 = extract<55:48>(v16288)
  t1204 = extract<47:40>(v16288)
  t1205 = extract<39:32>(v16288)
  t1206 = extract<31:24>(v16288)
  t1207 = extract<23:16>(v16288)
  t1208 = extract<15:8>(v16288)
  t1209 = extract<63:56>(v16319)
  t1210 = extract<55:48>(v16319)
  t1211 = extract<47:40>(v16319)
  t1212 = extract<39:32>(v16319)
  t1213 = extract<31:24>(v16319)
  t1214 = extract<23:16>(v16319)
  t1215 = extract<15:8>(v16319)
  t1216 = extract<63:56>(v16323)
  t1217 = extract<55:48>(v16323)
  t1218 = extract<47:40>(v16323)
  t1219 = extract<39:32>(v16323)
  t1220 = extract<31:24>(v16323)
  t1221 = extract<23:16>(v16323)
  t1222 = extract<15:8>(v16323)
  t1223 = extract<63:56>(v16327)
  t1224 = extract<55:48>(v16327)
  t1225 = extract<47:40>(v16327)
  t1226 = extract<39:32>(v16327)
  t1227 = extract<31:24>(v16327)
  t1228 = extract<23:16>(v16327)
  t1229 = extract<15:8>(v16327)
  t1230 = extract<63:56>(v16561)
  t1231 = extract<55:48>(v16561)
  t1232 = extract<47:40>(v16561)
  t1233 = extract<39:32>(v16561)
  t1234 = extract<31:24>(v16561)
  t1235 = extract<23:16>(v16561)
  t1236 = extract<15:8>(v16561)
  t1237 = extract<63:56>(v16569)
  t1238 = extract<55:48>(v16569)
  t1239 = extract<47:40>(v16569)
  t1240 = extract<39:32>(v16569)
  t1241 = extract<31:24>(v16569)
  t1242 = extract<23:16>(v16569)
  t1243 = extract<15:8>(v16569)
  t1244 = extract<63:56>(v16601)
  t1245 = extract<55:48>(v16601)
  t1246 = extract<47:40>(v16601)
  t1247 = extract<39:32>(v16601)
  t1248 = extract<31:24>(v16601)
  t1249 = extract<23:16>(v16601)
  t1250 = extract<15:8>(v16601)
  t1251 = extract<63:56>(v16599)
  t1252 = extract<55:48>(v16599)
  t1253 = extract<47:40>(v16599)
  t1254 = extract<39:32>(v16599)
  t1255 = extract<31:24>(v16599)
  t1256 = extract<23:16>(v16599)
  t1257 = extract<15:8>(v16599)
  t1258 = extract<7:0>(v16747)
  t1259 = (0x2 * extract<7:0>(v16747))
  t1260 = (0x3 * extract<7:0>(v16747))
  t1261 = (0x4 * extract<7:0>(v16747))
  t1262 = (0x5 * extract<7:0>(v16747))
  t1263 = (0x6 * extract<7:0>(v16747))
  t1264 = (0x7 * extract<7:0>(v16747))
  t1265 = (0x8 * extract<7:0>(v16747))
  t1266 = (0x9 * extract<7:0>(v16747))
  t1267 = (0xa * extract<7:0>(v16747))
  t1268 = (0xb * extract<7:0>(v16747))
  t1269 = (0xc * extract<7:0>(v16747))
  t1270 = (0xd * extract<7:0>(v16747))
  t1271 = (0xe * extract<7:0>(v16747))
  t1272 = (0xf * extract<7:0>(v16747))
  t1273 = (0x10 * extract<7:0>(v16747))
  t1274 = (0x11 * extract<7:0>(v16747))
  t1275 = (0x12 * extract<7:0>(v16747))
  t1276 = (0x13 * extract<7:0>(v16747))
  t1277 = (0x14 * extract<7:0>(v16747))
  t1278 = (0x15 * extract<7:0>(v16747))
  t1279 = (0x16 * extract<7:0>(v16747))
  t1280 = (0x17 * extract<7:0>(v16747))
  t1281 = (0x18 * extract<7:0>(v16747))
  t1282 = (0x19 * extract<7:0>(v16747))
  t1283 = (0x1a * extract<7:0>(v16747))
  t1284 = (0x1b * extract<7:0>(v16747))
  t1285 = (0x1c * extract<7:0>(v16747))
  t1286 = (0x1d * extract<7:0>(v16747))
  t1287 = (0x1e * extract<7:0>(v16747))
  t1288 = (0x1f * extract<7:0>(v16747))
  t1289 = (0x20 * extract<7:0>(v16747))
  t1290 = (0x21 * extract<7:0>(v16747))
  t1291 = (0x22 * extract<7:0>(v16747))
  t1292 = (0x23 * extract<7:0>(v16747))
  t1293 = (0x24 * extract<7:0>(v16747))
  t1294 = (0x25 * extract<7:0>(v16747))
  t1295 = (0x26 * extract<7:0>(v16747))
  t1296 = (0x27 * extract<7:0>(v16747))
  t1297 = (0x28 * extract<7:0>(v16747))
  t1298 = (0x29 * extract<7:0>(v16747))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410b267b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142615a73: mov rbp, rsp
    rbp = v2770;

    // 0x142615a7d: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142615a85: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x142615aa1: mov rsi, rcx
    rsi = v2807;

    // 0x142615add: mov r9, r8
    r9 = v2868;

    // 0x142615af4: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x142615b09: setb bl
    rbx = t1;

    // 0x142615b0f: or bl, r9b
    rbx = t2;

    // 0x142615b12: mov r14, r9
    r14 = v2870;

    // 0x142615b19: imul rdi, r8
    rdi = v2827;

    // 0x142615b3d: mov r15, r9
    r15 = v2962;

    // 0x142615b47: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x142615b53: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x142615b64: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x142615b70: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142615b7f: mov r9, qword ptr [r12 + 0xe8]
    r9 = v2051;

    // 0x142615b8e: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x142615bac: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2057;

    // 0x142615bc3: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x142615bcf: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x142615bde: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x142615c18: imul r9, r8
    r9 = v3162;

    // 0x142615c6e: mov rdx, r15
    rdx = v3250;

    // 0x142615c78: sub rdx, rbx
    rdx = t3;

    // 0x142615c7b: sub rdx, rcx
    rdx = t4;

    // 0x142615c88: add r9, rdx
    r9 = t5;

    // 0x142615c98: add rcx, rbx
    rcx = t6;

    // 0x142615c9b: add rcx, r9
    rcx = v3306;

    // 0x142615cb3: mov rcx, rbx
    rcx = v3076;

    // 0x142615cb6: sub rcx, r15
    rcx = t7;

    // 0x142615cc6: add rdx, rcx
    rdx = t8;

    // 0x142615cd3: add r9, rdx
    r9 = t9;

    // 0x142615cd6: imul r9, r11
    r9 = v3366;

    // 0x142615ce7: add rdx, rcx
    rdx = t10;

    // 0x142615cea: sub rdx, r9
    rdx = t11;

    // 0x142615cf7: add r10, rdx
    r10 = t12;

    // 0x142615cfa: imul r10, r14
    r10 = v3405;

    // 0x142615cfe: add r10, r9
    r10 = t13;

    // 0x142615d01: lea rdx, [r10 + rbp]
    rdx = t14;

    // 0x142615d05: add rdx, -0x20
    rdx = t15;

    // 0x142615d09: neg r10
    r10 = t16;

    // 0x142615d28: add rdx, rcx
    rdx = t17;

    // 0x142615d35: add r9, rdx
    r9 = t18;

    // 0x142615d45: add rdx, rcx
    rdx = t19;

    // 0x142615d48: imul r9, r11
    r9 = v3479;

    // 0x142615d50: sub rdx, r9
    rdx = t20;

    // 0x142615d5d: add rcx, rdx
    rcx = t21;

    // 0x142615d60: imul rcx, r14
    rcx = v3529;

    // 0x142615d64: add rcx, r9
    rcx = t22;

    // 0x142615d67: lea rdx, [rcx + rbp]
    rdx = t23;

    // 0x142615d6b: add rdx, -0x20
    rdx = t24;

    // 0x142615d6f: neg rcx
    rcx = t25;

    // 0x142615d76: mov r8, rsi
    r8 = v3248;

    // 0x142615d9d: imul rdx, r11
    rdx = v3602;

    // 0x142615ddb: imul r9, r14
    r9 = v3641;

    // 0x142615e10: mov rax, qword ptr [rbp - 0x90]
    rax = v3024;

    // 0x142615e1b: sub rax, r10
    rax = v3753;

    // 0x142615e31: imul rcx, r14
    rcx = v3774;

    // 0x142615e45: add rcx, r10
    rcx = v3799;

    // 0x142615e53: add rax, rcx
    rax = v3821;

    // 0x142615e67: mov r14, qword ptr [rbp - 0x60]
    r14 = v3011;

    // 0x142615e6b: mov r10, r14
    r10 = v3865;

    // 0x142615e6e: xor r10, r9
    r10 = t26;

    // 0x142615e71: imul r10, r9
    r10 = t27;

    // 0x142615e75: mov rdx, r10
    rdx = v3876;

    // 0x142615e78: shr rdx, 0x3c
    rdx = t28;

    // 0x142615e83: mov r11, r10
    r11 = v3876;

    // 0x142615e88: shr r11, cl
    r11 = t29;

    // 0x142615e8b: mov ecx, edx
    rcx = t30;

    // 0x142615e8d: shr r11, cl
    r11 = t31;

    // 0x142615e90: xor r11, r10
    r11 = t32;

    // 0x142615e93: imul r11, r9
    r11 = t33;

    // 0x142615ea1: mov rbx, r14
    rbx = v3865;

    // 0x142615ea4: xor rbx, r10
    rbx = t34;

    // 0x142615ea7: imul rbx, r10
    rbx = t35;

    // 0x142615eab: mov rdx, rbx
    rdx = v3949;

    // 0x142615eae: shr rdx, 0x3c
    rdx = t36;

    // 0x142615eb2: mov r9, rbx
    r9 = v3949;

    // 0x142615eb7: shr r9, cl
    r9 = t37;

    // 0x142615eba: mov ecx, edx
    rcx = t38;

    // 0x142615ebc: shr r9, cl
    r9 = t39;

    // 0x142615ebf: xor r9, rbx
    r9 = t40;

    // 0x142615ec2: imul r9, r10
    r9 = t41;

    // 0x142615ec6: xor r11, r9
    r11 = t42;

    // 0x142615ed3: add r10, r11
    r10 = t43;

    // 0x142615ee0: mov rbx, r14
    rbx = v3865;

    // 0x142615ee3: xor rbx, r11
    rbx = t44;

    // 0x142615ee6: imul rbx, r11
    rbx = t45;

    // 0x142615eea: mov rdx, rbx
    rdx = v4022;

    // 0x142615eed: shr rdx, 0x3c
    rdx = t46;

    // 0x142615ef1: mov r15, rbx
    r15 = v4022;

    // 0x142615ef6: shr r15, cl
    r15 = t47;

    // 0x142615ef9: mov ecx, edx
    rcx = t48;

    // 0x142615efb: shr r15, cl
    r15 = t49;

    // 0x142615efe: xor r15, rbx
    r15 = t50;

    // 0x142615f01: imul r15, r11
    r15 = t51;

    // 0x142615f05: xor r15, r9
    r15 = t52;

    // 0x142615f12: xor r11, r15
    r11 = t53;

    // 0x142615f1f: mov r15, r14
    r15 = v3865;

    // 0x142615f22: xor r15, rbx
    r15 = t54;

    // 0x142615f25: imul r15, rbx
    r15 = t55;

    // 0x142615f29: mov rdx, r15
    rdx = v4094;

    // 0x142615f2c: shr rdx, 0x3c
    rdx = t56;

    // 0x142615f37: mov r12, r15
    r12 = v4094;

    // 0x142615f3c: shr r12, cl
    r12 = t57;

    // 0x142615f3f: mov ecx, edx
    rcx = t58;

    // 0x142615f41: shr r12, cl
    r12 = t59;

    // 0x142615f44: xor r12, r15
    r12 = t60;

    // 0x142615f47: imul r12, rbx
    r12 = t61;

    // 0x142615f4b: xor r12, r9
    r12 = t62;

    // 0x142615f58: xor rcx, r12
    rcx = t63;

    // 0x142615f68: or rcx, r11
    rcx = t64;

    // 0x142615f6b: sete bl
    rbx = t65;

    // 0x142615f78: mov r15, r14
    r15 = v3865;

    // 0x142615f7b: xor r15, r11
    r15 = t66;

    // 0x142615f7e: imul r15, r11
    r15 = t67;

    // 0x142615f82: mov rdx, r15
    rdx = v4208;

    // 0x142615f85: shr rdx, 0x3c
    rdx = t68;

    // 0x142615f89: mov r12, r15
    r12 = v4208;

    // 0x142615f8e: shr r12, cl
    r12 = t69;

    // 0x142615f91: mov ecx, edx
    rcx = t70;

    // 0x142615f93: shr r12, cl
    r12 = t71;

    // 0x142615f96: xor r12, r15
    r12 = t72;

    // 0x142615f99: imul r12, r11
    r12 = t73;

    // 0x142615f9d: xor r12, r9
    r12 = t74;

    // 0x142615fb2: sete al
    rax = t75;

    // 0x142615fb5: and eax, ebx
    rax = t76;

    // 0x142615fb7: mov r14, rax
    r14 = v4275;

    // 0x142615fcb: mov rbx, rdi
    rbx = v3009;

    // 0x142615fd5: mov rdx, rbx
    rdx = v4306;

    // 0x142615fe3: mov r11, rbx
    r11 = v4306;

    // 0x142615ffd: mov r12, rdi
    r12 = v3009;

    // 0x142616007: mov rdx, r12
    rdx = v4374;

    // 0x14261600e: mov rbx, r12
    rbx = v4374;

    // 0x142616033: mov r15, rdi
    r15 = v3009;

    // 0x14261603d: mov rdx, r15
    rdx = v4440;

    // 0x142616044: mov r12, r15
    r12 = v4440;

    // 0x14261604e: shr r12, cl
    r12 = v4457;

    // 0x14261605e: mov rsi, rcx
    rsi = v4475;

    // 0x142616086: imul r10, r14
    r10 = t77;

    // 0x14261608a: mov r8, r13
    r8 = v2794;

    // 0x142616099: mov r14, qword ptr [rbp - 0x10]
    r14 = v2889;

    // 0x1426160ae: sub r9, r10
    r9 = t78;

    // 0x1426160b1: imul r9, rcx
    r9 = v4576;

    // 0x1426160b5: mov rcx, rsi
    rcx = v4482;

    // 0x1426160c8: mov r12, rdi
    r12 = v3009;

    // 0x1426160d2: mov rdx, r12
    rdx = v4610;

    // 0x1426160d9: mov r13, r12
    r13 = v4610;

    // 0x1426160ed: mov rcx, r14
    rcx = v4554;

    // 0x142616116: mov r15, rdx
    r15 = v4696;

    // 0x14261612e: mov rdx, rdi
    rdx = v4725;

    // 0x142616135: mov rbx, rdi
    rbx = v4725;

    // 0x14261614c: add r9, r10
    r9 = t79;

    // 0x14261614f: sub rbx, r9
    rbx = t80;

    // 0x14261615c: add r14, rbx
    r14 = t81;

    // 0x142616163: add r14, r9
    r14 = v4776;

    // 0x142616170: mov r9, qword ptr [rbp - 0x50]
    r9 = v3573;

    // 0x142616174: mov rdi, r9
    rdi = v4816;

    // 0x142616177: xor rdi, rsi
    rdi = v4814;

    // 0x14261617e: mov rdx, rdi
    rdx = v4827;

    // 0x142616190: mov r15, rdi
    r15 = v4827;

    // 0x1426161ae: mov rdi, r9
    rdi = v4816;

    // 0x1426161b1: mov r11, r9
    r11 = v4816;

    // 0x1426161b4: xor rdi, rsi
    rdi = v4899;

    // 0x1426161bb: mov rdx, rdi
    rdx = v4912;

    // 0x1426161c2: mov r9, rdi
    r9 = v4912;

    // 0x1426161d9: mov r10, qword ptr [rbp - 0x58]
    r10 = v2927;

    // 0x1426161ea: sub r12, r14
    r12 = t82;

    // 0x1426161f4: imul r12, rcx
    r12 = v4969;

    // 0x14261621c: mov rdi, r11
    rdi = v4903;

    // 0x14261621f: xor rdi, rsi
    rdi = v5029;

    // 0x142616226: mov rdx, rdi
    rdx = v5040;

    // 0x14261622d: mov r9, rdi
    r9 = v5040;

    // 0x14261626a: mov r9, r11
    r9 = v4903;

    // 0x14261626d: mov r8, r11
    r8 = v4903;

    // 0x142616270: xor r9, rdi
    r9 = v5128;

    // 0x142616277: mov rdx, r9
    rdx = v5141;

    // 0x14261627e: mov r11, r9
    r11 = v5141;

    // 0x1426162b6: mov r11, r8
    r11 = v5132;

    // 0x1426162b9: xor r11, r9
    r11 = v5220;

    // 0x1426162c0: mov rdx, r11
    rdx = v5231;

    // 0x1426162c7: mov r8, r11
    r8 = v5231;

    // 0x1426162ef: mov rax, r8
    rax = v5302;

    // 0x1426162f2: sub rax, r14
    rax = t83;

    // 0x1426162fc: sub rax, r12
    rax = t84;

    // 0x1426162ff: mov r13, r12
    r13 = v4990;

    // 0x142616313: add r15, rax
    r15 = t85;

    // 0x142616320: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3091;

    // 0x142616324: mov r9, rdi
    r9 = v5374;

    // 0x142616327: xor r9, rsi
    r9 = t86;

    // 0x14261632a: imul r9, rsi
    r9 = t87;

    // 0x14261632e: mov rdx, r9
    rdx = v5385;

    // 0x142616331: shr rdx, 0x3c
    rdx = t88;

    // 0x142616335: mov r8, qword ptr [rbp - 0x38]
    r8 = v4537;

    // 0x142616340: mov r12, r9
    r12 = v5385;

    // 0x142616345: shr r12, cl
    r12 = t89;

    // 0x142616348: mov ecx, edx
    rcx = t90;

    // 0x14261634a: shr r12, cl
    r12 = t91;

    // 0x14261634d: xor r12, r9
    r12 = t92;

    // 0x14261635a: mov rbx, rdi
    rbx = v5374;

    // 0x14261635d: mov r10, rdi
    r10 = v5374;

    // 0x142616360: xor rbx, r11
    rbx = t93;

    // 0x142616363: imul rbx, r11
    rbx = t94;

    // 0x142616367: mov rdx, rbx
    rdx = v5458;

    // 0x14261636a: shr rdx, 0x3c
    rdx = t95;

    // 0x14261636e: mov r9, rbx
    r9 = v5458;

    // 0x142616373: shr r9, cl
    r9 = t96;

    // 0x142616376: mov ecx, edx
    rcx = t97;

    // 0x142616378: shr r9, cl
    r9 = t98;

    // 0x14261637b: imul r12, rsi
    r12 = t99;

    // 0x14261637f: xor r9, rbx
    r9 = t100;

    // 0x142616382: imul r9, r11
    r9 = t101;

    // 0x14261638e: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3571;

    // 0x142616398: lea rsi, [r15 + r13]
    rsi = v5349;

    // 0x14261639c: add rsi, r14
    rsi = t102;

    // 0x1426163a9: sub rbx, rsi
    rbx = t103;

    // 0x1426163b7: xor r12, r9
    r12 = t104;

    // 0x1426163ca: sete r11b
    r11 = t105;

    // 0x1426163d8: mov rdx, r10
    rdx = v5449;

    // 0x1426163db: xor rdx, rdi
    rdx = t106;

    // 0x1426163de: imul rdx, rdi
    rdx = t107;

    // 0x1426163e2: mov r12, rdx
    r12 = v5596;

    // 0x1426163e5: shr r12, 0x3c
    r12 = t108;

    // 0x1426163e9: mov r13, rdx
    r13 = v5596;

    // 0x1426163ee: shr r13, cl
    r13 = t109;

    // 0x1426163f1: mov ecx, r12d
    rcx = t110;

    // 0x1426163f4: shr r13, cl
    r13 = t111;

    // 0x1426163fa: xor r13, rdx
    r13 = t112;

    // 0x1426163fd: imul r13, rdi
    r13 = t113;

    // 0x142616401: xor r13, r9
    r13 = t114;

    // 0x142616414: sete r12b
    r12 = t115;

    // 0x142616422: mov r8, r10
    r8 = v5449;

    // 0x142616425: mov rdi, r10
    rdi = v5449;

    // 0x142616428: xor r8, r14
    r8 = t116;

    // 0x14261642b: imul r8, r14
    r8 = t117;

    // 0x14261642f: mov rdx, r8
    rdx = v5687;

    // 0x142616432: shr rdx, 0x3c
    rdx = t118;

    // 0x142616436: mov r13, r8
    r13 = v5687;

    // 0x14261643b: shr r13, cl
    r13 = t119;

    // 0x14261643e: mov ecx, edx
    rcx = t120;

    // 0x142616440: shr r13, cl
    r13 = t121;

    // 0x142616443: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3697;

    // 0x142616447: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3844;

    // 0x14261644e: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4166;

    // 0x142616459: xor r13, r8
    r13 = t122;

    // 0x14261645c: imul r13, r14
    r13 = t123;

    // 0x142616460: xor r13, r9
    r13 = t124;

    // 0x142616473: sete r8b
    r8 = t125;

    // 0x142616481: mov rdx, rdi
    rdx = v5678;

    // 0x142616484: xor rdx, r10
    rdx = t126;

    // 0x142616487: imul rdx, r10
    rdx = t127;

    // 0x14261648b: mov rdi, rdx
    rdi = v5786;

    // 0x14261648e: shr rdi, 0x3c
    rdi = t128;

    // 0x142616492: mov r13, rdx
    r13 = v5786;

    // 0x142616497: shr r13, cl
    r13 = t129;

    // 0x14261649a: mov ecx, edi
    rcx = t130;

    // 0x14261649c: shr r13, cl
    r13 = t131;

    // 0x14261649f: and r8d, r12d
    r8 = t132;

    // 0x1426164a5: xor r13, rdx
    r13 = t133;

    // 0x1426164a8: imul r13, r10
    r13 = t134;

    // 0x1426164ac: xor r13, r9
    r13 = t135;

    // 0x1426164af: mov rax, r13
    rax = v5846;

    // 0x1426164b2: sub rax, qword ptr [rbp - 0x98]
    rax = t136;

    // 0x1426164b9: sub rax, qword ptr [rbp - 0xa0]
    rax = t137;

    // 0x1426164c0: sub rax, r15
    rax = v5863;

    // 0x1426164c3: sub rax, rbx
    rax = v5871;

    // 0x1426164d0: add rcx, rax
    rcx = t138;

    // 0x1426164d3: add rsi, qword ptr [rbp - 0x80]
    rsi = t139;

    // 0x1426164d7: add rsi, rbx
    rsi = v5897;

    // 0x1426164e4: add rax, rsi
    rax = t140;

    // 0x1426164eb: add rax, rcx
    rax = v5915;

    // 0x1426164fc: mov r15, qword ptr [rbp - 0x38]
    r15 = v4537;

    // 0x142616503: mov rax, qword ptr [rbp - 0xf8]
    rax = v2983;

    // 0x14261650a: sub rcx, rax
    rcx = t141;

    // 0x142616517: add rdx, rcx
    rdx = t142;

    // 0x14261651a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4696;

    // 0x14261651e: or rcx, qword ptr [rbp - 0x78]
    rcx = v4556;

    // 0x142616522: imul rdx, rcx
    rdx = v5969;

    // 0x142616526: add rax, rdx
    rax = t143;

    // 0x142616529: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3324;

    // 0x142616530: sub rbx, rax
    rbx = t144;

    // 0x142616533: mov rdi, rax
    rdi = v5990;

    // 0x142616536: mov r9, qword ptr [rbp - 0x48]
    r9 = v4977;

    // 0x14261653a: imul rbx, r9
    rbx = v6000;

    // 0x14261653e: add rdx, rbx
    rdx = t145;

    // 0x142616541: neg rdx
    rdx = t146;

    // 0x142616544: mov r11, qword ptr [rbp - 0x10]
    r11 = v5273;

    // 0x14261654c: mov rsi, r8
    rsi = v5828;

    // 0x14261654f: mov r14, qword ptr [rbp - 0x40]
    r14 = v5542;

    // 0x142616553: or rsi, r14
    rsi = v6040;

    // 0x142616556: mov rax, qword ptr [rbp - 0x60]
    rax = v3011;

    // 0x14261655a: sub rax, rdi
    rax = t147;

    // 0x14261655d: sub rax, rbx
    rax = t148;

    // 0x142616560: sub rax, rdx
    rax = v6059;

    // 0x142616567: add rbx, rdi
    rbx = t149;

    // 0x14261656a: add rbx, rdx
    rbx = v6079;

    // 0x14261656d: add rbx, rax
    rbx = v6087;

    // 0x142616570: mov rax, qword ptr [rbp - 0x108]
    rax = v2996;

    // 0x142616577: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2962;

    // 0x14261657e: sub rdx, rax
    rdx = t150;

    // 0x142616581: imul rdx, rcx
    rdx = v6107;

    // 0x142616585: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3573;

    // 0x142616589: sub rsi, rax
    rsi = t151;

    // 0x14261658c: sub rsi, rdx
    rsi = t152;

    // 0x14261658f: imul rsi, r9
    rsi = v6129;

    // 0x142616593: add rsi, rdx
    rsi = t153;

    // 0x1426165a0: imul r10, rax
    r10 = t154;

    // 0x1426165a4: lea rdx, [rsi + rax]
    rdx = t155;

    // 0x1426165a8: mov rcx, r11
    rcx = v6032;

    // 0x1426165ab: or rcx, r14
    rcx = v6040;

    // 0x1426165ae: sub r10, rsi
    r10 = t156;

    // 0x1426165b1: neg rsi
    rsi = t157;

    // 0x1426165b8: add rdx, rsi
    rdx = v6155;

    // 0x1426165bb: sub r10, rsi
    r10 = v6166;

    // 0x1426165c2: add r10, rdx
    r10 = v6186;

    // 0x1426165d2: mov r12, qword ptr [rbp - 0xb8]
    r12 = v4672;

    // 0x1426165ea: sub rsi, qword ptr [rbp - 0x88]
    rsi = t158;

    // 0x1426165f1: mov r14, qword ptr [rbp - 0x110]
    r14 = v3037;

    // 0x1426165f8: lea r9, [rsi + r14]
    r9 = t159;

    // 0x1426165fc: sub r9, rdx
    r9 = t160;

    // 0x1426165ff: mov al, byte ptr [rbp - 1]
    rax = t161;

    // 0x142616602: mov edi, eax
    rdi = t162;

    // 0x142616608: or dil, r15b
    rdi = t163;

    // 0x142616612: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x142616619: mov r11, qword ptr [rbp - 0x18]
    r11 = v5927;

    // 0x14261662b: setne bl
    rbx = t164;

    // 0x14261662e: or bl, r15b
    rbx = t164;

    // 0x142616631: and bl, dil
    rbx = t165;

    // 0x142616634: or al, byte ptr [rbp - 3]
    rax = t161;

    // 0x142616641: mov r11, qword ptr [rbp - 0x48]
    r11 = v4977;

    // 0x142616645: or rdi, r11
    rdi = v6346;

    // 0x142616648: or rdi, rcx
    rdi = v6348;

    // 0x14261664b: imul rdi, r9
    rdi = v6246;

    // 0x142616659: imul rcx, r14
    rcx = t166;

    // 0x14261665d: add rcx, rsi
    rcx = t167;

    // 0x142616660: sub rcx, rdx
    rcx = t168;

    // 0x142616663: add rdx, qword ptr [rbp - 0x88]
    rdx = t169;

    // 0x14261666a: sub rcx, rdi
    rcx = t170;

    // 0x14261666d: add rdx, rdi
    rdx = t171;

    // 0x14261667a: add rsi, rdx
    rsi = t172;

    // 0x142616681: add rsi, rcx
    rsi = v6414;

    // 0x142616696: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3050;

    // 0x1426166a5: add rcx, rdx
    rcx = v6447;

    // 0x1426166ba: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3063;

    // 0x1426166c9: add rcx, rdx
    rcx = v6478;

    // 0x1426166de: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3078;

    // 0x1426166ed: add rcx, rdx
    rcx = v6509;

    // 0x142616702: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3091;

    // 0x142616706: imul rcx, rdx
    rcx = t173;

    // 0x14261670e: add rcx, rdx
    rcx = v6540;

    // 0x142616719: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3117;

    // 0x142616720: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3447;

    // 0x142616727: sub rcx, rdx
    rcx = v6569;

    // 0x14261672a: mov r14, qword ptr [rbp - 0x10]
    r14 = v5273;

    // 0x142616735: add r10, rdx
    r10 = v6571;

    // 0x142616742: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3104;

    // 0x142616749: imul rcx, rdx
    rcx = t174;

    // 0x14261674d: sub rdx, r10
    rdx = v6604;

    // 0x142616750: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5542;

    // 0x142616758: sub rcx, r10
    rcx = v6606;

    // 0x14261675b: sub rcx, rdx
    rcx = v6624;

    // 0x14261675e: add rdx, r10
    rdx = v6594;

    // 0x142616765: add rdx, rcx
    rdx = v6648;

    // 0x14261677a: mov r9, qword ptr [rbp - 0x80]
    r9 = v2891;

    // 0x1426167d5: add rdx, r13
    rdx = t175;

    // 0x1426167d8: mov edi, edx
    rdi = t176;

    // 0x1426167da: sub edi, ecx
    rdi = t176;

    // 0x1426167dc: add edi, esi
    rdi = t177;

    // 0x1426167ff: shr rdx, 0x20
    rdx = t178;

    // 0x142616803: sub edx, ecx
    rdx = t179;

    // 0x142616829: mov rax, qword ptr [rbp - 0xe8]
    rax = v4275;

    // 0x142616830: imul rcx, rax
    rcx = t180;

    // 0x14261683e: imul rsi, rax
    rsi = t181;

    // 0x14261684c: add rdx, rsi
    rdx = t182;

    // 0x14261684f: imul rdx, qword ptr [rbp - 0x78]
    rdx = v6920;

    // 0x142616854: sub rsi, rdx
    rsi = t183;

    // 0x142616861: add rdi, rsi
    rdi = t184;

    // 0x142616869: sub rsi, rdi
    rsi = v6932;

    // 0x142616876: add r9, rsi
    r9 = t185;

    // 0x142616879: imul r9, r11
    r9 = v6964;

    // 0x14261687d: sub rsi, r9
    rsi = t186;

    // 0x14261688a: add r10, rsi
    r10 = t187;

    // 0x142616891: sub rsi, r10
    rsi = v6976;

    // 0x14261689e: add r11, rsi
    r11 = t188;

    // 0x1426168a5: sub rsi, r11
    rsi = v6998;

    // 0x1426168b2: add rbx, rsi
    rbx = t189;

    // 0x1426168b9: add rcx, qword ptr [rbp - 0x90]
    rcx = t190;

    // 0x1426168c0: add rcx, rdx
    rcx = t191;

    // 0x1426168c3: add rcx, rdi
    rcx = v7050;

    // 0x1426168c6: add rcx, r9
    rcx = t192;

    // 0x1426168c9: add rcx, r10
    rcx = v7066;

    // 0x1426168cc: add rcx, r11
    rcx = v7074;

    // 0x1426168cf: add rcx, rbx
    rcx = v7082;

    // 0x1426168dc: add rdx, rcx
    rdx = t193;

    // 0x1426168df: add rdx, qword ptr [rbp - 0x18]
    rdx = t194;

    // 0x1426168ea: pop rbp
    rbp = v2057;

    // 0x14046bf6d: mov rsp, r12
    rsp = v6275;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6095;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6206;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6426;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6457;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v6488;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6519;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6550;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6652;

    // 0x14019c490: mov rsi, r8
    rsi = v7148;

    // 0x14019c493: mov rdi, rcx
    rdi = v7142;

    // 0x14019c496: shl rsi, 7
    rsi = t195;

    // 0x14019c49a: or rsi, rdx
    rsi = v7328;

    // 0x14019c4a7: mov r14, rsi
    r14 = v7335;

    // 0x14019c4aa: imul r14, rax
    r14 = t196;

    // 0x14019c4ae: mov rdx, r14
    rdx = v7346;

    // 0x14019c4b1: shr rdx, 0x20
    rdx = t197;

    // 0x14019c4b5: mov rcx, r14
    rcx = v7346;

    // 0x14019c4b8: shr rcx, 0x3c
    rcx = t198;

    // 0x14019c4bc: shr rdx, cl
    rdx = t199;

    // 0x14019c60d: pop rbx
    rbx = v7192;

    // 0x14019c60e: pop rbp
    rbp = v7184;

    // 0x14019c60f: pop rdi
    rdi = v7194;

    // 0x14019c610: pop rsi
    rsi = v7162;

    // 0x14019c611: pop r12
    r12 = v7152;

    // 0x14019c613: pop r13
    r13 = v7176;

    // 0x14019c615: pop r14
    r14 = v7154;

    // 0x14019c617: pop r15
    r15 = v7178;

    // 0x14038d0ae: pop rax
    rax = v7342;

    // 0x14038d0c9: pop rax
    rax = v7638;

    // 0x14038d18b: pop rbx
    rbx = v7391;

    // 0x14038d18c: pop rax
    rax = v7685;

    // 0x1427d900c: mov rax, qword ptr [r12]
    rax = v8034;

    // 0x14116b1c5: mov rbp, rsp
    rbp = v8166;

    // 0x14116b1cf: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v8127;

    // 0x14116b20b: mov r11, rdx
    r11 = v8235;

    // 0x14116b21b: setb sil
    rsi = t200;

    // 0x14116b235: mov r9, rdx
    r9 = v8272;

    // 0x14116b238: mov rdx, qword ptr [r12 + 0x120]
    rdx = v7394;

    // 0x14116b25b: mov rax, rdx
    rax = v8276;

    // 0x14116b25e: sub rax, r15
    rax = t201;

    // 0x14116b26e: add rcx, rax
    rcx = t202;

    // 0x14116b27b: add rdi, rcx
    rdi = t203;

    // 0x14116b28f: mov ecx, esi
    rcx = t204;

    // 0x14116b291: or cl, r9b
    rcx = t205;

    // 0x14116b294: mov rsi, rdx
    rsi = v8276;

    // 0x14116b297: mov r8, rdx
    r8 = v8276;

    // 0x14116b2a1: neg rsi
    rsi = t206;

    // 0x14116b2ab: sub rsi, rbx
    rsi = t207;

    // 0x14116b2bb: add rdx, rsi
    rdx = t208;

    // 0x14116b2c1: imul rdx, rcx
    rdx = v8418;

    // 0x14116b2d2: add rdi, rsi
    rdi = t209;

    // 0x14116b2d5: mov rsi, qword ptr [r12 + 0x50]
    rsi = v7409;

    // 0x14116b2eb: imul rcx, rsi
    rcx = t210;

    // 0x14116b2ef: add rdi, rcx
    rdi = t211;

    // 0x14116b2f2: sub rdi, rdx
    rdi = t212;

    // 0x14116b2ff: add rsi, rdi
    rsi = t213;

    // 0x14116b302: add rbx, r8
    rbx = t214;

    // 0x14116b305: add rbx, rdx
    rbx = t215;

    // 0x14116b30c: add rbx, rsi
    rbx = v8509;

    // 0x14116b31c: add rsi, rax
    rsi = t216;

    // 0x14116b329: add rdx, rsi
    rdx = t217;

    // 0x14116b339: add rsi, rax
    rsi = t218;

    // 0x14116b33c: mov rdi, r11
    rdi = v8237;

    // 0x14116b343: imul rdx, r11
    rdx = v8548;

    // 0x14116b347: sub rsi, rdx
    rsi = t219;

    // 0x14116b354: add rax, rsi
    rax = t220;

    // 0x14116b357: sub rcx, r15
    rcx = t221;

    // 0x14116b35a: mov rsi, r10
    rsi = v8295;

    // 0x14116b372: add r11, rcx
    r11 = t222;

    // 0x14116b375: sub r11, rdx
    r11 = t223;

    // 0x14116b378: lea rcx, [rdx + r15]
    rcx = t224;

    // 0x14116b37c: imul rax, r9
    rax = v8600;

    // 0x14116b380: add rcx, rax
    rcx = t225;

    // 0x14116b387: sub r11, rax
    r11 = t226;

    // 0x14116b394: add rax, r11
    rax = t227;

    // 0x14116b39b: mov rax, qword ptr [r12 + 0xa8]
    rax = v7672;

    // 0x14116b3d3: imul rdx, rdi
    rdx = v8741;

    // 0x14116b3eb: imul r8, r9
    r8 = v8780;

    // 0x14116b40c: mov rsi, r14
    rsi = v8188;

    // 0x14116b426: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v7747;

    // 0x14116b445: imul rdx, r9
    rdx = v8852;

    // 0x14116b453: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v8112;

    // 0x14116b46c: mov r11, r14
    r11 = v8914;

    // 0x14116b476: mov rdx, r11
    rdx = v8938;

    // 0x14116b483: mov r15, r11
    r15 = v8938;

    // 0x14116b490: xor r15, r11
    r15 = v8938;

    // 0x14116b49d: mov r13, r14
    r13 = v8914;

    // 0x14116b4a7: mov rdx, r13
    rdx = v9006;

    // 0x14116b4ae: mov rdi, r13
    rdi = v9006;

    // 0x14116b4c9: mov r11, r14
    r11 = v8914;

    // 0x14116b4d3: mov rsi, r11
    rsi = v9054;

    // 0x14116b4da: mov rdx, r11
    rdx = v9054;

    // 0x14116b4e7: xor rdi, r13
    rdi = v9006;

    // 0x14116b4f9: mov r11, qword ptr [rbp - 0x40]
    r11 = v8328;

    // 0x14116b501: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8693;

    // 0x14116b56b: mov r12, r14
    r12 = v8914;

    // 0x14116b575: mov rdx, r12
    rdx = v9273;

    // 0x14116b57c: mov rdi, r12
    rdi = v9273;

    // 0x14116b589: xor rdi, r12
    rdi = v9273;

    // 0x14116b5c0: mov rdx, r14
    rdx = v9369;

    // 0x14116b5c7: mov rdi, r14
    rdi = v9369;

    // 0x14116b5d1: shr rdi, cl
    rdi = v9386;

    // 0x14116b5fc: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8030;

    // 0x14116b603: mov rsi, qword ptr [rcx]
    rsi = v8067;

    // 0x14116b60d: mov rsi, qword ptr [rcx + 8]
    rsi = v7361;

    // 0x14116b618: mov rsi, qword ptr [rcx + 0x30]
    rsi = v7148;

    // 0x14116b620: mov rsi, qword ptr [rcx + 0x48]
    rsi = v7403;

    // 0x14116b62b: mov rsi, qword ptr [rcx + 0x88]
    rsi = v7400;

    // 0x14116b636: mov rsi, qword ptr [rcx + 0xe8]
    rsi = v7172;

    // 0x14116b644: mov r9, qword ptr [rcx + 0xf0]
    r9 = v7763;

    // 0x14116b64b: mov rsi, qword ptr [rcx + 0xf8]
    rsi = v7406;

    // 0x14116b659: mov rsi, qword ptr [rcx + 0x108]
    rsi = v7180;

    // 0x14116b667: mov rsi, qword ptr [rcx + 0x128]
    rsi = v7186;

    // 0x14116b675: mov rsi, qword ptr [rcx + 0x150]
    rsi = v7760;

    // 0x14116b69f: mov rsi, qword ptr [rcx + 0x170]
    rsi = v7368;

    // 0x14116b6ad: mov rsi, qword ptr [rcx + 0x198]
    rsi = v8086;

    // 0x14116b6bb: mov rcx, qword ptr [rcx + 0x1a0]
    rcx = v8099;

    // 0x14116b6d0: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8618;

    // 0x14116b6d4: mov rcx, qword ptr [rcx + rsi]
    rcx = v4166;

    // 0x14116b6dc: mov rcx, qword ptr [r11 + rsi]
    rcx = v4166;

    // 0x14116b6ea: mov r12, rdx
    r12 = v9692;

    // 0x14116b6f7: mov r15, r9
    r15 = v9543;

    // 0x14116b701: mov rdx, r15
    rdx = v9707;

    // 0x14116b708: mov r14, r15
    r14 = v9707;

    // 0x14116b71f: mov rcx, qword ptr [rcx + rbx]
    rcx = v4166;

    // 0x14116b734: mov rdi, r9
    rdi = v9543;

    // 0x14116b73e: mov rdx, rdi
    rdx = v9766;

    // 0x14116b745: mov r8, rdi
    r8 = v9766;

    // 0x14116b752: xor r14, r15
    r14 = v9707;

    // 0x14116b759: xor r8, rdi
    r8 = v9766;

    // 0x14116b78a: mov rdi, r9
    rdi = v9543;

    // 0x14116b794: mov rdx, rdi
    rdx = v9879;

    // 0x14116b79b: mov rbx, rdi
    rbx = v9879;

    // 0x14116b7a8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8664;

    // 0x14116b7ac: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9128;

    // 0x14116b7b4: xor rbx, rdi
    rbx = v9879;

    // 0x14116b7c8: mov rdi, r9
    rdi = v9543;

    // 0x14116b7d2: mov rdx, rdi
    rdx = v9947;

    // 0x14116b7d9: mov r9, rdi
    r9 = v9947;

    // 0x14116b827: mov r10, r14
    r10 = v9916;

    // 0x14116b82a: xor r10, r8
    r10 = v10050;

    // 0x14116b831: mov rdx, r10
    rdx = v10061;

    // 0x14116b838: mov r15, qword ptr [rbp - 0x98]
    r15 = v8188;

    // 0x14116b846: mov rdi, r10
    rdi = v10061;

    // 0x14116b867: mov rbx, r14
    rbx = v9916;

    // 0x14116b86a: xor rbx, r9
    rbx = v10131;

    // 0x14116b871: mov rdx, rbx
    rdx = v10142;

    // 0x14116b878: mov rsi, rbx
    rsi = v10142;

    // 0x14116b8a0: mov r9, r14
    r9 = v9916;

    // 0x14116b8a3: xor r9, r8
    r9 = v10204;

    // 0x14116b8aa: mov rdx, r9
    rdx = v10215;

    // 0x14116b8b1: mov r10, r9
    r10 = v10215;

    // 0x14116b8cb: xor r10, r9
    r10 = v10215;

    // 0x14116b8e2: mov r11, qword ptr [rbp - 0x30]
    r11 = v9207;

    // 0x14116b8ea: mov rdi, r15
    rdi = v10074;

    // 0x14116b8f8: mov r12, r15
    r12 = v10074;

    // 0x14116b8fb: mov r15, qword ptr [rbp - 0x18]
    r15 = v8237;

    // 0x14116b910: sub rdi, r11
    rdi = v10329;

    // 0x14116b913: imul rdi, r8
    rdi = v10331;

    // 0x14116b92b: mov r9, r14
    r9 = v9916;

    // 0x14116b92e: xor r9, r8
    r9 = v10352;

    // 0x14116b935: mov rdx, r9
    rdx = v10374;

    // 0x14116b93c: mov r10, r9
    r10 = v10374;

    // 0x14116b950: mov r8, r15
    r8 = v10309;

    // 0x14116b974: mov r10, rdx
    r10 = v10450;

    // 0x14116b985: mov r9, r14
    r9 = v9916;

    // 0x14116b988: xor r9, r8
    r9 = v10470;

    // 0x14116b98f: mov rdx, r9
    rdx = v10481;

    // 0x14116b996: mov rbx, r9
    rbx = v10481;

    // 0x14116b9b4: add rdi, r11
    rdi = v10339;

    // 0x14116b9b7: mov rax, rbx
    rax = v10525;

    // 0x14116b9ce: add r13, rdi
    r13 = v10543;

    // 0x14116b9db: mov r10, qword ptr [rbp - 0x48]
    r10 = v8449;

    // 0x14116b9df: mov r8, r10
    r8 = v10585;

    // 0x14116b9e2: xor r8, rsi
    r8 = t228;

    // 0x14116b9e5: imul r8, rsi
    r8 = t229;

    // 0x14116b9e9: mov rdx, r8
    rdx = v10596;

    // 0x14116b9ec: shr rdx, 0x3c
    rdx = t230;

    // 0x14116b9f7: mov rdi, r8
    rdi = v10596;

    // 0x14116b9fc: shr rdi, cl
    rdi = t231;

    // 0x14116b9ff: mov ecx, edx
    rcx = t232;

    // 0x14116ba01: shr rdi, cl
    rdi = t233;

    // 0x14116ba04: xor rdi, r8
    rdi = t234;

    // 0x14116ba07: imul rdi, rsi
    rdi = t235;

    // 0x14116ba15: mov r8, r10
    r8 = v10585;

    // 0x14116ba18: mov r9, r10
    r9 = v10585;

    // 0x14116ba1b: xor r8, rsi
    r8 = t236;

    // 0x14116ba1e: imul r8, rsi
    r8 = t237;

    // 0x14116ba22: mov rdx, r8
    rdx = v10671;

    // 0x14116ba25: shr rdx, 0x3c
    rdx = t238;

    // 0x14116ba29: mov r10, r8
    r10 = v10671;

    // 0x14116ba2e: shr r10, cl
    r10 = t239;

    // 0x14116ba31: mov ecx, edx
    rcx = t240;

    // 0x14116ba33: shr r10, cl
    r10 = t241;

    // 0x14116ba36: xor r10, r8
    r10 = t242;

    // 0x14116ba39: imul r10, rsi
    r10 = t243;

    // 0x14116ba3d: xor r10, rdi
    r10 = t244;

    // 0x14116ba4a: xor r8, r10
    r8 = t245;

    // 0x14116ba57: mov r10, r9
    r10 = v10662;

    // 0x14116ba5a: xor r10, rsi
    r10 = t246;

    // 0x14116ba5d: imul r10, rsi
    r10 = t247;

    // 0x14116ba61: mov rdx, r10
    rdx = v10743;

    // 0x14116ba64: shr rdx, 0x3c
    rdx = t248;

    // 0x14116ba68: mov r11, r10
    r11 = v10743;

    // 0x14116ba6d: shr r11, cl
    r11 = t249;

    // 0x14116ba70: mov ecx, edx
    rcx = t250;

    // 0x14116ba72: shr r11, cl
    r11 = t251;

    // 0x14116ba75: xor r11, r10
    r11 = t252;

    // 0x14116ba78: imul r11, rsi
    r11 = t253;

    // 0x14116ba7c: xor r11, rdi
    r11 = t254;

    // 0x14116ba89: xor rcx, r11
    rcx = t255;

    // 0x14116ba8f: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8274;

    // 0x14116baaa: imul r10, rdx
    r10 = v10817;

    // 0x14116baae: mov r14, r10
    r14 = v10838;

    // 0x14116bab1: or rcx, r8
    rcx = t256;

    // 0x14116bab4: sete bl
    rbx = t257;

    // 0x14116bac1: mov r10, r9
    r10 = v10662;

    // 0x14116bac4: xor r10, r8
    r10 = t258;

    // 0x14116bac7: imul r10, r8
    r10 = t259;

    // 0x14116bacb: mov rdx, r10
    rdx = v10864;

    // 0x14116bace: shr rdx, 0x3c
    rdx = t260;

    // 0x14116bad2: mov r11, r10
    r11 = v10864;

    // 0x14116bad7: shr r11, cl
    r11 = t261;

    // 0x14116bada: mov ecx, edx
    rcx = t262;

    // 0x14116badc: shr r11, cl
    r11 = t263;

    // 0x14116badf: and bl, sil
    rbx = t264;

    // 0x14116bae2: xor r11, r10
    r11 = t265;

    // 0x14116bae5: imul r11, r8
    r11 = t266;

    // 0x14116bae9: xor r11, rdi
    r11 = t267;

    // 0x14116bafb: sete dl
    rdx = t268;

    // 0x14116bafe: mov rsi, rdx
    rsi = v10940;

    // 0x14116bb0b: mov r10, r9
    r10 = v10662;

    // 0x14116bb0e: xor r10, r8
    r10 = t269;

    // 0x14116bb11: imul r10, r8
    r10 = t270;

    // 0x14116bb15: mov rdx, r10
    rdx = v10955;

    // 0x14116bb18: shr rdx, 0x3c
    rdx = t271;

    // 0x14116bb1c: mov r11, r10
    r11 = v10955;

    // 0x14116bb21: shr r11, cl
    r11 = t272;

    // 0x14116bb24: mov ecx, edx
    rcx = t273;

    // 0x14116bb26: shr r11, cl
    r11 = t274;

    // 0x14116bb29: movzx eax, bl
    rax = t275;

    // 0x14116bb2c: and esi, eax
    rsi = t276;

    // 0x14116bb32: xor r11, r10
    r11 = t277;

    // 0x14116bb35: imul r11, r8
    r11 = t278;

    // 0x14116bb39: xor r11, rdi
    r11 = t279;

    // 0x14116bb43: mov rax, r11
    rax = v11023;

    // 0x14116bb46: sub rax, r13
    rax = t280;

    // 0x14116bb49: sub rax, r14
    rax = t281;

    // 0x14116bb4c: mov rdi, r14
    rdi = v10842;

    // 0x14116bb5d: add r9, rax
    r9 = t282;

    // 0x14116bb6a: mov r15, qword ptr [rbp - 0xa0]
    r15 = v9558;

    // 0x14116bb71: mov r11, r15
    r11 = v11084;

    // 0x14116bb74: xor r11, r10
    r11 = v11082;

    // 0x14116bb7b: mov rdx, r11
    rdx = v11095;

    // 0x14116bb82: mov rsi, r12
    rsi = v10307;

    // 0x14116bb8b: mov r8, r11
    r8 = v11095;

    // 0x14116bba5: mov r14, r15
    r14 = v11084;

    // 0x14116bba8: xor r14, rbx
    r14 = v11154;

    // 0x14116bbaf: mov rdx, r14
    rdx = v11165;

    // 0x14116bbb6: mov r11, r14
    r11 = v11165;

    // 0x14116bbdb: mov rbx, r15
    rbx = v11084;

    // 0x14116bbde: xor rbx, r10
    rbx = v11220;

    // 0x14116bbe5: mov rdx, rbx
    rdx = v11231;

    // 0x14116bbec: mov r14, rbx
    r14 = v11231;

    // 0x14116bc1d: imul r9, qword ptr [rbp - 0x10]
    r9 = t283;

    // 0x14116bc24: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8295;

    // 0x14116bc2b: lea r10, [rdi + r9]
    r10 = t284;

    // 0x14116bc2f: add r10, r13
    r10 = t285;

    // 0x14116bc3c: sub r11, r10
    r11 = t286;

    // 0x14116bc5a: mov rdi, r15
    rdi = v11084;

    // 0x14116bc5d: xor r15, r14
    r15 = v11361;

    // 0x14116bc64: mov rdx, r15
    rdx = v11372;

    // 0x14116bc6b: mov r12, r15
    r12 = v11372;

    // 0x14116bc97: mov rsi, rdx
    rsi = v11447;

    // 0x14116bca4: xor rdi, r14
    rdi = v11451;

    // 0x14116bcab: mov rdx, rdi
    rdx = v11460;

    // 0x14116bcb2: mov r12, rdi
    r12 = v11460;

    // 0x14116bcd5: mov rax, r12
    rax = v11513;

    // 0x14116bcdf: sub rax, r9
    rax = t287;

    // 0x14116bce2: sub rax, r11
    rax = v11549;

    // 0x14116bcef: add rcx, rax
    rcx = t288;

    // 0x14116bcf2: add r10, qword ptr [rbp - 0xb8]
    r10 = t289;

    // 0x14116bcf9: add r10, r11
    r10 = v11575;

    // 0x14116bd06: add rax, r10
    rax = t290;

    // 0x14116bd0d: mov r8, rsi
    r8 = v11495;

    // 0x14116bd14: add rax, rcx
    rax = v11593;

    // 0x14116bd25: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v9478;

    // 0x14116bd2c: imul rax, rdx
    rax = t291;

    // 0x14116bd3a: imul rcx, rdx
    rcx = t292;

    // 0x14116bd3e: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v9742;

    // 0x14116bd45: sub rdx, rdi
    rdx = v11639;

    // 0x14116bd4b: mov r9b, byte ptr [rbp - 2]
    r9 = t293;

    // 0x14116bd58: or rsi, qword ptr [rbp - 0x30]
    rsi = v10450;

    // 0x14116bd64: add rdi, rsi
    rdi = v11699;

    // 0x14116bd67: mov r13, qword ptr [rbp - 0x38]
    r13 = v9916;

    // 0x14116bd6b: sub r13, rdi
    r13 = v11711;

    // 0x14116bd73: add rsi, r13
    rsi = v11721;

    // 0x14116bd76: sub rdx, rsi
    rdx = v11653;

    // 0x14116bd79: sub rax, rdi
    rax = v11641;

    // 0x14116bd7c: sub rax, r13
    rax = v11741;

    // 0x14116bd7f: sub rcx, rdi
    rcx = v11647;

    // 0x14116bd82: sub rcx, r13
    rcx = v11757;

    // 0x14116bd85: add r13, rdi
    r13 = v11703;

    // 0x14116bd88: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10994;

    // 0x14116bd8c: imul rdx, rdi
    rdx = t294;

    // 0x14116bd90: sub rax, rdx
    rax = t295;

    // 0x14116bd93: sub rcx, rdx
    rcx = t296;

    // 0x14116bd96: add r13, rdx
    r13 = v11783;

    // 0x14116bd9e: sub rcx, rax
    rcx = v11795;

    // 0x14116bda1: add r13, rax
    r13 = v11803;

    // 0x14116bda8: add r13, rcx
    r13 = v11823;

    // 0x14116bdb5: mov r8, qword ptr [rbp - 0x98]
    r8 = v8188;

    // 0x14116bdbf: mov rax, qword ptr [rbp - 0x88]
    rax = v8381;

    // 0x14116bdc6: sub rax, rsi
    rax = t297;

    // 0x14116bdd3: add r11, rax
    r11 = t298;

    // 0x14116bdd6: mov al, byte ptr [rbp - 1]
    rax = t299;

    // 0x14116bdd9: or al, r9b
    rax = t300;

    // 0x14116bde4: or r9, rdi
    r9 = v11781;

    // 0x14116bde7: mov rax, qword ptr [rbp - 0x60]
    rax = v9491;

    // 0x14116bdeb: add rax, r11
    rax = t301;

    // 0x14116bdee: imul r9, rax
    r9 = t302;

    // 0x14116bdf2: mov r14, qword ptr [rbp - 0x50]
    r14 = v9666;

    // 0x14116bdf6: mov rax, r14
    rax = v11913;

    // 0x14116be09: mov r12, qword ptr [rbp - 0xd8]
    r12 = v9679;

    // 0x14116be10: mov rdx, r12
    rdx = v11934;

    // 0x14116be13: sub rdx, r14
    rdx = v11936;

    // 0x14116be29: mov rcx, r14
    rcx = v11913;

    // 0x14116be46: or r12, rdx
    r12 = v11946;

    // 0x14116be53: mov rdi, r12
    rdi = v12037;

    // 0x14116be63: mov rax, rdi
    rax = v12048;

    // 0x14116be69: mov r14, rdx
    r14 = v12060;

    // 0x14116be73: mov rbx, rdi
    rbx = v12066;

    // 0x14116be7a: mov rdx, rdi
    rdx = v12066;

    // 0x14116be81: add rdx, rax
    rdx = v12059;

    // 0x14116be8c: mov r8, rbx
    r8 = v12096;

    // 0x14116bea1: mov r10, r12
    r10 = v12126;

    // 0x14116bea8: mov rcx, r12
    rcx = v12126;

    // 0x14116beaf: add rcx, rdx
    rcx = v12088;

    // 0x14116beb9: add rdi, r15
    rdi = v12122;

    // 0x14116bec0: add r12, rdi
    r12 = v12171;

    // 0x14116bece: mov rax, r8
    rax = v12108;

    // 0x14116bed1: sbb rax, r14
    rax = v12211;

    // 0x14116beda: mov rcx, r10
    rcx = v12196;

    // 0x14116bedd: sbb rcx, r8
    rcx = v12231;

    // 0x14116beea: or rax, r10
    rax = v12196;

    // 0x14116befd: imul rcx, qword ptr [rbp - 0x60]
    rcx = t303;

    // 0x14116bf02: sub r11, r9
    r11 = t304;

    // 0x14116bf05: add rax, r11
    rax = v12280;

    // 0x14116bf08: add rcx, r11
    rcx = t305;

    // 0x14116bf0b: add rsi, qword ptr [rbp - 0x90]
    rsi = t306;

    // 0x14116bf12: add rsi, r9
    rsi = t307;

    // 0x14116bf15: mov rdx, qword ptr [rbp - 0x28]
    rdx = v11335;

    // 0x14116bf1d: sub rcx, rax
    rcx = v12296;

    // 0x14116bf20: add rsi, rax
    rsi = v12312;

    // 0x14116bf2d: add rdi, rsi
    rdi = t308;

    // 0x14116bf30: mov rax, qword ptr [rbp - 0x20]
    rax = v11495;

    // 0x14116bf38: add rdi, rcx
    rdi = v12344;

    // 0x14116bf42: mov rsi, rax
    rsi = v12352;

    // 0x14116bf45: mov rdi, rax
    rdi = v12352;

    // 0x14116bf48: or rsi, rdx
    rsi = v12320;

    // 0x14116bf55: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8449;

    // 0x14116bf59: imul rax, rcx
    rax = t309;

    // 0x14116bf68: add rax, rcx
    rax = v12390;

    // 0x14116bf79: mov rax, qword ptr [rbp - 0x70]
    rax = v9517;

    // 0x14116bf7d: imul rcx, rax
    rcx = t310;

    // 0x14116bf85: add rcx, rax
    rcx = v12432;

    // 0x14116bf8c: mov rax, qword ptr [rbp - 0xf8]
    rax = v9530;

    // 0x14116bf93: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9666;

    // 0x14116bf97: sub rcx, rax
    rcx = t311;

    // 0x14116bfa8: imul r15, rax
    r15 = t312;

    // 0x14116bfac: add rax, rcx
    rax = v12461;

    // 0x14116bfaf: sub r15, rcx
    r15 = v12479;

    // 0x14116bfb6: add r15, rax
    r15 = v12483;

    // 0x14116bfc3: mov rax, qword ptr [rbp - 0x100]
    rax = v9649;

    // 0x14116bfce: mov r11, rcx
    r11 = v12515;

    // 0x14116bfe3: mov r9, qword ptr [rbp - 0x40]
    r9 = v9543;

    // 0x14116bffb: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v9844;

    // 0x14116c004: mov rdi, qword ptr [rbp - 0x68]
    rdi = v10311;

    // 0x14116c00c: or rdi, qword ptr [rbp - 0x108]
    rdi = v12587;

    // 0x14116c017: or rdi, qword ptr [rbp - 0x110]
    rdi = v12601;

    // 0x14116c01e: or rdi, rcx
    rdi = v12608;

    // 0x14116c021: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9916;

    // 0x14116c025: mov rsi, rcx
    rsi = v12622;

    // 0x14116c041: mov rdx, rsi
    rdx = v12639;

    // 0x14116c048: add rdx, rax
    rdx = v12633;

    // 0x14116c04b: mov rax, rcx
    rax = v12622;

    // 0x14116c062: mov rcx, r8
    rcx = v12671;

    // 0x14116c069: add rcx, rdx
    rcx = v12652;

    // 0x14116c06c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v10450;

    // 0x14116c070: or rdx, qword ptr [rbp - 0x10]
    rdx = v10994;

    // 0x14116c078: or rdi, rdx
    rdi = t313;

    // 0x14116c07b: imul rdi, r9
    rdi = t314;

    // 0x14116c07f: add r11, rdi
    r11 = t315;

    // 0x14116c089: mov r10, rsi
    r10 = v12639;

    // 0x14116c094: add rsi, rax
    rsi = v12742;

    // 0x14116c09a: mov r11, r10
    r11 = v12771;

    // 0x14116c0a9: mov rax, r11
    rax = v12783;

    // 0x14116c0ac: sbb rax, rdx
    rax = v12798;

    // 0x14116c0b2: mov rbx, r8
    rbx = v12671;

    // 0x14116c0bd: add r8, rsi
    r8 = v12763;

    // 0x14116c0c9: mov rdx, rbx
    rdx = v12842;

    // 0x14116c0cc: sbb rdx, r11
    rdx = v12857;

    // 0x14116c0d6: mov rax, qword ptr [rbp - 0xa8]
    rax = v9742;

    // 0x14116c0dd: mov rcx, rax
    rcx = v12877;

    // 0x14116c0ee: mov r8, rsi
    r8 = v12895;

    // 0x14116c0fc: add r8, rdx
    r8 = v12908;

    // 0x14116c103: mov r9, rcx
    r9 = v12920;

    // 0x14116c10a: add r9, r8
    r9 = v12912;

    // 0x14116c10d: mov r14, r10
    r14 = v12869;

    // 0x14116c117: mov r8, rax
    r8 = v12950;

    // 0x14116c11a: mov r11, rdx
    r11 = v12951;

    // 0x14116c11d: mov rax, rcx
    rax = v12920;

    // 0x14116c128: add rcx, r8
    rcx = v12955;

    // 0x14116c12e: mov rdx, rax
    rdx = v12983;

    // 0x14116c13d: mov r8, rdx
    r8 = v12995;

    // 0x14116c140: sbb r8, r11
    r8 = v13010;

    // 0x14116c147: mov r8, rsi
    r8 = v12895;

    // 0x14116c152: add rsi, rcx
    rsi = v12975;

    // 0x14116c163: mov rax, r8
    rax = v13056;

    // 0x14116c166: sbb rax, rdx
    rax = v13071;

    // 0x14116c169: mov rax, qword ptr [rbp - 0x170]
    rax = v8895;

    // 0x14116c170: mov rcx, qword ptr [rbp - 0x140]
    rcx = v9145;

    // 0x14116c177: mov rdx, qword ptr [rbp - 0x138]
    rdx = v9172;

    // 0x14116c182: mov r12, qword ptr [rbp - 0xb0]
    r12 = v8030;

    // 0x14116c189: mov rcx, qword ptr [rbp - 0x58]
    rcx = v11618;

    // 0x14116c196: mov rcx, qword ptr [rbp - 0x88]
    rcx = v12358;

    // 0x14116c1a2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v12411;

    // 0x14116c1ab: mov rcx, qword ptr [rbp - 0x70]
    rcx = v12442;

    // 0x14116c1c6: mov rax, rdx
    rax = v13176;

    // 0x14116c1d0: add rax, qword ptr [rbp - 0x50]
    rax = v12523;

    // 0x14116c1d4: sub rax, rdi
    rax = t316;

    // 0x14116c1d7: mov rcx, qword ptr [rbp - 0x40]
    rcx = v12540;

    // 0x14116c1db: sub rcx, rdi
    rcx = t317;

    // 0x14116c1de: mov r11, qword ptr [rbp - 0x28]
    r11 = v11335;

    // 0x14116c1e6: mov rsi, qword ptr [rbp - 0x80]
    rsi = v12723;

    // 0x14116c1ea: add rsi, rax
    rsi = v13233;

    // 0x14116c1ed: sub rcx, rax
    rcx = v13219;

    // 0x14116c1f0: mov r13, qword ptr [rbp - 0x20]
    r13 = v11495;

    // 0x14116c1f8: add rcx, rsi
    rcx = v13235;

    // 0x14116c20d: mov rcx, qword ptr [rbp - 0x120]
    rcx = v9545;

    // 0x14116c214: imul rax, rcx
    rax = t318;

    // 0x14116c218: mov rsi, qword ptr [rbp - 0x90]
    rsi = v12381;

    // 0x14116c223: add rax, rcx
    rax = v13278;

    // 0x14116c22a: or r10, rbx
    r10 = v12842;

    // 0x14116c22d: mov cl, byte ptr [rbp - 1]
    rcx = t319;

    // 0x14116c23b: mov al, byte ptr [rbp - 2]
    rax = t320;

    // 0x14116c23e: or al, byte ptr [rbp - 3]
    rax = t321;

    // 0x14116c247: or rdi, r13
    rdi = v13343;

    // 0x14116c24a: mov rax, qword ptr [rbp - 0xa0]
    rax = v9558;

    // 0x14116c251: sub rax, r10
    rax = v13357;

    // 0x14116c258: add rax, r10
    rax = v13314;

    // 0x14116c267: or rdx, r8
    rdx = v13056;

    // 0x14116c26d: mov rax, qword ptr [rbp - 0x130]
    rax = v9571;

    // 0x14116c274: sub rax, rdx
    rax = v13411;

    // 0x14116c27b: add rax, rdx
    rax = v13404;

    // 0x14116c290: mov rcx, qword ptr [rbp - 0x148]
    rcx = v9584;

    // 0x14116c297: imul rax, rcx
    rax = t322;

    // 0x14116c29f: add rax, rcx
    rax = v13446;

    // 0x14116c2bb: mov r8, qword ptr [rbp - 0x150]
    r8 = v9610;

    // 0x14116c2cf: mov rsi, qword ptr [rbp - 0x158]
    rsi = v9597;

    // 0x14116c2ed: imul rdx, rdi
    rdx = v13508;

    // 0x14116c2f4: adc rsi, rcx
    rsi = v13494;

    // 0x14116c32b: mov rcx, qword ptr [rbp - 0x160]
    rcx = v9623;

    // 0x14116c332: imul rax, rcx
    rax = t323;

    // 0x14116c336: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9916;

    // 0x14116c33a: sub rcx, rdx
    rcx = v13592;

    // 0x14116c33d: mov r8, qword ptr [rbp - 0x78]
    r8 = v11681;

    // 0x14116c345: add rdx, r8
    rdx = v13610;

    // 0x14116c348: mov rsi, qword ptr [rbp - 0x168]
    rsi = v9504;

    // 0x14116c34f: sub rsi, rdx
    rsi = v13622;

    // 0x14116c352: mov rdi, rdx
    rdi = v13614;

    // 0x14116c355: imul rsi, qword ptr [rbp - 0x18]
    rsi = v13624;

    // 0x14116c35a: add r8, rsi
    r8 = v13634;

    // 0x14116c35d: sub rcx, r8
    rcx = t324;

    // 0x14116c360: mov rdx, qword ptr [rbp - 0x10]
    rdx = v10994;

    // 0x14116c364: or rdx, r11
    rdx = v13654;

    // 0x14116c367: imul rcx, rdx
    rcx = t325;

    // 0x14116c36b: sub rax, rdi
    rax = v13594;

    // 0x14116c36e: sub rax, rsi
    rax = t326;

    // 0x14116c371: add rsi, rdi
    rsi = v13634;

    // 0x14116c374: sub rax, rcx
    rax = t327;

    // 0x14116c377: add rsi, rcx
    rsi = t328;

    // 0x14116c37e: add rsi, rax
    rsi = v13699;

    // 0x14116c393: mov rsi, qword ptr [rbp - 0x178]
    rsi = v9636;

    // 0x14116c39a: mov rcx, rsi
    rcx = v13732;

    // 0x14116c3b8: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v9465;

    // 0x14116c3bf: mov rax, rdx
    rax = v13789;

    // 0x14116c3c5: mov r8, rsi
    r8 = v13782;

    // 0x14116c3dc: mov r15, qword ptr [rbp - 0x118]
    r15 = v10525;

    // 0x14116c3e3: mov r14, qword ptr [rbp - 0xf0]
    r14 = v11023;

    // 0x14116c3ea: sub r14, r15
    r14 = t329;

    // 0x14116c3f0: mov r13, qword ptr [rbp - 0x188]
    r13 = v8860;

    // 0x14116c3fa: mov r10, qword ptr [rbp - 0x128]
    r10 = v10113;

    // 0x14116c405: add r8, rcx
    r8 = v13801;

    // 0x14116c415: mov r9, qword ptr [rbp - 0x60]
    r9 = v12694;

    // 0x14116c419: imul rsi, r9
    rsi = t330;

    // 0x14116c41d: mov rdi, rdx
    rdi = v13843;

    // 0x14116c423: add r8, rsi
    r8 = t331;

    // 0x14116c426: sub rdi, rsi
    rdi = t332;

    // 0x14116c429: add rsi, rcx
    rsi = v13877;

    // 0x14116c42c: sub rax, rsi
    rax = t333;

    // 0x14116c42f: add rax, qword ptr [rbp - 0xd0]
    rax = t334;

    // 0x14116c440: lea rsi, [rdi + rcx]
    rsi = t335;

    // 0x14116c444: add rsi, 0x855c9
    rsi = t336;

    // 0x14116c44f: add r8, rsi
    r8 = v13891;

    // 0x14116c452: sub rax, rsi
    rax = v13923;

    // 0x14116c45f: add rsi, rax
    rsi = t337;

    // 0x14116c462: mov rbx, qword ptr [rbp - 0x20]
    rbx = v11495;

    // 0x14116c46a: add rsi, r8
    rsi = v13947;

    // 0x14116c482: imul rax, r9
    rax = t338;

    // 0x14116c489: add rdx, rax
    rdx = t339;

    // 0x14116c4b0: add rax, r14
    rax = t340;

    // 0x14116c4b3: mov r14, qword ptr [rbp - 0x10]
    r14 = v10994;

    // 0x14116c4b7: imul rax, r14
    rax = t341;

    // 0x14116c4c8: add rcx, rax
    rcx = t342;

    // 0x14116c4f9: add rcx, rsi
    rcx = v14109;

    // 0x14116c4fc: imul rcx, qword ptr [rbp - 0x68]
    rcx = v14111;

    // 0x14116c517: sub rsi, rdi
    rsi = v14123;

    // 0x14116c527: imul r8, qword ptr [rbp - 0x18]
    r8 = v14149;

    // 0x14116c532: imul rdx, r14
    rdx = t343;

    // 0x14116c536: sub rsi, rdx
    rsi = t344;

    // 0x14116c543: add r9, rsi
    r9 = t345;

    // 0x14116c54a: sub rsi, r9
    rsi = v14181;

    // 0x14116c557: add r10, rsi
    r10 = t346;

    // 0x14116c55e: add rax, r13
    rax = v13841;

    // 0x14116c564: add rax, rdi
    rax = v14233;

    // 0x14116c56a: add rax, rdx
    rax = t347;

    // 0x14116c56d: add rax, r9
    rax = v14257;

    // 0x14116c570: add rax, r10
    rax = v14265;

    // 0x14116c57d: add rcx, rax
    rcx = t348;

    // 0x14116c580: add rcx, qword ptr [rbp - 0x58]
    rcx = t349;

    // 0x14116c58b: pop rbp
    rbp = v7394;

    // 0x14043b1ad: mov rsp, r12
    rsp = v13098;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11835;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13124;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7403;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v13137;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v13150;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12503;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13257;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v13290;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7412;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v13371;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7394;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v13425;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13456;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7397;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13711;

    // 0x14038d2f8: pop rax
    rax = v14357;

    // 0x14038d313: pop rax
    rax = v14625;

    // 0x14038d3d5: pop rbx
    rbx = v14375;

    // 0x14038d3d6: pop rax
    rax = v14672;

    // 0x14017b895: mov rax, qword ptr [r12 + 0xb8]
    rax = v14734;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v15050;

    // 0x14038efcd: mov rsp, r12
    rsp = v15017;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t350;
    zmm0 = t351;
    zmm0 = t352;
    zmm0 = t353;
    zmm0 = t354;
    zmm0 = t355;
    zmm0 = t356;
    zmm0 = t357;
    zmm0 = t358;
    zmm0 = t359;

    // 0x14038f004: mov r12, rsp
    r12 = v15090;

    // 0x141407120: mov rbp, rsp
    rbp = v16084;

    // 0x141407127: mov r8, qword ptr [r12]
    r8 = v14325;

    // 0x14140712f: mov r10, qword ptr [r12 + 0x28]
    r10 = v14331;

    // 0x141407134: mov rcx, qword ptr [r12 + 0x48]
    rcx = v14337;

    // 0x14140713d: mov rax, qword ptr [r12 + 0x80]
    rax = v14345;

    // 0x141407159: mov rdx, qword ptr [r12 + 0xe0]
    rdx = v14355;

    // 0x141407165: mov r14, qword ptr [r12 + 0x148]
    r14 = v14747;

    // 0x14140716d: mov r13, qword ptr [r12 + 0x150]
    r13 = v14377;

    // 0x141407175: mov r11, qword ptr [r12 + 0x168]
    r11 = v14381;

    // 0x141407195: lea rax, [r10 + 0x20]
    rax = t360;

    // 0x1414071a0: cmove rax, rcx
    rax = t361;

    // 0x1414071b2: sete dl
    rdx = t362;

    // 0x1414071bc: or bl, dl
    rbx = t363;

    // 0x1414071c8: xor r8, r15
    r8 = t364;

    // 0x1414071cd: cmovne r15, rcx
    r15 = t365;

    // 0x1414071df: cmovne rcx, rax
    rcx = t366;

    // 0x1414071f2: cmovne rax, rdx
    rax = t367;

    // 0x1414071fd: cmovne rcx, rdx
    rcx = t368;

    // 0x141407201: mov rdi, r10
    rdi = v16119;

    // 0x141407204: cmove r14, r10
    r14 = t369;

    // 0x14140720b: cmove r13, r8
    r13 = t370;

    // 0x141407212: cmovne r10, r11
    r10 = t371;

    // 0x141407220: mov rcx, rax
    rcx = v16321;

    // 0x141407228: cmovne r8, rdi
    r8 = t372;

    // 0x14140722c: cmovne rdx, qword ptr [rbp - 0x20]
    rdx = t373;

    // 0x141407231: cmovne r11, qword ptr [rbp - 0x28]
    r11 = t374;

    // 0x141407236: cmovne rcx, qword ptr [rbp - 0x30]
    rcx = t375;

    // 0x141407241: cmovne rax, qword ptr [rbp - 0x18]
    rax = t376;

    // 0x141407250: cmovne rbx, rdi
    rbx = t377;

    // 0x1414072a8: mov rax, qword ptr [rbp - 0x10]
    rax = v16294;

    // 0x1414072b0: pop rbp
    rbp = v14367;

    // 0x14040cf83: mov rsp, r12
    rsp = v16065;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v16369;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v16347;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = 0x600000000400;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v16349;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v16351;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v16353;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v16288;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v14359;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v14361;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v14367;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v16319;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v16323;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v16327;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v16555;

    // 0x14014ff7b: mov rax, rcx
    rax = v16549;

    // 0x14014ff88: mov r10, rsi
    r10 = v16683;

    // 0x14014ff8b: imul r10, r8
    r10 = t378;

    // 0x14014ff8f: mov rbx, r10
    rbx = v16691;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t379;

    // 0x14014ff96: mov rcx, r10
    rcx = v16691;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t380;

    // 0x14014ff9d: shr rbx, cl
    rbx = t381;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v16605;

    // 0x14014ffa3: xor rbx, r10
    rbx = t382;

    // 0x14014ffa6: imul rbx, r8
    rbx = t383;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t384;

    // 0x14014ffad: shl rax, 0x30
    rax = t385;

    // 0x14014ffb1: or rax, r9
    rax = t386;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t387;

    // 0x14014ffc9: neg rcx
    rcx = t388;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t389;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t390;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t391;

    // 0x14014fff8: imul rdx, rbx
    rdx = t392;

    // 0x140150003: sub r9, rdx
    r9 = t393;

    // 0x140150006: mov rdx, rax
    rdx = v16747;

    // 0x140150009: call r9
    rsp = 0x7fff001fef38;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t394;
    *(uint8_t*)0x7fff001fee4e = t395;
    *(uint8_t*)0x7fff001fee4d = t396;
    *(uint8_t*)0x7fff001fee4c = t397;
    *(uint8_t*)0x7fff001fee4b = t398;
    *(uint8_t*)0x7fff001fee4a = t399;
    *(uint8_t*)0x7fff001fee49 = t400;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t401;
    *(uint8_t*)0x7fff001fee76 = t402;
    *(uint8_t*)0x7fff001fee75 = t403;
    *(uint8_t*)0x7fff001fee74 = t404;
    *(uint8_t*)0x7fff001fee73 = t405;
    *(uint8_t*)0x7fff001fee72 = t406;
    *(uint8_t*)0x7fff001fee71 = t407;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t408;
    *(uint8_t*)0x7fff001fee96 = t409;
    *(uint8_t*)0x7fff001fee95 = t410;
    *(uint8_t*)0x7fff001fee94 = t411;
    *(uint8_t*)0x7fff001fee93 = t412;
    *(uint8_t*)0x7fff001fee92 = t413;
    *(uint8_t*)0x7fff001fee91 = t414;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t415;
    *(uint8_t*)0x7fff001feece = t416;
    *(uint8_t*)0x7fff001feecd = t417;
    *(uint8_t*)0x7fff001feecc = t418;
    *(uint8_t*)0x7fff001feecb = t419;
    *(uint8_t*)0x7fff001feeca = t420;
    *(uint8_t*)0x7fff001feec9 = t421;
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
    *(uint8_t*)0x7fff001fee27 = t422;
    *(uint8_t*)0x7fff001fee26 = t423;
    *(uint8_t*)0x7fff001fee25 = t424;
    *(uint8_t*)0x7fff001fee24 = t425;
    *(uint8_t*)0x7fff001fee23 = t426;
    *(uint8_t*)0x7fff001fee22 = t427;
    *(uint8_t*)0x7fff001fee21 = t428;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t429;
    *(uint8_t*)0x7fff001fef2e = t430;
    *(uint8_t*)0x7fff001fef2d = t431;
    *(uint8_t*)0x7fff001fef2c = t432;
    *(uint8_t*)0x7fff001fef2b = t433;
    *(uint8_t*)0x7fff001fef2a = t434;
    *(uint8_t*)0x7fff001fef29 = t435;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t436;
    *(uint8_t*)0x7fff001fef3e = t437;
    *(uint8_t*)0x7fff001fef3d = t438;
    *(uint8_t*)0x7fff001fef3c = t439;
    *(uint8_t*)0x7fff001fef3b = t440;
    *(uint8_t*)0x7fff001fef3a = t441;
    *(uint8_t*)0x7fff001fef39 = t442;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t443;
    *(uint8_t*)0x7fff001fef46 = t444;
    *(uint8_t*)0x7fff001fef45 = t445;
    *(uint8_t*)0x7fff001fef44 = t446;
    *(uint8_t*)0x7fff001fef43 = t447;
    *(uint8_t*)0x7fff001fef42 = t448;
    *(uint8_t*)0x7fff001fef41 = t449;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t450;
    *(uint8_t*)0x7fff001fef66 = t451;
    *(uint8_t*)0x7fff001fef65 = t452;
    *(uint8_t*)0x7fff001fef64 = t453;
    *(uint8_t*)0x7fff001fef63 = t454;
    *(uint8_t*)0x7fff001fef62 = t455;
    *(uint8_t*)0x7fff001fef61 = t456;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t457;
    *(uint8_t*)0x7fff001fef96 = t458;
    *(uint8_t*)0x7fff001fef95 = t459;
    *(uint8_t*)0x7fff001fef94 = t460;
    *(uint8_t*)0x7fff001fef93 = t461;
    *(uint8_t*)0x7fff001fef92 = t462;
    *(uint8_t*)0x7fff001fef91 = t463;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t464;
    *(uint8_t*)0x7fff001fef9e = t465;
    *(uint8_t*)0x7fff001fef9d = t466;
    *(uint8_t*)0x7fff001fef9c = t467;
    *(uint8_t*)0x7fff001fef9b = t468;
    *(uint8_t*)0x7fff001fef9a = t469;
    *(uint8_t*)0x7fff001fef99 = t470;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t471;
    *(uint8_t*)0x7fff001fefb6 = t472;
    *(uint8_t*)0x7fff001fefb5 = t473;
    *(uint8_t*)0x7fff001fefb4 = t474;
    *(uint8_t*)0x7fff001fefb3 = t475;
    *(uint8_t*)0x7fff001fefb2 = t476;
    *(uint8_t*)0x7fff001fefb1 = t477;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403f136e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410b268c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410b269d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142615a72: push rbp
    *(uint8_t*)0x7fff001fee37 = t450;
    *(uint8_t*)0x7fff001fee36 = t451;
    *(uint8_t*)0x7fff001fee35 = t452;
    *(uint8_t*)0x7fff001fee34 = t453;
    *(uint8_t*)0x7fff001fee33 = t454;
    *(uint8_t*)0x7fff001fee32 = t455;
    *(uint8_t*)0x7fff001fee31 = t456;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142615abe: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x11540295dd6fd06f;

    // 0x142615ad6: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x11540295dd6fd070;

    // 0x142615aed: cmp r13, r8
    *(bytes<0>*)<sym> = 0x54bf47b10e0c155e;

    // 0x142615af8: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v2891;

    // 0x142615b06: cmp r13, r8
    *(bytes<0>*)<sym> = 0x54bf47b10e0c155d;

    // 0x142615b40: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v2962;

    // 0x142615b4c: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t478;
    *(uint8_t*)0x7fff001fed3e = t479;
    *(uint8_t*)0x7fff001fed3d = t480;
    *(uint8_t*)0x7fff001fed3c = t481;
    *(uint8_t*)0x7fff001fed3b = t482;
    *(uint8_t*)0x7fff001fed3a = t483;
    *(uint8_t*)0x7fff001fed39 = t484;
    *(uint64_t*)0x7fff001fed38 = v2983;

    // 0x142615b58: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t485;
    *(uint8_t*)0x7fff001fed2e = t486;
    *(uint8_t*)0x7fff001fed2d = t487;
    *(uint8_t*)0x7fff001fed2c = t488;
    *(uint8_t*)0x7fff001fed2b = t489;
    *(uint8_t*)0x7fff001fed2a = t490;
    *(uint8_t*)0x7fff001fed29 = t491;
    *(uint64_t*)0x7fff001fed28 = v2996;

    // 0x142615b6c: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t492;
    *(uint8_t*)0x7fff001fedd6 = t493;
    *(uint8_t*)0x7fff001fedd5 = t494;
    *(uint8_t*)0x7fff001fedd4 = t495;
    *(uint8_t*)0x7fff001fedd3 = t496;
    *(uint8_t*)0x7fff001fedd2 = t497;
    *(uint8_t*)0x7fff001fedd1 = t498;
    *(uint64_t*)0x7fff001fedd0 = v3011;

    // 0x142615b78: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v3024;

    // 0x142615b87: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t499;
    *(uint8_t*)0x7fff001fed26 = t500;
    *(uint8_t*)0x7fff001fed25 = t501;
    *(uint8_t*)0x7fff001fed24 = t502;
    *(uint8_t*)0x7fff001fed23 = t503;
    *(uint8_t*)0x7fff001fed22 = t504;
    *(uint8_t*)0x7fff001fed21 = t505;
    *(uint64_t*)0x7fff001fed20 = v3037;

    // 0x142615b96: mov qword ptr [rbp - 0x120], r9
    *(uint64_t*)0x7fff001fed10 = v3050;

    // 0x142615ba5: mov qword ptr [rbp - 0x128], r9
    *(uint64_t*)0x7fff001fed08 = v3063;

    // 0x142615bbc: mov qword ptr [rbp - 0x130], r9
    *(uint64_t*)0x7fff001fed00 = v3078;

    // 0x142615bcb: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t506;
    *(uint8_t*)0x7fff001fedc6 = t507;
    *(uint8_t*)0x7fff001fedc5 = t508;
    *(uint8_t*)0x7fff001fedc4 = t509;
    *(uint8_t*)0x7fff001fedc3 = t510;
    *(uint8_t*)0x7fff001fedc2 = t511;
    *(uint8_t*)0x7fff001fedc1 = t512;
    *(uint64_t*)0x7fff001fedc0 = v3091;

    // 0x142615bd7: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t513;
    *(uint8_t*)0x7fff001fecf6 = t514;
    *(uint8_t*)0x7fff001fecf5 = t515;
    *(uint8_t*)0x7fff001fecf4 = t516;
    *(uint8_t*)0x7fff001fecf3 = t517;
    *(uint8_t*)0x7fff001fecf2 = t518;
    *(uint8_t*)0x7fff001fecf1 = t519;
    *(uint64_t*)0x7fff001fecf0 = v3104;

    // 0x142615be6: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t520;
    *(uint8_t*)0x7fff001fecfe = t521;
    *(uint8_t*)0x7fff001fecfd = t522;
    *(uint8_t*)0x7fff001fecfc = t523;
    *(uint8_t*)0x7fff001fecfb = t524;
    *(uint8_t*)0x7fff001fecfa = t525;
    *(uint8_t*)0x7fff001fecf9 = t526;
    *(uint64_t*)0x7fff001fecf8 = v3117;

    // 0x142615bf7: mov qword ptr [r9 + rdx], r15
    *(uint64_t*)0x7fff001fee10 = v2970;

    // 0x142615c46: mov qword ptr [rcx + rdx], r8
    *(uint64_t*)0x7fff001fee10 = v3201;

    // 0x142615c63: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xcaf5ec21306ab10c;

    // 0x142615c71: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t527;
    *(uint8_t*)0x7fff001fedae = t528;
    *(uint8_t*)0x7fff001fedad = t529;
    *(uint8_t*)0x7fff001fedac = t530;
    *(uint8_t*)0x7fff001fedab = t531;
    *(uint8_t*)0x7fff001fedaa = t532;
    *(uint8_t*)0x7fff001feda9 = t533;
    *(uint64_t*)0x7fff001feda8 = v3076;

    // 0x142615cac: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3324;

    // 0x142615d14: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v3447;

    // 0x142615d4c: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2889;

    // 0x142615dd7: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v2927;

    // 0x142615de2: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3697;

    // 0x142615e17: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3573;

    // 0x142615e4c: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v3571;

    // 0x142615e56: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3844;

    // 0x142615e8b: mov ecx, edx
    *(bytes<0>*)<sym> = t534;

    // 0x142615eba: mov ecx, edx
    *(bytes<0>*)<sym> = t535;

    // 0x142615ef9: mov ecx, edx
    *(bytes<0>*)<sym> = t536;

    // 0x142615f30: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x142615f3f: mov ecx, edx
    *(bytes<0>*)<sym> = t537;

    // 0x142615f5f: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4166;

    // 0x142615f91: mov ecx, edx
    *(bytes<0>*)<sym> = t538;

    // 0x142615faa: cmp r12, rax
    *(bytes<0>*)<sym> = t539;

    // 0x142615fb5: and eax, ebx
    *(bytes<0>*)<sym> = t540;

    // 0x142615fba: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t541;
    *(uint8_t*)0x7fff001fed4e = t542;
    *(uint8_t*)0x7fff001fed4d = t543;
    *(uint8_t*)0x7fff001fed4c = t544;
    *(uint8_t*)0x7fff001fed4b = t545;
    *(uint8_t*)0x7fff001fed4a = t546;
    *(uint8_t*)0x7fff001fed49 = t547;
    *(uint64_t*)0x7fff001fed48 = v4275;

    // 0x142616061: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4475;

    // 0x14261607f: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v4515;

    // 0x1426160a0: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4556;

    // 0x142616102: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v4672;

    // 0x142616119: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4696;

    // 0x142616185: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4537;

    // 0x1426161f0: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4977;

    // 0x142616207: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x89a0c203765c10c4;

    // 0x14261620f: mov dword ptr [rbp - 0x2c], edx
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x142616255: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc8ba7eeb0a771f4e;

    // 0x14261625d: mov dword ptr [rbp - 0x24], edx
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x1426162a1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8ca1bd0c1c104084;

    // 0x1426162a9: mov dword ptr [rbp - 0x28], edx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1426162da: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5273;

    // 0x1426162e8: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v5302;

    // 0x1426162f5: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t548;
    *(uint8_t*)0x7fff001fed9e = t549;
    *(uint8_t*)0x7fff001fed9d = t550;
    *(uint8_t*)0x7fff001fed9c = t551;
    *(uint8_t*)0x7fff001fed9b = t552;
    *(uint8_t*)0x7fff001fed9a = t553;
    *(uint8_t*)0x7fff001fed99 = t554;
    *(uint64_t*)0x7fff001fed98 = v4806;

    // 0x142616302: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t555;
    *(uint8_t*)0x7fff001fed96 = t556;
    *(uint8_t*)0x7fff001fed95 = t557;
    *(uint8_t*)0x7fff001fed94 = t558;
    *(uint8_t*)0x7fff001fed93 = t559;
    *(uint8_t*)0x7fff001fed92 = t560;
    *(uint8_t*)0x7fff001fed91 = t561;
    *(uint64_t*)0x7fff001fed90 = v4990;

    // 0x142616348: mov ecx, edx
    *(bytes<0>*)<sym> = t562;

    // 0x142616376: mov ecx, edx
    *(bytes<0>*)<sym> = t563;

    // 0x1426163af: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5542;

    // 0x1426163c7: cmp r12, rcx
    *(bytes<0>*)<sym> = t564;

    // 0x1426163f1: mov ecx, r12d
    *(bytes<0>*)<sym> = t565;

    // 0x142616411: cmp r13, rcx
    *(bytes<0>*)<sym> = t566;

    // 0x14261643e: mov ecx, edx
    *(bytes<0>*)<sym> = t567;

    // 0x142616455: mov qword ptr [r10 + rcx], rdx
    *(uint64_t*)0x7fff001ff008 = v5723;

    // 0x142616470: cmp r13, rcx
    *(bytes<0>*)<sym> = t568;

    // 0x14261649a: mov ecx, edi
    *(bytes<0>*)<sym> = t569;

    // 0x14261649f: and r8d, r12d
    *(bytes<0>*)<sym> = t570;

    // 0x1426164ee: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t571;
    *(uint8_t*)0x7fff001fee1e = t572;
    *(uint8_t*)0x7fff001fee1d = t573;
    *(uint8_t*)0x7fff001fee1c = t574;
    *(uint8_t*)0x7fff001fee1b = t575;
    *(uint8_t*)0x7fff001fee1a = t576;
    *(uint8_t*)0x7fff001fee19 = t577;
    *(uint64_t*)0x7fff001fee18 = v5927;

    // 0x142616602: mov edi, eax
    *(bytes<0>*)<sym> = t578;

    // 0x14261661d: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t579;
    *(uint8_t*)0x7fff001fee46 = t580;
    *(uint8_t*)0x7fff001fee45 = t581;
    *(uint8_t*)0x7fff001fee44 = t582;
    *(uint8_t*)0x7fff001fee43 = t583;
    *(uint8_t*)0x7fff001fee42 = t584;
    *(uint8_t*)0x7fff001fee41 = t585;
    *(uint64_t*)0x7fff001fee40 = v6277;

    // 0x142616621: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t586;
    *(uint8_t*)0x7fff001fee4e = t587;
    *(uint8_t*)0x7fff001fee4d = t588;
    *(uint8_t*)0x7fff001fee4c = t589;
    *(uint8_t*)0x7fff001fee4b = t590;
    *(uint8_t*)0x7fff001fee4a = t591;
    *(uint8_t*)0x7fff001fee49 = t592;
    *(uint64_t*)0x7fff001fee48 = v6095;

    // 0x142616626: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t593;
    *(uint8_t*)0x7fff001fee76 = t594;
    *(uint8_t*)0x7fff001fee75 = t595;
    *(uint8_t*)0x7fff001fee74 = t596;
    *(uint8_t*)0x7fff001fee73 = t597;
    *(uint8_t*)0x7fff001fee72 = t598;
    *(uint8_t*)0x7fff001fee71 = t599;
    *(uint64_t*)0x7fff001fee70 = v6206;

    // 0x142616684: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t600;
    *(uint8_t*)0x7fff001fef2e = t601;
    *(uint8_t*)0x7fff001fef2d = t602;
    *(uint8_t*)0x7fff001fef2c = t603;
    *(uint8_t*)0x7fff001fef2b = t604;
    *(uint8_t*)0x7fff001fef2a = t605;
    *(uint8_t*)0x7fff001fef29 = t606;
    *(uint64_t*)0x7fff001fef28 = v6426;

    // 0x1426166a8: mov qword ptr [r12 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v6457;

    // 0x1426166cc: mov qword ptr [r12 + 0x108], rcx
    *(uint64_t*)0x7fff001fef48 = v6488;

    // 0x1426166f0: mov qword ptr [r12 + 0x128], rcx
    *(uint64_t*)0x7fff001fef68 = v6519;

    // 0x142616711: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t607;
    *(uint8_t*)0x7fff001fef96 = t608;
    *(uint8_t*)0x7fff001fef95 = t609;
    *(uint8_t*)0x7fff001fef94 = t610;
    *(uint8_t*)0x7fff001fef93 = t611;
    *(uint8_t*)0x7fff001fef92 = t612;
    *(uint8_t*)0x7fff001fef91 = t613;
    *(uint64_t*)0x7fff001fef90 = v6550;

    // 0x142616768: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v6652;

    // 0x1426167b2: mov dword ptr [r12 + 0x198], edx
    *(uint32_t*)0x7fff001fefd8 = 0xbf3500f4;

    // 0x1426167d8: mov edi, edx
    *(bytes<0>*)<sym> = t614;

    // 0x1426167dc: add edi, esi
    *(bytes<0>*)<sym> = t615;

    // 0x1426167ea: mov dword ptr [r12 + 0x19c], ecx
    *(uint32_t*)0x7fff001fefdc = 0x5a26d4cf;

    // 0x142616803: sub edx, ecx
    *(bytes<0>*)<sym> = t616;

    // 0x14261680b: mov dword ptr [r12 + 0x1a0], edx
    *(uint32_t*)0x7fff001fefe0 = 0xa6508dab;

    // 0x142616817: mov dword ptr [r12 + 0x1a4], ecx
    *(uint32_t*)0x7fff001fefe4 = 0xe1ed92f;

    // 0x14019c480: push r15
    *(uint8_t*)0x7fff001feff7 = t617;
    *(uint8_t*)0x7fff001feff6 = t618;
    *(uint8_t*)0x7fff001feff5 = t619;
    *(uint8_t*)0x7fff001feff4 = t620;
    *(uint8_t*)0x7fff001feff3 = t621;
    *(uint8_t*)0x7fff001feff2 = t622;
    *(uint8_t*)0x7fff001feff1 = t623;
    *(uint64_t*)0x7fff001feff0 = v7178;

    // 0x14019c482: push r14
    *(uint8_t*)0x7fff001fefef = t624;
    *(uint8_t*)0x7fff001fefee = t625;
    *(uint8_t*)0x7fff001fefed = t626;
    *(uint8_t*)0x7fff001fefec = t627;
    *(uint8_t*)0x7fff001fefeb = t628;
    *(uint8_t*)0x7fff001fefea = t629;
    *(uint8_t*)0x7fff001fefe9 = t630;
    *(uint64_t*)0x7fff001fefe8 = v7154;

    // 0x14019c484: push r13
    *(uint8_t*)0x7fff001fefe7 = t631;
    *(uint8_t*)0x7fff001fefe6 = t632;
    *(uint8_t*)0x7fff001fefe5 = t633;
    *(uint8_t*)0x7fff001fefe4 = t634;
    *(uint8_t*)0x7fff001fefe3 = t635;
    *(uint8_t*)0x7fff001fefe2 = t636;
    *(uint8_t*)0x7fff001fefe1 = t637;
    *(uint64_t*)0x7fff001fefe0 = v7176;

    // 0x14019c486: push r12
    *(uint64_t*)0x7fff001fefd8 = v7152;

    // 0x14019c488: push rsi
    *(uint8_t*)0x7fff001fefd7 = t638;
    *(uint8_t*)0x7fff001fefd6 = t639;
    *(uint8_t*)0x7fff001fefd5 = t640;
    *(uint8_t*)0x7fff001fefd4 = t641;
    *(uint8_t*)0x7fff001fefd3 = t642;
    *(uint8_t*)0x7fff001fefd2 = t643;
    *(uint8_t*)0x7fff001fefd1 = t644;
    *(uint64_t*)0x7fff001fefd0 = v7162;

    // 0x14019c489: push rdi
    *(uint8_t*)0x7fff001fefcf = t645;
    *(uint8_t*)0x7fff001fefce = t646;
    *(uint8_t*)0x7fff001fefcd = t647;
    *(uint8_t*)0x7fff001fefcc = t648;
    *(uint8_t*)0x7fff001fefcb = t649;
    *(uint8_t*)0x7fff001fefca = t650;
    *(uint8_t*)0x7fff001fefc9 = t651;
    *(uint64_t*)0x7fff001fefc8 = v7194;

    // 0x14019c48a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t652;
    *(uint8_t*)0x7fff001fefc6 = t653;
    *(uint8_t*)0x7fff001fefc5 = t654;
    *(uint8_t*)0x7fff001fefc4 = t655;
    *(uint8_t*)0x7fff001fefc3 = t656;
    *(uint8_t*)0x7fff001fefc2 = t657;
    *(uint8_t*)0x7fff001fefc1 = t658;
    *(uint64_t*)0x7fff001fefc0 = v7184;

    // 0x14019c48b: push rbx
    *(uint8_t*)0x7fff001fefbf = t659;
    *(uint8_t*)0x7fff001fefbe = t660;
    *(uint8_t*)0x7fff001fefbd = t661;
    *(uint8_t*)0x7fff001fefbc = t662;
    *(uint8_t*)0x7fff001fefbb = t663;
    *(uint8_t*)0x7fff001fefba = t664;
    *(uint8_t*)0x7fff001fefb9 = t665;
    *(uint64_t*)0x7fff001fefb8 = v7192;

    // 0x14019c4bf: test rdi, rdi
    *(bytes<0>*)<sym> = v7326;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t666;
    *(uint8_t*)0x7fff001fee4e = t667;
    *(uint8_t*)0x7fff001fee4d = t668;
    *(uint8_t*)0x7fff001fee4c = t669;
    *(uint8_t*)0x7fff001fee4b = t670;
    *(uint8_t*)0x7fff001fee4a = t671;
    *(uint8_t*)0x7fff001fee49 = t672;
    *(uint64_t*)0x7fff001fee48 = v7361;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t673;
    *(uint8_t*)0x7fff001fee76 = t674;
    *(uint8_t*)0x7fff001fee75 = t675;
    *(uint8_t*)0x7fff001fee74 = t676;
    *(uint8_t*)0x7fff001fee73 = t677;
    *(uint8_t*)0x7fff001fee72 = t678;
    *(uint8_t*)0x7fff001fee71 = t679;
    *(uint64_t*)0x7fff001fee70 = v7148;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = v7403;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t680;
    *(uint8_t*)0x7fff001fee96 = t681;
    *(uint8_t*)0x7fff001fee95 = t682;
    *(uint8_t*)0x7fff001fee94 = t683;
    *(uint8_t*)0x7fff001fee93 = t684;
    *(uint8_t*)0x7fff001fee92 = t685;
    *(uint8_t*)0x7fff001fee91 = t686;
    *(uint64_t*)0x7fff001fee90 = v7409;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t687;
    *(uint8_t*)0x7fff001feece = t688;
    *(uint8_t*)0x7fff001feecd = t689;
    *(uint8_t*)0x7fff001feecc = t690;
    *(uint8_t*)0x7fff001feecb = t691;
    *(uint8_t*)0x7fff001feeca = t692;
    *(uint8_t*)0x7fff001feec9 = t693;
    *(uint64_t*)0x7fff001feec8 = v7400;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v7342;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v7624;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v7638;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v7672;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v7685;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t694;
    *(uint8_t*)0x7fff001fee26 = t695;
    *(uint8_t*)0x7fff001fee25 = t696;
    *(uint8_t*)0x7fff001fee24 = t697;
    *(uint8_t*)0x7fff001fee23 = t698;
    *(uint8_t*)0x7fff001fee22 = t699;
    *(uint8_t*)0x7fff001fee21 = t700;
    *(uint64_t*)0x7fff001fee20 = v7391;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v7747;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t701;
    *(uint8_t*)0x7fff001fef2e = t702;
    *(uint8_t*)0x7fff001fef2d = t703;
    *(uint8_t*)0x7fff001fef2c = t704;
    *(uint8_t*)0x7fff001fef2b = t705;
    *(uint8_t*)0x7fff001fef2a = t706;
    *(uint8_t*)0x7fff001fef29 = t707;
    *(uint64_t*)0x7fff001fef28 = v7172;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v7763;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t708;
    *(uint8_t*)0x7fff001fef3e = t709;
    *(uint8_t*)0x7fff001fef3d = t710;
    *(uint8_t*)0x7fff001fef3c = t711;
    *(uint8_t*)0x7fff001fef3b = t712;
    *(uint8_t*)0x7fff001fef3a = t713;
    *(uint8_t*)0x7fff001fef39 = t714;
    *(uint64_t*)0x7fff001fef38 = v7406;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t715;
    *(uint8_t*)0x7fff001fef46 = t716;
    *(uint8_t*)0x7fff001fef45 = t717;
    *(uint8_t*)0x7fff001fef44 = t718;
    *(uint8_t*)0x7fff001fef43 = t719;
    *(uint8_t*)0x7fff001fef42 = t720;
    *(uint8_t*)0x7fff001fef41 = t721;
    *(uint64_t*)0x7fff001fef40 = v7412;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = v7180;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t722;
    *(uint8_t*)0x7fff001fef66 = t723;
    *(uint8_t*)0x7fff001fef65 = t724;
    *(uint8_t*)0x7fff001fef64 = t725;
    *(uint8_t*)0x7fff001fef63 = t726;
    *(uint8_t*)0x7fff001fef62 = t727;
    *(uint8_t*)0x7fff001fef61 = t728;
    *(uint64_t*)0x7fff001fef60 = v7394;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = v7186;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t729;
    *(uint8_t*)0x7fff001fef96 = t730;
    *(uint8_t*)0x7fff001fef95 = t731;
    *(uint8_t*)0x7fff001fef94 = t732;
    *(uint8_t*)0x7fff001fef93 = t733;
    *(uint8_t*)0x7fff001fef92 = t734;
    *(uint8_t*)0x7fff001fef91 = t735;
    *(uint64_t*)0x7fff001fef90 = v7760;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t736;
    *(uint8_t*)0x7fff001fef9e = t737;
    *(uint8_t*)0x7fff001fef9d = t738;
    *(uint8_t*)0x7fff001fef9c = t739;
    *(uint8_t*)0x7fff001fef9b = t740;
    *(uint8_t*)0x7fff001fef9a = t741;
    *(uint8_t*)0x7fff001fef99 = t742;
    *(uint64_t*)0x7fff001fef98 = v7397;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t743;
    *(uint8_t*)0x7fff001fefb6 = t744;
    *(uint8_t*)0x7fff001fefb5 = t745;
    *(uint8_t*)0x7fff001fefb4 = t746;
    *(uint8_t*)0x7fff001fefb3 = t747;
    *(uint8_t*)0x7fff001fefb2 = t748;
    *(uint8_t*)0x7fff001fefb1 = t749;
    *(uint64_t*)0x7fff001fefb0 = v7368;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14046bf98: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8034;

    // 0x1427d901d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8067;

    // 0x1427d902b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8086;

    // 0x1427d903d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8099;

    // 0x1427d904f: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v8112;

    // 0x1427d9064: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v8127;

    // 0x14116b1c4: push rbp
    *(uint8_t*)0x7fff001fee37 = t722;
    *(uint8_t*)0x7fff001fee36 = t723;
    *(uint8_t*)0x7fff001fee35 = t724;
    *(uint8_t*)0x7fff001fee34 = t725;
    *(uint8_t*)0x7fff001fee33 = t726;
    *(uint8_t*)0x7fff001fee32 = t727;
    *(uint8_t*)0x7fff001fee31 = t728;
    *(uint64_t*)0x7fff001fee30 = v7394;

    // 0x14116b1e1: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf151d3119e08ff47;

    // 0x14116b1f2: cmp r14, rax
    *(bytes<0>*)<sym> = 0x23733d49704892d9;

    // 0x14116b205: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3e98b1eb043895de;

    // 0x14116b218: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3e98b1eb043895dd;

    // 0x14116b22f: cmp r14, rax
    *(bytes<0>*)<sym> = 0x23733d49704892da;

    // 0x14116b24d: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf151d3119e08ff48;

    // 0x14116b27e: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t750;
    *(uint8_t*)0x7fff001fedf6 = t751;
    *(uint8_t*)0x7fff001fedf5 = t752;
    *(uint8_t*)0x7fff001fedf4 = t753;
    *(uint8_t*)0x7fff001fedf3 = t754;
    *(uint8_t*)0x7fff001fedf2 = t755;
    *(uint8_t*)0x7fff001fedf1 = t756;
    *(uint64_t*)0x7fff001fedf0 = v8328;

    // 0x14116b28f: mov ecx, esi
    *(bytes<0>*)<sym> = t757;

    // 0x14116b29a: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t758;
    *(uint8_t*)0x7fff001feda6 = t759;
    *(uint8_t*)0x7fff001feda5 = t760;
    *(uint8_t*)0x7fff001feda4 = t761;
    *(uint8_t*)0x7fff001feda3 = t762;
    *(uint8_t*)0x7fff001feda2 = t763;
    *(uint8_t*)0x7fff001feda1 = t764;
    *(uint64_t*)0x7fff001feda0 = v8276;

    // 0x14116b2a4: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t765;
    *(uint8_t*)0x7fff001fedae = t766;
    *(uint8_t*)0x7fff001fedad = t767;
    *(uint8_t*)0x7fff001fedac = t768;
    *(uint8_t*)0x7fff001fedab = t769;
    *(uint8_t*)0x7fff001fedaa = t770;
    *(uint8_t*)0x7fff001feda9 = t771;
    *(uint64_t*)0x7fff001feda8 = v8381;

    // 0x14116b2da: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t772;
    *(uint8_t*)0x7fff001fedee = t773;
    *(uint8_t*)0x7fff001feded = t774;
    *(uint8_t*)0x7fff001fedec = t775;
    *(uint8_t*)0x7fff001fedeb = t776;
    *(uint8_t*)0x7fff001fedea = t777;
    *(uint8_t*)0x7fff001fede9 = t778;
    *(uint64_t*)0x7fff001fede8 = v8449;

    // 0x14116b33f: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v8237;

    // 0x14116b361: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v8618;

    // 0x14116b383: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t779;
    *(uint8_t*)0x7fff001fedfe = t780;
    *(uint8_t*)0x7fff001fedfd = t781;
    *(uint8_t*)0x7fff001fedfc = t782;
    *(uint8_t*)0x7fff001fedfb = t783;
    *(uint8_t*)0x7fff001fedfa = t784;
    *(uint8_t*)0x7fff001fedf9 = t785;
    *(uint64_t*)0x7fff001fedf8 = v8664;

    // 0x14116b397: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t786;
    *(uint8_t*)0x7fff001fee26 = t787;
    *(uint8_t*)0x7fff001fee25 = t788;
    *(uint8_t*)0x7fff001fee24 = t789;
    *(uint8_t*)0x7fff001fee23 = t790;
    *(uint8_t*)0x7fff001fee22 = t791;
    *(uint8_t*)0x7fff001fee21 = t792;
    *(uint64_t*)0x7fff001fee20 = v8693;

    // 0x14116b3e7: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v8274;

    // 0x14116b40f: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v8188;

    // 0x14116b42e: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x40;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x3d;
    *(uint64_t*)0x7fff001feca8 = v8860;

    // 0x14116b44c: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x40;
    *(uint8_t*)0x7fff001fecc2 = 0x1b;
    *(uint8_t*)0x7fff001fecc1 = 0x8d;
    *(uint64_t*)0x7fff001fecc0 = v8895;

    // 0x14116b45b: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v8030;

    // 0x14116b4f5: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v8295;

    // 0x14116b509: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9128;

    // 0x14116b518: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xf0;
    *(uint64_t*)0x7fff001fecf0 = v9145;

    // 0x14116b526: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v9172;

    // 0x14116b530: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x47;
    *(uint8_t*)0x7fff001fecb6 = 0x9e;
    *(uint8_t*)0x7fff001fecb5 = 0xdb;
    *(uint8_t*)0x7fff001fecb4 = 0x75;
    *(uint8_t*)0x7fff001fecb3 = 0xd1;
    *(uint8_t*)0x7fff001fecb2 = 0x6e;
    *(uint8_t*)0x7fff001fecb1 = 0xe1;
    *(uint64_t*)0x7fff001fecb0 = v9187;

    // 0x14116b544: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v9207;

    // 0x14116b55d: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v9249;

    // 0x14116b5a5: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9340;

    // 0x14116b5f0: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9436;

    // 0x14116b606: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x18;
    *(uint8_t*)0x7fff001fed7e = 0x6e;
    *(uint8_t*)0x7fff001fed7d = 0xd3;
    *(uint8_t*)0x7fff001fed7c = 0x8a;
    *(uint8_t*)0x7fff001fed7b = 0x22;
    *(uint8_t*)0x7fff001fed7a = 0x94;
    *(uint8_t*)0x7fff001fed79 = 0xea;
    *(uint64_t*)0x7fff001fed78 = v9465;

    // 0x14116b611: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t793;
    *(uint8_t*)0x7fff001fed6e = t794;
    *(uint8_t*)0x7fff001fed6d = t795;
    *(uint8_t*)0x7fff001fed6c = t796;
    *(uint8_t*)0x7fff001fed6b = t797;
    *(uint8_t*)0x7fff001fed6a = t798;
    *(uint8_t*)0x7fff001fed69 = t799;
    *(uint64_t*)0x7fff001fed68 = v9478;

    // 0x14116b61c: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t800;
    *(uint8_t*)0x7fff001fedd6 = t801;
    *(uint8_t*)0x7fff001fedd5 = t802;
    *(uint8_t*)0x7fff001fedd4 = t803;
    *(uint8_t*)0x7fff001fedd3 = t804;
    *(uint8_t*)0x7fff001fedd2 = t805;
    *(uint8_t*)0x7fff001fedd1 = t806;
    *(uint64_t*)0x7fff001fedd0 = v9491;

    // 0x14116b624: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x60;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x4;
    *(uint64_t*)0x7fff001fecc8 = v9504;

    // 0x14116b632: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t807;
    *(uint8_t*)0x7fff001fedc6 = t808;
    *(uint8_t*)0x7fff001fedc5 = t809;
    *(uint8_t*)0x7fff001fedc4 = t810;
    *(uint8_t*)0x7fff001fedc3 = t811;
    *(uint8_t*)0x7fff001fedc2 = t812;
    *(uint8_t*)0x7fff001fedc1 = t813;
    *(uint64_t*)0x7fff001fedc0 = v9517;

    // 0x14116b63d: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t814;
    *(uint8_t*)0x7fff001fed3e = t815;
    *(uint8_t*)0x7fff001fed3d = t816;
    *(uint8_t*)0x7fff001fed3c = t817;
    *(uint8_t*)0x7fff001fed3b = t818;
    *(uint8_t*)0x7fff001fed3a = t819;
    *(uint8_t*)0x7fff001fed39 = t820;
    *(uint64_t*)0x7fff001fed38 = v9530;

    // 0x14116b652: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t821;
    *(uint8_t*)0x7fff001fed16 = t822;
    *(uint8_t*)0x7fff001fed15 = t823;
    *(uint8_t*)0x7fff001fed14 = t824;
    *(uint8_t*)0x7fff001fed13 = t825;
    *(uint8_t*)0x7fff001fed12 = t826;
    *(uint8_t*)0x7fff001fed11 = t827;
    *(uint64_t*)0x7fff001fed10 = v9545;

    // 0x14116b660: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v9558;

    // 0x14116b66e: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v9571;

    // 0x14116b67c: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t828;
    *(uint8_t*)0x7fff001fecee = t829;
    *(uint8_t*)0x7fff001feced = t830;
    *(uint8_t*)0x7fff001fecec = t831;
    *(uint8_t*)0x7fff001feceb = t832;
    *(uint8_t*)0x7fff001fecea = t833;
    *(uint8_t*)0x7fff001fece9 = t834;
    *(uint64_t*)0x7fff001fece8 = v9584;

    // 0x14116b68a: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v9597;

    // 0x14116b698: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9610;

    // 0x14116b6a6: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t835;
    *(uint8_t*)0x7fff001fecd6 = t836;
    *(uint8_t*)0x7fff001fecd5 = t837;
    *(uint8_t*)0x7fff001fecd4 = t838;
    *(uint8_t*)0x7fff001fecd3 = t839;
    *(uint8_t*)0x7fff001fecd2 = t840;
    *(uint8_t*)0x7fff001fecd1 = t841;
    *(uint64_t*)0x7fff001fecd0 = v9623;

    // 0x14116b6b4: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0xb1;
    *(uint8_t*)0x7fff001fecbe = 0x2f;
    *(uint8_t*)0x7fff001fecbd = 0x96;
    *(uint8_t*)0x7fff001fecbc = 0xa;
    *(uint8_t*)0x7fff001fecbb = 0x58;
    *(uint8_t*)0x7fff001fecba = 0x9c;
    *(uint8_t*)0x7fff001fecb9 = 0x19;
    *(uint64_t*)0x7fff001fecb8 = v9636;

    // 0x14116b6c2: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x37;
    *(uint8_t*)0x7fff001fed36 = 0xcb;
    *(uint8_t*)0x7fff001fed35 = 0x87;
    *(uint8_t*)0x7fff001fed34 = 0x9f;
    *(uint8_t*)0x7fff001fed33 = 0xdd;
    *(uint8_t*)0x7fff001fed32 = 0x8b;
    *(uint8_t*)0x7fff001fed31 = 0x1c;
    *(uint64_t*)0x7fff001fed30 = v9649;

    // 0x14116b6d8: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v9666;

    // 0x14116b6e0: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9679;

    // 0x14116b723: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9742;

    // 0x14116b775: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9844;

    // 0x14116b786: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v9543;

    // 0x14116b80d: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xff;
    *(uint8_t*)0x7fff001fed56 = 0xd5;
    *(uint8_t*)0x7fff001fed55 = 0x55;
    *(uint8_t*)0x7fff001fed54 = 0xe4;
    *(uint8_t*)0x7fff001fed53 = 0xcf;
    *(uint8_t*)0x7fff001fed52 = 0xb5;
    *(uint8_t*)0x7fff001fed51 = 0xdf;
    *(uint64_t*)0x7fff001fed50 = v10016;

    // 0x14116b856: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v10113;

    // 0x14116b902: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v10311;

    // 0x14116b927: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v9916;

    // 0x14116b963: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe5b76c71af3439fc;

    // 0x14116b977: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v10450;

    // 0x14116b9ad: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x8f;
    *(uint8_t*)0x7fff001fed1e = 0xaa;
    *(uint8_t*)0x7fff001fed1d = 0xf6;
    *(uint8_t*)0x7fff001fed1c = 0xc8;
    *(uint8_t*)0x7fff001fed1b = 0xe4;
    *(uint8_t*)0x7fff001fed1a = 0xf6;
    *(uint8_t*)0x7fff001fed19 = 0xa3;
    *(uint64_t*)0x7fff001fed18 = v10525;

    // 0x14116b9ff: mov ecx, edx
    *(bytes<0>*)<sym> = t842;

    // 0x14116ba31: mov ecx, edx
    *(bytes<0>*)<sym> = t843;

    // 0x14116ba70: mov ecx, edx
    *(bytes<0>*)<sym> = t844;

    // 0x14116baa6: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v10825;

    // 0x14116bada: mov ecx, edx
    *(bytes<0>*)<sym> = t845;

    // 0x14116baf8: cmp r11, rcx
    *(bytes<0>*)<sym> = t846;

    // 0x14116bb24: mov ecx, edx
    *(bytes<0>*)<sym> = t847;

    // 0x14116bb29: movzx eax, bl
    *(bytes<0>*)<sym> = t848;
    *(bytes<0>*)<sym> = t849;

    // 0x14116bb2c: and esi, eax
    *(bytes<0>*)<sym> = t850;

    // 0x14116bb2e: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t851;
    *(uint8_t*)0x7fff001fee26 = t852;
    *(uint8_t*)0x7fff001fee25 = t853;
    *(uint8_t*)0x7fff001fee24 = t854;
    *(uint8_t*)0x7fff001fee23 = t855;
    *(uint8_t*)0x7fff001fee22 = t856;
    *(uint8_t*)0x7fff001fee21 = t857;
    *(uint64_t*)0x7fff001fee20 = v10994;

    // 0x14116bb3c: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t858;
    *(uint8_t*)0x7fff001fed46 = t859;
    *(uint8_t*)0x7fff001fed45 = t860;
    *(uint8_t*)0x7fff001fed44 = t861;
    *(uint8_t*)0x7fff001fed43 = t862;
    *(uint8_t*)0x7fff001fed42 = t863;
    *(uint8_t*)0x7fff001fed41 = t864;
    *(uint64_t*)0x7fff001fed40 = v11023;

    // 0x14116bb4f: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v10842;

    // 0x14116bc42: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v11335;

    // 0x14116bc91: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x71aea935d2dd7293;

    // 0x14116bcce: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x6c;
    *(uint8_t*)0x7fff001fed66 = 0xf;
    *(uint8_t*)0x7fff001fed65 = 0x3;
    *(uint8_t*)0x7fff001fed64 = 0x2b;
    *(uint8_t*)0x7fff001fed63 = 0x64;
    *(uint8_t*)0x7fff001fed62 = 0x58;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v11513;

    // 0x14116bd10: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v11495;

    // 0x14116bd17: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t865;
    *(uint8_t*)0x7fff001fedde = t866;
    *(uint8_t*)0x7fff001feddd = t867;
    *(uint8_t*)0x7fff001feddc = t868;
    *(uint8_t*)0x7fff001feddb = t869;
    *(uint8_t*)0x7fff001fedda = t870;
    *(uint8_t*)0x7fff001fedd9 = t871;
    *(uint64_t*)0x7fff001fedd8 = v11618;

    // 0x14116bd5c: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11681;

    // 0x14116be30: cmp rdx, rax
    *(bytes<0>*)<sym> = v11946;

    // 0x14116be37: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x14116becb: cmp rdx, rax
    *(bytes<0>*)<sym> = v12088;

    // 0x14116bed7: cmp rcx, rdx
    *(bytes<0>*)<sym> = v12148;

    // 0x14116bf3b: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t872;
    *(uint8_t*)0x7fff001fedae = t873;
    *(uint8_t*)0x7fff001fedad = t874;
    *(uint8_t*)0x7fff001fedac = t875;
    *(uint8_t*)0x7fff001fedab = t876;
    *(uint8_t*)0x7fff001fedaa = t877;
    *(uint8_t*)0x7fff001feda9 = t878;
    *(uint64_t*)0x7fff001feda8 = v12358;

    // 0x14116bf61: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v12381;

    // 0x14116bf6b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t879;
    *(uint8_t*)0x7fff001fedee = t880;
    *(uint8_t*)0x7fff001feded = t881;
    *(uint8_t*)0x7fff001fedec = t882;
    *(uint8_t*)0x7fff001fedeb = t883;
    *(uint8_t*)0x7fff001fedea = t884;
    *(uint8_t*)0x7fff001fede9 = t885;
    *(uint64_t*)0x7fff001fede8 = v12411;

    // 0x14116bf88: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t886;
    *(uint8_t*)0x7fff001fedc6 = t887;
    *(uint8_t*)0x7fff001fedc5 = t888;
    *(uint8_t*)0x7fff001fedc4 = t889;
    *(uint8_t*)0x7fff001fedc3 = t890;
    *(uint8_t*)0x7fff001fedc2 = t891;
    *(uint8_t*)0x7fff001fedc1 = t892;
    *(uint64_t*)0x7fff001fedc0 = v12442;

    // 0x14116bfdf: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v12523;

    // 0x14116bfea: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v12540;

    // 0x14116bff0: cmp qword ptr [rbp - 0xe0], 0
    *(bytes<0>*)<sym> = v10016;

    // 0x14116c074: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t893;
    *(uint8_t*)0x7fff001fedd6 = t894;
    *(uint8_t*)0x7fff001fedd5 = t895;
    *(uint8_t*)0x7fff001fedd4 = t896;
    *(uint8_t*)0x7fff001fedd3 = t855;
    *(uint8_t*)0x7fff001fedd2 = t856;
    *(uint8_t*)0x7fff001fedd1 = t857;
    *(uint64_t*)0x7fff001fedd0 = v12694;

    // 0x14116c082: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t897;
    *(uint8_t*)0x7fff001fedb6 = t898;
    *(uint8_t*)0x7fff001fedb5 = t899;
    *(uint8_t*)0x7fff001fedb4 = t900;
    *(uint8_t*)0x7fff001fedb3 = t901;
    *(uint8_t*)0x7fff001fedb2 = t902;
    *(uint8_t*)0x7fff001fedb1 = t903;
    *(uint64_t*)0x7fff001fedb0 = v12723;

    // 0x14116c0a6: cmp rsi, rax
    *(bytes<0>*)<sym> = v12763;

    // 0x14116c0c6: cmp r8, rsi
    *(bytes<0>*)<sym> = v12826;

    // 0x14116c13a: cmp rcx, r8
    *(bytes<0>*)<sym> = v12975;

    // 0x14116c160: cmp rsi, rcx
    *(bytes<0>*)<sym> = v13038;

    // 0x14116c17e: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8d;
    *(uint64_t*)0x7fff001ff008 = v13081;

    // 0x14116c18d: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t904;
    *(uint8_t*)0x7fff001fee46 = t905;
    *(uint8_t*)0x7fff001fee45 = t906;
    *(uint8_t*)0x7fff001fee44 = t907;
    *(uint8_t*)0x7fff001fee43 = t908;
    *(uint8_t*)0x7fff001fee42 = t909;
    *(uint8_t*)0x7fff001fee41 = t910;
    *(uint64_t*)0x7fff001fee40 = v13100;

    // 0x14116c191: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t911;
    *(uint8_t*)0x7fff001fee4e = t912;
    *(uint8_t*)0x7fff001fee4d = t913;
    *(uint8_t*)0x7fff001fee4c = t914;
    *(uint8_t*)0x7fff001fee4b = t915;
    *(uint8_t*)0x7fff001fee4a = t916;
    *(uint8_t*)0x7fff001fee49 = t917;
    *(uint64_t*)0x7fff001fee48 = v11835;

    // 0x14116c19d: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t918;
    *(uint8_t*)0x7fff001fee76 = t919;
    *(uint8_t*)0x7fff001fee75 = t920;
    *(uint8_t*)0x7fff001fee74 = t921;
    *(uint8_t*)0x7fff001fee73 = t922;
    *(uint8_t*)0x7fff001fee72 = t923;
    *(uint8_t*)0x7fff001fee71 = t924;
    *(uint64_t*)0x7fff001fee70 = v13124;

    // 0x14116c1a6: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t925;
    *(uint8_t*)0x7fff001fee96 = t926;
    *(uint8_t*)0x7fff001fee95 = t927;
    *(uint8_t*)0x7fff001fee94 = t928;
    *(uint8_t*)0x7fff001fee93 = t929;
    *(uint8_t*)0x7fff001fee92 = t930;
    *(uint8_t*)0x7fff001fee91 = t931;
    *(uint64_t*)0x7fff001fee90 = v13137;

    // 0x14116c1af: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t932;
    *(uint8_t*)0x7fff001feece = t933;
    *(uint8_t*)0x7fff001feecd = t934;
    *(uint8_t*)0x7fff001feecc = t935;
    *(uint8_t*)0x7fff001feecb = t936;
    *(uint8_t*)0x7fff001feeca = t937;
    *(uint8_t*)0x7fff001feec9 = t938;
    *(uint64_t*)0x7fff001feec8 = v13150;

    // 0x14116c1b7: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t939;
    *(uint8_t*)0x7fff001fef2e = t940;
    *(uint8_t*)0x7fff001fef2d = t941;
    *(uint8_t*)0x7fff001fef2c = t942;
    *(uint8_t*)0x7fff001fef2b = t943;
    *(uint8_t*)0x7fff001fef2a = t944;
    *(uint8_t*)0x7fff001fef29 = t945;
    *(uint64_t*)0x7fff001fef28 = v12503;

    // 0x14116c1fb: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t946;
    *(uint8_t*)0x7fff001fef36 = t947;
    *(uint8_t*)0x7fff001fef35 = t948;
    *(uint8_t*)0x7fff001fef34 = t949;
    *(uint8_t*)0x7fff001fef33 = t950;
    *(uint8_t*)0x7fff001fef32 = t951;
    *(uint8_t*)0x7fff001fef31 = t952;
    *(uint64_t*)0x7fff001fef30 = v13257;

    // 0x14116c233: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t953;
    *(uint8_t*)0x7fff001fef3e = t954;
    *(uint8_t*)0x7fff001fef3d = t955;
    *(uint8_t*)0x7fff001fef3c = t956;
    *(uint8_t*)0x7fff001fef3b = t957;
    *(uint8_t*)0x7fff001fef3a = t958;
    *(uint8_t*)0x7fff001fef39 = t959;
    *(uint64_t*)0x7fff001fef38 = v13290;

    // 0x14116c25b: mov qword ptr [r12 + 0x108], rax
    *(uint64_t*)0x7fff001fef48 = v13371;

    // 0x14116c27e: mov qword ptr [r12 + 0x128], rax
    *(uint64_t*)0x7fff001fef68 = v13425;

    // 0x14116c2a2: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t960;
    *(uint8_t*)0x7fff001fef96 = t961;
    *(uint8_t*)0x7fff001fef95 = t962;
    *(uint8_t*)0x7fff001fef94 = t963;
    *(uint8_t*)0x7fff001fef93 = t964;
    *(uint8_t*)0x7fff001fef92 = t965;
    *(uint8_t*)0x7fff001fef91 = t966;
    *(uint64_t*)0x7fff001fef90 = v13456;

    // 0x14116c311: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v13550;

    // 0x14116c319: mov qword ptr [r12 + 0x168], rcx
    *(uint64_t*)0x7fff001fefa8 = v13560;

    // 0x14116c381: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t967;
    *(uint8_t*)0x7fff001fefb6 = t968;
    *(uint8_t*)0x7fff001fefb5 = t969;
    *(uint8_t*)0x7fff001fefb4 = t970;
    *(uint8_t*)0x7fff001fefb3 = t971;
    *(uint8_t*)0x7fff001fefb2 = t972;
    *(uint8_t*)0x7fff001fefb1 = t973;
    *(uint64_t*)0x7fff001fefb0 = v13711;

    // 0x14116c3ab: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x8;

    // 0x14116c46d: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t974;
    *(uint8_t*)0x7fff001fefde = t975;
    *(uint8_t*)0x7fff001fefdd = t976;
    *(uint8_t*)0x7fff001fefdc = t977;
    *(uint8_t*)0x7fff001fefdb = t978;
    *(uint8_t*)0x7fff001fefda = t979;
    *(uint8_t*)0x7fff001fefd9 = t980;
    *(uint64_t*)0x7fff001fefd8 = v13979;

    // 0x14116c48c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t981;
    *(uint8_t*)0x7fff001fefe6 = t982;
    *(uint8_t*)0x7fff001fefe5 = t983;
    *(uint8_t*)0x7fff001fefe4 = t984;
    *(uint8_t*)0x7fff001fefe3 = t985;
    *(uint8_t*)0x7fff001fefe2 = t986;
    *(uint8_t*)0x7fff001fefe1 = t987;
    *(uint64_t*)0x7fff001fefe0 = v14020;

    // 0x14116c49e: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v14039;

    // 0x14116c4cb: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t988;
    *(uint8_t*)0x7fff001feff6 = t989;
    *(uint8_t*)0x7fff001feff5 = t990;
    *(uint8_t*)0x7fff001feff4 = t991;
    *(uint8_t*)0x7fff001feff3 = t992;
    *(uint8_t*)0x7fff001feff2 = t993;
    *(uint8_t*)0x7fff001feff1 = t994;
    *(uint64_t*)0x7fff001feff0 = v14078;

    // 0x14043b1bd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xb1;
    *(uint64_t*)0x7fff001feff8 = 0x14043b1c1;

    // 0x1403cfba7: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x1403cfbac;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t995;
    *(uint8_t*)0x7fff001fee3e = t996;
    *(uint8_t*)0x7fff001fee3d = t997;
    *(uint8_t*)0x7fff001fee3c = t998;
    *(uint8_t*)0x7fff001fee3b = t999;
    *(uint8_t*)0x7fff001fee3a = t1000;
    *(uint8_t*)0x7fff001fee39 = t1001;
    *(uint64_t*)0x7fff001fee38 = v14325;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t1002;
    *(uint8_t*)0x7fff001fee66 = t1003;
    *(uint8_t*)0x7fff001fee65 = t1004;
    *(uint8_t*)0x7fff001fee64 = t1005;
    *(uint8_t*)0x7fff001fee63 = t1006;
    *(uint8_t*)0x7fff001fee62 = t1007;
    *(uint8_t*)0x7fff001fee61 = t1008;
    *(uint64_t*)0x7fff001fee60 = v14331;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v14335;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t1009;
    *(uint8_t*)0x7fff001fee86 = t1010;
    *(uint8_t*)0x7fff001fee85 = t1011;
    *(uint8_t*)0x7fff001fee84 = t1012;
    *(uint8_t*)0x7fff001fee83 = t1013;
    *(uint8_t*)0x7fff001fee82 = t1014;
    *(uint8_t*)0x7fff001fee81 = t1015;
    *(uint64_t*)0x7fff001fee80 = v14337;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t1016;
    *(uint8_t*)0x7fff001feebe = t1017;
    *(uint8_t*)0x7fff001feebd = t1018;
    *(uint8_t*)0x7fff001feebc = t1019;
    *(uint8_t*)0x7fff001feebb = t1020;
    *(uint8_t*)0x7fff001feeba = t1021;
    *(uint8_t*)0x7fff001feeb9 = t1022;
    *(uint64_t*)0x7fff001feeb8 = v14345;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fee2f = t1023;
    *(uint8_t*)0x7fff001fee2e = t1024;
    *(uint8_t*)0x7fff001fee2d = t1025;
    *(uint8_t*)0x7fff001fee2c = t1026;
    *(uint8_t*)0x7fff001fee2b = t1027;
    *(uint8_t*)0x7fff001fee2a = t1028;
    *(uint8_t*)0x7fff001fee29 = t1029;
    *(uint64_t*)0x7fff001fee28 = v14357;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v14611;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fee2f = t1030;
    *(uint8_t*)0x7fff001fee2e = t1031;
    *(uint8_t*)0x7fff001fee2d = t1032;
    *(uint8_t*)0x7fff001fee2c = t1033;
    *(uint8_t*)0x7fff001fee2b = t1034;
    *(uint8_t*)0x7fff001fee2a = t1035;
    *(uint8_t*)0x7fff001fee29 = t1036;
    *(uint64_t*)0x7fff001fee28 = v14625;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v14659;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = t1037;
    *(uint8_t*)0x7fff001fee26 = t1038;
    *(uint8_t*)0x7fff001fee25 = t1039;
    *(uint8_t*)0x7fff001fee24 = t1040;
    *(uint8_t*)0x7fff001fee23 = t1041;
    *(uint8_t*)0x7fff001fee22 = t1042;
    *(uint8_t*)0x7fff001fee21 = t1043;
    *(uint64_t*)0x7fff001fee20 = v14672;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t1044;
    *(uint8_t*)0x7fff001fee1e = t1045;
    *(uint8_t*)0x7fff001fee1d = t1046;
    *(uint8_t*)0x7fff001fee1c = t1047;
    *(uint8_t*)0x7fff001fee1b = t1048;
    *(uint8_t*)0x7fff001fee1a = t1049;
    *(uint8_t*)0x7fff001fee19 = t1050;
    *(uint64_t*)0x7fff001fee18 = v14375;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v14734;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t1051;
    *(uint8_t*)0x7fff001fef1e = t1052;
    *(uint8_t*)0x7fff001fef1d = t1053;
    *(uint8_t*)0x7fff001fef1c = t1054;
    *(uint8_t*)0x7fff001fef1b = t1055;
    *(uint8_t*)0x7fff001fef1a = t1056;
    *(uint8_t*)0x7fff001fef19 = t1057;
    *(uint64_t*)0x7fff001fef18 = v14355;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = t1058;
    *(uint8_t*)0x7fff001fef26 = t1059;
    *(uint8_t*)0x7fff001fef25 = t1060;
    *(uint8_t*)0x7fff001fef24 = t1061;
    *(uint8_t*)0x7fff001fef23 = t1062;
    *(uint8_t*)0x7fff001fef22 = t1063;
    *(uint8_t*)0x7fff001fef21 = t1064;
    *(uint64_t*)0x7fff001fef20 = v14750;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t1065;
    *(uint8_t*)0x7fff001fef2e = t1066;
    *(uint8_t*)0x7fff001fef2d = t1067;
    *(uint8_t*)0x7fff001fef2c = t1068;
    *(uint8_t*)0x7fff001fef2b = t1069;
    *(uint8_t*)0x7fff001fef2a = t1070;
    *(uint8_t*)0x7fff001fef29 = t1071;
    *(uint64_t*)0x7fff001fef28 = v14359;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t1072;
    *(uint8_t*)0x7fff001fef36 = t1073;
    *(uint8_t*)0x7fff001fef35 = t1074;
    *(uint8_t*)0x7fff001fef34 = t1075;
    *(uint8_t*)0x7fff001fef33 = t1076;
    *(uint8_t*)0x7fff001fef32 = t1077;
    *(uint8_t*)0x7fff001fef31 = t1078;
    *(uint64_t*)0x7fff001fef30 = v14361;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v14363;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t1079;
    *(uint8_t*)0x7fff001fef56 = t1080;
    *(uint8_t*)0x7fff001fef55 = t1081;
    *(uint8_t*)0x7fff001fef54 = t1082;
    *(uint8_t*)0x7fff001fef53 = t1083;
    *(uint8_t*)0x7fff001fef52 = t1084;
    *(uint8_t*)0x7fff001fef51 = t1085;
    *(uint64_t*)0x7fff001fef50 = v14367;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v14369;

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
    *(uint8_t*)0x7fff001fef87 = t1086;
    *(uint8_t*)0x7fff001fef86 = t1087;
    *(uint8_t*)0x7fff001fef85 = t1088;
    *(uint8_t*)0x7fff001fef84 = t1089;
    *(uint8_t*)0x7fff001fef83 = t1090;
    *(uint8_t*)0x7fff001fef82 = t1091;
    *(uint8_t*)0x7fff001fef81 = t1092;
    *(uint64_t*)0x7fff001fef80 = v14747;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t1093;
    *(uint8_t*)0x7fff001fef8e = t1094;
    *(uint8_t*)0x7fff001fef8d = t1095;
    *(uint8_t*)0x7fff001fef8c = t1096;
    *(uint8_t*)0x7fff001fef8b = t1097;
    *(uint8_t*)0x7fff001fef8a = t1098;
    *(uint8_t*)0x7fff001fef89 = t1099;
    *(uint64_t*)0x7fff001fef88 = v14377;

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
    *(uint8_t*)0x7fff001fefa7 = t1100;
    *(uint8_t*)0x7fff001fefa6 = t1101;
    *(uint8_t*)0x7fff001fefa5 = t1102;
    *(uint8_t*)0x7fff001fefa4 = t1103;
    *(uint8_t*)0x7fff001fefa3 = t1104;
    *(uint8_t*)0x7fff001fefa2 = t1105;
    *(uint8_t*)0x7fff001fefa1 = t1106;
    *(uint64_t*)0x7fff001fefa0 = v14381;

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
    *(uint64_t*)0x7fff001fefd0 = v15050;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v15072;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1107;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v14438;
    *(uint8_t*)0x7fff001fedde = v14439;
    *(uint8_t*)0x7fff001feddd = v14440;
    *(uint8_t*)0x7fff001feddc = v14441;
    *(uint8_t*)0x7fff001feddb = v14442;
    *(uint8_t*)0x7fff001fedda = v14443;
    *(uint8_t*)0x7fff001fedd9 = v14444;
    *(uint8_t*)0x7fff001fedd7 = v14419;
    *(uint8_t*)0x7fff001fedd6 = v14420;
    *(uint8_t*)0x7fff001fedd5 = v14421;
    *(uint8_t*)0x7fff001fedd4 = v14422;
    *(uint8_t*)0x7fff001fedd3 = v14423;
    *(uint8_t*)0x7fff001fedd2 = v14424;
    *(uint8_t*)0x7fff001fedd1 = v14425;
    *(uint128_t*)0x7fff001fedd0 = v15105;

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
    *(bytes<0>*)<sym> = t1108;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = v14468;
    *(uint8_t*)0x7fff001fedfe = v14469;
    *(uint8_t*)0x7fff001fedfd = v14470;
    *(uint8_t*)0x7fff001fedfc = v14471;
    *(uint8_t*)0x7fff001fedfb = v14472;
    *(uint8_t*)0x7fff001fedfa = v14473;
    *(uint8_t*)0x7fff001fedf9 = v14474;
    *(uint8_t*)0x7fff001fedf7 = v14449;
    *(uint8_t*)0x7fff001fedf6 = v14450;
    *(uint8_t*)0x7fff001fedf5 = v14451;
    *(uint8_t*)0x7fff001fedf4 = v14452;
    *(uint8_t*)0x7fff001fedf3 = v14453;
    *(uint8_t*)0x7fff001fedf2 = v14454;
    *(uint8_t*)0x7fff001fedf1 = v14455;
    *(uint128_t*)0x7fff001fedf0 = v15182;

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
    *(bytes<0>*)<sym> = t1109;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v14509;
    *(uint8_t*)0x7fff001fee1e = v14510;
    *(uint8_t*)0x7fff001fee1d = v14511;
    *(uint8_t*)0x7fff001fee1c = v14512;
    *(uint8_t*)0x7fff001fee1b = v14513;
    *(uint8_t*)0x7fff001fee1a = v14514;
    *(uint8_t*)0x7fff001fee19 = v14515;
    *(uint8_t*)0x7fff001fee17 = v14498;
    *(uint8_t*)0x7fff001fee16 = v14499;
    *(uint8_t*)0x7fff001fee15 = v14500;
    *(uint8_t*)0x7fff001fee14 = v14501;
    *(uint8_t*)0x7fff001fee13 = v14502;
    *(uint8_t*)0x7fff001fee12 = v14503;
    *(uint8_t*)0x7fff001fee11 = v14504;
    *(uint128_t*)0x7fff001fee10 = v15259;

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
    *(bytes<0>*)<sym> = t1110;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = v14615;
    *(uint8_t*)0x7fff001fee5e = v14616;
    *(uint8_t*)0x7fff001fee5d = v14617;
    *(uint8_t*)0x7fff001fee5c = v14618;
    *(uint8_t*)0x7fff001fee5b = v14619;
    *(uint8_t*)0x7fff001fee5a = v14620;
    *(uint8_t*)0x7fff001fee59 = v14621;
    *(uint8_t*)0x7fff001fee58 = v14622;
    *(uint8_t*)0x7fff001fee57 = v14577;
    *(uint8_t*)0x7fff001fee56 = v14578;
    *(uint8_t*)0x7fff001fee55 = v14579;
    *(uint8_t*)0x7fff001fee54 = v14580;
    *(uint8_t*)0x7fff001fee53 = v14581;
    *(uint8_t*)0x7fff001fee52 = v14582;
    *(uint8_t*)0x7fff001fee51 = v14583;
    *(uint128_t*)0x7fff001fee50 = v15412;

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
    *(bytes<0>*)<sym> = t1111;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v14805;
    *(uint8_t*)0x7fff001feebe = v14806;
    *(uint8_t*)0x7fff001feebd = v14807;
    *(uint8_t*)0x7fff001feebc = v14808;
    *(uint8_t*)0x7fff001feebb = v14809;
    *(uint8_t*)0x7fff001feeba = v14810;
    *(uint8_t*)0x7fff001feeb9 = v14811;
    *(uint8_t*)0x7fff001feeb7 = v14794;
    *(uint8_t*)0x7fff001feeb6 = v14795;
    *(uint8_t*)0x7fff001feeb5 = v14796;
    *(uint8_t*)0x7fff001feeb4 = v14797;
    *(uint8_t*)0x7fff001feeb3 = v14798;
    *(uint8_t*)0x7fff001feeb2 = v14799;
    *(uint8_t*)0x7fff001feeb1 = v14800;
    *(uint128_t*)0x7fff001feeb0 = v15641;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1112;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = v14827;
    *(uint8_t*)0x7fff001feece = v14828;
    *(uint8_t*)0x7fff001feecd = v14829;
    *(uint8_t*)0x7fff001feecc = v14830;
    *(uint8_t*)0x7fff001feecb = v14831;
    *(uint8_t*)0x7fff001feeca = v14832;
    *(uint8_t*)0x7fff001feec9 = v14833;
    *(uint8_t*)0x7fff001feec7 = v14816;
    *(uint8_t*)0x7fff001feec6 = v14817;
    *(uint8_t*)0x7fff001feec5 = v14818;
    *(uint8_t*)0x7fff001feec4 = v14819;
    *(uint8_t*)0x7fff001feec3 = v14820;
    *(uint8_t*)0x7fff001feec2 = v14821;
    *(uint8_t*)0x7fff001feec1 = v14822;
    *(uint128_t*)0x7fff001feec0 = v15680;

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
    *(bytes<0>*)<sym> = t1113;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v14868;
    *(uint8_t*)0x7fff001feeee = v14869;
    *(uint8_t*)0x7fff001feeed = v14870;
    *(uint8_t*)0x7fff001feeec = v14871;
    *(uint8_t*)0x7fff001feeeb = v14872;
    *(uint8_t*)0x7fff001feeea = v14873;
    *(uint8_t*)0x7fff001feee9 = v14874;
    *(uint8_t*)0x7fff001feee7 = v14849;
    *(uint8_t*)0x7fff001feee6 = v14850;
    *(uint8_t*)0x7fff001feee5 = v14851;
    *(uint8_t*)0x7fff001feee4 = v14852;
    *(uint8_t*)0x7fff001feee3 = v14853;
    *(uint8_t*)0x7fff001feee2 = v14854;
    *(uint8_t*)0x7fff001feee1 = v14855;
    *(uint128_t*)0x7fff001feee0 = v15757;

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
    *(bytes<0>*)<sym> = t1114;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = v14928;
    *(uint8_t*)0x7fff001fef1e = v14929;
    *(uint8_t*)0x7fff001fef1d = v14930;
    *(uint8_t*)0x7fff001fef1c = v14931;
    *(uint8_t*)0x7fff001fef1b = v14932;
    *(uint8_t*)0x7fff001fef1a = v14933;
    *(uint8_t*)0x7fff001fef19 = v14934;
    *(uint8_t*)0x7fff001fef17 = v14909;
    *(uint8_t*)0x7fff001fef16 = v14910;
    *(uint8_t*)0x7fff001fef15 = v14911;
    *(uint8_t*)0x7fff001fef14 = v14912;
    *(uint8_t*)0x7fff001fef13 = v14913;
    *(uint8_t*)0x7fff001fef12 = v14914;
    *(uint8_t*)0x7fff001fef11 = v14915;
    *(uint128_t*)0x7fff001fef10 = v15872;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1115;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = v14958;
    *(uint8_t*)0x7fff001fef2e = v14959;
    *(uint8_t*)0x7fff001fef2d = v14960;
    *(uint8_t*)0x7fff001fef2c = v14961;
    *(uint8_t*)0x7fff001fef2b = v14962;
    *(uint8_t*)0x7fff001fef2a = v14963;
    *(uint8_t*)0x7fff001fef29 = v14964;
    *(uint8_t*)0x7fff001fef27 = v14939;
    *(uint8_t*)0x7fff001fef26 = v14940;
    *(uint8_t*)0x7fff001fef25 = v14941;
    *(uint8_t*)0x7fff001fef24 = v14942;
    *(uint8_t*)0x7fff001fef23 = v14943;
    *(uint8_t*)0x7fff001fef22 = v14944;
    *(uint8_t*)0x7fff001fef21 = v14945;
    *(uint128_t*)0x7fff001fef20 = v15911;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1116;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef3f = v14969;
    *(uint8_t*)0x7fff001fef3e = v14970;
    *(uint8_t*)0x7fff001fef3d = v14971;
    *(uint8_t*)0x7fff001fef3c = v14972;
    *(uint8_t*)0x7fff001fef3b = v14973;
    *(uint8_t*)0x7fff001fef3a = v14974;
    *(uint8_t*)0x7fff001fef39 = v14975;
    *(uint8_t*)0x7fff001fef37 = v14950;
    *(uint8_t*)0x7fff001fef36 = v14951;
    *(uint8_t*)0x7fff001fef35 = v14952;
    *(uint8_t*)0x7fff001fef34 = v14953;
    *(uint8_t*)0x7fff001fef33 = v14954;
    *(uint8_t*)0x7fff001fef32 = v14955;
    *(uint8_t*)0x7fff001fef31 = v14956;
    *(uint128_t*)0x7fff001fef30 = v15950;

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
    *(uint8_t*)0x7fff001fedc7 = t1079;
    *(uint8_t*)0x7fff001fedc6 = t1080;
    *(uint8_t*)0x7fff001fedc5 = t1081;
    *(uint8_t*)0x7fff001fedc4 = t1082;
    *(uint8_t*)0x7fff001fedc3 = t1083;
    *(uint8_t*)0x7fff001fedc2 = t1084;
    *(uint8_t*)0x7fff001fedc1 = t1085;
    *(uint64_t*)0x7fff001fedc0 = v14367;

    // 0x14140712b: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fedaf = t1117;
    *(uint8_t*)0x7fff001fedae = t1118;
    *(uint8_t*)0x7fff001fedad = t1119;
    *(uint8_t*)0x7fff001fedac = t1120;
    *(uint8_t*)0x7fff001fedab = t1121;
    *(uint8_t*)0x7fff001fedaa = t1122;
    *(uint8_t*)0x7fff001feda9 = t1123;
    *(uint64_t*)0x7fff001feda8 = v16106;

    // 0x141407139: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001feda7 = t1124;
    *(uint8_t*)0x7fff001feda6 = t1125;
    *(uint8_t*)0x7fff001feda5 = t1126;
    *(uint8_t*)0x7fff001feda4 = t1127;
    *(uint8_t*)0x7fff001feda3 = t1128;
    *(uint8_t*)0x7fff001feda2 = t1129;
    *(uint8_t*)0x7fff001feda1 = t1130;
    *(uint64_t*)0x7fff001feda0 = v16121;

    // 0x141407145: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fed9f = t1131;
    *(uint8_t*)0x7fff001fed9e = t1132;
    *(uint8_t*)0x7fff001fed9d = t1133;
    *(uint8_t*)0x7fff001fed9c = t1134;
    *(uint8_t*)0x7fff001fed9b = t1135;
    *(uint8_t*)0x7fff001fed9a = t1136;
    *(uint8_t*)0x7fff001fed99 = t1137;
    *(uint64_t*)0x7fff001fed98 = v16134;

    // 0x141407161: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fed97 = t1138;
    *(uint8_t*)0x7fff001fed96 = t1139;
    *(uint8_t*)0x7fff001fed95 = t1140;
    *(uint8_t*)0x7fff001fed94 = t1141;
    *(uint8_t*)0x7fff001fed93 = t1142;
    *(uint8_t*)0x7fff001fed92 = t1143;
    *(uint8_t*)0x7fff001fed91 = t1144;
    *(uint64_t*)0x7fff001fed90 = v16151;

    // 0x14140717d: mov qword ptr [rsi - 8], rcx
    *(uint8_t*)0x7fff001feff7 = t1124;
    *(uint8_t*)0x7fff001feff6 = t1125;
    *(uint8_t*)0x7fff001feff5 = t1126;
    *(uint8_t*)0x7fff001feff4 = t1127;
    *(uint8_t*)0x7fff001feff3 = t1128;
    *(uint8_t*)0x7fff001feff2 = t1129;
    *(uint8_t*)0x7fff001feff1 = t1130;
    *(uint64_t*)0x7fff001feff0 = v16121;

    // 0x141407181: mov qword ptr [rsi - 0x10], rax
    *(uint8_t*)0x7fff001fefef = t1131;
    *(uint8_t*)0x7fff001fefee = t1132;
    *(uint8_t*)0x7fff001fefed = t1133;
    *(uint8_t*)0x7fff001fefec = t1134;
    *(uint8_t*)0x7fff001fefeb = t1135;
    *(uint8_t*)0x7fff001fefea = t1136;
    *(uint8_t*)0x7fff001fefe9 = t1137;
    *(uint64_t*)0x7fff001fefe8 = v16134;

    // 0x141407185: mov qword ptr [rsi - 0x18], r13
    *(uint8_t*)0x7fff001fefe7 = t1145;
    *(uint8_t*)0x7fff001fefe6 = t1146;
    *(uint8_t*)0x7fff001fefe5 = t1147;
    *(uint8_t*)0x7fff001fefe4 = t1148;
    *(uint8_t*)0x7fff001fefe3 = t1149;
    *(uint8_t*)0x7fff001fefe2 = t1150;
    *(uint8_t*)0x7fff001fefe1 = t1151;
    *(uint64_t*)0x7fff001fefe0 = v16166;

    // 0x141407189: mov qword ptr [rsi - 0x20], r14
    *(uint8_t*)0x7fff001fefdf = t1152;
    *(uint8_t*)0x7fff001fefde = t1153;
    *(uint8_t*)0x7fff001fefdd = t1154;
    *(uint8_t*)0x7fff001fefdc = t1155;
    *(uint8_t*)0x7fff001fefdb = t1156;
    *(uint8_t*)0x7fff001fefda = t1157;
    *(uint8_t*)0x7fff001fefd9 = t1158;
    *(uint64_t*)0x7fff001fefd8 = v16164;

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
    *(bytes<0>*)<sym> = v16168;

    // 0x1414071a8: mov qword ptr [r9 + 0x373f55], rcx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v16238;

    // 0x1414071b5: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1414071cb: test bl, bl
    *(bytes<0>*)<sym> = t1159;

    // 0x1414071e3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fedb7 = t1160;
    *(uint8_t*)0x7fff001fedb6 = t1161;
    *(uint8_t*)0x7fff001fedb5 = t1162;
    *(uint8_t*)0x7fff001fedb4 = t1163;
    *(uint8_t*)0x7fff001fedb3 = t1164;
    *(uint8_t*)0x7fff001fedb2 = t1165;
    *(uint8_t*)0x7fff001fedb1 = t1166;
    *(uint64_t*)0x7fff001fedb0 = v16294;

    // 0x141407226: test bl, bl
    *(bytes<0>*)<sym> = t1159;

    // 0x14140723f: test bl, bl
    *(bytes<0>*)<sym> = t1159;

    // 0x141407246: test bl, bl
    *(bytes<0>*)<sym> = t1159;

    // 0x14140725b: mov qword ptr [rbx], r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x14;
    *(uint8_t*)0x7fff001fef99 = 0xff;
    *(uint64_t*)0x7fff001fef98 = v16384;

    // 0x14140725e: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fedd7 = t1167;
    *(uint8_t*)0x7fff001fedd6 = t1168;
    *(uint8_t*)0x7fff001fedd5 = t1169;
    *(uint8_t*)0x7fff001fedd4 = t1170;
    *(uint8_t*)0x7fff001fedd3 = t1171;
    *(uint8_t*)0x7fff001fedd2 = t1172;
    *(uint8_t*)0x7fff001fedd1 = t1173;
    *(uint64_t*)0x7fff001fedd0 = v16369;

    // 0x141407262: mov qword ptr [r12 + 0x28], r8
    *(uint8_t*)0x7fff001fedff = t1174;
    *(uint8_t*)0x7fff001fedfe = t1175;
    *(uint8_t*)0x7fff001fedfd = t1176;
    *(uint8_t*)0x7fff001fedfc = t1177;
    *(uint8_t*)0x7fff001fedfb = t1178;
    *(uint8_t*)0x7fff001fedfa = t1179;
    *(uint8_t*)0x7fff001fedf9 = t1180;
    *(uint64_t*)0x7fff001fedf8 = v16347;

    // 0x141407267: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee1f = t1181;
    *(uint8_t*)0x7fff001fee1e = t1182;
    *(uint8_t*)0x7fff001fee1d = t1183;
    *(uint8_t*)0x7fff001fee1c = t1184;
    *(uint8_t*)0x7fff001fee1b = t1185;
    *(uint8_t*)0x7fff001fee1a = t1186;
    *(uint8_t*)0x7fff001fee19 = t1187;
    *(uint64_t*)0x7fff001fee18 = v16349;

    // 0x14140726c: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001fee57 = t1188;
    *(uint8_t*)0x7fff001fee56 = t1189;
    *(uint8_t*)0x7fff001fee55 = t1190;
    *(uint8_t*)0x7fff001fee54 = t1191;
    *(uint8_t*)0x7fff001fee53 = t1192;
    *(uint8_t*)0x7fff001fee52 = t1193;
    *(uint8_t*)0x7fff001fee51 = t1194;
    *(uint64_t*)0x7fff001fee50 = v16351;

    // 0x141407278: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xef;
    *(uint64_t*)0x7fff001fee70 = v16447;

    // 0x141407280: mov qword ptr [r12 + 0xe0], rcx
    *(uint8_t*)0x7fff001feeb7 = t1195;
    *(uint8_t*)0x7fff001feeb6 = t1196;
    *(uint8_t*)0x7fff001feeb5 = t1197;
    *(uint8_t*)0x7fff001feeb4 = t1198;
    *(uint8_t*)0x7fff001feeb3 = t1199;
    *(uint8_t*)0x7fff001feeb2 = t1200;
    *(uint8_t*)0x7fff001feeb1 = t1201;
    *(uint64_t*)0x7fff001feeb0 = v16353;

    // 0x141407288: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001feebf = t1202;
    *(uint8_t*)0x7fff001feebe = t1203;
    *(uint8_t*)0x7fff001feebd = t1204;
    *(uint8_t*)0x7fff001feebc = t1205;
    *(uint8_t*)0x7fff001feebb = t1206;
    *(uint8_t*)0x7fff001feeba = t1207;
    *(uint8_t*)0x7fff001feeb9 = t1208;
    *(uint64_t*)0x7fff001feeb8 = v16288;

    // 0x141407290: mov qword ptr [r12 + 0x148], r14
    *(uint8_t*)0x7fff001fef1f = t1209;
    *(uint8_t*)0x7fff001fef1e = t1210;
    *(uint8_t*)0x7fff001fef1d = t1211;
    *(uint8_t*)0x7fff001fef1c = t1212;
    *(uint8_t*)0x7fff001fef1b = t1213;
    *(uint8_t*)0x7fff001fef1a = t1214;
    *(uint8_t*)0x7fff001fef19 = t1215;
    *(uint64_t*)0x7fff001fef18 = v16319;

    // 0x141407298: mov qword ptr [r12 + 0x150], r13
    *(uint8_t*)0x7fff001fef27 = t1216;
    *(uint8_t*)0x7fff001fef26 = t1217;
    *(uint8_t*)0x7fff001fef25 = t1218;
    *(uint8_t*)0x7fff001fef24 = t1219;
    *(uint8_t*)0x7fff001fef23 = t1220;
    *(uint8_t*)0x7fff001fef22 = t1221;
    *(uint8_t*)0x7fff001fef21 = t1222;
    *(uint64_t*)0x7fff001fef20 = v16323;

    // 0x1414072a0: mov qword ptr [r12 + 0x168], r10
    *(uint8_t*)0x7fff001fef3f = t1223;
    *(uint8_t*)0x7fff001fef3e = t1224;
    *(uint8_t*)0x7fff001fef3d = t1225;
    *(uint8_t*)0x7fff001fef3c = t1226;
    *(uint8_t*)0x7fff001fef3b = t1227;
    *(uint8_t*)0x7fff001fef3a = t1228;
    *(uint8_t*)0x7fff001fef39 = t1229;
    *(uint64_t*)0x7fff001fef38 = v16327;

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
    *(uint8_t*)0x7fff001fef87 = t1230;
    *(uint8_t*)0x7fff001fef86 = t1231;
    *(uint8_t*)0x7fff001fef85 = t1232;
    *(uint8_t*)0x7fff001fef84 = t1233;
    *(uint8_t*)0x7fff001fef83 = t1234;
    *(uint8_t*)0x7fff001fef82 = t1235;
    *(uint8_t*)0x7fff001fef81 = t1236;
    *(uint64_t*)0x7fff001fef80 = v16561;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef7f = t1237;
    *(uint8_t*)0x7fff001fef7e = t1238;
    *(uint8_t*)0x7fff001fef7d = t1239;
    *(uint8_t*)0x7fff001fef7c = t1240;
    *(uint8_t*)0x7fff001fef7b = t1241;
    *(uint8_t*)0x7fff001fef7a = t1242;
    *(uint8_t*)0x7fff001fef79 = t1243;
    *(uint64_t*)0x7fff001fef78 = v16569;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef77 = t1244;
    *(uint8_t*)0x7fff001fef76 = t1245;
    *(uint8_t*)0x7fff001fef75 = t1246;
    *(uint8_t*)0x7fff001fef74 = t1247;
    *(uint8_t*)0x7fff001fef73 = t1248;
    *(uint8_t*)0x7fff001fef72 = t1249;
    *(uint8_t*)0x7fff001fef71 = t1250;
    *(uint64_t*)0x7fff001fef70 = v16601;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef6f = t1251;
    *(uint8_t*)0x7fff001fef6e = t1252;
    *(uint8_t*)0x7fff001fef6d = t1253;
    *(uint8_t*)0x7fff001fef6c = t1254;
    *(uint8_t*)0x7fff001fef6b = t1255;
    *(uint8_t*)0x7fff001fef6a = t1256;
    *(uint8_t*)0x7fff001fef69 = t1257;
    *(uint64_t*)0x7fff001fef68 = v16599;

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
    *(uint8_t*)0x0 = t1258;
    *(uint8_t*)0x0 = t1258;

    // 0xa58138fe62a09ee4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1259;
    *(uint8_t*)0x0 = t1259;

    // 0xa58138fe62a09ee6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1260;
    *(uint8_t*)0x0 = t1260;

    // 0xa58138fe62a09ee8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1261;
    *(uint8_t*)0x0 = t1261;

    // 0xa58138fe62a09eea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1262;
    *(uint8_t*)0x0 = t1262;

    // 0xa58138fe62a09eec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1263;
    *(uint8_t*)0x0 = t1263;

    // 0xa58138fe62a09eee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1264;
    *(uint8_t*)0x0 = t1264;

    // 0xa58138fe62a09ef0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1265;
    *(uint8_t*)0x0 = t1265;

    // 0xa58138fe62a09ef2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1266;
    *(uint8_t*)0x0 = t1266;

    // 0xa58138fe62a09ef4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1267;
    *(uint8_t*)0x0 = t1267;

    // 0xa58138fe62a09ef6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1268;
    *(uint8_t*)0x0 = t1268;

    // 0xa58138fe62a09ef8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1269;
    *(uint8_t*)0x0 = t1269;

    // 0xa58138fe62a09efa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1270;
    *(uint8_t*)0x0 = t1270;

    // 0xa58138fe62a09efc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1271;
    *(uint8_t*)0x0 = t1271;

    // 0xa58138fe62a09efe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1272;
    *(uint8_t*)0x0 = t1272;

    // 0xa58138fe62a09f00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1273;
    *(uint8_t*)0x0 = t1273;

    // 0xa58138fe62a09f02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1274;
    *(uint8_t*)0x0 = t1274;

    // 0xa58138fe62a09f04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1275;
    *(uint8_t*)0x0 = t1275;

    // 0xa58138fe62a09f06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1276;
    *(uint8_t*)0x0 = t1276;

    // 0xa58138fe62a09f08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1277;
    *(uint8_t*)0x0 = t1277;

    // 0xa58138fe62a09f0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1278;
    *(uint8_t*)0x0 = t1278;

    // 0xa58138fe62a09f0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1279;
    *(uint8_t*)0x0 = t1279;

    // 0xa58138fe62a09f0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1280;
    *(uint8_t*)0x0 = t1280;

    // 0xa58138fe62a09f10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1281;
    *(uint8_t*)0x0 = t1281;

    // 0xa58138fe62a09f12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1282;
    *(uint8_t*)0x0 = t1282;

    // 0xa58138fe62a09f14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1283;
    *(uint8_t*)0x0 = t1283;

    // 0xa58138fe62a09f16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1284;
    *(uint8_t*)0x0 = t1284;

    // 0xa58138fe62a09f18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1285;
    *(uint8_t*)0x0 = t1285;

    // 0xa58138fe62a09f1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1286;
    *(uint8_t*)0x0 = t1286;

    // 0xa58138fe62a09f1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1287;
    *(uint8_t*)0x0 = t1287;

    // 0xa58138fe62a09f1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1288;
    *(uint8_t*)0x0 = t1288;

    // 0xa58138fe62a09f20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1289;
    *(uint8_t*)0x0 = t1289;

    // 0xa58138fe62a09f22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1290;
    *(uint8_t*)0x0 = t1290;

    // 0xa58138fe62a09f24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1291;
    *(uint8_t*)0x0 = t1291;

    // 0xa58138fe62a09f26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1292;
    *(uint8_t*)0x0 = t1292;

    // 0xa58138fe62a09f28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1293;
    *(uint8_t*)0x0 = t1293;

    // 0xa58138fe62a09f2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1294;
    *(uint8_t*)0x0 = t1294;

    // 0xa58138fe62a09f2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1295;
    *(uint8_t*)0x0 = t1295;

    // 0xa58138fe62a09f2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1296;
    *(uint8_t*)0x0 = t1296;

    // 0xa58138fe62a09f30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1297;
    *(uint8_t*)0x0 = t1297;

    // 0xa58138fe62a09f32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1298;
    *(uint8_t*)0x0 = t1298;
```
