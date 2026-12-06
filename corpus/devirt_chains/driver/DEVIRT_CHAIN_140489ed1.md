# Devirtualized pseudocode — chain driver_140489ed1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140489ed1` |
| seed | `0x301fbb69b0b4327b` |
| insns_emulated | `3587` |
| expected_insns | `920` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4749e42421f6dac` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 878 |
| raw mem_writes | 6247 |
| stmts after lifting | 1999 |
| constant-only writes before fold | 1130 |
| constant-only writes after fold  | 1130 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 589 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0x4749e42421f5952
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4749e42421f6dae
```

## CSE common sub-expressions

```
    t1 = (v2919 - v2941)
    t2 = (v2934 + v2943)
    t3 = (v2972 + v2951)
    t4 = (v3130 + v2959)
    t5 = (v3145 + v3137)
    t6 = (v3762 + v3731)
    t7 = (v3777 + v3769)
    t8 = (v3845 + v3731)
    t9 = (v3860 + v3852)
   t10 = (v3931 + v3731)
   t11 = (v3946 + v3938)
   t12 = (v4157 - v4051)
   t13 = (v4159 + v4150)
   t14 = (v4167 - v4077)
   t15 = (v4179 - v4175)
   t16 = (v4195 + v4187)
   t17 = (v4034 - v4472)
   t18 = (v4931 - v4927)
   t19 = (v4971 ^ v4967)
   t20 = (v4973 * v4967)
   t21 = (v4984 >> 0x3c)
   t22 = (v4993 >> 0x20)
   t23 = (v4995 >> (zext<64>(extract<7:0>(v4986)) & 0x3f))
   t24 = (v5002 ^ v4980)
   t25 = (v5018 ^ v5016)
   t26 = (v5020 * v5016)
   t27 = (v5031 >> 0x3c)
   t28 = (v5040 >> 0x20)
   t29 = (v5042 >> (zext<64>(extract<7:0>(v5033)) & 0x3f))
   t30 = (v5009 * v4967)
   t31 = (v5049 ^ v5027)
   t32 = (v5060 * v5016)
   t33 = (v5067 ^ v5056)
   t34 = (v5080 ^ v5078)
   t35 = (v5082 * v5078)
   t36 = (v5093 >> 0x3c)
   t37 = (v5102 >> 0x20)
   t38 = (v5104 >> (zext<64>(extract<7:0>(v5095)) & 0x3f))
   t39 = (v5118 + v5071)
   t40 = (v5111 ^ v5089)
   t41 = (v5128 * v5078)
   t42 = (v5135 ^ v5056)
   t43 = (v5146 ^ v5139)
   t44 = (v5157 ^ v5155)
   t45 = (v5159 * v5155)
   t46 = (v5170 >> 0x3c)
   t47 = (v5179 >> 0x20)
   t48 = (v5181 >> (zext<64>(extract<7:0>(v5172)) & 0x3f))
   t49 = (v5188 ^ v5166)
   t50 = (v5195 * v5155)
   t51 = (v5202 ^ v5056)
   t52 = (v5213 ^ v5206)
   t53 = (v5215 | v5148)
   t54 = concat(0x0, ((v5234 == 1) ? 0x1 : 0x0))
   t55 = (v5240 ^ v5238)
   t56 = (v5242 * v5238)
   t57 = (v5253 >> 0x3c)
   t58 = (v5262 >> 0x20)
   t59 = (v5264 >> (zext<64>(extract<7:0>(v5255)) & 0x3f))
   t60 = (v5271 ^ v5249)
   t61 = (v5291 * v5238)
   t62 = (v5298 ^ v5056)
   t63 = concat(0x0, ((v5324 == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v5372)
   t65 = (v5120 * v5380)
   t66 = (v5555 - v5538)
   t67 = (v5578 + v5538)
   t68 = (v5750 - v5742)
   t69 = (v5760 + v5752)
   t70 = (v5776 ^ v5774)
   t71 = (v5778 * v5774)
   t72 = (v5789 >> 0x3c)
   t73 = (v5798 >> 0x20)
   t74 = (v5800 >> (zext<64>(extract<7:0>(v5791)) & 0x3f))
   t75 = (v5807 ^ v5785)
   t76 = (v5822 * v5774)
   t77 = (v5835 ^ v5833)
   t78 = (v5837 * v5833)
   t79 = (v5848 >> 0x3c)
   t80 = (v5857 >> 0x20)
   t81 = (v5859 >> (zext<64>(extract<7:0>(v5850)) & 0x3f))
   t82 = (v5866 ^ v5844)
   t83 = (v5873 * v5833)
   t84 = (v5829 ^ v5880)
   t85 = (v5891 ^ v5884)
   t86 = (v5902 ^ v5900)
   t87 = (v5904 * v5900)
   t88 = (v5915 >> 0x3c)
   t89 = (v5924 >> 0x20)
   t90 = (v5926 >> (zext<64>(extract<7:0>(v5917)) & 0x3f))
   t91 = (v5933 ^ v5911)
   t92 = (v5940 * v5900)
   t93 = (v5947 ^ v5880)
   t94 = (v5960 ^ v5958)
   t95 = (v5962 * v5958)
   t96 = (v5973 >> 0x3c)
   t97 = (v5982 >> 0x20)
   t98 = (v5984 >> (zext<64>(extract<7:0>(v5975)) & 0x3f))
   t99 = (v5998 ^ v5951)
  t100 = (v6000 | v5893)
  t101 = (v5991 ^ v5969)
  t102 = (v6014 * v5958)
  t103 = (v6021 ^ v5880)
  t104 = (v6032 ^ v6025)
  t105 = (v6052 - v5814)
  t106 = (v6034 | v6007)
  t107 = concat(0x0, ((v6084 == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v6090)
  t109 = (v6111 ^ v6109)
  t110 = (v6113 * v6109)
  t111 = (v6124 >> 0x3c)
  t112 = (v6133 >> 0x20)
  t113 = (v6135 >> (zext<64>(extract<7:0>(v6126)) & 0x3f))
  t114 = (v6142 ^ v6120)
  t115 = (v6149 * v6109)
  t116 = (v6156 ^ v5880)
  t117 = (v6160 - v5814)
  t118 = (v6167 - v6075)
  t119 = (v6183 + v6175)
  t120 = (v6197 ^ v6193)
  t121 = (v6199 * v6193)
  t122 = (v6210 >> 0x3c)
  t123 = (v6219 >> 0x20)
  t124 = (v6221 >> (zext<64>(extract<7:0>(v6212)) & 0x3f))
  t125 = (v6228 ^ v6206)
  t126 = (v6244 ^ v6242)
  t127 = (v6246 * v6242)
  t128 = (v6257 >> 0x3c)
  t129 = (v6266 >> 0x20)
  t130 = (v6268 >> (zext<64>(extract<7:0>(v6259)) & 0x3f))
  t131 = (v6235 * v6193)
  t132 = (v6275 ^ v6253)
  t133 = (v6286 * v6242)
  t134 = (v6282 ^ v6293)
  t135 = (v6306 ^ v6304)
  t136 = (v6308 * v6304)
  t137 = (v6319 >> 0x3c)
  t138 = (v6328 >> 0x20)
  t139 = (v6330 >> (zext<64>(extract<7:0>(v6321)) & 0x3f))
  t140 = (v6344 ^ v6297)
  t141 = (v6337 ^ v6315)
  t142 = (v6353 * v6304)
  t143 = (v6360 ^ v6293)
  t144 = (v6371 ^ v6364)
  t145 = (v6185 * v6091)
  t146 = (v6075 + v6380)
  t147 = (v6395 + v5814)
  t148 = (v6405 - v6397)
  t149 = (v6373 | v6346)
  t150 = concat(extract<63:8>(v6432), ((v6437 == 1) ? 0x1 : 0x0))
  t151 = concat(extract<63:8>(v6432), 0x0)
  t152 = (v6450 ^ v6448)
  t153 = (v6452 * v6448)
  t154 = (v6463 >> 0x3c)
  t155 = (v6472 >> 0x20)
  t156 = (v6474 >> (zext<64>(extract<7:0>(v6465)) & 0x3f))
  t157 = (v6481 ^ v6459)
  t158 = (v6488 * v6448)
  t159 = (v6495 ^ v6293)
  t160 = concat(0x0, ((v6521 == 1) ? 0x1 : 0x0))
  t161 = (v6195 ^ v6534)
  t162 = (v6536 * v6534)
  t163 = (v6547 >> 0x3c)
  t164 = (v6556 >> 0x20)
  t165 = (v6558 >> (zext<64>(extract<7:0>(v6549)) & 0x3f))
  t166 = (v6565 ^ v6543)
  t167 = (v6572 * v6534)
  t168 = (v6579 ^ v6293)
  t169 = (v6590 - v5814)
  t170 = (v6592 - v6075)
  t171 = (v6600 - v6380)
  t172 = (v6624 + v6616)
  t173 = (v6397 + v2831)
  t174 = (v6650 + v6642)
  t175 = (v6773 * v5373)
  t176 = (v6779 + v6775)
  t177 = (v6775 - v6789)
  t178 = (v6801 + v6793)
  t179 = (v6824 | v6062)
  t180 = zext<?>(v6844)
  t181 = (v6847 - v6845)
  t182 = (v6857 + v6845)
  t183 = (v6583 - v6871)
  t184 = (v6911 + v6903)
  t185 = (v6934 - v6869)
  t186 = (v6936 * v6826)
  t187 = (v6952 - v6869)
  t188 = (v6959 - v6944)
  t189 = (v6975 + v6967)
  t190 = (v6944 + v6869)
  t191 = (v7086 * v7094)
  t192 = (v7066 + v7096)
  t193 = (v7076 - v7096)
  t194 = (v7139 * v7141)
  t195 = (v7170 - v7141)
  t196 = (v6817 | v7094)
  t197 = (v7180 * v7172)
  t198 = (v7187 + v7141)
  t199 = -(v7240)
  t200 = (v7330 * v5373)
  t201 = (v7344 + v7336)
  t202 = (v7346 * v7094)
  t203 = (v7336 - v7354)
  t204 = (v7366 + v7358)
  t205 = (v7332 + v2982)
  t206 = (v7380 + v6789)
  t207 = (v7396 + v7354)
  t208 = (v7420 + v7412)
  t209 = (v7422 + v6664)
  t210 = extract<63:56>(v2048)
  t211 = extract<55:48>(v2048)
  t212 = extract<47:40>(v2048)
  t213 = extract<39:32>(v2048)
  t214 = extract<31:24>(v2048)
  t215 = extract<23:16>(v2048)
  t216 = extract<15:8>(v2048)
  t217 = extract<63:56>(v2050)
  t218 = extract<55:48>(v2050)
  t219 = extract<47:40>(v2050)
  t220 = extract<39:32>(v2050)
  t221 = extract<31:24>(v2050)
  t222 = extract<23:16>(v2050)
  t223 = extract<15:8>(v2050)
  t224 = extract<63:56>(v2054)
  t225 = extract<55:48>(v2054)
  t226 = extract<47:40>(v2054)
  t227 = extract<39:32>(v2054)
  t228 = extract<31:24>(v2054)
  t229 = extract<23:16>(v2054)
  t230 = extract<15:8>(v2054)
  t231 = extract<63:56>(v2058)
  t232 = extract<55:48>(v2058)
  t233 = extract<47:40>(v2058)
  t234 = extract<39:32>(v2058)
  t235 = extract<31:24>(v2058)
  t236 = extract<23:16>(v2058)
  t237 = extract<15:8>(v2058)
  t238 = extract<63:56>(v2056)
  t239 = extract<55:48>(v2056)
  t240 = extract<47:40>(v2056)
  t241 = extract<39:32>(v2056)
  t242 = extract<31:24>(v2056)
  t243 = extract<23:16>(v2056)
  t244 = extract<15:8>(v2056)
  t245 = extract<63:56>(v2051)
  t246 = extract<55:48>(v2051)
  t247 = extract<47:40>(v2051)
  t248 = extract<39:32>(v2051)
  t249 = extract<31:24>(v2051)
  t250 = extract<23:16>(v2051)
  t251 = extract<15:8>(v2051)
  t252 = extract<63:56>(v2053)
  t253 = extract<55:48>(v2053)
  t254 = extract<47:40>(v2053)
  t255 = extract<39:32>(v2053)
  t256 = extract<31:24>(v2053)
  t257 = extract<23:16>(v2053)
  t258 = extract<15:8>(v2053)
  t259 = extract<63:56>(v2055)
  t260 = extract<55:48>(v2055)
  t261 = extract<47:40>(v2055)
  t262 = extract<39:32>(v2055)
  t263 = extract<31:24>(v2055)
  t264 = extract<23:16>(v2055)
  t265 = extract<15:8>(v2055)
  t266 = extract<63:56>(v2057)
  t267 = extract<55:48>(v2057)
  t268 = extract<47:40>(v2057)
  t269 = extract<39:32>(v2057)
  t270 = extract<31:24>(v2057)
  t271 = extract<23:16>(v2057)
  t272 = extract<15:8>(v2057)
  t273 = extract<63:56>(v2403)
  t274 = extract<55:48>(v2403)
  t275 = extract<47:40>(v2403)
  t276 = extract<39:32>(v2403)
  t277 = extract<31:24>(v2403)
  t278 = extract<23:16>(v2403)
  t279 = extract<15:8>(v2403)
  t280 = extract<63:56>(v2059)
  t281 = extract<55:48>(v2059)
  t282 = extract<47:40>(v2059)
  t283 = extract<39:32>(v2059)
  t284 = extract<31:24>(v2059)
  t285 = extract<23:16>(v2059)
  t286 = extract<15:8>(v2059)
  t287 = extract<63:56>(v2049)
  t288 = extract<55:48>(v2049)
  t289 = extract<47:40>(v2049)
  t290 = extract<39:32>(v2049)
  t291 = extract<31:24>(v2049)
  t292 = extract<23:16>(v2049)
  t293 = extract<15:8>(v2049)
  t294 = extract<63:56>(v2844)
  t295 = extract<55:48>(v2844)
  t296 = extract<47:40>(v2844)
  t297 = extract<39:32>(v2844)
  t298 = extract<31:24>(v2844)
  t299 = extract<23:16>(v2844)
  t300 = extract<15:8>(v2844)
  t301 = extract<63:56>(v2870)
  t302 = extract<55:48>(v2870)
  t303 = extract<47:40>(v2870)
  t304 = extract<39:32>(v2870)
  t305 = extract<31:24>(v2870)
  t306 = extract<23:16>(v2870)
  t307 = extract<15:8>(v2870)
  t308 = extract<63:56>(v2919)
  t309 = extract<55:48>(v2919)
  t310 = extract<47:40>(v2919)
  t311 = extract<39:32>(v2919)
  t312 = extract<31:24>(v2919)
  t313 = extract<23:16>(v2919)
  t314 = extract<15:8>(v2919)
  t315 = extract<63:56>(v2943)
  t316 = extract<55:48>(v2943)
  t317 = extract<47:40>(v2943)
  t318 = extract<39:32>(v2943)
  t319 = extract<31:24>(v2943)
  t320 = extract<23:16>(v2943)
  t321 = extract<15:8>(v2943)
  t322 = extract<63:56>(v3014)
  t323 = extract<55:48>(v3014)
  t324 = extract<47:40>(v3014)
  t325 = extract<39:32>(v3014)
  t326 = extract<31:24>(v3014)
  t327 = extract<23:16>(v3014)
  t328 = extract<15:8>(v3014)
  t329 = extract<63:56>(v3027)
  t330 = extract<55:48>(v3027)
  t331 = extract<47:40>(v3027)
  t332 = extract<39:32>(v3027)
  t333 = extract<31:24>(v3027)
  t334 = extract<23:16>(v3027)
  t335 = extract<15:8>(v3027)
  t336 = extract<63:56>(v3040)
  t337 = extract<55:48>(v3040)
  t338 = extract<47:40>(v3040)
  t339 = extract<39:32>(v3040)
  t340 = extract<31:24>(v3040)
  t341 = extract<23:16>(v3040)
  t342 = extract<15:8>(v3040)
  t343 = extract<63:56>(v3793)
  t344 = extract<55:48>(v3793)
  t345 = extract<47:40>(v3793)
  t346 = extract<39:32>(v3793)
  t347 = extract<31:24>(v3793)
  t348 = extract<23:16>(v3793)
  t349 = extract<15:8>(v3793)
  t350 = extract<63:56>(v3874)
  t351 = extract<55:48>(v3874)
  t352 = extract<47:40>(v3874)
  t353 = extract<39:32>(v3874)
  t354 = extract<31:24>(v3874)
  t355 = extract<23:16>(v3874)
  t356 = extract<15:8>(v3874)
  t357 = extract<63:56>(v3960)
  t358 = extract<55:48>(v3960)
  t359 = extract<47:40>(v3960)
  t360 = extract<39:32>(v3960)
  t361 = extract<31:24>(v3960)
  t362 = extract<23:16>(v3960)
  t363 = extract<15:8>(v3960)
  t364 = (v5302 - v5309)
  t365 = (extract<31:0>(v5328) & extract<31:0>(v5236))
  t366 = extract<63:56>(v5373)
  t367 = extract<55:48>(v5373)
  t368 = extract<47:40>(v5373)
  t369 = extract<39:32>(v5373)
  t370 = extract<31:24>(v5372)
  t371 = extract<23:16>(v5372)
  t372 = extract<15:8>(v5372)
  t373 = (extract<31:0>(v6088) & 0x1)
  t374 = extract<63:56>(v6091)
  t375 = extract<55:48>(v6091)
  t376 = extract<47:40>(v6091)
  t377 = extract<39:32>(v6091)
  t378 = extract<31:24>(v6090)
  t379 = extract<23:16>(v6090)
  t380 = extract<15:8>(v6090)
  t381 = (v6499 - v6506)
  t382 = extract<63:56>(v6664)
  t383 = extract<55:48>(v6664)
  t384 = extract<47:40>(v6664)
  t385 = extract<39:32>(v6664)
  t386 = extract<31:24>(v6664)
  t387 = extract<23:16>(v6664)
  t388 = extract<15:8>(v6664)
  t389 = extract<63:56>(v6826)
  t390 = extract<55:48>(v6826)
  t391 = extract<47:40>(v6826)
  t392 = extract<39:32>(v6826)
  t393 = extract<31:24>(v6826)
  t394 = extract<23:16>(v6826)
  t395 = extract<15:8>(v6826)
  t396 = extract<31:0>(v2919)
  t397 = extract<63:56>(v7007)
  t398 = extract<55:48>(v7007)
  t399 = extract<47:40>(v7007)
  t400 = extract<39:32>(v7007)
  t401 = extract<31:24>(v7007)
  t402 = extract<23:16>(v7007)
  t403 = extract<15:8>(v7007)
  t404 = extract<63:56>(v6997)
  t405 = extract<55:48>(v6997)
  t406 = extract<47:40>(v6997)
  t407 = extract<39:32>(v6997)
  t408 = extract<31:24>(v6997)
  t409 = extract<23:16>(v6997)
  t410 = extract<15:8>(v6997)
  t411 = extract<63:56>(v7120)
  t412 = extract<55:48>(v7120)
  t413 = extract<47:40>(v7120)
  t414 = extract<39:32>(v7120)
  t415 = extract<31:24>(v7120)
  t416 = extract<23:16>(v7120)
  t417 = extract<15:8>(v7120)
  t418 = extract<63:56>(v7151)
  t419 = extract<55:48>(v7151)
  t420 = extract<47:40>(v7151)
  t421 = extract<39:32>(v7151)
  t422 = extract<31:24>(v7151)
  t423 = extract<23:16>(v7151)
  t424 = extract<15:8>(v7151)
  t425 = extract<63:56>(v7266)
  t426 = extract<55:48>(v7266)
  t427 = extract<47:40>(v7266)
  t428 = extract<39:32>(v7266)
  t429 = extract<31:24>(v7266)
  t430 = extract<23:16>(v7266)
  t431 = extract<15:8>(v7266)
  t432 = extract<7:0>(v7496)
  t433 = (0x2 * extract<7:0>(v7496))
  t434 = (0x3 * extract<7:0>(v7496))
  t435 = (0x4 * extract<7:0>(v7496))
  t436 = (0x5 * extract<7:0>(v7496))
  t437 = (0x6 * extract<7:0>(v7496))
  t438 = (0x7 * extract<7:0>(v7496))
  t439 = (0x8 * extract<7:0>(v7496))
  t440 = (0x9 * extract<7:0>(v7496))
  t441 = (0xa * extract<7:0>(v7496))
  t442 = (0xb * extract<7:0>(v7496))
  t443 = (0xc * extract<7:0>(v7496))
  t444 = (0xd * extract<7:0>(v7496))
  t445 = (0xe * extract<7:0>(v7496))
  t446 = (0xf * extract<7:0>(v7496))
  t447 = (0x10 * extract<7:0>(v7496))
  t448 = (0x11 * extract<7:0>(v7496))
  t449 = (0x12 * extract<7:0>(v7496))
  t450 = (0x13 * extract<7:0>(v7496))
  t451 = (0x14 * extract<7:0>(v7496))
  t452 = (0x15 * extract<7:0>(v7496))
  t453 = (0x16 * extract<7:0>(v7496))
  t454 = (0x17 * extract<7:0>(v7496))
  t455 = (0x18 * extract<7:0>(v7496))
  t456 = (0x19 * extract<7:0>(v7496))
  t457 = (0x1a * extract<7:0>(v7496))
  t458 = (0x1b * extract<7:0>(v7496))
  t459 = (0x1c * extract<7:0>(v7496))
  t460 = (0x1d * extract<7:0>(v7496))
  t461 = (0x1e * extract<7:0>(v7496))
  t462 = (0x1f * extract<7:0>(v7496))
  t463 = (0x20 * extract<7:0>(v7496))
  t464 = (0x21 * extract<7:0>(v7496))
  t465 = (0x22 * extract<7:0>(v7496))
  t466 = (0x23 * extract<7:0>(v7496))
  t467 = (0x24 * extract<7:0>(v7496))
  t468 = (0x25 * extract<7:0>(v7496))
  t469 = (0x26 * extract<7:0>(v7496))
  t470 = (0x27 * extract<7:0>(v7496))
  t471 = (0x28 * extract<7:0>(v7496))
  t472 = (0x29 * extract<7:0>(v7496))
  t473 = (0x2a * extract<7:0>(v7496))
  t474 = (0x2b * extract<7:0>(v7496))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401ff78f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a1ea01: mov rbp, rsp
    rbp = v2809;

    // 0x140a1ea0b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140a1ea13: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140a1ea2b: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140a1ea37: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140a1ea43: mov r8, qword ptr [r12 + 0x1b0]
    r8 = v2770;

    // 0x140a1ea5d: mov rdx, rcx
    rdx = v2915;

    // 0x140a1ea60: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140a1ea80: sub rcx, r15
    rcx = t1;

    // 0x140a1ea83: add rax, rcx
    rax = t2;

    // 0x140a1ea86: mov rsi, rcx
    rsi = v2943;

    // 0x140a1ea97: add rcx, rax
    rcx = t3;

    // 0x140a1ea9a: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140a1eaaa: mov rdi, rdx
    rdi = v2917;

    // 0x140a1eaad: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140a1eab9: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x140a1eac5: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140a1ead4: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140a1eaef: mov rax, qword ptr [r12 + 0x1a8]
    rax = v2755;

    // 0x140a1eb2d: add rax, rsi
    rax = t4;

    // 0x140a1eb3a: add rdx, rax
    rdx = t5;

    // 0x140a1eb3d: mov rbx, rdx
    rbx = v3147;

    // 0x140a1eb40: mov rsi, rdi
    rsi = v2999;

    // 0x140a1eb4b: mov r8, qword ptr [rcx + r15]
    r8 = v3001;

    // 0x140a1eb4f: mov rcx, r8
    rcx = v3174;

    // 0x140a1eb65: mov r14, rdx
    r14 = v3194;

    // 0x140a1eb73: add r14, rdi
    r14 = v3207;

    // 0x140a1eb80: mov r9, r13
    r9 = v3226;

    // 0x140a1eb92: add r9, rcx
    r9 = v3239;

    // 0x140a1eb95: mov r11, r9
    r11 = v3254;

    // 0x140a1eb98: add r9, r14
    r9 = v3211;

    // 0x140a1eba2: mov rcx, r14
    rcx = v3272;

    // 0x140a1eba9: add r9, rcx
    r9 = v3278;

    // 0x140a1ebcc: mov rsi, r10
    rsi = v3324;

    // 0x140a1ebde: add rdx, rcx
    rdx = v3337;

    // 0x140a1ebe1: mov rax, rdx
    rax = v3348;

    // 0x140a1ec03: add r14, rdx
    r14 = v3348;

    // 0x140a1ec11: add rsi, rdi
    rsi = v3365;

    // 0x140a1ec14: mov rcx, rsi
    rcx = v3436;

    // 0x140a1ec1a: add rsi, r9
    rsi = v3285;

    // 0x140a1ec1d: add rsi, r12
    rsi = v3395;

    // 0x140a1ec20: add rsi, rdx
    rsi = v3434;

    // 0x140a1ec26: mov r14, rsi
    r14 = v3477;

    // 0x140a1ec4e: add r9, r12
    r9 = v3395;

    // 0x140a1ec51: add r9, rdx
    r9 = v3434;

    // 0x140a1ec69: add r10, rbx
    r10 = v3511;

    // 0x140a1ec6c: add r10, r13
    r10 = v3504;

    // 0x140a1ec8d: add rcx, rax
    rcx = v3642;

    // 0x140a1eca5: mov rdx, rax
    rdx = v3654;

    // 0x140a1ecbd: mov rax, qword ptr [rbp - 0x38]
    rax = v3293;

    // 0x140a1ecc5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2999;

    // 0x140a1ecc9: mov rax, rdx
    rax = v3727;

    // 0x140a1eccc: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2943;

    // 0x140a1ecd4: mov r11, qword ptr [rbp - 0x48]
    r11 = v2896;

    // 0x140a1ecf2: add rax, rsi
    rax = t6;

    // 0x140a1ecff: add rcx, rax
    rcx = t7;

    // 0x140a1ed06: mov r12, rdx
    r12 = v3727;

    // 0x140a1ed09: mov rax, qword ptr [rbp - 8]
    rax = v3014;

    // 0x140a1ed1e: mov rax, qword ptr [rbp - 0x58]
    rax = v2982;

    // 0x140a1ed42: add rcx, rsi
    rcx = t8;

    // 0x140a1ed4f: add rdi, rcx
    rdi = t9;

    // 0x140a1ed56: mov rcx, qword ptr [rdx + r15]
    rcx = v3793;

    // 0x140a1ed93: add rcx, rsi
    rcx = t10;

    // 0x140a1eda0: add rdi, rcx
    rdi = t11;

    // 0x140a1eda7: mov rcx, qword ptr [rdx + r15]
    rcx = v3874;

    // 0x140a1edf0: mov r13, qword ptr [rax + r15]
    r13 = v3960;

    // 0x140a1edfc: mov rax, qword ptr [rbp - 0x68]
    rax = v2883;

    // 0x140a1ee13: imul r14, rsi
    r14 = v4069;

    // 0x140a1ee2a: mov rdi, rsi
    rdi = v4098;

    // 0x140a1ee5e: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2919;

    // 0x140a1ee62: sub rsi, rax
    rsi = t12;

    // 0x140a1ee65: add rsi, rdx
    rsi = t13;

    // 0x140a1ee68: imul rcx, rdi
    rcx = v4140;

    // 0x140a1ee6c: sub rsi, r14
    rsi = t14;

    // 0x140a1ee6f: sub rsi, rcx
    rsi = t15;

    // 0x140a1ee7c: add rdx, rsi
    rdx = t16;

    // 0x140a1ee89: mov r15, r12
    r15 = v3791;

    // 0x140a1ee8c: add r14, rdx
    r14 = v4213;

    // 0x140a1ee8f: mov r9, qword ptr [rbp - 0x20]
    r9 = v3001;

    // 0x140a1ee93: mov rcx, r9
    rcx = v4235;

    // 0x140a1eea4: mov rax, rcx
    rax = v4239;

    // 0x140a1eeaa: mov rdi, rax
    rdi = v4250;

    // 0x140a1eead: mov r8, rdx
    r8 = v4251;

    // 0x140a1eed0: add rax, rdi
    rax = v4255;

    // 0x140a1eedf: mov rdi, rax
    rdi = v4287;

    // 0x140a1eee5: add rdi, rdi
    rdi = v4307;

    // 0x140a1eee8: lea r8, [rax + rcx]
    r8 = v4303;

    // 0x140a1eeec: mov rsi, r8
    rsi = v4322;

    // 0x140a1eeef: sub r8, rdi
    r8 = v4322;

    // 0x140a1eef6: mov rdx, rax
    rdx = v4287;

    // 0x140a1ef3c: mov rdi, r9
    rdi = v4235;

    // 0x140a1ef4d: mov rax, rdi
    rax = v4454;

    // 0x140a1ef53: mov rcx, rax
    rcx = v4465;

    // 0x140a1ef6b: mov rdx, r9
    rdx = v4235;

    // 0x140a1ef87: add rax, rcx
    rax = v4470;

    // 0x140a1efba: mov rcx, rax
    rcx = v4534;

    // 0x140a1efc6: mov r11, rax
    r11 = v4534;

    // 0x140a1effc: mov r9, rax
    r9 = v4534;

    // 0x140a1f063: imul rax, qword ptr [rbp - 8]
    rax = v4919;

    // 0x140a1f068: sub r13, r12
    r13 = t17;

    // 0x140a1f06b: sub r13, rax
    r13 = t18;

    // 0x140a1f075: add r13, rax
    r13 = v4947;

    // 0x140a1f082: mov r11, qword ptr [rbp - 0x28]
    r11 = v2870;

    // 0x140a1f086: mov rsi, r11
    rsi = v4969;

    // 0x140a1f089: xor rsi, rax
    rsi = t19;

    // 0x140a1f08c: imul rsi, rax
    rsi = t20;

    // 0x140a1f090: mov rcx, rsi
    rcx = v4980;

    // 0x140a1f093: shr rcx, 0x3c
    rcx = t21;

    // 0x140a1f097: mov rdx, rsi
    rdx = v4980;

    // 0x140a1f09a: shr rdx, 0x20
    rdx = t22;

    // 0x140a1f09e: shr rdx, cl
    rdx = t23;

    // 0x140a1f0a1: xor rdx, rsi
    rdx = t24;

    // 0x140a1f0ae: mov r8, r11
    r8 = v4969;

    // 0x140a1f0b1: xor r8, rdi
    r8 = t25;

    // 0x140a1f0b4: imul r8, rdi
    r8 = t26;

    // 0x140a1f0b8: mov rcx, r8
    rcx = v5027;

    // 0x140a1f0bb: shr rcx, 0x3c
    rcx = t27;

    // 0x140a1f0bf: mov rsi, r8
    rsi = v5027;

    // 0x140a1f0c2: shr rsi, 0x20
    rsi = t28;

    // 0x140a1f0c6: shr rsi, cl
    rsi = t29;

    // 0x140a1f0c9: imul rdx, rax
    rdx = t30;

    // 0x140a1f0cd: xor rsi, r8
    rsi = t31;

    // 0x140a1f0d0: imul rsi, rdi
    rsi = t32;

    // 0x140a1f0d4: xor rsi, rdx
    rsi = t33;

    // 0x140a1f0e1: mov r8, r11
    r8 = v4969;

    // 0x140a1f0e4: xor r8, rdi
    r8 = t34;

    // 0x140a1f0e7: imul r8, rdi
    r8 = t35;

    // 0x140a1f0eb: mov rcx, r8
    rcx = v5089;

    // 0x140a1f0ee: shr rcx, 0x3c
    rcx = t36;

    // 0x140a1f0f2: mov r9, r8
    r9 = v5089;

    // 0x140a1f0f5: shr r9, 0x20
    r9 = t37;

    // 0x140a1f0f9: shr r9, cl
    r9 = t38;

    // 0x140a1f106: add rax, rsi
    rax = t39;

    // 0x140a1f109: xor r9, r8
    r9 = t40;

    // 0x140a1f10c: imul r9, rdi
    r9 = t41;

    // 0x140a1f110: xor r9, rdx
    r9 = t42;

    // 0x140a1f11d: xor rsi, r9
    rsi = t43;

    // 0x140a1f12a: mov r8, r11
    r8 = v4969;

    // 0x140a1f12d: xor r8, rdi
    r8 = t44;

    // 0x140a1f130: imul r8, rdi
    r8 = t45;

    // 0x140a1f134: mov rcx, r8
    rcx = v5166;

    // 0x140a1f137: shr rcx, 0x3c
    rcx = t46;

    // 0x140a1f13b: mov r9, r8
    r9 = v5166;

    // 0x140a1f13e: shr r9, 0x20
    r9 = t47;

    // 0x140a1f142: shr r9, cl
    r9 = t48;

    // 0x140a1f145: xor r9, r8
    r9 = t49;

    // 0x140a1f148: imul r9, rdi
    r9 = t50;

    // 0x140a1f14c: xor r9, rdx
    r9 = t51;

    // 0x140a1f159: xor rcx, r9
    rcx = t52;

    // 0x140a1f15e: or rcx, rsi
    rcx = t53;

    // 0x140a1f161: sete dil
    rdi = t54;

    // 0x140a1f16f: mov r8, r11
    r8 = v4969;

    // 0x140a1f172: xor r8, rsi
    r8 = t55;

    // 0x140a1f175: imul r8, rsi
    r8 = t56;

    // 0x140a1f179: mov rcx, r8
    rcx = v5249;

    // 0x140a1f17c: shr rcx, 0x3c
    rcx = t57;

    // 0x140a1f180: mov r9, r8
    r9 = v5249;

    // 0x140a1f183: shr r9, 0x20
    r9 = t58;

    // 0x140a1f187: shr r9, cl
    r9 = t59;

    // 0x140a1f198: xor r9, r8
    r9 = t60;

    // 0x140a1f19b: imul r9, rsi
    r9 = t61;

    // 0x140a1f19f: xor r9, rdx
    r9 = t62;

    // 0x140a1f1b1: sete dl
    rdx = t63;

    // 0x140a1f1b4: mov r9, rdx
    r9 = v5326;

    // 0x140a1f1c1: mov r15, qword ptr [rbp - 0x30]
    r15 = v3066;

    // 0x140a1f1c5: mov r8, r15
    r8 = v5332;

    // 0x140a1f1cf: mov rcx, r8
    rcx = v5343;

    // 0x140a1f1d6: mov rdx, r8
    rdx = v5343;

    // 0x140a1f1e0: and r9d, edi
    r9 = t64;

    // 0x140a1f1e3: mov r10, r9
    r10 = v5373;

    // 0x140a1f1fb: mov rdi, r15
    rdi = v5332;

    // 0x140a1f205: mov rcx, rdi
    rcx = v5415;

    // 0x140a1f20c: mov r8, rdi
    r8 = v5415;

    // 0x140a1f237: mov r8, r15
    r8 = v5332;

    // 0x140a1f241: mov rcx, r8
    rcx = v5482;

    // 0x140a1f248: mov r9, r8
    r9 = v5482;

    // 0x140a1f24f: shr r9, cl
    r9 = v5497;

    // 0x140a1f269: imul rax, r10
    rax = t65;

    // 0x140a1f26d: mov r9, qword ptr [rbp - 0x80]
    r9 = v4036;

    // 0x140a1f274: mov r12, qword ptr [rbp - 0x48]
    r12 = v2896;

    // 0x140a1f285: sub rsi, rax
    rsi = t66;

    // 0x140a1f290: imul rsi, r8
    rsi = v5557;

    // 0x140a1f2a8: mov r9, r15
    r9 = v5332;

    // 0x140a1f2b2: mov rcx, r9
    rcx = v5609;

    // 0x140a1f2b9: mov r10, r9
    r10 = v5609;

    // 0x140a1f2f2: mov r8, r15
    r8 = v5332;

    // 0x140a1f2fc: mov rcx, r8
    rcx = v5695;

    // 0x140a1f303: mov r15, r8
    r15 = v5695;

    // 0x140a1f317: add rsi, rax
    rsi = t67;

    // 0x140a1f31a: mov rax, r15
    rax = v5735;

    // 0x140a1f31d: sub rax, rsi
    rax = t68;

    // 0x140a1f32a: add rbx, rax
    rbx = t69;

    // 0x140a1f33b: mov rdx, r11
    rdx = v4969;

    // 0x140a1f33e: xor rdx, rax
    rdx = t70;

    // 0x140a1f341: imul rdx, rax
    rdx = t71;

    // 0x140a1f345: mov rcx, rdx
    rcx = v5785;

    // 0x140a1f348: shr rcx, 0x3c
    rcx = t72;

    // 0x140a1f34c: mov rdi, rdx
    rdi = v5785;

    // 0x140a1f34f: shr rdi, 0x20
    rdi = t73;

    // 0x140a1f353: shr rdi, cl
    rdi = t74;

    // 0x140a1f356: add rbx, rsi
    rbx = v5742;

    // 0x140a1f359: xor rdi, rdx
    rdi = t75;

    // 0x140a1f35c: imul rdi, rax
    rdi = t76;

    // 0x140a1f36a: mov rsi, r11
    rsi = v4969;

    // 0x140a1f36d: xor rsi, rdx
    rsi = t77;

    // 0x140a1f370: imul rsi, rdx
    rsi = t78;

    // 0x140a1f374: mov rcx, rsi
    rcx = v5844;

    // 0x140a1f377: shr rcx, 0x3c
    rcx = t79;

    // 0x140a1f37b: mov rax, rsi
    rax = v5844;

    // 0x140a1f37e: shr rax, 0x20
    rax = t80;

    // 0x140a1f382: shr rax, cl
    rax = t81;

    // 0x140a1f385: xor rax, rsi
    rax = t82;

    // 0x140a1f388: imul rax, rdx
    rax = t83;

    // 0x140a1f38c: xor rdi, rax
    rdi = t84;

    // 0x140a1f399: xor rdx, rdi
    rdx = t85;

    // 0x140a1f3a6: mov r9, r11
    r9 = v4969;

    // 0x140a1f3a9: xor r9, rdi
    r9 = t86;

    // 0x140a1f3ac: imul r9, rdi
    r9 = t87;

    // 0x140a1f3b0: mov rcx, r9
    rcx = v5911;

    // 0x140a1f3b3: shr rcx, 0x3c
    rcx = t88;

    // 0x140a1f3b7: mov rsi, r9
    rsi = v5911;

    // 0x140a1f3ba: shr rsi, 0x20
    rsi = t89;

    // 0x140a1f3be: shr rsi, cl
    rsi = t90;

    // 0x140a1f3c1: xor rsi, r9
    rsi = t91;

    // 0x140a1f3c4: imul rsi, rdi
    rsi = t92;

    // 0x140a1f3c8: xor rsi, rax
    rsi = t93;

    // 0x140a1f3d5: mov r9, r11
    r9 = v4969;

    // 0x140a1f3d8: xor r9, rdi
    r9 = t94;

    // 0x140a1f3db: imul r9, rdi
    r9 = t95;

    // 0x140a1f3df: mov rcx, r9
    rcx = v5969;

    // 0x140a1f3e2: shr rcx, 0x3c
    rcx = t96;

    // 0x140a1f3e6: mov r10, r9
    r10 = v5969;

    // 0x140a1f3e9: shr r10, 0x20
    r10 = t97;

    // 0x140a1f3ed: shr r10, cl
    r10 = t98;

    // 0x140a1f3fa: xor rcx, rsi
    rcx = t99;

    // 0x140a1f3fd: or rcx, rdx
    rcx = t100;

    // 0x140a1f400: xor r10, r9
    r10 = t101;

    // 0x140a1f403: imul r10, rdi
    r10 = t102;

    // 0x140a1f407: xor r10, rax
    r10 = t103;

    // 0x140a1f414: xor rdx, r10
    rdx = t104;

    // 0x140a1f417: mov r8, qword ptr [rbp - 8]
    r8 = v4098;

    // 0x140a1f42b: sub rdi, rbx
    rdi = t105;

    // 0x140a1f436: imul rdi, rsi
    rdi = v6054;

    // 0x140a1f43a: or rdx, rcx
    rdx = t106;

    // 0x140a1f443: sete r14b
    r14 = t107;

    // 0x140a1f447: and r14d, r8d
    r14 = t108;

    // 0x140a1f458: mov r9, r11
    r9 = v4969;

    // 0x140a1f45b: xor r9, rdx
    r9 = t109;

    // 0x140a1f45e: imul r9, rdx
    r9 = t110;

    // 0x140a1f462: mov rcx, r9
    rcx = v6120;

    // 0x140a1f465: shr rcx, 0x3c
    rcx = t111;

    // 0x140a1f469: mov rsi, r9
    rsi = v6120;

    // 0x140a1f46c: shr rsi, 0x20
    rsi = t112;

    // 0x140a1f470: shr rsi, cl
    rsi = t113;

    // 0x140a1f473: xor rsi, r9
    rsi = t114;

    // 0x140a1f476: imul rsi, rdx
    rsi = t115;

    // 0x140a1f47a: xor rsi, rax
    rsi = t116;

    // 0x140a1f47d: sub rsi, rbx
    rsi = t117;

    // 0x140a1f480: sub rsi, rdi
    rsi = t118;

    // 0x140a1f48d: add r9, rsi
    r9 = t119;

    // 0x140a1f49a: mov r8, qword ptr [rbp - 0x90]
    r8 = v3874;

    // 0x140a1f4a1: mov rsi, r8
    rsi = v6195;

    // 0x140a1f4a4: xor rsi, rdx
    rsi = t120;

    // 0x140a1f4a7: imul rsi, rdx
    rsi = t121;

    // 0x140a1f4ab: mov rcx, rsi
    rcx = v6206;

    // 0x140a1f4ae: shr rcx, 0x3c
    rcx = t122;

    // 0x140a1f4b2: mov rax, rsi
    rax = v6206;

    // 0x140a1f4b5: shr rax, 0x20
    rax = t123;

    // 0x140a1f4b9: shr rax, cl
    rax = t124;

    // 0x140a1f4bc: xor rax, rsi
    rax = t125;

    // 0x140a1f4c9: mov r10, r8
    r10 = v6195;

    // 0x140a1f4cc: xor r10, rsi
    r10 = t126;

    // 0x140a1f4cf: imul r10, rsi
    r10 = t127;

    // 0x140a1f4d3: mov rcx, r10
    rcx = v6253;

    // 0x140a1f4d6: shr rcx, 0x3c
    rcx = t128;

    // 0x140a1f4da: mov r11, r10
    r11 = v6253;

    // 0x140a1f4dd: shr r11, 0x20
    r11 = t129;

    // 0x140a1f4e1: shr r11, cl
    r11 = t130;

    // 0x140a1f4e4: imul rax, rdx
    rax = t131;

    // 0x140a1f4e8: xor r11, r10
    r11 = t132;

    // 0x140a1f4eb: imul r11, rsi
    r11 = t133;

    // 0x140a1f4ef: xor rax, r11
    rax = t134;

    // 0x140a1f4fc: mov rsi, r8
    rsi = v6195;

    // 0x140a1f4ff: xor rsi, rdx
    rsi = t135;

    // 0x140a1f502: imul rsi, rdx
    rsi = t136;

    // 0x140a1f506: mov rcx, rsi
    rcx = v6315;

    // 0x140a1f509: shr rcx, 0x3c
    rcx = t137;

    // 0x140a1f50d: mov r10, rsi
    r10 = v6315;

    // 0x140a1f510: shr r10, 0x20
    r10 = t138;

    // 0x140a1f514: shr r10, cl
    r10 = t139;

    // 0x140a1f521: xor rcx, rax
    rcx = t140;

    // 0x140a1f524: xor r10, rsi
    r10 = t141;

    // 0x140a1f527: imul r10, rdx
    r10 = t142;

    // 0x140a1f52b: xor r10, r11
    r10 = t143;

    // 0x140a1f538: xor rdx, r10
    rdx = t144;

    // 0x140a1f53b: imul r9, r14
    r9 = t145;

    // 0x140a1f542: mov r14, qword ptr [rbp - 0x10]
    r14 = v2999;

    // 0x140a1f549: lea rax, [rdi + r9]
    rax = t146;

    // 0x140a1f54d: add rax, rbx
    rax = t147;

    // 0x140a1f55a: sub rsi, rax
    rsi = t148;

    // 0x140a1f569: or rdx, rcx
    rdx = t149;

    // 0x140a1f56c: sete dl
    rdx = t150;

    // 0x140a1f56f: and dl, r14b
    rdx = t151;

    // 0x140a1f57c: mov r12, r8
    r12 = v6195;

    // 0x140a1f57f: xor r12, r10
    r12 = t152;

    // 0x140a1f582: imul r12, r10
    r12 = t153;

    // 0x140a1f586: mov rcx, r12
    rcx = v6459;

    // 0x140a1f589: shr rcx, 0x3c
    rcx = t154;

    // 0x140a1f58d: mov r14, r12
    r14 = v6459;

    // 0x140a1f590: shr r14, 0x20
    r14 = t155;

    // 0x140a1f594: shr r14, cl
    r14 = t156;

    // 0x140a1f597: xor r14, r12
    r14 = t157;

    // 0x140a1f59a: imul r14, r10
    r14 = t158;

    // 0x140a1f59e: xor r14, r11
    r14 = t159;

    // 0x140a1f5b1: sete r12b
    r12 = t160;

    // 0x140a1f5c5: xor r8, r10
    r8 = t161;

    // 0x140a1f5c8: imul r8, r10
    r8 = t162;

    // 0x140a1f5cc: mov rcx, r8
    rcx = v6543;

    // 0x140a1f5cf: shr rcx, 0x3c
    rcx = t163;

    // 0x140a1f5d3: mov rdx, r8
    rdx = v6543;

    // 0x140a1f5d6: shr rdx, 0x20
    rdx = t164;

    // 0x140a1f5da: shr rdx, cl
    rdx = t165;

    // 0x140a1f5dd: xor rdx, r8
    rdx = t166;

    // 0x140a1f5e0: imul rdx, r10
    rdx = t167;

    // 0x140a1f5e4: xor rdx, r11
    rdx = t168;

    // 0x140a1f5e7: mov rcx, rdx
    rcx = v6583;

    // 0x140a1f5ea: sub rcx, rbx
    rcx = t169;

    // 0x140a1f5ed: sub rcx, rdi
    rcx = t170;

    // 0x140a1f5f0: sub rcx, r9
    rcx = t171;

    // 0x140a1f5f3: sub rcx, rsi
    rcx = v6608;

    // 0x140a1f600: add rdi, rcx
    rdi = t172;

    // 0x140a1f603: add rax, qword ptr [rbp - 0x70]
    rax = t173;

    // 0x140a1f607: add rax, rsi
    rax = v6634;

    // 0x140a1f614: add rcx, rax
    rcx = t174;

    // 0x140a1f61b: add rcx, rdi
    rcx = v6652;

    // 0x140a1f622: mov rax, qword ptr [rbp - 0x50]
    rax = v3053;

    // 0x140a1f626: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4472;

    // 0x140a1f630: mov rdi, qword ptr [rbp - 0x78]
    rdi = v5565;

    // 0x140a1f634: imul rax, rdi
    rax = v6687;

    // 0x140a1f63b: mov rcx, rax
    rcx = v6701;

    // 0x140a1f642: mov r10, qword ptr [rbp - 0x58]
    r10 = v2982;

    // 0x140a1f656: mov rax, qword ptr [rbp - 0x20]
    rax = v3001;

    // 0x140a1f661: mov rcx, rax
    rcx = v6744;

    // 0x140a1f676: imul r8, qword ptr [rbp - 0x18]
    r8 = t175;

    // 0x140a1f685: add r9, r8
    r9 = t176;

    // 0x140a1f688: imul r9, rdi
    r9 = v6781;

    // 0x140a1f68c: sub r8, r9
    r8 = t177;

    // 0x140a1f699: add r11, r8
    r11 = t178;

    // 0x140a1f6a0: mov rbx, r13
    rbx = v5677;

    // 0x140a1f6a3: or rbx, rdi
    rbx = v6695;

    // 0x140a1f6a6: mov r15, qword ptr [rbp - 8]
    r15 = v6091;

    // 0x140a1f6aa: or r15, qword ptr [rbp - 0x30]
    r15 = t179;

    // 0x140a1f6b2: mov eax, dword ptr [rbp - 0x60]
    rax = t180;

    // 0x140a1f6b5: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2844;

    // 0x140a1f6bc: sub r14, rax
    r14 = t181;

    // 0x140a1f6bf: imul r14, rbx
    r14 = v6849;

    // 0x140a1f6c3: add r14, rax
    r14 = t182;

    // 0x140a1f6c6: mov rax, r14
    rax = v6861;

    // 0x140a1f6c9: add rsi, r10
    rsi = v6722;

    // 0x140a1f6d9: mov r13, qword ptr [rbp - 0x28]
    r13 = v6415;

    // 0x140a1f6e1: sub rdx, rsi
    rdx = t183;

    // 0x140a1f6e4: sub rdx, rdi
    rdx = v6895;

    // 0x140a1f6f1: add r10, rdx
    r10 = t184;

    // 0x140a1f6f8: mov r14, r12
    r14 = v6527;

    // 0x140a1f6fb: or r14, r13
    r14 = v6889;

    // 0x140a1f6fe: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2857;

    // 0x140a1f705: sub r12, rax
    r12 = t185;

    // 0x140a1f708: imul r12, r15
    r12 = t186;

    // 0x140a1f716: mov r13, qword ptr [rbp - 0x48]
    r13 = v2896;

    // 0x140a1f71d: sub rdx, rax
    rdx = t187;

    // 0x140a1f720: sub rdx, r12
    rdx = t188;

    // 0x140a1f72d: add r15, rdx
    r15 = t189;

    // 0x140a1f730: add r12, rax
    r12 = t190;

    // 0x140a1f737: add r12, r15
    r12 = v6985;

    // 0x140a1f73a: mov rax, qword ptr [rbp - 0xa0]
    rax = v2673;

    // 0x140a1f741: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6664;

    // 0x140a1f756: mov r15, qword ptr [rbp - 0x68]
    r15 = v2883;

    // 0x140a1f762: add rdx, r15
    rdx = v7033;

    // 0x140a1f76c: mov r12, rax
    r12 = v7005;

    // 0x140a1f76f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6701;

    // 0x140a1f773: add rdx, rcx
    rdx = v7064;

    // 0x140a1f776: mov rax, qword ptr [rbp - 0x20]
    rax = v6744;

    // 0x140a1f77a: sub rax, rcx
    rax = v7074;

    // 0x140a1f77d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4890;

    // 0x140a1f784: mov r15, qword ptr [rbp - 8]
    r15 = v6826;

    // 0x140a1f788: imul rcx, r15
    rcx = t191;

    // 0x140a1f78c: add rdx, rcx
    rdx = t192;

    // 0x140a1f78f: sub rax, rcx
    rax = t193;

    // 0x140a1f796: add rax, rdx
    rax = v7100;

    // 0x140a1f7ab: mov rax, qword ptr [rbp - 0xb0]
    rax = v3027;

    // 0x140a1f7b2: imul rcx, rax
    rcx = t194;

    // 0x140a1f7ba: add rcx, rax
    rcx = v7141;

    // 0x140a1f7c5: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3040;

    // 0x140a1f7cc: sub rcx, rax
    rcx = t195;

    // 0x140a1f7cf: or rbx, r15
    rbx = t196;

    // 0x140a1f7d2: imul rbx, rcx
    rbx = t197;

    // 0x140a1f7d6: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3477;

    // 0x140a1f7e1: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3621;

    // 0x140a1f7e9: or rdx, rcx
    rdx = v7193;

    // 0x140a1f7fa: add rbx, rax
    rbx = t198;

    // 0x140a1f80b: sub rcx, rbx
    rcx = t199;

    // 0x140a1f812: add rcx, rbx
    rcx = v7240;

    // 0x140a1f821: add rsi, rdi
    rsi = v7285;

    // 0x140a1f831: add rax, r10
    rax = v7303;

    // 0x140a1f846: imul rax, qword ptr [rbp - 0x18]
    rax = t200;

    // 0x140a1f84b: sub r8, r11
    r8 = v6793;

    // 0x140a1f858: add rcx, r8
    rcx = t201;

    // 0x140a1f85b: imul rcx, r15
    rcx = t202;

    // 0x140a1f85f: sub r8, rcx
    r8 = t203;

    // 0x140a1f86c: add rdx, r8
    rdx = t204;

    // 0x140a1f873: add rax, qword ptr [rbp - 0x58]
    rax = t205;

    // 0x140a1f877: add rax, r9
    rax = t206;

    // 0x140a1f87a: add rax, r11
    rax = v7388;

    // 0x140a1f87d: add rax, rcx
    rax = t207;

    // 0x140a1f880: add rax, rdx
    rax = v7404;

    // 0x140a1f88d: add rcx, rax
    rcx = t208;

    // 0x140a1f890: add rcx, qword ptr [rbp - 0x10]
    rcx = t209;

    // 0x140a1f89b: pop rbp
    rbp = v2057;

    // 0x14049e05f: mov rsp, r12
    rsp = v7062;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6997;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7120;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7151;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v7266;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14049e06f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t210;
    *(uint8_t*)0x7fff001fee4e = t211;
    *(uint8_t*)0x7fff001fee4d = t212;
    *(uint8_t*)0x7fff001fee4c = t213;
    *(uint8_t*)0x7fff001fee4b = t214;
    *(uint8_t*)0x7fff001fee4a = t215;
    *(uint8_t*)0x7fff001fee49 = t216;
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
    *(uint8_t*)0x7fff001fee77 = t217;
    *(uint8_t*)0x7fff001fee76 = t218;
    *(uint8_t*)0x7fff001fee75 = t219;
    *(uint8_t*)0x7fff001fee74 = t220;
    *(uint8_t*)0x7fff001fee73 = t221;
    *(uint8_t*)0x7fff001fee72 = t222;
    *(uint8_t*)0x7fff001fee71 = t223;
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
    *(uint8_t*)0x7fff001fee97 = t224;
    *(uint8_t*)0x7fff001fee96 = t225;
    *(uint8_t*)0x7fff001fee95 = t226;
    *(uint8_t*)0x7fff001fee94 = t227;
    *(uint8_t*)0x7fff001fee93 = t228;
    *(uint8_t*)0x7fff001fee92 = t229;
    *(uint8_t*)0x7fff001fee91 = t230;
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
    *(uint8_t*)0x7fff001feecf = t231;
    *(uint8_t*)0x7fff001feece = t232;
    *(uint8_t*)0x7fff001feecd = t233;
    *(uint8_t*)0x7fff001feecc = t234;
    *(uint8_t*)0x7fff001feecb = t235;
    *(uint8_t*)0x7fff001feeca = t236;
    *(uint8_t*)0x7fff001feec9 = t237;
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
    *(uint8_t*)0x7fff001fee27 = t238;
    *(uint8_t*)0x7fff001fee26 = t239;
    *(uint8_t*)0x7fff001fee25 = t240;
    *(uint8_t*)0x7fff001fee24 = t241;
    *(uint8_t*)0x7fff001fee23 = t242;
    *(uint8_t*)0x7fff001fee22 = t243;
    *(uint8_t*)0x7fff001fee21 = t244;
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
    *(uint8_t*)0x7fff001fef2f = t245;
    *(uint8_t*)0x7fff001fef2e = t246;
    *(uint8_t*)0x7fff001fef2d = t247;
    *(uint8_t*)0x7fff001fef2c = t248;
    *(uint8_t*)0x7fff001fef2b = t249;
    *(uint8_t*)0x7fff001fef2a = t250;
    *(uint8_t*)0x7fff001fef29 = t251;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t252;
    *(uint8_t*)0x7fff001fef3e = t253;
    *(uint8_t*)0x7fff001fef3d = t254;
    *(uint8_t*)0x7fff001fef3c = t255;
    *(uint8_t*)0x7fff001fef3b = t256;
    *(uint8_t*)0x7fff001fef3a = t257;
    *(uint8_t*)0x7fff001fef39 = t258;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t259;
    *(uint8_t*)0x7fff001fef46 = t260;
    *(uint8_t*)0x7fff001fef45 = t261;
    *(uint8_t*)0x7fff001fef44 = t262;
    *(uint8_t*)0x7fff001fef43 = t263;
    *(uint8_t*)0x7fff001fef42 = t264;
    *(uint8_t*)0x7fff001fef41 = t265;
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
    *(uint8_t*)0x7fff001fef67 = t266;
    *(uint8_t*)0x7fff001fef66 = t267;
    *(uint8_t*)0x7fff001fef65 = t268;
    *(uint8_t*)0x7fff001fef64 = t269;
    *(uint8_t*)0x7fff001fef63 = t270;
    *(uint8_t*)0x7fff001fef62 = t271;
    *(uint8_t*)0x7fff001fef61 = t272;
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
    *(uint8_t*)0x7fff001fef97 = t273;
    *(uint8_t*)0x7fff001fef96 = t274;
    *(uint8_t*)0x7fff001fef95 = t275;
    *(uint8_t*)0x7fff001fef94 = t276;
    *(uint8_t*)0x7fff001fef93 = t277;
    *(uint8_t*)0x7fff001fef92 = t278;
    *(uint8_t*)0x7fff001fef91 = t279;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t280;
    *(uint8_t*)0x7fff001fef9e = t281;
    *(uint8_t*)0x7fff001fef9d = t282;
    *(uint8_t*)0x7fff001fef9c = t283;
    *(uint8_t*)0x7fff001fef9b = t284;
    *(uint8_t*)0x7fff001fef9a = t285;
    *(uint8_t*)0x7fff001fef99 = t286;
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
    *(uint8_t*)0x7fff001fefb7 = t287;
    *(uint8_t*)0x7fff001fefb6 = t288;
    *(uint8_t*)0x7fff001fefb5 = t289;
    *(uint8_t*)0x7fff001fefb4 = t290;
    *(uint8_t*)0x7fff001fefb3 = t291;
    *(uint8_t*)0x7fff001fefb2 = t292;
    *(uint8_t*)0x7fff001fefb1 = t293;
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

    // 0x140489ee8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401ff7a0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401ff7ae: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1401ff7c0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x59;
    *(uint8_t*)0x7fff001fefe6 = 0x8d;
    *(uint8_t*)0x7fff001fefe5 = 0x4b;
    *(uint8_t*)0x7fff001fefe4 = 0x16;
    *(uint8_t*)0x7fff001fefe3 = 0x9a;
    *(uint8_t*)0x7fff001fefe2 = 0x8c;
    *(uint8_t*)0x7fff001fefe1 = 0xf5;
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1401ff7d2: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x83;
    *(uint8_t*)0x7fff001fefee = 0x28;
    *(uint8_t*)0x7fff001fefed = 0xdf;
    *(uint8_t*)0x7fff001fefec = 0xdd;
    *(uint8_t*)0x7fff001fefeb = 0x3;
    *(uint8_t*)0x7fff001fefea = 0xe9;
    *(uint8_t*)0x7fff001fefe9 = 0x85;
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1401ff7e7: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0xc2;
    *(uint8_t*)0x7fff001feff6 = 0x26;
    *(uint8_t*)0x7fff001feff5 = 0x72;
    *(uint8_t*)0x7fff001feff4 = 0x26;
    *(uint8_t*)0x7fff001feff3 = 0x36;
    *(uint8_t*)0x7fff001feff2 = 0xdf;
    *(uint8_t*)0x7fff001feff1 = 0xf4;
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x140a1ea00: push rbp
    *(uint8_t*)0x7fff001fee37 = t266;
    *(uint8_t*)0x7fff001fee36 = t267;
    *(uint8_t*)0x7fff001fee35 = t268;
    *(uint8_t*)0x7fff001fee34 = t269;
    *(uint8_t*)0x7fff001fee33 = t270;
    *(uint8_t*)0x7fff001fee32 = t271;
    *(uint8_t*)0x7fff001fee31 = t272;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a1ea0f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x80;
    *(uint8_t*)0x7fff001fedc6 = 0xc2;
    *(uint8_t*)0x7fff001fedc5 = 0x9;
    *(uint8_t*)0x7fff001fedc4 = 0x9a;
    *(uint8_t*)0x7fff001fedc3 = 0xd;
    *(uint8_t*)0x7fff001fedc2 = 0xc4;
    *(uint8_t*)0x7fff001fedc1 = 0xdc;
    *(uint64_t*)0x7fff001fedc0 = v2831;

    // 0x140a1ea18: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t294;
    *(uint8_t*)0x7fff001fed8e = t295;
    *(uint8_t*)0x7fff001fed8d = t296;
    *(uint8_t*)0x7fff001fed8c = t297;
    *(uint8_t*)0x7fff001fed8b = t298;
    *(uint8_t*)0x7fff001fed8a = t299;
    *(uint8_t*)0x7fff001fed89 = t300;
    *(uint64_t*)0x7fff001fed88 = v2844;

    // 0x140a1ea24: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v2857;

    // 0x140a1ea33: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t301;
    *(uint8_t*)0x7fff001fee0e = t302;
    *(uint8_t*)0x7fff001fee0d = t303;
    *(uint8_t*)0x7fff001fee0c = t304;
    *(uint8_t*)0x7fff001fee0b = t305;
    *(uint8_t*)0x7fff001fee0a = t306;
    *(uint8_t*)0x7fff001fee09 = t307;
    *(uint64_t*)0x7fff001fee08 = v2870;

    // 0x140a1ea3f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v2883;

    // 0x140a1ea57: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf29466ebcce29c72;

    // 0x140a1ea68: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t308;
    *(uint8_t*)0x7fff001fedd6 = t309;
    *(uint8_t*)0x7fff001fedd5 = t310;
    *(uint8_t*)0x7fff001fedd4 = t311;
    *(uint8_t*)0x7fff001fedd3 = t312;
    *(uint8_t*)0x7fff001fedd2 = t313;
    *(uint8_t*)0x7fff001fedd1 = t314;
    *(uint64_t*)0x7fff001fedd0 = v2919;

    // 0x140a1ea89: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t315;
    *(uint8_t*)0x7fff001fee1e = t316;
    *(uint8_t*)0x7fff001fee1d = t317;
    *(uint8_t*)0x7fff001fee1c = t318;
    *(uint8_t*)0x7fff001fee1b = t319;
    *(uint8_t*)0x7fff001fee1a = t320;
    *(uint8_t*)0x7fff001fee19 = t321;
    *(uint64_t*)0x7fff001fee18 = v2943;

    // 0x140a1eaa2: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v2982;

    // 0x140a1eab5: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3001;

    // 0x140a1eac1: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t322;
    *(uint8_t*)0x7fff001fee2e = t323;
    *(uint8_t*)0x7fff001fee2d = t324;
    *(uint8_t*)0x7fff001fee2c = t325;
    *(uint8_t*)0x7fff001fee2b = t326;
    *(uint8_t*)0x7fff001fee2a = t327;
    *(uint8_t*)0x7fff001fee29 = t328;
    *(uint64_t*)0x7fff001fee28 = v3014;

    // 0x140a1eacd: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t329;
    *(uint8_t*)0x7fff001fed86 = t330;
    *(uint8_t*)0x7fff001fed85 = t331;
    *(uint8_t*)0x7fff001fed84 = t332;
    *(uint8_t*)0x7fff001fed83 = t333;
    *(uint8_t*)0x7fff001fed82 = t334;
    *(uint8_t*)0x7fff001fed81 = t335;
    *(uint64_t*)0x7fff001fed80 = v3027;

    // 0x140a1eadc: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t336;
    *(uint8_t*)0x7fff001fed7e = t337;
    *(uint8_t*)0x7fff001fed7d = t338;
    *(uint8_t*)0x7fff001fed7c = t339;
    *(uint8_t*)0x7fff001fed7b = t340;
    *(uint8_t*)0x7fff001fed7a = t341;
    *(uint8_t*)0x7fff001fed79 = t342;
    *(uint64_t*)0x7fff001fed78 = v3040;

    // 0x140a1eaeb: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3053;

    // 0x140a1eaf7: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3066;

    // 0x140a1eafb: mov qword ptr [rcx + r15], rdx
    *(uint64_t*)0x7fff001fed68 = v3001;

    // 0x140a1eb09: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0xc2;
    *(uint8_t*)0x7fff001fedee = 0x26;
    *(uint8_t*)0x7fff001feded = 0x72;
    *(uint8_t*)0x7fff001fedec = 0x26;
    *(uint8_t*)0x7fff001fedeb = 0x36;
    *(uint8_t*)0x7fff001fedea = 0xdf;
    *(uint8_t*)0x7fff001fede9 = 0xf4;
    *(uint64_t*)0x7fff001fede8 = v2896;

    // 0x140a1eb43: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2999;

    // 0x140a1eb8e: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3239;

    // 0x140a1ebb0: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3293;

    // 0x140a1ebee: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x140a1ebf8: cmp rcx, rax
    *(bytes<0>*)<sym> = v3337;

    // 0x140a1ec0b: cmp rax, r14
    *(bytes<0>*)<sym> = v3358;

    // 0x140a1ec29: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3477;

    // 0x140a1ec46: cmp qword ptr [rbp - 0x40], r11
    *(bytes<0>*)<sym> = v3239;

    // 0x140a1ec63: cmp r11, r9
    *(bytes<0>*)<sym> = v3310;

    // 0x140a1ec6f: cmp rcx, rdi
    *(bytes<0>*)<sym> = v3446;

    // 0x140a1ec75: cmp rsi, rcx
    *(bytes<0>*)<sym> = v3477;

    // 0x140a1ec7f: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3621;

    // 0x140a1ecac: cmp edx, 0x3d49ef6f
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a1ecc1: mov qword ptr [rax + r15], r10
    *(uint64_t*)0x7fff001fed68 = v3707;

    // 0x140a1ed0d: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x7fff001fed6f = t343;
    *(uint8_t*)0x7fff001fed6e = t344;
    *(uint8_t*)0x7fff001fed6d = t345;
    *(uint8_t*)0x7fff001fed6c = t346;
    *(uint8_t*)0x7fff001fed6b = t347;
    *(uint8_t*)0x7fff001fed6a = t348;
    *(uint8_t*)0x7fff001fed69 = t349;
    *(uint64_t*)0x7fff001fed68 = v3793;

    // 0x140a1ed5a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t350;
    *(uint8_t*)0x7fff001feda6 = t351;
    *(uint8_t*)0x7fff001feda5 = t352;
    *(uint8_t*)0x7fff001feda4 = t353;
    *(uint8_t*)0x7fff001feda3 = t354;
    *(uint8_t*)0x7fff001feda2 = t355;
    *(uint8_t*)0x7fff001feda1 = t356;
    *(uint64_t*)0x7fff001feda0 = v3874;

    // 0x140a1ed65: mov qword ptr [rdi + r15], rcx
    *(uint8_t*)0x7fff001fed6f = t350;
    *(uint8_t*)0x7fff001fed6e = t351;
    *(uint8_t*)0x7fff001fed6d = t352;
    *(uint8_t*)0x7fff001fed6c = t353;
    *(uint8_t*)0x7fff001fed6b = t354;
    *(uint8_t*)0x7fff001fed6a = t355;
    *(uint8_t*)0x7fff001fed69 = t356;
    *(uint64_t*)0x7fff001fed68 = v3874;

    // 0x140a1edaf: mov qword ptr [rdi + r15], rcx
    *(uint8_t*)0x7fff001fed6f = t357;
    *(uint8_t*)0x7fff001fed6e = t358;
    *(uint8_t*)0x7fff001fed6d = t359;
    *(uint8_t*)0x7fff001fed6c = t360;
    *(uint8_t*)0x7fff001fed6b = t361;
    *(uint8_t*)0x7fff001fed6a = t362;
    *(uint8_t*)0x7fff001fed69 = t363;
    *(uint64_t*)0x7fff001fed68 = v3960;

    // 0x140a1eded: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x289994cf846cc778;

    // 0x140a1edf8: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4036;

    // 0x140a1ee23: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x107d39f37ec92216;

    // 0x140a1ee2d: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v4098;

    // 0x140a1ef1f: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a1ef27: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a1efd6: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a1efdd: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x21f5952;

    // 0x140a1f01b: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a1f029: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a1f033: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x693c848;

    // 0x140a1f055: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x4;
    *(uint8_t*)0x7fff001fedfe = 0x74;
    *(uint8_t*)0x7fff001fedfd = 0x9e;
    *(uint8_t*)0x7fff001fedfc = 0x42;
    *(uint8_t*)0x7fff001fedfb = 0x42;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0x59;
    *(uint64_t*)0x7fff001fedf8 = v4890;

    // 0x140a1f059: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0xa1;
    *(uint8_t*)0x7fff001fedae = 0x7d;
    *(uint8_t*)0x7fff001fedad = 0x78;
    *(uint8_t*)0x7fff001fedac = 0xb4;
    *(uint8_t*)0x7fff001fedab = 0x50;
    *(uint8_t*)0x7fff001fedaa = 0x9d;
    *(uint8_t*)0x7fff001feda9 = 0xb8;
    *(uint64_t*)0x7fff001feda8 = v4472;

    // 0x140a1f194: mov qword ptr [rcx + r14], r13
    *(uint8_t*)0x7fff001ff00f = 0x4;
    *(uint8_t*)0x7fff001ff00e = 0x74;
    *(uint8_t*)0x7fff001ff00d = 0x9e;
    *(uint8_t*)0x7fff001ff00c = 0x42;
    *(uint8_t*)0x7fff001ff00b = 0x42;
    *(uint8_t*)0x7fff001ff00a = 0x1f;
    *(uint8_t*)0x7fff001ff009 = 0x59;
    *(uint64_t*)0x7fff001ff008 = v4959;

    // 0x140a1f1ae: cmp r9, rcx
    *(bytes<0>*)<sym> = t364;

    // 0x140a1f1e0: and r9d, edi
    *(bytes<0>*)<sym> = t365;

    // 0x140a1f1e6: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t366;
    *(uint8_t*)0x7fff001fee1e = t367;
    *(uint8_t*)0x7fff001fee1d = t368;
    *(uint8_t*)0x7fff001fee1c = t369;
    *(uint8_t*)0x7fff001fee1b = t370;
    *(uint8_t*)0x7fff001fee1a = t371;
    *(uint8_t*)0x7fff001fee19 = t372;
    *(uint64_t*)0x7fff001fee18 = v5373;

    // 0x140a1f28c: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5565;

    // 0x140a1f2da: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9468ccb072d9f68f;

    // 0x140a1f432: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6062;

    // 0x140a1f447: and r14d, r8d
    *(bytes<0>*)<sym> = t373;

    // 0x140a1f44a: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = t374;
    *(uint8_t*)0x7fff001fee2e = t375;
    *(uint8_t*)0x7fff001fee2d = t376;
    *(uint8_t*)0x7fff001fee2c = t377;
    *(uint8_t*)0x7fff001fee2b = t378;
    *(uint8_t*)0x7fff001fee2a = t379;
    *(uint8_t*)0x7fff001fee29 = t380;
    *(uint64_t*)0x7fff001fee28 = v6091;

    // 0x140a1f561: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6415;

    // 0x140a1f5ae: cmp r14, rcx
    *(bytes<0>*)<sym> = t381;

    // 0x140a1f61e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t382;
    *(uint8_t*)0x7fff001fee26 = t383;
    *(uint8_t*)0x7fff001fee25 = t384;
    *(uint8_t*)0x7fff001fee24 = t385;
    *(uint8_t*)0x7fff001fee23 = t386;
    *(uint8_t*)0x7fff001fee22 = t387;
    *(uint8_t*)0x7fff001fee21 = t388;
    *(uint64_t*)0x7fff001fee20 = v6664;

    // 0x140a1f63e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0xb2;
    *(uint8_t*)0x7fff001fede2 = 0x32;
    *(uint8_t*)0x7fff001fede1 = 0x9f;
    *(uint64_t*)0x7fff001fede0 = v6701;

    // 0x140a1f65d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xff;
    *(uint8_t*)0x7fff001fee16 = 0xff;
    *(uint8_t*)0x7fff001fee15 = 0xff;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x4d;
    *(uint8_t*)0x7fff001fee12 = 0xcd;
    *(uint8_t*)0x7fff001fee11 = 0x60;
    *(uint64_t*)0x7fff001fee10 = v6744;

    // 0x140a1f6ae: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t389;
    *(uint8_t*)0x7fff001fee2e = t390;
    *(uint8_t*)0x7fff001fee2d = t391;
    *(uint8_t*)0x7fff001fee2c = t392;
    *(uint8_t*)0x7fff001fee2b = t393;
    *(uint8_t*)0x7fff001fee2a = t394;
    *(uint8_t*)0x7fff001fee29 = t395;
    *(uint64_t*)0x7fff001fee28 = v6826;

    // 0x140a1f6b2: mov eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t396;

    // 0x140a1f745: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = t397;
    *(uint8_t*)0x7fff001fee46 = t398;
    *(uint8_t*)0x7fff001fee45 = t399;
    *(uint8_t*)0x7fff001fee44 = t400;
    *(uint8_t*)0x7fff001fee43 = t401;
    *(uint8_t*)0x7fff001fee42 = t402;
    *(uint8_t*)0x7fff001fee41 = t403;
    *(uint64_t*)0x7fff001fee40 = v7007;

    // 0x140a1f748: mov qword ptr [rax + 8], r12
    *(uint8_t*)0x7fff001fee4f = t404;
    *(uint8_t*)0x7fff001fee4e = t405;
    *(uint8_t*)0x7fff001fee4d = t406;
    *(uint8_t*)0x7fff001fee4c = t407;
    *(uint8_t*)0x7fff001fee4b = t408;
    *(uint8_t*)0x7fff001fee4a = t409;
    *(uint8_t*)0x7fff001fee49 = t410;
    *(uint64_t*)0x7fff001fee48 = v6997;

    // 0x140a1f765: mov qword ptr [rax + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7043;

    // 0x140a1f799: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t411;
    *(uint8_t*)0x7fff001fef36 = t412;
    *(uint8_t*)0x7fff001fef35 = t413;
    *(uint8_t*)0x7fff001fef34 = t414;
    *(uint8_t*)0x7fff001fef33 = t415;
    *(uint8_t*)0x7fff001fef32 = t416;
    *(uint8_t*)0x7fff001fef31 = t417;
    *(uint64_t*)0x7fff001fef30 = v7120;

    // 0x140a1f7bd: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t418;
    *(uint8_t*)0x7fff001fef66 = t419;
    *(uint8_t*)0x7fff001fef65 = t420;
    *(uint8_t*)0x7fff001fef64 = t421;
    *(uint8_t*)0x7fff001fef63 = t422;
    *(uint8_t*)0x7fff001fef62 = t423;
    *(uint8_t*)0x7fff001fef61 = t424;
    *(uint64_t*)0x7fff001fef60 = v7151;

    // 0x140a1f815: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t425;
    *(uint8_t*)0x7fff001fefb6 = t426;
    *(uint8_t*)0x7fff001fefb5 = t427;
    *(uint8_t*)0x7fff001fefb4 = t428;
    *(uint8_t*)0x7fff001fefb3 = t429;
    *(uint8_t*)0x7fff001fefb2 = t430;
    *(uint8_t*)0x7fff001fefb1 = t431;
    *(uint64_t*)0x7fff001fefb0 = v7266;

    // 0x140a1f834: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x40;
    *(uint8_t*)0x7fff001fefda = 0x3e;
    *(uint8_t*)0x7fff001fefd9 = 0x57;
    *(uint64_t*)0x7fff001fefd8 = v7311;

    // 0x14049e062: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xe0;
    *(uint64_t*)0x7fff001fee38 = 0x14049e067;

    // 0x14049e06f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xe0;
    *(uint64_t*)0x7fff001feff8 = 0x14049e073;

    // 0x4749e42421f5952: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t432;
    *(uint8_t*)0x4749e42421f5952 = t432;

    // 0x4749e42421f5954: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t433;
    *(uint8_t*)0x4749e42421f5952 = t433;

    // 0x4749e42421f5956: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t434;
    *(uint8_t*)0x4749e42421f5952 = t434;

    // 0x4749e42421f5958: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t435;
    *(uint8_t*)0x4749e42421f5952 = t435;

    // 0x4749e42421f595a: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t436;
    *(uint8_t*)0x4749e42421f5952 = t436;

    // 0x4749e42421f595c: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t437;
    *(uint8_t*)0x4749e42421f5952 = t437;

    // 0x4749e42421f595e: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t438;
    *(uint8_t*)0x4749e42421f5952 = t438;

    // 0x4749e42421f5960: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t439;
    *(uint8_t*)0x4749e42421f5952 = t439;

    // 0x4749e42421f5962: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t440;
    *(uint8_t*)0x4749e42421f5952 = t440;

    // 0x4749e42421f5964: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t441;
    *(uint8_t*)0x4749e42421f5952 = t441;

    // 0x4749e42421f5966: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t442;
    *(uint8_t*)0x4749e42421f5952 = t442;

    // 0x4749e42421f5968: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t443;
    *(uint8_t*)0x4749e42421f5952 = t443;

    // 0x4749e42421f596a: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t444;
    *(uint8_t*)0x4749e42421f5952 = t444;

    // 0x4749e42421f596c: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t445;
    *(uint8_t*)0x4749e42421f5952 = t445;

    // 0x4749e42421f596e: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t446;
    *(uint8_t*)0x4749e42421f5952 = t446;

    // 0x4749e42421f5970: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t447;
    *(uint8_t*)0x4749e42421f5952 = t447;

    // 0x4749e42421f5972: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t448;
    *(uint8_t*)0x4749e42421f5952 = t448;

    // 0x4749e42421f5974: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t449;
    *(uint8_t*)0x4749e42421f5952 = t449;

    // 0x4749e42421f5976: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t450;
    *(uint8_t*)0x4749e42421f5952 = t450;

    // 0x4749e42421f5978: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t451;
    *(uint8_t*)0x4749e42421f5952 = t451;

    // 0x4749e42421f597a: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t452;
    *(uint8_t*)0x4749e42421f5952 = t452;

    // 0x4749e42421f597c: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t453;
    *(uint8_t*)0x4749e42421f5952 = t453;

    // 0x4749e42421f597e: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t454;
    *(uint8_t*)0x4749e42421f5952 = t454;

    // 0x4749e42421f5980: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t455;
    *(uint8_t*)0x4749e42421f5952 = t455;

    // 0x4749e42421f5982: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t456;
    *(uint8_t*)0x4749e42421f5952 = t456;

    // 0x4749e42421f5984: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t457;
    *(uint8_t*)0x4749e42421f5952 = t457;

    // 0x4749e42421f5986: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t458;
    *(uint8_t*)0x4749e42421f5952 = t458;

    // 0x4749e42421f5988: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t459;
    *(uint8_t*)0x4749e42421f5952 = t459;

    // 0x4749e42421f598a: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t460;
    *(uint8_t*)0x4749e42421f5952 = t460;

    // 0x4749e42421f598c: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t461;
    *(uint8_t*)0x4749e42421f5952 = t461;

    // 0x4749e42421f598e: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t462;
    *(uint8_t*)0x4749e42421f5952 = t462;

    // 0x4749e42421f5990: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t463;
    *(uint8_t*)0x4749e42421f5952 = t463;

    // 0x4749e42421f5992: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t464;
    *(uint8_t*)0x4749e42421f5952 = t464;

    // 0x4749e42421f5994: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t465;
    *(uint8_t*)0x4749e42421f5952 = t465;

    // 0x4749e42421f5996: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t466;
    *(uint8_t*)0x4749e42421f5952 = t466;

    // 0x4749e42421f5998: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t467;
    *(uint8_t*)0x4749e42421f5952 = t467;

    // 0x4749e42421f599a: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t468;
    *(uint8_t*)0x4749e42421f5952 = t468;

    // 0x4749e42421f599c: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t469;
    *(uint8_t*)0x4749e42421f5952 = t469;

    // 0x4749e42421f599e: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t470;
    *(uint8_t*)0x4749e42421f5952 = t470;

    // 0x4749e42421f59a0: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t471;
    *(uint8_t*)0x4749e42421f5952 = t471;

    // 0x4749e42421f59a2: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t472;
    *(uint8_t*)0x4749e42421f5952 = t472;

    // 0x4749e42421f59a4: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t473;
    *(uint8_t*)0x4749e42421f5952 = t473;

    // 0x4749e42421f59a6: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = t474;
    *(uint8_t*)0x4749e42421f5952 = t474;
```
