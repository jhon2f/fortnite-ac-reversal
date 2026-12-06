# Devirtualized pseudocode — chain driver_14038e03e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038e03e` |
| seed | `0x9f7c819f583e3bcd` |
| insns_emulated | `3818` |
| expected_insns | `1331` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x12f2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1235 |
| raw mem_writes | 6355 |
| stmts after lifting | 2824 |
| constant-only writes before fold | 1309 |
| constant-only writes after fold  | 1309 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 695 |
| CSE duplicate RHS avoided | 76 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.58 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001ff090
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x12f4
```

## CSE common sub-expressions

```
    t1 = (v4033 * v3561)
    t2 = (v4039 & v4035)
    t3 = (v4020 + v4035)
    t4 = (v4048 & v4022)
    t5 = (v4064 >> 0x22)
    t6 = zext<?>(v4081)
    t7 = (v4082 << 0x22)
    t8 = (v4050 - v3998)
    t9 = (v4097 + v4090)
   t10 = (v4130 - v3998)
   t11 = (v4122 - v4140)
   t12 = (v4152 + v4144)
   t13 = (v4140 + v3998)
   t14 = (v4210 & v4022)
   t15 = zext<?>(v4240)
   t16 = (v4241 << 0x22)
   t17 = (v4218 - v4178)
   t18 = (v4256 + v4249)
   t19 = (v4272 * v3470)
   t20 = zext<?>(v4280)
   t21 = zext<?>(v4288)
   t22 = zext<?>(v4295)
   t23 = zext<?>(v4304)
   t24 = zext<?>(v4328)
   t25 = zext<?>(v4336)
   t26 = zext<?>(v4362)
   t27 = zext<?>(v4378)
   t28 = zext<?>(v4386)
   t29 = zext<?>(v4397)
   t30 = concat(0x0, (((~(v4414) & ~(v4418)) == 1) ? 0x1 : 0x0))
   t31 = concat(0x0, (((~(v4431) & ~(v4435)) == 1) ? 0x1 : 0x0))
   t32 = zext<?>(v4439)
   t33 = zext<?>(v4450)
   t34 = zext<?>(v4458)
   t35 = zext<?>(v4467)
   t36 = zext<?>(v4476)
   t37 = zext<?>(v4484)
   t38 = zext<?>(v4492)
   t39 = zext<?>(v4507)
   t40 = zext<?>(v4510)
   t41 = zext<?>(v4518)
   t42 = concat(0x0, (((~(v4535) & ~(v4539)) == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v4543)
   t44 = concat(0x0, ((v4564 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v4568)
   t46 = zext<?>(v4576)
   t47 = concat(0x0, (((~(v4593) & ~(v4597)) == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v4601)
   t49 = zext<?>(v4610)
   t50 = concat(0x0, ((v4631 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v4635)
   t52 = zext<?>(v4643)
   t53 = zext<?>(v4651)
   t54 = zext<?>(v4660)
   t55 = zext<?>(v4669)
   t56 = zext<?>(v4678)
   t57 = zext<?>(v4687)
   t58 = zext<?>(v4695)
   t59 = zext<?>(v4703)
   t60 = (v4732 * v3561)
   t61 = (v4740 ^ v4738)
   t62 = (v4744 * v4738)
   t63 = (v4755 >> 0x3c)
   t64 = (v4764 >> 0x20)
   t65 = (v4766 >> (zext<64>(extract<7:0>(v4757)) & 0x3f))
   t66 = (v4782 ^ v4780)
   t67 = (v4784 * v4780)
   t68 = (v4795 >> 0x3c)
   t69 = (v4804 >> 0x20)
   t70 = (v4806 >> (zext<64>(extract<7:0>(v4797)) & 0x3f))
   t71 = (v4773 ^ v4751)
   t72 = (v4820 * v4738)
   t73 = (v4813 ^ v4791)
   t74 = (v4831 * v4780)
   t75 = (v4827 ^ v4838)
   t76 = concat(0x0, ((v4892 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v4896)
   t78 = (v4912 ^ v4899)
   t79 = (v4914 * v4899)
   t80 = (v4925 >> 0x3c)
   t81 = (v4934 >> 0x20)
   t82 = (v4936 >> (zext<64>(extract<7:0>(v4927)) & 0x3f))
   t83 = (v4943 ^ v4921)
   t84 = (v4950 * v4899)
   t85 = (v4957 ^ v4838)
   t86 = concat(0x0, ((v4994 == 1) ? 0x1 : 0x0))
   t87 = (v5000 ^ v4998)
   t88 = (v5002 * v4998)
   t89 = (v5013 >> 0x3c)
   t90 = (v5022 >> 0x20)
   t91 = (v5024 >> (zext<64>(extract<7:0>(v5015)) & 0x3f))
   t92 = zext<?>(v5038)
   t93 = (v5031 ^ v5009)
   t94 = (v5053 * v4998)
   t95 = (v5060 ^ v4838)
   t96 = concat(0x0, ((v5086 == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v5122)
   t98 = (v4862 * v5123)
   t99 = (v5130 + v4854)
  t100 = (v5142 * v5123)
  t101 = (v5150 + v4854)
  t102 = (v5264 * v5154)
  t103 = (v5290 + v5278)
  t104 = -(v5357)
  t105 = (v5379 - v5367)
  t106 = (v5367 + v5357)
  t107 = (v5409 ^ v5405)
  t108 = (v5411 * v5405)
  t109 = (v5422 >> 0x3c)
  t110 = (v5431 >> 0x20)
  t111 = (v5433 >> (zext<64>(extract<7:0>(v5424)) & 0x3f))
  t112 = (v5440 ^ v5418)
  t113 = (v5470 * v5405)
  t114 = (v5483 ^ v5481)
  t115 = (v5485 * v5481)
  t116 = (v5496 >> 0x3c)
  t117 = (v5505 >> 0x20)
  t118 = (v5507 >> (zext<64>(extract<7:0>(v5498)) & 0x3f))
  t119 = (v5514 ^ v5492)
  t120 = (v5521 * v5481)
  t121 = (v5528 ^ v5477)
  t122 = (v5541 ^ v5539)
  t123 = (v5543 * v5539)
  t124 = (v5554 >> 0x3c)
  t125 = (v5563 >> 0x20)
  t126 = (v5565 >> (zext<64>(extract<7:0>(v5556)) & 0x3f))
  t127 = (v5579 + v5532)
  t128 = (v5572 ^ v5550)
  t129 = (v5600 * v5539)
  t130 = (v5619 * v5621)
  t131 = (v5607 ^ v5477)
  t132 = concat(0x0, ((v5660 == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v5664)
  t134 = (v5676 ^ v5674)
  t135 = (v5678 * v5674)
  t136 = (v5689 >> 0x3c)
  t137 = (v5698 >> 0x20)
  t138 = (v5700 >> (zext<64>(extract<7:0>(v5691)) & 0x3f))
  t139 = (v5707 ^ v5685)
  t140 = (v5714 * v5674)
  t141 = (v5721 ^ v5477)
  t142 = concat(extract<63:8>(v5685), ((v5740 == 1) ? 0x1 : 0x0))
  t143 = (v5407 ^ v5748)
  t144 = (v5750 * v5748)
  t145 = (v5761 >> 0x3c)
  t146 = (v5770 >> 0x20)
  t147 = (v5772 >> (zext<64>(extract<7:0>(v5763)) & 0x3f))
  t148 = (v5779 ^ v5757)
  t149 = (v5786 * v5748)
  t150 = (v5793 ^ v5477)
  t151 = concat(extract<63:8>(v5685), (((v5740 == 1) ? 0x1 : 0x0) & ((v5660 == 1) ? 0x1 : 0x0)))
  t152 = concat(0x0, ((v5826 == 1) ? 0x1 : 0x0))
  t153 = (v5906 ^ v5904)
  t154 = (v5908 * v5904)
  t155 = (v5919 >> 0x3c)
  t156 = (v5928 >> 0x20)
  t157 = (v5930 >> (zext<64>(extract<7:0>(v5921)) & 0x3f))
  t158 = (v5946 ^ v5944)
  t159 = (v5950 * v5944)
  t160 = (v5961 >> 0x3c)
  t161 = (v5970 >> 0x20)
  t162 = (v5972 >> (zext<64>(extract<7:0>(v5963)) & 0x3f))
  t163 = (v5937 ^ v5915)
  t164 = (v5986 * v5904)
  t165 = (v5979 ^ v5957)
  t166 = (v5997 * v5944)
  t167 = zext<?>(v6009)
  t168 = zext<?>(v6012)
  t169 = (v6031 * v6013)
  t170 = -(v6048)
  t171 = (v5897 - v6033)
  t172 = (v6088 + v6069)
  t173 = (v6050 - v6098)
  t174 = (v6143 + v6135)
  t175 = (v5993 ^ v6004)
  t176 = concat(extract<63:8>(v5915), ((v6172 == 1) ? 0x1 : 0x0))
  t177 = (v6182 ^ v6180)
  t178 = (v6184 * v6180)
  t179 = (v6195 >> 0x3c)
  t180 = (v6204 >> 0x20)
  t181 = (v6206 >> (zext<64>(extract<7:0>(v6197)) & 0x3f))
  t182 = (v6213 ^ v6191)
  t183 = (v6220 * v6180)
  t184 = (v6227 ^ v6004)
  t185 = concat(0x0, ((v6253 == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v6272)
  t187 = (v6284 ^ v6282)
  t188 = (v6286 * v6282)
  t189 = (v6297 >> 0x3c)
  t190 = (v6306 >> 0x20)
  t191 = (v6308 >> (zext<64>(extract<7:0>(v6299)) & 0x3f))
  t192 = (v6315 ^ v6293)
  t193 = (v6335 * v6282)
  t194 = concat(extract<63:8>(v5915), (((v6172 == 1) ? 0x1 : 0x0) & ((v6253 == 1) ? 0x1 : 0x0)))
  t195 = concat(extract<63:8>(v5915), ((((v6172 == 1) ? 0x1 : 0x0) & ((v6253 == 1) ? 0x1 : 0x0)) & 0x1))
  t196 = (v6342 ^ v6004)
  t197 = concat(0x0, ((v6382 == 1) ? 0x1 : 0x0))
  t198 = (v5948 ^ v6393)
  t199 = (v6395 * v6393)
  t200 = (v6406 >> 0x3c)
  t201 = (v6415 >> 0x20)
  t202 = (v6417 >> (zext<64>(extract<7:0>(v6408)) & 0x3f))
  t203 = (v6424 ^ v6402)
  t204 = (v6431 * v6393)
  t205 = (v6438 ^ v6004)
  t206 = zext<?>(v6461)
  t207 = zext<?>(v6464)
  t208 = (v6483 - v6153)
  t209 = (v6493 + v6442)
  t210 = (v6495 + v6485)
  t211 = (v6503 * v6465)
  t212 = (v6153 + v6511)
  t213 = (v6135 - v6515)
  t214 = (v6578 + v6528)
  t215 = (v6931 + v6485)
  t216 = (v6938 - v6511)
  t217 = (v6962 + v6954)
  t218 = (v6981 ^ v6979)
  t219 = (v6983 * v6979)
  t220 = (v6994 >> 0x3c)
  t221 = (v7003 >> 0x20)
  t222 = (v7005 >> (zext<64>(extract<7:0>(v6996)) & 0x3f))
  t223 = (v7012 ^ v6990)
  t224 = (v7026 * v6979)
  t225 = (v7033 ^ v4838)
  t226 = (v7037 - v7044)
  t227 = (v6153 + v7065)
  t228 = (v7075 - v7067)
  t229 = (v7077 - v6511)
  t230 = (v7124 + v7116)
  t231 = (v7044 + v7134)
  t232 = (v7155 + v7136)
  t233 = (v7157 + v6515)
  t234 = (v7234 * v7236)
  t235 = (v7238 + v7242)
  t236 = (v7244 * v7252)
  t237 = (v7236 - v7254)
  t238 = (v7258 + v7242)
  t239 = (v7254 + v7299)
  t240 = (v7366 - v7303)
  t241 = (v7287 + v7368)
  t242 = (v7384 - v7299)
  t243 = (v7386 - v7396)
  t244 = (v7413 * v7406)
  t245 = (v7427 - v7303)
  t246 = (v7434 - v7396)
  t247 = (v7442 - v7421)
  t248 = (v7460 + v7450)
  t249 = (v7396 + v7303)
  t250 = (v7470 + v7458)
  t251 = (v7486 + v7478)
  t252 = (v7519 - v7521)
  t253 = (v7531 + v7523)
  t254 = (v7588 * v7533)
  t255 = (v7695 * v7722)
  t256 = (v7724 + v7718)
  t257 = (v7728 + v7736)
  t258 = (v7738 * v7252)
  t259 = (v7777 * v7746)
  t260 = (v7785 | v7682)
  t261 = (v7791 | v7798)
  t262 = (v7807 * v7645)
  t263 = (v7718 - v7748)
  t264 = (v7722 + v7829)
  t265 = (v7837 + v7736)
  t266 = (v7358 + v7829)
  t267 = (v7862 - v7858)
  t268 = zext<?>(v7899)
  t269 = zext<?>(v7902)
  t270 = (v7910 + v7870)
  t271 = zext<?>(v7920)
  t272 = zext<?>(v7947)
  t273 = zext<?>(v7955)
  t274 = zext<?>(v7982)
  t275 = zext<?>(v7990)
  t276 = zext<?>(v7998)
  t277 = (v8001 * v7999)
  t278 = (v7736 - v7858)
  t279 = (v8015 + v8007)
  t280 = (v8007 + v7829)
  t281 = (v7748 + v7701)
  t282 = (v8033 + v7858)
  t283 = (v8017 - v8049)
  t284 = (v8025 - v8049)
  t285 = (v8041 + v8049)
  t286 = (v8053 * v7798)
  t287 = (v8003 + v8061)
  t288 = (v8081 - v8077)
  t289 = (v8061 + v7897)
  t290 = (v8097 - v8077)
  t291 = (v8069 + v8077)
  t292 = (v8141 + v8133)
  t293 = (v7787 + v7754)
  t294 = -(v8174)
  t295 = (v8186 + v8194)
  t296 = (v8204 | v7798)
  t297 = (v8196 * v8206)
  t298 = (v8213 + v8174)
  t299 = (v8227 - v8217)
  t300 = (v8242 + v8234)
  t301 = (v8266 - v8258)
  t302 = (v8276 + v8258)
  t303 = (v8290 ^ v8286)
  t304 = (v8292 * v8286)
  t305 = (v8303 >> 0x3c)
  t306 = (v8312 >> 0x20)
  t307 = (v8314 >> (zext<64>(extract<7:0>(v8305)) & 0x3f))
  t308 = (v8288 ^ v8328)
  t309 = (v8330 * v8328)
  t310 = (v8341 >> 0x3c)
  t311 = (v8350 >> 0x20)
  t312 = (v8352 >> (zext<64>(extract<7:0>(v8343)) & 0x3f))
  t313 = zext<?>(v8366)
  t314 = zext<?>(v8374)
  t315 = zext<?>(v8379)
  t316 = zext<?>(v8387)
  t317 = zext<?>(v8392)
  t318 = concat(extract<63:8>(v8393), (extract<7:0>(v8392) ^ 0x55))
  t319 = zext<?>(v8407)
  t320 = zext<?>(v8410)
  t321 = zext<?>(v8413)
  t322 = zext<?>(v8421)
  t323 = concat(extract<63:8>(v8393), ((extract<7:0>(v8392) ^ 0x55) + 0x70))
  t324 = zext<?>(v8445)
  t325 = zext<?>(v8448)
  t326 = zext<?>(v8464)
  t327 = (v8472 * v8465)
  t328 = (v8530 * v8422)
  t329 = (0x1333 + (v8763 + v8765))
  t330 = (v8891 | v8898)
  t331 = (v8900 * v8741)
  t332 = (v8911 - v8907)
  t333 = (v8907 + v8710)
  t334 = (v8935 + v8927)
  t335 = zext<?>(v9053)
  t336 = concat(extract<63:8>(v9054), (((v5826 == 1) ? 0x1 : 0x0) & ((v5740 == 1) ? 0x1 : 0x0)))
  t337 = zext<?>(v9064)
  t338 = zext<?>(v9067)
  t339 = zext<?>(v9070)
  t340 = zext<?>(v9078)
  t341 = zext<?>(v9106)
  t342 = zext<?>(v9114)
  t343 = concat(extract<63:8>(v9115), (((v6382 == 1) ? 0x1 : 0x0) & ((v6172 == 1) ? 0x1 : 0x0)))
  t344 = concat(extract<63:8>(v9115), ((((v6382 == 1) ? 0x1 : 0x0) & ((v6172 == 1) ? 0x1 : 0x0)) & 0x1))
  t345 = zext<?>(v9132)
  t346 = zext<?>(v9135)
  t347 = zext<?>(v9138)
  t348 = zext<?>(v9146)
  t349 = (v9170 * v8994)
  t350 = extract<127:64>((zext<?>(v9170) * 0x564d971c1e288f20))
  t351 = (v9181 + v3348)
  t352 = ((v9186 + v3367) + zext<?>(v9196))
  t353 = (v9232 - v9234)
  t354 = (v9246 * v9236)
  t355 = (v9236 - v9253)
  t356 = (v9269 + v9267)
  t357 = (v9279 - v9234)
  t358 = (v9265 + v9234)
  t359 = (v9281 - v9265)
  t360 = (v9344 + v6069)
  t361 = (v9360 - v9356)
  t362 = (v9370 - v9374)
  t363 = (v9384 + v9376)
  t364 = (v9386 * v8898)
  t365 = (v9372 - v9394)
  t366 = (v9406 + v9398)
  t367 = (v9394 + v9356)
  t368 = (v9428 - v9416)
  t369 = (v9448 + v9446)
  t370 = (v9416 + v7136)
  t371 = (v9474 + v9466)
  t372 = (v9509 + v6442)
  t373 = (v9572 * v8898)
  t374 = (v9562 - v9580)
  t375 = (v8763 + v9584)
  t376 = (v9612 + v9604)
  t377 = (v9634 + v9626)
  t378 = (v9656 + v9580)
  t379 = (v9696 + v9688)
  t380 = (v9698 + v8767)
  t381 = zext<?>(v9794)
  t382 = extract<63:56>(v2048)
  t383 = extract<55:48>(v2048)
  t384 = extract<47:40>(v2048)
  t385 = extract<39:32>(v2048)
  t386 = extract<31:24>(v2048)
  t387 = extract<23:16>(v2048)
  t388 = extract<15:8>(v2048)
  t389 = extract<63:56>(v2050)
  t390 = extract<55:48>(v2050)
  t391 = extract<47:40>(v2050)
  t392 = extract<39:32>(v2050)
  t393 = extract<31:24>(v2050)
  t394 = extract<23:16>(v2050)
  t395 = extract<15:8>(v2050)
  t396 = extract<63:56>(v2054)
  t397 = extract<55:48>(v2054)
  t398 = extract<47:40>(v2054)
  t399 = extract<39:32>(v2054)
  t400 = extract<31:24>(v2054)
  t401 = extract<23:16>(v2054)
  t402 = extract<15:8>(v2054)
  t403 = extract<63:56>(v2058)
  t404 = extract<55:48>(v2058)
  t405 = extract<47:40>(v2058)
  t406 = extract<39:32>(v2058)
  t407 = extract<31:24>(v2058)
  t408 = extract<23:16>(v2058)
  t409 = extract<15:8>(v2058)
  t410 = extract<63:56>(v2056)
  t411 = extract<55:48>(v2056)
  t412 = extract<47:40>(v2056)
  t413 = extract<39:32>(v2056)
  t414 = extract<31:24>(v2056)
  t415 = extract<23:16>(v2056)
  t416 = extract<15:8>(v2056)
  t417 = extract<63:56>(v2051)
  t418 = extract<55:48>(v2051)
  t419 = extract<47:40>(v2051)
  t420 = extract<39:32>(v2051)
  t421 = extract<31:24>(v2051)
  t422 = extract<23:16>(v2051)
  t423 = extract<15:8>(v2051)
  t424 = extract<63:56>(v2053)
  t425 = extract<55:48>(v2053)
  t426 = extract<47:40>(v2053)
  t427 = extract<39:32>(v2053)
  t428 = extract<31:24>(v2053)
  t429 = extract<23:16>(v2053)
  t430 = extract<15:8>(v2053)
  t431 = extract<63:56>(v2055)
  t432 = extract<55:48>(v2055)
  t433 = extract<47:40>(v2055)
  t434 = extract<39:32>(v2055)
  t435 = extract<31:24>(v2055)
  t436 = extract<23:16>(v2055)
  t437 = extract<15:8>(v2055)
  t438 = extract<63:56>(v2057)
  t439 = extract<55:48>(v2057)
  t440 = extract<47:40>(v2057)
  t441 = extract<39:32>(v2057)
  t442 = extract<31:24>(v2057)
  t443 = extract<23:16>(v2057)
  t444 = extract<15:8>(v2057)
  t445 = extract<63:56>(v2403)
  t446 = extract<55:48>(v2403)
  t447 = extract<47:40>(v2403)
  t448 = extract<39:32>(v2403)
  t449 = extract<31:24>(v2403)
  t450 = extract<23:16>(v2403)
  t451 = extract<15:8>(v2403)
  t452 = extract<63:56>(v2059)
  t453 = extract<55:48>(v2059)
  t454 = extract<47:40>(v2059)
  t455 = extract<39:32>(v2059)
  t456 = extract<31:24>(v2059)
  t457 = extract<23:16>(v2059)
  t458 = extract<15:8>(v2059)
  t459 = extract<63:56>(v2049)
  t460 = extract<55:48>(v2049)
  t461 = extract<47:40>(v2049)
  t462 = extract<39:32>(v2049)
  t463 = extract<31:24>(v2049)
  t464 = extract<23:16>(v2049)
  t465 = extract<15:8>(v2049)
  t466 = extract<63:56>(v3405)
  t467 = extract<55:48>(v3405)
  t468 = extract<47:40>(v3405)
  t469 = extract<39:32>(v3405)
  t470 = extract<31:24>(v3405)
  t471 = extract<23:16>(v3405)
  t472 = extract<15:8>(v3405)
  t473 = extract<63:56>(v3418)
  t474 = extract<55:48>(v3418)
  t475 = extract<47:40>(v3418)
  t476 = extract<39:32>(v3418)
  t477 = extract<31:24>(v3418)
  t478 = extract<23:16>(v3418)
  t479 = extract<15:8>(v3418)
  t480 = extract<63:56>(v3431)
  t481 = extract<55:48>(v3431)
  t482 = extract<47:40>(v3431)
  t483 = extract<39:32>(v3431)
  t484 = extract<31:24>(v3431)
  t485 = extract<23:16>(v3431)
  t486 = extract<15:8>(v3431)
  t487 = extract<63:56>(v3444)
  t488 = extract<55:48>(v3444)
  t489 = extract<47:40>(v3444)
  t490 = extract<39:32>(v3444)
  t491 = extract<31:24>(v3444)
  t492 = extract<23:16>(v3444)
  t493 = extract<15:8>(v3444)
  t494 = extract<63:56>(v3470)
  t495 = extract<55:48>(v3470)
  t496 = extract<47:40>(v3470)
  t497 = extract<39:32>(v3470)
  t498 = extract<31:24>(v3470)
  t499 = extract<23:16>(v3470)
  t500 = extract<15:8>(v3470)
  t501 = extract<63:56>(v3509)
  t502 = extract<55:48>(v3509)
  t503 = extract<47:40>(v3509)
  t504 = extract<39:32>(v3509)
  t505 = extract<31:24>(v3509)
  t506 = extract<23:16>(v3509)
  t507 = extract<15:8>(v3509)
  t508 = extract<63:56>(v3522)
  t509 = extract<55:48>(v3522)
  t510 = extract<47:40>(v3522)
  t511 = extract<39:32>(v3522)
  t512 = extract<31:24>(v3522)
  t513 = extract<23:16>(v3522)
  t514 = extract<15:8>(v3522)
  t515 = extract<63:56>(v3561)
  t516 = extract<55:48>(v3561)
  t517 = extract<47:40>(v3561)
  t518 = extract<39:32>(v3561)
  t519 = extract<31:24>(v3561)
  t520 = extract<23:16>(v3561)
  t521 = extract<15:8>(v3561)
  t522 = (v4050 - v4026)
  t523 = ((0x2a6c9a38 + extract<31:0>(v4066)) + zext<?>(v4075))
  t524 = (v4218 - v4041)
  t525 = (extract<31:0>(v4066) + zext<?>(v4234))
  t526 = (0xe1d770e0 & extract<31:0>(v4274))
  t527 = extract<31:0>((v4168 + v4274))
  t528 = (v4288 - v4280)
  t529 = (v4295 - v4280)
  t530 = (v4288 & 0x7ff)
  t531 = (v4304 & 0x7ff)
  t532 = extract<31:0>(v4291)
  t533 = extract<63:56>(v4291)
  t534 = extract<55:48>(v4291)
  t535 = extract<47:40>(v4291)
  t536 = extract<39:32>(v4291)
  t537 = extract<31:24>(v4291)
  t538 = extract<23:16>(v4291)
  t539 = extract<15:8>(v4291)
  t540 = (v4362 >> 0xb)
  t541 = (0x1c3aee + v4378)
  t542 = (v4280 >> 0xa)
  t543 = (0xe0 - extract<15:0>(v4328))
  t544 = (extract<15:0>(v4336) - extract<15:0>(v4328))
  t545 = (v4386 + extract<31:0>(v4420))
  t546 = (v4439 & 0x7ff)
  t547 = (v4439 - v4397)
  t548 = (v4458 - extract<31:0>(v4437))
  t549 = (0x7ff & v4467)
  t550 = (v4467 << 0xb)
  t551 = (v4484 | v4336)
  t552 = extract<31:0>(v4365)
  t553 = (v4507 >> 0x16)
  t554 = (v4280 >> 0x15)
  t555 = (0x2ee - extract<15:0>(v4450))
  t556 = (v4378 + extract<31:0>(v4420))
  t557 = (v4543 & 0x7ff)
  t558 = (extract<31:0>(v4566) & extract<31:0>(v4420))
  t559 = (v4568 | extract<31:0>(v4541))
  t560 = (extract<15:0>(v4476) - extract<15:0>(v4450))
  t561 = (v4397 + extract<31:0>(v4437))
  t562 = -(v4601)
  t563 = (v4610 & 0x7ff)
  t564 = (extract<31:0>(v4633) & extract<31:0>(v4437))
  t565 = (v4635 | extract<31:0>(v4599))
  t566 = (v4643 + v4518)
  t567 = (v4510 + 0x387)
  t568 = (v4660 + v4576)
  t569 = (v4669 - v4651)
  t570 = (v4678 << 0x16)
  t571 = (v4492 & 0x3fffff)
  t572 = (v4695 | v4687)
  t573 = (v4870 - v4877)
  t574 = extract<31:0>(v4894)
  t575 = extract<63:56>(v4742)
  t576 = extract<55:48>(v4742)
  t577 = extract<47:40>(v4742)
  t578 = extract<39:32>(v4742)
  t579 = extract<31:24>(v4742)
  t580 = extract<23:16>(v4742)
  t581 = extract<15:8>(v4742)
  t582 = extract<63:56>(v4838)
  t583 = extract<55:48>(v4838)
  t584 = extract<47:40>(v4838)
  t585 = extract<39:32>(v4838)
  t586 = extract<31:24>(v4838)
  t587 = extract<23:16>(v4838)
  t588 = extract<15:8>(v4838)
  t589 = (v4961 - v4979)
  t590 = (v4896 & extract<31:0>(v4996))
  t591 = extract<31:24>(v5038)
  t592 = extract<23:16>(v5038)
  t593 = extract<15:8>(v5038)
  t594 = extract<7:0>(v5038)
  t595 = (v5064 - v5071)
  t596 = (v5038 & extract<31:0>(v5088))
  t597 = extract<63:56>(v5123)
  t598 = extract<55:48>(v5123)
  t599 = extract<47:40>(v5123)
  t600 = extract<39:32>(v5123)
  t601 = extract<31:24>(v5122)
  t602 = extract<23:16>(v5122)
  t603 = extract<15:8>(v5122)
  t604 = extract<63:56>(v5451)
  t605 = extract<55:48>(v5451)
  t606 = extract<47:40>(v5451)
  t607 = extract<39:32>(v5451)
  t608 = extract<31:24>(v5451)
  t609 = extract<23:16>(v5451)
  t610 = extract<15:8>(v5451)
  t611 = extract<63:56>(v5581)
  t612 = extract<55:48>(v5581)
  t613 = extract<47:40>(v5581)
  t614 = extract<39:32>(v5581)
  t615 = extract<31:24>(v5581)
  t616 = extract<23:16>(v5581)
  t617 = extract<15:8>(v5581)
  t618 = extract<63:56>(v5623)
  t619 = extract<55:48>(v5623)
  t620 = extract<47:40>(v5623)
  t621 = extract<39:32>(v5623)
  t622 = extract<31:24>(v5623)
  t623 = extract<23:16>(v5623)
  t624 = extract<15:8>(v5623)
  t625 = (v5638 - v5645)
  t626 = extract<31:0>(v5662)
  t627 = ((v5660 == 1) ? 0x1 : 0x0)
  t628 = (v5725 - v5732)
  t629 = ((v5740 == 1) ? 0x1 : 0x0)
  t630 = (v5797 - v5811)
  t631 = ((v5826 == 1) ? 0x1 : 0x0)
  t632 = extract<31:0>(v5828)
  t633 = extract<31:24>(v4703)
  t634 = extract<23:16>(v4703)
  t635 = extract<15:8>(v4703)
  t636 = (((v5740 == 1) ? 0x1 : 0x0) & ((v5660 == 1) ? 0x1 : 0x0))
  t637 = zext<?>(v6008)
  t638 = (v6009 & extract<31:0>(v5828))
  t639 = extract<63:56>(v6013)
  t640 = extract<55:48>(v6013)
  t641 = extract<47:40>(v6013)
  t642 = extract<39:32>(v6013)
  t643 = extract<31:24>(v6012)
  t644 = extract<23:16>(v6012)
  t645 = extract<15:8>(v6012)
  t646 = extract<63:56>(v6033)
  t647 = extract<55:48>(v6033)
  t648 = extract<47:40>(v6033)
  t649 = extract<39:32>(v6033)
  t650 = extract<31:24>(v6033)
  t651 = extract<23:16>(v6033)
  t652 = extract<15:8>(v6033)
  t653 = extract<63:56>(v6050)
  t654 = extract<55:48>(v6050)
  t655 = extract<47:40>(v6050)
  t656 = extract<39:32>(v6050)
  t657 = extract<31:24>(v6050)
  t658 = extract<23:16>(v6050)
  t659 = extract<15:8>(v6050)
  t660 = extract<63:56>(v6069)
  t661 = extract<55:48>(v6069)
  t662 = extract<47:40>(v6069)
  t663 = extract<39:32>(v6069)
  t664 = extract<31:24>(v6069)
  t665 = extract<23:16>(v6069)
  t666 = extract<15:8>(v6069)
  t667 = extract<63:56>(v6098)
  t668 = extract<55:48>(v6098)
  t669 = extract<47:40>(v6098)
  t670 = extract<39:32>(v6098)
  t671 = extract<31:24>(v6098)
  t672 = extract<23:16>(v6098)
  t673 = extract<15:8>(v6098)
  t674 = (v6157 - v6164)
  t675 = ((v6172 == 1) ? 0x1 : 0x0)
  t676 = (v6231 - v6238)
  t677 = extract<63:56>(v6255)
  t678 = extract<55:48>(v6255)
  t679 = extract<47:40>(v6255)
  t680 = extract<39:32>(v6255)
  t681 = extract<31:24>(v6255)
  t682 = extract<23:16>(v6255)
  t683 = extract<15:8>(v6255)
  t684 = extract<31:0>(v6270)
  t685 = ((v6253 == 1) ? 0x1 : 0x0)
  t686 = extract<63:56>(v6322)
  t687 = extract<55:48>(v6322)
  t688 = extract<47:40>(v6322)
  t689 = extract<39:32>(v6322)
  t690 = extract<31:24>(v6322)
  t691 = extract<23:16>(v6322)
  t692 = extract<15:8>(v6322)
  t693 = (v6360 - v6367)
  t694 = ((v6382 == 1) ? 0x1 : 0x0)
  t695 = extract<31:0>(v6384)
  t696 = extract<63:56>(v6442)
  t697 = extract<55:48>(v6442)
  t698 = extract<47:40>(v6442)
  t699 = extract<39:32>(v6442)
  t700 = extract<31:24>(v6442)
  t701 = extract<23:16>(v6442)
  t702 = extract<15:8>(v6442)
  t703 = ((((v6172 == 1) ? 0x1 : 0x0) & ((v6253 == 1) ? 0x1 : 0x0)) & 0x1)
  t704 = zext<?>(v6460)
  t705 = (v6461 & extract<31:0>(v6384))
  t706 = extract<63:56>(v6465)
  t707 = extract<55:48>(v6465)
  t708 = extract<47:40>(v6465)
  t709 = extract<39:32>(v6465)
  t710 = extract<31:24>(v6464)
  t711 = extract<23:16>(v6464)
  t712 = extract<15:8>(v6464)
  t713 = extract<63:56>(v6515)
  t714 = extract<55:48>(v6515)
  t715 = extract<47:40>(v6515)
  t716 = extract<39:32>(v6515)
  t717 = extract<31:24>(v6515)
  t718 = extract<23:16>(v6515)
  t719 = extract<15:8>(v6515)
  t720 = extract<63:56>(v6748)
  t721 = extract<55:48>(v6748)
  t722 = extract<47:40>(v6748)
  t723 = extract<39:32>(v6748)
  t724 = extract<31:24>(v6748)
  t725 = extract<23:16>(v6748)
  t726 = extract<15:8>(v6748)
  t727 = extract<63:56>(v7046)
  t728 = extract<55:48>(v7046)
  t729 = extract<47:40>(v7046)
  t730 = extract<39:32>(v7046)
  t731 = extract<31:24>(v7046)
  t732 = extract<23:16>(v7046)
  t733 = extract<15:8>(v7046)
  t734 = extract<63:56>(v7136)
  t735 = extract<55:48>(v7136)
  t736 = extract<47:40>(v7136)
  t737 = extract<39:32>(v7136)
  t738 = extract<31:24>(v7136)
  t739 = extract<23:16>(v7136)
  t740 = extract<15:8>(v7136)
  t741 = extract<63:56>(v7215)
  t742 = extract<55:48>(v7215)
  t743 = extract<47:40>(v7215)
  t744 = extract<39:32>(v7215)
  t745 = extract<31:24>(v7215)
  t746 = extract<23:16>(v7215)
  t747 = extract<15:8>(v7215)
  t748 = extract<63:56>(v7500)
  t749 = extract<55:48>(v7500)
  t750 = extract<47:40>(v7500)
  t751 = extract<39:32>(v7500)
  t752 = extract<31:24>(v7500)
  t753 = extract<23:16>(v7500)
  t754 = extract<15:8>(v7500)
  t755 = extract<63:56>(v7622)
  t756 = extract<55:48>(v7622)
  t757 = extract<47:40>(v7622)
  t758 = extract<39:32>(v7622)
  t759 = extract<31:24>(v7622)
  t760 = extract<23:16>(v7622)
  t761 = extract<15:8>(v7622)
  t762 = extract<63:56>(v7814)
  t763 = extract<55:48>(v7814)
  t764 = extract<47:40>(v7814)
  t765 = extract<39:32>(v7814)
  t766 = extract<31:24>(v7814)
  t767 = extract<23:16>(v7814)
  t768 = extract<15:8>(v7814)
  t769 = extract<63:56>(v7837)
  t770 = extract<55:48>(v7837)
  t771 = extract<47:40>(v7837)
  t772 = extract<39:32>(v7837)
  t773 = extract<31:24>(v7837)
  t774 = extract<23:16>(v7837)
  t775 = extract<15:8>(v7837)
  t776 = extract<31:0>(v7897)
  t777 = (v7899 << 0x1)
  t778 = (v7902 ^ extract<31:0>(v7897))
  t779 = (v7920 >> 0x1b)
  t780 = (v7947 ^ v7920)
  t781 = (v7955 << 0x1d)
  t782 = (v7982 ^ v7955)
  t783 = ~(v7990)
  t784 = extract<63:56>(v8155)
  t785 = extract<55:48>(v8155)
  t786 = extract<47:40>(v8155)
  t787 = extract<39:32>(v8155)
  t788 = extract<31:24>(v8155)
  t789 = extract<23:16>(v8155)
  t790 = extract<15:8>(v8155)
  t791 = (extract<31:0>(v8299) ^ extract<31:0>(v8321))
  t792 = (0xca4d2551 * v8366)
  t793 = (extract<31:0>(v8337) ^ extract<31:0>(v8359))
  t794 = (0xcd19b4cf * v8379)
  t795 = (v8387 ^ v8374)
  t796 = extract<31:0>((0x76 + v8400))
  t797 = (v8410 << (zext<32>(extract<7:0>((0x76 + v8400))) & 0x1f))
  t798 = (v8413 ^ extract<31:0>(v7897))
  t799 = extract<31:0>(v8435)
  t800 = (v8421 >> (zext<32>(((extract<7:0>(v8392) ^ 0x55) + 0x70)) & 0x1f))
  t801 = (v8448 ^ v8421)
  t802 = extract<63:56>(v8767)
  t803 = extract<55:48>(v8767)
  t804 = extract<47:40>(v8767)
  t805 = extract<39:32>(v8767)
  t806 = extract<31:24>(v8767)
  t807 = extract<23:16>(v8767)
  t808 = extract<15:8>(v8767)
  t809 = extract<63:56>(v8793)
  t810 = extract<55:48>(v8793)
  t811 = extract<47:40>(v8793)
  t812 = extract<39:32>(v8793)
  t813 = extract<31:24>(v8793)
  t814 = extract<23:16>(v8793)
  t815 = extract<15:8>(v8793)
  t816 = extract<63:56>(v8806)
  t817 = extract<55:48>(v8806)
  t818 = extract<47:40>(v8806)
  t819 = extract<39:32>(v8806)
  t820 = extract<31:24>(v8806)
  t821 = extract<23:16>(v8806)
  t822 = extract<15:8>(v8806)
  t823 = extract<63:56>(v8635)
  t824 = extract<55:48>(v8635)
  t825 = extract<47:40>(v8635)
  t826 = extract<39:32>(v8635)
  t827 = extract<31:24>(v8635)
  t828 = extract<23:16>(v8635)
  t829 = extract<15:8>(v8635)
  t830 = extract<63:56>(v8843)
  t831 = extract<55:48>(v8843)
  t832 = extract<47:40>(v8843)
  t833 = extract<39:32>(v8843)
  t834 = extract<31:24>(v8843)
  t835 = extract<23:16>(v8843)
  t836 = extract<15:8>(v8843)
  t837 = extract<63:56>(v8456)
  t838 = extract<55:48>(v8456)
  t839 = extract<47:40>(v8456)
  t840 = extract<39:32>(v8456)
  t841 = extract<31:24>(v8456)
  t842 = extract<23:16>(v8456)
  t843 = extract<15:8>(v8456)
  t844 = extract<63:56>(v8951)
  t845 = extract<55:48>(v8951)
  t846 = extract<47:40>(v8951)
  t847 = extract<39:32>(v8951)
  t848 = extract<31:24>(v8951)
  t849 = extract<23:16>(v8951)
  t850 = extract<15:8>(v8951)
  t851 = (((v5826 == 1) ? 0x1 : 0x0) & ((v5740 == 1) ? 0x1 : 0x0))
  t852 = zext<?>(v9063)
  t853 = (v9067 & v9064)
  t854 = (v9070 | 0x1)
  t855 = (0x1 | v9078)
  t856 = ((((v6382 == 1) ? 0x1 : 0x0) & ((v6172 == 1) ? 0x1 : 0x0)) & 0x1)
  t857 = zext<?>(v9131)
  t858 = (v9135 & v9132)
  t859 = (v9138 | v9106)
  t860 = extract<63:56>(v9202)
  t861 = extract<55:48>(v9202)
  t862 = extract<47:40>(v9202)
  t863 = extract<39:32>(v9202)
  t864 = extract<31:24>(v9202)
  t865 = extract<23:16>(v9202)
  t866 = extract<15:8>(v9202)
  t867 = extract<63:56>(v9194)
  t868 = extract<55:48>(v9194)
  t869 = extract<47:40>(v9194)
  t870 = extract<39:32>(v9194)
  t871 = extract<31:24>(v9194)
  t872 = extract<23:16>(v9194)
  t873 = extract<15:8>(v9194)
  t874 = extract<63:56>(v9325)
  t875 = extract<55:48>(v9325)
  t876 = extract<47:40>(v9325)
  t877 = extract<39:32>(v9325)
  t878 = extract<31:24>(v9325)
  t879 = extract<23:16>(v9325)
  t880 = extract<15:8>(v9325)
  t881 = extract<63:56>(v9488)
  t882 = extract<55:48>(v9488)
  t883 = extract<47:40>(v9488)
  t884 = extract<39:32>(v9488)
  t885 = extract<31:24>(v9488)
  t886 = extract<23:16>(v9488)
  t887 = extract<15:8>(v9488)
  t888 = extract<63:56>(v9517)
  t889 = extract<55:48>(v9517)
  t890 = extract<47:40>(v9517)
  t891 = extract<39:32>(v9517)
  t892 = extract<31:24>(v9517)
  t893 = extract<23:16>(v9517)
  t894 = extract<15:8>(v9517)
  t895 = concat(v9211, v9212, v9213, v9214, v9215, v9216, v9217, v9218, v9222, v9223, v9224, v9225, v9226, v9227, v9228, v9229)
  t896 = extract<7:0>(v9772)
  t897 = (0x2 * extract<7:0>(v9772))
  t898 = (0x3 * extract<7:0>(v9772))
  t899 = (0x4 * extract<7:0>(v9772))
  t900 = (0x5 * extract<7:0>(v9772))
  t901 = (0x6 * extract<7:0>(v9772))
  t902 = (0x7 * extract<7:0>(v9772))
  t903 = (0x8 * extract<7:0>(v9772))
  t904 = (0x9 * extract<7:0>(v9772))
  t905 = (0xa * extract<7:0>(v9772))
  t906 = (0xb * extract<7:0>(v9772))
  t907 = (0xc * extract<7:0>(v9772))
  t908 = (0xd * extract<7:0>(v9772))
  t909 = (0xe * extract<7:0>(v9772))
  t910 = (0xf * extract<7:0>(v9772))
  t911 = (0x10 * extract<7:0>(v9772))
  t912 = (0x11 * extract<7:0>(v9772))
  t913 = (0x12 * extract<7:0>(v9772))
  t914 = (0x13 * extract<7:0>(v9772))
  t915 = (0x14 * extract<7:0>(v9772))
  t916 = (0x15 * extract<7:0>(v9772))
  t917 = (0x16 * extract<7:0>(v9772))
  t918 = (0x17 * extract<7:0>(v9772))
  t919 = (0x18 * extract<7:0>(v9772))
  t920 = (0x19 * extract<7:0>(v9772))
  t921 = (0x1a * extract<7:0>(v9772))
  t922 = (0x1b * extract<7:0>(v9772))
  t923 = (0x1c * extract<7:0>(v9772))
  t924 = (0x1d * extract<7:0>(v9772))
  t925 = (0x1e * extract<7:0>(v9772))
  t926 = (0x1f * extract<7:0>(v9772))
  t927 = (0x20 * extract<7:0>(v9772))
  t928 = (0x21 * extract<7:0>(v9772))
  t929 = (0x22 * extract<7:0>(v9772))
  t930 = (0x23 * extract<7:0>(v9772))
  t931 = (0x24 * extract<7:0>(v9772))
  t932 = (0x25 * extract<7:0>(v9772))
  t933 = (0x26 * extract<7:0>(v9772))
  t934 = (0x27 * extract<7:0>(v9772))
  t935 = (0x28 * extract<7:0>(v9772))
  t936 = (0x29 * extract<7:0>(v9772))
  t937 = (0x2a * extract<7:0>(v9772))
  t938 = (0x2b * extract<7:0>(v9772))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a9f49a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140bfe06f: mov rbp, rsp
    rbp = v2770;

    // 0x140bfe079: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x140bfe081: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140bfe089: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140bfe0af: mov rdx, rcx
    rdx = v2794;

    // 0x140bfe0b2: mov r11, rcx
    r11 = v2794;

    // 0x140bfe0b5: xor rdx, rdi
    rdx = v2809;

    // 0x140bfe0bc: mov rcx, rdx
    rcx = v2822;

    // 0x140bfe0c3: mov rsi, rdx
    rsi = v2822;

    // 0x140bfe0dd: mov r9, r11
    r9 = v2813;

    // 0x140bfe0e0: xor r9, r8
    r9 = v2866;

    // 0x140bfe0e7: mov rcx, r9
    rcx = v2877;

    // 0x140bfe0ee: mov rbx, r9
    rbx = v2877;

    // 0x140bfe113: mov r9, rbx
    r9 = v2927;

    // 0x140bfe13a: mov rdi, r11
    rdi = v2813;

    // 0x140bfe144: xor rdi, rsi
    rdi = v2966;

    // 0x140bfe14b: mov rcx, rdi
    rcx = v2988;

    // 0x140bfe152: mov r8, rdi
    r8 = v2988;

    // 0x140bfe166: mov r15, r9
    r15 = v2938;

    // 0x140bfe199: mov rdi, r11
    rdi = v2813;

    // 0x140bfe19c: xor rdi, rsi
    rdi = v3086;

    // 0x140bfe1a3: mov rcx, rdi
    rcx = v3097;

    // 0x140bfe1aa: mov r8, rdi
    r8 = v3097;

    // 0x140bfe1ef: imul rsi, rcx
    rsi = v3193;

    // 0x140bfe1f3: mov rdi, rcx
    rdi = v3186;

    // 0x140bfe230: mov rcx, rbx
    rcx = v3261;

    // 0x140bfe23f: mov r15, r14
    r15 = v2792;

    // 0x140bfe245: imul rdx, r9
    rdx = v3281;

    // 0x140bfe28f: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x140bfe29a: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x140bfe2a3: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140bfe2af: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140bfe2b8: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140bfe2c4: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x140bfe2d3: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x140bfe2fd: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x140bfe30c: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x140bfe339: mov r14, qword ptr [r12 + 0x170]
    r14 = v2049;

    // 0x140bfe379: imul rsi, rdi
    rsi = v3625;

    // 0x140bfe389: imul rdx, r9
    rdx = v3639;

    // 0x140bfe3c4: imul rsi, rdi
    rsi = v3717;

    // 0x140bfe3e8: imul r8, r9
    r8 = v3750;

    // 0x140bfe417: add rax, rdx
    rax = v3824;

    // 0x140bfe458: imul rsi, r9
    rsi = v3891;

    // 0x140bfe481: mov r11, r10
    r11 = v2796;

    // 0x140bfe4ae: mov rcx, r12
    rcx = v3992;

    // 0x140bfe4b1: mov rax, rbx
    rax = v3261;

    // 0x140bfe4cc: mov r10, r8
    r10 = v4020;

    // 0x140bfe4dc: imul r15, r14
    r15 = t1;

    // 0x140bfe4ea: and rdx, r15
    rdx = t2;

    // 0x140bfe4ed: lea rdi, [r8 + r15]
    rdi = t3;

    // 0x140bfe4f1: and rdi, rbx
    rdi = t4;

    // 0x140bfe4f8: mov rsi, r15
    rsi = v4035;

    // 0x140bfe4fb: shr rsi, 0x22
    rsi = t5;

    // 0x140bfe502: adc r8d, esi
    r8 = t6;

    // 0x140bfe505: shl r8, 0x22
    r8 = t7;

    // 0x140bfe509: sub rdi, rax
    rdi = t8;

    // 0x140bfe50c: add rdi, r8
    rdi = t9;

    // 0x140bfe51f: mov r10, qword ptr [rbp - 0x60]
    r10 = v3431;

    // 0x140bfe523: sub r10, rax
    r10 = t10;

    // 0x140bfe526: imul r10, r9
    r10 = v4132;

    // 0x140bfe52a: sub r8, r10
    r8 = t11;

    // 0x140bfe537: add r11, r8
    r11 = t12;

    // 0x140bfe53a: mov rcx, r13
    rcx = v3779;

    // 0x140bfe545: add r10, rax
    r10 = t13;

    // 0x140bfe548: mov r13, rax
    r13 = v3998;

    // 0x140bfe54f: mov rdi, rcx
    rdi = v4162;

    // 0x140bfe561: add r15, rax
    r15 = v4035;

    // 0x140bfe564: and r15, rbx
    r15 = t14;

    // 0x140bfe56e: adc eax, esi
    rax = t15;

    // 0x140bfe570: shl rax, 0x22
    rax = t16;

    // 0x140bfe574: sub r15, r13
    r15 = t17;

    // 0x140bfe577: add r15, rax
    r15 = t18;

    // 0x140bfe584: imul rax, qword ptr [rbp - 0x18]
    rax = t19;

    // 0x140bfe58c: and edx, eax
    rdx = t20;

    // 0x140bfe58e: lea r14d, [r9 + rax]
    r14 = t21;

    // 0x140bfe592: mov rcx, rax
    rcx = v4274;

    // 0x140bfe595: mov ebx, r14d
    rbx = t21;

    // 0x140bfe598: sub r14d, edx
    r14 = t22;

    // 0x140bfe59b: sub r14d, edx
    r14 = t23;

    // 0x140bfe5ad: and ebx, esi
    rbx = t24;

    // 0x140bfe5af: and r14d, esi
    r14 = t25;

    // 0x140bfe5be: mov r13d, ecx
    r13 = t26;

    // 0x140bfe5c1: mov rax, rcx
    rax = v4291;

    // 0x140bfe5cb: shr r13d, 0xb
    r13 = t27;

    // 0x140bfe5cf: add r10d, r13d
    r10 = t28;

    // 0x140bfe5d2: mov r8d, edx
    r8 = t20;

    // 0x140bfe5d5: shr r8d, 0xa
    r8 = t29;

    // 0x140bfe5df: seta cl
    rcx = t30;

    // 0x140bfe5e9: seta r11b
    r11 = t31;

    // 0x140bfe5ed: add r10d, ecx
    r10 = t32;

    // 0x140bfe5f0: mov ebx, r10d
    rbx = t32;

    // 0x140bfe5f3: and ebx, esi
    rbx = t33;

    // 0x140bfe5f5: sub r10d, r8d
    r10 = t34;

    // 0x140bfe5f8: sub r10d, r11d
    r10 = t35;

    // 0x140bfe5fb: and esi, r10d
    rsi = t36;

    // 0x140bfe5fe: shl r10d, 0xb
    r10 = t37;

    // 0x140bfe602: or r10d, r14d
    r10 = t38;

    // 0x140bfe609: mov r14d, eax
    r14 = t39;

    // 0x140bfe60c: shr r14d, 0x16
    r14 = t40;

    // 0x140bfe610: shr edx, 0x15
    rdx = t41;

    // 0x140bfe618: seta al
    rax = t42;

    // 0x140bfe61b: add r13d, ecx
    r13 = t43;

    // 0x140bfe627: sete dil
    rdi = t44;

    // 0x140bfe62b: and edi, ecx
    rdi = t45;

    // 0x140bfe62d: or edi, eax
    rdi = t46;

    // 0x140bfe634: seta al
    rax = t47;

    // 0x140bfe637: add r8d, r11d
    r8 = t48;

    // 0x140bfe63a: neg r8d
    r8 = t49;

    // 0x140bfe646: sete cl
    rcx = t50;

    // 0x140bfe649: and ecx, r11d
    rcx = t51;

    // 0x140bfe64c: or ecx, eax
    rcx = t52;

    // 0x140bfe64e: add ecx, edx
    rcx = t53;

    // 0x140bfe650: add r14d, r9d
    r14 = t54;

    // 0x140bfe653: add r14d, edi
    r14 = t55;

    // 0x140bfe656: sub r14d, ecx
    r14 = t56;

    // 0x140bfe659: shl r14d, 0x16
    r14 = t57;

    // 0x140bfe65d: and r10d, 0x3fffff
    r10 = t58;

    // 0x140bfe664: or r10d, r14d
    r10 = t59;

    // 0x140bfe671: mov r14, qword ptr [rbp - 0x40]
    r14 = v2796;

    // 0x140bfe68f: imul rax, qword ptr [rbp - 0x110]
    rax = t60;

    // 0x140bfe6a1: mov rsi, rax
    rsi = v4734;

    // 0x140bfe6a4: mov r9, rax
    r9 = v4734;

    // 0x140bfe6a7: xor rsi, rdx
    rsi = t61;

    // 0x140bfe6aa: imul rsi, rdx
    rsi = t62;

    // 0x140bfe6ae: mov rcx, rsi
    rcx = v4751;

    // 0x140bfe6b1: shr rcx, 0x3c
    rcx = t63;

    // 0x140bfe6b5: mov rax, rsi
    rax = v4751;

    // 0x140bfe6b8: shr rax, 0x20
    rax = t64;

    // 0x140bfe6bc: shr rax, cl
    rax = t65;

    // 0x140bfe6c9: mov r8, r9
    r8 = v4742;

    // 0x140bfe6cc: xor r8, rdi
    r8 = t66;

    // 0x140bfe6cf: imul r8, rdi
    r8 = t67;

    // 0x140bfe6d3: mov rcx, r8
    rcx = v4791;

    // 0x140bfe6d6: shr rcx, 0x3c
    rcx = t68;

    // 0x140bfe6da: mov r11, r8
    r11 = v4791;

    // 0x140bfe6dd: shr r11, 0x20
    r11 = t69;

    // 0x140bfe6e1: shr r11, cl
    r11 = t70;

    // 0x140bfe6e4: xor rax, rsi
    rax = t71;

    // 0x140bfe6e7: imul rax, rdx
    rax = t72;

    // 0x140bfe6eb: xor r11, r8
    r11 = t73;

    // 0x140bfe6ee: imul r11, rdi
    r11 = t74;

    // 0x140bfe709: xor rax, r11
    rax = t75;

    // 0x140bfe71b: sete dl
    rdx = t76;

    // 0x140bfe71e: mov ebx, edx
    rbx = t77;

    // 0x140bfe731: mov rdx, r9
    rdx = v4742;

    // 0x140bfe734: xor rdx, rax
    rdx = t78;

    // 0x140bfe737: imul rdx, rax
    rdx = t79;

    // 0x140bfe73b: mov rcx, rdx
    rcx = v4921;

    // 0x140bfe73e: shr rcx, 0x3c
    rcx = t80;

    // 0x140bfe742: mov rsi, rdx
    rsi = v4921;

    // 0x140bfe745: shr rsi, 0x20
    rsi = t81;

    // 0x140bfe749: shr rsi, cl
    rsi = t82;

    // 0x140bfe74c: xor rsi, rdx
    rsi = t83;

    // 0x140bfe74f: imul rsi, rax
    rsi = t84;

    // 0x140bfe753: xor rsi, r11
    rsi = t85;

    // 0x140bfe76c: sete dl
    rdx = t86;

    // 0x140bfe779: mov rsi, r9
    rsi = v4742;

    // 0x140bfe77c: xor rsi, rax
    rsi = t87;

    // 0x140bfe77f: imul rsi, rax
    rsi = t88;

    // 0x140bfe783: mov rcx, rsi
    rcx = v5009;

    // 0x140bfe786: shr rcx, 0x3c
    rcx = t89;

    // 0x140bfe78a: mov rdi, rsi
    rdi = v5009;

    // 0x140bfe78d: shr rdi, 0x20
    rdi = t90;

    // 0x140bfe791: shr rdi, cl
    rdi = t91;

    // 0x140bfe794: and ebx, edx
    rbx = t92;

    // 0x140bfe79c: xor rdi, rsi
    rdi = t93;

    // 0x140bfe79f: imul rdi, rax
    rdi = t94;

    // 0x140bfe7a3: xor rdi, r11
    rdi = t95;

    // 0x140bfe7b5: sete cl
    rcx = t96;

    // 0x140bfe7d9: mov eax, ebx
    rax = t92;

    // 0x140bfe7db: and eax, ecx
    rax = t97;

    // 0x140bfe7dd: imul r13, rax
    r13 = t98;

    // 0x140bfe7e1: add r13, r8
    r13 = t99;

    // 0x140bfe7e7: imul r11, rax
    r11 = t100;

    // 0x140bfe7eb: mov rsi, rax
    rsi = v5123;

    // 0x140bfe7f5: add r11, r8
    r11 = t101;

    // 0x140bfe805: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2851;

    // 0x140bfe819: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3186;

    // 0x140bfe81d: imul rcx, rax
    rcx = v5196;

    // 0x140bfe85e: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3259;

    // 0x140bfe865: imul rdi, rdx
    rdi = v5237;

    // 0x140bfe869: imul r9, rsi
    r9 = t102;

    // 0x140bfe873: add rax, r9
    rax = t103;

    // 0x140bfe880: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4162;

    // 0x140bfe88b: add rbx, rax
    rbx = v5322;

    // 0x140bfe892: mov rax, qword ptr [rbp - 0x48]
    rax = v4197;

    // 0x140bfe896: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3509;

    // 0x140bfe89d: sub rax, rcx
    rax = t104;

    // 0x140bfe8a0: imul rax, rdx
    rax = v5359;

    // 0x140bfe8ae: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2813;

    // 0x140bfe8b9: sub rdx, rcx
    rdx = t104;

    // 0x140bfe8bc: sub rdx, rax
    rdx = t105;

    // 0x140bfe8bf: mov rbx, rdx
    rbx = v5387;

    // 0x140bfe8c2: add rax, rcx
    rax = t106;

    // 0x140bfe8cf: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3444;

    // 0x140bfe8d3: mov r8, rdx
    r8 = v5407;

    // 0x140bfe8d6: xor r8, rdi
    r8 = t107;

    // 0x140bfe8d9: imul r8, rdi
    r8 = t108;

    // 0x140bfe8dd: mov rcx, r8
    rcx = v5418;

    // 0x140bfe8e0: shr rcx, 0x3c
    rcx = t109;

    // 0x140bfe8e4: mov r9, r8
    r9 = v5418;

    // 0x140bfe8e7: shr r9, 0x20
    r9 = t110;

    // 0x140bfe8eb: shr r9, cl
    r9 = t111;

    // 0x140bfe8f2: add rbx, rax
    rbx = v5397;

    // 0x140bfe8f9: xor r9, r8
    r9 = t112;

    // 0x140bfe8fc: imul r9, rdi
    r9 = t113;

    // 0x140bfe90a: mov r8, rdx
    r8 = v5407;

    // 0x140bfe90d: xor r8, rdi
    r8 = t114;

    // 0x140bfe910: imul r8, rdi
    r8 = t115;

    // 0x140bfe914: mov rcx, r8
    rcx = v5492;

    // 0x140bfe917: shr rcx, 0x3c
    rcx = t116;

    // 0x140bfe91b: mov rax, r8
    rax = v5492;

    // 0x140bfe91e: shr rax, 0x20
    rax = t117;

    // 0x140bfe922: shr rax, cl
    rax = t118;

    // 0x140bfe925: xor rax, r8
    rax = t119;

    // 0x140bfe928: imul rax, rdi
    rax = t120;

    // 0x140bfe92c: xor rax, r9
    rax = t121;

    // 0x140bfe939: mov rbx, rdx
    rbx = v5407;

    // 0x140bfe93c: xor rbx, rdi
    rbx = t122;

    // 0x140bfe93f: imul rbx, rdi
    rbx = t123;

    // 0x140bfe943: mov rcx, rbx
    rcx = v5550;

    // 0x140bfe946: shr rcx, 0x3c
    rcx = t124;

    // 0x140bfe94a: mov r14, rbx
    r14 = v5550;

    // 0x140bfe94d: shr r14, 0x20
    r14 = t125;

    // 0x140bfe951: shr r14, cl
    r14 = t126;

    // 0x140bfe95e: add rcx, rax
    rcx = t127;

    // 0x140bfe965: xor r14, rbx
    r14 = t128;

    // 0x140bfe968: imul r14, rdi
    r14 = t129;

    // 0x140bfe97e: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3522;

    // 0x140bfe985: imul rax, rsi
    rax = t130;

    // 0x140bfe990: xor r14, r9
    r14 = t131;

    // 0x140bfe9a2: sete cl
    rcx = t132;

    // 0x140bfe9a5: mov r14d, ecx
    r14 = t133;

    // 0x140bfe9b8: mov rdi, rdx
    rdi = v5407;

    // 0x140bfe9bb: xor rdi, rax
    rdi = t134;

    // 0x140bfe9be: imul rdi, rax
    rdi = t135;

    // 0x140bfe9c2: mov rcx, rdi
    rcx = v5685;

    // 0x140bfe9c5: shr rcx, 0x3c
    rcx = t136;

    // 0x140bfe9c9: mov rbx, rdi
    rbx = v5685;

    // 0x140bfe9cc: shr rbx, 0x20
    rbx = t137;

    // 0x140bfe9d0: shr rbx, cl
    rbx = t138;

    // 0x140bfe9d3: xor rbx, rdi
    rbx = t139;

    // 0x140bfe9d6: imul rbx, rax
    rbx = t140;

    // 0x140bfe9da: xor rbx, r9
    rbx = t141;

    // 0x140bfe9ea: sete dil
    rdi = t142;

    // 0x140bfe9fc: xor rdx, rax
    rdx = t143;

    // 0x140bfe9ff: imul rdx, rax
    rdx = t144;

    // 0x140bfea03: mov rcx, rdx
    rcx = v5757;

    // 0x140bfea06: shr rcx, 0x3c
    rcx = t145;

    // 0x140bfea0a: mov rbx, rdx
    rbx = v5757;

    // 0x140bfea0d: shr rbx, 0x20
    rbx = t146;

    // 0x140bfea11: shr rbx, cl
    rbx = t147;

    // 0x140bfea14: xor rbx, rdx
    rbx = t148;

    // 0x140bfea17: imul rbx, rax
    rbx = t149;

    // 0x140bfea1b: xor rbx, r9
    rbx = t150;

    // 0x140bfea1e: and dil, r14b
    rdi = t151;

    // 0x140bfea31: sete r8b
    r8 = t152;

    // 0x140bfea46: mov r9, r12
    r9 = v5373;

    // 0x140bfea49: xor r9, rax
    r9 = v5837;

    // 0x140bfea50: mov rcx, r9
    rcx = v5848;

    // 0x140bfea57: mov r12, r9
    r12 = v5848;

    // 0x140bfea81: mov rbx, rsi
    rbx = v5621;

    // 0x140bfea84: xor rbx, r10
    rbx = t153;

    // 0x140bfea87: imul rbx, r10
    rbx = t154;

    // 0x140bfea8b: mov rcx, rbx
    rcx = v5915;

    // 0x140bfea8e: shr rcx, 0x3c
    rcx = t155;

    // 0x140bfea92: mov r9, rbx
    r9 = v5915;

    // 0x140bfea95: shr r9, 0x20
    r9 = t156;

    // 0x140bfea99: shr r9, cl
    r9 = t157;

    // 0x140bfeaa6: mov r15, rsi
    r15 = v5621;

    // 0x140bfeaa9: mov rdx, rsi
    rdx = v5621;

    // 0x140bfeaac: xor r15, r14
    r15 = t158;

    // 0x140bfeaaf: imul r15, r14
    r15 = t159;

    // 0x140bfeab3: mov rcx, r15
    rcx = v5957;

    // 0x140bfeab6: shr rcx, 0x3c
    rcx = t160;

    // 0x140bfeaba: mov rax, r15
    rax = v5957;

    // 0x140bfeabd: shr rax, 0x20
    rax = t161;

    // 0x140bfeac1: shr rax, cl
    rax = t162;

    // 0x140bfeac4: xor r9, rbx
    r9 = t163;

    // 0x140bfeac7: imul r9, r10
    r9 = t164;

    // 0x140bfeacb: xor rax, r15
    rax = t165;

    // 0x140bfeace: imul rax, r14
    rax = t166;

    // 0x140bfead2: movzx ecx, dil
    rcx = t167;

    // 0x140bfead6: and ecx, r8d
    rcx = t168;

    // 0x140bfeae0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5581;

    // 0x140bfeae4: imul rsi, rcx
    rsi = t169;

    // 0x140bfeaec: mov r10, rsi
    r10 = v6033;

    // 0x140bfeaef: neg r10
    r10 = t170;

    // 0x140bfeaf9: sub r12, rsi
    r12 = t171;

    // 0x140bfeb0d: add rsi, r12
    rsi = t172;

    // 0x140bfeb10: imul rsi, qword ptr [rbp - 0x68]
    rsi = v6090;

    // 0x140bfeb19: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2796;

    // 0x140bfeb1d: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3259;

    // 0x140bfeb2b: sub r10, rsi
    r10 = t173;

    // 0x140bfeb38: add r12, r10
    r12 = t174;

    // 0x140bfeb3b: imul r12, rcx
    r12 = v6145;

    // 0x140bfeb3f: xor r9, rax
    r9 = t175;

    // 0x140bfeb4f: sete bl
    rbx = t176;

    // 0x140bfeb5f: mov r9, rdx
    r9 = v5948;

    // 0x140bfeb62: xor r9, rdi
    r9 = t177;

    // 0x140bfeb65: imul r9, rdi
    r9 = t178;

    // 0x140bfeb69: mov rcx, r9
    rcx = v6191;

    // 0x140bfeb6c: shr rcx, 0x3c
    rcx = t179;

    // 0x140bfeb70: mov r14, r9
    r14 = v6191;

    // 0x140bfeb73: shr r14, 0x20
    r14 = t180;

    // 0x140bfeb77: shr r14, cl
    r14 = t181;

    // 0x140bfeb7a: xor r14, r9
    r14 = t182;

    // 0x140bfeb7d: imul r14, rdi
    r14 = t183;

    // 0x140bfeb81: xor r14, rax
    r14 = t184;

    // 0x140bfeb93: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3405;

    // 0x140bfeba3: sete dil
    rdi = t185;

    // 0x140bfeba7: mov r13d, edi
    r13 = t186;

    // 0x140bfebba: mov r9, rdx
    r9 = v5948;

    // 0x140bfebbd: xor r9, rsi
    r9 = t187;

    // 0x140bfebc0: imul r9, rsi
    r9 = t188;

    // 0x140bfebc4: mov rcx, r9
    rcx = v6293;

    // 0x140bfebc7: shr rcx, 0x3c
    rcx = t189;

    // 0x140bfebcb: mov r14, r9
    r14 = v6293;

    // 0x140bfebce: shr r14, 0x20
    r14 = t190;

    // 0x140bfebd2: shr r14, cl
    r14 = t191;

    // 0x140bfebd5: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5623;

    // 0x140bfebe0: xor r14, r9
    r14 = t192;

    // 0x140bfebe3: imul r14, rsi
    r14 = t193;

    // 0x140bfebe7: and bl, r13b
    rbx = t194;

    // 0x140bfebea: and bl, r15b
    rbx = t195;

    // 0x140bfebed: xor r14, rax
    r14 = t196;

    // 0x140bfebff: sete sil
    rsi = t197;

    // 0x140bfec13: xor rdx, r11
    rdx = t198;

    // 0x140bfec16: imul rdx, r11
    rdx = t199;

    // 0x140bfec1a: mov rcx, rdx
    rcx = v6402;

    // 0x140bfec1d: shr rcx, 0x3c
    rcx = t200;

    // 0x140bfec21: mov r14, rdx
    r14 = v6402;

    // 0x140bfec24: shr r14, 0x20
    r14 = t201;

    // 0x140bfec28: shr r14, cl
    r14 = t202;

    // 0x140bfec2b: xor r14, rdx
    r14 = t203;

    // 0x140bfec2e: imul r14, r11
    r14 = t204;

    // 0x140bfec32: xor r14, rax
    r14 = t205;

    // 0x140bfec3c: movzx eax, bl
    rax = t206;

    // 0x140bfec3f: and eax, esi
    rax = t207;

    // 0x140bfec48: mov r9, r10
    r9 = v6135;

    // 0x140bfec4b: sub r9, r12
    r9 = t208;

    // 0x140bfec58: add rdx, r14
    rdx = t209;

    // 0x140bfec5b: add rdx, r9
    rdx = t210;

    // 0x140bfec5e: imul rdx, rax
    rdx = t211;

    // 0x140bfec62: lea rax, [r12 + rdx]
    rax = t212;

    // 0x140bfec6a: sub r10, rax
    r10 = t213;

    // 0x140bfec77: mov r8, qword ptr [rbp - 0x48]
    r8 = v4197;

    // 0x140bfec7b: mov r14, r8
    r14 = v6538;

    // 0x140bfec7e: xor r14, rdi
    r14 = v6536;

    // 0x140bfec85: mov rcx, r14
    rcx = v6549;

    // 0x140bfec8c: mov r15, r14
    r15 = v6549;

    // 0x140bfeca0: add rax, r10
    rax = t214;

    // 0x140bfecb4: mov r10, r8
    r10 = v6538;

    // 0x140bfecb7: xor r10, rdi
    r10 = v6599;

    // 0x140bfecbe: mov rcx, r10
    rcx = v6610;

    // 0x140bfecc5: mov r14, r10
    r14 = v6610;

    // 0x140bfecd6: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4162;

    // 0x140bfed0e: mov r10, r8
    r10 = v6538;

    // 0x140bfed11: xor r10, rdi
    r10 = v6704;

    // 0x140bfed18: mov rcx, r10
    rcx = v6715;

    // 0x140bfed1f: mov r14, r10
    r14 = v6715;

    // 0x140bfed33: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5336;

    // 0x140bfed37: mov r11, qword ptr [rbp - 0x78]
    r11 = v5451;

    // 0x140bfed66: mov r10, r8
    r10 = v6538;

    // 0x140bfed69: xor r10, rdi
    r10 = v6798;

    // 0x140bfed70: mov rcx, r10
    rcx = v6809;

    // 0x140bfed77: mov r11, r10
    r11 = v6809;

    // 0x140bfedaa: xor r8, rsi
    r8 = v6882;

    // 0x140bfedb1: mov rcx, r8
    rcx = v6891;

    // 0x140bfedb8: mov r10, r8
    r10 = v6891;

    // 0x140bfedcc: add r10, r9
    r10 = t215;

    // 0x140bfedcf: sub r10, rdx
    r10 = t216;

    // 0x140bfedd2: sub r10, rax
    r10 = v6946;

    // 0x140bfeddf: add rsi, r10
    rsi = t217;

    // 0x140bfedef: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4742;

    // 0x140bfedf6: xor r10, r9
    r10 = t218;

    // 0x140bfedf9: imul r10, r9
    r10 = t219;

    // 0x140bfedfd: mov rcx, r10
    rcx = v6990;

    // 0x140bfee00: shr rcx, 0x3c
    rcx = t220;

    // 0x140bfee04: mov r8, r10
    r8 = v6990;

    // 0x140bfee07: shr r8, 0x20
    r8 = t221;

    // 0x140bfee0b: shr r8, cl
    r8 = t222;

    // 0x140bfee11: xor r8, r10
    r8 = t223;

    // 0x140bfee14: imul r8, r9
    r8 = t224;

    // 0x140bfee18: xor r8, qword ptr [rbp - 0x88]
    r8 = t225;

    // 0x140bfee1f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6033;

    // 0x140bfee23: sub r8, rdi
    r8 = t226;

    // 0x140bfee2a: mov r10, qword ptr [rbp - 0x30]
    r10 = v6098;

    // 0x140bfee2e: add r12, r10
    r12 = t227;

    // 0x140bfee31: mov rcx, r8
    rcx = v7046;

    // 0x140bfee34: sub rcx, r12
    rcx = t228;

    // 0x140bfee37: sub rcx, rdx
    rcx = t229;

    // 0x140bfee42: sub rcx, rax
    rcx = v7085;

    // 0x140bfee45: sub rcx, rsi
    rcx = v7108;

    // 0x140bfee52: add rdx, rcx
    rdx = t230;

    // 0x140bfee55: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3392;

    // 0x140bfee5c: add rdi, rcx
    rdi = t231;

    // 0x140bfee66: mov rcx, r10
    rcx = v7065;

    // 0x140bfee69: add rcx, rdi
    rcx = t232;

    // 0x140bfee6c: add rcx, qword ptr [rbp - 0x70]
    rcx = t233;

    // 0x140bfee70: add rcx, rax
    rcx = v7165;

    // 0x140bfee73: add rcx, rsi
    rcx = v7173;

    // 0x140bfee76: mov rax, qword ptr [rbp - 0xa8]
    rax = v5123;

    // 0x140bfee83: mov rdi, rax
    rdi = v7191;

    // 0x140bfee8d: add rcx, rdx
    rcx = v7181;

    // 0x140bfee9e: mov r8, qword ptr [rbp - 0x50]
    r8 = v3405;

    // 0x140bfeea2: imul rax, r8
    rax = t234;

    // 0x140bfeeb0: add rax, rcx
    rax = t235;

    // 0x140bfeeb3: mov rbx, qword ptr [rbp - 0x138]
    rbx = v6013;

    // 0x140bfeeba: imul rax, rbx
    rax = t236;

    // 0x140bfeebe: sub r8, rax
    r8 = t237;

    // 0x140bfeec1: add r8, rcx
    r8 = t238;

    // 0x140bfeece: mov r15, qword ptr [rbp - 0x40]
    r15 = v2796;

    // 0x140bfeee2: mov rdx, r8
    rdx = v7266;

    // 0x140bfeee5: mov r10, qword ptr [rbp - 0x68]
    r10 = v3186;

    // 0x140bfeee9: imul rdx, r10
    rdx = v7295;

    // 0x140bfeeed: add rax, rdx
    rax = t239;

    // 0x140bfeef0: or r13, rdi
    r13 = v7202;

    // 0x140bfeefd: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3297;

    // 0x140bfef09: add rsi, rdi
    rsi = v7320;

    // 0x140bfef20: mov rsi, rdi
    rsi = v7320;

    // 0x140bfef23: sub rsi, rax
    rsi = t240;

    // 0x140bfef26: add rcx, rsi
    rcx = t241;

    // 0x140bfef29: mov rsi, r8
    rsi = v7266;

    // 0x140bfef2c: sub rsi, rdx
    rsi = t242;

    // 0x140bfef2f: mov r8, qword ptr [rbp - 0x38]
    r8 = v6117;

    // 0x140bfef33: imul rcx, r8
    rcx = v7376;

    // 0x140bfef37: mov r14, qword ptr [rbp - 0xa0]
    r14 = v6465;

    // 0x140bfef3e: mov rdx, r14
    rdx = v7400;

    // 0x140bfef41: mov r12, qword ptr [rbp - 0x28]
    r12 = v6661;

    // 0x140bfef45: or rdx, r12
    rdx = v7402;

    // 0x140bfef48: sub rsi, rcx
    rsi = t243;

    // 0x140bfef4b: imul rsi, rdx
    rsi = t244;

    // 0x140bfef5c: sub rdx, rax
    rdx = t245;

    // 0x140bfef5f: sub rdx, rcx
    rdx = t246;

    // 0x140bfef62: sub rdx, rsi
    rdx = t247;

    // 0x140bfef65: mov rdi, rsi
    rdi = v7421;

    // 0x140bfef72: add rsi, rdx
    rsi = t248;

    // 0x140bfef75: add rcx, rax
    rcx = t249;

    // 0x140bfef78: add rcx, rdi
    rcx = t250;

    // 0x140bfef85: add rax, rcx
    rax = t251;

    // 0x140bfef8c: add rax, rsi
    rax = v7488;

    // 0x140bfef93: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3418;

    // 0x140bfef9a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3855;

    // 0x140bfef9e: sub rcx, rdx
    rcx = t252;

    // 0x140bfefab: add rax, rcx
    rax = t253;

    // 0x140bfefb9: or rcx, qword ptr [rbp - 0x98]
    rcx = v3229;

    // 0x140bfefc4: mov rsi, r12
    rsi = v7404;

    // 0x140bfefc7: or rcx, r12
    rcx = v7404;

    // 0x140bfefca: or rcx, r14
    rcx = v7400;

    // 0x140bfefcd: or rcx, r13
    rcx = v7581;

    // 0x140bfefd0: mov r12, r13
    r12 = v7311;

    // 0x140bfefd7: imul rcx, rax
    rcx = t254;

    // 0x140bfefe8: add rax, rcx
    rax = v7608;

    // 0x140bfeff2: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2813;

    // 0x140bfeff9: mov r11, qword ptr [rbp - 0x60]
    r11 = v3431;

    // 0x140bfeffd: sub r11, rdx
    r11 = v7643;

    // 0x140bff000: or r8, rsi
    r8 = v7394;

    // 0x140bff007: mov rcx, r10
    rcx = v7297;

    // 0x140bff00a: mov rax, r10
    rax = v7297;

    // 0x140bff00d: or rax, r8
    rax = v7673;

    // 0x140bff010: mov r14, rax
    r14 = v7675;

    // 0x140bff021: mov rax, qword ptr [rbp - 0x100]
    rax = v3457;

    // 0x140bff028: mov rsi, rax
    rsi = v7697;

    // 0x140bff041: mov rax, qword ptr [rbp - 0x18]
    rax = v3470;

    // 0x140bff045: imul r13, rax
    r13 = t255;

    // 0x140bff049: add r13, r10
    r13 = t256;

    // 0x140bff056: add r13, rdi
    r13 = t257;

    // 0x140bff059: mov r8, rbx
    r8 = v7252;

    // 0x140bff05c: imul r13, rbx
    r13 = t258;

    // 0x140bff08b: mov rdx, r8
    rdx = v7746;

    // 0x140bff08e: imul rsi, r8
    rsi = t259;

    // 0x140bff092: or rdx, r14
    rdx = t260;

    // 0x140bff095: mov r14, qword ptr [rbp - 0xa0]
    r14 = v6465;

    // 0x140bff09c: or rdx, r14
    rdx = t261;

    // 0x140bff09f: or rdx, r12
    rdx = v7800;

    // 0x140bff0a2: imul rdx, r11
    rdx = t262;

    // 0x140bff0ad: sub r10, r13
    r10 = t263;

    // 0x140bff0b0: add rax, r10
    rax = t264;

    // 0x140bff0b7: lea r8, [rax + rdi]
    r8 = t265;

    // 0x140bff0bb: imul r8, rcx
    r8 = v7856;

    // 0x140bff0bf: add r9, r10
    r9 = t266;

    // 0x140bff0c2: sub r9, r8
    r9 = t267;

    // 0x140bff0c8: mov r11, r15
    r11 = v7276;

    // 0x140bff0d1: mov r15, qword ptr [rbp - 0x158]
    r15 = v4291;

    // 0x140bff0d8: mov r12d, r15d
    r12 = t268;

    // 0x140bff0db: shl r12d, cl
    r12 = t269;

    // 0x140bff0e8: add rax, r9
    rax = t270;

    // 0x140bff0eb: xor r12d, r15d
    r12 = t271;

    // 0x140bff0f7: mov r9d, r12d
    r9 = t271;

    // 0x140bff0fa: shr r9d, cl
    r9 = t272;

    // 0x140bff0fd: xor r9d, r12d
    r9 = t273;

    // 0x140bff109: mov r12d, r9d
    r12 = t273;

    // 0x140bff10c: shl r12d, cl
    r12 = t274;

    // 0x140bff10f: xor r12d, r9d
    r12 = t275;

    // 0x140bff112: not r12d
    r12 = t276;

    // 0x140bff11f: imul rcx, r12
    rcx = t277;

    // 0x140bff123: sub rdi, r8
    rdi = t278;

    // 0x140bff126: mov r9, qword ptr [rbp - 0x18]
    r9 = v7837;

    // 0x140bff12a: add r9, rdi
    r9 = t279;

    // 0x140bff12d: add rdi, r10
    rdi = t280;

    // 0x140bff130: add r13, qword ptr [rbp - 0x20]
    r13 = t281;

    // 0x140bff134: add r13, r8
    r13 = t282;

    // 0x140bff137: imul rax, qword ptr [rbp - 0x38]
    rax = v7912;

    // 0x140bff13c: sub r9, rax
    r9 = t283;

    // 0x140bff13f: sub rdi, rax
    rdi = t284;

    // 0x140bff142: add r13, rax
    r13 = t285;

    // 0x140bff145: imul r9, r14
    r9 = t286;

    // 0x140bff149: add rcx, rdi
    rcx = t287;

    // 0x140bff14c: sub rcx, r9
    rcx = t288;

    // 0x140bff14f: add rdi, r15
    rdi = t289;

    // 0x140bff152: sub rdi, r9
    rdi = t290;

    // 0x140bff155: add r13, r9
    r13 = t291;

    // 0x140bff15d: sub rdi, rcx
    rdi = v8105;

    // 0x140bff160: add r13, rcx
    r13 = v8113;

    // 0x140bff16d: add rax, r13
    rax = t292;

    // 0x140bff175: add rax, rdi
    rax = v8143;

    // 0x140bff17c: add rsi, rbx
    rsi = t293;

    // 0x140bff17f: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2813;

    // 0x140bff186: mov rax, rbx
    rax = v8182;

    // 0x140bff189: sub rax, rsi
    rax = t294;

    // 0x140bff196: add rax, rcx
    rax = t295;

    // 0x140bff199: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7675;

    // 0x140bff19d: or rcx, r14
    rcx = t296;

    // 0x140bff1a0: imul rax, rcx
    rax = t297;

    // 0x140bff1a4: add rax, rsi
    rax = t298;

    // 0x140bff1b4: sub rcx, rax
    rcx = t299;

    // 0x140bff1c1: add rdx, rcx
    rdx = t300;

    // 0x140bff1c4: mov rdi, qword ptr [rbp - 0x78]
    rdi = v7019;

    // 0x140bff1cc: add rdx, rax
    rdx = v8217;

    // 0x140bff1d9: sub rax, rdx
    rax = t301;

    // 0x140bff1e6: add rsi, rdx
    rsi = t302;

    // 0x140bff1f3: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4742;

    // 0x140bff1fa: mov r9, r11
    r9 = v8288;

    // 0x140bff1fd: xor r9, r8
    r9 = t303;

    // 0x140bff200: imul r9, r8
    r9 = t304;

    // 0x140bff204: mov rcx, r9
    rcx = v8299;

    // 0x140bff207: shr rcx, 0x3c
    rcx = t305;

    // 0x140bff20b: mov r10, r9
    r10 = v8299;

    // 0x140bff20e: shr r10, 0x20
    r10 = t306;

    // 0x140bff212: shr r10, cl
    r10 = t307;

    // 0x140bff21f: xor r11, rdx
    r11 = t308;

    // 0x140bff222: imul r11, rdx
    r11 = t309;

    // 0x140bff226: mov rcx, r11
    rcx = v8337;

    // 0x140bff229: shr rcx, 0x3c
    rcx = t310;

    // 0x140bff22d: mov r14, r11
    r14 = v8337;

    // 0x140bff230: shr r14, 0x20
    r14 = t311;

    // 0x140bff234: shr r14, cl
    r14 = t312;

    // 0x140bff237: xor r9d, r10d
    r9 = t313;

    // 0x140bff23a: imul r8d, r9d
    r8 = t314;

    // 0x140bff23e: xor r11d, r14d
    r11 = t315;

    // 0x140bff241: imul edx, r11d
    rdx = t316;

    // 0x140bff245: xor edx, r8d
    rdx = t317;

    // 0x140bff248: xor dl, 0x55
    rdx = t318;

    // 0x140bff24b: lea ecx, [rdx + 0x76]
    rcx = t319;

    // 0x140bff24e: mov r8d, r15d
    r8 = t320;

    // 0x140bff251: shl r8d, cl
    r8 = t321;

    // 0x140bff254: xor r8d, r15d
    r8 = t322;

    // 0x140bff257: mov r13, qword ptr [rbp - 0xa8]
    r13 = v7191;

    // 0x140bff262: add dl, 0x70
    rdx = t323;

    // 0x140bff265: mov r9d, r8d
    r9 = t322;

    // 0x140bff268: mov ecx, edx
    rcx = t324;

    // 0x140bff26a: shr r9d, cl
    r9 = t325;

    // 0x140bff26d: add rsi, rax
    rsi = v8278;

    // 0x140bff270: xor r9d, r8d
    r9 = t326;

    // 0x140bff27d: imul rax, r9
    rax = t327;

    // 0x140bff281: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3483;

    // 0x140bff288: sub r9, rcx
    r9 = v8465;

    // 0x140bff28b: mov r15, rdi
    r15 = v8252;

    // 0x140bff292: sub rax, rcx
    rax = v8474;

    // 0x140bff295: add rcx, r9
    rcx = v8490;

    // 0x140bff298: sub rax, r9
    rax = v8494;

    // 0x140bff29f: add rax, rcx
    rax = v8502;

    // 0x140bff2ac: imul rdx, r8
    rdx = t328;

    // 0x140bff2b0: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3496;

    // 0x140bff2b7: sub r8, rcx
    r8 = v8422;

    // 0x140bff2be: sub rdx, rcx
    rdx = v8532;

    // 0x140bff2c5: sub rdx, r8
    rdx = v8550;

    // 0x140bff2d2: mov r11, rbx
    r11 = v8182;

    // 0x140bff2d5: xor r11, r10
    r11 = v8568;

    // 0x140bff2dc: mov rcx, r11
    rcx = v8579;

    // 0x140bff2e3: mov r8, r11
    r8 = v8579;

    // 0x140bff2f1: add rdx, r9
    rdx = v8558;

    // 0x140bff2fb: mov r11, rbx
    r11 = v8182;

    // 0x140bff2fe: mov r14, qword ptr [rbp - 0x90]
    r14 = v7814;

    // 0x140bff305: add r14, rbx
    r14 = v8633;

    // 0x140bff312: xor r11, r9
    r11 = v8643;

    // 0x140bff319: mov rcx, r11
    rcx = v8652;

    // 0x140bff320: mov r10, r11
    r10 = v8652;

    // 0x140bff36a: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3057;

    // 0x140bff371: or rcx, qword ptr [rbp - 0x1a8]
    rcx = v2942;

    // 0x140bff378: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3522;

    // 0x140bff37f: add rdi, r11
    rdi = v8739;

    // 0x140bff385: or rcx, qword ptr [rbp - 0x198]
    rcx = v3155;

    // 0x140bff396: mov r8, qword ptr [rbp - 0x30]
    r8 = v7215;

    // 0x140bff39a: lea r8, [rcx + r8 + 0x1333]
    r8 = t329;

    // 0x140bff3a6: mov r12, qword ptr [rbp - 0x168]
    r12 = v2673;

    // 0x140bff3b1: mov rbx, qword ptr [rbp - 0x80]
    rbx = v7500;

    // 0x140bff3ba: mov rbx, qword ptr [rbp - 0x98]
    rbx = v7622;

    // 0x140bff3cb: mov rbx, qword ptr [rbp - 0x50]
    rbx = v7330;

    // 0x140bff3d7: mov r8, qword ptr [rbp - 0x20]
    r8 = v8155;

    // 0x140bff3ff: or r9, qword ptr [rbp - 0x60]
    r9 = v7653;

    // 0x140bff403: mov r8, qword ptr [rbp - 0xa0]
    r8 = v6465;

    // 0x140bff40a: or r9, r8
    r9 = t330;

    // 0x140bff40d: imul r9, rdi
    r9 = t331;

    // 0x140bff411: add r11, qword ptr [rbp - 0xf8]
    r11 = v5623;

    // 0x140bff418: sub r11, r9
    r11 = t332;

    // 0x140bff41b: add r9, r10
    r9 = t333;

    // 0x140bff428: add rax, r9
    rax = t334;

    // 0x140bff42b: mov r14, qword ptr [rbp - 0x10]
    r14 = v7311;

    // 0x140bff433: add rax, r11
    rax = v8937;

    // 0x140bff43e: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3548;

    // 0x140bff456: mov r9, qword ptr [rbp - 0x188]
    r9 = v3535;

    // 0x140bff470: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2796;

    // 0x140bff477: mov r10, qword ptr [rbp - 0x160]
    r10 = v5088;

    // 0x140bff47e: mov rax, qword ptr [rbp - 0xb8]
    rax = v4162;

    // 0x140bff48a: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3259;

    // 0x140bff495: mov eax, dword ptr [rbp - 0xd4]
    rax = t335;

    // 0x140bff49b: and al, byte ptr [rbp - 2]
    rax = t336;

    // 0x140bff49e: movzx eax, al
    rax = t337;

    // 0x140bff4a1: mov ebx, dword ptr [rbp - 0xd8]
    rbx = t338;

    // 0x140bff4a7: and ebx, eax
    rbx = t339;

    // 0x140bff4a9: or ebx, esi
    rbx = t340;

    // 0x140bff4bf: or esi, ebx
    rsi = t341;

    // 0x140bff4c1: mov eax, dword ptr [rbp - 0xcc]
    rax = t342;

    // 0x140bff4c7: and al, byte ptr [rbp - 1]
    rax = t343;

    // 0x140bff4ca: and al, dil
    rax = t344;

    // 0x140bff4cd: movzx eax, al
    rax = t345;

    // 0x140bff4d0: mov edi, dword ptr [rbp - 0xd0]
    rdi = t346;

    // 0x140bff4d6: and edi, eax
    rdi = t347;

    // 0x140bff4d8: or edi, esi
    rdi = t348;

    // 0x140bff4da: mov rax, r10
    rax = v9023;

    // 0x140bff4e3: or eax, edi
    rax = t348;

    // 0x140bff4e5: or eax, r15d
    rax = t348;

    // 0x140bff4ec: mul rdx
    rax = t349;
    rdx = t350;

    // 0x140bff4ef: add rdx, r9
    rdx = v9182;

    // 0x140bff4f2: add rax, qword ptr [rbp - 0x1b0]
    rax = t351;

    // 0x140bff4f9: adc rdx, qword ptr [rbp - 0x1b8]
    rdx = t352;

    // 0x140bff510: mov rax, qword ptr [rbp - 0x110]
    rax = v3561;

    // 0x140bff517: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3509;

    // 0x140bff51e: sub rax, rdi
    rax = t353;

    // 0x140bff521: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7554;

    // 0x140bff525: or rdx, r8
    rdx = v8898;

    // 0x140bff528: imul rdx, rax
    rdx = t354;

    // 0x140bff52c: sub rax, rdx
    rax = t355;

    // 0x140bff52f: mov r9, rdx
    r9 = v9253;

    // 0x140bff532: mov rdx, rax
    rdx = v9257;

    // 0x140bff53f: add rax, rdx
    rax = t356;

    // 0x140bff542: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4742;

    // 0x140bff549: sub rsi, rdi
    rsi = t357;

    // 0x140bff54c: lea rdx, [r9 + rdi]
    rdx = t358;

    // 0x140bff550: sub rsi, r9
    rsi = t359;

    // 0x140bff553: mov r11, qword ptr [rbp - 0x28]
    r11 = v6661;

    // 0x140bff55b: add rdx, rax
    rdx = v9289;

    // 0x140bff55e: sub rsi, rax
    rsi = v9291;

    // 0x140bff565: add rsi, rdx
    rsi = v9305;

    // 0x140bff57a: add rdx, qword ptr [rbp - 0x150]
    rdx = t360;

    // 0x140bff581: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3186;

    // 0x140bff585: imul rdx, rdi
    rdx = v9346;

    // 0x140bff589: mov rax, qword ptr [rbp - 0x148]
    rax = v6050;

    // 0x140bff590: sub rax, rdx
    rax = t361;

    // 0x140bff593: mov rsi, rax
    rsi = v9362;

    // 0x140bff596: mov r10, rax
    r10 = v9362;

    // 0x140bff599: mov r9, qword ptr [rbp - 0x118]
    r9 = v3392;

    // 0x140bff5a0: sub rsi, r9
    rsi = t362;

    // 0x140bff5ad: add rax, rsi
    rax = t363;

    // 0x140bff5b0: imul rax, r8
    rax = t364;

    // 0x140bff5b4: sub r10, rax
    r10 = t365;

    // 0x140bff5c1: add rsi, r10
    rsi = t366;

    // 0x140bff5c4: add rax, rdx
    rax = t367;

    // 0x140bff5cb: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7046;

    // 0x140bff5cf: sub rdx, rax
    rdx = t368;

    // 0x140bff5d2: sub rdx, rsi
    rdx = v9430;

    // 0x140bff5d5: mov r10, rdx
    r10 = v9438;

    // 0x140bff5e2: add rdx, r10
    rdx = t369;

    // 0x140bff5e5: add rax, qword ptr [rbp - 0x88]
    rax = t370;

    // 0x140bff5ec: add rax, rsi
    rax = v9458;

    // 0x140bff5f9: add rsi, rax
    rsi = t371;

    // 0x140bff600: add rsi, rdx
    rsi = v9476;

    // 0x140bff618: add rax, qword ptr [rbp - 0x140]
    rax = t372;

    // 0x140bff631: imul rax, rdi
    rax = v9536;

    // 0x140bff63f: imul rsi, rdi
    rsi = v9542;

    // 0x140bff650: imul rdx, qword ptr [rbp - 0x38]
    rdx = v9550;

    // 0x140bff665: imul rdi, r8
    rdi = t373;

    // 0x140bff669: sub rsi, rdi
    rsi = t374;

    // 0x140bff66c: add rcx, rsi
    rcx = t375;

    // 0x140bff673: sub rsi, rcx
    rsi = v9584;

    // 0x140bff680: add r9, rsi
    r9 = t376;

    // 0x140bff687: sub rsi, r9
    rsi = v9604;

    // 0x140bff694: add r10, rsi
    r10 = t377;

    // 0x140bff6a5: add rax, rdi
    rax = t378;

    // 0x140bff6a8: add rax, rcx
    rax = v9664;

    // 0x140bff6ab: add rax, r9
    rax = v9672;

    // 0x140bff6ae: add rax, r10
    rax = v9680;

    // 0x140bff6bb: add rcx, rax
    rcx = t379;

    // 0x140bff6be: add rcx, qword ptr [rbp - 0x18]
    rcx = t380;

    // 0x140bff6c9: pop rbp
    rbp = v2057;

    // 0x14047f7e4: mov rsp, r12
    rsp = v8780;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8793;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8806;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8635;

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
    r9 = v8843;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8456;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8522;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8612;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8951;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t381;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9325;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14047f7f4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t382;
    *(uint8_t*)0x7fff001fee4e = t383;
    *(uint8_t*)0x7fff001fee4d = t384;
    *(uint8_t*)0x7fff001fee4c = t385;
    *(uint8_t*)0x7fff001fee4b = t386;
    *(uint8_t*)0x7fff001fee4a = t387;
    *(uint8_t*)0x7fff001fee49 = t388;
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
    *(uint8_t*)0x7fff001fee77 = t389;
    *(uint8_t*)0x7fff001fee76 = t390;
    *(uint8_t*)0x7fff001fee75 = t391;
    *(uint8_t*)0x7fff001fee74 = t392;
    *(uint8_t*)0x7fff001fee73 = t393;
    *(uint8_t*)0x7fff001fee72 = t394;
    *(uint8_t*)0x7fff001fee71 = t395;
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
    *(uint8_t*)0x7fff001fee97 = t396;
    *(uint8_t*)0x7fff001fee96 = t397;
    *(uint8_t*)0x7fff001fee95 = t398;
    *(uint8_t*)0x7fff001fee94 = t399;
    *(uint8_t*)0x7fff001fee93 = t400;
    *(uint8_t*)0x7fff001fee92 = t401;
    *(uint8_t*)0x7fff001fee91 = t402;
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
    *(uint8_t*)0x7fff001feecf = t403;
    *(uint8_t*)0x7fff001feece = t404;
    *(uint8_t*)0x7fff001feecd = t405;
    *(uint8_t*)0x7fff001feecc = t406;
    *(uint8_t*)0x7fff001feecb = t407;
    *(uint8_t*)0x7fff001feeca = t408;
    *(uint8_t*)0x7fff001feec9 = t409;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t410;
    *(uint8_t*)0x7fff001fee26 = t411;
    *(uint8_t*)0x7fff001fee25 = t412;
    *(uint8_t*)0x7fff001fee24 = t413;
    *(uint8_t*)0x7fff001fee23 = t414;
    *(uint8_t*)0x7fff001fee22 = t415;
    *(uint8_t*)0x7fff001fee21 = t416;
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
    *(uint8_t*)0x7fff001fef2f = t417;
    *(uint8_t*)0x7fff001fef2e = t418;
    *(uint8_t*)0x7fff001fef2d = t419;
    *(uint8_t*)0x7fff001fef2c = t420;
    *(uint8_t*)0x7fff001fef2b = t421;
    *(uint8_t*)0x7fff001fef2a = t422;
    *(uint8_t*)0x7fff001fef29 = t423;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t424;
    *(uint8_t*)0x7fff001fef3e = t425;
    *(uint8_t*)0x7fff001fef3d = t426;
    *(uint8_t*)0x7fff001fef3c = t427;
    *(uint8_t*)0x7fff001fef3b = t428;
    *(uint8_t*)0x7fff001fef3a = t429;
    *(uint8_t*)0x7fff001fef39 = t430;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t431;
    *(uint8_t*)0x7fff001fef46 = t432;
    *(uint8_t*)0x7fff001fef45 = t433;
    *(uint8_t*)0x7fff001fef44 = t434;
    *(uint8_t*)0x7fff001fef43 = t435;
    *(uint8_t*)0x7fff001fef42 = t436;
    *(uint8_t*)0x7fff001fef41 = t437;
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
    *(uint8_t*)0x7fff001fef67 = t438;
    *(uint8_t*)0x7fff001fef66 = t439;
    *(uint8_t*)0x7fff001fef65 = t440;
    *(uint8_t*)0x7fff001fef64 = t441;
    *(uint8_t*)0x7fff001fef63 = t442;
    *(uint8_t*)0x7fff001fef62 = t443;
    *(uint8_t*)0x7fff001fef61 = t444;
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
    *(uint8_t*)0x7fff001fef97 = t445;
    *(uint8_t*)0x7fff001fef96 = t446;
    *(uint8_t*)0x7fff001fef95 = t447;
    *(uint8_t*)0x7fff001fef94 = t448;
    *(uint8_t*)0x7fff001fef93 = t449;
    *(uint8_t*)0x7fff001fef92 = t450;
    *(uint8_t*)0x7fff001fef91 = t451;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t452;
    *(uint8_t*)0x7fff001fef9e = t453;
    *(uint8_t*)0x7fff001fef9d = t454;
    *(uint8_t*)0x7fff001fef9c = t455;
    *(uint8_t*)0x7fff001fef9b = t456;
    *(uint8_t*)0x7fff001fef9a = t457;
    *(uint8_t*)0x7fff001fef99 = t458;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t459;
    *(uint8_t*)0x7fff001fefb6 = t460;
    *(uint8_t*)0x7fff001fefb5 = t461;
    *(uint8_t*)0x7fff001fefb4 = t462;
    *(uint8_t*)0x7fff001fefb3 = t463;
    *(uint8_t*)0x7fff001fefb2 = t464;
    *(uint8_t*)0x7fff001fefb1 = t465;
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

    // 0x14038e055: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a9f4ab: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a9f4bc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140bfe06e: push rbp
    *(uint8_t*)0x7fff001fee37 = t438;
    *(uint8_t*)0x7fff001fee36 = t439;
    *(uint8_t*)0x7fff001fee35 = t440;
    *(uint8_t*)0x7fff001fee34 = t441;
    *(uint8_t*)0x7fff001fee33 = t442;
    *(uint8_t*)0x7fff001fee32 = t443;
    *(uint8_t*)0x7fff001fee31 = t444;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140bfe123: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v2942;

    // 0x140bfe12d: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x140bfe13d: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2813;

    // 0x140bfe169: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v2938;

    // 0x140bfe17c: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3057;

    // 0x140bfe189: mov dword ptr [rbp - 0xe4], ecx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint32_t*)0x7fff001fed4c = 0x1;

    // 0x140bfe1d0: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3155;

    // 0x140bfe1e0: mov dword ptr [rbp - 0xe0], esi
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = 0x1;
    *(uint32_t*)0x7fff001fed50 = 0x1;

    // 0x140bfe1f6: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3186;

    // 0x140bfe207: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x10449797fce31c87;

    // 0x140bfe20e: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v3229;

    // 0x140bfe222: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x10449797fce31c88;

    // 0x140bfe259: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = 0x45;
    *(uint8_t*)0x7fff001feca6 = 0x7f;
    *(uint8_t*)0x7fff001feca5 = 0x80;
    *(uint8_t*)0x7fff001feca4 = 0x75;
    *(uint8_t*)0x7fff001feca3 = 0x66;
    *(uint8_t*)0x7fff001feca2 = 0x5c;
    *(uint8_t*)0x7fff001feca1 = 0x20;
    *(uint64_t*)0x7fff001feca0 = v3321;

    // 0x140bfe26f: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0xa9;
    *(uint8_t*)0x7fff001fec86 = 0xb2;
    *(uint8_t*)0x7fff001fec85 = 0x68;
    *(uint8_t*)0x7fff001fec84 = 0xe3;
    *(uint8_t*)0x7fff001fec83 = 0xe1;
    *(uint8_t*)0x7fff001fec82 = 0xd7;
    *(uint8_t*)0x7fff001fec81 = 0x70;
    *(uint64_t*)0x7fff001fec80 = v3348;

    // 0x140bfe27a: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0xff;
    *(uint8_t*)0x7fff001fec7e = 0xff;
    *(uint8_t*)0x7fff001fec7d = 0xff;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint8_t*)0x7fff001fec7b = 0xff;
    *(uint8_t*)0x7fff001fec7a = 0xff;
    *(uint8_t*)0x7fff001fec79 = 0xff;
    *(uint64_t*)0x7fff001fec78 = v3367;

    // 0x140bfe293: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x69;
    *(uint8_t*)0x7fff001fed1e = 0x1c;
    *(uint8_t*)0x7fff001fed1d = 0x36;
    *(uint8_t*)0x7fff001fed1c = 0x27;
    *(uint8_t*)0x7fff001fed1b = 0x22;
    *(uint8_t*)0x7fff001fed1a = 0x98;
    *(uint8_t*)0x7fff001fed19 = 0xac;
    *(uint64_t*)0x7fff001fed18 = v3392;

    // 0x140bfe29f: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t466;
    *(uint8_t*)0x7fff001fede6 = t467;
    *(uint8_t*)0x7fff001fede5 = t468;
    *(uint8_t*)0x7fff001fede4 = t469;
    *(uint8_t*)0x7fff001fede3 = t470;
    *(uint8_t*)0x7fff001fede2 = t471;
    *(uint8_t*)0x7fff001fede1 = t472;
    *(uint64_t*)0x7fff001fede0 = v3405;

    // 0x140bfe2a8: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t473;
    *(uint8_t*)0x7fff001feda6 = t474;
    *(uint8_t*)0x7fff001feda5 = t475;
    *(uint8_t*)0x7fff001feda4 = t476;
    *(uint8_t*)0x7fff001feda3 = t477;
    *(uint8_t*)0x7fff001feda2 = t478;
    *(uint8_t*)0x7fff001feda1 = t479;
    *(uint64_t*)0x7fff001feda0 = v3418;

    // 0x140bfe2b4: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t480;
    *(uint8_t*)0x7fff001fedd6 = t481;
    *(uint8_t*)0x7fff001fedd5 = t482;
    *(uint8_t*)0x7fff001fedd4 = t483;
    *(uint8_t*)0x7fff001fedd3 = t484;
    *(uint8_t*)0x7fff001fedd2 = t485;
    *(uint8_t*)0x7fff001fedd1 = t486;
    *(uint64_t*)0x7fff001fedd0 = v3431;

    // 0x140bfe2c0: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t487;
    *(uint8_t*)0x7fff001fee06 = t488;
    *(uint8_t*)0x7fff001fee05 = t489;
    *(uint8_t*)0x7fff001fee04 = t490;
    *(uint8_t*)0x7fff001fee03 = t491;
    *(uint8_t*)0x7fff001fee02 = t492;
    *(uint8_t*)0x7fff001fee01 = t493;
    *(uint64_t*)0x7fff001fee00 = v3444;

    // 0x140bfe2cc: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v3457;

    // 0x140bfe2db: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t494;
    *(uint8_t*)0x7fff001fee1e = t495;
    *(uint8_t*)0x7fff001fee1d = t496;
    *(uint8_t*)0x7fff001fee1c = t497;
    *(uint8_t*)0x7fff001fee1b = t498;
    *(uint8_t*)0x7fff001fee1a = t499;
    *(uint8_t*)0x7fff001fee19 = t500;
    *(uint64_t*)0x7fff001fee18 = v3470;

    // 0x140bfe2e7: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3483;

    // 0x140bfe2f6: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3496;

    // 0x140bfe305: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t501;
    *(uint8_t*)0x7fff001fed2e = t502;
    *(uint8_t*)0x7fff001fed2d = t503;
    *(uint8_t*)0x7fff001fed2c = t504;
    *(uint8_t*)0x7fff001fed2b = t505;
    *(uint8_t*)0x7fff001fed2a = t506;
    *(uint8_t*)0x7fff001fed29 = t507;
    *(uint64_t*)0x7fff001fed28 = v3509;

    // 0x140bfe314: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t508;
    *(uint8_t*)0x7fff001fed46 = t509;
    *(uint8_t*)0x7fff001fed45 = t510;
    *(uint8_t*)0x7fff001fed44 = t511;
    *(uint8_t*)0x7fff001fed43 = t512;
    *(uint8_t*)0x7fff001fed42 = t513;
    *(uint8_t*)0x7fff001fed41 = t514;
    *(uint64_t*)0x7fff001fed40 = v3522;

    // 0x140bfe323: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3535;

    // 0x140bfe332: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3548;

    // 0x140bfe341: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = t515;
    *(uint8_t*)0x7fff001fed26 = t516;
    *(uint8_t*)0x7fff001fed25 = t517;
    *(uint8_t*)0x7fff001fed24 = t518;
    *(uint8_t*)0x7fff001fed23 = t519;
    *(uint8_t*)0x7fff001fed22 = t520;
    *(uint8_t*)0x7fff001fed21 = t521;
    *(uint64_t*)0x7fff001fed20 = v3561;

    // 0x140bfe352: movdqu xmmword ptr [rdx + rax], xmm0
    *(uint8_t*)0x7fff001fed0f = 0xff;
    *(uint8_t*)0x7fff001fed0e = 0xff;
    *(uint8_t*)0x7fff001fed0d = 0xff;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0xff;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint8_t*)0x7fff001fed08 = 0xff;
    *(uint128_t*)0x7fff001fed00 = 0xffffffffffffffffa9b268e3e1d770e0;

    // 0x140bfe371: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2851;

    // 0x140bfe3f9: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xf2a2f92e630e73c2;

    // 0x140bfe409: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v3297;

    // 0x140bfe434: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3855;

    // 0x140bfe45c: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3259;

    // 0x140bfe470: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v3924;

    // 0x140bfe484: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0xa4;
    *(uint8_t*)0x7fff001fedf6 = 0xb5;
    *(uint8_t*)0x7fff001fedf5 = 0x34;
    *(uint8_t*)0x7fff001fedf4 = 0x55;
    *(uint8_t*)0x7fff001fedf3 = 0x93;
    *(uint8_t*)0x7fff001fedf2 = 0xd6;
    *(uint8_t*)0x7fff001fedf1 = 0xa2;
    *(uint64_t*)0x7fff001fedf0 = v2796;

    // 0x140bfe49f: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xee;
    *(uint64_t*)0x7fff001fecc8 = v2673;

    // 0x140bfe4ff: cmp rdi, r10
    *(bytes<0>*)<sym> = t522;

    // 0x140bfe502: adc r8d, esi
    *(bytes<0>*)<sym> = t523;

    // 0x140bfe552: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4162;

    // 0x140bfe55d: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4197;

    // 0x140bfe56b: cmp r15, rdx
    *(bytes<0>*)<sym> = t524;

    // 0x140bfe56e: adc eax, esi
    *(bytes<0>*)<sym> = t525;

    // 0x140bfe58c: and edx, eax
    *(bytes<0>*)<sym> = t526;

    // 0x140bfe58e: lea r14d, [r9 + rax]
    *(bytes<0>*)<sym> = t527;

    // 0x140bfe598: sub r14d, edx
    *(bytes<0>*)<sym> = t528;

    // 0x140bfe59b: sub r14d, edx
    *(bytes<0>*)<sym> = t529;

    // 0x140bfe5ad: and ebx, esi
    *(bytes<0>*)<sym> = t530;

    // 0x140bfe5af: and r14d, esi
    *(bytes<0>*)<sym> = t531;

    // 0x140bfe5be: mov r13d, ecx
    *(bytes<0>*)<sym> = t532;

    // 0x140bfe5c4: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t533;
    *(uint8_t*)0x7fff001fecde = t534;
    *(uint8_t*)0x7fff001fecdd = t535;
    *(uint8_t*)0x7fff001fecdc = t536;
    *(uint8_t*)0x7fff001fecdb = t537;
    *(uint8_t*)0x7fff001fecda = t538;
    *(uint8_t*)0x7fff001fecd9 = t539;
    *(uint64_t*)0x7fff001fecd8 = v4291;

    // 0x140bfe5cb: shr r13d, 0xb
    *(bytes<0>*)<sym> = t540;

    // 0x140bfe5cf: add r10d, r13d
    *(bytes<0>*)<sym> = t541;

    // 0x140bfe5d5: shr r8d, 0xa
    *(bytes<0>*)<sym> = t542;

    // 0x140bfe5db: cmp r11w, bx
    *(bytes<0>*)<sym> = t543;

    // 0x140bfe5e5: cmp r14w, bx
    *(bytes<0>*)<sym> = t544;

    // 0x140bfe5ed: add r10d, ecx
    *(bytes<0>*)<sym> = t545;

    // 0x140bfe5f3: and ebx, esi
    *(bytes<0>*)<sym> = t546;

    // 0x140bfe5f5: sub r10d, r8d
    *(bytes<0>*)<sym> = t547;

    // 0x140bfe5f8: sub r10d, r11d
    *(bytes<0>*)<sym> = t548;

    // 0x140bfe5fb: and esi, r10d
    *(bytes<0>*)<sym> = t549;

    // 0x140bfe5fe: shl r10d, 0xb
    *(bytes<0>*)<sym> = t550;

    // 0x140bfe602: or r10d, r14d
    *(bytes<0>*)<sym> = t551;

    // 0x140bfe609: mov r14d, eax
    *(bytes<0>*)<sym> = t552;

    // 0x140bfe60c: shr r14d, 0x16
    *(bytes<0>*)<sym> = t553;

    // 0x140bfe610: shr edx, 0x15
    *(bytes<0>*)<sym> = t554;

    // 0x140bfe615: cmp di, bx
    *(bytes<0>*)<sym> = t555;

    // 0x140bfe61b: add r13d, ecx
    *(bytes<0>*)<sym> = t556;

    // 0x140bfe620: test r13d, 0x7ff
    *(bytes<0>*)<sym> = t557;

    // 0x140bfe62b: and edi, ecx
    *(bytes<0>*)<sym> = t558;

    // 0x140bfe62d: or edi, eax
    *(bytes<0>*)<sym> = t559;

    // 0x140bfe631: cmp si, bx
    *(bytes<0>*)<sym> = t560;

    // 0x140bfe637: add r8d, r11d
    *(bytes<0>*)<sym> = t561;

    // 0x140bfe63a: neg r8d
    *(bytes<0>*)<sym> = t562;

    // 0x140bfe63f: test r8d, 0x7ff
    *(bytes<0>*)<sym> = t563;

    // 0x140bfe649: and ecx, r11d
    *(bytes<0>*)<sym> = t564;

    // 0x140bfe64c: or ecx, eax
    *(bytes<0>*)<sym> = t565;

    // 0x140bfe64e: add ecx, edx
    *(bytes<0>*)<sym> = t566;

    // 0x140bfe650: add r14d, r9d
    *(bytes<0>*)<sym> = t567;

    // 0x140bfe653: add r14d, edi
    *(bytes<0>*)<sym> = t568;

    // 0x140bfe656: sub r14d, ecx
    *(bytes<0>*)<sym> = t569;

    // 0x140bfe659: shl r14d, 0x16
    *(bytes<0>*)<sym> = t570;

    // 0x140bfe65d: and r10d, 0x3fffff
    *(bytes<0>*)<sym> = t571;

    // 0x140bfe664: or r10d, r14d
    *(bytes<0>*)<sym> = t572;

    // 0x140bfe718: cmp rax, rcx
    *(bytes<0>*)<sym> = t573;

    // 0x140bfe71e: mov ebx, edx
    *(bytes<0>*)<sym> = t574;

    // 0x140bfe72a: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t575;
    *(uint8_t*)0x7fff001fed6e = t576;
    *(uint8_t*)0x7fff001fed6d = t577;
    *(uint8_t*)0x7fff001fed6c = t578;
    *(uint8_t*)0x7fff001fed6b = t579;
    *(uint8_t*)0x7fff001fed6a = t580;
    *(uint8_t*)0x7fff001fed69 = t581;
    *(uint64_t*)0x7fff001fed68 = v4742;

    // 0x140bfe756: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t582;
    *(uint8_t*)0x7fff001fedae = t583;
    *(uint8_t*)0x7fff001fedad = t584;
    *(uint8_t*)0x7fff001fedac = t585;
    *(uint8_t*)0x7fff001fedab = t586;
    *(uint8_t*)0x7fff001fedaa = t587;
    *(uint8_t*)0x7fff001feda9 = t588;
    *(uint64_t*)0x7fff001feda8 = v4838;

    // 0x140bfe769: cmp rsi, rax
    *(bytes<0>*)<sym> = t589;

    // 0x140bfe794: and ebx, edx
    *(bytes<0>*)<sym> = t590;

    // 0x140bfe796: mov dword ptr [rbp - 0xdc], ebx
    *(uint8_t*)0x7fff001fed57 = t591;
    *(uint8_t*)0x7fff001fed56 = t592;
    *(uint8_t*)0x7fff001fed55 = t593;
    *(uint8_t*)0x7fff001fed54 = t594;
    *(uint32_t*)0x7fff001fed54 = v5038;

    // 0x140bfe7b2: cmp rdi, rax
    *(bytes<0>*)<sym> = t595;

    // 0x140bfe7b8: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5088;

    // 0x140bfe7db: and eax, ecx
    *(bytes<0>*)<sym> = t596;

    // 0x140bfe7ee: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t597;
    *(uint8_t*)0x7fff001fed8e = t598;
    *(uint8_t*)0x7fff001fed8d = t599;
    *(uint8_t*)0x7fff001fed8c = t600;
    *(uint8_t*)0x7fff001fed8b = t601;
    *(uint8_t*)0x7fff001fed8a = t602;
    *(uint8_t*)0x7fff001fed89 = t603;
    *(uint64_t*)0x7fff001fed88 = v5123;

    // 0x140bfe88e: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v5336;

    // 0x140bfe8f5: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t604;
    *(uint8_t*)0x7fff001fedbe = t605;
    *(uint8_t*)0x7fff001fedbd = t606;
    *(uint8_t*)0x7fff001fedbc = t607;
    *(uint8_t*)0x7fff001fedbb = t608;
    *(uint8_t*)0x7fff001fedba = t609;
    *(uint8_t*)0x7fff001fedb9 = t610;
    *(uint64_t*)0x7fff001fedb8 = v5451;

    // 0x140bfe961: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t611;
    *(uint8_t*)0x7fff001fee26 = t612;
    *(uint8_t*)0x7fff001fee25 = t613;
    *(uint8_t*)0x7fff001fee24 = t614;
    *(uint8_t*)0x7fff001fee23 = t615;
    *(uint8_t*)0x7fff001fee22 = t616;
    *(uint8_t*)0x7fff001fee21 = t617;
    *(uint64_t*)0x7fff001fee20 = v5581;

    // 0x140bfe989: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t618;
    *(uint8_t*)0x7fff001fed3e = t619;
    *(uint8_t*)0x7fff001fed3d = t620;
    *(uint8_t*)0x7fff001fed3c = t621;
    *(uint8_t*)0x7fff001fed3b = t622;
    *(uint8_t*)0x7fff001fed3a = t623;
    *(uint8_t*)0x7fff001fed39 = t624;
    *(uint64_t*)0x7fff001fed38 = v5623;

    // 0x140bfe99f: cmp r14, rax
    *(bytes<0>*)<sym> = t625;

    // 0x140bfe9a5: mov r14d, ecx
    *(bytes<0>*)<sym> = t626;

    // 0x140bfe9a8: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = t627;
    *(uint32_t*)0x7fff001fed58 = t626;

    // 0x140bfe9e7: cmp rbx, rax
    *(bytes<0>*)<sym> = t628;

    // 0x140bfe9ee: mov byte ptr [rbp - 2], dil
    *(uint8_t*)0x7fff001fee2e = t629;
    *(uint8_t*)0x7fff001fee2e = t629;

    // 0x140bfea2e: cmp rbx, rax
    *(bytes<0>*)<sym> = t630;

    // 0x140bfea35: mov dword ptr [rbp - 0xd4], r8d
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = t631;
    *(uint32_t*)0x7fff001fed5c = t632;

    // 0x140bfea68: mov dword ptr [r15 + rcx], r10d
    *(uint8_t*)0x7fff001fed03 = t633;
    *(uint8_t*)0x7fff001fed02 = t634;
    *(uint8_t*)0x7fff001fed01 = t635;
    *(uint32_t*)0x7fff001fed00 = v4703;

    // 0x140bfead2: movzx ecx, dil
    *(bytes<0>*)<sym> = t636;
    *(bytes<0>*)<sym> = t637;

    // 0x140bfead6: and ecx, r8d
    *(bytes<0>*)<sym> = t638;

    // 0x140bfead9: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t639;
    *(uint8_t*)0x7fff001fecfe = t640;
    *(uint8_t*)0x7fff001fecfd = t641;
    *(uint8_t*)0x7fff001fecfc = t642;
    *(uint8_t*)0x7fff001fecfb = t643;
    *(uint8_t*)0x7fff001fecfa = t644;
    *(uint8_t*)0x7fff001fecf9 = t645;
    *(uint64_t*)0x7fff001fecf8 = v6013;

    // 0x140bfeae8: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t646;
    *(uint8_t*)0x7fff001fee26 = t647;
    *(uint8_t*)0x7fff001fee25 = t648;
    *(uint8_t*)0x7fff001fee24 = t649;
    *(uint8_t*)0x7fff001fee23 = t650;
    *(uint8_t*)0x7fff001fee22 = t651;
    *(uint8_t*)0x7fff001fee21 = t652;
    *(uint64_t*)0x7fff001fee20 = v6033;

    // 0x140bfeaf2: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t653;
    *(uint8_t*)0x7fff001fecee = t654;
    *(uint8_t*)0x7fff001feced = t655;
    *(uint8_t*)0x7fff001fecec = t656;
    *(uint8_t*)0x7fff001feceb = t657;
    *(uint8_t*)0x7fff001fecea = t658;
    *(uint8_t*)0x7fff001fece9 = t659;
    *(uint64_t*)0x7fff001fece8 = v6050;

    // 0x140bfeafc: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = t660;
    *(uint8_t*)0x7fff001fece6 = t661;
    *(uint8_t*)0x7fff001fece5 = t662;
    *(uint8_t*)0x7fff001fece4 = t663;
    *(uint8_t*)0x7fff001fece3 = t664;
    *(uint8_t*)0x7fff001fece2 = t665;
    *(uint8_t*)0x7fff001fece1 = t666;
    *(uint64_t*)0x7fff001fece0 = v6069;

    // 0x140bfeb15: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t667;
    *(uint8_t*)0x7fff001fee06 = t668;
    *(uint8_t*)0x7fff001fee05 = t669;
    *(uint8_t*)0x7fff001fee04 = t670;
    *(uint8_t*)0x7fff001fee03 = t671;
    *(uint8_t*)0x7fff001fee02 = t672;
    *(uint8_t*)0x7fff001fee01 = t673;
    *(uint64_t*)0x7fff001fee00 = v6098;

    // 0x140bfeb27: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6117;

    // 0x140bfeb4c: cmp r9, rcx
    *(bytes<0>*)<sym> = t674;

    // 0x140bfeb52: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t675;
    *(uint8_t*)0x7fff001fee2f = t675;

    // 0x140bfeb90: cmp r14, rcx
    *(bytes<0>*)<sym> = t676;

    // 0x140bfeb9e: mov qword ptr [r13 + r8], rcx
    *(uint8_t*)0x7fff001fed07 = t677;
    *(uint8_t*)0x7fff001fed06 = t678;
    *(uint8_t*)0x7fff001fed05 = t679;
    *(uint8_t*)0x7fff001fed04 = t680;
    *(uint8_t*)0x7fff001fed03 = t681;
    *(uint8_t*)0x7fff001fed02 = t682;
    *(uint8_t*)0x7fff001fed01 = t683;
    *(uint64_t*)0x7fff001fed00 = v6255;

    // 0x140bfeba7: mov r13d, edi
    *(bytes<0>*)<sym> = t684;

    // 0x140bfebaa: mov dword ptr [rbp - 0xd0], edi
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = t685;
    *(uint32_t*)0x7fff001fed60 = t684;

    // 0x140bfebdc: mov qword ptr [r11 + r8], rcx
    *(uint8_t*)0x7fff001fed07 = t686;
    *(uint8_t*)0x7fff001fed06 = t687;
    *(uint8_t*)0x7fff001fed05 = t688;
    *(uint8_t*)0x7fff001fed04 = t689;
    *(uint8_t*)0x7fff001fed03 = t690;
    *(uint8_t*)0x7fff001fed02 = t691;
    *(uint8_t*)0x7fff001fed01 = t692;
    *(uint64_t*)0x7fff001fed00 = v6322;

    // 0x140bfebfc: cmp r14, rcx
    *(bytes<0>*)<sym> = t693;

    // 0x140bfec03: mov dword ptr [rbp - 0xcc], esi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = t694;
    *(uint32_t*)0x7fff001fed64 = t695;

    // 0x140bfec35: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = t696;
    *(uint8_t*)0x7fff001fecf6 = t697;
    *(uint8_t*)0x7fff001fecf5 = t698;
    *(uint8_t*)0x7fff001fecf4 = t699;
    *(uint8_t*)0x7fff001fecf3 = t700;
    *(uint8_t*)0x7fff001fecf2 = t701;
    *(uint8_t*)0x7fff001fecf1 = t702;
    *(uint64_t*)0x7fff001fecf0 = v6442;

    // 0x140bfec3c: movzx eax, bl
    *(bytes<0>*)<sym> = t703;
    *(bytes<0>*)<sym> = t704;

    // 0x140bfec3f: and eax, esi
    *(bytes<0>*)<sym> = t705;

    // 0x140bfec41: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t706;
    *(uint8_t*)0x7fff001fed96 = t707;
    *(uint8_t*)0x7fff001fed95 = t708;
    *(uint8_t*)0x7fff001fed94 = t709;
    *(uint8_t*)0x7fff001fed93 = t710;
    *(uint8_t*)0x7fff001fed92 = t711;
    *(uint8_t*)0x7fff001fed91 = t712;
    *(uint64_t*)0x7fff001fed90 = v6465;

    // 0x140bfec66: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t713;
    *(uint8_t*)0x7fff001fedc6 = t714;
    *(uint8_t*)0x7fff001fedc5 = t715;
    *(uint8_t*)0x7fff001fedc4 = t716;
    *(uint8_t*)0x7fff001fedc3 = t717;
    *(uint8_t*)0x7fff001fedc2 = t718;
    *(uint8_t*)0x7fff001fedc1 = t719;
    *(uint64_t*)0x7fff001fedc0 = v6515;

    // 0x140bfece5: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6661;

    // 0x140bfecfd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xec57cce08c272bc8;

    // 0x140bfed3b: mov qword ptr [rcx + rsi], r11
    *(uint8_t*)0x7fff001ff00f = t720;
    *(uint8_t*)0x7fff001ff00e = t721;
    *(uint8_t*)0x7fff001ff00d = t722;
    *(uint8_t*)0x7fff001ff00c = t723;
    *(uint8_t*)0x7fff001ff00b = t724;
    *(uint8_t*)0x7fff001ff00a = t725;
    *(uint8_t*)0x7fff001ff009 = t726;
    *(uint64_t*)0x7fff001ff008 = v6748;

    // 0x140bfed55: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd7c089efc05ed0b;

    // 0x140bfed97: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xadfa4f4fdcb6cccd;

    // 0x140bfee26: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t727;
    *(uint8_t*)0x7fff001fedee = t728;
    *(uint8_t*)0x7fff001feded = t729;
    *(uint8_t*)0x7fff001fedec = t730;
    *(uint8_t*)0x7fff001fedeb = t731;
    *(uint8_t*)0x7fff001fedea = t732;
    *(uint8_t*)0x7fff001fede9 = t733;
    *(uint64_t*)0x7fff001fede8 = v7046;

    // 0x140bfee3e: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7019;

    // 0x140bfee5f: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t734;
    *(uint8_t*)0x7fff001fedae = t735;
    *(uint8_t*)0x7fff001fedad = t736;
    *(uint8_t*)0x7fff001fedac = t737;
    *(uint8_t*)0x7fff001fedab = t738;
    *(uint8_t*)0x7fff001fedaa = t739;
    *(uint8_t*)0x7fff001feda9 = t740;
    *(uint64_t*)0x7fff001feda8 = v7136;

    // 0x140bfee86: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7191;

    // 0x140bfee90: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t741;
    *(uint8_t*)0x7fff001fee06 = t742;
    *(uint8_t*)0x7fff001fee05 = t743;
    *(uint8_t*)0x7fff001fee04 = t744;
    *(uint8_t*)0x7fff001fee03 = t745;
    *(uint8_t*)0x7fff001fee02 = t746;
    *(uint8_t*)0x7fff001fee01 = t747;
    *(uint64_t*)0x7fff001fee00 = v7215;

    // 0x140bfef0c: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v7330;

    // 0x140bfef8f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t748;
    *(uint8_t*)0x7fff001fedb6 = t749;
    *(uint8_t*)0x7fff001fedb5 = t750;
    *(uint8_t*)0x7fff001fedb4 = t751;
    *(uint8_t*)0x7fff001fedb3 = t752;
    *(uint8_t*)0x7fff001fedb2 = t753;
    *(uint8_t*)0x7fff001fedb1 = t754;
    *(uint64_t*)0x7fff001fedb0 = v7500;

    // 0x140bfefc0: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7554;

    // 0x140bfefd3: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7311;

    // 0x140bfefeb: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t755;
    *(uint8_t*)0x7fff001fed9e = t756;
    *(uint8_t*)0x7fff001fed9d = t757;
    *(uint8_t*)0x7fff001fed9c = t758;
    *(uint8_t*)0x7fff001fed9b = t759;
    *(uint8_t*)0x7fff001fed9a = t760;
    *(uint8_t*)0x7fff001fed99 = t761;
    *(uint64_t*)0x7fff001fed98 = v7622;

    // 0x140bff003: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7653;

    // 0x140bff013: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7675;

    // 0x140bff02f: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7701;

    // 0x140bff0a6: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t762;
    *(uint8_t*)0x7fff001feda6 = t763;
    *(uint8_t*)0x7fff001feda5 = t764;
    *(uint8_t*)0x7fff001feda4 = t765;
    *(uint8_t*)0x7fff001feda3 = t766;
    *(uint8_t*)0x7fff001feda2 = t767;
    *(uint8_t*)0x7fff001feda1 = t768;
    *(uint64_t*)0x7fff001feda0 = v7814;

    // 0x140bff0b3: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t769;
    *(uint8_t*)0x7fff001fee1e = t770;
    *(uint8_t*)0x7fff001fee1d = t771;
    *(uint8_t*)0x7fff001fee1c = t772;
    *(uint8_t*)0x7fff001fee1b = t773;
    *(uint8_t*)0x7fff001fee1a = t774;
    *(uint8_t*)0x7fff001fee19 = t775;
    *(uint64_t*)0x7fff001fee18 = v7837;

    // 0x140bff0d8: mov r12d, r15d
    *(bytes<0>*)<sym> = t776;

    // 0x140bff0db: shl r12d, cl
    *(bytes<0>*)<sym> = t777;

    // 0x140bff0eb: xor r12d, r15d
    *(bytes<0>*)<sym> = t778;

    // 0x140bff0fa: shr r9d, cl
    *(bytes<0>*)<sym> = t779;

    // 0x140bff0fd: xor r9d, r12d
    *(bytes<0>*)<sym> = t780;

    // 0x140bff10c: shl r12d, cl
    *(bytes<0>*)<sym> = t781;

    // 0x140bff10f: xor r12d, r9d
    *(bytes<0>*)<sym> = t782;

    // 0x140bff112: not r12d
    *(bytes<0>*)<sym> = t783;

    // 0x140bff178: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t784;
    *(uint8_t*)0x7fff001fee16 = t785;
    *(uint8_t*)0x7fff001fee15 = t786;
    *(uint8_t*)0x7fff001fee14 = t787;
    *(uint8_t*)0x7fff001fee13 = t788;
    *(uint8_t*)0x7fff001fee12 = t789;
    *(uint8_t*)0x7fff001fee11 = t790;
    *(uint64_t*)0x7fff001fee10 = v8155;

    // 0x140bff237: xor r9d, r10d
    *(bytes<0>*)<sym> = t791;

    // 0x140bff23a: imul r8d, r9d
    *(bytes<0>*)<sym> = t792;

    // 0x140bff23e: xor r11d, r14d
    *(bytes<0>*)<sym> = t793;

    // 0x140bff241: imul edx, r11d
    *(bytes<0>*)<sym> = t794;

    // 0x140bff245: xor edx, r8d
    *(bytes<0>*)<sym> = t795;

    // 0x140bff24b: lea ecx, [rdx + 0x76]
    *(bytes<0>*)<sym> = t796;

    // 0x140bff24e: mov r8d, r15d
    *(bytes<0>*)<sym> = t776;

    // 0x140bff251: shl r8d, cl
    *(bytes<0>*)<sym> = t797;

    // 0x140bff254: xor r8d, r15d
    *(bytes<0>*)<sym> = t798;

    // 0x140bff268: mov ecx, edx
    *(bytes<0>*)<sym> = t799;

    // 0x140bff26a: shr r9d, cl
    *(bytes<0>*)<sym> = t800;

    // 0x140bff270: xor r9d, r8d
    *(bytes<0>*)<sym> = t801;

    // 0x140bff3a2: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t802;
    *(uint8_t*)0x7fff001fee1e = t803;
    *(uint8_t*)0x7fff001fee1d = t804;
    *(uint8_t*)0x7fff001fee1c = t805;
    *(uint8_t*)0x7fff001fee1b = t806;
    *(uint8_t*)0x7fff001fee1a = t807;
    *(uint8_t*)0x7fff001fee19 = t808;
    *(uint64_t*)0x7fff001fee18 = v8767;

    // 0x140bff3ad: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = t802;
    *(uint8_t*)0x7fff001fee46 = t803;
    *(uint8_t*)0x7fff001fee45 = t804;
    *(uint8_t*)0x7fff001fee44 = t805;
    *(uint8_t*)0x7fff001fee43 = t806;
    *(uint8_t*)0x7fff001fee42 = t807;
    *(uint8_t*)0x7fff001fee41 = t808;
    *(uint64_t*)0x7fff001fee40 = v8767;

    // 0x140bff3b5: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t809;
    *(uint8_t*)0x7fff001fee4e = t810;
    *(uint8_t*)0x7fff001fee4d = t811;
    *(uint8_t*)0x7fff001fee4c = t812;
    *(uint8_t*)0x7fff001fee4b = t813;
    *(uint8_t*)0x7fff001fee4a = t814;
    *(uint8_t*)0x7fff001fee49 = t815;
    *(uint64_t*)0x7fff001fee48 = v8793;

    // 0x140bff3c1: mov qword ptr [r12 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t816;
    *(uint8_t*)0x7fff001fee76 = t817;
    *(uint8_t*)0x7fff001fee75 = t818;
    *(uint8_t*)0x7fff001fee74 = t819;
    *(uint8_t*)0x7fff001fee73 = t820;
    *(uint8_t*)0x7fff001fee72 = t821;
    *(uint8_t*)0x7fff001fee71 = t822;
    *(uint64_t*)0x7fff001fee70 = v8806;

    // 0x140bff3c6: mov qword ptr [r12 + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t823;
    *(uint8_t*)0x7fff001fee96 = t824;
    *(uint8_t*)0x7fff001fee95 = t825;
    *(uint8_t*)0x7fff001fee94 = t826;
    *(uint8_t*)0x7fff001fee93 = t827;
    *(uint8_t*)0x7fff001fee92 = t828;
    *(uint8_t*)0x7fff001fee91 = t829;
    *(uint64_t*)0x7fff001fee90 = v8635;

    // 0x140bff3cf: mov qword ptr [r12 + 0xa8], rbx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8830;

    // 0x140bff3db: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t830;
    *(uint8_t*)0x7fff001fef2e = t831;
    *(uint8_t*)0x7fff001fef2d = t832;
    *(uint8_t*)0x7fff001fef2c = t833;
    *(uint8_t*)0x7fff001fef2b = t834;
    *(uint8_t*)0x7fff001fef2a = t835;
    *(uint8_t*)0x7fff001fef29 = t836;
    *(uint64_t*)0x7fff001fef28 = v8843;

    // 0x140bff3e3: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t837;
    *(uint8_t*)0x7fff001fef36 = t838;
    *(uint8_t*)0x7fff001fef35 = t839;
    *(uint8_t*)0x7fff001fef34 = t840;
    *(uint8_t*)0x7fff001fef33 = t841;
    *(uint8_t*)0x7fff001fef32 = t842;
    *(uint8_t*)0x7fff001fef31 = t843;
    *(uint64_t*)0x7fff001fef30 = v8456;

    // 0x140bff3eb: mov qword ptr [r12 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8522;

    // 0x140bff3f3: mov qword ptr [r12 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8612;

    // 0x140bff436: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t844;
    *(uint8_t*)0x7fff001fef9e = t845;
    *(uint8_t*)0x7fff001fef9d = t846;
    *(uint8_t*)0x7fff001fef9c = t847;
    *(uint8_t*)0x7fff001fef9b = t848;
    *(uint8_t*)0x7fff001fef9a = t849;
    *(uint8_t*)0x7fff001fef99 = t850;
    *(uint64_t*)0x7fff001fef98 = v8951;

    // 0x140bff495: mov eax, dword ptr [rbp - 0xd4]
    *(bytes<0>*)<sym> = t632;

    // 0x140bff49e: movzx eax, al
    *(bytes<0>*)<sym> = t851;
    *(bytes<0>*)<sym> = t852;

    // 0x140bff4a1: mov ebx, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t626;

    // 0x140bff4a7: and ebx, eax
    *(bytes<0>*)<sym> = t853;

    // 0x140bff4a9: or ebx, esi
    *(bytes<0>*)<sym> = t854;

    // 0x140bff4bf: or esi, ebx
    *(bytes<0>*)<sym> = t855;

    // 0x140bff4c1: mov eax, dword ptr [rbp - 0xcc]
    *(bytes<0>*)<sym> = t695;

    // 0x140bff4cd: movzx eax, al
    *(bytes<0>*)<sym> = t856;
    *(bytes<0>*)<sym> = t857;

    // 0x140bff4d0: mov edi, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t684;

    // 0x140bff4d6: and edi, eax
    *(bytes<0>*)<sym> = t858;

    // 0x140bff4d8: or edi, esi
    *(bytes<0>*)<sym> = t859;

    // 0x140bff500: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t860;
    *(uint8_t*)0x7fff001fefae = t861;
    *(uint8_t*)0x7fff001fefad = t862;
    *(uint8_t*)0x7fff001fefac = t863;
    *(uint8_t*)0x7fff001fefab = t864;
    *(uint8_t*)0x7fff001fefaa = t865;
    *(uint8_t*)0x7fff001fefa9 = t866;
    *(uint64_t*)0x7fff001fefa8 = v9202;

    // 0x140bff508: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t867;
    *(uint8_t*)0x7fff001fefa6 = t868;
    *(uint8_t*)0x7fff001fefa5 = t869;
    *(uint8_t*)0x7fff001fefa4 = t870;
    *(uint8_t*)0x7fff001fefa3 = t871;
    *(uint8_t*)0x7fff001fefa2 = t872;
    *(uint8_t*)0x7fff001fefa1 = t873;
    *(uint64_t*)0x7fff001fefa0 = v9194;

    // 0x140bff568: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t874;
    *(uint8_t*)0x7fff001fefb6 = t875;
    *(uint8_t*)0x7fff001fefb5 = t876;
    *(uint8_t*)0x7fff001fefb4 = t877;
    *(uint8_t*)0x7fff001fefb3 = t878;
    *(uint8_t*)0x7fff001fefb2 = t879;
    *(uint8_t*)0x7fff001fefb1 = t880;
    *(uint64_t*)0x7fff001fefb0 = v9325;

    // 0x140bff603: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t881;
    *(uint8_t*)0x7fff001fefde = t882;
    *(uint8_t*)0x7fff001fefdd = t883;
    *(uint8_t*)0x7fff001fefdc = t884;
    *(uint8_t*)0x7fff001fefdb = t885;
    *(uint8_t*)0x7fff001fefda = t886;
    *(uint8_t*)0x7fff001fefd9 = t887;
    *(uint64_t*)0x7fff001fefd8 = v9488;

    // 0x140bff61f: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t888;
    *(uint8_t*)0x7fff001fefe6 = t889;
    *(uint8_t*)0x7fff001fefe5 = t890;
    *(uint8_t*)0x7fff001fefe4 = t891;
    *(uint8_t*)0x7fff001fefe3 = t892;
    *(uint8_t*)0x7fff001fefe2 = t893;
    *(uint8_t*)0x7fff001fefe1 = t894;
    *(uint64_t*)0x7fff001fefe0 = v9517;

    // 0x14047f7e7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xf7;
    *(uint64_t*)0x7fff001fee38 = 0x14047f7ec;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t895;

    // 0x14047f7f4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xf7;
    *(uint64_t*)0x7fff001feff8 = 0x14047f7f8;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t910;
    *(uint8_t*)0x0 = t910;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t911;
    *(uint8_t*)0x0 = t911;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t912;
    *(uint8_t*)0x0 = t912;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t913;
    *(uint8_t*)0x0 = t913;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t914;
    *(uint8_t*)0x0 = t914;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t915;
    *(uint8_t*)0x0 = t915;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t916;
    *(uint8_t*)0x0 = t916;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t917;
    *(uint8_t*)0x0 = t917;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t918;
    *(uint8_t*)0x0 = t918;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t919;
    *(uint8_t*)0x0 = t919;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t920;
    *(uint8_t*)0x0 = t920;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t921;
    *(uint8_t*)0x0 = t921;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t922;
    *(uint8_t*)0x0 = t922;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t923;
    *(uint8_t*)0x0 = t923;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t924;
    *(uint8_t*)0x0 = t924;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t925;
    *(uint8_t*)0x0 = t925;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t926;
    *(uint8_t*)0x0 = t926;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t933;
    *(uint8_t*)0x0 = t933;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t934;
    *(uint8_t*)0x0 = t934;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t938;
    *(uint8_t*)0x0 = t938;
```
