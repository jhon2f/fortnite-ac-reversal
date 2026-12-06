# Devirtualized pseudocode — chain driver_140412f24

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140412f24` |
| seed | `0xbc2e51bae013223` |
| insns_emulated | `4000` |
| expected_insns | `1697` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xcb64bde28f65c97` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1631 |
| raw mem_writes | 5925 |
| stmts after lifting | 3216 |
| constant-only writes before fold | 1619 |
| constant-only writes after fold  | 1619 |
| byte-stores coalesced | 144 |
| stmts killed by DCE | 963 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.98 |

## Final register state (meta.final_regs)

```
   rax = 0xcb64bde28f64b53
   rcx = 0x52c36ff4d8f1c5c9
   rdx = 0xb4b1899036edd059
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xcb64bde28f65c99
```

## CSE common sub-expressions

```
    t1 = (v2794 * v2792)
    t2 = zext<?>(v2813)
    t3 = zext<?>(v2816)
    t4 = zext<?>(v2833)
    t5 = zext<?>(v2836)
    t6 = (v2844 >> 0x1b)
    t7 = zext<?>(v2853)
    t8 = zext<?>(v2867)
    t9 = concat(0x0, (((~(v2893) & ~(v2897)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v2901)
   t11 = zext<?>(v2904)
   t12 = zext<?>(v2915)
   t13 = (v2905 << 0x1b)
   t14 = (v2837 | v2923)
   t15 = (v2937 >> 0x36)
   t16 = concat(extract<63:8>(v2950), (((~(v2972) & ~(v2976)) == 1) ? 0x1 : 0x0))
   t17 = concat(0x0, ((((~(v2893) & ~(v2897)) == 1) ? 0x1 : 0x0) | (((~(v2972) & ~(v2976)) == 1) ? 0x1 : 0x0)))
   t18 = zext<?>(v2988)
   t19 = zext<?>(v2991)
   t20 = zext<?>(v3000)
   t21 = (v3001 << 0x36)
   t22 = (v2930 & v3015)
   t23 = (v3017 | v3008)
   t24 = (v3085 - v3024)
   t25 = (v3402 * v2792)
   t26 = (v3634 * v3177)
   t27 = zext<?>(v3652)
   t28 = (v3657 ^ v3655)
   t29 = (v3661 * v3655)
   t30 = (v3672 >> 0x3c)
   t31 = (v3681 >> 0x20)
   t32 = (v3683 >> (zext<64>(extract<7:0>(v3674)) & 0x3f))
   t33 = (v3699 ^ v3697)
   t34 = (v3701 * v3697)
   t35 = (v3712 >> 0x3c)
   t36 = (v3721 >> 0x20)
   t37 = (v3723 >> (zext<64>(extract<7:0>(v3714)) & 0x3f))
   t38 = (v3690 ^ v3668)
   t39 = (v3737 * v3655)
   t40 = (v3730 ^ v3708)
   t41 = (v3748 * v3697)
   t42 = (v3744 ^ v3755)
   t43 = (v3766 ^ v3759)
   t44 = (v3788 ^ v3775)
   t45 = (v3790 * v3775)
   t46 = (v3801 >> 0x3c)
   t47 = (v3810 >> 0x20)
   t48 = (v3812 >> (zext<64>(extract<7:0>(v3803)) & 0x3f))
   t49 = (v3819 ^ v3797)
   t50 = (v3826 * v3775)
   t51 = (v3833 ^ v3755)
   t52 = (v3844 ^ v3837)
   t53 = (v3855 ^ v3853)
   t54 = (v3857 * v3853)
   t55 = (v3868 >> 0x3c)
   t56 = (v3877 >> 0x20)
   t57 = (v3879 >> (zext<64>(extract<7:0>(v3870)) & 0x3f))
   t58 = (v3886 ^ v3864)
   t59 = (v3893 * v3853)
   t60 = (v3900 ^ v3755)
   t61 = (v3911 ^ v3904)
   t62 = (v3913 | v3768)
   t63 = (v3927 * v3283)
   t64 = (v3920 | v3846)
   t65 = concat(0x0, ((v3956 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v3971)
   t67 = concat(extract<63:8>(v3972), (((v3956 == 1) ? 0x1 : 0x0) | extract<7:0>(v3929)))
   t68 = zext<?>(v3981)
   t69 = concat(extract<63:8>(v3982), (extract<7:0>(v3981) - (((v3956 == 1) ? 0x1 : 0x0) | extract<7:0>(v3929))))
   t70 = concat(extract<63:8>(v3990), (extract<7:0>(v3981) & 0x1f))
   t71 = concat(extract<63:8>(v3972), (((~(v4009) & ~(v4013)) == 1) ? 0x1 : 0x0))
   t72 = concat(extract<63:8>(v3982), ((extract<7:0>(v3981) - (((v3956 == 1) ? 0x1 : 0x0) | extract<7:0>(v3929))) & 0x1f))
   t73 = concat(extract<63:8>(v3972), ((((~(v4009) & ~(v4013)) == 1) ? 0x1 : 0x0) - zext<?>(v4026)))
   t74 = concat(extract<63:8>(v3972), (((((~(v4009) & ~(v4013)) == 1) ? 0x1 : 0x0) - zext<?>(v4026)) << 0x5))
   t75 = concat(extract<63:8>(v3972), ((((((~(v4009) & ~(v4013)) == 1) ? 0x1 : 0x0) - zext<?>(v4026)) << 0x5) | ((extract<7:0>(v3981) - (((v3956 == 1) ? 0x1 : 0x0) | extract<7:0>(v3929))) & 0x1f)))
   t76 = zext<?>(v4055)
   t77 = (v4060 ^ v4058)
   t78 = (v4064 * v4058)
   t79 = (v4075 >> 0x3c)
   t80 = (v4084 >> 0x20)
   t81 = (v4086 >> (zext<64>(extract<7:0>(v4077)) & 0x3f))
   t82 = (v4093 ^ v4071)
   t83 = (v4109 ^ v4107)
   t84 = (v4113 * v4107)
   t85 = (v4124 >> 0x3c)
   t86 = (v4133 >> 0x20)
   t87 = (v4135 >> (zext<64>(extract<7:0>(v4126)) & 0x3f))
   t88 = (v4100 * v4058)
   t89 = (v4142 ^ v4120)
   t90 = (v4153 * v4107)
   t91 = (v4149 ^ v4160)
   t92 = concat(0x0, ((v4188 == 1) ? 0x1 : 0x0))
   t93 = (v4220 ^ v4205)
   t94 = (v4222 * v4205)
   t95 = (v4233 >> 0x3c)
   t96 = (v4242 >> 0x20)
   t97 = (v4244 >> (zext<64>(extract<7:0>(v4235)) & 0x3f))
   t98 = (v4251 ^ v4229)
   t99 = (v4258 * v4205)
  t100 = (v4265 ^ v4171)
  t101 = concat(extract<63:8>(v4111), ((v4295 == 1) ? 0x1 : 0x0))
  t102 = (v4305 ^ v4303)
  t103 = (v4307 * v4303)
  t104 = (v4318 >> 0x3c)
  t105 = (v4327 >> 0x20)
  t106 = (v4329 >> (zext<64>(extract<7:0>(v4320)) & 0x3f))
  t107 = (v4336 ^ v4314)
  t108 = (v4343 * v4303)
  t109 = zext<?>(v4354)
  t110 = concat(extract<63:8>(v4355), (((v4295 == 1) ? 0x1 : 0x0) & ((v4188 == 1) ? 0x1 : 0x0)))
  t111 = (v4350 ^ v4171)
  t112 = concat(0x0, ((v4379 == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v4393)
  t114 = zext<?>(v4396)
  t115 = (v3632 | v4397)
  t116 = (v3404 + v4422)
  t117 = (v4424 * v4415)
  t118 = (v3404 + v4430)
  t119 = (v4432 - v4426)
  t120 = (v4426 + v2796)
  t121 = (v4915 | v4415)
  t122 = (v4922 * v4790)
  t123 = (v5130 - v4929)
  t124 = (v4929 + v6035)
  t125 = (v6260 | v4397)
  t126 = (v6274 * v5005)
  t127 = (v6311 - v6294)
  t128 = (v6327 + v6319)
  t129 = (v6339 + v6294)
  t130 = (v6347 + v6357)
  t131 = (v6891 ^ v6889)
  t132 = (v6893 * v6889)
  t133 = (v6904 >> 0x3c)
  t134 = (v6913 >> 0x20)
  t135 = (v6915 >> (zext<64>(extract<7:0>(v6906)) & 0x3f))
  t136 = (v6922 ^ v6900)
  t137 = (v6937 * v6889)
  t138 = (v6944 ^ v4171)
  t139 = (v6966 - v6929)
  t140 = (v6976 + v6968)
  t141 = (v6978 * v7296)
  t142 = (v7360 - v7314)
  t143 = (v7597 + v7314)
  t144 = (v7605 + v7635)
  t145 = (v7741 - v7314)
  t146 = (v7749 - v7635)
  t147 = (v7765 + v7757)
  t148 = zext<?>(v7800)
  t149 = zext<?>(v7805)
  t150 = zext<?>(v7823)
  t151 = (v7824 << 0x1b)
  t152 = (v7806 | v7834)
  t153 = zext<?>(v7848)
  t154 = concat(extract<63:16>(v7864), (extract<15:0>(v7864) + zext<?>(v7858)))
  t155 = zext<?>(v7875)
  t156 = (v7876 << 0x36)
  t157 = (v7841 & v7885)
  t158 = (v7887 | v7878)
  t159 = (v7901 * v7894)
  t160 = (v7918 * v7894)
  t161 = zext<?>(v7926)
  t162 = zext<?>(v7929)
  t163 = zext<?>(v7937)
  t164 = zext<?>(v7948)
  t165 = zext<?>(v7953)
  t166 = zext<?>(v7961)
  t167 = zext<?>(v7970)
  t168 = zext<?>(v7973)
  t169 = zext<?>(v7982)
  t170 = (v7992 >> 0x1b)
  t171 = (v8001 >> 0x1a)
  t172 = zext<?>(v8010)
  t173 = concat(0x0, ((v8027 == 1) ? 0x1 : 0x0))
  t174 = concat(0x0, (((~(v8044) & ~(v8048)) == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v8052)
  t176 = zext<?>(v8063)
  t177 = zext<?>(v8068)
  t178 = zext<?>(v8076)
  t179 = zext<?>(v8085)
  t180 = zext<?>(v8094)
  t181 = (v8086 << 0x1b)
  t182 = (v7983 | v8102)
  t183 = (v8116 >> 0x36)
  t184 = (v7924 >> 0x35)
  t185 = zext<?>(v8132)
  t186 = concat(0x0, ((v8152 == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v8156)
  t188 = concat(0x0, ((v8173 == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v8181)
  t190 = concat(0x0, (((~(v8198) & ~(v8202)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v8206)
  t192 = zext<?>(v8215)
  t193 = concat(0x0, ((v8236 == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v8240)
  t195 = zext<?>(v8248)
  t196 = zext<?>(v8256)
  t197 = zext<?>(v8264)
  t198 = zext<?>(v8273)
  t199 = zext<?>(v8282)
  t200 = (v8283 << 0x36)
  t201 = (v8109 & v7885)
  t202 = (v8298 + v7920)
  t203 = (v8305 + v8291)
  t204 = (v7920 - v8321)
  t205 = (v7798 + v8336)
  t206 = (v8321 + v8354)
  t207 = -(v8369)
  t208 = (v8344 - v8383)
  t209 = (v8391 * v8578)
  t210 = (v8336 + v8765)
  t211 = (v8336 + v2792)
  t212 = (v8782 + v7903)
  t213 = (v8772 - v8792)
  t214 = (v8774 - v8792)
  t215 = (v8784 + v8792)
  t216 = (v8818 - v8596)
  t217 = (v8826 - v8596)
  t218 = (v8834 + v8596)
  t219 = (v8850 - v8868)
  t220 = (v8858 + v8868)
  t221 = (v8911 * v8913)
  t222 = (v8921 & v8919)
  t223 = (v8940 * v8932)
  t224 = (v8923 | v8965)
  t225 = (v8967 * v8974)
  t226 = (v8932 * v8974)
  t227 = (v8980 - v8913)
  t228 = (v8986 + v8998)
  t229 = (v8942 - v9002)
  t230 = (v8976 - v9002)
  t231 = (v8982 - v9002)
  t232 = (v9040 - v9002)
  t233 = (v9002 + v9020)
  t234 = (v8998 + v9020)
  t235 = (v9024 - v9020)
  t236 = (v9032 - v9020)
  t237 = (v9042 - v9020)
  t238 = -(v9058)
  t239 = (v9142 * v7296)
  t240 = (v9160 + v9176)
  t241 = (v9158 - v9176)
  t242 = (v9168 - v9176)
  t243 = (v9180 + v9206)
  t244 = (v9196 - v9206)
  t245 = (v9248 * v9244)
  t246 = (v9244 * v9254)
  t247 = (v9256 + v9242)
  t248 = (v9268 * v9242)
  t249 = (v9270 + v9250)
  t250 = (v9260 + v9282)
  t251 = (v9250 - v9282)
  t252 = (v9302 * v9254)
  t253 = (v9304 + v9294)
  t254 = (v9330 * v9346)
  t255 = (v9314 + v9348)
  t256 = (v9338 - v9348)
  t257 = (v9377 + v9352)
  t258 = zext<?>(v9400)
  t259 = (v9419 * v9417)
  t260 = (v9433 * v9427)
  t261 = (v9435 + v9421)
  t262 = (v9447 * v9427)
  t263 = (v9453 * v9410)
  t264 = (v9410 * v9431)
  t265 = zext<?>(v9463)
  t266 = (v9464 * v9417)
  t267 = (v9455 + v9449)
  t268 = (v9459 + v9449)
  t269 = (v9471 + v9483)
  t270 = (v9499 + v9483)
  t271 = (v9483 + v3177)
  t272 = (v9439 + v9519)
  t273 = (v9491 - v9519)
  t274 = (v9501 - v9519)
  t275 = (v9509 - v9519)
  t276 = (v9571 * v9346)
  t277 = (v9561 + v9591)
  t278 = (v9581 - v9591)
  t279 = (v9613 + v9595)
  t280 = (v9884 * v9877)
  t281 = (v9890 * v9877)
  t282 = (v9886 - v9908)
  t283 = (v9892 - v9908)
  t284 = (v9908 + v9924)
  t285 = (v9904 + v9924)
  t286 = (v9928 - v9924)
  t287 = -(v9944)
  t288 = (v9982 * v9589)
  t289 = (v9974 + v9998)
  t290 = (v9990 - v9998)
  t291 = (v10018 + v10002)
  t292 = zext<?>(v10104)
  t293 = concat(extract<63:8>(v10105), (((v4379 == 1) ? 0x1 : 0x0) & ((v4295 == 1) ? 0x1 : 0x0)))
  t294 = zext<?>(v10115)
  t295 = zext<?>(v10120)
  t296 = (v10151 | v10121)
  t297 = (v10172 * v10165)
  t298 = (v10165 * v10178)
  t299 = extract<127:64>((zext<?>(v10165) * 0x5721db52de333698))
  t300 = (v10181 + v10174)
  t301 = (v10185 + v10195)
  t302 = ((v10205 + v10187) + zext<?>(v10199))
  t303 = (v10641 ^ v10637)
  t304 = (v10643 * v10637)
  t305 = (v10654 >> 0x3c)
  t306 = (v10663 >> 0x20)
  t307 = (v10665 >> (zext<64>(extract<7:0>(v10656)) & 0x3f))
  t308 = (v10672 ^ v10650)
  t309 = (v10691 * v10637)
  t310 = (v10704 ^ v10702)
  t311 = (v10706 * v10702)
  t312 = (v10717 >> 0x3c)
  t313 = (v10726 >> 0x20)
  t314 = (v10728 >> (zext<64>(extract<7:0>(v10719)) & 0x3f))
  t315 = (v10735 ^ v10713)
  t316 = (v10742 * v10702)
  t317 = (v10749 ^ v10698)
  t318 = (v10762 ^ v10760)
  t319 = (v10764 * v10760)
  t320 = (v10775 >> 0x3c)
  t321 = (v10784 >> 0x20)
  t322 = (v10786 >> (zext<64>(extract<7:0>(v10777)) & 0x3f))
  t323 = (v10800 ^ v10753)
  t324 = (v10793 ^ v10771)
  t325 = (v10809 * v10760)
  t326 = (v10816 ^ v10698)
  t327 = (v10827 ^ v10820)
  t328 = (v10639 ^ v10419)
  t329 = (v10836 * v10419)
  t330 = (v10847 >> 0x3c)
  t331 = (v10856 >> 0x20)
  t332 = (v10858 >> (zext<64>(extract<7:0>(v10849)) & 0x3f))
  t333 = (v10829 | v10802)
  t334 = (v10865 ^ v10843)
  t335 = (v10879 * v10419)
  t336 = (v10886 ^ v10698)
  t337 = (v10897 ^ v10890)
  t338 = (v10899 | v10872)
  t339 = concat(0x0, ((v10918 == 1) ? 0x1 : 0x0))
  t340 = (v11033 & v11035)
  t341 = (v11031 | v11037)
  t342 = (v11051 * v11044)
  t343 = (v11053 - v10683)
  t344 = (v11057 * v11065)
  t345 = (v11071 - v10683)
  t346 = (v11081 - v10683)
  t347 = (v10683 + v11067)
  t348 = (v11073 - v11067)
  t349 = (v11083 - v11067)
  t350 = (v11091 + v11111)
  t351 = (v11101 - v11111)
  t352 = (v11238 - v11230)
  t353 = (v11248 + v11240)
  t354 = (v11250 * v11065)
  t355 = (v11272 + v11258)
  t356 = (v11347 * v8578)
  t357 = (v11335 - v11355)
  t358 = (v11367 + v11359)
  t359 = (v11359 - v11377)
  t360 = (v11387 + v11381)
  t361 = (v11423 + v11355)
  t362 = (v11431 + v11377)
  t363 = (v11455 + v11447)
  t364 = (v11457 + v10922)
  t365 = (v11641 * v11639)
  t366 = (v11647 >> 0x20)
  t367 = (v11656 >> 0x3c)
  t368 = (v11649 >> (zext<64>(extract<7:0>(v11658)) & 0x3f))
  t369 = (v11665 ^ v11643)
  t370 = (v11672 * v11639)
  t371 = (v11679 ^ v11505)
  t372 = (v11703 * v11683)
  t373 = (v11709 ^ v11505)
  t374 = (v11711 ^ v11705)
  t375 = (v11683 * v11637)
  t376 = (v11729 - v11725)
  t377 = extract<63:56>(v2048)
  t378 = extract<55:48>(v2048)
  t379 = extract<47:40>(v2048)
  t380 = extract<39:32>(v2048)
  t381 = extract<31:24>(v2048)
  t382 = extract<23:16>(v2048)
  t383 = extract<15:8>(v2048)
  t384 = extract<63:56>(v2050)
  t385 = extract<55:48>(v2050)
  t386 = extract<47:40>(v2050)
  t387 = extract<39:32>(v2050)
  t388 = extract<31:24>(v2050)
  t389 = extract<23:16>(v2050)
  t390 = extract<15:8>(v2050)
  t391 = extract<63:56>(v2054)
  t392 = extract<55:48>(v2054)
  t393 = extract<47:40>(v2054)
  t394 = extract<39:32>(v2054)
  t395 = extract<31:24>(v2054)
  t396 = extract<23:16>(v2054)
  t397 = extract<15:8>(v2054)
  t398 = extract<63:56>(v2058)
  t399 = extract<55:48>(v2058)
  t400 = extract<47:40>(v2058)
  t401 = extract<39:32>(v2058)
  t402 = extract<31:24>(v2058)
  t403 = extract<23:16>(v2058)
  t404 = extract<15:8>(v2058)
  t405 = extract<63:56>(v2056)
  t406 = extract<55:48>(v2056)
  t407 = extract<47:40>(v2056)
  t408 = extract<39:32>(v2056)
  t409 = extract<31:24>(v2056)
  t410 = extract<23:16>(v2056)
  t411 = extract<15:8>(v2056)
  t412 = extract<63:56>(v2051)
  t413 = extract<55:48>(v2051)
  t414 = extract<47:40>(v2051)
  t415 = extract<39:32>(v2051)
  t416 = extract<31:24>(v2051)
  t417 = extract<23:16>(v2051)
  t418 = extract<15:8>(v2051)
  t419 = extract<63:56>(v2053)
  t420 = extract<55:48>(v2053)
  t421 = extract<47:40>(v2053)
  t422 = extract<39:32>(v2053)
  t423 = extract<31:24>(v2053)
  t424 = extract<23:16>(v2053)
  t425 = extract<15:8>(v2053)
  t426 = extract<63:56>(v2055)
  t427 = extract<55:48>(v2055)
  t428 = extract<47:40>(v2055)
  t429 = extract<39:32>(v2055)
  t430 = extract<31:24>(v2055)
  t431 = extract<23:16>(v2055)
  t432 = extract<15:8>(v2055)
  t433 = extract<63:56>(v2057)
  t434 = extract<55:48>(v2057)
  t435 = extract<47:40>(v2057)
  t436 = extract<39:32>(v2057)
  t437 = extract<31:24>(v2057)
  t438 = extract<23:16>(v2057)
  t439 = extract<15:8>(v2057)
  t440 = extract<63:56>(v2403)
  t441 = extract<55:48>(v2403)
  t442 = extract<47:40>(v2403)
  t443 = extract<39:32>(v2403)
  t444 = extract<31:24>(v2403)
  t445 = extract<23:16>(v2403)
  t446 = extract<15:8>(v2403)
  t447 = extract<63:56>(v2059)
  t448 = extract<55:48>(v2059)
  t449 = extract<47:40>(v2059)
  t450 = extract<39:32>(v2059)
  t451 = extract<31:24>(v2059)
  t452 = extract<23:16>(v2059)
  t453 = extract<15:8>(v2059)
  t454 = extract<63:56>(v2049)
  t455 = extract<55:48>(v2049)
  t456 = extract<47:40>(v2049)
  t457 = extract<39:32>(v2049)
  t458 = extract<31:24>(v2049)
  t459 = extract<23:16>(v2049)
  t460 = extract<15:8>(v2049)
  t461 = extract<63:56>(v2792)
  t462 = extract<55:48>(v2792)
  t463 = extract<47:40>(v2792)
  t464 = extract<39:32>(v2792)
  t465 = extract<31:24>(v2792)
  t466 = extract<23:16>(v2792)
  t467 = extract<15:8>(v2792)
  t468 = extract<31:0>(v2796)
  t469 = (v2813 & 0x7ffffff)
  t470 = extract<31:24>(v2816)
  t471 = extract<23:16>(v2816)
  t472 = extract<15:8>(v2816)
  t473 = extract<31:0>((0xffffffffffffffff + v2796))
  t474 = (v2833 & 0x7ffffff)
  t475 = extract<31:0>(v2846)
  t476 = extract<63:56>(v2846)
  t477 = extract<55:48>(v2846)
  t478 = extract<47:40>(v2846)
  t479 = extract<39:32>(v2846)
  t480 = extract<31:24>(v2846)
  t481 = extract<23:16>(v2846)
  t482 = extract<15:8>(v2846)
  t483 = (v2853 & 0x7ffffff)
  t484 = extract<31:24>(v2867)
  t485 = extract<23:16>(v2867)
  t486 = extract<15:8>(v2867)
  t487 = (v2816 - v2836)
  t488 = extract<31:0>((v2846 + v2811))
  t489 = (v2901 + extract<31:0>(v2899))
  t490 = (v2904 & 0x7ffffff)
  t491 = extract<63:56>(v2796)
  t492 = extract<55:48>(v2796)
  t493 = extract<47:40>(v2796)
  t494 = extract<39:32>(v2796)
  t495 = extract<31:24>(v2796)
  t496 = extract<23:16>(v2796)
  t497 = extract<15:8>(v2796)
  t498 = extract<63:56>(v2950)
  t499 = extract<55:48>(v2950)
  t500 = extract<47:40>(v2950)
  t501 = extract<39:32>(v2950)
  t502 = extract<31:24>(v2950)
  t503 = extract<23:16>(v2950)
  t504 = extract<15:8>(v2950)
  t505 = (v2867 - v2915)
  t506 = ((((~(v2893) & ~(v2897)) == 1) ? 0x1 : 0x0) | (((~(v2972) & ~(v2976)) == 1) ? 0x1 : 0x0))
  t507 = zext<?>(v2987)
  t508 = (v2988 + extract<31:0>(v2957))
  t509 = (v2991 - 0x1)
  t510 = extract<63:56>(v3112)
  t511 = extract<55:48>(v3112)
  t512 = extract<47:40>(v3112)
  t513 = extract<39:32>(v3112)
  t514 = extract<31:24>(v3112)
  t515 = extract<23:16>(v3112)
  t516 = extract<15:8>(v3112)
  t517 = extract<63:56>(v3138)
  t518 = extract<55:48>(v3138)
  t519 = extract<47:40>(v3138)
  t520 = extract<39:32>(v3138)
  t521 = extract<31:24>(v3138)
  t522 = extract<23:16>(v3138)
  t523 = extract<15:8>(v3138)
  t524 = extract<63:56>(v3177)
  t525 = extract<55:48>(v3177)
  t526 = extract<47:40>(v3177)
  t527 = extract<39:32>(v3177)
  t528 = extract<31:24>(v3177)
  t529 = extract<23:16>(v3177)
  t530 = extract<15:8>(v3177)
  t531 = extract<63:56>(v3203)
  t532 = extract<55:48>(v3203)
  t533 = extract<47:40>(v3203)
  t534 = extract<39:32>(v3203)
  t535 = extract<31:24>(v3203)
  t536 = extract<23:16>(v3203)
  t537 = extract<15:8>(v3203)
  t538 = extract<63:56>(v3231)
  t539 = extract<55:48>(v3231)
  t540 = extract<47:40>(v3231)
  t541 = extract<39:32>(v3231)
  t542 = extract<31:24>(v3231)
  t543 = extract<23:16>(v3231)
  t544 = extract<15:8>(v3231)
  t545 = extract<63:56>(v3244)
  t546 = extract<55:48>(v3244)
  t547 = extract<47:40>(v3244)
  t548 = extract<39:32>(v3244)
  t549 = extract<31:24>(v3244)
  t550 = extract<23:16>(v3244)
  t551 = extract<15:8>(v3244)
  t552 = extract<63:56>(v3283)
  t553 = extract<55:48>(v3283)
  t554 = extract<47:40>(v3283)
  t555 = extract<39:32>(v3283)
  t556 = extract<31:24>(v3283)
  t557 = extract<23:16>(v3283)
  t558 = extract<15:8>(v3283)
  t559 = extract<63:56>(v3636)
  t560 = extract<55:48>(v3636)
  t561 = extract<47:40>(v3636)
  t562 = extract<39:32>(v3636)
  t563 = extract<31:24>(v3636)
  t564 = extract<23:16>(v3636)
  t565 = extract<15:8>(v3636)
  t566 = extract<7:0>(v3636)
  t567 = zext<?>(v3651)
  t568 = extract<63:56>(v3659)
  t569 = extract<55:48>(v3659)
  t570 = extract<47:40>(v3659)
  t571 = extract<39:32>(v3659)
  t572 = extract<31:24>(v3652)
  t573 = extract<23:16>(v3652)
  t574 = extract<15:8>(v3652)
  t575 = extract<63:56>(v3929)
  t576 = extract<55:48>(v3929)
  t577 = extract<47:40>(v3929)
  t578 = extract<39:32>(v3929)
  t579 = extract<31:24>(v3929)
  t580 = extract<23:16>(v3929)
  t581 = extract<15:8>(v3929)
  t582 = extract<31:0>(v3958)
  t583 = (extract<31:0>(v3929) + extract<31:0>(v3958))
  t584 = (((v3956 == 1) ? 0x1 : 0x0) - (extract<7:0>(v3981) & 0x1f))
  t585 = ((extract<7:0>(v3981) & 0x1f) - ((extract<7:0>(v3981) - (((v3956 == 1) ? 0x1 : 0x0) | extract<7:0>(v3929))) & 0x1f))
  t586 = ((((((~(v4009) & ~(v4013)) == 1) ? 0x1 : 0x0) - zext<?>(v4026)) << 0x5) | ((extract<7:0>(v3981) - (((v3956 == 1) ? 0x1 : 0x0) | extract<7:0>(v3929))) & 0x1f))
  t587 = zext<?>(v4054)
  t588 = (v4164 - v4173)
  t589 = extract<63:56>(v4111)
  t590 = extract<55:48>(v4111)
  t591 = extract<47:40>(v4111)
  t592 = extract<39:32>(v4111)
  t593 = extract<31:24>(v4055)
  t594 = extract<23:16>(v4055)
  t595 = extract<15:8>(v4055)
  t596 = extract<63:56>(v4171)
  t597 = extract<55:48>(v4171)
  t598 = extract<47:40>(v4171)
  t599 = extract<39:32>(v4171)
  t600 = extract<31:24>(v4171)
  t601 = extract<23:16>(v4171)
  t602 = extract<15:8>(v4171)
  t603 = (v4269 - v4287)
  t604 = ((v4295 == 1) ? 0x1 : 0x0)
  t605 = extract<31:0>(v4297)
  t606 = (v4364 - v4371)
  t607 = ((v4379 == 1) ? 0x1 : 0x0)
  t608 = extract<31:0>(v4383)
  t609 = (((v4295 == 1) ? 0x1 : 0x0) & ((v4188 == 1) ? 0x1 : 0x0))
  t610 = zext<?>(v4392)
  t611 = (v4393 & extract<31:0>(v4383))
  t612 = extract<63:56>(v4397)
  t613 = extract<55:48>(v4397)
  t614 = extract<47:40>(v4397)
  t615 = extract<39:32>(v4397)
  t616 = extract<31:24>(v4396)
  t617 = extract<23:16>(v4396)
  t618 = extract<15:8>(v4396)
  t619 = extract<63:56>(v5146)
  t620 = extract<55:48>(v5146)
  t621 = extract<47:40>(v5146)
  t622 = extract<39:32>(v5146)
  t623 = extract<31:24>(v5146)
  t624 = extract<23:16>(v5146)
  t625 = extract<15:8>(v5146)
  t626 = extract<63:56>(v6361)
  t627 = extract<55:48>(v6361)
  t628 = extract<47:40>(v6361)
  t629 = extract<39:32>(v6361)
  t630 = extract<31:24>(v6361)
  t631 = extract<23:16>(v6361)
  t632 = extract<15:8>(v6361)
  t633 = extract<63:56>(v6948)
  t634 = extract<55:48>(v6948)
  t635 = extract<47:40>(v6948)
  t636 = extract<39:32>(v6948)
  t637 = extract<31:24>(v6948)
  t638 = extract<23:16>(v6948)
  t639 = extract<15:8>(v6948)
  t640 = extract<63:56>(v7296)
  t641 = extract<55:48>(v7296)
  t642 = extract<47:40>(v7296)
  t643 = extract<39:32>(v7296)
  t644 = extract<63:56>(v7779)
  t645 = extract<55:48>(v7779)
  t646 = extract<47:40>(v7779)
  t647 = extract<39:32>(v7779)
  t648 = extract<31:24>(v7779)
  t649 = extract<23:16>(v7779)
  t650 = extract<15:8>(v7779)
  t651 = extract<31:0>((0x1 + v7798))
  t652 = (v7800 & 0x7ffffff)
  t653 = (v7805 - v2816)
  t654 = (extract<31:0>(v7821) + zext<?>(v7815))
  t655 = (v7823 & 0x7ffffff)
  t656 = (v7848 - v2867)
  t657 = (extract<15:0>(v7864) + zext<?>(v7858))
  t658 = zext<?>(v7874)
  t659 = extract<63:56>(v7903)
  t660 = extract<55:48>(v7903)
  t661 = extract<47:40>(v7903)
  t662 = extract<39:32>(v7903)
  t663 = extract<31:24>(v7903)
  t664 = extract<23:16>(v7903)
  t665 = extract<15:8>(v7903)
  t666 = extract<31:0>(v7924)
  t667 = (v7926 & 0x2896f40)
  t668 = (v7929 + v7929)
  t669 = extract<31:0>((v7924 + v7946))
  t670 = (v7948 & 0x7ffffff)
  t671 = -(v7937)
  t672 = extract<31:0>((v7924 + v7962))
  t673 = (v7970 + 0x6896f40)
  t674 = (v7973 & 0x7ffffff)
  t675 = (extract<31:0>(v8003) & 0x2bb3b0f)
  t676 = (v7953 - 0x6896f40)
  t677 = (v7982 - v7953)
  t678 = (extract<31:0>(v7994) + extract<31:0>(v8033))
  t679 = extract<31:0>((v8053 + v8061))
  t680 = (v8063 & 0x7ffffff)
  t681 = (v8063 - v8010)
  t682 = (v8076 - extract<31:0>(v8050))
  t683 = (0x7ffffff & v8085)
  t684 = (extract<31:0>(v8125) & 0x178)
  t685 = (v8052 & 0x7ffffff)
  t686 = (extract<31:0>(v8154) & extract<31:0>(v8033))
  t687 = (v8068 - 0x15d9d87)
  t688 = (extract<31:0>(v8179) | v8156)
  t689 = (v8094 - v8068)
  t690 = (v8010 + extract<31:0>(v8050))
  t691 = -(v8206)
  t692 = (v8215 & 0x7ffffff)
  t693 = (extract<31:0>(v8238) & extract<31:0>(v8050))
  t694 = (v8240 | extract<31:0>(v8204))
  t695 = (v8248 | v8132)
  t696 = (v8181 + extract<31:0>(v8118))
  t697 = (v8264 - v8256)
  t698 = (v8273 + 0x2bc)
  t699 = extract<63:56>(v8321)
  t700 = extract<55:48>(v8321)
  t701 = extract<47:40>(v8321)
  t702 = extract<39:32>(v8321)
  t703 = extract<31:24>(v8321)
  t704 = extract<23:16>(v8321)
  t705 = extract<15:8>(v8321)
  t706 = extract<63:56>(v8354)
  t707 = extract<55:48>(v8354)
  t708 = extract<47:40>(v8354)
  t709 = extract<39:32>(v8354)
  t710 = extract<31:24>(v8354)
  t711 = extract<23:16>(v8354)
  t712 = extract<15:8>(v8354)
  t713 = extract<63:56>(v8578)
  t714 = extract<55:48>(v8578)
  t715 = extract<47:40>(v8578)
  t716 = extract<39:32>(v8578)
  t717 = extract<63:56>(v8892)
  t718 = extract<55:48>(v8892)
  t719 = extract<47:40>(v8892)
  t720 = extract<39:32>(v8892)
  t721 = extract<31:24>(v8892)
  t722 = extract<23:16>(v8892)
  t723 = extract<15:8>(v8892)
  t724 = extract<63:56>(v9381)
  t725 = extract<55:48>(v9381)
  t726 = extract<47:40>(v9381)
  t727 = extract<39:32>(v9381)
  t728 = extract<31:24>(v9381)
  t729 = extract<23:16>(v9381)
  t730 = extract<15:8>(v9381)
  t731 = (extract<31:0>(v8915) & 0xffffff00)
  t732 = (v9400 | 0x4d)
  t733 = extract<63:56>(v9617)
  t734 = extract<55:48>(v9617)
  t735 = extract<47:40>(v9617)
  t736 = extract<39:32>(v9617)
  t737 = extract<31:24>(v9617)
  t738 = extract<23:16>(v9617)
  t739 = extract<15:8>(v9617)
  t740 = (((v4379 == 1) ? 0x1 : 0x0) & ((v4295 == 1) ? 0x1 : 0x0))
  t741 = zext<?>(v10114)
  t742 = (extract<31:0>(v10118) & v10115)
  t743 = extract<63:56>(v10922)
  t744 = extract<55:48>(v10922)
  t745 = extract<47:40>(v10922)
  t746 = extract<39:32>(v10922)
  t747 = extract<31:24>(v10922)
  t748 = extract<23:16>(v10922)
  t749 = extract<15:8>(v10922)
  t750 = extract<63:56>(v10935)
  t751 = extract<55:48>(v10935)
  t752 = extract<47:40>(v10935)
  t753 = extract<39:32>(v10935)
  t754 = extract<31:24>(v10935)
  t755 = extract<23:16>(v10935)
  t756 = extract<15:8>(v10935)
  t757 = extract<63:56>(v9232)
  t758 = extract<55:48>(v9232)
  t759 = extract<47:40>(v9232)
  t760 = extract<39:32>(v9232)
  t761 = extract<31:24>(v9232)
  t762 = extract<23:16>(v9232)
  t763 = extract<15:8>(v9232)
  t764 = extract<63:56>(v10959)
  t765 = extract<55:48>(v10959)
  t766 = extract<47:40>(v10959)
  t767 = extract<39:32>(v10959)
  t768 = extract<31:24>(v10959)
  t769 = extract<23:16>(v10959)
  t770 = extract<15:8>(v10959)
  t771 = extract<63:56>(v10972)
  t772 = extract<55:48>(v10972)
  t773 = extract<47:40>(v10972)
  t774 = extract<39:32>(v10972)
  t775 = extract<31:24>(v10972)
  t776 = extract<23:16>(v10972)
  t777 = extract<15:8>(v10972)
  t778 = extract<63:56>(v10022)
  t779 = extract<55:48>(v10022)
  t780 = extract<47:40>(v10022)
  t781 = extract<39:32>(v10022)
  t782 = extract<31:24>(v10022)
  t783 = extract<23:16>(v10022)
  t784 = extract<15:8>(v10022)
  t785 = extract<63:56>(v11137)
  t786 = extract<55:48>(v11137)
  t787 = extract<47:40>(v11137)
  t788 = extract<39:32>(v11137)
  t789 = extract<31:24>(v11137)
  t790 = extract<23:16>(v11137)
  t791 = extract<15:8>(v11137)
  t792 = extract<63:56>(v11280)
  t793 = extract<55:48>(v11280)
  t794 = extract<47:40>(v11280)
  t795 = extract<39:32>(v11280)
  t796 = extract<31:24>(v11280)
  t797 = extract<23:16>(v11280)
  t798 = extract<15:8>(v11280)
  t799 = extract<63:56>(v11511)
  t800 = extract<55:48>(v11511)
  t801 = extract<47:40>(v11511)
  t802 = extract<39:32>(v11511)
  t803 = extract<31:24>(v11511)
  t804 = extract<23:16>(v11511)
  t805 = extract<15:8>(v11511)
  t806 = extract<63:56>(v11519)
  t807 = extract<55:48>(v11519)
  t808 = extract<47:40>(v11519)
  t809 = extract<39:32>(v11519)
  t810 = extract<31:24>(v11519)
  t811 = extract<23:16>(v11519)
  t812 = extract<15:8>(v11519)
  t813 = extract<63:56>(v11551)
  t814 = extract<55:48>(v11551)
  t815 = extract<47:40>(v11551)
  t816 = extract<39:32>(v11551)
  t817 = extract<31:24>(v11551)
  t818 = extract<23:16>(v11551)
  t819 = extract<15:8>(v11551)
  t820 = extract<63:56>(v11549)
  t821 = extract<55:48>(v11549)
  t822 = extract<47:40>(v11549)
  t823 = extract<39:32>(v11549)
  t824 = extract<31:24>(v11549)
  t825 = extract<23:16>(v11549)
  t826 = extract<15:8>(v11549)
  t827 = extract<63:56>(v11635)
  t828 = extract<55:48>(v11635)
  t829 = extract<47:40>(v11635)
  t830 = extract<39:32>(v11635)
  t831 = extract<31:24>(v11635)
  t832 = extract<23:16>(v11635)
  t833 = extract<15:8>(v11635)
  t834 = extract<7:0>(v11731)
  t835 = (0x2 * extract<7:0>(v11731))
  t836 = (0x3 * extract<7:0>(v11731))
  t837 = (0x4 * extract<7:0>(v11731))
  t838 = (0x5 * extract<7:0>(v11731))
  t839 = (0x6 * extract<7:0>(v11731))
  t840 = (0x7 * extract<7:0>(v11731))
  t841 = (0x8 * extract<7:0>(v11731))
  t842 = (0x9 * extract<7:0>(v11731))
  t843 = (0xa * extract<7:0>(v11731))
  t844 = (0xb * extract<7:0>(v11731))
  t845 = (0xc * extract<7:0>(v11731))
  t846 = (0xd * extract<7:0>(v11731))
  t847 = (0xe * extract<7:0>(v11731))
  t848 = (0xf * extract<7:0>(v11731))
  t849 = (0x10 * extract<7:0>(v11731))
  t850 = (0x11 * extract<7:0>(v11731))
  t851 = (0x12 * extract<7:0>(v11731))
  t852 = (0x13 * extract<7:0>(v11731))
  t853 = (0x14 * extract<7:0>(v11731))
  t854 = (0x15 * extract<7:0>(v11731))
  t855 = (0x16 * extract<7:0>(v11731))
  t856 = (0x17 * extract<7:0>(v11731))
  t857 = (0x18 * extract<7:0>(v11731))
  t858 = (0x19 * extract<7:0>(v11731))
  t859 = (0x1a * extract<7:0>(v11731))
  t860 = (0x1b * extract<7:0>(v11731))
  t861 = (0x1c * extract<7:0>(v11731))
  t862 = (0x1d * extract<7:0>(v11731))
  t863 = (0x1e * extract<7:0>(v11731))
  t864 = (0x1f * extract<7:0>(v11731))
  t865 = (0x20 * extract<7:0>(v11731))
  t866 = (0x21 * extract<7:0>(v11731))
  t867 = (0x22 * extract<7:0>(v11731))
  t868 = (0x23 * extract<7:0>(v11731))
  t869 = (0x24 * extract<7:0>(v11731))
  t870 = (0x25 * extract<7:0>(v11731))
  t871 = (0x26 * extract<7:0>(v11731))
  t872 = (0x27 * extract<7:0>(v11731))
  t873 = (0x28 * extract<7:0>(v11731))
  t874 = (0x29 * extract<7:0>(v11731))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14004526e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1418e50ec: mov rbp, rsp
    rbp = v2770;

    // 0x1418e50f6: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x1418e5105: imul r13, r8
    r13 = t1;

    // 0x1418e5116: mov eax, r13d
    rax = t2;

    // 0x1418e5119: and eax, r9d
    rax = t3;

    // 0x1418e511c: mov edx, eax
    rdx = t3;

    // 0x1418e5121: lea eax, [r13 - 1]
    rax = t4;

    // 0x1418e5125: and eax, r9d
    rax = t5;

    // 0x1418e5128: mov rsi, r13
    rsi = v2796;

    // 0x1418e512b: shr rsi, 0x1b
    rsi = t6;

    // 0x1418e512f: mov ecx, esi
    rcx = t7;

    // 0x1418e5138: and ecx, r9d
    rcx = t8;

    // 0x1418e513b: mov ebx, ecx
    rbx = t8;

    // 0x1418e5147: seta cl
    rcx = t9;

    // 0x1418e514a: lea edx, [rsi + r9]
    rdx = t10;

    // 0x1418e514e: add edx, ecx
    rdx = t11;

    // 0x1418e5150: mov esi, edx
    rsi = t11;

    // 0x1418e5152: and esi, r9d
    rsi = t12;

    // 0x1418e5155: shl rdx, 0x1b
    rdx = t13;

    // 0x1418e5159: or rax, rdx
    rax = t14;

    // 0x1418e515c: mov rdx, r13
    rdx = v2796;

    // 0x1418e5166: shr rdx, 0x36
    rdx = t15;

    // 0x1418e516a: mov rdi, rdx
    rdi = v2950;

    // 0x1418e5176: seta dl
    rdx = t16;

    // 0x1418e5179: or cl, dl
    rcx = t17;

    // 0x1418e517b: movzx ecx, cl
    rcx = t18;

    // 0x1418e517e: add ecx, edi
    rcx = t19;

    // 0x1418e5180: dec ecx
    rcx = t20;

    // 0x1418e5182: shl rcx, 0x36
    rcx = t21;

    // 0x1418e5190: and rax, rdx
    rax = t22;

    // 0x1418e5193: or rax, rcx
    rax = t23;

    // 0x1418e519d: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1418e51c6: sub rcx, rax
    rcx = t24;

    // 0x1418e51c9: imul rcx, rdx
    rcx = v3087;

    // 0x1418e51cd: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1418e51d8: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1418e51ed: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1418e51fc: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1418e5208: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1418e5217: mov r10, qword ptr [r12 + 0xe8]
    r10 = v2051;

    // 0x1418e5226: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1418e5232: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1418e5258: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1418e5267: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1418e5294: mov r14, qword ptr [r12 + 0x170]
    r14 = v2049;

    // 0x1418e52b2: mov rsi, r12
    rsi = v3296;

    // 0x1418e52b5: xor rsi, rax
    rsi = v3298;

    // 0x1418e52bc: mov rcx, rsi
    rcx = v3309;

    // 0x1418e52c3: mov rdi, rsi
    rdi = v3309;

    // 0x1418e52d4: mov r9, rdi
    r9 = v3345;

    // 0x1418e52e1: mov rsi, r12
    rsi = v3296;

    // 0x1418e52e4: xor rsi, rax
    rsi = v3351;

    // 0x1418e52eb: mov rcx, rsi
    rcx = v3362;

    // 0x1418e52f2: mov rdi, rsi
    rdi = v3362;

    // 0x1418e530d: imul rsi, r8
    rsi = t25;

    // 0x1418e5314: mov r11, r9
    r11 = v3349;

    // 0x1418e533a: mov r8, r12
    r8 = v3296;

    // 0x1418e533d: xor r8, rdi
    r8 = v3446;

    // 0x1418e5344: mov rcx, r8
    rcx = v3457;

    // 0x1418e534b: mov r9, r8
    r9 = v3457;

    // 0x1418e5381: mov r8, r12
    r8 = v3296;

    // 0x1418e5384: xor r8, rax
    r8 = v3535;

    // 0x1418e538b: mov rcx, r8
    rcx = v3546;

    // 0x1418e5392: mov r9, r8
    r9 = v3546;

    // 0x1418e5399: shr r9, cl
    r9 = v3561;

    // 0x1418e53cd: imul rcx, r10
    rcx = t26;

    // 0x1418e53d8: movzx ecx, cl
    rcx = t27;

    // 0x1418e53e5: mov r10, rcx
    r10 = v3653;

    // 0x1418e53e8: mov r15, rcx
    r15 = v3653;

    // 0x1418e53eb: xor r10, r8
    r10 = t28;

    // 0x1418e53ee: imul r10, r8
    r10 = t29;

    // 0x1418e53f2: mov rcx, r10
    rcx = v3668;

    // 0x1418e53f5: shr rcx, 0x3c
    rcx = t30;

    // 0x1418e53f9: mov r9, r10
    r9 = v3668;

    // 0x1418e53fc: shr r9, 0x20
    r9 = t31;

    // 0x1418e5400: shr r9, cl
    r9 = t32;

    // 0x1418e540d: mov rbx, r15
    rbx = v3659;

    // 0x1418e5410: xor rbx, r11
    rbx = t33;

    // 0x1418e5413: imul rbx, r11
    rbx = t34;

    // 0x1418e5417: mov rcx, rbx
    rcx = v3708;

    // 0x1418e541a: shr rcx, 0x3c
    rcx = t35;

    // 0x1418e541e: mov rdi, rbx
    rdi = v3708;

    // 0x1418e5421: shr rdi, 0x20
    rdi = t36;

    // 0x1418e5425: shr rdi, cl
    rdi = t37;

    // 0x1418e5428: xor r9, r10
    r9 = t38;

    // 0x1418e542b: imul r9, r8
    r9 = t39;

    // 0x1418e542f: xor rdi, rbx
    rdi = t40;

    // 0x1418e5432: imul rdi, r11
    rdi = t41;

    // 0x1418e5436: xor r9, rdi
    r9 = t42;

    // 0x1418e5443: xor r8, r9
    r8 = t43;

    // 0x1418e5457: mov r10, r15
    r10 = v3659;

    // 0x1418e545a: xor r10, r9
    r10 = t44;

    // 0x1418e545d: imul r10, r9
    r10 = t45;

    // 0x1418e5461: mov rcx, r10
    rcx = v3797;

    // 0x1418e5464: shr rcx, 0x3c
    rcx = t46;

    // 0x1418e5468: mov r11, r10
    r11 = v3797;

    // 0x1418e546b: shr r11, 0x20
    r11 = t47;

    // 0x1418e546f: shr r11, cl
    r11 = t48;

    // 0x1418e5472: xor r11, r10
    r11 = t49;

    // 0x1418e5475: imul r11, r9
    r11 = t50;

    // 0x1418e5479: xor r11, rdi
    r11 = t51;

    // 0x1418e5486: xor r9, r11
    r9 = t52;

    // 0x1418e5493: mov r11, r15
    r11 = v3659;

    // 0x1418e5496: xor r11, r10
    r11 = t53;

    // 0x1418e5499: imul r11, r10
    r11 = t54;

    // 0x1418e549d: mov rcx, r11
    rcx = v3864;

    // 0x1418e54a0: shr rcx, 0x3c
    rcx = t55;

    // 0x1418e54a4: mov rbx, r11
    rbx = v3864;

    // 0x1418e54a7: shr rbx, 0x20
    rbx = t56;

    // 0x1418e54ab: shr rbx, cl
    rbx = t57;

    // 0x1418e54ae: xor rbx, r11
    rbx = t58;

    // 0x1418e54b1: imul rbx, r10
    rbx = t59;

    // 0x1418e54b5: xor rbx, rdi
    rbx = t60;

    // 0x1418e54c2: xor rcx, rbx
    rcx = t61;

    // 0x1418e54c5: or rcx, r8
    rcx = t62;

    // 0x1418e54d2: imul rdi, r14
    rdi = t63;

    // 0x1418e54e0: or rcx, r9
    rcx = t64;

    // 0x1418e54e3: sete r8b
    r8 = t65;

    // 0x1418e54ee: mov ecx, r8d
    rcx = t66;

    // 0x1418e54f1: or cl, dil
    rcx = t67;

    // 0x1418e54f4: add edi, r8d
    rdi = t68;

    // 0x1418e54f7: mov ebx, edi
    rbx = t68;

    // 0x1418e54f9: sub dil, cl
    rdi = t69;

    // 0x1418e54fc: and bl, 0x1f
    rbx = t70;

    // 0x1418e5502: seta cl
    rcx = t71;

    // 0x1418e5505: and dil, 0x1f
    rdi = t72;

    // 0x1418e550c: sbb cl, 0
    rcx = t73;

    // 0x1418e550f: shl cl, 5
    rcx = t74;

    // 0x1418e5512: or cl, dil
    rcx = t75;

    // 0x1418e5515: movzx ecx, cl
    rcx = t76;

    // 0x1418e5522: mov r9, rcx
    r9 = v4056;

    // 0x1418e5525: mov r11, rcx
    r11 = v4056;

    // 0x1418e5528: xor r9, r8
    r9 = t77;

    // 0x1418e552b: imul r9, r8
    r9 = t78;

    // 0x1418e552f: mov rcx, r9
    rcx = v4071;

    // 0x1418e5532: shr rcx, 0x3c
    rcx = t79;

    // 0x1418e5536: mov rdi, r9
    rdi = v4071;

    // 0x1418e5539: shr rdi, 0x20
    rdi = t80;

    // 0x1418e553d: shr rdi, cl
    rdi = t81;

    // 0x1418e5540: xor rdi, r9
    rdi = t82;

    // 0x1418e554d: mov r10, r11
    r10 = v4062;

    // 0x1418e5550: mov rbx, r11
    rbx = v4062;

    // 0x1418e5553: xor r10, r9
    r10 = t83;

    // 0x1418e5556: imul r10, r9
    r10 = t84;

    // 0x1418e555a: mov rcx, r10
    rcx = v4120;

    // 0x1418e555d: shr rcx, 0x3c
    rcx = t85;

    // 0x1418e5561: mov r11, r10
    r11 = v4120;

    // 0x1418e5564: shr r11, 0x20
    r11 = t86;

    // 0x1418e5568: shr r11, cl
    r11 = t87;

    // 0x1418e556b: imul rdi, r8
    rdi = t88;

    // 0x1418e556f: xor r11, r10
    r11 = t89;

    // 0x1418e5572: imul r11, r9
    r11 = t90;

    // 0x1418e5576: xor rdi, r11
    rdi = t91;

    // 0x1418e5579: mov r14, r11
    r14 = v4160;

    // 0x1418e558c: sete r8b
    r8 = t92;

    // 0x1418e5590: mov r10, r8
    r10 = v4190;

    // 0x1418e55a4: mov r11, rbx
    r11 = v4111;

    // 0x1418e55ae: mov r8, rbx
    r8 = v4111;

    // 0x1418e55b1: xor r8, rdi
    r8 = t93;

    // 0x1418e55b4: imul r8, rdi
    r8 = t94;

    // 0x1418e55b8: mov rcx, r8
    rcx = v4229;

    // 0x1418e55bb: shr rcx, 0x3c
    rcx = t95;

    // 0x1418e55bf: mov r9, r8
    r9 = v4229;

    // 0x1418e55c2: shr r9, 0x20
    r9 = t96;

    // 0x1418e55c6: shr r9, cl
    r9 = t97;

    // 0x1418e55c9: xor r9, r8
    r9 = t98;

    // 0x1418e55cc: imul r9, rdi
    r9 = t99;

    // 0x1418e55d0: xor r9, r14
    r9 = t100;

    // 0x1418e55e4: sete bl
    rbx = t101;

    // 0x1418e55f4: mov r8, r11
    r8 = v4207;

    // 0x1418e55f7: xor r8, rdi
    r8 = t102;

    // 0x1418e55fa: imul r8, rdi
    r8 = t103;

    // 0x1418e55fe: mov rcx, r8
    rcx = v4314;

    // 0x1418e5601: shr rcx, 0x3c
    rcx = t104;

    // 0x1418e5605: mov r9, r8
    r9 = v4314;

    // 0x1418e5608: shr r9, 0x20
    r9 = t105;

    // 0x1418e560c: shr r9, cl
    r9 = t106;

    // 0x1418e560f: xor r9, r8
    r9 = t107;

    // 0x1418e5612: imul r9, rdi
    r9 = t108;

    // 0x1418e5616: mov ecx, ebx
    rcx = t109;

    // 0x1418e5618: and cl, r10b
    rcx = t110;

    // 0x1418e561b: xor r9, r14
    r9 = t111;

    // 0x1418e5630: sete dil
    rdi = t112;

    // 0x1418e563a: movzx ecx, cl
    rcx = t113;

    // 0x1418e563d: and ecx, edi
    rcx = t114;

    // 0x1418e5643: or rax, rcx
    rax = t115;

    // 0x1418e564d: lea rcx, [rsi + rdi]
    rcx = t116;

    // 0x1418e5651: imul rcx, rax
    rcx = t117;

    // 0x1418e565c: add rsi, r8
    rsi = t118;

    // 0x1418e565f: sub rsi, rcx
    rsi = t119;

    // 0x1418e5662: add rcx, r13
    rcx = t120;

    // 0x1418e5665: mov r14, qword ptr [rbp - 0x10]
    r14 = v3072;

    // 0x1418e5669: imul rsi, r14
    rsi = v4440;

    // 0x1418e567c: mov rcx, rdx
    rcx = v3216;

    // 0x1418e5688: mov r8, rsi
    r8 = v4468;

    // 0x1418e5690: mov rsi, rcx
    rsi = v4503;

    // 0x1418e5697: or r8, rsi
    r8 = v4499;

    // 0x1418e56d5: mov rbx, rdx
    rbx = v4589;

    // 0x1418e56d8: xor rbx, r10
    rbx = v4596;

    // 0x1418e56df: mov rcx, rbx
    rcx = v4607;

    // 0x1418e56e6: mov r9, rbx
    r9 = v4607;

    // 0x1418e56f0: or r8, rsi
    r8 = v4574;

    // 0x1418e5704: mov rbx, rdx
    rbx = v4589;

    // 0x1418e5707: xor rbx, r10
    rbx = v4654;

    // 0x1418e570e: mov rcx, rbx
    rcx = v4665;

    // 0x1418e5715: mov rsi, rbx
    rsi = v4665;

    // 0x1418e5740: mov rbx, rdx
    rbx = v4589;

    // 0x1418e5743: xor rbx, r9
    rbx = v4721;

    // 0x1418e574a: mov rcx, rbx
    rcx = v4732;

    // 0x1418e5751: mov r15, rbx
    r15 = v4732;

    // 0x1418e5772: mov r9, rdi
    r9 = v4422;

    // 0x1418e5778: mov r13, r8
    r13 = v4636;

    // 0x1418e578d: or rcx, r10
    rcx = v4714;

    // 0x1418e579d: xor rdx, r10
    rdx = v4840;

    // 0x1418e57a4: mov rcx, rdx
    rcx = v4849;

    // 0x1418e57ab: mov r15, rdx
    r15 = v4849;

    // 0x1418e57d6: or r8, rax
    r8 = t121;

    // 0x1418e57d9: imul r8, r9
    r8 = t122;

    // 0x1418e57e7: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3042;

    // 0x1418e57fb: mov rsi, rdx
    rsi = v4946;

    // 0x1418e583b: mov r15, r12
    r15 = v3296;

    // 0x1418e583e: mov rdx, r12
    rdx = v3296;

    // 0x1418e5841: xor rdx, rax
    rdx = v5024;

    // 0x1418e5848: mov rcx, rdx
    rcx = v5037;

    // 0x1418e584f: mov rdi, rdx
    rdi = v5037;

    // 0x1418e5866: mov r9, r12
    r9 = v3296;

    // 0x1418e5869: xor r9, rdx
    r9 = v5073;

    // 0x1418e5870: mov rcx, r9
    rcx = v5084;

    // 0x1418e5877: mov rbx, r9
    rbx = v5084;

    // 0x1418e5896: sub rax, r8
    rax = t123;

    // 0x1418e5899: imul rax, r14
    rax = v5138;

    // 0x1418e58b3: add rsi, rax
    rsi = v4954;

    // 0x1418e58bd: mov rsi, rax
    rsi = v5170;

    // 0x1418e58dc: mov r14, rax
    r14 = v5229;

    // 0x1418e58f0: mov rdx, r12
    rdx = v3296;

    // 0x1418e58f3: xor rdx, rax
    rdx = v5244;

    // 0x1418e58fa: mov rcx, rdx
    rcx = v5255;

    // 0x1418e5901: mov r9, rdx
    r9 = v5255;

    // 0x1418e592e: mov rbx, rax
    rbx = v5329;

    // 0x1418e5942: mov rdx, r12
    rdx = v3296;

    // 0x1418e5949: xor rdx, rax
    rdx = v5344;

    // 0x1418e5950: mov rcx, rdx
    rcx = v5366;

    // 0x1418e5957: mov r9, rdx
    r9 = v5366;

    // 0x1418e5989: mov r14, rcx
    r14 = v5457;

    // 0x1418e599d: mov rdx, rsi
    rdx = v5193;

    // 0x1418e59a0: mov r9, rsi
    r9 = v5193;

    // 0x1418e59a3: xor r9, rax
    r9 = v5472;

    // 0x1418e59aa: mov rcx, r9
    rcx = v5485;

    // 0x1418e59b1: mov rsi, r9
    rsi = v5485;

    // 0x1418e59cc: mov r9, rdx
    r9 = v5474;

    // 0x1418e59cf: xor r9, rax
    r9 = v5525;

    // 0x1418e59d6: mov rcx, r9
    rcx = v5536;

    // 0x1418e59dd: mov r12, r9
    r12 = v5536;

    // 0x1418e5a17: mov r13, rdx
    r13 = v5474;

    // 0x1418e5a1a: mov r10, rdx
    r10 = v5474;

    // 0x1418e5a24: xor r13, rax
    r13 = v5619;

    // 0x1418e5a2b: mov rcx, r13
    rcx = v5643;

    // 0x1418e5a32: mov r12, r13
    r12 = v5643;

    // 0x1418e5a61: or rcx, r9
    rcx = v5599;

    // 0x1418e5a71: mov rax, r10
    rax = v5623;

    // 0x1418e5a74: xor rax, r9
    rax = v5735;

    // 0x1418e5a7b: mov rcx, rax
    rcx = v5746;

    // 0x1418e5a82: mov r12, rax
    r12 = v5746;

    // 0x1418e5ad8: mov r14, r11
    r14 = v5864;

    // 0x1418e5adb: xor r14, rax
    r14 = v5871;

    // 0x1418e5ae2: mov rcx, r14
    rcx = v5882;

    // 0x1418e5ae9: mov r12, r14
    r12 = v5882;

    // 0x1418e5b07: mov r14, r11
    r14 = v5864;

    // 0x1418e5b0a: xor r14, rdx
    r14 = v5929;

    // 0x1418e5b11: mov rcx, r14
    rcx = v5940;

    // 0x1418e5b18: mov rax, r14
    rax = v5940;

    // 0x1418e5b38: mov r9, rcx
    r9 = v5991;

    // 0x1418e5b52: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4636;

    // 0x1418e5b59: lea rdx, [r8 + rcx]
    rdx = t124;

    // 0x1418e5b61: mov r13, r14
    r13 = v6039;

    // 0x1418e5b75: mov r14, r11
    r14 = v5864;

    // 0x1418e5b78: xor r14, r8
    r14 = v6054;

    // 0x1418e5b7f: mov rcx, r14
    rcx = v6065;

    // 0x1418e5b86: mov r12, r14
    r12 = v6065;

    // 0x1418e5b90: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5146;

    // 0x1418e5b94: mov r15, qword ptr [rbp - 0xb8]
    r15 = v5174;

    // 0x1418e5bc8: mov r8, r11
    r8 = v5864;

    // 0x1418e5bcb: xor r8, rdx
    r8 = v6143;

    // 0x1418e5bd2: mov rcx, r8
    rcx = v6154;

    // 0x1418e5bd9: mov r14, r8
    r14 = v6154;

    // 0x1418e5c1a: or rcx, r9
    rcx = v5998;

    // 0x1418e5c24: or rcx, r10
    rcx = v5911;

    // 0x1418e5c27: or rcx, qword ptr [rbp - 0x48]
    rcx = t125;

    // 0x1418e5c2b: or rcx, rdx
    rcx = v6267;

    // 0x1418e5c2e: mov r12, rdx
    r12 = v6233;

    // 0x1418e5c35: imul rcx, qword ptr [rbp - 0x98]
    rcx = t126;

    // 0x1418e5c47: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3042;

    // 0x1418e5c4e: mov r9, qword ptr [rbp - 0x20]
    r9 = v4969;

    // 0x1418e5c55: sub rdx, rcx
    rdx = t127;

    // 0x1418e5c62: add r8, rdx
    r8 = t128;

    // 0x1418e5c65: mov rdx, r9
    rdx = v6309;

    // 0x1418e5c6c: add rdx, rcx
    rdx = t129;

    // 0x1418e5c6f: mov r9, qword ptr [rbp - 0x10]
    r9 = v3072;

    // 0x1418e5c73: imul r8, r9
    r8 = v6329;

    // 0x1418e5c77: add rdx, r8
    rdx = t130;

    // 0x1418e5cbc: imul r8, r9
    r8 = v6408;

    // 0x1418e5ccd: mov r9, qword ptr [rbp - 0x60]
    r9 = v3296;

    // 0x1418e5cd1: mov rbx, r9
    rbx = v6448;

    // 0x1418e5cd4: xor rbx, rdx
    rbx = v6446;

    // 0x1418e5cdb: mov rcx, rbx
    rcx = v6459;

    // 0x1418e5ce2: mov r8, rbx
    r8 = v6459;

    // 0x1418e5d05: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5311;

    // 0x1418e5d0c: or rdx, qword ptr [rbp - 0xa0]
    rdx = v5211;

    // 0x1418e5d16: mov r15, qword ptr [rbp - 0x38]
    r15 = v5444;

    // 0x1418e5d27: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v5474;

    // 0x1418e5d2e: xor rbx, rdx
    rbx = v6543;

    // 0x1418e5d35: mov rcx, rbx
    rcx = v6554;

    // 0x1418e5d3c: mov r13, rbx
    r13 = v6554;

    // 0x1418e5d50: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4946;

    // 0x1418e5d64: mov r10, rcx
    r10 = v6620;

    // 0x1418e5d75: imul rdi, r15
    rdi = v6508;

    // 0x1418e5d79: mov rcx, r13
    rcx = v6640;

    // 0x1418e5d96: mov r8, r9
    r8 = v6448;

    // 0x1418e5d99: xor r8, rsi
    r8 = v6683;

    // 0x1418e5da0: mov rcx, r8
    rcx = v6694;

    // 0x1418e5da7: mov r9, r8
    r9 = v6694;

    // 0x1418e5dc3: imul rdx, r10
    rdx = v6675;

    // 0x1418e5dd4: xor r11, rsi
    r11 = v6764;

    // 0x1418e5ddb: mov rcx, r11
    rcx = v6773;

    // 0x1418e5de2: mov rdi, r11
    rdi = v6773;

    // 0x1418e5df6: mov rax, rdi
    rax = v6813;

    // 0x1418e5e00: mov rdi, r9
    rdi = v6734;

    // 0x1418e5e18: add rdi, rdx
    rdi = v6756;

    // 0x1418e5e1b: mov rcx, rax
    rcx = v6820;

    // 0x1418e5e3c: mov r8, qword ptr [rbp - 0x90]
    r8 = v4111;

    // 0x1418e5e43: xor r8, rdx
    r8 = t131;

    // 0x1418e5e46: imul r8, rdx
    r8 = t132;

    // 0x1418e5e4a: mov rcx, r8
    rcx = v6900;

    // 0x1418e5e4d: shr rcx, 0x3c
    rcx = t133;

    // 0x1418e5e51: mov rsi, r8
    rsi = v6900;

    // 0x1418e5e54: shr rsi, 0x20
    rsi = t134;

    // 0x1418e5e58: shr rsi, cl
    rsi = t135;

    // 0x1418e5e5b: add rax, rdi
    rax = v6857;

    // 0x1418e5e5e: xor rsi, r8
    rsi = t136;

    // 0x1418e5e61: imul rsi, rdx
    rsi = t137;

    // 0x1418e5e65: xor rsi, qword ptr [rbp - 0x78]
    rsi = t138;

    // 0x1418e5e70: mov rcx, rsi
    rcx = v6948;

    // 0x1418e5e73: sub rcx, rax
    rcx = t139;

    // 0x1418e5e80: add rdx, rcx
    rdx = t140;

    // 0x1418e5e8d: mov r15, qword ptr [rbp - 0x80]
    r15 = v3125;

    // 0x1418e5e91: mov r9, r15
    r9 = v6988;

    // 0x1418e5e9b: mov rcx, r9
    rcx = v6999;

    // 0x1418e5ea2: mov rdi, r9
    rdi = v6999;

    // 0x1418e5eb6: mov r11, r15
    r11 = v6988;

    // 0x1418e5ec0: mov rcx, r11
    rcx = v7039;

    // 0x1418e5ec7: mov rbx, r11
    rbx = v7039;

    // 0x1418e5ef9: mov r9, r15
    r9 = v6988;

    // 0x1418e5f03: mov rcx, r9
    rcx = v7117;

    // 0x1418e5f0a: mov r11, r9
    r11 = v7117;

    // 0x1418e5f3d: mov r8, r15
    r8 = v6988;

    // 0x1418e5f47: mov rcx, r8
    rcx = v7200;

    // 0x1418e5f4e: mov r9, r8
    r9 = v7200;

    // 0x1418e5f62: mov r10, qword ptr [rbp - 0x20]
    r10 = v6361;

    // 0x1418e5f90: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4397;

    // 0x1418e5f94: or ecx, esi
    rcx = t114;

    // 0x1418e5f9a: imul rdx, rcx
    rdx = t141;

    // 0x1418e5fa8: mov r9, r15
    r9 = v6988;

    // 0x1418e5fb2: mov rcx, r9
    rcx = v7329;

    // 0x1418e5fb9: mov r8, r9
    r8 = v7329;

    // 0x1418e5fd0: sub rsi, rdx
    rsi = t142;

    // 0x1418e5fe4: mov r10, r15
    r10 = v6988;

    // 0x1418e5fee: mov rcx, r10
    rcx = v7398;

    // 0x1418e5ff5: mov rdi, r10
    rdi = v7398;

    // 0x1418e6013: mov r10, r15
    r10 = v6988;

    // 0x1418e601d: mov rcx, r10
    rcx = v7456;

    // 0x1418e6024: mov r11, r10
    r11 = v7456;

    // 0x1418e605f: mov r10, r15
    r10 = v6988;

    // 0x1418e6069: mov rcx, r10
    rcx = v7539;

    // 0x1418e6070: mov r11, r10
    r11 = v7539;

    // 0x1418e6077: shr r11, cl
    r11 = v7554;

    // 0x1418e6091: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3099;

    // 0x1418e609b: add r8, rdx
    r8 = t143;

    // 0x1418e609e: mov r10, qword ptr [rbp - 0x40]
    r10 = v3042;

    // 0x1418e60a2: mov r14, qword ptr [rbp - 0x10]
    r14 = v3072;

    // 0x1418e60ad: imul rsi, r10
    rsi = v7368;

    // 0x1418e60b1: add r8, rsi
    r8 = t144;

    // 0x1418e60be: mov rbx, r10
    rbx = v7661;

    // 0x1418e60cb: mov r11, r15
    r11 = v6988;

    // 0x1418e60d5: mov rcx, r11
    rcx = v7676;

    // 0x1418e60dc: mov r10, r11
    r10 = v7676;

    // 0x1418e60fa: sub r10, rdx
    r10 = t145;

    // 0x1418e60fd: sub r10, rsi
    r10 = t146;

    // 0x1418e610a: add rax, r10
    rax = t147;

    // 0x1418e6111: add rax, r8
    rax = v7639;

    // 0x1418e6118: mov r13, qword ptr [rbp - 0x108]
    r13 = v2796;

    // 0x1418e611f: lea eax, [r13 + 1]
    rax = t148;

    // 0x1418e6128: and eax, esi
    rax = t149;

    // 0x1418e612d: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2846;

    // 0x1418e6134: adc edx, 0
    rdx = t150;

    // 0x1418e6137: mov ecx, edx
    rcx = t150;

    // 0x1418e6139: shl rdx, 0x1b
    rdx = t151;

    // 0x1418e613d: or rax, rdx
    rax = t152;

    // 0x1418e6140: and ecx, esi
    rcx = t153;

    // 0x1418e6148: mov rcx, qword ptr [rbp - 0x128]
    rcx = v2950;

    // 0x1418e614f: adc cx, 0
    rcx = t154;

    // 0x1418e6153: movzx ecx, cx
    rcx = t155;

    // 0x1418e6156: shl rcx, 0x36
    rcx = t156;

    // 0x1418e6164: and rax, r11
    rax = t157;

    // 0x1418e6167: or rax, rcx
    rax = t158;

    // 0x1418e6174: imul rcx, rax
    rcx = t159;

    // 0x1418e6189: imul r8, rax
    r8 = t160;

    // 0x1418e618d: mov r15, qword ptr [rbp - 0x120]
    r15 = v3244;

    // 0x1418e6194: mov eax, r15d
    rax = t161;

    // 0x1418e6197: and eax, 0x2896f40
    rax = t162;

    // 0x1418e619c: add eax, eax
    rax = t163;

    // 0x1418e61a3: lea ebx, [r15 + rdx]
    rbx = t164;

    // 0x1418e61ac: and ebx, ecx
    rbx = t165;

    // 0x1418e61ae: neg eax
    rax = t166;

    // 0x1418e61b0: lea r12d, [r15 + rax]
    r12 = t167;

    // 0x1418e61b4: add r12d, 0x6896f40
    r12 = t168;

    // 0x1418e61bb: and r12d, ecx
    r12 = t169;

    // 0x1418e61c4: mov rcx, r15
    rcx = v7924;

    // 0x1418e61c7: shr rcx, 0x1b
    rcx = t170;

    // 0x1418e61cb: mov rax, r15
    rax = v7924;

    // 0x1418e61ce: shr rax, 0x1a
    rax = t171;

    // 0x1418e61d2: and eax, 0x2bb3b0f
    rax = t172;

    // 0x1418e61db: setb dil
    rdi = t173;

    // 0x1418e61e4: seta sil
    rsi = t174;

    // 0x1418e61e8: add ecx, edi
    rcx = t175;

    // 0x1418e61f0: lea edx, [rcx + r9]
    rdx = t176;

    // 0x1418e61f4: mov ebx, edx
    rbx = t176;

    // 0x1418e61f6: and ebx, r14d
    rbx = t177;

    // 0x1418e61f9: sub edx, eax
    rdx = t178;

    // 0x1418e61fb: sub edx, esi
    rdx = t179;

    // 0x1418e61fd: and r14d, edx
    r14 = t180;

    // 0x1418e6200: shl rdx, 0x1b
    rdx = t181;

    // 0x1418e6204: or r12, rdx
    r12 = t182;

    // 0x1418e6207: mov rdx, r15
    rdx = v7924;

    // 0x1418e620a: shr rdx, 0x36
    rdx = t183;

    // 0x1418e620e: shr r15, 0x35
    r15 = t184;

    // 0x1418e6212: and r15d, 0x178
    r15 = t185;

    // 0x1418e6222: sete r10b
    r10 = t186;

    // 0x1418e6226: and r10d, edi
    r10 = t187;

    // 0x1418e622e: setb cl
    rcx = t188;

    // 0x1418e6231: or ecx, r10d
    rcx = t189;

    // 0x1418e6239: seta dil
    rdi = t190;

    // 0x1418e623d: add eax, esi
    rax = t191;

    // 0x1418e623f: neg eax
    rax = t192;

    // 0x1418e6248: sete bl
    rbx = t193;

    // 0x1418e624b: and ebx, esi
    rbx = t194;

    // 0x1418e624d: or ebx, edi
    rbx = t195;

    // 0x1418e624f: or ebx, r15d
    rbx = t196;

    // 0x1418e6252: add ecx, edx
    rcx = t197;

    // 0x1418e6254: sub ecx, ebx
    rcx = t198;

    // 0x1418e6256: add ecx, 0x2bc
    rcx = t199;

    // 0x1418e625c: shl rcx, 0x36
    rcx = t200;

    // 0x1418e6260: and r12, r11
    r12 = t201;

    // 0x1418e6263: add r12, r8
    r12 = t202;

    // 0x1418e6266: add r12, rcx
    r12 = t203;

    // 0x1418e6269: imul r12, qword ptr [rbp - 0x38]
    r12 = v8313;

    // 0x1418e6272: sub r8, r12
    r8 = t204;

    // 0x1418e6275: add r13, r8
    r13 = t205;

    // 0x1418e6278: mov rax, qword ptr [rbp - 0x18]
    rax = v6620;

    // 0x1418e627c: imul rax, r13
    rax = v8344;

    // 0x1418e6287: lea r9, [r12 + rax]
    r9 = t206;

    // 0x1418e628b: neg r9
    r9 = t207;

    // 0x1418e6293: add rax, r9
    rax = v8354;

    // 0x1418e6296: sub r13, rax
    r13 = t208;

    // 0x1418e629e: mov r14, qword ptr [rbp - 0x58]
    r14 = v3190;

    // 0x1418e62a2: mov rdi, r14
    rdi = v8401;

    // 0x1418e62a8: mov rcx, r14
    rcx = v8401;

    // 0x1418e62b9: mov rsi, rdx
    rsi = v8428;

    // 0x1418e62c7: add rsi, r12
    rsi = v8441;

    // 0x1418e62d1: mov r15, rbx
    r15 = v8453;

    // 0x1418e62d8: add r15, rsi
    r15 = v8445;

    // 0x1418e62e8: add rax, rax
    rax = v8476;

    // 0x1418e62f5: add r10, r15
    r10 = v8491;

    // 0x1418e62f8: mov r11, r10
    r11 = v8493;

    // 0x1418e62fb: sub r10, rax
    r10 = v8493;

    // 0x1418e6325: mov rax, qword ptr [rbp - 0x48]
    rax = v7296;

    // 0x1418e6329: or rax, qword ptr [rbp - 0x30]
    rax = v8576;

    // 0x1418e6331: imul r13, rax
    r13 = t209;

    // 0x1418e6355: mov rax, rdi
    rax = v8609;

    // 0x1418e6396: lea rcx, [r8 + rax]
    rcx = t210;

    // 0x1418e639a: add r8, qword ptr [rbp - 0x150]
    r8 = t211;

    // 0x1418e63a1: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8321;

    // 0x1418e63a5: add rsi, qword ptr [rbp - 0xb0]
    rsi = t212;

    // 0x1418e63ac: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v8354;

    // 0x1418e63b3: sub rcx, rdx
    rcx = t213;

    // 0x1418e63b6: sub r8, rdx
    r8 = t214;

    // 0x1418e63b9: add rsi, rdx
    rsi = t215;

    // 0x1418e63bc: sub rcx, r9
    rcx = v8794;

    // 0x1418e63bf: sub r8, r9
    r8 = v8802;

    // 0x1418e63c2: add rsi, r9
    rsi = v8810;

    // 0x1418e63c5: sub rcx, r13
    rcx = t216;

    // 0x1418e63c8: sub r8, r13
    r8 = t217;

    // 0x1418e63cb: add rsi, r13
    rsi = t218;

    // 0x1418e63ce: mov r15, qword ptr [rbp - 0x50]
    r15 = v7617;

    // 0x1418e63d2: imul rcx, r15
    rcx = v8842;

    // 0x1418e63d6: sub r8, rcx
    r8 = t219;

    // 0x1418e63d9: add rsi, rcx
    rsi = t220;

    // 0x1418e63e1: add rsi, r8
    rsi = v8880;

    // 0x1418e63f2: mov r9, qword ptr [rbp - 0x158]
    r9 = v3112;

    // 0x1418e63f9: imul rcx, r9
    rcx = t221;

    // 0x1418e6404: mov rdi, rcx
    rdi = v8915;

    // 0x1418e6407: and rdi, rdx
    rdi = t222;

    // 0x1418e640a: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3296;

    // 0x1418e640e: add rdx, rdi
    rdx = v8923;

    // 0x1418e641b: imul r10, rdx
    r10 = t223;

    // 0x1418e641f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3042;

    // 0x1418e642e: or rdi, rsi
    rdi = t224;

    // 0x1418e643b: imul rdi, r8
    rdi = t225;

    // 0x1418e643f: mov r14, rdx
    r14 = v8932;

    // 0x1418e6442: imul rdx, r8
    rdx = t226;

    // 0x1418e6446: mov r8, r9
    r8 = v8913;

    // 0x1418e6449: sub r14, r9
    r14 = t227;

    // 0x1418e644c: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6536;

    // 0x1418e6450: imul r14, rbx
    r14 = v8988;

    // 0x1418e6454: add r8, r14
    r8 = t228;

    // 0x1418e6457: sub r10, r8
    r10 = t229;

    // 0x1418e645a: mov r12, qword ptr [rbp - 0x18]
    r12 = v6620;

    // 0x1418e645e: imul r10, r12
    r10 = v9010;

    // 0x1418e6462: sub rdi, r8
    rdi = t230;

    // 0x1418e6465: sub rdx, r8
    rdx = t231;

    // 0x1418e6468: mov r11, qword ptr [rbp - 0x160]
    r11 = v3231;

    // 0x1418e646f: sub r11, r8
    r11 = t232;

    // 0x1418e6472: add r8, r10
    r8 = t233;

    // 0x1418e6475: add r14, r10
    r14 = t234;

    // 0x1418e6478: sub rdi, r10
    rdi = t235;

    // 0x1418e647b: sub rdx, r10
    rdx = t236;

    // 0x1418e647e: sub r11, r10
    r11 = t237;

    // 0x1418e6481: neg r14
    r14 = t238;

    // 0x1418e6484: mov r9, r14
    r9 = v9090;

    // 0x1418e6487: mov r13, qword ptr [rbp - 0x28]
    r13 = v5991;

    // 0x1418e648f: sub rdi, r9
    rdi = v9066;

    // 0x1418e6497: sub rdx, r9
    rdx = v9074;

    // 0x1418e649a: sub r11, r9
    r11 = v9082;

    // 0x1418e649d: add r9, rdi
    r9 = v9114;

    // 0x1418e64a0: sub rdx, rdi
    rdx = v9118;

    // 0x1418e64a3: sub r11, rdi
    r11 = v9126;

    // 0x1418e64a6: mov rdi, r11
    rdi = v9150;

    // 0x1418e64a9: add r8, r9
    r8 = v9050;

    // 0x1418e64ac: sub r14, r9
    r14 = v9090;

    // 0x1418e64af: imul rdx, qword ptr [rbp - 0x48]
    rdx = t239;

    // 0x1418e64b4: add r8, rdx
    r8 = t240;

    // 0x1418e64b7: sub rdi, rdx
    rdi = t241;

    // 0x1418e64ba: sub r14, rdx
    r14 = t242;

    // 0x1418e64bd: mov r10, r15
    r10 = v8866;

    // 0x1418e64c0: imul rdi, r15
    rdi = v9188;

    // 0x1418e64c4: add r8, rdi
    r8 = t243;

    // 0x1418e64c7: sub r14, rdi
    r14 = t244;

    // 0x1418e64ca: mov r11, qword ptr [rbp - 0x10]
    r11 = v7705;

    // 0x1418e64d2: add r14, r8
    r14 = v9210;

    // 0x1418e64d5: mov rdi, rbx
    rdi = v8996;

    // 0x1418e64d8: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3138;

    // 0x1418e64df: imul rdi, r9
    rdi = v9242;

    // 0x1418e64ed: imul rdx, rdi
    rdx = t245;

    // 0x1418e64fb: imul rdi, r15
    rdi = t246;

    // 0x1418e64ff: add rdi, r9
    rdi = t247;

    // 0x1418e650c: imul r8, r9
    r8 = t248;

    // 0x1418e6510: add r8, rdx
    r8 = t249;

    // 0x1418e6513: imul r8, r12
    r8 = v9274;

    // 0x1418e6517: add rdi, r8
    rdi = t250;

    // 0x1418e651a: sub rdx, r8
    rdx = t251;

    // 0x1418e651d: mov r8, r9
    r8 = v9242;

    // 0x1418e6520: imul r8, r15
    r8 = t252;

    // 0x1418e6524: mov r9, rdx
    r9 = v9294;

    // 0x1418e652b: add rdi, r9
    rdi = v9286;

    // 0x1418e652e: add r8, rdx
    r8 = t253;

    // 0x1418e6531: sub r8, r9
    r8 = v9322;

    // 0x1418e6534: sub rdx, r9
    rdx = v9294;

    // 0x1418e6537: mov r15, qword ptr [rbp - 0x70]
    r15 = v8578;

    // 0x1418e653b: imul r8, r15
    r8 = t254;

    // 0x1418e653f: add rdi, r8
    rdi = t255;

    // 0x1418e6542: sub rdx, r8
    rdx = t256;

    // 0x1418e6545: mov r13, r11
    r13 = v9226;

    // 0x1418e6548: or r13, r10
    r13 = v9204;

    // 0x1418e654b: imul rdx, r13
    rdx = v9360;

    // 0x1418e654f: add rdx, rdi
    rdx = t257;

    // 0x1418e6559: and ecx, 0xffffff00
    rcx = t258;

    // 0x1418e655f: mov r12, qword ptr [rbp - 0x60]
    r12 = v3296;

    // 0x1418e6563: or r12d, ecx
    r12 = t258;

    // 0x1418e6570: mov r8, r12
    r8 = v9410;

    // 0x1418e6573: imul r8, r9
    r8 = t259;

    // 0x1418e6577: mov r10, rbx
    r10 = v8996;

    // 0x1418e657a: imul r10, r12
    r10 = v9410;

    // 0x1418e658c: imul rdi, r10
    rdi = t260;

    // 0x1418e6590: add rdi, r8
    rdi = t261;

    // 0x1418e6597: imul rbx, r10
    rbx = t262;

    // 0x1418e65a5: imul r8, r12
    r8 = t263;

    // 0x1418e65a9: imul r12, r11
    r12 = t264;

    // 0x1418e65ad: or ecx, esi
    rcx = t265;

    // 0x1418e65af: imul rcx, r9
    rcx = t266;

    // 0x1418e65b3: add r8, rbx
    r8 = t267;

    // 0x1418e65b6: add r12, rbx
    r12 = t268;

    // 0x1418e65b9: add rcx, r12
    rcx = t269;

    // 0x1418e65bc: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3636;

    // 0x1418e65c3: add rsi, r12
    rsi = t270;

    // 0x1418e65c6: add r12, qword ptr [rbp - 0x178]
    r12 = t271;

    // 0x1418e65cd: mov r11, qword ptr [rbp - 0x18]
    r11 = v6620;

    // 0x1418e65d1: imul r8, r11
    r8 = v9475;

    // 0x1418e65d5: add rdi, r8
    rdi = t272;

    // 0x1418e65d8: sub rcx, r8
    rcx = t273;

    // 0x1418e65db: sub rsi, r8
    rsi = t274;

    // 0x1418e65de: sub r12, r8
    r12 = t275;

    // 0x1418e65e1: mov r9, qword ptr [rbp - 0x28]
    r9 = v5991;

    // 0x1418e65e9: add rdi, rcx
    rdi = v9523;

    // 0x1418e65ec: mov r8, rsi
    r8 = v9539;

    // 0x1418e65ef: sub r8, rcx
    r8 = v9569;

    // 0x1418e65f2: mov rdx, r12
    rdx = v9547;

    // 0x1418e65f5: sub rdx, rcx
    rdx = v9579;

    // 0x1418e65f8: mov rbx, r15
    rbx = v9346;

    // 0x1418e65fb: imul r8, r15
    r8 = t276;

    // 0x1418e65ff: add rdi, r8
    rdi = t277;

    // 0x1418e6602: sub rdx, r8
    rdx = t278;

    // 0x1418e6605: mov r15, r13
    r15 = v9370;

    // 0x1418e6608: imul rdx, r13
    rdx = v9603;

    // 0x1418e660c: add rdx, rdi
    rdx = t279;

    // 0x1418e6613: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3042;

    // 0x1418e661d: mov r12, qword ptr [rbp - 0xd8]
    r12 = v5474;

    // 0x1418e6624: mov r10, r12
    r10 = v9653;

    // 0x1418e662a: mov rsi, r10
    rsi = v9657;

    // 0x1418e662d: mov r8, qword ptr [rbp - 0x58]
    r8 = v3190;

    // 0x1418e6631: sub rsi, r8
    rsi = v9664;

    // 0x1418e6634: mov r13, qword ptr [rbp - 0x38]
    r13 = v6536;

    // 0x1418e664a: sub rdi, rsi
    rdi = v9684;

    // 0x1418e6651: mov rdx, r11
    rdx = v9517;

    // 0x1418e6658: add rcx, rdi
    rcx = v9696;

    // 0x1418e665b: add rdi, rsi
    rdi = v9678;

    // 0x1418e666c: add r8, rdi
    r8 = v9712;

    // 0x1418e666f: sub rax, r8
    rax = v8765;

    // 0x1418e667c: sub rsi, rdi
    rsi = v9742;

    // 0x1418e6683: mov r8, r11
    r8 = v9722;

    // 0x1418e6686: sub r8, rdi
    r8 = v9756;

    // 0x1418e6689: sub r8, rsi
    r8 = v9758;

    // 0x1418e6690: sub rax, rsi
    rax = v9734;

    // 0x1418e6693: add rsi, r8
    rsi = v9774;

    // 0x1418e6696: sub rax, r8
    rax = v9778;

    // 0x1418e6699: add rcx, rsi
    rcx = v9786;

    // 0x1418e669c: add rdi, rsi
    rdi = v9786;

    // 0x1418e669f: imul rax, qword ptr [rbp - 0x50]
    rax = v9794;

    // 0x1418e66a4: add rcx, rax
    rcx = v9818;

    // 0x1418e66a7: add rdi, rax
    rdi = v9818;

    // 0x1418e66b2: add rdi, rcx
    rdi = v9822;

    // 0x1418e66bf: mov r8, qword ptr [rbp - 0x188]
    r8 = v3218;

    // 0x1418e66d4: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3958;

    // 0x1418e66db: or rsi, rax
    rsi = v9875;

    // 0x1418e66e8: imul rax, rsi
    rax = t280;

    // 0x1418e66f6: imul rcx, rsi
    rcx = t281;

    // 0x1418e66fa: sub rsi, r8
    rsi = v9877;

    // 0x1418e66fd: imul rsi, r13
    rsi = v9896;

    // 0x1418e6701: add r8, rsi
    r8 = v9904;

    // 0x1418e6704: sub rax, r8
    rax = t282;

    // 0x1418e6707: imul rax, rdx
    rax = v9916;

    // 0x1418e670b: sub rcx, r8
    rcx = t283;

    // 0x1418e670e: add r8, rax
    r8 = t284;

    // 0x1418e6711: add rsi, rax
    rsi = t285;

    // 0x1418e6714: sub rcx, rax
    rcx = t286;

    // 0x1418e6717: neg rsi
    rsi = t287;

    // 0x1418e671a: mov rax, rsi
    rax = v9960;

    // 0x1418e6721: add r8, rax
    r8 = v9936;

    // 0x1418e6724: sub rcx, rax
    rcx = v9952;

    // 0x1418e6727: sub rsi, rax
    rsi = v9960;

    // 0x1418e672a: imul rcx, rbx
    rcx = t288;

    // 0x1418e672e: add r8, rcx
    r8 = t289;

    // 0x1418e6731: sub rsi, rcx
    rsi = t290;

    // 0x1418e6734: imul rsi, r15
    rsi = v10010;

    // 0x1418e6738: add rsi, r8
    rsi = t291;

    // 0x1418e673b: mov rax, qword ptr [rbp - 0x110]
    rax = v5817;

    // 0x1418e6742: or rax, qword ptr [rbp - 0x78]
    rax = v7276;

    // 0x1418e6746: mov r11, qword ptr [rbp - 0x118]
    r11 = v5706;

    // 0x1418e674d: or r11, qword ptr [rbp - 0x130]
    r11 = v5606;

    // 0x1418e6754: or r11, rax
    r11 = v10032;

    // 0x1418e6757: mov r9, qword ptr [rbp - 0x140]
    r9 = v5229;

    // 0x1418e675e: or r9, qword ptr [rbp - 0x138]
    r9 = v5457;

    // 0x1418e676e: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3433;

    // 0x1418e6783: mov rbx, qword ptr [rbp - 0x88]
    rbx = v6039;

    // 0x1418e678c: mov eax, dword ptr [rbp - 0xd0]
    rax = t292;

    // 0x1418e6792: and al, byte ptr [rbp - 3]
    rax = t293;

    // 0x1418e6795: movzx eax, al
    rax = t294;

    // 0x1418e6798: mov r8, qword ptr [rbp - 0x180]
    r8 = v4190;

    // 0x1418e679f: and r8d, eax
    r8 = t295;

    // 0x1418e67a2: mov rax, r11
    rax = v10048;

    // 0x1418e67a5: or rax, r15
    rax = v9611;

    // 0x1418e67a8: or rax, qword ptr [rbp - 0x148]
    rax = v10130;

    // 0x1418e67af: or rax, r9
    rax = v10137;

    // 0x1418e67b2: or rax, rcx
    rax = v10144;

    // 0x1418e67b5: or rax, r8
    rax = t296;

    // 0x1418e67b8: or rax, rbx
    rax = v10158;

    // 0x1418e67c5: imul r8, rax
    r8 = t297;

    // 0x1418e67d3: mul rcx
    rax = t298;
    rdx = t299;

    // 0x1418e67d6: mov rcx, rax
    rcx = v10180;

    // 0x1418e67d9: add rdx, r8
    rdx = t300;

    // 0x1418e67e6: add rcx, rax
    rcx = t301;

    // 0x1418e67f3: adc r8, rdx
    r8 = t302;

    // 0x1418e67f6: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3270;

    // 0x1418e6801: mov rax, rcx
    rax = v10197;

    // 0x1418e680b: mov r15, rdx
    r15 = v10224;

    // 0x1418e680e: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3257;

    // 0x1418e6819: add r15, rax
    r15 = v10243;

    // 0x1418e681c: add r15, r8
    r15 = v10217;

    // 0x1418e6829: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3042;

    // 0x1418e6845: mov rax, r12
    rax = v9653;

    // 0x1418e6855: mov r9, rax
    r9 = v10303;

    // 0x1418e6858: xor r9, r8
    r9 = v10310;

    // 0x1418e685f: mov rcx, r9
    rcx = v10321;

    // 0x1418e6866: mov r13, r9
    r13 = v10321;

    // 0x1418e687d: mov r12, rax
    r12 = v10303;

    // 0x1418e6880: xor r12, r11
    r12 = v10357;

    // 0x1418e6887: mov rcx, r12
    rcx = v10368;

    // 0x1418e688e: mov r9, r12
    r9 = v10368;

    // 0x1418e68b0: mov r8, rax
    r8 = v10303;

    // 0x1418e68b3: xor r8, r11
    r8 = v10419;

    // 0x1418e68ba: mov rcx, r8
    rcx = v10430;

    // 0x1418e68c1: mov r12, r8
    r12 = v10430;

    // 0x1418e68ef: or r9, rcx
    r9 = v10461;

    // 0x1418e68fc: xor rax, r8
    rax = v10502;

    // 0x1418e6903: mov rcx, rax
    rcx = v10511;

    // 0x1418e690a: mov r12, rax
    r12 = v10511;

    // 0x1418e692e: or rcx, r9
    rcx = v10495;

    // 0x1418e6939: or r8, r10
    r8 = v9657;

    // 0x1418e6949: sub rcx, r8
    rcx = v10596;

    // 0x1418e6959: mov rax, qword ptr [rbp - 0xb8]
    rax = v6242;

    // 0x1418e6960: or rax, qword ptr [rbp - 0x18]
    rax = v6620;

    // 0x1418e6964: or rax, qword ptr [rbp - 0x30]
    rax = v10623;

    // 0x1418e6972: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3659;

    // 0x1418e6979: mov r12, rdx
    r12 = v10639;

    // 0x1418e697c: xor r12, r9
    r12 = t303;

    // 0x1418e697f: imul r12, r9
    r12 = t304;

    // 0x1418e6983: mov rcx, r12
    rcx = v10650;

    // 0x1418e6986: shr rcx, 0x3c
    rcx = t305;

    // 0x1418e698a: mov rbx, r12
    rbx = v10650;

    // 0x1418e698d: shr rbx, 0x20
    rbx = t306;

    // 0x1418e6991: shr rbx, cl
    rbx = t307;

    // 0x1418e6994: imul r10, rax
    r10 = v10613;

    // 0x1418e6998: add r10, r8
    r10 = v10679;

    // 0x1418e699b: xor rbx, r12
    rbx = t308;

    // 0x1418e699e: imul rbx, r9
    rbx = t309;

    // 0x1418e69ac: mov r12, rdx
    r12 = v10639;

    // 0x1418e69af: xor r12, r9
    r12 = t310;

    // 0x1418e69b2: imul r12, r9
    r12 = t311;

    // 0x1418e69b6: mov rcx, r12
    rcx = v10713;

    // 0x1418e69b9: shr rcx, 0x3c
    rcx = t312;

    // 0x1418e69bd: mov r8, r12
    r8 = v10713;

    // 0x1418e69c0: shr r8, 0x20
    r8 = t313;

    // 0x1418e69c4: shr r8, cl
    r8 = t314;

    // 0x1418e69c7: xor r8, r12
    r8 = t315;

    // 0x1418e69ca: imul r8, r9
    r8 = t316;

    // 0x1418e69ce: xor r8, rbx
    r8 = t317;

    // 0x1418e69db: mov r12, rdx
    r12 = v10639;

    // 0x1418e69de: xor r12, r9
    r12 = t318;

    // 0x1418e69e1: imul r12, r9
    r12 = t319;

    // 0x1418e69e5: mov rcx, r12
    rcx = v10771;

    // 0x1418e69e8: shr rcx, 0x3c
    rcx = t320;

    // 0x1418e69ec: mov r13, r12
    r13 = v10771;

    // 0x1418e69ef: shr r13, 0x20
    r13 = t321;

    // 0x1418e69f3: shr r13, cl
    r13 = t322;

    // 0x1418e6a00: xor rax, r8
    rax = t323;

    // 0x1418e6a03: xor r13, r12
    r13 = t324;

    // 0x1418e6a06: imul r13, r9
    r13 = t325;

    // 0x1418e6a0a: xor r13, rbx
    r13 = t326;

    // 0x1418e6a17: xor r8, r13
    r8 = t327;

    // 0x1418e6a1a: xor rdx, r11
    rdx = t328;

    // 0x1418e6a1d: imul rdx, r11
    rdx = t329;

    // 0x1418e6a21: mov rcx, rdx
    rcx = v10843;

    // 0x1418e6a24: shr rcx, 0x3c
    rcx = t330;

    // 0x1418e6a28: mov r9, rdx
    r9 = v10843;

    // 0x1418e6a2b: shr r9, 0x20
    r9 = t331;

    // 0x1418e6a2f: shr r9, cl
    r9 = t332;

    // 0x1418e6a32: or r8, rax
    r8 = t333;

    // 0x1418e6a35: xor r9, rdx
    r9 = t334;

    // 0x1418e6a38: imul r9, r11
    r9 = t335;

    // 0x1418e6a3c: xor r9, rbx
    r9 = t336;

    // 0x1418e6a49: xor rax, r9
    rax = t337;

    // 0x1418e6a4e: or rax, r8
    rax = t338;

    // 0x1418e6a51: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v2673;

    // 0x1418e6a58: mov r11, qword ptr [rbp - 0x80]
    r11 = v7779;

    // 0x1418e6a60: mov rax, qword ptr [rbp - 0x20]
    rax = v8892;

    // 0x1418e6a6e: mov rax, qword ptr [rbp - 0xc8]
    rax = v9381;

    // 0x1418e6a7d: mov rax, qword ptr [rbp - 0x60]
    rax = v9617;

    // 0x1418e6aa1: mov rax, qword ptr [rbp - 0x58]
    rax = v10223;

    // 0x1418e6aad: sete cl
    rcx = t339;

    // 0x1418e6ab0: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3929;

    // 0x1418e6abe: and rax, rdx
    rax = t340;

    // 0x1418e6ac1: or rcx, rax
    rcx = t341;

    // 0x1418e6ace: imul rax, rcx
    rax = t342;

    // 0x1418e6ad2: sub rax, r10
    rax = t343;

    // 0x1418e6ad5: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7296;

    // 0x1418e6ad9: imul rax, rdi
    rax = t344;

    // 0x1418e6add: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v3203;

    // 0x1418e6ae4: sub rdx, r10
    rdx = t345;

    // 0x1418e6ae7: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v3283;

    // 0x1418e6aee: sub rsi, r10
    rsi = t346;

    // 0x1418e6af1: lea rcx, [r10 + rax]
    rcx = t347;

    // 0x1418e6af5: sub rdx, rax
    rdx = t348;

    // 0x1418e6af8: sub rsi, rax
    rsi = t349;

    // 0x1418e6afb: mov rbx, qword ptr [rbp - 0x50]
    rbx = v7617;

    // 0x1418e6aff: imul rdx, rbx
    rdx = v11093;

    // 0x1418e6b03: add rcx, rdx
    rcx = t350;

    // 0x1418e6b06: sub rsi, rdx
    rsi = t351;

    // 0x1418e6b09: mov r10, qword ptr [rbp - 0x10]
    r10 = v7705;

    // 0x1418e6b11: add rsi, rcx
    rsi = v11115;

    // 0x1418e6b2d: mov r9, qword ptr [rbp - 0x18]
    r9 = v6620;

    // 0x1418e6b31: imul rax, r9
    rax = v11158;

    // 0x1418e6b35: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6734;

    // 0x1418e6b4c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5991;

    // 0x1418e6b54: add rcx, rax
    rcx = v11168;

    // 0x1418e6b57: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6813;

    // 0x1418e6b73: add rax, rcx
    rax = v11198;

    // 0x1418e6b76: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6948;

    // 0x1418e6b7d: sub rdx, rax
    rdx = t352;

    // 0x1418e6b8a: add rcx, rdx
    rcx = t353;

    // 0x1418e6b8d: imul rcx, rdi
    rcx = t354;

    // 0x1418e6ba5: add rdx, rcx
    rdx = t355;

    // 0x1418e6bba: mov r8, qword ptr [rbp - 0x38]
    r8 = v6536;

    // 0x1418e6bbe: imul rax, r8
    rax = v11299;

    // 0x1418e6bcf: imul rcx, r9
    rcx = v11309;

    // 0x1418e6bd6: mov rdx, rsi
    rdx = v11192;

    // 0x1418e6bdd: sub rax, rdx
    rax = v11321;

    // 0x1418e6be0: mov r9, rdx
    r9 = v11331;

    // 0x1418e6bf0: imul rdx, qword ptr [rbp - 0x70]
    rdx = t356;

    // 0x1418e6bf5: sub rax, rdx
    rax = t357;

    // 0x1418e6c02: add rsi, rax
    rsi = t358;

    // 0x1418e6c05: imul rsi, rbx
    rsi = v11369;

    // 0x1418e6c13: imul r8, rdi
    r8 = v11381;

    // 0x1418e6c17: sub rax, rsi
    rax = t359;

    // 0x1418e6c1a: add rax, rdi
    rax = t360;

    // 0x1418e6c2b: add r8, r9
    r8 = v11415;

    // 0x1418e6c2e: add r8, rdx
    r8 = t361;

    // 0x1418e6c31: add r8, rsi
    r8 = t362;

    // 0x1418e6c34: add r8, rax
    r8 = v11439;

    // 0x1418e6c41: add rax, r8
    rax = t363;

    // 0x1418e6c44: add rax, r11
    rax = t364;

    // 0x1418e6c4e: pop rbp
    rbp = v2057;

    // 0x1403f7918: mov rsp, r12
    rsp = v10920;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10935;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9232;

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
    rsi = v10959;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10972;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9850;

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
    r10 = v10022;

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
    rdx = v11137;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14008fbef: mov rsi, rdx
    rsi = v11555;

    // 0x14008fbf2: mov rax, rcx
    rax = v11499;

    // 0x14008fbf5: movabs rdx, 0xb4b1899036edd059
    rdx = 0xb4b1899036edd059;

    // 0x14008fbff: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14008fc09: mov r10, r8
    r10 = v11505;

    // 0x14008fc0c: imul r10, r9
    r10 = t365;

    // 0x14008fc10: mov rbx, r10
    rbx = v11643;

    // 0x14008fc13: shr rbx, 0x20
    rbx = t366;

    // 0x14008fc17: mov rcx, r10
    rcx = v11643;

    // 0x14008fc1a: shr rcx, 0x3c
    rcx = t367;

    // 0x14008fc1e: shr rbx, cl
    rbx = t368;

    // 0x14008fc21: xor rbx, r10
    rbx = t369;

    // 0x14008fc24: imul rbx, r9
    rbx = t370;

    // 0x14008fc28: xor rbx, r8
    rbx = t371;

    // 0x14008fc2e: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14008fc41: imul rax, rbx
    rax = t372;

    // 0x14008fc4f: xor rdi, r8
    rdi = t373;

    // 0x14008fc52: xor rdi, rax
    rdi = t374;

    // 0x14008fc55: imul rbx, rdx
    rbx = t375;

    // 0x14008fc60: sub rax, rbx
    rax = t376;

    // 0x14008fc63: mov rcx, rdi
    rcx = v11718;

    // 0x14008fc66: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t377;
    *(uint8_t*)0x7fff001fee4e = t378;
    *(uint8_t*)0x7fff001fee4d = t379;
    *(uint8_t*)0x7fff001fee4c = t380;
    *(uint8_t*)0x7fff001fee4b = t381;
    *(uint8_t*)0x7fff001fee4a = t382;
    *(uint8_t*)0x7fff001fee49 = t383;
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
    *(uint8_t*)0x7fff001fee77 = t384;
    *(uint8_t*)0x7fff001fee76 = t385;
    *(uint8_t*)0x7fff001fee75 = t386;
    *(uint8_t*)0x7fff001fee74 = t387;
    *(uint8_t*)0x7fff001fee73 = t388;
    *(uint8_t*)0x7fff001fee72 = t389;
    *(uint8_t*)0x7fff001fee71 = t390;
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
    *(uint8_t*)0x7fff001fee97 = t391;
    *(uint8_t*)0x7fff001fee96 = t392;
    *(uint8_t*)0x7fff001fee95 = t393;
    *(uint8_t*)0x7fff001fee94 = t394;
    *(uint8_t*)0x7fff001fee93 = t395;
    *(uint8_t*)0x7fff001fee92 = t396;
    *(uint8_t*)0x7fff001fee91 = t397;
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
    *(uint8_t*)0x7fff001feecf = t398;
    *(uint8_t*)0x7fff001feece = t399;
    *(uint8_t*)0x7fff001feecd = t400;
    *(uint8_t*)0x7fff001feecc = t401;
    *(uint8_t*)0x7fff001feecb = t402;
    *(uint8_t*)0x7fff001feeca = t403;
    *(uint8_t*)0x7fff001feec9 = t404;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t405;
    *(uint8_t*)0x7fff001fee26 = t406;
    *(uint8_t*)0x7fff001fee25 = t407;
    *(uint8_t*)0x7fff001fee24 = t408;
    *(uint8_t*)0x7fff001fee23 = t409;
    *(uint8_t*)0x7fff001fee22 = t410;
    *(uint8_t*)0x7fff001fee21 = t411;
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
    *(uint8_t*)0x7fff001fef2f = t412;
    *(uint8_t*)0x7fff001fef2e = t413;
    *(uint8_t*)0x7fff001fef2d = t414;
    *(uint8_t*)0x7fff001fef2c = t415;
    *(uint8_t*)0x7fff001fef2b = t416;
    *(uint8_t*)0x7fff001fef2a = t417;
    *(uint8_t*)0x7fff001fef29 = t418;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t419;
    *(uint8_t*)0x7fff001fef3e = t420;
    *(uint8_t*)0x7fff001fef3d = t421;
    *(uint8_t*)0x7fff001fef3c = t422;
    *(uint8_t*)0x7fff001fef3b = t423;
    *(uint8_t*)0x7fff001fef3a = t424;
    *(uint8_t*)0x7fff001fef39 = t425;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t426;
    *(uint8_t*)0x7fff001fef46 = t427;
    *(uint8_t*)0x7fff001fef45 = t428;
    *(uint8_t*)0x7fff001fef44 = t429;
    *(uint8_t*)0x7fff001fef43 = t430;
    *(uint8_t*)0x7fff001fef42 = t431;
    *(uint8_t*)0x7fff001fef41 = t432;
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
    *(uint8_t*)0x7fff001fef67 = t433;
    *(uint8_t*)0x7fff001fef66 = t434;
    *(uint8_t*)0x7fff001fef65 = t435;
    *(uint8_t*)0x7fff001fef64 = t436;
    *(uint8_t*)0x7fff001fef63 = t437;
    *(uint8_t*)0x7fff001fef62 = t438;
    *(uint8_t*)0x7fff001fef61 = t439;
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
    *(uint8_t*)0x7fff001fef97 = t440;
    *(uint8_t*)0x7fff001fef96 = t441;
    *(uint8_t*)0x7fff001fef95 = t442;
    *(uint8_t*)0x7fff001fef94 = t443;
    *(uint8_t*)0x7fff001fef93 = t444;
    *(uint8_t*)0x7fff001fef92 = t445;
    *(uint8_t*)0x7fff001fef91 = t446;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t447;
    *(uint8_t*)0x7fff001fef9e = t448;
    *(uint8_t*)0x7fff001fef9d = t449;
    *(uint8_t*)0x7fff001fef9c = t450;
    *(uint8_t*)0x7fff001fef9b = t451;
    *(uint8_t*)0x7fff001fef9a = t452;
    *(uint8_t*)0x7fff001fef99 = t453;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t454;
    *(uint8_t*)0x7fff001fefb6 = t455;
    *(uint8_t*)0x7fff001fefb5 = t456;
    *(uint8_t*)0x7fff001fefb4 = t457;
    *(uint8_t*)0x7fff001fefb3 = t458;
    *(uint8_t*)0x7fff001fefb2 = t459;
    *(uint8_t*)0x7fff001fefb1 = t460;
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

    // 0x140412f3b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14004527f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140045290: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1418e50eb: push rbp
    *(uint8_t*)0x7fff001fee37 = t433;
    *(uint8_t*)0x7fff001fee36 = t434;
    *(uint8_t*)0x7fff001fee35 = t435;
    *(uint8_t*)0x7fff001fee34 = t436;
    *(uint8_t*)0x7fff001fee33 = t437;
    *(uint8_t*)0x7fff001fee32 = t438;
    *(uint8_t*)0x7fff001fee31 = t439;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1418e5109: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t461;
    *(uint8_t*)0x7fff001fece6 = t462;
    *(uint8_t*)0x7fff001fece5 = t463;
    *(uint8_t*)0x7fff001fece4 = t464;
    *(uint8_t*)0x7fff001fece3 = t465;
    *(uint8_t*)0x7fff001fece2 = t466;
    *(uint8_t*)0x7fff001fece1 = t467;
    *(uint64_t*)0x7fff001fece0 = v2792;

    // 0x1418e5116: mov eax, r13d
    *(bytes<0>*)<sym> = t468;

    // 0x1418e5119: and eax, r9d
    *(bytes<0>*)<sym> = t469;

    // 0x1418e511e: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = t470;
    *(uint8_t*)0x7fff001fedc2 = t471;
    *(uint8_t*)0x7fff001fedc1 = t472;
    *(uint32_t*)0x7fff001fedc0 = v2816;

    // 0x1418e5121: lea eax, [r13 - 1]
    *(bytes<0>*)<sym> = t473;

    // 0x1418e5125: and eax, r9d
    *(bytes<0>*)<sym> = t474;

    // 0x1418e512f: mov ecx, esi
    *(bytes<0>*)<sym> = t475;

    // 0x1418e5131: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t476;
    *(uint8_t*)0x7fff001fed86 = t477;
    *(uint8_t*)0x7fff001fed85 = t478;
    *(uint8_t*)0x7fff001fed84 = t479;
    *(uint8_t*)0x7fff001fed83 = t480;
    *(uint8_t*)0x7fff001fed82 = t481;
    *(uint8_t*)0x7fff001fed81 = t482;
    *(uint64_t*)0x7fff001fed80 = v2846;

    // 0x1418e5138: and ecx, r9d
    *(bytes<0>*)<sym> = t483;

    // 0x1418e513d: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = t484;
    *(uint8_t*)0x7fff001fed8a = t485;
    *(uint8_t*)0x7fff001fed89 = t486;
    *(uint32_t*)0x7fff001fed88 = v2867;

    // 0x1418e5145: cmp edx, eax
    *(bytes<0>*)<sym> = t487;

    // 0x1418e514a: lea edx, [rsi + r9]
    *(bytes<0>*)<sym> = t488;

    // 0x1418e514e: add edx, ecx
    *(bytes<0>*)<sym> = t489;

    // 0x1418e5152: and esi, r9d
    *(bytes<0>*)<sym> = t490;

    // 0x1418e515f: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = t491;
    *(uint8_t*)0x7fff001fed2e = t492;
    *(uint8_t*)0x7fff001fed2d = t493;
    *(uint8_t*)0x7fff001fed2c = t494;
    *(uint8_t*)0x7fff001fed2b = t495;
    *(uint8_t*)0x7fff001fed2a = t496;
    *(uint8_t*)0x7fff001fed29 = t497;
    *(uint64_t*)0x7fff001fed28 = v2796;

    // 0x1418e516d: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t498;
    *(uint8_t*)0x7fff001fed0e = t499;
    *(uint8_t*)0x7fff001fed0d = t500;
    *(uint8_t*)0x7fff001fed0c = t501;
    *(uint8_t*)0x7fff001fed0b = t502;
    *(uint8_t*)0x7fff001fed0a = t503;
    *(uint8_t*)0x7fff001fed09 = t504;
    *(uint64_t*)0x7fff001fed08 = v2950;

    // 0x1418e5174: cmp ebx, esi
    *(bytes<0>*)<sym> = t505;

    // 0x1418e517b: movzx ecx, cl
    *(bytes<0>*)<sym> = t506;
    *(bytes<0>*)<sym> = t507;

    // 0x1418e517e: add ecx, edi
    *(bytes<0>*)<sym> = t508;

    // 0x1418e5180: dec ecx
    *(bytes<0>*)<sym> = t509;

    // 0x1418e5196: mov qword ptr [rbp - 0x1b8], r12
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x7f;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x1f;
    *(uint8_t*)0x7fff001fec79 = 0xee;
    *(uint64_t*)0x7fff001fec78 = v2673;

    // 0x1418e51a5: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0xf8;
    *(uint8_t*)0x7fff001fedf6 = 0xeb;
    *(uint8_t*)0x7fff001fedf5 = 0xe0;
    *(uint8_t*)0x7fff001fedf4 = 0xb0;
    *(uint8_t*)0x7fff001fedf3 = 0xef;
    *(uint8_t*)0x7fff001fedf2 = 0x83;
    *(uint8_t*)0x7fff001fedf1 = 0x25;
    *(uint64_t*)0x7fff001fedf0 = v3042;

    // 0x1418e51b5: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x94a98b3eca22bd66;

    // 0x1418e51bb: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3072;

    // 0x1418e51d1: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x68;
    *(uint8_t*)0x7fff001fed4e = 0xb4;
    *(uint8_t*)0x7fff001fed4d = 0x1e;
    *(uint8_t*)0x7fff001fed4c = 0x9b;
    *(uint8_t*)0x7fff001fed4b = 0xf7;
    *(uint8_t*)0x7fff001fed4a = 0xda;
    *(uint8_t*)0x7fff001fed49 = 0xf1;
    *(uint64_t*)0x7fff001fed48 = v3099;

    // 0x1418e51dd: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t510;
    *(uint8_t*)0x7fff001fecde = t511;
    *(uint8_t*)0x7fff001fecdd = t512;
    *(uint8_t*)0x7fff001fecdc = t513;
    *(uint8_t*)0x7fff001fecdb = t514;
    *(uint8_t*)0x7fff001fecda = t515;
    *(uint8_t*)0x7fff001fecd9 = t516;
    *(uint64_t*)0x7fff001fecd8 = v3112;

    // 0x1418e51e9: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3125;

    // 0x1418e51f5: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t517;
    *(uint8_t*)0x7fff001fed6e = t518;
    *(uint8_t*)0x7fff001fed6d = t519;
    *(uint8_t*)0x7fff001fed6c = t520;
    *(uint8_t*)0x7fff001fed6b = t521;
    *(uint8_t*)0x7fff001fed6a = t522;
    *(uint8_t*)0x7fff001fed69 = t523;
    *(uint64_t*)0x7fff001fed68 = v3138;

    // 0x1418e5204: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3151;

    // 0x1418e5210: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v3164;

    // 0x1418e521f: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = t524;
    *(uint8_t*)0x7fff001fecbe = t525;
    *(uint8_t*)0x7fff001fecbd = t526;
    *(uint8_t*)0x7fff001fecbc = t527;
    *(uint8_t*)0x7fff001fecbb = t528;
    *(uint8_t*)0x7fff001fecba = t529;
    *(uint8_t*)0x7fff001fecb9 = t530;
    *(uint64_t*)0x7fff001fecb8 = v3177;

    // 0x1418e522e: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3190;

    // 0x1418e523a: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = t531;
    *(uint8_t*)0x7fff001fec76 = t532;
    *(uint8_t*)0x7fff001fec75 = t533;
    *(uint8_t*)0x7fff001fec74 = t534;
    *(uint8_t*)0x7fff001fec73 = t535;
    *(uint8_t*)0x7fff001fec72 = t536;
    *(uint8_t*)0x7fff001fec71 = t537;
    *(uint64_t*)0x7fff001fec70 = v3203;

    // 0x1418e5251: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3218;

    // 0x1418e5260: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t538;
    *(uint8_t*)0x7fff001fecd6 = t539;
    *(uint8_t*)0x7fff001fecd5 = t540;
    *(uint8_t*)0x7fff001fecd4 = t541;
    *(uint8_t*)0x7fff001fecd3 = t542;
    *(uint8_t*)0x7fff001fecd2 = t543;
    *(uint8_t*)0x7fff001fecd1 = t544;
    *(uint64_t*)0x7fff001fecd0 = v3231;

    // 0x1418e526f: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t545;
    *(uint8_t*)0x7fff001fed16 = t546;
    *(uint8_t*)0x7fff001fed15 = t547;
    *(uint8_t*)0x7fff001fed14 = t548;
    *(uint8_t*)0x7fff001fed13 = t549;
    *(uint8_t*)0x7fff001fed12 = t550;
    *(uint8_t*)0x7fff001fed11 = t551;
    *(uint64_t*)0x7fff001fed10 = v3244;

    // 0x1418e527e: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3257;

    // 0x1418e528d: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3270;

    // 0x1418e529c: mov qword ptr [rbp - 0x1b0], r14
    *(uint8_t*)0x7fff001fec87 = t552;
    *(uint8_t*)0x7fff001fec86 = t553;
    *(uint8_t*)0x7fff001fec85 = t554;
    *(uint8_t*)0x7fff001fec84 = t555;
    *(uint8_t*)0x7fff001fec83 = t556;
    *(uint8_t*)0x7fff001fec82 = t557;
    *(uint8_t*)0x7fff001fec81 = t558;
    *(uint64_t*)0x7fff001fec80 = v3283;

    // 0x1418e5329: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3433;

    // 0x1418e535f: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3415;

    // 0x1418e5370: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1418e53b8: mov dword ptr [rbp - 0x64], eax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x1418e53d1: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t559;
    *(uint8_t*)0x7fff001fecce = t560;
    *(uint8_t*)0x7fff001feccd = t561;
    *(uint8_t*)0x7fff001feccc = t562;
    *(uint8_t*)0x7fff001feccb = t563;
    *(uint8_t*)0x7fff001fecca = t564;
    *(uint8_t*)0x7fff001fecc9 = t565;
    *(uint64_t*)0x7fff001fecc8 = v3636;

    // 0x1418e53d8: movzx ecx, cl
    *(bytes<0>*)<sym> = t566;
    *(bytes<0>*)<sym> = t567;

    // 0x1418e5450: mov qword ptr [rbp - 0x190], r15
    *(uint8_t*)0x7fff001feca7 = t568;
    *(uint8_t*)0x7fff001feca6 = t569;
    *(uint8_t*)0x7fff001feca5 = t570;
    *(uint8_t*)0x7fff001feca4 = t571;
    *(uint8_t*)0x7fff001feca3 = t572;
    *(uint8_t*)0x7fff001feca2 = t573;
    *(uint8_t*)0x7fff001feca1 = t574;
    *(uint64_t*)0x7fff001feca0 = v3659;

    // 0x1418e54d6: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = t575;
    *(uint8_t*)0x7fff001fec8e = t576;
    *(uint8_t*)0x7fff001fec8d = t577;
    *(uint8_t*)0x7fff001fec8c = t578;
    *(uint8_t*)0x7fff001fec8b = t579;
    *(uint8_t*)0x7fff001fec8a = t580;
    *(uint8_t*)0x7fff001fec89 = t581;
    *(uint64_t*)0x7fff001fec88 = v3929;

    // 0x1418e54e7: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3958;

    // 0x1418e54ee: mov ecx, r8d
    *(bytes<0>*)<sym> = t582;

    // 0x1418e54f4: add edi, r8d
    *(bytes<0>*)<sym> = t583;

    // 0x1418e54ff: cmp r8b, bl
    *(bytes<0>*)<sym> = t584;

    // 0x1418e5509: cmp bl, dil
    *(bytes<0>*)<sym> = t585;

    // 0x1418e5515: movzx ecx, cl
    *(bytes<0>*)<sym> = t586;
    *(bytes<0>*)<sym> = t587;

    // 0x1418e5589: cmp rdi, rcx
    *(bytes<0>*)<sym> = t588;

    // 0x1418e5593: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4190;

    // 0x1418e55a7: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t589;
    *(uint8_t*)0x7fff001feda6 = t590;
    *(uint8_t*)0x7fff001feda5 = t591;
    *(uint8_t*)0x7fff001feda4 = t592;
    *(uint8_t*)0x7fff001feda3 = t593;
    *(uint8_t*)0x7fff001feda2 = t594;
    *(uint8_t*)0x7fff001feda1 = t595;
    *(uint64_t*)0x7fff001feda0 = v4111;

    // 0x1418e55d3: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t596;
    *(uint8_t*)0x7fff001fedbe = t597;
    *(uint8_t*)0x7fff001fedbd = t598;
    *(uint8_t*)0x7fff001fedbc = t599;
    *(uint8_t*)0x7fff001fedbb = t600;
    *(uint8_t*)0x7fff001fedba = t601;
    *(uint8_t*)0x7fff001fedb9 = t602;
    *(uint64_t*)0x7fff001fedb8 = v4171;

    // 0x1418e55e1: cmp r9, rcx
    *(bytes<0>*)<sym> = t603;

    // 0x1418e55e7: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t604;
    *(uint8_t*)0x7fff001fee2d = t604;

    // 0x1418e5616: mov ecx, ebx
    *(bytes<0>*)<sym> = t605;

    // 0x1418e5628: cmp r9, rdi
    *(bytes<0>*)<sym> = t606;

    // 0x1418e5634: mov dword ptr [rbp - 0xd0], edi
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = t607;
    *(uint32_t*)0x7fff001fed60 = t608;

    // 0x1418e563a: movzx ecx, cl
    *(bytes<0>*)<sym> = t609;
    *(bytes<0>*)<sym> = t610;

    // 0x1418e563d: and ecx, edi
    *(bytes<0>*)<sym> = t611;

    // 0x1418e563f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t612;
    *(uint8_t*)0x7fff001fedee = t613;
    *(uint8_t*)0x7fff001feded = t614;
    *(uint8_t*)0x7fff001fedec = t615;
    *(uint8_t*)0x7fff001fedeb = t616;
    *(uint8_t*)0x7fff001fedea = t617;
    *(uint8_t*)0x7fff001fede9 = t618;
    *(uint64_t*)0x7fff001fede8 = v4397;

    // 0x1418e5685: cmp esi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418e56a0: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418e577b: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v4636;

    // 0x1418e57cc: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418e57fe: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v4946;

    // 0x1418e5812: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4969;

    // 0x1418e582a: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v5005;

    // 0x1418e589d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t619;
    *(uint8_t*)0x7fff001fee06 = t620;
    *(uint8_t*)0x7fff001fee05 = t621;
    *(uint8_t*)0x7fff001fee04 = t622;
    *(uint8_t*)0x7fff001fee03 = t623;
    *(uint8_t*)0x7fff001fee02 = t624;
    *(uint8_t*)0x7fff001fee01 = t625;
    *(uint64_t*)0x7fff001fee00 = v5146;

    // 0x1418e58b6: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v5174;

    // 0x1418e58d2: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v5211;

    // 0x1418e58df: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5229;

    // 0x1418e5924: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5311;

    // 0x1418e5931: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5329;

    // 0x1418e5945: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v3296;

    // 0x1418e597c: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418e5982: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5444;

    // 0x1418e598c: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5457;

    // 0x1418e5a06: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5606;

    // 0x1418e5a1d: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5474;

    // 0x1418e5a58: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5706;

    // 0x1418e5aa5: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418e5aab: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5817;

    // 0x1418e5b3b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5991;

    // 0x1418e5b4f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x22dcf7f76452263;

    // 0x1418e5b64: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6039;

    // 0x1418e5b9b: mov qword ptr [rcx + rdx], r15
    *(uint8_t*)0x7fff001fed3f = 0x3e;
    *(uint8_t*)0x7fff001fed3e = 0xa0;
    *(uint8_t*)0x7fff001fed3d = 0x97;
    *(uint8_t*)0x7fff001fed3c = 0xab;
    *(uint8_t*)0x7fff001fed3b = 0xbd;
    *(uint8_t*)0x7fff001fed3a = 0x32;
    *(uint8_t*)0x7fff001fed39 = 0x98;
    *(uint64_t*)0x7fff001fed38 = v6096;

    // 0x1418e5bb3: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x8bfd7089589cfb1d;

    // 0x1418e5bba: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1418e5bfd: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xa26ce8e4a55d4f58;

    // 0x1418e5c0a: mov dword ptr [rbp - 0xcc], r8d
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x1418e5c1d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6242;

    // 0x1418e5c31: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6233;

    // 0x1418e5c7a: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t626;
    *(uint8_t*)0x7fff001fee16 = t627;
    *(uint8_t*)0x7fff001fee15 = t628;
    *(uint8_t*)0x7fff001fee14 = t629;
    *(uint8_t*)0x7fff001fee13 = t630;
    *(uint8_t*)0x7fff001fee12 = t631;
    *(uint8_t*)0x7fff001fee11 = t632;
    *(uint64_t*)0x7fff001fee10 = v6361;

    // 0x1418e5d5a: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6536;

    // 0x1418e5d67: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6620;

    // 0x1418e5d6e: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x40;
    *(uint8_t*)0x7fff001fed76 = 0x87;
    *(uint8_t*)0x7fff001fed75 = 0xf6;
    *(uint8_t*)0x7fff001fed74 = 0xd1;
    *(uint8_t*)0x7fff001fed73 = 0x7c;
    *(uint8_t*)0x7fff001fed72 = 0x47;
    *(uint8_t*)0x7fff001fed71 = 0xd5;
    *(uint64_t*)0x7fff001fed70 = v6640;

    // 0x1418e5dbc: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x1f;
    *(uint8_t*)0x7fff001fed9e = 0xa7;
    *(uint8_t*)0x7fff001fed9d = 0x4;
    *(uint8_t*)0x7fff001fed9c = 0xf4;
    *(uint8_t*)0x7fff001fed9b = 0x7a;
    *(uint8_t*)0x7fff001fed9a = 0xc5;
    *(uint8_t*)0x7fff001fed99 = 0xad;
    *(uint64_t*)0x7fff001fed98 = v6734;

    // 0x1418e5df9: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0xb;
    *(uint8_t*)0x7fff001fed96 = 0x92;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0xe8;
    *(uint8_t*)0x7fff001fed92 = 0xce;
    *(uint8_t*)0x7fff001fed91 = 0x92;
    *(uint64_t*)0x7fff001fed90 = v6813;

    // 0x1418e5e69: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t633;
    *(uint8_t*)0x7fff001feda6 = t634;
    *(uint8_t*)0x7fff001feda5 = t635;
    *(uint8_t*)0x7fff001feda4 = t636;
    *(uint8_t*)0x7fff001feda3 = t637;
    *(uint8_t*)0x7fff001feda2 = t638;
    *(uint8_t*)0x7fff001feda1 = t639;
    *(uint64_t*)0x7fff001feda0 = v6948;

    // 0x1418e5f66: mov qword ptr [rcx + r10], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xfb;
    *(uint64_t*)0x7fff001ff008 = v6438;

    // 0x1418e5f7e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa2866bda7804a4fc;

    // 0x1418e5f8c: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7276;

    // 0x1418e5f96: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t640;
    *(uint8_t*)0x7fff001fedee = t641;
    *(uint8_t*)0x7fff001feded = t642;
    *(uint8_t*)0x7fff001fedec = t643;
    *(uint8_t*)0x7fff001fedeb = t616;
    *(uint8_t*)0x7fff001fedea = t617;
    *(uint8_t*)0x7fff001fede9 = t618;
    *(uint64_t*)0x7fff001fede8 = v7296;

    // 0x1418e60a9: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7617;

    // 0x1418e60e9: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7705;

    // 0x1418e6114: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t644;
    *(uint8_t*)0x7fff001fedb6 = t645;
    *(uint8_t*)0x7fff001fedb5 = t646;
    *(uint8_t*)0x7fff001fedb4 = t647;
    *(uint8_t*)0x7fff001fedb3 = t648;
    *(uint8_t*)0x7fff001fedb2 = t649;
    *(uint8_t*)0x7fff001fedb1 = t650;
    *(uint64_t*)0x7fff001fedb0 = v7779;

    // 0x1418e611f: lea eax, [r13 + 1]
    *(bytes<0>*)<sym> = t651;

    // 0x1418e6128: and eax, esi
    *(bytes<0>*)<sym> = t652;

    // 0x1418e612a: cmp eax, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t653;

    // 0x1418e6134: adc edx, 0
    *(bytes<0>*)<sym> = t654;

    // 0x1418e6140: and ecx, esi
    *(bytes<0>*)<sym> = t655;

    // 0x1418e6142: cmp ecx, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t656;

    // 0x1418e6153: movzx ecx, cx
    *(bytes<0>*)<sym> = t657;
    *(bytes<0>*)<sym> = t658;

    // 0x1418e6178: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t659;
    *(uint8_t*)0x7fff001fed86 = t660;
    *(uint8_t*)0x7fff001fed85 = t661;
    *(uint8_t*)0x7fff001fed84 = t662;
    *(uint8_t*)0x7fff001fed83 = t663;
    *(uint8_t*)0x7fff001fed82 = t664;
    *(uint8_t*)0x7fff001fed81 = t665;
    *(uint64_t*)0x7fff001fed80 = v7903;

    // 0x1418e6194: mov eax, r15d
    *(bytes<0>*)<sym> = t666;

    // 0x1418e6197: and eax, 0x2896f40
    *(bytes<0>*)<sym> = t667;

    // 0x1418e619c: add eax, eax
    *(bytes<0>*)<sym> = t668;

    // 0x1418e61a3: lea ebx, [r15 + rdx]
    *(bytes<0>*)<sym> = t669;

    // 0x1418e61ac: and ebx, ecx
    *(bytes<0>*)<sym> = t670;

    // 0x1418e61ae: neg eax
    *(bytes<0>*)<sym> = t671;

    // 0x1418e61b0: lea r12d, [r15 + rax]
    *(bytes<0>*)<sym> = t672;

    // 0x1418e61b4: add r12d, 0x6896f40
    *(bytes<0>*)<sym> = t673;

    // 0x1418e61bb: and r12d, ecx
    *(bytes<0>*)<sym> = t674;

    // 0x1418e61d2: and eax, 0x2bb3b0f
    *(bytes<0>*)<sym> = t675;

    // 0x1418e61d9: cmp ebx, edx
    *(bytes<0>*)<sym> = t676;

    // 0x1418e61e1: cmp r12d, ebx
    *(bytes<0>*)<sym> = t677;

    // 0x1418e61e8: add ecx, edi
    *(bytes<0>*)<sym> = t678;

    // 0x1418e61f0: lea edx, [rcx + r9]
    *(bytes<0>*)<sym> = t679;

    // 0x1418e61f6: and ebx, r14d
    *(bytes<0>*)<sym> = t680;

    // 0x1418e61f9: sub edx, eax
    *(bytes<0>*)<sym> = t681;

    // 0x1418e61fb: sub edx, esi
    *(bytes<0>*)<sym> = t682;

    // 0x1418e61fd: and r14d, edx
    *(bytes<0>*)<sym> = t683;

    // 0x1418e6212: and r15d, 0x178
    *(bytes<0>*)<sym> = t684;

    // 0x1418e621c: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t685;

    // 0x1418e6226: and r10d, edi
    *(bytes<0>*)<sym> = t686;

    // 0x1418e622b: cmp ebx, r9d
    *(bytes<0>*)<sym> = t687;

    // 0x1418e6231: or ecx, r10d
    *(bytes<0>*)<sym> = t688;

    // 0x1418e6236: cmp r14d, ebx
    *(bytes<0>*)<sym> = t689;

    // 0x1418e623d: add eax, esi
    *(bytes<0>*)<sym> = t690;

    // 0x1418e623f: neg eax
    *(bytes<0>*)<sym> = t691;

    // 0x1418e6243: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = t692;

    // 0x1418e624b: and ebx, esi
    *(bytes<0>*)<sym> = t693;

    // 0x1418e624d: or ebx, edi
    *(bytes<0>*)<sym> = t694;

    // 0x1418e624f: or ebx, r15d
    *(bytes<0>*)<sym> = t695;

    // 0x1418e6252: add ecx, edx
    *(bytes<0>*)<sym> = t696;

    // 0x1418e6254: sub ecx, ebx
    *(bytes<0>*)<sym> = t697;

    // 0x1418e6256: add ecx, 0x2bc
    *(bytes<0>*)<sym> = t698;

    // 0x1418e626e: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t699;
    *(uint8_t*)0x7fff001fee16 = t700;
    *(uint8_t*)0x7fff001fee15 = t701;
    *(uint8_t*)0x7fff001fee14 = t702;
    *(uint8_t*)0x7fff001fee13 = t703;
    *(uint8_t*)0x7fff001fee12 = t704;
    *(uint8_t*)0x7fff001fee11 = t705;
    *(uint64_t*)0x7fff001fee10 = v8321;

    // 0x1418e6280: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t706;
    *(uint8_t*)0x7fff001fed8e = t707;
    *(uint8_t*)0x7fff001fed8d = t708;
    *(uint8_t*)0x7fff001fed8c = t709;
    *(uint8_t*)0x7fff001fed8b = t710;
    *(uint8_t*)0x7fff001fed8a = t711;
    *(uint8_t*)0x7fff001fed89 = t712;
    *(uint64_t*)0x7fff001fed88 = v8354;

    // 0x1418e632d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t713;
    *(uint8_t*)0x7fff001fedc6 = t714;
    *(uint8_t*)0x7fff001fedc5 = t715;
    *(uint8_t*)0x7fff001fedc4 = t716;
    *(uint8_t*)0x7fff001fedc3 = t616;
    *(uint8_t*)0x7fff001fedc2 = t617;
    *(uint8_t*)0x7fff001fedc1 = t618;
    *(uint64_t*)0x7fff001fedc0 = v8578;

    // 0x1418e635e: cmp r12, rsi
    *(bytes<0>*)<sym> = v8441;

    // 0x1418e6364: cmp rdi, rsi
    *(bytes<0>*)<sym> = v8609;

    // 0x1418e637d: cmp r11, r15
    *(bytes<0>*)<sym> = v8625;

    // 0x1418e6385: cmp r11, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418e63e4: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t717;
    *(uint8_t*)0x7fff001fee16 = t718;
    *(uint8_t*)0x7fff001fee15 = t719;
    *(uint8_t*)0x7fff001fee14 = t720;
    *(uint8_t*)0x7fff001fee13 = t721;
    *(uint8_t*)0x7fff001fee12 = t722;
    *(uint8_t*)0x7fff001fee11 = t723;
    *(uint64_t*)0x7fff001fee10 = v8892;

    // 0x1418e6552: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t724;
    *(uint8_t*)0x7fff001fed6e = t725;
    *(uint8_t*)0x7fff001fed6d = t726;
    *(uint8_t*)0x7fff001fed6c = t727;
    *(uint8_t*)0x7fff001fed6b = t728;
    *(uint8_t*)0x7fff001fed6a = t729;
    *(uint8_t*)0x7fff001fed69 = t730;
    *(uint64_t*)0x7fff001fed68 = v9381;

    // 0x1418e6559: and ecx, 0xffffff00
    *(bytes<0>*)<sym> = t731;

    // 0x1418e65ad: or ecx, esi
    *(bytes<0>*)<sym> = t732;

    // 0x1418e660f: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t733;
    *(uint8_t*)0x7fff001fedd6 = t734;
    *(uint8_t*)0x7fff001fedd5 = t735;
    *(uint8_t*)0x7fff001fedd4 = t736;
    *(uint8_t*)0x7fff001fedd3 = t737;
    *(uint8_t*)0x7fff001fedd2 = t738;
    *(uint8_t*)0x7fff001fedd1 = t739;
    *(uint64_t*)0x7fff001fedd0 = v9617;

    // 0x1418e678c: mov eax, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t608;

    // 0x1418e6795: movzx eax, al
    *(bytes<0>*)<sym> = t740;
    *(bytes<0>*)<sym> = t741;

    // 0x1418e679f: and r8d, eax
    *(bytes<0>*)<sym> = t742;

    // 0x1418e6807: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10223;

    // 0x1418e6a5c: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t743;
    *(uint8_t*)0x7fff001fee46 = t744;
    *(uint8_t*)0x7fff001fee45 = t745;
    *(uint8_t*)0x7fff001fee44 = t746;
    *(uint8_t*)0x7fff001fee43 = t747;
    *(uint8_t*)0x7fff001fee42 = t748;
    *(uint8_t*)0x7fff001fee41 = t749;
    *(uint64_t*)0x7fff001fee40 = v10922;

    // 0x1418e6a64: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t750;
    *(uint8_t*)0x7fff001fee4e = t751;
    *(uint8_t*)0x7fff001fee4d = t752;
    *(uint8_t*)0x7fff001fee4c = t753;
    *(uint8_t*)0x7fff001fee4b = t754;
    *(uint8_t*)0x7fff001fee4a = t755;
    *(uint8_t*)0x7fff001fee49 = t756;
    *(uint64_t*)0x7fff001fee48 = v10935;

    // 0x1418e6a69: mov qword ptr [r12 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t757;
    *(uint8_t*)0x7fff001fee76 = t758;
    *(uint8_t*)0x7fff001fee75 = t759;
    *(uint8_t*)0x7fff001fee74 = t760;
    *(uint8_t*)0x7fff001fee73 = t761;
    *(uint8_t*)0x7fff001fee72 = t762;
    *(uint8_t*)0x7fff001fee71 = t763;
    *(uint64_t*)0x7fff001fee70 = v9232;

    // 0x1418e6a75: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t764;
    *(uint8_t*)0x7fff001feece = t765;
    *(uint8_t*)0x7fff001feecd = t766;
    *(uint8_t*)0x7fff001feecc = t767;
    *(uint8_t*)0x7fff001feecb = t768;
    *(uint8_t*)0x7fff001feeca = t769;
    *(uint8_t*)0x7fff001feec9 = t770;
    *(uint64_t*)0x7fff001feec8 = v10959;

    // 0x1418e6a81: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t771;
    *(uint8_t*)0x7fff001fef2e = t772;
    *(uint8_t*)0x7fff001fef2d = t773;
    *(uint8_t*)0x7fff001fef2c = t774;
    *(uint8_t*)0x7fff001fef2b = t775;
    *(uint8_t*)0x7fff001fef2a = t776;
    *(uint8_t*)0x7fff001fef29 = t777;
    *(uint64_t*)0x7fff001fef28 = v10972;

    // 0x1418e6a89: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0xa5;
    *(uint8_t*)0x7fff001fef36 = 0x9a;
    *(uint8_t*)0x7fff001fef35 = 0x76;
    *(uint8_t*)0x7fff001fef34 = 0x79;
    *(uint8_t*)0x7fff001fef33 = 0x70;
    *(uint8_t*)0x7fff001fef32 = 0x42;
    *(uint8_t*)0x7fff001fef31 = 0x8;
    *(uint64_t*)0x7fff001fef30 = v9850;

    // 0x1418e6a91: mov qword ptr [r12 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = t778;
    *(uint8_t*)0x7fff001fef6e = t779;
    *(uint8_t*)0x7fff001fef6d = t780;
    *(uint8_t*)0x7fff001fef6c = t781;
    *(uint8_t*)0x7fff001fef6b = t782;
    *(uint8_t*)0x7fff001fef6a = t783;
    *(uint8_t*)0x7fff001fef69 = t784;
    *(uint64_t*)0x7fff001fef68 = v10022;

    // 0x1418e6a99: mov qword ptr [r12 + 0x168], r15
    *(uint64_t*)0x7fff001fefa8 = v10255;

    // 0x1418e6aa5: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v11018;

    // 0x1418e6b14: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t785;
    *(uint8_t*)0x7fff001fefb6 = t786;
    *(uint8_t*)0x7fff001fefb5 = t787;
    *(uint8_t*)0x7fff001fefb4 = t788;
    *(uint8_t*)0x7fff001fefb3 = t789;
    *(uint8_t*)0x7fff001fefb2 = t790;
    *(uint8_t*)0x7fff001fefb1 = t791;
    *(uint64_t*)0x7fff001fefb0 = v11137;

    // 0x1418e6ba8: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t792;
    *(uint8_t*)0x7fff001fefde = t793;
    *(uint8_t*)0x7fff001fefdd = t794;
    *(uint8_t*)0x7fff001fefdc = t795;
    *(uint8_t*)0x7fff001fefdb = t796;
    *(uint8_t*)0x7fff001fefda = t797;
    *(uint8_t*)0x7fff001fefd9 = t798;
    *(uint64_t*)0x7fff001fefd8 = v11280;

    // 0x1403f791b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x79;
    *(uint64_t*)0x7fff001fee38 = 0x1403f7920;

    // 0x1403f7928: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x79;
    *(uint64_t*)0x7fff001feff8 = 0x1403f792c;

    // 0x14008fbe6: push r14
    *(uint8_t*)0x7fff001feff7 = t799;
    *(uint8_t*)0x7fff001feff6 = t800;
    *(uint8_t*)0x7fff001feff5 = t801;
    *(uint8_t*)0x7fff001feff4 = t802;
    *(uint8_t*)0x7fff001feff3 = t803;
    *(uint8_t*)0x7fff001feff2 = t804;
    *(uint8_t*)0x7fff001feff1 = t805;
    *(uint64_t*)0x7fff001feff0 = v11511;

    // 0x14008fbe8: push rsi
    *(uint8_t*)0x7fff001fefef = t806;
    *(uint8_t*)0x7fff001fefee = t807;
    *(uint8_t*)0x7fff001fefed = t808;
    *(uint8_t*)0x7fff001fefec = t809;
    *(uint8_t*)0x7fff001fefeb = t810;
    *(uint8_t*)0x7fff001fefea = t811;
    *(uint8_t*)0x7fff001fefe9 = t812;
    *(uint64_t*)0x7fff001fefe8 = v11519;

    // 0x14008fbe9: push rdi
    *(uint8_t*)0x7fff001fefe7 = t813;
    *(uint8_t*)0x7fff001fefe6 = t814;
    *(uint8_t*)0x7fff001fefe5 = t815;
    *(uint8_t*)0x7fff001fefe4 = t816;
    *(uint8_t*)0x7fff001fefe3 = t817;
    *(uint8_t*)0x7fff001fefe2 = t818;
    *(uint8_t*)0x7fff001fefe1 = t819;
    *(uint64_t*)0x7fff001fefe0 = v11551;

    // 0x14008fbea: push rbx
    *(uint8_t*)0x7fff001fefdf = t820;
    *(uint8_t*)0x7fff001fefde = t821;
    *(uint8_t*)0x7fff001fefdd = t822;
    *(uint8_t*)0x7fff001fefdc = t823;
    *(uint8_t*)0x7fff001fefdb = t824;
    *(uint8_t*)0x7fff001fefda = t825;
    *(uint8_t*)0x7fff001fefd9 = t826;
    *(uint64_t*)0x7fff001fefd8 = v11549;

    // 0x14008fc2b: mov qword ptr [rsi], rax
    *(uint8_t*)0x7 = t827;
    *(uint8_t*)0x6 = t828;
    *(uint8_t*)0x5 = t829;
    *(uint8_t*)0x4 = t830;
    *(uint8_t*)0x3 = t831;
    *(uint8_t*)0x2 = t832;
    *(uint8_t*)0x1 = t833;
    *(uint64_t*)0x0 = v11635;

    // 0x14008fc66: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x8;
    *(uint8_t*)0x7fff001fefa9 = 0xfc;
    *(uint64_t*)0x7fff001fefa8 = 0x14008fc68;

    // 0xcb64bde28f64b53: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t834;
    *(uint8_t*)0xcb64bde28f64b53 = t834;

    // 0xcb64bde28f64b55: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t835;
    *(uint8_t*)0xcb64bde28f64b53 = t835;

    // 0xcb64bde28f64b57: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t836;
    *(uint8_t*)0xcb64bde28f64b53 = t836;

    // 0xcb64bde28f64b59: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t837;
    *(uint8_t*)0xcb64bde28f64b53 = t837;

    // 0xcb64bde28f64b5b: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t838;
    *(uint8_t*)0xcb64bde28f64b53 = t838;

    // 0xcb64bde28f64b5d: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t839;
    *(uint8_t*)0xcb64bde28f64b53 = t839;

    // 0xcb64bde28f64b5f: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t840;
    *(uint8_t*)0xcb64bde28f64b53 = t840;

    // 0xcb64bde28f64b61: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t841;
    *(uint8_t*)0xcb64bde28f64b53 = t841;

    // 0xcb64bde28f64b63: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t842;
    *(uint8_t*)0xcb64bde28f64b53 = t842;

    // 0xcb64bde28f64b65: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t843;
    *(uint8_t*)0xcb64bde28f64b53 = t843;

    // 0xcb64bde28f64b67: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t844;
    *(uint8_t*)0xcb64bde28f64b53 = t844;

    // 0xcb64bde28f64b69: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t845;
    *(uint8_t*)0xcb64bde28f64b53 = t845;

    // 0xcb64bde28f64b6b: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t846;
    *(uint8_t*)0xcb64bde28f64b53 = t846;

    // 0xcb64bde28f64b6d: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t847;
    *(uint8_t*)0xcb64bde28f64b53 = t847;

    // 0xcb64bde28f64b6f: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t848;
    *(uint8_t*)0xcb64bde28f64b53 = t848;

    // 0xcb64bde28f64b71: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t849;
    *(uint8_t*)0xcb64bde28f64b53 = t849;

    // 0xcb64bde28f64b73: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t850;
    *(uint8_t*)0xcb64bde28f64b53 = t850;

    // 0xcb64bde28f64b75: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t851;
    *(uint8_t*)0xcb64bde28f64b53 = t851;

    // 0xcb64bde28f64b77: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t852;
    *(uint8_t*)0xcb64bde28f64b53 = t852;

    // 0xcb64bde28f64b79: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t853;
    *(uint8_t*)0xcb64bde28f64b53 = t853;

    // 0xcb64bde28f64b7b: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t854;
    *(uint8_t*)0xcb64bde28f64b53 = t854;

    // 0xcb64bde28f64b7d: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t855;
    *(uint8_t*)0xcb64bde28f64b53 = t855;

    // 0xcb64bde28f64b7f: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t856;
    *(uint8_t*)0xcb64bde28f64b53 = t856;

    // 0xcb64bde28f64b81: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t857;
    *(uint8_t*)0xcb64bde28f64b53 = t857;

    // 0xcb64bde28f64b83: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t858;
    *(uint8_t*)0xcb64bde28f64b53 = t858;

    // 0xcb64bde28f64b85: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t859;
    *(uint8_t*)0xcb64bde28f64b53 = t859;

    // 0xcb64bde28f64b87: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t860;
    *(uint8_t*)0xcb64bde28f64b53 = t860;

    // 0xcb64bde28f64b89: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t861;
    *(uint8_t*)0xcb64bde28f64b53 = t861;

    // 0xcb64bde28f64b8b: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t862;
    *(uint8_t*)0xcb64bde28f64b53 = t862;

    // 0xcb64bde28f64b8d: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t863;
    *(uint8_t*)0xcb64bde28f64b53 = t863;

    // 0xcb64bde28f64b8f: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t864;
    *(uint8_t*)0xcb64bde28f64b53 = t864;

    // 0xcb64bde28f64b91: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t865;
    *(uint8_t*)0xcb64bde28f64b53 = t865;

    // 0xcb64bde28f64b93: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t866;
    *(uint8_t*)0xcb64bde28f64b53 = t866;

    // 0xcb64bde28f64b95: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t867;
    *(uint8_t*)0xcb64bde28f64b53 = t867;

    // 0xcb64bde28f64b97: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t868;
    *(uint8_t*)0xcb64bde28f64b53 = t868;

    // 0xcb64bde28f64b99: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t869;
    *(uint8_t*)0xcb64bde28f64b53 = t869;

    // 0xcb64bde28f64b9b: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t870;
    *(uint8_t*)0xcb64bde28f64b53 = t870;

    // 0xcb64bde28f64b9d: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t871;
    *(uint8_t*)0xcb64bde28f64b53 = t871;

    // 0xcb64bde28f64b9f: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t872;
    *(uint8_t*)0xcb64bde28f64b53 = t872;

    // 0xcb64bde28f64ba1: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t873;
    *(uint8_t*)0xcb64bde28f64b53 = t873;

    // 0xcb64bde28f64ba3: add byte ptr [rax], al
    *(uint8_t*)0xcb64bde28f64b53 = t874;
    *(uint8_t*)0xcb64bde28f64b53 = t874;
```
