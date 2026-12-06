# Devirtualized pseudocode — chain bdll_180395d9e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180395d9e` |
| seed | `0x139bfbd16350d9bb` |
| insns_emulated | `3446` |
| expected_insns | `981` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd53c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 962 |
| raw mem_writes | 5968 |
| stmts after lifting | 2308 |
| constant-only writes before fold | 1070 |
| constant-only writes after fold  | 1070 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 524 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd53e
```

## CSE common sub-expressions

```
    t1 = (v2829 + v2868)
    t2 = (v2942 - v2934)
    t3 = (v2952 + v2944)
    t4 = (v2962 + v2934)
    t5 = (v2987 ^ v2985)
    t6 = (v2989 * v2985)
    t7 = (v3000 >> 0x3c)
    t8 = (v3009 >> 0x20)
    t9 = (v3011 >> (zext<64>(extract<7:0>(v3002)) & 0x3f))
   t10 = (v3027 ^ v3025)
   t11 = (v3029 * v3025)
   t12 = (v3040 >> 0x3c)
   t13 = (v3049 >> 0x20)
   t14 = (v3051 >> (zext<64>(extract<7:0>(v3042)) & 0x3f))
   t15 = (v3018 ^ v2996)
   t16 = (v3065 * v2985)
   t17 = (v3058 ^ v3036)
   t18 = (v3076 * v3025)
   t19 = (v3089 ^ v3087)
   t20 = (v3091 * v3087)
   t21 = (v3102 >> 0x3c)
   t22 = (v3111 >> 0x20)
   t23 = (v3113 >> (zext<64>(extract<7:0>(v3104)) & 0x3f))
   t24 = (v3129 ^ v3127)
   t25 = (v3131 * v3127)
   t26 = (v3142 >> 0x3c)
   t27 = (v3151 >> 0x20)
   t28 = (v3153 >> (zext<64>(extract<7:0>(v3144)) & 0x3f))
   t29 = (v3120 ^ v3098)
   t30 = (v3167 * v3087)
   t31 = (v3160 ^ v3138)
   t32 = (v3178 * v3127)
   t33 = (v3083 ^ v3072)
   t34 = (v3174 ^ v3072)
   t35 = (v3185 ^ v3072)
   t36 = (v3221 ^ v3214)
   t37 = concat(0x0, ((v3235 == 1) ? 0x1 : 0x0))
   t38 = (v3257 ^ v3207)
   t39 = (v3281 ^ v3200)
   t40 = concat(0x0, ((v3295 == 1) ? 0x1 : 0x0))
   t41 = (v4003 ^ v4001)
   t42 = (v4005 * v4001)
   t43 = (v4016 >> 0x3c)
   t44 = (v4025 >> 0x20)
   t45 = (v4027 >> (zext<64>(extract<7:0>(v4018)) & 0x3f))
   t46 = (v4034 ^ v4012)
   t47 = (v4041 * v4001)
   t48 = (v4054 ^ v4052)
   t49 = (v4056 * v4052)
   t50 = (v4067 >> 0x3c)
   t51 = (v4076 >> 0x20)
   t52 = (v4078 >> (zext<64>(extract<7:0>(v4069)) & 0x3f))
   t53 = (v4085 ^ v4063)
   t54 = (v4092 * v4052)
   t55 = (v4099 ^ v4048)
   t56 = concat(0xff9b066a80e983, ((v4138 == 1) ? 0x1 : 0x0))
   t57 = (v4148 ^ v4146)
   t58 = (v4161 * v4146)
   t59 = (v4172 >> 0x3c)
   t60 = (v4181 >> 0x20)
   t61 = (v4183 >> (zext<64>(extract<7:0>(v4174)) & 0x3f))
   t62 = (v4190 ^ v4168)
   t63 = (v4197 * v4146)
   t64 = (v4204 ^ v4048)
   t65 = concat(0x7c516ad4b42431, ((v4223 == 1) ? 0x1 : 0x0))
   t66 = (v4233 ^ v4231)
   t67 = (v4235 * v4231)
   t68 = (v4246 >> 0x3c)
   t69 = (v4255 >> 0x20)
   t70 = (v4257 >> (zext<64>(extract<7:0>(v4248)) & 0x3f))
   t71 = (v4264 ^ v4242)
   t72 = (v4271 * v4231)
   t73 = (v4278 ^ v4048)
   t74 = concat(0x0, ((v4297 == 1) ? 0x1 : 0x0))
   t75 = (v4311 ^ v4309)
   t76 = (v4313 * v4309)
   t77 = (v4324 >> 0x3c)
   t78 = (v4333 >> 0x20)
   t79 = (v4335 >> (zext<64>(extract<7:0>(v4326)) & 0x3f))
   t80 = (v4342 ^ v4320)
   t81 = (v4349 * v4309)
   t82 = (v4362 ^ v4360)
   t83 = (v4364 * v4360)
   t84 = (v4375 >> 0x3c)
   t85 = (v4384 >> 0x20)
   t86 = (v4386 >> (zext<64>(extract<7:0>(v4377)) & 0x3f))
   t87 = (v4393 ^ v4371)
   t88 = (v4400 * v4360)
   t89 = zext<?>(v4411)
   t90 = concat(extract<63:8>(v4412), (((v4223 == 1) ? 0x1 : 0x0) & ((v4138 == 1) ? 0x1 : 0x0)))
   t91 = concat(extract<63:8>(v4412), ((((v4223 == 1) ? 0x1 : 0x0) & ((v4138 == 1) ? 0x1 : 0x0)) & ((v4297 == 1) ? 0x1 : 0x0)))
   t92 = zext<?>(v4429)
   t93 = zext<?>(v4432)
   t94 = (v4407 ^ v4356)
   t95 = concat(0xff9b066a80e983, ((v4477 == 1) ? 0x1 : 0x0))
   t96 = (v4500 ^ v4485)
   t97 = (v4502 * v4485)
   t98 = (v4513 >> 0x3c)
   t99 = (v4522 >> 0x20)
  t100 = (v4524 >> (zext<64>(extract<7:0>(v4515)) & 0x3f))
  t101 = (v4531 ^ v4509)
  t102 = (v4538 * v4485)
  t103 = (v4545 ^ v4356)
  t104 = concat(extract<63:8>(v4356), ((v4577 == 1) ? 0x1 : 0x0))
  t105 = (v4487 ^ v4585)
  t106 = (v4587 * v4585)
  t107 = (v4598 >> 0x3c)
  t108 = (v4607 >> 0x20)
  t109 = (v4609 >> (zext<64>(extract<7:0>(v4600)) & 0x3f))
  t110 = (v4616 ^ v4594)
  t111 = (v4623 * v4585)
  t112 = (v4630 ^ v4556)
  t113 = concat(extract<63:8>(v4634), ((v4649 == 1) ? 0x1 : 0x0))
  t114 = concat(extract<63:8>(v4356), (((v4577 == 1) ? 0x1 : 0x0) & ((v4477 == 1) ? 0x1 : 0x0)))
  t115 = concat(extract<63:8>(v4356), ((((v4577 == 1) ? 0x1 : 0x0) & ((v4477 == 1) ? 0x1 : 0x0)) & ((v4649 == 1) ? 0x1 : 0x0)))
  t116 = zext<?>(v4696)
  t117 = zext<?>(v4699)
  t118 = (v4740 | v4707)
  t119 = (v4720 | v4755)
  t120 = (v4802 * v4784)
  t121 = (v4808 + v4804)
  t122 = (v4818 | v3259)
  t123 = (v4810 * v2050)
  t124 = (v4820 | v3230)
  t125 = concat(0x0, ((v4856 == 0) ? 0x1 : 0x0))
  t126 = (v4871 | v4858)
  t127 = (v4915 | v4718)
  t128 = (v4873 | v4742)
  t129 = (v4940 | v4933)
  t130 = (v4954 | v4707)
  t131 = (v4963 * v4956)
  t132 = (v4969 + v4965)
  t133 = (v5137 - v5139)
  t134 = (v5141 + v5130)
  t135 = (v5157 + v5149)
  t136 = (v5171 ^ v5167)
  t137 = (v5173 * v5167)
  t138 = (v5184 >> 0x3c)
  t139 = (v5193 >> 0x20)
  t140 = (v5195 >> (zext<64>(extract<7:0>(v5186)) & 0x3f))
  t141 = (v5202 ^ v5180)
  t142 = (v5226 * v5167)
  t143 = (v5233 ^ v3072)
  t144 = (v5324 + v5244)
  t145 = concat(0x0, ((v3264 == 1) ? 0x1 : 0x0))
  t146 = concat(0x0, (((v3264 == 1) ? 0x1 : 0x0) & v3318))
  t147 = zext<?>(v5344)
  t148 = zext<?>(v5347)
  t149 = (v5326 * v5348)
  t150 = (v5370 - v5366)
  t151 = (v5380 + v5366)
  t152 = (v5392 - v5384)
  t153 = (v5402 + v5394)
  t154 = (v5424 * v5224)
  t155 = (v5428 * v4707)
  t156 = (v5432 + v5224)
  t157 = (v5426 ^ v5444)
  t158 = (v5446 * v5444)
  t159 = (v5457 >> 0x3c)
  t160 = (v5466 >> 0x20)
  t161 = (v5468 >> (zext<64>(extract<7:0>(v5459)) & 0x3f))
  t162 = (v5475 ^ v5453)
  t163 = (v5482 * v5444)
  t164 = (v5489 ^ v4048)
  t165 = (v5511 - v5416)
  t166 = (v5525 - v5416)
  t167 = (v5527 - v5521)
  t168 = (v5543 + v5535)
  t169 = (v5553 * v4784)
  t170 = (v5559 + v5555)
  t171 = (v5571 * v5020)
  t172 = (v5578 + v5582)
  t173 = (v5561 * v5582)
  t174 = (v5582 ^ v5596)
  t175 = (v5598 * v5596)
  t176 = (v5609 >> 0x3c)
  t177 = (v5618 >> 0x20)
  t178 = (v5620 >> (zext<64>(extract<7:0>(v5611)) & 0x3f))
  t179 = (v5627 ^ v5605)
  t180 = (v5634 * v5596)
  t181 = (v5641 ^ v4356)
  t182 = (v5545 * v4433)
  t183 = (v5521 + v5652)
  t184 = (v5656 + v5416)
  t185 = (v5666 - v5416)
  t186 = (v5668 - v5521)
  t187 = (v5676 - v5652)
  t188 = (v5692 - v5658)
  t189 = (v5684 - v5704)
  t190 = (v5716 + v5708)
  t191 = (v5658 + v4994)
  t192 = (v5726 + v5704)
  t193 = (v5742 + v5734)
  t194 = (v5718 * v5752)
  t195 = (v5744 + v5754)
  t196 = (v5816 * v5020)
  t197 = (v4933 | v4873)
  t198 = (v5822 * v5020)
  t199 = (v5833 * v5835)
  t200 = (v5837 + v5818)
  t201 = (v5829 * v5814)
  t202 = (v5020 * v5835)
  t203 = (v5584 + v5849)
  t204 = (v5853 + v5849)
  t205 = (v5841 + v5873)
  t206 = (v5865 - v5873)
  t207 = (v5885 * v5752)
  t208 = (v5893 + v5877)
  t209 = (v5918 * v5022)
  t210 = (v5924 * v5022)
  t211 = (v5932 * v5930)
  t212 = (v5934 + v5920)
  t213 = (v5955 * v5022)
  t214 = (v5957 + v5948)
  t215 = (v5926 * v5916)
  t216 = (v5973 + v5961)
  t217 = (v5022 * v5930)
  t218 = (v5975 + v5969)
  t219 = (v5983 + v5969)
  t220 = (v5938 + v6003)
  t221 = (v5995 - v6003)
  t222 = (v6015 * v5752)
  t223 = (v6023 + v6007)
  t224 = (v6061 * v6063)
  t225 = (v4947 * v6063)
  t226 = (v6073 * v6069)
  t227 = (v6075 + v6065)
  t228 = (v6087 * v6063)
  t229 = (v6069 * v6059)
  t230 = (v6093 + v6089)
  t231 = (v6097 * v5752)
  t232 = (v6105 + v6079)
  t233 = (v6132 * v4784)
  t234 = (v6163 | v4873)
  t235 = zext<?>(v6353)
  t236 = concat(extract<63:8>(v6354), (((v3235 == 1) ? 0x1 : 0x0) & ((v3264 == 1) ? 0x1 : 0x0)))
  t237 = zext<?>(v6364)
  t238 = zext<?>(v6369)
  t239 = (v6370 * v6296)
  t240 = (v6389 * v6385)
  t241 = (v6397 * v6395)
  t242 = extract<127:64>((zext<?>(v6397) * 0x46836d58d9e2feb4))
  t243 = (v6400 + v6391)
  t244 = (v6404 + v6312)
  t245 = ((v6418 + v6345) + zext<?>(v6428))
  t246 = (v6495 * v6385)
  t247 = (v6503 * v6501)
  t248 = extract<127:64>((zext<?>(v6503) * 0xb97c92a7261d014c))
  t249 = (v6506 + v6497)
  t250 = (v6510 + v6479)
  t251 = ((v6524 + v6487) + zext<?>(v6534))
  t252 = concat(extract<63:8>(v6505), ((v4223 == 1) ? 0x1 : 0x0))
  t253 = concat(extract<63:8>(v6505), (((v4223 == 1) ? 0x1 : 0x0) & ((v4297 == 1) ? 0x1 : 0x0)))
  t254 = concat(extract<63:8>(v6505), ((((v4223 == 1) ? 0x1 : 0x0) & ((v4297 == 1) ? 0x1 : 0x0)) & ((v4138 == 1) ? 0x1 : 0x0)))
  t255 = zext<?>(v6565)
  t256 = zext<?>(v6570)
  t257 = concat(0x0, ((v4649 == 1) ? 0x1 : 0x0))
  t258 = concat(0x0, (((v4649 == 1) ? 0x1 : 0x0) & ((v4577 == 1) ? 0x1 : 0x0)))
  t259 = concat(0x0, ((((v4649 == 1) ? 0x1 : 0x0) & ((v4577 == 1) ? 0x1 : 0x0)) & ((v4477 == 1) ? 0x1 : 0x0)))
  t260 = zext<?>(v6642)
  t261 = zext<?>(v6645)
  t262 = zext<?>(v6660)
  t263 = zext<?>(v6668)
  t264 = concat(extract<63:8>(v6653), 0x1)
  t265 = zext<?>(v6701)
  t266 = (v6709 * v6532)
  t267 = extract<127:64>((zext<?>(v6709) * zext<?>(v6532)))
  t268 = (v6540 * v6702)
  t269 = (v6712 + v6716)
  t270 = (v6711 + v6426)
  t271 = ((v6720 + v6434) + zext<?>(v6730))
  t272 = (v6781 + v5237)
  t273 = (v6795 & v6791)
  t274 = (0x124 + v6793)
  t275 = (v6804 & v6791)
  t276 = (v6783 * v5348)
  t277 = (v6793 >> 0x28)
  t278 = zext<?>(v6832)
  t279 = (v6833 << 0x28)
  t280 = (v6848 + v6841)
  t281 = (v6858 + v6813)
  t282 = (v6806 - v6860)
  t283 = (v6850 + v6862)
  t284 = (v6813 + v6878)
  t285 = (v5645 - v6882)
  t286 = -(v6882)
  t287 = (v6906 - v6858)
  t288 = (v6916 + v6908)
  t289 = (v6940 + v6932)
  t290 = (v6908 - v6956)
  t291 = (v6966 + v6958)
  t292 = (v6976 - v6952)
  t293 = (v6968 * v6992)
  t294 = (v6984 - v6994)
  t295 = (v7006 + v6998)
  t296 = (v6878 + v6860)
  t297 = (v7016 + v6956)
  t298 = (v7024 + v6994)
  t299 = (v7040 + v7032)
  t300 = (v7008 * v4707)
  t301 = (v7042 + v7050)
  t302 = zext<?>(v7130)
  t303 = zext<?>(v7135)
  t304 = (v7187 * v6571)
  t305 = (v7195 + v7177)
  t306 = (v7199 >> 0x20)
  t307 = (v7267 + v5493)
  t308 = zext<?>(v7283)
  t309 = zext<?>(v7310)
  t310 = (v7275 >> 0x10)
  t311 = (v7335 - v7328)
  t312 = (v7342 * v6571)
  t313 = (v7350 + v7328)
  t314 = (v7354 >> 0x20)
  t315 = (v7381 * v7383)
  t316 = (v7389 * v7383)
  t317 = (v7395 + v7391)
  t318 = (v7391 - v7405)
  t319 = (v7417 + v7409)
  t320 = (v7439 + v7431)
  t321 = (v7431 - v7449)
  t322 = (v7461 + v7453)
  t323 = (v7463 * v6992)
  t324 = (v7453 - v7471)
  t325 = (v7483 + v7475)
  t326 = (v7475 - v7493)
  t327 = (v7505 + v7497)
  t328 = (v7507 * v4707)
  t329 = (v7385 + v7149)
  t330 = (v7519 + v7405)
  t331 = (v7535 + v7449)
  t332 = (v7543 + v7471)
  t333 = (v7551 + v7493)
  t334 = (v7559 + v7515)
  t335 = (v7575 + v7567)
  t336 = (v7577 + v5758)
  t337 = zext<?>(v7679)
  t338 = (v7786 * v7784)
  t339 = (v7792 >> 0x20)
  t340 = (v7801 >> 0x3c)
  t341 = (v7794 >> (zext<64>(extract<7:0>(v7803)) & 0x3f))
  t342 = (v7810 ^ v7788)
  t343 = (v7817 * v7784)
  t344 = (v7824 ^ v7782)
  t345 = (v7835 * v7828)
  t346 = -(v7837)
  t347 = (v7853 * v7828)
  t348 = -(v7855)
  t349 = (v7871 * v7828)
  t350 = -(v7873)
  t351 = (v7889 * v7828)
  t352 = -(v7891)
  t353 = (v7907 * v7828)
  t354 = (v7913 ^ v7782)
  t355 = (v7915 ^ v7909)
  t356 = (v7929 * v7828)
  t357 = (v7935 - v7931)
  t358 = extract<63:56>(v2059)
  t359 = extract<55:48>(v2059)
  t360 = extract<47:40>(v2059)
  t361 = extract<39:32>(v2059)
  t362 = extract<31:24>(v2059)
  t363 = extract<23:16>(v2059)
  t364 = extract<15:8>(v2059)
  t365 = extract<63:56>(v2050)
  t366 = extract<55:48>(v2050)
  t367 = extract<47:40>(v2050)
  t368 = extract<39:32>(v2050)
  t369 = extract<31:24>(v2050)
  t370 = extract<23:16>(v2050)
  t371 = extract<15:8>(v2050)
  t372 = extract<63:56>(v2056)
  t373 = extract<55:48>(v2056)
  t374 = extract<47:40>(v2056)
  t375 = extract<39:32>(v2056)
  t376 = extract<31:24>(v2056)
  t377 = extract<23:16>(v2056)
  t378 = extract<15:8>(v2056)
  t379 = extract<63:56>(v2048)
  t380 = extract<55:48>(v2048)
  t381 = extract<47:40>(v2048)
  t382 = extract<39:32>(v2048)
  t383 = extract<31:24>(v2048)
  t384 = extract<23:16>(v2048)
  t385 = extract<15:8>(v2048)
  t386 = extract<63:56>(v2049)
  t387 = extract<55:48>(v2049)
  t388 = extract<47:40>(v2049)
  t389 = extract<39:32>(v2049)
  t390 = extract<31:24>(v2049)
  t391 = extract<23:16>(v2049)
  t392 = extract<15:8>(v2049)
  t393 = extract<63:56>(v2055)
  t394 = extract<55:48>(v2055)
  t395 = extract<47:40>(v2055)
  t396 = extract<39:32>(v2055)
  t397 = extract<31:24>(v2055)
  t398 = extract<23:16>(v2055)
  t399 = extract<15:8>(v2055)
  t400 = extract<63:56>(v2054)
  t401 = extract<55:48>(v2054)
  t402 = extract<47:40>(v2054)
  t403 = extract<39:32>(v2054)
  t404 = extract<31:24>(v2054)
  t405 = extract<23:16>(v2054)
  t406 = extract<15:8>(v2054)
  t407 = extract<63:56>(v2051)
  t408 = extract<55:48>(v2051)
  t409 = extract<47:40>(v2051)
  t410 = extract<39:32>(v2051)
  t411 = extract<31:24>(v2051)
  t412 = extract<23:16>(v2051)
  t413 = extract<15:8>(v2051)
  t414 = extract<63:56>(v2247)
  t415 = extract<55:48>(v2247)
  t416 = extract<47:40>(v2247)
  t417 = extract<39:32>(v2247)
  t418 = extract<31:24>(v2247)
  t419 = extract<23:16>(v2247)
  t420 = extract<15:8>(v2247)
  t421 = extract<63:56>(v2058)
  t422 = extract<55:48>(v2058)
  t423 = extract<47:40>(v2058)
  t424 = extract<39:32>(v2058)
  t425 = extract<31:24>(v2058)
  t426 = extract<23:16>(v2058)
  t427 = extract<15:8>(v2058)
  t428 = extract<63:56>(v2053)
  t429 = extract<55:48>(v2053)
  t430 = extract<47:40>(v2053)
  t431 = extract<39:32>(v2053)
  t432 = extract<31:24>(v2053)
  t433 = extract<23:16>(v2053)
  t434 = extract<15:8>(v2053)
  t435 = extract<63:56>(v2057)
  t436 = extract<55:48>(v2057)
  t437 = extract<47:40>(v2057)
  t438 = extract<39:32>(v2057)
  t439 = extract<31:24>(v2057)
  t440 = extract<23:16>(v2057)
  t441 = extract<15:8>(v2057)
  t442 = extract<63:56>(v2868)
  t443 = extract<55:48>(v2868)
  t444 = extract<47:40>(v2868)
  t445 = extract<39:32>(v2868)
  t446 = extract<31:24>(v2868)
  t447 = extract<23:16>(v2868)
  t448 = extract<15:8>(v2868)
  t449 = extract<63:56>(v2966)
  t450 = extract<55:48>(v2966)
  t451 = extract<47:40>(v2966)
  t452 = extract<39:32>(v2966)
  t453 = extract<31:24>(v2966)
  t454 = extract<23:16>(v2966)
  t455 = extract<15:8>(v2966)
  t456 = extract<63:56>(v3072)
  t457 = extract<55:48>(v3072)
  t458 = extract<47:40>(v3072)
  t459 = extract<39:32>(v3072)
  t460 = extract<31:24>(v3072)
  t461 = extract<23:16>(v3072)
  t462 = extract<15:8>(v3072)
  t463 = extract<63:56>(v3230)
  t464 = extract<55:48>(v3230)
  t465 = extract<47:40>(v3230)
  t466 = extract<39:32>(v3230)
  t467 = extract<31:24>(v3230)
  t468 = extract<23:16>(v3230)
  t469 = extract<15:8>(v3230)
  t470 = ((v3235 == 1) ? 0x1 : 0x0)
  t471 = extract<31:0>(v3248)
  t472 = extract<63:56>(v3259)
  t473 = extract<55:48>(v3259)
  t474 = extract<47:40>(v3259)
  t475 = extract<39:32>(v3259)
  t476 = extract<31:24>(v3259)
  t477 = extract<23:16>(v3259)
  t478 = extract<15:8>(v3259)
  t479 = ((v3264 == 1) ? 0x1 : 0x0)
  t480 = extract<63:56>(v3290)
  t481 = extract<55:48>(v3290)
  t482 = extract<47:40>(v3290)
  t483 = extract<39:32>(v3290)
  t484 = extract<31:24>(v3290)
  t485 = extract<23:16>(v3290)
  t486 = extract<15:8>(v3290)
  t487 = (v4123 - v4130)
  t488 = ((v4138 == 1) ? 0x1 : 0x0)
  t489 = extract<63:56>(v2823)
  t490 = extract<55:48>(v2823)
  t491 = extract<47:40>(v2823)
  t492 = extract<39:32>(v2823)
  t493 = extract<31:24>(v2823)
  t494 = extract<23:16>(v2823)
  t495 = extract<15:8>(v2823)
  t496 = (v4208 - v4215)
  t497 = ((v4223 == 1) ? 0x1 : 0x0)
  t498 = (v4282 - v4289)
  t499 = ((v4297 == 1) ? 0x1 : 0x0)
  t500 = extract<31:0>(v4225)
  t501 = ((((v4223 == 1) ? 0x1 : 0x0) & ((v4138 == 1) ? 0x1 : 0x0)) & ((v4297 == 1) ? 0x1 : 0x0))
  t502 = zext<?>(v4428)
  t503 = (v4429 & 0x1)
  t504 = extract<63:56>(v4433)
  t505 = extract<55:48>(v4433)
  t506 = extract<47:40>(v4433)
  t507 = extract<39:32>(v4433)
  t508 = extract<31:24>(v4432)
  t509 = extract<23:16>(v4432)
  t510 = extract<15:8>(v4432)
  t511 = (v4462 - v4469)
  t512 = ((v4477 == 1) ? 0x1 : 0x0)
  t513 = extract<63:56>(v4307)
  t514 = extract<55:48>(v4307)
  t515 = extract<47:40>(v4307)
  t516 = extract<39:32>(v4307)
  t517 = extract<31:24>(v4307)
  t518 = extract<23:16>(v4307)
  t519 = extract<15:8>(v4307)
  t520 = extract<63:56>(v4356)
  t521 = extract<55:48>(v4356)
  t522 = extract<47:40>(v4356)
  t523 = extract<39:32>(v4356)
  t524 = extract<31:24>(v4356)
  t525 = extract<23:16>(v4356)
  t526 = extract<15:8>(v4356)
  t527 = (v4549 - v4569)
  t528 = ((v4577 == 1) ? 0x1 : 0x0)
  t529 = (v4634 - v4641)
  t530 = ((v4649 == 1) ? 0x1 : 0x0)
  t531 = ((((v4577 == 1) ? 0x1 : 0x0) & ((v4477 == 1) ? 0x1 : 0x0)) & ((v4649 == 1) ? 0x1 : 0x0))
  t532 = zext<?>(v4695)
  t533 = (v4696 & 0x1)
  t534 = extract<63:56>(v4720)
  t535 = extract<55:48>(v4720)
  t536 = extract<47:40>(v4720)
  t537 = extract<39:32>(v4720)
  t538 = extract<63:56>(v4707)
  t539 = extract<55:48>(v4707)
  t540 = extract<47:40>(v4707)
  t541 = extract<39:32>(v4707)
  t542 = extract<31:24>(v4699)
  t543 = extract<23:16>(v4699)
  t544 = extract<15:8>(v4699)
  t545 = extract<63:56>(v4755)
  t546 = extract<55:48>(v4755)
  t547 = extract<47:40>(v4755)
  t548 = extract<39:32>(v4755)
  t549 = extract<31:24>(v4755)
  t550 = extract<23:16>(v4755)
  t551 = extract<15:8>(v4755)
  t552 = extract<63:56>(v4784)
  t553 = extract<55:48>(v4784)
  t554 = extract<47:40>(v4784)
  t555 = extract<39:32>(v4784)
  t556 = extract<31:24>(v4784)
  t557 = extract<23:16>(v4784)
  t558 = extract<15:8>(v4784)
  t559 = extract<63:56>(v4829)
  t560 = extract<55:48>(v4829)
  t561 = extract<47:40>(v4829)
  t562 = extract<39:32>(v4829)
  t563 = extract<31:24>(v4829)
  t564 = extract<23:16>(v4829)
  t565 = extract<15:8>(v4829)
  t566 = extract<63:56>(v4873)
  t567 = extract<55:48>(v4873)
  t568 = extract<47:40>(v4873)
  t569 = extract<39:32>(v4873)
  t570 = extract<31:24>(v4873)
  t571 = extract<23:16>(v4873)
  t572 = extract<15:8>(v4873)
  t573 = extract<63:56>(v5024)
  t574 = extract<55:48>(v5024)
  t575 = extract<47:40>(v5024)
  t576 = extract<39:32>(v5024)
  t577 = extract<31:24>(v5024)
  t578 = extract<23:16>(v5024)
  t579 = extract<15:8>(v5024)
  t580 = extract<63:56>(v5037)
  t581 = extract<55:48>(v5037)
  t582 = extract<47:40>(v5037)
  t583 = extract<39:32>(v5037)
  t584 = extract<31:24>(v5037)
  t585 = extract<23:16>(v5037)
  t586 = extract<15:8>(v5037)
  t587 = extract<63:56>(v5169)
  t588 = extract<55:48>(v5169)
  t589 = extract<47:40>(v5169)
  t590 = extract<39:32>(v5169)
  t591 = extract<31:24>(v5169)
  t592 = extract<23:16>(v5169)
  t593 = extract<15:8>(v5169)
  t594 = extract<63:56>(v5237)
  t595 = extract<55:48>(v5237)
  t596 = extract<47:40>(v5237)
  t597 = extract<39:32>(v5237)
  t598 = extract<31:24>(v5237)
  t599 = extract<23:16>(v5237)
  t600 = extract<15:8>(v5237)
  t601 = (((v3264 == 1) ? 0x1 : 0x0) & v3318)
  t602 = zext<?>(v5343)
  t603 = (v5344 & extract<31:0>(v3248))
  t604 = extract<63:56>(v5348)
  t605 = extract<55:48>(v5348)
  t606 = extract<47:40>(v5348)
  t607 = extract<39:32>(v5348)
  t608 = extract<31:24>(v5347)
  t609 = extract<23:16>(v5347)
  t610 = extract<15:8>(v5347)
  t611 = extract<63:56>(v5493)
  t612 = extract<55:48>(v5493)
  t613 = extract<47:40>(v5493)
  t614 = extract<39:32>(v5493)
  t615 = extract<31:24>(v5493)
  t616 = extract<23:16>(v5493)
  t617 = extract<15:8>(v5493)
  t618 = extract<63:56>(v5758)
  t619 = extract<55:48>(v5758)
  t620 = extract<47:40>(v5758)
  t621 = extract<39:32>(v5758)
  t622 = extract<31:24>(v5758)
  t623 = extract<23:16>(v5758)
  t624 = extract<15:8>(v5758)
  t625 = extract<63:56>(v5436)
  t626 = extract<55:48>(v5436)
  t627 = extract<47:40>(v5436)
  t628 = extract<39:32>(v5436)
  t629 = extract<31:24>(v5436)
  t630 = extract<23:16>(v5436)
  t631 = extract<15:8>(v5436)
  t632 = extract<63:56>(v5801)
  t633 = extract<55:48>(v5801)
  t634 = extract<47:40>(v5801)
  t635 = extract<39:32>(v5801)
  t636 = extract<31:24>(v5801)
  t637 = extract<23:16>(v5801)
  t638 = extract<15:8>(v5801)
  t639 = extract<63:56>(v5897)
  t640 = extract<55:48>(v5897)
  t641 = extract<47:40>(v5897)
  t642 = extract<39:32>(v5897)
  t643 = extract<31:24>(v5897)
  t644 = extract<23:16>(v5897)
  t645 = extract<15:8>(v5897)
  t646 = extract<63:56>(v6027)
  t647 = extract<55:48>(v6027)
  t648 = extract<47:40>(v6027)
  t649 = extract<39:32>(v6027)
  t650 = extract<31:24>(v6027)
  t651 = extract<23:16>(v6027)
  t652 = extract<15:8>(v6027)
  t653 = extract<63:56>(v5592)
  t654 = extract<55:48>(v5592)
  t655 = extract<47:40>(v5592)
  t656 = extract<39:32>(v5592)
  t657 = extract<31:24>(v5592)
  t658 = extract<23:16>(v5592)
  t659 = extract<15:8>(v5592)
  t660 = extract<63:56>(v6109)
  t661 = extract<55:48>(v6109)
  t662 = extract<47:40>(v6109)
  t663 = extract<39:32>(v6109)
  t664 = extract<31:24>(v6109)
  t665 = extract<23:16>(v6109)
  t666 = extract<15:8>(v6109)
  t667 = extract<63:56>(v6144)
  t668 = extract<55:48>(v6144)
  t669 = extract<47:40>(v6144)
  t670 = extract<39:32>(v6144)
  t671 = extract<31:24>(v6144)
  t672 = extract<23:16>(v6144)
  t673 = extract<15:8>(v6144)
  t674 = (((v3235 == 1) ? 0x1 : 0x0) & ((v3264 == 1) ? 0x1 : 0x0))
  t675 = zext<?>(v6363)
  t676 = (extract<31:0>(v6367) & v6364)
  t677 = ((((v4223 == 1) ? 0x1 : 0x0) & ((v4297 == 1) ? 0x1 : 0x0)) & ((v4138 == 1) ? 0x1 : 0x0))
  t678 = zext<?>(v6564)
  t679 = (v6565 & 0x1)
  t680 = ((((v4649 == 1) ? 0x1 : 0x0) & ((v4577 == 1) ? 0x1 : 0x0)) & ((v4477 == 1) ? 0x1 : 0x0))
  t681 = zext<?>(v6641)
  t682 = (v6642 & 0x1)
  t683 = (0x1 | v6570)
  t684 = (v6660 | v6645)
  t685 = (v6668 | 0x1)
  t686 = extract<63:56>(v6736)
  t687 = extract<55:48>(v6736)
  t688 = extract<47:40>(v6736)
  t689 = extract<39:32>(v6736)
  t690 = extract<31:24>(v6736)
  t691 = extract<23:16>(v6736)
  t692 = extract<15:8>(v6736)
  t693 = extract<63:56>(v6728)
  t694 = extract<55:48>(v6728)
  t695 = extract<47:40>(v6728)
  t696 = extract<39:32>(v6728)
  t697 = extract<31:24>(v6728)
  t698 = extract<23:16>(v6728)
  t699 = extract<15:8>(v6728)
  t700 = (v6806 - v6797)
  t701 = (extract<31:0>(v6817) + zext<?>(v6826))
  t702 = extract<63:56>(v7054)
  t703 = extract<55:48>(v7054)
  t704 = extract<47:40>(v7054)
  t705 = extract<39:32>(v7054)
  t706 = extract<31:24>(v7054)
  t707 = extract<15:8>(v7054)
  t708 = (0xffff7246 * v6570)
  t709 = (v7130 + 0xfcf9)
  t710 = extract<15:8>(v7135)
  t711 = extract<15:0>(v7135)
  t712 = extract<31:24>(v7199)
  t713 = extract<23:16>(v7199)
  t714 = extract<15:8>(v7199)
  t715 = extract<31:0>(v7199)
  t716 = extract<15:8>(v7214)
  t717 = extract<7:0>(v7214)
  t718 = extract<15:0>(v7214)
  t719 = extract<31:0>(v7275)
  t720 = (v7283 * v6570)
  t721 = extract<15:8>(v7310)
  t722 = extract<15:0>(v7310)
  t723 = extract<31:24>(v7354)
  t724 = extract<23:16>(v7354)
  t725 = extract<15:8>(v7354)
  t726 = extract<31:0>(v7354)
  t727 = extract<15:8>(v7369)
  t728 = extract<7:0>(v7369)
  t729 = extract<15:0>(v7369)
  t730 = concat(v6745, v6746, v6747, v6748, v6749, v6750, v6751, v6752, v6756, v6757, v6758, v6759, v6760, v6761, v6762, v6763)
  t731 = extract<63:56>(v7643)
  t732 = extract<55:48>(v7643)
  t733 = extract<47:40>(v7643)
  t734 = extract<39:32>(v7643)
  t735 = extract<31:24>(v7643)
  t736 = extract<23:16>(v7643)
  t737 = extract<15:8>(v7643)
  t738 = extract<63:56>(v7647)
  t739 = extract<55:48>(v7647)
  t740 = extract<47:40>(v7647)
  t741 = extract<39:32>(v7647)
  t742 = extract<31:24>(v7647)
  t743 = extract<15:8>(v7647)
  t744 = extract<63:56>(v7663)
  t745 = extract<55:48>(v7663)
  t746 = extract<47:40>(v7663)
  t747 = extract<39:32>(v7663)
  t748 = extract<31:24>(v7663)
  t749 = extract<15:8>(v7663)
  t750 = extract<63:56>(v7621)
  t751 = extract<55:48>(v7621)
  t752 = extract<47:40>(v7621)
  t753 = extract<39:32>(v7621)
  t754 = extract<31:24>(v7621)
  t755 = extract<23:16>(v7621)
  t756 = extract<15:8>(v7621)
  t757 = extract<63:56>(v7655)
  t758 = extract<55:48>(v7655)
  t759 = extract<47:40>(v7655)
  t760 = extract<39:32>(v7655)
  t761 = extract<31:24>(v7655)
  t762 = extract<23:16>(v7655)
  t763 = extract<15:8>(v7655)
  t764 = extract<7:0>(v7931)
  t765 = (0x2 * extract<7:0>(v7931))
  t766 = (0x3 * extract<7:0>(v7931))
  t767 = (0x4 * extract<7:0>(v7931))
  t768 = (0x5 * extract<7:0>(v7931))
  t769 = (0x6 * extract<7:0>(v7931))
  t770 = (0x7 * extract<7:0>(v7931))
  t771 = (0x8 * extract<7:0>(v7931))
  t772 = (0x9 * extract<7:0>(v7931))
  t773 = (0xa * extract<7:0>(v7931))
  t774 = (0xb * extract<7:0>(v7931))
  t775 = (0xc * extract<7:0>(v7931))
  t776 = (0xd * extract<7:0>(v7931))
  t777 = (0xe * extract<7:0>(v7931))
  t778 = (0xf * extract<7:0>(v7931))
  t779 = (0x10 * extract<7:0>(v7931))
  t780 = (0x11 * extract<7:0>(v7931))
  t781 = (0x12 * extract<7:0>(v7931))
  t782 = (0x13 * extract<7:0>(v7931))
  t783 = (0x14 * extract<7:0>(v7931))
  t784 = (0x15 * extract<7:0>(v7931))
  t785 = (0x16 * extract<7:0>(v7931))
  t786 = (0x17 * extract<7:0>(v7931))
  t787 = (0x18 * extract<7:0>(v7931))
  t788 = (0x19 * extract<7:0>(v7931))
  t789 = (0x1a * extract<7:0>(v7931))
  t790 = (0x1b * extract<7:0>(v7931))
  t791 = (0x1c * extract<7:0>(v7931))
  t792 = (0x1d * extract<7:0>(v7931))
  t793 = (0x1e * extract<7:0>(v7931))
  t794 = (0x1f * extract<7:0>(v7931))
  t795 = (0x20 * extract<7:0>(v7931))
  t796 = (0x21 * extract<7:0>(v7931))
  t797 = (0x22 * extract<7:0>(v7931))
  t798 = (0x23 * extract<7:0>(v7931))
  t799 = (0x24 * extract<7:0>(v7931))
  t800 = (0x25 * extract<7:0>(v7931))
  t801 = (0x26 * extract<7:0>(v7931))
  t802 = (0x27 * extract<7:0>(v7931))
  t803 = (0x28 * extract<7:0>(v7931))
  t804 = (0x29 * extract<7:0>(v7931))
  t805 = (0x2a * extract<7:0>(v7931))
  t806 = (0x2b * extract<7:0>(v7931))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180022951: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1812c5506: mov rbp, rsp
    rbp = v2801;

    // 0x1812c5510: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x1812c5515: mov rdi, qword ptr [r12 + 0x1aa]
    rdi = v2762;

    // 0x1812c553c: mov rsi, rdx
    rsi = v2853;

    // 0x1812c5543: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x1812c5574: mov rbx, rdi
    rbx = v2825;

    // 0x1812c5583: add rax, rdx
    rax = t1;

    // 0x1812c558d: sub rsi, rax
    rsi = t2;

    // 0x1812c559a: add rdx, rsi
    rdx = t3;

    // 0x1812c559d: imul rdx, rcx
    rdx = v2954;

    // 0x1812c55a1: add rdx, rax
    rdx = t4;

    // 0x1812c55b2: mov rdi, r15
    rdi = v2823;

    // 0x1812c55b5: xor rdi, rsi
    rdi = t5;

    // 0x1812c55b8: imul rdi, rsi
    rdi = t6;

    // 0x1812c55bc: mov rcx, rdi
    rcx = v2996;

    // 0x1812c55bf: shr rcx, 0x3c
    rcx = t7;

    // 0x1812c55c3: mov rdx, rdi
    rdx = v2996;

    // 0x1812c55c6: shr rdx, 0x20
    rdx = t8;

    // 0x1812c55ca: shr rdx, cl
    rdx = t9;

    // 0x1812c55d7: mov r9, r15
    r9 = v2823;

    // 0x1812c55da: xor r9, r8
    r9 = t10;

    // 0x1812c55dd: imul r9, r8
    r9 = t11;

    // 0x1812c55e1: mov rcx, r9
    rcx = v3036;

    // 0x1812c55e4: shr rcx, 0x3c
    rcx = t12;

    // 0x1812c55e8: mov rax, r9
    rax = v3036;

    // 0x1812c55eb: shr rax, 0x20
    rax = t13;

    // 0x1812c55ef: shr rax, cl
    rax = t14;

    // 0x1812c55f2: xor rdx, rdi
    rdx = t15;

    // 0x1812c55f5: imul rdx, rsi
    rdx = t16;

    // 0x1812c55f9: xor rax, r9
    rax = t17;

    // 0x1812c55fc: imul rax, r8
    rax = t18;

    // 0x1812c560a: mov r8, r15
    r8 = v2823;

    // 0x1812c560d: xor r8, rsi
    r8 = t19;

    // 0x1812c5610: imul r8, rsi
    r8 = t20;

    // 0x1812c5614: mov rcx, r8
    rcx = v3098;

    // 0x1812c5617: shr rcx, 0x3c
    rcx = t21;

    // 0x1812c561b: mov rdi, r8
    rdi = v3098;

    // 0x1812c561e: shr rdi, 0x20
    rdi = t22;

    // 0x1812c5622: shr rdi, cl
    rdi = t23;

    // 0x1812c562f: mov r10, r15
    r10 = v2823;

    // 0x1812c5632: xor r10, r9
    r10 = t24;

    // 0x1812c5635: imul r10, r9
    r10 = t25;

    // 0x1812c5639: mov rcx, r10
    rcx = v3138;

    // 0x1812c563c: shr rcx, 0x3c
    rcx = t26;

    // 0x1812c5640: mov r11, r10
    r11 = v3138;

    // 0x1812c5643: shr r11, 0x20
    r11 = t27;

    // 0x1812c5647: shr r11, cl
    r11 = t28;

    // 0x1812c564a: xor rdi, r8
    rdi = t29;

    // 0x1812c564d: imul rdi, rsi
    rdi = t30;

    // 0x1812c5651: xor r11, r10
    r11 = t31;

    // 0x1812c5654: imul r11, r9
    r11 = t32;

    // 0x1812c565c: xor rax, rdx
    rax = t33;

    // 0x1812c565f: xor rdi, rdx
    rdi = t34;

    // 0x1812c5662: xor r11, rdx
    r11 = t35;

    // 0x1812c5671: xor rdx, r11
    rdx = t36;

    // 0x1812c5678: sete cl
    rcx = t37;

    // 0x1812c5688: xor rcx, rdi
    rcx = t38;

    // 0x1812c569f: xor rdx, rax
    rdx = t39;

    // 0x1812c56a6: sete cl
    rcx = t40;

    // 0x1812c56bf: mov rdi, rbx
    rdi = v2917;

    // 0x1812c56c7: mov r13, qword ptr [r12 + 0x1a2]
    r13 = v2747;

    // 0x1812c56d9: mov r10, r13
    r10 = v3344;

    // 0x1812c56e3: mov rcx, r10
    rcx = v3357;

    // 0x1812c56ea: mov r8, r10
    r8 = v3357;

    // 0x1812c56fe: mov rbx, r13
    rbx = v3344;

    // 0x1812c5708: mov rcx, rbx
    rcx = v3397;

    // 0x1812c570f: mov r14, rbx
    r14 = v3397;

    // 0x1812c5747: mov r10, r13
    r10 = v3344;

    // 0x1812c5751: mov rcx, r10
    rcx = v3482;

    // 0x1812c5758: mov r11, r10
    r11 = v3482;

    // 0x1812c5789: mov r10, r13
    r10 = v3344;

    // 0x1812c5793: mov rcx, r10
    rcx = v3556;

    // 0x1812c579a: mov r11, r10
    r11 = v3556;

    // 0x1812c57cd: mov r10, r13
    r10 = v3344;

    // 0x1812c57d7: mov rcx, r10
    rcx = v3637;

    // 0x1812c57de: mov rsi, r10
    rsi = v3637;

    // 0x1812c57f2: mov r14, r13
    r14 = v3344;

    // 0x1812c57fc: mov rcx, r14
    rcx = v3677;

    // 0x1812c5807: mov r12, r14
    r12 = v3677;

    // 0x1812c5852: mov r10, r13
    r10 = v3344;

    // 0x1812c585c: mov rcx, r10
    rcx = v3817;

    // 0x1812c5863: mov r11, r10
    r11 = v3817;

    // 0x1812c589d: mov r10, r13
    r10 = v3344;

    // 0x1812c58a7: mov rcx, r10
    rcx = v3912;

    // 0x1812c58ae: mov r11, r10
    r11 = v3912;

    // 0x1812c58ea: mov rbx, r15
    rbx = v2823;

    // 0x1812c58ed: xor rbx, r9
    rbx = t41;

    // 0x1812c58f0: imul rbx, r9
    rbx = t42;

    // 0x1812c58f4: mov rcx, rbx
    rcx = v4012;

    // 0x1812c58f7: shr rcx, 0x3c
    rcx = t43;

    // 0x1812c58fb: mov r11, rbx
    r11 = v4012;

    // 0x1812c58fe: shr r11, 0x20
    r11 = t44;

    // 0x1812c5902: shr r11, cl
    r11 = t45;

    // 0x1812c5905: xor r11, rbx
    r11 = t46;

    // 0x1812c5908: imul r11, r9
    r11 = t47;

    // 0x1812c5916: mov rbx, r15
    rbx = v2823;

    // 0x1812c5919: xor rbx, r9
    rbx = t48;

    // 0x1812c591c: imul rbx, r9
    rbx = t49;

    // 0x1812c5920: mov rcx, rbx
    rcx = v4063;

    // 0x1812c5923: shr rcx, 0x3c
    rcx = t50;

    // 0x1812c5927: mov r14, rbx
    r14 = v4063;

    // 0x1812c592a: shr r14, 0x20
    r14 = t51;

    // 0x1812c592e: shr r14, cl
    r14 = t52;

    // 0x1812c5931: xor r14, rbx
    r14 = t53;

    // 0x1812c5934: imul r14, r9
    r14 = t54;

    // 0x1812c5938: mov r8, rdi
    r8 = v3338;

    // 0x1812c5946: xor r14, r11
    r14 = t55;

    // 0x1812c5956: sete dil
    rdi = t56;

    // 0x1812c5968: mov r14, r15
    r14 = v2823;

    // 0x1812c5972: xor r14, rbx
    r14 = t57;

    // 0x1812c5975: imul r14, rbx
    r14 = t58;

    // 0x1812c5979: mov rcx, r14
    rcx = v4168;

    // 0x1812c597c: shr rcx, 0x3c
    rcx = t59;

    // 0x1812c5980: mov r12, r14
    r12 = v4168;

    // 0x1812c5983: shr r12, 0x20
    r12 = t60;

    // 0x1812c5987: shr r12, cl
    r12 = t61;

    // 0x1812c598a: xor r12, r14
    r12 = t62;

    // 0x1812c598d: imul r12, rbx
    r12 = t63;

    // 0x1812c5991: xor r12, r11
    r12 = t64;

    // 0x1812c59a1: sete sil
    rsi = t65;

    // 0x1812c59b3: mov r14, r15
    r14 = v2823;

    // 0x1812c59b6: xor r14, rbx
    r14 = t66;

    // 0x1812c59b9: imul r14, rbx
    r14 = t67;

    // 0x1812c59bd: mov rcx, r14
    rcx = v4242;

    // 0x1812c59c0: shr rcx, 0x3c
    rcx = t68;

    // 0x1812c59c4: mov r12, r14
    r12 = v4242;

    // 0x1812c59c7: shr r12, 0x20
    r12 = t69;

    // 0x1812c59cb: shr r12, cl
    r12 = t70;

    // 0x1812c59ce: xor r12, r14
    r12 = t71;

    // 0x1812c59d1: imul r12, rbx
    r12 = t72;

    // 0x1812c59d5: xor r12, r11
    r12 = t73;

    // 0x1812c59e5: sete al
    rax = t74;

    // 0x1812c59eb: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2673;

    // 0x1812c59ef: mov r15, qword ptr [rcx + 0xb8]
    r15 = v2054;

    // 0x1812c5a00: mov r14, r15
    r14 = v4307;

    // 0x1812c5a03: xor r14, rbx
    r14 = t75;

    // 0x1812c5a06: imul r14, rbx
    r14 = t76;

    // 0x1812c5a0a: mov rcx, r14
    rcx = v4320;

    // 0x1812c5a0d: shr rcx, 0x3c
    rcx = t77;

    // 0x1812c5a11: mov r9, r14
    r9 = v4320;

    // 0x1812c5a14: shr r9, 0x20
    r9 = t78;

    // 0x1812c5a18: shr r9, cl
    r9 = t79;

    // 0x1812c5a1b: xor r9, r14
    r9 = t80;

    // 0x1812c5a1e: imul r9, rbx
    r9 = t81;

    // 0x1812c5a2c: mov r14, r15
    r14 = v4307;

    // 0x1812c5a2f: xor r14, rbx
    r14 = t82;

    // 0x1812c5a32: imul r14, rbx
    r14 = t83;

    // 0x1812c5a36: mov rcx, r14
    rcx = v4371;

    // 0x1812c5a39: shr rcx, 0x3c
    rcx = t84;

    // 0x1812c5a3d: mov r12, r14
    r12 = v4371;

    // 0x1812c5a40: shr r12, 0x20
    r12 = t85;

    // 0x1812c5a44: shr r12, cl
    r12 = t86;

    // 0x1812c5a47: xor r12, r14
    r12 = t87;

    // 0x1812c5a4a: imul r12, rbx
    r12 = t88;

    // 0x1812c5a4e: mov ecx, esi
    rcx = t89;

    // 0x1812c5a50: and cl, dil
    rcx = t90;

    // 0x1812c5a53: and cl, al
    rcx = t91;

    // 0x1812c5a55: movzx eax, cl
    rax = t92;

    // 0x1812c5a58: and eax, edx
    rax = t93;

    // 0x1812c5a61: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2853;

    // 0x1812c5a68: xor r12, r9
    r12 = t94;

    // 0x1812c5a78: sete dil
    rdi = t95;

    // 0x1812c5a8a: mov rdx, r15
    rdx = v4307;

    // 0x1812c5a91: mov rax, r15
    rax = v4307;

    // 0x1812c5a94: xor rax, rbx
    rax = t96;

    // 0x1812c5a97: imul rax, rbx
    rax = t97;

    // 0x1812c5a9b: mov rcx, rax
    rcx = v4509;

    // 0x1812c5a9e: shr rcx, 0x3c
    rcx = t98;

    // 0x1812c5aa2: mov r12, rax
    r12 = v4509;

    // 0x1812c5aa5: shr r12, 0x20
    r12 = t99;

    // 0x1812c5aa9: shr r12, cl
    r12 = t100;

    // 0x1812c5aac: xor r12, rax
    r12 = t101;

    // 0x1812c5aaf: imul r12, rbx
    r12 = t102;

    // 0x1812c5ab3: xor r12, r9
    r12 = t103;

    // 0x1812c5ab6: mov r15, r9
    r15 = v4356;

    // 0x1812c5acd: sete r9b
    r9 = t104;

    // 0x1812c5adf: xor rdx, rax
    rdx = t105;

    // 0x1812c5ae2: imul rdx, rax
    rdx = t106;

    // 0x1812c5ae6: mov rcx, rdx
    rcx = v4594;

    // 0x1812c5ae9: shr rcx, 0x3c
    rcx = t107;

    // 0x1812c5aed: mov r12, rdx
    r12 = v4594;

    // 0x1812c5af0: shr r12, 0x20
    r12 = t108;

    // 0x1812c5af4: shr r12, cl
    r12 = t109;

    // 0x1812c5af7: xor r12, rdx
    r12 = t110;

    // 0x1812c5afa: imul r12, rax
    r12 = t111;

    // 0x1812c5afe: xor r12, r15
    r12 = t112;

    // 0x1812c5b0e: mov rbx, r8
    rbx = v4103;

    // 0x1812c5b1c: sete r12b
    r12 = t113;

    // 0x1812c5b27: and r9b, dil
    r9 = t114;

    // 0x1812c5b2a: and r9b, r12b
    r9 = t115;

    // 0x1812c5b2d: movzx ecx, r9b
    rcx = t116;

    // 0x1812c5b31: and ecx, esi
    rcx = t117;

    // 0x1812c5b33: mov rdi, rcx
    rdi = v4700;

    // 0x1812c5b3c: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4433;

    // 0x1812c5b40: or rdx, rsi
    rdx = v4718;

    // 0x1812c5b4e: mov rcx, rax
    rcx = v4738;

    // 0x1812c5b51: mov r8, rax
    r8 = v4738;

    // 0x1812c5b5b: or rcx, rdi
    rcx = t118;

    // 0x1812c5b69: or rdx, rcx
    rdx = t119;

    // 0x1812c5b7d: imul rax, rdx
    rax = t120;

    // 0x1812c5b8b: add rcx, rax
    rcx = t121;

    // 0x1812c5b8e: mov rax, qword ptr [rbp - 0x38]
    rax = v3290;

    // 0x1812c5b92: or rax, qword ptr [rbp - 0x40]
    rax = t122;

    // 0x1812c5b96: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2673;

    // 0x1812c5b9a: imul rcx, qword ptr [rdx + 0x38]
    rcx = t123;

    // 0x1812c5ba9: or rax, qword ptr [rbp - 0x48]
    rax = t124;

    // 0x1812c5bb5: setne r15b
    r15 = t125;

    // 0x1812c5bb9: or r15, rax
    r15 = t126;

    // 0x1812c5bce: mov r9, qword ptr [rbp - 0x88]
    r9 = v3755;

    // 0x1812c5bd5: mov r12, r9
    r12 = v4911;

    // 0x1812c5bd8: or r12, rax
    r12 = v4913;

    // 0x1812c5be2: or r12, rsi
    r12 = t127;

    // 0x1812c5be5: or r15, r8
    r15 = t128;

    // 0x1812c5be8: or r15, r12
    r15 = t129;

    // 0x1812c5beb: mov rax, r15
    rax = v4947;

    // 0x1812c5bee: or rax, rdi
    rax = t130;

    // 0x1812c5bfb: imul rcx, rax
    rcx = t131;

    // 0x1812c5c09: add rax, rcx
    rax = t132;

    // 0x1812c5c1b: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x1812c5c22: mov rax, qword ptr [rdx + 0x50]
    rax = v2234;

    // 0x1812c5c2d: mov r10, qword ptr [rdx + 0x78]
    r10 = v2048;

    // 0x1812c5c31: mov r14, qword ptr [rdx + 0x80]
    r14 = v2049;

    // 0x1812c5c38: mov rax, qword ptr [rdx + 0xc8]
    rax = v2051;

    // 0x1812c5c46: mov rax, qword ptr [rdx + 0xf0]
    rax = v2247;

    // 0x1812c5c54: mov rax, qword ptr [rdx + 0x170]
    rax = v2411;

    // 0x1812c5ca0: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2966;

    // 0x1812c5cbc: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2868;

    // 0x1812c5cca: sub rcx, rbx
    rcx = t133;

    // 0x1812c5ccd: add rcx, rax
    rcx = t134;

    // 0x1812c5cda: add rdx, rcx
    rdx = t135;

    // 0x1812c5ce7: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2823;

    // 0x1812c5cee: mov rdi, rsi
    rdi = v5169;

    // 0x1812c5cf1: xor rdi, r8
    rdi = t136;

    // 0x1812c5cf4: imul rdi, r8
    rdi = t137;

    // 0x1812c5cf8: mov rcx, rdi
    rcx = v5180;

    // 0x1812c5cfb: shr rcx, 0x3c
    rcx = t138;

    // 0x1812c5cff: mov rax, rdi
    rax = v5180;

    // 0x1812c5d02: shr rax, 0x20
    rax = t139;

    // 0x1812c5d06: shr rax, cl
    rax = t140;

    // 0x1812c5d09: imul rdx, qword ptr [rbp - 0x80]
    rdx = v5159;

    // 0x1812c5d12: mov rdx, rsi
    rdx = v5169;

    // 0x1812c5d15: xor rax, rdi
    rax = t141;

    // 0x1812c5d18: imul rax, r8
    rax = t142;

    // 0x1812c5d1c: xor rax, qword ptr [rbp - 0x70]
    rax = t143;

    // 0x1812c5d20: mov rdi, rax
    rdi = v5237;

    // 0x1812c5d3b: mov rcx, r13
    rcx = v5266;

    // 0x1812c5d42: mov rsi, r13
    rsi = v5266;

    // 0x1812c5d65: add rax, rdi
    rax = t144;

    // 0x1812c5d68: mov cl, byte ptr [rbp - 1]
    rcx = t145;

    // 0x1812c5d6b: and cl, byte ptr [rbp - 0xb8]
    rcx = t146;

    // 0x1812c5d71: movzx ecx, cl
    rcx = t147;

    // 0x1812c5d74: and ecx, dword ptr [rbp - 0x28]
    rcx = t148;

    // 0x1812c5d7b: imul rax, rcx
    rax = t149;

    // 0x1812c5d89: sub rcx, rax
    rcx = t150;

    // 0x1812c5d8c: imul rcx, r9
    rcx = v5372;

    // 0x1812c5d90: add rcx, rax
    rcx = t151;

    // 0x1812c5d93: mov rax, rsi
    rax = v5306;

    // 0x1812c5d96: sub rax, rcx
    rax = t152;

    // 0x1812c5da3: add r9, rax
    r9 = t153;

    // 0x1812c5dab: add r9, rcx
    r9 = v5384;

    // 0x1812c5db8: mov rax, rdx
    rax = v5224;

    // 0x1812c5dbb: imul r8, rdx
    r8 = t154;

    // 0x1812c5dbf: imul r8, qword ptr [rbp - 0x18]
    r8 = t155;

    // 0x1812c5dc4: add r8, rdx
    r8 = t156;

    // 0x1812c5dd1: xor rax, rdx
    rax = t157;

    // 0x1812c5dd4: imul rax, rdx
    rax = t158;

    // 0x1812c5dd8: mov rcx, rax
    rcx = v5453;

    // 0x1812c5ddb: shr rcx, 0x3c
    rcx = t159;

    // 0x1812c5ddf: mov rsi, rax
    rsi = v5453;

    // 0x1812c5de2: shr rsi, 0x20
    rsi = t160;

    // 0x1812c5de6: shr rsi, cl
    rsi = t161;

    // 0x1812c5de9: xor rsi, rax
    rsi = t162;

    // 0x1812c5dec: imul rsi, rdx
    rsi = t163;

    // 0x1812c5df0: xor rsi, r11
    rsi = t164;

    // 0x1812c5e01: sub r11, r9
    r11 = t165;

    // 0x1812c5e04: imul r11, qword ptr [rbp - 0x40]
    r11 = v5513;

    // 0x1812c5e09: mov rax, rsi
    rax = v5493;

    // 0x1812c5e0c: sub rax, r9
    rax = t166;

    // 0x1812c5e0f: sub rax, r11
    rax = t167;

    // 0x1812c5e1c: add rdi, rax
    rdi = t168;

    // 0x1812c5e29: imul rax, qword ptr [rbp - 0xa8]
    rax = t169;

    // 0x1812c5e3b: add rsi, rax
    rsi = t170;

    // 0x1812c5e4b: imul rax, r10
    rax = t171;

    // 0x1812c5e4f: mov r13, qword ptr [rbp - 0x60]
    r13 = v4307;

    // 0x1812c5e53: add rax, r13
    rax = t172;

    // 0x1812c5e56: imul rsi, r13
    rsi = t173;

    // 0x1812c5e64: xor r13, rdx
    r13 = t174;

    // 0x1812c5e67: imul r13, rdx
    r13 = t175;

    // 0x1812c5e6b: mov rcx, r13
    rcx = v5605;

    // 0x1812c5e6e: shr rcx, 0x3c
    rcx = t176;

    // 0x1812c5e72: mov rbx, r13
    rbx = v5605;

    // 0x1812c5e75: shr rbx, 0x20
    rbx = t177;

    // 0x1812c5e79: shr rbx, cl
    rbx = t178;

    // 0x1812c5e7c: xor rbx, r13
    rbx = t179;

    // 0x1812c5e7f: imul rbx, rdx
    rbx = t180;

    // 0x1812c5e83: xor rbx, qword ptr [rbp - 0xe0]
    rbx = t181;

    // 0x1812c5e8a: imul rdi, qword ptr [rbp - 0x58]
    rdi = t182;

    // 0x1812c5e8f: lea rcx, [r11 + rdi]
    rcx = t183;

    // 0x1812c5e93: add rcx, r9
    rcx = t184;

    // 0x1812c5e96: mov rdx, rbx
    rdx = v5645;

    // 0x1812c5e99: sub rdx, r9
    rdx = t185;

    // 0x1812c5e9c: sub rdx, r11
    rdx = t186;

    // 0x1812c5e9f: sub rdx, rdi
    rdx = t187;

    // 0x1812c5eac: sub rdi, rcx
    rdi = t188;

    // 0x1812c5eaf: mov r13, qword ptr [rbp - 0xb0]
    r13 = v4738;

    // 0x1812c5eb6: imul rdi, r13
    rdi = v5694;

    // 0x1812c5eba: sub rdx, rdi
    rdx = t189;

    // 0x1812c5ec7: add r9, rdx
    r9 = t190;

    // 0x1812c5eca: add rcx, qword ptr [rbp - 0x30]
    rcx = t191;

    // 0x1812c5ece: add rcx, rdi
    rcx = t192;

    // 0x1812c5edb: add rdx, rcx
    rdx = t193;

    // 0x1812c5ede: mov r11, qword ptr [rbp - 0x18]
    r11 = v4707;

    // 0x1812c5ee2: imul r9, r11
    r9 = t194;

    // 0x1812c5ee6: add rdx, r9
    rdx = t195;

    // 0x1812c5eed: mov r9, qword ptr [rbp - 0x78]
    r9 = v2673;

    // 0x1812c5ef8: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4829;

    // 0x1812c5f11: imul rdx, r10
    rdx = t196;

    // 0x1812c5f15: or r12, qword ptr [rbp - 0xa0]
    r12 = t197;

    // 0x1812c5f1c: imul r12, r10
    r12 = t198;

    // 0x1812c5f20: mov rdi, r12
    rdi = v5829;

    // 0x1812c5f2d: imul rdi, r8
    rdi = t199;

    // 0x1812c5f31: add rdi, rdx
    rdi = t200;

    // 0x1812c5f34: imul r12, rcx
    r12 = t201;

    // 0x1812c5f38: imul r10, r8
    r10 = t202;

    // 0x1812c5f3c: add rax, r12
    rax = t203;

    // 0x1812c5f3f: add r10, r12
    r10 = t204;

    // 0x1812c5f42: imul rax, r13
    rax = v5857;

    // 0x1812c5f46: add rdi, rax
    rdi = t205;

    // 0x1812c5f49: sub r10, rax
    r10 = t206;

    // 0x1812c5f4c: imul r10, r11
    r10 = t207;

    // 0x1812c5f50: add r10, rdi
    r10 = t208;

    // 0x1812c5f65: imul rcx, r14
    rcx = t209;

    // 0x1812c5f69: mov r10, qword ptr [rbp - 0xf8]
    r10 = v4720;

    // 0x1812c5f70: imul r10, r14
    r10 = t210;

    // 0x1812c5f7e: mov rdi, r10
    rdi = v5926;

    // 0x1812c5f81: imul rdi, rdx
    rdi = t211;

    // 0x1812c5f85: add rdi, rcx
    rdi = t212;

    // 0x1812c5f9d: imul r8, r14
    r8 = t213;

    // 0x1812c5fa1: add r8, rcx
    r8 = t214;

    // 0x1812c5fa4: imul r10, rax
    r10 = t215;

    // 0x1812c5fb2: add rax, r8
    rax = t216;

    // 0x1812c5fb5: imul r14, rdx
    r14 = t217;

    // 0x1812c5fb9: add rax, r10
    rax = t218;

    // 0x1812c5fbc: add r14, r10
    r14 = t219;

    // 0x1812c5fbf: imul rax, r13
    rax = v5987;

    // 0x1812c5fc3: add rdi, rax
    rdi = t220;

    // 0x1812c5fc6: sub r14, rax
    r14 = t221;

    // 0x1812c5fc9: imul r14, r11
    r14 = t222;

    // 0x1812c5fcd: add r14, rdi
    r14 = t223;

    // 0x1812c5fde: mov r12, r9
    r12 = v5777;

    // 0x1812c5fef: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5024;

    // 0x1812c5ff6: imul rcx, rsi
    rcx = t224;

    // 0x1812c5ffa: imul r15, rsi
    r15 = t225;

    // 0x1812c6008: imul rdx, r15
    rdx = t226;

    // 0x1812c600c: add rdx, rcx
    rdx = t227;

    // 0x1812c6019: imul rcx, rsi
    rcx = t228;

    // 0x1812c601d: imul r15, rax
    r15 = t229;

    // 0x1812c6021: add r15, rcx
    r15 = t230;

    // 0x1812c6024: imul r15, r11
    r15 = t231;

    // 0x1812c6028: add r15, rdx
    r15 = t232;

    // 0x1812c6032: mov rax, qword ptr [rbp - 0xf0]
    rax = v5037;

    // 0x1812c6039: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5115;

    // 0x1812c6040: sub rax, rcx
    rax = v6128;

    // 0x1812c6043: imul rax, qword ptr [rbp - 0xa8]
    rax = t233;

    // 0x1812c604b: add rax, rcx
    rax = v6140;

    // 0x1812c6055: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4915;

    // 0x1812c605c: or rdi, qword ptr [rbp - 0xa0]
    rdi = t234;

    // 0x1812c6071: mov r8, qword ptr [rbp - 0x100]
    r8 = v5050;

    // 0x1812c608a: mov rax, rdi
    rax = v6182;

    // 0x1812c6091: add rax, rdx
    rax = v6178;

    // 0x1812c60a2: mov rdx, r8
    rdx = v6176;

    // 0x1812c60ad: add rcx, rdi
    rcx = v6202;

    // 0x1812c60b0: add rdx, rdi
    rdx = v6202;

    // 0x1812c60b8: add rax, rcx
    rax = v6234;

    // 0x1812c60bb: sub rdx, rcx
    rdx = v6226;

    // 0x1812c60c6: add rdx, rax
    rdx = v6238;

    // 0x1812c60c9: mov rcx, rdx
    rcx = v6258;

    // 0x1812c60cc: mov r13, qword ptr [rbp - 0x110]
    r13 = v5098;

    // 0x1812c60e5: mov r14, qword ptr [rbp - 0x118]
    r14 = v5076;

    // 0x1812c60ef: or r13, rax
    r13 = v6277;

    // 0x1812c60fc: mov rax, r13
    rax = v6296;

    // 0x1812c6102: mov r8, rax
    r8 = v6307;

    // 0x1812c610c: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5063;

    // 0x1812c6117: add rsi, rdx
    rsi = v6308;

    // 0x1812c612b: mov eax, dword ptr [rbp - 0x28]
    rax = t235;

    // 0x1812c612e: and al, byte ptr [rbp - 1]
    rax = t236;

    // 0x1812c6131: movzx eax, al
    rax = t237;

    // 0x1812c6134: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3308;

    // 0x1812c613b: and r15d, eax
    r15 = t238;

    // 0x1812c613e: mov r9, rcx
    r9 = v6325;

    // 0x1812c6141: mov r11, rcx
    r11 = v6325;

    // 0x1812c6148: imul r15, r13
    r15 = t239;

    // 0x1812c6156: imul rdi, r15
    rdi = t240;

    // 0x1812c6164: mov rax, r15
    rax = v6385;

    // 0x1812c6167: mul r10
    rax = t241;
    rdx = t242;

    // 0x1812c616a: mov rcx, rax
    rcx = v6399;

    // 0x1812c616d: add rdx, rdi
    rdx = t243;

    // 0x1812c6174: add r10, rdx
    r10 = v6406;

    // 0x1812c6177: add rcx, r8
    rcx = t244;

    // 0x1812c617a: adc r10, rsi
    r10 = t245;

    // 0x1812c6195: mov rax, r13
    rax = v6296;

    // 0x1812c619b: mov rdi, rax
    rdi = v6452;

    // 0x1812c61a2: add r8, rdx
    r8 = v6453;

    // 0x1812c61a8: add rdi, r14
    rdi = v6457;

    // 0x1812c61ab: adc r8, r11
    r8 = v6471;

    // 0x1812c61b8: imul r11, r15
    r11 = t246;

    // 0x1812c61c6: mov rax, r15
    rax = v6385;

    // 0x1812c61c9: mul r14
    rax = t247;
    rdx = t248;

    // 0x1812c61cc: mov rsi, rax
    rsi = v6505;

    // 0x1812c61cf: add rdx, r11
    rdx = t249;

    // 0x1812c61d6: add r9, rdx
    r9 = v6512;

    // 0x1812c61d9: add rsi, rdi
    rsi = t250;

    // 0x1812c61dc: adc r9, r8
    r9 = t251;

    // 0x1812c61df: mov al, byte ptr [rbp - 6]
    rax = t252;

    // 0x1812c61e2: and al, byte ptr [rbp - 5]
    rax = t253;

    // 0x1812c61e5: and al, byte ptr [rbp - 7]
    rax = t254;

    // 0x1812c61e8: movzx r15d, al
    r15 = t255;

    // 0x1812c61ef: and r15d, eax
    r15 = t256;

    // 0x1812c61f2: mov r14, qword ptr [rbp - 0x80]
    r14 = v2853;

    // 0x1812c621b: mov al, byte ptr [rbp - 2]
    rax = t257;

    // 0x1812c621e: and al, byte ptr [rbp - 3]
    rax = t258;

    // 0x1812c6221: and al, byte ptr [rbp - 4]
    rax = t259;

    // 0x1812c6224: movzx eax, al
    rax = t260;

    // 0x1812c6227: and eax, r14d
    rax = t261;

    // 0x1812c622a: or eax, edx
    rax = t261;

    // 0x1812c622c: or edi, r15d
    rdi = t262;

    // 0x1812c622f: or edi, eax
    rdi = t263;

    // 0x1812c6231: mov al, byte ptr [rbp - 8]
    rax = t264;

    // 0x1812c6234: or al, byte ptr [rbp - 9]
    rax = t264;

    // 0x1812c6237: or al, byte ptr [rbp - 0xa]
    rax = t264;

    // 0x1812c6240: or edi, eax
    rdi = t265;

    // 0x1812c6242: mov rax, rdi
    rax = v6702;

    // 0x1812c6245: mul rsi
    rax = t266;
    rdx = t267;

    // 0x1812c6248: imul r9, rdi
    r9 = t268;

    // 0x1812c624c: add rdx, r9
    rdx = t269;

    // 0x1812c624f: add rax, rcx
    rax = t270;

    // 0x1812c6252: adc rdx, r10
    rdx = t271;

    // 0x1812c6265: mov rax, qword ptr [rbp - 0x138]
    rax = v4979;

    // 0x1812c6274: mov r14, r12
    r14 = v6057;

    // 0x1812c6281: add rdx, qword ptr [rbp - 0x130]
    rdx = t272;

    // 0x1812c6292: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2868;

    // 0x1812c6299: mov rcx, rdi
    rcx = v6793;

    // 0x1812c629c: and rcx, rax
    rcx = t273;

    // 0x1812c629f: lea rsi, [rdi + 0x124]
    rsi = t274;

    // 0x1812c62a6: and rsi, rax
    rsi = t275;

    // 0x1812c62a9: imul rdx, qword ptr [rbp - 0x50]
    rdx = t276;

    // 0x1812c62ae: shr rdi, 0x28
    rdi = t277;

    // 0x1812c62b5: adc edi, 0
    rdi = t278;

    // 0x1812c62b8: shl rdi, 0x28
    rdi = t279;

    // 0x1812c62c6: add rax, rdi
    rax = t280;

    // 0x1812c62c9: mov r11, qword ptr [rbp - 0x30]
    r11 = v4994;

    // 0x1812c62cd: lea rcx, [r11 + rdx]
    rcx = t281;

    // 0x1812c62d1: sub rsi, rcx
    rsi = t282;

    // 0x1812c62d4: add rax, rsi
    rax = t283;

    // 0x1812c62d7: imul rax, qword ptr [rbp - 0x88]
    rax = v6870;

    // 0x1812c62df: add rdx, rax
    rdx = t284;

    // 0x1812c62e2: sub rbx, rdx
    rbx = t285;

    // 0x1812c62e5: neg rdx
    rdx = t286;

    // 0x1812c62e8: mov rsi, rdx
    rsi = v6898;

    // 0x1812c62eb: sub rsi, r11
    rsi = t287;

    // 0x1812c62f8: add rdi, rsi
    rdi = t288;

    // 0x1812c62fb: mov r8, qword ptr [rbp - 0x38]
    r8 = v4893;

    // 0x1812c6303: sub rdx, rdi
    rdx = v6898;

    // 0x1812c6310: add r9, rdx
    r9 = t289;

    // 0x1812c6313: mov r12, qword ptr [rbp - 0x40]
    r12 = v4858;

    // 0x1812c6317: imul r9, r12
    r9 = v6942;

    // 0x1812c631b: lea rdx, [rdi + r9]
    rdx = v6952;

    // 0x1812c631f: sub rsi, rdx
    rsi = t290;

    // 0x1812c632c: add r10, rsi
    r10 = t291;

    // 0x1812c632f: sub rbx, rdi
    rbx = v6890;

    // 0x1812c6332: sub rbx, r9
    rbx = t292;

    // 0x1812c6335: mov r9, qword ptr [rbp - 0x58]
    r9 = v4433;

    // 0x1812c6339: imul r10, r9
    r10 = t293;

    // 0x1812c633d: sub rbx, r10
    rbx = t294;

    // 0x1812c634a: add rsi, rbx
    rsi = t295;

    // 0x1812c634d: add rax, rcx
    rax = t296;

    // 0x1812c6350: add rax, rdx
    rax = t297;

    // 0x1812c6353: add rax, r10
    rax = t298;

    // 0x1812c6360: add rcx, rax
    rcx = t299;

    // 0x1812c6363: imul rsi, qword ptr [rbp - 0x18]
    rsi = t300;

    // 0x1812c6368: add rcx, rsi
    rcx = t301;

    // 0x1812c6397: imul edx, r15d
    rdx = t302;

    // 0x1812c639b: add edx, ecx
    rdx = t303;

    // 0x1812c63a5: mov rbx, qword ptr [rbp - 0x140]
    rbx = v5007;

    // 0x1812c63ce: add rsi, rcx
    rsi = v7155;

    // 0x1812c63de: imul rdx, r15
    rdx = t304;

    // 0x1812c63e2: add rdx, rsi
    rdx = t305;

    // 0x1812c63ec: shr rdx, 0x20
    rdx = t306;

    // 0x1812c6421: add rax, qword ptr [rbp - 0x68]
    rax = t307;

    // 0x1812c6425: mov edi, eax
    rdi = t308;

    // 0x1812c6427: sub edi, ecx
    rdi = t308;

    // 0x1812c642b: sub edi, esi
    rdi = t308;

    // 0x1812c642d: imul edi, r15d
    rdi = t309;

    // 0x1812c6431: add edi, ecx
    rdi = t309;

    // 0x1812c643f: shr rax, 0x10
    rax = t310;

    // 0x1812c6443: sub rax, rdx
    rax = t311;

    // 0x1812c6446: imul rax, r15
    rax = t312;

    // 0x1812c644a: add rax, rdx
    rax = t313;

    // 0x1812c6454: shr rax, 0x20
    rax = t314;

    // 0x1812c646a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5348;

    // 0x1812c646e: imul rax, rcx
    rax = t315;

    // 0x1812c647c: imul rdx, rcx
    rdx = t316;

    // 0x1812c648a: add rcx, rdx
    rcx = t317;

    // 0x1812c648d: imul rcx, qword ptr [rbp - 0x88]
    rcx = v7397;

    // 0x1812c6495: sub rdx, rcx
    rdx = t318;

    // 0x1812c64a2: add rsi, rdx
    rsi = t319;

    // 0x1812c64a9: sub rdx, rsi
    rdx = v7409;

    // 0x1812c64b6: add rdi, rdx
    rdi = t320;

    // 0x1812c64b9: imul rdi, r12
    rdi = v7441;

    // 0x1812c64bd: sub rdx, rdi
    rdx = t321;

    // 0x1812c64ca: add r8, rdx
    r8 = t322;

    // 0x1812c64cd: imul r8, r9
    r8 = t323;

    // 0x1812c64d1: sub rdx, r8
    rdx = t324;

    // 0x1812c64de: add r9, rdx
    r9 = t325;

    // 0x1812c64e1: imul r9, qword ptr [rbp - 0xb0]
    r9 = v7485;

    // 0x1812c64e9: sub rdx, r9
    rdx = t326;

    // 0x1812c64f6: add r10, rdx
    r10 = t327;

    // 0x1812c64f9: imul r10, qword ptr [rbp - 0x18]
    r10 = t328;

    // 0x1812c64fe: add rax, rbx
    rax = t329;

    // 0x1812c6501: add rax, rcx
    rax = t330;

    // 0x1812c6504: add rax, rsi
    rax = v7527;

    // 0x1812c6507: add rax, rdi
    rax = t331;

    // 0x1812c650a: add rax, r8
    rax = t332;

    // 0x1812c650d: add rax, r9
    rax = t333;

    // 0x1812c6510: add rax, r10
    rax = t334;

    // 0x1812c651d: add rcx, rax
    rcx = t335;

    // 0x1812c6520: add rcx, qword ptr [rbp - 0x60]
    rcx = t336;

    // 0x1812c6524: mov r12, r14
    r12 = v6779;

    // 0x1812c652e: pop rbp
    rbp = v2057;

    // 0x1803ecc96: mov rsp, r12
    rsp = v7593;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5436;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5801;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5897;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6027;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v5592;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6109;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6144;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v6266;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t337;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6766;

    // 0x180185a9d: mov rsi, rdx
    rsi = v7637;

    // 0x180185aa0: mov rbx, rcx
    rbx = v7635;

    // 0x180185aad: mov rdx, rcx
    rdx = v7635;

    // 0x180185ab0: imul rdx, rax
    rdx = t338;

    // 0x180185ab4: mov r15, rdx
    r15 = v7788;

    // 0x180185ab7: shr r15, 0x20
    r15 = t339;

    // 0x180185abb: mov rcx, rdx
    rcx = v7788;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t340;

    // 0x180185ac2: shr r15, cl
    r15 = t341;

    // 0x180185ac5: xor r15, rdx
    r15 = t342;

    // 0x180185ac8: imul r15, rax
    r15 = t343;

    // 0x180185acc: xor r15, rbx
    r15 = t344;

    // 0x180185ad9: imul rax, r15
    rax = t345;

    // 0x180185ae4: neg rax
    rax = t346;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t347;

    // 0x180185b00: neg rax
    rax = t348;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t349;

    // 0x180185b1c: neg rax
    rax = t350;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t351;

    // 0x180185b38: neg rax
    rax = t352;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t353;

    // 0x180185b57: xor r8, rbx
    r8 = t354;

    // 0x180185b5a: xor r8, rax
    r8 = t355;

    // 0x180185b67: imul rax, r15
    rax = t356;

    // 0x180185b72: sub r9, rax
    r9 = t357;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t358;
    *(uint8_t*)0x7fff001fee4e = t359;
    *(uint8_t*)0x7fff001fee4d = t360;
    *(uint8_t*)0x7fff001fee4c = t361;
    *(uint8_t*)0x7fff001fee4b = t362;
    *(uint8_t*)0x7fff001fee4a = t363;
    *(uint8_t*)0x7fff001fee49 = t364;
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
    *(uint8_t*)0x7fff001fee7f = t365;
    *(uint8_t*)0x7fff001fee7e = t366;
    *(uint8_t*)0x7fff001fee7d = t367;
    *(uint8_t*)0x7fff001fee7c = t368;
    *(uint8_t*)0x7fff001fee7b = t369;
    *(uint8_t*)0x7fff001fee7a = t370;
    *(uint8_t*)0x7fff001fee79 = t371;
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
    *(uint8_t*)0x7fff001fee27 = t372;
    *(uint8_t*)0x7fff001fee26 = t373;
    *(uint8_t*)0x7fff001fee25 = t374;
    *(uint8_t*)0x7fff001fee24 = t375;
    *(uint8_t*)0x7fff001fee23 = t376;
    *(uint8_t*)0x7fff001fee22 = t377;
    *(uint8_t*)0x7fff001fee21 = t378;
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
    *(uint8_t*)0x7fff001feebf = t379;
    *(uint8_t*)0x7fff001feebe = t380;
    *(uint8_t*)0x7fff001feebd = t381;
    *(uint8_t*)0x7fff001feebc = t382;
    *(uint8_t*)0x7fff001feebb = t383;
    *(uint8_t*)0x7fff001feeba = t384;
    *(uint8_t*)0x7fff001feeb9 = t385;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t386;
    *(uint8_t*)0x7fff001feec6 = t387;
    *(uint8_t*)0x7fff001feec5 = t388;
    *(uint8_t*)0x7fff001feec4 = t389;
    *(uint8_t*)0x7fff001feec3 = t390;
    *(uint8_t*)0x7fff001feec2 = t391;
    *(uint8_t*)0x7fff001feec1 = t392;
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
    *(uint8_t*)0x7fff001feee7 = t393;
    *(uint8_t*)0x7fff001feee6 = t394;
    *(uint8_t*)0x7fff001feee5 = t395;
    *(uint8_t*)0x7fff001feee4 = t396;
    *(uint8_t*)0x7fff001feee3 = t397;
    *(uint8_t*)0x7fff001feee2 = t398;
    *(uint8_t*)0x7fff001feee1 = t399;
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
    *(uint8_t*)0x7fff001feeff = t400;
    *(uint8_t*)0x7fff001feefe = t401;
    *(uint8_t*)0x7fff001feefd = t402;
    *(uint8_t*)0x7fff001feefc = t403;
    *(uint8_t*)0x7fff001feefb = t404;
    *(uint8_t*)0x7fff001feefa = t405;
    *(uint8_t*)0x7fff001feef9 = t406;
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
    *(uint8_t*)0x7fff001fef0f = t407;
    *(uint8_t*)0x7fff001fef0e = t408;
    *(uint8_t*)0x7fff001fef0d = t409;
    *(uint8_t*)0x7fff001fef0c = t410;
    *(uint8_t*)0x7fff001fef0b = t411;
    *(uint8_t*)0x7fff001fef0a = t412;
    *(uint8_t*)0x7fff001fef09 = t413;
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
    *(uint8_t*)0x7fff001fef37 = t414;
    *(uint8_t*)0x7fff001fef36 = t415;
    *(uint8_t*)0x7fff001fef35 = t416;
    *(uint8_t*)0x7fff001fef34 = t417;
    *(uint8_t*)0x7fff001fef33 = t418;
    *(uint8_t*)0x7fff001fef32 = t419;
    *(uint8_t*)0x7fff001fef31 = t420;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t421;
    *(uint8_t*)0x7fff001fef66 = t422;
    *(uint8_t*)0x7fff001fef65 = t423;
    *(uint8_t*)0x7fff001fef64 = t424;
    *(uint8_t*)0x7fff001fef63 = t425;
    *(uint8_t*)0x7fff001fef62 = t426;
    *(uint8_t*)0x7fff001fef61 = t427;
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
    *(uint8_t*)0x7fff001fef7f = t428;
    *(uint8_t*)0x7fff001fef7e = t429;
    *(uint8_t*)0x7fff001fef7d = t430;
    *(uint8_t*)0x7fff001fef7c = t431;
    *(uint8_t*)0x7fff001fef7b = t432;
    *(uint8_t*)0x7fff001fef7a = t433;
    *(uint8_t*)0x7fff001fef79 = t434;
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
    *(uint8_t*)0x7fff001fefbf = t435;
    *(uint8_t*)0x7fff001fefbe = t436;
    *(uint8_t*)0x7fff001fefbd = t437;
    *(uint8_t*)0x7fff001fefbc = t438;
    *(uint8_t*)0x7fff001fefbb = t439;
    *(uint8_t*)0x7fff001fefba = t440;
    *(uint8_t*)0x7fff001fefb9 = t441;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180395db5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180022962: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180022966: mov word ptr [r12 + 0x198], 0xfcf9
    *(uint16_t*)0x7fff001fefd8 = 0xfcf9;

    // 0x18002297b: mov qword ptr [r12 + 0x19a], rdx
    *(uint64_t*)0x7fff001fefda = v2734;

    // 0x18002298d: mov qword ptr [r12 + 0x1a2], rdx
    *(uint64_t*)0x7fff001fefe2 = v2747;

    // 0x1800229a2: mov qword ptr [r12 + 0x1aa], rdx
    *(uint64_t*)0x7fff001fefea = v2762;

    // 0x1812c5505: push rbp
    *(uint8_t*)0x7fff001fee37 = t435;
    *(uint8_t*)0x7fff001fee36 = t436;
    *(uint8_t*)0x7fff001fee35 = t437;
    *(uint8_t*)0x7fff001fee34 = t438;
    *(uint8_t*)0x7fff001fee33 = t439;
    *(uint8_t*)0x7fff001fee32 = t440;
    *(uint8_t*)0x7fff001fee31 = t441;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1812c5536: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x8929cc232d9123c;

    // 0x1812c553f: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2853;

    // 0x1812c554b: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t442;
    *(uint8_t*)0x7fff001fed76 = t443;
    *(uint8_t*)0x7fff001fed75 = t444;
    *(uint8_t*)0x7fff001fed74 = t445;
    *(uint8_t*)0x7fff001fed73 = t446;
    *(uint8_t*)0x7fff001fed72 = t447;
    *(uint8_t*)0x7fff001fed71 = t448;
    *(uint64_t*)0x7fff001fed70 = v2868;

    // 0x1812c555e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x3b1282bae2f308c0;

    // 0x1812c5564: mov dword ptr [rbp - 0x1c], ebx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint32_t*)0x7fff001fee14 = 0x1;

    // 0x1812c5571: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x3b1282bae2f308bf;

    // 0x1812c55a4: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t449;
    *(uint8_t*)0x7fff001fede6 = t450;
    *(uint8_t*)0x7fff001fede5 = t451;
    *(uint8_t*)0x7fff001fede4 = t452;
    *(uint8_t*)0x7fff001fede3 = t453;
    *(uint8_t*)0x7fff001fede2 = t454;
    *(uint8_t*)0x7fff001fede1 = t455;
    *(uint64_t*)0x7fff001fede0 = v2966;

    // 0x1812c5658: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t456;
    *(uint8_t*)0x7fff001fedc6 = t457;
    *(uint8_t*)0x7fff001fedc5 = t458;
    *(uint8_t*)0x7fff001fedc4 = t459;
    *(uint8_t*)0x7fff001fedc3 = t460;
    *(uint8_t*)0x7fff001fedc2 = t461;
    *(uint8_t*)0x7fff001fedc1 = t462;
    *(uint64_t*)0x7fff001fedc0 = v3072;

    // 0x1812c5674: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t463;
    *(uint8_t*)0x7fff001fedee = t464;
    *(uint8_t*)0x7fff001feded = t465;
    *(uint8_t*)0x7fff001fedec = t466;
    *(uint8_t*)0x7fff001fedeb = t467;
    *(uint8_t*)0x7fff001fedea = t468;
    *(uint8_t*)0x7fff001fede9 = t469;
    *(uint64_t*)0x7fff001fede8 = v3230;

    // 0x1812c567b: mov dword ptr [rbp - 0x28], ecx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee08 = t470;
    *(uint32_t*)0x7fff001fee08 = t471;

    // 0x1812c568b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t472;
    *(uint8_t*)0x7fff001fedf6 = t473;
    *(uint8_t*)0x7fff001fedf5 = t474;
    *(uint8_t*)0x7fff001fedf4 = t475;
    *(uint8_t*)0x7fff001fedf3 = t476;
    *(uint8_t*)0x7fff001fedf2 = t477;
    *(uint8_t*)0x7fff001fedf1 = t478;
    *(uint64_t*)0x7fff001fedf0 = v3259;

    // 0x1812c568f: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t479;
    *(uint8_t*)0x7fff001fee2f = t479;

    // 0x1812c56a2: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t480;
    *(uint8_t*)0x7fff001fedfe = t481;
    *(uint8_t*)0x7fff001fedfd = t482;
    *(uint8_t*)0x7fff001fedfc = t483;
    *(uint8_t*)0x7fff001fedfb = t484;
    *(uint8_t*)0x7fff001fedfa = t485;
    *(uint8_t*)0x7fff001fedf9 = t486;
    *(uint64_t*)0x7fff001fedf8 = v3290;

    // 0x1812c56a9: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3308;

    // 0x1812c56bc: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x9e39fda9da233e54;

    // 0x1812c5734: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5d81df82649ab9b7;

    // 0x1812c573a: mov byte ptr [rbp - 9], al
    *(uint8_t*)0x7fff001fee27 = 0x1;

    // 0x1812c5776: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x32263af5f686a8e;

    // 0x1812c577c: mov byte ptr [rbp - 0xa], bl
    *(uint8_t*)0x7fff001fee26 = 0x1;

    // 0x1812c57ba: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf36ad6f340d7ceae;

    // 0x1812c5803: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1812c5824: mov dword ptr [rbp - 0x20], edx
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint8_t*)0x7fff001fee10 = 0x1;
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x1812c5829: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3755;

    // 0x1812c583f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc9d855d83b90396e;

    // 0x1812c5845: mov dword ptr [rbp - 0x24], eax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x1812c5874: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3724;

    // 0x1812c5887: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xacc1faf4760f4f8f;

    // 0x1812c588d: mov dword ptr [rbp - 0x8c], ebx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x1812c58d7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6577f86a9af446a1;

    // 0x1812c58dd: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1812c5943: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x1812c5953: cmp r14, rcx
    *(bytes<0>*)<sym> = t487;

    // 0x1812c595a: mov byte ptr [rbp - 7], dil
    *(uint8_t*)0x7fff001fee29 = t488;
    *(uint8_t*)0x7fff001fee29 = t488;

    // 0x1812c596b: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t489;
    *(uint8_t*)0x7fff001fed6e = t490;
    *(uint8_t*)0x7fff001fed6d = t491;
    *(uint8_t*)0x7fff001fed6c = t492;
    *(uint8_t*)0x7fff001fed6b = t493;
    *(uint8_t*)0x7fff001fed6a = t494;
    *(uint8_t*)0x7fff001fed69 = t495;
    *(uint64_t*)0x7fff001fed68 = v2823;

    // 0x1812c599e: cmp r12, rcx
    *(bytes<0>*)<sym> = t496;

    // 0x1812c59a5: mov byte ptr [rbp - 6], sil
    *(uint8_t*)0x7fff001fee2a = t497;
    *(uint8_t*)0x7fff001fee2a = t497;

    // 0x1812c59e2: cmp r12, rcx
    *(bytes<0>*)<sym> = t498;

    // 0x1812c59e8: mov byte ptr [rbp - 5], al
    *(uint8_t*)0x7fff001fee2b = t499;
    *(uint8_t*)0x7fff001fee2b = t499;

    // 0x1812c5a4e: mov ecx, esi
    *(bytes<0>*)<sym> = t500;

    // 0x1812c5a55: movzx eax, cl
    *(bytes<0>*)<sym> = t501;
    *(bytes<0>*)<sym> = t502;

    // 0x1812c5a58: and eax, edx
    *(bytes<0>*)<sym> = t503;

    // 0x1812c5a5a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t504;
    *(uint8_t*)0x7fff001fedde = t505;
    *(uint8_t*)0x7fff001feddd = t506;
    *(uint8_t*)0x7fff001feddc = t507;
    *(uint8_t*)0x7fff001feddb = t508;
    *(uint8_t*)0x7fff001fedda = t509;
    *(uint8_t*)0x7fff001fedd9 = t510;
    *(uint64_t*)0x7fff001fedd8 = v4433;

    // 0x1812c5a75: cmp r12, rcx
    *(bytes<0>*)<sym> = t511;

    // 0x1812c5a7c: mov byte ptr [rbp - 4], dil
    *(uint8_t*)0x7fff001fee2c = t512;
    *(uint8_t*)0x7fff001fee2c = t512;

    // 0x1812c5a8d: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t513;
    *(uint8_t*)0x7fff001fedd6 = t514;
    *(uint8_t*)0x7fff001fedd5 = t515;
    *(uint8_t*)0x7fff001fedd4 = t516;
    *(uint8_t*)0x7fff001fedd3 = t517;
    *(uint8_t*)0x7fff001fedd2 = t518;
    *(uint8_t*)0x7fff001fedd1 = t519;
    *(uint64_t*)0x7fff001fedd0 = v4307;

    // 0x1812c5ab9: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t520;
    *(uint8_t*)0x7fff001fed56 = t521;
    *(uint8_t*)0x7fff001fed55 = t522;
    *(uint8_t*)0x7fff001fed54 = t523;
    *(uint8_t*)0x7fff001fed53 = t524;
    *(uint8_t*)0x7fff001fed52 = t525;
    *(uint8_t*)0x7fff001fed51 = t526;
    *(uint64_t*)0x7fff001fed50 = v4356;

    // 0x1812c5aca: cmp r12, rax
    *(bytes<0>*)<sym> = t527;

    // 0x1812c5ad1: mov byte ptr [rbp - 3], r9b
    *(uint8_t*)0x7fff001fee2d = t528;
    *(uint8_t*)0x7fff001fee2d = t528;

    // 0x1812c5b0b: cmp r12, rax
    *(bytes<0>*)<sym> = t529;

    // 0x1812c5b11: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0xff;
    *(uint8_t*)0x7fff001fed9e = 0x9b;
    *(uint8_t*)0x7fff001fed9d = 0x6;
    *(uint8_t*)0x7fff001fed9c = 0x6a;
    *(uint8_t*)0x7fff001fed9b = 0x80;
    *(uint8_t*)0x7fff001fed9a = 0xe9;
    *(uint8_t*)0x7fff001fed99 = 0x83;
    *(uint64_t*)0x7fff001fed98 = v4103;

    // 0x1812c5b20: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = t530;
    *(uint8_t*)0x7fff001fee2e = t530;

    // 0x1812c5b2d: movzx ecx, r9b
    *(bytes<0>*)<sym> = t531;
    *(bytes<0>*)<sym> = t532;

    // 0x1812c5b31: and ecx, esi
    *(bytes<0>*)<sym> = t533;

    // 0x1812c5b43: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t534;
    *(uint8_t*)0x7fff001fed3e = t535;
    *(uint8_t*)0x7fff001fed3d = t536;
    *(uint8_t*)0x7fff001fed3c = t537;
    *(uint8_t*)0x7fff001fed3b = t508;
    *(uint8_t*)0x7fff001fed3a = t509;
    *(uint8_t*)0x7fff001fed39 = t510;
    *(uint64_t*)0x7fff001fed38 = v4720;

    // 0x1812c5b54: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4738;

    // 0x1812c5b5e: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t538;
    *(uint8_t*)0x7fff001fee1e = t539;
    *(uint8_t*)0x7fff001fee1d = t540;
    *(uint8_t*)0x7fff001fee1c = t541;
    *(uint8_t*)0x7fff001fee1b = t542;
    *(uint8_t*)0x7fff001fee1a = t543;
    *(uint8_t*)0x7fff001fee19 = t544;
    *(uint64_t*)0x7fff001fee18 = v4707;

    // 0x1812c5b62: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t545;
    *(uint8_t*)0x7fff001fed0e = t546;
    *(uint8_t*)0x7fff001fed0d = t547;
    *(uint8_t*)0x7fff001fed0c = t548;
    *(uint8_t*)0x7fff001fed0b = t549;
    *(uint8_t*)0x7fff001fed0a = t550;
    *(uint8_t*)0x7fff001fed09 = t551;
    *(uint64_t*)0x7fff001fed08 = v4755;

    // 0x1812c5b6c: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t552;
    *(uint8_t*)0x7fff001fed8e = t553;
    *(uint8_t*)0x7fff001fed8d = t554;
    *(uint8_t*)0x7fff001fed8c = t555;
    *(uint8_t*)0x7fff001fed8b = t556;
    *(uint8_t*)0x7fff001fed8a = t557;
    *(uint8_t*)0x7fff001fed89 = t558;
    *(uint64_t*)0x7fff001fed88 = v4784;

    // 0x1812c5b9f: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t559;
    *(uint8_t*)0x7fff001fed66 = t560;
    *(uint8_t*)0x7fff001fed65 = t561;
    *(uint8_t*)0x7fff001fed64 = t562;
    *(uint8_t*)0x7fff001fed63 = t563;
    *(uint8_t*)0x7fff001fed62 = t564;
    *(uint8_t*)0x7fff001fed61 = t565;
    *(uint64_t*)0x7fff001fed60 = v4829;

    // 0x1812c5bb1: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4858;

    // 0x1812c5bbc: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t566;
    *(uint8_t*)0x7fff001fed96 = t567;
    *(uint8_t*)0x7fff001fed95 = t568;
    *(uint8_t*)0x7fff001fed94 = t569;
    *(uint8_t*)0x7fff001fed93 = t570;
    *(uint8_t*)0x7fff001fed92 = t571;
    *(uint8_t*)0x7fff001fed91 = t572;
    *(uint64_t*)0x7fff001fed90 = v4873;

    // 0x1812c5bca: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4893;

    // 0x1812c5bdb: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4915;

    // 0x1812c5c14: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4979;

    // 0x1812c5c1e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xf0;
    *(uint8_t*)0x7fff001fee06 = 0xae;
    *(uint8_t*)0x7fff001fee05 = 0x71;
    *(uint8_t*)0x7fff001fee04 = 0xf2;
    *(uint8_t*)0x7fff001fee03 = 0x5e;
    *(uint8_t*)0x7fff001fee02 = 0xd5;
    *(uint8_t*)0x7fff001fee01 = 0xe3;
    *(uint64_t*)0x7fff001fee00 = v4994;

    // 0x1812c5c26: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x7f;
    *(uint8_t*)0x7fff001fecf2 = 0xff;
    *(uint8_t*)0x7fff001fecf1 = 0xb6;
    *(uint64_t*)0x7fff001fecf0 = v5007;

    // 0x1812c5c3f: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t573;
    *(uint8_t*)0x7fff001fed5e = t574;
    *(uint8_t*)0x7fff001fed5d = t575;
    *(uint8_t*)0x7fff001fed5c = t576;
    *(uint8_t*)0x7fff001fed5b = t577;
    *(uint8_t*)0x7fff001fed5a = t578;
    *(uint8_t*)0x7fff001fed59 = t579;
    *(uint64_t*)0x7fff001fed58 = v5024;

    // 0x1812c5c4d: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t580;
    *(uint8_t*)0x7fff001fed46 = t581;
    *(uint8_t*)0x7fff001fed45 = t582;
    *(uint8_t*)0x7fff001fed44 = t583;
    *(uint8_t*)0x7fff001fed43 = t584;
    *(uint8_t*)0x7fff001fed42 = t585;
    *(uint8_t*)0x7fff001fed41 = t586;
    *(uint64_t*)0x7fff001fed40 = v5037;

    // 0x1812c5c5b: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5050;

    // 0x1812c5c69: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5063;

    // 0x1812c5c77: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5076;

    // 0x1812c5c85: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0xfc;
    *(uint32_t*)0x7fff001fede8 = 0xfcf9;

    // 0x1812c5c8f: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x1b;
    *(uint64_t*)0x7fff001fed20 = v5098;

    // 0x1812c5ca8: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5115;

    // 0x1812c5d0e: mov qword ptr [rdx + rbx], rsi
    *(uint8_t*)0x5f = t587;
    *(uint8_t*)0x5e = t588;
    *(uint8_t*)0x5d = t589;
    *(uint8_t*)0x5c = t590;
    *(uint8_t*)0x5b = t591;
    *(uint8_t*)0x5a = t592;
    *(uint8_t*)0x59 = t593;
    *(uint64_t*)0x58 = v5169;

    // 0x1812c5d23: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t594;
    *(uint8_t*)0x7fff001fed06 = t595;
    *(uint8_t*)0x7fff001fed05 = t596;
    *(uint8_t*)0x7fff001fed04 = t597;
    *(uint8_t*)0x7fff001fed03 = t598;
    *(uint8_t*)0x7fff001fed02 = t599;
    *(uint8_t*)0x7fff001fed01 = t600;
    *(uint64_t*)0x7fff001fed00 = v5237;

    // 0x1812c5d57: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x19;
    *(uint8_t*)0x7fff001fedc6 = 0xf8;
    *(uint8_t*)0x7fff001fedc5 = 0x79;
    *(uint8_t*)0x7fff001fedc4 = 0x88;
    *(uint8_t*)0x7fff001fedc3 = 0xa9;
    *(uint8_t*)0x7fff001fedc2 = 0x4c;
    *(uint8_t*)0x7fff001fedc1 = 0x47;
    *(uint64_t*)0x7fff001fedc0 = v5306;

    // 0x1812c5d71: movzx ecx, cl
    *(bytes<0>*)<sym> = t601;
    *(bytes<0>*)<sym> = t602;

    // 0x1812c5d74: and ecx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t603;

    // 0x1812c5d77: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t604;
    *(uint8_t*)0x7fff001fede6 = t605;
    *(uint8_t*)0x7fff001fede5 = t606;
    *(uint8_t*)0x7fff001fede4 = t607;
    *(uint8_t*)0x7fff001fede3 = t608;
    *(uint8_t*)0x7fff001fede2 = t609;
    *(uint8_t*)0x7fff001fede1 = t610;
    *(uint64_t*)0x7fff001fede0 = v5348;

    // 0x1812c5df3: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t611;
    *(uint8_t*)0x7fff001fedce = t612;
    *(uint8_t*)0x7fff001fedcd = t613;
    *(uint8_t*)0x7fff001fedcc = t614;
    *(uint8_t*)0x7fff001fedcb = t615;
    *(uint8_t*)0x7fff001fedca = t616;
    *(uint8_t*)0x7fff001fedc9 = t617;
    *(uint64_t*)0x7fff001fedc8 = v5493;

    // 0x1812c5ee9: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t618;
    *(uint8_t*)0x7fff001fedd6 = t619;
    *(uint8_t*)0x7fff001fedd5 = t620;
    *(uint8_t*)0x7fff001fedd4 = t621;
    *(uint8_t*)0x7fff001fedd3 = t622;
    *(uint8_t*)0x7fff001fedd2 = t623;
    *(uint8_t*)0x7fff001fedd1 = t624;
    *(uint64_t*)0x7fff001fedd0 = v5758;

    // 0x1812c5ef1: mov qword ptr [r9], rdx
    *(uint8_t*)0x7fff001fee47 = t618;
    *(uint8_t*)0x7fff001fee46 = t619;
    *(uint8_t*)0x7fff001fee45 = t620;
    *(uint8_t*)0x7fff001fee44 = t621;
    *(uint8_t*)0x7fff001fee43 = t622;
    *(uint8_t*)0x7fff001fee42 = t623;
    *(uint8_t*)0x7fff001fee41 = t624;
    *(uint64_t*)0x7fff001fee40 = v5758;

    // 0x1812c5ef4: mov qword ptr [r9 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t625;
    *(uint8_t*)0x7fff001fee4e = t626;
    *(uint8_t*)0x7fff001fee4d = t627;
    *(uint8_t*)0x7fff001fee4c = t628;
    *(uint8_t*)0x7fff001fee4b = t629;
    *(uint8_t*)0x7fff001fee4a = t630;
    *(uint8_t*)0x7fff001fee49 = t631;
    *(uint64_t*)0x7fff001fee48 = v5436;

    // 0x1812c5eff: mov qword ptr [r9 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t632;
    *(uint8_t*)0x7fff001fee7e = t633;
    *(uint8_t*)0x7fff001fee7d = t634;
    *(uint8_t*)0x7fff001fee7c = t635;
    *(uint8_t*)0x7fff001fee7b = t636;
    *(uint8_t*)0x7fff001fee7a = t637;
    *(uint8_t*)0x7fff001fee79 = t638;
    *(uint64_t*)0x7fff001fee78 = v5801;

    // 0x1812c5f53: mov qword ptr [r9 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t639;
    *(uint8_t*)0x7fff001feebe = t640;
    *(uint8_t*)0x7fff001feebd = t641;
    *(uint8_t*)0x7fff001feebc = t642;
    *(uint8_t*)0x7fff001feebb = t643;
    *(uint8_t*)0x7fff001feeba = t644;
    *(uint8_t*)0x7fff001feeb9 = t645;
    *(uint64_t*)0x7fff001feeb8 = v5897;

    // 0x1812c5fd0: mov qword ptr [r9 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t646;
    *(uint8_t*)0x7fff001feec6 = t647;
    *(uint8_t*)0x7fff001feec5 = t648;
    *(uint8_t*)0x7fff001feec4 = t649;
    *(uint8_t*)0x7fff001feec3 = t650;
    *(uint8_t*)0x7fff001feec2 = t651;
    *(uint8_t*)0x7fff001feec1 = t652;
    *(uint64_t*)0x7fff001feec0 = v6027;

    // 0x1812c5fd7: mov qword ptr [r9 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t653;
    *(uint8_t*)0x7fff001feefe = t654;
    *(uint8_t*)0x7fff001feefd = t655;
    *(uint8_t*)0x7fff001feefc = t656;
    *(uint8_t*)0x7fff001feefb = t657;
    *(uint8_t*)0x7fff001feefa = t658;
    *(uint8_t*)0x7fff001feef9 = t659;
    *(uint64_t*)0x7fff001feef8 = v5592;

    // 0x1812c602b: mov qword ptr [r9 + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = t660;
    *(uint8_t*)0x7fff001fef0e = t661;
    *(uint8_t*)0x7fff001fef0d = t662;
    *(uint8_t*)0x7fff001fef0c = t663;
    *(uint8_t*)0x7fff001fef0b = t664;
    *(uint8_t*)0x7fff001fef0a = t665;
    *(uint8_t*)0x7fff001fef09 = t666;
    *(uint64_t*)0x7fff001fef08 = v6109;

    // 0x1812c604e: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t667;
    *(uint8_t*)0x7fff001fef36 = t668;
    *(uint8_t*)0x7fff001fef35 = t669;
    *(uint8_t*)0x7fff001fef34 = t670;
    *(uint8_t*)0x7fff001fef33 = t671;
    *(uint8_t*)0x7fff001fef32 = t672;
    *(uint8_t*)0x7fff001fef31 = t673;
    *(uint64_t*)0x7fff001fef30 = v6144;

    // 0x1812c6105: mov qword ptr [r9 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6266;

    // 0x1812c612b: mov eax, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t471;

    // 0x1812c6131: movzx eax, al
    *(bytes<0>*)<sym> = t674;
    *(bytes<0>*)<sym> = t675;

    // 0x1812c613b: and r15d, eax
    *(bytes<0>*)<sym> = t676;

    // 0x1812c61e8: movzx r15d, al
    *(bytes<0>*)<sym> = t677;
    *(bytes<0>*)<sym> = t678;

    // 0x1812c61ef: and r15d, eax
    *(bytes<0>*)<sym> = t679;

    // 0x1812c6224: movzx eax, al
    *(bytes<0>*)<sym> = t680;
    *(bytes<0>*)<sym> = t681;

    // 0x1812c6227: and eax, r14d
    *(bytes<0>*)<sym> = t682;

    // 0x1812c622c: or edi, r15d
    *(bytes<0>*)<sym> = t683;

    // 0x1812c622f: or edi, eax
    *(bytes<0>*)<sym> = t684;

    // 0x1812c6240: or edi, eax
    *(bytes<0>*)<sym> = t685;

    // 0x1812c6255: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t686;
    *(uint8_t*)0x7fff001fefce = t687;
    *(uint8_t*)0x7fff001fefcd = t688;
    *(uint8_t*)0x7fff001fefcc = t689;
    *(uint8_t*)0x7fff001fefcb = t690;
    *(uint8_t*)0x7fff001fefca = t691;
    *(uint8_t*)0x7fff001fefc9 = t692;
    *(uint64_t*)0x7fff001fefc8 = v6736;

    // 0x1812c625d: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t693;
    *(uint8_t*)0x7fff001fefc6 = t694;
    *(uint8_t*)0x7fff001fefc5 = t695;
    *(uint8_t*)0x7fff001fefc4 = t696;
    *(uint8_t*)0x7fff001fefc3 = t697;
    *(uint8_t*)0x7fff001fefc2 = t698;
    *(uint8_t*)0x7fff001fefc1 = t699;
    *(uint64_t*)0x7fff001fefc0 = v6728;

    // 0x1812c626c: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v6766;

    // 0x1812c62b2: cmp rsi, rcx
    *(bytes<0>*)<sym> = t700;

    // 0x1812c62b5: adc edi, 0
    *(bytes<0>*)<sym> = t701;

    // 0x1812c636b: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t702;
    *(uint8_t*)0x7fff001fefde = t703;
    *(uint8_t*)0x7fff001fefdd = t704;
    *(uint8_t*)0x7fff001fefdc = t705;
    *(uint8_t*)0x7fff001fefdb = t706;
    *(uint8_t*)0x7fff001fefd9 = t707;
    *(uint64_t*)0x7fff001fefd8 = v7054;

    // 0x1812c6397: imul edx, r15d
    *(bytes<0>*)<sym> = t708;

    // 0x1812c639b: add edx, ecx
    *(bytes<0>*)<sym> = t709;

    // 0x1812c639d: mov word ptr [r14 + 0x1a0], dx
    *(uint8_t*)0x7fff001fefe1 = t710;
    *(uint16_t*)0x7fff001fefe0 = t711;

    // 0x1812c63e5: mov dword ptr [r14 + 0x1a2], edx
    *(uint8_t*)0x7fff001fefe5 = t712;
    *(uint8_t*)0x7fff001fefe4 = t713;
    *(uint8_t*)0x7fff001fefe3 = t714;
    *(uint32_t*)0x7fff001fefe2 = t715;

    // 0x1812c63f0: mov word ptr [r14 + 0x1a6], dx
    *(uint8_t*)0x7fff001fefe7 = t716;
    *(uint8_t*)0x7fff001fefe6 = t717;
    *(uint16_t*)0x7fff001fefe6 = t718;

    // 0x1812c6425: mov edi, eax
    *(bytes<0>*)<sym> = t719;

    // 0x1812c642d: imul edi, r15d
    *(bytes<0>*)<sym> = t720;

    // 0x1812c6433: mov word ptr [r14 + 0x1a8], di
    *(uint8_t*)0x7fff001fefe9 = t721;
    *(uint16_t*)0x7fff001fefe8 = t722;

    // 0x1812c644d: mov dword ptr [r14 + 0x1aa], eax
    *(uint8_t*)0x7fff001fefed = t723;
    *(uint8_t*)0x7fff001fefec = t724;
    *(uint8_t*)0x7fff001fefeb = t725;
    *(uint32_t*)0x7fff001fefea = t726;

    // 0x1812c6458: mov word ptr [r14 + 0x1ae], ax
    *(uint8_t*)0x7fff001fefef = t727;
    *(uint8_t*)0x7fff001fefee = t728;
    *(uint16_t*)0x7fff001fefee = t729;

    // 0x1803ecc99: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xcc;
    *(uint64_t*)0x7fff001fee38 = 0x1803ecc9e;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t730;

    // 0x1803ecca6: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xcc;
    *(uint64_t*)0x7fff001feff8 = 0x1803eccab;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t731;
    *(uint8_t*)0x7fff001feff6 = t732;
    *(uint8_t*)0x7fff001feff5 = t733;
    *(uint8_t*)0x7fff001feff4 = t734;
    *(uint8_t*)0x7fff001feff3 = t735;
    *(uint8_t*)0x7fff001feff2 = t736;
    *(uint8_t*)0x7fff001feff1 = t737;
    *(uint64_t*)0x7fff001feff0 = v7643;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t738;
    *(uint8_t*)0x7fff001fefee = t739;
    *(uint8_t*)0x7fff001fefed = t740;
    *(uint8_t*)0x7fff001fefec = t741;
    *(uint8_t*)0x7fff001fefeb = t742;
    *(uint8_t*)0x7fff001fefe9 = t743;
    *(uint64_t*)0x7fff001fefe8 = v7647;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v7657;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t744;
    *(uint8_t*)0x7fff001fefde = t745;
    *(uint8_t*)0x7fff001fefdd = t746;
    *(uint8_t*)0x7fff001fefdc = t747;
    *(uint8_t*)0x7fff001fefdb = t748;
    *(uint8_t*)0x7fff001fefd9 = t749;
    *(uint64_t*)0x7fff001fefd8 = v7663;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t750;
    *(uint8_t*)0x7fff001fefd6 = t751;
    *(uint8_t*)0x7fff001fefd5 = t752;
    *(uint8_t*)0x7fff001fefd4 = t753;
    *(uint8_t*)0x7fff001fefd3 = t754;
    *(uint8_t*)0x7fff001fefd2 = t755;
    *(uint8_t*)0x7fff001fefd1 = t756;
    *(uint64_t*)0x7fff001fefd0 = v7621;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t757;
    *(uint8_t*)0x7fff001fefce = t758;
    *(uint8_t*)0x7fff001fefcd = t759;
    *(uint8_t*)0x7fff001fefcc = t760;
    *(uint8_t*)0x7fff001fefcb = t761;
    *(uint8_t*)0x7fff001fefca = t762;
    *(uint8_t*)0x7fff001fefc9 = t763;
    *(uint64_t*)0x7fff001fefc8 = v7655;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0xc81c892fb47dc32c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0xc81c892fb47dc32e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;
```
