# Devirtualized pseudocode — chain driver_140406e33

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140406e33` |
| seed | `0x5c2236ebba4a1449` |
| insns_emulated | `3976` |
| expected_insns | `1301` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a32` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1258 |
| raw mem_writes | 6503 |
| stmts after lifting | 2693 |
| constant-only writes before fold | 1329 |
| constant-only writes after fold  | 1329 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 705 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a34
```

## CSE common sub-expressions

```
    t1 = (v2965 - v2792)
    t2 = (v2967 + v2988)
    t3 = (v2996 - v2892)
    t4 = (v2988 - v3489)
    t5 = (v3491 + v3261)
    t6 = (v3499 - v3522)
    t7 = (v3524 - v3532)
    t8 = (v3534 + v3515)
    t9 = (v3550 + v3489)
   t10 = (v3552 + v3522)
   t11 = (v3560 + v3532)
   t12 = (v3588 ^ v3586)
   t13 = (v3592 * v3586)
   t14 = (v3603 >> 0x3c)
   t15 = (v3631 >> 0x2)
   t16 = zext<?>(v3642)
   t17 = (v3635 >> (zext<64>(extract<7:0>(v3605)) & 0x3f))
   t18 = (v3576 + v3578)
   t19 = (v3673 ^ v3671)
   t20 = (v3675 * v3671)
   t21 = (v3686 >> 0x3c)
   t22 = (v3695 >> 0x2)
   t23 = zext<?>(v3706)
   t24 = (v3699 >> (zext<64>(extract<7:0>(v3688)) & 0x3f))
   t25 = (v3645 ^ v3599)
   t26 = (v3716 * v3586)
   t27 = (v3709 ^ v3682)
   t28 = (v3727 * v3671)
   t29 = (v3734 ^ v3723)
   t30 = (v3745 ^ v3738)
   t31 = concat(0x0, ((v3759 == 0) ? 0x1 : 0x0))
   t32 = (v3798 ^ v3785)
   t33 = (v3800 * v3785)
   t34 = (v3811 >> 0x3c)
   t35 = (v3820 >> 0x2)
   t36 = zext<?>(v3835)
   t37 = (v3828 >> (zext<64>(extract<7:0>(v3813)) & 0x3f))
   t38 = (v3838 ^ v3807)
   t39 = (v3845 * v3785)
   t40 = (v3852 ^ v3723)
   t41 = (v3874 ^ v3867)
   t42 = concat(0x0, ((v3888 == 0) ? 0x1 : 0x0))
   t43 = (v3916 ^ v3914)
   t44 = (v3918 * v3914)
   t45 = (v3929 >> 0x3c)
   t46 = (v3938 >> 0x2)
   t47 = zext<?>(v3949)
   t48 = (v3942 >> (zext<64>(extract<7:0>(v3931)) & 0x3f))
   t49 = (v3952 ^ v3925)
   t50 = (v3959 * v3914)
   t51 = (v3966 ^ v3723)
   t52 = concat(0x0, ((v3999 == 1) ? 0x1 : 0x0))
   t53 = concat(0x0, ((v3999 == 0) ? 0x1 : 0x0))
   t54 = (v4022 ^ v4020)
   t55 = (v4026 * v4020)
   t56 = (v4037 >> 0x3c)
   t57 = (v4063 >> 0x38)
   t58 = zext<?>(v4074)
   t59 = (v4067 >> (zext<64>(extract<7:0>(v4039)) & 0x3f))
   t60 = (v4077 ^ v4033)
   t61 = (v4084 * v4020)
   t62 = (v4099 ^ v4097)
   t63 = (v4103 * v4097)
   t64 = (v4114 >> 0x3c)
   t65 = (v4123 >> 0x38)
   t66 = zext<?>(v4134)
   t67 = (v4127 >> (zext<64>(extract<7:0>(v4116)) & 0x3f))
   t68 = (v4137 ^ v4110)
   t69 = (v4144 * v4097)
   t70 = (v4151 ^ v4095)
   t71 = (v4164 ^ v4155)
   t72 = (v4175 ^ v4173)
   t73 = (v4190 * v4173)
   t74 = (v4201 >> 0x3c)
   t75 = (v4210 >> 0x38)
   t76 = zext<?>(v4225)
   t77 = (v4218 >> (zext<64>(extract<7:0>(v4203)) & 0x3f))
   t78 = (v4228 ^ v4197)
   t79 = (v4235 * v4173)
   t80 = (v4242 ^ v4162)
   t81 = (v4266 ^ v4246)
   t82 = (v4268 | v4166)
   t83 = concat(extract<63:8>(v4166), ((v4302 == 1) ? 0x1 : 0x0))
   t84 = (v4308 ^ v4306)
   t85 = (v4310 * v4306)
   t86 = (v4321 >> 0x3c)
   t87 = (v4330 >> 0x38)
   t88 = zext<?>(v4341)
   t89 = (v4334 >> (zext<64>(extract<7:0>(v4323)) & 0x3f))
   t90 = (v4344 ^ v4317)
   t91 = (v4351 * v4306)
   t92 = concat(0x0, (0x1 & ((v4302 == 1) ? 0x1 : 0x0)))
   t93 = (v4358 ^ v4253)
   t94 = concat(0x0, ((v4386 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v4393)
   t96 = zext<?>(v4396)
   t97 = (v4419 ^ v4417)
   t98 = (v4423 * v4417)
   t99 = (v4434 >> 0x3c)
  t100 = (v4460 >> 0x3e)
  t101 = zext<?>(v4471)
  t102 = (v4464 >> (zext<64>(extract<7:0>(v4436)) & 0x3f))
  t103 = (v4474 ^ v4430)
  t104 = (v4481 * v4417)
  t105 = (v4496 ^ v4494)
  t106 = (v4500 * v4494)
  t107 = (v4511 >> 0x3c)
  t108 = (v4520 >> 0x3e)
  t109 = zext<?>(v4531)
  t110 = (v4524 >> (zext<64>(extract<7:0>(v4513)) & 0x3f))
  t111 = (v4534 ^ v4507)
  t112 = (v4541 * v4494)
  t113 = (v4548 ^ v4492)
  t114 = (v4561 ^ v4552)
  t115 = (v4572 ^ v4570)
  t116 = (v4587 * v4570)
  t117 = (v4598 >> 0x3c)
  t118 = (v4607 >> 0x3e)
  t119 = zext<?>(v4622)
  t120 = (v4615 >> (zext<64>(extract<7:0>(v4600)) & 0x3f))
  t121 = (v4625 ^ v4594)
  t122 = (v4632 * v4570)
  t123 = (v4639 ^ v4559)
  t124 = (v4661 ^ v4643)
  t125 = (v4663 | v4563)
  t126 = concat(extract<63:8>(v4563), ((v4692 == 1) ? 0x1 : 0x0))
  t127 = (v4698 ^ v4696)
  t128 = (v4700 * v4696)
  t129 = (v4711 >> 0x3c)
  t130 = (v4720 >> 0x3e)
  t131 = zext<?>(v4731)
  t132 = (v4724 >> (zext<64>(extract<7:0>(v4713)) & 0x3f))
  t133 = (v4734 ^ v4707)
  t134 = (v4741 * v4696)
  t135 = concat(extract<63:8>(v4563), (((v4692 == 1) ? 0x1 : 0x0) & 0x1))
  t136 = (v4748 ^ v4559)
  t137 = concat(0x0, ((v4781 == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v4853)
  t139 = zext<?>(v4856)
  t140 = (v5181 | v3772)
  t141 = (v4014 | v5183)
  t142 = (v5232 | v5239)
  t143 = (v5190 | v4397)
  t144 = (v5275 | v5257)
  t145 = (v5289 * v5282)
  t146 = (v5295 + v5291)
  t147 = (v5591 - v5593)
  t148 = (v5605 + v5595)
  t149 = (v5620 + v5612)
  t150 = (v5738 + v5595)
  t151 = (v5753 + v5745)
  t152 = (v5907 + v5914)
  t153 = (v5916 - v5898)
  t154 = (v5932 + v5924)
  t155 = (v5944 + v5898)
  t156 = (v5967 - v5948)
  t157 = (v5969 + v5958)
  t158 = (v5985 - v5948)
  t159 = (v5948 + v5997)
  t160 = (v5977 - v5997)
  t161 = (v6017 + v6009)
  t162 = (v6098 - v6088)
  t163 = (v6108 + v6100)
  t164 = (v6131 - v5914)
  t165 = (v6139 + v6120)
  t166 = (v6147 - v6155)
  t167 = (v6167 + v6159)
  t168 = (v6088 + v5914)
  t169 = (v6177 + v6155)
  t170 = (v6185 + v6193)
  t171 = (v6511 - v6504)
  t172 = (v6521 + v6513)
  t173 = (v6504 + v5914)
  t174 = (v6535 + v6531)
  t175 = (v6553 ^ v6551)
  t176 = (v6555 * v6551)
  t177 = (v6566 >> 0x3c)
  t178 = (v6575 >> 0x2)
  t179 = zext<?>(v6586)
  t180 = (v6579 >> (zext<64>(extract<7:0>(v6568)) & 0x3f))
  t181 = (v6589 ^ v6562)
  t182 = (v6596 * v6551)
  t183 = (v6603 ^ v3723)
  t184 = (v6625 + v6607)
  t185 = (v6642 | v3754)
  t186 = concat(0x0, ((v6649 == 1) ? 0x1 : 0x0))
  t187 = (v6670 ^ v6668)
  t188 = (v6672 * v6668)
  t189 = (v6683 >> 0x3c)
  t190 = (v6692 >> 0x38)
  t191 = zext<?>(v6703)
  t192 = (v6696 >> (zext<64>(extract<7:0>(v6685)) & 0x3f))
  t193 = zext<?>(v6715)
  t194 = (v6706 ^ v6679)
  t195 = (v6723 * v6668)
  t196 = (v6730 ^ v4162)
  t197 = (v6627 * v6716)
  t198 = (v6769 - v6752)
  t199 = (v6779 + v6752)
  t200 = (v6791 - v6783)
  t201 = (v6801 + v6793)
  t202 = (v6813 ^ v6811)
  t203 = (v6815 * v6811)
  t204 = (v6826 >> 0x3c)
  t205 = concat(extract<63:8>(v6704), 0x7e)
  t206 = (v6835 >> 0x3e)
  t207 = zext<?>(v6846)
  t208 = (v6839 >> (zext<64>(extract<7:0>(v6828)) & 0x3f))
  t209 = (v6803 * v4397)
  t210 = (v6856 + v6783)
  t211 = (v6849 ^ v6822)
  t212 = (v6868 * v6811)
  t213 = (v6875 ^ v4559)
  t214 = (v6886 - v6860)
  t215 = (v6879 - v6860)
  t216 = (v6902 - v6898)
  t217 = (v6964 + v6910)
  t218 = (v6966 * v7003)
  t219 = (v6898 + v7005)
  t220 = (v7009 + v6860)
  t221 = (v7019 - v6860)
  t222 = (v7021 - v6898)
  t223 = (v7029 - v7005)
  t224 = (v7045 - v7011)
  t225 = (v7037 - v7057)
  t226 = (v7069 + v7061)
  t227 = (v7011 + v5322)
  t228 = (v7079 + v7057)
  t229 = (v7095 + v7087)
  t230 = (v7180 * v7182)
  t231 = (v7258 * v7260)
  t232 = (v7266 - v7262)
  t233 = -(v7262)
  t234 = (v7262 + v7282)
  t235 = (v7294 - v7282)
  t236 = (v7250 - v7302)
  t237 = (v7350 * v7003)
  t238 = (v7310 - v7352)
  t239 = (v7334 - v7352)
  t240 = (v7342 + v7352)
  t241 = (v7366 - v7382)
  t242 = (v7374 + v7382)
  t243 = (v7472 * v7474)
  t244 = (v7514 * v7260)
  t245 = (v7356 | v5197)
  t246 = (v7527 - v7516)
  t247 = (v7535 * v7520)
  t248 = (v7558 - v7516)
  t249 = (v7566 - v7543)
  t250 = (v7543 + v7516)
  t251 = (v7506 - v7582)
  t252 = (v7606 - v7622)
  t253 = (v7614 + v7622)
  t254 = (v7678 - v7671)
  t255 = (v7688 + v7680)
  t256 = (v7805 * v7807)
  t257 = (v7823 | v4279)
  t258 = (v7832 * v7815)
  t259 = (v7809 - v7838)
  t260 = (v7840 * v7520)
  t261 = (v7795 & v7854)
  t262 = (v7784 >> 0x28)
  t263 = zext<?>(v7886)
  t264 = zext<?>(v7902)
  t265 = zext<?>(v7926)
  t266 = (v7927 << 0x28)
  t267 = -(v7838)
  t268 = (v7942 + v7935)
  t269 = (v7838 + v7848)
  t270 = (v7950 - v7848)
  t271 = (v7848 + v7834)
  t272 = (v7815 - v7968)
  t273 = (v7958 + v7986)
  t274 = (v7976 - v7986)
  t275 = (v7825 | v8063)
  t276 = (v8294 * v4857)
  t277 = (v8302 - v8296)
  t278 = (v8310 - v8272)
  t279 = (v8286 - v8296)
  t280 = (v8326 + v8296)
  t281 = (v8334 - v8350)
  t282 = (v8342 + v8350)
  t283 = (v8417 * v2792)
  t284 = (v8419 - v8410)
  t285 = (v8431 + v8423)
  t286 = (v8433 * v8063)
  t287 = (v8453 * v8063)
  t288 = (v8459 * v8063)
  t289 = (v8505 | v8503)
  t290 = (v8555 | v5239)
  t291 = (v8579 + v4498)
  t292 = (v8583 * v8569)
  t293 = (v8591 + v8573)
  t294 = (v8623 - v8616)
  t295 = (v8633 + v8625)
  t296 = (v8410 + v2792)
  t297 = (v8686 - v8676)
  t298 = (v8698 - v8449)
  t299 = (v8720 * v8722)
  t300 = (v8722 - v8676)
  t301 = (v8728 - v8449)
  t302 = (v8736 - v8716)
  t303 = (v8744 + v8684)
  t304 = (v8760 * v8503)
  t305 = (v8724 + v8688)
  t306 = (v8766 - v8449)
  t307 = (v8774 - v8716)
  t308 = (v8782 - v8762)
  t309 = (v8790 * v7520)
  t310 = (v8802 - v8449)
  t311 = (v8676 + v8449)
  t312 = (v8810 - v8716)
  t313 = (v8818 + v8716)
  t314 = (v8826 - v8762)
  t315 = (v8752 - v8762)
  t316 = (v8834 + v8762)
  t317 = (v8842 - v8798)
  t318 = (v8850 - v8798)
  t319 = (v8858 + v8798)
  t320 = (v8874 - v8890)
  t321 = (v8882 + v8890)
  t322 = (v8910 + v8902)
  t323 = (v8945 * v8503)
  t324 = (v8949 + v8953)
  t325 = (v8963 + v8955)
  t326 = (v8955 + v6985)
  t327 = (v8973 - v8983)
  t328 = (v8995 + v8987)
  t329 = (v9005 * v8947)
  t330 = (v8983 + v9007)
  t331 = (v9019 + v9011)
  t332 = (v9052 * v8947)
  t333 = (v9058 + v9054)
  t334 = (v9081 - v9079)
  t335 = (v9091 + v9083)
  t336 = (v9079 + v8953)
  t337 = (v9111 + v9109)
  t338 = (v9093 * v8947)
  t339 = (v9113 + v9121)
  t340 = (v9144 + v8461)
  t341 = (v8461 - v9154)
  t342 = (v9166 + v9158)
  t343 = (v9168 * v8947)
  t344 = (v9158 - v9176)
  t345 = (v9188 + v9180)
  t346 = (v9180 - v9198)
  t347 = (v9210 + v9202)
  t348 = (v9212 * v4857)
  t349 = (v9202 - v9220)
  t350 = (v9232 + v9224)
  t351 = (v9224 - v9242)
  t352 = (v9254 + v9246)
  t353 = (v8455 + v5374)
  t354 = (v9268 + v9154)
  t355 = (v9276 + v9176)
  t356 = (v9284 + v9198)
  t357 = (v9292 + v9220)
  t358 = (v9300 + v9242)
  t359 = (v9324 + v9316)
  t360 = (v9326 + v7109)
  t361 = (v9508 * v9506)
  t362 = (v9514 >> 0x20)
  t363 = (v9523 >> 0x3c)
  t364 = (v9516 >> (zext<64>(extract<7:0>(v9525)) & 0x3f))
  t365 = (v9532 ^ v9510)
  t366 = (v9541 * v9506)
  t367 = (v9548 ^ v9502)
  t368 = (v9504 << 0x30)
  t369 = (v9559 | v9398)
  t370 = (v9573 * v9552)
  t371 = -(v9575)
  t372 = (v9591 * v9552)
  t373 = (v9597 ^ v9502)
  t374 = (v9599 ^ v9593)
  t375 = (v9613 * v9552)
  t376 = (v9619 - v9615)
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
  t468 = extract<63:56>(v2967)
  t469 = extract<55:48>(v2967)
  t470 = extract<47:40>(v2967)
  t471 = extract<39:32>(v2967)
  t472 = extract<31:24>(v2967)
  t473 = extract<23:16>(v2967)
  t474 = extract<15:8>(v2967)
  t475 = extract<63:56>(v3012)
  t476 = extract<55:48>(v3012)
  t477 = extract<47:40>(v3012)
  t478 = extract<39:32>(v3012)
  t479 = extract<31:24>(v3012)
  t480 = extract<23:16>(v3012)
  t481 = extract<15:8>(v3012)
  t482 = extract<31:0>(v3605)
  t483 = extract<63:56>(v3652)
  t484 = extract<55:48>(v3652)
  t485 = extract<47:40>(v3652)
  t486 = extract<39:32>(v3652)
  t487 = extract<31:24>(v3652)
  t488 = extract<23:16>(v3652)
  t489 = extract<15:8>(v3652)
  t490 = extract<31:0>(v3688)
  t491 = extract<63:56>(v3754)
  t492 = extract<55:48>(v3754)
  t493 = extract<47:40>(v3754)
  t494 = extract<39:32>(v3754)
  t495 = extract<31:24>(v3754)
  t496 = extract<23:16>(v3754)
  t497 = extract<15:8>(v3754)
  t498 = extract<63:56>(v3590)
  t499 = extract<55:48>(v3590)
  t500 = extract<47:40>(v3590)
  t501 = extract<39:32>(v3590)
  t502 = extract<31:24>(v3590)
  t503 = extract<23:16>(v3590)
  t504 = extract<15:8>(v3590)
  t505 = extract<31:0>(v3813)
  t506 = extract<63:56>(v3723)
  t507 = extract<55:48>(v3723)
  t508 = extract<47:40>(v3723)
  t509 = extract<39:32>(v3723)
  t510 = extract<31:24>(v3723)
  t511 = extract<23:16>(v3723)
  t512 = extract<15:8>(v3723)
  t513 = extract<63:56>(v3883)
  t514 = extract<55:48>(v3883)
  t515 = extract<47:40>(v3883)
  t516 = extract<39:32>(v3883)
  t517 = extract<31:24>(v3883)
  t518 = extract<23:16>(v3883)
  t519 = extract<15:8>(v3883)
  t520 = extract<31:0>(v3931)
  t521 = (v3970 - v3977)
  t522 = extract<31:0>(v4039)
  t523 = extract<31:0>(v4116)
  t524 = extract<63:56>(v4101)
  t525 = extract<55:48>(v4101)
  t526 = extract<47:40>(v4101)
  t527 = extract<39:32>(v4101)
  t528 = extract<31:24>(v4101)
  t529 = extract<23:16>(v4101)
  t530 = extract<15:8>(v4101)
  t531 = extract<31:0>(v4203)
  t532 = extract<63:56>(v4162)
  t533 = extract<55:48>(v4162)
  t534 = extract<47:40>(v4162)
  t535 = extract<39:32>(v4162)
  t536 = extract<31:24>(v4162)
  t537 = extract<23:16>(v4162)
  t538 = extract<15:8>(v4162)
  t539 = extract<31:0>(v4323)
  t540 = (v4371 - v4378)
  t541 = (0x1 & ((v4302 == 1) ? 0x1 : 0x0))
  t542 = zext<?>(v4392)
  t543 = (extract<31:0>(v4390) & v4393)
  t544 = extract<63:56>(v4397)
  t545 = extract<55:48>(v4397)
  t546 = extract<47:40>(v4397)
  t547 = extract<39:32>(v4397)
  t548 = extract<31:24>(v4396)
  t549 = extract<23:16>(v4396)
  t550 = extract<15:8>(v4396)
  t551 = extract<31:0>(v4436)
  t552 = extract<31:0>(v4513)
  t553 = extract<63:56>(v4498)
  t554 = extract<55:48>(v4498)
  t555 = extract<47:40>(v4498)
  t556 = extract<39:32>(v4498)
  t557 = extract<31:24>(v4498)
  t558 = extract<23:16>(v4498)
  t559 = extract<15:8>(v4498)
  t560 = extract<31:0>(v4600)
  t561 = extract<63:56>(v4559)
  t562 = extract<55:48>(v4559)
  t563 = extract<47:40>(v4559)
  t564 = extract<39:32>(v4559)
  t565 = extract<31:24>(v4559)
  t566 = extract<23:16>(v4559)
  t567 = extract<15:8>(v4559)
  t568 = extract<31:0>(v4713)
  t569 = (v4759 - v4766)
  t570 = (((v4692 == 1) ? 0x1 : 0x0) & 0x1)
  t571 = zext<?>(v4852)
  t572 = (extract<31:0>(v4783) & v4853)
  t573 = extract<63:56>(v4857)
  t574 = extract<55:48>(v4857)
  t575 = extract<47:40>(v4857)
  t576 = extract<39:32>(v4857)
  t577 = extract<31:24>(v4856)
  t578 = extract<23:16>(v4856)
  t579 = extract<15:8>(v4856)
  t580 = extract<63:56>(v5239)
  t581 = extract<55:48>(v5239)
  t582 = extract<47:40>(v5239)
  t583 = extract<39:32>(v5239)
  t584 = extract<63:56>(v5257)
  t585 = extract<55:48>(v5257)
  t586 = extract<47:40>(v5257)
  t587 = extract<39:32>(v5257)
  t588 = extract<31:24>(v5257)
  t589 = extract<23:16>(v5257)
  t590 = extract<15:8>(v5257)
  t591 = extract<63:56>(v5335)
  t592 = extract<55:48>(v5335)
  t593 = extract<47:40>(v5335)
  t594 = extract<39:32>(v5335)
  t595 = extract<31:24>(v5335)
  t596 = extract<23:16>(v5335)
  t597 = extract<15:8>(v5335)
  t598 = extract<63:56>(v5348)
  t599 = extract<55:48>(v5348)
  t600 = extract<47:40>(v5348)
  t601 = extract<39:32>(v5348)
  t602 = extract<31:24>(v5348)
  t603 = extract<23:16>(v5348)
  t604 = extract<15:8>(v5348)
  t605 = extract<63:56>(v5387)
  t606 = extract<55:48>(v5387)
  t607 = extract<47:40>(v5387)
  t608 = extract<39:32>(v5387)
  t609 = extract<31:24>(v5387)
  t610 = extract<23:16>(v5387)
  t611 = extract<15:8>(v5387)
  t612 = extract<63:56>(v5400)
  t613 = extract<55:48>(v5400)
  t614 = extract<47:40>(v5400)
  t615 = extract<39:32>(v5400)
  t616 = extract<31:24>(v5400)
  t617 = extract<23:16>(v5400)
  t618 = extract<15:8>(v5400)
  t619 = extract<63:56>(v5426)
  t620 = extract<55:48>(v5426)
  t621 = extract<47:40>(v5426)
  t622 = extract<39:32>(v5426)
  t623 = extract<31:24>(v5426)
  t624 = extract<23:16>(v5426)
  t625 = extract<15:8>(v5426)
  t626 = extract<63:56>(v5439)
  t627 = extract<55:48>(v5439)
  t628 = extract<47:40>(v5439)
  t629 = extract<39:32>(v5439)
  t630 = extract<31:24>(v5439)
  t631 = extract<23:16>(v5439)
  t632 = extract<15:8>(v5439)
  t633 = extract<31:0>(v6568)
  t634 = extract<63:56>(v6607)
  t635 = extract<55:48>(v6607)
  t636 = extract<47:40>(v6607)
  t637 = extract<39:32>(v6607)
  t638 = extract<31:24>(v6607)
  t639 = extract<23:16>(v6607)
  t640 = extract<15:8>(v6607)
  t641 = extract<31:0>(v6685)
  t642 = (extract<31:0>(v6713) & extract<31:0>(v6666))
  t643 = extract<63:56>(v6734)
  t644 = extract<55:48>(v6734)
  t645 = extract<47:40>(v6734)
  t646 = extract<39:32>(v6734)
  t647 = extract<31:24>(v6734)
  t648 = extract<23:16>(v6734)
  t649 = extract<15:8>(v6734)
  t650 = extract<63:56>(v6716)
  t651 = extract<55:48>(v6716)
  t652 = extract<47:40>(v6716)
  t653 = extract<39:32>(v6716)
  t654 = extract<31:24>(v6715)
  t655 = extract<23:16>(v6715)
  t656 = extract<15:8>(v6715)
  t657 = extract<31:0>(v6828)
  t658 = extract<63:56>(v7109)
  t659 = extract<55:48>(v7109)
  t660 = extract<47:40>(v7109)
  t661 = extract<39:32>(v7109)
  t662 = extract<31:24>(v7109)
  t663 = extract<23:16>(v7109)
  t664 = extract<15:8>(v7109)
  t665 = extract<63:56>(v7420)
  t666 = extract<55:48>(v7420)
  t667 = extract<47:40>(v7420)
  t668 = extract<39:32>(v7420)
  t669 = extract<31:24>(v7420)
  t670 = extract<23:16>(v7420)
  t671 = extract<15:8>(v7420)
  t672 = extract<63:56>(v7410)
  t673 = extract<55:48>(v7410)
  t674 = extract<47:40>(v7410)
  t675 = extract<39:32>(v7410)
  t676 = extract<31:24>(v7410)
  t677 = extract<23:16>(v7410)
  t678 = extract<15:8>(v7410)
  t679 = extract<63:56>(v7520)
  t680 = extract<55:48>(v7520)
  t681 = extract<47:40>(v7520)
  t682 = extract<39:32>(v7520)
  t683 = extract<31:24>(v7520)
  t684 = extract<23:16>(v7520)
  t685 = extract<15:8>(v7520)
  t686 = extract<63:56>(v7646)
  t687 = extract<55:48>(v7646)
  t688 = extract<47:40>(v7646)
  t689 = extract<39:32>(v7646)
  t690 = extract<31:24>(v7646)
  t691 = extract<23:16>(v7646)
  t692 = extract<15:8>(v7646)
  t693 = extract<31:0>(v7877)
  t694 = (extract<31:0>(v7877) + zext<?>(v7896))
  t695 = (v7902 - (v7886 + zext<?>(v7920)))
  t696 = extract<63:56>(v8012)
  t697 = extract<55:48>(v8012)
  t698 = extract<47:40>(v8012)
  t699 = extract<39:32>(v8012)
  t700 = extract<31:24>(v8012)
  t701 = extract<23:16>(v8012)
  t702 = extract<15:8>(v8012)
  t703 = extract<63:56>(v8374)
  t704 = extract<55:48>(v8374)
  t705 = extract<47:40>(v8374)
  t706 = extract<39:32>(v8374)
  t707 = extract<31:24>(v8374)
  t708 = extract<23:16>(v8374)
  t709 = extract<15:8>(v8374)
  t710 = extract<63:56>(v8595)
  t711 = extract<55:48>(v8595)
  t712 = extract<47:40>(v8595)
  t713 = extract<39:32>(v8595)
  t714 = extract<31:24>(v8595)
  t715 = extract<23:16>(v8595)
  t716 = extract<15:8>(v8595)
  t717 = extract<63:56>(v8926)
  t718 = extract<55:48>(v8926)
  t719 = extract<47:40>(v8926)
  t720 = extract<39:32>(v8926)
  t721 = extract<31:24>(v8926)
  t722 = extract<23:16>(v8926)
  t723 = extract<15:8>(v8926)
  t724 = extract<63:56>(v9033)
  t725 = extract<55:48>(v9033)
  t726 = extract<47:40>(v9033)
  t727 = extract<39:32>(v9033)
  t728 = extract<31:24>(v9033)
  t729 = extract<23:16>(v9033)
  t730 = extract<15:8>(v9033)
  t731 = extract<63:56>(v9060)
  t732 = extract<55:48>(v9060)
  t733 = extract<47:40>(v9060)
  t734 = extract<39:32>(v9060)
  t735 = extract<31:24>(v9060)
  t736 = extract<23:16>(v9060)
  t737 = extract<15:8>(v9060)
  t738 = extract<63:56>(v9125)
  t739 = extract<55:48>(v9125)
  t740 = extract<47:40>(v9125)
  t741 = extract<39:32>(v9125)
  t742 = extract<31:24>(v9125)
  t743 = extract<23:16>(v9125)
  t744 = extract<15:8>(v9125)
  t745 = extract<63:56>(v9380)
  t746 = extract<55:48>(v9380)
  t747 = extract<47:40>(v9380)
  t748 = extract<39:32>(v9380)
  t749 = extract<31:24>(v9380)
  t750 = extract<23:16>(v9380)
  t751 = extract<15:8>(v9380)
  t752 = extract<63:56>(v9418)
  t753 = extract<55:48>(v9418)
  t754 = extract<47:40>(v9418)
  t755 = extract<39:32>(v9418)
  t756 = extract<31:24>(v9418)
  t757 = extract<23:16>(v9418)
  t758 = extract<15:8>(v9418)
  t759 = extract<7:0>(v9566)
  t760 = (0x2 * extract<7:0>(v9566))
  t761 = (0x3 * extract<7:0>(v9566))
  t762 = (0x4 * extract<7:0>(v9566))
  t763 = (0x5 * extract<7:0>(v9566))
  t764 = (0x6 * extract<7:0>(v9566))
  t765 = (0x7 * extract<7:0>(v9566))
  t766 = (0x8 * extract<7:0>(v9566))
  t767 = (0x9 * extract<7:0>(v9566))
  t768 = (0xa * extract<7:0>(v9566))
  t769 = (0xb * extract<7:0>(v9566))
  t770 = (0xc * extract<7:0>(v9566))
  t771 = (0xd * extract<7:0>(v9566))
  t772 = (0xe * extract<7:0>(v9566))
  t773 = (0xf * extract<7:0>(v9566))
  t774 = (0x10 * extract<7:0>(v9566))
  t775 = (0x11 * extract<7:0>(v9566))
  t776 = (0x12 * extract<7:0>(v9566))
  t777 = (0x13 * extract<7:0>(v9566))
  t778 = (0x14 * extract<7:0>(v9566))
  t779 = (0x15 * extract<7:0>(v9566))
  t780 = (0x16 * extract<7:0>(v9566))
  t781 = (0x17 * extract<7:0>(v9566))
  t782 = (0x18 * extract<7:0>(v9566))
  t783 = (0x19 * extract<7:0>(v9566))
  t784 = (0x1a * extract<7:0>(v9566))
  t785 = (0x1b * extract<7:0>(v9566))
  t786 = (0x1c * extract<7:0>(v9566))
  t787 = (0x1d * extract<7:0>(v9566))
  t788 = (0x1e * extract<7:0>(v9566))
  t789 = (0x1f * extract<7:0>(v9566))
  t790 = (0x20 * extract<7:0>(v9566))
  t791 = (0x21 * extract<7:0>(v9566))
  t792 = (0x22 * extract<7:0>(v9566))
  t793 = (0x23 * extract<7:0>(v9566))
  t794 = (0x24 * extract<7:0>(v9566))
  t795 = (0x25 * extract<7:0>(v9566))
  t796 = (0x26 * extract<7:0>(v9566))
  t797 = (0x27 * extract<7:0>(v9566))
  t798 = (0x28 * extract<7:0>(v9566))
  t799 = (0x29 * extract<7:0>(v9566))
  t800 = (0x2a * extract<7:0>(v9566))
  t801 = (0x2b * extract<7:0>(v9566))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14023fe04: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141dcfb37: mov rbp, rsp
    rbp = v2770;

    // 0x141dcfb41: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x141dcfb4d: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141dcfb62: mov rsi, rax
    rsi = v2809;

    // 0x141dcfb8b: mov r9, rsi
    r9 = v2816;

    // 0x141dcfb9f: imul rsi, rdx
    rsi = v2880;

    // 0x141dcfba3: mov r10, rsi
    r10 = v2888;

    // 0x141dcfbe0: sub rax, r8
    rax = t1;

    // 0x141dcfbf7: add rax, rsi
    rax = t2;

    // 0x141dcfbfa: sub rax, r10
    rax = t3;

    // 0x141dcfbfd: imul rax, rdx
    rax = v3004;

    // 0x141dcfc38: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141dcfc45: mov r14, rdx
    r14 = v3098;

    // 0x141dcfc4b: mov rcx, rdx
    rcx = v3098;

    // 0x141dcfc4e: mov r8, rdx
    r8 = v3098;

    // 0x141dcfc66: mov rax, r15
    rax = v3140;

    // 0x141dcfc74: mov rdx, rdi
    rdx = v3153;

    // 0x141dcfc86: add rdx, r9
    rdx = v3166;

    // 0x141dcfc89: mov r9, rdx
    r9 = v3181;

    // 0x141dcfc8c: add rdx, rax
    rdx = v3146;

    // 0x141dcfca9: mov rax, rdx
    rax = v3191;

    // 0x141dcfcaf: add rax, rax
    rax = v3219;

    // 0x141dcfcb2: add rdx, r10
    rdx = v3215;

    // 0x141dcfcb5: mov r13, rdx
    r13 = v3234;

    // 0x141dcfcb8: sub rdx, rax
    rdx = v3234;

    // 0x141dcfcd5: mov r10, rbx
    r10 = v3208;

    // 0x141dcfce0: mov rax, r8
    rax = v3113;

    // 0x141dcfd59: mov rax, qword ptr [rbp - 0x58]
    rax = v2792;

    // 0x141dcfd5d: sub rsi, rax
    rsi = t4;

    // 0x141dcfd60: add rsi, rdx
    rsi = t5;

    // 0x141dcfd6e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2888;

    // 0x141dcfd72: sub rsi, rdx
    rsi = t6;

    // 0x141dcfd75: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3012;

    // 0x141dcfd79: sub rsi, rdi
    rsi = t7;

    // 0x141dcfd7c: add rsi, r10
    rsi = t8;

    // 0x141dcfd7f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2816;

    // 0x141dcfd83: add rcx, rax
    rcx = t9;

    // 0x141dcfd86: add rcx, rdx
    rcx = t10;

    // 0x141dcfd89: add rcx, rdi
    rcx = t11;

    // 0x141dcfd8c: mov r8, rcx
    r8 = v3568;

    // 0x141dcfd8f: imul rsi, qword ptr [rbp - 0x18]
    rsi = v3542;

    // 0x141dcfd94: mov r15, qword ptr [rbp - 0x50]
    r15 = v2673;

    // 0x141dcfd98: mov rcx, qword ptr [r15 + 0x30]
    rcx = v2050;

    // 0x141dcfda6: mov rdi, rcx
    rdi = v3584;

    // 0x141dcfda9: mov r10, rcx
    r10 = v3584;

    // 0x141dcfdac: xor rdi, rax
    rdi = t12;

    // 0x141dcfdaf: imul rdi, rax
    rdi = t13;

    // 0x141dcfdb3: mov rdx, rdi
    rdx = v3599;

    // 0x141dcfdb6: shr rdx, 0x3c
    rdx = t14;

    // 0x141dcfdba: mov r12, qword ptr [rbp - 0x80]
    r12 = v2805;

    // 0x141dcfdc7: mov r11, rdi
    r11 = v3599;

    // 0x141dcfdcc: shr r11, cl
    r11 = t15;

    // 0x141dcfdcf: mov ecx, edx
    rcx = t16;

    // 0x141dcfdd1: shr r11, cl
    r11 = t17;

    // 0x141dcfdd4: add r8, rsi
    r8 = t18;

    // 0x141dcfde5: mov r8, r10
    r8 = v3590;

    // 0x141dcfde8: xor r8, rsi
    r8 = t19;

    // 0x141dcfdeb: imul r8, rsi
    r8 = t20;

    // 0x141dcfdef: mov rdx, r8
    rdx = v3682;

    // 0x141dcfdf2: shr rdx, 0x3c
    rdx = t21;

    // 0x141dcfdf6: mov r9, r8
    r9 = v3682;

    // 0x141dcfdfb: shr r9, cl
    r9 = t22;

    // 0x141dcfdfe: mov ecx, edx
    rcx = t23;

    // 0x141dcfe00: shr r9, cl
    r9 = t24;

    // 0x141dcfe03: xor r11, rdi
    r11 = t25;

    // 0x141dcfe06: imul r11, rax
    r11 = t26;

    // 0x141dcfe0a: xor r9, r8
    r9 = t27;

    // 0x141dcfe0d: imul r9, rsi
    r9 = t28;

    // 0x141dcfe11: xor r9, r11
    r9 = t29;

    // 0x141dcfe20: xor rax, r9
    rax = t30;

    // 0x141dcfe2a: setne cl
    rcx = t31;

    // 0x141dcfe3f: mov rsi, r10
    rsi = v3590;

    // 0x141dcfe42: xor rsi, rax
    rsi = t32;

    // 0x141dcfe45: imul rsi, rax
    rsi = t33;

    // 0x141dcfe49: mov rdx, rsi
    rdx = v3807;

    // 0x141dcfe4c: shr rdx, 0x3c
    rdx = t34;

    // 0x141dcfe50: mov rdi, rsi
    rdi = v3807;

    // 0x141dcfe58: shr rdi, cl
    rdi = t35;

    // 0x141dcfe5b: mov ecx, edx
    rcx = t36;

    // 0x141dcfe5d: shr rdi, cl
    rdi = t37;

    // 0x141dcfe60: xor rdi, rsi
    rdi = t38;

    // 0x141dcfe63: imul rdi, rax
    rdi = t39;

    // 0x141dcfe6e: xor rdi, r11
    rdi = t40;

    // 0x141dcfe7d: xor rax, rdi
    rax = t41;

    // 0x141dcfe87: setne cl
    rcx = t42;

    // 0x141dcfe98: mov rsi, r10
    rsi = v3590;

    // 0x141dcfe9b: xor rsi, rax
    rsi = t43;

    // 0x141dcfe9e: imul rsi, rax
    rsi = t44;

    // 0x141dcfea2: mov rdx, rsi
    rdx = v3925;

    // 0x141dcfea5: shr rdx, 0x3c
    rdx = t45;

    // 0x141dcfea9: mov rdi, rsi
    rdi = v3925;

    // 0x141dcfeae: shr rdi, cl
    rdi = t46;

    // 0x141dcfeb1: mov ecx, edx
    rcx = t47;

    // 0x141dcfeb3: shr rdi, cl
    rdi = t48;

    // 0x141dcfeb6: xor rdi, rsi
    rdi = t49;

    // 0x141dcfeb9: imul rdi, rax
    rdi = t50;

    // 0x141dcfebd: xor rdi, r11
    rdi = t51;

    // 0x141dcfed2: sete cl
    rcx = t52;

    // 0x141dcfed9: setne r14b
    r14 = t53;

    // 0x141dcfedd: mov rcx, qword ptr [r15 + 0x88]
    rcx = v2058;

    // 0x141dcfee4: mov rdx, r15
    rdx = v3582;

    // 0x141dcfef1: mov rdi, rcx
    rdi = v4016;

    // 0x141dcfef4: mov r8, rcx
    r8 = v4016;

    // 0x141dcfef7: xor rdi, rax
    rdi = t54;

    // 0x141dcfefa: imul rdi, rax
    rdi = t55;

    // 0x141dcfefe: mov rsi, rdi
    rsi = v4033;

    // 0x141dcff01: shr rsi, 0x3c
    rsi = t56;

    // 0x141dcff10: mov r9, rdi
    r9 = v4033;

    // 0x141dcff16: shr r9, cl
    r9 = t57;

    // 0x141dcff19: mov ecx, esi
    rcx = t58;

    // 0x141dcff1b: shr r9, cl
    r9 = t59;

    // 0x141dcff1e: xor r9, rdi
    r9 = t60;

    // 0x141dcff21: imul r9, rax
    r9 = t61;

    // 0x141dcff25: mov r10, r9
    r10 = v4091;

    // 0x141dcff32: mov rdi, r8
    rdi = v4024;

    // 0x141dcff35: mov r9, r8
    r9 = v4024;

    // 0x141dcff38: xor rdi, rax
    rdi = t62;

    // 0x141dcff3b: imul rdi, rax
    rdi = t63;

    // 0x141dcff3f: mov rsi, rdi
    rsi = v4110;

    // 0x141dcff42: shr rsi, 0x3c
    rsi = t64;

    // 0x141dcff46: mov r8, rdi
    r8 = v4110;

    // 0x141dcff4c: shr r8, cl
    r8 = t65;

    // 0x141dcff4f: mov ecx, esi
    rcx = t66;

    // 0x141dcff51: shr r8, cl
    r8 = t67;

    // 0x141dcff54: xor r8, rdi
    r8 = t68;

    // 0x141dcff57: imul r8, rax
    r8 = t69;

    // 0x141dcff5b: xor r8, r10
    r8 = t70;

    // 0x141dcff5e: mov r11, r10
    r11 = v4095;

    // 0x141dcff6b: xor rax, r8
    rax = t71;

    // 0x141dcff78: mov r8, r9
    r8 = v4101;

    // 0x141dcff7b: mov r10, r9
    r10 = v4101;

    // 0x141dcff82: xor r8, rdi
    r8 = t72;

    // 0x141dcff85: imul r8, rdi
    r8 = t73;

    // 0x141dcff89: mov rsi, r8
    rsi = v4197;

    // 0x141dcff8c: shr rsi, 0x3c
    rsi = t74;

    // 0x141dcff90: mov r9, r8
    r9 = v4197;

    // 0x141dcff9a: shr r9, cl
    r9 = t75;

    // 0x141dcff9d: mov ecx, esi
    rcx = t76;

    // 0x141dcff9f: shr r9, cl
    r9 = t77;

    // 0x141dcffa2: xor r9, r8
    r9 = t78;

    // 0x141dcffa5: imul r9, rdi
    r9 = t79;

    // 0x141dcffa9: xor r9, r11
    r9 = t80;

    // 0x141dcffac: mov rbx, r11
    rbx = v4162;

    // 0x141dcffc0: xor rcx, r9
    rcx = t81;

    // 0x141dcffc6: mov r11, qword ptr [rbp - 0x40]
    r11 = v2835;

    // 0x141dcffd1: or rcx, rax
    rcx = t82;

    // 0x141dcffd4: sete al
    rax = t83;

    // 0x141dcffe1: mov r8, r10
    r8 = v4177;

    // 0x141dcffe4: xor r8, rdi
    r8 = t84;

    // 0x141dcffe7: imul r8, rdi
    r8 = t85;

    // 0x141dcffeb: mov rsi, r8
    rsi = v4317;

    // 0x141dcffee: shr rsi, 0x3c
    rsi = t86;

    // 0x141dcfff2: mov r9, r8
    r9 = v4317;

    // 0x141dcfff8: shr r9, cl
    r9 = t87;

    // 0x141dcfffb: mov ecx, esi
    rcx = t88;

    // 0x141dcfffd: shr r9, cl
    r9 = t89;

    // 0x141dd0000: xor r9, r8
    r9 = t90;

    // 0x141dd0003: imul r9, rdi
    r9 = t91;

    // 0x141dd000a: and cl, al
    rcx = t92;

    // 0x141dd000c: xor r9, rbx
    r9 = t93;

    // 0x141dd0021: sete sil
    rsi = t94;

    // 0x141dd0025: movzx eax, cl
    rax = t95;

    // 0x141dd0028: and esi, eax
    rsi = t96;

    // 0x141dd002e: mov rcx, qword ptr [rdx + 0x150]
    rcx = v2403;

    // 0x141dd003f: mov rdi, rcx
    rdi = v4415;

    // 0x141dd0042: mov r8, rcx
    r8 = v4415;

    // 0x141dd0045: xor rdi, rax
    rdi = t97;

    // 0x141dd0048: imul rdi, rax
    rdi = t98;

    // 0x141dd004c: mov rsi, rdi
    rsi = v4430;

    // 0x141dd004f: shr rsi, 0x3c
    rsi = t99;

    // 0x141dd0053: mov r11, r12
    r11 = v3612;

    // 0x141dd005e: mov r9, rdi
    r9 = v4430;

    // 0x141dd0064: shr r9, cl
    r9 = t100;

    // 0x141dd0067: mov ecx, esi
    rcx = t101;

    // 0x141dd0069: shr r9, cl
    r9 = t102;

    // 0x141dd006c: xor r9, rdi
    r9 = t103;

    // 0x141dd006f: imul r9, rax
    r9 = t104;

    // 0x141dd0073: mov r10, r9
    r10 = v4488;

    // 0x141dd0080: mov rdi, r8
    rdi = v4421;

    // 0x141dd0083: mov r9, r8
    r9 = v4421;

    // 0x141dd0086: xor rdi, rax
    rdi = t105;

    // 0x141dd0089: imul rdi, rax
    rdi = t106;

    // 0x141dd008d: mov rsi, rdi
    rsi = v4507;

    // 0x141dd0090: shr rsi, 0x3c
    rsi = t107;

    // 0x141dd0094: mov r8, rdi
    r8 = v4507;

    // 0x141dd009a: shr r8, cl
    r8 = t108;

    // 0x141dd009d: mov ecx, esi
    rcx = t109;

    // 0x141dd009f: shr r8, cl
    r8 = t110;

    // 0x141dd00a2: xor r8, rdi
    r8 = t111;

    // 0x141dd00a5: imul r8, rax
    r8 = t112;

    // 0x141dd00a9: xor r8, r10
    r8 = t113;

    // 0x141dd00ac: mov r15, r10
    r15 = v4492;

    // 0x141dd00b9: xor rax, r8
    rax = t114;

    // 0x141dd00c6: mov r8, r9
    r8 = v4498;

    // 0x141dd00c9: mov r10, r9
    r10 = v4498;

    // 0x141dd00d3: xor r8, rdi
    r8 = t115;

    // 0x141dd00d6: imul r8, rdi
    r8 = t116;

    // 0x141dd00da: mov rsi, r8
    rsi = v4594;

    // 0x141dd00dd: shr rsi, 0x3c
    rsi = t117;

    // 0x141dd00e1: mov r9, r8
    r9 = v4594;

    // 0x141dd00eb: shr r9, cl
    r9 = t118;

    // 0x141dd00ee: mov ecx, esi
    rcx = t119;

    // 0x141dd00f0: shr r9, cl
    r9 = t120;

    // 0x141dd00f3: xor r9, r8
    r9 = t121;

    // 0x141dd00f6: imul r9, rdi
    r9 = t122;

    // 0x141dd00fa: xor r9, r15
    r9 = t123;

    // 0x141dd010e: xor rcx, r9
    rcx = t124;

    // 0x141dd0114: mov rbx, r11
    rbx = v4443;

    // 0x141dd0117: mov r11, qword ptr [rbp - 0x60]
    r11 = v2952;

    // 0x141dd0122: or rcx, rax
    rcx = t125;

    // 0x141dd0125: sete al
    rax = t126;

    // 0x141dd0132: mov r8, r10
    r8 = v4574;

    // 0x141dd0135: xor r8, rdi
    r8 = t127;

    // 0x141dd0138: imul r8, rdi
    r8 = t128;

    // 0x141dd013c: mov rsi, r8
    rsi = v4707;

    // 0x141dd013f: shr rsi, 0x3c
    rsi = t129;

    // 0x141dd0143: mov r9, r8
    r9 = v4707;

    // 0x141dd0149: shr r9, cl
    r9 = t130;

    // 0x141dd014c: mov ecx, esi
    rcx = t131;

    // 0x141dd014e: shr r9, cl
    r9 = t132;

    // 0x141dd0151: xor r9, r8
    r9 = t133;

    // 0x141dd0154: imul r9, rdi
    r9 = t134;

    // 0x141dd0158: and al, r11b
    rax = t135;

    // 0x141dd015b: xor r9, r15
    r9 = t136;

    // 0x141dd016e: sete r13b
    r13 = t137;

    // 0x141dd0180: mov r9, rcx
    r9 = v4785;

    // 0x141dd0183: mov r15, rcx
    r15 = v4785;

    // 0x141dd018d: mov rdi, r9
    rdi = v4800;

    // 0x141dd0196: mov r11, rbx
    r11 = v4672;

    // 0x141dd019f: mov rsi, r9
    rsi = v4800;

    // 0x141dd01ac: movzx eax, al
    rax = t138;

    // 0x141dd01af: and r13d, eax
    r13 = t139;

    // 0x141dd01ca: mov r8, r15
    r8 = v4791;

    // 0x141dd01d4: mov rdi, r8
    rdi = v4897;

    // 0x141dd01db: mov r9, r8
    r9 = v4897;

    // 0x141dd01f2: mov r10, r9
    r10 = v4937;

    // 0x141dd020c: mov rsi, r15
    rsi = v4791;

    // 0x141dd020f: mov rax, r15
    rax = v4791;

    // 0x141dd0220: mov rdi, rsi
    rdi = v4983;

    // 0x141dd0227: mov r9, rsi
    r9 = v4983;

    // 0x141dd023e: mov r15, r10
    r15 = v4948;

    // 0x141dd025b: mov r10, qword ptr [rbp - 0x18]
    r10 = v3085;

    // 0x141dd027a: mov rdi, rax
    rdi = v5089;

    // 0x141dd0281: mov r12, rax
    r12 = v5089;

    // 0x141dd02be: mov rax, qword ptr [rbp - 0x48]
    rax = v3901;

    // 0x141dd02c2: or rax, qword ptr [rbp - 0x30]
    rax = t140;

    // 0x141dd02c6: or r14, rax
    r14 = t141;

    // 0x141dd02d8: mov rsi, rax
    rsi = v5210;

    // 0x141dd02de: or rsi, qword ptr [rbp - 0x28]
    rsi = v5225;

    // 0x141dd02e2: or r13, rdi
    r13 = v4857;

    // 0x141dd02ec: or rsi, r13
    rsi = t142;

    // 0x141dd02f6: or r14, qword ptr [rbp - 0x20]
    r14 = t143;

    // 0x141dd02fa: or r14, rsi
    r14 = t144;

    // 0x141dd0307: imul rax, r14
    rax = t145;

    // 0x141dd0315: add rcx, rax
    rcx = t146;

    // 0x141dd0318: mov rax, qword ptr [rbp - 0x50]
    rax = v2673;

    // 0x141dd032b: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x141dd0332: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x141dd033d: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x141dd0348: mov rcx, qword ptr [rax + 0xa8]
    rcx = v2315;

    // 0x141dd0356: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x141dd0364: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x141dd0372: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x141dd038e: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x141dd039c: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x141dd03b4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3652;

    // 0x141dd03ca: mov rdx, rax
    rdx = v5456;

    // 0x141dd03ea: or rsi, rcx
    rsi = v5471;

    // 0x141dd03f0: mov r10, rax
    r10 = v5456;

    // 0x141dd0415: or rsi, rcx
    rsi = v5577;

    // 0x141dd0418: mov r8, qword ptr [rbp - 0x58]
    r8 = v2792;

    // 0x141dd0423: sub r8, rcx
    r8 = t147;

    // 0x141dd0433: add r12, r8
    r12 = t148;

    // 0x141dd0440: add r9, r12
    r9 = t149;

    // 0x141dd0443: mov r12, rcx
    r12 = v5593;

    // 0x141dd0449: imul r12, qword ptr [rbp - 0x40]
    r12 = v5632;

    // 0x141dd044e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3085;

    // 0x141dd0452: imul r9, rdi
    r9 = v5622;

    // 0x141dd0456: mov r11, rax
    r11 = v5456;

    // 0x141dd0459: mov rcx, rax
    rcx = v5456;

    // 0x141dd0466: add rax, r13
    rax = v5661;

    // 0x141dd0480: mov r13, rcx
    r13 = v5654;

    // 0x141dd048b: or r13, rax
    r13 = v5684;

    // 0x141dd049f: mov r15, qword ptr [rbp - 0x80]
    r15 = v2805;

    // 0x141dd04a6: add rax, r8
    rax = t150;

    // 0x141dd04b3: add rcx, rax
    rcx = t151;

    // 0x141dd04b6: imul rcx, rdi
    rcx = v5755;

    // 0x141dd04dc: or rdx, rdi
    rdx = v5788;

    // 0x141dd0517: or rdx, rax
    rdx = v5882;

    // 0x141dd0527: mov r11, qword ptr [rbp - 0x58]
    r11 = v2792;

    // 0x141dd052b: add rcx, r11
    rcx = t152;

    // 0x141dd052e: sub rcx, rdx
    rcx = t153;

    // 0x141dd053b: add rax, rcx
    rax = t154;

    // 0x141dd053e: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2835;

    // 0x141dd0542: imul rax, rbx
    rax = v5934;

    // 0x141dd0546: add rax, rdx
    rax = t155;

    // 0x141dd0556: mov r8, qword ptr [rbp - 0xc0]
    r8 = v5374;

    // 0x141dd055d: mov rdx, r8
    rdx = v5965;

    // 0x141dd0560: sub rdx, rax
    rdx = t156;

    // 0x141dd0563: add rdx, rcx
    rdx = t157;

    // 0x141dd0566: mov rcx, r14
    rcx = v5855;

    // 0x141dd0569: sub rcx, rax
    rcx = t158;

    // 0x141dd056c: mov r13, qword ptr [rbp - 0x60]
    r13 = v2952;

    // 0x141dd0570: imul rcx, r13
    rcx = v5987;

    // 0x141dd0574: add rax, rcx
    rax = t159;

    // 0x141dd0577: sub rdx, rcx
    rdx = t160;

    // 0x141dd0584: add rcx, rdx
    rcx = t161;

    // 0x141dd0587: mov r10, qword ptr [rbp - 0x18]
    r10 = v3085;

    // 0x141dd058b: imul rcx, r10
    rcx = v6019;

    // 0x141dd05a4: mov r12, r15
    r12 = v5736;

    // 0x141dd05c7: imul rax, rbx
    rax = v6076;

    // 0x141dd05ce: mov r15, qword ptr [rbp - 0x90]
    r15 = v2967;

    // 0x141dd05d5: mov rcx, r15
    rcx = v6096;

    // 0x141dd05d8: sub rcx, rax
    rcx = t162;

    // 0x141dd05e5: add rsi, rcx
    rsi = t163;

    // 0x141dd05f5: mov rdi, r8
    rdi = v5965;

    // 0x141dd05f8: mov r9, r8
    r9 = v5965;

    // 0x141dd05fe: sub rdi, r11
    rdi = t164;

    // 0x141dd0601: add rdi, rcx
    rdi = t165;

    // 0x141dd0604: imul rsi, r13
    rsi = v6110;

    // 0x141dd0608: sub rdi, rsi
    rdi = t166;

    // 0x141dd0615: add rcx, rdi
    rcx = t167;

    // 0x141dd0618: add rax, r11
    rax = t168;

    // 0x141dd061b: add rax, rsi
    rax = t169;

    // 0x141dd061e: imul rcx, r10
    rcx = v6169;

    // 0x141dd0622: add rax, rcx
    rax = t170;

    // 0x141dd0661: imul rax, rbx
    rax = v6248;

    // 0x141dd0668: mov rcx, r14
    rcx = v5855;

    // 0x141dd066e: mov r14, qword ptr [rbp - 0xe0]
    r14 = v5361;

    // 0x141dd0678: mov rsi, rcx
    rsi = v6280;

    // 0x141dd0688: imul rcx, r13
    rcx = v6292;

    // 0x141dd06b2: imul rdi, r10
    rdi = v6331;

    // 0x141dd06e3: imul rdi, rbx
    rdi = v6395;

    // 0x141dd071a: imul r8, r10
    r8 = v6434;

    // 0x141dd072f: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2922;

    // 0x141dd0736: or rcx, r10
    rcx = v6027;

    // 0x141dd0746: mov rdx, r15
    rdx = v6096;

    // 0x141dd0749: sub rdx, rax
    rdx = t171;

    // 0x141dd0756: add rsi, rdx
    rsi = t172;

    // 0x141dd0759: imul rsi, rcx
    rsi = v6523;

    // 0x141dd075d: add rax, r11
    rax = t173;

    // 0x141dd0760: add rax, rsi
    rax = t174;

    // 0x141dd076d: mov r8, qword ptr [rbp - 0x68]
    r8 = v3590;

    // 0x141dd0771: xor r8, rsi
    r8 = t175;

    // 0x141dd0774: imul r8, rsi
    r8 = t176;

    // 0x141dd0778: mov rdi, r8
    rdi = v6562;

    // 0x141dd077b: shr rdi, 0x3c
    rdi = t177;

    // 0x141dd077f: mov rdx, r8
    rdx = v6562;

    // 0x141dd0785: shr rdx, cl
    rdx = t178;

    // 0x141dd0788: mov ecx, edi
    rcx = t179;

    // 0x141dd078a: shr rdx, cl
    rdx = t180;

    // 0x141dd078d: xor rdx, r8
    rdx = t181;

    // 0x141dd0790: imul rdx, rsi
    rdx = t182;

    // 0x141dd0794: xor rdx, qword ptr [rbp - 0x130]
    rdx = t183;

    // 0x141dd07a9: add r8, rdx
    r8 = t184;

    // 0x141dd07ae: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3883;

    // 0x141dd07b5: or rcx, qword ptr [rbp - 0x88]
    rcx = t185;

    // 0x141dd07d0: sete sil
    rsi = t186;

    // 0x141dd07de: mov r10, qword ptr [rbp - 0x70]
    r10 = v4101;

    // 0x141dd07e2: xor r10, r9
    r10 = t187;

    // 0x141dd07e5: imul r10, r9
    r10 = t188;

    // 0x141dd07e9: mov rax, r10
    rax = v6679;

    // 0x141dd07ec: shr rax, 0x3c
    rax = t189;

    // 0x141dd07f0: mov rdx, r10
    rdx = v6679;

    // 0x141dd07f6: shr rdx, cl
    rdx = t190;

    // 0x141dd07f9: mov ecx, eax
    rcx = t191;

    // 0x141dd07fb: shr rdx, cl
    rdx = t192;

    // 0x141dd07fe: mov rax, qword ptr [rbp - 0x38]
    rax = v4001;

    // 0x141dd0802: and eax, esi
    rax = t193;

    // 0x141dd0804: xor rdx, r10
    rdx = t194;

    // 0x141dd0807: imul rdx, r9
    rdx = t195;

    // 0x141dd080b: xor rdx, qword ptr [rbp - 0x120]
    rdx = t196;

    // 0x141dd0816: imul r8, rax
    r8 = t197;

    // 0x141dd081a: mov r13, rax
    r13 = v6716;

    // 0x141dd082b: sub rsi, r8
    rsi = t198;

    // 0x141dd082e: imul rsi, qword ptr [rbp - 0x28]
    rsi = v6771;

    // 0x141dd0833: add rsi, r8
    rsi = t199;

    // 0x141dd0836: mov rax, rdx
    rax = v6734;

    // 0x141dd0839: sub rax, rsi
    rax = t200;

    // 0x141dd0846: add r8, rax
    r8 = t201;

    // 0x141dd0853: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4498;

    // 0x141dd085a: xor rbx, r10
    rbx = t202;

    // 0x141dd085d: imul rbx, r10
    rbx = t203;

    // 0x141dd0861: mov rax, rbx
    rax = v6822;

    // 0x141dd0864: shr rax, 0x3c
    rax = t204;

    // 0x141dd0868: mov r9, rbx
    r9 = v6822;

    // 0x141dd086b: mov cl, byte ptr [rbp - 2]
    rcx = t205;

    // 0x141dd086e: shr r9, cl
    r9 = t206;

    // 0x141dd0871: mov ecx, eax
    rcx = t207;

    // 0x141dd0873: shr r9, cl
    r9 = t208;

    // 0x141dd0876: imul r8, qword ptr [rbp - 0x20]
    r8 = t209;

    // 0x141dd087b: add r8, rsi
    r8 = t210;

    // 0x141dd087e: xor r9, rbx
    r9 = t211;

    // 0x141dd0881: imul r9, r10
    r9 = t212;

    // 0x141dd0885: xor r9, qword ptr [rbp - 0x108]
    r9 = t213;

    // 0x141dd0896: sub rbx, r8
    rbx = t214;

    // 0x141dd0899: mov r14, qword ptr [rbp - 0x30]
    r14 = v5197;

    // 0x141dd089d: imul rbx, r14
    rbx = v6888;

    // 0x141dd08a1: sub r9, r8
    r9 = t215;

    // 0x141dd08a4: sub r9, rbx
    r9 = t216;

    // 0x141dd08b1: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4791;

    // 0x141dd08bf: mov rax, rcx
    rax = v6929;

    // 0x141dd08c6: mov rdi, rcx
    rdi = v6929;

    // 0x141dd08c9: mov r10, rcx
    r10 = v6929;

    // 0x141dd08e1: add rax, r9
    rax = t217;

    // 0x141dd08f9: mov r11, qword ptr [rbp - 0x98]
    r11 = v4857;

    // 0x141dd0900: imul rax, r11
    rax = t218;

    // 0x141dd0904: lea rcx, [rbx + rax]
    rcx = t219;

    // 0x141dd0908: add rcx, r8
    rcx = t220;

    // 0x141dd090b: mov rsi, rdi
    rsi = v6985;

    // 0x141dd090e: sub rsi, r8
    rsi = t221;

    // 0x141dd0911: sub rsi, rbx
    rsi = t222;

    // 0x141dd0914: sub rsi, rax
    rsi = t223;

    // 0x141dd0921: sub rax, rcx
    rax = t224;

    // 0x141dd0924: mov r15, qword ptr [rbp - 0x48]
    r15 = v5210;

    // 0x141dd0928: imul rax, r15
    rax = v7047;

    // 0x141dd092c: sub rsi, rax
    rsi = t225;

    // 0x141dd0939: add r8, rsi
    r8 = t226;

    // 0x141dd093c: add rcx, qword ptr [rbp - 0x78]
    rcx = t227;

    // 0x141dd0940: add rcx, rax
    rcx = t228;

    // 0x141dd094d: add rax, rcx
    rax = t229;

    // 0x141dd0958: add rax, r8
    rax = v7097;

    // 0x141dd0968: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5842;

    // 0x141dd0971: mov rcx, r13
    rcx = v6756;

    // 0x141dd0994: sub r9, rdx
    r9 = v7168;

    // 0x141dd09a1: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5335;

    // 0x141dd09a8: imul r8, rdi
    r8 = t230;

    // 0x141dd09b5: mov r12, qword ptr [rbp - 0xb0]
    r12 = v6033;

    // 0x141dd09bc: mov rsi, r12
    rsi = v7205;

    // 0x141dd09c2: lea rcx, [r9 + rdi]
    rcx = v7182;

    // 0x141dd09c6: add r8, r9
    r8 = v7184;

    // 0x141dd09c9: add rsi, r9
    rsi = v7172;

    // 0x141dd09cc: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5650;

    // 0x141dd09d3: add r9, r10
    r9 = v7234;

    // 0x141dd09d6: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4279;

    // 0x141dd09de: sub rcx, r9
    rcx = v7216;

    // 0x141dd09e1: mov r10, rcx
    r10 = v7250;

    // 0x141dd09e4: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4397;

    // 0x141dd09e8: imul r10, rbx
    r10 = t231;

    // 0x141dd09ec: sub r8, r9
    r8 = v7218;

    // 0x141dd09ef: sub r8, r10
    r8 = t232;

    // 0x141dd09f2: imul r8, r14
    r8 = v7274;

    // 0x141dd09f6: sub rsi, r9
    rsi = v7226;

    // 0x141dd09f9: sub rsi, r10
    rsi = t233;

    // 0x141dd09fc: add r10, r8
    r10 = t234;

    // 0x141dd09ff: sub rsi, r8
    rsi = t235;

    // 0x141dd0a02: add rax, rdx
    rax = v7147;

    // 0x141dd0a05: add rax, r9
    rax = v7246;

    // 0x141dd0a08: sub rcx, r10
    rcx = t236;

    // 0x141dd0a0b: add rax, r10
    rax = v7302;

    // 0x141dd0a0e: mov r8, rcx
    r8 = v7334;

    // 0x141dd0a11: imul r8, r11
    r8 = t237;

    // 0x141dd0a15: mov r14, r11
    r14 = v7003;

    // 0x141dd0a18: sub rsi, r8
    rsi = t238;

    // 0x141dd0a1b: sub rcx, r8
    rcx = t239;

    // 0x141dd0a1e: add rax, r8
    rax = t240;

    // 0x141dd0a21: imul rsi, r15
    rsi = v7358;

    // 0x141dd0a25: mov r13, r15
    r13 = v7055;

    // 0x141dd0a28: sub rcx, rsi
    rcx = t241;

    // 0x141dd0a2b: add rax, rsi
    rax = t242;

    // 0x141dd0a2e: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5163;

    // 0x141dd0a39: add rax, rcx
    rax = v7396;

    // 0x141dd0a3c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2673;

    // 0x141dd0a40: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7109;

    // 0x141dd0a4b: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6716;

    // 0x141dd0a4f: mov rdx, r12
    rdx = v7205;

    // 0x141dd0a72: sub rsi, r12
    rsi = v7460;

    // 0x141dd0a7f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3590;

    // 0x141dd0a83: imul r9, rcx
    r9 = t243;

    // 0x141dd0a87: lea r8, [rsi + rcx]
    r8 = v7474;

    // 0x141dd0a8b: add r9, rsi
    r9 = v7476;

    // 0x141dd0a8e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6207;

    // 0x141dd0a96: add rsi, qword ptr [rbp - 0x118]
    rsi = v5348;

    // 0x141dd0aa1: sub r8, r10
    r8 = v7480;

    // 0x141dd0aa4: mov r11, r8
    r11 = v7506;

    // 0x141dd0aa7: imul r11, rbx
    r11 = t244;

    // 0x141dd0aab: or r14, qword ptr [rbp - 0x30]
    r14 = t245;

    // 0x141dd0aaf: sub r9, r10
    r9 = v7482;

    // 0x141dd0ab2: sub r9, r11
    r9 = t246;

    // 0x141dd0ab5: imul r9, r14
    r9 = t247;

    // 0x141dd0abd: sub rsi, r10
    rsi = v7494;

    // 0x141dd0ac0: sub rsi, r11
    rsi = t248;

    // 0x141dd0ac3: sub rsi, r9
    rsi = t249;

    // 0x141dd0ac6: add r9, r11
    r9 = t250;

    // 0x141dd0ac9: add rax, r12
    rax = v7205;

    // 0x141dd0acc: add rax, r10
    rax = v7502;

    // 0x141dd0acf: sub r8, r9
    r8 = t251;

    // 0x141dd0ad2: add rax, r9
    rax = v7582;

    // 0x141dd0ad5: imul rsi, r13
    rsi = v7574;

    // 0x141dd0ad9: sub r8, rsi
    r8 = t252;

    // 0x141dd0adc: add rax, rsi
    rax = t253;

    // 0x141dd0ae3: add rax, r8
    rax = v7634;

    // 0x141dd0ae6: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2673;

    // 0x141dd0af8: mov r9, qword ptr [rbp - 0x80]
    r9 = v2805;

    // 0x141dd0aff: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4101;

    // 0x141dd0b03: sub rcx, rsi
    rcx = t254;

    // 0x141dd0b10: add rax, rcx
    rax = t255;

    // 0x141dd0b2f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3055;

    // 0x141dd0b36: or rcx, rsi
    rcx = v7714;

    // 0x141dd0b39: or rcx, r15
    rcx = v7404;

    // 0x141dd0b47: add r8, rax
    r8 = v7700;

    // 0x141dd0b51: mov rax, r12
    rax = v7205;

    // 0x141dd0b54: mov rdi, qword ptr [rbp - 0x128]
    rdi = v5400;

    // 0x141dd0b5b: or rax, rdi
    rax = v7784;

    // 0x141dd0b5e: lea r8, [r12 + rdi]
    r8 = v7784;

    // 0x141dd0b62: mov rsi, r8
    rsi = v7793;

    // 0x141dd0b72: mov r10, qword ptr [rbp - 0x138]
    r10 = v5387;

    // 0x141dd0b79: imul r9, r10
    r9 = t256;

    // 0x141dd0b7d: mov rax, qword ptr [rbp - 0x10]
    rax = v6207;

    // 0x141dd0b81: sub r10, rax
    r10 = v7807;

    // 0x141dd0b84: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4397;

    // 0x141dd0b88: or rcx, qword ptr [rbp - 0x28]
    rcx = t257;

    // 0x141dd0b8c: mov rbx, rcx
    rbx = v7825;

    // 0x141dd0b8f: imul rbx, r10
    rbx = t258;

    // 0x141dd0b93: lea r12, [rbx + rax]
    r12 = v7834;

    // 0x141dd0b97: sub r9, r12
    r9 = t259;

    // 0x141dd0b9a: imul r9, r14
    r9 = t260;

    // 0x141dd0b9e: mov r11, rdx
    r11 = v7446;

    // 0x141dd0bae: and rsi, r14
    rsi = t261;

    // 0x141dd0bb5: shr rdi, 0x28
    rdi = t262;

    // 0x141dd0bbb: or eax, edi
    rax = t263;

    // 0x141dd0bc0: adc edx, edi
    rdx = t264;

    // 0x141dd0bc8: sbb edx, eax
    rdx = t265;

    // 0x141dd0bca: shl rdx, 0x28
    rdx = t266;

    // 0x141dd0bce: sub r8, r12
    r8 = t267;

    // 0x141dd0bd1: add r8, rdx
    r8 = t268;

    // 0x141dd0bd4: lea rax, [r12 + r9]
    rax = t269;

    // 0x141dd0bd8: sub r8, r9
    r8 = t270;

    // 0x141dd0bdb: add r9, rbx
    r9 = t271;

    // 0x141dd0bde: sub r10, r9
    r10 = t272;

    // 0x141dd0be1: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5210;

    // 0x141dd0be5: imul r8, rsi
    r8 = v7960;

    // 0x141dd0be9: add rax, r8
    rax = t273;

    // 0x141dd0bec: sub r10, r8
    r10 = t274;

    // 0x141dd0bef: mov r13, r15
    r13 = v7404;

    // 0x141dd0bf6: add r10, rax
    r10 = v7990;

    // 0x141dd0bf9: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6653;

    // 0x141dd0c10: mov r11, qword ptr [rbp - 0x178]
    r11 = v3098;

    // 0x141dd0c17: mov r15, qword ptr [rbp - 0xb8]
    r15 = v5650;

    // 0x141dd0c1e: sub r11, r15
    r11 = v8051;

    // 0x141dd0c21: mov r14, qword ptr [rbp - 0x38]
    r14 = v6716;

    // 0x141dd0c25: or rcx, r14
    rcx = t275;

    // 0x141dd0c2c: add r15, rcx
    r15 = v8072;

    // 0x141dd0c6f: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x141dd0c8f: lea rax, [r10 + rdi]
    rax = v8254;

    // 0x141dd0c9d: imul r8, rax
    r8 = v8258;

    // 0x141dd0ca1: sub r8, r15
    r8 = v8260;

    // 0x141dd0ca4: imul r8, qword ptr [rbp - 0x30]
    r8 = v8264;

    // 0x141dd0ca9: add rcx, r8
    rcx = v8272;

    // 0x141dd0cac: mov rdx, r11
    rdx = v8055;

    // 0x141dd0cb2: mov rax, rdx
    rax = v8286;

    // 0x141dd0cb5: imul rax, qword ptr [rbp - 0x98]
    rax = t276;

    // 0x141dd0cbd: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5716;

    // 0x141dd0cc4: sub rcx, r15
    rcx = v8300;

    // 0x141dd0cc7: sub rcx, rax
    rcx = t277;

    // 0x141dd0cca: sub rcx, r8
    rcx = t278;

    // 0x141dd0ccd: add r8, r15
    r8 = v8272;

    // 0x141dd0cd0: sub rdx, rax
    rdx = t279;

    // 0x141dd0cd3: add r8, rax
    r8 = t280;

    // 0x141dd0cd6: imul rcx, rsi
    rcx = v8318;

    // 0x141dd0cda: sub rdx, rcx
    rdx = t281;

    // 0x141dd0cdd: add r8, rcx
    r8 = t282;

    // 0x141dd0ce4: add r8, rdx
    r8 = v8362;

    // 0x141dd0cef: mov rax, qword ptr [rbp - 0x148]
    rax = v5307;

    // 0x141dd0d08: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2805;

    // 0x141dd0d19: imul rax, qword ptr [rbp - 0x58]
    rax = t283;

    // 0x141dd0d1e: sub rax, r8
    rax = t284;

    // 0x141dd0d2b: add rbx, rax
    rbx = t285;

    // 0x141dd0d38: mov r9, qword ptr [rbp - 0x150]
    r9 = v5413;

    // 0x141dd0d43: imul rbx, r14
    rbx = t286;

    // 0x141dd0d51: imul r15, r14
    r15 = t287;

    // 0x141dd0d5f: imul r13, r14
    r13 = t288;

    // 0x141dd0d75: add rdx, rax
    rdx = v8445;

    // 0x141dd0d94: add r9, rax
    r9 = v8485;

    // 0x141dd0d97: mov r11, qword ptr [rbp - 0x20]
    r11 = v4397;

    // 0x141dd0d9b: mov rax, qword ptr [rbp - 0x158]
    rax = v5257;

    // 0x141dd0da2: or rax, r11
    rax = t289;

    // 0x141dd0da9: add rax, rdx
    rax = v8475;

    // 0x141dd0db7: mov rax, qword ptr [rbp - 0xd0]
    rax = v2922;

    // 0x141dd0dbe: or rax, qword ptr [rbp - 0x70]
    rax = v7714;

    // 0x141dd0dc2: mov r10, qword ptr [rbp - 0x48]
    r10 = v5210;

    // 0x141dd0dc6: or rax, r10
    rax = v8553;

    // 0x141dd0dc9: or rax, qword ptr [rbp - 0x168]
    rax = t290;

    // 0x141dd0dd0: mov rdx, rax
    rdx = v8562;

    // 0x141dd0ddd: imul rax, rdi
    rax = v8571;

    // 0x141dd0deb: imul rcx, rdi
    rcx = v8577;

    // 0x141dd0def: add rcx, qword ptr [rbp - 0xc8]
    rcx = t291;

    // 0x141dd0df6: imul rcx, rdx
    rcx = t292;

    // 0x141dd0dfa: add rcx, rax
    rcx = t293;

    // 0x141dd0e12: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5426;

    // 0x141dd0e19: sub rdx, rax
    rdx = t294;

    // 0x141dd0e26: add rcx, rdx
    rcx = t295;

    // 0x141dd0e3e: add rdx, rcx
    rdx = v8649;

    // 0x141dd0e49: add r8, qword ptr [rbp - 0x58]
    r8 = t296;

    // 0x141dd0e57: mov rax, rcx
    rax = v8684;

    // 0x141dd0e5a: sub rax, r8
    rax = t297;

    // 0x141dd0e5d: mov r14, qword ptr [rbp - 0xb0]
    r14 = v6033;

    // 0x141dd0e64: add r14, rax
    r14 = v8688;

    // 0x141dd0e67: sub r14, rbx
    r14 = t298;

    // 0x141dd0e6a: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4279;

    // 0x141dd0e6e: imul r14, rdi
    r14 = v8706;

    // 0x141dd0e7c: mov rsi, qword ptr [rbp - 0x170]
    rsi = v5439;

    // 0x141dd0e83: imul rdx, rsi
    rdx = t299;

    // 0x141dd0e87: sub rsi, r8
    rsi = t300;

    // 0x141dd0e8a: sub rsi, rbx
    rsi = t301;

    // 0x141dd0e8d: sub rsi, r14
    rsi = t302;

    // 0x141dd0e90: add rsi, rcx
    rsi = t303;

    // 0x141dd0e93: mov rcx, rsi
    rcx = v8752;

    // 0x141dd0e96: imul rcx, r11
    rcx = t304;

    // 0x141dd0e9a: add rdx, rax
    rdx = t305;

    // 0x141dd0e9d: sub rdx, rbx
    rdx = t306;

    // 0x141dd0ea0: sub rdx, r14
    rdx = t307;

    // 0x141dd0ea3: sub rdx, rcx
    rdx = t308;

    // 0x141dd0ea6: imul rdx, qword ptr [rbp - 0x68]
    rdx = t309;

    // 0x141dd0eab: add rax, qword ptr [rbp - 0x10]
    rax = v8688;

    // 0x141dd0eaf: sub rax, rbx
    rax = t310;

    // 0x141dd0eb2: add r8, rbx
    r8 = t311;

    // 0x141dd0eb5: sub rax, r14
    rax = t312;

    // 0x141dd0eb8: add r8, r14
    r8 = t313;

    // 0x141dd0ebb: sub rax, rcx
    rax = t314;

    // 0x141dd0ebe: sub rsi, rcx
    rsi = t315;

    // 0x141dd0ec1: add r8, rcx
    r8 = t316;

    // 0x141dd0ec4: sub rax, rdx
    rax = t317;

    // 0x141dd0ec7: sub rsi, rdx
    rsi = t318;

    // 0x141dd0eca: add r8, rdx
    r8 = t319;

    // 0x141dd0ecd: imul rax, r10
    rax = v8866;

    // 0x141dd0ed1: sub rsi, rax
    rsi = t320;

    // 0x141dd0ed4: add r8, rax
    r8 = t321;

    // 0x141dd0ee1: add rax, r8
    rax = t322;

    // 0x141dd0ee4: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5163;

    // 0x141dd0eef: add rax, rsi
    rax = v8912;

    // 0x141dd0f04: mov rsi, r11
    rsi = v8503;

    // 0x141dd0f07: imul rax, r11
    rax = t323;

    // 0x141dd0f0b: mov rbx, qword ptr [rbp - 0x78]
    rbx = v5322;

    // 0x141dd0f0f: add rax, rbx
    rax = t324;

    // 0x141dd0f1c: add rcx, rax
    rcx = t325;

    // 0x141dd0f1f: add rax, qword ptr [rbp - 0x90]
    rax = t326;

    // 0x141dd0f26: mov r11, qword ptr [rbp - 0x30]
    r11 = v5197;

    // 0x141dd0f2a: imul rcx, r11
    rcx = v8965;

    // 0x141dd0f2e: sub rax, rcx
    rax = t327;

    // 0x141dd0f3b: add rdx, rax
    rdx = t328;

    // 0x141dd0f48: imul rax, rsi
    rax = t329;

    // 0x141dd0f4c: add rcx, rax
    rcx = t330;

    // 0x141dd0f59: add rax, rcx
    rax = t331;

    // 0x141dd0f60: add rax, rdx
    rax = v9021;

    // 0x141dd0f75: imul rax, rsi
    rax = t332;

    // 0x141dd0f83: add rcx, rax
    rcx = t333;

    // 0x141dd0f8e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6607;

    // 0x141dd0f92: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6734;

    // 0x141dd0f96: sub rdx, rcx
    rdx = t334;

    // 0x141dd0fa3: add rax, rdx
    rax = t335;

    // 0x141dd0fa6: add rcx, rbx
    rcx = t336;

    // 0x141dd0fa9: mov rdx, rcx
    rdx = v9101;

    // 0x141dd0fb6: add rcx, rdx
    rcx = t337;

    // 0x141dd0fb9: imul rax, rsi
    rax = t338;

    // 0x141dd0fbd: add rcx, rax
    rcx = t339;

    // 0x141dd0fd2: add rax, r13
    rax = t340;

    // 0x141dd0fd5: imul rax, rdi
    rax = v9146;

    // 0x141dd0fd9: sub r13, rax
    r13 = t341;

    // 0x141dd0fe6: add rcx, r13
    rcx = t342;

    // 0x141dd0fe9: imul rcx, rsi
    rcx = t343;

    // 0x141dd0fed: sub r13, rcx
    r13 = t344;

    // 0x141dd0ffa: add rdx, r13
    rdx = t345;

    // 0x141dd0ffd: imul rdx, r11
    rdx = v9190;

    // 0x141dd1001: sub r13, rdx
    r13 = t346;

    // 0x141dd100e: add rsi, r13
    rsi = t347;

    // 0x141dd1011: imul rsi, qword ptr [rbp - 0x98]
    rsi = t348;

    // 0x141dd1019: sub r13, rsi
    r13 = t349;

    // 0x141dd1026: add rdi, r13
    rdi = t350;

    // 0x141dd1029: imul rdi, r10
    rdi = v9234;

    // 0x141dd102d: sub r13, rdi
    r13 = t351;

    // 0x141dd103a: add r8, r13
    r8 = t352;

    // 0x141dd1041: add r15, qword ptr [rbp - 0xc0]
    r15 = t353;

    // 0x141dd1048: add r15, rax
    r15 = t354;

    // 0x141dd104b: add r15, rcx
    r15 = t355;

    // 0x141dd104e: add r15, rdx
    r15 = t356;

    // 0x141dd1051: add r15, rsi
    r15 = t357;

    // 0x141dd1054: add r15, rdi
    r15 = t358;

    // 0x141dd1057: add r15, r8
    r15 = v9308;

    // 0x141dd1064: add rax, r15
    rax = t359;

    // 0x141dd1067: add rax, qword ptr [rbp - 0x18]
    rax = t360;

    // 0x141dd1072: pop rbp
    rbp = v2057;

    // 0x1404236ef: mov rsp, r12
    rsp = v8213;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7410;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7646;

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
    rsi = v7763;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8012;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8374;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8393;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8518;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8595;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8657;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8926;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9374;

    // 0x14014ff7b: mov rax, rcx
    rax = v9368;

    // 0x14014ff88: mov r10, rsi
    r10 = v9502;

    // 0x14014ff8b: imul r10, r8
    r10 = t361;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9510;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t362;

    // 0x14014ff96: mov rcx, r10
    rcx = v9510;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t363;

    // 0x14014ff9d: shr rbx, cl
    rbx = t364;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9424;

    // 0x14014ffa3: xor rbx, r10
    rbx = t365;

    // 0x14014ffa6: imul rbx, r8
    rbx = t366;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t367;

    // 0x14014ffad: shl rax, 0x30
    rax = t368;

    // 0x14014ffb1: or rax, r9
    rax = t369;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t370;

    // 0x14014ffc9: neg rcx
    rcx = t371;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t372;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t373;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t374;

    // 0x14014fff8: imul rdx, rbx
    rdx = t375;

    // 0x140150003: sub r9, rdx
    r9 = t376;

    // 0x140150006: mov rdx, rax
    rdx = v9566;

    // 0x140150009: call r9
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
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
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

    // 0x140406e4a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14023fe15: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14023fe26: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141dcfb36: push rbp
    *(uint8_t*)0x7fff001fee37 = t433;
    *(uint8_t*)0x7fff001fee36 = t434;
    *(uint8_t*)0x7fff001fee35 = t435;
    *(uint8_t*)0x7fff001fee34 = t436;
    *(uint8_t*)0x7fff001fee33 = t437;
    *(uint8_t*)0x7fff001fee32 = t438;
    *(uint8_t*)0x7fff001fee31 = t439;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141dcfb49: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t461;
    *(uint8_t*)0x7fff001fedde = t462;
    *(uint8_t*)0x7fff001feddd = t463;
    *(uint8_t*)0x7fff001feddc = t464;
    *(uint8_t*)0x7fff001feddb = t465;
    *(uint8_t*)0x7fff001fedda = t466;
    *(uint8_t*)0x7fff001fedd9 = t467;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x141dcfb71: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa940224695d82638;

    // 0x141dcfb77: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2835;

    // 0x141dcfb8e: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2816;

    // 0x141dcfba6: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2888;

    // 0x141dcfbb6: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x5e22a946f3050b35;

    // 0x141dcfbbc: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2922;

    // 0x141dcfbcf: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x5e22a946f3050b36;

    // 0x141dcfbd5: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v2952;

    // 0x141dcfbe3: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t468;
    *(uint8_t*)0x7fff001feda6 = t469;
    *(uint8_t*)0x7fff001feda5 = t470;
    *(uint8_t*)0x7fff001feda4 = t471;
    *(uint8_t*)0x7fff001feda3 = t472;
    *(uint8_t*)0x7fff001feda2 = t473;
    *(uint8_t*)0x7fff001feda1 = t474;
    *(uint64_t*)0x7fff001feda0 = v2967;

    // 0x141dcfc01: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t475;
    *(uint8_t*)0x7fff001fee0e = t476;
    *(uint8_t*)0x7fff001fee0d = t477;
    *(uint8_t*)0x7fff001fee0c = t478;
    *(uint8_t*)0x7fff001fee0b = t479;
    *(uint8_t*)0x7fff001fee0a = t480;
    *(uint8_t*)0x7fff001fee09 = t481;
    *(uint64_t*)0x7fff001fee08 = v3012;

    // 0x141dcfc11: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0xe5;
    *(uint8_t*)0x7fff001fedb6 = 0xf;
    *(uint8_t*)0x7fff001fedb5 = 0x1;
    *(uint8_t*)0x7fff001fedb4 = 0xa8;
    *(uint8_t*)0x7fff001fedb3 = 0x46;
    *(uint8_t*)0x7fff001fedb2 = 0xae;
    *(uint8_t*)0x7fff001fedb1 = 0x93;
    *(uint64_t*)0x7fff001fedb0 = v2805;

    // 0x141dcfc15: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x24c59736699ca5a9;

    // 0x141dcfc1b: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3055;

    // 0x141dcfc2e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x24c59736699ca5aa;

    // 0x141dcfc34: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3085;

    // 0x141dcfc51: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3098;

    // 0x141dcfc82: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3166;

    // 0x141dcfcce: cmp rdx, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dcfcf8: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x141dcfd05: cmp qword ptr [rbp - 0x38], r9
    *(bytes<0>*)<sym> = v3166;

    // 0x141dcfd2e: cmp rbx, r9
    *(bytes<0>*)<sym> = v3208;

    // 0x141dcfd50: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dcfdcf: mov ecx, edx
    *(bytes<0>*)<sym> = t482;

    // 0x141dcfdd7: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t483;
    *(uint8_t*)0x7fff001fee26 = t484;
    *(uint8_t*)0x7fff001fee25 = t485;
    *(uint8_t*)0x7fff001fee24 = t486;
    *(uint8_t*)0x7fff001fee23 = t487;
    *(uint8_t*)0x7fff001fee22 = t488;
    *(uint8_t*)0x7fff001fee21 = t489;
    *(uint64_t*)0x7fff001fee20 = v3652;

    // 0x141dcfdfe: mov ecx, edx
    *(bytes<0>*)<sym> = t490;

    // 0x141dcfe23: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t491;
    *(uint8_t*)0x7fff001fedae = t492;
    *(uint8_t*)0x7fff001fedad = t493;
    *(uint8_t*)0x7fff001fedac = t494;
    *(uint8_t*)0x7fff001fedab = t495;
    *(uint8_t*)0x7fff001fedaa = t496;
    *(uint8_t*)0x7fff001feda9 = t497;
    *(uint64_t*)0x7fff001feda8 = v3754;

    // 0x141dcfe2d: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3772;

    // 0x141dcfe3b: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t498;
    *(uint8_t*)0x7fff001fedce = t499;
    *(uint8_t*)0x7fff001fedcd = t500;
    *(uint8_t*)0x7fff001fedcc = t501;
    *(uint8_t*)0x7fff001fedcb = t502;
    *(uint8_t*)0x7fff001fedca = t503;
    *(uint8_t*)0x7fff001fedc9 = t504;
    *(uint64_t*)0x7fff001fedc8 = v3590;

    // 0x141dcfe53: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x42;

    // 0x141dcfe5b: mov ecx, edx
    *(bytes<0>*)<sym> = t505;

    // 0x141dcfe67: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t506;
    *(uint8_t*)0x7fff001fed06 = t507;
    *(uint8_t*)0x7fff001fed05 = t508;
    *(uint8_t*)0x7fff001fed04 = t509;
    *(uint8_t*)0x7fff001fed03 = t510;
    *(uint8_t*)0x7fff001fed02 = t511;
    *(uint8_t*)0x7fff001fed01 = t512;
    *(uint64_t*)0x7fff001fed00 = v3723;

    // 0x141dcfe80: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t513;
    *(uint8_t*)0x7fff001fecf6 = t514;
    *(uint8_t*)0x7fff001fecf5 = t515;
    *(uint8_t*)0x7fff001fecf4 = t516;
    *(uint8_t*)0x7fff001fecf3 = t517;
    *(uint8_t*)0x7fff001fecf2 = t518;
    *(uint8_t*)0x7fff001fecf1 = t519;
    *(uint64_t*)0x7fff001fecf0 = v3883;

    // 0x141dcfe8a: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3901;

    // 0x141dcfeb1: mov ecx, edx
    *(bytes<0>*)<sym> = t520;

    // 0x141dcfecf: cmp rdi, rax
    *(bytes<0>*)<sym> = t521;

    // 0x141dcfed5: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4001;

    // 0x141dcff19: mov ecx, esi
    *(bytes<0>*)<sym> = t522;

    // 0x141dcff4f: mov ecx, esi
    *(bytes<0>*)<sym> = t523;

    // 0x141dcff7e: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t524;
    *(uint8_t*)0x7fff001fedc6 = t525;
    *(uint8_t*)0x7fff001fedc5 = t526;
    *(uint8_t*)0x7fff001fedc4 = t527;
    *(uint8_t*)0x7fff001fedc3 = t528;
    *(uint8_t*)0x7fff001fedc2 = t529;
    *(uint8_t*)0x7fff001fedc1 = t530;
    *(uint64_t*)0x7fff001fedc0 = v4101;

    // 0x141dcff96: mov byte ptr [rbp - 3], r15b
    *(uint8_t*)0x7fff001fee2d = 0x78;

    // 0x141dcff9d: mov ecx, esi
    *(bytes<0>*)<sym> = t531;

    // 0x141dcffaf: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = t532;
    *(uint8_t*)0x7fff001fed16 = t533;
    *(uint8_t*)0x7fff001fed15 = t534;
    *(uint8_t*)0x7fff001fed14 = t535;
    *(uint8_t*)0x7fff001fed13 = t536;
    *(uint8_t*)0x7fff001fed12 = t537;
    *(uint8_t*)0x7fff001fed11 = t538;
    *(uint64_t*)0x7fff001fed10 = v4162;

    // 0x141dcffcd: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4279;

    // 0x141dcfffb: mov ecx, esi
    *(bytes<0>*)<sym> = t539;

    // 0x141dd0019: cmp r9, rax
    *(bytes<0>*)<sym> = t540;

    // 0x141dd0025: movzx eax, cl
    *(bytes<0>*)<sym> = t541;
    *(bytes<0>*)<sym> = t542;

    // 0x141dd0028: and esi, eax
    *(bytes<0>*)<sym> = t543;

    // 0x141dd002a: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t544;
    *(uint8_t*)0x7fff001fee16 = t545;
    *(uint8_t*)0x7fff001fee15 = t546;
    *(uint8_t*)0x7fff001fee14 = t547;
    *(uint8_t*)0x7fff001fee13 = t548;
    *(uint8_t*)0x7fff001fee12 = t549;
    *(uint8_t*)0x7fff001fee11 = t550;
    *(uint64_t*)0x7fff001fee10 = v4397;

    // 0x141dd0067: mov ecx, esi
    *(bytes<0>*)<sym> = t551;

    // 0x141dd009d: mov ecx, esi
    *(bytes<0>*)<sym> = t552;

    // 0x141dd00cc: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t553;
    *(uint8_t*)0x7fff001fed6e = t554;
    *(uint8_t*)0x7fff001fed6d = t555;
    *(uint8_t*)0x7fff001fed6c = t556;
    *(uint8_t*)0x7fff001fed6b = t557;
    *(uint8_t*)0x7fff001fed6a = t558;
    *(uint8_t*)0x7fff001fed69 = t559;
    *(uint64_t*)0x7fff001fed68 = v4498;

    // 0x141dd00e7: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = 0x7e;

    // 0x141dd00ee: mov ecx, esi
    *(bytes<0>*)<sym> = t560;

    // 0x141dd00fd: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t561;
    *(uint8_t*)0x7fff001fed2e = t562;
    *(uint8_t*)0x7fff001fed2d = t563;
    *(uint8_t*)0x7fff001fed2c = t564;
    *(uint8_t*)0x7fff001fed2b = t565;
    *(uint8_t*)0x7fff001fed2a = t566;
    *(uint8_t*)0x7fff001fed29 = t567;
    *(uint64_t*)0x7fff001fed28 = v4559;

    // 0x141dd014c: mov ecx, esi
    *(bytes<0>*)<sym> = t568;

    // 0x141dd016b: cmp r9, rcx
    *(bytes<0>*)<sym> = t569;

    // 0x141dd01ac: movzx eax, al
    *(bytes<0>*)<sym> = t570;
    *(bytes<0>*)<sym> = t571;

    // 0x141dd01af: and r13d, eax
    *(bytes<0>*)<sym> = t572;

    // 0x141dd01b2: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t573;
    *(uint8_t*)0x7fff001fed9e = t574;
    *(uint8_t*)0x7fff001fed9d = t575;
    *(uint8_t*)0x7fff001fed9c = t576;
    *(uint8_t*)0x7fff001fed9b = t577;
    *(uint8_t*)0x7fff001fed9a = t578;
    *(uint8_t*)0x7fff001fed99 = t579;
    *(uint64_t*)0x7fff001fed98 = v4857;

    // 0x141dd0212: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v4791;

    // 0x141dd022c: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x141dd0241: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0xc2;
    *(uint8_t*)0x7fff001fed3e = 0xd1;
    *(uint8_t*)0x7fff001fed3d = 0x4b;
    *(uint8_t*)0x7fff001fed3c = 0x19;
    *(uint8_t*)0x7fff001fed3b = 0x90;
    *(uint8_t*)0x7fff001fed3a = 0x49;
    *(uint8_t*)0x7fff001fed39 = 0xb0;
    *(uint64_t*)0x7fff001fed38 = v4948;

    // 0x141dd02a5: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x12f69ec135bd7fd4;

    // 0x141dd02b7: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5163;

    // 0x141dd02cd: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5197;

    // 0x141dd02d4: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5210;

    // 0x141dd02e5: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = t580;
    *(uint8_t*)0x7fff001fecce = t581;
    *(uint8_t*)0x7fff001feccd = t582;
    *(uint8_t*)0x7fff001feccc = t583;
    *(uint8_t*)0x7fff001feccb = t577;
    *(uint8_t*)0x7fff001fecca = t578;
    *(uint8_t*)0x7fff001fecc9 = t579;
    *(uint64_t*)0x7fff001fecc8 = v5239;

    // 0x141dd02ef: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t584;
    *(uint8_t*)0x7fff001fecde = t585;
    *(uint8_t*)0x7fff001fecdd = t586;
    *(uint8_t*)0x7fff001fecdc = t587;
    *(uint8_t*)0x7fff001fecdb = t588;
    *(uint8_t*)0x7fff001fecda = t589;
    *(uint8_t*)0x7fff001fecd9 = t590;
    *(uint64_t*)0x7fff001fecd8 = v5257;

    // 0x141dd0324: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5307;

    // 0x141dd032e: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xe2;
    *(uint8_t*)0x7fff001fedbe = 0xed;
    *(uint8_t*)0x7fff001fedbd = 0x36;
    *(uint8_t*)0x7fff001fedbc = 0x65;
    *(uint8_t*)0x7fff001fedbb = 0xf5;
    *(uint8_t*)0x7fff001fedba = 0x19;
    *(uint8_t*)0x7fff001fedb9 = 0x31;
    *(uint64_t*)0x7fff001fedb8 = v5322;

    // 0x141dd0336: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t591;
    *(uint8_t*)0x7fff001fed36 = t592;
    *(uint8_t*)0x7fff001fed35 = t593;
    *(uint8_t*)0x7fff001fed34 = t594;
    *(uint8_t*)0x7fff001fed33 = t595;
    *(uint8_t*)0x7fff001fed32 = t596;
    *(uint8_t*)0x7fff001fed31 = t597;
    *(uint64_t*)0x7fff001fed30 = v5335;

    // 0x141dd0341: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t598;
    *(uint8_t*)0x7fff001fed1e = t599;
    *(uint8_t*)0x7fff001fed1d = t600;
    *(uint8_t*)0x7fff001fed1c = t601;
    *(uint8_t*)0x7fff001fed1b = t602;
    *(uint8_t*)0x7fff001fed1a = t603;
    *(uint8_t*)0x7fff001fed19 = t604;
    *(uint64_t*)0x7fff001fed18 = v5348;

    // 0x141dd034f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v5361;

    // 0x141dd035d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v5374;

    // 0x141dd036b: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t605;
    *(uint8_t*)0x7fff001fecfe = t606;
    *(uint8_t*)0x7fff001fecfd = t607;
    *(uint8_t*)0x7fff001fecfc = t608;
    *(uint8_t*)0x7fff001fecfb = t609;
    *(uint8_t*)0x7fff001fecfa = t610;
    *(uint8_t*)0x7fff001fecf9 = t611;
    *(uint64_t*)0x7fff001fecf8 = v5387;

    // 0x141dd0379: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t612;
    *(uint8_t*)0x7fff001fed0e = t613;
    *(uint8_t*)0x7fff001fed0d = t614;
    *(uint8_t*)0x7fff001fed0c = t615;
    *(uint8_t*)0x7fff001fed0b = t616;
    *(uint8_t*)0x7fff001fed0a = t617;
    *(uint8_t*)0x7fff001fed09 = t618;
    *(uint64_t*)0x7fff001fed08 = v5400;

    // 0x141dd0387: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5413;

    // 0x141dd0395: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t619;
    *(uint8_t*)0x7fff001fecd6 = t620;
    *(uint8_t*)0x7fff001fecd5 = t621;
    *(uint8_t*)0x7fff001fecd4 = t622;
    *(uint8_t*)0x7fff001fecd3 = t623;
    *(uint8_t*)0x7fff001fecd2 = t624;
    *(uint8_t*)0x7fff001fecd1 = t625;
    *(uint64_t*)0x7fff001fecd0 = v5426;

    // 0x141dd03a3: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t626;
    *(uint8_t*)0x7fff001fecc6 = t627;
    *(uint8_t*)0x7fff001fecc5 = t628;
    *(uint8_t*)0x7fff001fecc4 = t629;
    *(uint8_t*)0x7fff001fecc3 = t630;
    *(uint8_t*)0x7fff001fecc2 = t631;
    *(uint8_t*)0x7fff001fecc1 = t632;
    *(uint64_t*)0x7fff001fecc0 = v5439;

    // 0x141dd03dc: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x18;

    // 0x141dd03f7: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dd0469: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5650;

    // 0x141dd047d: cmp rax, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dd048e: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5716;

    // 0x141dd04ce: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x20;

    // 0x141dd04df: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dd04e7: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5842;

    // 0x141dd04f5: mov qword ptr [r9 + r14], r13
    *(uint8_t*)0x457 = 0x0;
    *(uint8_t*)0x456 = 0x0;
    *(uint8_t*)0x455 = 0x0;
    *(uint8_t*)0x454 = 0x0;
    *(uint8_t*)0x453 = 0x0;
    *(uint8_t*)0x452 = 0x0;
    *(uint8_t*)0x451 = 0x0;
    *(uint64_t*)0x450 = v5716;

    // 0x141dd04fe: mov byte ptr [rcx + r14], al
    *(uint8_t*)0x458 = 0x1;

    // 0x141dd0593: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6033;

    // 0x141dd0633: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6207;

    // 0x141dd072b: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6472;

    // 0x141dd0788: mov ecx, edi
    *(bytes<0>*)<sym> = t633;

    // 0x141dd079b: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t634;
    *(uint8_t*)0x7fff001fedf6 = t635;
    *(uint8_t*)0x7fff001fedf5 = t636;
    *(uint8_t*)0x7fff001fedf4 = t637;
    *(uint8_t*)0x7fff001fedf3 = t638;
    *(uint8_t*)0x7fff001fedf2 = t639;
    *(uint8_t*)0x7fff001fedf1 = t640;
    *(uint64_t*)0x7fff001fedf0 = v6607;

    // 0x141dd07c9: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6653;

    // 0x141dd07f9: mov ecx, eax
    *(bytes<0>*)<sym> = t641;

    // 0x141dd0802: and eax, esi
    *(bytes<0>*)<sym> = t642;

    // 0x141dd0812: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t643;
    *(uint8_t*)0x7fff001fedd6 = t644;
    *(uint8_t*)0x7fff001fedd5 = t645;
    *(uint8_t*)0x7fff001fedd4 = t646;
    *(uint8_t*)0x7fff001fedd3 = t647;
    *(uint8_t*)0x7fff001fedd2 = t648;
    *(uint8_t*)0x7fff001fedd1 = t649;
    *(uint64_t*)0x7fff001fedd0 = v6734;

    // 0x141dd081d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t650;
    *(uint8_t*)0x7fff001fedfe = t651;
    *(uint8_t*)0x7fff001fedfd = t652;
    *(uint8_t*)0x7fff001fedfc = t653;
    *(uint8_t*)0x7fff001fedfb = t654;
    *(uint8_t*)0x7fff001fedfa = t655;
    *(uint8_t*)0x7fff001fedf9 = t656;
    *(uint64_t*)0x7fff001fedf8 = v6716;

    // 0x141dd0871: mov ecx, eax
    *(bytes<0>*)<sym> = t657;

    // 0x141dd08f2: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0xa4;
    *(uint8_t*)0x7fff001feda6 = 0x15;
    *(uint8_t*)0x7fff001feda5 = 0x3f;
    *(uint8_t*)0x7fff001feda4 = 0xe9;
    *(uint8_t*)0x7fff001feda3 = 0x76;
    *(uint8_t*)0x7fff001feda2 = 0xee;
    *(uint8_t*)0x7fff001feda1 = 0x6d;
    *(uint64_t*)0x7fff001feda0 = v6985;

    // 0x141dd095b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t658;
    *(uint8_t*)0x7fff001fee1e = t659;
    *(uint8_t*)0x7fff001fee1d = t660;
    *(uint8_t*)0x7fff001fee1c = t661;
    *(uint8_t*)0x7fff001fee1b = t662;
    *(uint8_t*)0x7fff001fee1a = t663;
    *(uint8_t*)0x7fff001fee19 = t664;
    *(uint64_t*)0x7fff001fee18 = v7109;

    // 0x141dd0a44: mov qword ptr [rsi], rcx
    *(uint8_t*)0x7fff001fee47 = t665;
    *(uint8_t*)0x7fff001fee46 = t666;
    *(uint8_t*)0x7fff001fee45 = t667;
    *(uint8_t*)0x7fff001fee44 = t668;
    *(uint8_t*)0x7fff001fee43 = t669;
    *(uint8_t*)0x7fff001fee42 = t670;
    *(uint8_t*)0x7fff001fee41 = t671;
    *(uint64_t*)0x7fff001fee40 = v7420;

    // 0x141dd0a47: mov qword ptr [rsi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t672;
    *(uint8_t*)0x7fff001fee4e = t673;
    *(uint8_t*)0x7fff001fee4d = t674;
    *(uint8_t*)0x7fff001fee4c = t675;
    *(uint8_t*)0x7fff001fee4b = t676;
    *(uint8_t*)0x7fff001fee4a = t677;
    *(uint8_t*)0x7fff001fee49 = t678;
    *(uint64_t*)0x7fff001fee48 = v7410;

    // 0x141dd0ab9: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t679;
    *(uint8_t*)0x7fff001fedce = t680;
    *(uint8_t*)0x7fff001fedcd = t681;
    *(uint8_t*)0x7fff001fedcc = t682;
    *(uint8_t*)0x7fff001fedcb = t683;
    *(uint8_t*)0x7fff001fedca = t684;
    *(uint8_t*)0x7fff001fedc9 = t685;
    *(uint64_t*)0x7fff001fedc8 = v7520;

    // 0x141dd0aea: mov qword ptr [rdi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t686;
    *(uint8_t*)0x7fff001fee76 = t687;
    *(uint8_t*)0x7fff001fee75 = t688;
    *(uint8_t*)0x7fff001fee74 = t689;
    *(uint8_t*)0x7fff001fee73 = t690;
    *(uint8_t*)0x7fff001fee72 = t691;
    *(uint8_t*)0x7fff001fee71 = t692;
    *(uint64_t*)0x7fff001fee70 = v7646;

    // 0x141dd0b2b: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7714;

    // 0x141dd0b3c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7741;

    // 0x141dd0b4a: mov qword ptr [rdi + 0x88], r8
    *(uint8_t*)0x7fff001feecf = 0xb8;
    *(uint8_t*)0x7fff001feece = 0x15;
    *(uint8_t*)0x7fff001feecd = 0x4c;
    *(uint8_t*)0x7fff001feecc = 0x55;
    *(uint8_t*)0x7fff001feecb = 0x7a;
    *(uint8_t*)0x7fff001feeca = 0x5a;
    *(uint8_t*)0x7fff001feec9 = 0x36;
    *(uint64_t*)0x7fff001feec8 = v7763;

    // 0x141dd0bbb: or eax, edi
    *(bytes<0>*)<sym> = t693;

    // 0x141dd0bbd: cmp rsi, r11
    *(bytes<0>*)<sym> = v7863;

    // 0x141dd0bc0: adc edx, edi
    *(bytes<0>*)<sym> = t694;

    // 0x141dd0bc5: cmp rsi, r8
    *(bytes<0>*)<sym> = v7863;

    // 0x141dd0bc8: sbb edx, eax
    *(bytes<0>*)<sym> = t695;

    // 0x141dd0c38: cmp r8b, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dd0c47: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dd0c69: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dd0c73: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t696;
    *(uint8_t*)0x7fff001fef2e = t697;
    *(uint8_t*)0x7fff001fef2d = t698;
    *(uint8_t*)0x7fff001fef2c = t699;
    *(uint8_t*)0x7fff001fef2b = t700;
    *(uint8_t*)0x7fff001fef2a = t701;
    *(uint8_t*)0x7fff001fef29 = t702;
    *(uint64_t*)0x7fff001fef28 = v8012;

    // 0x141dd0ce7: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t703;
    *(uint8_t*)0x7fff001fef36 = t704;
    *(uint8_t*)0x7fff001fef35 = t705;
    *(uint8_t*)0x7fff001fef34 = t706;
    *(uint8_t*)0x7fff001fef33 = t707;
    *(uint8_t*)0x7fff001fef32 = t708;
    *(uint8_t*)0x7fff001fef31 = t709;
    *(uint64_t*)0x7fff001fef30 = v8374;

    // 0x141dd0cf6: mov qword ptr [r12 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8393;

    // 0x141dd0dac: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8518;

    // 0x141dd0dfd: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t710;
    *(uint8_t*)0x7fff001fef96 = t711;
    *(uint8_t*)0x7fff001fef95 = t712;
    *(uint8_t*)0x7fff001fef94 = t713;
    *(uint8_t*)0x7fff001fef93 = t714;
    *(uint8_t*)0x7fff001fef92 = t715;
    *(uint8_t*)0x7fff001fef91 = t716;
    *(uint64_t*)0x7fff001fef90 = v8595;

    // 0x141dd0e41: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = 0xf1;
    *(uint8_t*)0x7fff001fef9e = 0x30;
    *(uint8_t*)0x7fff001fef9d = 0x43;
    *(uint8_t*)0x7fff001fef9c = 0xf;
    *(uint8_t*)0x7fff001fef9b = 0xbe;
    *(uint8_t*)0x7fff001fef9a = 0x6e;
    *(uint8_t*)0x7fff001fef99 = 0x6b;
    *(uint64_t*)0x7fff001fef98 = v8657;

    // 0x141dd0ef2: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t717;
    *(uint8_t*)0x7fff001fefb6 = t718;
    *(uint8_t*)0x7fff001fefb5 = t719;
    *(uint8_t*)0x7fff001fefb4 = t720;
    *(uint8_t*)0x7fff001fefb3 = t721;
    *(uint8_t*)0x7fff001fefb2 = t722;
    *(uint8_t*)0x7fff001fefb1 = t723;
    *(uint64_t*)0x7fff001fefb0 = v8926;

    // 0x141dd0f63: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t724;
    *(uint8_t*)0x7fff001fefde = t725;
    *(uint8_t*)0x7fff001fefdd = t726;
    *(uint8_t*)0x7fff001fefdc = t727;
    *(uint8_t*)0x7fff001fefdb = t728;
    *(uint8_t*)0x7fff001fefda = t729;
    *(uint8_t*)0x7fff001fefd9 = t730;
    *(uint64_t*)0x7fff001fefd8 = v9033;

    // 0x141dd0f86: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t731;
    *(uint8_t*)0x7fff001fefe6 = t732;
    *(uint8_t*)0x7fff001fefe5 = t733;
    *(uint8_t*)0x7fff001fefe4 = t734;
    *(uint8_t*)0x7fff001fefe3 = t735;
    *(uint8_t*)0x7fff001fefe2 = t736;
    *(uint8_t*)0x7fff001fefe1 = t737;
    *(uint64_t*)0x7fff001fefe0 = v9060;

    // 0x141dd0fc0: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t738;
    *(uint8_t*)0x7fff001fefee = t739;
    *(uint8_t*)0x7fff001fefed = t740;
    *(uint8_t*)0x7fff001fefec = t741;
    *(uint8_t*)0x7fff001fefeb = t742;
    *(uint8_t*)0x7fff001fefea = t743;
    *(uint8_t*)0x7fff001fefe9 = t744;
    *(uint64_t*)0x7fff001fefe8 = v9125;

    // 0x1404236f2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x36;
    *(uint64_t*)0x7fff001fee38 = 0x1404236f7;

    // 0x1404236ff: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x37;
    *(uint64_t*)0x7fff001feff8 = 0x140423703;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t745;
    *(uint8_t*)0x7fff001feff6 = t746;
    *(uint8_t*)0x7fff001feff5 = t747;
    *(uint8_t*)0x7fff001feff4 = t748;
    *(uint8_t*)0x7fff001feff3 = t749;
    *(uint8_t*)0x7fff001feff2 = t750;
    *(uint8_t*)0x7fff001feff1 = t751;
    *(uint64_t*)0x7fff001feff0 = v9380;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = 0xb8;
    *(uint8_t*)0x7fff001fefee = 0x15;
    *(uint8_t*)0x7fff001fefed = 0x4c;
    *(uint8_t*)0x7fff001fefec = 0x55;
    *(uint8_t*)0x7fff001fefeb = 0x7a;
    *(uint8_t*)0x7fff001fefea = 0x5a;
    *(uint8_t*)0x7fff001fefe9 = 0x36;
    *(uint64_t*)0x7fff001fefe8 = v9388;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = 0xf1;
    *(uint8_t*)0x7fff001fefe6 = 0x30;
    *(uint8_t*)0x7fff001fefe5 = 0x43;
    *(uint8_t*)0x7fff001fefe4 = 0xf;
    *(uint8_t*)0x7fff001fefe3 = 0xbe;
    *(uint8_t*)0x7fff001fefe2 = 0x6e;
    *(uint8_t*)0x7fff001fefe1 = 0x6b;
    *(uint64_t*)0x7fff001fefe0 = v9420;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t752;
    *(uint8_t*)0x7fff001fefde = t753;
    *(uint8_t*)0x7fff001fefdd = t754;
    *(uint8_t*)0x7fff001fefdc = t755;
    *(uint8_t*)0x7fff001fefdb = t756;
    *(uint8_t*)0x7fff001fefda = t757;
    *(uint8_t*)0x7fff001fefd9 = t758;
    *(uint64_t*)0x7fff001fefd8 = v9418;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;
```
