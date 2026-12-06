# Devirtualized pseudocode — chain bdll_180406127

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180406127` |
| seed | `0x7ecbeb85637daaaf` |
| insns_emulated | `4000` |
| expected_insns | `3687` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5b334526c9e740a0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1330 |
| raw mem_writes | 6663 |
| stmts after lifting | 3083 |
| constant-only writes before fold | 1688 |
| constant-only writes after fold  | 1688 |
| byte-stores coalesced | 167 |
| stmts killed by DCE | 965 |
| CSE duplicate RHS avoided | 77 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.35 |

## Final register state (meta.final_regs)

```
   rax = 0x6ce94408ea9695b8
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0x5b334526c9e740a2
```

## CSE common sub-expressions

```
    t1 = (v4189 & v4185)
    t2 = zext<?>(v4198)
    t3 = zext<?>(v4201)
    t4 = (v4209 >> 0x12)
    t5 = (v4213 & v4185)
    t6 = (v4227 << 0x17)
    t7 = (v4229 | v4202)
    t8 = (v4245 >> 0x25)
    t9 = (v4236 >> 0x1)
   t10 = zext<?>(v4272)
   t11 = zext<?>(v4275)
   t12 = zext<?>(v4283)
   t13 = (v4294 & v4292)
   t14 = (0x40 + v4243)
   t15 = (v4314 & v4292)
   t16 = zext<?>(v4331)
   t17 = (v4332 << 0x25)
   t18 = (v4316 - v3283)
   t19 = (v4347 + v4340)
   t20 = (v4983 >> 0x24)
   t21 = (v4992 & v4963)
   t22 = (v4994 * v4965)
   t23 = (v4965 * v4191)
   t24 = (v5005 * v4220)
   t25 = (v5015 << 0x12)
   t26 = (v5040 * v4191)
   t27 = (v5046 << 0x12)
   t28 = (v5048 + v5007)
   t29 = (v5055 + v5017)
   t30 = (v5033 * v4985)
   t31 = zext<?>(v5079)
   t32 = (v5080 * v4954)
   t33 = (v5104 * v4191)
   t34 = (v5073 * v4220)
   t35 = (v5119 * v4220)
   t36 = (v5063 & v5134)
   t37 = (v5065 & v5134)
   t38 = (v5042 >> 0x12)
   t39 = (v5011 >> 0x12)
   t40 = (v5164 * v3380)
   t41 = concat(0x0, (((~(v5184) & ~(v5188)) == 1) ? 0x1 : 0x0))
   t42 = (v5121 + v5087)
   t43 = (v5192 + v5075)
   t44 = (v5200 + v5171)
   t45 = (v5001 + v5115)
   t46 = (v5216 + v5150)
   t47 = (v5157 + v5111)
   t48 = (v5232 + v5224)
   t49 = (v5208 << 0x12)
   t50 = ((v5240 + v5190) + zext<?>(v5257))
   t51 = (v5263 + v5248)
   t52 = (v5279 << 0x24)
   t53 = (v5281 | v5143)
   t54 = (v5288 + v5295)
   t55 = (v5288 & v5295)
   t56 = (v5297 - v5299)
   t57 = (v5271 >> 0x1)
   t58 = zext<?>(v5325)
   t59 = zext<?>(v5328)
   t60 = zext<?>(v5336)
   t61 = (v5306 & v5345)
   t62 = zext<?>(v5362)
   t63 = (0x48 + v5308)
   t64 = (v5308 & v5345)
   t65 = zext<?>(v5388)
   t66 = (v5371 & v5345)
   t67 = zext<?>(v5414)
   t68 = (v5415 << 0x25)
   t69 = (v5397 - v5430)
   t70 = (v5432 + v5423)
   t71 = (v5389 << 0x25)
   t72 = (v5460 | v5373)
   t73 = (v5596 - v5482)
   t74 = (v5888 - v5598)
   t75 = (v5940 + v5611)
   t76 = (v6059 ^ v6055)
   t77 = (v6061 * v6055)
   t78 = (v6072 >> 0x3c)
   t79 = (v6081 >> 0x20)
   t80 = (v6083 >> (zext<64>(extract<7:0>(v6074)) & 0x3f))
   t81 = (v6090 ^ v6068)
   t82 = (v6109 * v6055)
   t83 = (v6122 ^ v6120)
   t84 = (v6124 * v6120)
   t85 = (v6135 >> 0x3c)
   t86 = (v6144 >> 0x20)
   t87 = (v6146 >> (zext<64>(extract<7:0>(v6137)) & 0x3f))
   t88 = (v6153 ^ v6131)
   t89 = (v6160 * v6120)
   t90 = (v6116 ^ v6167)
   t91 = (v6057 ^ v6178)
   t92 = (v6182 * v6178)
   t93 = (v6193 >> 0x3c)
   t94 = (v6202 >> 0x20)
   t95 = (v6204 >> (zext<64>(extract<7:0>(v6195)) & 0x3f))
   t96 = (v6218 ^ v6171)
   t97 = (v6211 ^ v6189)
   t98 = (v6240 * v6178)
   t99 = (v6247 ^ v6167)
  t100 = (v6260 ^ v6258)
  t101 = (v6264 * v6258)
  t102 = (v6275 >> 0x3c)
  t103 = (v6284 >> 0x20)
  t104 = (v6286 >> (zext<64>(extract<7:0>(v6277)) & 0x3f))
  t105 = (v6300 ^ v6251)
  t106 = (v6293 ^ v6271)
  t107 = (v6322 * v6258)
  t108 = (v6329 ^ v6167)
  t109 = (v6340 ^ v6333)
  t110 = (v6419 | v6227)
  t111 = (v6421 | v6349)
  t112 = concat(0x0, ((v6433 == 1) ? 0x1 : 0x0))
  t113 = (v6461 ^ v6459)
  t114 = (v6463 * v6459)
  t115 = (v6474 >> 0x3c)
  t116 = (v6483 >> 0x20)
  t117 = (v6485 >> (zext<64>(extract<7:0>(v6476)) & 0x3f))
  t118 = (v6492 ^ v6470)
  t119 = (v6499 * v6459)
  t120 = (v6506 ^ v6167)
  t121 = (v6510 - v6517)
  t122 = (v6567 + v6519)
  t123 = (v6708 ^ v6704)
  t124 = (v6710 * v6704)
  t125 = (v6721 >> 0x3c)
  t126 = (v6730 >> 0x20)
  t127 = (v6732 >> (zext<64>(extract<7:0>(v6723)) & 0x3f))
  t128 = (v6739 ^ v6717)
  t129 = (v6756 * v6704)
  t130 = (v6769 ^ v6767)
  t131 = (v6771 * v6767)
  t132 = (v6782 >> 0x3c)
  t133 = (v6791 >> 0x20)
  t134 = (v6793 >> (zext<64>(extract<7:0>(v6784)) & 0x3f))
  t135 = (v6800 ^ v6778)
  t136 = (v6807 * v6767)
  t137 = (v6814 ^ v6763)
  t138 = (v6827 ^ v6825)
  t139 = (v6829 * v6825)
  t140 = (v6840 >> 0x3c)
  t141 = (v6849 >> 0x20)
  t142 = (v6851 >> (zext<64>(extract<7:0>(v6842)) & 0x3f))
  t143 = (v6865 ^ v6818)
  t144 = (v6858 ^ v6836)
  t145 = (v6874 * v6825)
  t146 = (v6881 ^ v6763)
  t147 = (v6892 ^ v6885)
  t148 = (v6894 | v6867)
  t149 = (v6910 ^ v6908)
  t150 = (v6912 * v6908)
  t151 = (v6923 >> 0x3c)
  t152 = (v6932 >> 0x20)
  t153 = (v6934 >> (zext<64>(extract<7:0>(v6925)) & 0x3f))
  t154 = (v6941 ^ v6919)
  t155 = (v6948 * v6908)
  t156 = (v6955 ^ v6763)
  t157 = (v6966 ^ v6959)
  t158 = (v6968 | v6901)
  t159 = concat(0x0, ((v7024 == 1) ? 0x1 : 0x0))
  t160 = (v6706 ^ v7034)
  t161 = (v7036 * v7034)
  t162 = (v7047 >> 0x3c)
  t163 = (v7056 >> 0x20)
  t164 = (v7058 >> (zext<64>(extract<7:0>(v7049)) & 0x3f))
  t165 = (v7065 ^ v7043)
  t166 = (v7081 * v7034)
  t167 = (v7088 ^ v6763)
  t168 = (v7092 - v6686)
  t169 = (v7126 + v7118)
  t170 = (v7398 >> 0xf)
  t171 = zext<?>(v7407)
  t172 = zext<?>(v7410)
  t173 = zext<?>(v7418)
  t174 = zext<?>(v7421)
  t175 = zext<?>(v7429)
  t176 = (v7430 | v7411)
  t177 = (v7400 & 0xffffffffffe00000)
  t178 = (v7444 | v7437)
  t179 = (v7478 << 0x15)
  t180 = (v7487 << 0x24)
  t181 = (v7496 & v7480)
  t182 = (v7489 | v7498)
  t183 = (v7396 - v7505)
  t184 = (v7567 - v7505)
  t185 = (v7885 - v7836)
  t186 = (v7895 + v7836)
  t187 = (v7907 + v7480)
  t188 = (v7480 & v7907)
  t189 = (v7909 - v7911)
  t190 = (v7928 & v7920)
  t191 = (v7930 + v7930)
  t192 = (v7945 + v7920)
  t193 = (v7947 - v7937)
  t194 = (v7918 & v7965)
  t195 = (v7955 & v7965)
  t196 = zext<?>(v7998)
  t197 = (v7920 & v7965)
  t198 = zext<?>(v8022)
  t199 = zext<?>(v8031)
  t200 = zext<?>(v8039)
  t201 = (v8070 >> 0x23)
  t202 = zext<?>(v8079)
  t203 = zext<?>(v8082)
  t204 = zext<?>(v8098)
  t205 = (v7957 & v7965)
  t206 = zext<?>(v8122)
  t207 = zext<?>(v8131)
  t208 = (v8132 << 0x24)
  t209 = (v8140 | v8107)
  t210 = (v8154 - v8147)
  t211 = (v8183 - v8147)
  t212 = (v8207 + v8199)
  t213 = (v8396 | v6220)
  t214 = (v8411 - v8413)
  t215 = (v8398 | v6302)
  t216 = concat(extract<63:8>(v8257), ((v8437 == 0) ? 0x1 : 0x0))
  t217 = concat(extract<63:8>(v8257), (((v8437 == 0) ? 0x1 : 0x0) | 0x1))
  t218 = concat(extract<63:8>(v8257), ((((v8437 == 0) ? 0x1 : 0x0) | 0x1) & 0xb1))
  t219 = zext<?>(v8517)
  t220 = (v8536 * v8415)
  t221 = (v8543 + v8413)
  t222 = (v8958 - v8951)
  t223 = (v8968 + v8960)
  t224 = (v8951 + v8978)
  t225 = (v9012 - v8993)
  t226 = (v9022 + v9014)
  t227 = (v9032 << 0x24)
  t228 = (v9034 + v8007)
  t229 = (v9091 - v9049)
  t230 = (v9133 - v9093)
  t231 = (v8970 - v8978)
  t232 = (v9418 - v9436)
  t233 = (v9462 + v9454)
  t234 = (v9488 + v9480)
  t235 = (v9588 - v9590)
  t236 = (v9600 + v9590)
  t237 = (v9863 + v7092)
  t238 = (v10198 * v10196)
  t239 = (v10204 >> 0x20)
  t240 = (v10213 >> 0x3c)
  t241 = (v10206 >> (zext<64>(extract<7:0>(v10215)) & 0x3f))
  t242 = (v10222 ^ v10200)
  t243 = (v10229 * v10196)
  t244 = (v10236 ^ v10194)
  t245 = (v10247 * v10240)
  t246 = -(v10249)
  t247 = (v10265 * v10240)
  t248 = -(v10267)
  t249 = (v10283 * v10240)
  t250 = -(v10285)
  t251 = (v10301 * v10240)
  t252 = -(v10303)
  t253 = (v10319 * v10240)
  t254 = (v10325 ^ v10194)
  t255 = (v10327 ^ v10321)
  t256 = (v10341 * v10240)
  t257 = (v10347 - v10343)
  t258 = extract<63:56>(v2059)
  t259 = extract<55:48>(v2059)
  t260 = extract<47:40>(v2059)
  t261 = extract<39:32>(v2059)
  t262 = extract<31:24>(v2059)
  t263 = extract<23:16>(v2059)
  t264 = extract<15:8>(v2059)
  t265 = extract<63:56>(v2050)
  t266 = extract<55:48>(v2050)
  t267 = extract<47:40>(v2050)
  t268 = extract<39:32>(v2050)
  t269 = extract<31:24>(v2050)
  t270 = extract<23:16>(v2050)
  t271 = extract<15:8>(v2050)
  t272 = extract<63:56>(v2056)
  t273 = extract<55:48>(v2056)
  t274 = extract<47:40>(v2056)
  t275 = extract<39:32>(v2056)
  t276 = extract<31:24>(v2056)
  t277 = extract<23:16>(v2056)
  t278 = extract<15:8>(v2056)
  t279 = extract<63:56>(v2048)
  t280 = extract<55:48>(v2048)
  t281 = extract<47:40>(v2048)
  t282 = extract<39:32>(v2048)
  t283 = extract<31:24>(v2048)
  t284 = extract<23:16>(v2048)
  t285 = extract<15:8>(v2048)
  t286 = extract<63:56>(v2049)
  t287 = extract<55:48>(v2049)
  t288 = extract<47:40>(v2049)
  t289 = extract<39:32>(v2049)
  t290 = extract<31:24>(v2049)
  t291 = extract<23:16>(v2049)
  t292 = extract<15:8>(v2049)
  t293 = extract<63:56>(v2055)
  t294 = extract<55:48>(v2055)
  t295 = extract<47:40>(v2055)
  t296 = extract<39:32>(v2055)
  t297 = extract<31:24>(v2055)
  t298 = extract<23:16>(v2055)
  t299 = extract<15:8>(v2055)
  t300 = extract<63:56>(v2054)
  t301 = extract<55:48>(v2054)
  t302 = extract<47:40>(v2054)
  t303 = extract<39:32>(v2054)
  t304 = extract<31:24>(v2054)
  t305 = extract<23:16>(v2054)
  t306 = extract<15:8>(v2054)
  t307 = extract<63:56>(v2051)
  t308 = extract<55:48>(v2051)
  t309 = extract<47:40>(v2051)
  t310 = extract<39:32>(v2051)
  t311 = extract<31:24>(v2051)
  t312 = extract<23:16>(v2051)
  t313 = extract<15:8>(v2051)
  t314 = extract<63:56>(v2247)
  t315 = extract<55:48>(v2247)
  t316 = extract<47:40>(v2247)
  t317 = extract<39:32>(v2247)
  t318 = extract<31:24>(v2247)
  t319 = extract<23:16>(v2247)
  t320 = extract<15:8>(v2247)
  t321 = extract<63:56>(v2058)
  t322 = extract<55:48>(v2058)
  t323 = extract<47:40>(v2058)
  t324 = extract<39:32>(v2058)
  t325 = extract<31:24>(v2058)
  t326 = extract<23:16>(v2058)
  t327 = extract<15:8>(v2058)
  t328 = extract<63:56>(v2053)
  t329 = extract<55:48>(v2053)
  t330 = extract<47:40>(v2053)
  t331 = extract<39:32>(v2053)
  t332 = extract<31:24>(v2053)
  t333 = extract<23:16>(v2053)
  t334 = extract<15:8>(v2053)
  t335 = extract<63:56>(v2057)
  t336 = extract<55:48>(v2057)
  t337 = extract<47:40>(v2057)
  t338 = extract<39:32>(v2057)
  t339 = extract<31:24>(v2057)
  t340 = extract<23:16>(v2057)
  t341 = extract<15:8>(v2057)
  t342 = extract<63:56>(v3328)
  t343 = extract<55:48>(v3328)
  t344 = extract<47:40>(v3328)
  t345 = extract<39:32>(v3328)
  t346 = extract<31:24>(v3328)
  t347 = extract<23:16>(v3328)
  t348 = extract<15:8>(v3328)
  t349 = extract<63:56>(v3341)
  t350 = extract<55:48>(v3341)
  t351 = extract<47:40>(v3341)
  t352 = extract<39:32>(v3341)
  t353 = extract<31:24>(v3341)
  t354 = extract<23:16>(v3341)
  t355 = extract<15:8>(v3341)
  t356 = extract<63:56>(v3367)
  t357 = extract<55:48>(v3367)
  t358 = extract<47:40>(v3367)
  t359 = extract<39:32>(v3367)
  t360 = extract<31:24>(v3367)
  t361 = extract<23:16>(v3367)
  t362 = extract<15:8>(v3367)
  t363 = extract<63:56>(v3380)
  t364 = extract<55:48>(v3380)
  t365 = extract<47:40>(v3380)
  t366 = extract<39:32>(v3380)
  t367 = extract<31:24>(v3380)
  t368 = extract<23:16>(v3380)
  t369 = extract<15:8>(v3380)
  t370 = extract<63:56>(v3393)
  t371 = extract<55:48>(v3393)
  t372 = extract<47:40>(v3393)
  t373 = extract<39:32>(v3393)
  t374 = extract<31:24>(v3393)
  t375 = extract<23:16>(v3393)
  t376 = extract<15:8>(v3393)
  t377 = extract<63:56>(v3406)
  t378 = extract<55:48>(v3406)
  t379 = extract<47:40>(v3406)
  t380 = extract<39:32>(v3406)
  t381 = extract<31:24>(v3406)
  t382 = extract<23:16>(v3406)
  t383 = extract<15:8>(v3406)
  t384 = extract<63:56>(v3419)
  t385 = extract<55:48>(v3419)
  t386 = extract<47:40>(v3419)
  t387 = extract<39:32>(v3419)
  t388 = extract<31:24>(v3419)
  t389 = extract<23:16>(v3419)
  t390 = extract<15:8>(v3419)
  t391 = extract<63:56>(v3432)
  t392 = extract<55:48>(v3432)
  t393 = extract<47:40>(v3432)
  t394 = extract<39:32>(v3432)
  t395 = extract<31:24>(v3432)
  t396 = extract<23:16>(v3432)
  t397 = extract<15:8>(v3432)
  t398 = extract<63:56>(v3458)
  t399 = extract<55:48>(v3458)
  t400 = extract<47:40>(v3458)
  t401 = extract<39:32>(v3458)
  t402 = extract<31:24>(v3458)
  t403 = extract<23:16>(v3458)
  t404 = extract<15:8>(v3458)
  t405 = extract<63:56>(v3473)
  t406 = extract<55:48>(v3473)
  t407 = extract<47:40>(v3473)
  t408 = extract<39:32>(v3473)
  t409 = extract<31:24>(v3473)
  t410 = extract<23:16>(v3473)
  t411 = extract<15:8>(v3473)
  t412 = extract<63:56>(v3471)
  t413 = extract<55:48>(v3471)
  t414 = extract<47:40>(v3471)
  t415 = extract<39:32>(v3471)
  t416 = extract<31:24>(v3471)
  t417 = extract<23:16>(v3471)
  t418 = extract<15:8>(v3471)
  t419 = extract<63:56>(v3816)
  t420 = extract<55:48>(v3816)
  t421 = extract<47:40>(v3816)
  t422 = extract<39:32>(v3816)
  t423 = extract<31:24>(v3816)
  t424 = extract<23:16>(v3816)
  t425 = extract<15:8>(v3816)
  t426 = extract<63:56>(v3904)
  t427 = extract<55:48>(v3904)
  t428 = extract<47:40>(v3904)
  t429 = extract<39:32>(v3904)
  t430 = extract<31:24>(v3904)
  t431 = extract<23:16>(v3904)
  t432 = extract<15:8>(v3904)
  t433 = extract<31:0>(v4191)
  t434 = (v4198 << 0x5)
  t435 = extract<63:56>(v4247)
  t436 = extract<55:48>(v4247)
  t437 = extract<47:40>(v4247)
  t438 = extract<39:32>(v4247)
  t439 = extract<31:24>(v4247)
  t440 = extract<23:16>(v4247)
  t441 = extract<15:8>(v4247)
  t442 = extract<31:0>((v4265 + v4247))
  t443 = (extract<31:0>(v4265) & extract<31:0>(v4247))
  t444 = (v4272 - v4275)
  t445 = extract<63:56>(v4296)
  t446 = extract<55:48>(v4296)
  t447 = extract<47:40>(v4296)
  t448 = extract<39:32>(v4296)
  t449 = extract<31:24>(v4296)
  t450 = extract<23:16>(v4296)
  t451 = extract<15:8>(v4296)
  t452 = (v4316 - 0x40)
  t453 = (v4283 + zext<?>(v4325))
  t454 = (extract<31:0>(v4985) >> 0x12)
  t455 = (v5007 - v5136)
  t456 = (v5143 - v5136)
  t457 = extract<31:0>((v5316 + v5323))
  t458 = (extract<31:0>(v5316) & extract<31:0>(v5323))
  t459 = (v5325 - v5328)
  t460 = (v5347 - v4296)
  t461 = (v5336 + zext<?>(v5356))
  t462 = (v5347 - v5373)
  t463 = (v5362 - zext<?>(v5382))
  t464 = (v5397 - 0x48)
  t465 = (v5388 + zext<?>(v5406))
  t466 = extract<63:56>(v5474)
  t467 = extract<55:48>(v5474)
  t468 = extract<47:40>(v5474)
  t469 = extract<39:32>(v5474)
  t470 = extract<31:24>(v5474)
  t471 = extract<23:16>(v5474)
  t472 = extract<15:8>(v5474)
  t473 = extract<63:56>(v6220)
  t474 = extract<55:48>(v6220)
  t475 = extract<47:40>(v6220)
  t476 = extract<39:32>(v6220)
  t477 = extract<31:24>(v6220)
  t478 = extract<23:16>(v6220)
  t479 = extract<15:8>(v6220)
  t480 = extract<63:56>(v6302)
  t481 = extract<55:48>(v6302)
  t482 = extract<47:40>(v6302)
  t483 = extract<39:32>(v6302)
  t484 = extract<31:24>(v6302)
  t485 = extract<23:16>(v6302)
  t486 = extract<15:8>(v6302)
  t487 = extract<63:56>(v6342)
  t488 = extract<55:48>(v6342)
  t489 = extract<47:40>(v6342)
  t490 = extract<39:32>(v6342)
  t491 = extract<31:24>(v6342)
  t492 = extract<23:16>(v6342)
  t493 = extract<15:8>(v6342)
  t494 = extract<63:56>(v7092)
  t495 = extract<55:48>(v7092)
  t496 = extract<47:40>(v7092)
  t497 = extract<39:32>(v7092)
  t498 = extract<31:24>(v7092)
  t499 = extract<23:16>(v7092)
  t500 = extract<15:8>(v7092)
  t501 = extract<31:0>(v7400)
  t502 = (v7407 & 0x1ffff8)
  t503 = extract<31:0>(v7396)
  t504 = (v7418 >> 0xf)
  t505 = (v7421 & 0x7)
  t506 = extract<63:56>(v7636)
  t507 = extract<55:48>(v7636)
  t508 = extract<47:40>(v7636)
  t509 = extract<39:32>(v7636)
  t510 = extract<31:24>(v7636)
  t511 = extract<23:16>(v7636)
  t512 = extract<15:8>(v7636)
  t513 = (v7967 - v7498)
  t514 = ((0x600 + extract<31:0>(v7451)) + zext<?>(v7990))
  t515 = (v7967 - v8007)
  t516 = (v7998 - zext<?>(v8016))
  t517 = (0x600 & extract<31:0>(v7451))
  t518 = (v8022 - v8031)
  t519 = extract<63:56>(v8040)
  t520 = extract<55:48>(v8040)
  t521 = extract<47:40>(v8040)
  t522 = extract<39:32>(v8040)
  t523 = extract<31:24>(v8039)
  t524 = extract<23:16>(v8039)
  t525 = extract<15:8>(v8039)
  t526 = extract<63:56>(v8007)
  t527 = extract<55:48>(v8007)
  t528 = extract<47:40>(v8007)
  t529 = extract<39:32>(v8007)
  t530 = extract<31:24>(v8007)
  t531 = extract<23:16>(v8007)
  t532 = extract<15:8>(v8007)
  t533 = extract<31:0>((v8072 + (v8040 * 0x2)))
  t534 = (v8079 & 0xad5d92f)
  t535 = (v7974 - v8007)
  t536 = (v8039 + zext<?>(v8092))
  t537 = (v7974 - v8107)
  t538 = (v8098 - (v8082 + zext<?>(v8116)))
  t539 = (v8122 + 0xd6aec97)
  t540 = extract<63:56>(v8454)
  t541 = extract<55:48>(v8454)
  t542 = extract<47:40>(v8454)
  t543 = extract<39:32>(v8454)
  t544 = extract<31:24>(v8454)
  t545 = extract<23:16>(v8454)
  t546 = extract<15:8>(v8454)
  t547 = extract<63:56>(v7899)
  t548 = extract<55:48>(v7899)
  t549 = extract<47:40>(v7899)
  t550 = extract<39:32>(v7899)
  t551 = extract<31:24>(v7899)
  t552 = extract<23:16>(v7899)
  t553 = extract<15:8>(v7899)
  t554 = extract<63:56>(v8257)
  t555 = extract<55:48>(v8257)
  t556 = extract<47:40>(v8257)
  t557 = extract<39:32>(v8257)
  t558 = extract<31:24>(v8257)
  t559 = extract<23:16>(v8257)
  t560 = extract<15:8>(v8257)
  t561 = ((((v8437 == 0) ? 0x1 : 0x0) | 0x1) & 0xb1)
  t562 = zext<?>(v8516)
  t563 = extract<63:56>(v8547)
  t564 = extract<55:48>(v8547)
  t565 = extract<47:40>(v8547)
  t566 = extract<39:32>(v8547)
  t567 = extract<31:24>(v8547)
  t568 = extract<23:16>(v8547)
  t569 = extract<15:8>(v8547)
  t570 = extract<63:56>(v8978)
  t571 = extract<55:48>(v8978)
  t572 = extract<47:40>(v8978)
  t573 = extract<39:32>(v8978)
  t574 = extract<31:24>(v8978)
  t575 = extract<23:16>(v8978)
  t576 = extract<15:8>(v8978)
  t577 = extract<63:56>(v8993)
  t578 = extract<55:48>(v8993)
  t579 = extract<47:40>(v8993)
  t580 = extract<39:32>(v8993)
  t581 = extract<31:24>(v8993)
  t582 = extract<23:16>(v8993)
  t583 = extract<15:8>(v8993)
  t584 = extract<63:56>(v9049)
  t585 = extract<55:48>(v9049)
  t586 = extract<47:40>(v9049)
  t587 = extract<39:32>(v9049)
  t588 = extract<31:24>(v9049)
  t589 = extract<23:16>(v9049)
  t590 = extract<15:8>(v9049)
  t591 = extract<63:56>(v9106)
  t592 = extract<55:48>(v9106)
  t593 = extract<47:40>(v9106)
  t594 = extract<39:32>(v9106)
  t595 = extract<31:24>(v9106)
  t596 = extract<23:16>(v9106)
  t597 = extract<15:8>(v9106)
  t598 = extract<63:56>(v9504)
  t599 = extract<55:48>(v9504)
  t600 = extract<47:40>(v9504)
  t601 = extract<39:32>(v9504)
  t602 = extract<31:24>(v9504)
  t603 = extract<23:16>(v9504)
  t604 = extract<15:8>(v9504)
  t605 = extract<63:56>(v9569)
  t606 = extract<55:48>(v9569)
  t607 = extract<47:40>(v9569)
  t608 = extract<39:32>(v9569)
  t609 = extract<31:24>(v9569)
  t610 = extract<23:16>(v9569)
  t611 = extract<15:8>(v9569)
  t612 = extract<63:56>(v9604)
  t613 = extract<55:48>(v9604)
  t614 = extract<47:40>(v9604)
  t615 = extract<39:32>(v9604)
  t616 = extract<31:24>(v9604)
  t617 = extract<23:16>(v9604)
  t618 = extract<15:8>(v9604)
  t619 = extract<63:56>(v9871)
  t620 = extract<55:48>(v9871)
  t621 = extract<47:40>(v9871)
  t622 = extract<39:32>(v9871)
  t623 = extract<31:24>(v9871)
  t624 = extract<23:16>(v9871)
  t625 = extract<15:8>(v9871)
  t626 = extract<63:56>(v10056)
  t627 = extract<55:48>(v10056)
  t628 = extract<47:40>(v10056)
  t629 = extract<39:32>(v10056)
  t630 = extract<31:24>(v10056)
  t631 = extract<23:16>(v10056)
  t632 = extract<15:8>(v10056)
  t633 = extract<63:56>(v10070)
  t634 = extract<55:48>(v10070)
  t635 = extract<47:40>(v10070)
  t636 = extract<39:32>(v10070)
  t637 = extract<31:24>(v10070)
  t638 = extract<23:16>(v10070)
  t639 = extract<15:8>(v10070)
  t640 = extract<63:56>(v10076)
  t641 = extract<55:48>(v10076)
  t642 = extract<47:40>(v10076)
  t643 = extract<39:32>(v10076)
  t644 = extract<31:24>(v10076)
  t645 = extract<23:16>(v10076)
  t646 = extract<15:8>(v10076)
  t647 = extract<63:56>(v10034)
  t648 = extract<55:48>(v10034)
  t649 = extract<47:40>(v10034)
  t650 = extract<39:32>(v10034)
  t651 = extract<31:24>(v10034)
  t652 = extract<23:16>(v10034)
  t653 = extract<15:8>(v10034)
  t654 = extract<63:56>(v10068)
  t655 = extract<55:48>(v10068)
  t656 = extract<47:40>(v10068)
  t657 = extract<39:32>(v10068)
  t658 = extract<31:24>(v10068)
  t659 = extract<23:16>(v10068)
  t660 = extract<15:8>(v10068)
  t661 = extract<7:0>(v10343)
  t662 = (0x2 * extract<7:0>(v10343))
  t663 = (0x3 * extract<7:0>(v10343))
  t664 = (0x4 * extract<7:0>(v10343))
  t665 = (0x5 * extract<7:0>(v10343))
  t666 = (0x6 * extract<7:0>(v10343))
  t667 = (0x7 * extract<7:0>(v10343))
  t668 = (0x8 * extract<7:0>(v10343))
  t669 = (0x9 * extract<7:0>(v10343))
  t670 = (0xa * extract<7:0>(v10343))
  t671 = (0xb * extract<7:0>(v10343))
  t672 = (0xc * extract<7:0>(v10343))
  t673 = (0xd * extract<7:0>(v10343))
  t674 = (0xe * extract<7:0>(v10343))
  t675 = (0xf * extract<7:0>(v10343))
  t676 = (0x10 * extract<7:0>(v10343))
  t677 = (0x11 * extract<7:0>(v10343))
  t678 = (0x12 * extract<7:0>(v10343))
  t679 = (0x13 * extract<7:0>(v10343))
  t680 = (0x14 * extract<7:0>(v10343))
  t681 = (0x15 * extract<7:0>(v10343))
  t682 = (0x16 * extract<7:0>(v10343))
  t683 = (0x17 * extract<7:0>(v10343))
  t684 = (0x18 * extract<7:0>(v10343))
  t685 = (0x19 * extract<7:0>(v10343))
  t686 = (0x1a * extract<7:0>(v10343))
  t687 = (0x1b * extract<7:0>(v10343))
  t688 = (0x1c * extract<7:0>(v10343))
  t689 = (0x1d * extract<7:0>(v10343))
  t690 = (0x1e * extract<7:0>(v10343))
  t691 = (0x1f * extract<7:0>(v10343))
  t692 = (0x20 * extract<7:0>(v10343))
  t693 = (0x21 * extract<7:0>(v10343))
  t694 = (0x22 * extract<7:0>(v10343))
  t695 = (0x23 * extract<7:0>(v10343))
  t696 = (0x24 * extract<7:0>(v10343))
  t697 = (0x25 * extract<7:0>(v10343))
  t698 = (0x26 * extract<7:0>(v10343))
  t699 = (0x27 * extract<7:0>(v10343))
  t700 = (0x28 * extract<7:0>(v10343))
  t701 = (0x29 * extract<7:0>(v10343))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e9d290: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180baa50a: mov rbp, rsp
    rbp = v2783;

    // 0x180baa514: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180baa523: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180baa532: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x180baa56d: mov rsi, rcx
    rsi = v2870;

    // 0x180baa570: mov rbx, rcx
    rbx = v2870;

    // 0x180baa573: xor rsi, rdx
    rsi = v2872;

    // 0x180baa57a: mov rcx, rsi
    rcx = v2885;

    // 0x180baa581: mov rdi, rsi
    rdi = v2885;

    // 0x180baa58e: mov r9, rdi
    r9 = v2914;

    // 0x180baa59b: mov r8, rbx
    r8 = v2876;

    // 0x180baa59e: mov r14, rbx
    r14 = v2876;

    // 0x180baa5a1: xor r8, rdi
    r8 = v2923;

    // 0x180baa5a8: mov rcx, r8
    rcx = v2936;

    // 0x180baa5af: mov rsi, r8
    rsi = v2936;

    // 0x180baa5c7: mov rbx, r9
    rbx = v2965;

    // 0x180baa5d4: mov r8, r14
    r8 = v2927;

    // 0x180baa5db: xor r8, rdi
    r8 = v2989;

    // 0x180baa5e2: mov rcx, r8
    rcx = v3011;

    // 0x180baa5e9: mov r9, r8
    r9 = v3011;

    // 0x180baa625: mov r8, r14
    r8 = v2927;

    // 0x180baa628: xor r8, rdi
    r8 = v3087;

    // 0x180baa62f: mov rcx, r8
    rcx = v3098;

    // 0x180baa636: mov r9, r8
    r9 = v3098;

    // 0x180baa672: or rsi, rdx
    rsi = v3042;

    // 0x180baa689: imul rax, rdi
    rax = v2862;

    // 0x180baa6b0: mov rsi, rdx
    rsi = v3268;

    // 0x180baa6be: mov rdx, r8
    rdx = v3283;

    // 0x180baa6ce: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180baa6d9: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180baa6e2: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180baa6eb: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180baa6f7: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180baa703: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180baa70f: mov r15, qword ptr [r12 + 0xa0]
    r15 = v2055;

    // 0x180baa71e: mov r14, qword ptr [r12 + 0xb8]
    r14 = v2054;

    // 0x180baa72d: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180baa739: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180baa757: mov r11, qword ptr [r12 + 0x120]
    r11 = v2058;

    // 0x180baa766: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180baa76e: mov r13, qword ptr [r12 + 0x178]
    r13 = v2057;

    // 0x180baa77d: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x180baa7c1: mov rbx, qword ptr [rbp - 0x120]
    rbx = v2805;

    // 0x180baa7c8: mov rdi, rbx
    rdi = v3561;

    // 0x180baa883: mov rsi, rax
    rsi = v3559;

    // 0x180baa8ab: mov rax, qword ptr [rbp - 0x48]
    rax = v3328;

    // 0x180baa8f9: mov rax, rsi
    rax = v3772;

    // 0x180baa8fc: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3432;

    // 0x180baa954: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3354;

    // 0x180baa99a: mov r9, rax
    r9 = v3902;

    // 0x180baa9ed: mov r11, r10
    r11 = v2831;

    // 0x180baaa0c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3380;

    // 0x180baaa10: mov r13, rcx
    r13 = v4187;

    // 0x180baaa13: and r13, rdx
    r13 = t1;

    // 0x180baaa16: mov eax, r13d
    rax = t2;

    // 0x180baaa19: shl eax, 5
    rax = t3;

    // 0x180baaa1c: mov r15, rcx
    r15 = v4187;

    // 0x180baaa1f: mov r10, rcx
    r10 = v4187;

    // 0x180baaa22: shr r15, 0x12
    r15 = t4;

    // 0x180baaa26: and r15, rdx
    r15 = t5;

    // 0x180baaa29: mov rcx, r15
    rcx = v4220;

    // 0x180baaa2c: shl rcx, 0x17
    rcx = t6;

    // 0x180baaa30: or rcx, rax
    rcx = t7;

    // 0x180baaa33: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3341;

    // 0x180baaa37: mov rsi, rdx
    rsi = v4243;

    // 0x180baaa3a: shr rsi, 0x25
    rsi = t8;

    // 0x180baaa45: shr rcx, 1
    rcx = t9;

    // 0x180baaa48: lea eax, [rcx + rsi]
    rax = t10;

    // 0x180baaa4b: and ecx, esi
    rcx = t11;

    // 0x180baaa4d: sub eax, ecx
    rax = t12;

    // 0x180baaa59: mov rcx, rdx
    rcx = v4243;

    // 0x180baaa5c: and rcx, rsi
    rcx = t13;

    // 0x180baaa63: lea rcx, [rdx + 0x40]
    rcx = t14;

    // 0x180baaa67: and rcx, rsi
    rcx = t15;

    // 0x180baaa6e: adc eax, 0
    rax = t16;

    // 0x180baaa71: shl rax, 0x25
    rax = t17;

    // 0x180baaa75: sub rcx, r8
    rcx = t18;

    // 0x180baaa78: add rcx, rax
    rcx = t19;

    // 0x180baaa84: mov r9, r8
    r9 = v3283;

    // 0x180baaa91: mov rdx, rcx
    rdx = v4367;

    // 0x180baaa94: mov r8, rcx
    r8 = v4367;

    // 0x180baaa9e: mov rcx, rdx
    rcx = v4384;

    // 0x180baaaa5: mov rsi, rdx
    rsi = v4384;

    // 0x180baaab6: mov rdi, rsi
    rdi = v4420;

    // 0x180baaac3: mov rdx, r8
    rdx = v4375;

    // 0x180baaacd: mov rcx, rdx
    rcx = v4437;

    // 0x180baaad4: mov rsi, rdx
    rsi = v4437;

    // 0x180baaaf6: mov r9, rdi
    r9 = v4424;

    // 0x180baab23: mov rdx, r8
    rdx = v4375;

    // 0x180baab2d: mov rcx, rdx
    rcx = v4559;

    // 0x180baab34: mov rsi, rdx
    rsi = v4559;

    // 0x180baab71: mov rsi, r8
    rsi = v4375;

    // 0x180baab7b: mov rcx, rsi
    rcx = v4667;

    // 0x180baab82: mov rdi, rsi
    rdi = v4667;

    // 0x180baabc6: mov rdi, r8
    rdi = v4375;

    // 0x180baabcd: mov rdx, r8
    rdx = v4375;

    // 0x180baabd7: mov rcx, rdx
    rcx = v4798;

    // 0x180baabde: mov rsi, rdx
    rsi = v4798;

    // 0x180baabfc: mov rcx, rdi
    rcx = v4843;

    // 0x180baac03: mov r8, rdi
    r8 = v4843;

    // 0x180baac4c: mov r8, rdx
    r8 = v4916;

    // 0x180baac52: mov r11, r8
    r11 = v4954;

    // 0x180baac64: mov r12, r10
    r12 = v4211;

    // 0x180baac67: shr r12, 0x24
    r12 = t20;

    // 0x180baac6b: mov r10, r12
    r10 = v4985;

    // 0x180baac6e: and r10, rax
    r10 = t21;

    // 0x180baac71: imul r10, r11
    r10 = t22;

    // 0x180baac75: mov rcx, r11
    rcx = v4965;

    // 0x180baac78: imul r11, r13
    r11 = t23;

    // 0x180baac7c: imul rcx, r15
    rcx = t24;

    // 0x180baac80: mov rdx, rcx
    rdx = v5011;

    // 0x180baac83: shl rdx, 0x12
    rdx = t25;

    // 0x180baac87: mov rdi, r8
    rdi = v4954;

    // 0x180baac91: mov r9, rdi
    r9 = v5033;

    // 0x180baac94: imul r9, r13
    r9 = t26;

    // 0x180baac98: mov rax, r9
    rax = v5042;

    // 0x180baac9b: shl rax, 0x12
    rax = t27;

    // 0x180baac9f: add rax, r11
    rax = t28;

    // 0x180baaca2: mov rbx, rax
    rbx = v5055;

    // 0x180baaca5: add rax, rdx
    rax = t29;

    // 0x180baaca8: mov r14, rdi
    r14 = v5033;

    // 0x180baacab: imul rdi, r12
    rdi = t30;

    // 0x180baacaf: shr r12d, 0x12
    r12 = t31;

    // 0x180baacb3: imul r12, r8
    r12 = t32;

    // 0x180baacb7: mov rdx, r8
    rdx = v4954;

    // 0x180baacbe: mov rsi, rdx
    rsi = v5093;

    // 0x180baacca: imul rsi, r13
    rsi = t33;

    // 0x180baacce: imul r14, r15
    r14 = t34;

    // 0x180baacd2: mov r8, rdx
    r8 = v5093;

    // 0x180baacd5: imul r8, r15
    r8 = t35;

    // 0x180baaceb: and rbx, r13
    rbx = t36;

    // 0x180baacee: and rax, r13
    rax = t37;

    // 0x180baacf1: shr r9, 0x12
    r9 = t38;

    // 0x180baacf5: shr rcx, 0x12
    rcx = t39;

    // 0x180baacfc: imul rdx, qword ptr [rbp - 0x40]
    rdx = t40;

    // 0x180baad07: seta r13b
    r13 = t41;

    // 0x180baad0b: add r8, r12
    r8 = t42;

    // 0x180baad0e: add r8, rdi
    r8 = t43;

    // 0x180baad11: add r8, rdx
    r8 = t44;

    // 0x180baad14: add r10, r14
    r10 = t45;

    // 0x180baad17: add r10, r9
    r10 = t46;

    // 0x180baad1a: add rcx, rsi
    rcx = t47;

    // 0x180baad1d: add rcx, r10
    rcx = t48;

    // 0x180baad20: shl r8, 0x12
    r8 = t49;

    // 0x180baad27: adc rcx, r13
    rcx = t50;

    // 0x180baad2a: add rcx, r8
    rcx = t51;

    // 0x180baad2d: mov rdx, rcx
    rdx = v5271;

    // 0x180baad30: shl rdx, 0x24
    rdx = t52;

    // 0x180baad34: or rdx, rax
    rdx = t53;

    // 0x180baad37: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3341;

    // 0x180baad3b: lea rax, [rdx + rsi]
    rax = t54;

    // 0x180baad3f: and rdx, rsi
    rdx = t55;

    // 0x180baad42: mov rsi, rax
    rsi = v5297;

    // 0x180baad45: sub rax, rdx
    rax = t56;

    // 0x180baad48: shr rcx, 1
    rcx = t57;

    // 0x180baad4b: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4247;

    // 0x180baad52: lea edi, [rcx + rdx]
    rdi = t58;

    // 0x180baad55: and ecx, edx
    rcx = t59;

    // 0x180baad57: sub edi, ecx
    rdi = t60;

    // 0x180baad63: and rsi, rdx
    rsi = t61;

    // 0x180baad6a: adc edi, 0
    rdi = t62;

    // 0x180baad6d: lea rcx, [rax + 0x48]
    rcx = t63;

    // 0x180baad71: and rax, rdx
    rax = t64;

    // 0x180baad77: sbb edi, 0
    rdi = t65;

    // 0x180baad7a: and rcx, rdx
    rcx = t66;

    // 0x180baad81: mov edx, edi
    rdx = t65;

    // 0x180baad83: adc edx, 0
    rdx = t67;

    // 0x180baad86: shl rdx, 0x25
    rdx = t68;

    // 0x180baad91: sub rcx, rbx
    rcx = t69;

    // 0x180baad94: add rcx, rdx
    rcx = t70;

    // 0x180baad9b: add rcx, qword ptr [rbp - 0x80]
    rcx = v4479;

    // 0x180baad9f: shl rdi, 0x25
    rdi = t71;

    // 0x180baada3: or rdi, rax
    rdi = t72;

    // 0x180baada6: mov r8, rdi
    r8 = v5467;

    // 0x180baada9: mov r15, qword ptr [rbp - 0xc0]
    r15 = v4063;

    // 0x180baadc9: mov rdx, rcx
    rdx = v5484;

    // 0x180baadcc: mov rdi, rcx
    rdi = v5484;

    // 0x180baadd6: mov rcx, rdx
    rcx = v5499;

    // 0x180baaddd: mov rsi, rdx
    rsi = v5499;

    // 0x180baadea: mov r9, rsi
    r9 = v5528;

    // 0x180baadf7: mov rsi, rdi
    rsi = v5490;

    // 0x180baadfa: mov r10, rdi
    r10 = v5490;

    // 0x180baae04: mov rcx, rsi
    rcx = v5550;

    // 0x180baae0b: mov rdi, rsi
    rdi = v5550;

    // 0x180baae15: mov rcx, r9
    rcx = v5535;

    // 0x180baae23: mov rax, r8
    rax = v5474;

    // 0x180baae26: mov r9, r8
    r9 = v5474;

    // 0x180baae30: sub rax, r11
    rax = t73;

    // 0x180baae33: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4641;

    // 0x180baae41: mov r11, rcx
    r11 = v5581;

    // 0x180baae6a: mov rdi, r10
    rdi = v5541;

    // 0x180baae7b: mov rcx, rdi
    rcx = v5687;

    // 0x180baae82: mov r8, rdi
    r8 = v5687;

    // 0x180baaeb0: mov r12, rsi
    r12 = v5762;

    // 0x180baaec1: mov rdi, r10
    rdi = v5541;

    // 0x180baaecb: mov rcx, rdi
    rcx = v5788;

    // 0x180baaed2: mov r8, rdi
    r8 = v5788;

    // 0x180baaf0d: or rdx, qword ptr [rbp - 0x88]
    rdx = v5621;

    // 0x180baaf14: or rdx, rcx
    rdx = v5874;

    // 0x180baaf17: mov r10, rbx
    r10 = v5430;

    // 0x180baaf1a: sub r10, r9
    r10 = t74;

    // 0x180baaf27: mov r8, qword ptr [rbp - 0x60]
    r8 = v2927;

    // 0x180baaf2b: xor r8, rsi
    r8 = v5898;

    // 0x180baaf32: mov rcx, r8
    rcx = v5909;

    // 0x180baaf39: mov rdi, r8
    rdi = v5909;

    // 0x180baaf43: mov rcx, r10
    rcx = v5890;

    // 0x180baaf46: imul rcx, rdx
    rcx = v5938;

    // 0x180baaf4a: add rcx, rax
    rcx = t75;

    // 0x180baaf4d: mov r12, rcx
    r12 = v5944;

    // 0x180baaf68: mov rcx, rdi
    rcx = v5965;

    // 0x180baaf72: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3215;

    // 0x180baaf79: imul rax, rdx
    rax = v5974;

    // 0x180baaf8d: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3499;

    // 0x180baaf9f: mov r10, rcx
    r10 = v6035;

    // 0x180baafb0: mov r9, qword ptr [rbp - 0x20]
    r9 = v3419;

    // 0x180baafb4: mov r8, r9
    r8 = v6057;

    // 0x180baafb7: xor r8, rdi
    r8 = t76;

    // 0x180baafba: imul r8, rdi
    r8 = t77;

    // 0x180baafbe: mov rcx, r8
    rcx = v6068;

    // 0x180baafc1: shr rcx, 0x3c
    rcx = t78;

    // 0x180baafc5: mov rdx, r8
    rdx = v6068;

    // 0x180baafc8: shr rdx, 0x20
    rdx = t79;

    // 0x180baafcc: shr rdx, cl
    rdx = t80;

    // 0x180baafd3: add r14, rax
    r14 = v5997;

    // 0x180baafd6: xor rdx, r8
    rdx = t81;

    // 0x180baafd9: imul rdx, rdi
    rdx = t82;

    // 0x180baafe7: mov r8, r9
    r8 = v6057;

    // 0x180baafea: xor r8, rdi
    r8 = t83;

    // 0x180baafed: imul r8, rdi
    r8 = t84;

    // 0x180baaff1: mov rcx, r8
    rcx = v6131;

    // 0x180baaff4: shr rcx, 0x3c
    rcx = t85;

    // 0x180baaff8: mov rax, r8
    rax = v6131;

    // 0x180baaffb: shr rax, 0x20
    rax = t86;

    // 0x180baafff: shr rax, cl
    rax = t87;

    // 0x180bab002: xor rax, r8
    rax = t88;

    // 0x180bab005: imul rax, rdi
    rax = t89;

    // 0x180bab009: xor rdx, rax
    rdx = t90;

    // 0x180bab016: mov r10, r9
    r10 = v6057;

    // 0x180bab019: xor r9, r8
    r9 = t91;

    // 0x180bab01c: imul r9, r8
    r9 = t92;

    // 0x180bab020: mov rcx, r9
    rcx = v6189;

    // 0x180bab023: shr rcx, 0x3c
    rcx = t93;

    // 0x180bab027: mov rdi, r9
    rdi = v6189;

    // 0x180bab02a: shr rdi, 0x20
    rdi = t94;

    // 0x180bab02e: shr rdi, cl
    rdi = t95;

    // 0x180bab03b: xor rcx, rdx
    rcx = t96;

    // 0x180bab03e: mov rsi, rcx
    rsi = v6220;

    // 0x180bab048: xor rdi, r9
    rdi = t97;

    // 0x180bab04b: imul rdi, r8
    rdi = t98;

    // 0x180bab04f: xor rdi, rax
    rdi = t99;

    // 0x180bab05c: mov r8, r10
    r8 = v6180;

    // 0x180bab05f: mov rbx, r10
    rbx = v6180;

    // 0x180bab062: xor r8, rdx
    r8 = t100;

    // 0x180bab065: imul r8, rdx
    r8 = t101;

    // 0x180bab069: mov rcx, r8
    rcx = v6271;

    // 0x180bab06c: shr rcx, 0x3c
    rcx = t102;

    // 0x180bab070: mov r9, r8
    r9 = v6271;

    // 0x180bab073: shr r9, 0x20
    r9 = t103;

    // 0x180bab077: shr r9, cl
    r9 = t104;

    // 0x180bab084: xor rcx, rdi
    rcx = t105;

    // 0x180bab087: mov r11, rcx
    r11 = v6302;

    // 0x180bab091: xor r9, r8
    r9 = t106;

    // 0x180bab094: imul r9, rdx
    r9 = t107;

    // 0x180bab098: xor r9, rax
    r9 = t108;

    // 0x180bab0a5: xor rcx, r9
    rcx = t109;

    // 0x180bab0a8: mov r8, rcx
    r8 = v6342;

    // 0x180bab0b2: mov rdi, r15
    rdi = v5476;

    // 0x180bab0c0: mov r10, qword ptr [rbp - 0xf8]
    r10 = v2831;

    // 0x180bab0ca: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3268;

    // 0x180bab0e8: mov r12, r9
    r12 = v6413;

    // 0x180bab0eb: mov rcx, r11
    rcx = v6309;

    // 0x180bab0ee: or rcx, rsi
    rcx = t110;

    // 0x180bab0f1: or rcx, r8
    rcx = t111;

    // 0x180bab0f9: sete cl
    rcx = t112;

    // 0x180bab0fe: mov r15, rcx
    r15 = v6439;

    // 0x180bab10f: mov r9, rbx
    r9 = v6262;

    // 0x180bab112: xor r9, r8
    r9 = t113;

    // 0x180bab115: imul r9, r8
    r9 = t114;

    // 0x180bab119: mov rcx, r9
    rcx = v6470;

    // 0x180bab11c: shr rcx, 0x3c
    rcx = t115;

    // 0x180bab120: mov rdx, r9
    rdx = v6470;

    // 0x180bab123: shr rdx, 0x20
    rdx = t116;

    // 0x180bab127: shr rdx, cl
    rdx = t117;

    // 0x180bab12a: xor rdx, r9
    rdx = t118;

    // 0x180bab12d: imul rdx, r8
    rdx = t119;

    // 0x180bab131: xor rdx, rax
    rdx = t120;

    // 0x180bab134: lea r8, [r14 + r12]
    r8 = v6101;

    // 0x180bab138: sub rdx, r8
    rdx = t121;

    // 0x180bab145: mov rax, qword ptr [rbp - 0x68]
    rax = v4375;

    // 0x180bab150: mov rcx, rax
    rcx = v6538;

    // 0x180bab157: mov r11, rax
    r11 = v6538;

    // 0x180bab16b: add rsi, rdx
    rsi = t122;

    // 0x180bab181: add r12, rsi
    r12 = v6606;

    // 0x180bab18b: add rsi, r8
    rsi = v6517;

    // 0x180bab190: mov rax, rdi
    rax = v6362;

    // 0x180bab196: lea rdx, [r12 + r14]
    rdx = v6101;

    // 0x180bab1af: add rsi, rdx
    rsi = v6629;

    // 0x180bab1b2: mov r8, r11
    r8 = v6588;

    // 0x180bab1c2: mov r13, qword ptr [rbp - 0x40]
    r13 = v3380;

    // 0x180bab1c6: mov rbx, r13
    rbx = v6706;

    // 0x180bab1c9: xor rbx, r11
    rbx = t123;

    // 0x180bab1cc: imul rbx, r11
    rbx = t124;

    // 0x180bab1d0: mov rcx, rbx
    rcx = v6717;

    // 0x180bab1d3: shr rcx, 0x3c
    rcx = t125;

    // 0x180bab1d7: mov r10, rbx
    r10 = v6717;

    // 0x180bab1da: shr r10, 0x20
    r10 = t126;

    // 0x180bab1de: shr r10, cl
    r10 = t127;

    // 0x180bab1ee: xor r10, rbx
    r10 = t128;

    // 0x180bab1f1: imul r10, r11
    r10 = t129;

    // 0x180bab1ff: mov r11, r13
    r11 = v6706;

    // 0x180bab202: xor r11, r8
    r11 = t130;

    // 0x180bab205: imul r11, r8
    r11 = t131;

    // 0x180bab209: mov rcx, r11
    rcx = v6778;

    // 0x180bab20c: shr rcx, 0x3c
    rcx = t132;

    // 0x180bab210: mov rbx, r11
    rbx = v6778;

    // 0x180bab213: shr rbx, 0x20
    rbx = t133;

    // 0x180bab217: shr rbx, cl
    rbx = t134;

    // 0x180bab21a: xor rbx, r11
    rbx = t135;

    // 0x180bab21d: imul rbx, r8
    rbx = t136;

    // 0x180bab221: xor rbx, r10
    rbx = t137;

    // 0x180bab22e: mov r11, r13
    r11 = v6706;

    // 0x180bab231: xor r11, r8
    r11 = t138;

    // 0x180bab234: imul r11, r8
    r11 = t139;

    // 0x180bab238: mov rcx, r11
    rcx = v6836;

    // 0x180bab23b: shr rcx, 0x3c
    rcx = t140;

    // 0x180bab23f: mov r12, r11
    r12 = v6836;

    // 0x180bab242: shr r12, 0x20
    r12 = t141;

    // 0x180bab246: shr r12, cl
    r12 = t142;

    // 0x180bab253: xor rcx, rbx
    rcx = t143;

    // 0x180bab256: xor r12, r11
    r12 = t144;

    // 0x180bab259: imul r12, r8
    r12 = t145;

    // 0x180bab25d: xor r12, r10
    r12 = t146;

    // 0x180bab26a: xor r8, r12
    r8 = t147;

    // 0x180bab26d: or r8, rcx
    r8 = t148;

    // 0x180bab27a: mov rbx, r13
    rbx = v6706;

    // 0x180bab27d: xor rbx, r11
    rbx = t149;

    // 0x180bab280: imul rbx, r11
    rbx = t150;

    // 0x180bab284: mov rcx, rbx
    rcx = v6919;

    // 0x180bab287: shr rcx, 0x3c
    rcx = t151;

    // 0x180bab28b: mov r12, rbx
    r12 = v6919;

    // 0x180bab28e: shr r12, 0x20
    r12 = t152;

    // 0x180bab292: shr r12, cl
    r12 = t153;

    // 0x180bab295: xor r12, rbx
    r12 = t154;

    // 0x180bab298: imul r12, r11
    r12 = t155;

    // 0x180bab29c: xor r12, r10
    r12 = t156;

    // 0x180bab2a9: xor rcx, r12
    rcx = t157;

    // 0x180bab2ac: mov r12, rax
    r12 = v6639;

    // 0x180bab2cb: or rcx, r8
    rcx = t158;

    // 0x180bab2d5: mov rcx, qword ptr [rbp - 0x148]
    rcx = v6364;

    // 0x180bab2e0: sete r11b
    r11 = t159;

    // 0x180bab2ee: xor r13, rdx
    r13 = t160;

    // 0x180bab2f1: imul r13, rdx
    r13 = t161;

    // 0x180bab2f5: mov rcx, r13
    rcx = v7043;

    // 0x180bab2f8: shr rcx, 0x3c
    rcx = t162;

    // 0x180bab2fc: mov rbx, r13
    rbx = v7043;

    // 0x180bab2ff: shr rbx, 0x20
    rbx = t163;

    // 0x180bab303: shr rbx, cl
    rbx = t164;

    // 0x180bab309: mov r12, r11
    r12 = v7072;

    // 0x180bab30c: xor rbx, r13
    rbx = t165;

    // 0x180bab30f: imul rbx, rdx
    rbx = t166;

    // 0x180bab313: xor rbx, r10
    rbx = t167;

    // 0x180bab31d: sub rbx, rsi
    rbx = t168;

    // 0x180bab320: sub rbx, rdi
    rbx = v7110;

    // 0x180bab32d: add r10, rbx
    r10 = t169;

    // 0x180bab339: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5762;

    // 0x180bab345: mov rax, rcx
    rax = v7154;

    // 0x180bab352: mov rbx, qword ptr [rbp - 0x90]
    rbx = v5541;

    // 0x180bab360: mov rcx, rbx
    rcx = v7174;

    // 0x180bab367: mov r15, rbx
    r15 = v7174;

    // 0x180bab374: mov rdx, rax
    rdx = v7203;

    // 0x180bab385: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4916;

    // 0x180bab38c: mov rax, qword ptr [rbp - 0x60]
    rax = v6588;

    // 0x180bab39a: mov rcx, rax
    rcx = v7238;

    // 0x180bab3a4: mov r11, r12
    r11 = v7079;

    // 0x180bab3ab: sub rcx, rdi
    rcx = v7259;

    // 0x180bab3ae: sub rcx, r10
    rcx = v7284;

    // 0x180bab3c5: add r14, qword ptr [rbp - 0x150]
    r14 = v7310;

    // 0x180bab3cc: add r14, qword ptr [rbp - 0x140]
    r14 = v7318;

    // 0x180bab3d3: add r14, rdi
    r14 = v7326;

    // 0x180bab3d6: add r14, r10
    r14 = v7334;

    // 0x180bab3ea: mov r15, rdx
    r15 = v7210;

    // 0x180bab3f1: add rcx, rax
    rcx = v7352;

    // 0x180bab3f8: mov r12, qword ptr [rbp - 0x48]
    r12 = v3328;

    // 0x180bab3fc: mov rax, r12
    rax = v7396;

    // 0x180bab3ff: shr rax, 0xf
    rax = t170;

    // 0x180bab403: mov ecx, eax
    rcx = t171;

    // 0x180bab405: and ecx, 0x1ffff8
    rcx = t172;

    // 0x180bab40b: mov edx, r12d
    rdx = t173;

    // 0x180bab40e: shr edx, 0xf
    rdx = t174;

    // 0x180bab411: and edx, 7
    rdx = t175;

    // 0x180bab414: or rdx, rcx
    rdx = t176;

    // 0x180bab417: and rax, 0xffffffffffe00000
    rax = t177;

    // 0x180bab41d: or rax, rdx
    rax = t178;

    // 0x180bab420: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6439;

    // 0x180bab424: or rsi, qword ptr [rbp - 0x158]
    rsi = v6385;

    // 0x180bab42f: mov rdi, r12
    rdi = v7396;

    // 0x180bab432: shl rdi, 0x15
    rdi = t179;

    // 0x180bab436: mov rcx, rax
    rcx = v7451;

    // 0x180bab439: shl rcx, 0x24
    rcx = t180;

    // 0x180bab447: and rdx, rdi
    rdx = t181;

    // 0x180bab44a: or rcx, rdx
    rcx = t182;

    // 0x180bab44d: sub r12, rcx
    r12 = t183;

    // 0x180bab450: mov r9, qword ptr [rbp - 0x38]
    r9 = v6658;

    // 0x180bab454: or r9, qword ptr [rbp - 0x118]
    r9 = v3162;

    // 0x180bab45b: or r9, qword ptr [rbp - 0x50]
    r9 = v3202;

    // 0x180bab45f: or r9, rsi
    r9 = v7460;

    // 0x180bab462: or r9, qword ptr [rbp - 0x80]
    r9 = v6035;

    // 0x180bab46a: mov rsi, r9
    rsi = v7543;

    // 0x180bab471: mov r9, qword ptr [rbp - 0x20]
    r9 = v3419;

    // 0x180bab475: sub r9, rcx
    r9 = t184;

    // 0x180bab478: add rcx, rsi
    rcx = v7505;

    // 0x180bab47b: sub r9, rsi
    r9 = v7569;

    // 0x180bab47e: sub r12, rsi
    r12 = v7512;

    // 0x180bab481: mov r13, qword ptr [rbp - 0x68]
    r13 = v6990;

    // 0x180bab489: add rcx, r9
    rcx = v7577;

    // 0x180bab48c: mov rbx, r12
    rbx = v7593;

    // 0x180bab48f: sub rbx, r9
    rbx = v7615;

    // 0x180bab492: or r15, r11
    r15 = v7271;

    // 0x180bab499: add rbx, rcx
    rbx = v7607;

    // 0x180bab4aa: mov r9, r8
    r9 = v7030;

    // 0x180bab4b7: mov r11, rcx
    r11 = v7674;

    // 0x180bab4ca: mov r10, r8
    r10 = v7030;

    // 0x180bab502: mov rcx, r10
    rcx = v7788;

    // 0x180bab539: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3529;

    // 0x180bab547: or rcx, qword ptr [rbp - 0x78]
    rcx = v7846;

    // 0x180bab552: or rcx, r15
    rcx = v7860;

    // 0x180bab55c: mov r12, qword ptr [rbp - 0x10]
    r12 = v3341;

    // 0x180bab560: sub r12, r8
    r12 = t185;

    // 0x180bab563: imul r12, rcx
    r12 = v7887;

    // 0x180bab567: add r12, r8
    r12 = t186;

    // 0x180bab56a: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3445;

    // 0x180bab571: lea rcx, [r11 + rdi]
    rcx = t187;

    // 0x180bab575: and rdi, r11
    rdi = t188;

    // 0x180bab578: mov r9, rcx
    r9 = v7909;

    // 0x180bab57b: sub rcx, rdi
    rcx = t189;

    // 0x180bab588: and r8, rcx
    r8 = t190;

    // 0x180bab58b: add r8, r8
    r8 = t191;

    // 0x180bab598: add rsi, rcx
    rsi = t192;

    // 0x180bab59b: mov rdi, rsi
    rdi = v7947;

    // 0x180bab59e: sub rsi, r8
    rsi = t193;

    // 0x180bab5ab: and r9, r8
    r9 = t194;

    // 0x180bab5ae: and rdi, r8
    rdi = t195;

    // 0x180bab5bb: adc edx, eax
    rdx = t196;

    // 0x180bab5bd: and rcx, r8
    rcx = t197;

    // 0x180bab5c3: sbb edx, 0
    rdx = t198;

    // 0x180bab5c6: and r11d, eax
    r11 = t199;

    // 0x180bab5c9: sub edx, r11d
    rdx = t200;

    // 0x180bab5d4: mov rax, rcx
    rax = v8007;

    // 0x180bab5d7: shr rax, 0x23
    rax = t201;

    // 0x180bab5db: lea eax, [rax + rdx*2]
    rax = t202;

    // 0x180bab5de: and eax, 0xad5d92f
    rax = t203;

    // 0x180bab5e6: adc edx, 0
    rdx = t204;

    // 0x180bab5e9: and rsi, r8
    rsi = t205;

    // 0x180bab5ef: sbb edx, eax
    rdx = t206;

    // 0x180bab5f1: add edx, 0xd6aec97
    rdx = t207;

    // 0x180bab5f7: shl rdx, 0x24
    rdx = t208;

    // 0x180bab5fb: or rdx, rsi
    rdx = t209;

    // 0x180bab5fe: mov rax, qword ptr [rbp - 0xb0]
    rax = v3367;

    // 0x180bab605: sub rax, rdx
    rax = t210;

    // 0x180bab608: mov rsi, rax
    rsi = v8156;

    // 0x180bab60b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7543;

    // 0x180bab61d: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2831;

    // 0x180bab62e: sub rdi, rdx
    rdi = t211;

    // 0x180bab631: sub rdi, rsi
    rdi = v8191;

    // 0x180bab63e: add r9, rdi
    r9 = t212;

    // 0x180bab641: add rdx, rsi
    rdx = v8147;

    // 0x180bab644: sub rax, rsi
    rax = v8156;

    // 0x180bab64b: add rdx, r9
    rdx = v8217;

    // 0x180bab64e: sub rax, r9
    rax = v8225;

    // 0x180bab655: add rax, rdx
    rax = v8237;

    // 0x180bab658: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3499;

    // 0x180bab678: add rsi, rdx
    rsi = v8276;

    // 0x180bab67e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3380;

    // 0x180bab682: sub rsi, r10
    rsi = v8301;

    // 0x180bab685: mov rdx, rcx
    rdx = v8166;

    // 0x180bab68c: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4916;

    // 0x180bab693: sub rdi, r10
    rdi = v8317;

    // 0x180bab696: sub rdi, rdx
    rdi = v8319;

    // 0x180bab699: sub rsi, rdx
    rsi = v8303;

    // 0x180bab69c: add rdx, r10
    rdx = v8299;

    // 0x180bab6a3: add rdx, rdi
    rdx = v8351;

    // 0x180bab6a6: sub rsi, rdi
    rsi = v8335;

    // 0x180bab6b4: add rsi, rdx
    rsi = v8355;

    // 0x180bab6b7: mov r11, rsi
    r11 = v8386;

    // 0x180bab6ba: mov rsi, qword ptr [rbp - 0x160]
    rsi = v6342;

    // 0x180bab6c1: or rsi, qword ptr [rbp - 0x168]
    rsi = t213;

    // 0x180bab6cb: mov rbx, r8
    rbx = v8174;

    // 0x180bab6d0: mov r8, qword ptr [rbp - 0x190]
    r8 = v3393;

    // 0x180bab6d7: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v3486;

    // 0x180bab6de: sub r8, r9
    r8 = t214;

    // 0x180bab6e8: or rsi, qword ptr [rbp - 0x170]
    rsi = t215;

    // 0x180bab6ef: mov rsi, qword ptr [rbp - 0x110]
    rsi = v2673;

    // 0x180bab6f6: mov r14, qword ptr [rbp - 0x58]
    r14 = v7377;

    // 0x180bab6fd: mov r14, qword ptr [rbp - 0x48]
    r14 = v7636;

    // 0x180bab714: setne al
    rax = t216;

    // 0x180bab717: or al, dil
    rax = t217;

    // 0x180bab71a: and al, dl
    rax = t218;

    // 0x180bab71c: movzx eax, al
    rax = t219;

    // 0x180bab71f: mov r11, qword ptr [rbp - 0x38]
    r11 = v6658;

    // 0x180bab723: or rax, r11
    rax = v8518;

    // 0x180bab726: or rax, r13
    rax = v8522;

    // 0x180bab729: or rax, r15
    rax = v8529;

    // 0x180bab72c: imul rax, r8
    rax = t220;

    // 0x180bab730: add rax, r9
    rax = t221;

    // 0x180bab73a: mov rax, qword ptr [rbp - 0x198]
    rax = v3406;

    // 0x180bab748: sub rax, r10
    rax = v8566;

    // 0x180bab74b: mov r14, qword ptr [rbp - 0x70]
    r14 = v7079;

    // 0x180bab74f: or rcx, r14
    rcx = v8587;

    // 0x180bab752: or rcx, r13
    rcx = v7601;

    // 0x180bab755: mov r12, qword ptr [rbp - 0x30]
    r12 = v7210;

    // 0x180bab759: or rcx, r12
    rcx = v8603;

    // 0x180bab764: add rax, r10
    rax = v8299;

    // 0x180bab76e: mov rcx, rsi
    rcx = v8439;

    // 0x180bab771: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3202;

    // 0x180bab775: or rdi, qword ptr [rbp - 0x118]
    rdi = v3162;

    // 0x180bab78a: mov r10, qword ptr [rbp - 0x120]
    r10 = v2805;

    // 0x180bab791: mov r9, r10
    r9 = v8670;

    // 0x180bab7a4: or rsi, rdi
    rsi = v8687;

    // 0x180bab7ab: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3215;

    // 0x180bab7b5: or r8, qword ptr [rbp - 0x28]
    r8 = v8709;

    // 0x180bab7b9: mov rsi, r8
    rsi = v8716;

    // 0x180bab7bc: imul rsi, r10
    rsi = v8670;

    // 0x180bab7ea: add rsi, r9
    rsi = v8741;

    // 0x180bab7ed: sub rdx, r9
    rdx = v8731;

    // 0x180bab7f0: mov r9, r13
    r9 = v7601;

    // 0x180bab7f3: or r9, r14
    r9 = v8587;

    // 0x180bab81f: mov r9, r10
    r9 = v8670;

    // 0x180bab836: add rsi, rdi
    rsi = v8763;

    // 0x180bab839: mov r13, r10
    r13 = v8670;

    // 0x180bab858: sub rdx, rdi
    rdx = v8771;

    // 0x180bab862: add rdx, rsi
    rdx = v8843;

    // 0x180bab879: mov rax, qword ptr [rbp - 0x98]
    rax = v3432;

    // 0x180bab880: sub rax, rcx
    rax = t222;

    // 0x180bab88d: add r13, rax
    r13 = t223;

    // 0x180bab890: imul r8, r13
    r8 = v8970;

    // 0x180bab89b: add rcx, r8
    rcx = t224;

    // 0x180bab8a5: mov rax, qword ptr [rbp - 0x1a8]
    rax = v4067;

    // 0x180bab8ac: sub rax, rcx
    rax = t225;

    // 0x180bab8b9: add r11, rax
    r11 = t226;

    // 0x180bab8bc: mov rax, qword ptr [rbp - 0x10]
    rax = v8040;

    // 0x180bab8c0: shl rax, 0x24
    rax = t227;

    // 0x180bab8c4: add rax, qword ptr [rbp - 0x78]
    rax = t228;

    // 0x180bab8c8: mov rcx, rax
    rcx = v9041;

    // 0x180bab8cb: mov rax, qword ptr [rbp - 0x50]
    rax = v8650;

    // 0x180bab8cf: or rax, qword ptr [rbp - 0x80]
    rax = v6035;

    // 0x180bab8ef: add r14, r9
    r14 = v9077;

    // 0x180bab8f7: mov rax, qword ptr [rbp - 0xa8]
    rax = v3445;

    // 0x180bab8fe: mov rdx, rcx
    rdx = v9049;

    // 0x180bab905: sub rax, rcx
    rax = t229;

    // 0x180bab90f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7543;

    // 0x180bab913: mov r15, rcx
    r15 = v9125;

    // 0x180bab91a: mov rax, qword ptr [rbp - 0xb0]
    rax = v3367;

    // 0x180bab921: sub rax, rdx
    rax = t230;

    // 0x180bab924: sub rax, r15
    rax = v9135;

    // 0x180bab927: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6990;

    // 0x180bab936: mov rax, qword ptr [rbp - 0xe0]
    rax = v2818;

    // 0x180bab93d: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3499;

    // 0x180bab944: sub rax, rbx
    rax = v9168;

    // 0x180bab956: add rbx, rcx
    rbx = v9191;

    // 0x180bab959: mov rax, qword ptr [rbp - 0x20]
    rax = v7788;

    // 0x180bab95d: sub rax, rbx
    rax = v9214;

    // 0x180bab968: sub r9, r14
    r9 = v9073;

    // 0x180bab975: lea r12, [r9 + rax]
    r12 = v9247;

    // 0x180bab979: mov rax, qword ptr [rbp - 0x38]
    rax = v6658;

    // 0x180bab981: sub r9, r12
    r9 = v9239;

    // 0x180bab98e: add r10, r9
    r10 = v9265;

    // 0x180bab995: or rsi, rax
    rsi = v9251;

    // 0x180bab9a2: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5541;

    // 0x180bab9a9: mov rdx, rdi
    rdx = v9288;

    // 0x180bab9b3: mov rcx, rdx
    rcx = v9299;

    // 0x180bab9ba: mov rax, rdx
    rax = v9299;

    // 0x180bab9c1: shr rax, cl
    rax = v9314;

    // 0x180bab9c8: sub r13, qword ptr [rbp - 0xa0]
    r13 = t231;

    // 0x180bab9e7: mov rcx, rdi
    rcx = v9360;

    // 0x180bab9ee: mov rsi, rdi
    rsi = v9360;

    // 0x180baba1d: sub r13, r11
    r13 = v9332;

    // 0x180baba20: mov r8, qword ptr [rbp - 0x70]
    r8 = v7079;

    // 0x180baba28: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8993;

    // 0x180baba2f: sub rcx, rdx
    rcx = t232;

    // 0x180baba32: sub rcx, r11
    rcx = v9438;

    // 0x180baba35: sub rcx, r13
    rcx = v9446;

    // 0x180baba42: add rax, rcx
    rax = t233;

    // 0x180baba45: add r11, rdx
    r11 = v9436;

    // 0x180baba48: add r11, r13
    r11 = v9472;

    // 0x180baba55: add rcx, r11
    rcx = t234;

    // 0x180baba58: mov r11, qword ptr [rbp - 0x30]
    r11 = v7210;

    // 0x180baba60: add rcx, rax
    rcx = v9490;

    // 0x180baba63: mov rsi, qword ptr [rbp - 0x110]
    rsi = v2673;

    // 0x180baba71: mov rax, qword ptr [rbp - 0x10]
    rax = v9049;

    // 0x180baba75: add rax, r15
    rax = v9525;

    // 0x180baba78: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9106;

    // 0x180baba7f: sub rcx, r15
    rcx = v9535;

    // 0x180baba82: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v9153;

    // 0x180baba89: add rax, rdx
    rax = v9527;

    // 0x180baba8c: sub rcx, rdx
    rcx = v9537;

    // 0x180baba8f: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7625;

    // 0x180baba9a: add rcx, rax
    rcx = v9547;

    // 0x180babaa4: mov rax, qword ptr [rbp - 0x1b8]
    rax = v3458;

    // 0x180babaab: mov rcx, qword ptr [rbp - 0x188]
    rcx = v5474;

    // 0x180babab2: sub rax, rcx
    rax = t235;

    // 0x180babab5: imul rax, qword ptr [rbp - 0xc8]
    rax = v9592;

    // 0x180bababd: add rax, rcx
    rax = t236;

    // 0x180babac7: mov rax, qword ptr [rbp - 0xe0]
    rax = v9172;

    // 0x180babace: sub rax, qword ptr [rbp - 0x18]
    rax = v9623;

    // 0x180babad2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9224;

    // 0x180babad6: add rbx, rcx
    rbx = v9633;

    // 0x180babad9: sub rax, rcx
    rax = v9625;

    // 0x180babae0: add rax, rbx
    rax = v9635;

    // 0x180babaf0: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v3473;

    // 0x180babaf7: sub rcx, rax
    rcx = v9676;

    // 0x180babaff: add rcx, rax
    rcx = v9674;

    // 0x180babb09: mov rbx, rsi
    rbx = v9512;

    // 0x180babb0c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8689;

    // 0x180babb10: or rcx, qword ptr [rbp - 0x38]
    rcx = v9711;

    // 0x180babb1e: mov rdi, qword ptr [rbp - 0x178]
    rdi = v5965;

    // 0x180babb2c: lea rax, [rdi + rcx]
    rax = v9722;

    // 0x180babb30: mov r15, rcx
    r15 = v9732;

    // 0x180babb36: mov rcx, rax
    rcx = v9740;

    // 0x180babb39: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3315;

    // 0x180babb54: sub rax, rdx
    rax = v9740;

    // 0x180babb68: mov rax, rdi
    rax = v9722;

    // 0x180babb6e: add rax, r15
    rax = v9802;

    // 0x180babb71: add rax, rdx
    rax = v9810;

    // 0x180babb74: mov rdx, rax
    rdx = v9818;

    // 0x180babb88: add rax, rcx
    rax = v9830;

    // 0x180babb9f: add rax, qword ptr [rbp - 0xc0]
    rax = t237;

    // 0x180babbad: sub r9, r10
    r9 = v9257;

    // 0x180babbba: add rax, r9
    rax = v9898;

    // 0x180babbc1: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9053;

    // 0x180babbd3: sub r9, rax
    r9 = v9890;

    // 0x180babbd6: add r9, rsi
    r9 = v9914;

    // 0x180babbdd: add rcx, qword ptr [rbp - 0xd8]
    rcx = v3354;

    // 0x180babbe4: add rcx, r14
    rcx = v9940;

    // 0x180babbe7: add rcx, r12
    rcx = v9948;

    // 0x180babbea: add rcx, r10
    rcx = v9956;

    // 0x180babbed: add rcx, rax
    rcx = v9964;

    // 0x180babbf0: add rcx, r9
    rcx = v9972;

    // 0x180babc04: mov r12, rbx
    r12 = v9709;

    // 0x180babc0e: pop rbp
    rbp = v2057;

    // 0x1803e413b: mov rsp, r12
    rsp = v10006;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8454;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7899;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8257;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8394;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8547;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8627;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9504;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9569;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9604;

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
    rax = v9655;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9690;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v10050;

    // 0x180185aa0: mov rbx, rcx
    rbx = v10048;

    // 0x180185aad: mov rdx, rcx
    rdx = v10048;

    // 0x180185ab0: imul rdx, rax
    rdx = t238;

    // 0x180185ab4: mov r15, rdx
    r15 = v10200;

    // 0x180185ab7: shr r15, 0x20
    r15 = t239;

    // 0x180185abb: mov rcx, rdx
    rcx = v10200;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t240;

    // 0x180185ac2: shr r15, cl
    r15 = t241;

    // 0x180185ac5: xor r15, rdx
    r15 = t242;

    // 0x180185ac8: imul r15, rax
    r15 = t243;

    // 0x180185acc: xor r15, rbx
    r15 = t244;

    // 0x180185ad9: imul rax, r15
    rax = t245;

    // 0x180185ae4: neg rax
    rax = t246;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t247;

    // 0x180185b00: neg rax
    rax = t248;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t249;

    // 0x180185b1c: neg rax
    rax = t250;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t251;

    // 0x180185b38: neg rax
    rax = t252;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t253;

    // 0x180185b57: xor r8, rbx
    r8 = t254;

    // 0x180185b5a: xor r8, rax
    r8 = t255;

    // 0x180185b67: imul rax, r15
    rax = t256;

    // 0x180185b72: sub r9, rax
    r9 = t257;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t258;
    *(uint8_t*)0x7fff001fee4e = t259;
    *(uint8_t*)0x7fff001fee4d = t260;
    *(uint8_t*)0x7fff001fee4c = t261;
    *(uint8_t*)0x7fff001fee4b = t262;
    *(uint8_t*)0x7fff001fee4a = t263;
    *(uint8_t*)0x7fff001fee49 = t264;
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
    *(uint8_t*)0x7fff001fee7f = t265;
    *(uint8_t*)0x7fff001fee7e = t266;
    *(uint8_t*)0x7fff001fee7d = t267;
    *(uint8_t*)0x7fff001fee7c = t268;
    *(uint8_t*)0x7fff001fee7b = t269;
    *(uint8_t*)0x7fff001fee7a = t270;
    *(uint8_t*)0x7fff001fee79 = t271;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t272;
    *(uint8_t*)0x7fff001fee26 = t273;
    *(uint8_t*)0x7fff001fee25 = t274;
    *(uint8_t*)0x7fff001fee24 = t275;
    *(uint8_t*)0x7fff001fee23 = t276;
    *(uint8_t*)0x7fff001fee22 = t277;
    *(uint8_t*)0x7fff001fee21 = t278;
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
    *(uint8_t*)0x7fff001feebf = t279;
    *(uint8_t*)0x7fff001feebe = t280;
    *(uint8_t*)0x7fff001feebd = t281;
    *(uint8_t*)0x7fff001feebc = t282;
    *(uint8_t*)0x7fff001feebb = t283;
    *(uint8_t*)0x7fff001feeba = t284;
    *(uint8_t*)0x7fff001feeb9 = t285;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t286;
    *(uint8_t*)0x7fff001feec6 = t287;
    *(uint8_t*)0x7fff001feec5 = t288;
    *(uint8_t*)0x7fff001feec4 = t289;
    *(uint8_t*)0x7fff001feec3 = t290;
    *(uint8_t*)0x7fff001feec2 = t291;
    *(uint8_t*)0x7fff001feec1 = t292;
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
    *(uint8_t*)0x7fff001feee7 = t293;
    *(uint8_t*)0x7fff001feee6 = t294;
    *(uint8_t*)0x7fff001feee5 = t295;
    *(uint8_t*)0x7fff001feee4 = t296;
    *(uint8_t*)0x7fff001feee3 = t297;
    *(uint8_t*)0x7fff001feee2 = t298;
    *(uint8_t*)0x7fff001feee1 = t299;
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
    *(uint8_t*)0x7fff001feeff = t300;
    *(uint8_t*)0x7fff001feefe = t301;
    *(uint8_t*)0x7fff001feefd = t302;
    *(uint8_t*)0x7fff001feefc = t303;
    *(uint8_t*)0x7fff001feefb = t304;
    *(uint8_t*)0x7fff001feefa = t305;
    *(uint8_t*)0x7fff001feef9 = t306;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t307;
    *(uint8_t*)0x7fff001fef0e = t308;
    *(uint8_t*)0x7fff001fef0d = t309;
    *(uint8_t*)0x7fff001fef0c = t310;
    *(uint8_t*)0x7fff001fef0b = t311;
    *(uint8_t*)0x7fff001fef0a = t312;
    *(uint8_t*)0x7fff001fef09 = t313;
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
    *(uint8_t*)0x7fff001fef37 = t314;
    *(uint8_t*)0x7fff001fef36 = t315;
    *(uint8_t*)0x7fff001fef35 = t316;
    *(uint8_t*)0x7fff001fef34 = t317;
    *(uint8_t*)0x7fff001fef33 = t318;
    *(uint8_t*)0x7fff001fef32 = t319;
    *(uint8_t*)0x7fff001fef31 = t320;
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
    *(uint8_t*)0x7fff001fef67 = t321;
    *(uint8_t*)0x7fff001fef66 = t322;
    *(uint8_t*)0x7fff001fef65 = t323;
    *(uint8_t*)0x7fff001fef64 = t324;
    *(uint8_t*)0x7fff001fef63 = t325;
    *(uint8_t*)0x7fff001fef62 = t326;
    *(uint8_t*)0x7fff001fef61 = t327;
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
    *(uint8_t*)0x7fff001fef7f = t328;
    *(uint8_t*)0x7fff001fef7e = t329;
    *(uint8_t*)0x7fff001fef7d = t330;
    *(uint8_t*)0x7fff001fef7c = t331;
    *(uint8_t*)0x7fff001fef7b = t332;
    *(uint8_t*)0x7fff001fef7a = t333;
    *(uint8_t*)0x7fff001fef79 = t334;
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
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t335;
    *(uint8_t*)0x7fff001fefbe = t336;
    *(uint8_t*)0x7fff001fefbd = t337;
    *(uint8_t*)0x7fff001fefbc = t338;
    *(uint8_t*)0x7fff001fefbb = t339;
    *(uint8_t*)0x7fff001fefba = t340;
    *(uint8_t*)0x7fff001fefb9 = t341;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18040613e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e9d2a1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e9d2af: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180e9d2c4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180baa509: push rbp
    *(uint8_t*)0x7fff001fee37 = t335;
    *(uint8_t*)0x7fff001fee36 = t336;
    *(uint8_t*)0x7fff001fee35 = t337;
    *(uint8_t*)0x7fff001fee34 = t338;
    *(uint8_t*)0x7fff001fee33 = t339;
    *(uint8_t*)0x7fff001fee32 = t340;
    *(uint8_t*)0x7fff001fee31 = t341;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180baa51c: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v2805;

    // 0x180baa52b: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v2818;

    // 0x180baa5d7: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v2927;

    // 0x180baa60a: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2987;

    // 0x180baa656: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180baa65d: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3162;

    // 0x180baa67c: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3202;

    // 0x180baa682: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v3215;

    // 0x180baa697: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd632ebbf1ddbf9bb;

    // 0x180baa69a: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180baa6aa: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd632ebbf1ddbf9bc;

    // 0x180baa6b3: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3268;

    // 0x180baa6d2: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x33;
    *(uint8_t*)0x7fff001fed0e = 0x98;
    *(uint8_t*)0x7fff001fed0d = 0x30;
    *(uint8_t*)0x7fff001fed0c = 0x68;
    *(uint8_t*)0x7fff001fed0b = 0x52;
    *(uint8_t*)0x7fff001fed0a = 0x22;
    *(uint8_t*)0x7fff001fed09 = 0x38;
    *(uint64_t*)0x7fff001fed08 = v3315;

    // 0x180baa6de: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t342;
    *(uint8_t*)0x7fff001fedee = t343;
    *(uint8_t*)0x7fff001feded = t344;
    *(uint8_t*)0x7fff001fedec = t345;
    *(uint8_t*)0x7fff001fedeb = t346;
    *(uint8_t*)0x7fff001fedea = t347;
    *(uint8_t*)0x7fff001fede9 = t348;
    *(uint64_t*)0x7fff001fede8 = v3328;

    // 0x180baa6e7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t349;
    *(uint8_t*)0x7fff001fee26 = t350;
    *(uint8_t*)0x7fff001fee25 = t351;
    *(uint8_t*)0x7fff001fee24 = t352;
    *(uint8_t*)0x7fff001fee23 = t353;
    *(uint8_t*)0x7fff001fee22 = t354;
    *(uint8_t*)0x7fff001fee21 = t355;
    *(uint64_t*)0x7fff001fee20 = v3341;

    // 0x180baa6f0: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v3354;

    // 0x180baa6fc: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t356;
    *(uint8_t*)0x7fff001fed86 = t357;
    *(uint8_t*)0x7fff001fed85 = t358;
    *(uint8_t*)0x7fff001fed84 = t359;
    *(uint8_t*)0x7fff001fed83 = t360;
    *(uint8_t*)0x7fff001fed82 = t361;
    *(uint8_t*)0x7fff001fed81 = t362;
    *(uint64_t*)0x7fff001fed80 = v3367;

    // 0x180baa70b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t363;
    *(uint8_t*)0x7fff001fedf6 = t364;
    *(uint8_t*)0x7fff001fedf5 = t365;
    *(uint8_t*)0x7fff001fedf4 = t366;
    *(uint8_t*)0x7fff001fedf3 = t367;
    *(uint8_t*)0x7fff001fedf2 = t368;
    *(uint8_t*)0x7fff001fedf1 = t369;
    *(uint64_t*)0x7fff001fedf0 = v3380;

    // 0x180baa717: mov qword ptr [rbp - 0x190], r15
    *(uint8_t*)0x7fff001feca7 = t370;
    *(uint8_t*)0x7fff001feca6 = t371;
    *(uint8_t*)0x7fff001feca5 = t372;
    *(uint8_t*)0x7fff001feca4 = t373;
    *(uint8_t*)0x7fff001feca3 = t374;
    *(uint8_t*)0x7fff001feca2 = t375;
    *(uint8_t*)0x7fff001feca1 = t376;
    *(uint64_t*)0x7fff001feca0 = v3393;

    // 0x180baa726: mov qword ptr [rbp - 0x198], r14
    *(uint8_t*)0x7fff001fec9f = t377;
    *(uint8_t*)0x7fff001fec9e = t378;
    *(uint8_t*)0x7fff001fec9d = t379;
    *(uint8_t*)0x7fff001fec9c = t380;
    *(uint8_t*)0x7fff001fec9b = t381;
    *(uint8_t*)0x7fff001fec9a = t382;
    *(uint8_t*)0x7fff001fec99 = t383;
    *(uint64_t*)0x7fff001fec98 = v3406;

    // 0x180baa735: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t384;
    *(uint8_t*)0x7fff001fee16 = t385;
    *(uint8_t*)0x7fff001fee15 = t386;
    *(uint8_t*)0x7fff001fee14 = t387;
    *(uint8_t*)0x7fff001fee13 = t388;
    *(uint8_t*)0x7fff001fee12 = t389;
    *(uint8_t*)0x7fff001fee11 = t390;
    *(uint64_t*)0x7fff001fee10 = v3419;

    // 0x180baa741: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t391;
    *(uint8_t*)0x7fff001fed9e = t392;
    *(uint8_t*)0x7fff001fed9d = t393;
    *(uint8_t*)0x7fff001fed9c = t394;
    *(uint8_t*)0x7fff001fed9b = t395;
    *(uint8_t*)0x7fff001fed9a = t396;
    *(uint8_t*)0x7fff001fed99 = t397;
    *(uint64_t*)0x7fff001fed98 = v3432;

    // 0x180baa750: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v3445;

    // 0x180baa75f: mov qword ptr [rbp - 0x1b8], r11
    *(uint8_t*)0x7fff001fec7f = t398;
    *(uint8_t*)0x7fff001fec7e = t399;
    *(uint8_t*)0x7fff001fec7d = t400;
    *(uint8_t*)0x7fff001fec7c = t401;
    *(uint8_t*)0x7fff001fec7b = t402;
    *(uint8_t*)0x7fff001fec7a = t403;
    *(uint8_t*)0x7fff001fec79 = t404;
    *(uint64_t*)0x7fff001fec78 = v3458;

    // 0x180baa776: mov qword ptr [rbp - 0x1b0], r13
    *(uint8_t*)0x7fff001fec87 = t405;
    *(uint8_t*)0x7fff001fec86 = t406;
    *(uint8_t*)0x7fff001fec85 = t407;
    *(uint8_t*)0x7fff001fec84 = t408;
    *(uint8_t*)0x7fff001fec83 = t409;
    *(uint8_t*)0x7fff001fec82 = t410;
    *(uint8_t*)0x7fff001fec81 = t411;
    *(uint64_t*)0x7fff001fec80 = v3473;

    // 0x180baa785: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x64;
    *(uint8_t*)0x7fff001fec96 = 0x20;
    *(uint8_t*)0x7fff001fec95 = 0x8;
    *(uint8_t*)0x7fff001fec94 = 0xeb;
    *(uint8_t*)0x7fff001fec93 = 0x3e;
    *(uint8_t*)0x7fff001fec92 = 0x19;
    *(uint8_t*)0x7fff001fec91 = 0x17;
    *(uint64_t*)0x7fff001fec90 = v3486;

    // 0x180baa78f: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3499;

    // 0x180baa7a2: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8158fa0b7dac7881;

    // 0x180baa7a8: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v3529;

    // 0x180baa7bb: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x8158fa0b7dac7882;

    // 0x180baa7ef: mov qword ptr [rsi + r8], r15
    *(uint8_t*)0x7fff001fecff = t370;
    *(uint8_t*)0x7fff001fecfe = t371;
    *(uint8_t*)0x7fff001fecfd = t372;
    *(uint8_t*)0x7fff001fecfc = t373;
    *(uint8_t*)0x7fff001fecfb = t374;
    *(uint8_t*)0x7fff001fecfa = t375;
    *(uint8_t*)0x7fff001fecf9 = t376;
    *(uint64_t*)0x7fff001fecf8 = v3393;

    // 0x180baa814: mov qword ptr [rsi + r8], r14
    *(uint8_t*)0x7fff001fecff = t377;
    *(uint8_t*)0x7fff001fecfe = t378;
    *(uint8_t*)0x7fff001fecfd = t379;
    *(uint8_t*)0x7fff001fecfc = t380;
    *(uint8_t*)0x7fff001fecfb = t381;
    *(uint8_t*)0x7fff001fecfa = t382;
    *(uint8_t*)0x7fff001fecf9 = t383;
    *(uint64_t*)0x7fff001fecf8 = v3406;

    // 0x180baa839: mov qword ptr [rsi + r8], rcx
    *(uint8_t*)0x7fff001fecff = t412;
    *(uint8_t*)0x7fff001fecfe = t413;
    *(uint8_t*)0x7fff001fecfd = t414;
    *(uint8_t*)0x7fff001fecfc = t415;
    *(uint8_t*)0x7fff001fecfb = t416;
    *(uint8_t*)0x7fff001fecfa = t417;
    *(uint8_t*)0x7fff001fecf9 = t418;
    *(uint64_t*)0x7fff001fecf8 = v3471;

    // 0x180baa85e: mov qword ptr [rdx + r8], r9
    *(uint64_t*)0x7fff001fecf8 = v3445;

    // 0x180baa886: mov qword ptr [rdx + r8], r11
    *(uint8_t*)0x7fff001fecff = t398;
    *(uint8_t*)0x7fff001fecfe = t399;
    *(uint8_t*)0x7fff001fecfd = t400;
    *(uint8_t*)0x7fff001fecfc = t401;
    *(uint8_t*)0x7fff001fecfb = t402;
    *(uint8_t*)0x7fff001fecfa = t403;
    *(uint8_t*)0x7fff001fecf9 = t404;
    *(uint64_t*)0x7fff001fecf8 = v3458;

    // 0x180baa8af: mov qword ptr [rdx + r8], rax
    *(uint8_t*)0x7fff001fecff = t419;
    *(uint8_t*)0x7fff001fecfe = t420;
    *(uint8_t*)0x7fff001fecfd = t421;
    *(uint8_t*)0x7fff001fecfc = t422;
    *(uint8_t*)0x7fff001fecfb = t423;
    *(uint8_t*)0x7fff001fecfa = t424;
    *(uint8_t*)0x7fff001fecf9 = t425;
    *(uint64_t*)0x7fff001fecf8 = v3816;

    // 0x180baa8d4: mov qword ptr [rdx + r8], r13
    *(uint8_t*)0x7fff001fecff = t405;
    *(uint8_t*)0x7fff001fecfe = t406;
    *(uint8_t*)0x7fff001fecfd = t407;
    *(uint8_t*)0x7fff001fecfc = t408;
    *(uint8_t*)0x7fff001fecfb = t409;
    *(uint8_t*)0x7fff001fecfa = t410;
    *(uint8_t*)0x7fff001fecf9 = t411;
    *(uint64_t*)0x7fff001fecf8 = v3473;

    // 0x180baa903: mov qword ptr [rdx + r8], rcx
    *(uint8_t*)0x7fff001fecff = t426;
    *(uint8_t*)0x7fff001fecfe = t427;
    *(uint8_t*)0x7fff001fecfd = t428;
    *(uint8_t*)0x7fff001fecfc = t429;
    *(uint8_t*)0x7fff001fecfb = t430;
    *(uint8_t*)0x7fff001fecfa = t431;
    *(uint8_t*)0x7fff001fecf9 = t432;
    *(uint64_t*)0x7fff001fecf8 = v3904;

    // 0x180baa943: mov qword ptr [rdx + r8], rsi
    *(uint64_t*)0x7fff001fecf8 = v3947;

    // 0x180baa975: mov qword ptr [rdx + r8], rcx
    *(uint64_t*)0x7fff001fecf8 = v4013;

    // 0x180baa9aa: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0xec;
    *(uint8_t*)0x7fff001fec8e = 0xb5;
    *(uint8_t*)0x7fff001fec8d = 0x25;
    *(uint8_t*)0x7fff001fec8c = 0x6c;
    *(uint8_t*)0x7fff001fec8b = 0x5b;
    *(uint8_t*)0x7fff001fec8a = 0xf6;
    *(uint8_t*)0x7fff001fec89 = 0x19;
    *(uint64_t*)0x7fff001fec88 = v4067;

    // 0x180baa9be: mov qword ptr [rdx + r8], rcx
    *(uint8_t*)0x7fff001fecff = 0x86;
    *(uint8_t*)0x7fff001fecfe = 0x60;
    *(uint8_t*)0x7fff001fecfd = 0xdb;
    *(uint8_t*)0x7fff001fecfc = 0x16;
    *(uint64_t*)0x7fff001fecf8 = v4087;

    // 0x180baa9e3: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v4063;

    // 0x180baa9f0: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x26;
    *(uint8_t*)0x7fff001fed3e = 0xf2;
    *(uint8_t*)0x7fff001fed3d = 0x30;
    *(uint8_t*)0x7fff001fed3c = 0xe4;
    *(uint8_t*)0x7fff001fed3b = 0xea;
    *(uint8_t*)0x7fff001fed3a = 0x2;
    *(uint8_t*)0x7fff001fed39 = 0xe0;
    *(uint64_t*)0x7fff001fed38 = v2831;

    // 0x180baaa03: mov dword ptr [rax + r8], ecx
    *(uint8_t*)0x7fff001fecfb = 0xec;
    *(uint8_t*)0x7fff001fecfa = 0x31;
    *(uint8_t*)0x7fff001fecf9 = 0x51;
    *(uint32_t*)0x7fff001fecf8 = 0xec315162;

    // 0x180baaa16: mov eax, r13d
    *(bytes<0>*)<sym> = t433;

    // 0x180baaa19: shl eax, 5
    *(bytes<0>*)<sym> = t434;

    // 0x180baaa3e: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t435;
    *(uint8_t*)0x7fff001feda6 = t436;
    *(uint8_t*)0x7fff001feda5 = t437;
    *(uint8_t*)0x7fff001feda4 = t438;
    *(uint8_t*)0x7fff001feda3 = t439;
    *(uint8_t*)0x7fff001feda2 = t440;
    *(uint8_t*)0x7fff001feda1 = t441;
    *(uint64_t*)0x7fff001feda0 = v4247;

    // 0x180baaa48: lea eax, [rcx + rsi]
    *(bytes<0>*)<sym> = t442;

    // 0x180baaa4b: and ecx, esi
    *(bytes<0>*)<sym> = t443;

    // 0x180baaa4d: sub eax, ecx
    *(bytes<0>*)<sym> = t444;

    // 0x180baaa5f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t445;
    *(uint8_t*)0x7fff001fee06 = t446;
    *(uint8_t*)0x7fff001fee05 = t447;
    *(uint8_t*)0x7fff001fee04 = t448;
    *(uint8_t*)0x7fff001fee03 = t449;
    *(uint8_t*)0x7fff001fee02 = t450;
    *(uint8_t*)0x7fff001fee01 = t451;
    *(uint64_t*)0x7fff001fee00 = v4296;

    // 0x180baaa6a: cmp rcx, 0x40
    *(bytes<0>*)<sym> = t452;

    // 0x180baaa6e: adc eax, 0
    *(bytes<0>*)<sym> = t453;

    // 0x180baaaef: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4479;

    // 0x180baab07: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xe1d1abd429013d99;

    // 0x180baab0d: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4531;

    // 0x180baab48: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v4424;

    // 0x180baab5a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xedbf83455afec01;

    // 0x180baab60: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4641;

    // 0x180baab8e: mov dword ptr [rbp - 0x18], ebx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x180baaba9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x572e91afd86062b4;

    // 0x180baabaf: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4752;

    // 0x180baabb9: mov dword ptr [rbp - 0x58], edx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x180baabc9: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v4375;

    // 0x180baac1b: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0x3b;
    *(uint8_t*)0x7fff001fecb6 = 0xb2;
    *(uint8_t*)0x7fff001fecb5 = 0xd3;
    *(uint8_t*)0x7fff001fecb4 = 0x4b;
    *(uint8_t*)0x7fff001fecb3 = 0xb9;
    *(uint8_t*)0x7fff001fecb2 = 0xb2;
    *(uint8_t*)0x7fff001fecb1 = 0xd1;
    *(uint64_t*)0x7fff001fecb0 = v4887;

    // 0x180baac3c: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x79;
    *(uint8_t*)0x7fff001fed2e = 0xe1;
    *(uint8_t*)0x7fff001fed2d = 0x28;
    *(uint8_t*)0x7fff001fed2c = 0xe5;
    *(uint8_t*)0x7fff001fed2b = 0xf3;
    *(uint8_t*)0x7fff001fed2a = 0xcd;
    *(uint8_t*)0x7fff001fed29 = 0xd2;
    *(uint64_t*)0x7fff001fed28 = v4916;

    // 0x180baac5d: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x180baacaf: shr r12d, 0x12
    *(bytes<0>*)<sym> = t454;

    // 0x180baad04: cmp r11, rbx
    *(bytes<0>*)<sym> = t455;

    // 0x180baad24: cmp rax, rbx
    *(bytes<0>*)<sym> = t456;

    // 0x180baad52: lea edi, [rcx + rdx]
    *(bytes<0>*)<sym> = t457;

    // 0x180baad55: and ecx, edx
    *(bytes<0>*)<sym> = t458;

    // 0x180baad57: sub edi, ecx
    *(bytes<0>*)<sym> = t459;

    // 0x180baad66: cmp rsi, qword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t460;

    // 0x180baad6a: adc edi, 0
    *(bytes<0>*)<sym> = t461;

    // 0x180baad74: cmp rsi, rax
    *(bytes<0>*)<sym> = t462;

    // 0x180baad77: sbb edi, 0
    *(bytes<0>*)<sym> = t463;

    // 0x180baad7d: cmp rcx, 0x48
    *(bytes<0>*)<sym> = t464;

    // 0x180baad83: adc edx, 0
    *(bytes<0>*)<sym> = t465;

    // 0x180baae29: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = t466;
    *(uint8_t*)0x7fff001fecae = t467;
    *(uint8_t*)0x7fff001fecad = t468;
    *(uint8_t*)0x7fff001fecac = t469;
    *(uint8_t*)0x7fff001fecab = t470;
    *(uint8_t*)0x7fff001fecaa = t471;
    *(uint8_t*)0x7fff001feca9 = t472;
    *(uint64_t*)0x7fff001feca8 = v5474;

    // 0x180baae50: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd2b97c8d579e75b6;

    // 0x180baae5a: mov dword ptr [rbp - 0xe8], esi
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x180baae6d: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x86;
    *(uint8_t*)0x7fff001feda6 = 0x60;
    *(uint8_t*)0x7fff001feda5 = 0xdb;
    *(uint8_t*)0x7fff001feda4 = 0x16;
    *(uint8_t*)0x7fff001feda3 = 0xec;
    *(uint8_t*)0x7fff001feda2 = 0x31;
    *(uint8_t*)0x7fff001feda1 = 0x51;
    *(uint64_t*)0x7fff001feda0 = v5541;

    // 0x180baae96: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v5635;

    // 0x180baaea9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x6b0e75456f4a330d;

    // 0x180baaeb3: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v5762;

    // 0x180baaef6: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x5f0073edfbeda11e;

    // 0x180baaf02: mov dword ptr [rbp - 0xe4], esi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x180baaf6b: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x4d;
    *(uint8_t*)0x7fff001fecbe = 0x2b;
    *(uint8_t*)0x7fff001fecbd = 0x63;
    *(uint8_t*)0x7fff001fecbc = 0x3a;
    *(uint8_t*)0x7fff001fecbb = 0x47;
    *(uint8_t*)0x7fff001fecba = 0xd2;
    *(uint8_t*)0x7fff001fecb9 = 0xef;
    *(uint64_t*)0x7fff001fecb8 = v5965;

    // 0x180baaf97: mov dword ptr [rbp - 0xec], ecx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x180baafa2: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6035;

    // 0x180bab041: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t473;
    *(uint8_t*)0x7fff001fecce = t474;
    *(uint8_t*)0x7fff001feccd = t475;
    *(uint8_t*)0x7fff001feccc = t476;
    *(uint8_t*)0x7fff001feccb = t477;
    *(uint8_t*)0x7fff001fecca = t478;
    *(uint8_t*)0x7fff001fecc9 = t479;
    *(uint64_t*)0x7fff001fecc8 = v6220;

    // 0x180bab08a: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t480;
    *(uint8_t*)0x7fff001fecc6 = t481;
    *(uint8_t*)0x7fff001fecc5 = t482;
    *(uint8_t*)0x7fff001fecc4 = t483;
    *(uint8_t*)0x7fff001fecc3 = t484;
    *(uint8_t*)0x7fff001fecc2 = t485;
    *(uint8_t*)0x7fff001fecc1 = t486;
    *(uint64_t*)0x7fff001fecc0 = v6302;

    // 0x180bab0ab: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t487;
    *(uint8_t*)0x7fff001fecd6 = t488;
    *(uint8_t*)0x7fff001fecd5 = t489;
    *(uint8_t*)0x7fff001fecd4 = t490;
    *(uint8_t*)0x7fff001fecd3 = t491;
    *(uint8_t*)0x7fff001fecd2 = t492;
    *(uint8_t*)0x7fff001fecd1 = t493;
    *(uint64_t*)0x7fff001fecd0 = v6342;

    // 0x180bab0b9: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v6364;

    // 0x180bab0d0: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v6385;

    // 0x180bab101: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6439;

    // 0x180bab179: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v6588;

    // 0x180bab184: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6610;

    // 0x180bab1a0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6658;

    // 0x180bab1a8: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6671;

    // 0x180bab2c0: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6990;

    // 0x180bab316: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t494;
    *(uint8_t*)0x7fff001fed76 = t495;
    *(uint8_t*)0x7fff001fed75 = t496;
    *(uint8_t*)0x7fff001fed74 = t497;
    *(uint8_t*)0x7fff001fed73 = t498;
    *(uint8_t*)0x7fff001fed72 = t499;
    *(uint8_t*)0x7fff001fed71 = t500;
    *(uint64_t*)0x7fff001fed70 = v7092;

    // 0x180bab396: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xb8;
    *(uint8_t*)0x7fff001fedd6 = 0xa8;
    *(uint8_t*)0x7fff001fedd5 = 0xa2;
    *(uint8_t*)0x7fff001fedd4 = 0xa1;
    *(uint8_t*)0x7fff001fedd3 = 0x5;
    *(uint8_t*)0x7fff001fedd2 = 0xb9;
    *(uint8_t*)0x7fff001fedd1 = 0x4e;
    *(uint64_t*)0x7fff001fedd0 = v7238;

    // 0x180bab3a7: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7079;

    // 0x180bab3ed: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7210;

    // 0x180bab3f4: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x46;
    *(uint8_t*)0x7fff001fedde = 0x90;
    *(uint8_t*)0x7fff001feddd = 0x84;
    *(uint8_t*)0x7fff001feddc = 0x58;
    *(uint8_t*)0x7fff001feddb = 0x1a;
    *(uint8_t*)0x7fff001fedda = 0xd3;
    *(uint8_t*)0x7fff001fedd9 = 0x11;
    *(uint64_t*)0x7fff001fedd8 = v7377;

    // 0x180bab403: mov ecx, eax
    *(bytes<0>*)<sym> = t501;

    // 0x180bab405: and ecx, 0x1ffff8
    *(bytes<0>*)<sym> = t502;

    // 0x180bab40b: mov edx, r12d
    *(bytes<0>*)<sym> = t503;

    // 0x180bab40e: shr edx, 0xf
    *(bytes<0>*)<sym> = t504;

    // 0x180bab411: and edx, 7
    *(bytes<0>*)<sym> = t505;

    // 0x180bab42b: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7460;

    // 0x180bab466: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v7543;

    // 0x180bab49c: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t506;
    *(uint8_t*)0x7fff001fedee = t507;
    *(uint8_t*)0x7fff001feded = t508;
    *(uint8_t*)0x7fff001fedec = t509;
    *(uint8_t*)0x7fff001fedeb = t510;
    *(uint8_t*)0x7fff001fedea = t511;
    *(uint8_t*)0x7fff001fede9 = t512;
    *(uint64_t*)0x7fff001fede8 = v7636;

    // 0x180bab4e1: cmp rcx, r11
    *(bytes<0>*)<sym> = 0x1b27ddddc0;

    // 0x180bab4ea: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xfffffff6ec315162;

    // 0x180bab505: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v7788;

    // 0x180bab555: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7867;

    // 0x180bab5b5: cmp r9, rdx
    *(bytes<0>*)<sym> = t513;

    // 0x180bab5bb: adc edx, eax
    *(bytes<0>*)<sym> = t514;

    // 0x180bab5c0: cmp r9, rcx
    *(bytes<0>*)<sym> = t515;

    // 0x180bab5c3: sbb edx, 0
    *(bytes<0>*)<sym> = t516;

    // 0x180bab5c6: and r11d, eax
    *(bytes<0>*)<sym> = t517;

    // 0x180bab5c9: sub edx, r11d
    *(bytes<0>*)<sym> = t518;

    // 0x180bab5cc: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t519;
    *(uint8_t*)0x7fff001fee26 = t520;
    *(uint8_t*)0x7fff001fee25 = t521;
    *(uint8_t*)0x7fff001fee24 = t522;
    *(uint8_t*)0x7fff001fee23 = t523;
    *(uint8_t*)0x7fff001fee22 = t524;
    *(uint8_t*)0x7fff001fee21 = t525;
    *(uint64_t*)0x7fff001fee20 = v8040;

    // 0x180bab5d0: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t526;
    *(uint8_t*)0x7fff001fedbe = t527;
    *(uint8_t*)0x7fff001fedbd = t528;
    *(uint8_t*)0x7fff001fedbc = t529;
    *(uint8_t*)0x7fff001fedbb = t530;
    *(uint8_t*)0x7fff001fedba = t531;
    *(uint8_t*)0x7fff001fedb9 = t532;
    *(uint64_t*)0x7fff001fedb8 = v8007;

    // 0x180bab5db: lea eax, [rax + rdx*2]
    *(bytes<0>*)<sym> = t533;

    // 0x180bab5de: and eax, 0xad5d92f
    *(bytes<0>*)<sym> = t534;

    // 0x180bab5e3: cmp rdi, rcx
    *(bytes<0>*)<sym> = t535;

    // 0x180bab5e6: adc edx, 0
    *(bytes<0>*)<sym> = t536;

    // 0x180bab5ec: cmp rdi, rsi
    *(bytes<0>*)<sym> = t537;

    // 0x180bab5ef: sbb edx, eax
    *(bytes<0>*)<sym> = t538;

    // 0x180bab5f1: add edx, 0xd6aec97
    *(bytes<0>*)<sym> = t539;

    // 0x180bab6ad: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7625;

    // 0x180bab6fa: mov qword ptr [rsi], r14
    *(uint8_t*)0x7fff001fee47 = 0x46;
    *(uint8_t*)0x7fff001fee46 = 0x90;
    *(uint8_t*)0x7fff001fee45 = 0x84;
    *(uint8_t*)0x7fff001fee44 = 0x58;
    *(uint8_t*)0x7fff001fee43 = 0x1a;
    *(uint8_t*)0x7fff001fee42 = 0xd3;
    *(uint8_t*)0x7fff001fee41 = 0x11;
    *(uint64_t*)0x7fff001fee40 = v8441;

    // 0x180bab701: mov qword ptr [rsi + 8], r14
    *(uint8_t*)0x7fff001fee4f = t540;
    *(uint8_t*)0x7fff001fee4e = t541;
    *(uint8_t*)0x7fff001fee4d = t542;
    *(uint8_t*)0x7fff001fee4c = t543;
    *(uint8_t*)0x7fff001fee4b = t544;
    *(uint8_t*)0x7fff001fee4a = t545;
    *(uint8_t*)0x7fff001fee49 = t546;
    *(uint64_t*)0x7fff001fee48 = v8454;

    // 0x180bab705: mov qword ptr [rsi + 0x38], r12
    *(uint8_t*)0x7fff001fee7f = t547;
    *(uint8_t*)0x7fff001fee7e = t548;
    *(uint8_t*)0x7fff001fee7d = t549;
    *(uint8_t*)0x7fff001fee7c = t550;
    *(uint8_t*)0x7fff001fee7b = t551;
    *(uint8_t*)0x7fff001fee7a = t552;
    *(uint8_t*)0x7fff001fee79 = t553;
    *(uint64_t*)0x7fff001fee78 = v7899;

    // 0x180bab709: mov qword ptr [rsi + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t554;
    *(uint8_t*)0x7fff001feebe = t555;
    *(uint8_t*)0x7fff001feebd = t556;
    *(uint8_t*)0x7fff001feebc = t557;
    *(uint8_t*)0x7fff001feebb = t558;
    *(uint8_t*)0x7fff001feeba = t559;
    *(uint8_t*)0x7fff001feeb9 = t560;
    *(uint64_t*)0x7fff001feeb8 = v8257;

    // 0x180bab70d: mov qword ptr [rsi + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v8394;

    // 0x180bab71c: movzx eax, al
    *(bytes<0>*)<sym> = t561;
    *(bytes<0>*)<sym> = t562;

    // 0x180bab733: mov qword ptr [rsi + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t563;
    *(uint8_t*)0x7fff001feee6 = t564;
    *(uint8_t*)0x7fff001feee5 = t565;
    *(uint8_t*)0x7fff001feee4 = t566;
    *(uint8_t*)0x7fff001feee3 = t567;
    *(uint8_t*)0x7fff001feee2 = t568;
    *(uint8_t*)0x7fff001feee1 = t569;
    *(uint64_t*)0x7fff001feee0 = v8547;

    // 0x180bab741: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8299;

    // 0x180bab75c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8605;

    // 0x180bab767: mov qword ptr [rsi + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v8627;

    // 0x180bab77c: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v8650;

    // 0x180bab7a7: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8689;

    // 0x180bab844: cmp r15, r9
    *(bytes<0>*)<sym> = 0xffffffe5e46e727a;

    // 0x180bab865: mov qword ptr [rcx + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v8930;

    // 0x180bab894: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t570;
    *(uint8_t*)0x7fff001fed96 = t571;
    *(uint8_t*)0x7fff001fed95 = t572;
    *(uint8_t*)0x7fff001fed94 = t573;
    *(uint8_t*)0x7fff001fed93 = t574;
    *(uint8_t*)0x7fff001fed92 = t575;
    *(uint8_t*)0x7fff001fed91 = t576;
    *(uint64_t*)0x7fff001fed90 = v8978;

    // 0x180bab89e: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t577;
    *(uint8_t*)0x7fff001fed9e = t578;
    *(uint8_t*)0x7fff001fed9d = t579;
    *(uint8_t*)0x7fff001fed9c = t580;
    *(uint8_t*)0x7fff001fed9b = t581;
    *(uint8_t*)0x7fff001fed9a = t582;
    *(uint8_t*)0x7fff001fed99 = t583;
    *(uint64_t*)0x7fff001fed98 = v8993;

    // 0x180bab8d3: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9053;

    // 0x180bab901: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t584;
    *(uint8_t*)0x7fff001fee26 = t585;
    *(uint8_t*)0x7fff001fee25 = t586;
    *(uint8_t*)0x7fff001fee24 = t587;
    *(uint8_t*)0x7fff001fee23 = t588;
    *(uint8_t*)0x7fff001fee22 = t589;
    *(uint8_t*)0x7fff001fee21 = t590;
    *(uint64_t*)0x7fff001fee20 = v9049;

    // 0x180bab908: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t591;
    *(uint8_t*)0x7fff001fed8e = t592;
    *(uint8_t*)0x7fff001fed8d = t593;
    *(uint8_t*)0x7fff001fed8c = t594;
    *(uint8_t*)0x7fff001fed8b = t595;
    *(uint8_t*)0x7fff001fed8a = t596;
    *(uint8_t*)0x7fff001fed89 = t597;
    *(uint64_t*)0x7fff001fed88 = v9106;

    // 0x180bab92f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9153;

    // 0x180bab947: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9172;

    // 0x180bab952: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9191;

    // 0x180bab964: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9224;

    // 0x180baba6a: mov qword ptr [rsi + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t598;
    *(uint8_t*)0x7fff001fef36 = t599;
    *(uint8_t*)0x7fff001fef35 = t600;
    *(uint8_t*)0x7fff001fef34 = t601;
    *(uint8_t*)0x7fff001fef33 = t602;
    *(uint8_t*)0x7fff001fef32 = t603;
    *(uint8_t*)0x7fff001fef31 = t604;
    *(uint64_t*)0x7fff001fef30 = v9504;

    // 0x180baba9d: mov qword ptr [rsi + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t605;
    *(uint8_t*)0x7fff001fef3e = t606;
    *(uint8_t*)0x7fff001fef3d = t607;
    *(uint8_t*)0x7fff001fef3c = t608;
    *(uint8_t*)0x7fff001fef3b = t609;
    *(uint8_t*)0x7fff001fef3a = t610;
    *(uint8_t*)0x7fff001fef39 = t611;
    *(uint64_t*)0x7fff001fef38 = v9569;

    // 0x180babac0: mov qword ptr [rsi + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t612;
    *(uint8_t*)0x7fff001fef66 = t613;
    *(uint8_t*)0x7fff001fef65 = t614;
    *(uint8_t*)0x7fff001fef64 = t615;
    *(uint8_t*)0x7fff001fef63 = t616;
    *(uint8_t*)0x7fff001fef62 = t617;
    *(uint8_t*)0x7fff001fef61 = t618;
    *(uint64_t*)0x7fff001fef60 = v9604;

    // 0x180babae3: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9655;

    // 0x180babb02: mov qword ptr [rsi + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v9690;

    // 0x180babb8b: mov qword ptr [rbx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9842;

    // 0x180babba6: mov qword ptr [rbx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t619;
    *(uint8_t*)0x7fff001fefe6 = t620;
    *(uint8_t*)0x7fff001fefe5 = t621;
    *(uint8_t*)0x7fff001fefe4 = t622;
    *(uint8_t*)0x7fff001fefe3 = t623;
    *(uint8_t*)0x7fff001fefe2 = t624;
    *(uint8_t*)0x7fff001fefe1 = t625;
    *(uint64_t*)0x7fff001fefe0 = v9871;

    // 0x1803e413e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x41;
    *(uint64_t*)0x7fff001fee38 = 0x1803e4143;

    // 0x1803e414b: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x41;
    *(uint64_t*)0x7fff001feff8 = 0x1803e4150;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t626;
    *(uint8_t*)0x7fff001feff6 = t627;
    *(uint8_t*)0x7fff001feff5 = t628;
    *(uint8_t*)0x7fff001feff4 = t629;
    *(uint8_t*)0x7fff001feff3 = t630;
    *(uint8_t*)0x7fff001feff2 = t631;
    *(uint8_t*)0x7fff001feff1 = t632;
    *(uint64_t*)0x7fff001feff0 = v10056;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v10060;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = t633;
    *(uint8_t*)0x7fff001fefe6 = t634;
    *(uint8_t*)0x7fff001fefe5 = t635;
    *(uint8_t*)0x7fff001fefe4 = t636;
    *(uint8_t*)0x7fff001fefe3 = t637;
    *(uint8_t*)0x7fff001fefe2 = t638;
    *(uint8_t*)0x7fff001fefe1 = t639;
    *(uint64_t*)0x7fff001fefe0 = v10070;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t640;
    *(uint8_t*)0x7fff001fefde = t641;
    *(uint8_t*)0x7fff001fefdd = t642;
    *(uint8_t*)0x7fff001fefdc = t643;
    *(uint8_t*)0x7fff001fefdb = t644;
    *(uint8_t*)0x7fff001fefda = t645;
    *(uint8_t*)0x7fff001fefd9 = t646;
    *(uint64_t*)0x7fff001fefd8 = v10076;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t647;
    *(uint8_t*)0x7fff001fefd6 = t648;
    *(uint8_t*)0x7fff001fefd5 = t649;
    *(uint8_t*)0x7fff001fefd4 = t650;
    *(uint8_t*)0x7fff001fefd3 = t651;
    *(uint8_t*)0x7fff001fefd2 = t652;
    *(uint8_t*)0x7fff001fefd1 = t653;
    *(uint64_t*)0x7fff001fefd0 = v10034;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t654;
    *(uint8_t*)0x7fff001fefce = t655;
    *(uint8_t*)0x7fff001fefcd = t656;
    *(uint8_t*)0x7fff001fefcc = t657;
    *(uint8_t*)0x7fff001fefcb = t658;
    *(uint8_t*)0x7fff001fefca = t659;
    *(uint8_t*)0x7fff001fefc9 = t660;
    *(uint64_t*)0x7fff001fefc8 = v10068;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0x5b334526c9e72d22: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t661;
    *(uint8_t*)0x6ce94408ea9695b8 = t661;

    // 0x5b334526c9e72d24: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t662;
    *(uint8_t*)0x6ce94408ea9695b8 = t662;

    // 0x5b334526c9e72d26: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t663;
    *(uint8_t*)0x6ce94408ea9695b8 = t663;

    // 0x5b334526c9e72d28: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t664;
    *(uint8_t*)0x6ce94408ea9695b8 = t664;

    // 0x5b334526c9e72d2a: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t665;
    *(uint8_t*)0x6ce94408ea9695b8 = t665;

    // 0x5b334526c9e72d2c: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t666;
    *(uint8_t*)0x6ce94408ea9695b8 = t666;

    // 0x5b334526c9e72d2e: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t667;
    *(uint8_t*)0x6ce94408ea9695b8 = t667;

    // 0x5b334526c9e72d30: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t668;
    *(uint8_t*)0x6ce94408ea9695b8 = t668;

    // 0x5b334526c9e72d32: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t669;
    *(uint8_t*)0x6ce94408ea9695b8 = t669;

    // 0x5b334526c9e72d34: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t670;
    *(uint8_t*)0x6ce94408ea9695b8 = t670;

    // 0x5b334526c9e72d36: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t671;
    *(uint8_t*)0x6ce94408ea9695b8 = t671;

    // 0x5b334526c9e72d38: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t672;
    *(uint8_t*)0x6ce94408ea9695b8 = t672;

    // 0x5b334526c9e72d3a: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t673;
    *(uint8_t*)0x6ce94408ea9695b8 = t673;

    // 0x5b334526c9e72d3c: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t674;
    *(uint8_t*)0x6ce94408ea9695b8 = t674;

    // 0x5b334526c9e72d3e: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t675;
    *(uint8_t*)0x6ce94408ea9695b8 = t675;

    // 0x5b334526c9e72d40: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t676;
    *(uint8_t*)0x6ce94408ea9695b8 = t676;

    // 0x5b334526c9e72d42: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t677;
    *(uint8_t*)0x6ce94408ea9695b8 = t677;

    // 0x5b334526c9e72d44: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t678;
    *(uint8_t*)0x6ce94408ea9695b8 = t678;

    // 0x5b334526c9e72d46: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t679;
    *(uint8_t*)0x6ce94408ea9695b8 = t679;

    // 0x5b334526c9e72d48: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t680;
    *(uint8_t*)0x6ce94408ea9695b8 = t680;

    // 0x5b334526c9e72d4a: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t681;
    *(uint8_t*)0x6ce94408ea9695b8 = t681;

    // 0x5b334526c9e72d4c: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t682;
    *(uint8_t*)0x6ce94408ea9695b8 = t682;

    // 0x5b334526c9e72d4e: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t683;
    *(uint8_t*)0x6ce94408ea9695b8 = t683;

    // 0x5b334526c9e72d50: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t684;
    *(uint8_t*)0x6ce94408ea9695b8 = t684;

    // 0x5b334526c9e72d52: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t685;
    *(uint8_t*)0x6ce94408ea9695b8 = t685;

    // 0x5b334526c9e72d54: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t686;
    *(uint8_t*)0x6ce94408ea9695b8 = t686;

    // 0x5b334526c9e72d56: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t687;
    *(uint8_t*)0x6ce94408ea9695b8 = t687;

    // 0x5b334526c9e72d58: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t688;
    *(uint8_t*)0x6ce94408ea9695b8 = t688;

    // 0x5b334526c9e72d5a: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t689;
    *(uint8_t*)0x6ce94408ea9695b8 = t689;

    // 0x5b334526c9e72d5c: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t690;
    *(uint8_t*)0x6ce94408ea9695b8 = t690;

    // 0x5b334526c9e72d5e: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t691;
    *(uint8_t*)0x6ce94408ea9695b8 = t691;

    // 0x5b334526c9e72d60: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t692;
    *(uint8_t*)0x6ce94408ea9695b8 = t692;

    // 0x5b334526c9e72d62: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t693;
    *(uint8_t*)0x6ce94408ea9695b8 = t693;

    // 0x5b334526c9e72d64: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t694;
    *(uint8_t*)0x6ce94408ea9695b8 = t694;

    // 0x5b334526c9e72d66: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t695;
    *(uint8_t*)0x6ce94408ea9695b8 = t695;

    // 0x5b334526c9e72d68: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t696;
    *(uint8_t*)0x6ce94408ea9695b8 = t696;

    // 0x5b334526c9e72d6a: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t697;
    *(uint8_t*)0x6ce94408ea9695b8 = t697;

    // 0x5b334526c9e72d6c: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t698;
    *(uint8_t*)0x6ce94408ea9695b8 = t698;

    // 0x5b334526c9e72d6e: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t699;
    *(uint8_t*)0x6ce94408ea9695b8 = t699;

    // 0x5b334526c9e72d70: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t700;
    *(uint8_t*)0x6ce94408ea9695b8 = t700;

    // 0x5b334526c9e72d72: add byte ptr [rax], al
    *(uint8_t*)0x6ce94408ea9695b8 = t701;
    *(uint8_t*)0x6ce94408ea9695b8 = t701;
```
