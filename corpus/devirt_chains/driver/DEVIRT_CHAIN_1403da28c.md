# Devirtualized pseudocode — chain driver_1403da28c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403da28c` |
| seed | `0x4189ceba518f983b` |
| insns_emulated | `3410` |
| expected_insns | `964` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe19d4d24663fdf8e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 902 |
| raw mem_writes | 6063 |
| stmts after lifting | 2281 |
| constant-only writes before fold | 1257 |
| constant-only writes after fold  | 1257 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 637 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.80 |

## Final register state (meta.final_regs)

```
   rax = 0xe19d4d24663fccee
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe19d4d24663fdf90
```

## CSE common sub-expressions

```
    t1 = (v2798 + v2835)
    t2 = (v2913 - v2905)
    t3 = (v2923 + v2915)
    t4 = (v2989 ^ v2987)
    t5 = (v2991 * v2987)
    t6 = (v3002 >> 0x3c)
    t7 = (v3011 >> 0x20)
    t8 = (v3013 >> (zext<64>(extract<7:0>(v3004)) & 0x3f))
    t9 = (v3020 ^ v2998)
   t10 = (v3027 * v2987)
   t11 = (v3040 ^ v3038)
   t12 = (v3044 * v3038)
   t13 = (v3055 >> 0x3c)
   t14 = (v3064 >> 0x20)
   t15 = (v3066 >> (zext<64>(extract<7:0>(v3057)) & 0x3f))
   t16 = (v3073 ^ v3051)
   t17 = (v3080 * v3038)
   t18 = (v3034 ^ v3087)
   t19 = concat(extract<63:8>(v3087), ((v3123 == 1) ? 0x1 : 0x0))
   t20 = (v3133 ^ v3131)
   t21 = (v3148 * v3131)
   t22 = (v3159 >> 0x3c)
   t23 = (v3168 >> 0x20)
   t24 = (v3170 >> (zext<64>(extract<7:0>(v3161)) & 0x3f))
   t25 = (v3177 ^ v3155)
   t26 = (v3184 * v3131)
   t27 = (v3191 ^ v3113)
   t28 = concat(extract<63:8>(v3042), ((v3221 == 1) ? 0x1 : 0x0))
   t29 = (v3231 ^ v3229)
   t30 = (v3233 * v3229)
   t31 = (v3244 >> 0x3c)
   t32 = (v3253 >> 0x20)
   t33 = (v3255 >> (zext<64>(extract<7:0>(v3246)) & 0x3f))
   t34 = (v3262 ^ v3240)
   t35 = (v3269 * v3229)
   t36 = (v3276 ^ v3113)
   t37 = concat(0x845df52e4762de, ((v3295 == 1) ? 0x1 : 0x0))
   t38 = concat(0x845df52e4762de, (((v3295 == 1) ? 0x1 : 0x0) & ((v3123 == 1) ? 0x1 : 0x0)))
   t39 = concat(0x845df52e4762de, ((((v3295 == 1) ? 0x1 : 0x0) & ((v3123 == 1) ? 0x1 : 0x0)) & ((v3221 == 1) ? 0x1 : 0x0)))
   t40 = zext<?>(v3334)
   t41 = (v4459 - v4457)
   t42 = (v4471 + v4461)
   t43 = (v4486 + v4478)
   t44 = (v4500 + v4461)
   t45 = (v4515 + v4507)
   t46 = (v4529 + v4461)
   t47 = (v4544 + v4536)
   t48 = (v4567 + v4461)
   t49 = (v4582 + v4574)
   t50 = (v4596 + v4461)
   t51 = (v4611 + v4603)
   t52 = (v4634 + v4461)
   t53 = (v4649 + v4641)
   t54 = (v4672 + v4461)
   t55 = (v4687 + v4679)
   t56 = (v4699 + v4461)
   t57 = (v4716 ^ v4714)
   t58 = (v4718 * v4714)
   t59 = (v4729 >> 0x3c)
   t60 = (v4738 >> 0x20)
   t61 = (v4740 >> (zext<64>(extract<7:0>(v4731)) & 0x3f))
   t62 = (v4754 + v4706)
   t63 = (v4747 ^ v4725)
   t64 = (v4764 * v4714)
   t65 = (v4777 ^ v4775)
   t66 = (v4779 * v4775)
   t67 = (v4790 >> 0x3c)
   t68 = (v4799 >> 0x20)
   t69 = (v4801 >> (zext<64>(extract<7:0>(v4792)) & 0x3f))
   t70 = (v4808 ^ v4786)
   t71 = (v4826 ^ v4824)
   t72 = (v4828 * v4824)
   t73 = (v4839 >> 0x3c)
   t74 = (v4848 >> 0x20)
   t75 = (v4850 >> (zext<64>(extract<7:0>(v4841)) & 0x3f))
   t76 = (v4822 * v4775)
   t77 = (v4857 ^ v4835)
   t78 = (v4868 * v4824)
   t79 = (v4875 ^ v4771)
   t80 = (v4888 ^ v4886)
   t81 = (v4901 * v4886)
   t82 = (v4912 >> 0x3c)
   t83 = (v4921 >> 0x20)
   t84 = (v4923 >> (zext<64>(extract<7:0>(v4914)) & 0x3f))
   t85 = (v4937 ^ v4879)
   t86 = (v4930 ^ v4908)
   t87 = (v4946 * v4886)
   t88 = (v4953 ^ v4771)
   t89 = (v4964 ^ v4957)
   t90 = (v4864 ^ v4771)
   t91 = (v5076 + v5058)
   t92 = (v4966 | v4939)
   t93 = concat(0x0, ((v5098 == 1) ? 0x1 : 0x0))
   t94 = (v4206 ^ v5102)
   t95 = (v5104 * v5102)
   t96 = (v5115 >> 0x3c)
   t97 = (v5124 >> 0x20)
   t98 = (v5126 >> (zext<64>(extract<7:0>(v5117)) & 0x3f))
   t99 = (v5133 ^ v5111)
  t100 = (v5140 * v5102)
  t101 = (v5147 ^ v4771)
  t102 = concat(0x0, ((v5166 == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v5311)
  t104 = (v5336 ^ v5332)
  t105 = (v5338 * v5332)
  t106 = (v5349 >> 0x3c)
  t107 = (v5358 >> 0x20)
  t108 = (v5360 >> (zext<64>(extract<7:0>(v5351)) & 0x3f))
  t109 = (v5367 ^ v5345)
  t110 = (v5383 ^ v5381)
  t111 = (v5385 * v5381)
  t112 = (v5396 >> 0x3c)
  t113 = (v5405 >> 0x20)
  t114 = (v5407 >> (zext<64>(extract<7:0>(v5398)) & 0x3f))
  t115 = (v5374 * v5332)
  t116 = (v5414 ^ v5392)
  t117 = (v5425 * v5381)
  t118 = (v5421 ^ v5432)
  t119 = (v5445 ^ v5443)
  t120 = (v5447 * v5443)
  t121 = (v5458 >> 0x3c)
  t122 = (v5467 >> 0x20)
  t123 = (v5469 >> (zext<64>(extract<7:0>(v5460)) & 0x3f))
  t124 = (v5483 ^ v5436)
  t125 = (v5476 ^ v5454)
  t126 = (v5505 * v5443)
  t127 = (v5512 ^ v5432)
  t128 = (v5523 ^ v5516)
  t129 = (v5078 * v5319)
  t130 = (v5571 - v5543)
  t131 = (v5585 | v5525)
  t132 = concat(extract<63:8>(v5525), ((v5592 == 1) ? 0x1 : 0x0))
  t133 = (v5598 ^ v5596)
  t134 = (v5600 * v5596)
  t135 = (v5611 >> 0x3c)
  t136 = (v5620 >> 0x20)
  t137 = (v5622 >> (zext<64>(extract<7:0>(v5613)) & 0x3f))
  t138 = (v5629 ^ v5607)
  t139 = (v5643 * v5596)
  t140 = concat(0x0, (0x1 & ((v5592 == 1) ? 0x1 : 0x0)))
  t141 = (v5650 ^ v5432)
  t142 = (v5668 ^ v5661)
  t143 = concat(0x0, ((v5682 == 1) ? 0x1 : 0x0))
  t144 = (v5701 ^ v5699)
  t145 = (v5703 * v5699)
  t146 = (v5714 >> 0x3c)
  t147 = (v5723 >> 0x20)
  t148 = (v5725 >> (zext<64>(extract<7:0>(v5716)) & 0x3f))
  t149 = zext<?>(v5740)
  t150 = zext<?>(v5743)
  t151 = (v5732 ^ v5710)
  t152 = (v5751 * v5699)
  t153 = (v5758 ^ v5432)
  t154 = (v5581 + v5543)
  t155 = (v5777 - v5769)
  t156 = (v5787 + v5779)
  t157 = (v5789 * v5744)
  t158 = (v5797 + v5769)
  t159 = (v5826 ^ v5822)
  t160 = (v5828 * v5822)
  t161 = (v5839 >> 0x3c)
  t162 = (v5848 >> 0x20)
  t163 = (v5850 >> (zext<64>(extract<7:0>(v5841)) & 0x3f))
  t164 = (v5866 ^ v5864)
  t165 = (v5868 * v5864)
  t166 = (v5879 >> 0x3c)
  t167 = (v5888 >> 0x20)
  t168 = (v5890 >> (zext<64>(extract<7:0>(v5881)) & 0x3f))
  t169 = (v5857 ^ v5835)
  t170 = (v5904 * v5822)
  t171 = (v5897 ^ v5875)
  t172 = (v5915 * v5864)
  t173 = (v5922 ^ v5911)
  t174 = (v5933 ^ v5926)
  t175 = (v5944 ^ v5942)
  t176 = (v5946 * v5942)
  t177 = (v5957 >> 0x3c)
  t178 = (v5966 >> 0x20)
  t179 = (v5968 >> (zext<64>(extract<7:0>(v5959)) & 0x3f))
  t180 = (v5975 ^ v5953)
  t181 = (v5982 * v5942)
  t182 = (v5989 ^ v5911)
  t183 = (v6000 ^ v5993)
  t184 = (v6011 ^ v6009)
  t185 = (v6013 * v6009)
  t186 = (v6024 >> 0x3c)
  t187 = (v6033 >> 0x20)
  t188 = (v6035 >> (zext<64>(extract<7:0>(v6026)) & 0x3f))
  t189 = (v6002 | v5935)
  t190 = (v6042 ^ v6020)
  t191 = (v6056 * v6009)
  t192 = (v6063 ^ v5911)
  t193 = (v6074 ^ v6067)
  t194 = (v6096 - v5814)
  t195 = (v6076 | v6049)
  t196 = concat(0x0, ((v6117 == 1) ? 0x1 : 0x0))
  t197 = (v6134 ^ v6132)
  t198 = (v6136 * v6132)
  t199 = (v6147 >> 0x3c)
  t200 = (v6156 >> 0x20)
  t201 = (v6158 >> (zext<64>(extract<7:0>(v6149)) & 0x3f))
  t202 = (v6165 ^ v6143)
  t203 = (v6172 * v6132)
  t204 = (v6179 ^ v5911)
  t205 = (v6190 - v5814)
  t206 = (v6210 ^ v6208)
  t207 = (v6212 * v6208)
  t208 = (v6223 >> 0x3c)
  t209 = (v6232 >> 0x20)
  t210 = (v6236 >> (zext<64>(extract<7:0>(v6225)) & 0x3f))
  t211 = (v6250 + v6200)
  t212 = (v6243 ^ v6234)
  t213 = (v6260 * v6208)
  t214 = (v6267 ^ v3113)
  t215 = (v6305 - v5814)
  t216 = concat(extract<63:8>(v5814), ((v3221 == 1) ? 0x1 : 0x0))
  t217 = concat(extract<63:8>(v5814), (((v3221 == 1) ? 0x1 : 0x0) & ((v3123 == 1) ? 0x1 : 0x0)))
  t218 = concat(extract<63:8>(v5814), ((((v3221 == 1) ? 0x1 : 0x0) & ((v3123 == 1) ? 0x1 : 0x0)) & ((v3295 == 1) ? 0x1 : 0x0)))
  t219 = zext<?>(v6348)
  t220 = (v6371 - v6297)
  t221 = (v6408 + v6400)
  t222 = (v6297 + v4154)
  t223 = (v6434 + v6426)
  t224 = (v6486 & 0xffffffffffffff00)
  t225 = (v6488 | v6495)
  t226 = (v6484 - v6497)
  t227 = (v6512 * v5312)
  t228 = (v6497 + v6514)
  t229 = -(v6518)
  t230 = (v6514 + v6536)
  t231 = (v6504 - v6540)
  t232 = (v6558 - v6518)
  t233 = (v6518 + v6536)
  t234 = (v6565 - v6536)
  t235 = (v6589 * v5801)
  t236 = (v6581 - v6591)
  t237 = (v6603 + v6595)
  t238 = (v6573 + v6591)
  t239 = (v6548 - v6591)
  t240 = (v6782 | v5485)
  t241 = (v6784 | v5525)
  t242 = concat(extract<63:8>(v6820), ((v6816 == 0) ? 0x1 : 0x0))
  t243 = concat(extract<63:8>(v6820), (((v6816 == 0) ? 0x1 : 0x0) & 0x20))
  t244 = zext<?>(v6905)
  t245 = (v6908 * v6925)
  t246 = (v6923 + v6933)
  t247 = (v6937 - v6933)
  t248 = (v6925 - v6933)
  t249 = (v7032 - v7014)
  t250 = (v7042 + v7034)
  t251 = (v7063 * v7065)
  t252 = (v7071 * v7065)
  t253 = (v7065 | v7077)
  t254 = (v7102 + v5762)
  t255 = (v7067 + v7112)
  t256 = (v7112 - v7122)
  t257 = (v7104 + v7124)
  t258 = (v7132 * v7140)
  t259 = (v7122 + v7142)
  t260 = (v6183 - v7146)
  t261 = (v7156 + v7148)
  t262 = (v7166 + v7073)
  t263 = (v7073 - v7176)
  t264 = (v7188 + v7180)
  t265 = (v7190 * v7140)
  t266 = (v7180 - v7198)
  t267 = (v7210 + v7202)
  t268 = (v7238 + v7230)
  t269 = (v7252 | v7095)
  t270 = (v7259 * v7044)
  t271 = (v7272 + v7266)
  t272 = (v7146 + v7354)
  t273 = (v7366 - v7358)
  t274 = (v7376 - v7146)
  t275 = (v7410 + v7408)
  t276 = (v7122 + v7354)
  t277 = (v7420 + v7142)
  t278 = (v7452 + v7444)
  t279 = (v7544 + v7536)
  t280 = (v7566 + v7558)
  t281 = (v7114 + v7176)
  t282 = (v7580 + v7198)
  t283 = (v7628 + v7620)
  t284 = (v7630 + v6448)
  t285 = extract<63:56>(v2048)
  t286 = extract<55:48>(v2048)
  t287 = extract<47:40>(v2048)
  t288 = extract<39:32>(v2048)
  t289 = extract<31:24>(v2048)
  t290 = extract<23:16>(v2048)
  t291 = extract<15:8>(v2048)
  t292 = extract<63:56>(v2050)
  t293 = extract<55:48>(v2050)
  t294 = extract<47:40>(v2050)
  t295 = extract<39:32>(v2050)
  t296 = extract<31:24>(v2050)
  t297 = extract<23:16>(v2050)
  t298 = extract<15:8>(v2050)
  t299 = extract<63:56>(v2054)
  t300 = extract<55:48>(v2054)
  t301 = extract<47:40>(v2054)
  t302 = extract<39:32>(v2054)
  t303 = extract<31:24>(v2054)
  t304 = extract<23:16>(v2054)
  t305 = extract<15:8>(v2054)
  t306 = extract<63:56>(v2058)
  t307 = extract<55:48>(v2058)
  t308 = extract<47:40>(v2058)
  t309 = extract<39:32>(v2058)
  t310 = extract<31:24>(v2058)
  t311 = extract<23:16>(v2058)
  t312 = extract<15:8>(v2058)
  t313 = extract<63:56>(v2056)
  t314 = extract<55:48>(v2056)
  t315 = extract<47:40>(v2056)
  t316 = extract<39:32>(v2056)
  t317 = extract<31:24>(v2056)
  t318 = extract<23:16>(v2056)
  t319 = extract<15:8>(v2056)
  t320 = extract<63:56>(v2051)
  t321 = extract<55:48>(v2051)
  t322 = extract<47:40>(v2051)
  t323 = extract<39:32>(v2051)
  t324 = extract<31:24>(v2051)
  t325 = extract<23:16>(v2051)
  t326 = extract<15:8>(v2051)
  t327 = extract<63:56>(v2053)
  t328 = extract<55:48>(v2053)
  t329 = extract<47:40>(v2053)
  t330 = extract<39:32>(v2053)
  t331 = extract<31:24>(v2053)
  t332 = extract<23:16>(v2053)
  t333 = extract<15:8>(v2053)
  t334 = extract<63:56>(v2055)
  t335 = extract<55:48>(v2055)
  t336 = extract<47:40>(v2055)
  t337 = extract<39:32>(v2055)
  t338 = extract<31:24>(v2055)
  t339 = extract<23:16>(v2055)
  t340 = extract<15:8>(v2055)
  t341 = extract<63:56>(v2057)
  t342 = extract<55:48>(v2057)
  t343 = extract<47:40>(v2057)
  t344 = extract<39:32>(v2057)
  t345 = extract<31:24>(v2057)
  t346 = extract<23:16>(v2057)
  t347 = extract<15:8>(v2057)
  t348 = extract<63:56>(v2403)
  t349 = extract<55:48>(v2403)
  t350 = extract<47:40>(v2403)
  t351 = extract<39:32>(v2403)
  t352 = extract<31:24>(v2403)
  t353 = extract<23:16>(v2403)
  t354 = extract<15:8>(v2403)
  t355 = extract<63:56>(v2059)
  t356 = extract<55:48>(v2059)
  t357 = extract<47:40>(v2059)
  t358 = extract<39:32>(v2059)
  t359 = extract<31:24>(v2059)
  t360 = extract<23:16>(v2059)
  t361 = extract<15:8>(v2059)
  t362 = extract<63:56>(v2049)
  t363 = extract<55:48>(v2049)
  t364 = extract<47:40>(v2049)
  t365 = extract<39:32>(v2049)
  t366 = extract<31:24>(v2049)
  t367 = extract<23:16>(v2049)
  t368 = extract<15:8>(v2049)
  t369 = extract<63:56>(v2835)
  t370 = extract<55:48>(v2835)
  t371 = extract<47:40>(v2835)
  t372 = extract<39:32>(v2835)
  t373 = extract<31:24>(v2835)
  t374 = extract<23:16>(v2835)
  t375 = extract<15:8>(v2835)
  t376 = extract<63:56>(v2937)
  t377 = extract<55:48>(v2937)
  t378 = extract<47:40>(v2937)
  t379 = extract<39:32>(v2937)
  t380 = extract<31:24>(v2937)
  t381 = extract<23:16>(v2937)
  t382 = extract<15:8>(v2937)
  t383 = (v3106 - v3115)
  t384 = ((v3123 == 1) ? 0x1 : 0x0)
  t385 = extract<63:56>(v3042)
  t386 = extract<55:48>(v3042)
  t387 = extract<47:40>(v3042)
  t388 = extract<39:32>(v3042)
  t389 = extract<31:24>(v3042)
  t390 = extract<23:16>(v3042)
  t391 = extract<15:8>(v3042)
  t392 = extract<63:56>(v3113)
  t393 = extract<55:48>(v3113)
  t394 = extract<47:40>(v3113)
  t395 = extract<39:32>(v3113)
  t396 = extract<31:24>(v3113)
  t397 = extract<23:16>(v3113)
  t398 = extract<15:8>(v3113)
  t399 = (v3206 - v3213)
  t400 = ((v3221 == 1) ? 0x1 : 0x0)
  t401 = (v3280 - v3287)
  t402 = ((((v3295 == 1) ? 0x1 : 0x0) & ((v3123 == 1) ? 0x1 : 0x0)) & ((v3221 == 1) ? 0x1 : 0x0))
  t403 = zext<?>(v3333)
  t404 = extract<63:56>(v4167)
  t405 = extract<55:48>(v4167)
  t406 = extract<47:40>(v4167)
  t407 = extract<39:32>(v4167)
  t408 = extract<31:24>(v4167)
  t409 = extract<23:16>(v4167)
  t410 = extract<15:8>(v4167)
  t411 = extract<63:56>(v4221)
  t412 = extract<55:48>(v4221)
  t413 = extract<47:40>(v4221)
  t414 = extract<39:32>(v4221)
  t415 = extract<31:24>(v4221)
  t416 = extract<23:16>(v4221)
  t417 = extract<15:8>(v4221)
  t418 = extract<63:56>(v4234)
  t419 = extract<55:48>(v4234)
  t420 = extract<47:40>(v4234)
  t421 = extract<39:32>(v4234)
  t422 = extract<31:24>(v4234)
  t423 = extract<23:16>(v4234)
  t424 = extract<15:8>(v4234)
  t425 = extract<63:56>(v4546)
  t426 = extract<55:48>(v4546)
  t427 = extract<47:40>(v4546)
  t428 = extract<39:32>(v4546)
  t429 = extract<31:24>(v4546)
  t430 = extract<23:16>(v4546)
  t431 = extract<15:8>(v4546)
  t432 = extract<63:56>(v4613)
  t433 = extract<55:48>(v4613)
  t434 = extract<47:40>(v4613)
  t435 = extract<39:32>(v4613)
  t436 = extract<31:24>(v4613)
  t437 = extract<23:16>(v4613)
  t438 = extract<15:8>(v4613)
  t439 = extract<63:56>(v4651)
  t440 = extract<55:48>(v4651)
  t441 = extract<47:40>(v4651)
  t442 = extract<39:32>(v4651)
  t443 = extract<31:24>(v4651)
  t444 = extract<23:16>(v4651)
  t445 = extract<15:8>(v4651)
  t446 = extract<63:56>(v4206)
  t447 = extract<55:48>(v4206)
  t448 = extract<47:40>(v4206)
  t449 = extract<39:32>(v4206)
  t450 = extract<31:24>(v4206)
  t451 = extract<23:16>(v4206)
  t452 = extract<15:8>(v4206)
  t453 = extract<63:56>(v5058)
  t454 = extract<55:48>(v5058)
  t455 = extract<47:40>(v5058)
  t456 = extract<39:32>(v5058)
  t457 = extract<31:24>(v5058)
  t458 = extract<23:16>(v5058)
  t459 = extract<15:8>(v5058)
  t460 = (v5151 - v5158)
  t461 = (extract<31:0>(v5309) & extract<31:0>(v5100))
  t462 = extract<63:56>(v5312)
  t463 = extract<55:48>(v5312)
  t464 = extract<47:40>(v5312)
  t465 = extract<39:32>(v5312)
  t466 = extract<31:24>(v5311)
  t467 = extract<23:16>(v5311)
  t468 = extract<15:8>(v5311)
  t469 = extract<63:56>(v5485)
  t470 = extract<55:48>(v5485)
  t471 = extract<47:40>(v5485)
  t472 = extract<39:32>(v5485)
  t473 = extract<31:24>(v5485)
  t474 = extract<23:16>(v5485)
  t475 = extract<15:8>(v5485)
  t476 = extract<63:56>(v5525)
  t477 = extract<55:48>(v5525)
  t478 = extract<47:40>(v5525)
  t479 = extract<39:32>(v5525)
  t480 = extract<31:24>(v5525)
  t481 = extract<23:16>(v5525)
  t482 = extract<15:8>(v5525)
  t483 = extract<63:56>(v5677)
  t484 = extract<55:48>(v5677)
  t485 = extract<47:40>(v5677)
  t486 = extract<39:32>(v5677)
  t487 = extract<31:24>(v5677)
  t488 = extract<23:16>(v5677)
  t489 = extract<15:8>(v5677)
  t490 = (0x1 & ((v5592 == 1) ? 0x1 : 0x0))
  t491 = zext<?>(v5739)
  t492 = (extract<31:0>(v5697) & v5740)
  t493 = extract<63:56>(v5744)
  t494 = extract<55:48>(v5744)
  t495 = extract<47:40>(v5744)
  t496 = extract<39:32>(v5744)
  t497 = extract<31:24>(v5743)
  t498 = extract<23:16>(v5743)
  t499 = extract<15:8>(v5743)
  t500 = extract<63:56>(v6271)
  t501 = extract<55:48>(v6271)
  t502 = extract<47:40>(v6271)
  t503 = extract<39:32>(v6271)
  t504 = extract<31:24>(v6271)
  t505 = extract<23:16>(v6271)
  t506 = extract<15:8>(v6271)
  t507 = ((((v3221 == 1) ? 0x1 : 0x0) & ((v3123 == 1) ? 0x1 : 0x0)) & ((v3295 == 1) ? 0x1 : 0x0))
  t508 = zext<?>(v6347)
  t509 = extract<63:56>(v6448)
  t510 = extract<55:48>(v6448)
  t511 = extract<47:40>(v6448)
  t512 = extract<39:32>(v6448)
  t513 = extract<31:24>(v6448)
  t514 = extract<23:16>(v6448)
  t515 = extract<15:8>(v6448)
  t516 = extract<63:56>(v6820)
  t517 = extract<55:48>(v6820)
  t518 = extract<47:40>(v6820)
  t519 = extract<39:32>(v6820)
  t520 = extract<31:24>(v6820)
  t521 = extract<23:16>(v6820)
  t522 = extract<15:8>(v6820)
  t523 = extract<63:56>(v6706)
  t524 = extract<55:48>(v6706)
  t525 = extract<47:40>(v6706)
  t526 = extract<39:32>(v6706)
  t527 = extract<31:24>(v6706)
  t528 = extract<23:16>(v6706)
  t529 = extract<15:8>(v6706)
  t530 = (((v6816 == 0) ? 0x1 : 0x0) & 0x20)
  t531 = zext<?>(v6904)
  t532 = extract<63:56>(v6993)
  t533 = extract<55:48>(v6993)
  t534 = extract<47:40>(v6993)
  t535 = extract<39:32>(v6993)
  t536 = extract<31:24>(v6993)
  t537 = extract<23:16>(v6993)
  t538 = extract<15:8>(v6993)
  t539 = extract<63:56>(v7044)
  t540 = extract<55:48>(v7044)
  t541 = extract<47:40>(v7044)
  t542 = extract<39:32>(v7044)
  t543 = extract<31:24>(v7044)
  t544 = extract<23:16>(v7044)
  t545 = extract<15:8>(v7044)
  t546 = extract<63:56>(v7280)
  t547 = extract<55:48>(v7280)
  t548 = extract<47:40>(v7280)
  t549 = extract<39:32>(v7280)
  t550 = extract<31:24>(v7280)
  t551 = extract<23:16>(v7280)
  t552 = extract<15:8>(v7280)
  t553 = extract<63:56>(v7468)
  t554 = extract<55:48>(v7468)
  t555 = extract<47:40>(v7468)
  t556 = extract<39:32>(v7468)
  t557 = extract<31:24>(v7468)
  t558 = extract<23:16>(v7468)
  t559 = extract<15:8>(v7468)
  t560 = extract<7:0>(v7706)
  t561 = (0x2 * extract<7:0>(v7706))
  t562 = (0x3 * extract<7:0>(v7706))
  t563 = (0x4 * extract<7:0>(v7706))
  t564 = (0x5 * extract<7:0>(v7706))
  t565 = (0x6 * extract<7:0>(v7706))
  t566 = (0x7 * extract<7:0>(v7706))
  t567 = (0x8 * extract<7:0>(v7706))
  t568 = (0x9 * extract<7:0>(v7706))
  t569 = (0xa * extract<7:0>(v7706))
  t570 = (0xb * extract<7:0>(v7706))
  t571 = (0xc * extract<7:0>(v7706))
  t572 = (0xd * extract<7:0>(v7706))
  t573 = (0xe * extract<7:0>(v7706))
  t574 = (0xf * extract<7:0>(v7706))
  t575 = (0x10 * extract<7:0>(v7706))
  t576 = (0x11 * extract<7:0>(v7706))
  t577 = (0x12 * extract<7:0>(v7706))
  t578 = (0x13 * extract<7:0>(v7706))
  t579 = (0x14 * extract<7:0>(v7706))
  t580 = (0x15 * extract<7:0>(v7706))
  t581 = (0x16 * extract<7:0>(v7706))
  t582 = (0x17 * extract<7:0>(v7706))
  t583 = (0x18 * extract<7:0>(v7706))
  t584 = (0x19 * extract<7:0>(v7706))
  t585 = (0x1a * extract<7:0>(v7706))
  t586 = (0x1b * extract<7:0>(v7706))
  t587 = (0x1c * extract<7:0>(v7706))
  t588 = (0x1d * extract<7:0>(v7706))
  t589 = (0x1e * extract<7:0>(v7706))
  t590 = (0x1f * extract<7:0>(v7706))
  t591 = (0x20 * extract<7:0>(v7706))
  t592 = (0x21 * extract<7:0>(v7706))
  t593 = (0x22 * extract<7:0>(v7706))
  t594 = (0x23 * extract<7:0>(v7706))
  t595 = (0x24 * extract<7:0>(v7706))
  t596 = (0x25 * extract<7:0>(v7706))
  t597 = (0x26 * extract<7:0>(v7706))
  t598 = (0x27 * extract<7:0>(v7706))
  t599 = (0x28 * extract<7:0>(v7706))
  t600 = (0x29 * extract<7:0>(v7706))
  t601 = (0x2a * extract<7:0>(v7706))
  t602 = (0x2b * extract<7:0>(v7706))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1419006db: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428457b2: mov rbp, rsp
    rbp = v2770;

    // 0x1428457bc: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x1428457c1: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1428457ed: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x14284580c: mov r13, rdi
    r13 = v2865;

    // 0x14284582c: add rax, r9
    rax = t1;

    // 0x142845833: sub rdx, rax
    rdx = t2;

    // 0x142845840: add rsi, rdx
    rsi = t3;

    // 0x142845847: add rsi, rax
    rsi = v2905;

    // 0x14284587c: mov rdi, r8
    rdi = v2792;

    // 0x14284587f: xor rdi, rsi
    rdi = t4;

    // 0x142845882: imul rdi, rsi
    rdi = t5;

    // 0x142845886: mov rcx, rdi
    rcx = v2998;

    // 0x142845889: shr rcx, 0x3c
    rcx = t6;

    // 0x14284588d: mov rdx, rdi
    rdx = v2998;

    // 0x142845890: shr rdx, 0x20
    rdx = t7;

    // 0x142845894: shr rdx, cl
    rdx = t8;

    // 0x142845897: xor rdx, rdi
    rdx = t9;

    // 0x14284589a: imul rdx, rsi
    rdx = t10;

    // 0x1428458a8: mov rdi, r8
    rdi = v2792;

    // 0x1428458ab: mov r9, r8
    r9 = v2792;

    // 0x1428458ae: xor rdi, rsi
    rdi = t11;

    // 0x1428458b1: imul rdi, rsi
    rdi = t12;

    // 0x1428458b5: mov rcx, rdi
    rcx = v3051;

    // 0x1428458b8: shr rcx, 0x3c
    rcx = t13;

    // 0x1428458bc: mov r8, rdi
    r8 = v3051;

    // 0x1428458bf: shr r8, 0x20
    r8 = t14;

    // 0x1428458c3: shr r8, cl
    r8 = t15;

    // 0x1428458c6: xor r8, rdi
    r8 = t16;

    // 0x1428458c9: imul r8, rsi
    r8 = t17;

    // 0x1428458d8: xor rdx, r8
    rdx = t18;

    // 0x1428458db: mov r10, r8
    r10 = v3087;

    // 0x1428458eb: sete r8b
    r8 = t19;

    // 0x1428458fd: mov rsi, r9
    rsi = v3042;

    // 0x142845900: mov r15, r9
    r15 = v3042;

    // 0x14284590a: xor rsi, rdx
    rsi = t20;

    // 0x14284590d: imul rsi, rdx
    rsi = t21;

    // 0x142845911: mov rcx, rsi
    rcx = v3155;

    // 0x142845914: shr rcx, 0x3c
    rcx = t22;

    // 0x142845918: mov rdi, rsi
    rdi = v3155;

    // 0x14284591b: shr rdi, 0x20
    rdi = t23;

    // 0x14284591f: shr rdi, cl
    rdi = t24;

    // 0x142845922: xor rdi, rsi
    rdi = t25;

    // 0x142845925: imul rdi, rdx
    rdi = t26;

    // 0x14284592d: xor rdi, r10
    rdi = t27;

    // 0x14284593d: sete r9b
    r9 = t28;

    // 0x14284594f: mov rsi, r15
    rsi = v3135;

    // 0x142845952: xor rsi, rdx
    rsi = t29;

    // 0x142845955: imul rsi, rdx
    rsi = t30;

    // 0x142845959: mov rcx, rsi
    rcx = v3240;

    // 0x14284595c: shr rcx, 0x3c
    rcx = t31;

    // 0x142845960: mov rdi, rsi
    rdi = v3240;

    // 0x142845963: shr rdi, 0x20
    rdi = t32;

    // 0x142845967: shr rdi, cl
    rdi = t33;

    // 0x14284596a: xor rdi, rsi
    rdi = t34;

    // 0x14284596d: imul rdi, rdx
    rdi = t35;

    // 0x142845971: xor rdi, r10
    rdi = t36;

    // 0x142845981: sete cl
    rcx = t37;

    // 0x14284598f: and cl, r8b
    rcx = t38;

    // 0x142845992: and cl, r9b
    rcx = t39;

    // 0x142845995: movzx edx, cl
    rdx = t40;

    // 0x14284599f: or rdx, rax
    rdx = v3312;

    // 0x1428459ac: imul rax, rdx
    rax = v3362;

    // 0x1428459ba: imul rcx, rdx
    rcx = v3368;

    // 0x1428459c8: imul rsi, rdx
    rsi = v3374;

    // 0x1428459d6: imul rdi, rdx
    rdi = v3380;

    // 0x1428459e4: imul r8, rdx
    r8 = v3386;

    // 0x1428459f2: imul r9, rdx
    r9 = v3392;

    // 0x142845a03: mov r10, rdx
    r10 = v3400;

    // 0x142845a2e: mov rdi, rdx
    rdi = v3444;

    // 0x142845a59: mov r8, rdx
    r8 = v3488;

    // 0x142845aa1: imul r15, r13
    r15 = v3558;

    // 0x142845ad5: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x142845add: sub rax, rcx
    rax = v3622;

    // 0x142845af3: add r15, rcx
    r15 = v3658;

    // 0x142845afa: add r15, rsi
    r15 = v3666;

    // 0x142845afd: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142845b05: mov r9, rax
    r9 = v3686;

    // 0x142845b08: mov rsi, rax
    rsi = v3686;

    // 0x142845b20: mov rax, r9
    rax = v3703;

    // 0x142845b26: mov rcx, rax
    rcx = v3714;

    // 0x142845b7f: mov rsi, rdx
    rsi = v3796;

    // 0x142845b8f: add rax, rcx
    rax = v3719;

    // 0x142845bc3: mov r10, rax
    r10 = v3811;

    // 0x142845bca: mov r9, rax
    r9 = v3811;

    // 0x142845c0f: mov rdx, rax
    rdx = v3811;

    // 0x142845c5a: mov r9, qword ptr [rbp - 0x40]
    r9 = v2673;

    // 0x142845c66: mov r10, qword ptr [r9]
    r10 = v2710;

    // 0x142845c6d: mov r10, qword ptr [r9 + 8]
    r10 = v2048;

    // 0x142845c8e: mov r12, qword ptr [r9 + 0x88]
    r12 = v2058;

    // 0x142845c95: mov rbx, qword ptr [r9 + 0xc0]
    rbx = v2390;

    // 0x142845ca3: mov r10, qword ptr [r9 + 0x158]
    r10 = v2059;

    // 0x142845cae: mov r10, qword ptr [r9 + 0x170]
    r10 = v2049;

    // 0x142845cd4: mov r10, qword ptr [rbp - 0x18]
    r10 = v2937;

    // 0x142845d19: mov rcx, rdx
    rcx = v4333;

    // 0x142845d36: mov r8, qword ptr [rbp - 0x28]
    r8 = v2794;

    // 0x142845d40: imul rdx, qword ptr [rbp - 0x30]
    rdx = v4365;

    // 0x142845d6a: add rax, rsi
    rax = v4424;

    // 0x142845d7f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2835;

    // 0x142845d83: sub rdi, rax
    rdi = t41;

    // 0x142845d93: add rax, rdi
    rax = t42;

    // 0x142845da0: add rdx, rax
    rdx = t43;

    // 0x142845da3: mov rsi, rdx
    rsi = v4488;

    // 0x142845db3: add rax, rdi
    rax = t44;

    // 0x142845dc0: add rdx, rax
    rdx = t45;

    // 0x142845dc3: mov r10, rdx
    r10 = v4517;

    // 0x142845dd3: add rax, rdi
    rax = t46;

    // 0x142845de0: add rdx, rax
    rdx = t47;

    // 0x142845df4: add rax, rdi
    rax = t48;

    // 0x142845e01: add rdx, rax
    rdx = t49;

    // 0x142845e04: mov r11, rdx
    r11 = v4584;

    // 0x142845e14: add rax, rdi
    rax = t50;

    // 0x142845e21: add rdx, rax
    rdx = t51;

    // 0x142845e35: add rax, rdi
    rax = t52;

    // 0x142845e42: add rdx, rax
    rdx = t53;

    // 0x142845e56: add rax, rdi
    rax = t54;

    // 0x142845e63: add r15, rax
    r15 = t55;

    // 0x142845e73: add rdx, rdi
    rdx = t56;

    // 0x142845e80: mov r8, r12
    r8 = v4206;

    // 0x142845e83: xor r8, rdi
    r8 = t57;

    // 0x142845e86: imul r8, rdi
    r8 = t58;

    // 0x142845e8a: mov rcx, r8
    rcx = v4725;

    // 0x142845e8d: shr rcx, 0x3c
    rcx = t59;

    // 0x142845e91: mov rax, r8
    rax = v4725;

    // 0x142845e94: shr rax, 0x20
    rax = t60;

    // 0x142845e98: shr rax, cl
    rax = t61;

    // 0x142845ea5: add r13, rdx
    r13 = t62;

    // 0x142845ea8: xor rax, r8
    rax = t63;

    // 0x142845eab: imul rax, rdi
    rax = t64;

    // 0x142845eb9: mov rdi, r12
    rdi = v4206;

    // 0x142845ebc: xor rdi, r9
    rdi = t65;

    // 0x142845ebf: imul rdi, r9
    rdi = t66;

    // 0x142845ec3: mov rcx, rdi
    rcx = v4786;

    // 0x142845ec6: shr rcx, 0x3c
    rcx = t67;

    // 0x142845eca: mov r8, rdi
    r8 = v4786;

    // 0x142845ecd: shr r8, 0x20
    r8 = t68;

    // 0x142845ed1: shr r8, cl
    r8 = t69;

    // 0x142845ed4: xor r8, rdi
    r8 = t70;

    // 0x142845ed7: mov r14, r8
    r14 = v4815;

    // 0x142845ee4: mov rbx, r12
    rbx = v4206;

    // 0x142845ee7: xor rbx, r8
    rbx = t71;

    // 0x142845eea: imul rbx, r8
    rbx = t72;

    // 0x142845eee: mov rcx, rbx
    rcx = v4835;

    // 0x142845ef1: shr rcx, 0x3c
    rcx = t73;

    // 0x142845ef5: mov rdi, rbx
    rdi = v4835;

    // 0x142845ef8: shr rdi, 0x20
    rdi = t74;

    // 0x142845efc: shr rdi, cl
    rdi = t75;

    // 0x142845eff: imul r14, r9
    r14 = t76;

    // 0x142845f03: xor rdi, rbx
    rdi = t77;

    // 0x142845f06: imul rdi, r8
    rdi = t78;

    // 0x142845f0a: xor rdi, rax
    rdi = t79;

    // 0x142845f17: mov r8, r12
    r8 = v4206;

    // 0x142845f21: xor r8, r9
    r8 = t80;

    // 0x142845f24: imul r8, r9
    r8 = t81;

    // 0x142845f28: mov rcx, r8
    rcx = v4908;

    // 0x142845f2b: shr rcx, 0x3c
    rcx = t82;

    // 0x142845f2f: mov rbx, r8
    rbx = v4908;

    // 0x142845f32: shr rbx, 0x20
    rbx = t83;

    // 0x142845f36: shr rbx, cl
    rbx = t84;

    // 0x142845f43: xor rcx, rdi
    rcx = t85;

    // 0x142845f46: xor rbx, r8
    rbx = t86;

    // 0x142845f49: imul rbx, r9
    rbx = t87;

    // 0x142845f4d: xor rbx, rax
    rbx = t88;

    // 0x142845f5a: xor rdi, rbx
    rdi = t89;

    // 0x142845f5d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2985;

    // 0x142845f61: mov r9, rsi
    r9 = v4496;

    // 0x142845f68: mov rsi, r10
    rsi = v4525;

    // 0x142845f6f: mov r8, qword ptr [rbp - 0x10]
    r8 = v4546;

    // 0x142845f7f: mov r10, qword ptr [rbp - 0x18]
    r10 = v4613;

    // 0x142845f87: mov r11, qword ptr [rbp - 0x58]
    r11 = v4651;

    // 0x142845f9b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2794;

    // 0x142845fad: xor r14, rax
    r14 = t90;

    // 0x142845fbe: add r13, r14
    r13 = t91;

    // 0x142845fc3: or rdi, rcx
    rdi = t92;

    // 0x142845fc6: sete dl
    rdx = t93;

    // 0x142845fd3: xor r12, rdi
    r12 = t94;

    // 0x142845fd6: imul r12, rdi
    r12 = t95;

    // 0x142845fda: mov rcx, r12
    rcx = v5111;

    // 0x142845fdd: shr rcx, 0x3c
    rcx = t96;

    // 0x142845fe1: mov r14, r12
    r14 = v5111;

    // 0x142845fe4: shr r14, 0x20
    r14 = t97;

    // 0x142845fe8: shr r14, cl
    r14 = t98;

    // 0x142845feb: xor r14, r12
    r14 = t99;

    // 0x142845fee: imul r14, rdi
    r14 = t100;

    // 0x142845ff2: xor r14, rax
    r14 = t101;

    // 0x142846015: mov rax, qword ptr [rbp - 0x10]
    rax = v4993;

    // 0x14284602d: mov r8, r14
    r8 = v5168;

    // 0x142846035: sete al
    rax = t102;

    // 0x142846038: and eax, edx
    rax = t103;

    // 0x14284603a: mov r10, rax
    r10 = v5312;

    // 0x14284604b: mov r15, qword ptr [rbp - 0x48]
    r15 = v4221;

    // 0x14284604f: mov rax, r15
    rax = v5334;

    // 0x142846052: xor rax, rdx
    rax = t104;

    // 0x142846055: imul rax, rdx
    rax = t105;

    // 0x142846059: mov rcx, rax
    rcx = v5345;

    // 0x14284605c: shr rcx, 0x3c
    rcx = t106;

    // 0x142846060: mov rsi, rax
    rsi = v5345;

    // 0x142846063: shr rsi, 0x20
    rsi = t107;

    // 0x142846067: shr rsi, cl
    rsi = t108;

    // 0x14284606a: xor rsi, rax
    rsi = t109;

    // 0x142846077: mov r9, r15
    r9 = v5334;

    // 0x14284607a: xor r9, rdi
    r9 = t110;

    // 0x14284607d: imul r9, rdi
    r9 = t111;

    // 0x142846081: mov rcx, r9
    rcx = v5392;

    // 0x142846084: shr rcx, 0x3c
    rcx = t112;

    // 0x142846088: mov rax, r9
    rax = v5392;

    // 0x14284608b: shr rax, 0x20
    rax = t113;

    // 0x14284608f: shr rax, cl
    rax = t114;

    // 0x142846092: imul rsi, rdx
    rsi = t115;

    // 0x142846096: xor rax, r9
    rax = t116;

    // 0x142846099: imul rax, rdi
    rax = t117;

    // 0x14284609d: xor rsi, rax
    rsi = t118;

    // 0x1428460aa: mov rdi, r15
    rdi = v5334;

    // 0x1428460ad: xor rdi, rdx
    rdi = t119;

    // 0x1428460b0: imul rdi, rdx
    rdi = t120;

    // 0x1428460b4: mov rcx, rdi
    rcx = v5454;

    // 0x1428460b7: shr rcx, 0x3c
    rcx = t121;

    // 0x1428460bb: mov r9, rdi
    r9 = v5454;

    // 0x1428460be: shr r9, 0x20
    r9 = t122;

    // 0x1428460c2: shr r9, cl
    r9 = t123;

    // 0x1428460cf: xor rcx, rsi
    rcx = t124;

    // 0x1428460d2: mov r12, rcx
    r12 = v5485;

    // 0x1428460dc: xor r9, rdi
    r9 = t125;

    // 0x1428460df: imul r9, rdx
    r9 = t126;

    // 0x1428460e3: xor r9, rax
    r9 = t127;

    // 0x1428460f0: xor rdx, r9
    rdx = t128;

    // 0x1428460fa: imul r13, r10
    r13 = t129;

    // 0x1428460fe: mov r14, qword ptr [rbp - 0x28]
    r14 = v2794;

    // 0x142846105: mov r11, qword ptr [rbp - 0x30]
    r11 = v2865;

    // 0x14284611a: sub rsi, r13
    rsi = t130;

    // 0x14284611d: imul rsi, rcx
    rsi = v5573;

    // 0x142846121: mov rcx, r12
    rcx = v5492;

    // 0x142846124: or rcx, rdx
    rcx = t131;

    // 0x142846127: sete dl
    rdx = t132;

    // 0x142846134: mov r9, r15
    r9 = v5334;

    // 0x142846137: xor r9, rdi
    r9 = t133;

    // 0x14284613a: imul r9, rdi
    r9 = t134;

    // 0x14284613e: mov rcx, r9
    rcx = v5607;

    // 0x142846141: shr rcx, 0x3c
    rcx = t135;

    // 0x142846145: mov r10, r9
    r10 = v5607;

    // 0x142846148: shr r10, 0x20
    r10 = t136;

    // 0x14284614c: shr r10, cl
    r10 = t137;

    // 0x14284614f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5024;

    // 0x142846158: xor r10, r9
    r10 = t138;

    // 0x14284615b: imul r10, rdi
    r10 = t139;

    // 0x14284615f: and r11b, dl
    r11 = t140;

    // 0x142846162: xor r10, rax
    r10 = t141;

    // 0x142846171: xor rdx, r10
    rdx = t142;

    // 0x142846178: sete cl
    rcx = t143;

    // 0x14284617b: mov rdi, rcx
    rdi = v5695;

    // 0x142846188: mov r9, r15
    r9 = v5334;

    // 0x14284618b: xor r9, rdx
    r9 = t144;

    // 0x14284618e: imul r9, rdx
    r9 = t145;

    // 0x142846192: mov rcx, r9
    rcx = v5710;

    // 0x142846195: shr rcx, 0x3c
    rcx = t146;

    // 0x142846199: mov rbx, r9
    rbx = v5710;

    // 0x14284619c: shr rbx, 0x20
    rbx = t147;

    // 0x1428461a0: shr rbx, cl
    rbx = t148;

    // 0x1428461a3: movzx ecx, r11b
    rcx = t149;

    // 0x1428461a7: and edi, ecx
    rdi = t150;

    // 0x1428461a9: xor rbx, r9
    rbx = t151;

    // 0x1428461ac: imul rbx, rdx
    rbx = t152;

    // 0x1428461b0: xor rbx, rax
    rbx = t153;

    // 0x1428461b3: add rsi, r13
    rsi = t154;

    // 0x1428461b6: mov rcx, rbx
    rcx = v5762;

    // 0x1428461b9: sub rcx, rsi
    rcx = t155;

    // 0x1428461c6: add rax, rcx
    rax = t156;

    // 0x1428461c9: imul rax, rdi
    rax = t157;

    // 0x1428461cd: mov r15, rdi
    r15 = v5744;

    // 0x1428461d4: add rax, rsi
    rax = t158;

    // 0x1428461e1: mov r13, qword ptr [rbp - 0x90]
    r13 = v4206;

    // 0x1428461e8: mov rdi, r13
    rdi = v5824;

    // 0x1428461eb: xor rdi, rsi
    rdi = t159;

    // 0x1428461ee: imul rdi, rsi
    rdi = t160;

    // 0x1428461f2: mov rcx, rdi
    rcx = v5835;

    // 0x1428461f5: shr rcx, 0x3c
    rcx = t161;

    // 0x1428461f9: mov rdx, rdi
    rdx = v5835;

    // 0x1428461fc: shr rdx, 0x20
    rdx = t162;

    // 0x142846200: shr rdx, cl
    rdx = t163;

    // 0x14284620d: mov r9, r13
    r9 = v5824;

    // 0x142846210: xor r9, r8
    r9 = t164;

    // 0x142846213: imul r9, r8
    r9 = t165;

    // 0x142846217: mov rcx, r9
    rcx = v5875;

    // 0x14284621a: shr rcx, 0x3c
    rcx = t166;

    // 0x14284621e: mov r10, r9
    r10 = v5875;

    // 0x142846221: shr r10, 0x20
    r10 = t167;

    // 0x142846225: shr r10, cl
    r10 = t168;

    // 0x142846228: xor rdx, rdi
    rdx = t169;

    // 0x14284622b: imul rdx, rsi
    rdx = t170;

    // 0x14284622f: xor r10, r9
    r10 = t171;

    // 0x142846232: imul r10, r8
    r10 = t172;

    // 0x142846236: xor r10, rdx
    r10 = t173;

    // 0x142846243: xor rsi, r10
    rsi = t174;

    // 0x142846250: mov r8, r13
    r8 = v5824;

    // 0x142846253: xor r8, rdi
    r8 = t175;

    // 0x142846256: imul r8, rdi
    r8 = t176;

    // 0x14284625a: mov rcx, r8
    rcx = v5953;

    // 0x14284625d: shr rcx, 0x3c
    rcx = t177;

    // 0x142846261: mov r9, r8
    r9 = v5953;

    // 0x142846264: shr r9, 0x20
    r9 = t178;

    // 0x142846268: shr r9, cl
    r9 = t179;

    // 0x14284626b: xor r9, r8
    r9 = t180;

    // 0x14284626e: imul r9, rdi
    r9 = t181;

    // 0x142846272: xor r9, rdx
    r9 = t182;

    // 0x14284627f: xor rdi, r9
    rdi = t183;

    // 0x14284628c: mov r9, r13
    r9 = v5824;

    // 0x14284628f: xor r9, r8
    r9 = t184;

    // 0x142846292: imul r9, r8
    r9 = t185;

    // 0x142846296: mov rcx, r9
    rcx = v6020;

    // 0x142846299: shr rcx, 0x3c
    rcx = t186;

    // 0x14284629d: mov r10, r9
    r10 = v6020;

    // 0x1428462a0: shr r10, 0x20
    r10 = t187;

    // 0x1428462a4: shr r10, cl
    r10 = t188;

    // 0x1428462a7: or rdi, rsi
    rdi = t189;

    // 0x1428462aa: xor r10, r9
    r10 = t190;

    // 0x1428462ad: imul r10, r8
    r10 = t191;

    // 0x1428462b1: xor r10, rdx
    r10 = t192;

    // 0x1428462be: xor rcx, r10
    rcx = t193;

    // 0x1428462c1: mov r11, r14
    r11 = v5547;

    // 0x1428462c7: mov r9, qword ptr [rbp - 0x20]
    r9 = v2822;

    // 0x1428462d8: sub r8, rax
    r8 = t194;

    // 0x1428462e3: or rcx, rdi
    rcx = t195;

    // 0x1428462eb: sete cl
    rcx = t196;

    // 0x1428462f1: mov r14, rcx
    r14 = v6123;

    // 0x1428462fe: mov rdi, r13
    rdi = v5824;

    // 0x142846301: xor rdi, rsi
    rdi = t197;

    // 0x142846304: imul rdi, rsi
    rdi = t198;

    // 0x142846308: mov rcx, rdi
    rcx = v6143;

    // 0x14284630b: shr rcx, 0x3c
    rcx = t199;

    // 0x14284630f: mov r13, rdi
    r13 = v6143;

    // 0x142846312: shr r13, 0x20
    r13 = t200;

    // 0x142846316: shr r13, cl
    r13 = t201;

    // 0x142846319: xor r13, rdi
    r13 = t202;

    // 0x14284631c: imul r13, rsi
    r13 = t203;

    // 0x142846320: xor r13, rdx
    r13 = t204;

    // 0x142846323: mov rdx, r13
    rdx = v6183;

    // 0x142846326: sub rdx, rax
    rdx = t205;

    // 0x142846329: sub rdx, r8
    rdx = v6192;

    // 0x142846336: mov r9, qword ptr [rbp - 0x100]
    r9 = v3042;

    // 0x14284633d: xor r9, rsi
    r9 = t206;

    // 0x142846340: imul r9, rsi
    r9 = t207;

    // 0x142846344: mov rcx, r9
    rcx = v6219;

    // 0x142846347: shr rcx, 0x3c
    rcx = t208;

    // 0x14284634b: mov rdi, r9
    rdi = v6219;

    // 0x14284634e: mov r10, r9
    r10 = v6219;

    // 0x142846351: shr rdi, 0x20
    rdi = t209;

    // 0x142846355: shr rdi, cl
    rdi = t210;

    // 0x142846362: add r9, rdx
    r9 = t211;

    // 0x142846365: xor rdi, r10
    rdi = t212;

    // 0x142846368: imul rdi, rsi
    rdi = t213;

    // 0x14284636c: xor rdi, qword ptr [rbp - 0x68]
    rdi = t214;

    // 0x142846378: mov r10, r14
    r10 = v6130;

    // 0x14284637f: add rcx, rax
    rcx = v5814;

    // 0x142846382: mov rdx, rdi
    rdx = v6271;

    // 0x142846385: sub rdx, rax
    rdx = t215;

    // 0x142846388: sub rdx, r8
    rdx = v6307;

    // 0x14284638b: sub rdx, r9
    rdx = v6315;

    // 0x14284638e: mov al, byte ptr [rbp - 1]
    rax = t216;

    // 0x142846391: and al, byte ptr [rbp - 2]
    rax = t217;

    // 0x142846394: and al, byte ptr [rbp - 0x60]
    rax = t218;

    // 0x142846397: movzx eax, al
    rax = t219;

    // 0x14284639a: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2985;

    // 0x1428463a0: mov rdi, rax
    rdi = v6353;

    // 0x1428463b2: sub rsi, rcx
    rsi = t220;

    // 0x1428463bc: mov r8, rax
    r8 = v6381;

    // 0x1428463c3: sub rdx, rsi
    rdx = v6323;

    // 0x1428463d0: add rax, rdx
    rax = t221;

    // 0x1428463d3: add rcx, qword ptr [rbp - 0x70]
    rcx = t222;

    // 0x1428463d7: add rcx, rsi
    rcx = v6418;

    // 0x1428463e4: add rdx, rcx
    rdx = t223;

    // 0x1428463eb: add rdx, rax
    rdx = v6436;

    // 0x1428463fb: mov r14, qword ptr [rbp - 0xb0]
    r14 = v4167;

    // 0x142846402: mov rax, r14
    rax = v6484;

    // 0x142846405: and rax, 0xffffffffffffff00
    rax = t224;

    // 0x14284640e: or rax, rcx
    rax = t225;

    // 0x142846411: sub r14, rax
    r14 = t226;

    // 0x142846414: mov rcx, r14
    rcx = v6504;

    // 0x142846417: imul rcx, qword ptr [rbp - 0x18]
    rcx = t227;

    // 0x14284641c: add rax, rcx
    rax = t228;

    // 0x14284641f: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4264;

    // 0x142846426: sub rdx, rax
    rdx = t229;

    // 0x142846429: imul rdx, qword ptr [rbp - 0x10]
    rdx = v6528;

    // 0x14284642e: add rcx, rdx
    rcx = t230;

    // 0x142846431: sub r14, rcx
    r14 = t231;

    // 0x142846441: sub rcx, rax
    rcx = t232;

    // 0x142846444: add rax, rdx
    rax = t233;

    // 0x142846447: sub rcx, rdx
    rcx = t234;

    // 0x14284644a: mov rdx, r14
    rdx = v6548;

    // 0x14284644d: imul rdx, r15
    rdx = t235;

    // 0x142846451: sub rcx, rdx
    rcx = t236;

    // 0x14284645e: add rsi, rcx
    rsi = t237;

    // 0x142846461: add rax, rdx
    rax = t238;

    // 0x142846464: sub r14, rdx
    r14 = t239;

    // 0x142846472: add rax, rsi
    rax = v6613;

    // 0x142846475: sub r14, rsi
    r14 = v6621;

    // 0x142846478: mov r15, rdi
    r15 = v6360;

    // 0x14284647b: mov r11, rdi
    r11 = v6360;

    // 0x142846482: or r15, r8
    r15 = v6387;

    // 0x142846485: mov rcx, r15
    rcx = v6675;

    // 0x14284648f: or rcx, r10
    rcx = v6293;

    // 0x142846496: add r14, rax
    r14 = v6644;

    // 0x142846499: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3511;

    // 0x1428464a0: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4180;

    // 0x1428464ab: mov rax, qword ptr [rbp - 0xe0]
    rax = v3488;

    // 0x1428464b5: mov rdi, rax
    rdi = v6724;

    // 0x1428464b8: mov r8, rdx
    r8 = v6725;

    // 0x1428464bb: add r8, rsi
    r8 = v6718;

    // 0x1428464be: add r8, qword ptr [rbp - 0xe8]
    r8 = v3735;

    // 0x1428464c5: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3467;

    // 0x1428464cc: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4193;

    // 0x1428464d7: mov rax, qword ptr [rbp - 0xf0]
    rax = v3444;

    // 0x1428464e1: mov rcx, rax
    rcx = v6759;

    // 0x1428464e4: add rdx, rsi
    rdx = v6753;

    // 0x1428464e7: add rdx, qword ptr [rbp - 0xf8]
    rdx = v3752;

    // 0x1428464ee: mov rax, qword ptr [rbp - 0x50]
    rax = v5677;

    // 0x1428464f2: or rax, qword ptr [rbp - 0xa0]
    rax = t240;

    // 0x1428464f9: mov rsi, r10
    rsi = v6293;

    // 0x1428464fc: or rsi, r12
    rsi = v6106;

    // 0x14284650a: or rax, qword ptr [rbp - 0xa8]
    rax = t241;

    // 0x142846511: mov r12, qword ptr [rbp - 0x40]
    r12 = v2673;

    // 0x142846515: mov rax, qword ptr [rbp - 0x20]
    rax = v6448;

    // 0x142846536: setne al
    rax = t242;

    // 0x142846539: or al, r9b
    rax = t242;

    // 0x14284653c: and al, r10b
    rax = t243;

    // 0x14284653f: movzx eax, al
    rax = t244;

    // 0x142846542: or rax, rsi
    rax = v6906;

    // 0x14284654f: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3686;

    // 0x14284655a: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4333;

    // 0x142846564: imul rax, rdx
    rax = t245;

    // 0x14284656b: add rsi, rax
    rsi = t246;

    // 0x14284656e: sub rcx, rax
    rcx = t247;

    // 0x142846571: sub rdx, rax
    rdx = t248;

    // 0x142846579: add rsi, rcx
    rsi = v6945;

    // 0x14284657c: sub rdx, rcx
    rdx = v6961;

    // 0x142846583: add rdx, rsi
    rdx = v6973;

    // 0x1428465a0: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4234;

    // 0x1428465a7: sub rcx, rax
    rcx = t249;

    // 0x1428465b4: add rax, rcx
    rax = t250;

    // 0x1428465c5: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5312;

    // 0x1428465c9: imul r8, rdx
    r8 = t251;

    // 0x1428465d7: imul r9, rdx
    r9 = t252;

    // 0x1428465db: mov r14, qword ptr [rbp - 0x10]
    r14 = v5553;

    // 0x1428465df: or rdx, r14
    rdx = t253;

    // 0x1428465e2: mov r12, qword ptr [rbp - 0x88]
    r12 = v6106;

    // 0x1428465e9: or rdx, r12
    rdx = v7079;

    // 0x1428465ec: or rdx, r15
    rdx = v7088;

    // 0x1428465f9: add r11, rbx
    r11 = t254;

    // 0x1428465fc: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4208;

    // 0x142846603: add r8, rcx
    r8 = t255;

    // 0x142846606: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5058;

    // 0x14284660a: sub rcx, rsi
    rcx = t256;

    // 0x14284660d: add r11, rcx
    r11 = t257;

    // 0x142846610: mov rax, qword ptr [rbp - 0x48]
    rax = v5744;

    // 0x142846614: imul r11, rax
    r11 = t258;

    // 0x142846618: lea rdi, [rsi + r11]
    rdi = t259;

    // 0x14284661c: sub r13, rdi
    r13 = t260;

    // 0x142846629: add rcx, r13
    rcx = t261;

    // 0x142846636: add r10, r9
    r10 = t262;

    // 0x142846639: imul r10, r14
    r10 = v7168;

    // 0x14284663d: sub r9, r10
    r9 = t263;

    // 0x14284664a: add r14, r9
    r14 = t264;

    // 0x14284664d: imul r14, rax
    r14 = t265;

    // 0x142846651: sub r9, r14
    r9 = t266;

    // 0x14284665e: add r15, r9
    r15 = t267;

    // 0x142846665: mov rbx, qword ptr [rbp - 0x98]
    rbx = v6293;

    // 0x142846670: sub r9, r15
    r9 = v7202;

    // 0x14284667d: add r13, r9
    r13 = t268;

    // 0x142846684: or rbx, rax
    rbx = v7140;

    // 0x142846687: or rbx, rdx
    rbx = t269;

    // 0x14284668a: imul rbx, qword ptr [rbp - 0x38]
    rbx = t270;

    // 0x14284669d: add rdx, rbx
    rdx = t271;

    // 0x1428466a0: mov r12, qword ptr [rbp - 0x40]
    r12 = v2673;

    // 0x1428466ac: mov rbx, qword ptr [rbp - 0x140]
    rbx = v3423;

    // 0x1428466b3: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4247;

    // 0x1428466be: mov rax, qword ptr [rbp - 0x130]
    rax = v3400;

    // 0x1428466c8: add rdx, rbx
    rdx = v7305;

    // 0x1428466cb: add rdx, qword ptr [rbp - 0x138]
    rdx = v3769;

    // 0x1428466e2: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4154;

    // 0x1428466e6: lea rax, [rdi + rbx]
    rax = t272;

    // 0x1428466ea: add rax, rcx
    rax = v7356;

    // 0x1428466f7: sub rdx, rax
    rdx = t273;

    // 0x1428466fa: mov rax, qword ptr [rbp - 0x68]
    rax = v6271;

    // 0x1428466fe: sub rax, rdi
    rax = t274;

    // 0x142846701: mov r12, qword ptr [rbp - 0x30]
    r12 = v6381;

    // 0x142846709: sub rax, rcx
    rax = v7378;

    // 0x14284670c: sub rax, rdx
    rax = v7392;

    // 0x14284670f: mov rdi, rax
    rdi = v7400;

    // 0x14284671c: add rax, rdi
    rax = t275;

    // 0x14284671f: add rsi, rbx
    rsi = t276;

    // 0x142846722: add rsi, r11
    rsi = t277;

    // 0x142846725: add rsi, rcx
    rsi = v7428;

    // 0x142846728: add rsi, rdx
    rsi = v7436;

    // 0x142846735: add rcx, rsi
    rcx = t278;

    // 0x142846738: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6360;

    // 0x142846740: add rcx, rax
    rcx = v7454;

    // 0x142846743: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2673;

    // 0x142846784: sub r9, r13
    r9 = v7230;

    // 0x142846791: add rax, r9
    rax = t279;

    // 0x142846798: sub r9, rax
    r9 = v7536;

    // 0x1428467a5: add rcx, r9
    rcx = t280;

    // 0x1428467ac: add r8, r10
    r8 = t281;

    // 0x1428467af: add r8, r14
    r8 = t282;

    // 0x1428467b2: add r8, r15
    r8 = v7588;

    // 0x1428467b5: add r8, r13
    r8 = v7596;

    // 0x1428467b8: add r8, rax
    r8 = v7604;

    // 0x1428467bb: add r8, rcx
    r8 = v7612;

    // 0x1428467c8: add rax, r8
    rax = t283;

    // 0x1428467cb: add rax, qword ptr [rbp - 0x20]
    rax = t284;

    // 0x1428467cf: mov r12, rsi
    r12 = v7476;

    // 0x1428467d9: pop rbp
    rbp = v2057;

    // 0x14048b3e9: mov rsp, r12
    rsp = v7646;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6706;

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
    rax = v6993;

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
    rdx = v7280;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048b3f9: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t285;
    *(uint8_t*)0x7fff001fee4e = t286;
    *(uint8_t*)0x7fff001fee4d = t287;
    *(uint8_t*)0x7fff001fee4c = t288;
    *(uint8_t*)0x7fff001fee4b = t289;
    *(uint8_t*)0x7fff001fee4a = t290;
    *(uint8_t*)0x7fff001fee49 = t291;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t292;
    *(uint8_t*)0x7fff001fee76 = t293;
    *(uint8_t*)0x7fff001fee75 = t294;
    *(uint8_t*)0x7fff001fee74 = t295;
    *(uint8_t*)0x7fff001fee73 = t296;
    *(uint8_t*)0x7fff001fee72 = t297;
    *(uint8_t*)0x7fff001fee71 = t298;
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
    *(uint8_t*)0x7fff001fee97 = t299;
    *(uint8_t*)0x7fff001fee96 = t300;
    *(uint8_t*)0x7fff001fee95 = t301;
    *(uint8_t*)0x7fff001fee94 = t302;
    *(uint8_t*)0x7fff001fee93 = t303;
    *(uint8_t*)0x7fff001fee92 = t304;
    *(uint8_t*)0x7fff001fee91 = t305;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = t306;
    *(uint8_t*)0x7fff001feece = t307;
    *(uint8_t*)0x7fff001feecd = t308;
    *(uint8_t*)0x7fff001feecc = t309;
    *(uint8_t*)0x7fff001feecb = t310;
    *(uint8_t*)0x7fff001feeca = t311;
    *(uint8_t*)0x7fff001feec9 = t312;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t313;
    *(uint8_t*)0x7fff001fee26 = t314;
    *(uint8_t*)0x7fff001fee25 = t315;
    *(uint8_t*)0x7fff001fee24 = t316;
    *(uint8_t*)0x7fff001fee23 = t317;
    *(uint8_t*)0x7fff001fee22 = t318;
    *(uint8_t*)0x7fff001fee21 = t319;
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
    *(uint8_t*)0x7fff001fef2f = t320;
    *(uint8_t*)0x7fff001fef2e = t321;
    *(uint8_t*)0x7fff001fef2d = t322;
    *(uint8_t*)0x7fff001fef2c = t323;
    *(uint8_t*)0x7fff001fef2b = t324;
    *(uint8_t*)0x7fff001fef2a = t325;
    *(uint8_t*)0x7fff001fef29 = t326;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t327;
    *(uint8_t*)0x7fff001fef3e = t328;
    *(uint8_t*)0x7fff001fef3d = t329;
    *(uint8_t*)0x7fff001fef3c = t330;
    *(uint8_t*)0x7fff001fef3b = t331;
    *(uint8_t*)0x7fff001fef3a = t332;
    *(uint8_t*)0x7fff001fef39 = t333;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t334;
    *(uint8_t*)0x7fff001fef46 = t335;
    *(uint8_t*)0x7fff001fef45 = t336;
    *(uint8_t*)0x7fff001fef44 = t337;
    *(uint8_t*)0x7fff001fef43 = t338;
    *(uint8_t*)0x7fff001fef42 = t339;
    *(uint8_t*)0x7fff001fef41 = t340;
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
    *(uint8_t*)0x7fff001fef67 = t341;
    *(uint8_t*)0x7fff001fef66 = t342;
    *(uint8_t*)0x7fff001fef65 = t343;
    *(uint8_t*)0x7fff001fef64 = t344;
    *(uint8_t*)0x7fff001fef63 = t345;
    *(uint8_t*)0x7fff001fef62 = t346;
    *(uint8_t*)0x7fff001fef61 = t347;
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
    *(uint8_t*)0x7fff001fef97 = t348;
    *(uint8_t*)0x7fff001fef96 = t349;
    *(uint8_t*)0x7fff001fef95 = t350;
    *(uint8_t*)0x7fff001fef94 = t351;
    *(uint8_t*)0x7fff001fef93 = t352;
    *(uint8_t*)0x7fff001fef92 = t353;
    *(uint8_t*)0x7fff001fef91 = t354;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t355;
    *(uint8_t*)0x7fff001fef9e = t356;
    *(uint8_t*)0x7fff001fef9d = t357;
    *(uint8_t*)0x7fff001fef9c = t358;
    *(uint8_t*)0x7fff001fef9b = t359;
    *(uint8_t*)0x7fff001fef9a = t360;
    *(uint8_t*)0x7fff001fef99 = t361;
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
    *(uint8_t*)0x7fff001fefb7 = t362;
    *(uint8_t*)0x7fff001fefb6 = t363;
    *(uint8_t*)0x7fff001fefb5 = t364;
    *(uint8_t*)0x7fff001fefb4 = t365;
    *(uint8_t*)0x7fff001fefb3 = t366;
    *(uint8_t*)0x7fff001fefb2 = t367;
    *(uint8_t*)0x7fff001fefb1 = t368;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1403da2a3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1419006ec: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1419006fd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1428457b1: push rbp
    *(uint8_t*)0x7fff001fee37 = t341;
    *(uint8_t*)0x7fff001fee36 = t342;
    *(uint8_t*)0x7fff001fee35 = t343;
    *(uint8_t*)0x7fff001fee34 = t344;
    *(uint8_t*)0x7fff001fee33 = t345;
    *(uint8_t*)0x7fff001fee32 = t346;
    *(uint8_t*)0x7fff001fee31 = t347;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428457e2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xeab8f1145e203016;

    // 0x1428457e9: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2822;

    // 0x1428457f5: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t369;
    *(uint8_t*)0x7fff001fee26 = t370;
    *(uint8_t*)0x7fff001fee25 = t371;
    *(uint8_t*)0x7fff001fee24 = t372;
    *(uint8_t*)0x7fff001fee23 = t373;
    *(uint8_t*)0x7fff001fee22 = t374;
    *(uint8_t*)0x7fff001fee21 = t375;
    *(uint64_t*)0x7fff001fee20 = v2835;

    // 0x142845805: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3c0e8076928103ea;

    // 0x14284580f: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2865;

    // 0x14284581d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3c0e8076928103e9;

    // 0x142845823: mov byte ptr [rbp - 4], cl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x14284584a: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t376;
    *(uint8_t*)0x7fff001fee1e = t377;
    *(uint8_t*)0x7fff001fee1d = t378;
    *(uint8_t*)0x7fff001fee1c = t379;
    *(uint8_t*)0x7fff001fee1b = t380;
    *(uint8_t*)0x7fff001fee1a = t381;
    *(uint8_t*)0x7fff001fee19 = t382;
    *(uint64_t*)0x7fff001fee18 = v2937;

    // 0x142845858: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe374f4c51f8994ff;

    // 0x14284586b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe374f4c51f899500;

    // 0x1428458d5: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x20;

    // 0x1428458e8: cmp rdx, rcx
    *(bytes<0>*)<sym> = t383;

    // 0x1428458ef: mov byte ptr [rbp - 2], r8b
    *(uint8_t*)0x7fff001fee2e = t384;
    *(uint8_t*)0x7fff001fee2e = t384;

    // 0x142845903: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t385;
    *(uint8_t*)0x7fff001fed36 = t386;
    *(uint8_t*)0x7fff001fed35 = t387;
    *(uint8_t*)0x7fff001fed34 = t388;
    *(uint8_t*)0x7fff001fed33 = t389;
    *(uint8_t*)0x7fff001fed32 = t390;
    *(uint8_t*)0x7fff001fed31 = t391;
    *(uint64_t*)0x7fff001fed30 = v3042;

    // 0x142845929: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t392;
    *(uint8_t*)0x7fff001fedce = t393;
    *(uint8_t*)0x7fff001fedcd = t394;
    *(uint8_t*)0x7fff001fedcc = t395;
    *(uint8_t*)0x7fff001fedcb = t396;
    *(uint8_t*)0x7fff001fedca = t397;
    *(uint8_t*)0x7fff001fedc9 = t398;
    *(uint64_t*)0x7fff001fedc8 = v3113;

    // 0x14284593a: cmp rdi, rcx
    *(bytes<0>*)<sym> = t399;

    // 0x142845941: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = t400;
    *(uint8_t*)0x7fff001fee2f = t400;

    // 0x14284597e: cmp rdi, rcx
    *(bytes<0>*)<sym> = t401;

    // 0x142845995: movzx edx, cl
    *(bytes<0>*)<sym> = t402;
    *(bytes<0>*)<sym> = t403;

    // 0x142845998: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v2985;

    // 0x142845a06: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3400;

    // 0x142845a1a: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3423;

    // 0x142845a31: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3444;

    // 0x142845a45: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3467;

    // 0x142845a5c: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3488;

    // 0x142845a70: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3511;

    // 0x142845ab5: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x142845b0b: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3686;

    // 0x142845b3b: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3735;

    // 0x142845b4b: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3752;

    // 0x142845b5e: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3769;

    // 0x142845ba4: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x142845bdb: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142845be4: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142845c26: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142845c2f: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142845c48: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142845c57: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142845c69: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x8f;
    *(uint8_t*)0x7fff001fedc6 = 0xb2;
    *(uint8_t*)0x7fff001fedc5 = 0x2e;
    *(uint8_t*)0x7fff001fedc4 = 0x6a;
    *(uint8_t*)0x7fff001fedc3 = 0x39;
    *(uint8_t*)0x7fff001fedc2 = 0xb5;
    *(uint8_t*)0x7fff001fedc1 = 0xe1;
    *(uint64_t*)0x7fff001fedc0 = v4154;

    // 0x142845c71: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t404;
    *(uint8_t*)0x7fff001fed86 = t405;
    *(uint8_t*)0x7fff001fed85 = t406;
    *(uint8_t*)0x7fff001fed84 = t407;
    *(uint8_t*)0x7fff001fed83 = t408;
    *(uint8_t*)0x7fff001fed82 = t409;
    *(uint8_t*)0x7fff001fed81 = t410;
    *(uint64_t*)0x7fff001fed80 = v4167;

    // 0x142845c7c: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4180;

    // 0x142845c87: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4193;

    // 0x142845c9c: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v4208;

    // 0x142845caa: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t411;
    *(uint8_t*)0x7fff001fedee = t412;
    *(uint8_t*)0x7fff001feded = t413;
    *(uint8_t*)0x7fff001fedec = t414;
    *(uint8_t*)0x7fff001fedeb = t415;
    *(uint8_t*)0x7fff001fedea = t416;
    *(uint8_t*)0x7fff001fede9 = t417;
    *(uint64_t*)0x7fff001fede8 = v4221;

    // 0x142845cb5: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t418;
    *(uint8_t*)0x7fff001fed5e = t419;
    *(uint8_t*)0x7fff001fed5d = t420;
    *(uint8_t*)0x7fff001fed5c = t421;
    *(uint8_t*)0x7fff001fed5b = t422;
    *(uint8_t*)0x7fff001fed5a = t423;
    *(uint8_t*)0x7fff001fed59 = t424;
    *(uint64_t*)0x7fff001fed58 = v4234;

    // 0x142845cc3: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4247;

    // 0x142845cdc: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4264;

    // 0x142845d0e: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xe1;
    *(uint8_t*)0x7fff001fed66 = 0x9d;
    *(uint8_t*)0x7fff001fed65 = 0x4d;
    *(uint8_t*)0x7fff001fed64 = 0x24;
    *(uint8_t*)0x7fff001fed63 = 0x66;
    *(uint8_t*)0x7fff001fed62 = 0x3f;
    *(uint8_t*)0x7fff001fed61 = 0xcc;
    *(uint64_t*)0x7fff001fed60 = v4333;

    // 0x142845d77: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x7fff001ff00f = 0xe1;
    *(uint8_t*)0x7fff001ff00e = 0x9d;
    *(uint8_t*)0x7fff001ff00d = 0x4d;
    *(uint8_t*)0x7fff001ff00c = 0x24;
    *(uint8_t*)0x7fff001ff00b = 0x66;
    *(uint8_t*)0x7fff001ff00a = 0x3f;
    *(uint8_t*)0x7fff001ff009 = 0xcc;
    *(uint64_t*)0x7fff001ff008 = v4436;

    // 0x142845de3: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t425;
    *(uint8_t*)0x7fff001fee26 = t426;
    *(uint8_t*)0x7fff001fee25 = t427;
    *(uint8_t*)0x7fff001fee24 = t428;
    *(uint8_t*)0x7fff001fee23 = t429;
    *(uint8_t*)0x7fff001fee22 = t430;
    *(uint8_t*)0x7fff001fee21 = t431;
    *(uint64_t*)0x7fff001fee20 = v4546;

    // 0x142845e24: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t432;
    *(uint8_t*)0x7fff001fee1e = t433;
    *(uint8_t*)0x7fff001fee1d = t434;
    *(uint8_t*)0x7fff001fee1c = t435;
    *(uint8_t*)0x7fff001fee1b = t436;
    *(uint8_t*)0x7fff001fee1a = t437;
    *(uint8_t*)0x7fff001fee19 = t438;
    *(uint64_t*)0x7fff001fee18 = v4613;

    // 0x142845e45: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t439;
    *(uint8_t*)0x7fff001fedde = t440;
    *(uint8_t*)0x7fff001feddd = t441;
    *(uint8_t*)0x7fff001feddc = t442;
    *(uint8_t*)0x7fff001feddb = t443;
    *(uint8_t*)0x7fff001fedda = t444;
    *(uint8_t*)0x7fff001fedd9 = t445;
    *(uint64_t*)0x7fff001fedd8 = v4651;

    // 0x142845f1a: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = t446;
    *(uint8_t*)0x7fff001feda6 = t447;
    *(uint8_t*)0x7fff001feda5 = t448;
    *(uint8_t*)0x7fff001feda4 = t449;
    *(uint8_t*)0x7fff001feda3 = t450;
    *(uint8_t*)0x7fff001feda2 = t451;
    *(uint8_t*)0x7fff001feda1 = t452;
    *(uint64_t*)0x7fff001feda0 = v4206;

    // 0x142845f7b: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v4993;

    // 0x142845f97: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v5024;

    // 0x142845fb0: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t453;
    *(uint8_t*)0x7fff001fedde = t454;
    *(uint8_t*)0x7fff001feddd = t455;
    *(uint8_t*)0x7fff001feddc = t456;
    *(uint8_t*)0x7fff001feddb = t457;
    *(uint8_t*)0x7fff001fedda = t458;
    *(uint8_t*)0x7fff001fedd9 = t459;
    *(uint64_t*)0x7fff001fedd8 = v5058;

    // 0x142845fff: cmp r14, rax
    *(bytes<0>*)<sym> = t460;

    // 0x142846028: movups xmmword ptr [r15 + r14], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x142846038: and eax, edx
    *(bytes<0>*)<sym> = t461;

    // 0x14284603d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t462;
    *(uint8_t*)0x7fff001fee1e = t463;
    *(uint8_t*)0x7fff001fee1d = t464;
    *(uint8_t*)0x7fff001fee1c = t465;
    *(uint8_t*)0x7fff001fee1b = t466;
    *(uint8_t*)0x7fff001fee1a = t467;
    *(uint8_t*)0x7fff001fee19 = t468;
    *(uint64_t*)0x7fff001fee18 = v5312;

    // 0x1428460d5: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t469;
    *(uint8_t*)0x7fff001fed96 = t470;
    *(uint8_t*)0x7fff001fed95 = t471;
    *(uint8_t*)0x7fff001fed94 = t472;
    *(uint8_t*)0x7fff001fed93 = t473;
    *(uint8_t*)0x7fff001fed92 = t474;
    *(uint8_t*)0x7fff001fed91 = t475;
    *(uint64_t*)0x7fff001fed90 = v5485;

    // 0x1428460f3: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t476;
    *(uint8_t*)0x7fff001fed8e = t477;
    *(uint8_t*)0x7fff001fed8d = t478;
    *(uint8_t*)0x7fff001fed8c = t479;
    *(uint8_t*)0x7fff001fed8b = t480;
    *(uint8_t*)0x7fff001fed8a = t481;
    *(uint8_t*)0x7fff001fed89 = t482;
    *(uint64_t*)0x7fff001fed88 = v5525;

    // 0x14284610c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5553;

    // 0x142846153: mov word ptr [rcx + r8], bx
    *(uint8_t*)0x7fff001fedb1 = 0x82;
    *(uint16_t*)0x7fff001fedb0 = 0x82c8;

    // 0x142846174: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t483;
    *(uint8_t*)0x7fff001fede6 = t484;
    *(uint8_t*)0x7fff001fede5 = t485;
    *(uint8_t*)0x7fff001fede4 = t486;
    *(uint8_t*)0x7fff001fede3 = t487;
    *(uint8_t*)0x7fff001fede2 = t488;
    *(uint8_t*)0x7fff001fede1 = t489;
    *(uint64_t*)0x7fff001fede0 = v5677;

    // 0x1428461a3: movzx ecx, r11b
    *(bytes<0>*)<sym> = t490;
    *(bytes<0>*)<sym> = t491;

    // 0x1428461a7: and edi, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x1428461d0: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t493;
    *(uint8_t*)0x7fff001fedee = t494;
    *(uint8_t*)0x7fff001feded = t495;
    *(uint8_t*)0x7fff001fedec = t496;
    *(uint8_t*)0x7fff001fedeb = t497;
    *(uint8_t*)0x7fff001fedea = t498;
    *(uint8_t*)0x7fff001fede9 = t499;
    *(uint64_t*)0x7fff001fede8 = v5744;

    // 0x142846370: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t500;
    *(uint8_t*)0x7fff001fedce = t501;
    *(uint8_t*)0x7fff001fedcd = t502;
    *(uint8_t*)0x7fff001fedcc = t503;
    *(uint8_t*)0x7fff001fedcb = t504;
    *(uint8_t*)0x7fff001fedca = t505;
    *(uint8_t*)0x7fff001fedc9 = t506;
    *(uint64_t*)0x7fff001fedc8 = v6271;

    // 0x142846397: movzx eax, al
    *(bytes<0>*)<sym> = t507;
    *(bytes<0>*)<sym> = t508;

    // 0x1428463bf: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6381;

    // 0x1428463ee: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t509;
    *(uint8_t*)0x7fff001fee16 = t510;
    *(uint8_t*)0x7fff001fee15 = t511;
    *(uint8_t*)0x7fff001fee14 = t512;
    *(uint8_t*)0x7fff001fee13 = t513;
    *(uint8_t*)0x7fff001fee12 = t514;
    *(uint8_t*)0x7fff001fee11 = t515;
    *(uint64_t*)0x7fff001fee10 = v6448;

    // 0x142846467: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6106;

    // 0x14284647e: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6360;

    // 0x142846488: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6293;

    // 0x142846519: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t516;
    *(uint8_t*)0x7fff001fee46 = t517;
    *(uint8_t*)0x7fff001fee45 = t518;
    *(uint8_t*)0x7fff001fee44 = t519;
    *(uint8_t*)0x7fff001fee43 = t520;
    *(uint8_t*)0x7fff001fee42 = t521;
    *(uint8_t*)0x7fff001fee41 = t522;
    *(uint64_t*)0x7fff001fee40 = v6820;

    // 0x14284651d: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t523;
    *(uint8_t*)0x7fff001fee4e = t524;
    *(uint8_t*)0x7fff001fee4d = t525;
    *(uint8_t*)0x7fff001fee4c = t526;
    *(uint8_t*)0x7fff001fee4b = t527;
    *(uint8_t*)0x7fff001fee4a = t528;
    *(uint8_t*)0x7fff001fee49 = t529;
    *(uint64_t*)0x7fff001fee48 = v6706;

    // 0x142846522: mov qword ptr [r12 + 0x18], r8
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v6741;

    // 0x142846527: mov qword ptr [r12 + 0x10], rdi
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6729;

    // 0x14284652c: mov qword ptr [r12 + 0x58], rcx
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v6764;

    // 0x142846531: mov qword ptr [r12 + 0x60], rdx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v6774;

    // 0x14284653f: movzx eax, al
    *(bytes<0>*)<sym> = t530;
    *(bytes<0>*)<sym> = t531;

    // 0x142846586: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t532;
    *(uint8_t*)0x7fff001fef36 = t533;
    *(uint8_t*)0x7fff001fef35 = t534;
    *(uint8_t*)0x7fff001fef34 = t535;
    *(uint8_t*)0x7fff001fef33 = t536;
    *(uint8_t*)0x7fff001fef32 = t537;
    *(uint8_t*)0x7fff001fef31 = t538;
    *(uint64_t*)0x7fff001fef30 = v6993;

    // 0x14284659c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xc8;
    *(uint8_t*)0x7fff001fee0e = 0x3c;
    *(uint8_t*)0x7fff001fee0d = 0xd5;
    *(uint8_t*)0x7fff001fee0c = 0xdf;
    *(uint8_t*)0x7fff001fee0b = 0x74;
    *(uint8_t*)0x7fff001fee0a = 0xb6;
    *(uint8_t*)0x7fff001fee09 = 0x8f;
    *(uint64_t*)0x7fff001fee08 = v7014;

    // 0x1428465b7: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t539;
    *(uint8_t*)0x7fff001fedfe = t540;
    *(uint8_t*)0x7fff001fedfd = t541;
    *(uint8_t*)0x7fff001fedfc = t542;
    *(uint8_t*)0x7fff001fedfb = t543;
    *(uint8_t*)0x7fff001fedfa = t544;
    *(uint8_t*)0x7fff001fedf9 = t545;
    *(uint64_t*)0x7fff001fedf8 = v7044;

    // 0x1428466a4: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t546;
    *(uint8_t*)0x7fff001fefb6 = t547;
    *(uint8_t*)0x7fff001fefb5 = t548;
    *(uint8_t*)0x7fff001fefb4 = t549;
    *(uint8_t*)0x7fff001fefb3 = t550;
    *(uint8_t*)0x7fff001fefb2 = t551;
    *(uint8_t*)0x7fff001fefb1 = t552;
    *(uint64_t*)0x7fff001fefb0 = v7280;

    // 0x1428466d2: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7324;

    // 0x1428466da: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v7311;

    // 0x142846747: mov qword ptr [rsi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t553;
    *(uint8_t*)0x7fff001fefde = t554;
    *(uint8_t*)0x7fff001fefdd = t555;
    *(uint8_t*)0x7fff001fefdc = t556;
    *(uint8_t*)0x7fff001fefdb = t557;
    *(uint8_t*)0x7fff001fefda = t558;
    *(uint8_t*)0x7fff001fefd9 = t559;
    *(uint64_t*)0x7fff001fefd8 = v7468;

    // 0x142846758: mov qword ptr [rsi + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xd1;
    *(uint8_t*)0x7fff001fefe6 = 0xb5;
    *(uint8_t*)0x7fff001fefe5 = 0x4f;
    *(uint8_t*)0x7fff001fefe4 = 0x96;
    *(uint8_t*)0x7fff001fefe3 = 0x3;
    *(uint8_t*)0x7fff001fefe2 = 0x68;
    *(uint8_t*)0x7fff001fefe1 = 0xed;
    *(uint64_t*)0x7fff001fefe0 = v7489;

    // 0x142846769: mov qword ptr [rsi + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x4c;
    *(uint8_t*)0x7fff001fefee = 0x44;
    *(uint8_t*)0x7fff001fefed = 0xd9;
    *(uint8_t*)0x7fff001fefec = 0xfd;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x23;
    *(uint8_t*)0x7fff001fefe9 = 0x8d;
    *(uint64_t*)0x7fff001fefe8 = v7502;

    // 0x14284677d: mov qword ptr [rsi + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0x35;
    *(uint8_t*)0x7fff001feff6 = 0xaf;
    *(uint8_t*)0x7fff001feff5 = 0xd1;
    *(uint8_t*)0x7fff001feff4 = 0x6d;
    *(uint8_t*)0x7fff001feff3 = 0xf0;
    *(uint8_t*)0x7fff001feff2 = 0x4d;
    *(uint8_t*)0x7fff001feff1 = 0xd8;
    *(uint64_t*)0x7fff001feff0 = v7517;

    // 0x14048b3ec: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xb3;
    *(uint64_t*)0x7fff001fee38 = 0x14048b3f1;

    // 0x14048b3f9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xb3;
    *(uint64_t*)0x7fff001feff8 = 0x14048b3fd;

    // 0xe19d4d24663fccee: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t560;
    *(uint8_t*)0xe19d4d24663fccee = t560;

    // 0xe19d4d24663fccf0: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t561;
    *(uint8_t*)0xe19d4d24663fccee = t561;

    // 0xe19d4d24663fccf2: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t562;
    *(uint8_t*)0xe19d4d24663fccee = t562;

    // 0xe19d4d24663fccf4: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t563;
    *(uint8_t*)0xe19d4d24663fccee = t563;

    // 0xe19d4d24663fccf6: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t564;
    *(uint8_t*)0xe19d4d24663fccee = t564;

    // 0xe19d4d24663fccf8: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t565;
    *(uint8_t*)0xe19d4d24663fccee = t565;

    // 0xe19d4d24663fccfa: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t566;
    *(uint8_t*)0xe19d4d24663fccee = t566;

    // 0xe19d4d24663fccfc: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t567;
    *(uint8_t*)0xe19d4d24663fccee = t567;

    // 0xe19d4d24663fccfe: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t568;
    *(uint8_t*)0xe19d4d24663fccee = t568;

    // 0xe19d4d24663fcd00: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t569;
    *(uint8_t*)0xe19d4d24663fccee = t569;

    // 0xe19d4d24663fcd02: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t570;
    *(uint8_t*)0xe19d4d24663fccee = t570;

    // 0xe19d4d24663fcd04: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t571;
    *(uint8_t*)0xe19d4d24663fccee = t571;

    // 0xe19d4d24663fcd06: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t572;
    *(uint8_t*)0xe19d4d24663fccee = t572;

    // 0xe19d4d24663fcd08: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t573;
    *(uint8_t*)0xe19d4d24663fccee = t573;

    // 0xe19d4d24663fcd0a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t574;
    *(uint8_t*)0xe19d4d24663fccee = t574;

    // 0xe19d4d24663fcd0c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t575;
    *(uint8_t*)0xe19d4d24663fccee = t575;

    // 0xe19d4d24663fcd0e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t576;
    *(uint8_t*)0xe19d4d24663fccee = t576;

    // 0xe19d4d24663fcd10: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t577;
    *(uint8_t*)0xe19d4d24663fccee = t577;

    // 0xe19d4d24663fcd12: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t578;
    *(uint8_t*)0xe19d4d24663fccee = t578;

    // 0xe19d4d24663fcd14: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t579;
    *(uint8_t*)0xe19d4d24663fccee = t579;

    // 0xe19d4d24663fcd16: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t580;
    *(uint8_t*)0xe19d4d24663fccee = t580;

    // 0xe19d4d24663fcd18: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t581;
    *(uint8_t*)0xe19d4d24663fccee = t581;

    // 0xe19d4d24663fcd1a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t582;
    *(uint8_t*)0xe19d4d24663fccee = t582;

    // 0xe19d4d24663fcd1c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t583;
    *(uint8_t*)0xe19d4d24663fccee = t583;

    // 0xe19d4d24663fcd1e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t584;
    *(uint8_t*)0xe19d4d24663fccee = t584;

    // 0xe19d4d24663fcd20: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t585;
    *(uint8_t*)0xe19d4d24663fccee = t585;

    // 0xe19d4d24663fcd22: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t586;
    *(uint8_t*)0xe19d4d24663fccee = t586;

    // 0xe19d4d24663fcd24: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t587;
    *(uint8_t*)0xe19d4d24663fccee = t587;

    // 0xe19d4d24663fcd26: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t588;
    *(uint8_t*)0xe19d4d24663fccee = t588;

    // 0xe19d4d24663fcd28: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t589;
    *(uint8_t*)0xe19d4d24663fccee = t589;

    // 0xe19d4d24663fcd2a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t590;
    *(uint8_t*)0xe19d4d24663fccee = t590;

    // 0xe19d4d24663fcd2c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t591;
    *(uint8_t*)0xe19d4d24663fccee = t591;

    // 0xe19d4d24663fcd2e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t592;
    *(uint8_t*)0xe19d4d24663fccee = t592;

    // 0xe19d4d24663fcd30: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t593;
    *(uint8_t*)0xe19d4d24663fccee = t593;

    // 0xe19d4d24663fcd32: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t594;
    *(uint8_t*)0xe19d4d24663fccee = t594;

    // 0xe19d4d24663fcd34: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t595;
    *(uint8_t*)0xe19d4d24663fccee = t595;

    // 0xe19d4d24663fcd36: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t596;
    *(uint8_t*)0xe19d4d24663fccee = t596;

    // 0xe19d4d24663fcd38: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t597;
    *(uint8_t*)0xe19d4d24663fccee = t597;

    // 0xe19d4d24663fcd3a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t598;
    *(uint8_t*)0xe19d4d24663fccee = t598;

    // 0xe19d4d24663fcd3c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t599;
    *(uint8_t*)0xe19d4d24663fccee = t599;

    // 0xe19d4d24663fcd3e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t600;
    *(uint8_t*)0xe19d4d24663fccee = t600;

    // 0xe19d4d24663fcd40: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t601;
    *(uint8_t*)0xe19d4d24663fccee = t601;

    // 0xe19d4d24663fcd42: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t602;
    *(uint8_t*)0xe19d4d24663fccee = t602;
```
