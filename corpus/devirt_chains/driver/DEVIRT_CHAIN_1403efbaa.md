# Devirtualized pseudocode — chain driver_1403efbaa

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403efbaa` |
| seed | `0x2843900a0ee20c4b` |
| insns_emulated | `3742` |
| expected_insns | `1177` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd7ffbe321590c95e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1094 |
| raw mem_writes | 6341 |
| stmts after lifting | 2513 |
| constant-only writes before fold | 1194 |
| constant-only writes after fold  | 1194 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 589 |
| CSE duplicate RHS avoided | 79 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.69 |

## Final register state (meta.final_regs)

```
   rax = 0xd7ffbe321590b5d0
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xd7ffbe321590c960
```

## CSE common sub-expressions

```
    t1 = (v3830 ^ v3828)
    t2 = (v3834 * v3828)
    t3 = (v3845 >> 0x3c)
    t4 = (v3854 >> 0x20)
    t5 = (v3856 >> (zext<64>(extract<7:0>(v3847)) & 0x3f))
    t6 = (v3863 ^ v3841)
    t7 = (v3880 * v3828)
    t8 = (v3893 ^ v3891)
    t9 = (v3897 * v3891)
   t10 = (v3908 >> 0x3c)
   t11 = (v3917 >> 0x20)
   t12 = (v3919 >> (zext<64>(extract<7:0>(v3910)) & 0x3f))
   t13 = (v3935 ^ v3933)
   t14 = (v3950 * v3933)
   t15 = (v3961 >> 0x3c)
   t16 = (v3970 >> 0x20)
   t17 = (v3972 >> (zext<64>(extract<7:0>(v3963)) & 0x3f))
   t18 = (v3926 ^ v3904)
   t19 = (v3986 * v3891)
   t20 = (v3979 ^ v3957)
   t21 = (v3997 * v3933)
   t22 = (v4010 ^ v4008)
   t23 = (v4012 * v4008)
   t24 = (v4023 >> 0x3c)
   t25 = (v4032 >> 0x20)
   t26 = (v4034 >> (zext<64>(extract<7:0>(v4025)) & 0x3f))
   t27 = (v4041 ^ v4019)
   t28 = (v4048 * v4008)
   t29 = (v3993 ^ v3887)
   t30 = (v4004 ^ v3887)
   t31 = (v4055 ^ v3887)
   t32 = concat(0x0, ((v4136 == 1) ? 0x1 : 0x0))
   t33 = concat(0x0, ((v4136 == 0) ? 0x1 : 0x0))
   t34 = concat(0x0, ((v4182 == 1) ? 0x1 : 0x0))
   t35 = concat(0x0, ((v4182 == 0) ? 0x1 : 0x0))
   t36 = concat(0x0, ((v4228 == 1) ? 0x1 : 0x0))
   t37 = concat(0x0, ((v4228 == 0) ? 0x1 : 0x0))
   t38 = (v4265 * v4252)
   t39 = (v4273 ^ v4271)
   t40 = (v4275 * v4271)
   t41 = (v4286 >> 0x3c)
   t42 = (v4295 >> 0x20)
   t43 = (v4297 >> (zext<64>(extract<7:0>(v4288)) & 0x3f))
   t44 = (v4313 ^ v4311)
   t45 = (v4315 * v4311)
   t46 = (v4326 >> 0x3c)
   t47 = (v4348 >> 0x20)
   t48 = (v4350 >> (zext<64>(extract<7:0>(v4328)) & 0x3f))
   t49 = (v4304 ^ v4282)
   t50 = (v4364 * v4271)
   t51 = (v4357 ^ v4322)
   t52 = (v4375 * v4311)
   t53 = (v4371 ^ v4382)
   t54 = (v4393 ^ v4386)
   t55 = (v4404 ^ v4402)
   t56 = (v4406 * v4402)
   t57 = (v4417 >> 0x3c)
   t58 = (v4426 >> 0x20)
   t59 = (v4428 >> (zext<64>(extract<7:0>(v4419)) & 0x3f))
   t60 = (v4435 ^ v4413)
   t61 = (v4442 * v4402)
   t62 = (v4449 ^ v4382)
   t63 = (v4460 ^ v4453)
   t64 = (v4471 ^ v4469)
   t65 = (v4473 * v4469)
   t66 = (v4484 >> 0x3c)
   t67 = (v4493 >> 0x20)
   t68 = (v4495 >> (zext<64>(extract<7:0>(v4486)) & 0x3f))
   t69 = (v4462 | v4395)
   t70 = (v4502 ^ v4480)
   t71 = (v4516 * v4469)
   t72 = (v4523 ^ v4382)
   t73 = (v4534 ^ v4527)
   t74 = (v4536 | v4509)
   t75 = concat(0x0, ((v4568 == 1) ? 0x1 : 0x0))
   t76 = (v4576 ^ v4574)
   t77 = (v4578 * v4574)
   t78 = (v4589 >> 0x3c)
   t79 = (v4598 >> 0x20)
   t80 = (v4600 >> (zext<64>(extract<7:0>(v4591)) & 0x3f))
   t81 = (v4616 ^ v4614)
   t82 = (v4618 * v4614)
   t83 = (v4629 >> 0x3c)
   t84 = (v4638 >> 0x20)
   t85 = (v4640 >> (zext<64>(extract<7:0>(v4631)) & 0x3f))
   t86 = (v4607 ^ v4585)
   t87 = (v4654 * v4574)
   t88 = (v4647 ^ v4625)
   t89 = (v4665 * v4614)
   t90 = (v4661 ^ v4672)
   t91 = concat(0x0, ((v4727 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v4731)
   t93 = (v4754 ^ v4741)
   t94 = (v4756 * v4741)
   t95 = (v4767 >> 0x3c)
   t96 = (v4776 >> 0x20)
   t97 = (v4778 >> (zext<64>(extract<7:0>(v4769)) & 0x3f))
   t98 = (v4785 ^ v4763)
   t99 = (v4792 * v4741)
  t100 = (v4799 ^ v4672)
  t101 = concat(0x0, ((v4825 == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v4829)
  t103 = (v4572 ^ v4839)
  t104 = (v4841 * v4839)
  t105 = (v4852 >> 0x3c)
  t106 = (v4861 >> 0x20)
  t107 = (v4863 >> (zext<64>(extract<7:0>(v4854)) & 0x3f))
  t108 = (v4870 ^ v4848)
  t109 = (v4877 * v4839)
  t110 = (v4884 ^ v4672)
  t111 = zext<?>(v4897)
  t112 = concat(0x0, ((v4920 == 1) ? 0x1 : 0x0))
  t113 = (v4940 | v4933)
  t114 = (v4949 | v4942)
  t115 = zext<?>(v4958)
  t116 = zext<?>(v4966)
  t117 = (v5087 * v5069)
  t118 = (v5093 + v5089)
  t119 = (v5095 * v2051)
  t120 = (v5200 ^ v5292)
  t121 = (v5296 * v5292)
  t122 = (v5307 >> 0x3c)
  t123 = (v5316 >> 0x20)
  t124 = (v5318 >> (zext<64>(extract<7:0>(v5309)) & 0x3f))
  t125 = (v5325 ^ v5303)
  t126 = (v5341 ^ v5339)
  t127 = (v5345 * v5339)
  t128 = (v5356 >> 0x3c)
  t129 = (v5365 >> 0x20)
  t130 = (v5367 >> (zext<64>(extract<7:0>(v5358)) & 0x3f))
  t131 = (v5332 * v5292)
  t132 = (v5374 ^ v5352)
  t133 = (v5385 * v5339)
  t134 = (v5398 ^ v5396)
  t135 = (v5400 * v5396)
  t136 = (v5411 >> 0x3c)
  t137 = (v5420 >> 0x20)
  t138 = (v5422 >> (zext<64>(extract<7:0>(v5413)) & 0x3f))
  t139 = (v5429 ^ v5407)
  t140 = (v5436 * v5396)
  t141 = (v5392 ^ v5381)
  t142 = (v5465 + v5447)
  t143 = (v5443 ^ v5381)
  t144 = concat(0x0, ((v5504 == 0) ? 0x1 : 0x0))
  t145 = concat(0x0, ((v5504 == 1) ? 0x1 : 0x0))
  t146 = (v5530 ^ v5528)
  t147 = (v5543 * v5528)
  t148 = (v5554 >> 0x3c)
  t149 = (v5563 >> 0x20)
  t150 = (v5565 >> (zext<64>(extract<7:0>(v5556)) & 0x3f))
  t151 = (v5572 ^ v5550)
  t152 = (v5579 * v5528)
  t153 = (v5586 ^ v5381)
  t154 = concat(0x0, ((v5619 == 0) ? 0x1 : 0x0))
  t155 = concat(0x0, ((v5619 == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v5636)
  t157 = (v5648 ^ v5646)
  t158 = (v5650 * v5646)
  t159 = (v5661 >> 0x3c)
  t160 = (v5670 >> 0x20)
  t161 = (v5672 >> (zext<64>(extract<7:0>(v5663)) & 0x3f))
  t162 = (v5679 ^ v5657)
  t163 = (v5686 * v5646)
  t164 = (v5693 ^ v5381)
  t165 = zext<?>(v5706)
  t166 = concat(0x0, ((v5736 == 0) ? 0x1 : 0x0))
  t167 = concat(0x0, ((v5736 == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v5753)
  t169 = zext<?>(v5763)
  t170 = zext<?>(v5768)
  t171 = zext<?>(v5776)
  t172 = zext<?>(v5779)
  t173 = zext<?>(v5787)
  t174 = (v5810 ^ v5808)
  t175 = (v5812 * v5808)
  t176 = (v5823 >> 0x3c)
  t177 = (v5832 >> 0x20)
  t178 = (v5834 >> (zext<64>(extract<7:0>(v5825)) & 0x3f))
  t179 = (v5841 ^ v5819)
  t180 = (v5848 * v5808)
  t181 = (v5855 ^ v3887)
  t182 = zext<?>(v5879)
  t183 = (v5467 * v5880)
  t184 = (v5911 - v5898)
  t185 = (v5921 + v5898)
  t186 = (v5866 - v5936)
  t187 = (v5952 + v5944)
  t188 = (v5954 * v5795)
  t189 = (v5962 + v5936)
  t190 = (v4267 ^ v5974)
  t191 = (v5976 * v5974)
  t192 = (v5987 >> 0x3c)
  t193 = (v5996 >> 0x20)
  t194 = (v5998 >> (zext<64>(extract<7:0>(v5989)) & 0x3f))
  t195 = (v6005 ^ v5983)
  t196 = (v6012 * v5974)
  t197 = (v6019 ^ v4382)
  t198 = (v6030 - v5966)
  t199 = (v6023 - v5966)
  t200 = (v6102 + v6052)
  t201 = (v6155 - v5966)
  t202 = (v6181 - v6147)
  t203 = (v6203 + v6195)
  t204 = (v6147 + v5120)
  t205 = (v6221 + v6233)
  t206 = (v6264 - v6266)
  t207 = (v6280 * v6266)
  t208 = (v6282 - v6276)
  t209 = (v6286 * v5788)
  t210 = (v6294 + v6276)
  t211 = (v6298 + v6266)
  t212 = -(v6298)
  t213 = (v6547 - v6266)
  t214 = (v6643 * v5146)
  t215 = (v6649 * v5146)
  t216 = (v6657 * v6655)
  t217 = (v6659 + v6645)
  t218 = (v6651 * v6641)
  t219 = (v6675 * v5146)
  t220 = (v5146 * v6655)
  t221 = (v6677 + v5161)
  t222 = (v6685 + v6671)
  t223 = (v6681 + v6671)
  t224 = (v6825 | v5621)
  t225 = (v6836 | v6834)
  t226 = (v6827 | v6838)
  t227 = (v6854 * v6856)
  t228 = (v6845 | v6862)
  t229 = (v6871 * v6856)
  t230 = (v6879 * v6877)
  t231 = (v6881 + v6858)
  t232 = (v6873 * v6852)
  t233 = (v6897 * v6856)
  t234 = (v6899 + v6893)
  t235 = (v6877 * v6856)
  t236 = (v6935 * v6856)
  t237 = (v6931 + v6923)
  t238 = (v6937 + v6923)
  t239 = (v7002 * v7004)
  t240 = (v7010 * v7004)
  t241 = (v7018 * v7016)
  t242 = (v7020 + v7006)
  t243 = (v7012 * v7000)
  t244 = (v7036 * v7004)
  t245 = (v7004 * v7016)
  t246 = (v7038 + v7032)
  t247 = (v7042 + v7032)
  t248 = (v7107 * v7109)
  t249 = (v7115 + v7111)
  t250 = (v7117 * v2794)
  t251 = (v7157 * v7165)
  t252 = (v7182 * v7165)
  t253 = (v7254 * v6862)
  t254 = (v7238 + v7256)
  t255 = (v7274 - v7256)
  t256 = (v7246 - v7256)
  t257 = (v7341 * v7109)
  t258 = (v7347 + v7343)
  t259 = (v7349 * v5161)
  t260 = (v7376 * v7378)
  t261 = (v7384 * v7378)
  t262 = (v7392 * v7390)
  t263 = (v7394 + v7380)
  t264 = (v7386 * v7374)
  t265 = (v7410 * v7378)
  t266 = (v7378 * v7390)
  t267 = (v7412 + v7406)
  t268 = (v7416 + v7406)
  t269 = (v7481 * v7483)
  t270 = (v6864 * v7483)
  t271 = (v7495 * v7493)
  t272 = (v7497 + v7485)
  t273 = (v7489 * v7479)
  t274 = (v7513 * v7483)
  t275 = (v7515 + v7509)
  t276 = (v7483 * v7493)
  t277 = (v7531 + v7509)
  t278 = (v7584 + v7184)
  t279 = (v7184 - v7594)
  t280 = (v7617 + v7609)
  t281 = (v7619 * v6862)
  t282 = (v6862 * v7642)
  t283 = (v7648 * v7644)
  t284 = (v7654 * v7644)
  t285 = (v7679 - v7642)
  t286 = (v7650 + v7642)
  t287 = (v7642 & 0xffffffffffff0000)
  t288 = (v7704 + v7697)
  t289 = (v7706 + v7681)
  t290 = (v7861 + v5447)
  t291 = (v7879 + v5859)
  t292 = zext<?>(v7949)
  t293 = zext<?>(v7956)
  t294 = concat(extract<63:8>(v7952), (((v4182 == 1) ? 0x1 : 0x0) & v4236))
  t295 = concat(0x0, (0x1 & (((v4182 == 1) ? 0x1 : 0x0) & v4236)))
  t296 = zext<?>(v7997)
  t297 = concat(extract<63:8>(v8000), (((v5619 == 1) ? 0x1 : 0x0) & v5525))
  t298 = zext<?>(v8010)
  t299 = zext<?>(v8013)
  t300 = zext<?>(v8021)
  t301 = zext<?>(v8024)
  t302 = zext<?>(v8033)
  t303 = zext<?>(v8038)
  t304 = zext<?>(v8048)
  t305 = zext<?>(v8051)
  t306 = zext<?>(v8059)
  t307 = zext<?>(v8062)
  t308 = zext<?>(v8071)
  t309 = zext<?>(v8076)
  t310 = zext<?>(v8087)
  t311 = zext<?>(v8096)
  t312 = zext<?>(v8099)
  t313 = zext<?>(v8108)
  t314 = zext<?>(v8139)
  t315 = zext<?>(v8144)
  t316 = concat(extract<63:8>(v8142), (((v4920 == 1) ? 0x1 : 0x0) & ((v4727 == 1) ? 0x1 : 0x0)))
  t317 = zext<?>(v8154)
  t318 = zext<?>(v8162)
  t319 = zext<?>(v8165)
  t320 = concat(extract<63:8>(v8163), (((v4825 == 1) ? 0x1 : 0x0) & (((v4920 == 1) ? 0x1 : 0x0) & ((v4727 == 1) ? 0x1 : 0x0))))
  t321 = concat(0x0, (0x1 | (((v4825 == 1) ? 0x1 : 0x0) & (((v4920 == 1) ? 0x1 : 0x0) & ((v4727 == 1) ? 0x1 : 0x0)))))
  t322 = zext<?>(v8188)
  t323 = zext<?>(v8226)
  t324 = zext<?>(v8229)
  t325 = zext<?>(v8237)
  t326 = zext<?>(v8246)
  t327 = zext<?>(v8251)
  t328 = zext<?>(v8260)
  t329 = zext<?>(v8263)
  t330 = zext<?>(v8271)
  t331 = zext<?>(v8280)
  t332 = zext<?>(v8287)
  t333 = zext<?>(v8296)
  t334 = zext<?>(v8318)
  t335 = zext<?>(v8327)
  t336 = zext<?>(v8336)
  t337 = zext<?>(v8378)
  t338 = zext<?>(v8381)
  t339 = zext<?>(v8389)
  t340 = (v7869 >> 0x20)
  t341 = zext<?>(v8411)
  t342 = zext<?>(v8420)
  t343 = zext<?>(v8425)
  t344 = zext<?>(v8434)
  t345 = zext<?>(v8437)
  t346 = zext<?>(v8445)
  t347 = (v7887 >> 0x20)
  t348 = zext<?>(v8460)
  t349 = zext<?>(v8469)
  t350 = zext<?>(v8498)
  t351 = zext<?>(v8507)
  t352 = zext<?>(v8520)
  t353 = zext<?>(v8542)
  t354 = zext<?>(v8551)
  t355 = zext<?>(v8560)
  t356 = (v7609 - v8618)
  t357 = (v8628 + v8620)
  t358 = (v8650 + v8642)
  t359 = (v8672 + v8664)
  t360 = (v8686 + v8694)
  t361 = (v8708 + v8474)
  t362 = (v8710 + v7594)
  t363 = (v8718 + v8618)
  t364 = (v8766 + v8758)
  t365 = (v8768 + v6243)
  t366 = extract<63:56>(v2048)
  t367 = extract<55:48>(v2048)
  t368 = extract<47:40>(v2048)
  t369 = extract<39:32>(v2048)
  t370 = extract<31:24>(v2048)
  t371 = extract<23:16>(v2048)
  t372 = extract<15:8>(v2048)
  t373 = extract<63:56>(v2050)
  t374 = extract<55:48>(v2050)
  t375 = extract<47:40>(v2050)
  t376 = extract<39:32>(v2050)
  t377 = extract<31:24>(v2050)
  t378 = extract<23:16>(v2050)
  t379 = extract<15:8>(v2050)
  t380 = extract<63:56>(v2054)
  t381 = extract<55:48>(v2054)
  t382 = extract<47:40>(v2054)
  t383 = extract<39:32>(v2054)
  t384 = extract<31:24>(v2054)
  t385 = extract<23:16>(v2054)
  t386 = extract<15:8>(v2054)
  t387 = extract<63:56>(v2058)
  t388 = extract<55:48>(v2058)
  t389 = extract<47:40>(v2058)
  t390 = extract<39:32>(v2058)
  t391 = extract<31:24>(v2058)
  t392 = extract<23:16>(v2058)
  t393 = extract<15:8>(v2058)
  t394 = extract<63:56>(v2056)
  t395 = extract<55:48>(v2056)
  t396 = extract<47:40>(v2056)
  t397 = extract<39:32>(v2056)
  t398 = extract<31:24>(v2056)
  t399 = extract<23:16>(v2056)
  t400 = extract<15:8>(v2056)
  t401 = extract<63:56>(v2051)
  t402 = extract<55:48>(v2051)
  t403 = extract<47:40>(v2051)
  t404 = extract<39:32>(v2051)
  t405 = extract<31:24>(v2051)
  t406 = extract<23:16>(v2051)
  t407 = extract<15:8>(v2051)
  t408 = extract<63:56>(v2053)
  t409 = extract<55:48>(v2053)
  t410 = extract<47:40>(v2053)
  t411 = extract<39:32>(v2053)
  t412 = extract<31:24>(v2053)
  t413 = extract<23:16>(v2053)
  t414 = extract<15:8>(v2053)
  t415 = extract<63:56>(v2055)
  t416 = extract<55:48>(v2055)
  t417 = extract<47:40>(v2055)
  t418 = extract<39:32>(v2055)
  t419 = extract<31:24>(v2055)
  t420 = extract<23:16>(v2055)
  t421 = extract<15:8>(v2055)
  t422 = extract<63:56>(v2057)
  t423 = extract<55:48>(v2057)
  t424 = extract<47:40>(v2057)
  t425 = extract<39:32>(v2057)
  t426 = extract<31:24>(v2057)
  t427 = extract<23:16>(v2057)
  t428 = extract<15:8>(v2057)
  t429 = extract<63:56>(v2403)
  t430 = extract<55:48>(v2403)
  t431 = extract<47:40>(v2403)
  t432 = extract<39:32>(v2403)
  t433 = extract<31:24>(v2403)
  t434 = extract<23:16>(v2403)
  t435 = extract<15:8>(v2403)
  t436 = extract<63:56>(v2059)
  t437 = extract<55:48>(v2059)
  t438 = extract<47:40>(v2059)
  t439 = extract<39:32>(v2059)
  t440 = extract<31:24>(v2059)
  t441 = extract<23:16>(v2059)
  t442 = extract<15:8>(v2059)
  t443 = extract<63:56>(v2049)
  t444 = extract<55:48>(v2049)
  t445 = extract<47:40>(v2049)
  t446 = extract<39:32>(v2049)
  t447 = extract<31:24>(v2049)
  t448 = extract<23:16>(v2049)
  t449 = extract<15:8>(v2049)
  t450 = extract<63:56>(v3895)
  t451 = extract<55:48>(v3895)
  t452 = extract<47:40>(v3895)
  t453 = extract<39:32>(v3895)
  t454 = extract<31:24>(v3895)
  t455 = extract<23:16>(v3895)
  t456 = extract<15:8>(v3895)
  t457 = extract<63:56>(v3887)
  t458 = extract<55:48>(v3887)
  t459 = extract<47:40>(v3887)
  t460 = extract<39:32>(v3887)
  t461 = extract<31:24>(v3887)
  t462 = extract<23:16>(v3887)
  t463 = extract<15:8>(v3887)
  t464 = (v4107 - v4114)
  t465 = ((v4136 == 1) ? 0x1 : 0x0)
  t466 = extract<31:0>(v4138)
  t467 = (v4100 - v4160)
  t468 = ((v4182 == 1) ? 0x1 : 0x0)
  t469 = extract<31:0>(v4184)
  t470 = (v4093 - v4206)
  t471 = ((v4228 == 1) ? 0x1 : 0x0)
  t472 = extract<31:0>(v4230)
  t473 = extract<63:56>(v4252)
  t474 = extract<55:48>(v4252)
  t475 = extract<47:40>(v4252)
  t476 = extract<39:32>(v4252)
  t477 = extract<31:24>(v4252)
  t478 = extract<23:16>(v4252)
  t479 = extract<15:8>(v4252)
  t480 = (v4705 - v4712)
  t481 = extract<31:0>(v4729)
  t482 = ((v4727 == 1) ? 0x1 : 0x0)
  t483 = extract<63:56>(v4572)
  t484 = extract<55:48>(v4572)
  t485 = extract<47:40>(v4572)
  t486 = extract<39:32>(v4572)
  t487 = extract<31:24>(v4572)
  t488 = extract<23:16>(v4572)
  t489 = extract<15:8>(v4572)
  t490 = (v4803 - v4810)
  t491 = extract<31:0>(v4827)
  t492 = ((v4825 == 1) ? 0x1 : 0x0)
  t493 = (v4829 & v4731)
  t494 = (v4888 - v4905)
  t495 = ((v4920 == 1) ? 0x1 : 0x0)
  t496 = extract<31:0>(v4922)
  t497 = (v4897 & extract<31:0>(v4922))
  t498 = (v4958 | 0x1)
  t499 = extract<63:56>(v5016)
  t500 = extract<55:48>(v5016)
  t501 = extract<47:40>(v5016)
  t502 = extract<39:32>(v5016)
  t503 = extract<31:24>(v5016)
  t504 = extract<23:16>(v5016)
  t505 = extract<15:8>(v5016)
  t506 = extract<63:56>(v5069)
  t507 = extract<55:48>(v5069)
  t508 = extract<47:40>(v5069)
  t509 = extract<39:32>(v5069)
  t510 = extract<31:24>(v5069)
  t511 = extract<23:16>(v5069)
  t512 = extract<15:8>(v5069)
  t513 = extract<63:56>(v5105)
  t514 = extract<55:48>(v5105)
  t515 = extract<47:40>(v5105)
  t516 = extract<39:32>(v5105)
  t517 = extract<31:24>(v5105)
  t518 = extract<23:16>(v5105)
  t519 = extract<15:8>(v5105)
  t520 = extract<63:56>(v5133)
  t521 = extract<55:48>(v5133)
  t522 = extract<47:40>(v5133)
  t523 = extract<39:32>(v5133)
  t524 = extract<31:24>(v5133)
  t525 = extract<23:16>(v5133)
  t526 = extract<15:8>(v5133)
  t527 = extract<63:56>(v5161)
  t528 = extract<55:48>(v5161)
  t529 = extract<47:40>(v5161)
  t530 = extract<39:32>(v5161)
  t531 = extract<31:24>(v5161)
  t532 = extract<23:16>(v5161)
  t533 = extract<15:8>(v5161)
  t534 = extract<63:56>(v5174)
  t535 = extract<55:48>(v5174)
  t536 = extract<47:40>(v5174)
  t537 = extract<39:32>(v5174)
  t538 = extract<31:24>(v5174)
  t539 = extract<23:16>(v5174)
  t540 = extract<15:8>(v5174)
  t541 = extract<63:56>(v5187)
  t542 = extract<55:48>(v5187)
  t543 = extract<47:40>(v5187)
  t544 = extract<39:32>(v5187)
  t545 = extract<31:24>(v5187)
  t546 = extract<23:16>(v5187)
  t547 = extract<15:8>(v5187)
  t548 = extract<63:56>(v5447)
  t549 = extract<55:48>(v5447)
  t550 = extract<47:40>(v5447)
  t551 = extract<39:32>(v5447)
  t552 = extract<31:24>(v5447)
  t553 = extract<23:16>(v5447)
  t554 = extract<15:8>(v5447)
  t555 = (v5475 - v5482)
  t556 = extract<31:0>(v5519)
  t557 = extract<63:56>(v5343)
  t558 = extract<55:48>(v5343)
  t559 = extract<47:40>(v5343)
  t560 = extract<39:32>(v5343)
  t561 = extract<31:24>(v5343)
  t562 = extract<23:16>(v5343)
  t563 = extract<15:8>(v5343)
  t564 = (v5590 - v5597)
  t565 = extract<31:0>(v5634)
  t566 = (v5636 & extract<31:0>(v5519))
  t567 = (v5697 - v5714)
  t568 = extract<31:0>(v5751)
  t569 = (v5763 & 0x1)
  t570 = (v5776 & extract<31:0>(v4138))
  t571 = (v5779 & v5768)
  t572 = extract<63:56>(v5788)
  t573 = extract<55:48>(v5788)
  t574 = extract<47:40>(v5788)
  t575 = extract<39:32>(v5788)
  t576 = extract<31:24>(v5787)
  t577 = extract<23:16>(v5787)
  t578 = extract<15:8>(v5787)
  t579 = extract<63:56>(v5859)
  t580 = extract<55:48>(v5859)
  t581 = extract<47:40>(v5859)
  t582 = extract<39:32>(v5859)
  t583 = extract<31:24>(v5859)
  t584 = extract<23:16>(v5859)
  t585 = extract<15:8>(v5859)
  t586 = (v5706 & v5753)
  t587 = extract<63:56>(v5880)
  t588 = extract<55:48>(v5880)
  t589 = extract<47:40>(v5880)
  t590 = extract<39:32>(v5880)
  t591 = extract<31:24>(v5879)
  t592 = extract<23:16>(v5879)
  t593 = extract<15:8>(v5879)
  t594 = extract<63:56>(v6243)
  t595 = extract<55:48>(v6243)
  t596 = extract<47:40>(v6243)
  t597 = extract<39:32>(v6243)
  t598 = extract<31:24>(v6243)
  t599 = extract<23:16>(v6243)
  t600 = extract<15:8>(v6243)
  t601 = extract<63:56>(v6251)
  t602 = extract<55:48>(v6251)
  t603 = extract<47:40>(v6251)
  t604 = extract<39:32>(v6251)
  t605 = extract<31:24>(v6251)
  t606 = extract<23:16>(v6251)
  t607 = extract<15:8>(v6251)
  t608 = extract<63:56>(v6607)
  t609 = extract<55:48>(v6607)
  t610 = extract<47:40>(v6607)
  t611 = extract<39:32>(v6607)
  t612 = extract<31:24>(v6607)
  t613 = extract<23:16>(v6607)
  t614 = extract<15:8>(v6607)
  t615 = extract<63:56>(v6733)
  t616 = extract<55:48>(v6733)
  t617 = extract<47:40>(v6733)
  t618 = extract<39:32>(v6733)
  t619 = extract<31:24>(v6733)
  t620 = extract<23:16>(v6733)
  t621 = extract<15:8>(v6733)
  t622 = extract<63:56>(v6981)
  t623 = extract<55:48>(v6981)
  t624 = extract<47:40>(v6981)
  t625 = extract<39:32>(v6981)
  t626 = extract<31:24>(v6981)
  t627 = extract<23:16>(v6981)
  t628 = extract<15:8>(v6981)
  t629 = extract<63:56>(v7088)
  t630 = extract<55:48>(v7088)
  t631 = extract<47:40>(v7088)
  t632 = extract<39:32>(v7088)
  t633 = extract<31:24>(v7088)
  t634 = extract<23:16>(v7088)
  t635 = extract<15:8>(v7088)
  t636 = extract<63:56>(v7125)
  t637 = extract<55:48>(v7125)
  t638 = extract<47:40>(v7125)
  t639 = extract<39:32>(v7125)
  t640 = extract<31:24>(v7125)
  t641 = extract<23:16>(v7125)
  t642 = extract<15:8>(v7125)
  t643 = extract<63:56>(v7142)
  t644 = extract<55:48>(v7142)
  t645 = extract<47:40>(v7142)
  t646 = extract<39:32>(v7142)
  t647 = extract<31:24>(v7142)
  t648 = extract<23:16>(v7142)
  t649 = extract<15:8>(v7142)
  t650 = extract<63:56>(v7167)
  t651 = extract<55:48>(v7167)
  t652 = extract<47:40>(v7167)
  t653 = extract<39:32>(v7167)
  t654 = extract<31:24>(v7167)
  t655 = extract<23:16>(v7167)
  t656 = extract<15:8>(v7167)
  t657 = extract<63:56>(v7322)
  t658 = extract<55:48>(v7322)
  t659 = extract<47:40>(v7322)
  t660 = extract<39:32>(v7322)
  t661 = extract<31:24>(v7322)
  t662 = extract<23:16>(v7322)
  t663 = extract<15:8>(v7322)
  t664 = extract<63:56>(v7357)
  t665 = extract<55:48>(v7357)
  t666 = extract<47:40>(v7357)
  t667 = extract<39:32>(v7357)
  t668 = extract<31:24>(v7357)
  t669 = extract<23:16>(v7357)
  t670 = extract<15:8>(v7357)
  t671 = extract<63:56>(v7460)
  t672 = extract<55:48>(v7460)
  t673 = extract<47:40>(v7460)
  t674 = extract<39:32>(v7460)
  t675 = extract<31:24>(v7460)
  t676 = extract<23:16>(v7460)
  t677 = extract<15:8>(v7460)
  t678 = extract<63:56>(v7563)
  t679 = extract<55:48>(v7563)
  t680 = extract<47:40>(v7563)
  t681 = extract<39:32>(v7563)
  t682 = extract<31:24>(v7563)
  t683 = extract<23:16>(v7563)
  t684 = extract<15:8>(v7563)
  t685 = extract<63:56>(v7594)
  t686 = extract<55:48>(v7594)
  t687 = extract<47:40>(v7594)
  t688 = extract<39:32>(v7594)
  t689 = extract<31:24>(v7594)
  t690 = extract<23:16>(v7594)
  t691 = extract<15:8>(v7594)
  t692 = extract<63:56>(v7627)
  t693 = extract<55:48>(v7627)
  t694 = extract<47:40>(v7627)
  t695 = extract<39:32>(v7627)
  t696 = extract<31:24>(v7627)
  t697 = extract<23:16>(v7627)
  t698 = extract<15:8>(v7627)
  t699 = extract<63:56>(v7838)
  t700 = extract<55:48>(v7838)
  t701 = extract<47:40>(v7838)
  t702 = extract<39:32>(v7838)
  t703 = extract<31:24>(v7838)
  t704 = extract<23:16>(v7838)
  t705 = extract<15:8>(v7838)
  t706 = (v7949 & 0x1)
  t707 = extract<31:24>(v7956)
  t708 = extract<23:16>(v7956)
  t709 = extract<15:8>(v7956)
  t710 = extract<7:0>(v7956)
  t711 = (((v5619 == 1) ? 0x1 : 0x0) & v5525)
  t712 = zext<?>(v8009)
  t713 = (v8010 & extract<31:0>(v5751))
  t714 = extract<31:0>(v7869)
  t715 = (v8021 - 0xb8b91ea5)
  t716 = (v8024 * v8013)
  t717 = (v8033 + 0xb8b91ea5)
  t718 = (0x1 & (((v4182 == 1) ? 0x1 : 0x0) & v4236))
  t719 = zext<?>(v8047)
  t720 = (v8048 & extract<31:0>(v4138))
  t721 = extract<31:0>(v7887)
  t722 = (v8059 - v8038)
  t723 = (v8062 * v8051)
  t724 = (0xd701958 - v8038)
  t725 = (0xf4d45819 - v8038)
  t726 = extract<31:0>((v8072 + v8039))
  t727 = (v8076 - v8071)
  t728 = (v8087 - v8071)
  t729 = (v8144 & v8139)
  t730 = (v8154 & v8162)
  t731 = (0x1 | (((v4825 == 1) ? 0x1 : 0x0) & (((v4920 == 1) ? 0x1 : 0x0) & ((v4727 == 1) ? 0x1 : 0x0))))
  t732 = zext<?>(v8187)
  t733 = extract<15:8>((v8072 + v8039))
  t734 = extract<15:0>((v8072 + v8039))
  t735 = (v8226 >> 0x10)
  t736 = (v8229 - 0xb8b9)
  t737 = (v8237 * v8013)
  t738 = (v8246 + 0xb8b9)
  t739 = (v8260 >> 0x10)
  t740 = (v8263 - v8251)
  t741 = (v8271 * v8051)
  t742 = -(v8251)
  t743 = (v8287 - v8280)
  t744 = (0xf4d4 - v8251)
  t745 = (v8251 + v8280)
  t746 = (v8318 - v8280)
  t747 = extract<15:8>(v8327)
  t748 = extract<7:0>(v8327)
  t749 = extract<15:0>(v8327)
  t750 = (v8378 & extract<31:0>(v5751))
  t751 = (v8381 & extract<31:0>(v5634))
  t752 = (extract<31:0>(v8404) - 0x736d0d50)
  t753 = (v8411 * v8389)
  t754 = (v8420 + 0x736d0d50)
  t755 = (v8434 & extract<31:0>(v4230))
  t756 = (v8437 & v7956)
  t757 = (extract<31:0>(v8453) - v8425)
  t758 = (v8460 * v8445)
  t759 = (0x4043e91b - v8425)
  t760 = (v8498 - v8469)
  t761 = (v8165 | 0x1)
  t762 = (0xdfda3441 - v8425)
  t763 = (v8425 + v8469)
  t764 = (v8542 - v8469)
  t765 = extract<31:24>(v8551)
  t766 = extract<23:16>(v8551)
  t767 = extract<15:8>(v8551)
  t768 = extract<7:0>(v8551)
  t769 = extract<7:0>(v8844)
  t770 = (0x2 * extract<7:0>(v8844))
  t771 = (0x3 * extract<7:0>(v8844))
  t772 = (0x4 * extract<7:0>(v8844))
  t773 = (0x5 * extract<7:0>(v8844))
  t774 = (0x6 * extract<7:0>(v8844))
  t775 = (0x7 * extract<7:0>(v8844))
  t776 = (0x8 * extract<7:0>(v8844))
  t777 = (0x9 * extract<7:0>(v8844))
  t778 = (0xa * extract<7:0>(v8844))
  t779 = (0xb * extract<7:0>(v8844))
  t780 = (0xc * extract<7:0>(v8844))
  t781 = (0xd * extract<7:0>(v8844))
  t782 = (0xe * extract<7:0>(v8844))
  t783 = (0xf * extract<7:0>(v8844))
  t784 = (0x10 * extract<7:0>(v8844))
  t785 = (0x11 * extract<7:0>(v8844))
  t786 = (0x12 * extract<7:0>(v8844))
  t787 = (0x13 * extract<7:0>(v8844))
  t788 = (0x14 * extract<7:0>(v8844))
  t789 = (0x15 * extract<7:0>(v8844))
  t790 = (0x16 * extract<7:0>(v8844))
  t791 = (0x17 * extract<7:0>(v8844))
  t792 = (0x18 * extract<7:0>(v8844))
  t793 = (0x19 * extract<7:0>(v8844))
  t794 = (0x1a * extract<7:0>(v8844))
  t795 = (0x1b * extract<7:0>(v8844))
  t796 = (0x1c * extract<7:0>(v8844))
  t797 = (0x1d * extract<7:0>(v8844))
  t798 = (0x1e * extract<7:0>(v8844))
  t799 = (0x1f * extract<7:0>(v8844))
  t800 = (0x20 * extract<7:0>(v8844))
  t801 = (0x21 * extract<7:0>(v8844))
  t802 = (0x22 * extract<7:0>(v8844))
  t803 = (0x23 * extract<7:0>(v8844))
  t804 = (0x24 * extract<7:0>(v8844))
  t805 = (0x25 * extract<7:0>(v8844))
  t806 = (0x26 * extract<7:0>(v8844))
  t807 = (0x27 * extract<7:0>(v8844))
  t808 = (0x28 * extract<7:0>(v8844))
  t809 = (0x29 * extract<7:0>(v8844))
  t810 = (0x2a * extract<7:0>(v8844))
  t811 = (0x2b * extract<7:0>(v8844))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140196e58: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14294adca: mov rbp, rsp
    rbp = v2770;

    // 0x14294add4: mov r13, r12
    r13 = v2673;

    // 0x14294add7: mov r12, qword ptr [r12 + 0xa8]
    r12 = v2315;

    // 0x14294addf: mov rdx, qword ptr [r13 + 0x198]
    rdx = v2731;

    // 0x14294ae01: mov rax, rcx
    rax = v2809;

    // 0x14294ae80: mov rsi, rdx
    rsi = v2796;

    // 0x14294aecf: mov r11, qword ptr [r13 + 0xf0]
    r11 = v2406;

    // 0x14294aee0: mov r8, r11
    r8 = v3066;

    // 0x14294aee3: xor r8, rdi
    r8 = v3068;

    // 0x14294aeea: mov rcx, r8
    rcx = v3079;

    // 0x14294aef1: mov r9, r8
    r9 = v3079;

    // 0x14294aefe: mov rbx, r9
    rbx = v3108;

    // 0x14294af0b: mov r9, r11
    r9 = v3066;

    // 0x14294af0e: xor r9, r8
    r9 = v3117;

    // 0x14294af15: mov rcx, r9
    rcx = v3128;

    // 0x14294af1c: mov r10, r9
    r10 = v3128;

    // 0x14294af5a: mov r8, r11
    r8 = v3066;

    // 0x14294af5d: xor r8, rdi
    r8 = v3207;

    // 0x14294af64: mov rcx, r8
    rcx = v3218;

    // 0x14294af6b: mov r9, r8
    r9 = v3218;

    // 0x14294af7f: mov r15, rbx
    r15 = v3157;

    // 0x14294afae: mov r8, r11
    r8 = v3066;

    // 0x14294afb1: xor r8, rdi
    r8 = v3306;

    // 0x14294afb8: mov rcx, r8
    rcx = v3317;

    // 0x14294afbf: mov r9, r8
    r9 = v3317;

    // 0x14294aff2: sub rdx, rax
    rdx = v3392;

    // 0x14294b011: imul rsi, rcx
    rsi = v3058;

    // 0x14294b01b: add r14, rax
    r14 = v3457;

    // 0x14294b01e: mov r8, r14
    r8 = v3465;

    // 0x14294b021: mov r14, qword ptr [rbp - 0x78]
    r14 = v3005;

    // 0x14294b029: mov rsi, r11
    rsi = v3066;

    // 0x14294b03a: mov rax, rsi
    rax = v3483;

    // 0x14294b040: mov rcx, rax
    rcx = v3494;

    // 0x14294b043: add r8, rdi
    r8 = v3473;

    // 0x14294b07e: add rax, rcx
    rax = v3499;

    // 0x14294b086: mov r8, rax
    r8 = v3584;

    // 0x14294b09a: mov rdx, rax
    rdx = v3584;

    // 0x14294b0a8: add rsi, rsi
    rsi = v3636;

    // 0x14294b0b8: add rsi, rax
    rsi = v3584;

    // 0x14294b0fe: mov rcx, qword ptr [r13 + 0xc0]
    rcx = v2390;

    // 0x14294b112: mov r10, r8
    r10 = v3768;

    // 0x14294b11c: mov rcx, qword ptr [r13 + 0x158]
    rcx = v2059;

    // 0x14294b12d: mov rsi, rcx
    rsi = v3826;

    // 0x14294b130: mov r8, rcx
    r8 = v3826;

    // 0x14294b133: xor rsi, rdx
    rsi = t1;

    // 0x14294b136: imul rsi, rdx
    rsi = t2;

    // 0x14294b13a: mov rcx, rsi
    rcx = v3841;

    // 0x14294b13d: shr rcx, 0x3c
    rcx = t3;

    // 0x14294b141: mov r11, rsi
    r11 = v3841;

    // 0x14294b144: shr r11, 0x20
    r11 = t4;

    // 0x14294b148: shr r11, cl
    r11 = t5;

    // 0x14294b158: xor r11, rsi
    r11 = t6;

    // 0x14294b15b: imul r11, rdx
    r11 = t7;

    // 0x14294b169: mov rdi, r8
    rdi = v3832;

    // 0x14294b16c: mov rdx, r8
    rdx = v3832;

    // 0x14294b16f: xor rdi, rsi
    rdi = t8;

    // 0x14294b172: imul rdi, rsi
    rdi = t9;

    // 0x14294b176: mov rcx, rdi
    rcx = v3904;

    // 0x14294b179: shr rcx, 0x3c
    rcx = t10;

    // 0x14294b17d: mov rax, rdi
    rax = v3904;

    // 0x14294b180: shr rax, 0x20
    rax = t11;

    // 0x14294b184: shr rax, cl
    rax = t12;

    // 0x14294b191: mov r9, rdx
    r9 = v3895;

    // 0x14294b194: mov rbx, rdx
    rbx = v3895;

    // 0x14294b19e: xor r9, r8
    r9 = t13;

    // 0x14294b1a1: imul r9, r8
    r9 = t14;

    // 0x14294b1a5: mov rcx, r9
    rcx = v3957;

    // 0x14294b1a8: shr rcx, 0x3c
    rcx = t15;

    // 0x14294b1ac: mov rdx, r9
    rdx = v3957;

    // 0x14294b1af: shr rdx, 0x20
    rdx = t16;

    // 0x14294b1b3: shr rdx, cl
    rdx = t17;

    // 0x14294b1b6: xor rax, rdi
    rax = t18;

    // 0x14294b1b9: imul rax, rsi
    rax = t19;

    // 0x14294b1bd: xor rdx, r9
    rdx = t20;

    // 0x14294b1c0: imul rdx, r8
    rdx = t21;

    // 0x14294b1ce: mov rdi, rbx
    rdi = v3937;

    // 0x14294b1d1: xor rdi, rsi
    rdi = t22;

    // 0x14294b1d4: imul rdi, rsi
    rdi = t23;

    // 0x14294b1d8: mov rcx, rdi
    rcx = v4019;

    // 0x14294b1db: shr rcx, 0x3c
    rcx = t24;

    // 0x14294b1df: mov r8, rdi
    r8 = v4019;

    // 0x14294b1e2: shr r8, 0x20
    r8 = t25;

    // 0x14294b1e6: shr r8, cl
    r8 = t26;

    // 0x14294b1e9: xor r8, rdi
    r8 = t27;

    // 0x14294b1ec: imul r8, rsi
    r8 = t28;

    // 0x14294b1f4: add r15, r10
    r15 = v3813;

    // 0x14294b202: xor rax, r11
    rax = t29;

    // 0x14294b205: xor rdx, r11
    rdx = t30;

    // 0x14294b208: xor r8, r11
    r8 = t31;

    // 0x14294b21c: sete sil
    rsi = t32;

    // 0x14294b223: setne dil
    rdi = t33;

    // 0x14294b23c: sete sil
    rsi = t34;

    // 0x14294b243: setne dil
    rdi = t35;

    // 0x14294b25c: sete dl
    rdx = t36;

    // 0x14294b262: setne sil
    rsi = t37;

    // 0x14294b26a: mov rax, qword ptr [r13 + 0x50]
    rax = v2054;

    // 0x14294b27f: imul r14, rax
    r14 = t38;

    // 0x14294b28d: mov r8, r14
    r8 = v4267;

    // 0x14294b290: xor r8, rax
    r8 = t39;

    // 0x14294b293: imul r8, rax
    r8 = t40;

    // 0x14294b297: mov rcx, r8
    rcx = v4282;

    // 0x14294b29a: shr rcx, 0x3c
    rcx = t41;

    // 0x14294b29e: mov rdx, r8
    rdx = v4282;

    // 0x14294b2a1: shr rdx, 0x20
    rdx = t42;

    // 0x14294b2a5: shr rdx, cl
    rdx = t43;

    // 0x14294b2b2: mov r15, r14
    r15 = v4267;

    // 0x14294b2b5: xor r15, rbx
    r15 = t44;

    // 0x14294b2b8: imul r15, rbx
    r15 = t45;

    // 0x14294b2bc: mov rcx, r15
    rcx = v4322;

    // 0x14294b2bf: shr rcx, 0x3c
    rcx = t46;

    // 0x14294b2c3: mov rsi, r13
    rsi = v2792;

    // 0x14294b2cd: mov r12, r15
    r12 = v4322;

    // 0x14294b2d0: shr r12, 0x20
    r12 = t47;

    // 0x14294b2d4: shr r12, cl
    r12 = t48;

    // 0x14294b2d7: xor rdx, r8
    rdx = t49;

    // 0x14294b2da: imul rdx, rax
    rdx = t50;

    // 0x14294b2de: xor r12, r15
    r12 = t51;

    // 0x14294b2e1: imul r12, rbx
    r12 = t52;

    // 0x14294b2e5: xor rdx, r12
    rdx = t53;

    // 0x14294b2f2: xor rax, rdx
    rax = t54;

    // 0x14294b2ff: mov r8, r14
    r8 = v4267;

    // 0x14294b302: xor r8, rdx
    r8 = t55;

    // 0x14294b305: imul r8, rdx
    r8 = t56;

    // 0x14294b309: mov rcx, r8
    rcx = v4413;

    // 0x14294b30c: shr rcx, 0x3c
    rcx = t57;

    // 0x14294b310: mov rbx, r8
    rbx = v4413;

    // 0x14294b313: shr rbx, 0x20
    rbx = t58;

    // 0x14294b317: shr rbx, cl
    rbx = t59;

    // 0x14294b31a: xor rbx, r8
    rbx = t60;

    // 0x14294b31d: imul rbx, rdx
    rbx = t61;

    // 0x14294b321: xor rbx, r12
    rbx = t62;

    // 0x14294b32e: xor rdx, rbx
    rdx = t63;

    // 0x14294b33b: mov rbx, r14
    rbx = v4267;

    // 0x14294b33e: xor rbx, r8
    rbx = t64;

    // 0x14294b341: imul rbx, r8
    rbx = t65;

    // 0x14294b345: mov rcx, rbx
    rcx = v4480;

    // 0x14294b348: shr rcx, 0x3c
    rcx = t66;

    // 0x14294b34c: mov r15, rbx
    r15 = v4480;

    // 0x14294b34f: shr r15, 0x20
    r15 = t67;

    // 0x14294b353: shr r15, cl
    r15 = t68;

    // 0x14294b356: or rdx, rax
    rdx = t69;

    // 0x14294b359: xor r15, rbx
    r15 = t70;

    // 0x14294b35c: imul r15, r8
    r15 = t71;

    // 0x14294b360: xor r15, r12
    r15 = t72;

    // 0x14294b36d: xor rax, r15
    rax = t73;

    // 0x14294b370: mov r13, qword ptr [rbp - 0x18]
    r13 = v2796;

    // 0x14294b381: or rax, rdx
    rax = t74;

    // 0x14294b384: sete r10b
    r10 = t75;

    // 0x14294b388: mov r11, qword ptr [rsi + 0x88]
    r11 = v2058;

    // 0x14294b399: mov r8, r11
    r8 = v4572;

    // 0x14294b39c: xor r8, r9
    r8 = t76;

    // 0x14294b39f: imul r8, r9
    r8 = t77;

    // 0x14294b3a3: mov rcx, r8
    rcx = v4585;

    // 0x14294b3a6: shr rcx, 0x3c
    rcx = t78;

    // 0x14294b3aa: mov rax, r8
    rax = v4585;

    // 0x14294b3ad: shr rax, 0x20
    rax = t79;

    // 0x14294b3b1: shr rax, cl
    rax = t80;

    // 0x14294b3be: mov rdx, r11
    rdx = v4572;

    // 0x14294b3c1: xor rdx, rdi
    rdx = t81;

    // 0x14294b3c4: imul rdx, rdi
    rdx = t82;

    // 0x14294b3c8: mov rcx, rdx
    rcx = v4625;

    // 0x14294b3cb: shr rcx, 0x3c
    rcx = t83;

    // 0x14294b3cf: mov rsi, rdx
    rsi = v4625;

    // 0x14294b3d2: shr rsi, 0x20
    rsi = t84;

    // 0x14294b3d6: shr rsi, cl
    rsi = t85;

    // 0x14294b3d9: xor rax, r8
    rax = t86;

    // 0x14294b3dc: imul rax, r9
    rax = t87;

    // 0x14294b3e0: xor rsi, rdx
    rsi = t88;

    // 0x14294b3e3: imul rsi, rdi
    rsi = t89;

    // 0x14294b3f4: mov r13, qword ptr [rbp - 0x78]
    r13 = v3005;

    // 0x14294b3fb: xor rax, rsi
    rax = t90;

    // 0x14294b40d: sete dl
    rdx = t91;

    // 0x14294b410: mov r9d, edx
    r9 = t92;

    // 0x14294b42a: mov rdx, r11
    rdx = v4572;

    // 0x14294b42d: xor rdx, rax
    rdx = t93;

    // 0x14294b430: imul rdx, rax
    rdx = t94;

    // 0x14294b434: mov rcx, rdx
    rcx = v4763;

    // 0x14294b437: shr rcx, 0x3c
    rcx = t95;

    // 0x14294b43b: mov rdi, rdx
    rdi = v4763;

    // 0x14294b43e: shr rdi, 0x20
    rdi = t96;

    // 0x14294b442: shr rdi, cl
    rdi = t97;

    // 0x14294b445: xor rdi, rdx
    rdi = t98;

    // 0x14294b448: imul rdi, rax
    rdi = t99;

    // 0x14294b44c: xor rdi, rsi
    rdi = t100;

    // 0x14294b45e: sete cl
    rcx = t101;

    // 0x14294b461: mov r15d, ecx
    r15 = t102;

    // 0x14294b474: xor r11, rax
    r11 = t103;

    // 0x14294b477: imul r11, rax
    r11 = t104;

    // 0x14294b47b: mov rcx, r11
    rcx = v4848;

    // 0x14294b47e: shr rcx, 0x3c
    rcx = t105;

    // 0x14294b482: mov rdi, r11
    rdi = v4848;

    // 0x14294b485: shr rdi, 0x20
    rdi = t106;

    // 0x14294b489: shr rdi, cl
    rdi = t107;

    // 0x14294b48c: xor rdi, r11
    rdi = t108;

    // 0x14294b48f: imul rdi, rax
    rdi = t109;

    // 0x14294b493: xor rdi, rsi
    rdi = t110;

    // 0x14294b496: mov ecx, r15d
    rcx = t102;

    // 0x14294b499: and ecx, r9d
    rcx = t111;

    // 0x14294b4ab: sete dl
    rdx = t112;

    // 0x14294b4b4: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4239;

    // 0x14294b4b8: or rsi, qword ptr [rbp - 0x28]
    rsi = v4931;

    // 0x14294b4bc: mov rax, qword ptr [rbp - 0x40]
    rax = v4193;

    // 0x14294b4c0: or rax, rsi
    rax = t113;

    // 0x14294b4c3: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4147;

    // 0x14294b4c7: or rdi, rax
    rdi = t114;

    // 0x14294b4ca: and ecx, edx
    rcx = t115;

    // 0x14294b4cc: or ecx, dword ptr [rbp - 0xe0]
    rcx = t116;

    // 0x14294b4d2: mov rdx, r13
    rdx = v4696;

    // 0x14294b4d7: mov r13, rcx
    r13 = v4976;

    // 0x14294b4e1: or r10, rax
    r10 = v4985;

    // 0x14294b4eb: or rdi, r10
    rdi = v4951;

    // 0x14294b4fa: mov rsi, rax
    rsi = v5034;

    // 0x14294b4fd: or rsi, rcx
    rsi = v4976;

    // 0x14294b507: mov rcx, rdi
    rcx = v5016;

    // 0x14294b50a: or rcx, rsi
    rcx = v5067;

    // 0x14294b51e: imul rax, rcx
    rax = t117;

    // 0x14294b52c: add rcx, rax
    rcx = t118;

    // 0x14294b52f: mov rax, qword ptr [rbp - 0xa0]
    rax = v2792;

    // 0x14294b536: imul rcx, qword ptr [rax + 0xe8]
    rcx = t119;

    // 0x14294b545: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x14294b54c: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x14294b557: mov r15, qword ptr [rax + 0x30]
    r15 = v2050;

    // 0x14294b566: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x14294b571: mov rcx, qword ptr [rax + 0x120]
    rcx = v2057;

    // 0x14294b57f: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x14294b58d: mov rsi, qword ptr [rax + 0x170]
    rsi = v2049;

    // 0x14294b59e: mov rax, qword ptr [rbp - 0x60]
    rax = v3501;

    // 0x14294b5a2: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4063;

    // 0x14294b5b4: mov r8, qword ptr [rbp - 0x18]
    r8 = v2796;

    // 0x14294b5bb: mov rax, qword ptr [rbp - 0x68]
    rax = v2809;

    // 0x14294b5d7: imul rcx, rdx
    rcx = v5242;

    // 0x14294b5f0: mov rax, rsi
    rax = v5200;

    // 0x14294b5f3: xor rsi, rdx
    rsi = t120;

    // 0x14294b5f6: imul rsi, rdx
    rsi = t121;

    // 0x14294b5fa: mov rcx, rsi
    rcx = v5303;

    // 0x14294b5fd: shr rcx, 0x3c
    rcx = t122;

    // 0x14294b601: mov r10, rsi
    r10 = v5303;

    // 0x14294b604: shr r10, 0x20
    r10 = t123;

    // 0x14294b608: shr r10, cl
    r10 = t124;

    // 0x14294b60b: xor r10, rsi
    r10 = t125;

    // 0x14294b618: mov rdi, rax
    rdi = v5294;

    // 0x14294b61b: mov r9, rax
    r9 = v5294;

    // 0x14294b61e: xor rdi, rsi
    rdi = t126;

    // 0x14294b621: imul rdi, rsi
    rdi = t127;

    // 0x14294b625: mov rcx, rdi
    rcx = v5352;

    // 0x14294b628: shr rcx, 0x3c
    rcx = t128;

    // 0x14294b62c: mov rax, rdi
    rax = v5352;

    // 0x14294b62f: shr rax, 0x20
    rax = t129;

    // 0x14294b633: shr rax, cl
    rax = t130;

    // 0x14294b636: imul r10, rdx
    r10 = t131;

    // 0x14294b63a: xor rax, rdi
    rax = t132;

    // 0x14294b63d: imul rax, rsi
    rax = t133;

    // 0x14294b64b: mov rsi, r9
    rsi = v5343;

    // 0x14294b64e: xor rsi, rdx
    rsi = t134;

    // 0x14294b651: imul rsi, rdx
    rsi = t135;

    // 0x14294b655: mov rcx, rsi
    rcx = v5407;

    // 0x14294b658: shr rcx, 0x3c
    rcx = t136;

    // 0x14294b65c: mov rdi, rsi
    rdi = v5407;

    // 0x14294b65f: shr rdi, 0x20
    rdi = t137;

    // 0x14294b663: shr rdi, cl
    rdi = t138;

    // 0x14294b666: xor rdi, rsi
    rdi = t139;

    // 0x14294b669: imul rdi, rdx
    rdi = t140;

    // 0x14294b66d: xor rax, r10
    rax = t141;

    // 0x14294b681: add r11, rax
    r11 = t142;

    // 0x14294b684: xor rdi, r10
    rdi = t143;

    // 0x14294b698: setne dl
    rdx = t144;

    // 0x14294b6a2: sete al
    rax = t145;

    // 0x14294b6b2: mov rsi, r9
    rsi = v5343;

    // 0x14294b6bc: xor rsi, rdx
    rsi = t146;

    // 0x14294b6bf: imul rsi, rdx
    rsi = t147;

    // 0x14294b6c3: mov rcx, rsi
    rcx = v5550;

    // 0x14294b6c6: shr rcx, 0x3c
    rcx = t148;

    // 0x14294b6ca: mov rdi, rsi
    rdi = v5550;

    // 0x14294b6cd: shr rdi, 0x20
    rdi = t149;

    // 0x14294b6d1: shr rdi, cl
    rdi = t150;

    // 0x14294b6d4: xor rdi, rsi
    rdi = t151;

    // 0x14294b6d7: imul rdi, rdx
    rdi = t152;

    // 0x14294b6db: xor rdi, r10
    rdi = t153;

    // 0x14294b6ef: setne sil
    rsi = t154;

    // 0x14294b6fa: sete dl
    rdx = t155;

    // 0x14294b6fd: mov ebx, edx
    rbx = t156;

    // 0x14294b70c: mov rsi, r9
    rsi = v5343;

    // 0x14294b70f: xor rsi, rdx
    rsi = t157;

    // 0x14294b712: imul rsi, rdx
    rsi = t158;

    // 0x14294b716: mov rcx, rsi
    rcx = v5657;

    // 0x14294b719: shr rcx, 0x3c
    rcx = t159;

    // 0x14294b71d: mov rdi, rsi
    rdi = v5657;

    // 0x14294b720: shr rdi, 0x20
    rdi = t160;

    // 0x14294b724: shr rdi, cl
    rdi = t161;

    // 0x14294b727: xor rdi, rsi
    rdi = t162;

    // 0x14294b72a: imul rdi, rdx
    rdi = t163;

    // 0x14294b72e: xor rdi, r10
    rdi = t164;

    // 0x14294b731: mov r9d, ebx
    r9 = t156;

    // 0x14294b734: and r9d, eax
    r9 = t165;

    // 0x14294b748: setne dl
    rdx = t166;

    // 0x14294b752: sete al
    rax = t167;

    // 0x14294b755: mov esi, eax
    rsi = t168;

    // 0x14294b75a: mov ecx, dword ptr [rbp - 0x1c]
    rcx = t169;

    // 0x14294b760: and ecx, eax
    rcx = t170;

    // 0x14294b762: mov edx, dword ptr [rbp - 0xc]
    rdx = t171;

    // 0x14294b765: and edx, dword ptr [rbp - 0x20]
    rdx = t172;

    // 0x14294b768: and edx, ecx
    rdx = t173;

    // 0x14294b76a: mov rbx, rdx
    rbx = v5788;

    // 0x14294b77b: mov r10, qword ptr [rbp - 0x98]
    r10 = v3895;

    // 0x14294b782: xor r10, rdx
    r10 = t174;

    // 0x14294b785: imul r10, rdx
    r10 = t175;

    // 0x14294b789: mov rcx, r10
    rcx = v5819;

    // 0x14294b78c: shr rcx, 0x3c
    rcx = t176;

    // 0x14294b790: mov rdi, r10
    rdi = v5819;

    // 0x14294b793: shr rdi, 0x20
    rdi = t177;

    // 0x14294b797: shr rdi, cl
    rdi = t178;

    // 0x14294b79a: xor rdi, r10
    rdi = t179;

    // 0x14294b79d: imul rdi, rdx
    rdi = t180;

    // 0x14294b7a1: xor rdi, qword ptr [rbp - 0x88]
    rdi = t181;

    // 0x14294b7a8: mov rdx, rdi
    rdx = v5859;

    // 0x14294b7b2: and r9d, esi
    r9 = t182;

    // 0x14294b7bc: imul r11, r9
    r11 = t183;

    // 0x14294b7d0: sub rcx, r11
    rcx = t184;

    // 0x14294b7d3: imul rcx, r10
    rcx = v5913;

    // 0x14294b7de: add rcx, r11
    rcx = t185;

    // 0x14294b7e1: sub rdx, rcx
    rdx = t186;

    // 0x14294b7ee: add r9, rdx
    r9 = t187;

    // 0x14294b7f1: imul r9, rbx
    r9 = t188;

    // 0x14294b7f5: add r9, rcx
    r9 = t189;

    // 0x14294b802: xor r14, rdx
    r14 = t190;

    // 0x14294b805: imul r14, rdx
    r14 = t191;

    // 0x14294b809: mov rcx, r14
    rcx = v5983;

    // 0x14294b80c: shr rcx, 0x3c
    rcx = t192;

    // 0x14294b810: mov rbx, r14
    rbx = v5983;

    // 0x14294b813: shr rbx, 0x20
    rbx = t193;

    // 0x14294b817: shr rbx, cl
    rbx = t194;

    // 0x14294b81a: xor rbx, r14
    rbx = t195;

    // 0x14294b81d: imul rbx, rdx
    rbx = t196;

    // 0x14294b821: xor rbx, r12
    rbx = t197;

    // 0x14294b82e: sub r11, r9
    r11 = t198;

    // 0x14294b836: sub rbx, r9
    rbx = t199;

    // 0x14294b839: sub rbx, r11
    rbx = v6044;

    // 0x14294b846: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3066;

    // 0x14294b84d: mov rdi, r14
    rdi = v6062;

    // 0x14294b850: xor rdi, rsi
    rdi = v6060;

    // 0x14294b857: mov rcx, rdi
    rcx = v6073;

    // 0x14294b85e: mov rdx, rdi
    rdx = v6073;

    // 0x14294b872: add rcx, rbx
    rcx = t200;

    // 0x14294b896: add rax, r9
    rax = v5966;

    // 0x14294b899: mov rdi, rdx
    rdi = v6123;

    // 0x14294b89c: sub rdi, r9
    rdi = t201;

    // 0x14294b89f: sub rdi, r11
    rdi = v6157;

    // 0x14294b8a2: sub rdi, rcx
    rdi = v6165;

    // 0x14294b8af: sub rcx, rax
    rcx = t202;

    // 0x14294b8b7: sub rdi, rcx
    rdi = v6173;

    // 0x14294b8c4: add r8, rdi
    r8 = t203;

    // 0x14294b8c7: add rax, qword ptr [rbp - 0x38]
    rax = t204;

    // 0x14294b8cb: add rax, rcx
    rax = v6213;

    // 0x14294b8dc: add rax, rcx
    rax = t205;

    // 0x14294b8df: add rax, r8
    rax = v6235;

    // 0x14294b8e2: mov rbx, rax
    rbx = v6243;

    // 0x14294b8ec: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5148;

    // 0x14294b8f3: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5133;

    // 0x14294b8fa: sub rdi, rdx
    rdi = t206;

    // 0x14294b8fd: imul rdi, r10
    rdi = v6268;

    // 0x14294b90b: imul rcx, rdx
    rcx = t207;

    // 0x14294b90f: sub rcx, rdi
    rcx = t208;

    // 0x14294b912: imul rcx, qword ptr [rbp - 0x50]
    rcx = t209;

    // 0x14294b917: add rcx, rdi
    rcx = t210;

    // 0x14294b91a: mov rsi, r14
    rsi = v6062;

    // 0x14294b933: mov r9, r8
    r9 = v6342;

    // 0x14294b941: or r14, r9
    r14 = v6352;

    // 0x14294b953: mov r10, rsi
    r10 = v6306;

    // 0x14294b959: lea r9, [rcx + rdx]
    r9 = t211;

    // 0x14294b95d: neg rcx
    rcx = t212;

    // 0x14294b960: mov r11, rcx
    r11 = v6397;

    // 0x14294b963: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4998;

    // 0x14294b96e: add r9, r11
    r9 = v6395;

    // 0x14294b998: mov r8, rax
    r8 = v6466;

    // 0x14294b99f: or rdi, r8
    rdi = v6485;

    // 0x14294b9b2: mov r14, qword ptr [rbp - 0x80]
    r14 = v5273;

    // 0x14294b9c6: btr rdi, 0x3f
    rdi = v6492;

    // 0x14294b9cb: add rdi, r8
    rdi = v6529;

    // 0x14294b9ce: mov rax, rcx
    rax = v6397;

    // 0x14294b9d1: sub rax, rdx
    rax = t213;

    // 0x14294b9d4: add rax, rdi
    rax = v6549;

    // 0x14294b9d7: sub rax, r11
    rax = v6557;

    // 0x14294b9da: sub rcx, r11
    rcx = v6397;

    // 0x14294b9dd: mov r14, qword ptr [rbp - 0x28]
    r14 = v5034;

    // 0x14294b9e5: add r9, rax
    r9 = v6413;

    // 0x14294b9e8: sub rcx, rax
    rcx = v6573;

    // 0x14294b9ef: add rcx, r9
    rcx = v6587;

    // 0x14294b9f2: mov rax, qword ptr [rbp - 0xa0]
    rax = v2792;

    // 0x14294ba00: mov rbx, rax
    rbx = v6615;

    // 0x14294ba11: imul rdi, r15
    rdi = t214;

    // 0x14294ba15: mov r9, qword ptr [rbp - 0x30]
    r9 = v5016;

    // 0x14294ba19: imul r9, r15
    r9 = t215;

    // 0x14294ba27: mov rcx, r9
    rcx = v6651;

    // 0x14294ba2a: imul rcx, r8
    rcx = t216;

    // 0x14294ba2e: add rcx, rdi
    rcx = t217;

    // 0x14294ba31: imul r9, rax
    r9 = t218;

    // 0x14294ba39: imul rax, r15
    rax = t219;

    // 0x14294ba3d: imul r15, r8
    r15 = t220;

    // 0x14294ba41: add rax, qword ptr [rbp - 0x58]
    rax = t221;

    // 0x14294ba45: add rax, r9
    rax = t222;

    // 0x14294ba48: add r15, r9
    r15 = t223;

    // 0x14294ba4f: add rcx, rax
    rcx = v6663;

    // 0x14294ba52: sub r15, rax
    r15 = v6701;

    // 0x14294ba59: add r15, rcx
    r15 = v6713;

    // 0x14294ba60: mov rax, qword ptr [rbp - 0x18]
    rax = v2796;

    // 0x14294ba69: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5148;

    // 0x14294ba70: sub rcx, r10
    rcx = v6763;

    // 0x14294ba79: or rax, r13
    rax = v6775;

    // 0x14294ba7c: mov r15, r13
    r15 = v4983;

    // 0x14294ba86: imul rax, rcx
    rax = v6765;

    // 0x14294ba8a: add rax, r10
    rax = v6802;

    // 0x14294ba91: mov r10, qword ptr [rbp - 0xf8]
    r10 = v5738;

    // 0x14294ba98: or r10, qword ptr [rbp - 0x100]
    r10 = t224;

    // 0x14294ba9f: mov r12, qword ptr [rbp - 0xe8]
    r12 = v5904;

    // 0x14294baa6: mov rax, qword ptr [rbp - 0x110]
    rax = v5506;

    // 0x14294baad: or rax, r12
    rax = t225;

    // 0x14294bab0: or r10, rax
    r10 = t226;

    // 0x14294bac1: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4252;

    // 0x14294bac8: imul r9, rdx
    r9 = t227;

    // 0x14294bacc: mov r13, qword ptr [rbp - 0x50]
    r13 = v5788;

    // 0x14294bad0: or r10, r13
    r10 = t228;

    // 0x14294bad3: mov rdi, r10
    rdi = v6864;

    // 0x14294bad6: imul rdi, rdx
    rdi = t229;

    // 0x14294bae4: mov rax, rdi
    rax = v6873;

    // 0x14294bae7: imul rax, rcx
    rax = t230;

    // 0x14294baeb: add rax, r9
    rax = t231;

    // 0x14294baee: imul rdi, r8
    rdi = t232;

    // 0x14294bafc: imul r8, rdx
    r8 = t233;

    // 0x14294bb00: add r8, rdi
    r8 = t234;

    // 0x14294bb07: add rax, r8
    rax = v6885;

    // 0x14294bb0a: sub rdi, r8
    rdi = v6893;

    // 0x14294bb0d: imul rcx, rdx
    rcx = t235;

    // 0x14294bb1b: imul r8, rdx
    r8 = t236;

    // 0x14294bb1f: add rcx, rdi
    rcx = t237;

    // 0x14294bb22: add r8, rdi
    r8 = t238;

    // 0x14294bb29: add rax, rcx
    rax = v6915;

    // 0x14294bb2c: sub r8, rcx
    r8 = v6949;

    // 0x14294bb33: add r8, rax
    r8 = v6961;

    // 0x14294bb48: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4572;

    // 0x14294bb4f: imul rdi, rdx
    rdi = t239;

    // 0x14294bb53: mov r8, r10
    r8 = v6864;

    // 0x14294bb56: imul r8, rdx
    r8 = t240;

    // 0x14294bb64: mov rax, r8
    rax = v7012;

    // 0x14294bb67: imul rax, r9
    rax = t241;

    // 0x14294bb6b: add rax, rdi
    rax = t242;

    // 0x14294bb6e: imul r8, rcx
    r8 = t243;

    // 0x14294bb7c: imul rcx, rdx
    rcx = t244;

    // 0x14294bb80: imul rdx, r9
    rdx = t245;

    // 0x14294bb84: add rcx, r8
    rcx = t246;

    // 0x14294bb87: add rdx, r8
    rdx = t247;

    // 0x14294bb8e: add rax, rcx
    rax = v7024;

    // 0x14294bb91: sub rdx, rcx
    rdx = v7054;

    // 0x14294bb94: mov r14, qword ptr [rbp - 0x118]
    r14 = v5049;

    // 0x14294bb9f: add rdx, rax
    rdx = v7066;

    // 0x14294bbb3: mov r15, qword ptr [rbp - 0x120]
    r15 = v5069;

    // 0x14294bbba: imul rax, r15
    rax = t248;

    // 0x14294bbc8: add rcx, rax
    rcx = t249;

    // 0x14294bbcb: imul rcx, qword ptr [rbp - 0x70]
    rcx = t250;

    // 0x14294bbd0: mov r11, rbx
    r11 = v6639;

    // 0x14294bbda: mov rax, qword ptr [rbp - 0x128]
    rax = v5105;

    // 0x14294bbf8: mov rcx, qword ptr [rbp - 0x140]
    rcx = v5880;

    // 0x14294bbff: imul rax, rcx
    rax = t251;

    // 0x14294bc11: imul rbx, rcx
    rbx = t252;

    // 0x14294bc15: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3066;

    // 0x14294bc3c: add rdi, rdx
    rdi = v7188;

    // 0x14294bc3f: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3768;

    // 0x14294bc46: sub rcx, rdx
    rcx = v7214;

    // 0x14294bc49: add rcx, r8
    rcx = v7216;

    // 0x14294bc4c: mov rax, r12
    rax = v6834;

    // 0x14294bc4f: imul rcx, r12
    rcx = v7224;

    // 0x14294bc53: add rdi, rcx
    rdi = v7234;

    // 0x14294bc59: mov rcx, r8
    rcx = v7246;

    // 0x14294bc5c: imul rcx, r13
    rcx = t253;

    // 0x14294bc60: add rdi, rcx
    rdi = t254;

    // 0x14294bc71: add r9, r8
    r9 = v7246;

    // 0x14294bc74: sub r9, rcx
    r9 = t255;

    // 0x14294bc77: sub r8, rcx
    r8 = t256;

    // 0x14294bc7e: add rdi, r9
    rdi = v7260;

    // 0x14294bc81: sub r8, r9
    r8 = v7290;

    // 0x14294bc88: add r8, rdi
    r8 = v7302;

    // 0x14294bc9c: imul rcx, r15
    rcx = t257;

    // 0x14294bcaa: add rdi, rcx
    rdi = t258;

    // 0x14294bcad: imul rdi, qword ptr [rbp - 0x58]
    rdi = t259;

    // 0x14294bcb9: mov r12, r11
    r12 = v7129;

    // 0x14294bcca: mov r15, qword ptr [rbp - 0x150]
    r15 = v5174;

    // 0x14294bcd1: imul rdi, r15
    rdi = t260;

    // 0x14294bcd5: mov r8, r10
    r8 = v6864;

    // 0x14294bcd8: imul r8, r15
    r8 = t261;

    // 0x14294bce6: mov r11, r8
    r11 = v7386;

    // 0x14294bce9: imul r11, r9
    r11 = t262;

    // 0x14294bced: add r11, rdi
    r11 = t263;

    // 0x14294bcf0: imul r8, rcx
    r8 = t264;

    // 0x14294bcfe: imul rcx, r15
    rcx = t265;

    // 0x14294bd02: imul r15, r9
    r15 = t266;

    // 0x14294bd06: add rcx, r8
    rcx = t267;

    // 0x14294bd09: add r15, r8
    r15 = t268;

    // 0x14294bd10: add r11, rcx
    r11 = v7398;

    // 0x14294bd13: sub r15, rcx
    r15 = v7428;

    // 0x14294bd1a: add r15, r11
    r15 = v7440;

    // 0x14294bd33: mov r11, qword ptr [rbp - 0x160]
    r11 = v5187;

    // 0x14294bd3a: imul rdi, r11
    rdi = t269;

    // 0x14294bd3e: imul r10, r11
    r10 = t270;

    // 0x14294bd4c: mov r9, r10
    r9 = v7489;

    // 0x14294bd4f: imul r9, r8
    r9 = t271;

    // 0x14294bd53: add r9, rdi
    r9 = t272;

    // 0x14294bd56: imul r10, rcx
    r10 = t273;

    // 0x14294bd64: imul rcx, r11
    rcx = t274;

    // 0x14294bd68: add rcx, r10
    rcx = t275;

    // 0x14294bd6f: imul r11, r8
    r11 = t276;

    // 0x14294bd73: add r11, r10
    r11 = t277;

    // 0x14294bd76: add r9, rcx
    r9 = v7501;

    // 0x14294bd79: sub r11, rcx
    r11 = v7535;

    // 0x14294bd80: add r11, r9
    r11 = v7543;

    // 0x14294bd8b: mov rdi, r12
    rdi = v7372;

    // 0x14294bd98: add rcx, rbx
    rcx = t278;

    // 0x14294bd9b: imul rcx, rax
    rcx = v7586;

    // 0x14294bda3: sub rbx, rcx
    rbx = t279;

    // 0x14294bdb0: add rax, rbx
    rax = t280;

    // 0x14294bdb3: imul rax, r13
    rax = t281;

    // 0x14294bdbb: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5343;

    // 0x14294bdc2: imul r13, rcx
    r13 = t282;

    // 0x14294bdd0: imul r10, r13
    r10 = t283;

    // 0x14294bdde: imul r11, r13
    r11 = t284;

    // 0x14294bde2: mov r8, qword ptr [rbp - 0x18]
    r8 = v2796;

    // 0x14294bdf7: mov r15, r11
    r15 = v7656;

    // 0x14294bdfa: sub r15, rcx
    r15 = t285;

    // 0x14294bdfd: add r10, rcx
    r10 = t286;

    // 0x14294be00: and rcx, 0xffffffffffff0000
    rcx = t287;

    // 0x14294be0b: add r12, rcx
    r12 = t288;

    // 0x14294be0e: add r12, r15
    r12 = t289;

    // 0x14294be14: mov r9, r8
    r9 = v7660;

    // 0x14294be20: add rdx, r15
    rdx = v7681;

    // 0x14294be28: sub r11, r12
    r11 = v7656;

    // 0x14294be2b: sub rdx, r12
    rdx = v7748;

    // 0x14294be2e: add r10, r12
    r10 = v7689;

    // 0x14294be31: mov rcx, r11
    rcx = v7760;

    // 0x14294be3c: sub rdx, rcx
    rdx = v7768;

    // 0x14294be3f: sub r11, rcx
    r11 = v7760;

    // 0x14294be42: add r10, rcx
    r10 = v7776;

    // 0x14294be4a: sub r11, rdx
    r11 = v7798;

    // 0x14294be4d: add r10, rdx
    r10 = v7806;

    // 0x14294be58: add r10, r11
    r10 = v7826;

    // 0x14294be6c: mov r8, qword ptr [rbp - 0x38]
    r8 = v5120;

    // 0x14294be73: add rcx, qword ptr [rbp - 0x158]
    rcx = t290;

    // 0x14294be87: add rsi, qword ptr [rbp - 0x98]
    rsi = t291;

    // 0x14294bec0: mov edi, dword ptr [rbp - 0xc]
    rdi = t292;

    // 0x14294bec3: mov edx, edi
    rdx = t292;

    // 0x14294bec8: and edi, eax
    rdi = t293;

    // 0x14294bed0: and dl, byte ptr [rbp - 0x1c]
    rdx = t294;

    // 0x14294bed3: and r12b, dl
    r12 = t295;

    // 0x14294bee3: mov eax, dword ptr [rbp - 0x68]
    rax = t296;

    // 0x14294bee6: mov r15d, eax
    r15 = t296;

    // 0x14294bee9: and r15b, byte ptr [rbp - 8]
    r15 = t297;

    // 0x14294beed: movzx r15d, r15b
    r15 = t298;

    // 0x14294bef1: and r15d, dword ptr [rbp - 0x60]
    r15 = t299;

    // 0x14294bef5: mov r13d, ecx
    r13 = t300;

    // 0x14294bef8: sub r13d, edx
    r13 = t301;

    // 0x14294befb: imul r13d, r15d
    r13 = t302;

    // 0x14294beff: add r13d, edx
    r13 = t303;

    // 0x14294bf02: movzx r12d, r12b
    r12 = t304;

    // 0x14294bf06: and r12d, dword ptr [rbp - 0x20]
    r12 = t305;

    // 0x14294bf0a: mov r10d, esi
    r10 = t306;

    // 0x14294bf0d: sub r10d, r13d
    r10 = t307;

    // 0x14294bf10: imul r10d, r12d
    r10 = t308;

    // 0x14294bf14: sub r14d, r13d
    r14 = t309;

    // 0x14294bf1a: sub eax, r13d
    rax = t310;

    // 0x14294bf1d: lea edi, [r10 + r13]
    rdi = t311;

    // 0x14294bf21: sub r14d, r10d
    r14 = t312;

    // 0x14294bf24: sub eax, r10d
    rax = t313;

    // 0x14294bf30: add edi, r14d
    rdi = t311;

    // 0x14294bf33: sub eax, r14d
    rax = t313;

    // 0x14294bf36: mov r14d, dword ptr [rbp - 0xac]
    r14 = t314;

    // 0x14294bf3d: mov r10d, r14d
    r10 = t314;

    // 0x14294bf40: mov r8d, dword ptr [rbp - 0xb0]
    r8 = t315;

    // 0x14294bf47: and r10b, r8b
    r10 = t316;

    // 0x14294bf4a: and r8d, r14d
    r8 = t317;

    // 0x14294bf4d: mov r14d, dword ptr [rbp - 0xb4]
    r14 = t318;

    // 0x14294bf54: and r8d, r14d
    r8 = t319;

    // 0x14294bf57: and r14b, r10b
    r14 = t320;

    // 0x14294bf5a: or r9b, r14b
    r9 = t321;

    // 0x14294bf5d: movzx r10d, r9b
    r10 = t322;

    // 0x14294bf69: add eax, edi
    rax = t311;

    // 0x14294bf6b: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2792;

    // 0x14294bf7f: mov edi, ecx
    rdi = t323;

    // 0x14294bf81: shr edi, 0x10
    rdi = t324;

    // 0x14294bf84: sub edi, eax
    rdi = t325;

    // 0x14294bf86: imul edi, r15d
    rdi = t326;

    // 0x14294bf8a: add edi, eax
    rdi = t327;

    // 0x14294bf8c: mov eax, esi
    rax = t328;

    // 0x14294bf8e: shr eax, 0x10
    rax = t329;

    // 0x14294bf91: sub eax, edi
    rax = t330;

    // 0x14294bf93: imul eax, r12d
    rax = t331;

    // 0x14294bf9b: sub r15d, edi
    r15 = t332;

    // 0x14294bf9e: sub r15d, eax
    r15 = t333;

    // 0x14294bfac: sub r14d, edi
    r14 = t334;

    // 0x14294bfaf: add edi, eax
    rdi = t335;

    // 0x14294bfb1: sub r14d, eax
    r14 = t336;

    // 0x14294bfb4: add edi, r15d
    rdi = t335;

    // 0x14294bfb7: sub r14d, r15d
    r14 = t336;

    // 0x14294bfbe: add r14d, edi
    r14 = t335;

    // 0x14294bfc9: mov eax, dword ptr [rbp - 8]
    rax = t337;

    // 0x14294bfcc: and eax, dword ptr [rbp - 0x60]
    rax = t338;

    // 0x14294bfcf: and eax, dword ptr [rbp - 0x68]
    rax = t339;

    // 0x14294bfd6: shr rcx, 0x20
    rcx = t340;

    // 0x14294bfda: sub ecx, edx
    rcx = t341;

    // 0x14294bfdc: imul ecx, eax
    rcx = t342;

    // 0x14294bfdf: add ecx, edx
    rcx = t343;

    // 0x14294bfe1: mov eax, dword ptr [rbp - 0x20]
    rax = t344;

    // 0x14294bfe4: and eax, dword ptr [rbp - 0x1c]
    rax = t345;

    // 0x14294bfe7: and eax, dword ptr [rbp - 0xc]
    rax = t346;

    // 0x14294bfea: shr rsi, 0x20
    rsi = t347;

    // 0x14294bfee: sub esi, ecx
    rsi = t348;

    // 0x14294bff0: imul esi, eax
    rsi = t349;

    // 0x14294bff3: mov rdi, qword ptr [rbp - 0x170]
    rdi = v3784;

    // 0x14294bffa: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5120;

    // 0x14294c010: sub edx, ecx
    rdx = t350;

    // 0x14294c012: sub edx, esi
    rdx = t351;

    // 0x14294c018: or r8d, dword ptr [rbp - 0xe0]
    r8 = t352;

    // 0x14294c027: sub r11d, ecx
    r11 = t353;

    // 0x14294c02a: add ecx, esi
    rcx = t354;

    // 0x14294c02c: sub r11d, esi
    r11 = t355;

    // 0x14294c02f: add ecx, edx
    rcx = t354;

    // 0x14294c031: sub r11d, edx
    r11 = t355;

    // 0x14294c038: add r11d, ecx
    r11 = t354;

    // 0x14294c04d: mov r8, qword ptr [rbp - 0x58]
    r8 = v7627;

    // 0x14294c051: sub rbx, r8
    rbx = t356;

    // 0x14294c05e: add rcx, rbx
    rcx = t357;

    // 0x14294c066: sub rbx, rcx
    rbx = v8620;

    // 0x14294c073: add rax, rbx
    rax = t358;

    // 0x14294c07e: sub rbx, rax
    rbx = v8642;

    // 0x14294c08b: add rdx, rbx
    rdx = t359;

    // 0x14294c093: sub rbx, rdx
    rbx = v8664;

    // 0x14294c0a0: add rbx, rsi
    rbx = t360;

    // 0x14294c0ab: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7167;

    // 0x14294c0af: add rsi, rdi
    rsi = t361;

    // 0x14294c0b2: add rsi, qword ptr [rbp - 0x70]
    rsi = t362;

    // 0x14294c0b6: add rsi, r8
    rsi = t363;

    // 0x14294c0b9: add rsi, rcx
    rsi = v8726;

    // 0x14294c0bc: add rsi, rax
    rsi = v8734;

    // 0x14294c0bf: add rsi, rdx
    rsi = v8742;

    // 0x14294c0c2: add rsi, rbx
    rsi = v8750;

    // 0x14294c0cf: add rax, rsi
    rax = t364;

    // 0x14294c0d2: add rax, qword ptr [rbp - 0x90]
    rax = t365;

    // 0x14294c0d9: mov r12, r9
    r12 = v8210;

    // 0x14294c0e3: pop rbp
    rbp = v2057;

    // 0x1404391d2: mov rsp, r12
    rsp = v8784;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6607;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6733;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6806;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6981;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7088;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7142;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7322;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7357;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7460;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7563;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7838;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404391e2: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t366;
    *(uint8_t*)0x7fff001fee4e = t367;
    *(uint8_t*)0x7fff001fee4d = t368;
    *(uint8_t*)0x7fff001fee4c = t369;
    *(uint8_t*)0x7fff001fee4b = t370;
    *(uint8_t*)0x7fff001fee4a = t371;
    *(uint8_t*)0x7fff001fee49 = t372;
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
    *(uint8_t*)0x7fff001fee77 = t373;
    *(uint8_t*)0x7fff001fee76 = t374;
    *(uint8_t*)0x7fff001fee75 = t375;
    *(uint8_t*)0x7fff001fee74 = t376;
    *(uint8_t*)0x7fff001fee73 = t377;
    *(uint8_t*)0x7fff001fee72 = t378;
    *(uint8_t*)0x7fff001fee71 = t379;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t380;
    *(uint8_t*)0x7fff001fee96 = t381;
    *(uint8_t*)0x7fff001fee95 = t382;
    *(uint8_t*)0x7fff001fee94 = t383;
    *(uint8_t*)0x7fff001fee93 = t384;
    *(uint8_t*)0x7fff001fee92 = t385;
    *(uint8_t*)0x7fff001fee91 = t386;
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
    *(uint8_t*)0x7fff001feecf = t387;
    *(uint8_t*)0x7fff001feece = t388;
    *(uint8_t*)0x7fff001feecd = t389;
    *(uint8_t*)0x7fff001feecc = t390;
    *(uint8_t*)0x7fff001feecb = t391;
    *(uint8_t*)0x7fff001feeca = t392;
    *(uint8_t*)0x7fff001feec9 = t393;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t394;
    *(uint8_t*)0x7fff001fee26 = t395;
    *(uint8_t*)0x7fff001fee25 = t396;
    *(uint8_t*)0x7fff001fee24 = t397;
    *(uint8_t*)0x7fff001fee23 = t398;
    *(uint8_t*)0x7fff001fee22 = t399;
    *(uint8_t*)0x7fff001fee21 = t400;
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
    *(uint8_t*)0x7fff001fef2f = t401;
    *(uint8_t*)0x7fff001fef2e = t402;
    *(uint8_t*)0x7fff001fef2d = t403;
    *(uint8_t*)0x7fff001fef2c = t404;
    *(uint8_t*)0x7fff001fef2b = t405;
    *(uint8_t*)0x7fff001fef2a = t406;
    *(uint8_t*)0x7fff001fef29 = t407;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t408;
    *(uint8_t*)0x7fff001fef3e = t409;
    *(uint8_t*)0x7fff001fef3d = t410;
    *(uint8_t*)0x7fff001fef3c = t411;
    *(uint8_t*)0x7fff001fef3b = t412;
    *(uint8_t*)0x7fff001fef3a = t413;
    *(uint8_t*)0x7fff001fef39 = t414;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t415;
    *(uint8_t*)0x7fff001fef46 = t416;
    *(uint8_t*)0x7fff001fef45 = t417;
    *(uint8_t*)0x7fff001fef44 = t418;
    *(uint8_t*)0x7fff001fef43 = t419;
    *(uint8_t*)0x7fff001fef42 = t420;
    *(uint8_t*)0x7fff001fef41 = t421;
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
    *(uint8_t*)0x7fff001fef67 = t422;
    *(uint8_t*)0x7fff001fef66 = t423;
    *(uint8_t*)0x7fff001fef65 = t424;
    *(uint8_t*)0x7fff001fef64 = t425;
    *(uint8_t*)0x7fff001fef63 = t426;
    *(uint8_t*)0x7fff001fef62 = t427;
    *(uint8_t*)0x7fff001fef61 = t428;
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
    *(uint8_t*)0x7fff001fef97 = t429;
    *(uint8_t*)0x7fff001fef96 = t430;
    *(uint8_t*)0x7fff001fef95 = t431;
    *(uint8_t*)0x7fff001fef94 = t432;
    *(uint8_t*)0x7fff001fef93 = t433;
    *(uint8_t*)0x7fff001fef92 = t434;
    *(uint8_t*)0x7fff001fef91 = t435;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t436;
    *(uint8_t*)0x7fff001fef9e = t437;
    *(uint8_t*)0x7fff001fef9d = t438;
    *(uint8_t*)0x7fff001fef9c = t439;
    *(uint8_t*)0x7fff001fef9b = t440;
    *(uint8_t*)0x7fff001fef9a = t441;
    *(uint8_t*)0x7fff001fef99 = t442;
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
    *(uint8_t*)0x7fff001fefb7 = t443;
    *(uint8_t*)0x7fff001fefb6 = t444;
    *(uint8_t*)0x7fff001fefb5 = t445;
    *(uint8_t*)0x7fff001fefb4 = t446;
    *(uint8_t*)0x7fff001fefb3 = t447;
    *(uint8_t*)0x7fff001fefb2 = t448;
    *(uint8_t*)0x7fff001fefb1 = t449;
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

    // 0x1403efbc1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140196e69: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140196e7a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14294adc9: push rbp
    *(uint8_t*)0x7fff001fee37 = t422;
    *(uint8_t*)0x7fff001fee36 = t423;
    *(uint8_t*)0x7fff001fee35 = t424;
    *(uint8_t*)0x7fff001fee34 = t425;
    *(uint8_t*)0x7fff001fee33 = t426;
    *(uint8_t*)0x7fff001fee32 = t427;
    *(uint8_t*)0x7fff001fee31 = t428;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14294adfd: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xff;
    *(uint8_t*)0x7fff001fedce = 0xff;
    *(uint8_t*)0x7fff001fedcd = 0xff;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint64_t*)0x7fff001fedc8 = v2809;

    // 0x14294ae1e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf5e2b1ccc971d587;

    // 0x14294ae31: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf5e2b1ccc971d588;

    // 0x14294ae3a: mov dword ptr [rbp - 0x48], esi
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x14294ae49: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x5a105241e45a32bc;

    // 0x14294ae50: mov dword ptr [rbp - 0x44], esi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint32_t*)0x7fff001fedec = 0x1;

    // 0x14294ae5f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x5a105241e45a32bb;

    // 0x14294ae66: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2933;

    // 0x14294ae83: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2796;

    // 0x14294ae87: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x96a60d62fba413e7;

    // 0x14294ae8a: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14294ae9a: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x96a60d62fba413e8;

    // 0x14294aea0: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3005;

    // 0x14294aebb: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x14294af40: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294af4a: mov dword ptr [rbp - 0xc0], edi
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x1;
    *(uint32_t*)0x7fff001fed70 = 0x1;

    // 0x14294af82: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v3157;

    // 0x14294af95: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294af9e: mov dword ptr [rbp - 0xbc], edi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint32_t*)0x7fff001fed74 = 0x1;

    // 0x14294afdf: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294afe9: mov dword ptr [rbp - 0xb8], edi
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x1;
    *(uint32_t*)0x7fff001fed78 = 0x1;

    // 0x14294b00a: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3427;

    // 0x14294b046: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x3;
    *(uint8_t*)0x7fff001fedd6 = 0x86;
    *(uint8_t*)0x7fff001fedd5 = 0x7c;
    *(uint8_t*)0x7fff001fedd4 = 0xc0;
    *(uint64_t*)0x7fff001fedd0 = v3501;

    // 0x14294b05c: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3066;

    // 0x14294b0d0: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294b0d8: cmp rdi, rdx
    *(bytes<0>*)<sym> = v3653;

    // 0x14294b105: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x40;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x3d;
    *(uint64_t*)0x7fff001fecc0 = v3784;

    // 0x14294b115: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0xd7;
    *(uint8_t*)0x7fff001fecce = 0xff;
    *(uint8_t*)0x7fff001feccd = 0xbe;
    *(uint8_t*)0x7fff001feccc = 0x32;
    *(uint8_t*)0x7fff001feccb = 0x15;
    *(uint8_t*)0x7fff001fecca = 0x90;
    *(uint8_t*)0x7fff001fecc9 = 0xb5;
    *(uint64_t*)0x7fff001fecc8 = v3768;

    // 0x14294b197: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t450;
    *(uint8_t*)0x7fff001fed9e = t451;
    *(uint8_t*)0x7fff001fed9d = t452;
    *(uint8_t*)0x7fff001fed9c = t453;
    *(uint8_t*)0x7fff001fed9b = t454;
    *(uint8_t*)0x7fff001fed9a = t455;
    *(uint8_t*)0x7fff001fed99 = t456;
    *(uint64_t*)0x7fff001fed98 = v3895;

    // 0x14294b1f7: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v4063;

    // 0x14294b1fb: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t457;
    *(uint8_t*)0x7fff001fedae = t458;
    *(uint8_t*)0x7fff001fedad = t459;
    *(uint8_t*)0x7fff001fedac = t460;
    *(uint8_t*)0x7fff001fedab = t461;
    *(uint8_t*)0x7fff001fedaa = t462;
    *(uint8_t*)0x7fff001feda9 = t463;
    *(uint64_t*)0x7fff001feda8 = v3887;

    // 0x14294b219: cmp r8, rcx
    *(bytes<0>*)<sym> = t464;

    // 0x14294b220: mov dword ptr [rbp - 0x20], esi
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint8_t*)0x7fff001fee10 = t465;
    *(uint32_t*)0x7fff001fee10 = t466;

    // 0x14294b227: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4147;

    // 0x14294b239: cmp rdx, rcx
    *(bytes<0>*)<sym> = t467;

    // 0x14294b240: mov dword ptr [rbp - 0xc], esi
    *(uint8_t*)0x7fff001fee24 = t468;
    *(uint32_t*)0x7fff001fee24 = t469;

    // 0x14294b247: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4193;

    // 0x14294b259: cmp rax, rcx
    *(bytes<0>*)<sym> = t470;

    // 0x14294b25f: mov dword ptr [rbp - 0x1c], edx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = t471;
    *(uint32_t*)0x7fff001fee14 = t472;

    // 0x14294b266: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4239;

    // 0x14294b26e: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t473;
    *(uint8_t*)0x7fff001fecfe = t474;
    *(uint8_t*)0x7fff001fecfd = t475;
    *(uint8_t*)0x7fff001fecfc = t476;
    *(uint8_t*)0x7fff001fecfb = t477;
    *(uint8_t*)0x7fff001fecfa = t478;
    *(uint8_t*)0x7fff001fecf9 = t479;
    *(uint64_t*)0x7fff001fecf8 = v4252;

    // 0x14294b2c6: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x14294b3ea: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4676;

    // 0x14294b40a: cmp rax, rcx
    *(bytes<0>*)<sym> = t480;

    // 0x14294b410: mov r9d, edx
    *(bytes<0>*)<sym> = t481;

    // 0x14294b413: mov dword ptr [rbp - 0xb0], edx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = t482;
    *(uint32_t*)0x7fff001fed80 = t481;

    // 0x14294b423: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t483;
    *(uint8_t*)0x7fff001fed06 = t484;
    *(uint8_t*)0x7fff001fed05 = t485;
    *(uint8_t*)0x7fff001fed04 = t486;
    *(uint8_t*)0x7fff001fed03 = t487;
    *(uint8_t*)0x7fff001fed02 = t488;
    *(uint8_t*)0x7fff001fed01 = t489;
    *(uint64_t*)0x7fff001fed00 = v4572;

    // 0x14294b45b: cmp rdi, rax
    *(bytes<0>*)<sym> = t490;

    // 0x14294b461: mov r15d, ecx
    *(bytes<0>*)<sym> = t491;

    // 0x14294b464: mov dword ptr [rbp - 0xb4], ecx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = t492;
    *(uint32_t*)0x7fff001fed7c = t491;

    // 0x14294b499: and ecx, r9d
    *(bytes<0>*)<sym> = t493;

    // 0x14294b4a8: cmp rdi, rax
    *(bytes<0>*)<sym> = t494;

    // 0x14294b4ae: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = t495;
    *(uint32_t*)0x7fff001fed84 = t496;

    // 0x14294b4ca: and ecx, edx
    *(bytes<0>*)<sym> = t497;

    // 0x14294b4cc: or ecx, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t498;

    // 0x14294b4dd: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4985;

    // 0x14294b4e4: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4998;

    // 0x14294b4ee: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t499;
    *(uint8_t*)0x7fff001fee06 = t500;
    *(uint8_t*)0x7fff001fee05 = t501;
    *(uint8_t*)0x7fff001fee04 = t502;
    *(uint8_t*)0x7fff001fee03 = t503;
    *(uint8_t*)0x7fff001fee02 = t504;
    *(uint8_t*)0x7fff001fee01 = t505;
    *(uint64_t*)0x7fff001fee00 = v5016;

    // 0x14294b4f6: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5034;

    // 0x14294b500: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5049;

    // 0x14294b50d: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t506;
    *(uint8_t*)0x7fff001fed16 = t507;
    *(uint8_t*)0x7fff001fed15 = t508;
    *(uint8_t*)0x7fff001fed14 = t509;
    *(uint8_t*)0x7fff001fed13 = t510;
    *(uint8_t*)0x7fff001fed12 = t511;
    *(uint8_t*)0x7fff001fed11 = t512;
    *(uint64_t*)0x7fff001fed10 = v5069;

    // 0x14294b53e: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t513;
    *(uint8_t*)0x7fff001fed0e = t514;
    *(uint8_t*)0x7fff001fed0d = t515;
    *(uint8_t*)0x7fff001fed0c = t516;
    *(uint8_t*)0x7fff001fed0b = t517;
    *(uint8_t*)0x7fff001fed0a = t518;
    *(uint8_t*)0x7fff001fed09 = t519;
    *(uint64_t*)0x7fff001fed08 = v5105;

    // 0x14294b548: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xcb;
    *(uint8_t*)0x7fff001fedfe = 0x4c;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0x4c;
    *(uint8_t*)0x7fff001fedfb = 0x2b;
    *(uint8_t*)0x7fff001fedfa = 0xc2;
    *(uint8_t*)0x7fff001fedf9 = 0x28;
    *(uint64_t*)0x7fff001fedf8 = v5120;

    // 0x14294b550: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t520;
    *(uint8_t*)0x7fff001fed46 = t521;
    *(uint8_t*)0x7fff001fed45 = t522;
    *(uint8_t*)0x7fff001fed44 = t523;
    *(uint8_t*)0x7fff001fed43 = t524;
    *(uint8_t*)0x7fff001fed42 = t525;
    *(uint8_t*)0x7fff001fed41 = t526;
    *(uint64_t*)0x7fff001fed40 = v5133;

    // 0x14294b55f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v5148;

    // 0x14294b56d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t527;
    *(uint8_t*)0x7fff001fedde = t528;
    *(uint8_t*)0x7fff001feddd = t529;
    *(uint8_t*)0x7fff001feddc = t530;
    *(uint8_t*)0x7fff001feddb = t531;
    *(uint8_t*)0x7fff001fedda = t532;
    *(uint8_t*)0x7fff001fedd9 = t533;
    *(uint64_t*)0x7fff001fedd8 = v5161;

    // 0x14294b578: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t534;
    *(uint8_t*)0x7fff001fece6 = t535;
    *(uint8_t*)0x7fff001fece5 = t536;
    *(uint8_t*)0x7fff001fece4 = t537;
    *(uint8_t*)0x7fff001fece3 = t538;
    *(uint8_t*)0x7fff001fece2 = t539;
    *(uint8_t*)0x7fff001fece1 = t540;
    *(uint64_t*)0x7fff001fece0 = v5174;

    // 0x14294b586: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t541;
    *(uint8_t*)0x7fff001fecd6 = t542;
    *(uint8_t*)0x7fff001fecd5 = t543;
    *(uint8_t*)0x7fff001fecd4 = t544;
    *(uint8_t*)0x7fff001fecd3 = t545;
    *(uint8_t*)0x7fff001fecd2 = t546;
    *(uint8_t*)0x7fff001fecd1 = t547;
    *(uint64_t*)0x7fff001fecd0 = v5187;

    // 0x14294b5a6: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001ff00f = 0xd7;
    *(uint8_t*)0x7fff001ff00e = 0xff;
    *(uint8_t*)0x7fff001ff00d = 0xbe;
    *(uint8_t*)0x7fff001ff00c = 0x32;
    *(uint8_t*)0x7fff001ff00b = 0x15;
    *(uint8_t*)0x7fff001ff00a = 0x90;
    *(uint8_t*)0x7fff001ff009 = 0xb5;
    *(uint64_t*)0x7fff001ff008 = v5206;

    // 0x14294b5e2: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0xab;
    *(uint8_t*)0x7fff001fedb6 = 0x60;
    *(uint8_t*)0x7fff001fedb5 = 0xfd;
    *(uint8_t*)0x7fff001fedb4 = 0x4c;
    *(uint64_t*)0x7fff001fedb0 = v5273;

    // 0x14294b670: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t548;
    *(uint8_t*)0x7fff001fecde = t549;
    *(uint8_t*)0x7fff001fecdd = t550;
    *(uint8_t*)0x7fff001fecdc = t551;
    *(uint8_t*)0x7fff001fecdb = t552;
    *(uint8_t*)0x7fff001fecda = t553;
    *(uint8_t*)0x7fff001fecd9 = t554;
    *(uint64_t*)0x7fff001fecd8 = v5447;

    // 0x14294b695: cmp rdi, rcx
    *(bytes<0>*)<sym> = t555;

    // 0x14294b69b: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5506;

    // 0x14294b6a5: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = t556;

    // 0x14294b6b5: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t557;
    *(uint8_t*)0x7fff001fecee = t558;
    *(uint8_t*)0x7fff001feced = t559;
    *(uint8_t*)0x7fff001fecec = t560;
    *(uint8_t*)0x7fff001feceb = t561;
    *(uint8_t*)0x7fff001fecea = t562;
    *(uint8_t*)0x7fff001fece9 = t563;
    *(uint64_t*)0x7fff001fece8 = v5343;

    // 0x14294b6ec: cmp rdi, rcx
    *(bytes<0>*)<sym> = t564;

    // 0x14294b6f3: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5621;

    // 0x14294b6fd: mov ebx, edx
    *(bytes<0>*)<sym> = t565;

    // 0x14294b6ff: mov dword ptr [rbp - 0x68], edx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = t565;

    // 0x14294b734: and r9d, eax
    *(bytes<0>*)<sym> = t566;

    // 0x14294b745: cmp rdi, rcx
    *(bytes<0>*)<sym> = t567;

    // 0x14294b74b: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5738;

    // 0x14294b755: mov esi, eax
    *(bytes<0>*)<sym> = t568;

    // 0x14294b757: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = t568;

    // 0x14294b75a: mov ecx, dword ptr [rbp - 0x1c]
    *(bytes<0>*)<sym> = t472;

    // 0x14294b760: and ecx, eax
    *(bytes<0>*)<sym> = t569;

    // 0x14294b762: mov edx, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t469;

    // 0x14294b765: and edx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t570;

    // 0x14294b768: and edx, ecx
    *(bytes<0>*)<sym> = t571;

    // 0x14294b76d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t572;
    *(uint8_t*)0x7fff001fede6 = t573;
    *(uint8_t*)0x7fff001fede5 = t574;
    *(uint8_t*)0x7fff001fede4 = t575;
    *(uint8_t*)0x7fff001fede3 = t576;
    *(uint8_t*)0x7fff001fede2 = t577;
    *(uint8_t*)0x7fff001fede1 = t578;
    *(uint64_t*)0x7fff001fede0 = v5788;

    // 0x14294b7ab: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t579;
    *(uint8_t*)0x7fff001fed9e = t580;
    *(uint8_t*)0x7fff001fed9d = t581;
    *(uint8_t*)0x7fff001fed9c = t582;
    *(uint8_t*)0x7fff001fed9b = t583;
    *(uint8_t*)0x7fff001fed9a = t584;
    *(uint8_t*)0x7fff001fed99 = t585;
    *(uint64_t*)0x7fff001fed98 = v5859;

    // 0x14294b7b2: and r9d, esi
    *(bytes<0>*)<sym> = t586;

    // 0x14294b7b5: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t587;
    *(uint8_t*)0x7fff001fecf6 = t588;
    *(uint8_t*)0x7fff001fecf5 = t589;
    *(uint8_t*)0x7fff001fecf4 = t590;
    *(uint8_t*)0x7fff001fecf3 = t591;
    *(uint8_t*)0x7fff001fecf2 = t592;
    *(uint8_t*)0x7fff001fecf1 = t593;
    *(uint64_t*)0x7fff001fecf0 = v5880;

    // 0x14294b7d7: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5904;

    // 0x14294b883: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x63;
    *(uint8_t*)0x7fff001fedae = 0xf4;
    *(uint8_t*)0x7fff001fedad = 0x71;
    *(uint8_t*)0x7fff001fedac = 0xbf;
    *(uint8_t*)0x7fff001fedab = 0x8a;
    *(uint8_t*)0x7fff001fedaa = 0x22;
    *(uint8_t*)0x7fff001feda9 = 0xac;
    *(uint64_t*)0x7fff001feda8 = v6123;

    // 0x14294b8e5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t594;
    *(uint8_t*)0x7fff001feda6 = t595;
    *(uint8_t*)0x7fff001feda5 = t596;
    *(uint8_t*)0x7fff001feda4 = t597;
    *(uint8_t*)0x7fff001feda3 = t598;
    *(uint8_t*)0x7fff001feda2 = t599;
    *(uint8_t*)0x7fff001feda1 = t600;
    *(uint64_t*)0x7fff001feda0 = v6243;

    // 0x14294b971: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x1fffff;

    // 0x14294b97c: cmp edi, eax
    *(bytes<0>*)<sym> = 0xfffffffd;

    // 0x14294b982: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x3;

    // 0x14294b9a5: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294b9bb: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x14294b9f9: mov qword ptr [rax], rbx
    *(uint8_t*)0x7fff001fee47 = t601;
    *(uint8_t*)0x7fff001fee46 = t602;
    *(uint8_t*)0x7fff001fee45 = t603;
    *(uint8_t*)0x7fff001fee44 = t604;
    *(uint8_t*)0x7fff001fee43 = t605;
    *(uint8_t*)0x7fff001fee42 = t606;
    *(uint8_t*)0x7fff001fee41 = t607;
    *(uint64_t*)0x7fff001fee40 = v6251;

    // 0x14294b9fc: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t608;
    *(uint8_t*)0x7fff001fee4e = t609;
    *(uint8_t*)0x7fff001fee4d = t610;
    *(uint8_t*)0x7fff001fee4c = t611;
    *(uint8_t*)0x7fff001fee4b = t612;
    *(uint8_t*)0x7fff001fee4a = t613;
    *(uint8_t*)0x7fff001fee49 = t614;
    *(uint64_t*)0x7fff001fee48 = v6607;

    // 0x14294ba5c: mov qword ptr [rbx + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t615;
    *(uint8_t*)0x7fff001fee76 = t616;
    *(uint8_t*)0x7fff001fee75 = t617;
    *(uint8_t*)0x7fff001fee74 = t618;
    *(uint8_t*)0x7fff001fee73 = t619;
    *(uint8_t*)0x7fff001fee72 = t620;
    *(uint8_t*)0x7fff001fee71 = t621;
    *(uint64_t*)0x7fff001fee70 = v6733;

    // 0x14294ba7f: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4983;

    // 0x14294ba8d: mov qword ptr [rbx + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6806;

    // 0x14294bb36: mov qword ptr [rbx + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t622;
    *(uint8_t*)0x7fff001fee96 = t623;
    *(uint8_t*)0x7fff001fee95 = t624;
    *(uint8_t*)0x7fff001fee94 = t625;
    *(uint8_t*)0x7fff001fee93 = t626;
    *(uint8_t*)0x7fff001fee92 = t627;
    *(uint8_t*)0x7fff001fee91 = t628;
    *(uint64_t*)0x7fff001fee90 = v6981;

    // 0x14294bba2: mov qword ptr [rbx + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t629;
    *(uint8_t*)0x7fff001feece = t630;
    *(uint8_t*)0x7fff001feecd = t631;
    *(uint8_t*)0x7fff001feecc = t632;
    *(uint8_t*)0x7fff001feecb = t633;
    *(uint8_t*)0x7fff001feeca = t634;
    *(uint8_t*)0x7fff001feec9 = t635;
    *(uint64_t*)0x7fff001feec8 = v7088;

    // 0x14294bbd3: mov qword ptr [rbx + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t636;
    *(uint8_t*)0x7fff001feeee = t637;
    *(uint8_t*)0x7fff001feeed = t638;
    *(uint8_t*)0x7fff001feeec = t639;
    *(uint8_t*)0x7fff001feeeb = t640;
    *(uint8_t*)0x7fff001feeea = t641;
    *(uint8_t*)0x7fff001feee9 = t642;
    *(uint64_t*)0x7fff001feee8 = v7125;

    // 0x14294bbe1: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t643;
    *(uint8_t*)0x7fff001fef2e = t644;
    *(uint8_t*)0x7fff001fef2d = t645;
    *(uint8_t*)0x7fff001fef2c = t646;
    *(uint8_t*)0x7fff001fef2b = t647;
    *(uint8_t*)0x7fff001fef2a = t648;
    *(uint8_t*)0x7fff001fef29 = t649;
    *(uint64_t*)0x7fff001fef28 = v7142;

    // 0x14294bc03: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t650;
    *(uint8_t*)0x7fff001fee06 = t651;
    *(uint8_t*)0x7fff001fee05 = t652;
    *(uint8_t*)0x7fff001fee04 = t653;
    *(uint8_t*)0x7fff001fee03 = t654;
    *(uint8_t*)0x7fff001fee02 = t655;
    *(uint8_t*)0x7fff001fee01 = t656;
    *(uint64_t*)0x7fff001fee00 = v7167;

    // 0x14294bc8b: mov qword ptr [r11 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t657;
    *(uint8_t*)0x7fff001fef36 = t658;
    *(uint8_t*)0x7fff001fef35 = t659;
    *(uint8_t*)0x7fff001fef34 = t660;
    *(uint8_t*)0x7fff001fef33 = t661;
    *(uint8_t*)0x7fff001fef32 = t662;
    *(uint8_t*)0x7fff001fef31 = t663;
    *(uint64_t*)0x7fff001fef30 = v7322;

    // 0x14294bcb2: mov qword ptr [r11 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t664;
    *(uint8_t*)0x7fff001fef46 = t665;
    *(uint8_t*)0x7fff001fef45 = t666;
    *(uint8_t*)0x7fff001fef44 = t667;
    *(uint8_t*)0x7fff001fef43 = t668;
    *(uint8_t*)0x7fff001fef42 = t669;
    *(uint8_t*)0x7fff001fef41 = t670;
    *(uint64_t*)0x7fff001fef40 = v7357;

    // 0x14294bd1d: mov qword ptr [r12 + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t671;
    *(uint8_t*)0x7fff001fef66 = t672;
    *(uint8_t*)0x7fff001fef65 = t673;
    *(uint8_t*)0x7fff001fef64 = t674;
    *(uint8_t*)0x7fff001fef63 = t675;
    *(uint8_t*)0x7fff001fef62 = t676;
    *(uint8_t*)0x7fff001fef61 = t677;
    *(uint64_t*)0x7fff001fef60 = v7460;

    // 0x14294bd83: mov qword ptr [r12 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t678;
    *(uint8_t*)0x7fff001fef96 = t679;
    *(uint8_t*)0x7fff001fef95 = t680;
    *(uint8_t*)0x7fff001fef94 = t681;
    *(uint8_t*)0x7fff001fef93 = t682;
    *(uint8_t*)0x7fff001fef92 = t683;
    *(uint8_t*)0x7fff001fef91 = t684;
    *(uint64_t*)0x7fff001fef90 = v7563;

    // 0x14294bd9f: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t685;
    *(uint8_t*)0x7fff001fedc6 = t686;
    *(uint8_t*)0x7fff001fedc5 = t687;
    *(uint8_t*)0x7fff001fedc4 = t688;
    *(uint8_t*)0x7fff001fedc3 = t689;
    *(uint8_t*)0x7fff001fedc2 = t690;
    *(uint8_t*)0x7fff001fedc1 = t691;
    *(uint64_t*)0x7fff001fedc0 = v7594;

    // 0x14294bdb7: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t692;
    *(uint8_t*)0x7fff001fedde = t693;
    *(uint8_t*)0x7fff001feddd = t694;
    *(uint8_t*)0x7fff001feddc = t695;
    *(uint8_t*)0x7fff001feddb = t696;
    *(uint8_t*)0x7fff001fedda = t697;
    *(uint8_t*)0x7fff001fedd9 = t698;
    *(uint64_t*)0x7fff001fedd8 = v7627;

    // 0x14294be5b: mov qword ptr [rdi + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t699;
    *(uint8_t*)0x7fff001fefb6 = t700;
    *(uint8_t*)0x7fff001fefb5 = t701;
    *(uint8_t*)0x7fff001fefb4 = t702;
    *(uint8_t*)0x7fff001fefb3 = t703;
    *(uint8_t*)0x7fff001fefb2 = t704;
    *(uint8_t*)0x7fff001fefb1 = t705;
    *(uint64_t*)0x7fff001fefb0 = v7838;

    // 0x14294be92: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7895;

    // 0x14294bec0: mov edi, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t469;

    // 0x14294bec8: and edi, eax
    *(bytes<0>*)<sym> = t706;

    // 0x14294beca: mov dword ptr [rbp - 0xc], edi
    *(uint8_t*)0x7fff001fee27 = t707;
    *(uint8_t*)0x7fff001fee26 = t708;
    *(uint8_t*)0x7fff001fee25 = t709;
    *(uint8_t*)0x7fff001fee24 = t710;
    *(uint32_t*)0x7fff001fee24 = v7956;

    // 0x14294bee3: mov eax, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t565;

    // 0x14294beed: movzx r15d, r15b
    *(bytes<0>*)<sym> = t711;
    *(bytes<0>*)<sym> = t712;

    // 0x14294bef1: and r15d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t713;

    // 0x14294bef5: mov r13d, ecx
    *(bytes<0>*)<sym> = t714;

    // 0x14294bef8: sub r13d, edx
    *(bytes<0>*)<sym> = t715;

    // 0x14294befb: imul r13d, r15d
    *(bytes<0>*)<sym> = t716;

    // 0x14294beff: add r13d, edx
    *(bytes<0>*)<sym> = t717;

    // 0x14294bf02: movzx r12d, r12b
    *(bytes<0>*)<sym> = t718;
    *(bytes<0>*)<sym> = t719;

    // 0x14294bf06: and r12d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t720;

    // 0x14294bf0a: mov r10d, esi
    *(bytes<0>*)<sym> = t721;

    // 0x14294bf0d: sub r10d, r13d
    *(bytes<0>*)<sym> = t722;

    // 0x14294bf10: imul r10d, r12d
    *(bytes<0>*)<sym> = t723;

    // 0x14294bf14: sub r14d, r13d
    *(bytes<0>*)<sym> = t724;

    // 0x14294bf1a: sub eax, r13d
    *(bytes<0>*)<sym> = t725;

    // 0x14294bf1d: lea edi, [r10 + r13]
    *(bytes<0>*)<sym> = t726;

    // 0x14294bf21: sub r14d, r10d
    *(bytes<0>*)<sym> = t727;

    // 0x14294bf24: sub eax, r10d
    *(bytes<0>*)<sym> = t728;

    // 0x14294bf36: mov r14d, dword ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = t496;

    // 0x14294bf40: mov r8d, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t481;

    // 0x14294bf4a: and r8d, r14d
    *(bytes<0>*)<sym> = t729;

    // 0x14294bf4d: mov r14d, dword ptr [rbp - 0xb4]
    *(bytes<0>*)<sym> = t491;

    // 0x14294bf54: and r8d, r14d
    *(bytes<0>*)<sym> = t730;

    // 0x14294bf5d: movzx r10d, r9b
    *(bytes<0>*)<sym> = t731;
    *(bytes<0>*)<sym> = t732;

    // 0x14294bf72: mov word ptr [r9 + 0x198], ax
    *(uint8_t*)0x7fff001fefd9 = t733;
    *(uint16_t*)0x7fff001fefd8 = t734;

    // 0x14294bf7f: mov edi, ecx
    *(bytes<0>*)<sym> = t714;

    // 0x14294bf81: shr edi, 0x10
    *(bytes<0>*)<sym> = t735;

    // 0x14294bf84: sub edi, eax
    *(bytes<0>*)<sym> = t736;

    // 0x14294bf86: imul edi, r15d
    *(bytes<0>*)<sym> = t737;

    // 0x14294bf8a: add edi, eax
    *(bytes<0>*)<sym> = t738;

    // 0x14294bf8c: mov eax, esi
    *(bytes<0>*)<sym> = t721;

    // 0x14294bf8e: shr eax, 0x10
    *(bytes<0>*)<sym> = t739;

    // 0x14294bf91: sub eax, edi
    *(bytes<0>*)<sym> = t740;

    // 0x14294bf93: imul eax, r12d
    *(bytes<0>*)<sym> = t741;

    // 0x14294bf9b: sub r15d, edi
    *(bytes<0>*)<sym> = t742;

    // 0x14294bf9e: sub r15d, eax
    *(bytes<0>*)<sym> = t743;

    // 0x14294bfac: sub r14d, edi
    *(bytes<0>*)<sym> = t744;

    // 0x14294bfaf: add edi, eax
    *(bytes<0>*)<sym> = t745;

    // 0x14294bfb1: sub r14d, eax
    *(bytes<0>*)<sym> = t746;

    // 0x14294bfc1: mov word ptr [r9 + 0x19a], r14w
    *(uint8_t*)0x7fff001fefdb = t747;
    *(uint8_t*)0x7fff001fefda = t748;
    *(uint16_t*)0x7fff001fefda = t749;

    // 0x14294bfc9: mov eax, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t556;

    // 0x14294bfcc: and eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t750;

    // 0x14294bfcf: and eax, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t751;

    // 0x14294bfda: sub ecx, edx
    *(bytes<0>*)<sym> = t752;

    // 0x14294bfdc: imul ecx, eax
    *(bytes<0>*)<sym> = t753;

    // 0x14294bfdf: add ecx, edx
    *(bytes<0>*)<sym> = t754;

    // 0x14294bfe1: mov eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t466;

    // 0x14294bfe4: and eax, dword ptr [rbp - 0x1c]
    *(bytes<0>*)<sym> = t755;

    // 0x14294bfe7: and eax, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t756;

    // 0x14294bfee: sub esi, ecx
    *(bytes<0>*)<sym> = t757;

    // 0x14294bff0: imul esi, eax
    *(bytes<0>*)<sym> = t758;

    // 0x14294c010: sub edx, ecx
    *(bytes<0>*)<sym> = t759;

    // 0x14294c012: sub edx, esi
    *(bytes<0>*)<sym> = t760;

    // 0x14294c018: or r8d, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t761;

    // 0x14294c027: sub r11d, ecx
    *(bytes<0>*)<sym> = t762;

    // 0x14294c02a: add ecx, esi
    *(bytes<0>*)<sym> = t763;

    // 0x14294c02c: sub r11d, esi
    *(bytes<0>*)<sym> = t764;

    // 0x14294c03b: mov dword ptr [r9 + 0x19c], r11d
    *(uint8_t*)0x7fff001fefdf = t765;
    *(uint8_t*)0x7fff001fefde = t766;
    *(uint8_t*)0x7fff001fefdd = t767;
    *(uint8_t*)0x7fff001fefdc = t768;
    *(uint32_t*)0x7fff001fefdc = v8551;

    // 0x14294c046: mov dword ptr [r9 + 0x1a0], eax
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefe0 = 0x1;
    *(uint32_t*)0x7fff001fefe0 = 0x1;

    // 0x1404391d5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x91;
    *(uint64_t*)0x7fff001fee38 = 0x1404391da;

    // 0x1404391e2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x91;
    *(uint64_t*)0x7fff001feff8 = 0x1404391e6;

    // 0xd7ffbe321590b5d0: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t769;
    *(uint8_t*)0xd7ffbe321590b5d0 = t769;

    // 0xd7ffbe321590b5d2: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t770;
    *(uint8_t*)0xd7ffbe321590b5d0 = t770;

    // 0xd7ffbe321590b5d4: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t771;
    *(uint8_t*)0xd7ffbe321590b5d0 = t771;

    // 0xd7ffbe321590b5d6: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t772;
    *(uint8_t*)0xd7ffbe321590b5d0 = t772;

    // 0xd7ffbe321590b5d8: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t773;
    *(uint8_t*)0xd7ffbe321590b5d0 = t773;

    // 0xd7ffbe321590b5da: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t774;
    *(uint8_t*)0xd7ffbe321590b5d0 = t774;

    // 0xd7ffbe321590b5dc: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t775;
    *(uint8_t*)0xd7ffbe321590b5d0 = t775;

    // 0xd7ffbe321590b5de: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t776;
    *(uint8_t*)0xd7ffbe321590b5d0 = t776;

    // 0xd7ffbe321590b5e0: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t777;
    *(uint8_t*)0xd7ffbe321590b5d0 = t777;

    // 0xd7ffbe321590b5e2: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t778;
    *(uint8_t*)0xd7ffbe321590b5d0 = t778;

    // 0xd7ffbe321590b5e4: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t779;
    *(uint8_t*)0xd7ffbe321590b5d0 = t779;

    // 0xd7ffbe321590b5e6: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t780;
    *(uint8_t*)0xd7ffbe321590b5d0 = t780;

    // 0xd7ffbe321590b5e8: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t781;
    *(uint8_t*)0xd7ffbe321590b5d0 = t781;

    // 0xd7ffbe321590b5ea: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t782;
    *(uint8_t*)0xd7ffbe321590b5d0 = t782;

    // 0xd7ffbe321590b5ec: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t783;
    *(uint8_t*)0xd7ffbe321590b5d0 = t783;

    // 0xd7ffbe321590b5ee: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t784;
    *(uint8_t*)0xd7ffbe321590b5d0 = t784;

    // 0xd7ffbe321590b5f0: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t785;
    *(uint8_t*)0xd7ffbe321590b5d0 = t785;

    // 0xd7ffbe321590b5f2: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t786;
    *(uint8_t*)0xd7ffbe321590b5d0 = t786;

    // 0xd7ffbe321590b5f4: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t787;
    *(uint8_t*)0xd7ffbe321590b5d0 = t787;

    // 0xd7ffbe321590b5f6: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t788;
    *(uint8_t*)0xd7ffbe321590b5d0 = t788;

    // 0xd7ffbe321590b5f8: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t789;
    *(uint8_t*)0xd7ffbe321590b5d0 = t789;

    // 0xd7ffbe321590b5fa: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t790;
    *(uint8_t*)0xd7ffbe321590b5d0 = t790;

    // 0xd7ffbe321590b5fc: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t791;
    *(uint8_t*)0xd7ffbe321590b5d0 = t791;

    // 0xd7ffbe321590b5fe: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t792;
    *(uint8_t*)0xd7ffbe321590b5d0 = t792;

    // 0xd7ffbe321590b600: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t793;
    *(uint8_t*)0xd7ffbe321590b5d0 = t793;

    // 0xd7ffbe321590b602: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t794;
    *(uint8_t*)0xd7ffbe321590b5d0 = t794;

    // 0xd7ffbe321590b604: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t795;
    *(uint8_t*)0xd7ffbe321590b5d0 = t795;

    // 0xd7ffbe321590b606: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t796;
    *(uint8_t*)0xd7ffbe321590b5d0 = t796;

    // 0xd7ffbe321590b608: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t797;
    *(uint8_t*)0xd7ffbe321590b5d0 = t797;

    // 0xd7ffbe321590b60a: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t798;
    *(uint8_t*)0xd7ffbe321590b5d0 = t798;

    // 0xd7ffbe321590b60c: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t799;
    *(uint8_t*)0xd7ffbe321590b5d0 = t799;

    // 0xd7ffbe321590b60e: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t800;
    *(uint8_t*)0xd7ffbe321590b5d0 = t800;

    // 0xd7ffbe321590b610: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t801;
    *(uint8_t*)0xd7ffbe321590b5d0 = t801;

    // 0xd7ffbe321590b612: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t802;
    *(uint8_t*)0xd7ffbe321590b5d0 = t802;

    // 0xd7ffbe321590b614: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t803;
    *(uint8_t*)0xd7ffbe321590b5d0 = t803;

    // 0xd7ffbe321590b616: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t804;
    *(uint8_t*)0xd7ffbe321590b5d0 = t804;

    // 0xd7ffbe321590b618: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t805;
    *(uint8_t*)0xd7ffbe321590b5d0 = t805;

    // 0xd7ffbe321590b61a: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t806;
    *(uint8_t*)0xd7ffbe321590b5d0 = t806;

    // 0xd7ffbe321590b61c: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t807;
    *(uint8_t*)0xd7ffbe321590b5d0 = t807;

    // 0xd7ffbe321590b61e: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t808;
    *(uint8_t*)0xd7ffbe321590b5d0 = t808;

    // 0xd7ffbe321590b620: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t809;
    *(uint8_t*)0xd7ffbe321590b5d0 = t809;

    // 0xd7ffbe321590b622: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t810;
    *(uint8_t*)0xd7ffbe321590b5d0 = t810;

    // 0xd7ffbe321590b624: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t811;
    *(uint8_t*)0xd7ffbe321590b5d0 = t811;
```
