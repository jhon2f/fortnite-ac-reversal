# Devirtualized pseudocode — chain driver_140434a0c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140434a0c` |
| seed | `0x1fc951c5b6077dc9` |
| insns_emulated | `3598` |
| expected_insns | `1092` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258e0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1075 |
| raw mem_writes | 6003 |
| stmts after lifting | 2348 |
| constant-only writes before fold | 1161 |
| constant-only writes after fold  | 1161 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 633 |
| CSE duplicate RHS avoided | 81 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.29 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258e2
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3094)
    t2 = (v4354 & v4350)
    t3 = (v4379 >> 0x22)
    t4 = zext<?>(v4421)
    t5 = zext<?>(v4424)
    t6 = zext<?>(v4495)
    t7 = (v4508 >> 0x19)
    t8 = zext<?>(v4533)
    t9 = zext<?>(v4541)
   t10 = (v4419 >> 0x1a)
   t11 = zext<?>(v4565)
   t12 = zext<?>(v4568)
   t13 = zext<?>(v4631)
   t14 = zext<?>(v4655)
   t15 = (v4647 << 0x1a)
   t16 = (v4542 | v4663)
   t17 = (v4700 >> 0x33)
   t18 = (v4702 >> 0x34)
   t19 = concat(0x0, (((~(v4743) & ~(v4747)) == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v4782)
   t21 = zext<?>(v4861)
   t22 = zext<?>(v4870)
   t23 = (v4887 & v4670)
   t24 = (v4879 << 0x34)
   t25 = (v4889 | v4896)
   t26 = (v4944 + v4910)
   t27 = (v4966 - v4962)
   t28 = (v4982 + v4974)
   t29 = (v4992 + v4962)
   t30 = (v5008 + v5000)
   t31 = (v5010 + v5018)
   t32 = (v5034 ^ v5030)
   t33 = (v5036 * v5030)
   t34 = (v5047 >> 0x3c)
   t35 = (v5056 >> 0x20)
   t36 = (v5058 >> (zext<64>(extract<7:0>(v5049)) & 0x3f))
   t37 = (v5065 ^ v5043)
   t38 = (v5083 ^ v5081)
   t39 = (v5085 * v5081)
   t40 = (v5096 >> 0x3c)
   t41 = (v5105 >> 0x20)
   t42 = (v5107 >> (zext<64>(extract<7:0>(v5098)) & 0x3f))
   t43 = (v5079 * v5030)
   t44 = (v5114 ^ v5092)
   t45 = (v5125 * v5081)
   t46 = (v5138 ^ v5136)
   t47 = (v5140 * v5136)
   t48 = (v5151 >> 0x3c)
   t49 = (v5160 >> 0x20)
   t50 = (v5162 >> (zext<64>(extract<7:0>(v5153)) & 0x3f))
   t51 = (v5169 ^ v5147)
   t52 = (v5176 * v5136)
   t53 = (v5183 ^ v5132)
   t54 = (v5194 ^ v5187)
   t55 = (v5205 ^ v5203)
   t56 = (v5207 * v5203)
   t57 = (v5218 >> 0x3c)
   t58 = (v5227 >> 0x20)
   t59 = (v5229 >> (zext<64>(extract<7:0>(v5220)) & 0x3f))
   t60 = (v5236 ^ v5214)
   t61 = (v5243 * v5203)
   t62 = (v5250 ^ v5132)
   t63 = (v5261 ^ v5254)
   t64 = (v5121 ^ v5132)
   t65 = (v5288 + v5270)
   t66 = (v5263 | v5196)
   t67 = concat(0x0, ((v5310 == 1) ? 0x1 : 0x0))
   t68 = (v5316 ^ v5314)
   t69 = (v5318 * v5314)
   t70 = (v5329 >> 0x3c)
   t71 = (v5338 >> 0x20)
   t72 = (v5340 >> (zext<64>(extract<7:0>(v5331)) & 0x3f))
   t73 = (v5347 ^ v5325)
   t74 = (v5354 * v5314)
   t75 = (v5361 ^ v5132)
   t76 = concat(0x0, ((v5380 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v5386)
   t78 = (v5290 * v5394)
   t79 = (v5622 - v5594)
   t80 = (v5632 + v5594)
   t81 = (v5830 - v5822)
   t82 = (v5840 + v5832)
   t83 = (v5866 ^ v5862)
   t84 = (v5868 * v5862)
   t85 = (v5879 >> 0x3c)
   t86 = (v5888 >> 0x20)
   t87 = (v5890 >> (zext<64>(extract<7:0>(v5881)) & 0x3f))
   t88 = (v5897 ^ v5875)
   t89 = (v5913 ^ v5911)
   t90 = (v5917 * v5911)
   t91 = (v5928 >> 0x3c)
   t92 = (v5937 >> 0x20)
   t93 = (v5939 >> (zext<64>(extract<7:0>(v5930)) & 0x3f))
   t94 = (v5904 * v5862)
   t95 = (v5946 ^ v5924)
   t96 = (v5957 * v5911)
   t97 = (v5964 ^ v5953)
   t98 = (v5977 ^ v5975)
   t99 = (v5979 * v5975)
  t100 = (v5990 >> 0x3c)
  t101 = (v5999 >> 0x20)
  t102 = (v6001 >> (zext<64>(extract<7:0>(v5992)) & 0x3f))
  t103 = (v6015 ^ v5968)
  t104 = (v6008 ^ v5986)
  t105 = (v6024 * v5975)
  t106 = (v6031 ^ v5953)
  t107 = (v6042 ^ v6035)
  t108 = (v6060 - v5854)
  t109 = (v6044 | v6017)
  t110 = concat(extract<63:8>(v6087), ((v6092 == 1) ? 0x1 : 0x0))
  t111 = (v6100 ^ v6096)
  t112 = (v6102 * v6096)
  t113 = (v6113 >> 0x3c)
  t114 = (v6122 >> 0x20)
  t115 = (v6124 >> (zext<64>(extract<7:0>(v6115)) & 0x3f))
  t116 = concat(extract<63:8>(v6087), (((v6092 == 1) ? 0x1 : 0x0) & 0x1))
  t117 = (v6131 ^ v6109)
  t118 = (v6160 * v6096)
  t119 = (v6167 ^ v5953)
  t120 = concat(0x0, ((v6186 == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v6193)
  t122 = zext<?>(v6196)
  t123 = (v6219 ^ v6217)
  t124 = (v6221 * v6217)
  t125 = (v6232 >> 0x3c)
  t126 = (v6241 >> 0x20)
  t127 = (v6243 >> (zext<64>(extract<7:0>(v6234)) & 0x3f))
  t128 = (v6250 ^ v6228)
  t129 = (v6257 * v6217)
  t130 = (v6264 ^ v5953)
  t131 = (v6286 - v5854)
  t132 = (v6288 - v6083)
  t133 = (v6304 + v6296)
  t134 = (v6306 * v6204)
  t135 = (v6083 + v6501)
  t136 = (v6516 + v5854)
  t137 = (v6526 - v6518)
  t138 = (v6701 - v5854)
  t139 = (v6708 - v6083)
  t140 = (v6716 - v6501)
  t141 = (v6724 - v6549)
  t142 = (v6740 + v6732)
  t143 = (v6518 + v2792)
  t144 = (v6750 + v6549)
  t145 = (v6766 + v6758)
  t146 = (v6850 * v5387)
  t147 = (v6873 - v6856)
  t148 = (v6852 + v6883)
  t149 = (v6842 - v6900)
  t150 = (v6927 - v6856)
  t151 = -(v6856)
  t152 = (v6856 + v6883)
  t153 = (v6929 - v6883)
  t154 = (v6961 - v6883)
  t155 = (v6969 + v6989)
  t156 = (v7001 - v6989)
  t157 = (v6979 - v6989)
  t158 = (v7003 * v7019)
  t159 = (v6993 + v7021)
  t160 = (v7011 - v7021)
  t161 = (v7048 + v7025)
  t162 = (v7019 | v6987)
  t163 = (v7110 - v7084)
  t164 = (v7112 * v7092)
  t165 = (v7124 - v7084)
  t166 = (v7084 + v7120)
  t167 = (v7126 - v7120)
  t168 = (v7161 + v7134)
  t169 = zext<?>(v7188)
  t170 = zext<?>(v7196)
  t171 = zext<?>(v7201)
  t172 = (v7210 - v7186)
  t173 = (v7220 + v7186)
  t174 = zext<?>(v7232)
  t175 = zext<?>(v7237)
  t176 = zext<?>(v7245)
  t177 = zext<?>(v7253)
  t178 = (v7272 >> 0x17)
  t179 = zext<?>(v7281)
  t180 = zext<?>(v7284)
  t181 = zext<?>(v7292)
  t182 = zext<?>(v7295)
  t183 = concat(0x0, (((~(v7312) & ~(v7316)) == 1) ? 0x1 : 0x0))
  t184 = concat(0x0, (((~(v7329) & ~(v7333)) == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v7337)
  t186 = zext<?>(v7348)
  t187 = zext<?>(v7356)
  t188 = zext<?>(v7365)
  t189 = zext<?>(v7374)
  t190 = (v7366 << 0x17)
  t191 = (v7254 | v7382)
  t192 = (v7186 >> 0x2e)
  t193 = zext<?>(v7412)
  t194 = concat(0x0, (((~(v7429) & ~(v7433)) == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v7437)
  t196 = concat(0x0, ((v7458 == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v7462)
  t198 = zext<?>(v7470)
  t199 = concat(0x0, (((~(v7487) & ~(v7491)) == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v7534)
  t201 = zext<?>(v7543)
  t202 = concat(0x0, ((v7564 == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v7568)
  t204 = zext<?>(v7576)
  t205 = zext<?>(v7584)
  t206 = zext<?>(v7593)
  t207 = zext<?>(v7602)
  t208 = zext<?>(v7611)
  t209 = (v7389 & v7620)
  t210 = (v7612 << 0x2e)
  t211 = (v7622 | v7629)
  t212 = (v7645 - v7636)
  t213 = (v7657 + v7636)
  t214 = (v7694 - v7661)
  t215 = (v7696 * v7704)
  t216 = (v7684 & v7710)
  t217 = (v7682 >> 0x2a)
  t218 = zext<?>(v7746)
  t219 = zext<?>(v7762)
  t220 = zext<?>(v7786)
  t221 = (v7787 << 0x2a)
  t222 = -(v7661)
  t223 = (v7815 + v7808)
  t224 = (v7661 + v7706)
  t225 = (v7823 - v7706)
  t226 = (v7849 + v7831)
  t227 = (v7898 * v7900)
  t228 = (v7900 - v7888)
  t229 = (v7902 - v7888)
  t230 = (v7888 + v7916)
  t231 = (v7920 - v7916)
  t232 = (v7916 + v7896)
  t233 = (v7936 * v7952)
  t234 = (v7928 + v7954)
  t235 = (v7944 + v7954)
  t236 = -(v7966)
  t237 = (v7982 + v7958)
  t238 = (v8027 - v8019)
  t239 = (v8029 * v7704)
  t240 = -(v8019)
  t241 = (v8019 + v8037)
  t242 = (v8043 - v8037)
  t243 = (v8067 + v8051)
  t244 = (v8092 - v8090)
  t245 = (v8102 + v8094)
  t246 = (v8118 - v8090)
  t247 = (v8138 + v8136)
  t248 = (v8090 + v2792)
  t249 = (v8164 + v8156)
  t250 = (v8140 * v7952)
  t251 = (v8166 + v8174)
  t252 = (v8199 * v8201)
  t253 = (v8207 * v8201)
  t254 = (v8213 + v8209)
  t255 = (v8209 - v8223)
  t256 = (v8235 + v8227)
  t257 = (v8257 + v8249)
  t258 = (v8249 - v8267)
  t259 = (v8279 + v8271)
  t260 = (v8281 * v8178)
  t261 = (v8271 - v8289)
  t262 = (v8301 + v8293)
  t263 = (v8293 - v8311)
  t264 = (v8323 + v8315)
  t265 = (v8203 + v3066)
  t266 = (v8337 + v8223)
  t267 = (v8353 + v8267)
  t268 = (v8361 + v8289)
  t269 = (v8369 + v8311)
  t270 = (v8393 + v8385)
  t271 = (v8395 + v6793)
  t272 = (v8577 * v8575)
  t273 = (v8583 >> 0x20)
  t274 = (v8592 >> 0x3c)
  t275 = (v8585 >> (zext<64>(extract<7:0>(v8594)) & 0x3f))
  t276 = (v8601 ^ v8579)
  t277 = (v8610 * v8575)
  t278 = (v8617 ^ v8571)
  t279 = (v8573 << 0x30)
  t280 = (v8628 | v8467)
  t281 = (v8642 * v8621)
  t282 = -(v8644)
  t283 = (v8660 * v8621)
  t284 = (v8666 ^ v8571)
  t285 = (v8668 ^ v8662)
  t286 = (v8682 * v8621)
  t287 = (v8688 - v8684)
  t288 = extract<63:56>(v2048)
  t289 = extract<55:48>(v2048)
  t290 = extract<47:40>(v2048)
  t291 = extract<39:32>(v2048)
  t292 = extract<31:24>(v2048)
  t293 = extract<23:16>(v2048)
  t294 = extract<15:8>(v2048)
  t295 = extract<63:56>(v2050)
  t296 = extract<55:48>(v2050)
  t297 = extract<47:40>(v2050)
  t298 = extract<39:32>(v2050)
  t299 = extract<31:24>(v2050)
  t300 = extract<23:16>(v2050)
  t301 = extract<15:8>(v2050)
  t302 = extract<63:56>(v2054)
  t303 = extract<55:48>(v2054)
  t304 = extract<47:40>(v2054)
  t305 = extract<39:32>(v2054)
  t306 = extract<31:24>(v2054)
  t307 = extract<23:16>(v2054)
  t308 = extract<15:8>(v2054)
  t309 = extract<63:56>(v2058)
  t310 = extract<55:48>(v2058)
  t311 = extract<47:40>(v2058)
  t312 = extract<39:32>(v2058)
  t313 = extract<31:24>(v2058)
  t314 = extract<23:16>(v2058)
  t315 = extract<15:8>(v2058)
  t316 = extract<63:56>(v2056)
  t317 = extract<55:48>(v2056)
  t318 = extract<47:40>(v2056)
  t319 = extract<39:32>(v2056)
  t320 = extract<31:24>(v2056)
  t321 = extract<23:16>(v2056)
  t322 = extract<15:8>(v2056)
  t323 = extract<63:56>(v2051)
  t324 = extract<55:48>(v2051)
  t325 = extract<47:40>(v2051)
  t326 = extract<39:32>(v2051)
  t327 = extract<31:24>(v2051)
  t328 = extract<23:16>(v2051)
  t329 = extract<15:8>(v2051)
  t330 = extract<63:56>(v2053)
  t331 = extract<55:48>(v2053)
  t332 = extract<47:40>(v2053)
  t333 = extract<39:32>(v2053)
  t334 = extract<31:24>(v2053)
  t335 = extract<23:16>(v2053)
  t336 = extract<15:8>(v2053)
  t337 = extract<63:56>(v2055)
  t338 = extract<55:48>(v2055)
  t339 = extract<47:40>(v2055)
  t340 = extract<39:32>(v2055)
  t341 = extract<31:24>(v2055)
  t342 = extract<23:16>(v2055)
  t343 = extract<15:8>(v2055)
  t344 = extract<63:56>(v2057)
  t345 = extract<55:48>(v2057)
  t346 = extract<47:40>(v2057)
  t347 = extract<39:32>(v2057)
  t348 = extract<31:24>(v2057)
  t349 = extract<23:16>(v2057)
  t350 = extract<15:8>(v2057)
  t351 = extract<63:56>(v2403)
  t352 = extract<55:48>(v2403)
  t353 = extract<47:40>(v2403)
  t354 = extract<39:32>(v2403)
  t355 = extract<31:24>(v2403)
  t356 = extract<23:16>(v2403)
  t357 = extract<15:8>(v2403)
  t358 = extract<63:56>(v2059)
  t359 = extract<55:48>(v2059)
  t360 = extract<47:40>(v2059)
  t361 = extract<39:32>(v2059)
  t362 = extract<31:24>(v2059)
  t363 = extract<23:16>(v2059)
  t364 = extract<15:8>(v2059)
  t365 = extract<63:56>(v2049)
  t366 = extract<55:48>(v2049)
  t367 = extract<47:40>(v2049)
  t368 = extract<39:32>(v2049)
  t369 = extract<31:24>(v2049)
  t370 = extract<23:16>(v2049)
  t371 = extract<15:8>(v2049)
  t372 = extract<63:56>(v2977)
  t373 = extract<55:48>(v2977)
  t374 = extract<47:40>(v2977)
  t375 = extract<39:32>(v2977)
  t376 = extract<31:24>(v2977)
  t377 = extract<23:16>(v2977)
  t378 = extract<15:8>(v2977)
  t379 = extract<63:56>(v3025)
  t380 = extract<55:48>(v3025)
  t381 = extract<47:40>(v3025)
  t382 = extract<39:32>(v3025)
  t383 = extract<31:24>(v3025)
  t384 = extract<23:16>(v3025)
  t385 = extract<15:8>(v3025)
  t386 = extract<63:56>(v3038)
  t387 = extract<55:48>(v3038)
  t388 = extract<47:40>(v3038)
  t389 = extract<39:32>(v3038)
  t390 = extract<31:24>(v3038)
  t391 = extract<23:16>(v3038)
  t392 = extract<15:8>(v3038)
  t393 = extract<63:56>(v3051)
  t394 = extract<55:48>(v3051)
  t395 = extract<47:40>(v3051)
  t396 = extract<39:32>(v3051)
  t397 = extract<31:24>(v3051)
  t398 = extract<23:16>(v3051)
  t399 = extract<15:8>(v3051)
  t400 = extract<63:56>(v3068)
  t401 = extract<55:48>(v3068)
  t402 = extract<47:40>(v3068)
  t403 = extract<39:32>(v3068)
  t404 = extract<31:24>(v3068)
  t405 = extract<23:16>(v3068)
  t406 = extract<15:8>(v3068)
  t407 = extract<31:0>(v2053)
  t408 = extract<63:56>(v3095)
  t409 = extract<55:48>(v3095)
  t410 = extract<47:40>(v3095)
  t411 = extract<39:32>(v3095)
  t412 = extract<63:56>(v3108)
  t413 = extract<55:48>(v3108)
  t414 = extract<47:40>(v3108)
  t415 = extract<39:32>(v3108)
  t416 = extract<31:24>(v3108)
  t417 = extract<23:16>(v3108)
  t418 = extract<15:8>(v3108)
  t419 = extract<63:56>(v3121)
  t420 = extract<55:48>(v3121)
  t421 = extract<47:40>(v3121)
  t422 = extract<39:32>(v3121)
  t423 = extract<31:24>(v3121)
  t424 = extract<23:16>(v3121)
  t425 = extract<15:8>(v3121)
  t426 = extract<63:56>(v3134)
  t427 = extract<55:48>(v3134)
  t428 = extract<47:40>(v3134)
  t429 = extract<39:32>(v3134)
  t430 = extract<31:24>(v3134)
  t431 = extract<23:16>(v3134)
  t432 = extract<15:8>(v3134)
  t433 = extract<63:56>(v3147)
  t434 = extract<55:48>(v3147)
  t435 = extract<47:40>(v3147)
  t436 = extract<39:32>(v3147)
  t437 = extract<31:24>(v3147)
  t438 = extract<23:16>(v3147)
  t439 = extract<15:8>(v3147)
  t440 = extract<63:56>(v3160)
  t441 = extract<55:48>(v3160)
  t442 = extract<47:40>(v3160)
  t443 = extract<39:32>(v3160)
  t444 = extract<31:24>(v3160)
  t445 = extract<23:16>(v3160)
  t446 = extract<15:8>(v3160)
  t447 = extract<31:0>(v4419)
  t448 = (v4421 & 0x3ffffff)
  t449 = (v4495 & 0x3ffffff)
  t450 = extract<31:0>(v4549)
  t451 = (extract<31:0>(v4549) & 0x3ffffff)
  t452 = (v4565 & 0x3ffffff)
  t453 = (0x3ffffff & v4565)
  t454 = (v4568 - v4631)
  t455 = extract<31:0>(v4749)
  t456 = extract<31:0>(v4727)
  t457 = (v4861 + v4782)
  t458 = extract<63:56>(v4903)
  t459 = extract<55:48>(v4903)
  t460 = extract<47:40>(v4903)
  t461 = extract<39:32>(v4903)
  t462 = extract<31:24>(v4903)
  t463 = extract<23:16>(v4903)
  t464 = extract<15:8>(v4903)
  t465 = extract<63:56>(v5270)
  t466 = extract<55:48>(v5270)
  t467 = extract<47:40>(v5270)
  t468 = extract<39:32>(v5270)
  t469 = extract<31:24>(v5270)
  t470 = extract<23:16>(v5270)
  t471 = extract<15:8>(v5270)
  t472 = (v5365 - v5372)
  t473 = (extract<31:0>(v5384) & extract<31:0>(v5312))
  t474 = extract<63:56>(v5387)
  t475 = extract<55:48>(v5387)
  t476 = extract<47:40>(v5387)
  t477 = extract<39:32>(v5387)
  t478 = extract<31:24>(v5386)
  t479 = extract<23:16>(v5386)
  t480 = extract<15:8>(v5386)
  t481 = extract<63:56>(v5022)
  t482 = extract<55:48>(v5022)
  t483 = extract<47:40>(v5022)
  t484 = extract<39:32>(v5022)
  t485 = extract<31:24>(v5022)
  t486 = extract<23:16>(v5022)
  t487 = extract<15:8>(v5022)
  t488 = (v6171 - v6178)
  t489 = (((v6092 == 1) ? 0x1 : 0x0) & 0x1)
  t490 = zext<?>(v6192)
  t491 = (extract<31:0>(v6190) & v6193)
  t492 = extract<63:56>(v6197)
  t493 = extract<55:48>(v6197)
  t494 = extract<47:40>(v6197)
  t495 = extract<39:32>(v6197)
  t496 = extract<31:24>(v6196)
  t497 = extract<23:16>(v6196)
  t498 = extract<15:8>(v6196)
  t499 = extract<63:56>(v6268)
  t500 = extract<55:48>(v6268)
  t501 = extract<47:40>(v6268)
  t502 = extract<39:32>(v6268)
  t503 = extract<31:24>(v6268)
  t504 = extract<23:16>(v6268)
  t505 = extract<15:8>(v6268)
  t506 = extract<63:56>(v6793)
  t507 = extract<55:48>(v6793)
  t508 = extract<47:40>(v6793)
  t509 = extract<39:32>(v6793)
  t510 = extract<31:24>(v6793)
  t511 = extract<23:16>(v6793)
  t512 = extract<15:8>(v6793)
  t513 = extract<63:56>(v7092)
  t514 = extract<55:48>(v7092)
  t515 = extract<47:40>(v7092)
  t516 = extract<39:32>(v7092)
  t517 = extract<31:24>(v7092)
  t518 = extract<23:16>(v7092)
  t519 = extract<15:8>(v7092)
  t520 = extract<63:56>(v7165)
  t521 = extract<55:48>(v7165)
  t522 = extract<47:40>(v7165)
  t523 = extract<39:32>(v7165)
  t524 = extract<31:24>(v7165)
  t525 = extract<23:16>(v7165)
  t526 = extract<15:8>(v7165)
  t527 = (0x51cf | extract<31:0>(v7186))
  t528 = extract<31:0>((v6829 + v7186))
  t529 = (v7196 - v7188)
  t530 = extract<31:0>(v7186)
  t531 = (v7232 & 0x7fffff)
  t532 = (v7196 & 0x7fffff)
  t533 = (v7201 & 0x7fffff)
  t534 = extract<31:0>(v7274)
  t535 = (v7281 & 0x7fffff)
  t536 = (v7237 - v7245)
  t537 = (v7253 - v7245)
  t538 = (v7292 + extract<31:0>(v7318))
  t539 = (v7337 & 0x7fffff)
  t540 = (v7337 - v7295)
  t541 = (v7356 - extract<31:0>(v7335))
  t542 = (0x7fffff & v7365)
  t543 = extract<31:0>(v7396)
  t544 = (v7284 - v7348)
  t545 = extract<31:0>(v7318)
  t546 = (v7437 & 0x7fffff)
  t547 = (extract<31:0>(v7460) & extract<31:0>(v7318))
  t548 = (v7462 | extract<31:0>(v7435))
  t549 = (v7374 - v7348)
  t550 = extract<63:56>(v7495)
  t551 = extract<55:48>(v7495)
  t552 = extract<47:40>(v7495)
  t553 = extract<39:32>(v7495)
  t554 = extract<31:24>(v7495)
  t555 = extract<23:16>(v7495)
  t556 = extract<15:8>(v7495)
  t557 = extract<63:56>(v7052)
  t558 = extract<55:48>(v7052)
  t559 = extract<47:40>(v7052)
  t560 = extract<39:32>(v7052)
  t561 = extract<31:24>(v7052)
  t562 = extract<23:16>(v7052)
  t563 = extract<15:8>(v7052)
  t564 = extract<63:56>(v7519)
  t565 = extract<55:48>(v7519)
  t566 = extract<47:40>(v7519)
  t567 = extract<39:32>(v7519)
  t568 = extract<31:24>(v7519)
  t569 = extract<23:16>(v7519)
  t570 = extract<15:8>(v7519)
  t571 = (v7295 + extract<31:0>(v7335))
  t572 = -(v7534)
  t573 = (v7543 & 0x7fffff)
  t574 = (extract<31:0>(v7566) & extract<31:0>(v7335))
  t575 = (v7568 | extract<31:0>(v7532))
  t576 = (v7576 + v7412)
  t577 = (v7593 + v7470)
  t578 = (v7602 - v7584)
  t579 = extract<31:0>(v7728)
  t580 = (extract<31:0>(v7728) + zext<?>(v7756))
  t581 = (v7762 - (v7746 + zext<?>(v7780)))
  t582 = extract<63:56>(v7224)
  t583 = extract<55:48>(v7224)
  t584 = extract<47:40>(v7224)
  t585 = extract<39:32>(v7224)
  t586 = extract<31:24>(v7224)
  t587 = extract<23:16>(v7224)
  t588 = extract<15:8>(v7224)
  t589 = extract<63:56>(v7853)
  t590 = extract<55:48>(v7853)
  t591 = extract<47:40>(v7853)
  t592 = extract<39:32>(v7853)
  t593 = extract<31:24>(v7853)
  t594 = extract<23:16>(v7853)
  t595 = extract<15:8>(v7853)
  t596 = extract<63:56>(v7986)
  t597 = extract<55:48>(v7986)
  t598 = extract<47:40>(v7986)
  t599 = extract<39:32>(v7986)
  t600 = extract<31:24>(v7986)
  t601 = extract<23:16>(v7986)
  t602 = extract<15:8>(v7986)
  t603 = extract<63:56>(v8071)
  t604 = extract<55:48>(v8071)
  t605 = extract<47:40>(v8071)
  t606 = extract<39:32>(v8071)
  t607 = extract<31:24>(v8071)
  t608 = extract<23:16>(v8071)
  t609 = extract<15:8>(v8071)
  t610 = extract<63:56>(v8180)
  t611 = extract<55:48>(v8180)
  t612 = extract<47:40>(v8180)
  t613 = extract<39:32>(v8180)
  t614 = extract<31:24>(v8180)
  t615 = extract<23:16>(v8180)
  t616 = extract<15:8>(v8180)
  t617 = extract<63:56>(v8449)
  t618 = extract<55:48>(v8449)
  t619 = extract<47:40>(v8449)
  t620 = extract<39:32>(v8449)
  t621 = extract<31:24>(v8449)
  t622 = extract<23:16>(v8449)
  t623 = extract<15:8>(v8449)
  t624 = extract<63:56>(v8457)
  t625 = extract<55:48>(v8457)
  t626 = extract<47:40>(v8457)
  t627 = extract<39:32>(v8457)
  t628 = extract<31:24>(v8457)
  t629 = extract<23:16>(v8457)
  t630 = extract<15:8>(v8457)
  t631 = extract<63:56>(v8489)
  t632 = extract<55:48>(v8489)
  t633 = extract<47:40>(v8489)
  t634 = extract<39:32>(v8489)
  t635 = extract<31:24>(v8489)
  t636 = extract<23:16>(v8489)
  t637 = extract<15:8>(v8489)
  t638 = extract<63:56>(v8487)
  t639 = extract<55:48>(v8487)
  t640 = extract<47:40>(v8487)
  t641 = extract<39:32>(v8487)
  t642 = extract<31:24>(v8487)
  t643 = extract<23:16>(v8487)
  t644 = extract<15:8>(v8487)
  t645 = extract<7:0>(v8635)
  t646 = (0x2 * extract<7:0>(v8635))
  t647 = (0x3 * extract<7:0>(v8635))
  t648 = (0x4 * extract<7:0>(v8635))
  t649 = (0x5 * extract<7:0>(v8635))
  t650 = (0x6 * extract<7:0>(v8635))
  t651 = (0x7 * extract<7:0>(v8635))
  t652 = (0x8 * extract<7:0>(v8635))
  t653 = (0x9 * extract<7:0>(v8635))
  t654 = (0xa * extract<7:0>(v8635))
  t655 = (0xb * extract<7:0>(v8635))
  t656 = (0xc * extract<7:0>(v8635))
  t657 = (0xd * extract<7:0>(v8635))
  t658 = (0xe * extract<7:0>(v8635))
  t659 = (0xf * extract<7:0>(v8635))
  t660 = (0x10 * extract<7:0>(v8635))
  t661 = (0x11 * extract<7:0>(v8635))
  t662 = (0x12 * extract<7:0>(v8635))
  t663 = (0x13 * extract<7:0>(v8635))
  t664 = (0x14 * extract<7:0>(v8635))
  t665 = (0x15 * extract<7:0>(v8635))
  t666 = (0x16 * extract<7:0>(v8635))
  t667 = (0x17 * extract<7:0>(v8635))
  t668 = (0x18 * extract<7:0>(v8635))
  t669 = (0x19 * extract<7:0>(v8635))
  t670 = (0x1a * extract<7:0>(v8635))
  t671 = (0x1b * extract<7:0>(v8635))
  t672 = (0x1c * extract<7:0>(v8635))
  t673 = (0x1d * extract<7:0>(v8635))
  t674 = (0x1e * extract<7:0>(v8635))
  t675 = (0x1f * extract<7:0>(v8635))
  t676 = (0x20 * extract<7:0>(v8635))
  t677 = (0x21 * extract<7:0>(v8635))
  t678 = (0x22 * extract<7:0>(v8635))
  t679 = (0x23 * extract<7:0>(v8635))
  t680 = (0x24 * extract<7:0>(v8635))
  t681 = (0x25 * extract<7:0>(v8635))
  t682 = (0x26 * extract<7:0>(v8635))
  t683 = (0x27 * extract<7:0>(v8635))
  t684 = (0x28 * extract<7:0>(v8635))
  t685 = (0x29 * extract<7:0>(v8635))
  t686 = (0x2a * extract<7:0>(v8635))
  t687 = (0x2b * extract<7:0>(v8635))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142acde42: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1419562b0: mov rbp, rsp
    rbp = v2770;

    // 0x1419562ba: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1419562ca: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1419562dc: mov rax, rcx
    rax = v2805;

    // 0x1419562df: mov rdi, rcx
    rdi = v2805;

    // 0x1419562f4: mov rdx, rax
    rdx = v2859;

    // 0x1419562fe: mov rdx, rdi
    rdx = v2822;

    // 0x14195634c: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14195635c: mov rdi, rcx
    rdi = v2990;

    // 0x141956362: imul rdi, r8
    rdi = v2994;

    // 0x141956366: mov r13, r8
    r13 = v2975;

    // 0x141956378: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141956384: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141956390: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x14195639f: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1419563a7: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1419563af: mov r9, qword ptr [r12 + 0xe8]
    r9 = v2051;

    // 0x1419563be: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1419563ca: mov r9d, dword ptr [r12 + 0xf8]
    r9 = t1;

    // 0x1419563d9: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x1419563e5: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x1419563f4: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x141956400: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x14195640c: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x14195642c: mov rsi, rcx
    rsi = v2990;

    // 0x141956432: mov r8, rsi
    r8 = v3189;

    // 0x141956445: imul r9, r13
    r9 = v3209;

    // 0x14195647f: mov rbx, r8
    rbx = v3280;

    // 0x14195648f: mov r8, rax
    r8 = v3064;

    // 0x1419564bf: imul rdi, rbx
    rdi = v3313;

    // 0x1419564e4: imul r8, r13
    r8 = v3374;

    // 0x14195650e: imul r9, rbx
    r9 = v3413;

    // 0x14195653a: mov rdi, rcx
    rdi = v3473;

    // 0x14195655a: mov r9, r10
    r9 = v3066;

    // 0x141956563: imul r8, r13
    r8 = v3493;

    // 0x141956567: mov r10, r13
    r10 = v3006;

    // 0x141956583: imul rdi, rbx
    rdi = v3552;

    // 0x14195659b: mov r8, rcx
    r8 = v3473;

    // 0x1419565de: imul r9, rdx
    r9 = v3620;

    // 0x141956603: mov rdi, rcx
    rdi = v3473;

    // 0x141956616: imul r8, rdx
    r8 = v3736;

    // 0x14195664b: imul rsi, rdx
    rsi = v3796;

    // 0x141956683: imul rdi, r10
    rdi = v3852;

    // 0x1419566a7: imul rdx, r13
    rdx = v3902;

    // 0x1419566d1: imul rsi, rbx
    rsi = v3941;

    // 0x1419566dc: mov r11, qword ptr [rbp - 0x70]
    r11 = v3081;

    // 0x1419566e0: mov rsi, r11
    rsi = v3988;

    // 0x1419566f1: mov rax, rsi
    rax = v3992;

    // 0x1419566f7: mov rdi, rax
    rdi = v4003;

    // 0x14195673d: mov r9, rsi
    r9 = v4075;

    // 0x141956744: add rax, rdi
    rax = v4008;

    // 0x141956756: add rcx, rax
    rcx = v4120;

    // 0x141956759: add rdi, rdi
    rdi = v4113;

    // 0x14195675c: mov rsi, rcx
    rsi = v4122;

    // 0x14195675f: sub rcx, rdi
    rcx = v4122;

    // 0x141956762: mov rdi, rax
    rdi = v4095;

    // 0x141956787: mov r8, rsi
    r8 = v4173;

    // 0x1419567b8: mov rax, qword ptr [rbp - 0x88]
    rax = v3066;

    // 0x1419567db: imul rax, r10
    rax = v4333;

    // 0x1419567ed: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3108;

    // 0x1419567f1: mov rax, rsi
    rax = v4352;

    // 0x1419567f4: and rax, rcx
    rax = t2;

    // 0x1419567fd: mov rdi, rax
    rdi = v4370;

    // 0x141956800: mov rcx, rdx
    rcx = v4371;

    // 0x141956803: mov rax, rsi
    rax = v4352;

    // 0x141956806: shr rax, 0x22
    rax = t3;

    // 0x14195680d: mov r8, rax
    r8 = v4388;

    // 0x141956810: mov r10, rdx
    r10 = v4389;

    // 0x141956813: mov rdx, r11
    rdx = v3988;

    // 0x14195681a: mov rax, rsi
    rax = v4352;

    // 0x141956820: mov r9, rax
    r9 = v4408;

    // 0x141956823: mov rsi, rdx
    rsi = v4409;

    // 0x14195682c: mov r13, qword ptr [rbp - 8]
    r13 = v3147;

    // 0x141956830: mov r11d, r13d
    r11 = t4;

    // 0x141956833: and r11d, r14d
    r11 = t5;

    // 0x141956836: add r9, r8
    r9 = v4393;

    // 0x141956845: add r9, rdi
    r9 = v4375;

    // 0x141956853: lea r8d, [r9 + r13]
    r8 = t6;

    // 0x141956857: mov edi, r8d
    rdi = t6;

    // 0x14195685a: sub r8d, eax
    r8 = t6;

    // 0x14195685d: mov rax, r13
    rax = v4419;

    // 0x141956860: shr rax, 0x19
    rax = t7;

    // 0x141956864: mov rcx, r9
    rcx = v4462;

    // 0x14195686d: and edi, r14d
    rdi = t8;

    // 0x141956870: and r8d, r14d
    r8 = t9;

    // 0x141956873: shr r13, 0x1a
    r13 = t10;

    // 0x141956877: mov rdx, r9
    rdx = v4462;

    // 0x14195687e: lea eax, [rdx + r13]
    rax = t11;

    // 0x141956882: and r13d, r14d
    r13 = t12;

    // 0x1419568a9: add eax, ebx
    rax = t11;

    // 0x1419568ab: mov r15d, eax
    r15 = t11;

    // 0x1419568ae: and r15d, r14d
    r15 = t13;

    // 0x1419568b1: sub eax, ecx
    rax = t11;

    // 0x1419568b3: sub eax, r10d
    rax = t11;

    // 0x1419568b6: and r14d, eax
    r14 = t14;

    // 0x1419568b9: shl rax, 0x1a
    rax = t15;

    // 0x1419568bd: or r8, rax
    r8 = t16;

    // 0x1419568c3: mov r11, r9
    r11 = v4462;

    // 0x1419568cd: mov rax, qword ptr [rbp - 8]
    rax = v3147;

    // 0x1419568d1: mov rsi, rax
    rsi = v4700;

    // 0x1419568d4: shr rax, 0x33
    rax = t17;

    // 0x1419568df: mov r9, rax
    r9 = v4718;

    // 0x1419568e2: shr rsi, 0x34
    rsi = t18;

    // 0x1419568eb: seta dil
    rdi = t19;

    // 0x1419568fe: or eax, edi
    rax = t20;

    // 0x141956921: add r11d, esi
    r11 = t21;

    // 0x141956924: add r11d, eax
    r11 = t22;

    // 0x141956927: sub r11d, edi
    r11 = t22;

    // 0x141956934: and rax, r8
    rax = t23;

    // 0x141956937: shl r11, 0x34
    r11 = t24;

    // 0x14195693b: or rax, r11
    rax = t25;

    // 0x14195693e: mov rcx, rax
    rcx = v4903;

    // 0x14195694f: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2807;

    // 0x14195695d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4335;

    // 0x141956964: add r12, rcx
    r12 = t26;

    // 0x141956967: mov r13, qword ptr [rbp - 0x18]
    r13 = v3645;

    // 0x14195696b: imul r12, r13
    r12 = v4952;

    // 0x141956972: sub rax, r12
    rax = t27;

    // 0x14195697f: add rcx, rax
    rcx = t28;

    // 0x141956986: add rdx, r12
    rdx = t29;

    // 0x141956993: add rax, rdx
    rax = t30;

    // 0x141956996: imul rcx, qword ptr [rbp - 0x10]
    rcx = v4984;

    // 0x14195699b: add rax, rcx
    rax = t31;

    // 0x1419569a8: mov r12, qword ptr [rbp - 0x30]
    r12 = v2977;

    // 0x1419569ac: mov rsi, r12
    rsi = v5032;

    // 0x1419569af: xor rsi, rdx
    rsi = t32;

    // 0x1419569b2: imul rsi, rdx
    rsi = t33;

    // 0x1419569b6: mov rcx, rsi
    rcx = v5043;

    // 0x1419569b9: shr rcx, 0x3c
    rcx = t34;

    // 0x1419569bd: mov rdi, rsi
    rdi = v5043;

    // 0x1419569c0: shr rdi, 0x20
    rdi = t35;

    // 0x1419569c4: shr rdi, cl
    rdi = t36;

    // 0x1419569c7: xor rdi, rsi
    rdi = t37;

    // 0x1419569ca: mov r10, rdi
    r10 = v5072;

    // 0x1419569d7: mov r8, r12
    r8 = v5032;

    // 0x1419569da: xor r8, rsi
    r8 = t38;

    // 0x1419569dd: imul r8, rsi
    r8 = t39;

    // 0x1419569e1: mov rcx, r8
    rcx = v5092;

    // 0x1419569e4: shr rcx, 0x3c
    rcx = t40;

    // 0x1419569e8: mov rdi, r8
    rdi = v5092;

    // 0x1419569eb: shr rdi, 0x20
    rdi = t41;

    // 0x1419569ef: shr rdi, cl
    rdi = t42;

    // 0x1419569f2: imul r10, rdx
    r10 = t43;

    // 0x1419569f6: xor rdi, r8
    rdi = t44;

    // 0x1419569f9: imul rdi, rsi
    rdi = t45;

    // 0x141956a07: mov rsi, r12
    rsi = v5032;

    // 0x141956a0a: xor rsi, rdx
    rsi = t46;

    // 0x141956a0d: imul rsi, rdx
    rsi = t47;

    // 0x141956a11: mov rcx, rsi
    rcx = v5147;

    // 0x141956a14: shr rcx, 0x3c
    rcx = t48;

    // 0x141956a18: mov r9, rsi
    r9 = v5147;

    // 0x141956a1b: shr r9, 0x20
    r9 = t49;

    // 0x141956a1f: shr r9, cl
    r9 = t50;

    // 0x141956a22: xor r9, rsi
    r9 = t51;

    // 0x141956a25: imul r9, rdx
    r9 = t52;

    // 0x141956a29: xor r9, rdi
    r9 = t53;

    // 0x141956a36: xor r8, r9
    r8 = t54;

    // 0x141956a43: mov rsi, r12
    rsi = v5032;

    // 0x141956a46: xor rsi, rdx
    rsi = t55;

    // 0x141956a49: imul rsi, rdx
    rsi = t56;

    // 0x141956a4d: mov rcx, rsi
    rcx = v5214;

    // 0x141956a50: shr rcx, 0x3c
    rcx = t57;

    // 0x141956a54: mov r9, rsi
    r9 = v5214;

    // 0x141956a57: shr r9, 0x20
    r9 = t58;

    // 0x141956a5b: shr r9, cl
    r9 = t59;

    // 0x141956a5e: xor r9, rsi
    r9 = t60;

    // 0x141956a61: imul r9, rdx
    r9 = t61;

    // 0x141956a65: xor r9, rdi
    r9 = t62;

    // 0x141956a72: xor rcx, r9
    rcx = t63;

    // 0x141956a75: xor r10, rdi
    r10 = t64;

    // 0x141956a86: add rsi, r10
    rsi = t65;

    // 0x141956a8b: or rcx, r8
    rcx = t66;

    // 0x141956a8e: sete dl
    rdx = t67;

    // 0x141956a9b: mov r9, r12
    r9 = v5032;

    // 0x141956a9e: xor r9, r8
    r9 = t68;

    // 0x141956aa1: imul r9, r8
    r9 = t69;

    // 0x141956aa5: mov rcx, r9
    rcx = v5325;

    // 0x141956aa8: shr rcx, 0x3c
    rcx = t70;

    // 0x141956aac: mov r10, r9
    r10 = v5325;

    // 0x141956aaf: shr r10, 0x20
    r10 = t71;

    // 0x141956ab3: shr r10, cl
    r10 = t72;

    // 0x141956ab6: xor r10, r9
    r10 = t73;

    // 0x141956ab9: imul r10, r8
    r10 = t74;

    // 0x141956abd: xor r10, rdi
    r10 = t75;

    // 0x141956ad2: sete cl
    rcx = t76;

    // 0x141956ad5: and ecx, edx
    rcx = t77;

    // 0x141956ad7: mov rbx, rcx
    rbx = v5387;

    // 0x141956ae8: mov r15, qword ptr [rbp - 0x70]
    r15 = v3081;

    // 0x141956aec: mov r8, r15
    r8 = v5409;

    // 0x141956aef: xor r8, rdx
    r8 = v5407;

    // 0x141956af6: mov rcx, r8
    rcx = v5420;

    // 0x141956afd: mov rdi, r8
    rdi = v5420;

    // 0x141956b14: mov r10, r15
    r10 = v5409;

    // 0x141956b17: xor r10, r9
    r10 = v5456;

    // 0x141956b1e: mov rcx, r10
    rcx = v5467;

    // 0x141956b25: mov r8, r10
    r8 = v5467;

    // 0x141956b47: mov r9, r15
    r9 = v5409;

    // 0x141956b4a: xor r9, rdx
    r9 = v5518;

    // 0x141956b51: mov rcx, r9
    rcx = v5529;

    // 0x141956b58: mov r10, r9
    r10 = v5529;

    // 0x141956b86: imul rsi, rbx
    rsi = t78;

    // 0x141956b8d: mov r12, r14
    r12 = v4925;

    // 0x141956b90: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3532;

    // 0x141956ba5: sub r9, rsi
    r9 = t79;

    // 0x141956ba8: imul r9, r8
    r9 = v5624;

    // 0x141956bbc: mov r10, r15
    r10 = v5409;

    // 0x141956bbf: xor r10, r8
    r10 = v5645;

    // 0x141956bc6: mov rcx, r10
    rcx = v5656;

    // 0x141956bcd: mov r11, r10
    r11 = v5656;

    // 0x141956bde: mov r8, rbx
    r8 = v5602;

    // 0x141956bf9: mov r11, rdx
    r11 = v5729;

    // 0x141956c0a: mov r10, r15
    r10 = v5409;

    // 0x141956c0d: xor r10, r8
    r10 = v5735;

    // 0x141956c14: mov rcx, r10
    rcx = v5746;

    // 0x141956c1b: mov rbx, r10
    rbx = v5746;

    // 0x141956c3a: add r9, rsi
    r9 = t80;

    // 0x141956c3d: mov rcx, rbx
    rcx = v5804;

    // 0x141956c40: sub rcx, r9
    rcx = t81;

    // 0x141956c4d: add r8, rcx
    r8 = t82;

    // 0x141956c54: add r8, r9
    r8 = v5822;

    // 0x141956c61: mov r14, qword ptr [rbp - 0x48]
    r14 = v3134;

    // 0x141956c65: mov rsi, r14
    rsi = v5864;

    // 0x141956c68: xor rsi, rdx
    rsi = t83;

    // 0x141956c6b: imul rsi, rdx
    rsi = t84;

    // 0x141956c6f: mov rcx, rsi
    rcx = v5875;

    // 0x141956c72: shr rcx, 0x3c
    rcx = t85;

    // 0x141956c76: mov rdi, rsi
    rdi = v5875;

    // 0x141956c79: shr rdi, 0x20
    rdi = t86;

    // 0x141956c7d: shr rdi, cl
    rdi = t87;

    // 0x141956c80: xor rdi, rsi
    rdi = t88;

    // 0x141956c8d: mov r10, r14
    r10 = v5864;

    // 0x141956c90: mov r11, r14
    r11 = v5864;

    // 0x141956c93: xor r10, r9
    r10 = t89;

    // 0x141956c96: imul r10, r9
    r10 = t90;

    // 0x141956c9a: mov rcx, r10
    rcx = v5924;

    // 0x141956c9d: shr rcx, 0x3c
    rcx = t91;

    // 0x141956ca1: mov rsi, r10
    rsi = v5924;

    // 0x141956ca4: shr rsi, 0x20
    rsi = t92;

    // 0x141956ca8: shr rsi, cl
    rsi = t93;

    // 0x141956cab: imul rdi, rdx
    rdi = t94;

    // 0x141956caf: xor rsi, r10
    rsi = t95;

    // 0x141956cb2: imul rsi, r9
    rsi = t96;

    // 0x141956cb6: xor rsi, rdi
    rsi = t97;

    // 0x141956cc3: mov r9, r14
    r9 = v5864;

    // 0x141956cc6: xor r9, rdx
    r9 = t98;

    // 0x141956cc9: imul r9, rdx
    r9 = t99;

    // 0x141956ccd: mov rcx, r9
    rcx = v5986;

    // 0x141956cd0: shr rcx, 0x3c
    rcx = t100;

    // 0x141956cd4: mov r10, r9
    r10 = v5986;

    // 0x141956cd7: shr r10, 0x20
    r10 = t101;

    // 0x141956cdb: shr r10, cl
    r10 = t102;

    // 0x141956ce8: xor rcx, rsi
    rcx = t103;

    // 0x141956ceb: xor r10, r9
    r10 = t104;

    // 0x141956cee: imul r10, rdx
    r10 = t105;

    // 0x141956cf2: xor r10, rdi
    r10 = t106;

    // 0x141956cff: xor rdx, r10
    rdx = t107;

    // 0x141956d12: sub r14, r8
    r14 = t108;

    // 0x141956d1c: imul r14, rsi
    r14 = v6062;

    // 0x141956d20: or rdx, rcx
    rdx = t109;

    // 0x141956d23: sete dl
    rdx = t110;

    // 0x141956d30: mov rsi, r11
    rsi = v5915;

    // 0x141956d33: mov r10, r11
    r10 = v5915;

    // 0x141956d36: xor r10, r9
    r10 = t111;

    // 0x141956d39: imul r10, r9
    r10 = t112;

    // 0x141956d3d: mov rcx, r10
    rcx = v6109;

    // 0x141956d40: shr rcx, 0x3c
    rcx = t113;

    // 0x141956d44: mov r11, r10
    r11 = v6109;

    // 0x141956d47: shr r11, 0x20
    r11 = t114;

    // 0x141956d4b: shr r11, cl
    r11 = t115;

    // 0x141956d58: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3969;

    // 0x141956d60: and dl, r13b
    rdx = t116;

    // 0x141956d63: xor r11, r10
    r11 = t117;

    // 0x141956d66: imul r11, r9
    r11 = t118;

    // 0x141956d6a: xor r11, rdi
    r11 = t119;

    // 0x141956d7f: sete cl
    rcx = t120;

    // 0x141956d82: movzx eax, dl
    rax = t121;

    // 0x141956d85: and ecx, eax
    rcx = t122;

    // 0x141956d87: mov r10, rcx
    r10 = v6197;

    // 0x141956d98: mov rdx, rsi
    rdx = v6098;

    // 0x141956d9b: xor rdx, rax
    rdx = t123;

    // 0x141956d9e: imul rdx, rax
    rdx = t124;

    // 0x141956da2: mov rcx, rdx
    rcx = v6228;

    // 0x141956da5: shr rcx, 0x3c
    rcx = t125;

    // 0x141956da9: mov r9, rdx
    r9 = v6228;

    // 0x141956dac: shr r9, 0x20
    r9 = t126;

    // 0x141956db0: shr r9, cl
    r9 = t127;

    // 0x141956db3: xor r9, rdx
    r9 = t128;

    // 0x141956db6: imul r9, rax
    r9 = t129;

    // 0x141956dba: xor r9, rdi
    r9 = t130;

    // 0x141956dc4: mov rax, r9
    rax = v6268;

    // 0x141956dc7: sub rax, r8
    rax = t131;

    // 0x141956dca: sub rax, r14
    rax = t132;

    // 0x141956dd7: add r9, rax
    r9 = t133;

    // 0x141956de4: mov rsi, r15
    rsi = v5409;

    // 0x141956de7: mov rdi, r15
    rdi = v5409;

    // 0x141956dea: xor rdi, rdx
    rdi = v6314;

    // 0x141956df1: mov rcx, rdi
    rcx = v6327;

    // 0x141956df8: mov rax, rdi
    rax = v6327;

    // 0x141956e0f: mov r11, r15
    r11 = v5409;

    // 0x141956e12: xor r11, rdi
    r11 = v6363;

    // 0x141956e19: mov rcx, r11
    rcx = v6374;

    // 0x141956e20: mov rbx, r11
    rbx = v6374;

    // 0x141956e42: mov rdi, r15
    rdi = v5409;

    // 0x141956e45: xor rdi, rdx
    rdi = v6425;

    // 0x141956e4c: mov rcx, rdi
    rcx = v6436;

    // 0x141956e53: mov r11, rdi
    r11 = v6436;

    // 0x141956e81: imul r9, r10
    r9 = t134;

    // 0x141956e88: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3282;

    // 0x141956e8f: lea r15, [r14 + r9]
    r15 = t135;

    // 0x141956e93: add r15, r8
    r15 = t136;

    // 0x141956ea0: sub r13, r15
    r13 = t137;

    // 0x141956eaa: imul r13, rdx
    r13 = v6528;

    // 0x141956ec1: mov rdi, rsi
    rdi = v6316;

    // 0x141956ec4: xor rdi, rdx
    rdi = v6569;

    // 0x141956ecb: mov rcx, rdi
    rcx = v6580;

    // 0x141956ed2: mov r11, rdi
    r11 = v6580;

    // 0x141956f00: mov r11, rcx
    r11 = v6643;

    // 0x141956f0d: xor rsi, rax
    rsi = v6652;

    // 0x141956f14: mov rcx, rsi
    rcx = v6661;

    // 0x141956f1b: mov rdi, rsi
    rdi = v6661;

    // 0x141956f22: shr rdi, cl
    rdi = v6676;

    // 0x141956f2f: sub rdi, r8
    rdi = t138;

    // 0x141956f32: sub rdi, r14
    rdi = t139;

    // 0x141956f35: sub rdi, r9
    rdi = t140;

    // 0x141956f38: sub rdi, r13
    rdi = t141;

    // 0x141956f45: add rax, rdi
    rax = t142;

    // 0x141956f48: add r15, qword ptr [rbp - 0xa0]
    r15 = t143;

    // 0x141956f4f: add r15, r13
    r15 = t144;

    // 0x141956f5c: add rcx, r15
    rcx = t145;

    // 0x141956f63: mov r9, r11
    r9 = v6650;

    // 0x141956f6d: add rcx, rax
    rcx = v6768;

    // 0x141956f7d: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3250;

    // 0x141956f84: mov rsi, r11
    rsi = v6829;

    // 0x141956f8a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2977;

    // 0x141956f8e: sub rdi, rsi
    rdi = v6840;

    // 0x141956f91: mov rax, rdi
    rax = v6842;

    // 0x141956f94: imul rax, qword ptr [rbp - 0x40]
    rax = t146;

    // 0x141956f99: add rsi, rax
    rsi = v6852;

    // 0x141956f9c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5775;

    // 0x141956fa0: or rcx, qword ptr [rbp - 8]
    rcx = v5604;

    // 0x141956fa4: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2805;

    // 0x141956fa8: sub rdx, rsi
    rdx = t147;

    // 0x141956fab: imul rdx, rcx
    rdx = v6875;

    // 0x141956faf: mov r10, rcx
    r10 = v6866;

    // 0x141956fb9: add rax, rdx
    rax = t148;

    // 0x141956fbc: sub rdi, rax
    rdi = t149;

    // 0x141956fcf: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3051;

    // 0x141956fd6: sub r8, rsi
    r8 = t150;

    // 0x141956fdf: mov r15, qword ptr [rbp - 0x90]
    r15 = v3451;

    // 0x141956fe9: sub r15, rsi
    r15 = t151;

    // 0x141956fec: lea rcx, [rsi + rdx]
    rcx = t152;

    // 0x141956ff0: sub r8, rdx
    r8 = t153;

    // 0x141956ff3: sub r15, rdx
    r15 = t154;

    // 0x141956ff6: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6070;

    // 0x141956ffa: imul r8, rsi
    r8 = v6971;

    // 0x141956ffe: add rcx, r8
    rcx = t155;

    // 0x141957001: mov rdx, rdi
    rdx = v6908;

    // 0x141957004: sub rdx, r8
    rdx = t156;

    // 0x141957007: sub r15, r8
    r15 = t157;

    // 0x14195700a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6197;

    // 0x14195700e: imul rdx, rdi
    rdx = t158;

    // 0x141957012: add rcx, rdx
    rcx = t159;

    // 0x141957015: sub r15, rdx
    r15 = t160;

    // 0x141957018: or r9, qword ptr [rbp - 0x28]
    r9 = v6536;

    // 0x14195701c: imul r15, r9
    r15 = v7033;

    // 0x141957020: add r15, rcx
    r15 = t161;

    // 0x141957023: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3649;

    // 0x141957027: sub rax, rdx
    rax = v6918;

    // 0x141957037: imul rcx, r10
    rcx = v7072;

    // 0x14195703b: add rcx, rdx
    rcx = v7080;

    // 0x14195703e: or rdi, rsi
    rdi = t162;

    // 0x141957045: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3025;

    // 0x14195704c: sub rdx, rcx
    rdx = t163;

    // 0x14195704f: imul rdx, rdi
    rdx = t164;

    // 0x141957053: mov rax, qword ptr [rbp - 0x48]
    rax = v3134;

    // 0x141957057: sub rax, rcx
    rax = t165;

    // 0x14195705a: add rcx, rdx
    rcx = t166;

    // 0x14195705d: sub rax, rdx
    rax = t167;

    // 0x141957064: imul rax, r9
    rax = v7142;

    // 0x141957068: add rax, rcx
    rax = t168;

    // 0x141957072: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3038;

    // 0x141957079: or eax, r10d
    rax = t169;

    // 0x14195707c: lea r12d, [r11 + r10]
    r12 = t170;

    // 0x141957080: mov edx, r12d
    rdx = t170;

    // 0x141957083: sub r12d, eax
    r12 = t171;

    // 0x141957086: mov r14, qword ptr [rbp - 0x98]
    r14 = v3121;

    // 0x14195708d: sub r14, r10
    r14 = t172;

    // 0x141957090: imul r14, r9
    r14 = v7212;

    // 0x141957094: add r14, r10
    r14 = t173;

    // 0x141957097: mov esi, r10d
    rsi = t174;

    // 0x14195709f: and esi, eax
    rsi = t175;

    // 0x1419570a1: and edx, eax
    rdx = t176;

    // 0x1419570a3: and r12d, eax
    r12 = t177;

    // 0x1419570ac: mov rax, r11
    rax = v6829;

    // 0x1419570b3: mov r13, r10
    r13 = v7186;

    // 0x1419570b6: shr r13, 0x17
    r13 = t178;

    // 0x1419570ba: mov ebx, r13d
    rbx = t179;

    // 0x1419570bd: and ebx, r9d
    rbx = t180;

    // 0x1419570c0: lea edi, [rax + r13]
    rdi = t181;

    // 0x1419570c4: or r13d, eax
    r13 = t182;

    // 0x1419570cc: seta r8b
    r8 = t183;

    // 0x1419570d5: seta sil
    rsi = t184;

    // 0x1419570d9: add edi, r8d
    rdi = t185;

    // 0x1419570dc: mov edx, edi
    rdx = t185;

    // 0x1419570de: and edx, r9d
    rdx = t186;

    // 0x1419570e1: sub edi, r13d
    rdi = t187;

    // 0x1419570e4: sub edi, esi
    rdi = t188;

    // 0x1419570e6: and r9d, edi
    r9 = t189;

    // 0x1419570e9: shl rdi, 0x17
    rdi = t190;

    // 0x1419570ed: or r12, rdi
    r12 = t191;

    // 0x1419570f0: shr r10, 0x2e
    r10 = t192;

    // 0x1419570fb: or edi, r10d
    rdi = t193;

    // 0x141957102: seta cl
    rcx = t194;

    // 0x141957105: add eax, r8d
    rax = t195;

    // 0x14195710f: sete bl
    rbx = t196;

    // 0x141957112: and ebx, r8d
    rbx = t197;

    // 0x141957115: or ebx, ecx
    rbx = t198;

    // 0x14195711c: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2673;

    // 0x141957120: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6793;

    // 0x14195712b: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7165;

    // 0x141957133: seta al
    rax = t199;

    // 0x141957136: add r13d, esi
    r13 = t200;

    // 0x141957139: neg r13d
    r13 = t201;

    // 0x141957145: sete cl
    rcx = t202;

    // 0x141957148: and ecx, esi
    rcx = t203;

    // 0x14195714a: or ecx, eax
    rcx = t204;

    // 0x14195714c: add ecx, edi
    rcx = t205;

    // 0x14195714e: add r11d, r10d
    r11 = t206;

    // 0x141957151: add r11d, ebx
    r11 = t207;

    // 0x141957154: sub r11d, ecx
    r11 = t208;

    // 0x141957161: and r12, rax
    r12 = t209;

    // 0x141957164: shl r11, 0x2e
    r11 = t210;

    // 0x141957168: or r12, r11
    r12 = t211;

    // 0x14195716b: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3121;

    // 0x141957172: mov rax, rsi
    rax = v7643;

    // 0x141957175: sub rax, r12
    rax = t212;

    // 0x141957178: mov r10, qword ptr [rbp - 0xa8]
    r10 = v6866;

    // 0x14195717f: imul rax, r10
    rax = v7647;

    // 0x141957183: add rax, r12
    rax = t213;

    // 0x141957186: mov r9, qword ptr [rbp - 0x90]
    r9 = v3451;

    // 0x14195718d: mov rdx, r9
    rdx = v7669;

    // 0x141957190: or rdx, rsi
    rdx = v7643;

    // 0x141957193: lea rcx, [r9 + rsi]
    rcx = v7643;

    // 0x141957197: mov r12, rsi
    r12 = v7643;

    // 0x14195719a: mov rsi, rcx
    rsi = v7680;

    // 0x1419571a0: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3068;

    // 0x1419571a7: sub r15, rax
    r15 = t214;

    // 0x1419571aa: mov r13, qword ptr [rbp - 0x30]
    r13 = v7092;

    // 0x1419571ae: imul r15, r13
    r15 = t215;

    // 0x1419571bc: mov rdi, r9
    rdi = v7669;

    // 0x1419571c2: and rsi, rdx
    rsi = t216;

    // 0x1419571c5: shr r12, 0x2a
    r12 = t217;

    // 0x1419571c9: mov r8, r9
    r8 = v7669;

    // 0x1419571d3: or ebx, r12d
    rbx = t218;

    // 0x1419571d9: adc r8d, r12d
    r8 = t219;

    // 0x1419571e2: sbb r8d, ebx
    r8 = t220;

    // 0x1419571e5: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x1419571ee: shl r8, 0x2a
    r8 = t221;

    // 0x1419571f2: sub rcx, rax
    rcx = t222;

    // 0x1419571f5: add rcx, r8
    rcx = t223;

    // 0x1419571f8: add rax, r15
    rax = t224;

    // 0x1419571fb: sub rcx, r15
    rcx = t225;

    // 0x1419571fe: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7041;

    // 0x141957202: imul rcx, rdi
    rcx = v7839;

    // 0x141957206: add rcx, rax
    rcx = t226;

    // 0x141957211: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3081;

    // 0x141957215: mov rax, qword ptr [rbp - 0xd0]
    rax = v4273;

    // 0x14195721c: sub rax, rdx
    rax = v7874;

    // 0x14195721f: imul rax, r10
    rax = v7876;

    // 0x141957223: add rdx, rax
    rdx = v7884;

    // 0x141957226: mov rsi, rax
    rsi = v7884;

    // 0x141957233: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4903;

    // 0x141957237: imul rax, rcx
    rax = t227;

    // 0x14195723b: sub rcx, rdx
    rcx = t228;

    // 0x14195723e: mov r11, qword ptr [rbp - 0x20]
    r11 = v6070;

    // 0x141957242: imul rcx, r11
    rcx = v7906;

    // 0x141957246: sub rax, rdx
    rax = t229;

    // 0x141957249: add rdx, rcx
    rdx = t230;

    // 0x14195724c: sub rax, rcx
    rax = t231;

    // 0x14195724f: add rcx, rsi
    rcx = t232;

    // 0x141957252: mov r8, qword ptr [rbp - 0x18]
    r8 = v6197;

    // 0x141957256: imul rax, r8
    rax = t233;

    // 0x14195725a: add rdx, rax
    rdx = t234;

    // 0x14195725d: add rcx, rax
    rcx = t235;

    // 0x141957260: neg rcx
    rcx = t236;

    // 0x141957263: imul rcx, rdi
    rcx = v7974;

    // 0x141957267: add rcx, rdx
    rcx = t237;

    // 0x141957272: mov rax, qword ptr [rbp - 0xf8]
    rax = v3095;

    // 0x141957279: sub rax, r9
    rax = v8005;

    // 0x14195727c: imul rax, r10
    rax = v8007;

    // 0x141957280: add rax, r9
    rax = v8015;

    // 0x141957283: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3160;

    // 0x14195728a: sub rcx, rax
    rcx = t238;

    // 0x14195728d: imul rcx, r13
    rcx = t239;

    // 0x141957291: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3649;

    // 0x141957295: sub rdx, rax
    rdx = t240;

    // 0x141957298: add rax, rcx
    rax = t241;

    // 0x14195729b: sub rdx, rcx
    rdx = t242;

    // 0x14195729e: imul rdx, rdi
    rdx = v8059;

    // 0x1419572a2: add rdx, rax
    rdx = t243;

    // 0x1419572ad: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5270;

    // 0x1419572b1: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5804;

    // 0x1419572b5: sub rcx, rdx
    rcx = t244;

    // 0x1419572c2: add rax, rcx
    rax = t245;

    // 0x1419572c5: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5775;

    // 0x1419572cd: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6268;

    // 0x1419572d4: sub rcx, rdx
    rcx = t246;

    // 0x1419572d7: sub rcx, rax
    rcx = v8120;

    // 0x1419572da: mov rsi, rcx
    rsi = v8128;

    // 0x1419572e7: add rcx, rsi
    rcx = t247;

    // 0x1419572ea: add rdx, qword ptr [rbp - 0xa0]
    rdx = t248;

    // 0x1419572f1: add rdx, rax
    rdx = v8148;

    // 0x1419572fe: add rax, rdx
    rax = t249;

    // 0x141957301: imul rcx, r8
    rcx = t250;

    // 0x141957305: mov r9, r8
    r9 = v7952;

    // 0x141957308: add rax, rcx
    rax = t251;

    // 0x14195731d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5387;

    // 0x141957321: imul rax, rcx
    rax = t252;

    // 0x14195732f: imul rdx, rcx
    rdx = t253;

    // 0x14195733d: add rcx, rdx
    rcx = t254;

    // 0x141957340: imul rcx, qword ptr [rbp - 8]
    rcx = v8215;

    // 0x141957345: sub rdx, rcx
    rdx = t255;

    // 0x141957352: add rsi, rdx
    rsi = t256;

    // 0x141957359: sub rdx, rsi
    rdx = v8227;

    // 0x141957366: add rdi, rdx
    rdi = t257;

    // 0x141957369: imul rdi, r11
    rdi = v8259;

    // 0x14195736d: sub rdx, rdi
    rdx = t258;

    // 0x14195737a: add r8, rdx
    r8 = t259;

    // 0x14195737d: imul r8, r9
    r8 = t260;

    // 0x141957381: sub rdx, r8
    rdx = t261;

    // 0x14195738e: add r9, rdx
    r9 = t262;

    // 0x141957391: imul r9, qword ptr [rbp - 0x28]
    r9 = v8303;

    // 0x141957396: sub rdx, r9
    rdx = t263;

    // 0x1419573a3: add r10, rdx
    r10 = t264;

    // 0x1419573ae: add rax, qword ptr [rbp - 0x88]
    rax = t265;

    // 0x1419573b5: add rax, rcx
    rax = t266;

    // 0x1419573b8: add rax, rsi
    rax = v8345;

    // 0x1419573bb: add rax, rdi
    rax = t267;

    // 0x1419573be: add rax, r8
    rax = t268;

    // 0x1419573c1: add rax, r9
    rax = t269;

    // 0x1419573c4: add rax, r10
    rax = v8377;

    // 0x1419573d1: add rcx, rax
    rcx = t270;

    // 0x1419573d4: add rcx, qword ptr [rbp - 0x10]
    rcx = t271;

    // 0x1419573df: pop rbp
    rbp = v2057;

    // 0x140424899: mov rsp, r12
    rsp = v7795;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7052;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7519;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7224;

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
    r9 = v7853;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7986;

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
    rdx = v8071;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8443;

    // 0x14014ff7b: mov rax, rcx
    rax = v8437;

    // 0x14014ff88: mov r10, rsi
    r10 = v8571;

    // 0x14014ff8b: imul r10, r8
    r10 = t272;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8579;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t273;

    // 0x14014ff96: mov rcx, r10
    rcx = v8579;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t274;

    // 0x14014ff9d: shr rbx, cl
    rbx = t275;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8493;

    // 0x14014ffa3: xor rbx, r10
    rbx = t276;

    // 0x14014ffa6: imul rbx, r8
    rbx = t277;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t278;

    // 0x14014ffad: shl rax, 0x30
    rax = t279;

    // 0x14014ffb1: or rax, r9
    rax = t280;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t281;

    // 0x14014ffc9: neg rcx
    rcx = t282;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t283;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t284;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t285;

    // 0x14014fff8: imul rdx, rbx
    rdx = t286;

    // 0x140150003: sub r9, rdx
    r9 = t287;

    // 0x140150006: mov rdx, rax
    rdx = v8635;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t288;
    *(uint8_t*)0x7fff001fee4e = t289;
    *(uint8_t*)0x7fff001fee4d = t290;
    *(uint8_t*)0x7fff001fee4c = t291;
    *(uint8_t*)0x7fff001fee4b = t292;
    *(uint8_t*)0x7fff001fee4a = t293;
    *(uint8_t*)0x7fff001fee49 = t294;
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
    *(uint8_t*)0x7fff001fee77 = t295;
    *(uint8_t*)0x7fff001fee76 = t296;
    *(uint8_t*)0x7fff001fee75 = t297;
    *(uint8_t*)0x7fff001fee74 = t298;
    *(uint8_t*)0x7fff001fee73 = t299;
    *(uint8_t*)0x7fff001fee72 = t300;
    *(uint8_t*)0x7fff001fee71 = t301;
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
    *(uint8_t*)0x7fff001fee97 = t302;
    *(uint8_t*)0x7fff001fee96 = t303;
    *(uint8_t*)0x7fff001fee95 = t304;
    *(uint8_t*)0x7fff001fee94 = t305;
    *(uint8_t*)0x7fff001fee93 = t306;
    *(uint8_t*)0x7fff001fee92 = t307;
    *(uint8_t*)0x7fff001fee91 = t308;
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
    *(uint8_t*)0x7fff001feecf = t309;
    *(uint8_t*)0x7fff001feece = t310;
    *(uint8_t*)0x7fff001feecd = t311;
    *(uint8_t*)0x7fff001feecc = t312;
    *(uint8_t*)0x7fff001feecb = t313;
    *(uint8_t*)0x7fff001feeca = t314;
    *(uint8_t*)0x7fff001feec9 = t315;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t316;
    *(uint8_t*)0x7fff001fee26 = t317;
    *(uint8_t*)0x7fff001fee25 = t318;
    *(uint8_t*)0x7fff001fee24 = t319;
    *(uint8_t*)0x7fff001fee23 = t320;
    *(uint8_t*)0x7fff001fee22 = t321;
    *(uint8_t*)0x7fff001fee21 = t322;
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
    *(uint8_t*)0x7fff001fef2f = t323;
    *(uint8_t*)0x7fff001fef2e = t324;
    *(uint8_t*)0x7fff001fef2d = t325;
    *(uint8_t*)0x7fff001fef2c = t326;
    *(uint8_t*)0x7fff001fef2b = t327;
    *(uint8_t*)0x7fff001fef2a = t328;
    *(uint8_t*)0x7fff001fef29 = t329;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t330;
    *(uint8_t*)0x7fff001fef3e = t331;
    *(uint8_t*)0x7fff001fef3d = t332;
    *(uint8_t*)0x7fff001fef3c = t333;
    *(uint8_t*)0x7fff001fef3b = t334;
    *(uint8_t*)0x7fff001fef3a = t335;
    *(uint8_t*)0x7fff001fef39 = t336;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t337;
    *(uint8_t*)0x7fff001fef46 = t338;
    *(uint8_t*)0x7fff001fef45 = t339;
    *(uint8_t*)0x7fff001fef44 = t340;
    *(uint8_t*)0x7fff001fef43 = t341;
    *(uint8_t*)0x7fff001fef42 = t342;
    *(uint8_t*)0x7fff001fef41 = t343;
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
    *(uint8_t*)0x7fff001fef67 = t344;
    *(uint8_t*)0x7fff001fef66 = t345;
    *(uint8_t*)0x7fff001fef65 = t346;
    *(uint8_t*)0x7fff001fef64 = t347;
    *(uint8_t*)0x7fff001fef63 = t348;
    *(uint8_t*)0x7fff001fef62 = t349;
    *(uint8_t*)0x7fff001fef61 = t350;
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
    *(uint8_t*)0x7fff001fef97 = t351;
    *(uint8_t*)0x7fff001fef96 = t352;
    *(uint8_t*)0x7fff001fef95 = t353;
    *(uint8_t*)0x7fff001fef94 = t354;
    *(uint8_t*)0x7fff001fef93 = t355;
    *(uint8_t*)0x7fff001fef92 = t356;
    *(uint8_t*)0x7fff001fef91 = t357;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t358;
    *(uint8_t*)0x7fff001fef9e = t359;
    *(uint8_t*)0x7fff001fef9d = t360;
    *(uint8_t*)0x7fff001fef9c = t361;
    *(uint8_t*)0x7fff001fef9b = t362;
    *(uint8_t*)0x7fff001fef9a = t363;
    *(uint8_t*)0x7fff001fef99 = t364;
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
    *(uint8_t*)0x7fff001fefb7 = t365;
    *(uint8_t*)0x7fff001fefb6 = t366;
    *(uint8_t*)0x7fff001fefb5 = t367;
    *(uint8_t*)0x7fff001fefb4 = t368;
    *(uint8_t*)0x7fff001fefb3 = t369;
    *(uint8_t*)0x7fff001fefb2 = t370;
    *(uint8_t*)0x7fff001fefb1 = t371;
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

    // 0x140434a23: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142acde53: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142acde64: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1419562af: push rbp
    *(uint8_t*)0x7fff001fee37 = t344;
    *(uint8_t*)0x7fff001fee36 = t345;
    *(uint8_t*)0x7fff001fee35 = t346;
    *(uint8_t*)0x7fff001fee34 = t347;
    *(uint8_t*)0x7fff001fee33 = t348;
    *(uint8_t*)0x7fff001fee32 = t349;
    *(uint8_t*)0x7fff001fee31 = t350;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1419562be: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x52;
    *(uint8_t*)0x7fff001fed96 = 0xce;
    *(uint8_t*)0x7fff001fed95 = 0xac;
    *(uint8_t*)0x7fff001fed94 = 0xae;
    *(uint8_t*)0x7fff001fed93 = 0xcc;
    *(uint8_t*)0x7fff001fed92 = 0x4c;
    *(uint8_t*)0x7fff001fed91 = 0xc3;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x1419562e2: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x1419562ec: cmp esi, 0x58
    *(bytes<0>*)<sym> = 0x400;

    // 0x141956307: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x400000;

    // 0x141956332: cmp r14, rax
    *(bytes<0>*)<sym> = 0x8bf3e534c6cd5fa1;

    // 0x141956345: cmp r14, rax
    *(bytes<0>*)<sym> = 0x8bf3e534c6cd5fa2;

    // 0x141956351: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t372;
    *(uint8_t*)0x7fff001fee06 = t373;
    *(uint8_t*)0x7fff001fee05 = t374;
    *(uint8_t*)0x7fff001fee04 = t375;
    *(uint8_t*)0x7fff001fee03 = t376;
    *(uint8_t*)0x7fff001fee02 = t377;
    *(uint8_t*)0x7fff001fee01 = t378;
    *(uint64_t*)0x7fff001fee00 = v2977;

    // 0x14195637d: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t379;
    *(uint8_t*)0x7fff001fed56 = t380;
    *(uint8_t*)0x7fff001fed55 = t381;
    *(uint8_t*)0x7fff001fed54 = t382;
    *(uint8_t*)0x7fff001fed53 = t383;
    *(uint8_t*)0x7fff001fed52 = t384;
    *(uint8_t*)0x7fff001fed51 = t385;
    *(uint64_t*)0x7fff001fed50 = v3025;

    // 0x141956389: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t386;
    *(uint8_t*)0x7fff001fed4e = t387;
    *(uint8_t*)0x7fff001fed4d = t388;
    *(uint8_t*)0x7fff001fed4c = t389;
    *(uint8_t*)0x7fff001fed4b = t390;
    *(uint8_t*)0x7fff001fed4a = t391;
    *(uint8_t*)0x7fff001fed49 = t392;
    *(uint64_t*)0x7fff001fed48 = v3038;

    // 0x141956398: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t393;
    *(uint8_t*)0x7fff001fed6e = t394;
    *(uint8_t*)0x7fff001fed6d = t395;
    *(uint8_t*)0x7fff001fed6c = t396;
    *(uint8_t*)0x7fff001fed6b = t397;
    *(uint8_t*)0x7fff001fed6a = t398;
    *(uint8_t*)0x7fff001fed69 = t399;
    *(uint64_t*)0x7fff001fed68 = v3051;

    // 0x1419563b7: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t400;
    *(uint8_t*)0x7fff001fed46 = t401;
    *(uint8_t*)0x7fff001fed45 = t402;
    *(uint8_t*)0x7fff001fed44 = t403;
    *(uint8_t*)0x7fff001fed43 = t404;
    *(uint8_t*)0x7fff001fed42 = t405;
    *(uint8_t*)0x7fff001fed41 = t406;
    *(uint64_t*)0x7fff001fed40 = v3068;

    // 0x1419563c6: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3081;

    // 0x1419563ca: mov r9d, dword ptr [r12 + 0xf8]
    *(bytes<0>*)<sym> = t407;

    // 0x1419563d2: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t408;
    *(uint8_t*)0x7fff001fed3e = t409;
    *(uint8_t*)0x7fff001fed3d = t410;
    *(uint8_t*)0x7fff001fed3c = t411;
    *(uint8_t*)0x7fff001fed3b = t334;
    *(uint8_t*)0x7fff001fed3a = t335;
    *(uint8_t*)0x7fff001fed39 = t336;
    *(uint64_t*)0x7fff001fed38 = v3095;

    // 0x1419563e1: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t412;
    *(uint8_t*)0x7fff001fedf6 = t413;
    *(uint8_t*)0x7fff001fedf5 = t414;
    *(uint8_t*)0x7fff001fedf4 = t415;
    *(uint8_t*)0x7fff001fedf3 = t416;
    *(uint8_t*)0x7fff001fedf2 = t417;
    *(uint8_t*)0x7fff001fedf1 = t418;
    *(uint64_t*)0x7fff001fedf0 = v3108;

    // 0x1419563ed: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t419;
    *(uint8_t*)0x7fff001fed9e = t420;
    *(uint8_t*)0x7fff001fed9d = t421;
    *(uint8_t*)0x7fff001fed9c = t422;
    *(uint8_t*)0x7fff001fed9b = t423;
    *(uint8_t*)0x7fff001fed9a = t424;
    *(uint8_t*)0x7fff001fed99 = t425;
    *(uint64_t*)0x7fff001fed98 = v3121;

    // 0x1419563fc: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t426;
    *(uint8_t*)0x7fff001fedee = t427;
    *(uint8_t*)0x7fff001feded = t428;
    *(uint8_t*)0x7fff001fedec = t429;
    *(uint8_t*)0x7fff001fedeb = t430;
    *(uint8_t*)0x7fff001fedea = t431;
    *(uint8_t*)0x7fff001fede9 = t432;
    *(uint64_t*)0x7fff001fede8 = v3134;

    // 0x141956408: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t433;
    *(uint8_t*)0x7fff001fee2e = t434;
    *(uint8_t*)0x7fff001fee2d = t435;
    *(uint8_t*)0x7fff001fee2c = t436;
    *(uint8_t*)0x7fff001fee2b = t437;
    *(uint8_t*)0x7fff001fee2a = t438;
    *(uint8_t*)0x7fff001fee29 = t439;
    *(uint64_t*)0x7fff001fee28 = v3147;

    // 0x141956414: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t440;
    *(uint8_t*)0x7fff001fed36 = t441;
    *(uint8_t*)0x7fff001fed35 = t442;
    *(uint8_t*)0x7fff001fed34 = t443;
    *(uint8_t*)0x7fff001fed33 = t444;
    *(uint8_t*)0x7fff001fed32 = t445;
    *(uint8_t*)0x7fff001fed31 = t446;
    *(uint64_t*)0x7fff001fed30 = v3160;

    // 0x14195641b: mov word ptr [rdi + rsi], bx
    *(uint16_t*)0x7fff001fed28 = 0x51cf;

    // 0x14195644c: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3066;

    // 0x141956464: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x51;
    *(uint64_t*)0x7fff001fed58 = v3250;

    // 0x141956478: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x843f2c08691452c;

    // 0x1419564c3: mov qword ptr [rdi + rcx], r9
    *(uint8_t*)0x7fff001ff157 = 0xff;
    *(uint8_t*)0x7fff001ff156 = 0xff;
    *(uint8_t*)0x7fff001ff155 = 0xff;
    *(uint8_t*)0x7fff001ff154 = 0xff;
    *(uint8_t*)0x7fff001ff153 = 0xfe;
    *(uint8_t*)0x7fff001ff152 = 0x36;
    *(uint8_t*)0x7fff001ff151 = 0x3c;
    *(uint64_t*)0x7fff001ff150 = v3332;

    // 0x141956523: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3451;

    // 0x141956587: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3282;

    // 0x1419565bb: cmp r14, r8
    *(bytes<0>*)<sym> = 0x62045c53213feb5e;

    // 0x1419565d0: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3649;

    // 0x1419565d7: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3645;

    // 0x1419565f2: mov qword ptr [rsi + rdi], r15
    *(uint8_t*)0x7fff001fed2f = t393;
    *(uint8_t*)0x7fff001fed2e = t394;
    *(uint8_t*)0x7fff001fed2d = t395;
    *(uint8_t*)0x7fff001fed2c = t396;
    *(uint8_t*)0x7fff001fed2b = t397;
    *(uint8_t*)0x7fff001fed2a = t398;
    *(uint8_t*)0x7fff001fed29 = t399;
    *(uint64_t*)0x7fff001fed28 = v3051;

    // 0x14195662a: mov qword ptr [rdi + rsi], r11
    *(uint8_t*)0x7fff001fed2f = t433;
    *(uint8_t*)0x7fff001fed2e = t434;
    *(uint8_t*)0x7fff001fed2d = t435;
    *(uint8_t*)0x7fff001fed2c = t436;
    *(uint8_t*)0x7fff001fed2b = t437;
    *(uint8_t*)0x7fff001fed2a = t438;
    *(uint8_t*)0x7fff001fed29 = t439;
    *(uint64_t*)0x7fff001fed28 = v3147;

    // 0x14195667f: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3532;

    // 0x1419566d8: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3969;

    // 0x1419566ff: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0xac;
    *(uint8_t*)0x7fff001fed86 = 0xb5;
    *(uint8_t*)0x7fff001fed85 = 0xa7;
    *(uint8_t*)0x7fff001fed84 = 0x1e;
    *(uint8_t*)0x7fff001fed83 = 0xba;
    *(uint8_t*)0x7fff001fed82 = 0xcc;
    *(uint8_t*)0x7fff001fed81 = 0x48;
    *(uint64_t*)0x7fff001fed80 = v2807;

    // 0x141956713: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x40d285bc;

    // 0x141956740: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4075;

    // 0x14195678f: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141956798: cmp r8, 0x6e80750f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419567b1: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x7c;
    *(uint8_t*)0x7fff001fed66 = 0xce;
    *(uint8_t*)0x7fff001fed65 = 0x8c;
    *(uint8_t*)0x7fff001fed64 = 0xe8;
    *(uint8_t*)0x7fff001fed63 = 0xdd;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0xea;
    *(uint64_t*)0x7fff001fed60 = v4273;

    // 0x1419567c2: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4293;

    // 0x1419567c6: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1419567df: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4335;

    // 0x141956830: mov r11d, r13d
    *(bytes<0>*)<sym> = t447;

    // 0x141956833: and r11d, r14d
    *(bytes<0>*)<sym> = t448;

    // 0x141956853: lea r8d, [r9 + r13]
    *(bytes<0>*)<sym> = t447;

    // 0x14195686d: and edi, r14d
    *(bytes<0>*)<sym> = t449;

    // 0x141956870: and r8d, r14d
    *(bytes<0>*)<sym> = t449;

    // 0x14195687e: lea eax, [rdx + r13]
    *(bytes<0>*)<sym> = t450;

    // 0x141956882: and r13d, r14d
    *(bytes<0>*)<sym> = t451;

    // 0x141956887: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141956890: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419568a5: mov dword ptr [rdi + r15], r11d
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0xd2;
    *(uint8_t*)0x7fff001fed29 = 0x85;
    *(uint32_t*)0x7fff001fed28 = 0x40d285bc;

    // 0x1419568ae: and r15d, r14d
    *(bytes<0>*)<sym> = t452;

    // 0x1419568b6: and r14d, eax
    *(bytes<0>*)<sym> = t453;

    // 0x1419568e8: cmp r13d, r15d
    *(bytes<0>*)<sym> = t454;

    // 0x1419568f3: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419568fe: or eax, edi
    *(bytes<0>*)<sym> = t455;

    // 0x141956902: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195690f: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141956921: add r11d, esi
    *(bytes<0>*)<sym> = t456;

    // 0x141956924: add r11d, eax
    *(bytes<0>*)<sym> = t457;

    // 0x141956941: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t458;
    *(uint8_t*)0x7fff001fedd6 = t459;
    *(uint8_t*)0x7fff001fedd5 = t460;
    *(uint8_t*)0x7fff001fedd4 = t461;
    *(uint8_t*)0x7fff001fedd3 = t462;
    *(uint8_t*)0x7fff001fedd2 = t463;
    *(uint8_t*)0x7fff001fedd1 = t464;
    *(uint64_t*)0x7fff001fedd0 = v4903;

    // 0x141956a78: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t465;
    *(uint8_t*)0x7fff001fedde = t466;
    *(uint8_t*)0x7fff001feddd = t467;
    *(uint8_t*)0x7fff001feddc = t468;
    *(uint8_t*)0x7fff001feddb = t469;
    *(uint8_t*)0x7fff001fedda = t470;
    *(uint8_t*)0x7fff001fedd9 = t471;
    *(uint64_t*)0x7fff001fedd8 = v5270;

    // 0x141956aca: cmp r10, rcx
    *(bytes<0>*)<sym> = t472;

    // 0x141956ad5: and ecx, edx
    *(bytes<0>*)<sym> = t473;

    // 0x141956ada: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t474;
    *(uint8_t*)0x7fff001fedf6 = t475;
    *(uint8_t*)0x7fff001fedf5 = t476;
    *(uint8_t*)0x7fff001fedf4 = t477;
    *(uint8_t*)0x7fff001fedf3 = t478;
    *(uint8_t*)0x7fff001fedf2 = t479;
    *(uint8_t*)0x7fff001fedf1 = t480;
    *(uint64_t*)0x7fff001fedf0 = v5387;

    // 0x141956b97: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5604;

    // 0x141956bf3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4dc259267671734b;

    // 0x141956c28: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5775;

    // 0x141956c36: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x5a;
    *(uint8_t*)0x7fff001fede6 = 0x95;
    *(uint8_t*)0x7fff001fede5 = 0xd0;
    *(uint8_t*)0x7fff001fede4 = 0x23;
    *(uint8_t*)0x7fff001fede3 = 0xbb;
    *(uint8_t*)0x7fff001fede2 = 0x2e;
    *(uint8_t*)0x7fff001fede1 = 0x9;
    *(uint64_t*)0x7fff001fede0 = v5804;

    // 0x141956d18: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6070;

    // 0x141956d5c: mov qword ptr [rcx + rbx], rax
    *(uint8_t*)0x7fff001ff00f = t481;
    *(uint8_t*)0x7fff001ff00e = t482;
    *(uint8_t*)0x7fff001ff00d = t483;
    *(uint8_t*)0x7fff001ff00c = t484;
    *(uint8_t*)0x7fff001ff00b = t485;
    *(uint8_t*)0x7fff001ff00a = t486;
    *(uint8_t*)0x7fff001ff009 = t487;
    *(uint64_t*)0x7fff001ff008 = v5022;

    // 0x141956d77: cmp r11, rax
    *(bytes<0>*)<sym> = t488;

    // 0x141956d82: movzx eax, dl
    *(bytes<0>*)<sym> = t489;
    *(bytes<0>*)<sym> = t490;

    // 0x141956d85: and ecx, eax
    *(bytes<0>*)<sym> = t491;

    // 0x141956d8a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t492;
    *(uint8_t*)0x7fff001fee1e = t493;
    *(uint8_t*)0x7fff001fee1d = t494;
    *(uint8_t*)0x7fff001fee1c = t495;
    *(uint8_t*)0x7fff001fee1b = t496;
    *(uint8_t*)0x7fff001fee1a = t497;
    *(uint8_t*)0x7fff001fee19 = t498;
    *(uint64_t*)0x7fff001fee18 = v6197;

    // 0x141956dbd: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t499;
    *(uint8_t*)0x7fff001fed76 = t500;
    *(uint8_t*)0x7fff001fed75 = t501;
    *(uint8_t*)0x7fff001fed74 = t502;
    *(uint8_t*)0x7fff001fed73 = t503;
    *(uint8_t*)0x7fff001fed72 = t504;
    *(uint8_t*)0x7fff001fed71 = t505;
    *(uint64_t*)0x7fff001fed70 = v6268;

    // 0x141956ea6: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6536;

    // 0x141956ef0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x84568c80ac5c5a4a;

    // 0x141956f66: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6650;

    // 0x141956f70: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t506;
    *(uint8_t*)0x7fff001fee26 = t507;
    *(uint8_t*)0x7fff001fee25 = t508;
    *(uint8_t*)0x7fff001fee24 = t509;
    *(uint8_t*)0x7fff001fee23 = t510;
    *(uint8_t*)0x7fff001fee22 = t511;
    *(uint8_t*)0x7fff001fee21 = t512;
    *(uint64_t*)0x7fff001fee20 = v6793;

    // 0x141956fb2: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6866;

    // 0x141957041: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t513;
    *(uint8_t*)0x7fff001fee06 = t514;
    *(uint8_t*)0x7fff001fee05 = t515;
    *(uint8_t*)0x7fff001fee04 = t516;
    *(uint8_t*)0x7fff001fee03 = t517;
    *(uint8_t*)0x7fff001fee02 = t518;
    *(uint8_t*)0x7fff001fee01 = t519;
    *(uint64_t*)0x7fff001fee00 = v7092;

    // 0x141957060: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7041;

    // 0x14195706b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t520;
    *(uint8_t*)0x7fff001fedee = t521;
    *(uint8_t*)0x7fff001feded = t522;
    *(uint8_t*)0x7fff001fedec = t523;
    *(uint8_t*)0x7fff001fedeb = t524;
    *(uint8_t*)0x7fff001fedea = t525;
    *(uint8_t*)0x7fff001fede9 = t526;
    *(uint64_t*)0x7fff001fede8 = v7165;

    // 0x141957079: or eax, r10d
    *(bytes<0>*)<sym> = t527;

    // 0x14195707c: lea r12d, [r11 + r10]
    *(bytes<0>*)<sym> = t528;

    // 0x141957083: sub r12d, eax
    *(bytes<0>*)<sym> = t529;

    // 0x141957097: mov esi, r10d
    *(bytes<0>*)<sym> = t530;

    // 0x14195709f: and esi, eax
    *(bytes<0>*)<sym> = t531;

    // 0x1419570a1: and edx, eax
    *(bytes<0>*)<sym> = t532;

    // 0x1419570a3: and r12d, eax
    *(bytes<0>*)<sym> = t533;

    // 0x1419570ba: mov ebx, r13d
    *(bytes<0>*)<sym> = t534;

    // 0x1419570bd: and ebx, r9d
    *(bytes<0>*)<sym> = t535;

    // 0x1419570c0: lea edi, [rax + r13]
    *(bytes<0>*)<sym> = t534;

    // 0x1419570c4: or r13d, eax
    *(bytes<0>*)<sym> = t534;

    // 0x1419570ca: cmp esi, edx
    *(bytes<0>*)<sym> = t536;

    // 0x1419570d2: cmp r12d, edx
    *(bytes<0>*)<sym> = t537;

    // 0x1419570d9: add edi, r8d
    *(bytes<0>*)<sym> = t538;

    // 0x1419570de: and edx, r9d
    *(bytes<0>*)<sym> = t539;

    // 0x1419570e1: sub edi, r13d
    *(bytes<0>*)<sym> = t540;

    // 0x1419570e4: sub edi, esi
    *(bytes<0>*)<sym> = t541;

    // 0x1419570e6: and r9d, edi
    *(bytes<0>*)<sym> = t542;

    // 0x1419570fb: or edi, r10d
    *(bytes<0>*)<sym> = t543;

    // 0x141957100: cmp ebx, edx
    *(bytes<0>*)<sym> = t544;

    // 0x141957105: add eax, r8d
    *(bytes<0>*)<sym> = t545;

    // 0x14195710a: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t546;

    // 0x141957112: and ebx, r8d
    *(bytes<0>*)<sym> = t547;

    // 0x141957115: or ebx, ecx
    *(bytes<0>*)<sym> = t548;

    // 0x141957119: cmp r9d, edx
    *(bytes<0>*)<sym> = t549;

    // 0x141957124: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t550;
    *(uint8_t*)0x7fff001fee46 = t551;
    *(uint8_t*)0x7fff001fee45 = t552;
    *(uint8_t*)0x7fff001fee44 = t553;
    *(uint8_t*)0x7fff001fee43 = t554;
    *(uint8_t*)0x7fff001fee42 = t555;
    *(uint8_t*)0x7fff001fee41 = t556;
    *(uint64_t*)0x7fff001fee40 = v7495;

    // 0x141957127: mov qword ptr [rcx + 8], r15
    *(uint8_t*)0x7fff001fee4f = t557;
    *(uint8_t*)0x7fff001fee4e = t558;
    *(uint8_t*)0x7fff001fee4d = t559;
    *(uint8_t*)0x7fff001fee4c = t560;
    *(uint8_t*)0x7fff001fee4b = t561;
    *(uint8_t*)0x7fff001fee4a = t562;
    *(uint8_t*)0x7fff001fee49 = t563;
    *(uint64_t*)0x7fff001fee48 = v7052;

    // 0x14195712f: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t564;
    *(uint8_t*)0x7fff001fee76 = t565;
    *(uint8_t*)0x7fff001fee75 = t566;
    *(uint8_t*)0x7fff001fee74 = t567;
    *(uint8_t*)0x7fff001fee73 = t568;
    *(uint8_t*)0x7fff001fee72 = t569;
    *(uint8_t*)0x7fff001fee71 = t570;
    *(uint64_t*)0x7fff001fee70 = v7519;

    // 0x141957136: add r13d, esi
    *(bytes<0>*)<sym> = t571;

    // 0x141957139: neg r13d
    *(bytes<0>*)<sym> = t572;

    // 0x14195713e: test r13d, 0x7fffff
    *(bytes<0>*)<sym> = t573;

    // 0x141957148: and ecx, esi
    *(bytes<0>*)<sym> = t574;

    // 0x14195714a: or ecx, eax
    *(bytes<0>*)<sym> = t575;

    // 0x14195714c: add ecx, edi
    *(bytes<0>*)<sym> = t576;

    // 0x14195714e: add r11d, r10d
    *(bytes<0>*)<sym> = t543;

    // 0x141957151: add r11d, ebx
    *(bytes<0>*)<sym> = t577;

    // 0x141957154: sub r11d, ecx
    *(bytes<0>*)<sym> = t578;

    // 0x1419571d3: or ebx, r12d
    *(bytes<0>*)<sym> = t579;

    // 0x1419571d6: cmp rsi, rdi
    *(bytes<0>*)<sym> = v7721;

    // 0x1419571d9: adc r8d, r12d
    *(bytes<0>*)<sym> = t580;

    // 0x1419571df: cmp rsi, rcx
    *(bytes<0>*)<sym> = v7721;

    // 0x1419571e2: sbb r8d, ebx
    *(bytes<0>*)<sym> = t581;

    // 0x1419571e9: mov qword ptr [r12 + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t582;
    *(uint8_t*)0x7fff001fee96 = t583;
    *(uint8_t*)0x7fff001fee95 = t584;
    *(uint8_t*)0x7fff001fee94 = t585;
    *(uint8_t*)0x7fff001fee93 = t586;
    *(uint8_t*)0x7fff001fee92 = t587;
    *(uint8_t*)0x7fff001fee91 = t588;
    *(uint64_t*)0x7fff001fee90 = v7224;

    // 0x141957209: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t589;
    *(uint8_t*)0x7fff001fef2e = t590;
    *(uint8_t*)0x7fff001fef2d = t591;
    *(uint8_t*)0x7fff001fef2c = t592;
    *(uint8_t*)0x7fff001fef2b = t593;
    *(uint8_t*)0x7fff001fef2a = t594;
    *(uint8_t*)0x7fff001fef29 = t595;
    *(uint64_t*)0x7fff001fef28 = v7853;

    // 0x14195726a: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t596;
    *(uint8_t*)0x7fff001fef36 = t597;
    *(uint8_t*)0x7fff001fef35 = t598;
    *(uint8_t*)0x7fff001fef34 = t599;
    *(uint8_t*)0x7fff001fef33 = t600;
    *(uint8_t*)0x7fff001fef32 = t601;
    *(uint8_t*)0x7fff001fef31 = t602;
    *(uint64_t*)0x7fff001fef30 = v7986;

    // 0x1419572a5: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t603;
    *(uint8_t*)0x7fff001fefb6 = t604;
    *(uint8_t*)0x7fff001fefb5 = t605;
    *(uint8_t*)0x7fff001fefb4 = t606;
    *(uint8_t*)0x7fff001fefb3 = t607;
    *(uint8_t*)0x7fff001fefb2 = t608;
    *(uint8_t*)0x7fff001fefb1 = t609;
    *(uint64_t*)0x7fff001fefb0 = v8071;

    // 0x14195730b: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t610;
    *(uint8_t*)0x7fff001fefde = t611;
    *(uint8_t*)0x7fff001fefdd = t612;
    *(uint8_t*)0x7fff001fefdc = t613;
    *(uint8_t*)0x7fff001fefdb = t614;
    *(uint8_t*)0x7fff001fefda = t615;
    *(uint8_t*)0x7fff001fefd9 = t616;
    *(uint64_t*)0x7fff001fefd8 = v8180;

    // 0x14042489c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x48;
    *(uint64_t*)0x7fff001fee38 = 0x1404248a1;

    // 0x1404248a9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x48;
    *(uint64_t*)0x7fff001feff8 = 0x1404248ad;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t617;
    *(uint8_t*)0x7fff001feff6 = t618;
    *(uint8_t*)0x7fff001feff5 = t619;
    *(uint8_t*)0x7fff001feff4 = t620;
    *(uint8_t*)0x7fff001feff3 = t621;
    *(uint8_t*)0x7fff001feff2 = t622;
    *(uint8_t*)0x7fff001feff1 = t623;
    *(uint64_t*)0x7fff001feff0 = v8449;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t624;
    *(uint8_t*)0x7fff001fefee = t625;
    *(uint8_t*)0x7fff001fefed = t626;
    *(uint8_t*)0x7fff001fefec = t627;
    *(uint8_t*)0x7fff001fefeb = t628;
    *(uint8_t*)0x7fff001fefea = t629;
    *(uint8_t*)0x7fff001fefe9 = t630;
    *(uint64_t*)0x7fff001fefe8 = v8457;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t631;
    *(uint8_t*)0x7fff001fefe6 = t632;
    *(uint8_t*)0x7fff001fefe5 = t633;
    *(uint8_t*)0x7fff001fefe4 = t634;
    *(uint8_t*)0x7fff001fefe3 = t635;
    *(uint8_t*)0x7fff001fefe2 = t636;
    *(uint8_t*)0x7fff001fefe1 = t637;
    *(uint64_t*)0x7fff001fefe0 = v8489;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t638;
    *(uint8_t*)0x7fff001fefde = t639;
    *(uint8_t*)0x7fff001fefdd = t640;
    *(uint8_t*)0x7fff001fefdc = t641;
    *(uint8_t*)0x7fff001fefdb = t642;
    *(uint8_t*)0x7fff001fefda = t643;
    *(uint8_t*)0x7fff001fefd9 = t644;
    *(uint64_t*)0x7fff001fefd8 = v8487;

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
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;
```
