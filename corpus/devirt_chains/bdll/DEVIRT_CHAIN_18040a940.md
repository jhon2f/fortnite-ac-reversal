# Devirtualized pseudocode — chain bdll_18040a940

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040a940` |
| seed | `0x51817e38b91ebeab` |
| insns_emulated | `3810` |
| expected_insns | `1101` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x399781002c76b138` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1064 |
| raw mem_writes | 6702 |
| stmts after lifting | 2644 |
| constant-only writes before fold | 1290 |
| constant-only writes after fold  | 1290 |
| byte-stores coalesced | 141 |
| stmts killed by DCE | 633 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x1a0d6ef2a0e47144
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x399781002c76b13a
```

## CSE common sub-expressions

```
    t1 = (v3556 ^ v3554)
    t2 = (v3558 * v3554)
    t3 = (v3569 >> 0x3c)
    t4 = (v3578 >> 0x32)
    t5 = zext<?>(v3591)
    t6 = (v3584 >> (zext<64>(extract<7:0>(v3571)) & 0x3f))
    t7 = (v3594 ^ v3565)
    t8 = (v3612 ^ v3610)
    t9 = (v3614 * v3610)
   t10 = (v3625 >> 0x3c)
   t11 = (v3634 >> 0x32)
   t12 = zext<?>(v3645)
   t13 = (v3638 >> (zext<64>(extract<7:0>(v3627)) & 0x3f))
   t14 = (v3655 * v3554)
   t15 = (v3648 ^ v3621)
   t16 = (v3661 * v3610)
   t17 = (v3668 ^ v3657)
   t18 = concat(extract<63:8>(v3699), ((v3714 == 1) ? 0x1 : 0x0))
   t19 = (v3724 ^ v3722)
   t20 = (v3726 * v3722)
   t21 = (v3737 >> 0x3c)
   t22 = (v3746 >> 0x32)
   t23 = zext<?>(v3763)
   t24 = (v3756 >> (zext<64>(extract<7:0>(v3739)) & 0x3f))
   t25 = (v3766 ^ v3733)
   t26 = (v3773 * v3722)
   t27 = (v3780 ^ v3657)
   t28 = concat(0x0, ((v3819 == 1) ? 0x1 : 0x0))
   t29 = (v3836 ^ v3834)
   t30 = (v3838 * v3834)
   t31 = (v3849 >> 0x3c)
   t32 = (v3858 >> 0x32)
   t33 = zext<?>(v3869)
   t34 = (v3862 >> (zext<64>(extract<7:0>(v3851)) & 0x3f))
   t35 = (v3872 ^ v3845)
   t36 = (v3879 * v3834)
   t37 = zext<?>(v3890)
   t38 = concat(extract<63:8>(v3891), (((v3714 == 1) ? 0x1 : 0x0) & ((v3819 == 1) ? 0x1 : 0x0)))
   t39 = concat(extract<63:8>(v3891), ((((v3714 == 1) ? 0x1 : 0x0) & ((v3819 == 1) ? 0x1 : 0x0)) & 0x1))
   t40 = (v3886 ^ v3791)
   t41 = concat(0x0, ((v3929 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v3933)
   t43 = (v3945 ^ v3943)
   t44 = (v3947 * v3943)
   t45 = (v3958 >> 0x3c)
   t46 = (v3984 >> 0x20)
   t47 = zext<?>(v3995)
   t48 = (v3988 >> (zext<64>(extract<7:0>(v3960)) & 0x3f))
   t49 = (v3998 ^ v3954)
   t50 = (v4005 * v3943)
   t51 = (v4020 ^ v4018)
   t52 = (v4022 * v4018)
   t53 = (v4033 >> 0x3c)
   t54 = (v4042 >> 0x20)
   t55 = zext<?>(v4053)
   t56 = (v4046 >> (zext<64>(extract<7:0>(v4035)) & 0x3f))
   t57 = (v4056 ^ v4029)
   t58 = (v4063 * v4018)
   t59 = zext<?>(v4075)
   t60 = zext<?>(v4078)
   t61 = (v4070 ^ v4016)
   t62 = concat(extract<63:8>(v3934), ((v4125 == 1) ? 0x1 : 0x0))
   t63 = (v4135 ^ v4133)
   t64 = (v4137 * v4133)
   t65 = (v4148 >> 0x3c)
   t66 = (v4157 >> 0x20)
   t67 = zext<?>(v4172)
   t68 = (v4165 >> (zext<64>(extract<7:0>(v4150)) & 0x3f))
   t69 = (v4175 ^ v4144)
   t70 = (v4182 * v4133)
   t71 = (v4189 ^ v4016)
   t72 = concat(0x0, ((v4226 == 1) ? 0x1 : 0x0))
   t73 = (v4239 ^ v4237)
   t74 = (v4241 * v4237)
   t75 = (v4252 >> 0x3c)
   t76 = (v4261 >> 0x20)
   t77 = zext<?>(v4272)
   t78 = (v4265 >> (zext<64>(extract<7:0>(v4254)) & 0x3f))
   t79 = (v4275 ^ v4248)
   t80 = (v4282 * v4237)
   t81 = zext<?>(v4293)
   t82 = concat(extract<63:8>(v4294), (((v4125 == 1) ? 0x1 : 0x0) & ((v4226 == 1) ? 0x1 : 0x0)))
   t83 = concat(extract<63:8>(v4294), ((((v4125 == 1) ? 0x1 : 0x0) & ((v4226 == 1) ? 0x1 : 0x0)) & 0x1))
   t84 = (v4289 ^ v4016)
   t85 = concat(0x0, ((v4332 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v4380)
   t87 = zext<?>(v4383)
   t88 = (v4415 | v4402)
   t89 = (v4471 | v4446)
   t90 = (v4485 * v4478)
   t91 = (v4491 + v4487)
   t92 = (v4698 - v4646)
   t93 = (v4711 + v4689)
   t94 = (v4731 ^ v4727)
   t95 = (v4733 * v4727)
   t96 = (v4744 >> 0x3c)
   t97 = (v4770 >> 0xc)
   t98 = zext<?>(v4781)
   t99 = (v4774 >> (zext<64>(extract<7:0>(v4746)) & 0x3f))
  t100 = (v4791 + v4719)
  t101 = (v4784 ^ v4740)
  t102 = (v4801 * v4727)
  t103 = (v4816 ^ v4814)
  t104 = (v4818 * v4814)
  t105 = (v4829 >> 0x3c)
  t106 = (v4838 >> 0xc)
  t107 = zext<?>(v4849)
  t108 = (v4842 >> (zext<64>(extract<7:0>(v4831)) & 0x3f))
  t109 = (v4852 ^ v4825)
  t110 = (v4859 * v4814)
  t111 = (v4872 ^ v4870)
  t112 = (v4874 * v4870)
  t113 = (v4885 >> 0x3c)
  t114 = (v4894 >> 0xc)
  t115 = zext<?>(v4905)
  t116 = (v4898 >> (zext<64>(extract<7:0>(v4887)) & 0x3f))
  t117 = (v4908 ^ v4881)
  t118 = (v4915 * v4870)
  t119 = (v4926 ^ v2053)
  t120 = (v4501 * v2055)
  t121 = (v4971 ^ v4866)
  t122 = (v4991 + v4973)
  t123 = (v4922 ^ v4866)
  t124 = (v5008 ^ v5001)
  t125 = concat(0x0, ((v5022 == 0) ? 0x1 : 0x0))
  t126 = (v5041 ^ v5039)
  t127 = (v5043 * v5039)
  t128 = (v5054 >> 0x3c)
  t129 = (v5063 >> 0xc)
  t130 = zext<?>(v5074)
  t131 = (v5067 >> (zext<64>(extract<7:0>(v5056)) & 0x3f))
  t132 = zext<?>(v5179)
  t133 = (v5077 ^ v5050)
  t134 = (v5265 * v5039)
  t135 = (v5272 ^ v4866)
  t136 = (v5283 ^ v5276)
  t137 = concat(0x0, ((v5297 == 0) ? 0x1 : 0x0))
  t138 = (v5292 | v5017)
  t139 = concat(0x0, ((v5324 == 1) ? 0x1 : 0x0))
  t140 = (v5330 ^ v5328)
  t141 = (v5332 * v5328)
  t142 = (v5343 >> 0x3c)
  t143 = (v5352 >> 0xc)
  t144 = zext<?>(v5363)
  t145 = (v5356 >> (zext<64>(extract<7:0>(v5345)) & 0x3f))
  t146 = (v5366 ^ v5339)
  t147 = (v5373 * v5328)
  t148 = (v5380 ^ v4866)
  t149 = concat(0x0, ((v5406 == 0) ? 0x1 : 0x0))
  t150 = concat(0x0, ((v5406 == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v5425)
  t152 = (v5448 ^ v5446)
  t153 = (v5450 * v5446)
  t154 = (v5461 >> 0x3c)
  t155 = (v5470 >> 0xc)
  t156 = zext<?>(v5481)
  t157 = (v5474 >> (zext<64>(extract<7:0>(v5463)) & 0x3f))
  t158 = (v5484 ^ v5457)
  t159 = (v5500 ^ v5498)
  t160 = (v5502 * v5498)
  t161 = (v5513 >> 0x3c)
  t162 = (v5522 >> 0xc)
  t163 = zext<?>(v5533)
  t164 = (v5526 >> (zext<64>(extract<7:0>(v5515)) & 0x3f))
  t165 = (v5491 * v5446)
  t166 = (v5536 ^ v5509)
  t167 = (v5547 * v5498)
  t168 = (v4993 * v5433)
  t169 = (v5543 ^ v5554)
  t170 = concat(0x7fff001fee, ((v5577 == 1) ? 0x1 : 0x0))
  t171 = (v5604 ^ v5600)
  t172 = (v5606 * v5600)
  t173 = (v5617 >> 0x3c)
  t174 = (v5626 >> 0xc)
  t175 = zext<?>(v5637)
  t176 = (v5630 >> (zext<64>(extract<7:0>(v5619)) & 0x3f))
  t177 = (v5640 ^ v5613)
  t178 = (v5658 * v5600)
  t179 = (v5665 ^ v5554)
  t180 = concat(0x0, ((v5691 == 1) ? 0x1 : 0x0))
  t181 = (v5710 ^ v5708)
  t182 = (v5714 * v5708)
  t183 = (v5725 >> 0x3c)
  t184 = (v5734 >> 0xc)
  t185 = zext<?>(v5745)
  t186 = (v5738 >> (zext<64>(extract<7:0>(v5727)) & 0x3f))
  t187 = (v5748 ^ v5721)
  t188 = (v5755 * v5708)
  t189 = zext<?>(v5766)
  t190 = concat(extract<63:8>(v5767), (((v5691 == 1) ? 0x1 : 0x0) & ((v5577 == 1) ? 0x1 : 0x0)))
  t191 = (v5762 ^ v5554)
  t192 = concat(0x0, ((v5798 == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v5802)
  t194 = (v5814 ^ v5812)
  t195 = (v5816 * v5812)
  t196 = (v5827 >> 0x3c)
  t197 = (v5836 >> 0xc)
  t198 = zext<?>(v5847)
  t199 = (v5840 >> (zext<64>(extract<7:0>(v5829)) & 0x3f))
  t200 = (v5850 ^ v5823)
  t201 = (v5857 * v5812)
  t202 = (v5864 ^ v5554)
  t203 = (v5886 - v5558)
  t204 = (v5896 + v5888)
  t205 = zext<?>(v5907)
  t206 = zext<?>(v5910)
  t207 = (v5898 * v5911)
  t208 = (v5929 + v5558)
  t209 = (v6098 - v5933)
  t210 = (v6000 - v5933)
  t211 = (v6123 - v6108)
  t212 = (v6139 + v6131)
  t213 = (v6164 ^ v6149)
  t214 = (v6166 * v6149)
  t215 = (v6177 >> 0x3c)
  t216 = (v6186 >> 0x32)
  t217 = zext<?>(v6197)
  t218 = (v6190 >> (zext<64>(extract<7:0>(v6179)) & 0x3f))
  t219 = (v6200 ^ v6173)
  t220 = (v6207 * v6149)
  t221 = (v6214 ^ v3657)
  t222 = (v6242 - v5933)
  t223 = (v6244 - v6108)
  t224 = (v6268 + v6260)
  t225 = (v6270 * v6278)
  t226 = (v6284 + v5933)
  t227 = (v6286 + v6280)
  t228 = (v6298 ^ v6296)
  t229 = (v6300 * v6296)
  t230 = (v6311 >> 0x3c)
  t231 = concat(extract<63:8>(v6198), 0x20)
  t232 = (v6320 >> 0x20)
  t233 = zext<?>(v6331)
  t234 = (v6324 >> (zext<64>(extract<7:0>(v6313)) & 0x3f))
  t235 = (v6341 - v6288)
  t236 = (v6334 ^ v6307)
  t237 = (v6351 * v6296)
  t238 = (v6358 ^ v4016)
  t239 = (v6380 - v5933)
  t240 = (v6382 - v6108)
  t241 = (v6398 - v6280)
  t242 = (v6412 - v6408)
  t243 = (v6428 + v6420)
  t244 = (v5933 + v5088)
  t245 = (v6438 + v6284)
  t246 = (v6446 + v6280)
  t247 = (v6454 + v6408)
  t248 = (v6470 + v6462)
  t249 = (v6430 * v6480)
  t250 = (v6472 + v6482)
  t251 = (v6507 - v6509)
  t252 = (v6519 + v6511)
  t253 = (v6529 | v5911)
  t254 = (v6531 | v5426)
  t255 = (v6547 | v6538)
  t256 = (v6549 | v6560)
  t257 = (v6567 * v6521)
  t258 = (v6580 + v6574)
  t259 = (v6622 - v6620)
  t260 = (v6632 * v6624)
  t261 = (v6620 + v6634)
  t262 = (v6646 - v6638)
  t263 = (v6624 - v6660)
  t264 = (v6676 - v6638)
  t265 = (v6668 * v6556)
  t266 = (v6686 - v6702)
  t267 = (v6694 + v6702)
  t268 = (v6708 * v6545)
  t269 = (v6716 + v6724)
  t270 = (v6759 - v6751)
  t271 = (v6769 + v6761)
  t272 = (v6538 | v6560)
  t273 = (v6779 * v6771)
  t274 = (v6800 - v6786)
  t275 = (v6816 + v6808)
  t276 = (v6786 + v6751)
  t277 = (v6834 + v6826)
  t278 = (v6818 * v6545)
  t279 = (v6836 + v6844)
  t280 = (v6921 | v6706)
  t281 = (v6928 | v4446)
  t282 = (v6935 * v6902)
  t283 = (v6942 + v4535)
  t284 = (v6965 - v6967)
  t285 = (v6969 * v6545)
  t286 = (v6977 + v6967)
  t287 = (v6560 | v7010)
  t288 = (v7172 | v5026)
  t289 = (v7181 | v7010)
  t290 = (v7174 | v7183)
  t291 = zext<?>(v7197)
  t292 = concat(extract<63:8>(v7198), (((v5798 == 1) ? 0x1 : 0x0) & ((v5577 == 1) ? 0x1 : 0x0)))
  t293 = zext<?>(v7208)
  t294 = zext<?>(v7213)
  t295 = (v7214 | v7190)
  t296 = zext<?>(v7480)
  t297 = concat(extract<63:8>(v7481), (((v4332 == 1) ? 0x1 : 0x0) & ((v4125 == 1) ? 0x1 : 0x0)))
  t298 = concat(extract<63:8>(v7481), ((((v4332 == 1) ? 0x1 : 0x0) & ((v4125 == 1) ? 0x1 : 0x0)) & v3374))
  t299 = zext<?>(v7498)
  t300 = zext<?>(v7501)
  t301 = zext<?>(v7504)
  t302 = zext<?>(v7512)
  t303 = zext<?>(v7522)
  t304 = concat(extract<63:8>(v7523), (((v3929 == 1) ? 0x1 : 0x0) & 0x1))
  t305 = concat(extract<63:8>(v7523), ((((v3929 == 1) ? 0x1 : 0x0) & 0x1) & ((v3714 == 1) ? 0x1 : 0x0)))
  t306 = zext<?>(v7540)
  t307 = zext<?>(v7545)
  t308 = zext<?>(v7553)
  t309 = (v7702 - v7700)
  t310 = (v7712 + v7704)
  t311 = (v7714 * v7722)
  t312 = (v7700 + v7724)
  t313 = (v7728 + v7730)
  t314 = (v7734 - v7732)
  t315 = (v7732 + v7746)
  t316 = (v7758 - v7750)
  t317 = (v7768 - v7728)
  t318 = (v7760 * v7778)
  t319 = (v7770 - v7746)
  t320 = (v7784 - v7780)
  t321 = (v7800 + v7792)
  t322 = (v7810 + v7730)
  t323 = (v7812 + v7724)
  t324 = (v7820 + v7746)
  t325 = (v7828 + v7780)
  t326 = (v7844 + v7836)
  t327 = (v7802 * v7854)
  t328 = (v7846 + v7856)
  t329 = (v7881 * v7778)
  t330 = (v7895 + v7889)
  t331 = (v7924 + v6218)
  t332 = (v7951 * v7953)
  t333 = (v7959 * v7953)
  t334 = (v7965 + v7961)
  t335 = (v7967 * v7722)
  t336 = (v7961 - v7975)
  t337 = (v7987 + v7979)
  t338 = (v7979 - v7997)
  t339 = (v8009 + v8001)
  t340 = (v8031 + v8023)
  t341 = (v8033 * v7778)
  t342 = (v8023 - v8041)
  t343 = (v8053 + v8045)
  t344 = (v8045 - v8063)
  t345 = (v8075 + v8067)
  t346 = (v8077 * v7854)
  t347 = (v7955 + v5114)
  t348 = (v8089 + v7975)
  t349 = (v8097 + v7997)
  t350 = (v8113 + v8041)
  t351 = (v8121 + v8063)
  t352 = (v8129 + v8085)
  t353 = (v8145 + v8137)
  t354 = (v8147 + v6486)
  t355 = (v8339 * v8337)
  t356 = (v8345 >> 0x20)
  t357 = (v8354 >> 0x3c)
  t358 = (v8347 >> (zext<64>(extract<7:0>(v8356)) & 0x3f))
  t359 = (v8363 ^ v8341)
  t360 = (v8372 * v8337)
  t361 = (v8379 ^ v8335)
  t362 = (v8390 * v8383)
  t363 = -(v8392)
  t364 = (v8408 * v8383)
  t365 = -(v8410)
  t366 = (v8426 * v8383)
  t367 = -(v8428)
  t368 = (v8444 * v8383)
  t369 = (v8450 ^ v8335)
  t370 = (v8452 ^ v8446)
  t371 = (v8466 * v8383)
  t372 = (v8472 - v8468)
  t373 = extract<63:56>(v2059)
  t374 = extract<55:48>(v2059)
  t375 = extract<47:40>(v2059)
  t376 = extract<39:32>(v2059)
  t377 = extract<31:24>(v2059)
  t378 = extract<23:16>(v2059)
  t379 = extract<15:8>(v2059)
  t380 = extract<63:56>(v2050)
  t381 = extract<55:48>(v2050)
  t382 = extract<47:40>(v2050)
  t383 = extract<39:32>(v2050)
  t384 = extract<31:24>(v2050)
  t385 = extract<23:16>(v2050)
  t386 = extract<15:8>(v2050)
  t387 = extract<63:56>(v2056)
  t388 = extract<55:48>(v2056)
  t389 = extract<47:40>(v2056)
  t390 = extract<39:32>(v2056)
  t391 = extract<31:24>(v2056)
  t392 = extract<23:16>(v2056)
  t393 = extract<15:8>(v2056)
  t394 = extract<63:56>(v2048)
  t395 = extract<55:48>(v2048)
  t396 = extract<47:40>(v2048)
  t397 = extract<39:32>(v2048)
  t398 = extract<31:24>(v2048)
  t399 = extract<23:16>(v2048)
  t400 = extract<15:8>(v2048)
  t401 = extract<63:56>(v2049)
  t402 = extract<55:48>(v2049)
  t403 = extract<47:40>(v2049)
  t404 = extract<39:32>(v2049)
  t405 = extract<31:24>(v2049)
  t406 = extract<23:16>(v2049)
  t407 = extract<15:8>(v2049)
  t408 = extract<63:56>(v2055)
  t409 = extract<55:48>(v2055)
  t410 = extract<47:40>(v2055)
  t411 = extract<39:32>(v2055)
  t412 = extract<31:24>(v2055)
  t413 = extract<23:16>(v2055)
  t414 = extract<15:8>(v2055)
  t415 = extract<63:56>(v2054)
  t416 = extract<55:48>(v2054)
  t417 = extract<47:40>(v2054)
  t418 = extract<39:32>(v2054)
  t419 = extract<31:24>(v2054)
  t420 = extract<23:16>(v2054)
  t421 = extract<15:8>(v2054)
  t422 = extract<63:56>(v2051)
  t423 = extract<55:48>(v2051)
  t424 = extract<47:40>(v2051)
  t425 = extract<39:32>(v2051)
  t426 = extract<31:24>(v2051)
  t427 = extract<23:16>(v2051)
  t428 = extract<15:8>(v2051)
  t429 = extract<63:56>(v2247)
  t430 = extract<55:48>(v2247)
  t431 = extract<47:40>(v2247)
  t432 = extract<39:32>(v2247)
  t433 = extract<31:24>(v2247)
  t434 = extract<23:16>(v2247)
  t435 = extract<15:8>(v2247)
  t436 = extract<63:56>(v2058)
  t437 = extract<55:48>(v2058)
  t438 = extract<47:40>(v2058)
  t439 = extract<39:32>(v2058)
  t440 = extract<31:24>(v2058)
  t441 = extract<23:16>(v2058)
  t442 = extract<15:8>(v2058)
  t443 = extract<63:56>(v2053)
  t444 = extract<55:48>(v2053)
  t445 = extract<47:40>(v2053)
  t446 = extract<39:32>(v2053)
  t447 = extract<31:24>(v2053)
  t448 = extract<23:16>(v2053)
  t449 = extract<15:8>(v2053)
  t450 = extract<63:56>(v2057)
  t451 = extract<55:48>(v2057)
  t452 = extract<47:40>(v2057)
  t453 = extract<39:32>(v2057)
  t454 = extract<31:24>(v2057)
  t455 = extract<23:16>(v2057)
  t456 = extract<15:8>(v2057)
  t457 = extract<31:0>(v3571)
  t458 = extract<31:0>(v3627)
  t459 = (v3699 - v3706)
  t460 = ((v3714 == 1) ? 0x1 : 0x0)
  t461 = extract<31:0>(v3739)
  t462 = extract<63:56>(v3657)
  t463 = extract<55:48>(v3657)
  t464 = extract<47:40>(v3657)
  t465 = extract<39:32>(v3657)
  t466 = extract<31:24>(v3657)
  t467 = extract<23:16>(v3657)
  t468 = extract<15:8>(v3657)
  t469 = (v3784 - v3804)
  t470 = extract<31:0>(v3851)
  t471 = extract<31:0>(v3716)
  t472 = (v3907 - v3914)
  t473 = extract<31:0>(v3931)
  t474 = ((v3929 == 1) ? 0x1 : 0x0)
  t475 = extract<31:0>(v3960)
  t476 = extract<31:0>(v4035)
  t477 = ((((v3714 == 1) ? 0x1 : 0x0) & ((v3819 == 1) ? 0x1 : 0x0)) & 0x1)
  t478 = zext<?>(v4074)
  t479 = (v4075 & v3933)
  t480 = extract<63:56>(v4079)
  t481 = extract<55:48>(v4079)
  t482 = extract<47:40>(v4079)
  t483 = extract<39:32>(v4079)
  t484 = extract<31:24>(v4078)
  t485 = extract<23:16>(v4078)
  t486 = extract<15:8>(v4078)
  t487 = (v4110 - v4117)
  t488 = ((v4125 == 1) ? 0x1 : 0x0)
  t489 = extract<31:0>(v4150)
  t490 = extract<63:56>(v4016)
  t491 = extract<55:48>(v4016)
  t492 = extract<47:40>(v4016)
  t493 = extract<39:32>(v4016)
  t494 = extract<31:24>(v4016)
  t495 = extract<23:16>(v4016)
  t496 = extract<15:8>(v4016)
  t497 = (v4193 - v4211)
  t498 = ((v4226 == 1) ? 0x1 : 0x0)
  t499 = extract<31:0>(v4228)
  t500 = extract<31:0>(v4254)
  t501 = extract<31:0>(v4127)
  t502 = (v4310 - v4317)
  t503 = ((v4332 == 1) ? 0x1 : 0x0)
  t504 = extract<31:0>(v4334)
  t505 = ((((v4125 == 1) ? 0x1 : 0x0) & ((v4226 == 1) ? 0x1 : 0x0)) & 0x1)
  t506 = zext<?>(v4379)
  t507 = (v4380 & extract<31:0>(v4334))
  t508 = extract<63:56>(v4384)
  t509 = extract<55:48>(v4384)
  t510 = extract<47:40>(v4384)
  t511 = extract<39:32>(v4384)
  t512 = extract<31:24>(v4383)
  t513 = extract<23:16>(v4383)
  t514 = extract<15:8>(v4383)
  t515 = extract<63:56>(v4417)
  t516 = extract<55:48>(v4417)
  t517 = extract<47:40>(v4417)
  t518 = extract<39:32>(v4417)
  t519 = extract<31:24>(v4417)
  t520 = extract<23:16>(v4417)
  t521 = extract<15:8>(v4417)
  t522 = extract<63:56>(v4446)
  t523 = extract<55:48>(v4446)
  t524 = extract<47:40>(v4446)
  t525 = extract<39:32>(v4446)
  t526 = extract<31:24>(v4446)
  t527 = extract<23:16>(v4446)
  t528 = extract<15:8>(v4446)
  t529 = extract<63:56>(v4698)
  t530 = extract<55:48>(v4698)
  t531 = extract<47:40>(v4698)
  t532 = extract<39:32>(v4698)
  t533 = extract<31:24>(v4698)
  t534 = extract<23:16>(v4698)
  t535 = extract<15:8>(v4698)
  t536 = extract<31:0>(v4746)
  t537 = extract<31:0>(v4831)
  t538 = extract<31:0>(v4887)
  t539 = extract<63:56>(v4928)
  t540 = extract<55:48>(v4928)
  t541 = extract<47:40>(v4928)
  t542 = extract<39:32>(v4928)
  t543 = extract<31:24>(v4928)
  t544 = extract<23:16>(v4928)
  t545 = extract<15:8>(v4928)
  t546 = extract<63:56>(v4946)
  t547 = extract<55:48>(v4946)
  t548 = extract<47:40>(v4946)
  t549 = extract<39:32>(v4946)
  t550 = extract<31:24>(v4946)
  t551 = extract<23:16>(v4946)
  t552 = extract<15:8>(v4946)
  t553 = extract<63:56>(v4973)
  t554 = extract<55:48>(v4973)
  t555 = extract<47:40>(v4973)
  t556 = extract<39:32>(v4973)
  t557 = extract<31:24>(v4973)
  t558 = extract<23:16>(v4973)
  t559 = extract<15:8>(v4973)
  t560 = extract<31:0>(v5056)
  t561 = extract<63:56>(v5101)
  t562 = extract<55:48>(v5101)
  t563 = extract<47:40>(v5101)
  t564 = extract<39:32>(v5101)
  t565 = extract<31:24>(v5101)
  t566 = extract<23:16>(v5101)
  t567 = extract<15:8>(v5101)
  t568 = extract<63:56>(v5127)
  t569 = extract<55:48>(v5127)
  t570 = extract<47:40>(v5127)
  t571 = extract<39:32>(v5127)
  t572 = extract<31:24>(v5127)
  t573 = extract<23:16>(v5127)
  t574 = extract<15:8>(v5127)
  t575 = extract<63:56>(v5140)
  t576 = extract<55:48>(v5140)
  t577 = extract<47:40>(v5140)
  t578 = extract<39:32>(v5140)
  t579 = extract<31:24>(v5140)
  t580 = extract<23:16>(v5140)
  t581 = extract<15:8>(v5140)
  t582 = extract<63:56>(v5153)
  t583 = extract<55:48>(v5153)
  t584 = extract<47:40>(v5153)
  t585 = extract<39:32>(v5153)
  t586 = extract<31:24>(v5153)
  t587 = extract<23:16>(v5153)
  t588 = extract<15:8>(v5153)
  t589 = extract<31:0>(v2057)
  t590 = extract<63:56>(v5180)
  t591 = extract<55:48>(v5180)
  t592 = extract<47:40>(v5180)
  t593 = extract<39:32>(v5180)
  t594 = extract<31:0>(v5345)
  t595 = (v5384 - v5391)
  t596 = (extract<31:0>(v5423) & extract<31:0>(v5326))
  t597 = extract<63:56>(v5426)
  t598 = extract<55:48>(v5426)
  t599 = extract<47:40>(v5426)
  t600 = extract<39:32>(v5426)
  t601 = extract<31:24>(v5425)
  t602 = extract<23:16>(v5425)
  t603 = extract<15:8>(v5425)
  t604 = extract<31:0>(v5463)
  t605 = extract<31:0>(v5515)
  t606 = (v5562 - v5569)
  t607 = ((v5577 == 1) ? 0x1 : 0x0)
  t608 = extract<31:0>(v5619)
  t609 = (v5669 - v5676)
  t610 = extract<31:0>(v5727)
  t611 = extract<31:0>(v5695)
  t612 = (v5776 - v5783)
  t613 = extract<31:0>(v5800)
  t614 = ((v5798 == 1) ? 0x1 : 0x0)
  t615 = extract<31:0>(v5829)
  t616 = extract<63:56>(v5868)
  t617 = extract<55:48>(v5868)
  t618 = extract<47:40>(v5868)
  t619 = extract<39:32>(v5868)
  t620 = extract<31:24>(v5868)
  t621 = extract<23:16>(v5868)
  t622 = extract<15:8>(v5868)
  t623 = (((v5691 == 1) ? 0x1 : 0x0) & ((v5577 == 1) ? 0x1 : 0x0))
  t624 = zext<?>(v5906)
  t625 = (v5907 & v5802)
  t626 = extract<63:56>(v5911)
  t627 = extract<55:48>(v5911)
  t628 = extract<47:40>(v5911)
  t629 = extract<39:32>(v5911)
  t630 = extract<31:24>(v5910)
  t631 = extract<23:16>(v5910)
  t632 = extract<15:8>(v5910)
  t633 = extract<63:56>(v5712)
  t634 = extract<55:48>(v5712)
  t635 = extract<47:40>(v5712)
  t636 = extract<39:32>(v5712)
  t637 = extract<31:24>(v5712)
  t638 = extract<23:16>(v5712)
  t639 = extract<15:8>(v5712)
  t640 = extract<31:0>(v6179)
  t641 = extract<63:56>(v6218)
  t642 = extract<55:48>(v6218)
  t643 = extract<47:40>(v6218)
  t644 = extract<39:32>(v6218)
  t645 = extract<31:24>(v6218)
  t646 = extract<23:16>(v6218)
  t647 = extract<15:8>(v6218)
  t648 = extract<31:0>(v6313)
  t649 = extract<63:56>(v6362)
  t650 = extract<55:48>(v6362)
  t651 = extract<47:40>(v6362)
  t652 = extract<39:32>(v6362)
  t653 = extract<31:24>(v6362)
  t654 = extract<23:16>(v6362)
  t655 = extract<15:8>(v6362)
  t656 = extract<63:56>(v6486)
  t657 = extract<55:48>(v6486)
  t658 = extract<47:40>(v6486)
  t659 = extract<39:32>(v6486)
  t660 = extract<31:24>(v6486)
  t661 = extract<23:16>(v6486)
  t662 = extract<15:8>(v6486)
  t663 = extract<63:56>(v6494)
  t664 = extract<55:48>(v6494)
  t665 = extract<47:40>(v6494)
  t666 = extract<39:32>(v6494)
  t667 = extract<31:24>(v6494)
  t668 = extract<23:16>(v6494)
  t669 = extract<15:8>(v6494)
  t670 = extract<63:56>(v6588)
  t671 = extract<55:48>(v6588)
  t672 = extract<47:40>(v6588)
  t673 = extract<39:32>(v6588)
  t674 = extract<31:24>(v6588)
  t675 = extract<23:16>(v6588)
  t676 = extract<15:8>(v6588)
  t677 = extract<63:56>(v6728)
  t678 = extract<55:48>(v6728)
  t679 = extract<47:40>(v6728)
  t680 = extract<39:32>(v6728)
  t681 = extract<31:24>(v6728)
  t682 = extract<23:16>(v6728)
  t683 = extract<15:8>(v6728)
  t684 = extract<63:56>(v6848)
  t685 = extract<55:48>(v6848)
  t686 = extract<47:40>(v6848)
  t687 = extract<39:32>(v6848)
  t688 = extract<31:24>(v6848)
  t689 = extract<23:16>(v6848)
  t690 = extract<15:8>(v6848)
  t691 = extract<63:56>(v6867)
  t692 = extract<55:48>(v6867)
  t693 = extract<47:40>(v6867)
  t694 = extract<39:32>(v6867)
  t695 = extract<31:24>(v6867)
  t696 = extract<23:16>(v6867)
  t697 = extract<15:8>(v6867)
  t698 = extract<63:56>(v6946)
  t699 = extract<55:48>(v6946)
  t700 = extract<47:40>(v6946)
  t701 = extract<39:32>(v6946)
  t702 = extract<31:24>(v6946)
  t703 = extract<23:16>(v6946)
  t704 = extract<15:8>(v6946)
  t705 = extract<63:56>(v6981)
  t706 = extract<55:48>(v6981)
  t707 = extract<47:40>(v6981)
  t708 = extract<39:32>(v6981)
  t709 = extract<31:24>(v6981)
  t710 = extract<23:16>(v6981)
  t711 = extract<15:8>(v6981)
  t712 = (((v5798 == 1) ? 0x1 : 0x0) & ((v5577 == 1) ? 0x1 : 0x0))
  t713 = zext<?>(v7207)
  t714 = (extract<31:0>(v7211) & v7208)
  t715 = extract<63:56>(v7310)
  t716 = extract<55:48>(v7310)
  t717 = extract<47:40>(v7310)
  t718 = extract<39:32>(v7310)
  t719 = extract<31:24>(v7310)
  t720 = extract<23:16>(v7310)
  t721 = extract<15:8>(v7310)
  t722 = ((((v4332 == 1) ? 0x1 : 0x0) & ((v4125 == 1) ? 0x1 : 0x0)) & v3374)
  t723 = zext<?>(v7497)
  t724 = (v7501 & v7498)
  t725 = (v7504 | 0x1)
  t726 = ((((v3929 == 1) ? 0x1 : 0x0) & 0x1) & ((v3714 == 1) ? 0x1 : 0x0))
  t727 = zext<?>(v7539)
  t728 = (extract<31:0>(v7543) & v7540)
  t729 = (v7545 | v7512)
  t730 = extract<63:56>(v7612)
  t731 = extract<55:48>(v7612)
  t732 = extract<47:40>(v7612)
  t733 = extract<39:32>(v7612)
  t734 = extract<31:24>(v7612)
  t735 = extract<23:16>(v7612)
  t736 = extract<15:8>(v7612)
  t737 = extract<63:56>(v7860)
  t738 = extract<55:48>(v7860)
  t739 = extract<47:40>(v7860)
  t740 = extract<39:32>(v7860)
  t741 = extract<31:24>(v7860)
  t742 = extract<23:16>(v7860)
  t743 = extract<15:8>(v7860)
  t744 = extract<63:56>(v7903)
  t745 = extract<55:48>(v7903)
  t746 = extract<47:40>(v7903)
  t747 = extract<39:32>(v7903)
  t748 = extract<31:24>(v7903)
  t749 = extract<23:16>(v7903)
  t750 = extract<15:8>(v7903)
  t751 = extract<63:56>(v7932)
  t752 = extract<55:48>(v7932)
  t753 = extract<47:40>(v7932)
  t754 = extract<39:32>(v7932)
  t755 = extract<31:24>(v7932)
  t756 = extract<23:16>(v7932)
  t757 = extract<15:8>(v7932)
  t758 = extract<63:56>(v8211)
  t759 = extract<55:48>(v8211)
  t760 = extract<47:40>(v8211)
  t761 = extract<39:32>(v8211)
  t762 = extract<31:24>(v8211)
  t763 = extract<23:16>(v8211)
  t764 = extract<15:8>(v8211)
  t765 = extract<63:56>(v8215)
  t766 = extract<55:48>(v8215)
  t767 = extract<47:40>(v8215)
  t768 = extract<39:32>(v8215)
  t769 = extract<31:24>(v8215)
  t770 = extract<23:16>(v8215)
  t771 = extract<15:8>(v8215)
  t772 = extract<63:56>(v8231)
  t773 = extract<55:48>(v8231)
  t774 = extract<47:40>(v8231)
  t775 = extract<39:32>(v8231)
  t776 = extract<31:24>(v8231)
  t777 = extract<23:16>(v8231)
  t778 = extract<15:8>(v8231)
  t779 = extract<63:56>(v8189)
  t780 = extract<55:48>(v8189)
  t781 = extract<47:40>(v8189)
  t782 = extract<39:32>(v8189)
  t783 = extract<31:24>(v8189)
  t784 = extract<23:16>(v8189)
  t785 = extract<15:8>(v8189)
  t786 = extract<63:56>(v8223)
  t787 = extract<55:48>(v8223)
  t788 = extract<47:40>(v8223)
  t789 = extract<39:32>(v8223)
  t790 = extract<31:24>(v8223)
  t791 = extract<23:16>(v8223)
  t792 = extract<15:8>(v8223)
  t793 = extract<7:0>(v8468)
  t794 = (0x2 * extract<7:0>(v8468))
  t795 = (0x3 * extract<7:0>(v8468))
  t796 = (0x4 * extract<7:0>(v8468))
  t797 = (0x5 * extract<7:0>(v8468))
  t798 = (0x6 * extract<7:0>(v8468))
  t799 = (0x7 * extract<7:0>(v8468))
  t800 = (0x8 * extract<7:0>(v8468))
  t801 = (0x9 * extract<7:0>(v8468))
  t802 = (0xa * extract<7:0>(v8468))
  t803 = (0xb * extract<7:0>(v8468))
  t804 = (0xc * extract<7:0>(v8468))
  t805 = (0xd * extract<7:0>(v8468))
  t806 = (0xe * extract<7:0>(v8468))
  t807 = (0xf * extract<7:0>(v8468))
  t808 = (0x10 * extract<7:0>(v8468))
  t809 = (0x11 * extract<7:0>(v8468))
  t810 = (0x12 * extract<7:0>(v8468))
  t811 = (0x13 * extract<7:0>(v8468))
  t812 = (0x14 * extract<7:0>(v8468))
  t813 = (0x15 * extract<7:0>(v8468))
  t814 = (0x16 * extract<7:0>(v8468))
  t815 = (0x17 * extract<7:0>(v8468))
  t816 = (0x18 * extract<7:0>(v8468))
  t817 = (0x19 * extract<7:0>(v8468))
  t818 = (0x1a * extract<7:0>(v8468))
  t819 = (0x1b * extract<7:0>(v8468))
  t820 = (0x1c * extract<7:0>(v8468))
  t821 = (0x1d * extract<7:0>(v8468))
  t822 = (0x1e * extract<7:0>(v8468))
  t823 = (0x1f * extract<7:0>(v8468))
  t824 = (0x20 * extract<7:0>(v8468))
  t825 = (0x21 * extract<7:0>(v8468))
  t826 = (0x22 * extract<7:0>(v8468))
  t827 = (0x23 * extract<7:0>(v8468))
  t828 = (0x24 * extract<7:0>(v8468))
  t829 = (0x25 * extract<7:0>(v8468))
  t830 = (0x26 * extract<7:0>(v8468))
  t831 = (0x27 * extract<7:0>(v8468))
  t832 = (0x28 * extract<7:0>(v8468))
  t833 = (0x29 * extract<7:0>(v8468))
  t834 = (0x2a * extract<7:0>(v8468))
  t835 = (0x2b * extract<7:0>(v8468))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1810c8bce: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18146b00b: mov rbp, rsp
    rbp = v2770;

    // 0x18146b015: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x18146b024: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x18146b033: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x18146b066: mov r13, rax
    r13 = v2860;

    // 0x18146b076: mov rdi, rax
    rdi = v2870;

    // 0x18146b079: mov r8, rax
    r8 = v2870;

    // 0x18146b07c: xor rdi, rsi
    rdi = v2872;

    // 0x18146b083: mov rdx, rdi
    rdx = v2885;

    // 0x18146b095: mov rax, rdi
    rax = v2885;

    // 0x18146b0a3: xor rax, rdi
    rax = v2885;

    // 0x18146b0b4: mov rdi, r8
    rdi = v2876;

    // 0x18146b0b7: mov r9, r8
    r9 = v2876;

    // 0x18146b0ba: xor rdi, rsi
    rdi = v2946;

    // 0x18146b0c1: mov rdx, rdi
    rdx = v2959;

    // 0x18146b0c8: mov r8, rdi
    r8 = v2959;

    // 0x18146b0e0: mov r10, r8
    r10 = v2999;

    // 0x18146b115: mov rsi, r9
    rsi = v2950;

    // 0x18146b11c: xor rsi, rax
    rsi = v3060;

    // 0x18146b123: mov rdx, rsi
    rdx = v3082;

    // 0x18146b12a: mov rdi, rsi
    rdi = v3082;

    // 0x18146b164: mov r14, rcx
    r14 = v3181;

    // 0x18146b178: mov rsi, r9
    rsi = v2950;

    // 0x18146b17b: xor rsi, rax
    rsi = v3196;

    // 0x18146b182: mov rdx, rsi
    rdx = v3207;

    // 0x18146b189: mov rdi, rsi
    rdi = v3207;

    // 0x18146b1d1: mov rdx, r13
    rdx = v2868;

    // 0x18146b1ec: mov r13, rbx
    r13 = v2818;

    // 0x18146b1f5: mov rsi, rcx
    rsi = v3362;

    // 0x18146b227: mov rdi, rcx
    rdi = v3415;

    // 0x18146b22a: or rdi, rsi
    rdi = v3364;

    // 0x18146b246: mov rax, rcx
    rax = v3452;

    // 0x18146b249: sub rax, rdx
    rax = v3471;

    // 0x18146b24c: imul rax, rdi
    rax = v3473;

    // 0x18146b282: mov r14, qword ptr [r12 + 8]
    r14 = v2059;

    // 0x18146b291: mov rsi, r14
    rsi = v3552;

    // 0x18146b294: xor rsi, rax
    rsi = t1;

    // 0x18146b297: imul rsi, rax
    rsi = t2;

    // 0x18146b29b: mov rdx, rsi
    rdx = v3565;

    // 0x18146b29e: shr rdx, 0x3c
    rdx = t3;

    // 0x18146b2a2: mov r8, rsi
    r8 = v3565;

    // 0x18146b2ab: shr r8, cl
    r8 = t4;

    // 0x18146b2ae: mov ecx, edx
    rcx = t5;

    // 0x18146b2b0: shr r8, cl
    r8 = t6;

    // 0x18146b2b3: xor r8, rsi
    r8 = t7;

    // 0x18146b2b6: mov rbx, r8
    rbx = v3601;

    // 0x18146b2c3: mov r8, r14
    r8 = v3552;

    // 0x18146b2c6: xor r8, rsi
    r8 = t8;

    // 0x18146b2c9: imul r8, rsi
    r8 = t9;

    // 0x18146b2cd: mov rdx, r8
    rdx = v3621;

    // 0x18146b2d0: shr rdx, 0x3c
    rdx = t10;

    // 0x18146b2d4: mov r11, r8
    r11 = v3621;

    // 0x18146b2da: shr r11, cl
    r11 = t11;

    // 0x18146b2dd: mov ecx, edx
    rcx = t12;

    // 0x18146b2df: shr r11, cl
    r11 = t13;

    // 0x18146b2e2: mov rdi, rbx
    rdi = v3608;

    // 0x18146b2e5: imul rdi, rax
    rdi = t14;

    // 0x18146b2e9: xor r11, r8
    r11 = t15;

    // 0x18146b2ec: imul r11, rsi
    r11 = t16;

    // 0x18146b301: xor r11, rdi
    r11 = t17;

    // 0x18146b311: sete r11b
    r11 = t18;

    // 0x18146b323: mov rsi, r14
    rsi = v3552;

    // 0x18146b326: xor rsi, rax
    rsi = t19;

    // 0x18146b329: imul rsi, rax
    rsi = t20;

    // 0x18146b32d: mov rdx, rsi
    rdx = v3733;

    // 0x18146b330: shr rdx, 0x3c
    rdx = t21;

    // 0x18146b334: mov r8, rsi
    r8 = v3733;

    // 0x18146b341: shr r8, cl
    r8 = t22;

    // 0x18146b344: mov ecx, edx
    rcx = t23;

    // 0x18146b346: shr r8, cl
    r8 = t24;

    // 0x18146b349: xor r8, rsi
    r8 = t25;

    // 0x18146b34c: imul r8, rax
    r8 = t26;

    // 0x18146b350: xor r8, rdi
    r8 = t27;

    // 0x18146b353: mov r9, rdi
    r9 = v3657;

    // 0x18146b369: sete dil
    rdi = t28;

    // 0x18146b37e: mov rsi, r14
    rsi = v3552;

    // 0x18146b381: xor rsi, rax
    rsi = t29;

    // 0x18146b384: imul rsi, rax
    rsi = t30;

    // 0x18146b388: mov rdx, rsi
    rdx = v3845;

    // 0x18146b38b: shr rdx, 0x3c
    rdx = t31;

    // 0x18146b38f: mov r8, rsi
    r8 = v3845;

    // 0x18146b394: shr r8, cl
    r8 = t32;

    // 0x18146b397: mov ecx, edx
    rcx = t33;

    // 0x18146b399: shr r8, cl
    r8 = t34;

    // 0x18146b39c: xor r8, rsi
    r8 = t35;

    // 0x18146b39f: imul r8, rax
    r8 = t36;

    // 0x18146b3a3: mov eax, r11d
    rax = t37;

    // 0x18146b3a6: and al, dil
    rax = t38;

    // 0x18146b3a9: and al, r10b
    rax = t39;

    // 0x18146b3ac: xor r8, r9
    r8 = t40;

    // 0x18146b3be: sete dl
    rdx = t41;

    // 0x18146b3c1: mov edi, edx
    rdi = t42;

    // 0x18146b3d3: mov r8, r14
    r8 = v3552;

    // 0x18146b3d6: xor r8, rdx
    r8 = t43;

    // 0x18146b3d9: imul r8, rdx
    r8 = t44;

    // 0x18146b3dd: mov rsi, r8
    rsi = v3954;

    // 0x18146b3e0: shr rsi, 0x3c
    rsi = t45;

    // 0x18146b3ed: mov r9, r8
    r9 = v3954;

    // 0x18146b3f2: shr r9, cl
    r9 = t46;

    // 0x18146b3f5: mov ecx, esi
    rcx = t47;

    // 0x18146b3f7: shr r9, cl
    r9 = t48;

    // 0x18146b3fa: xor r9, r8
    r9 = t49;

    // 0x18146b3fd: imul r9, rdx
    r9 = t50;

    // 0x18146b401: mov r10, r9
    r10 = v4012;

    // 0x18146b40e: mov r8, r14
    r8 = v3552;

    // 0x18146b411: xor r8, rdx
    r8 = t51;

    // 0x18146b414: imul r8, rdx
    r8 = t52;

    // 0x18146b418: mov rsi, r8
    rsi = v4029;

    // 0x18146b41b: shr rsi, 0x3c
    rsi = t53;

    // 0x18146b41f: mov r11, r8
    r11 = v4029;

    // 0x18146b424: shr r11, cl
    r11 = t54;

    // 0x18146b427: mov ecx, esi
    rcx = t55;

    // 0x18146b429: shr r11, cl
    r11 = t56;

    // 0x18146b42c: xor r11, r8
    r11 = t57;

    // 0x18146b42f: imul r11, rdx
    r11 = t58;

    // 0x18146b433: movzx r12d, al
    r12 = t59;

    // 0x18146b437: and r12d, edi
    r12 = t60;

    // 0x18146b444: mov r15, r13
    r15 = v3352;

    // 0x18146b447: mov r13, qword ptr [rbp - 0x50]
    r13 = v3362;

    // 0x18146b44e: xor r11, r10
    r11 = t61;

    // 0x18146b45e: sete dil
    rdi = t62;

    // 0x18146b470: mov r8, r14
    r8 = v3552;

    // 0x18146b473: xor r8, rdx
    r8 = t63;

    // 0x18146b476: imul r8, rdx
    r8 = t64;

    // 0x18146b47a: mov rsi, r8
    rsi = v4144;

    // 0x18146b47d: shr rsi, 0x3c
    rsi = t65;

    // 0x18146b481: mov r11, r8
    r11 = v4144;

    // 0x18146b489: shr r11, cl
    r11 = t66;

    // 0x18146b48c: mov ecx, esi
    rcx = t67;

    // 0x18146b48e: shr r11, cl
    r11 = t68;

    // 0x18146b491: xor r11, r8
    r11 = t69;

    // 0x18146b494: imul r11, rdx
    r11 = t70;

    // 0x18146b498: xor r11, r10
    r11 = t71;

    // 0x18146b4b1: sete dl
    rdx = t72;

    // 0x18146b4c4: mov r8, r14
    r8 = v3552;

    // 0x18146b4c7: xor r8, rax
    r8 = t73;

    // 0x18146b4ca: imul r8, rax
    r8 = t74;

    // 0x18146b4ce: mov rsi, r8
    rsi = v4248;

    // 0x18146b4d1: shr rsi, 0x3c
    rsi = t75;

    // 0x18146b4d5: mov r11, r8
    r11 = v4248;

    // 0x18146b4da: shr r11, cl
    r11 = t76;

    // 0x18146b4dd: mov ecx, esi
    rcx = t77;

    // 0x18146b4df: shr r11, cl
    r11 = t78;

    // 0x18146b4e2: xor r11, r8
    r11 = t79;

    // 0x18146b4e5: imul r11, rax
    r11 = t80;

    // 0x18146b4e9: mov ecx, edi
    rcx = t81;

    // 0x18146b4eb: and cl, dl
    rcx = t82;

    // 0x18146b4ed: and cl, r13b
    rcx = t83;

    // 0x18146b4f0: xor r11, r10
    r11 = t84;

    // 0x18146b502: sete al
    rax = t85;

    // 0x18146b52f: mov rdi, r15
    rdi = v4099;

    // 0x18146b534: movzx ecx, cl
    rcx = t86;

    // 0x18146b537: and ecx, eax
    rcx = t87;

    // 0x18146b54b: mov rsi, rcx
    rsi = v4384;

    // 0x18146b54e: or rsi, rax
    rsi = t88;

    // 0x18146b55e: mov r13, qword ptr [rbp - 0x20]
    r13 = v3415;

    // 0x18146b562: or r13, rsi
    r13 = v4417;

    // 0x18146b569: or rax, r12
    rax = v4079;

    // 0x18146b56c: or rax, qword ptr [rbp - 0x90]
    rax = v4464;

    // 0x18146b573: or rax, r13
    rax = t89;

    // 0x18146b580: imul rcx, rax
    rcx = t90;

    // 0x18146b58e: add rax, rcx
    rax = t91;

    // 0x18146b591: mov r15, rax
    r15 = v4493;

    // 0x18146b5b2: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2792;

    // 0x18146b5c6: mov rax, rcx
    rax = v4535;

    // 0x18146b5d8: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3317;

    // 0x18146b5dc: add rsi, rcx
    rsi = v4556;

    // 0x18146b5e3: add rcx, rax
    rcx = v4556;

    // 0x18146b5ea: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3452;

    // 0x18146b5ee: sub rcx, rax
    rcx = v4610;

    // 0x18146b5f1: imul rcx, qword ptr [rbp - 0x18]
    rcx = v4612;

    // 0x18146b607: mov rcx, rdx
    rcx = v4525;

    // 0x18146b62e: mov rcx, rdi
    rcx = v4375;

    // 0x18146b63b: mov r9, qword ptr [rbp - 0x80]
    r9 = v2673;

    // 0x18146b63f: mov rdx, qword ptr [r9 + 0x120]
    rdx = v2058;

    // 0x18146b64d: sub rdx, rsi
    rdx = t92;

    // 0x18146b650: add rdx, rax
    rdx = t93;

    // 0x18146b65d: mov rax, r14
    rax = v3552;

    // 0x18146b660: mov r11, r14
    r11 = v3552;

    // 0x18146b663: xor r11, rdi
    r11 = t94;

    // 0x18146b666: imul r11, rdi
    r11 = t95;

    // 0x18146b66a: mov rsi, r11
    rsi = v4740;

    // 0x18146b66d: shr rsi, 0x3c
    rsi = t96;

    // 0x18146b679: mov r14, r11
    r14 = v4740;

    // 0x18146b67e: shr r14, cl
    r14 = t97;

    // 0x18146b681: mov ecx, esi
    rcx = t98;

    // 0x18146b683: shr r14, cl
    r14 = t99;

    // 0x18146b690: add r10, rdx
    r10 = t100;

    // 0x18146b693: xor r14, r11
    r14 = t101;

    // 0x18146b696: imul r14, rdi
    r14 = t102;

    // 0x18146b69a: mov r11, r14
    r11 = v4808;

    // 0x18146b6a7: mov rdi, rax
    rdi = v4729;

    // 0x18146b6aa: xor rdi, rdx
    rdi = t103;

    // 0x18146b6ad: imul rdi, rdx
    rdi = t104;

    // 0x18146b6b1: mov rsi, rdi
    rsi = v4825;

    // 0x18146b6b4: shr rsi, 0x3c
    rsi = t105;

    // 0x18146b6b8: mov r13, rdi
    r13 = v4825;

    // 0x18146b6bd: shr r13, cl
    r13 = t106;

    // 0x18146b6c0: mov ecx, esi
    rcx = t107;

    // 0x18146b6c2: shr r13, cl
    r13 = t108;

    // 0x18146b6c5: xor r13, rdi
    r13 = t109;

    // 0x18146b6c8: imul r13, rdx
    r13 = t110;

    // 0x18146b6d6: mov rdi, rax
    rdi = v4729;

    // 0x18146b6d9: xor rdi, rdx
    rdi = t111;

    // 0x18146b6dc: imul rdi, rdx
    rdi = t112;

    // 0x18146b6e0: mov rsi, rdi
    rsi = v4881;

    // 0x18146b6e3: shr rsi, 0x3c
    rsi = t113;

    // 0x18146b6e7: mov r14, rdi
    r14 = v4881;

    // 0x18146b6ec: shr r14, cl
    r14 = t114;

    // 0x18146b6ef: mov ecx, esi
    rcx = t115;

    // 0x18146b6f1: shr r14, cl
    r14 = t116;

    // 0x18146b6f4: xor r14, rdi
    r14 = t117;

    // 0x18146b6f7: imul r14, rdx
    r14 = t118;

    // 0x18146b6fb: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4354;

    // 0x18146b702: xor rcx, qword ptr [r9 + 0x138]
    rcx = t119;

    // 0x18146b710: imul r15, qword ptr [r9 + 0xa0]
    r15 = t120;

    // 0x18146b71f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3362;

    // 0x18146b723: imul r8, rcx
    r8 = v4666;

    // 0x18146b727: imul r10, rcx
    r10 = v4793;

    // 0x18146b72b: mov rcx, r11
    rcx = v4812;

    // 0x18146b72e: xor rcx, r13
    rcx = t121;

    // 0x18146b742: add r11, rcx
    r11 = t122;

    // 0x18146b745: xor r14, r13
    r14 = t123;

    // 0x18146b754: xor rdi, r14
    rdi = t124;

    // 0x18146b75f: setne cl
    rcx = t125;

    // 0x18146b773: mov rsi, rax
    rsi = v4729;

    // 0x18146b776: xor rsi, r14
    rsi = t126;

    // 0x18146b779: imul rsi, r14
    rsi = t127;

    // 0x18146b77d: mov rdx, rsi
    rdx = v5050;

    // 0x18146b780: shr rdx, 0x3c
    rdx = t128;

    // 0x18146b784: mov r12, rsi
    r12 = v5050;

    // 0x18146b789: shr r12, cl
    r12 = t129;

    // 0x18146b78c: mov ecx, edx
    rcx = t130;

    // 0x18146b78e: shr r12, cl
    r12 = t131;

    // 0x18146b79c: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x18146b7a3: mov rcx, qword ptr [r9 + 0x38]
    rcx = v2050;

    // 0x18146b7ae: mov rcx, qword ptr [r9 + 0x50]
    rcx = v2234;

    // 0x18146b7b6: mov rcx, qword ptr [r9 + 0x78]
    rcx = v2048;

    // 0x18146b7c1: mov rcx, qword ptr [r9 + 0x80]
    rcx = v2049;

    // 0x18146b7cf: mov rcx, qword ptr [r9 + 0xf0]
    rcx = v2247;

    // 0x18146b7eb: mov ecx, dword ptr [r9 + 0x178]
    rcx = t132;

    // 0x18146b812: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3481;

    // 0x18146b816: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4572;

    // 0x18146b81e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4591;

    // 0x18146b822: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4620;

    // 0x18146b82a: xor r12, rsi
    r12 = t133;

    // 0x18146b82d: imul r12, r14
    r12 = t134;

    // 0x18146b831: xor r12, r13
    r12 = t135;

    // 0x18146b840: xor rcx, r12
    rcx = t136;

    // 0x18146b843: setne dl
    rdx = t137;

    // 0x18146b84c: or rcx, rdi
    rcx = t138;

    // 0x18146b84f: sete sil
    rsi = t139;

    // 0x18146b85d: mov r15, rax
    r15 = v4729;

    // 0x18146b860: xor r15, r14
    r15 = t140;

    // 0x18146b863: imul r15, r14
    r15 = t141;

    // 0x18146b867: mov rdi, r15
    rdi = v5339;

    // 0x18146b86a: shr rdi, 0x3c
    rdi = t142;

    // 0x18146b86e: mov r12, r15
    r12 = v5339;

    // 0x18146b873: shr r12, cl
    r12 = t143;

    // 0x18146b876: mov ecx, edi
    rcx = t144;

    // 0x18146b878: shr r12, cl
    r12 = t145;

    // 0x18146b87b: xor r12, r15
    r12 = t146;

    // 0x18146b87e: imul r12, r14
    r12 = t147;

    // 0x18146b882: xor r12, r13
    r12 = t148;

    // 0x18146b894: setne dl
    rdx = t149;

    // 0x18146b8a3: sete cl
    rcx = t150;

    // 0x18146b8a6: and ecx, esi
    rcx = t151;

    // 0x18146b8a8: mov rdx, rcx
    rdx = v5426;

    // 0x18146b8b9: mov rsi, rax
    rsi = v4729;

    // 0x18146b8bc: xor rsi, r15
    rsi = t152;

    // 0x18146b8bf: imul rsi, r15
    rsi = t153;

    // 0x18146b8c3: mov rdi, rsi
    rdi = v5457;

    // 0x18146b8c6: shr rdi, 0x3c
    rdi = t154;

    // 0x18146b8ca: mov r14, rsi
    r14 = v5457;

    // 0x18146b8cf: shr r14, cl
    r14 = t155;

    // 0x18146b8d2: mov ecx, edi
    rcx = t156;

    // 0x18146b8d4: shr r14, cl
    r14 = t157;

    // 0x18146b8d7: xor r14, rsi
    r14 = t158;

    // 0x18146b8e4: mov r13, rax
    r13 = v4729;

    // 0x18146b8e7: xor r13, r12
    r13 = t159;

    // 0x18146b8ea: imul r13, r12
    r13 = t160;

    // 0x18146b8ee: mov rdi, r13
    rdi = v5509;

    // 0x18146b8f1: shr rdi, 0x3c
    rdi = t161;

    // 0x18146b8f5: mov rsi, r13
    rsi = v5509;

    // 0x18146b8fa: shr rsi, cl
    rsi = t162;

    // 0x18146b8fd: mov ecx, edi
    rcx = t163;

    // 0x18146b8ff: shr rsi, cl
    rsi = t164;

    // 0x18146b902: imul r14, r15
    r14 = t165;

    // 0x18146b906: xor rsi, r13
    rsi = t166;

    // 0x18146b909: imul rsi, r12
    rsi = t167;

    // 0x18146b90d: imul r11, rdx
    r11 = t168;

    // 0x18146b911: xor r14, rsi
    r14 = t169;

    // 0x18146b933: sete r9b
    r9 = t170;

    // 0x18146b945: mov rdx, rax
    rdx = v4729;

    // 0x18146b948: mov r14, rax
    r14 = v4729;

    // 0x18146b94b: xor r14, r8
    r14 = t171;

    // 0x18146b94e: imul r14, r8
    r14 = t172;

    // 0x18146b952: mov rdi, r14
    rdi = v5613;

    // 0x18146b955: shr rdi, 0x3c
    rdi = t173;

    // 0x18146b959: mov r15, r14
    r15 = v5613;

    // 0x18146b95e: shr r15, cl
    r15 = t174;

    // 0x18146b961: mov ecx, edi
    rcx = t175;

    // 0x18146b963: shr r15, cl
    r15 = t176;

    // 0x18146b96a: xor r15, r14
    r15 = t177;

    // 0x18146b96d: imul r15, r8
    r15 = t178;

    // 0x18146b971: xor r15, rsi
    r15 = t179;

    // 0x18146b983: sete cl
    rcx = t180;

    // 0x18146b986: mov r10, rcx
    r10 = v5693;

    // 0x18146b99a: mov rdi, rdx
    rdi = v5602;

    // 0x18146b99d: mov r15, rdx
    r15 = v5602;

    // 0x18146b9a0: xor rdi, rax
    rdi = t181;

    // 0x18146b9a3: imul rdi, rax
    rdi = t182;

    // 0x18146b9a7: mov r8, rdi
    r8 = v5721;

    // 0x18146b9aa: shr r8, 0x3c
    r8 = t183;

    // 0x18146b9ae: mov r14, rdi
    r14 = v5721;

    // 0x18146b9b3: shr r14, cl
    r14 = t184;

    // 0x18146b9b6: mov ecx, r8d
    rcx = t185;

    // 0x18146b9b9: shr r14, cl
    r14 = t186;

    // 0x18146b9bc: xor r14, rdi
    r14 = t187;

    // 0x18146b9bf: imul r14, rax
    r14 = t188;

    // 0x18146b9c3: mov eax, r10d
    rax = t189;

    // 0x18146b9c6: and al, r9b
    rax = t190;

    // 0x18146b9c9: xor r14, rsi
    r14 = t191;

    // 0x18146b9db: sete dl
    rdx = t192;

    // 0x18146b9de: mov r9d, edx
    r9 = t193;

    // 0x18146b9f1: mov r14, r15
    r14 = v5712;

    // 0x18146b9f4: xor r14, rdi
    r14 = t194;

    // 0x18146b9f7: imul r14, rdi
    r14 = t195;

    // 0x18146b9fb: mov r8, r14
    r8 = v5823;

    // 0x18146b9fe: shr r8, 0x3c
    r8 = t196;

    // 0x18146ba02: mov rdx, r14
    rdx = v5823;

    // 0x18146ba07: shr rdx, cl
    rdx = t197;

    // 0x18146ba0a: mov ecx, r8d
    rcx = t198;

    // 0x18146ba0d: shr rdx, cl
    rdx = t199;

    // 0x18146ba10: xor rdx, r14
    rdx = t200;

    // 0x18146ba13: imul rdx, rdi
    rdx = t201;

    // 0x18146ba17: xor rdx, rsi
    rdx = t202;

    // 0x18146ba1e: mov rcx, rdx
    rcx = v5868;

    // 0x18146ba21: sub rcx, r11
    rcx = t203;

    // 0x18146ba2e: add rdi, rcx
    rdi = t204;

    // 0x18146ba31: movzx eax, al
    rax = t205;

    // 0x18146ba34: and eax, r9d
    rax = t206;

    // 0x18146ba3b: imul rdi, rax
    rdi = t207;

    // 0x18146ba3f: add rdi, r11
    rdi = t208;

    // 0x18146ba4c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2950;

    // 0x18146ba50: xor rcx, rax
    rcx = v5941;

    // 0x18146ba57: mov r8, rcx
    r8 = v5952;

    // 0x18146ba5e: mov rsi, rcx
    rsi = v5952;

    // 0x18146ba61: mov r9, rcx
    r9 = v5952;

    // 0x18146ba89: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4375;

    // 0x18146bac2: mov rax, qword ptr [rbp - 0x50]
    rax = v3362;

    // 0x18146bac8: mov rax, rcx
    rax = v6009;

    // 0x18146bae4: sub r9, rdi
    r9 = t209;

    // 0x18146bae7: imul r9, r13
    r9 = v6100;

    // 0x18146baef: sub rsi, rdi
    rsi = t210;

    // 0x18146baf2: sub rsi, r9
    rsi = t211;

    // 0x18146baff: add rbx, rsi
    rbx = t212;

    // 0x18146bb0c: mov rdx, r15
    rdx = v5712;

    // 0x18146bb16: mov rsi, r15
    rsi = v5712;

    // 0x18146bb19: xor rsi, rax
    rsi = t213;

    // 0x18146bb1c: imul rsi, rax
    rsi = t214;

    // 0x18146bb20: mov r8, rsi
    r8 = v6173;

    // 0x18146bb23: shr r8, 0x3c
    r8 = t215;

    // 0x18146bb27: mov r11, rsi
    r11 = v6173;

    // 0x18146bb2d: shr r11, cl
    r11 = t216;

    // 0x18146bb30: mov ecx, r8d
    rcx = t217;

    // 0x18146bb33: shr r11, cl
    r11 = t218;

    // 0x18146bb36: xor r11, rsi
    r11 = t219;

    // 0x18146bb39: imul r11, rax
    r11 = t220;

    // 0x18146bb3d: xor r11, qword ptr [rbp - 0x78]
    r11 = t221;

    // 0x18146bb45: mov r12, qword ptr [rbp - 0x90]
    r12 = v3674;

    // 0x18146bb50: mov rax, r11
    rax = v6218;

    // 0x18146bb53: sub rax, rdi
    rax = t222;

    // 0x18146bb56: sub rax, r9
    rax = t223;

    // 0x18146bb59: sub rax, rbx
    rax = v6252;

    // 0x18146bb66: add r8, rax
    r8 = t224;

    // 0x18146bb69: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4079;

    // 0x18146bb70: imul r8, r11
    r8 = t225;

    // 0x18146bb74: lea r14, [r9 + rbx]
    r14 = v6108;

    // 0x18146bb78: lea r15, [r14 + rdi]
    r15 = t226;

    // 0x18146bb7c: add r15, r8
    r15 = t227;

    // 0x18146bb89: mov rax, rdx
    rax = v6151;

    // 0x18146bb8c: xor rax, r10
    rax = t228;

    // 0x18146bb8f: imul rax, r10
    rax = t229;

    // 0x18146bb93: mov rdx, rax
    rdx = v6307;

    // 0x18146bb96: shr rdx, 0x3c
    rdx = t230;

    // 0x18146bb9a: mov rsi, rax
    rsi = v6307;

    // 0x18146bb9d: mov cl, byte ptr [rbp - 0x70]
    rcx = t231;

    // 0x18146bba0: shr rsi, cl
    rsi = t232;

    // 0x18146bba3: mov ecx, edx
    rcx = t233;

    // 0x18146bba5: shr rsi, cl
    rsi = t234;

    // 0x18146bbb2: sub rcx, r15
    rcx = t235;

    // 0x18146bbb5: xor rsi, rax
    rsi = t236;

    // 0x18146bbb8: imul rsi, r10
    rsi = t237;

    // 0x18146bbbc: xor rsi, qword ptr [rbp - 0x190]
    rsi = t238;

    // 0x18146bbc7: mov rax, rsi
    rax = v6362;

    // 0x18146bbca: sub rax, rdi
    rax = t239;

    // 0x18146bbcd: sub rax, r9
    rax = t240;

    // 0x18146bbd0: sub rax, rbx
    rax = v6390;

    // 0x18146bbd3: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v4402;

    // 0x18146bbda: imul rcx, rbx
    rcx = v6343;

    // 0x18146bbde: sub rax, r8
    rax = t241;

    // 0x18146bbe1: sub rax, rcx
    rax = t242;

    // 0x18146bbee: add rdx, rax
    rdx = t243;

    // 0x18146bbf1: add rdi, qword ptr [rbp - 0x40]
    rdi = t244;

    // 0x18146bbf5: add rdi, r14
    rdi = t245;

    // 0x18146bbf8: add rdi, r8
    rdi = t246;

    // 0x18146bbfb: add rdi, rcx
    rdi = t247;

    // 0x18146bc08: add rax, rdi
    rax = t248;

    // 0x18146bc0b: mov r10, qword ptr [rbp - 0xe8]
    r10 = v4384;

    // 0x18146bc12: imul rdx, r10
    rdx = t249;

    // 0x18146bc16: add rax, rdx
    rax = t250;

    // 0x18146bc19: mov r15, rax
    r15 = v6486;

    // 0x18146bc20: mov rax, qword ptr [rbp - 0x138]
    rax = v5101;

    // 0x18146bc27: mov rsi, qword ptr [rbp - 0x108]
    rsi = v6011;

    // 0x18146bc2e: sub rax, rsi
    rax = t251;

    // 0x18146bc3b: add rdx, rax
    rdx = t252;

    // 0x18146bc3e: mov rcx, r13
    rcx = v6091;

    // 0x18146bc41: or rcx, qword ptr [rbp - 0x38]
    rcx = t253;

    // 0x18146bc45: or rcx, qword ptr [rbp - 0x10]
    rcx = t254;

    // 0x18146bc49: mov r14, qword ptr [rbp - 0x180]
    r14 = v4417;

    // 0x18146bc50: mov rdi, r14
    rdi = v6545;

    // 0x18146bc53: or rdi, rcx
    rdi = t255;

    // 0x18146bc56: mov r9, r11
    r9 = v6278;

    // 0x18146bc59: mov rax, r11
    rax = v6278;

    // 0x18146bc5c: or rax, r12
    rax = v6558;

    // 0x18146bc5f: or rdi, rax
    rdi = t256;

    // 0x18146bc62: imul rdi, rdx
    rdi = t257;

    // 0x18146bc73: add rdx, rdi
    rdx = t258;

    // 0x18146bc76: mov r13, qword ptr [rbp - 0x80]
    r13 = v2673;

    // 0x18146bc82: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5712;

    // 0x18146bc89: mov r15, qword ptr [rbp - 0x140]
    r15 = v5127;

    // 0x18146bc90: sub r15, rdi
    r15 = t259;

    // 0x18146bc93: mov rdx, rcx
    rdx = v6538;

    // 0x18146bc96: imul rdx, r15
    rdx = t260;

    // 0x18146bc9a: add rdi, rdx
    rdi = t261;

    // 0x18146bc9d: mov r11, qword ptr [rbp - 0x148]
    r11 = v5153;

    // 0x18146bca4: sub r11, rdi
    r11 = t262;

    // 0x18146bcab: add rdx, r11
    rdx = v6634;

    // 0x18146bcae: sub r15, rdx
    r15 = t263;

    // 0x18146bcb1: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4928;

    // 0x18146bcb8: sub rdx, rdi
    rdx = t264;

    // 0x18146bcbb: sub rdx, r11
    rdx = v6678;

    // 0x18146bcbe: add r11, rdi
    r11 = v6638;

    // 0x18146bcc1: imul r15, r9
    r15 = t265;

    // 0x18146bcc5: mov r12, r9
    r12 = v6556;

    // 0x18146bcc8: sub rdx, r15
    rdx = t266;

    // 0x18146bccb: add r11, r15
    r11 = t267;

    // 0x18146bcce: imul rdx, r14
    rdx = t268;

    // 0x18146bcd2: add r11, rdx
    r11 = t269;

    // 0x18146bcd9: mov r9, qword ptr [rbp - 0xd8]
    r9 = v2792;

    // 0x18146bce0: mov r11, qword ptr [rbp - 0x118]
    r11 = v6031;

    // 0x18146bcea: mov rdi, qword ptr [rbp - 0x150]
    rdi = v5140;

    // 0x18146bcf1: sub rdi, r11
    rdi = t270;

    // 0x18146bcfe: add rdx, rdi
    rdx = t271;

    // 0x18146bd01: or rcx, rax
    rcx = t272;

    // 0x18146bd04: imul rcx, rdx
    rcx = t273;

    // 0x18146bd08: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5114;

    // 0x18146bd16: sub rdx, rcx
    rdx = t274;

    // 0x18146bd23: add rdi, rdx
    rdi = t275;

    // 0x18146bd26: add rcx, r11
    rcx = t276;

    // 0x18146bd33: add rdx, rcx
    rdx = t277;

    // 0x18146bd36: imul rdi, r14
    rdi = t278;

    // 0x18146bd3a: add rdx, rdi
    rdx = t279;

    // 0x18146bd44: mov rcx, qword ptr [rbp - 0x168]
    rcx = v4946;

    // 0x18146bd52: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5166;

    // 0x18146bd63: mov rdx, rcx
    rdx = v6890;

    // 0x18146bd73: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v3036;

    // 0x18146bd81: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3168;

    // 0x18146bd8b: or rdx, r12
    rdx = t280;

    // 0x18146bd8e: or rdx, qword ptr [rbp - 0x20]
    rdx = t281;

    // 0x18146bd92: imul rdx, rcx
    rdx = t282;

    // 0x18146bd96: add rdx, qword ptr [rbp - 0x1a0]
    rdx = t283;

    // 0x18146bda4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5180;

    // 0x18146bda8: mov rdx, qword ptr [rbp - 0x188]
    rdx = v4698;

    // 0x18146bdaf: sub rcx, rdx
    rcx = t284;

    // 0x18146bdb2: imul rcx, r14
    rcx = t285;

    // 0x18146bdb6: add rcx, rdx
    rcx = t286;

    // 0x18146bdcb: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2805;

    // 0x18146bdd6: mov r11, qword ptr [rbp - 0x30]
    r11 = v6091;

    // 0x18146bdda: or rax, r11
    rax = t287;

    // 0x18146bdeb: mov r8, rax
    r8 = v7019;

    // 0x18146bdf2: add r8, rdx
    r8 = v7006;

    // 0x18146bdfd: add rdx, qword ptr [rbp - 0x128]
    rdx = v5581;

    // 0x18146be0c: add rdx, rax
    rdx = v7053;

    // 0x18146be0f: add r9, rax
    r9 = v7053;

    // 0x18146be16: add r8, rdx
    r8 = v7077;

    // 0x18146be19: sub r9, rdx
    r9 = v7069;

    // 0x18146be20: add r9, r8
    r9 = v7081;

    // 0x18146be34: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5206;

    // 0x18146be3b: mov rcx, r8
    rcx = v7122;

    // 0x18146be4c: mov rax, r8
    rax = v7122;

    // 0x18146be56: add rdx, rcx
    rdx = v7126;

    // 0x18146be59: mov rsi, qword ptr [rbp - 0x170]
    rsi = v5193;

    // 0x18146be64: add rbx, rdx
    rbx = v7150;

    // 0x18146be67: mov rcx, qword ptr [rbp - 0x160]
    rcx = v5408;

    // 0x18146be6e: or rcx, qword ptr [rbp - 0x178]
    rcx = t288;

    // 0x18146be75: mov rax, qword ptr [rbp - 0x60]
    rax = v5299;

    // 0x18146be79: or rax, r11
    rax = t289;

    // 0x18146be7c: or rcx, rax
    rcx = t290;

    // 0x18146be7f: mov eax, dword ptr [rbp - 0xa8]
    rax = t291;

    // 0x18146be85: and al, byte ptr [rbp - 1]
    rax = t292;

    // 0x18146be88: movzx eax, al
    rax = t293;

    // 0x18146be8b: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5693;

    // 0x18146be92: and edx, eax
    rdx = t294;

    // 0x18146be94: or rdx, rcx
    rdx = t295;

    // 0x18146be97: mov rcx, rdx
    rcx = v7221;

    // 0x18146be9a: mov rax, rdx
    rax = v7221;

    // 0x18146bea0: mov r10, rax
    r10 = v7232;

    // 0x18146bea3: mov r9, rdx
    r9 = v7233;

    // 0x18146beaa: add r9, rcx
    r9 = v7241;

    // 0x18146beb7: mov r15, rax
    r15 = v7232;

    // 0x18146becb: mov r14, rax
    r14 = v7263;

    // 0x18146bece: mov rcx, rdx
    rcx = v7264;

    // 0x18146bed1: add rcx, r15
    rcx = v7257;

    // 0x18146bed4: mov rax, r9
    rax = v7245;

    // 0x18146bedb: add rcx, rax
    rcx = v7282;

    // 0x18146bede: add r14, qword ptr [rbp - 0x20]
    r14 = v7134;

    // 0x18146bee5: mov rax, qword ptr [rbp - 0x98]
    rax = v6946;

    // 0x18146bef3: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v3181;

    // 0x18146bf19: mov r15, r8
    r15 = v7122;

    // 0x18146bf1c: mov rax, r8
    rax = v7122;

    // 0x18146bf22: mov r8, rax
    r8 = v7356;

    // 0x18146bf29: add rdx, r11
    rdx = v7363;

    // 0x18146bf30: add rbx, rdx
    rbx = v7367;

    // 0x18146bf45: mov rax, r10
    rax = v7237;

    // 0x18146bf4b: mov r15, rax
    r15 = v7399;

    // 0x18146bf4e: mov r10, rdx
    r10 = v7400;

    // 0x18146bf51: add r10, r12
    r10 = v7393;

    // 0x18146bf54: add r10, r9
    r10 = v7389;

    // 0x18146bf57: add r8, qword ptr [rbp - 0xf8]
    r8 = v3514;

    // 0x18146bf65: add r8, rax
    r8 = v7424;

    // 0x18146bf73: add r14, r8
    r14 = v7460;

    // 0x18146bf79: mov eax, dword ptr [rbp - 0xac]
    rax = t296;

    // 0x18146bf7f: and al, byte ptr [rbp - 3]
    rax = t297;

    // 0x18146bf82: and al, byte ptr [rbp - 0x50]
    rax = t298;

    // 0x18146bf85: movzx eax, al
    rax = t299;

    // 0x18146bf88: mov edx, dword ptr [rbp - 0xb0]
    rdx = t300;

    // 0x18146bf8e: and edx, eax
    rdx = t301;

    // 0x18146bf90: or edx, dword ptr [rbp - 0xa4]
    rdx = t302;

    // 0x18146bf96: mov edi, edx
    rdi = t302;

    // 0x18146bf98: mov eax, dword ptr [rbp - 0xb4]
    rax = t303;

    // 0x18146bf9e: and al, r13b
    rax = t304;

    // 0x18146bfa1: and al, byte ptr [rbp - 4]
    rax = t305;

    // 0x18146bfa4: movzx eax, al
    rax = t306;

    // 0x18146bfa7: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v3821;

    // 0x18146bfae: and edx, eax
    rdx = t307;

    // 0x18146bfb0: or edx, edi
    rdx = t308;

    // 0x18146bfb2: mov rdi, rdx
    rdi = v7554;

    // 0x18146bfb5: mov rax, qword ptr [rbp - 0xc8]
    rax = v5206;

    // 0x18146bfc9: add rdx, r11
    rdx = v7363;

    // 0x18146bfcc: mov r9, rsi
    r9 = v7158;

    // 0x18146bfd3: add r9, rdx
    r9 = v7572;

    // 0x18146bfd6: add rax, r15
    rax = v7404;

    // 0x18146bfdc: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x18146bfe0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6981;

    // 0x18146bfec: sub rax, r8
    rax = v7594;

    // 0x18146bfef: sbb r9, rbx
    r9 = v7602;

    // 0x18146bff2: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7101;

    // 0x18146c009: add rax, r14
    rax = v7464;

    // 0x18146c01f: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v4973;

    // 0x18146c026: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5868;

    // 0x18146c02a: sub rcx, r9
    rcx = t309;

    // 0x18146c037: add rax, rcx
    rax = t310;

    // 0x18146c03a: mov r11, qword ptr [rbp - 0x38]
    r11 = v5911;

    // 0x18146c03e: imul rax, r11
    rax = t311;

    // 0x18146c042: lea rdx, [r9 + rax]
    rdx = t312;

    // 0x18146c046: mov r10, qword ptr [rbp - 0x40]
    r10 = v5088;

    // 0x18146c04a: lea rdi, [rdx + r10]
    rdi = t313;

    // 0x18146c058: sub rcx, rdi
    rcx = t314;

    // 0x18146c05b: mov r15, qword ptr [rbp - 0x30]
    r15 = v6091;

    // 0x18146c05f: imul rcx, r15
    rcx = v7736;

    // 0x18146c063: add rdi, rcx
    rdi = t315;

    // 0x18146c070: sub r8, rdi
    r8 = t316;

    // 0x18146c073: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6362;

    // 0x18146c077: sub rsi, rdx
    rsi = t317;

    // 0x18146c07a: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4079;

    // 0x18146c081: imul r8, rbx
    r8 = t318;

    // 0x18146c085: sub rsi, rcx
    rsi = t319;

    // 0x18146c088: sub rsi, r8
    rsi = t320;

    // 0x18146c095: add rdx, rsi
    rdx = t321;

    // 0x18146c098: mov rsi, r9
    rsi = v7700;

    // 0x18146c09b: add rsi, r10
    rsi = t322;

    // 0x18146c09e: add rsi, rax
    rsi = t323;

    // 0x18146c0a1: add rsi, rcx
    rsi = t324;

    // 0x18146c0a4: add rsi, r8
    rsi = t325;

    // 0x18146c0b1: add rax, rsi
    rax = t326;

    // 0x18146c0b4: mov r14, qword ptr [rbp - 0xe8]
    r14 = v4384;

    // 0x18146c0bb: imul rdx, r14
    rdx = t327;

    // 0x18146c0bf: add rax, rdx
    rax = t328;

    // 0x18146c0d7: imul rax, rbx
    rax = t329;

    // 0x18146c0e8: add rcx, rax
    rcx = t330;

    // 0x18146c100: add rax, qword ptr [rbp - 0x68]
    rax = t331;

    // 0x18146c116: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5426;

    // 0x18146c11a: imul rax, rcx
    rax = t332;

    // 0x18146c128: imul rdx, rcx
    rdx = t333;

    // 0x18146c136: add rcx, rdx
    rcx = t334;

    // 0x18146c139: imul rcx, r11
    rcx = t335;

    // 0x18146c13d: sub rdx, rcx
    rdx = t336;

    // 0x18146c14a: add rsi, rdx
    rsi = t337;

    // 0x18146c14d: imul rsi, r15
    rsi = v7989;

    // 0x18146c151: sub rdx, rsi
    rdx = t338;

    // 0x18146c15e: add rdi, rdx
    rdi = t339;

    // 0x18146c169: sub rdx, rdi
    rdx = v8001;

    // 0x18146c176: add r8, rdx
    r8 = t340;

    // 0x18146c179: imul r8, rbx
    r8 = t341;

    // 0x18146c17d: sub rdx, r8
    rdx = t342;

    // 0x18146c18a: add r9, rdx
    r9 = t343;

    // 0x18146c18d: imul r9, qword ptr [rbp - 0xe0]
    r9 = v8055;

    // 0x18146c195: sub rdx, r9
    rdx = t344;

    // 0x18146c1a2: add r10, rdx
    r10 = t345;

    // 0x18146c1a5: imul r10, r14
    r10 = t346;

    // 0x18146c1a9: add rax, qword ptr [rbp - 0x48]
    rax = t347;

    // 0x18146c1ad: add rax, rcx
    rax = t348;

    // 0x18146c1b0: add rax, rsi
    rax = t349;

    // 0x18146c1b3: add rax, rdi
    rax = v8105;

    // 0x18146c1b6: add rax, r8
    rax = t350;

    // 0x18146c1b9: add rax, r9
    rax = t351;

    // 0x18146c1bc: add rax, r10
    rax = t352;

    // 0x18146c1c9: add rcx, rax
    rcx = t353;

    // 0x18146c1cc: add rcx, qword ptr [rbp - 0x78]
    rcx = t354;

    // 0x18146c1d7: pop rbp
    rbp = v2057;

    // 0x1803deeeb: mov rsp, r12
    rsp = v7610;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6588;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6728;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6848;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6867;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7310;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7612;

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
    rax = v7641;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v8203;

    // 0x180198970: mov r8, rcx
    r8 = v8203;

    // 0x180198973: imul r8, rax
    r8 = t355;

    // 0x180198977: mov r14, r8
    r14 = v8341;

    // 0x18019897a: shr r14, 0x20
    r14 = t356;

    // 0x18019897e: mov rcx, r8
    rcx = v8341;

    // 0x180198981: shr rcx, 0x3c
    rcx = t357;

    // 0x180198985: shr r14, cl
    r14 = t358;

    // 0x180198988: mov rsi, rdx
    rsi = v8205;

    // 0x18019898b: xor r14, r8
    r14 = t359;

    // 0x18019898e: imul r14, rax
    r14 = t360;

    // 0x180198992: xor r14, rdi
    r14 = t361;

    // 0x18019899f: imul rax, r14
    rax = t362;

    // 0x1801989aa: neg rax
    rax = t363;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t364;

    // 0x1801989c6: neg rax
    rax = t365;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t366;

    // 0x1801989e2: neg rax
    rax = t367;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t368;

    // 0x180198a01: xor r8, rdi
    r8 = t369;

    // 0x180198a04: xor r8, rax
    r8 = t370;

    // 0x180198a11: imul rax, r14
    rax = t371;

    // 0x180198a1c: sub r9, rax
    r9 = t372;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t373;
    *(uint8_t*)0x7fff001fee4e = t374;
    *(uint8_t*)0x7fff001fee4d = t375;
    *(uint8_t*)0x7fff001fee4c = t376;
    *(uint8_t*)0x7fff001fee4b = t377;
    *(uint8_t*)0x7fff001fee4a = t378;
    *(uint8_t*)0x7fff001fee49 = t379;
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
    *(uint8_t*)0x7fff001fee7f = t380;
    *(uint8_t*)0x7fff001fee7e = t381;
    *(uint8_t*)0x7fff001fee7d = t382;
    *(uint8_t*)0x7fff001fee7c = t383;
    *(uint8_t*)0x7fff001fee7b = t384;
    *(uint8_t*)0x7fff001fee7a = t385;
    *(uint8_t*)0x7fff001fee79 = t386;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t387;
    *(uint8_t*)0x7fff001fee26 = t388;
    *(uint8_t*)0x7fff001fee25 = t389;
    *(uint8_t*)0x7fff001fee24 = t390;
    *(uint8_t*)0x7fff001fee23 = t391;
    *(uint8_t*)0x7fff001fee22 = t392;
    *(uint8_t*)0x7fff001fee21 = t393;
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
    *(uint8_t*)0x7fff001feebf = t394;
    *(uint8_t*)0x7fff001feebe = t395;
    *(uint8_t*)0x7fff001feebd = t396;
    *(uint8_t*)0x7fff001feebc = t397;
    *(uint8_t*)0x7fff001feebb = t398;
    *(uint8_t*)0x7fff001feeba = t399;
    *(uint8_t*)0x7fff001feeb9 = t400;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t401;
    *(uint8_t*)0x7fff001feec6 = t402;
    *(uint8_t*)0x7fff001feec5 = t403;
    *(uint8_t*)0x7fff001feec4 = t404;
    *(uint8_t*)0x7fff001feec3 = t405;
    *(uint8_t*)0x7fff001feec2 = t406;
    *(uint8_t*)0x7fff001feec1 = t407;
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
    *(uint8_t*)0x7fff001feee7 = t408;
    *(uint8_t*)0x7fff001feee6 = t409;
    *(uint8_t*)0x7fff001feee5 = t410;
    *(uint8_t*)0x7fff001feee4 = t411;
    *(uint8_t*)0x7fff001feee3 = t412;
    *(uint8_t*)0x7fff001feee2 = t413;
    *(uint8_t*)0x7fff001feee1 = t414;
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
    *(uint8_t*)0x7fff001feeff = t415;
    *(uint8_t*)0x7fff001feefe = t416;
    *(uint8_t*)0x7fff001feefd = t417;
    *(uint8_t*)0x7fff001feefc = t418;
    *(uint8_t*)0x7fff001feefb = t419;
    *(uint8_t*)0x7fff001feefa = t420;
    *(uint8_t*)0x7fff001feef9 = t421;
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
    *(uint8_t*)0x7fff001fef0f = t422;
    *(uint8_t*)0x7fff001fef0e = t423;
    *(uint8_t*)0x7fff001fef0d = t424;
    *(uint8_t*)0x7fff001fef0c = t425;
    *(uint8_t*)0x7fff001fef0b = t426;
    *(uint8_t*)0x7fff001fef0a = t427;
    *(uint8_t*)0x7fff001fef09 = t428;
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
    *(uint8_t*)0x7fff001fef37 = t429;
    *(uint8_t*)0x7fff001fef36 = t430;
    *(uint8_t*)0x7fff001fef35 = t431;
    *(uint8_t*)0x7fff001fef34 = t432;
    *(uint8_t*)0x7fff001fef33 = t433;
    *(uint8_t*)0x7fff001fef32 = t434;
    *(uint8_t*)0x7fff001fef31 = t435;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t436;
    *(uint8_t*)0x7fff001fef66 = t437;
    *(uint8_t*)0x7fff001fef65 = t438;
    *(uint8_t*)0x7fff001fef64 = t439;
    *(uint8_t*)0x7fff001fef63 = t440;
    *(uint8_t*)0x7fff001fef62 = t441;
    *(uint8_t*)0x7fff001fef61 = t442;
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
    *(uint8_t*)0x7fff001fef7f = t443;
    *(uint8_t*)0x7fff001fef7e = t444;
    *(uint8_t*)0x7fff001fef7d = t445;
    *(uint8_t*)0x7fff001fef7c = t446;
    *(uint8_t*)0x7fff001fef7b = t447;
    *(uint8_t*)0x7fff001fef7a = t448;
    *(uint8_t*)0x7fff001fef79 = t449;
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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t450;
    *(uint8_t*)0x7fff001fefbe = t451;
    *(uint8_t*)0x7fff001fefbd = t452;
    *(uint8_t*)0x7fff001fefbc = t453;
    *(uint8_t*)0x7fff001fefbb = t454;
    *(uint8_t*)0x7fff001fefba = t455;
    *(uint8_t*)0x7fff001fefb9 = t456;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18040a957: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1810c8bdf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1810c8bf0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18146b00a: push rbp
    *(uint8_t*)0x7fff001fee37 = t450;
    *(uint8_t*)0x7fff001fee36 = t451;
    *(uint8_t*)0x7fff001fee35 = t452;
    *(uint8_t*)0x7fff001fee34 = t453;
    *(uint8_t*)0x7fff001fee33 = t454;
    *(uint8_t*)0x7fff001fee32 = t455;
    *(uint8_t*)0x7fff001fee31 = t456;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18146b01d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x18146b02c: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x18146b03b: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x18146b0f1: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x2ed8f6e887e9e575;

    // 0x18146b0f8: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3036;

    // 0x18146b105: mov dword ptr [rbp - 0xbc], edx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x18146b118: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v2950;

    // 0x18146b13f: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v3010;

    // 0x18146b154: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x80109f59b5b7cc59;

    // 0x18146b15a: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3168;

    // 0x18146b167: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3181;

    // 0x18146b1b3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xd9b022dac23470c9;

    // 0x18146b1b9: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3284;

    // 0x18146b1c8: mov dword ptr [rbp - 0xb8], eax
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x18146b1d8: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3317;

    // 0x18146b1dc: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3308;

    // 0x18146b1ef: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x194c8e598514b9a;

    // 0x18146b1f8: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3362;

    // 0x18146b208: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x8db4bdf09a15e730;

    // 0x18146b21d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x8db4bdf09a15e72f;

    // 0x18146b223: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3415;

    // 0x18146b22d: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3430;

    // 0x18146b242: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3452;

    // 0x18146b250: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3481;

    // 0x18146b270: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0xb;
    *(uint8_t*)0x7fff001fed3e = 0x6e;
    *(uint8_t*)0x7fff001fed3d = 0xb;
    *(uint8_t*)0x7fff001fed3c = 0xaa;
    *(uint8_t*)0x7fff001fed3b = 0x6f;
    *(uint8_t*)0x7fff001fed3a = 0x2a;
    *(uint8_t*)0x7fff001fed39 = 0x69;
    *(uint64_t*)0x7fff001fed38 = v3514;

    // 0x18146b27b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3533;

    // 0x18146b2ae: mov ecx, edx
    *(bytes<0>*)<sym> = t457;

    // 0x18146b2dd: mov ecx, edx
    *(bytes<0>*)<sym> = t458;

    // 0x18146b2f6: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3674;

    // 0x18146b2fd: mov dword ptr [rbp - 0x24], r10d
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint32_t*)0x7fff001fee0c = 0x1;

    // 0x18146b30e: cmp r11, rax
    *(bytes<0>*)<sym> = t459;

    // 0x18146b315: mov byte ptr [rbp - 4], r11b
    *(uint8_t*)0x7fff001fee2c = t460;
    *(uint8_t*)0x7fff001fee2c = t460;

    // 0x18146b33a: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = 0x72;

    // 0x18146b344: mov ecx, edx
    *(bytes<0>*)<sym> = t461;

    // 0x18146b356: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t462;
    *(uint8_t*)0x7fff001fedbe = t463;
    *(uint8_t*)0x7fff001fedbd = t464;
    *(uint8_t*)0x7fff001fedbc = t465;
    *(uint8_t*)0x7fff001fedbb = t466;
    *(uint8_t*)0x7fff001fedba = t467;
    *(uint8_t*)0x7fff001fedb9 = t468;
    *(uint64_t*)0x7fff001fedb8 = v3657;

    // 0x18146b366: cmp r8, rax
    *(bytes<0>*)<sym> = t469;

    // 0x18146b36d: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3821;

    // 0x18146b397: mov ecx, edx
    *(bytes<0>*)<sym> = t470;

    // 0x18146b3a3: mov eax, r11d
    *(bytes<0>*)<sym> = t471;

    // 0x18146b3bb: cmp r8, rcx
    *(bytes<0>*)<sym> = t472;

    // 0x18146b3c1: mov edi, edx
    *(bytes<0>*)<sym> = t473;

    // 0x18146b3c3: mov dword ptr [rbp - 0xb4], edx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = t474;
    *(uint32_t*)0x7fff001fed7c = t473;

    // 0x18146b3f5: mov ecx, esi
    *(bytes<0>*)<sym> = t475;

    // 0x18146b427: mov ecx, esi
    *(bytes<0>*)<sym> = t476;

    // 0x18146b433: movzx r12d, al
    *(bytes<0>*)<sym> = t477;
    *(bytes<0>*)<sym> = t478;

    // 0x18146b437: and r12d, edi
    *(bytes<0>*)<sym> = t479;

    // 0x18146b43a: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = t480;
    *(uint8_t*)0x7fff001fed66 = t481;
    *(uint8_t*)0x7fff001fed65 = t482;
    *(uint8_t*)0x7fff001fed64 = t483;
    *(uint8_t*)0x7fff001fed63 = t484;
    *(uint8_t*)0x7fff001fed62 = t485;
    *(uint8_t*)0x7fff001fed61 = t486;
    *(uint64_t*)0x7fff001fed60 = v4079;

    // 0x18146b45b: cmp r11, rcx
    *(bytes<0>*)<sym> = t487;

    // 0x18146b462: mov byte ptr [rbp - 3], dil
    *(uint8_t*)0x7fff001fee2d = t488;
    *(uint8_t*)0x7fff001fee2d = t488;

    // 0x18146b48c: mov ecx, esi
    *(bytes<0>*)<sym> = t489;

    // 0x18146b49b: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = t490;
    *(uint8_t*)0x7fff001feca6 = t491;
    *(uint8_t*)0x7fff001feca5 = t492;
    *(uint8_t*)0x7fff001feca4 = t493;
    *(uint8_t*)0x7fff001feca3 = t494;
    *(uint8_t*)0x7fff001feca2 = t495;
    *(uint8_t*)0x7fff001feca1 = t496;
    *(uint64_t*)0x7fff001feca0 = v4016;

    // 0x18146b4ae: cmp r11, rcx
    *(bytes<0>*)<sym> = t497;

    // 0x18146b4b4: mov dword ptr [rbp - 0xb0], edx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = t498;
    *(uint32_t*)0x7fff001fed80 = t499;

    // 0x18146b4dd: mov ecx, esi
    *(bytes<0>*)<sym> = t500;

    // 0x18146b4e9: mov ecx, edi
    *(bytes<0>*)<sym> = t501;

    // 0x18146b4ff: cmp r11, rdx
    *(bytes<0>*)<sym> = t502;

    // 0x18146b505: mov dword ptr [rbp - 0xac], eax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = t503;
    *(uint32_t*)0x7fff001fed84 = t504;

    // 0x18146b525: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4354;

    // 0x18146b534: movzx ecx, cl
    *(bytes<0>*)<sym> = t505;
    *(bytes<0>*)<sym> = t506;

    // 0x18146b537: and ecx, eax
    *(bytes<0>*)<sym> = t507;

    // 0x18146b539: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t508;
    *(uint8_t*)0x7fff001fed4e = t509;
    *(uint8_t*)0x7fff001fed4d = t510;
    *(uint8_t*)0x7fff001fed4c = t511;
    *(uint8_t*)0x7fff001fed4b = t512;
    *(uint8_t*)0x7fff001fed4a = t513;
    *(uint8_t*)0x7fff001fed49 = t514;
    *(uint64_t*)0x7fff001fed48 = v4384;

    // 0x18146b544: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4402;

    // 0x18146b551: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t515;
    *(uint8_t*)0x7fff001fecb6 = t516;
    *(uint8_t*)0x7fff001fecb5 = t517;
    *(uint8_t*)0x7fff001fecb4 = t518;
    *(uint8_t*)0x7fff001fecb3 = t519;
    *(uint8_t*)0x7fff001fecb2 = t520;
    *(uint8_t*)0x7fff001fecb1 = t521;
    *(uint64_t*)0x7fff001fecb0 = v4417;

    // 0x18146b565: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t522;
    *(uint8_t*)0x7fff001fee16 = t523;
    *(uint8_t*)0x7fff001fee15 = t524;
    *(uint8_t*)0x7fff001fee14 = t525;
    *(uint8_t*)0x7fff001fee13 = t526;
    *(uint8_t*)0x7fff001fee12 = t527;
    *(uint8_t*)0x7fff001fee11 = t528;
    *(uint64_t*)0x7fff001fee10 = v4446;

    // 0x18146b5a1: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x39;
    *(uint8_t*)0x7fff001fec9e = 0x9b;
    *(uint8_t*)0x7fff001fec9d = 0x69;
    *(uint8_t*)0x7fff001fec9c = 0x3b;
    *(uint8_t*)0x7fff001fec9b = 0x65;
    *(uint8_t*)0x7fff001fec9a = 0xe2;
    *(uint8_t*)0x7fff001fec99 = 0x27;
    *(uint64_t*)0x7fff001fec98 = v4505;

    // 0x18146b5bf: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x14;
    *(uint8_t*)0x7fff001fec96 = 0x92;
    *(uint8_t*)0x7fff001fec95 = 0x6b;
    *(uint8_t*)0x7fff001fec94 = 0xa8;
    *(uint8_t*)0x7fff001fec93 = 0x9b;
    *(uint8_t*)0x7fff001fec92 = 0x39;
    *(uint8_t*)0x7fff001fec91 = 0xc9;
    *(uint64_t*)0x7fff001fec90 = v4535;

    // 0x18146b5df: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4572;

    // 0x18146b5e6: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4591;

    // 0x18146b5f6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4620;

    // 0x18146b631: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0xb9;
    *(uint8_t*)0x7fff001fed16 = 0xf7;
    *(uint8_t*)0x7fff001fed15 = 0x16;
    *(uint8_t*)0x7fff001fed14 = 0x93;
    *(uint8_t*)0x7fff001fed13 = 0xde;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0x8c;
    *(uint64_t*)0x7fff001fed10 = v4375;

    // 0x18146b646: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t529;
    *(uint8_t*)0x7fff001fecae = t530;
    *(uint8_t*)0x7fff001fecad = t531;
    *(uint8_t*)0x7fff001fecac = t532;
    *(uint8_t*)0x7fff001fecab = t533;
    *(uint8_t*)0x7fff001fecaa = t534;
    *(uint8_t*)0x7fff001feca9 = t535;
    *(uint64_t*)0x7fff001feca8 = v4698;

    // 0x18146b681: mov ecx, esi
    *(bytes<0>*)<sym> = t536;

    // 0x18146b6c0: mov ecx, esi
    *(bytes<0>*)<sym> = t537;

    // 0x18146b6ef: mov ecx, esi
    *(bytes<0>*)<sym> = t538;

    // 0x18146b709: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t539;
    *(uint8_t*)0x7fff001fedae = t540;
    *(uint8_t*)0x7fff001fedad = t541;
    *(uint8_t*)0x7fff001fedac = t542;
    *(uint8_t*)0x7fff001fedab = t543;
    *(uint8_t*)0x7fff001fedaa = t544;
    *(uint8_t*)0x7fff001feda9 = t545;
    *(uint64_t*)0x7fff001feda8 = v4928;

    // 0x18146b718: mov qword ptr [rbp - 0x168], r15
    *(uint8_t*)0x7fff001feccf = t546;
    *(uint8_t*)0x7fff001fecce = t547;
    *(uint8_t*)0x7fff001feccd = t548;
    *(uint8_t*)0x7fff001feccc = t549;
    *(uint8_t*)0x7fff001feccb = t550;
    *(uint8_t*)0x7fff001fecca = t551;
    *(uint8_t*)0x7fff001fecc9 = t552;
    *(uint64_t*)0x7fff001fecc8 = v4946;

    // 0x18146b731: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t553;
    *(uint8_t*)0x7fff001fec8e = t554;
    *(uint8_t*)0x7fff001fec8d = t555;
    *(uint8_t*)0x7fff001fec8c = t556;
    *(uint8_t*)0x7fff001fec8b = t557;
    *(uint8_t*)0x7fff001fec8a = t558;
    *(uint8_t*)0x7fff001fec89 = t559;
    *(uint64_t*)0x7fff001fec88 = v4973;

    // 0x18146b762: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5026;

    // 0x18146b78c: mov ecx, edx
    *(bytes<0>*)<sym> = t560;

    // 0x18146b79f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xd7;
    *(uint8_t*)0x7fff001fedf6 = 0x97;
    *(uint8_t*)0x7fff001fedf5 = 0x45;
    *(uint8_t*)0x7fff001fedf4 = 0xec;
    *(uint8_t*)0x7fff001fedf3 = 0xfd;
    *(uint8_t*)0x7fff001fedf2 = 0x39;
    *(uint8_t*)0x7fff001fedf1 = 0x85;
    *(uint64_t*)0x7fff001fedf0 = v5088;

    // 0x18146b7a7: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t561;
    *(uint8_t*)0x7fff001fecfe = t562;
    *(uint8_t*)0x7fff001fecfd = t563;
    *(uint8_t*)0x7fff001fecfc = t564;
    *(uint8_t*)0x7fff001fecfb = t565;
    *(uint8_t*)0x7fff001fecfa = t566;
    *(uint8_t*)0x7fff001fecf9 = t567;
    *(uint64_t*)0x7fff001fecf8 = v5101;

    // 0x18146b7b2: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x7f;
    *(uint8_t*)0x7fff001fedea = 0xff;
    *(uint8_t*)0x7fff001fede9 = 0xb6;
    *(uint64_t*)0x7fff001fede8 = v5114;

    // 0x18146b7ba: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t568;
    *(uint8_t*)0x7fff001fecf6 = t569;
    *(uint8_t*)0x7fff001fecf5 = t570;
    *(uint8_t*)0x7fff001fecf4 = t571;
    *(uint8_t*)0x7fff001fecf3 = t572;
    *(uint8_t*)0x7fff001fecf2 = t573;
    *(uint8_t*)0x7fff001fecf1 = t574;
    *(uint64_t*)0x7fff001fecf0 = v5127;

    // 0x18146b7c8: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t575;
    *(uint8_t*)0x7fff001fece6 = t576;
    *(uint8_t*)0x7fff001fece5 = t577;
    *(uint8_t*)0x7fff001fece4 = t578;
    *(uint8_t*)0x7fff001fece3 = t579;
    *(uint8_t*)0x7fff001fece2 = t580;
    *(uint8_t*)0x7fff001fece1 = t581;
    *(uint64_t*)0x7fff001fece0 = v5140;

    // 0x18146b7d6: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t582;
    *(uint8_t*)0x7fff001fecee = t583;
    *(uint8_t*)0x7fff001feced = t584;
    *(uint8_t*)0x7fff001fecec = t585;
    *(uint8_t*)0x7fff001feceb = t586;
    *(uint8_t*)0x7fff001fecea = t587;
    *(uint8_t*)0x7fff001fece9 = t588;
    *(uint64_t*)0x7fff001fece8 = v5153;

    // 0x18146b7e4: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x60;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x4;
    *(uint64_t*)0x7fff001fecd8 = v5166;

    // 0x18146b7eb: mov ecx, dword ptr [r9 + 0x178]
    *(bytes<0>*)<sym> = t589;

    // 0x18146b7f2: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t590;
    *(uint8_t*)0x7fff001fee1e = t591;
    *(uint8_t*)0x7fff001fee1d = t592;
    *(uint8_t*)0x7fff001fee1c = t593;
    *(uint8_t*)0x7fff001fee1b = t454;
    *(uint8_t*)0x7fff001fee1a = t455;
    *(uint8_t*)0x7fff001fee19 = t456;
    *(uint64_t*)0x7fff001fee18 = v5180;

    // 0x18146b7fd: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5193;

    // 0x18146b80b: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5206;

    // 0x18146b826: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint8_t*)0x7fff001fec47 = 0xb;
    *(uint8_t*)0x7fff001fec46 = 0x6e;
    *(uint8_t*)0x7fff001fec45 = 0xb;
    *(uint8_t*)0x7fff001fec44 = 0xaa;
    *(uint8_t*)0x7fff001fec43 = 0x6f;
    *(uint8_t*)0x7fff001fec42 = 0x2a;
    *(uint8_t*)0x7fff001fec41 = 0x69;
    *(uint128_t*)0x7fff001fec40 = 0xb6e0baa6f2a694e;

    // 0x18146b846: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5299;

    // 0x18146b876: mov ecx, edi
    *(bytes<0>*)<sym> = t594;

    // 0x18146b891: cmp r12, rcx
    *(bytes<0>*)<sym> = t595;

    // 0x18146b897: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5408;

    // 0x18146b8a6: and ecx, esi
    *(bytes<0>*)<sym> = t596;

    // 0x18146b8ab: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t597;
    *(uint8_t*)0x7fff001fee26 = t598;
    *(uint8_t*)0x7fff001fee25 = t599;
    *(uint8_t*)0x7fff001fee24 = t600;
    *(uint8_t*)0x7fff001fee23 = t601;
    *(uint8_t*)0x7fff001fee22 = t602;
    *(uint8_t*)0x7fff001fee21 = t603;
    *(uint64_t*)0x7fff001fee20 = v5426;

    // 0x18146b8d2: mov ecx, edi
    *(bytes<0>*)<sym> = t604;

    // 0x18146b8fd: mov ecx, edi
    *(bytes<0>*)<sym> = t605;

    // 0x18146b91e: cmp r14, rcx
    *(bytes<0>*)<sym> = t606;

    // 0x18146b92c: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5581;

    // 0x18146b937: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = t607;
    *(uint8_t*)0x7fff001fee2f = t607;

    // 0x18146b961: mov ecx, edi
    *(bytes<0>*)<sym> = t608;

    // 0x18146b966: mov qword ptr [r10 + r13], r12
    *(uint8_t*)0x4f = 0x0;
    *(uint8_t*)0x4e = 0x0;
    *(uint8_t*)0x4d = 0x0;
    *(uint8_t*)0x4c = 0x0;
    *(uint8_t*)0x4b = 0x0;
    *(uint8_t*)0x4a = 0x0;
    *(uint8_t*)0x49 = 0x0;
    *(uint64_t*)0x48 = v5581;

    // 0x18146b980: cmp r15, rax
    *(bytes<0>*)<sym> = t609;

    // 0x18146b989: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5693;

    // 0x18146b9b6: mov ecx, r8d
    *(bytes<0>*)<sym> = t610;

    // 0x18146b9c3: mov eax, r10d
    *(bytes<0>*)<sym> = t611;

    // 0x18146b9d8: cmp r14, rcx
    *(bytes<0>*)<sym> = t612;

    // 0x18146b9de: mov r9d, edx
    *(bytes<0>*)<sym> = t613;

    // 0x18146b9e1: mov dword ptr [rbp - 0xa8], edx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = t614;
    *(uint32_t*)0x7fff001fed88 = t613;

    // 0x18146ba0a: mov ecx, r8d
    *(bytes<0>*)<sym> = t615;

    // 0x18146ba1a: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t616;
    *(uint8_t*)0x7fff001fedde = t617;
    *(uint8_t*)0x7fff001feddd = t618;
    *(uint8_t*)0x7fff001feddc = t619;
    *(uint8_t*)0x7fff001feddb = t620;
    *(uint8_t*)0x7fff001fedda = t621;
    *(uint8_t*)0x7fff001fedd9 = t622;
    *(uint64_t*)0x7fff001fedd8 = v5868;

    // 0x18146ba31: movzx eax, al
    *(bytes<0>*)<sym> = t623;
    *(bytes<0>*)<sym> = t624;

    // 0x18146ba34: and eax, r9d
    *(bytes<0>*)<sym> = t625;

    // 0x18146ba37: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t626;
    *(uint8_t*)0x7fff001fedfe = t627;
    *(uint8_t*)0x7fff001fedfd = t628;
    *(uint8_t*)0x7fff001fedfc = t629;
    *(uint8_t*)0x7fff001fedfb = t630;
    *(uint8_t*)0x7fff001fedfa = t631;
    *(uint8_t*)0x7fff001fedf9 = t632;
    *(uint64_t*)0x7fff001fedf8 = v5911;

    // 0x18146ba93: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x4b;
    *(uint8_t*)0x7fff001fed2e = 0x61;
    *(uint8_t*)0x7fff001fed2d = 0x3f;
    *(uint8_t*)0x7fff001fed2c = 0x13;
    *(uint8_t*)0x7fff001fed2b = 0x16;
    *(uint8_t*)0x7fff001fed2a = 0x40;
    *(uint8_t*)0x7fff001fed29 = 0xbc;
    *(uint64_t*)0x7fff001fed28 = v6011;

    // 0x18146baa7: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x40;
    *(uint8_t*)0x7fff001fed1e = 0x66;
    *(uint8_t*)0x7fff001fed1d = 0x1f;
    *(uint8_t*)0x7fff001fed1c = 0x9c;
    *(uint8_t*)0x7fff001fed1b = 0x79;
    *(uint8_t*)0x7fff001fed1a = 0x7;
    *(uint8_t*)0x7fff001fed19 = 0x53;
    *(uint64_t*)0x7fff001fed18 = v6031;

    // 0x18146babb: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x8d;
    *(uint8_t*)0x7fff001fed26 = 0x1f;
    *(uint8_t*)0x7fff001fed25 = 0xe5;
    *(uint8_t*)0x7fff001fed24 = 0x4f;
    *(uint8_t*)0x7fff001fed23 = 0x6;
    *(uint8_t*)0x7fff001fed22 = 0x4b;
    *(uint8_t*)0x7fff001fed21 = 0xef;
    *(uint64_t*)0x7fff001fed20 = v6051;

    // 0x18146bacd: mov dword ptr [rbp - 0xa4], edx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint32_t*)0x7fff001fed8c = 0x1;

    // 0x18146baeb: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6091;

    // 0x18146bb0f: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = t633;
    *(uint8_t*)0x7fff001fed36 = t634;
    *(uint8_t*)0x7fff001fed35 = t635;
    *(uint8_t*)0x7fff001fed34 = t636;
    *(uint8_t*)0x7fff001fed33 = t637;
    *(uint8_t*)0x7fff001fed32 = t638;
    *(uint8_t*)0x7fff001fed31 = t639;
    *(uint64_t*)0x7fff001fed30 = v5712;

    // 0x18146bb30: mov ecx, r8d
    *(bytes<0>*)<sym> = t640;

    // 0x18146bb41: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t641;
    *(uint8_t*)0x7fff001fedce = t642;
    *(uint8_t*)0x7fff001fedcd = t643;
    *(uint8_t*)0x7fff001fedcc = t644;
    *(uint8_t*)0x7fff001fedcb = t645;
    *(uint8_t*)0x7fff001fedca = t646;
    *(uint8_t*)0x7fff001fedc9 = t647;
    *(uint64_t*)0x7fff001fedc8 = v6218;

    // 0x18146bba3: mov ecx, edx
    *(bytes<0>*)<sym> = t648;

    // 0x18146bbc3: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t649;
    *(uint8_t*)0x7fff001fedc6 = t650;
    *(uint8_t*)0x7fff001fedc5 = t651;
    *(uint8_t*)0x7fff001fedc4 = t652;
    *(uint8_t*)0x7fff001fedc3 = t653;
    *(uint8_t*)0x7fff001fedc2 = t654;
    *(uint8_t*)0x7fff001fedc1 = t655;
    *(uint64_t*)0x7fff001fedc0 = v6362;

    // 0x18146bc1c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t656;
    *(uint8_t*)0x7fff001fedbe = t657;
    *(uint8_t*)0x7fff001fedbd = t658;
    *(uint8_t*)0x7fff001fedbc = t659;
    *(uint8_t*)0x7fff001fedbb = t660;
    *(uint8_t*)0x7fff001fedba = t661;
    *(uint8_t*)0x7fff001fedb9 = t662;
    *(uint64_t*)0x7fff001fedb8 = v6486;

    // 0x18146bc7a: mov qword ptr [r13], r15
    *(uint8_t*)0x7fff001fee47 = t663;
    *(uint8_t*)0x7fff001fee46 = t664;
    *(uint8_t*)0x7fff001fee45 = t665;
    *(uint8_t*)0x7fff001fee44 = t666;
    *(uint8_t*)0x7fff001fee43 = t667;
    *(uint8_t*)0x7fff001fee42 = t668;
    *(uint8_t*)0x7fff001fee41 = t669;
    *(uint64_t*)0x7fff001fee40 = v6494;

    // 0x18146bc7e: mov qword ptr [r13 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t670;
    *(uint8_t*)0x7fff001fee7e = t671;
    *(uint8_t*)0x7fff001fee7d = t672;
    *(uint8_t*)0x7fff001fee7c = t673;
    *(uint8_t*)0x7fff001fee7b = t674;
    *(uint8_t*)0x7fff001fee7a = t675;
    *(uint8_t*)0x7fff001fee79 = t676;
    *(uint64_t*)0x7fff001fee78 = v6588;

    // 0x18146bcd5: mov qword ptr [r13 + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t677;
    *(uint8_t*)0x7fff001feebe = t678;
    *(uint8_t*)0x7fff001feebd = t679;
    *(uint8_t*)0x7fff001feebc = t680;
    *(uint8_t*)0x7fff001feebb = t681;
    *(uint8_t*)0x7fff001feeba = t682;
    *(uint8_t*)0x7fff001feeb9 = t683;
    *(uint64_t*)0x7fff001feeb8 = v6728;

    // 0x18146bd3d: mov qword ptr [r13 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t684;
    *(uint8_t*)0x7fff001feec6 = t685;
    *(uint8_t*)0x7fff001feec5 = t686;
    *(uint8_t*)0x7fff001feec4 = t687;
    *(uint8_t*)0x7fff001feec3 = t688;
    *(uint8_t*)0x7fff001feec2 = t689;
    *(uint8_t*)0x7fff001feec1 = t690;
    *(uint64_t*)0x7fff001feec0 = v6848;

    // 0x18146bd4b: mov qword ptr [r13 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t691;
    *(uint8_t*)0x7fff001feee6 = t692;
    *(uint8_t*)0x7fff001feee5 = t693;
    *(uint8_t*)0x7fff001feee4 = t694;
    *(uint8_t*)0x7fff001feee3 = t695;
    *(uint8_t*)0x7fff001feee2 = t696;
    *(uint8_t*)0x7fff001feee1 = t697;
    *(uint64_t*)0x7fff001feee0 = v6867;

    // 0x18146bd9d: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t698;
    *(uint8_t*)0x7fff001fed9e = t699;
    *(uint8_t*)0x7fff001fed9d = t700;
    *(uint8_t*)0x7fff001fed9c = t701;
    *(uint8_t*)0x7fff001fed9b = t702;
    *(uint8_t*)0x7fff001fed9a = t703;
    *(uint8_t*)0x7fff001fed99 = t704;
    *(uint64_t*)0x7fff001fed98 = v6946;

    // 0x18146bdb9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t705;
    *(uint8_t*)0x7fff001fee1e = t706;
    *(uint8_t*)0x7fff001fee1d = t707;
    *(uint8_t*)0x7fff001fee1c = t708;
    *(uint8_t*)0x7fff001fee1b = t709;
    *(uint8_t*)0x7fff001fee1a = t710;
    *(uint8_t*)0x7fff001fee19 = t711;
    *(uint64_t*)0x7fff001fee18 = v6981;

    // 0x18146be23: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7101;

    // 0x18146be52: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7134;

    // 0x18146be7f: mov eax, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t613;

    // 0x18146be88: movzx eax, al
    *(bytes<0>*)<sym> = t712;
    *(bytes<0>*)<sym> = t713;

    // 0x18146be92: and edx, eax
    *(bytes<0>*)<sym> = t714;

    // 0x18146beec: mov qword ptr [r13 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t715;
    *(uint8_t*)0x7fff001fef3e = t716;
    *(uint8_t*)0x7fff001fef3d = t717;
    *(uint8_t*)0x7fff001fef3c = t718;
    *(uint8_t*)0x7fff001fef3b = t719;
    *(uint8_t*)0x7fff001fef3a = t720;
    *(uint8_t*)0x7fff001fef39 = t721;
    *(uint64_t*)0x7fff001fef38 = v7310;

    // 0x18146bf79: mov eax, dword ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = t504;

    // 0x18146bf85: movzx eax, al
    *(bytes<0>*)<sym> = t722;
    *(bytes<0>*)<sym> = t723;

    // 0x18146bf88: mov edx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t499;

    // 0x18146bf8e: and edx, eax
    *(bytes<0>*)<sym> = t724;

    // 0x18146bf90: or edx, dword ptr [rbp - 0xa4]
    *(bytes<0>*)<sym> = t725;

    // 0x18146bf98: mov eax, dword ptr [rbp - 0xb4]
    *(bytes<0>*)<sym> = t473;

    // 0x18146bfa4: movzx eax, al
    *(bytes<0>*)<sym> = t726;
    *(bytes<0>*)<sym> = t727;

    // 0x18146bfae: and edx, eax
    *(bytes<0>*)<sym> = t728;

    // 0x18146bfb0: or edx, edi
    *(bytes<0>*)<sym> = t729;

    // 0x18146bfe4: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t730;
    *(uint8_t*)0x7fff001fef66 = t731;
    *(uint8_t*)0x7fff001fef65 = t732;
    *(uint8_t*)0x7fff001fef64 = t733;
    *(uint8_t*)0x7fff001fef63 = t734;
    *(uint8_t*)0x7fff001fef62 = t735;
    *(uint8_t*)0x7fff001fef61 = t736;
    *(uint64_t*)0x7fff001fef60 = v7612;

    // 0x18146bff9: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7641;

    // 0x18146c00f: mov qword ptr [r12 + 0x188], r9
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v7670;

    // 0x18146c017: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7662;

    // 0x18146c0c2: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t737;
    *(uint8_t*)0x7fff001fefde = t738;
    *(uint8_t*)0x7fff001fefdd = t739;
    *(uint8_t*)0x7fff001fefdc = t740;
    *(uint8_t*)0x7fff001fefdb = t741;
    *(uint8_t*)0x7fff001fefda = t742;
    *(uint8_t*)0x7fff001fefd9 = t743;
    *(uint64_t*)0x7fff001fefd8 = v7860;

    // 0x18146c0eb: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t744;
    *(uint8_t*)0x7fff001fefe6 = t745;
    *(uint8_t*)0x7fff001fefe5 = t746;
    *(uint8_t*)0x7fff001fefe4 = t747;
    *(uint8_t*)0x7fff001fefe3 = t748;
    *(uint8_t*)0x7fff001fefe2 = t749;
    *(uint8_t*)0x7fff001fefe1 = t750;
    *(uint64_t*)0x7fff001fefe0 = v7903;

    // 0x18146c104: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t751;
    *(uint8_t*)0x7fff001fefee = t752;
    *(uint8_t*)0x7fff001fefed = t753;
    *(uint8_t*)0x7fff001fefec = t754;
    *(uint8_t*)0x7fff001fefeb = t755;
    *(uint8_t*)0x7fff001fefea = t756;
    *(uint8_t*)0x7fff001fefe9 = t757;
    *(uint64_t*)0x7fff001fefe8 = v7932;

    // 0x1803deeee: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xee;
    *(uint64_t*)0x7fff001fee38 = 0x1803deef3;

    // 0x1803deefb: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xef;
    *(uint64_t*)0x7fff001feff8 = 0x1803def00;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t758;
    *(uint8_t*)0x7fff001feff6 = t759;
    *(uint8_t*)0x7fff001feff5 = t760;
    *(uint8_t*)0x7fff001feff4 = t761;
    *(uint8_t*)0x7fff001feff3 = t762;
    *(uint8_t*)0x7fff001feff2 = t763;
    *(uint8_t*)0x7fff001feff1 = t764;
    *(uint64_t*)0x7fff001feff0 = v8211;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t765;
    *(uint8_t*)0x7fff001fefee = t766;
    *(uint8_t*)0x7fff001fefed = t767;
    *(uint8_t*)0x7fff001fefec = t768;
    *(uint8_t*)0x7fff001fefeb = t769;
    *(uint8_t*)0x7fff001fefea = t770;
    *(uint8_t*)0x7fff001fefe9 = t771;
    *(uint64_t*)0x7fff001fefe8 = v8215;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t772;
    *(uint8_t*)0x7fff001fefe6 = t773;
    *(uint8_t*)0x7fff001fefe5 = t774;
    *(uint8_t*)0x7fff001fefe4 = t775;
    *(uint8_t*)0x7fff001fefe3 = t776;
    *(uint8_t*)0x7fff001fefe2 = t777;
    *(uint8_t*)0x7fff001fefe1 = t778;
    *(uint64_t*)0x7fff001fefe0 = v8231;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t779;
    *(uint8_t*)0x7fff001fefde = t780;
    *(uint8_t*)0x7fff001fefdd = t781;
    *(uint8_t*)0x7fff001fefdc = t782;
    *(uint8_t*)0x7fff001fefdb = t783;
    *(uint8_t*)0x7fff001fefda = t784;
    *(uint8_t*)0x7fff001fefd9 = t785;
    *(uint64_t*)0x7fff001fefd8 = v8189;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t786;
    *(uint8_t*)0x7fff001fefd6 = t787;
    *(uint8_t*)0x7fff001fefd5 = t788;
    *(uint8_t*)0x7fff001fefd4 = t789;
    *(uint8_t*)0x7fff001fefd3 = t790;
    *(uint8_t*)0x7fff001fefd2 = t791;
    *(uint8_t*)0x7fff001fefd1 = t792;
    *(uint64_t*)0x7fff001fefd0 = v8223;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x399781002c769ce2: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t793;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t793;

    // 0x399781002c769ce4: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t794;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t794;

    // 0x399781002c769ce6: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t795;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t795;

    // 0x399781002c769ce8: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t796;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t796;

    // 0x399781002c769cea: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t797;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t797;

    // 0x399781002c769cec: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t798;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t798;

    // 0x399781002c769cee: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t799;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t799;

    // 0x399781002c769cf0: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t800;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t800;

    // 0x399781002c769cf2: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t801;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t801;

    // 0x399781002c769cf4: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t802;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t802;

    // 0x399781002c769cf6: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t803;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t803;

    // 0x399781002c769cf8: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t804;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t804;

    // 0x399781002c769cfa: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t805;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t805;

    // 0x399781002c769cfc: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t806;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t806;

    // 0x399781002c769cfe: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t807;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t807;

    // 0x399781002c769d00: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t808;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t808;

    // 0x399781002c769d02: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t809;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t809;

    // 0x399781002c769d04: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t810;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t810;

    // 0x399781002c769d06: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t811;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t811;

    // 0x399781002c769d08: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t812;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t812;

    // 0x399781002c769d0a: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t813;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t813;

    // 0x399781002c769d0c: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t814;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t814;

    // 0x399781002c769d0e: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t815;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t815;

    // 0x399781002c769d10: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t816;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t816;

    // 0x399781002c769d12: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t817;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t817;

    // 0x399781002c769d14: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t818;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t818;

    // 0x399781002c769d16: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t819;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t819;

    // 0x399781002c769d18: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t820;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t820;

    // 0x399781002c769d1a: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t821;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t821;

    // 0x399781002c769d1c: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t822;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t822;

    // 0x399781002c769d1e: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t823;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t823;

    // 0x399781002c769d20: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t824;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t824;

    // 0x399781002c769d22: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t825;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t825;

    // 0x399781002c769d24: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t826;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t826;

    // 0x399781002c769d26: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t827;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t827;

    // 0x399781002c769d28: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t828;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t828;

    // 0x399781002c769d2a: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t829;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t829;

    // 0x399781002c769d2c: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t830;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t830;

    // 0x399781002c769d2e: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t831;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t831;

    // 0x399781002c769d30: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t832;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t832;

    // 0x399781002c769d32: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t833;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t833;

    // 0x399781002c769d34: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t834;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t834;

    // 0x399781002c769d36: add byte ptr [rax], al
    *(uint8_t*)0x1a0d6ef2a0e47144 = t835;
    *(uint8_t*)0x1a0d6ef2a0e47144 = t835;
```
