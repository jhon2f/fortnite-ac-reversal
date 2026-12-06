# Devirtualized pseudocode — chain driver_140440c59

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140440c59` |
| seed | `0x1116c27a21dc6c60` |
| insns_emulated | `4000` |
| expected_insns | `1072` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1664` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1006 |
| raw mem_writes | 7012 |
| stmts after lifting | 8018 |
| constant-only writes before fold | 7008 |
| constant-only writes after fold  | 7008 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 6343 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1666
```

## CSE common sub-expressions

```
    t1 = (v3613 + v3057)
    t2 = (v3666 - v3629)
    t3 = (v3682 + v3629)
    t4 = (v3906 * v2992)
    t5 = (v3914 ^ v3912)
    t6 = (v3916 * v3912)
    t7 = (v3927 >> 0x3c)
    t8 = (v3936 >> 0x20)
    t9 = (v3938 >> (zext<64>(extract<7:0>(v3929)) & 0x3f))
   t10 = (v3954 ^ v3952)
   t11 = (v3956 * v3952)
   t12 = (v3967 >> 0x3c)
   t13 = (v3976 >> 0x20)
   t14 = (v3978 >> (zext<64>(extract<7:0>(v3969)) & 0x3f))
   t15 = (v3945 ^ v3923)
   t16 = (v3992 * v3912)
   t17 = (v3985 ^ v3963)
   t18 = (v4003 * v3952)
   t19 = (v3999 ^ v4010)
   t20 = (v4021 + v4014)
   t21 = (v4033 ^ v4031)
   t22 = (v4035 * v4031)
   t23 = (v4046 >> 0x3c)
   t24 = (v4055 >> 0x20)
   t25 = (v4057 >> (zext<64>(extract<7:0>(v4048)) & 0x3f))
   t26 = (v4064 ^ v4042)
   t27 = (v4071 * v4031)
   t28 = (v4078 ^ v4010)
   t29 = (v4089 ^ v4082)
   t30 = (v4100 ^ v4098)
   t31 = (v4102 * v4098)
   t32 = (v4113 >> 0x3c)
   t33 = (v4122 >> 0x20)
   t34 = (v4124 >> (zext<64>(extract<7:0>(v4115)) & 0x3f))
   t35 = (v4131 ^ v4109)
   t36 = (v4138 * v4098)
   t37 = (v4145 ^ v4010)
   t38 = (v4156 ^ v4149)
   t39 = (v4158 | v4091)
   t40 = concat(0x0, ((v4244 == 1) ? 0x1 : 0x0))
   t41 = (v3908 ^ v4248)
   t42 = (v4250 * v4248)
   t43 = (v4261 >> 0x3c)
   t44 = (v4270 >> 0x20)
   t45 = (v4272 >> (zext<64>(extract<7:0>(v4263)) & 0x3f))
   t46 = (v4279 ^ v4257)
   t47 = (v4286 * v4248)
   t48 = (v4293 ^ v4010)
   t49 = concat(0x0, ((v4312 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v4318)
   t51 = (v4319 * v4023)
   t52 = (v4541 - v4326)
   t53 = (v4543 + 0x74595)
   t54 = (v4570 + v4326)
   t55 = (v4740 - v4747)
   t56 = (v4763 + v4755)
   t57 = (v5007 - v4777)
   t58 = (v5201 - v4777)
   t59 = (v5228 ^ v5224)
   t60 = (v5230 * v5224)
   t61 = (v5241 >> 0x3c)
   t62 = (v5250 >> 0x20)
   t63 = (v5252 >> (zext<64>(extract<7:0>(v5243)) & 0x3f))
   t64 = (v5266 + v5216)
   t65 = (v5259 ^ v5237)
   t66 = (v5276 * v5224)
   t67 = (v5289 ^ v5287)
   t68 = (v5291 * v5287)
   t69 = (v5302 >> 0x3c)
   t70 = (v5311 >> 0x20)
   t71 = (v5313 >> (zext<64>(extract<7:0>(v5304)) & 0x3f))
   t72 = (v5320 ^ v5298)
   t73 = (v5327 * v5287)
   t74 = (v5334 ^ v5283)
   t75 = (v5345 ^ v5338)
   t76 = (v5356 ^ v5354)
   t77 = (v5358 * v5354)
   t78 = (v5369 >> 0x3c)
   t79 = (v5378 >> 0x20)
   t80 = (v5380 >> (zext<64>(extract<7:0>(v5371)) & 0x3f))
   t81 = (v5387 ^ v5365)
   t82 = (v5394 * v5354)
   t83 = (v5401 ^ v5283)
   t84 = (v5414 ^ v5412)
   t85 = (v5416 * v5412)
   t86 = (v5427 >> 0x3c)
   t87 = (v5436 >> 0x20)
   t88 = (v5438 >> (zext<64>(extract<7:0>(v5429)) & 0x3f))
   t89 = (v5452 ^ v5405)
   t90 = (v5454 | v5347)
   t91 = (v5445 ^ v5423)
   t92 = (v5468 * v5412)
   t93 = (v5475 ^ v5283)
   t94 = (v5486 ^ v5479)
   t95 = (v5533 - v5525)
   t96 = (v5488 | v5461)
   t97 = concat(0x0, ((v5565 == 1) ? 0x1 : 0x0))
   t98 = (v5226 ^ v5591)
   t99 = (v5593 * v5591)
  t100 = (v5604 >> 0x3c)
  t101 = (v5613 >> 0x20)
  t102 = (v5615 >> (zext<64>(extract<7:0>(v5606)) & 0x3f))
  t103 = (v5622 ^ v5600)
  t104 = (v5629 * v5591)
  t105 = (v5636 ^ v5283)
  t106 = (v5658 - v4777)
  t107 = (v5692 + v5684)
  t108 = (v5525 + v2792)
  t109 = (v5718 + v5710)
  t110 = (v5751 * v5753)
  t111 = (v5761 * v5759)
  t112 = (v5767 * v5753)
  t113 = (v5778 + v5763)
  t114 = (v5755 + v5788)
  t115 = (v5774 - v5788)
  t116 = (v5763 - v5788)
  t117 = zext<?>(v5831)
  t118 = zext<?>(v5836)
  t119 = zext<?>(v5844)
  t120 = zext<?>(v5853)
  t121 = zext<?>(v5862)
  t122 = (v5829 >> 0x1a)
  t123 = zext<?>(v5887)
  t124 = zext<?>(v5955)
  t125 = zext<?>(v5963)
  t126 = (v5980 >> 0x1b)
  t127 = zext<?>(v5989)
  t128 = concat(0x0, (((~(v6008) & ~(v6012)) == 1) ? 0x1 : 0x0))
  t129 = concat(0x0, (((~(v6025) & ~(v6029)) == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v6033)
  t131 = zext<?>(v6044)
  t132 = zext<?>(v6053)
  t133 = (v6054 << 0x1b)
  t134 = (v5964 | v6064)
  t135 = (v5858 >> 0x35)
  t136 = zext<?>(v6107)
  t137 = zext<?>(v6115)
  t138 = (v6089 >> 0x36)
  t139 = concat(0x0, (((~(v6146) & ~(v6150)) == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v6154)
  t141 = concat(0x0, ((v6175 == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v6179)
  t143 = zext<?>(v6187)
  t144 = concat(0x0, (((~(v6204) & ~(v6208)) == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v6212)
  t146 = zext<?>(v6221)
  t147 = concat(0x0, ((v6242 == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v6246)
  t149 = zext<?>(v6254)
  t150 = zext<?>(v6270)
  t151 = zext<?>(v6279)
  t152 = zext<?>(v6288)
  t153 = (v6289 << 0x36)
  t154 = (v6071 & v6304)
  t155 = (v6306 | v6297)
  t156 = (v5936 + v6313)
  t157 = (v6414 * v6416)
  t158 = (v6448 * v6446)
  t159 = (v6450 + v6418)
  t160 = (v6442 * v6412)
  t161 = (v6468 >> 0x27)
  t162 = (v6504 * v6416)
  t163 = (v6511 + v6462)
  t164 = (v6523 & v6466)
  t165 = (v6927 * v6929)
  t166 = (v6931 + v6462)
  t167 = (v6515 + v6920)
  t168 = (v7034 - v7018)
  t169 = (v7087 - v7089)
  t170 = (v7129 + v7089)
  t171 = (v7152 - v7154)
  t172 = (v7164 + v7154)
  t173 = (v7372 - v7374)
  t174 = (v7384 + v7374)
  t175 = (v7415 - v7407)
  t176 = (v7425 + v7417)
  t177 = concat(extract<63:8>(v7241), 0x1)
  t178 = (v7617 + v7623)
  t179 = (v7650 - v7652)
  t180 = (v7652 + v7666)
  t181 = (v7654 - v7666)
  t182 = (v6920 - v7670)
  t183 = (v7737 - v7739)
  t184 = (v7749 + v7739)
  t185 = (v7772 - v7774)
  t186 = (v7784 + v7774)
  t187 = (v7809 * v7811)
  t188 = (v7823 * v7821)
  t189 = (v7825 + v7813)
  t190 = (v7817 * v7807)
  t191 = (v7841 * v7811)
  t192 = (v7845 + v7623)
  t193 = (v7849 + v7837)
  t194 = (v7843 * v7821)
  t195 = (v7869 + v7837)
  t196 = (v8003 + v5640)
  t197 = (v8041 + v8033)
  t198 = (v7995 + v4326)
  t199 = (v8241 + v5732)
  t200 = extract<63:56>(v2048)
  t201 = extract<55:48>(v2048)
  t202 = extract<47:40>(v2048)
  t203 = extract<39:32>(v2048)
  t204 = extract<31:24>(v2048)
  t205 = extract<23:16>(v2048)
  t206 = extract<15:8>(v2048)
  t207 = extract<63:56>(v2050)
  t208 = extract<55:48>(v2050)
  t209 = extract<47:40>(v2050)
  t210 = extract<39:32>(v2050)
  t211 = extract<31:24>(v2050)
  t212 = extract<23:16>(v2050)
  t213 = extract<15:8>(v2050)
  t214 = extract<63:56>(v2054)
  t215 = extract<55:48>(v2054)
  t216 = extract<47:40>(v2054)
  t217 = extract<39:32>(v2054)
  t218 = extract<31:24>(v2054)
  t219 = extract<23:16>(v2054)
  t220 = extract<15:8>(v2054)
  t221 = extract<63:56>(v2058)
  t222 = extract<55:48>(v2058)
  t223 = extract<47:40>(v2058)
  t224 = extract<39:32>(v2058)
  t225 = extract<31:24>(v2058)
  t226 = extract<23:16>(v2058)
  t227 = extract<15:8>(v2058)
  t228 = extract<63:56>(v2056)
  t229 = extract<55:48>(v2056)
  t230 = extract<47:40>(v2056)
  t231 = extract<39:32>(v2056)
  t232 = extract<31:24>(v2056)
  t233 = extract<23:16>(v2056)
  t234 = extract<15:8>(v2056)
  t235 = extract<63:56>(v2051)
  t236 = extract<55:48>(v2051)
  t237 = extract<47:40>(v2051)
  t238 = extract<39:32>(v2051)
  t239 = extract<31:24>(v2051)
  t240 = extract<23:16>(v2051)
  t241 = extract<15:8>(v2051)
  t242 = extract<63:56>(v2053)
  t243 = extract<55:48>(v2053)
  t244 = extract<47:40>(v2053)
  t245 = extract<39:32>(v2053)
  t246 = extract<31:24>(v2053)
  t247 = extract<23:16>(v2053)
  t248 = extract<15:8>(v2053)
  t249 = extract<63:56>(v2055)
  t250 = extract<55:48>(v2055)
  t251 = extract<47:40>(v2055)
  t252 = extract<39:32>(v2055)
  t253 = extract<31:24>(v2055)
  t254 = extract<23:16>(v2055)
  t255 = extract<15:8>(v2055)
  t256 = extract<63:56>(v2057)
  t257 = extract<55:48>(v2057)
  t258 = extract<47:40>(v2057)
  t259 = extract<39:32>(v2057)
  t260 = extract<31:24>(v2057)
  t261 = extract<23:16>(v2057)
  t262 = extract<15:8>(v2057)
  t263 = extract<63:56>(v2403)
  t264 = extract<55:48>(v2403)
  t265 = extract<47:40>(v2403)
  t266 = extract<39:32>(v2403)
  t267 = extract<31:24>(v2403)
  t268 = extract<23:16>(v2403)
  t269 = extract<15:8>(v2403)
  t270 = extract<63:56>(v2059)
  t271 = extract<55:48>(v2059)
  t272 = extract<47:40>(v2059)
  t273 = extract<39:32>(v2059)
  t274 = extract<31:24>(v2059)
  t275 = extract<23:16>(v2059)
  t276 = extract<15:8>(v2059)
  t277 = extract<63:56>(v2049)
  t278 = extract<55:48>(v2049)
  t279 = extract<47:40>(v2049)
  t280 = extract<39:32>(v2049)
  t281 = extract<31:24>(v2049)
  t282 = extract<23:16>(v2049)
  t283 = extract<15:8>(v2049)
  t284 = extract<63:56>(v2940)
  t285 = extract<55:48>(v2940)
  t286 = extract<47:40>(v2940)
  t287 = extract<39:32>(v2940)
  t288 = extract<31:24>(v2940)
  t289 = extract<23:16>(v2940)
  t290 = extract<15:8>(v2940)
  t291 = extract<63:56>(v2953)
  t292 = extract<55:48>(v2953)
  t293 = extract<47:40>(v2953)
  t294 = extract<39:32>(v2953)
  t295 = extract<31:24>(v2953)
  t296 = extract<23:16>(v2953)
  t297 = extract<15:8>(v2953)
  t298 = extract<63:56>(v2979)
  t299 = extract<55:48>(v2979)
  t300 = extract<47:40>(v2979)
  t301 = extract<39:32>(v2979)
  t302 = extract<31:24>(v2979)
  t303 = extract<23:16>(v2979)
  t304 = extract<15:8>(v2979)
  t305 = extract<63:56>(v2992)
  t306 = extract<55:48>(v2992)
  t307 = extract<47:40>(v2992)
  t308 = extract<39:32>(v2992)
  t309 = extract<31:24>(v2992)
  t310 = extract<23:16>(v2992)
  t311 = extract<15:8>(v2992)
  t312 = extract<63:56>(v3018)
  t313 = extract<55:48>(v3018)
  t314 = extract<47:40>(v3018)
  t315 = extract<39:32>(v3018)
  t316 = extract<31:24>(v3018)
  t317 = extract<23:16>(v3018)
  t318 = extract<15:8>(v3018)
  t319 = extract<63:56>(v3044)
  t320 = extract<55:48>(v3044)
  t321 = extract<47:40>(v3044)
  t322 = extract<39:32>(v3044)
  t323 = extract<31:24>(v3044)
  t324 = extract<23:16>(v3044)
  t325 = extract<15:8>(v3044)
  t326 = extract<63:56>(v3057)
  t327 = extract<55:48>(v3057)
  t328 = extract<47:40>(v3057)
  t329 = extract<39:32>(v3057)
  t330 = extract<31:24>(v3057)
  t331 = extract<23:16>(v3057)
  t332 = extract<15:8>(v3057)
  t333 = extract<63:56>(v3070)
  t334 = extract<55:48>(v3070)
  t335 = extract<47:40>(v3070)
  t336 = extract<39:32>(v3070)
  t337 = extract<31:24>(v3070)
  t338 = extract<23:16>(v3070)
  t339 = extract<15:8>(v3070)
  t340 = extract<63:56>(v3083)
  t341 = extract<55:48>(v3083)
  t342 = extract<47:40>(v3083)
  t343 = extract<39:32>(v3083)
  t344 = extract<31:24>(v3083)
  t345 = extract<23:16>(v3083)
  t346 = extract<15:8>(v3083)
  t347 = extract<63:56>(v3096)
  t348 = extract<55:48>(v3096)
  t349 = extract<47:40>(v3096)
  t350 = extract<39:32>(v3096)
  t351 = extract<31:24>(v3096)
  t352 = extract<23:16>(v3096)
  t353 = extract<15:8>(v3096)
  t354 = extract<63:56>(v3109)
  t355 = extract<55:48>(v3109)
  t356 = extract<47:40>(v3109)
  t357 = extract<39:32>(v3109)
  t358 = extract<31:24>(v3109)
  t359 = extract<23:16>(v3109)
  t360 = extract<15:8>(v3109)
  t361 = (v4297 - v4304)
  t362 = (extract<31:0>(v4316) & extract<31:0>(v4246))
  t363 = extract<63:56>(v4326)
  t364 = extract<55:48>(v4326)
  t365 = extract<47:40>(v4326)
  t366 = extract<39:32>(v4326)
  t367 = extract<31:24>(v4326)
  t368 = extract<23:16>(v4326)
  t369 = extract<15:8>(v4326)
  t370 = extract<63:56>(v5640)
  t371 = extract<55:48>(v5640)
  t372 = extract<47:40>(v5640)
  t373 = extract<39:32>(v5640)
  t374 = extract<31:24>(v5640)
  t375 = extract<23:16>(v5640)
  t376 = extract<15:8>(v5640)
  t377 = extract<63:56>(v5732)
  t378 = extract<55:48>(v5732)
  t379 = extract<47:40>(v5732)
  t380 = extract<39:32>(v5732)
  t381 = extract<31:24>(v5732)
  t382 = extract<23:16>(v5732)
  t383 = extract<15:8>(v5732)
  t384 = extract<63:56>(v5800)
  t385 = extract<55:48>(v5800)
  t386 = extract<47:40>(v5800)
  t387 = extract<39:32>(v5800)
  t388 = extract<31:24>(v5800)
  t389 = extract<23:16>(v5800)
  t390 = extract<15:8>(v5800)
  t391 = extract<31:0>(v5829)
  t392 = (v5831 & 0x400)
  t393 = (v5836 + v5836)
  t394 = extract<31:0>((v5829 + v5834))
  t395 = (v5853 - v5844)
  t396 = (extract<31:0>(v5880) & 0x180000)
  t397 = (v5853 & 0x7ffffff)
  t398 = (v5862 & 0x7ffffff)
  t399 = extract<31:0>((v5982 + v5973))
  t400 = (0x400 - v5955)
  t401 = (v5963 - v5955)
  t402 = (v5989 + extract<31:0>(v6014))
  t403 = (v6033 - v5887)
  t404 = (v6044 - extract<31:0>(v6031))
  t405 = (v6033 & 0x7ffffff)
  t406 = (v6053 & 0x7ffffff)
  t407 = (0xc0000 - v6107)
  t408 = (extract<31:0>(v5982) + extract<31:0>(v6014))
  t409 = (v6154 & 0x7ffffff)
  t410 = (extract<31:0>(v6177) & extract<31:0>(v6014))
  t411 = (v6179 | extract<31:0>(v6152))
  t412 = (v6115 - v6107)
  t413 = (v5887 + extract<31:0>(v6031))
  t414 = -(v6212)
  t415 = (v6221 & 0x7ffffff)
  t416 = (extract<31:0>(v6244) & extract<31:0>(v6031))
  t417 = (v6246 | extract<31:0>(v6210))
  t418 = extract<31:0>(v6130)
  t419 = (v6270 + v6187)
  t420 = (v6279 - v6254)
  t421 = extract<63:56>(v6313)
  t422 = extract<55:48>(v6313)
  t423 = extract<47:40>(v6313)
  t424 = extract<39:32>(v6313)
  t425 = extract<31:24>(v6313)
  t426 = extract<23:16>(v6313)
  t427 = extract<15:8>(v6313)
  t428 = extract<63:56>(v6393)
  t429 = extract<55:48>(v6393)
  t430 = extract<47:40>(v6393)
  t431 = extract<39:32>(v6393)
  t432 = extract<31:24>(v6393)
  t433 = extract<23:16>(v6393)
  t434 = extract<15:8>(v6393)
  t435 = extract<63:56>(v6979)
  t436 = extract<55:48>(v6979)
  t437 = extract<47:40>(v6979)
  t438 = extract<39:32>(v6979)
  t439 = extract<31:24>(v6979)
  t440 = extract<23:16>(v6979)
  t441 = extract<15:8>(v6979)
  t442 = extract<63:56>(v7133)
  t443 = extract<55:48>(v7133)
  t444 = extract<47:40>(v7133)
  t445 = extract<39:32>(v7133)
  t446 = extract<31:24>(v7133)
  t447 = extract<23:16>(v7133)
  t448 = extract<15:8>(v7133)
  t449 = extract<63:56>(v7168)
  t450 = extract<55:48>(v7168)
  t451 = extract<47:40>(v7168)
  t452 = extract<39:32>(v7168)
  t453 = extract<31:24>(v7168)
  t454 = extract<23:16>(v7168)
  t455 = extract<15:8>(v7168)
  t456 = extract<63:56>(v7468)
  t457 = extract<55:48>(v7468)
  t458 = extract<47:40>(v7468)
  t459 = extract<39:32>(v7468)
  t460 = extract<31:24>(v7468)
  t461 = extract<23:16>(v7468)
  t462 = extract<15:8>(v7468)
  t463 = extract<63:56>(v7481)
  t464 = extract<55:48>(v7481)
  t465 = extract<47:40>(v7481)
  t466 = extract<39:32>(v7481)
  t467 = extract<31:24>(v7481)
  t468 = extract<23:16>(v7481)
  t469 = extract<15:8>(v7481)
  t470 = extract<63:56>(v7494)
  t471 = extract<55:48>(v7494)
  t472 = extract<47:40>(v7494)
  t473 = extract<39:32>(v7494)
  t474 = extract<31:24>(v7494)
  t475 = extract<23:16>(v7494)
  t476 = extract<15:8>(v7494)
  t477 = extract<63:56>(v7520)
  t478 = extract<55:48>(v7520)
  t479 = extract<47:40>(v7520)
  t480 = extract<39:32>(v7520)
  t481 = extract<31:24>(v7520)
  t482 = extract<23:16>(v7520)
  t483 = extract<15:8>(v7520)
  t484 = extract<63:56>(v7533)
  t485 = extract<55:48>(v7533)
  t486 = extract<47:40>(v7533)
  t487 = extract<39:32>(v7533)
  t488 = extract<31:24>(v7533)
  t489 = extract<23:16>(v7533)
  t490 = extract<15:8>(v7533)
  t491 = extract<63:56>(v7241)
  t492 = extract<55:48>(v7241)
  t493 = extract<47:40>(v7241)
  t494 = extract<39:32>(v7241)
  t495 = extract<31:24>(v7241)
  t496 = extract<23:16>(v7241)
  t497 = extract<15:8>(v7241)
  t498 = extract<63:56>(v7388)
  t499 = extract<55:48>(v7388)
  t500 = extract<47:40>(v7388)
  t501 = extract<39:32>(v7388)
  t502 = extract<31:24>(v7388)
  t503 = extract<23:16>(v7388)
  t504 = extract<15:8>(v7388)
  t505 = extract<63:56>(v7631)
  t506 = extract<55:48>(v7631)
  t507 = extract<47:40>(v7631)
  t508 = extract<39:32>(v7631)
  t509 = extract<31:24>(v7631)
  t510 = extract<23:16>(v7631)
  t511 = extract<15:8>(v7631)
  t512 = extract<63:56>(v7718)
  t513 = extract<55:48>(v7718)
  t514 = extract<47:40>(v7718)
  t515 = extract<39:32>(v7718)
  t516 = extract<31:24>(v7718)
  t517 = extract<23:16>(v7718)
  t518 = extract<15:8>(v7718)
  t519 = extract<63:56>(v7753)
  t520 = extract<55:48>(v7753)
  t521 = extract<47:40>(v7753)
  t522 = extract<39:32>(v7753)
  t523 = extract<31:24>(v7753)
  t524 = extract<23:16>(v7753)
  t525 = extract<15:8>(v7753)
  t526 = extract<63:56>(v7788)
  t527 = extract<55:48>(v7788)
  t528 = extract<47:40>(v7788)
  t529 = extract<39:32>(v7788)
  t530 = extract<31:24>(v7788)
  t531 = extract<23:16>(v7788)
  t532 = extract<15:8>(v7788)
  t533 = extract<63:56>(v7901)
  t534 = extract<55:48>(v7901)
  t535 = extract<47:40>(v7901)
  t536 = extract<39:32>(v7901)
  t537 = extract<31:24>(v7901)
  t538 = extract<23:16>(v7901)
  t539 = extract<15:8>(v7901)
  t540 = extract<63:56>(v8092)
  t541 = extract<55:48>(v8092)
  t542 = extract<47:40>(v8092)
  t543 = extract<39:32>(v8092)
  t544 = extract<31:24>(v8092)
  t545 = extract<23:16>(v8092)
  t546 = extract<15:8>(v8092)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421c8582: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1421bf928: mov rbp, rsp
    rbp = v2770;

    // 0x1421bf932: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1421bf93d: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1421bf945: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1421bf95b: mov r15, rax
    r15 = v2811;

    // 0x1421bf988: mov rdx, r8
    rdx = v2805;

    // 0x1421bf98b: mov rcx, r8
    rcx = v2805;

    // 0x1421bf9a4: mov rax, r8
    rax = v2868;

    // 0x1421bf9b7: imul r9, rdi
    r9 = v2882;

    // 0x1421bf9e2: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1421bf9eb: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1421bf9fd: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1421bfa06: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1421bfa12: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x1421bfa21: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1421bfa30: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1421bfa3c: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x1421bfa4b: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x1421bfa5a: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x1421bfa69: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x1421bfa78: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1421bfa87: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x1421bfab1: mov r9, r8
    r9 = v2868;

    // 0x1421bfac4: imul r10, rdi
    r10 = v3156;

    // 0x1421bfad8: mov rsi, qword ptr [r9 + rsi]
    rsi = v2921;

    // 0x1421bfaf0: mov r9, r8
    r9 = v2868;

    // 0x1421bfb03: imul r10, rdi
    r10 = v3220;

    // 0x1421bfb17: mov rsi, qword ptr [r9 + rsi]
    rsi = v2921;

    // 0x1421bfb2f: mov r9, r8
    r9 = v2868;

    // 0x1421bfb42: imul r10, rdi
    r10 = v3284;

    // 0x1421bfb56: mov rsi, qword ptr [r9 + rsi]
    rsi = v2921;

    // 0x1421bfb6e: mov r9, r8
    r9 = v2868;

    // 0x1421bfb81: imul r10, rdi
    r10 = v3348;

    // 0x1421bfb95: mov rsi, qword ptr [r9 + rsi]
    rsi = v2921;

    // 0x1421bfbaa: mov r9, r8
    r9 = v2868;

    // 0x1421bfbbd: imul r10, rdi
    r10 = v3412;

    // 0x1421bfbd1: mov rsi, qword ptr [r9 + rsi]
    rsi = v2921;

    // 0x1421bfbe9: mov r9, r8
    r9 = v2868;

    // 0x1421bfbfc: imul r10, rdi
    r10 = v3476;

    // 0x1421bfc10: mov rsi, qword ptr [r9 + rsi]
    rsi = v2921;

    // 0x1421bfc28: mov r9, r8
    r9 = v2868;

    // 0x1421bfc3b: imul r10, rdi
    r10 = v3540;

    // 0x1421bfc56: mov rsi, qword ptr [r9 + rsi]
    rsi = v2921;

    // 0x1421bfc7e: add rdx, r11
    rdx = t1;

    // 0x1421bfc81: imul rdx, rdi
    rdx = v3621;

    // 0x1421bfcab: sub r10, rdx
    r10 = t2;

    // 0x1421bfcb1: add r9, rdx
    r9 = t3;

    // 0x1421bfcb8: mov rsi, rax
    rsi = v3664;

    // 0x1421bfcbb: add r9, r10
    r9 = v3690;

    // 0x1421bfccc: mov rdx, rcx
    rdx = v2849;

    // 0x1421bfcff: imul r8, rdi
    r8 = v3745;

    // 0x1421bfd17: mov r12, rsi
    r12 = v3702;

    // 0x1421bfd1e: add rax, r8
    rax = v3770;

    // 0x1421bfd4c: sub rcx, r9
    rcx = v3867;

    // 0x1421bfd4f: mov r13, r9
    r13 = v3714;

    // 0x1421bfd70: imul r8, qword ptr [rbp - 0x48]
    r8 = t4;

    // 0x1421bfd7f: mov rbx, r8
    rbx = v3908;

    // 0x1421bfd82: xor rbx, r10
    rbx = t5;

    // 0x1421bfd85: imul rbx, r10
    rbx = t6;

    // 0x1421bfd89: mov rcx, rbx
    rcx = v3923;

    // 0x1421bfd8c: shr rcx, 0x3c
    rcx = t7;

    // 0x1421bfd90: mov r11, rbx
    r11 = v3923;

    // 0x1421bfd93: shr r11, 0x20
    r11 = t8;

    // 0x1421bfd97: shr r11, cl
    r11 = t9;

    // 0x1421bfda4: mov r15, r8
    r15 = v3908;

    // 0x1421bfda7: xor r15, r14
    r15 = t10;

    // 0x1421bfdaa: imul r15, r14
    r15 = t11;

    // 0x1421bfdae: mov rcx, r15
    rcx = v3963;

    // 0x1421bfdb1: shr rcx, 0x3c
    rcx = t12;

    // 0x1421bfdb5: mov r9, r15
    r9 = v3963;

    // 0x1421bfdb8: shr r9, 0x20
    r9 = t13;

    // 0x1421bfdbc: shr r9, cl
    r9 = t14;

    // 0x1421bfdbf: xor r11, rbx
    r11 = t15;

    // 0x1421bfdc2: imul r11, r10
    r11 = t16;

    // 0x1421bfdc6: xor r9, r15
    r9 = t17;

    // 0x1421bfdc9: imul r9, r14
    r9 = t18;

    // 0x1421bfdcd: xor r11, r9
    r11 = t19;

    // 0x1421bfdda: add r10, r11
    r10 = t20;

    // 0x1421bfde7: mov rbx, r8
    rbx = v3908;

    // 0x1421bfdea: xor rbx, r11
    rbx = t21;

    // 0x1421bfded: imul rbx, r11
    rbx = t22;

    // 0x1421bfdf1: mov rcx, rbx
    rcx = v4042;

    // 0x1421bfdf4: shr rcx, 0x3c
    rcx = t23;

    // 0x1421bfdf8: mov r14, rbx
    r14 = v4042;

    // 0x1421bfdfb: shr r14, 0x20
    r14 = t24;

    // 0x1421bfdff: shr r14, cl
    r14 = t25;

    // 0x1421bfe02: xor r14, rbx
    r14 = t26;

    // 0x1421bfe05: imul r14, r11
    r14 = t27;

    // 0x1421bfe09: xor r14, r9
    r14 = t28;

    // 0x1421bfe16: xor r11, r14
    r11 = t29;

    // 0x1421bfe23: mov r14, r8
    r14 = v3908;

    // 0x1421bfe26: xor r14, rbx
    r14 = t30;

    // 0x1421bfe29: imul r14, rbx
    r14 = t31;

    // 0x1421bfe2d: mov rcx, r14
    rcx = v4109;

    // 0x1421bfe30: shr rcx, 0x3c
    rcx = t32;

    // 0x1421bfe34: mov r15, r14
    r15 = v4109;

    // 0x1421bfe37: shr r15, 0x20
    r15 = t33;

    // 0x1421bfe3b: shr r15, cl
    r15 = t34;

    // 0x1421bfe3e: xor r15, r14
    r15 = t35;

    // 0x1421bfe41: imul r15, rbx
    r15 = t36;

    // 0x1421bfe45: xor r15, r9
    r15 = t37;

    // 0x1421bfe52: xor rcx, r15
    rcx = t38;

    // 0x1421bfe79: add rdx, r13
    rdx = v3883;

    // 0x1421bfe85: or rcx, r11
    rcx = t39;

    // 0x1421bfe88: sete bl
    rbx = t40;

    // 0x1421bfe95: xor r8, r11
    r8 = t41;

    // 0x1421bfe98: imul r8, r11
    r8 = t42;

    // 0x1421bfe9c: mov rcx, r8
    rcx = v4257;

    // 0x1421bfe9f: shr rcx, 0x3c
    rcx = t43;

    // 0x1421bfea3: mov r14, r8
    r14 = v4257;

    // 0x1421bfea6: shr r14, 0x20
    r14 = t44;

    // 0x1421bfeaa: shr r14, cl
    r14 = t45;

    // 0x1421bfead: xor r14, r8
    r14 = t46;

    // 0x1421bfeb0: imul r14, r11
    r14 = t47;

    // 0x1421bfeb4: xor r14, r9
    r14 = t48;

    // 0x1421bfec9: sete al
    rax = t49;

    // 0x1421bfecc: and eax, ebx
    rax = t50;

    // 0x1421bfece: imul rax, r10
    rax = t51;

    // 0x1421bfedc: mov r14, qword ptr [rbp - 0x60]
    r14 = v3031;

    // 0x1421bfee0: mov r10, r14
    r10 = v4332;

    // 0x1421bfee3: xor r10, r9
    r10 = v4330;

    // 0x1421bfeea: mov rcx, r10
    rcx = v4343;

    // 0x1421bfef1: mov r8, r10
    r8 = v4343;

    // 0x1421bff08: mov rbx, r14
    rbx = v4332;

    // 0x1421bff0b: mov rdx, r14
    rdx = v4332;

    // 0x1421bff0e: xor rbx, r11
    rbx = v4379;

    // 0x1421bff15: mov rcx, rbx
    rcx = v4392;

    // 0x1421bff1c: mov r10, rbx
    r10 = v4392;

    // 0x1421bff3e: mov r11, r14
    r11 = v4332;

    // 0x1421bff41: xor r11, r9
    r11 = v4443;

    // 0x1421bff48: mov rcx, r11
    rcx = v4454;

    // 0x1421bff4f: mov rbx, r11
    rbx = v4454;

    // 0x1421bff7d: mov r13, qword ptr [rbp - 0x78]
    r13 = v2807;

    // 0x1421bff94: sub r9, rax
    r9 = t52;

    // 0x1421bff9e: add r9, 0x74595
    r9 = t53;

    // 0x1421bffa5: imul r9, rsi
    r9 = v4562;

    // 0x1421bffb9: mov r11, r14
    r11 = v4332;

    // 0x1421bffbc: xor r11, r10
    r11 = v4583;

    // 0x1421bffc3: mov rcx, r11
    rcx = v4594;

    // 0x1421bffca: mov r14, r11
    r14 = v4594;

    // 0x1421bfff5: mov r14, r10
    r14 = v4665;

    // 0x1421c0002: mov r11, rdx
    r11 = v4383;

    // 0x1421c0005: xor r11, r10
    r11 = v4669;

    // 0x1421c000c: mov rcx, r11
    rcx = v4680;

    // 0x1421c0013: mov rbx, r11
    rbx = v4680;

    // 0x1421c0032: add r9, rax
    r9 = t54;

    // 0x1421c0035: sub rbx, r9
    rbx = t55;

    // 0x1421c0042: add r12, rbx
    r12 = t56;

    // 0x1421c0049: add r12, r9
    r12 = v4747;

    // 0x1421c0056: mov r10, rdx
    r10 = v4383;

    // 0x1421c0059: xor r10, r9
    r10 = v4785;

    // 0x1421c0060: mov rcx, r10
    rcx = v4796;

    // 0x1421c0067: mov r8, r10
    r8 = v4796;

    // 0x1421c007e: mov rbx, rdx
    rbx = v4383;

    // 0x1421c0081: mov rsi, rdx
    rsi = v4383;

    // 0x1421c0084: xor rbx, r11
    rbx = v4832;

    // 0x1421c008b: mov rcx, rbx
    rcx = v4845;

    // 0x1421c0092: mov r10, rbx
    r10 = v4845;

    // 0x1421c00b4: mov r11, rdx
    r11 = v4383;

    // 0x1421c00b7: xor r11, r9
    r11 = v4896;

    // 0x1421c00be: mov rcx, r11
    rcx = v4907;

    // 0x1421c00c5: mov rbx, r11
    rbx = v4907;

    // 0x1421c00dc: mov rdx, rax
    rdx = v4938;

    // 0x1421c0107: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3702;

    // 0x1421c0118: sub rbx, r12
    rbx = t57;

    // 0x1421c0126: mov rcx, rdx
    rcx = v4945;

    // 0x1421c013a: mov rdx, rsi
    rdx = v4836;

    // 0x1421c013d: mov r11, rsi
    r11 = v4836;

    // 0x1421c0140: xor r11, r9
    r11 = v5045;

    // 0x1421c0147: mov rcx, r11
    rcx = v5058;

    // 0x1421c014e: mov r14, r11
    r14 = v5058;

    // 0x1421c0188: mov r11, rdx
    r11 = v5047;

    // 0x1421c018b: xor r11, rsi
    r11 = v5141;

    // 0x1421c0192: mov rcx, r11
    rcx = v5152;

    // 0x1421c0199: mov r9, r11
    r9 = v5152;

    // 0x1421c01b3: sub r9, r12
    r9 = t58;

    // 0x1421c01b6: sub r9, rbx
    r9 = v5208;

    // 0x1421c01c3: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3018;

    // 0x1421c01ca: mov r11, rdi
    r11 = v5226;

    // 0x1421c01cd: xor r11, r10
    r11 = t59;

    // 0x1421c01d0: imul r11, r10
    r11 = t60;

    // 0x1421c01d4: mov rcx, r11
    rcx = v5237;

    // 0x1421c01d7: shr rcx, 0x3c
    rcx = t61;

    // 0x1421c01db: mov r8, r11
    r8 = v5237;

    // 0x1421c01de: shr r8, 0x20
    r8 = t62;

    // 0x1421c01e2: shr r8, cl
    r8 = t63;

    // 0x1421c01ef: add rsi, r9
    rsi = t64;

    // 0x1421c01f2: xor r8, r11
    r8 = t65;

    // 0x1421c01f5: imul r8, r10
    r8 = t66;

    // 0x1421c0203: mov r10, rdi
    r10 = v5226;

    // 0x1421c0206: xor r10, r9
    r10 = t67;

    // 0x1421c0209: imul r10, r9
    r10 = t68;

    // 0x1421c020d: mov rcx, r10
    rcx = v5298;

    // 0x1421c0210: shr rcx, 0x3c
    rcx = t69;

    // 0x1421c0214: mov r11, r10
    r11 = v5298;

    // 0x1421c0217: shr r11, 0x20
    r11 = t70;

    // 0x1421c021b: shr r11, cl
    r11 = t71;

    // 0x1421c021e: xor r11, r10
    r11 = t72;

    // 0x1421c0221: imul r11, r9
    r11 = t73;

    // 0x1421c0225: xor r11, r8
    r11 = t74;

    // 0x1421c0232: xor r9, r11
    r9 = t75;

    // 0x1421c023f: mov r14, rdi
    r14 = v5226;

    // 0x1421c0242: xor r14, r11
    r14 = t76;

    // 0x1421c0245: imul r14, r11
    r14 = t77;

    // 0x1421c0249: mov rcx, r14
    rcx = v5365;

    // 0x1421c024c: shr rcx, 0x3c
    rcx = t78;

    // 0x1421c0250: mov r10, r14
    r10 = v5365;

    // 0x1421c0253: shr r10, 0x20
    r10 = t79;

    // 0x1421c0257: shr r10, cl
    r10 = t80;

    // 0x1421c025a: xor r10, r14
    r10 = t81;

    // 0x1421c025d: imul r10, r11
    r10 = t82;

    // 0x1421c0261: xor r10, r8
    r10 = t83;

    // 0x1421c026e: mov r14, rdi
    r14 = v5226;

    // 0x1421c0271: xor r14, r11
    r14 = t84;

    // 0x1421c0274: imul r14, r11
    r14 = t85;

    // 0x1421c0278: mov rcx, r14
    rcx = v5423;

    // 0x1421c027b: shr rcx, 0x3c
    rcx = t86;

    // 0x1421c027f: mov r15, r14
    r15 = v5423;

    // 0x1421c0282: shr r15, 0x20
    r15 = t87;

    // 0x1421c0286: shr r15, cl
    r15 = t88;

    // 0x1421c0293: xor rcx, r10
    rcx = t89;

    // 0x1421c0296: or rcx, r9
    rcx = t90;

    // 0x1421c0299: xor r15, r14
    r15 = t91;

    // 0x1421c029c: imul r15, r11
    r15 = t92;

    // 0x1421c02a0: xor r15, r8
    r15 = t93;

    // 0x1421c02ad: xor r11, r15
    r11 = t94;

    // 0x1421c02b0: mov r15, rax
    r15 = v5183;

    // 0x1421c02be: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3845;

    // 0x1421c02cc: add r9, r12
    r9 = v4777;

    // 0x1421c02d9: sub r10, r9
    r10 = t95;

    // 0x1421c02e8: or r11, rcx
    r11 = t96;

    // 0x1421c02f0: sete al
    rax = t97;

    // 0x1421c02f5: mov r14, rax
    r14 = v5571;

    // 0x1421c0309: xor rdi, rdx
    rdi = t98;

    // 0x1421c030c: imul rdi, rdx
    rdi = t99;

    // 0x1421c0310: mov rcx, rdi
    rcx = v5600;

    // 0x1421c0313: shr rcx, 0x3c
    rcx = t100;

    // 0x1421c0317: mov rax, rdi
    rax = v5600;

    // 0x1421c031a: shr rax, 0x20
    rax = t101;

    // 0x1421c031e: shr rax, cl
    rax = t102;

    // 0x1421c0321: xor rax, rdi
    rax = t103;

    // 0x1421c0324: imul rax, rdx
    rax = t104;

    // 0x1421c0328: xor rax, r8
    rax = t105;

    // 0x1421c0332: mov rcx, rax
    rcx = v5640;

    // 0x1421c0335: sub rcx, r12
    rcx = t106;

    // 0x1421c0338: sub rcx, rbx
    rcx = v5660;

    // 0x1421c033b: sub rcx, rsi
    rcx = v5668;

    // 0x1421c033e: sub rcx, r10
    rcx = v5676;

    // 0x1421c034b: add rdx, rcx
    rdx = t107;

    // 0x1421c034e: add r9, qword ptr [rbp - 0xb8]
    r9 = t108;

    // 0x1421c0355: add r9, r10
    r9 = v5702;

    // 0x1421c0362: add rax, r9
    rax = t109;

    // 0x1421c0369: add rax, rdx
    rax = v5720;

    // 0x1421c037a: mov rax, qword ptr [rbp - 0x18]
    rax = v2940;

    // 0x1421c037e: imul r9, rax
    r9 = t110;

    // 0x1421c038c: mov rdi, rax
    rdi = v5753;

    // 0x1421c038f: imul rdi, rcx
    rdi = t111;

    // 0x1421c0396: imul rcx, rax
    rcx = t112;

    // 0x1421c039a: mov rax, qword ptr [rbp - 0xb0]
    rax = v3044;

    // 0x1421c03a1: add rax, rdi
    rax = t113;

    // 0x1421c03a4: imul rax, qword ptr [rbp - 0x38]
    rax = v5780;

    // 0x1421c03a9: add r9, rax
    r9 = t114;

    // 0x1421c03ac: sub rcx, rax
    rcx = t115;

    // 0x1421c03af: mov r10, rcx
    r10 = v5800;

    // 0x1421c03b6: sub rdi, rax
    rdi = t116;

    // 0x1421c03b9: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3096;

    // 0x1421c03c0: mov eax, ecx
    rax = t117;

    // 0x1421c03c2: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2966;

    // 0x1421c03c6: and eax, edx
    rax = t118;

    // 0x1421c03c8: add eax, eax
    rax = t119;

    // 0x1421c03ca: lea r13d, [rcx + rdx]
    r13 = t120;

    // 0x1421c03ce: mov r8, rdx
    r8 = v5834;

    // 0x1421c03d1: mov rdx, rcx
    rdx = v5829;

    // 0x1421c03d4: mov esi, r13d
    rsi = t120;

    // 0x1421c03d7: sub r13d, eax
    r13 = t121;

    // 0x1421c03da: mov rax, r8
    rax = v5856;

    // 0x1421c03e1: shr rcx, 0x1a
    rcx = t122;

    // 0x1421c03e5: and ecx, eax
    rcx = t123;

    // 0x1421c03f0: add r9, r10
    r9 = v5792;

    // 0x1421c03f3: or r15, qword ptr [rbp - 0x68]
    r15 = v5017;

    // 0x1421c03fb: sub rdi, r10
    rdi = v5821;

    // 0x1421c0408: and esi, ebx
    rsi = t124;

    // 0x1421c040a: and r13d, ebx
    r13 = t125;

    // 0x1421c040d: mov r15, r8
    r15 = v5856;

    // 0x1421c0414: mov r11, rdx
    r11 = v5858;

    // 0x1421c0417: shr r11, 0x1b
    r11 = t126;

    // 0x1421c041b: lea r12d, [r11 + r15]
    r12 = t127;

    // 0x1421c0427: seta r10b
    r10 = t128;

    // 0x1421c0431: seta r8b
    r8 = t129;

    // 0x1421c0435: add r12d, r10d
    r12 = t130;

    // 0x1421c0438: mov r14d, r12d
    r14 = t130;

    // 0x1421c043b: sub r12d, ecx
    r12 = t131;

    // 0x1421c043e: sub r12d, r8d
    r12 = t132;

    // 0x1421c0441: mov ebx, r12d
    rbx = t132;

    // 0x1421c0444: shl r12, 0x1b
    r12 = t133;

    // 0x1421c0448: or r13, r12
    r13 = t134;

    // 0x1421c044b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2966;

    // 0x1421c044f: mov rax, rsi
    rax = v6078;

    // 0x1421c0456: mov r12, rdx
    r12 = v5858;

    // 0x1421c0459: shr rdx, 0x35
    rdx = t135;

    // 0x1421c0464: and r14d, eax
    r14 = t136;

    // 0x1421c0467: and ebx, eax
    rbx = t137;

    // 0x1421c046d: shr r12, 0x36
    r12 = t138;

    // 0x1421c0476: seta al
    rax = t139;

    // 0x1421c0479: add r11d, r10d
    r11 = t140;

    // 0x1421c0486: sete r15b
    r15 = t141;

    // 0x1421c048a: and r15d, r10d
    r15 = t142;

    // 0x1421c048d: or r15d, eax
    r15 = t143;

    // 0x1421c0495: seta al
    rax = t144;

    // 0x1421c0498: add ecx, r8d
    rcx = t145;

    // 0x1421c049b: neg ecx
    rcx = t146;

    // 0x1421c04a6: sete r10b
    r10 = t147;

    // 0x1421c04aa: and r10d, r8d
    r10 = t148;

    // 0x1421c04ad: or r10d, eax
    r10 = t149;

    // 0x1421c04b0: add r10d, edx
    r10 = t149;

    // 0x1421c04b3: add r12d, esi
    r12 = t150;

    // 0x1421c04b6: add r12d, r15d
    r12 = t151;

    // 0x1421c04b9: sub r12d, r10d
    r12 = t152;

    // 0x1421c04bc: shl r12, 0x36
    r12 = t153;

    // 0x1421c04ca: and r13, rax
    r13 = t154;

    // 0x1421c04cd: or r13, r12
    r13 = t155;

    // 0x1421c04d7: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5800;

    // 0x1421c04db: sub rbx, qword ptr [rbp - 0x28]
    rbx = v6331;

    // 0x1421c04df: add rdi, r13
    rdi = t156;

    // 0x1421c04e7: add r9, rdi
    r9 = v5910;

    // 0x1421c04ea: sub rbx, rdi
    rbx = v6333;

    // 0x1421c04ed: mov rax, qword ptr [rbp - 0x98]
    rax = v5571;

    // 0x1421c04f4: or rax, qword ptr [rbp - 0x30]
    rax = v5543;

    // 0x1421c0503: add rbx, r9
    rbx = v6353;

    // 0x1421c0518: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2953;

    // 0x1421c051c: imul rcx, rsi
    rcx = t157;

    // 0x1421c0520: mov r8, qword ptr [rbp - 0x40]
    r8 = v4711;

    // 0x1421c0524: or r8, qword ptr [rbp - 0x38]
    r8 = v4523;

    // 0x1421c052c: imul r8, rsi
    r8 = v6416;

    // 0x1421c053a: mov r10, r8
    r10 = v6442;

    // 0x1421c053d: imul r10, rdi
    r10 = t158;

    // 0x1421c0541: add r10, rcx
    r10 = t159;

    // 0x1421c0544: imul r8, rax
    r8 = t160;

    // 0x1421c0548: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3070;

    // 0x1421c054f: mov rax, rdx
    rax = v6466;

    // 0x1421c0552: shr rax, 0x27
    rax = t161;

    // 0x1421c0556: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3031;

    // 0x1421c055e: mov r12, rcx
    r12 = v6477;

    // 0x1421c0569: add r12, rax
    r12 = v6479;

    // 0x1421c056f: imul rdi, rsi
    rdi = t162;

    // 0x1421c0573: add rdi, r8
    rdi = t163;

    // 0x1421c0583: and rax, rdx
    rax = t164;

    // 0x1421c0589: mov rsi, rax
    rsi = v6539;

    // 0x1421c058c: mov rax, r12
    rax = v6496;

    // 0x1421c0597: add r12, rsi
    r12 = v6544;

    // 0x1421c05ca: mov rdx, r12
    rdx = v6562;

    // 0x1421c05d7: mov r14, r12
    r14 = v6562;

    // 0x1421c05f5: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4167;

    // 0x1421c05fc: mov rbx, qword ptr [rbp - 0x100]
    rbx = v4194;

    // 0x1421c0603: mov r13, qword ptr [rbp - 0xf8]
    r13 = v4213;

    // 0x1421c0621: mov r11, r12
    r11 = v6562;

    // 0x1421c0678: mov rax, qword ptr [rbp - 0x50]
    rax = v2953;

    // 0x1421c0686: imul rax, rcx
    rax = t165;

    // 0x1421c068a: add rax, r8
    rax = t166;

    // 0x1421c068d: add rdi, rsi
    rdi = t167;

    // 0x1421c0690: mov r8, qword ptr [rbp - 0x10]
    r8 = v5918;

    // 0x1421c0698: add r10, rdi
    r10 = v6454;

    // 0x1421c069b: sub rax, rdi
    rax = v6935;

    // 0x1421c069e: mov r13, qword ptr [rbp - 0xc0]
    r13 = v6371;

    // 0x1421c06a9: add rax, r10
    rax = v6957;

    // 0x1421c06b0: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2966;

    // 0x1421c06b4: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3442;

    // 0x1421c06be: mov rax, rcx
    rax = v7002;

    // 0x1421c06c1: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6424;

    // 0x1421c06c5: imul rax, rdi
    rax = v7010;

    // 0x1421c06cf: mov rax, qword ptr [rbp - 0xc8]
    rax = v6313;

    // 0x1421c06d6: sub rax, rdx
    rax = t168;

    // 0x1421c06dd: add rdx, rax
    rdx = v7018;

    // 0x1421c06e0: sub rcx, rax
    rcx = v7026;

    // 0x1421c06e7: add rcx, rdx
    rcx = v7048;

    // 0x1421c06ee: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2979;

    // 0x1421c06f2: mov rax, qword ptr [rbp - 0x128]
    rax = v3581;

    // 0x1421c06f9: sub rdx, rax
    rdx = t169;

    // 0x1421c06fc: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5017;

    // 0x1421c0700: or rcx, qword ptr [rbp - 0x38]
    rcx = v4523;

    // 0x1421c0704: or rcx, qword ptr [rbp - 0x40]
    rcx = v7101;

    // 0x1421c0708: or rcx, r13
    rcx = v7108;

    // 0x1421c070b: or rcx, qword ptr [rbp - 0x88]
    rcx = v7115;

    // 0x1421c0712: imul rdx, rcx
    rdx = v7091;

    // 0x1421c0716: add rdx, rax
    rdx = t170;

    // 0x1421c071d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2992;

    // 0x1421c0721: mov rax, qword ptr [rbp - 0x58]
    rax = v3378;

    // 0x1421c0725: sub rdx, rax
    rdx = t171;

    // 0x1421c0728: imul rdx, rcx
    rdx = v7156;

    // 0x1421c072c: add rdx, rax
    rdx = t172;

    // 0x1421c0740: mov r15, qword ptr [rbp - 0x118]
    r15 = v2805;

    // 0x1421c074b: imul rax, rcx
    rax = v7198;

    // 0x1421c0764: imul rax, rcx
    rax = v7225;

    // 0x1421c0775: imul rdx, qword ptr [rbp - 0x90]
    rdx = v3018;

    // 0x1421c078b: mov r12, qword ptr [rbp - 0x60]
    r12 = v3031;

    // 0x1421c07a1: mov rax, rdi
    rax = v7255;

    // 0x1421c07a8: add rax, r9
    rax = v7251;

    // 0x1421c07b5: mov r10, qword ptr [rbp - 0x78]
    r10 = v2807;

    // 0x1421c07c4: add r11, r9
    r11 = v7279;

    // 0x1421c07d8: mov r9, r12
    r9 = v7249;

    // 0x1421c07df: add r8, rdi
    r8 = v7306;

    // 0x1421c07e2: add r9, rdi
    r9 = v7300;

    // 0x1421c07e5: mov r14, qword ptr [rbp - 0x10]
    r14 = v5918;

    // 0x1421c07ed: add rax, r8
    rax = v7338;

    // 0x1421c07f0: sub r9, r8
    r9 = v7328;

    // 0x1421c07f7: add r9, rax
    r9 = v7342;

    // 0x1421c07fa: mov r8, r9
    r8 = v7362;

    // 0x1421c07fd: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3044;

    // 0x1421c0804: mov rax, qword ptr [rbp - 0x148]
    rax = v3506;

    // 0x1421c080b: sub r9, rax
    r9 = t173;

    // 0x1421c080e: imul r9, rcx
    r9 = v7376;

    // 0x1421c0812: add r9, rax
    r9 = t174;

    // 0x1421c081f: mov r11, r10
    r11 = v7277;

    // 0x1421c0828: mov r10, qword ptr [rbp - 0x140]
    r10 = v3057;

    // 0x1421c082f: sub r10, rax
    r10 = t175;

    // 0x1421c083c: add rdi, r10
    rdi = t176;

    // 0x1421c083f: mov r15, qword ptr [rbp - 0xe0]
    r15 = v5121;

    // 0x1421c0850: mov r10, r11
    r10 = v7398;

    // 0x1421c0863: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x1421c086a: mov r15, qword ptr [rbp - 0x80]
    r15 = v5732;

    // 0x1421c0872: mov r15, qword ptr [rbp - 0x18]
    r15 = v6393;

    // 0x1421c087b: mov r15, qword ptr [rbp - 0x50]
    r15 = v6979;

    // 0x1421c0884: mov r15, qword ptr [rbp - 0x20]
    r15 = v7068;

    // 0x1421c088d: mov r15, qword ptr [rbp - 0x70]
    r15 = v7133;

    // 0x1421c0896: mov r15, qword ptr [rbp - 0x48]
    r15 = v7168;

    // 0x1421c08a2: mov r15, qword ptr [rbp - 0x58]
    r15 = v7206;

    // 0x1421c08c6: setne dl
    rdx = t177;

    // 0x1421c08c9: or dl, r11b
    rdx = t177;

    // 0x1421c08cc: and dl, bl
    rdx = t177;

    // 0x1421c08d2: or r8, r13
    r8 = v7608;

    // 0x1421c08d5: imul r8, rdi
    r8 = v7427;

    // 0x1421c08e6: add r8, rdx
    r8 = t178;

    // 0x1421c08f1: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3070;

    // 0x1421c08f8: mov r8, qword ptr [rbp - 0x158]
    r8 = v3250;

    // 0x1421c08ff: sub rdi, r8
    rdi = t179;

    // 0x1421c0902: mov r9, qword ptr [rbp - 0x28]
    r9 = v6424;

    // 0x1421c0906: mov rax, r9
    rax = v7662;

    // 0x1421c0909: imul rax, rdi
    rax = v7654;

    // 0x1421c090d: add r8, rax
    r8 = t180;

    // 0x1421c0910: sub rdi, rax
    rdi = t181;

    // 0x1421c0913: sub rsi, r8
    rsi = t182;

    // 0x1421c091a: add r8, rsi
    r8 = v7670;

    // 0x1421c091d: sub rdi, rsi
    rdi = v7678;

    // 0x1421c0924: add rdi, r8
    rdi = v7698;

    // 0x1421c092f: mov rax, qword ptr [rbp - 0x170]
    rax = v3083;

    // 0x1421c0936: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3186;

    // 0x1421c093d: sub rax, rsi
    rax = t183;

    // 0x1421c0940: imul rax, rcx
    rax = v7741;

    // 0x1421c0944: add rax, rsi
    rax = t184;

    // 0x1421c094f: mov rax, qword ptr [rbp - 0xa0]
    rax = v3096;

    // 0x1421c0956: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3314;

    // 0x1421c095d: sub rax, rsi
    rax = t185;

    // 0x1421c0960: imul rax, rcx
    rax = v7776;

    // 0x1421c0964: add rax, rsi
    rax = t186;

    // 0x1421c097d: mov r8, qword ptr [rbp - 0x178]
    r8 = v3109;

    // 0x1421c0984: imul rsi, r8
    rsi = t187;

    // 0x1421c0988: imul r9, r8
    r9 = v7811;

    // 0x1421c0996: mov rax, r9
    rax = v7817;

    // 0x1421c0999: imul rax, rdi
    rax = t188;

    // 0x1421c099d: add rax, rsi
    rax = t189;

    // 0x1421c09a0: imul r9, rcx
    r9 = t190;

    // 0x1421c09a8: mov rsi, r8
    rsi = v7811;

    // 0x1421c09ab: imul rcx, r8
    rcx = t191;

    // 0x1421c09af: add rcx, rdx
    rcx = t192;

    // 0x1421c09b2: add rcx, r9
    rcx = t193;

    // 0x1421c09b9: imul rsi, rdi
    rsi = t194;

    // 0x1421c09bd: add rsi, r9
    rsi = t195;

    // 0x1421c09c0: add rax, rcx
    rax = v7829;

    // 0x1421c09c3: sub rsi, rcx
    rsi = v7873;

    // 0x1421c09ca: add rsi, rax
    rsi = v7881;

    // 0x1421c09e2: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3714;

    // 0x1421c09e9: sub rax, rdx
    rax = v7922;

    // 0x1421c09fd: add rcx, rdx
    rcx = v7929;

    // 0x1421c0a15: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2792;

    // 0x1421c0a1c: mov r8, qword ptr [rbp - 0x150]
    r8 = v3005;

    // 0x1421c0a48: add rdx, qword ptr [rbp - 0xd8]
    rdx = t196;

    // 0x1421c0a4f: sub rdx, rsi
    rdx = v8025;

    // 0x1421c0a5c: add rdi, rdx
    rdi = t197;

    // 0x1421c0a67: add rsi, rax
    rsi = v7974;

    // 0x1421c0a77: add rax, rdi
    rax = v8065;

    // 0x1421c0a82: add rcx, qword ptr [rbp - 0x110]
    rcx = t198;

    // 0x1421c0a9b: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4523;

    // 0x1421c0a9f: imul rax, rdi
    rax = v8111;

    // 0x1421c0aad: imul rdi, rcx
    rdi = v8119;

    // 0x1421c0ac4: sub rdi, rdx
    rdi = v8121;

    // 0x1421c0ad9: sub rdi, rsi
    rdi = v8133;

    // 0x1421c0ae7: sub rdi, rcx
    rdi = v8155;

    // 0x1421c0aea: mov r9, rdi
    r9 = v8175;

    // 0x1421c0b01: add rax, rdx
    rax = v8199;

    // 0x1421c0b04: add rax, rsi
    rax = v8207;

    // 0x1421c0b07: add rax, rcx
    rax = v8215;

    // 0x1421c0b0a: add rax, rdi
    rax = v8223;

    // 0x1421c0b1a: add rcx, qword ptr [rbp - 0x80]
    rcx = t199;

    // 0x1421c0b25: pop rbp
    rbp = v2057;

    // 0x140401bd8: mov rsp, r12
    rsp = v7466;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7481;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7494;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7507;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7520;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7533;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7241;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7370;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7388;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7631;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7718;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7753;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7788;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7901;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140401be8: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t200;
    *(uint8_t*)0x7fff001fee4e = t201;
    *(uint8_t*)0x7fff001fee4d = t202;
    *(uint8_t*)0x7fff001fee4c = t203;
    *(uint8_t*)0x7fff001fee4b = t204;
    *(uint8_t*)0x7fff001fee4a = t205;
    *(uint8_t*)0x7fff001fee49 = t206;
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
    *(uint8_t*)0x7fff001fee77 = t207;
    *(uint8_t*)0x7fff001fee76 = t208;
    *(uint8_t*)0x7fff001fee75 = t209;
    *(uint8_t*)0x7fff001fee74 = t210;
    *(uint8_t*)0x7fff001fee73 = t211;
    *(uint8_t*)0x7fff001fee72 = t212;
    *(uint8_t*)0x7fff001fee71 = t213;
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
    *(uint8_t*)0x7fff001fee97 = t214;
    *(uint8_t*)0x7fff001fee96 = t215;
    *(uint8_t*)0x7fff001fee95 = t216;
    *(uint8_t*)0x7fff001fee94 = t217;
    *(uint8_t*)0x7fff001fee93 = t218;
    *(uint8_t*)0x7fff001fee92 = t219;
    *(uint8_t*)0x7fff001fee91 = t220;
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
    *(uint8_t*)0x7fff001feecf = t221;
    *(uint8_t*)0x7fff001feece = t222;
    *(uint8_t*)0x7fff001feecd = t223;
    *(uint8_t*)0x7fff001feecc = t224;
    *(uint8_t*)0x7fff001feecb = t225;
    *(uint8_t*)0x7fff001feeca = t226;
    *(uint8_t*)0x7fff001feec9 = t227;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t228;
    *(uint8_t*)0x7fff001fee26 = t229;
    *(uint8_t*)0x7fff001fee25 = t230;
    *(uint8_t*)0x7fff001fee24 = t231;
    *(uint8_t*)0x7fff001fee23 = t232;
    *(uint8_t*)0x7fff001fee22 = t233;
    *(uint8_t*)0x7fff001fee21 = t234;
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
    *(uint8_t*)0x7fff001fef2f = t235;
    *(uint8_t*)0x7fff001fef2e = t236;
    *(uint8_t*)0x7fff001fef2d = t237;
    *(uint8_t*)0x7fff001fef2c = t238;
    *(uint8_t*)0x7fff001fef2b = t239;
    *(uint8_t*)0x7fff001fef2a = t240;
    *(uint8_t*)0x7fff001fef29 = t241;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t242;
    *(uint8_t*)0x7fff001fef3e = t243;
    *(uint8_t*)0x7fff001fef3d = t244;
    *(uint8_t*)0x7fff001fef3c = t245;
    *(uint8_t*)0x7fff001fef3b = t246;
    *(uint8_t*)0x7fff001fef3a = t247;
    *(uint8_t*)0x7fff001fef39 = t248;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t249;
    *(uint8_t*)0x7fff001fef46 = t250;
    *(uint8_t*)0x7fff001fef45 = t251;
    *(uint8_t*)0x7fff001fef44 = t252;
    *(uint8_t*)0x7fff001fef43 = t253;
    *(uint8_t*)0x7fff001fef42 = t254;
    *(uint8_t*)0x7fff001fef41 = t255;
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
    *(uint8_t*)0x7fff001fef67 = t256;
    *(uint8_t*)0x7fff001fef66 = t257;
    *(uint8_t*)0x7fff001fef65 = t258;
    *(uint8_t*)0x7fff001fef64 = t259;
    *(uint8_t*)0x7fff001fef63 = t260;
    *(uint8_t*)0x7fff001fef62 = t261;
    *(uint8_t*)0x7fff001fef61 = t262;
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
    *(uint8_t*)0x7fff001fef97 = t263;
    *(uint8_t*)0x7fff001fef96 = t264;
    *(uint8_t*)0x7fff001fef95 = t265;
    *(uint8_t*)0x7fff001fef94 = t266;
    *(uint8_t*)0x7fff001fef93 = t267;
    *(uint8_t*)0x7fff001fef92 = t268;
    *(uint8_t*)0x7fff001fef91 = t269;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t270;
    *(uint8_t*)0x7fff001fef9e = t271;
    *(uint8_t*)0x7fff001fef9d = t272;
    *(uint8_t*)0x7fff001fef9c = t273;
    *(uint8_t*)0x7fff001fef9b = t274;
    *(uint8_t*)0x7fff001fef9a = t275;
    *(uint8_t*)0x7fff001fef99 = t276;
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
    *(uint8_t*)0x7fff001fefb7 = t277;
    *(uint8_t*)0x7fff001fefb6 = t278;
    *(uint8_t*)0x7fff001fefb5 = t279;
    *(uint8_t*)0x7fff001fefb4 = t280;
    *(uint8_t*)0x7fff001fefb3 = t281;
    *(uint8_t*)0x7fff001fefb2 = t282;
    *(uint8_t*)0x7fff001fefb1 = t283;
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

    // 0x140440c70: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421c8593: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421c85a4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1421bf927: push rbp
    *(uint8_t*)0x7fff001fee37 = t256;
    *(uint8_t*)0x7fff001fee36 = t257;
    *(uint8_t*)0x7fff001fee35 = t258;
    *(uint8_t*)0x7fff001fee34 = t259;
    *(uint8_t*)0x7fff001fee33 = t260;
    *(uint8_t*)0x7fff001fee32 = t261;
    *(uint8_t*)0x7fff001fee31 = t262;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1421bf936: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x2f;
    *(uint8_t*)0x7fff001fed7e = 0x33;
    *(uint8_t*)0x7fff001fed7d = 0x3f;
    *(uint8_t*)0x7fff001fed7c = 0xf8;
    *(uint8_t*)0x7fff001fed7b = 0x58;
    *(uint8_t*)0x7fff001fed7a = 0xc3;
    *(uint8_t*)0x7fff001fed79 = 0xcc;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x1421bf977: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x8ccabf1f96bafba;

    // 0x1421bf98e: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v2805;

    // 0x1421bf9db: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x1421bf9e7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t284;
    *(uint8_t*)0x7fff001fee1e = t285;
    *(uint8_t*)0x7fff001fee1d = t286;
    *(uint8_t*)0x7fff001fee1c = t287;
    *(uint8_t*)0x7fff001fee1b = t288;
    *(uint8_t*)0x7fff001fee1a = t289;
    *(uint8_t*)0x7fff001fee19 = t290;
    *(uint64_t*)0x7fff001fee18 = v2940;

    // 0x1421bf9f0: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t291;
    *(uint8_t*)0x7fff001fede6 = t292;
    *(uint8_t*)0x7fff001fede5 = t293;
    *(uint8_t*)0x7fff001fede4 = t294;
    *(uint8_t*)0x7fff001fede3 = t295;
    *(uint8_t*)0x7fff001fede2 = t296;
    *(uint8_t*)0x7fff001fede1 = t297;
    *(uint64_t*)0x7fff001fede0 = v2953;

    // 0x1421bf9f9: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2966;

    // 0x1421bfa02: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t298;
    *(uint8_t*)0x7fff001fedc6 = t299;
    *(uint8_t*)0x7fff001fedc5 = t300;
    *(uint8_t*)0x7fff001fedc4 = t301;
    *(uint8_t*)0x7fff001fedc3 = t302;
    *(uint8_t*)0x7fff001fedc2 = t303;
    *(uint8_t*)0x7fff001fedc1 = t304;
    *(uint64_t*)0x7fff001fedc0 = v2979;

    // 0x1421bfa0e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t305;
    *(uint8_t*)0x7fff001fedee = t306;
    *(uint8_t*)0x7fff001feded = t307;
    *(uint8_t*)0x7fff001fedec = t308;
    *(uint8_t*)0x7fff001fedeb = t309;
    *(uint8_t*)0x7fff001fedea = t310;
    *(uint8_t*)0x7fff001fede9 = t311;
    *(uint64_t*)0x7fff001fede8 = v2992;

    // 0x1421bfa1a: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x40;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x3d;
    *(uint64_t*)0x7fff001fece0 = v3005;

    // 0x1421bfa29: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t312;
    *(uint8_t*)0x7fff001feda6 = t313;
    *(uint8_t*)0x7fff001feda5 = t314;
    *(uint8_t*)0x7fff001feda4 = t315;
    *(uint8_t*)0x7fff001feda3 = t316;
    *(uint8_t*)0x7fff001feda2 = t317;
    *(uint8_t*)0x7fff001feda1 = t318;
    *(uint64_t*)0x7fff001feda0 = v3018;

    // 0x1421bfa38: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3031;

    // 0x1421bfa44: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t319;
    *(uint8_t*)0x7fff001fed86 = t320;
    *(uint8_t*)0x7fff001fed85 = t321;
    *(uint8_t*)0x7fff001fed84 = t322;
    *(uint8_t*)0x7fff001fed83 = t323;
    *(uint8_t*)0x7fff001fed82 = t324;
    *(uint8_t*)0x7fff001fed81 = t325;
    *(uint64_t*)0x7fff001fed80 = v3044;

    // 0x1421bfa53: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = t326;
    *(uint8_t*)0x7fff001fecf6 = t327;
    *(uint8_t*)0x7fff001fecf5 = t328;
    *(uint8_t*)0x7fff001fecf4 = t329;
    *(uint8_t*)0x7fff001fecf3 = t330;
    *(uint8_t*)0x7fff001fecf2 = t331;
    *(uint8_t*)0x7fff001fecf1 = t332;
    *(uint64_t*)0x7fff001fecf0 = v3057;

    // 0x1421bfa62: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t333;
    *(uint8_t*)0x7fff001fed8e = t334;
    *(uint8_t*)0x7fff001fed8d = t335;
    *(uint8_t*)0x7fff001fed8c = t336;
    *(uint8_t*)0x7fff001fed8b = t337;
    *(uint8_t*)0x7fff001fed8a = t338;
    *(uint8_t*)0x7fff001fed89 = t339;
    *(uint64_t*)0x7fff001fed88 = v3070;

    // 0x1421bfa71: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = t340;
    *(uint8_t*)0x7fff001fecc6 = t341;
    *(uint8_t*)0x7fff001fecc5 = t342;
    *(uint8_t*)0x7fff001fecc4 = t343;
    *(uint8_t*)0x7fff001fecc3 = t344;
    *(uint8_t*)0x7fff001fecc2 = t345;
    *(uint8_t*)0x7fff001fecc1 = t346;
    *(uint64_t*)0x7fff001fecc0 = v3083;

    // 0x1421bfa80: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t347;
    *(uint8_t*)0x7fff001fed96 = t348;
    *(uint8_t*)0x7fff001fed95 = t349;
    *(uint8_t*)0x7fff001fed94 = t350;
    *(uint8_t*)0x7fff001fed93 = t351;
    *(uint8_t*)0x7fff001fed92 = t352;
    *(uint8_t*)0x7fff001fed91 = t353;
    *(uint64_t*)0x7fff001fed90 = v3096;

    // 0x1421bfa8f: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = t354;
    *(uint8_t*)0x7fff001fecbe = t355;
    *(uint8_t*)0x7fff001fecbd = t356;
    *(uint8_t*)0x7fff001fecbc = t357;
    *(uint8_t*)0x7fff001fecbb = t358;
    *(uint8_t*)0x7fff001fecba = t359;
    *(uint8_t*)0x7fff001fecb9 = t360;
    *(uint64_t*)0x7fff001fecb8 = v3109;

    // 0x1421bfaa0: mov qword ptr [r10 + rsi], r9
    *(uint8_t*)0x7fff001fecb7 = 0xf3;
    *(uint8_t*)0x7fff001fecb6 = 0x96;
    *(uint8_t*)0x7fff001fecb5 = 0xb6;
    *(uint8_t*)0x7fff001fecb4 = 0x2e;
    *(uint8_t*)0x7fff001fecb3 = 0x29;
    *(uint8_t*)0x7fff001fecb2 = 0x96;
    *(uint8_t*)0x7fff001fecb1 = 0x4e;
    *(uint64_t*)0x7fff001fecb0 = v2921;

    // 0x1421bfadc: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0xf3;
    *(uint8_t*)0x7fff001fecce = 0x96;
    *(uint8_t*)0x7fff001feccd = 0xb6;
    *(uint8_t*)0x7fff001feccc = 0x2e;
    *(uint8_t*)0x7fff001feccb = 0x29;
    *(uint8_t*)0x7fff001fecca = 0x96;
    *(uint8_t*)0x7fff001fecc9 = 0x4e;
    *(uint64_t*)0x7fff001fecc8 = v3186;

    // 0x1421bfb1b: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0xf3;
    *(uint8_t*)0x7fff001fecde = 0x96;
    *(uint8_t*)0x7fff001fecdd = 0xb6;
    *(uint8_t*)0x7fff001fecdc = 0x2e;
    *(uint8_t*)0x7fff001fecdb = 0x29;
    *(uint8_t*)0x7fff001fecda = 0x96;
    *(uint8_t*)0x7fff001fecd9 = 0x4e;
    *(uint64_t*)0x7fff001fecd8 = v3250;

    // 0x1421bfb5a: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0xf3;
    *(uint8_t*)0x7fff001fecd6 = 0x96;
    *(uint8_t*)0x7fff001fecd5 = 0xb6;
    *(uint8_t*)0x7fff001fecd4 = 0x2e;
    *(uint8_t*)0x7fff001fecd3 = 0x29;
    *(uint8_t*)0x7fff001fecd2 = 0x96;
    *(uint8_t*)0x7fff001fecd1 = 0x4e;
    *(uint64_t*)0x7fff001fecd0 = v3314;

    // 0x1421bfb99: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3378;

    // 0x1421bfbd5: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0xf3;
    *(uint8_t*)0x7fff001fed06 = 0x96;
    *(uint8_t*)0x7fff001fed05 = 0xb6;
    *(uint8_t*)0x7fff001fed04 = 0x2e;
    *(uint8_t*)0x7fff001fed03 = 0x29;
    *(uint8_t*)0x7fff001fed02 = 0x96;
    *(uint8_t*)0x7fff001fed01 = 0x4e;
    *(uint64_t*)0x7fff001fed00 = v3442;

    // 0x1421bfc14: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0xf3;
    *(uint8_t*)0x7fff001fecee = 0x96;
    *(uint8_t*)0x7fff001feced = 0xb6;
    *(uint8_t*)0x7fff001fecec = 0x2e;
    *(uint8_t*)0x7fff001feceb = 0x29;
    *(uint8_t*)0x7fff001fecea = 0x96;
    *(uint8_t*)0x7fff001fece9 = 0x4e;
    *(uint64_t*)0x7fff001fece8 = v3506;

    // 0x1421bfc42: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x8d;
    *(uint8_t*)0x7fff001fed16 = 0x2d;
    *(uint8_t*)0x7fff001fed15 = 0x8a;
    *(uint8_t*)0x7fff001fed14 = 0xe4;
    *(uint8_t*)0x7fff001fed13 = 0x3f;
    *(uint8_t*)0x7fff001fed12 = 0x94;
    *(uint8_t*)0x7fff001fed11 = 0xb0;
    *(uint64_t*)0x7fff001fed10 = v2815;

    // 0x1421bfc5a: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0xf3;
    *(uint8_t*)0x7fff001fed0e = 0x96;
    *(uint8_t*)0x7fff001fed0d = 0xb6;
    *(uint8_t*)0x7fff001fed0c = 0x2e;
    *(uint8_t*)0x7fff001fed0b = 0x29;
    *(uint8_t*)0x7fff001fed0a = 0x96;
    *(uint8_t*)0x7fff001fed09 = 0x4e;
    *(uint64_t*)0x7fff001fed08 = v3581;

    // 0x1421bfc8f: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0xc8887b9b8b2ebdbf;

    // 0x1421bfc92: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1421bfca2: cmp rbx, r11
    *(bytes<0>*)<sym> = 0xc8887b9b8b2ebdc0;

    // 0x1421bfd1a: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3702;

    // 0x1421bfd2d: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x6e;
    *(uint8_t*)0x7fff001fedbe = 0x66;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0x46;
    *(uint8_t*)0x7fff001fedbb = 0xf3;
    *(uint8_t*)0x7fff001fedba = 0xfa;
    *(uint8_t*)0x7fff001fedb9 = 0x26;
    *(uint64_t*)0x7fff001fedb8 = v2807;

    // 0x1421bfd31: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb52093cc4c006fee;

    // 0x1421bfd38: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3845;

    // 0x1421bfd52: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3714;

    // 0x1421bfe60: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v4167;

    // 0x1421bfe6e: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4194;

    // 0x1421bfe7c: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4213;

    // 0x1421bfec1: cmp r14, rcx
    *(bytes<0>*)<sym> = t361;

    // 0x1421bfecc: and eax, ebx
    *(bytes<0>*)<sym> = t362;

    // 0x1421bff86: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4523;

    // 0x1421bff97: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t363;
    *(uint8_t*)0x7fff001fed26 = t364;
    *(uint8_t*)0x7fff001fed25 = t365;
    *(uint8_t*)0x7fff001fed24 = t366;
    *(uint8_t*)0x7fff001fed23 = t367;
    *(uint8_t*)0x7fff001fed22 = t368;
    *(uint8_t*)0x7fff001fed21 = t369;
    *(uint64_t*)0x7fff001fed20 = v4326;

    // 0x1421bffee: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6ca5f7ff947e3bc6;

    // 0x1421c0024: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4711;

    // 0x1421c00df: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x9d;
    *(uint8_t*)0x7fff001fed46 = 0x23;
    *(uint8_t*)0x7fff001fed45 = 0x3e;
    *(uint8_t*)0x7fff001fed44 = 0x69;
    *(uint8_t*)0x7fff001fed43 = 0xad;
    *(uint8_t*)0x7fff001fed42 = 0x18;
    *(uint8_t*)0x7fff001fed41 = 0xcf;
    *(uint64_t*)0x7fff001fed40 = v4938;

    // 0x1421c00fd: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x8b;
    *(uint8_t*)0x7fff001fed4e = 0xd7;
    *(uint8_t*)0x7fff001fed4d = 0x92;
    *(uint8_t*)0x7fff001fed4c = 0x8;
    *(uint8_t*)0x7fff001fed4b = 0x84;
    *(uint8_t*)0x7fff001fed4a = 0x86;
    *(uint8_t*)0x7fff001fed49 = 0x86;
    *(uint64_t*)0x7fff001fed48 = v4978;

    // 0x1421c011e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5017;

    // 0x1421c0174: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x42;
    *(uint8_t*)0x7fff001fed56 = 0xf1;
    *(uint8_t*)0x7fff001fed55 = 0x45;
    *(uint8_t*)0x7fff001fed54 = 0x4d;
    *(uint8_t*)0x7fff001fed53 = 0x7;
    *(uint8_t*)0x7fff001fed52 = 0xf9;
    *(uint8_t*)0x7fff001fed51 = 0x6f;
    *(uint64_t*)0x7fff001fed50 = v5121;

    // 0x1421c02b3: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5183;

    // 0x1421c02e0: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5543;

    // 0x1421c02f8: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5571;

    // 0x1421c032b: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t370;
    *(uint8_t*)0x7fff001fed5e = t371;
    *(uint8_t*)0x7fff001fed5d = t372;
    *(uint8_t*)0x7fff001fed5c = t373;
    *(uint8_t*)0x7fff001fed5b = t374;
    *(uint8_t*)0x7fff001fed5a = t375;
    *(uint8_t*)0x7fff001fed59 = t376;
    *(uint64_t*)0x7fff001fed58 = v5640;

    // 0x1421c036c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t377;
    *(uint8_t*)0x7fff001fedb6 = t378;
    *(uint8_t*)0x7fff001fedb5 = t379;
    *(uint8_t*)0x7fff001fedb4 = t380;
    *(uint8_t*)0x7fff001fedb3 = t381;
    *(uint8_t*)0x7fff001fedb2 = t382;
    *(uint8_t*)0x7fff001fedb1 = t383;
    *(uint64_t*)0x7fff001fedb0 = v5732;

    // 0x1421c03b2: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t384;
    *(uint8_t*)0x7fff001fee1e = t385;
    *(uint8_t*)0x7fff001fee1d = t386;
    *(uint8_t*)0x7fff001fee1c = t387;
    *(uint8_t*)0x7fff001fee1b = t388;
    *(uint8_t*)0x7fff001fee1a = t389;
    *(uint8_t*)0x7fff001fee19 = t390;
    *(uint64_t*)0x7fff001fee18 = v5800;

    // 0x1421c03c0: mov eax, ecx
    *(bytes<0>*)<sym> = t391;

    // 0x1421c03c6: and eax, edx
    *(bytes<0>*)<sym> = t392;

    // 0x1421c03c8: add eax, eax
    *(bytes<0>*)<sym> = t393;

    // 0x1421c03ca: lea r13d, [rcx + rdx]
    *(bytes<0>*)<sym> = t394;

    // 0x1421c03d7: sub r13d, eax
    *(bytes<0>*)<sym> = t395;

    // 0x1421c03e5: and ecx, eax
    *(bytes<0>*)<sym> = t396;

    // 0x1421c03ec: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v5895;

    // 0x1421c03f7: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5918;

    // 0x1421c0408: and esi, ebx
    *(bytes<0>*)<sym> = t397;

    // 0x1421c040a: and r13d, ebx
    *(bytes<0>*)<sym> = t398;

    // 0x1421c041b: lea r12d, [r11 + r15]
    *(bytes<0>*)<sym> = t399;

    // 0x1421c0425: cmp eax, esi
    *(bytes<0>*)<sym> = t400;

    // 0x1421c042e: cmp r13d, esi
    *(bytes<0>*)<sym> = t401;

    // 0x1421c0435: add r12d, r10d
    *(bytes<0>*)<sym> = t402;

    // 0x1421c043b: sub r12d, ecx
    *(bytes<0>*)<sym> = t403;

    // 0x1421c043e: sub r12d, r8d
    *(bytes<0>*)<sym> = t404;

    // 0x1421c0464: and r14d, eax
    *(bytes<0>*)<sym> = t405;

    // 0x1421c0467: and ebx, eax
    *(bytes<0>*)<sym> = t406;

    // 0x1421c0473: cmp r15d, r14d
    *(bytes<0>*)<sym> = t407;

    // 0x1421c0479: add r11d, r10d
    *(bytes<0>*)<sym> = t408;

    // 0x1421c047f: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = t409;

    // 0x1421c048a: and r15d, r10d
    *(bytes<0>*)<sym> = t410;

    // 0x1421c048d: or r15d, eax
    *(bytes<0>*)<sym> = t411;

    // 0x1421c0492: cmp ebx, r14d
    *(bytes<0>*)<sym> = t412;

    // 0x1421c0498: add ecx, r8d
    *(bytes<0>*)<sym> = t413;

    // 0x1421c049b: neg ecx
    *(bytes<0>*)<sym> = t414;

    // 0x1421c04a0: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t415;

    // 0x1421c04aa: and r10d, r8d
    *(bytes<0>*)<sym> = t416;

    // 0x1421c04ad: or r10d, eax
    *(bytes<0>*)<sym> = t417;

    // 0x1421c04b3: add r12d, esi
    *(bytes<0>*)<sym> = t418;

    // 0x1421c04b6: add r12d, r15d
    *(bytes<0>*)<sym> = t419;

    // 0x1421c04b9: sub r12d, r10d
    *(bytes<0>*)<sym> = t420;

    // 0x1421c04d0: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t421;
    *(uint8_t*)0x7fff001fed6e = t422;
    *(uint8_t*)0x7fff001fed6d = t423;
    *(uint8_t*)0x7fff001fed6c = t424;
    *(uint8_t*)0x7fff001fed6b = t425;
    *(uint8_t*)0x7fff001fed6a = t426;
    *(uint8_t*)0x7fff001fed69 = t427;
    *(uint64_t*)0x7fff001fed68 = v6313;

    // 0x1421c04f8: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6371;

    // 0x1421c0506: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t428;
    *(uint8_t*)0x7fff001fee1e = t429;
    *(uint8_t*)0x7fff001fee1d = t430;
    *(uint8_t*)0x7fff001fee1c = t431;
    *(uint8_t*)0x7fff001fee1b = t432;
    *(uint8_t*)0x7fff001fee1a = t433;
    *(uint8_t*)0x7fff001fee19 = t434;
    *(uint64_t*)0x7fff001fee18 = v6393;

    // 0x1421c0528: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6424;

    // 0x1421c05e7: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421c05ed: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x2efe44c;

    // 0x1421c060a: mov qword ptr [rbx + rsi], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v6719;

    // 0x1421c063e: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421c0652: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x42896be;

    // 0x1421c06ac: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t435;
    *(uint8_t*)0x7fff001fede6 = t436;
    *(uint8_t*)0x7fff001fede5 = t437;
    *(uint8_t*)0x7fff001fede4 = t438;
    *(uint8_t*)0x7fff001fede3 = t439;
    *(uint8_t*)0x7fff001fede2 = t440;
    *(uint8_t*)0x7fff001fede1 = t441;
    *(uint64_t*)0x7fff001fede0 = v6979;

    // 0x1421c06ea: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x60;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x4;
    *(uint64_t*)0x7fff001fee10 = v7068;

    // 0x1421c0719: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t442;
    *(uint8_t*)0x7fff001fedc6 = t443;
    *(uint8_t*)0x7fff001fedc5 = t444;
    *(uint8_t*)0x7fff001fedc4 = t445;
    *(uint8_t*)0x7fff001fedc3 = t446;
    *(uint8_t*)0x7fff001fedc2 = t447;
    *(uint8_t*)0x7fff001fedc1 = t448;
    *(uint64_t*)0x7fff001fedc0 = v7133;

    // 0x1421c072f: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t449;
    *(uint8_t*)0x7fff001fedee = t450;
    *(uint8_t*)0x7fff001feded = t451;
    *(uint8_t*)0x7fff001fedec = t452;
    *(uint8_t*)0x7fff001fedeb = t453;
    *(uint8_t*)0x7fff001fedea = t454;
    *(uint8_t*)0x7fff001fede9 = t455;
    *(uint64_t*)0x7fff001fede8 = v7168;

    // 0x1421c0756: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v7206;

    // 0x1421c086e: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t456;
    *(uint8_t*)0x7fff001fee46 = t457;
    *(uint8_t*)0x7fff001fee45 = t458;
    *(uint8_t*)0x7fff001fee44 = t459;
    *(uint8_t*)0x7fff001fee43 = t460;
    *(uint8_t*)0x7fff001fee42 = t461;
    *(uint8_t*)0x7fff001fee41 = t462;
    *(uint64_t*)0x7fff001fee40 = v7468;

    // 0x1421c0876: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t463;
    *(uint8_t*)0x7fff001fee4e = t464;
    *(uint8_t*)0x7fff001fee4d = t465;
    *(uint8_t*)0x7fff001fee4c = t466;
    *(uint8_t*)0x7fff001fee4b = t467;
    *(uint8_t*)0x7fff001fee4a = t468;
    *(uint8_t*)0x7fff001fee49 = t469;
    *(uint64_t*)0x7fff001fee48 = v7481;

    // 0x1421c087f: mov qword ptr [r12 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t470;
    *(uint8_t*)0x7fff001fee76 = t471;
    *(uint8_t*)0x7fff001fee75 = t472;
    *(uint8_t*)0x7fff001fee74 = t473;
    *(uint8_t*)0x7fff001fee73 = t474;
    *(uint8_t*)0x7fff001fee72 = t475;
    *(uint8_t*)0x7fff001fee71 = t476;
    *(uint64_t*)0x7fff001fee70 = v7494;

    // 0x1421c0888: mov qword ptr [r12 + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7507;

    // 0x1421c0891: mov qword ptr [r12 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t477;
    *(uint8_t*)0x7fff001fee96 = t478;
    *(uint8_t*)0x7fff001fee95 = t479;
    *(uint8_t*)0x7fff001fee94 = t480;
    *(uint8_t*)0x7fff001fee93 = t481;
    *(uint8_t*)0x7fff001fee92 = t482;
    *(uint8_t*)0x7fff001fee91 = t483;
    *(uint64_t*)0x7fff001fee90 = v7520;

    // 0x1421c089a: mov qword ptr [r12 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t484;
    *(uint8_t*)0x7fff001feece = t485;
    *(uint8_t*)0x7fff001feecd = t486;
    *(uint8_t*)0x7fff001feecc = t487;
    *(uint8_t*)0x7fff001feecb = t488;
    *(uint8_t*)0x7fff001feeca = t489;
    *(uint8_t*)0x7fff001feec9 = t490;
    *(uint64_t*)0x7fff001feec8 = v7533;

    // 0x1421c08a6: mov qword ptr [r12 + 0xa8], r15
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7546;

    // 0x1421c08ae: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t491;
    *(uint8_t*)0x7fff001fef2e = t492;
    *(uint8_t*)0x7fff001fef2d = t493;
    *(uint8_t*)0x7fff001fef2c = t494;
    *(uint8_t*)0x7fff001fef2b = t495;
    *(uint8_t*)0x7fff001fef2a = t496;
    *(uint8_t*)0x7fff001fef29 = t497;
    *(uint64_t*)0x7fff001fef28 = v7241;

    // 0x1421c08b6: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7370;

    // 0x1421c08be: mov qword ptr [r12 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t498;
    *(uint8_t*)0x7fff001fef3e = t499;
    *(uint8_t*)0x7fff001fef3d = t500;
    *(uint8_t*)0x7fff001fef3c = t501;
    *(uint8_t*)0x7fff001fef3b = t502;
    *(uint8_t*)0x7fff001fef3a = t503;
    *(uint8_t*)0x7fff001fef39 = t504;
    *(uint64_t*)0x7fff001fef38 = v7388;

    // 0x1421c08e9: mov qword ptr [r12 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t505;
    *(uint8_t*)0x7fff001fef46 = t506;
    *(uint8_t*)0x7fff001fef45 = t507;
    *(uint8_t*)0x7fff001fef44 = t508;
    *(uint8_t*)0x7fff001fef43 = t509;
    *(uint8_t*)0x7fff001fef42 = t510;
    *(uint8_t*)0x7fff001fef41 = t511;
    *(uint64_t*)0x7fff001fef40 = v7631;

    // 0x1421c0927: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t512;
    *(uint8_t*)0x7fff001fef66 = t513;
    *(uint8_t*)0x7fff001fef65 = t514;
    *(uint8_t*)0x7fff001fef64 = t515;
    *(uint8_t*)0x7fff001fef63 = t516;
    *(uint8_t*)0x7fff001fef62 = t517;
    *(uint8_t*)0x7fff001fef61 = t518;
    *(uint64_t*)0x7fff001fef60 = v7718;

    // 0x1421c0947: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t519;
    *(uint8_t*)0x7fff001fef96 = t520;
    *(uint8_t*)0x7fff001fef95 = t521;
    *(uint8_t*)0x7fff001fef94 = t522;
    *(uint8_t*)0x7fff001fef93 = t523;
    *(uint8_t*)0x7fff001fef92 = t524;
    *(uint8_t*)0x7fff001fef91 = t525;
    *(uint64_t*)0x7fff001fef90 = v7753;

    // 0x1421c0967: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t526;
    *(uint8_t*)0x7fff001fef9e = t527;
    *(uint8_t*)0x7fff001fef9d = t528;
    *(uint8_t*)0x7fff001fef9c = t529;
    *(uint8_t*)0x7fff001fef9b = t530;
    *(uint8_t*)0x7fff001fef9a = t531;
    *(uint8_t*)0x7fff001fef99 = t532;
    *(uint64_t*)0x7fff001fef98 = v7788;

    // 0x1421c09cd: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t533;
    *(uint8_t*)0x7fff001fefb6 = t534;
    *(uint8_t*)0x7fff001fefb5 = t535;
    *(uint8_t*)0x7fff001fefb4 = t536;
    *(uint8_t*)0x7fff001fefb3 = t537;
    *(uint8_t*)0x7fff001fefb2 = t538;
    *(uint8_t*)0x7fff001fefb1 = t539;
    *(uint64_t*)0x7fff001fefb0 = v7901;

    // 0x1421c0a00: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v7953;

    // 0x1421c0a7a: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xf4;
    *(uint8_t*)0x7fff001fefe6 = 0x57;
    *(uint8_t*)0x7fff001fefe5 = 0x3d;
    *(uint8_t*)0x7fff001fefe4 = 0xed;
    *(uint8_t*)0x7fff001fefe3 = 0xce;
    *(uint8_t*)0x7fff001fefe2 = 0x56;
    *(uint8_t*)0x7fff001fefe1 = 0x52;
    *(uint64_t*)0x7fff001fefe0 = v8073;

    // 0x1421c0a89: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t540;
    *(uint8_t*)0x7fff001fefee = t541;
    *(uint8_t*)0x7fff001fefed = t542;
    *(uint8_t*)0x7fff001fefec = t543;
    *(uint8_t*)0x7fff001fefeb = t544;
    *(uint8_t*)0x7fff001fefea = t545;
    *(uint8_t*)0x7fff001fefe9 = t546;
    *(uint64_t*)0x7fff001fefe8 = v8092;

    // 0x140401bdb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x1b;
    *(uint64_t*)0x7fff001fee38 = 0x140401be0;

    // 0x140401be8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x1b;
    *(uint64_t*)0x7fff001feff8 = 0x140401bec;

    // 0x1664: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
