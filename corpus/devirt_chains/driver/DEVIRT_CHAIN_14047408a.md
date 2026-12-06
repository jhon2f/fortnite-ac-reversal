# Devirtualized pseudocode — chain driver_14047408a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047408a` |
| seed | `0xd7117c630b19c766` |
| insns_emulated | `1164` |
| expected_insns | `964` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1037 |
| raw mem_writes | 1433 |
| stmts after lifting | 2470 |
| constant-only writes before fold | 1336 |
| constant-only writes after fold  | 1336 |
| byte-stores coalesced | 141 |
| stmts killed by DCE | 748 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef50
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2798 + v2835)
    t2 = (v2913 - v2905)
    t3 = (v2923 + v2915)
    t4 = (v2933 + v2905)
    t5 = (v2989 ^ v2987)
    t6 = (v2991 * v2987)
    t7 = (v3002 >> 0x3c)
    t8 = (v3011 >> 0x20)
    t9 = (v3013 >> (zext<64>(extract<7:0>(v3004)) & 0x3f))
   t10 = (v3020 ^ v2998)
   t11 = (v3027 * v2987)
   t12 = (v3040 ^ v3038)
   t13 = (v3044 * v3038)
   t14 = (v3055 >> 0x3c)
   t15 = (v3064 >> 0x20)
   t16 = (v3066 >> (zext<64>(extract<7:0>(v3057)) & 0x3f))
   t17 = (v3073 ^ v3051)
   t18 = (v3080 * v3038)
   t19 = (v3034 ^ v3087)
   t20 = concat(extract<63:8>(v3087), ((v3123 == 1) ? 0x1 : 0x0))
   t21 = (v3133 ^ v3131)
   t22 = (v3148 * v3131)
   t23 = (v3159 >> 0x3c)
   t24 = (v3168 >> 0x20)
   t25 = (v3170 >> (zext<64>(extract<7:0>(v3161)) & 0x3f))
   t26 = (v3177 ^ v3155)
   t27 = (v3184 * v3131)
   t28 = (v3191 ^ v3113)
   t29 = concat(extract<63:8>(v3042), ((v3221 == 1) ? 0x1 : 0x0))
   t30 = (v3231 ^ v3229)
   t31 = (v3233 * v3229)
   t32 = (v3244 >> 0x3c)
   t33 = (v3253 >> 0x20)
   t34 = (v3255 >> (zext<64>(extract<7:0>(v3246)) & 0x3f))
   t35 = (v3262 ^ v3240)
   t36 = (v3269 * v3229)
   t37 = (v3276 ^ v3113)
   t38 = concat(0x845df52e4762de, ((v3295 == 1) ? 0x1 : 0x0))
   t39 = concat(0x845df52e4762de, (((v3295 == 1) ? 0x1 : 0x0) & ((v3123 == 1) ? 0x1 : 0x0)))
   t40 = concat(0x845df52e4762de, ((((v3295 == 1) ? 0x1 : 0x0) & ((v3123 == 1) ? 0x1 : 0x0)) & ((v3221 == 1) ? 0x1 : 0x0)))
   t41 = zext<?>(v3334)
   t42 = (v4459 - v4457)
   t43 = (v4471 + v4461)
   t44 = (v4486 + v4478)
   t45 = (v4500 + v4461)
   t46 = (v4515 + v4507)
   t47 = (v4529 + v4461)
   t48 = (v4544 + v4536)
   t49 = (v4567 + v4461)
   t50 = (v4582 + v4574)
   t51 = (v4596 + v4461)
   t52 = (v4611 + v4603)
   t53 = (v4634 + v4461)
   t54 = (v4649 + v4641)
   t55 = (v4672 + v4461)
   t56 = (v4687 + v4679)
   t57 = (v4699 + v4461)
   t58 = (v4716 ^ v4714)
   t59 = (v4718 * v4714)
   t60 = (v4729 >> 0x3c)
   t61 = (v4738 >> 0x20)
   t62 = (v4740 >> (zext<64>(extract<7:0>(v4731)) & 0x3f))
   t63 = (v4754 + v4706)
   t64 = (v4747 ^ v4725)
   t65 = (v4764 * v4714)
   t66 = (v4777 ^ v4775)
   t67 = (v4779 * v4775)
   t68 = (v4790 >> 0x3c)
   t69 = (v4799 >> 0x20)
   t70 = (v4801 >> (zext<64>(extract<7:0>(v4792)) & 0x3f))
   t71 = (v4808 ^ v4786)
   t72 = (v4826 ^ v4824)
   t73 = (v4828 * v4824)
   t74 = (v4839 >> 0x3c)
   t75 = (v4848 >> 0x20)
   t76 = (v4850 >> (zext<64>(extract<7:0>(v4841)) & 0x3f))
   t77 = (v4822 * v4775)
   t78 = (v4857 ^ v4835)
   t79 = (v4868 * v4824)
   t80 = (v4875 ^ v4771)
   t81 = (v4888 ^ v4886)
   t82 = (v4901 * v4886)
   t83 = (v4912 >> 0x3c)
   t84 = (v4921 >> 0x20)
   t85 = (v4923 >> (zext<64>(extract<7:0>(v4914)) & 0x3f))
   t86 = (v4937 ^ v4879)
   t87 = (v4930 ^ v4908)
   t88 = (v4946 * v4886)
   t89 = (v4953 ^ v4771)
   t90 = (v4964 ^ v4957)
   t91 = (v4864 ^ v4771)
   t92 = (v5076 + v5058)
   t93 = (v4966 | v4939)
   t94 = concat(0x0, ((v5098 == 1) ? 0x1 : 0x0))
   t95 = (v4206 ^ v5102)
   t96 = (v5104 * v5102)
   t97 = (v5115 >> 0x3c)
   t98 = (v5124 >> 0x20)
   t99 = (v5126 >> (zext<64>(extract<7:0>(v5117)) & 0x3f))
  t100 = (v5133 ^ v5111)
  t101 = (v5140 * v5102)
  t102 = (v5147 ^ v4771)
  t103 = concat(0x0, ((v5166 == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v5311)
  t105 = (v5336 ^ v5332)
  t106 = (v5338 * v5332)
  t107 = (v5349 >> 0x3c)
  t108 = (v5358 >> 0x20)
  t109 = (v5360 >> (zext<64>(extract<7:0>(v5351)) & 0x3f))
  t110 = (v5367 ^ v5345)
  t111 = (v5383 ^ v5381)
  t112 = (v5385 * v5381)
  t113 = (v5396 >> 0x3c)
  t114 = (v5405 >> 0x20)
  t115 = (v5407 >> (zext<64>(extract<7:0>(v5398)) & 0x3f))
  t116 = (v5374 * v5332)
  t117 = (v5414 ^ v5392)
  t118 = (v5425 * v5381)
  t119 = (v5421 ^ v5432)
  t120 = (v5445 ^ v5443)
  t121 = (v5447 * v5443)
  t122 = (v5458 >> 0x3c)
  t123 = (v5467 >> 0x20)
  t124 = (v5469 >> (zext<64>(extract<7:0>(v5460)) & 0x3f))
  t125 = (v5483 ^ v5436)
  t126 = (v5476 ^ v5454)
  t127 = (v5505 * v5443)
  t128 = (v5512 ^ v5432)
  t129 = (v5523 ^ v5516)
  t130 = (v5078 * v5319)
  t131 = (v5571 - v5543)
  t132 = (v5585 | v5525)
  t133 = concat(extract<63:8>(v5525), ((v5592 == 1) ? 0x1 : 0x0))
  t134 = (v5598 ^ v5596)
  t135 = (v5600 * v5596)
  t136 = (v5611 >> 0x3c)
  t137 = (v5620 >> 0x20)
  t138 = (v5622 >> (zext<64>(extract<7:0>(v5613)) & 0x3f))
  t139 = (v5629 ^ v5607)
  t140 = (v5643 * v5596)
  t141 = concat(0x0, (0x1 & ((v5592 == 1) ? 0x1 : 0x0)))
  t142 = (v5650 ^ v5432)
  t143 = (v5668 ^ v5661)
  t144 = concat(0x0, ((v5682 == 1) ? 0x1 : 0x0))
  t145 = (v5701 ^ v5699)
  t146 = (v5703 * v5699)
  t147 = (v5714 >> 0x3c)
  t148 = (v5723 >> 0x20)
  t149 = (v5725 >> (zext<64>(extract<7:0>(v5716)) & 0x3f))
  t150 = zext<?>(v5740)
  t151 = zext<?>(v5743)
  t152 = (v5732 ^ v5710)
  t153 = (v5751 * v5699)
  t154 = (v5758 ^ v5432)
  t155 = (v5581 + v5543)
  t156 = (v5777 - v5769)
  t157 = (v5787 + v5779)
  t158 = (v5789 * v5744)
  t159 = (v5797 + v5769)
  t160 = (v5826 ^ v5822)
  t161 = (v5828 * v5822)
  t162 = (v5839 >> 0x3c)
  t163 = (v5848 >> 0x20)
  t164 = (v5850 >> (zext<64>(extract<7:0>(v5841)) & 0x3f))
  t165 = (v5866 ^ v5864)
  t166 = (v5868 * v5864)
  t167 = (v5879 >> 0x3c)
  t168 = (v5888 >> 0x20)
  t169 = (v5890 >> (zext<64>(extract<7:0>(v5881)) & 0x3f))
  t170 = (v5857 ^ v5835)
  t171 = (v5904 * v5822)
  t172 = (v5897 ^ v5875)
  t173 = (v5915 * v5864)
  t174 = (v5922 ^ v5911)
  t175 = (v5933 ^ v5926)
  t176 = (v5944 ^ v5942)
  t177 = (v5946 * v5942)
  t178 = (v5957 >> 0x3c)
  t179 = (v5966 >> 0x20)
  t180 = (v5968 >> (zext<64>(extract<7:0>(v5959)) & 0x3f))
  t181 = (v5975 ^ v5953)
  t182 = (v5982 * v5942)
  t183 = (v5989 ^ v5911)
  t184 = (v6000 ^ v5993)
  t185 = (v6011 ^ v6009)
  t186 = (v6013 * v6009)
  t187 = (v6024 >> 0x3c)
  t188 = (v6033 >> 0x20)
  t189 = (v6035 >> (zext<64>(extract<7:0>(v6026)) & 0x3f))
  t190 = (v6002 | v5935)
  t191 = (v6042 ^ v6020)
  t192 = (v6056 * v6009)
  t193 = (v6063 ^ v5911)
  t194 = (v6074 ^ v6067)
  t195 = (v6096 - v5814)
  t196 = (v6076 | v6049)
  t197 = concat(0x0, ((v6117 == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v6123)
  t199 = (v6135 ^ v6133)
  t200 = (v6137 * v6133)
  t201 = (v6148 >> 0x3c)
  t202 = (v6157 >> 0x20)
  t203 = (v6159 >> (zext<64>(extract<7:0>(v6150)) & 0x3f))
  t204 = (v6166 ^ v6144)
  t205 = (v6173 * v6133)
  t206 = (v6180 ^ v5911)
  t207 = (v6191 - v5814)
  t208 = (v6193 - v6108)
  t209 = (v6211 ^ v6209)
  t210 = (v6213 * v6209)
  t211 = (v6224 >> 0x3c)
  t212 = (v6233 >> 0x20)
  t213 = (v6237 >> (zext<64>(extract<7:0>(v6226)) & 0x3f))
  t214 = (v6251 + v6201)
  t215 = (v6244 ^ v6235)
  t216 = (v6261 * v6209)
  t217 = (v6268 ^ v3113)
  t218 = (v6253 * v6131)
  t219 = (v6108 + v6290)
  t220 = (v6296 + v5814)
  t221 = (v6306 - v5814)
  t222 = (v6308 - v6108)
  t223 = (v6316 - v6290)
  t224 = concat(extract<63:8>(v5814), ((v3221 == 1) ? 0x1 : 0x0))
  t225 = concat(extract<63:8>(v5814), (((v3221 == 1) ? 0x1 : 0x0) & ((v3123 == 1) ? 0x1 : 0x0)))
  t226 = concat(extract<63:8>(v5814), ((((v3221 == 1) ? 0x1 : 0x0) & ((v3123 == 1) ? 0x1 : 0x0)) & ((v3295 == 1) ? 0x1 : 0x0)))
  t227 = zext<?>(v6349)
  t228 = (v6372 - v6298)
  t229 = (v6409 + v6401)
  t230 = (v6298 + v4154)
  t231 = (v6435 + v6427)
  t232 = (v6487 & 0xffffffffffffff00)
  t233 = (v6489 | v6496)
  t234 = (v6485 - v6498)
  t235 = (v6513 * v5312)
  t236 = (v6498 + v6515)
  t237 = -(v6519)
  t238 = (v6515 + v6537)
  t239 = (v6505 - v6541)
  t240 = (v6559 - v6519)
  t241 = (v6519 + v6537)
  t242 = (v6566 - v6537)
  t243 = (v6590 * v5801)
  t244 = (v6582 - v6592)
  t245 = (v6604 + v6596)
  t246 = (v6574 + v6592)
  t247 = (v6549 - v6592)
  t248 = (v6614 + v6641)
  t249 = (v6622 - v6641)
  t250 = (v6653 * v6696)
  t251 = (v6703 + v6645)
  t252 = (v6783 | v5485)
  t253 = (v6792 | v6106)
  t254 = concat(extract<63:8>(v6290), 0x0)
  t255 = concat(extract<63:8>(v6294), 0x30)
  t256 = (v6785 | v5525)
  t257 = concat(extract<63:8>(v6821), ((v6817 == 0) ? 0x1 : 0x0))
  t258 = concat(extract<63:8>(v6821), (((v6817 == 0) ? 0x1 : 0x0) & 0x30))
  t259 = zext<?>(v6906)
  t260 = (v6907 | v6794)
  t261 = (v6909 * v6926)
  t262 = (v6924 + v6934)
  t263 = (v6938 - v6934)
  t264 = (v6926 - v6934)
  t265 = (v7033 - v7015)
  t266 = (v7043 + v7035)
  t267 = (v7064 * v7066)
  t268 = (v7072 * v7066)
  t269 = (v7066 | v7078)
  t270 = (v7080 | v7087)
  t271 = (v7103 + v5762)
  t272 = (v7068 + v7113)
  t273 = (v7113 - v7123)
  t274 = (v7105 + v7125)
  t275 = (v7133 * v7141)
  t276 = (v7123 + v7143)
  t277 = (v6184 - v7147)
  t278 = (v7157 + v7149)
  t279 = (v7167 + v7074)
  t280 = (v7074 - v7177)
  t281 = (v7189 + v7181)
  t282 = (v7191 * v7141)
  t283 = (v7181 - v7199)
  t284 = (v7211 + v7203)
  t285 = (v7159 * v7225)
  t286 = (v7203 - v7221)
  t287 = (v7239 + v7231)
  t288 = (v7241 * v7225)
  t289 = (v7225 | v7141)
  t290 = (v7253 | v7096)
  t291 = (v7260 * v7045)
  t292 = (v7273 + v7267)
  t293 = (v7147 + v7355)
  t294 = (v7357 + v7227)
  t295 = (v7367 - v7359)
  t296 = (v7377 - v7147)
  t297 = (v7379 - v7227)
  t298 = (v7411 + v7409)
  t299 = (v7123 + v7355)
  t300 = (v7421 + v7143)
  t301 = (v7429 + v7227)
  t302 = (v7453 + v7445)
  t303 = (v7231 - v7249)
  t304 = (v7545 + v7537)
  t305 = (v7567 + v7559)
  t306 = (v7115 + v7177)
  t307 = (v7581 + v7199)
  t308 = (v7589 + v7221)
  t309 = (v7597 + v7249)
  t310 = (v7629 + v7621)
  t311 = (v7631 + v6449)
  t312 = (v7789 * v7787)
  t313 = (v7795 >> 0x20)
  t314 = (v7804 >> 0x3c)
  t315 = (v7797 >> (zext<64>(extract<7:0>(v7806)) & 0x3f))
  t316 = (v7813 ^ v7791)
  t317 = (v7820 * v7787)
  t318 = (v7827 ^ v7785)
  t319 = (v7838 * v7831)
  t320 = (v7844 - v7840)
  t321 = (v7854 * v7831)
  t322 = -(v7856)
  t323 = (v7881 - v7840)
  t324 = (v7891 - v7840)
  t325 = zext<?>(v7912)
  t326 = zext<?>(v7917)
  t327 = (v7925 * v7831)
  t328 = -(v7927)
  t329 = (v7948 * v7831)
  t330 = -(v7950)
  t331 = (v7975 * v7831)
  t332 = -(v7977)
  t333 = (v7998 * v7831)
  t334 = -(v8000)
  t335 = (v8016 * v7831)
  t336 = -(v8018)
  t337 = (v8034 * v7831)
  t338 = (v8040 ^ v7785)
  t339 = (v8042 ^ v8036)
  t340 = (v8072 * v7831)
  t341 = (v8078 - v8074)
  t342 = (v8162 * v8160)
  t343 = (v8168 >> 0x20)
  t344 = (v8177 >> 0x3c)
  t345 = (v8170 >> (zext<64>(extract<7:0>(v8179)) & 0x3f))
  t346 = (v8186 ^ v8164)
  t347 = (v8195 * v8160)
  t348 = (v8202 ^ v8156)
  t349 = (v8227 * v8206)
  t350 = -(v8229)
  t351 = (v8245 * v8206)
  t352 = (v8251 ^ v8156)
  t353 = (v8253 ^ v8247)
  t354 = (v8267 * v8206)
  t355 = (v8273 - v8269)
  t356 = (v8339 * v8337)
  t357 = (v8345 >> 0x20)
  t358 = (v8354 >> 0x3c)
  t359 = (v8347 >> (zext<64>(extract<7:0>(v8356)) & 0x3f))
  t360 = (v8363 ^ v8341)
  t361 = (v8370 * v8337)
  t362 = (v8377 ^ v8335)
  t363 = (v8388 * v8381)
  t364 = (v8394 ^ v8390)
  t365 = (v8403 * v8381)
  t366 = (v8409 ^ v8405)
  t367 = (v8418 * v8381)
  t368 = (v8424 ^ v8420)
  t369 = extract<63:56>(v2048)
  t370 = extract<55:48>(v2048)
  t371 = extract<47:40>(v2048)
  t372 = extract<39:32>(v2048)
  t373 = extract<31:24>(v2048)
  t374 = extract<23:16>(v2048)
  t375 = extract<15:8>(v2048)
  t376 = extract<63:56>(v2050)
  t377 = extract<55:48>(v2050)
  t378 = extract<47:40>(v2050)
  t379 = extract<39:32>(v2050)
  t380 = extract<31:24>(v2050)
  t381 = extract<23:16>(v2050)
  t382 = extract<15:8>(v2050)
  t383 = extract<63:56>(v2054)
  t384 = extract<55:48>(v2054)
  t385 = extract<47:40>(v2054)
  t386 = extract<39:32>(v2054)
  t387 = extract<31:24>(v2054)
  t388 = extract<23:16>(v2054)
  t389 = extract<15:8>(v2054)
  t390 = extract<63:56>(v2058)
  t391 = extract<55:48>(v2058)
  t392 = extract<47:40>(v2058)
  t393 = extract<39:32>(v2058)
  t394 = extract<31:24>(v2058)
  t395 = extract<23:16>(v2058)
  t396 = extract<15:8>(v2058)
  t397 = extract<63:56>(v2056)
  t398 = extract<55:48>(v2056)
  t399 = extract<47:40>(v2056)
  t400 = extract<39:32>(v2056)
  t401 = extract<31:24>(v2056)
  t402 = extract<23:16>(v2056)
  t403 = extract<15:8>(v2056)
  t404 = extract<63:56>(v2051)
  t405 = extract<55:48>(v2051)
  t406 = extract<47:40>(v2051)
  t407 = extract<39:32>(v2051)
  t408 = extract<31:24>(v2051)
  t409 = extract<23:16>(v2051)
  t410 = extract<15:8>(v2051)
  t411 = extract<63:56>(v2053)
  t412 = extract<55:48>(v2053)
  t413 = extract<47:40>(v2053)
  t414 = extract<39:32>(v2053)
  t415 = extract<31:24>(v2053)
  t416 = extract<23:16>(v2053)
  t417 = extract<15:8>(v2053)
  t418 = extract<63:56>(v2055)
  t419 = extract<55:48>(v2055)
  t420 = extract<47:40>(v2055)
  t421 = extract<39:32>(v2055)
  t422 = extract<31:24>(v2055)
  t423 = extract<23:16>(v2055)
  t424 = extract<15:8>(v2055)
  t425 = extract<63:56>(v2057)
  t426 = extract<55:48>(v2057)
  t427 = extract<47:40>(v2057)
  t428 = extract<39:32>(v2057)
  t429 = extract<31:24>(v2057)
  t430 = extract<23:16>(v2057)
  t431 = extract<15:8>(v2057)
  t432 = extract<63:56>(v2403)
  t433 = extract<55:48>(v2403)
  t434 = extract<47:40>(v2403)
  t435 = extract<39:32>(v2403)
  t436 = extract<31:24>(v2403)
  t437 = extract<23:16>(v2403)
  t438 = extract<15:8>(v2403)
  t439 = extract<63:56>(v2059)
  t440 = extract<55:48>(v2059)
  t441 = extract<47:40>(v2059)
  t442 = extract<39:32>(v2059)
  t443 = extract<31:24>(v2059)
  t444 = extract<23:16>(v2059)
  t445 = extract<15:8>(v2059)
  t446 = extract<63:56>(v2049)
  t447 = extract<55:48>(v2049)
  t448 = extract<47:40>(v2049)
  t449 = extract<39:32>(v2049)
  t450 = extract<31:24>(v2049)
  t451 = extract<23:16>(v2049)
  t452 = extract<15:8>(v2049)
  t453 = extract<63:56>(v2835)
  t454 = extract<55:48>(v2835)
  t455 = extract<47:40>(v2835)
  t456 = extract<39:32>(v2835)
  t457 = extract<31:24>(v2835)
  t458 = extract<23:16>(v2835)
  t459 = extract<15:8>(v2835)
  t460 = extract<63:56>(v2937)
  t461 = extract<55:48>(v2937)
  t462 = extract<47:40>(v2937)
  t463 = extract<39:32>(v2937)
  t464 = extract<31:24>(v2937)
  t465 = extract<23:16>(v2937)
  t466 = extract<15:8>(v2937)
  t467 = (v3106 - v3115)
  t468 = ((v3123 == 1) ? 0x1 : 0x0)
  t469 = extract<63:56>(v3042)
  t470 = extract<55:48>(v3042)
  t471 = extract<47:40>(v3042)
  t472 = extract<39:32>(v3042)
  t473 = extract<31:24>(v3042)
  t474 = extract<23:16>(v3042)
  t475 = extract<15:8>(v3042)
  t476 = extract<63:56>(v3113)
  t477 = extract<55:48>(v3113)
  t478 = extract<47:40>(v3113)
  t479 = extract<39:32>(v3113)
  t480 = extract<31:24>(v3113)
  t481 = extract<23:16>(v3113)
  t482 = extract<15:8>(v3113)
  t483 = (v3206 - v3213)
  t484 = ((v3221 == 1) ? 0x1 : 0x0)
  t485 = (v3280 - v3287)
  t486 = ((((v3295 == 1) ? 0x1 : 0x0) & ((v3123 == 1) ? 0x1 : 0x0)) & ((v3221 == 1) ? 0x1 : 0x0))
  t487 = zext<?>(v3333)
  t488 = extract<63:56>(v4167)
  t489 = extract<55:48>(v4167)
  t490 = extract<47:40>(v4167)
  t491 = extract<39:32>(v4167)
  t492 = extract<31:24>(v4167)
  t493 = extract<23:16>(v4167)
  t494 = extract<15:8>(v4167)
  t495 = extract<63:56>(v4221)
  t496 = extract<55:48>(v4221)
  t497 = extract<47:40>(v4221)
  t498 = extract<39:32>(v4221)
  t499 = extract<31:24>(v4221)
  t500 = extract<23:16>(v4221)
  t501 = extract<15:8>(v4221)
  t502 = extract<63:56>(v4234)
  t503 = extract<55:48>(v4234)
  t504 = extract<47:40>(v4234)
  t505 = extract<39:32>(v4234)
  t506 = extract<31:24>(v4234)
  t507 = extract<23:16>(v4234)
  t508 = extract<15:8>(v4234)
  t509 = extract<63:56>(v4546)
  t510 = extract<55:48>(v4546)
  t511 = extract<47:40>(v4546)
  t512 = extract<39:32>(v4546)
  t513 = extract<31:24>(v4546)
  t514 = extract<23:16>(v4546)
  t515 = extract<15:8>(v4546)
  t516 = extract<63:56>(v4613)
  t517 = extract<55:48>(v4613)
  t518 = extract<47:40>(v4613)
  t519 = extract<39:32>(v4613)
  t520 = extract<31:24>(v4613)
  t521 = extract<23:16>(v4613)
  t522 = extract<15:8>(v4613)
  t523 = extract<63:56>(v4651)
  t524 = extract<55:48>(v4651)
  t525 = extract<47:40>(v4651)
  t526 = extract<39:32>(v4651)
  t527 = extract<31:24>(v4651)
  t528 = extract<23:16>(v4651)
  t529 = extract<15:8>(v4651)
  t530 = extract<63:56>(v4206)
  t531 = extract<55:48>(v4206)
  t532 = extract<47:40>(v4206)
  t533 = extract<39:32>(v4206)
  t534 = extract<31:24>(v4206)
  t535 = extract<23:16>(v4206)
  t536 = extract<15:8>(v4206)
  t537 = extract<63:56>(v5058)
  t538 = extract<55:48>(v5058)
  t539 = extract<47:40>(v5058)
  t540 = extract<39:32>(v5058)
  t541 = extract<31:24>(v5058)
  t542 = extract<23:16>(v5058)
  t543 = extract<15:8>(v5058)
  t544 = (v5151 - v5158)
  t545 = (extract<31:0>(v5309) & extract<31:0>(v5100))
  t546 = extract<63:56>(v5312)
  t547 = extract<55:48>(v5312)
  t548 = extract<47:40>(v5312)
  t549 = extract<39:32>(v5312)
  t550 = extract<31:24>(v5311)
  t551 = extract<23:16>(v5311)
  t552 = extract<15:8>(v5311)
  t553 = extract<63:56>(v5485)
  t554 = extract<55:48>(v5485)
  t555 = extract<47:40>(v5485)
  t556 = extract<39:32>(v5485)
  t557 = extract<31:24>(v5485)
  t558 = extract<23:16>(v5485)
  t559 = extract<15:8>(v5485)
  t560 = extract<63:56>(v5525)
  t561 = extract<55:48>(v5525)
  t562 = extract<47:40>(v5525)
  t563 = extract<39:32>(v5525)
  t564 = extract<31:24>(v5525)
  t565 = extract<23:16>(v5525)
  t566 = extract<15:8>(v5525)
  t567 = extract<63:56>(v5677)
  t568 = extract<55:48>(v5677)
  t569 = extract<47:40>(v5677)
  t570 = extract<39:32>(v5677)
  t571 = extract<31:24>(v5677)
  t572 = extract<23:16>(v5677)
  t573 = extract<15:8>(v5677)
  t574 = (0x1 & ((v5592 == 1) ? 0x1 : 0x0))
  t575 = zext<?>(v5739)
  t576 = (extract<31:0>(v5697) & v5740)
  t577 = extract<63:56>(v5744)
  t578 = extract<55:48>(v5744)
  t579 = extract<47:40>(v5744)
  t580 = extract<39:32>(v5744)
  t581 = extract<31:24>(v5743)
  t582 = extract<23:16>(v5743)
  t583 = extract<15:8>(v5743)
  t584 = (extract<31:0>(v6121) & 0x1)
  t585 = extract<63:56>(v6272)
  t586 = extract<55:48>(v6272)
  t587 = extract<47:40>(v6272)
  t588 = extract<39:32>(v6272)
  t589 = extract<31:24>(v6272)
  t590 = extract<23:16>(v6272)
  t591 = extract<15:8>(v6272)
  t592 = ((((v3221 == 1) ? 0x1 : 0x0) & ((v3123 == 1) ? 0x1 : 0x0)) & ((v3295 == 1) ? 0x1 : 0x0))
  t593 = zext<?>(v6348)
  t594 = extract<63:56>(v6449)
  t595 = extract<55:48>(v6449)
  t596 = extract<47:40>(v6449)
  t597 = extract<39:32>(v6449)
  t598 = extract<31:24>(v6449)
  t599 = extract<23:16>(v6449)
  t600 = extract<15:8>(v6449)
  t601 = extract<63:56>(v6294)
  t602 = extract<55:48>(v6294)
  t603 = extract<47:40>(v6294)
  t604 = extract<39:32>(v6294)
  t605 = extract<31:24>(v6123)
  t606 = extract<23:16>(v6123)
  t607 = extract<15:8>(v6123)
  t608 = extract<63:56>(v6821)
  t609 = extract<55:48>(v6821)
  t610 = extract<47:40>(v6821)
  t611 = extract<39:32>(v6821)
  t612 = extract<31:24>(v6821)
  t613 = extract<23:16>(v6821)
  t614 = extract<15:8>(v6821)
  t615 = extract<63:56>(v6707)
  t616 = extract<55:48>(v6707)
  t617 = extract<47:40>(v6707)
  t618 = extract<39:32>(v6707)
  t619 = extract<31:24>(v6707)
  t620 = extract<23:16>(v6707)
  t621 = extract<15:8>(v6707)
  t622 = (((v6817 == 0) ? 0x1 : 0x0) & 0x30)
  t623 = zext<?>(v6905)
  t624 = extract<63:56>(v6994)
  t625 = extract<55:48>(v6994)
  t626 = extract<47:40>(v6994)
  t627 = extract<39:32>(v6994)
  t628 = extract<31:24>(v6994)
  t629 = extract<23:16>(v6994)
  t630 = extract<15:8>(v6994)
  t631 = extract<63:56>(v7045)
  t632 = extract<55:48>(v7045)
  t633 = extract<47:40>(v7045)
  t634 = extract<39:32>(v7045)
  t635 = extract<31:24>(v7045)
  t636 = extract<23:16>(v7045)
  t637 = extract<15:8>(v7045)
  t638 = extract<63:56>(v7281)
  t639 = extract<55:48>(v7281)
  t640 = extract<47:40>(v7281)
  t641 = extract<39:32>(v7281)
  t642 = extract<31:24>(v7281)
  t643 = extract<23:16>(v7281)
  t644 = extract<15:8>(v7281)
  t645 = extract<63:56>(v7469)
  t646 = extract<55:48>(v7469)
  t647 = extract<47:40>(v7469)
  t648 = extract<39:32>(v7469)
  t649 = extract<31:24>(v7469)
  t650 = extract<23:16>(v7469)
  t651 = extract<15:8>(v7469)
  t652 = extract<63:56>(v7695)
  t653 = extract<55:48>(v7695)
  t654 = extract<47:40>(v7695)
  t655 = extract<39:32>(v7695)
  t656 = extract<31:24>(v7695)
  t657 = extract<23:16>(v7695)
  t658 = extract<15:8>(v7695)
  t659 = extract<63:56>(v7727)
  t660 = extract<55:48>(v7727)
  t661 = extract<47:40>(v7727)
  t662 = extract<39:32>(v7727)
  t663 = extract<31:24>(v7727)
  t664 = extract<23:16>(v7727)
  t665 = extract<15:8>(v7727)
  t666 = extract<63:56>(v7846)
  t667 = extract<55:48>(v7846)
  t668 = extract<47:40>(v7846)
  t669 = extract<39:32>(v7846)
  t670 = extract<31:24>(v7846)
  t671 = extract<23:16>(v7846)
  t672 = extract<15:8>(v7846)
  t673 = extract<63:56>(v7883)
  t674 = extract<55:48>(v7883)
  t675 = extract<47:40>(v7883)
  t676 = extract<39:32>(v7883)
  t677 = extract<31:24>(v7883)
  t678 = extract<23:16>(v7883)
  t679 = extract<15:8>(v7883)
  t680 = (extract<31:0>(v7831) * 0x2e6a8aa1)
  t681 = (v7912 ^ 0xc361d22d)
  t682 = extract<31:24>(v7917)
  t683 = extract<23:16>(v7917)
  t684 = extract<15:8>(v7917)
  t685 = extract<7:0>(v7917)
  t686 = extract<63:56>(v7687)
  t687 = extract<55:48>(v7687)
  t688 = extract<47:40>(v7687)
  t689 = extract<39:32>(v7687)
  t690 = extract<31:24>(v7687)
  t691 = extract<23:16>(v7687)
  t692 = extract<15:8>(v7687)
  t693 = extract<63:56>(v7918)
  t694 = extract<55:48>(v7918)
  t695 = extract<47:40>(v7918)
  t696 = extract<39:32>(v7918)
  t697 = extract<63:56>(v7831)
  t698 = extract<55:48>(v7831)
  t699 = extract<47:40>(v7831)
  t700 = extract<39:32>(v7831)
  t701 = extract<31:24>(v7831)
  t702 = extract<23:16>(v7831)
  t703 = extract<15:8>(v7831)
  t704 = extract<63:56>(v7725)
  t705 = extract<55:48>(v7725)
  t706 = extract<47:40>(v7725)
  t707 = extract<39:32>(v7725)
  t708 = extract<31:24>(v7725)
  t709 = extract<23:16>(v7725)
  t710 = extract<15:8>(v7725)
  t711 = extract<63:56>(v8156)
  t712 = extract<55:48>(v8156)
  t713 = extract<47:40>(v8156)
  t714 = extract<39:32>(v8156)
  t715 = extract<31:24>(v8156)
  t716 = extract<23:16>(v8156)
  t717 = extract<15:8>(v8156)
  t718 = extract<63:56>(v8206)
  t719 = extract<55:48>(v8206)
  t720 = extract<47:40>(v8206)
  t721 = extract<39:32>(v8206)
  t722 = extract<31:24>(v8206)
  t723 = extract<23:16>(v8206)
  t724 = extract<15:8>(v8206)
  t725 = (v8411 & v8396)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400c1bb0: mov rax, qword ptr [r12]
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

    // 0x142845843: imul rsi, rcx
    rsi = v2925;

    // 0x142845847: add rsi, rax
    rsi = t4;

    // 0x14284587c: mov rdi, r8
    rdi = v2792;

    // 0x14284587f: xor rdi, rsi
    rdi = t5;

    // 0x142845882: imul rdi, rsi
    rdi = t6;

    // 0x142845886: mov rcx, rdi
    rcx = v2998;

    // 0x142845889: shr rcx, 0x3c
    rcx = t7;

    // 0x14284588d: mov rdx, rdi
    rdx = v2998;

    // 0x142845890: shr rdx, 0x20
    rdx = t8;

    // 0x142845894: shr rdx, cl
    rdx = t9;

    // 0x142845897: xor rdx, rdi
    rdx = t10;

    // 0x14284589a: imul rdx, rsi
    rdx = t11;

    // 0x1428458a8: mov rdi, r8
    rdi = v2792;

    // 0x1428458ab: mov r9, r8
    r9 = v2792;

    // 0x1428458ae: xor rdi, rsi
    rdi = t12;

    // 0x1428458b1: imul rdi, rsi
    rdi = t13;

    // 0x1428458b5: mov rcx, rdi
    rcx = v3051;

    // 0x1428458b8: shr rcx, 0x3c
    rcx = t14;

    // 0x1428458bc: mov r8, rdi
    r8 = v3051;

    // 0x1428458bf: shr r8, 0x20
    r8 = t15;

    // 0x1428458c3: shr r8, cl
    r8 = t16;

    // 0x1428458c6: xor r8, rdi
    r8 = t17;

    // 0x1428458c9: imul r8, rsi
    r8 = t18;

    // 0x1428458d8: xor rdx, r8
    rdx = t19;

    // 0x1428458db: mov r10, r8
    r10 = v3087;

    // 0x1428458eb: sete r8b
    r8 = t20;

    // 0x1428458fd: mov rsi, r9
    rsi = v3042;

    // 0x142845900: mov r15, r9
    r15 = v3042;

    // 0x14284590a: xor rsi, rdx
    rsi = t21;

    // 0x14284590d: imul rsi, rdx
    rsi = t22;

    // 0x142845911: mov rcx, rsi
    rcx = v3155;

    // 0x142845914: shr rcx, 0x3c
    rcx = t23;

    // 0x142845918: mov rdi, rsi
    rdi = v3155;

    // 0x14284591b: shr rdi, 0x20
    rdi = t24;

    // 0x14284591f: shr rdi, cl
    rdi = t25;

    // 0x142845922: xor rdi, rsi
    rdi = t26;

    // 0x142845925: imul rdi, rdx
    rdi = t27;

    // 0x14284592d: xor rdi, r10
    rdi = t28;

    // 0x14284593d: sete r9b
    r9 = t29;

    // 0x14284594f: mov rsi, r15
    rsi = v3135;

    // 0x142845952: xor rsi, rdx
    rsi = t30;

    // 0x142845955: imul rsi, rdx
    rsi = t31;

    // 0x142845959: mov rcx, rsi
    rcx = v3240;

    // 0x14284595c: shr rcx, 0x3c
    rcx = t32;

    // 0x142845960: mov rdi, rsi
    rdi = v3240;

    // 0x142845963: shr rdi, 0x20
    rdi = t33;

    // 0x142845967: shr rdi, cl
    rdi = t34;

    // 0x14284596a: xor rdi, rsi
    rdi = t35;

    // 0x14284596d: imul rdi, rdx
    rdi = t36;

    // 0x142845971: xor rdi, r10
    rdi = t37;

    // 0x142845981: sete cl
    rcx = t38;

    // 0x14284598f: and cl, r8b
    rcx = t39;

    // 0x142845992: and cl, r9b
    rcx = t40;

    // 0x142845995: movzx edx, cl
    rdx = t41;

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

    // 0x142845ac9: imul rcx, qword ptr [rbp - 0x20]
    rcx = v3608;

    // 0x142845ad5: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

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

    // 0x142845d65: imul rsi, qword ptr [rbp - 0x20]
    rsi = v4406;

    // 0x142845d7f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2835;

    // 0x142845d83: sub rdi, rax
    rdi = t42;

    // 0x142845d93: add rax, rdi
    rax = t43;

    // 0x142845da0: add rdx, rax
    rdx = t44;

    // 0x142845da3: mov rsi, rdx
    rsi = v4488;

    // 0x142845db3: add rax, rdi
    rax = t45;

    // 0x142845dc0: add rdx, rax
    rdx = t46;

    // 0x142845dc3: mov r10, rdx
    r10 = v4517;

    // 0x142845dd3: add rax, rdi
    rax = t47;

    // 0x142845de0: add rdx, rax
    rdx = t48;

    // 0x142845df4: add rax, rdi
    rax = t49;

    // 0x142845e01: add rdx, rax
    rdx = t50;

    // 0x142845e04: mov r11, rdx
    r11 = v4584;

    // 0x142845e14: add rax, rdi
    rax = t51;

    // 0x142845e21: add rdx, rax
    rdx = t52;

    // 0x142845e35: add rax, rdi
    rax = t53;

    // 0x142845e42: add rdx, rax
    rdx = t54;

    // 0x142845e56: add rax, rdi
    rax = t55;

    // 0x142845e63: add r15, rax
    r15 = t56;

    // 0x142845e73: add rdx, rdi
    rdx = t57;

    // 0x142845e80: mov r8, r12
    r8 = v4206;

    // 0x142845e83: xor r8, rdi
    r8 = t58;

    // 0x142845e86: imul r8, rdi
    r8 = t59;

    // 0x142845e8a: mov rcx, r8
    rcx = v4725;

    // 0x142845e8d: shr rcx, 0x3c
    rcx = t60;

    // 0x142845e91: mov rax, r8
    rax = v4725;

    // 0x142845e94: shr rax, 0x20
    rax = t61;

    // 0x142845e98: shr rax, cl
    rax = t62;

    // 0x142845ea5: add r13, rdx
    r13 = t63;

    // 0x142845ea8: xor rax, r8
    rax = t64;

    // 0x142845eab: imul rax, rdi
    rax = t65;

    // 0x142845eb9: mov rdi, r12
    rdi = v4206;

    // 0x142845ebc: xor rdi, r9
    rdi = t66;

    // 0x142845ebf: imul rdi, r9
    rdi = t67;

    // 0x142845ec3: mov rcx, rdi
    rcx = v4786;

    // 0x142845ec6: shr rcx, 0x3c
    rcx = t68;

    // 0x142845eca: mov r8, rdi
    r8 = v4786;

    // 0x142845ecd: shr r8, 0x20
    r8 = t69;

    // 0x142845ed1: shr r8, cl
    r8 = t70;

    // 0x142845ed4: xor r8, rdi
    r8 = t71;

    // 0x142845ed7: mov r14, r8
    r14 = v4815;

    // 0x142845ee4: mov rbx, r12
    rbx = v4206;

    // 0x142845ee7: xor rbx, r8
    rbx = t72;

    // 0x142845eea: imul rbx, r8
    rbx = t73;

    // 0x142845eee: mov rcx, rbx
    rcx = v4835;

    // 0x142845ef1: shr rcx, 0x3c
    rcx = t74;

    // 0x142845ef5: mov rdi, rbx
    rdi = v4835;

    // 0x142845ef8: shr rdi, 0x20
    rdi = t75;

    // 0x142845efc: shr rdi, cl
    rdi = t76;

    // 0x142845eff: imul r14, r9
    r14 = t77;

    // 0x142845f03: xor rdi, rbx
    rdi = t78;

    // 0x142845f06: imul rdi, r8
    rdi = t79;

    // 0x142845f0a: xor rdi, rax
    rdi = t80;

    // 0x142845f17: mov r8, r12
    r8 = v4206;

    // 0x142845f21: xor r8, r9
    r8 = t81;

    // 0x142845f24: imul r8, r9
    r8 = t82;

    // 0x142845f28: mov rcx, r8
    rcx = v4908;

    // 0x142845f2b: shr rcx, 0x3c
    rcx = t83;

    // 0x142845f2f: mov rbx, r8
    rbx = v4908;

    // 0x142845f32: shr rbx, 0x20
    rbx = t84;

    // 0x142845f36: shr rbx, cl
    rbx = t85;

    // 0x142845f43: xor rcx, rdi
    rcx = t86;

    // 0x142845f46: xor rbx, r8
    rbx = t87;

    // 0x142845f49: imul rbx, r9
    rbx = t88;

    // 0x142845f4d: xor rbx, rax
    rbx = t89;

    // 0x142845f5a: xor rdi, rbx
    rdi = t90;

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
    r14 = t91;

    // 0x142845fbe: add r13, r14
    r13 = t92;

    // 0x142845fc3: or rdi, rcx
    rdi = t93;

    // 0x142845fc6: sete dl
    rdx = t94;

    // 0x142845fd3: xor r12, rdi
    r12 = t95;

    // 0x142845fd6: imul r12, rdi
    r12 = t96;

    // 0x142845fda: mov rcx, r12
    rcx = v5111;

    // 0x142845fdd: shr rcx, 0x3c
    rcx = t97;

    // 0x142845fe1: mov r14, r12
    r14 = v5111;

    // 0x142845fe4: shr r14, 0x20
    r14 = t98;

    // 0x142845fe8: shr r14, cl
    r14 = t99;

    // 0x142845feb: xor r14, r12
    r14 = t100;

    // 0x142845fee: imul r14, rdi
    r14 = t101;

    // 0x142845ff2: xor r14, rax
    r14 = t102;

    // 0x142846015: mov rax, qword ptr [rbp - 0x10]
    rax = v4993;

    // 0x14284602d: mov r8, r14
    r8 = v5168;

    // 0x142846035: sete al
    rax = t103;

    // 0x142846038: and eax, edx
    rax = t104;

    // 0x14284603a: mov r10, rax
    r10 = v5312;

    // 0x14284604b: mov r15, qword ptr [rbp - 0x48]
    r15 = v4221;

    // 0x14284604f: mov rax, r15
    rax = v5334;

    // 0x142846052: xor rax, rdx
    rax = t105;

    // 0x142846055: imul rax, rdx
    rax = t106;

    // 0x142846059: mov rcx, rax
    rcx = v5345;

    // 0x14284605c: shr rcx, 0x3c
    rcx = t107;

    // 0x142846060: mov rsi, rax
    rsi = v5345;

    // 0x142846063: shr rsi, 0x20
    rsi = t108;

    // 0x142846067: shr rsi, cl
    rsi = t109;

    // 0x14284606a: xor rsi, rax
    rsi = t110;

    // 0x142846077: mov r9, r15
    r9 = v5334;

    // 0x14284607a: xor r9, rdi
    r9 = t111;

    // 0x14284607d: imul r9, rdi
    r9 = t112;

    // 0x142846081: mov rcx, r9
    rcx = v5392;

    // 0x142846084: shr rcx, 0x3c
    rcx = t113;

    // 0x142846088: mov rax, r9
    rax = v5392;

    // 0x14284608b: shr rax, 0x20
    rax = t114;

    // 0x14284608f: shr rax, cl
    rax = t115;

    // 0x142846092: imul rsi, rdx
    rsi = t116;

    // 0x142846096: xor rax, r9
    rax = t117;

    // 0x142846099: imul rax, rdi
    rax = t118;

    // 0x14284609d: xor rsi, rax
    rsi = t119;

    // 0x1428460aa: mov rdi, r15
    rdi = v5334;

    // 0x1428460ad: xor rdi, rdx
    rdi = t120;

    // 0x1428460b0: imul rdi, rdx
    rdi = t121;

    // 0x1428460b4: mov rcx, rdi
    rcx = v5454;

    // 0x1428460b7: shr rcx, 0x3c
    rcx = t122;

    // 0x1428460bb: mov r9, rdi
    r9 = v5454;

    // 0x1428460be: shr r9, 0x20
    r9 = t123;

    // 0x1428460c2: shr r9, cl
    r9 = t124;

    // 0x1428460cf: xor rcx, rsi
    rcx = t125;

    // 0x1428460d2: mov r12, rcx
    r12 = v5485;

    // 0x1428460dc: xor r9, rdi
    r9 = t126;

    // 0x1428460df: imul r9, rdx
    r9 = t127;

    // 0x1428460e3: xor r9, rax
    r9 = t128;

    // 0x1428460f0: xor rdx, r9
    rdx = t129;

    // 0x1428460fa: imul r13, r10
    r13 = t130;

    // 0x1428460fe: mov r14, qword ptr [rbp - 0x28]
    r14 = v2794;

    // 0x142846105: mov r11, qword ptr [rbp - 0x30]
    r11 = v2865;

    // 0x14284611a: sub rsi, r13
    rsi = t131;

    // 0x14284611d: imul rsi, rcx
    rsi = v5573;

    // 0x142846121: mov rcx, r12
    rcx = v5492;

    // 0x142846124: or rcx, rdx
    rcx = t132;

    // 0x142846127: sete dl
    rdx = t133;

    // 0x142846134: mov r9, r15
    r9 = v5334;

    // 0x142846137: xor r9, rdi
    r9 = t134;

    // 0x14284613a: imul r9, rdi
    r9 = t135;

    // 0x14284613e: mov rcx, r9
    rcx = v5607;

    // 0x142846141: shr rcx, 0x3c
    rcx = t136;

    // 0x142846145: mov r10, r9
    r10 = v5607;

    // 0x142846148: shr r10, 0x20
    r10 = t137;

    // 0x14284614c: shr r10, cl
    r10 = t138;

    // 0x14284614f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5024;

    // 0x142846158: xor r10, r9
    r10 = t139;

    // 0x14284615b: imul r10, rdi
    r10 = t140;

    // 0x14284615f: and r11b, dl
    r11 = t141;

    // 0x142846162: xor r10, rax
    r10 = t142;

    // 0x142846171: xor rdx, r10
    rdx = t143;

    // 0x142846178: sete cl
    rcx = t144;

    // 0x14284617b: mov rdi, rcx
    rdi = v5695;

    // 0x142846188: mov r9, r15
    r9 = v5334;

    // 0x14284618b: xor r9, rdx
    r9 = t145;

    // 0x14284618e: imul r9, rdx
    r9 = t146;

    // 0x142846192: mov rcx, r9
    rcx = v5710;

    // 0x142846195: shr rcx, 0x3c
    rcx = t147;

    // 0x142846199: mov rbx, r9
    rbx = v5710;

    // 0x14284619c: shr rbx, 0x20
    rbx = t148;

    // 0x1428461a0: shr rbx, cl
    rbx = t149;

    // 0x1428461a3: movzx ecx, r11b
    rcx = t150;

    // 0x1428461a7: and edi, ecx
    rdi = t151;

    // 0x1428461a9: xor rbx, r9
    rbx = t152;

    // 0x1428461ac: imul rbx, rdx
    rbx = t153;

    // 0x1428461b0: xor rbx, rax
    rbx = t154;

    // 0x1428461b3: add rsi, r13
    rsi = t155;

    // 0x1428461b6: mov rcx, rbx
    rcx = v5762;

    // 0x1428461b9: sub rcx, rsi
    rcx = t156;

    // 0x1428461c6: add rax, rcx
    rax = t157;

    // 0x1428461c9: imul rax, rdi
    rax = t158;

    // 0x1428461cd: mov r15, rdi
    r15 = v5744;

    // 0x1428461d4: add rax, rsi
    rax = t159;

    // 0x1428461e1: mov r13, qword ptr [rbp - 0x90]
    r13 = v4206;

    // 0x1428461e8: mov rdi, r13
    rdi = v5824;

    // 0x1428461eb: xor rdi, rsi
    rdi = t160;

    // 0x1428461ee: imul rdi, rsi
    rdi = t161;

    // 0x1428461f2: mov rcx, rdi
    rcx = v5835;

    // 0x1428461f5: shr rcx, 0x3c
    rcx = t162;

    // 0x1428461f9: mov rdx, rdi
    rdx = v5835;

    // 0x1428461fc: shr rdx, 0x20
    rdx = t163;

    // 0x142846200: shr rdx, cl
    rdx = t164;

    // 0x14284620d: mov r9, r13
    r9 = v5824;

    // 0x142846210: xor r9, r8
    r9 = t165;

    // 0x142846213: imul r9, r8
    r9 = t166;

    // 0x142846217: mov rcx, r9
    rcx = v5875;

    // 0x14284621a: shr rcx, 0x3c
    rcx = t167;

    // 0x14284621e: mov r10, r9
    r10 = v5875;

    // 0x142846221: shr r10, 0x20
    r10 = t168;

    // 0x142846225: shr r10, cl
    r10 = t169;

    // 0x142846228: xor rdx, rdi
    rdx = t170;

    // 0x14284622b: imul rdx, rsi
    rdx = t171;

    // 0x14284622f: xor r10, r9
    r10 = t172;

    // 0x142846232: imul r10, r8
    r10 = t173;

    // 0x142846236: xor r10, rdx
    r10 = t174;

    // 0x142846243: xor rsi, r10
    rsi = t175;

    // 0x142846250: mov r8, r13
    r8 = v5824;

    // 0x142846253: xor r8, rdi
    r8 = t176;

    // 0x142846256: imul r8, rdi
    r8 = t177;

    // 0x14284625a: mov rcx, r8
    rcx = v5953;

    // 0x14284625d: shr rcx, 0x3c
    rcx = t178;

    // 0x142846261: mov r9, r8
    r9 = v5953;

    // 0x142846264: shr r9, 0x20
    r9 = t179;

    // 0x142846268: shr r9, cl
    r9 = t180;

    // 0x14284626b: xor r9, r8
    r9 = t181;

    // 0x14284626e: imul r9, rdi
    r9 = t182;

    // 0x142846272: xor r9, rdx
    r9 = t183;

    // 0x14284627f: xor rdi, r9
    rdi = t184;

    // 0x14284628c: mov r9, r13
    r9 = v5824;

    // 0x14284628f: xor r9, r8
    r9 = t185;

    // 0x142846292: imul r9, r8
    r9 = t186;

    // 0x142846296: mov rcx, r9
    rcx = v6020;

    // 0x142846299: shr rcx, 0x3c
    rcx = t187;

    // 0x14284629d: mov r10, r9
    r10 = v6020;

    // 0x1428462a0: shr r10, 0x20
    r10 = t188;

    // 0x1428462a4: shr r10, cl
    r10 = t189;

    // 0x1428462a7: or rdi, rsi
    rdi = t190;

    // 0x1428462aa: xor r10, r9
    r10 = t191;

    // 0x1428462ad: imul r10, r8
    r10 = t192;

    // 0x1428462b1: xor r10, rdx
    r10 = t193;

    // 0x1428462be: xor rcx, r10
    rcx = t194;

    // 0x1428462c1: mov r11, r14
    r11 = v5547;

    // 0x1428462c7: mov r9, qword ptr [rbp - 0x20]
    r9 = v2822;

    // 0x1428462d8: sub r8, rax
    r8 = t195;

    // 0x1428462df: imul r8, r12
    r8 = v6098;

    // 0x1428462e3: or rcx, rdi
    rcx = t196;

    // 0x1428462eb: sete cl
    rcx = t197;

    // 0x1428462ee: and ecx, r9d
    rcx = t198;

    // 0x1428462f1: mov r14, rcx
    r14 = v6124;

    // 0x1428462fe: mov rdi, r13
    rdi = v5824;

    // 0x142846301: xor rdi, rsi
    rdi = t199;

    // 0x142846304: imul rdi, rsi
    rdi = t200;

    // 0x142846308: mov rcx, rdi
    rcx = v6144;

    // 0x14284630b: shr rcx, 0x3c
    rcx = t201;

    // 0x14284630f: mov r13, rdi
    r13 = v6144;

    // 0x142846312: shr r13, 0x20
    r13 = t202;

    // 0x142846316: shr r13, cl
    r13 = t203;

    // 0x142846319: xor r13, rdi
    r13 = t204;

    // 0x14284631c: imul r13, rsi
    r13 = t205;

    // 0x142846320: xor r13, rdx
    r13 = t206;

    // 0x142846323: mov rdx, r13
    rdx = v6184;

    // 0x142846326: sub rdx, rax
    rdx = t207;

    // 0x142846329: sub rdx, r8
    rdx = t208;

    // 0x142846336: mov r9, qword ptr [rbp - 0x100]
    r9 = v3042;

    // 0x14284633d: xor r9, rsi
    r9 = t209;

    // 0x142846340: imul r9, rsi
    r9 = t210;

    // 0x142846344: mov rcx, r9
    rcx = v6220;

    // 0x142846347: shr rcx, 0x3c
    rcx = t211;

    // 0x14284634b: mov rdi, r9
    rdi = v6220;

    // 0x14284634e: mov r10, r9
    r10 = v6220;

    // 0x142846351: shr rdi, 0x20
    rdi = t212;

    // 0x142846355: shr rdi, cl
    rdi = t213;

    // 0x142846362: add r9, rdx
    r9 = t214;

    // 0x142846365: xor rdi, r10
    rdi = t215;

    // 0x142846368: imul rdi, rsi
    rdi = t216;

    // 0x14284636c: xor rdi, qword ptr [rbp - 0x68]
    rdi = t217;

    // 0x142846374: imul r9, r14
    r9 = t218;

    // 0x142846378: mov r10, r14
    r10 = v6131;

    // 0x14284637b: lea rcx, [r8 + r9]
    rcx = t219;

    // 0x14284637f: add rcx, rax
    rcx = t220;

    // 0x142846382: mov rdx, rdi
    rdx = v6272;

    // 0x142846385: sub rdx, rax
    rdx = t221;

    // 0x142846388: sub rdx, r8
    rdx = t222;

    // 0x14284638b: sub rdx, r9
    rdx = t223;

    // 0x14284638e: mov al, byte ptr [rbp - 1]
    rax = t224;

    // 0x142846391: and al, byte ptr [rbp - 2]
    rax = t225;

    // 0x142846394: and al, byte ptr [rbp - 0x60]
    rax = t226;

    // 0x142846397: movzx eax, al
    rax = t227;

    // 0x14284639a: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2985;

    // 0x1428463a0: mov rdi, rax
    rdi = v6354;

    // 0x1428463b2: sub rsi, rcx
    rsi = t228;

    // 0x1428463bc: mov r8, rax
    r8 = v6382;

    // 0x1428463c3: sub rdx, rsi
    rdx = v6324;

    // 0x1428463d0: add rax, rdx
    rax = t229;

    // 0x1428463d3: add rcx, qword ptr [rbp - 0x70]
    rcx = t230;

    // 0x1428463d7: add rcx, rsi
    rcx = v6419;

    // 0x1428463e4: add rdx, rcx
    rdx = t231;

    // 0x1428463eb: add rdx, rax
    rdx = v6437;

    // 0x1428463fb: mov r14, qword ptr [rbp - 0xb0]
    r14 = v4167;

    // 0x142846402: mov rax, r14
    rax = v6485;

    // 0x142846405: and rax, 0xffffffffffffff00
    rax = t232;

    // 0x14284640e: or rax, rcx
    rax = t233;

    // 0x142846411: sub r14, rax
    r14 = t234;

    // 0x142846414: mov rcx, r14
    rcx = v6505;

    // 0x142846417: imul rcx, qword ptr [rbp - 0x18]
    rcx = t235;

    // 0x14284641c: add rax, rcx
    rax = t236;

    // 0x14284641f: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4264;

    // 0x142846426: sub rdx, rax
    rdx = t237;

    // 0x142846429: imul rdx, qword ptr [rbp - 0x10]
    rdx = v6529;

    // 0x14284642e: add rcx, rdx
    rcx = t238;

    // 0x142846431: sub r14, rcx
    r14 = t239;

    // 0x142846441: sub rcx, rax
    rcx = t240;

    // 0x142846444: add rax, rdx
    rax = t241;

    // 0x142846447: sub rcx, rdx
    rcx = t242;

    // 0x14284644a: mov rdx, r14
    rdx = v6549;

    // 0x14284644d: imul rdx, r15
    rdx = t243;

    // 0x142846451: sub rcx, rdx
    rcx = t244;

    // 0x14284645e: add rsi, rcx
    rsi = t245;

    // 0x142846461: add rax, rdx
    rax = t246;

    // 0x142846464: sub r14, rdx
    r14 = t247;

    // 0x14284646e: imul rsi, r12
    rsi = v6606;

    // 0x142846472: add rax, rsi
    rax = t248;

    // 0x142846475: sub r14, rsi
    r14 = t249;

    // 0x142846478: mov r15, rdi
    r15 = v6361;

    // 0x14284647b: mov r11, rdi
    r11 = v6361;

    // 0x142846482: or r15, r8
    r15 = v6388;

    // 0x142846485: mov rcx, r15
    rcx = v6676;

    // 0x14284648f: or rcx, r10
    rcx = v6294;

    // 0x142846492: imul r14, rcx
    r14 = t250;

    // 0x142846496: add r14, rax
    r14 = t251;

    // 0x142846499: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3511;

    // 0x1428464a0: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4180;

    // 0x1428464ab: mov rax, qword ptr [rbp - 0xe0]
    rax = v3488;

    // 0x1428464b5: mov rdi, rax
    rdi = v6725;

    // 0x1428464b8: mov r8, rdx
    r8 = v6726;

    // 0x1428464bb: add r8, rsi
    r8 = v6719;

    // 0x1428464be: add r8, qword ptr [rbp - 0xe8]
    r8 = v3735;

    // 0x1428464c5: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3467;

    // 0x1428464cc: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4193;

    // 0x1428464d7: mov rax, qword ptr [rbp - 0xf0]
    rax = v3444;

    // 0x1428464e1: mov rcx, rax
    rcx = v6760;

    // 0x1428464e4: add rdx, rsi
    rdx = v6754;

    // 0x1428464e7: add rdx, qword ptr [rbp - 0xf8]
    rdx = v3752;

    // 0x1428464ee: mov rax, qword ptr [rbp - 0x50]
    rax = v5677;

    // 0x1428464f2: or rax, qword ptr [rbp - 0xa0]
    rax = t252;

    // 0x1428464f9: mov rsi, r10
    rsi = v6294;

    // 0x1428464fc: or rsi, r12
    rsi = t253;

    // 0x1428464ff: mov r9b, byte ptr [rbp - 4]
    r9 = t254;

    // 0x142846503: mov r10b, byte ptr [rbp - 3]
    r10 = t255;

    // 0x142846507: or r10b, r9b
    r10 = t255;

    // 0x14284650a: or rax, qword ptr [rbp - 0xa8]
    rax = t256;

    // 0x142846511: mov r12, qword ptr [rbp - 0x40]
    r12 = v2673;

    // 0x142846515: mov rax, qword ptr [rbp - 0x20]
    rax = v6449;

    // 0x142846536: setne al
    rax = t257;

    // 0x142846539: or al, r9b
    rax = t257;

    // 0x14284653c: and al, r10b
    rax = t258;

    // 0x14284653f: movzx eax, al
    rax = t259;

    // 0x142846542: or rax, rsi
    rax = t260;

    // 0x14284654f: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3686;

    // 0x14284655a: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4333;

    // 0x142846564: imul rax, rdx
    rax = t261;

    // 0x14284656b: add rsi, rax
    rsi = t262;

    // 0x14284656e: sub rcx, rax
    rcx = t263;

    // 0x142846571: sub rdx, rax
    rdx = t264;

    // 0x142846579: add rsi, rcx
    rsi = v6946;

    // 0x14284657c: sub rdx, rcx
    rdx = v6962;

    // 0x142846583: add rdx, rsi
    rdx = v6974;

    // 0x1428465a0: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4234;

    // 0x1428465a7: sub rcx, rax
    rcx = t265;

    // 0x1428465b4: add rax, rcx
    rax = t266;

    // 0x1428465c5: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5312;

    // 0x1428465c9: imul r8, rdx
    r8 = t267;

    // 0x1428465d7: imul r9, rdx
    r9 = t268;

    // 0x1428465db: mov r14, qword ptr [rbp - 0x10]
    r14 = v5553;

    // 0x1428465df: or rdx, r14
    rdx = t269;

    // 0x1428465e2: mov r12, qword ptr [rbp - 0x88]
    r12 = v6106;

    // 0x1428465e9: or rdx, r12
    rdx = t270;

    // 0x1428465ec: or rdx, r15
    rdx = v7089;

    // 0x1428465f9: add r11, rbx
    r11 = t271;

    // 0x1428465fc: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4208;

    // 0x142846603: add r8, rcx
    r8 = t272;

    // 0x142846606: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5058;

    // 0x14284660a: sub rcx, rsi
    rcx = t273;

    // 0x14284660d: add r11, rcx
    r11 = t274;

    // 0x142846610: mov rax, qword ptr [rbp - 0x48]
    rax = v5744;

    // 0x142846614: imul r11, rax
    r11 = t275;

    // 0x142846618: lea rdi, [rsi + r11]
    rdi = t276;

    // 0x14284661c: sub r13, rdi
    r13 = t277;

    // 0x142846629: add rcx, r13
    rcx = t278;

    // 0x142846636: add r10, r9
    r10 = t279;

    // 0x142846639: imul r10, r14
    r10 = v7169;

    // 0x14284663d: sub r9, r10
    r9 = t280;

    // 0x14284664a: add r14, r9
    r14 = t281;

    // 0x14284664d: imul r14, rax
    r14 = t282;

    // 0x142846651: sub r9, r14
    r9 = t283;

    // 0x14284665e: add r15, r9
    r15 = t284;

    // 0x142846661: imul r15, r12
    r15 = v7213;

    // 0x142846665: mov rbx, qword ptr [rbp - 0x98]
    rbx = v6294;

    // 0x14284666c: imul rcx, rbx
    rcx = t285;

    // 0x142846670: sub r9, r15
    r9 = t286;

    // 0x14284667d: add r13, r9
    r13 = t287;

    // 0x142846680: imul r13, rbx
    r13 = t288;

    // 0x142846684: or rbx, rax
    rbx = t289;

    // 0x142846687: or rbx, rdx
    rbx = t290;

    // 0x14284668a: imul rbx, qword ptr [rbp - 0x38]
    rbx = t291;

    // 0x14284669d: add rdx, rbx
    rdx = t292;

    // 0x1428466a0: mov r12, qword ptr [rbp - 0x40]
    r12 = v2673;

    // 0x1428466ac: mov rbx, qword ptr [rbp - 0x140]
    rbx = v3423;

    // 0x1428466b3: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4247;

    // 0x1428466be: mov rax, qword ptr [rbp - 0x130]
    rax = v3400;

    // 0x1428466c8: add rdx, rbx
    rdx = v7306;

    // 0x1428466cb: add rdx, qword ptr [rbp - 0x138]
    rdx = v3769;

    // 0x1428466e2: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4154;

    // 0x1428466e6: lea rax, [rdi + rbx]
    rax = t293;

    // 0x1428466ea: add rax, rcx
    rax = t294;

    // 0x1428466f7: sub rdx, rax
    rdx = t295;

    // 0x1428466fa: mov rax, qword ptr [rbp - 0x68]
    rax = v6272;

    // 0x1428466fe: sub rax, rdi
    rax = t296;

    // 0x142846701: mov r12, qword ptr [rbp - 0x30]
    r12 = v6382;

    // 0x142846709: sub rax, rcx
    rax = t297;

    // 0x14284670c: sub rax, rdx
    rax = v7393;

    // 0x14284670f: mov rdi, rax
    rdi = v7401;

    // 0x14284671c: add rax, rdi
    rax = t298;

    // 0x14284671f: add rsi, rbx
    rsi = t299;

    // 0x142846722: add rsi, r11
    rsi = t300;

    // 0x142846725: add rsi, rcx
    rsi = t301;

    // 0x142846728: add rsi, rdx
    rsi = v7437;

    // 0x142846735: add rcx, rsi
    rcx = t302;

    // 0x142846738: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6361;

    // 0x142846740: add rcx, rax
    rcx = v7455;

    // 0x142846743: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2673;

    // 0x142846784: sub r9, r13
    r9 = t303;

    // 0x142846791: add rax, r9
    rax = t304;

    // 0x142846798: sub r9, rax
    r9 = v7537;

    // 0x1428467a5: add rcx, r9
    rcx = t305;

    // 0x1428467ac: add r8, r10
    r8 = t306;

    // 0x1428467af: add r8, r14
    r8 = t307;

    // 0x1428467b2: add r8, r15
    r8 = t308;

    // 0x1428467b5: add r8, r13
    r8 = t309;

    // 0x1428467b8: add r8, rax
    r8 = v7605;

    // 0x1428467bb: add r8, rcx
    r8 = v7613;

    // 0x1428467c8: add rax, r8
    rax = t310;

    // 0x1428467cb: add rax, qword ptr [rbp - 0x20]
    rax = t311;

    // 0x1428467cf: mov r12, rsi
    r12 = v7477;

    // 0x1428467d9: pop rbp
    rbp = v2057;

    // 0x1403ccf87: mov rsp, r12
    rsp = v7647;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6707;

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
    rax = v6994;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdx = v7281;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400ea029: mov rax, rcx
    rax = v7675;

    // 0x1400ea036: mov r8, rcx
    r8 = v7675;

    // 0x1400ea039: imul r8, rdx
    r8 = t312;

    // 0x1400ea03d: mov rdi, r8
    rdi = v7791;

    // 0x1400ea040: shr rdi, 0x20
    rdi = t313;

    // 0x1400ea044: mov rcx, r8
    rcx = v7791;

    // 0x1400ea047: shr rcx, 0x3c
    rcx = t314;

    // 0x1400ea04b: shr rdi, cl
    rdi = t315;

    // 0x1400ea04e: xor rdi, r8
    rdi = t316;

    // 0x1400ea051: imul rdi, rdx
    rdi = t317;

    // 0x1400ea055: xor rdi, rax
    rdi = t318;

    // 0x1400ea062: imul rcx, rdi
    rcx = t319;

    // 0x1400ea06d: sub rdx, rcx
    rdx = t320;

    // 0x1400ea07a: imul r8, rdi
    r8 = t321;

    // 0x1400ea085: neg r8
    r8 = t322;

    // 0x1400ea093: sub rdx, rcx
    rdx = t323;

    // 0x1400ea09d: sub r8, rcx
    r8 = t324;

    // 0x1400ea0a3: imul esi, edi, 0x2e6a8aa1
    rsi = t325;

    // 0x1400ea0a9: xor esi, 0xc361d22d
    rsi = t326;

    // 0x1400ea0b9: imul rcx, rdi
    rcx = t327;

    // 0x1400ea0c4: neg rcx
    rcx = t328;

    // 0x1400ea0d4: imul rcx, rdi
    rcx = t329;

    // 0x1400ea0df: neg rcx
    rcx = t330;

    // 0x1400ea0f4: imul rcx, rdi
    rcx = t331;

    // 0x1400ea0ff: neg rcx
    rcx = t332;

    // 0x1400ea113: imul rcx, rdi
    rcx = t333;

    // 0x1400ea11e: neg rcx
    rcx = t334;

    // 0x1400ea12f: imul rdx, rdi
    rdx = t335;

    // 0x1400ea13a: neg rdx
    rdx = t336;

    // 0x1400ea14b: imul r9, rdi
    r9 = t337;

    // 0x1400ea159: xor r8, rax
    r8 = t338;

    // 0x1400ea15c: xor r8, r9
    r8 = t339;

    // 0x1400ea17a: imul rax, rdi
    rax = t340;

    // 0x1400ea185: sub r10, rax
    r10 = t341;

    // 0x14014ff78: mov rsi, r8
    rsi = v8049;

    // 0x14014ff7b: mov rax, rcx
    rax = v8065;

    // 0x14014ff88: mov r10, rsi
    r10 = v8156;

    // 0x14014ff8b: imul r10, r8
    r10 = t342;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8164;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t343;

    // 0x14014ff96: mov rcx, r10
    rcx = v8164;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t344;

    // 0x14014ff9d: shr rbx, cl
    rbx = t345;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8032;

    // 0x14014ffa3: xor rbx, r10
    rbx = t346;

    // 0x14014ffa6: imul rbx, r8
    rbx = t347;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t348;

    // 0x14014ffb1: or rax, r9
    rax = v8058;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t349;

    // 0x14014ffc9: neg rcx
    rcx = t350;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t351;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t352;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t353;

    // 0x14014fff8: imul rdx, rbx
    rdx = t354;

    // 0x140150003: sub r9, rdx
    r9 = t355;

    // 0x140150006: mov rdx, rax
    rdx = v8220;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef50;

    // 0x140097d91: mov r9, rdx
    r9 = v8283;

    // 0x140097d94: mov rax, rcx
    rax = v8260;

    // 0x140097da1: mov r10, rcx
    r10 = v8260;

    // 0x140097da4: imul r10, rdx
    r10 = t356;

    // 0x140097da8: mov rsi, r10
    rsi = v8341;

    // 0x140097dab: shr rsi, 0x20
    rsi = t357;

    // 0x140097daf: mov rcx, r10
    rcx = v8341;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t358;

    // 0x140097db6: shr rsi, cl
    rsi = t359;

    // 0x140097db9: xor rsi, r10
    rsi = t360;

    // 0x140097dbc: imul rsi, rdx
    rsi = t361;

    // 0x140097dc0: xor rsi, rax
    rsi = t362;

    // 0x140097dcd: imul rax, rsi
    rax = t363;

    // 0x140097ddb: xor rcx, rax
    rcx = t364;

    // 0x140097de8: imul rax, rsi
    rax = t365;

    // 0x140097df6: xor r11, rax
    r11 = t366;

    // 0x140097e03: imul rax, rsi
    rax = t367;

    // 0x140097e11: xor rsi, rax
    rsi = t368;

    // 0x140097e14: mov r10, rcx
    r10 = v8396;

    // 0x140097e1c: mov rax, r10
    rax = v8433;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t369;
    *(uint8_t*)0x7fff001fee4e = t370;
    *(uint8_t*)0x7fff001fee4d = t371;
    *(uint8_t*)0x7fff001fee4c = t372;
    *(uint8_t*)0x7fff001fee4b = t373;
    *(uint8_t*)0x7fff001fee4a = t374;
    *(uint8_t*)0x7fff001fee49 = t375;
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
    *(uint8_t*)0x7fff001fee77 = t376;
    *(uint8_t*)0x7fff001fee76 = t377;
    *(uint8_t*)0x7fff001fee75 = t378;
    *(uint8_t*)0x7fff001fee74 = t379;
    *(uint8_t*)0x7fff001fee73 = t380;
    *(uint8_t*)0x7fff001fee72 = t381;
    *(uint8_t*)0x7fff001fee71 = t382;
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
    *(uint8_t*)0x7fff001fee97 = t383;
    *(uint8_t*)0x7fff001fee96 = t384;
    *(uint8_t*)0x7fff001fee95 = t385;
    *(uint8_t*)0x7fff001fee94 = t386;
    *(uint8_t*)0x7fff001fee93 = t387;
    *(uint8_t*)0x7fff001fee92 = t388;
    *(uint8_t*)0x7fff001fee91 = t389;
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
    *(uint8_t*)0x7fff001feecf = t390;
    *(uint8_t*)0x7fff001feece = t391;
    *(uint8_t*)0x7fff001feecd = t392;
    *(uint8_t*)0x7fff001feecc = t393;
    *(uint8_t*)0x7fff001feecb = t394;
    *(uint8_t*)0x7fff001feeca = t395;
    *(uint8_t*)0x7fff001feec9 = t396;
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
    *(uint8_t*)0x7fff001fee27 = t397;
    *(uint8_t*)0x7fff001fee26 = t398;
    *(uint8_t*)0x7fff001fee25 = t399;
    *(uint8_t*)0x7fff001fee24 = t400;
    *(uint8_t*)0x7fff001fee23 = t401;
    *(uint8_t*)0x7fff001fee22 = t402;
    *(uint8_t*)0x7fff001fee21 = t403;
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
    *(uint8_t*)0x7fff001fef2f = t404;
    *(uint8_t*)0x7fff001fef2e = t405;
    *(uint8_t*)0x7fff001fef2d = t406;
    *(uint8_t*)0x7fff001fef2c = t407;
    *(uint8_t*)0x7fff001fef2b = t408;
    *(uint8_t*)0x7fff001fef2a = t409;
    *(uint8_t*)0x7fff001fef29 = t410;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t411;
    *(uint8_t*)0x7fff001fef3e = t412;
    *(uint8_t*)0x7fff001fef3d = t413;
    *(uint8_t*)0x7fff001fef3c = t414;
    *(uint8_t*)0x7fff001fef3b = t415;
    *(uint8_t*)0x7fff001fef3a = t416;
    *(uint8_t*)0x7fff001fef39 = t417;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t418;
    *(uint8_t*)0x7fff001fef46 = t419;
    *(uint8_t*)0x7fff001fef45 = t420;
    *(uint8_t*)0x7fff001fef44 = t421;
    *(uint8_t*)0x7fff001fef43 = t422;
    *(uint8_t*)0x7fff001fef42 = t423;
    *(uint8_t*)0x7fff001fef41 = t424;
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
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t425;
    *(uint8_t*)0x7fff001fef66 = t426;
    *(uint8_t*)0x7fff001fef65 = t427;
    *(uint8_t*)0x7fff001fef64 = t428;
    *(uint8_t*)0x7fff001fef63 = t429;
    *(uint8_t*)0x7fff001fef62 = t430;
    *(uint8_t*)0x7fff001fef61 = t431;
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
    *(uint8_t*)0x7fff001fef97 = t432;
    *(uint8_t*)0x7fff001fef96 = t433;
    *(uint8_t*)0x7fff001fef95 = t434;
    *(uint8_t*)0x7fff001fef94 = t435;
    *(uint8_t*)0x7fff001fef93 = t436;
    *(uint8_t*)0x7fff001fef92 = t437;
    *(uint8_t*)0x7fff001fef91 = t438;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t439;
    *(uint8_t*)0x7fff001fef9e = t440;
    *(uint8_t*)0x7fff001fef9d = t441;
    *(uint8_t*)0x7fff001fef9c = t442;
    *(uint8_t*)0x7fff001fef9b = t443;
    *(uint8_t*)0x7fff001fef9a = t444;
    *(uint8_t*)0x7fff001fef99 = t445;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t446;
    *(uint8_t*)0x7fff001fefb6 = t447;
    *(uint8_t*)0x7fff001fefb5 = t448;
    *(uint8_t*)0x7fff001fefb4 = t449;
    *(uint8_t*)0x7fff001fefb3 = t450;
    *(uint8_t*)0x7fff001fefb2 = t451;
    *(uint8_t*)0x7fff001fefb1 = t452;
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

    // 0x1404740a1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400c1bc1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400c1bd2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1428457b1: push rbp
    *(uint8_t*)0x7fff001fee37 = t425;
    *(uint8_t*)0x7fff001fee36 = t426;
    *(uint8_t*)0x7fff001fee35 = t427;
    *(uint8_t*)0x7fff001fee34 = t428;
    *(uint8_t*)0x7fff001fee33 = t429;
    *(uint8_t*)0x7fff001fee32 = t430;
    *(uint8_t*)0x7fff001fee31 = t431;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428457e2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x445af0d33c05726;

    // 0x1428457e9: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2822;

    // 0x1428457f5: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t453;
    *(uint8_t*)0x7fff001fee26 = t454;
    *(uint8_t*)0x7fff001fee25 = t455;
    *(uint8_t*)0x7fff001fee24 = t456;
    *(uint8_t*)0x7fff001fee23 = t457;
    *(uint8_t*)0x7fff001fee22 = t458;
    *(uint8_t*)0x7fff001fee21 = t459;
    *(uint64_t*)0x7fff001fee20 = v2835;

    // 0x142845805: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x559b3e6f68212afa;

    // 0x14284580f: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2865;

    // 0x14284581d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x559b3e6f68212af9;

    // 0x142845823: mov byte ptr [rbp - 4], cl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x14284584a: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t460;
    *(uint8_t*)0x7fff001fee1e = t461;
    *(uint8_t*)0x7fff001fee1d = t462;
    *(uint8_t*)0x7fff001fee1c = t463;
    *(uint8_t*)0x7fff001fee1b = t464;
    *(uint8_t*)0x7fff001fee1a = t465;
    *(uint8_t*)0x7fff001fee19 = t466;
    *(uint64_t*)0x7fff001fee18 = v2937;

    // 0x142845858: cmp r11, rax
    *(bytes<0>*)<sym> = 0xfd01b2bdf529bc0f;

    // 0x14284586b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfd01b2bdf529bc10;

    // 0x1428458d5: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x30;

    // 0x1428458e8: cmp rdx, rcx
    *(bytes<0>*)<sym> = t467;

    // 0x1428458ef: mov byte ptr [rbp - 2], r8b
    *(uint8_t*)0x7fff001fee2e = t468;
    *(uint8_t*)0x7fff001fee2e = t468;

    // 0x142845903: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t469;
    *(uint8_t*)0x7fff001fed36 = t470;
    *(uint8_t*)0x7fff001fed35 = t471;
    *(uint8_t*)0x7fff001fed34 = t472;
    *(uint8_t*)0x7fff001fed33 = t473;
    *(uint8_t*)0x7fff001fed32 = t474;
    *(uint8_t*)0x7fff001fed31 = t475;
    *(uint64_t*)0x7fff001fed30 = v3042;

    // 0x142845929: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t476;
    *(uint8_t*)0x7fff001fedce = t477;
    *(uint8_t*)0x7fff001fedcd = t478;
    *(uint8_t*)0x7fff001fedcc = t479;
    *(uint8_t*)0x7fff001fedcb = t480;
    *(uint8_t*)0x7fff001fedca = t481;
    *(uint8_t*)0x7fff001fedc9 = t482;
    *(uint64_t*)0x7fff001fedc8 = v3113;

    // 0x14284593a: cmp rdi, rcx
    *(bytes<0>*)<sym> = t483;

    // 0x142845941: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = t484;
    *(uint8_t*)0x7fff001fee2f = t484;

    // 0x14284597e: cmp rdi, rcx
    *(bytes<0>*)<sym> = t485;

    // 0x142845995: movzx edx, cl
    *(bytes<0>*)<sym> = t486;
    *(bytes<0>*)<sym> = t487;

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
    *(uint8_t*)0x7fff001fed87 = t488;
    *(uint8_t*)0x7fff001fed86 = t489;
    *(uint8_t*)0x7fff001fed85 = t490;
    *(uint8_t*)0x7fff001fed84 = t491;
    *(uint8_t*)0x7fff001fed83 = t492;
    *(uint8_t*)0x7fff001fed82 = t493;
    *(uint8_t*)0x7fff001fed81 = t494;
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
    *(uint8_t*)0x7fff001fedef = t495;
    *(uint8_t*)0x7fff001fedee = t496;
    *(uint8_t*)0x7fff001feded = t497;
    *(uint8_t*)0x7fff001fedec = t498;
    *(uint8_t*)0x7fff001fedeb = t499;
    *(uint8_t*)0x7fff001fedea = t500;
    *(uint8_t*)0x7fff001fede9 = t501;
    *(uint64_t*)0x7fff001fede8 = v4221;

    // 0x142845cb5: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t502;
    *(uint8_t*)0x7fff001fed5e = t503;
    *(uint8_t*)0x7fff001fed5d = t504;
    *(uint8_t*)0x7fff001fed5c = t505;
    *(uint8_t*)0x7fff001fed5b = t506;
    *(uint8_t*)0x7fff001fed5a = t507;
    *(uint8_t*)0x7fff001fed59 = t508;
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
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xe;
    *(uint8_t*)0x7fff001ff009 = 0xa0;
    *(uint64_t*)0x7fff001ff008 = v4436;

    // 0x142845de3: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t509;
    *(uint8_t*)0x7fff001fee26 = t510;
    *(uint8_t*)0x7fff001fee25 = t511;
    *(uint8_t*)0x7fff001fee24 = t512;
    *(uint8_t*)0x7fff001fee23 = t513;
    *(uint8_t*)0x7fff001fee22 = t514;
    *(uint8_t*)0x7fff001fee21 = t515;
    *(uint64_t*)0x7fff001fee20 = v4546;

    // 0x142845e24: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t516;
    *(uint8_t*)0x7fff001fee1e = t517;
    *(uint8_t*)0x7fff001fee1d = t518;
    *(uint8_t*)0x7fff001fee1c = t519;
    *(uint8_t*)0x7fff001fee1b = t520;
    *(uint8_t*)0x7fff001fee1a = t521;
    *(uint8_t*)0x7fff001fee19 = t522;
    *(uint64_t*)0x7fff001fee18 = v4613;

    // 0x142845e45: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t523;
    *(uint8_t*)0x7fff001fedde = t524;
    *(uint8_t*)0x7fff001feddd = t525;
    *(uint8_t*)0x7fff001feddc = t526;
    *(uint8_t*)0x7fff001feddb = t527;
    *(uint8_t*)0x7fff001fedda = t528;
    *(uint8_t*)0x7fff001fedd9 = t529;
    *(uint64_t*)0x7fff001fedd8 = v4651;

    // 0x142845f1a: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = t530;
    *(uint8_t*)0x7fff001feda6 = t531;
    *(uint8_t*)0x7fff001feda5 = t532;
    *(uint8_t*)0x7fff001feda4 = t533;
    *(uint8_t*)0x7fff001feda3 = t534;
    *(uint8_t*)0x7fff001feda2 = t535;
    *(uint8_t*)0x7fff001feda1 = t536;
    *(uint64_t*)0x7fff001feda0 = v4206;

    // 0x142845f7b: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v4993;

    // 0x142845f97: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v5024;

    // 0x142845fb0: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t537;
    *(uint8_t*)0x7fff001fedde = t538;
    *(uint8_t*)0x7fff001feddd = t539;
    *(uint8_t*)0x7fff001feddc = t540;
    *(uint8_t*)0x7fff001feddb = t541;
    *(uint8_t*)0x7fff001fedda = t542;
    *(uint8_t*)0x7fff001fedd9 = t543;
    *(uint64_t*)0x7fff001fedd8 = v5058;

    // 0x142845fff: cmp r14, rax
    *(bytes<0>*)<sym> = t544;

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
    *(bytes<0>*)<sym> = t545;

    // 0x14284603d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t546;
    *(uint8_t*)0x7fff001fee1e = t547;
    *(uint8_t*)0x7fff001fee1d = t548;
    *(uint8_t*)0x7fff001fee1c = t549;
    *(uint8_t*)0x7fff001fee1b = t550;
    *(uint8_t*)0x7fff001fee1a = t551;
    *(uint8_t*)0x7fff001fee19 = t552;
    *(uint64_t*)0x7fff001fee18 = v5312;

    // 0x1428460d5: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t553;
    *(uint8_t*)0x7fff001fed96 = t554;
    *(uint8_t*)0x7fff001fed95 = t555;
    *(uint8_t*)0x7fff001fed94 = t556;
    *(uint8_t*)0x7fff001fed93 = t557;
    *(uint8_t*)0x7fff001fed92 = t558;
    *(uint8_t*)0x7fff001fed91 = t559;
    *(uint64_t*)0x7fff001fed90 = v5485;

    // 0x1428460f3: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t560;
    *(uint8_t*)0x7fff001fed8e = t561;
    *(uint8_t*)0x7fff001fed8d = t562;
    *(uint8_t*)0x7fff001fed8c = t563;
    *(uint8_t*)0x7fff001fed8b = t564;
    *(uint8_t*)0x7fff001fed8a = t565;
    *(uint8_t*)0x7fff001fed89 = t566;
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
    *(uint8_t*)0x7fff001fedb1 = 0x7b;
    *(uint16_t*)0x7fff001fedb0 = 0x7bb8;

    // 0x142846174: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t567;
    *(uint8_t*)0x7fff001fede6 = t568;
    *(uint8_t*)0x7fff001fede5 = t569;
    *(uint8_t*)0x7fff001fede4 = t570;
    *(uint8_t*)0x7fff001fede3 = t571;
    *(uint8_t*)0x7fff001fede2 = t572;
    *(uint8_t*)0x7fff001fede1 = t573;
    *(uint64_t*)0x7fff001fede0 = v5677;

    // 0x1428461a3: movzx ecx, r11b
    *(bytes<0>*)<sym> = t574;
    *(bytes<0>*)<sym> = t575;

    // 0x1428461a7: and edi, ecx
    *(bytes<0>*)<sym> = t576;

    // 0x1428461d0: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t577;
    *(uint8_t*)0x7fff001fedee = t578;
    *(uint8_t*)0x7fff001feded = t579;
    *(uint8_t*)0x7fff001fedec = t580;
    *(uint8_t*)0x7fff001fedeb = t581;
    *(uint8_t*)0x7fff001fedea = t582;
    *(uint8_t*)0x7fff001fede9 = t583;
    *(uint64_t*)0x7fff001fede8 = v5744;

    // 0x1428462ee: and ecx, r9d
    *(bytes<0>*)<sym> = t584;

    // 0x142846370: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t585;
    *(uint8_t*)0x7fff001fedce = t586;
    *(uint8_t*)0x7fff001fedcd = t587;
    *(uint8_t*)0x7fff001fedcc = t588;
    *(uint8_t*)0x7fff001fedcb = t589;
    *(uint8_t*)0x7fff001fedca = t590;
    *(uint8_t*)0x7fff001fedc9 = t591;
    *(uint64_t*)0x7fff001fedc8 = v6272;

    // 0x142846397: movzx eax, al
    *(bytes<0>*)<sym> = t592;
    *(bytes<0>*)<sym> = t593;

    // 0x1428463bf: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6382;

    // 0x1428463ee: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t594;
    *(uint8_t*)0x7fff001fee16 = t595;
    *(uint8_t*)0x7fff001fee15 = t596;
    *(uint8_t*)0x7fff001fee14 = t597;
    *(uint8_t*)0x7fff001fee13 = t598;
    *(uint8_t*)0x7fff001fee12 = t599;
    *(uint8_t*)0x7fff001fee11 = t600;
    *(uint64_t*)0x7fff001fee10 = v6449;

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
    *(uint64_t*)0x7fff001fedd0 = v6361;

    // 0x142846488: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t601;
    *(uint8_t*)0x7fff001fed9e = t602;
    *(uint8_t*)0x7fff001fed9d = t603;
    *(uint8_t*)0x7fff001fed9c = t604;
    *(uint8_t*)0x7fff001fed9b = t605;
    *(uint8_t*)0x7fff001fed9a = t606;
    *(uint8_t*)0x7fff001fed99 = t607;
    *(uint64_t*)0x7fff001fed98 = v6294;

    // 0x142846519: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t608;
    *(uint8_t*)0x7fff001fee46 = t609;
    *(uint8_t*)0x7fff001fee45 = t610;
    *(uint8_t*)0x7fff001fee44 = t611;
    *(uint8_t*)0x7fff001fee43 = t612;
    *(uint8_t*)0x7fff001fee42 = t613;
    *(uint8_t*)0x7fff001fee41 = t614;
    *(uint64_t*)0x7fff001fee40 = v6821;

    // 0x14284651d: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t615;
    *(uint8_t*)0x7fff001fee4e = t616;
    *(uint8_t*)0x7fff001fee4d = t617;
    *(uint8_t*)0x7fff001fee4c = t618;
    *(uint8_t*)0x7fff001fee4b = t619;
    *(uint8_t*)0x7fff001fee4a = t620;
    *(uint8_t*)0x7fff001fee49 = t621;
    *(uint64_t*)0x7fff001fee48 = v6707;

    // 0x142846522: mov qword ptr [r12 + 0x18], r8
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v6742;

    // 0x142846527: mov qword ptr [r12 + 0x10], rdi
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6730;

    // 0x14284652c: mov qword ptr [r12 + 0x58], rcx
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v6765;

    // 0x142846531: mov qword ptr [r12 + 0x60], rdx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v6775;

    // 0x14284653f: movzx eax, al
    *(bytes<0>*)<sym> = t622;
    *(bytes<0>*)<sym> = t623;

    // 0x142846586: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t624;
    *(uint8_t*)0x7fff001fef36 = t625;
    *(uint8_t*)0x7fff001fef35 = t626;
    *(uint8_t*)0x7fff001fef34 = t627;
    *(uint8_t*)0x7fff001fef33 = t628;
    *(uint8_t*)0x7fff001fef32 = t629;
    *(uint8_t*)0x7fff001fef31 = t630;
    *(uint64_t*)0x7fff001fef30 = v6994;

    // 0x14284659c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xf3;
    *(uint8_t*)0x7fff001fee0e = 0xb3;
    *(uint8_t*)0x7fff001fee0d = 0x9b;
    *(uint8_t*)0x7fff001fee0c = 0xd4;
    *(uint8_t*)0x7fff001fee0b = 0x21;
    *(uint8_t*)0x7fff001fee0a = 0x56;
    *(uint8_t*)0x7fff001fee09 = 0xb6;
    *(uint64_t*)0x7fff001fee08 = v7015;

    // 0x1428465b7: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t631;
    *(uint8_t*)0x7fff001fedfe = t632;
    *(uint8_t*)0x7fff001fedfd = t633;
    *(uint8_t*)0x7fff001fedfc = t634;
    *(uint8_t*)0x7fff001fedfb = t635;
    *(uint8_t*)0x7fff001fedfa = t636;
    *(uint8_t*)0x7fff001fedf9 = t637;
    *(uint64_t*)0x7fff001fedf8 = v7045;

    // 0x1428466a4: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t638;
    *(uint8_t*)0x7fff001fefb6 = t639;
    *(uint8_t*)0x7fff001fefb5 = t640;
    *(uint8_t*)0x7fff001fefb4 = t641;
    *(uint8_t*)0x7fff001fefb3 = t642;
    *(uint8_t*)0x7fff001fefb2 = t643;
    *(uint8_t*)0x7fff001fefb1 = t644;
    *(uint64_t*)0x7fff001fefb0 = v7281;

    // 0x1428466d2: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7325;

    // 0x1428466da: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v7312;

    // 0x142846747: mov qword ptr [rsi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t645;
    *(uint8_t*)0x7fff001fefde = t646;
    *(uint8_t*)0x7fff001fefdd = t647;
    *(uint8_t*)0x7fff001fefdc = t648;
    *(uint8_t*)0x7fff001fefdb = t649;
    *(uint8_t*)0x7fff001fefda = t650;
    *(uint8_t*)0x7fff001fefd9 = t651;
    *(uint64_t*)0x7fff001fefd8 = v7469;

    // 0x142846758: mov qword ptr [rsi + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xd1;
    *(uint8_t*)0x7fff001fefe6 = 0xb5;
    *(uint8_t*)0x7fff001fefe5 = 0x4f;
    *(uint8_t*)0x7fff001fefe4 = 0x96;
    *(uint8_t*)0x7fff001fefe3 = 0x3;
    *(uint8_t*)0x7fff001fefe2 = 0x68;
    *(uint8_t*)0x7fff001fefe1 = 0xed;
    *(uint64_t*)0x7fff001fefe0 = v7490;

    // 0x142846769: mov qword ptr [rsi + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7503;

    // 0x14284677d: mov qword ptr [rsi + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v7518;

    // 0x1403ccf8a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xcf;
    *(uint64_t*)0x7fff001fee38 = 0x1403ccf8f;

    // 0x1403ccf97: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xcf;
    *(uint64_t*)0x7fff001feff8 = 0x1403ccf9b;

    // 0x1400ea023: push rsi
    *(uint8_t*)0x7fff001feff7 = t652;
    *(uint8_t*)0x7fff001feff6 = t653;
    *(uint8_t*)0x7fff001feff5 = t654;
    *(uint8_t*)0x7fff001feff4 = t655;
    *(uint8_t*)0x7fff001feff3 = t656;
    *(uint8_t*)0x7fff001feff2 = t657;
    *(uint8_t*)0x7fff001feff1 = t658;
    *(uint64_t*)0x7fff001feff0 = v7695;

    // 0x1400ea024: push rdi
    *(uint8_t*)0x7fff001fefef = t659;
    *(uint8_t*)0x7fff001fefee = t660;
    *(uint8_t*)0x7fff001fefed = t661;
    *(uint8_t*)0x7fff001fefec = t662;
    *(uint8_t*)0x7fff001fefeb = t663;
    *(uint8_t*)0x7fff001fefea = t664;
    *(uint8_t*)0x7fff001fefe9 = t665;
    *(uint64_t*)0x7fff001fefe8 = v7727;

    // 0x1400ea088: mov qword ptr [r9 + r8], rdx
    *(uint8_t*)0x14032bfa7 = t666;
    *(uint8_t*)0x14032bfa6 = t667;
    *(uint8_t*)0x14032bfa5 = t668;
    *(uint8_t*)0x14032bfa4 = t669;
    *(uint8_t*)0x14032bfa3 = t670;
    *(uint8_t*)0x14032bfa2 = t671;
    *(uint8_t*)0x14032bfa1 = t672;
    *(uint64_t*)0x14032bfa0 = v7846;

    // 0x1400ea0a0: mov qword ptr [r8], rdx
    *(uint8_t*)0x14032bf9f = t673;
    *(uint8_t*)0x14032bf9e = t674;
    *(uint8_t*)0x14032bf9d = t675;
    *(uint8_t*)0x14032bf9c = t676;
    *(uint8_t*)0x14032bf9b = t677;
    *(uint8_t*)0x14032bf9a = t678;
    *(uint8_t*)0x14032bf99 = t679;
    *(uint64_t*)0x14032bf98 = v7883;

    // 0x1400ea0a3: imul esi, edi, 0x2e6a8aa1
    *(bytes<0>*)<sym> = t680;

    // 0x1400ea0a9: xor esi, 0xc361d22d
    *(bytes<0>*)<sym> = t681;

    // 0x1400ea0c7: mov dword ptr [rdx + rcx], esi
    *(uint8_t*)0x14032bfab = t682;
    *(uint8_t*)0x14032bfaa = t683;
    *(uint8_t*)0x14032bfa9 = t684;
    *(uint8_t*)0x14032bfa8 = t685;
    *(uint32_t*)0x14032bfa8 = v7917;

    // 0x1400ea0e2: mov qword ptr [rdx + rcx], 0
    *(uint8_t*)0x14032bfb7 = 0x0;
    *(uint8_t*)0x14032bfb6 = 0x0;
    *(uint8_t*)0x14032bfb5 = 0x0;
    *(uint8_t*)0x14032bfb4 = 0x0;
    *(uint8_t*)0x14032bfb3 = 0x0;
    *(uint8_t*)0x14032bfb2 = 0x0;
    *(uint8_t*)0x14032bfb1 = 0x0;
    *(uint64_t*)0x14032bfb0 = 0x0;

    // 0x1400ea102: mov dword ptr [rdx + rcx], 0
    *(uint8_t*)0x14032bfbb = 0x0;
    *(uint8_t*)0x14032bfba = 0x0;
    *(uint8_t*)0x14032bfb9 = 0x0;
    *(uint8_t*)0x14032bfb8 = 0x0;
    *(uint32_t*)0x14032bfb8 = 0x0;

    // 0x1400ea188: call r10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0xe;
    *(uint8_t*)0x7fff001fefb9 = 0xa1;
    *(uint64_t*)0x7fff001fefb8 = 0x1400ea18b;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fefb7 = t686;
    *(uint8_t*)0x7fff001fefb6 = t687;
    *(uint8_t*)0x7fff001fefb5 = t688;
    *(uint8_t*)0x7fff001fefb4 = t689;
    *(uint8_t*)0x7fff001fefb3 = t690;
    *(uint8_t*)0x7fff001fefb2 = t691;
    *(uint8_t*)0x7fff001fefb1 = t692;
    *(uint64_t*)0x7fff001fefb0 = v7687;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefaf = t693;
    *(uint8_t*)0x7fff001fefae = t694;
    *(uint8_t*)0x7fff001fefad = t695;
    *(uint8_t*)0x7fff001fefac = t696;
    *(uint8_t*)0x7fff001fefab = t682;
    *(uint8_t*)0x7fff001fefaa = t683;
    *(uint8_t*)0x7fff001fefa9 = t684;
    *(uint64_t*)0x7fff001fefa8 = v7918;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefa7 = t697;
    *(uint8_t*)0x7fff001fefa6 = t698;
    *(uint8_t*)0x7fff001fefa5 = t699;
    *(uint8_t*)0x7fff001fefa4 = t700;
    *(uint8_t*)0x7fff001fefa3 = t701;
    *(uint8_t*)0x7fff001fefa2 = t702;
    *(uint8_t*)0x7fff001fefa1 = t703;
    *(uint64_t*)0x7fff001fefa0 = v7831;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef9f = t704;
    *(uint8_t*)0x7fff001fef9e = t705;
    *(uint8_t*)0x7fff001fef9d = t706;
    *(uint8_t*)0x7fff001fef9c = t707;
    *(uint8_t*)0x7fff001fef9b = t708;
    *(uint8_t*)0x7fff001fef9a = t709;
    *(uint8_t*)0x7fff001fef99 = t710;
    *(uint64_t*)0x7fff001fef98 = v7725;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0x15;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fef67 = t711;
    *(uint8_t*)0x7fff001fef66 = t712;
    *(uint8_t*)0x7fff001fef65 = t713;
    *(uint8_t*)0x7fff001fef64 = t714;
    *(uint8_t*)0x7fff001fef63 = t715;
    *(uint8_t*)0x7fff001fef62 = t716;
    *(uint8_t*)0x7fff001fef61 = t717;
    *(uint64_t*)0x7fff001fef60 = v8156;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v8193;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef57 = t718;
    *(uint8_t*)0x7fff001fef56 = t719;
    *(uint8_t*)0x7fff001fef55 = t720;
    *(uint8_t*)0x7fff001fef54 = t721;
    *(uint8_t*)0x7fff001fef53 = t722;
    *(uint8_t*)0x7fff001fef52 = t723;
    *(uint8_t*)0x7fff001fef51 = t724;
    *(uint64_t*)0x7fff001fef50 = v8206;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t725;
```
