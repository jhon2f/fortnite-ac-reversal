# Devirtualized pseudocode — chain bdll_1803d1dd1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d1dd1` |
| seed | `0xb16a67dcca62f505` |
| insns_emulated | `3763` |
| expected_insns | `1033` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf8d9d311a5808b24` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1031 |
| raw mem_writes | 6551 |
| stmts after lifting | 2452 |
| constant-only writes before fold | 1117 |
| constant-only writes after fold  | 1117 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 629 |
| CSE duplicate RHS avoided | 105 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.86 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf8d9d311a5808b26
```

## CSE common sub-expressions

```
    t1 = (v3693 >> 0x24)
    t2 = (0x10 + v3043)
    t3 = (v3702 & v3704)
    t4 = zext<?>(v3721)
    t5 = zext<?>(v3724)
    t6 = (v3725 << 0x24)
    t7 = (v3706 - v3616)
    t8 = (v3740 + v3733)
    t9 = (v3982 ^ v3978)
   t10 = (v3984 * v3978)
   t11 = (v3995 >> 0x3c)
   t12 = (v4004 >> 0x20)
   t13 = (v4006 >> (zext<64>(extract<7:0>(v3997)) & 0x3f))
   t14 = (v4013 ^ v3991)
   t15 = (v4032 * v3978)
   t16 = (v4047 ^ v4045)
   t17 = (v4049 * v4045)
   t18 = (v4060 >> 0x3c)
   t19 = (v4069 >> 0x20)
   t20 = (v4071 >> (zext<64>(extract<7:0>(v4062)) & 0x3f))
   t21 = (v4078 ^ v4056)
   t22 = (v4094 ^ v4092)
   t23 = (v4096 * v4092)
   t24 = (v4107 >> 0x3c)
   t25 = (v4116 >> 0x20)
   t26 = (v4118 >> (zext<64>(extract<7:0>(v4109)) & 0x3f))
   t27 = (v4085 * v4045)
   t28 = (v4125 ^ v4103)
   t29 = (v4136 * v4092)
   t30 = (v4043 ^ v4132)
   t31 = (v4180 + v4162)
   t32 = (v4143 ^ v4132)
   t33 = (v4197 ^ v4190)
   t34 = concat(0x0, ((v4211 == 0) ? 0x1 : 0x0))
   t35 = (v4228 ^ v4226)
   t36 = (v4230 * v4226)
   t37 = (v4241 >> 0x3c)
   t38 = (v4250 >> 0x20)
   t39 = (v4252 >> (zext<64>(extract<7:0>(v4243)) & 0x3f))
   t40 = (v4259 ^ v4237)
   t41 = (v4266 * v4226)
   t42 = (v4273 ^ v4132)
   t43 = (v4284 ^ v4277)
   t44 = concat(0x0, ((v4298 == 0) ? 0x1 : 0x0))
   t45 = (v4293 | v4206)
   t46 = concat(0x0, ((v4325 == 1) ? 0x1 : 0x0))
   t47 = (v4331 ^ v4329)
   t48 = (v4333 * v4329)
   t49 = (v4344 >> 0x3c)
   t50 = (v4353 >> 0x20)
   t51 = (v4355 >> (zext<64>(extract<7:0>(v4346)) & 0x3f))
   t52 = (v4362 ^ v4340)
   t53 = (v4369 * v4329)
   t54 = (v4376 ^ v4132)
   t55 = concat(0x0, ((v4402 == 0) ? 0x1 : 0x0))
   t56 = concat(0x0, ((v4402 == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v4421)
   t58 = (v4182 * v4429)
   t59 = (v4653 - v4629)
   t60 = (v4663 + v4629)
   t61 = (v4828 - v4835)
   t62 = (v4851 + v4843)
   t63 = (v4892 ^ v4888)
   t64 = (v4894 * v4888)
   t65 = (v4905 >> 0x3c)
   t66 = (v4914 >> 0x20)
   t67 = (v4916 >> (zext<64>(extract<7:0>(v4907)) & 0x3f))
   t68 = (v4923 ^ v4901)
   t69 = (v4938 * v4888)
   t70 = (v4951 ^ v4949)
   t71 = (v4953 * v4949)
   t72 = (v4964 >> 0x3c)
   t73 = (v4973 >> 0x20)
   t74 = (v4975 >> (zext<64>(extract<7:0>(v4966)) & 0x3f))
   t75 = (v4982 ^ v4960)
   t76 = (v4989 * v4949)
   t77 = (v4945 ^ v4996)
   t78 = (v5009 ^ v5007)
   t79 = (v5011 * v5007)
   t80 = (v5022 >> 0x3c)
   t81 = (v5031 >> 0x20)
   t82 = (v5033 >> (zext<64>(extract<7:0>(v5024)) & 0x3f))
   t83 = (v5047 ^ v5000)
   t84 = (v5040 ^ v5018)
   t85 = (v5056 * v5007)
   t86 = (v5063 ^ v4996)
   t87 = (v5074 ^ v5067)
   t88 = -(v5092)
   t89 = (v5102 - v4930)
   t90 = (v5076 | v5049)
   t91 = concat(0x5c92ac, ((v5134 == 1) ? 0x1 : 0x0))
   t92 = (v5140 ^ v5138)
   t93 = (v5142 * v5138)
   t94 = (v5153 >> 0x3c)
   t95 = (v5162 >> 0x20)
   t96 = (v5164 >> (zext<64>(extract<7:0>(v5155)) & 0x3f))
   t97 = (v5171 ^ v5149)
   t98 = (v5193 * v5138)
   t99 = concat(0x5c92ac, (((v5134 == 1) ? 0x1 : 0x0) & 0x1))
  t100 = (v5200 ^ v4996)
  t101 = concat(0x0, ((v5226 == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v5233)
  t103 = zext<?>(v5236)
  t104 = (v4890 ^ v5257)
  t105 = (v5259 * v5257)
  t106 = (v5270 >> 0x3c)
  t107 = (v5279 >> 0x20)
  t108 = (v5281 >> (zext<64>(extract<7:0>(v5272)) & 0x3f))
  t109 = (v5288 ^ v5266)
  t110 = (v5295 * v5257)
  t111 = (v5302 ^ v4996)
  t112 = (v5313 + v5306)
  t113 = (v5323 - v5125)
  t114 = (v5315 + v5325)
  t115 = (v5333 * v5244)
  t116 = (v5125 + v5341)
  t117 = (v5094 - v5345)
  t118 = (v5403 + v5353)
  t119 = (v5752 + v5325)
  t120 = (v5759 - v5341)
  t121 = (v5783 + v5775)
  t122 = (v4930 + v2794)
  t123 = (v5793 + v5345)
  t124 = (v5817 + v5809)
  t125 = (v5852 | v4404)
  t126 = (v5861 | v5854)
  t127 = (v5883 * v5885)
  t128 = (v5911 | v5863)
  t129 = (v5931 * v5885)
  t130 = (v5939 * v5937)
  t131 = (v5941 + v5887)
  t132 = (v5933 * v5881)
  t133 = zext<?>(v5961)
  t134 = zext<?>(v5964)
  t135 = zext<?>(v5972)
  t136 = zext<?>(v5977)
  t137 = zext<?>(v5985)
  t138 = zext<?>(v5994)
  t139 = zext<?>(v5997)
  t140 = zext<?>(v6008)
  t141 = (v6016 * v5885)
  t142 = concat(0x0, ((v6031 == 1) ? 0x1 : 0x0))
  t143 = concat(0x0, (((~(v6048) & ~(v6052)) == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v6056)
  t145 = zext<?>(v6059)
  t146 = (v6068 << 0x16)
  t147 = (v6009 | v6070)
  t148 = zext<?>(v6084)
  t149 = zext<?>(v6087)
  t150 = zext<?>(v6102)
  t151 = zext<?>(v6105)
  t152 = concat(0x0, ((v6112 == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v6116)
  t154 = concat(0x0, (((~(v6133) & ~(v6137)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v6165)
  t156 = concat(0x0, ((v6172 == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v6176)
  t158 = zext<?>(v6184)
  t159 = zext<?>(v6192)
  t160 = (v6201 & v6077)
  t161 = (v6193 << 0x2c)
  t162 = (v6203 + v6210)
  t163 = (v5885 * v5937)
  t164 = (v6018 + v5953)
  t165 = (v6217 + v6229)
  t166 = (v5953 - v6247)
  t167 = (v6251 + v6225)
  t168 = (v6267 + 0x18)
  t169 = (v6269 & v6277)
  t170 = (v6259 * v6286)
  t171 = zext<?>(v6324)
  t172 = (v6325 << 0x24)
  t173 = (v6333 + v6279)
  t174 = (v6340 + v6229)
  t175 = (v6348 - v6288)
  t176 = (v6356 - v6247)
  t177 = (v6247 + v5945)
  t178 = (v6372 + v6288)
  t179 = (v6400 & v6402)
  t180 = (v6404 + v6404)
  t181 = (v6419 + v6402)
  t182 = (v6421 - v6411)
  t183 = (v6441 & v6439)
  t184 = (v6429 & v6439)
  t185 = (v6457 >> 0x26)
  t186 = (v6466 >> 0x25)
  t187 = zext<?>(v6475)
  t188 = zext<?>(v6491)
  t189 = (v6431 & v6439)
  t190 = zext<?>(v6515)
  t191 = zext<?>(v6548)
  t192 = (v6549 << 0x26)
  t193 = (v6557 | v6500)
  t194 = (v6730 - v6402)
  t195 = (v6744 | v6751)
  t196 = (v6753 | v6286)
  t197 = (v6762 | v6769)
  t198 = (v6778 * v6732)
  t199 = (v6785 + v6402)
  t200 = (v6808 - v6564)
  t201 = (v6818 - v6728)
  t202 = (v6828 * v6751)
  t203 = (v6769 | v6834)
  t204 = (v6840 | v6834)
  t205 = (v6892 * v6834)
  t206 = (v6898 * v6834)
  t207 = (v6834 * v6810)
  t208 = (v6564 + v6904)
  t209 = (v6916 - v6908)
  t210 = (v6904 + v6926)
  t211 = (v6810 - v6930)
  t212 = (v6728 + v6830)
  t213 = (v6965 - v6946)
  t214 = (v6830 + v6975)
  t215 = (v6820 - v6979)
  t216 = (v7006 + v6900)
  t217 = (v6900 - v7016)
  t218 = (v7085 + v7077)
  t219 = (v7114 - v6908)
  t220 = (v7116 - v6926)
  t221 = (v6926 + v6908)
  t222 = (v7146 + v7148)
  t223 = (v6938 - v7148)
  t224 = (v7166 - v6908)
  t225 = (v7168 + v7180)
  t226 = (v7187 - v6926)
  t227 = (v7203 - v7140)
  t228 = (v7158 * v7219)
  t229 = (v7150 + v7221)
  t230 = (v7211 - v7221)
  t231 = (v7241 + v7233)
  t232 = (v7280 - v7287)
  t233 = (v7289 - v6975)
  t234 = (v7313 + v7305)
  t235 = (v7287 + v6975)
  t236 = (v7329 + v7333)
  t237 = (v7343 - v7333)
  t238 = (v7353 - v7331)
  t239 = (v7355 - v6975)
  t240 = (v7371 - v7325)
  t241 = (v7345 * v7219)
  t242 = (v7335 + v7387)
  t243 = (v7379 - v7387)
  t244 = (v7434 * v7436)
  t245 = (v7442 * v7436)
  t246 = (v7450 * v7448)
  t247 = (v7452 + v7438)
  t248 = (v7444 * v7432)
  t249 = (v7468 * v7436)
  t250 = (v7491 >> 0x9)
  t251 = (v7436 * v7448)
  t252 = (v7470 + v7493)
  t253 = (v7504 + v7464)
  t254 = (v7500 + v7464)
  t255 = (v7456 + v7528)
  t256 = (v7520 - v7528)
  t257 = (v5863 | v6840)
  t258 = (v7550 | v7041)
  t259 = (v7552 * v7559)
  t260 = (v7565 * v7561)
  t261 = (v7561 * v7577)
  t262 = (v7579 + v7573)
  t263 = (v7605 | v7391)
  t264 = (v7607 * v7597)
  t265 = (v7614 + v7595)
  t266 = (v7620 - v7614)
  t267 = (v7659 * v7661)
  t268 = (v7548 * v7671)
  t269 = (v7678 + v7532)
  t270 = (v7567 + v7723)
  t271 = (v7754 - v7756)
  t272 = (v7493 - v7756)
  t273 = (v7758 + v7774)
  t274 = (v7784 * v7776)
  t275 = (v7766 - v7786)
  t276 = (v7790 + v7774)
  t277 = (v7776 - v7786)
  t278 = (v7812 - v7808)
  t279 = (v7820 * v7671)
  t280 = (v7786 + v6656)
  t281 = (v7832 + v7808)
  t282 = (v7840 + v7828)
  t283 = (v7907 + v4162)
  t284 = (v7391 | v7806)
  t285 = (v7951 + v7943)
  t286 = (v7953 * v7934)
  t287 = (v7943 - v7961)
  t288 = (v7973 + v7965)
  t289 = (v7995 + v7987)
  t290 = (v6894 + v2833)
  t291 = (v8009 + v7016)
  t292 = (v8025 + v7961)
  t293 = (v8057 + v8049)
  t294 = (v8059 + v5831)
  t295 = (v8277 * v8275)
  t296 = (v8283 >> 0x20)
  t297 = (v8292 >> 0x3c)
  t298 = zext<?>(v8303)
  t299 = (v8301 >> (zext<64>(extract<7:0>(v8294)) & 0x3f))
  t300 = (v8306 ^ v8279)
  t301 = (v8313 * v8275)
  t302 = (v8320 ^ v8273)
  t303 = (v8271 << 0x9)
  t304 = (v8331 | v8107)
  t305 = zext<?>(v8346)
  t306 = (v8285 >> (zext<64>(extract<7:0>(v8294)) & 0x3f))
  t307 = (v8279 ^ v8349)
  t308 = (v8356 * v8275)
  t309 = (v8363 ^ v8273)
  t310 = (v8374 * v8324)
  t311 = -(v8376)
  t312 = (v8392 * v8324)
  t313 = -(v8394)
  t314 = (v8410 * v8324)
  t315 = -(v8412)
  t316 = (v8428 * v8324)
  t317 = -(v8430)
  t318 = (v8446 * v8367)
  t319 = (v8452 ^ v8273)
  t320 = (v8454 ^ v8448)
  t321 = (v8468 * v8324)
  t322 = (v8474 - v8470)
  t323 = extract<63:56>(v2059)
  t324 = extract<55:48>(v2059)
  t325 = extract<47:40>(v2059)
  t326 = extract<39:32>(v2059)
  t327 = extract<31:24>(v2059)
  t328 = extract<23:16>(v2059)
  t329 = extract<15:8>(v2059)
  t330 = extract<63:56>(v2050)
  t331 = extract<55:48>(v2050)
  t332 = extract<47:40>(v2050)
  t333 = extract<39:32>(v2050)
  t334 = extract<31:24>(v2050)
  t335 = extract<23:16>(v2050)
  t336 = extract<15:8>(v2050)
  t337 = extract<63:56>(v2056)
  t338 = extract<55:48>(v2056)
  t339 = extract<47:40>(v2056)
  t340 = extract<39:32>(v2056)
  t341 = extract<31:24>(v2056)
  t342 = extract<23:16>(v2056)
  t343 = extract<15:8>(v2056)
  t344 = extract<63:56>(v2048)
  t345 = extract<55:48>(v2048)
  t346 = extract<47:40>(v2048)
  t347 = extract<39:32>(v2048)
  t348 = extract<31:24>(v2048)
  t349 = extract<23:16>(v2048)
  t350 = extract<15:8>(v2048)
  t351 = extract<63:56>(v2049)
  t352 = extract<55:48>(v2049)
  t353 = extract<47:40>(v2049)
  t354 = extract<39:32>(v2049)
  t355 = extract<31:24>(v2049)
  t356 = extract<23:16>(v2049)
  t357 = extract<15:8>(v2049)
  t358 = extract<63:56>(v2055)
  t359 = extract<55:48>(v2055)
  t360 = extract<47:40>(v2055)
  t361 = extract<39:32>(v2055)
  t362 = extract<31:24>(v2055)
  t363 = extract<23:16>(v2055)
  t364 = extract<15:8>(v2055)
  t365 = extract<63:56>(v2054)
  t366 = extract<55:48>(v2054)
  t367 = extract<47:40>(v2054)
  t368 = extract<39:32>(v2054)
  t369 = extract<31:24>(v2054)
  t370 = extract<23:16>(v2054)
  t371 = extract<15:8>(v2054)
  t372 = extract<63:56>(v2051)
  t373 = extract<55:48>(v2051)
  t374 = extract<47:40>(v2051)
  t375 = extract<39:32>(v2051)
  t376 = extract<31:24>(v2051)
  t377 = extract<23:16>(v2051)
  t378 = extract<15:8>(v2051)
  t379 = extract<63:56>(v2247)
  t380 = extract<55:48>(v2247)
  t381 = extract<47:40>(v2247)
  t382 = extract<39:32>(v2247)
  t383 = extract<31:24>(v2247)
  t384 = extract<23:16>(v2247)
  t385 = extract<15:8>(v2247)
  t386 = extract<63:56>(v2058)
  t387 = extract<55:48>(v2058)
  t388 = extract<47:40>(v2058)
  t389 = extract<39:32>(v2058)
  t390 = extract<31:24>(v2058)
  t391 = extract<23:16>(v2058)
  t392 = extract<15:8>(v2058)
  t393 = extract<63:56>(v2053)
  t394 = extract<55:48>(v2053)
  t395 = extract<47:40>(v2053)
  t396 = extract<39:32>(v2053)
  t397 = extract<31:24>(v2053)
  t398 = extract<23:16>(v2053)
  t399 = extract<15:8>(v2053)
  t400 = extract<63:56>(v2057)
  t401 = extract<55:48>(v2057)
  t402 = extract<47:40>(v2057)
  t403 = extract<39:32>(v2057)
  t404 = extract<31:24>(v2057)
  t405 = extract<23:16>(v2057)
  t406 = extract<15:8>(v2057)
  t407 = extract<63:56>(v2807)
  t408 = extract<55:48>(v2807)
  t409 = extract<47:40>(v2807)
  t410 = extract<39:32>(v2807)
  t411 = extract<31:24>(v2807)
  t412 = extract<23:16>(v2807)
  t413 = extract<15:8>(v2807)
  t414 = extract<63:56>(v2820)
  t415 = extract<55:48>(v2820)
  t416 = extract<47:40>(v2820)
  t417 = extract<39:32>(v2820)
  t418 = extract<31:24>(v2820)
  t419 = extract<23:16>(v2820)
  t420 = extract<15:8>(v2820)
  t421 = extract<63:56>(v2908)
  t422 = extract<55:48>(v2908)
  t423 = extract<47:40>(v2908)
  t424 = extract<39:32>(v2908)
  t425 = extract<31:24>(v2908)
  t426 = extract<23:16>(v2908)
  t427 = extract<15:8>(v2908)
  t428 = extract<63:56>(v2952)
  t429 = extract<55:48>(v2952)
  t430 = extract<47:40>(v2952)
  t431 = extract<39:32>(v2952)
  t432 = extract<31:24>(v2952)
  t433 = extract<23:16>(v2952)
  t434 = extract<15:8>(v2952)
  t435 = extract<63:56>(v2965)
  t436 = extract<55:48>(v2965)
  t437 = extract<47:40>(v2965)
  t438 = extract<39:32>(v2965)
  t439 = extract<31:24>(v2965)
  t440 = extract<23:16>(v2965)
  t441 = extract<15:8>(v2965)
  t442 = extract<63:56>(v2978)
  t443 = extract<55:48>(v2978)
  t444 = extract<47:40>(v2978)
  t445 = extract<39:32>(v2978)
  t446 = extract<31:24>(v2978)
  t447 = extract<23:16>(v2978)
  t448 = extract<15:8>(v2978)
  t449 = extract<63:56>(v2991)
  t450 = extract<55:48>(v2991)
  t451 = extract<47:40>(v2991)
  t452 = extract<39:32>(v2991)
  t453 = extract<31:24>(v2991)
  t454 = extract<23:16>(v2991)
  t455 = extract<15:8>(v2991)
  t456 = extract<63:56>(v3004)
  t457 = extract<55:48>(v3004)
  t458 = extract<47:40>(v3004)
  t459 = extract<39:32>(v3004)
  t460 = extract<31:24>(v3004)
  t461 = extract<23:16>(v3004)
  t462 = extract<15:8>(v3004)
  t463 = extract<63:56>(v3030)
  t464 = extract<55:48>(v3030)
  t465 = extract<47:40>(v3030)
  t466 = extract<39:32>(v3030)
  t467 = extract<31:24>(v3030)
  t468 = extract<23:16>(v3030)
  t469 = extract<15:8>(v3030)
  t470 = extract<63:56>(v3058)
  t471 = extract<55:48>(v3058)
  t472 = extract<47:40>(v3058)
  t473 = extract<39:32>(v3058)
  t474 = extract<31:24>(v3058)
  t475 = extract<23:16>(v3058)
  t476 = extract<15:8>(v3058)
  t477 = extract<63:56>(v3043)
  t478 = extract<55:48>(v3043)
  t479 = extract<47:40>(v3043)
  t480 = extract<39:32>(v3043)
  t481 = extract<31:24>(v3043)
  t482 = extract<23:16>(v3043)
  t483 = extract<15:8>(v3043)
  t484 = (v3706 - 0x10)
  t485 = extract<31:0>(v3695)
  t486 = (v3721 + zext<?>(v3715))
  t487 = extract<63:56>(v4162)
  t488 = extract<55:48>(v4162)
  t489 = extract<47:40>(v4162)
  t490 = extract<39:32>(v4162)
  t491 = extract<31:24>(v4162)
  t492 = extract<23:16>(v4162)
  t493 = extract<15:8>(v4162)
  t494 = (v4380 - v4387)
  t495 = (extract<31:0>(v4419) & extract<31:0>(v4327))
  t496 = extract<63:56>(v4422)
  t497 = extract<55:48>(v4422)
  t498 = extract<47:40>(v4422)
  t499 = extract<39:32>(v4422)
  t500 = extract<31:24>(v4421)
  t501 = extract<23:16>(v4421)
  t502 = extract<15:8>(v4421)
  t503 = (v5211 - v5218)
  t504 = (((v5134 == 1) ? 0x1 : 0x0) & 0x1)
  t505 = zext<?>(v5232)
  t506 = (extract<31:0>(v5230) & v5233)
  t507 = extract<63:56>(v5237)
  t508 = extract<55:48>(v5237)
  t509 = extract<47:40>(v5237)
  t510 = extract<39:32>(v5237)
  t511 = extract<31:24>(v5236)
  t512 = extract<23:16>(v5236)
  t513 = extract<15:8>(v5236)
  t514 = extract<63:56>(v5831)
  t515 = extract<55:48>(v5831)
  t516 = extract<47:40>(v5831)
  t517 = extract<39:32>(v5831)
  t518 = extract<31:24>(v5831)
  t519 = extract<23:16>(v5831)
  t520 = extract<15:8>(v5831)
  t521 = extract<63:56>(v5863)
  t522 = extract<55:48>(v5863)
  t523 = extract<47:40>(v5863)
  t524 = extract<39:32>(v5863)
  t525 = extract<31:24>(v5863)
  t526 = extract<23:16>(v5863)
  t527 = extract<15:8>(v5863)
  t528 = extract<63:56>(v5913)
  t529 = extract<55:48>(v5913)
  t530 = extract<47:40>(v5913)
  t531 = extract<39:32>(v5913)
  t532 = extract<31:24>(v5913)
  t533 = extract<23:16>(v5913)
  t534 = extract<15:8>(v5913)
  t535 = extract<31:0>(v5959)
  t536 = (v5961 | 0x1ff)
  t537 = extract<31:0>((v5959 + v5957))
  t538 = (v5972 & 0x3fffff)
  t539 = -(v5964)
  t540 = extract<31:0>((v5959 + v5986))
  t541 = (v5994 + 0x1ff)
  t542 = (v5997 & 0x3fffff)
  t543 = (v5977 - 0x1ff)
  t544 = (v6008 - v5977)
  t545 = extract<31:0>(v6037)
  t546 = (v6056 - extract<31:0>(v6054))
  t547 = extract<31:0>(v6006)
  t548 = (v6084 >> 0x16)
  t549 = (v6102 + v6087)
  t550 = (extract<31:0>(v6114) & extract<31:0>(v6037))
  t551 = (v6059 - v6105)
  t552 = (v6087 + extract<31:0>(v6054))
  t553 = (extract<31:0>(v6174) & extract<31:0>(v6054))
  t554 = (v6176 | extract<31:0>(v6156))
  t555 = (v6116 - v6184)
  t556 = (v6279 - 0x18)
  t557 = (extract<31:0>(v3695) + zext<?>(v6318))
  t558 = (extract<31:0>(v6468) & 0x1ab5811)
  t559 = (v6450 - v6443)
  t560 = (extract<31:0>(v6459) + zext<?>(v6485))
  t561 = (v6450 - v6500)
  t562 = (v6491 - (v6475 + zext<?>(v6509)))
  t563 = extract<63:56>(v5839)
  t564 = extract<55:48>(v5839)
  t565 = extract<47:40>(v5839)
  t566 = extract<39:32>(v5839)
  t567 = extract<31:24>(v5839)
  t568 = extract<23:16>(v5839)
  t569 = extract<15:8>(v5839)
  t570 = extract<63:56>(v6392)
  t571 = extract<55:48>(v6392)
  t572 = extract<47:40>(v6392)
  t573 = extract<39:32>(v6392)
  t574 = extract<31:24>(v6392)
  t575 = extract<23:16>(v6392)
  t576 = extract<15:8>(v6392)
  t577 = (v6515 + 0x2d5ac08)
  t578 = extract<63:56>(v6789)
  t579 = extract<55:48>(v6789)
  t580 = extract<47:40>(v6789)
  t581 = extract<39:32>(v6789)
  t582 = extract<31:24>(v6789)
  t583 = extract<23:16>(v6789)
  t584 = extract<15:8>(v6789)
  t585 = extract<63:56>((v5863 | v6840))
  t586 = extract<55:48>((v5863 | v6840))
  t587 = extract<47:40>((v5863 | v6840))
  t588 = extract<39:32>((v5863 | v6840))
  t589 = extract<31:24>((v5863 | v6840))
  t590 = extract<23:16>((v5863 | v6840))
  t591 = extract<15:8>((v5863 | v6840))
  t592 = extract<63:56>(v6865)
  t593 = extract<55:48>(v6865)
  t594 = extract<47:40>(v6865)
  t595 = extract<39:32>(v6865)
  t596 = extract<31:24>(v6865)
  t597 = extract<23:16>(v6865)
  t598 = extract<15:8>(v6865)
  t599 = extract<63:56>(v6946)
  t600 = extract<55:48>(v6946)
  t601 = extract<47:40>(v6946)
  t602 = extract<39:32>(v6946)
  t603 = extract<31:24>(v6946)
  t604 = extract<23:16>(v6946)
  t605 = extract<15:8>(v6946)
  t606 = extract<63:56>(v6987)
  t607 = extract<55:48>(v6987)
  t608 = extract<47:40>(v6987)
  t609 = extract<39:32>(v6987)
  t610 = extract<31:24>(v6987)
  t611 = extract<23:16>(v6987)
  t612 = extract<15:8>(v6987)
  t613 = extract<63:56>(v7016)
  t614 = extract<55:48>(v7016)
  t615 = extract<47:40>(v7016)
  t616 = extract<39:32>(v7016)
  t617 = extract<31:24>(v7016)
  t618 = extract<23:16>(v7016)
  t619 = extract<15:8>(v7016)
  t620 = extract<63:56>(v7041)
  t621 = extract<55:48>(v7041)
  t622 = extract<47:40>(v7041)
  t623 = extract<39:32>(v7041)
  t624 = extract<63:56>(v7059)
  t625 = extract<55:48>(v7059)
  t626 = extract<47:40>(v7059)
  t627 = extract<39:32>(v7059)
  t628 = extract<31:24>(v7059)
  t629 = extract<23:16>(v7059)
  t630 = extract<15:8>(v7059)
  t631 = extract<63:56>(v7257)
  t632 = extract<55:48>(v7257)
  t633 = extract<47:40>(v7257)
  t634 = extract<39:32>(v7257)
  t635 = extract<31:24>(v7257)
  t636 = extract<23:16>(v7257)
  t637 = extract<15:8>(v7257)
  t638 = extract<63:56>(v7413)
  t639 = extract<55:48>(v7413)
  t640 = extract<47:40>(v7413)
  t641 = extract<39:32>(v7413)
  t642 = extract<31:24>(v7413)
  t643 = extract<23:16>(v7413)
  t644 = extract<15:8>(v7413)
  t645 = extract<63:56>(v7628)
  t646 = extract<55:48>(v7628)
  t647 = extract<47:40>(v7628)
  t648 = extract<39:32>(v7628)
  t649 = extract<31:24>(v7628)
  t650 = extract<23:16>(v7628)
  t651 = extract<15:8>(v7628)
  t652 = extract<63:56>(v7682)
  t653 = extract<55:48>(v7682)
  t654 = extract<47:40>(v7682)
  t655 = extract<39:32>(v7682)
  t656 = extract<31:24>(v7682)
  t657 = extract<23:16>(v7682)
  t658 = extract<15:8>(v7682)
  t659 = extract<63:56>(v7701)
  t660 = extract<55:48>(v7701)
  t661 = extract<47:40>(v7701)
  t662 = extract<39:32>(v7701)
  t663 = extract<31:24>(v7701)
  t664 = extract<23:16>(v7701)
  t665 = extract<15:8>(v7701)
  t666 = extract<63:56>(v7735)
  t667 = extract<55:48>(v7735)
  t668 = extract<47:40>(v7735)
  t669 = extract<39:32>(v7735)
  t670 = extract<31:24>(v7735)
  t671 = extract<23:16>(v7735)
  t672 = extract<15:8>(v7735)
  t673 = extract<63:56>(v7848)
  t674 = extract<55:48>(v7848)
  t675 = extract<47:40>(v7848)
  t676 = extract<39:32>(v7848)
  t677 = extract<31:24>(v7848)
  t678 = extract<23:16>(v7848)
  t679 = extract<15:8>(v7848)
  t680 = extract<63:56>(v7867)
  t681 = extract<55:48>(v7867)
  t682 = extract<47:40>(v7867)
  t683 = extract<39:32>(v7867)
  t684 = extract<31:24>(v7867)
  t685 = extract<23:16>(v7867)
  t686 = extract<15:8>(v7867)
  t687 = extract<63:56>(v7886)
  t688 = extract<55:48>(v7886)
  t689 = extract<47:40>(v7886)
  t690 = extract<39:32>(v7886)
  t691 = extract<31:24>(v7886)
  t692 = extract<23:16>(v7886)
  t693 = extract<15:8>(v7886)
  t694 = extract<63:56>(v7915)
  t695 = extract<55:48>(v7915)
  t696 = extract<47:40>(v7915)
  t697 = extract<39:32>(v7915)
  t698 = extract<31:24>(v7915)
  t699 = extract<23:16>(v7915)
  t700 = extract<15:8>(v7915)
  t701 = extract<63:56>(v8123)
  t702 = extract<55:48>(v8123)
  t703 = extract<47:40>(v8123)
  t704 = extract<39:32>(v8123)
  t705 = extract<31:24>(v8123)
  t706 = extract<23:16>(v8123)
  t707 = extract<15:8>(v8123)
  t708 = extract<63:56>(v8127)
  t709 = extract<55:48>(v8127)
  t710 = extract<47:40>(v8127)
  t711 = extract<39:32>(v8127)
  t712 = extract<31:24>(v8127)
  t713 = extract<23:16>(v8127)
  t714 = extract<15:8>(v8127)
  t715 = extract<63:56>(v8147)
  t716 = extract<55:48>(v8147)
  t717 = extract<47:40>(v8147)
  t718 = extract<39:32>(v8147)
  t719 = extract<31:24>(v8147)
  t720 = extract<23:16>(v8147)
  t721 = extract<15:8>(v8147)
  t722 = extract<63:56>(v8137)
  t723 = extract<55:48>(v8137)
  t724 = extract<47:40>(v8137)
  t725 = extract<39:32>(v8137)
  t726 = extract<31:24>(v8137)
  t727 = extract<23:16>(v8137)
  t728 = extract<15:8>(v8137)
  t729 = extract<63:56>(v8143)
  t730 = extract<55:48>(v8143)
  t731 = extract<47:40>(v8143)
  t732 = extract<39:32>(v8143)
  t733 = extract<31:24>(v8143)
  t734 = extract<23:16>(v8143)
  t735 = extract<15:8>(v8143)
  t736 = extract<63:56>(v8101)
  t737 = extract<55:48>(v8101)
  t738 = extract<47:40>(v8101)
  t739 = extract<39:32>(v8101)
  t740 = extract<31:24>(v8101)
  t741 = extract<23:16>(v8101)
  t742 = extract<15:8>(v8101)
  t743 = extract<63:56>(v8135)
  t744 = extract<55:48>(v8135)
  t745 = extract<47:40>(v8135)
  t746 = extract<39:32>(v8135)
  t747 = extract<31:24>(v8135)
  t748 = extract<23:16>(v8135)
  t749 = extract<15:8>(v8135)
  t750 = extract<31:0>(v8294)
  t751 = extract<7:0>(v8470)
  t752 = (0x2 * extract<7:0>(v8470))
  t753 = (0x3 * extract<7:0>(v8470))
  t754 = (0x4 * extract<7:0>(v8470))
  t755 = (0x5 * extract<7:0>(v8470))
  t756 = (0x6 * extract<7:0>(v8470))
  t757 = (0x7 * extract<7:0>(v8470))
  t758 = (0x8 * extract<7:0>(v8470))
  t759 = (0x9 * extract<7:0>(v8470))
  t760 = (0xa * extract<7:0>(v8470))
  t761 = (0xb * extract<7:0>(v8470))
  t762 = (0xc * extract<7:0>(v8470))
  t763 = (0xd * extract<7:0>(v8470))
  t764 = (0xe * extract<7:0>(v8470))
  t765 = (0xf * extract<7:0>(v8470))
  t766 = (0x10 * extract<7:0>(v8470))
  t767 = (0x11 * extract<7:0>(v8470))
  t768 = (0x12 * extract<7:0>(v8470))
  t769 = (0x13 * extract<7:0>(v8470))
  t770 = (0x14 * extract<7:0>(v8470))
  t771 = (0x15 * extract<7:0>(v8470))
  t772 = (0x16 * extract<7:0>(v8470))
  t773 = (0x17 * extract<7:0>(v8470))
  t774 = (0x18 * extract<7:0>(v8470))
  t775 = (0x19 * extract<7:0>(v8470))
  t776 = (0x1a * extract<7:0>(v8470))
  t777 = (0x1b * extract<7:0>(v8470))
  t778 = (0x1c * extract<7:0>(v8470))
  t779 = (0x1d * extract<7:0>(v8470))
  t780 = (0x1e * extract<7:0>(v8470))
  t781 = (0x1f * extract<7:0>(v8470))
  t782 = (0x20 * extract<7:0>(v8470))
  t783 = (0x21 * extract<7:0>(v8470))
  t784 = (0x22 * extract<7:0>(v8470))
  t785 = (0x23 * extract<7:0>(v8470))
  t786 = (0x24 * extract<7:0>(v8470))
  t787 = (0x25 * extract<7:0>(v8470))
  t788 = (0x26 * extract<7:0>(v8470))
  t789 = (0x27 * extract<7:0>(v8470))
  t790 = (0x28 * extract<7:0>(v8470))
  t791 = (0x29 * extract<7:0>(v8470))
  t792 = (0x2a * extract<7:0>(v8470))
  t793 = (0x2b * extract<7:0>(v8470))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801c72ed: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18057fc33: mov rbp, rsp
    rbp = v2770;

    // 0x18057fc3d: mov r10, r12
    r10 = v2673;

    // 0x18057fc40: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18057fc4b: mov rbx, qword ptr [r12 + 8]
    rbx = v2059;

    // 0x18057fc54: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18057fc5d: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18057fc69: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x18057fc71: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x18057fca4: mov rdx, rax
    rdx = v2880;

    // 0x18057fcb7: mov rdx, qword ptr [r10 + 0x78]
    rdx = v2048;

    // 0x18057fcbf: imul rsi, r8
    rsi = v2900;

    // 0x18057fcd0: mov rdx, qword ptr [r10 + 0x80]
    rdx = v2049;

    // 0x18057fcde: mov rsi, qword ptr [r10 + 0xa0]
    rsi = v2055;

    // 0x18057fce9: mov r15, qword ptr [r10 + 0xb8]
    r15 = v2054;

    // 0x18057fcf7: mov rdx, qword ptr [r10 + 0xc8]
    rdx = v2051;

    // 0x18057fd05: mov r13, qword ptr [r10 + 0xf0]
    r13 = v2247;

    // 0x18057fd1e: mov r9, qword ptr [r10 + 0x120]
    r9 = v2058;

    // 0x18057fd29: mov r11, qword ptr [r10 + 0x138]
    r11 = v2053;

    // 0x18057fd30: mov rdx, qword ptr [r10 + 0x170]
    rdx = v2411;

    // 0x18057fd3e: mov r10, qword ptr [r10 + 0x178]
    r10 = v2057;

    // 0x18057fd67: mov rdx, rax
    rdx = v2880;

    // 0x18057fd7a: imul rsi, r8
    rsi = v3105;

    // 0x18057fd9f: mov rdx, rax
    rdx = v2880;

    // 0x18057fdb2: imul rsi, r8
    rsi = v3167;

    // 0x18057fdd7: mov rdx, rax
    rdx = v2880;

    // 0x18057fdea: imul rsi, r8
    rsi = v3229;

    // 0x18057fe0f: mov rdx, rax
    rdx = v2880;

    // 0x18057fe22: imul rsi, r8
    rsi = v3291;

    // 0x18057fe47: mov rdx, rax
    rdx = v2880;

    // 0x18057fe5a: imul rsi, r8
    rsi = v3353;

    // 0x18057fe7f: mov rdx, rax
    rdx = v2880;

    // 0x18057fe92: imul rsi, r8
    rsi = v3415;

    // 0x18057feb7: mov rdx, rax
    rdx = v2880;

    // 0x18057feca: imul rsi, r8
    rsi = v3477;

    // 0x18057feef: mov rdx, rax
    rdx = v2880;

    // 0x18057ff2c: imul rsi, r8
    rsi = v3539;

    // 0x18057ff4f: mov rsi, r9
    rsi = v3616;

    // 0x18057ff62: imul rdi, r8
    rdi = v3630;

    // 0x18057ff8e: mov r13, r11
    r13 = v3043;

    // 0x18057ff91: shr r13, 0x24
    r13 = t1;

    // 0x18057ff95: lea rcx, [r11 + 0x10]
    rcx = t2;

    // 0x18057ffa3: and rcx, rdx
    rcx = t3;

    // 0x18057ffaa: mov edx, r13d
    rdx = t4;

    // 0x18057ffad: adc edx, 0
    rdx = t5;

    // 0x18057ffb0: shl rdx, 0x24
    rdx = t6;

    // 0x18057ffb4: sub rcx, r9
    rcx = t7;

    // 0x18057ffb7: add rcx, rdx
    rcx = t8;

    // 0x18057ffd7: imul rdx, r8
    rdx = v3775;

    // 0x18058000c: add r10, rsi
    r10 = v3841;

    // 0x180580013: mov rax, qword ptr [rcx + r9]
    rax = v3557;

    // 0x18058004c: mov r15, rdi
    r15 = v3680;

    // 0x180580053: add rax, rdx
    rax = v3907;

    // 0x180580067: mov rdx, r14
    rdx = v2846;

    // 0x18058007a: mov rax, qword ptr [rbp - 0xc8]
    rax = v2991;

    // 0x180580081: mov r9, rax
    r9 = v3980;

    // 0x180580084: xor r9, rsi
    r9 = t9;

    // 0x180580087: imul r9, rsi
    r9 = t10;

    // 0x18058008b: mov rcx, r9
    rcx = v3991;

    // 0x18058008e: shr rcx, 0x3c
    rcx = t11;

    // 0x180580092: mov r11, r9
    r11 = v3991;

    // 0x180580095: shr r11, 0x20
    r11 = t12;

    // 0x180580099: shr r11, cl
    r11 = t13;

    // 0x1805800a9: mov rdi, rcx
    rdi = v4022;

    // 0x1805800ac: xor r11, r9
    r11 = t14;

    // 0x1805800af: imul r11, rsi
    r11 = t15;

    // 0x1805800b3: mov r14, r11
    r14 = v4039;

    // 0x1805800c0: mov rsi, rax
    rsi = v3980;

    // 0x1805800c3: xor rsi, rdx
    rsi = t16;

    // 0x1805800c6: imul rsi, rdx
    rsi = t17;

    // 0x1805800ca: mov rcx, rsi
    rcx = v4056;

    // 0x1805800cd: shr rcx, 0x3c
    rcx = t18;

    // 0x1805800d1: mov r9, rsi
    r9 = v4056;

    // 0x1805800d4: shr r9, 0x20
    r9 = t19;

    // 0x1805800d8: shr r9, cl
    r9 = t20;

    // 0x1805800db: xor r9, rsi
    r9 = t21;

    // 0x1805800e8: mov r11, rax
    r11 = v3980;

    // 0x1805800eb: xor r11, rsi
    r11 = t22;

    // 0x1805800ee: imul r11, rsi
    r11 = t23;

    // 0x1805800f2: mov rcx, r11
    rcx = v4103;

    // 0x1805800f5: shr rcx, 0x3c
    rcx = t24;

    // 0x1805800f9: mov rbx, r11
    rbx = v4103;

    // 0x1805800fc: shr rbx, 0x20
    rbx = t25;

    // 0x180580100: shr rbx, cl
    rbx = t26;

    // 0x180580103: imul r9, rdx
    r9 = t27;

    // 0x180580107: xor rbx, r11
    rbx = t28;

    // 0x18058010a: imul rbx, rsi
    rbx = t29;

    // 0x180580116: xor r14, r9
    r14 = t30;

    // 0x18058012a: add rsi, r14
    rsi = t31;

    // 0x18058012d: xor rbx, r9
    rbx = t32;

    // 0x18058013c: xor r11, rbx
    r11 = t33;

    // 0x18058013f: setne cl
    rcx = t34;

    // 0x180580150: mov rbx, rax
    rbx = v3980;

    // 0x180580153: xor rbx, rdx
    rbx = t35;

    // 0x180580156: imul rbx, rdx
    rbx = t36;

    // 0x18058015a: mov rcx, rbx
    rcx = v4237;

    // 0x18058015d: shr rcx, 0x3c
    rcx = t37;

    // 0x180580161: mov r14, rbx
    r14 = v4237;

    // 0x180580164: shr r14, 0x20
    r14 = t38;

    // 0x180580168: shr r14, cl
    r14 = t39;

    // 0x18058016b: xor r14, rbx
    r14 = t40;

    // 0x18058016e: imul r14, rdx
    r14 = t41;

    // 0x180580172: xor r14, r9
    r14 = t42;

    // 0x180580181: xor rcx, r14
    rcx = t43;

    // 0x180580184: setne dl
    rdx = t44;

    // 0x18058018d: or rcx, r11
    rcx = t45;

    // 0x180580190: sete bl
    rbx = t46;

    // 0x18058019d: mov r14, rax
    r14 = v3980;

    // 0x1805801a0: xor r14, r11
    r14 = t47;

    // 0x1805801a3: imul r14, r11
    r14 = t48;

    // 0x1805801a7: mov rcx, r14
    rcx = v4340;

    // 0x1805801aa: shr rcx, 0x3c
    rcx = t49;

    // 0x1805801ae: mov r15, r14
    r15 = v4340;

    // 0x1805801b1: shr r15, 0x20
    r15 = t50;

    // 0x1805801b5: shr r15, cl
    r15 = t51;

    // 0x1805801b8: xor r15, r14
    r15 = t52;

    // 0x1805801bb: imul r15, r11
    r15 = t53;

    // 0x1805801bf: xor r15, r9
    r15 = t54;

    // 0x1805801d1: setne al
    rax = t55;

    // 0x1805801dd: sete al
    rax = t56;

    // 0x1805801e0: and eax, ebx
    rax = t57;

    // 0x1805801e2: mov rdi, rax
    rdi = v4422;

    // 0x1805801f3: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3045;

    // 0x1805801fa: mov rbx, rdx
    rbx = v4444;

    // 0x1805801fd: xor rbx, r11
    rbx = v4442;

    // 0x180580204: mov rcx, rbx
    rcx = v4455;

    // 0x18058020b: mov r9, rbx
    r9 = v4455;

    // 0x18058021f: mov rax, rdx
    rax = v4444;

    // 0x180580222: xor rax, r14
    rax = v4484;

    // 0x180580229: mov rcx, rax
    rcx = v4495;

    // 0x180580230: mov r15, rax
    r15 = v4495;

    // 0x180580262: mov rbx, rdx
    rbx = v4444;

    // 0x180580265: xor rbx, rax
    rbx = v4562;

    // 0x18058026c: mov rcx, rbx
    rcx = v4573;

    // 0x180580273: mov r14, rbx
    r14 = v4573;

    // 0x180580294: imul rsi, rdi
    rsi = t58;

    // 0x1805802ac: sub r14, rsi
    r14 = t59;

    // 0x1805802af: imul r14, rcx
    r14 = v4655;

    // 0x1805802c3: mov rbx, rdx
    rbx = v4444;

    // 0x1805802c6: xor rbx, r11
    rbx = v4676;

    // 0x1805802cd: mov rcx, rbx
    rcx = v4687;

    // 0x1805802d4: mov r15, rbx
    r15 = v4687;

    // 0x180580306: mov rdi, rcx
    rdi = v4757;

    // 0x18058031a: mov r8, rdx
    r8 = v4444;

    // 0x18058031d: xor r8, rax
    r8 = v4777;

    // 0x180580324: mov rcx, r8
    rcx = v4788;

    // 0x18058032b: mov r11, r8
    r11 = v4788;

    // 0x18058033f: add r14, rsi
    r14 = t60;

    // 0x180580342: sub r11, r14
    r11 = t61;

    // 0x18058034f: add r8, r11
    r8 = t62;

    // 0x180580374: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3058;

    // 0x18058037b: mov rsi, rdi
    rsi = v4890;

    // 0x18058037e: xor rsi, rax
    rsi = t63;

    // 0x180580381: imul rsi, rax
    rsi = t64;

    // 0x180580385: mov rcx, rsi
    rcx = v4901;

    // 0x180580388: shr rcx, 0x3c
    rcx = t65;

    // 0x18058038c: mov r9, rsi
    r9 = v4901;

    // 0x18058038f: shr r9, 0x20
    r9 = t66;

    // 0x180580393: shr r9, cl
    r9 = t67;

    // 0x180580396: add r8, r14
    r8 = v4835;

    // 0x180580399: xor r9, rsi
    r9 = t68;

    // 0x18058039c: imul r9, rax
    r9 = t69;

    // 0x1805803aa: mov r11, rdi
    r11 = v4890;

    // 0x1805803ad: xor r11, rax
    r11 = t70;

    // 0x1805803b0: imul r11, rax
    r11 = t71;

    // 0x1805803b4: mov rcx, r11
    rcx = v4960;

    // 0x1805803b7: shr rcx, 0x3c
    rcx = t72;

    // 0x1805803bb: mov rsi, r11
    rsi = v4960;

    // 0x1805803be: shr rsi, 0x20
    rsi = t73;

    // 0x1805803c2: shr rsi, cl
    rsi = t74;

    // 0x1805803c5: xor rsi, r11
    rsi = t75;

    // 0x1805803c8: imul rsi, rax
    rsi = t76;

    // 0x1805803cc: xor r9, rsi
    r9 = t77;

    // 0x1805803d9: mov r11, rdi
    r11 = v4890;

    // 0x1805803dc: xor r11, rax
    r11 = t78;

    // 0x1805803df: imul r11, rax
    r11 = t79;

    // 0x1805803e3: mov rcx, r11
    rcx = v5018;

    // 0x1805803e6: shr rcx, 0x3c
    rcx = t80;

    // 0x1805803ea: mov r14, r11
    r14 = v5018;

    // 0x1805803ed: shr r14, 0x20
    r14 = t81;

    // 0x1805803f1: shr r14, cl
    r14 = t82;

    // 0x1805803fe: xor rcx, r9
    rcx = t83;

    // 0x180580401: xor r14, r11
    r14 = t84;

    // 0x180580404: imul r14, rax
    r14 = t85;

    // 0x180580408: xor r14, rsi
    r14 = t86;

    // 0x180580415: xor rax, r14
    rax = t87;

    // 0x18058041e: mov r14, r8
    r14 = v4930;

    // 0x180580421: neg r14
    r14 = t88;

    // 0x18058042e: sub r9, r8
    r9 = t89;

    // 0x18058043c: imul r9, rdx
    r9 = v5104;

    // 0x180580440: or rax, rcx
    rax = t90;

    // 0x180580443: sete r11b
    r11 = t91;

    // 0x180580451: mov rax, rdi
    rax = v4890;

    // 0x180580454: xor rax, rdx
    rax = t92;

    // 0x180580457: imul rax, rdx
    rax = t93;

    // 0x18058045b: mov rcx, rax
    rcx = v5149;

    // 0x18058045e: shr rcx, 0x3c
    rcx = t94;

    // 0x180580462: mov r15, rax
    r15 = v5149;

    // 0x180580465: shr r15, 0x20
    r15 = t95;

    // 0x180580469: shr r15, cl
    r15 = t96;

    // 0x180580476: mov r12, qword ptr [rbp - 0x20]
    r12 = v3932;

    // 0x18058047e: xor r15, rax
    r15 = t97;

    // 0x180580481: imul r15, rdx
    r15 = t98;

    // 0x180580485: and r11b, bl
    r11 = t99;

    // 0x180580488: xor r15, rsi
    r15 = t100;

    // 0x18058049d: sete cl
    rcx = t101;

    // 0x1805804a0: movzx eax, r11b
    rax = t102;

    // 0x1805804a4: and ecx, eax
    rcx = t103;

    // 0x1805804a6: mov r11, rcx
    r11 = v5237;

    // 0x1805804b7: xor rdi, rax
    rdi = t104;

    // 0x1805804ba: imul rdi, rax
    rdi = t105;

    // 0x1805804be: mov rcx, rdi
    rcx = v5266;

    // 0x1805804c1: shr rcx, 0x3c
    rcx = t106;

    // 0x1805804c5: mov r10, rdi
    r10 = v5266;

    // 0x1805804c8: shr r10, 0x20
    r10 = t107;

    // 0x1805804cc: shr r10, cl
    r10 = t108;

    // 0x1805804cf: xor r10, rdi
    r10 = t109;

    // 0x1805804d2: imul r10, rax
    r10 = t110;

    // 0x1805804d6: xor r10, rsi
    r10 = t111;

    // 0x1805804e3: add rax, r10
    rax = t112;

    // 0x1805804e6: mov r12, r14
    r12 = v5094;

    // 0x1805804e9: sub r12, r9
    r12 = t113;

    // 0x1805804ec: add rax, r12
    rax = t114;

    // 0x1805804ef: imul rax, r11
    rax = t115;

    // 0x1805804f3: add r9, rax
    r9 = t116;

    // 0x1805804f6: sub r14, r9
    r14 = t117;

    // 0x180580503: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3865;

    // 0x18058050a: mov r11, r15
    r11 = v5363;

    // 0x180580514: mov rcx, r11
    rcx = v5374;

    // 0x18058051b: mov rbx, r11
    rbx = v5374;

    // 0x18058052f: add r10, r14
    r10 = t118;

    // 0x180580543: mov r11, r15
    r11 = v5363;

    // 0x180580546: mov rdi, r15
    rdi = v5363;

    // 0x180580550: mov rcx, r11
    rcx = v5437;

    // 0x180580557: mov r14, r11
    r14 = v5437;

    // 0x180580582: mov r14, r15
    r14 = v5363;

    // 0x18058058c: mov rcx, r14
    rcx = v5504;

    // 0x180580593: mov r15, r14
    r15 = v5504;

    // 0x18058059a: shr r15, cl
    r15 = v5519;

    // 0x1805805b4: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2848;

    // 0x1805805b8: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3680;

    // 0x1805805e1: mov r15, rdi
    r15 = v5428;

    // 0x1805805eb: mov rcx, rdi
    rcx = v5615;

    // 0x1805805f2: mov r14, rdi
    r14 = v5615;

    // 0x180580623: mov rdi, r15
    rdi = v5606;

    // 0x18058062d: mov rcx, rdi
    rcx = v5692;

    // 0x180580634: mov r14, rdi
    r14 = v5692;

    // 0x180580652: add r14, r12
    r14 = t119;

    // 0x180580655: sub r14, rax
    r14 = t120;

    // 0x180580658: sub r14, r10
    r14 = v5767;

    // 0x180580665: add rax, r14
    rax = t121;

    // 0x180580668: add r8, qword ptr [rbp - 0xe0]
    r8 = t122;

    // 0x18058066f: add r8, r9
    r8 = t123;

    // 0x180580672: add r8, r10
    r8 = v5801;

    // 0x18058067f: add rcx, r8
    rcx = t124;

    // 0x180580686: add rcx, rax
    rcx = v5819;

    // 0x180580689: mov r12, rcx
    r12 = v5831;

    // 0x180580693: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4300;

    // 0x180580697: or rcx, qword ptr [rbp - 0x38]
    rcx = t125;

    // 0x18058069b: mov rax, qword ptr [rbp - 8]
    rax = v4213;

    // 0x18058069f: or rax, rcx
    rax = t126;

    // 0x1805806b4: mov r14, qword ptr [rbp - 0x28]
    r14 = v2820;

    // 0x1805806b8: imul rsi, r14
    rsi = t127;

    // 0x1805806bc: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4757;

    // 0x1805806c3: or rcx, qword ptr [rbp - 0x30]
    rcx = v4635;

    // 0x1805806cb: mov rdi, rcx
    rdi = v5893;

    // 0x1805806ce: or rdi, rax
    rdi = t128;

    // 0x1805806d5: mov rax, rdi
    rax = v5913;

    // 0x1805806d8: imul rax, r14
    rax = t129;

    // 0x1805806e6: mov rcx, rax
    rcx = v5933;

    // 0x1805806e9: imul rcx, rdi
    rcx = t130;

    // 0x1805806ed: add rcx, rsi
    rcx = t131;

    // 0x1805806f0: imul rax, rdx
    rax = t132;

    // 0x1805806f9: mov r10, qword ptr [rbp - 0x80]
    r10 = v3030;

    // 0x1805806fd: mov edx, r10d
    rdx = t133;

    // 0x180580700: or edx, esi
    rdx = t134;

    // 0x180580702: lea ebx, [r10 + rsi]
    rbx = t135;

    // 0x18058070c: and ebx, r9d
    rbx = t136;

    // 0x18058070f: neg edx
    rdx = t137;

    // 0x180580711: lea r8d, [r10 + rdx]
    r8 = t138;

    // 0x180580715: add r8d, 0x1ff
    r8 = t139;

    // 0x18058071c: mov r15, r10
    r15 = v5959;

    // 0x18058071f: and r8d, r9d
    r8 = t140;

    // 0x180580726: imul rdx, r14
    rdx = t141;

    // 0x18058072f: setb r10b
    r10 = t142;

    // 0x180580738: seta sil
    rsi = t143;

    // 0x18058073c: mov r11d, r10d
    r11 = t144;

    // 0x18058073f: sub r11d, esi
    r11 = t145;

    // 0x180580742: mov r9, r11
    r9 = v6060;

    // 0x180580745: shl r9, 0x16
    r9 = t146;

    // 0x180580749: or r8, r9
    r8 = t147;

    // 0x18058074c: mov ebx, r15d
    rbx = t148;

    // 0x18058074f: shr ebx, 0x16
    rbx = t149;

    // 0x180580755: mov r15d, r10d
    r15 = t150;

    // 0x180580758: add r15d, ebx
    r15 = t151;

    // 0x18058075b: sete r9b
    r9 = t152;

    // 0x18058075f: and r9d, r10d
    r9 = t153;

    // 0x18058076f: mov r15, qword ptr [rbp - 0x40]
    r15 = v4147;

    // 0x180580773: mov r11, qword ptr [r15 + r11]
    r11 = v5180;

    // 0x18058077b: seta r10b
    r10 = t154;

    // 0x180580782: add ebx, esi
    rbx = t155;

    // 0x180580784: sete r15b
    r15 = t156;

    // 0x180580788: and r15d, esi
    r15 = t157;

    // 0x18058078b: or r15d, r10d
    r15 = t158;

    // 0x18058078e: sub r9d, r15d
    r9 = t159;

    // 0x18058079b: and rsi, r8
    rsi = t160;

    // 0x18058079e: shl r9, 0x2c
    r9 = t161;

    // 0x1805807a2: add rsi, r9
    rsi = t162;

    // 0x1805807a5: imul r14, rdi
    r14 = t163;

    // 0x1805807a9: add rdx, rax
    rdx = t164;

    // 0x1805807ac: add rsi, rdx
    rsi = t165;

    // 0x1805807af: mov rbx, qword ptr [rbp - 0x98]
    rbx = v5112;

    // 0x1805807b6: imul rsi, rbx
    rsi = v6237;

    // 0x1805807ba: sub rax, rsi
    rax = t166;

    // 0x1805807bd: add rax, r14
    rax = t167;

    // 0x1805807c0: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3043;

    // 0x1805807c4: add rdi, 0x18
    rdi = t168;

    // 0x1805807d2: and rdi, r8
    rdi = t169;

    // 0x1805807d5: mov r14, qword ptr [rbp - 0x20]
    r14 = v5237;

    // 0x1805807d9: imul rax, r14
    rax = t170;

    // 0x1805807dd: mov r11, qword ptr [rbp - 0x18]
    r11 = v5723;

    // 0x1805807e1: mov r8, r11
    r8 = v6292;

    // 0x1805807e4: mov r10, qword ptr [rbp - 0x90]
    r10 = v5571;

    // 0x1805807eb: or r8, r10
    r8 = v6296;

    // 0x1805807f6: adc r13d, 0
    r13 = t171;

    // 0x1805807fa: shl r13, 0x24
    r13 = t172;

    // 0x1805807fe: add r13, rdi
    r13 = t173;

    // 0x180580801: add r13, rdx
    r13 = t174;

    // 0x180580804: sub r13, rax
    r13 = t175;

    // 0x180580807: sub r13, rsi
    r13 = t176;

    // 0x18058080a: add rsi, rcx
    rsi = t177;

    // 0x18058080d: add rsi, rax
    rsi = t178;

    // 0x180580814: add rsi, r13
    rsi = v6380;

    // 0x180580821: mov r9, qword ptr [rbp - 0x58]
    r9 = v2908;

    // 0x180580825: and rcx, r9
    rcx = t179;

    // 0x180580828: add rcx, rcx
    rcx = t180;

    // 0x180580835: add rax, r9
    rax = t181;

    // 0x180580838: mov rdx, rax
    rdx = v6421;

    // 0x18058083b: sub rax, rcx
    rax = t182;

    // 0x180580848: mov rdi, r9
    rdi = v6402;

    // 0x18058084b: and rdi, rcx
    rdi = t183;

    // 0x18058084e: and rdx, rcx
    rdx = t184;

    // 0x180580851: mov r13, r9
    r13 = v6402;

    // 0x180580854: shr r13, 0x26
    r13 = t185;

    // 0x180580858: mov r8, r9
    r8 = v6402;

    // 0x18058085b: shr r8, 0x25
    r8 = t186;

    // 0x18058085f: and r8d, 0x1ab5811
    r8 = t187;

    // 0x180580869: adc r13d, 0
    r13 = t188;

    // 0x18058086d: and rax, rcx
    rax = t189;

    // 0x180580873: sbb r13d, r8d
    r13 = t190;

    // 0x180580876: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2792;

    // 0x180580884: add r13d, 0x2d5ac08
    r13 = t191;

    // 0x18058088b: shl r13, 0x26
    r13 = t192;

    // 0x18058088f: or r13, rax
    r13 = t193;

    // 0x18058089c: mov r12, qword ptr [rbp - 0x78]
    r12 = v2848;

    // 0x180580914: mov r12, rsi
    r12 = v6721;

    // 0x180580917: mov rax, qword ptr [rbp - 0x60]
    rax = v3004;

    // 0x18058091b: sub rax, r9
    rax = t194;

    // 0x18058091e: mov rdi, rbx
    rdi = v6245;

    // 0x180580921: mov rcx, rbx
    rcx = v6245;

    // 0x180580924: or rcx, r10
    rcx = v6742;

    // 0x180580927: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4422;

    // 0x18058092b: or rcx, rdx
    rcx = t195;

    // 0x18058092e: mov rsi, r14
    rsi = v6286;

    // 0x180580931: or rcx, r14
    rcx = t196;

    // 0x180580934: mov r10, qword ptr [rbp - 0x10]
    r10 = v5893;

    // 0x180580938: or rcx, r10
    rcx = t197;

    // 0x18058093b: or rcx, r11
    rcx = v6771;

    // 0x18058093e: imul rcx, rax
    rcx = t198;

    // 0x180580942: add rcx, r9
    rcx = t199;

    // 0x180580949: mov rbx, r9
    rbx = v6402;

    // 0x18058094c: sub rbx, r13
    rbx = t200;

    // 0x18058094f: mov r8, qword ptr [rbp - 0x88]
    r8 = v2952;

    // 0x180580956: sub r8, r12
    r8 = t201;

    // 0x180580959: mov rcx, r8
    rcx = v6820;

    // 0x18058095c: imul rcx, rdx
    rcx = t202;

    // 0x180580960: mov r9, rdx
    r9 = v6751;

    // 0x180580963: mov rax, qword ptr [rbp - 0x30]
    rax = v4635;

    // 0x180580967: mov r11, rax
    r11 = v6836;

    // 0x18058096a: or r11, rdi
    r11 = v6838;

    // 0x18058096d: mov rdx, rdi
    rdx = v6740;

    // 0x180580974: or r10, r9
    r10 = t203;

    // 0x18058097b: or r11, r9
    r11 = t204;

    // 0x18058097e: mov r15, r11
    r15 = v6883;

    // 0x18058098b: imul r14, r9
    r14 = t205;

    // 0x180580999: imul r10, r9
    r10 = t206;

    // 0x18058099d: imul r9, rbx
    r9 = t207;

    // 0x1805809a1: add r13, r9
    r13 = t208;

    // 0x1805809a4: mov r11, qword ptr [rbp - 0x68]
    r11 = v2807;

    // 0x1805809a8: sub r11, r13
    r11 = t209;

    // 0x1805809ab: imul r11, rax
    r11 = v6918;

    // 0x1805809af: add r9, r11
    r9 = t210;

    // 0x1805809b2: sub rbx, r9
    rbx = t211;

    // 0x1805809b5: add r12, rcx
    r12 = t212;

    // 0x1805809bc: mov r9, qword ptr [rbp - 0x70]
    r9 = v2965;

    // 0x1805809c0: sub r9, r12
    r9 = t213;

    // 0x1805809c3: imul r9, rax
    r9 = v6967;

    // 0x1805809c7: add rcx, r9
    rcx = t214;

    // 0x1805809ca: sub r8, rcx
    r8 = t215;

    // 0x1805809de: add rcx, r10
    rcx = t216;

    // 0x1805809e1: imul rcx, rax
    rcx = v7008;

    // 0x1805809e9: mov rdi, r8
    rdi = v6987;

    // 0x1805809ec: mov rax, qword ptr [rbp - 0xb0]
    rax = v4757;

    // 0x1805809f7: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2792;

    // 0x1805809fe: or rsi, rax
    rsi = v6760;

    // 0x180580a05: or r15, rax
    r15 = v6890;

    // 0x180580a0c: sub r10, rcx
    r10 = t217;

    // 0x180580a19: add rcx, r10
    rcx = t218;

    // 0x180580a28: mov rsi, qword ptr [rbp - 0x110]
    rsi = v2978;

    // 0x180580a2f: sub rsi, r13
    rsi = t219;

    // 0x180580a32: sub rsi, r11
    rsi = t220;

    // 0x180580a35: sub rsi, rax
    rsi = v7124;

    // 0x180580a38: imul rsi, rdx
    rsi = v7132;

    // 0x180580a3c: mov r15, rdx
    r15 = v6847;

    // 0x180580a3f: lea rcx, [r11 + r13]
    rcx = t221;

    // 0x180580a43: lea rdx, [rax + rsi]
    rdx = v7140;

    // 0x180580a47: add rcx, rdx
    rcx = t222;

    // 0x180580a4a: sub rbx, rdx
    rbx = t223;

    // 0x180580a4d: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2846;

    // 0x180580a54: sub rdx, r13
    rdx = t224;

    // 0x180580a61: mov r8, qword ptr [rbp - 0x78]
    r8 = v2848;

    // 0x180580a68: add rdx, r13
    rdx = t225;

    // 0x180580a6b: sub rdx, r11
    rdx = t226;

    // 0x180580a6e: sub rdx, rax
    rdx = v7195;

    // 0x180580a71: sub rdx, rsi
    rdx = t227;

    // 0x180580a74: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5237;

    // 0x180580a78: imul rbx, rsi
    rbx = t228;

    // 0x180580a7c: add rcx, rbx
    rcx = t229;

    // 0x180580a7f: sub rdx, rbx
    rdx = t230;

    // 0x180580a8c: add rax, rdx
    rax = t231;

    // 0x180580a8f: mov r11, qword ptr [rbp - 0x28]
    r11 = v6298;

    // 0x180580a97: add rax, rcx
    rax = v7225;

    // 0x180580aa9: mov r13, r8
    r13 = v7178;

    // 0x180580aaf: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6946;

    // 0x180580ab3: sub rax, rdx
    rax = t232;

    // 0x180580ab6: sub rax, r9
    rax = t233;

    // 0x180580ab9: sub rax, rdi
    rax = v7297;

    // 0x180580ac6: add rcx, rax
    rcx = t234;

    // 0x180580ac9: mov rbx, r15
    rbx = v7144;

    // 0x180580acc: imul rcx, r15
    rcx = v7315;

    // 0x180580ad0: lea rax, [rdx + r9]
    rax = t235;

    // 0x180580ad4: mov r15, rdx
    r15 = v7287;

    // 0x180580ad7: lea rdx, [rdi + rcx]
    rdx = v7325;

    // 0x180580adb: add rax, rdx
    rax = t236;

    // 0x180580ade: mov r8, qword ptr [rbp - 0x88]
    r8 = v6987;

    // 0x180580ae5: sub r8, rdx
    r8 = t237;

    // 0x180580ae8: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6143;

    // 0x180580aec: sub rdx, r15
    rdx = t238;

    // 0x180580aef: sub rdx, r9
    rdx = t239;

    // 0x180580af2: sub rdx, rdi
    rdx = v7363;

    // 0x180580af5: sub rdx, rcx
    rdx = t240;

    // 0x180580af8: imul r8, rsi
    r8 = t241;

    // 0x180580afc: mov r15, rsi
    r15 = v7219;

    // 0x180580aff: add rax, r8
    rax = t242;

    // 0x180580b02: sub rdx, r8
    rdx = t243;

    // 0x180580b09: add rdx, rax
    rdx = v7393;

    // 0x180580b22: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2991;

    // 0x180580b29: imul rcx, r8
    rcx = t244;

    // 0x180580b2d: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5913;

    // 0x180580b31: imul rsi, r8
    rsi = t245;

    // 0x180580b3f: mov rdx, rsi
    rdx = v7444;

    // 0x180580b42: imul rdx, rdi
    rdx = t246;

    // 0x180580b46: add rdx, rcx
    rdx = t247;

    // 0x180580b49: imul rsi, rax
    rsi = t248;

    // 0x180580b51: imul rax, r8
    rax = t249;

    // 0x180580b55: mov rcx, r13
    rcx = v7278;

    // 0x180580b5e: mov r11, qword ptr [rbp - 0x80]
    r11 = v3030;

    // 0x180580b62: shr r11, cl
    r11 = t250;

    // 0x180580b65: imul r8, rdi
    r8 = t251;

    // 0x180580b69: add rax, r11
    rax = t252;

    // 0x180580b6c: add rax, rsi
    rax = t253;

    // 0x180580b6f: add r8, rsi
    r8 = t254;

    // 0x180580b72: imul rax, rbx
    rax = v7512;

    // 0x180580b76: add rdx, rax
    rdx = t255;

    // 0x180580b79: sub r8, rax
    r8 = t256;

    // 0x180580b7c: mov r13, r8
    r13 = v7540;

    // 0x180580b7f: mov r9, qword ptr [rbp - 8]
    r9 = t257;

    // 0x180580b83: or r9, qword ptr [rbp - 0x58]
    r9 = t258;

    // 0x180580b87: mov r8, qword ptr [rbp - 0x118]
    r8 = v3017;

    // 0x180580b8e: imul r9, r8
    r9 = t259;

    // 0x180580b9c: imul rsi, r9
    rsi = t260;

    // 0x180580bb8: imul r9, rax
    r9 = t261;

    // 0x180580bbc: add r9, rcx
    r9 = t262;

    // 0x180580bbf: mov rax, r9
    rax = v7583;

    // 0x180580bc2: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3045;

    // 0x180580bc9: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v6675;

    // 0x180580bd3: mov rbx, qword ptr [rbp - 0x68]
    rbx = v7059;

    // 0x180580bd7: or rbx, r15
    rbx = t263;

    // 0x180580bda: imul rbx, rcx
    rbx = t264;

    // 0x180580bde: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3865;

    // 0x180580be8: lea rcx, [rbx + rdi]
    rcx = t265;

    // 0x180580bf0: sub r9, rbx
    r9 = t266;

    // 0x180580bf3: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6298;

    // 0x180580c09: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3058;

    // 0x180580c10: imul rdi, rcx
    rdi = t267;

    // 0x180580c18: or rbx, r15
    rbx = v7391;

    // 0x180580c1b: imul r13, rbx
    r13 = t268;

    // 0x180580c1f: add r13, rdx
    r13 = t269;

    // 0x180580c2a: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6789;

    // 0x180580c47: add rsi, rdx
    rsi = t270;

    // 0x180580c4a: add rax, rsi
    rax = v7727;

    // 0x180580c55: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3030;

    // 0x180580c59: mov rax, qword ptr [rbp - 0xf8]
    rax = v6635;

    // 0x180580c60: sub rdx, rax
    rdx = t271;

    // 0x180580c63: sub r11, rax
    r11 = t272;

    // 0x180580c70: add rdx, rax
    rdx = t273;

    // 0x180580c73: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6865;

    // 0x180580c77: imul rsi, rdx
    rsi = t274;

    // 0x180580c7b: sub r11, rsi
    r11 = t275;

    // 0x180580c7e: add r11, rax
    r11 = t276;

    // 0x180580c81: mov r8, qword ptr [rbp - 0x98]
    r8 = v5112;

    // 0x180580c88: imul r11, r8
    r11 = v7798;

    // 0x180580c8c: sub rdx, rsi
    rdx = t277;

    // 0x180580c8f: sub rdx, r11
    rdx = t278;

    // 0x180580c92: imul rdx, rbx
    rdx = t279;

    // 0x180580c96: add rsi, qword ptr [rbp - 0x50]
    rsi = t280;

    // 0x180580c9a: add rsi, r11
    rsi = t281;

    // 0x180580c9d: add rsi, rdx
    rsi = t282;

    // 0x180580ca8: add r9, qword ptr [rbp - 8]
    r9 = v7628;

    // 0x180580cb4: add rdi, rcx
    rdi = v7661;

    // 0x180580cd0: add rax, qword ptr [rbp - 0x108]
    rax = t283;

    // 0x180580cdf: or r15, r8
    r15 = t284;

    // 0x180580ce2: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7095;

    // 0x180580ce6: sub r10, rsi
    r10 = v7077;

    // 0x180580cf3: add rax, r10
    rax = t285;

    // 0x180580cf6: imul rax, r15
    rax = t286;

    // 0x180580cfa: sub r10, rax
    r10 = t287;

    // 0x180580d07: add rcx, r10
    rcx = t288;

    // 0x180580d12: sub r10, rcx
    r10 = v7965;

    // 0x180580d1f: add rdx, r10
    rdx = t289;

    // 0x180580d27: add r14, qword ptr [rbp - 0xd8]
    r14 = t290;

    // 0x180580d2e: add r14, qword ptr [rbp - 0x30]
    r14 = t291;

    // 0x180580d32: add r14, rsi
    r14 = v8017;

    // 0x180580d35: add r14, rax
    r14 = t292;

    // 0x180580d38: add r14, rcx
    r14 = v8033;

    // 0x180580d3b: add r14, rdx
    r14 = v8041;

    // 0x180580d48: add rax, r14
    rax = t293;

    // 0x180580d4b: add rax, qword ptr [rbp - 0x100]
    rax = t294;

    // 0x180580d59: pop rbp
    rbp = v2057;

    // 0x1803eb768: mov rsp, r12
    rsp = v7039;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6392;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7257;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7413;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7682;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7701;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7735;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7848;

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
    rax = v7867;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7886;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185f47: mov rsi, r9
    rsi = v8129;

    // 0x180185f4a: mov rdi, rcx
    rdi = v8115;

    // 0x180185f57: mov r15, rcx
    r15 = v8115;

    // 0x180185f5a: imul r15, r14
    r15 = t295;

    // 0x180185f5e: mov r13, r15
    r13 = v8279;

    // 0x180185f61: shr r13, 0x20
    r13 = t296;

    // 0x180185f65: mov rbx, r15
    rbx = v8279;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t297;

    // 0x180185f6c: mov r12, r13
    r12 = v8285;

    // 0x180185f6f: mov ecx, ebx
    rcx = t298;

    // 0x180185f71: shr r12, cl
    r12 = t299;

    // 0x180185f74: xor r12, r15
    r12 = t300;

    // 0x180185f77: imul r12, r14
    r12 = t301;

    // 0x180185f7b: xor r12, rdi
    r12 = t302;

    // 0x180185f7e: shl rsi, 9
    rsi = t303;

    // 0x180185f82: or rsi, r8
    rsi = t304;

    // 0x180185f97: mov ecx, ebx
    rcx = t305;

    // 0x180185f99: shr r13, cl
    r13 = t306;

    // 0x180185f9c: xor r15, r13
    r15 = t307;

    // 0x180185f9f: imul r15, r14
    r15 = t308;

    // 0x180185fa3: xor r15, rdi
    r15 = t309;

    // 0x180185fb0: imul rax, r12
    rax = t310;

    // 0x180185fbb: neg rax
    rax = t311;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t312;

    // 0x180185fd7: neg rax
    rax = t313;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185fe8: imul rax, r12
    rax = t314;

    // 0x180185ff3: neg rax
    rax = t315;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t316;

    // 0x18018600f: neg rax
    rax = t317;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186020: imul rax, r15
    rax = t318;

    // 0x18018602e: xor r8, rdi
    r8 = t319;

    // 0x180186031: xor r8, rax
    r8 = t320;

    // 0x18018603e: imul rax, r12
    rax = t321;

    // 0x180186049: sub r9, rax
    r9 = t322;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t323;
    *(uint8_t*)0x7fff001fee4e = t324;
    *(uint8_t*)0x7fff001fee4d = t325;
    *(uint8_t*)0x7fff001fee4c = t326;
    *(uint8_t*)0x7fff001fee4b = t327;
    *(uint8_t*)0x7fff001fee4a = t328;
    *(uint8_t*)0x7fff001fee49 = t329;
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
    *(uint8_t*)0x7fff001fee7f = t330;
    *(uint8_t*)0x7fff001fee7e = t331;
    *(uint8_t*)0x7fff001fee7d = t332;
    *(uint8_t*)0x7fff001fee7c = t333;
    *(uint8_t*)0x7fff001fee7b = t334;
    *(uint8_t*)0x7fff001fee7a = t335;
    *(uint8_t*)0x7fff001fee79 = t336;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t337;
    *(uint8_t*)0x7fff001fee26 = t338;
    *(uint8_t*)0x7fff001fee25 = t339;
    *(uint8_t*)0x7fff001fee24 = t340;
    *(uint8_t*)0x7fff001fee23 = t341;
    *(uint8_t*)0x7fff001fee22 = t342;
    *(uint8_t*)0x7fff001fee21 = t343;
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
    *(uint8_t*)0x7fff001feebf = t344;
    *(uint8_t*)0x7fff001feebe = t345;
    *(uint8_t*)0x7fff001feebd = t346;
    *(uint8_t*)0x7fff001feebc = t347;
    *(uint8_t*)0x7fff001feebb = t348;
    *(uint8_t*)0x7fff001feeba = t349;
    *(uint8_t*)0x7fff001feeb9 = t350;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t351;
    *(uint8_t*)0x7fff001feec6 = t352;
    *(uint8_t*)0x7fff001feec5 = t353;
    *(uint8_t*)0x7fff001feec4 = t354;
    *(uint8_t*)0x7fff001feec3 = t355;
    *(uint8_t*)0x7fff001feec2 = t356;
    *(uint8_t*)0x7fff001feec1 = t357;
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
    *(uint8_t*)0x7fff001feee7 = t358;
    *(uint8_t*)0x7fff001feee6 = t359;
    *(uint8_t*)0x7fff001feee5 = t360;
    *(uint8_t*)0x7fff001feee4 = t361;
    *(uint8_t*)0x7fff001feee3 = t362;
    *(uint8_t*)0x7fff001feee2 = t363;
    *(uint8_t*)0x7fff001feee1 = t364;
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
    *(uint8_t*)0x7fff001feeff = t365;
    *(uint8_t*)0x7fff001feefe = t366;
    *(uint8_t*)0x7fff001feefd = t367;
    *(uint8_t*)0x7fff001feefc = t368;
    *(uint8_t*)0x7fff001feefb = t369;
    *(uint8_t*)0x7fff001feefa = t370;
    *(uint8_t*)0x7fff001feef9 = t371;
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
    *(uint8_t*)0x7fff001fef0f = t372;
    *(uint8_t*)0x7fff001fef0e = t373;
    *(uint8_t*)0x7fff001fef0d = t374;
    *(uint8_t*)0x7fff001fef0c = t375;
    *(uint8_t*)0x7fff001fef0b = t376;
    *(uint8_t*)0x7fff001fef0a = t377;
    *(uint8_t*)0x7fff001fef09 = t378;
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
    *(uint8_t*)0x7fff001fef37 = t379;
    *(uint8_t*)0x7fff001fef36 = t380;
    *(uint8_t*)0x7fff001fef35 = t381;
    *(uint8_t*)0x7fff001fef34 = t382;
    *(uint8_t*)0x7fff001fef33 = t383;
    *(uint8_t*)0x7fff001fef32 = t384;
    *(uint8_t*)0x7fff001fef31 = t385;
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
    *(uint8_t*)0x7fff001fef67 = t386;
    *(uint8_t*)0x7fff001fef66 = t387;
    *(uint8_t*)0x7fff001fef65 = t388;
    *(uint8_t*)0x7fff001fef64 = t389;
    *(uint8_t*)0x7fff001fef63 = t390;
    *(uint8_t*)0x7fff001fef62 = t391;
    *(uint8_t*)0x7fff001fef61 = t392;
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
    *(uint8_t*)0x7fff001fef7f = t393;
    *(uint8_t*)0x7fff001fef7e = t394;
    *(uint8_t*)0x7fff001fef7d = t395;
    *(uint8_t*)0x7fff001fef7c = t396;
    *(uint8_t*)0x7fff001fef7b = t397;
    *(uint8_t*)0x7fff001fef7a = t398;
    *(uint8_t*)0x7fff001fef79 = t399;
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
    *(uint8_t*)0x7fff001fefbf = t400;
    *(uint8_t*)0x7fff001fefbe = t401;
    *(uint8_t*)0x7fff001fefbd = t402;
    *(uint8_t*)0x7fff001fefbc = t403;
    *(uint8_t*)0x7fff001fefbb = t404;
    *(uint8_t*)0x7fff001fefba = t405;
    *(uint8_t*)0x7fff001fefb9 = t406;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d1de8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801c72fe: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801c730f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18057fc32: push rbp
    *(uint8_t*)0x7fff001fee37 = t400;
    *(uint8_t*)0x7fff001fee36 = t401;
    *(uint8_t*)0x7fff001fee35 = t402;
    *(uint8_t*)0x7fff001fee34 = t403;
    *(uint8_t*)0x7fff001fee33 = t404;
    *(uint8_t*)0x7fff001fee32 = t405;
    *(uint8_t*)0x7fff001fee31 = t406;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18057fc44: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xf0;
    *(uint8_t*)0x7fff001fed56 = 0x8a;
    *(uint8_t*)0x7fff001fed55 = 0xc3;
    *(uint8_t*)0x7fff001fed54 = 0x8e;
    *(uint8_t*)0x7fff001fed53 = 0x3d;
    *(uint8_t*)0x7fff001fed52 = 0x9c;
    *(uint8_t*)0x7fff001fed51 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v2794;

    // 0x18057fc50: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t407;
    *(uint8_t*)0x7fff001fedce = t408;
    *(uint8_t*)0x7fff001fedcd = t409;
    *(uint8_t*)0x7fff001fedcc = t410;
    *(uint8_t*)0x7fff001fedcb = t411;
    *(uint8_t*)0x7fff001fedca = t412;
    *(uint8_t*)0x7fff001fedc9 = t413;
    *(uint64_t*)0x7fff001fedc8 = v2807;

    // 0x18057fc59: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t414;
    *(uint8_t*)0x7fff001fee0e = t415;
    *(uint8_t*)0x7fff001fee0d = t416;
    *(uint8_t*)0x7fff001fee0c = t417;
    *(uint8_t*)0x7fff001fee0b = t418;
    *(uint8_t*)0x7fff001fee0a = t419;
    *(uint8_t*)0x7fff001fee09 = t420;
    *(uint64_t*)0x7fff001fee08 = v2820;

    // 0x18057fc62: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v2833;

    // 0x18057fc93: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2f332c3b70618fc6;

    // 0x18057fcbb: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t421;
    *(uint8_t*)0x7fff001fedde = t422;
    *(uint8_t*)0x7fff001feddd = t423;
    *(uint8_t*)0x7fff001feddc = t424;
    *(uint8_t*)0x7fff001feddb = t425;
    *(uint8_t*)0x7fff001fedda = t426;
    *(uint8_t*)0x7fff001fedd9 = t427;
    *(uint64_t*)0x7fff001fedd8 = v2908;

    // 0x18057fcc9: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x18057fcd7: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t428;
    *(uint8_t*)0x7fff001fedae = t429;
    *(uint8_t*)0x7fff001fedad = t430;
    *(uint8_t*)0x7fff001fedac = t431;
    *(uint8_t*)0x7fff001fedab = t432;
    *(uint8_t*)0x7fff001fedaa = t433;
    *(uint8_t*)0x7fff001feda9 = t434;
    *(uint64_t*)0x7fff001feda8 = v2952;

    // 0x18057fce5: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t435;
    *(uint8_t*)0x7fff001fedc6 = t436;
    *(uint8_t*)0x7fff001fedc5 = t437;
    *(uint8_t*)0x7fff001fedc4 = t438;
    *(uint8_t*)0x7fff001fedc3 = t439;
    *(uint8_t*)0x7fff001fedc2 = t440;
    *(uint8_t*)0x7fff001fedc1 = t441;
    *(uint64_t*)0x7fff001fedc0 = v2965;

    // 0x18057fcf0: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t442;
    *(uint8_t*)0x7fff001fed26 = t443;
    *(uint8_t*)0x7fff001fed25 = t444;
    *(uint8_t*)0x7fff001fed24 = t445;
    *(uint8_t*)0x7fff001fed23 = t446;
    *(uint8_t*)0x7fff001fed22 = t447;
    *(uint8_t*)0x7fff001fed21 = t448;
    *(uint64_t*)0x7fff001fed20 = v2978;

    // 0x18057fcfe: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t449;
    *(uint8_t*)0x7fff001fed6e = t450;
    *(uint8_t*)0x7fff001fed6d = t451;
    *(uint8_t*)0x7fff001fed6c = t452;
    *(uint8_t*)0x7fff001fed6b = t453;
    *(uint8_t*)0x7fff001fed6a = t454;
    *(uint8_t*)0x7fff001fed69 = t455;
    *(uint64_t*)0x7fff001fed68 = v2991;

    // 0x18057fd0c: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t456;
    *(uint8_t*)0x7fff001fedd6 = t457;
    *(uint8_t*)0x7fff001fedd5 = t458;
    *(uint8_t*)0x7fff001fedd4 = t459;
    *(uint8_t*)0x7fff001fedd3 = t460;
    *(uint8_t*)0x7fff001fedd2 = t461;
    *(uint8_t*)0x7fff001fedd1 = t462;
    *(uint64_t*)0x7fff001fedd0 = v3004;

    // 0x18057fd17: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v3017;

    // 0x18057fd25: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t463;
    *(uint8_t*)0x7fff001fedb6 = t464;
    *(uint8_t*)0x7fff001fedb5 = t465;
    *(uint8_t*)0x7fff001fedb4 = t466;
    *(uint8_t*)0x7fff001fedb3 = t467;
    *(uint8_t*)0x7fff001fedb2 = t468;
    *(uint8_t*)0x7fff001fedb1 = t469;
    *(uint64_t*)0x7fff001fedb0 = v3030;

    // 0x18057fd37: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3045;

    // 0x18057fd45: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t470;
    *(uint8_t*)0x7fff001fed8e = t471;
    *(uint8_t*)0x7fff001fed8d = t472;
    *(uint8_t*)0x7fff001fed8c = t473;
    *(uint8_t*)0x7fff001fed8b = t474;
    *(uint8_t*)0x7fff001fed8a = t475;
    *(uint8_t*)0x7fff001fed89 = t476;
    *(uint64_t*)0x7fff001fed88 = v3058;

    // 0x18057fd56: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fed4f = t435;
    *(uint8_t*)0x7fff001fed4e = t436;
    *(uint8_t*)0x7fff001fed4d = t437;
    *(uint8_t*)0x7fff001fed4c = t438;
    *(uint8_t*)0x7fff001fed4b = t439;
    *(uint8_t*)0x7fff001fed4a = t440;
    *(uint8_t*)0x7fff001fed49 = t441;
    *(uint64_t*)0x7fff001fed48 = v2965;

    // 0x18057fd8e: mov qword ptr [rdx + rcx], r15
    *(uint8_t*)0x7fff001fed4f = t442;
    *(uint8_t*)0x7fff001fed4e = t443;
    *(uint8_t*)0x7fff001fed4d = t444;
    *(uint8_t*)0x7fff001fed4c = t445;
    *(uint8_t*)0x7fff001fed4b = t446;
    *(uint8_t*)0x7fff001fed4a = t447;
    *(uint8_t*)0x7fff001fed49 = t448;
    *(uint64_t*)0x7fff001fed48 = v2978;

    // 0x18057fdc6: mov qword ptr [rdx + rcx], r11
    *(uint8_t*)0x7fff001fed4f = t477;
    *(uint8_t*)0x7fff001fed4e = t478;
    *(uint8_t*)0x7fff001fed4d = t479;
    *(uint8_t*)0x7fff001fed4c = t480;
    *(uint8_t*)0x7fff001fed4b = t481;
    *(uint8_t*)0x7fff001fed4a = t482;
    *(uint8_t*)0x7fff001fed49 = t483;
    *(uint64_t*)0x7fff001fed48 = v3043;

    // 0x18057fdfe: mov qword ptr [rdx + rcx], rdi
    *(uint64_t*)0x7fff001fed48 = v3017;

    // 0x18057fe36: mov qword ptr [rdx + rcx], r9
    *(uint8_t*)0x7fff001fed4f = t463;
    *(uint8_t*)0x7fff001fed4e = t464;
    *(uint8_t*)0x7fff001fed4d = t465;
    *(uint8_t*)0x7fff001fed4c = t466;
    *(uint8_t*)0x7fff001fed4b = t467;
    *(uint8_t*)0x7fff001fed4a = t468;
    *(uint8_t*)0x7fff001fed49 = t469;
    *(uint64_t*)0x7fff001fed48 = v3030;

    // 0x18057fe6e: mov qword ptr [rdx + rcx], rbx
    *(uint8_t*)0x7fff001fed4f = t407;
    *(uint8_t*)0x7fff001fed4e = t408;
    *(uint8_t*)0x7fff001fed4d = t409;
    *(uint8_t*)0x7fff001fed4c = t410;
    *(uint8_t*)0x7fff001fed4b = t411;
    *(uint8_t*)0x7fff001fed4a = t412;
    *(uint8_t*)0x7fff001fed49 = t413;
    *(uint64_t*)0x7fff001fed48 = v2807;

    // 0x18057fea6: mov qword ptr [rdx + rcx], r10
    *(uint8_t*)0x7fff001fed4f = t470;
    *(uint8_t*)0x7fff001fed4e = t471;
    *(uint8_t*)0x7fff001fed4d = t472;
    *(uint8_t*)0x7fff001fed4c = t473;
    *(uint8_t*)0x7fff001fed4b = t474;
    *(uint8_t*)0x7fff001fed4a = t475;
    *(uint8_t*)0x7fff001fed49 = t476;
    *(uint64_t*)0x7fff001fed48 = v3058;

    // 0x18057fede: mov qword ptr [rdx + rcx], r13
    *(uint8_t*)0x7fff001fed4f = t456;
    *(uint8_t*)0x7fff001fed4e = t457;
    *(uint8_t*)0x7fff001fed4d = t458;
    *(uint8_t*)0x7fff001fed4c = t459;
    *(uint8_t*)0x7fff001fed4b = t460;
    *(uint8_t*)0x7fff001fed4a = t461;
    *(uint8_t*)0x7fff001fed49 = t462;
    *(uint64_t*)0x7fff001fed48 = v3004;

    // 0x18057ff30: mov qword ptr [rsi + rdx], rdi
    *(uint64_t*)0x7fff001fed48 = v3576;

    // 0x18057ff73: mov qword ptr [rcx + rdi], rdx
    *(uint64_t*)0x7fff001fed48 = v3557;

    // 0x18057ff83: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe68aef341565b02e;

    // 0x18057ff8a: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t477;
    *(uint8_t*)0x7fff001fede6 = t478;
    *(uint8_t*)0x7fff001fede5 = t479;
    *(uint8_t*)0x7fff001fede4 = t480;
    *(uint8_t*)0x7fff001fede3 = t481;
    *(uint8_t*)0x7fff001fede2 = t482;
    *(uint8_t*)0x7fff001fede1 = t483;
    *(uint64_t*)0x7fff001fede0 = v3043;

    // 0x18057ffa6: cmp rcx, 0x10
    *(bytes<0>*)<sym> = t484;

    // 0x18057ffaa: mov edx, r13d
    *(bytes<0>*)<sym> = t485;

    // 0x18057ffad: adc edx, 0
    *(bytes<0>*)<sym> = t486;

    // 0x18057fffb: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v2846;

    // 0x180580017: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x47;
    *(uint8_t*)0x7fff001fed96 = 0x1;
    *(uint8_t*)0x7fff001fed95 = 0xcb;
    *(uint8_t*)0x7fff001fed94 = 0xcf;
    *(uint8_t*)0x7fff001fed93 = 0xd9;
    *(uint8_t*)0x7fff001fed92 = 0xd5;
    *(uint8_t*)0x7fff001fed91 = 0x68;
    *(uint64_t*)0x7fff001fed90 = v3865;

    // 0x18058004f: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3680;

    // 0x180580056: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3932;

    // 0x180580112: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4147;

    // 0x180580119: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t487;
    *(uint8_t*)0x7fff001fed2e = t488;
    *(uint8_t*)0x7fff001fed2d = t489;
    *(uint8_t*)0x7fff001fed2c = t490;
    *(uint8_t*)0x7fff001fed2b = t491;
    *(uint8_t*)0x7fff001fed2a = t492;
    *(uint8_t*)0x7fff001fed29 = t493;
    *(uint64_t*)0x7fff001fed28 = v4162;

    // 0x180580142: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4213;

    // 0x180580187: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4300;

    // 0x1805801ce: cmp r15, rcx
    *(bytes<0>*)<sym> = t494;

    // 0x1805801d4: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4404;

    // 0x1805801e0: and eax, ebx
    *(bytes<0>*)<sym> = t495;

    // 0x1805801e5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t496;
    *(uint8_t*)0x7fff001fedee = t497;
    *(uint8_t*)0x7fff001feded = t498;
    *(uint8_t*)0x7fff001fedec = t499;
    *(uint8_t*)0x7fff001fedeb = t500;
    *(uint8_t*)0x7fff001fedea = t501;
    *(uint8_t*)0x7fff001fede9 = t502;
    *(uint64_t*)0x7fff001fede8 = v4422;

    // 0x18058029e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4635;

    // 0x1805802f5: cmp r15, rax
    *(bytes<0>*)<sym> = 0xce05df1c680fe529;

    // 0x180580309: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4757;

    // 0x180580360: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x96;
    *(uint8_t*)0x7fff001fedbe = 0xeb;
    *(uint8_t*)0x7fff001fedbd = 0x2e;
    *(uint8_t*)0x7fff001fedbc = 0xbe;
    *(uint8_t*)0x7fff001fedbb = 0x5c;
    *(uint8_t*)0x7fff001fedba = 0x92;
    *(uint8_t*)0x7fff001fedb9 = 0xac;
    *(uint64_t*)0x7fff001fedb8 = v2848;

    // 0x180580364: cmp r12, rax
    *(bytes<0>*)<sym> = 0xa13ef02d5769ed2;

    // 0x180580435: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5112;

    // 0x18058047a: mov qword ptr [rcx + r10], r12
    *(uint8_t*)0x7fff001fed4f = 0xba;
    *(uint8_t*)0x7fff001fed4e = 0xff;
    *(uint8_t*)0x7fff001fed4d = 0x4b;
    *(uint8_t*)0x7fff001fed4c = 0xd0;
    *(uint8_t*)0x7fff001fed4b = 0xd9;
    *(uint8_t*)0x7fff001fed4a = 0xb5;
    *(uint8_t*)0x7fff001fed49 = 0x58;
    *(uint64_t*)0x7fff001fed48 = v5180;

    // 0x180580495: cmp r15, rax
    *(bytes<0>*)<sym> = t503;

    // 0x1805804a0: movzx eax, r11b
    *(bytes<0>*)<sym> = t504;
    *(bytes<0>*)<sym> = t505;

    // 0x1805804a4: and ecx, eax
    *(bytes<0>*)<sym> = t506;

    // 0x1805804a9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t507;
    *(uint8_t*)0x7fff001fee16 = t508;
    *(uint8_t*)0x7fff001fee15 = t509;
    *(uint8_t*)0x7fff001fee14 = t510;
    *(uint8_t*)0x7fff001fee13 = t511;
    *(uint8_t*)0x7fff001fee12 = t512;
    *(uint8_t*)0x7fff001fee11 = t513;
    *(uint64_t*)0x7fff001fee10 = v5237;

    // 0x1805805c2: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5571;

    // 0x180580612: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x92a53572598110f;

    // 0x180580644: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5723;

    // 0x18058068c: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t514;
    *(uint8_t*)0x7fff001fed36 = t515;
    *(uint8_t*)0x7fff001fed35 = t516;
    *(uint8_t*)0x7fff001fed34 = t517;
    *(uint8_t*)0x7fff001fed33 = t518;
    *(uint8_t*)0x7fff001fed32 = t519;
    *(uint8_t*)0x7fff001fed31 = t520;
    *(uint64_t*)0x7fff001fed30 = v5831;

    // 0x1805806a2: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t521;
    *(uint8_t*)0x7fff001fee2e = t522;
    *(uint8_t*)0x7fff001fee2d = t523;
    *(uint8_t*)0x7fff001fee2c = t524;
    *(uint8_t*)0x7fff001fee2b = t525;
    *(uint8_t*)0x7fff001fee2a = t526;
    *(uint8_t*)0x7fff001fee29 = t527;
    *(uint64_t*)0x7fff001fee28 = v5863;

    // 0x1805806c7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5893;

    // 0x1805806d1: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t528;
    *(uint8_t*)0x7fff001fedfe = t529;
    *(uint8_t*)0x7fff001fedfd = t530;
    *(uint8_t*)0x7fff001fedfc = t531;
    *(uint8_t*)0x7fff001fedfb = t532;
    *(uint8_t*)0x7fff001fedfa = t533;
    *(uint8_t*)0x7fff001fedf9 = t534;
    *(uint64_t*)0x7fff001fedf8 = v5913;

    // 0x1805806fd: mov edx, r10d
    *(bytes<0>*)<sym> = t535;

    // 0x180580700: or edx, esi
    *(bytes<0>*)<sym> = t536;

    // 0x180580702: lea ebx, [r10 + rsi]
    *(bytes<0>*)<sym> = t537;

    // 0x18058070c: and ebx, r9d
    *(bytes<0>*)<sym> = t538;

    // 0x18058070f: neg edx
    *(bytes<0>*)<sym> = t539;

    // 0x180580711: lea r8d, [r10 + rdx]
    *(bytes<0>*)<sym> = t540;

    // 0x180580715: add r8d, 0x1ff
    *(bytes<0>*)<sym> = t541;

    // 0x18058071f: and r8d, r9d
    *(bytes<0>*)<sym> = t542;

    // 0x18058072d: cmp ebx, esi
    *(bytes<0>*)<sym> = t543;

    // 0x180580735: cmp r8d, ebx
    *(bytes<0>*)<sym> = t544;

    // 0x18058073c: mov r11d, r10d
    *(bytes<0>*)<sym> = t545;

    // 0x18058073f: sub r11d, esi
    *(bytes<0>*)<sym> = t546;

    // 0x18058074c: mov ebx, r15d
    *(bytes<0>*)<sym> = t547;

    // 0x18058074f: shr ebx, 0x16
    *(bytes<0>*)<sym> = t548;

    // 0x180580755: mov r15d, r10d
    *(bytes<0>*)<sym> = t545;

    // 0x180580758: add r15d, ebx
    *(bytes<0>*)<sym> = t549;

    // 0x18058075f: and r9d, r10d
    *(bytes<0>*)<sym> = t550;

    // 0x180580765: cmp r11d, r15d
    *(bytes<0>*)<sym> = t551;

    // 0x180580777: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0xba;
    *(uint8_t*)0x7fff001fedf6 = 0xff;
    *(uint8_t*)0x7fff001fedf5 = 0x4b;
    *(uint8_t*)0x7fff001fedf4 = 0xd0;
    *(uint8_t*)0x7fff001fedf3 = 0xd9;
    *(uint8_t*)0x7fff001fedf2 = 0xb5;
    *(uint8_t*)0x7fff001fedf1 = 0x58;
    *(uint64_t*)0x7fff001fedf0 = v6143;

    // 0x180580782: add ebx, esi
    *(bytes<0>*)<sym> = t552;

    // 0x180580788: and r15d, esi
    *(bytes<0>*)<sym> = t553;

    // 0x18058078b: or r15d, r10d
    *(bytes<0>*)<sym> = t554;

    // 0x18058078e: sub r9d, r15d
    *(bytes<0>*)<sym> = t555;

    // 0x1805807ee: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6298;

    // 0x1805807f2: cmp rdi, 0x18
    *(bytes<0>*)<sym> = t556;

    // 0x1805807f6: adc r13d, 0
    *(bytes<0>*)<sym> = t557;

    // 0x18058085f: and r8d, 0x1ab5811
    *(bytes<0>*)<sym> = t558;

    // 0x180580866: cmp rdx, rdi
    *(bytes<0>*)<sym> = t559;

    // 0x180580869: adc r13d, 0
    *(bytes<0>*)<sym> = t560;

    // 0x180580870: cmp rdx, rax
    *(bytes<0>*)<sym> = t561;

    // 0x180580873: sbb r13d, r8d
    *(bytes<0>*)<sym> = t562;

    // 0x18058087d: mov qword ptr [rcx], r12
    *(uint8_t*)0x7fff001fee47 = t563;
    *(uint8_t*)0x7fff001fee46 = t564;
    *(uint8_t*)0x7fff001fee45 = t565;
    *(uint8_t*)0x7fff001fee44 = t566;
    *(uint8_t*)0x7fff001fee43 = t567;
    *(uint8_t*)0x7fff001fee42 = t568;
    *(uint8_t*)0x7fff001fee41 = t569;
    *(uint64_t*)0x7fff001fee40 = v5839;

    // 0x180580880: mov qword ptr [rcx + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t570;
    *(uint8_t*)0x7fff001fee7e = t571;
    *(uint8_t*)0x7fff001fee7d = t572;
    *(uint8_t*)0x7fff001fee7c = t573;
    *(uint8_t*)0x7fff001fee7b = t574;
    *(uint8_t*)0x7fff001fee7a = t575;
    *(uint8_t*)0x7fff001fee79 = t576;
    *(uint64_t*)0x7fff001fee78 = v6392;

    // 0x180580884: add r13d, 0x2d5ac08
    *(bytes<0>*)<sym> = t577;

    // 0x1805808dc: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x12;
    *(uint8_t*)0x7fff001fed3e = 0xef;
    *(uint8_t*)0x7fff001fed3d = 0xb7;
    *(uint8_t*)0x7fff001fed3c = 0x79;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x91;
    *(uint8_t*)0x7fff001fed39 = 0x38;
    *(uint64_t*)0x7fff001fed38 = v6635;

    // 0x1805808f0: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x3d;
    *(uint8_t*)0x7fff001fede6 = 0x1;
    *(uint8_t*)0x7fff001fede5 = 0x54;
    *(uint8_t*)0x7fff001fede4 = 0x2d;
    *(uint8_t*)0x7fff001fede3 = 0xd8;
    *(uint8_t*)0x7fff001fede2 = 0xeb;
    *(uint8_t*)0x7fff001fede1 = 0x6;
    *(uint64_t*)0x7fff001fede0 = v6656;

    // 0x1805808f6: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0xd;
    *(uint8_t*)0x7fff001fed42 = 0x8e;
    *(uint8_t*)0x7fff001fed41 = 0xb0;
    *(uint64_t*)0x7fff001fed40 = v6675;

    // 0x180580945: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t578;
    *(uint8_t*)0x7fff001fedd6 = t579;
    *(uint8_t*)0x7fff001fedd5 = t580;
    *(uint8_t*)0x7fff001fedd4 = t581;
    *(uint8_t*)0x7fff001fedd3 = t582;
    *(uint8_t*)0x7fff001fedd2 = t583;
    *(uint8_t*)0x7fff001fedd1 = t584;
    *(uint64_t*)0x7fff001fedd0 = v6789;

    // 0x180580970: or qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t585;
    *(uint8_t*)0x7fff001fee2e = t586;
    *(uint8_t*)0x7fff001fee2d = t587;
    *(uint8_t*)0x7fff001fee2c = t588;
    *(uint8_t*)0x7fff001fee2b = t589;
    *(uint8_t*)0x7fff001fee2a = t590;
    *(uint8_t*)0x7fff001fee29 = t591;
    *(uint64_t*)0x7fff001fee28 = t257;

    // 0x180580977: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t592;
    *(uint8_t*)0x7fff001fee26 = t593;
    *(uint8_t*)0x7fff001fee25 = t594;
    *(uint8_t*)0x7fff001fee24 = t595;
    *(uint8_t*)0x7fff001fee23 = t596;
    *(uint8_t*)0x7fff001fee22 = t597;
    *(uint8_t*)0x7fff001fee21 = t598;
    *(uint64_t*)0x7fff001fee20 = v6865;

    // 0x1805809b8: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t599;
    *(uint8_t*)0x7fff001fedee = t600;
    *(uint8_t*)0x7fff001feded = t601;
    *(uint8_t*)0x7fff001fedec = t602;
    *(uint8_t*)0x7fff001fedeb = t603;
    *(uint8_t*)0x7fff001fedea = t604;
    *(uint8_t*)0x7fff001fede9 = t605;
    *(uint64_t*)0x7fff001fede8 = v6946;

    // 0x1805809cd: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t606;
    *(uint8_t*)0x7fff001fedae = t607;
    *(uint8_t*)0x7fff001fedad = t608;
    *(uint8_t*)0x7fff001fedac = t609;
    *(uint8_t*)0x7fff001fedab = t610;
    *(uint8_t*)0x7fff001fedaa = t611;
    *(uint8_t*)0x7fff001feda9 = t612;
    *(uint64_t*)0x7fff001feda8 = v6987;

    // 0x1805809e5: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t613;
    *(uint8_t*)0x7fff001fee06 = t614;
    *(uint8_t*)0x7fff001fee05 = t615;
    *(uint8_t*)0x7fff001fee04 = t616;
    *(uint8_t*)0x7fff001fee03 = t617;
    *(uint8_t*)0x7fff001fee02 = t618;
    *(uint8_t*)0x7fff001fee01 = t619;
    *(uint64_t*)0x7fff001fee00 = v7016;

    // 0x180580a01: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t620;
    *(uint8_t*)0x7fff001fedde = t621;
    *(uint8_t*)0x7fff001feddd = t622;
    *(uint8_t*)0x7fff001feddc = t623;
    *(uint8_t*)0x7fff001feddb = t511;
    *(uint8_t*)0x7fff001fedda = t512;
    *(uint8_t*)0x7fff001fedd9 = t513;
    *(uint64_t*)0x7fff001fedd8 = v7041;

    // 0x180580a08: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t624;
    *(uint8_t*)0x7fff001fedce = t625;
    *(uint8_t*)0x7fff001fedcd = t626;
    *(uint8_t*)0x7fff001fedcc = t627;
    *(uint8_t*)0x7fff001fedcb = t628;
    *(uint8_t*)0x7fff001fedca = t629;
    *(uint8_t*)0x7fff001fedc9 = t630;
    *(uint64_t*)0x7fff001fedc8 = v7059;

    // 0x180580a20: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7095;

    // 0x180580a9a: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t631;
    *(uint8_t*)0x7fff001feebe = t632;
    *(uint8_t*)0x7fff001feebd = t633;
    *(uint8_t*)0x7fff001feebc = t634;
    *(uint8_t*)0x7fff001feebb = t635;
    *(uint8_t*)0x7fff001feeba = t636;
    *(uint8_t*)0x7fff001feeb9 = t637;
    *(uint64_t*)0x7fff001feeb8 = v7257;

    // 0x180580b0c: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t638;
    *(uint8_t*)0x7fff001feec6 = t639;
    *(uint8_t*)0x7fff001feec5 = t640;
    *(uint8_t*)0x7fff001feec4 = t641;
    *(uint8_t*)0x7fff001feec3 = t642;
    *(uint8_t*)0x7fff001feec2 = t643;
    *(uint8_t*)0x7fff001feec1 = t644;
    *(uint64_t*)0x7fff001feec0 = v7413;

    // 0x180580bec: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t645;
    *(uint8_t*)0x7fff001fee2e = t646;
    *(uint8_t*)0x7fff001fee2d = t647;
    *(uint8_t*)0x7fff001fee2c = t648;
    *(uint8_t*)0x7fff001fee2b = t649;
    *(uint8_t*)0x7fff001fee2a = t650;
    *(uint8_t*)0x7fff001fee29 = t651;
    *(uint64_t*)0x7fff001fee28 = v7628;

    // 0x180580c22: mov qword ptr [r12 + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = t652;
    *(uint8_t*)0x7fff001fef0e = t653;
    *(uint8_t*)0x7fff001fef0d = t654;
    *(uint8_t*)0x7fff001fef0c = t655;
    *(uint8_t*)0x7fff001fef0b = t656;
    *(uint8_t*)0x7fff001fef0a = t657;
    *(uint8_t*)0x7fff001fef09 = t658;
    *(uint64_t*)0x7fff001fef08 = v7682;

    // 0x180580c2e: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t659;
    *(uint8_t*)0x7fff001fef36 = t660;
    *(uint8_t*)0x7fff001fef35 = t661;
    *(uint8_t*)0x7fff001fef34 = t662;
    *(uint8_t*)0x7fff001fef33 = t663;
    *(uint8_t*)0x7fff001fef32 = t664;
    *(uint8_t*)0x7fff001fef31 = t665;
    *(uint64_t*)0x7fff001fef30 = v7701;

    // 0x180580c4d: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t666;
    *(uint8_t*)0x7fff001fef3e = t667;
    *(uint8_t*)0x7fff001fef3d = t668;
    *(uint8_t*)0x7fff001fef3c = t669;
    *(uint8_t*)0x7fff001fef3b = t670;
    *(uint8_t*)0x7fff001fef3a = t671;
    *(uint8_t*)0x7fff001fef39 = t672;
    *(uint64_t*)0x7fff001fef38 = v7735;

    // 0x180580ca0: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t673;
    *(uint8_t*)0x7fff001fef66 = t674;
    *(uint8_t*)0x7fff001fef65 = t675;
    *(uint8_t*)0x7fff001fef64 = t676;
    *(uint8_t*)0x7fff001fef63 = t677;
    *(uint8_t*)0x7fff001fef62 = t678;
    *(uint8_t*)0x7fff001fef61 = t679;
    *(uint64_t*)0x7fff001fef60 = v7848;

    // 0x180580cac: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t680;
    *(uint8_t*)0x7fff001fefb6 = t681;
    *(uint8_t*)0x7fff001fefb5 = t682;
    *(uint8_t*)0x7fff001fefb4 = t683;
    *(uint8_t*)0x7fff001fefb3 = t684;
    *(uint8_t*)0x7fff001fefb2 = t685;
    *(uint8_t*)0x7fff001fefb1 = t686;
    *(uint64_t*)0x7fff001fefb0 = v7867;

    // 0x180580cb7: mov qword ptr [r12 + 0x178], rdi
    *(uint8_t*)0x7fff001fefbf = t687;
    *(uint8_t*)0x7fff001fefbe = t688;
    *(uint8_t*)0x7fff001fefbd = t689;
    *(uint8_t*)0x7fff001fefbc = t690;
    *(uint8_t*)0x7fff001fefbb = t691;
    *(uint8_t*)0x7fff001fefba = t692;
    *(uint8_t*)0x7fff001fefb9 = t693;
    *(uint64_t*)0x7fff001fefb8 = v7886;

    // 0x180580cd7: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t694;
    *(uint8_t*)0x7fff001fefde = t695;
    *(uint8_t*)0x7fff001fefdd = t696;
    *(uint8_t*)0x7fff001fefdc = t697;
    *(uint8_t*)0x7fff001fefdb = t698;
    *(uint8_t*)0x7fff001fefda = t699;
    *(uint8_t*)0x7fff001fefd9 = t700;
    *(uint64_t*)0x7fff001fefd8 = v7915;

    // 0x1803eb76b: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xb7;
    *(uint64_t*)0x7fff001fee38 = 0x1803eb770;

    // 0x1803eb778: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xb7;
    *(uint64_t*)0x7fff001feff8 = 0x1803eb77d;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t701;
    *(uint8_t*)0x7fff001feff6 = t702;
    *(uint8_t*)0x7fff001feff5 = t703;
    *(uint8_t*)0x7fff001feff4 = t704;
    *(uint8_t*)0x7fff001feff3 = t705;
    *(uint8_t*)0x7fff001feff2 = t706;
    *(uint8_t*)0x7fff001feff1 = t707;
    *(uint64_t*)0x7fff001feff0 = v8123;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t708;
    *(uint8_t*)0x7fff001fefee = t709;
    *(uint8_t*)0x7fff001fefed = t710;
    *(uint8_t*)0x7fff001fefec = t711;
    *(uint8_t*)0x7fff001fefeb = t712;
    *(uint8_t*)0x7fff001fefea = t713;
    *(uint8_t*)0x7fff001fefe9 = t714;
    *(uint64_t*)0x7fff001fefe8 = v8127;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t715;
    *(uint8_t*)0x7fff001fefe6 = t716;
    *(uint8_t*)0x7fff001fefe5 = t717;
    *(uint8_t*)0x7fff001fefe4 = t718;
    *(uint8_t*)0x7fff001fefe3 = t719;
    *(uint8_t*)0x7fff001fefe2 = t720;
    *(uint8_t*)0x7fff001fefe1 = t721;
    *(uint64_t*)0x7fff001fefe0 = v8147;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = t722;
    *(uint8_t*)0x7fff001fefde = t723;
    *(uint8_t*)0x7fff001fefdd = t724;
    *(uint8_t*)0x7fff001fefdc = t725;
    *(uint8_t*)0x7fff001fefdb = t726;
    *(uint8_t*)0x7fff001fefda = t727;
    *(uint8_t*)0x7fff001fefd9 = t728;
    *(uint64_t*)0x7fff001fefd8 = v8137;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t729;
    *(uint8_t*)0x7fff001fefd6 = t730;
    *(uint8_t*)0x7fff001fefd5 = t731;
    *(uint8_t*)0x7fff001fefd4 = t732;
    *(uint8_t*)0x7fff001fefd3 = t733;
    *(uint8_t*)0x7fff001fefd2 = t734;
    *(uint8_t*)0x7fff001fefd1 = t735;
    *(uint64_t*)0x7fff001fefd0 = v8143;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t736;
    *(uint8_t*)0x7fff001fefce = t737;
    *(uint8_t*)0x7fff001fefcd = t738;
    *(uint8_t*)0x7fff001fefcc = t739;
    *(uint8_t*)0x7fff001fefcb = t740;
    *(uint8_t*)0x7fff001fefca = t741;
    *(uint8_t*)0x7fff001fefc9 = t742;
    *(uint64_t*)0x7fff001fefc8 = v8101;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t743;
    *(uint8_t*)0x7fff001fefc6 = t744;
    *(uint8_t*)0x7fff001fefc5 = t745;
    *(uint8_t*)0x7fff001fefc4 = t746;
    *(uint8_t*)0x7fff001fefc3 = t747;
    *(uint8_t*)0x7fff001fefc2 = t748;
    *(uint8_t*)0x7fff001fefc1 = t749;
    *(uint64_t*)0x7fff001fefc0 = v8135;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t750;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t750;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0xf8d9d311a58076c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0xf8d9d311a58076c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0xf8d9d311a58076ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0xf8d9d311a58076cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0xf8d9d311a58076ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0xf8d9d311a58076d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0xf8d9d311a58076d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0xf8d9d311a58076d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0xf8d9d311a58076d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0xf8d9d311a58076d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0xf8d9d311a58076da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0xf8d9d311a58076dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0xf8d9d311a58076de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0xf8d9d311a58076e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0xf8d9d311a58076e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0xf8d9d311a58076e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0xf8d9d311a58076e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0xf8d9d311a58076e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0xf8d9d311a58076ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0xf8d9d311a58076ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0xf8d9d311a58076ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0xf8d9d311a58076f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0xf8d9d311a58076f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0xf8d9d311a58076f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0xf8d9d311a58076f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0xf8d9d311a58076f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0xf8d9d311a58076fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0xf8d9d311a58076fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0xf8d9d311a58076fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0xf8d9d311a5807700: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0xf8d9d311a5807702: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0xf8d9d311a5807704: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0xf8d9d311a5807706: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0xf8d9d311a5807708: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0xf8d9d311a580770a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0xf8d9d311a580770c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0xf8d9d311a580770e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0xf8d9d311a5807710: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0xf8d9d311a5807712: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0xf8d9d311a5807714: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0xf8d9d311a5807716: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0xf8d9d311a5807718: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0xf8d9d311a580771a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;
```
