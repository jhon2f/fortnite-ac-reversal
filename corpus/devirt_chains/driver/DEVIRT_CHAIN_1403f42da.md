# Devirtualized pseudocode — chain driver_1403f42da

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f42da` |
| seed | `0xda0a95f0a67e8a45` |
| insns_emulated | `3731` |
| expected_insns | `1138` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13c6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1007 |
| raw mem_writes | 6671 |
| stmts after lifting | 2698 |
| constant-only writes before fold | 1395 |
| constant-only writes after fold  | 1395 |
| byte-stores coalesced | 242 |
| stmts killed by DCE | 936 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001fefe8
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa0
   rip = 0x13c8
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2848)
    t2 = zext<?>(v2851)
    t3 = zext<?>(v2859)
    t4 = zext<?>(v2862)
    t5 = (v2870 >> 0x1d)
    t6 = zext<?>(v2890)
    t7 = zext<?>(v2893)
    t8 = zext<?>(v2909)
    t9 = zext<?>(v2918)
   t10 = (v2910 << 0x1d)
   t11 = (v2863 | v2926)
   t12 = (v2940 >> 0x3a)
   t13 = concat(extract<63:8>(v2942), (extract<7:0>(v2942) + zext<?>(v2951)))
   t14 = zext<?>(v2966)
   t15 = (v2967 << 0x3a)
   t16 = (v2976 & v2933)
   t17 = (v2978 | v2969)
   t18 = (v3003 - v2985)
   t19 = (v2985 - v2992)
   t20 = (v3688 ^ v3686)
   t21 = (v3690 * v3686)
   t22 = (v3701 >> 0x3c)
   t23 = (v3710 >> 0x20)
   t24 = (v3712 >> (zext<64>(extract<7:0>(v3703)) & 0x3f))
   t25 = (v3728 ^ v3726)
   t26 = (v3730 * v3726)
   t27 = (v3741 >> 0x3c)
   t28 = (v3750 >> 0x20)
   t29 = (v3752 >> (zext<64>(extract<7:0>(v3743)) & 0x3f))
   t30 = (v3719 ^ v3697)
   t31 = (v3766 * v3686)
   t32 = (v3759 ^ v3737)
   t33 = (v3777 * v3726)
   t34 = (v3784 ^ v3773)
   t35 = (v3795 ^ v3788)
   t36 = (v3806 ^ v3804)
   t37 = (v3808 * v3804)
   t38 = (v3819 >> 0x3c)
   t39 = (v3828 >> 0x20)
   t40 = (v3830 >> (zext<64>(extract<7:0>(v3821)) & 0x3f))
   t41 = (v3837 ^ v3815)
   t42 = (v3844 * v3804)
   t43 = (v3851 ^ v3773)
   t44 = (v3862 ^ v3855)
   t45 = (v3873 ^ v3871)
   t46 = (v3886 * v3871)
   t47 = (v3897 >> 0x3c)
   t48 = (v3906 >> 0x20)
   t49 = (v3908 >> (zext<64>(extract<7:0>(v3899)) & 0x3f))
   t50 = (v3864 | v3797)
   t51 = (v3915 ^ v3893)
   t52 = (v3929 * v3871)
   t53 = (v3936 ^ v3773)
   t54 = (v3947 ^ v3940)
   t55 = (v3949 | v3922)
   t56 = concat(0x0, ((v4004 == 1) ? 0x1 : 0x0))
   t57 = (v4012 ^ v4010)
   t58 = (v4014 * v4010)
   t59 = (v4025 >> 0x3c)
   t60 = (v4034 >> 0x20)
   t61 = (v4036 >> (zext<64>(extract<7:0>(v4027)) & 0x3f))
   t62 = zext<?>(v4052)
   t63 = (v4043 ^ v4021)
   t64 = (v4071 * v4010)
   t65 = (v4078 ^ v3773)
   t66 = (v4108 - v4100)
   t67 = (v4118 + v4110)
   t68 = (v4120 * v4053)
   t69 = concat(extract<63:8>(v3552), 0x0)
   t70 = (v4128 + v4100)
   t71 = (v4352 - v4144)
   t72 = (v4567 - v4144)
   t73 = (v4589 ^ v4585)
   t74 = (v4591 * v4585)
   t75 = (v4602 >> 0x3c)
   t76 = (v4611 >> 0x20)
   t77 = (v4613 >> (zext<64>(extract<7:0>(v4604)) & 0x3f))
   t78 = (v4627 + v4577)
   t79 = (v4620 ^ v4598)
   t80 = (v4637 * v4585)
   t81 = (v4650 ^ v4648)
   t82 = (v4652 * v4648)
   t83 = (v4663 >> 0x3c)
   t84 = (v4672 >> 0x20)
   t85 = (v4674 >> (zext<64>(extract<7:0>(v4665)) & 0x3f))
   t86 = (v4681 ^ v4659)
   t87 = (v4688 * v4648)
   t88 = (v4644 ^ v4695)
   t89 = (v4708 ^ v4706)
   t90 = (v4710 * v4706)
   t91 = (v4721 >> 0x3c)
   t92 = (v4730 >> 0x20)
   t93 = (v4732 >> (zext<64>(extract<7:0>(v4723)) & 0x3f))
   t94 = (v4746 ^ v4699)
   t95 = (v4739 ^ v4717)
   t96 = (v4755 * v4706)
   t97 = (v4762 ^ v4695)
   t98 = (v4773 ^ v4766)
   t99 = (v4775 | v4748)
  t100 = (v4587 ^ v4789)
  t101 = (v4791 * v4789)
  t102 = (v4802 >> 0x3c)
  t103 = (v4811 >> 0x20)
  t104 = (v4813 >> (zext<64>(extract<7:0>(v4804)) & 0x3f))
  t105 = (v4820 ^ v4798)
  t106 = (v4827 * v4789)
  t107 = (v4834 ^ v4695)
  t108 = (v4845 ^ v4838)
  t109 = (v4890 - v4882)
  t110 = (v4847 | v4782)
  t111 = concat(0x0, ((v4918 == 0) ? 0x1 : 0x0))
  t112 = (v4350 - v4931)
  t113 = (v4144 + v3526)
  t114 = (v4979 + v4971)
  t115 = (v5036 - v5029)
  t116 = (v5046 + v5038)
  t117 = (v5058 + v5135)
  t118 = (v5208 - v3580)
  t119 = (v5218 | v4053)
  t120 = (v5240 * v5220)
  t121 = (v5248 + v5252)
  t122 = -(v5273)
  t123 = (v5309 + v5301)
  t124 = (v5348 * v5210)
  t125 = (v5355 + v3580)
  t126 = (v5468 - v5460)
  t127 = (v5480 + v5470)
  t128 = (v5496 + v5490)
  t129 = (v5648 + v4082)
  t130 = (v5650 * v4053)
  t131 = (v5672 + v5658)
  t132 = (v5699 * v5220)
  t133 = (v5705 + v5713)
  t134 = (v5701 + v5456)
  t135 = (v5759 + v5751)
  t136 = (v5761 + v5006)
  t137 = zext<?>(v5822)
  t138 = zext<?>(v5937)
  t139 = zext<?>(v6014)
  t140 = zext<?>(v6129)
  t141 = zext<?>(v6358)
  t142 = zext<?>(v6397)
  t143 = zext<?>(v6436)
  t144 = zext<?>(v6513)
  t145 = zext<?>(v6628)
  t146 = zext<?>(v6705)
  t147 = (v6841 + v6839)
  t148 = (v6862 + v6839)
  t149 = (v6843 + 0x140003dc3)
  t150 = (v6891 + v6883)
  t151 = concat(0x0, (((~(v6995) & ~(v6999)) == 1) ? 0x1 : 0x0))
  t152 = (v7003 ^ v6968)
  t153 = (v7005 + v7016)
  t154 = (v7032 + v7024)
  t155 = (v7034 * v7001)
  t156 = (v7083 ^ v6968)
  t157 = (v7085 + v7016)
  t158 = (v7100 + v7092)
  t159 = (v7102 * v7001)
  t160 = (v7127 ^ v6968)
  t161 = (v7136 + v7129)
  t162 = (v7146 ^ v6968)
  t163 = (v7016 + v7148)
  t164 = (v7155 + v7159)
  t165 = (v7161 * v7001)
  t166 = (v7186 ^ v6968)
  t167 = (v7195 ^ v6968)
  t168 = (v7197 + v7206)
  t169 = (v7214 - v7188)
  t170 = (v7230 + v7222)
  t171 = (v7232 * v7001)
  t172 = (v7188 + v6953)
  t173 = (v7244 + v7240)
  t174 = (v7260 ^ v6968)
  t175 = (v7269 + v6953)
  t176 = (v7271 - v7262)
  t177 = (v7298 + v7290)
  t178 = (v7308 + v7262)
  t179 = (v7300 * v7001)
  t180 = (v7310 + v7318)
  t181 = (v7343 ^ v6968)
  t182 = (v7354 - v7345)
  t183 = (v7370 + v7362)
  t184 = (v7372 * v7001)
  t185 = (v7345 + v6953)
  t186 = (v7384 + v7380)
  t187 = (v7404 ^ v6968)
  t188 = (v7406 + v7206)
  t189 = (v7432 ^ v6968)
  t190 = (v7413 - v7434)
  t191 = (v7449 + v7441)
  t192 = (v7434 + v6953)
  t193 = (v7451 * v7001)
  t194 = (v7459 + v7467)
  t195 = (v7479 ^ v6968)
  t196 = (v7481 + v7016)
  t197 = (v7496 + v7488)
  t198 = (v7506 * v7001)
  t199 = (v7886 ^ v7882)
  t200 = (v7888 * v7882)
  t201 = (v7899 >> 0x3c)
  t202 = (v7908 >> 0x20)
  t203 = (v7910 >> (zext<64>(extract<7:0>(v7901)) & 0x3f))
  t204 = (v7917 ^ v7895)
  t205 = (v7935 * v7882)
  t206 = (v7948 ^ v7946)
  t207 = (v7950 * v7946)
  t208 = (v7961 >> 0x3c)
  t209 = (v7970 >> 0x20)
  t210 = (v7972 >> (zext<64>(extract<7:0>(v7963)) & 0x3f))
  t211 = (v7979 ^ v7957)
  t212 = (v7986 * v7946)
  t213 = (v7942 ^ v7993)
  t214 = (v8006 ^ v8004)
  t215 = (v8008 * v8004)
  t216 = (v8019 >> 0x3c)
  t217 = (v8028 >> 0x20)
  t218 = (v8030 >> (zext<64>(extract<7:0>(v8021)) & 0x3f))
  t219 = (v8044 ^ v7997)
  t220 = (v8037 ^ v8015)
  t221 = (v8053 * v8004)
  t222 = (v8060 ^ v7993)
  t223 = (v8071 ^ v8064)
  t224 = zext<?>(v8080)
  t225 = zext<?>(v8083)
  t226 = (v8101 * v8084)
  t227 = (v8073 | v8046)
  t228 = concat(extract<63:8>(v8064), ((v8118 == 1) ? 0x1 : 0x0))
  t229 = (v8124 ^ v8122)
  t230 = (v8126 * v8122)
  t231 = (v8137 >> 0x3c)
  t232 = (v8146 >> 0x20)
  t233 = (v8148 >> (zext<64>(extract<7:0>(v8139)) & 0x3f))
  t234 = (v8155 ^ v8133)
  t235 = (v8192 * v8122)
  t236 = concat(0x0, ((((~(v6995) & ~(v6999)) == 1) ? 0x1 : 0x0) & ((v8118 == 1) ? 0x1 : 0x0)))
  t237 = (v8199 ^ v7993)
  t238 = concat(0x0, ((v8232 == 1) ? 0x1 : 0x0))
  t239 = zext<?>(v8237)
  t240 = zext<?>(v8240)
  t241 = (v8250 ^ v8248)
  t242 = (v8252 * v8248)
  t243 = (v8263 >> 0x3c)
  t244 = (v8272 >> 0x20)
  t245 = (v8274 >> (zext<64>(extract<7:0>(v8265)) & 0x3f))
  t246 = (v8281 ^ v8259)
  t247 = (v8288 * v8248)
  t248 = (v8295 ^ v7993)
  t249 = (v8308 - v8109)
  t250 = (v8324 + v8316)
  t251 = (v8109 + v8336)
  t252 = (v8346 + v8338)
  t253 = (v8326 * v8241)
  t254 = (v8348 + v8356)
  t255 = (v8368 ^ v6968)
  t256 = zext<?>(v8377)
  t257 = concat(extract<63:8>(v8378), ~(extract<7:0>(v6968)))
  t258 = concat(extract<63:8>(v8378), (~(extract<7:0>(v6968)) | ((v6974 == 1) ? 0x1 : 0x0)))
  t259 = (v8389 - v8391)
  t260 = zext<?>(v8402)
  t261 = zext<?>(v8405)
  t262 = (v8406 | v8241)
  t263 = (v8413 * v8393)
  t264 = (v8420 + v8391)
  t265 = zext<?>(v8458)
  t266 = (v8463 - v8459)
  t267 = (v8465 + v8473)
  t268 = (v8483 | v8084)
  t269 = (v8475 * v8485)
  t270 = (v8492 + v8459)
  t271 = (v8456 - v8515)
  t272 = (v8517 * v8485)
  t273 = (v8525 + v8515)
  t274 = (v8552 * v8241)
  t275 = (v8299 + v8334)
  t276 = (v8583 - v8370)
  t277 = (v8599 + v8591)
  t278 = (v8609 + v8370)
  t279 = (v8601 * v8241)
  t280 = (v8611 + v8619)
  t281 = (v8646 + v8336)
  t282 = (v8673 * v8084)
  t283 = (v8084 * v8679)
  t284 = (v8685 + v8681)
  t285 = (v8687 * v8241)
  t286 = (v8675 + v8644)
  t287 = (v8699 + v8695)
  t288 = (v8715 + v8707)
  t289 = (v8717 + v8360)
  t290 = extract<63:56>(v2048)
  t291 = extract<55:48>(v2048)
  t292 = extract<47:40>(v2048)
  t293 = extract<39:32>(v2048)
  t294 = extract<31:24>(v2048)
  t295 = extract<23:16>(v2048)
  t296 = extract<15:8>(v2048)
  t297 = extract<63:56>(v2050)
  t298 = extract<55:48>(v2050)
  t299 = extract<47:40>(v2050)
  t300 = extract<39:32>(v2050)
  t301 = extract<31:24>(v2050)
  t302 = extract<23:16>(v2050)
  t303 = extract<15:8>(v2050)
  t304 = extract<63:56>(v2054)
  t305 = extract<55:48>(v2054)
  t306 = extract<47:40>(v2054)
  t307 = extract<39:32>(v2054)
  t308 = extract<31:24>(v2054)
  t309 = extract<23:16>(v2054)
  t310 = extract<15:8>(v2054)
  t311 = extract<63:56>(v2058)
  t312 = extract<55:48>(v2058)
  t313 = extract<47:40>(v2058)
  t314 = extract<39:32>(v2058)
  t315 = extract<31:24>(v2058)
  t316 = extract<23:16>(v2058)
  t317 = extract<15:8>(v2058)
  t318 = extract<63:56>(v2056)
  t319 = extract<55:48>(v2056)
  t320 = extract<47:40>(v2056)
  t321 = extract<39:32>(v2056)
  t322 = extract<31:24>(v2056)
  t323 = extract<23:16>(v2056)
  t324 = extract<15:8>(v2056)
  t325 = extract<63:56>(v2051)
  t326 = extract<55:48>(v2051)
  t327 = extract<47:40>(v2051)
  t328 = extract<39:32>(v2051)
  t329 = extract<31:24>(v2051)
  t330 = extract<23:16>(v2051)
  t331 = extract<15:8>(v2051)
  t332 = extract<63:56>(v2053)
  t333 = extract<55:48>(v2053)
  t334 = extract<47:40>(v2053)
  t335 = extract<39:32>(v2053)
  t336 = extract<31:24>(v2053)
  t337 = extract<23:16>(v2053)
  t338 = extract<15:8>(v2053)
  t339 = extract<63:56>(v2055)
  t340 = extract<55:48>(v2055)
  t341 = extract<47:40>(v2055)
  t342 = extract<39:32>(v2055)
  t343 = extract<31:24>(v2055)
  t344 = extract<23:16>(v2055)
  t345 = extract<15:8>(v2055)
  t346 = extract<63:56>(v2057)
  t347 = extract<55:48>(v2057)
  t348 = extract<47:40>(v2057)
  t349 = extract<39:32>(v2057)
  t350 = extract<31:24>(v2057)
  t351 = extract<23:16>(v2057)
  t352 = extract<15:8>(v2057)
  t353 = extract<63:56>(v2403)
  t354 = extract<55:48>(v2403)
  t355 = extract<47:40>(v2403)
  t356 = extract<39:32>(v2403)
  t357 = extract<31:24>(v2403)
  t358 = extract<23:16>(v2403)
  t359 = extract<15:8>(v2403)
  t360 = extract<63:56>(v2059)
  t361 = extract<55:48>(v2059)
  t362 = extract<47:40>(v2059)
  t363 = extract<39:32>(v2059)
  t364 = extract<31:24>(v2059)
  t365 = extract<23:16>(v2059)
  t366 = extract<15:8>(v2059)
  t367 = extract<63:56>(v2049)
  t368 = extract<55:48>(v2049)
  t369 = extract<47:40>(v2049)
  t370 = extract<39:32>(v2049)
  t371 = extract<31:24>(v2049)
  t372 = extract<23:16>(v2049)
  t373 = extract<15:8>(v2049)
  t374 = extract<31:0>(v2805)
  t375 = (v2848 & 0x1fffffff)
  t376 = extract<31:0>((0x18 + v2805))
  t377 = (v2859 & 0x1fffffff)
  t378 = extract<63:56>(v2805)
  t379 = extract<55:48>(v2805)
  t380 = extract<47:40>(v2805)
  t381 = extract<39:32>(v2805)
  t382 = extract<31:24>(v2805)
  t383 = extract<23:16>(v2805)
  t384 = extract<15:8>(v2805)
  t385 = extract<31:0>(v2883)
  t386 = (v2890 & 0x1fffffff)
  t387 = (v2862 - v2851)
  t388 = (extract<31:0>(v2883) + zext<?>(v2903))
  t389 = (0x1fffffff & v2909)
  t390 = (v2918 - v2893)
  t391 = (extract<7:0>(v2942) + zext<?>(v2951))
  t392 = zext<?>(v2965)
  t393 = extract<63:56>(v3539)
  t394 = extract<55:48>(v3539)
  t395 = extract<47:40>(v3539)
  t396 = extract<39:32>(v3539)
  t397 = extract<31:24>(v3539)
  t398 = extract<23:16>(v3539)
  t399 = extract<15:8>(v3539)
  t400 = extract<63:56>(v3554)
  t401 = extract<55:48>(v3554)
  t402 = extract<47:40>(v3554)
  t403 = extract<39:32>(v3554)
  t404 = extract<31:24>(v3554)
  t405 = extract<23:16>(v3554)
  t406 = extract<15:8>(v3554)
  t407 = extract<63:56>(v3567)
  t408 = extract<55:48>(v3567)
  t409 = extract<47:40>(v3567)
  t410 = extract<39:32>(v3567)
  t411 = extract<31:24>(v3567)
  t412 = extract<23:16>(v3567)
  t413 = extract<15:8>(v3567)
  t414 = extract<63:56>(v3552)
  t415 = extract<55:48>(v3552)
  t416 = extract<47:40>(v3552)
  t417 = extract<39:32>(v3552)
  t418 = extract<31:24>(v3552)
  t419 = extract<23:16>(v3552)
  t420 = extract<15:8>(v3552)
  t421 = (extract<31:0>(v4050) & 0x1)
  t422 = extract<63:56>(v4053)
  t423 = extract<55:48>(v4053)
  t424 = extract<47:40>(v4053)
  t425 = extract<39:32>(v4053)
  t426 = extract<31:24>(v4052)
  t427 = extract<23:16>(v4052)
  t428 = extract<15:8>(v4052)
  t429 = extract<63:56>(v4082)
  t430 = extract<55:48>(v4082)
  t431 = extract<47:40>(v4082)
  t432 = extract<39:32>(v4082)
  t433 = extract<31:24>(v4082)
  t434 = extract<23:16>(v4082)
  t435 = extract<15:8>(v4082)
  t436 = extract<63:56>(v5006)
  t437 = extract<55:48>(v5006)
  t438 = extract<47:40>(v5006)
  t439 = extract<39:32>(v5006)
  t440 = extract<31:24>(v5006)
  t441 = extract<23:16>(v5006)
  t442 = extract<15:8>(v5006)
  t443 = extract<63:56>(v5014)
  t444 = extract<55:48>(v5014)
  t445 = extract<47:40>(v5014)
  t446 = extract<39:32>(v5014)
  t447 = extract<31:24>(v5014)
  t448 = extract<23:16>(v5014)
  t449 = extract<15:8>(v5014)
  t450 = extract<63:56>(v5139)
  t451 = extract<55:48>(v5139)
  t452 = extract<47:40>(v5139)
  t453 = extract<39:32>(v5139)
  t454 = extract<31:24>(v5139)
  t455 = extract<23:16>(v5139)
  t456 = extract<15:8>(v5139)
  t457 = extract<63:56>(v5187)
  t458 = extract<55:48>(v5187)
  t459 = extract<47:40>(v5187)
  t460 = extract<39:32>(v5187)
  t461 = extract<31:24>(v5187)
  t462 = extract<23:16>(v5187)
  t463 = extract<15:8>(v5187)
  t464 = extract<63:56>(v5359)
  t465 = extract<55:48>(v5359)
  t466 = extract<47:40>(v5359)
  t467 = extract<39:32>(v5359)
  t468 = extract<31:24>(v5359)
  t469 = extract<23:16>(v5359)
  t470 = extract<15:8>(v5359)
  t471 = extract<63:56>(v5435)
  t472 = extract<55:48>(v5435)
  t473 = extract<47:40>(v5435)
  t474 = extract<39:32>(v5435)
  t475 = extract<31:24>(v5435)
  t476 = extract<23:16>(v5435)
  t477 = extract<15:8>(v5435)
  t478 = extract<63:56>(v5504)
  t479 = extract<55:48>(v5504)
  t480 = extract<47:40>(v5504)
  t481 = extract<39:32>(v5504)
  t482 = extract<31:24>(v5504)
  t483 = extract<23:16>(v5504)
  t484 = extract<15:8>(v5504)
  t485 = extract<63:56>(v5680)
  t486 = extract<55:48>(v5680)
  t487 = extract<47:40>(v5680)
  t488 = extract<39:32>(v5680)
  t489 = extract<31:24>(v5680)
  t490 = extract<23:16>(v5680)
  t491 = extract<15:8>(v5680)
  t492 = concat(v5161, v5162, v5163, v5164, v5165, v5166, v5167, v5168, v5150, v5151, v5152, v5153, v5154, v5155, v5156, v5157)
  t493 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v5196, v5197, v5198, v5199, v5200, v5201, v5202, v5203)
  t494 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t495 = concat(v5370, v5371, v5372, v5373, v5374, v5375, v5376, v5377, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t496 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t497 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v2461, v2462, v2463, v2464, v2465, v2466, v2467, v2468)
  t498 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t499 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t500 = concat(v5446, v5447, v5448, v5449, v5450, v5451, v5452, v5453, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t501 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v5513, v5514, v5515, v5516, v5517, v5518, v5519, v5520)
  t502 = extract<63:56>(v6843)
  t503 = extract<55:48>(v6843)
  t504 = extract<47:40>(v6843)
  t505 = extract<39:32>(v6843)
  t506 = extract<31:24>(v6843)
  t507 = extract<23:16>(v6843)
  t508 = extract<15:8>(v6843)
  t509 = extract<63:56>(v6864)
  t510 = extract<55:48>(v6864)
  t511 = extract<47:40>(v6864)
  t512 = extract<39:32>(v6864)
  t513 = extract<31:24>(v6864)
  t514 = extract<23:16>(v6864)
  t515 = extract<15:8>(v6864)
  t516 = extract<63:56>(v5785)
  t517 = extract<55:48>(v5785)
  t518 = extract<47:40>(v5785)
  t519 = extract<39:32>(v5785)
  t520 = extract<31:24>(v5785)
  t521 = extract<23:16>(v5785)
  t522 = extract<15:8>(v5785)
  t523 = extract<63:56>(v6925)
  t524 = extract<55:48>(v6925)
  t525 = extract<47:40>(v6925)
  t526 = extract<39:32>(v6925)
  t527 = extract<31:24>(v6925)
  t528 = extract<23:16>(v6925)
  t529 = extract<15:8>(v6925)
  t530 = extract<63:56>(v6940)
  t531 = extract<55:48>(v6940)
  t532 = extract<47:40>(v6940)
  t533 = extract<39:32>(v6940)
  t534 = extract<31:24>(v6940)
  t535 = extract<23:16>(v6940)
  t536 = extract<15:8>(v6940)
  t537 = (v6968 - v6970)
  t538 = ((v6974 == 1) ? 0x1 : 0x0)
  t539 = (v6968 - v6984)
  t540 = extract<63:56>(v7042)
  t541 = extract<55:48>(v7042)
  t542 = extract<47:40>(v7042)
  t543 = extract<39:32>(v7042)
  t544 = extract<31:24>(v7042)
  t545 = extract<23:16>(v7042)
  t546 = extract<15:8>(v7042)
  t547 = extract<63:56>(v7059)
  t548 = extract<55:48>(v7059)
  t549 = extract<47:40>(v7059)
  t550 = extract<39:32>(v7059)
  t551 = extract<31:24>(v7059)
  t552 = extract<23:16>(v7059)
  t553 = extract<15:8>(v7059)
  t554 = extract<63:56>(v7138)
  t555 = extract<55:48>(v7138)
  t556 = extract<47:40>(v7138)
  t557 = extract<39:32>(v7138)
  t558 = extract<31:24>(v7138)
  t559 = extract<23:16>(v7138)
  t560 = extract<15:8>(v7138)
  t561 = extract<63:56>(v7271)
  t562 = extract<55:48>(v7271)
  t563 = extract<47:40>(v7271)
  t564 = extract<39:32>(v7271)
  t565 = extract<31:24>(v7271)
  t566 = extract<23:16>(v7271)
  t567 = extract<15:8>(v7271)
  t568 = extract<63:56>(v7322)
  t569 = extract<55:48>(v7322)
  t570 = extract<47:40>(v7322)
  t571 = extract<39:32>(v7322)
  t572 = extract<31:24>(v7322)
  t573 = extract<23:16>(v7322)
  t574 = extract<15:8>(v7322)
  t575 = extract<63:56>(v7774)
  t576 = extract<55:48>(v7774)
  t577 = extract<47:40>(v7774)
  t578 = extract<39:32>(v7774)
  t579 = extract<31:24>(v7774)
  t580 = extract<23:16>(v7774)
  t581 = extract<15:8>(v7774)
  t582 = extract<31:0>(v6968)
  t583 = (v8080 & extract<31:0>(v7001))
  t584 = (v8210 - v8217)
  t585 = ((((~(v6995) & ~(v6999)) == 1) ? 0x1 : 0x0) & ((v8118 == 1) ? 0x1 : 0x0))
  t586 = zext<?>(v8236)
  t587 = (extract<31:0>(v8234) & v8237)
  t588 = (~(extract<7:0>(v6968)) | ((v6974 == 1) ? 0x1 : 0x0))
  t589 = zext<?>(v8401)
  t590 = (v8402 & 0x1)
  t591 = extract<63:56>(v8360)
  t592 = extract<55:48>(v8360)
  t593 = extract<47:40>(v8360)
  t594 = extract<39:32>(v8360)
  t595 = extract<31:24>(v8360)
  t596 = extract<23:16>(v8360)
  t597 = extract<15:8>(v8360)
  t598 = extract<63:56>(v8424)
  t599 = extract<55:48>(v8424)
  t600 = extract<47:40>(v8424)
  t601 = extract<39:32>(v8424)
  t602 = extract<31:24>(v8424)
  t603 = extract<23:16>(v8424)
  t604 = extract<15:8>(v8424)
  t605 = (extract<31:0>(v8456) * 0x48245f87)
  t606 = extract<63:56>(v8496)
  t607 = extract<55:48>(v8496)
  t608 = extract<47:40>(v8496)
  t609 = extract<39:32>(v8496)
  t610 = extract<31:24>(v8496)
  t611 = extract<23:16>(v8496)
  t612 = extract<15:8>(v8496)
  t613 = extract<63:56>(v8529)
  t614 = extract<55:48>(v8529)
  t615 = extract<47:40>(v8529)
  t616 = extract<39:32>(v8529)
  t617 = extract<31:24>(v8529)
  t618 = extract<23:16>(v8529)
  t619 = extract<15:8>(v8529)
  t620 = extract<63:56>(v8564)
  t621 = extract<55:48>(v8564)
  t622 = extract<47:40>(v8564)
  t623 = extract<39:32>(v8564)
  t624 = extract<31:24>(v8564)
  t625 = extract<23:16>(v8564)
  t626 = extract<15:8>(v8564)
  t627 = extract<63:56>(v8623)
  t628 = extract<55:48>(v8623)
  t629 = extract<47:40>(v8623)
  t630 = extract<39:32>(v8623)
  t631 = extract<31:24>(v8623)
  t632 = extract<23:16>(v8623)
  t633 = extract<15:8>(v8623)
  t634 = extract<63:56>(v8654)
  t635 = extract<55:48>(v8654)
  t636 = extract<47:40>(v8654)
  t637 = extract<39:32>(v8654)
  t638 = extract<31:24>(v8654)
  t639 = extract<23:16>(v8654)
  t640 = extract<15:8>(v8654)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14124a3c3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142320641: mov rbp, rsp
    rbp = v2783;

    // 0x14232064b: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x142320653: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14232065b: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x142320663: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x142320695: mov esi, r8d
    rsi = t1;

    // 0x142320698: and esi, edx
    rsi = t2;

    // 0x14232069a: lea eax, [r8 + 0x18]
    rax = t3;

    // 0x14232069e: and eax, edx
    rax = t4;

    // 0x1423206a0: mov rdi, r8
    rdi = v2805;

    // 0x1423206aa: shr rdi, 0x1d
    rdi = t5;

    // 0x1423206ae: mov ebx, edi
    rbx = t6;

    // 0x1423206b0: and ebx, edx
    rbx = t7;

    // 0x1423206b4: adc edi, 0
    rdi = t8;

    // 0x1423206b7: and edx, edi
    rdx = t9;

    // 0x1423206b9: shl rdi, 0x1d
    rdi = t10;

    // 0x1423206bd: or rax, rdi
    rax = t11;

    // 0x1423206c0: mov rsi, r8
    rsi = v2805;

    // 0x1423206c3: shr rsi, 0x3a
    rsi = t12;

    // 0x1423206c9: adc sil, 0
    rsi = t13;

    // 0x1423206cd: movzx edx, sil
    rdx = t14;

    // 0x1423206d1: shl rdx, 0x3a
    rdx = t15;

    // 0x1423206df: and rsi, rax
    rsi = t16;

    // 0x1423206e2: or rsi, rdx
    rsi = t17;

    // 0x1423206f9: sub rdx, rsi
    rdx = t18;

    // 0x1423206fc: sub rsi, rax
    rsi = t19;

    // 0x142320703: mov r9, rdi
    r9 = v2996;

    // 0x14232070a: add rdx, rsi
    rdx = v3013;

    // 0x14232073d: mov r8, r10
    r8 = v2809;

    // 0x142320740: mov rbx, r10
    rbx = v2809;

    // 0x14232075a: add rsi, rdi
    rsi = v3122;

    // 0x142320767: xor r8, r9
    r8 = v3138;

    // 0x14232076e: mov rcx, r8
    rcx = v3147;

    // 0x142320775: mov r10, r8
    r10 = v3147;

    // 0x14232078c: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x1423207b2: mov r9, rbx
    r9 = v3098;

    // 0x1423207bf: xor r9, r11
    r9 = v3229;

    // 0x1423207c6: mov rcx, r9
    rcx = v3238;

    // 0x1423207cd: mov r8, r9
    r8 = v3238;

    // 0x1423207e1: mov r14, rbx
    r14 = v3098;

    // 0x1423207ee: xor r14, r15
    r14 = v3287;

    // 0x1423207f5: mov rcx, r14
    rcx = v3296;

    // 0x1423207fc: mov r11, r14
    r11 = v3296;

    // 0x14232081d: mov r10, rbx
    r10 = v3098;

    // 0x14232082e: xor r10, r14
    r10 = v3366;

    // 0x142320835: mov rcx, r10
    rcx = v3375;

    // 0x14232083c: mov r15, r10
    r15 = v3375;

    // 0x142320880: mov r11, rbx
    r11 = v3098;

    // 0x14232088d: xor r11, r14
    r11 = v3477;

    // 0x142320894: mov rcx, r11
    rcx = v3486;

    // 0x14232089b: mov r15, r11
    r15 = v3486;

    // 0x1423208a9: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1423208b1: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1423208ba: mov rbx, qword ptr [r12 + 0x30]
    rbx = v2050;

    // 0x1423208bf: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1423208cb: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1423208da: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x142320924: mov r13, qword ptr [rbp - 0x68]
    r13 = v2811;

    // 0x142320938: mov r8, rbx
    r8 = v3552;

    // 0x14232093b: xor r8, rdi
    r8 = t20;

    // 0x14232093e: imul r8, rdi
    r8 = t21;

    // 0x142320942: mov rcx, r8
    rcx = v3697;

    // 0x142320945: shr rcx, 0x3c
    rcx = t22;

    // 0x142320949: mov rsi, r8
    rsi = v3697;

    // 0x14232094c: shr rsi, 0x20
    rsi = t23;

    // 0x142320950: shr rsi, cl
    rsi = t24;

    // 0x14232095d: mov r10, rbx
    r10 = v3552;

    // 0x142320960: xor r10, r9
    r10 = t25;

    // 0x142320963: imul r10, r9
    r10 = t26;

    // 0x142320967: mov rcx, r10
    rcx = v3737;

    // 0x14232096a: shr rcx, 0x3c
    rcx = t27;

    // 0x14232096e: mov r11, r10
    r11 = v3737;

    // 0x142320971: shr r11, 0x20
    r11 = t28;

    // 0x142320975: shr r11, cl
    r11 = t29;

    // 0x142320978: xor rsi, r8
    rsi = t30;

    // 0x14232097b: imul rsi, rdi
    rsi = t31;

    // 0x14232097f: xor r11, r10
    r11 = t32;

    // 0x142320982: imul r11, r9
    r11 = t33;

    // 0x142320986: xor r11, rsi
    r11 = t34;

    // 0x142320993: xor rdi, r11
    rdi = t35;

    // 0x1423209a0: mov r9, rbx
    r9 = v3552;

    // 0x1423209a3: xor r9, r8
    r9 = t36;

    // 0x1423209a6: imul r9, r8
    r9 = t37;

    // 0x1423209aa: mov rcx, r9
    rcx = v3815;

    // 0x1423209ad: shr rcx, 0x3c
    rcx = t38;

    // 0x1423209b1: mov r10, r9
    r10 = v3815;

    // 0x1423209b4: shr r10, 0x20
    r10 = t39;

    // 0x1423209b8: shr r10, cl
    r10 = t40;

    // 0x1423209bb: xor r10, r9
    r10 = t41;

    // 0x1423209be: imul r10, r8
    r10 = t42;

    // 0x1423209c2: xor r10, rsi
    r10 = t43;

    // 0x1423209cf: xor r8, r10
    r8 = t44;

    // 0x1423209dc: mov r10, rbx
    r10 = v3552;

    // 0x1423209e3: xor r10, r9
    r10 = t45;

    // 0x1423209e6: imul r10, r9
    r10 = t46;

    // 0x1423209ea: mov rcx, r10
    rcx = v3893;

    // 0x1423209ed: shr rcx, 0x3c
    rcx = t47;

    // 0x1423209f1: mov r11, r10
    r11 = v3893;

    // 0x1423209f4: shr r11, 0x20
    r11 = t48;

    // 0x1423209f8: shr r11, cl
    r11 = t49;

    // 0x1423209fb: or r8, rdi
    r8 = t50;

    // 0x1423209fe: xor r11, r10
    r11 = t51;

    // 0x142320a01: imul r11, r9
    r11 = t52;

    // 0x142320a05: xor r11, rsi
    r11 = t53;

    // 0x142320a12: xor rcx, r11
    rcx = t54;

    // 0x142320a2f: sub rdi, rax
    rdi = v3978;

    // 0x142320a32: imul rdi, r9
    rdi = v3980;

    // 0x142320a39: or rcx, r8
    rcx = t55;

    // 0x142320a3c: sete r9b
    r9 = t56;

    // 0x142320a40: mov r10, r9
    r10 = v4006;

    // 0x142320a4d: mov r9, rbx
    r9 = v3552;

    // 0x142320a50: xor r9, r8
    r9 = t57;

    // 0x142320a53: imul r9, r8
    r9 = t58;

    // 0x142320a57: mov rcx, r9
    rcx = v4021;

    // 0x142320a5a: shr rcx, 0x3c
    rcx = t59;

    // 0x142320a5e: mov r11, r9
    r11 = v4021;

    // 0x142320a61: shr r11, 0x20
    r11 = t60;

    // 0x142320a65: shr r11, cl
    r11 = t61;

    // 0x142320a68: mov rcx, r10
    rcx = v4008;

    // 0x142320a6b: and ecx, edx
    rcx = t62;

    // 0x142320a71: xor r11, r9
    r11 = t63;

    // 0x142320a74: imul r11, r8
    r11 = t64;

    // 0x142320a78: xor r11, rsi
    r11 = t65;

    // 0x142320a82: add rdi, rax
    rdi = v3988;

    // 0x142320a85: mov rax, r11
    rax = v4082;

    // 0x142320a88: sub rax, rdi
    rax = t66;

    // 0x142320a95: add r10, rax
    r10 = t67;

    // 0x142320a98: imul r10, rcx
    r10 = t68;

    // 0x142320aa9: seta bl
    rbx = t69;

    // 0x142320aac: add r10, rdi
    r10 = t70;

    // 0x142320aaf: mov rax, qword ptr [rbp - 0x10]
    rax = v3098;

    // 0x142320ab3: mov r8, rax
    r8 = v4152;

    // 0x142320ac0: xor r8, rdi
    r8 = v4156;

    // 0x142320ac7: mov rcx, r8
    rcx = v4165;

    // 0x142320ace: mov rsi, r8
    rsi = v4165;

    // 0x142320adb: mov r8, rax
    r8 = v4152;

    // 0x142320ade: mov rdx, rax
    rdx = v4152;

    // 0x142320aeb: xor r8, r9
    r8 = v4205;

    // 0x142320af2: mov rcx, r8
    rcx = v4214;

    // 0x142320af9: mov r15, r8
    r15 = v4214;

    // 0x142320b11: mov rdi, rax
    rdi = v4152;

    // 0x142320b1e: xor rdi, r8
    rdi = v4267;

    // 0x142320b25: mov rcx, rdi
    rcx = v4276;

    // 0x142320b2c: mov r9, rdi
    r9 = v4276;

    // 0x142320b33: shr r9, cl
    r9 = v4291;

    // 0x142320b6a: mov r14, r12
    r14 = v4350;

    // 0x142320b6d: sub r14, r10
    r14 = t71;

    // 0x142320b83: mov rdi, rdx
    rdi = v4203;

    // 0x142320b86: mov rax, rdx
    rax = v4203;

    // 0x142320b93: xor rax, r8
    rax = v4392;

    // 0x142320b9a: mov rcx, rax
    rcx = v4401;

    // 0x142320ba1: mov rsi, rax
    rsi = v4401;

    // 0x142320bca: mov rdx, rcx
    rdx = v4472;

    // 0x142320bcd: mov rax, rdi
    rax = v4388;

    // 0x142320bda: xor rax, rsi
    rax = v4478;

    // 0x142320be1: mov rcx, rax
    rcx = v4487;

    // 0x142320be8: mov rdi, rax
    rdi = v4487;

    // 0x142320bf8: mov r8, rdx
    r8 = v4518;

    // 0x142320c0d: mov rax, rdi
    rax = v4549;

    // 0x142320c10: sub rax, r10
    rax = t72;

    // 0x142320c13: sub rax, r14
    rax = v4569;

    // 0x142320c20: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3554;

    // 0x142320c24: mov rbx, rsi
    rbx = v4587;

    // 0x142320c27: xor rbx, r9
    rbx = t73;

    // 0x142320c2a: imul rbx, r9
    rbx = t74;

    // 0x142320c2e: mov rcx, rbx
    rcx = v4598;

    // 0x142320c31: shr rcx, 0x3c
    rcx = t75;

    // 0x142320c35: mov r15, rbx
    r15 = v4598;

    // 0x142320c38: shr r15, 0x20
    r15 = t76;

    // 0x142320c3c: shr r15, cl
    r15 = t77;

    // 0x142320c49: add r11, rax
    r11 = t78;

    // 0x142320c4c: xor r15, rbx
    r15 = t79;

    // 0x142320c4f: imul r15, r9
    r15 = t80;

    // 0x142320c5d: mov rbx, rsi
    rbx = v4587;

    // 0x142320c60: xor rbx, rax
    rbx = t81;

    // 0x142320c63: imul rbx, rax
    rbx = t82;

    // 0x142320c67: mov rcx, rbx
    rcx = v4659;

    // 0x142320c6a: shr rcx, 0x3c
    rcx = t83;

    // 0x142320c6e: mov r9, rbx
    r9 = v4659;

    // 0x142320c71: shr r9, 0x20
    r9 = t84;

    // 0x142320c75: shr r9, cl
    r9 = t85;

    // 0x142320c78: xor r9, rbx
    r9 = t86;

    // 0x142320c7b: imul r9, rax
    r9 = t87;

    // 0x142320c7f: xor r15, r9
    r15 = t88;

    // 0x142320c8c: mov rax, rsi
    rax = v4587;

    // 0x142320c8f: xor rax, rdi
    rax = t89;

    // 0x142320c92: imul rax, rdi
    rax = t90;

    // 0x142320c96: mov rcx, rax
    rcx = v4717;

    // 0x142320c99: shr rcx, 0x3c
    rcx = t91;

    // 0x142320c9d: mov rbx, rax
    rbx = v4717;

    // 0x142320ca0: shr rbx, 0x20
    rbx = t92;

    // 0x142320ca4: shr rbx, cl
    rbx = t93;

    // 0x142320cb1: xor rcx, r15
    rcx = t94;

    // 0x142320cb4: xor rbx, rax
    rbx = t95;

    // 0x142320cb7: imul rbx, rdi
    rbx = t96;

    // 0x142320cbb: xor rbx, r9
    rbx = t97;

    // 0x142320cc8: xor rdx, rbx
    rdx = t98;

    // 0x142320ccb: or rdx, rcx
    rdx = t99;

    // 0x142320cd8: xor rsi, rdi
    rsi = t100;

    // 0x142320cdb: imul rsi, rdi
    rsi = t101;

    // 0x142320cdf: mov rcx, rsi
    rcx = v4798;

    // 0x142320ce2: shr rcx, 0x3c
    rcx = t102;

    // 0x142320ce6: mov r15, rsi
    r15 = v4798;

    // 0x142320ce9: shr r15, 0x20
    r15 = t103;

    // 0x142320ced: shr r15, cl
    r15 = t104;

    // 0x142320cf0: xor r15, rsi
    r15 = t105;

    // 0x142320cf3: imul r15, rdi
    r15 = t106;

    // 0x142320cf7: xor r15, r9
    r15 = t107;

    // 0x142320d04: xor rcx, r15
    rcx = t108;

    // 0x142320d07: mov r9, qword ptr [rbp - 0x28]
    r9 = v2996;

    // 0x142320d0b: mov rax, qword ptr [rbp - 0x18]
    rax = v2844;

    // 0x142320d18: mov r8, r13
    r8 = v3674;

    // 0x142320d1e: lea rdi, [r10 + r14]
    rdi = v4144;

    // 0x142320d22: add rdi, r11
    rdi = v4880;

    // 0x142320d2f: sub rax, rdi
    rax = t109;

    // 0x142320d3c: or rcx, rdx
    rcx = t110;

    // 0x142320d3f: setne bl
    rbx = t111;

    // 0x142320d48: add rdi, rax
    rdi = v4882;

    // 0x142320d4b: sub r12, rdi
    r12 = t112;

    // 0x142320d4e: add r10, qword ptr [rbp - 0x58]
    r10 = t113;

    // 0x142320d52: add r10, r14
    r10 = v4947;

    // 0x142320d55: add r10, r11
    r10 = v4955;

    // 0x142320d58: add r10, rax
    r10 = v4963;

    // 0x142320d65: add rax, r10
    rax = t114;

    // 0x142320d6c: mov r10, rcx
    r10 = v4924;

    // 0x142320d73: add rax, r12
    rax = v4981;

    // 0x142320d76: mov r9, rax
    r9 = v5006;

    // 0x142320d8a: mov rax, qword ptr [rbp - 0x20]
    rax = v3539;

    // 0x142320d8e: sub rax, rcx
    rax = t115;

    // 0x142320d9b: add rdx, rax
    rdx = t116;

    // 0x142320db5: mov rcx, r13
    rcx = v3674;

    // 0x142320de0: or rdi, r10
    rdi = v5121;

    // 0x142320de3: imul rdx, rdi
    rdx = v5048;

    // 0x142320de7: add rax, rdx
    rax = t117;

    // 0x142320dea: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2673;

    // 0x142320df5: mov rax, qword ptr [rbp - 0x80]
    rax = v3552;

    // 0x142320df9: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3593;

    // 0x142320e00: sub rax, rcx
    rax = v5171;

    // 0x142320e03: imul rax, rdi
    rax = v5175;

    // 0x142320e07: add rax, rcx
    rax = v5183;

    // 0x142320e12: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2805;

    // 0x142320e19: sub r10, qword ptr [rbp - 0x50]
    r10 = t118;

    // 0x142320e1d: mov r13, qword ptr [rbp - 0x88]
    r13 = v3965;

    // 0x142320e24: or r13, qword ptr [rbp - 0x48]
    r13 = t119;

    // 0x142320e28: mov r12, qword ptr [rbp - 0x70]
    r12 = v4518;

    // 0x142320e2c: mov rax, r12
    rax = v5227;

    // 0x142320e2f: or rax, qword ptr [rbp - 0x40]
    rax = v4362;

    // 0x142320e44: imul rbx, r13
    rbx = t120;

    // 0x142320e52: lea rdx, [rbx + rsi]
    rdx = t121;

    // 0x142320e5e: mov r11, rax
    r11 = v5231;

    // 0x142320e61: mov r8, qword ptr [rbp - 0x38]
    r8 = v3554;

    // 0x142320e77: sub r14, r8
    r14 = t122;

    // 0x142320e7a: lea rax, [r14 + r9]
    rax = v5285;

    // 0x142320e7e: mov rsi, r9
    rsi = v5206;

    // 0x142320e85: sub rbx, rdx
    rbx = v5248;

    // 0x142320e92: add rdx, rbx
    rdx = t123;

    // 0x142320e99: mov r9, qword ptr [rbp - 0x40]
    r9 = v4362;

    // 0x142320e9d: or r15, r9
    r15 = v5323;

    // 0x142320ea0: or r15, r12
    r15 = v5227;

    // 0x142320ea3: or r15, r13
    r15 = v5220;

    // 0x142320ea6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4924;

    // 0x142320eaa: or r15, rcx
    r15 = v5339;

    // 0x142320ead: imul r15, r10
    r15 = t124;

    // 0x142320eb1: add r15, qword ptr [rbp - 0x50]
    r15 = t125;

    // 0x142320eb5: mov r10, qword ptr [rbp - 0x30]
    r10 = v2673;

    // 0x142320ed5: add r15, r14
    r15 = v5285;

    // 0x142320ed8: add r11, r8
    r11 = v5273;

    // 0x142320edb: sub r15, rax
    r15 = v5397;

    // 0x142320ede: add r11, rax
    r11 = v5405;

    // 0x142320ee1: mov r14, rcx
    r14 = v5346;

    // 0x142320ee8: add r11, r15
    r11 = v5421;

    // 0x142320eeb: mov r15, r10
    r15 = v5367;

    // 0x142320ef5: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3185;

    // 0x142320efc: mov rax, qword ptr [rbp - 0x18]
    rax = v5070;

    // 0x142320f03: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3567;

    // 0x142320f0a: sub r10, rax
    r10 = t126;

    // 0x142320f0d: mov rcx, rax
    rcx = v5460;

    // 0x142320f1a: add rax, r10
    rax = t127;

    // 0x142320f1d: imul rax, rdi
    rax = v5482;

    // 0x142320f2e: add rdi, rax
    rdi = t128;

    // 0x142320f38: mov r10, qword ptr [rbp - 0x58]
    r10 = v3526;

    // 0x142320f3c: mov rax, r10
    rax = v5523;

    // 0x142320f3f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5090;

    // 0x142320f57: sub rax, r9
    rax = v5529;

    // 0x142320f6f: sub rsi, r9
    rsi = v5539;

    // 0x142320f72: add r9, rcx
    r9 = v5527;

    // 0x142320f75: sub rsi, rdi
    rsi = v5581;

    // 0x142320f78: add r9, rdi
    r9 = v5589;

    // 0x142320f8c: add rax, rsi
    rax = v5615;

    // 0x142320f8f: mov r12, r15
    r12 = v5443;

    // 0x142320fa3: add rax, qword ptr [rbp - 0x90]
    rax = t129;

    // 0x142320faa: imul rax, qword ptr [rbp - 0x48]
    rax = t130;

    // 0x142320fbf: add rsi, rax
    rsi = t131;

    // 0x142320fd3: imul rax, r13
    rax = t132;

    // 0x142320fd7: sub rbx, rdx
    rbx = v5301;

    // 0x142320fe4: add rbx, rcx
    rbx = t133;

    // 0x142320feb: add rax, r8
    rax = t134;

    // 0x142320fee: add rax, qword ptr [rbp - 0x10]
    rax = v5727;

    // 0x142320ff2: add rax, rdx
    rax = v5735;

    // 0x142320ff5: add rax, rbx
    rax = v5743;

    // 0x142321002: add rcx, rax
    rcx = t135;

    // 0x142321005: add rcx, qword ptr [rbp - 0x28]
    rcx = t136;

    // 0x142321010: pop rbp
    rbp = v2057;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v5627;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5680;

    // 0x14038d534: mov rsp, r12
    rsp = v5635;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t137;
    zmm0 = t138;
    zmm0 = t139;
    zmm0 = t140;
    zmm0 = t141;
    zmm0 = t142;
    zmm0 = t143;
    zmm0 = t144;
    zmm0 = t145;
    zmm0 = t146;

    // 0x14038d56b: mov r12, rsp
    r12 = v5807;

    // 0x141448672: mov rax, qword ptr [r12]
    rax = v5014;

    // 0x141448680: add rcx, rax
    rcx = t147;

    // 0x141448691: add rdx, rax
    rdx = t148;

    // 0x14144869c: add rcx, qword ptr [r12 + 0xc0]
    rcx = t149;

    // 0x1414486ae: add rax, rcx
    rax = t150;

    // 0x140097e5f: mov rbp, rsp
    rbp = v6903;

    // 0x140097e66: mov rax, qword ptr [r12]
    rax = v6843;

    // 0x140097e6e: mov r14, qword ptr [r12 + 8]
    r14 = v5139;

    // 0x140097e73: mov rdi, qword ptr [r12 + 0x88]
    rdi = v5359;

    // 0x140097e93: mov r11, qword ptr [r12 + 0x198]
    r11 = v6864;

    // 0x140097ebc: seta r13b
    r13 = t151;

    // 0x140097eca: xor rdx, r11
    rdx = t152;

    // 0x140097ed1: mov rcx, rax
    rcx = v6953;

    // 0x140097ed7: add rdx, rcx
    rdx = t153;

    // 0x140097ee4: add rsi, rdx
    rsi = t154;

    // 0x140097ee7: mov r9, qword ptr [r12 + 0x158]
    r9 = v5435;

    // 0x140097ef3: imul rsi, r13
    rsi = t155;

    // 0x140097ef7: mov rdx, qword ptr [r12 + 0x170]
    rdx = v5504;

    // 0x140097f11: xor rdx, r11
    rdx = t156;

    // 0x140097f14: add rdx, rcx
    rdx = t157;

    // 0x140097f21: add rsi, rdx
    rsi = t158;

    // 0x140097f24: imul rsi, r13
    rsi = t159;

    // 0x140097f2c: mov r9, r10
    r9 = v7012;

    // 0x140097f39: xor rdx, r11
    rdx = t160;

    // 0x140097f46: add rsi, rdx
    rsi = t161;

    // 0x140097f53: xor rdi, r11
    rdi = t162;

    // 0x140097f56: lea rdx, [rcx + rdi]
    rdx = t163;

    // 0x140097f5a: mov r10, rdi
    r10 = v7148;

    // 0x140097f67: add rdx, rdi
    rdx = t164;

    // 0x140097f6a: imul rdx, r13
    rdx = t165;

    // 0x140097f72: mov rbx, r9
    rbx = v7125;

    // 0x140097f7f: xor rsi, r11
    rsi = t166;

    // 0x140097f8c: xor rdi, r11
    rdi = t167;

    // 0x140097f8f: mov rdx, r8
    rdx = v6955;

    // 0x140097f95: add rdi, rdx
    rdi = t168;

    // 0x140097f98: sub rdi, rsi
    rdi = t169;

    // 0x140097fa5: add r8, rdi
    r8 = t170;

    // 0x140097fa8: imul r8, r13
    r8 = t171;

    // 0x140097fac: add rsi, rax
    rsi = t172;

    // 0x140097faf: add rsi, r8
    rsi = t173;

    // 0x140097fbc: xor rdi, r11
    rdi = t174;

    // 0x140097fbf: mov r8, r10
    r8 = v7157;

    // 0x140097fc2: add r8, rax
    r8 = t175;

    // 0x140097fc9: sub r8, rdi
    r8 = t176;

    // 0x140097fd6: add r9, r8
    r9 = t177;

    // 0x140097fe3: add r8, rdi
    r8 = t178;

    // 0x140097fe6: imul r9, r13
    r9 = t179;

    // 0x140097fea: add r8, r9
    r8 = t180;

    // 0x140098005: xor rsi, r11
    rsi = t181;

    // 0x140098008: mov rdi, rbx
    rdi = v7184;

    // 0x14009800e: sub rdi, rsi
    rdi = t182;

    // 0x14009801b: add r8, rdi
    r8 = t183;

    // 0x14009801e: imul r8, r13
    r8 = t184;

    // 0x140098022: add rsi, rax
    rsi = t185;

    // 0x140098025: add rsi, r8
    rsi = t186;

    // 0x140098032: mov rsi, qword ptr [rdi + rsi]
    rsi = v3208;

    // 0x140098040: xor rdi, r11
    rdi = t187;

    // 0x140098043: add rdi, rdx
    rdi = t188;

    // 0x140098054: xor r12, r11
    r12 = t189;

    // 0x140098057: sub rdi, r12
    rdi = t190;

    // 0x140098064: add rdx, rdi
    rdx = t191;

    // 0x140098067: add r12, rax
    r12 = t192;

    // 0x14009806a: imul rdx, r13
    rdx = t193;

    // 0x14009806e: add r12, rdx
    r12 = t194;

    // 0x14009807b: xor rax, r11
    rax = t195;

    // 0x14009807e: add rax, rcx
    rax = t196;

    // 0x14009808b: add rcx, rax
    rcx = t197;

    // 0x14009808e: mov r15, rcx
    r15 = v7498;

    // 0x14009809b: mov rdx, rsi
    rdx = v7402;

    // 0x1400980a5: mov rcx, rdx
    rcx = v7519;

    // 0x1400980ac: mov rdi, rdx
    rdi = v7519;

    // 0x1400980c3: mov rbx, rsi
    rbx = v7402;

    // 0x1400980cd: mov rcx, rbx
    rcx = v7566;

    // 0x1400980d4: mov rdx, rbx
    rdx = v7566;

    // 0x1400980f6: mov rax, rsi
    rax = v7402;

    // 0x1400980f9: mov r9, rsi
    r9 = v7402;

    // 0x140098103: mov rcx, rax
    rcx = v7630;

    // 0x14009810a: mov rbx, rax
    rbx = v7630;

    // 0x140098142: mov r8, r9
    r8 = v7621;

    // 0x140098150: mov rcx, r8
    rcx = v7718;

    // 0x140098157: mov rbx, r8
    rbx = v7718;

    // 0x140098178: imul r15, r13
    r15 = t198;

    // 0x140098192: mov rdi, r9
    rdi = v7621;

    // 0x14009819c: mov rcx, rdi
    rcx = v7816;

    // 0x1400981a3: mov r8, rdi
    r8 = v7816;

    // 0x1400981d5: mov r9, r14
    r9 = v6938;

    // 0x1400981d8: mov rdx, r14
    rdx = v6938;

    // 0x1400981db: xor rdx, rax
    rdx = t199;

    // 0x1400981de: imul rdx, rax
    rdx = t200;

    // 0x1400981e2: mov rcx, rdx
    rcx = v7895;

    // 0x1400981e5: shr rcx, 0x3c
    rcx = t201;

    // 0x1400981e9: mov r8, rdx
    r8 = v7895;

    // 0x1400981ec: shr r8, 0x20
    r8 = t202;

    // 0x1400981f0: shr r8, cl
    r8 = t203;

    // 0x1400981fa: xor r8, rdx
    r8 = t204;

    // 0x1400981fd: imul r8, rax
    r8 = t205;

    // 0x14009820b: mov rsi, r14
    rsi = v6938;

    // 0x14009820e: xor rsi, rax
    rsi = t206;

    // 0x140098211: imul rsi, rax
    rsi = t207;

    // 0x140098215: mov rcx, rsi
    rcx = v7957;

    // 0x140098218: shr rcx, 0x3c
    rcx = t208;

    // 0x14009821c: mov rdi, rsi
    rdi = v7957;

    // 0x14009821f: shr rdi, 0x20
    rdi = t209;

    // 0x140098223: shr rdi, cl
    rdi = t210;

    // 0x140098226: xor rdi, rsi
    rdi = t211;

    // 0x140098229: imul rdi, rax
    rdi = t212;

    // 0x14009822d: xor r8, rdi
    r8 = t213;

    // 0x14009823a: mov rsi, r14
    rsi = v6938;

    // 0x14009823d: xor rsi, rax
    rsi = t214;

    // 0x140098240: imul rsi, rax
    rsi = t215;

    // 0x140098244: mov rcx, rsi
    rcx = v8015;

    // 0x140098247: shr rcx, 0x3c
    rcx = t216;

    // 0x14009824b: mov rbx, rsi
    rbx = v8015;

    // 0x14009824e: shr rbx, 0x20
    rbx = t217;

    // 0x140098252: shr rbx, cl
    rbx = t218;

    // 0x14009825f: xor rcx, r8
    rcx = t219;

    // 0x140098262: xor rbx, rsi
    rbx = t220;

    // 0x140098265: imul rbx, rax
    rbx = t221;

    // 0x140098269: xor rbx, rdi
    rbx = t222;

    // 0x140098276: xor rsi, rbx
    rsi = t223;

    // 0x140098279: mov r8d, r11d
    r8 = t224;

    // 0x14009827c: and r8d, r13d
    r8 = t225;

    // 0x140098289: sub rdx, r10
    rdx = v8091;

    // 0x140098293: imul rdx, r8
    rdx = t226;

    // 0x140098297: or rsi, rcx
    rsi = t227;

    // 0x14009829a: sete bl
    rbx = t228;

    // 0x1400982a7: mov r15, r14
    r15 = v6938;

    // 0x1400982aa: xor r15, rsi
    r15 = t229;

    // 0x1400982ad: imul r15, rsi
    r15 = t230;

    // 0x1400982b1: mov rcx, r15
    rcx = v8133;

    // 0x1400982b4: shr rcx, 0x3c
    rcx = t231;

    // 0x1400982b8: mov r14, r15
    r14 = v8133;

    // 0x1400982bb: shr r14, 0x20
    r14 = t232;

    // 0x1400982bf: shr r14, cl
    r14 = t233;

    // 0x1400982d8: mov r12, qword ptr [rbp - 0x20]
    r12 = v7774;

    // 0x1400982e0: xor r14, r15
    r14 = t234;

    // 0x1400982e3: imul r14, rsi
    r14 = t235;

    // 0x1400982e7: and r13b, bl
    r13 = t236;

    // 0x1400982ea: xor r14, rdi
    r14 = t237;

    // 0x1400982fc: sete sil
    rsi = t238;

    // 0x140098300: movzx ecx, r13b
    rcx = t239;

    // 0x140098304: and esi, ecx
    rsi = t240;

    // 0x140098310: mov r14, r9
    r14 = v7884;

    // 0x140098313: xor r14, rbx
    r14 = t241;

    // 0x140098316: imul r14, rbx
    r14 = t242;

    // 0x14009831a: mov rcx, r14
    rcx = v8259;

    // 0x14009831d: shr rcx, 0x3c
    rcx = t243;

    // 0x140098321: mov r9, r14
    r9 = v8259;

    // 0x140098324: shr r9, 0x20
    r9 = t244;

    // 0x140098328: shr r9, cl
    r9 = t245;

    // 0x14009832b: xor r9, r14
    r9 = t246;

    // 0x14009832e: imul r9, rbx
    r9 = t247;

    // 0x140098332: xor r9, rdi
    r9 = t248;

    // 0x140098335: mov rcx, r9
    rcx = v8299;

    // 0x140098338: sub rcx, r10
    rcx = v8306;

    // 0x14009833b: sub rcx, rdx
    rcx = t249;

    // 0x140098348: add rbx, rcx
    rbx = t250;

    // 0x14009834b: mov r14, qword ptr [rbp - 0x38]
    r14 = v6925;

    // 0x14009834f: lea rcx, [r10 + r14]
    rcx = v8334;

    // 0x140098353: add rdx, rcx
    rdx = t251;

    // 0x140098360: add r13, rdx
    r13 = t252;

    // 0x140098363: imul rbx, rsi
    rbx = t253;

    // 0x140098367: add r13, rbx
    r13 = t254;

    // 0x140098374: xor rax, r11
    rax = t255;

    // 0x140098377: mov ebx, r11d
    rbx = t256;

    // 0x14009837a: not bl
    rbx = t257;

    // 0x14009837c: or bl, byte ptr [rbp - 1]
    rbx = t258;

    // 0x14009837f: mov r11, qword ptr [rbp - 0x48]
    r11 = v6940;

    // 0x140098383: mov r15, qword ptr [rbp - 0x50]
    r15 = v7059;

    // 0x140098387: sub r11, r15
    r11 = t259;

    // 0x14009838a: movzx edi, bl
    rdi = t260;

    // 0x14009838d: and edi, 1
    rdi = t261;

    // 0x140098390: or rdi, rsi
    rdi = t262;

    // 0x140098393: imul rdi, r11
    rdi = t263;

    // 0x140098397: add rdi, r15
    rdi = t264;

    // 0x14009839a: mov r12, qword ptr [rbp - 0x30]
    r12 = v6820;

    // 0x1400983aa: mov rbx, qword ptr [rbp - 0x40]
    rbx = v7042;

    // 0x1400983ae: imul edi, ebx, 0x48245f87
    rdi = t265;

    // 0x1400983b4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7271;

    // 0x1400983b8: sub rdx, rdi
    rdx = t266;

    // 0x1400983c5: add rdx, r11
    rdx = t267;

    // 0x1400983c8: mov r11, rsi
    r11 = v8241;

    // 0x1400983cb: or r11, r8
    r11 = t268;

    // 0x1400983ce: imul rdx, r11
    rdx = t269;

    // 0x1400983d2: add rdx, rdi
    rdx = t270;

    // 0x1400983dd: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7621;

    // 0x1400983e1: sub rbx, rdi
    rbx = t271;

    // 0x1400983e4: imul rbx, r11
    rbx = t272;

    // 0x1400983e8: add rbx, rdi
    rbx = t273;

    // 0x1400983fd: mov r10, qword ptr [rbp - 0x10]
    r10 = v8164;

    // 0x140098401: sub rdi, r10
    rdi = v8548;

    // 0x140098404: imul rdi, rsi
    rdi = t274;

    // 0x140098408: add rdi, r10
    rdi = v8560;

    // 0x140098413: add r9, r14
    r9 = t275;

    // 0x140098416: sub r9, rax
    r9 = t276;

    // 0x140098423: add rdi, r9
    rdi = t277;

    // 0x140098430: add r9, rax
    r9 = t278;

    // 0x140098433: imul rdi, rsi
    rdi = t279;

    // 0x140098437: add r9, rdi
    r9 = t280;

    // 0x14009844c: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6955;

    // 0x140098453: add rax, rcx
    rax = t281;

    // 0x140098468: imul rax, r8
    rax = t282;

    // 0x140098476: imul r8, rcx
    r8 = t283;

    // 0x140098484: add rcx, r8
    rcx = t284;

    // 0x140098487: imul rcx, rsi
    rcx = t285;

    // 0x14009848b: add rax, rdi
    rax = t286;

    // 0x14009848e: add rax, rcx
    rax = t287;

    // 0x14009849b: add rcx, rax
    rcx = t288;

    // 0x14009849e: add rcx, r13
    rcx = t289;

    // 0x1400984a5: pop rbp
    rbp = v5785;

    // 0x1403a1713: mov rsp, r12
    rsp = v8432;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5139;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5187;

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
    rsi = v8424;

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
    rax = v8496;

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
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8529;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5504;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a1723: call qword ptr [rsp + 8]
    rsp = 0x7fff001fefa0;

    // 0x1403f42e2: call 0x14038d063
    *(uint64_t*)0x7fff001fee38 = 0x1403f42e7;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t290;
    *(uint8_t*)0x7fff001fee4e = t291;
    *(uint8_t*)0x7fff001fee4d = t292;
    *(uint8_t*)0x7fff001fee4c = t293;
    *(uint8_t*)0x7fff001fee4b = t294;
    *(uint8_t*)0x7fff001fee4a = t295;
    *(uint8_t*)0x7fff001fee49 = t296;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t297;
    *(uint8_t*)0x7fff001fee76 = t298;
    *(uint8_t*)0x7fff001fee75 = t299;
    *(uint8_t*)0x7fff001fee74 = t300;
    *(uint8_t*)0x7fff001fee73 = t301;
    *(uint8_t*)0x7fff001fee72 = t302;
    *(uint8_t*)0x7fff001fee71 = t303;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t304;
    *(uint8_t*)0x7fff001fee96 = t305;
    *(uint8_t*)0x7fff001fee95 = t306;
    *(uint8_t*)0x7fff001fee94 = t307;
    *(uint8_t*)0x7fff001fee93 = t308;
    *(uint8_t*)0x7fff001fee92 = t309;
    *(uint8_t*)0x7fff001fee91 = t310;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t311;
    *(uint8_t*)0x7fff001feece = t312;
    *(uint8_t*)0x7fff001feecd = t313;
    *(uint8_t*)0x7fff001feecc = t314;
    *(uint8_t*)0x7fff001feecb = t315;
    *(uint8_t*)0x7fff001feeca = t316;
    *(uint8_t*)0x7fff001feec9 = t317;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t318;
    *(uint8_t*)0x7fff001fee26 = t319;
    *(uint8_t*)0x7fff001fee25 = t320;
    *(uint8_t*)0x7fff001fee24 = t321;
    *(uint8_t*)0x7fff001fee23 = t322;
    *(uint8_t*)0x7fff001fee22 = t323;
    *(uint8_t*)0x7fff001fee21 = t324;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t325;
    *(uint8_t*)0x7fff001fef2e = t326;
    *(uint8_t*)0x7fff001fef2d = t327;
    *(uint8_t*)0x7fff001fef2c = t328;
    *(uint8_t*)0x7fff001fef2b = t329;
    *(uint8_t*)0x7fff001fef2a = t330;
    *(uint8_t*)0x7fff001fef29 = t331;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t332;
    *(uint8_t*)0x7fff001fef3e = t333;
    *(uint8_t*)0x7fff001fef3d = t334;
    *(uint8_t*)0x7fff001fef3c = t335;
    *(uint8_t*)0x7fff001fef3b = t336;
    *(uint8_t*)0x7fff001fef3a = t337;
    *(uint8_t*)0x7fff001fef39 = t338;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t339;
    *(uint8_t*)0x7fff001fef46 = t340;
    *(uint8_t*)0x7fff001fef45 = t341;
    *(uint8_t*)0x7fff001fef44 = t342;
    *(uint8_t*)0x7fff001fef43 = t343;
    *(uint8_t*)0x7fff001fef42 = t344;
    *(uint8_t*)0x7fff001fef41 = t345;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t346;
    *(uint8_t*)0x7fff001fef66 = t347;
    *(uint8_t*)0x7fff001fef65 = t348;
    *(uint8_t*)0x7fff001fef64 = t349;
    *(uint8_t*)0x7fff001fef63 = t350;
    *(uint8_t*)0x7fff001fef62 = t351;
    *(uint8_t*)0x7fff001fef61 = t352;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t353;
    *(uint8_t*)0x7fff001fef96 = t354;
    *(uint8_t*)0x7fff001fef95 = t355;
    *(uint8_t*)0x7fff001fef94 = t356;
    *(uint8_t*)0x7fff001fef93 = t357;
    *(uint8_t*)0x7fff001fef92 = t358;
    *(uint8_t*)0x7fff001fef91 = t359;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t360;
    *(uint8_t*)0x7fff001fef9e = t361;
    *(uint8_t*)0x7fff001fef9d = t362;
    *(uint8_t*)0x7fff001fef9c = t363;
    *(uint8_t*)0x7fff001fef9b = t364;
    *(uint8_t*)0x7fff001fef9a = t365;
    *(uint8_t*)0x7fff001fef99 = t366;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t367;
    *(uint8_t*)0x7fff001fefb6 = t368;
    *(uint8_t*)0x7fff001fefb5 = t369;
    *(uint8_t*)0x7fff001fefb4 = t370;
    *(uint8_t*)0x7fff001fefb3 = t371;
    *(uint8_t*)0x7fff001fefb2 = t372;
    *(uint8_t*)0x7fff001fefb1 = t373;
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

    // 0x1403f42f1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14124a3d4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14124a3e2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14124a3f7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142320640: push rbp
    *(uint8_t*)0x7fff001fee37 = t346;
    *(uint8_t*)0x7fff001fee36 = t347;
    *(uint8_t*)0x7fff001fee35 = t348;
    *(uint8_t*)0x7fff001fee34 = t349;
    *(uint8_t*)0x7fff001fee33 = t350;
    *(uint8_t*)0x7fff001fee32 = t351;
    *(uint8_t*)0x7fff001fee31 = t352;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142320675: cmp r11, rax
    *(bytes<0>*)<sym> = 0xc1f839d425f103ad;

    // 0x142320689: cmp r11, rax
    *(bytes<0>*)<sym> = 0xc1f839d425f103ae;

    // 0x142320695: mov esi, r8d
    *(bytes<0>*)<sym> = t374;

    // 0x142320698: and esi, edx
    *(bytes<0>*)<sym> = t375;

    // 0x14232069a: lea eax, [r8 + 0x18]
    *(bytes<0>*)<sym> = t376;

    // 0x14232069e: and eax, edx
    *(bytes<0>*)<sym> = t377;

    // 0x1423206a3: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t378;
    *(uint8_t*)0x7fff001fed8e = t379;
    *(uint8_t*)0x7fff001fed8d = t380;
    *(uint8_t*)0x7fff001fed8c = t381;
    *(uint8_t*)0x7fff001fed8b = t382;
    *(uint8_t*)0x7fff001fed8a = t383;
    *(uint8_t*)0x7fff001fed89 = t384;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x1423206ae: mov ebx, edi
    *(bytes<0>*)<sym> = t385;

    // 0x1423206b0: and ebx, edx
    *(bytes<0>*)<sym> = t386;

    // 0x1423206b2: cmp eax, esi
    *(bytes<0>*)<sym> = t387;

    // 0x1423206b4: adc edi, 0
    *(bytes<0>*)<sym> = t388;

    // 0x1423206b7: and edx, edi
    *(bytes<0>*)<sym> = t389;

    // 0x1423206c7: cmp edx, ebx
    *(bytes<0>*)<sym> = t390;

    // 0x1423206cd: movzx edx, sil
    *(bytes<0>*)<sym> = t391;
    *(bytes<0>*)<sym> = t392;

    // 0x142320706: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2996;

    // 0x142320717: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedce = 0x44;
    *(uint8_t*)0x7fff001fedcd = 0x62;
    *(uint8_t*)0x7fff001fedcc = 0xe0;
    *(uint8_t*)0x7fff001fedcb = 0x69;
    *(uint8_t*)0x7fff001fedca = 0xc8;
    *(uint8_t*)0x7fff001fedc9 = 0x3b;
    *(uint64_t*)0x7fff001fedc8 = v2811;

    // 0x142320794: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v3185;

    // 0x142320820: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3098;

    // 0x14232086a: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2844;

    // 0x1423208a5: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x1423208ad: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x1f;
    *(uint8_t*)0x7fff001fedde = 0x3;
    *(uint8_t*)0x7fff001feddd = 0x5c;
    *(uint8_t*)0x7fff001feddc = 0xca;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x37;
    *(uint8_t*)0x7fff001fedd9 = 0x54;
    *(uint64_t*)0x7fff001fedd8 = v3526;

    // 0x1423208b6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t393;
    *(uint8_t*)0x7fff001fee16 = t394;
    *(uint8_t*)0x7fff001fee15 = t395;
    *(uint8_t*)0x7fff001fee14 = t396;
    *(uint8_t*)0x7fff001fee13 = t397;
    *(uint8_t*)0x7fff001fee12 = t398;
    *(uint8_t*)0x7fff001fee11 = t399;
    *(uint64_t*)0x7fff001fee10 = v3539;

    // 0x1423208c7: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t400;
    *(uint8_t*)0x7fff001fedfe = t401;
    *(uint8_t*)0x7fff001fedfd = t402;
    *(uint8_t*)0x7fff001fedfc = t403;
    *(uint8_t*)0x7fff001fedfb = t404;
    *(uint8_t*)0x7fff001fedfa = t405;
    *(uint8_t*)0x7fff001fedf9 = t406;
    *(uint64_t*)0x7fff001fedf8 = v3554;

    // 0x1423208d3: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t407;
    *(uint8_t*)0x7fff001fed96 = t408;
    *(uint8_t*)0x7fff001fed95 = t409;
    *(uint8_t*)0x7fff001fed94 = t410;
    *(uint8_t*)0x7fff001fed93 = t411;
    *(uint8_t*)0x7fff001fed92 = t412;
    *(uint8_t*)0x7fff001fed91 = t413;
    *(uint64_t*)0x7fff001fed90 = v3567;

    // 0x1423208e2: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3580;

    // 0x1423208ea: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3593;

    // 0x1423208f1: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001fed77 = 0xa0;
    *(uint8_t*)0x7fff001fed76 = 0x28;
    *(uint8_t*)0x7fff001fed75 = 0xc1;
    *(uint8_t*)0x7fff001fed74 = 0xa;
    *(uint8_t*)0x7fff001fed73 = 0xb0;
    *(uint8_t*)0x7fff001fed72 = 0x9e;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v3208;

    // 0x14232090b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x50a70363b328bad3;

    // 0x142320928: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x15537c1622a13b9c;

    // 0x1423209df: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t414;
    *(uint8_t*)0x7fff001fedb6 = t415;
    *(uint8_t*)0x7fff001fedb5 = t416;
    *(uint8_t*)0x7fff001fedb4 = t417;
    *(uint8_t*)0x7fff001fedb3 = t418;
    *(uint8_t*)0x7fff001fedb2 = t419;
    *(uint8_t*)0x7fff001fedb1 = t420;
    *(uint64_t*)0x7fff001fedb0 = v3552;

    // 0x142320a1e: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v3965;

    // 0x142320a6b: and ecx, edx
    *(bytes<0>*)<sym> = t421;

    // 0x142320a6d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t422;
    *(uint8_t*)0x7fff001fedee = t423;
    *(uint8_t*)0x7fff001feded = t424;
    *(uint8_t*)0x7fff001fedec = t425;
    *(uint8_t*)0x7fff001fedeb = t426;
    *(uint8_t*)0x7fff001fedea = t427;
    *(uint8_t*)0x7fff001fede9 = t428;
    *(uint64_t*)0x7fff001fede8 = v4053;

    // 0x142320a7b: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t429;
    *(uint8_t*)0x7fff001feda6 = t430;
    *(uint8_t*)0x7fff001feda5 = t431;
    *(uint8_t*)0x7fff001feda4 = t432;
    *(uint8_t*)0x7fff001feda3 = t433;
    *(uint8_t*)0x7fff001feda2 = t434;
    *(uint8_t*)0x7fff001feda1 = t435;
    *(uint64_t*)0x7fff001feda0 = v4082;

    // 0x142320aa6: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdb953776dad6dbd6;

    // 0x142320b74: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4362;

    // 0x142320bc4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x4193e269f343567d;

    // 0x142320bfb: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4518;

    // 0x142320c09: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v4549;

    // 0x142320d6f: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4924;

    // 0x142320d79: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t436;
    *(uint8_t*)0x7fff001fee0e = t437;
    *(uint8_t*)0x7fff001fee0d = t438;
    *(uint8_t*)0x7fff001fee0c = t439;
    *(uint8_t*)0x7fff001fee0b = t440;
    *(uint8_t*)0x7fff001fee0a = t441;
    *(uint8_t*)0x7fff001fee09 = t442;
    *(uint64_t*)0x7fff001fee08 = v5006;

    // 0x142320dbb: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5070;

    // 0x142320dcc: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5090;

    // 0x142320dee: mov qword ptr [rdx], r9
    *(uint8_t*)0x7fff001fee47 = t443;
    *(uint8_t*)0x7fff001fee46 = t444;
    *(uint8_t*)0x7fff001fee45 = t445;
    *(uint8_t*)0x7fff001fee44 = t446;
    *(uint8_t*)0x7fff001fee43 = t447;
    *(uint8_t*)0x7fff001fee42 = t448;
    *(uint8_t*)0x7fff001fee41 = t449;
    *(uint64_t*)0x7fff001fee40 = v5014;

    // 0x142320df1: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t450;
    *(uint8_t*)0x7fff001fee4e = t451;
    *(uint8_t*)0x7fff001fee4d = t452;
    *(uint8_t*)0x7fff001fee4c = t453;
    *(uint8_t*)0x7fff001fee4b = t454;
    *(uint8_t*)0x7fff001fee4a = t455;
    *(uint8_t*)0x7fff001fee49 = t456;
    *(uint64_t*)0x7fff001fee48 = v5139;

    // 0x142320e0a: mov qword ptr [rdx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t457;
    *(uint8_t*)0x7fff001fee76 = t458;
    *(uint8_t*)0x7fff001fee75 = t459;
    *(uint8_t*)0x7fff001fee74 = t460;
    *(uint8_t*)0x7fff001fee73 = t461;
    *(uint8_t*)0x7fff001fee72 = t462;
    *(uint8_t*)0x7fff001fee71 = t463;
    *(uint64_t*)0x7fff001fee70 = v5187;

    // 0x142320e5a: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5256;

    // 0x142320eb9: mov qword ptr [r10 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t464;
    *(uint8_t*)0x7fff001feece = t465;
    *(uint8_t*)0x7fff001feecd = t466;
    *(uint8_t*)0x7fff001feecc = t467;
    *(uint8_t*)0x7fff001feecb = t468;
    *(uint8_t*)0x7fff001feeca = t469;
    *(uint8_t*)0x7fff001feec9 = t470;
    *(uint64_t*)0x7fff001feec8 = v5359;

    // 0x142320eee: mov qword ptr [r10 + 0x158], r11
    *(uint8_t*)0x7fff001fef9f = t471;
    *(uint8_t*)0x7fff001fef9e = t472;
    *(uint8_t*)0x7fff001fef9d = t473;
    *(uint8_t*)0x7fff001fef9c = t474;
    *(uint8_t*)0x7fff001fef9b = t475;
    *(uint8_t*)0x7fff001fef9a = t476;
    *(uint8_t*)0x7fff001fef99 = t477;
    *(uint64_t*)0x7fff001fef98 = v5435;

    // 0x142320f31: mov qword ptr [r15 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t478;
    *(uint8_t*)0x7fff001fefb6 = t479;
    *(uint8_t*)0x7fff001fefb5 = t480;
    *(uint8_t*)0x7fff001fefb4 = t481;
    *(uint8_t*)0x7fff001fefb3 = t482;
    *(uint8_t*)0x7fff001fefb2 = t483;
    *(uint8_t*)0x7fff001fefb1 = t484;
    *(uint64_t*)0x7fff001fefb0 = v5504;

    // 0x142320f92: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xff;
    *(uint8_t*)0x7fff001fefde = 0xff;
    *(uint8_t*)0x7fff001fefdd = 0xff;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0xff;
    *(uint8_t*)0x7fff001fefda = 0xff;
    *(uint8_t*)0x7fff001fefd9 = 0xff;
    *(uint64_t*)0x7fff001fefd8 = v5627;

    // 0x142320fc2: mov qword ptr [r15 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t485;
    *(uint8_t*)0x7fff001fefe6 = t486;
    *(uint8_t*)0x7fff001fefe5 = t487;
    *(uint8_t*)0x7fff001fefe4 = t488;
    *(uint8_t*)0x7fff001fefe3 = t489;
    *(uint8_t*)0x7fff001fefe2 = t490;
    *(uint8_t*)0x7fff001fefe1 = t491;
    *(uint64_t*)0x7fff001fefe0 = v5680;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v5789;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t492;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedf7 = v5161;
    *(uint8_t*)0x7fff001fedf6 = v5162;
    *(uint8_t*)0x7fff001fedf5 = v5163;
    *(uint8_t*)0x7fff001fedf4 = v5164;
    *(uint8_t*)0x7fff001fedf3 = v5165;
    *(uint8_t*)0x7fff001fedf2 = v5166;
    *(uint8_t*)0x7fff001fedf1 = v5167;
    *(uint8_t*)0x7fff001fedef = v5150;
    *(uint8_t*)0x7fff001fedee = v5151;
    *(uint8_t*)0x7fff001feded = v5152;
    *(uint8_t*)0x7fff001fedec = v5153;
    *(uint8_t*)0x7fff001fedeb = v5154;
    *(uint8_t*)0x7fff001fedea = v5155;
    *(uint8_t*)0x7fff001fede9 = v5156;
    *(uint128_t*)0x7fff001fede8 = v5822;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint128_t*)0x7fff001fedf8 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint128_t*)0x7fff001fee08 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t493;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee27 = v2143;
    *(uint8_t*)0x7fff001fee26 = v2144;
    *(uint8_t*)0x7fff001fee25 = v2145;
    *(uint8_t*)0x7fff001fee24 = v2146;
    *(uint8_t*)0x7fff001fee23 = v2147;
    *(uint8_t*)0x7fff001fee22 = v2148;
    *(uint8_t*)0x7fff001fee21 = v2149;
    *(uint8_t*)0x7fff001fee1f = v5196;
    *(uint8_t*)0x7fff001fee1e = v5197;
    *(uint8_t*)0x7fff001fee1d = v5198;
    *(uint8_t*)0x7fff001fee1c = v5199;
    *(uint8_t*)0x7fff001fee1b = v5200;
    *(uint8_t*)0x7fff001fee1a = v5201;
    *(uint8_t*)0x7fff001fee19 = v5202;
    *(uint128_t*)0x7fff001fee18 = v5937;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x60;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x4;
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint128_t*)0x7fff001fee28 = 0x6000000004000000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t494;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee47 = v2184;
    *(uint8_t*)0x7fff001fee46 = v2185;
    *(uint8_t*)0x7fff001fee45 = v2186;
    *(uint8_t*)0x7fff001fee44 = v2187;
    *(uint8_t*)0x7fff001fee43 = v2188;
    *(uint8_t*)0x7fff001fee42 = v2189;
    *(uint8_t*)0x7fff001fee41 = v2190;
    *(uint8_t*)0x7fff001fee3f = v2165;
    *(uint8_t*)0x7fff001fee3e = v2166;
    *(uint8_t*)0x7fff001fee3d = v2167;
    *(uint8_t*)0x7fff001fee3c = v2168;
    *(uint8_t*)0x7fff001fee3b = v2169;
    *(uint8_t*)0x7fff001fee3a = v2170;
    *(uint8_t*)0x7fff001fee39 = v2171;
    *(uint128_t*)0x7fff001fee38 = v6014;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t495;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee77 = v5370;
    *(uint8_t*)0x7fff001fee76 = v5371;
    *(uint8_t*)0x7fff001fee75 = v5372;
    *(uint8_t*)0x7fff001fee74 = v5373;
    *(uint8_t*)0x7fff001fee73 = v5374;
    *(uint8_t*)0x7fff001fee72 = v5375;
    *(uint8_t*)0x7fff001fee71 = v5376;
    *(uint8_t*)0x7fff001fee6f = v2214;
    *(uint8_t*)0x7fff001fee6e = v2215;
    *(uint8_t*)0x7fff001fee6d = v2216;
    *(uint8_t*)0x7fff001fee6c = v2217;
    *(uint8_t*)0x7fff001fee6b = v2218;
    *(uint8_t*)0x7fff001fee6a = v2219;
    *(uint8_t*)0x7fff001fee69 = v2220;
    *(uint128_t*)0x7fff001fee68 = v6129;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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
    *(uint128_t*)0x7fff001fee78 = 0x2;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x7f;
    *(uint8_t*)0x7fff001fee94 = 0xff;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x1f;
    *(uint8_t*)0x7fff001fee91 = 0xf0;
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x7fff001ff0000000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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
    *(uint8_t*)0x7fff001feeac = 0x1;
    *(uint8_t*)0x7fff001feeab = 0x40;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x3d;
    *(uint128_t*)0x7fff001feea8 = 0x140003dc3;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t496;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feed7 = v2450;
    *(uint8_t*)0x7fff001feed6 = v2451;
    *(uint8_t*)0x7fff001feed5 = v2452;
    *(uint8_t*)0x7fff001feed4 = v2453;
    *(uint8_t*)0x7fff001feed3 = v2454;
    *(uint8_t*)0x7fff001feed2 = v2455;
    *(uint8_t*)0x7fff001feed1 = v2456;
    *(uint8_t*)0x7fff001feecf = v2431;
    *(uint8_t*)0x7fff001feece = v2432;
    *(uint8_t*)0x7fff001feecd = v2433;
    *(uint8_t*)0x7fff001feecc = v2434;
    *(uint8_t*)0x7fff001feecb = v2435;
    *(uint8_t*)0x7fff001feeca = v2436;
    *(uint8_t*)0x7fff001feec9 = v2437;
    *(uint128_t*)0x7fff001feec8 = v6358;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t497;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feee7 = v2472;
    *(uint8_t*)0x7fff001feee6 = v2473;
    *(uint8_t*)0x7fff001feee5 = v2474;
    *(uint8_t*)0x7fff001feee4 = v2475;
    *(uint8_t*)0x7fff001feee3 = v2476;
    *(uint8_t*)0x7fff001feee2 = v2477;
    *(uint8_t*)0x7fff001feee1 = v2478;
    *(uint8_t*)0x7fff001feee0 = v2479;
    *(uint8_t*)0x7fff001feedf = v2461;
    *(uint8_t*)0x7fff001feede = v2462;
    *(uint8_t*)0x7fff001feedd = v2463;
    *(uint8_t*)0x7fff001feedc = v2464;
    *(uint8_t*)0x7fff001feedb = v2465;
    *(uint8_t*)0x7fff001feeda = v2466;
    *(uint8_t*)0x7fff001feed9 = v2467;
    *(uint128_t*)0x7fff001feed8 = v6397;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t498;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feef7 = v2494;
    *(uint8_t*)0x7fff001feef6 = v2495;
    *(uint8_t*)0x7fff001feef5 = v2496;
    *(uint8_t*)0x7fff001feef4 = v2497;
    *(uint8_t*)0x7fff001feef3 = v2498;
    *(uint8_t*)0x7fff001feef2 = v2499;
    *(uint8_t*)0x7fff001feef1 = v2500;
    *(uint8_t*)0x7fff001feeef = v2483;
    *(uint8_t*)0x7fff001feeee = v2484;
    *(uint8_t*)0x7fff001feeed = v2485;
    *(uint8_t*)0x7fff001feeec = v2486;
    *(uint8_t*)0x7fff001feeeb = v2487;
    *(uint8_t*)0x7fff001feeea = v2488;
    *(uint8_t*)0x7fff001feee9 = v2489;
    *(uint128_t*)0x7fff001feee8 = v6436;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t499;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef17 = v2535;
    *(uint8_t*)0x7fff001fef16 = v2536;
    *(uint8_t*)0x7fff001fef15 = v2537;
    *(uint8_t*)0x7fff001fef14 = v2538;
    *(uint8_t*)0x7fff001fef13 = v2539;
    *(uint8_t*)0x7fff001fef12 = v2540;
    *(uint8_t*)0x7fff001fef11 = v2541;
    *(uint8_t*)0x7fff001fef10 = v2542;
    *(uint8_t*)0x7fff001fef0f = v2524;
    *(uint8_t*)0x7fff001fef0e = v2525;
    *(uint8_t*)0x7fff001fef0d = v2526;
    *(uint8_t*)0x7fff001fef0c = v2527;
    *(uint8_t*)0x7fff001fef0b = v2528;
    *(uint8_t*)0x7fff001fef0a = v2529;
    *(uint8_t*)0x7fff001fef09 = v2530;
    *(uint128_t*)0x7fff001fef08 = v6513;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t500;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef47 = v5446;
    *(uint8_t*)0x7fff001fef46 = v5447;
    *(uint8_t*)0x7fff001fef45 = v5448;
    *(uint8_t*)0x7fff001fef44 = v5449;
    *(uint8_t*)0x7fff001fef43 = v5450;
    *(uint8_t*)0x7fff001fef42 = v5451;
    *(uint8_t*)0x7fff001fef41 = v5452;
    *(uint8_t*)0x7fff001fef3f = v2584;
    *(uint8_t*)0x7fff001fef3e = v2585;
    *(uint8_t*)0x7fff001fef3d = v2586;
    *(uint8_t*)0x7fff001fef3c = v2587;
    *(uint8_t*)0x7fff001fef3b = v2588;
    *(uint8_t*)0x7fff001fef3a = v2589;
    *(uint8_t*)0x7fff001fef39 = v2590;
    *(uint128_t*)0x7fff001fef38 = v6628;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t501;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef67 = v2644;
    *(uint8_t*)0x7fff001fef66 = v2645;
    *(uint8_t*)0x7fff001fef65 = v2646;
    *(uint8_t*)0x7fff001fef64 = v2647;
    *(uint8_t*)0x7fff001fef63 = v2648;
    *(uint8_t*)0x7fff001fef62 = v2649;
    *(uint8_t*)0x7fff001fef61 = v2650;
    *(uint8_t*)0x7fff001fef5f = v5513;
    *(uint8_t*)0x7fff001fef5e = v5514;
    *(uint8_t*)0x7fff001fef5d = v5515;
    *(uint8_t*)0x7fff001fef5c = v5516;
    *(uint8_t*)0x7fff001fef5b = v5517;
    *(uint8_t*)0x7fff001fef5a = v5518;
    *(uint8_t*)0x7fff001fef59 = v5519;
    *(uint128_t*)0x7fff001fef58 = v6705;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0xffffffffffffffa80000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141448683: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fedef = t502;
    *(uint8_t*)0x7fff001fedee = t503;
    *(uint8_t*)0x7fff001feded = t504;
    *(uint8_t*)0x7fff001fedec = t505;
    *(uint8_t*)0x7fff001fedeb = t506;
    *(uint8_t*)0x7fff001fedea = t507;
    *(uint8_t*)0x7fff001fede9 = t508;
    *(uint64_t*)0x7fff001fede8 = v6843;

    // 0x141448694: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fef87 = t509;
    *(uint8_t*)0x7fff001fef86 = t510;
    *(uint8_t*)0x7fff001fef85 = t511;
    *(uint8_t*)0x7fff001fef84 = t512;
    *(uint8_t*)0x7fff001fef83 = t513;
    *(uint8_t*)0x7fff001fef82 = t514;
    *(uint8_t*)0x7fff001fef81 = t515;
    *(uint64_t*)0x7fff001fef80 = v6864;

    // 0x140097e5e: push rbp
    *(uint8_t*)0x7fff001fedd7 = t516;
    *(uint8_t*)0x7fff001fedd6 = t517;
    *(uint8_t*)0x7fff001fedd5 = t518;
    *(uint8_t*)0x7fff001fedd4 = t519;
    *(uint8_t*)0x7fff001fedd3 = t520;
    *(uint8_t*)0x7fff001fedd2 = t521;
    *(uint8_t*)0x7fff001fedd1 = t522;
    *(uint64_t*)0x7fff001fedd0 = v5785;

    // 0x140097e6a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fed9f = t523;
    *(uint8_t*)0x7fff001fed9e = t524;
    *(uint8_t*)0x7fff001fed9d = t525;
    *(uint8_t*)0x7fff001fed9c = t526;
    *(uint8_t*)0x7fff001fed9b = t527;
    *(uint8_t*)0x7fff001fed9a = t528;
    *(uint8_t*)0x7fff001fed99 = t529;
    *(uint64_t*)0x7fff001fed98 = v6925;

    // 0x140097e7b: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fed8f = t530;
    *(uint8_t*)0x7fff001fed8e = t531;
    *(uint8_t*)0x7fff001fed8d = t532;
    *(uint8_t*)0x7fff001fed8c = t533;
    *(uint8_t*)0x7fff001fed8b = t534;
    *(uint8_t*)0x7fff001fed8a = t535;
    *(uint8_t*)0x7fff001fed89 = t536;
    *(uint64_t*)0x7fff001fed88 = v6940;

    // 0x140097e8f: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v6955;

    // 0x140097ea5: cmp r11, rcx
    *(bytes<0>*)<sym> = t537;

    // 0x140097ea8: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fedcf = t538;
    *(uint8_t*)0x7fff001fedcf = t538;

    // 0x140097eb9: cmp r11, rcx
    *(bytes<0>*)<sym> = t539;

    // 0x140097eef: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fed97 = t540;
    *(uint8_t*)0x7fff001fed96 = t541;
    *(uint8_t*)0x7fff001fed95 = t542;
    *(uint8_t*)0x7fff001fed94 = t543;
    *(uint8_t*)0x7fff001fed93 = t544;
    *(uint8_t*)0x7fff001fed92 = t545;
    *(uint8_t*)0x7fff001fed91 = t546;
    *(uint64_t*)0x7fff001fed90 = v7042;

    // 0x140097eff: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fed87 = t547;
    *(uint8_t*)0x7fff001fed86 = t548;
    *(uint8_t*)0x7fff001fed85 = t549;
    *(uint8_t*)0x7fff001fed84 = t550;
    *(uint8_t*)0x7fff001fed83 = t551;
    *(uint8_t*)0x7fff001fed82 = t552;
    *(uint8_t*)0x7fff001fed81 = t553;
    *(uint64_t*)0x7fff001fed80 = v7059;

    // 0x140097f03: mov qword ptr [rsi + r10], rdi
    *(uint8_t*)0x7fff001fefff = t530;
    *(uint8_t*)0x7fff001feffe = t531;
    *(uint8_t*)0x7fff001feffd = t532;
    *(uint8_t*)0x7fff001feffc = t533;
    *(uint8_t*)0x7fff001feffb = t534;
    *(uint8_t*)0x7fff001feffa = t535;
    *(uint8_t*)0x7fff001feff9 = t536;
    *(uint64_t*)0x7fff001feff8 = v6940;

    // 0x140097f28: mov qword ptr [rsi + r10], r9
    *(uint8_t*)0x7fff001feff7 = t540;
    *(uint8_t*)0x7fff001feff6 = t541;
    *(uint8_t*)0x7fff001feff5 = t542;
    *(uint8_t*)0x7fff001feff4 = t543;
    *(uint8_t*)0x7fff001feff3 = t544;
    *(uint8_t*)0x7fff001feff2 = t545;
    *(uint8_t*)0x7fff001feff1 = t546;
    *(uint64_t*)0x7fff001feff0 = v7042;

    // 0x140097f6e: mov qword ptr [rdx + r9], rsi
    *(uint8_t*)0x7fff001fefef = t554;
    *(uint8_t*)0x7fff001fefee = t555;
    *(uint8_t*)0x7fff001fefed = t556;
    *(uint8_t*)0x7fff001fefec = t557;
    *(uint8_t*)0x7fff001fefeb = t558;
    *(uint8_t*)0x7fff001fefea = t559;
    *(uint8_t*)0x7fff001fefe9 = t560;
    *(uint64_t*)0x7fff001fefe8 = v7138;

    // 0x140097fc5: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fedbf = t561;
    *(uint8_t*)0x7fff001fedbe = t562;
    *(uint8_t*)0x7fff001fedbd = t563;
    *(uint8_t*)0x7fff001fedbc = t564;
    *(uint8_t*)0x7fff001fedbb = t565;
    *(uint8_t*)0x7fff001fedba = t566;
    *(uint8_t*)0x7fff001fedb9 = t567;
    *(uint64_t*)0x7fff001fedb8 = v7271;

    // 0x140097ff7: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x140377d1f = t568;
    *(uint8_t*)0x140377d1e = t569;
    *(uint8_t*)0x140377d1d = t570;
    *(uint8_t*)0x140377d1c = t571;
    *(uint8_t*)0x140377d1b = t572;
    *(uint8_t*)0x140377d1a = t573;
    *(uint8_t*)0x140377d19 = t574;
    *(uint64_t*)0x140377d18 = v7322;

    // 0x140098046: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xed;
    *(uint64_t*)0x7fff001feda0 = v6820;

    // 0x140098145: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fedaf = 0xa0;
    *(uint8_t*)0x7fff001fedae = 0x28;
    *(uint8_t*)0x7fff001fedad = 0xc1;
    *(uint8_t*)0x7fff001fedac = 0xa;
    *(uint8_t*)0x7fff001fedab = 0xb0;
    *(uint8_t*)0x7fff001fedaa = 0x9e;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v7621;

    // 0x14009817c: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fedb7 = t575;
    *(uint8_t*)0x7fff001fedb6 = t576;
    *(uint8_t*)0x7fff001fedb5 = t577;
    *(uint8_t*)0x7fff001fedb4 = t578;
    *(uint8_t*)0x7fff001fedb3 = t579;
    *(uint8_t*)0x7fff001fedb2 = t580;
    *(uint8_t*)0x7fff001fedb1 = t581;
    *(uint64_t*)0x7fff001fedb0 = v7774;

    // 0x1400981c4: cmp r8, rax
    *(bytes<0>*)<sym> = 0x2c49df03da39f043;

    // 0x140098279: mov r8d, r11d
    *(bytes<0>*)<sym> = t582;

    // 0x14009827c: and r8d, r13d
    *(bytes<0>*)<sym> = t583;

    // 0x1400982d0: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8164;

    // 0x1400982dc: mov qword ptr [r12 + rcx], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8164;

    // 0x1400982f9: cmp r14, rcx
    *(bytes<0>*)<sym> = t584;

    // 0x140098300: movzx ecx, r13b
    *(bytes<0>*)<sym> = t585;
    *(bytes<0>*)<sym> = t586;

    // 0x140098304: and esi, ecx
    *(bytes<0>*)<sym> = t587;

    // 0x140098377: mov ebx, r11d
    *(bytes<0>*)<sym> = t582;

    // 0x14009838a: movzx edi, bl
    *(bytes<0>*)<sym> = t588;
    *(bytes<0>*)<sym> = t589;

    // 0x14009838d: and edi, 1
    *(bytes<0>*)<sym> = t590;

    // 0x14009839e: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fedef = t591;
    *(uint8_t*)0x7fff001fedee = t592;
    *(uint8_t*)0x7fff001feded = t593;
    *(uint8_t*)0x7fff001fedec = t594;
    *(uint8_t*)0x7fff001fedeb = t595;
    *(uint8_t*)0x7fff001fedea = t596;
    *(uint8_t*)0x7fff001fede9 = t597;
    *(uint64_t*)0x7fff001fede8 = v8360;

    // 0x1400983a2: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001fee77 = t598;
    *(uint8_t*)0x7fff001fee76 = t599;
    *(uint8_t*)0x7fff001fee75 = t600;
    *(uint8_t*)0x7fff001fee74 = t601;
    *(uint8_t*)0x7fff001fee73 = t602;
    *(uint8_t*)0x7fff001fee72 = t603;
    *(uint8_t*)0x7fff001fee71 = t604;
    *(uint64_t*)0x7fff001fee70 = v8424;

    // 0x1400983ae: imul edi, ebx, 0x48245f87
    *(bytes<0>*)<sym> = t605;

    // 0x1400983d5: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001feedf = t606;
    *(uint8_t*)0x7fff001feede = t607;
    *(uint8_t*)0x7fff001feedd = t608;
    *(uint8_t*)0x7fff001feedc = t609;
    *(uint8_t*)0x7fff001feedb = t610;
    *(uint8_t*)0x7fff001feeda = t611;
    *(uint8_t*)0x7fff001feed9 = t612;
    *(uint64_t*)0x7fff001feed8 = v8496;

    // 0x1400983eb: mov qword ptr [r12 + 0x158], rbx
    *(uint8_t*)0x7fff001fef47 = t613;
    *(uint8_t*)0x7fff001fef46 = t614;
    *(uint8_t*)0x7fff001fef45 = t615;
    *(uint8_t*)0x7fff001fef44 = t616;
    *(uint8_t*)0x7fff001fef43 = t617;
    *(uint8_t*)0x7fff001fef42 = t618;
    *(uint8_t*)0x7fff001fef41 = t619;
    *(uint64_t*)0x7fff001fef40 = v8529;

    // 0x14009840b: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fef87 = t620;
    *(uint8_t*)0x7fff001fef86 = t621;
    *(uint8_t*)0x7fff001fef85 = t622;
    *(uint8_t*)0x7fff001fef84 = t623;
    *(uint8_t*)0x7fff001fef83 = t624;
    *(uint8_t*)0x7fff001fef82 = t625;
    *(uint8_t*)0x7fff001fef81 = t626;
    *(uint64_t*)0x7fff001fef80 = v8564;

    // 0x14009843a: mov qword ptr [r12 + 0x1a0], r9
    *(uint8_t*)0x7fff001fef8f = t627;
    *(uint8_t*)0x7fff001fef8e = t628;
    *(uint8_t*)0x7fff001fef8d = t629;
    *(uint8_t*)0x7fff001fef8c = t630;
    *(uint8_t*)0x7fff001fef8b = t631;
    *(uint8_t*)0x7fff001fef8a = t632;
    *(uint8_t*)0x7fff001fef89 = t633;
    *(uint64_t*)0x7fff001fef88 = v8623;

    // 0x140098456: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fef97 = t634;
    *(uint8_t*)0x7fff001fef96 = t635;
    *(uint8_t*)0x7fff001fef95 = t636;
    *(uint8_t*)0x7fff001fef94 = t637;
    *(uint8_t*)0x7fff001fef93 = t638;
    *(uint8_t*)0x7fff001fef92 = t639;
    *(uint8_t*)0x7fff001fef91 = t640;
    *(uint64_t*)0x7fff001fef90 = v8654;

    // 0x1403a1716: call 0x14038d18e
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x3a;
    *(uint8_t*)0x7fff001fede1 = 0x17;
    *(uint64_t*)0x7fff001fede0 = 0x1403a171b;

    // 0x1403a1723: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x1;
    *(uint8_t*)0x7fff001fefa3 = 0x40;
    *(uint8_t*)0x7fff001fefa2 = 0x3a;
    *(uint8_t*)0x7fff001fefa1 = 0x17;
    *(uint64_t*)0x7fff001fefa0 = 0x1403a1727;
```
