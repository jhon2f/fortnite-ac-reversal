# Devirtualized pseudocode — chain driver_1403ebdf4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ebdf4` |
| seed | `0xeacfab24892e7ccc` |
| insns_emulated | `1459` |
| expected_insns | `1398` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1404181ba` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1259 |
| raw mem_writes | 1712 |
| stmts after lifting | 2971 |
| constant-only writes before fold | 1467 |
| constant-only writes after fold  | 1467 |
| byte-stores coalesced | 171 |
| stmts killed by DCE | 982 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff080
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3432 - v3434)
    t2 = (v3645 + v3434)
    t3 = (v4097 & v4084)
    t4 = (v4117 & v4084)
    t5 = (v4069 >> 0x29)
    t6 = zext<?>(v4141)
    t7 = zext<?>(v4144)
    t8 = (v4145 << 0x29)
    t9 = (v4153 | v4119)
   t10 = (v3847 - v4160)
   t11 = (v4160 - v3877)
   t12 = -(v4212)
   t13 = (v4214 & v4084)
   t14 = -(v4056)
   t15 = (v4056 >> 0x29)
   t16 = zext<?>(v4261)
   t17 = zext<?>(v4270)
   t18 = (v4231 & v4084)
   t19 = zext<?>(v4294)
   t20 = (v4295 << 0x29)
   t21 = (v4303 | v4279)
   t22 = (v4319 ^ v4317)
   t23 = (v4321 * v4317)
   t24 = (v4332 >> 0x3c)
   t25 = (v4341 >> 0x20)
   t26 = (v4343 >> (zext<64>(extract<7:0>(v4334)) & 0x3f))
   t27 = (v4359 ^ v4357)
   t28 = (v4361 * v4357)
   t29 = (v4372 >> 0x3c)
   t30 = (v4392 >> 0x20)
   t31 = (v4394 >> (zext<64>(extract<7:0>(v4374)) & 0x3f))
   t32 = (v4350 ^ v4328)
   t33 = (v4408 * v4317)
   t34 = (v4401 ^ v4368)
   t35 = (v4419 * v4357)
   t36 = (v4415 ^ v4426)
   t37 = concat(extract<63:8>(v4430), ((v4445 == 0) ? 0x1 : 0x0))
   t38 = (v4451 ^ v4449)
   t39 = (v4453 * v4449)
   t40 = (v4464 >> 0x3c)
   t41 = (v4473 >> 0x20)
   t42 = (v4475 >> (zext<64>(extract<7:0>(v4466)) & 0x3f))
   t43 = (v4482 ^ v4460)
   t44 = (v4489 * v4449)
   t45 = (v4496 ^ v4426)
   t46 = concat(0x11b48dc76ceec7, ((v4524 == 0) ? 0x1 : 0x0))
   t47 = (v4310 ^ v4528)
   t48 = (v4530 * v4528)
   t49 = (v4541 >> 0x3c)
   t50 = (v4550 >> 0x20)
   t51 = (v4552 >> (zext<64>(extract<7:0>(v4543)) & 0x3f))
   t52 = (v4559 ^ v4537)
   t53 = (v4566 * v4528)
   t54 = (v4573 ^ v4426)
   t55 = concat(0x9a846f9ff2bba8, ((v4592 == 0) ? 0x1 : 0x0))
   t56 = concat(0x9a846f9ff2bba8, (((v4592 == 0) ? 0x1 : 0x0) | ((v4524 == 0) ? 0x1 : 0x0)))
   t57 = concat(0x9a846f9ff2bba8, ((((v4592 == 0) ? 0x1 : 0x0) | ((v4524 == 0) ? 0x1 : 0x0)) | ((v4445 == 0) ? 0x1 : 0x0)))
   t58 = zext<?>(v4611)
   t59 = (v4612 * v4167)
   t60 = (v4614 + v4175)
   t61 = (v4725 & v4733)
   t62 = zext<?>(v4750)
   t63 = (v4751 << 0x29)
   t64 = (v4759 | v4735)
   t65 = (v4773 - v4766)
   t66 = (v4766 - v4634)
   t67 = (v4809 >> 0x29)
   t68 = zext<?>(v4820)
   t69 = (v4811 - v4056)
   t70 = (v4829 & v4733)
   t71 = zext<?>(v4852)
   t72 = (v4853 << 0x29)
   t73 = (v4861 | v4837)
   t74 = (v4877 ^ v4875)
   t75 = (v4879 * v4875)
   t76 = (v4890 >> 0x3c)
   t77 = (v4899 >> 0x20)
   t78 = (v4901 >> (zext<64>(extract<7:0>(v4892)) & 0x3f))
   t79 = (v4917 ^ v4915)
   t80 = (v4919 * v4915)
   t81 = (v4930 >> 0x3c)
   t82 = (v4939 >> 0x20)
   t83 = (v4941 >> (zext<64>(extract<7:0>(v4932)) & 0x3f))
   t84 = (v4908 ^ v4886)
   t85 = (v4955 * v4875)
   t86 = (v4948 ^ v4926)
   t87 = (v4966 * v4915)
   t88 = (v4962 ^ v4973)
   t89 = concat(0x7fff001fed, ((v4992 == 0) ? 0x1 : 0x0))
   t90 = (v4998 ^ v4996)
   t91 = (v5000 * v4996)
   t92 = (v5011 >> 0x3c)
   t93 = (v5020 >> 0x20)
   t94 = (v5022 >> (zext<64>(extract<7:0>(v5013)) & 0x3f))
   t95 = (v5029 ^ v5007)
   t96 = (v5036 * v4996)
   t97 = (v5043 ^ v4973)
   t98 = concat(0x91a76d9b98e996, ((v5069 == 0) ? 0x1 : 0x0))
   t99 = (v4868 ^ v5073)
  t100 = (v5075 * v5073)
  t101 = (v5086 >> 0x3c)
  t102 = (v5095 >> 0x20)
  t103 = (v5097 >> (zext<64>(extract<7:0>(v5088)) & 0x3f))
  t104 = (v5104 ^ v5082)
  t105 = (v5111 * v5073)
  t106 = (v5118 ^ v4973)
  t107 = concat(0xedec2b3e671150, ((v5137 == 0) ? 0x1 : 0x0))
  t108 = concat(0xedec2b3e671150, (((v5137 == 0) ? 0x1 : 0x0) | ((v5069 == 0) ? 0x1 : 0x0)))
  t109 = concat(0xedec2b3e671150, ((((v5137 == 0) ? 0x1 : 0x0) | ((v5069 == 0) ? 0x1 : 0x0)) | ((v4992 == 0) ? 0x1 : 0x0)))
  t110 = zext<?>(v5156)
  t111 = (v5157 * v4775)
  t112 = (v5159 + v4783)
  t113 = (v5655 ^ v5651)
  t114 = (v5657 * v5651)
  t115 = (v5668 >> 0x3c)
  t116 = (v5677 >> 0x20)
  t117 = (v5679 >> (zext<64>(extract<7:0>(v5670)) & 0x3f))
  t118 = (v5686 ^ v5664)
  t119 = (v5702 ^ v5700)
  t120 = (v5704 * v5700)
  t121 = (v5715 >> 0x3c)
  t122 = (v5724 >> 0x20)
  t123 = (v5726 >> (zext<64>(extract<7:0>(v5717)) & 0x3f))
  t124 = (v5693 * v5651)
  t125 = (v5733 ^ v5711)
  t126 = (v5744 * v5700)
  t127 = (v5751 ^ v5740)
  t128 = (v5764 ^ v5762)
  t129 = (v5766 * v5762)
  t130 = (v5777 >> 0x3c)
  t131 = (v5786 >> 0x20)
  t132 = (v5788 >> (zext<64>(extract<7:0>(v5779)) & 0x3f))
  t133 = (v5802 + v5755)
  t134 = (v5795 ^ v5773)
  t135 = (v5812 * v5762)
  t136 = (v5819 ^ v5740)
  t137 = (v5830 ^ v5823)
  t138 = (v5841 ^ v5839)
  t139 = (v5843 * v5839)
  t140 = (v5854 >> 0x3c)
  t141 = (v5863 >> 0x20)
  t142 = (v5865 >> (zext<64>(extract<7:0>(v5856)) & 0x3f))
  t143 = (v5872 ^ v5850)
  t144 = (v5879 * v5839)
  t145 = (v5886 ^ v5740)
  t146 = (v5897 ^ v5890)
  t147 = (v5899 | v5832)
  t148 = concat(0x0, ((v5933 == 1) ? 0x1 : 0x0))
  t149 = (v5939 ^ v5937)
  t150 = (v5941 * v5937)
  t151 = (v5952 >> 0x3c)
  t152 = (v5961 >> 0x20)
  t153 = (v5963 >> (zext<64>(extract<7:0>(v5954)) & 0x3f))
  t154 = (v5970 ^ v5948)
  t155 = (v5977 * v5937)
  t156 = (v5984 ^ v5740)
  t157 = concat(0x0, ((v6010 == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v6014)
  t159 = (v6015 * v5804)
  t160 = (v6051 ^ v6047)
  t161 = (v6053 * v6047)
  t162 = (v6064 >> 0x3c)
  t163 = (v6073 >> 0x20)
  t164 = (v6075 >> (zext<64>(extract<7:0>(v6066)) & 0x3f))
  t165 = (v6082 ^ v6060)
  t166 = (v6089 * v6047)
  t167 = (v6102 ^ v6100)
  t168 = (v6104 * v6100)
  t169 = (v6115 >> 0x3c)
  t170 = (v6124 >> 0x20)
  t171 = (v6126 >> (zext<64>(extract<7:0>(v6117)) & 0x3f))
  t172 = (v6133 ^ v6111)
  t173 = (v6140 * v6100)
  t174 = (v6147 ^ v6096)
  t175 = (v6158 ^ v6151)
  t176 = (v6169 ^ v6167)
  t177 = (v6171 * v6167)
  t178 = (v6182 >> 0x3c)
  t179 = (v6191 >> 0x20)
  t180 = (v6193 >> (zext<64>(extract<7:0>(v6184)) & 0x3f))
  t181 = (v6200 ^ v6178)
  t182 = (v6207 * v6167)
  t183 = (v6214 ^ v6096)
  t184 = (v6225 ^ v6218)
  t185 = (v6256 - v6022)
  t186 = (v6266 + v6022)
  t187 = -(v6022)
  t188 = (v6227 | v6160)
  t189 = concat(extract<63:8>(v5171), ((v6326 == 1) ? 0x1 : 0x0))
  t190 = (v6345 ^ v6343)
  t191 = (v6347 * v6343)
  t192 = (v6358 >> 0x3c)
  t193 = (v6367 >> 0x20)
  t194 = (v6369 >> (zext<64>(extract<7:0>(v6360)) & 0x3f))
  t195 = (v6376 ^ v6354)
  t196 = (v6396 * v6343)
  t197 = concat(0x0, (0x1 & ((v6326 == 1) ? 0x1 : 0x0)))
  t198 = (v6403 ^ v6096)
  t199 = concat(0x0, ((v6436 == 1) ? 0x1 : 0x0))
  t200 = (v6442 ^ v6440)
  t201 = (v6444 * v6440)
  t202 = (v6455 >> 0x3c)
  t203 = (v6464 >> 0x20)
  t204 = (v6466 >> (zext<64>(extract<7:0>(v6457)) & 0x3f))
  t205 = zext<?>(v6481)
  t206 = zext<?>(v6484)
  t207 = (v6473 ^ v6451)
  t208 = (v6492 * v6440)
  t209 = (v6499 ^ v6096)
  t210 = (v6625 - v6306)
  t211 = (v6635 + v6545)
  t212 = (v6637 + v6627)
  t213 = (v6645 * v6485)
  t214 = (v6627 - v6653)
  t215 = (v6702 + v6694)
  t216 = concat(extract<63:8>(v6414), 0x0)
  t217 = (v7017 | v6668)
  t218 = (v7026 * v7028)
  t219 = (v7047 * v7045)
  t220 = (v7055 * v7053)
  t221 = (v7057 + v7049)
  t222 = (v7098 - v3948)
  t223 = (v7090 + v7100)
  t224 = (v7108 * v7019)
  t225 = (v7100 - v7116)
  t226 = (v7160 * v7028)
  t227 = (v7204 * v7206)
  t228 = (v7224 * v7019)
  t229 = (v7258 * v7206)
  t230 = (v7260 * v7264)
  t231 = (v7212 + v7268)
  t232 = (v7286 | v7019)
  t233 = (v7320 * v7019)
  t234 = (v7328 * v7019)
  t235 = (v6694 + v7402)
  t236 = (v7409 - v7417)
  t237 = (v7427 + v7419)
  t238 = (v7437 + v6268)
  t239 = (v7439 + v6653)
  t240 = (v7455 - v7417)
  t241 = (v7447 + v7417)
  t242 = (v7493 + v7485)
  t243 = (v7517 * v7519)
  t244 = (v7266 * v7525)
  t245 = (v7527 + v7521)
  t246 = (v7519 * v7525)
  t247 = (v7539 + v7268)
  t248 = (v7531 + v7282)
  t249 = (v7543 - v7282)
  t250 = (v7621 * v7628)
  t251 = (v7630 + v7226)
  t252 = (v7628 * v7642)
  t253 = (v7644 + v6998)
  t254 = (v7656 + v7634)
  t255 = (v7681 * v7030)
  t256 = (v7688 + v7167)
  t257 = (v7700 + v7692)
  t258 = -(v7723)
  t259 = (v7735 + v7723)
  t260 = (v7758 * v7569)
  t261 = (v7764 + v7760)
  t262 = (v7766 * v4030)
  t263 = (v7789 * v7569)
  t264 = (v7795 + v7791)
  t265 = -(v7820)
  t266 = (v7832 + v7820)
  t267 = -(v7855)
  t268 = (v7867 + v7855)
  t269 = (v7892 + v7141)
  t270 = (v7902 + v6268)
  t271 = (v7912 + v7904)
  t272 = (v7914 + v7922)
  t273 = (v7945 + v6545)
  t274 = (v7947 * v6485)
  t275 = (v7980 - v7955)
  t276 = (v7996 + v7988)
  t277 = (v7955 + v7972)
  t278 = (v8014 + v8006)
  t279 = (v8016 + v8024)
  t280 = concat(extract<63:8>(v8006), 0x1)
  t281 = zext<?>(v8077)
  t282 = (v8133 + v7336)
  t283 = (v7322 + v7968)
  t284 = (v8147 + v8143)
  t285 = (v8163 + v8155)
  t286 = (v8165 + v7507)
  t287 = (v8181 + v8195)
  t288 = zext<?>(v8221)
  t289 = zext<?>(v8282)
  t290 = zext<?>(v8343)
  t291 = zext<?>(v8434)
  t292 = zext<?>(v8495)
  t293 = zext<?>(v8526)
  t294 = zext<?>(v8557)
  t295 = zext<?>(v8678)
  t296 = zext<?>(v8739)
  t297 = zext<?>(v8830)
  t298 = zext<?>(v8861)
  t299 = zext<?>(v8892)
  t300 = zext<?>(v8983)
  t301 = (v8201 + v8195)
  t302 = (v9006 & 0xfffffffffffffff0)
  t303 = (v9017 - 0x8)
  t304 = (v9036 + v9034)
  t305 = (v9057 + v9034)
  t306 = (v9038 + 0x140003dc3)
  t307 = (v9086 + v9078)
  t308 = (v9024 - 0x8)
  t309 = (v9116 ^ v9114)
  t310 = (v9118 * v9114)
  t311 = (v9129 >> 0x3c)
  t312 = (v9138 >> 0x20)
  t313 = (v9140 >> (zext<64>(extract<7:0>(v9131)) & 0x3f))
  t314 = (v9147 ^ v9125)
  t315 = (v9156 * v9114)
  t316 = (v9169 ^ v9167)
  t317 = (v9171 * v9167)
  t318 = (v9182 >> 0x3c)
  t319 = (v9191 >> 0x20)
  t320 = (v9193 >> (zext<64>(extract<7:0>(v9184)) & 0x3f))
  t321 = (v9200 ^ v9178)
  t322 = (v9207 * v9167)
  t323 = (v9214 ^ v9163)
  t324 = (v9225 + v9218)
  t325 = (v9237 ^ v9235)
  t326 = (v9239 * v9235)
  t327 = (v9250 >> 0x3c)
  t328 = (v9259 >> 0x20)
  t329 = (v9261 >> (zext<64>(extract<7:0>(v9252)) & 0x3f))
  t330 = (v9268 ^ v9246)
  t331 = (v9275 * v9235)
  t332 = (v9282 ^ v9163)
  t333 = (v9297 ^ v9295)
  t334 = (v9299 * v9295)
  t335 = (v9310 >> 0x3c)
  t336 = (v9319 >> 0x20)
  t337 = (v9321 >> (zext<64>(extract<7:0>(v9312)) & 0x3f))
  t338 = (v9293 ^ v9286)
  t339 = (v9328 ^ v9306)
  t340 = (v9342 * v9295)
  t341 = (v9349 ^ v9163)
  t342 = (v9360 ^ v9353)
  t343 = (v9362 | v9335)
  t344 = concat(0x0, ((v9381 == 1) ? 0x1 : 0x0))
  t345 = (v9110 ^ v9385)
  t346 = (v9387 * v9385)
  t347 = (v9398 >> 0x3c)
  t348 = (v9407 >> 0x20)
  t349 = (v9409 >> (zext<64>(extract<7:0>(v9400)) & 0x3f))
  t350 = (v9416 ^ v9394)
  t351 = (v9423 * v9385)
  t352 = (v9430 ^ v9163)
  t353 = concat(0x0, ((v9456 == 1) ? 0x1 : 0x0))
  t354 = zext<?>(v9460)
  t355 = (v9461 * v9227)
  t356 = concat(0x0, (((~(v9483) & ~(v9487)) == 1) ? 0x1 : 0x0))
  t357 = zext<?>(v9491)
  t358 = (v9499 - v9468)
  t359 = (v9541 * v9492)
  t360 = (v9855 - v9468)
  t361 = (v9872 - v9549)
  t362 = (v9888 + v9880)
  t363 = (v9468 + v9747)
  t364 = (v9902 + v9549)
  t365 = (v9918 + v9910)
  t366 = (v9749 - v9751)
  t367 = (v9947 * v9955)
  t368 = (v9962 + v9751)
  t369 = (v9989 + v9747)
  t370 = (v10018 * v9955)
  t371 = (v9928 + 0x140003dc3)
  t372 = (v10032 + v10020)
  t373 = (v10034 + v10024)
  t374 = (v9098 + 0x8)
  t375 = (v10054 - 0x8)
  t376 = (v10056 + 0x8)
  t377 = (0x1c0 + v10131)
  t378 = (v10132 + 0x8)
  t379 = extract<63:56>(v2048)
  t380 = extract<55:48>(v2048)
  t381 = extract<47:40>(v2048)
  t382 = extract<39:32>(v2048)
  t383 = extract<31:24>(v2048)
  t384 = extract<23:16>(v2048)
  t385 = extract<15:8>(v2048)
  t386 = extract<63:56>(v2050)
  t387 = extract<55:48>(v2050)
  t388 = extract<47:40>(v2050)
  t389 = extract<39:32>(v2050)
  t390 = extract<31:24>(v2050)
  t391 = extract<23:16>(v2050)
  t392 = extract<15:8>(v2050)
  t393 = extract<63:56>(v2054)
  t394 = extract<55:48>(v2054)
  t395 = extract<47:40>(v2054)
  t396 = extract<39:32>(v2054)
  t397 = extract<31:24>(v2054)
  t398 = extract<23:16>(v2054)
  t399 = extract<15:8>(v2054)
  t400 = extract<63:56>(v2058)
  t401 = extract<55:48>(v2058)
  t402 = extract<47:40>(v2058)
  t403 = extract<39:32>(v2058)
  t404 = extract<31:24>(v2058)
  t405 = extract<23:16>(v2058)
  t406 = extract<15:8>(v2058)
  t407 = extract<63:56>(v2056)
  t408 = extract<55:48>(v2056)
  t409 = extract<47:40>(v2056)
  t410 = extract<39:32>(v2056)
  t411 = extract<31:24>(v2056)
  t412 = extract<23:16>(v2056)
  t413 = extract<15:8>(v2056)
  t414 = extract<63:56>(v2051)
  t415 = extract<55:48>(v2051)
  t416 = extract<47:40>(v2051)
  t417 = extract<39:32>(v2051)
  t418 = extract<31:24>(v2051)
  t419 = extract<23:16>(v2051)
  t420 = extract<15:8>(v2051)
  t421 = extract<63:56>(v2053)
  t422 = extract<55:48>(v2053)
  t423 = extract<47:40>(v2053)
  t424 = extract<39:32>(v2053)
  t425 = extract<31:24>(v2053)
  t426 = extract<23:16>(v2053)
  t427 = extract<15:8>(v2053)
  t428 = extract<63:56>(v2055)
  t429 = extract<55:48>(v2055)
  t430 = extract<47:40>(v2055)
  t431 = extract<39:32>(v2055)
  t432 = extract<31:24>(v2055)
  t433 = extract<23:16>(v2055)
  t434 = extract<15:8>(v2055)
  t435 = extract<63:56>(v2057)
  t436 = extract<55:48>(v2057)
  t437 = extract<47:40>(v2057)
  t438 = extract<39:32>(v2057)
  t439 = extract<31:24>(v2057)
  t440 = extract<23:16>(v2057)
  t441 = extract<15:8>(v2057)
  t442 = extract<63:56>(v2403)
  t443 = extract<55:48>(v2403)
  t444 = extract<47:40>(v2403)
  t445 = extract<39:32>(v2403)
  t446 = extract<31:24>(v2403)
  t447 = extract<23:16>(v2403)
  t448 = extract<15:8>(v2403)
  t449 = extract<63:56>(v2059)
  t450 = extract<55:48>(v2059)
  t451 = extract<47:40>(v2059)
  t452 = extract<39:32>(v2059)
  t453 = extract<31:24>(v2059)
  t454 = extract<23:16>(v2059)
  t455 = extract<15:8>(v2059)
  t456 = extract<63:56>(v2049)
  t457 = extract<55:48>(v2049)
  t458 = extract<47:40>(v2049)
  t459 = extract<39:32>(v2049)
  t460 = extract<31:24>(v2049)
  t461 = extract<23:16>(v2049)
  t462 = extract<15:8>(v2049)
  t463 = extract<63:56>(v3649)
  t464 = extract<55:48>(v3649)
  t465 = extract<47:40>(v3649)
  t466 = extract<39:32>(v3649)
  t467 = extract<31:24>(v3649)
  t468 = extract<23:16>(v3649)
  t469 = extract<15:8>(v3649)
  t470 = extract<63:56>(v3733)
  t471 = extract<55:48>(v3733)
  t472 = extract<47:40>(v3733)
  t473 = extract<39:32>(v3733)
  t474 = extract<31:24>(v3733)
  t475 = extract<23:16>(v3733)
  t476 = extract<15:8>(v3733)
  t477 = extract<63:56>(v3978)
  t478 = extract<55:48>(v3978)
  t479 = extract<47:40>(v3978)
  t480 = extract<39:32>(v3978)
  t481 = extract<31:24>(v3978)
  t482 = extract<23:16>(v3978)
  t483 = extract<15:8>(v3978)
  t484 = extract<63:56>(v4004)
  t485 = extract<55:48>(v4004)
  t486 = extract<47:40>(v4004)
  t487 = extract<39:32>(v4004)
  t488 = extract<31:24>(v4004)
  t489 = extract<23:16>(v4004)
  t490 = extract<15:8>(v4004)
  t491 = extract<63:56>(v4017)
  t492 = extract<55:48>(v4017)
  t493 = extract<47:40>(v4017)
  t494 = extract<39:32>(v4017)
  t495 = extract<31:24>(v4017)
  t496 = extract<23:16>(v4017)
  t497 = extract<15:8>(v4017)
  t498 = extract<63:56>(v4043)
  t499 = extract<55:48>(v4043)
  t500 = extract<47:40>(v4043)
  t501 = extract<39:32>(v4043)
  t502 = extract<31:24>(v4043)
  t503 = extract<23:16>(v4043)
  t504 = extract<15:8>(v4043)
  t505 = extract<63:56>(v4056)
  t506 = extract<55:48>(v4056)
  t507 = extract<47:40>(v4056)
  t508 = extract<39:32>(v4056)
  t509 = extract<31:24>(v4056)
  t510 = extract<23:16>(v4056)
  t511 = extract<15:8>(v4056)
  t512 = extract<63:56>(v4069)
  t513 = extract<55:48>(v4069)
  t514 = extract<47:40>(v4069)
  t515 = extract<39:32>(v4069)
  t516 = extract<31:24>(v4069)
  t517 = extract<23:16>(v4069)
  t518 = extract<15:8>(v4069)
  t519 = extract<63:56>(v4099)
  t520 = extract<55:48>(v4099)
  t521 = extract<47:40>(v4099)
  t522 = extract<39:32>(v4099)
  t523 = extract<31:24>(v4099)
  t524 = extract<23:16>(v4099)
  t525 = extract<15:8>(v4099)
  t526 = extract<31:0>(v4126)
  t527 = (v4141 + zext<?>(v4135))
  t528 = (v4222 - 0x1)
  t529 = (extract<31:0>(v4246) - (0xffffffff + zext<?>(v4255)))
  t530 = -(v4261)
  t531 = (v4270 + zext<?>(v4288))
  t532 = (v4430 - v4437)
  t533 = (v4509 - v4516)
  t534 = (v4577 - v4584)
  t535 = ((((v4592 == 0) ? 0x1 : 0x0) | ((v4524 == 0) ? 0x1 : 0x0)) | ((v4445 == 0) ? 0x1 : 0x0))
  t536 = zext<?>(v4610)
  t537 = extract<63:56>(v4632)
  t538 = extract<55:48>(v4632)
  t539 = extract<47:40>(v4632)
  t540 = extract<39:32>(v4632)
  t541 = extract<31:24>(v4632)
  t542 = extract<23:16>(v4632)
  t543 = extract<15:8>(v4632)
  t544 = (v4735 - v4099)
  t545 = (extract<31:0>(v4126) + zext<?>(v4744))
  t546 = (extract<31:0>(v4813) - v4261)
  t547 = (v4837 - v4222)
  t548 = (v4820 + zext<?>(v4846))
  t549 = (v4977 - v4984)
  t550 = (v5054 - v5061)
  t551 = (v5122 - v5129)
  t552 = ((((v5137 == 0) ? 0x1 : 0x0) | ((v5069 == 0) ? 0x1 : 0x0)) | ((v4992 == 0) ? 0x1 : 0x0))
  t553 = zext<?>(v5155)
  t554 = (v5988 - v5995)
  t555 = (extract<31:0>(v6012) & extract<31:0>(v5935))
  t556 = extract<63:56>(v6268)
  t557 = extract<55:48>(v6268)
  t558 = extract<47:40>(v6268)
  t559 = extract<39:32>(v6268)
  t560 = extract<31:24>(v6268)
  t561 = extract<23:16>(v6268)
  t562 = extract<15:8>(v6268)
  t563 = extract<63:56>(v6287)
  t564 = extract<55:48>(v6287)
  t565 = extract<47:40>(v6287)
  t566 = extract<39:32>(v6287)
  t567 = extract<31:24>(v6287)
  t568 = extract<23:16>(v6287)
  t569 = extract<15:8>(v6287)
  t570 = extract<63:56>(v6306)
  t571 = extract<55:48>(v6306)
  t572 = extract<47:40>(v6306)
  t573 = extract<39:32>(v6306)
  t574 = extract<31:24>(v6306)
  t575 = extract<23:16>(v6306)
  t576 = extract<15:8>(v6306)
  t577 = extract<63:56>(v5653)
  t578 = extract<55:48>(v5653)
  t579 = extract<47:40>(v5653)
  t580 = extract<39:32>(v5653)
  t581 = extract<31:24>(v5653)
  t582 = extract<23:16>(v5653)
  t583 = extract<15:8>(v5653)
  t584 = (v6414 - v6421)
  t585 = (0x1 & ((v6326 == 1) ? 0x1 : 0x0))
  t586 = zext<?>(v6480)
  t587 = (extract<31:0>(v6438) & v6481)
  t588 = extract<63:56>(v6545)
  t589 = extract<55:48>(v6545)
  t590 = extract<47:40>(v6545)
  t591 = extract<39:32>(v6545)
  t592 = extract<31:24>(v6545)
  t593 = extract<23:16>(v6545)
  t594 = extract<15:8>(v6545)
  t595 = extract<63:56>(v6653)
  t596 = extract<55:48>(v6653)
  t597 = extract<47:40>(v6653)
  t598 = extract<39:32>(v6653)
  t599 = extract<31:24>(v6653)
  t600 = extract<23:16>(v6653)
  t601 = extract<15:8>(v6653)
  t602 = extract<63:56>(v6485)
  t603 = extract<55:48>(v6485)
  t604 = extract<47:40>(v6485)
  t605 = extract<39:32>(v6485)
  t606 = extract<31:24>(v6484)
  t607 = extract<23:16>(v6484)
  t608 = extract<15:8>(v6484)
  t609 = extract<63:56>(v6704)
  t610 = extract<55:48>(v6704)
  t611 = extract<47:40>(v6704)
  t612 = extract<39:32>(v6704)
  t613 = extract<31:24>(v6704)
  t614 = extract<23:16>(v6704)
  t615 = extract<15:8>(v6704)
  t616 = extract<63:56>(v6736)
  t617 = extract<55:48>(v6736)
  t618 = extract<47:40>(v6736)
  t619 = extract<39:32>(v6736)
  t620 = extract<31:24>(v6736)
  t621 = extract<23:16>(v6736)
  t622 = extract<15:8>(v6736)
  t623 = extract<63:56>(v7030)
  t624 = extract<55:48>(v7030)
  t625 = extract<47:40>(v7030)
  t626 = extract<39:32>(v7030)
  t627 = extract<31:24>(v7030)
  t628 = extract<23:16>(v7030)
  t629 = extract<15:8>(v7030)
  t630 = extract<63:56>(v7116)
  t631 = extract<55:48>(v7116)
  t632 = extract<47:40>(v7116)
  t633 = extract<39:32>(v7116)
  t634 = extract<31:24>(v7116)
  t635 = extract<23:16>(v7116)
  t636 = extract<15:8>(v7116)
  t637 = extract<63:56>(v7141)
  t638 = extract<55:48>(v7141)
  t639 = extract<47:40>(v7141)
  t640 = extract<39:32>(v7141)
  t641 = extract<31:24>(v7141)
  t642 = extract<23:16>(v7141)
  t643 = extract<15:8>(v7141)
  t644 = extract<63:56>(v7167)
  t645 = extract<55:48>(v7167)
  t646 = extract<47:40>(v7167)
  t647 = extract<39:32>(v7167)
  t648 = extract<31:24>(v7167)
  t649 = extract<23:16>(v7167)
  t650 = extract<15:8>(v7167)
  t651 = extract<63:56>(v7241)
  t652 = extract<55:48>(v7241)
  t653 = extract<47:40>(v7241)
  t654 = extract<39:32>(v7241)
  t655 = extract<31:24>(v7241)
  t656 = extract<23:16>(v7241)
  t657 = extract<15:8>(v7241)
  t658 = extract<63:56>(v7302)
  t659 = extract<55:48>(v7302)
  t660 = extract<47:40>(v7302)
  t661 = extract<39:32>(v7302)
  t662 = extract<31:24>(v7302)
  t663 = extract<23:16>(v7302)
  t664 = extract<15:8>(v7302)
  t665 = extract<63:56>(v7336)
  t666 = extract<55:48>(v7336)
  t667 = extract<47:40>(v7336)
  t668 = extract<39:32>(v7336)
  t669 = extract<31:24>(v7336)
  t670 = extract<23:16>(v7336)
  t671 = extract<15:8>(v7336)
  t672 = extract<63:56>(v7507)
  t673 = extract<55:48>(v7507)
  t674 = extract<47:40>(v7507)
  t675 = extract<39:32>(v7507)
  t676 = extract<31:24>(v7507)
  t677 = extract<23:16>(v7507)
  t678 = extract<15:8>(v7507)
  t679 = extract<63:56>(v7587)
  t680 = extract<55:48>(v7587)
  t681 = extract<47:40>(v7587)
  t682 = extract<39:32>(v7587)
  t683 = extract<31:24>(v7587)
  t684 = extract<23:16>(v7587)
  t685 = extract<15:8>(v7587)
  t686 = extract<63:56>(v7660)
  t687 = extract<55:48>(v7660)
  t688 = extract<47:40>(v7660)
  t689 = extract<39:32>(v7660)
  t690 = extract<31:24>(v7660)
  t691 = extract<23:16>(v7660)
  t692 = extract<15:8>(v7660)
  t693 = extract<63:56>(v7704)
  t694 = extract<55:48>(v7704)
  t695 = extract<47:40>(v7704)
  t696 = extract<39:32>(v7704)
  t697 = extract<31:24>(v7704)
  t698 = extract<23:16>(v7704)
  t699 = extract<15:8>(v7704)
  t700 = extract<63:56>(v7739)
  t701 = extract<55:48>(v7739)
  t702 = extract<47:40>(v7739)
  t703 = extract<39:32>(v7739)
  t704 = extract<31:24>(v7739)
  t705 = extract<23:16>(v7739)
  t706 = extract<15:8>(v7739)
  t707 = extract<63:56>(v7774)
  t708 = extract<55:48>(v7774)
  t709 = extract<47:40>(v7774)
  t710 = extract<39:32>(v7774)
  t711 = extract<31:24>(v7774)
  t712 = extract<23:16>(v7774)
  t713 = extract<15:8>(v7774)
  t714 = extract<63:56>(v7836)
  t715 = extract<55:48>(v7836)
  t716 = extract<47:40>(v7836)
  t717 = extract<39:32>(v7836)
  t718 = extract<31:24>(v7836)
  t719 = extract<23:16>(v7836)
  t720 = extract<15:8>(v7836)
  t721 = extract<63:56>(v7871)
  t722 = extract<55:48>(v7871)
  t723 = extract<47:40>(v7871)
  t724 = extract<39:32>(v7871)
  t725 = extract<31:24>(v7871)
  t726 = extract<23:16>(v7871)
  t727 = extract<15:8>(v7871)
  t728 = extract<63:56>(v7926)
  t729 = extract<55:48>(v7926)
  t730 = extract<47:40>(v7926)
  t731 = extract<39:32>(v7926)
  t732 = extract<31:24>(v7926)
  t733 = extract<23:16>(v7926)
  t734 = extract<15:8>(v7926)
  t735 = extract<63:56>(v8028)
  t736 = extract<55:48>(v8028)
  t737 = extract<47:40>(v8028)
  t738 = extract<39:32>(v8028)
  t739 = extract<31:24>(v8028)
  t740 = extract<23:16>(v8028)
  t741 = extract<15:8>(v8028)
  t742 = extract<31:0>(v8070)
  t743 = concat(v7935, v7936, v7937, v7938, v7939, v7940, v7941, v7942, v2655, v2656, v2657, v2658, v2659, v2660, v2661, v2662)
  t744 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t745 = concat(v7880, v7881, v7882, v7883, v7884, v7885, v7886, v7887, v7845, v7846, v7847, v7848, v7849, v7850, v7851, v7852)
  t746 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t747 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v3658, v3659, v3660, v3661, v3662, v3663, v3664, v3665)
  t748 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v7810, v7811, v7812, v7813, v7814, v7815, v7816, v7817)
  t749 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t750 = concat(v7779, v7780, v7781, v7782, v7783, v7784, v7785, v7786, v2285, v2286, v2287, v2288, v2289, v2290, v2291, v2292)
  t751 = concat(v7748, v7749, v7750, v7751, v7752, v7753, v7754, v7755, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t752 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v7713, v7714, v7715, v7716, v7717, v7718, v7719, v7720)
  t753 = concat(v7669, v7670, v7671, v7672, v7673, v7674, v7675, v7676, v2135, v2136, v2137, v2138, v2139, v2140, v2141, v2142)
  t754 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t755 = concat(v7609, v7610, v7611, v7612, v7613, v7614, v7615, v7616, v7598, v7599, v7600, v7601, v7602, v7603, v7604, v7605)
  t756 = extract<63:56>(v9038)
  t757 = extract<55:48>(v9038)
  t758 = extract<47:40>(v9038)
  t759 = extract<39:32>(v9038)
  t760 = extract<31:24>(v9038)
  t761 = extract<23:16>(v9038)
  t762 = extract<15:8>(v9038)
  t763 = extract<63:56>(v9059)
  t764 = extract<55:48>(v9059)
  t765 = extract<47:40>(v9059)
  t766 = extract<39:32>(v9059)
  t767 = extract<31:24>(v9059)
  t768 = extract<23:16>(v9059)
  t769 = extract<15:8>(v9059)
  t770 = extract<63:56>(v8191)
  t771 = extract<55:48>(v8191)
  t772 = extract<47:40>(v8191)
  t773 = extract<39:32>(v8191)
  t774 = extract<31:24>(v8191)
  t775 = extract<23:16>(v8191)
  t776 = extract<15:8>(v8191)
  t777 = (v9434 - v9441)
  t778 = (extract<31:0>(v9458) & extract<31:0>(v9383))
  t779 = (v9154 - v9472)
  t780 = (extract<31:0>(v9154) & extract<31:0>(v9489))
  t781 = extract<63:56>(v9928)
  t782 = extract<55:48>(v9928)
  t783 = extract<47:40>(v9928)
  t784 = extract<39:32>(v9928)
  t785 = extract<31:24>(v9928)
  t786 = extract<23:16>(v9928)
  t787 = extract<15:8>(v9928)
  t788 = extract<63:56>(v9966)
  t789 = extract<55:48>(v9966)
  t790 = extract<47:40>(v9966)
  t791 = extract<39:32>(v9966)
  t792 = extract<31:24>(v9966)
  t793 = extract<23:16>(v9966)
  t794 = extract<15:8>(v9966)
  t795 = extract<63:56>(v9999)
  t796 = extract<55:48>(v9999)
  t797 = extract<47:40>(v9999)
  t798 = extract<39:32>(v9999)
  t799 = extract<31:24>(v9999)
  t800 = extract<23:16>(v9999)
  t801 = extract<15:8>(v9999)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140170337: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140189c80: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140189c88: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140189c9a: mov r9, rsi
    r9 = v2795;

    // 0x140189ca4: mov rcx, r9
    rcx = v2810;

    // 0x140189cab: mov rdi, r9
    rdi = v2810;

    // 0x140189cb5: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2744;

    // 0x140189cce: mov r9, rsi
    r9 = v2795;

    // 0x140189cd8: mov rcx, r9
    rcx = v2863;

    // 0x140189cdf: mov r10, r9
    r10 = v2863;

    // 0x140189d0a: mov r10, rsi
    r10 = v2795;

    // 0x140189d14: mov rcx, r10
    rcx = v2931;

    // 0x140189d1b: mov r11, r10
    r11 = v2931;

    // 0x140189d43: mov rbx, rsi
    rbx = v2795;

    // 0x140189d4d: mov rcx, rbx
    rcx = v2991;

    // 0x140189d54: mov r14, rbx
    r14 = v2991;

    // 0x140189d91: mov rcx, rsi
    rcx = v3079;

    // 0x140189d98: mov r10, rsi
    r10 = v3079;

    // 0x140189ded: mov r10, rdx
    r10 = v2797;

    // 0x140189df0: xor r10, r9
    r10 = v3184;

    // 0x140189df7: mov rcx, r10
    rcx = v3195;

    // 0x140189dfe: mov r8, r10
    r8 = v3195;

    // 0x140189e08: sub rdi, rsi
    rdi = v3182;

    // 0x140189e0b: imul rdi, rax
    rdi = v3224;

    // 0x140189e20: mov r10, rdx
    r10 = v2797;

    // 0x140189e23: xor r10, r9
    r10 = v3247;

    // 0x140189e2a: mov rcx, r10
    rcx = v3258;

    // 0x140189e31: mov r11, r10
    r11 = v3258;

    // 0x140189e59: mov r14, rdx
    r14 = v2797;

    // 0x140189e5c: xor r14, r10
    r14 = v3307;

    // 0x140189e63: mov rcx, r14
    rcx = v3318;

    // 0x140189e6a: mov r15, r14
    r15 = v3318;

    // 0x140189e9f: mov r13, rdx
    r13 = v2797;

    // 0x140189ea2: xor r13, r15
    r13 = v3390;

    // 0x140189ea9: mov rcx, r13
    rcx = v3401;

    // 0x140189eb0: mov rbp, r13
    rbp = v3401;

    // 0x140189eba: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x140189ebe: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x140189ec6: mov r11, qword ptr [r12 + 0x198]
    r11 = v2729;

    // 0x140189efd: xor rdx, r13
    rdx = v3482;

    // 0x140189f04: mov rcx, rdx
    rcx = v3491;

    // 0x140189f0b: mov rbx, rdx
    rbx = v3491;

    // 0x140189f2f: sub rbx, rsi
    rbx = v3538;

    // 0x140189f46: add rsi, r9
    rsi = v3430;

    // 0x140189f59: add rdi, rdx
    rdi = v3603;

    // 0x140189f60: sub r10, r11
    r10 = t1;

    // 0x140189f63: or rax, r14
    rax = v3175;

    // 0x140189f66: imul r10, rax
    r10 = v3630;

    // 0x140189f6a: add r10, r11
    r10 = t2;

    // 0x140189f86: add rdx, rcx
    rdx = v3674;

    // 0x140189f9b: imul rcx, rax
    rcx = v3701;

    // 0x140189fb7: pop rbp
    rbp = v2057;

    // 0x1400919e6: mov rbp, rsp
    rbp = v3738;

    // 0x1400919f0: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1400919ff: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x140091a0e: mov rcx, qword ptr [r12 + 0x198]
    rcx = v3682;

    // 0x140091a3d: mov r10, rdx
    r10 = v3830;

    // 0x140091a54: mov r9, rcx
    r9 = v3843;

    // 0x140091a57: mov r14, rcx
    r14 = v3843;

    // 0x140091a5d: mov rcx, r9
    rcx = v3849;

    // 0x140091a92: mov r8, rdi
    r8 = v3916;

    // 0x140091a99: add rcx, rdx
    rcx = v3908;

    // 0x140091a9c: mov rax, qword ptr [r12]
    rax = v3611;

    // 0x140091aa7: mov rdi, r10
    rdi = v3832;

    // 0x140091aae: imul rcx, r10
    rcx = v3940;

    // 0x140091ab2: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140091aca: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140091ad3: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140091adf: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140091aee: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140091afa: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x140091b09: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x140091b2d: mov rax, r10
    rax = v4069;

    // 0x140091b30: and rax, rsi
    rax = t3;

    // 0x140091b37: lea rax, [rcx + r10]
    rax = v4069;

    // 0x140091b3b: and rax, rsi
    rax = t4;

    // 0x140091b3e: shr r10, 0x29
    r10 = t5;

    // 0x140091b45: mov ebx, r10d
    rbx = t6;

    // 0x140091b48: adc ebx, 0
    rbx = t7;

    // 0x140091b4b: shl rbx, 0x29
    rbx = t8;

    // 0x140091b4f: or rbx, rax
    rbx = t9;

    // 0x140091b52: sub r14, rbx
    r14 = t10;

    // 0x140091b55: sub rbx, r15
    rbx = t11;

    // 0x140091b58: mov rax, r14
    rax = v4167;

    // 0x140091b5f: add rax, rbx
    rax = v4175;

    // 0x140091b62: imul rax, rdi
    rax = v4189;

    // 0x140091b6a: mov rdx, rax
    rdx = v4201;

    // 0x140091b70: mov r8, r11
    r8 = v4056;

    // 0x140091b73: neg r8
    r8 = t12;

    // 0x140091b76: and r8, rsi
    r8 = t13;

    // 0x140091b79: mov rcx, rax
    rcx = v4201;

    // 0x140091b7c: sub rcx, r11
    rcx = t14;

    // 0x140091b83: shr r11, 0x29
    r11 = t15;

    // 0x140091b8b: sbb r11d, -1
    r11 = t16;

    // 0x140091b8f: sub eax, r11d
    rax = t17;

    // 0x140091b92: and rcx, rsi
    rcx = t18;

    // 0x140091b98: adc eax, 0
    rax = t19;

    // 0x140091b9b: shl rax, 0x29
    rax = t20;

    // 0x140091b9f: or rax, rcx
    rax = t21;

    // 0x140091bac: mov rdx, rax
    rdx = v4310;

    // 0x140091baf: xor rdx, rdi
    rdx = t22;

    // 0x140091bb2: imul rdx, rdi
    rdx = t23;

    // 0x140091bb6: mov rcx, rdx
    rcx = v4328;

    // 0x140091bb9: shr rcx, 0x3c
    rcx = t24;

    // 0x140091bbd: mov r13, rdx
    r13 = v4328;

    // 0x140091bc0: shr r13, 0x20
    r13 = t25;

    // 0x140091bc4: shr r13, cl
    r13 = t26;

    // 0x140091bd1: mov r15, rax
    r15 = v4310;

    // 0x140091bd4: xor r15, rsi
    r15 = t27;

    // 0x140091bd7: imul r15, rsi
    r15 = t28;

    // 0x140091bdb: mov rcx, r15
    rcx = v4368;

    // 0x140091bde: shr rcx, 0x3c
    rcx = t29;

    // 0x140091be9: mov r12, r15
    r12 = v4368;

    // 0x140091bec: shr r12, 0x20
    r12 = t30;

    // 0x140091bf0: shr r12, cl
    r12 = t31;

    // 0x140091bf3: xor r13, rdx
    r13 = t32;

    // 0x140091bf6: imul r13, rdi
    r13 = t33;

    // 0x140091bfa: xor r12, r15
    r12 = t34;

    // 0x140091bfd: imul r12, rsi
    r12 = t35;

    // 0x140091c01: xor r13, r12
    r13 = t36;

    // 0x140091c11: setne r13b
    r13 = t37;

    // 0x140091c1f: mov rsi, rax
    rsi = v4310;

    // 0x140091c22: xor rsi, rdx
    rsi = t38;

    // 0x140091c25: imul rsi, rdx
    rsi = t39;

    // 0x140091c29: mov rcx, rsi
    rcx = v4460;

    // 0x140091c2c: shr rcx, 0x3c
    rcx = t40;

    // 0x140091c30: mov rdi, rsi
    rdi = v4460;

    // 0x140091c33: shr rdi, 0x20
    rdi = t41;

    // 0x140091c37: shr rdi, cl
    rdi = t42;

    // 0x140091c3a: xor rdi, rsi
    rdi = t43;

    // 0x140091c3d: imul rdi, rdx
    rdi = t44;

    // 0x140091c41: mov r15, qword ptr [rbp - 0x30]
    r15 = v3916;

    // 0x140091c45: or r13b, r15b
    r13 = t37;

    // 0x140091c48: xor rdi, r12
    rdi = t45;

    // 0x140091c58: setne dl
    rdx = t46;

    // 0x140091c65: xor rax, rsi
    rax = t47;

    // 0x140091c68: imul rax, rsi
    rax = t48;

    // 0x140091c6c: mov rcx, rax
    rcx = v4537;

    // 0x140091c6f: shr rcx, 0x3c
    rcx = t49;

    // 0x140091c73: mov rdi, rax
    rdi = v4537;

    // 0x140091c76: shr rdi, 0x20
    rdi = t50;

    // 0x140091c7a: shr rdi, cl
    rdi = t51;

    // 0x140091c7d: xor rdi, rax
    rdi = t52;

    // 0x140091c80: imul rdi, rsi
    rdi = t53;

    // 0x140091c84: xor rdi, r12
    rdi = t54;

    // 0x140091c94: setne al
    rax = t55;

    // 0x140091c97: or al, dl
    rax = t56;

    // 0x140091c99: or al, r13b
    rax = t57;

    // 0x140091c9c: movzx eax, al
    rax = t58;

    // 0x140091c9f: imul rax, r14
    rax = t59;

    // 0x140091ca3: add rax, rbx
    rax = t60;

    // 0x140091ca6: mov r14, qword ptr [rbp - 0x20]
    r14 = v3832;

    // 0x140091caa: imul rax, r14
    rax = v4618;

    // 0x140091cae: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4017;

    // 0x140091cc4: mov r13, qword ptr [rbp - 0x78]
    r13 = v3786;

    // 0x140091cf0: add rdx, rcx
    rdx = v4686;

    // 0x140091cf3: imul rdx, r14
    rdx = v4698;

    // 0x140091d01: mov rax, qword ptr [rbp - 0xc0]
    rax = v4069;

    // 0x140091d08: add rax, rcx
    rax = v4723;

    // 0x140091d15: and rax, rdx
    rax = t61;

    // 0x140091d1c: adc r10d, 0
    r10 = t62;

    // 0x140091d20: shl r10, 0x29
    r10 = t63;

    // 0x140091d24: or r10, rax
    r10 = t64;

    // 0x140091d2e: sub r12, r10
    r12 = t65;

    // 0x140091d31: sub r10, rbx
    r10 = t66;

    // 0x140091d34: mov rax, r15
    rax = v4500;

    // 0x140091d3b: add rax, r10
    rax = v4783;

    // 0x140091d3e: imul rax, r14
    rax = v4797;

    // 0x140091d42: mov rax, qword ptr [rax + rbx]
    rax = v4632;

    // 0x140091d46: mov rcx, rax
    rcx = v4809;

    // 0x140091d49: shr rax, 0x29
    rax = t67;

    // 0x140091d4d: sub eax, r11d
    rax = t68;

    // 0x140091d50: sub rcx, qword ptr [rbp - 0xb8]
    rcx = t69;

    // 0x140091d57: and rcx, rdx
    rcx = t70;

    // 0x140091d5d: adc eax, 0
    rax = t71;

    // 0x140091d60: shl rax, 0x29
    rax = t72;

    // 0x140091d64: or rax, rcx
    rax = t73;

    // 0x140091d71: mov rdi, rax
    rdi = v4868;

    // 0x140091d74: xor rdi, rdx
    rdi = t74;

    // 0x140091d77: imul rdi, rdx
    rdi = t75;

    // 0x140091d7b: mov rcx, rdi
    rcx = v4886;

    // 0x140091d7e: shr rcx, 0x3c
    rcx = t76;

    // 0x140091d82: mov r9, rdi
    r9 = v4886;

    // 0x140091d85: shr r9, 0x20
    r9 = t77;

    // 0x140091d89: shr r9, cl
    r9 = t78;

    // 0x140091d96: mov r11, rax
    r11 = v4868;

    // 0x140091d99: xor r11, rsi
    r11 = t79;

    // 0x140091d9c: imul r11, rsi
    r11 = t80;

    // 0x140091da0: mov rcx, r11
    rcx = v4926;

    // 0x140091da3: shr rcx, 0x3c
    rcx = t81;

    // 0x140091da7: mov r8, r11
    r8 = v4926;

    // 0x140091daa: shr r8, 0x20
    r8 = t82;

    // 0x140091dae: shr r8, cl
    r8 = t83;

    // 0x140091db1: xor r9, rdi
    r9 = t84;

    // 0x140091db4: imul r9, rdx
    r9 = t85;

    // 0x140091db8: xor r8, r11
    r8 = t86;

    // 0x140091dbb: imul r8, rsi
    r8 = t87;

    // 0x140091dbf: xor r9, r8
    r9 = t88;

    // 0x140091dcf: setne bl
    rbx = t89;

    // 0x140091ddc: mov rsi, rax
    rsi = v4868;

    // 0x140091ddf: xor rsi, rdx
    rsi = t90;

    // 0x140091de2: imul rsi, rdx
    rsi = t91;

    // 0x140091de6: mov rcx, rsi
    rcx = v5007;

    // 0x140091de9: shr rcx, 0x3c
    rcx = t92;

    // 0x140091ded: mov rdi, rsi
    rdi = v5007;

    // 0x140091df0: shr rdi, 0x20
    rdi = t93;

    // 0x140091df4: shr rdi, cl
    rdi = t94;

    // 0x140091df7: xor rdi, rsi
    rdi = t95;

    // 0x140091dfa: imul rdi, rdx
    rdi = t96;

    // 0x140091dfe: or bl, r15b
    rbx = t89;

    // 0x140091e01: xor rdi, r8
    rdi = t97;

    // 0x140091e11: setne dl
    rdx = t98;

    // 0x140091e1e: xor rax, rsi
    rax = t99;

    // 0x140091e21: imul rax, rsi
    rax = t100;

    // 0x140091e25: mov rcx, rax
    rcx = v5082;

    // 0x140091e28: shr rcx, 0x3c
    rcx = t101;

    // 0x140091e2c: mov rdi, rax
    rdi = v5082;

    // 0x140091e2f: shr rdi, 0x20
    rdi = t102;

    // 0x140091e33: shr rdi, cl
    rdi = t103;

    // 0x140091e36: xor rdi, rax
    rdi = t104;

    // 0x140091e39: imul rdi, rsi
    rdi = t105;

    // 0x140091e3d: xor rdi, r8
    rdi = t106;

    // 0x140091e4d: setne al
    rax = t107;

    // 0x140091e50: or al, dl
    rax = t108;

    // 0x140091e52: or al, bl
    rax = t109;

    // 0x140091e54: movzx r8d, al
    r8 = t110;

    // 0x140091e58: imul r8, r12
    r8 = t111;

    // 0x140091e5c: add r8, r10
    r8 = t112;

    // 0x140091e5f: imul r8, r14
    r8 = v5163;

    // 0x140091e63: mov rax, qword ptr [rbp - 0xa8]
    rax = v4030;

    // 0x140091e6a: mov r11, rax
    r11 = v5175;

    // 0x140091e81: mov rcx, rax
    rcx = v5175;

    // 0x140091e84: mov rdi, rax
    rdi = v5175;

    // 0x140091ebf: imul rsi, r14
    rsi = v5243;

    // 0x140091edc: imul rdx, r14
    rdx = v5327;

    // 0x140091efe: imul rdx, r14
    rdx = v5392;

    // 0x140091f06: mov rbx, rdi
    rbx = v5199;

    // 0x140091f23: imul r10, r14
    r10 = v5459;

    // 0x140091f40: imul rax, r14
    rax = v5513;

    // 0x140091f69: imul rdx, r14
    rdx = v5578;

    // 0x140091f71: mov rdx, r14
    rdx = v4626;

    // 0x140091f8f: mov r9, qword ptr [rbp - 0x80]
    r9 = v4017;

    // 0x140091f93: mov rbx, r9
    rbx = v5653;

    // 0x140091f96: xor rbx, r11
    rbx = t113;

    // 0x140091f99: imul rbx, r11
    rbx = t114;

    // 0x140091f9d: mov rcx, rbx
    rcx = v5664;

    // 0x140091fa0: shr rcx, 0x3c
    rcx = t115;

    // 0x140091fa4: mov rdi, rbx
    rdi = v5664;

    // 0x140091fa7: shr rdi, 0x20
    rdi = t116;

    // 0x140091fab: shr rdi, cl
    rdi = t117;

    // 0x140091fae: xor rdi, rbx
    rdi = t118;

    // 0x140091fbb: mov r15, r9
    r15 = v5653;

    // 0x140091fbe: xor r15, r14
    r15 = t119;

    // 0x140091fc1: imul r15, r14
    r15 = t120;

    // 0x140091fc5: mov rcx, r15
    rcx = v5711;

    // 0x140091fc8: shr rcx, 0x3c
    rcx = t121;

    // 0x140091fcc: mov rbx, r15
    rbx = v5711;

    // 0x140091fcf: shr rbx, 0x20
    rbx = t122;

    // 0x140091fd3: shr rbx, cl
    rbx = t123;

    // 0x140091fd6: imul rdi, r11
    rdi = t124;

    // 0x140091fda: xor rbx, r15
    rbx = t125;

    // 0x140091fdd: imul rbx, r14
    rbx = t126;

    // 0x140091fe1: xor rbx, rdi
    rbx = t127;

    // 0x140091fee: mov r15, r9
    r15 = v5653;

    // 0x140091ff1: xor r15, r14
    r15 = t128;

    // 0x140091ff4: imul r15, r14
    r15 = t129;

    // 0x140091ff8: mov rcx, r15
    rcx = v5773;

    // 0x140091ffb: shr rcx, 0x3c
    rcx = t130;

    // 0x140091fff: mov r12, r15
    r12 = v5773;

    // 0x140092002: shr r12, 0x20
    r12 = t131;

    // 0x140092006: shr r12, cl
    r12 = t132;

    // 0x140092013: add r11, rbx
    r11 = t133;

    // 0x140092016: xor r12, r15
    r12 = t134;

    // 0x140092019: imul r12, r14
    r12 = t135;

    // 0x14009201d: xor r12, rdi
    r12 = t136;

    // 0x14009202a: xor r14, r12
    r14 = t137;

    // 0x140092037: mov r15, r9
    r15 = v5653;

    // 0x14009203a: xor r15, rbx
    r15 = t138;

    // 0x14009203d: imul r15, rbx
    r15 = t139;

    // 0x140092041: mov rcx, r15
    rcx = v5850;

    // 0x140092044: shr rcx, 0x3c
    rcx = t140;

    // 0x140092048: mov r12, r15
    r12 = v5850;

    // 0x14009204b: shr r12, 0x20
    r12 = t141;

    // 0x14009204f: shr r12, cl
    r12 = t142;

    // 0x140092052: xor r12, r15
    r12 = t143;

    // 0x140092055: imul r12, rbx
    r12 = t144;

    // 0x140092059: xor r12, rdi
    r12 = t145;

    // 0x140092066: xor rcx, r12
    rcx = t146;

    // 0x140092069: imul rax, rdx
    rax = v5643;

    // 0x140092076: or rcx, r14
    rcx = t147;

    // 0x140092079: sete bl
    rbx = t148;

    // 0x140092086: mov r15, r9
    r15 = v5653;

    // 0x140092089: xor r15, r14
    r15 = t149;

    // 0x14009208c: imul r15, r14
    r15 = t150;

    // 0x140092090: mov rcx, r15
    rcx = v5948;

    // 0x140092093: shr rcx, 0x3c
    rcx = t151;

    // 0x140092097: mov r12, r15
    r12 = v5948;

    // 0x14009209a: shr r12, 0x20
    r12 = t152;

    // 0x14009209e: shr r12, cl
    r12 = t153;

    // 0x1400920a1: xor r12, r15
    r12 = t154;

    // 0x1400920a4: imul r12, r14
    r12 = t155;

    // 0x1400920a8: xor r12, rdi
    r12 = t156;

    // 0x1400920ba: sete dl
    rdx = t157;

    // 0x1400920bd: and edx, ebx
    rdx = t158;

    // 0x1400920bf: imul rdx, r11
    rdx = t159;

    // 0x1400920cf: mov r14, qword ptr [rbp - 0x78]
    r14 = v3786;

    // 0x1400920e3: mov rax, qword ptr [rbp - 0x18]
    rax = v4043;

    // 0x1400920e7: mov r15, rax
    r15 = v6049;

    // 0x1400920ea: xor r15, r11
    r15 = t160;

    // 0x1400920ed: imul r15, r11
    r15 = t161;

    // 0x1400920f1: mov rcx, r15
    rcx = v6060;

    // 0x1400920f4: shr rcx, 0x3c
    rcx = t162;

    // 0x1400920f8: mov rdi, r15
    rdi = v6060;

    // 0x1400920fb: shr rdi, 0x20
    rdi = t163;

    // 0x1400920ff: shr rdi, cl
    rdi = t164;

    // 0x140092102: xor rdi, r15
    rdi = t165;

    // 0x140092105: imul rdi, r11
    rdi = t166;

    // 0x140092113: mov r15, rax
    r15 = v6049;

    // 0x140092116: xor r15, r11
    r15 = t167;

    // 0x140092119: imul r15, r11
    r15 = t168;

    // 0x14009211d: mov rcx, r15
    rcx = v6111;

    // 0x140092120: shr rcx, 0x3c
    rcx = t169;

    // 0x140092124: mov r12, r15
    r12 = v6111;

    // 0x140092127: shr r12, 0x20
    r12 = t170;

    // 0x14009212b: shr r12, cl
    r12 = t171;

    // 0x14009212e: xor r12, r15
    r12 = t172;

    // 0x140092131: imul r12, r11
    r12 = t173;

    // 0x140092135: xor r12, rdi
    r12 = t174;

    // 0x140092142: xor r11, r12
    r11 = t175;

    // 0x14009214f: mov r12, rax
    r12 = v6049;

    // 0x140092152: xor r12, r15
    r12 = t176;

    // 0x140092155: imul r12, r15
    r12 = t177;

    // 0x140092159: mov rcx, r12
    rcx = v6178;

    // 0x14009215c: shr rcx, 0x3c
    rcx = t178;

    // 0x140092160: mov r13, r12
    r13 = v6178;

    // 0x140092163: shr r13, 0x20
    r13 = t179;

    // 0x140092167: shr r13, cl
    r13 = t180;

    // 0x14009216a: xor r13, r12
    r13 = t181;

    // 0x14009216d: imul r13, r15
    r13 = t182;

    // 0x140092171: xor r13, rdi
    r13 = t183;

    // 0x14009217e: xor rcx, r13
    rcx = t184;

    // 0x140092184: mov r13, r14
    r13 = v6035;

    // 0x140092198: sub r15, rdx
    r15 = t185;

    // 0x14009219b: mov r14, qword ptr [rbp - 0x90]
    r14 = v3948;

    // 0x1400921a2: add r14, rdx
    r14 = t186;

    // 0x1400921a9: neg rdx
    rdx = t187;

    // 0x1400921b0: imul r15, r12
    r15 = v6258;

    // 0x1400921bb: or rcx, r11
    rcx = t188;

    // 0x1400921c6: sete r8b
    r8 = t189;

    // 0x1400921d4: mov r15, rax
    r15 = v6049;

    // 0x1400921d7: xor r15, r11
    r15 = t190;

    // 0x1400921da: imul r15, r11
    r15 = t191;

    // 0x1400921de: mov rcx, r15
    rcx = v6354;

    // 0x1400921e1: shr rcx, 0x3c
    rcx = t192;

    // 0x1400921e5: mov r12, r15
    r12 = v6354;

    // 0x1400921e8: shr r12, 0x20
    r12 = t193;

    // 0x1400921ec: shr r12, cl
    r12 = t194;

    // 0x1400921ef: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5262;

    // 0x1400921f7: xor r12, r15
    r12 = t195;

    // 0x1400921fa: imul r12, r11
    r12 = t196;

    // 0x1400921fe: and bl, r8b
    rbx = t197;

    // 0x140092201: xor r12, rdi
    r12 = t198;

    // 0x140092213: sete dl
    rdx = t199;

    // 0x140092220: mov r8, rax
    r8 = v6049;

    // 0x140092223: xor r8, rsi
    r8 = t200;

    // 0x140092226: imul r8, rsi
    r8 = t201;

    // 0x14009222a: mov rcx, r8
    rcx = v6451;

    // 0x14009222d: shr rcx, 0x3c
    rcx = t202;

    // 0x140092231: mov rax, r8
    rax = v6451;

    // 0x140092234: shr rax, 0x20
    rax = t203;

    // 0x140092238: shr rax, cl
    rax = t204;

    // 0x14009223b: movzx ecx, bl
    rcx = t205;

    // 0x14009223e: and edx, ecx
    rdx = t206;

    // 0x140092240: xor rax, r8
    rax = t207;

    // 0x140092243: imul rax, rsi
    rax = t208;

    // 0x140092251: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4071;

    // 0x140092258: mov r8, r9
    r8 = v6505;

    // 0x14009225b: xor r8, rsi
    r8 = v6503;

    // 0x140092262: mov rcx, r8
    rcx = v6516;

    // 0x140092269: mov r14, r8
    r14 = v6516;

    // 0x140092273: xor rax, rdi
    rax = t209;

    // 0x14009228e: mov rdi, r9
    rdi = v6505;

    // 0x140092291: xor rdi, rsi
    rdi = v6574;

    // 0x140092298: mov rcx, rdi
    rcx = v6585;

    // 0x14009229f: mov r8, rdi
    r8 = v6585;

    // 0x1400922b0: mov r15, qword ptr [rbp - 0x10]
    r15 = v6287;

    // 0x1400922b4: sub r15, qword ptr [rbp - 0x98]
    r15 = t210;

    // 0x1400922c5: add rsi, rax
    rsi = t211;

    // 0x1400922c8: add rsi, r15
    rsi = t212;

    // 0x1400922cb: imul rsi, rdx
    rsi = t213;

    // 0x1400922d6: mov rbx, rdx
    rbx = v6485;

    // 0x1400922e0: mov r11, r13
    r11 = v6236;

    // 0x1400922e6: mov rax, qword ptr [rbp - 0x20]
    rax = v3832;

    // 0x1400922ec: sub r15, rsi
    r15 = t214;

    // 0x1400922f9: add rdx, r15
    rdx = t215;

    // 0x14009230a: imul rdx, rcx
    rdx = v6704;

    // 0x140092333: mov r8, r9
    r8 = v6505;

    // 0x140092336: mov rdx, r9
    rdx = v6505;

    // 0x140092339: xor r8, rdi
    r8 = v6771;

    // 0x140092340: mov rcx, r8
    rcx = v6784;

    // 0x140092347: mov r9, r8
    r9 = v6784;

    // 0x14009236f: sete r12b
    r12 = t216;

    // 0x14009237d: mov rdi, rdx
    rdi = v6775;

    // 0x140092380: xor rdi, rsi
    rdi = v6853;

    // 0x140092387: mov rcx, rdi
    rcx = v6864;

    // 0x14009238e: mov r8, rdi
    r8 = v6864;

    // 0x14009239f: and r12b, al
    r12 = t216;

    // 0x1400923b8: mov rax, qword ptr [rbp - 0x58]
    rax = v5335;

    // 0x1400923c7: mov rax, qword ptr [rbp - 0x48]
    rax = v5400;

    // 0x1400923f0: mov r8, qword ptr [rbp - 0x88]
    r8 = v3991;

    // 0x1400923f7: mov rcx, r8
    rcx = v6988;

    // 0x1400923fe: mov rax, qword ptr [rbp - 0x68]
    rax = v5521;

    // 0x140092402: add rcx, qword ptr [rax + rdx]
    rcx = v6992;

    // 0x14009240a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6238;

    // 0x14009240e: or rsi, rbx
    rsi = t217;

    // 0x140092411: mov r9, rsi
    r9 = v7019;

    // 0x140092414: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4004;

    // 0x140092418: imul r9, rcx
    r9 = t218;

    // 0x14009242a: mov rax, rcx
    rax = v7028;

    // 0x14009242d: imul rax, r10
    rax = t219;

    // 0x14009243b: mov r10, r9
    r10 = v7030;

    // 0x14009243e: imul r10, rbx
    r10 = t220;

    // 0x140092442: add r10, rax
    r10 = t221;

    // 0x140092445: mov rax, qword ptr [rbp - 0x60]
    rax = v5595;

    // 0x140092449: add r10, qword ptr [rax + rdx]
    r10 = v7061;

    // 0x140092467: mov rax, qword ptr [rbp - 0x10]
    rax = v6287;

    // 0x14009246b: sub rax, qword ptr [rbp - 0x90]
    rax = t222;

    // 0x140092472: add r9, rax
    r9 = t223;

    // 0x140092475: imul r9, rsi
    r9 = t224;

    // 0x14009247d: sub rax, r9
    rax = t225;

    // 0x140092480: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5906;

    // 0x140092487: add rax, qword ptr [r9 + rdx]
    rax = v7131;

    // 0x140092492: imul rbx, rcx
    rbx = t226;

    // 0x14009249e: mov r11, rdi
    r11 = v6980;

    // 0x1400924a4: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3832;

    // 0x1400924b9: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3978;

    // 0x1400924c0: imul rdi, rcx
    rdi = t227;

    // 0x1400924c4: add rdi, qword ptr [rbp - 0x108]
    rdi = v7208;

    // 0x1400924d9: mov rax, r8
    rax = v6988;

    // 0x1400924e4: imul rax, rsi
    rax = t228;

    // 0x1400924f2: mov r8, rsi
    r8 = v7019;

    // 0x1400924f5: imul r8, rcx
    r8 = t229;

    // 0x140092503: mov r9, r8
    r9 = v7260;

    // 0x140092506: imul r8, rax
    r8 = t230;

    // 0x14009250a: add rdi, r8
    rdi = t231;

    // 0x14009250d: mov rax, qword ptr [rbp - 0x18]
    rax = v6723;

    // 0x140092511: imul rdi, rax
    rdi = v7272;

    // 0x140092515: or rax, rbx
    rax = v7280;

    // 0x140092518: mov r13, r11
    r13 = v7186;

    // 0x14009251b: or r13, rax
    r13 = v7286;

    // 0x14009251e: or rax, rsi
    rax = t232;

    // 0x14009252f: imul r12, rsi
    r12 = t233;

    // 0x140092543: imul rax, rsi
    rax = t234;

    // 0x140092555: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4071;

    // 0x14009255c: xor rdx, rsi
    rdx = v7351;

    // 0x140092563: mov rcx, rdx
    rcx = v7362;

    // 0x14009256a: mov rax, rdx
    rax = v7362;

    // 0x14009257e: add r15, rax
    r15 = t235;

    // 0x140092581: mov r14, qword ptr [rbp - 0xd8]
    r14 = v6736;

    // 0x140092588: sub r15, r14
    r15 = t236;

    // 0x140092595: add rcx, r15
    rcx = t237;

    // 0x140092598: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6306;

    // 0x14009259f: add rdx, qword ptr [rbp - 0x28]
    rdx = t238;

    // 0x1400925a3: add rdx, qword ptr [rbp - 0xf0]
    rdx = t239;

    // 0x1400925aa: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v6704;

    // 0x1400925b1: sub rsi, r14
    rsi = t240;

    // 0x1400925b4: add rdx, r14
    rdx = t241;

    // 0x1400925bb: sub rsi, rcx
    rsi = v7457;

    // 0x1400925be: add rdx, rcx
    rdx = v7465;

    // 0x1400925cb: add r15, rdx
    r15 = t242;

    // 0x1400925d2: add r15, rsi
    r15 = v7495;

    // 0x1400925e3: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3978;

    // 0x1400925ea: imul rdx, r14
    rdx = t243;

    // 0x1400925f8: imul r9, rsi
    r9 = t244;

    // 0x1400925fc: add r9, rdx
    r9 = t245;

    // 0x1400925ff: imul r14, rsi
    r14 = t246;

    // 0x140092603: add r14, r8
    r14 = t247;

    // 0x140092606: add r9, rdi
    r9 = t248;

    // 0x140092609: sub r14, rdi
    r14 = t249;

    // 0x14009260c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7302;

    // 0x140092610: or rcx, r11
    rcx = v7567;

    // 0x140092613: or r11, rbx
    r11 = v7256;

    // 0x14009261a: add r14, r9
    r14 = v7551;

    // 0x14009261d: mov r8, qword ptr [rbp - 0x110]
    r8 = v2673;

    // 0x140092638: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7241;

    // 0x14009263f: imul rsi, rdx
    rsi = t250;

    // 0x140092643: add rsi, qword ptr [rbp - 0x20]
    rsi = t251;

    // 0x140092651: imul rdx, rdi
    rdx = t252;

    // 0x140092655: add rdx, qword ptr [rbp - 0x68]
    rdx = t253;

    // 0x140092659: imul rdx, r13
    rdx = v7648;

    // 0x14009265d: add rdx, rsi
    rdx = t254;

    // 0x140092671: imul rdx, qword ptr [rbp - 0x40]
    rdx = t255;

    // 0x140092676: add rdx, qword ptr [rbp - 0x70]
    rdx = t256;

    // 0x14009267a: imul r10, r13
    r10 = v7071;

    // 0x14009267e: add r10, rdx
    r10 = t257;

    // 0x140092685: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4017;

    // 0x140092689: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v6967;

    // 0x140092690: sub rsi, rdx
    rsi = t258;

    // 0x140092693: imul rsi, r13
    rsi = v7727;

    // 0x140092697: add rsi, rdx
    rsi = t259;

    // 0x1400926ab: imul rdx, rcx
    rdx = t260;

    // 0x1400926b9: add rsi, rdx
    rsi = t261;

    // 0x1400926bc: imul rsi, qword ptr [rbp - 0xa8]
    rsi = t262;

    // 0x1400926d5: imul rdx, rcx
    rdx = t263;

    // 0x1400926e3: add rsi, rdx
    rsi = t264;

    // 0x1400926f5: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4056;

    // 0x1400926fc: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v6939;

    // 0x140092703: sub rsi, rdx
    rsi = t265;

    // 0x140092706: imul rsi, r13
    rsi = v7824;

    // 0x14009270a: add rsi, rdx
    rsi = t266;

    // 0x140092714: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4069;

    // 0x14009271b: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6954;

    // 0x14009271f: sub rsi, rdx
    rsi = t267;

    // 0x140092722: imul rsi, r13
    rsi = v7859;

    // 0x140092726: add rsi, rdx
    rsi = t268;

    // 0x140092730: mov r14, r8
    r14 = v7595;

    // 0x14009273d: add rdx, qword ptr [rbp - 0x10]
    rdx = t269;

    // 0x140092741: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7116;

    // 0x140092745: add rcx, qword ptr [rbp - 0x28]
    rcx = t270;

    // 0x140092753: add rsi, rcx
    rsi = t271;

    // 0x140092756: imul rdx, r13
    rdx = v7894;

    // 0x14009275a: add rsi, rdx
    rsi = t272;

    // 0x14009276e: add rdx, qword ptr [rbp - 0x100]
    rdx = t273;

    // 0x140092775: imul rdx, qword ptr [rbp - 0xc8]
    rdx = t274;

    // 0x14009278b: mov r9, qword ptr [rbp - 0x120]
    r9 = v3760;

    // 0x140092792: mov r10, qword ptr [rbp - 0x90]
    r10 = v3948;

    // 0x14009279f: sub rsi, rdx
    rsi = t275;

    // 0x1400927ac: add r8, rsi
    r8 = t276;

    // 0x1400927af: add rdx, r10
    rdx = t277;

    // 0x1400927bc: add rsi, rdx
    rsi = t278;

    // 0x1400927bf: imul r8, r13
    r8 = v7998;

    // 0x1400927c3: add rsi, r8
    rsi = t279;

    // 0x1400927d3: mov dl, byte ptr [rbp - 1]
    rdx = t280;

    // 0x1400927d6: or dl, byte ptr [rbp - 0x50]
    rdx = t280;

    // 0x1400927d9: or dl, bl
    rdx = t280;

    // 0x1400927db: mov ebx, edx
    rbx = t281;

    // 0x1400927ed: imul rsi, rdx
    rsi = v8082;

    // 0x140092815: add rax, qword ptr [rbp - 0x30]
    rax = t282;

    // 0x140092819: imul rax, r13
    rax = v8135;

    // 0x14009281d: add r12, r9
    r12 = t283;

    // 0x140092820: add r12, rax
    r12 = t284;

    // 0x14009282d: add rax, r12
    rax = t285;

    // 0x140092830: add rax, r15
    rax = t286;

    // 0x140092833: mov r12, r14
    r12 = v7890;

    // 0x14009283d: pop rbp
    rbp = v3733;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v8028;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v8114;

    // 0x14038d65a: mov rsp, r12
    rsp = v8181;

    // 0x14038d65d: lea rdx, [r12 + rax]
    rdx = t287;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t288;
    zmm0 = t289;
    zmm0 = t290;
    zmm0 = t291;
    zmm0 = t292;
    zmm0 = t293;
    zmm0 = t294;
    zmm0 = t295;
    zmm0 = t296;
    zmm0 = t297;
    zmm0 = t298;
    zmm0 = t299;
    zmm0 = t300;

    // 0x14038d675: add rsp, rax
    rsp = t301;

    // 0x14038d691: mov r12, rsp
    r12 = v9006;

    // 0x14038d694: and rsp, 0xfffffffffffffff0
    rsp = t302;

    // 0x14038d698: sub rsp, 8
    rsp = t303;

    // 0x1415eb8e2: mov rax, qword ptr [r12]
    rax = v7507;

    // 0x1415eb8f0: add rcx, rax
    rcx = t304;

    // 0x1415eb901: add rdx, rax
    rdx = t305;

    // 0x1415eb90c: add rcx, qword ptr [r12 + 0xc0]
    rcx = t306;

    // 0x1415eb91e: add rax, rcx
    rax = t307;

    // 0x140189c7f: push rbp
    rsp = t308;

    // 0x140189c80: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v7774;

    // 0x140189c9a: mov r9, rsi
    r9 = v9110;

    // 0x140189c9d: xor r9, r8
    r9 = t309;

    // 0x140189ca0: imul r9, r8
    r9 = t310;

    // 0x140189ca4: mov rcx, r9
    rcx = v9125;

    // 0x140189ca7: shr rcx, 0x3c
    rcx = t311;

    // 0x140189cab: mov rdi, r9
    rdi = v9125;

    // 0x140189cae: shr rdi, 0x20
    rdi = t312;

    // 0x140189cb2: shr rdi, cl
    rdi = t313;

    // 0x140189cb5: mov rax, qword ptr [r12 + 0x1a0]
    rax = v9059;

    // 0x140189cbd: xor rdi, r9
    rdi = t314;

    // 0x140189cc0: imul rdi, r8
    rdi = t315;

    // 0x140189cce: mov r9, rsi
    r9 = v9110;

    // 0x140189cd1: xor r9, r8
    r9 = t316;

    // 0x140189cd4: imul r9, r8
    r9 = t317;

    // 0x140189cd8: mov rcx, r9
    rcx = v9178;

    // 0x140189cdb: shr rcx, 0x3c
    rcx = t318;

    // 0x140189cdf: mov r10, r9
    r10 = v9178;

    // 0x140189ce2: shr r10, 0x20
    r10 = t319;

    // 0x140189ce6: shr r10, cl
    r10 = t320;

    // 0x140189ce9: xor r10, r9
    r10 = t321;

    // 0x140189cec: imul r10, r8
    r10 = t322;

    // 0x140189cf0: xor r10, rdi
    r10 = t323;

    // 0x140189cfd: add r8, r10
    r8 = t324;

    // 0x140189d0a: mov r10, rsi
    r10 = v9110;

    // 0x140189d0d: xor r10, r9
    r10 = t325;

    // 0x140189d10: imul r10, r9
    r10 = t326;

    // 0x140189d14: mov rcx, r10
    rcx = v9246;

    // 0x140189d17: shr rcx, 0x3c
    rcx = t327;

    // 0x140189d1b: mov r11, r10
    r11 = v9246;

    // 0x140189d1e: shr r11, 0x20
    r11 = t328;

    // 0x140189d22: shr r11, cl
    r11 = t329;

    // 0x140189d25: xor r11, r10
    r11 = t330;

    // 0x140189d28: imul r11, r9
    r11 = t331;

    // 0x140189d2c: xor r11, rdi
    r11 = t332;

    // 0x140189d43: mov rbx, rsi
    rbx = v9110;

    // 0x140189d46: xor rbx, r10
    rbx = t333;

    // 0x140189d49: imul rbx, r10
    rbx = t334;

    // 0x140189d4d: mov rcx, rbx
    rcx = v9306;

    // 0x140189d50: shr rcx, 0x3c
    rcx = t335;

    // 0x140189d54: mov r14, rbx
    r14 = v9306;

    // 0x140189d57: shr r14, 0x20
    r14 = t336;

    // 0x140189d5b: shr r14, cl
    r14 = t337;

    // 0x140189d5e: xor r9, r11
    r9 = t338;

    // 0x140189d61: xor r14, rbx
    r14 = t339;

    // 0x140189d64: imul r14, r10
    r14 = t340;

    // 0x140189d68: xor r14, rdi
    r14 = t341;

    // 0x140189d75: xor rcx, r14
    rcx = t342;

    // 0x140189d7a: or rcx, r9
    rcx = t343;

    // 0x140189d7d: sete bl
    rbx = t344;

    // 0x140189d8a: xor rsi, r9
    rsi = t345;

    // 0x140189d8d: imul rsi, r9
    rsi = t346;

    // 0x140189d91: mov rcx, rsi
    rcx = v9394;

    // 0x140189d94: shr rcx, 0x3c
    rcx = t347;

    // 0x140189d98: mov r10, rsi
    r10 = v9394;

    // 0x140189d9b: shr r10, 0x20
    r10 = t348;

    // 0x140189d9f: shr r10, cl
    r10 = t349;

    // 0x140189da2: xor r10, rsi
    r10 = t350;

    // 0x140189da5: imul r10, r9
    r10 = t351;

    // 0x140189da9: xor r10, rdi
    r10 = t352;

    // 0x140189dbb: sete sil
    rsi = t353;

    // 0x140189dbf: and esi, ebx
    rsi = t354;

    // 0x140189dc1: imul rsi, r8
    rsi = t355;

    // 0x140189dd4: seta bl
    rbx = t356;

    // 0x140189dd7: and eax, ebx
    rax = t357;

    // 0x140189ded: mov r10, rdx
    r10 = v9112;

    // 0x140189df0: xor r10, r9
    r10 = v9501;

    // 0x140189df7: mov rcx, r10
    rcx = v9512;

    // 0x140189dfe: mov r8, r10
    r8 = v9512;

    // 0x140189e08: sub rdi, rsi
    rdi = t358;

    // 0x140189e0b: imul rdi, rax
    rdi = t359;

    // 0x140189e20: mov r10, rdx
    r10 = v9112;

    // 0x140189e23: xor r10, r9
    r10 = v9564;

    // 0x140189e2a: mov rcx, r10
    rcx = v9575;

    // 0x140189e31: mov r11, r10
    r11 = v9575;

    // 0x140189e59: mov r14, rdx
    r14 = v9112;

    // 0x140189e5c: xor r14, r10
    r14 = v9624;

    // 0x140189e63: mov rcx, r14
    rcx = v9635;

    // 0x140189e6a: mov r15, r14
    r15 = v9635;

    // 0x140189e9f: mov r13, rdx
    r13 = v9112;

    // 0x140189ea2: xor r13, r15
    r13 = v9707;

    // 0x140189ea9: mov rcx, r13
    rcx = v9718;

    // 0x140189eb0: mov rbp, r13
    rbp = v9718;

    // 0x140189eba: mov r9, qword ptr [r12]
    r9 = v9038;

    // 0x140189ebe: mov r10, qword ptr [r12 + 0x100]
    r10 = v3649;

    // 0x140189ec6: mov r11, qword ptr [r12 + 0x198]
    r11 = v7926;

    // 0x140189efd: xor rdx, r13
    rdx = v9799;

    // 0x140189f04: mov rcx, rdx
    rcx = v9808;

    // 0x140189f0b: mov rbx, rdx
    rbx = v9808;

    // 0x140189f2f: sub rbx, rsi
    rbx = t360;

    // 0x140189f32: sub rbx, rdi
    rbx = t361;

    // 0x140189f3f: add rdx, rbx
    rdx = t362;

    // 0x140189f46: add rsi, r9
    rsi = t363;

    // 0x140189f49: add rsi, rdi
    rsi = t364;

    // 0x140189f56: add rdi, rsi
    rdi = t365;

    // 0x140189f59: add rdi, rdx
    rdi = v9920;

    // 0x140189f60: sub r10, r11
    r10 = t366;

    // 0x140189f63: or rax, r14
    rax = v9492;

    // 0x140189f66: imul r10, rax
    r10 = t367;

    // 0x140189f6a: add r10, r11
    r10 = t368;

    // 0x140189f83: add rdx, r9
    rdx = t369;

    // 0x140189f86: add rdx, rcx
    rdx = v9991;

    // 0x140189f9b: imul rcx, rax
    rcx = t370;

    // 0x140189f9f: add rdi, qword ptr [r12 + 0xc0]
    rdi = t371;

    // 0x140189fb1: add rax, rcx
    rax = t372;

    // 0x140189fb4: add rax, rdi
    rax = t373;

    // 0x140189fb7: pop rbp
    rbp = v8191;
    rsp = t374;

    // 0x1404181aa: mov rsp, r12
    rsp = v9015;

    // 0x1404181ad: call 0x14038d18e
    rsp = t375;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7587;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7660;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7704;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7739;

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
    rax = 0x0;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9966;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7836;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7871;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d273: ret
    rsp = t376;

    // 0x1404181b2: lea rsp, [rsp + 0x1c0]
    rsp = t377;

    // 0x1404181ba: ret
    rsp = t378;

    // 0x1403ebdfc: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xbe;
    *(uint64_t*)0x7fff001fee38 = 0x1403ebe01;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t379;
    *(uint8_t*)0x7fff001fee4e = t380;
    *(uint8_t*)0x7fff001fee4d = t381;
    *(uint8_t*)0x7fff001fee4c = t382;
    *(uint8_t*)0x7fff001fee4b = t383;
    *(uint8_t*)0x7fff001fee4a = t384;
    *(uint8_t*)0x7fff001fee49 = t385;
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
    *(uint8_t*)0x7fff001fee77 = t386;
    *(uint8_t*)0x7fff001fee76 = t387;
    *(uint8_t*)0x7fff001fee75 = t388;
    *(uint8_t*)0x7fff001fee74 = t389;
    *(uint8_t*)0x7fff001fee73 = t390;
    *(uint8_t*)0x7fff001fee72 = t391;
    *(uint8_t*)0x7fff001fee71 = t392;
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
    *(uint8_t*)0x7fff001fee97 = t393;
    *(uint8_t*)0x7fff001fee96 = t394;
    *(uint8_t*)0x7fff001fee95 = t395;
    *(uint8_t*)0x7fff001fee94 = t396;
    *(uint8_t*)0x7fff001fee93 = t397;
    *(uint8_t*)0x7fff001fee92 = t398;
    *(uint8_t*)0x7fff001fee91 = t399;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t400;
    *(uint8_t*)0x7fff001feece = t401;
    *(uint8_t*)0x7fff001feecd = t402;
    *(uint8_t*)0x7fff001feecc = t403;
    *(uint8_t*)0x7fff001feecb = t404;
    *(uint8_t*)0x7fff001feeca = t405;
    *(uint8_t*)0x7fff001feec9 = t406;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t407;
    *(uint8_t*)0x7fff001fee26 = t408;
    *(uint8_t*)0x7fff001fee25 = t409;
    *(uint8_t*)0x7fff001fee24 = t410;
    *(uint8_t*)0x7fff001fee23 = t411;
    *(uint8_t*)0x7fff001fee22 = t412;
    *(uint8_t*)0x7fff001fee21 = t413;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t414;
    *(uint8_t*)0x7fff001fef2e = t415;
    *(uint8_t*)0x7fff001fef2d = t416;
    *(uint8_t*)0x7fff001fef2c = t417;
    *(uint8_t*)0x7fff001fef2b = t418;
    *(uint8_t*)0x7fff001fef2a = t419;
    *(uint8_t*)0x7fff001fef29 = t420;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t421;
    *(uint8_t*)0x7fff001fef3e = t422;
    *(uint8_t*)0x7fff001fef3d = t423;
    *(uint8_t*)0x7fff001fef3c = t424;
    *(uint8_t*)0x7fff001fef3b = t425;
    *(uint8_t*)0x7fff001fef3a = t426;
    *(uint8_t*)0x7fff001fef39 = t427;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t428;
    *(uint8_t*)0x7fff001fef46 = t429;
    *(uint8_t*)0x7fff001fef45 = t430;
    *(uint8_t*)0x7fff001fef44 = t431;
    *(uint8_t*)0x7fff001fef43 = t432;
    *(uint8_t*)0x7fff001fef42 = t433;
    *(uint8_t*)0x7fff001fef41 = t434;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t435;
    *(uint8_t*)0x7fff001fef66 = t436;
    *(uint8_t*)0x7fff001fef65 = t437;
    *(uint8_t*)0x7fff001fef64 = t438;
    *(uint8_t*)0x7fff001fef63 = t439;
    *(uint8_t*)0x7fff001fef62 = t440;
    *(uint8_t*)0x7fff001fef61 = t441;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t442;
    *(uint8_t*)0x7fff001fef96 = t443;
    *(uint8_t*)0x7fff001fef95 = t444;
    *(uint8_t*)0x7fff001fef94 = t445;
    *(uint8_t*)0x7fff001fef93 = t446;
    *(uint8_t*)0x7fff001fef92 = t447;
    *(uint8_t*)0x7fff001fef91 = t448;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t449;
    *(uint8_t*)0x7fff001fef9e = t450;
    *(uint8_t*)0x7fff001fef9d = t451;
    *(uint8_t*)0x7fff001fef9c = t452;
    *(uint8_t*)0x7fff001fef9b = t453;
    *(uint8_t*)0x7fff001fef9a = t454;
    *(uint8_t*)0x7fff001fef99 = t455;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t456;
    *(uint8_t*)0x7fff001fefb6 = t457;
    *(uint8_t*)0x7fff001fefb5 = t458;
    *(uint8_t*)0x7fff001fefb4 = t459;
    *(uint8_t*)0x7fff001fefb3 = t460;
    *(uint8_t*)0x7fff001fefb2 = t461;
    *(uint8_t*)0x7fff001fefb1 = t462;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403ebe0b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140170348: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140170356: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14017036b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140189c7f: push rbp
    *(uint8_t*)0x7fff001fee37 = t435;
    *(uint8_t*)0x7fff001fee36 = t436;
    *(uint8_t*)0x7fff001fee35 = t437;
    *(uint8_t*)0x7fff001fee34 = t438;
    *(uint8_t*)0x7fff001fee33 = t439;
    *(uint8_t*)0x7fff001fee32 = t440;
    *(uint8_t*)0x7fff001fee31 = t441;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140189db8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x80de92da00ccde38;

    // 0x140189dd1: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x145d21f9fa7fc1e4;

    // 0x140189ee8: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0xaefeb8547d63adb7;

    // 0x140189f5c: mov qword ptr [r12], rdi
    *(uint64_t*)0x7fff001fee40 = v3611;

    // 0x140189f6d: mov qword ptr [r12 + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t463;
    *(uint8_t*)0x7fff001fef46 = t464;
    *(uint8_t*)0x7fff001fef45 = t465;
    *(uint8_t*)0x7fff001fef44 = t466;
    *(uint8_t*)0x7fff001fef43 = t467;
    *(uint8_t*)0x7fff001fef42 = t468;
    *(uint8_t*)0x7fff001fef41 = t469;
    *(uint64_t*)0x7fff001fef40 = v3649;

    // 0x140189f89: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v3682;

    // 0x1400919e5: push rbp
    *(uint8_t*)0x7fff001fee37 = t470;
    *(uint8_t*)0x7fff001fee36 = t471;
    *(uint8_t*)0x7fff001fee35 = t472;
    *(uint8_t*)0x7fff001fee34 = t473;
    *(uint8_t*)0x7fff001fee33 = t474;
    *(uint8_t*)0x7fff001fee32 = t475;
    *(uint8_t*)0x7fff001fee31 = t476;
    *(uint64_t*)0x7fff001fee30 = v3733;

    // 0x1400919f8: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v3760;

    // 0x140091a07: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3773;

    // 0x140091a16: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xfe;
    *(uint8_t*)0x7fff001fedbe = 0xb8;
    *(uint8_t*)0x7fff001fedbd = 0x51;
    *(uint8_t*)0x7fff001fedbc = 0x49;
    *(uint8_t*)0x7fff001fedbb = 0xe2;
    *(uint8_t*)0x7fff001fedba = 0x29;
    *(uint8_t*)0x7fff001fedb9 = 0x70;
    *(uint64_t*)0x7fff001fedb8 = v3786;

    // 0x140091a24: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x32bc97bca85d983d;

    // 0x140091a27: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140091a37: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x32bc97bca85d983e;

    // 0x140091a77: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3879;

    // 0x140091a95: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3916;

    // 0x140091aa0: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xb4;
    *(uint8_t*)0x7fff001feda6 = 0xb;
    *(uint8_t*)0x7fff001feda5 = 0x30;
    *(uint8_t*)0x7fff001feda4 = 0x61;
    *(uint8_t*)0x7fff001feda3 = 0x7;
    *(uint8_t*)0x7fff001feda2 = 0x8a;
    *(uint8_t*)0x7fff001feda1 = 0xa1;
    *(uint64_t*)0x7fff001feda0 = v3948;

    // 0x140091aaa: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3832;

    // 0x140091ab7: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t477;
    *(uint8_t*)0x7fff001fed86 = t478;
    *(uint8_t*)0x7fff001fed85 = t479;
    *(uint8_t*)0x7fff001fed84 = t480;
    *(uint8_t*)0x7fff001fed83 = t481;
    *(uint8_t*)0x7fff001fed82 = t482;
    *(uint8_t*)0x7fff001fed81 = t483;
    *(uint64_t*)0x7fff001fed80 = v3978;

    // 0x140091ac3: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3991;

    // 0x140091acf: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t484;
    *(uint8_t*)0x7fff001fedc6 = t485;
    *(uint8_t*)0x7fff001fedc5 = t486;
    *(uint8_t*)0x7fff001fedc4 = t487;
    *(uint8_t*)0x7fff001fedc3 = t488;
    *(uint8_t*)0x7fff001fedc2 = t489;
    *(uint8_t*)0x7fff001fedc1 = t490;
    *(uint64_t*)0x7fff001fedc0 = v4004;

    // 0x140091adb: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t491;
    *(uint8_t*)0x7fff001fedb6 = t492;
    *(uint8_t*)0x7fff001fedb5 = t493;
    *(uint8_t*)0x7fff001fedb4 = t494;
    *(uint8_t*)0x7fff001fedb3 = t495;
    *(uint8_t*)0x7fff001fedb2 = t496;
    *(uint8_t*)0x7fff001fedb1 = t497;
    *(uint64_t*)0x7fff001fedb0 = v4017;

    // 0x140091ae7: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v4030;

    // 0x140091af6: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t498;
    *(uint8_t*)0x7fff001fee1e = t499;
    *(uint8_t*)0x7fff001fee1d = t500;
    *(uint8_t*)0x7fff001fee1c = t501;
    *(uint8_t*)0x7fff001fee1b = t502;
    *(uint8_t*)0x7fff001fee1a = t503;
    *(uint8_t*)0x7fff001fee19 = t504;
    *(uint64_t*)0x7fff001fee18 = v4043;

    // 0x140091b02: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t505;
    *(uint8_t*)0x7fff001fed7e = t506;
    *(uint8_t*)0x7fff001fed7d = t507;
    *(uint8_t*)0x7fff001fed7c = t508;
    *(uint8_t*)0x7fff001fed7b = t509;
    *(uint8_t*)0x7fff001fed7a = t510;
    *(uint8_t*)0x7fff001fed79 = t511;
    *(uint64_t*)0x7fff001fed78 = v4056;

    // 0x140091b15: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4071;

    // 0x140091b26: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t512;
    *(uint8_t*)0x7fff001fed76 = t513;
    *(uint8_t*)0x7fff001fed75 = t514;
    *(uint8_t*)0x7fff001fed74 = t515;
    *(uint8_t*)0x7fff001fed73 = t516;
    *(uint8_t*)0x7fff001fed72 = t517;
    *(uint8_t*)0x7fff001fed71 = t518;
    *(uint64_t*)0x7fff001fed70 = v4069;

    // 0x140091b33: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t519;
    *(uint8_t*)0x7fff001fee0e = t520;
    *(uint8_t*)0x7fff001fee0d = t521;
    *(uint8_t*)0x7fff001fee0c = t522;
    *(uint8_t*)0x7fff001fee0b = t523;
    *(uint8_t*)0x7fff001fee0a = t524;
    *(uint8_t*)0x7fff001fee09 = t525;
    *(uint64_t*)0x7fff001fee08 = v4099;

    // 0x140091b42: cmp rax, rcx
    *(bytes<0>*)<sym> = v4119;

    // 0x140091b45: mov ebx, r10d
    *(bytes<0>*)<sym> = t526;

    // 0x140091b48: adc ebx, 0
    *(bytes<0>*)<sym> = t527;

    // 0x140091b87: cmp r8, 1
    *(bytes<0>*)<sym> = t528;

    // 0x140091b8b: sbb r11d, -1
    *(bytes<0>*)<sym> = t529;

    // 0x140091b8f: sub eax, r11d
    *(bytes<0>*)<sym> = t530;

    // 0x140091b95: cmp rcx, rdx
    *(bytes<0>*)<sym> = v4279;

    // 0x140091b98: adc eax, 0
    *(bytes<0>*)<sym> = t531;

    // 0x140091be2: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x140091c0e: cmp r13, rcx
    *(bytes<0>*)<sym> = t532;

    // 0x140091c55: cmp rdi, rcx
    *(bytes<0>*)<sym> = t533;

    // 0x140091c91: cmp rdi, rax
    *(bytes<0>*)<sym> = t534;

    // 0x140091c9c: movzx eax, al
    *(bytes<0>*)<sym> = t535;
    *(bytes<0>*)<sym> = t536;

    // 0x140091cb6: mov qword ptr [rax + rbx], rcx
    *(uint8_t*)0x7 = t537;
    *(uint8_t*)0x6 = t538;
    *(uint8_t*)0x5 = t539;
    *(uint8_t*)0x4 = t540;
    *(uint8_t*)0x3 = t541;
    *(uint8_t*)0x2 = t542;
    *(uint8_t*)0x1 = t543;
    *(uint64_t*)0x0 = v4632;

    // 0x140091cfa: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4710;

    // 0x140091d18: cmp rax, qword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t544;

    // 0x140091d1c: adc r10d, 0
    *(bytes<0>*)<sym> = t545;

    // 0x140091d4d: sub eax, r11d
    *(bytes<0>*)<sym> = t546;

    // 0x140091d5a: cmp rcx, r8
    *(bytes<0>*)<sym> = t547;

    // 0x140091d5d: adc eax, 0
    *(bytes<0>*)<sym> = t548;

    // 0x140091dcc: cmp r9, rcx
    *(bytes<0>*)<sym> = t549;

    // 0x140091e0e: cmp rdi, rcx
    *(bytes<0>*)<sym> = t550;

    // 0x140091e4a: cmp rdi, rax
    *(bytes<0>*)<sym> = t551;

    // 0x140091e54: movzx r8d, al
    *(bytes<0>*)<sym> = t552;
    *(bytes<0>*)<sym> = t553;

    // 0x140091e8b: cmp rsi, r11
    *(bytes<0>*)<sym> = 0x40;

    // 0x140091ebb: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5262;

    // 0x140091eca: cmp rdx, r11
    *(bytes<0>*)<sym> = 0x48;

    // 0x140091ee0: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x2;
    *(uint64_t*)0x7fff001fedd8 = v5335;

    // 0x140091eeb: cmp rdx, 0x50
    *(bytes<0>*)<sym> = 0x1ff001ff000;

    // 0x140091f02: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v5400;

    // 0x140091f10: cmp r10, 0x58
    *(bytes<0>*)<sym> = 0x1ff001ff000;

    // 0x140091f2e: cmp rax, r11
    *(bytes<0>*)<sym> = 0x60;

    // 0x140091f44: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5521;

    // 0x140091f4f: cmp rdx, 0x68
    *(bytes<0>*)<sym> = 0x1ff001ff000;

    // 0x140091f6d: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v5595;

    // 0x140091f74: cmp rax, 0x70
    *(bytes<0>*)<sym> = 0x1ff001ff000;

    // 0x14009206d: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x2;
    *(uint64_t*)0x7fff001fed38 = v5906;

    // 0x1400920b7: cmp r12, rcx
    *(bytes<0>*)<sym> = t554;

    // 0x1400920bd: and edx, ebx
    *(bytes<0>*)<sym> = t555;

    // 0x1400920d3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5a391b70f1beb35a;

    // 0x14009218a: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v6238;

    // 0x1400921a5: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t556;
    *(uint8_t*)0x7fff001fee0e = t557;
    *(uint8_t*)0x7fff001fee0d = t558;
    *(uint8_t*)0x7fff001fee0c = t559;
    *(uint8_t*)0x7fff001fee0b = t560;
    *(uint8_t*)0x7fff001fee0a = t561;
    *(uint8_t*)0x7fff001fee09 = t562;
    *(uint64_t*)0x7fff001fee08 = v6268;

    // 0x1400921ac: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t563;
    *(uint8_t*)0x7fff001fee26 = t564;
    *(uint8_t*)0x7fff001fee25 = t565;
    *(uint8_t*)0x7fff001fee24 = t566;
    *(uint8_t*)0x7fff001fee23 = t567;
    *(uint8_t*)0x7fff001fee22 = t568;
    *(uint8_t*)0x7fff001fee21 = t569;
    *(uint64_t*)0x7fff001fee20 = v6287;

    // 0x1400921b4: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t570;
    *(uint8_t*)0x7fff001fed9e = t571;
    *(uint8_t*)0x7fff001fed9d = t572;
    *(uint8_t*)0x7fff001fed9c = t573;
    *(uint8_t*)0x7fff001fed9b = t574;
    *(uint8_t*)0x7fff001fed9a = t575;
    *(uint8_t*)0x7fff001fed99 = t576;
    *(uint64_t*)0x7fff001fed98 = v6306;

    // 0x1400921c2: mov qword ptr [r8 + rdx], r9
    *(uint8_t*)0x7 = t577;
    *(uint8_t*)0x6 = t578;
    *(uint8_t*)0x5 = t579;
    *(uint8_t*)0x4 = t580;
    *(uint8_t*)0x3 = t581;
    *(uint8_t*)0x2 = t582;
    *(uint8_t*)0x1 = t583;
    *(uint64_t*)0x0 = v5653;

    // 0x1400921f3: mov qword ptr [rsi + rdx], rcx
    *(uint64_t*)0x7fff001ff040 = v6383;

    // 0x140092210: cmp r12, rcx
    *(bytes<0>*)<sym> = t584;

    // 0x14009223b: movzx ecx, bl
    *(bytes<0>*)<sym> = t585;
    *(bytes<0>*)<sym> = t586;

    // 0x14009223e: and edx, ecx
    *(bytes<0>*)<sym> = t587;

    // 0x140092276: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t588;
    *(uint8_t*)0x7fff001fed36 = t589;
    *(uint8_t*)0x7fff001fed35 = t590;
    *(uint8_t*)0x7fff001fed34 = t591;
    *(uint8_t*)0x7fff001fed33 = t592;
    *(uint8_t*)0x7fff001fed32 = t593;
    *(uint8_t*)0x7fff001fed31 = t594;
    *(uint64_t*)0x7fff001fed30 = v6545;

    // 0x1400922cf: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t595;
    *(uint8_t*)0x7fff001fed46 = t596;
    *(uint8_t*)0x7fff001fed45 = t597;
    *(uint8_t*)0x7fff001fed44 = t598;
    *(uint8_t*)0x7fff001fed43 = t599;
    *(uint8_t*)0x7fff001fed42 = t600;
    *(uint8_t*)0x7fff001fed41 = t601;
    *(uint64_t*)0x7fff001fed40 = v6653;

    // 0x1400922d9: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t602;
    *(uint8_t*)0x7fff001fed6e = t603;
    *(uint8_t*)0x7fff001fed6d = t604;
    *(uint8_t*)0x7fff001fed6c = t605;
    *(uint8_t*)0x7fff001fed6b = t606;
    *(uint8_t*)0x7fff001fed6a = t607;
    *(uint8_t*)0x7fff001fed69 = t608;
    *(uint64_t*)0x7fff001fed68 = v6485;

    // 0x1400922fc: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t609;
    *(uint8_t*)0x7fff001fed4e = t610;
    *(uint8_t*)0x7fff001fed4d = t611;
    *(uint8_t*)0x7fff001fed4c = t612;
    *(uint8_t*)0x7fff001fed4b = t613;
    *(uint8_t*)0x7fff001fed4a = t614;
    *(uint8_t*)0x7fff001fed49 = t615;
    *(uint64_t*)0x7fff001fed48 = v6704;

    // 0x140092306: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6723;

    // 0x14009230e: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t616;
    *(uint8_t*)0x7fff001fed5e = t617;
    *(uint8_t*)0x7fff001fed5d = t618;
    *(uint8_t*)0x7fff001fed5c = t619;
    *(uint8_t*)0x7fff001fed5b = t620;
    *(uint8_t*)0x7fff001fed5a = t621;
    *(uint8_t*)0x7fff001fed59 = t622;
    *(uint64_t*)0x7fff001fed58 = v6736;

    // 0x140092368: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1400923b1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x5e1c08374e90170f;

    // 0x1400923c0: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6939;

    // 0x1400923cf: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6954;

    // 0x1400923d7: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6967;

    // 0x140092406: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x9a;
    *(uint8_t*)0x7fff001fedce = 0xeb;
    *(uint8_t*)0x7fff001fedcd = 0x4e;
    *(uint8_t*)0x7fff001fedcc = 0x40;
    *(uint8_t*)0x7fff001fedcb = 0x7e;
    *(uint8_t*)0x7fff001fedca = 0x92;
    *(uint8_t*)0x7fff001fedc9 = 0x3c;
    *(uint64_t*)0x7fff001fedc8 = v6998;

    // 0x14009241c: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t623;
    *(uint8_t*)0x7fff001fedf6 = t624;
    *(uint8_t*)0x7fff001fedf5 = t625;
    *(uint8_t*)0x7fff001fedf4 = t626;
    *(uint8_t*)0x7fff001fedf3 = t627;
    *(uint8_t*)0x7fff001fedf2 = t628;
    *(uint8_t*)0x7fff001fedf1 = t629;
    *(uint64_t*)0x7fff001fedf0 = v7030;

    // 0x140092479: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t630;
    *(uint8_t*)0x7fff001fedd6 = t631;
    *(uint8_t*)0x7fff001fedd5 = t632;
    *(uint8_t*)0x7fff001fedd4 = t633;
    *(uint8_t*)0x7fff001fedd3 = t634;
    *(uint8_t*)0x7fff001fedd2 = t635;
    *(uint8_t*)0x7fff001fedd1 = t636;
    *(uint64_t*)0x7fff001fedd0 = v7116;

    // 0x14009248b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t637;
    *(uint8_t*)0x7fff001fee26 = t638;
    *(uint8_t*)0x7fff001fee25 = t639;
    *(uint8_t*)0x7fff001fee24 = t640;
    *(uint8_t*)0x7fff001fee23 = t641;
    *(uint8_t*)0x7fff001fee22 = t642;
    *(uint8_t*)0x7fff001fee21 = t643;
    *(uint64_t*)0x7fff001fee20 = v7141;

    // 0x140092496: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t644;
    *(uint8_t*)0x7fff001fedc6 = t645;
    *(uint8_t*)0x7fff001fedc5 = t646;
    *(uint8_t*)0x7fff001fedc4 = t647;
    *(uint8_t*)0x7fff001fedc3 = t648;
    *(uint8_t*)0x7fff001fedc2 = t649;
    *(uint8_t*)0x7fff001fedc1 = t650;
    *(uint64_t*)0x7fff001fedc0 = v7167;

    // 0x1400924e0: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x65;
    *(uint8_t*)0x7fff001fee16 = 0x14;
    *(uint8_t*)0x7fff001fee15 = 0xb1;
    *(uint8_t*)0x7fff001fee14 = 0xbf;
    *(uint8_t*)0x7fff001fee13 = 0x81;
    *(uint8_t*)0x7fff001fee12 = 0x6d;
    *(uint8_t*)0x7fff001fee11 = 0xc4;
    *(uint64_t*)0x7fff001fee10 = v7226;

    // 0x1400924e8: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t651;
    *(uint8_t*)0x7fff001fedae = t652;
    *(uint8_t*)0x7fff001fedad = t653;
    *(uint8_t*)0x7fff001fedac = t654;
    *(uint8_t*)0x7fff001fedab = t655;
    *(uint8_t*)0x7fff001fedaa = t656;
    *(uint8_t*)0x7fff001feda9 = t657;
    *(uint64_t*)0x7fff001feda8 = v7241;

    // 0x140092521: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t658;
    *(uint8_t*)0x7fff001fee1e = t659;
    *(uint8_t*)0x7fff001fee1d = t660;
    *(uint8_t*)0x7fff001fee1c = t661;
    *(uint8_t*)0x7fff001fee1b = t662;
    *(uint8_t*)0x7fff001fee1a = t663;
    *(uint8_t*)0x7fff001fee19 = t664;
    *(uint64_t*)0x7fff001fee18 = v7302;

    // 0x140092547: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t665;
    *(uint8_t*)0x7fff001fee06 = t666;
    *(uint8_t*)0x7fff001fee05 = t667;
    *(uint8_t*)0x7fff001fee04 = t668;
    *(uint8_t*)0x7fff001fee03 = t669;
    *(uint8_t*)0x7fff001fee02 = t670;
    *(uint8_t*)0x7fff001fee01 = t671;
    *(uint64_t*)0x7fff001fee00 = v7336;

    // 0x140092624: mov qword ptr [r8], r15
    *(uint8_t*)0x7fff001fee47 = t672;
    *(uint8_t*)0x7fff001fee46 = t673;
    *(uint8_t*)0x7fff001fee45 = t674;
    *(uint8_t*)0x7fff001fee44 = t675;
    *(uint8_t*)0x7fff001fee43 = t676;
    *(uint8_t*)0x7fff001fee42 = t677;
    *(uint8_t*)0x7fff001fee41 = t678;
    *(uint64_t*)0x7fff001fee40 = v7507;

    // 0x140092627: mov qword ptr [r8 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t679;
    *(uint8_t*)0x7fff001fee4e = t680;
    *(uint8_t*)0x7fff001fee4d = t681;
    *(uint8_t*)0x7fff001fee4c = t682;
    *(uint8_t*)0x7fff001fee4b = t683;
    *(uint8_t*)0x7fff001fee4a = t684;
    *(uint8_t*)0x7fff001fee49 = t685;
    *(uint64_t*)0x7fff001fee48 = v7587;

    // 0x140092660: mov qword ptr [r8 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t686;
    *(uint8_t*)0x7fff001fee8e = t687;
    *(uint8_t*)0x7fff001fee8d = t688;
    *(uint8_t*)0x7fff001fee8c = t689;
    *(uint8_t*)0x7fff001fee8b = t690;
    *(uint8_t*)0x7fff001fee8a = t691;
    *(uint8_t*)0x7fff001fee89 = t692;
    *(uint64_t*)0x7fff001fee88 = v7660;

    // 0x140092681: mov qword ptr [r8 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t693;
    *(uint8_t*)0x7fff001fee96 = t694;
    *(uint8_t*)0x7fff001fee95 = t695;
    *(uint8_t*)0x7fff001fee94 = t696;
    *(uint8_t*)0x7fff001fee93 = t697;
    *(uint8_t*)0x7fff001fee92 = t698;
    *(uint8_t*)0x7fff001fee91 = t699;
    *(uint64_t*)0x7fff001fee90 = v7704;

    // 0x14009269a: mov qword ptr [r8 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t700;
    *(uint8_t*)0x7fff001feece = t701;
    *(uint8_t*)0x7fff001feecd = t702;
    *(uint8_t*)0x7fff001feecc = t703;
    *(uint8_t*)0x7fff001feecb = t704;
    *(uint8_t*)0x7fff001feeca = t705;
    *(uint8_t*)0x7fff001feec9 = t706;
    *(uint64_t*)0x7fff001feec8 = v7739;

    // 0x1400926c4: mov qword ptr [r8 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t707;
    *(uint8_t*)0x7fff001feeee = t708;
    *(uint8_t*)0x7fff001feeed = t709;
    *(uint8_t*)0x7fff001feeec = t710;
    *(uint8_t*)0x7fff001feeeb = t711;
    *(uint8_t*)0x7fff001feeea = t712;
    *(uint8_t*)0x7fff001feee9 = t713;
    *(uint64_t*)0x7fff001feee8 = v7774;

    // 0x1400926ee: mov qword ptr [r8 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v7805;

    // 0x14009270d: mov qword ptr [r8 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t714;
    *(uint8_t*)0x7fff001fef96 = t715;
    *(uint8_t*)0x7fff001fef95 = t716;
    *(uint8_t*)0x7fff001fef94 = t717;
    *(uint8_t*)0x7fff001fef93 = t718;
    *(uint8_t*)0x7fff001fef92 = t719;
    *(uint8_t*)0x7fff001fef91 = t720;
    *(uint64_t*)0x7fff001fef90 = v7836;

    // 0x140092729: mov qword ptr [r8 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t721;
    *(uint8_t*)0x7fff001fef9e = t722;
    *(uint8_t*)0x7fff001fef9d = t723;
    *(uint8_t*)0x7fff001fef9c = t724;
    *(uint8_t*)0x7fff001fef9b = t725;
    *(uint8_t*)0x7fff001fef9a = t726;
    *(uint8_t*)0x7fff001fef99 = t727;
    *(uint64_t*)0x7fff001fef98 = v7871;

    // 0x14009275d: mov qword ptr [r8 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t728;
    *(uint8_t*)0x7fff001fefde = t729;
    *(uint8_t*)0x7fff001fefdd = t730;
    *(uint8_t*)0x7fff001fefdc = t731;
    *(uint8_t*)0x7fff001fefdb = t732;
    *(uint8_t*)0x7fff001fefda = t733;
    *(uint8_t*)0x7fff001fefd9 = t734;
    *(uint64_t*)0x7fff001fefd8 = v7926;

    // 0x1400927c6: mov qword ptr [r14 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t735;
    *(uint8_t*)0x7fff001fefe6 = t736;
    *(uint8_t*)0x7fff001fefe5 = t737;
    *(uint8_t*)0x7fff001fefe4 = t738;
    *(uint8_t*)0x7fff001fefe3 = t739;
    *(uint8_t*)0x7fff001fefe2 = t740;
    *(uint8_t*)0x7fff001fefe1 = t741;
    *(uint64_t*)0x7fff001fefe0 = v8028;

    // 0x1400927db: mov ebx, edx
    *(bytes<0>*)<sym> = t742;

    // 0x140092804: mov qword ptr [r14 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8114;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v8195;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t743;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff057 = v7935;
    *(uint8_t*)0x7fff001ff056 = v7936;
    *(uint8_t*)0x7fff001ff055 = v7937;
    *(uint8_t*)0x7fff001ff054 = v7938;
    *(uint8_t*)0x7fff001ff053 = v7939;
    *(uint8_t*)0x7fff001ff052 = v7940;
    *(uint8_t*)0x7fff001ff051 = v7941;
    *(uint8_t*)0x7fff001ff04f = v2655;
    *(uint8_t*)0x7fff001ff04e = v2656;
    *(uint8_t*)0x7fff001ff04d = v2657;
    *(uint8_t*)0x7fff001ff04c = v2658;
    *(uint8_t*)0x7fff001ff04b = v2659;
    *(uint8_t*)0x7fff001ff04a = v2660;
    *(uint8_t*)0x7fff001ff049 = v2661;
    *(uint128_t*)0x7fff001ff048 = v8221;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t744;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v2644;
    *(uint8_t*)0x7fff001ff036 = v2645;
    *(uint8_t*)0x7fff001ff035 = v2646;
    *(uint8_t*)0x7fff001ff034 = v2647;
    *(uint8_t*)0x7fff001ff033 = v2648;
    *(uint8_t*)0x7fff001ff032 = v2649;
    *(uint8_t*)0x7fff001ff031 = v2650;
    *(uint8_t*)0x7fff001ff030 = v2651;
    *(uint8_t*)0x7fff001ff02f = v2625;
    *(uint8_t*)0x7fff001ff02e = v2626;
    *(uint8_t*)0x7fff001ff02d = v2627;
    *(uint8_t*)0x7fff001ff02c = v2628;
    *(uint8_t*)0x7fff001ff02b = v2629;
    *(uint8_t*)0x7fff001ff02a = v2630;
    *(uint8_t*)0x7fff001ff029 = v2631;
    *(uint128_t*)0x7fff001ff028 = v8282;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t745;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v7880;
    *(uint8_t*)0x7fff001ff016 = v7881;
    *(uint8_t*)0x7fff001ff015 = v7882;
    *(uint8_t*)0x7fff001ff014 = v7883;
    *(uint8_t*)0x7fff001ff013 = v7884;
    *(uint8_t*)0x7fff001ff012 = v7885;
    *(uint8_t*)0x7fff001ff011 = v7886;
    *(uint8_t*)0x7fff001ff010 = v7887;
    *(uint8_t*)0x7fff001ff00f = v7845;
    *(uint8_t*)0x7fff001ff00e = v7846;
    *(uint8_t*)0x7fff001ff00d = v7847;
    *(uint8_t*)0x7fff001ff00c = v7848;
    *(uint8_t*)0x7fff001ff00b = v7849;
    *(uint8_t*)0x7fff001ff00a = v7850;
    *(uint8_t*)0x7fff001ff009 = v7851;
    *(uint128_t*)0x7fff001ff008 = v8343;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t746;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v2535;
    *(uint8_t*)0x7fff001fefe6 = v2536;
    *(uint8_t*)0x7fff001fefe5 = v2537;
    *(uint8_t*)0x7fff001fefe4 = v2538;
    *(uint8_t*)0x7fff001fefe3 = v2539;
    *(uint8_t*)0x7fff001fefe2 = v2540;
    *(uint8_t*)0x7fff001fefe1 = v2541;
    *(uint8_t*)0x7fff001fefdf = v2524;
    *(uint8_t*)0x7fff001fefde = v2525;
    *(uint8_t*)0x7fff001fefdd = v2526;
    *(uint8_t*)0x7fff001fefdc = v2527;
    *(uint8_t*)0x7fff001fefdb = v2528;
    *(uint8_t*)0x7fff001fefda = v2529;
    *(uint8_t*)0x7fff001fefd9 = v2530;
    *(uint128_t*)0x7fff001fefd8 = v8434;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t747;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2494;
    *(uint8_t*)0x7fff001fefc6 = v2495;
    *(uint8_t*)0x7fff001fefc5 = v2496;
    *(uint8_t*)0x7fff001fefc4 = v2497;
    *(uint8_t*)0x7fff001fefc3 = v2498;
    *(uint8_t*)0x7fff001fefc2 = v2499;
    *(uint8_t*)0x7fff001fefc1 = v2500;
    *(uint8_t*)0x7fff001fefc0 = v2501;
    *(uint8_t*)0x7fff001fefbf = v3658;
    *(uint8_t*)0x7fff001fefbe = v3659;
    *(uint8_t*)0x7fff001fefbd = v3660;
    *(uint8_t*)0x7fff001fefbc = v3661;
    *(uint8_t*)0x7fff001fefbb = v3662;
    *(uint8_t*)0x7fff001fefba = v3663;
    *(uint8_t*)0x7fff001fefb9 = v3664;
    *(uint128_t*)0x7fff001fefb8 = v8495;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t748;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2472;
    *(uint8_t*)0x7fff001fefb6 = v2473;
    *(uint8_t*)0x7fff001fefb5 = v2474;
    *(uint8_t*)0x7fff001fefb4 = v2475;
    *(uint8_t*)0x7fff001fefb3 = v2476;
    *(uint8_t*)0x7fff001fefb2 = v2477;
    *(uint8_t*)0x7fff001fefb1 = v2478;
    *(uint8_t*)0x7fff001fefaf = v7810;
    *(uint8_t*)0x7fff001fefae = v7811;
    *(uint8_t*)0x7fff001fefad = v7812;
    *(uint8_t*)0x7fff001fefac = v7813;
    *(uint8_t*)0x7fff001fefab = v7814;
    *(uint8_t*)0x7fff001fefaa = v7815;
    *(uint8_t*)0x7fff001fefa9 = v7816;
    *(uint128_t*)0x7fff001fefa8 = v8526;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t749;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2450;
    *(uint8_t*)0x7fff001fefa6 = v2451;
    *(uint8_t*)0x7fff001fefa5 = v2452;
    *(uint8_t*)0x7fff001fefa4 = v2453;
    *(uint8_t*)0x7fff001fefa3 = v2454;
    *(uint8_t*)0x7fff001fefa2 = v2455;
    *(uint8_t*)0x7fff001fefa1 = v2456;
    *(uint8_t*)0x7fff001fef9f = v2431;
    *(uint8_t*)0x7fff001fef9e = v2432;
    *(uint8_t*)0x7fff001fef9d = v2433;
    *(uint8_t*)0x7fff001fef9c = v2434;
    *(uint8_t*)0x7fff001fef9b = v2435;
    *(uint8_t*)0x7fff001fef9a = v2436;
    *(uint8_t*)0x7fff001fef99 = v2437;
    *(uint128_t*)0x7fff001fef98 = v8557;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x40;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x3d;
    *(uint128_t*)0x7fff001fef78 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t750;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v7779;
    *(uint8_t*)0x7fff001fef66 = v7780;
    *(uint8_t*)0x7fff001fef65 = v7781;
    *(uint8_t*)0x7fff001fef64 = v7782;
    *(uint8_t*)0x7fff001fef63 = v7783;
    *(uint8_t*)0x7fff001fef62 = v7784;
    *(uint8_t*)0x7fff001fef61 = v7785;
    *(uint8_t*)0x7fff001fef5f = v2285;
    *(uint8_t*)0x7fff001fef5e = v2286;
    *(uint8_t*)0x7fff001fef5d = v2287;
    *(uint8_t*)0x7fff001fef5c = v2288;
    *(uint8_t*)0x7fff001fef5b = v2289;
    *(uint8_t*)0x7fff001fef5a = v2290;
    *(uint8_t*)0x7fff001fef59 = v2291;
    *(uint128_t*)0x7fff001fef58 = v8678;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t751;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v7748;
    *(uint8_t*)0x7fff001fef46 = v7749;
    *(uint8_t*)0x7fff001fef45 = v7750;
    *(uint8_t*)0x7fff001fef44 = v7751;
    *(uint8_t*)0x7fff001fef43 = v7752;
    *(uint8_t*)0x7fff001fef42 = v7753;
    *(uint8_t*)0x7fff001fef41 = v7754;
    *(uint8_t*)0x7fff001fef3f = v2214;
    *(uint8_t*)0x7fff001fef3e = v2215;
    *(uint8_t*)0x7fff001fef3d = v2216;
    *(uint8_t*)0x7fff001fef3c = v2217;
    *(uint8_t*)0x7fff001fef3b = v2218;
    *(uint8_t*)0x7fff001fef3a = v2219;
    *(uint8_t*)0x7fff001fef39 = v2220;
    *(uint128_t*)0x7fff001fef38 = v8739;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t752;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v2184;
    *(uint8_t*)0x7fff001fef16 = v2185;
    *(uint8_t*)0x7fff001fef15 = v2186;
    *(uint8_t*)0x7fff001fef14 = v2187;
    *(uint8_t*)0x7fff001fef13 = v2188;
    *(uint8_t*)0x7fff001fef12 = v2189;
    *(uint8_t*)0x7fff001fef11 = v2190;
    *(uint8_t*)0x7fff001fef10 = v2191;
    *(uint8_t*)0x7fff001fef0f = v7713;
    *(uint8_t*)0x7fff001fef0e = v7714;
    *(uint8_t*)0x7fff001fef0d = v7715;
    *(uint8_t*)0x7fff001fef0c = v7716;
    *(uint8_t*)0x7fff001fef0b = v7717;
    *(uint8_t*)0x7fff001fef0a = v7718;
    *(uint8_t*)0x7fff001fef09 = v7719;
    *(uint128_t*)0x7fff001fef08 = v8830;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t753;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v7669;
    *(uint8_t*)0x7fff001fef06 = v7670;
    *(uint8_t*)0x7fff001fef05 = v7671;
    *(uint8_t*)0x7fff001fef04 = v7672;
    *(uint8_t*)0x7fff001fef03 = v7673;
    *(uint8_t*)0x7fff001fef02 = v7674;
    *(uint8_t*)0x7fff001fef01 = v7675;
    *(uint8_t*)0x7fff001feeff = v2135;
    *(uint8_t*)0x7fff001feefe = v2136;
    *(uint8_t*)0x7fff001feefd = v2137;
    *(uint8_t*)0x7fff001feefc = v2138;
    *(uint8_t*)0x7fff001feefb = v2139;
    *(uint8_t*)0x7fff001feefa = v2140;
    *(uint8_t*)0x7fff001feef9 = v2141;
    *(uint128_t*)0x7fff001feef8 = v8861;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t754;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2143;
    *(uint8_t*)0x7fff001feef6 = v2144;
    *(uint8_t*)0x7fff001feef5 = v2145;
    *(uint8_t*)0x7fff001feef4 = v2146;
    *(uint8_t*)0x7fff001feef3 = v2147;
    *(uint8_t*)0x7fff001feef2 = v2148;
    *(uint8_t*)0x7fff001feef1 = v2149;
    *(uint8_t*)0x7fff001feeef = v2124;
    *(uint8_t*)0x7fff001feeee = v2125;
    *(uint8_t*)0x7fff001feeed = v2126;
    *(uint8_t*)0x7fff001feeec = v2127;
    *(uint8_t*)0x7fff001feeeb = v2128;
    *(uint8_t*)0x7fff001feeea = v2129;
    *(uint8_t*)0x7fff001feee9 = v2130;
    *(uint128_t*)0x7fff001feee8 = v8892;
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
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t755;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v7609;
    *(uint8_t*)0x7fff001feec6 = v7610;
    *(uint8_t*)0x7fff001feec5 = v7611;
    *(uint8_t*)0x7fff001feec4 = v7612;
    *(uint8_t*)0x7fff001feec3 = v7613;
    *(uint8_t*)0x7fff001feec2 = v7614;
    *(uint8_t*)0x7fff001feec1 = v7615;
    *(uint8_t*)0x7fff001feec0 = v7616;
    *(uint8_t*)0x7fff001feebf = v7598;
    *(uint8_t*)0x7fff001feebe = v7599;
    *(uint8_t*)0x7fff001feebd = v7600;
    *(uint8_t*)0x7fff001feebc = v7601;
    *(uint8_t*)0x7fff001feebb = v7602;
    *(uint8_t*)0x7fff001feeba = v7603;
    *(uint8_t*)0x7fff001feeb9 = v7604;
    *(uint128_t*)0x7fff001feeb8 = v8983;

    // 0x1415eb8f3: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feebf = t756;
    *(uint8_t*)0x7fff001feebe = t757;
    *(uint8_t*)0x7fff001feebd = t758;
    *(uint8_t*)0x7fff001feebc = t759;
    *(uint8_t*)0x7fff001feebb = t760;
    *(uint8_t*)0x7fff001feeba = t761;
    *(uint8_t*)0x7fff001feeb9 = t762;
    *(uint64_t*)0x7fff001feeb8 = v9038;

    // 0x1415eb904: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff05f = t763;
    *(uint8_t*)0x7fff001ff05e = t764;
    *(uint8_t*)0x7fff001ff05d = t765;
    *(uint8_t*)0x7fff001ff05c = t766;
    *(uint8_t*)0x7fff001ff05b = t767;
    *(uint8_t*)0x7fff001ff05a = t768;
    *(uint8_t*)0x7fff001ff059 = t769;
    *(uint64_t*)0x7fff001ff058 = v9059;

    // 0x140189c7f: push rbp
    *(uint8_t*)0x7fff001feea7 = t770;
    *(uint8_t*)0x7fff001feea6 = t771;
    *(uint8_t*)0x7fff001feea5 = t772;
    *(uint8_t*)0x7fff001feea4 = t773;
    *(uint8_t*)0x7fff001feea3 = t774;
    *(uint8_t*)0x7fff001feea2 = t775;
    *(uint8_t*)0x7fff001feea1 = t776;
    *(uint64_t*)0x7fff001feea0 = v8191;

    // 0x140189db8: cmp r10, rcx
    *(bytes<0>*)<sym> = t777;

    // 0x140189dbf: and esi, ebx
    *(bytes<0>*)<sym> = t778;

    // 0x140189dd1: cmp rax, rcx
    *(bytes<0>*)<sym> = t779;

    // 0x140189dd7: and eax, ebx
    *(bytes<0>*)<sym> = t780;

    // 0x140189ee8: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0xaefeb8547d63adb7;

    // 0x140189f5c: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001feebf = t781;
    *(uint8_t*)0x7fff001feebe = t782;
    *(uint8_t*)0x7fff001feebd = t783;
    *(uint8_t*)0x7fff001feebc = t784;
    *(uint8_t*)0x7fff001feebb = t785;
    *(uint8_t*)0x7fff001feeba = t786;
    *(uint8_t*)0x7fff001feeb9 = t787;
    *(uint64_t*)0x7fff001feeb8 = v9928;

    // 0x140189f6d: mov qword ptr [r12 + 0x100], r10
    *(uint8_t*)0x7fff001fefbf = t788;
    *(uint8_t*)0x7fff001fefbe = t789;
    *(uint8_t*)0x7fff001fefbd = t790;
    *(uint8_t*)0x7fff001fefbc = t791;
    *(uint8_t*)0x7fff001fefbb = t792;
    *(uint8_t*)0x7fff001fefba = t793;
    *(uint8_t*)0x7fff001fefb9 = t794;
    *(uint64_t*)0x7fff001fefb8 = v9966;

    // 0x140189f89: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff057 = t795;
    *(uint8_t*)0x7fff001ff056 = t796;
    *(uint8_t*)0x7fff001ff055 = t797;
    *(uint8_t*)0x7fff001ff054 = t798;
    *(uint8_t*)0x7fff001ff053 = t799;
    *(uint8_t*)0x7fff001ff052 = t800;
    *(uint8_t*)0x7fff001ff051 = t801;
    *(uint64_t*)0x7fff001ff050 = v9999;

    // 0x1404181ad: call 0x14038d18e
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x1;
    *(uint8_t*)0x7fff001feeb3 = 0x40;
    *(uint8_t*)0x7fff001feeb2 = 0x41;
    *(uint8_t*)0x7fff001feeb1 = 0x81;
    *(uint64_t*)0x7fff001feeb0 = 0x1404181b2;
```
