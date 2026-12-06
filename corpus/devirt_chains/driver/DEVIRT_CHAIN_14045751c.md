# Devirtualized pseudocode — chain driver_14045751c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045751c` |
| seed | `0xa6057352fd0c7262` |
| insns_emulated | `1829` |
| expected_insns | `1698` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1661 |
| raw mem_writes | 1668 |
| stmts after lifting | 3329 |
| constant-only writes before fold | 1766 |
| constant-only writes after fold  | 1766 |
| byte-stores coalesced | 168 |
| stmts killed by DCE | 1211 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v3797 ^ v3795)
    t2 = (v3799 * v3795)
    t3 = (v3810 >> 0x3c)
    t4 = (v3836 >> 0x20)
    t5 = zext<?>(v3847)
    t6 = (v3840 >> (zext<64>(extract<7:0>(v3812)) & 0x3f))
    t7 = (v3850 ^ v3806)
    t8 = (v3866 ^ v3864)
    t9 = (v3868 * v3864)
   t10 = (v3879 >> 0x3c)
   t11 = (v3888 >> 0x20)
   t12 = zext<?>(v3899)
   t13 = (v3892 >> (zext<64>(extract<7:0>(v3881)) & 0x3f))
   t14 = (v3857 * v3795)
   t15 = (v3902 ^ v3875)
   t16 = (v3913 * v3864)
   t17 = (v3920 ^ v3909)
   t18 = (v3933 ^ v3931)
   t19 = (v3935 * v3931)
   t20 = (v3946 >> 0x3c)
   t21 = (v3955 >> 0x20)
   t22 = zext<?>(v3966)
   t23 = (v3959 >> (zext<64>(extract<7:0>(v3948)) & 0x3f))
   t24 = (v3976 ^ v3924)
   t25 = (v3969 ^ v3942)
   t26 = (v3985 * v3931)
   t27 = (v3992 ^ v3909)
   t28 = (v4003 ^ v3996)
   t29 = (v4005 | v3978)
   t30 = concat(0x0, ((v4053 == 1) ? 0x1 : 0x0))
   t31 = (v4059 ^ v4057)
   t32 = (v4061 * v4057)
   t33 = (v4072 >> 0x3c)
   t34 = (v4081 >> 0x20)
   t35 = zext<?>(v4092)
   t36 = (v4085 >> (zext<64>(extract<7:0>(v4074)) & 0x3f))
   t37 = (v4095 ^ v4068)
   t38 = (v4102 * v4057)
   t39 = concat(0x0, (0x1 & ((v4053 == 1) ? 0x1 : 0x0)))
   t40 = (v4109 ^ v3909)
   t41 = concat(0x0, ((v4135 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v4142)
   t43 = zext<?>(v4145)
   t44 = (v3774 ^ v4166)
   t45 = (v4168 * v4166)
   t46 = (v4179 >> 0x3c)
   t47 = (v4188 >> 0x20)
   t48 = zext<?>(v4199)
   t49 = (v4192 >> (zext<64>(extract<7:0>(v4181)) & 0x3f))
   t50 = (v4202 ^ v4175)
   t51 = (v4209 * v4166)
   t52 = (v4216 ^ v3909)
   t53 = (v4227 - v4046)
   t54 = (v4245 + v4237)
   t55 = (v4247 * v4153)
   t56 = (v4277 ^ v4275)
   t57 = (v4279 * v4275)
   t58 = (v4290 >> 0x3c)
   t59 = (v4320 >> 0x2a)
   t60 = zext<?>(v4331)
   t61 = (v4324 >> (zext<64>(extract<7:0>(v4292)) & 0x3f))
   t62 = (v4235 + v4259)
   t63 = (v4386 - v4378)
   t64 = (v4334 ^ v4286)
   t65 = (v4398 * v4275)
   t66 = (v4411 ^ v4409)
   t67 = (v4413 * v4409)
   t68 = (v4424 >> 0x3c)
   t69 = (v4433 >> 0x2a)
   t70 = zext<?>(v4444)
   t71 = (v4437 >> (zext<64>(extract<7:0>(v4426)) & 0x3f))
   t72 = (v4447 ^ v4420)
   t73 = (v4454 * v4409)
   t74 = (v4461 ^ v4405)
   t75 = (v4472 ^ v4465)
   t76 = (v4483 ^ v4481)
   t77 = (v4485 * v4481)
   t78 = (v4496 >> 0x3c)
   t79 = (v4505 >> 0x2a)
   t80 = zext<?>(v4516)
   t81 = (v4509 >> (zext<64>(extract<7:0>(v4498)) & 0x3f))
   t82 = (v4519 ^ v4492)
   t83 = (v4526 * v4481)
   t84 = (v4533 ^ v4405)
   t85 = (v4544 ^ v4537)
   t86 = (v4546 | v4474)
   t87 = concat(0x1e7222, ((v4595 == 1) ? 0x1 : 0x0))
   t88 = (v4601 ^ v4599)
   t89 = (v4603 * v4599)
   t90 = (v4614 >> 0x3c)
   t91 = (v4623 >> 0x2a)
   t92 = zext<?>(v4634)
   t93 = (v4627 >> (zext<64>(extract<7:0>(v4616)) & 0x3f))
   t94 = (v4637 ^ v4610)
   t95 = (v4644 * v4599)
   t96 = (v4651 ^ v4405)
   t97 = concat(0x0, ((v4684 == 1) ? 0x1 : 0x0))
   t98 = (v4273 ^ v4690)
   t99 = (v4692 * v4690)
  t100 = (v4703 >> 0x3c)
  t101 = (v4712 >> 0x2a)
  t102 = zext<?>(v4723)
  t103 = (v4716 >> (zext<64>(extract<7:0>(v4705)) & 0x3f))
  t104 = (v4726 ^ v4699)
  t105 = (v4742 * v4690)
  t106 = (v4749 ^ v4405)
  t107 = (v4762 - v4235)
  t108 = (v4770 - v4354)
  t109 = (v4794 + v4786)
  t110 = (v5246 | v5231)
  t111 = (v5273 - v5275)
  t112 = (v5305 * v5277)
  t113 = (v5312 + v5275)
  t114 = (v5467 + v4753)
  t115 = (v5475 - v5493)
  t116 = (v5567 - v4259)
  t117 = (v5603 + v5595)
  t118 = (v5613 + v4341)
  t119 = (v5645 + v5637)
  t120 = concat(extract<63:8>(v5661), 0x99)
  t121 = concat(extract<63:8>(v5661), 0x66)
  t122 = (v5723 * v5716)
  t123 = (v5729 + v5725)
  t124 = (v5731 * v2315)
  t125 = (v5799 | v5253)
  t126 = (v5801 * v5816)
  t127 = (v5836 + v5824)
  t128 = (v5828 - v5824)
  t129 = (v5877 * v5716)
  t130 = (v5883 + v5879)
  t131 = (v5885 * v2057)
  t132 = (v5958 * v4146)
  t133 = (v5948 - v5966)
  t134 = (v5978 + v5970)
  t135 = (v6256 + v5516)
  t136 = (v6388 + v6380)
  t137 = (v6402 + v6410)
  t138 = (v6440 + v5966)
  t139 = (v6480 + v6472)
  t140 = (v6482 + v5661)
  t141 = (v6554 & v6552)
  t142 = (0x30 + v6535)
  t143 = (v6563 & v6552)
  t144 = (v6572 >> 0x25)
  t145 = zext<?>(v6589)
  t146 = zext<?>(v6592)
  t147 = (v6593 << 0x25)
  t148 = (v6601 | v6565)
  t149 = concat(extract<63:8>(v6565), 0x0)
  t150 = (v6672 - v6608)
  t151 = (v6714 * v6537)
  t152 = (v6731 >> 0x25)
  t153 = (v6716 + 0x14)
  t154 = (v6740 & v6552)
  t155 = zext<?>(v6763)
  t156 = (v6764 << 0x25)
  t157 = (v6772 | v6748)
  t158 = (v6786 - v6779)
  t159 = (v6535 + 0x38)
  t160 = (v6811 & v6552)
  t161 = zext<?>(v6834)
  t162 = (v6835 << 0x25)
  t163 = (v6843 | v6819)
  t164 = (v6998 - v6850)
  t165 = (v7036 * v7023)
  t166 = (v7053 >> 0x25)
  t167 = (0x8 + v7038)
  t168 = (v7062 & v6552)
  t169 = zext<?>(v7079)
  t170 = (v7080 << 0x25)
  t171 = (v7088 | v7064)
  t172 = (v6670 - v7095)
  t173 = (v8180 ^ v8176)
  t174 = (v8182 * v8176)
  t175 = (v8193 >> 0x3c)
  t176 = (v8219 >> 0x22)
  t177 = zext<?>(v8230)
  t178 = (v8223 >> (zext<64>(extract<7:0>(v8195)) & 0x3f))
  t179 = (v8233 ^ v8189)
  t180 = (v8240 * v8176)
  t181 = (v8253 ^ v8251)
  t182 = (v8255 * v8251)
  t183 = (v8266 >> 0x3c)
  t184 = (v8275 >> 0x22)
  t185 = zext<?>(v8286)
  t186 = (v8279 >> (zext<64>(extract<7:0>(v8268)) & 0x3f))
  t187 = (v8289 ^ v8262)
  t188 = (v8296 * v8251)
  t189 = (v8247 ^ v8303)
  t190 = (v8314 ^ v8307)
  t191 = (v8325 ^ v8323)
  t192 = (v8329 * v8323)
  t193 = (v8340 >> 0x3c)
  t194 = (v8349 >> 0x22)
  t195 = zext<?>(v8360)
  t196 = (v8353 >> (zext<64>(extract<7:0>(v8342)) & 0x3f))
  t197 = (v8363 ^ v8336)
  t198 = (v8370 * v8323)
  t199 = (v8377 ^ v8303)
  t200 = (v8388 ^ v8381)
  t201 = (v8390 | v8316)
  t202 = concat(extract<63:8>(v8336), ((v8440 == 1) ? 0x1 : 0x0))
  t203 = (v8446 ^ v8444)
  t204 = (v8450 * v8444)
  t205 = (v8461 >> 0x3c)
  t206 = (v8470 >> 0x22)
  t207 = zext<?>(v8481)
  t208 = (v8474 >> (zext<64>(extract<7:0>(v8463)) & 0x3f))
  t209 = (v8484 ^ v8457)
  t210 = (v8491 * v8444)
  t211 = concat(0x0, (0x1 & ((v8440 == 1) ? 0x1 : 0x0)))
  t212 = (v8498 ^ v8303)
  t213 = concat(0x0, ((v8531 == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v8538)
  t215 = (v8543 ^ v8541)
  t216 = (v8545 * v8541)
  t217 = (v8556 >> 0x3c)
  t218 = (v8565 >> 0x22)
  t219 = zext<?>(v8576)
  t220 = (v8569 >> (zext<64>(extract<7:0>(v8558)) & 0x3f))
  t221 = zext<?>(v8586)
  t222 = (v8579 ^ v8552)
  t223 = (v8605 * v8541)
  t224 = (v8612 ^ v8303)
  t225 = (v8642 - v8634)
  t226 = (v8652 + v8644)
  t227 = (v8654 * v8587)
  t228 = (v8672 ^ v8668)
  t229 = (v8674 * v8668)
  t230 = (v8685 >> 0x3c)
  t231 = (v8711 >> 0x20)
  t232 = zext<?>(v8722)
  t233 = (v8715 >> (zext<64>(extract<7:0>(v8687)) & 0x3f))
  t234 = (v8666 + v8634)
  t235 = (v8744 ^ v8742)
  t236 = (v8746 * v8742)
  t237 = (v8757 >> 0x3c)
  t238 = (v8766 >> 0x20)
  t239 = zext<?>(v8777)
  t240 = (v8770 >> (zext<64>(extract<7:0>(v8759)) & 0x3f))
  t241 = (v8725 ^ v8681)
  t242 = (v8787 * v8668)
  t243 = (v8780 ^ v8753)
  t244 = (v8798 * v8742)
  t245 = (v8794 ^ v8805)
  t246 = (v8818 ^ v8816)
  t247 = (v8820 * v8816)
  t248 = (v8831 >> 0x3c)
  t249 = (v8840 >> 0x20)
  t250 = zext<?>(v8851)
  t251 = (v8844 >> (zext<64>(extract<7:0>(v8833)) & 0x3f))
  t252 = (v8861 ^ v8809)
  t253 = (v8854 ^ v8827)
  t254 = (v8870 * v8816)
  t255 = (v8877 ^ v8805)
  t256 = (v8888 ^ v8881)
  t257 = concat(extract<63:8>(v8881), 0x1)
  t258 = (v8925 - v8740)
  t259 = (v8897 | v8863)
  t260 = concat(extract<63:8>(v8753), ((v8972 == 1) ? 0x1 : 0x0))
  t261 = (v8989 ^ v8987)
  t262 = (v8991 * v8987)
  t263 = (v9002 >> 0x3c)
  t264 = (v9011 >> 0x20)
  t265 = zext<?>(v9022)
  t266 = (v9015 >> (zext<64>(extract<7:0>(v9004)) & 0x3f))
  t267 = (v9025 ^ v8998)
  t268 = (v9032 * v8987)
  t269 = concat(extract<63:8>(v8753), (((v8972 == 1) ? 0x1 : 0x0) & 0x1))
  t270 = (v9039 ^ v8805)
  t271 = (v9057 ^ v9050)
  t272 = concat(0x0, ((v9071 == 1) ? 0x1 : 0x0))
  t273 = (v9090 ^ v9088)
  t274 = (v9092 * v9088)
  t275 = (v9103 >> 0x3c)
  t276 = (v9112 >> 0x20)
  t277 = zext<?>(v9123)
  t278 = (v9116 >> (zext<64>(extract<7:0>(v9105)) & 0x3f))
  t279 = zext<?>(v9134)
  t280 = zext<?>(v9137)
  t281 = (v9126 ^ v9099)
  t282 = (v9158 * v9088)
  t283 = (v9165 ^ v8805)
  t284 = (v9187 - v8935)
  t285 = (v9189 - v8954)
  t286 = (v9218 + v9210)
  t287 = (v9220 * v9145)
  t288 = concat(extract<63:8>(v9145), 0x0)
  t289 = zext<?>(v9452)
  t290 = concat(extract<63:8>(v9453), 0x0)
  t291 = (v9462 + v9446)
  t292 = (v9464 + v9197)
  t293 = (v9480 - v9472)
  t294 = (v9688 - v8935)
  t295 = (v9690 - v8950)
  t296 = (v9698 - v9446)
  t297 = (v9722 + v9714)
  t298 = (v9472 + v7503)
  t299 = (v9748 + v9740)
  t300 = (v9820 * v9879)
  t301 = (v9909 - v9785)
  t302 = (v9919 + v9911)
  t303 = (v9921 * v9879)
  t304 = (v9931 + v9939)
  t305 = (v9958 | v8967)
  t306 = concat(0x7b567b3d614329, ((v9965 == 0) ? 0x1 : 0x0))
  t307 = concat(0x7b567b3d614329, (((v9965 == 0) ? 0x1 : 0x0) & 0x5a))
  t308 = zext<?>(v9984)
  t309 = (v9994 * v7023)
  t310 = (v9996 * v9987)
  t311 = (v10000 + v7038)
  t312 = (v10073 * v9879)
  t313 = (v10118 + v10108)
  t314 = (v10184 | v8587)
  t315 = (v10177 | v10186)
  t316 = (v10204 * v10120)
  t317 = (v10108 - v10213)
  t318 = (v10211 - v10213)
  t319 = (v10239 - v10235)
  t320 = (v10247 * v10257)
  t321 = (v10270 + v10217)
  t322 = (v10213 + v10114)
  t323 = (v10274 - v10235)
  t324 = (v10282 + v10235)
  t325 = (v10290 - v10264)
  t326 = (v10298 + v10264)
  t327 = (v10334 * v6537)
  t328 = (v10336 * v9987)
  t329 = (v10340 + v6716)
  t330 = (v10354 * v9879)
  t331 = (v10640 - v10630)
  t332 = (v10642 + v9169)
  t333 = (v10660 * v10668)
  t334 = (v10630 + v10670)
  t335 = (v10650 - v10670)
  t336 = (v10690 + v10682)
  t337 = (v10692 * v10700)
  t338 = (v10702 + v10674)
  t339 = (v10612 - v10706)
  t340 = (v10638 + v10747)
  t341 = (v10755 - v10749)
  t342 = (v10777 - v10769)
  t343 = (v10779 * v10668)
  t344 = (v10787 + v10769)
  t345 = (v10753 - v10791)
  t346 = (v10807 + v10791)
  t347 = (v10840 + v10751)
  t348 = (v10751 + v10850)
  t349 = (v10862 - v10852)
  t350 = (v10864 * v10668)
  t351 = (v10854 - v10872)
  t352 = (v10884 + v10876)
  t353 = (v10872 + v10852)
  t354 = (v10902 + v10894)
  t355 = (v10935 + v8616)
  t356 = (v10937 * v8587)
  t357 = (v10842 + v10945)
  t358 = (v10976 * v10668)
  t359 = -(v10984)
  t360 = (v10996 + v10988)
  t361 = (v10988 - v11006)
  t362 = (v11018 + v11010)
  t363 = (v11020 * v10700)
  t364 = (v11010 - v11028)
  t365 = (v11040 + v11032)
  t366 = (v11060 + v11054)
  t367 = (v11080 + v10984)
  t368 = (v11088 + v11006)
  t369 = (v11096 + v11028)
  t370 = (v11128 + v11120)
  t371 = (v11130 + v10485)
  t372 = (v11314 * v11312)
  t373 = (v11320 >> 0x20)
  t374 = (v11329 >> 0x3c)
  t375 = (v11322 >> (zext<64>(extract<7:0>(v11331)) & 0x3f))
  t376 = (v11338 ^ v11316)
  t377 = (v11347 * v11312)
  t378 = (v11354 ^ v11308)
  t379 = (v11310 << 0x30)
  t380 = (v11365 | v11204)
  t381 = (v11379 * v11358)
  t382 = -(v11381)
  t383 = (v11397 * v11358)
  t384 = (v11403 ^ v11308)
  t385 = (v11405 ^ v11399)
  t386 = (v11419 * v11358)
  t387 = (v11425 - v11421)
  t388 = (v11491 * v11489)
  t389 = (v11497 >> 0x20)
  t390 = (v11506 >> 0x3c)
  t391 = (v11499 >> (zext<64>(extract<7:0>(v11508)) & 0x3f))
  t392 = (v11515 ^ v11493)
  t393 = (v11522 * v11489)
  t394 = (v11529 ^ v11487)
  t395 = (v11540 * v11533)
  t396 = (v11546 ^ v11542)
  t397 = (v11555 * v11533)
  t398 = (v11561 ^ v11557)
  t399 = (v11570 * v11533)
  t400 = (v11576 ^ v11572)
  t401 = (v11595 * v11485)
  t402 = extract<127:64>((zext<?>(v11595) * zext<?>(v11485)))
  t403 = extract<63:0>(bvudiv(concat(v11598, v11597), 0x0))
  t404 = extract<63:0>(bvurem(concat(v11598, v11597), 0x0))
  t405 = extract<63:56>(v2048)
  t406 = extract<55:48>(v2048)
  t407 = extract<47:40>(v2048)
  t408 = extract<39:32>(v2048)
  t409 = extract<31:24>(v2048)
  t410 = extract<23:16>(v2048)
  t411 = extract<15:8>(v2048)
  t412 = extract<63:56>(v2050)
  t413 = extract<55:48>(v2050)
  t414 = extract<47:40>(v2050)
  t415 = extract<39:32>(v2050)
  t416 = extract<31:24>(v2050)
  t417 = extract<23:16>(v2050)
  t418 = extract<15:8>(v2050)
  t419 = extract<63:56>(v2054)
  t420 = extract<55:48>(v2054)
  t421 = extract<47:40>(v2054)
  t422 = extract<39:32>(v2054)
  t423 = extract<31:24>(v2054)
  t424 = extract<23:16>(v2054)
  t425 = extract<15:8>(v2054)
  t426 = extract<63:56>(v2058)
  t427 = extract<55:48>(v2058)
  t428 = extract<47:40>(v2058)
  t429 = extract<39:32>(v2058)
  t430 = extract<31:24>(v2058)
  t431 = extract<23:16>(v2058)
  t432 = extract<15:8>(v2058)
  t433 = extract<63:56>(v2056)
  t434 = extract<55:48>(v2056)
  t435 = extract<47:40>(v2056)
  t436 = extract<39:32>(v2056)
  t437 = extract<31:24>(v2056)
  t438 = extract<23:16>(v2056)
  t439 = extract<15:8>(v2056)
  t440 = extract<63:56>(v2051)
  t441 = extract<55:48>(v2051)
  t442 = extract<47:40>(v2051)
  t443 = extract<39:32>(v2051)
  t444 = extract<31:24>(v2051)
  t445 = extract<23:16>(v2051)
  t446 = extract<15:8>(v2051)
  t447 = extract<63:56>(v2053)
  t448 = extract<55:48>(v2053)
  t449 = extract<47:40>(v2053)
  t450 = extract<39:32>(v2053)
  t451 = extract<31:24>(v2053)
  t452 = extract<23:16>(v2053)
  t453 = extract<15:8>(v2053)
  t454 = extract<63:56>(v2055)
  t455 = extract<55:48>(v2055)
  t456 = extract<47:40>(v2055)
  t457 = extract<39:32>(v2055)
  t458 = extract<31:24>(v2055)
  t459 = extract<23:16>(v2055)
  t460 = extract<15:8>(v2055)
  t461 = extract<63:56>(v2057)
  t462 = extract<55:48>(v2057)
  t463 = extract<47:40>(v2057)
  t464 = extract<39:32>(v2057)
  t465 = extract<31:24>(v2057)
  t466 = extract<23:16>(v2057)
  t467 = extract<15:8>(v2057)
  t468 = extract<63:56>(v2403)
  t469 = extract<55:48>(v2403)
  t470 = extract<47:40>(v2403)
  t471 = extract<39:32>(v2403)
  t472 = extract<31:24>(v2403)
  t473 = extract<23:16>(v2403)
  t474 = extract<15:8>(v2403)
  t475 = extract<63:56>(v2059)
  t476 = extract<55:48>(v2059)
  t477 = extract<47:40>(v2059)
  t478 = extract<39:32>(v2059)
  t479 = extract<31:24>(v2059)
  t480 = extract<23:16>(v2059)
  t481 = extract<15:8>(v2059)
  t482 = extract<63:56>(v2049)
  t483 = extract<55:48>(v2049)
  t484 = extract<47:40>(v2049)
  t485 = extract<39:32>(v2049)
  t486 = extract<31:24>(v2049)
  t487 = extract<23:16>(v2049)
  t488 = extract<15:8>(v2049)
  t489 = extract<31:0>(v3812)
  t490 = extract<31:0>(v3881)
  t491 = extract<31:0>(v3948)
  t492 = extract<31:0>(v4074)
  t493 = (v4120 - v4127)
  t494 = (0x1 & ((v4053 == 1) ? 0x1 : 0x0))
  t495 = zext<?>(v4141)
  t496 = (extract<31:0>(v4139) & v4142)
  t497 = extract<63:56>(v4146)
  t498 = extract<55:48>(v4146)
  t499 = extract<47:40>(v4146)
  t500 = extract<39:32>(v4146)
  t501 = extract<31:24>(v4145)
  t502 = extract<23:16>(v4145)
  t503 = extract<15:8>(v4145)
  t504 = extract<31:0>(v4181)
  t505 = extract<31:0>(v4292)
  t506 = extract<63:56>(v4341)
  t507 = extract<55:48>(v4341)
  t508 = extract<47:40>(v4341)
  t509 = extract<39:32>(v4341)
  t510 = extract<31:24>(v4341)
  t511 = extract<23:16>(v4341)
  t512 = extract<15:8>(v4341)
  t513 = extract<63:56>(v4259)
  t514 = extract<55:48>(v4259)
  t515 = extract<47:40>(v4259)
  t516 = extract<39:32>(v4259)
  t517 = extract<31:24>(v4259)
  t518 = extract<23:16>(v4259)
  t519 = extract<15:8>(v4259)
  t520 = extract<31:0>(v4426)
  t521 = extract<31:0>(v4498)
  t522 = extract<31:0>(v4616)
  t523 = (v4662 - v4669)
  t524 = extract<31:0>(v4705)
  t525 = extract<63:56>(v5224)
  t526 = extract<55:48>(v5224)
  t527 = extract<47:40>(v5224)
  t528 = extract<39:32>(v5224)
  t529 = extract<63:56>(v5253)
  t530 = extract<55:48>(v5253)
  t531 = extract<47:40>(v5253)
  t532 = extract<39:32>(v5253)
  t533 = extract<31:24>(v5253)
  t534 = extract<23:16>(v5253)
  t535 = extract<15:8>(v5253)
  t536 = extract<63:56>(v5516)
  t537 = extract<55:48>(v5516)
  t538 = extract<47:40>(v5516)
  t539 = extract<39:32>(v5516)
  t540 = extract<31:24>(v5516)
  t541 = extract<23:16>(v5516)
  t542 = extract<15:8>(v5516)
  t543 = extract<63:56>(v5661)
  t544 = extract<55:48>(v5661)
  t545 = extract<47:40>(v5661)
  t546 = extract<39:32>(v5661)
  t547 = extract<31:24>(v5661)
  t548 = extract<23:16>(v5661)
  t549 = extract<15:8>(v5661)
  t550 = extract<63:56>(v5669)
  t551 = extract<55:48>(v5669)
  t552 = extract<47:40>(v5669)
  t553 = extract<39:32>(v5669)
  t554 = extract<31:24>(v5669)
  t555 = extract<23:16>(v5669)
  t556 = extract<15:8>(v5669)
  t557 = extract<63:56>(v5760)
  t558 = extract<55:48>(v5760)
  t559 = extract<47:40>(v5760)
  t560 = extract<39:32>(v5760)
  t561 = extract<31:24>(v5760)
  t562 = extract<23:16>(v5760)
  t563 = extract<15:8>(v5760)
  t564 = extract<63:56>(v5858)
  t565 = extract<55:48>(v5858)
  t566 = extract<47:40>(v5858)
  t567 = extract<39:32>(v5858)
  t568 = extract<31:24>(v5858)
  t569 = extract<23:16>(v5858)
  t570 = extract<15:8>(v5858)
  t571 = extract<63:56>(v5893)
  t572 = extract<55:48>(v5893)
  t573 = extract<47:40>(v5893)
  t574 = extract<39:32>(v5893)
  t575 = extract<31:24>(v5893)
  t576 = extract<23:16>(v5893)
  t577 = extract<15:8>(v5893)
  t578 = extract<63:56>(v5337)
  t579 = extract<55:48>(v5337)
  t580 = extract<47:40>(v5337)
  t581 = extract<39:32>(v5337)
  t582 = extract<31:24>(v5337)
  t583 = extract<23:16>(v5337)
  t584 = extract<15:8>(v5337)
  t585 = extract<63:56>(v6508)
  t586 = extract<55:48>(v6508)
  t587 = extract<47:40>(v6508)
  t588 = extract<39:32>(v6508)
  t589 = extract<31:24>(v6508)
  t590 = extract<23:16>(v6508)
  t591 = extract<15:8>(v6508)
  t592 = extract<63:56>(v6537)
  t593 = extract<55:48>(v6537)
  t594 = extract<47:40>(v6537)
  t595 = extract<39:32>(v6537)
  t596 = extract<31:24>(v6537)
  t597 = extract<23:16>(v6537)
  t598 = extract<15:8>(v6537)
  t599 = (v6565 - v6556)
  t600 = extract<31:0>(v6574)
  t601 = (v6589 + zext<?>(v6583))
  t602 = extract<63:56>(v6716)
  t603 = extract<55:48>(v6716)
  t604 = extract<47:40>(v6716)
  t605 = extract<39:32>(v6716)
  t606 = extract<31:24>(v6716)
  t607 = extract<23:16>(v6716)
  t608 = extract<15:8>(v6716)
  t609 = (v6748 - 0x14)
  t610 = (extract<31:0>(v6733) + zext<?>(v6757))
  t611 = (v6819 - 0x38)
  t612 = (extract<31:0>(v6574) + zext<?>(v6828))
  t613 = extract<63:56>(v7023)
  t614 = extract<55:48>(v7023)
  t615 = extract<47:40>(v7023)
  t616 = extract<39:32>(v7023)
  t617 = extract<31:24>(v7023)
  t618 = extract<23:16>(v7023)
  t619 = extract<15:8>(v7023)
  t620 = extract<63:56>(v7038)
  t621 = extract<55:48>(v7038)
  t622 = extract<47:40>(v7038)
  t623 = extract<39:32>(v7038)
  t624 = extract<31:24>(v7038)
  t625 = extract<23:16>(v7038)
  t626 = extract<15:8>(v7038)
  t627 = (v7064 - 0x8)
  t628 = (extract<31:0>(v7055) + zext<?>(v7073))
  t629 = extract<63:56>(v7095)
  t630 = extract<55:48>(v7095)
  t631 = extract<47:40>(v7095)
  t632 = extract<39:32>(v7095)
  t633 = extract<31:24>(v7095)
  t634 = extract<23:16>(v7095)
  t635 = extract<15:8>(v7095)
  t636 = extract<63:56>(v7503)
  t637 = extract<55:48>(v7503)
  t638 = extract<47:40>(v7503)
  t639 = extract<39:32>(v7503)
  t640 = extract<31:24>(v7503)
  t641 = extract<23:16>(v7503)
  t642 = extract<15:8>(v7503)
  t643 = extract<63:56>(v7516)
  t644 = extract<55:48>(v7516)
  t645 = extract<47:40>(v7516)
  t646 = extract<39:32>(v7516)
  t647 = extract<31:24>(v7516)
  t648 = extract<23:16>(v7516)
  t649 = extract<15:8>(v7516)
  t650 = extract<63:56>(v7529)
  t651 = extract<55:48>(v7529)
  t652 = extract<47:40>(v7529)
  t653 = extract<39:32>(v7529)
  t654 = extract<31:24>(v7529)
  t655 = extract<23:16>(v7529)
  t656 = extract<15:8>(v7529)
  t657 = extract<63:56>(v7542)
  t658 = extract<55:48>(v7542)
  t659 = extract<47:40>(v7542)
  t660 = extract<39:32>(v7542)
  t661 = extract<31:24>(v7542)
  t662 = extract<23:16>(v7542)
  t663 = extract<15:8>(v7542)
  t664 = extract<63:56>(v7555)
  t665 = extract<55:48>(v7555)
  t666 = extract<47:40>(v7555)
  t667 = extract<39:32>(v7555)
  t668 = extract<31:24>(v7555)
  t669 = extract<23:16>(v7555)
  t670 = extract<15:8>(v7555)
  t671 = extract<63:56>(v7568)
  t672 = extract<55:48>(v7568)
  t673 = extract<47:40>(v7568)
  t674 = extract<39:32>(v7568)
  t675 = extract<31:24>(v7568)
  t676 = extract<23:16>(v7568)
  t677 = extract<15:8>(v7568)
  t678 = extract<31:0>(v8195)
  t679 = extract<31:0>(v8268)
  t680 = extract<31:0>(v8342)
  t681 = extract<31:0>(v8463)
  t682 = (v8509 - v8516)
  t683 = (0x1 & ((v8440 == 1) ? 0x1 : 0x0))
  t684 = zext<?>(v8537)
  t685 = extract<31:0>(v8558)
  t686 = (extract<31:0>(v8535) & v8538)
  t687 = extract<63:56>(v8587)
  t688 = extract<55:48>(v8587)
  t689 = extract<47:40>(v8587)
  t690 = extract<39:32>(v8587)
  t691 = extract<31:24>(v8586)
  t692 = extract<23:16>(v8586)
  t693 = extract<15:8>(v8586)
  t694 = extract<63:56>(v8616)
  t695 = extract<55:48>(v8616)
  t696 = extract<47:40>(v8616)
  t697 = extract<39:32>(v8616)
  t698 = extract<31:24>(v8616)
  t699 = extract<23:16>(v8616)
  t700 = extract<15:8>(v8616)
  t701 = extract<31:0>(v8687)
  t702 = extract<31:0>(v8759)
  t703 = extract<31:0>(v8833)
  t704 = extract<63:56>(v8950)
  t705 = extract<55:48>(v8950)
  t706 = extract<47:40>(v8950)
  t707 = extract<39:32>(v8950)
  t708 = extract<31:24>(v8950)
  t709 = extract<23:16>(v8950)
  t710 = extract<15:8>(v8950)
  t711 = extract<63:56>(v8967)
  t712 = extract<55:48>(v8967)
  t713 = extract<47:40>(v8967)
  t714 = extract<39:32>(v8967)
  t715 = extract<31:24>(v8967)
  t716 = extract<23:16>(v8967)
  t717 = extract<15:8>(v8967)
  t718 = extract<31:0>(v9004)
  t719 = extract<63:56>(v9066)
  t720 = extract<55:48>(v9066)
  t721 = extract<47:40>(v9066)
  t722 = extract<39:32>(v9066)
  t723 = extract<31:24>(v9066)
  t724 = extract<23:16>(v9066)
  t725 = extract<15:8>(v9066)
  t726 = extract<31:0>(v9105)
  t727 = (((v8972 == 1) ? 0x1 : 0x0) & 0x1)
  t728 = zext<?>(v9133)
  t729 = (extract<31:0>(v9086) & v9134)
  t730 = extract<63:56>(v9138)
  t731 = extract<55:48>(v9138)
  t732 = extract<47:40>(v9138)
  t733 = extract<39:32>(v9138)
  t734 = extract<31:24>(v9137)
  t735 = extract<23:16>(v9137)
  t736 = extract<15:8>(v9137)
  t737 = extract<63:56>(v9169)
  t738 = extract<55:48>(v9169)
  t739 = extract<47:40>(v9169)
  t740 = extract<39:32>(v9169)
  t741 = extract<31:24>(v9169)
  t742 = extract<23:16>(v9169)
  t743 = extract<15:8>(v9169)
  t744 = extract<63:56>(v8935)
  t745 = extract<55:48>(v8935)
  t746 = extract<47:40>(v8935)
  t747 = extract<39:32>(v8935)
  t748 = extract<31:24>(v8935)
  t749 = extract<23:16>(v8935)
  t750 = extract<15:8>(v8935)
  t751 = extract<31:0>(v9450)
  t752 = extract<63:56>(v9762)
  t753 = extract<55:48>(v9762)
  t754 = extract<47:40>(v9762)
  t755 = extract<39:32>(v9762)
  t756 = extract<31:24>(v9762)
  t757 = extract<23:16>(v9762)
  t758 = extract<15:8>(v9762)
  t759 = extract<63:56>(v9890)
  t760 = extract<55:48>(v9890)
  t761 = extract<47:40>(v9890)
  t762 = extract<39:32>(v9890)
  t763 = extract<31:24>(v9890)
  t764 = extract<23:16>(v9890)
  t765 = extract<15:8>(v9890)
  t766 = (((v9965 == 0) ? 0x1 : 0x0) & 0x5a)
  t767 = zext<?>(v9983)
  t768 = extract<63:56>(v10085)
  t769 = extract<55:48>(v10085)
  t770 = extract<47:40>(v10085)
  t771 = extract<39:32>(v10085)
  t772 = extract<31:24>(v10085)
  t773 = extract<23:16>(v10085)
  t774 = extract<15:8>(v10085)
  t775 = extract<63:56>(v10186)
  t776 = extract<55:48>(v10186)
  t777 = extract<47:40>(v10186)
  t778 = extract<39:32>(v10186)
  t779 = extract<31:24>(v10186)
  t780 = extract<23:16>(v10186)
  t781 = extract<15:8>(v10186)
  t782 = extract<63:56>(v10485)
  t783 = extract<55:48>(v10485)
  t784 = extract<47:40>(v10485)
  t785 = extract<39:32>(v10485)
  t786 = extract<31:24>(v10485)
  t787 = extract<23:16>(v10485)
  t788 = extract<15:8>(v10485)
  t789 = extract<63:56>(v10498)
  t790 = extract<55:48>(v10498)
  t791 = extract<47:40>(v10498)
  t792 = extract<39:32>(v10498)
  t793 = extract<31:24>(v10498)
  t794 = extract<23:16>(v10498)
  t795 = extract<15:8>(v10498)
  t796 = extract<63:56>(v9943)
  t797 = extract<55:48>(v9943)
  t798 = extract<47:40>(v9943)
  t799 = extract<39:32>(v9943)
  t800 = extract<31:24>(v9943)
  t801 = extract<23:16>(v9943)
  t802 = extract<15:8>(v9943)
  t803 = extract<63:56>(v10004)
  t804 = extract<55:48>(v10004)
  t805 = extract<47:40>(v10004)
  t806 = extract<39:32>(v10004)
  t807 = extract<31:24>(v10004)
  t808 = extract<23:16>(v10004)
  t809 = extract<15:8>(v10004)
  t810 = extract<63:56>(v10533)
  t811 = extract<55:48>(v10533)
  t812 = extract<47:40>(v10533)
  t813 = extract<39:32>(v10533)
  t814 = extract<31:24>(v10533)
  t815 = extract<23:16>(v10533)
  t816 = extract<15:8>(v10533)
  t817 = extract<63:56>(v10326)
  t818 = extract<55:48>(v10326)
  t819 = extract<47:40>(v10326)
  t820 = extract<39:32>(v10326)
  t821 = extract<31:24>(v10326)
  t822 = extract<23:16>(v10326)
  t823 = extract<15:8>(v10326)
  t824 = extract<63:56>(v10344)
  t825 = extract<55:48>(v10344)
  t826 = extract<47:40>(v10344)
  t827 = extract<39:32>(v10344)
  t828 = extract<31:24>(v10344)
  t829 = extract<23:16>(v10344)
  t830 = extract<15:8>(v10344)
  t831 = extract<63:56>(v10366)
  t832 = extract<55:48>(v10366)
  t833 = extract<47:40>(v10366)
  t834 = extract<39:32>(v10366)
  t835 = extract<31:24>(v10366)
  t836 = extract<23:16>(v10366)
  t837 = extract<15:8>(v10366)
  t838 = extract<63:56>(v10728)
  t839 = extract<55:48>(v10728)
  t840 = extract<47:40>(v10728)
  t841 = extract<39:32>(v10728)
  t842 = extract<31:24>(v10728)
  t843 = extract<23:16>(v10728)
  t844 = extract<15:8>(v10728)
  t845 = extract<63:56>(v10821)
  t846 = extract<55:48>(v10821)
  t847 = extract<47:40>(v10821)
  t848 = extract<39:32>(v10821)
  t849 = extract<31:24>(v10821)
  t850 = extract<23:16>(v10821)
  t851 = extract<15:8>(v10821)
  t852 = extract<63:56>(v10916)
  t853 = extract<55:48>(v10916)
  t854 = extract<47:40>(v10916)
  t855 = extract<39:32>(v10916)
  t856 = extract<31:24>(v10916)
  t857 = extract<23:16>(v10916)
  t858 = extract<15:8>(v10916)
  t859 = extract<63:56>(v10949)
  t860 = extract<55:48>(v10949)
  t861 = extract<47:40>(v10949)
  t862 = extract<39:32>(v10949)
  t863 = extract<31:24>(v10949)
  t864 = extract<23:16>(v10949)
  t865 = extract<15:8>(v10949)
  t866 = extract<63:56>(v11186)
  t867 = extract<55:48>(v11186)
  t868 = extract<47:40>(v11186)
  t869 = extract<39:32>(v11186)
  t870 = extract<31:24>(v11186)
  t871 = extract<23:16>(v11186)
  t872 = extract<15:8>(v11186)
  t873 = extract<63:56>(v11194)
  t874 = extract<55:48>(v11194)
  t875 = extract<47:40>(v11194)
  t876 = extract<39:32>(v11194)
  t877 = extract<31:24>(v11194)
  t878 = extract<23:16>(v11194)
  t879 = extract<15:8>(v11194)
  t880 = extract<63:56>(v11226)
  t881 = extract<55:48>(v11226)
  t882 = extract<47:40>(v11226)
  t883 = extract<39:32>(v11226)
  t884 = extract<31:24>(v11226)
  t885 = extract<23:16>(v11226)
  t886 = extract<15:8>(v11226)
  t887 = extract<63:56>(v11224)
  t888 = extract<55:48>(v11224)
  t889 = extract<47:40>(v11224)
  t890 = extract<39:32>(v11224)
  t891 = extract<31:24>(v11224)
  t892 = extract<23:16>(v11224)
  t893 = extract<15:8>(v11224)
  t894 = extract<63:56>(v11308)
  t895 = extract<55:48>(v11308)
  t896 = extract<47:40>(v11308)
  t897 = extract<39:32>(v11308)
  t898 = extract<31:24>(v11308)
  t899 = extract<23:16>(v11308)
  t900 = extract<15:8>(v11308)
  t901 = extract<63:56>(v11345)
  t902 = extract<55:48>(v11345)
  t903 = extract<47:40>(v11345)
  t904 = extract<39:32>(v11345)
  t905 = extract<31:24>(v11345)
  t906 = extract<23:16>(v11345)
  t907 = extract<15:8>(v11345)
  t908 = extract<63:56>(v11358)
  t909 = extract<55:48>(v11358)
  t910 = extract<47:40>(v11358)
  t911 = extract<39:32>(v11358)
  t912 = extract<31:24>(v11358)
  t913 = extract<23:16>(v11358)
  t914 = extract<15:8>(v11358)
  t915 = (v11563 & v11548)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142375831: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a738aa: mov rcx, qword ptr [r12 + 0x1a8]
    rcx = v2755;

    // 0x141a738b2: mov r8, qword ptr [r12 + 0x1b0]
    r8 = v2770;

    // 0x141a738c4: mov r9, rcx
    r9 = v2829;

    // 0x141a738c7: mov r15, rcx
    r15 = v2829;

    // 0x141a738d1: mov rsi, r9
    rsi = v2846;

    // 0x141a738e1: mov rdi, r9
    rdi = v2846;

    // 0x141a738ee: xor rdi, r9
    rdi = v2846;

    // 0x141a738fb: mov r10, r15
    r10 = v2837;

    // 0x141a73905: mov rsi, r10
    rsi = v2914;

    // 0x141a7390c: mov r11, r10
    r11 = v2914;

    // 0x141a73916: shr r11, cl
    r11 = v2931;

    // 0x141a73927: mov rbx, r11
    rbx = v2962;

    // 0x141a73946: mov r11, r15
    r11 = v2837;

    // 0x141a73950: mov rsi, r11
    rsi = v2995;

    // 0x141a73957: mov r9, r11
    r9 = v2995;

    // 0x141a73985: mov rbx, r15
    rbx = v2837;

    // 0x141a7398f: mov rsi, rbx
    rsi = v3067;

    // 0x141a73996: mov r14, rbx
    r14 = v3067;

    // 0x141a739cf: mov r10, r15
    r10 = v2837;

    // 0x141a739d9: mov rsi, r10
    rsi = v3161;

    // 0x141a739e0: mov r11, r10
    r11 = v3161;

    // 0x141a73a21: mov rdi, r15
    rdi = v2837;

    // 0x141a73a2b: mov rsi, rdi
    rsi = v3259;

    // 0x141a73a32: mov r9, rdi
    r9 = v3259;

    // 0x141a73a4c: mov rbx, r15
    rbx = v2837;

    // 0x141a73a56: mov rsi, rbx
    rsi = v3310;

    // 0x141a73a5d: mov rdi, rbx
    rdi = v3310;

    // 0x141a73a9c: mov r11, r15
    r11 = v2837;

    // 0x141a73aa6: mov rsi, r11
    rsi = v3405;

    // 0x141a73aad: mov rbx, r11
    rbx = v3405;

    // 0x141a73af1: mov r10, r15
    r10 = v2837;

    // 0x141a73b00: mov rsi, r10
    rsi = v3523;

    // 0x141a73b07: mov r11, r10
    r11 = v3523;

    // 0x141a73b14: xor r11, r10
    r11 = v3523;

    // 0x141a73b43: mov r11, rcx
    r11 = v3608;

    // 0x141a73b58: mov r10, r15
    r10 = v2837;

    // 0x141a73b62: mov rsi, r10
    rsi = v3639;

    // 0x141a73b69: mov rbx, r10
    rbx = v3639;

    // 0x141a73b85: mov rcx, rbx
    rcx = v3683;

    // 0x141a73b88: sub rcx, rax
    rcx = v3701;

    // 0x141a73bc8: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x141a73bd5: add r13, rax
    r13 = v3244;

    // 0x141a73be2: mov r10, rdi
    r10 = v3774;

    // 0x141a73be5: xor r10, r9
    r10 = t1;

    // 0x141a73be8: imul r10, r9
    r10 = t2;

    // 0x141a73bec: mov rsi, r10
    rsi = v3806;

    // 0x141a73bef: shr rsi, 0x3c
    rsi = t3;

    // 0x141a73bfc: mov rax, r10
    rax = v3806;

    // 0x141a73c01: shr rax, cl
    rax = t4;

    // 0x141a73c04: mov ecx, esi
    rcx = t5;

    // 0x141a73c06: shr rax, cl
    rax = t6;

    // 0x141a73c09: xor rax, r10
    rax = t7;

    // 0x141a73c16: mov r14, rdi
    r14 = v3774;

    // 0x141a73c19: xor r14, r11
    r14 = t8;

    // 0x141a73c1c: imul r14, r11
    r14 = t9;

    // 0x141a73c20: mov rsi, r14
    rsi = v3875;

    // 0x141a73c23: shr rsi, 0x3c
    rsi = t10;

    // 0x141a73c27: mov r10, r14
    r10 = v3875;

    // 0x141a73c2c: shr r10, cl
    r10 = t11;

    // 0x141a73c2f: mov ecx, esi
    rcx = t12;

    // 0x141a73c31: shr r10, cl
    r10 = t13;

    // 0x141a73c34: imul rax, r9
    rax = t14;

    // 0x141a73c38: xor r10, r14
    r10 = t15;

    // 0x141a73c3b: imul r10, r11
    r10 = t16;

    // 0x141a73c3f: xor r10, rax
    r10 = t17;

    // 0x141a73c4c: mov r11, rdi
    r11 = v3774;

    // 0x141a73c4f: xor r11, r9
    r11 = t18;

    // 0x141a73c52: imul r11, r9
    r11 = t19;

    // 0x141a73c56: mov rsi, r11
    rsi = v3942;

    // 0x141a73c59: shr rsi, 0x3c
    rsi = t20;

    // 0x141a73c5d: mov r14, r11
    r14 = v3942;

    // 0x141a73c62: shr r14, cl
    r14 = t21;

    // 0x141a73c65: mov ecx, esi
    rcx = t22;

    // 0x141a73c67: shr r14, cl
    r14 = t23;

    // 0x141a73c74: xor rcx, r10
    rcx = t24;

    // 0x141a73c77: xor r14, r11
    r14 = t25;

    // 0x141a73c7a: imul r14, r9
    r14 = t26;

    // 0x141a73c7e: xor r14, rax
    r14 = t27;

    // 0x141a73c8b: xor rsi, r14
    rsi = t28;

    // 0x141a73ca3: sub r10, r13
    r10 = v4032;

    // 0x141a73ca6: imul r10, r9
    r10 = v4034;

    // 0x141a73caa: mov r15, r10
    r15 = v4042;

    // 0x141a73cad: or rsi, rcx
    rsi = t29;

    // 0x141a73cb0: sete r9b
    r9 = t30;

    // 0x141a73cbe: mov r11, rdi
    r11 = v3774;

    // 0x141a73cc1: xor r11, r10
    r11 = t31;

    // 0x141a73cc4: imul r11, r10
    r11 = t32;

    // 0x141a73cc8: mov rsi, r11
    rsi = v4068;

    // 0x141a73ccb: shr rsi, 0x3c
    rsi = t33;

    // 0x141a73ccf: mov r14, r11
    r14 = v4068;

    // 0x141a73cd4: shr r14, cl
    r14 = t34;

    // 0x141a73cd7: mov ecx, esi
    rcx = t35;

    // 0x141a73cd9: shr r14, cl
    r14 = t36;

    // 0x141a73cdc: xor r14, r11
    r14 = t37;

    // 0x141a73cdf: imul r14, r10
    r14 = t38;

    // 0x141a73ce3: and bl, r9b
    rbx = t39;

    // 0x141a73ce6: xor r14, rax
    r14 = t40;

    // 0x141a73cfb: sete sil
    rsi = t41;

    // 0x141a73cff: movzx ecx, bl
    rcx = t42;

    // 0x141a73d02: and esi, ecx
    rsi = t43;

    // 0x141a73d04: mov r11, rsi
    r11 = v4146;

    // 0x141a73d16: xor rdi, r9
    rdi = t44;

    // 0x141a73d19: imul rdi, r9
    rdi = t45;

    // 0x141a73d1d: mov rsi, rdi
    rsi = v4175;

    // 0x141a73d20: shr rsi, 0x3c
    rsi = t46;

    // 0x141a73d24: mov r10, rdi
    r10 = v4175;

    // 0x141a73d29: shr r10, cl
    r10 = t47;

    // 0x141a73d2c: mov ecx, esi
    rcx = t48;

    // 0x141a73d2e: shr r10, cl
    r10 = t49;

    // 0x141a73d31: xor r10, rdi
    r10 = t50;

    // 0x141a73d34: imul r10, r9
    r10 = t51;

    // 0x141a73d38: xor r10, rax
    r10 = t52;

    // 0x141a73d3b: sub r10, r13
    r10 = v4220;

    // 0x141a73d3e: mov r14, r15
    r14 = v4046;

    // 0x141a73d41: sub r10, r15
    r10 = t53;

    // 0x141a73d4e: add rax, r10
    rax = t54;

    // 0x141a73d51: imul rax, r11
    rax = t55;

    // 0x141a73d55: mov r10, rax
    r10 = v4255;

    // 0x141a73d69: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141a73d78: mov r9, rax
    r9 = v4273;

    // 0x141a73d7b: xor r9, rdi
    r9 = t56;

    // 0x141a73d7e: imul r9, rdi
    r9 = t57;

    // 0x141a73d82: mov rdx, r9
    rdx = v4286;

    // 0x141a73d85: shr rdx, 0x3c
    rdx = t58;

    // 0x141a73d99: mov rsi, r9
    rsi = v4286;

    // 0x141a73d9f: shr rsi, cl
    rsi = t59;

    // 0x141a73da2: mov ecx, edx
    rcx = t60;

    // 0x141a73da4: shr rsi, cl
    rsi = t61;

    // 0x141a73da7: lea rcx, [r14 + r10]
    rcx = t62;

    // 0x141a73db0: mov rbp, r10
    rbp = v4259;

    // 0x141a73dc3: add rcx, r13
    rcx = v4341;

    // 0x141a73dd0: sub rdx, rcx
    rdx = t63;

    // 0x141a73dd3: mov r12, rdx
    r12 = v4388;

    // 0x141a73dd6: xor rsi, r9
    rsi = t64;

    // 0x141a73dd9: imul rsi, rdi
    rsi = t65;

    // 0x141a73de7: mov r9, rax
    r9 = v4273;

    // 0x141a73dea: xor r9, rdi
    r9 = t66;

    // 0x141a73ded: imul r9, rdi
    r9 = t67;

    // 0x141a73df1: mov rdx, r9
    rdx = v4420;

    // 0x141a73df4: shr rdx, 0x3c
    rdx = t68;

    // 0x141a73df8: mov r10, r9
    r10 = v4420;

    // 0x141a73dfe: shr r10, cl
    r10 = t69;

    // 0x141a73e01: mov ecx, edx
    rcx = t70;

    // 0x141a73e03: shr r10, cl
    r10 = t71;

    // 0x141a73e06: xor r10, r9
    r10 = t72;

    // 0x141a73e09: imul r10, rdi
    r10 = t73;

    // 0x141a73e0d: xor r10, rsi
    r10 = t74;

    // 0x141a73e1a: xor rdi, r10
    rdi = t75;

    // 0x141a73e27: mov r10, rax
    r10 = v4273;

    // 0x141a73e2a: xor r10, r9
    r10 = t76;

    // 0x141a73e2d: imul r10, r9
    r10 = t77;

    // 0x141a73e31: mov rdx, r10
    rdx = v4492;

    // 0x141a73e34: shr rdx, 0x3c
    rdx = t78;

    // 0x141a73e38: mov r11, r10
    r11 = v4492;

    // 0x141a73e3e: shr r11, cl
    r11 = t79;

    // 0x141a73e41: mov ecx, edx
    rcx = t80;

    // 0x141a73e43: shr r11, cl
    r11 = t81;

    // 0x141a73e46: xor r11, r10
    r11 = t82;

    // 0x141a73e49: imul r11, r9
    r11 = t83;

    // 0x141a73e4d: xor r11, rsi
    r11 = t84;

    // 0x141a73e5a: xor rcx, r11
    rcx = t85;

    // 0x141a73e68: mov r11, r12
    r11 = v4396;

    // 0x141a73e77: or rcx, rdi
    rcx = t86;

    // 0x141a73e7a: sete bl
    rbx = t87;

    // 0x141a73e87: mov r9, rax
    r9 = v4273;

    // 0x141a73e8a: xor r9, rdi
    r9 = t88;

    // 0x141a73e8d: imul r9, rdi
    r9 = t89;

    // 0x141a73e91: mov rdx, r9
    rdx = v4610;

    // 0x141a73e94: shr rdx, 0x3c
    rdx = t90;

    // 0x141a73e98: mov r10, r9
    r10 = v4610;

    // 0x141a73e9e: shr r10, cl
    r10 = t91;

    // 0x141a73ea1: mov ecx, edx
    rcx = t92;

    // 0x141a73ea3: shr r10, cl
    r10 = t93;

    // 0x141a73ea6: xor r10, r9
    r10 = t94;

    // 0x141a73ea9: imul r10, rdi
    r10 = t95;

    // 0x141a73eb0: xor r10, rsi
    r10 = t96;

    // 0x141a73ec2: sete dl
    rdx = t97;

    // 0x141a73ec5: mov r9, rdx
    r9 = v4686;

    // 0x141a73ed2: xor rax, rdi
    rax = t98;

    // 0x141a73ed5: imul rax, rdi
    rax = t99;

    // 0x141a73ed9: mov rdx, rax
    rdx = v4699;

    // 0x141a73edc: shr rdx, 0x3c
    rdx = t100;

    // 0x141a73ee0: mov r12, rax
    r12 = v4699;

    // 0x141a73ee6: shr r12, cl
    r12 = t101;

    // 0x141a73ee9: mov ecx, edx
    rcx = t102;

    // 0x141a73eeb: shr r12, cl
    r12 = t103;

    // 0x141a73ef4: xor r12, rax
    r12 = t104;

    // 0x141a73ef7: imul r12, rdi
    r12 = t105;

    // 0x141a73efb: xor r12, rsi
    r12 = t106;

    // 0x141a73efe: mov rax, r12
    rax = v4753;

    // 0x141a73f01: sub rax, r13
    rax = v4760;

    // 0x141a73f04: sub rax, r14
    rax = t107;

    // 0x141a73f07: sub rax, rbp
    rax = t108;

    // 0x141a73f0a: sub rax, r11
    rax = v4778;

    // 0x141a73f17: add rcx, rax
    rcx = t109;

    // 0x141a73f1a: mov rbx, rcx
    rbx = v4796;

    // 0x141a73f1d: mov rbp, qword ptr [rsp + 0x40]
    rbp = v2673;

    // 0x141a73f22: mov rcx, qword ptr [rbp + 0x1a0]
    rcx = v2742;

    // 0x141a73f33: mov rdi, rcx
    rdi = v4808;

    // 0x141a73f36: mov r14, rcx
    r14 = v4808;

    // 0x141a73f40: mov rdx, rdi
    rdx = v4823;

    // 0x141a73f47: mov rsi, rdi
    rsi = v4823;

    // 0x141a73f66: mov r10, r14
    r10 = v4814;

    // 0x141a73f70: mov rdx, r10
    rdx = v4878;

    // 0x141a73f77: mov rax, r10
    rax = v4878;

    // 0x141a73fa6: mov r10, r14
    r10 = v4814;

    // 0x141a73fb0: mov rdx, r10
    rdx = v4949;

    // 0x141a73fb7: mov r11, r10
    r11 = v4949;

    // 0x141a73fc2: shr r11, cl
    r11 = v4966;

    // 0x141a74000: mov rdi, r14
    rdi = v4814;

    // 0x141a7400a: mov rdx, rdi
    rdx = v5055;

    // 0x141a74011: mov r10, rdi
    r10 = v5055;

    // 0x141a74046: mov r11, rdx
    r11 = v5129;

    // 0x141a74058: mov r10, r14
    r10 = v4814;

    // 0x141a74067: mov rdx, r10
    rdx = v5171;

    // 0x141a7406e: mov rdi, r10
    rdi = v5171;

    // 0x141a74086: mov rax, qword ptr [rsp + 0x50]
    rax = v4146;

    // 0x141a7408b: or rax, r9
    rax = v5222;

    // 0x141a7408e: mov rcx, rax
    rcx = v5224;

    // 0x141a74096: mov rax, qword ptr [rsp + 0x20]
    rax = v4560;

    // 0x141a7409b: or rax, qword ptr [rsp + 0x28]
    rax = v4014;

    // 0x141a740a0: or rax, rcx
    rax = t110;

    // 0x141a740a3: mov rdx, rax
    rdx = v5253;

    // 0x141a740ab: mov rax, qword ptr [rbp + 0x170]
    rax = v2049;

    // 0x141a740b2: mov rcx, qword ptr [rbp + 0x198]
    rcx = v2729;

    // 0x141a740b9: sub rax, rcx
    rax = t111;

    // 0x141a740bc: mov r9, qword ptr [rsp + 8]
    r9 = v3226;

    // 0x141a740c1: mov rsi, r9
    rsi = v5285;

    // 0x141a740c4: mov rbx, qword ptr [rsp + 0xb8]
    rbx = v3608;

    // 0x141a740cc: or rsi, rbx
    rsi = v5289;

    // 0x141a740cf: or rsi, r11
    rsi = v5136;

    // 0x141a740d2: or rsi, rdx
    rsi = v5260;

    // 0x141a740d5: imul rsi, rax
    rsi = t112;

    // 0x141a740f3: add rsi, rcx
    rsi = t113;

    // 0x141a740f6: mov r11, qword ptr [rbp]
    r11 = v2710;

    // 0x141a740fa: mov r8, qword ptr [rbp + 0xc0]
    r8 = v2390;

    // 0x141a7411d: mov rbp, r11
    rbp = v5345;

    // 0x141a74125: mov r15, qword ptr [rsp + 0x30]
    r15 = v2837;

    // 0x141a7414c: add r15, r10
    r15 = v5393;

    // 0x141a7414f: add r9, rdx
    r9 = v5360;

    // 0x141a7415a: add rdx, r12
    rdx = t114;

    // 0x141a7416a: imul r9, qword ptr [rsp + 0x28]
    r9 = v5485;

    // 0x141a74178: sub rdx, r9
    rdx = t115;

    // 0x141a74180: add r9, r10
    r9 = v5493;

    // 0x141a74189: sub rdi, r13
    rdi = v5215;

    // 0x141a74194: sub rdi, qword ptr [rsp + 0xa8]
    rdi = t116;

    // 0x141a7419c: mov rcx, qword ptr [rsp + 0xa0]
    rcx = v4575;

    // 0x141a741a4: sub rdi, rcx
    rdi = v5575;

    // 0x141a741a7: mov rdx, qword ptr [rsp + 0x90]
    rdx = v5020;

    // 0x141a741af: sub rdi, rdx
    rdi = v5585;

    // 0x141a741bc: add r9, rdi
    r9 = t117;

    // 0x141a741bf: add r13, r11
    r13 = v5345;

    // 0x141a741c2: add r13, qword ptr [rsp + 0x10]
    r13 = t118;

    // 0x141a741c7: add r13, rcx
    r13 = v5621;

    // 0x141a741ca: add r13, rdx
    r13 = v5629;

    // 0x141a741d7: add rcx, r13
    rcx = t119;

    // 0x141a741da: mov rdx, qword ptr [rsp + 0x38]
    rdx = v5129;

    // 0x141a741e3: add rcx, r9
    rcx = v5647;

    // 0x141a741e6: mov r10, rcx
    r10 = v5661;

    // 0x141a741ee: mov cl, byte ptr [rsp + 7]
    rcx = t120;

    // 0x141a741f2: not cl
    rcx = t121;

    // 0x141a741fa: or rdi, qword ptr [rsp + 0xc0]
    rdi = v3742;

    // 0x141a74202: or rdi, qword ptr [rsp + 0x20]
    rdi = v4560;

    // 0x141a74207: or rdi, rdx
    rdi = v5655;

    // 0x141a7420a: or rdi, qword ptr [rsp + 0x70]
    rdi = v5224;

    // 0x141a74219: imul r9, rdi
    r9 = t122;

    // 0x141a74227: add r13, r9
    r13 = t123;

    // 0x141a74234: mov r15, qword ptr [rsp + 8]
    r15 = v3226;

    // 0x141a7423d: mov r8, qword ptr [rsp + 0x40]
    r8 = v2673;

    // 0x141a74245: imul r13, qword ptr [r8 + 0xa8]
    r13 = t124;

    // 0x141a74262: mov r11, qword ptr [rsp + 0xd8]
    r11 = v3381;

    // 0x141a74272: mov rcx, qword ptr [rsp + 0xc8]
    rcx = v3591;

    // 0x141a7427d: mov r11, rcx
    r11 = v5792;

    // 0x141a74280: or r11, qword ptr [rsp + 0x78]
    r11 = t125;

    // 0x141a74295: mov r15, qword ptr [r8 + 0xf0]
    r15 = v2406;

    // 0x141a7429c: add r15, r13
    r15 = v5810;

    // 0x141a7429f: imul r11, r15
    r11 = t126;

    // 0x141a742a6: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5318;

    // 0x141a742ae: add rcx, r11
    rcx = t127;

    // 0x141a742b1: sub rax, r11
    rax = t128;

    // 0x141a742b8: add rax, rcx
    rax = v5838;

    // 0x141a742cc: imul rax, rdi
    rax = t129;

    // 0x141a742da: add r15, rax
    r15 = t130;

    // 0x141a742dd: imul r15, qword ptr [r8 + 0x120]
    r15 = t131;

    // 0x141a742ef: add rax, r12
    rax = v5897;

    // 0x141a742f2: mov rdx, rbx
    rdx = v5289;

    // 0x141a742fe: sub r12, rax
    r12 = v5766;

    // 0x141a7430b: add rbx, r12
    rbx = v5932;

    // 0x141a7430e: mov rcx, qword ptr [rsp + 0x28]
    rcx = v4014;

    // 0x141a74313: imul rbx, rcx
    rbx = v5934;

    // 0x141a74327: imul r13, qword ptr [rsp + 0x50]
    r13 = t132;

    // 0x141a7432d: sub r12, r13
    r12 = t133;

    // 0x141a7433a: add r10, r12
    r10 = t134;

    // 0x141a74351: sub r14, qword ptr [rsp + 0x58]
    r14 = v5372;

    // 0x141a74360: mov r11, rsi
    r11 = v6022;

    // 0x141a74363: mov rax, qword ptr [rsp + 0x60]
    rax = v5448;

    // 0x141a7436b: mov r15, rdx
    r15 = v5907;

    // 0x141a74372: add rax, r11
    rax = v6026;

    // 0x141a74375: sub r14, r11
    r14 = v6014;

    // 0x141a74385: imul r11, rcx
    r11 = v6060;

    // 0x141a7438f: mov rdi, qword ptr [rsp + 0x98]
    rdi = v4735;

    // 0x141a7439b: add r11, r14
    r11 = v6080;

    // 0x141a743ae: mov rax, qword ptr [rsp + 0x38]
    rax = v5129;

    // 0x141a743b7: add rdx, rsi
    rdx = v6112;

    // 0x141a743cb: mov rsi, rdx
    rsi = v6145;

    // 0x141a743ce: mov r14, qword ptr [rsp + 0x48]
    r14 = v4814;

    // 0x141a743da: add r14, rsi
    r14 = v6149;

    // 0x141a743ea: mov r15, rcx
    r15 = v5942;

    // 0x141a743ed: imul r11, rcx
    r11 = v6173;

    // 0x141a743f4: add r11, rsi
    r11 = v6183;

    // 0x141a743fe: add r11, r14
    r11 = v6187;

    // 0x141a74404: mov rsi, rax
    rsi = v6120;

    // 0x141a7440b: add rdx, r11
    rdx = v6215;

    // 0x141a7441f: add rdx, qword ptr [rsp + 0x18]
    rdx = t135;

    // 0x141a74428: mov r11, rdi
    r11 = v6088;

    // 0x141a7442b: mov rax, qword ptr [rsp + 0x30]
    rax = v5497;

    // 0x141a74430: add rax, rdx
    rax = v6272;

    // 0x141a74433: sub rbp, rdx
    rbp = v5551;

    // 0x141a74447: mov rdi, rsi
    rdi = v6231;

    // 0x141a7444a: add rdx, rax
    rdx = v6274;

    // 0x141a7445e: mov rdx, qword ptr [rsp + 0xe0]
    rdx = v2962;

    // 0x141a74469: imul rcx, r15
    rcx = v6329;

    // 0x141a74472: mov rsi, rdx
    rsi = v6341;

    // 0x141a7448c: sub r12, r10
    r12 = v5970;

    // 0x141a74499: add rcx, r12
    rcx = t136;

    // 0x141a744a0: sub r12, rcx
    r12 = v6380;

    // 0x141a744ad: add r12, rax
    r12 = t137;

    // 0x141a744b4: add r9, qword ptr [rsp + 0x88]
    r9 = v5347;

    // 0x141a744bc: add r9, qword ptr [rsp + 8]
    r9 = v6424;

    // 0x141a744c4: add r9, r13
    r9 = t138;

    // 0x141a744c7: add r9, r10
    r9 = v6448;

    // 0x141a744ca: add r9, rcx
    r9 = v6456;

    // 0x141a744cd: add r9, r12
    r9 = v6464;

    // 0x141a744da: add rax, r9
    rax = t139;

    // 0x141a744dd: add rax, qword ptr [rsp + 0x10]
    rax = t140;

    // 0x141a744e2: mov r12, r8
    r12 = v5747;

    // 0x141a744ec: pop rbp
    rbp = v2057;

    // 0x1418a2372: mov rbp, rsp
    rbp = v6513;

    // 0x1418a237c: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1418a2384: mov rdi, qword ptr [r12 + 0x120]
    rdi = v5893;

    // 0x1418a2393: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v6361;

    // 0x1418a23a5: mov rax, rcx
    rax = v6535;

    // 0x1418a23a8: and rax, r10
    rax = t141;

    // 0x1418a23ab: lea rdx, [rcx + 0x30]
    rdx = t142;

    // 0x1418a23af: and rdx, r10
    rdx = t143;

    // 0x1418a23b2: mov r13, rcx
    r13 = v6535;

    // 0x1418a23b5: shr r13, 0x25
    r13 = t144;

    // 0x1418a23bc: mov esi, r13d
    rsi = t145;

    // 0x1418a23bf: adc esi, 0
    rsi = t146;

    // 0x1418a23c2: shl rsi, 0x25
    rsi = t147;

    // 0x1418a23c6: or rsi, rdx
    rsi = t148;

    // 0x1418a23d6: seta dl
    rdx = t149;

    // 0x1418a240c: mov rdx, r9
    rdx = v6670;

    // 0x1418a240f: sub rdx, rsi
    rdx = t150;

    // 0x1418a2433: imul rdx, rdi
    rdx = t151;

    // 0x1418a243e: mov r11, rdx
    r11 = v6716;

    // 0x1418a2441: shr r11, 0x25
    r11 = t152;

    // 0x1418a2445: add rdx, 0x14
    rdx = t153;

    // 0x1418a2449: and rdx, r10
    rdx = t154;

    // 0x1418a2450: adc r11d, 0
    r11 = t155;

    // 0x1418a2454: shl r11, 0x25
    r11 = t156;

    // 0x1418a2458: or r11, rdx
    r11 = t157;

    // 0x1418a245b: mov rdx, r9
    rdx = v6670;

    // 0x1418a245e: sub rdx, r11
    rdx = t158;

    // 0x1418a2469: add rcx, 0x38
    rcx = t159;

    // 0x1418a246d: and rcx, r10
    rcx = t160;

    // 0x1418a2474: adc r13d, 0
    r13 = t161;

    // 0x1418a2478: shl r13, 0x25
    r13 = t162;

    // 0x1418a247c: or r13, rcx
    r13 = t163;

    // 0x1418a248c: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1418a2494: mov rcx, r9
    rcx = v6670;

    // 0x1418a249a: mov rdx, rcx
    rdx = v6870;

    // 0x1418a24b4: add r14, r8
    r14 = v6902;

    // 0x1418a24e9: add r8, rdx
    r8 = v6960;

    // 0x1418a24f3: mov rcx, r9
    rcx = v6670;

    // 0x1418a24f6: sub rcx, r13
    rcx = t164;

    // 0x1418a2501: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v5760;

    // 0x1418a251a: imul r8, rcx
    r8 = t165;

    // 0x1418a2525: mov rdx, r8
    rdx = v7038;

    // 0x1418a2528: shr rdx, 0x25
    rdx = t166;

    // 0x1418a252c: lea rcx, [r8 + 8]
    rcx = t167;

    // 0x1418a2530: and rcx, r10
    rcx = t168;

    // 0x1418a2537: adc edx, 0
    rdx = t169;

    // 0x1418a253a: shl rdx, 0x25
    rdx = t170;

    // 0x1418a253e: or rdx, rcx
    rdx = t171;

    // 0x1418a2548: sub r9, rdx
    r9 = t172;

    // 0x1418a2574: mov rdi, rax
    rdi = v7158;

    // 0x1418a2577: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v6306;

    // 0x1418a258d: mov r12, r14
    r12 = v7168;

    // 0x1418a2597: mov rdx, r12
    rdx = v7192;

    // 0x1418a25a5: mov r15, r12
    r15 = v7192;

    // 0x1418a25c6: mov rdx, r14
    rdx = v7168;

    // 0x1418a25d0: mov r8, rdx
    r8 = v7272;

    // 0x1418a25d7: mov rdi, rdx
    rdi = v7272;

    // 0x1418a25fd: mov r8, r14
    r8 = v7168;

    // 0x1418a2607: mov rdx, r8
    rdx = v7338;

    // 0x1418a260e: mov r9, r8
    r9 = v7338;

    // 0x1418a2663: mov rdx, r14
    rdx = v7168;

    // 0x1418a266d: mov r8, rdx
    r8 = v7468;

    // 0x1418a2674: mov r9, rdx
    r9 = v7468;

    // 0x1418a2682: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6498;

    // 0x1418a2686: mov r8, qword ptr [rcx]
    r8 = v5669;

    // 0x1418a268d: mov r8, qword ptr [rcx + 8]
    r8 = v2048;

    // 0x1418a2695: mov r8, qword ptr [rcx + 0x30]
    r8 = v2050;

    // 0x1418a269d: mov r8, qword ptr [rcx + 0xe8]
    r8 = v2051;

    // 0x1418a26a8: mov r8, qword ptr [rcx + 0xf0]
    r8 = v5858;

    // 0x1418a26b3: mov r8, qword ptr [rcx + 0x170]
    r8 = v5337;

    // 0x1418a26c1: mov r8, qword ptr [rcx + 0x198]
    r8 = v6126;

    // 0x1418a26cf: mov r10, qword ptr [rcx + 0x1a0]
    r10 = v6237;

    // 0x1418a26d6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6682;

    // 0x1418a2714: mov rdx, r14
    rdx = v7668;

    // 0x1418a271b: mov r8, r14
    r8 = v7668;

    // 0x1418a275d: mov rsi, r10
    rsi = v7594;

    // 0x1418a2760: mov r15, r10
    r15 = v7594;

    // 0x1418a276a: mov rdx, r15
    rdx = v7777;

    // 0x1418a2771: mov r10, r15
    r10 = v7777;

    // 0x1418a277e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6796;

    // 0x1418a2797: mov r8, rsi
    r8 = v7766;

    // 0x1418a279a: mov r12, rsi
    r12 = v7766;

    // 0x1418a27a4: mov rdx, r8
    rdx = v7838;

    // 0x1418a27ab: mov rsi, r8
    rsi = v7838;

    // 0x1418a27d3: mov r8, r12
    r8 = v7829;

    // 0x1418a27dd: mov rdx, r8
    rdx = v7911;

    // 0x1418a27e4: mov r9, r8
    r9 = v7911;

    // 0x1418a27fe: mov r14, rcx
    r14 = v7946;

    // 0x1418a2835: mov r8, r12
    r8 = v7829;

    // 0x1418a283f: mov rdx, r8
    rdx = v8024;

    // 0x1418a2846: mov r9, r8
    r9 = v8024;

    // 0x1418a2885: mov r14, qword ptr [rbp - 0x38]
    r14 = v7402;

    // 0x1418a2899: mov r15, qword ptr [rbp - 0x48]
    r15 = v6550;

    // 0x1418a28a3: mov rax, qword ptr [rbp - 0x20]
    rax = v7008;

    // 0x1418a28b5: mov r10, qword ptr [rbp - 0x68]
    r10 = v7555;

    // 0x1418a28b9: mov r8, r10
    r8 = v8178;

    // 0x1418a28bc: xor r8, rsi
    r8 = t173;

    // 0x1418a28bf: imul r8, rsi
    r8 = t174;

    // 0x1418a28c3: mov rdx, r8
    rdx = v8189;

    // 0x1418a28c6: shr rdx, 0x3c
    rdx = t175;

    // 0x1418a28d1: mov rdi, r8
    rdi = v8189;

    // 0x1418a28d6: shr rdi, cl
    rdi = t176;

    // 0x1418a28d9: mov ecx, edx
    rcx = t177;

    // 0x1418a28db: shr rdi, cl
    rdi = t178;

    // 0x1418a28de: xor rdi, r8
    rdi = t179;

    // 0x1418a28e1: imul rdi, rsi
    rdi = t180;

    // 0x1418a28ef: mov r9, r10
    r9 = v8178;

    // 0x1418a28f2: xor r9, r8
    r9 = t181;

    // 0x1418a28f5: imul r9, r8
    r9 = t182;

    // 0x1418a28f9: mov rdx, r9
    rdx = v8262;

    // 0x1418a28fc: shr rdx, 0x3c
    rdx = t183;

    // 0x1418a2900: mov rsi, r9
    rsi = v8262;

    // 0x1418a2905: shr rsi, cl
    rsi = t184;

    // 0x1418a2908: mov ecx, edx
    rcx = t185;

    // 0x1418a290a: shr rsi, cl
    rsi = t186;

    // 0x1418a290d: xor rsi, r9
    rsi = t187;

    // 0x1418a2910: imul rsi, r8
    rsi = t188;

    // 0x1418a2914: xor rdi, rsi
    rdi = t189;

    // 0x1418a2921: xor r9, rdi
    r9 = t190;

    // 0x1418a292e: mov r8, r10
    r8 = v8178;

    // 0x1418a2931: mov r11, r10
    r11 = v8178;

    // 0x1418a2934: xor r8, rdi
    r8 = t191;

    // 0x1418a2937: imul r8, rdi
    r8 = t192;

    // 0x1418a293b: mov rdx, r8
    rdx = v8336;

    // 0x1418a293e: shr rdx, 0x3c
    rdx = t193;

    // 0x1418a2942: mov r10, r8
    r10 = v8336;

    // 0x1418a2947: shr r10, cl
    r10 = t194;

    // 0x1418a294a: mov ecx, edx
    rcx = t195;

    // 0x1418a294c: shr r10, cl
    r10 = t196;

    // 0x1418a294f: xor r10, r8
    r10 = t197;

    // 0x1418a2952: imul r10, rdi
    r10 = t198;

    // 0x1418a2956: xor r10, rsi
    r10 = t199;

    // 0x1418a2963: xor rcx, r10
    rcx = t200;

    // 0x1418a297c: mov r13, r14
    r13 = v8138;

    // 0x1418a297f: sub rdi, r14
    rdi = v8419;

    // 0x1418a2982: imul rdi, rdx
    rdi = v8423;

    // 0x1418a2986: or rcx, r9
    rcx = t201;

    // 0x1418a2989: sete r8b
    r8 = t202;

    // 0x1418a2997: mov r10, r11
    r10 = v8327;

    // 0x1418a299a: mov r14, r11
    r14 = v8327;

    // 0x1418a299d: xor r10, r9
    r10 = t203;

    // 0x1418a29a0: imul r10, r9
    r10 = t204;

    // 0x1418a29a4: mov rdx, r10
    rdx = v8457;

    // 0x1418a29a7: shr rdx, 0x3c
    rdx = t205;

    // 0x1418a29ab: mov r11, r10
    r11 = v8457;

    // 0x1418a29b0: shr r11, cl
    r11 = t206;

    // 0x1418a29b3: mov ecx, edx
    rcx = t207;

    // 0x1418a29b5: shr r11, cl
    r11 = t208;

    // 0x1418a29b8: xor r11, r10
    r11 = t209;

    // 0x1418a29bb: imul r11, r9
    r11 = t210;

    // 0x1418a29bf: and bl, r8b
    rbx = t211;

    // 0x1418a29c2: xor r11, rsi
    r11 = t212;

    // 0x1418a29d4: sete dl
    rdx = t213;

    // 0x1418a29d7: mov r10, rdx
    r10 = v8533;

    // 0x1418a29da: movzx ebx, bl
    rbx = t214;

    // 0x1418a29e7: mov r9, r14
    r9 = v8448;

    // 0x1418a29ea: xor r9, r8
    r9 = t215;

    // 0x1418a29ed: imul r9, r8
    r9 = t216;

    // 0x1418a29f1: mov rdx, r9
    rdx = v8552;

    // 0x1418a29f4: shr rdx, 0x3c
    rdx = t217;

    // 0x1418a29f8: mov r11, r9
    r11 = v8552;

    // 0x1418a29fd: shr r11, cl
    r11 = t218;

    // 0x1418a2a00: mov ecx, edx
    rcx = t219;

    // 0x1418a2a02: shr r11, cl
    r11 = t220;

    // 0x1418a2a05: and r10d, ebx
    r10 = t221;

    // 0x1418a2a0c: xor r11, r9
    r11 = t222;

    // 0x1418a2a0f: imul r11, r8
    r11 = t223;

    // 0x1418a2a13: xor r11, rsi
    r11 = t224;

    // 0x1418a2a1d: add rdi, r13
    rdi = v8431;

    // 0x1418a2a20: mov rax, r11
    rax = v8616;

    // 0x1418a2a23: sub rax, rdi
    rax = t225;

    // 0x1418a2a30: add rcx, rax
    rcx = t226;

    // 0x1418a2a33: imul rcx, r10
    rcx = t227;

    // 0x1418a2a37: mov r10, rcx
    r10 = v8662;

    // 0x1418a2a44: mov r14, qword ptr [rbp - 0x60]
    r14 = v7529;

    // 0x1418a2a48: mov r9, r14
    r9 = v8670;

    // 0x1418a2a4b: xor r9, r8
    r9 = t228;

    // 0x1418a2a4e: imul r9, r8
    r9 = t229;

    // 0x1418a2a52: mov rdx, r9
    rdx = v8681;

    // 0x1418a2a55: shr rdx, 0x3c
    rdx = t230;

    // 0x1418a2a60: mov rsi, r9
    rsi = v8681;

    // 0x1418a2a65: shr rsi, cl
    rsi = t231;

    // 0x1418a2a68: mov ecx, edx
    rcx = t232;

    // 0x1418a2a6a: shr rsi, cl
    rsi = t233;

    // 0x1418a2a6d: add r10, rdi
    r10 = t234;

    // 0x1418a2a70: mov r11, r10
    r11 = v8732;

    // 0x1418a2a7d: mov rbx, r14
    rbx = v8670;

    // 0x1418a2a80: xor rbx, r10
    rbx = t235;

    // 0x1418a2a83: imul rbx, r10
    rbx = t236;

    // 0x1418a2a87: mov rdx, rbx
    rdx = v8753;

    // 0x1418a2a8a: shr rdx, 0x3c
    rdx = t237;

    // 0x1418a2a8e: mov rdi, rbx
    rdi = v8753;

    // 0x1418a2a93: shr rdi, cl
    rdi = t238;

    // 0x1418a2a96: mov ecx, edx
    rcx = t239;

    // 0x1418a2a98: shr rdi, cl
    rdi = t240;

    // 0x1418a2a9b: xor rsi, r9
    rsi = t241;

    // 0x1418a2a9e: imul rsi, r8
    rsi = t242;

    // 0x1418a2aa2: xor rdi, rbx
    rdi = t243;

    // 0x1418a2aa5: imul rdi, r10
    rdi = t244;

    // 0x1418a2aa9: xor rsi, rdi
    rsi = t245;

    // 0x1418a2ab6: mov r9, r14
    r9 = v8670;

    // 0x1418a2ab9: xor r9, r8
    r9 = t246;

    // 0x1418a2abc: imul r9, r8
    r9 = t247;

    // 0x1418a2ac0: mov rdx, r9
    rdx = v8827;

    // 0x1418a2ac3: shr rdx, 0x3c
    rdx = t248;

    // 0x1418a2ac7: mov r10, r9
    r10 = v8827;

    // 0x1418a2acc: shr r10, cl
    r10 = t249;

    // 0x1418a2acf: mov ecx, edx
    rcx = t250;

    // 0x1418a2ad1: shr r10, cl
    r10 = t251;

    // 0x1418a2ade: xor rcx, rsi
    rcx = t252;

    // 0x1418a2ae1: xor r10, r9
    r10 = t253;

    // 0x1418a2ae4: imul r10, r8
    r10 = t254;

    // 0x1418a2ae8: xor r10, rdi
    r10 = t255;

    // 0x1418a2af5: xor rdx, r10
    rdx = t256;

    // 0x1418a2af8: mov r8, rdx
    r8 = v8890;

    // 0x1418a2afb: mov rsi, r15
    rsi = v8151;

    // 0x1418a2b08: mov r10b, byte ptr [rbp - 0x18]
    r10 = t257;

    // 0x1418a2b19: sub rsi, r11
    rsi = t258;

    // 0x1418a2b1c: mov r15, r11
    r15 = v8740;

    // 0x1418a2b26: imul rsi, rdx
    rsi = v8927;

    // 0x1418a2b2a: mov r13, rsi
    r13 = v8950;

    // 0x1418a2b31: or r8, rcx
    r8 = t259;

    // 0x1418a2b3b: sete bl
    rbx = t260;

    // 0x1418a2b48: mov r8, r14
    r8 = v8670;

    // 0x1418a2b4b: xor r8, rsi
    r8 = t261;

    // 0x1418a2b4e: imul r8, rsi
    r8 = t262;

    // 0x1418a2b52: mov rdx, r8
    rdx = v8998;

    // 0x1418a2b55: shr rdx, 0x3c
    rdx = t263;

    // 0x1418a2b59: mov r9, r8
    r9 = v8998;

    // 0x1418a2b5e: shr r9, cl
    r9 = t264;

    // 0x1418a2b61: mov ecx, edx
    rcx = t265;

    // 0x1418a2b63: shr r9, cl
    r9 = t266;

    // 0x1418a2b66: xor r9, r8
    r9 = t267;

    // 0x1418a2b69: imul r9, rsi
    r9 = t268;

    // 0x1418a2b6d: and bl, r10b
    rbx = t269;

    // 0x1418a2b70: xor r9, rdi
    r9 = t270;

    // 0x1418a2b7f: xor rdx, r9
    rdx = t271;

    // 0x1418a2b89: sete cl
    rcx = t272;

    // 0x1418a2b8c: mov r9, rcx
    r9 = v9084;

    // 0x1418a2b99: mov r8, r14
    r8 = v8670;

    // 0x1418a2b9c: xor r8, rsi
    r8 = t273;

    // 0x1418a2b9f: imul r8, rsi
    r8 = t274;

    // 0x1418a2ba3: mov rdx, r8
    rdx = v9099;

    // 0x1418a2ba6: shr rdx, 0x3c
    rdx = t275;

    // 0x1418a2baa: mov r11, r8
    r11 = v9099;

    // 0x1418a2baf: shr r11, cl
    r11 = t276;

    // 0x1418a2bb2: mov ecx, edx
    rcx = t277;

    // 0x1418a2bb4: shr r11, cl
    r11 = t278;

    // 0x1418a2bb7: movzx eax, bl
    rax = t279;

    // 0x1418a2bba: and r9d, eax
    r9 = t280;

    // 0x1418a2bbd: mov r10, r9
    r10 = v9138;

    // 0x1418a2bc4: xor r11, r8
    r11 = t281;

    // 0x1418a2bc7: imul r11, rsi
    r11 = t282;

    // 0x1418a2bcb: xor r11, rdi
    r11 = t283;

    // 0x1418a2bd5: mov rax, r11
    rax = v9169;

    // 0x1418a2bd8: sub rax, r15
    rax = t284;

    // 0x1418a2bdb: mov r14, r15
    r14 = v8935;

    // 0x1418a2be2: sub rax, r13
    rax = t285;

    // 0x1418a2bef: add r13, rax
    r13 = t286;

    // 0x1418a2bfc: mov r11, r12
    r11 = v7829;

    // 0x1418a2bff: mov r8, r12
    r8 = v7829;

    // 0x1418a2c09: mov rdx, r8
    rdx = v9241;

    // 0x1418a2c10: mov r15, qword ptr [rbp - 0x48]
    r15 = v6550;

    // 0x1418a2c1b: mov rsi, r8
    rsi = v9241;

    // 0x1418a2c39: mov r8, r12
    r8 = v7829;

    // 0x1418a2c43: mov rdx, r8
    rdx = v9315;

    // 0x1418a2c4a: mov r9, r8
    r9 = v9315;

    // 0x1418a2c78: mov rdi, r12
    rdi = v7829;

    // 0x1418a2c82: mov rdx, rdi
    rdx = v9386;

    // 0x1418a2c89: mov rbx, rdi
    rbx = v9386;

    // 0x1418a2cad: imul r13, r10
    r13 = t287;

    // 0x1418a2cb1: mov r10b, byte ptr [rbp - 0x30]
    r10 = t288;

    // 0x1418a2cb5: mov edx, r10d
    rdx = t289;

    // 0x1418a2cb8: and dl, r15b
    rdx = t290;

    // 0x1418a2cbb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8950;

    // 0x1418a2cbf: add rsi, r13
    rsi = t291;

    // 0x1418a2cc2: add rsi, r14
    rsi = t292;

    // 0x1418a2ccf: sub rdi, rsi
    rdi = t293;

    // 0x1418a2cfb: mov rdx, r12
    rdx = v9536;

    // 0x1418a2d02: mov r15, r12
    r15 = v9536;

    // 0x1418a2d36: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6910;

    // 0x1418a2d56: mov r8, r11
    r8 = v9628;

    // 0x1418a2d5d: mov r12, r11
    r12 = v9628;

    // 0x1418a2d7b: mov rax, r12
    rax = v9681;

    // 0x1418a2d7e: sub rax, qword ptr [rbp - 0x80]
    rax = t294;

    // 0x1418a2d82: sub rax, qword ptr [rbp - 0x28]
    rax = t295;

    // 0x1418a2d86: sub rax, r13
    rax = t296;

    // 0x1418a2d89: sub rax, rdi
    rax = v9706;

    // 0x1418a2d96: add rcx, rax
    rcx = t297;

    // 0x1418a2d99: add rsi, qword ptr [rbp - 0x78]
    rsi = t298;

    // 0x1418a2d9d: add rsi, rdi
    rsi = v9732;

    // 0x1418a2daa: add rax, rsi
    rax = t299;

    // 0x1418a2db1: add rax, rcx
    rax = v9750;

    // 0x1418a2dc2: mov rax, qword ptr [rbp - 0x48]
    rax = v6550;

    // 0x1418a2dd1: mov rsi, r15
    rsi = v9615;

    // 0x1418a2dd7: mov rax, qword ptr [rbp - 0x50]
    rax = v7516;

    // 0x1418a2ddb: sub rax, rsi
    rax = v9818;

    // 0x1418a2de8: mov r8, qword ptr [rbp - 0x10]
    r8 = v9490;

    // 0x1418a2e00: or r9, r14
    r9 = v9663;

    // 0x1418a2e03: or r9, qword ptr [rbp - 0x18]
    r9 = v9138;

    // 0x1418a2e07: imul rax, r9
    rax = t300;

    // 0x1418a2e0b: add rax, rsi
    rax = v9886;

    // 0x1418a2e12: mov rax, qword ptr [rbp - 0x60]
    rax = v7529;

    // 0x1418a2e16: sub rax, rdx
    rax = t301;

    // 0x1418a2e23: add rsi, rax
    rsi = t302;

    // 0x1418a2e33: imul rsi, r9
    rsi = t303;

    // 0x1418a2e37: add r13, rsi
    r13 = t304;

    // 0x1418a2e3a: or r14, r8
    r14 = v9839;

    // 0x1418a2e3d: mov rax, qword ptr [rbp - 0x90]
    rax = v9066;

    // 0x1418a2e44: or rax, qword ptr [rbp - 0x98]
    rax = t305;

    // 0x1418a2e4b: setne bl
    rbx = t306;

    // 0x1418a2e4e: or bl, dil
    rbx = t306;

    // 0x1418a2e51: and bl, r10b
    rbx = t307;

    // 0x1418a2e54: movzx r8d, bl
    r8 = t308;

    // 0x1418a2e58: or r8, r14
    r8 = v9985;

    // 0x1418a2e65: imul rdx, qword ptr [rbp - 0x108]
    rdx = t309;

    // 0x1418a2e6d: imul rdx, r8
    rdx = t310;

    // 0x1418a2e71: add rdx, qword ptr [rbp - 0x110]
    rdx = t311;

    // 0x1418a2e78: mov rsi, r15
    rsi = v9615;

    // 0x1418a2e9d: or r15, rsi
    r15 = v10057;

    // 0x1418a2ea0: mov rax, qword ptr [rbp - 0x58]
    rax = v7542;

    // 0x1418a2ea4: sub rax, r15
    rax = v10071;

    // 0x1418a2ea7: imul rax, r9
    rax = t312;

    // 0x1418a2eab: add rax, r15
    rax = v10081;

    // 0x1418a2ebc: mov r11, qword ptr [rbp - 0x88]
    r11 = v7829;

    // 0x1418a2ed5: mov r15, qword ptr [rbp - 0x68]
    r15 = v7555;

    // 0x1418a2ed9: add r15, r14
    r15 = t313;

    // 0x1418a2ede: mov rax, qword ptr [rbp - 0xa8]
    rax = v8077;

    // 0x1418a2ef6: mov r10, qword ptr [rbp - 0x118]
    r10 = v6979;

    // 0x1418a2f04: mov rax, qword ptr [rbp - 0xc0]
    rax = v8000;

    // 0x1418a2f0d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7639;

    // 0x1418a2f1b: or rcx, qword ptr [rbp - 0xf0]
    rcx = v10163;

    // 0x1418a2f22: or rcx, rax
    rcx = v10170;

    // 0x1418a2f25: mov rax, qword ptr [rbp - 0x20]
    rax = v8406;

    // 0x1418a2f29: or rax, qword ptr [rbp - 0x40]
    rax = t314;

    // 0x1418a2f31: or rcx, rax
    rcx = t315;

    // 0x1418a2f34: mov rax, r15
    rax = v10120;

    // 0x1418a2f37: imul rcx, r15
    rcx = t316;

    // 0x1418a2f3b: sub r14, rcx
    r14 = t317;

    // 0x1418a2f3e: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v7812;

    // 0x1418a2f45: add rbx, r14
    rbx = v10217;

    // 0x1418a2f48: imul rbx, qword ptr [rbp - 0x38]
    rbx = v10227;

    // 0x1418a2f4d: sub rax, rcx
    rax = t318;

    // 0x1418a2f50: sub rax, rbx
    rax = t319;

    // 0x1418a2f53: mov r10, qword ptr [rbp - 0x18]
    r10 = v9138;

    // 0x1418a2f57: or r10, qword ptr [rbp - 0x10]
    r10 = v10255;

    // 0x1418a2f5b: imul rax, r10
    rax = t320;

    // 0x1418a2f5f: mov r10, qword ptr [rbp - 0xf8]
    r10 = v7581;

    // 0x1418a2f6a: add rsi, r14
    rsi = t321;

    // 0x1418a2f6d: add rcx, r11
    rcx = t322;

    // 0x1418a2f70: sub rsi, rbx
    rsi = t323;

    // 0x1418a2f73: add rcx, rbx
    rcx = t324;

    // 0x1418a2f76: sub rsi, rax
    rsi = t325;

    // 0x1418a2f79: add rcx, rax
    rcx = t326;

    // 0x1418a2f81: add rcx, rsi
    rcx = v10314;

    // 0x1418a2f8e: imul rsi, qword ptr [rbp - 0x150]
    rsi = t327;

    // 0x1418a2f96: imul rsi, r8
    rsi = t328;

    // 0x1418a2f9a: add rsi, qword ptr [rbp - 0x148]
    rsi = t329;

    // 0x1418a2fa1: mov rax, qword ptr [rbp - 0x100]
    rax = v7568;

    // 0x1418a2fa8: sub rax, rdi
    rax = v10352;

    // 0x1418a2fab: imul rax, r9
    rax = t330;

    // 0x1418a2faf: add rax, rdi
    rax = v10362;

    // 0x1418a2fc3: mov r9, r10
    r9 = v10268;

    // 0x1418a2fc6: mov r15, r10
    r15 = v10268;

    // 0x1418a2fda: mov r8, qword ptr [rbp - 0x130]
    r8 = v7095;

    // 0x1418a2fe1: mov r11, qword ptr [rbp - 0x128]
    r11 = v7121;

    // 0x1418a2fe8: mov r14, qword ptr [rbp - 0x120]
    r14 = v7242;

    // 0x1418a3004: mov r11, qword ptr [rbp - 0x70]
    r11 = v6498;

    // 0x1418a3008: mov r14, qword ptr [rbp - 0x28]
    r14 = v9762;

    // 0x1418a300f: mov r8, qword ptr [rbp - 0x50]
    r8 = v9890;

    // 0x1418a3022: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10085;

    // 0x1418a3069: mov rdx, rcx
    rdx = v10612;

    // 0x1418a306f: mov r10, qword ptr [rbp - 0xd0]
    r10 = v8118;

    // 0x1418a307a: add rdx, rsi
    rdx = v10605;

    // 0x1418a307d: mov r8, qword ptr [rbp - 0x78]
    r8 = v7503;

    // 0x1418a3081: mov rsi, r8
    rsi = v10638;

    // 0x1418a3084: sub rsi, rdx
    rsi = t331;

    // 0x1418a3087: add rsi, qword ptr [rbp - 0xa0]
    rsi = t332;

    // 0x1418a309b: mov r9, qword ptr [rbp - 0x20]
    r9 = v10186;

    // 0x1418a309f: imul rdi, r9
    rdi = t333;

    // 0x1418a30a3: add rdx, rdi
    rdx = t334;

    // 0x1418a30a6: sub rsi, rdi
    rsi = t335;

    // 0x1418a30b3: add rdi, rsi
    rdi = t336;

    // 0x1418a30b6: mov rax, qword ptr [rbp - 0x18]
    rax = v9138;

    // 0x1418a30ba: imul rdi, rax
    rdi = t337;

    // 0x1418a30be: add rdi, rdx
    rdi = t338;

    // 0x1418a30c1: sub rcx, rdi
    rcx = t339;

    // 0x1418a30c4: mov r15, qword ptr [rbp - 0x30]
    r15 = v9663;

    // 0x1418a30cc: add rcx, rdi
    rcx = v10706;

    // 0x1418a30d6: mov rbx, qword ptr [rbp - 0x140]
    rbx = v6866;

    // 0x1418a30dd: lea rcx, [r8 + rbx]
    rcx = t340;

    // 0x1418a30e1: mov rdi, r8
    rdi = v10638;

    // 0x1418a30ee: mov rsi, rdx
    rsi = v10753;

    // 0x1418a30f1: sub rsi, rcx
    rsi = t341;

    // 0x1418a30f8: add rsi, rcx
    rsi = v10749;

    // 0x1418a3105: sub rcx, rsi
    rcx = t342;

    // 0x1418a3108: imul rcx, r9
    rcx = t343;

    // 0x1418a310c: add rcx, rsi
    rcx = t344;

    // 0x1418a310f: sub rdx, rcx
    rdx = t345;

    // 0x1418a311c: add rsi, rcx
    rsi = t346;

    // 0x1418a3123: add rsi, rdx
    rsi = v10809;

    // 0x1418a3137: add rcx, rdi
    rcx = t347;

    // 0x1418a313a: mov rsi, qword ptr [rbp - 0x138]
    rsi = v7382;

    // 0x1418a3141: lea rdx, [rdi + rsi]
    rdx = t348;

    // 0x1418a3152: sub rsi, rdx
    rsi = t349;

    // 0x1418a3155: imul rsi, r9
    rsi = t350;

    // 0x1418a3159: sub r12, rsi
    r12 = t351;

    // 0x1418a3166: add rdi, r12
    rdi = t352;

    // 0x1418a3169: add rsi, rdx
    rsi = t353;

    // 0x1418a3176: add rdx, rsi
    rdx = t354;

    // 0x1418a317d: add rdx, rdi
    rdx = v10904;

    // 0x1418a3191: add rdx, qword ptr [rbp - 0xc8]
    rdx = t355;

    // 0x1418a3198: imul rdx, qword ptr [rbp - 0x40]
    rdx = t356;

    // 0x1418a319d: add rcx, rdx
    rcx = t357;

    // 0x1418a31bf: add rdx, rcx
    rdx = v10974;

    // 0x1418a31c2: imul rdx, r9
    rdx = t358;

    // 0x1418a31c6: sub rcx, rdx
    rcx = t359;

    // 0x1418a31d3: add rsi, rcx
    rsi = t360;

    // 0x1418a31d6: imul rsi, qword ptr [rbp - 0x38]
    rsi = v10998;

    // 0x1418a31db: sub rcx, rsi
    rcx = t361;

    // 0x1418a31e8: add rdi, rcx
    rdi = t362;

    // 0x1418a31eb: imul rdi, rax
    rdi = t363;

    // 0x1418a31ef: sub rcx, rdi
    rcx = t364;

    // 0x1418a31fc: add r8, rcx
    r8 = t365;

    // 0x1418a3212: sub rcx, r8
    rcx = v11032;

    // 0x1418a3215: add rcx, r9
    rcx = t366;

    // 0x1418a321c: add r10, rbx
    r10 = v10747;

    // 0x1418a321f: add r10, rdx
    r10 = t367;

    // 0x1418a3222: add r10, rsi
    r10 = t368;

    // 0x1418a3225: add r10, rdi
    r10 = t369;

    // 0x1418a3228: add r10, r8
    r10 = v11104;

    // 0x1418a322b: add r10, rcx
    r10 = v11112;

    // 0x1418a3238: add rcx, r10
    rcx = t370;

    // 0x1418a323b: add rcx, r14
    rcx = t371;

    // 0x1418a323e: mov r12, r11
    r12 = v10483;

    // 0x1418a3248: pop rbp
    rbp = v6508;

    // 0x1403a06c4: mov rsp, r12
    rsp = v11146;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10498;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9943;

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
    r9 = v10533;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10326;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10344;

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
    rdx = v10366;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11180;

    // 0x14014ff7b: mov rax, rcx
    rax = v11174;

    // 0x14014ff88: mov r10, rsi
    r10 = v11308;

    // 0x14014ff8b: imul r10, r8
    r10 = t372;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11316;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t373;

    // 0x14014ff96: mov rcx, r10
    rcx = v11316;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t374;

    // 0x14014ff9d: shr rbx, cl
    rbx = t375;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11230;

    // 0x14014ffa3: xor rbx, r10
    rbx = t376;

    // 0x14014ffa6: imul rbx, r8
    rbx = t377;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t378;

    // 0x14014ffad: shl rax, 0x30
    rax = t379;

    // 0x14014ffb1: or rax, r9
    rax = t380;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t381;

    // 0x14014ffc9: neg rcx
    rcx = t382;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t383;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t384;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t385;

    // 0x14014fff8: imul rdx, rbx
    rdx = t386;

    // 0x140150003: sub r9, rdx
    r9 = t387;

    // 0x140150006: mov rdx, rax
    rdx = v11372;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v11435;

    // 0x140097d94: mov rax, rcx
    rax = v11412;

    // 0x140097da1: mov r10, rcx
    r10 = v11412;

    // 0x140097da4: imul r10, rdx
    r10 = t388;

    // 0x140097da8: mov rsi, r10
    rsi = v11493;

    // 0x140097dab: shr rsi, 0x20
    rsi = t389;

    // 0x140097daf: mov rcx, r10
    rcx = v11493;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t390;

    // 0x140097db6: shr rsi, cl
    rsi = t391;

    // 0x140097db9: xor rsi, r10
    rsi = t392;

    // 0x140097dbc: imul rsi, rdx
    rsi = t393;

    // 0x140097dc0: xor rsi, rax
    rsi = t394;

    // 0x140097dcd: imul rax, rsi
    rax = t395;

    // 0x140097ddb: xor rcx, rax
    rcx = t396;

    // 0x140097de8: imul rax, rsi
    rax = t397;

    // 0x140097df6: xor r11, rax
    r11 = t398;

    // 0x140097e03: imul rax, rsi
    rax = t399;

    // 0x140097e11: xor rsi, rax
    rsi = t400;

    // 0x140097e14: mov r10, rcx
    r10 = v11548;

    // 0x140097e1c: mov rax, r10
    rax = v11585;

    // 0x140097e1f: mul r9
    rax = t401;
    rdx = t402;

    // 0x140097e22: div r8
    rax = t403;
    rdx = t404;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t405;
    *(uint8_t*)0x7fff001fee4e = t406;
    *(uint8_t*)0x7fff001fee4d = t407;
    *(uint8_t*)0x7fff001fee4c = t408;
    *(uint8_t*)0x7fff001fee4b = t409;
    *(uint8_t*)0x7fff001fee4a = t410;
    *(uint8_t*)0x7fff001fee49 = t411;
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
    *(uint8_t*)0x7fff001fee77 = t412;
    *(uint8_t*)0x7fff001fee76 = t413;
    *(uint8_t*)0x7fff001fee75 = t414;
    *(uint8_t*)0x7fff001fee74 = t415;
    *(uint8_t*)0x7fff001fee73 = t416;
    *(uint8_t*)0x7fff001fee72 = t417;
    *(uint8_t*)0x7fff001fee71 = t418;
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
    *(uint8_t*)0x7fff001fee97 = t419;
    *(uint8_t*)0x7fff001fee96 = t420;
    *(uint8_t*)0x7fff001fee95 = t421;
    *(uint8_t*)0x7fff001fee94 = t422;
    *(uint8_t*)0x7fff001fee93 = t423;
    *(uint8_t*)0x7fff001fee92 = t424;
    *(uint8_t*)0x7fff001fee91 = t425;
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
    *(uint8_t*)0x7fff001feecf = t426;
    *(uint8_t*)0x7fff001feece = t427;
    *(uint8_t*)0x7fff001feecd = t428;
    *(uint8_t*)0x7fff001feecc = t429;
    *(uint8_t*)0x7fff001feecb = t430;
    *(uint8_t*)0x7fff001feeca = t431;
    *(uint8_t*)0x7fff001feec9 = t432;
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
    *(uint8_t*)0x7fff001fee27 = t433;
    *(uint8_t*)0x7fff001fee26 = t434;
    *(uint8_t*)0x7fff001fee25 = t435;
    *(uint8_t*)0x7fff001fee24 = t436;
    *(uint8_t*)0x7fff001fee23 = t437;
    *(uint8_t*)0x7fff001fee22 = t438;
    *(uint8_t*)0x7fff001fee21 = t439;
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
    *(uint8_t*)0x7fff001fef2f = t440;
    *(uint8_t*)0x7fff001fef2e = t441;
    *(uint8_t*)0x7fff001fef2d = t442;
    *(uint8_t*)0x7fff001fef2c = t443;
    *(uint8_t*)0x7fff001fef2b = t444;
    *(uint8_t*)0x7fff001fef2a = t445;
    *(uint8_t*)0x7fff001fef29 = t446;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t447;
    *(uint8_t*)0x7fff001fef3e = t448;
    *(uint8_t*)0x7fff001fef3d = t449;
    *(uint8_t*)0x7fff001fef3c = t450;
    *(uint8_t*)0x7fff001fef3b = t451;
    *(uint8_t*)0x7fff001fef3a = t452;
    *(uint8_t*)0x7fff001fef39 = t453;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t454;
    *(uint8_t*)0x7fff001fef46 = t455;
    *(uint8_t*)0x7fff001fef45 = t456;
    *(uint8_t*)0x7fff001fef44 = t457;
    *(uint8_t*)0x7fff001fef43 = t458;
    *(uint8_t*)0x7fff001fef42 = t459;
    *(uint8_t*)0x7fff001fef41 = t460;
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
    *(uint8_t*)0x7fff001fef67 = t461;
    *(uint8_t*)0x7fff001fef66 = t462;
    *(uint8_t*)0x7fff001fef65 = t463;
    *(uint8_t*)0x7fff001fef64 = t464;
    *(uint8_t*)0x7fff001fef63 = t465;
    *(uint8_t*)0x7fff001fef62 = t466;
    *(uint8_t*)0x7fff001fef61 = t467;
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
    *(uint8_t*)0x7fff001fef97 = t468;
    *(uint8_t*)0x7fff001fef96 = t469;
    *(uint8_t*)0x7fff001fef95 = t470;
    *(uint8_t*)0x7fff001fef94 = t471;
    *(uint8_t*)0x7fff001fef93 = t472;
    *(uint8_t*)0x7fff001fef92 = t473;
    *(uint8_t*)0x7fff001fef91 = t474;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t475;
    *(uint8_t*)0x7fff001fef9e = t476;
    *(uint8_t*)0x7fff001fef9d = t477;
    *(uint8_t*)0x7fff001fef9c = t478;
    *(uint8_t*)0x7fff001fef9b = t479;
    *(uint8_t*)0x7fff001fef9a = t480;
    *(uint8_t*)0x7fff001fef99 = t481;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t482;
    *(uint8_t*)0x7fff001fefb6 = t483;
    *(uint8_t*)0x7fff001fefb5 = t484;
    *(uint8_t*)0x7fff001fefb4 = t485;
    *(uint8_t*)0x7fff001fefb3 = t486;
    *(uint8_t*)0x7fff001fefb2 = t487;
    *(uint8_t*)0x7fff001fefb1 = t488;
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

    // 0x140457533: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142375842: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142375850: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142375862: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x142375874: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x142375889: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x141a738a2: push rbp
    *(uint8_t*)0x7fff001fee37 = t461;
    *(uint8_t*)0x7fff001fee36 = t462;
    *(uint8_t*)0x7fff001fee35 = t463;
    *(uint8_t*)0x7fff001fee34 = t464;
    *(uint8_t*)0x7fff001fee33 = t465;
    *(uint8_t*)0x7fff001fee32 = t466;
    *(uint8_t*)0x7fff001fee31 = t467;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a7392a: mov qword ptr [rsp + 0xe0], r11
    *(uint8_t*)0x7fff001fee2d = 0x66;
    *(uint8_t*)0x7fff001fee2c = 0x3e;
    *(uint8_t*)0x7fff001fee2b = 0x28;
    *(uint8_t*)0x7fff001fee2a = 0x26;
    *(uint8_t*)0x7fff001fee29 = 0xbb;
    *(uint64_t*)0x7fff001fee28 = v2962;

    // 0x141a73a01: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x49b5fbcb83957504;

    // 0x141a73a0e: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed50 = v3226;

    // 0x141a73a8a: mov qword ptr [rsp + 0xd8], rcx
    *(uint64_t*)0x7fff001fee20 = v3381;

    // 0x141a73ad7: mov qword ptr [rsp + 0xd0], rsi
    *(uint64_t*)0x7fff001fee18 = v3472;

    // 0x141a73af4: mov qword ptr [rsp + 0x30], r15
    *(uint64_t*)0x7fff001fed78 = v2837;

    // 0x141a73b2a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb92227fa75625380;

    // 0x141a73b31: mov qword ptr [rsp + 0xc8], rsi
    *(uint64_t*)0x7fff001fee10 = v3591;

    // 0x141a73b46: mov qword ptr [rsp + 0xb8], rcx
    *(uint64_t*)0x7fff001fee00 = v3608;

    // 0x141a73b80: mov qword ptr [rsp + 0x18], rbx
    *(uint64_t*)0x7fff001fed60 = v3683;

    // 0x141a73ba8: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x66e2bd653a1fd7f;

    // 0x141a73bae: mov qword ptr [rsp + 0xc0], rdx
    *(uint64_t*)0x7fff001fee08 = v3742;

    // 0x141a73bc2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x66e2bd653a1fd80;

    // 0x141a73bd0: mov qword ptr [rsp + 0x40], r12
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x141a73c04: mov ecx, esi
    *(bytes<0>*)<sym> = t489;

    // 0x141a73c2f: mov ecx, esi
    *(bytes<0>*)<sym> = t490;

    // 0x141a73c65: mov ecx, esi
    *(bytes<0>*)<sym> = t491;

    // 0x141a73c94: mov qword ptr [rsp + 0x28], r9
    *(uint64_t*)0x7fff001fed70 = v4014;

    // 0x141a73cd7: mov ecx, esi
    *(bytes<0>*)<sym> = t492;

    // 0x141a73cf3: cmp r14, rcx
    *(bytes<0>*)<sym> = t493;

    // 0x141a73cff: movzx ecx, bl
    *(bytes<0>*)<sym> = t494;
    *(bytes<0>*)<sym> = t495;

    // 0x141a73d02: and esi, ecx
    *(bytes<0>*)<sym> = t496;

    // 0x141a73d07: mov qword ptr [rsp + 0x50], rsi
    *(uint8_t*)0x7fff001fed9f = t497;
    *(uint8_t*)0x7fff001fed9e = t498;
    *(uint8_t*)0x7fff001fed9d = t499;
    *(uint8_t*)0x7fff001fed9c = t500;
    *(uint8_t*)0x7fff001fed9b = t501;
    *(uint8_t*)0x7fff001fed9a = t502;
    *(uint8_t*)0x7fff001fed99 = t503;
    *(uint64_t*)0x7fff001fed98 = v4146;

    // 0x141a73d2c: mov ecx, esi
    *(bytes<0>*)<sym> = t504;

    // 0x141a73d62: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd7716373087e4c74;

    // 0x141a73da2: mov ecx, edx
    *(bytes<0>*)<sym> = t505;

    // 0x141a73dab: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fed5f = t506;
    *(uint8_t*)0x7fff001fed5e = t507;
    *(uint8_t*)0x7fff001fed5d = t508;
    *(uint8_t*)0x7fff001fed5c = t509;
    *(uint8_t*)0x7fff001fed5b = t510;
    *(uint8_t*)0x7fff001fed5a = t511;
    *(uint8_t*)0x7fff001fed59 = t512;
    *(uint64_t*)0x7fff001fed58 = v4341;

    // 0x141a73db3: mov qword ptr [rsp + 0xa8], r10
    *(uint8_t*)0x7fff001fedf7 = t513;
    *(uint8_t*)0x7fff001fedf6 = t514;
    *(uint8_t*)0x7fff001fedf5 = t515;
    *(uint8_t*)0x7fff001fedf4 = t516;
    *(uint8_t*)0x7fff001fedf3 = t517;
    *(uint8_t*)0x7fff001fedf2 = t518;
    *(uint8_t*)0x7fff001fedf1 = t519;
    *(uint64_t*)0x7fff001fedf0 = v4259;

    // 0x141a73dbb: mov qword ptr [rsp + 0xb0], r14
    *(uint64_t*)0x7fff001fedf8 = v4235;

    // 0x141a73e01: mov ecx, edx
    *(bytes<0>*)<sym> = t520;

    // 0x141a73e41: mov ecx, edx
    *(bytes<0>*)<sym> = t521;

    // 0x141a73e63: mov qword ptr [rsp + 0x20], rdx
    *(uint64_t*)0x7fff001fed68 = v4560;

    // 0x141a73e6f: mov qword ptr [rsp + 0xa0], r11
    *(uint64_t*)0x7fff001fede8 = v4575;

    // 0x141a73ea1: mov ecx, edx
    *(bytes<0>*)<sym> = t522;

    // 0x141a73ebf: cmp r10, rcx
    *(bytes<0>*)<sym> = t523;

    // 0x141a73ee9: mov ecx, edx
    *(bytes<0>*)<sym> = t524;

    // 0x141a73fdc: mov qword ptr [rsp + 0x98], r9
    *(uint64_t*)0x7fff001fede0 = v4735;

    // 0x141a73fe8: mov qword ptr [rsp + 0x90], rbx
    *(uint64_t*)0x7fff001fedd8 = v5020;

    // 0x141a74036: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x91ee00dacf394f4e;

    // 0x141a74049: mov qword ptr [rsp + 0x38], rdx
    *(uint64_t*)0x7fff001fed80 = v5129;

    // 0x141a7405b: mov qword ptr [rsp + 0x48], r14
    *(uint64_t*)0x7fff001fed90 = v4814;

    // 0x141a74091: mov qword ptr [rsp + 0x70], rax
    *(uint8_t*)0x7fff001fedbf = t525;
    *(uint8_t*)0x7fff001fedbe = t526;
    *(uint8_t*)0x7fff001fedbd = t527;
    *(uint8_t*)0x7fff001fedbc = t528;
    *(uint8_t*)0x7fff001fedbb = t501;
    *(uint8_t*)0x7fff001fedba = t502;
    *(uint8_t*)0x7fff001fedb9 = t503;
    *(uint64_t*)0x7fff001fedb8 = v5224;

    // 0x141a740a6: mov qword ptr [rsp + 0x78], rax
    *(uint8_t*)0x7fff001fedc7 = t529;
    *(uint8_t*)0x7fff001fedc6 = t530;
    *(uint8_t*)0x7fff001fedc5 = t531;
    *(uint8_t*)0x7fff001fedc4 = t532;
    *(uint8_t*)0x7fff001fedc3 = t533;
    *(uint8_t*)0x7fff001fedc2 = t534;
    *(uint8_t*)0x7fff001fedc1 = t535;
    *(uint64_t*)0x7fff001fedc0 = v5253;

    // 0x141a740e7: mov qword ptr [rsp + 0x80], r14
    *(uint64_t*)0x7fff001fedc8 = v5318;

    // 0x141a74101: mov qword ptr [rsp + 0x88], r8
    *(uint64_t*)0x7fff001fedd0 = v5347;

    // 0x141a74120: mov qword ptr [rsp + 0x68], r11
    *(uint64_t*)0x7fff001fedb0 = v5345;

    // 0x141a74143: mov qword ptr [rsp + 0x58], r9
    *(uint64_t*)0x7fff001feda0 = v5421;

    // 0x141a74152: mov qword ptr [rsp + 0x60], r9
    *(uint64_t*)0x7fff001feda8 = v5448;

    // 0x141a74173: mov qword ptr [rsp + 0x30], r15
    *(uint64_t*)0x7fff001fed78 = v5497;

    // 0x141a7417b: mov qword ptr [rsp + 0x18], rdx
    *(uint8_t*)0x7fff001fed67 = t536;
    *(uint8_t*)0x7fff001fed66 = t537;
    *(uint8_t*)0x7fff001fed65 = t538;
    *(uint8_t*)0x7fff001fed64 = t539;
    *(uint8_t*)0x7fff001fed63 = t540;
    *(uint8_t*)0x7fff001fed62 = t541;
    *(uint8_t*)0x7fff001fed61 = t542;
    *(uint64_t*)0x7fff001fed60 = v5516;

    // 0x141a741e9: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fed5f = t543;
    *(uint8_t*)0x7fff001fed5e = t544;
    *(uint8_t*)0x7fff001fed5d = t545;
    *(uint8_t*)0x7fff001fed5c = t546;
    *(uint8_t*)0x7fff001fed5b = t547;
    *(uint8_t*)0x7fff001fed5a = t548;
    *(uint8_t*)0x7fff001fed59 = t549;
    *(uint64_t*)0x7fff001fed58 = v5661;

    // 0x141a74242: mov qword ptr [r8], r10
    *(uint8_t*)0x7fff001fee47 = t550;
    *(uint8_t*)0x7fff001fee46 = t551;
    *(uint8_t*)0x7fff001fee45 = t552;
    *(uint8_t*)0x7fff001fee44 = t553;
    *(uint8_t*)0x7fff001fee43 = t554;
    *(uint8_t*)0x7fff001fee42 = t555;
    *(uint8_t*)0x7fff001fee41 = t556;
    *(uint64_t*)0x7fff001fee40 = v5669;

    // 0x141a7425b: mov qword ptr [r8 + 0xa8], r13
    *(uint8_t*)0x7fff001feeef = t557;
    *(uint8_t*)0x7fff001feeee = t558;
    *(uint8_t*)0x7fff001feeed = t559;
    *(uint8_t*)0x7fff001feeec = t560;
    *(uint8_t*)0x7fff001feeeb = t561;
    *(uint8_t*)0x7fff001feeea = t562;
    *(uint8_t*)0x7fff001feee9 = t563;
    *(uint64_t*)0x7fff001feee8 = v5760;

    // 0x141a742bb: mov qword ptr [r8 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t564;
    *(uint8_t*)0x7fff001fef36 = t565;
    *(uint8_t*)0x7fff001fef35 = t566;
    *(uint8_t*)0x7fff001fef34 = t567;
    *(uint8_t*)0x7fff001fef33 = t568;
    *(uint8_t*)0x7fff001fef32 = t569;
    *(uint8_t*)0x7fff001fef31 = t570;
    *(uint64_t*)0x7fff001fef30 = v5858;

    // 0x141a742f9: mov qword ptr [rsp + 8], rax
    *(uint64_t*)0x7fff001fed50 = v5909;

    // 0x141a74343: mov qword ptr [r8 + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t571;
    *(uint8_t*)0x7fff001fef66 = t572;
    *(uint8_t*)0x7fff001fef65 = t573;
    *(uint8_t*)0x7fff001fef64 = t574;
    *(uint8_t*)0x7fff001fef63 = t575;
    *(uint8_t*)0x7fff001fef62 = t576;
    *(uint8_t*)0x7fff001fef61 = t577;
    *(uint64_t*)0x7fff001fef60 = v5893;

    // 0x141a7434a: mov qword ptr [r8 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t578;
    *(uint8_t*)0x7fff001fefb6 = t579;
    *(uint8_t*)0x7fff001fefb5 = t580;
    *(uint8_t*)0x7fff001fefb4 = t581;
    *(uint8_t*)0x7fff001fefb3 = t582;
    *(uint8_t*)0x7fff001fefb2 = t583;
    *(uint8_t*)0x7fff001fefb1 = t584;
    *(uint64_t*)0x7fff001fefb0 = v5337;

    // 0x141a743ba: mov qword ptr [r8 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6126;

    // 0x141a7440e: mov qword ptr [r8 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v6237;

    // 0x141a7444d: mov qword ptr [r8 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v6306;

    // 0x141a74485: mov qword ptr [r8 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v6361;

    // 0x1418a2371: push rbp
    *(uint8_t*)0x7fff001fee37 = t585;
    *(uint8_t*)0x7fff001fee36 = t586;
    *(uint8_t*)0x7fff001fee35 = t587;
    *(uint8_t*)0x7fff001fee34 = t588;
    *(uint8_t*)0x7fff001fee33 = t589;
    *(uint8_t*)0x7fff001fee32 = t590;
    *(uint8_t*)0x7fff001fee31 = t591;
    *(uint64_t*)0x7fff001fee30 = v6508;

    // 0x1418a238c: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t592;
    *(uint8_t*)0x7fff001fece6 = t593;
    *(uint8_t*)0x7fff001fece5 = t594;
    *(uint8_t*)0x7fff001fece4 = t595;
    *(uint8_t*)0x7fff001fece3 = t596;
    *(uint8_t*)0x7fff001fece2 = t597;
    *(uint8_t*)0x7fff001fece1 = t598;
    *(uint64_t*)0x7fff001fece0 = v6537;

    // 0x1418a23b9: cmp rdx, rax
    *(bytes<0>*)<sym> = t599;

    // 0x1418a23bc: mov esi, r13d
    *(bytes<0>*)<sym> = t600;

    // 0x1418a23bf: adc esi, 0
    *(bytes<0>*)<sym> = t601;

    // 0x1418a23d3: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf07bb25aa6405742;

    // 0x1418a23e6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce10;

    // 0x1418a23f7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce0f;

    // 0x1418a23fd: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1418a2416: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v6682;

    // 0x1418a2437: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t602;
    *(uint8_t*)0x7fff001fecee = t603;
    *(uint8_t*)0x7fff001feced = t604;
    *(uint8_t*)0x7fff001fecec = t605;
    *(uint8_t*)0x7fff001feceb = t606;
    *(uint8_t*)0x7fff001fecea = t607;
    *(uint8_t*)0x7fff001fece9 = t608;
    *(uint64_t*)0x7fff001fece8 = v6716;

    // 0x1418a244c: cmp rdx, 0x14
    *(bytes<0>*)<sym> = t609;

    // 0x1418a2450: adc r11d, 0
    *(bytes<0>*)<sym> = t610;

    // 0x1418a2465: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6796;

    // 0x1418a2470: cmp rcx, 0x38
    *(bytes<0>*)<sym> = t611;

    // 0x1418a2474: adc r13d, 0
    *(bytes<0>*)<sym> = t612;

    // 0x1418a24b7: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x64;
    *(uint8_t*)0x7fff001fed5e = 0x17;
    *(uint8_t*)0x7fff001fed5d = 0xe4;
    *(uint8_t*)0x7fff001fed5c = 0xc;
    *(uint8_t*)0x7fff001fed5b = 0xd1;
    *(uint8_t*)0x7fff001fed5a = 0x90;
    *(uint8_t*)0x7fff001fed59 = 0xf5;
    *(uint64_t*)0x7fff001fed58 = v6910;

    // 0x1418a24e2: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v6866;

    // 0x1418a24ec: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x7a;
    *(uint8_t*)0x7fff001fed1e = 0xac;
    *(uint8_t*)0x7fff001fed1d = 0x86;
    *(uint8_t*)0x7fff001fed1c = 0x22;
    *(uint8_t*)0x7fff001fed1b = 0x18;
    *(uint8_t*)0x7fff001fed1a = 0xe;
    *(uint8_t*)0x7fff001fed19 = 0xdd;
    *(uint64_t*)0x7fff001fed18 = v6979;

    // 0x1418a24fd: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7008;

    // 0x1418a2509: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t613;
    *(uint8_t*)0x7fff001fed2e = t614;
    *(uint8_t*)0x7fff001fed2d = t615;
    *(uint8_t*)0x7fff001fed2c = t616;
    *(uint8_t*)0x7fff001fed2b = t617;
    *(uint8_t*)0x7fff001fed2a = t618;
    *(uint8_t*)0x7fff001fed29 = t619;
    *(uint64_t*)0x7fff001fed28 = v7023;

    // 0x1418a251e: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t620;
    *(uint8_t*)0x7fff001fed26 = t621;
    *(uint8_t*)0x7fff001fed25 = t622;
    *(uint8_t*)0x7fff001fed24 = t623;
    *(uint8_t*)0x7fff001fed23 = t624;
    *(uint8_t*)0x7fff001fed22 = t625;
    *(uint8_t*)0x7fff001fed21 = t626;
    *(uint64_t*)0x7fff001fed20 = v7038;

    // 0x1418a2533: cmp rcx, 8
    *(bytes<0>*)<sym> = t627;

    // 0x1418a2537: adc edx, 0
    *(bytes<0>*)<sym> = t628;

    // 0x1418a2541: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t629;
    *(uint8_t*)0x7fff001fed06 = t630;
    *(uint8_t*)0x7fff001fed05 = t631;
    *(uint8_t*)0x7fff001fed04 = t632;
    *(uint8_t*)0x7fff001fed03 = t633;
    *(uint8_t*)0x7fff001fed02 = t634;
    *(uint8_t*)0x7fff001fed01 = t635;
    *(uint64_t*)0x7fff001fed00 = v7095;

    // 0x1418a254f: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7121;

    // 0x1418a2560: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0xd1;
    *(uint8_t*)0x7fff001fedee = 0xa9;
    *(uint8_t*)0x7fff001feded = 0x2c;
    *(uint8_t*)0x7fff001fedec = 0xcd;
    *(uint8_t*)0x7fff001fedeb = 0x52;
    *(uint8_t*)0x7fff001fedea = 0x12;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v6550;

    // 0x1418a2589: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v6498;

    // 0x1418a25b5: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x14;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v7242;

    // 0x1418a2625: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0xe0;
    *(uint8_t*)0x7fff001fecfe = 0xed;
    *(uint8_t*)0x7fff001fecfd = 0x24;
    *(uint8_t*)0x7fff001fecfc = 0x73;
    *(uint8_t*)0x7fff001fecfb = 0x9e;
    *(uint8_t*)0x7fff001fecfa = 0xd;
    *(uint8_t*)0x7fff001fecf9 = 0xa6;
    *(uint64_t*)0x7fff001fecf8 = v7382;

    // 0x1418a2639: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7402;

    // 0x1418a2652: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7444;

    // 0x1418a2689: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t636;
    *(uint8_t*)0x7fff001fedbe = t637;
    *(uint8_t*)0x7fff001fedbd = t638;
    *(uint8_t*)0x7fff001fedbc = t639;
    *(uint8_t*)0x7fff001fedbb = t640;
    *(uint8_t*)0x7fff001fedba = t641;
    *(uint8_t*)0x7fff001fedb9 = t642;
    *(uint64_t*)0x7fff001fedb8 = v7503;

    // 0x1418a2691: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t643;
    *(uint8_t*)0x7fff001fede6 = t644;
    *(uint8_t*)0x7fff001fede5 = t645;
    *(uint8_t*)0x7fff001fede4 = t646;
    *(uint8_t*)0x7fff001fede3 = t647;
    *(uint8_t*)0x7fff001fede2 = t648;
    *(uint8_t*)0x7fff001fede1 = t649;
    *(uint64_t*)0x7fff001fede0 = v7516;

    // 0x1418a2699: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t650;
    *(uint8_t*)0x7fff001fedd6 = t651;
    *(uint8_t*)0x7fff001fedd5 = t652;
    *(uint8_t*)0x7fff001fedd4 = t653;
    *(uint8_t*)0x7fff001fedd3 = t654;
    *(uint8_t*)0x7fff001fedd2 = t655;
    *(uint8_t*)0x7fff001fedd1 = t656;
    *(uint64_t*)0x7fff001fedd0 = v7529;

    // 0x1418a26a4: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t657;
    *(uint8_t*)0x7fff001fedde = t658;
    *(uint8_t*)0x7fff001feddd = t659;
    *(uint8_t*)0x7fff001feddc = t660;
    *(uint8_t*)0x7fff001feddb = t661;
    *(uint8_t*)0x7fff001fedda = t662;
    *(uint8_t*)0x7fff001fedd9 = t663;
    *(uint64_t*)0x7fff001fedd8 = v7542;

    // 0x1418a26af: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t664;
    *(uint8_t*)0x7fff001fedce = t665;
    *(uint8_t*)0x7fff001fedcd = t666;
    *(uint8_t*)0x7fff001fedcc = t667;
    *(uint8_t*)0x7fff001fedcb = t668;
    *(uint8_t*)0x7fff001fedca = t669;
    *(uint8_t*)0x7fff001fedc9 = t670;
    *(uint64_t*)0x7fff001fedc8 = v7555;

    // 0x1418a26ba: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t671;
    *(uint8_t*)0x7fff001fed36 = t672;
    *(uint8_t*)0x7fff001fed35 = t673;
    *(uint8_t*)0x7fff001fed34 = t674;
    *(uint8_t*)0x7fff001fed33 = t675;
    *(uint8_t*)0x7fff001fed32 = t676;
    *(uint8_t*)0x7fff001fed31 = t677;
    *(uint64_t*)0x7fff001fed30 = v7568;

    // 0x1418a26c8: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x71;
    *(uint8_t*)0x7fff001fed3e = 0x5a;
    *(uint8_t*)0x7fff001fed3d = 0x2c;
    *(uint8_t*)0x7fff001fed3c = 0xfd;
    *(uint8_t*)0x7fff001fed3b = 0xd;
    *(uint8_t*)0x7fff001fed3a = 0x9d;
    *(uint8_t*)0x7fff001fed39 = 0x6d;
    *(uint64_t*)0x7fff001fed38 = v7581;

    // 0x1418a26da: mov dword ptr [rcx + rsi], ebx
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint8_t*)0x30 = 0x0;
    *(uint32_t*)0x30 = 0x0;

    // 0x1418a26f9: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7639;

    // 0x1418a2744: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7735;

    // 0x1418a2786: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7812;

    // 0x1418a2801: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x7;
    *(uint8_t*)0x7fff001fed86 = 0xa4;
    *(uint8_t*)0x7fff001fed85 = 0x2e;
    *(uint8_t*)0x7fff001fed84 = 0x7b;
    *(uint8_t*)0x7fff001fed83 = 0xc;
    *(uint8_t*)0x7fff001fed82 = 0xec;
    *(uint8_t*)0x7fff001fed81 = 0x8c;
    *(uint64_t*)0x7fff001fed80 = v7946;

    // 0x1418a2824: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8000;

    // 0x1418a286a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x7;
    *(uint8_t*)0x7fff001fed8e = 0x22;
    *(uint8_t*)0x7fff001fed8d = 0x18;
    *(uint8_t*)0x7fff001fed8c = 0x3a;
    *(uint8_t*)0x7fff001fed8b = 0x3a;
    *(uint8_t*)0x7fff001fed8a = 0x28;
    *(uint8_t*)0x7fff001fed89 = 0xc3;
    *(uint64_t*)0x7fff001fed88 = v8077;

    // 0x1418a287e: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8118;

    // 0x1418a289d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xba761b35a5ed2802;

    // 0x1418a28a7: mov qword ptr [rax + r13], r11
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint64_t*)0x38 = v7812;

    // 0x1418a28d9: mov ecx, edx
    *(bytes<0>*)<sym> = t678;

    // 0x1418a2908: mov ecx, edx
    *(bytes<0>*)<sym> = t679;

    // 0x1418a294a: mov ecx, edx
    *(bytes<0>*)<sym> = t680;

    // 0x1418a296e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v8406;

    // 0x1418a29b3: mov ecx, edx
    *(bytes<0>*)<sym> = t681;

    // 0x1418a29d1: cmp r11, rcx
    *(bytes<0>*)<sym> = t682;

    // 0x1418a29da: movzx ebx, bl
    *(bytes<0>*)<sym> = t683;
    *(bytes<0>*)<sym> = t684;

    // 0x1418a2a00: mov ecx, edx
    *(bytes<0>*)<sym> = t685;

    // 0x1418a2a05: and r10d, ebx
    *(bytes<0>*)<sym> = t686;

    // 0x1418a2a08: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t687;
    *(uint8_t*)0x7fff001fedf6 = t688;
    *(uint8_t*)0x7fff001fedf5 = t689;
    *(uint8_t*)0x7fff001fedf4 = t690;
    *(uint8_t*)0x7fff001fedf3 = t691;
    *(uint8_t*)0x7fff001fedf2 = t692;
    *(uint8_t*)0x7fff001fedf1 = t693;
    *(uint64_t*)0x7fff001fedf0 = v8587;

    // 0x1418a2a16: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t694;
    *(uint8_t*)0x7fff001fed6e = t695;
    *(uint8_t*)0x7fff001fed6d = t696;
    *(uint8_t*)0x7fff001fed6c = t697;
    *(uint8_t*)0x7fff001fed6b = t698;
    *(uint8_t*)0x7fff001fed6a = t699;
    *(uint8_t*)0x7fff001fed69 = t700;
    *(uint64_t*)0x7fff001fed68 = v8616;

    // 0x1418a2a68: mov ecx, edx
    *(bytes<0>*)<sym> = t701;

    // 0x1418a2a96: mov ecx, edx
    *(bytes<0>*)<sym> = t702;

    // 0x1418a2acf: mov ecx, edx
    *(bytes<0>*)<sym> = t703;

    // 0x1418a2b03: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x5a;

    // 0x1418a2b22: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8937;

    // 0x1418a2b2d: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t704;
    *(uint8_t*)0x7fff001fee0e = t705;
    *(uint8_t*)0x7fff001fee0d = t706;
    *(uint8_t*)0x7fff001fee0c = t707;
    *(uint8_t*)0x7fff001fee0b = t708;
    *(uint8_t*)0x7fff001fee0a = t709;
    *(uint8_t*)0x7fff001fee09 = t710;
    *(uint64_t*)0x7fff001fee08 = v8950;

    // 0x1418a2b34: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t711;
    *(uint8_t*)0x7fff001fed9e = t712;
    *(uint8_t*)0x7fff001fed9d = t713;
    *(uint8_t*)0x7fff001fed9c = t714;
    *(uint8_t*)0x7fff001fed9b = t715;
    *(uint8_t*)0x7fff001fed9a = t716;
    *(uint8_t*)0x7fff001fed99 = t717;
    *(uint64_t*)0x7fff001fed98 = v8967;

    // 0x1418a2b61: mov ecx, edx
    *(bytes<0>*)<sym> = t718;

    // 0x1418a2b82: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t719;
    *(uint8_t*)0x7fff001feda6 = t720;
    *(uint8_t*)0x7fff001feda5 = t721;
    *(uint8_t*)0x7fff001feda4 = t722;
    *(uint8_t*)0x7fff001feda3 = t723;
    *(uint8_t*)0x7fff001feda2 = t724;
    *(uint8_t*)0x7fff001feda1 = t725;
    *(uint64_t*)0x7fff001feda0 = v9066;

    // 0x1418a2bb2: mov ecx, edx
    *(bytes<0>*)<sym> = t726;

    // 0x1418a2bb7: movzx eax, bl
    *(bytes<0>*)<sym> = t727;
    *(bytes<0>*)<sym> = t728;

    // 0x1418a2bba: and r9d, eax
    *(bytes<0>*)<sym> = t729;

    // 0x1418a2bc0: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t730;
    *(uint8_t*)0x7fff001fee1e = t731;
    *(uint8_t*)0x7fff001fee1d = t732;
    *(uint8_t*)0x7fff001fee1c = t733;
    *(uint8_t*)0x7fff001fee1b = t734;
    *(uint8_t*)0x7fff001fee1a = t735;
    *(uint8_t*)0x7fff001fee19 = t736;
    *(uint64_t*)0x7fff001fee18 = v9138;

    // 0x1418a2bce: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t737;
    *(uint8_t*)0x7fff001fed96 = t738;
    *(uint8_t*)0x7fff001fed95 = t739;
    *(uint8_t*)0x7fff001fed94 = t740;
    *(uint8_t*)0x7fff001fed93 = t741;
    *(uint8_t*)0x7fff001fed92 = t742;
    *(uint8_t*)0x7fff001fed91 = t743;
    *(uint64_t*)0x7fff001fed90 = v9169;

    // 0x1418a2bde: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t744;
    *(uint8_t*)0x7fff001fedb6 = t745;
    *(uint8_t*)0x7fff001fedb5 = t746;
    *(uint8_t*)0x7fff001fedb4 = t747;
    *(uint8_t*)0x7fff001fedb3 = t748;
    *(uint8_t*)0x7fff001fedb2 = t749;
    *(uint8_t*)0x7fff001fedb1 = t750;
    *(uint64_t*)0x7fff001fedb0 = v8935;

    // 0x1418a2cb5: mov edx, r10d
    *(bytes<0>*)<sym> = t751;

    // 0x1418a2cd5: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9490;

    // 0x1418a2ced: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0xad;
    *(uint8_t*)0x7fff001fedae = 0x21;
    *(uint8_t*)0x7fff001fedad = 0xaa;
    *(uint8_t*)0x7fff001fedac = 0x29;
    *(uint8_t*)0x7fff001fedab = 0xd4;
    *(uint8_t*)0x7fff001fedaa = 0xc6;
    *(uint8_t*)0x7fff001feda9 = 0x8;
    *(uint64_t*)0x7fff001feda8 = v7829;

    // 0x1418a2d29: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xaa6420be6e9d222a;

    // 0x1418a2db4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t752;
    *(uint8_t*)0x7fff001fee0e = t753;
    *(uint8_t*)0x7fff001fee0d = t754;
    *(uint8_t*)0x7fff001fee0c = t755;
    *(uint8_t*)0x7fff001fee0b = t756;
    *(uint8_t*)0x7fff001fee0a = t757;
    *(uint8_t*)0x7fff001fee09 = t758;
    *(uint64_t*)0x7fff001fee08 = v9762;

    // 0x1418a2dfc: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9663;

    // 0x1418a2e0e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t759;
    *(uint8_t*)0x7fff001fede6 = t760;
    *(uint8_t*)0x7fff001fede5 = t761;
    *(uint8_t*)0x7fff001fede4 = t762;
    *(uint8_t*)0x7fff001fede3 = t763;
    *(uint8_t*)0x7fff001fede2 = t764;
    *(uint8_t*)0x7fff001fede1 = t765;
    *(uint64_t*)0x7fff001fede0 = v9890;

    // 0x1418a2e54: movzx r8d, bl
    *(bytes<0>*)<sym> = t766;
    *(bytes<0>*)<sym> = t767;

    // 0x1418a2eae: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t768;
    *(uint8_t*)0x7fff001fedde = t769;
    *(uint8_t*)0x7fff001feddd = t770;
    *(uint8_t*)0x7fff001feddc = t771;
    *(uint8_t*)0x7fff001feddb = t772;
    *(uint8_t*)0x7fff001fedda = t773;
    *(uint8_t*)0x7fff001fedd9 = t774;
    *(uint64_t*)0x7fff001fedd8 = v10085;

    // 0x1418a2f2d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t775;
    *(uint8_t*)0x7fff001fee16 = t776;
    *(uint8_t*)0x7fff001fee15 = t777;
    *(uint8_t*)0x7fff001fee14 = t778;
    *(uint8_t*)0x7fff001fee13 = t779;
    *(uint8_t*)0x7fff001fee12 = t780;
    *(uint8_t*)0x7fff001fee11 = t781;
    *(uint64_t*)0x7fff001fee10 = v10186;

    // 0x1418a2fd3: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x10;

    // 0x1418a2fef: mov qword ptr [r11 + r8], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10434;

    // 0x1418a3001: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418a300c: mov qword ptr [r11], r14
    *(uint8_t*)0x7fff001fee47 = t782;
    *(uint8_t*)0x7fff001fee46 = t783;
    *(uint8_t*)0x7fff001fee45 = t784;
    *(uint8_t*)0x7fff001fee44 = t785;
    *(uint8_t*)0x7fff001fee43 = t786;
    *(uint8_t*)0x7fff001fee42 = t787;
    *(uint8_t*)0x7fff001fee41 = t788;
    *(uint64_t*)0x7fff001fee40 = v10485;

    // 0x1418a3013: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t789;
    *(uint8_t*)0x7fff001fee4e = t790;
    *(uint8_t*)0x7fff001fee4d = t791;
    *(uint8_t*)0x7fff001fee4c = t792;
    *(uint8_t*)0x7fff001fee4b = t793;
    *(uint8_t*)0x7fff001fee4a = t794;
    *(uint8_t*)0x7fff001fee49 = t795;
    *(uint64_t*)0x7fff001fee48 = v10498;

    // 0x1418a3017: mov qword ptr [r11 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t796;
    *(uint8_t*)0x7fff001fee76 = t797;
    *(uint8_t*)0x7fff001fee75 = t798;
    *(uint8_t*)0x7fff001fee74 = t799;
    *(uint8_t*)0x7fff001fee73 = t800;
    *(uint8_t*)0x7fff001fee72 = t801;
    *(uint8_t*)0x7fff001fee71 = t802;
    *(uint64_t*)0x7fff001fee70 = v9943;

    // 0x1418a301b: mov qword ptr [r11 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t803;
    *(uint8_t*)0x7fff001feeee = t804;
    *(uint8_t*)0x7fff001feeed = t805;
    *(uint8_t*)0x7fff001feeec = t806;
    *(uint8_t*)0x7fff001feeeb = t807;
    *(uint8_t*)0x7fff001feeea = t808;
    *(uint8_t*)0x7fff001feee9 = t809;
    *(uint64_t*)0x7fff001feee8 = v10004;

    // 0x1418a3026: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t810;
    *(uint8_t*)0x7fff001fef2e = t811;
    *(uint8_t*)0x7fff001fef2d = t812;
    *(uint8_t*)0x7fff001fef2c = t813;
    *(uint8_t*)0x7fff001fef2b = t814;
    *(uint8_t*)0x7fff001fef2a = t815;
    *(uint8_t*)0x7fff001fef29 = t816;
    *(uint64_t*)0x7fff001fef28 = v10533;

    // 0x1418a302d: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t817;
    *(uint8_t*)0x7fff001fef36 = t818;
    *(uint8_t*)0x7fff001fef35 = t819;
    *(uint8_t*)0x7fff001fef34 = t820;
    *(uint8_t*)0x7fff001fef33 = t821;
    *(uint8_t*)0x7fff001fef32 = t822;
    *(uint8_t*)0x7fff001fef31 = t823;
    *(uint64_t*)0x7fff001fef30 = v10326;

    // 0x1418a3034: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t824;
    *(uint8_t*)0x7fff001fef66 = t825;
    *(uint8_t*)0x7fff001fef65 = t826;
    *(uint8_t*)0x7fff001fef64 = t827;
    *(uint8_t*)0x7fff001fef63 = t828;
    *(uint8_t*)0x7fff001fef62 = t829;
    *(uint8_t*)0x7fff001fef61 = t830;
    *(uint64_t*)0x7fff001fef60 = v10344;

    // 0x1418a303b: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t831;
    *(uint8_t*)0x7fff001fefb6 = t832;
    *(uint8_t*)0x7fff001fefb5 = t833;
    *(uint8_t*)0x7fff001fefb4 = t834;
    *(uint8_t*)0x7fff001fefb3 = t835;
    *(uint8_t*)0x7fff001fefb2 = t836;
    *(uint8_t*)0x7fff001fefb1 = t837;
    *(uint64_t*)0x7fff001fefb0 = v10366;

    // 0x1418a30cf: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t838;
    *(uint8_t*)0x7fff001fefde = t839;
    *(uint8_t*)0x7fff001fefdd = t840;
    *(uint8_t*)0x7fff001fefdc = t841;
    *(uint8_t*)0x7fff001fefdb = t842;
    *(uint8_t*)0x7fff001fefda = t843;
    *(uint8_t*)0x7fff001fefd9 = t844;
    *(uint64_t*)0x7fff001fefd8 = v10728;

    // 0x1418a3126: mov qword ptr [r11 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t845;
    *(uint8_t*)0x7fff001fefe6 = t846;
    *(uint8_t*)0x7fff001fefe5 = t847;
    *(uint8_t*)0x7fff001fefe4 = t848;
    *(uint8_t*)0x7fff001fefe3 = t849;
    *(uint8_t*)0x7fff001fefe2 = t850;
    *(uint8_t*)0x7fff001fefe1 = t851;
    *(uint64_t*)0x7fff001fefe0 = v10821;

    // 0x1418a3180: mov qword ptr [r11 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t852;
    *(uint8_t*)0x7fff001fefee = t853;
    *(uint8_t*)0x7fff001fefed = t854;
    *(uint8_t*)0x7fff001fefec = t855;
    *(uint8_t*)0x7fff001fefeb = t856;
    *(uint8_t*)0x7fff001fefea = t857;
    *(uint8_t*)0x7fff001fefe9 = t858;
    *(uint64_t*)0x7fff001fefe8 = v10916;

    // 0x1418a31a0: mov qword ptr [r11 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t859;
    *(uint8_t*)0x7fff001feff6 = t860;
    *(uint8_t*)0x7fff001feff5 = t861;
    *(uint8_t*)0x7fff001feff4 = t862;
    *(uint8_t*)0x7fff001feff3 = t863;
    *(uint8_t*)0x7fff001feff2 = t864;
    *(uint8_t*)0x7fff001feff1 = t865;
    *(uint64_t*)0x7fff001feff0 = v10949;

    // 0x1403a06c7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1403a06cc;

    // 0x1403a06d4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x1403a06d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t866;
    *(uint8_t*)0x7fff001feff6 = t867;
    *(uint8_t*)0x7fff001feff5 = t868;
    *(uint8_t*)0x7fff001feff4 = t869;
    *(uint8_t*)0x7fff001feff3 = t870;
    *(uint8_t*)0x7fff001feff2 = t871;
    *(uint8_t*)0x7fff001feff1 = t872;
    *(uint64_t*)0x7fff001feff0 = v11186;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t873;
    *(uint8_t*)0x7fff001fefee = t874;
    *(uint8_t*)0x7fff001fefed = t875;
    *(uint8_t*)0x7fff001fefec = t876;
    *(uint8_t*)0x7fff001fefeb = t877;
    *(uint8_t*)0x7fff001fefea = t878;
    *(uint8_t*)0x7fff001fefe9 = t879;
    *(uint64_t*)0x7fff001fefe8 = v11194;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t880;
    *(uint8_t*)0x7fff001fefe6 = t881;
    *(uint8_t*)0x7fff001fefe5 = t882;
    *(uint8_t*)0x7fff001fefe4 = t883;
    *(uint8_t*)0x7fff001fefe3 = t884;
    *(uint8_t*)0x7fff001fefe2 = t885;
    *(uint8_t*)0x7fff001fefe1 = t886;
    *(uint64_t*)0x7fff001fefe0 = v11226;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t887;
    *(uint8_t*)0x7fff001fefde = t888;
    *(uint8_t*)0x7fff001fefdd = t889;
    *(uint8_t*)0x7fff001fefdc = t890;
    *(uint8_t*)0x7fff001fefdb = t891;
    *(uint8_t*)0x7fff001fefda = t892;
    *(uint8_t*)0x7fff001fefd9 = t893;
    *(uint64_t*)0x7fff001fefd8 = v11224;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t894;
    *(uint8_t*)0x7fff001fefa6 = t895;
    *(uint8_t*)0x7fff001fefa5 = t896;
    *(uint8_t*)0x7fff001fefa4 = t897;
    *(uint8_t*)0x7fff001fefa3 = t898;
    *(uint8_t*)0x7fff001fefa2 = t899;
    *(uint8_t*)0x7fff001fefa1 = t900;
    *(uint64_t*)0x7fff001fefa0 = v11308;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = t901;
    *(uint8_t*)0x7fff001fef9e = t902;
    *(uint8_t*)0x7fff001fef9d = t903;
    *(uint8_t*)0x7fff001fef9c = t904;
    *(uint8_t*)0x7fff001fef9b = t905;
    *(uint8_t*)0x7fff001fef9a = t906;
    *(uint8_t*)0x7fff001fef99 = t907;
    *(uint64_t*)0x7fff001fef98 = v11345;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t908;
    *(uint8_t*)0x7fff001fef96 = t909;
    *(uint8_t*)0x7fff001fef95 = t910;
    *(uint8_t*)0x7fff001fef94 = t911;
    *(uint8_t*)0x7fff001fef93 = t912;
    *(uint8_t*)0x7fff001fef92 = t913;
    *(uint8_t*)0x7fff001fef91 = t914;
    *(uint64_t*)0x7fff001fef90 = v11358;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t915;
```
