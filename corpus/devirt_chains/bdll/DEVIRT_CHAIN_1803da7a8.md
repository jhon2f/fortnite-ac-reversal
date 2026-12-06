# Devirtualized pseudocode — chain bdll_1803da7a8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803da7a8` |
| seed | `0x936d3b3042b647b6` |
| insns_emulated | `3724` |
| expected_insns | `1079` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1a749c4e304620e7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1007 |
| raw mem_writes | 6495 |
| stmts after lifting | 2420 |
| constant-only writes before fold | 1233 |
| constant-only writes after fold  | 1233 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 635 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x1a749c4e30460cb9
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1a749c4e304620e9
```

## CSE common sub-expressions

```
    t1 = (v3835 ^ v3833)
    t2 = (v3839 * v3833)
    t3 = (v3850 >> 0x3c)
    t4 = (v3859 >> 0x20)
    t5 = (v3861 >> (zext<64>(extract<7:0>(v3852)) & 0x3f))
    t6 = (v3868 ^ v3846)
    t7 = (v3886 ^ v3882)
    t8 = (v3888 * v3882)
    t9 = (v3899 >> 0x3c)
   t10 = (v3908 >> 0x20)
   t11 = (v3910 >> (zext<64>(extract<7:0>(v3901)) & 0x3f))
   t12 = (v3875 * v3833)
   t13 = (v3917 ^ v3895)
   t14 = (v3928 * v3882)
   t15 = (v3924 ^ v3935)
   t16 = (v3948 ^ v3946)
   t17 = (v3950 * v3946)
   t18 = (v3961 >> 0x3c)
   t19 = (v3970 >> 0x20)
   t20 = (v3972 >> (zext<64>(extract<7:0>(v3963)) & 0x3f))
   t21 = (v3986 + v3939)
   t22 = (v3979 ^ v3957)
   t23 = (v3996 * v3946)
   t24 = (v4003 ^ v3935)
   t25 = (v4014 ^ v4007)
   t26 = (v4025 ^ v4023)
   t27 = (v4038 * v4023)
   t28 = (v4049 >> 0x3c)
   t29 = (v4058 >> 0x20)
   t30 = (v4060 >> (zext<64>(extract<7:0>(v4051)) & 0x3f))
   t31 = (v4067 ^ v4045)
   t32 = (v4074 * v4023)
   t33 = (v4081 ^ v3935)
   t34 = (v4092 ^ v4085)
   t35 = (v4094 | v4016)
   t36 = concat(0x0, ((v4113 == 1) ? 0x1 : 0x0))
   t37 = (v4119 ^ v4117)
   t38 = (v4121 * v4117)
   t39 = (v4132 >> 0x3c)
   t40 = (v4141 >> 0x20)
   t41 = (v4143 >> (zext<64>(extract<7:0>(v4134)) & 0x3f))
   t42 = (v4150 ^ v4128)
   t43 = (v4157 * v4117)
   t44 = (v4164 ^ v3935)
   t45 = concat(0x0, ((v4183 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4189)
   t47 = (v3988 * v4190)
   t48 = (v4336 - v4312)
   t49 = (v4346 + v4312)
   t50 = (v4955 - v4947)
   t51 = (v4965 + v4957)
   t52 = (v5211 - v5019)
   t53 = (v5427 - v5019)
   t54 = (v5429 - v5223)
   t55 = (v5445 + v5437)
   t56 = (v5459 + v5019)
   t57 = (v5473 ^ v5469)
   t58 = (v5475 * v5469)
   t59 = (v5486 >> 0x3c)
   t60 = (v5495 >> 0x20)
   t61 = (v5497 >> (zext<64>(extract<7:0>(v5488)) & 0x3f))
   t62 = (v5511 - v5461)
   t63 = (v5504 ^ v5482)
   t64 = (v5521 * v5469)
   t65 = (v5534 ^ v5532)
   t66 = (v5536 * v5532)
   t67 = (v5547 >> 0x3c)
   t68 = (v5556 >> 0x20)
   t69 = (v5558 >> (zext<64>(extract<7:0>(v5549)) & 0x3f))
   t70 = (v5565 ^ v5543)
   t71 = (v5572 * v5532)
   t72 = (v5579 ^ v5528)
   t73 = (v5590 ^ v5583)
   t74 = (v5601 ^ v5599)
   t75 = (v5603 * v5599)
   t76 = (v5614 >> 0x3c)
   t77 = (v5623 >> 0x20)
   t78 = (v5625 >> (zext<64>(extract<7:0>(v5616)) & 0x3f))
   t79 = (v5632 ^ v5610)
   t80 = (v5639 * v5599)
   t81 = (v5646 ^ v5528)
   t82 = (v5657 ^ v5650)
   t83 = (v5659 | v5592)
   t84 = concat(0x62b4c48d75a5d3, ((v5688 == 1) ? 0x1 : 0x0))
   t85 = concat(0x62b4c48d75a5d3, (((v5688 == 1) ? 0x1 : 0x0) & 0x1))
   t86 = (v5701 ^ v5699)
   t87 = (v5703 * v5699)
   t88 = (v5714 >> 0x3c)
   t89 = (v5723 >> 0x20)
   t90 = (v5725 >> (zext<64>(extract<7:0>(v5716)) & 0x3f))
   t91 = (v5732 ^ v5710)
   t92 = (v5739 * v5699)
   t93 = (v5746 ^ v5528)
   t94 = concat(0x0, ((v5772 == 1) ? 0x1 : 0x0))
   t95 = (v5471 ^ v5776)
   t96 = (v5778 * v5776)
   t97 = (v5789 >> 0x3c)
   t98 = (v5798 >> 0x20)
   t99 = (v5800 >> (zext<64>(extract<7:0>(v5791)) & 0x3f))
  t100 = zext<?>(v5815)
  t101 = zext<?>(v5818)
  t102 = (v5807 ^ v5785)
  t103 = (v5826 * v5776)
  t104 = (v5833 ^ v5528)
  t105 = (v5837 - v5019)
  t106 = (v5844 - v5223)
  t107 = (v5852 - v5679)
  t108 = (v5876 + v5868)
  t109 = (v5019 + v4437)
  t110 = (v5886 + v5223)
  t111 = (v5902 + v5679)
  t112 = (v5918 + v5910)
  t113 = (v5878 * v5819)
  t114 = (v5920 + v5928)
  t115 = (v5819 | v5677)
  t116 = (v5995 - v5955)
  t117 = (v5980 + v6013)
  t118 = -(v6013)
  t119 = (v6038 * v5973)
  t120 = (v6046 + v6030)
  t121 = (v6071 - v6078)
  t122 = (v6088 + v6080)
  t123 = (v6017 | v5973)
  t124 = (v6131 - v6078)
  t125 = (v6133 - v6120)
  t126 = (v6120 + v6078)
  t127 = (v6141 * v6124)
  t128 = (v6157 + v6149)
  t129 = zext<?>(v6182)
  t130 = zext<?>(v6185)
  t131 = zext<?>(v6193)
  t132 = zext<?>(v6196)
  t133 = zext<?>(v6204)
  t134 = zext<?>(v6213)
  t135 = zext<?>(v6216)
  t136 = zext<?>(v6224)
  t137 = zext<?>(v6233)
  t138 = zext<?>(v6242)
  t139 = zext<?>(v6251)
  t140 = (v6259 >> 0x1f)
  t141 = zext<?>(v6268)
  t142 = zext<?>(v6271)
  t143 = (v6279 >> 0x1e)
  t144 = zext<?>(v6288)
  t145 = concat(0x0, (((~(v6305) & ~(v6309)) == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v6321)
  t147 = zext<?>(v6332)
  t148 = zext<?>(v6341)
  t149 = (v6342 << 0x1f)
  t150 = (v6252 | v6352)
  t151 = zext<?>(v6366)
  t152 = zext<?>(v6374)
  t153 = (v6384 >> 0x3e)
  t154 = (v6382 >> 0x3d)
  t155 = concat(extract<63:8>(v6393), (extract<7:0>(v6393) & 0x2))
  t156 = zext<?>(v6407)
  t157 = zext<?>(v6416)
  t158 = concat(extract<63:8>(v6217), ((v6430 == 1) ? 0x1 : 0x0))
  t159 = concat(0x0, ((((~(v6305) & ~(v6309)) == 1) ? 0x1 : 0x0) & ((v6430 == 1) ? 0x1 : 0x0)))
  t160 = concat(extract<63:8>(v6217), (((~(v6443) & ~(v6447)) == 1) ? 0x1 : 0x0))
  t161 = concat(extract<63:8>(v6217), ((((~(v6443) & ~(v6447)) == 1) ? 0x1 : 0x0) | ((((~(v6305) & ~(v6309)) == 1) ? 0x1 : 0x0) & ((v6430 == 1) ? 0x1 : 0x0))))
  t162 = concat(extract<63:8>(v6217), (((((~(v6443) & ~(v6447)) == 1) ? 0x1 : 0x0) | ((((~(v6305) & ~(v6309)) == 1) ? 0x1 : 0x0) & ((v6430 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6393) & 0x2)))
  t163 = concat(extract<63:8>(v6386), (extract<7:0>(v6386) + zext<?>(v6467)))
  t164 = (v6481 & v6359)
  t165 = concat(extract<63:8>(v6386), ((extract<7:0>(v6386) + zext<?>(v6467)) - (((((~(v6443) & ~(v6447)) == 1) ? 0x1 : 0x0) | ((((~(v6305) & ~(v6309)) == 1) ? 0x1 : 0x0) & ((v6430 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6393) & 0x2))))
  t166 = concat(extract<63:8>(v6386), (((extract<7:0>(v6386) + zext<?>(v6467)) - (((((~(v6443) & ~(v6447)) == 1) ? 0x1 : 0x0) | ((((~(v6305) & ~(v6309)) == 1) ? 0x1 : 0x0) & ((v6430 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6393) & 0x2))) + 0x1))
  t167 = zext<?>(v6506)
  t168 = (v6507 << 0x3e)
  t169 = (v6483 | v6509)
  t170 = (v6523 * v6516)
  t171 = (v6516 - v6529)
  t172 = (v6541 + v6529)
  t173 = (v6525 - v6545)
  t174 = (v6567 - v6545)
  t175 = zext<?>(v6577)
  t176 = (v6578 - v6545)
  t177 = (v6588 + v6616)
  t178 = (v6604 - v6616)
  t179 = (v6628 * v5973)
  t180 = (v6636 + v6620)
  t181 = (v6659 - v6661)
  t182 = (v6663 * v6124)
  t183 = (v6675 + v6661)
  t184 = (v6078 - v6711)
  t185 = concat(extract<63:8>(v6217), 0x0)
  t186 = (v6763 - v6743)
  t187 = (v6755 + v6787)
  t188 = -(v6787)
  t189 = (v6799 * v5973)
  t190 = (v6807 + v6791)
  t191 = (v6855 * v6846)
  t192 = (v6857 + v6711)
  t193 = (v6978 * v6853)
  t194 = (v6997 + v6970)
  t195 = (v7011 - v7013)
  t196 = (v7015 * v6846)
  t197 = (v7023 + v7013)
  t198 = (v7066 - v7046)
  t199 = (v7058 + v7090)
  t200 = -(v7090)
  t201 = (v7102 * v6853)
  t202 = (v7110 + v7094)
  t203 = (v7296 & v7294)
  t204 = (v7267 & v7294)
  t205 = (v7009 >> 0x21)
  t206 = zext<?>(v7345)
  t207 = (v7269 & v7294)
  t208 = (v7377 << 0x21)
  t209 = (v7379 | v7354)
  t210 = (v7395 & v7393)
  t211 = (v7386 >> 0x15)
  t212 = (v7404 & v7393)
  t213 = (v7397 * 0xb6ac0)
  t214 = (v7422 << 0x15)
  t215 = (v7397 * 0x18e353)
  t216 = (v7424 + v7431)
  t217 = (v7411 * 0x18e353)
  t218 = (v7458 << 0x15)
  t219 = (v7460 + v7446)
  t220 = (v7446 & v7475)
  t221 = (v7475 & v7467)
  t222 = zext<?>(v7491)
  t223 = zext<?>(v7494)
  t224 = (v7495 + v7495)
  t225 = (v7467 + v7510)
  t226 = (v7512 - v7502)
  t227 = (v7520 & v7294)
  t228 = (v7522 & v7294)
  t229 = concat(0x0, (((~(v7553) & ~(v7557)) == 1) ? 0x1 : 0x0))
  t230 = (v7561 >> 0x21)
  t231 = zext<?>(v7572)
  t232 = zext<?>(v7580)
  t233 = (v7418 >> 0x15)
  t234 = (v7454 >> 0x15)
  t235 = zext<?>(v7602)
  t236 = zext<?>(v7610)
  t237 = zext<?>(v7618)
  t238 = concat(0x0, (((~(v7632) & ~(v7636)) == 1) ? 0x1 : 0x0))
  t239 = zext<?>(v7640)
  t240 = zext<?>(v7645)
  t241 = zext<?>(v7654)
  t242 = zext<?>(v7659)
  t243 = zext<?>(v7668)
  t244 = zext<?>(v7673)
  t245 = zext<?>(v7682)
  t246 = zext<?>(v7691)
  t247 = zext<?>(v7708)
  t248 = (v7484 >> 0x20)
  t249 = zext<?>(v7726)
  t250 = zext<?>(v7734)
  t251 = zext<?>(v7742)
  t252 = zext<?>(v7750)
  t253 = zext<?>(v7758)
  t254 = zext<?>(v7908)
  t255 = zext<?>(v7917)
  t256 = zext<?>(v7934)
  t257 = (v7935 << 0x21)
  t258 = (v7926 + v7943)
  t259 = (v7958 * v7966)
  t260 = (v8011 - v8005)
  t261 = (v7995 - v8005)
  t262 = (v8019 + v8045)
  t263 = (v8035 - v8045)
  t264 = (v8057 * v7966)
  t265 = (v8065 + v8049)
  t266 = (v8238 * v8240)
  t267 = (v8246 * v8240)
  t268 = (v8252 + v8248)
  t269 = (v8248 - v8262)
  t270 = (v8274 + v8266)
  t271 = (v8296 + v8288)
  t272 = (v8288 - v8306)
  t273 = (v8318 + v8310)
  t274 = (v8320 * v7966)
  t275 = (v8242 + v8199)
  t276 = (v8332 + v8262)
  t277 = (v8348 + v8306)
  t278 = (v8356 + v8328)
  t279 = (v8372 + v8364)
  t280 = (v8374 + v7778)
  t281 = extract<63:56>(v2059)
  t282 = extract<55:48>(v2059)
  t283 = extract<47:40>(v2059)
  t284 = extract<39:32>(v2059)
  t285 = extract<31:24>(v2059)
  t286 = extract<23:16>(v2059)
  t287 = extract<15:8>(v2059)
  t288 = extract<63:56>(v2050)
  t289 = extract<55:48>(v2050)
  t290 = extract<47:40>(v2050)
  t291 = extract<39:32>(v2050)
  t292 = extract<31:24>(v2050)
  t293 = extract<23:16>(v2050)
  t294 = extract<15:8>(v2050)
  t295 = extract<63:56>(v2056)
  t296 = extract<55:48>(v2056)
  t297 = extract<47:40>(v2056)
  t298 = extract<39:32>(v2056)
  t299 = extract<31:24>(v2056)
  t300 = extract<23:16>(v2056)
  t301 = extract<15:8>(v2056)
  t302 = extract<63:56>(v2048)
  t303 = extract<55:48>(v2048)
  t304 = extract<47:40>(v2048)
  t305 = extract<39:32>(v2048)
  t306 = extract<31:24>(v2048)
  t307 = extract<23:16>(v2048)
  t308 = extract<15:8>(v2048)
  t309 = extract<63:56>(v2049)
  t310 = extract<55:48>(v2049)
  t311 = extract<47:40>(v2049)
  t312 = extract<39:32>(v2049)
  t313 = extract<31:24>(v2049)
  t314 = extract<23:16>(v2049)
  t315 = extract<15:8>(v2049)
  t316 = extract<63:56>(v2055)
  t317 = extract<55:48>(v2055)
  t318 = extract<47:40>(v2055)
  t319 = extract<39:32>(v2055)
  t320 = extract<31:24>(v2055)
  t321 = extract<23:16>(v2055)
  t322 = extract<15:8>(v2055)
  t323 = extract<63:56>(v2054)
  t324 = extract<55:48>(v2054)
  t325 = extract<47:40>(v2054)
  t326 = extract<39:32>(v2054)
  t327 = extract<31:24>(v2054)
  t328 = extract<23:16>(v2054)
  t329 = extract<15:8>(v2054)
  t330 = extract<63:56>(v2051)
  t331 = extract<55:48>(v2051)
  t332 = extract<47:40>(v2051)
  t333 = extract<39:32>(v2051)
  t334 = extract<31:24>(v2051)
  t335 = extract<23:16>(v2051)
  t336 = extract<15:8>(v2051)
  t337 = extract<63:56>(v2247)
  t338 = extract<55:48>(v2247)
  t339 = extract<47:40>(v2247)
  t340 = extract<39:32>(v2247)
  t341 = extract<31:24>(v2247)
  t342 = extract<23:16>(v2247)
  t343 = extract<15:8>(v2247)
  t344 = extract<63:56>(v2058)
  t345 = extract<55:48>(v2058)
  t346 = extract<47:40>(v2058)
  t347 = extract<39:32>(v2058)
  t348 = extract<31:24>(v2058)
  t349 = extract<23:16>(v2058)
  t350 = extract<15:8>(v2058)
  t351 = extract<63:56>(v2053)
  t352 = extract<55:48>(v2053)
  t353 = extract<47:40>(v2053)
  t354 = extract<39:32>(v2053)
  t355 = extract<31:24>(v2053)
  t356 = extract<23:16>(v2053)
  t357 = extract<15:8>(v2053)
  t358 = extract<63:56>(v2057)
  t359 = extract<55:48>(v2057)
  t360 = extract<47:40>(v2057)
  t361 = extract<39:32>(v2057)
  t362 = extract<31:24>(v2057)
  t363 = extract<23:16>(v2057)
  t364 = extract<15:8>(v2057)
  t365 = extract<63:56>(v3837)
  t366 = extract<55:48>(v3837)
  t367 = extract<47:40>(v3837)
  t368 = extract<39:32>(v3837)
  t369 = extract<31:24>(v3837)
  t370 = extract<23:16>(v3837)
  t371 = extract<15:8>(v3837)
  t372 = (v4168 - v4175)
  t373 = (extract<31:0>(v4187) & extract<31:0>(v4115))
  t374 = extract<63:56>(v4190)
  t375 = extract<55:48>(v4190)
  t376 = extract<47:40>(v4190)
  t377 = extract<39:32>(v4190)
  t378 = extract<31:24>(v4189)
  t379 = extract<23:16>(v4189)
  t380 = extract<15:8>(v4189)
  t381 = extract<63:56>(v4450)
  t382 = extract<55:48>(v4450)
  t383 = extract<47:40>(v4450)
  t384 = extract<39:32>(v4450)
  t385 = extract<31:24>(v4450)
  t386 = extract<23:16>(v4450)
  t387 = extract<15:8>(v4450)
  t388 = extract<63:56>(v4463)
  t389 = extract<55:48>(v4463)
  t390 = extract<47:40>(v4463)
  t391 = extract<39:32>(v4463)
  t392 = extract<31:24>(v4463)
  t393 = extract<23:16>(v4463)
  t394 = extract<15:8>(v4463)
  t395 = extract<63:56>(v4476)
  t396 = extract<55:48>(v4476)
  t397 = extract<47:40>(v4476)
  t398 = extract<39:32>(v4476)
  t399 = extract<31:24>(v4476)
  t400 = extract<23:16>(v4476)
  t401 = extract<15:8>(v4476)
  t402 = extract<63:56>(v4489)
  t403 = extract<55:48>(v4489)
  t404 = extract<47:40>(v4489)
  t405 = extract<39:32>(v4489)
  t406 = extract<31:24>(v4489)
  t407 = extract<23:16>(v4489)
  t408 = extract<15:8>(v4489)
  t409 = extract<63:56>(v4502)
  t410 = extract<55:48>(v4502)
  t411 = extract<47:40>(v4502)
  t412 = extract<39:32>(v4502)
  t413 = extract<31:24>(v4502)
  t414 = extract<23:16>(v4502)
  t415 = extract<15:8>(v4502)
  t416 = extract<63:56>(v4515)
  t417 = extract<55:48>(v4515)
  t418 = extract<47:40>(v4515)
  t419 = extract<39:32>(v4515)
  t420 = extract<31:24>(v4515)
  t421 = extract<23:16>(v4515)
  t422 = extract<15:8>(v4515)
  t423 = extract<63:56>(v4528)
  t424 = extract<55:48>(v4528)
  t425 = extract<47:40>(v4528)
  t426 = extract<39:32>(v4528)
  t427 = extract<31:24>(v4528)
  t428 = extract<23:16>(v4528)
  t429 = extract<15:8>(v4528)
  t430 = extract<63:56>(v4541)
  t431 = extract<55:48>(v4541)
  t432 = extract<47:40>(v4541)
  t433 = extract<39:32>(v4541)
  t434 = extract<31:24>(v4541)
  t435 = extract<23:16>(v4541)
  t436 = extract<15:8>(v4541)
  t437 = (v5750 - v5757)
  t438 = (((v5688 == 1) ? 0x1 : 0x0) & 0x1)
  t439 = zext<?>(v5814)
  t440 = (extract<31:0>(v5774) & v5815)
  t441 = extract<63:56>(v5932)
  t442 = extract<55:48>(v5932)
  t443 = extract<47:40>(v5932)
  t444 = extract<39:32>(v5932)
  t445 = extract<31:24>(v5932)
  t446 = extract<23:16>(v5932)
  t447 = extract<15:8>(v5932)
  t448 = extract<63:56>(v6050)
  t449 = extract<55:48>(v6050)
  t450 = extract<47:40>(v6050)
  t451 = extract<39:32>(v6050)
  t452 = extract<31:24>(v6050)
  t453 = extract<23:16>(v6050)
  t454 = extract<15:8>(v6050)
  t455 = extract<63:56>(v6161)
  t456 = extract<55:48>(v6161)
  t457 = extract<47:40>(v6161)
  t458 = extract<39:32>(v6161)
  t459 = extract<31:24>(v6161)
  t460 = extract<23:16>(v6161)
  t461 = extract<15:8>(v6161)
  t462 = extract<31:0>(v5955)
  t463 = (v6182 & 0x7fffffff)
  t464 = (v6193 & 0x1cdb8e82)
  t465 = (v6196 + v6196)
  t466 = extract<31:0>((0x5cdb8e82 + v5955))
  t467 = (v6213 & 0x7fffffff)
  t468 = -(v6204)
  t469 = (v6224 + extract<31:0>(v5955))
  t470 = (v6233 + 0x5cdb8e82)
  t471 = (v6242 & 0x7fffffff)
  t472 = extract<31:0>(v6261)
  t473 = (v6268 & 0x7fffffff)
  t474 = (extract<31:0>(v6281) & 0x45950ae1)
  t475 = (v6251 - v6216)
  t476 = (v6216 - v6185)
  t477 = ((extract<31:0>(v6261) + 0x22ca8570) + zext<?>(v6315))
  t478 = (v6321 - v6288)
  t479 = (v6332 - extract<31:0>(v6311))
  t480 = (v6341 & 0x7fffffff)
  t481 = (v6321 & 0x7fffffff)
  t482 = (v6288 + extract<31:0>(v6311))
  t483 = -(v6407)
  t484 = (v6416 & 0x7fffffff)
  t485 = (v6366 - v6374)
  t486 = (v6374 - v6271)
  t487 = (((extract<7:0>(v6386) + zext<?>(v6467)) - (((((~(v6443) & ~(v6447)) == 1) ? 0x1 : 0x0) | ((((~(v6305) & ~(v6309)) == 1) ? 0x1 : 0x0) & ((v6430 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6393) & 0x2))) + 0x1)
  t488 = zext<?>(v6505)
  t489 = extract<31:0>(v4541)
  t490 = extract<63:56>(v6640)
  t491 = extract<55:48>(v6640)
  t492 = extract<47:40>(v6640)
  t493 = extract<39:32>(v6640)
  t494 = extract<31:24>(v6640)
  t495 = extract<23:16>(v6640)
  t496 = extract<15:8>(v6640)
  t497 = extract<63:56>(v6692)
  t498 = extract<55:48>(v6692)
  t499 = extract<47:40>(v6692)
  t500 = extract<39:32>(v6692)
  t501 = extract<31:24>(v6692)
  t502 = extract<23:16>(v6692)
  t503 = extract<15:8>(v6692)
  t504 = extract<63:56>(v6811)
  t505 = extract<55:48>(v6811)
  t506 = extract<47:40>(v6811)
  t507 = extract<39:32>(v6811)
  t508 = extract<31:24>(v6811)
  t509 = extract<23:16>(v6811)
  t510 = extract<15:8>(v6811)
  t511 = extract<63:56>(v6863)
  t512 = extract<55:48>(v6863)
  t513 = extract<47:40>(v6863)
  t514 = extract<39:32>(v6863)
  t515 = extract<31:24>(v6863)
  t516 = extract<23:16>(v6863)
  t517 = extract<15:8>(v6863)
  t518 = extract<63:56>(v6853)
  t519 = extract<55:48>(v6853)
  t520 = extract<47:40>(v6853)
  t521 = extract<39:32>(v6853)
  t522 = extract<31:24>(v6853)
  t523 = extract<23:16>(v6853)
  t524 = extract<15:8>(v6853)
  t525 = extract<63:56>(v7027)
  t526 = extract<55:48>(v7027)
  t527 = extract<47:40>(v7027)
  t528 = extract<39:32>(v7027)
  t529 = extract<31:24>(v7027)
  t530 = extract<23:16>(v7027)
  t531 = extract<15:8>(v7027)
  t532 = extract<63:56>(v7114)
  t533 = extract<55:48>(v7114)
  t534 = extract<47:40>(v7114)
  t535 = extract<39:32>(v7114)
  t536 = extract<31:24>(v7114)
  t537 = extract<23:16>(v7114)
  t538 = extract<15:8>(v7114)
  t539 = (v7305 - v7298)
  t540 = (extract<31:0>(v7319) + zext<?>(v7339))
  t541 = extract<63:56>(v7431)
  t542 = extract<55:48>(v7431)
  t543 = extract<47:40>(v7431)
  t544 = extract<39:32>(v7431)
  t545 = extract<31:24>(v7431)
  t546 = extract<23:16>(v7431)
  t547 = extract<15:8>(v7431)
  t548 = extract<31:0>(v7467)
  t549 = (v7491 & 0x30460cb9)
  t550 = (v7537 - v7530)
  t551 = (v7345 >> 0x9)
  t552 = (v7572 & 0x1fffff)
  t553 = (v7345 >> 0x1e)
  t554 = (v7602 & 0x1)
  t555 = (v7610 * 0x6a600000)
  t556 = (v7431 - v7477)
  t557 = (v7580 * 0x5818e353)
  t558 = (v7640 + v7618)
  t559 = (extract<31:0>(v7397) * 0xffea0908)
  t560 = (v7645 + v7654)
  t561 = (extract<31:0>(v7411) * 0x210b6ac0)
  t562 = (v7659 + v7668)
  t563 = (extract<31:0>(v7588) + v7673)
  t564 = (extract<31:0>(v7595) + v7682)
  t565 = (v7484 - v7477)
  t566 = ((extract<31:0>(v7638) + v7691) + zext<?>(v7702))
  t567 = (v7708 << 0xa)
  t568 = (extract<31:0>(v7717) | v7726)
  t569 = (v7734 & 0x1a749c4e)
  t570 = (v7742 | extract<31:0>(v7559))
  t571 = (v7708 << 0x9)
  t572 = (v7530 - v7766)
  t573 = extract<63:56>(v7778)
  t574 = extract<55:48>(v7778)
  t575 = extract<47:40>(v7778)
  t576 = extract<39:32>(v7778)
  t577 = extract<31:24>(v7778)
  t578 = extract<23:16>(v7778)
  t579 = extract<15:8>(v7778)
  t580 = extract<63:56>(v7791)
  t581 = extract<55:48>(v7791)
  t582 = extract<47:40>(v7791)
  t583 = extract<39:32>(v7791)
  t584 = extract<31:24>(v7791)
  t585 = extract<23:16>(v7791)
  t586 = extract<15:8>(v7791)
  t587 = extract<63:56>(v7804)
  t588 = extract<55:48>(v7804)
  t589 = extract<47:40>(v7804)
  t590 = extract<39:32>(v7804)
  t591 = extract<31:24>(v7804)
  t592 = extract<23:16>(v7804)
  t593 = extract<15:8>(v7804)
  t594 = extract<63:56>(v7817)
  t595 = extract<55:48>(v7817)
  t596 = extract<47:40>(v7817)
  t597 = extract<39:32>(v7817)
  t598 = extract<31:24>(v7817)
  t599 = extract<23:16>(v7817)
  t600 = extract<15:8>(v7817)
  t601 = extract<63:56>(v7830)
  t602 = extract<55:48>(v7830)
  t603 = extract<47:40>(v7830)
  t604 = extract<39:32>(v7830)
  t605 = extract<31:24>(v7830)
  t606 = extract<23:16>(v7830)
  t607 = extract<15:8>(v7830)
  t608 = extract<63:56>(v7843)
  t609 = extract<55:48>(v7843)
  t610 = extract<47:40>(v7843)
  t611 = extract<39:32>(v7843)
  t612 = extract<31:24>(v7843)
  t613 = extract<23:16>(v7843)
  t614 = extract<15:8>(v7843)
  t615 = extract<63:56>(v7856)
  t616 = extract<55:48>(v7856)
  t617 = extract<47:40>(v7856)
  t618 = extract<39:32>(v7856)
  t619 = extract<31:24>(v7856)
  t620 = extract<23:16>(v7856)
  t621 = extract<15:8>(v7856)
  t622 = extract<63:56>(v7001)
  t623 = extract<55:48>(v7001)
  t624 = extract<47:40>(v7001)
  t625 = extract<39:32>(v7001)
  t626 = extract<31:24>(v7001)
  t627 = extract<23:16>(v7001)
  t628 = extract<15:8>(v7001)
  t629 = extract<63:56>(v7880)
  t630 = extract<55:48>(v7880)
  t631 = extract<47:40>(v7880)
  t632 = extract<39:32>(v7880)
  t633 = extract<31:24>(v7880)
  t634 = extract<23:16>(v7880)
  t635 = extract<15:8>(v7880)
  t636 = extract<63:56>(v7893)
  t637 = extract<55:48>(v7893)
  t638 = extract<47:40>(v7893)
  t639 = extract<39:32>(v7893)
  t640 = extract<31:24>(v7893)
  t641 = extract<23:16>(v7893)
  t642 = extract<15:8>(v7893)
  t643 = ((extract<31:0>(v7563) + v7758) + zext<?>(v7770))
  t644 = (v7908 - v7750)
  t645 = (v7917 + 0xd3a4e27)
  t646 = extract<63:56>(v7972)
  t647 = extract<55:48>(v7972)
  t648 = extract<47:40>(v7972)
  t649 = extract<39:32>(v7972)
  t650 = extract<31:24>(v7972)
  t651 = extract<23:16>(v7972)
  t652 = extract<15:8>(v7972)
  t653 = extract<63:56>(v8069)
  t654 = extract<55:48>(v8069)
  t655 = extract<47:40>(v8069)
  t656 = extract<39:32>(v8069)
  t657 = extract<31:24>(v8069)
  t658 = extract<23:16>(v8069)
  t659 = extract<15:8>(v8069)
  t660 = extract<7:0>(v8470)
  t661 = (0x2 * extract<7:0>(v8470))
  t662 = (0x3 * extract<7:0>(v8470))
  t663 = (0x4 * extract<7:0>(v8470))
  t664 = (0x5 * extract<7:0>(v8470))
  t665 = (0x6 * extract<7:0>(v8470))
  t666 = (0x7 * extract<7:0>(v8470))
  t667 = (0x8 * extract<7:0>(v8470))
  t668 = (0x9 * extract<7:0>(v8470))
  t669 = (0xa * extract<7:0>(v8470))
  t670 = (0xb * extract<7:0>(v8470))
  t671 = (0xc * extract<7:0>(v8470))
  t672 = (0xd * extract<7:0>(v8470))
  t673 = (0xe * extract<7:0>(v8470))
  t674 = (0xf * extract<7:0>(v8470))
  t675 = (0x10 * extract<7:0>(v8470))
  t676 = (0x11 * extract<7:0>(v8470))
  t677 = (0x12 * extract<7:0>(v8470))
  t678 = (0x13 * extract<7:0>(v8470))
  t679 = (0x14 * extract<7:0>(v8470))
  t680 = (0x15 * extract<7:0>(v8470))
  t681 = (0x16 * extract<7:0>(v8470))
  t682 = (0x17 * extract<7:0>(v8470))
  t683 = (0x18 * extract<7:0>(v8470))
  t684 = (0x19 * extract<7:0>(v8470))
  t685 = (0x1a * extract<7:0>(v8470))
  t686 = (0x1b * extract<7:0>(v8470))
  t687 = (0x1c * extract<7:0>(v8470))
  t688 = (0x1d * extract<7:0>(v8470))
  t689 = (0x1e * extract<7:0>(v8470))
  t690 = (0x1f * extract<7:0>(v8470))
  t691 = (0x20 * extract<7:0>(v8470))
  t692 = (0x21 * extract<7:0>(v8470))
  t693 = (0x22 * extract<7:0>(v8470))
  t694 = (0x23 * extract<7:0>(v8470))
  t695 = (0x24 * extract<7:0>(v8470))
  t696 = (0x25 * extract<7:0>(v8470))
  t697 = (0x26 * extract<7:0>(v8470))
  t698 = (0x27 * extract<7:0>(v8470))
  t699 = (0x28 * extract<7:0>(v8470))
  t700 = (0x29 * extract<7:0>(v8470))
  t701 = (0x2a * extract<7:0>(v8470))
  t702 = (0x2b * extract<7:0>(v8470))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801bca84: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b816cd: mov rbp, rsp
    rbp = v2770;

    // 0x180b816d7: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180b816df: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180b81719: mov r13, rsi
    r13 = v2841;

    // 0x180b81734: mov r10, rdx
    r10 = v2822;

    // 0x180b81741: mov rdx, rdi
    rdx = v2872;

    // 0x180b81747: mov rsi, rdx
    rsi = v2876;

    // 0x180b8175a: imul r8, rax
    r8 = v2896;

    // 0x180b81793: mov rsi, rdx
    rsi = v2876;

    // 0x180b817a6: imul r8, rax
    r8 = v2986;

    // 0x180b817c1: mov rsi, rdx
    rsi = v2876;

    // 0x180b817d4: imul r8, rax
    r8 = v3046;

    // 0x180b817ef: mov rsi, rdx
    rsi = v2876;

    // 0x180b81802: imul r8, rax
    r8 = v3106;

    // 0x180b8181d: mov rsi, rdx
    rsi = v2876;

    // 0x180b81830: imul r8, rax
    r8 = v3166;

    // 0x180b8185b: imul rsi, rax
    rsi = v3224;

    // 0x180b818a1: mov rsi, rdx
    rsi = v3319;

    // 0x180b818a4: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2234;

    // 0x180b818ac: mov rdx, rdi
    rdx = v3325;

    // 0x180b818bf: mov rdx, rax
    rdx = v3345;

    // 0x180b818c2: imul rdx, rsi
    rdx = v3353;

    // 0x180b818c6: mov r11, rsi
    r11 = v3321;

    // 0x180b818f8: imul r8, r13
    r8 = v3404;

    // 0x180b81902: imul rax, r10
    rax = v3440;

    // 0x180b8191a: mov rdx, rdi
    rdx = v3325;

    // 0x180b8192d: mov rdx, rax
    rdx = v3500;

    // 0x180b81930: imul rdx, r11
    rdx = v3508;

    // 0x180b81934: mov r15, r11
    r15 = v3359;

    // 0x180b8196e: imul r11, r13
    r11 = v3551;

    // 0x180b81978: imul rax, r10
    rax = v3609;

    // 0x180b819d4: imul r8, r15
    r8 = v3710;

    // 0x180b819f1: imul rcx, r13
    rcx = v3757;

    // 0x180b81a0b: imul rdx, r10
    rdx = v3795;

    // 0x180b81a12: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180b81a21: mov rax, rcx
    rax = v3831;

    // 0x180b81a24: mov rsi, rcx
    rsi = v3831;

    // 0x180b81a27: xor rax, rdi
    rax = t1;

    // 0x180b81a2a: imul rax, rdi
    rax = t2;

    // 0x180b81a2e: mov rcx, rax
    rcx = v3846;

    // 0x180b81a31: shr rcx, 0x3c
    rcx = t3;

    // 0x180b81a35: mov rdx, rax
    rdx = v3846;

    // 0x180b81a38: shr rdx, 0x20
    rdx = t4;

    // 0x180b81a3c: shr rdx, cl
    rdx = t5;

    // 0x180b81a3f: xor rdx, rax
    rdx = t6;

    // 0x180b81a4c: mov r14, r12
    r14 = v2673;

    // 0x180b81a4f: mov r12, rsi
    r12 = v3837;

    // 0x180b81a52: xor r12, r11
    r12 = t7;

    // 0x180b81a55: imul r12, r11
    r12 = t8;

    // 0x180b81a59: mov rcx, r12
    rcx = v3895;

    // 0x180b81a5c: shr rcx, 0x3c
    rcx = t9;

    // 0x180b81a60: mov rax, r12
    rax = v3895;

    // 0x180b81a63: shr rax, 0x20
    rax = t10;

    // 0x180b81a67: shr rax, cl
    rax = t11;

    // 0x180b81a6a: imul rdx, rdi
    rdx = t12;

    // 0x180b81a6e: xor rax, r12
    rax = t13;

    // 0x180b81a71: imul rax, r11
    rax = t14;

    // 0x180b81a75: xor rdx, rax
    rdx = t15;

    // 0x180b81a82: mov rbx, rsi
    rbx = v3837;

    // 0x180b81a85: xor rbx, rdi
    rbx = t16;

    // 0x180b81a88: imul rbx, rdi
    rbx = t17;

    // 0x180b81a8c: mov rcx, rbx
    rcx = v3957;

    // 0x180b81a8f: shr rcx, 0x3c
    rcx = t18;

    // 0x180b81a93: mov r12, rbx
    r12 = v3957;

    // 0x180b81a96: shr r12, 0x20
    r12 = t19;

    // 0x180b81a9a: shr r12, cl
    r12 = t20;

    // 0x180b81aa7: add r13, rdx
    r13 = t21;

    // 0x180b81aaa: xor r12, rbx
    r12 = t22;

    // 0x180b81aad: imul r12, rdi
    r12 = t23;

    // 0x180b81ab1: xor r12, rax
    r12 = t24;

    // 0x180b81abe: xor rdi, r12
    rdi = t25;

    // 0x180b81acb: mov rbx, rsi
    rbx = v3837;

    // 0x180b81ad5: xor rbx, rdx
    rbx = t26;

    // 0x180b81ad8: imul rbx, rdx
    rbx = t27;

    // 0x180b81adc: mov rcx, rbx
    rcx = v4045;

    // 0x180b81adf: shr rcx, 0x3c
    rcx = t28;

    // 0x180b81ae3: mov r12, rbx
    r12 = v4045;

    // 0x180b81ae6: shr r12, 0x20
    r12 = t29;

    // 0x180b81aea: shr r12, cl
    r12 = t30;

    // 0x180b81aed: xor r12, rbx
    r12 = t31;

    // 0x180b81af0: imul r12, rdx
    r12 = t32;

    // 0x180b81af4: xor r12, rax
    r12 = t33;

    // 0x180b81b01: xor rcx, r12
    rcx = t34;

    // 0x180b81b06: or rcx, rdi
    rcx = t35;

    // 0x180b81b09: sete dl
    rdx = t36;

    // 0x180b81b16: mov rbx, rsi
    rbx = v3837;

    // 0x180b81b19: xor rbx, rdi
    rbx = t37;

    // 0x180b81b1c: imul rbx, rdi
    rbx = t38;

    // 0x180b81b20: mov rcx, rbx
    rcx = v4128;

    // 0x180b81b23: shr rcx, 0x3c
    rcx = t39;

    // 0x180b81b27: mov r12, rbx
    r12 = v4128;

    // 0x180b81b2a: shr r12, 0x20
    r12 = t40;

    // 0x180b81b2e: shr r12, cl
    r12 = t41;

    // 0x180b81b31: xor r12, rbx
    r12 = t42;

    // 0x180b81b34: imul r12, rdi
    r12 = t43;

    // 0x180b81b38: xor r12, rax
    r12 = t44;

    // 0x180b81b4d: sete dil
    rdi = t45;

    // 0x180b81b51: and edi, edx
    rdi = t46;

    // 0x180b81b5a: mov r11, qword ptr [r14 + 0x170]
    r11 = v2411;

    // 0x180b81b6b: mov r12, r11
    r12 = v4208;

    // 0x180b81b6e: xor r12, r10
    r12 = v4210;

    // 0x180b81b75: mov rcx, r12
    rcx = v4221;

    // 0x180b81b7c: mov rax, r12
    rax = v4221;

    // 0x180b81b90: mov rdx, r11
    rdx = v4208;

    // 0x180b81b93: xor rdx, rbx
    rdx = v4250;

    // 0x180b81b9a: mov rcx, rdx
    rcx = v4261;

    // 0x180b81ba1: mov rsi, rdx
    rsi = v4261;

    // 0x180b81bb9: imul r13, rdi
    r13 = t47;

    // 0x180b81bbd: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2794;

    // 0x180b81bd5: sub rdi, r13
    rdi = t48;

    // 0x180b81bd8: imul rdi, rcx
    rdi = v4338;

    // 0x180b81c02: mov rdx, r11
    rdx = v4208;

    // 0x180b81c05: xor rdx, rax
    rdx = v4386;

    // 0x180b81c0c: mov rcx, rdx
    rcx = v4397;

    // 0x180b81c13: mov rbx, rdx
    rbx = v4397;

    // 0x180b81c24: mov r10, qword ptr [r14]
    r10 = v2710;

    // 0x180b81c2e: mov r10, qword ptr [r14 + 0x38]
    r10 = v2050;

    // 0x180b81c39: mov r10, qword ptr [r14 + 0x78]
    r10 = v2048;

    // 0x180b81c41: mov r10, qword ptr [r14 + 0x80]
    r10 = v2049;

    // 0x180b81c4f: mov r10, qword ptr [r14 + 0xb8]
    r10 = v2054;

    // 0x180b81c5d: mov r10, qword ptr [r14 + 0xf0]
    r10 = v2247;

    // 0x180b81c68: mov r10, qword ptr [r14 + 0x120]
    r10 = v2058;

    // 0x180b81c73: mov r10, qword ptr [r14 + 0x138]
    r10 = v2053;

    // 0x180b81c81: mov r10, qword ptr [r14 + 0x178]
    r10 = v2057;

    // 0x180b81c99: mov r10, qword ptr [rbp - 8]
    r10 = v2916;

    // 0x180b81c9d: mov r14, qword ptr [rbp - 0x30]
    r14 = v2946;

    // 0x180b81cdf: mov rbx, r11
    rbx = v4208;

    // 0x180b81ce2: xor rbx, rdx
    rbx = v4627;

    // 0x180b81ce9: mov rcx, rbx
    rcx = v4649;

    // 0x180b81cf0: mov r12, rbx
    r12 = v4649;

    // 0x180b81d20: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3006;

    // 0x180b81d24: mov rax, qword ptr [rax + rdx]
    rax = v4558;

    // 0x180b81d39: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3066;

    // 0x180b81d3d: mov rax, qword ptr [rax + rdx]
    rax = v4558;

    // 0x180b81d52: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3126;

    // 0x180b81d56: mov rax, qword ptr [rax + rdx]
    rax = v4558;

    // 0x180b81d68: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3186;

    // 0x180b81d6c: mov rax, qword ptr [rax + rdx]
    rax = v4558;

    // 0x180b81d81: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3244;

    // 0x180b81d85: mov rax, qword ptr [rax + rdx]
    rax = v4558;

    // 0x180b81d9a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3460;

    // 0x180b81d9e: mov rax, qword ptr [rax + rdx]
    rax = v4558;

    // 0x180b81db0: mov rax, qword ptr [rax + r9]
    rax = v4558;

    // 0x180b81dc2: mov r9, qword ptr [rax + r8]
    r9 = v4558;

    // 0x180b81ddb: mov r10, rcx
    r10 = v4860;

    // 0x180b81dec: xor r11, rax
    r11 = v4880;

    // 0x180b81df3: mov rcx, r11
    rcx = v4889;

    // 0x180b81dfa: mov r8, r11
    r8 = v4889;

    // 0x180b81e12: add rdi, r13
    rdi = t49;

    // 0x180b81e15: mov rax, r8
    rax = v4929;

    // 0x180b81e18: sub rax, rdi
    rax = t50;

    // 0x180b81e25: add rsi, rax
    rsi = t51;

    // 0x180b81e36: mov r8, r9
    r8 = v4839;

    // 0x180b81e40: mov rcx, r8
    rcx = v4990;

    // 0x180b81e47: mov rdx, r8
    rdx = v4990;

    // 0x180b81e51: add rsi, rdi
    rsi = v4947;

    // 0x180b81e65: mov r8, r9
    r8 = v4839;

    // 0x180b81e6f: mov rcx, r8
    rcx = v5049;

    // 0x180b81e76: mov rax, r8
    rax = v5049;

    // 0x180b81e97: mov r10, rcx
    r10 = v5098;

    // 0x180b81eab: mov rdi, r9
    rdi = v4839;

    // 0x180b81eae: mov r11, r9
    r11 = v4839;

    // 0x180b81eb8: mov rcx, rdi
    rcx = v5131;

    // 0x180b81ebf: mov r8, rdi
    r8 = v5131;

    // 0x180b81ee7: mov r12, qword ptr [rbp - 0x18]
    r12 = v2794;

    // 0x180b81eee: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2843;

    // 0x180b81eff: sub rbx, rsi
    rbx = t52;

    // 0x180b81f06: imul rbx, r13
    rbx = v5213;

    // 0x180b81f0a: mov rcx, r10
    rcx = v5105;

    // 0x180b81f2b: mov rcx, r9
    rcx = v5265;

    // 0x180b81f32: mov r10, r9
    r10 = v5265;

    // 0x180b81f68: mov r8, rdi
    r8 = v5338;

    // 0x180b81f79: mov rdi, r11
    rdi = v5122;

    // 0x180b81f83: mov rcx, rdi
    rcx = v5369;

    // 0x180b81f8a: mov r9, rdi
    r9 = v5369;

    // 0x180b81fa2: mov rax, r9
    rax = v5409;

    // 0x180b81fa5: sub rax, rsi
    rax = t53;

    // 0x180b81fa8: sub rax, rbx
    rax = t54;

    // 0x180b81fb5: add r9, rax
    r9 = t55;

    // 0x180b81fbc: lea rax, [rbx + r9]
    rax = v5223;

    // 0x180b81fc0: add rax, rsi
    rax = t56;

    // 0x180b81fcd: mov r14, qword ptr [rbp - 0x28]
    r14 = v4515;

    // 0x180b81fd1: mov r10, r14
    r10 = v5471;

    // 0x180b81fd4: xor r10, rdi
    r10 = t57;

    // 0x180b81fd7: imul r10, rdi
    r10 = t58;

    // 0x180b81fdb: mov rcx, r10
    rcx = v5482;

    // 0x180b81fde: shr rcx, 0x3c
    rcx = t59;

    // 0x180b81fe2: mov r11, r10
    r11 = v5482;

    // 0x180b81fe5: shr r11, 0x20
    r11 = t60;

    // 0x180b81fe9: shr r11, cl
    r11 = t61;

    // 0x180b81ff6: sub r8, rax
    r8 = t62;

    // 0x180b81ff9: xor r11, r10
    r11 = t63;

    // 0x180b81ffc: imul r11, rdi
    r11 = t64;

    // 0x180b8200a: mov rdi, r14
    rdi = v5471;

    // 0x180b8200d: xor rdi, rax
    rdi = t65;

    // 0x180b82010: imul rdi, rax
    rdi = t66;

    // 0x180b82014: mov rcx, rdi
    rcx = v5543;

    // 0x180b82017: shr rcx, 0x3c
    rcx = t67;

    // 0x180b8201b: mov r10, rdi
    r10 = v5543;

    // 0x180b8201e: shr r10, 0x20
    r10 = t68;

    // 0x180b82022: shr r10, cl
    r10 = t69;

    // 0x180b82025: xor r10, rdi
    r10 = t70;

    // 0x180b82028: imul r10, rax
    r10 = t71;

    // 0x180b8202c: xor r10, r11
    r10 = t72;

    // 0x180b82039: xor rax, r10
    rax = t73;

    // 0x180b82046: mov r10, r14
    r10 = v5471;

    // 0x180b82049: xor r10, rdi
    r10 = t74;

    // 0x180b8204c: imul r10, rdi
    r10 = t75;

    // 0x180b82050: mov rcx, r10
    rcx = v5610;

    // 0x180b82053: shr rcx, 0x3c
    rcx = t76;

    // 0x180b82057: mov r15, r10
    r15 = v5610;

    // 0x180b8205a: shr r15, 0x20
    r15 = t77;

    // 0x180b8205e: shr r15, cl
    r15 = t78;

    // 0x180b82061: xor r15, r10
    r15 = t79;

    // 0x180b82064: imul r15, rdi
    r15 = t80;

    // 0x180b82068: xor r15, r11
    r15 = t81;

    // 0x180b82075: xor rcx, r15
    rcx = t82;

    // 0x180b8207b: mov r15, qword ptr [rbp - 0x20]
    r15 = v2868;

    // 0x180b82086: imul r8, r10
    r8 = v5513;

    // 0x180b8208a: or rcx, rax
    rcx = t83;

    // 0x180b8208d: sete dl
    rdx = t84;

    // 0x180b82090: and dl, r15b
    rdx = t85;

    // 0x180b8209d: mov rax, r14
    rax = v5471;

    // 0x180b820a0: xor rax, rdi
    rax = t86;

    // 0x180b820a3: imul rax, rdi
    rax = t87;

    // 0x180b820a7: mov rcx, rax
    rcx = v5710;

    // 0x180b820aa: shr rcx, 0x3c
    rcx = t88;

    // 0x180b820ae: mov r15, rax
    r15 = v5710;

    // 0x180b820b1: shr r15, 0x20
    r15 = t89;

    // 0x180b820b5: shr r15, cl
    r15 = t90;

    // 0x180b820b8: xor r15, rax
    r15 = t91;

    // 0x180b820bb: imul r15, rdi
    r15 = t92;

    // 0x180b820bf: xor r15, r11
    r15 = t93;

    // 0x180b820d2: sete r12b
    r12 = t94;

    // 0x180b820e0: xor r14, rax
    r14 = t95;

    // 0x180b820e3: imul r14, rax
    r14 = t96;

    // 0x180b820e7: mov rcx, r14
    rcx = v5785;

    // 0x180b820ea: shr rcx, 0x3c
    rcx = t97;

    // 0x180b820ee: mov r15, r14
    r15 = v5785;

    // 0x180b820f1: shr r15, 0x20
    r15 = t98;

    // 0x180b820f5: shr r15, cl
    r15 = t99;

    // 0x180b820f8: movzx ecx, dl
    rcx = t100;

    // 0x180b820fb: and r12d, ecx
    r12 = t101;

    // 0x180b820fe: xor r15, r14
    r15 = t102;

    // 0x180b82101: imul r15, rax
    r15 = t103;

    // 0x180b82105: xor r15, r11
    r15 = t104;

    // 0x180b82108: sub r15, rsi
    r15 = t105;

    // 0x180b8210b: sub r15, rbx
    r15 = t106;

    // 0x180b8210e: sub r15, r8
    r15 = t107;

    // 0x180b82111: sub r15, r9
    r15 = v5860;

    // 0x180b8211e: add rax, r15
    rax = t108;

    // 0x180b82121: add rsi, qword ptr [rbp - 0xd0]
    rsi = t109;

    // 0x180b82128: add rsi, rbx
    rsi = t110;

    // 0x180b8212b: add rsi, r9
    rsi = v5894;

    // 0x180b8212e: add rsi, r8
    rsi = t111;

    // 0x180b8213b: add rcx, rsi
    rcx = t112;

    // 0x180b8213e: imul rax, r12
    rax = t113;

    // 0x180b82142: add rcx, rax
    rcx = t114;

    // 0x180b82149: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4860;

    // 0x180b8214d: mov rcx, rdx
    rcx = v5951;

    // 0x180b82150: mov r14, qword ptr [rbp - 0xf8]
    r14 = v3837;

    // 0x180b82177: or r12, r10
    r12 = t115;

    // 0x180b8217a: add rax, r14
    rax = v5955;

    // 0x180b8217d: or r13, qword ptr [rbp - 0x38]
    r13 = v5221;

    // 0x180b82181: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4758;

    // 0x180b82185: sub rcx, r14
    rcx = t116;

    // 0x180b82188: add rcx, rsi
    rcx = v5997;

    // 0x180b8218b: imul rcx, r13
    rcx = v6005;

    // 0x180b8218f: mov r8, r13
    r8 = v5988;

    // 0x180b82196: add rax, rcx
    rax = t117;

    // 0x180b82199: sub rsi, rcx
    rsi = t118;

    // 0x180b8219c: imul rsi, r12
    rsi = t119;

    // 0x180b821a0: add rsi, rax
    rsi = t120;

    // 0x180b821b8: mov r15, qword ptr [rbp - 0x98]
    r15 = v4489;

    // 0x180b821bf: sub rax, r15
    rax = t121;

    // 0x180b821cc: add rcx, rax
    rcx = t122;

    // 0x180b821cf: mov rax, rdx
    rax = v5951;

    // 0x180b821d2: mov r13, qword ptr [rbp - 0xb8]
    r13 = v4318;

    // 0x180b821d9: or rax, r13
    rax = v6100;

    // 0x180b821e0: imul rcx, rax
    rcx = v6090;

    // 0x180b821e4: or r8, r12
    r8 = t123;

    // 0x180b821e7: mov rax, qword ptr [rbp - 0xa0]
    rax = v4450;

    // 0x180b821ee: sub rax, r15
    rax = t124;

    // 0x180b821f1: sub rax, rcx
    rax = t125;

    // 0x180b821f4: add rcx, r15
    rcx = t126;

    // 0x180b821f7: imul rax, r8
    rax = t127;

    // 0x180b821fb: add rax, rcx
    rax = t128;

    // 0x180b8220a: mov edi, r14d
    rdi = t129;

    // 0x180b8220d: and edi, edx
    rdi = t130;

    // 0x180b8220f: mov eax, r14d
    rax = t131;

    // 0x180b82212: and eax, 0x1cdb8e82
    rax = t132;

    // 0x180b82217: add eax, eax
    rax = t133;

    // 0x180b82219: lea ebx, [r14 + 0x5cdb8e82]
    rbx = t134;

    // 0x180b82220: and ebx, edx
    rbx = t135;

    // 0x180b82222: neg eax
    rax = t136;

    // 0x180b82224: add eax, r14d
    rax = t137;

    // 0x180b82227: add eax, 0x5cdb8e82
    rax = t138;

    // 0x180b8222c: and eax, edx
    rax = t139;

    // 0x180b8222e: mov rcx, r14
    rcx = v5955;

    // 0x180b82231: shr rcx, 0x1f
    rcx = t140;

    // 0x180b82235: mov esi, ecx
    rsi = t141;

    // 0x180b82237: and esi, edx
    rsi = t142;

    // 0x180b82239: mov r10, r14
    r10 = v5955;

    // 0x180b8223c: shr r10, 0x1e
    r10 = t143;

    // 0x180b82240: and r10d, 0x45950ae1
    r10 = t144;

    // 0x180b8224c: seta r9b
    r9 = t145;

    // 0x180b82252: adc ecx, 0x22ca8570
    rcx = t146;

    // 0x180b82258: mov r11d, ecx
    r11 = t146;

    // 0x180b8225b: sub r11d, r10d
    r11 = t147;

    // 0x180b8225e: sub r11d, r9d
    r11 = t148;

    // 0x180b82261: mov edi, r11d
    rdi = t148;

    // 0x180b82264: shl r11, 0x1f
    r11 = t149;

    // 0x180b82268: or rax, r11
    rax = t150;

    // 0x180b8226b: and edi, edx
    rdi = t151;

    // 0x180b8226d: and ecx, edx
    rcx = t152;

    // 0x180b8226f: mov r11, r14
    r11 = v5955;

    // 0x180b82272: mov rdx, r14
    rdx = v5955;

    // 0x180b82275: shr rdx, 0x3e
    rdx = t153;

    // 0x180b82279: shr r11, 0x3d
    r11 = t154;

    // 0x180b8227d: and r11b, 2
    r11 = t155;

    // 0x180b82281: add r10d, r9d
    r10 = t156;

    // 0x180b82284: neg r10d
    r10 = t157;

    // 0x180b8228e: sete bl
    rbx = t158;

    // 0x180b82291: and r9b, bl
    r9 = t159;

    // 0x180b82296: seta bl
    rbx = t160;

    // 0x180b82299: or bl, r9b
    rbx = t161;

    // 0x180b8229c: or bl, r11b
    rbx = t162;

    // 0x180b822a1: adc dl, 0
    rdx = t163;

    // 0x180b822ae: and rcx, rax
    rcx = t164;

    // 0x180b822b1: sub dl, bl
    rdx = t165;

    // 0x180b822b3: inc dl
    rdx = t166;

    // 0x180b822b5: movzx eax, dl
    rax = t167;

    // 0x180b822b8: shl rax, 0x3e
    rax = t168;

    // 0x180b822bc: or rcx, rax
    rcx = t169;

    // 0x180b822c9: imul rax, rcx
    rax = t170;

    // 0x180b822cd: mov rdx, qword ptr [rbp - 8]
    rdx = v4809;

    // 0x180b822d1: sub rcx, rdx
    rcx = t171;

    // 0x180b822d4: mov rdi, r13
    rdi = v6100;

    // 0x180b822d7: imul rcx, r13
    rcx = v6531;

    // 0x180b822db: add rcx, rdx
    rcx = t172;

    // 0x180b822de: sub rax, rcx
    rax = t173;

    // 0x180b822e1: mov r10, qword ptr [rbp - 0x10]
    r10 = v4860;

    // 0x180b822e9: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4463;

    // 0x180b822ed: sub rdx, rcx
    rdx = t174;

    // 0x180b822f0: mov esi, dword ptr [rbp - 0xc8]
    rsi = t175;

    // 0x180b822f6: sub rsi, rcx
    rsi = t176;

    // 0x180b822f9: add rcx, rax
    rcx = v6545;

    // 0x180b822fc: sub rdx, rax
    rdx = v6569;

    // 0x180b822ff: sub rsi, rax
    rsi = v6580;

    // 0x180b82302: mov rax, rdx
    rax = v6596;

    // 0x180b82305: mov r13, qword ptr [rbp - 0x20]
    r13 = v5988;

    // 0x180b82309: imul rax, r13
    rax = v6612;

    // 0x180b8230d: add rcx, rax
    rcx = t177;

    // 0x180b82310: sub rsi, rax
    rsi = t178;

    // 0x180b82313: imul rsi, r12
    rsi = t179;

    // 0x180b82317: add rsi, rcx
    rsi = t180;

    // 0x180b8231e: mov rax, qword ptr [rbp - 0xa8]
    rax = v4476;

    // 0x180b82325: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4839;

    // 0x180b82329: sub rax, rcx
    rax = t181;

    // 0x180b8232c: imul rax, r8
    rax = t182;

    // 0x180b82330: mov rsi, rax
    rsi = v6671;

    // 0x180b82333: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5314;

    // 0x180b82341: mov r9, qword ptr [rbp - 0x18]
    r9 = v2794;

    // 0x180b8234a: add rsi, rcx
    rsi = t183;

    // 0x180b82354: mov r14, qword ptr [rbp - 0x50]
    r14 = v4824;

    // 0x180b82358: sub r15, r14
    r15 = t184;

    // 0x180b8235b: mov bl, byte ptr [rbp - 0x88]
    rbx = t185;

    // 0x180b8236d: mov rdx, r10
    rdx = v6561;

    // 0x180b82370: mov r8, r10
    r8 = v6561;

    // 0x180b82373: mov r10, qword ptr [rbp - 0x60]
    r10 = v4502;

    // 0x180b82389: add rsi, r10
    rsi = v6743;

    // 0x180b8238c: mov r11, qword ptr [rbp - 0x108]
    r11 = v4724;

    // 0x180b82393: sub r11, r10
    r11 = t186;

    // 0x180b823a4: add r11, r10
    r11 = v6765;

    // 0x180b823a7: imul r11, r13
    r11 = v6779;

    // 0x180b823ab: add rsi, r11
    rsi = t187;

    // 0x180b823ae: sub r10, r11
    r10 = t188;

    // 0x180b823b1: imul r10, r12
    r10 = t189;

    // 0x180b823b5: add r10, rsi
    r10 = t190;

    // 0x180b823c3: or rax, r12
    rax = v5973;

    // 0x180b823c6: mov rbx, r12
    rbx = v5973;

    // 0x180b823c9: mov rcx, r15
    rcx = v6713;

    // 0x180b823cc: imul rcx, rax
    rcx = t191;

    // 0x180b823d0: mov rsi, r14
    rsi = v6711;

    // 0x180b823d3: add rcx, r14
    rcx = t192;

    // 0x180b823e7: mov r12, qword ptr [rbp - 0x80]
    r12 = v3687;

    // 0x180b823f2: mov rdx, r12
    rdx = v6890;

    // 0x180b823f5: imul rdx, rdi
    rdx = v6898;

    // 0x180b82403: mov rdi, qword ptr [rbp - 0x110]
    rdi = v4792;

    // 0x180b8240d: add rsi, rcx
    rsi = v6904;

    // 0x180b82410: sub rdi, rcx
    rdi = v6926;

    // 0x180b82413: add rcx, rdx
    rcx = v6900;

    // 0x180b82419: imul rdi, r13
    rdi = v6942;

    // 0x180b8242a: imul r12, rbx
    r12 = t193;

    // 0x180b8242e: add r12, rsi
    r12 = t194;

    // 0x180b82431: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4515;

    // 0x180b82435: mov rdx, rdi
    rdx = v7009;

    // 0x180b82438: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4775;

    // 0x180b8243f: sub rdx, rcx
    rdx = t195;

    // 0x180b82442: imul rdx, rax
    rdx = t196;

    // 0x180b82446: add rdx, rcx
    rdx = t197;

    // 0x180b82450: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4528;

    // 0x180b82469: add rcx, rdx
    rcx = v7046;

    // 0x180b8246c: mov rsi, qword ptr [rbp - 8]
    rsi = v4809;

    // 0x180b82470: sub rsi, rdx
    rsi = t198;

    // 0x180b82481: add rsi, rdx
    rsi = v7068;

    // 0x180b82484: imul rsi, r13
    rsi = v7082;

    // 0x180b82488: add rcx, rsi
    rcx = t199;

    // 0x180b8248b: sub rdx, rsi
    rdx = t200;

    // 0x180b8248e: imul rdx, rbx
    rdx = t201;

    // 0x180b82492: add rdx, rcx
    rdx = t202;

    // 0x180b82499: mov rax, qword ptr [rbp - 0x128]
    rax = v4605;

    // 0x180b824a0: or rax, qword ptr [rbp - 0x90]
    rax = v7133;

    // 0x180b824a7: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4841;

    // 0x180b824ae: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4373;

    // 0x180b824c6: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4208;

    // 0x180b824ea: add r8, rcx
    r8 = v7166;

    // 0x180b8250c: mov rsi, rdx
    rsi = v7164;

    // 0x180b8250f: mov rcx, rdx
    rcx = v7164;

    // 0x180b82516: or rax, rcx
    rax = v7244;

    // 0x180b82519: lea rdx, [rax + rdi]
    rdx = v7009;

    // 0x180b82520: mov rcx, rdx
    rcx = v7258;

    // 0x180b82523: sub rdx, rax
    rdx = v7258;

    // 0x180b8252e: mov r13, rsi
    r13 = v7240;

    // 0x180b8253b: mov rsi, rdi
    rsi = v7009;

    // 0x180b8253e: and rsi, rax
    rsi = t203;

    // 0x180b82541: and rcx, rax
    rcx = t204;

    // 0x180b82544: shr rdi, 0x21
    rdi = t205;

    // 0x180b82548: mov r8, rdi
    r8 = v7312;

    // 0x180b82557: adc r13d, r8d
    r13 = t206;

    // 0x180b8255a: and rdx, rax
    rdx = t207;

    // 0x180b82560: sbb r13d, edi
    r13 = t206;

    // 0x180b82563: mov rdi, r13
    rdi = v7369;

    // 0x180b82566: shl rdi, 0x21
    rdi = t208;

    // 0x180b8256a: or rdi, rdx
    rdi = t209;

    // 0x180b82572: mov r9, rdi
    r9 = v7386;

    // 0x180b82575: and r9, rdx
    r9 = t210;

    // 0x180b82578: shr rdi, 0x15
    rdi = t211;

    // 0x180b8257c: and rdi, rdx
    rdi = t212;

    // 0x180b8257f: imul rdx, r9, 0xb6ac0
    rdx = t213;

    // 0x180b82586: mov r8, rdx
    r8 = v7418;

    // 0x180b82589: shl r8, 0x15
    r8 = t214;

    // 0x180b8258d: imul rcx, r9, 0x18e353
    rcx = t215;

    // 0x180b82598: add r8, rcx
    r8 = t216;

    // 0x180b8259b: imul rsi, rdi, 0x18e353
    rsi = t217;

    // 0x180b825a2: mov r11, rsi
    r11 = v7454;

    // 0x180b825a5: shl r11, 0x15
    r11 = t218;

    // 0x180b825a9: add r11, r8
    r11 = t219;

    // 0x180b825b6: and r8, r10
    r8 = t220;

    // 0x180b825b9: and r10, r11
    r10 = t221;

    // 0x180b825bc: mov ebx, r11d
    rbx = t222;

    // 0x180b825bf: and ebx, 0x30460cb9
    rbx = t223;

    // 0x180b825c5: add rbx, rbx
    rbx = t224;

    // 0x180b825cd: add r11, rcx
    r11 = t225;

    // 0x180b825d0: mov r14, r11
    r14 = v7512;

    // 0x180b825d3: sub r11, rbx
    r11 = t226;

    // 0x180b825d6: and r14, rax
    r14 = t227;

    // 0x180b825d9: and r11, rax
    r11 = t228;

    // 0x180b825e2: seta r15b
    r15 = t229;

    // 0x180b825e6: mov rcx, r10
    rcx = v7484;

    // 0x180b825e9: shr rcx, 0x21
    rcx = t230;

    // 0x180b825ed: mov eax, r13d
    rax = t206;

    // 0x180b825f0: shr eax, 9
    rax = t231;

    // 0x180b825f3: and eax, 0x1fffff
    rax = t232;

    // 0x180b825f8: shr rdx, 0x15
    rdx = t233;

    // 0x180b825fc: shr rsi, 0x15
    rsi = t234;

    // 0x180b82600: shr r13d, 0x1e
    r13 = t235;

    // 0x180b82604: and r13d, 1
    r13 = t236;

    // 0x180b82608: imul ebx, r13d, 0x6a600000
    rbx = t237;

    // 0x180b82616: seta r13b
    r13 = t238;

    // 0x180b8261a: imul eax, eax, 0x5818e353
    rax = t239;

    // 0x180b82620: add eax, ebx
    rax = t240;

    // 0x180b82622: imul ebx, r9d, 0xffea0908
    rbx = t241;

    // 0x180b82629: add eax, ebx
    rax = t242;

    // 0x180b8262b: imul edi, edi, 0x210b6ac0
    rdi = t243;

    // 0x180b82631: add eax, edi
    rax = t244;

    // 0x180b82633: add edx, eax
    rdx = t245;

    // 0x180b82635: add esi, edx
    rsi = t246;

    // 0x180b8263a: adc r13d, esi
    r13 = t247;

    // 0x180b8263d: shr r10, 0x20
    r10 = t248;

    // 0x180b82641: mov eax, r13d
    rax = t247;

    // 0x180b82644: shl r13d, 0xa
    r13 = t249;

    // 0x180b82648: or r10d, r13d
    r10 = t250;

    // 0x180b8264b: and r10d, 0x1a749c4e
    r10 = t251;

    // 0x180b82652: or r10d, r15d
    r10 = t252;

    // 0x180b82655: shl eax, 9
    rax = t253;

    // 0x180b82660: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3884;

    // 0x180b82667: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5932;

    // 0x180b8266e: mov rsi, qword ptr [rbp - 0x100]
    rsi = v6050;

    // 0x180b82679: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v6161;

    // 0x180b82684: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6640;

    // 0x180b8268c: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v6692;

    // 0x180b8269a: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6863;

    // 0x180b826a8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6811;

    // 0x180b826ba: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7027;

    // 0x180b826c8: mov rsi, qword ptr [rbp - 8]
    rsi = v7114;

    // 0x180b826d3: mov r12, rdx
    r12 = v7776;

    // 0x180b826d6: adc ecx, eax
    rcx = t254;

    // 0x180b826d8: sub ecx, r10d
    rcx = t255;

    // 0x180b826db: add r11, qword ptr [rbp - 0x80]
    r11 = v7537;

    // 0x180b826df: add ecx, 0xd3a4e27
    rcx = t256;

    // 0x180b826e5: shl rcx, 0x21
    rcx = t257;

    // 0x180b826e9: add r11, rcx
    r11 = t258;

    // 0x180b826ec: add r11, qword ptr [rbp - 0xb0]
    r11 = v7950;

    // 0x180b826f3: mov r10, qword ptr [rbp - 0xd8]
    r10 = v6853;

    // 0x180b826fa: imul r11, r10
    r11 = t259;

    // 0x180b826fe: add r11, qword ptr [rbp - 0x90]
    r11 = v7968;

    // 0x180b82712: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4541;

    // 0x180b82719: sub rcx, rax
    rcx = v7993;

    // 0x180b8271c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6102;

    // 0x180b82720: imul rsi, rcx
    rsi = v7995;

    // 0x180b82724: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4741;

    // 0x180b8272b: sub rdx, rax
    rdx = v8009;

    // 0x180b8272e: add rax, rsi
    rax = v8005;

    // 0x180b82731: sub rdx, rsi
    rdx = t260;

    // 0x180b82734: sub rcx, rsi
    rcx = t261;

    // 0x180b82737: mov r8, qword ptr [rbp - 0x20]
    r8 = v5988;

    // 0x180b8273b: imul rdx, r8
    rdx = v8027;

    // 0x180b8273f: add rax, rdx
    rax = t262;

    // 0x180b82742: sub rcx, rdx
    rcx = t263;

    // 0x180b82745: imul rcx, r10
    rcx = t264;

    // 0x180b82749: add rcx, rax
    rcx = t265;

    // 0x180b82754: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4437;

    // 0x180b8275b: mov rax, qword ptr [rbp - 0x78]
    rax = v4929;

    // 0x180b82762: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4839;

    // 0x180b82769: mov rsi, rax
    rsi = v8092;

    // 0x180b82786: imul rax, r8
    rax = v8114;

    // 0x180b827cb: mov r9, qword ptr [rbp - 0x148]
    r9 = v3323;

    // 0x180b827e2: add rcx, rax
    rcx = v8211;

    // 0x180b827f7: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4190;

    // 0x180b827fe: imul rax, rcx
    rax = t266;

    // 0x180b8280c: imul rdx, rcx
    rdx = t267;

    // 0x180b8281a: add rcx, rdx
    rcx = t268;

    // 0x180b8281d: imul rcx, qword ptr [rbp - 0xb8]
    rcx = v8254;

    // 0x180b82825: sub rdx, rcx
    rdx = t269;

    // 0x180b82832: add rsi, rdx
    rsi = t270;

    // 0x180b8283a: sub rdx, rsi
    rdx = v8266;

    // 0x180b82847: add rdi, rdx
    rdi = t271;

    // 0x180b8284a: imul rdi, r8
    rdi = v8298;

    // 0x180b8284e: sub rdx, rdi
    rdx = t272;

    // 0x180b8285b: add r8, rdx
    r8 = t273;

    // 0x180b8285e: imul r8, r10
    r8 = t274;

    // 0x180b82862: add rax, r9
    rax = t275;

    // 0x180b82865: add rax, rcx
    rax = t276;

    // 0x180b82868: add rax, rsi
    rax = v8340;

    // 0x180b8286b: add rax, rdi
    rax = t277;

    // 0x180b8286e: add rax, r8
    rax = t278;

    // 0x180b8287b: add rcx, rax
    rcx = t279;

    // 0x180b8287e: add rcx, rbx
    rcx = t280;

    // 0x180b82888: pop rbp
    rbp = v2057;

    // 0x1803e333f: mov rsp, r12
    rsp = v7906;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7791;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7804;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7817;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7830;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7843;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7856;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7001;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7880;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7893;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7972;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8069;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803e334f: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t281;
    *(uint8_t*)0x7fff001fee4e = t282;
    *(uint8_t*)0x7fff001fee4d = t283;
    *(uint8_t*)0x7fff001fee4c = t284;
    *(uint8_t*)0x7fff001fee4b = t285;
    *(uint8_t*)0x7fff001fee4a = t286;
    *(uint8_t*)0x7fff001fee49 = t287;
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
    *(uint8_t*)0x7fff001fee7f = t288;
    *(uint8_t*)0x7fff001fee7e = t289;
    *(uint8_t*)0x7fff001fee7d = t290;
    *(uint8_t*)0x7fff001fee7c = t291;
    *(uint8_t*)0x7fff001fee7b = t292;
    *(uint8_t*)0x7fff001fee7a = t293;
    *(uint8_t*)0x7fff001fee79 = t294;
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
    *(uint8_t*)0x7fff001fee27 = t295;
    *(uint8_t*)0x7fff001fee26 = t296;
    *(uint8_t*)0x7fff001fee25 = t297;
    *(uint8_t*)0x7fff001fee24 = t298;
    *(uint8_t*)0x7fff001fee23 = t299;
    *(uint8_t*)0x7fff001fee22 = t300;
    *(uint8_t*)0x7fff001fee21 = t301;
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
    *(uint8_t*)0x7fff001feebf = t302;
    *(uint8_t*)0x7fff001feebe = t303;
    *(uint8_t*)0x7fff001feebd = t304;
    *(uint8_t*)0x7fff001feebc = t305;
    *(uint8_t*)0x7fff001feebb = t306;
    *(uint8_t*)0x7fff001feeba = t307;
    *(uint8_t*)0x7fff001feeb9 = t308;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t309;
    *(uint8_t*)0x7fff001feec6 = t310;
    *(uint8_t*)0x7fff001feec5 = t311;
    *(uint8_t*)0x7fff001feec4 = t312;
    *(uint8_t*)0x7fff001feec3 = t313;
    *(uint8_t*)0x7fff001feec2 = t314;
    *(uint8_t*)0x7fff001feec1 = t315;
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
    *(uint8_t*)0x7fff001feee7 = t316;
    *(uint8_t*)0x7fff001feee6 = t317;
    *(uint8_t*)0x7fff001feee5 = t318;
    *(uint8_t*)0x7fff001feee4 = t319;
    *(uint8_t*)0x7fff001feee3 = t320;
    *(uint8_t*)0x7fff001feee2 = t321;
    *(uint8_t*)0x7fff001feee1 = t322;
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
    *(uint8_t*)0x7fff001feeff = t323;
    *(uint8_t*)0x7fff001feefe = t324;
    *(uint8_t*)0x7fff001feefd = t325;
    *(uint8_t*)0x7fff001feefc = t326;
    *(uint8_t*)0x7fff001feefb = t327;
    *(uint8_t*)0x7fff001feefa = t328;
    *(uint8_t*)0x7fff001feef9 = t329;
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
    *(uint8_t*)0x7fff001fef0f = t330;
    *(uint8_t*)0x7fff001fef0e = t331;
    *(uint8_t*)0x7fff001fef0d = t332;
    *(uint8_t*)0x7fff001fef0c = t333;
    *(uint8_t*)0x7fff001fef0b = t334;
    *(uint8_t*)0x7fff001fef0a = t335;
    *(uint8_t*)0x7fff001fef09 = t336;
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
    *(uint8_t*)0x7fff001fef37 = t337;
    *(uint8_t*)0x7fff001fef36 = t338;
    *(uint8_t*)0x7fff001fef35 = t339;
    *(uint8_t*)0x7fff001fef34 = t340;
    *(uint8_t*)0x7fff001fef33 = t341;
    *(uint8_t*)0x7fff001fef32 = t342;
    *(uint8_t*)0x7fff001fef31 = t343;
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
    *(uint8_t*)0x7fff001fef67 = t344;
    *(uint8_t*)0x7fff001fef66 = t345;
    *(uint8_t*)0x7fff001fef65 = t346;
    *(uint8_t*)0x7fff001fef64 = t347;
    *(uint8_t*)0x7fff001fef63 = t348;
    *(uint8_t*)0x7fff001fef62 = t349;
    *(uint8_t*)0x7fff001fef61 = t350;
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
    *(uint8_t*)0x7fff001fef7f = t351;
    *(uint8_t*)0x7fff001fef7e = t352;
    *(uint8_t*)0x7fff001fef7d = t353;
    *(uint8_t*)0x7fff001fef7c = t354;
    *(uint8_t*)0x7fff001fef7b = t355;
    *(uint8_t*)0x7fff001fef7a = t356;
    *(uint8_t*)0x7fff001fef79 = t357;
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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t358;
    *(uint8_t*)0x7fff001fefbe = t359;
    *(uint8_t*)0x7fff001fefbd = t360;
    *(uint8_t*)0x7fff001fefbc = t361;
    *(uint8_t*)0x7fff001fefbb = t362;
    *(uint8_t*)0x7fff001fefba = t363;
    *(uint8_t*)0x7fff001fefb9 = t364;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803da7bf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801bca95: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801bcaa6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b816cc: push rbp
    *(uint8_t*)0x7fff001fee37 = t358;
    *(uint8_t*)0x7fff001fee36 = t359;
    *(uint8_t*)0x7fff001fee35 = t360;
    *(uint8_t*)0x7fff001fee34 = t361;
    *(uint8_t*)0x7fff001fee33 = t362;
    *(uint8_t*)0x7fff001fee32 = t363;
    *(uint8_t*)0x7fff001fee31 = t364;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b81700: cmp r14, rax
    *(bytes<0>*)<sym> = 0x315e7f95160825e;

    // 0x180b81712: cmp r14, rax
    *(bytes<0>*)<sym> = 0x78e8b1648d856868;

    // 0x180b81726: cmp r14, rax
    *(bytes<0>*)<sym> = 0x78e8b1648d856867;

    // 0x180b81764: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v2916;

    // 0x180b81782: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2946;

    // 0x180b817b0: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3006;

    // 0x180b817de: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3066;

    // 0x180b8180c: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v3126;

    // 0x180b8183a: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v3186;

    // 0x180b81865: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3244;

    // 0x180b81882: cmp r14, rax
    *(bytes<0>*)<sym> = 0x8e9d186dc2875ec3;

    // 0x180b81888: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3289;

    // 0x180b8189b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x8e9d186dc2875ec4;

    // 0x180b81909: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v3460;

    // 0x180b8195d: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x7f;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xb6;
    *(uint64_t*)0x7fff001fece8 = v3323;

    // 0x180b8196a: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v2843;

    // 0x180b8197c: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2868;

    // 0x180b819aa: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0xfd;
    *(uint8_t*)0x7fff001fee1e = 0xc4;
    *(uint8_t*)0x7fff001fee1d = 0x4b;
    *(uint8_t*)0x7fff001fee1c = 0x54;
    *(uint8_t*)0x7fff001fee1b = 0xa6;
    *(uint8_t*)0x7fff001fee1a = 0x98;
    *(uint8_t*)0x7fff001fee19 = 0x79;
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x180b819b6: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v3687;

    // 0x180b81ace: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t365;
    *(uint8_t*)0x7fff001fed3e = t366;
    *(uint8_t*)0x7fff001fed3d = t367;
    *(uint8_t*)0x7fff001fed3c = t368;
    *(uint8_t*)0x7fff001fed3b = t369;
    *(uint8_t*)0x7fff001fed3a = t370;
    *(uint8_t*)0x7fff001fed39 = t371;
    *(uint64_t*)0x7fff001fed38 = v3837;

    // 0x180b81b45: cmp r12, rax
    *(bytes<0>*)<sym> = t372;

    // 0x180b81b51: and edi, edx
    *(bytes<0>*)<sym> = t373;

    // 0x180b81b53: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t374;
    *(uint8_t*)0x7fff001fecf6 = t375;
    *(uint8_t*)0x7fff001fecf5 = t376;
    *(uint8_t*)0x7fff001fecf4 = t377;
    *(uint8_t*)0x7fff001fecf3 = t378;
    *(uint8_t*)0x7fff001fecf2 = t379;
    *(uint8_t*)0x7fff001fecf1 = t380;
    *(uint64_t*)0x7fff001fecf0 = v4190;

    // 0x180b81bc4: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4318;

    // 0x180b81bf1: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4373;

    // 0x180b81c1d: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v3884;

    // 0x180b81c27: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x85;
    *(uint8_t*)0x7fff001fed66 = 0x46;
    *(uint8_t*)0x7fff001fed65 = 0x80;
    *(uint8_t*)0x7fff001fed64 = 0xf5;
    *(uint8_t*)0x7fff001fed63 = 0xf1;
    *(uint8_t*)0x7fff001fed62 = 0x4a;
    *(uint8_t*)0x7fff001fed61 = 0x90;
    *(uint64_t*)0x7fff001fed60 = v4437;

    // 0x180b81c32: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t381;
    *(uint8_t*)0x7fff001fed96 = t382;
    *(uint8_t*)0x7fff001fed95 = t383;
    *(uint8_t*)0x7fff001fed94 = t384;
    *(uint8_t*)0x7fff001fed93 = t385;
    *(uint8_t*)0x7fff001fed92 = t386;
    *(uint8_t*)0x7fff001fed91 = t387;
    *(uint64_t*)0x7fff001fed90 = v4450;

    // 0x180b81c3d: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t388;
    *(uint8_t*)0x7fff001fedde = t389;
    *(uint8_t*)0x7fff001feddd = t390;
    *(uint8_t*)0x7fff001feddc = t391;
    *(uint8_t*)0x7fff001feddb = t392;
    *(uint8_t*)0x7fff001fedda = t393;
    *(uint8_t*)0x7fff001fedd9 = t394;
    *(uint64_t*)0x7fff001fedd8 = v4463;

    // 0x180b81c48: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t395;
    *(uint8_t*)0x7fff001fed8e = t396;
    *(uint8_t*)0x7fff001fed8d = t397;
    *(uint8_t*)0x7fff001fed8c = t398;
    *(uint8_t*)0x7fff001fed8b = t399;
    *(uint8_t*)0x7fff001fed8a = t400;
    *(uint8_t*)0x7fff001fed89 = t401;
    *(uint64_t*)0x7fff001fed88 = v4476;

    // 0x180b81c56: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t402;
    *(uint8_t*)0x7fff001fed9e = t403;
    *(uint8_t*)0x7fff001fed9d = t404;
    *(uint8_t*)0x7fff001fed9c = t405;
    *(uint8_t*)0x7fff001fed9b = t406;
    *(uint8_t*)0x7fff001fed9a = t407;
    *(uint8_t*)0x7fff001fed99 = t408;
    *(uint64_t*)0x7fff001fed98 = v4489;

    // 0x180b81c64: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t409;
    *(uint8_t*)0x7fff001fedd6 = t410;
    *(uint8_t*)0x7fff001fedd5 = t411;
    *(uint8_t*)0x7fff001fedd4 = t412;
    *(uint8_t*)0x7fff001fedd3 = t413;
    *(uint8_t*)0x7fff001fedd2 = t414;
    *(uint8_t*)0x7fff001fedd1 = t415;
    *(uint64_t*)0x7fff001fedd0 = v4502;

    // 0x180b81c6f: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t416;
    *(uint8_t*)0x7fff001fee0e = t417;
    *(uint8_t*)0x7fff001fee0d = t418;
    *(uint8_t*)0x7fff001fee0c = t419;
    *(uint8_t*)0x7fff001fee0b = t420;
    *(uint8_t*)0x7fff001fee0a = t421;
    *(uint8_t*)0x7fff001fee09 = t422;
    *(uint64_t*)0x7fff001fee08 = v4515;

    // 0x180b81c7a: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t423;
    *(uint8_t*)0x7fff001fed16 = t424;
    *(uint8_t*)0x7fff001fed15 = t425;
    *(uint8_t*)0x7fff001fed14 = t426;
    *(uint8_t*)0x7fff001fed13 = t427;
    *(uint8_t*)0x7fff001fed12 = t428;
    *(uint8_t*)0x7fff001fed11 = t429;
    *(uint64_t*)0x7fff001fed10 = v4528;

    // 0x180b81c88: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t430;
    *(uint8_t*)0x7fff001fed6e = t431;
    *(uint8_t*)0x7fff001fed6d = t432;
    *(uint8_t*)0x7fff001fed6c = t433;
    *(uint8_t*)0x7fff001fed6b = t434;
    *(uint8_t*)0x7fff001fed6a = t435;
    *(uint8_t*)0x7fff001fed69 = t436;
    *(uint64_t*)0x7fff001fed68 = v4541;

    // 0x180b81ca1: mov qword ptr [rcx + r10], r14
    *(uint8_t*)0x7fff001fece7 = 0xec;
    *(uint8_t*)0x7fff001fece6 = 0x82;
    *(uint8_t*)0x7fff001fece5 = 0xcb;
    *(uint8_t*)0x7fff001fece4 = 0x10;
    *(uint8_t*)0x7fff001fece3 = 0x39;
    *(uint8_t*)0x7fff001fece2 = 0x2b;
    *(uint8_t*)0x7fff001fece1 = 0x62;
    *(uint64_t*)0x7fff001fece0 = v4558;

    // 0x180b81cc1: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4605;

    // 0x180b81cd8: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4208;

    // 0x180b81d13: cmp r12, rax
    *(bytes<0>*)<sym> = 0x505f50bb65861031;

    // 0x180b81d28: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xec;
    *(uint8_t*)0x7fff001fed2e = 0x82;
    *(uint8_t*)0x7fff001fed2d = 0xcb;
    *(uint8_t*)0x7fff001fed2c = 0x10;
    *(uint8_t*)0x7fff001fed2b = 0x39;
    *(uint8_t*)0x7fff001fed2a = 0x2b;
    *(uint8_t*)0x7fff001fed29 = 0x62;
    *(uint64_t*)0x7fff001fed28 = v4724;

    // 0x180b81d41: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xec;
    *(uint8_t*)0x7fff001fed06 = 0x82;
    *(uint8_t*)0x7fff001fed05 = 0xcb;
    *(uint8_t*)0x7fff001fed04 = 0x10;
    *(uint8_t*)0x7fff001fed03 = 0x39;
    *(uint8_t*)0x7fff001fed02 = 0x2b;
    *(uint8_t*)0x7fff001fed01 = 0x62;
    *(uint64_t*)0x7fff001fed00 = v4741;

    // 0x180b81d5a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4758;

    // 0x180b81d70: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xec;
    *(uint8_t*)0x7fff001fed1e = 0x82;
    *(uint8_t*)0x7fff001fed1d = 0xcb;
    *(uint8_t*)0x7fff001fed1c = 0x10;
    *(uint8_t*)0x7fff001fed1b = 0x39;
    *(uint8_t*)0x7fff001fed1a = 0x2b;
    *(uint8_t*)0x7fff001fed19 = 0x62;
    *(uint64_t*)0x7fff001fed18 = v4775;

    // 0x180b81d89: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xec;
    *(uint8_t*)0x7fff001fed26 = 0x82;
    *(uint8_t*)0x7fff001fed25 = 0xcb;
    *(uint8_t*)0x7fff001fed24 = 0x10;
    *(uint8_t*)0x7fff001fed23 = 0x39;
    *(uint8_t*)0x7fff001fed22 = 0x2b;
    *(uint8_t*)0x7fff001fed21 = 0x62;
    *(uint64_t*)0x7fff001fed20 = v4792;

    // 0x180b81da2: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4809;

    // 0x180b81db4: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xec;
    *(uint8_t*)0x7fff001fede6 = 0x82;
    *(uint8_t*)0x7fff001fede5 = 0xcb;
    *(uint8_t*)0x7fff001fede4 = 0x10;
    *(uint8_t*)0x7fff001fede3 = 0x39;
    *(uint8_t*)0x7fff001fede2 = 0x2b;
    *(uint8_t*)0x7fff001fede1 = 0x62;
    *(uint64_t*)0x7fff001fede0 = v4824;

    // 0x180b81dc9: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4841;

    // 0x180b81dde: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4860;

    // 0x180b81e0e: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0xfa;
    *(uint8_t*)0x7fff001fedbe = 0x81;
    *(uint8_t*)0x7fff001fedbd = 0x10;
    *(uint8_t*)0x7fff001fedbc = 0x3e;
    *(uint8_t*)0x7fff001fedbb = 0x72;
    *(uint8_t*)0x7fff001fedba = 0x4a;
    *(uint8_t*)0x7fff001fedb9 = 0xe2;
    *(uint64_t*)0x7fff001fedb8 = v4929;

    // 0x180b81e9a: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x1;
    *(uint8_t*)0x7fff001fed4e = 0x28;
    *(uint8_t*)0x7fff001fed4d = 0xd3;
    *(uint8_t*)0x7fff001fed4c = 0x12;
    *(uint8_t*)0x7fff001fed4b = 0x25;
    *(uint8_t*)0x7fff001fed4a = 0xdf;
    *(uint8_t*)0x7fff001fed49 = 0x30;
    *(uint64_t*)0x7fff001fed48 = v5098;

    // 0x180b81ee0: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x3f;
    *(uint8_t*)0x7fff001fed46 = 0xab;
    *(uint8_t*)0x7fff001fed45 = 0x9e;
    *(uint8_t*)0x7fff001fed44 = 0xa4;
    *(uint8_t*)0x7fff001fed43 = 0xd1;
    *(uint8_t*)0x7fff001fed42 = 0xc;
    *(uint8_t*)0x7fff001fed41 = 0xfb;
    *(uint64_t*)0x7fff001fed40 = v5180;

    // 0x180b81f20: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0xec;
    *(uint8_t*)0x7fff001fee06 = 0x82;
    *(uint8_t*)0x7fff001fee05 = 0xcb;
    *(uint8_t*)0x7fff001fee04 = 0x10;
    *(uint8_t*)0x7fff001fee03 = 0x39;
    *(uint8_t*)0x7fff001fee02 = 0x2b;
    *(uint8_t*)0x7fff001fee01 = 0x62;
    *(uint64_t*)0x7fff001fee00 = v4839;

    // 0x180b81f53: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x70;
    *(uint8_t*)0x7fff001fed56 = 0x5c;
    *(uint8_t*)0x7fff001fed55 = 0xe9;
    *(uint8_t*)0x7fff001fed54 = 0x69;
    *(uint8_t*)0x7fff001fed53 = 0x33;
    *(uint8_t*)0x7fff001fed52 = 0xf;
    *(uint8_t*)0x7fff001fed51 = 0x16;
    *(uint64_t*)0x7fff001fed50 = v5314;

    // 0x180b81f6b: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5338;

    // 0x180b81f9e: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x24;
    *(uint8_t*)0x7fff001fedc6 = 0x93;
    *(uint8_t*)0x7fff001fedc5 = 0xe5;
    *(uint8_t*)0x7fff001fedc4 = 0xaf;
    *(uint8_t*)0x7fff001fedc3 = 0xbb;
    *(uint8_t*)0x7fff001fedc2 = 0xd4;
    *(uint8_t*)0x7fff001fedc1 = 0xf8;
    *(uint64_t*)0x7fff001fedc0 = v5409;

    // 0x180b820cf: cmp r15, rax
    *(bytes<0>*)<sym> = t437;

    // 0x180b820f8: movzx ecx, dl
    *(bytes<0>*)<sym> = t438;
    *(bytes<0>*)<sym> = t439;

    // 0x180b820fb: and r12d, ecx
    *(bytes<0>*)<sym> = t440;

    // 0x180b82145: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t441;
    *(uint8_t*)0x7fff001fedee = t442;
    *(uint8_t*)0x7fff001feded = t443;
    *(uint8_t*)0x7fff001fedec = t444;
    *(uint8_t*)0x7fff001fedeb = t445;
    *(uint8_t*)0x7fff001fedea = t446;
    *(uint8_t*)0x7fff001fede9 = t447;
    *(uint64_t*)0x7fff001fede8 = v5932;

    // 0x180b82192: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5988;

    // 0x180b821a3: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t448;
    *(uint8_t*)0x7fff001fed36 = t449;
    *(uint8_t*)0x7fff001fed35 = t450;
    *(uint8_t*)0x7fff001fed34 = t451;
    *(uint8_t*)0x7fff001fed33 = t452;
    *(uint8_t*)0x7fff001fed32 = t453;
    *(uint8_t*)0x7fff001fed31 = t454;
    *(uint64_t*)0x7fff001fed30 = v6050;

    // 0x180b821dc: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6102;

    // 0x180b821fe: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t455;
    *(uint8_t*)0x7fff001fed96 = t456;
    *(uint8_t*)0x7fff001fed95 = t457;
    *(uint8_t*)0x7fff001fed94 = t458;
    *(uint8_t*)0x7fff001fed93 = t459;
    *(uint8_t*)0x7fff001fed92 = t460;
    *(uint8_t*)0x7fff001fed91 = t461;
    *(uint64_t*)0x7fff001fed90 = v6161;

    // 0x180b8220a: mov edi, r14d
    *(bytes<0>*)<sym> = t462;

    // 0x180b8220d: and edi, edx
    *(bytes<0>*)<sym> = t463;

    // 0x180b8220f: mov eax, r14d
    *(bytes<0>*)<sym> = t462;

    // 0x180b82212: and eax, 0x1cdb8e82
    *(bytes<0>*)<sym> = t464;

    // 0x180b82217: add eax, eax
    *(bytes<0>*)<sym> = t465;

    // 0x180b82219: lea ebx, [r14 + 0x5cdb8e82]
    *(bytes<0>*)<sym> = t466;

    // 0x180b82220: and ebx, edx
    *(bytes<0>*)<sym> = t467;

    // 0x180b82222: neg eax
    *(bytes<0>*)<sym> = t468;

    // 0x180b82224: add eax, r14d
    *(bytes<0>*)<sym> = t469;

    // 0x180b82227: add eax, 0x5cdb8e82
    *(bytes<0>*)<sym> = t470;

    // 0x180b8222c: and eax, edx
    *(bytes<0>*)<sym> = t471;

    // 0x180b82235: mov esi, ecx
    *(bytes<0>*)<sym> = t472;

    // 0x180b82237: and esi, edx
    *(bytes<0>*)<sym> = t473;

    // 0x180b82240: and r10d, 0x45950ae1
    *(bytes<0>*)<sym> = t474;

    // 0x180b8224a: cmp eax, ebx
    *(bytes<0>*)<sym> = t475;

    // 0x180b82250: cmp ebx, edi
    *(bytes<0>*)<sym> = t476;

    // 0x180b82252: adc ecx, 0x22ca8570
    *(bytes<0>*)<sym> = t477;

    // 0x180b8225b: sub r11d, r10d
    *(bytes<0>*)<sym> = t478;

    // 0x180b8225e: sub r11d, r9d
    *(bytes<0>*)<sym> = t479;

    // 0x180b8226b: and edi, edx
    *(bytes<0>*)<sym> = t480;

    // 0x180b8226d: and ecx, edx
    *(bytes<0>*)<sym> = t481;

    // 0x180b82281: add r10d, r9d
    *(bytes<0>*)<sym> = t482;

    // 0x180b82284: neg r10d
    *(bytes<0>*)<sym> = t483;

    // 0x180b82287: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = t484;

    // 0x180b82294: cmp edi, ecx
    *(bytes<0>*)<sym> = t485;

    // 0x180b8229f: cmp ecx, esi
    *(bytes<0>*)<sym> = t486;

    // 0x180b822b5: movzx eax, dl
    *(bytes<0>*)<sym> = t487;
    *(bytes<0>*)<sym> = t488;

    // 0x180b822f0: mov esi, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t489;

    // 0x180b8231a: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t490;
    *(uint8_t*)0x7fff001fedde = t491;
    *(uint8_t*)0x7fff001feddd = t492;
    *(uint8_t*)0x7fff001feddc = t493;
    *(uint8_t*)0x7fff001feddb = t494;
    *(uint8_t*)0x7fff001fedda = t495;
    *(uint8_t*)0x7fff001fedd9 = t496;
    *(uint64_t*)0x7fff001fedd8 = v6640;

    // 0x180b8234d: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t497;
    *(uint8_t*)0x7fff001fed8e = t498;
    *(uint8_t*)0x7fff001fed8d = t499;
    *(uint8_t*)0x7fff001fed8c = t500;
    *(uint8_t*)0x7fff001fed8b = t501;
    *(uint8_t*)0x7fff001fed8a = t502;
    *(uint8_t*)0x7fff001fed89 = t503;
    *(uint64_t*)0x7fff001fed88 = v6692;

    // 0x180b823b8: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t504;
    *(uint8_t*)0x7fff001fedd6 = t505;
    *(uint8_t*)0x7fff001fedd5 = t506;
    *(uint8_t*)0x7fff001fedd4 = t507;
    *(uint8_t*)0x7fff001fedd3 = t508;
    *(uint8_t*)0x7fff001fedd2 = t509;
    *(uint8_t*)0x7fff001fedd1 = t510;
    *(uint64_t*)0x7fff001fedd0 = v6811;

    // 0x180b823d6: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t511;
    *(uint8_t*)0x7fff001fed9e = t512;
    *(uint8_t*)0x7fff001fed9d = t513;
    *(uint8_t*)0x7fff001fed9c = t514;
    *(uint8_t*)0x7fff001fed9b = t515;
    *(uint8_t*)0x7fff001fed9a = t516;
    *(uint8_t*)0x7fff001fed99 = t517;
    *(uint64_t*)0x7fff001fed98 = v6863;

    // 0x180b82423: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t518;
    *(uint8_t*)0x7fff001fed5e = t519;
    *(uint8_t*)0x7fff001fed5d = t520;
    *(uint8_t*)0x7fff001fed5c = t521;
    *(uint8_t*)0x7fff001fed5b = t522;
    *(uint8_t*)0x7fff001fed5a = t523;
    *(uint8_t*)0x7fff001fed59 = t524;
    *(uint64_t*)0x7fff001fed58 = v6853;

    // 0x180b82449: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t525;
    *(uint8_t*)0x7fff001fedae = t526;
    *(uint8_t*)0x7fff001fedad = t527;
    *(uint8_t*)0x7fff001fedac = t528;
    *(uint8_t*)0x7fff001fedab = t529;
    *(uint8_t*)0x7fff001fedaa = t530;
    *(uint8_t*)0x7fff001feda9 = t531;
    *(uint64_t*)0x7fff001feda8 = v7027;

    // 0x180b82495: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t532;
    *(uint8_t*)0x7fff001fee2e = t533;
    *(uint8_t*)0x7fff001fee2d = t534;
    *(uint8_t*)0x7fff001fee2c = t535;
    *(uint8_t*)0x7fff001fee2b = t536;
    *(uint8_t*)0x7fff001fee2a = t537;
    *(uint8_t*)0x7fff001fee29 = t538;
    *(uint64_t*)0x7fff001fee28 = v7114;

    // 0x180b824ed: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7189;

    // 0x180b824f8: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7208;

    // 0x180b8252a: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7277;

    // 0x180b82554: cmp rcx, rsi
    *(bytes<0>*)<sym> = t539;

    // 0x180b82557: adc r13d, r8d
    *(bytes<0>*)<sym> = t540;

    // 0x180b8255d: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b82594: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t541;
    *(uint8_t*)0x7fff001fee0e = t542;
    *(uint8_t*)0x7fff001fee0d = t543;
    *(uint8_t*)0x7fff001fee0c = t544;
    *(uint8_t*)0x7fff001fee0b = t545;
    *(uint8_t*)0x7fff001fee0a = t546;
    *(uint8_t*)0x7fff001fee09 = t547;
    *(uint64_t*)0x7fff001fee08 = v7431;

    // 0x180b825bc: mov ebx, r11d
    *(bytes<0>*)<sym> = t548;

    // 0x180b825bf: and ebx, 0x30460cb9
    *(bytes<0>*)<sym> = t549;

    // 0x180b825df: cmp r11, r14
    *(bytes<0>*)<sym> = t550;

    // 0x180b825f0: shr eax, 9
    *(bytes<0>*)<sym> = t551;

    // 0x180b825f3: and eax, 0x1fffff
    *(bytes<0>*)<sym> = t552;

    // 0x180b82600: shr r13d, 0x1e
    *(bytes<0>*)<sym> = t553;

    // 0x180b82604: and r13d, 1
    *(bytes<0>*)<sym> = t554;

    // 0x180b82608: imul ebx, r13d, 0x6a600000
    *(bytes<0>*)<sym> = t555;

    // 0x180b82612: cmp qword ptr [rbp - 0x28], r8
    *(bytes<0>*)<sym> = t556;

    // 0x180b8261a: imul eax, eax, 0x5818e353
    *(bytes<0>*)<sym> = t557;

    // 0x180b82620: add eax, ebx
    *(bytes<0>*)<sym> = t558;

    // 0x180b82622: imul ebx, r9d, 0xffea0908
    *(bytes<0>*)<sym> = t559;

    // 0x180b82629: add eax, ebx
    *(bytes<0>*)<sym> = t560;

    // 0x180b8262b: imul edi, edi, 0x210b6ac0
    *(bytes<0>*)<sym> = t561;

    // 0x180b82631: add eax, edi
    *(bytes<0>*)<sym> = t562;

    // 0x180b82633: add edx, eax
    *(bytes<0>*)<sym> = t563;

    // 0x180b82635: add esi, edx
    *(bytes<0>*)<sym> = t564;

    // 0x180b82637: cmp r10, r8
    *(bytes<0>*)<sym> = t565;

    // 0x180b8263a: adc r13d, esi
    *(bytes<0>*)<sym> = t566;

    // 0x180b82644: shl r13d, 0xa
    *(bytes<0>*)<sym> = t567;

    // 0x180b82648: or r10d, r13d
    *(bytes<0>*)<sym> = t568;

    // 0x180b8264b: and r10d, 0x1a749c4e
    *(bytes<0>*)<sym> = t569;

    // 0x180b82652: or r10d, r15d
    *(bytes<0>*)<sym> = t570;

    // 0x180b82655: shl eax, 9
    *(bytes<0>*)<sym> = t571;

    // 0x180b8265d: cmp r14, rdx
    *(bytes<0>*)<sym> = t572;

    // 0x180b8266b: mov qword ptr [rdx], rbx
    *(uint8_t*)0x7fff001fee47 = t573;
    *(uint8_t*)0x7fff001fee46 = t574;
    *(uint8_t*)0x7fff001fee45 = t575;
    *(uint8_t*)0x7fff001fee44 = t576;
    *(uint8_t*)0x7fff001fee43 = t577;
    *(uint8_t*)0x7fff001fee42 = t578;
    *(uint8_t*)0x7fff001fee41 = t579;
    *(uint64_t*)0x7fff001fee40 = v7778;

    // 0x180b82675: mov qword ptr [rdx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t580;
    *(uint8_t*)0x7fff001fee4e = t581;
    *(uint8_t*)0x7fff001fee4d = t582;
    *(uint8_t*)0x7fff001fee4c = t583;
    *(uint8_t*)0x7fff001fee4b = t584;
    *(uint8_t*)0x7fff001fee4a = t585;
    *(uint8_t*)0x7fff001fee49 = t586;
    *(uint64_t*)0x7fff001fee48 = v7791;

    // 0x180b82680: mov qword ptr [rdx + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t587;
    *(uint8_t*)0x7fff001fee7e = t588;
    *(uint8_t*)0x7fff001fee7d = t589;
    *(uint8_t*)0x7fff001fee7c = t590;
    *(uint8_t*)0x7fff001fee7b = t591;
    *(uint8_t*)0x7fff001fee7a = t592;
    *(uint8_t*)0x7fff001fee79 = t593;
    *(uint64_t*)0x7fff001fee78 = v7804;

    // 0x180b82688: mov qword ptr [rdx + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t594;
    *(uint8_t*)0x7fff001feebe = t595;
    *(uint8_t*)0x7fff001feebd = t596;
    *(uint8_t*)0x7fff001feebc = t597;
    *(uint8_t*)0x7fff001feebb = t598;
    *(uint8_t*)0x7fff001feeba = t599;
    *(uint8_t*)0x7fff001feeb9 = t600;
    *(uint64_t*)0x7fff001feeb8 = v7817;

    // 0x180b82693: mov qword ptr [rdx + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t601;
    *(uint8_t*)0x7fff001feec6 = t602;
    *(uint8_t*)0x7fff001feec5 = t603;
    *(uint8_t*)0x7fff001feec4 = t604;
    *(uint8_t*)0x7fff001feec3 = t605;
    *(uint8_t*)0x7fff001feec2 = t606;
    *(uint8_t*)0x7fff001feec1 = t607;
    *(uint64_t*)0x7fff001feec0 = v7830;

    // 0x180b826a1: mov qword ptr [rdx + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t608;
    *(uint8_t*)0x7fff001feefe = t609;
    *(uint8_t*)0x7fff001feefd = t610;
    *(uint8_t*)0x7fff001feefc = t611;
    *(uint8_t*)0x7fff001feefb = t612;
    *(uint8_t*)0x7fff001feefa = t613;
    *(uint8_t*)0x7fff001feef9 = t614;
    *(uint64_t*)0x7fff001feef8 = v7843;

    // 0x180b826ac: mov qword ptr [rdx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t615;
    *(uint8_t*)0x7fff001fef36 = t616;
    *(uint8_t*)0x7fff001fef35 = t617;
    *(uint8_t*)0x7fff001fef34 = t618;
    *(uint8_t*)0x7fff001fef33 = t619;
    *(uint8_t*)0x7fff001fef32 = t620;
    *(uint8_t*)0x7fff001fef31 = t621;
    *(uint64_t*)0x7fff001fef30 = v7856;

    // 0x180b826b3: mov qword ptr [rdx + 0xf8], r12
    *(uint8_t*)0x7fff001fef3f = t622;
    *(uint8_t*)0x7fff001fef3e = t623;
    *(uint8_t*)0x7fff001fef3d = t624;
    *(uint8_t*)0x7fff001fef3c = t625;
    *(uint8_t*)0x7fff001fef3b = t626;
    *(uint8_t*)0x7fff001fef3a = t627;
    *(uint8_t*)0x7fff001fef39 = t628;
    *(uint64_t*)0x7fff001fef38 = v7001;

    // 0x180b826c1: mov qword ptr [rdx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t629;
    *(uint8_t*)0x7fff001fef66 = t630;
    *(uint8_t*)0x7fff001fef65 = t631;
    *(uint8_t*)0x7fff001fef64 = t632;
    *(uint8_t*)0x7fff001fef63 = t633;
    *(uint8_t*)0x7fff001fef62 = t634;
    *(uint8_t*)0x7fff001fef61 = t635;
    *(uint64_t*)0x7fff001fef60 = v7880;

    // 0x180b826cc: mov qword ptr [rdx + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t636;
    *(uint8_t*)0x7fff001fef7e = t637;
    *(uint8_t*)0x7fff001fef7d = t638;
    *(uint8_t*)0x7fff001fef7c = t639;
    *(uint8_t*)0x7fff001fef7b = t640;
    *(uint8_t*)0x7fff001fef7a = t641;
    *(uint8_t*)0x7fff001fef79 = t642;
    *(uint64_t*)0x7fff001fef78 = v7893;

    // 0x180b826d6: adc ecx, eax
    *(bytes<0>*)<sym> = t643;

    // 0x180b826d8: sub ecx, r10d
    *(bytes<0>*)<sym> = t644;

    // 0x180b826df: add ecx, 0xd3a4e27
    *(bytes<0>*)<sym> = t645;

    // 0x180b82705: mov qword ptr [rdx + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t646;
    *(uint8_t*)0x7fff001fefb6 = t647;
    *(uint8_t*)0x7fff001fefb5 = t648;
    *(uint8_t*)0x7fff001fefb4 = t649;
    *(uint8_t*)0x7fff001fefb3 = t650;
    *(uint8_t*)0x7fff001fefb2 = t651;
    *(uint8_t*)0x7fff001fefb1 = t652;
    *(uint64_t*)0x7fff001fefb0 = v7972;

    // 0x180b8274c: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t653;
    *(uint8_t*)0x7fff001fefbe = t654;
    *(uint8_t*)0x7fff001fefbd = t655;
    *(uint8_t*)0x7fff001fefbc = t656;
    *(uint8_t*)0x7fff001fefbb = t657;
    *(uint8_t*)0x7fff001fefba = t658;
    *(uint8_t*)0x7fff001fefb9 = t659;
    *(uint64_t*)0x7fff001fefb8 = v8069;

    // 0x180b8278d: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xec;
    *(uint8_t*)0x7fff001fefde = 0x82;
    *(uint8_t*)0x7fff001fefdd = 0xcb;
    *(uint8_t*)0x7fff001fefdc = 0x10;
    *(uint8_t*)0x7fff001fefdb = 0x39;
    *(uint8_t*)0x7fff001fefda = 0x2b;
    *(uint8_t*)0x7fff001fefd9 = 0x62;
    *(uint64_t*)0x7fff001fefd8 = v8136;

    // 0x180b827b0: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x28;
    *(uint8_t*)0x7fff001fefe6 = 0x7c;
    *(uint8_t*)0x7fff001fefe5 = 0xc4;
    *(uint8_t*)0x7fff001fefe4 = 0xef;
    *(uint8_t*)0x7fff001fefe3 = 0xbd;
    *(uint8_t*)0x7fff001fefe2 = 0x1a;
    *(uint8_t*)0x7fff001fefe1 = 0x6b;
    *(uint64_t*)0x7fff001fefe0 = v8166;

    // 0x180b827e5: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3c;
    *(uint8_t*)0x7fff001fefe9 = 0x63;
    *(uint64_t*)0x7fff001fefe8 = v8219;

    // 0x1803e3342: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x33;
    *(uint64_t*)0x7fff001fee38 = 0x1803e3347;

    // 0x1803e334f: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x33;
    *(uint64_t*)0x7fff001feff8 = 0x1803e3351;

    // 0x1a749c4e30460cb9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t660;
    *(uint8_t*)0x1a749c4e30460cb9 = t660;

    // 0x1a749c4e30460cbb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t661;
    *(uint8_t*)0x1a749c4e30460cb9 = t661;

    // 0x1a749c4e30460cbd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t662;
    *(uint8_t*)0x1a749c4e30460cb9 = t662;

    // 0x1a749c4e30460cbf: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t663;
    *(uint8_t*)0x1a749c4e30460cb9 = t663;

    // 0x1a749c4e30460cc1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t664;
    *(uint8_t*)0x1a749c4e30460cb9 = t664;

    // 0x1a749c4e30460cc3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t665;
    *(uint8_t*)0x1a749c4e30460cb9 = t665;

    // 0x1a749c4e30460cc5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t666;
    *(uint8_t*)0x1a749c4e30460cb9 = t666;

    // 0x1a749c4e30460cc7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t667;
    *(uint8_t*)0x1a749c4e30460cb9 = t667;

    // 0x1a749c4e30460cc9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t668;
    *(uint8_t*)0x1a749c4e30460cb9 = t668;

    // 0x1a749c4e30460ccb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t669;
    *(uint8_t*)0x1a749c4e30460cb9 = t669;

    // 0x1a749c4e30460ccd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t670;
    *(uint8_t*)0x1a749c4e30460cb9 = t670;

    // 0x1a749c4e30460ccf: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t671;
    *(uint8_t*)0x1a749c4e30460cb9 = t671;

    // 0x1a749c4e30460cd1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t672;
    *(uint8_t*)0x1a749c4e30460cb9 = t672;

    // 0x1a749c4e30460cd3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t673;
    *(uint8_t*)0x1a749c4e30460cb9 = t673;

    // 0x1a749c4e30460cd5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t674;
    *(uint8_t*)0x1a749c4e30460cb9 = t674;

    // 0x1a749c4e30460cd7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t675;
    *(uint8_t*)0x1a749c4e30460cb9 = t675;

    // 0x1a749c4e30460cd9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t676;
    *(uint8_t*)0x1a749c4e30460cb9 = t676;

    // 0x1a749c4e30460cdb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t677;
    *(uint8_t*)0x1a749c4e30460cb9 = t677;

    // 0x1a749c4e30460cdd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t678;
    *(uint8_t*)0x1a749c4e30460cb9 = t678;

    // 0x1a749c4e30460cdf: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t679;
    *(uint8_t*)0x1a749c4e30460cb9 = t679;

    // 0x1a749c4e30460ce1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t680;
    *(uint8_t*)0x1a749c4e30460cb9 = t680;

    // 0x1a749c4e30460ce3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t681;
    *(uint8_t*)0x1a749c4e30460cb9 = t681;

    // 0x1a749c4e30460ce5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t682;
    *(uint8_t*)0x1a749c4e30460cb9 = t682;

    // 0x1a749c4e30460ce7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t683;
    *(uint8_t*)0x1a749c4e30460cb9 = t683;

    // 0x1a749c4e30460ce9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t684;
    *(uint8_t*)0x1a749c4e30460cb9 = t684;

    // 0x1a749c4e30460ceb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t685;
    *(uint8_t*)0x1a749c4e30460cb9 = t685;

    // 0x1a749c4e30460ced: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t686;
    *(uint8_t*)0x1a749c4e30460cb9 = t686;

    // 0x1a749c4e30460cef: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t687;
    *(uint8_t*)0x1a749c4e30460cb9 = t687;

    // 0x1a749c4e30460cf1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t688;
    *(uint8_t*)0x1a749c4e30460cb9 = t688;

    // 0x1a749c4e30460cf3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t689;
    *(uint8_t*)0x1a749c4e30460cb9 = t689;

    // 0x1a749c4e30460cf5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t690;
    *(uint8_t*)0x1a749c4e30460cb9 = t690;

    // 0x1a749c4e30460cf7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t691;
    *(uint8_t*)0x1a749c4e30460cb9 = t691;

    // 0x1a749c4e30460cf9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t692;
    *(uint8_t*)0x1a749c4e30460cb9 = t692;

    // 0x1a749c4e30460cfb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t693;
    *(uint8_t*)0x1a749c4e30460cb9 = t693;

    // 0x1a749c4e30460cfd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t694;
    *(uint8_t*)0x1a749c4e30460cb9 = t694;

    // 0x1a749c4e30460cff: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t695;
    *(uint8_t*)0x1a749c4e30460cb9 = t695;

    // 0x1a749c4e30460d01: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t696;
    *(uint8_t*)0x1a749c4e30460cb9 = t696;

    // 0x1a749c4e30460d03: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t697;
    *(uint8_t*)0x1a749c4e30460cb9 = t697;

    // 0x1a749c4e30460d05: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t698;
    *(uint8_t*)0x1a749c4e30460cb9 = t698;

    // 0x1a749c4e30460d07: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t699;
    *(uint8_t*)0x1a749c4e30460cb9 = t699;

    // 0x1a749c4e30460d09: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t700;
    *(uint8_t*)0x1a749c4e30460cb9 = t700;

    // 0x1a749c4e30460d0b: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t701;
    *(uint8_t*)0x1a749c4e30460cb9 = t701;

    // 0x1a749c4e30460d0d: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t702;
    *(uint8_t*)0x1a749c4e30460cb9 = t702;
```
