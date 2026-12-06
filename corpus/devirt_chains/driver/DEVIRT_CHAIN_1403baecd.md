# Devirtualized pseudocode — chain driver_1403baecd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403baecd` |
| seed | `0x4db383543d16682b` |
| insns_emulated | `4000` |
| expected_insns | `2759` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14197376e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3536 |
| raw mem_writes | 3498 |
| stmts after lifting | 7034 |
| constant-only writes before fold | 4607 |
| constant-only writes after fold  | 4607 |
| byte-stores coalesced | 361 |
| stmts killed by DCE | 3735 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xfd
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0xfffffffffffffd18
   rsp = 0x7fff001fed18
   rip = 0x141973771
```

## CSE common sub-expressions

```
    t1 = (v3749 ^ v3202)
    t2 = (v3753 * v3202)
    t3 = (v3764 >> 0x3c)
    t4 = (v3773 >> 0x20)
    t5 = (v3775 >> (zext<64>(extract<7:0>(v3766)) & 0x3f))
    t6 = (v3782 ^ v3760)
    t7 = (v3798 * v3202)
    t8 = (v3811 ^ v3809)
    t9 = (v3813 * v3809)
   t10 = (v3824 >> 0x3c)
   t11 = (v3833 >> 0x20)
   t12 = (v3835 >> (zext<64>(extract<7:0>(v3826)) & 0x3f))
   t13 = (v3842 ^ v3820)
   t14 = (v3849 * v3809)
   t15 = (v3856 ^ v3805)
   t16 = concat(0x0, ((v3893 == 1) ? 0x1 : 0x0))
   t17 = (v3751 ^ v3897)
   t18 = (v3912 * v3897)
   t19 = (v3923 >> 0x3c)
   t20 = (v3932 >> 0x20)
   t21 = (v3934 >> (zext<64>(extract<7:0>(v3925)) & 0x3f))
   t22 = (v3941 ^ v3919)
   t23 = (v3948 * v3897)
   t24 = (v3955 ^ v3805)
   t25 = concat(0x0, ((v3999 == 1) ? 0x1 : 0x0))
   t26 = (v4005 ^ v4003)
   t27 = (v4007 * v4003)
   t28 = (v4018 >> 0x3c)
   t29 = (v4027 >> 0x20)
   t30 = (v4029 >> (zext<64>(extract<7:0>(v4020)) & 0x3f))
   t31 = (v4036 ^ v4014)
   t32 = (v4043 * v4003)
   t33 = (v4050 ^ v3805)
   t34 = concat(0x0, ((v4069 == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v4075)
   t36 = (v9647 * v4384)
   t37 = (v9655 ^ v9653)
   t38 = (v9659 * v9653)
   t39 = (v9670 >> 0x3c)
   t40 = (v9679 >> 0x20)
   t41 = (v9681 >> (zext<64>(extract<7:0>(v9672)) & 0x3f))
   t42 = (v9697 ^ v9695)
   t43 = (v9699 * v9695)
   t44 = (v9710 >> 0x3c)
   t45 = (v9719 >> 0x20)
   t46 = (v9721 >> (zext<64>(extract<7:0>(v9712)) & 0x3f))
   t47 = (v9688 ^ v9666)
   t48 = (v9735 * v9653)
   t49 = (v9728 ^ v9706)
   t50 = (v9746 * v9695)
   t51 = (v9759 ^ v9757)
   t52 = (v9761 * v9757)
   t53 = (v9772 >> 0x3c)
   t54 = (v9781 >> 0x20)
   t55 = (v9783 >> (zext<64>(extract<7:0>(v9774)) & 0x3f))
   t56 = (v9790 ^ v9768)
   t57 = (v9797 * v9757)
   t58 = (v9804 ^ v9753)
   t59 = (v9817 ^ v9815)
   t60 = (v9830 * v9815)
   t61 = (v9841 >> 0x3c)
   t62 = (v9850 >> 0x20)
   t63 = (v9852 >> (zext<64>(extract<7:0>(v9843)) & 0x3f))
   t64 = (v9866 ^ v9808)
   t65 = (v9859 ^ v9837)
   t66 = (v9875 * v9815)
   t67 = (v9882 ^ v9753)
   t68 = (v9893 ^ v9886)
   t69 = (v9742 ^ v9753)
   t70 = (v9920 + v9902)
   t71 = (v9895 | v9868)
   t72 = concat(0x0, ((v9942 == 1) ? 0x1 : 0x0))
   t73 = (v9948 ^ v9946)
   t74 = (v9950 * v9946)
   t75 = (v9961 >> 0x3c)
   t76 = (v9970 >> 0x20)
   t77 = (v9972 >> (zext<64>(extract<7:0>(v9963)) & 0x3f))
   t78 = (v9979 ^ v9957)
   t79 = (v9986 * v9946)
   t80 = (v9993 ^ v9753)
   t81 = concat(0x0, ((v10019 == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v10074)
   t83 = (v9922 * v10075)
   t84 = (v10115 - v10111)
   t85 = (v10117 + 0x6e541)
   t86 = (v10135 + v10111)
   t87 = (v10104 - v10139)
   t88 = (v10155 + v10147)
   t89 = (v10167 ^ v10165)
   t90 = (v10169 * v10165)
   t91 = (v10180 >> 0x3c)
   t92 = (v10189 >> 0x20)
   t93 = (v10191 >> (zext<64>(extract<7:0>(v10182)) & 0x3f))
   t94 = (v10198 ^ v10176)
   t95 = (v10205 * v10165)
   t96 = (v10212 ^ v3805)
   t97 = (v10242 - v10240)
   t98 = (v10258 - v10139)
   t99 = (v10284 + v10276)
  t100 = (v10363 - v10139)
  t101 = (v10401 + v10393)
  t102 = (v10240 + v4332)
  t103 = (v10435 + v10427)
  t104 = (v10477 * v10479)
  t105 = (v10481 - v10470)
  t106 = (v10485 + v10493)
  t107 = (v10503 + v10470)
  t108 = (v10479 - v10515)
  t109 = (v10618 + v10493)
  t110 = (v11196 & v4345)
  t111 = (v11221 * v11214)
  t112 = (v11282 - v11263)
  t113 = (v11223 + v11284)
  t114 = (v11730 + v11722)
  t115 = (v11763 * v11765)
  t116 = (v11767 - v11771)
  t117 = (v11765 - v11771)
  t118 = (v11787 - v11783)
  t119 = (v11783 + v11771)
  t120 = (v12702 * v3751)
  t121 = (v12725 - v12727)
  t122 = (v12743 | v12737)
  t123 = (v12758 * v12754)
  t124 = (v12760 + v9657)
  t125 = (v12772 * v12752)
  t126 = (v12778 * v12754)
  t127 = (v12780 + v12774)
  t128 = (v12839 - v12837)
  t129 = (v12841 - v12830)
  t130 = (v12859 + v12857)
  t131 = (v12883 + v12869)
  t132 = (v12739 + v12727)
  t133 = (v12918 - v12910)
  t134 = (v12934 - v12932)
  t135 = (v12944 + v12936)
  t136 = (v12954 - v12932)
  t137 = (v12978 + v12970)
  t138 = (v12910 + v4332)
  t139 = (v13012 + v13004)
  t140 = (v13047 * v12745)
  t141 = (v13049 * v13055)
  t142 = (v13061 + v13057)
  t143 = (v13083 + v13075)
  t144 = (v13107 + v13105)
  t145 = (v13129 + v13121)
  t146 = (v13051 + v4371)
  t147 = (v13183 + v13175)
  t148 = (v13185 + v12517)
  t149 = (v13240 ^ v13238)
  t150 = concat(0x0, (((~(v13260) & ~(v13264)) == 1) ? 0x1 : 0x0))
  t151 = concat(0x0, (((~(v13292) & ~(v13296)) == 1) ? 0x1 : 0x0))
  t152 = concat(0x0, ((v13306 == 1) ? 0x1 : 0x0))
  t153 = (v13316 | v13266)
  t154 = (v13242 + v13236)
  t155 = (v13355 - v13347)
  t156 = (v13365 + v13357)
  t157 = (v13367 * v13329)
  t158 = (v13375 + v13347)
  t159 = (v13387 ^ v13312)
  t160 = (v13396 ^ v13312)
  t161 = (v13398 - v13389)
  t162 = (v13415 + v13407)
  t163 = (v13417 * v13300)
  t164 = (v13442 ^ v13405)
  t165 = (v13425 + v13389)
  t166 = (v13444 - v13451)
  t167 = (v13467 + v13459)
  t168 = (v13469 * v13266)
  t169 = concat(0x0, (((~(v13492) & ~(v13496)) == 1) ? 0x1 : 0x0))
  t170 = (v13511 ^ v13405)
  t171 = (v13513 - v13451)
  t172 = (v13533 - v13477)
  t173 = (v13549 + v13541)
  t174 = (v13551 * v13498)
  t175 = (v13451 + v13236)
  t176 = (v13565 + v13477)
  t177 = (v13573 + v13561)
  t178 = (v13625 ^ v13520)
  t179 = (v13268 + v13627)
  t180 = (v13636 - v13634)
  t181 = (v13638 + v13646)
  t182 = (v13659 * v13429)
  t183 = (v14014 ^ v14016)
  t184 = (v13627 + v13661)
  t185 = (v14018 - v14025)
  t186 = (v13638 - v13661)
  t187 = (v14041 + v13996)
  t188 = (v14049 * v14057)
  t189 = (v14033 - v14059)
  t190 = (v14071 + v14063)
  t191 = (v13661 + v13634)
  t192 = (v14081 + v14059)
  t193 = (v14097 + v14089)
  t194 = (v14073 * v13498)
  t195 = (v14099 + v14107)
  t196 = zext<?>(v14705)
  t197 = concat(extract<63:8>(v14706), ((((~(v13292) & ~(v13296)) == 1) ? 0x1 : 0x0) & extract<7:0>(v14016)))
  t198 = zext<?>(v14726)
  t199 = (v14717 * v14727)
  t200 = (v14947 - v14939)
  t201 = (v14957 + v14949)
  t202 = zext<?>(v15170)
  t203 = concat(extract<63:8>(v15171), (extract<7:0>(v14016) & (((~(v13260) & ~(v13264)) == 1) ? 0x1 : 0x0)))
  t204 = (v15180 - v14979)
  t205 = zext<?>(v15191)
  t206 = (v15182 * v15192)
  t207 = (v15395 - v14979)
  t208 = (v15397 - v15205)
  t209 = (v15435 + v15416)
  t210 = (v15445 * v15447)
  t211 = (v15455 ^ v15453)
  t212 = (v15457 * v15453)
  t213 = (v15468 >> 0x3c)
  t214 = (v15477 >> 0x20)
  t215 = (v15479 >> (zext<64>(extract<7:0>(v15470)) & 0x3f))
  t216 = (v15495 ^ v15493)
  t217 = (v15497 * v15493)
  t218 = (v15508 >> 0x3c)
  t219 = (v15517 >> 0x20)
  t220 = (v15519 >> (zext<64>(extract<7:0>(v15510)) & 0x3f))
  t221 = (v15486 ^ v15464)
  t222 = (v15533 * v15453)
  t223 = (v15526 ^ v15504)
  t224 = (v15544 * v15493)
  t225 = (v15551 ^ v15540)
  t226 = (v15562 ^ v15555)
  t227 = (v15573 ^ v15571)
  t228 = (v15575 * v15571)
  t229 = (v15586 >> 0x3c)
  t230 = (v15595 >> 0x20)
  t231 = (v15597 >> (zext<64>(extract<7:0>(v15588)) & 0x3f))
  t232 = (v15604 ^ v15582)
  t233 = (v15611 * v15571)
  t234 = (v15618 ^ v15540)
  t235 = (v15629 ^ v15622)
  t236 = (v15640 ^ v15638)
  t237 = (v15642 * v15638)
  t238 = (v15653 >> 0x3c)
  t239 = (v15662 >> 0x20)
  t240 = (v15664 >> (zext<64>(extract<7:0>(v15655)) & 0x3f))
  t241 = (v15631 | v15564)
  t242 = (v15671 ^ v15649)
  t243 = (v15685 * v15638)
  t244 = (v15692 ^ v15540)
  t245 = (v15703 ^ v15696)
  t246 = zext<?>(v15718)
  t247 = concat(extract<63:8>(v15719), ((((~(v13492) & ~(v13496)) == 1) ? 0x1 : 0x0) & extract<7:0>(v14016)))
  t248 = (v15728 + v14979)
  t249 = (v15738 - v15730)
  t250 = zext<?>(v15749)
  t251 = (v15740 * v15750)
  t252 = (v15705 | v15678)
  t253 = concat(0x0, ((v15779 == 1) ? 0x1 : 0x0))
  t254 = zext<?>(v15783)
  t255 = (v15791 - v15793)
  t256 = (v15811 - v15809)
  t257 = (v15813 * v14727)
  t258 = (v15795 - v15836)
  t259 = -(v15836)
  t260 = (v15860 - v15793)
  t261 = (v15862 + v15870)
  t262 = (v15862 + v15449)
  t263 = (v15882 ^ v15884)
  t264 = (v15886 * v15884)
  t265 = (v15897 >> 0x3c)
  t266 = (v15906 >> 0x20)
  t267 = (v15908 >> (zext<64>(extract<7:0>(v15899)) & 0x3f))
  t268 = (v15915 ^ v15893)
  t269 = (v15922 * v15884)
  t270 = (v15929 ^ v15540)
  t271 = (v15933 - v14979)
  t272 = (v15951 - v15205)
  t273 = (v15967 - v15763)
  t274 = (v15983 + v15975)
  t275 = (v15730 + v13844)
  t276 = (v15993 + v15763)
  t277 = (v16009 + v16001)
  t278 = (v15985 * v15784)
  t279 = (v16011 + v16019)
  t280 = (v16050 * v16058)
  t281 = (v16064 - v16060)
  t282 = (v16072 - v16060)
  t283 = (v16104 + v15809)
  t284 = (v15844 - v16080)
  t285 = (v16106 + v16080)
  t286 = (v16136 * v16160)
  t287 = (v16144 - v16162)
  t288 = (v16152 + v16162)
  t289 = (v16166 * v15784)
  t290 = (v16174 + v16193)
  t291 = (v16216 | v16160)
  t292 = (v16225 * v16227)
  t293 = (v16229 * v16218)
  t294 = (v16233 + v16227)
  t295 = (v16256 ^ v16258)
  t296 = zext<?>(v16267)
  t297 = concat(extract<63:8>(v16268), ~(extract<7:0>(v16258)))
  t298 = zext<?>(v16273)
  t299 = zext<?>(v16276)
  t300 = (v16277 | v13316)
  t301 = (v16284 | v16309)
  t302 = (v16327 * v16301)
  t303 = (v16340 - v16334)
  t304 = (v16348 * v16218)
  t305 = (v16364 + v16356)
  t306 = (v16376 + v16260)
  t307 = (v16394 * v14727)
  t308 = -(v16402)
  t309 = -(v16439)
  t310 = (v16447 + v13996)
  t311 = (v16455 * v16316)
  t312 = (v16408 + v16467)
  t313 = (v16427 - v16467)
  t314 = (v16497 - v16463)
  t315 = (v16527 * v16218)
  t316 = (v16535 + v16519)
  t317 = (v16547 * v16549)
  t318 = (v16551 * v16218)
  t319 = (v16559 * v16561)
  t320 = (v16563 * v16218)
  t321 = (v16567 + v16561)
  t322 = (v16555 + v16549)
  t323 = (v16803 - v16796)
  t324 = (v16318 | v16813)
  t325 = (v16815 | v16822)
  t326 = (v16833 * v16805)
  t327 = (v16840 + v16796)
  t328 = (v16863 - v16549)
  t329 = (v16796 - v16893)
  t330 = (v16901 * v16909)
  t331 = (v16865 - v16915)
  t332 = (v16295 - v16893)
  t333 = (v16893 + v16911)
  t334 = (v16931 - v16911)
  t335 = (v16951 * v16923)
  t336 = (v16939 + v16958)
  t337 = (v16941 - v16958)
  t338 = (v16923 - v16958)
  t339 = (v16970 * v16813)
  t340 = (v16962 + v16986)
  t341 = (v16978 - v16986)
  t342 = (v16998 * v16822)
  t343 = (v17006 + v16990)
  t344 = (v17057 - v17029)
  t345 = (v17077 + v17075)
  t346 = (v17029 + v13844)
  t347 = (v17103 + v17095)
  t348 = (v17079 * v16822)
  t349 = (v17105 + v17113)
  t350 = (v17138 * v16909)
  t351 = -(v17146)
  t352 = (v17158 + v17150)
  t353 = (v17180 + v17172)
  t354 = (v17182 * v15192)
  t355 = (v17172 - v17190)
  t356 = (v17202 + v17194)
  t357 = (v17224 + v17216)
  t358 = (v17226 * v16813)
  t359 = (v17216 - v17234)
  t360 = (v17246 + v17238)
  t361 = (v17248 * v16822)
  t362 = (v17260 + v17146)
  t363 = (v17276 + v17190)
  t364 = (v17292 + v17234)
  t365 = (v17300 + v17256)
  t366 = (v17316 + v17308)
  t367 = (v17318 + v16681)
  t368 = (v17548 * v17546)
  t369 = (v17554 >> 0x20)
  t370 = (v17563 >> 0x3c)
  t371 = (v17556 >> (zext<64>(extract<7:0>(v17565)) & 0x3f))
  t372 = (v17572 ^ v17550)
  t373 = (v17579 * v17546)
  t374 = (v17586 ^ v17544)
  t375 = (v17597 * v17590)
  t376 = -(v17599)
  t377 = (v21609 - v21602)
  t378 = (v21619 + v21611)
  t379 = (v21631 + v21639)
  t380 = (v21957 >> 0x3)
  t381 = (v21966 * v21955)
  t382 = (v21955 - v21959)
  t383 = (v21968 - v21959)
  t384 = (v21959 + v22085)
  t385 = (v22104 & v22095)
  t386 = (v21959 >> 0x29)
  t387 = zext<?>(v22135)
  t388 = (v22136 << 0x29)
  t389 = (v22157 | v22106)
  t390 = (v22185 - v22164)
  t391 = (v22220 - v22218)
  t392 = (v22230 + v22218)
  t393 = extract<63:56>(v2048)
  t394 = extract<55:48>(v2048)
  t395 = extract<47:40>(v2048)
  t396 = extract<39:32>(v2048)
  t397 = extract<31:24>(v2048)
  t398 = extract<23:16>(v2048)
  t399 = extract<15:8>(v2048)
  t400 = extract<63:56>(v2050)
  t401 = extract<55:48>(v2050)
  t402 = extract<47:40>(v2050)
  t403 = extract<39:32>(v2050)
  t404 = extract<31:24>(v2050)
  t405 = extract<23:16>(v2050)
  t406 = extract<15:8>(v2050)
  t407 = extract<63:56>(v2054)
  t408 = extract<55:48>(v2054)
  t409 = extract<47:40>(v2054)
  t410 = extract<39:32>(v2054)
  t411 = extract<31:24>(v2054)
  t412 = extract<23:16>(v2054)
  t413 = extract<15:8>(v2054)
  t414 = extract<63:56>(v2058)
  t415 = extract<55:48>(v2058)
  t416 = extract<47:40>(v2058)
  t417 = extract<39:32>(v2058)
  t418 = extract<31:24>(v2058)
  t419 = extract<23:16>(v2058)
  t420 = extract<15:8>(v2058)
  t421 = extract<63:56>(v2056)
  t422 = extract<55:48>(v2056)
  t423 = extract<47:40>(v2056)
  t424 = extract<39:32>(v2056)
  t425 = extract<31:24>(v2056)
  t426 = extract<23:16>(v2056)
  t427 = extract<15:8>(v2056)
  t428 = extract<63:56>(v2051)
  t429 = extract<55:48>(v2051)
  t430 = extract<47:40>(v2051)
  t431 = extract<39:32>(v2051)
  t432 = extract<31:24>(v2051)
  t433 = extract<23:16>(v2051)
  t434 = extract<15:8>(v2051)
  t435 = extract<63:56>(v2053)
  t436 = extract<55:48>(v2053)
  t437 = extract<47:40>(v2053)
  t438 = extract<39:32>(v2053)
  t439 = extract<31:24>(v2053)
  t440 = extract<23:16>(v2053)
  t441 = extract<15:8>(v2053)
  t442 = extract<63:56>(v2055)
  t443 = extract<55:48>(v2055)
  t444 = extract<47:40>(v2055)
  t445 = extract<39:32>(v2055)
  t446 = extract<31:24>(v2055)
  t447 = extract<23:16>(v2055)
  t448 = extract<15:8>(v2055)
  t449 = extract<63:56>(v2057)
  t450 = extract<55:48>(v2057)
  t451 = extract<47:40>(v2057)
  t452 = extract<39:32>(v2057)
  t453 = extract<31:24>(v2057)
  t454 = extract<23:16>(v2057)
  t455 = extract<15:8>(v2057)
  t456 = extract<63:56>(v2403)
  t457 = extract<55:48>(v2403)
  t458 = extract<47:40>(v2403)
  t459 = extract<39:32>(v2403)
  t460 = extract<31:24>(v2403)
  t461 = extract<23:16>(v2403)
  t462 = extract<15:8>(v2403)
  t463 = extract<63:56>(v2059)
  t464 = extract<55:48>(v2059)
  t465 = extract<47:40>(v2059)
  t466 = extract<39:32>(v2059)
  t467 = extract<31:24>(v2059)
  t468 = extract<23:16>(v2059)
  t469 = extract<15:8>(v2059)
  t470 = extract<63:56>(v2049)
  t471 = extract<55:48>(v2049)
  t472 = extract<47:40>(v2049)
  t473 = extract<39:32>(v2049)
  t474 = extract<31:24>(v2049)
  t475 = extract<23:16>(v2049)
  t476 = extract<15:8>(v2049)
  t477 = (v3871 - v3878)
  t478 = extract<63:56>(v3751)
  t479 = extract<55:48>(v3751)
  t480 = extract<47:40>(v3751)
  t481 = extract<39:32>(v3751)
  t482 = extract<31:24>(v3751)
  t483 = extract<23:16>(v3751)
  t484 = extract<15:8>(v3751)
  t485 = extract<63:56>(v3805)
  t486 = extract<55:48>(v3805)
  t487 = extract<47:40>(v3805)
  t488 = extract<39:32>(v3805)
  t489 = extract<31:24>(v3805)
  t490 = extract<23:16>(v3805)
  t491 = extract<15:8>(v3805)
  t492 = (v3966 - v3984)
  t493 = (v4054 - v4061)
  t494 = (extract<31:0>(v4073) & extract<31:0>(v4001))
  t495 = extract<63:56>(v4317)
  t496 = extract<55:48>(v4317)
  t497 = extract<47:40>(v4317)
  t498 = extract<39:32>(v4317)
  t499 = extract<31:24>(v4317)
  t500 = extract<23:16>(v4317)
  t501 = extract<15:8>(v4317)
  t502 = extract<63:56>(v4345)
  t503 = extract<55:48>(v4345)
  t504 = extract<47:40>(v4345)
  t505 = extract<39:32>(v4345)
  t506 = extract<31:24>(v4345)
  t507 = extract<23:16>(v4345)
  t508 = extract<15:8>(v4345)
  t509 = extract<63:56>(v4358)
  t510 = extract<55:48>(v4358)
  t511 = extract<47:40>(v4358)
  t512 = extract<39:32>(v4358)
  t513 = extract<31:24>(v4358)
  t514 = extract<23:16>(v4358)
  t515 = extract<15:8>(v4358)
  t516 = extract<63:56>(v4384)
  t517 = extract<55:48>(v4384)
  t518 = extract<47:40>(v4384)
  t519 = extract<39:32>(v4384)
  t520 = extract<31:24>(v4384)
  t521 = extract<23:16>(v4384)
  t522 = extract<15:8>(v4384)
  t523 = extract<63:56>(v4397)
  t524 = extract<55:48>(v4397)
  t525 = extract<47:40>(v4397)
  t526 = extract<39:32>(v4397)
  t527 = extract<31:24>(v4397)
  t528 = extract<23:16>(v4397)
  t529 = extract<15:8>(v4397)
  t530 = extract<63:56>(v9657)
  t531 = extract<55:48>(v9657)
  t532 = extract<47:40>(v9657)
  t533 = extract<39:32>(v9657)
  t534 = extract<31:24>(v9657)
  t535 = extract<23:16>(v9657)
  t536 = extract<15:8>(v9657)
  t537 = extract<63:56>(v9902)
  t538 = extract<55:48>(v9902)
  t539 = extract<47:40>(v9902)
  t540 = extract<39:32>(v9902)
  t541 = extract<31:24>(v9902)
  t542 = extract<23:16>(v9902)
  t543 = extract<15:8>(v9902)
  t544 = (v9997 - v10004)
  t545 = (extract<31:0>(v10021) & extract<31:0>(v9944))
  t546 = extract<63:56>(v10075)
  t547 = extract<55:48>(v10075)
  t548 = extract<47:40>(v10075)
  t549 = extract<39:32>(v10075)
  t550 = extract<31:24>(v10074)
  t551 = extract<23:16>(v10074)
  t552 = extract<15:8>(v10074)
  t553 = extract<63:56>(v10216)
  t554 = extract<55:48>(v10216)
  t555 = extract<47:40>(v10216)
  t556 = extract<39:32>(v10216)
  t557 = extract<31:24>(v10216)
  t558 = extract<23:16>(v10216)
  t559 = extract<15:8>(v10216)
  t560 = extract<63:56>(v10449)
  t561 = extract<55:48>(v10449)
  t562 = extract<47:40>(v10449)
  t563 = extract<39:32>(v10449)
  t564 = extract<31:24>(v10449)
  t565 = extract<23:16>(v10449)
  t566 = extract<15:8>(v10449)
  t567 = extract<63:56>(v10507)
  t568 = extract<55:48>(v10507)
  t569 = extract<47:40>(v10507)
  t570 = extract<39:32>(v10507)
  t571 = extract<31:24>(v10507)
  t572 = extract<23:16>(v10507)
  t573 = extract<15:8>(v10507)
  t574 = extract<63:56>(v10626)
  t575 = extract<55:48>(v10626)
  t576 = extract<47:40>(v10626)
  t577 = extract<39:32>(v10626)
  t578 = extract<31:24>(v10626)
  t579 = extract<23:16>(v10626)
  t580 = extract<15:8>(v10626)
  t581 = extract<63:56>(v11263)
  t582 = extract<55:48>(v11263)
  t583 = extract<47:40>(v11263)
  t584 = extract<39:32>(v11263)
  t585 = extract<31:24>(v11263)
  t586 = extract<23:16>(v11263)
  t587 = extract<15:8>(v11263)
  t588 = extract<63:56>(v11744)
  t589 = extract<55:48>(v11744)
  t590 = extract<47:40>(v11744)
  t591 = extract<39:32>(v11744)
  t592 = extract<31:24>(v11744)
  t593 = extract<23:16>(v11744)
  t594 = extract<15:8>(v11744)
  t595 = extract<63:56>(v11815)
  t596 = extract<55:48>(v11815)
  t597 = extract<47:40>(v11815)
  t598 = extract<39:32>(v11815)
  t599 = extract<31:24>(v11815)
  t600 = extract<23:16>(v11815)
  t601 = extract<15:8>(v11815)
  t602 = extract<63:56>(v12517)
  t603 = extract<55:48>(v12517)
  t604 = extract<47:40>(v12517)
  t605 = extract<39:32>(v12517)
  t606 = extract<31:24>(v12517)
  t607 = extract<23:16>(v12517)
  t608 = extract<15:8>(v12517)
  t609 = extract<63:56>(v12530)
  t610 = extract<55:48>(v12530)
  t611 = extract<47:40>(v12530)
  t612 = extract<39:32>(v12530)
  t613 = extract<31:24>(v12530)
  t614 = extract<23:16>(v12530)
  t615 = extract<15:8>(v12530)
  t616 = extract<63:56>(v12543)
  t617 = extract<55:48>(v12543)
  t618 = extract<47:40>(v12543)
  t619 = extract<39:32>(v12543)
  t620 = extract<31:24>(v12543)
  t621 = extract<23:16>(v12543)
  t622 = extract<15:8>(v12543)
  t623 = extract<63:56>(v12710)
  t624 = extract<55:48>(v12710)
  t625 = extract<47:40>(v12710)
  t626 = extract<39:32>(v12710)
  t627 = extract<31:24>(v12710)
  t628 = extract<23:16>(v12710)
  t629 = extract<15:8>(v12710)
  t630 = extract<63:56>(v12796)
  t631 = extract<55:48>(v12796)
  t632 = extract<47:40>(v12796)
  t633 = extract<39:32>(v12796)
  t634 = extract<31:24>(v12796)
  t635 = extract<23:16>(v12796)
  t636 = extract<15:8>(v12796)
  t637 = extract<63:56>(v12815)
  t638 = extract<55:48>(v12815)
  t639 = extract<47:40>(v12815)
  t640 = extract<39:32>(v12815)
  t641 = extract<31:24>(v12815)
  t642 = extract<23:16>(v12815)
  t643 = extract<15:8>(v12815)
  t644 = extract<63:56>(v12891)
  t645 = extract<55:48>(v12891)
  t646 = extract<47:40>(v12891)
  t647 = extract<39:32>(v12891)
  t648 = extract<31:24>(v12891)
  t649 = extract<23:16>(v12891)
  t650 = extract<15:8>(v12891)
  t651 = extract<63:56>(v13028)
  t652 = extract<55:48>(v13028)
  t653 = extract<47:40>(v13028)
  t654 = extract<39:32>(v13028)
  t655 = extract<31:24>(v13028)
  t656 = extract<23:16>(v13028)
  t657 = extract<15:8>(v13028)
  t658 = extract<63:56>(v13209)
  t659 = extract<55:48>(v13209)
  t660 = extract<47:40>(v13209)
  t661 = extract<39:32>(v13209)
  t662 = extract<31:24>(v13209)
  t663 = extract<23:16>(v13209)
  t664 = extract<15:8>(v13209)
  t665 = (v13238 - v13249)
  t666 = (v13238 - v13281)
  t667 = (v13238 - v13302)
  t668 = (v13405 - v13481)
  t669 = extract<63:56>(v13405)
  t670 = extract<55:48>(v13405)
  t671 = extract<47:40>(v13405)
  t672 = extract<39:32>(v13405)
  t673 = extract<31:24>(v13405)
  t674 = extract<23:16>(v13405)
  t675 = extract<15:8>(v13405)
  t676 = extract<63:56>(v13646)
  t677 = extract<55:48>(v13646)
  t678 = extract<47:40>(v13646)
  t679 = extract<39:32>(v13646)
  t680 = extract<31:24>(v13646)
  t681 = extract<23:16>(v13646)
  t682 = extract<15:8>(v13646)
  t683 = extract<63:56>(v13844)
  t684 = extract<55:48>(v13844)
  t685 = extract<47:40>(v13844)
  t686 = extract<39:32>(v13844)
  t687 = extract<31:24>(v13844)
  t688 = extract<23:16>(v13844)
  t689 = extract<15:8>(v13844)
  t690 = extract<63:56>(v13857)
  t691 = extract<55:48>(v13857)
  t692 = extract<47:40>(v13857)
  t693 = extract<39:32>(v13857)
  t694 = extract<31:24>(v13857)
  t695 = extract<23:16>(v13857)
  t696 = extract<15:8>(v13857)
  t697 = extract<63:56>(v13870)
  t698 = extract<55:48>(v13870)
  t699 = extract<47:40>(v13870)
  t700 = extract<39:32>(v13870)
  t701 = extract<31:24>(v13870)
  t702 = extract<23:16>(v13870)
  t703 = extract<15:8>(v13870)
  t704 = extract<63:56>(v13896)
  t705 = extract<55:48>(v13896)
  t706 = extract<47:40>(v13896)
  t707 = extract<39:32>(v13896)
  t708 = extract<31:24>(v13896)
  t709 = extract<23:16>(v13896)
  t710 = extract<15:8>(v13896)
  t711 = extract<63:56>(v13909)
  t712 = extract<55:48>(v13909)
  t713 = extract<47:40>(v13909)
  t714 = extract<39:32>(v13909)
  t715 = extract<31:24>(v13909)
  t716 = extract<23:16>(v13909)
  t717 = extract<15:8>(v13909)
  t718 = extract<63:56>(v13922)
  t719 = extract<55:48>(v13922)
  t720 = extract<47:40>(v13922)
  t721 = extract<39:32>(v13922)
  t722 = extract<31:24>(v13922)
  t723 = extract<23:16>(v13922)
  t724 = extract<15:8>(v13922)
  t725 = extract<63:56>(v13935)
  t726 = extract<55:48>(v13935)
  t727 = extract<47:40>(v13935)
  t728 = extract<39:32>(v13935)
  t729 = extract<31:24>(v13935)
  t730 = extract<23:16>(v13935)
  t731 = extract<15:8>(v13935)
  t732 = extract<63:56>(v13948)
  t733 = extract<55:48>(v13948)
  t734 = extract<47:40>(v13948)
  t735 = extract<39:32>(v13948)
  t736 = extract<31:24>(v13948)
  t737 = extract<23:16>(v13948)
  t738 = extract<15:8>(v13948)
  t739 = extract<63:56>(v14111)
  t740 = extract<55:48>(v14111)
  t741 = extract<47:40>(v14111)
  t742 = extract<39:32>(v14111)
  t743 = extract<31:24>(v14111)
  t744 = extract<23:16>(v14111)
  t745 = extract<15:8>(v14111)
  t746 = extract<31:0>(v14703)
  t747 = ((((~(v13292) & ~(v13296)) == 1) ? 0x1 : 0x0) & extract<7:0>(v14016))
  t748 = zext<?>(v14725)
  t749 = extract<63:56>(v14727)
  t750 = extract<55:48>(v14727)
  t751 = extract<47:40>(v14727)
  t752 = extract<39:32>(v14727)
  t753 = extract<31:24>(v14726)
  t754 = extract<23:16>(v14726)
  t755 = extract<15:8>(v14726)
  t756 = extract<31:0>(v14016)
  t757 = (extract<7:0>(v14016) & (((~(v13260) & ~(v13264)) == 1) ? 0x1 : 0x0))
  t758 = zext<?>(v15190)
  t759 = extract<63:56>(v15192)
  t760 = extract<55:48>(v15192)
  t761 = extract<47:40>(v15192)
  t762 = extract<39:32>(v15192)
  t763 = extract<31:24>(v15191)
  t764 = extract<23:16>(v15191)
  t765 = extract<15:8>(v15191)
  t766 = extract<63:56>(v14979)
  t767 = extract<55:48>(v14979)
  t768 = extract<47:40>(v14979)
  t769 = extract<39:32>(v14979)
  t770 = extract<31:24>(v14979)
  t771 = extract<23:16>(v14979)
  t772 = extract<15:8>(v14979)
  t773 = extract<63:56>(v15205)
  t774 = extract<55:48>(v15205)
  t775 = extract<47:40>(v15205)
  t776 = extract<39:32>(v15205)
  t777 = extract<31:24>(v15205)
  t778 = extract<23:16>(v15205)
  t779 = extract<15:8>(v15205)
  t780 = extract<31:0>(v15716)
  t781 = ((((~(v13492) & ~(v13496)) == 1) ? 0x1 : 0x0) & extract<7:0>(v14016))
  t782 = zext<?>(v15748)
  t783 = extract<63:56>(v15750)
  t784 = extract<55:48>(v15750)
  t785 = extract<47:40>(v15750)
  t786 = extract<39:32>(v15750)
  t787 = extract<31:24>(v15749)
  t788 = extract<23:16>(v15749)
  t789 = extract<15:8>(v15749)
  t790 = (extract<31:0>(v15781) & extract<31:0>(v15716))
  t791 = extract<63:56>(v15821)
  t792 = extract<55:48>(v15821)
  t793 = extract<47:40>(v15821)
  t794 = extract<39:32>(v15821)
  t795 = extract<31:24>(v15821)
  t796 = extract<23:16>(v15821)
  t797 = extract<15:8>(v15821)
  t798 = extract<63:56>(v15933)
  t799 = extract<55:48>(v15933)
  t800 = extract<47:40>(v15933)
  t801 = extract<39:32>(v15933)
  t802 = extract<31:24>(v15933)
  t803 = extract<23:16>(v15933)
  t804 = extract<15:8>(v15933)
  t805 = extract<63:56>(v16023)
  t806 = extract<55:48>(v16023)
  t807 = extract<47:40>(v16023)
  t808 = extract<39:32>(v16023)
  t809 = extract<31:24>(v16023)
  t810 = extract<23:16>(v16023)
  t811 = extract<15:8>(v16023)
  t812 = extract<63:56>(v15784)
  t813 = extract<55:48>(v15784)
  t814 = extract<47:40>(v15784)
  t815 = extract<39:32>(v15784)
  t816 = extract<31:24>(v15783)
  t817 = extract<23:16>(v15783)
  t818 = extract<15:8>(v15783)
  t819 = extract<63:56>(v16197)
  t820 = extract<55:48>(v16197)
  t821 = extract<47:40>(v16197)
  t822 = extract<39:32>(v16197)
  t823 = extract<31:24>(v16197)
  t824 = extract<23:16>(v16197)
  t825 = extract<15:8>(v16197)
  t826 = extract<63:56>(v16237)
  t827 = extract<55:48>(v16237)
  t828 = extract<47:40>(v16237)
  t829 = extract<39:32>(v16237)
  t830 = extract<31:24>(v16237)
  t831 = extract<23:16>(v16237)
  t832 = extract<15:8>(v16237)
  t833 = extract<31:0>(v16258)
  t834 = ~(extract<7:0>(v16258))
  t835 = zext<?>(v16272)
  t836 = (v16273 & 0x1)
  t837 = extract<63:56>(v16681)
  t838 = extract<55:48>(v16681)
  t839 = extract<47:40>(v16681)
  t840 = extract<39:32>(v16681)
  t841 = extract<31:24>(v16681)
  t842 = extract<23:16>(v16681)
  t843 = extract<15:8>(v16681)
  t844 = extract<63:56>(v16694)
  t845 = extract<55:48>(v16694)
  t846 = extract<47:40>(v16694)
  t847 = extract<39:32>(v16694)
  t848 = extract<31:24>(v16694)
  t849 = extract<23:16>(v16694)
  t850 = extract<15:8>(v16694)
  t851 = extract<63:56>(v16707)
  t852 = extract<55:48>(v16707)
  t853 = extract<47:40>(v16707)
  t854 = extract<39:32>(v16707)
  t855 = extract<31:24>(v16707)
  t856 = extract<23:16>(v16707)
  t857 = extract<15:8>(v16707)
  t858 = extract<63:56>(v16368)
  t859 = extract<55:48>(v16368)
  t860 = extract<47:40>(v16368)
  t861 = extract<39:32>(v16368)
  t862 = extract<31:24>(v16368)
  t863 = extract<23:16>(v16368)
  t864 = extract<15:8>(v16368)
  t865 = extract<63:56>(v16539)
  t866 = extract<55:48>(v16539)
  t867 = extract<47:40>(v16539)
  t868 = extract<39:32>(v16539)
  t869 = extract<31:24>(v16539)
  t870 = extract<23:16>(v16539)
  t871 = extract<15:8>(v16539)
  t872 = extract<63:56>(v16579)
  t873 = extract<55:48>(v16579)
  t874 = extract<47:40>(v16579)
  t875 = extract<39:32>(v16579)
  t876 = extract<31:24>(v16579)
  t877 = extract<23:16>(v16579)
  t878 = extract<15:8>(v16579)
  t879 = extract<63:56>(v16571)
  t880 = extract<55:48>(v16571)
  t881 = extract<47:40>(v16571)
  t882 = extract<39:32>(v16571)
  t883 = extract<31:24>(v16571)
  t884 = extract<23:16>(v16571)
  t885 = extract<15:8>(v16571)
  t886 = extract<63:56>(v16844)
  t887 = extract<55:48>(v16844)
  t888 = extract<47:40>(v16844)
  t889 = extract<39:32>(v16844)
  t890 = extract<31:24>(v16844)
  t891 = extract<23:16>(v16844)
  t892 = extract<15:8>(v16844)
  t893 = extract<63:56>(v17010)
  t894 = extract<55:48>(v17010)
  t895 = extract<47:40>(v17010)
  t896 = extract<39:32>(v17010)
  t897 = extract<31:24>(v17010)
  t898 = extract<23:16>(v17010)
  t899 = extract<15:8>(v17010)
  t900 = extract<63:56>(v17117)
  t901 = extract<55:48>(v17117)
  t902 = extract<47:40>(v17117)
  t903 = extract<39:32>(v17117)
  t904 = extract<31:24>(v17117)
  t905 = extract<23:16>(v17117)
  t906 = extract<15:8>(v17117)
  t907 = extract<63:56>(v17396)
  t908 = extract<55:48>(v17396)
  t909 = extract<47:40>(v17396)
  t910 = extract<39:32>(v17396)
  t911 = extract<31:24>(v17396)
  t912 = extract<23:16>(v17396)
  t913 = extract<15:8>(v17396)
  t914 = extract<63:56>(v17372)
  t915 = extract<55:48>(v17372)
  t916 = extract<47:40>(v17372)
  t917 = extract<39:32>(v17372)
  t918 = extract<31:24>(v17372)
  t919 = extract<23:16>(v17372)
  t920 = extract<15:8>(v17372)
  t921 = extract<63:56>(v17394)
  t922 = extract<55:48>(v17394)
  t923 = extract<47:40>(v17394)
  t924 = extract<31:24>(v17394)
  t925 = extract<23:16>(v17394)
  t926 = extract<15:8>(v17394)
  t927 = extract<63:56>(v17370)
  t928 = extract<55:48>(v17370)
  t929 = extract<47:40>(v17370)
  t930 = extract<39:32>(v17370)
  t931 = extract<31:24>(v17370)
  t932 = extract<23:16>(v17370)
  t933 = extract<15:8>(v17370)
  t934 = extract<63:56>(v17380)
  t935 = extract<55:48>(v17380)
  t936 = extract<47:40>(v17380)
  t937 = extract<39:32>(v17380)
  t938 = extract<31:24>(v17380)
  t939 = extract<23:16>(v17380)
  t940 = extract<15:8>(v17380)
  t941 = extract<63:56>(v17412)
  t942 = extract<55:48>(v17412)
  t943 = extract<47:40>(v17412)
  t944 = extract<39:32>(v17412)
  t945 = extract<31:24>(v17412)
  t946 = extract<23:16>(v17412)
  t947 = extract<15:8>(v17412)
  t948 = extract<63:56>(v17402)
  t949 = extract<55:48>(v17402)
  t950 = extract<47:40>(v17402)
  t951 = extract<39:32>(v17402)
  t952 = extract<31:24>(v17402)
  t953 = extract<23:16>(v17402)
  t954 = extract<15:8>(v17402)
  t955 = extract<63:56>(v17410)
  t956 = extract<55:48>(v17410)
  t957 = extract<47:40>(v17410)
  t958 = extract<39:32>(v17410)
  t959 = extract<31:24>(v17410)
  t960 = extract<23:16>(v17410)
  t961 = extract<15:8>(v17410)
  t962 = extract<63:56>(v17366)
  t963 = extract<55:48>(v17366)
  t964 = extract<47:40>(v17366)
  t965 = extract<39:32>(v17366)
  t966 = extract<31:24>(v17366)
  t967 = extract<23:16>(v17366)
  t968 = extract<15:8>(v17366)
  t969 = extract<63:56>(v17652)
  t970 = extract<55:48>(v17652)
  t971 = extract<47:40>(v17652)
  t972 = extract<39:32>(v17652)
  t973 = extract<31:24>(v17652)
  t974 = extract<23:16>(v17652)
  t975 = extract<15:8>(v17652)
  t976 = extract<63:56>(v17658)
  t977 = extract<55:48>(v17658)
  t978 = extract<47:40>(v17658)
  t979 = extract<39:32>(v17658)
  t980 = extract<31:24>(v17658)
  t981 = extract<23:16>(v17658)
  t982 = extract<15:8>(v17658)
  t983 = extract<63:56>(v17649)
  t984 = extract<55:48>(v17649)
  t985 = extract<47:40>(v17649)
  t986 = extract<39:32>(v17649)
  t987 = extract<31:24>(v17649)
  t988 = extract<23:16>(v17649)
  t989 = extract<15:8>(v17649)
  t990 = extract<63:56>(v17640)
  t991 = extract<55:48>(v17640)
  t992 = extract<47:40>(v17640)
  t993 = extract<39:32>(v17640)
  t994 = extract<31:24>(v17640)
  t995 = extract<23:16>(v17640)
  t996 = extract<15:8>(v17640)
  t997 = extract<63:56>(v17390)
  t998 = extract<55:48>(v17390)
  t999 = extract<47:40>(v17390)
  t1000 = extract<39:32>(v17390)
  t1001 = extract<31:24>(v17390)
  t1002 = extract<23:16>(v17390)
  t1003 = extract<15:8>(v17390)
  t1004 = extract<63:56>(v17655)
  t1005 = extract<55:48>(v17655)
  t1006 = extract<47:40>(v17655)
  t1007 = extract<39:32>(v17655)
  t1008 = extract<31:24>(v17655)
  t1009 = extract<23:16>(v17655)
  t1010 = extract<15:8>(v17655)
  t1011 = extract<63:56>(v17661)
  t1012 = extract<55:48>(v17661)
  t1013 = extract<47:40>(v17661)
  t1014 = extract<39:32>(v17661)
  t1015 = extract<31:24>(v17661)
  t1016 = extract<23:16>(v17661)
  t1017 = extract<15:8>(v17661)
  t1018 = extract<63:56>(v17643)
  t1019 = extract<55:48>(v17643)
  t1020 = extract<47:40>(v17643)
  t1021 = extract<39:32>(v17643)
  t1022 = extract<31:24>(v17643)
  t1023 = extract<23:16>(v17643)
  t1024 = extract<15:8>(v17643)
  t1025 = extract<63:56>(v18009)
  t1026 = extract<55:48>(v18009)
  t1027 = extract<47:40>(v18009)
  t1028 = extract<39:32>(v18009)
  t1029 = extract<31:24>(v18009)
  t1030 = extract<23:16>(v18009)
  t1031 = extract<15:8>(v18009)
  t1032 = extract<63:56>(v17646)
  t1033 = extract<55:48>(v17646)
  t1034 = extract<47:40>(v17646)
  t1035 = extract<39:32>(v17646)
  t1036 = extract<31:24>(v17646)
  t1037 = extract<23:16>(v17646)
  t1038 = extract<15:8>(v17646)
  t1039 = extract<63:56>(v17550)
  t1040 = extract<55:48>(v17550)
  t1041 = extract<47:40>(v17550)
  t1042 = extract<39:32>(v17550)
  t1043 = extract<31:24>(v17550)
  t1044 = extract<23:16>(v17550)
  t1045 = extract<15:8>(v17550)
  t1046 = extract<63:56>(v19766)
  t1047 = extract<55:48>(v19766)
  t1048 = extract<47:40>(v19766)
  t1049 = extract<39:32>(v19766)
  t1050 = extract<31:24>(v19766)
  t1051 = extract<23:16>(v19766)
  t1052 = extract<15:8>(v19766)
  t1053 = extract<63:56>(v19781)
  t1054 = extract<55:48>(v19781)
  t1055 = extract<47:40>(v19781)
  t1056 = extract<39:32>(v19781)
  t1057 = extract<31:24>(v19781)
  t1058 = extract<23:16>(v19781)
  t1059 = extract<15:8>(v19781)
  t1060 = extract<63:56>(v20284)
  t1061 = extract<55:48>(v20284)
  t1062 = extract<47:40>(v20284)
  t1063 = extract<39:32>(v20284)
  t1064 = extract<31:24>(v20284)
  t1065 = extract<23:16>(v20284)
  t1066 = extract<15:8>(v20284)
  t1067 = extract<63:56>(v20297)
  t1068 = extract<55:48>(v20297)
  t1069 = extract<47:40>(v20297)
  t1070 = extract<39:32>(v20297)
  t1071 = extract<31:24>(v20297)
  t1072 = extract<23:16>(v20297)
  t1073 = extract<15:8>(v20297)
  t1074 = extract<63:56>(v20310)
  t1075 = extract<55:48>(v20310)
  t1076 = extract<47:40>(v20310)
  t1077 = extract<39:32>(v20310)
  t1078 = extract<31:24>(v20310)
  t1079 = extract<23:16>(v20310)
  t1080 = extract<15:8>(v20310)
  t1081 = extract<63:56>(v20323)
  t1082 = extract<55:48>(v20323)
  t1083 = extract<47:40>(v20323)
  t1084 = extract<39:32>(v20323)
  t1085 = extract<31:24>(v20323)
  t1086 = extract<23:16>(v20323)
  t1087 = extract<15:8>(v20323)
  t1088 = extract<63:56>(v20336)
  t1089 = extract<55:48>(v20336)
  t1090 = extract<47:40>(v20336)
  t1091 = extract<39:32>(v20336)
  t1092 = extract<31:24>(v20336)
  t1093 = extract<23:16>(v20336)
  t1094 = extract<15:8>(v20336)
  t1095 = extract<63:56>(v20349)
  t1096 = extract<55:48>(v20349)
  t1097 = extract<47:40>(v20349)
  t1098 = extract<39:32>(v20349)
  t1099 = extract<31:24>(v20349)
  t1100 = extract<23:16>(v20349)
  t1101 = extract<15:8>(v20349)
  t1102 = extract<63:56>(v20362)
  t1103 = extract<55:48>(v20362)
  t1104 = extract<47:40>(v20362)
  t1105 = extract<39:32>(v20362)
  t1106 = extract<31:24>(v20362)
  t1107 = extract<23:16>(v20362)
  t1108 = extract<15:8>(v20362)
  t1109 = extract<63:56>(v21548)
  t1110 = extract<55:48>(v21548)
  t1111 = extract<47:40>(v21548)
  t1112 = extract<39:32>(v21548)
  t1113 = extract<31:24>(v21548)
  t1114 = extract<23:16>(v21548)
  t1115 = extract<15:8>(v21548)
  t1116 = extract<63:56>(v21581)
  t1117 = extract<55:48>(v21581)
  t1118 = extract<47:40>(v21581)
  t1119 = extract<39:32>(v21581)
  t1120 = extract<31:24>(v21581)
  t1121 = extract<23:16>(v21581)
  t1122 = extract<15:8>(v21581)
  t1123 = extract<63:56>(v21643)
  t1124 = extract<55:48>(v21643)
  t1125 = extract<47:40>(v21643)
  t1126 = extract<39:32>(v21643)
  t1127 = extract<31:24>(v21643)
  t1128 = extract<23:16>(v21643)
  t1129 = extract<15:8>(v21643)
  t1130 = extract<63:56>(v22051)
  t1131 = extract<55:48>(v22051)
  t1132 = extract<47:40>(v22051)
  t1133 = extract<39:32>(v22051)
  t1134 = extract<31:24>(v22051)
  t1135 = extract<23:16>(v22051)
  t1136 = extract<15:8>(v22051)
  t1137 = extract<63:56>(v22070)
  t1138 = extract<55:48>(v22070)
  t1139 = extract<47:40>(v22070)
  t1140 = extract<39:32>(v22070)
  t1141 = extract<31:24>(v22070)
  t1142 = extract<23:16>(v22070)
  t1143 = extract<15:8>(v22070)
  t1144 = (v22106 - v22097)
  t1145 = ((extract<31:0>(v22120) + 0x7feb50) + zext<?>(v22129))
  t1146 = extract<63:56>(v22144)
  t1147 = extract<55:48>(v22144)
  t1148 = extract<47:40>(v22144)
  t1149 = extract<39:32>(v22144)
  t1150 = extract<31:24>(v22144)
  t1151 = extract<23:16>(v22144)
  t1152 = extract<15:8>(v22144)
  t1153 = extract<63:56>(v22199)
  t1154 = extract<55:48>(v22199)
  t1155 = extract<47:40>(v22199)
  t1156 = extract<39:32>(v22199)
  t1157 = extract<31:24>(v22199)
  t1158 = extract<23:16>(v22199)
  t1159 = extract<15:8>(v22199)
  t1160 = extract<63:56>(v22234)
  t1161 = extract<55:48>(v22234)
  t1162 = extract<47:40>(v22234)
  t1163 = extract<39:32>(v22234)
  t1164 = extract<31:24>(v22234)
  t1165 = extract<23:16>(v22234)
  t1166 = extract<15:8>(v22234)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14298181c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410466ec: mov rbp, rsp
    rbp = v2796;

    // 0x1410466f6: mov r13, r12
    r13 = v2673;

    // 0x141046700: mov r12, qword ptr [r12 + 0xa8]
    r12 = v2315;

    // 0x141046708: mov r9, qword ptr [r13 + 0xf0]
    r9 = v2406;

    // 0x14104671d: mov rbx, qword ptr [r13 + 0x1a8]
    rbx = v2757;

    // 0x14104678f: mov r8, rax
    r8 = v2969;

    // 0x141046792: mov r15, rax
    r15 = v2969;

    // 0x141046795: xor r8, rdx
    r8 = v2977;

    // 0x14104679c: mov rcx, r8
    rcx = v2990;

    // 0x1410467a3: mov rax, r8
    rax = v2990;

    // 0x1410467b7: mov r10, r15
    r10 = v2981;

    // 0x1410467ba: xor r10, r9
    r10 = v3019;

    // 0x1410467c1: mov rcx, r10
    rcx = v3030;

    // 0x1410467c8: mov r11, r10
    r11 = v3030;

    // 0x1410467cf: shr r11, cl
    r11 = v3045;

    // 0x141046801: mov r9, r15
    r9 = v2981;

    // 0x141046804: xor r9, rdx
    r9 = v3097;

    // 0x14104680b: mov rcx, r9
    rcx = v3119;

    // 0x141046812: mov r10, r9
    r10 = v3119;

    // 0x14104683c: or rcx, r8
    rcx = v3090;

    // 0x14104684c: mov r9, r15
    r9 = v2981;

    // 0x14104684f: xor r9, r8
    r9 = v3202;

    // 0x141046856: mov rcx, r9
    rcx = v3213;

    // 0x14104685d: mov r10, r9
    r10 = v3213;

    // 0x141046864: shr r10, cl
    r10 = v3228;

    // 0x141046888: mov rdx, rax
    rdx = v3274;

    // 0x141046896: mov rax, r12
    rax = v2831;

    // 0x1410468b0: imul rdi, rdx
    rdi = v2933;

    // 0x1410468ed: mov rsi, rax
    rsi = v3415;

    // 0x1410468fa: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2833;

    // 0x141046901: mov r10, rdx
    r10 = v3421;

    // 0x141046904: xor r10, r9
    r10 = v3419;

    // 0x14104690b: mov rcx, r10
    rcx = v3432;

    // 0x141046912: mov rax, r10
    rax = v3432;

    // 0x141046926: mov r14, rdx
    r14 = v3421;

    // 0x141046929: xor r14, r11
    r14 = v3461;

    // 0x141046930: mov rcx, r14
    rcx = v3472;

    // 0x141046937: mov r15, r14
    r15 = v3472;

    // 0x141046969: mov r15, rdx
    r15 = v3421;

    // 0x14104696c: mov r11, rdx
    r11 = v3421;

    // 0x14104696f: xor r11, r10
    r11 = v3539;

    // 0x141046976: mov rcx, r11
    rcx = v3552;

    // 0x14104697d: mov r14, r11
    r14 = v3552;

    // 0x141046991: mov rdx, rax
    rdx = v3508;

    // 0x1410469c8: mov r11, r15
    r11 = v3541;

    // 0x1410469cb: xor r11, r9
    r11 = v3661;

    // 0x1410469d2: mov rcx, r11
    rcx = v3672;

    // 0x1410469d9: mov r14, r11
    r14 = v3672;

    // 0x141046a06: mov rcx, qword ptr [r13 + 0x100]
    rcx = v2055;

    // 0x141046a0d: mov r10, rcx
    r10 = v3747;

    // 0x141046a10: mov r11, rcx
    r11 = v3747;

    // 0x141046a13: xor r10, r8
    r10 = t1;

    // 0x141046a16: imul r10, r8
    r10 = t2;

    // 0x141046a1a: mov rcx, r10
    rcx = v3760;

    // 0x141046a1d: shr rcx, 0x3c
    rcx = t3;

    // 0x141046a21: mov rdx, r10
    rdx = v3760;

    // 0x141046a24: shr rdx, 0x20
    rdx = t4;

    // 0x141046a28: shr rdx, cl
    rdx = t5;

    // 0x141046a31: xor rdx, r10
    rdx = t6;

    // 0x141046a34: imul rdx, r8
    rdx = t7;

    // 0x141046a42: mov r9, r11
    r9 = v3751;

    // 0x141046a45: xor r9, r8
    r9 = t8;

    // 0x141046a48: imul r9, r8
    r9 = t9;

    // 0x141046a4c: mov rcx, r9
    rcx = v3820;

    // 0x141046a4f: shr rcx, 0x3c
    rcx = t10;

    // 0x141046a53: mov r10, r9
    r10 = v3820;

    // 0x141046a56: shr r10, 0x20
    r10 = t11;

    // 0x141046a5a: shr r10, cl
    r10 = t12;

    // 0x141046a5d: xor r10, r9
    r10 = t13;

    // 0x141046a60: imul r10, r8
    r10 = t14;

    // 0x141046a64: mov rax, qword ptr [rbp - 0x18]
    rax = v2867;

    // 0x141046a6e: xor r10, rdx
    r10 = t15;

    // 0x141046a81: sete r9b
    r9 = t16;

    // 0x141046a8f: mov r15, r11
    r15 = v3751;

    // 0x141046a99: xor r11, r10
    r11 = t17;

    // 0x141046a9c: imul r11, r10
    r11 = t18;

    // 0x141046aa0: mov rcx, r11
    rcx = v3919;

    // 0x141046aa3: shr rcx, 0x3c
    rcx = t19;

    // 0x141046aa7: mov r14, r11
    r14 = v3919;

    // 0x141046aaa: shr r14, 0x20
    r14 = t20;

    // 0x141046aae: shr r14, cl
    r14 = t21;

    // 0x141046ab1: xor r14, r11
    r14 = t22;

    // 0x141046ab4: imul r14, r10
    r14 = t23;

    // 0x141046abb: xor r14, rdx
    r14 = t24;

    // 0x141046ad5: sete r10b
    r10 = t25;

    // 0x141046ae3: mov r14, r15
    r14 = v3899;

    // 0x141046ae6: xor r14, r11
    r14 = t26;

    // 0x141046ae9: imul r14, r11
    r14 = t27;

    // 0x141046aed: mov rcx, r14
    rcx = v4014;

    // 0x141046af0: shr rcx, 0x3c
    rcx = t28;

    // 0x141046af4: mov r15, r14
    r15 = v4014;

    // 0x141046af7: shr r15, 0x20
    r15 = t29;

    // 0x141046afb: shr r15, cl
    r15 = t30;

    // 0x141046afe: xor r15, r14
    r15 = t31;

    // 0x141046b01: imul r15, r11
    r15 = t32;

    // 0x141046b05: xor r15, rdx
    r15 = t33;

    // 0x141046b1a: sete cl
    rcx = t34;

    // 0x141046b1d: and ecx, r10d
    rcx = t35;

    // 0x141046b23: mov r9, rcx
    r9 = v4083;

    // 0x141046b39: or r10, qword ptr [rbp - 0x38]
    r10 = v3385;

    // 0x141046b3d: mov r14, qword ptr [rbp - 0x28]
    r14 = v3274;

    // 0x141046b4d: mov r11, rcx
    r11 = v4127;

    // 0x141046b50: or r11, r9
    r11 = v4090;

    // 0x141046b5e: or r10, rcx
    r10 = v4165;

    // 0x141046b61: mov rdx, rcx
    rdx = v4165;

    // 0x141046b72: or r10, rsi
    r10 = v3791;

    // 0x141046b75: or r10, r11
    r10 = v4147;

    // 0x141046b97: add r8, rcx
    r8 = v4229;

    // 0x141046b9a: mov rcx, rdx
    rcx = v4174;

    // 0x141046b9d: or rcx, rsi
    rcx = v3791;

    // 0x141046ba0: or rcx, r11
    rcx = v4147;

    // 0x141046bb6: mov rax, rcx
    rax = v4248;

    // 0x141046bb9: or rax, qword ptr [rbp - 0xe8]
    rax = v3634;

    // 0x141046bd1: imul rcx, rax
    rcx = v4301;

    // 0x141046be2: imul rax, qword ptr [r13 + 0x158]
    rax = v2059;

    // 0x141046bf1: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x141046bfc: mov rax, qword ptr [r13 + 8]
    rax = v2048;

    // 0x141046c07: mov rax, qword ptr [r13 + 0x30]
    rax = v2050;

    // 0x141046c12: mov rax, qword ptr [r13 + 0xc0]
    rax = v2390;

    // 0x141046c20: mov rax, qword ptr [r13 + 0x150]
    rax = v2403;

    // 0x141046c2e: mov rax, qword ptr [r13 + 0x170]
    rax = v2049;

    // 0x141046c5b: mov rcx, rsi
    rcx = v4425;

    // 0x141046c7e: imul rdi, r14
    rdi = v4439;

    // 0x141046c92: mov rdx, rsi
    rdx = v4425;

    // 0x141046cb5: imul r8, r14
    r8 = v4498;

    // 0x141046cc9: mov rdi, rsi
    rdi = v4425;

    // 0x141046cec: imul r9, r14
    r9 = v4557;

    // 0x141046d00: mov r9, rsi
    r9 = v4425;

    // 0x141046d23: imul r10, r14
    r10 = v4616;

    // 0x141046d2a: mov r12, rax
    r12 = v4646;

    // 0x141046d3a: mov r9, rsi
    r9 = v4425;

    // 0x141046d5d: imul r10, r14
    r10 = v4677;

    // 0x141046d75: mov rax, rsi
    rax = v4425;

    // 0x141046d88: mov rsi, r15
    rsi = v4410;

    // 0x141046d9b: imul r9, r14
    r9 = v4747;

    // 0x141046daf: mov r8, rsi
    r8 = v4755;

    // 0x141046db2: mov r13, qword ptr [rbp - 0x158]
    r13 = v2831;

    // 0x141046dcc: imul rax, qword ptr [rbp - 0x40]
    rax = v4818;

    // 0x141046dde: mov r10, qword ptr [rbp - 0x20]
    r10 = v2893;

    // 0x141046de2: mov r8, r10
    r8 = v4839;

    // 0x141046e08: imul r9, r14
    r9 = v4853;

    // 0x141046e15: mov r9, qword ptr [rbp - 0x18]
    r9 = v2867;

    // 0x141046e1d: add rcx, r8
    rcx = v4907;

    // 0x141046e66: mov rcx, r9
    rcx = v4915;

    // 0x141046e69: add rsi, r8
    rsi = v4986;

    // 0x141046e80: mov r9, r10
    r9 = v4839;

    // 0x141046e83: mov rsi, r10
    rsi = v4839;

    // 0x141046e96: mov r10, qword ptr [rbp - 0x30]
    r10 = v3298;

    // 0x141046eaa: imul r8, r14
    r8 = v5042;

    // 0x141046eb1: mov r13, rsi
    r13 = v5074;

    // 0x141046ec8: mov rsi, r9
    rsi = v5028;

    // 0x141046eeb: imul r8, r14
    r8 = v5116;

    // 0x141046ef2: mov r10, rsi
    r10 = v5146;

    // 0x141046ef5: mov r9, rcx
    r9 = v4998;

    // 0x141046f20: mov r8, rcx
    r8 = v5187;

    // 0x141046f2a: mov rdx, rax
    rdx = v5181;

    // 0x141046f2f: mov r14, rdi
    r14 = v5191;

    // 0x141046f45: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4707;

    // 0x141046fc9: mov r13, rdx
    r13 = v5213;

    // 0x141047074: mov rax, qword ptr [rbp - 0xb8]
    rax = v5187;

    // 0x141047096: mov r10, qword ptr [rbp - 0x10]
    r10 = v5191;

    // 0x1410471b8: mov rax, qword ptr [rbp - 0xb8]
    rax = v5187;

    // 0x1410471c2: mov r12, qword ptr [rbp - 0xc0]
    r12 = v5213;

    // 0x1410471d0: mov rax, qword ptr [rbp - 0x10]
    rax = v5191;

    // 0x14104724c: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5246;

    // 0x14104725a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5263;

    // 0x141047265: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5278;

    // 0x141047281: mov r12, qword ptr [rbp - 0x58]
    r12 = v4921;

    // 0x141047285: mov r13, qword ptr [rbp - 0xf8]
    r13 = v5000;

    // 0x1410472da: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5293;

    // 0x14104730a: mov rax, qword ptr [rbp - 0x60]
    rax = v5332;

    // 0x141047311: mov r14, rbx
    r14 = v6393;

    // 0x14104731e: mov r11, qword ptr [rbp - 0xc8]
    r11 = v2848;

    // 0x141047328: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2893;

    // 0x14104732c: mov rax, rsi
    rax = v6673;

    // 0x14104733f: mov r8, qword ptr [rbp - 0x30]
    r8 = v3298;

    // 0x141047353: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3274;

    // 0x141047357: imul rdx, rbx
    rdx = v6687;

    // 0x14104736b: mov rcx, rsi
    rcx = v6673;

    // 0x14104736e: mov r10, rsi
    r10 = v6673;

    // 0x141047391: imul rsi, rbx
    rsi = v6752;

    // 0x1410473a5: mov rsi, r10
    rsi = v6740;

    // 0x1410473c8: imul rdi, rbx
    rdi = v6811;

    // 0x1410473cf: mov rdi, rsi
    rdi = v6841;

    // 0x1410473d2: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2867;

    // 0x1410473f0: mov r9, qword ptr [rbp - 0x80]
    r9 = v6397;

    // 0x14104741f: mov rbx, r8
    rbx = v6874;

    // 0x141047501: mov rax, qword ptr [rbp - 0x10]
    rax = v6874;

    // 0x14104750c: mov rax, qword ptr [rbp - 0x80]
    rax = v6397;

    // 0x141047585: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2893;

    // 0x1410475aa: imul rdx, qword ptr [rbp - 0x28]
    rdx = v7580;

    // 0x1410475be: mov rax, qword ptr [rbp - 0x40]
    rax = v5164;

    // 0x1410475cb: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6412;

    // 0x1410475e8: mov rdi, rcx
    rdi = v7646;

    // 0x1410475ee: mov r10, rax
    r10 = v7633;

    // 0x141047631: mov r14, rdi
    r14 = v7674;

    // 0x1410476d9: mov r9, qword ptr [rbp - 0x40]
    r9 = v5164;

    // 0x1410477d9: mov rax, qword ptr [rbp - 0x40]
    rax = v5164;

    // 0x1410477e0: mov r12, qword ptr [rbp - 0x50]
    r12 = v6412;

    // 0x1410477eb: mov rax, qword ptr [rbp - 0x10]
    rax = v7676;

    // 0x141047896: mov r8, qword ptr [rbp - 0xb0]
    r8 = v6907;

    // 0x1410478c2: mov rax, qword ptr [rbp - 0x98]
    rax = v7618;

    // 0x1410478d7: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2848;

    // 0x1410478e1: mov r9, qword ptr [rbp - 0x20]
    r9 = v2893;

    // 0x1410478e5: mov rax, r9
    rax = v8849;

    // 0x1410478f8: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3298;

    // 0x14104790c: mov r8, qword ptr [rbp - 0x28]
    r8 = v3274;

    // 0x141047910: imul rdx, r8
    rdx = v8863;

    // 0x141047924: mov rsi, r9
    rsi = v8849;

    // 0x141047937: imul rdx, r8
    rdx = v8926;

    // 0x14104794e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2867;

    // 0x141047964: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6427;

    // 0x141047970: mov r15, rdx
    r15 = v8991;

    // 0x14104798d: mov r14, rsi
    r14 = v8989;

    // 0x141047a61: mov rax, qword ptr [rbp - 0x38]
    rax = v6427;

    // 0x141047a6b: mov rbx, qword ptr [rbp - 0x18]
    rbx = v9002;

    // 0x141047ae3: imul rax, qword ptr [rbp - 0x168]
    rax = t36;

    // 0x141047af5: mov rsi, rax
    rsi = v9649;

    // 0x141047af8: mov r11, rax
    r11 = v9649;

    // 0x141047afb: xor rsi, rdx
    rsi = t37;

    // 0x141047afe: imul rsi, rdx
    rsi = t38;

    // 0x141047b02: mov rcx, rsi
    rcx = v9666;

    // 0x141047b05: shr rcx, 0x3c
    rcx = t39;

    // 0x141047b09: mov r10, rsi
    r10 = v9666;

    // 0x141047b0c: shr r10, 0x20
    r10 = t40;

    // 0x141047b10: shr r10, cl
    r10 = t41;

    // 0x141047b1d: mov r9, rax
    r9 = v9649;

    // 0x141047b20: xor r9, rdi
    r9 = t42;

    // 0x141047b23: imul r9, rdi
    r9 = t43;

    // 0x141047b27: mov rcx, r9
    rcx = v9706;

    // 0x141047b2a: shr rcx, 0x3c
    rcx = t44;

    // 0x141047b2e: mov rax, r9
    rax = v9706;

    // 0x141047b31: shr rax, 0x20
    rax = t45;

    // 0x141047b35: shr rax, cl
    rax = t46;

    // 0x141047b38: xor r10, rsi
    r10 = t47;

    // 0x141047b3b: imul r10, rdx
    r10 = t48;

    // 0x141047b3f: xor rax, r9
    rax = t49;

    // 0x141047b42: imul rax, rdi
    rax = t50;

    // 0x141047b50: mov rdi, r11
    rdi = v9657;

    // 0x141047b53: xor rdi, rsi
    rdi = t51;

    // 0x141047b56: imul rdi, rsi
    rdi = t52;

    // 0x141047b5a: mov rcx, rdi
    rcx = v9768;

    // 0x141047b5d: shr rcx, 0x3c
    rcx = t53;

    // 0x141047b61: mov rdx, rdi
    rdx = v9768;

    // 0x141047b64: shr rdx, 0x20
    rdx = t54;

    // 0x141047b68: shr rdx, cl
    rdx = t55;

    // 0x141047b6b: xor rdx, rdi
    rdx = t56;

    // 0x141047b6e: imul rdx, rsi
    rdx = t57;

    // 0x141047b72: xor rdx, rax
    rdx = t58;

    // 0x141047b7f: mov rdi, r11
    rdi = v9657;

    // 0x141047b86: xor rdi, rsi
    rdi = t59;

    // 0x141047b89: imul rdi, rsi
    rdi = t60;

    // 0x141047b8d: mov rcx, rdi
    rcx = v9837;

    // 0x141047b90: shr rcx, 0x3c
    rcx = t61;

    // 0x141047b94: mov r9, rdi
    r9 = v9837;

    // 0x141047b97: shr r9, 0x20
    r9 = t62;

    // 0x141047b9b: shr r9, cl
    r9 = t63;

    // 0x141047ba8: xor rcx, rdx
    rcx = t64;

    // 0x141047bab: xor r9, rdi
    r9 = t65;

    // 0x141047bae: imul r9, rsi
    r9 = t66;

    // 0x141047bb2: xor r9, rax
    r9 = t67;

    // 0x141047bbf: xor rdi, r9
    rdi = t68;

    // 0x141047bc2: xor r10, rax
    r10 = t69;

    // 0x141047bd6: add rsi, r10
    rsi = t70;

    // 0x141047bdb: or rdi, rcx
    rdi = t71;

    // 0x141047bde: sete dl
    rdx = t72;

    // 0x141047beb: mov r9, r11
    r9 = v9657;

    // 0x141047bee: xor r9, rdi
    r9 = t73;

    // 0x141047bf1: imul r9, rdi
    r9 = t74;

    // 0x141047bf5: mov rcx, r9
    rcx = v9957;

    // 0x141047bf8: shr rcx, 0x3c
    rcx = t75;

    // 0x141047bfc: mov r10, r9
    r10 = v9957;

    // 0x141047bff: shr r10, 0x20
    r10 = t76;

    // 0x141047c03: shr r10, cl
    r10 = t77;

    // 0x141047c06: xor r10, r9
    r10 = t78;

    // 0x141047c09: imul r10, rdi
    r10 = t79;

    // 0x141047c0d: xor r10, rax
    r10 = t80;

    // 0x141047c20: sete r11b
    r11 = t81;

    // 0x141047c2e: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2833;

    // 0x141047c35: xor rdi, rax
    rdi = v10023;

    // 0x141047c3c: mov rcx, rdi
    rcx = v10034;

    // 0x141047c43: mov r9, rdi
    r9 = v10034;

    // 0x141047c4d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8970;

    // 0x141047c5c: and r11d, edx
    r11 = t82;

    // 0x141047c74: imul rsi, r11
    rsi = t83;

    // 0x141047c82: sub rax, rsi
    rax = t84;

    // 0x141047c85: add rax, 0x6e541
    rax = t85;

    // 0x141047c8b: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3634;

    // 0x141047c92: imul rax, r11
    rax = v10125;

    // 0x141047c96: add rax, rsi
    rax = t86;

    // 0x141047c99: sub r9, rax
    r9 = t87;

    // 0x141047ca6: add rdx, r9
    rdx = t88;

    // 0x141047cb3: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3751;

    // 0x141047cba: xor rdi, rsi
    rdi = t89;

    // 0x141047cbd: imul rdi, rsi
    rdi = t90;

    // 0x141047cc1: mov rcx, rdi
    rcx = v10176;

    // 0x141047cc4: shr rcx, 0x3c
    rcx = t91;

    // 0x141047cc8: mov r8, rdi
    r8 = v10176;

    // 0x141047ccb: shr r8, 0x20
    r8 = t92;

    // 0x141047ccf: shr r8, cl
    r8 = t93;

    // 0x141047cd2: xor r8, rdi
    r8 = t94;

    // 0x141047cd5: imul r8, rsi
    r8 = t95;

    // 0x141047cd9: xor r8, qword ptr [rbp - 0x100]
    r8 = t96;

    // 0x141047ce7: mov r10, qword ptr [rbp - 0x120]
    r10 = v3791;

    // 0x141047cf2: lea rsi, [rax + rdx]
    rsi = v10139;

    // 0x141047d00: sub rdi, rsi
    rdi = t97;

    // 0x141047d03: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4165;

    // 0x141047d0e: mov rcx, r8
    rcx = v10216;

    // 0x141047d11: sub rcx, rax
    rcx = t98;

    // 0x141047d14: sub rcx, rdx
    rcx = v10260;

    // 0x141047d17: sub rcx, rdi
    rcx = v10268;

    // 0x141047d24: add r8, rcx
    r8 = t99;

    // 0x141047d31: mov rbx, qword ptr [rbp - 0x118]
    rbx = v2981;

    // 0x141047d38: xor rbx, r9
    rbx = v10294;

    // 0x141047d3f: mov rcx, rbx
    rcx = v10305;

    // 0x141047d46: mov r14, rbx
    r14 = v10305;

    // 0x141047d65: mov rcx, r14
    rcx = v10345;

    // 0x141047d68: sub rcx, rax
    rcx = t100;

    // 0x141047d6b: sub rcx, rdx
    rcx = v10365;

    // 0x141047d76: sub rcx, rdi
    rcx = v10373;

    // 0x141047d79: sub rcx, r8
    rcx = v10385;

    // 0x141047d86: add rax, rcx
    rax = t101;

    // 0x141047d89: add rsi, qword ptr [rbp - 0x178]
    rsi = t102;

    // 0x141047d90: add rsi, rdi
    rsi = v10411;

    // 0x141047d93: add rsi, r8
    rsi = v10419;

    // 0x141047da0: add rcx, rsi
    rcx = t103;

    // 0x141047dab: add rcx, rax
    rcx = v10437;

    // 0x141047dd0: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4345;

    // 0x141047dd7: imul rcx, r9
    rcx = t104;

    // 0x141047ddb: sub rcx, rax
    rcx = t105;

    // 0x141047de8: add rcx, r12
    rcx = t106;

    // 0x141047deb: imul rcx, r11
    rcx = v10495;

    // 0x141047def: add rcx, rax
    rcx = t107;

    // 0x141047df2: mov r15, rcx
    r15 = v10507;

    // 0x141047df9: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v7648;

    // 0x141047e02: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5187;

    // 0x141047e0f: mov rax, qword ptr [rbp - 0xa0]
    rax = v7694;

    // 0x141047e1d: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5213;

    // 0x141047e3c: sub r9, r15
    r9 = t108;

    // 0x141047e3f: add r9, r12
    r9 = t109;

    // 0x141047e56: mov r15, qword ptr [rbp - 0x40]
    r15 = v5164;

    // 0x141047e94: mov r15, qword ptr [rbp - 0x50]
    r15 = v6412;

    // 0x141047ead: mov rax, qword ptr [rbp - 0x10]
    rax = v7676;

    // 0x141047eef: mov r10, qword ptr [rbp - 0x40]
    r10 = v10733;

    // 0x141047eff: mov r9, rax
    r9 = v10828;

    // 0x141047f18: mov rax, qword ptr [rbp - 0x28]
    rax = v10753;

    // 0x141047f2b: mov rax, qword ptr [rbp - 0x30]
    rax = v10773;

    // 0x141047f5a: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5213;

    // 0x141047f89: or r13, r9
    r13 = v11182;

    // 0x141047f96: and rdx, qword ptr [rbp - 0xe0]
    rdx = t110;

    // 0x141047faa: or rdx, r13
    rdx = v11198;

    // 0x141047fb7: imul rsi, rdx
    rsi = t111;

    // 0x141047fd4: mov rax, qword ptr [rbp - 0x18]
    rax = v10507;

    // 0x141047fd8: add rax, qword ptr [rbp - 0x20]
    rax = v11261;

    // 0x141047fea: sub r12, rax
    r12 = t112;

    // 0x141047fed: add rsi, r12
    rsi = t113;

    // 0x141048044: mov rdx, qword ptr [rbp - 0x10]
    rdx = v10828;

    // 0x1410480c4: mov rax, r12
    rax = v11284;

    // 0x1410480c7: add rax, r13
    rax = v11651;

    // 0x1410480ce: sub rax, rsi
    rax = v11653;

    // 0x1410480d1: add rax, rcx
    rax = v11668;

    // 0x1410480d4: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v10626;

    // 0x1410480db: sub rcx, qword ptr [rbp - 0x20]
    rcx = v11684;

    // 0x1410480df: sub rcx, rsi
    rcx = v11686;

    // 0x1410480e2: add rsi, qword ptr [rbp - 0x18]
    rsi = v11263;

    // 0x1410480ee: sub rcx, rax
    rcx = v11694;

    // 0x1410480f1: add rsi, rax
    rsi = v11702;

    // 0x1410480fe: add rax, rsi
    rax = t114;

    // 0x141048109: add rax, rcx
    rax = v11732;

    // 0x14104811a: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4358;

    // 0x141048121: imul rax, rdx
    rax = t115;

    // 0x141048125: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3751;

    // 0x14104812c: sub rax, rcx
    rax = t116;

    // 0x14104812f: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3634;

    // 0x141048136: imul rax, rsi
    rax = v11773;

    // 0x14104813a: sub rdx, rcx
    rdx = t117;

    // 0x14104813d: sub rdx, rax
    rdx = t118;

    // 0x141048140: add rax, rcx
    rax = t119;

    // 0x14104814b: add rdx, rax
    rdx = v11803;

    // 0x14104815f: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2833;

    // 0x14104816a: mov rcx, rsi
    rcx = v11781;

    // 0x141048171: mov rsi, rdx
    rsi = v11836;

    // 0x141048182: add rdx, rax
    rdx = v11838;

    // 0x141048185: mov r9, rdx
    r9 = v11856;

    // 0x1410481ac: add r10, rax
    r10 = v11868;

    // 0x1410481af: add rsi, rax
    rsi = v11868;

    // 0x1410481b2: mov r11, rsi
    r11 = v11892;

    // 0x1410481b5: mov r13, qword ptr [rbp - 0xf8]
    r13 = v6857;

    // 0x1410481bf: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6427;

    // 0x1410481ca: mov rbx, rcx
    rbx = v11906;

    // 0x1410481d8: mov r14, qword ptr [rbp - 0x80]
    r14 = v6397;

    // 0x1410481e9: mov rsi, r10
    rsi = v11884;

    // 0x1410481f8: add r9, rsi
    r9 = v11970;

    // 0x1410481ff: sub r11, rsi
    r11 = v11900;

    // 0x141048209: mov rax, rbx
    rax = v11917;

    // 0x141048310: mov r12, qword ptr [rbp - 0x180]
    r12 = v2673;

    // 0x141048317: mov rbx, qword ptr [rbp - 0x110]
    rbx = v10449;

    // 0x141048322: mov r9, qword ptr [rbp - 0x18]
    r9 = v11744;

    // 0x14104832b: mov r9, qword ptr [rbp - 0x130]
    r9 = v11815;

    // 0x141048337: mov r9, qword ptr [rbp - 0x188]
    r9 = v4266;

    // 0x141048362: or rdx, r11
    rdx = v12604;

    // 0x141048373: add rax, qword ptr [rbp - 0xd0]
    rax = v12627;

    // 0x14104837a: sub r10, qword ptr [rbp - 0x20]
    r10 = v11884;

    // 0x14104837e: mov r9, qword ptr [rbp - 0x128]
    r9 = v4165;

    // 0x141048389: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11985;

    // 0x14104838d: add rcx, rax
    rcx = v12649;

    // 0x141048390: sub r10, rax
    r10 = v12639;

    // 0x14104839b: add r10, rcx
    r10 = v12655;

    // 0x1410483c2: add rcx, rax
    rcx = v12700;

    // 0x1410483c5: imul rcx, qword ptr [rbp - 0x138]
    rcx = t120;

    // 0x1410483df: mov r8, qword ptr [rbp - 0xb0]
    r8 = v9902;

    // 0x1410483e6: sub rax, r8
    rax = t121;

    // 0x1410483e9: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3634;

    // 0x1410483f0: imul rax, rcx
    rax = v12729;

    // 0x1410483f4: mov r10, qword ptr [rbp - 0x98]
    r10 = v10075;

    // 0x1410483fb: or r10, rcx
    r10 = t122;

    // 0x1410483fe: mov rdi, qword ptr [rbp - 0x168]
    rdi = v4384;

    // 0x141048405: imul rcx, rdi
    rcx = v12752;

    // 0x141048413: imul rdx, rcx
    rdx = t123;

    // 0x141048417: add rdx, qword ptr [rbp - 0x58]
    rdx = t124;

    // 0x141048425: imul rsi, rdi
    rsi = t125;

    // 0x141048433: imul rdi, rcx
    rdi = t126;

    // 0x141048437: add rdi, rsi
    rdi = t127;

    // 0x141048442: add rdi, rdx
    rdi = v12764;

    // 0x14104844d: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v4317;

    // 0x14104846d: mov rsi, qword ptr [rbp - 0x158]
    rsi = v2831;

    // 0x141048474: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v4397;

    // 0x14104847b: sub rdx, rsi
    rdx = t128;

    // 0x14104847e: sub rdx, rcx
    rdx = t129;

    // 0x141048481: mov rdi, rdx
    rdi = v12849;

    // 0x14104848e: add rdx, rdi
    rdx = t130;

    // 0x141048491: imul rdx, qword ptr [rbp - 0x1b0]
    rdx = v12861;

    // 0x1410484a9: add rsi, rdx
    rsi = t131;

    // 0x1410484b4: add rax, r8
    rax = t132;

    // 0x1410484c1: sub rcx, rax
    rcx = t133;

    // 0x1410484c8: lea rdx, [rax + rcx]
    rdx = v12910;

    // 0x1410484cc: mov rdi, qword ptr [rbp - 0x108]
    rdi = v10216;

    // 0x1410484d3: sub rdi, rdx
    rdi = t134;

    // 0x1410484e0: add rsi, rdi
    rsi = t135;

    // 0x1410484e3: mov r8, qword ptr [rbp - 0x118]
    r8 = v10345;

    // 0x1410484ea: sub r8, rdx
    r8 = t136;

    // 0x1410484ed: mov rdi, qword ptr [rbp - 0x140]
    rdi = v4083;

    // 0x1410484f8: sub r8, rsi
    r8 = v12956;

    // 0x141048505: add rdx, r8
    rdx = t137;

    // 0x141048508: add rax, qword ptr [rbp - 0x178]
    rax = t138;

    // 0x14104850f: add rax, rcx
    rax = v12988;

    // 0x141048512: add rax, rsi
    rax = v12996;

    // 0x14104851f: add rcx, rax
    rcx = t139;

    // 0x141048522: mov r8, qword ptr [rbp - 0x148]
    r8 = v4127;

    // 0x14104852d: add rcx, rdx
    rcx = v13014;

    // 0x141048542: mov rsi, r10
    rsi = v12745;

    // 0x141048545: imul rax, r10
    rax = t140;

    // 0x141048553: imul rsi, rcx
    rsi = t141;

    // 0x141048561: add rcx, rsi
    rcx = t142;

    // 0x14104856c: sub rsi, rcx
    rsi = v13057;

    // 0x141048579: add rdx, rsi
    rdx = t143;

    // 0x141048580: sub rsi, rdx
    rsi = v13075;

    // 0x141048583: mov r9, rsi
    r9 = v13097;

    // 0x141048590: add rsi, r9
    rsi = t144;

    // 0x141048597: sub r9, rsi
    r9 = v13105;

    // 0x1410485a4: add rdi, r9
    rdi = t145;

    // 0x1410485ab: add rax, qword ptr [rbp - 0x160]
    rax = t146;

    // 0x1410485b2: add rax, rcx
    rax = v13143;

    // 0x1410485b5: add rax, rdx
    rax = v13151;

    // 0x1410485b8: add rax, rsi
    rax = v13159;

    // 0x1410485bb: add rax, rdi
    rax = v13167;

    // 0x1410485c8: add rcx, rax
    rcx = t147;

    // 0x1410485cb: add rcx, rbx
    rcx = t148;

    // 0x1410485d5: pop rbp
    rbp = v2057;

    // 0x1417ee450: mov rbp, rsp
    rbp = v13214;

    // 0x1417ee45a: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1417ee462: mov rsi, qword ptr [r12 + 0x198]
    rsi = v13028;

    // 0x1417ee474: xor rcx, rsi
    rcx = t149;

    // 0x1417ee486: seta dil
    rdi = t150;

    // 0x1417ee48a: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1417ee4a9: seta r8b
    r8 = t151;

    // 0x1417ee4ad: mov r11, r8
    r11 = v13298;

    // 0x1417ee4bd: mov r8, rsi
    r8 = v13238;

    // 0x1417ee4c5: setb dl
    rdx = t152;

    // 0x1417ee4cf: or rdx, rdi
    rdx = t153;

    // 0x1417ee4d6: add rcx, rax
    rcx = t154;

    // 0x1417ee4e0: sub rsi, rcx
    rsi = t155;

    // 0x1417ee4ed: add r10, rsi
    r10 = t156;

    // 0x1417ee4f0: imul r10, rdx
    r10 = t157;

    // 0x1417ee4f4: add r10, rcx
    r10 = t158;

    // 0x1417ee501: xor rcx, r8
    rcx = t159;

    // 0x1417ee50e: xor rdx, r8
    rdx = t160;

    // 0x1417ee511: mov rsi, r8
    rsi = v13312;

    // 0x1417ee514: sub rdx, rcx
    rdx = t161;

    // 0x1417ee521: add r8, rdx
    r8 = t162;

    // 0x1417ee524: imul r8, r11
    r8 = t163;

    // 0x1417ee528: mov r14, r11
    r14 = v13300;

    // 0x1417ee539: xor rdx, rsi
    rdx = t164;

    // 0x1417ee53c: add r8, rcx
    r8 = t165;

    // 0x1417ee53f: sub rdx, r8
    rdx = t166;

    // 0x1417ee54c: add rcx, rdx
    rcx = t167;

    // 0x1417ee54f: imul rcx, rdi
    rcx = t168;

    // 0x1417ee562: seta dil
    rdi = t169;

    // 0x1417ee574: xor rdx, rsi
    rdx = t170;

    // 0x1417ee577: mov r11, rsi
    r11 = v13405;

    // 0x1417ee57e: sub rdx, r8
    rdx = t171;

    // 0x1417ee581: sub rdx, rcx
    rdx = t172;

    // 0x1417ee58e: add rsi, rdx
    rsi = t173;

    // 0x1417ee591: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v12675;

    // 0x1417ee599: imul rsi, rdi
    rsi = t174;

    // 0x1417ee59d: add r8, rax
    r8 = t175;

    // 0x1417ee5a0: add r8, rcx
    r8 = t176;

    // 0x1417ee5a3: add r8, rsi
    r8 = t177;

    // 0x1417ee5a6: mov rdi, rdx
    rdi = v13559;

    // 0x1417ee5a9: mov rsi, rdx
    rsi = v13559;

    // 0x1417ee5ba: mov rax, rsi
    rax = v13593;

    // 0x1417ee5c0: mov rcx, rax
    rcx = v13604;

    // 0x1417ee5cb: mov r13, r12
    r13 = v12515;

    // 0x1417ee5d8: xor r12, r11
    r12 = t178;

    // 0x1417ee5db: lea r15, [r9 + r12]
    r15 = t179;

    // 0x1417ee5e9: sub r11, r15
    r11 = t180;

    // 0x1417ee5ec: mov rax, qword ptr [r13 + 0x150]
    rax = v12796;

    // 0x1417ee5fa: lea rbx, [r11 + rax]
    rbx = t181;

    // 0x1417ee5fe: imul rbx, r14
    rbx = t182;

    // 0x1417ee60f: mov r14, rdi
    r14 = v13589;

    // 0x1417ee623: add rax, rcx
    rax = v13609;

    // 0x1417ee632: lea rcx, [rax + rsi]
    rcx = v13710;

    // 0x1417ee639: add rsi, rsi
    rsi = v13714;

    // 0x1417ee63c: mov rdi, rcx
    rdi = v13712;

    // 0x1417ee63f: sub rcx, rsi
    rcx = v13712;

    // 0x1417ee642: mov rsi, rax
    rsi = v13694;

    // 0x1417ee658: mov r9, rax
    r9 = v13694;

    // 0x1417ee682: mov rax, qword ptr [r13]
    rax = v12517;

    // 0x1417ee68a: mov rax, qword ptr [r13 + 8]
    rax = v12530;

    // 0x1417ee695: mov rax, qword ptr [r13 + 0x30]
    rax = v12543;

    // 0x1417ee69d: mov rax, qword ptr [r13 + 0x48]
    rax = v12556;

    // 0x1417ee6a8: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x1417ee6b3: mov rax, qword ptr [r13 + 0xf8]
    rax = v2053;

    // 0x1417ee6be: mov rax, qword ptr [r13 + 0x100]
    rax = v12710;

    // 0x1417ee6cc: mov rax, qword ptr [r13 + 0x158]
    rax = v12815;

    // 0x1417ee6d7: mov rax, qword ptr [r13 + 0x170]
    rax = v12891;

    // 0x1417ee6ef: mov r10, qword ptr [rax + r10]
    r10 = v6857;

    // 0x1417ee716: mov r13, qword ptr [rbp - 0x40]
    r13 = v13405;

    // 0x1417ee71a: xor rax, r13
    rax = t183;

    // 0x1417ee71d: add r12, rbx
    r12 = t184;

    // 0x1417ee720: sub rax, r12
    rax = t185;

    // 0x1417ee723: sub r11, rbx
    r11 = t186;

    // 0x1417ee726: add r11, rdx
    r11 = t187;

    // 0x1417ee729: mov r12, qword ptr [rbp - 0x18]
    r12 = v13266;

    // 0x1417ee72d: imul r11, r12
    r11 = t188;

    // 0x1417ee731: sub rax, r11
    rax = t189;

    // 0x1417ee73e: add rcx, rax
    rcx = t190;

    // 0x1417ee741: add rbx, r15
    rbx = t191;

    // 0x1417ee744: add rbx, r11
    rbx = t192;

    // 0x1417ee751: add rax, rbx
    rax = t193;

    // 0x1417ee754: imul rcx, qword ptr [rbp - 0x20]
    rcx = t194;

    // 0x1417ee759: add rax, rcx
    rax = t195;

    // 0x1417ee782: mov rax, rcx
    rax = v14134;

    // 0x1417ee785: mov r9, rcx
    r9 = v14134;

    // 0x1417ee788: xor rax, rsi
    rax = v14138;

    // 0x1417ee78f: mov rcx, rax
    rcx = v14151;

    // 0x1417ee796: mov rdx, rax
    rdx = v14151;

    // 0x1417ee7ad: mov r8, r9
    r8 = v14142;

    // 0x1417ee7b0: xor r8, rdi
    r8 = v14187;

    // 0x1417ee7b7: mov rcx, r8
    rcx = v14198;

    // 0x1417ee7be: mov rax, r8
    rax = v14198;

    // 0x1417ee7e0: mov rdi, r9
    rdi = v14142;

    // 0x1417ee7e3: mov r11, r9
    r11 = v14142;

    // 0x1417ee7e6: xor rdi, rsi
    rdi = v14249;

    // 0x1417ee7ed: mov rcx, rdi
    rcx = v14262;

    // 0x1417ee7f4: mov r9, rdi
    r9 = v14262;

    // 0x1417ee82c: mov rdi, r11
    rdi = v14253;

    // 0x1417ee836: xor rdi, rdx
    rdi = v14328;

    // 0x1417ee83d: mov rcx, rdi
    rcx = v14350;

    // 0x1417ee844: mov r9, rdi
    r9 = v14350;

    // 0x1417ee877: mov rdi, r11
    rdi = v14253;

    // 0x1417ee87a: xor rdi, rsi
    rdi = v14422;

    // 0x1417ee881: mov rcx, rdi
    rcx = v14433;

    // 0x1417ee888: mov r9, rdi
    r9 = v14433;

    // 0x1417ee88f: shr r9, cl
    r9 = v14448;

    // 0x1417ee8b3: mov r11, rax
    r11 = v14494;

    // 0x1417ee8c4: mov rdx, r10
    rdx = v13963;

    // 0x1417ee8ce: mov rcx, rdx
    rcx = v14525;

    // 0x1417ee8d5: mov rdi, rdx
    rdi = v14525;

    // 0x1417ee8ec: mov r9, r10
    r9 = v13963;

    // 0x1417ee8f6: mov rcx, r9
    rcx = v14572;

    // 0x1417ee8fd: mov rdx, r9
    rdx = v14572;

    // 0x1417ee91f: mov rsi, r10
    rsi = v13963;

    // 0x1417ee929: mov rcx, rsi
    rcx = v14634;

    // 0x1417ee930: mov r9, rsi
    r9 = v14634;

    // 0x1417ee962: mov r14, qword ptr [rbp - 8]
    r14 = v13300;

    // 0x1417ee966: mov ebx, r14d
    rbx = t196;

    // 0x1417ee969: and bl, r13b
    rbx = t197;

    // 0x1417ee976: sub rax, r8
    rax = v14715;

    // 0x1417ee979: movzx esi, bl
    rsi = t198;

    // 0x1417ee980: imul rax, rsi
    rax = t199;

    // 0x1417ee99b: mov r9, r10
    r9 = v13963;

    // 0x1417ee9a5: mov rcx, r9
    rcx = v14775;

    // 0x1417ee9ac: mov r11, r9
    r11 = v14775;

    // 0x1417ee9d6: mov r11, rsi
    r11 = v14846;

    // 0x1417ee9e3: mov r9, r10
    r9 = v13963;

    // 0x1417ee9ed: mov rcx, r9
    rcx = v14861;

    // 0x1417ee9f4: mov rbx, r9
    rbx = v14861;

    // 0x1417eea19: add rax, r8
    rax = v14740;

    // 0x1417eea1c: mov rcx, rbx
    rcx = v14921;

    // 0x1417eea1f: sub rcx, rax
    rcx = t200;

    // 0x1417eea2c: add rdx, rcx
    rdx = t201;

    // 0x1417eea33: add rdx, rax
    rdx = v14939;

    // 0x1417eea36: mov rbx, rdx
    rbx = v14971;

    // 0x1417eea43: mov r9, qword ptr [rbp - 0x50]
    r9 = v13589;

    // 0x1417eea47: mov rdx, r9
    rdx = v14983;

    // 0x1417eea4a: xor rdx, rax
    rdx = v14981;

    // 0x1417eea51: mov rcx, rdx
    rcx = v14994;

    // 0x1417eea58: mov rdi, rdx
    rdi = v14994;

    // 0x1417eea6c: mov r8, r9
    r8 = v14983;

    // 0x1417eea6f: mov r11, r9
    r11 = v14983;

    // 0x1417eea72: xor r8, rsi
    r8 = v15023;

    // 0x1417eea79: mov rcx, r8
    rcx = v15036;

    // 0x1417eea80: mov r9, r8
    r9 = v15036;

    // 0x1417eeab2: mov rsi, r11
    rsi = v15027;

    // 0x1417eeab5: xor rsi, rdx
    rsi = v15103;

    // 0x1417eeabc: mov rcx, rsi
    rcx = v15114;

    // 0x1417eeac3: mov r8, rsi
    r8 = v15114;

    // 0x1417eeae4: mov edx, r13d
    rdx = t202;

    // 0x1417eeae7: and dl, r12b
    rdx = t203;

    // 0x1417eeaf4: sub r14, rbx
    r14 = t204;

    // 0x1417eeaf7: movzx edx, dl
    rdx = t205;

    // 0x1417eeafe: imul r14, rdx
    r14 = t206;

    // 0x1417eeb12: mov rsi, r11
    rsi = v15027;

    // 0x1417eeb15: xor rsi, rdx
    rsi = v15218;

    // 0x1417eeb1c: mov rcx, rsi
    rcx = v15229;

    // 0x1417eeb23: mov r8, rsi
    r8 = v15229;

    // 0x1417eeb4c: mov r8, rdx
    r8 = v15300;

    // 0x1417eeb59: mov rsi, r11
    rsi = v15027;

    // 0x1417eeb5c: xor rsi, rdx
    rsi = v15304;

    // 0x1417eeb63: mov rcx, rsi
    rcx = v15315;

    // 0x1417eeb6a: mov r9, rsi
    r9 = v15315;

    // 0x1417eeb7a: mov r11, r8
    r11 = v15346;

    // 0x1417eeb92: mov rax, r9
    rax = v15377;

    // 0x1417eeb95: sub rax, rbx
    rax = t207;

    // 0x1417eeb9c: sub rax, r14
    rax = t208;

    // 0x1417eebad: add r12, rax
    r12 = t209;

    // 0x1417eebba: mov r9, qword ptr [rbp - 0x90]
    r9 = v13857;

    // 0x1417eebc1: imul r10, r9
    r10 = t210;

    // 0x1417eebcf: mov rdx, r10
    rdx = v15449;

    // 0x1417eebd2: xor rdx, rax
    rdx = t211;

    // 0x1417eebd5: imul rdx, rax
    rdx = t212;

    // 0x1417eebd9: mov rcx, rdx
    rcx = v15464;

    // 0x1417eebdc: shr rcx, 0x3c
    rcx = t213;

    // 0x1417eebe0: mov rdi, rdx
    rdi = v15464;

    // 0x1417eebe3: shr rdi, 0x20
    rdi = t214;

    // 0x1417eebe7: shr rdi, cl
    rdi = t215;

    // 0x1417eebf4: mov r8, r10
    r8 = v15449;

    // 0x1417eebf7: xor r8, rsi
    r8 = t216;

    // 0x1417eebfa: imul r8, rsi
    r8 = t217;

    // 0x1417eebfe: mov rcx, r8
    rcx = v15504;

    // 0x1417eec01: shr rcx, 0x3c
    rcx = t218;

    // 0x1417eec05: mov r15, r8
    r15 = v15504;

    // 0x1417eec08: shr r15, 0x20
    r15 = t219;

    // 0x1417eec0c: shr r15, cl
    r15 = t220;

    // 0x1417eec0f: xor rdi, rdx
    rdi = t221;

    // 0x1417eec12: imul rdi, rax
    rdi = t222;

    // 0x1417eec16: xor r15, r8
    r15 = t223;

    // 0x1417eec19: imul r15, rsi
    r15 = t224;

    // 0x1417eec1d: xor r15, rdi
    r15 = t225;

    // 0x1417eec2a: xor rax, r15
    rax = t226;

    // 0x1417eec37: mov rsi, r10
    rsi = v15449;

    // 0x1417eec3a: xor rsi, rdx
    rsi = t227;

    // 0x1417eec3d: imul rsi, rdx
    rsi = t228;

    // 0x1417eec41: mov rcx, rsi
    rcx = v15582;

    // 0x1417eec44: shr rcx, 0x3c
    rcx = t229;

    // 0x1417eec48: mov r8, rsi
    r8 = v15582;

    // 0x1417eec4b: shr r8, 0x20
    r8 = t230;

    // 0x1417eec4f: shr r8, cl
    r8 = t231;

    // 0x1417eec52: xor r8, rsi
    r8 = t232;

    // 0x1417eec55: imul r8, rdx
    r8 = t233;

    // 0x1417eec59: xor r8, rdi
    r8 = t234;

    // 0x1417eec66: xor rdx, r8
    rdx = t235;

    // 0x1417eec73: mov r8, r10
    r8 = v15449;

    // 0x1417eec76: xor r8, rsi
    r8 = t236;

    // 0x1417eec79: imul r8, rsi
    r8 = t237;

    // 0x1417eec7d: mov rcx, r8
    rcx = v15649;

    // 0x1417eec80: shr rcx, 0x3c
    rcx = t238;

    // 0x1417eec84: mov r15, r8
    r15 = v15649;

    // 0x1417eec87: shr r15, 0x20
    r15 = t239;

    // 0x1417eec8b: shr r15, cl
    r15 = t240;

    // 0x1417eec8e: or rdx, rax
    rdx = t241;

    // 0x1417eec91: xor r15, r8
    r15 = t242;

    // 0x1417eec94: imul r15, rsi
    r15 = t243;

    // 0x1417eec98: xor r15, rdi
    r15 = t244;

    // 0x1417eeca5: xor rax, r15
    rax = t245;

    // 0x1417eecac: mov rsi, qword ptr [rbp - 0x20]
    rsi = v13498;

    // 0x1417eecb0: mov ecx, esi
    rcx = t246;

    // 0x1417eecb2: and cl, r13b
    rcx = t247;

    // 0x1417eecb5: lea r13, [r14 + r12]
    r13 = v15205;

    // 0x1417eecb9: add r13, rbx
    r13 = t248;

    // 0x1417eecc6: sub r15, r13
    r15 = t249;

    // 0x1417eecc9: movzx ecx, cl
    rcx = t250;

    // 0x1417eecd0: imul r15, rcx
    r15 = t251;

    // 0x1417eecd6: or rax, rdx
    rax = t252;

    // 0x1417eecd9: sete bl
    rbx = t253;

    // 0x1417eecdc: and ebx, esi
    rbx = t254;

    // 0x1417eecde: mov r11, r9
    r11 = v15447;

    // 0x1417eece1: mov rsi, qword ptr [rbp - 0x28]
    rsi = v13909;

    // 0x1417eece5: sub r11, rsi
    r11 = t255;

    // 0x1417eece8: mov rdx, qword ptr [rbp - 0x60]
    rdx = v14494;

    // 0x1417eecf0: lea r14, [rsi + rdx]
    r14 = v15793;

    // 0x1417eecf4: mov rax, qword ptr [rbp - 0x10]
    rax = v13896;

    // 0x1417eecf8: sub rax, r14
    rax = t256;

    // 0x1417eecfb: imul rax, qword ptr [rbp - 0x38]
    rax = t257;

    // 0x1417eed04: add rdx, rax
    rdx = v15821;

    // 0x1417eed07: sub r11, rdx
    r11 = t258;

    // 0x1417eed0a: neg rdx
    rdx = t259;

    // 0x1417eed0d: mov r8, rdx
    r8 = v15852;

    // 0x1417eed10: sub r8, rsi
    r8 = t260;

    // 0x1417eed13: mov rcx, qword ptr [rbp - 0x68]
    rcx = v13935;

    // 0x1417eed17: lea rsi, [r8 + rcx]
    rsi = t261;

    // 0x1417eed1b: add r8, r10
    r8 = t262;

    // 0x1417eed1e: mov rax, r10
    rax = v15449;

    // 0x1417eed2b: xor rax, r9
    rax = t263;

    // 0x1417eed2e: imul rax, r9
    rax = t264;

    // 0x1417eed32: mov rcx, rax
    rcx = v15893;

    // 0x1417eed35: shr rcx, 0x3c
    rcx = t265;

    // 0x1417eed39: mov r10, rax
    r10 = v15893;

    // 0x1417eed3c: shr r10, 0x20
    r10 = t266;

    // 0x1417eed40: shr r10, cl
    r10 = t267;

    // 0x1417eed43: xor r10, rax
    r10 = t268;

    // 0x1417eed46: imul r10, r9
    r10 = t269;

    // 0x1417eed4a: xor r10, rdi
    r10 = t270;

    // 0x1417eed51: sub r10, qword ptr [rbp - 0x78]
    r10 = t271;

    // 0x1417eed55: sub r10, qword ptr [rbp - 0x80]
    r10 = t272;

    // 0x1417eed59: sub r10, r12
    r10 = v15959;

    // 0x1417eed5c: sub r10, r15
    r10 = t273;

    // 0x1417eed69: add rdi, r10
    rdi = t274;

    // 0x1417eed6c: add r13, qword ptr [rbp - 0x70]
    r13 = t275;

    // 0x1417eed70: add r13, r15
    r13 = t276;

    // 0x1417eed7d: add rax, r13
    rax = t277;

    // 0x1417eed80: imul rdi, rbx
    rdi = t278;

    // 0x1417eed84: add rax, rdi
    rax = t279;

    // 0x1417eed8b: mov r12, qword ptr [rbp - 0x58]
    r12 = v14892;

    // 0x1417eed8f: mov rdi, r12
    rdi = v16042;

    // 0x1417eed96: sub rsi, rdi
    rsi = v15872;

    // 0x1417eed99: mov r15, qword ptr [rbp - 0x48]
    r15 = v15192;

    // 0x1417eed9d: imul rsi, r15
    rsi = t280;

    // 0x1417eeda1: sub rdx, rdi
    rdx = v15852;

    // 0x1417eeda4: sub r8, rdi
    r8 = v15874;

    // 0x1417eeda7: add rdi, rsi
    rdi = v16060;

    // 0x1417eedaa: sub rdx, rsi
    rdx = t281;

    // 0x1417eedad: sub r8, rsi
    r8 = t282;

    // 0x1417eedb0: mov rcx, qword ptr [rbp - 0x10]
    rcx = v15821;

    // 0x1417eedb4: add rcx, r14
    rcx = t283;

    // 0x1417eedb7: sub r11, rdi
    r11 = t284;

    // 0x1417eedba: add rcx, rdi
    rcx = t285;

    // 0x1417eedbd: mov r10, qword ptr [rbp - 8]
    r10 = v15346;

    // 0x1417eedc5: sub rdx, r11
    rdx = v16088;

    // 0x1417eedc8: sub r8, r11
    r8 = v16096;

    // 0x1417eedcb: add rcx, r11
    rcx = v16122;

    // 0x1417eedce: mov rax, qword ptr [rbp - 0x18]
    rax = v15750;

    // 0x1417eedd2: imul rdx, rax
    rdx = t286;

    // 0x1417eedd6: sub r8, rdx
    r8 = t287;

    // 0x1417eedd9: add rcx, rdx
    rcx = t288;

    // 0x1417eede3: imul r8, rbx
    r8 = t289;

    // 0x1417eede7: add rcx, r8
    rcx = t290;

    // 0x1417eedee: mov r11, rbx
    r11 = v15784;

    // 0x1417eedf1: or r11, rax
    r11 = t291;

    // 0x1417eedfe: mov rax, qword ptr [rbp - 0x30]
    rax = v13870;

    // 0x1417eee02: imul rcx, rax
    rcx = t292;

    // 0x1417eee06: imul rcx, r11
    rcx = t293;

    // 0x1417eee0a: add rcx, rax
    rcx = t294;

    // 0x1417eee1b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v13405;

    // 0x1417eee1f: xor rax, rcx
    rax = t295;

    // 0x1417eee22: mov edx, ecx
    rdx = t296;

    // 0x1417eee24: not dl
    rdx = t297;

    // 0x1417eee26: movzx r8d, dl
    r8 = t298;

    // 0x1417eee2a: and r8d, 1
    r8 = t299;

    // 0x1417eee2e: or r8, qword ptr [rbp - 0xe8]
    r8 = t300;

    // 0x1417eee3f: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v13883;

    // 0x1417eee4a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v13589;

    // 0x1417eee4e: sub rdx, rcx
    rdx = v16293;

    // 0x1417eee51: or r10, r15
    r10 = v16058;

    // 0x1417eee54: mov rdi, r15
    rdi = v16058;

    // 0x1417eee57: or r8, r10
    r8 = t301;

    // 0x1417eee5a: mov r14, r8
    r14 = v16318;

    // 0x1417eee5d: or r14, r12
    r14 = v16325;

    // 0x1417eee60: imul r14, rdx
    r14 = t302;

    // 0x1417eee64: mov rbx, r9
    rbx = v16295;

    // 0x1417eee67: sub rbx, rcx
    rbx = v16338;

    // 0x1417eee6a: sub rbx, r14
    rbx = t303;

    // 0x1417eee6d: add r14, rcx
    r14 = v16334;

    // 0x1417eee70: imul rbx, r11
    rbx = t304;

    // 0x1417eee74: add rbx, r14
    rbx = t305;

    // 0x1417eee81: add r15, rax
    r15 = t306;

    // 0x1417eee8e: mov r13, rcx
    r13 = v16299;

    // 0x1417eee95: add r15, r13
    r15 = v16378;

    // 0x1417eee98: imul r15, qword ptr [rbp - 0x38]
    r15 = t307;

    // 0x1417eee9d: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v14253;

    // 0x1417eeea4: add rsi, r15
    rsi = v16402;

    // 0x1417eeeae: sub rdx, r15
    rdx = t308;

    // 0x1417eeeb5: add r15, r12
    r15 = v16402;

    // 0x1417eeeb8: sub r13, r15
    r13 = t309;

    // 0x1417eeebb: add r13, qword ptr [rbp - 0xc0]
    r13 = t310;

    // 0x1417eeec2: imul r13, rdi
    r13 = t311;

    // 0x1417eeec6: add r12, r13
    r12 = v16463;

    // 0x1417eeec9: add rsi, r12
    rsi = t312;

    // 0x1417eeecc: sub rdx, r12
    rdx = t313;

    // 0x1417eeedd: sub rax, r15
    rax = t309;

    // 0x1417eeee0: sub rax, r13
    rax = t314;

    // 0x1417eeee8: mov rcx, rsi
    rcx = v16475;

    // 0x1417eeeeb: add rcx, rdx
    rcx = v16517;

    // 0x1417eeeee: sub rax, rdx
    rax = v16505;

    // 0x1417eeef1: imul rax, r11
    rax = t315;

    // 0x1417eeef5: add rax, rcx
    rax = t316;

    // 0x1417eef02: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v13922;

    // 0x1417eef09: imul rdx, rdi
    rdx = t317;

    // 0x1417eef0d: imul rdx, r11
    rdx = t318;

    // 0x1417eef1b: mov r14, qword ptr [rbp - 0xd8]
    r14 = v13646;

    // 0x1417eef22: imul r15, r14
    r15 = t319;

    // 0x1417eef26: imul r15, r11
    r15 = t320;

    // 0x1417eef2a: add r15, r14
    r15 = t321;

    // 0x1417eef2d: add rdx, rdi
    rdx = t322;

    // 0x1417eef36: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v13963;

    // 0x1417eef4d: mov r13, rcx
    r13 = v16589;

    // 0x1417eef75: mov r12, qword ptr [rbp - 0xd0]
    r12 = v13623;

    // 0x1417eef7c: mov r14, qword ptr [rbp - 0x28]
    r14 = v16023;

    // 0x1417eef84: mov rsi, qword ptr [rbp - 0x10]
    rsi = v16197;

    // 0x1417eef8d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v16237;

    // 0x1417eefd1: mov rax, qword ptr [rbp - 0x68]
    rax = v13935;

    // 0x1417eefd5: sub rax, rdx
    rax = t323;

    // 0x1417eefd8: mov rbx, qword ptr [rbp - 0x18]
    rbx = v15750;

    // 0x1417eefdc: or r8, rbx
    r8 = t324;

    // 0x1417eefdf: mov r13, qword ptr [rbp - 0x88]
    r13 = v15784;

    // 0x1417eefe6: or r8, r13
    r8 = t325;

    // 0x1417eefe9: mov r15, qword ptr [rbp - 0x58]
    r15 = v14892;

    // 0x1417eefed: or r8, r15
    r8 = v16824;

    // 0x1417eeff0: imul r8, rax
    r8 = t326;

    // 0x1417eeff4: add r8, rdx
    r8 = t327;

    // 0x1417eefff: mov r8, qword ptr [rbp - 0xe0]
    r8 = v13948;

    // 0x1417ef006: sub r8, rdi
    r8 = t328;

    // 0x1417ef009: mov r11, rdi
    r11 = v16549;

    // 0x1417ef016: mov rcx, qword ptr [rbp - 0x60]
    rcx = v14494;

    // 0x1417ef030: add r11, rcx
    r11 = v16873;

    // 0x1417ef033: sub rdx, r11
    rdx = t329;

    // 0x1417ef036: mov rsi, qword ptr [rbp - 0x38]
    rsi = v14727;

    // 0x1417ef03a: imul rdx, rsi
    rdx = t330;

    // 0x1417ef03e: add rcx, rdx
    rcx = v16911;

    // 0x1417ef041: sub r8, rcx
    r8 = t331;

    // 0x1417ef044: sub r9, r11
    r9 = t332;

    // 0x1417ef047: lea rcx, [r11 + rdx]
    rcx = t333;

    // 0x1417ef04b: sub r9, rdx
    r9 = t334;

    // 0x1417ef04e: mov r11, r15
    r11 = v16831;

    // 0x1417ef051: or r10, r15
    r10 = v16309;

    // 0x1417ef054: imul r10, r8
    r10 = t335;

    // 0x1417ef058: add rcx, r10
    rcx = t336;

    // 0x1417ef05b: sub r9, r10
    r9 = t337;

    // 0x1417ef05e: sub r8, r10
    r8 = t338;

    // 0x1417ef061: imul r9, rbx
    r9 = t339;

    // 0x1417ef065: add rcx, r9
    rcx = t340;

    // 0x1417ef068: sub r8, r9
    r8 = t341;

    // 0x1417ef06b: imul r8, r13
    r8 = t342;

    // 0x1417ef06f: add r8, rcx
    r8 = t343;

    // 0x1417ef07a: mov r8, qword ptr [rbp - 0xb0]
    r8 = v14921;

    // 0x1417ef081: mov rdx, qword ptr [rbp - 0x98]
    rdx = v15377;

    // 0x1417ef098: mov r9, qword ptr [rbp - 8]
    r9 = v15346;

    // 0x1417ef0a0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v15933;

    // 0x1417ef0a4: sub rdx, r8
    rdx = t344;

    // 0x1417ef0a7: sub rdx, rcx
    rdx = v17059;

    // 0x1417ef0aa: mov r10, rdx
    r10 = v17067;

    // 0x1417ef0b7: add rdx, r10
    rdx = t345;

    // 0x1417ef0ba: add r8, qword ptr [rbp - 0x70]
    r8 = t346;

    // 0x1417ef0be: add r8, rcx
    r8 = v17087;

    // 0x1417ef0cb: add rcx, r8
    rcx = t347;

    // 0x1417ef0ce: imul rdx, r13
    rdx = t348;

    // 0x1417ef0d2: add rcx, rdx
    rcx = t349;

    // 0x1417ef0e7: add rdx, rax
    rdx = v17136;

    // 0x1417ef0ea: imul rdx, rsi
    rdx = t350;

    // 0x1417ef0ee: sub rax, rdx
    rax = t351;

    // 0x1417ef0fb: add rsi, rax
    rsi = t352;

    // 0x1417ef102: sub rax, rsi
    rax = v17150;

    // 0x1417ef10f: add r8, rax
    r8 = t353;

    // 0x1417ef112: imul r8, qword ptr [rbp - 0x48]
    r8 = t354;

    // 0x1417ef117: sub rax, r8
    rax = t355;

    // 0x1417ef124: add rcx, rax
    rcx = t356;

    // 0x1417ef12b: sub rax, rcx
    rax = v17194;

    // 0x1417ef138: add r9, rax
    r9 = t357;

    // 0x1417ef13b: imul r9, rbx
    r9 = t358;

    // 0x1417ef13f: sub rax, r9
    rax = t359;

    // 0x1417ef14c: add r10, rax
    r10 = t360;

    // 0x1417ef14f: imul r10, r13
    r10 = t361;

    // 0x1417ef153: add rdi, qword ptr [rbp - 0xf0]
    rdi = v13268;

    // 0x1417ef15a: add rdi, rdx
    rdi = t362;

    // 0x1417ef15d: add rdi, rsi
    rdi = v17268;

    // 0x1417ef160: add rdi, r8
    rdi = t363;

    // 0x1417ef163: add rdi, rcx
    rdi = v17284;

    // 0x1417ef166: add rdi, r9
    rdi = t364;

    // 0x1417ef169: add rdi, r10
    rdi = t365;

    // 0x1417ef176: add rax, rdi
    rax = t366;

    // 0x1417ef179: add rax, r14
    rax = t367;

    // 0x1417ef183: pop rbp
    rbp = v13209;

    // 0x14049ab66: mov rsp, r12
    rsp = v16679;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v16694;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v16707;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v16368;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v16539;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v16579;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v16571;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v16844;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v17010;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001cc8e: mov rsi, rdx
    rsi = v17416;

    // 0x14001cc91: mov rdi, rcx
    rdi = v17360;

    // 0x14001cc9e: mov rdx, rcx
    rdx = v17360;

    // 0x14001cca1: imul rdx, rax
    rdx = t368;

    // 0x14001cca5: mov r12, rdx
    r12 = v17550;

    // 0x14001cca8: shr r12, 0x20
    r12 = t369;

    // 0x14001ccac: mov rcx, rdx
    rcx = v17550;

    // 0x14001ccaf: shr rcx, 0x3c
    rcx = t370;

    // 0x14001ccb3: shr r12, cl
    r12 = t371;

    // 0x14001ccb6: xor r12, rdx
    r12 = t372;

    // 0x14001ccb9: imul r12, rax
    r12 = t373;

    // 0x14001ccbd: xor r12, rdi
    r12 = t374;

    // 0x14001ccca: imul rax, r12
    rax = t375;

    // 0x14001ccd5: neg rax
    rax = t376;

    // 0x14001cd06: mov rax, r15
    rax = v17623;

    // 0x14001cd0d: pop rbx
    rbx = v17410;

    // 0x14001cd0e: pop rbp
    rbp = v17402;

    // 0x14001cd0f: pop rdi
    rdi = v17412;

    // 0x14001cd10: pop rsi
    rsi = v17380;

    // 0x14001cd11: pop r12
    r12 = v17370;

    // 0x14001cd13: pop r13
    r13 = v17394;

    // 0x14001cd15: pop r14
    r14 = v17372;

    // 0x14001cd17: pop r15
    r15 = v17396;

    // 0x14038d0ae: pop rax
    rax = v17630;

    // 0x14038d0c9: pop rax
    rax = v17887;

    // 0x14038d18b: pop rbx
    rbx = v17640;

    // 0x14038d18c: pop rax
    rax = v17934;

    // 0x1418e9e0f: mov rax, qword ptr [r12]
    rax = v18283;

    // 0x14197346b: mov rbp, rsp
    rbp = v18389;

    // 0x141973479: mov r15, qword ptr [r12 + 0xa8]
    r15 = v17921;

    // 0x141973481: mov r14, qword ptr [r12 + 0xf0]
    r14 = v18012;

    // 0x141973489: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v18350;

    // 0x1419734bf: mov rsi, r14
    rsi = v18424;

    // 0x1419734c2: xor rsi, r9
    rsi = v18457;

    // 0x1419734c9: mov rcx, rsi
    rcx = v18468;

    // 0x1419734d0: mov rdx, rsi
    rdx = v18468;

    // 0x1419734e7: mov rbx, r14
    rbx = v18424;

    // 0x1419734ea: xor rbx, r11
    rbx = v18504;

    // 0x1419734f1: mov rcx, rbx
    rcx = v18515;

    // 0x1419734f8: mov rsi, rbx
    rsi = v18515;

    // 0x141973533: mov r11, r14
    r11 = v18424;

    // 0x141973536: xor r11, rdx
    r11 = v18595;

    // 0x14197353d: mov rcx, r11
    rcx = v18606;

    // 0x141973544: mov rbx, r11
    rbx = v18606;

    // 0x141973573: or rcx, r9
    rcx = v18575;

    // 0x141973583: mov r11, r14
    r11 = v18424;

    // 0x141973586: xor r11, r9
    r11 = v18698;

    // 0x14197358d: mov rcx, r11
    rcx = v18709;

    // 0x141973594: mov rbx, r11
    rbx = v18709;

    // 0x1419735d8: imul rcx, r9
    rcx = v18808;

    // 0x141973612: add rax, r8
    rax = v18889;

    // 0x141973622: mov rdx, r14
    rdx = v18424;

    // 0x141973625: mov r8, r14
    r8 = v18424;

    // 0x14197364f: mov r15, r10
    r15 = v18426;

    // 0x141973667: mov r11, r14
    r11 = v18424;

    // 0x14197366a: xor r11, r8
    r11 = v19001;

    // 0x141973671: mov rcx, r11
    rcx = v19012;

    // 0x141973678: mov r9, r11
    r9 = v19012;

    // 0x141973693: mov r11, r14
    r11 = v18424;

    // 0x141973696: xor r11, r8
    r11 = v19052;

    // 0x14197369d: mov rcx, r11
    rcx = v19063;

    // 0x1419736a4: mov rax, r11
    rax = v19063;

    // 0x1419736d6: mov r11, r14
    r11 = v18424;

    // 0x1419736d9: xor r11, r9
    r11 = v19129;

    // 0x1419736e0: mov rcx, r11
    rcx = v19140;

    // 0x1419736e7: mov r14, r11
    r14 = v19140;

    // 0x1419736ee: shr r14, cl
    r14 = v19155;

    // 0x141973720: mov r10, rdx
    r10 = v18937;

    // 0x141973723: xor r10, r11
    r10 = v19224;

    // 0x14197372a: mov rcx, r10
    rcx = v19235;

    // 0x141973731: mov r14, r10
    r14 = v19235;

    // 0x141973760: mov rax, rcx
    rax = v19303;

    // 0x141973774: or rcx, rax
    rcx = v19336;

    // 0x141973781: imul r8, rcx
    r8 = v19350;

    // 0x14197379c: imul r8, rcx
    r8 = v19366;

    // 0x1419737ad: mov rbx, rcx
    rbx = v19374;

    // 0x1419737d8: imul rdi, qword ptr [rbp - 0x30]
    rdi = v19414;

    // 0x1419737e8: add r11, rcx
    r11 = v19450;

    // 0x1419737f8: mov r14, qword ptr [rbp - 0x48]
    r14 = v18279;

    // 0x1419737fc: mov rcx, qword ptr [r14 + 0xc0]
    rcx = v17996;

    // 0x141973828: mov r10, rdx
    r10 = v18937;

    // 0x14197382b: mov rdi, rdx
    rdi = v18937;

    // 0x14197382e: xor rdi, rax
    rdi = v19523;

    // 0x141973835: mov rcx, rdi
    rcx = v19536;

    // 0x14197383c: mov rdx, rdi
    rdx = v19536;

    // 0x141973850: mov r9, r10
    r9 = v19525;

    // 0x141973853: mov r15, r10
    r15 = v19525;

    // 0x141973856: xor r9, r8
    r9 = v19565;

    // 0x14197385d: mov rcx, r9
    rcx = v19578;

    // 0x141973864: mov r10, r9
    r10 = v19578;

    // 0x141973896: mov r8, r15
    r8 = v19569;

    // 0x141973899: xor r8, rdi
    r8 = v19646;

    // 0x1419738a0: mov rcx, r8
    rcx = v19657;

    // 0x1419738a7: mov r9, r8
    r9 = v19657;

    // 0x1419738d2: mov r9, r15
    r9 = v19569;

    // 0x1419738d5: mov r13, r15
    r13 = v19569;

    // 0x1419738d8: xor r9, rdi
    r9 = v19713;

    // 0x1419738df: mov rcx, r9
    rcx = v19726;

    // 0x1419738e6: mov r10, r9
    r10 = v19726;

    // 0x1419738f7: imul r12, qword ptr [r14 + 0x120]
    r12 = v17643;

    // 0x141973906: imul rbx, qword ptr [r14 + 0x150]
    rbx = v18009;

    // 0x14197390e: mov r15, r14
    r15 = v19479;

    // 0x14197393b: mov r9, r13
    r9 = v19717;

    // 0x141973942: xor r9, r8
    r9 = v19830;

    // 0x141973949: mov rcx, r9
    rcx = v19852;

    // 0x141973950: mov r10, r9
    r10 = v19852;

    // 0x141973982: mov r8, r13
    r8 = v19717;

    // 0x141973985: xor r8, rdx
    r8 = v19918;

    // 0x14197398c: mov rcx, r8
    rcx = v19929;

    // 0x141973993: mov r10, r8
    r10 = v19929;

    // 0x1419739b9: mov rcx, r10
    rcx = v19987;

    // 0x1419739bc: sub rcx, rax
    rcx = v20009;

    // 0x1419739cc: imul rdi, qword ptr [rbp - 0x30]
    rdi = v20021;

    // 0x1419739d1: mov r13, qword ptr [r14 + 0x198]
    r13 = v18335;

    // 0x1419739e6: mov r9, r14
    r9 = v20035;

    // 0x1419739f0: mov rcx, r9
    rcx = v20048;

    // 0x1419739f7: mov rdx, r9
    rdx = v20048;

    // 0x1419739fe: shr rdx, cl
    rdx = v20063;

    // 0x141973a01: add rdi, rax
    rdi = v20029;

    // 0x141973a15: mov r9, r14
    r9 = v20035;

    // 0x141973a1f: mov rcx, r9
    rcx = v20107;

    // 0x141973a26: mov rax, r9
    rax = v20107;

    // 0x141973a37: mov rcx, qword ptr [rbp - 0x58]
    rcx = v18988;

    // 0x141973a3b: mov rbx, qword ptr [rbp - 0x50]
    rbx = v18831;

    // 0x141973a7b: mov rsi, r14
    rsi = v20035;

    // 0x141973a85: mov rcx, rsi
    rcx = v20229;

    // 0x141973a8c: mov r10, rsi
    r10 = v20229;

    // 0x141973a96: mov rcx, qword ptr [r15]
    rcx = v18316;

    // 0x141973a9d: mov rcx, qword ptr [r15 + 8]
    rcx = v17603;

    // 0x141973aa8: mov rcx, qword ptr [r15 + 0x30]
    rcx = v17366;

    // 0x141973ab3: mov rcx, qword ptr [r15 + 0x48]
    rcx = v17652;

    // 0x141973abe: mov rcx, qword ptr [r15 + 0x50]
    rcx = v17658;

    // 0x141973ac9: mov rcx, qword ptr [r15 + 0xe8]
    rcx = v17390;

    // 0x141973ad7: mov rcx, qword ptr [r15 + 0x100]
    rcx = v17661;

    // 0x141973ae5: mov rcx, qword ptr [r15 + 0x158]
    rcx = v17646;

    // 0x141973af3: mov rcx, qword ptr [r15 + 0x170]
    rcx = v17550;

    // 0x141973b0b: mov r15, qword ptr [rbp - 0x28]
    r15 = v18941;

    // 0x141973b0f: mov r12, qword ptr [rbp - 0x20]
    r12 = v18901;

    // 0x141973b24: mov r8, rbx
    r8 = v20149;

    // 0x141973b4b: mov rsi, r14
    rsi = v20035;

    // 0x141973b55: mov rcx, rsi
    rcx = v20460;

    // 0x141973b5c: mov r10, rsi
    r10 = v20460;

    // 0x141973b70: mov r12, qword ptr [rbp - 0x40]
    r12 = v19504;

    // 0x141973baa: mov rcx, r14
    rcx = v20559;

    // 0x141973bb1: mov r11, r14
    r11 = v20559;

    // 0x141973bc2: mov r10, rcx
    r10 = v20597;

    // 0x141973bd7: mov rdx, r11
    rdx = v20628;

    // 0x141973bdd: sub rdx, r9
    rdx = v20648;

    // 0x141973bea: mov r11, r13
    r11 = v20033;

    // 0x141973bf4: mov rcx, r11
    rcx = v20675;

    // 0x141973bfb: mov rax, r11
    rax = v20675;

    // 0x141973c02: shr rax, cl
    rax = v20690;

    // 0x141973c23: mov rsi, r13
    rsi = v20033;

    // 0x141973c2d: mov rcx, rsi
    rcx = v20736;

    // 0x141973c34: mov r11, rsi
    r11 = v20736;

    // 0x141973c69: mov r11, r13
    r11 = v20033;

    // 0x141973c73: mov rcx, r11
    rcx = v20817;

    // 0x141973c7a: mov r14, r11
    r14 = v20817;

    // 0x141973cad: mov rbx, r13
    rbx = v20033;

    // 0x141973cb7: mov rcx, rbx
    rcx = v20901;

    // 0x141973cbe: mov r14, rbx
    r14 = v20901;

    // 0x141973d00: mov rcx, r13
    rcx = v20985;

    // 0x141973d07: mov r10, r13
    r10 = v20985;

    // 0x141973d1b: mov rax, r10
    rax = v21025;

    // 0x141973d21: sub rax, r9
    rax = v21034;

    // 0x141973d24: sub rax, r15
    rax = v21042;

    // 0x141973d43: lea rcx, [rbx + rdi]
    rcx = v20077;

    // 0x141973d47: add rcx, rdx
    rcx = v21085;

    // 0x141973d61: mov r12, qword ptr [rbp - 0x78]
    r12 = v19717;

    // 0x141973d65: xor r12, r14
    r12 = v21105;

    // 0x141973d6c: mov rcx, r12
    rcx = v21116;

    // 0x141973d73: mov r13, r12
    r13 = v21116;

    // 0x141973d8b: sub r13, r9
    r13 = v21163;

    // 0x141973d8e: sub r13, r15
    r13 = v21171;

    // 0x141973d94: mov r9, qword ptr [rbp - 0x58]
    r9 = v18988;

    // 0x141973da2: mov r8, rcx
    r8 = v21198;

    // 0x141973da9: sub r13, rdx
    r13 = v21179;

    // 0x141973dac: sub r13, rax
    r13 = v21217;

    // 0x141973dc0: add rdi, rbx
    rdi = v21243;

    // 0x141973dc3: add rdi, rdx
    rdi = v21251;

    // 0x141973dc6: add rdi, rax
    rdi = v21259;

    // 0x141973dd6: mov rbx, qword ptr [rbp - 0x38]
    rbx = v19303;

    // 0x141973dde: add rax, rcx
    rax = v21277;

    // 0x141973de1: mov rdx, rax
    rdx = v21291;

    // 0x141973df8: mov rsi, qword ptr [rbp - 0x88]
    rsi = v20271;

    // 0x141973e1c: mov rsi, qword ptr [rbp - 8]
    rsi = v20151;

    // 0x141973e20: or rsi, r8
    rsi = v21204;

    // 0x141973e23: mov r15, qword ptr [rbp - 0x20]
    r15 = v20597;

    // 0x141973e27: or r15, r11
    r15 = v20969;

    // 0x141973e2a: mov rax, rsi
    rax = v21353;

    // 0x141973e2d: mov r11, qword ptr [rbp - 0x30]
    r11 = v18790;

    // 0x141973e31: or rax, r11
    rax = v21371;

    // 0x141973e34: mov r12, qword ptr [rbp - 0x70]
    r12 = v19958;

    // 0x141973e38: or rax, r12
    rax = v21373;

    // 0x141973e3b: or rax, r15
    rax = v21382;

    // 0x141973e3e: or rax, rbx
    rax = v21389;

    // 0x141973e41: imul rcx, rax
    rcx = v21333;

    // 0x141973e48: mov rbx, qword ptr [rbp - 0x48]
    rbx = v18279;

    // 0x141973e53: mov rdx, qword ptr [rbp - 0x78]
    rdx = v19717;

    // 0x141973e59: mov rdi, rcx
    rdi = v21441;

    // 0x141973e63: add rdi, rcx
    rdi = v21452;

    // 0x141973e90: or rdi, r14
    rdi = v21511;

    // 0x141973e93: mov rcx, qword ptr [rbp - 0x90]
    rcx = v20284;

    // 0x141973e9a: sub rcx, rdi
    rcx = v21534;

    // 0x141973e9d: imul rcx, rax
    rcx = v21536;

    // 0x141973ea1: add rcx, rdi
    rcx = v21544;

    // 0x141973ea8: mov rcx, qword ptr [rbp - 0x98]
    rcx = v20297;

    // 0x141973eaf: sub rcx, rdx
    rcx = v21567;

    // 0x141973eb2: imul rcx, rax
    rcx = v21569;

    // 0x141973eb6: add rcx, rdx
    rcx = v21577;

    // 0x141973eca: mov r8, qword ptr [rbp - 0xa8]
    r8 = v20323;

    // 0x141973ed1: sub r8, rcx
    r8 = t377;

    // 0x141973ede: add rdi, r8
    rdi = t378;

    // 0x141973eee: imul rdi, rax
    rdi = v21621;

    // 0x141973ef2: add r8, rdi
    r8 = t379;

    // 0x141973efc: mov r8, rdx
    r8 = v21439;

    // 0x141973eff: mov r14, qword ptr [rbp - 0x28]
    r14 = v18941;

    // 0x141973f03: sub r8, r14
    r8 = v21662;

    // 0x141973f06: mov rcx, r12
    rcx = v21380;

    // 0x141973f09: or rcx, r11
    rcx = v21371;

    // 0x141973f1d: sub rdi, r14
    rdi = v21689;

    // 0x141973f20: sub rdi, rcx
    rdi = v21696;

    // 0x141973f34: sub r8, rcx
    r8 = v21666;

    // 0x141973f37: mov r13, qword ptr [rbp - 8]
    r13 = v20151;

    // 0x141973f3f: add rdi, r9
    rdi = v21734;

    // 0x141973f42: sub r8, r9
    r8 = v21724;

    // 0x141973f45: mov r11, qword ptr [rbp - 0x18]
    r11 = v21198;

    // 0x141973f49: mov rcx, r11
    rcx = v21754;

    // 0x141973f4c: or rcx, qword ptr [rbp - 0x38]
    rcx = v19303;

    // 0x141973f50: or rcx, r15
    rcx = v21362;

    // 0x141973f61: mov r12, rdx
    r12 = v21439;

    // 0x141973f64: xor r12, r14
    r12 = v21776;

    // 0x141973f6b: mov rcx, r12
    rcx = v21787;

    // 0x141973f72: mov r9, r12
    r9 = v21787;

    // 0x141973f7c: add r8, rdi
    r8 = v21738;

    // 0x141973f97: xor rdx, rdi
    rdx = v21846;

    // 0x141973f9e: mov rcx, rdx
    rcx = v21855;

    // 0x141973fa5: mov r8, rdx
    r8 = v21855;

    // 0x141973fb9: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v18773;

    // 0x141973fc0: or rdx, qword ptr [rbp - 0x108]
    rdx = v18582;

    // 0x141973fc7: mov rcx, qword ptr [rbp - 0x100]
    rcx = v18669;

    // 0x141973fce: or rcx, rdx
    rcx = v21904;

    // 0x141973fd1: or rcx, r15
    rcx = v21362;

    // 0x141973fd4: mov r15, rcx
    r15 = v21920;

    // 0x141973fed: mov r9, qword ptr [rbp - 0xb8]
    r9 = v20336;

    // 0x141973ff4: mov r8, r9
    r8 = v21955;

    // 0x141973ff7: shr r8, cl
    r8 = t380;

    // 0x141974004: imul rcx, r9
    rcx = t381;

    // 0x141974008: sub r9, r8
    r9 = t382;

    // 0x14197400b: mov r14, r15
    r14 = v21927;

    // 0x14197400e: or r14, r13
    r14 = v21732;

    // 0x141974015: sub rcx, r8
    rcx = t383;

    // 0x141974018: sub rcx, r14
    rcx = v21993;

    // 0x14197401b: sub r9, r14
    r9 = v21972;

    // 0x14197401e: add r14, r8
    r14 = v21959;

    // 0x141974025: add r14, rcx
    r14 = v22017;

    // 0x141974028: sub r9, rcx
    r9 = v22009;

    // 0x14197402b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v19303;

    // 0x141974033: add r9, r14
    r9 = v22029;

    // 0x14197403d: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v19766;

    // 0x141974058: mov rdi, rcx
    rdi = v22085;

    // 0x141974068: lea r9, [r8 + rcx]
    r9 = t384;

    // 0x14197406c: and r9, r11
    r9 = t385;

    // 0x141974073: shr r8, 0x29
    r8 = t386;

    // 0x14197407a: adc r8d, ecx
    r8 = t387;

    // 0x14197407d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v19781;

    // 0x14197408b: shl r8, 0x29
    r8 = t388;

    // 0x14197408f: or r8, r9
    r8 = t389;

    // 0x141974092: or rsi, rdx
    rsi = v22045;

    // 0x141974095: or rsi, r15
    rsi = v21927;

    // 0x141974098: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v20349;

    // 0x14197409f: sub rcx, r8
    rcx = t390;

    // 0x1419740a6: add rcx, r8
    rcx = v22164;

    // 0x1419740b0: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v20310;

    // 0x1419740b7: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v20362;

    // 0x1419740be: sub rdx, rcx
    rdx = t391;

    // 0x1419740c1: imul rdx, rax
    rdx = v22222;

    // 0x1419740c5: add rdx, rcx
    rdx = t392;

    // 0x1419740cf: mov r11, qword ptr [rbp - 0xf0]
    r11 = v19481;

    // 0x1419740d6: mov rsi, qword ptr [rbp - 0x80]
    rsi = v20258;

    // 0x1419740f6: mov rbx, qword ptr [rbp - 0x58]
    rbx = v18988;

    // 0x141974101: mov rdx, qword ptr [rbp - 0x50]
    rdx = v18831;

    // 0x141974135: mov rdi, rsi
    rdi = v22255;

    // 0x141974155: mov r10, rbx
    r10 = v22288;

    // 0x141974192: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v20969;

    // 0x1419741aa: mov r15, qword ptr [rbp - 0x48]
    r15 = v18279;

    // 0x141974202: mov r12, r15
    r12 = v22528;

    // 0x141974236: mov rcx, qword ptr [rbp - 0x70]
    rcx = v19958;

    // 0x141974256: add rcx, rdx
    rcx = v22747;

    // 0x141974259: imul rcx, qword ptr [rbp - 0x30]
    rcx = v22749;

    // 0x141974273: sub rdx, rsi
    rdx = v22761;

    // 0x141974288: sub rdx, rdi
    rdx = v22783;

    // 0x14197429c: sub rdx, r8
    rdx = v22805;

    // 0x1419742b1: sub rdx, r9
    rdx = v22827;

    // 0x1419742c6: add rax, r11
    rax = v22253;

    // 0x1419742cc: add rax, rsi
    rax = v22879;

    // 0x1419742cf: add rax, rdi
    rax = v22887;

    // 0x1419742d2: add rax, r8
    rax = v22895;

    // 0x1419742d5: add rax, r9
    rax = v22903;

    // 0x1419742d8: add rax, r10
    rax = v22911;

    // 0x1419742f6: pop rbp
    rbp = v17643;

    // 0x141eba933: mov rax, qword ptr [r12]
    rax = v21299;

    // 0x14197346b: mov rbp, rsp
    rbp = v23038;

    // 0x14197346e: sub rsp, 0x118
    rsp = 0x7fff001fed18;

    // 0x141973479: mov r15, qword ptr [r12 + 0xa8]
    r15 = v17921;

    // 0x141973481: mov r14, qword ptr [r12 + 0xf0]
    r14 = v21816;

    // 0x141973489: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v22999;

    // 0x1419734a5: sub rdi, r15
    rdi = 0xfffffffffffffd20;

    // 0x1419734bf: mov rsi, r14
    rsi = v23073;

    // 0x1419734c2: xor rsi, r9
    rsi = v23106;

    // 0x1419734c9: mov rcx, rsi
    rcx = v23117;

    // 0x1419734d0: mov rdx, rsi
    rdx = v23117;

    // 0x1419734e7: mov rbx, r14
    rbx = v23073;

    // 0x1419734ea: xor rbx, r11
    rbx = v23153;

    // 0x1419734f1: mov rcx, rbx
    rcx = v23164;

    // 0x1419734f8: mov rsi, rbx
    rsi = v23164;

    // 0x141973509: imul rsi, r11
    rsi = 0xc12fb881921a49b4;

    // 0x141973533: mov r11, r14
    r11 = v23073;

    // 0x141973536: xor r11, rdx
    r11 = v23244;

    // 0x14197353d: mov rcx, r11
    rcx = v23255;

    // 0x141973544: mov rbx, r11
    rbx = v23255;

    // 0x141973573: or rcx, r9
    rcx = v23224;

    // 0x141973583: mov r11, r14
    r11 = v23073;

    // 0x141973586: xor r11, r9
    r11 = v23347;

    // 0x14197358d: mov rcx, r11
    rcx = v23358;

    // 0x141973594: mov rbx, r11
    rbx = v23358;

    // 0x1419735d8: imul rcx, r9
    rcx = v23457;

    // 0x1419735ff: sub r13, r15
    r13 = 0xfffffffffffffd18;

    // 0x14197360e: imul r8, r9
    r8 = v23522;

    // 0x141973622: mov rdx, r14
    rdx = v23073;

    // 0x141973625: mov r8, r14
    r8 = v23073;

    // 0x14197364f: mov r15, r10
    r15 = v23075;

    // 0x141973667: mov r11, r14
    r11 = v23073;

    // 0x14197366a: xor r11, r8
    r11 = v23650;

    // 0x141973671: mov rcx, r11
    rcx = v23661;

    // 0x141973678: mov r9, r11
    r9 = v23661;

    // 0x141973693: mov r11, r14
    r11 = v23073;

    // 0x141973696: xor r11, r8
    r11 = v23701;

    // 0x14197369d: mov rcx, r11
    rcx = v23712;

    // 0x1419736a4: mov rax, r11
    rax = v23712;

    // 0x1419736d6: mov r11, r14
    r11 = v23073;

    // 0x1419736d9: xor r11, r9
    r11 = v23778;

    // 0x1419736e0: mov rcx, r11
    rcx = v23789;

    // 0x1419736e7: mov r14, r11
    r14 = v23789;

    // 0x1419736ee: shr r14, cl
    r14 = v23804;

    // 0x1419736f8: and r8d, r10d
    r8 = 0x0;

    // 0x141973712: sete r9b
    r9 = 0x0;

    // 0x141973716: movabs r11, 0xa6ced96bacc5d515
    r11 = 0xa6ced96bacc5d515;

    // 0x141973720: mov r10, rdx
    r10 = v23586;

    // 0x141973723: xor r10, r11
    r10 = v23873;

    // 0x141973726: imul r10, r11
    r10 = 0x6f0428c3dbadf3b9;

    // 0x14197372a: mov rcx, r10
    rcx = v23884;

    // 0x141973731: mov r14, r10
    r14 = v23884;

    // 0x141973742: xor r14, rax
    r14 = 0xcd4839fae1d04264;

    // 0x141973760: mov rax, rcx
    rax = v23952;

    // 0x14197376c: or bl, cl
    rbx = 0x690375dac0bb2fd;

    // 0x14197376e: movzx ecx, bl
    rcx = 0xfd;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t393;
    *(uint8_t*)0x7fff001fee4e = t394;
    *(uint8_t*)0x7fff001fee4d = t395;
    *(uint8_t*)0x7fff001fee4c = t396;
    *(uint8_t*)0x7fff001fee4b = t397;
    *(uint8_t*)0x7fff001fee4a = t398;
    *(uint8_t*)0x7fff001fee49 = t399;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t400;
    *(uint8_t*)0x7fff001fee76 = t401;
    *(uint8_t*)0x7fff001fee75 = t402;
    *(uint8_t*)0x7fff001fee74 = t403;
    *(uint8_t*)0x7fff001fee73 = t404;
    *(uint8_t*)0x7fff001fee72 = t405;
    *(uint8_t*)0x7fff001fee71 = t406;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t407;
    *(uint8_t*)0x7fff001fee96 = t408;
    *(uint8_t*)0x7fff001fee95 = t409;
    *(uint8_t*)0x7fff001fee94 = t410;
    *(uint8_t*)0x7fff001fee93 = t411;
    *(uint8_t*)0x7fff001fee92 = t412;
    *(uint8_t*)0x7fff001fee91 = t413;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t414;
    *(uint8_t*)0x7fff001feece = t415;
    *(uint8_t*)0x7fff001feecd = t416;
    *(uint8_t*)0x7fff001feecc = t417;
    *(uint8_t*)0x7fff001feecb = t418;
    *(uint8_t*)0x7fff001feeca = t419;
    *(uint8_t*)0x7fff001feec9 = t420;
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
    *(uint8_t*)0x7fff001fee27 = t421;
    *(uint8_t*)0x7fff001fee26 = t422;
    *(uint8_t*)0x7fff001fee25 = t423;
    *(uint8_t*)0x7fff001fee24 = t424;
    *(uint8_t*)0x7fff001fee23 = t425;
    *(uint8_t*)0x7fff001fee22 = t426;
    *(uint8_t*)0x7fff001fee21 = t427;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t428;
    *(uint8_t*)0x7fff001fef2e = t429;
    *(uint8_t*)0x7fff001fef2d = t430;
    *(uint8_t*)0x7fff001fef2c = t431;
    *(uint8_t*)0x7fff001fef2b = t432;
    *(uint8_t*)0x7fff001fef2a = t433;
    *(uint8_t*)0x7fff001fef29 = t434;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t435;
    *(uint8_t*)0x7fff001fef3e = t436;
    *(uint8_t*)0x7fff001fef3d = t437;
    *(uint8_t*)0x7fff001fef3c = t438;
    *(uint8_t*)0x7fff001fef3b = t439;
    *(uint8_t*)0x7fff001fef3a = t440;
    *(uint8_t*)0x7fff001fef39 = t441;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t442;
    *(uint8_t*)0x7fff001fef46 = t443;
    *(uint8_t*)0x7fff001fef45 = t444;
    *(uint8_t*)0x7fff001fef44 = t445;
    *(uint8_t*)0x7fff001fef43 = t446;
    *(uint8_t*)0x7fff001fef42 = t447;
    *(uint8_t*)0x7fff001fef41 = t448;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t449;
    *(uint8_t*)0x7fff001fef66 = t450;
    *(uint8_t*)0x7fff001fef65 = t451;
    *(uint8_t*)0x7fff001fef64 = t452;
    *(uint8_t*)0x7fff001fef63 = t453;
    *(uint8_t*)0x7fff001fef62 = t454;
    *(uint8_t*)0x7fff001fef61 = t455;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t456;
    *(uint8_t*)0x7fff001fef96 = t457;
    *(uint8_t*)0x7fff001fef95 = t458;
    *(uint8_t*)0x7fff001fef94 = t459;
    *(uint8_t*)0x7fff001fef93 = t460;
    *(uint8_t*)0x7fff001fef92 = t461;
    *(uint8_t*)0x7fff001fef91 = t462;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t463;
    *(uint8_t*)0x7fff001fef9e = t464;
    *(uint8_t*)0x7fff001fef9d = t465;
    *(uint8_t*)0x7fff001fef9c = t466;
    *(uint8_t*)0x7fff001fef9b = t467;
    *(uint8_t*)0x7fff001fef9a = t468;
    *(uint8_t*)0x7fff001fef99 = t469;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t470;
    *(uint8_t*)0x7fff001fefb6 = t471;
    *(uint8_t*)0x7fff001fefb5 = t472;
    *(uint8_t*)0x7fff001fefb4 = t473;
    *(uint8_t*)0x7fff001fefb3 = t474;
    *(uint8_t*)0x7fff001fefb2 = t475;
    *(uint8_t*)0x7fff001fefb1 = t476;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403baee4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14298182d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14298183b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14298184d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x142981862: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x1410466eb: push rbp
    *(uint8_t*)0x7fff001fee37 = t449;
    *(uint8_t*)0x7fff001fee36 = t450;
    *(uint8_t*)0x7fff001fee35 = t451;
    *(uint8_t*)0x7fff001fee34 = t452;
    *(uint8_t*)0x7fff001fee33 = t453;
    *(uint8_t*)0x7fff001fee32 = t454;
    *(uint8_t*)0x7fff001fee31 = t455;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410466f9: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v2673;

    // 0x14104670f: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v2833;

    // 0x141046731: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd9dbe4be5c6ebecc;

    // 0x141046738: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2867;

    // 0x14104675a: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2893;

    // 0x14104675e: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xf0;
    *(uint64_t*)0x7fff001fecd8 = v2831;

    // 0x1410467fa: mov qword ptr [rbp - 0x118], r15
    *(uint64_t*)0x7fff001fed18 = v2981;

    // 0x141046823: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v3066;

    // 0x14104687b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14104688b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3274;

    // 0x14104689c: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3298;

    // 0x1410468d1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x5e87202449dc42f;

    // 0x1410468d7: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3385;

    // 0x1410468e7: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x5e87202449dc430;

    // 0x141046994: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v3508;

    // 0x1410469aa: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3417;

    // 0x1410469b0: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v3634;

    // 0x1410469ff: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x41709d7b311d4ac;

    // 0x141046a7e: cmp r10, rcx
    *(bytes<0>*)<sym> = t477;

    // 0x141046a92: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = t478;
    *(uint8_t*)0x7fff001fecfe = t479;
    *(uint8_t*)0x7fff001fecfd = t480;
    *(uint8_t*)0x7fff001fecfc = t481;
    *(uint8_t*)0x7fff001fecfb = t482;
    *(uint8_t*)0x7fff001fecfa = t483;
    *(uint8_t*)0x7fff001fecf9 = t484;
    *(uint64_t*)0x7fff001fecf8 = v3751;

    // 0x141046abe: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t485;
    *(uint8_t*)0x7fff001fed36 = t486;
    *(uint8_t*)0x7fff001fed35 = t487;
    *(uint8_t*)0x7fff001fed34 = t488;
    *(uint8_t*)0x7fff001fed33 = t489;
    *(uint8_t*)0x7fff001fed32 = t490;
    *(uint8_t*)0x7fff001fed31 = t491;
    *(uint64_t*)0x7fff001fed30 = v3805;

    // 0x141046ad2: cmp r14, rcx
    *(bytes<0>*)<sym> = t492;

    // 0x141046b12: cmp r15, rcx
    *(bytes<0>*)<sym> = t493;

    // 0x141046b1d: and ecx, r10d
    *(bytes<0>*)<sym> = t494;

    // 0x141046b26: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4083;

    // 0x141046b46: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4127;

    // 0x141046b53: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4147;

    // 0x141046b64: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4165;

    // 0x141046b6b: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3791;

    // 0x141046b78: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4205;

    // 0x141046ba3: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4248;

    // 0x141046baf: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0xdd;
    *(uint8_t*)0x7fff001fecae = 0x13;
    *(uint8_t*)0x7fff001fecad = 0xd2;
    *(uint8_t*)0x7fff001fecac = 0x6a;
    *(uint8_t*)0x7fff001fecab = 0xe5;
    *(uint8_t*)0x7fff001fecaa = 0x6;
    *(uint8_t*)0x7fff001feca9 = 0x4c;
    *(uint64_t*)0x7fff001feca8 = v4266;

    // 0x141046bc0: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4283;

    // 0x141046bea: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t495;
    *(uint8_t*)0x7fff001fec8e = t496;
    *(uint8_t*)0x7fff001fec8d = t497;
    *(uint8_t*)0x7fff001fec8c = t498;
    *(uint8_t*)0x7fff001fec8b = t499;
    *(uint8_t*)0x7fff001fec8a = t500;
    *(uint8_t*)0x7fff001fec89 = t501;
    *(uint64_t*)0x7fff001fec88 = v4317;

    // 0x141046bf5: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x1d;
    *(uint8_t*)0x7fff001fecbe = 0x82;
    *(uint8_t*)0x7fff001fecbd = 0x2;
    *(uint8_t*)0x7fff001fecbc = 0xe;
    *(uint8_t*)0x7fff001fecbb = 0xb1;
    *(uint8_t*)0x7fff001fecba = 0x37;
    *(uint8_t*)0x7fff001fecb9 = 0xc8;
    *(uint64_t*)0x7fff001fecb8 = v4332;

    // 0x141046c00: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t502;
    *(uint8_t*)0x7fff001fed56 = t503;
    *(uint8_t*)0x7fff001fed55 = t504;
    *(uint8_t*)0x7fff001fed54 = t505;
    *(uint8_t*)0x7fff001fed53 = t506;
    *(uint8_t*)0x7fff001fed52 = t507;
    *(uint8_t*)0x7fff001fed51 = t508;
    *(uint64_t*)0x7fff001fed50 = v4345;

    // 0x141046c0b: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t509;
    *(uint8_t*)0x7fff001fed06 = t510;
    *(uint8_t*)0x7fff001fed05 = t511;
    *(uint8_t*)0x7fff001fed04 = t512;
    *(uint8_t*)0x7fff001fed03 = t513;
    *(uint8_t*)0x7fff001fed02 = t514;
    *(uint8_t*)0x7fff001fed01 = t515;
    *(uint64_t*)0x7fff001fed00 = v4358;

    // 0x141046c19: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x40;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x3d;
    *(uint64_t*)0x7fff001fecd0 = v4371;

    // 0x141046c27: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t516;
    *(uint8_t*)0x7fff001fecce = t517;
    *(uint8_t*)0x7fff001feccd = t518;
    *(uint8_t*)0x7fff001feccc = t519;
    *(uint8_t*)0x7fff001feccb = t520;
    *(uint8_t*)0x7fff001fecca = t521;
    *(uint8_t*)0x7fff001fecc9 = t522;
    *(uint64_t*)0x7fff001fecc8 = v4384;

    // 0x141046c35: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t523;
    *(uint8_t*)0x7fff001fec96 = t524;
    *(uint8_t*)0x7fff001fec95 = t525;
    *(uint8_t*)0x7fff001fec94 = t526;
    *(uint8_t*)0x7fff001fec93 = t527;
    *(uint8_t*)0x7fff001fec92 = t528;
    *(uint8_t*)0x7fff001fec91 = t529;
    *(uint64_t*)0x7fff001fec90 = v4397;

    // 0x141046d64: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4707;

    // 0x141046e20: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4921;

    // 0x141046e6c: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v5000;

    // 0x141046ec1: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v2848;

    // 0x141046f07: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5164;

    // 0x141046f23: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v5187;

    // 0x141046f32: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5191;

    // 0x141046f3e: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v5246;

    // 0x141046f4d: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5263;

    // 0x141046f55: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v5278;

    // 0x141046f60: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v5293;

    // 0x141046f75: mov dword ptr [rbp - 0xa8], edi
    *(uint32_t*)0x7fff001fed88 = 0x2fcbcf43;

    // 0x141046f7f: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v5332;

    // 0x141046fcc: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v5213;

    // 0x141046fe7: cmp r9w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047002: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14104700c: mov dword ptr [rbp - 0x80], r9d
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x141047013: cmp si, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14104703f: cmp bx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047061: mov dword ptr [rbp - 0x14c], r10d
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x2;
    *(uint8_t*)0x7fff001fece4 = 0xa8;
    *(uint32_t*)0x7fff001fece4 = 0x2a8;

    // 0x14104707e: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v5713;

    // 0x14104708f: mov qword ptr [rbp - 0xf0], r13
    *(uint64_t*)0x7fff001fed40 = v5746;

    // 0x1410470ac: cmp r8w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410470c5: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410470ed: test r9d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14104710e: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14104711a: cmp r15w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047130: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14104713a: mov dword ptr [rbp - 0x150], r11d
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint8_t*)0x7fff001fece0 = 0x1;
    *(uint32_t*)0x7fff001fece0 = 0x1;

    // 0x14104716d: cmp word ptr [rbp - 0x64], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047182: test esi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410471e4: mov dword ptr [rbp - 0x10], ebx
    *(uint32_t*)0x7fff001fee20 = 0x97;

    // 0x1410471ea: cmp word ptr [rbp - 0xf0], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047206: test r10d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047223: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047234: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047241: cmp word ptr [rbp - 0x44], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047256: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v6397;

    // 0x141047261: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v6412;

    // 0x14104726f: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v6427;

    // 0x14104728c: mov qword ptr [rax + r12], r13
    *(uint64_t*)0x7fff001fed58 = v6446;

    // 0x1410472a8: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410472c6: test esi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410472d2: cmp word ptr [rbp - 0x10], r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410473de: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v6857;

    // 0x141047407: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v6907;

    // 0x141047422: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v6874;

    // 0x141047442: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14104744c: cmp ax, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047496: cmp cx, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410474a3: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410474b9: cmp dx, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410474ca: test r11d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047508: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7350;

    // 0x141047517: cmp word ptr [rbp - 0x58], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047528: test r14d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047537: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14104754a: test r11d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410475b7: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v7618;

    // 0x1410475d2: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v7648;

    // 0x14104760f: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v7694;

    // 0x141047641: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v7676;

    // 0x14104764b: cmp bx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047655: cmp dx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14104765f: mov dword ptr [rbp - 0x58], ebx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x141047677: cmp ax, dx
    *(bytes<0>*)<sym> = 0x3f1;

    // 0x141047694: cmp r9w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410476d2: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v8043;

    // 0x1410476e8: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v8072;

    // 0x141047703: cmp si, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14104770d: mov dword ptr [rbp - 0x74], r9d
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x141047711: mov dword ptr [rbp - 0x78], r11d
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x14104771b: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047744: cmp r8w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14104774b: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x141047759: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047770: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x141047773: cmp dx, r8w
    *(bytes<0>*)<sym> = 0x239;

    // 0x141047790: mov dword ptr [rbp - 0x6c], edi
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x1410477ab: cmp word ptr [rbp - 0x44], r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410477fc: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x3f2;

    // 0x141047801: mov dword ptr [rbp - 0x44], edi
    *(uint32_t*)0x7fff001fedec = 0x3f2;

    // 0x141047807: cmp word ptr [rbp - 0xf0], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047823: test r9d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047839: cmp r9w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047851: test esi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047879: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047888: cmp word ptr [rbp - 0x44], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410478a6: cmp bx, r9w
    *(bytes<0>*)<sym> = 0x3f2;

    // 0x14104795a: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v8970;

    // 0x1410479a4: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v9002;

    // 0x1410479ad: cmp bx, r11w
    *(bytes<0>*)<sym> = 0xfc0f;

    // 0x1410479b7: cmp ax, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410479df: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v9188;

    // 0x1410479f4: mov dword ptr [rbp - 0x20], r11d
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1410479fb: cmp dx, r13w
    *(bytes<0>*)<sym> = 0xfdc7;

    // 0x141047a08: test r10d, 0x3ff
    *(bytes<0>*)<sym> = 0x239;

    // 0x141047a1e: cmp r12w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047a30: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047a72: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v9454;

    // 0x141047a76: cmp r14w, r12w
    *(bytes<0>*)<sym> = 0xfc0e;

    // 0x141047a88: test r15d, 0x3ff
    *(bytes<0>*)<sym> = 0x3f2;

    // 0x141047a98: cmp r9w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047aac: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047b82: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t530;
    *(uint8_t*)0x7fff001fedde = t531;
    *(uint8_t*)0x7fff001feddd = t532;
    *(uint8_t*)0x7fff001feddc = t533;
    *(uint8_t*)0x7fff001feddb = t534;
    *(uint8_t*)0x7fff001fedda = t535;
    *(uint8_t*)0x7fff001fedd9 = t536;
    *(uint64_t*)0x7fff001fedd8 = v9657;

    // 0x141047bc5: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t537;
    *(uint8_t*)0x7fff001fed86 = t538;
    *(uint8_t*)0x7fff001fed85 = t539;
    *(uint8_t*)0x7fff001fed84 = t540;
    *(uint8_t*)0x7fff001fed83 = t541;
    *(uint8_t*)0x7fff001fed82 = t542;
    *(uint8_t*)0x7fff001fed81 = t543;
    *(uint64_t*)0x7fff001fed80 = v9902;

    // 0x141047c1d: cmp r10, rax
    *(bytes<0>*)<sym> = t544;

    // 0x141047c58: mov dword ptr [rcx + r10], r8d
    *(uint32_t*)0x7fff001fed58 = 0xff28e7f1;

    // 0x141047c5c: and r11d, edx
    *(bytes<0>*)<sym> = t545;

    // 0x141047c5f: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t546;
    *(uint8_t*)0x7fff001fed9e = t547;
    *(uint8_t*)0x7fff001fed9d = t548;
    *(uint8_t*)0x7fff001fed9c = t549;
    *(uint8_t*)0x7fff001fed9b = t550;
    *(uint8_t*)0x7fff001fed9a = t551;
    *(uint8_t*)0x7fff001fed99 = t552;
    *(uint64_t*)0x7fff001fed98 = v10075;

    // 0x141047ce0: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t553;
    *(uint8_t*)0x7fff001fed2e = t554;
    *(uint8_t*)0x7fff001fed2d = t555;
    *(uint8_t*)0x7fff001fed2c = t556;
    *(uint8_t*)0x7fff001fed2b = t557;
    *(uint8_t*)0x7fff001fed2a = t558;
    *(uint8_t*)0x7fff001fed29 = t559;
    *(uint64_t*)0x7fff001fed28 = v10216;

    // 0x141047d5e: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0xb4;
    *(uint8_t*)0x7fff001fed1e = 0x72;
    *(uint8_t*)0x7fff001fed1d = 0xd1;
    *(uint8_t*)0x7fff001fed1c = 0xdc;
    *(uint8_t*)0x7fff001fed1b = 0x5e;
    *(uint8_t*)0x7fff001fed1a = 0xd3;
    *(uint8_t*)0x7fff001fed19 = 0x5;
    *(uint64_t*)0x7fff001fed18 = v10345;

    // 0x141047dae: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t560;
    *(uint8_t*)0x7fff001fed26 = t561;
    *(uint8_t*)0x7fff001fed25 = t562;
    *(uint8_t*)0x7fff001fed24 = t563;
    *(uint8_t*)0x7fff001fed23 = t564;
    *(uint8_t*)0x7fff001fed22 = t565;
    *(uint8_t*)0x7fff001fed21 = t566;
    *(uint64_t*)0x7fff001fed20 = v10449;

    // 0x141047df5: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t567;
    *(uint8_t*)0x7fff001fee1e = t568;
    *(uint8_t*)0x7fff001fee1d = t569;
    *(uint8_t*)0x7fff001fee1c = t570;
    *(uint8_t*)0x7fff001fee1b = t571;
    *(uint8_t*)0x7fff001fee1a = t572;
    *(uint8_t*)0x7fff001fee19 = t573;
    *(uint64_t*)0x7fff001fee18 = v10507;

    // 0x141047e42: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t574;
    *(uint8_t*)0x7fff001fed8e = t575;
    *(uint8_t*)0x7fff001fed8d = t576;
    *(uint8_t*)0x7fff001fed8c = t577;
    *(uint8_t*)0x7fff001fed8b = t578;
    *(uint8_t*)0x7fff001fed8a = t579;
    *(uint8_t*)0x7fff001fed89 = t580;
    *(uint64_t*)0x7fff001fed88 = v10626;

    // 0x141047e4d: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v10645;

    // 0x141047e7d: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v10733;

    // 0x141047e87: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v10753;

    // 0x141047e90: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v10773;

    // 0x141047e9e: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047ea7: mov dword ptr [rbp - 0x90], eax
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x141047eb6: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047ebc: mov dword ptr [rbp - 0x50], edx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x141047ec1: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047ec9: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047ed3: mov dword ptr [rbp - 0x100], r12d
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x141047edc: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047ee2: mov dword ptr [rbp - 4], ecx
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x141047ef7: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x141047f02: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v10828;

    // 0x141047f09: mov dword ptr [rbp - 0xa0], edx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x141047f4e: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141047f54: mov dword ptr [rbp - 0xb8], edx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x141047f79: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x141047fce: mov dword ptr [rbp - 0xe0], ebx
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x141047fdc: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t581;
    *(uint8_t*)0x7fff001fee1e = t582;
    *(uint8_t*)0x7fff001fee1d = t583;
    *(uint8_t*)0x7fff001fee1c = t584;
    *(uint8_t*)0x7fff001fee1b = t585;
    *(uint8_t*)0x7fff001fee1a = t586;
    *(uint8_t*)0x7fff001fee19 = t587;
    *(uint64_t*)0x7fff001fee18 = v11263;

    // 0x141048000: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141048009: test r15d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14104801c: cmp dword ptr [rbp - 0x28], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141048036: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141048056: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14104805f: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141048072: cmp dword ptr [rbp - 0x30], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141048084: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141048095: cmp dword ptr [rbp - 0xe0], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410480a1: cmp dword ptr [rbp - 0xc0], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x14104810c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t588;
    *(uint8_t*)0x7fff001fee1e = t589;
    *(uint8_t*)0x7fff001fee1d = t590;
    *(uint8_t*)0x7fff001fee1c = t591;
    *(uint8_t*)0x7fff001fee1b = t592;
    *(uint8_t*)0x7fff001fee1a = t593;
    *(uint8_t*)0x7fff001fee19 = t594;
    *(uint64_t*)0x7fff001fee18 = v11744;

    // 0x14104814e: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t595;
    *(uint8_t*)0x7fff001fed06 = t596;
    *(uint8_t*)0x7fff001fed05 = t597;
    *(uint8_t*)0x7fff001fed04 = t598;
    *(uint8_t*)0x7fff001fed03 = t599;
    *(uint8_t*)0x7fff001fed02 = t600;
    *(uint8_t*)0x7fff001fed01 = t601;
    *(uint64_t*)0x7fff001fed00 = v11815;

    // 0x1410481f4: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v11970;

    // 0x1410481fb: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v11985;

    // 0x141048202: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v12004;

    // 0x141048237: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v12089;

    // 0x14104823e: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xfe855cf3;

    // 0x141048244: mov dword ptr [rbp - 0x28], r11d
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x14104824f: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xfe855cf3;

    // 0x141048257: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14104827c: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x19;

    // 0x141048281: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410482a7: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x19;

    // 0x1410482b4: cmp dword ptr [rbp - 0x38], ebx
    *(bytes<0>*)<sym> = 0xffffffe7;

    // 0x1410482bd: test r13d, r13d
    *(bytes<0>*)<sym> = 0x19;

    // 0x1410482cc: cmp r9d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0xffffffe7;

    // 0x1410482ea: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410482ff: test r15d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14104830d: cmp ebx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14104831e: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t602;
    *(uint8_t*)0x7fff001fee46 = t603;
    *(uint8_t*)0x7fff001fee45 = t604;
    *(uint8_t*)0x7fff001fee44 = t605;
    *(uint8_t*)0x7fff001fee43 = t606;
    *(uint8_t*)0x7fff001fee42 = t607;
    *(uint8_t*)0x7fff001fee41 = t608;
    *(uint64_t*)0x7fff001fee40 = v12517;

    // 0x141048326: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t609;
    *(uint8_t*)0x7fff001fee4e = t610;
    *(uint8_t*)0x7fff001fee4d = t611;
    *(uint8_t*)0x7fff001fee4c = t612;
    *(uint8_t*)0x7fff001fee4b = t613;
    *(uint8_t*)0x7fff001fee4a = t614;
    *(uint8_t*)0x7fff001fee49 = t615;
    *(uint64_t*)0x7fff001fee48 = v12530;

    // 0x141048332: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t616;
    *(uint8_t*)0x7fff001fee76 = t617;
    *(uint8_t*)0x7fff001fee75 = t618;
    *(uint8_t*)0x7fff001fee74 = t619;
    *(uint8_t*)0x7fff001fee73 = t620;
    *(uint8_t*)0x7fff001fee72 = t621;
    *(uint8_t*)0x7fff001fee71 = t622;
    *(uint64_t*)0x7fff001fee70 = v12543;

    // 0x14104833e: mov qword ptr [r12 + 0x48], r9
    *(uint64_t*)0x7fff001fee88 = v12556;

    // 0x14104839e: mov qword ptr [r12 + 0xf0], r10
    *(uint64_t*)0x7fff001fef30 = v12675;

    // 0x1410483cd: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t623;
    *(uint8_t*)0x7fff001fef46 = t624;
    *(uint8_t*)0x7fff001fef45 = t625;
    *(uint8_t*)0x7fff001fef44 = t626;
    *(uint8_t*)0x7fff001fef43 = t627;
    *(uint8_t*)0x7fff001fef42 = t628;
    *(uint8_t*)0x7fff001fef41 = t629;
    *(uint64_t*)0x7fff001fef40 = v12710;

    // 0x141048445: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t630;
    *(uint8_t*)0x7fff001fef96 = t631;
    *(uint8_t*)0x7fff001fef95 = t632;
    *(uint8_t*)0x7fff001fef94 = t633;
    *(uint8_t*)0x7fff001fef93 = t634;
    *(uint8_t*)0x7fff001fef92 = t635;
    *(uint8_t*)0x7fff001fef91 = t636;
    *(uint64_t*)0x7fff001fef90 = v12796;

    // 0x141048454: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t637;
    *(uint8_t*)0x7fff001fef9e = t638;
    *(uint8_t*)0x7fff001fef9d = t639;
    *(uint8_t*)0x7fff001fef9c = t640;
    *(uint8_t*)0x7fff001fef9b = t641;
    *(uint8_t*)0x7fff001fef9a = t642;
    *(uint8_t*)0x7fff001fef99 = t643;
    *(uint64_t*)0x7fff001fef98 = v12815;

    // 0x1410484ac: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t644;
    *(uint8_t*)0x7fff001fefb6 = t645;
    *(uint8_t*)0x7fff001fefb5 = t646;
    *(uint8_t*)0x7fff001fefb4 = t647;
    *(uint8_t*)0x7fff001fefb3 = t648;
    *(uint8_t*)0x7fff001fefb2 = t649;
    *(uint8_t*)0x7fff001fefb1 = t650;
    *(uint64_t*)0x7fff001fefb0 = v12891;

    // 0x141048530: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t651;
    *(uint8_t*)0x7fff001fefde = t652;
    *(uint8_t*)0x7fff001fefdd = t653;
    *(uint8_t*)0x7fff001fefdc = t654;
    *(uint8_t*)0x7fff001fefdb = t655;
    *(uint8_t*)0x7fff001fefda = t656;
    *(uint8_t*)0x7fff001fefd9 = t657;
    *(uint64_t*)0x7fff001fefd8 = v13028;

    // 0x1417ee44f: push rbp
    *(uint8_t*)0x7fff001fee37 = t658;
    *(uint8_t*)0x7fff001fee36 = t659;
    *(uint8_t*)0x7fff001fee35 = t660;
    *(uint8_t*)0x7fff001fee34 = t661;
    *(uint8_t*)0x7fff001fee33 = t662;
    *(uint8_t*)0x7fff001fee32 = t663;
    *(uint8_t*)0x7fff001fee31 = t664;
    *(uint64_t*)0x7fff001fee30 = v13209;

    // 0x1417ee483: cmp rsi, rdx
    *(bytes<0>*)<sym> = t665;

    // 0x1417ee492: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v13268;

    // 0x1417ee4a6: cmp rsi, rdx
    *(bytes<0>*)<sym> = t666;

    // 0x1417ee4ba: cmp rsi, rdx
    *(bytes<0>*)<sym> = t667;

    // 0x1417ee4c8: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v13316;

    // 0x1417ee4d2: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v13266;

    // 0x1417ee52b: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v13300;

    // 0x1417ee55f: cmp rsi, rdx
    *(bytes<0>*)<sym> = t668;

    // 0x1417ee566: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v13498;

    // 0x1417ee57a: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t669;
    *(uint8_t*)0x7fff001fedf6 = t670;
    *(uint8_t*)0x7fff001fedf5 = t671;
    *(uint8_t*)0x7fff001fedf4 = t672;
    *(uint8_t*)0x7fff001fedf3 = t673;
    *(uint8_t*)0x7fff001fedf2 = t674;
    *(uint8_t*)0x7fff001fedf1 = t675;
    *(uint64_t*)0x7fff001fedf0 = v13405;

    // 0x1417ee5f3: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t676;
    *(uint8_t*)0x7fff001fed5e = t677;
    *(uint8_t*)0x7fff001fed5d = t678;
    *(uint8_t*)0x7fff001fed5c = t679;
    *(uint8_t*)0x7fff001fed5b = t680;
    *(uint8_t*)0x7fff001fed5a = t681;
    *(uint8_t*)0x7fff001fed59 = t682;
    *(uint64_t*)0x7fff001fed58 = v13646;

    // 0x1417ee612: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v13589;

    // 0x1417ee66f: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417ee678: cmp rdi, r9
    *(bytes<0>*)<sym> = v13773;

    // 0x1417ee67b: mov qword ptr [rbp - 0xd0], r13
    *(uint64_t*)0x7fff001fed60 = v13623;

    // 0x1417ee686: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t683;
    *(uint8_t*)0x7fff001fedc6 = t684;
    *(uint8_t*)0x7fff001fedc5 = t685;
    *(uint8_t*)0x7fff001fedc4 = t686;
    *(uint8_t*)0x7fff001fedc3 = t687;
    *(uint8_t*)0x7fff001fedc2 = t688;
    *(uint8_t*)0x7fff001fedc1 = t689;
    *(uint64_t*)0x7fff001fedc0 = v13844;

    // 0x1417ee68e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t690;
    *(uint8_t*)0x7fff001feda6 = t691;
    *(uint8_t*)0x7fff001feda5 = t692;
    *(uint8_t*)0x7fff001feda4 = t693;
    *(uint8_t*)0x7fff001feda3 = t694;
    *(uint8_t*)0x7fff001feda2 = t695;
    *(uint8_t*)0x7fff001feda1 = t696;
    *(uint64_t*)0x7fff001feda0 = v13857;

    // 0x1417ee699: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t697;
    *(uint8_t*)0x7fff001fee06 = t698;
    *(uint8_t*)0x7fff001fee05 = t699;
    *(uint8_t*)0x7fff001fee04 = t700;
    *(uint8_t*)0x7fff001fee03 = t701;
    *(uint8_t*)0x7fff001fee02 = t702;
    *(uint8_t*)0x7fff001fee01 = t703;
    *(uint64_t*)0x7fff001fee00 = v13870;

    // 0x1417ee6a1: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v13883;

    // 0x1417ee6af: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t704;
    *(uint8_t*)0x7fff001fee26 = t705;
    *(uint8_t*)0x7fff001fee25 = t706;
    *(uint8_t*)0x7fff001fee24 = t707;
    *(uint8_t*)0x7fff001fee23 = t708;
    *(uint8_t*)0x7fff001fee22 = t709;
    *(uint8_t*)0x7fff001fee21 = t710;
    *(uint64_t*)0x7fff001fee20 = v13896;

    // 0x1417ee6ba: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t711;
    *(uint8_t*)0x7fff001fee0e = t712;
    *(uint8_t*)0x7fff001fee0d = t713;
    *(uint8_t*)0x7fff001fee0c = t714;
    *(uint8_t*)0x7fff001fee0b = t715;
    *(uint8_t*)0x7fff001fee0a = t716;
    *(uint8_t*)0x7fff001fee09 = t717;
    *(uint64_t*)0x7fff001fee08 = v13909;

    // 0x1417ee6c5: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t718;
    *(uint8_t*)0x7fff001fed6e = t719;
    *(uint8_t*)0x7fff001fed6d = t720;
    *(uint8_t*)0x7fff001fed6c = t721;
    *(uint8_t*)0x7fff001fed6b = t722;
    *(uint8_t*)0x7fff001fed6a = t723;
    *(uint8_t*)0x7fff001fed69 = t724;
    *(uint64_t*)0x7fff001fed68 = v13922;

    // 0x1417ee6d3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t725;
    *(uint8_t*)0x7fff001fedce = t726;
    *(uint8_t*)0x7fff001fedcd = t727;
    *(uint8_t*)0x7fff001fedcc = t728;
    *(uint8_t*)0x7fff001fedcb = t729;
    *(uint8_t*)0x7fff001fedca = t730;
    *(uint8_t*)0x7fff001fedc9 = t731;
    *(uint64_t*)0x7fff001fedc8 = v13935;

    // 0x1417ee6de: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t732;
    *(uint8_t*)0x7fff001fed56 = t733;
    *(uint8_t*)0x7fff001fed55 = t734;
    *(uint8_t*)0x7fff001fed54 = t735;
    *(uint8_t*)0x7fff001fed53 = t736;
    *(uint8_t*)0x7fff001fed52 = t737;
    *(uint8_t*)0x7fff001fed51 = t738;
    *(uint64_t*)0x7fff001fed50 = v13948;

    // 0x1417ee705: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v13996;

    // 0x1417ee766: mov qword ptr [rcx + r8], rax
    *(uint8_t*)0x7fff001ff00f = t739;
    *(uint8_t*)0x7fff001ff00e = t740;
    *(uint8_t*)0x7fff001ff00d = t741;
    *(uint8_t*)0x7fff001ff00c = t742;
    *(uint8_t*)0x7fff001ff00b = t743;
    *(uint8_t*)0x7fff001ff00a = t744;
    *(uint8_t*)0x7fff001ff009 = t745;
    *(uint64_t*)0x7fff001ff008 = v14111;

    // 0x1417ee82f: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v14253;

    // 0x1417ee8a6: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa865a3e6e1e51f9a;

    // 0x1417ee8b6: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v14494;

    // 0x1417ee966: mov ebx, r14d
    *(bytes<0>*)<sym> = t746;

    // 0x1417ee979: movzx esi, bl
    *(bytes<0>*)<sym> = t747;
    *(bytes<0>*)<sym> = t748;

    // 0x1417ee97c: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t749;
    *(uint8_t*)0x7fff001fedfe = t750;
    *(uint8_t*)0x7fff001fedfd = t751;
    *(uint8_t*)0x7fff001fedfc = t752;
    *(uint8_t*)0x7fff001fedfb = t753;
    *(uint8_t*)0x7fff001fedfa = t754;
    *(uint8_t*)0x7fff001fedf9 = t755;
    *(uint64_t*)0x7fff001fedf8 = v14727;

    // 0x1417ee994: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v13963;

    // 0x1417ee9cf: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xee289abc83673db5;

    // 0x1417eea04: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v14892;

    // 0x1417eea12: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v14921;

    // 0x1417eeae4: mov edx, r13d
    *(bytes<0>*)<sym> = t756;

    // 0x1417eeaf7: movzx edx, dl
    *(bytes<0>*)<sym> = t757;
    *(bytes<0>*)<sym> = t758;

    // 0x1417eeafa: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t759;
    *(uint8_t*)0x7fff001fedee = t760;
    *(uint8_t*)0x7fff001feded = t761;
    *(uint8_t*)0x7fff001fedec = t762;
    *(uint8_t*)0x7fff001fedeb = t763;
    *(uint8_t*)0x7fff001fedea = t764;
    *(uint8_t*)0x7fff001fede9 = t765;
    *(uint64_t*)0x7fff001fede8 = v15192;

    // 0x1417eeb46: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x71c034d3191e2aa9;

    // 0x1417eeb7d: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v15346;

    // 0x1417eeb8b: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v15377;

    // 0x1417eeb98: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t766;
    *(uint8_t*)0x7fff001fedbe = t767;
    *(uint8_t*)0x7fff001fedbd = t768;
    *(uint8_t*)0x7fff001fedbc = t769;
    *(uint8_t*)0x7fff001fedbb = t770;
    *(uint8_t*)0x7fff001fedba = t771;
    *(uint8_t*)0x7fff001fedb9 = t772;
    *(uint64_t*)0x7fff001fedb8 = v14979;

    // 0x1417eeb9f: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t773;
    *(uint8_t*)0x7fff001fedb6 = t774;
    *(uint8_t*)0x7fff001fedb5 = t775;
    *(uint8_t*)0x7fff001fedb4 = t776;
    *(uint8_t*)0x7fff001fedb3 = t777;
    *(uint8_t*)0x7fff001fedb2 = t778;
    *(uint8_t*)0x7fff001fedb1 = t779;
    *(uint64_t*)0x7fff001fedb0 = v15205;

    // 0x1417eecb0: mov ecx, esi
    *(bytes<0>*)<sym> = t780;

    // 0x1417eecc9: movzx ecx, cl
    *(bytes<0>*)<sym> = t781;
    *(bytes<0>*)<sym> = t782;

    // 0x1417eeccc: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t783;
    *(uint8_t*)0x7fff001fee1e = t784;
    *(uint8_t*)0x7fff001fee1d = t785;
    *(uint8_t*)0x7fff001fee1c = t786;
    *(uint8_t*)0x7fff001fee1b = t787;
    *(uint8_t*)0x7fff001fee1a = t788;
    *(uint8_t*)0x7fff001fee19 = t789;
    *(uint64_t*)0x7fff001fee18 = v15750;

    // 0x1417eecdc: and ebx, esi
    *(bytes<0>*)<sym> = t790;

    // 0x1417eed00: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t791;
    *(uint8_t*)0x7fff001fee26 = t792;
    *(uint8_t*)0x7fff001fee25 = t793;
    *(uint8_t*)0x7fff001fee24 = t794;
    *(uint8_t*)0x7fff001fee23 = t795;
    *(uint8_t*)0x7fff001fee22 = t796;
    *(uint8_t*)0x7fff001fee21 = t797;
    *(uint64_t*)0x7fff001fee20 = v15821;

    // 0x1417eed4d: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t798;
    *(uint8_t*)0x7fff001fee16 = t799;
    *(uint8_t*)0x7fff001fee15 = t800;
    *(uint8_t*)0x7fff001fee14 = t801;
    *(uint8_t*)0x7fff001fee13 = t802;
    *(uint8_t*)0x7fff001fee12 = t803;
    *(uint8_t*)0x7fff001fee11 = t804;
    *(uint64_t*)0x7fff001fee10 = v15933;

    // 0x1417eed87: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t805;
    *(uint8_t*)0x7fff001fee0e = t806;
    *(uint8_t*)0x7fff001fee0d = t807;
    *(uint8_t*)0x7fff001fee0c = t808;
    *(uint8_t*)0x7fff001fee0b = t809;
    *(uint8_t*)0x7fff001fee0a = t810;
    *(uint8_t*)0x7fff001fee09 = t811;
    *(uint64_t*)0x7fff001fee08 = v16023;

    // 0x1417eeddc: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t812;
    *(uint8_t*)0x7fff001fedae = t813;
    *(uint8_t*)0x7fff001fedad = t814;
    *(uint8_t*)0x7fff001fedac = t815;
    *(uint8_t*)0x7fff001fedab = t816;
    *(uint8_t*)0x7fff001fedaa = t817;
    *(uint8_t*)0x7fff001feda9 = t818;
    *(uint64_t*)0x7fff001feda8 = v15784;

    // 0x1417eedea: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t819;
    *(uint8_t*)0x7fff001fee26 = t820;
    *(uint8_t*)0x7fff001fee25 = t821;
    *(uint8_t*)0x7fff001fee24 = t822;
    *(uint8_t*)0x7fff001fee23 = t823;
    *(uint8_t*)0x7fff001fee22 = t824;
    *(uint8_t*)0x7fff001fee21 = t825;
    *(uint64_t*)0x7fff001fee20 = v16197;

    // 0x1417eee0d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t826;
    *(uint8_t*)0x7fff001fee06 = t827;
    *(uint8_t*)0x7fff001fee05 = t828;
    *(uint8_t*)0x7fff001fee04 = t829;
    *(uint8_t*)0x7fff001fee03 = t830;
    *(uint8_t*)0x7fff001fee02 = t831;
    *(uint8_t*)0x7fff001fee01 = t832;
    *(uint64_t*)0x7fff001fee00 = v16237;

    // 0x1417eee22: mov edx, ecx
    *(bytes<0>*)<sym> = t833;

    // 0x1417eee26: movzx r8d, dl
    *(bytes<0>*)<sym> = t834;
    *(bytes<0>*)<sym> = t835;

    // 0x1417eee2a: and r8d, 1
    *(bytes<0>*)<sym> = t836;

    // 0x1417eef5a: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x710999;

    // 0x1417eef72: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x290f3ec;

    // 0x1417eef80: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t837;
    *(uint8_t*)0x7fff001fee46 = t838;
    *(uint8_t*)0x7fff001fee45 = t839;
    *(uint8_t*)0x7fff001fee44 = t840;
    *(uint8_t*)0x7fff001fee43 = t841;
    *(uint8_t*)0x7fff001fee42 = t842;
    *(uint8_t*)0x7fff001fee41 = t843;
    *(uint64_t*)0x7fff001fee40 = v16681;

    // 0x1417eef88: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t844;
    *(uint8_t*)0x7fff001fee4e = t845;
    *(uint8_t*)0x7fff001fee4d = t846;
    *(uint8_t*)0x7fff001fee4c = t847;
    *(uint8_t*)0x7fff001fee4b = t848;
    *(uint8_t*)0x7fff001fee4a = t849;
    *(uint8_t*)0x7fff001fee49 = t850;
    *(uint64_t*)0x7fff001fee48 = v16694;

    // 0x1417eef91: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t851;
    *(uint8_t*)0x7fff001fee76 = t852;
    *(uint8_t*)0x7fff001fee75 = t853;
    *(uint8_t*)0x7fff001fee74 = t854;
    *(uint8_t*)0x7fff001fee73 = t855;
    *(uint8_t*)0x7fff001fee72 = t856;
    *(uint8_t*)0x7fff001fee71 = t857;
    *(uint64_t*)0x7fff001fee70 = v16707;

    // 0x1417eef96: mov qword ptr [r12 + 0x48], rbx
    *(uint8_t*)0x7fff001fee8f = t858;
    *(uint8_t*)0x7fff001fee8e = t859;
    *(uint8_t*)0x7fff001fee8d = t860;
    *(uint8_t*)0x7fff001fee8c = t861;
    *(uint8_t*)0x7fff001fee8b = t862;
    *(uint8_t*)0x7fff001fee8a = t863;
    *(uint8_t*)0x7fff001fee89 = t864;
    *(uint64_t*)0x7fff001fee88 = v16368;

    // 0x1417eef9b: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t865;
    *(uint8_t*)0x7fff001fef36 = t866;
    *(uint8_t*)0x7fff001fef35 = t867;
    *(uint8_t*)0x7fff001fef34 = t868;
    *(uint8_t*)0x7fff001fef33 = t869;
    *(uint8_t*)0x7fff001fef32 = t870;
    *(uint8_t*)0x7fff001fef31 = t871;
    *(uint64_t*)0x7fff001fef30 = v16539;

    // 0x1417eefa3: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t872;
    *(uint8_t*)0x7fff001fef46 = t873;
    *(uint8_t*)0x7fff001fef45 = t874;
    *(uint8_t*)0x7fff001fef44 = t875;
    *(uint8_t*)0x7fff001fef43 = t876;
    *(uint8_t*)0x7fff001fef42 = t877;
    *(uint8_t*)0x7fff001fef41 = t878;
    *(uint64_t*)0x7fff001fef40 = v16579;

    // 0x1417eefaf: mov qword ptr [r12 + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t879;
    *(uint8_t*)0x7fff001fef96 = t880;
    *(uint8_t*)0x7fff001fef95 = t881;
    *(uint8_t*)0x7fff001fef94 = t882;
    *(uint8_t*)0x7fff001fef93 = t883;
    *(uint8_t*)0x7fff001fef92 = t884;
    *(uint8_t*)0x7fff001fef91 = t885;
    *(uint64_t*)0x7fff001fef90 = v16571;

    // 0x1417eeff7: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t886;
    *(uint8_t*)0x7fff001fef9e = t887;
    *(uint8_t*)0x7fff001fef9d = t888;
    *(uint8_t*)0x7fff001fef9c = t889;
    *(uint8_t*)0x7fff001fef9b = t890;
    *(uint8_t*)0x7fff001fef9a = t891;
    *(uint8_t*)0x7fff001fef99 = t892;
    *(uint64_t*)0x7fff001fef98 = v16844;

    // 0x1417ef072: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t893;
    *(uint8_t*)0x7fff001fefb6 = t894;
    *(uint8_t*)0x7fff001fefb5 = t895;
    *(uint8_t*)0x7fff001fefb4 = t896;
    *(uint8_t*)0x7fff001fefb3 = t897;
    *(uint8_t*)0x7fff001fefb2 = t898;
    *(uint8_t*)0x7fff001fefb1 = t899;
    *(uint64_t*)0x7fff001fefb0 = v17010;

    // 0x1417ef0d5: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t900;
    *(uint8_t*)0x7fff001fefde = t901;
    *(uint8_t*)0x7fff001fefdd = t902;
    *(uint8_t*)0x7fff001fefdc = t903;
    *(uint8_t*)0x7fff001fefdb = t904;
    *(uint8_t*)0x7fff001fefda = t905;
    *(uint8_t*)0x7fff001fefd9 = t906;
    *(uint64_t*)0x7fff001fefd8 = v17117;

    // 0x14049ab76: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xab;
    *(uint64_t*)0x7fff001feff8 = 0x14049ab7a;

    // 0x14001cc7e: push r15
    *(uint8_t*)0x7fff001feff7 = t907;
    *(uint8_t*)0x7fff001feff6 = t908;
    *(uint8_t*)0x7fff001feff5 = t909;
    *(uint8_t*)0x7fff001feff4 = t910;
    *(uint8_t*)0x7fff001feff3 = t911;
    *(uint8_t*)0x7fff001feff2 = t912;
    *(uint8_t*)0x7fff001feff1 = t913;
    *(uint64_t*)0x7fff001feff0 = v17396;

    // 0x14001cc80: push r14
    *(uint8_t*)0x7fff001fefef = t914;
    *(uint8_t*)0x7fff001fefee = t915;
    *(uint8_t*)0x7fff001fefed = t916;
    *(uint8_t*)0x7fff001fefec = t917;
    *(uint8_t*)0x7fff001fefeb = t918;
    *(uint8_t*)0x7fff001fefea = t919;
    *(uint8_t*)0x7fff001fefe9 = t920;
    *(uint64_t*)0x7fff001fefe8 = v17372;

    // 0x14001cc82: push r13
    *(uint8_t*)0x7fff001fefe7 = t921;
    *(uint8_t*)0x7fff001fefe6 = t922;
    *(uint8_t*)0x7fff001fefe5 = t923;
    *(uint8_t*)0x7fff001fefe3 = t924;
    *(uint8_t*)0x7fff001fefe2 = t925;
    *(uint8_t*)0x7fff001fefe1 = t926;
    *(uint64_t*)0x7fff001fefe0 = v17394;

    // 0x14001cc84: push r12
    *(uint8_t*)0x7fff001fefdf = t927;
    *(uint8_t*)0x7fff001fefde = t928;
    *(uint8_t*)0x7fff001fefdd = t929;
    *(uint8_t*)0x7fff001fefdc = t930;
    *(uint8_t*)0x7fff001fefdb = t931;
    *(uint8_t*)0x7fff001fefda = t932;
    *(uint8_t*)0x7fff001fefd9 = t933;
    *(uint64_t*)0x7fff001fefd8 = v17370;

    // 0x14001cc86: push rsi
    *(uint8_t*)0x7fff001fefd7 = t934;
    *(uint8_t*)0x7fff001fefd6 = t935;
    *(uint8_t*)0x7fff001fefd5 = t936;
    *(uint8_t*)0x7fff001fefd4 = t937;
    *(uint8_t*)0x7fff001fefd3 = t938;
    *(uint8_t*)0x7fff001fefd2 = t939;
    *(uint8_t*)0x7fff001fefd1 = t940;
    *(uint64_t*)0x7fff001fefd0 = v17380;

    // 0x14001cc87: push rdi
    *(uint8_t*)0x7fff001fefcf = t941;
    *(uint8_t*)0x7fff001fefce = t942;
    *(uint8_t*)0x7fff001fefcd = t943;
    *(uint8_t*)0x7fff001fefcc = t944;
    *(uint8_t*)0x7fff001fefcb = t945;
    *(uint8_t*)0x7fff001fefca = t946;
    *(uint8_t*)0x7fff001fefc9 = t947;
    *(uint64_t*)0x7fff001fefc8 = v17412;

    // 0x14001cc88: push rbp
    *(uint8_t*)0x7fff001fefc7 = t948;
    *(uint8_t*)0x7fff001fefc6 = t949;
    *(uint8_t*)0x7fff001fefc5 = t950;
    *(uint8_t*)0x7fff001fefc4 = t951;
    *(uint8_t*)0x7fff001fefc3 = t952;
    *(uint8_t*)0x7fff001fefc2 = t953;
    *(uint8_t*)0x7fff001fefc1 = t954;
    *(uint64_t*)0x7fff001fefc0 = v17402;

    // 0x14001cc89: push rbx
    *(uint8_t*)0x7fff001fefbf = t955;
    *(uint8_t*)0x7fff001fefbe = t956;
    *(uint8_t*)0x7fff001fefbd = t957;
    *(uint8_t*)0x7fff001fefbc = t958;
    *(uint8_t*)0x7fff001fefbb = t959;
    *(uint8_t*)0x7fff001fefba = t960;
    *(uint8_t*)0x7fff001fefb9 = t961;
    *(uint64_t*)0x7fff001fefb8 = v17410;

    // 0x14001ccdb: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14049ab82: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xab;
    *(uint64_t*)0x7fff001fee38 = 0x14049ab87;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee48 = v17603;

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
    *(uint8_t*)0x7fff001fee77 = t962;
    *(uint8_t*)0x7fff001fee76 = t963;
    *(uint8_t*)0x7fff001fee75 = t964;
    *(uint8_t*)0x7fff001fee74 = t965;
    *(uint8_t*)0x7fff001fee73 = t966;
    *(uint8_t*)0x7fff001fee72 = t967;
    *(uint8_t*)0x7fff001fee71 = t968;
    *(uint64_t*)0x7fff001fee70 = v17366;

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
    *(uint8_t*)0x7fff001fee8f = t969;
    *(uint8_t*)0x7fff001fee8e = t970;
    *(uint8_t*)0x7fff001fee8d = t971;
    *(uint8_t*)0x7fff001fee8c = t972;
    *(uint8_t*)0x7fff001fee8b = t973;
    *(uint8_t*)0x7fff001fee8a = t974;
    *(uint8_t*)0x7fff001fee89 = t975;
    *(uint64_t*)0x7fff001fee88 = v17652;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t976;
    *(uint8_t*)0x7fff001fee96 = t977;
    *(uint8_t*)0x7fff001fee95 = t978;
    *(uint8_t*)0x7fff001fee94 = t979;
    *(uint8_t*)0x7fff001fee93 = t980;
    *(uint8_t*)0x7fff001fee92 = t981;
    *(uint8_t*)0x7fff001fee91 = t982;
    *(uint64_t*)0x7fff001fee90 = v17658;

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
    *(uint8_t*)0x7fff001feecf = t983;
    *(uint8_t*)0x7fff001feece = t984;
    *(uint8_t*)0x7fff001feecd = t985;
    *(uint8_t*)0x7fff001feecc = t986;
    *(uint8_t*)0x7fff001feecb = t987;
    *(uint8_t*)0x7fff001feeca = t988;
    *(uint8_t*)0x7fff001feec9 = t989;
    *(uint64_t*)0x7fff001feec8 = v17649;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v17630;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v17873;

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
    *(uint64_t*)0x7fff001fee30 = v17887;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v17921;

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
    *(uint64_t*)0x7fff001fee28 = v17934;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t990;
    *(uint8_t*)0x7fff001fee26 = t991;
    *(uint8_t*)0x7fff001fee25 = t992;
    *(uint8_t*)0x7fff001fee24 = t993;
    *(uint8_t*)0x7fff001fee23 = t994;
    *(uint8_t*)0x7fff001fee22 = t995;
    *(uint8_t*)0x7fff001fee21 = t996;
    *(uint64_t*)0x7fff001fee20 = v17640;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v17996;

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
    *(uint8_t*)0x7fff001fef2f = t997;
    *(uint8_t*)0x7fff001fef2e = t998;
    *(uint8_t*)0x7fff001fef2d = t999;
    *(uint8_t*)0x7fff001fef2c = t1000;
    *(uint8_t*)0x7fff001fef2b = t1001;
    *(uint8_t*)0x7fff001fef2a = t1002;
    *(uint8_t*)0x7fff001fef29 = t1003;
    *(uint64_t*)0x7fff001fef28 = v17390;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v18012;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t1004;
    *(uint8_t*)0x7fff001fef3e = t1005;
    *(uint8_t*)0x7fff001fef3d = t1006;
    *(uint8_t*)0x7fff001fef3c = t1007;
    *(uint8_t*)0x7fff001fef3b = t1008;
    *(uint8_t*)0x7fff001fef3a = t1009;
    *(uint8_t*)0x7fff001fef39 = t1010;
    *(uint64_t*)0x7fff001fef38 = v17655;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t1011;
    *(uint8_t*)0x7fff001fef46 = t1012;
    *(uint8_t*)0x7fff001fef45 = t1013;
    *(uint8_t*)0x7fff001fef44 = t1014;
    *(uint8_t*)0x7fff001fef43 = t1015;
    *(uint8_t*)0x7fff001fef42 = t1016;
    *(uint8_t*)0x7fff001fef41 = t1017;
    *(uint64_t*)0x7fff001fef40 = v17661;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v17398;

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
    *(uint8_t*)0x7fff001fef67 = t1018;
    *(uint8_t*)0x7fff001fef66 = t1019;
    *(uint8_t*)0x7fff001fef65 = t1020;
    *(uint8_t*)0x7fff001fef64 = t1021;
    *(uint8_t*)0x7fff001fef63 = t1022;
    *(uint8_t*)0x7fff001fef62 = t1023;
    *(uint8_t*)0x7fff001fef61 = t1024;
    *(uint64_t*)0x7fff001fef60 = v17643;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v17404;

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
    *(uint8_t*)0x7fff001fef97 = t1025;
    *(uint8_t*)0x7fff001fef96 = t1026;
    *(uint8_t*)0x7fff001fef95 = t1027;
    *(uint8_t*)0x7fff001fef94 = t1028;
    *(uint8_t*)0x7fff001fef93 = t1029;
    *(uint8_t*)0x7fff001fef92 = t1030;
    *(uint8_t*)0x7fff001fef91 = t1031;
    *(uint64_t*)0x7fff001fef90 = v18009;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t1032;
    *(uint8_t*)0x7fff001fef9e = t1033;
    *(uint8_t*)0x7fff001fef9d = t1034;
    *(uint8_t*)0x7fff001fef9c = t1035;
    *(uint8_t*)0x7fff001fef9b = t1036;
    *(uint8_t*)0x7fff001fef9a = t1037;
    *(uint8_t*)0x7fff001fef99 = t1038;
    *(uint64_t*)0x7fff001fef98 = v17646;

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
    *(uint8_t*)0x7fff001fefb7 = t1039;
    *(uint8_t*)0x7fff001fefb6 = t1040;
    *(uint8_t*)0x7fff001fefb5 = t1041;
    *(uint8_t*)0x7fff001fefb4 = t1042;
    *(uint8_t*)0x7fff001fefb3 = t1043;
    *(uint8_t*)0x7fff001fefb2 = t1044;
    *(uint8_t*)0x7fff001fefb1 = t1045;
    *(uint64_t*)0x7fff001fefb0 = v17550;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14049ab91: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v18283;

    // 0x1418e9e20: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v18316;

    // 0x1418e9e2e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v18335;

    // 0x1418e9e43: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v18350;

    // 0x14197346a: push rbp
    *(uint8_t*)0x7fff001fee37 = t1018;
    *(uint8_t*)0x7fff001fee36 = t1019;
    *(uint8_t*)0x7fff001fee35 = t1020;
    *(uint8_t*)0x7fff001fee34 = t1021;
    *(uint8_t*)0x7fff001fee33 = t1022;
    *(uint8_t*)0x7fff001fee32 = t1023;
    *(uint8_t*)0x7fff001fee31 = t1024;
    *(uint64_t*)0x7fff001fee30 = v17643;

    // 0x141973475: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v18279;

    // 0x141973522: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v18582;

    // 0x14197356a: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v18669;

    // 0x1419735b5: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419735bc: mov qword ptr [rbp - 0xf8], r9
    *(uint64_t*)0x7fff001fed38 = v18773;

    // 0x1419735d0: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v18790;

    // 0x1419735e9: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xfca21d0780af8a2c;

    // 0x1419735f0: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v18831;

    // 0x1419735fb: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v18422;

    // 0x141973615: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v18901;

    // 0x14197362b: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v18941;

    // 0x141973639: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7991f6145f088f3f;

    // 0x14197364c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7991f6145f088f40;

    // 0x1419736c5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x89739d6493204b92;

    // 0x1419736fe: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v19099;

    // 0x14197370f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x53d2e61ded73389d;

    // 0x14197374f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9d2ae98445717c80;

    // 0x141973763: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v19303;

    // 0x1419737ba: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x16;
    *(uint8_t*)0x7fff001fedde = 0x29;
    *(uint8_t*)0x7fff001feddd = 0x11;
    *(uint8_t*)0x7fff001feddc = 0xab;
    *(uint8_t*)0x7fff001feddb = 0x49;
    *(uint8_t*)0x7fff001fedda = 0x9c;
    *(uint8_t*)0x7fff001fedd9 = 0xad;
    *(uint64_t*)0x7fff001fedd8 = v18988;

    // 0x141973803: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v19481;

    // 0x14197381a: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v19504;

    // 0x1419738ff: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = t1046;
    *(uint8_t*)0x7fff001fed56 = t1047;
    *(uint8_t*)0x7fff001fed55 = t1048;
    *(uint8_t*)0x7fff001fed54 = t1049;
    *(uint8_t*)0x7fff001fed53 = t1050;
    *(uint8_t*)0x7fff001fed52 = t1051;
    *(uint8_t*)0x7fff001fed51 = t1052;
    *(uint64_t*)0x7fff001fed50 = v19766;

    // 0x141973911: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t1053;
    *(uint8_t*)0x7fff001fed4e = t1054;
    *(uint8_t*)0x7fff001fed4d = t1055;
    *(uint8_t*)0x7fff001fed4c = t1056;
    *(uint8_t*)0x7fff001fed4b = t1057;
    *(uint8_t*)0x7fff001fed4a = t1058;
    *(uint8_t*)0x7fff001fed49 = t1059;
    *(uint64_t*)0x7fff001fed48 = v19781;

    // 0x14197393e: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v19717;

    // 0x141973971: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x76674369074d950f;

    // 0x1419739a0: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v19958;

    // 0x1419739ae: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0xc7;
    *(uint8_t*)0x7fff001fed5e = 0x48;
    *(uint8_t*)0x7fff001fed5d = 0x39;
    *(uint8_t*)0x7fff001fed5c = 0xb1;
    *(uint8_t*)0x7fff001fed5b = 0xcd;
    *(uint8_t*)0x7fff001fed5a = 0xe6;
    *(uint8_t*)0x7fff001fed59 = 0xaf;
    *(uint64_t*)0x7fff001fed58 = v19987;

    // 0x141973a41: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v20151;

    // 0x141973a65: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x3274f7178377be41;

    // 0x141973a6e: mov dword ptr [rbp - 0x64], esi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x141973a99: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x10;
    *(uint8_t*)0x7fff001fedb6 = 0xf3;
    *(uint8_t*)0x7fff001fedb5 = 0xc5;
    *(uint8_t*)0x7fff001fedb4 = 0xa;
    *(uint8_t*)0x7fff001fedb3 = 0x46;
    *(uint8_t*)0x7fff001fedb2 = 0x2a;
    *(uint8_t*)0x7fff001fedb1 = 0xc8;
    *(uint64_t*)0x7fff001fedb0 = v20258;

    // 0x141973aa1: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x93;
    *(uint8_t*)0x7fff001fedae = 0xe9;
    *(uint8_t*)0x7fff001fedad = 0x9d;
    *(uint8_t*)0x7fff001fedac = 0xd6;
    *(uint8_t*)0x7fff001fedab = 0x10;
    *(uint8_t*)0x7fff001fedaa = 0xbc;
    *(uint8_t*)0x7fff001feda9 = 0x6e;
    *(uint64_t*)0x7fff001feda8 = v20271;

    // 0x141973aac: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t1060;
    *(uint8_t*)0x7fff001feda6 = t1061;
    *(uint8_t*)0x7fff001feda5 = t1062;
    *(uint8_t*)0x7fff001feda4 = t1063;
    *(uint8_t*)0x7fff001feda3 = t1064;
    *(uint8_t*)0x7fff001feda2 = t1065;
    *(uint8_t*)0x7fff001feda1 = t1066;
    *(uint64_t*)0x7fff001feda0 = v20284;

    // 0x141973ab7: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t1067;
    *(uint8_t*)0x7fff001fed9e = t1068;
    *(uint8_t*)0x7fff001fed9d = t1069;
    *(uint8_t*)0x7fff001fed9c = t1070;
    *(uint8_t*)0x7fff001fed9b = t1071;
    *(uint8_t*)0x7fff001fed9a = t1072;
    *(uint8_t*)0x7fff001fed99 = t1073;
    *(uint64_t*)0x7fff001fed98 = v20297;

    // 0x141973ac2: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t1074;
    *(uint8_t*)0x7fff001fed66 = t1075;
    *(uint8_t*)0x7fff001fed65 = t1076;
    *(uint8_t*)0x7fff001fed64 = t1077;
    *(uint8_t*)0x7fff001fed63 = t1078;
    *(uint8_t*)0x7fff001fed62 = t1079;
    *(uint8_t*)0x7fff001fed61 = t1080;
    *(uint64_t*)0x7fff001fed60 = v20310;

    // 0x141973ad0: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t1081;
    *(uint8_t*)0x7fff001fed8e = t1082;
    *(uint8_t*)0x7fff001fed8d = t1083;
    *(uint8_t*)0x7fff001fed8c = t1084;
    *(uint8_t*)0x7fff001fed8b = t1085;
    *(uint8_t*)0x7fff001fed8a = t1086;
    *(uint8_t*)0x7fff001fed89 = t1087;
    *(uint64_t*)0x7fff001fed88 = v20323;

    // 0x141973ade: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t1088;
    *(uint8_t*)0x7fff001fed7e = t1089;
    *(uint8_t*)0x7fff001fed7d = t1090;
    *(uint8_t*)0x7fff001fed7c = t1091;
    *(uint8_t*)0x7fff001fed7b = t1092;
    *(uint8_t*)0x7fff001fed7a = t1093;
    *(uint8_t*)0x7fff001fed79 = t1094;
    *(uint64_t*)0x7fff001fed78 = v20336;

    // 0x141973aec: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t1095;
    *(uint8_t*)0x7fff001fed76 = t1096;
    *(uint8_t*)0x7fff001fed75 = t1097;
    *(uint8_t*)0x7fff001fed74 = t1098;
    *(uint8_t*)0x7fff001fed73 = t1099;
    *(uint8_t*)0x7fff001fed72 = t1100;
    *(uint8_t*)0x7fff001fed71 = t1101;
    *(uint64_t*)0x7fff001fed70 = v20349;

    // 0x141973afa: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t1102;
    *(uint8_t*)0x7fff001fed6e = t1103;
    *(uint8_t*)0x7fff001fed6d = t1104;
    *(uint8_t*)0x7fff001fed6c = t1105;
    *(uint8_t*)0x7fff001fed6b = t1106;
    *(uint8_t*)0x7fff001fed6a = t1107;
    *(uint8_t*)0x7fff001fed69 = t1108;
    *(uint64_t*)0x7fff001fed68 = v20362;

    // 0x141973b13: mov qword ptr [rcx + r12], r15
    *(uint64_t*)0x7fff001fed20 = v20377;

    // 0x141973b36: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4b88ed2d3b8464f2;

    // 0x141973b3e: mov dword ptr [rbp - 0x60], edx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x141973b74: mov qword ptr [rcx + r11], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x18;
    *(uint8_t*)0x7fff001fed21 = 0x85;
    *(uint64_t*)0x7fff001fed20 = v20491;

    // 0x141973b8e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3857379e04fdd9ee;

    // 0x141973b96: mov dword ptr [rbp - 0x5c], edx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x141973bc5: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v20597;

    // 0x141973bd3: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0xe6;
    *(uint8_t*)0x7fff001fedf6 = 0x9e;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0x51;
    *(uint8_t*)0x7fff001fedf3 = 0x7f;
    *(uint8_t*)0x7fff001fedf2 = 0xa3;
    *(uint8_t*)0x7fff001fedf1 = 0x54;
    *(uint64_t*)0x7fff001fedf0 = v20628;

    // 0x141973c58: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5b2dbec89bce5189;

    // 0x141973c9d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8d8454bd378ecd3c;

    // 0x141973cdc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3eab6788e3a765f0;

    // 0x141973d38: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v20969;

    // 0x141973da5: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v21198;

    // 0x141973de4: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x2d;
    *(uint8_t*)0x7fff001fed86 = 0xf;
    *(uint8_t*)0x7fff001fed85 = 0x35;
    *(uint8_t*)0x7fff001fed84 = 0xdc;
    *(uint8_t*)0x7fff001fed83 = 0x6;
    *(uint8_t*)0x7fff001fed82 = 0xb3;
    *(uint8_t*)0x7fff001fed81 = 0x95;
    *(uint64_t*)0x7fff001fed80 = v21291;

    // 0x141973e4c: mov qword ptr [rbx], rdx
    *(uint64_t*)0x7fff001fee40 = v21299;

    // 0x141973e4f: mov qword ptr [rbx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x93;
    *(uint8_t*)0x7fff001fee4e = 0xe9;
    *(uint8_t*)0x7fff001fee4d = 0x9d;
    *(uint8_t*)0x7fff001fee4c = 0xd6;
    *(uint8_t*)0x7fff001fee4b = 0x10;
    *(uint8_t*)0x7fff001fee4a = 0xbc;
    *(uint8_t*)0x7fff001fee49 = 0x6e;
    *(uint64_t*)0x7fff001fee48 = v21407;

    // 0x141973e71: cmp rcx, r8
    *(bytes<0>*)<sym> = 0xffffffffffffff81;

    // 0x141973e78: cmp r8, rdi
    *(bytes<0>*)<sym> = v21476;

    // 0x141973ea4: mov qword ptr [rbx + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t1109;
    *(uint8_t*)0x7fff001fee76 = t1110;
    *(uint8_t*)0x7fff001fee75 = t1111;
    *(uint8_t*)0x7fff001fee74 = t1112;
    *(uint8_t*)0x7fff001fee73 = t1113;
    *(uint8_t*)0x7fff001fee72 = t1114;
    *(uint8_t*)0x7fff001fee71 = t1115;
    *(uint64_t*)0x7fff001fee70 = v21548;

    // 0x141973eb9: mov qword ptr [rbx + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t1116;
    *(uint8_t*)0x7fff001fee8e = t1117;
    *(uint8_t*)0x7fff001fee8d = t1118;
    *(uint8_t*)0x7fff001fee8c = t1119;
    *(uint8_t*)0x7fff001fee8b = t1120;
    *(uint8_t*)0x7fff001fee8a = t1121;
    *(uint8_t*)0x7fff001fee89 = t1122;
    *(uint64_t*)0x7fff001fee88 = v21581;

    // 0x141973ef5: mov qword ptr [rbx + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t1123;
    *(uint8_t*)0x7fff001fef2e = t1124;
    *(uint8_t*)0x7fff001fef2d = t1125;
    *(uint8_t*)0x7fff001fef2c = t1126;
    *(uint8_t*)0x7fff001fef2b = t1127;
    *(uint8_t*)0x7fff001fef2a = t1128;
    *(uint8_t*)0x7fff001fef29 = t1129;
    *(uint64_t*)0x7fff001fef28 = v21643;

    // 0x141973f7f: mov qword ptr [rbx + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v21816;

    // 0x141974036: mov qword ptr [rbx + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t1130;
    *(uint8_t*)0x7fff001fef46 = t1131;
    *(uint8_t*)0x7fff001fef45 = t1132;
    *(uint8_t*)0x7fff001fef44 = t1133;
    *(uint8_t*)0x7fff001fef43 = t1134;
    *(uint8_t*)0x7fff001fef42 = t1135;
    *(uint8_t*)0x7fff001fef41 = t1136;
    *(uint64_t*)0x7fff001fef40 = v22051;

    // 0x141974044: mov qword ptr [rbx + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t1137;
    *(uint8_t*)0x7fff001fef66 = t1138;
    *(uint8_t*)0x7fff001fef65 = t1139;
    *(uint8_t*)0x7fff001fef64 = t1140;
    *(uint8_t*)0x7fff001fef63 = t1141;
    *(uint8_t*)0x7fff001fef62 = t1142;
    *(uint8_t*)0x7fff001fef61 = t1143;
    *(uint64_t*)0x7fff001fef60 = v22070;

    // 0x141974077: cmp r9, rdi
    *(bytes<0>*)<sym> = t1144;

    // 0x14197407a: adc r8d, ecx
    *(bytes<0>*)<sym> = t1145;

    // 0x141974084: mov qword ptr [rbx + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t1146;
    *(uint8_t*)0x7fff001fef96 = t1147;
    *(uint8_t*)0x7fff001fef95 = t1148;
    *(uint8_t*)0x7fff001fef94 = t1149;
    *(uint8_t*)0x7fff001fef93 = t1150;
    *(uint8_t*)0x7fff001fef92 = t1151;
    *(uint8_t*)0x7fff001fef91 = t1152;
    *(uint64_t*)0x7fff001fef90 = v22144;

    // 0x1419740a9: mov qword ptr [rbx + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t1153;
    *(uint8_t*)0x7fff001fef9e = t1154;
    *(uint8_t*)0x7fff001fef9d = t1155;
    *(uint8_t*)0x7fff001fef9c = t1156;
    *(uint8_t*)0x7fff001fef9b = t1157;
    *(uint8_t*)0x7fff001fef9a = t1158;
    *(uint8_t*)0x7fff001fef99 = t1159;
    *(uint64_t*)0x7fff001fef98 = v22199;

    // 0x1419740c8: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t1160;
    *(uint8_t*)0x7fff001fefb6 = t1161;
    *(uint8_t*)0x7fff001fefb5 = t1162;
    *(uint8_t*)0x7fff001fefb4 = t1163;
    *(uint8_t*)0x7fff001fefb3 = t1164;
    *(uint8_t*)0x7fff001fefb2 = t1165;
    *(uint8_t*)0x7fff001fefb1 = t1166;
    *(uint64_t*)0x7fff001fefb0 = v22234;

    // 0x1419740de: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v22257;

    // 0x1419741ae: mov dword ptr [r15 + 0x198], r12d
    *(uint32_t*)0x7fff001fefd8 = 0x40445fc5;

    // 0x141974205: mov dword ptr [r15 + 0x19c], esi
    *(uint32_t*)0x7fff001fefdc = 0x1;

    // 0x141974210: mov dword ptr [r15 + 0x1a0], r10d
    *(uint32_t*)0x7fff001fefe0 = 0x7f119d70;

    // 0x141974225: mov qword ptr [r15 + 0x1a4], rcx
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe4 = v22714;

    // 0x14042c790: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v22959;

    // 0x141eba944: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x10;
    *(uint8_t*)0x7fff001fee46 = 0xf3;
    *(uint8_t*)0x7fff001fee45 = 0xc5;
    *(uint8_t*)0x7fff001fee44 = 0xa;
    *(uint8_t*)0x7fff001fee43 = 0x46;
    *(uint8_t*)0x7fff001fee42 = 0x2a;
    *(uint8_t*)0x7fff001fee41 = 0xc8;
    *(uint64_t*)0x7fff001fee40 = v22978;

    // 0x141eba955: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x91;
    *(uint8_t*)0x7fff001fefe6 = 0x36;
    *(uint8_t*)0x7fff001fefe5 = 0xf2;
    *(uint8_t*)0x7fff001fefe3 = 0xff;
    *(uint8_t*)0x7fff001fefe2 = 0xa4;
    *(uint8_t*)0x7fff001fefe1 = 0x1d;
    *(uint64_t*)0x7fff001fefe0 = v22999;

    // 0x14197346a: push rbp
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x40;
    *(uint8_t*)0x7fff001fee32 = 0x44;
    *(uint8_t*)0x7fff001fee31 = 0x5f;
    *(uint64_t*)0x7fff001fee30 = v22957;

    // 0x141973475: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v22689;

    // 0x141973522: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v23231;

    // 0x14197356a: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v23318;

    // 0x1419735b5: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419735bc: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v23422;

    // 0x1419735d0: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v23439;

    // 0x1419735e9: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x77affdb836b6fa1a;

    // 0x1419735f0: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v23480;

    // 0x1419735fb: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x7f;
    *(uint8_t*)0x7fff001fee2c = 0xff;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x1f;
    *(uint8_t*)0x7fff001fee29 = 0xf0;
    *(uint64_t*)0x7fff001fee28 = v23071;

    // 0x141973615: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xd5;
    *(uint8_t*)0x7fff001fee16 = 0x8e;
    *(uint8_t*)0x7fff001fee15 = 0xd0;
    *(uint8_t*)0x7fff001fee14 = 0x48;
    *(uint8_t*)0x7fff001fee13 = 0x21;
    *(uint8_t*)0x7fff001fee12 = 0x15;
    *(uint8_t*)0x7fff001fee11 = 0xc5;
    *(uint64_t*)0x7fff001fee10 = v23550;

    // 0x14197362b: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v23590;

    // 0x141973639: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf49fd6c5150fff2d;

    // 0x14197364c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf49fd6c5150fff2e;

    // 0x141973659: mov dword ptr [rbp - 0xc], r8d
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x1419736c5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x89739d6493204b92;

    // 0x1419736fe: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xbd;
    *(uint8_t*)0x7fff001fee1e = 0x2c;
    *(uint8_t*)0x7fff001fee1d = 0x2f;
    *(uint8_t*)0x7fff001fee1c = 0x43;
    *(uint8_t*)0x7fff001fee1b = 0xe1;
    *(uint8_t*)0x7fff001fee1a = 0xbe;
    *(uint8_t*)0x7fff001fee19 = 0x1;
    *(uint64_t*)0x7fff001fee18 = v23748;

    // 0x14197370f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x53d2e61ded73389d;

    // 0x14197374f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9d2ae98445717c80;

    // 0x141973763: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v23952;
```
