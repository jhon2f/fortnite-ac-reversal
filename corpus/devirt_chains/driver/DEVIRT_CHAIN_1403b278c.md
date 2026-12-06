# Devirtualized pseudocode — chain driver_1403b278c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b278c` |
| seed | `0xf45851a2a749e838` |
| insns_emulated | `4000` |
| expected_insns | `2819` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3fe385e26df28a8c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 901 |
| raw mem_writes | 7243 |
| stmts after lifting | 8144 |
| constant-only writes before fold | 7012 |
| constant-only writes after fold  | 7012 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 6537 |
| CSE duplicate RHS avoided | 27 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xc464e9aadf388d0d
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef58
   rip = 0x3fe385e26df28a8e
```

## CSE common sub-expressions

```
    t1 = (v3638 * v3558)
    t2 = (v3670 >> 0x36)
    t3 = zext<?>(v3679)
    t4 = (v3759 >> 0x1b)
    t5 = zext<?>(v3768)
    t6 = zext<?>(v3786)
    t7 = concat(0x0, (((~(v3803) & ~(v3807)) == 1) ? 0x1 : 0x0))
    t8 = zext<?>(v3811)
    t9 = zext<?>(v3830)
   t10 = concat(0x0, (((~(v3847) & ~(v3851)) == 1) ? 0x1 : 0x0))
   t11 = concat(0x0, ((v3867 == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v3871)
   t13 = zext<?>(v3879)
   t14 = zext<?>(v3887)
   t15 = (v3820 << 0x1b)
   t16 = (v3787 | v3896)
   t17 = (v3888 << 0x36)
   t18 = (v3903 & v3420)
   t19 = (v3919 | v3912)
   t20 = zext<?>(v3933)
   t21 = zext<?>(v3941)
   t22 = (v3949 >> 0x3f)
   t23 = zext<?>(v3965)
   t24 = concat(0x0, extract<7:0>(v3941))
   t25 = (v3984 ^ v3982)
   t26 = (v3986 * v3982)
   t27 = (v3997 >> 0x3c)
   t28 = (v4006 >> 0x20)
   t29 = (v4008 >> (zext<64>(extract<7:0>(v3999)) & 0x3f))
   t30 = concat(0x0, (extract<7:0>(v3941) & extract<7:0>(v3951)))
   t31 = concat(0x0, ((extract<7:0>(v3941) & extract<7:0>(v3951)) ^ extract<7:0>(v3941)))
   t32 = (v4015 ^ v3993)
   t33 = (v4036 * v3982)
   t34 = (v4049 ^ v4047)
   t35 = (v4051 * v4047)
   t36 = (v4062 >> 0x3c)
   t37 = (v4071 >> 0x20)
   t38 = (v4073 >> (zext<64>(extract<7:0>(v4064)) & 0x3f))
   t39 = (v4080 ^ v4058)
   t40 = (v4087 * v4047)
   t41 = (v4094 ^ v4043)
   t42 = (v4107 ^ v4105)
   t43 = (v4109 * v4105)
   t44 = (v4120 >> 0x3c)
   t45 = (v4129 >> 0x20)
   t46 = (v4131 >> (zext<64>(extract<7:0>(v4122)) & 0x3f))
   t47 = (v4145 ^ v4098)
   t48 = (v4138 ^ v4116)
   t49 = (v4154 * v4105)
   t50 = (v4161 ^ v4043)
   t51 = (v3926 ^ v4172)
   t52 = (v4174 * v4172)
   t53 = (v4185 >> 0x3c)
   t54 = (v4194 >> 0x20)
   t55 = (v4196 >> (zext<64>(extract<7:0>(v4187)) & 0x3f))
   t56 = (v4210 ^ v4165)
   t57 = (v4212 | v4147)
   t58 = (v4203 ^ v4181)
   t59 = (v4226 * v4172)
   t60 = (v4233 ^ v4043)
   t61 = (v4244 ^ v4237)
   t62 = (v4246 | v4219)
   t63 = concat(0x0, ~(((extract<7:0>(v3941) & extract<7:0>(v3951)) ^ extract<7:0>(v3941))))
   t64 = concat(extract<63:8>(v4253), ((v4258 == 0) ? 0x1 : 0x0))
   t65 = concat(extract<63:8>(v4253), (((v4258 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3941) & extract<7:0>(v3951)) ^ extract<7:0>(v3941)))))
   t66 = concat(0x0, (((v4258 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3941) & extract<7:0>(v3951)) ^ extract<7:0>(v3941)))))
   t67 = concat(0x0, ((((v4258 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3941) & extract<7:0>(v3951)) ^ extract<7:0>(v3941)))) & extract<7:0>(v3951)))
   t68 = concat(0x0, (((((v4258 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3941) & extract<7:0>(v3951)) ^ extract<7:0>(v3941)))) & extract<7:0>(v3951)) ^ (((v4258 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3941) & extract<7:0>(v3951)) ^ extract<7:0>(v3941))))))
   t69 = zext<?>(v4293)
   t70 = (v4309 * v4294)
   t71 = (v4333 - v4317)
   t72 = (v4349 + v4317)
   t73 = zext<?>(v4385)
   t74 = zext<?>(v4390)
   t75 = zext<?>(v4398)
   t76 = zext<?>(v4412)
   t77 = zext<?>(v4433)
   t78 = zext<?>(v4436)
   t79 = zext<?>(v4445)
   t80 = (v4453 >> 0x1b)
   t81 = zext<?>(v4464)
   t82 = zext<?>(v4467)
   t83 = zext<?>(v4509)
   t84 = zext<?>(v4525)
   t85 = zext<?>(v4541)
   t86 = (v4542 << 0x1b)
   t87 = (v4446 | v4552)
   t88 = (v4573 >> 0x36)
   t89 = zext<?>(v4582)
   t90 = zext<?>(v4593)
   t91 = concat(0x0, (extract<15:0>(v4575) + zext<?>(v4688)))
   t92 = zext<?>(v4705)
   t93 = (v4706 << 0x36)
   t94 = (v4559 & v4715)
   t95 = (v4717 | v4708)
   t96 = (v4731 - v4724)
   t97 = (v4733 * v4741)
   t98 = (v4749 - v4724)
   t99 = (v4743 + v4724)
  t100 = (v4751 - v4743)
  t101 = (v4809 * v4741)
  t102 = (v4817 - v4811)
  t103 = (v4835 + v4811)
  t104 = (v4897 * v4741)
  t105 = (v4899 - v4907)
  t106 = (v4919 + v4907)
  t107 = (v5468 * v4815)
  t108 = (v5500 - v5476)
  t109 = (v5516 + v5508)
  t110 = (v5526 + v5476)
  t111 = (v5582 - v5574)
  t112 = (v5592 + v5584)
  t113 = (v5639 ^ v5635)
  t114 = (v5641 * v5635)
  t115 = (v5652 >> 0x3c)
  t116 = (v5661 >> 0x20)
  t117 = (v5663 >> (zext<64>(extract<7:0>(v5654)) & 0x3f))
  t118 = (v5670 ^ v5648)
  t119 = (v5686 ^ v5684)
  t120 = (v5688 * v5684)
  t121 = (v5699 >> 0x3c)
  t122 = (v5708 >> 0x20)
  t123 = (v5710 >> (zext<64>(extract<7:0>(v5701)) & 0x3f))
  t124 = (v5677 * v5635)
  t125 = (v5717 ^ v5695)
  t126 = (v5728 * v5684)
  t127 = (v5724 ^ v5735)
  t128 = (v5748 ^ v5746)
  t129 = (v5750 * v5746)
  t130 = (v5761 >> 0x3c)
  t131 = (v5770 >> 0x20)
  t132 = (v5772 >> (zext<64>(extract<7:0>(v5763)) & 0x3f))
  t133 = (v5786 ^ v5739)
  t134 = (v5779 ^ v5757)
  t135 = (v5795 * v5746)
  t136 = (v5802 ^ v5735)
  t137 = (v5813 ^ v5806)
  t138 = (v5815 | v5788)
  t139 = (v5831 ^ v5829)
  t140 = (v5833 * v5829)
  t141 = (v5844 >> 0x3c)
  t142 = (v5853 >> 0x20)
  t143 = (v5855 >> (zext<64>(extract<7:0>(v5846)) & 0x3f))
  t144 = (v5862 ^ v5840)
  t145 = (v5869 * v5829)
  t146 = (v5876 ^ v5735)
  t147 = (v5887 ^ v5880)
  t148 = (v5898 * v4815)
  t149 = (v5921 * v4815)
  t150 = (v5927 + v5923)
  t151 = (v5889 | v5822)
  t152 = concat(0x0, ((v5955 == 1) ? 0x1 : 0x0))
  t153 = (v5961 ^ v5959)
  t154 = (v5963 * v5959)
  t155 = (v5974 >> 0x3c)
  t156 = (v5983 >> 0x20)
  t157 = (v5985 >> (zext<64>(extract<7:0>(v5976)) & 0x3f))
  t158 = (v5992 ^ v5970)
  t159 = (v6006 * v5959)
  t160 = (v6013 ^ v5735)
  t161 = (v5923 + v6017)
  t162 = (v6040 + v6032)
  t163 = (v5906 + v3287)
  t164 = (v6066 + v6058)
  t165 = (v6105 * v6139)
  t166 = (v6180 * v5637)
  t167 = (v6182 + v6190)
  t168 = (v6190 + v5637)
  t169 = (v6198 - v6218)
  t170 = (v6225 * v6135)
  t171 = (v6206 - v6218)
  t172 = (v6237 - v6233)
  t173 = (v6253 + v6233)
  t174 = (v6269 + v6261)
  t175 = (v6302 - v6304)
  t176 = (v6395 * v6397)
  t177 = (v6405 * v6135)
  t178 = (v6417 - v6413)
  t179 = (v6457 & v6453)
  t180 = (0xffffffffffffffff + v6099)
  t181 = (v6466 & v6453)
  t182 = (v6491 >> 0x28)
  t183 = zext<?>(v6508)
  t184 = (v6509 << 0x28)
  t185 = (v6534 | v6468)
  t186 = (v6548 * v6541)
  t187 = (v6455 - v6614)
  t188 = (v6649 << 0x1b)
  t189 = (v6658 | v6651)
  t190 = (v6667 << 0x36)
  t191 = (v6660 & v6676)
  t192 = (v6678 | v6669)
  t193 = (v6692 - v6685)
  t194 = (v6694 * v6702)
  t195 = (v6704 + v6685)
  t196 = zext<?>(v6727)
  t197 = (v6730 * v6728)
  t198 = (v6732 - v6736)
  t199 = (v6728 - v6736)
  t200 = (v6786 - v6788)
  t201 = zext<?>(v6829)
  t202 = zext<?>(v6839)
  t203 = zext<?>(v6850)
  t204 = concat(0x0, (((~(v6867) & ~(v6871)) == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v6877)
  t206 = zext<?>(v6886)
  t207 = zext<?>(v6902)
  t208 = zext<?>(v6911)
  t209 = (v6903 << 0x1b)
  t210 = (v6851 | v6919)
  t211 = concat(0x0, ((v6945 == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v6949)
  t213 = concat(0x0, (extract<15:0>(v4575) + zext<?>(v6959)))
  t214 = zext<?>(v7110)
  t215 = (v6926 & v7119)
  t216 = (v7111 << 0x36)
  t217 = (v7121 | v7128)
  t218 = (v7142 - v7135)
  t219 = (v7144 * v6702)
  t220 = (v7152 + v7135)
  t221 = (v7240 + v6017)
  t222 = (v7303 * v7307)
  t223 = (v7313 + v7309)
  t224 = (v7305 * v7327)
  t225 = (v7333 + v7327)
  t226 = (v7329 + v3532)
  t227 = (v7369 + v6967)
  t228 = (v7385 + v7377)
  t229 = (0xffffffffffffffff + v7479)
  t230 = (0x1 + v7558)
  t231 = (v7423 + v7423)
  t232 = (v7453 | v7571)
  t233 = (v7588 * v7586)
  t234 = (v7594 >> 0x20)
  t235 = (v7603 >> 0x3c)
  t236 = (v7596 >> (zext<64>(extract<7:0>(v7605)) & 0x3f))
  t237 = (v7612 ^ v7590)
  t238 = (v7619 * v7586)
  t239 = (v7626 ^ v7579)
  t240 = zext<?>(v7637)
  t241 = zext<?>(v7646)
  t242 = zext<?>(v7651)
  t243 = zext<?>(v7659)
  t244 = (v7684 * v7630)
  t245 = (v7690 ^ v7579)
  t246 = (v7692 ^ v7686)
  t247 = (v7796 * v7794)
  t248 = (v7802 >> 0x20)
  t249 = (v7811 >> 0x3c)
  t250 = (v7804 >> (zext<64>(extract<7:0>(v7813)) & 0x3f))
  t251 = (v7820 ^ v7798)
  t252 = (v7829 * v7794)
  t253 = (v7836 ^ v7790)
  t254 = (v7861 * v7840)
  t255 = -(v7863)
  t256 = (v7879 * v7840)
  t257 = (v7885 ^ v7790)
  t258 = (v7887 ^ v7881)
  t259 = (v7901 * v7840)
  t260 = (v7907 - v7903)
  t261 = extract<63:56>(v2048)
  t262 = extract<55:48>(v2048)
  t263 = extract<47:40>(v2048)
  t264 = extract<39:32>(v2048)
  t265 = extract<31:24>(v2048)
  t266 = extract<23:16>(v2048)
  t267 = extract<15:8>(v2048)
  t268 = extract<63:56>(v2050)
  t269 = extract<55:48>(v2050)
  t270 = extract<47:40>(v2050)
  t271 = extract<39:32>(v2050)
  t272 = extract<31:24>(v2050)
  t273 = extract<23:16>(v2050)
  t274 = extract<15:8>(v2050)
  t275 = extract<63:56>(v2054)
  t276 = extract<55:48>(v2054)
  t277 = extract<47:40>(v2054)
  t278 = extract<39:32>(v2054)
  t279 = extract<31:24>(v2054)
  t280 = extract<23:16>(v2054)
  t281 = extract<15:8>(v2054)
  t282 = extract<63:56>(v2058)
  t283 = extract<55:48>(v2058)
  t284 = extract<47:40>(v2058)
  t285 = extract<39:32>(v2058)
  t286 = extract<31:24>(v2058)
  t287 = extract<23:16>(v2058)
  t288 = extract<15:8>(v2058)
  t289 = extract<63:56>(v2056)
  t290 = extract<55:48>(v2056)
  t291 = extract<47:40>(v2056)
  t292 = extract<39:32>(v2056)
  t293 = extract<31:24>(v2056)
  t294 = extract<23:16>(v2056)
  t295 = extract<15:8>(v2056)
  t296 = extract<63:56>(v2051)
  t297 = extract<55:48>(v2051)
  t298 = extract<47:40>(v2051)
  t299 = extract<39:32>(v2051)
  t300 = extract<31:24>(v2051)
  t301 = extract<23:16>(v2051)
  t302 = extract<15:8>(v2051)
  t303 = extract<63:56>(v2053)
  t304 = extract<55:48>(v2053)
  t305 = extract<47:40>(v2053)
  t306 = extract<39:32>(v2053)
  t307 = extract<31:24>(v2053)
  t308 = extract<23:16>(v2053)
  t309 = extract<15:8>(v2053)
  t310 = extract<63:56>(v2055)
  t311 = extract<55:48>(v2055)
  t312 = extract<47:40>(v2055)
  t313 = extract<39:32>(v2055)
  t314 = extract<31:24>(v2055)
  t315 = extract<23:16>(v2055)
  t316 = extract<15:8>(v2055)
  t317 = extract<63:56>(v2057)
  t318 = extract<55:48>(v2057)
  t319 = extract<47:40>(v2057)
  t320 = extract<39:32>(v2057)
  t321 = extract<31:24>(v2057)
  t322 = extract<23:16>(v2057)
  t323 = extract<15:8>(v2057)
  t324 = extract<63:56>(v2403)
  t325 = extract<55:48>(v2403)
  t326 = extract<47:40>(v2403)
  t327 = extract<39:32>(v2403)
  t328 = extract<31:24>(v2403)
  t329 = extract<23:16>(v2403)
  t330 = extract<15:8>(v2403)
  t331 = extract<63:56>(v2059)
  t332 = extract<55:48>(v2059)
  t333 = extract<47:40>(v2059)
  t334 = extract<39:32>(v2059)
  t335 = extract<31:24>(v2059)
  t336 = extract<23:16>(v2059)
  t337 = extract<15:8>(v2059)
  t338 = extract<63:56>(v2049)
  t339 = extract<55:48>(v2049)
  t340 = extract<47:40>(v2049)
  t341 = extract<39:32>(v2049)
  t342 = extract<31:24>(v2049)
  t343 = extract<23:16>(v2049)
  t344 = extract<15:8>(v2049)
  t345 = extract<63:56>(v3322)
  t346 = extract<55:48>(v3322)
  t347 = extract<47:40>(v3322)
  t348 = extract<39:32>(v3322)
  t349 = extract<31:24>(v3322)
  t350 = extract<23:16>(v3322)
  t351 = extract<15:8>(v3322)
  t352 = extract<63:56>(v3351)
  t353 = extract<55:48>(v3351)
  t354 = extract<47:40>(v3351)
  t355 = extract<39:32>(v3351)
  t356 = extract<31:24>(v3351)
  t357 = extract<23:16>(v3351)
  t358 = extract<15:8>(v3351)
  t359 = extract<63:56>(v3493)
  t360 = extract<55:48>(v3493)
  t361 = extract<47:40>(v3493)
  t362 = extract<39:32>(v3493)
  t363 = extract<31:24>(v3493)
  t364 = extract<23:16>(v3493)
  t365 = extract<15:8>(v3493)
  t366 = extract<63:56>(v3506)
  t367 = extract<55:48>(v3506)
  t368 = extract<47:40>(v3506)
  t369 = extract<39:32>(v3506)
  t370 = extract<31:24>(v3506)
  t371 = extract<23:16>(v3506)
  t372 = extract<15:8>(v3506)
  t373 = extract<63:56>(v3545)
  t374 = extract<55:48>(v3545)
  t375 = extract<47:40>(v3545)
  t376 = extract<39:32>(v3545)
  t377 = extract<31:24>(v3545)
  t378 = extract<23:16>(v3545)
  t379 = extract<15:8>(v3545)
  t380 = extract<63:56>(v3560)
  t381 = extract<55:48>(v3560)
  t382 = extract<47:40>(v3560)
  t383 = extract<39:32>(v3560)
  t384 = extract<31:24>(v3560)
  t385 = extract<23:16>(v3560)
  t386 = extract<15:8>(v3560)
  t387 = extract<63:56>(v3573)
  t388 = extract<55:48>(v3573)
  t389 = extract<47:40>(v3573)
  t390 = extract<39:32>(v3573)
  t391 = extract<31:24>(v3573)
  t392 = extract<23:16>(v3573)
  t393 = extract<15:8>(v3573)
  t394 = extract<63:56>(v3586)
  t395 = extract<55:48>(v3586)
  t396 = extract<47:40>(v3586)
  t397 = extract<39:32>(v3586)
  t398 = extract<31:24>(v3586)
  t399 = extract<23:16>(v3586)
  t400 = extract<15:8>(v3586)
  t401 = extract<63:56>(v3599)
  t402 = extract<55:48>(v3599)
  t403 = extract<47:40>(v3599)
  t404 = extract<39:32>(v3599)
  t405 = extract<31:24>(v3599)
  t406 = extract<23:16>(v3599)
  t407 = extract<15:8>(v3599)
  t408 = extract<63:56>(v3612)
  t409 = extract<55:48>(v3612)
  t410 = extract<47:40>(v3612)
  t411 = extract<39:32>(v3612)
  t412 = extract<31:24>(v3612)
  t413 = extract<23:16>(v3612)
  t414 = extract<15:8>(v3612)
  t415 = extract<63:56>(v3558)
  t416 = extract<55:48>(v3558)
  t417 = extract<47:40>(v3558)
  t418 = extract<39:32>(v3558)
  t419 = extract<31:24>(v3558)
  t420 = extract<23:16>(v3558)
  t421 = extract<15:8>(v3558)
  t422 = extract<31:0>(v3672)
  t423 = extract<31:0>(v3655)
  t424 = (v3768 & 0x7ffffff)
  t425 = -(v3786)
  t426 = (extract<31:0>(v3761) + extract<31:0>(v3809))
  t427 = (v3811 & 0x7ffffff)
  t428 = -(v3830)
  t429 = (extract<31:0>(v3869) & extract<31:0>(v3809))
  t430 = (v3871 | extract<31:0>(v3853))
  t431 = (v3879 + v3679)
  t432 = (v3887 >> 0x9)
  t433 = (v3933 & 0x1)
  t434 = extract<31:0>(v3951)
  t435 = (((((v4258 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3941) & extract<7:0>(v3951)) ^ extract<7:0>(v3941)))) & extract<7:0>(v3951)) ^ (((v4258 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3941) & extract<7:0>(v3951)) ^ extract<7:0>(v3941)))))
  t436 = zext<?>(v4292)
  t437 = extract<63:56>(v4294)
  t438 = extract<55:48>(v4294)
  t439 = extract<47:40>(v4294)
  t440 = extract<39:32>(v4294)
  t441 = extract<31:24>(v4293)
  t442 = extract<23:16>(v4293)
  t443 = extract<15:8>(v4293)
  t444 = extract<31:0>(v4383)
  t445 = (v4385 & 0x7ffffff)
  t446 = extract<63:56>(v4399)
  t447 = extract<55:48>(v4399)
  t448 = extract<47:40>(v4399)
  t449 = extract<39:32>(v4399)
  t450 = extract<31:24>(v4383)
  t451 = extract<23:16>(v4383)
  t452 = extract<15:8>(v4383)
  t453 = (v4398 & 0x7ffffff)
  t454 = extract<63:56>(v4413)
  t455 = extract<55:48>(v4413)
  t456 = extract<47:40>(v4413)
  t457 = extract<39:32>(v4413)
  t458 = extract<31:24>(v4412)
  t459 = extract<23:16>(v4412)
  t460 = extract<15:8>(v4412)
  t461 = (v4433 + 0x26)
  t462 = (v4436 & 0x7ffffff)
  t463 = extract<31:0>(v4457)
  t464 = (v4464 & 0x7ffffff)
  t465 = extract<63:56>(v4510)
  t466 = extract<55:48>(v4510)
  t467 = extract<47:40>(v4510)
  t468 = extract<39:32>(v4510)
  t469 = extract<31:24>(v4457)
  t470 = extract<23:16>(v4457)
  t471 = extract<15:8>(v4457)
  t472 = (v4509 & 0x7ffffff)
  t473 = (v4445 - v4412)
  t474 = (extract<31:0>(v4457) + zext<?>(v4535))
  t475 = extract<31:0>(v4575)
  t476 = (v4541 & 0x7ffffff)
  t477 = extract<63:56>(v4591)
  t478 = extract<55:48>(v4591)
  t479 = extract<47:40>(v4591)
  t480 = extract<39:32>(v4591)
  t481 = extract<31:24>(v4575)
  t482 = extract<23:16>(v4575)
  t483 = extract<15:8>(v4575)
  t484 = extract<63:56>(v4667)
  t485 = extract<55:48>(v4667)
  t486 = extract<47:40>(v4667)
  t487 = extract<39:32>(v4667)
  t488 = (v4593 - v4525)
  t489 = (extract<15:0>(v4575) + zext<?>(v4688))
  t490 = zext<?>(v4704)
  t491 = extract<63:56>(v5005)
  t492 = extract<55:48>(v5005)
  t493 = extract<47:40>(v5005)
  t494 = extract<39:32>(v5005)
  t495 = extract<31:24>(v5005)
  t496 = extract<23:16>(v5005)
  t497 = extract<15:8>(v5005)
  t498 = extract<63:56>(v5049)
  t499 = extract<55:48>(v5049)
  t500 = extract<47:40>(v5049)
  t501 = extract<39:32>(v5049)
  t502 = extract<31:24>(v5049)
  t503 = extract<23:16>(v5049)
  t504 = extract<15:8>(v5049)
  t505 = extract<63:56>(v5093)
  t506 = extract<55:48>(v5093)
  t507 = extract<47:40>(v5093)
  t508 = extract<39:32>(v5093)
  t509 = extract<31:24>(v5093)
  t510 = extract<23:16>(v5093)
  t511 = extract<15:8>(v5093)
  t512 = extract<63:56>(v5181)
  t513 = extract<55:48>(v5181)
  t514 = extract<47:40>(v5181)
  t515 = extract<39:32>(v5181)
  t516 = extract<31:24>(v5181)
  t517 = extract<23:16>(v5181)
  t518 = extract<15:8>(v5181)
  t519 = extract<63:56>(v5225)
  t520 = extract<55:48>(v5225)
  t521 = extract<47:40>(v5225)
  t522 = extract<39:32>(v5225)
  t523 = extract<31:24>(v5225)
  t524 = extract<23:16>(v5225)
  t525 = extract<15:8>(v5225)
  t526 = extract<63:56>(v4455)
  t527 = extract<55:48>(v4455)
  t528 = extract<47:40>(v4455)
  t529 = extract<39:32>(v4455)
  t530 = extract<31:24>(v4455)
  t531 = extract<23:16>(v4455)
  t532 = extract<15:8>(v4455)
  t533 = extract<63:56>(v5311)
  t534 = extract<55:48>(v5311)
  t535 = extract<47:40>(v5311)
  t536 = extract<39:32>(v5311)
  t537 = extract<31:24>(v5311)
  t538 = extract<23:16>(v5311)
  t539 = extract<15:8>(v5311)
  t540 = extract<63:56>(v5546)
  t541 = extract<55:48>(v5546)
  t542 = extract<47:40>(v5546)
  t543 = extract<39:32>(v5546)
  t544 = extract<31:24>(v5546)
  t545 = extract<23:16>(v5546)
  t546 = extract<15:8>(v5546)
  t547 = extract<63:56>(v6080)
  t548 = extract<55:48>(v6080)
  t549 = extract<47:40>(v6080)
  t550 = extract<39:32>(v6080)
  t551 = extract<31:24>(v6080)
  t552 = extract<23:16>(v6080)
  t553 = extract<15:8>(v6080)
  t554 = extract<63:56>(v6139)
  t555 = extract<55:48>(v6139)
  t556 = extract<47:40>(v6139)
  t557 = extract<39:32>(v6139)
  t558 = extract<63:56>(v6161)
  t559 = extract<55:48>(v6161)
  t560 = extract<47:40>(v6161)
  t561 = extract<39:32>(v6161)
  t562 = extract<31:24>(v6161)
  t563 = extract<23:16>(v6161)
  t564 = extract<15:8>(v6161)
  t565 = extract<63:56>(v6283)
  t566 = extract<55:48>(v6283)
  t567 = extract<47:40>(v6283)
  t568 = extract<39:32>(v6283)
  t569 = extract<31:24>(v6283)
  t570 = extract<23:16>(v6283)
  t571 = extract<15:8>(v6283)
  t572 = (v6468 - v6459)
  t573 = ((extract<31:0>(v6493) + 0xffffffff) + zext<?>(v6502))
  t574 = extract<63:56>(v6628)
  t575 = extract<55:48>(v6628)
  t576 = extract<47:40>(v6628)
  t577 = extract<39:32>(v6628)
  t578 = extract<31:24>(v6628)
  t579 = extract<23:16>(v6628)
  t580 = extract<15:8>(v6628)
  t581 = extract<63:56>(v6708)
  t582 = extract<55:48>(v6708)
  t583 = extract<47:40>(v6708)
  t584 = extract<39:32>(v6708)
  t585 = extract<31:24>(v6708)
  t586 = extract<23:16>(v6708)
  t587 = extract<15:8>(v6708)
  t588 = extract<31:0>(v3351)
  t589 = extract<63:56>(v6802)
  t590 = extract<55:48>(v6802)
  t591 = extract<47:40>(v6802)
  t592 = extract<39:32>(v6802)
  t593 = extract<31:24>(v6802)
  t594 = extract<23:16>(v6802)
  t595 = extract<15:8>(v6802)
  t596 = (v4398 + 0x28)
  t597 = (v6839 & 0x7ffffff)
  t598 = -(v6829)
  t599 = (v4509 + extract<31:0>(v6873))
  t600 = (v6877 & 0x7ffffff)
  t601 = (v6850 - v6829)
  t602 = ((v4509 + extract<31:0>(v6873)) + zext<?>(v6896))
  t603 = (0x7ffffff & v6902)
  t604 = (extract<31:0>(v6947) & extract<31:0>(v6873))
  t605 = (v6911 - v6886)
  t606 = extract<63:56>(v6967)
  t607 = extract<55:48>(v6967)
  t608 = extract<47:40>(v6967)
  t609 = extract<39:32>(v6967)
  t610 = extract<31:24>(v6967)
  t611 = extract<23:16>(v6967)
  t612 = extract<15:8>(v6967)
  t613 = extract<63:56>(v6980)
  t614 = extract<55:48>(v6980)
  t615 = extract<47:40>(v6980)
  t616 = extract<39:32>(v6980)
  t617 = extract<31:24>(v6980)
  t618 = extract<23:16>(v6980)
  t619 = extract<15:8>(v6980)
  t620 = extract<63:56>(v6993)
  t621 = extract<55:48>(v6993)
  t622 = extract<47:40>(v6993)
  t623 = extract<39:32>(v6993)
  t624 = extract<31:24>(v6993)
  t625 = extract<23:16>(v6993)
  t626 = extract<15:8>(v6993)
  t627 = extract<63:56>(v6318)
  t628 = extract<55:48>(v6318)
  t629 = extract<47:40>(v6318)
  t630 = extract<39:32>(v6318)
  t631 = extract<31:24>(v6318)
  t632 = extract<23:16>(v6318)
  t633 = extract<15:8>(v6318)
  t634 = extract<63:56>(v6445)
  t635 = extract<55:48>(v6445)
  t636 = extract<47:40>(v6445)
  t637 = extract<39:32>(v6445)
  t638 = extract<31:24>(v6445)
  t639 = extract<23:16>(v6445)
  t640 = extract<15:8>(v6445)
  t641 = extract<63:56>(v7050)
  t642 = extract<55:48>(v7050)
  t643 = extract<47:40>(v7050)
  t644 = extract<39:32>(v7050)
  t645 = extract<31:24>(v7050)
  t646 = extract<23:16>(v7050)
  t647 = extract<15:8>(v7050)
  t648 = extract<63:56>(v7063)
  t649 = extract<55:48>(v7063)
  t650 = extract<47:40>(v7063)
  t651 = extract<39:32>(v7063)
  t652 = extract<31:24>(v7063)
  t653 = extract<23:16>(v7063)
  t654 = extract<15:8>(v7063)
  t655 = extract<63:56>(v6778)
  t656 = extract<55:48>(v6778)
  t657 = extract<47:40>(v6778)
  t658 = extract<39:32>(v6778)
  t659 = extract<31:24>(v6778)
  t660 = extract<23:16>(v6778)
  t661 = extract<15:8>(v6778)
  t662 = extract<63:56>(v7087)
  t663 = extract<55:48>(v7087)
  t664 = extract<47:40>(v7087)
  t665 = extract<39:32>(v7087)
  t666 = extract<31:24>(v7087)
  t667 = extract<23:16>(v7087)
  t668 = extract<15:8>(v7087)
  t669 = (extract<31:0>(v7102) + v6949)
  t670 = extract<63:56>(v7156)
  t671 = extract<55:48>(v7156)
  t672 = extract<47:40>(v7156)
  t673 = extract<39:32>(v7156)
  t674 = extract<31:24>(v7156)
  t675 = extract<23:16>(v7156)
  t676 = extract<15:8>(v7156)
  t677 = extract<63:56>(v7443)
  t678 = extract<55:48>(v7443)
  t679 = extract<47:40>(v7443)
  t680 = extract<39:32>(v7443)
  t681 = extract<31:24>(v7443)
  t682 = extract<23:16>(v7443)
  t683 = extract<15:8>(v7443)
  t684 = extract<63:56>(v7475)
  t685 = extract<55:48>(v7475)
  t686 = extract<47:40>(v7475)
  t687 = extract<39:32>(v7475)
  t688 = extract<31:24>(v7475)
  t689 = extract<23:16>(v7475)
  t690 = extract<15:8>(v7475)
  t691 = extract<63:56>(v7473)
  t692 = extract<55:48>(v7473)
  t693 = extract<47:40>(v7473)
  t694 = extract<39:32>(v7473)
  t695 = extract<31:24>(v7473)
  t696 = extract<23:16>(v7473)
  t697 = extract<15:8>(v7473)
  t698 = extract<63:56>(v7479)
  t699 = extract<55:48>(v7479)
  t700 = extract<47:40>(v7479)
  t701 = extract<39:32>(v7479)
  t702 = extract<31:24>(v7479)
  t703 = extract<23:16>(v7479)
  t704 = extract<15:8>(v7479)
  t705 = (extract<31:0>(v7568) - extract<31:0>(v7479))
  t706 = (extract<31:0>(v7630) * 0xffff99b8)
  t707 = (v7646 ^ 0xffff9d81)
  t708 = (v7651 + v7637)
  t709 = extract<15:8>(v7637)
  t710 = extract<7:0>(v7637)
  t711 = extract<15:0>(v7637)
  t712 = extract<15:8>(v7659)
  t713 = extract<7:0>(v7659)
  t714 = extract<15:0>(v7659)
  t715 = extract<63:56>(v7435)
  t716 = extract<55:48>(v7435)
  t717 = extract<47:40>(v7435)
  t718 = extract<39:32>(v7435)
  t719 = extract<31:24>(v7435)
  t720 = extract<23:16>(v7435)
  t721 = extract<15:8>(v7435)
  t722 = extract<63:56>(v7545)
  t723 = extract<55:48>(v7545)
  t724 = extract<47:40>(v7545)
  t725 = extract<39:32>(v7545)
  t726 = extract<31:24>(v7545)
  t727 = extract<23:16>(v7545)
  t728 = extract<15:8>(v7545)
  t729 = extract<63:56>(v7630)
  t730 = extract<55:48>(v7630)
  t731 = extract<47:40>(v7630)
  t732 = extract<39:32>(v7630)
  t733 = extract<31:24>(v7630)
  t734 = extract<23:16>(v7630)
  t735 = extract<15:8>(v7630)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140196ef3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141373ad5: mov rbp, rsp
    rbp = v2770;

    // 0x141373adf: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141373aec: mov r9, rcx
    r9 = v2792;

    // 0x141373af9: mov rbx, rcx
    rbx = v2792;

    // 0x141373afc: mov r13, rcx
    r13 = v2792;

    // 0x141373b14: mov rcx, rdi
    rcx = v2838;

    // 0x141373b22: mov rdx, r10
    rdx = v2851;

    // 0x141373b29: add rdx, r8
    rdx = v2805;

    // 0x141373b36: mov r11, rdx
    r11 = v2864;

    // 0x141373b3c: add rdx, rcx
    rdx = v2844;

    // 0x141373b88: mov r9, rax
    r9 = v2891;

    // 0x141373b9c: mov rdi, r13
    rdi = v2811;

    // 0x141373c28: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x141373c3b: mov r9, qword ptr [r12 + 8]
    r9 = v2048;

    // 0x141373c50: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141373c60: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141373cbc: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141373cc5: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141373cd1: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141373cdd: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141373ce9: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141373cf5: mov r11, qword ptr [r12 + 0xf8]
    r11 = v2053;

    // 0x141373cfd: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141373d0c: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141373d18: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141373d27: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141373d36: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141373d63: mov rax, r8
    rax = v3625;

    // 0x141373d6a: imul r9, r11
    r9 = t1;

    // 0x141373d72: mov rdi, r9
    rdi = v3655;

    // 0x141373d75: shr rdi, 0x36
    rdi = t2;

    // 0x141373d79: add edi, eax
    rdi = t3;

    // 0x141373da3: mov rcx, r8
    rcx = v3625;

    // 0x141373dba: mov r12, r9
    r12 = v3655;

    // 0x141373dbd: shr r12, 0x1b
    r12 = t4;

    // 0x141373dc1: add r9d, r8d
    r9 = t5;

    // 0x141373dca: and r9d, eax
    r9 = t6;

    // 0x141373dd3: seta r13b
    r13 = t7;

    // 0x141373dd7: add r12d, r13d
    r12 = t8;

    // 0x141373dda: add ecx, r12d
    rcx = t8;

    // 0x141373ddd: mov r10d, ecx
    r10 = t8;

    // 0x141373de0: and r10d, eax
    r10 = t9;

    // 0x141373de8: seta al
    rax = t10;

    // 0x141373df5: sete r10b
    r10 = t11;

    // 0x141373df9: and r10d, r13d
    r10 = t12;

    // 0x141373dfc: or r10d, eax
    r10 = t13;

    // 0x141373dff: add r10d, edi
    r10 = t14;

    // 0x141373e02: shl rcx, 0x1b
    rcx = t15;

    // 0x141373e06: or r9, rcx
    r9 = t16;

    // 0x141373e09: mov r13d, r10d
    r13 = t14;

    // 0x141373e0c: shl r10, 0x36
    r10 = t17;

    // 0x141373e10: and r9, rsi
    r9 = t18;

    // 0x141373e13: or r9, r10
    r9 = t19;

    // 0x141373e16: shr r13d, 9
    r13 = t20;

    // 0x141373e1a: and r13d, 1
    r13 = t21;

    // 0x141373e1e: mov rsi, r11
    rsi = v3558;

    // 0x141373e21: shr rsi, 0x3f
    rsi = t22;

    // 0x141373e29: xor esi, r8d
    rsi = t23;

    // 0x141373e2f: xor r10b, r13b
    r10 = t24;

    // 0x141373e3c: mov rdx, r9
    rdx = v3926;

    // 0x141373e3f: xor rdx, rax
    rdx = t25;

    // 0x141373e42: imul rdx, rax
    rdx = t26;

    // 0x141373e46: mov rcx, rdx
    rcx = v3993;

    // 0x141373e49: shr rcx, 0x3c
    rcx = t27;

    // 0x141373e4d: mov r12, rdx
    r12 = v3993;

    // 0x141373e50: shr r12, 0x20
    r12 = t28;

    // 0x141373e54: shr r12, cl
    r12 = t29;

    // 0x141373e57: and r10b, sil
    r10 = t30;

    // 0x141373e5a: xor r10b, r13b
    r10 = t31;

    // 0x141373e5d: xor r12, rdx
    r12 = t32;

    // 0x141373e60: imul r12, rax
    r12 = t33;

    // 0x141373e6e: mov r13, r9
    r13 = v3926;

    // 0x141373e71: xor r13, rdx
    r13 = t34;

    // 0x141373e74: imul r13, rdx
    r13 = t35;

    // 0x141373e78: mov rcx, r13
    rcx = v4058;

    // 0x141373e7b: shr rcx, 0x3c
    rcx = t36;

    // 0x141373e7f: mov rax, r13
    rax = v4058;

    // 0x141373e82: shr rax, 0x20
    rax = t37;

    // 0x141373e86: shr rax, cl
    rax = t38;

    // 0x141373e89: xor rax, r13
    rax = t39;

    // 0x141373e8c: imul rax, rdx
    rax = t40;

    // 0x141373e90: xor rax, r12
    rax = t41;

    // 0x141373e9d: mov rdi, r9
    rdi = v3926;

    // 0x141373ea0: xor rdi, r11
    rdi = t42;

    // 0x141373ea3: imul rdi, r11
    rdi = t43;

    // 0x141373ea7: mov rcx, rdi
    rcx = v4116;

    // 0x141373eaa: shr rcx, 0x3c
    rcx = t44;

    // 0x141373eae: mov r13, rdi
    r13 = v4116;

    // 0x141373eb1: shr r13, 0x20
    r13 = t45;

    // 0x141373eb5: shr r13, cl
    r13 = t46;

    // 0x141373ec2: xor rdx, rax
    rdx = t47;

    // 0x141373ec5: xor r13, rdi
    r13 = t48;

    // 0x141373ec8: imul r13, r11
    r13 = t49;

    // 0x141373ecc: xor r13, r12
    r13 = t50;

    // 0x141373ed9: xor r9, rax
    r9 = t51;

    // 0x141373edc: imul r9, rax
    r9 = t52;

    // 0x141373ee0: mov rcx, r9
    rcx = v4181;

    // 0x141373ee3: shr rcx, 0x3c
    rcx = t53;

    // 0x141373ee7: mov rdi, r9
    rdi = v4181;

    // 0x141373eea: shr rdi, 0x20
    rdi = t54;

    // 0x141373eee: shr rdi, cl
    rdi = t55;

    // 0x141373efb: xor rcx, r13
    rcx = t56;

    // 0x141373efe: or rcx, rdx
    rcx = t57;

    // 0x141373f01: xor rdi, r9
    rdi = t58;

    // 0x141373f04: imul rdi, rax
    rdi = t59;

    // 0x141373f08: xor rdi, r12
    rdi = t60;

    // 0x141373f15: xor rax, rdi
    rax = t61;

    // 0x141373f18: or rax, rcx
    rax = t62;

    // 0x141373f1b: not r10b
    r10 = t63;

    // 0x141373f1e: setne al
    rax = t64;

    // 0x141373f21: and al, r10b
    rax = t65;

    // 0x141373f24: xor r8b, al
    r8 = t66;

    // 0x141373f27: and r8b, sil
    r8 = t67;

    // 0x141373f2a: xor r8b, al
    r8 = t68;

    // 0x141373f2d: movzx ecx, r8b
    rcx = t69;

    // 0x141373f35: mov rax, qword ptr [rbp - 8]
    rax = v3699;

    // 0x141373f3c: imul rax, rcx
    rax = t70;

    // 0x141373f47: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3519;

    // 0x141373f51: sub rbx, rax
    rbx = t71;

    // 0x141373f57: add r14, rax
    r14 = t72;

    // 0x141373f5a: mov r12, qword ptr [rbp - 0x28]
    r12 = v3453;

    // 0x141373f62: add r14, rbx
    r14 = v4357;

    // 0x141373f73: mov r9, qword ptr [rbp - 0x10]
    r9 = v3573;

    // 0x141373f77: mov edx, r9d
    rdx = t73;

    // 0x141373f7f: and edx, esi
    rdx = t74;

    // 0x141373f81: lea eax, [r8 + r9]
    rax = t75;

    // 0x141373f8c: and eax, esi
    rax = t76;

    // 0x141373f8e: mov r13, rax
    r13 = v4413;

    // 0x141373f98: lea edi, [r8 + r9]
    rdi = t77;

    // 0x141373f9c: add edi, 0x26
    rdi = t78;

    // 0x141373f9f: and edi, esi
    rdi = t79;

    // 0x141373fa1: mov rax, r9
    rax = v4383;

    // 0x141373fa4: mov r14, r9
    r14 = v4383;

    // 0x141373fa7: shr rax, 0x1b
    rax = t80;

    // 0x141373fab: mov ebx, eax
    rbx = t81;

    // 0x141373fad: and ebx, esi
    rbx = t82;

    // 0x141373faf: mov r10, r8
    r10 = v4381;

    // 0x141373fc3: lea edx, [r10 + rax]
    rdx = t83;

    // 0x141373fce: mov r11d, edx
    r11 = t83;

    // 0x141373fd1: and r11d, esi
    r11 = t84;

    // 0x141373fd7: adc eax, r10d
    rax = t85;

    // 0x141373fda: mov r13d, eax
    r13 = t85;

    // 0x141373fdd: shl rax, 0x1b
    rax = t86;

    // 0x141373fe1: or rdi, rax
    rdi = t87;

    // 0x141373fe8: mov rax, r14
    rax = v4455;

    // 0x141373feb: shr rax, 0x36
    rax = t88;

    // 0x141373fef: add eax, r8d
    rax = t89;

    // 0x141373ff2: mov r8, rax
    r8 = v4583;

    // 0x141373ff5: and r13d, esi
    r13 = t90;

    // 0x141374022: mov eax, r8d
    rax = t89;

    // 0x141374025: add eax, edx
    rax = t89;

    // 0x141374033: adc ax, r8w
    rax = t91;

    // 0x141374037: movzx eax, ax
    rax = t92;

    // 0x14137403a: shl rax, 0x36
    rax = t93;

    // 0x141374048: and rdi, rdx
    rdi = t94;

    // 0x14137404b: or rdi, rax
    rdi = t95;

    // 0x141374055: sub rsi, rdi
    rsi = t96;

    // 0x141374058: mov r10, qword ptr [rbp - 0x50]
    r10 = v4294;

    // 0x14137405c: imul rsi, r10
    rsi = t97;

    // 0x141374067: mov rax, r9
    rax = v4747;

    // 0x14137406a: sub rax, rdi
    rax = t98;

    // 0x14137406d: lea rdx, [rsi + rdi]
    rdx = t99;

    // 0x141374071: sub rax, rsi
    rax = t100;

    // 0x141374074: mov rbx, r12
    rbx = v4365;

    // 0x14137409d: mov r8, qword ptr [rbp - 8]
    r8 = v3699;

    // 0x1413740a5: imul rsi, r10
    rsi = t101;

    // 0x1413740a9: mov r12, r10
    r12 = v4741;

    // 0x1413740af: sub rdx, rsi
    rdx = t102;

    // 0x1413740b2: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3519;

    // 0x1413740b9: add rax, rsi
    rax = t103;

    // 0x1413740c0: add rax, rdx
    rax = v4843;

    // 0x1413740f6: imul rsi, r10
    rsi = t104;

    // 0x1413740fa: sub rdx, rsi
    rdx = t105;

    // 0x141374100: add rax, rsi
    rax = t106;

    // 0x141374107: add rax, rdx
    rax = v4927;

    // 0x14137411f: mov rcx, rdi
    rcx = v4833;

    // 0x141374122: mov r10, rdi
    r10 = v4833;

    // 0x141374149: mov rax, qword ptr [rbp - 0x88]
    rax = v3560;

    // 0x141374175: mov rax, qword ptr [rbp - 0x80]
    rax = v3493;

    // 0x14137419e: mov rax, qword ptr [rbp - 0x30]
    rax = v3558;

    // 0x1413741c7: mov rax, qword ptr [rbp - 0x40]
    rax = v3466;

    // 0x1413741f0: mov rax, qword ptr [rbp - 0x48]
    rax = v3506;

    // 0x141374219: mov rax, qword ptr [rbp - 0x90]
    rax = v3599;

    // 0x14137426a: mov rax, qword ptr [rbp - 0x98]
    rax = v3586;

    // 0x1413742c1: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3532;

    // 0x1413742c5: mov rdx, rsi
    rdx = v5394;

    // 0x1413742f3: mov rcx, r8
    rcx = v4807;

    // 0x141374306: imul rax, r12
    rax = t107;

    // 0x14137431e: sub rcx, rax
    rcx = t108;

    // 0x14137432b: add rdx, rcx
    rdx = t109;

    // 0x141374331: add rdi, rax
    rdi = t110;

    // 0x141374338: add rdi, rdx
    rdi = v5534;

    // 0x14137434f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3322;

    // 0x141374353: sub rcx, rax
    rcx = t111;

    // 0x141374360: add rdx, rcx
    rdx = t112;

    // 0x141374374: add rcx, rdx
    rcx = v5604;

    // 0x141374385: mov r10, qword ptr [rbp - 0x78]
    r10 = v3351;

    // 0x141374389: mov rax, r10
    rax = v5637;

    // 0x14137438c: xor rax, rsi
    rax = t113;

    // 0x14137438f: imul rax, rsi
    rax = t114;

    // 0x141374393: mov rcx, rax
    rcx = v5648;

    // 0x141374396: shr rcx, 0x3c
    rcx = t115;

    // 0x14137439a: mov rdx, rax
    rdx = v5648;

    // 0x14137439d: shr rdx, 0x20
    rdx = t116;

    // 0x1413743a1: shr rdx, cl
    rdx = t117;

    // 0x1413743a4: xor rdx, rax
    rdx = t118;

    // 0x1413743b1: mov r9, r10
    r9 = v5637;

    // 0x1413743b4: xor r9, r8
    r9 = t119;

    // 0x1413743b7: imul r9, r8
    r9 = t120;

    // 0x1413743bb: mov rcx, r9
    rcx = v5695;

    // 0x1413743be: shr rcx, 0x3c
    rcx = t121;

    // 0x1413743c2: mov rax, r9
    rax = v5695;

    // 0x1413743c5: shr rax, 0x20
    rax = t122;

    // 0x1413743c9: shr rax, cl
    rax = t123;

    // 0x1413743cc: imul rdx, rsi
    rdx = t124;

    // 0x1413743d0: xor rax, r9
    rax = t125;

    // 0x1413743d3: imul rax, r8
    rax = t126;

    // 0x1413743d7: xor rdx, rax
    rdx = t127;

    // 0x1413743e4: mov r8, r10
    r8 = v5637;

    // 0x1413743e7: xor r8, rsi
    r8 = t128;

    // 0x1413743ea: imul r8, rsi
    r8 = t129;

    // 0x1413743ee: mov rcx, r8
    rcx = v5757;

    // 0x1413743f1: shr rcx, 0x3c
    rcx = t130;

    // 0x1413743f5: mov r9, r8
    r9 = v5757;

    // 0x1413743f8: shr r9, 0x20
    r9 = t131;

    // 0x1413743fc: shr r9, cl
    r9 = t132;

    // 0x141374409: xor rcx, rdx
    rcx = t133;

    // 0x14137440c: xor r9, r8
    r9 = t134;

    // 0x14137440f: imul r9, rsi
    r9 = t135;

    // 0x141374413: xor r9, rax
    r9 = t136;

    // 0x141374420: xor rdx, r9
    rdx = t137;

    // 0x141374423: or rdx, rcx
    rdx = t138;

    // 0x141374430: mov r8, r10
    r8 = v5637;

    // 0x141374433: xor r8, rsi
    r8 = t139;

    // 0x141374436: imul r8, rsi
    r8 = t140;

    // 0x14137443a: mov rcx, r8
    rcx = v5840;

    // 0x14137443d: shr rcx, 0x3c
    rcx = t141;

    // 0x141374441: mov r9, r8
    r9 = v5840;

    // 0x141374444: shr r9, 0x20
    r9 = t142;

    // 0x141374448: shr r9, cl
    r9 = t143;

    // 0x14137444b: xor r9, r8
    r9 = t144;

    // 0x14137444e: imul r9, rsi
    r9 = t145;

    // 0x141374452: xor r9, rax
    r9 = t146;

    // 0x14137445f: xor rcx, r9
    rcx = t147;

    // 0x141374473: imul rsi, r12
    rsi = t148;

    // 0x14137448f: imul r11, r12
    r11 = t149;

    // 0x14137449d: add r9, r11
    r9 = t150;

    // 0x1413744ab: or rcx, rdx
    rcx = t151;

    // 0x1413744ae: sete r12b
    r12 = t152;

    // 0x1413744bc: mov r13, r10
    r13 = v5637;

    // 0x1413744bf: xor r13, r14
    r13 = t153;

    // 0x1413744c2: imul r13, r14
    r13 = t154;

    // 0x1413744c6: mov rcx, r13
    rcx = v5970;

    // 0x1413744c9: shr rcx, 0x3c
    rcx = t155;

    // 0x1413744cd: mov r15, r13
    r15 = v5970;

    // 0x1413744d0: shr r15, 0x20
    r15 = t156;

    // 0x1413744d4: shr r15, cl
    r15 = t157;

    // 0x1413744da: xor r15, r13
    r15 = t158;

    // 0x1413744dd: imul r15, r14
    r15 = t159;

    // 0x1413744e1: xor r15, rax
    r15 = t160;

    // 0x1413744e4: add r11, r15
    r11 = t161;

    // 0x1413744e7: sub r11, r9
    r11 = v6024;

    // 0x1413744f4: add rax, r11
    rax = t162;

    // 0x1413744f7: add rsi, qword ptr [rbp - 0xa8]
    rsi = t163;

    // 0x1413744fe: add rsi, r9
    rsi = v6050;

    // 0x14137450b: add rcx, rsi
    rcx = t164;

    // 0x141374512: add rcx, rax
    rcx = v6068;

    // 0x141374519: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3322;

    // 0x14137451d: mov rdx, rsi
    rdx = v6099;

    // 0x141374520: mov rax, qword ptr [rbp - 0x38]
    rax = v4865;

    // 0x141374524: sub rdx, rax
    rdx = v6101;

    // 0x141374527: mov rbx, r12
    rbx = v5999;

    // 0x14137452a: mov r9, r8
    r9 = v5937;

    // 0x141374531: or rbx, r8
    rbx = v5937;

    // 0x141374534: mov r8, qword ptr [rbp - 0x50]
    r8 = v4294;

    // 0x141374538: mov rcx, r8
    rcx = v6135;

    // 0x14137453b: or rcx, rbx
    rcx = v6137;

    // 0x141374545: imul rdx, rcx
    rdx = t165;

    // 0x141374549: add rdx, rax
    rdx = v6157;

    // 0x14137455a: imul rcx, r10
    rcx = t166;

    // 0x141374568: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3519;

    // 0x14137456f: add rcx, rax
    rcx = t167;

    // 0x141374572: add rax, r10
    rax = t168;

    // 0x14137457f: mov r11, qword ptr [rbp - 0x60]
    r11 = v3373;

    // 0x141374586: sub rcx, r14
    rcx = t169;

    // 0x141374589: imul rcx, r8
    rcx = t170;

    // 0x14137458d: sub rax, r14
    rax = t171;

    // 0x141374590: sub rax, rcx
    rax = t172;

    // 0x141374596: add r14, rcx
    r14 = t173;

    // 0x1413745a3: add rcx, r14
    rcx = t174;

    // 0x1413745aa: add rcx, rax
    rcx = v6271;

    // 0x1413745b1: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3612;

    // 0x1413745b8: mov rax, qword ptr [rbp - 0x80]
    rax = v3493;

    // 0x1413745bc: sub r10, rax
    r10 = t175;

    // 0x1413745c3: add r10, rax
    r10 = v6304;

    // 0x1413745d0: mov rcx, rdx
    rcx = v6188;

    // 0x1413745f5: add rcx, r14
    rcx = v6328;

    // 0x1413745f8: sub rax, r14
    rax = v6346;

    // 0x14137460c: add r14, rcx
    r14 = v6357;

    // 0x141374619: mov r9, qword ptr [rbp - 0x20]
    r9 = v3545;

    // 0x14137461d: imul r13, r9
    r13 = t176;

    // 0x141374621: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4949;

    // 0x141374628: sub r13, rcx
    r13 = v6399;

    // 0x14137462b: imul r13, r8
    r13 = t177;

    // 0x14137462f: sub r9, rcx
    r9 = v6397;

    // 0x141374632: sub r9, r13
    r9 = t178;

    // 0x141374639: add r9, r13
    r9 = v6413;

    // 0x14137463c: add r9, rcx
    r9 = v6437;

    // 0x141374649: mov rdi, rsi
    rdi = v6099;

    // 0x14137464c: mov rcx, rsi
    rcx = v6099;

    // 0x14137464f: and rcx, r13
    rcx = t179;

    // 0x141374652: lea rax, [rsi - 1]
    rax = t180;

    // 0x141374656: and rax, r13
    rax = t181;

    // 0x141374659: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2792;

    // 0x141374660: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4775;

    // 0x141374664: sub rdx, rsi
    rdx = v6475;

    // 0x14137466b: mov r13, rdi
    r13 = v6455;

    // 0x14137466e: shr r13, 0x28
    r13 = t182;

    // 0x141374675: adc r13d, -1
    r13 = t183;

    // 0x141374683: mov r8, qword ptr [rbp - 0x48]
    r8 = v5546;

    // 0x141374687: mov r11, qword ptr [rbp - 0x40]
    r11 = v5616;

    // 0x14137468f: shl r13, 0x28
    r13 = t184;

    // 0x141374693: or r13, rax
    r13 = t185;

    // 0x1413746a0: imul r8, r13
    r8 = t186;

    // 0x1413746a4: mov rax, rdx
    rax = v6487;

    // 0x1413746a7: add rax, rsi
    rax = v6477;

    // 0x1413746aa: sub r8, rax
    r8 = v6550;

    // 0x1413746ad: mov rdx, qword ptr [rbp - 8]
    rdx = v5937;

    // 0x1413746b5: sub r13, rax
    r13 = v6541;

    // 0x1413746b8: sub r13, r8
    r13 = v6578;

    // 0x1413746bb: add r8, rax
    r8 = v6556;

    // 0x1413746c2: add r8, r13
    r8 = v6602;

    // 0x1413746c5: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3560;

    // 0x1413746cc: sub rdi, rcx
    rdi = t187;

    // 0x1413746d3: add rdi, rcx
    rdi = v6614;

    // 0x1413746da: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4510;

    // 0x1413746e1: mov rax, rdi
    rax = v6647;

    // 0x1413746e4: shl rax, 0x1b
    rax = t188;

    // 0x1413746e8: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4413;

    // 0x1413746ef: or rcx, rax
    rcx = t189;

    // 0x1413746f2: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4667;

    // 0x1413746f9: shl rsi, 0x36
    rsi = t190;

    // 0x141374707: and rcx, rax
    rcx = t191;

    // 0x14137470a: or rcx, rsi
    rcx = t192;

    // 0x14137470d: mov rax, qword ptr [rbp - 0x10]
    rax = v3573;

    // 0x141374711: sub rax, rcx
    rax = t193;

    // 0x141374714: mov r11, qword ptr [rbp - 0xb8]
    r11 = v6139;

    // 0x14137471b: imul rax, r11
    rax = t194;

    // 0x14137471f: add rax, rcx
    rax = t195;

    // 0x141374726: mov r13d, dword ptr [rbp - 0x78]
    r13 = t196;

    // 0x141374734: imul rax, r13
    rax = t197;

    // 0x141374738: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3586;

    // 0x14137473f: sub rax, rcx
    rax = t198;

    // 0x141374746: sub r13, rcx
    r13 = t199;

    // 0x141374749: add rcx, rax
    rcx = v6736;

    // 0x14137474c: sub r13, rax
    r13 = v6750;

    // 0x141374753: add r13, rcx
    r13 = v6758;

    // 0x141374756: mov rax, qword ptr [rbp - 0x20]
    rax = v3545;

    // 0x14137475a: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3599;

    // 0x141374761: sub rax, rcx
    rax = t200;

    // 0x141374768: add rax, rcx
    rax = v6788;

    // 0x14137476f: mov rax, qword ptr [rbp - 0xf0]
    rax = v4399;

    // 0x141374776: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4775;

    // 0x14137477a: lea ecx, [rdx + rax]
    rcx = t75;

    // 0x141374782: and ecx, ebx
    rcx = t201;

    // 0x141374784: lea esi, [rdx + rax]
    rsi = t75;

    // 0x141374787: add esi, 0x28
    rsi = t202;

    // 0x14137478a: mov rax, rdx
    rax = v6823;

    // 0x14137478d: and esi, ebx
    rsi = t203;

    // 0x141374793: seta dl
    rdx = t204;

    // 0x141374796: mov rax, rdi
    rax = v6647;

    // 0x141374799: add edi, edx
    rdi = t205;

    // 0x14137479b: and edi, ebx
    rdi = t206;

    // 0x14137479f: adc eax, edx
    rax = t207;

    // 0x1413747a1: and ebx, eax
    rbx = t208;

    // 0x1413747a3: shl rax, 0x1b
    rax = t209;

    // 0x1413747a7: or rsi, rax
    rsi = t210;

    // 0x1413747ae: sete al
    rax = t211;

    // 0x1413747b1: and eax, edx
    rax = t212;

    // 0x1413747b5: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v2673;

    // 0x1413747bc: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6080;

    // 0x1413747c3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6161;

    // 0x1413747cb: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6283;

    // 0x1413747ec: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6628;

    // 0x1413747f7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6708;

    // 0x141374809: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6802;

    // 0x141374814: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4636;

    // 0x14137481b: adc cx, word ptr [rbp - 0xe0]
    rcx = t213;

    // 0x141374822: add ecx, eax
    rcx = t214;

    // 0x14137482e: and rsi, rax
    rsi = t215;

    // 0x141374831: shl rcx, 0x36
    rcx = t216;

    // 0x141374835: or rsi, rcx
    rsi = t217;

    // 0x141374838: mov rax, qword ptr [rbp - 0xa0]
    rax = v3612;

    // 0x14137483f: sub rax, rsi
    rax = t218;

    // 0x141374842: imul rax, r11
    rax = t219;

    // 0x141374846: add rax, rsi
    rax = t220;

    // 0x14137485a: mov rsi, qword ptr [rbp - 8]
    rsi = v5937;

    // 0x14137487a: add rdx, rcx
    rdx = v7189;

    // 0x141374887: add rcx, rax
    rcx = v7199;

    // 0x14137488e: add rcx, rdx
    rcx = v7201;

    // 0x1413748b0: add rcx, rax
    rcx = v7238;

    // 0x1413748b3: add rcx, r15
    rcx = t221;

    // 0x1413748c4: add rax, qword ptr [rbp - 0xa8]
    rax = v3287;

    // 0x1413748dc: add rdx, rcx
    rdx = v7272;

    // 0x1413748e6: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4294;

    // 0x1413748ea: mov rax, rdx
    rax = v7303;

    // 0x1413748f7: imul rdx, rcx
    rdx = t222;

    // 0x141374905: add rcx, rdx
    rcx = t223;

    // 0x141374916: imul rax, rsi
    rax = t224;

    // 0x14137491a: sub rdx, rcx
    rdx = v7309;

    // 0x14137491d: add rdx, rsi
    rdx = t225;

    // 0x141374924: add rax, qword ptr [rbp - 0x70]
    rax = t226;

    // 0x141374928: add rax, rcx
    rax = v7353;

    // 0x14137492b: add rax, rdx
    rax = v7361;

    // 0x14137492e: add rax, rbx
    rax = t227;

    // 0x14137493b: add rcx, rax
    rcx = t228;

    // 0x14137493e: mov r12, rdi
    r12 = v6965;

    // 0x141374948: pop rbp
    rbp = v2057;

    // 0x1403b8764: mov rsp, r12
    rsp = v7395;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6980;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6993;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6318;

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
    r9 = v6445;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6606;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7050;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7063;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6778;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7087;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7156;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140066e29: mov rsi, r8
    rsi = v7429;

    // 0x140066e31: lea rax, [rdx - 1]
    rax = t229;

    // 0x140066e39: lea rax, [rax + 1]
    rax = t230;

    // 0x140066e3f: add rcx, rcx
    rcx = t231;

    // 0x140066e42: or r9, rcx
    r9 = t232;

    // 0x140066e4f: mov r10, r9
    r10 = v7579;

    // 0x140066e52: imul r10, r8
    r10 = t233;

    // 0x140066e56: mov rbx, r10
    rbx = v7590;

    // 0x140066e59: shr rbx, 0x20
    rbx = t234;

    // 0x140066e5d: mov rcx, r10
    rcx = v7590;

    // 0x140066e60: shr rcx, 0x3c
    rcx = t235;

    // 0x140066e64: shr rbx, cl
    rbx = t236;

    // 0x140066e67: xor rbx, r10
    rbx = t237;

    // 0x140066e6a: imul rbx, r8
    rbx = t238;

    // 0x140066e6e: xor rbx, r9
    rbx = t239;

    // 0x140066e71: sub eax, edx
    rax = t240;

    // 0x140066e73: imul ecx, ebx, 0xffff99b8
    rcx = t241;

    // 0x140066e79: xor ecx, 0xffff9d81
    rcx = t242;

    // 0x140066e7f: add ecx, eax
    rcx = t243;

    // 0x140066ea5: imul rax, rbx
    rax = t244;

    // 0x140066eb3: xor r8, r9
    r8 = t245;

    // 0x140066eb6: xor r8, rax
    r8 = t246;

    // 0x14014ff78: mov rsi, r8
    rsi = v7699;

    // 0x14014ff7b: mov rax, rcx
    rax = v7715;

    // 0x14014ff88: mov r10, rsi
    r10 = v7790;

    // 0x14014ff8b: imul r10, r8
    r10 = t247;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7798;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t248;

    // 0x14014ff96: mov rcx, r10
    rcx = v7798;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t249;

    // 0x14014ff9d: shr rbx, cl
    rbx = t250;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7682;

    // 0x14014ffa3: xor rbx, r10
    rbx = t251;

    // 0x14014ffa6: imul rbx, r8
    rbx = t252;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t253;

    // 0x14014ffb1: or rax, r9
    rax = v7708;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t254;

    // 0x14014ffc9: neg rcx
    rcx = t255;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t256;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t257;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t258;

    // 0x14014fff8: imul rdx, rbx
    rdx = t259;

    // 0x140150003: sub r9, rdx
    r9 = t260;

    // 0x140150006: mov rdx, rax
    rdx = v7854;

    // 0x140150009: call r9
    rsp = 0x7fff001fef58;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t261;
    *(uint8_t*)0x7fff001fee4e = t262;
    *(uint8_t*)0x7fff001fee4d = t263;
    *(uint8_t*)0x7fff001fee4c = t264;
    *(uint8_t*)0x7fff001fee4b = t265;
    *(uint8_t*)0x7fff001fee4a = t266;
    *(uint8_t*)0x7fff001fee49 = t267;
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
    *(uint8_t*)0x7fff001fee77 = t268;
    *(uint8_t*)0x7fff001fee76 = t269;
    *(uint8_t*)0x7fff001fee75 = t270;
    *(uint8_t*)0x7fff001fee74 = t271;
    *(uint8_t*)0x7fff001fee73 = t272;
    *(uint8_t*)0x7fff001fee72 = t273;
    *(uint8_t*)0x7fff001fee71 = t274;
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
    *(uint8_t*)0x7fff001fee97 = t275;
    *(uint8_t*)0x7fff001fee96 = t276;
    *(uint8_t*)0x7fff001fee95 = t277;
    *(uint8_t*)0x7fff001fee94 = t278;
    *(uint8_t*)0x7fff001fee93 = t279;
    *(uint8_t*)0x7fff001fee92 = t280;
    *(uint8_t*)0x7fff001fee91 = t281;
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
    *(uint8_t*)0x7fff001feecf = t282;
    *(uint8_t*)0x7fff001feece = t283;
    *(uint8_t*)0x7fff001feecd = t284;
    *(uint8_t*)0x7fff001feecc = t285;
    *(uint8_t*)0x7fff001feecb = t286;
    *(uint8_t*)0x7fff001feeca = t287;
    *(uint8_t*)0x7fff001feec9 = t288;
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
    *(uint8_t*)0x7fff001fee27 = t289;
    *(uint8_t*)0x7fff001fee26 = t290;
    *(uint8_t*)0x7fff001fee25 = t291;
    *(uint8_t*)0x7fff001fee24 = t292;
    *(uint8_t*)0x7fff001fee23 = t293;
    *(uint8_t*)0x7fff001fee22 = t294;
    *(uint8_t*)0x7fff001fee21 = t295;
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
    *(uint8_t*)0x7fff001fef2f = t296;
    *(uint8_t*)0x7fff001fef2e = t297;
    *(uint8_t*)0x7fff001fef2d = t298;
    *(uint8_t*)0x7fff001fef2c = t299;
    *(uint8_t*)0x7fff001fef2b = t300;
    *(uint8_t*)0x7fff001fef2a = t301;
    *(uint8_t*)0x7fff001fef29 = t302;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t303;
    *(uint8_t*)0x7fff001fef3e = t304;
    *(uint8_t*)0x7fff001fef3d = t305;
    *(uint8_t*)0x7fff001fef3c = t306;
    *(uint8_t*)0x7fff001fef3b = t307;
    *(uint8_t*)0x7fff001fef3a = t308;
    *(uint8_t*)0x7fff001fef39 = t309;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t310;
    *(uint8_t*)0x7fff001fef46 = t311;
    *(uint8_t*)0x7fff001fef45 = t312;
    *(uint8_t*)0x7fff001fef44 = t313;
    *(uint8_t*)0x7fff001fef43 = t314;
    *(uint8_t*)0x7fff001fef42 = t315;
    *(uint8_t*)0x7fff001fef41 = t316;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t317;
    *(uint8_t*)0x7fff001fef66 = t318;
    *(uint8_t*)0x7fff001fef65 = t319;
    *(uint8_t*)0x7fff001fef64 = t320;
    *(uint8_t*)0x7fff001fef63 = t321;
    *(uint8_t*)0x7fff001fef62 = t322;
    *(uint8_t*)0x7fff001fef61 = t323;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t324;
    *(uint8_t*)0x7fff001fef96 = t325;
    *(uint8_t*)0x7fff001fef95 = t326;
    *(uint8_t*)0x7fff001fef94 = t327;
    *(uint8_t*)0x7fff001fef93 = t328;
    *(uint8_t*)0x7fff001fef92 = t329;
    *(uint8_t*)0x7fff001fef91 = t330;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t331;
    *(uint8_t*)0x7fff001fef9e = t332;
    *(uint8_t*)0x7fff001fef9d = t333;
    *(uint8_t*)0x7fff001fef9c = t334;
    *(uint8_t*)0x7fff001fef9b = t335;
    *(uint8_t*)0x7fff001fef9a = t336;
    *(uint8_t*)0x7fff001fef99 = t337;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t338;
    *(uint8_t*)0x7fff001fefb6 = t339;
    *(uint8_t*)0x7fff001fefb5 = t340;
    *(uint8_t*)0x7fff001fefb4 = t341;
    *(uint8_t*)0x7fff001fefb3 = t342;
    *(uint8_t*)0x7fff001fefb2 = t343;
    *(uint8_t*)0x7fff001fefb1 = t344;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403b27a3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140196f04: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140196f15: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141373ad4: push rbp
    *(uint8_t*)0x7fff001fee37 = t317;
    *(uint8_t*)0x7fff001fee36 = t318;
    *(uint8_t*)0x7fff001fee35 = t319;
    *(uint8_t*)0x7fff001fee34 = t320;
    *(uint8_t*)0x7fff001fee33 = t321;
    *(uint8_t*)0x7fff001fee32 = t322;
    *(uint8_t*)0x7fff001fee31 = t323;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141373aff: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x141373b69: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141373b72: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141373ba9: cmp r11, r8
    *(bytes<0>*)<sym> = v2876;

    // 0x141373baf: cmp rax, r11
    *(bytes<0>*)<sym> = v2891;

    // 0x141373c10: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141373c1a: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141373c2c: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x23;
    *(uint8_t*)0x7fff001fed8e = 0x85;
    *(uint8_t*)0x7fff001fed8d = 0xb6;
    *(uint8_t*)0x7fff001fed8c = 0x5a;
    *(uint8_t*)0x7fff001fed8b = 0x29;
    *(uint8_t*)0x7fff001fed8a = 0xc9;
    *(uint8_t*)0x7fff001fed89 = 0x90;
    *(uint64_t*)0x7fff001fed88 = v3287;

    // 0x141373c38: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141373c40: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t345;
    *(uint8_t*)0x7fff001fee1e = t346;
    *(uint8_t*)0x7fff001fee1d = t347;
    *(uint8_t*)0x7fff001fee1c = t348;
    *(uint8_t*)0x7fff001fee1b = t349;
    *(uint8_t*)0x7fff001fee1a = t350;
    *(uint8_t*)0x7fff001fee19 = t351;
    *(uint64_t*)0x7fff001fee18 = v3322;

    // 0x141373c4b: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141373c55: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t352;
    *(uint8_t*)0x7fff001fedbe = t353;
    *(uint8_t*)0x7fff001fedbd = t354;
    *(uint8_t*)0x7fff001fedbc = t355;
    *(uint8_t*)0x7fff001fedbb = t356;
    *(uint8_t*)0x7fff001fedba = t357;
    *(uint8_t*)0x7fff001fedb9 = t358;
    *(uint64_t*)0x7fff001fedb8 = v3351;

    // 0x141373c9b: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdd532c8a667d76a6;

    // 0x141373ca1: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3453;

    // 0x141373caa: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3466;

    // 0x141373cc1: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t359;
    *(uint8_t*)0x7fff001fedb6 = t360;
    *(uint8_t*)0x7fff001fedb5 = t361;
    *(uint8_t*)0x7fff001fedb4 = t362;
    *(uint8_t*)0x7fff001fedb3 = t363;
    *(uint8_t*)0x7fff001fedb2 = t364;
    *(uint8_t*)0x7fff001fedb1 = t365;
    *(uint64_t*)0x7fff001fedb0 = v3493;

    // 0x141373ccd: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t366;
    *(uint8_t*)0x7fff001fedee = t367;
    *(uint8_t*)0x7fff001feded = t368;
    *(uint8_t*)0x7fff001fedec = t369;
    *(uint8_t*)0x7fff001fedeb = t370;
    *(uint8_t*)0x7fff001fedea = t371;
    *(uint8_t*)0x7fff001fede9 = t372;
    *(uint64_t*)0x7fff001fede8 = v3506;

    // 0x141373cd9: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v3519;

    // 0x141373ce5: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v3532;

    // 0x141373cf1: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t373;
    *(uint8_t*)0x7fff001fee16 = t374;
    *(uint8_t*)0x7fff001fee15 = t375;
    *(uint8_t*)0x7fff001fee14 = t376;
    *(uint8_t*)0x7fff001fee13 = t377;
    *(uint8_t*)0x7fff001fee12 = t378;
    *(uint8_t*)0x7fff001fee11 = t379;
    *(uint64_t*)0x7fff001fee10 = v3545;

    // 0x141373d05: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t380;
    *(uint8_t*)0x7fff001fedae = t381;
    *(uint8_t*)0x7fff001fedad = t382;
    *(uint8_t*)0x7fff001fedac = t383;
    *(uint8_t*)0x7fff001fedab = t384;
    *(uint8_t*)0x7fff001fedaa = t385;
    *(uint8_t*)0x7fff001feda9 = t386;
    *(uint64_t*)0x7fff001feda8 = v3560;

    // 0x141373d14: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t387;
    *(uint8_t*)0x7fff001fee26 = t388;
    *(uint8_t*)0x7fff001fee25 = t389;
    *(uint8_t*)0x7fff001fee24 = t390;
    *(uint8_t*)0x7fff001fee23 = t391;
    *(uint8_t*)0x7fff001fee22 = t392;
    *(uint8_t*)0x7fff001fee21 = t393;
    *(uint64_t*)0x7fff001fee20 = v3573;

    // 0x141373d20: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t394;
    *(uint8_t*)0x7fff001fed9e = t395;
    *(uint8_t*)0x7fff001fed9d = t396;
    *(uint8_t*)0x7fff001fed9c = t397;
    *(uint8_t*)0x7fff001fed9b = t398;
    *(uint8_t*)0x7fff001fed9a = t399;
    *(uint8_t*)0x7fff001fed99 = t400;
    *(uint64_t*)0x7fff001fed98 = v3586;

    // 0x141373d2f: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t401;
    *(uint8_t*)0x7fff001feda6 = t402;
    *(uint8_t*)0x7fff001feda5 = t403;
    *(uint8_t*)0x7fff001feda4 = t404;
    *(uint8_t*)0x7fff001feda3 = t405;
    *(uint8_t*)0x7fff001feda2 = t406;
    *(uint8_t*)0x7fff001feda1 = t407;
    *(uint64_t*)0x7fff001feda0 = v3599;

    // 0x141373d3e: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t408;
    *(uint8_t*)0x7fff001fed96 = t409;
    *(uint8_t*)0x7fff001fed95 = t410;
    *(uint8_t*)0x7fff001fed94 = t411;
    *(uint8_t*)0x7fff001fed93 = t412;
    *(uint8_t*)0x7fff001fed92 = t413;
    *(uint8_t*)0x7fff001fed91 = t414;
    *(uint64_t*)0x7fff001fed90 = v3612;

    // 0x141373d6e: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t415;
    *(uint8_t*)0x7fff001fee06 = t416;
    *(uint8_t*)0x7fff001fee05 = t417;
    *(uint8_t*)0x7fff001fee04 = t418;
    *(uint8_t*)0x7fff001fee03 = t419;
    *(uint8_t*)0x7fff001fee02 = t420;
    *(uint8_t*)0x7fff001fee01 = t421;
    *(uint64_t*)0x7fff001fee00 = v3558;

    // 0x141373d79: add edi, eax
    *(bytes<0>*)<sym> = t422;

    // 0x141373d92: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3699;

    // 0x141373db3: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x141373dc1: add r9d, r8d
    *(bytes<0>*)<sym> = t423;

    // 0x141373dca: and r9d, eax
    *(bytes<0>*)<sym> = t424;

    // 0x141373dd0: cmp r10d, r9d
    *(bytes<0>*)<sym> = t425;

    // 0x141373dd7: add r12d, r13d
    *(bytes<0>*)<sym> = t426;

    // 0x141373de0: and r10d, eax
    *(bytes<0>*)<sym> = t427;

    // 0x141373de5: cmp edx, r10d
    *(bytes<0>*)<sym> = t428;

    // 0x141373dee: test r12d, 0x7ffffff
    *(bytes<0>*)<sym> = t427;

    // 0x141373df9: and r10d, r13d
    *(bytes<0>*)<sym> = t429;

    // 0x141373dfc: or r10d, eax
    *(bytes<0>*)<sym> = t430;

    // 0x141373dff: add r10d, edi
    *(bytes<0>*)<sym> = t431;

    // 0x141373e16: shr r13d, 9
    *(bytes<0>*)<sym> = t432;

    // 0x141373e1a: and r13d, 1
    *(bytes<0>*)<sym> = t433;

    // 0x141373e29: xor esi, r8d
    *(bytes<0>*)<sym> = t434;

    // 0x141373f2d: movzx ecx, r8b
    *(bytes<0>*)<sym> = t435;
    *(bytes<0>*)<sym> = t436;

    // 0x141373f31: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t437;
    *(uint8_t*)0x7fff001fede6 = t438;
    *(uint8_t*)0x7fff001fede5 = t439;
    *(uint8_t*)0x7fff001fede4 = t440;
    *(uint8_t*)0x7fff001fede3 = t441;
    *(uint8_t*)0x7fff001fede2 = t442;
    *(uint8_t*)0x7fff001fede1 = t443;
    *(uint64_t*)0x7fff001fede0 = v4294;

    // 0x141373f77: mov edx, r9d
    *(bytes<0>*)<sym> = t444;

    // 0x141373f7f: and edx, esi
    *(bytes<0>*)<sym> = t445;

    // 0x141373f81: lea eax, [r8 + r9]
    *(bytes<0>*)<sym> = t444;

    // 0x141373f85: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t446;
    *(uint8_t*)0x7fff001fed46 = t447;
    *(uint8_t*)0x7fff001fed45 = t448;
    *(uint8_t*)0x7fff001fed44 = t449;
    *(uint8_t*)0x7fff001fed43 = t450;
    *(uint8_t*)0x7fff001fed42 = t451;
    *(uint8_t*)0x7fff001fed41 = t452;
    *(uint64_t*)0x7fff001fed40 = v4399;

    // 0x141373f8c: and eax, esi
    *(bytes<0>*)<sym> = t453;

    // 0x141373f91: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t454;
    *(uint8_t*)0x7fff001fed5e = t455;
    *(uint8_t*)0x7fff001fed5d = t456;
    *(uint8_t*)0x7fff001fed5c = t457;
    *(uint8_t*)0x7fff001fed5b = t458;
    *(uint8_t*)0x7fff001fed5a = t459;
    *(uint8_t*)0x7fff001fed59 = t460;
    *(uint64_t*)0x7fff001fed58 = v4413;

    // 0x141373f98: lea edi, [r8 + r9]
    *(bytes<0>*)<sym> = t444;

    // 0x141373f9c: add edi, 0x26
    *(bytes<0>*)<sym> = t461;

    // 0x141373f9f: and edi, esi
    *(bytes<0>*)<sym> = t462;

    // 0x141373fab: mov ebx, eax
    *(bytes<0>*)<sym> = t463;

    // 0x141373fad: and ebx, esi
    *(bytes<0>*)<sym> = t464;

    // 0x141373fb9: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141373fc3: lea edx, [r10 + rax]
    *(bytes<0>*)<sym> = t463;

    // 0x141373fc7: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t465;
    *(uint8_t*)0x7fff001fed66 = t466;
    *(uint8_t*)0x7fff001fed65 = t467;
    *(uint8_t*)0x7fff001fed64 = t468;
    *(uint8_t*)0x7fff001fed63 = t469;
    *(uint8_t*)0x7fff001fed62 = t470;
    *(uint8_t*)0x7fff001fed61 = t471;
    *(uint64_t*)0x7fff001fed60 = v4510;

    // 0x141373fd1: and r11d, esi
    *(bytes<0>*)<sym> = t472;

    // 0x141373fd4: cmp edi, r13d
    *(bytes<0>*)<sym> = t473;

    // 0x141373fd7: adc eax, r10d
    *(bytes<0>*)<sym> = t474;

    // 0x141373fef: add eax, r8d
    *(bytes<0>*)<sym> = t475;

    // 0x141373ff5: and r13d, esi
    *(bytes<0>*)<sym> = t476;

    // 0x141373ffa: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141374000: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141374014: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4636;

    // 0x14137401b: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t477;
    *(uint8_t*)0x7fff001fed56 = t478;
    *(uint8_t*)0x7fff001fed55 = t479;
    *(uint8_t*)0x7fff001fed54 = t480;
    *(uint8_t*)0x7fff001fed53 = t481;
    *(uint8_t*)0x7fff001fed52 = t482;
    *(uint8_t*)0x7fff001fed51 = t483;
    *(uint64_t*)0x7fff001fed50 = v4591;

    // 0x141374027: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t484;
    *(uint8_t*)0x7fff001fed6e = t485;
    *(uint8_t*)0x7fff001fed6d = t486;
    *(uint8_t*)0x7fff001fed6c = t487;
    *(uint8_t*)0x7fff001fed6b = t481;
    *(uint8_t*)0x7fff001fed6a = t482;
    *(uint8_t*)0x7fff001fed69 = t483;
    *(uint64_t*)0x7fff001fed68 = v4667;

    // 0x14137402e: cmp r13d, r11d
    *(bytes<0>*)<sym> = t488;

    // 0x141374037: movzx eax, ax
    *(bytes<0>*)<sym> = t489;
    *(bytes<0>*)<sym> = t490;

    // 0x14137407f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4775;

    // 0x1413740d1: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4865;

    // 0x141374118: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4949;

    // 0x141374150: mov qword ptr [rdx + r9], rax
    *(uint8_t*)0x7fff001fed87 = t491;
    *(uint8_t*)0x7fff001fed86 = t492;
    *(uint8_t*)0x7fff001fed85 = t493;
    *(uint8_t*)0x7fff001fed84 = t494;
    *(uint8_t*)0x7fff001fed83 = t495;
    *(uint8_t*)0x7fff001fed82 = t496;
    *(uint8_t*)0x7fff001fed81 = t497;
    *(uint64_t*)0x7fff001fed80 = v5005;

    // 0x141374179: mov qword ptr [rdx + r9], rax
    *(uint8_t*)0x7fff001fed87 = t498;
    *(uint8_t*)0x7fff001fed86 = t499;
    *(uint8_t*)0x7fff001fed85 = t500;
    *(uint8_t*)0x7fff001fed84 = t501;
    *(uint8_t*)0x7fff001fed83 = t502;
    *(uint8_t*)0x7fff001fed82 = t503;
    *(uint8_t*)0x7fff001fed81 = t504;
    *(uint64_t*)0x7fff001fed80 = v5049;

    // 0x1413741a2: mov qword ptr [rdx + r9], rax
    *(uint8_t*)0x7fff001fed87 = t505;
    *(uint8_t*)0x7fff001fed86 = t506;
    *(uint8_t*)0x7fff001fed85 = t507;
    *(uint8_t*)0x7fff001fed84 = t508;
    *(uint8_t*)0x7fff001fed83 = t509;
    *(uint8_t*)0x7fff001fed82 = t510;
    *(uint8_t*)0x7fff001fed81 = t511;
    *(uint64_t*)0x7fff001fed80 = v5093;

    // 0x1413741cb: mov qword ptr [rdx + r9], rax
    *(uint64_t*)0x7fff001fed80 = v5137;

    // 0x1413741f4: mov qword ptr [rdx + r9], rax
    *(uint8_t*)0x7fff001fed87 = t512;
    *(uint8_t*)0x7fff001fed86 = t513;
    *(uint8_t*)0x7fff001fed85 = t514;
    *(uint8_t*)0x7fff001fed84 = t515;
    *(uint8_t*)0x7fff001fed83 = t516;
    *(uint8_t*)0x7fff001fed82 = t517;
    *(uint8_t*)0x7fff001fed81 = t518;
    *(uint64_t*)0x7fff001fed80 = v5181;

    // 0x141374220: mov qword ptr [rdx + r9], rax
    *(uint8_t*)0x7fff001fed87 = t519;
    *(uint8_t*)0x7fff001fed86 = t520;
    *(uint8_t*)0x7fff001fed85 = t521;
    *(uint8_t*)0x7fff001fed84 = t522;
    *(uint8_t*)0x7fff001fed83 = t523;
    *(uint8_t*)0x7fff001fed82 = t524;
    *(uint8_t*)0x7fff001fed81 = t525;
    *(uint64_t*)0x7fff001fed80 = v5225;

    // 0x141374245: mov qword ptr [rdx + r9], r14
    *(uint8_t*)0x7fff001fed87 = t526;
    *(uint8_t*)0x7fff001fed86 = t527;
    *(uint8_t*)0x7fff001fed85 = t528;
    *(uint8_t*)0x7fff001fed84 = t529;
    *(uint8_t*)0x7fff001fed83 = t530;
    *(uint8_t*)0x7fff001fed82 = t531;
    *(uint8_t*)0x7fff001fed81 = t532;
    *(uint64_t*)0x7fff001fed80 = v4455;

    // 0x141374271: mov qword ptr [rdx + r9], rax
    *(uint8_t*)0x7fff001fed87 = t533;
    *(uint8_t*)0x7fff001fed86 = t534;
    *(uint8_t*)0x7fff001fed85 = t535;
    *(uint8_t*)0x7fff001fed84 = t536;
    *(uint8_t*)0x7fff001fed83 = t537;
    *(uint8_t*)0x7fff001fed82 = t538;
    *(uint8_t*)0x7fff001fed81 = t539;
    *(uint64_t*)0x7fff001fed80 = v5311;

    // 0x1413742b0: mov qword ptr [rcx + r9], rsi
    *(uint64_t*)0x7fff001fed80 = v5354;

    // 0x1413742e2: mov qword ptr [rcx + r9], rax
    *(uint8_t*)0x7fff001fed87 = 0xdb;
    *(uint8_t*)0x7fff001fed86 = 0x8e;
    *(uint8_t*)0x7fff001fed85 = 0xb3;
    *(uint8_t*)0x7fff001fed84 = 0xe;
    *(uint8_t*)0x7fff001fed83 = 0xe1;
    *(uint8_t*)0x7fff001fed82 = 0xa3;
    *(uint8_t*)0x7fff001fed81 = 0x5;
    *(uint64_t*)0x7fff001fed80 = v5428;

    // 0x141374317: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x43;
    *(uint8_t*)0x7fff001fedd6 = 0xfe;
    *(uint8_t*)0x7fff001fedd5 = 0xff;
    *(uint8_t*)0x7fff001fedd4 = 0x83;
    *(uint8_t*)0x7fff001fedd3 = 0xbd;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0x7;
    *(uint64_t*)0x7fff001fedd0 = v3373;

    // 0x14137433b: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t540;
    *(uint8_t*)0x7fff001fedee = t541;
    *(uint8_t*)0x7fff001feded = t542;
    *(uint8_t*)0x7fff001fedec = t543;
    *(uint8_t*)0x7fff001fedeb = t544;
    *(uint8_t*)0x7fff001fedea = t545;
    *(uint8_t*)0x7fff001fede9 = t546;
    *(uint64_t*)0x7fff001fede8 = v5546;

    // 0x141374377: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x6;
    *(uint8_t*)0x7fff001fedf1 = 0x6e;
    *(uint64_t*)0x7fff001fedf0 = v5616;

    // 0x141374515: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t547;
    *(uint8_t*)0x7fff001fee06 = t548;
    *(uint8_t*)0x7fff001fee05 = t549;
    *(uint8_t*)0x7fff001fee04 = t550;
    *(uint8_t*)0x7fff001fee03 = t551;
    *(uint8_t*)0x7fff001fee02 = t552;
    *(uint8_t*)0x7fff001fee01 = t553;
    *(uint64_t*)0x7fff001fee00 = v6080;

    // 0x14137452d: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5937;

    // 0x14137453e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t554;
    *(uint8_t*)0x7fff001fed7e = t555;
    *(uint8_t*)0x7fff001fed7d = t556;
    *(uint8_t*)0x7fff001fed7c = t557;
    *(uint8_t*)0x7fff001fed7b = t441;
    *(uint8_t*)0x7fff001fed7a = t442;
    *(uint8_t*)0x7fff001fed79 = t443;
    *(uint64_t*)0x7fff001fed78 = v6139;

    // 0x14137454c: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t558;
    *(uint8_t*)0x7fff001fedfe = t559;
    *(uint8_t*)0x7fff001fedfd = t560;
    *(uint8_t*)0x7fff001fedfc = t561;
    *(uint8_t*)0x7fff001fedfb = t562;
    *(uint8_t*)0x7fff001fedfa = t563;
    *(uint8_t*)0x7fff001fedf9 = t564;
    *(uint64_t*)0x7fff001fedf8 = v6161;

    // 0x1413745ad: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t565;
    *(uint8_t*)0x7fff001fee0e = t566;
    *(uint8_t*)0x7fff001fee0d = t567;
    *(uint8_t*)0x7fff001fee0c = t568;
    *(uint8_t*)0x7fff001fee0b = t569;
    *(uint8_t*)0x7fff001fee0a = t570;
    *(uint8_t*)0x7fff001fee09 = t571;
    *(uint64_t*)0x7fff001fee08 = v6283;

    // 0x141374672: cmp rax, rcx
    *(bytes<0>*)<sym> = t572;

    // 0x141374675: adc r13d, -1
    *(bytes<0>*)<sym> = t573;

    // 0x14137468b: mov qword ptr [rcx + r8], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x6;
    *(uint8_t*)0x7fff001ff009 = 0x6e;
    *(uint64_t*)0x7fff001ff008 = v6521;

    // 0x1413746d6: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t574;
    *(uint8_t*)0x7fff001fee1e = t575;
    *(uint8_t*)0x7fff001fee1d = t576;
    *(uint8_t*)0x7fff001fee1c = t577;
    *(uint8_t*)0x7fff001fee1b = t578;
    *(uint8_t*)0x7fff001fee1a = t579;
    *(uint8_t*)0x7fff001fee19 = t580;
    *(uint64_t*)0x7fff001fee18 = v6628;

    // 0x141374722: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t581;
    *(uint8_t*)0x7fff001fee26 = t582;
    *(uint8_t*)0x7fff001fee25 = t583;
    *(uint8_t*)0x7fff001fee24 = t584;
    *(uint8_t*)0x7fff001fee23 = t585;
    *(uint8_t*)0x7fff001fee22 = t586;
    *(uint8_t*)0x7fff001fee21 = t587;
    *(uint64_t*)0x7fff001fee20 = v6708;

    // 0x141374726: mov r13d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t588;

    // 0x14137476b: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t589;
    *(uint8_t*)0x7fff001fee16 = t590;
    *(uint8_t*)0x7fff001fee15 = t591;
    *(uint8_t*)0x7fff001fee14 = t592;
    *(uint8_t*)0x7fff001fee13 = t593;
    *(uint8_t*)0x7fff001fee12 = t594;
    *(uint8_t*)0x7fff001fee11 = t595;
    *(uint64_t*)0x7fff001fee10 = v6802;

    // 0x141374782: and ecx, ebx
    *(bytes<0>*)<sym> = t453;

    // 0x141374787: add esi, 0x28
    *(bytes<0>*)<sym> = t596;

    // 0x14137478d: and esi, ebx
    *(bytes<0>*)<sym> = t597;

    // 0x141374791: cmp eax, ecx
    *(bytes<0>*)<sym> = t598;

    // 0x141374799: add edi, edx
    *(bytes<0>*)<sym> = t599;

    // 0x14137479b: and edi, ebx
    *(bytes<0>*)<sym> = t600;

    // 0x14137479d: cmp esi, ecx
    *(bytes<0>*)<sym> = t601;

    // 0x14137479f: adc eax, edx
    *(bytes<0>*)<sym> = t602;

    // 0x1413747a1: and ebx, eax
    *(bytes<0>*)<sym> = t603;

    // 0x1413747ac: test edi, edi
    *(bytes<0>*)<sym> = v6886;

    // 0x1413747b1: and eax, edx
    *(bytes<0>*)<sym> = t604;

    // 0x1413747b3: cmp ebx, edi
    *(bytes<0>*)<sym> = t605;

    // 0x1413747c0: mov qword ptr [rdi], rbx
    *(uint8_t*)0x7fff001fee47 = t606;
    *(uint8_t*)0x7fff001fee46 = t607;
    *(uint8_t*)0x7fff001fee45 = t608;
    *(uint8_t*)0x7fff001fee44 = t609;
    *(uint8_t*)0x7fff001fee43 = t610;
    *(uint8_t*)0x7fff001fee42 = t611;
    *(uint8_t*)0x7fff001fee41 = t612;
    *(uint64_t*)0x7fff001fee40 = v6967;

    // 0x1413747c7: mov qword ptr [rdi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t613;
    *(uint8_t*)0x7fff001fee4e = t614;
    *(uint8_t*)0x7fff001fee4d = t615;
    *(uint8_t*)0x7fff001fee4c = t616;
    *(uint8_t*)0x7fff001fee4b = t617;
    *(uint8_t*)0x7fff001fee4a = t618;
    *(uint8_t*)0x7fff001fee49 = t619;
    *(uint64_t*)0x7fff001fee48 = v6980;

    // 0x1413747cf: mov qword ptr [rdi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t620;
    *(uint8_t*)0x7fff001fee76 = t621;
    *(uint8_t*)0x7fff001fee75 = t622;
    *(uint8_t*)0x7fff001fee74 = t623;
    *(uint8_t*)0x7fff001fee73 = t624;
    *(uint8_t*)0x7fff001fee72 = t625;
    *(uint8_t*)0x7fff001fee71 = t626;
    *(uint64_t*)0x7fff001fee70 = v6993;

    // 0x1413747d3: mov qword ptr [rdi + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t627;
    *(uint8_t*)0x7fff001fee96 = t628;
    *(uint8_t*)0x7fff001fee95 = t629;
    *(uint8_t*)0x7fff001fee94 = t630;
    *(uint8_t*)0x7fff001fee93 = t631;
    *(uint8_t*)0x7fff001fee92 = t632;
    *(uint8_t*)0x7fff001fee91 = t633;
    *(uint64_t*)0x7fff001fee90 = v6318;

    // 0x1413747d7: mov qword ptr [rdi + 0xa8], r14
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6387;

    // 0x1413747de: mov qword ptr [rdi + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t634;
    *(uint8_t*)0x7fff001fef2e = t635;
    *(uint8_t*)0x7fff001fef2d = t636;
    *(uint8_t*)0x7fff001fef2c = t637;
    *(uint8_t*)0x7fff001fef2b = t638;
    *(uint8_t*)0x7fff001fef2a = t639;
    *(uint8_t*)0x7fff001fef29 = t640;
    *(uint64_t*)0x7fff001fef28 = v6445;

    // 0x1413747e5: mov qword ptr [rdi + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6606;

    // 0x1413747f0: mov qword ptr [rdi + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t641;
    *(uint8_t*)0x7fff001fef46 = t642;
    *(uint8_t*)0x7fff001fef45 = t643;
    *(uint8_t*)0x7fff001fef44 = t644;
    *(uint8_t*)0x7fff001fef43 = t645;
    *(uint8_t*)0x7fff001fef42 = t646;
    *(uint8_t*)0x7fff001fef41 = t647;
    *(uint64_t*)0x7fff001fef40 = v7050;

    // 0x1413747fb: mov qword ptr [rdi + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t648;
    *(uint8_t*)0x7fff001fef66 = t649;
    *(uint8_t*)0x7fff001fef65 = t650;
    *(uint8_t*)0x7fff001fef64 = t651;
    *(uint8_t*)0x7fff001fef63 = t652;
    *(uint8_t*)0x7fff001fef62 = t653;
    *(uint8_t*)0x7fff001fef61 = t654;
    *(uint64_t*)0x7fff001fef60 = v7063;

    // 0x141374802: mov qword ptr [rdi + 0x150], r13
    *(uint8_t*)0x7fff001fef97 = t655;
    *(uint8_t*)0x7fff001fef96 = t656;
    *(uint8_t*)0x7fff001fef95 = t657;
    *(uint8_t*)0x7fff001fef94 = t658;
    *(uint8_t*)0x7fff001fef93 = t659;
    *(uint8_t*)0x7fff001fef92 = t660;
    *(uint8_t*)0x7fff001fef91 = t661;
    *(uint64_t*)0x7fff001fef90 = v6778;

    // 0x14137480d: mov qword ptr [rdi + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t662;
    *(uint8_t*)0x7fff001fef9e = t663;
    *(uint8_t*)0x7fff001fef9d = t664;
    *(uint8_t*)0x7fff001fef9c = t665;
    *(uint8_t*)0x7fff001fef9b = t666;
    *(uint8_t*)0x7fff001fef9a = t667;
    *(uint8_t*)0x7fff001fef99 = t668;
    *(uint64_t*)0x7fff001fef98 = v7087;

    // 0x141374822: add ecx, eax
    *(bytes<0>*)<sym> = t669;

    // 0x141374849: mov qword ptr [rdi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t670;
    *(uint8_t*)0x7fff001fefb6 = t671;
    *(uint8_t*)0x7fff001fefb5 = t672;
    *(uint8_t*)0x7fff001fefb4 = t673;
    *(uint8_t*)0x7fff001fefb3 = t674;
    *(uint8_t*)0x7fff001fefb2 = t675;
    *(uint8_t*)0x7fff001fefb1 = t676;
    *(uint64_t*)0x7fff001fefb0 = v7156;

    // 0x141374891: mov qword ptr [rdi + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7213;

    // 0x1413748df: mov qword ptr [rdi + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7284;

    // 0x1403b8767: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x87;
    *(uint64_t*)0x7fff001fee38 = 0x1403b876c;

    // 0x1403b8774: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x87;
    *(uint64_t*)0x7fff001feff8 = 0x1403b8778;

    // 0x140066e22: push rsi
    *(uint8_t*)0x7fff001feff7 = t677;
    *(uint8_t*)0x7fff001feff6 = t678;
    *(uint8_t*)0x7fff001feff5 = t679;
    *(uint8_t*)0x7fff001feff4 = t680;
    *(uint8_t*)0x7fff001feff3 = t681;
    *(uint8_t*)0x7fff001feff2 = t682;
    *(uint8_t*)0x7fff001feff1 = t683;
    *(uint64_t*)0x7fff001feff0 = v7443;

    // 0x140066e23: push rdi
    *(uint8_t*)0x7fff001fefef = t684;
    *(uint8_t*)0x7fff001fefee = t685;
    *(uint8_t*)0x7fff001fefed = t686;
    *(uint8_t*)0x7fff001fefec = t687;
    *(uint8_t*)0x7fff001fefeb = t688;
    *(uint8_t*)0x7fff001fefea = t689;
    *(uint8_t*)0x7fff001fefe9 = t690;
    *(uint64_t*)0x7fff001fefe8 = v7475;

    // 0x140066e24: push rbx
    *(uint8_t*)0x7fff001fefe7 = t691;
    *(uint8_t*)0x7fff001fefe6 = t692;
    *(uint8_t*)0x7fff001fefe5 = t693;
    *(uint8_t*)0x7fff001fefe4 = t694;
    *(uint8_t*)0x7fff001fefe3 = t695;
    *(uint8_t*)0x7fff001fefe2 = t696;
    *(uint8_t*)0x7fff001fefe1 = t697;
    *(uint64_t*)0x7fff001fefe0 = v7473;

    // 0x140066e2c: mov qword ptr [rsp + 0x28], rdx
    *(uint8_t*)0x7fff001fefdf = t698;
    *(uint8_t*)0x7fff001fefde = t699;
    *(uint8_t*)0x7fff001fefdd = t700;
    *(uint8_t*)0x7fff001fefdc = t701;
    *(uint8_t*)0x7fff001fefdb = t702;
    *(uint8_t*)0x7fff001fefda = t703;
    *(uint8_t*)0x7fff001fefd9 = t704;
    *(uint64_t*)0x7fff001fefd8 = v7479;

    // 0x140066e35: cmp byte ptr [rax + 1], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140066e71: sub eax, edx
    *(bytes<0>*)<sym> = t705;

    // 0x140066e73: imul ecx, ebx, 0xffff99b8
    *(bytes<0>*)<sym> = t706;

    // 0x140066e79: xor ecx, 0xffff9d81
    *(bytes<0>*)<sym> = t707;

    // 0x140066e7f: add ecx, eax
    *(bytes<0>*)<sym> = t708;

    // 0x140066e86: mov word ptr [rdi], ax
    *(uint8_t*)0x7fff001fefd1 = t709;
    *(uint8_t*)0x7fff001fefd0 = t710;
    *(uint16_t*)0x7fff001fefd0 = t711;

    // 0x140066e89: mov word ptr [rdi + 2], cx
    *(uint8_t*)0x7fff001fefd3 = t712;
    *(uint8_t*)0x7fff001fefd2 = t713;
    *(uint16_t*)0x7fff001fefd2 = t714;

    // 0x140066eca: call 0x14014ff6f
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x6;
    *(uint8_t*)0x7fff001fefa9 = 0x6e;
    *(uint64_t*)0x7fff001fefa8 = 0x140066ecf;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fefa7 = t715;
    *(uint8_t*)0x7fff001fefa6 = t716;
    *(uint8_t*)0x7fff001fefa5 = t717;
    *(uint8_t*)0x7fff001fefa4 = t718;
    *(uint8_t*)0x7fff001fefa3 = t719;
    *(uint8_t*)0x7fff001fefa2 = t720;
    *(uint8_t*)0x7fff001fefa1 = t721;
    *(uint64_t*)0x7fff001fefa0 = v7435;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef9f = t722;
    *(uint8_t*)0x7fff001fef9e = t723;
    *(uint8_t*)0x7fff001fef9d = t724;
    *(uint8_t*)0x7fff001fef9c = t725;
    *(uint8_t*)0x7fff001fef9b = t726;
    *(uint8_t*)0x7fff001fef9a = t727;
    *(uint8_t*)0x7fff001fef99 = t728;
    *(uint64_t*)0x7fff001fef98 = v7545;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x7f;
    *(uint8_t*)0x7fff001fef94 = 0xff;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x1f;
    *(uint8_t*)0x7fff001fef91 = 0xef;
    *(uint64_t*)0x7fff001fef90 = v7668;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef8f = t729;
    *(uint8_t*)0x7fff001fef8e = t730;
    *(uint8_t*)0x7fff001fef8d = t731;
    *(uint8_t*)0x7fff001fef8c = t732;
    *(uint8_t*)0x7fff001fef8b = t733;
    *(uint8_t*)0x7fff001fef8a = t734;
    *(uint8_t*)0x7fff001fef89 = t735;
    *(uint64_t*)0x7fff001fef88 = v7630;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x15;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = 0x14015000c;

    // 0x3fe385e26df28a8c: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
