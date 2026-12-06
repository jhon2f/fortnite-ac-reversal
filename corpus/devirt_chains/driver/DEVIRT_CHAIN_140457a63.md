# Devirtualized pseudocode — chain driver_140457a63

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140457a63` |
| seed | `0xdf8f7e93deacfe08` |
| insns_emulated | `3593` |
| expected_insns | `918` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2ed822d5d1cf4776` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 859 |
| raw mem_writes | 6414 |
| stmts after lifting | 2131 |
| constant-only writes before fold | 1134 |
| constant-only writes after fold  | 1134 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 577 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.34 |

## Final register state (meta.final_regs)

```
   rax = 0x2ed822d5d1cf330c
   rcx = 0x0
   rdx = 0x7fff001ff038
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x2ed822d5d1cf4778
```

## CSE common sub-expressions

```
    t1 = (v2844 - v2859)
    t2 = (v3007 - v2913)
    t3 = (v3023 + v3015)
    t4 = (v3033 + v2913)
    t5 = (v3037 + v2821)
    t6 = (v3216 + 0xfffffffffffffee8)
    t7 = -(v3037)
    t8 = (v3825 ^ v3823)
    t9 = (v3827 * v3823)
   t10 = (v3838 >> 0x3c)
   t11 = (v3847 >> 0x20)
   t12 = (v3849 >> (zext<64>(extract<7:0>(v3840)) & 0x3f))
   t13 = (v3856 ^ v3834)
   t14 = (v3872 ^ v3870)
   t15 = (v3874 * v3870)
   t16 = (v3885 >> 0x3c)
   t17 = (v3894 >> 0x20)
   t18 = (v3896 >> (zext<64>(extract<7:0>(v3887)) & 0x3f))
   t19 = (v3863 * v3823)
   t20 = (v3903 ^ v3881)
   t21 = (v3914 * v3870)
   t22 = (v3921 ^ v3910)
   t23 = (v3932 ^ v3925)
   t24 = concat(0x0, ((v3946 == 0) ? 0x1 : 0x0))
   t25 = (v3974 ^ v3961)
   t26 = (v3976 * v3961)
   t27 = (v3987 >> 0x3c)
   t28 = (v3996 >> 0x20)
   t29 = (v3998 >> (zext<64>(extract<7:0>(v3989)) & 0x3f))
   t30 = (v4005 ^ v3983)
   t31 = (v4012 * v3961)
   t32 = (v4019 ^ v3910)
   t33 = (v4041 ^ v4023)
   t34 = concat(0x0, ((v4055 == 0) ? 0x1 : 0x0))
   t35 = (v3821 ^ v4070)
   t36 = (v4072 * v4070)
   t37 = (v4083 >> 0x3c)
   t38 = (v4092 >> 0x20)
   t39 = (v4094 >> (zext<64>(extract<7:0>(v4085)) & 0x3f))
   t40 = (v4101 ^ v4079)
   t41 = (v4108 * v4070)
   t42 = (v4115 ^ v3910)
   t43 = concat(0x0, ((v4186 == 1) ? 0x1 : 0x0))
   t44 = concat(0x0, ((v4186 == 0) ? 0x1 : 0x0))
   t45 = (v4201 | v4520)
   t46 = (v3959 | v4527)
   t47 = (v4579 * v4572)
   t48 = (v4585 + v4581)
   t49 = (v4748 ^ v4746)
   t50 = (v4752 * v4746)
   t51 = (v4763 >> 0x3c)
   t52 = (v4772 >> 0x20)
   t53 = (v4774 >> (zext<64>(extract<7:0>(v4765)) & 0x3f))
   t54 = (v4790 ^ v4788)
   t55 = (v4792 * v4788)
   t56 = (v4803 >> 0x3c)
   t57 = (v4812 >> 0x20)
   t58 = (v4814 >> (zext<64>(extract<7:0>(v4805)) & 0x3f))
   t59 = (v4781 ^ v4759)
   t60 = (v4828 * v4746)
   t61 = (v4821 ^ v4799)
   t62 = (v4839 * v4788)
   t63 = (v4846 ^ v4835)
   t64 = (v4857 + v4850)
   t65 = (v4869 ^ v4867)
   t66 = (v4871 * v4867)
   t67 = (v4882 >> 0x3c)
   t68 = (v4891 >> 0x20)
   t69 = (v4893 >> (zext<64>(extract<7:0>(v4884)) & 0x3f))
   t70 = (v4900 ^ v4878)
   t71 = (v4907 * v4867)
   t72 = (v4914 ^ v4835)
   t73 = (v4925 ^ v4918)
   t74 = (v4936 ^ v4934)
   t75 = (v4949 * v4934)
   t76 = (v4960 >> 0x3c)
   t77 = (v4969 >> 0x20)
   t78 = (v4971 >> (zext<64>(extract<7:0>(v4962)) & 0x3f))
   t79 = (v4978 ^ v4956)
   t80 = (v4985 * v4934)
   t81 = (v4992 ^ v4835)
   t82 = (v5003 ^ v4996)
   t83 = (v5005 | v4927)
   t84 = concat(0x0, ((v5024 == 1) ? 0x1 : 0x0))
   t85 = (v5030 ^ v5028)
   t86 = (v5032 * v5028)
   t87 = (v5043 >> 0x3c)
   t88 = (v5052 >> 0x20)
   t89 = (v5054 >> (zext<64>(extract<7:0>(v5045)) & 0x3f))
   t90 = (v5061 ^ v5039)
   t91 = (v5068 * v5028)
   t92 = (v5075 ^ v4835)
   t93 = concat(0x0, ((v5094 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v5100)
   t95 = (v5101 * v4859)
   t96 = (v5218 - v5112)
   t97 = (v5220 + 0xac1bb)
   t98 = (v5211 - v5112)
   t99 = (v5261 - v5236)
  t100 = (v5271 + v5263)
  t101 = (v5259 + v5236)
  t102 = (v5319 - v5311)
  t103 = (v5346 | v3941)
  t104 = concat(0x0, ((v5353 == 1) ? 0x1 : 0x0))
  t105 = concat(0x0, (((v5353 == 1) ? 0x1 : 0x0) & 0x1))
  t106 = (v5366 ^ v5364)
  t107 = (v5368 * v5364)
  t108 = (v5379 >> 0x3c)
  t109 = (v5388 >> 0x20)
  t110 = (v5390 >> (zext<64>(extract<7:0>(v5381)) & 0x3f))
  t111 = zext<?>(v5405)
  t112 = zext<?>(v5410)
  t113 = (v5397 ^ v5375)
  t114 = (v5429 * v5364)
  t115 = (v5436 ^ v3910)
  t116 = (v5447 - v5311)
  t117 = (v5449 - v5342)
  t118 = (v5505 + v5457)
  t119 = (v5507 * v5411)
  t120 = (v5342 + v5515)
  t121 = (v5521 - v5311)
  t122 = (v5523 - v5519)
  t123 = (v5568 - v5311)
  t124 = (v5570 - v5342)
  t125 = (v5578 - v5515)
  t126 = (v5606 + v5598)
  t127 = (v5616 + v5298)
  t128 = (v5236 + v5618)
  t129 = (v5645 + v5519)
  t130 = (v5669 + v5661)
  t131 = (v5706 * v4750)
  t132 = (v5717 | v5719)
  t133 = (v5713 + v5719)
  t134 = (v5728 - v5721)
  t135 = zext<?>(v5740)
  t136 = (v5754 + v5741)
  t137 = zext<?>(v5766)
  t138 = (v5756 - v5767)
  t139 = (v5795 & v5797)
  t140 = (v5730 & v5797)
  t141 = (v5764 & v5797)
  t142 = (v5774 & v5797)
  t143 = (v5719 >> 0x26)
  t144 = (v5713 >> 0x26)
  t145 = zext<?>(v5841)
  t146 = zext<?>(v5844)
  t147 = concat(0x0, (((~(v5861) & ~(v5865)) == 1) ? 0x1 : 0x0))
  t148 = concat(0x0, (((~(v5878) & ~(v5882)) == 1) ? 0x1 : 0x0))
  t149 = (v5776 & v5797)
  t150 = zext<?>(v5901)
  t151 = zext<?>(v5910)
  t152 = zext<?>(v5927)
  t153 = zext<?>(v5936)
  t154 = (v5937 << 0x26)
  t155 = (v5886 - v5952)
  t156 = (v5954 + v5945)
  t157 = (v5976 - v5952)
  t158 = (v5978 - v5970)
  t159 = (v5996 + v5970)
  t160 = (v5952 + v6000)
  t161 = -(v6000)
  t162 = (v6029 * v6022)
  t163 = (v6037 + v6008)
  t164 = concat(extract<63:8>(v6008), 0x0)
  t165 = concat(extract<63:8>(v5813), 0x1)
  t166 = concat(extract<63:8>(v5813), 0x0)
  t167 = (v6160 | v6151)
  t168 = (v6185 - v6187)
  t169 = (v6189 * v6167)
  t170 = (v6197 + v6187)
  t171 = (v6370 * v6020)
  t172 = (v6362 + v6394)
  t173 = (v6378 - v6394)
  t174 = (v6414 - v6394)
  t175 = (v6526 + v5440)
  t176 = (v6573 * v6569)
  t177 = (v6579 - v6567)
  t178 = (v6479 + v6581)
  t179 = (v6575 - v6599)
  t180 = (v6649 * v6651)
  t181 = (v6528 + v6667)
  t182 = (v6675 * v6651)
  t183 = (v6710 * v6651)
  t184 = (v6838 - v6836)
  t185 = (v6840 * v6167)
  t186 = (v6848 + v6836)
  t187 = (v6871 * v6569)
  t188 = (v6873 + v6877)
  t189 = (v6889 - v6891)
  t190 = (v6915 + v6581)
  t191 = (v6919 - v6927)
  t192 = (v6937 + v6927)
  t193 = (v6929 - v6653)
  t194 = (v6641 - v6653)
  t195 = (v6939 + v6653)
  t196 = (v6667 - v6683)
  t197 = (v7024 + v7016)
  t198 = (v6683 + v6536)
  t199 = (v7048 - v7034)
  t200 = (v7050 - v7058)
  t201 = (v7078 + v7076)
  t202 = (v7034 + v7058)
  t203 = (v7104 + v7096)
  t204 = (v7137 - v7139)
  t205 = (v7153 - v7149)
  t206 = (v7163 + v7155)
  t207 = (v7177 - v7139)
  t208 = (v7179 - v7149)
  t209 = (v7217 - v7209)
  t210 = (v7233 + v7225)
  t211 = (v7243 + v7199)
  t212 = (v7245 + v7149)
  t213 = (v7269 + v7261)
  t214 = (v7321 - v6718)
  t215 = (v7331 + v7323)
  t216 = (v7355 + v7353)
  t217 = (v7377 + v6718)
  t218 = (v7409 + v7401)
  t219 = (v7411 + v5683)
  t220 = extract<63:56>(v2048)
  t221 = extract<55:48>(v2048)
  t222 = extract<47:40>(v2048)
  t223 = extract<39:32>(v2048)
  t224 = extract<31:24>(v2048)
  t225 = extract<23:16>(v2048)
  t226 = extract<15:8>(v2048)
  t227 = extract<63:56>(v2050)
  t228 = extract<55:48>(v2050)
  t229 = extract<47:40>(v2050)
  t230 = extract<39:32>(v2050)
  t231 = extract<31:24>(v2050)
  t232 = extract<23:16>(v2050)
  t233 = extract<15:8>(v2050)
  t234 = extract<63:56>(v2054)
  t235 = extract<55:48>(v2054)
  t236 = extract<47:40>(v2054)
  t237 = extract<39:32>(v2054)
  t238 = extract<31:24>(v2054)
  t239 = extract<23:16>(v2054)
  t240 = extract<15:8>(v2054)
  t241 = extract<63:56>(v2058)
  t242 = extract<55:48>(v2058)
  t243 = extract<47:40>(v2058)
  t244 = extract<39:32>(v2058)
  t245 = extract<31:24>(v2058)
  t246 = extract<23:16>(v2058)
  t247 = extract<15:8>(v2058)
  t248 = extract<63:56>(v2056)
  t249 = extract<55:48>(v2056)
  t250 = extract<47:40>(v2056)
  t251 = extract<39:32>(v2056)
  t252 = extract<31:24>(v2056)
  t253 = extract<23:16>(v2056)
  t254 = extract<15:8>(v2056)
  t255 = extract<63:56>(v2051)
  t256 = extract<55:48>(v2051)
  t257 = extract<47:40>(v2051)
  t258 = extract<39:32>(v2051)
  t259 = extract<31:24>(v2051)
  t260 = extract<23:16>(v2051)
  t261 = extract<15:8>(v2051)
  t262 = extract<63:56>(v2053)
  t263 = extract<55:48>(v2053)
  t264 = extract<47:40>(v2053)
  t265 = extract<39:32>(v2053)
  t266 = extract<31:24>(v2053)
  t267 = extract<23:16>(v2053)
  t268 = extract<15:8>(v2053)
  t269 = extract<63:56>(v2055)
  t270 = extract<55:48>(v2055)
  t271 = extract<47:40>(v2055)
  t272 = extract<39:32>(v2055)
  t273 = extract<31:24>(v2055)
  t274 = extract<23:16>(v2055)
  t275 = extract<15:8>(v2055)
  t276 = extract<63:56>(v2057)
  t277 = extract<55:48>(v2057)
  t278 = extract<47:40>(v2057)
  t279 = extract<39:32>(v2057)
  t280 = extract<31:24>(v2057)
  t281 = extract<23:16>(v2057)
  t282 = extract<15:8>(v2057)
  t283 = extract<63:56>(v2403)
  t284 = extract<55:48>(v2403)
  t285 = extract<47:40>(v2403)
  t286 = extract<39:32>(v2403)
  t287 = extract<31:24>(v2403)
  t288 = extract<23:16>(v2403)
  t289 = extract<15:8>(v2403)
  t290 = extract<63:56>(v2059)
  t291 = extract<55:48>(v2059)
  t292 = extract<47:40>(v2059)
  t293 = extract<39:32>(v2059)
  t294 = extract<31:24>(v2059)
  t295 = extract<23:16>(v2059)
  t296 = extract<15:8>(v2059)
  t297 = extract<63:56>(v2049)
  t298 = extract<55:48>(v2049)
  t299 = extract<47:40>(v2049)
  t300 = extract<39:32>(v2049)
  t301 = extract<31:24>(v2049)
  t302 = extract<23:16>(v2049)
  t303 = extract<15:8>(v2049)
  t304 = extract<63:56>(v2844)
  t305 = extract<55:48>(v2844)
  t306 = extract<47:40>(v2844)
  t307 = extract<39:32>(v2844)
  t308 = extract<31:24>(v2844)
  t309 = extract<23:16>(v2844)
  t310 = extract<15:8>(v2844)
  t311 = extract<63:56>(v3218)
  t312 = extract<55:48>(v3218)
  t313 = extract<47:40>(v3218)
  t314 = extract<39:32>(v3218)
  t315 = extract<31:24>(v3218)
  t316 = extract<23:16>(v3218)
  t317 = extract<15:8>(v3218)
  t318 = extract<63:56>(v3941)
  t319 = extract<55:48>(v3941)
  t320 = extract<47:40>(v3941)
  t321 = extract<39:32>(v3941)
  t322 = extract<31:24>(v3941)
  t323 = extract<23:16>(v3941)
  t324 = extract<15:8>(v3941)
  t325 = extract<63:56>(v3821)
  t326 = extract<55:48>(v3821)
  t327 = extract<47:40>(v3821)
  t328 = extract<39:32>(v3821)
  t329 = extract<31:24>(v3821)
  t330 = extract<23:16>(v3821)
  t331 = extract<15:8>(v3821)
  t332 = extract<63:56>(v3910)
  t333 = extract<55:48>(v3910)
  t334 = extract<47:40>(v3910)
  t335 = extract<39:32>(v3910)
  t336 = extract<31:24>(v3910)
  t337 = extract<23:16>(v3910)
  t338 = extract<15:8>(v3910)
  t339 = extract<63:56>(v4050)
  t340 = extract<55:48>(v4050)
  t341 = extract<47:40>(v4050)
  t342 = extract<39:32>(v4050)
  t343 = extract<31:24>(v4050)
  t344 = extract<23:16>(v4050)
  t345 = extract<15:8>(v4050)
  t346 = (v4126 - v4164)
  t347 = extract<63:56>(v4625)
  t348 = extract<55:48>(v4625)
  t349 = extract<47:40>(v4625)
  t350 = extract<39:32>(v4625)
  t351 = extract<31:24>(v4625)
  t352 = extract<23:16>(v4625)
  t353 = extract<15:8>(v4625)
  t354 = extract<63:56>(v4638)
  t355 = extract<55:48>(v4638)
  t356 = extract<47:40>(v4638)
  t357 = extract<39:32>(v4638)
  t358 = extract<31:24>(v4638)
  t359 = extract<23:16>(v4638)
  t360 = extract<15:8>(v4638)
  t361 = extract<63:56>(v4664)
  t362 = extract<55:48>(v4664)
  t363 = extract<47:40>(v4664)
  t364 = extract<39:32>(v4664)
  t365 = extract<31:24>(v4664)
  t366 = extract<23:16>(v4664)
  t367 = extract<15:8>(v4664)
  t368 = extract<63:56>(v4690)
  t369 = extract<55:48>(v4690)
  t370 = extract<47:40>(v4690)
  t371 = extract<39:32>(v4690)
  t372 = extract<31:24>(v4690)
  t373 = extract<23:16>(v4690)
  t374 = extract<15:8>(v4690)
  t375 = extract<63:56>(v4750)
  t376 = extract<55:48>(v4750)
  t377 = extract<47:40>(v4750)
  t378 = extract<39:32>(v4750)
  t379 = extract<31:24>(v4750)
  t380 = extract<23:16>(v4750)
  t381 = extract<15:8>(v4750)
  t382 = (v5079 - v5086)
  t383 = (extract<31:0>(v5098) & extract<31:0>(v5026))
  t384 = extract<63:56>(v5240)
  t385 = extract<55:48>(v5240)
  t386 = extract<47:40>(v5240)
  t387 = extract<39:32>(v5240)
  t388 = extract<31:24>(v5240)
  t389 = extract<23:16>(v5240)
  t390 = extract<15:8>(v5240)
  t391 = extract<63:56>(v5259)
  t392 = extract<55:48>(v5259)
  t393 = extract<47:40>(v5259)
  t394 = extract<39:32>(v5259)
  t395 = extract<31:24>(v5259)
  t396 = extract<23:16>(v5259)
  t397 = extract<15:8>(v5259)
  t398 = (((v5353 == 1) ? 0x1 : 0x0) & 0x1)
  t399 = zext<?>(v5404)
  t400 = (extract<31:0>(v5408) & v5405)
  t401 = extract<63:56>(v5411)
  t402 = extract<55:48>(v5411)
  t403 = extract<47:40>(v5411)
  t404 = extract<39:32>(v5411)
  t405 = extract<31:24>(v5410)
  t406 = extract<23:16>(v5410)
  t407 = extract<15:8>(v5410)
  t408 = extract<63:56>(v5618)
  t409 = extract<55:48>(v5618)
  t410 = extract<47:40>(v5618)
  t411 = extract<39:32>(v5618)
  t412 = extract<31:24>(v5618)
  t413 = extract<23:16>(v5618)
  t414 = extract<15:8>(v5618)
  t415 = extract<63:56>(v5683)
  t416 = extract<55:48>(v5683)
  t417 = extract<47:40>(v5683)
  t418 = extract<39:32>(v5683)
  t419 = extract<31:24>(v5683)
  t420 = extract<23:16>(v5683)
  t421 = extract<15:8>(v5683)
  t422 = extract<31:0>((0x1 + v5713))
  t423 = extract<63:56>(v5741)
  t424 = extract<55:48>(v5741)
  t425 = extract<47:40>(v5741)
  t426 = extract<39:32>(v5741)
  t427 = extract<31:24>((0x1 + v5713))
  t428 = extract<23:16>((0x1 + v5713))
  t429 = extract<15:8>((0x1 + v5713))
  t430 = (extract<31:0>(v5732) & v5740)
  t431 = extract<31:0>(v5834)
  t432 = (v5841 | extract<31:0>(v5827))
  t433 = (v5799 - v5806)
  t434 = (v5813 - v5806)
  t435 = (v5820 - v5886)
  t436 = ((extract<31:0>(v5884) + v5844) + zext<?>(v5895))
  t437 = (extract<31:0>(v5834) + extract<31:0>(v5827))
  t438 = (v5820 - v5813)
  t439 = ((v5910 + extract<31:0>(v5867)) + zext<?>(v5921))
  t440 = (v5927 - v5901)
  t441 = extract<63:56>(v5691)
  t442 = extract<55:48>(v5691)
  t443 = extract<47:40>(v5691)
  t444 = extract<39:32>(v5691)
  t445 = extract<31:24>(v5691)
  t446 = extract<23:16>(v5691)
  t447 = extract<15:8>(v5691)
  t448 = extract<63:56>(v6041)
  t449 = extract<55:48>(v6041)
  t450 = extract<47:40>(v6041)
  t451 = extract<39:32>(v6041)
  t452 = extract<31:24>(v6041)
  t453 = extract<23:16>(v6041)
  t454 = extract<15:8>(v6041)
  t455 = extract<63:56>(v6167)
  t456 = extract<55:48>(v6167)
  t457 = extract<47:40>(v6167)
  t458 = extract<39:32>(v6167)
  t459 = extract<31:24>(v6167)
  t460 = extract<23:16>(v6167)
  t461 = extract<15:8>(v6167)
  t462 = extract<63:56>(v6201)
  t463 = extract<55:48>(v6201)
  t464 = extract<47:40>(v6201)
  t465 = extract<39:32>(v6201)
  t466 = extract<31:24>(v6201)
  t467 = extract<23:16>(v6201)
  t468 = extract<15:8>(v6201)
  t469 = extract<63:56>(v6450)
  t470 = extract<55:48>(v6450)
  t471 = extract<47:40>(v6450)
  t472 = extract<39:32>(v6450)
  t473 = extract<31:24>(v6450)
  t474 = extract<23:16>(v6450)
  t475 = extract<15:8>(v6450)
  t476 = extract<63:56>(v6599)
  t477 = extract<55:48>(v6599)
  t478 = extract<47:40>(v6599)
  t479 = extract<39:32>(v6599)
  t480 = extract<31:24>(v6599)
  t481 = extract<23:16>(v6599)
  t482 = extract<15:8>(v6599)
  t483 = extract<63:56>(v6852)
  t484 = extract<55:48>(v6852)
  t485 = extract<47:40>(v6852)
  t486 = extract<39:32>(v6852)
  t487 = extract<31:24>(v6852)
  t488 = extract<23:16>(v6852)
  t489 = extract<15:8>(v6852)
  t490 = extract<63:56>(v6997)
  t491 = extract<55:48>(v6997)
  t492 = extract<47:40>(v6997)
  t493 = extract<39:32>(v6997)
  t494 = extract<31:24>(v6997)
  t495 = extract<23:16>(v6997)
  t496 = extract<15:8>(v6997)
  t497 = extract<63:56>(v7118)
  t498 = extract<55:48>(v7118)
  t499 = extract<47:40>(v7118)
  t500 = extract<39:32>(v7118)
  t501 = extract<31:24>(v7118)
  t502 = extract<23:16>(v7118)
  t503 = extract<15:8>(v7118)
  t504 = extract<63:56>(v7283)
  t505 = extract<55:48>(v7283)
  t506 = extract<47:40>(v7283)
  t507 = extract<39:32>(v7283)
  t508 = extract<31:24>(v7283)
  t509 = extract<23:16>(v7283)
  t510 = extract<15:8>(v7283)
  t511 = extract<7:0>(v7487)
  t512 = (0x2 * extract<7:0>(v7487))
  t513 = (0x3 * extract<7:0>(v7487))
  t514 = (0x4 * extract<7:0>(v7487))
  t515 = (0x5 * extract<7:0>(v7487))
  t516 = (0x6 * extract<7:0>(v7487))
  t517 = (0x7 * extract<7:0>(v7487))
  t518 = (0x8 * extract<7:0>(v7487))
  t519 = (0x9 * extract<7:0>(v7487))
  t520 = (0xa * extract<7:0>(v7487))
  t521 = (0xb * extract<7:0>(v7487))
  t522 = (0xc * extract<7:0>(v7487))
  t523 = (0xd * extract<7:0>(v7487))
  t524 = (0xe * extract<7:0>(v7487))
  t525 = (0xf * extract<7:0>(v7487))
  t526 = (0x10 * extract<7:0>(v7487))
  t527 = (0x11 * extract<7:0>(v7487))
  t528 = (0x12 * extract<7:0>(v7487))
  t529 = (0x13 * extract<7:0>(v7487))
  t530 = (0x14 * extract<7:0>(v7487))
  t531 = (0x15 * extract<7:0>(v7487))
  t532 = (0x16 * extract<7:0>(v7487))
  t533 = (0x17 * extract<7:0>(v7487))
  t534 = (0x18 * extract<7:0>(v7487))
  t535 = (0x19 * extract<7:0>(v7487))
  t536 = (0x1a * extract<7:0>(v7487))
  t537 = (0x1b * extract<7:0>(v7487))
  t538 = (0x1c * extract<7:0>(v7487))
  t539 = (0x1d * extract<7:0>(v7487))
  t540 = (0x1e * extract<7:0>(v7487))
  t541 = (0x1f * extract<7:0>(v7487))
  t542 = (0x20 * extract<7:0>(v7487))
  t543 = (0x21 * extract<7:0>(v7487))
  t544 = (0x22 * extract<7:0>(v7487))
  t545 = (0x23 * extract<7:0>(v7487))
  t546 = (0x24 * extract<7:0>(v7487))
  t547 = (0x25 * extract<7:0>(v7487))
  t548 = (0x26 * extract<7:0>(v7487))
  t549 = (0x27 * extract<7:0>(v7487))
  t550 = (0x28 * extract<7:0>(v7487))
  t551 = (0x29 * extract<7:0>(v7487))
  t552 = (0x2a * extract<7:0>(v7487))
  t553 = (0x2b * extract<7:0>(v7487))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1418f5eaf: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ed2b13: mov rbp, rsp
    rbp = v2809;

    // 0x141ed2b1d: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141ed2b2c: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141ed2b3b: mov rdi, qword ptr [r12 + 0x1b0]
    rdi = v2770;

    // 0x141ed2b4a: sub rax, rcx
    rax = t1;

    // 0x141ed2b79: imul rax, r8
    rax = v2861;

    // 0x141ed2bad: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x141ed2bcc: sub rsi, rax
    rsi = t2;

    // 0x141ed2bd9: add rbx, rsi
    rbx = t3;

    // 0x141ed2bdc: imul rbx, r8
    rbx = v3025;

    // 0x141ed2be0: add rbx, rax
    rbx = t4;

    // 0x141ed2bf5: mov rdi, rcx
    rdi = v3062;

    // 0x141ed2c01: mov r13, r15
    r13 = v2977;

    // 0x141ed2c0b: mov r12, r15
    r12 = v2977;

    // 0x141ed2c1c: mov rcx, rsi
    rcx = v3115;

    // 0x141ed2c2a: mov rax, r14
    rax = v3128;

    // 0x141ed2c38: add rax, r10
    rax = v3141;

    // 0x141ed2c3b: mov r11, rax
    r11 = v3145;

    // 0x141ed2c3e: add rax, rcx
    rax = v3121;

    // 0x141ed2c5b: mov rdx, rax
    rdx = v3155;

    // 0x141ed2c61: add rdx, rdx
    rdx = v3183;

    // 0x141ed2c64: add rax, r8
    rax = v3179;

    // 0x141ed2c67: mov r9, rax
    r9 = v3198;

    // 0x141ed2c6a: sub rax, rdx
    rax = v3198;

    // 0x141ed2c6d: lea rdx, [rbx + rbp]
    rdx = t5;

    // 0x141ed2c71: add rdx, -0x118
    rdx = t6;

    // 0x141ed2c7c: neg rbx
    rbx = t7;

    // 0x141ed2c9f: mov rdi, r15
    rdi = v2977;

    // 0x141ed2cda: mov r12, r15
    r12 = v2977;

    // 0x141ed2cf5: mov r15, rcx
    r15 = v3172;

    // 0x141ed2d4d: add rdi, r15
    rdi = v3503;

    // 0x141ed2d50: imul rdi, qword ptr [rbp - 0x40]
    rdi = v3521;

    // 0x141ed2d55: mov r11, qword ptr [rbp - 0x30]
    r11 = v2673;

    // 0x141ed2d67: mov rdx, rcx
    rdx = v3535;

    // 0x141ed2d6a: mov rsi, rcx
    rsi = v3535;

    // 0x141ed2d74: mov rcx, rdx
    rcx = v3550;

    // 0x141ed2d7b: mov r14, rdx
    r14 = v3550;

    // 0x141ed2d85: add rdi, r8
    rdi = v3529;

    // 0x141ed2d9d: mov rdx, rsi
    rdx = v3541;

    // 0x141ed2da0: mov rdi, rsi
    rdi = v3541;

    // 0x141ed2daa: mov rcx, rdx
    rcx = v3622;

    // 0x141ed2db1: mov rsi, rdx
    rsi = v3622;

    // 0x141ed2ddc: mov rsi, rdi
    rsi = v3613;

    // 0x141ed2ded: mov rcx, rsi
    rcx = v3700;

    // 0x141ed2df4: mov rax, rsi
    rax = v3700;

    // 0x141ed2e19: mov rcx, rdi
    rcx = v3756;

    // 0x141ed2e20: mov r9, rdi
    r9 = v3756;

    // 0x141ed2e4e: mov r9, qword ptr [r11 + 0x158]
    r9 = v2059;

    // 0x141ed2e5f: mov r11, r9
    r11 = v3821;

    // 0x141ed2e62: xor r11, rdi
    r11 = t8;

    // 0x141ed2e65: imul r11, rdi
    r11 = t9;

    // 0x141ed2e69: mov rcx, r11
    rcx = v3834;

    // 0x141ed2e6c: shr rcx, 0x3c
    rcx = t10;

    // 0x141ed2e70: mov rsi, r11
    rsi = v3834;

    // 0x141ed2e73: shr rsi, 0x20
    rsi = t11;

    // 0x141ed2e77: shr rsi, cl
    rsi = t12;

    // 0x141ed2e7a: xor rsi, r11
    rsi = t13;

    // 0x141ed2e87: mov r12, r9
    r12 = v3821;

    // 0x141ed2e8a: xor r12, r11
    r12 = t14;

    // 0x141ed2e8d: imul r12, r11
    r12 = t15;

    // 0x141ed2e91: mov rcx, r12
    rcx = v3881;

    // 0x141ed2e94: shr rcx, 0x3c
    rcx = t16;

    // 0x141ed2e98: mov r13, r12
    r13 = v3881;

    // 0x141ed2e9b: shr r13, 0x20
    r13 = t17;

    // 0x141ed2e9f: shr r13, cl
    r13 = t18;

    // 0x141ed2ea2: imul rsi, rdi
    rsi = t19;

    // 0x141ed2ea6: xor r13, r12
    r13 = t20;

    // 0x141ed2ea9: imul r13, r11
    r13 = t21;

    // 0x141ed2ead: xor r13, rsi
    r13 = t22;

    // 0x141ed2ebd: xor rcx, r13
    rcx = t23;

    // 0x141ed2ec4: setne r11b
    r11 = t24;

    // 0x141ed2ed6: mov r13, r9
    r13 = v3821;

    // 0x141ed2ed9: xor r13, rdi
    r13 = t25;

    // 0x141ed2edc: imul r13, rdi
    r13 = t26;

    // 0x141ed2ee0: mov rcx, r13
    rcx = v3983;

    // 0x141ed2ee3: shr rcx, 0x3c
    rcx = t27;

    // 0x141ed2ee7: mov r12, r13
    r12 = v3983;

    // 0x141ed2eea: shr r12, 0x20
    r12 = t28;

    // 0x141ed2eee: shr r12, cl
    r12 = t29;

    // 0x141ed2ef1: xor r12, r13
    r12 = t30;

    // 0x141ed2ef4: imul r12, rdi
    r12 = t31;

    // 0x141ed2ef8: xor r12, rsi
    r12 = t32;

    // 0x141ed2f0c: xor rcx, r12
    rcx = t33;

    // 0x141ed2f13: setne r13b
    r13 = t34;

    // 0x141ed2f21: xor r9, rdi
    r9 = t35;

    // 0x141ed2f24: imul r9, rdi
    r9 = t36;

    // 0x141ed2f28: mov rcx, r9
    rcx = v4079;

    // 0x141ed2f2b: shr rcx, 0x3c
    rcx = t37;

    // 0x141ed2f2f: mov r12, r9
    r12 = v4079;

    // 0x141ed2f32: shr r12, 0x20
    r12 = t38;

    // 0x141ed2f36: shr r12, cl
    r12 = t39;

    // 0x141ed2f39: xor r12, r9
    r12 = t40;

    // 0x141ed2f3c: imul r12, rdi
    r12 = t41;

    // 0x141ed2f43: xor r12, rsi
    r12 = t42;

    // 0x141ed2f68: sete al
    rax = t43;

    // 0x141ed2f6f: setne r8b
    r8 = t44;

    // 0x141ed2f73: mov rax, qword ptr [rbp - 0x30]
    rax = v2673;

    // 0x141ed2f77: mov rdx, qword ptr [rax + 0x1a0]
    rdx = v2742;

    // 0x141ed2f88: mov r10, rdx
    r10 = v4205;

    // 0x141ed2f92: mov rcx, r10
    rcx = v4218;

    // 0x141ed2f99: mov r15, r10
    r15 = v4218;

    // 0x141ed2fa0: shr r15, cl
    r15 = v4233;

    // 0x141ed2fad: mov rax, rdx
    rax = v4205;

    // 0x141ed2fb7: mov rcx, rax
    rcx = v4258;

    // 0x141ed2fbe: mov r12, rax
    r12 = v4258;

    // 0x141ed2ff7: mov r9, rdx
    r9 = v4205;

    // 0x141ed3001: mov rcx, r9
    rcx = v4347;

    // 0x141ed3008: mov r10, r9
    r10 = v4347;

    // 0x141ed3029: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3062;

    // 0x141ed304b: mov rcx, rdx
    rcx = v4432;

    // 0x141ed3052: mov r12, rdx
    r12 = v4432;

    // 0x141ed3087: or r13, qword ptr [rbp - 0x20]
    r13 = v4068;

    // 0x141ed308b: or r8, r13
    r8 = t45;

    // 0x141ed308e: or r11, r8
    r11 = t46;

    // 0x141ed309c: or rcx, rax
    rcx = v4541;

    // 0x141ed30a6: or r11, rcx
    r11 = v4534;

    // 0x141ed30b3: imul rax, r11
    rax = t47;

    // 0x141ed30c1: add rcx, rax
    rcx = t48;

    // 0x141ed30c4: mov rax, qword ptr [rbp - 0x30]
    rax = v2673;

    // 0x141ed30d7: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x141ed30e1: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x141ed30e9: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x141ed30f4: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x141ed3102: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x141ed311e: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x141ed312c: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x141ed3133: mov rdx, qword ptr [rax + 0x198]
    rdx = v2729;

    // 0x141ed314e: mov rax, qword ptr [rbp - 0x38]
    rax = v3218;

    // 0x141ed3152: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3579;

    // 0x141ed3164: mov r10, rcx
    r10 = v4703;

    // 0x141ed3167: mov rsi, rcx
    rsi = v4703;

    // 0x141ed316a: xor r10, rdi
    r10 = t49;

    // 0x141ed316d: imul r10, rdi
    r10 = t50;

    // 0x141ed3171: mov rcx, r10
    rcx = v4759;

    // 0x141ed3174: shr rcx, 0x3c
    rcx = t51;

    // 0x141ed3178: mov rax, r10
    rax = v4759;

    // 0x141ed317b: shr rax, 0x20
    rax = t52;

    // 0x141ed317f: shr rax, cl
    rax = t53;

    // 0x141ed318c: mov r9, rsi
    r9 = v4750;

    // 0x141ed318f: xor r9, rdx
    r9 = t54;

    // 0x141ed3192: imul r9, rdx
    r9 = t55;

    // 0x141ed3196: mov rcx, r9
    rcx = v4799;

    // 0x141ed3199: shr rcx, 0x3c
    rcx = t56;

    // 0x141ed319d: mov rbx, r9
    rbx = v4799;

    // 0x141ed31a0: shr rbx, 0x20
    rbx = t57;

    // 0x141ed31a4: shr rbx, cl
    rbx = t58;

    // 0x141ed31a7: xor rax, r10
    rax = t59;

    // 0x141ed31aa: imul rax, rdi
    rax = t60;

    // 0x141ed31ae: xor rbx, r9
    rbx = t61;

    // 0x141ed31b1: imul rbx, rdx
    rbx = t62;

    // 0x141ed31b5: xor rbx, rax
    rbx = t63;

    // 0x141ed31c2: add rdi, rbx
    rdi = t64;

    // 0x141ed31cf: mov r9, rsi
    r9 = v4750;

    // 0x141ed31d2: xor r9, rdx
    r9 = t65;

    // 0x141ed31d5: imul r9, rdx
    r9 = t66;

    // 0x141ed31d9: mov rcx, r9
    rcx = v4878;

    // 0x141ed31dc: shr rcx, 0x3c
    rcx = t67;

    // 0x141ed31e0: mov r10, r9
    r10 = v4878;

    // 0x141ed31e3: shr r10, 0x20
    r10 = t68;

    // 0x141ed31e7: shr r10, cl
    r10 = t69;

    // 0x141ed31ea: xor r10, r9
    r10 = t70;

    // 0x141ed31ed: imul r10, rdx
    r10 = t71;

    // 0x141ed31f1: xor r10, rax
    r10 = t72;

    // 0x141ed31fe: xor rdx, r10
    rdx = t73;

    // 0x141ed320b: mov r10, rsi
    r10 = v4750;

    // 0x141ed3212: xor r10, r9
    r10 = t74;

    // 0x141ed3215: imul r10, r9
    r10 = t75;

    // 0x141ed3219: mov rcx, r10
    rcx = v4956;

    // 0x141ed321c: shr rcx, 0x3c
    rcx = t76;

    // 0x141ed3220: mov rbx, r10
    rbx = v4956;

    // 0x141ed3223: shr rbx, 0x20
    rbx = t77;

    // 0x141ed3227: shr rbx, cl
    rbx = t78;

    // 0x141ed322a: xor rbx, r10
    rbx = t79;

    // 0x141ed322d: imul rbx, r9
    rbx = t80;

    // 0x141ed3231: xor rbx, rax
    rbx = t81;

    // 0x141ed323e: xor rcx, rbx
    rcx = t82;

    // 0x141ed3243: or rcx, rdx
    rcx = t83;

    // 0x141ed3246: sete bl
    rbx = t84;

    // 0x141ed3253: mov r9, rsi
    r9 = v4750;

    // 0x141ed3256: xor r9, rdx
    r9 = t85;

    // 0x141ed3259: imul r9, rdx
    r9 = t86;

    // 0x141ed325d: mov rcx, r9
    rcx = v5039;

    // 0x141ed3260: shr rcx, 0x3c
    rcx = t87;

    // 0x141ed3264: mov r10, r9
    r10 = v5039;

    // 0x141ed3267: shr r10, 0x20
    r10 = t88;

    // 0x141ed326b: shr r10, cl
    r10 = t89;

    // 0x141ed326e: xor r10, r9
    r10 = t90;

    // 0x141ed3271: imul r10, rdx
    r10 = t91;

    // 0x141ed3275: xor r10, rax
    r10 = t92;

    // 0x141ed328a: sete al
    rax = t93;

    // 0x141ed328d: and eax, ebx
    rax = t94;

    // 0x141ed328f: imul rax, rdi
    rax = t95;

    // 0x141ed3293: mov rsi, rax
    rsi = v5108;

    // 0x141ed3296: mov r11, qword ptr [rbp - 0x18]
    r11 = v2857;

    // 0x141ed329d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2900;

    // 0x141ed32a3: mov r9, rax
    r9 = v5120;

    // 0x141ed32aa: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4147;

    // 0x141ed32be: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3613;

    // 0x141ed32cc: mov rcx, rdi
    rcx = v5171;

    // 0x141ed32d3: mov r10, rdi
    r10 = v5171;

    // 0x141ed32f1: sub rdi, rsi
    rdi = t96;

    // 0x141ed32f4: add rdi, 0xac1bb
    rdi = t97;

    // 0x141ed32fb: imul rdi, r9
    rdi = v5228;

    // 0x141ed32ff: sub r10, rsi
    r10 = t98;

    // 0x141ed3309: mov r9, rsi
    r9 = v5112;

    // 0x141ed330c: mov rcx, r10
    rcx = v5240;

    // 0x141ed330f: sub rcx, rdi
    rcx = t99;

    // 0x141ed331c: add r8, rcx
    r8 = t100;

    // 0x141ed3326: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2964;

    // 0x141ed332d: lea r10, [r9 + rdi]
    r10 = t101;

    // 0x141ed3331: mov r11, r9
    r11 = v5259;

    // 0x141ed3338: add r10, r8
    r10 = v5296;

    // 0x141ed3345: sub r14, r10
    r14 = t102;

    // 0x141ed334f: imul r14, rax
    r14 = v5321;

    // 0x141ed3353: mov rax, qword ptr [rbp - 0x58]
    rax = v4050;

    // 0x141ed3357: or rax, qword ptr [rbp - 0x80]
    rax = t103;

    // 0x141ed335b: sete dl
    rdx = t104;

    // 0x141ed335e: and dl, sil
    rdx = t105;

    // 0x141ed336b: mov rax, qword ptr [rbp - 0x70]
    rax = v3821;

    // 0x141ed336f: xor rax, r9
    rax = t106;

    // 0x141ed3372: imul rax, r9
    rax = t107;

    // 0x141ed3376: mov rcx, rax
    rcx = v5375;

    // 0x141ed3379: shr rcx, 0x3c
    rcx = t108;

    // 0x141ed337d: mov r13, rax
    r13 = v5375;

    // 0x141ed3380: shr r13, 0x20
    r13 = t109;

    // 0x141ed3384: shr r13, cl
    r13 = t110;

    // 0x141ed3387: movzx ecx, dl
    rcx = t111;

    // 0x141ed338a: mov r12, qword ptr [rbp - 0x48]
    r12 = v4188;

    // 0x141ed338e: and r12d, ecx
    r12 = t112;

    // 0x141ed3395: xor r13, rax
    r13 = t113;

    // 0x141ed3398: imul r13, r9
    r13 = t114;

    // 0x141ed339c: xor r13, qword ptr [rbp - 0x68]
    r13 = t115;

    // 0x141ed33a0: mov rsi, r13
    rsi = v5440;

    // 0x141ed33a3: sub rsi, r10
    rsi = t116;

    // 0x141ed33a6: sub rsi, r14
    rsi = t117;

    // 0x141ed33b3: mov rax, qword ptr [rbp - 0xd8]
    rax = v4205;

    // 0x141ed33c1: mov rcx, rax
    rcx = v5476;

    // 0x141ed33c8: mov r9, rax
    r9 = v5476;

    // 0x141ed33dc: add rbx, rsi
    rbx = t118;

    // 0x141ed33df: imul rbx, r12
    rbx = t119;

    // 0x141ed33e3: lea rcx, [r14 + rbx]
    rcx = t120;

    // 0x141ed33f1: sub rsi, r10
    rsi = t121;

    // 0x141ed33f4: sub rsi, rcx
    rsi = t122;

    // 0x141ed3405: mov rdx, r9
    rdx = v5550;

    // 0x141ed3408: sub rdx, r10
    rdx = t123;

    // 0x141ed340b: sub rdx, r14
    rdx = t124;

    // 0x141ed340e: sub rdx, rbx
    rdx = t125;

    // 0x141ed3419: sub rdx, rsi
    rdx = v5586;

    // 0x141ed3426: add r9, rdx
    r9 = t126;

    // 0x141ed3429: mov rax, qword ptr [rbp - 0xb0]
    rax = v4612;

    // 0x141ed3430: add rax, r11
    rax = t127;

    // 0x141ed3437: add rdi, rax
    rdi = t128;

    // 0x141ed343a: add rdi, r8
    rdi = v5637;

    // 0x141ed343d: add rdi, rcx
    rdi = t129;

    // 0x141ed3440: add rdi, rsi
    rdi = v5653;

    // 0x141ed344d: add rax, rdi
    rax = t130;

    // 0x141ed3455: add rax, r9
    rax = v5671;

    // 0x141ed3458: mov r9, rax
    r9 = v5683;

    // 0x141ed346c: imul rax, qword ptr [rbp - 0x20]
    rax = t131;

    // 0x141ed3471: mov rcx, rax
    rcx = v5713;

    // 0x141ed3474: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4638;

    // 0x141ed347b: or rcx, rdi
    rcx = t132;

    // 0x141ed347e: lea r10, [rax + rdi]
    r10 = t133;

    // 0x141ed3482: mov rdx, r10
    rdx = v5728;

    // 0x141ed3485: sub r10, rcx
    r10 = t134;

    // 0x141ed3488: lea r8d, [rax + 1]
    r8 = t135;

    // 0x141ed3490: mov rcx, r10
    rcx = v5732;

    // 0x141ed3493: add rcx, r8
    rcx = t136;

    // 0x141ed3496: mov rsi, r10
    rsi = v5732;

    // 0x141ed3499: and r10d, r8d
    r10 = t137;

    // 0x141ed349c: mov r8, rcx
    r8 = v5756;

    // 0x141ed349f: sub rcx, r10
    rcx = t138;

    // 0x141ed34a2: mov r10, qword ptr [rbp - 0x50]
    r10 = v5142;

    // 0x141ed34a6: or r10, qword ptr [rbp - 0x38]
    r10 = v5120;

    // 0x141ed34aa: mov r11, r10
    r11 = v5786;

    // 0x141ed34ad: mov r10, rax
    r10 = v5713;

    // 0x141ed34ba: and r10, r12
    r10 = t139;

    // 0x141ed34bd: and rdx, r12
    rdx = t140;

    // 0x141ed34c0: and rsi, r12
    rsi = t141;

    // 0x141ed34c3: and r8, r12
    r8 = t142;

    // 0x141ed34c6: shr rdi, 0x26
    rdi = t143;

    // 0x141ed34ca: shr rax, 0x26
    rax = t144;

    // 0x141ed34ce: mov r14d, eax
    r14 = t145;

    // 0x141ed34d1: or r14d, edi
    r14 = t146;

    // 0x141ed34da: seta r15b
    r15 = t147;

    // 0x141ed34e4: seta r10b
    r10 = t148;

    // 0x141ed34e8: and rcx, r12
    rcx = t149;

    // 0x141ed34ee: adc r10d, r14d
    r10 = t150;

    // 0x141ed34f1: add eax, edi
    rax = t151;

    // 0x141ed34f6: adc eax, r15d
    rax = t152;

    // 0x141ed34f9: sub eax, r10d
    rax = t153;

    // 0x141ed34fc: shl rax, 0x26
    rax = t154;

    // 0x141ed3500: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4625;

    // 0x141ed3504: sub rcx, rdx
    rcx = t155;

    // 0x141ed3507: add rcx, rax
    rcx = t156;

    // 0x141ed350a: imul rcx, r11
    rcx = v5962;

    // 0x141ed350e: mov r12, r11
    r12 = v5793;

    // 0x141ed3511: mov rax, qword ptr [rbp - 0xc8]
    rax = v4690;

    // 0x141ed3518: sub rax, rdx
    rax = t157;

    // 0x141ed351b: sub rax, rcx
    rax = t158;

    // 0x141ed351e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5329;

    // 0x141ed3522: imul rax, rdi
    rax = v5986;

    // 0x141ed3526: add rax, rcx
    rax = t159;

    // 0x141ed3529: add rdx, rax
    rdx = t160;

    // 0x141ed352c: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4554;

    // 0x141ed3533: mov rcx, r8
    rcx = v6016;

    // 0x141ed3536: mov r14, qword ptr [rbp - 0x48]
    r14 = v5411;

    // 0x141ed353a: or rcx, r14
    rcx = v6020;

    // 0x141ed353d: neg rax
    rax = t161;

    // 0x141ed3540: imul rax, rcx
    rax = t162;

    // 0x141ed3544: add rax, rdx
    rax = t163;

    // 0x141ed3547: mov r15, qword ptr [rbp - 0x30]
    r15 = v2673;

    // 0x141ed355c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2857;

    // 0x141ed3590: mov dl, byte ptr [rbp - 0x98]
    rdx = t164;

    // 0x141ed3598: mov sil, byte ptr [rbp - 1]
    rsi = t165;

    // 0x141ed359c: or sil, dl
    rsi = t165;

    // 0x141ed359f: and sil, cl
    rsi = t166;

    // 0x141ed35a2: mov rcx, r8
    rcx = v6016;

    // 0x141ed35a5: or rcx, rdi
    rcx = v5994;

    // 0x141ed35ac: or rsi, r14
    rsi = v6020;

    // 0x141ed35af: or rsi, rcx
    rsi = t167;

    // 0x141ed35b6: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4664;

    // 0x141ed35bd: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5741;

    // 0x141ed35c1: sub rcx, rdx
    rcx = t168;

    // 0x141ed35c4: imul rcx, rsi
    rcx = t169;

    // 0x141ed35c8: add rcx, rdx
    rcx = t170;

    // 0x141ed35d2: mov rcx, r12
    rcx = v5974;

    // 0x141ed35d5: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2977;

    // 0x141ed35ff: add r10, rdx
    r10 = v6222;

    // 0x141ed3602: mov rcx, rsi
    rcx = v6243;

    // 0x141ed3605: mov r9, rsi
    r9 = v6243;

    // 0x141ed3608: sub rcx, rdx
    rcx = v6255;

    // 0x141ed360b: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4705;

    // 0x141ed3615: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4718;

    // 0x141ed362f: add rdx, rsi
    rdx = v6267;

    // 0x141ed3632: mov rsi, rdx
    rsi = v6308;

    // 0x141ed364d: mov r8, qword ptr [rbp - 0x108]
    r8 = v3503;

    // 0x141ed3658: add r8, rcx
    r8 = v6326;

    // 0x141ed365b: add rsi, rcx
    rsi = v6328;

    // 0x141ed365e: add rdx, rcx
    rdx = v6320;

    // 0x141ed3661: imul r8, rdi
    r8 = v6332;

    // 0x141ed3665: mov rcx, r10
    rcx = v6247;

    // 0x141ed3668: add rcx, r8
    rcx = v6356;

    // 0x141ed3674: imul rsi, r14
    rsi = t171;

    // 0x141ed3678: add rcx, rsi
    rcx = t172;

    // 0x141ed367b: sub rdx, rsi
    rdx = t173;

    // 0x141ed367e: mov r8, r9
    r8 = v6386;

    // 0x141ed3681: sub r8, rsi
    r8 = t174;

    // 0x141ed368c: add rcx, rdx
    rcx = v6398;

    // 0x141ed368f: sub r8, rdx
    r8 = v6416;

    // 0x141ed3692: mov r14, qword ptr [rbp - 0x28]
    r14 = v4502;

    // 0x141ed369a: add r8, rcx
    r8 = v6428;

    // 0x141ed36bf: mov r8, rbx
    r8 = v6106;

    // 0x141ed36e0: add r15, r13
    r15 = t175;

    // 0x141ed36e3: imul rdi, r12
    rdi = v6518;

    // 0x141ed36f8: mov rcx, r12
    rcx = v5974;

    // 0x141ed36fb: imul rbx, r12
    rbx = v6551;

    // 0x141ed3709: imul rcx, rax
    rcx = v6559;

    // 0x141ed370d: mov r9, rcx
    r9 = v6561;

    // 0x141ed3710: mov rax, qword ptr [rbp - 0x20]
    rax = v4750;

    // 0x141ed3714: imul r12, rax
    r12 = v6567;

    // 0x141ed3722: imul rsi, r12
    rsi = t176;

    // 0x141ed3726: mov r11, rsi
    r11 = v6575;

    // 0x141ed3729: sub r11, rax
    r11 = t177;

    // 0x141ed372c: add rdx, r11
    rdx = t178;

    // 0x141ed372f: mov rax, qword ptr [rbp - 0x10]
    rax = v5329;

    // 0x141ed3733: imul rdx, rax
    rdx = v6589;

    // 0x141ed3748: mov r13, r9
    r13 = v6565;

    // 0x141ed374e: imul rcx, rax
    rcx = v6618;

    // 0x141ed3756: sub rsi, rdx
    rsi = t179;

    // 0x141ed3759: mov r10, rsi
    r10 = v6641;

    // 0x141ed375c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5411;

    // 0x141ed3760: imul r10, rdx
    r10 = t180;

    // 0x141ed3764: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4612;

    // 0x141ed3771: add r15, r9
    r15 = t181;

    // 0x141ed3774: imul r15, rdx
    r15 = t182;

    // 0x141ed377b: mov rax, r13
    rax = v6687;

    // 0x141ed3792: imul r13, rdx
    r13 = t183;

    // 0x141ed3796: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4677;

    // 0x141ed37bd: add rcx, r8
    rcx = v6722;

    // 0x141ed37c0: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6077;

    // 0x141ed37c4: sub rdi, r8
    rdi = v6748;

    // 0x141ed37d4: add rdx, rax
    rdx = v6760;

    // 0x141ed37d7: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4541;

    // 0x141ed37e2: add rcx, rdx
    rcx = v6778;

    // 0x141ed37e5: sub rax, rdx
    rax = v6736;

    // 0x141ed37ec: add rax, rcx
    rax = v6782;

    // 0x141ed37ef: mov r14, qword ptr [rbp - 0x30]
    r14 = v2673;

    // 0x141ed37fa: mov rax, qword ptr [rbp - 0x100]
    rax = v4597;

    // 0x141ed3808: mov rax, qword ptr [rbp - 0x110]
    rax = v2844;

    // 0x141ed380f: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4690;

    // 0x141ed3816: sub rcx, rax
    rcx = t184;

    // 0x141ed3819: imul rcx, qword ptr [rbp - 0x18]
    rcx = t185;

    // 0x141ed381e: add rcx, rax
    rcx = t186;

    // 0x141ed3832: imul rax, r12
    rax = t187;

    // 0x141ed3836: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4750;

    // 0x141ed383a: add rax, rcx
    rax = t188;

    // 0x141ed383d: mov r12, rax
    r12 = v6879;

    // 0x141ed3840: mov rax, rcx
    rax = v6877;

    // 0x141ed3843: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4205;

    // 0x141ed384a: sub rax, rdx
    rax = t189;

    // 0x141ed3855: add rax, rdx
    rax = v6891;

    // 0x141ed3866: add rcx, r11
    rcx = t190;

    // 0x141ed3869: mov r8, qword ptr [rbp - 0x90]
    r8 = v6599;

    // 0x141ed3870: sub rcx, r8
    rcx = t191;

    // 0x141ed3873: mov rax, r12
    rax = v6887;

    // 0x141ed3876: add rax, r8
    rax = t192;

    // 0x141ed3879: sub rcx, r10
    rcx = t193;

    // 0x141ed387c: sub rsi, r10
    rsi = t194;

    // 0x141ed387f: add rax, r10
    rax = t195;

    // 0x141ed3886: sub rsi, rcx
    rsi = v6955;

    // 0x141ed3889: add rax, rcx
    rax = v6963;

    // 0x141ed388c: mov r8, qword ptr [rbp - 0x28]
    r8 = v4502;

    // 0x141ed3894: add rax, rsi
    rax = v6983;

    // 0x141ed389e: sub r9, r15
    r9 = t196;

    // 0x141ed38ab: add rax, r9
    rax = t197;

    // 0x141ed38ae: add r15, qword ptr [rbp - 0x98]
    r15 = t198;

    // 0x141ed38b9: mov r11, rdi
    r11 = v6776;

    // 0x141ed38bc: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4705;

    // 0x141ed38c3: sub rcx, r15
    rcx = t199;

    // 0x141ed38c6: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6106;

    // 0x141ed38ca: sub rcx, rdi
    rcx = t200;

    // 0x141ed38cd: sub rcx, rax
    rcx = v7060;

    // 0x141ed38d0: mov rsi, rcx
    rsi = v7068;

    // 0x141ed38dd: add rcx, rsi
    rcx = t201;

    // 0x141ed38e0: add r15, rdi
    r15 = t202;

    // 0x141ed38e3: add r15, rax
    r15 = v7088;

    // 0x141ed38f0: add rax, r15
    rax = t203;

    // 0x141ed38f7: add rax, rcx
    rax = v7106;

    // 0x141ed3908: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5259;

    // 0x141ed390c: sub rax, rsi
    rax = t204;

    // 0x141ed390f: imul rax, qword ptr [rbp - 0x38]
    rax = v7141;

    // 0x141ed3914: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5240;

    // 0x141ed391b: sub rdi, rax
    rdi = t205;

    // 0x141ed3928: add rcx, rdi
    rcx = t206;

    // 0x141ed3930: mov rdi, rdx
    rdi = v6891;

    // 0x141ed3933: sub rdi, rsi
    rdi = t207;

    // 0x141ed3940: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4612;

    // 0x141ed394a: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4651;

    // 0x141ed3954: add rsi, rcx
    rsi = v7201;

    // 0x141ed3957: sub rdi, rax
    rdi = t208;

    // 0x141ed395a: sub rdi, rsi
    rdi = t209;

    // 0x141ed3967: add rsi, rdi
    rsi = t210;

    // 0x141ed396a: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5618;

    // 0x141ed396e: add rdi, r10
    rdi = t211;

    // 0x141ed3971: add rdi, rax
    rdi = t212;

    // 0x141ed3974: add rdi, rcx
    rdi = v7253;

    // 0x141ed3981: add rax, rdi
    rax = t213;

    // 0x141ed3988: add rax, rsi
    rax = v7271;

    // 0x141ed399d: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6687;

    // 0x141ed39a4: sub rcx, r13
    rcx = t214;

    // 0x141ed39b1: add rax, rcx
    rax = t215;

    // 0x141ed39b8: sub rcx, rax
    rcx = v7323;

    // 0x141ed39bb: mov rdx, rcx
    rdx = v7345;

    // 0x141ed39c8: add rcx, rdx
    rcx = t216;

    // 0x141ed39d6: add rbx, r13
    rbx = t217;

    // 0x141ed39d9: add rbx, rax
    rbx = v7385;

    // 0x141ed39dc: add rbx, rcx
    rbx = v7393;

    // 0x141ed39e9: add rax, rbx
    rax = t218;

    // 0x141ed39ec: add rax, qword ptr [rbp - 0x70]
    rax = t219;

    // 0x141ed39f0: mov r12, r14
    r12 = v6810;

    // 0x141ed39fa: pop rbp
    rbp = v2057;

    // 0x14041d708: mov rsp, r12
    rsp = v7427;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6041;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    r9 = v6201;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6450;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v6802;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6823;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6852;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6997;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14041d718: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t220;
    *(uint8_t*)0x7fff001fee4e = t221;
    *(uint8_t*)0x7fff001fee4d = t222;
    *(uint8_t*)0x7fff001fee4c = t223;
    *(uint8_t*)0x7fff001fee4b = t224;
    *(uint8_t*)0x7fff001fee4a = t225;
    *(uint8_t*)0x7fff001fee49 = t226;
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
    *(uint8_t*)0x7fff001fee77 = t227;
    *(uint8_t*)0x7fff001fee76 = t228;
    *(uint8_t*)0x7fff001fee75 = t229;
    *(uint8_t*)0x7fff001fee74 = t230;
    *(uint8_t*)0x7fff001fee73 = t231;
    *(uint8_t*)0x7fff001fee72 = t232;
    *(uint8_t*)0x7fff001fee71 = t233;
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
    *(uint8_t*)0x7fff001fee97 = t234;
    *(uint8_t*)0x7fff001fee96 = t235;
    *(uint8_t*)0x7fff001fee95 = t236;
    *(uint8_t*)0x7fff001fee94 = t237;
    *(uint8_t*)0x7fff001fee93 = t238;
    *(uint8_t*)0x7fff001fee92 = t239;
    *(uint8_t*)0x7fff001fee91 = t240;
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
    *(uint8_t*)0x7fff001feecf = t241;
    *(uint8_t*)0x7fff001feece = t242;
    *(uint8_t*)0x7fff001feecd = t243;
    *(uint8_t*)0x7fff001feecc = t244;
    *(uint8_t*)0x7fff001feecb = t245;
    *(uint8_t*)0x7fff001feeca = t246;
    *(uint8_t*)0x7fff001feec9 = t247;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t248;
    *(uint8_t*)0x7fff001fee26 = t249;
    *(uint8_t*)0x7fff001fee25 = t250;
    *(uint8_t*)0x7fff001fee24 = t251;
    *(uint8_t*)0x7fff001fee23 = t252;
    *(uint8_t*)0x7fff001fee22 = t253;
    *(uint8_t*)0x7fff001fee21 = t254;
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
    *(uint8_t*)0x7fff001fef2f = t255;
    *(uint8_t*)0x7fff001fef2e = t256;
    *(uint8_t*)0x7fff001fef2d = t257;
    *(uint8_t*)0x7fff001fef2c = t258;
    *(uint8_t*)0x7fff001fef2b = t259;
    *(uint8_t*)0x7fff001fef2a = t260;
    *(uint8_t*)0x7fff001fef29 = t261;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t262;
    *(uint8_t*)0x7fff001fef3e = t263;
    *(uint8_t*)0x7fff001fef3d = t264;
    *(uint8_t*)0x7fff001fef3c = t265;
    *(uint8_t*)0x7fff001fef3b = t266;
    *(uint8_t*)0x7fff001fef3a = t267;
    *(uint8_t*)0x7fff001fef39 = t268;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t269;
    *(uint8_t*)0x7fff001fef46 = t270;
    *(uint8_t*)0x7fff001fef45 = t271;
    *(uint8_t*)0x7fff001fef44 = t272;
    *(uint8_t*)0x7fff001fef43 = t273;
    *(uint8_t*)0x7fff001fef42 = t274;
    *(uint8_t*)0x7fff001fef41 = t275;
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
    *(uint8_t*)0x7fff001fef67 = t276;
    *(uint8_t*)0x7fff001fef66 = t277;
    *(uint8_t*)0x7fff001fef65 = t278;
    *(uint8_t*)0x7fff001fef64 = t279;
    *(uint8_t*)0x7fff001fef63 = t280;
    *(uint8_t*)0x7fff001fef62 = t281;
    *(uint8_t*)0x7fff001fef61 = t282;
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
    *(uint8_t*)0x7fff001fef97 = t283;
    *(uint8_t*)0x7fff001fef96 = t284;
    *(uint8_t*)0x7fff001fef95 = t285;
    *(uint8_t*)0x7fff001fef94 = t286;
    *(uint8_t*)0x7fff001fef93 = t287;
    *(uint8_t*)0x7fff001fef92 = t288;
    *(uint8_t*)0x7fff001fef91 = t289;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t290;
    *(uint8_t*)0x7fff001fef9e = t291;
    *(uint8_t*)0x7fff001fef9d = t292;
    *(uint8_t*)0x7fff001fef9c = t293;
    *(uint8_t*)0x7fff001fef9b = t294;
    *(uint8_t*)0x7fff001fef9a = t295;
    *(uint8_t*)0x7fff001fef99 = t296;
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
    *(uint8_t*)0x7fff001fefb7 = t297;
    *(uint8_t*)0x7fff001fefb6 = t298;
    *(uint8_t*)0x7fff001fefb5 = t299;
    *(uint8_t*)0x7fff001fefb4 = t300;
    *(uint8_t*)0x7fff001fefb3 = t301;
    *(uint8_t*)0x7fff001fefb2 = t302;
    *(uint8_t*)0x7fff001fefb1 = t303;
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

    // 0x140457a7a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1418f5ec0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1418f5ece: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1418f5ee0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1418f5ef2: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x89;
    *(uint8_t*)0x7fff001fefee = 0x94;
    *(uint8_t*)0x7fff001fefed = 0x9;
    *(uint8_t*)0x7fff001fefec = 0xd5;
    *(uint8_t*)0x7fff001fefeb = 0x43;
    *(uint8_t*)0x7fff001fefea = 0x1a;
    *(uint8_t*)0x7fff001fefe9 = 0xcf;
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1418f5f07: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x141ed2b12: push rbp
    *(uint8_t*)0x7fff001fee37 = t276;
    *(uint8_t*)0x7fff001fee36 = t277;
    *(uint8_t*)0x7fff001fee35 = t278;
    *(uint8_t*)0x7fff001fee34 = t279;
    *(uint8_t*)0x7fff001fee33 = t280;
    *(uint8_t*)0x7fff001fee32 = t281;
    *(uint8_t*)0x7fff001fee31 = t282;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ed2b25: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v2831;

    // 0x141ed2b34: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t304;
    *(uint8_t*)0x7fff001fed26 = t305;
    *(uint8_t*)0x7fff001fed25 = t306;
    *(uint8_t*)0x7fff001fed24 = t307;
    *(uint8_t*)0x7fff001fed23 = t308;
    *(uint8_t*)0x7fff001fed22 = t309;
    *(uint8_t*)0x7fff001fed21 = t310;
    *(uint64_t*)0x7fff001fed20 = v2844;

    // 0x141ed2b57: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x4ddf4a9bb8b6d2b3;

    // 0x141ed2b6e: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x4ddf4a9bb8b6d2b4;

    // 0x141ed2b75: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2900;

    // 0x141ed2b8a: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xaf553da6de17ccd;

    // 0x141ed2b91: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2934;

    // 0x141ed2ba2: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xaf553da6de17cce;

    // 0x141ed2ba9: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2964;

    // 0x141ed2bc2: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2857;

    // 0x141ed2bef: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xbb73f2eefdf1f0e4;

    // 0x141ed2bf8: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3062;

    // 0x141ed2c07: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x141ed2c78: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t311;
    *(uint8_t*)0x7fff001fedfe = t312;
    *(uint8_t*)0x7fff001fedfd = t313;
    *(uint8_t*)0x7fff001fedfc = t314;
    *(uint8_t*)0x7fff001fedfb = t315;
    *(uint8_t*)0x7fff001fedfa = t316;
    *(uint8_t*)0x7fff001fedf9 = t317;
    *(uint64_t*)0x7fff001fedf8 = v3218;

    // 0x141ed2ca2: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v2977;

    // 0x141ed2cbf: cmp rax, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ed2cff: cmp r10, r11
    *(bytes<0>*)<sym> = v3141;

    // 0x141ed2d06: cmp rcx, r11
    *(bytes<0>*)<sym> = v3172;

    // 0x141ed2d2f: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ed2d46: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x2e;
    *(uint8_t*)0x7fff001fed2e = 0xd8;
    *(uint8_t*)0x7fff001fed2d = 0x22;
    *(uint8_t*)0x7fff001fed2c = 0xd5;
    *(uint8_t*)0x7fff001fed2b = 0xd1;
    *(uint8_t*)0x7fff001fed2a = 0xcf;
    *(uint8_t*)0x7fff001fed29 = 0x33;
    *(uint64_t*)0x7fff001fed28 = v3503;

    // 0x141ed2d88: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v3579;

    // 0x141ed2ddf: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v3613;

    // 0x141ed2ec0: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t318;
    *(uint8_t*)0x7fff001fedb6 = t319;
    *(uint8_t*)0x7fff001fedb5 = t320;
    *(uint8_t*)0x7fff001fedb4 = t321;
    *(uint8_t*)0x7fff001fedb3 = t322;
    *(uint8_t*)0x7fff001fedb2 = t323;
    *(uint8_t*)0x7fff001fedb1 = t324;
    *(uint64_t*)0x7fff001fedb0 = v3941;

    // 0x141ed2ed2: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t325;
    *(uint8_t*)0x7fff001fedc6 = t326;
    *(uint8_t*)0x7fff001fedc5 = t327;
    *(uint8_t*)0x7fff001fedc4 = t328;
    *(uint8_t*)0x7fff001fedc3 = t329;
    *(uint8_t*)0x7fff001fedc2 = t330;
    *(uint8_t*)0x7fff001fedc1 = t331;
    *(uint64_t*)0x7fff001fedc0 = v3821;

    // 0x141ed2efb: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t332;
    *(uint8_t*)0x7fff001fedce = t333;
    *(uint8_t*)0x7fff001fedcd = t334;
    *(uint8_t*)0x7fff001fedcc = t335;
    *(uint8_t*)0x7fff001fedcb = t336;
    *(uint8_t*)0x7fff001fedca = t337;
    *(uint8_t*)0x7fff001fedc9 = t338;
    *(uint64_t*)0x7fff001fedc8 = v3910;

    // 0x141ed2f0f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t339;
    *(uint8_t*)0x7fff001fedde = t340;
    *(uint8_t*)0x7fff001feddd = t341;
    *(uint8_t*)0x7fff001feddc = t342;
    *(uint8_t*)0x7fff001feddb = t343;
    *(uint8_t*)0x7fff001fedda = t344;
    *(uint8_t*)0x7fff001fedd9 = t345;
    *(uint64_t*)0x7fff001fedd8 = v4050;

    // 0x141ed2f4e: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4147;

    // 0x141ed2f52: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141ed2f65: cmp r12, rcx
    *(bytes<0>*)<sym> = t346;

    // 0x141ed2f6b: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4188;

    // 0x141ed2ff0: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x7f;
    *(uint8_t*)0x7fff001fed5e = 0x9f;
    *(uint8_t*)0x7fff001fed5d = 0xe7;
    *(uint8_t*)0x7fff001fed5c = 0x9a;
    *(uint8_t*)0x7fff001fed5b = 0xa8;
    *(uint8_t*)0x7fff001fed5a = 0xe6;
    *(uint8_t*)0x7fff001fed59 = 0x94;
    *(uint64_t*)0x7fff001fed58 = v4205;

    // 0x141ed3073: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc36aa0d427aef3b5;

    // 0x141ed3083: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4502;

    // 0x141ed3095: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4541;

    // 0x141ed309f: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4554;

    // 0x141ed30d0: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4597;

    // 0x141ed30da: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x85;
    *(uint8_t*)0x7fff001fed86 = 0x9c;
    *(uint8_t*)0x7fff001fed85 = 0xd5;
    *(uint8_t*)0x7fff001fed84 = 0x16;
    *(uint8_t*)0x7fff001fed83 = 0xd0;
    *(uint8_t*)0x7fff001fed82 = 0xc6;
    *(uint8_t*)0x7fff001fed81 = 0x8c;
    *(uint64_t*)0x7fff001fed80 = v4612;

    // 0x141ed30e5: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t347;
    *(uint8_t*)0x7fff001fedd6 = t348;
    *(uint8_t*)0x7fff001fedd5 = t349;
    *(uint8_t*)0x7fff001fedd4 = t350;
    *(uint8_t*)0x7fff001fedd3 = t351;
    *(uint8_t*)0x7fff001fedd2 = t352;
    *(uint8_t*)0x7fff001fedd1 = t353;
    *(uint64_t*)0x7fff001fedd0 = v4625;

    // 0x141ed30ed: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t354;
    *(uint8_t*)0x7fff001fed56 = t355;
    *(uint8_t*)0x7fff001fed55 = t356;
    *(uint8_t*)0x7fff001fed54 = t357;
    *(uint8_t*)0x7fff001fed53 = t358;
    *(uint8_t*)0x7fff001fed52 = t359;
    *(uint8_t*)0x7fff001fed51 = t360;
    *(uint64_t*)0x7fff001fed50 = v4638;

    // 0x141ed30fb: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v4651;

    // 0x141ed3109: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t361;
    *(uint8_t*)0x7fff001fed46 = t362;
    *(uint8_t*)0x7fff001fed45 = t363;
    *(uint8_t*)0x7fff001fed44 = t364;
    *(uint8_t*)0x7fff001fed43 = t365;
    *(uint8_t*)0x7fff001fed42 = t366;
    *(uint8_t*)0x7fff001fed41 = t367;
    *(uint64_t*)0x7fff001fed40 = v4664;

    // 0x141ed3117: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4677;

    // 0x141ed3125: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t368;
    *(uint8_t*)0x7fff001fed6e = t369;
    *(uint8_t*)0x7fff001fed6d = t370;
    *(uint8_t*)0x7fff001fed6c = t371;
    *(uint8_t*)0x7fff001fed6b = t372;
    *(uint8_t*)0x7fff001fed6a = t373;
    *(uint8_t*)0x7fff001fed69 = t374;
    *(uint64_t*)0x7fff001fed68 = v4690;

    // 0x141ed313a: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0xe1;
    *(uint8_t*)0x7fff001fed76 = 0x35;
    *(uint8_t*)0x7fff001fed75 = 0xc4;
    *(uint8_t*)0x7fff001fed74 = 0x28;
    *(uint8_t*)0x7fff001fed73 = 0xf9;
    *(uint8_t*)0x7fff001fed72 = 0x9b;
    *(uint8_t*)0x7fff001fed71 = 0x71;
    *(uint64_t*)0x7fff001fed70 = v4705;

    // 0x141ed3147: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v4718;

    // 0x141ed3156: mov qword ptr [rbx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x2e;
    *(uint8_t*)0x7fff001ff00e = 0xd8;
    *(uint8_t*)0x7fff001ff00d = 0x22;
    *(uint8_t*)0x7fff001ff00c = 0xd5;
    *(uint8_t*)0x7fff001ff00b = 0xd1;
    *(uint8_t*)0x7fff001ff00a = 0xcf;
    *(uint8_t*)0x7fff001ff009 = 0x33;
    *(uint64_t*)0x7fff001ff008 = v4733;

    // 0x141ed320e: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t375;
    *(uint8_t*)0x7fff001fee16 = t376;
    *(uint8_t*)0x7fff001fee15 = t377;
    *(uint8_t*)0x7fff001fee14 = t378;
    *(uint8_t*)0x7fff001fee13 = t379;
    *(uint8_t*)0x7fff001fee12 = t380;
    *(uint8_t*)0x7fff001fee11 = t381;
    *(uint64_t*)0x7fff001fee10 = v4750;

    // 0x141ed3282: cmp r10, rax
    *(bytes<0>*)<sym> = t382;

    // 0x141ed328d: and eax, ebx
    *(bytes<0>*)<sym> = t383;

    // 0x141ed32a6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5120;

    // 0x141ed32b0: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5142;

    // 0x141ed3302: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t384;
    *(uint8_t*)0x7fff001fedae = t385;
    *(uint8_t*)0x7fff001fedad = t386;
    *(uint8_t*)0x7fff001fedac = t387;
    *(uint8_t*)0x7fff001fedab = t388;
    *(uint8_t*)0x7fff001fedaa = t389;
    *(uint8_t*)0x7fff001feda9 = t390;
    *(uint64_t*)0x7fff001feda8 = v5240;

    // 0x141ed3334: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t391;
    *(uint8_t*)0x7fff001fedbe = t392;
    *(uint8_t*)0x7fff001fedbd = t393;
    *(uint8_t*)0x7fff001fedbc = t394;
    *(uint8_t*)0x7fff001fedbb = t395;
    *(uint8_t*)0x7fff001fedba = t396;
    *(uint8_t*)0x7fff001fedb9 = t397;
    *(uint64_t*)0x7fff001fedb8 = v5259;

    // 0x141ed334b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5329;

    // 0x141ed3387: movzx ecx, dl
    *(bytes<0>*)<sym> = t398;
    *(bytes<0>*)<sym> = t399;

    // 0x141ed338e: and r12d, ecx
    *(bytes<0>*)<sym> = t400;

    // 0x141ed3391: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t401;
    *(uint8_t*)0x7fff001fedee = t402;
    *(uint8_t*)0x7fff001feded = t403;
    *(uint8_t*)0x7fff001fedec = t404;
    *(uint8_t*)0x7fff001fedeb = t405;
    *(uint8_t*)0x7fff001fedea = t406;
    *(uint8_t*)0x7fff001fede9 = t407;
    *(uint64_t*)0x7fff001fede8 = v5411;

    // 0x141ed3401: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x7c;
    *(uint8_t*)0x7fff001fedf6 = 0xbc;
    *(uint8_t*)0x7fff001fedf5 = 0xb9;
    *(uint8_t*)0x7fff001fedf4 = 0xa4;
    *(uint8_t*)0x7fff001fedf3 = 0x8d;
    *(uint8_t*)0x7fff001fedf2 = 0x17;
    *(uint8_t*)0x7fff001fedf1 = 0xc2;
    *(uint64_t*)0x7fff001fedf0 = v5550;

    // 0x141ed3433: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t408;
    *(uint8_t*)0x7fff001fedb6 = t409;
    *(uint8_t*)0x7fff001fedb5 = t410;
    *(uint8_t*)0x7fff001fedb4 = t411;
    *(uint8_t*)0x7fff001fedb3 = t412;
    *(uint8_t*)0x7fff001fedb2 = t413;
    *(uint8_t*)0x7fff001fedb1 = t414;
    *(uint64_t*)0x7fff001fedb0 = v5618;

    // 0x141ed345b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t415;
    *(uint8_t*)0x7fff001fedc6 = t416;
    *(uint8_t*)0x7fff001fedc5 = t417;
    *(uint8_t*)0x7fff001fedc4 = t418;
    *(uint8_t*)0x7fff001fedc3 = t419;
    *(uint8_t*)0x7fff001fedc2 = t420;
    *(uint8_t*)0x7fff001fedc1 = t421;
    *(uint64_t*)0x7fff001fedc0 = v5683;

    // 0x141ed3488: lea r8d, [rax + 1]
    *(bytes<0>*)<sym> = t422;

    // 0x141ed348c: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t423;
    *(uint8_t*)0x7fff001fedde = t424;
    *(uint8_t*)0x7fff001feddd = t425;
    *(uint8_t*)0x7fff001feddc = t426;
    *(uint8_t*)0x7fff001feddb = t427;
    *(uint8_t*)0x7fff001fedda = t428;
    *(uint8_t*)0x7fff001fedd9 = t429;
    *(uint64_t*)0x7fff001fedd8 = v5741;

    // 0x141ed3499: and r10d, r8d
    *(bytes<0>*)<sym> = t430;

    // 0x141ed34ce: mov r14d, eax
    *(bytes<0>*)<sym> = t431;

    // 0x141ed34d1: or r14d, edi
    *(bytes<0>*)<sym> = t432;

    // 0x141ed34d7: cmp r10, rdx
    *(bytes<0>*)<sym> = t433;

    // 0x141ed34e1: cmp rsi, rdx
    *(bytes<0>*)<sym> = t434;

    // 0x141ed34eb: cmp r8, rcx
    *(bytes<0>*)<sym> = t435;

    // 0x141ed34ee: adc r10d, r14d
    *(bytes<0>*)<sym> = t436;

    // 0x141ed34f1: add eax, edi
    *(bytes<0>*)<sym> = t437;

    // 0x141ed34f3: cmp r8, rsi
    *(bytes<0>*)<sym> = t438;

    // 0x141ed34f6: adc eax, r15d
    *(bytes<0>*)<sym> = t439;

    // 0x141ed34f9: sub eax, r10d
    *(bytes<0>*)<sym> = t440;

    // 0x141ed354b: mov qword ptr [r15], r9
    *(uint8_t*)0x7fff001fee47 = t441;
    *(uint8_t*)0x7fff001fee46 = t442;
    *(uint8_t*)0x7fff001fee45 = t443;
    *(uint8_t*)0x7fff001fee44 = t444;
    *(uint8_t*)0x7fff001fee43 = t445;
    *(uint8_t*)0x7fff001fee42 = t446;
    *(uint8_t*)0x7fff001fee41 = t447;
    *(uint64_t*)0x7fff001fee40 = v5691;

    // 0x141ed354e: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t448;
    *(uint8_t*)0x7fff001fee4e = t449;
    *(uint8_t*)0x7fff001fee4d = t450;
    *(uint8_t*)0x7fff001fee4c = t451;
    *(uint8_t*)0x7fff001fee4b = t452;
    *(uint8_t*)0x7fff001fee4a = t453;
    *(uint8_t*)0x7fff001fee49 = t454;
    *(uint64_t*)0x7fff001fee48 = v6041;

    // 0x141ed3563: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xd2;
    *(uint8_t*)0x7fff001fedce = 0x5e;
    *(uint8_t*)0x7fff001fedcd = 0x85;
    *(uint8_t*)0x7fff001fedcc = 0x86;
    *(uint8_t*)0x7fff001fedcb = 0x59;
    *(uint8_t*)0x7fff001fedca = 0x91;
    *(uint8_t*)0x7fff001fedc9 = 0x8;
    *(uint64_t*)0x7fff001fedc8 = v6077;

    // 0x141ed35b2: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t455;
    *(uint8_t*)0x7fff001fee1e = t456;
    *(uint8_t*)0x7fff001fee1d = t457;
    *(uint8_t*)0x7fff001fee1c = t458;
    *(uint8_t*)0x7fff001fee1b = t459;
    *(uint8_t*)0x7fff001fee1a = t460;
    *(uint8_t*)0x7fff001fee19 = t461;
    *(uint64_t*)0x7fff001fee18 = v6167;

    // 0x141ed35cb: mov qword ptr [r15 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t462;
    *(uint8_t*)0x7fff001fef2e = t463;
    *(uint8_t*)0x7fff001fef2d = t464;
    *(uint8_t*)0x7fff001fef2c = t465;
    *(uint8_t*)0x7fff001fef2b = t466;
    *(uint8_t*)0x7fff001fef2a = t467;
    *(uint8_t*)0x7fff001fef29 = t468;
    *(uint64_t*)0x7fff001fef28 = v6201;

    // 0x141ed3624: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6286;

    // 0x141ed369d: mov qword ptr [r15 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t469;
    *(uint8_t*)0x7fff001fef36 = t470;
    *(uint8_t*)0x7fff001fef35 = t471;
    *(uint8_t*)0x7fff001fef34 = t472;
    *(uint8_t*)0x7fff001fef33 = t473;
    *(uint8_t*)0x7fff001fef32 = t474;
    *(uint8_t*)0x7fff001fef31 = t475;
    *(uint64_t*)0x7fff001fef30 = v6450;

    // 0x141ed36c2: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0xf8;
    *(uint8_t*)0x7fff001fedd6 = 0x77;
    *(uint8_t*)0x7fff001fedd5 = 0xd2;
    *(uint8_t*)0x7fff001fedd4 = 0x5d;
    *(uint8_t*)0x7fff001fedd3 = 0xd0;
    *(uint8_t*)0x7fff001fedd2 = 0x57;
    *(uint8_t*)0x7fff001fedd1 = 0xd1;
    *(uint64_t*)0x7fff001fedd0 = v6106;

    // 0x141ed36e7: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x78;
    *(uint8_t*)0x7fff001fed9e = 0xa0;
    *(uint8_t*)0x7fff001fed9d = 0x62;
    *(uint8_t*)0x7fff001fed9c = 0x89;
    *(uint8_t*)0x7fff001fed9b = 0xeb;
    *(uint8_t*)0x7fff001fed9a = 0xc9;
    *(uint8_t*)0x7fff001fed99 = 0x19;
    *(uint64_t*)0x7fff001fed98 = v6536;

    // 0x141ed3737: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t476;
    *(uint8_t*)0x7fff001feda6 = t477;
    *(uint8_t*)0x7fff001feda5 = t478;
    *(uint8_t*)0x7fff001feda4 = t479;
    *(uint8_t*)0x7fff001feda3 = t480;
    *(uint8_t*)0x7fff001feda2 = t481;
    *(uint8_t*)0x7fff001feda1 = t482;
    *(uint64_t*)0x7fff001feda0 = v6599;

    // 0x141ed3752: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0xe5;
    *(uint8_t*)0x7fff001fee26 = 0x72;
    *(uint8_t*)0x7fff001fee25 = 0xca;
    *(uint8_t*)0x7fff001fee24 = 0xf2;
    *(uint8_t*)0x7fff001fee23 = 0x4;
    *(uint8_t*)0x7fff001fee22 = 0x18;
    *(uint8_t*)0x7fff001fee21 = 0xa2;
    *(uint64_t*)0x7fff001fee20 = v6626;

    // 0x141ed377e: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0xe2;
    *(uint8_t*)0x7fff001fed96 = 0xf5;
    *(uint8_t*)0x7fff001fed95 = 0xb0;
    *(uint8_t*)0x7fff001fed94 = 0x74;
    *(uint8_t*)0x7fff001fed93 = 0x18;
    *(uint8_t*)0x7fff001fed92 = 0x6c;
    *(uint8_t*)0x7fff001fed91 = 0x52;
    *(uint64_t*)0x7fff001fed90 = v6687;

    // 0x141ed37f3: mov qword ptr [r14 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v6802;

    // 0x141ed3801: mov qword ptr [r14 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6823;

    // 0x141ed3821: mov qword ptr [r14 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t483;
    *(uint8_t*)0x7fff001fef96 = t484;
    *(uint8_t*)0x7fff001fef95 = t485;
    *(uint8_t*)0x7fff001fef94 = t486;
    *(uint8_t*)0x7fff001fef93 = t487;
    *(uint8_t*)0x7fff001fef92 = t488;
    *(uint8_t*)0x7fff001fef91 = t489;
    *(uint64_t*)0x7fff001fef90 = v6852;

    // 0x141ed3897: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t490;
    *(uint8_t*)0x7fff001fefb6 = t491;
    *(uint8_t*)0x7fff001fefb5 = t492;
    *(uint8_t*)0x7fff001fefb4 = t493;
    *(uint8_t*)0x7fff001fefb3 = t494;
    *(uint8_t*)0x7fff001fefb2 = t495;
    *(uint8_t*)0x7fff001fefb1 = t496;
    *(uint64_t*)0x7fff001fefb0 = v6997;

    // 0x141ed38fa: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t497;
    *(uint8_t*)0x7fff001fefde = t498;
    *(uint8_t*)0x7fff001fefdd = t499;
    *(uint8_t*)0x7fff001fefdc = t500;
    *(uint8_t*)0x7fff001fefdb = t501;
    *(uint8_t*)0x7fff001fefda = t502;
    *(uint8_t*)0x7fff001fefd9 = t503;
    *(uint64_t*)0x7fff001fefd8 = v7118;

    // 0x141ed398b: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t504;
    *(uint8_t*)0x7fff001fefe6 = t505;
    *(uint8_t*)0x7fff001fefe5 = t506;
    *(uint8_t*)0x7fff001fefe4 = t507;
    *(uint8_t*)0x7fff001fefe3 = t508;
    *(uint8_t*)0x7fff001fefe2 = t509;
    *(uint8_t*)0x7fff001fefe1 = t510;
    *(uint64_t*)0x7fff001fefe0 = v7283;

    // 0x141ed3996: mov qword ptr [r14 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0xeb;
    *(uint8_t*)0x7fff001feff6 = 0x7c;
    *(uint8_t*)0x7fff001feff5 = 0x63;
    *(uint8_t*)0x7fff001feff4 = 0x6b;
    *(uint8_t*)0x7fff001feff3 = 0x5f;
    *(uint8_t*)0x7fff001feff2 = 0x9f;
    *(uint8_t*)0x7fff001feff1 = 0x1d;
    *(uint64_t*)0x7fff001feff0 = v7302;

    // 0x14041d70b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xd7;
    *(uint64_t*)0x7fff001fee38 = 0x14041d710;

    // 0x14041d718: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xd7;
    *(uint64_t*)0x7fff001feff8 = 0x14041d71c;

    // 0x2ed822d5d1cf330c: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t511;
    *(uint8_t*)0x2ed822d5d1cf330c = t511;

    // 0x2ed822d5d1cf330e: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t512;
    *(uint8_t*)0x2ed822d5d1cf330c = t512;

    // 0x2ed822d5d1cf3310: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t513;
    *(uint8_t*)0x2ed822d5d1cf330c = t513;

    // 0x2ed822d5d1cf3312: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t514;
    *(uint8_t*)0x2ed822d5d1cf330c = t514;

    // 0x2ed822d5d1cf3314: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t515;
    *(uint8_t*)0x2ed822d5d1cf330c = t515;

    // 0x2ed822d5d1cf3316: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t516;
    *(uint8_t*)0x2ed822d5d1cf330c = t516;

    // 0x2ed822d5d1cf3318: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t517;
    *(uint8_t*)0x2ed822d5d1cf330c = t517;

    // 0x2ed822d5d1cf331a: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t518;
    *(uint8_t*)0x2ed822d5d1cf330c = t518;

    // 0x2ed822d5d1cf331c: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t519;
    *(uint8_t*)0x2ed822d5d1cf330c = t519;

    // 0x2ed822d5d1cf331e: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t520;
    *(uint8_t*)0x2ed822d5d1cf330c = t520;

    // 0x2ed822d5d1cf3320: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t521;
    *(uint8_t*)0x2ed822d5d1cf330c = t521;

    // 0x2ed822d5d1cf3322: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t522;
    *(uint8_t*)0x2ed822d5d1cf330c = t522;

    // 0x2ed822d5d1cf3324: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t523;
    *(uint8_t*)0x2ed822d5d1cf330c = t523;

    // 0x2ed822d5d1cf3326: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t524;
    *(uint8_t*)0x2ed822d5d1cf330c = t524;

    // 0x2ed822d5d1cf3328: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t525;
    *(uint8_t*)0x2ed822d5d1cf330c = t525;

    // 0x2ed822d5d1cf332a: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t526;
    *(uint8_t*)0x2ed822d5d1cf330c = t526;

    // 0x2ed822d5d1cf332c: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t527;
    *(uint8_t*)0x2ed822d5d1cf330c = t527;

    // 0x2ed822d5d1cf332e: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t528;
    *(uint8_t*)0x2ed822d5d1cf330c = t528;

    // 0x2ed822d5d1cf3330: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t529;
    *(uint8_t*)0x2ed822d5d1cf330c = t529;

    // 0x2ed822d5d1cf3332: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t530;
    *(uint8_t*)0x2ed822d5d1cf330c = t530;

    // 0x2ed822d5d1cf3334: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t531;
    *(uint8_t*)0x2ed822d5d1cf330c = t531;

    // 0x2ed822d5d1cf3336: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t532;
    *(uint8_t*)0x2ed822d5d1cf330c = t532;

    // 0x2ed822d5d1cf3338: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t533;
    *(uint8_t*)0x2ed822d5d1cf330c = t533;

    // 0x2ed822d5d1cf333a: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t534;
    *(uint8_t*)0x2ed822d5d1cf330c = t534;

    // 0x2ed822d5d1cf333c: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t535;
    *(uint8_t*)0x2ed822d5d1cf330c = t535;

    // 0x2ed822d5d1cf333e: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t536;
    *(uint8_t*)0x2ed822d5d1cf330c = t536;

    // 0x2ed822d5d1cf3340: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t537;
    *(uint8_t*)0x2ed822d5d1cf330c = t537;

    // 0x2ed822d5d1cf3342: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t538;
    *(uint8_t*)0x2ed822d5d1cf330c = t538;

    // 0x2ed822d5d1cf3344: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t539;
    *(uint8_t*)0x2ed822d5d1cf330c = t539;

    // 0x2ed822d5d1cf3346: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t540;
    *(uint8_t*)0x2ed822d5d1cf330c = t540;

    // 0x2ed822d5d1cf3348: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t541;
    *(uint8_t*)0x2ed822d5d1cf330c = t541;

    // 0x2ed822d5d1cf334a: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t542;
    *(uint8_t*)0x2ed822d5d1cf330c = t542;

    // 0x2ed822d5d1cf334c: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t543;
    *(uint8_t*)0x2ed822d5d1cf330c = t543;

    // 0x2ed822d5d1cf334e: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t544;
    *(uint8_t*)0x2ed822d5d1cf330c = t544;

    // 0x2ed822d5d1cf3350: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t545;
    *(uint8_t*)0x2ed822d5d1cf330c = t545;

    // 0x2ed822d5d1cf3352: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t546;
    *(uint8_t*)0x2ed822d5d1cf330c = t546;

    // 0x2ed822d5d1cf3354: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t547;
    *(uint8_t*)0x2ed822d5d1cf330c = t547;

    // 0x2ed822d5d1cf3356: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t548;
    *(uint8_t*)0x2ed822d5d1cf330c = t548;

    // 0x2ed822d5d1cf3358: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t549;
    *(uint8_t*)0x2ed822d5d1cf330c = t549;

    // 0x2ed822d5d1cf335a: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t550;
    *(uint8_t*)0x2ed822d5d1cf330c = t550;

    // 0x2ed822d5d1cf335c: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t551;
    *(uint8_t*)0x2ed822d5d1cf330c = t551;

    // 0x2ed822d5d1cf335e: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t552;
    *(uint8_t*)0x2ed822d5d1cf330c = t552;

    // 0x2ed822d5d1cf3360: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t553;
    *(uint8_t*)0x2ed822d5d1cf330c = t553;
```
