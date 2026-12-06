# Devirtualized pseudocode — chain driver_140490a7b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140490a7b` |
| seed | `0xce77aba16b9c513` |
| insns_emulated | `4000` |
| expected_insns | `2048` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x141504ffe` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3648 |
| raw mem_writes | 3100 |
| stmts after lifting | 6748 |
| constant-only writes before fold | 4379 |
| constant-only writes after fold  | 4379 |
| byte-stores coalesced | 309 |
| stmts killed by DCE | 3664 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x2185a3ba
   rcx = 0xe3a5fb712c036b07
   rdx = 0x95633e70ca5e5371
   r12 = 0x0
   r13 = 0x76487dc16e56d06a
   rsp = 0x7fff001fed38
   rip = 0x141505001
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2834)
    t2 = (v2809 >> 0x3c)
    t3 = (v2883 & v2861)
    t4 = (v2925 & v2861)
    t5 = (v2959 >> 0x27)
    t6 = (v2794 >> 0x26)
    t7 = zext<?>(v3006)
    t8 = (v2951 & v2861)
    t9 = (v3030 << 0x27)
   t10 = (v3038 | v3015)
   t11 = (v3045 - v3063)
   t12 = (v3077 & v2861)
   t13 = (v3086 + v2811)
   t14 = (v3088 & v2861)
   t15 = (v2811 >> 0x27)
   t16 = zext<?>(v3118)
   t17 = zext<?>(v3121)
   t18 = (v3122 << 0x27)
   t19 = (v3137 - v3063)
   t20 = (v3139 + v3130)
   t21 = (v3353 * v3351)
   t22 = (v3347 + v3422)
   t23 = zext<?>(v3542)
   t24 = (v3543 << 0x27)
   t25 = (v3551 | v3096)
   t26 = (v3579 - v3558)
   t27 = (v3639 - v3589)
   t28 = (v3647 - v3613)
   t29 = (v3663 + v3655)
   t30 = (v3888 ^ v3884)
   t31 = (v3890 * v3884)
   t32 = (v3901 >> 0x3c)
   t33 = (v3927 >> 0x12)
   t34 = zext<?>(v3938)
   t35 = (v3931 >> (zext<64>(extract<7:0>(v3903)) & 0x3f))
   t36 = (v3941 ^ v3897)
   t37 = (v3948 * v3884)
   t38 = (v3961 ^ v3959)
   t39 = (v3963 * v3959)
   t40 = (v3974 >> 0x3c)
   t41 = (v3983 >> 0x12)
   t42 = zext<?>(v3994)
   t43 = (v3987 >> (zext<64>(extract<7:0>(v3976)) & 0x3f))
   t44 = (v3997 ^ v3970)
   t45 = (v4004 * v3959)
   t46 = (v4011 ^ v3955)
   t47 = (v4022 + v4015)
   t48 = (v4034 ^ v4032)
   t49 = (v4036 * v4032)
   t50 = (v4047 >> 0x3c)
   t51 = (v4056 >> 0x12)
   t52 = zext<?>(v4067)
   t53 = (v4060 >> (zext<64>(extract<7:0>(v4049)) & 0x3f))
   t54 = (v4070 ^ v4043)
   t55 = (v4077 * v4032)
   t56 = (v4084 ^ v3955)
   t57 = (v4095 ^ v4088)
   t58 = (v4106 ^ v4104)
   t59 = (v4108 * v4104)
   t60 = (v4119 >> 0x3c)
   t61 = (v4128 >> 0x12)
   t62 = zext<?>(v4139)
   t63 = (v4132 >> (zext<64>(extract<7:0>(v4121)) & 0x3f))
   t64 = (v4142 ^ v4115)
   t65 = (v4149 * v4104)
   t66 = (v4156 ^ v3955)
   t67 = (v4167 ^ v4160)
   t68 = (v4169 | v4097)
   t69 = concat(0x0, ((v4203 == 1) ? 0x1 : 0x0))
   t70 = (v4209 ^ v4207)
   t71 = (v4211 * v4207)
   t72 = (v4222 >> 0x3c)
   t73 = (v4231 >> 0x12)
   t74 = zext<?>(v4242)
   t75 = (v4235 >> (zext<64>(extract<7:0>(v4224)) & 0x3f))
   t76 = (v4245 ^ v4218)
   t77 = (v4252 * v4207)
   t78 = (v4259 ^ v3955)
   t79 = concat(0x0, ((v4285 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v4367)
   t81 = (v4024 * v4368)
   t82 = (v4604 - v4576)
   t83 = concat(extract<63:8>(v4576), 0x1)
   t84 = (v4614 + v4576)
   t85 = (v5173 - v5165)
   t86 = (v5194 + v5175)
   t87 = (v5208 + v5165)
   t88 = (v5473 - v5309)
   t89 = (v5696 - v5483)
   t90 = (v5749 ^ v5745)
   t91 = (v5751 * v5745)
   t92 = (v5762 >> 0x3c)
   t93 = (v5788 >> 0x3c)
   t94 = zext<?>(v5799)
   t95 = (v5792 >> (zext<64>(extract<7:0>(v5764)) & 0x3f))
   t96 = (v5809 + v5724)
   t97 = (v5821 ^ v5819)
   t98 = (v5823 * v5819)
   t99 = (v5834 >> 0x3c)
  t100 = (v5843 >> 0x3c)
  t101 = zext<?>(v5854)
  t102 = (v5847 >> (zext<64>(extract<7:0>(v5836)) & 0x3f))
  t103 = (v5802 ^ v5758)
  t104 = (v5864 * v5745)
  t105 = (v5857 ^ v5830)
  t106 = (v5875 * v5819)
  t107 = (v5871 ^ v5882)
  t108 = (v5895 ^ v5893)
  t109 = (v5897 * v5893)
  t110 = (v5908 >> 0x3c)
  t111 = (v5917 >> 0x3c)
  t112 = zext<?>(v5928)
  t113 = (v5921 >> (zext<64>(extract<7:0>(v5910)) & 0x3f))
  t114 = (v5938 ^ v5886)
  t115 = (v5931 ^ v5904)
  t116 = (v5947 * v5893)
  t117 = (v5954 ^ v5882)
  t118 = (v5965 ^ v5958)
  t119 = (v5999 - v5991)
  t120 = (v5967 | v5940)
  t121 = (v6035 + v6033)
  t122 = concat(0xc00be7, ((v6031 == 1) ? 0x1 : 0x0))
  t123 = (v6058 ^ v6056)
  t124 = (v6060 * v6056)
  t125 = (v6071 >> 0x3c)
  t126 = (v6080 >> 0x3c)
  t127 = zext<?>(v6091)
  t128 = (v6084 >> (zext<64>(extract<7:0>(v6073)) & 0x3f))
  t129 = (v6094 ^ v6067)
  t130 = (v6125 * v6056)
  t131 = (v6132 ^ v5882)
  t132 = concat(0x0, ((v6158 == 1) ? 0x1 : 0x0))
  t133 = (v5747 ^ v6164)
  t134 = (v6166 * v6164)
  t135 = (v6177 >> 0x3c)
  t136 = (v6186 >> 0x3c)
  t137 = zext<?>(v6197)
  t138 = (v6190 >> (zext<64>(extract<7:0>(v6179)) & 0x3f))
  t139 = (v6200 ^ v6173)
  t140 = (v6216 * v6164)
  t141 = (v6223 ^ v5882)
  t142 = (v6227 - v5483)
  t143 = (v6266 + v6258)
  t144 = (v5991 + v3241)
  t145 = (v6292 + v6284)
  t146 = (v6364 - v6410)
  t147 = (v6410 + v3402)
  t148 = (v6430 + v6422)
  t149 = (v6481 - v6483)
  t150 = -(v7271)
  t151 = (v7329 * v7331)
  t152 = (v7343 * v7337)
  t153 = (v7350 + v7333)
  t154 = (v7337 * v7327)
  t155 = (v7362 + v3359)
  t156 = concat(extract<63:8>(v7354), 0x0)
  t157 = -(v7415)
  t158 = concat(extract<63:8>(v7295), 0x0)
  t159 = (v7726 * v7728)
  t160 = (v7734 * v7728)
  t161 = (v7740 + v7736)
  t162 = (v7736 - v7750)
  t163 = (v7762 + v7754)
  t164 = (v7784 + v7776)
  t165 = (v7806 + v7798)
  t166 = (v7828 + v7820)
  t167 = (v7730 + v3164)
  t168 = (v7842 + v7750)
  t169 = (v7890 + v7882)
  t170 = (v7892 + v7470)
  t171 = (v10436 ^ v10432)
  t172 = (v10438 * v10432)
  t173 = (v10449 >> 0x3c)
  t174 = (v10475 >> 0x24)
  t175 = zext<?>(v10486)
  t176 = (v10479 >> (zext<64>(extract<7:0>(v10451)) & 0x3f))
  t177 = (v10489 ^ v10445)
  t178 = (v10505 ^ v10503)
  t179 = (v10507 * v10503)
  t180 = (v10518 >> 0x3c)
  t181 = (v10527 >> 0x24)
  t182 = zext<?>(v10538)
  t183 = (v10531 >> (zext<64>(extract<7:0>(v10520)) & 0x3f))
  t184 = (v10496 * v10432)
  t185 = (v10541 ^ v10514)
  t186 = (v10552 * v10503)
  t187 = (v10548 ^ v10559)
  t188 = (v10572 ^ v10570)
  t189 = (v10574 * v10570)
  t190 = (v10585 >> 0x3c)
  t191 = (v10594 >> 0x24)
  t192 = zext<?>(v10605)
  t193 = (v10598 >> (zext<64>(extract<7:0>(v10587)) & 0x3f))
  t194 = (v10615 ^ v10563)
  t195 = (v10608 ^ v10581)
  t196 = (v10624 * v10570)
  t197 = (v10631 ^ v10559)
  t198 = (v10642 ^ v10635)
  t199 = (v10644 | v10617)
  t200 = concat(0x0, ((v10791 == 1) ? 0x1 : 0x0))
  t201 = (v10799 ^ v10795)
  t202 = (v10801 * v10795)
  t203 = (v10812 >> 0x3c)
  t204 = (v10821 >> 0x24)
  t205 = zext<?>(v10832)
  t206 = (v10825 >> (zext<64>(extract<7:0>(v10814)) & 0x3f))
  t207 = concat(0x0, (((v10791 == 1) ? 0x1 : 0x0) & 0x1))
  t208 = (v10835 ^ v10808)
  t209 = (v10864 * v10795)
  t210 = (v10871 ^ v10559)
  t211 = concat(0x0, ((v10897 == 1) ? 0x1 : 0x0))
  t212 = (v10905 ^ v10903)
  t213 = (v10907 * v10903)
  t214 = (v10918 >> 0x3c)
  t215 = (v10927 >> 0x24)
  t216 = zext<?>(v10938)
  t217 = (v10931 >> (zext<64>(extract<7:0>(v10920)) & 0x3f))
  t218 = zext<?>(v10949)
  t219 = zext<?>(v10952)
  t220 = (v10941 ^ v10914)
  t221 = (v10971 * v10903)
  t222 = (v10978 ^ v10559)
  t223 = (v10749 + v10982)
  t224 = (v11000 - v10784)
  t225 = (v11021 + v11013)
  t226 = (v11023 * v10953)
  t227 = (v10784 + v11031)
  t228 = (v11048 - v11035)
  t229 = (v11058 + v11050)
  t230 = (v11505 - v11031)
  t231 = (v11513 - v11314)
  t232 = (v11529 + v11521)
  t233 = (v11539 + v10690)
  t234 = (v11555 + v11035)
  t235 = (v11563 + v11314)
  t236 = (v11579 + v11571)
  t237 = (v11621 - v11614)
  t238 = (v11631 + v11623)
  t239 = (v11670 + v10982)
  t240 = (v11704 | v11711)
  t241 = (v11678 * v11711)
  t242 = (v11856 * v11711)
  t243 = (v11879 | v11844)
  t244 = (v11901 + v11897)
  t245 = (v11911 - v11903)
  t246 = (v11652 + v11913)
  t247 = (v11939 - v11903)
  t248 = (v11964 + v11956)
  t249 = (v11976 + v11913)
  t250 = (v11966 * v11881)
  t251 = (v11995 - v11991)
  t252 = (v12011 + v12003)
  t253 = (v11633 - v12021)
  t254 = (v12029 - v11991)
  t255 = (v12037 + v11991)
  t256 = (v12045 - v12063)
  t257 = (v12053 + v12063)
  t258 = (v12083 + v12075)
  t259 = (v12144 - v12137)
  t260 = (v12154 + v12146)
  t261 = (v12184 | v11881)
  t262 = (v12191 * v12156)
  t263 = (v12211 - v12198)
  t264 = (v12227 + v12219)
  t265 = (v12156 - v12198)
  t266 = (v12198 + v12137)
  t267 = (v12237 - v12253)
  t268 = (v12245 + v12253)
  t269 = (v12273 + v12265)
  t270 = (v12330 * v12315)
  t271 = (v12336 * v12332)
  t272 = (v12338 + v12317)
  t273 = (v12352 - v12350)
  t274 = (v12376 - v12366)
  t275 = (v12391 + v12383)
  t276 = (v12410 - v12366)
  t277 = (v12420 + v12403)
  t278 = (v12393 * v11881)
  t279 = (v12428 - v12436)
  t280 = (v12448 + v12440)
  t281 = (v12366 + v12436)
  t282 = (v11846 - v11864)
  t283 = (v12482 + v12474)
  t284 = (v12474 - v12494)
  t285 = (v12506 + v12498)
  t286 = (v11881 | v12492)
  t287 = (v12466 + v12532)
  t288 = -(v12536)
  t289 = (v12332 * v12573)
  t290 = (v12575 + v12569)
  t291 = (v12587 + v12342)
  t292 = (v12560 | v12323)
  t293 = (v12617 * v12610)
  t294 = (v12623 + v12619)
  t295 = (v12648 - v12650)
  t296 = (v12666 - v12650)
  t297 = (v12668 - v12662)
  t298 = (v12650 + v12688)
  t299 = -(v12688)
  t300 = (v12704 * v12525)
  t301 = (v12712 + v12696)
  t302 = (v12458 + v12532)
  t303 = (v12764 + v7943)
  t304 = (v12776 + v12768)
  t305 = (v12778 + v11720)
  t306 = (v12821 + v11864)
  t307 = (v12829 + v12494)
  t308 = (v12853 + v12845)
  t309 = (v12855 + v11593)
  t310 = (v12953 - v12897)
  t311 = (v13000 >> 0x3)
  t312 = (v13002 >> 0x2)
  t313 = (v16366 ^ v16362)
  t314 = (v16368 * v16362)
  t315 = (v16379 >> 0x3c)
  t316 = (v16388 >> 0xe)
  t317 = zext<?>(v16401)
  t318 = (v16394 >> (zext<64>(extract<7:0>(v16381)) & 0x3f))
  t319 = (v16404 ^ v16375)
  t320 = (v16420 ^ v16418)
  t321 = (v16422 * v16418)
  t322 = (v16433 >> 0x3c)
  t323 = (v16442 >> 0xe)
  t324 = zext<?>(v16453)
  t325 = (v16446 >> (zext<64>(extract<7:0>(v16435)) & 0x3f))
  t326 = (v16411 * v16362)
  t327 = (v16456 ^ v16429)
  t328 = (v16467 * v16418)
  t329 = (v16463 ^ v16474)
  t330 = (v16487 ^ v16485)
  t331 = (v16489 * v16485)
  t332 = (v16500 >> 0x3c)
  t333 = (v16509 >> 0xe)
  t334 = zext<?>(v16520)
  t335 = (v16513 >> (zext<64>(extract<7:0>(v16502)) & 0x3f))
  t336 = (v16530 ^ v16478)
  t337 = (v16523 ^ v16496)
  t338 = (v16539 * v16485)
  t339 = (v16546 ^ v16474)
  t340 = (v16557 ^ v16550)
  t341 = (v16559 | v16532)
  t342 = concat(extract<63:8>(v16594), ((v16599 == 1) ? 0x1 : 0x0))
  t343 = (v16605 ^ v16603)
  t344 = (v16607 * v16603)
  t345 = (v16618 >> 0x3c)
  t346 = (v16627 >> 0xe)
  t347 = zext<?>(v16638)
  t348 = (v16631 >> (zext<64>(extract<7:0>(v16620)) & 0x3f))
  t349 = (v16641 ^ v16614)
  t350 = (v16648 * v16603)
  t351 = concat(extract<63:8>(v16594), 0x0)
  t352 = (v16655 ^ v16474)
  t353 = concat(0x0, ((v16683 == 1) ? 0x1 : 0x0))
  t354 = (v16364 ^ v16700)
  t355 = (v16702 * v16700)
  t356 = (v16713 >> 0x3c)
  t357 = (v16722 >> 0xe)
  t358 = zext<?>(v16733)
  t359 = (v16726 >> (zext<64>(extract<7:0>(v16715)) & 0x3f))
  t360 = (v16736 ^ v16709)
  t361 = (v16743 * v16700)
  t362 = (v16750 ^ v16474)
  t363 = (v16774 - v16295)
  t364 = (v16782 - v16327)
  t365 = (v16806 + v16798)
  t366 = (v17161 - v17163)
  t367 = zext<?>(v17408)
  t368 = zext<?>(v17411)
  t369 = zext<?>(v17420)
  t370 = (v17537 - v17406)
  t371 = zext<?>(v17683)
  t372 = zext<?>(v17692)
  t373 = (v17681 + v17727)
  t374 = (v17723 - v17731)
  t375 = (v17753 - v17731)
  t376 = (v17760 - v17747)
  t377 = (v17776 + v17768)
  t378 = (v17731 + v17747)
  t379 = (v17747 + v17727)
  t380 = -(v17816)
  t381 = (v18142 - v18156)
  t382 = -(v18582)
  t383 = (v19133 - v19111)
  t384 = (v19153 + v19151)
  t385 = (v22568 * v19490)
  t386 = (v22576 ^ v22574)
  t387 = (v22578 * v22574)
  t388 = (v22589 >> 0x3c)
  t389 = (v22617 >> 0x3a)
  t390 = zext<?>(v22628)
  t391 = (v22621 >> (zext<64>(extract<7:0>(v22591)) & 0x3f))
  t392 = (v22631 ^ v22585)
  t393 = (v22638 * v22574)
  t394 = (v22651 ^ v22649)
  t395 = (v22653 * v22649)
  t396 = (v22664 >> 0x3c)
  t397 = (v22673 >> 0x3a)
  t398 = zext<?>(v22684)
  t399 = (v22677 >> (zext<64>(extract<7:0>(v22666)) & 0x3f))
  t400 = (v22687 ^ v22660)
  t401 = (v22694 * v22649)
  t402 = (v22701 ^ v22645)
  t403 = (v22712 ^ v22705)
  t404 = (v22723 ^ v22721)
  t405 = (v22725 * v22721)
  t406 = (v22736 >> 0x3c)
  t407 = (v22745 >> 0x3a)
  t408 = zext<?>(v22756)
  t409 = (v22749 >> (zext<64>(extract<7:0>(v22738)) & 0x3f))
  t410 = (v22759 ^ v22732)
  t411 = (v22766 * v22721)
  t412 = (v22773 ^ v22645)
  t413 = (v22784 ^ v22777)
  t414 = extract<63:56>(v2048)
  t415 = extract<55:48>(v2048)
  t416 = extract<47:40>(v2048)
  t417 = extract<39:32>(v2048)
  t418 = extract<31:24>(v2048)
  t419 = extract<23:16>(v2048)
  t420 = extract<15:8>(v2048)
  t421 = extract<63:56>(v2050)
  t422 = extract<55:48>(v2050)
  t423 = extract<47:40>(v2050)
  t424 = extract<39:32>(v2050)
  t425 = extract<31:24>(v2050)
  t426 = extract<23:16>(v2050)
  t427 = extract<15:8>(v2050)
  t428 = extract<63:56>(v2054)
  t429 = extract<55:48>(v2054)
  t430 = extract<47:40>(v2054)
  t431 = extract<39:32>(v2054)
  t432 = extract<31:24>(v2054)
  t433 = extract<23:16>(v2054)
  t434 = extract<15:8>(v2054)
  t435 = extract<63:56>(v2058)
  t436 = extract<55:48>(v2058)
  t437 = extract<47:40>(v2058)
  t438 = extract<39:32>(v2058)
  t439 = extract<31:24>(v2058)
  t440 = extract<23:16>(v2058)
  t441 = extract<15:8>(v2058)
  t442 = extract<63:56>(v2056)
  t443 = extract<55:48>(v2056)
  t444 = extract<47:40>(v2056)
  t445 = extract<39:32>(v2056)
  t446 = extract<31:24>(v2056)
  t447 = extract<23:16>(v2056)
  t448 = extract<15:8>(v2056)
  t449 = extract<63:56>(v2051)
  t450 = extract<55:48>(v2051)
  t451 = extract<47:40>(v2051)
  t452 = extract<39:32>(v2051)
  t453 = extract<31:24>(v2051)
  t454 = extract<23:16>(v2051)
  t455 = extract<15:8>(v2051)
  t456 = extract<63:56>(v2053)
  t457 = extract<55:48>(v2053)
  t458 = extract<47:40>(v2053)
  t459 = extract<39:32>(v2053)
  t460 = extract<31:24>(v2053)
  t461 = extract<23:16>(v2053)
  t462 = extract<15:8>(v2053)
  t463 = extract<63:56>(v2055)
  t464 = extract<55:48>(v2055)
  t465 = extract<47:40>(v2055)
  t466 = extract<39:32>(v2055)
  t467 = extract<31:24>(v2055)
  t468 = extract<23:16>(v2055)
  t469 = extract<15:8>(v2055)
  t470 = extract<63:56>(v2057)
  t471 = extract<55:48>(v2057)
  t472 = extract<47:40>(v2057)
  t473 = extract<39:32>(v2057)
  t474 = extract<31:24>(v2057)
  t475 = extract<23:16>(v2057)
  t476 = extract<15:8>(v2057)
  t477 = extract<63:56>(v2403)
  t478 = extract<55:48>(v2403)
  t479 = extract<47:40>(v2403)
  t480 = extract<39:32>(v2403)
  t481 = extract<31:24>(v2403)
  t482 = extract<23:16>(v2403)
  t483 = extract<15:8>(v2403)
  t484 = extract<63:56>(v2059)
  t485 = extract<55:48>(v2059)
  t486 = extract<47:40>(v2059)
  t487 = extract<39:32>(v2059)
  t488 = extract<31:24>(v2059)
  t489 = extract<23:16>(v2059)
  t490 = extract<15:8>(v2059)
  t491 = extract<63:56>(v2049)
  t492 = extract<55:48>(v2049)
  t493 = extract<47:40>(v2049)
  t494 = extract<39:32>(v2049)
  t495 = extract<31:24>(v2049)
  t496 = extract<23:16>(v2049)
  t497 = extract<15:8>(v2049)
  t498 = extract<31:0>(v2809)
  t499 = (v2927 - v2885)
  t500 = (extract<31:0>(v2961) + zext<?>(v3000))
  t501 = extract<63:56>(v3045)
  t502 = extract<55:48>(v3045)
  t503 = extract<47:40>(v3045)
  t504 = extract<39:32>(v3045)
  t505 = extract<31:24>(v3045)
  t506 = extract<23:16>(v3045)
  t507 = extract<15:8>(v3045)
  t508 = (v3096 - v3079)
  t509 = extract<31:0>(v3103)
  t510 = (v3118 + zext<?>(v3112))
  t511 = extract<63:56>(v3254)
  t512 = extract<55:48>(v3254)
  t513 = extract<47:40>(v3254)
  t514 = extract<39:32>(v3254)
  t515 = extract<31:24>(v3254)
  t516 = extract<23:16>(v3254)
  t517 = extract<15:8>(v3254)
  t518 = extract<63:56>(v3269)
  t519 = extract<55:48>(v3269)
  t520 = extract<47:40>(v3269)
  t521 = extract<39:32>(v3269)
  t522 = extract<31:24>(v3269)
  t523 = extract<23:16>(v3269)
  t524 = extract<15:8>(v3269)
  t525 = extract<63:56>(v3295)
  t526 = extract<55:48>(v3295)
  t527 = extract<47:40>(v3295)
  t528 = extract<39:32>(v3295)
  t529 = extract<31:24>(v3295)
  t530 = extract<23:16>(v3295)
  t531 = extract<15:8>(v3295)
  t532 = extract<63:56>(v3308)
  t533 = extract<55:48>(v3308)
  t534 = extract<47:40>(v3308)
  t535 = extract<39:32>(v3308)
  t536 = extract<31:24>(v3308)
  t537 = extract<23:16>(v3308)
  t538 = extract<15:8>(v3308)
  t539 = extract<63:56>(v3321)
  t540 = extract<55:48>(v3321)
  t541 = extract<47:40>(v3321)
  t542 = extract<39:32>(v3321)
  t543 = extract<31:24>(v3321)
  t544 = extract<23:16>(v3321)
  t545 = extract<15:8>(v3321)
  t546 = extract<63:56>(v3334)
  t547 = extract<55:48>(v3334)
  t548 = extract<47:40>(v3334)
  t549 = extract<39:32>(v3334)
  t550 = extract<31:24>(v3334)
  t551 = extract<23:16>(v3334)
  t552 = extract<15:8>(v3334)
  t553 = extract<63:56>(v3359)
  t554 = extract<55:48>(v3359)
  t555 = extract<47:40>(v3359)
  t556 = extract<39:32>(v3359)
  t557 = extract<31:24>(v3359)
  t558 = extract<23:16>(v3359)
  t559 = extract<15:8>(v3359)
  t560 = extract<63:56>(v3441)
  t561 = extract<55:48>(v3441)
  t562 = extract<47:40>(v3441)
  t563 = extract<39:32>(v3441)
  t564 = extract<31:24>(v3441)
  t565 = extract<23:16>(v3441)
  t566 = extract<15:8>(v3441)
  t567 = (v3096 - v3532)
  t568 = (extract<31:0>(v3103) + zext<?>(v3536))
  t569 = extract<63:56>(v3558)
  t570 = extract<55:48>(v3558)
  t571 = extract<47:40>(v3558)
  t572 = extract<39:32>(v3558)
  t573 = extract<31:24>(v3558)
  t574 = extract<23:16>(v3558)
  t575 = extract<15:8>(v3558)
  t576 = extract<63:56>(v3613)
  t577 = extract<55:48>(v3613)
  t578 = extract<47:40>(v3613)
  t579 = extract<39:32>(v3613)
  t580 = extract<31:24>(v3613)
  t581 = extract<23:16>(v3613)
  t582 = extract<15:8>(v3613)
  t583 = extract<31:0>(v3903)
  t584 = extract<31:0>(v3976)
  t585 = extract<31:0>(v4049)
  t586 = extract<31:0>(v4121)
  t587 = extract<31:0>(v4224)
  t588 = (v4263 - v4270)
  t589 = (extract<31:0>(v4289) & extract<31:0>(v4205))
  t590 = extract<63:56>(v4368)
  t591 = extract<55:48>(v4368)
  t592 = extract<47:40>(v4368)
  t593 = extract<39:32>(v4368)
  t594 = extract<31:24>(v4367)
  t595 = extract<23:16>(v4367)
  t596 = extract<15:8>(v4367)
  t597 = extract<63:56>(v4576)
  t598 = extract<55:48>(v4576)
  t599 = extract<47:40>(v4576)
  t600 = extract<39:32>(v4576)
  t601 = extract<31:24>(v4576)
  t602 = extract<23:16>(v4576)
  t603 = extract<15:8>(v4576)
  t604 = extract<63:56>(v5483)
  t605 = extract<55:48>(v5483)
  t606 = extract<47:40>(v5483)
  t607 = extract<39:32>(v5483)
  t608 = extract<31:24>(v5483)
  t609 = extract<23:16>(v5483)
  t610 = extract<15:8>(v5483)
  t611 = extract<31:0>(v5764)
  t612 = extract<31:0>(v5836)
  t613 = extract<31:0>(v5910)
  t614 = extract<31:0>(v6073)
  t615 = (v6136 - v6143)
  t616 = extract<31:0>(v6179)
  t617 = extract<63:56>(v6317)
  t618 = extract<55:48>(v6317)
  t619 = extract<47:40>(v6317)
  t620 = extract<39:32>(v6317)
  t621 = extract<31:24>(v6317)
  t622 = extract<23:16>(v6317)
  t623 = extract<15:8>(v6317)
  t624 = extract<63:56>(v6462)
  t625 = extract<55:48>(v6462)
  t626 = extract<47:40>(v6462)
  t627 = extract<39:32>(v6462)
  t628 = extract<31:24>(v6462)
  t629 = extract<23:16>(v6462)
  t630 = extract<15:8>(v6462)
  t631 = extract<63:56>(v6497)
  t632 = extract<55:48>(v6497)
  t633 = extract<47:40>(v6497)
  t634 = extract<39:32>(v6497)
  t635 = extract<31:24>(v6497)
  t636 = extract<23:16>(v6497)
  t637 = extract<15:8>(v6497)
  t638 = extract<63:56>(v7470)
  t639 = extract<55:48>(v7470)
  t640 = extract<47:40>(v7470)
  t641 = extract<39:32>(v7470)
  t642 = extract<31:24>(v7470)
  t643 = extract<23:16>(v7470)
  t644 = extract<15:8>(v7470)
  t645 = extract<63:56>(v7483)
  t646 = extract<55:48>(v7483)
  t647 = extract<47:40>(v7483)
  t648 = extract<39:32>(v7483)
  t649 = extract<31:24>(v7483)
  t650 = extract<23:16>(v7483)
  t651 = extract<15:8>(v7483)
  t652 = extract<63:56>(v7496)
  t653 = extract<55:48>(v7496)
  t654 = extract<47:40>(v7496)
  t655 = extract<39:32>(v7496)
  t656 = extract<31:24>(v7496)
  t657 = extract<23:16>(v7496)
  t658 = extract<15:8>(v7496)
  t659 = extract<63:56>(v7295)
  t660 = extract<55:48>(v7295)
  t661 = extract<47:40>(v7295)
  t662 = extract<39:32>(v7295)
  t663 = extract<31:24>(v7295)
  t664 = extract<23:16>(v7295)
  t665 = extract<15:8>(v7295)
  t666 = extract<63:56>(v7378)
  t667 = extract<55:48>(v7378)
  t668 = extract<47:40>(v7378)
  t669 = extract<39:32>(v7378)
  t670 = extract<31:24>(v7378)
  t671 = extract<23:16>(v7378)
  t672 = extract<15:8>(v7378)
  t673 = extract<63:56>(v7617)
  t674 = extract<55:48>(v7617)
  t675 = extract<47:40>(v7617)
  t676 = extract<39:32>(v7617)
  t677 = extract<31:24>(v7617)
  t678 = extract<23:16>(v7617)
  t679 = extract<15:8>(v7617)
  t680 = extract<63:56>(v7916)
  t681 = extract<55:48>(v7916)
  t682 = extract<47:40>(v7916)
  t683 = extract<39:32>(v7916)
  t684 = extract<31:24>(v7916)
  t685 = extract<23:16>(v7916)
  t686 = extract<15:8>(v7916)
  t687 = extract<63:56>(v7943)
  t688 = extract<55:48>(v7943)
  t689 = extract<47:40>(v7943)
  t690 = extract<39:32>(v7943)
  t691 = extract<31:24>(v7943)
  t692 = extract<23:16>(v7943)
  t693 = extract<15:8>(v7943)
  t694 = extract<63:56>(v7956)
  t695 = extract<55:48>(v7956)
  t696 = extract<47:40>(v7956)
  t697 = extract<39:32>(v7956)
  t698 = extract<31:24>(v7956)
  t699 = extract<23:16>(v7956)
  t700 = extract<15:8>(v7956)
  t701 = extract<63:56>(v7969)
  t702 = extract<55:48>(v7969)
  t703 = extract<47:40>(v7969)
  t704 = extract<39:32>(v7969)
  t705 = extract<31:24>(v7969)
  t706 = extract<23:16>(v7969)
  t707 = extract<15:8>(v7969)
  t708 = extract<63:56>(v8144)
  t709 = extract<55:48>(v8144)
  t710 = extract<47:40>(v8144)
  t711 = extract<39:32>(v8144)
  t712 = extract<31:24>(v8144)
  t713 = extract<23:16>(v8144)
  t714 = extract<15:8>(v8144)
  t715 = extract<63:56>(v8157)
  t716 = extract<55:48>(v8157)
  t717 = extract<47:40>(v8157)
  t718 = extract<39:32>(v8157)
  t719 = extract<31:24>(v8157)
  t720 = extract<23:16>(v8157)
  t721 = extract<15:8>(v8157)
  t722 = extract<31:0>(v10451)
  t723 = extract<31:0>(v10520)
  t724 = extract<31:0>(v10587)
  t725 = extract<31:0>(v10814)
  t726 = (v10875 - v10882)
  t727 = extract<31:0>(v10920)
  t728 = (((v10791 == 1) ? 0x1 : 0x0) & 0x1)
  t729 = zext<?>(v10948)
  t730 = (extract<31:0>(v10901) & v10949)
  t731 = extract<63:56>(v10953)
  t732 = extract<55:48>(v10953)
  t733 = extract<47:40>(v10953)
  t734 = extract<39:32>(v10953)
  t735 = extract<31:24>(v10952)
  t736 = extract<23:16>(v10952)
  t737 = extract<15:8>(v10952)
  t738 = extract<63:56>(v10982)
  t739 = extract<55:48>(v10982)
  t740 = extract<47:40>(v10982)
  t741 = extract<39:32>(v10982)
  t742 = extract<31:24>(v10982)
  t743 = extract<23:16>(v10982)
  t744 = extract<15:8>(v10982)
  t745 = extract<63:56>(v11035)
  t746 = extract<55:48>(v11035)
  t747 = extract<47:40>(v11035)
  t748 = extract<39:32>(v11035)
  t749 = extract<31:24>(v11035)
  t750 = extract<23:16>(v11035)
  t751 = extract<15:8>(v11035)
  t752 = extract<63:56>(v11593)
  t753 = extract<55:48>(v11593)
  t754 = extract<47:40>(v11593)
  t755 = extract<39:32>(v11593)
  t756 = extract<31:24>(v11593)
  t757 = extract<23:16>(v11593)
  t758 = extract<15:8>(v11593)
  t759 = extract<63:56>(v11720)
  t760 = extract<55:48>(v11720)
  t761 = extract<47:40>(v11720)
  t762 = extract<39:32>(v11720)
  t763 = extract<31:24>(v11720)
  t764 = extract<23:16>(v11720)
  t765 = extract<15:8>(v11720)
  t766 = extract<63:56>(v11864)
  t767 = extract<55:48>(v11864)
  t768 = extract<47:40>(v11864)
  t769 = extract<39:32>(v11864)
  t770 = extract<31:24>(v11864)
  t771 = extract<23:16>(v11864)
  t772 = extract<15:8>(v11864)
  t773 = extract<63:56>(v12109)
  t774 = extract<55:48>(v12109)
  t775 = extract<47:40>(v12109)
  t776 = extract<39:32>(v12109)
  t777 = extract<31:24>(v12109)
  t778 = extract<23:16>(v12109)
  t779 = extract<15:8>(v12109)
  t780 = extract<63:56>(v12099)
  t781 = extract<55:48>(v12099)
  t782 = extract<47:40>(v12099)
  t783 = extract<39:32>(v12099)
  t784 = extract<31:24>(v12099)
  t785 = extract<23:16>(v12099)
  t786 = extract<15:8>(v12099)
  t787 = extract<63:56>(v12287)
  t788 = extract<55:48>(v12287)
  t789 = extract<47:40>(v12287)
  t790 = extract<39:32>(v12287)
  t791 = extract<31:24>(v12287)
  t792 = extract<23:16>(v12287)
  t793 = extract<15:8>(v12287)
  t794 = extract<63:56>(v12591)
  t795 = extract<55:48>(v12591)
  t796 = extract<47:40>(v12591)
  t797 = extract<39:32>(v12591)
  t798 = extract<31:24>(v12591)
  t799 = extract<23:16>(v12591)
  t800 = extract<15:8>(v12591)
  t801 = extract<63:56>(v12716)
  t802 = extract<55:48>(v12716)
  t803 = extract<47:40>(v12716)
  t804 = extract<39:32>(v12716)
  t805 = extract<31:24>(v12716)
  t806 = extract<23:16>(v12716)
  t807 = extract<15:8>(v12716)
  t808 = extract<63:56>(v12743)
  t809 = extract<55:48>(v12743)
  t810 = extract<47:40>(v12743)
  t811 = extract<39:32>(v12743)
  t812 = extract<31:24>(v12743)
  t813 = extract<23:16>(v12743)
  t814 = extract<15:8>(v12743)
  t815 = extract<63:56>(v12786)
  t816 = extract<55:48>(v12786)
  t817 = extract<47:40>(v12786)
  t818 = extract<39:32>(v12786)
  t819 = extract<31:24>(v12786)
  t820 = extract<23:16>(v12786)
  t821 = extract<15:8>(v12786)
  t822 = (v12903 - 0x8)
  t823 = (extract<7:0>(v12897) & 0x7)
  t824 = extract<63:56>(v12903)
  t825 = extract<55:48>(v12903)
  t826 = extract<47:40>(v12903)
  t827 = extract<39:32>(v12903)
  t828 = extract<31:24>(v12903)
  t829 = extract<23:16>(v12903)
  t830 = extract<15:8>(v12903)
  t831 = extract<63:56>(v12907)
  t832 = extract<55:48>(v12907)
  t833 = extract<47:40>(v12907)
  t834 = extract<39:32>(v12907)
  t835 = extract<31:24>(v12907)
  t836 = extract<23:16>(v12907)
  t837 = extract<15:8>(v12907)
  t838 = extract<63:56>(v12909)
  t839 = extract<55:48>(v12909)
  t840 = extract<47:40>(v12909)
  t841 = extract<39:32>(v12909)
  t842 = extract<31:24>(v12909)
  t843 = extract<23:16>(v12909)
  t844 = extract<15:8>(v12909)
  t845 = extract<63:56>(v12917)
  t846 = extract<55:48>(v12917)
  t847 = extract<47:40>(v12917)
  t848 = extract<39:32>(v12917)
  t849 = extract<31:24>(v12917)
  t850 = extract<23:16>(v12917)
  t851 = extract<15:8>(v12917)
  t852 = extract<63:56>(v12947)
  t853 = extract<55:48>(v12947)
  t854 = extract<47:40>(v12947)
  t855 = extract<39:32>(v12947)
  t856 = extract<31:24>(v12947)
  t857 = extract<23:16>(v12947)
  t858 = extract<15:8>(v12947)
  t859 = extract<63:56>(v13010)
  t860 = extract<55:48>(v13010)
  t861 = extract<47:40>(v13010)
  t862 = extract<39:32>(v13010)
  t863 = extract<31:24>(v13010)
  t864 = extract<23:16>(v13010)
  t865 = extract<15:8>(v13010)
  t866 = extract<63:56>(v12931)
  t867 = extract<55:48>(v12931)
  t868 = extract<47:40>(v12931)
  t869 = extract<39:32>(v12931)
  t870 = extract<31:24>(v12931)
  t871 = extract<23:16>(v12931)
  t872 = extract<15:8>(v12931)
  t873 = extract<63:56>(v12933)
  t874 = extract<55:48>(v12933)
  t875 = extract<47:40>(v12933)
  t876 = extract<39:32>(v12933)
  t877 = extract<31:24>(v12933)
  t878 = extract<23:16>(v12933)
  t879 = extract<15:8>(v12933)
  t880 = extract<63:56>(v12939)
  t881 = extract<55:48>(v12939)
  t882 = extract<47:40>(v12939)
  t883 = extract<39:32>(v12939)
  t884 = extract<31:24>(v12939)
  t885 = extract<23:16>(v12939)
  t886 = extract<15:8>(v12939)
  t887 = extract<63:56>(v13404)
  t888 = extract<55:48>(v13404)
  t889 = extract<47:40>(v13404)
  t890 = extract<39:32>(v13404)
  t891 = extract<31:24>(v13404)
  t892 = extract<23:16>(v13404)
  t893 = extract<15:8>(v13404)
  t894 = extract<63:56>(v12949)
  t895 = extract<55:48>(v12949)
  t896 = extract<47:40>(v12949)
  t897 = extract<39:32>(v12949)
  t898 = extract<31:24>(v12949)
  t899 = extract<23:16>(v12949)
  t900 = extract<15:8>(v12949)
  t901 = extract<63:56>(v12975)
  t902 = extract<55:48>(v12975)
  t903 = extract<47:40>(v12975)
  t904 = extract<39:32>(v12975)
  t905 = extract<31:24>(v12975)
  t906 = extract<23:16>(v12975)
  t907 = extract<15:8>(v12975)
  t908 = extract<63:56>(v14533)
  t909 = extract<55:48>(v14533)
  t910 = extract<47:40>(v14533)
  t911 = extract<39:32>(v14533)
  t912 = extract<31:24>(v14533)
  t913 = extract<23:16>(v14533)
  t914 = extract<15:8>(v14533)
  t915 = extract<63:56>(v14546)
  t916 = extract<55:48>(v14546)
  t917 = extract<47:40>(v14546)
  t918 = extract<39:32>(v14546)
  t919 = extract<31:24>(v14546)
  t920 = extract<23:16>(v14546)
  t921 = extract<15:8>(v14546)
  t922 = extract<63:56>(v14559)
  t923 = extract<55:48>(v14559)
  t924 = extract<47:40>(v14559)
  t925 = extract<39:32>(v14559)
  t926 = extract<31:24>(v14559)
  t927 = extract<23:16>(v14559)
  t928 = extract<15:8>(v14559)
  t929 = extract<63:56>(v14574)
  t930 = extract<55:48>(v14574)
  t931 = extract<47:40>(v14574)
  t932 = extract<39:32>(v14574)
  t933 = extract<31:24>(v14574)
  t934 = extract<23:16>(v14574)
  t935 = extract<15:8>(v14574)
  t936 = extract<63:56>(v14600)
  t937 = extract<55:48>(v14600)
  t938 = extract<47:40>(v14600)
  t939 = extract<39:32>(v14600)
  t940 = extract<31:24>(v14600)
  t941 = extract<23:16>(v14600)
  t942 = extract<15:8>(v14600)
  t943 = extract<63:56>(v14613)
  t944 = extract<55:48>(v14613)
  t945 = extract<47:40>(v14613)
  t946 = extract<39:32>(v14613)
  t947 = extract<31:24>(v14613)
  t948 = extract<23:16>(v14613)
  t949 = extract<15:8>(v14613)
  t950 = extract<31:0>(v16381)
  t951 = extract<31:0>(v16435)
  t952 = extract<31:0>(v16502)
  t953 = extract<31:0>(v16620)
  t954 = (v16668 - v16675)
  t955 = extract<31:0>(v16715)
  t956 = extract<63:56>(v16754)
  t957 = extract<55:48>(v16754)
  t958 = extract<47:40>(v16754)
  t959 = extract<39:32>(v16754)
  t960 = extract<31:24>(v16754)
  t961 = extract<23:16>(v16754)
  t962 = extract<15:8>(v16754)
  t963 = extract<63:56>(v17177)
  t964 = extract<55:48>(v17177)
  t965 = extract<47:40>(v17177)
  t966 = extract<39:32>(v17177)
  t967 = extract<31:24>(v17177)
  t968 = extract<23:16>(v17177)
  t969 = extract<15:8>(v17177)
  t970 = extract<31:0>(v17406)
  t971 = (v17408 - 0x174f7b6d)
  t972 = (v17411 + 0x174f7b65)
  t973 = (extract<31:0>(v17655) - 0x75cdb632)
  t974 = (v17683 + 0x75cdb62a)
  t975 = extract<63:56>(v17864)
  t976 = extract<55:48>(v17864)
  t977 = extract<47:40>(v17864)
  t978 = extract<39:32>(v17864)
  t979 = extract<31:24>(v17864)
  t980 = extract<23:16>(v17864)
  t981 = extract<15:8>(v17864)
  t982 = extract<63:56>(v18793)
  t983 = extract<55:48>(v18793)
  t984 = extract<47:40>(v18793)
  t985 = extract<39:32>(v18793)
  t986 = extract<31:24>(v18793)
  t987 = extract<23:16>(v18793)
  t988 = extract<15:8>(v18793)
  t989 = extract<63:56>(v18806)
  t990 = extract<55:48>(v18806)
  t991 = extract<47:40>(v18806)
  t992 = extract<39:32>(v18806)
  t993 = extract<31:24>(v18806)
  t994 = extract<23:16>(v18806)
  t995 = extract<15:8>(v18806)
  t996 = extract<63:56>(v18226)
  t997 = extract<55:48>(v18226)
  t998 = extract<47:40>(v18226)
  t999 = extract<39:32>(v18226)
  t1000 = extract<31:24>(v18226)
  t1001 = extract<23:16>(v18226)
  t1002 = extract<15:8>(v18226)
  t1003 = extract<63:56>(v18596)
  t1004 = extract<55:48>(v18596)
  t1005 = extract<47:40>(v18596)
  t1006 = extract<39:32>(v18596)
  t1007 = extract<31:24>(v18596)
  t1008 = extract<23:16>(v18596)
  t1009 = extract<15:8>(v18596)
  t1010 = extract<63:56>(v19424)
  t1011 = extract<55:48>(v19424)
  t1012 = extract<47:40>(v19424)
  t1013 = extract<39:32>(v19424)
  t1014 = extract<31:24>(v19424)
  t1015 = extract<23:16>(v19424)
  t1016 = extract<15:8>(v19424)
  t1017 = extract<63:56>(v19477)
  t1018 = extract<55:48>(v19477)
  t1019 = extract<47:40>(v19477)
  t1020 = extract<39:32>(v19477)
  t1021 = extract<31:24>(v19477)
  t1022 = extract<23:16>(v19477)
  t1023 = extract<15:8>(v19477)
  t1024 = extract<63:56>(v19490)
  t1025 = extract<55:48>(v19490)
  t1026 = extract<47:40>(v19490)
  t1027 = extract<39:32>(v19490)
  t1028 = extract<31:24>(v19490)
  t1029 = extract<23:16>(v19490)
  t1030 = extract<15:8>(v19490)
  t1031 = extract<63:56>(v19652)
  t1032 = extract<55:48>(v19652)
  t1033 = extract<47:40>(v19652)
  t1034 = extract<39:32>(v19652)
  t1035 = extract<31:24>(v19652)
  t1036 = extract<23:16>(v19652)
  t1037 = extract<15:8>(v19652)
  t1038 = extract<63:56>(v19665)
  t1039 = extract<55:48>(v19665)
  t1040 = extract<47:40>(v19665)
  t1041 = extract<39:32>(v19665)
  t1042 = extract<31:24>(v19665)
  t1043 = extract<23:16>(v19665)
  t1044 = extract<15:8>(v19665)
  t1045 = extract<31:0>(v22591)
  t1046 = extract<31:0>(v22666)
  t1047 = extract<31:0>(v22738)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427aa3b5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14056192a: mov rbp, rsp
    rbp = v2770;

    // 0x140561934: mov r13, r12
    r13 = v2673;

    // 0x140561937: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14056193c: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140561948: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x140561950: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x140561958: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x140561972: mov r8d, edx
    r8 = t1;

    // 0x14056197e: shr rdx, cl
    rdx = t2;

    // 0x140561998: mov rdi, rax
    rdi = v2794;

    // 0x14056199b: and rdi, r10
    rdi = t3;

    // 0x1405619a9: add rdx, r8
    rdx = v2903;

    // 0x1405619ac: add rsi, rdx
    rsi = v2907;

    // 0x1405619af: lea rcx, [rsi + rax]
    rcx = v2794;

    // 0x1405619b3: mov rdx, rcx
    rdx = v2923;

    // 0x1405619b6: and rdx, r10
    rdx = t4;

    // 0x1405619b9: mov r8, rsi
    r8 = v2915;

    // 0x1405619bf: add r8, r8
    r8 = v2936;

    // 0x1405619c2: sub rcx, r8
    rcx = v2923;

    // 0x1405619c5: mov r8, rax
    r8 = v2794;

    // 0x1405619c8: shr r8, 0x27
    r8 = t5;

    // 0x1405619cc: mov r9, rsi
    r9 = v2915;

    // 0x1405619d3: shr rax, 0x26
    rax = t6;

    // 0x1405619e0: adc r9d, r8d
    r9 = t7;

    // 0x1405619e3: and rcx, r10
    rcx = t8;

    // 0x1405619e9: sbb r9d, eax
    r9 = t7;

    // 0x1405619ec: shl r9, 0x27
    r9 = t9;

    // 0x1405619f0: or r9, rcx
    r9 = t10;

    // 0x140561a01: sub r9, r8
    r9 = t11;

    // 0x140561a08: mov rcx, r11
    rcx = v2811;

    // 0x140561a0b: and rcx, r10
    rcx = t12;

    // 0x140561a13: add rdx, r11
    rdx = t13;

    // 0x140561a16: and rdx, r10
    rdx = t14;

    // 0x140561a19: shr r11, 0x27
    r11 = t15;

    // 0x140561a20: mov ecx, r11d
    rcx = t16;

    // 0x140561a23: adc ecx, 0
    rcx = t17;

    // 0x140561a26: shl rcx, 0x27
    rcx = t18;

    // 0x140561a2a: mov r10, rdx
    r10 = v3096;

    // 0x140561a2d: sub r10, r8
    r10 = t19;

    // 0x140561a30: add r10, rcx
    r10 = t20;

    // 0x140561a40: mov rsi, qword ptr [r13 + 0xc0]
    rsi = v2390;

    // 0x140561a80: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x140561a8b: mov rax, qword ptr [r13 + 0x30]
    rax = v2050;

    // 0x140561a9a: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x140561aa5: mov rax, qword ptr [r13 + 0xa8]
    rax = v2315;

    // 0x140561ab0: mov rbx, qword ptr [r13 + 0xe8]
    rbx = v2051;

    // 0x140561abe: mov r14, qword ptr [r13 + 0xf8]
    r14 = v2053;

    // 0x140561acc: mov rax, qword ptr [r13 + 0x150]
    rax = v2403;

    // 0x140561ad7: mov rbx, qword ptr [r13 + 0x170]
    rbx = v2049;

    // 0x140561ae5: mov rcx, qword ptr [r13 + 8]
    rcx = v2048;

    // 0x140561af7: mov r9, r14
    r9 = v3308;

    // 0x140561afa: imul r9, rbx
    r9 = t21;

    // 0x140561afe: add r9, qword ptr [r10 + r8]
    r9 = v3355;

    // 0x140561b09: mov r10, r12
    r10 = v2813;

    // 0x140561b3a: add rcx, r10
    rcx = t22;

    // 0x140561b41: mov r10, rbx
    r10 = v3382;

    // 0x140561b48: imul r10, r15
    r10 = v3267;

    // 0x140561b6b: add rax, r9
    rax = v3494;

    // 0x140561b7d: adc r11d, 0
    r11 = t23;

    // 0x140561b81: shl r11, 0x27
    r11 = t24;

    // 0x140561b85: or r11, rdx
    r11 = t25;

    // 0x140561b99: mov rax, r8
    rax = v3063;

    // 0x140561b9c: sub rax, r11
    rax = t26;

    // 0x140561b9f: mov rcx, r11
    rcx = v3558;

    // 0x140561baa: imul rax, rsi
    rax = v3581;

    // 0x140561bc2: mov r11, qword ptr [rbp - 0x98]
    r11 = v3164;

    // 0x140561bcc: sub rdx, rcx
    rdx = t27;

    // 0x140561bcf: sub rdx, rax
    rdx = t28;

    // 0x140561bdc: add rax, rdx
    rax = t29;

    // 0x140561bdf: mov r15, rax
    r15 = v3665;

    // 0x140561bfa: mov r9, qword ptr [rbp - 0x20]
    r9 = v3282;

    // 0x140561c11: imul rdx, rsi
    rdx = v3717;

    // 0x140561c3b: mov r14, qword ptr [rbp - 0x30]
    r14 = v2832;

    // 0x140561c43: add rcx, rdi
    rcx = v3772;

    // 0x140561c67: mov r8, r12
    r8 = v2813;

    // 0x140561c8e: add rcx, rdx
    rcx = v3853;

    // 0x140561ca2: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3269;

    // 0x140561ca6: mov r9, rsi
    r9 = v3886;

    // 0x140561ca9: xor r9, rdi
    r9 = t30;

    // 0x140561cac: imul r9, rdi
    r9 = t31;

    // 0x140561cb0: mov rdx, r9
    rdx = v3897;

    // 0x140561cb3: shr rdx, 0x3c
    rdx = t32;

    // 0x140561cbe: mov r8, r9
    r8 = v3897;

    // 0x140561cc3: shr r8, cl
    r8 = t33;

    // 0x140561cc6: mov ecx, edx
    rcx = t34;

    // 0x140561cc8: shr r8, cl
    r8 = t35;

    // 0x140561ccb: xor r8, r9
    r8 = t36;

    // 0x140561cce: imul r8, rdi
    r8 = t37;

    // 0x140561cdc: mov r9, rsi
    r9 = v3886;

    // 0x140561cdf: xor r9, rdi
    r9 = t38;

    // 0x140561ce2: imul r9, rdi
    r9 = t39;

    // 0x140561ce6: mov rdx, r9
    rdx = v3970;

    // 0x140561ce9: shr rdx, 0x3c
    rdx = t40;

    // 0x140561ced: mov r10, r9
    r10 = v3970;

    // 0x140561cf2: shr r10, cl
    r10 = t41;

    // 0x140561cf5: mov ecx, edx
    rcx = t42;

    // 0x140561cf7: shr r10, cl
    r10 = t43;

    // 0x140561cfa: xor r10, r9
    r10 = t44;

    // 0x140561cfd: imul r10, rdi
    r10 = t45;

    // 0x140561d01: xor r10, r8
    r10 = t46;

    // 0x140561d0e: add rdi, r10
    rdi = t47;

    // 0x140561d1b: mov r10, rsi
    r10 = v3886;

    // 0x140561d1e: xor r10, r9
    r10 = t48;

    // 0x140561d21: imul r10, r9
    r10 = t49;

    // 0x140561d25: mov rdx, r10
    rdx = v4043;

    // 0x140561d28: shr rdx, 0x3c
    rdx = t50;

    // 0x140561d2c: mov r11, r10
    r11 = v4043;

    // 0x140561d31: shr r11, cl
    r11 = t51;

    // 0x140561d34: mov ecx, edx
    rcx = t52;

    // 0x140561d36: shr r11, cl
    r11 = t53;

    // 0x140561d39: xor r11, r10
    r11 = t54;

    // 0x140561d3c: imul r11, r9
    r11 = t55;

    // 0x140561d40: xor r11, r8
    r11 = t56;

    // 0x140561d4d: xor r9, r11
    r9 = t57;

    // 0x140561d5a: mov r11, rsi
    r11 = v3886;

    // 0x140561d5d: xor r11, r10
    r11 = t58;

    // 0x140561d60: imul r11, r10
    r11 = t59;

    // 0x140561d64: mov rdx, r11
    rdx = v4115;

    // 0x140561d67: shr rdx, 0x3c
    rdx = t60;

    // 0x140561d6b: mov rbx, r11
    rbx = v4115;

    // 0x140561d70: shr rbx, cl
    rbx = t61;

    // 0x140561d73: mov ecx, edx
    rcx = t62;

    // 0x140561d75: shr rbx, cl
    rbx = t63;

    // 0x140561d78: xor rbx, r11
    rbx = t64;

    // 0x140561d7b: imul rbx, r10
    rbx = t65;

    // 0x140561d7f: xor rbx, r8
    rbx = t66;

    // 0x140561d8c: xor rcx, rbx
    rcx = t67;

    // 0x140561d9c: or rcx, r9
    rcx = t68;

    // 0x140561d9f: sete bl
    rbx = t69;

    // 0x140561dac: mov r10, rsi
    r10 = v3886;

    // 0x140561daf: xor r10, r9
    r10 = t70;

    // 0x140561db2: imul r10, r9
    r10 = t71;

    // 0x140561db6: mov rdx, r10
    rdx = v4218;

    // 0x140561db9: shr rdx, 0x3c
    rdx = t72;

    // 0x140561dbd: mov r11, r10
    r11 = v4218;

    // 0x140561dc2: shr r11, cl
    r11 = t73;

    // 0x140561dc5: mov ecx, edx
    rcx = t74;

    // 0x140561dc7: shr r11, cl
    r11 = t75;

    // 0x140561dca: xor r11, r10
    r11 = t76;

    // 0x140561dcd: imul r11, r9
    r11 = t77;

    // 0x140561dd1: xor r11, r8
    r11 = t78;

    // 0x140561de3: sete cl
    rcx = t79;

    // 0x140561de6: mov r10, rcx
    r10 = v4287;

    // 0x140561df7: mov r9, rax
    r9 = v4291;

    // 0x140561dfa: mov rsi, rax
    rsi = v4291;

    // 0x140561dfd: xor r9, r8
    r9 = v4293;

    // 0x140561e04: mov rdx, r9
    rdx = v4306;

    // 0x140561e1a: mov rax, r9
    rax = v4306;

    // 0x140561e28: and r10d, ebx
    r10 = t80;

    // 0x140561e43: mov r9, rsi
    r9 = v4297;

    // 0x140561e46: mov r14, rsi
    r14 = v4297;

    // 0x140561e49: xor r9, r8
    r9 = v4397;

    // 0x140561e50: mov rdx, r9
    rdx = v4410;

    // 0x140561e57: mov rbx, r9
    rbx = v4410;

    // 0x140561e7c: mov rsi, rcx
    rsi = v4463;

    // 0x140561e97: mov r8, r14
    r8 = v4401;

    // 0x140561e9a: xor r8, rax
    r8 = v4483;

    // 0x140561ea1: mov rdx, r8
    rdx = v4505;

    // 0x140561ea8: mov r9, r8
    r9 = v4505;

    // 0x140561ed4: imul rdi, r10
    rdi = t81;

    // 0x140561eee: sub r12, rdi
    r12 = t82;

    // 0x140561ef1: imul r12, qword ptr [rbp - 0x38]
    r12 = v4606;

    // 0x140561ef6: mov rax, rsi
    rax = v4470;

    // 0x140561ef9: or rax, rcx
    rax = v4558;

    // 0x140561efc: sete dil
    rdi = t83;

    // 0x140561f0a: mov r10, r14
    r10 = v4401;

    // 0x140561f0d: xor r10, r9
    r10 = v4629;

    // 0x140561f14: mov rdx, r10
    rdx = v4640;

    // 0x140561f1b: mov r11, r10
    r11 = v4640;

    // 0x140561f57: mov r8, qword ptr [rbp - 0x60]
    r8 = v3267;

    // 0x140561f5b: mov r14, r8
    r14 = v4717;

    // 0x140561f65: mov rdx, r14
    rdx = v4728;

    // 0x140561f6c: mov r11, r14
    r11 = v4728;

    // 0x140561f8b: mov r15, r8
    r15 = v4717;

    // 0x140561f95: mov rdx, r15
    rdx = v4783;

    // 0x140561f9c: mov r9, r15
    r9 = v4783;

    // 0x140561fb3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3239;

    // 0x140561fe2: mov rsi, r8
    rsi = v4717;

    // 0x140561fe5: mov r11, r8
    r11 = v4717;

    // 0x140561fef: mov rdx, r11
    rdx = v4901;

    // 0x140561ff6: mov r14, r11
    r14 = v4901;

    // 0x140562028: mov r14, rsi
    r14 = v4890;

    // 0x140562032: mov rdx, r14
    rdx = v4974;

    // 0x140562039: mov r15, r14
    r15 = v4974;

    // 0x140562080: mov r10, qword ptr [rbp - 0x88]
    r10 = v4401;

    // 0x140562087: xor r10, rax
    r10 = v5072;

    // 0x14056208e: mov rdx, r10
    rdx = v5083;

    // 0x140562095: mov rsi, r10
    rsi = v5083;

    // 0x1405620bf: add r12, qword ptr [rbp - 0x18]
    r12 = t84;

    // 0x1405620c3: mov rax, rsi
    rax = v5147;

    // 0x1405620c6: sub rax, r12
    rax = t85;

    // 0x1405620da: add rdx, rax
    rdx = t86;

    // 0x1405620dd: imul rdx, rcx
    rdx = v5196;

    // 0x1405620e1: mov r8, rdx
    r8 = v5204;

    // 0x1405620ee: mov r13, qword ptr [rbp - 0x58]
    r13 = v2813;

    // 0x140562113: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2796;

    // 0x140562117: mov r9, rdx
    r9 = v5240;

    // 0x14056211a: xor r9, rdi
    r9 = v5238;

    // 0x140562121: mov rsi, r9
    rsi = v5251;

    // 0x140562133: mov rax, r9
    rax = v5251;

    // 0x140562141: add r8, r12
    r8 = t87;

    // 0x140562144: mov r15, r8
    r15 = v5301;

    // 0x140562158: mov r8, rdx
    r8 = v5240;

    // 0x14056215b: xor r8, rdi
    r8 = v5322;

    // 0x140562162: mov rsi, r8
    rsi = v5333;

    // 0x140562169: mov r9, r8
    r9 = v5333;

    // 0x140562198: mov r8, rdx
    r8 = v5240;

    // 0x14056219b: xor r8, rax
    r8 = v5393;

    // 0x1405621a2: mov rsi, r8
    rsi = v5404;

    // 0x1405621a9: mov r10, r8
    r10 = v5404;

    // 0x1405621dd: sub rsi, r15
    rsi = t88;

    // 0x1405621e0: mov r12, r15
    r12 = v5309;

    // 0x1405621ee: mov r15, rsi
    r15 = v5498;

    // 0x140562208: mov r8, rdx
    r8 = v5240;

    // 0x14056220b: xor r8, rdi
    r8 = v5524;

    // 0x140562212: mov rsi, r8
    rsi = v5535;

    // 0x140562219: mov r11, r8
    r11 = v5535;

    // 0x140562266: mov r8, rdx
    r8 = v5240;

    // 0x140562269: xor r8, rdi
    r8 = v5641;

    // 0x140562270: mov rsi, r8
    rsi = v5652;

    // 0x140562277: mov rax, r8
    rax = v5652;

    // 0x14056228f: sub rax, r12
    rax = t89;

    // 0x140562292: mov rdx, r12
    rdx = v5483;

    // 0x14056229c: sub rax, r15
    rax = v5703;

    // 0x14056229f: mov r10, r15
    r10 = v5502;

    // 0x1405622b3: mov r12, qword ptr [rbp - 0x28]
    r12 = v3269;

    // 0x1405622b7: mov rdi, r12
    rdi = v5747;

    // 0x1405622ba: xor rdi, r15
    rdi = t90;

    // 0x1405622bd: imul rdi, r15
    rdi = t91;

    // 0x1405622c1: mov rsi, rdi
    rsi = v5758;

    // 0x1405622c4: shr rsi, 0x3c
    rsi = t92;

    // 0x1405622d1: mov r8, rdi
    r8 = v5758;

    // 0x1405622d6: shr r8, cl
    r8 = t93;

    // 0x1405622d9: mov ecx, esi
    rcx = t94;

    // 0x1405622db: shr r8, cl
    r8 = t95;

    // 0x1405622e8: add r9, rax
    r9 = t96;

    // 0x1405622f5: mov rsi, r12
    rsi = v5747;

    // 0x1405622f8: xor rsi, rax
    rsi = t97;

    // 0x1405622fb: imul rsi, rax
    rsi = t98;

    // 0x1405622ff: mov r14, rsi
    r14 = v5830;

    // 0x140562302: shr r14, 0x3c
    r14 = t99;

    // 0x140562306: mov r11, rsi
    r11 = v5830;

    // 0x14056230b: shr r11, cl
    r11 = t100;

    // 0x14056230e: mov ecx, r14d
    rcx = t101;

    // 0x140562311: shr r11, cl
    r11 = t102;

    // 0x140562314: xor r8, rdi
    r8 = t103;

    // 0x140562317: imul r8, r15
    r8 = t104;

    // 0x14056231b: xor r11, rsi
    r11 = t105;

    // 0x14056231e: imul r11, rax
    r11 = t106;

    // 0x140562322: xor r8, r11
    r8 = t107;

    // 0x14056232f: mov rdi, r12
    rdi = v5747;

    // 0x140562332: xor rdi, rax
    rdi = t108;

    // 0x140562335: imul rdi, rax
    rdi = t109;

    // 0x140562339: mov rsi, rdi
    rsi = v5904;

    // 0x14056233c: shr rsi, 0x3c
    rsi = t110;

    // 0x140562340: mov r14, rdi
    r14 = v5904;

    // 0x140562345: shr r14, cl
    r14 = t111;

    // 0x140562348: mov ecx, esi
    rcx = t112;

    // 0x14056234a: shr r14, cl
    r14 = t113;

    // 0x140562357: xor rcx, r8
    rcx = t114;

    // 0x14056235a: xor r14, rdi
    r14 = t115;

    // 0x14056235d: imul r14, rax
    r14 = t116;

    // 0x140562361: xor r14, r11
    r14 = t117;

    // 0x14056236e: xor rsi, r14
    rsi = t118;

    // 0x140562379: mov r13, qword ptr [rbp - 0x30]
    r13 = v2832;

    // 0x140562384: add rax, rdx
    rax = v5711;

    // 0x140562391: sub r8, rax
    r8 = t119;

    // 0x1405623a0: or rsi, rcx
    rsi = t120;

    // 0x1405623a3: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3558;

    // 0x1405623a7: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3613;

    // 0x1405623ae: lea rcx, [rdx + rcx]
    rcx = t121;

    // 0x1405623b2: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4176;

    // 0x1405623c1: sete dil
    rdi = t122;

    // 0x1405623cf: mov rsi, r12
    rsi = v5747;

    // 0x1405623d2: xor rsi, rdx
    rsi = t123;

    // 0x1405623d5: imul rsi, rdx
    rsi = t124;

    // 0x1405623d9: mov r14, rsi
    r14 = v6067;

    // 0x1405623dc: shr r14, 0x3c
    r14 = t125;

    // 0x1405623e0: mov r15, rsi
    r15 = v6067;

    // 0x1405623e5: shr r15, cl
    r15 = t126;

    // 0x1405623e8: mov ecx, r14d
    rcx = t127;

    // 0x1405623eb: shr r15, cl
    r15 = t128;

    // 0x1405623f8: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3786;

    // 0x1405623ff: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3865;

    // 0x14056240d: xor r15, rsi
    r15 = t129;

    // 0x140562410: imul r15, rdx
    r15 = t130;

    // 0x140562414: xor r15, r11
    r15 = t131;

    // 0x140562426: sete dl
    rdx = t132;

    // 0x140562429: mov r10, rdx
    r10 = v6160;

    // 0x140562436: xor r12, rdx
    r12 = t133;

    // 0x140562439: imul r12, rdx
    r12 = t134;

    // 0x14056243d: mov rsi, r12
    rsi = v6173;

    // 0x140562440: shr rsi, 0x3c
    rsi = t135;

    // 0x140562444: mov r14, r12
    r14 = v6173;

    // 0x140562449: shr r14, cl
    r14 = t136;

    // 0x14056244c: mov ecx, esi
    rcx = t137;

    // 0x14056244e: shr r14, cl
    r14 = t138;

    // 0x140562458: xor r14, r12
    r14 = t139;

    // 0x14056245b: imul r14, rdx
    r14 = t140;

    // 0x14056245f: xor r14, r11
    r14 = t141;

    // 0x140562462: sub r14, qword ptr [rbp - 0xa8]
    r14 = t142;

    // 0x140562469: sub r14, qword ptr [rbp - 0xb0]
    r14 = v6234;

    // 0x140562470: sub r14, r9
    r14 = v6242;

    // 0x140562473: sub r14, r8
    r14 = v6250;

    // 0x140562480: add rcx, r14
    rcx = t143;

    // 0x140562483: add rax, qword ptr [rbp - 0xa0]
    rax = t144;

    // 0x14056248a: add rax, r8
    rax = v6276;

    // 0x140562497: add rdx, rax
    rdx = t145;

    // 0x1405624a2: add rdx, rcx
    rdx = v6294;

    // 0x1405624a9: mov rax, qword ptr [rbp - 0x58]
    rax = v2813;

    // 0x1405624b5: mov rax, qword ptr [rbp - 0x90]
    rax = v3675;

    // 0x1405624bf: add rax, qword ptr [rbp - 0x108]
    rax = v3422;

    // 0x1405624c6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3382;

    // 0x1405624d2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5485;

    // 0x1405624d6: or rdx, qword ptr [rbp - 0x10]
    rdx = v5623;

    // 0x1405624da: or rdx, rcx
    rdx = v6374;

    // 0x1405624dd: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3441;

    // 0x1405624e1: imul rcx, rdx
    rcx = v6408;

    // 0x1405624e5: sub rax, rcx
    rax = t146;

    // 0x1405624e8: add rcx, qword ptr [rbp - 0x50]
    rcx = t147;

    // 0x1405624f6: add rsi, rcx
    rsi = t148;

    // 0x1405624f9: or r10, qword ptr [rbp - 0x80]
    r10 = v6009;

    // 0x140562505: add rsi, rax
    rsi = v6432;

    // 0x14056250c: mov rax, qword ptr [rbp - 0x70]
    rax = v3321;

    // 0x140562510: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3254;

    // 0x140562517: sub rax, rcx
    rax = t149;

    // 0x14056251e: add rax, rcx
    rax = v6483;

    // 0x14056252f: mov r8, qword ptr [rbp - 0x88]
    r8 = v4401;

    // 0x140562536: mov r10, r8
    r10 = v6518;

    // 0x140562539: xor r10, rdi
    r10 = v6516;

    // 0x140562540: mov rsi, r10
    rsi = v6529;

    // 0x140562547: mov rax, r10
    rax = v6529;

    // 0x140562568: mov rcx, r8
    rcx = v6518;

    // 0x14056256b: xor rcx, rdi
    rcx = v6575;

    // 0x140562572: mov rsi, rcx
    rsi = v6586;

    // 0x140562579: mov r10, rcx
    r10 = v6586;

    // 0x14056257c: mov r8, rcx
    r8 = v6586;

    // 0x1405625aa: mov r8, qword ptr [rbp - 0x128]
    r8 = v3473;

    // 0x1405625c6: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3494;

    // 0x1405625d3: mov r9, qword ptr [rbp - 0x60]
    r9 = v3267;

    // 0x1405625e4: mov rdi, r10
    rdi = v6689;

    // 0x1405625ee: mov rax, rdi
    rax = v6702;

    // 0x1405625f5: mov r11, rdi
    r11 = v6702;

    // 0x140562614: mov r12, r10
    r12 = v6689;

    // 0x14056261e: mov rax, r12
    rax = v6755;

    // 0x140562625: mov rdi, r12
    rdi = v6755;

    // 0x14056264b: mov r15, r10
    r15 = v6689;

    // 0x140562655: mov rax, r15
    rax = v6821;

    // 0x14056265c: mov r12, r15
    r12 = v6821;

    // 0x14056268e: mov r15, r8
    r15 = v6652;

    // 0x140562694: imul rsi, qword ptr [rbp - 0x20]
    rsi = v6679;

    // 0x14056269f: mov r8, qword ptr [rbp - 0x58]
    r8 = v2813;

    // 0x1405626b0: mov r9, r8
    r9 = v6922;

    // 0x1405626d5: mov rax, r10
    rax = v6974;

    // 0x1405626dc: mov r12, r10
    r12 = v6974;

    // 0x1405626e7: shr r12, cl
    r12 = v6991;

    // 0x14056272a: mov r8, qword ptr [rbp - 0x140]
    r8 = v3513;

    // 0x140562739: add r15, rcx
    r15 = v6904;

    // 0x14056273c: sub rbx, rcx
    rbx = v7079;

    // 0x14056273f: sub r8, rcx
    r8 = v7089;

    // 0x140562747: add r15, rbx
    r15 = v7101;

    // 0x14056274a: sub r8, rbx
    r8 = v7117;

    // 0x14056274d: mov r9, qword ptr [rbp - 0x48]
    r9 = v6440;

    // 0x140562755: add r8, r15
    r8 = v7129;

    // 0x140562758: mov r14, qword ptr [rbp - 0x90]
    r14 = v3675;

    // 0x14056275f: mov rcx, r14
    rcx = v7159;

    // 0x140562762: mov r11, qword ptr [rbp - 0x60]
    r11 = v3267;

    // 0x140562766: or rcx, r11
    rcx = v7163;

    // 0x140562769: lea rax, [r14 + r11]
    rax = v7163;

    // 0x14056276d: mov rsi, rax
    rsi = v7172;

    // 0x140562773: mov rcx, r14
    rcx = v7159;

    // 0x1405627a7: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3295;

    // 0x1405627ae: sub rax, rcx
    rax = t150;

    // 0x1405627b1: add rax, r14
    rax = v7273;

    // 0x1405627b4: mov r15, r9
    r15 = v7145;

    // 0x1405627bb: add rax, rcx
    rax = v7271;

    // 0x1405627be: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2796;

    // 0x1405627c2: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3045;

    // 0x1405627c9: sub rdi, rcx
    rdi = v7305;

    // 0x1405627d0: add rdi, rcx
    rdi = v7303;

    // 0x1405627e1: mov r10, qword ptr [rbp - 0x148]
    r10 = v3308;

    // 0x1405627e8: imul rsi, r10
    rsi = t151;

    // 0x1405627ec: imul rdx, r10
    rdx = v7331;

    // 0x1405627fd: imul r10, rdx
    r10 = t152;

    // 0x140562801: add r10, rsi
    r10 = t153;

    // 0x140562804: imul rdx, rcx
    rdx = t154;

    // 0x140562808: add rdx, qword ptr [rbp - 0x150]
    rdx = t155;

    // 0x140562813: add rdx, r10
    rdx = v7354;

    // 0x14056281b: mov r10b, byte ptr [rbp - 5]
    r10 = t156;

    // 0x14056282b: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3334;

    // 0x140562832: mov r14, qword ptr [rbp - 0x40]
    r14 = v6041;

    // 0x140562836: sub r14, rsi
    r14 = t157;

    // 0x140562839: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5599;

    // 0x14056284a: mov r9, qword ptr [rbp - 0x100]
    r9 = v4695;

    // 0x140562851: or r9, qword ptr [rbp - 0x110]
    r9 = v4463;

    // 0x14056285d: or r9, qword ptr [rbp - 0x118]
    r9 = v4558;

    // 0x140562864: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2792;

    // 0x14056286b: mov r9, qword ptr [rbp - 0x28]
    r9 = v6317;

    // 0x140562873: mov r11, qword ptr [rbp - 0x50]
    r11 = v6462;

    // 0x14056287c: mov r11, qword ptr [rbp - 0x70]
    r11 = v6497;

    // 0x1405628a2: setne al
    rax = t158;

    // 0x1405628a5: or al, r10b
    rax = t158;

    // 0x1405628c4: or rcx, r15
    rcx = v7289;

    // 0x1405628cb: add rcx, rsi
    rcx = v7415;

    // 0x1405628ec: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3241;

    // 0x1405628f3: add rax, rsi
    rax = v7650;

    // 0x140562910: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5485;

    // 0x140562918: add rdx, rcx
    rdx = v7672;

    // 0x140562942: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4368;

    // 0x140562949: imul rax, rcx
    rax = t159;

    // 0x140562957: imul rdx, rcx
    rdx = t160;

    // 0x140562965: add rcx, rdx
    rcx = t161;

    // 0x140562968: imul rcx, qword ptr [rbp - 0x38]
    rcx = v7742;

    // 0x14056296d: sub rdx, rcx
    rdx = t162;

    // 0x14056297a: add rsi, rdx
    rsi = t163;

    // 0x140562981: sub rdx, rsi
    rdx = v7754;

    // 0x14056298e: add rdi, rdx
    rdi = t164;

    // 0x140562996: sub rdx, rdi
    rdx = v7776;

    // 0x1405629a3: add r8, rdx
    r8 = t165;

    // 0x1405629ab: sub rdx, r8
    rdx = v7798;

    // 0x1405629b8: add r10, rdx
    r10 = t166;

    // 0x1405629c0: add rax, qword ptr [rbp - 0x98]
    rax = t167;

    // 0x1405629c7: add rax, rcx
    rax = t168;

    // 0x1405629ca: add rax, rsi
    rax = v7850;

    // 0x1405629cd: add rax, rdi
    rax = v7858;

    // 0x1405629d0: add rax, r8
    rax = v7866;

    // 0x1405629d3: add rax, r10
    rax = v7874;

    // 0x1405629e0: add rcx, rax
    rcx = t169;

    // 0x1405629e3: add rcx, r9
    rcx = t170;

    // 0x1405629ed: pop rbp
    rbp = v2057;

    // 0x1415044c6: mov rbp, rsp
    rbp = v7921;

    // 0x1415044d0: mov rax, qword ptr [r12]
    rax = v7470;

    // 0x1415044db: mov rax, qword ptr [r12 + 8]
    rax = v7483;

    // 0x1415044e4: mov rax, qword ptr [r12 + 0x30]
    rax = v7496;

    // 0x1415044f0: mov rax, qword ptr [r12 + 0x48]
    rax = v7151;

    // 0x1415044f9: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x141504501: mov r10, qword ptr [r12 + 0x198]
    r10 = v7686;

    // 0x141504551: mov rcx, r11
    rcx = v8070;

    // 0x141504564: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141504570: imul rdx, rdi
    rdx = v8090;

    // 0x14150457a: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v7319;

    // 0x141504589: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v7378;

    // 0x141504598: mov rcx, qword ptr [r12 + 0x170]
    rcx = v7617;

    // 0x1415045b1: mov rsi, qword ptr [rcx + rax]
    rsi = v5038;

    // 0x1415045bf: mov r9, rsi
    r9 = v8172;

    // 0x1415045c9: mov rdx, r9
    rdx = v8185;

    // 0x1415045d3: mov rax, r10
    rax = v7997;

    // 0x1415045e2: mov rdi, r9
    rdi = v8185;

    // 0x1415045f0: xor rdi, r9
    rdi = v8185;

    // 0x141504601: mov r10, rsi
    r10 = v8172;

    // 0x14150460b: mov rdx, r10
    rdx = v8270;

    // 0x141504612: mov r8, r10
    r8 = v8270;

    // 0x141504620: xor r8, r10
    r8 = v8270;

    // 0x141504641: mov r9, rsi
    r9 = v8172;

    // 0x14150464b: mov rdx, r9
    rdx = v8341;

    // 0x141504652: mov r10, r9
    r10 = v8341;

    // 0x141504660: xor r10, r9
    r10 = v8341;

    // 0x14150468b: mov rax, r14
    rax = v7995;

    // 0x1415046bd: mov rdx, rsi
    rdx = v8468;

    // 0x1415046c4: mov r15, rsi
    r15 = v8468;

    // 0x1415046d2: xor r15, rsi
    r15 = v8468;

    // 0x1415046fd: sub r10, rcx
    r10 = v8551;

    // 0x141504703: add r9, rcx
    r9 = v8567;

    // 0x141504706: imul r10, qword ptr [rbp - 8]
    r10 = v8559;

    // 0x141504718: mov r8, qword ptr [rcx + r9]
    r8 = v5038;

    // 0x141504726: mov r10, r8
    r10 = v8597;

    // 0x141504730: mov rdx, r10
    rdx = v8610;

    // 0x141504737: mov rbx, r10
    rbx = v8610;

    // 0x141504745: xor rbx, r10
    rbx = v8610;

    // 0x141504756: mov r10, r8
    r10 = v8597;

    // 0x141504760: mov rdx, r10
    rdx = v8665;

    // 0x141504767: mov r15, r10
    r15 = v8665;

    // 0x141504775: xor r15, r10
    r15 = v8665;

    // 0x141504796: mov r10, r8
    r10 = v8597;

    // 0x1415047a0: mov rdx, r10
    rdx = v8736;

    // 0x1415047a7: mov r15, r10
    r15 = v8736;

    // 0x1415047d6: mov rax, qword ptr [rbp - 0x30]
    rax = v7997;

    // 0x14150480c: mov rdx, r8
    rdx = v8861;

    // 0x141504813: mov r14, r8
    r14 = v8861;

    // 0x14150481e: shr r14, cl
    r14 = v8878;

    // 0x141504845: mov r8, rcx
    r8 = v8933;

    // 0x141504856: mov rdx, rax
    rdx = v8798;

    // 0x14150485c: mov r9, qword ptr [rbp - 0x40]
    r9 = v7995;

    // 0x141504884: mov r12, rdi
    r12 = v8984;

    // 0x141504887: xor r12, rbx
    r12 = v8986;

    // 0x14150488e: mov rsi, r12
    rsi = v9008;

    // 0x14150489b: mov r14, r12
    r14 = v9008;

    // 0x1415048b5: xor r14, r12
    r14 = v9008;

    // 0x1415048c6: mov rdx, rdi
    rdx = v8984;

    // 0x1415048c9: mov r12, rdi
    r12 = v8984;

    // 0x1415048cc: xor r12, r9
    r12 = v9079;

    // 0x1415048d3: mov rsi, r12
    rsi = v9092;

    // 0x1415048da: mov rbx, r12
    rbx = v9092;

    // 0x1415048f0: mov r12, r8
    r12 = v8940;

    // 0x14150491e: mov rax, rdx
    rax = v9081;

    // 0x141504921: mov r8, rdx
    r8 = v9081;

    // 0x141504928: xor rax, r14
    rax = v9180;

    // 0x14150492f: mov rdx, rax
    rdx = v9204;

    // 0x141504936: mov rsi, rax
    rsi = v9204;

    // 0x141504944: shr rsi, cl
    rsi = v9225;

    // 0x14150497e: xor r8, rax
    r8 = v9304;

    // 0x141504985: mov rsi, r8
    rsi = v9313;

    // 0x14150498c: mov r9, r8
    r9 = v9313;

    // 0x1415049cf: add r15, qword ptr [rbp - 0x18]
    r15 = v8817;

    // 0x1415049d3: sub r15, r12
    r15 = v9420;

    // 0x1415049d6: imul r15, qword ptr [rbp - 8]
    r15 = v9428;

    // 0x1415049e7: mov r8, qword ptr [rbp - 0x30]
    r8 = v7997;

    // 0x1415049f5: sub r11, r12
    r11 = v8070;

    // 0x141504a0f: add r10, r12
    r10 = v9506;

    // 0x141504a15: imul r11, rcx
    r11 = v9498;

    // 0x141504a26: mov rcx, qword ptr [rax + r10]
    rcx = v5038;

    // 0x141504a3e: mov r14, qword ptr [rbp - 0x10]
    r14 = v8098;

    // 0x141504a5f: mov rax, rcx
    rax = v9544;

    // 0x141504a62: mov r15, rcx
    r15 = v9544;

    // 0x141504a6c: mov rsi, rax
    rsi = v9598;

    // 0x141504a73: mov r10, rax
    r10 = v9598;

    // 0x141504a8e: mov rdx, r15
    rdx = v9589;

    // 0x141504a91: mov r12, r15
    r12 = v9589;

    // 0x141504a9b: mov rsi, rdx
    rsi = v9651;

    // 0x141504aa2: mov r15, rdx
    r15 = v9651;

    // 0x141504ab4: xor r15, rdx
    r15 = v9651;

    // 0x141504ac8: mov rdx, r12
    rdx = v9642;

    // 0x141504ad9: mov rsi, rdx
    rsi = v9728;

    // 0x141504ae0: mov r11, rdx
    r11 = v9728;

    // 0x141504b26: mov rdx, r12
    rdx = v9642;

    // 0x141504b30: mov rsi, rdx
    rsi = v9824;

    // 0x141504b37: mov r15, rdx
    r15 = v9824;

    // 0x141504b45: xor r15, rdx
    r15 = v9824;

    // 0x141504b6a: mov r15, rax
    r15 = v9896;

    // 0x141504b77: mov r12, r8
    r12 = v9449;

    // 0x141504b8e: mov rax, rcx
    rax = v9918;

    // 0x141504b9b: mov r11, r15
    r11 = v9903;

    // 0x141504ba2: mov r10, r14
    r10 = v9557;

    // 0x141504ba8: mov r8, qword ptr [rbp - 0x38]
    r8 = v9398;

    // 0x141504bb0: add rax, r9
    rax = v9577;

    // 0x141504bb3: sub rax, r11
    rax = v9971;

    // 0x141504bb6: add r11, rdi
    r11 = v9548;

    // 0x141504bb9: mov rdi, qword ptr [rbp - 8]
    rdi = v8055;

    // 0x141504bbd: imul rax, rdi
    rax = v9979;

    // 0x141504be1: mov r9, qword ptr [rbp - 0x20]
    r9 = v9459;

    // 0x141504be5: imul rcx, r9
    rcx = v10028;

    // 0x141504bfc: mov r14, rsi
    r14 = v10059;

    // 0x141504c2b: imul rsi, r14
    rsi = v10098;

    // 0x141504c60: imul rax, rdi
    rax = v10181;

    // 0x141504c84: imul rdx, r9
    rdx = v10220;

    // 0x141504c95: mov r9, r12
    r9 = v9907;

    // 0x141504cbf: imul rsi, r14
    rsi = v10261;

    // 0x141504ccd: mov r10, r12
    r10 = v9907;

    // 0x141504ce0: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9081;

    // 0x141504ce4: xor rcx, rdx
    rcx = v10340;

    // 0x141504ceb: mov rax, rcx
    rax = v10351;

    // 0x141504cf2: mov rsi, rcx
    rsi = v10351;

    // 0x141504cf5: mov r9, rcx
    r9 = v10351;

    // 0x141504d0a: xor rsi, r9
    rsi = v10366;

    // 0x141504d2b: mov r12, qword ptr [rbp - 0x28]
    r12 = v7956;

    // 0x141504d2f: mov r8, r12
    r8 = v10434;

    // 0x141504d32: xor r8, rdi
    r8 = t171;

    // 0x141504d35: imul r8, rdi
    r8 = t172;

    // 0x141504d39: mov rdx, r8
    rdx = v10445;

    // 0x141504d3c: shr rdx, 0x3c
    rdx = t173;

    // 0x141504d47: mov rsi, r8
    rsi = v10445;

    // 0x141504d4c: shr rsi, cl
    rsi = t174;

    // 0x141504d4f: mov ecx, edx
    rcx = t175;

    // 0x141504d51: shr rsi, cl
    rsi = t176;

    // 0x141504d54: xor rsi, r8
    rsi = t177;

    // 0x141504d61: mov rbx, r12
    rbx = v10434;

    // 0x141504d64: xor rbx, r10
    rbx = t178;

    // 0x141504d67: imul rbx, r10
    rbx = t179;

    // 0x141504d6b: mov rdx, rbx
    rdx = v10514;

    // 0x141504d6e: shr rdx, 0x3c
    rdx = t180;

    // 0x141504d72: mov r8, rbx
    r8 = v10514;

    // 0x141504d77: shr r8, cl
    r8 = t181;

    // 0x141504d7a: mov ecx, edx
    rcx = t182;

    // 0x141504d7c: shr r8, cl
    r8 = t183;

    // 0x141504d7f: imul rsi, rdi
    rsi = t184;

    // 0x141504d83: xor r8, rbx
    r8 = t185;

    // 0x141504d86: imul r8, r10
    r8 = t186;

    // 0x141504d8a: xor rsi, r8
    rsi = t187;

    // 0x141504d97: mov r10, r12
    r10 = v10434;

    // 0x141504d9a: xor r10, rdi
    r10 = t188;

    // 0x141504d9d: imul r10, rdi
    r10 = t189;

    // 0x141504da1: mov rdx, r10
    rdx = v10581;

    // 0x141504da4: shr rdx, 0x3c
    rdx = t190;

    // 0x141504da8: mov rbx, r10
    rbx = v10581;

    // 0x141504dad: shr rbx, cl
    rbx = t191;

    // 0x141504db0: mov ecx, edx
    rcx = t192;

    // 0x141504db2: shr rbx, cl
    rbx = t193;

    // 0x141504dbf: xor rcx, rsi
    rcx = t194;

    // 0x141504dc2: xor rbx, r10
    rbx = t195;

    // 0x141504dc5: imul rbx, rdi
    rbx = t196;

    // 0x141504dc9: xor rbx, r8
    rbx = t197;

    // 0x141504dd6: xor rdx, rbx
    rdx = t198;

    // 0x141504dea: mov r13, r15
    r13 = v9903;

    // 0x141504e12: add rsi, r10
    rsi = v10680;

    // 0x141504e15: imul rsi, qword ptr [rbp - 0x18]
    rsi = v10682;

    // 0x141504e2d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7997;

    // 0x141504e33: mov r9, qword ptr [rbp - 0x20]
    r9 = v9459;

    // 0x141504e3a: sub r10, r14
    r10 = v10705;

    // 0x141504e52: imul rbx, rsi
    rbx = v10759;

    // 0x141504e56: mov r14, rbx
    r14 = v10780;

    // 0x141504e59: or rdx, rcx
    rdx = t199;

    // 0x141504e5c: sete r15b
    r15 = t200;

    // 0x141504e6a: mov rbx, r12
    rbx = v10434;

    // 0x141504e6d: mov rdx, r12
    rdx = v10434;

    // 0x141504e70: xor rdx, rsi
    rdx = t201;

    // 0x141504e73: imul rdx, rsi
    rdx = t202;

    // 0x141504e77: mov rdi, rdx
    rdi = v10808;

    // 0x141504e7a: shr rdi, 0x3c
    rdi = t203;

    // 0x141504e7e: mov r12, rdx
    r12 = v10808;

    // 0x141504e83: shr r12, cl
    r12 = t204;

    // 0x141504e86: mov ecx, edi
    rcx = t205;

    // 0x141504e88: shr r12, cl
    r12 = t206;

    // 0x141504e95: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10299;

    // 0x141504e9d: and r15b, r9b
    r15 = t207;

    // 0x141504ea0: xor r12, rdx
    r12 = t208;

    // 0x141504ea3: imul r12, rsi
    r12 = t209;

    // 0x141504ea7: xor r12, r8
    r12 = t210;

    // 0x141504eb9: sete dl
    rdx = t211;

    // 0x141504ebc: mov rsi, rdx
    rsi = v10899;

    // 0x141504ec9: mov r11, rbx
    r11 = v10797;

    // 0x141504ecc: xor r11, rdi
    r11 = t212;

    // 0x141504ecf: imul r11, rdi
    r11 = t213;

    // 0x141504ed3: mov rdx, r11
    rdx = v10914;

    // 0x141504ed6: shr rdx, 0x3c
    rdx = t214;

    // 0x141504eda: mov r9, r11
    r9 = v10914;

    // 0x141504edf: shr r9, cl
    r9 = t215;

    // 0x141504ee2: mov ecx, edx
    rcx = t216;

    // 0x141504ee4: shr r9, cl
    r9 = t217;

    // 0x141504ee7: movzx eax, r15b
    rax = t218;

    // 0x141504eeb: and esi, eax
    rsi = t219;

    // 0x141504ef1: xor r9, r11
    r9 = t220;

    // 0x141504ef4: imul r9, rdi
    r9 = t221;

    // 0x141504ef8: xor r9, r8
    r9 = t222;

    // 0x141504eff: lea rax, [r10 + r9]
    rax = t223;

    // 0x141504f0a: sub rax, r14
    rax = t224;

    // 0x141504f17: add r12, rax
    r12 = t225;

    // 0x141504f1a: imul r12, rsi
    r12 = t226;

    // 0x141504f1e: lea rcx, [r14 + r12]
    rcx = t227;

    // 0x141504f26: mov rax, r10
    rax = v10749;

    // 0x141504f29: sub rax, rcx
    rax = t228;

    // 0x141504f36: add rbx, rax
    rbx = t229;

    // 0x141504f52: mov r11, r14
    r11 = v11070;

    // 0x141504f5c: mov rdx, r11
    rdx = v11085;

    // 0x141504f63: mov r9, qword ptr [rbp - 0x30]
    r9 = v7997;

    // 0x141504f6e: mov r15, r11
    r15 = v11085;

    // 0x141504f8c: mov rdx, r14
    rdx = v11070;

    // 0x141504f96: mov r8, rdx
    r8 = v11159;

    // 0x141504f9d: mov r11, rdx
    r11 = v11159;

    // 0x141504fcc: mov rdx, r14
    rdx = v11070;

    // 0x141504fd6: mov rsi, rdx
    rsi = v11230;

    // 0x141504fdd: mov r11, rdx
    r11 = v11230;

    // 0x141505004: mov rsi, qword ptr [rbp - 0x58]
    rsi = v10061;

    // 0x141505012: imul rbx, rdx
    rbx = v11060;

    // 0x14150502a: mov r8, r14
    r8 = v11070;

    // 0x141505034: mov rdx, r8
    rdx = v11345;

    // 0x14150503b: mov r11, r8
    r11 = v11345;

    // 0x141505045: shr r11, cl
    r11 = v11362;

    // 0x141505064: mov r11, rdx
    r11 = v11413;

    // 0x141505078: mov rdx, r14
    rdx = v11426;

    // 0x14150507f: mov r8, r14
    r8 = v11426;

    // 0x1415050ab: sub r8, r12
    r8 = t230;

    // 0x1415050ae: sub r8, rbx
    r8 = t231;

    // 0x1415050bb: add rax, r8
    rax = t232;

    // 0x1415050be: add r13, qword ptr [rbp - 0x98]
    r13 = v7943;

    // 0x1415050c5: add r13, qword ptr [rbp - 8]
    r13 = t233;

    // 0x1415050c9: add r13, qword ptr [rbp - 0x50]
    r13 = v11547;

    // 0x1415050cd: add r13, qword ptr [rbp - 0x48]
    r13 = t234;

    // 0x1415050d1: add r13, rbx
    r13 = t235;

    // 0x1415050de: add rcx, r13
    rcx = t236;

    // 0x1415050e5: add rcx, rax
    rcx = v11581;

    // 0x1415050f9: mov rax, qword ptr [rbp - 0x28]
    rax = v7956;

    // 0x1415050fd: sub rax, rdx
    rax = t237;

    // 0x14150510a: add rcx, rax
    rcx = t238;

    // 0x141505131: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10322;

    // 0x141505135: imul rax, rsi
    rax = v11660;

    // 0x141505146: add r8, qword ptr [rbp - 0x60]
    r8 = t239;

    // 0x14150515c: mov r14, qword ptr [rbp - 0x70]
    r14 = v10767;

    // 0x141505160: mov r13, r14
    r13 = v11698;

    // 0x141505163: mov rax, rsi
    rax = v11662;

    // 0x141505169: mov r12, qword ptr [rbp - 0x68]
    r12 = v10953;

    // 0x14150516d: or r13, r12
    r13 = t240;

    // 0x141505170: imul r8, r12
    r8 = t241;

    // 0x141505178: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v9903;

    // 0x14150517f: mov r9, rsi
    r9 = v11735;

    // 0x14150519e: add r8, r11
    r8 = v11749;

    // 0x1415051a1: imul r8, rax
    r8 = v11751;

    // 0x1415051a9: mov r10, rax
    r10 = v11702;

    // 0x1415051bc: mov r8, qword ptr [rbp - 0x38]
    r8 = v10386;

    // 0x1415051c8: sub r11, rax
    r11 = v11776;

    // 0x1415051d8: imul rax, r14
    rax = v11821;

    // 0x1415051e0: mov r15, r14
    r15 = v11698;

    // 0x1415051e6: mov rax, rbx
    rax = v11739;

    // 0x1415051ec: imul rax, r12
    rax = t242;

    // 0x1415051f4: mov r14, r12
    r14 = v11711;

    // 0x1415051f7: or r14, r15
    r14 = t243;

    // 0x1415051fa: mov rax, rsi
    rax = v11735;

    // 0x1415051fd: or rax, r10
    rax = v11774;

    // 0x141505200: imul rax, rcx
    rax = v11633;

    // 0x141505204: mov r15, rdx
    r15 = v11614;

    // 0x141505207: add r15, rax
    r15 = t244;

    // 0x14150520a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7995;

    // 0x14150520e: sub rsi, r15
    rsi = t245;

    // 0x141505211: add rdi, rsi
    rdi = t246;

    // 0x141505218: mov r10, r8
    r10 = v11794;

    // 0x141505225: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7997;

    // 0x14150522c: sub rbx, r15
    rbx = t247;

    // 0x14150522f: mov r8, r15
    r8 = v11903;

    // 0x141505232: sub rbx, rdi
    rbx = v11946;

    // 0x14150523f: add r15, rbx
    r15 = t248;

    // 0x14150524f: add rbx, rsi
    rbx = t249;

    // 0x141505252: imul r15, r14
    r15 = t250;

    // 0x141505256: sub rbx, rdi
    rbx = v11983;

    // 0x141505259: sub rbx, r15
    rbx = t251;

    // 0x141505266: add rsi, rbx
    rsi = t252;

    // 0x141505269: add rax, rdi
    rax = v11897;

    // 0x14150526c: sub rcx, rax
    rcx = t253;

    // 0x14150526f: add rdi, r8
    rdi = v11954;

    // 0x141505272: sub rcx, r15
    rcx = t254;

    // 0x141505275: add rdi, r15
    rdi = t255;

    // 0x141505278: mov rbx, qword ptr [rbp - 0x20]
    rbx = v11301;

    // 0x14150527c: imul rsi, rbx
    rsi = v12013;

    // 0x141505280: sub rcx, rsi
    rcx = t256;

    // 0x141505283: add rdi, rsi
    rdi = t257;

    // 0x141505290: add rax, rdi
    rax = t258;

    // 0x141505293: mov r8, qword ptr [rbp - 0x10]
    r8 = v11461;

    // 0x14150529b: add rax, rcx
    rax = v12085;

    // 0x14150529e: mov r12, qword ptr [rbp - 0xd0]
    r12 = v7468;

    // 0x1415052a5: mov rcx, qword ptr [rbp - 8]
    rcx = v11593;

    // 0x1415052bc: mov r15, rdx
    r15 = v11937;

    // 0x1415052c2: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v7969;

    // 0x1415052c9: sub rdx, rax
    rdx = t259;

    // 0x1415052d6: add rcx, rdx
    rcx = t260;

    // 0x1415052d9: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v9167;

    // 0x1415052e0: or rdx, qword ptr [rbp - 0xd8]
    rdx = v12164;

    // 0x1415052e7: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v9275;

    // 0x1415052f1: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v9381;

    // 0x1415052fb: or rdi, r14
    rdi = t261;

    // 0x1415052fe: imul rdi, rcx
    rdi = t262;

    // 0x141505312: sub rdx, rdi
    rdx = t263;

    // 0x14150531f: add rsi, rdx
    rsi = t264;

    // 0x141505322: sub rcx, rdi
    rcx = t265;

    // 0x141505325: add rdi, rax
    rdi = t266;

    // 0x141505328: imul rsi, rbx
    rsi = v12229;

    // 0x14150532c: sub rcx, rsi
    rcx = t267;

    // 0x14150532f: add rdi, rsi
    rdi = t268;

    // 0x14150533c: add rax, rdi
    rax = t269;

    // 0x141505343: add rax, rcx
    rax = v12275;

    // 0x141505358: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7982;

    // 0x141505360: mov rdx, r10
    rdx = v11933;

    // 0x141505363: or r13, r10
    r13 = v11713;

    // 0x141505366: mov rdi, r13
    rdi = v12323;

    // 0x141505369: imul rdi, rcx
    rdi = t270;

    // 0x141505377: imul r10, rdi
    r10 = t271;

    // 0x14150537b: add r10, rax
    r10 = t272;

    // 0x14150537e: mov r8, qword ptr [rbp - 0xe0]
    r8 = v8157;

    // 0x141505385: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v9642;

    // 0x14150538c: sub rbx, r8
    rbx = t273;

    // 0x141505393: add r8, rbx
    r8 = v12350;

    // 0x1415053a3: sub rax, r8
    rax = t274;

    // 0x1415053b0: add rcx, rax
    rcx = t275;

    // 0x1415053c0: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7995;

    // 0x1415053c4: add r9, rdx
    r9 = v12410;

    // 0x1415053c7: sub rdx, r8
    rdx = t276;

    // 0x1415053ca: add rdx, rax
    rdx = t277;

    // 0x1415053cd: imul rcx, r14
    rcx = t278;

    // 0x1415053d1: sub rdx, rcx
    rdx = t279;

    // 0x1415053de: add rsi, rdx
    rsi = t280;

    // 0x1415053e1: add r8, rcx
    r8 = t281;

    // 0x1415053e4: add rcx, rbx
    rcx = v12436;

    // 0x1415053e7: sub r11, qword ptr [rbp - 0x28]
    r11 = t282;

    // 0x1415053f5: add r15, r11
    r15 = t283;

    // 0x1415053f8: mov rax, qword ptr [rbp - 0x20]
    rax = v11301;

    // 0x1415053fc: imul r15, rax
    r15 = v12484;

    // 0x141505400: sub r11, r15
    r11 = t284;

    // 0x14150540d: add rdx, r11
    rdx = t285;

    // 0x141505410: or r14, rax
    r14 = t286;

    // 0x141505413: mov rbx, qword ptr [rbp - 0x10]
    rbx = v11461;

    // 0x141505417: or r14, rbx
    r14 = v12516;

    // 0x14150541a: imul rsi, rax
    rsi = v12450;

    // 0x14150541e: add rcx, rsi
    rcx = t287;

    // 0x141505421: neg rcx
    rcx = t288;

    // 0x14150542c: or rbx, rax
    rbx = v12492;

    // 0x141505448: imul rdi, r11
    rdi = t289;

    // 0x14150544c: add rdi, rax
    rdi = t290;

    // 0x14150544f: imul rdi, rbx
    rdi = v12579;

    // 0x141505453: add rdi, r10
    rdi = t291;

    // 0x14150545b: or rbx, r13
    rbx = t292;

    // 0x141505468: imul rax, rbx
    rax = t293;

    // 0x141505476: add rdi, rax
    rdi = t294;

    // 0x141505493: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v8144;

    // 0x14150549a: sub rax, rdi
    rax = t295;

    // 0x14150549d: mov r11, qword ptr [rbp - 0x18]
    r11 = v10322;

    // 0x1415054a1: imul rax, r11
    rax = v12652;

    // 0x1415054a5: mov r10, qword ptr [rbp - 0x78]
    r10 = v9918;

    // 0x1415054a9: sub r10, rdi
    r10 = t296;

    // 0x1415054ac: sub r10, rax
    r10 = t297;

    // 0x1415054b4: add r10, rax
    r10 = v12662;

    // 0x1415054b7: add rdi, r10
    rdi = t298;

    // 0x1415054ba: neg r10
    r10 = t299;

    // 0x1415054bd: imul r10, r14
    r10 = t300;

    // 0x1415054c1: add r10, rdi
    r10 = t301;

    // 0x1415054cc: add r8, rsi
    r8 = t302;

    // 0x1415054cf: add rcx, r8
    rcx = v12735;

    // 0x1415054e4: imul rax, r11
    rax = v12762;

    // 0x1415054e8: add rax, qword ptr [rbp - 0x98]
    rax = t303;

    // 0x1415054f9: add rcx, rax
    rcx = t304;

    // 0x1415054fc: add rcx, qword ptr [rbp - 0x60]
    rcx = t305;

    // 0x14150550c: add r9, qword ptr [rbp - 0x50]
    r9 = v12805;

    // 0x141505514: add r9, qword ptr [rbp - 0x28]
    r9 = t306;

    // 0x141505518: add r9, r15
    r9 = t307;

    // 0x14150551b: add r9, rdx
    r9 = v12837;

    // 0x141505528: add rax, r9
    rax = t308;

    // 0x14150552b: add rax, qword ptr [rbp - 8]
    rax = t309;

    // 0x141505536: pop rbp
    rbp = v7916;

    // 0x140399c18: mov rsp, r12
    rsp = v12107;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12099;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12287;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12591;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v7295;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12633;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12716;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12743;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14027be40: sub rdx, rcx
    rdx = t310;

    // 0x14027be62: mov r9, r8
    r9 = v12903;

    // 0x14027be65: shr r9, 3
    r9 = t311;

    // 0x14027be8a: shr r9, 2
    r9 = t312;

    // 0x14038d0ae: pop rax
    rax = v13051;

    // 0x14038d0c9: pop rax
    rax = v13282;

    // 0x14038d18b: pop rbx
    rbx = v12947;

    // 0x14038d18c: pop rax
    rax = v13329;

    // 0x14103069f: mov rax, qword ptr [r12]
    rax = v13678;

    // 0x1400b4228: mov rbp, rsp
    rbp = v13784;

    // 0x1400b4232: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v13391;

    // 0x1400b423e: mov rcx, qword ptr [r12 + 0x198]
    rcx = v13730;

    // 0x1400b424d: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v13745;

    // 0x1400b4270: mov rsi, rdx
    rsi = v13806;

    // 0x1400b4298: mov r11, rcx
    r11 = v13895;

    // 0x1400b429b: mov r8, rcx
    r8 = v13895;

    // 0x1400b42a5: mov rax, r11
    rax = v13915;

    // 0x1400b42b7: mov rdi, r11
    rdi = v13915;

    // 0x1400b42dc: mov r14, r8
    r14 = v13906;

    // 0x1400b42df: mov rbx, r8
    rbx = v13906;

    // 0x1400b42e9: mov rax, r14
    rax = v13988;

    // 0x1400b42f0: mov r8, r14
    r8 = v13988;

    // 0x1400b4319: mov r11, rbx
    r11 = v13979;

    // 0x1400b431c: mov r14, rbx
    r14 = v13979;

    // 0x1400b432d: mov rax, r11
    rax = v14074;

    // 0x1400b4334: mov rbx, r11
    rbx = v14074;

    // 0x1400b435d: mov rdi, r8
    rdi = v14039;

    // 0x1400b439e: mov rax, r14
    rax = v14199;

    // 0x1400b43a5: mov r15, r14
    r15 = v14199;

    // 0x1400b43d7: mov r10, rax
    r10 = v14264;

    // 0x1400b43de: add r9, r8
    r9 = v14166;

    // 0x1400b43e1: mov r11, qword ptr [rbp - 0x20]
    r11 = v13851;

    // 0x1400b43f3: mov rdi, r13
    rdi = v13832;

    // 0x1400b4414: mov rax, qword ptr [r12 + 8]
    rax = v13033;

    // 0x1400b444b: mov rbx, rcx
    rbx = v14413;

    // 0x1400b445f: mov rcx, qword ptr [rbp - 0x70]
    rcx = v13806;

    // 0x1400b449a: imul rax, rbx
    rax = v14459;

    // 0x1400b449e: mov rcx, r8
    rcx = v14166;

    // 0x1400b44a8: add rdx, rcx
    rdx = v14500;

    // 0x1400b44ab: mov rcx, qword ptr [r12]
    rcx = v13711;

    // 0x1400b44b6: mov rcx, qword ptr [r12 + 0x30]
    rcx = v12903;

    // 0x1400b44c2: mov rcx, qword ptr [r12 + 0x48]
    rcx = v12907;

    // 0x1400b44ce: mov rcx, qword ptr [r12 + 0x88]
    rcx = v12917;

    // 0x1400b44da: mov r10, qword ptr [r12 + 0xa8]
    r10 = v13316;

    // 0x1400b44e2: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v13010;

    // 0x1400b44f1: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v13407;

    // 0x1400b44fd: mov rcx, qword ptr [r12 + 0x150]
    rcx = v13404;

    // 0x1400b4509: mov rcx, qword ptr [r12 + 0x170]
    rcx = v12975;

    // 0x1400b4518: mov rcx, qword ptr [r9 + r14]
    rcx = v10784;

    // 0x1400b456d: mov r14, rdx
    r14 = v14651;

    // 0x1400b4570: xor r14, r12
    r14 = v14726;

    // 0x1400b4577: mov rax, r14
    rax = v14737;

    // 0x1400b4588: mov rbx, r14
    rbx = v14737;

    // 0x1400b45a2: mov r11, rdx
    r11 = v14651;

    // 0x1400b45a5: mov rax, rdx
    rax = v14651;

    // 0x1400b45a8: xor rax, r13
    rax = v14794;

    // 0x1400b45af: mov rdx, rax
    rdx = v14807;

    // 0x1400b45b6: mov r15, rax
    r15 = v14807;

    // 0x1400b45db: mov r12, r11
    r12 = v14796;

    // 0x1400b45e2: xor r12, rdx
    r12 = v14862;

    // 0x1400b45e9: mov rax, r12
    rax = v14884;

    // 0x1400b45f0: mov r13, r12
    r13 = v14884;

    // 0x1400b45fe: shr r13, cl
    r13 = v14905;

    // 0x1400b4627: or rcx, rax
    rcx = v14923;

    // 0x1400b4637: mov r12, r11
    r12 = v14796;

    // 0x1400b463a: xor r12, rdx
    r12 = v14973;

    // 0x1400b4641: mov rax, r12
    rax = v14984;

    // 0x1400b4648: mov r13, r12
    r13 = v14984;

    // 0x1400b4676: mov rsi, rax
    rsi = v15049;

    // 0x1400b467d: mov rcx, r10
    rcx = v14572;

    // 0x1400b469e: imul r9, rsi
    r9 = v14707;

    // 0x1400b46ce: add r9, r8
    r9 = v14166;

    // 0x1400b46d1: imul rax, qword ptr [rbp - 0x10]
    rax = v15103;

    // 0x1400b471f: mov r12, qword ptr [rbp - 0x20]
    r12 = v13851;

    // 0x1400b4727: add r13, rdx
    r13 = v15248;

    // 0x1400b473d: mov rdx, rcx
    rdx = v15272;

    // 0x1400b4740: mov r10, rcx
    r10 = v15272;

    // 0x1400b474a: mov rsi, rdx
    rsi = v15292;

    // 0x1400b475c: mov rdi, rdx
    rdi = v15292;

    // 0x1400b4771: mov r8, rdi
    r8 = v15349;

    // 0x1400b477e: mov rax, r10
    rax = v15283;

    // 0x1400b4781: mov r14, r10
    r14 = v15283;

    // 0x1400b478b: mov rsi, rax
    rsi = v15368;

    // 0x1400b4792: mov r10, rax
    r10 = v15368;

    // 0x1400b47ad: mov rdi, r14
    rdi = v15359;

    // 0x1400b47b7: mov rsi, rdi
    rsi = v15419;

    // 0x1400b47be: mov rax, rdi
    rax = v15419;

    // 0x1400b47e4: mov rdi, r14
    rdi = v15359;

    // 0x1400b47f5: mov rsi, rdi
    rsi = v15496;

    // 0x1400b47fc: mov rbx, rdi
    rbx = v15496;

    // 0x1400b4862: mov rdi, r14
    rdi = v15359;

    // 0x1400b486c: mov rsi, rdi
    rsi = v15635;

    // 0x1400b4873: mov rbx, rdi
    rbx = v15635;

    // 0x1400b48bd: mov r8, qword ptr [rbp - 0x40]
    r8 = v14587;

    // 0x1400b48c1: mov rdi, r8
    rdi = v15730;

    // 0x1400b48cb: mov rsi, rdi
    rsi = v15741;

    // 0x1400b48d2: mov rax, rdi
    rax = v15741;

    // 0x1400b48dd: shr rax, cl
    rax = v15758;

    // 0x1400b48f1: mov rdi, r8
    rdi = v15730;

    // 0x1400b48fb: mov rsi, rdi
    rsi = v15796;

    // 0x1400b4902: mov r10, rdi
    r10 = v15796;

    // 0x1400b4931: mov rdx, r8
    rdx = v15730;

    // 0x1400b493b: mov rsi, rdx
    rsi = v15867;

    // 0x1400b4942: mov rbx, rdx
    rbx = v15867;

    // 0x1400b497d: mov rdx, r8
    rdx = v15730;

    // 0x1400b4987: mov rsi, rdx
    rsi = v15958;

    // 0x1400b498e: mov rdi, rdx
    rdi = v15958;

    // 0x1400b49a0: mov rcx, qword ptr [rbp - 0x28]
    rcx = v15164;

    // 0x1400b49c4: mov rdi, rcx
    rdi = v16043;

    // 0x1400b49d1: mov rdx, r8
    rdx = v15730;

    // 0x1400b49db: mov rsi, rdx
    rsi = v16058;

    // 0x1400b49e2: mov r8, rdx
    r8 = v16058;

    // 0x1400b4a0a: mov rax, r8
    rax = v16120;

    // 0x1400b4a0d: sub rax, r12
    rax = v16138;

    // 0x1400b4a2b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v14796;

    // 0x1400b4a2f: xor rdx, rax
    rdx = v16162;

    // 0x1400b4a36: mov rsi, rdx
    rsi = v16173;

    // 0x1400b4a3d: mov rdi, rdx
    rdi = v16173;

    // 0x1400b4a4b: add r13, r12
    r13 = v15927;

    // 0x1400b4a5f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v15049;

    // 0x1400b4a63: mov rax, qword ptr [rbp - 0x10]
    rax = v14413;

    // 0x1400b4a7a: sub r12, r13
    r12 = v16272;

    // 0x1400b4a84: imul r12, rax
    r12 = v16274;

    // 0x1400b4a88: mov rax, rdi
    rax = v16225;

    // 0x1400b4a8b: sub rax, r13
    rax = v16299;

    // 0x1400b4a9e: imul r11, rcx
    r11 = v16319;

    // 0x1400b4aad: add rax, r13
    rax = v16206;

    // 0x1400b4aba: sub r10, rax
    r10 = v16352;

    // 0x1400b4ac7: mov r15, qword ptr [rbp - 0x48]
    r15 = v14559;

    // 0x1400b4acb: mov rdx, r15
    rdx = v16364;

    // 0x1400b4ace: xor rdx, rax
    rdx = t313;

    // 0x1400b4ad1: imul rdx, rax
    rdx = t314;

    // 0x1400b4ad5: mov rsi, rdx
    rsi = v16375;

    // 0x1400b4ad8: shr rsi, 0x3c
    rsi = t315;

    // 0x1400b4adc: mov r14, rdx
    r14 = v16375;

    // 0x1400b4ae6: shr r14, cl
    r14 = t316;

    // 0x1400b4ae9: mov ecx, esi
    rcx = t317;

    // 0x1400b4aeb: shr r14, cl
    r14 = t318;

    // 0x1400b4aee: xor r14, rdx
    r14 = t319;

    // 0x1400b4afb: mov rdi, r15
    rdi = v16364;

    // 0x1400b4afe: xor rdi, rdx
    rdi = t320;

    // 0x1400b4b01: imul rdi, rdx
    rdi = t321;

    // 0x1400b4b05: mov rsi, rdi
    rsi = v16429;

    // 0x1400b4b08: shr rsi, 0x3c
    rsi = t322;

    // 0x1400b4b0c: mov rbx, rdi
    rbx = v16429;

    // 0x1400b4b12: shr rbx, cl
    rbx = t323;

    // 0x1400b4b15: mov ecx, esi
    rcx = t324;

    // 0x1400b4b17: shr rbx, cl
    rbx = t325;

    // 0x1400b4b1a: imul r14, rax
    r14 = t326;

    // 0x1400b4b1e: xor rbx, rdi
    rbx = t327;

    // 0x1400b4b21: imul rbx, rdx
    rbx = t328;

    // 0x1400b4b25: xor r14, rbx
    r14 = t329;

    // 0x1400b4b32: mov rdx, r15
    rdx = v16364;

    // 0x1400b4b35: xor rdx, rax
    rdx = t330;

    // 0x1400b4b38: imul rdx, rax
    rdx = t331;

    // 0x1400b4b3c: mov rsi, rdx
    rsi = v16496;

    // 0x1400b4b3f: shr rsi, 0x3c
    rsi = t332;

    // 0x1400b4b43: mov rdi, rdx
    rdi = v16496;

    // 0x1400b4b49: shr rdi, cl
    rdi = t333;

    // 0x1400b4b4c: mov ecx, esi
    rcx = t334;

    // 0x1400b4b4e: shr rdi, cl
    rdi = t335;

    // 0x1400b4b5b: xor rcx, r14
    rcx = t336;

    // 0x1400b4b5e: xor rdi, rdx
    rdi = t337;

    // 0x1400b4b61: imul rdi, rax
    rdi = t338;

    // 0x1400b4b65: xor rdi, rbx
    rdi = t339;

    // 0x1400b4b72: xor rax, rdi
    rax = t340;

    // 0x1400b4b75: mov r8, qword ptr [rbp - 0x20]
    r8 = v13851;

    // 0x1400b4b8a: or rax, rcx
    rax = t341;

    // 0x1400b4b8d: sete al
    rax = t342;

    // 0x1400b4b9a: mov rdi, r15
    rdi = v16364;

    // 0x1400b4b9d: xor rdi, rdx
    rdi = t343;

    // 0x1400b4ba0: imul rdi, rdx
    rdi = t344;

    // 0x1400b4ba4: mov rsi, rdi
    rsi = v16614;

    // 0x1400b4ba7: shr rsi, 0x3c
    rsi = t345;

    // 0x1400b4bab: mov r14, rdi
    r14 = v16614;

    // 0x1400b4bb1: shr r14, cl
    r14 = t346;

    // 0x1400b4bb4: mov ecx, esi
    rcx = t347;

    // 0x1400b4bb6: shr r14, cl
    r14 = t348;

    // 0x1400b4bb9: xor r14, rdi
    r14 = t349;

    // 0x1400b4bbc: imul r14, rdx
    r14 = t350;

    // 0x1400b4bc0: and al, r8b
    rax = t351;

    // 0x1400b4bc3: mov rdx, r8
    rdx = v16566;

    // 0x1400b4bc6: xor r14, rbx
    r14 = t352;

    // 0x1400b4bdb: sete cl
    rcx = t353;

    // 0x1400b4be3: mov r14, rcx
    r14 = v16691;

    // 0x1400b4bf0: xor r15, rax
    r15 = t354;

    // 0x1400b4bf3: imul r15, rax
    r15 = t355;

    // 0x1400b4bf7: mov rsi, r15
    rsi = v16709;

    // 0x1400b4bfa: shr rsi, 0x3c
    rsi = t356;

    // 0x1400b4bfe: mov rdi, r15
    rdi = v16709;

    // 0x1400b4c04: shr rdi, cl
    rdi = t357;

    // 0x1400b4c07: mov ecx, esi
    rcx = t358;

    // 0x1400b4c09: shr rdi, cl
    rdi = t359;

    // 0x1400b4c0c: xor rdi, r15
    rdi = t360;

    // 0x1400b4c0f: imul rdi, rax
    rdi = t361;

    // 0x1400b4c13: xor rdi, rbx
    rdi = t362;

    // 0x1400b4c1a: mov rax, rdi
    rax = v16754;

    // 0x1400b4c1d: sub rax, r13
    rax = v16772;

    // 0x1400b4c20: sub rax, r12
    rax = t363;

    // 0x1400b4c23: sub rax, r11
    rax = t364;

    // 0x1400b4c26: sub rax, r10
    rax = v16790;

    // 0x1400b4c33: add rbx, rax
    rbx = t365;

    // 0x1400b4c36: mov r8, qword ptr [rbp - 0x30]
    r8 = v14264;

    // 0x1400b4c47: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v13979;

    // 0x1400b4c55: mov rsi, rcx
    rsi = v16836;

    // 0x1400b4c5c: mov rdx, rcx
    rdx = v16836;

    // 0x1400b4c5f: mov rdi, rcx
    rdi = v16836;

    // 0x1400b4c7b: sub rdx, r13
    rdx = v16882;

    // 0x1400b4c8c: sub rdx, r10
    rdx = v16905;

    // 0x1400b4c8f: sub rdx, rbx
    rdx = v16928;

    // 0x1400b4c9f: add r13, qword ptr [rbp - 0x98]
    r13 = v14520;

    // 0x1400b4ca6: add r13, qword ptr [rbp - 0xa8]
    r13 = v16954;

    // 0x1400b4cad: add r13, r10
    r13 = v16962;

    // 0x1400b4cb0: add r13, rbx
    r13 = v16970;

    // 0x1400b4cc4: add rcx, rax
    rcx = v16988;

    // 0x1400b4ccb: mov r15, qword ptr [rbp - 0x58]
    r15 = v14304;

    // 0x1400b4cda: or rax, qword ptr [rbp - 0x50]
    rax = v14383;

    // 0x1400b4cde: or r14, qword ptr [rbp - 0x10]
    r14 = v16577;

    // 0x1400b4ce6: or rax, r14
    rax = v17041;

    // 0x1400b4ce9: or rax, qword ptr [rbp - 0x18]
    rax = v16247;

    // 0x1400b4cf5: mov rdx, qword ptr [rbp - 0x88]
    rdx = v14626;

    // 0x1400b4cff: imul rax, qword ptr [rbp - 0xd0]
    rax = v14347;

    // 0x1400b4d25: mov r14, r8
    r14 = v16818;

    // 0x1400b4d2c: add rdi, rdx
    rdi = v17128;

    // 0x1400b4d33: mov rax, qword ptr [rbp - 0x60]
    rax = v14600;

    // 0x1400b4d37: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v14533;

    // 0x1400b4d3e: sub rax, rdx
    rax = t366;

    // 0x1400b4d45: add rax, rdx
    rax = v17163;

    // 0x1400b4d5a: mov rdi, r8
    rdi = v17196;

    // 0x1400b4d64: mov rsi, rdi
    rsi = v17209;

    // 0x1400b4d6b: mov rax, rdi
    rax = v17209;

    // 0x1400b4d8e: mov rdi, r8
    rdi = v17196;

    // 0x1400b4d98: mov rsi, rdi
    rsi = v17266;

    // 0x1400b4d9f: mov r11, rdi
    r11 = v17266;

    // 0x1400b4dce: mov rdx, r8
    rdx = v17196;

    // 0x1400b4dd8: mov rsi, rdx
    rsi = v17337;

    // 0x1400b4ddf: mov rbx, rdx
    rbx = v17337;

    // 0x1400b4e0e: mov r10, qword ptr [rbp - 0x100]
    r10 = v14546;

    // 0x1400b4e15: mov r13d, r10d
    r13 = t367;

    // 0x1400b4e18: sub r13d, r12d
    r13 = t368;

    // 0x1400b4e1b: add r13d, 0x174f7b65
    r13 = t369;

    // 0x1400b4e3b: mov rsi, r8
    rsi = v17454;

    // 0x1400b4e42: mov rdi, r8
    rdi = v17454;

    // 0x1400b4e87: mov rdi, qword ptr [rbp - 0x68]
    rdi = v14796;

    // 0x1400b4e8b: mov rdx, rdi
    rdx = v17547;

    // 0x1400b4e8e: xor rdx, rax
    rdx = v17545;

    // 0x1400b4e95: mov rsi, rdx
    rsi = v17558;

    // 0x1400b4e9c: mov r12, rdx
    r12 = v17558;

    // 0x1400b4eb7: xor rdi, rdx
    rdi = v17598;

    // 0x1400b4ebe: mov rsi, rdi
    rsi = v17607;

    // 0x1400b4ec5: mov r13, rdi
    r13 = v17607;

    // 0x1400b4ede: mov rdx, r10
    rdx = v17406;

    // 0x1400b4ee1: sub r8, r10
    r8 = t370;

    // 0x1400b4eef: mov rcx, r10
    rcx = v17406;

    // 0x1400b4ef2: sub edx, eax
    rdx = t371;

    // 0x1400b4ef4: add edx, 0x75cdb62a
    rdx = t372;

    // 0x1400b4f12: imul r8, qword ptr [rbp - 0x28]
    r8 = v17657;

    // 0x1400b4f17: add rcx, r8
    rcx = t373;

    // 0x1400b4f1a: sub rdx, rcx
    rdx = t374;

    // 0x1400b4f1d: imul rdx, qword ptr [rbp - 0x18]
    rdx = v17739;

    // 0x1400b4f2f: sub rax, rcx
    rax = t375;

    // 0x1400b4f32: sub rax, rdx
    rax = t376;

    // 0x1400b4f3f: add rsi, rax
    rsi = t377;

    // 0x1400b4f42: add rcx, rdx
    rcx = t378;

    // 0x1400b4f45: add rdx, r8
    rdx = t379;

    // 0x1400b4f48: mov rax, rsi
    rax = v17778;

    // 0x1400b4f50: add rcx, rax
    rcx = v17786;

    // 0x1400b4f53: add rdx, rax
    rdx = v17794;

    // 0x1400b4f56: sub rsi, rax
    rsi = v17778;

    // 0x1400b4f59: neg rdx
    rdx = t380;

    // 0x1400b4f61: add rcx, rdx
    rcx = v17808;

    // 0x1400b4f64: sub rsi, rdx
    rsi = v17824;

    // 0x1400b4f6b: add rsi, rcx
    rsi = v17844;

    // 0x1400b4f77: mov r9, qword ptr [rbp - 0x88]
    r9 = v14626;

    // 0x1400b4f83: mov r8, r9
    r8 = v17885;

    // 0x1400b5012: mov rsi, qword ptr [rbp - 0x128]
    rsi = v14574;

    // 0x1400b5019: sub rbx, rsi
    rbx = t381;

    // 0x1400b501c: add rbx, rax
    rbx = v18158;

    // 0x1400b5029: mov rax, qword ptr [rbp - 0xe0]
    rax = v15359;

    // 0x1400b5030: mov rdx, rax
    rdx = v18176;

    // 0x1400b503a: mov r11, rdx
    r11 = v18187;

    // 0x1400b5041: mov r8, rdx
    r8 = v18187;

    // 0x1400b5058: add rbx, rsi
    rbx = v18156;

    // 0x1400b5065: mov rcx, rax
    rcx = v18176;

    // 0x1400b506f: mov rax, rcx
    rax = v18245;

    // 0x1400b5076: mov r11, rcx
    r11 = v18245;

    // 0x1400b5079: mov r10, rcx
    r10 = v18245;

    // 0x1400b50a5: mov rdx, qword ptr [rbp - 0x40]
    rdx = v14587;

    // 0x1400b50bc: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v15688;

    // 0x1400b50ce: mov r9, qword ptr [rbp - 0xb0]
    r9 = v16091;

    // 0x1400b50d5: or r8, r9
    r8 = v18354;

    // 0x1400b50d8: imul r8, rcx
    r8 = v18330;

    // 0x1400b50df: mov rsi, qword ptr [rbp - 0x90]
    rsi = v14655;

    // 0x1400b5114: imul rdx, qword ptr [rbp - 0x28]
    rdx = v18389;

    // 0x1400b5132: imul rdi, qword ptr [rbp - 0x18]
    rdi = v18441;

    // 0x1400b5155: sub rsi, rcx
    rsi = v18506;

    // 0x1400b516b: add rdx, rcx
    rdx = v18540;

    // 0x1400b517b: mov r13, r14
    r13 = v17136;

    // 0x1400b5182: add rax, r8
    rax = v18558;

    // 0x1400b5185: mov r14, qword ptr [rbp - 0x68]
    r14 = v14796;

    // 0x1400b5189: mov rcx, qword ptr [rbp - 0x130]
    rcx = v14613;

    // 0x1400b5190: sub r14, rcx
    r14 = t382;

    // 0x1400b5197: add r14, rcx
    r14 = v18582;

    // 0x1400b51bf: mov r12, qword ptr [rbp - 0x70]
    r12 = v13806;

    // 0x1400b51ca: mov r8, r12
    r8 = v18634;

    // 0x1400b51d1: mov rdi, rcx
    rdi = v18615;

    // 0x1400b51f7: mov rsi, r12
    rsi = v18634;

    // 0x1400b5209: mov r10, qword ptr [rbp - 0x138]
    r10 = v13674;

    // 0x1400b5210: mov r15, qword ptr [rbp - 0x20]
    r15 = v17000;

    // 0x1400b5217: mov rdi, qword ptr [rbp - 0x30]
    rdi = v17142;

    // 0x1400b521f: mov rdi, qword ptr [rbp - 0x60]
    rdi = v17177;

    // 0x1400b5227: mov rdi, qword ptr [rbp - 0x38]
    rdi = v17864;

    // 0x1400b5277: mov rsi, qword ptr [rbp - 0x98]
    rsi = v14520;

    // 0x1400b5287: mov rdi, qword ptr [rbp - 0x118]
    rdi = v15710;

    // 0x1400b5292: mov r8, qword ptr [rbp - 0x110]
    r8 = v16120;

    // 0x1400b5299: sub r8, rcx
    r8 = v18942;

    // 0x1400b52a9: mov r8, r9
    r8 = v18356;

    // 0x1400b52b0: add rdx, rcx
    rdx = v18938;

    // 0x1400b52b3: mov r9, qword ptr [rbp - 0xf0]
    r9 = v16225;

    // 0x1400b52ba: sub r9, rdx
    r9 = v18976;

    // 0x1400b52ca: sub rax, rdx
    rax = v18912;

    // 0x1400b52d4: mov r9, qword ptr [rbp - 0x18]
    r9 = v16247;

    // 0x1400b52d8: imul rcx, r9
    rcx = v18988;

    // 0x1400b52dc: add rdx, rsi
    rdx = v18910;

    // 0x1400b52f2: mov rbx, qword ptr [rbp - 0x10]
    rbx = v16577;

    // 0x1400b52fa: sub rax, rcx
    rax = v19034;

    // 0x1400b52fd: add rcx, rdx
    rcx = v19026;

    // 0x1400b530d: mov r14, qword ptr [rbp - 0x80]
    r14 = v16698;

    // 0x1400b5315: add rdx, rax
    rdx = v19076;

    // 0x1400b531f: mov rdx, qword ptr [rbp - 0x120]
    rdx = v15569;

    // 0x1400b533a: mov rcx, qword ptr [rbp - 0x48]
    rcx = v16754;

    // 0x1400b533e: sub rcx, rdx
    rcx = t383;

    // 0x1400b5341: sub rcx, rax
    rcx = v19135;

    // 0x1400b5344: mov r11, rcx
    r11 = v19143;

    // 0x1400b5351: add rcx, r11
    rcx = t384;

    // 0x1400b5357: add rdx, rax
    rdx = v19163;

    // 0x1400b536b: add rax, rcx
    rax = v19181;

    // 0x1400b539b: add rcx, rdx
    rcx = v19224;

    // 0x1400b53a2: sub rdx, rcx
    rdx = v19220;

    // 0x1400b53af: add rsi, rdx
    rsi = v19246;

    // 0x1400b53b2: imul rsi, qword ptr [rbp - 0x28]
    rsi = v19248;

    // 0x1400b53ba: imul r9, rdx
    r9 = v19260;

    // 0x1400b53c1: mov r11, r9
    r11 = v19268;

    // 0x1400b53ce: add rdi, rdx
    rdi = v19282;

    // 0x1400b53d5: sub rdx, rdi
    rdx = v19272;

    // 0x1400b53e2: add r8, rdx
    r8 = v19304;

    // 0x1400b53e9: sub rdx, r8
    rdx = v19296;

    // 0x1400b53f6: add r9, rdx
    r9 = v19326;

    // 0x1400b53fd: add rax, r12
    rax = v18634;

    // 0x1400b5400: add rax, rcx
    rax = v19340;

    // 0x1400b5409: add rax, rdi
    rax = v19364;

    // 0x1400b540c: add rax, r8
    rax = v19372;

    // 0x1400b540f: add rax, r9
    rax = v19380;

    // 0x1400b5422: mov r12, r10
    r12 = v18765;

    // 0x1400b542c: pop rbp
    rbp = v12939;

    // 0x1415044c6: mov rbp, rsp
    rbp = v19429;

    // 0x1415044c9: sub rsp, 0xf8
    rsp = 0x7fff001fed38;

    // 0x1415044d0: mov rax, qword ptr [r12]
    rax = v18767;

    // 0x1415044db: mov rax, qword ptr [r12 + 8]
    rax = v18780;

    // 0x1415044e4: mov rax, qword ptr [r12 + 0x30]
    rax = v18793;

    // 0x1415044f0: mov rax, qword ptr [r12 + 0x48]
    rax = v18806;

    // 0x1415044f9: mov r14, qword ptr [r12 + 0xc0]
    r14 = v13391;

    // 0x141504501: mov r10, qword ptr [r12 + 0x198]
    r10 = v19090;

    // 0x141504551: mov rcx, r11
    rcx = v19578;

    // 0x141504564: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v13316;

    // 0x141504577: add rax, rdx
    rax = v19623;

    // 0x14150457a: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v18572;

    // 0x141504589: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v12931;

    // 0x141504598: mov rcx, qword ptr [r12 + 0x170]
    rcx = v18596;

    // 0x1415045bf: mov r9, rsi
    r9 = v19680;

    // 0x1415045c2: xor r9, r8
    r9 = v19682;

    // 0x1415045c9: mov rdx, r9
    rdx = v19693;

    // 0x1415045d3: mov rax, r10
    rax = v19505;

    // 0x1415045e2: mov rdi, r9
    rdi = v19693;

    // 0x141504601: mov r10, rsi
    r10 = v19680;

    // 0x141504604: xor r10, r9
    r10 = v19767;

    // 0x14150460b: mov rdx, r10
    rdx = v19778;

    // 0x141504612: mov r8, r10
    r8 = v19778;

    // 0x141504641: mov r9, rsi
    r9 = v19680;

    // 0x141504644: xor r9, rdi
    r9 = v19838;

    // 0x14150464b: mov rdx, r9
    rdx = v19849;

    // 0x141504652: mov r10, r9
    r10 = v19849;

    // 0x14150468b: mov rax, r14
    rax = v19503;

    // 0x1415046a5: or rcx, rbx
    rcx = v19831;

    // 0x1415046b6: xor rsi, rbx
    rsi = v19967;

    // 0x1415046bd: mov rdx, rsi
    rdx = v19976;

    // 0x1415046c4: mov r15, rsi
    r15 = v19976;

    // 0x1415046f6: imul rcx, rsi
    rcx = v20053;

    // 0x14150470b: add r9, r10
    r9 = v20083;

    // 0x141504718: mov r8, qword ptr [rcx + r9]
    r8 = v14626;

    // 0x141504726: mov r10, r8
    r10 = v20105;

    // 0x141504730: mov rdx, r10
    rdx = v20118;

    // 0x141504737: mov rbx, r10
    rbx = v20118;

    // 0x141504756: mov r10, r8
    r10 = v20105;

    // 0x141504760: mov rdx, r10
    rdx = v20173;

    // 0x141504767: mov r15, r10
    r15 = v20173;

    // 0x141504796: mov r10, r8
    r10 = v20105;

    // 0x1415047a0: mov rdx, r10
    rdx = v20244;

    // 0x1415047a7: mov r15, r10
    r15 = v20244;

    // 0x1415047d6: mov rax, qword ptr [rbp - 0x30]
    rax = v19505;

    // 0x14150480c: mov rdx, r8
    rdx = v20369;

    // 0x141504813: mov r14, r8
    r14 = v20369;

    // 0x141504845: mov r8, rcx
    r8 = v20441;

    // 0x141504856: mov rdx, rax
    rdx = v20306;

    // 0x14150485c: mov r9, qword ptr [rbp - 0x40]
    r9 = v19503;

    // 0x141504884: mov r12, rdi
    r12 = v20492;

    // 0x14150488e: mov rsi, r12
    rsi = v20516;

    // 0x14150489b: mov r14, r12
    r14 = v20516;

    // 0x1415048c6: mov rdx, rdi
    rdx = v20492;

    // 0x1415048c9: mov r12, rdi
    r12 = v20492;

    // 0x1415048d3: mov rsi, r12
    rsi = v20600;

    // 0x1415048da: mov rbx, r12
    rbx = v20600;

    // 0x1415048f0: mov r12, r8
    r12 = v20448;

    // 0x1415048f3: imul r12, qword ptr [rbp - 0x18]
    r12 = v20325;

    // 0x14150491e: mov rax, rdx
    rax = v20589;

    // 0x141504921: mov r8, rdx
    r8 = v20589;

    // 0x14150492f: mov rdx, rax
    rdx = v20712;

    // 0x141504936: mov rsi, rax
    rsi = v20712;

    // 0x141504985: mov rsi, r8
    rsi = v20821;

    // 0x14150498c: mov r9, r8
    r9 = v20821;

    // 0x1415049cf: add r15, qword ptr [rbp - 0x18]
    r15 = v20325;

    // 0x1415049e7: mov r8, qword ptr [rbp - 0x30]
    r8 = v19505;

    // 0x1415049fb: sub r11, r15
    r11 = v20988;

    // 0x141504a12: add r10, r15
    r10 = v21022;

    // 0x141504a19: add r10, r11
    r10 = v21030;

    // 0x141504a26: mov rcx, qword ptr [rax + r10]
    rcx = v14626;

    // 0x141504a3e: mov r14, qword ptr [rbp - 0x10]
    r14 = v19606;

    // 0x141504a5f: mov rax, rcx
    rax = v21052;

    // 0x141504a62: mov r15, rcx
    r15 = v21052;

    // 0x141504a6c: mov rsi, rax
    rsi = v21106;

    // 0x141504a73: mov r10, rax
    r10 = v21106;

    // 0x141504a8e: mov rdx, r15
    rdx = v21097;

    // 0x141504a91: mov r12, r15
    r12 = v21097;

    // 0x141504a9b: mov rsi, rdx
    rsi = v21159;

    // 0x141504aa2: mov r15, rdx
    r15 = v21159;

    // 0x141504ac8: mov rdx, r12
    rdx = v21150;

    // 0x141504ad9: mov rsi, rdx
    rsi = v21236;

    // 0x141504ae0: mov r11, rdx
    r11 = v21236;

    // 0x141504b26: mov rdx, r12
    rdx = v21150;

    // 0x141504b30: mov rsi, rdx
    rsi = v21332;

    // 0x141504b37: mov r15, rdx
    r15 = v21332;

    // 0x141504b6a: mov r15, rax
    r15 = v21404;

    // 0x141504b77: mov r12, r8
    r12 = v20957;

    // 0x141504b8e: mov rax, rcx
    rax = v21426;

    // 0x141504b9b: mov r11, r15
    r11 = v21411;

    // 0x141504b9e: imul r11, r9
    r11 = v21085;

    // 0x141504ba2: mov r10, r14
    r10 = v21065;

    // 0x141504ba8: mov r8, qword ptr [rbp - 0x38]
    r8 = v20906;

    // 0x141504bb0: add rax, r9
    rax = v21085;

    // 0x141504bb9: mov rdi, qword ptr [rbp - 8]
    rdi = v19563;

    // 0x141504bd1: sub rdx, rax
    rdx = v21518;

    // 0x141504be1: mov r9, qword ptr [rbp - 0x20]
    r9 = v20967;

    // 0x141504bfc: mov r14, rsi
    r14 = v21567;

    // 0x141504c0f: sub rdx, rax
    rdx = v21580;

    // 0x141504c12: sub rdx, rcx
    rdx = v21588;

    // 0x141504c25: add r11, rax
    r11 = v21614;

    // 0x141504c28: add r11, rcx
    r11 = v21622;

    // 0x141504c33: add r11, rsi
    r11 = v21630;

    // 0x141504c64: add rax, rcx
    rax = v21663;

    // 0x141504c95: mov r9, r12
    r9 = v21415;

    // 0x141504c9b: sub rcx, rdx
    rcx = v21751;

    // 0x141504caf: add rax, rdx
    rax = v21777;

    // 0x141504cc3: add rcx, rsi
    rcx = v21795;

    // 0x141504ccd: mov r10, r12
    r10 = v21415;

    // 0x141504ce0: mov rcx, qword ptr [rbp - 0x70]
    rcx = v20589;

    // 0x141504ceb: mov rax, rcx
    rax = v21859;

    // 0x141504cf2: mov rsi, rcx
    rsi = v21859;

    // 0x141504cf5: mov r9, rcx
    r9 = v21859;

    // 0x141504d2b: mov r12, qword ptr [rbp - 0x28]
    r12 = v19464;

    // 0x141504d2f: mov r8, r12
    r8 = v21942;

    // 0x141504d39: mov rdx, r8
    rdx = v21953;

    // 0x141504d47: mov rsi, r8
    rsi = v21953;

    // 0x141504d54: xor rsi, r8
    rsi = v21953;

    // 0x141504d61: mov rbx, r12
    rbx = v21942;

    // 0x141504d6b: mov rdx, rbx
    rdx = v22021;

    // 0x141504d72: mov r8, rbx
    r8 = v22021;

    // 0x141504d83: xor r8, rbx
    r8 = v22021;

    // 0x141504d97: mov r10, r12
    r10 = v21942;

    // 0x141504da1: mov rdx, r10
    rdx = v22087;

    // 0x141504da8: mov rbx, r10
    rbx = v22087;

    // 0x141504dc2: xor rbx, r10
    rbx = v22087;

    // 0x141504dea: mov r13, r15
    r13 = v21411;

    // 0x141504ded: imul r13, rsi
    r13 = v22156;

    // 0x141504e04: imul r10, r15
    r10 = v22179;

    // 0x141504e1e: sub r10, rsi
    r10 = v22181;

    // 0x141504e2d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v19505;

    // 0x141504e33: mov r9, qword ptr [rbp - 0x20]
    r9 = v20967;

    // 0x141504e3a: sub r10, r14
    r10 = v22210;

    // 0x141504e56: mov r14, rbx
    r14 = v22285;

    // 0x141504e6a: mov rbx, r12
    rbx = v21942;

    // 0x141504e6d: mov rdx, r12
    rdx = v21942;

    // 0x141504e77: mov rdi, rdx
    rdi = v22313;

    // 0x141504e7e: mov r12, rdx
    r12 = v22313;

    // 0x141504e95: mov rdi, qword ptr [rbp - 0x10]
    rdi = v21807;

    // 0x141504ea0: xor r12, rdx
    r12 = v22313;

    // 0x141504ebc: mov rsi, rdx
    rsi = v22403;

    // 0x141504ec9: mov r11, rbx
    r11 = v22302;

    // 0x141504ed3: mov rdx, r11
    rdx = v22418;

    // 0x141504eda: mov r9, r11
    r9 = v22418;

    // 0x141504ef1: xor r9, r11
    r9 = v22418;

    // 0x141504f0a: sub rax, r14
    rax = v22500;

    // 0x141504f1a: imul r12, rsi
    r12 = 0x0;

    // 0x141504f26: mov rax, r10
    rax = v22254;

    // 0x141504f29: sub rax, rcx
    rax = v22548;

    // 0x141504f36: add rbx, rax
    rbx = 0x20184cb7c9f81d;

    // 0x141504f43: imul r14, qword ptr [rbp - 0x80]
    r14 = t385;

    // 0x141504f52: mov r11, r14
    r11 = v22570;

    // 0x141504f55: xor r11, rdi
    r11 = t386;

    // 0x141504f58: imul r11, rdi
    r11 = t387;

    // 0x141504f5c: mov rdx, r11
    rdx = v22585;

    // 0x141504f5f: shr rdx, 0x3c
    rdx = t388;

    // 0x141504f63: mov r9, qword ptr [rbp - 0x30]
    r9 = v19505;

    // 0x141504f6c: add al, 0xe2
    rax = 0x2185a3ba;

    // 0x141504f6e: mov r15, r11
    r15 = v22585;

    // 0x141504f73: shr r15, cl
    r15 = t389;

    // 0x141504f76: mov ecx, edx
    rcx = t390;

    // 0x141504f78: shr r15, cl
    r15 = t391;

    // 0x141504f7b: xor r15, r11
    r15 = t392;

    // 0x141504f7e: imul r15, rdi
    r15 = t393;

    // 0x141504f8c: mov rdx, r14
    rdx = v22570;

    // 0x141504f8f: xor rdx, rdi
    rdx = t394;

    // 0x141504f92: imul rdx, rdi
    rdx = t395;

    // 0x141504f96: mov r8, rdx
    r8 = v22660;

    // 0x141504f99: shr r8, 0x3c
    r8 = t396;

    // 0x141504f9d: mov r11, rdx
    r11 = v22660;

    // 0x141504fa2: shr r11, cl
    r11 = t397;

    // 0x141504fa5: mov ecx, r8d
    rcx = t398;

    // 0x141504fa8: shr r11, cl
    r11 = t399;

    // 0x141504fab: xor r11, rdx
    r11 = t400;

    // 0x141504fae: imul r11, rdi
    r11 = t401;

    // 0x141504fb2: xor r11, r15
    r11 = t402;

    // 0x141504fbf: xor rdi, r11
    rdi = t403;

    // 0x141504fc2: movabs r8, 0xe539c6bb48a4712d
    r8 = 0xe539c6bb48a4712d;

    // 0x141504fcc: mov rdx, r14
    rdx = v22570;

    // 0x141504fcf: xor rdx, r8
    rdx = t404;

    // 0x141504fd2: imul rdx, r8
    rdx = t405;

    // 0x141504fd6: mov rsi, rdx
    rsi = v22732;

    // 0x141504fd9: shr rsi, 0x3c
    rsi = t406;

    // 0x141504fdd: mov r11, rdx
    r11 = v22732;

    // 0x141504fe2: shr r11, cl
    r11 = t407;

    // 0x141504fe5: mov ecx, esi
    rcx = t408;

    // 0x141504fe7: shr r11, cl
    r11 = t409;

    // 0x141504fea: xor r11, rdx
    r11 = t410;

    // 0x141504fed: imul r11, r8
    r11 = t411;

    // 0x141504ff1: xor r11, r15
    r11 = t412;

    // 0x141504ffe: xor rcx, r11
    rcx = t413;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t414;
    *(uint8_t*)0x7fff001fee4e = t415;
    *(uint8_t*)0x7fff001fee4d = t416;
    *(uint8_t*)0x7fff001fee4c = t417;
    *(uint8_t*)0x7fff001fee4b = t418;
    *(uint8_t*)0x7fff001fee4a = t419;
    *(uint8_t*)0x7fff001fee49 = t420;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t421;
    *(uint8_t*)0x7fff001fee76 = t422;
    *(uint8_t*)0x7fff001fee75 = t423;
    *(uint8_t*)0x7fff001fee74 = t424;
    *(uint8_t*)0x7fff001fee73 = t425;
    *(uint8_t*)0x7fff001fee72 = t426;
    *(uint8_t*)0x7fff001fee71 = t427;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t428;
    *(uint8_t*)0x7fff001fee96 = t429;
    *(uint8_t*)0x7fff001fee95 = t430;
    *(uint8_t*)0x7fff001fee94 = t431;
    *(uint8_t*)0x7fff001fee93 = t432;
    *(uint8_t*)0x7fff001fee92 = t433;
    *(uint8_t*)0x7fff001fee91 = t434;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t435;
    *(uint8_t*)0x7fff001feece = t436;
    *(uint8_t*)0x7fff001feecd = t437;
    *(uint8_t*)0x7fff001feecc = t438;
    *(uint8_t*)0x7fff001feecb = t439;
    *(uint8_t*)0x7fff001feeca = t440;
    *(uint8_t*)0x7fff001feec9 = t441;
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
    *(uint8_t*)0x7fff001fee27 = t442;
    *(uint8_t*)0x7fff001fee26 = t443;
    *(uint8_t*)0x7fff001fee25 = t444;
    *(uint8_t*)0x7fff001fee24 = t445;
    *(uint8_t*)0x7fff001fee23 = t446;
    *(uint8_t*)0x7fff001fee22 = t447;
    *(uint8_t*)0x7fff001fee21 = t448;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t449;
    *(uint8_t*)0x7fff001fef2e = t450;
    *(uint8_t*)0x7fff001fef2d = t451;
    *(uint8_t*)0x7fff001fef2c = t452;
    *(uint8_t*)0x7fff001fef2b = t453;
    *(uint8_t*)0x7fff001fef2a = t454;
    *(uint8_t*)0x7fff001fef29 = t455;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t456;
    *(uint8_t*)0x7fff001fef3e = t457;
    *(uint8_t*)0x7fff001fef3d = t458;
    *(uint8_t*)0x7fff001fef3c = t459;
    *(uint8_t*)0x7fff001fef3b = t460;
    *(uint8_t*)0x7fff001fef3a = t461;
    *(uint8_t*)0x7fff001fef39 = t462;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t463;
    *(uint8_t*)0x7fff001fef46 = t464;
    *(uint8_t*)0x7fff001fef45 = t465;
    *(uint8_t*)0x7fff001fef44 = t466;
    *(uint8_t*)0x7fff001fef43 = t467;
    *(uint8_t*)0x7fff001fef42 = t468;
    *(uint8_t*)0x7fff001fef41 = t469;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t470;
    *(uint8_t*)0x7fff001fef66 = t471;
    *(uint8_t*)0x7fff001fef65 = t472;
    *(uint8_t*)0x7fff001fef64 = t473;
    *(uint8_t*)0x7fff001fef63 = t474;
    *(uint8_t*)0x7fff001fef62 = t475;
    *(uint8_t*)0x7fff001fef61 = t476;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t477;
    *(uint8_t*)0x7fff001fef96 = t478;
    *(uint8_t*)0x7fff001fef95 = t479;
    *(uint8_t*)0x7fff001fef94 = t480;
    *(uint8_t*)0x7fff001fef93 = t481;
    *(uint8_t*)0x7fff001fef92 = t482;
    *(uint8_t*)0x7fff001fef91 = t483;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t484;
    *(uint8_t*)0x7fff001fef9e = t485;
    *(uint8_t*)0x7fff001fef9d = t486;
    *(uint8_t*)0x7fff001fef9c = t487;
    *(uint8_t*)0x7fff001fef9b = t488;
    *(uint8_t*)0x7fff001fef9a = t489;
    *(uint8_t*)0x7fff001fef99 = t490;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t491;
    *(uint8_t*)0x7fff001fefb6 = t492;
    *(uint8_t*)0x7fff001fefb5 = t493;
    *(uint8_t*)0x7fff001fefb4 = t494;
    *(uint8_t*)0x7fff001fefb3 = t495;
    *(uint8_t*)0x7fff001fefb2 = t496;
    *(uint8_t*)0x7fff001fefb1 = t497;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140490a92: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427aa3c6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427aa3d7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140561929: push rbp
    *(uint8_t*)0x7fff001fee37 = t470;
    *(uint8_t*)0x7fff001fee36 = t471;
    *(uint8_t*)0x7fff001fee35 = t472;
    *(uint8_t*)0x7fff001fee34 = t473;
    *(uint8_t*)0x7fff001fee33 = t474;
    *(uint8_t*)0x7fff001fee32 = t475;
    *(uint8_t*)0x7fff001fee31 = t476;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140561944: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v2796;

    // 0x14056196c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb8c168dfc3a85bce;

    // 0x140561972: mov r8d, edx
    *(bytes<0>*)<sym> = t498;

    // 0x1405619dd: cmp rdx, rdi
    *(bytes<0>*)<sym> = t499;

    // 0x1405619e0: adc r9d, r8d
    *(bytes<0>*)<sym> = t500;

    // 0x1405619e6: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405619f3: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = t501;
    *(uint8_t*)0x7fff001fecce = t502;
    *(uint8_t*)0x7fff001feccd = t503;
    *(uint8_t*)0x7fff001feccc = t504;
    *(uint8_t*)0x7fff001feccb = t505;
    *(uint8_t*)0x7fff001fecca = t506;
    *(uint8_t*)0x7fff001fecc9 = t507;
    *(uint64_t*)0x7fff001fecc8 = v3045;

    // 0x140561a1d: cmp rdx, rcx
    *(bytes<0>*)<sym> = t508;

    // 0x140561a20: mov ecx, r11d
    *(bytes<0>*)<sym> = t509;

    // 0x140561a23: adc ecx, 0
    *(bytes<0>*)<sym> = t510;

    // 0x140561a47: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v3164;

    // 0x140561a61: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v2832;

    // 0x140561a79: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x25a72319960d9f0;

    // 0x140561a84: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3241;

    // 0x140561a8f: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t511;
    *(uint8_t*)0x7fff001fed16 = t512;
    *(uint8_t*)0x7fff001fed15 = t513;
    *(uint8_t*)0x7fff001fed14 = t514;
    *(uint8_t*)0x7fff001fed13 = t515;
    *(uint8_t*)0x7fff001fed12 = t516;
    *(uint8_t*)0x7fff001fed11 = t517;
    *(uint64_t*)0x7fff001fed10 = v3254;

    // 0x140561aa1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t518;
    *(uint8_t*)0x7fff001fee0e = t519;
    *(uint8_t*)0x7fff001fee0d = t520;
    *(uint8_t*)0x7fff001fee0c = t521;
    *(uint8_t*)0x7fff001fee0b = t522;
    *(uint8_t*)0x7fff001fee0a = t523;
    *(uint8_t*)0x7fff001fee09 = t524;
    *(uint64_t*)0x7fff001fee08 = v3269;

    // 0x140561aac: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3282;

    // 0x140561ab7: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = t525;
    *(uint8_t*)0x7fff001fecde = t526;
    *(uint8_t*)0x7fff001fecdd = t527;
    *(uint8_t*)0x7fff001fecdc = t528;
    *(uint8_t*)0x7fff001fecdb = t529;
    *(uint8_t*)0x7fff001fecda = t530;
    *(uint8_t*)0x7fff001fecd9 = t531;
    *(uint64_t*)0x7fff001fecd8 = v3295;

    // 0x140561ac5: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = t532;
    *(uint8_t*)0x7fff001fecee = t533;
    *(uint8_t*)0x7fff001feced = t534;
    *(uint8_t*)0x7fff001fecec = t535;
    *(uint8_t*)0x7fff001feceb = t536;
    *(uint8_t*)0x7fff001fecea = t537;
    *(uint8_t*)0x7fff001fece9 = t538;
    *(uint64_t*)0x7fff001fece8 = v3308;

    // 0x140561ad3: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t539;
    *(uint8_t*)0x7fff001fedc6 = t540;
    *(uint8_t*)0x7fff001fedc5 = t541;
    *(uint8_t*)0x7fff001fedc4 = t542;
    *(uint8_t*)0x7fff001fedc3 = t543;
    *(uint8_t*)0x7fff001fedc2 = t544;
    *(uint8_t*)0x7fff001fedc1 = t545;
    *(uint64_t*)0x7fff001fedc0 = v3321;

    // 0x140561ade: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = t546;
    *(uint8_t*)0x7fff001fecd6 = t547;
    *(uint8_t*)0x7fff001fecd5 = t548;
    *(uint8_t*)0x7fff001fecd4 = t549;
    *(uint8_t*)0x7fff001fecd3 = t550;
    *(uint8_t*)0x7fff001fecd2 = t551;
    *(uint8_t*)0x7fff001fecd1 = t552;
    *(uint64_t*)0x7fff001fecd0 = v3334;

    // 0x140561b02: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t553;
    *(uint8_t*)0x7fff001fece6 = t554;
    *(uint8_t*)0x7fff001fece5 = t555;
    *(uint8_t*)0x7fff001fece4 = t556;
    *(uint8_t*)0x7fff001fece3 = t557;
    *(uint8_t*)0x7fff001fece2 = t558;
    *(uint8_t*)0x7fff001fece1 = t559;
    *(uint64_t*)0x7fff001fece0 = v3359;

    // 0x140561b11: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3382;

    // 0x140561b22: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3402;

    // 0x140561b33: mov qword ptr [rbp - 0x108], r10
    *(uint64_t*)0x7fff001fed28 = v3422;

    // 0x140561b3d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t560;
    *(uint8_t*)0x7fff001fedee = t561;
    *(uint8_t*)0x7fff001feded = t562;
    *(uint8_t*)0x7fff001fedec = t563;
    *(uint8_t*)0x7fff001fedeb = t564;
    *(uint8_t*)0x7fff001fedea = t565;
    *(uint8_t*)0x7fff001fede9 = t566;
    *(uint64_t*)0x7fff001fede8 = v3441;

    // 0x140561b44: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v3267;

    // 0x140561b4c: mov qword ptr [rbp - 0x128], r10
    *(uint64_t*)0x7fff001fed08 = v3473;

    // 0x140561b64: mov qword ptr [rbp - 0x130], r9
    *(uint64_t*)0x7fff001fed00 = v3494;

    // 0x140561b6e: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v3513;

    // 0x140561b7a: cmp rdx, rax
    *(bytes<0>*)<sym> = t567;

    // 0x140561b7d: adc r11d, 0
    *(bytes<0>*)<sym> = t568;

    // 0x140561b92: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x25a72319960d9ef;

    // 0x140561ba2: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t569;
    *(uint8_t*)0x7fff001fedf6 = t570;
    *(uint8_t*)0x7fff001fedf5 = t571;
    *(uint8_t*)0x7fff001fedf4 = t572;
    *(uint8_t*)0x7fff001fedf3 = t573;
    *(uint8_t*)0x7fff001fedf2 = t574;
    *(uint8_t*)0x7fff001fedf1 = t575;
    *(uint64_t*)0x7fff001fedf0 = v3558;

    // 0x140561ba6: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3239;

    // 0x140561bae: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t576;
    *(uint8_t*)0x7fff001fed56 = t577;
    *(uint8_t*)0x7fff001fed55 = t578;
    *(uint8_t*)0x7fff001fed54 = t579;
    *(uint8_t*)0x7fff001fed53 = t580;
    *(uint8_t*)0x7fff001fed52 = t581;
    *(uint8_t*)0x7fff001fed51 = t582;
    *(uint64_t*)0x7fff001fed50 = v3613;

    // 0x140561be6: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3675;

    // 0x140561c46: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3786;

    // 0x140561c91: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3865;

    // 0x140561cc6: mov ecx, edx
    *(bytes<0>*)<sym> = t583;

    // 0x140561cf5: mov ecx, edx
    *(bytes<0>*)<sym> = t584;

    // 0x140561d34: mov ecx, edx
    *(bytes<0>*)<sym> = t585;

    // 0x140561d73: mov ecx, edx
    *(bytes<0>*)<sym> = t586;

    // 0x140561d93: mov qword ptr [rbp - 0xb8], r15
    *(uint64_t*)0x7fff001fed78 = v4176;

    // 0x140561dc5: mov ecx, edx
    *(bytes<0>*)<sym> = t587;

    // 0x140561de0: cmp r11, rax
    *(bytes<0>*)<sym> = t588;

    // 0x140561e0b: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v2813;

    // 0x140561e28: and r10d, ebx
    *(bytes<0>*)<sym> = t589;

    // 0x140561e2b: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t590;
    *(uint8_t*)0x7fff001fecfe = t591;
    *(uint8_t*)0x7fff001fecfd = t592;
    *(uint8_t*)0x7fff001fecfc = t593;
    *(uint8_t*)0x7fff001fecfb = t594;
    *(uint8_t*)0x7fff001fecfa = t595;
    *(uint8_t*)0x7fff001fecf9 = t596;
    *(uint64_t*)0x7fff001fecf8 = v4368;

    // 0x140561e7f: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v4463;

    // 0x140561e90: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v4401;

    // 0x140561ecd: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v4558;

    // 0x140561ed8: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t597;
    *(uint8_t*)0x7fff001fee1e = t598;
    *(uint8_t*)0x7fff001fee1d = t599;
    *(uint8_t*)0x7fff001fee1c = t600;
    *(uint8_t*)0x7fff001fee1b = t601;
    *(uint8_t*)0x7fff001fee1a = t602;
    *(uint8_t*)0x7fff001fee19 = t603;
    *(uint64_t*)0x7fff001fee18 = v4576;

    // 0x140561f43: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v4695;

    // 0x140561fbc: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4838;

    // 0x140561fd5: mov dword ptr [rbp - 0x74], ecx
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x140562065: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v5038;

    // 0x1405620aa: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5118;

    // 0x1405620b8: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v5147;

    // 0x1405620c9: mov qword ptr [rbp - 0xe8], r13
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x1405620f2: cmp r13, rax
    *(bytes<0>*)<sym> = 0xef9cfdd9feea8f1d;

    // 0x140562103: cmp r13, rax
    *(bytes<0>*)<sym> = 0xef9cfdd9feea8f1e;

    // 0x1405621e6: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5485;

    // 0x1405621f4: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v5504;

    // 0x140562244: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v5599;

    // 0x140562258: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5623;

    // 0x140562295: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t604;
    *(uint8_t*)0x7fff001fed8e = t605;
    *(uint8_t*)0x7fff001fed8d = t606;
    *(uint8_t*)0x7fff001fed8c = t607;
    *(uint8_t*)0x7fff001fed8b = t608;
    *(uint8_t*)0x7fff001fed8a = t609;
    *(uint8_t*)0x7fff001fed89 = t610;
    *(uint64_t*)0x7fff001fed88 = v5483;

    // 0x1405622a2: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v5502;

    // 0x1405622d9: mov ecx, esi
    *(bytes<0>*)<sym> = t611;

    // 0x14056230e: mov ecx, r14d
    *(bytes<0>*)<sym> = t612;

    // 0x140562348: mov ecx, esi
    *(bytes<0>*)<sym> = t613;

    // 0x140562398: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v6009;

    // 0x1405623bd: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v6041;

    // 0x1405623e8: mov ecx, r14d
    *(bytes<0>*)<sym> = t614;

    // 0x140562406: mov qword ptr [rcx + r14], r10
    *(uint8_t*)0x7fff001fecc7 = 0x1b;
    *(uint8_t*)0x7fff001fecc6 = 0xb;
    *(uint8_t*)0x7fff001fecc5 = 0x3d;
    *(uint8_t*)0x7fff001fecc4 = 0x62;
    *(uint8_t*)0x7fff001fecc3 = 0x21;
    *(uint8_t*)0x7fff001fecc2 = 0xc1;
    *(uint8_t*)0x7fff001fecc1 = 0x93;
    *(uint64_t*)0x7fff001fecc0 = v6105;

    // 0x140562423: cmp r15, rcx
    *(bytes<0>*)<sym> = t615;

    // 0x14056244c: mov ecx, esi
    *(bytes<0>*)<sym> = t616;

    // 0x14056249e: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v6209;

    // 0x1405624a5: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t617;
    *(uint8_t*)0x7fff001fee0e = t618;
    *(uint8_t*)0x7fff001fee0d = t619;
    *(uint8_t*)0x7fff001fee0c = t620;
    *(uint8_t*)0x7fff001fee0b = t621;
    *(uint8_t*)0x7fff001fee0a = t622;
    *(uint8_t*)0x7fff001fee09 = t623;
    *(uint64_t*)0x7fff001fee08 = v6317;

    // 0x1405624ce: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v6374;

    // 0x1405624fd: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v6440;

    // 0x140562508: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t624;
    *(uint8_t*)0x7fff001fede6 = t625;
    *(uint8_t*)0x7fff001fede5 = t626;
    *(uint8_t*)0x7fff001fede4 = t627;
    *(uint8_t*)0x7fff001fede3 = t628;
    *(uint8_t*)0x7fff001fede2 = t629;
    *(uint8_t*)0x7fff001fede1 = t630;
    *(uint64_t*)0x7fff001fede0 = v6462;

    // 0x140562521: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t631;
    *(uint8_t*)0x7fff001fedc6 = t632;
    *(uint8_t*)0x7fff001fedc5 = t633;
    *(uint8_t*)0x7fff001fedc4 = t634;
    *(uint8_t*)0x7fff001fedc3 = t635;
    *(uint8_t*)0x7fff001fedc2 = t636;
    *(uint8_t*)0x7fff001fedc1 = t637;
    *(uint64_t*)0x7fff001fedc0 = v6497;

    // 0x140562700: cmp r12, rax
    *(bytes<0>*)<sym> = 0x3bce637b4d9a1d3f;

    // 0x140562794: cmp rsi, rcx
    *(bytes<0>*)<sym> = v7195;

    // 0x14056279d: cmp rsi, rax
    *(bytes<0>*)<sym> = v7195;

    // 0x14056286f: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t638;
    *(uint8_t*)0x7fff001fee46 = t639;
    *(uint8_t*)0x7fff001fee45 = t640;
    *(uint8_t*)0x7fff001fee44 = t641;
    *(uint8_t*)0x7fff001fee43 = t642;
    *(uint8_t*)0x7fff001fee42 = t643;
    *(uint8_t*)0x7fff001fee41 = t644;
    *(uint64_t*)0x7fff001fee40 = v7470;

    // 0x140562877: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t645;
    *(uint8_t*)0x7fff001fee4e = t646;
    *(uint8_t*)0x7fff001fee4d = t647;
    *(uint8_t*)0x7fff001fee4c = t648;
    *(uint8_t*)0x7fff001fee4b = t649;
    *(uint8_t*)0x7fff001fee4a = t650;
    *(uint8_t*)0x7fff001fee49 = t651;
    *(uint64_t*)0x7fff001fee48 = v7483;

    // 0x140562880: mov qword ptr [r12 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t652;
    *(uint8_t*)0x7fff001fee76 = t653;
    *(uint8_t*)0x7fff001fee75 = t654;
    *(uint8_t*)0x7fff001fee74 = t655;
    *(uint8_t*)0x7fff001fee73 = t656;
    *(uint8_t*)0x7fff001fee72 = t657;
    *(uint8_t*)0x7fff001fee71 = t658;
    *(uint64_t*)0x7fff001fee70 = v7496;

    // 0x140562885: mov qword ptr [r12 + 0x48], r8
    *(uint64_t*)0x7fff001fee88 = v7151;

    // 0x14056288a: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t659;
    *(uint8_t*)0x7fff001fef2e = t660;
    *(uint8_t*)0x7fff001fef2d = t661;
    *(uint8_t*)0x7fff001fef2c = t662;
    *(uint8_t*)0x7fff001fef2b = t663;
    *(uint8_t*)0x7fff001fef2a = t664;
    *(uint8_t*)0x7fff001fef29 = t665;
    *(uint64_t*)0x7fff001fef28 = v7295;

    // 0x140562892: mov qword ptr [r12 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v7319;

    // 0x14056289a: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t666;
    *(uint8_t*)0x7fff001fef3e = t667;
    *(uint8_t*)0x7fff001fef3d = t668;
    *(uint8_t*)0x7fff001fef3c = t669;
    *(uint8_t*)0x7fff001fef3b = t670;
    *(uint8_t*)0x7fff001fef3a = t671;
    *(uint8_t*)0x7fff001fef39 = t672;
    *(uint64_t*)0x7fff001fef38 = v7378;

    // 0x1405628aa: cmp qword ptr [rbp - 0xf8], 0
    *(bytes<0>*)<sym> = v5038;

    // 0x1405628ce: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t673;
    *(uint8_t*)0x7fff001fefb6 = t674;
    *(uint8_t*)0x7fff001fefb5 = t675;
    *(uint8_t*)0x7fff001fefb4 = t676;
    *(uint8_t*)0x7fff001fefb3 = t677;
    *(uint8_t*)0x7fff001fefb2 = t678;
    *(uint8_t*)0x7fff001fefb1 = t679;
    *(uint64_t*)0x7fff001fefb0 = v7617;

    // 0x14056291b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7686;

    // 0x140562930: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7707;

    // 0x1415044c5: push rbp
    *(uint8_t*)0x7fff001fee37 = t680;
    *(uint8_t*)0x7fff001fee36 = t681;
    *(uint8_t*)0x7fff001fee35 = t682;
    *(uint8_t*)0x7fff001fee34 = t683;
    *(uint8_t*)0x7fff001fee33 = t684;
    *(uint8_t*)0x7fff001fee32 = t685;
    *(uint8_t*)0x7fff001fee31 = t686;
    *(uint64_t*)0x7fff001fee30 = v7916;

    // 0x1415044d4: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t687;
    *(uint8_t*)0x7fff001fed9e = t688;
    *(uint8_t*)0x7fff001fed9d = t689;
    *(uint8_t*)0x7fff001fed9c = t690;
    *(uint8_t*)0x7fff001fed9b = t691;
    *(uint8_t*)0x7fff001fed9a = t692;
    *(uint8_t*)0x7fff001fed99 = t693;
    *(uint64_t*)0x7fff001fed98 = v7943;

    // 0x1415044e0: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t694;
    *(uint8_t*)0x7fff001fee0e = t695;
    *(uint8_t*)0x7fff001fee0d = t696;
    *(uint8_t*)0x7fff001fee0c = t697;
    *(uint8_t*)0x7fff001fee0b = t698;
    *(uint8_t*)0x7fff001fee0a = t699;
    *(uint8_t*)0x7fff001fee09 = t700;
    *(uint64_t*)0x7fff001fee08 = v7956;

    // 0x1415044e9: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t701;
    *(uint8_t*)0x7fff001fed4e = t702;
    *(uint8_t*)0x7fff001fed4d = t703;
    *(uint8_t*)0x7fff001fed4c = t704;
    *(uint8_t*)0x7fff001fed4b = t705;
    *(uint8_t*)0x7fff001fed4a = t706;
    *(uint8_t*)0x7fff001fed49 = t707;
    *(uint64_t*)0x7fff001fed48 = v7969;

    // 0x1415044f5: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v7982;

    // 0x141504522: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x81735e6196bf9de5;

    // 0x141504529: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v8025;

    // 0x14150453c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x81735e6196bf9de6;

    // 0x141504543: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v8055;

    // 0x14150456c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8098;

    // 0x141504582: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v8131;

    // 0x141504591: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t708;
    *(uint8_t*)0x7fff001fed46 = t709;
    *(uint8_t*)0x7fff001fed45 = t710;
    *(uint8_t*)0x7fff001fed44 = t711;
    *(uint8_t*)0x7fff001fed43 = t712;
    *(uint8_t*)0x7fff001fed42 = t713;
    *(uint8_t*)0x7fff001fed41 = t714;
    *(uint64_t*)0x7fff001fed40 = v8144;

    // 0x1415045a0: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t715;
    *(uint8_t*)0x7fff001fed56 = t716;
    *(uint8_t*)0x7fff001fed55 = t717;
    *(uint8_t*)0x7fff001fed54 = t718;
    *(uint8_t*)0x7fff001fed53 = t719;
    *(uint8_t*)0x7fff001fed52 = t720;
    *(uint8_t*)0x7fff001fed51 = t721;
    *(uint64_t*)0x7fff001fed50 = v8157;

    // 0x1415045d6: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v7997;

    // 0x14150468e: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v7995;

    // 0x1415046e8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x65ba4ecd14abc0e3;

    // 0x1415047ed: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v8817;

    // 0x141504835: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd5eefc2f38ba3099;

    // 0x141504848: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v8933;

    // 0x14150487d: mov qword ptr [rbp - 0xd0], r12
    *(uint64_t*)0x7fff001fed60 = v7468;

    // 0x14150490d: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v9167;

    // 0x141504924: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v9081;

    // 0x141504963: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v9275;

    // 0x1415049af: cmp r9, rax
    *(bytes<0>*)<sym> = 0xad9c54fa717a4bba;

    // 0x1415049b5: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v9381;

    // 0x1415049c7: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v9398;

    // 0x1415049eb: cmp r8, rax
    *(bytes<0>*)<sym> = 0x7441d1f0c1af5a2e;

    // 0x1415049f1: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v9459;

    // 0x141504acb: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v9642;

    // 0x141504b59: cmp r15, rax
    *(bytes<0>*)<sym> = 0x27bf1c9716e6f066;

    // 0x141504b8a: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v9918;

    // 0x141504bf5: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x432a4b8c08e62bce;

    // 0x141504c2f: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v10061;

    // 0x141504cc6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v10299;

    // 0x141504cd2: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10322;

    // 0x141504d06: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v10386;

    // 0x141504d4f: mov ecx, edx
    *(bytes<0>*)<sym> = t722;

    // 0x141504d7a: mov ecx, edx
    *(bytes<0>*)<sym> = t723;

    // 0x141504db0: mov ecx, edx
    *(bytes<0>*)<sym> = t724;

    // 0x141504de3: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v9903;

    // 0x141504e1a: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v10690;

    // 0x141504e29: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v10721;

    // 0x141504e4e: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v10767;

    // 0x141504e86: mov ecx, edi
    *(bytes<0>*)<sym> = t725;

    // 0x141504e99: mov qword ptr [rcx + r11], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xbe;
    *(uint64_t*)0x7fff001ff008 = v10844;

    // 0x141504eb6: cmp r12, rcx
    *(bytes<0>*)<sym> = t726;

    // 0x141504ee2: mov ecx, edx
    *(bytes<0>*)<sym> = t727;

    // 0x141504ee7: movzx eax, r15b
    *(bytes<0>*)<sym> = t728;
    *(bytes<0>*)<sym> = t729;

    // 0x141504eeb: and esi, eax
    *(bytes<0>*)<sym> = t730;

    // 0x141504eed: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t731;
    *(uint8_t*)0x7fff001fedce = t732;
    *(uint8_t*)0x7fff001fedcd = t733;
    *(uint8_t*)0x7fff001fedcc = t734;
    *(uint8_t*)0x7fff001fedcb = t735;
    *(uint8_t*)0x7fff001fedca = t736;
    *(uint8_t*)0x7fff001fedc9 = t737;
    *(uint64_t*)0x7fff001fedc8 = v10953;

    // 0x141504efb: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t738;
    *(uint8_t*)0x7fff001fedd6 = t739;
    *(uint8_t*)0x7fff001fedd5 = t740;
    *(uint8_t*)0x7fff001fedd4 = t741;
    *(uint8_t*)0x7fff001fedd3 = t742;
    *(uint8_t*)0x7fff001fedd2 = t743;
    *(uint8_t*)0x7fff001fedd1 = t744;
    *(uint64_t*)0x7fff001fedd0 = v10982;

    // 0x141504f03: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v10784;

    // 0x141504f22: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t745;
    *(uint8_t*)0x7fff001fedee = t746;
    *(uint8_t*)0x7fff001feded = t747;
    *(uint8_t*)0x7fff001fedec = t748;
    *(uint8_t*)0x7fff001fedeb = t749;
    *(uint8_t*)0x7fff001fedea = t750;
    *(uint8_t*)0x7fff001fede9 = t751;
    *(uint64_t*)0x7fff001fede8 = v11035;

    // 0x14150500e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v11301;

    // 0x14150505e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x41982400829f810b;

    // 0x141505093: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v11461;

    // 0x1415050e8: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t752;
    *(uint8_t*)0x7fff001fee2e = t753;
    *(uint8_t*)0x7fff001fee2d = t754;
    *(uint8_t*)0x7fff001fee2c = t755;
    *(uint8_t*)0x7fff001fee2b = t756;
    *(uint8_t*)0x7fff001fee2a = t757;
    *(uint8_t*)0x7fff001fee29 = t758;
    *(uint64_t*)0x7fff001fee28 = v11593;

    // 0x141505174: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t759;
    *(uint8_t*)0x7fff001fedd6 = t760;
    *(uint8_t*)0x7fff001fedd5 = t761;
    *(uint8_t*)0x7fff001fedd4 = t762;
    *(uint8_t*)0x7fff001fedd3 = t763;
    *(uint8_t*)0x7fff001fedd2 = t764;
    *(uint8_t*)0x7fff001fedd1 = t765;
    *(uint64_t*)0x7fff001fedd0 = v11720;

    // 0x1415051a5: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v11759;

    // 0x1415051c4: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v11796;

    // 0x1415051dc: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v11829;

    // 0x1415051f0: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t766;
    *(uint8_t*)0x7fff001fee0e = t767;
    *(uint8_t*)0x7fff001fee0d = t768;
    *(uint8_t*)0x7fff001fee0c = t769;
    *(uint8_t*)0x7fff001fee0b = t770;
    *(uint8_t*)0x7fff001fee0a = t771;
    *(uint8_t*)0x7fff001fee09 = t772;
    *(uint64_t*)0x7fff001fee08 = v11864;

    // 0x1415052a9: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t773;
    *(uint8_t*)0x7fff001fee46 = t774;
    *(uint8_t*)0x7fff001fee45 = t775;
    *(uint8_t*)0x7fff001fee44 = t776;
    *(uint8_t*)0x7fff001fee43 = t777;
    *(uint8_t*)0x7fff001fee42 = t778;
    *(uint8_t*)0x7fff001fee41 = t779;
    *(uint64_t*)0x7fff001fee40 = v12109;

    // 0x1415052ad: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t780;
    *(uint8_t*)0x7fff001fee4e = t781;
    *(uint8_t*)0x7fff001fee4d = t782;
    *(uint8_t*)0x7fff001fee4c = t783;
    *(uint8_t*)0x7fff001fee4b = t784;
    *(uint8_t*)0x7fff001fee4a = t785;
    *(uint8_t*)0x7fff001fee49 = t786;
    *(uint64_t*)0x7fff001fee48 = v12099;

    // 0x141505346: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t787;
    *(uint8_t*)0x7fff001fee76 = t788;
    *(uint8_t*)0x7fff001fee75 = t789;
    *(uint8_t*)0x7fff001fee74 = t790;
    *(uint8_t*)0x7fff001fee73 = t791;
    *(uint8_t*)0x7fff001fee72 = t792;
    *(uint8_t*)0x7fff001fee71 = t793;
    *(uint64_t*)0x7fff001fee70 = v12287;

    // 0x141505456: mov qword ptr [r12 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t794;
    *(uint8_t*)0x7fff001fee8e = t795;
    *(uint8_t*)0x7fff001fee8d = t796;
    *(uint8_t*)0x7fff001fee8c = t797;
    *(uint8_t*)0x7fff001fee8b = t798;
    *(uint8_t*)0x7fff001fee8a = t799;
    *(uint8_t*)0x7fff001fee89 = t800;
    *(uint64_t*)0x7fff001fee88 = v12591;

    // 0x141505481: mov qword ptr [r12 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v12633;

    // 0x1415054c4: mov qword ptr [r12 + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t801;
    *(uint8_t*)0x7fff001fef3e = t802;
    *(uint8_t*)0x7fff001fef3d = t803;
    *(uint8_t*)0x7fff001fef3c = t804;
    *(uint8_t*)0x7fff001fef3b = t805;
    *(uint8_t*)0x7fff001fef3a = t806;
    *(uint8_t*)0x7fff001fef39 = t807;
    *(uint64_t*)0x7fff001fef38 = v12716;

    // 0x1415054d2: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t808;
    *(uint8_t*)0x7fff001fefb6 = t809;
    *(uint8_t*)0x7fff001fefb5 = t810;
    *(uint8_t*)0x7fff001fefb4 = t811;
    *(uint8_t*)0x7fff001fefb3 = t812;
    *(uint8_t*)0x7fff001fefb2 = t813;
    *(uint8_t*)0x7fff001fefb1 = t814;
    *(uint64_t*)0x7fff001fefb0 = v12743;

    // 0x141505500: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t815;
    *(uint8_t*)0x7fff001fefde = t816;
    *(uint8_t*)0x7fff001fefdd = t817;
    *(uint8_t*)0x7fff001fefdc = t818;
    *(uint8_t*)0x7fff001fefdb = t819;
    *(uint8_t*)0x7fff001fefda = t820;
    *(uint8_t*)0x7fff001fefd9 = t821;
    *(uint64_t*)0x7fff001fefd8 = v12786;

    // 0x140399c28: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x9c;
    *(uint64_t*)0x7fff001feff8 = 0x140399c2c;

    // 0x14027be43: cmp r8, 8
    *(bytes<0>*)<sym> = t822;

    // 0x14027be49: test cl, 7
    *(bytes<0>*)<sym> = t823;

    // 0x14027be93: cmp rax, qword ptr [rcx + rdx]
    *(bytes<0>*)<sym> = 0xfb74b6ffd8086317;

    // 0x14027befe: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x166308d8ffb674fc;

    // 0x140399c34: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x9c;
    *(uint64_t*)0x7fff001fee38 = 0x140399c39;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee48 = v13033;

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
    *(uint8_t*)0x7fff001fee77 = t824;
    *(uint8_t*)0x7fff001fee76 = t825;
    *(uint8_t*)0x7fff001fee75 = t826;
    *(uint8_t*)0x7fff001fee74 = t827;
    *(uint8_t*)0x7fff001fee73 = t828;
    *(uint8_t*)0x7fff001fee72 = t829;
    *(uint8_t*)0x7fff001fee71 = t830;
    *(uint64_t*)0x7fff001fee70 = v12903;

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
    *(uint8_t*)0x7fff001fee8f = t831;
    *(uint8_t*)0x7fff001fee8e = t832;
    *(uint8_t*)0x7fff001fee8d = t833;
    *(uint8_t*)0x7fff001fee8c = t834;
    *(uint8_t*)0x7fff001fee8b = t835;
    *(uint8_t*)0x7fff001fee8a = t836;
    *(uint8_t*)0x7fff001fee89 = t837;
    *(uint64_t*)0x7fff001fee88 = v12907;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t838;
    *(uint8_t*)0x7fff001fee96 = t839;
    *(uint8_t*)0x7fff001fee95 = t840;
    *(uint8_t*)0x7fff001fee94 = t841;
    *(uint8_t*)0x7fff001fee93 = t842;
    *(uint8_t*)0x7fff001fee92 = t843;
    *(uint8_t*)0x7fff001fee91 = t844;
    *(uint64_t*)0x7fff001fee90 = v12909;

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
    *(uint8_t*)0x7fff001feecf = t845;
    *(uint8_t*)0x7fff001feece = t846;
    *(uint8_t*)0x7fff001feecd = t847;
    *(uint8_t*)0x7fff001feecc = t848;
    *(uint8_t*)0x7fff001feecb = t849;
    *(uint8_t*)0x7fff001feeca = t850;
    *(uint8_t*)0x7fff001feec9 = t851;
    *(uint64_t*)0x7fff001feec8 = v12917;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v13051;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v13268;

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
    *(uint64_t*)0x7fff001fee30 = v13282;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v13316;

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
    *(uint64_t*)0x7fff001fee28 = v13329;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t852;
    *(uint8_t*)0x7fff001fee26 = t853;
    *(uint8_t*)0x7fff001fee25 = t854;
    *(uint8_t*)0x7fff001fee24 = t855;
    *(uint8_t*)0x7fff001fee23 = t856;
    *(uint8_t*)0x7fff001fee22 = t857;
    *(uint8_t*)0x7fff001fee21 = t858;
    *(uint64_t*)0x7fff001fee20 = v12947;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v13391;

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
    *(uint8_t*)0x7fff001fef2f = t859;
    *(uint8_t*)0x7fff001fef2e = t860;
    *(uint8_t*)0x7fff001fef2d = t861;
    *(uint8_t*)0x7fff001fef2c = t862;
    *(uint8_t*)0x7fff001fef2b = t863;
    *(uint8_t*)0x7fff001fef2a = t864;
    *(uint8_t*)0x7fff001fef29 = t865;
    *(uint64_t*)0x7fff001fef28 = v13010;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v13407;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t866;
    *(uint8_t*)0x7fff001fef3e = t867;
    *(uint8_t*)0x7fff001fef3d = t868;
    *(uint8_t*)0x7fff001fef3c = t869;
    *(uint8_t*)0x7fff001fef3b = t870;
    *(uint8_t*)0x7fff001fef3a = t871;
    *(uint8_t*)0x7fff001fef39 = t872;
    *(uint64_t*)0x7fff001fef38 = v12931;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t873;
    *(uint8_t*)0x7fff001fef46 = t874;
    *(uint8_t*)0x7fff001fef45 = t875;
    *(uint8_t*)0x7fff001fef44 = t876;
    *(uint8_t*)0x7fff001fef43 = t877;
    *(uint8_t*)0x7fff001fef42 = t878;
    *(uint8_t*)0x7fff001fef41 = t879;
    *(uint64_t*)0x7fff001fef40 = v12933;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v12935;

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
    *(uint8_t*)0x7fff001fef67 = t880;
    *(uint8_t*)0x7fff001fef66 = t881;
    *(uint8_t*)0x7fff001fef65 = t882;
    *(uint8_t*)0x7fff001fef64 = t883;
    *(uint8_t*)0x7fff001fef63 = t884;
    *(uint8_t*)0x7fff001fef62 = t885;
    *(uint8_t*)0x7fff001fef61 = t886;
    *(uint64_t*)0x7fff001fef60 = v12939;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v12941;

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
    *(uint8_t*)0x7fff001fef97 = t887;
    *(uint8_t*)0x7fff001fef96 = t888;
    *(uint8_t*)0x7fff001fef95 = t889;
    *(uint8_t*)0x7fff001fef94 = t890;
    *(uint8_t*)0x7fff001fef93 = t891;
    *(uint8_t*)0x7fff001fef92 = t892;
    *(uint8_t*)0x7fff001fef91 = t893;
    *(uint64_t*)0x7fff001fef90 = v13404;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t894;
    *(uint8_t*)0x7fff001fef9e = t895;
    *(uint8_t*)0x7fff001fef9d = t896;
    *(uint8_t*)0x7fff001fef9c = t897;
    *(uint8_t*)0x7fff001fef9b = t898;
    *(uint8_t*)0x7fff001fef9a = t899;
    *(uint8_t*)0x7fff001fef99 = t900;
    *(uint64_t*)0x7fff001fef98 = v12949;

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
    *(uint8_t*)0x7fff001fefb7 = t901;
    *(uint8_t*)0x7fff001fefb6 = t902;
    *(uint8_t*)0x7fff001fefb5 = t903;
    *(uint8_t*)0x7fff001fefb4 = t904;
    *(uint8_t*)0x7fff001fefb3 = t905;
    *(uint8_t*)0x7fff001fefb2 = t906;
    *(uint8_t*)0x7fff001fefb1 = t907;
    *(uint64_t*)0x7fff001fefb0 = v12975;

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

    // 0x140399c43: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v13678;

    // 0x1410306b0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v13711;

    // 0x1410306be: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v13730;

    // 0x1410306d3: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v13745;

    // 0x1400b4227: push rbp
    *(uint8_t*)0x7fff001fee37 = t880;
    *(uint8_t*)0x7fff001fee36 = t881;
    *(uint8_t*)0x7fff001fee35 = t882;
    *(uint8_t*)0x7fff001fee34 = t883;
    *(uint8_t*)0x7fff001fee33 = t884;
    *(uint8_t*)0x7fff001fee32 = t885;
    *(uint8_t*)0x7fff001fee31 = t886;
    *(uint64_t*)0x7fff001fee30 = v12939;

    // 0x1400b423a: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v13806;

    // 0x1400b4246: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x71;
    *(uint8_t*)0x7fff001fecf6 = 0x45;
    *(uint8_t*)0x7fff001fecf5 = 0xdb;
    *(uint8_t*)0x7fff001fecf4 = 0xfc;
    *(uint8_t*)0x7fff001fecf3 = 0x6e;
    *(uint8_t*)0x7fff001fecf2 = 0xa5;
    *(uint8_t*)0x7fff001fecf1 = 0xd8;
    *(uint64_t*)0x7fff001fecf0 = v13819;

    // 0x1400b4261: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfc5fbcaa82112cd0;

    // 0x1400b4268: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v13851;

    // 0x1400b431f: mov qword ptr [rbp - 0xc0], rbx
    *(uint64_t*)0x7fff001fed70 = v13979;

    // 0x1400b4360: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v14039;

    // 0x1400b43c6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x347582fc5af6167d;

    // 0x1400b43da: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v14264;

    // 0x1400b43f9: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v14306;

    // 0x1400b440d: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v14326;

    // 0x1400b441c: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v14347;

    // 0x1400b442f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7077988f5a2f260b;

    // 0x1400b4435: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v14383;

    // 0x1400b4445: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7077988f5a2f260c;

    // 0x1400b444e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v14413;

    // 0x1400b44af: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v14520;

    // 0x1400b44bb: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t908;
    *(uint8_t*)0x7fff001fed6e = t909;
    *(uint8_t*)0x7fff001fed6d = t910;
    *(uint8_t*)0x7fff001fed6c = t911;
    *(uint8_t*)0x7fff001fed6b = t912;
    *(uint8_t*)0x7fff001fed6a = t913;
    *(uint8_t*)0x7fff001fed69 = t914;
    *(uint64_t*)0x7fff001fed68 = v14533;

    // 0x1400b44c7: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t915;
    *(uint8_t*)0x7fff001fed36 = t916;
    *(uint8_t*)0x7fff001fed35 = t917;
    *(uint8_t*)0x7fff001fed34 = t918;
    *(uint8_t*)0x7fff001fed33 = t919;
    *(uint8_t*)0x7fff001fed32 = t920;
    *(uint8_t*)0x7fff001fed31 = t921;
    *(uint64_t*)0x7fff001fed30 = v14546;

    // 0x1400b44d6: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t922;
    *(uint8_t*)0x7fff001fedee = t923;
    *(uint8_t*)0x7fff001feded = t924;
    *(uint8_t*)0x7fff001fedec = t925;
    *(uint8_t*)0x7fff001fedeb = t926;
    *(uint8_t*)0x7fff001fedea = t927;
    *(uint8_t*)0x7fff001fede9 = t928;
    *(uint64_t*)0x7fff001fede8 = v14559;

    // 0x1400b44ea: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t929;
    *(uint8_t*)0x7fff001fed0e = t930;
    *(uint8_t*)0x7fff001fed0d = t931;
    *(uint8_t*)0x7fff001fed0c = t932;
    *(uint8_t*)0x7fff001fed0b = t933;
    *(uint8_t*)0x7fff001fed0a = t934;
    *(uint8_t*)0x7fff001fed09 = t935;
    *(uint64_t*)0x7fff001fed08 = v14574;

    // 0x1400b44f9: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v14587;

    // 0x1400b4505: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t936;
    *(uint8_t*)0x7fff001fedd6 = t937;
    *(uint8_t*)0x7fff001fedd5 = t938;
    *(uint8_t*)0x7fff001fedd4 = t939;
    *(uint8_t*)0x7fff001fedd3 = t940;
    *(uint8_t*)0x7fff001fedd2 = t941;
    *(uint8_t*)0x7fff001fedd1 = t942;
    *(uint64_t*)0x7fff001fedd0 = v14600;

    // 0x1400b4511: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t943;
    *(uint8_t*)0x7fff001fed06 = t944;
    *(uint8_t*)0x7fff001fed05 = t945;
    *(uint8_t*)0x7fff001fed04 = t946;
    *(uint8_t*)0x7fff001fed03 = t947;
    *(uint8_t*)0x7fff001fed02 = t948;
    *(uint8_t*)0x7fff001fed01 = t949;
    *(uint64_t*)0x7fff001fed00 = v14613;

    // 0x1400b451c: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v14626;

    // 0x1400b453b: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v14655;

    // 0x1400b455c: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v13674;

    // 0x1400b45de: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v14796;

    // 0x1400b4669: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400b4679: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v15049;

    // 0x1400b46d9: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v15164;

    // 0x1400b46fa: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v14304;

    // 0x1400b47e7: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v15359;

    // 0x1400b4835: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x7a;
    *(uint8_t*)0x7fff001fed16 = 0x78;
    *(uint8_t*)0x7fff001fed15 = 0xb9;
    *(uint8_t*)0x7fff001fed14 = 0xcd;
    *(uint8_t*)0x7fff001fed13 = 0xc3;
    *(uint8_t*)0x7fff001fed12 = 0x56;
    *(uint8_t*)0x7fff001fed11 = 0xb7;
    *(uint64_t*)0x7fff001fed10 = v15569;

    // 0x1400b484e: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x7f;
    *(uint8_t*)0x7fff001fed2e = 0xc3;
    *(uint8_t*)0x7fff001fed2d = 0xce;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0xc7;
    *(uint8_t*)0x7fff001fed2a = 0xd2;
    *(uint8_t*)0x7fff001fed29 = 0x6c;
    *(uint64_t*)0x7fff001fed28 = v15604;

    // 0x1400b4898: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x2;
    *(uint8_t*)0x7fff001fed3e = 0x2f;
    *(uint8_t*)0x7fff001fed3d = 0x59;
    *(uint8_t*)0x7fff001fed3c = 0xab;
    *(uint8_t*)0x7fff001fed3b = 0x22;
    *(uint8_t*)0x7fff001fed3a = 0x99;
    *(uint8_t*)0x7fff001fed39 = 0x49;
    *(uint64_t*)0x7fff001fed38 = v15688;

    // 0x1400b48ac: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v15710;

    // 0x1400b49a4: mov qword ptr [r9 + rcx], r13
    *(uint64_t*)0x7fff001fedb8 = v15262;

    // 0x1400b49be: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xb0d1e65d3386681a;

    // 0x1400b49f2: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v16091;

    // 0x1400b4a03: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x36;
    *(uint8_t*)0x7fff001fed26 = 0xc0;
    *(uint8_t*)0x7fff001fed25 = 0x74;
    *(uint8_t*)0x7fff001fed24 = 0xc3;
    *(uint8_t*)0x7fff001fed23 = 0xb9;
    *(uint8_t*)0x7fff001fed22 = 0xaf;
    *(uint8_t*)0x7fff001fed21 = 0xde;
    *(uint64_t*)0x7fff001fed20 = v16120;

    // 0x1400b4a58: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v16225;

    // 0x1400b4a69: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v16247;

    // 0x1400b4a80: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v16282;

    // 0x1400b4aa6: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v16331;

    // 0x1400b4ae9: mov ecx, esi
    *(bytes<0>*)<sym> = t950;

    // 0x1400b4b15: mov ecx, esi
    *(bytes<0>*)<sym> = t951;

    // 0x1400b4b4c: mov ecx, esi
    *(bytes<0>*)<sym> = t952;

    // 0x1400b4b82: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v16577;

    // 0x1400b4bb4: mov ecx, esi
    *(bytes<0>*)<sym> = t953;

    // 0x1400b4bd3: cmp r14, rcx
    *(bytes<0>*)<sym> = t954;

    // 0x1400b4c07: mov ecx, esi
    *(bytes<0>*)<sym> = t955;

    // 0x1400b4c16: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t956;
    *(uint8_t*)0x7fff001fedee = t957;
    *(uint8_t*)0x7fff001feded = t958;
    *(uint8_t*)0x7fff001fedec = t959;
    *(uint8_t*)0x7fff001fedeb = t960;
    *(uint8_t*)0x7fff001fedea = t961;
    *(uint8_t*)0x7fff001fede9 = t962;
    *(uint64_t*)0x7fff001fede8 = v16754;

    // 0x1400b4c84: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v16698;

    // 0x1400b4cc7: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v17000;

    // 0x1400b4ce2: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v17041;

    // 0x1400b4d2f: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v17142;

    // 0x1400b4d48: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t963;
    *(uint8_t*)0x7fff001fedd6 = t964;
    *(uint8_t*)0x7fff001fedd5 = t965;
    *(uint8_t*)0x7fff001fedd4 = t966;
    *(uint8_t*)0x7fff001fedd3 = t967;
    *(uint8_t*)0x7fff001fedd2 = t968;
    *(uint8_t*)0x7fff001fedd1 = t969;
    *(uint64_t*)0x7fff001fedd0 = v17177;

    // 0x1400b4e15: mov r13d, r10d
    *(bytes<0>*)<sym> = t970;

    // 0x1400b4e18: sub r13d, r12d
    *(bytes<0>*)<sym> = t971;

    // 0x1400b4e1b: add r13d, 0x174f7b65
    *(bytes<0>*)<sym> = t972;

    // 0x1400b4e66: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x7f6e51e3d6caf499;

    // 0x1400b4ef2: sub edx, eax
    *(bytes<0>*)<sym> = t973;

    // 0x1400b4ef4: add edx, 0x75cdb62a
    *(bytes<0>*)<sym> = t974;

    // 0x1400b4f6e: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t975;
    *(uint8_t*)0x7fff001fedfe = t976;
    *(uint8_t*)0x7fff001fedfd = t977;
    *(uint8_t*)0x7fff001fedfc = t978;
    *(uint8_t*)0x7fff001fedfb = t979;
    *(uint8_t*)0x7fff001fedfa = t980;
    *(uint8_t*)0x7fff001fedf9 = t981;
    *(uint64_t*)0x7fff001fedf8 = v17864;

    // 0x1400b4f9f: cmp eax, esi
    *(bytes<0>*)<sym> = 0xf84ea888;

    // 0x1400b4fa7: cmp edi, eax
    *(bytes<0>*)<sym> = 0x1;

    // 0x1400b4fcd: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x2cccca1;

    // 0x1400b4fd5: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x2cccca1;

    // 0x1400b4fe6: cmp esi, edi
    *(bytes<0>*)<sym> = 0xfd200000;

    // 0x1400b4ff1: test edx, 0x7e00001
    *(bytes<0>*)<sym> = 0x5200000;

    // 0x1400b51e1: cmp esi, edx
    *(bytes<0>*)<sym> = 0xffffc23d;

    // 0x1400b5206: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0xffffff60;

    // 0x1400b5214: mov qword ptr [r10], r15
    *(uint8_t*)0x7fff001fee47 = 0x3b;
    *(uint8_t*)0x7fff001fee46 = 0xc9;
    *(uint8_t*)0x7fff001fee45 = 0xde;
    *(uint8_t*)0x7fff001fee44 = 0x5b;
    *(uint8_t*)0x7fff001fee43 = 0xd1;
    *(uint8_t*)0x7fff001fee42 = 0xe5;
    *(uint8_t*)0x7fff001fee41 = 0x8d;
    *(uint64_t*)0x7fff001fee40 = v18767;

    // 0x1400b521b: mov qword ptr [r10 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0xe9;
    *(uint8_t*)0x7fff001fee4e = 0x9c;
    *(uint8_t*)0x7fff001fee4d = 0xf7;
    *(uint8_t*)0x7fff001fee4c = 0x27;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x49;
    *(uint8_t*)0x7fff001fee49 = 0x8b;
    *(uint64_t*)0x7fff001fee48 = v18780;

    // 0x1400b5223: mov qword ptr [r10 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t982;
    *(uint8_t*)0x7fff001fee76 = t983;
    *(uint8_t*)0x7fff001fee75 = t984;
    *(uint8_t*)0x7fff001fee74 = t985;
    *(uint8_t*)0x7fff001fee73 = t986;
    *(uint8_t*)0x7fff001fee72 = t987;
    *(uint8_t*)0x7fff001fee71 = t988;
    *(uint64_t*)0x7fff001fee70 = v18793;

    // 0x1400b522b: mov qword ptr [r10 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t989;
    *(uint8_t*)0x7fff001fee8e = t990;
    *(uint8_t*)0x7fff001fee8d = t991;
    *(uint8_t*)0x7fff001fee8c = t992;
    *(uint8_t*)0x7fff001fee8b = t993;
    *(uint8_t*)0x7fff001fee8a = t994;
    *(uint8_t*)0x7fff001fee89 = t995;
    *(uint64_t*)0x7fff001fee88 = v18806;

    // 0x1400b522f: mov qword ptr [r10 + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = t996;
    *(uint8_t*)0x7fff001fef2e = t997;
    *(uint8_t*)0x7fff001fef2d = t998;
    *(uint8_t*)0x7fff001fef2c = t999;
    *(uint8_t*)0x7fff001fef2b = t1000;
    *(uint8_t*)0x7fff001fef2a = t1001;
    *(uint8_t*)0x7fff001fef29 = t1002;
    *(uint64_t*)0x7fff001fef28 = v18226;

    // 0x1400b5236: mov qword ptr [r10 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x50;
    *(uint8_t*)0x7fff001fef36 = 0xac;
    *(uint8_t*)0x7fff001fef35 = 0xbd;
    *(uint8_t*)0x7fff001fef34 = 0xb9;
    *(uint8_t*)0x7fff001fef33 = 0xcb;
    *(uint8_t*)0x7fff001fef32 = 0x5e;
    *(uint8_t*)0x7fff001fef31 = 0xf6;
    *(uint64_t*)0x7fff001fef30 = v18572;

    // 0x1400b523d: mov qword ptr [r10 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t1003;
    *(uint8_t*)0x7fff001fefb6 = t1004;
    *(uint8_t*)0x7fff001fefb5 = t1005;
    *(uint8_t*)0x7fff001fefb4 = t1006;
    *(uint8_t*)0x7fff001fefb3 = t1007;
    *(uint8_t*)0x7fff001fefb2 = t1008;
    *(uint8_t*)0x7fff001fefb1 = t1009;
    *(uint64_t*)0x7fff001fefb0 = v18596;

    // 0x1400b524a: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0xa0;

    // 0x1400b5318: mov qword ptr [r10 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x33;
    *(uint8_t*)0x7fff001fefde = 0x16;
    *(uint8_t*)0x7fff001fefdd = 0x7a;
    *(uint8_t*)0x7fff001fefdc = 0x58;
    *(uint8_t*)0x7fff001fefdb = 0x21;
    *(uint8_t*)0x7fff001fefda = 0x85;
    *(uint8_t*)0x7fff001fefd9 = 0xa3;
    *(uint64_t*)0x7fff001fefd8 = v19090;

    // 0x1400b536e: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x3f;
    *(uint8_t*)0x7fff001fefe6 = 0xf5;
    *(uint8_t*)0x7fff001fefe5 = 0xcb;
    *(uint8_t*)0x7fff001fefe4 = 0xe8;
    *(uint8_t*)0x7fff001fefe3 = 0x60;
    *(uint8_t*)0x7fff001fefe2 = 0x12;
    *(uint8_t*)0x7fff001fefe1 = 0x61;
    *(uint64_t*)0x7fff001fefe0 = v19193;

    // 0x1415044c5: push rbp
    *(uint8_t*)0x7fff001fee37 = t1010;
    *(uint8_t*)0x7fff001fee36 = t1011;
    *(uint8_t*)0x7fff001fee35 = t1012;
    *(uint8_t*)0x7fff001fee34 = t1013;
    *(uint8_t*)0x7fff001fee33 = t1014;
    *(uint8_t*)0x7fff001fee32 = t1015;
    *(uint8_t*)0x7fff001fee31 = t1016;
    *(uint64_t*)0x7fff001fee30 = v19424;

    // 0x1415044d4: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x3b;
    *(uint8_t*)0x7fff001fed9e = 0xc9;
    *(uint8_t*)0x7fff001fed9d = 0xde;
    *(uint8_t*)0x7fff001fed9c = 0x5b;
    *(uint8_t*)0x7fff001fed9b = 0xd1;
    *(uint8_t*)0x7fff001fed9a = 0xe5;
    *(uint8_t*)0x7fff001fed99 = 0x8d;
    *(uint64_t*)0x7fff001fed98 = v19451;

    // 0x1415044e0: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xe9;
    *(uint8_t*)0x7fff001fee0e = 0x9c;
    *(uint8_t*)0x7fff001fee0d = 0xf7;
    *(uint8_t*)0x7fff001fee0c = 0x27;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x49;
    *(uint8_t*)0x7fff001fee09 = 0x8b;
    *(uint64_t*)0x7fff001fee08 = v19464;

    // 0x1415044e9: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t1017;
    *(uint8_t*)0x7fff001fed4e = t1018;
    *(uint8_t*)0x7fff001fed4d = t1019;
    *(uint8_t*)0x7fff001fed4c = t1020;
    *(uint8_t*)0x7fff001fed4b = t1021;
    *(uint8_t*)0x7fff001fed4a = t1022;
    *(uint8_t*)0x7fff001fed49 = t1023;
    *(uint64_t*)0x7fff001fed48 = v19477;

    // 0x1415044f5: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t1024;
    *(uint8_t*)0x7fff001fedb6 = t1025;
    *(uint8_t*)0x7fff001fedb5 = t1026;
    *(uint8_t*)0x7fff001fedb4 = t1027;
    *(uint8_t*)0x7fff001fedb3 = t1028;
    *(uint8_t*)0x7fff001fedb2 = t1029;
    *(uint8_t*)0x7fff001fedb1 = t1030;
    *(uint64_t*)0x7fff001fedb0 = v19490;

    // 0x141504522: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe61536b04027f74b;

    // 0x141504529: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v19533;

    // 0x14150453c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe61536b04027f74c;

    // 0x141504543: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v19563;

    // 0x14150456c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v19606;

    // 0x141504582: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x50;
    *(uint8_t*)0x7fff001feda6 = 0xac;
    *(uint8_t*)0x7fff001feda5 = 0xbd;
    *(uint8_t*)0x7fff001feda4 = 0xb9;
    *(uint8_t*)0x7fff001feda3 = 0xcb;
    *(uint8_t*)0x7fff001feda2 = 0x5e;
    *(uint8_t*)0x7fff001feda1 = 0xf6;
    *(uint64_t*)0x7fff001feda0 = v19639;

    // 0x141504591: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t1031;
    *(uint8_t*)0x7fff001fed46 = t1032;
    *(uint8_t*)0x7fff001fed45 = t1033;
    *(uint8_t*)0x7fff001fed44 = t1034;
    *(uint8_t*)0x7fff001fed43 = t1035;
    *(uint8_t*)0x7fff001fed42 = t1036;
    *(uint8_t*)0x7fff001fed41 = t1037;
    *(uint64_t*)0x7fff001fed40 = v19652;

    // 0x1415045a0: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t1038;
    *(uint8_t*)0x7fff001fed56 = t1039;
    *(uint8_t*)0x7fff001fed55 = t1040;
    *(uint8_t*)0x7fff001fed54 = t1041;
    *(uint8_t*)0x7fff001fed53 = t1042;
    *(uint8_t*)0x7fff001fed52 = t1043;
    *(uint8_t*)0x7fff001fed51 = t1044;
    *(uint64_t*)0x7fff001fed50 = v19665;

    // 0x1415045d6: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x33;
    *(uint8_t*)0x7fff001fee06 = 0x16;
    *(uint8_t*)0x7fff001fee05 = 0x7a;
    *(uint8_t*)0x7fff001fee04 = 0x58;
    *(uint8_t*)0x7fff001fee03 = 0x21;
    *(uint8_t*)0x7fff001fee02 = 0x85;
    *(uint8_t*)0x7fff001fee01 = 0xa3;
    *(uint64_t*)0x7fff001fee00 = v19505;

    // 0x14150468e: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x3d;
    *(uint64_t*)0x7fff001fedf0 = v19503;

    // 0x1415046e8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415047ed: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v20325;

    // 0x141504835: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x96989cc8ec1d2d34;

    // 0x141504848: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v20441;

    // 0x14150487d: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v19414;

    // 0x14150490d: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v20675;

    // 0x141504924: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v20589;

    // 0x141504963: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v20783;

    // 0x1415049af: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf4cb9ca484611694;

    // 0x1415049b5: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v20889;

    // 0x1415049c7: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v20906;

    // 0x1415049eb: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd8e3aa3f6b17b394;

    // 0x1415049f1: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v20967;

    // 0x141504acb: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x34;
    *(uint8_t*)0x7fff001fed86 = 0xd6;
    *(uint8_t*)0x7fff001fed85 = 0x66;
    *(uint8_t*)0x7fff001fed84 = 0x65;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x4e;
    *(uint8_t*)0x7fff001fed81 = 0xa8;
    *(uint64_t*)0x7fff001fed80 = v21150;

    // 0x141504b59: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf5f03e0e34a00412;

    // 0x141504b8a: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xa1;
    *(uint8_t*)0x7fff001fedbe = 0xa3;
    *(uint8_t*)0x7fff001fedbd = 0x73;
    *(uint8_t*)0x7fff001fedbc = 0x57;
    *(uint8_t*)0x7fff001fedbb = 0xad;
    *(uint8_t*)0x7fff001fedba = 0xc1;
    *(uint8_t*)0x7fff001fedb9 = 0xf7;
    *(uint64_t*)0x7fff001fedb8 = v21426;

    // 0x141504bf5: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xa7cc23dab24e8534;

    // 0x141504c2f: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v21569;

    // 0x141504cc6: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x1;
    *(uint8_t*)0x7fff001fee23 = 0x40;
    *(uint8_t*)0x7fff001fee22 = 0x11;
    *(uint8_t*)0x7fff001fee21 = 0xb5;
    *(uint64_t*)0x7fff001fee20 = v21807;

    // 0x141504cd2: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v21830;

    // 0x141504d06: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v21894;

    // 0x141504de3: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v21411;

    // 0x141504e1a: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v22195;

    // 0x141504e29: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v22226;

    // 0x141504e4e: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v22272;

    // 0x141504e99: mov qword ptr [rcx + r11], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x11;
    *(uint8_t*)0x7fff001feda9 = 0xb5;
    *(uint64_t*)0x7fff001feda8 = v22348;

    // 0x141504eb6: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1441aed17dd515e6;

    // 0x141504eed: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v22453;

    // 0x141504efb: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x6e;
    *(uint8_t*)0x7fff001fedd6 = 0xda;
    *(uint8_t*)0x7fff001fedd5 = 0x5e;
    *(uint8_t*)0x7fff001fedd4 = 0x35;
    *(uint8_t*)0x7fff001fedd3 = 0x60;
    *(uint8_t*)0x7fff001fedd2 = 0x58;
    *(uint8_t*)0x7fff001fedd1 = 0x5b;
    *(uint64_t*)0x7fff001fedd0 = v22482;

    // 0x141504f03: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v22289;

    // 0x141504f22: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v22535;

    // 0x141504f76: mov ecx, edx
    *(bytes<0>*)<sym> = t1045;

    // 0x141504fa5: mov ecx, r8d
    *(bytes<0>*)<sym> = t1046;

    // 0x141504fe5: mov ecx, esi
    *(bytes<0>*)<sym> = t1047;
```
