# Devirtualized pseudocode — chain driver_14049a393

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049a393` |
| seed | `0x9bc2e0f698a9b9cd` |
| insns_emulated | `4000` |
| expected_insns | `1332` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd7ffbe321590ca2c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1223 |
| raw mem_writes | 6608 |
| stmts after lifting | 2703 |
| constant-only writes before fold | 1328 |
| constant-only writes after fold  | 1328 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 754 |
| CSE duplicate RHS avoided | 80 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.00 |

## Final register state (meta.final_regs)

```
   rax = 0xd7ffbe321590b5d0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xd7ffbe321590ca2e
```

## CSE common sub-expressions

```
    t1 = (v4703 ^ v4701)
    t2 = (v4705 * v4701)
    t3 = (v4716 >> 0x3c)
    t4 = (v4725 >> 0x20)
    t5 = (v4727 >> (zext<64>(extract<7:0>(v4718)) & 0x3f))
    t6 = (v4743 ^ v4741)
    t7 = (v4745 * v4741)
    t8 = (v4756 >> 0x3c)
    t9 = (v4765 >> 0x20)
   t10 = (v4767 >> (zext<64>(extract<7:0>(v4758)) & 0x3f))
   t11 = (v4734 ^ v4712)
   t12 = (v4781 * v4701)
   t13 = (v4774 ^ v4752)
   t14 = (v4792 * v4741)
   t15 = (v4799 ^ v4788)
   t16 = (v4810 + v4803)
   t17 = (v4822 ^ v4820)
   t18 = (v4824 * v4820)
   t19 = (v4835 >> 0x3c)
   t20 = (v4844 >> 0x20)
   t21 = (v4846 >> (zext<64>(extract<7:0>(v4837)) & 0x3f))
   t22 = (v4853 ^ v4831)
   t23 = (v4860 * v4820)
   t24 = (v4867 ^ v4788)
   t25 = (v4878 ^ v4871)
   t26 = (v4889 ^ v4887)
   t27 = (v4902 * v4887)
   t28 = (v4913 >> 0x3c)
   t29 = (v4922 >> 0x20)
   t30 = (v4924 >> (zext<64>(extract<7:0>(v4915)) & 0x3f))
   t31 = (v4931 ^ v4909)
   t32 = (v4938 * v4887)
   t33 = (v4945 ^ v4788)
   t34 = (v4956 ^ v4949)
   t35 = (v4958 | v4880)
   t36 = concat(0x0, ((v5006 == 1) ? 0x1 : 0x0))
   t37 = (v4699 ^ v5010)
   t38 = (v5012 * v5010)
   t39 = (v5023 >> 0x3c)
   t40 = (v5032 >> 0x20)
   t41 = (v5034 >> (zext<64>(extract<7:0>(v5025)) & 0x3f))
   t42 = (v5041 ^ v5019)
   t43 = (v5143 * v5010)
   t44 = (v5150 ^ v4788)
   t45 = concat(0x0, ((v5176 == 1) ? 0x1 : 0x0))
   t46 = (v5184 ^ v5182)
   t47 = (v5186 * v5182)
   t48 = (v5197 >> 0x3c)
   t49 = (v5206 >> 0x20)
   t50 = (v5208 >> (zext<64>(extract<7:0>(v5199)) & 0x3f))
   t51 = zext<?>(v5222)
   t52 = (v5215 ^ v5193)
   t53 = (v5243 * v5182)
   t54 = (v5256 ^ v5254)
   t55 = (v5258 * v5254)
   t56 = (v5269 >> 0x3c)
   t57 = (v5278 >> 0x20)
   t58 = (v5280 >> (zext<64>(extract<7:0>(v5271)) & 0x3f))
   t59 = (v5287 ^ v5265)
   t60 = (v5294 * v5254)
   t61 = (v5250 ^ v5301)
   t62 = (v5312 ^ v5305)
   t63 = (v5323 ^ v5321)
   t64 = (v5325 * v5321)
   t65 = (v5336 >> 0x3c)
   t66 = (v5345 >> 0x20)
   t67 = (v5347 >> (zext<64>(extract<7:0>(v5338)) & 0x3f))
   t68 = (v5354 ^ v5332)
   t69 = (v5361 * v5321)
   t70 = (v5368 ^ v5301)
   t71 = (v5381 ^ v5379)
   t72 = (v5383 * v5379)
   t73 = (v5394 >> 0x3c)
   t74 = (v5403 >> 0x20)
   t75 = (v5405 >> (zext<64>(extract<7:0>(v5396)) & 0x3f))
   t76 = (v5419 ^ v5372)
   t77 = (v5421 | v5314)
   t78 = (v5412 ^ v5390)
   t79 = (v5435 * v5379)
   t80 = (v5442 ^ v5301)
   t81 = (v5453 ^ v5446)
   t82 = (v4812 * v5230)
   t83 = (v5501 - v5462)
   t84 = (v5455 | v5428)
   t85 = concat(0x0, ((v5520 == 1) ? 0x1 : 0x0))
   t86 = (v5552 ^ v5550)
   t87 = (v5554 * v5550)
   t88 = (v5565 >> 0x3c)
   t89 = (v5574 >> 0x20)
   t90 = (v5576 >> (zext<64>(extract<7:0>(v5567)) & 0x3f))
   t91 = (v5583 ^ v5561)
   t92 = (v5590 * v5550)
   t93 = (v5597 ^ v5301)
   t94 = (v5627 - v5619)
   t95 = (v5637 + v5629)
   t96 = (v5859 - v5693)
   t97 = (v6068 - v5693)
   t98 = (v6091 + v6083)
   t99 = (v6103 ^ v6101)
  t100 = (v6105 * v6101)
  t101 = (v6116 >> 0x3c)
  t102 = (v6125 >> 0x20)
  t103 = (v6127 >> (zext<64>(extract<7:0>(v6118)) & 0x3f))
  t104 = (v6134 ^ v6112)
  t105 = (v6150 ^ v6148)
  t106 = (v6152 * v6148)
  t107 = (v6163 >> 0x3c)
  t108 = (v6172 >> 0x20)
  t109 = (v6174 >> (zext<64>(extract<7:0>(v6165)) & 0x3f))
  t110 = (v6141 * v6101)
  t111 = (v6181 ^ v6159)
  t112 = (v6192 * v6148)
  t113 = (v6199 ^ v6188)
  t114 = (v6212 ^ v6210)
  t115 = (v6214 * v6210)
  t116 = (v6225 >> 0x3c)
  t117 = (v6234 >> 0x20)
  t118 = (v6236 >> (zext<64>(extract<7:0>(v6227)) & 0x3f))
  t119 = (v6250 ^ v6203)
  t120 = (v6243 ^ v6221)
  t121 = (v6259 * v6210)
  t122 = (v6266 ^ v6188)
  t123 = (v6277 ^ v6270)
  t124 = (v6279 | v6252)
  t125 = (v6295 ^ v6293)
  t126 = (v6297 * v6293)
  t127 = (v6308 >> 0x3c)
  t128 = (v6317 >> 0x20)
  t129 = (v6319 >> (zext<64>(extract<7:0>(v6310)) & 0x3f))
  t130 = (v6326 ^ v6304)
  t131 = (v6333 * v6293)
  t132 = (v6340 ^ v6188)
  t133 = (v6351 ^ v6344)
  t134 = (v6385 - v6377)
  t135 = (v6353 | v6286)
  t136 = concat(0x0, ((v6424 == 1) ? 0x1 : 0x0))
  t137 = (v5087 ^ v6428)
  t138 = (v6430 * v6428)
  t139 = (v6441 >> 0x3c)
  t140 = (v6450 >> 0x20)
  t141 = (v6452 >> (zext<64>(extract<7:0>(v6443)) & 0x3f))
  t142 = (v6459 ^ v6437)
  t143 = (v6473 * v6428)
  t144 = (v6480 ^ v6188)
  t145 = (v6484 - v5693)
  t146 = (v6523 + v6515)
  t147 = (v6377 + v5048)
  t148 = (v6549 + v6541)
  t149 = (v6614 - v6612)
  t150 = (v6616 * v6633)
  t151 = (v6651 + v6612)
  t152 = (v6674 - v6655)
  t153 = (v6604 + v6676)
  t154 = zext<?>(v6736)
  t155 = zext<?>(v6739)
  t156 = zext<?>(v6747)
  t157 = zext<?>(v6758)
  t158 = zext<?>(v6763)
  t159 = zext<?>(v6771)
  t160 = zext<?>(v6780)
  t161 = zext<?>(v6783)
  t162 = zext<?>(v6792)
  t163 = (v6800 >> 0x19)
  t164 = (v6809 >> 0x18)
  t165 = zext<?>(v6818)
  t166 = concat(0x0, ((v6835 == 1) ? 0x1 : 0x0))
  t167 = concat(0x0, (((~(v6852) & ~(v6856)) == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v6860)
  t169 = zext<?>(v6871)
  t170 = zext<?>(v6876)
  t171 = zext<?>(v6884)
  t172 = zext<?>(v6893)
  t173 = zext<?>(v6904)
  t174 = (v6894 << 0x19)
  t175 = (v6912 | v6793)
  t176 = (v6926 >> 0x32)
  t177 = (v6935 >> 0x31)
  t178 = zext<?>(v6944)
  t179 = concat(0x0, ((v6961 == 1) ? 0x1 : 0x0))
  t180 = concat(0x0, ((v6981 == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v6985)
  t182 = zext<?>(v6993)
  t183 = zext<?>(v7001)
  t184 = zext<?>(v7010)
  t185 = concat(0x0, ((v7031 == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v7035)
  t187 = concat(0x0, (((~(v7052) & ~(v7056)) == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v7060)
  t189 = zext<?>(v7068)
  t190 = zext<?>(v7076)
  t191 = zext<?>(v7085)
  t192 = (v7094 & v6919)
  t193 = zext<?>(v7103)
  t194 = (v7104 << 0x32)
  t195 = (v7096 | v7112)
  t196 = (v7126 - v7128)
  t197 = zext<?>(v7181)
  t198 = zext<?>(v7184)
  t199 = (v7192 >> 0x17)
  t200 = zext<?>(v7203)
  t201 = zext<?>(v7206)
  t202 = zext<?>(v7214)
  t203 = zext<?>(v7219)
  t204 = concat(0x0, ((v7240 == 0) ? 0x1 : 0x0))
  t205 = concat(0x0, (((~(v7253) & ~(v7257)) == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v7261)
  t207 = zext<?>(v7270)
  t208 = zext<?>(v7275)
  t209 = zext<?>(v7284)
  t210 = (v7293 << 0x17)
  t211 = zext<?>(v7302)
  t212 = zext<?>(v7305)
  t213 = (v7306 | v7295)
  t214 = zext<?>(v7322)
  t215 = zext<?>(v7332)
  t216 = concat(0x0, ((v7362 == 1) ? 0x1 : 0x0))
  t217 = concat(0x0, ((v7375 == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v7381)
  t219 = zext<?>(v7389)
  t220 = concat(0x0, (((~(v7408) & ~(v7412)) == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v7416)
  t222 = zext<?>(v7425)
  t223 = concat(0x0, ((v7446 == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v7450)
  t225 = zext<?>(v7458)
  t226 = zext<?>(v7468)
  t227 = (v7469 << 0x2e)
  t228 = (v7313 & v7495)
  t229 = (v7497 | v7488)
  t230 = (v7511 * v7504)
  t231 = (v7517 * v7504)
  t232 = concat(extract<63:8>(v7397), 0x2)
  t233 = zext<?>(v7525)
  t234 = concat(extract<63:8>(v7526), 0x3)
  t235 = concat(extract<63:8>(v7459), ((v5520 == 0) ? 0x1 : 0x0))
  t236 = concat(extract<63:8>(v7459), (((v5520 == 0) ? 0x1 : 0x0) | 0x1))
  t237 = concat(extract<63:8>(v7459), ((((v5520 == 0) ? 0x1 : 0x0) | 0x1) & 0x3))
  t238 = (v7553 + v7519)
  t239 = zext<?>(v7564)
  t240 = (v7569 * v7555)
  t241 = (v7519 + v7119)
  t242 = (v7513 + v7576)
  t243 = (v7580 - v7576)
  t244 = (v7631 * v6633)
  t245 = (v7629 + v7639)
  t246 = (v7670 - v7639)
  t247 = (v7654 - v7639)
  t248 = (v7708 + v7700)
  t249 = (v7741 * v7743)
  t250 = (v7783 - v7774)
  t251 = (v7793 + v7785)
  t252 = concat(extract<63:8>(v7119), 0x1)
  t253 = concat(extract<63:8>(v7397), 0x3)
  t254 = (v7864 + v7858)
  t255 = (v7891 * v7893)
  t256 = (v7922 - v7924)
  t257 = -(v7924)
  t258 = zext<?>(v8057)
  t259 = zext<?>(v8060)
  t260 = zext<?>(v8070)
  t261 = zext<?>(v8073)
  t262 = zext<?>(v8081)
  t263 = zext<?>(v8084)
  t264 = zext<?>(v8092)
  t265 = zext<?>(v8097)
  t266 = zext<?>(v8105)
  t267 = zext<?>(v8118)
  t268 = zext<?>(v8128)
  t269 = zext<?>(v8136)
  t270 = zext<?>(v8144)
  t271 = zext<?>(v8154)
  t272 = zext<?>(v8164)
  t273 = zext<?>(v8174)
  t274 = zext<?>(v8182)
  t275 = zext<?>(v8192)
  t276 = zext<?>(v8200)
  t277 = zext<?>(v8208)
  t278 = zext<?>(v8211)
  t279 = zext<?>(v8219)
  t280 = zext<?>(v8229)
  t281 = zext<?>(v8237)
  t282 = zext<?>(v8245)
  t283 = zext<?>(v8255)
  t284 = zext<?>(v8263)
  t285 = zext<?>(v8274)
  t286 = zext<?>(v8297)
  t287 = zext<?>(v8308)
  t288 = zext<?>(v8325)
  t289 = zext<?>(v8333)
  t290 = zext<?>(v8341)
  t291 = zext<?>(v8349)
  t292 = zext<?>(v8357)
  t293 = zext<?>(v8365)
  t294 = zext<?>(v8381)
  t295 = zext<?>(v8390)
  t296 = zext<?>(v8405)
  t297 = zext<?>(v8413)
  t298 = zext<?>(v8423)
  t299 = zext<?>(v8435)
  t300 = zext<?>(v8446)
  t301 = zext<?>(v8600)
  t302 = concat(0x0, ((v8675 == 1) ? 0x1 : 0x0))
  t303 = zext<?>(v8694)
  t304 = concat(0x0, (((~(v8711) & ~(v8715)) == 1) ? 0x1 : 0x0))
  t305 = zext<?>(v8730)
  t306 = zext<?>(v8742)
  t307 = concat(0x0, (((~(v8759) & ~(v8763)) == 1) ? 0x1 : 0x0))
  t308 = zext<?>(v8775)
  t309 = zext<?>(v8786)
  t310 = concat(0x0, (((~(v8805) & ~(v8809)) == 1) ? 0x1 : 0x0))
  t311 = zext<?>(v8821)
  t312 = zext<?>(v8832)
  t313 = zext<?>(v8842)
  t314 = zext<?>(v8845)
  t315 = zext<?>(v8853)
  t316 = zext<?>(v8856)
  t317 = zext<?>(v8864)
  t318 = zext<?>(v8872)
  t319 = zext<?>(v8875)
  t320 = zext<?>(v8883)
  t321 = zext<?>(v8892)
  t322 = zext<?>(v8901)
  t323 = zext<?>(v8909)
  t324 = zext<?>(v8919)
  t325 = zext<?>(v8927)
  t326 = zext<?>(v8935)
  t327 = zext<?>(v8944)
  t328 = zext<?>(v8955)
  t329 = zext<?>(v8963)
  t330 = zext<?>(v8971)
  t331 = zext<?>(v8982)
  t332 = zext<?>(v8993)
  t333 = zext<?>(v8996)
  t334 = (v8997 << 0x17)
  t335 = (v8671 | v9007)
  t336 = zext<?>(v9032)
  t337 = zext<?>(v9042)
  t338 = zext<?>(v9050)
  t339 = zext<?>(v9058)
  t340 = zext<?>(v9061)
  t341 = zext<?>(v9069)
  t342 = zext<?>(v9285)
  t343 = concat(0x0, ((v9306 == 1) ? 0x1 : 0x0))
  t344 = zext<?>(v9310)
  t345 = zext<?>(v9318)
  t346 = zext<?>(v9329)
  t347 = concat(0x0, (((~(v9346) & ~(v9350)) == 1) ? 0x1 : 0x0))
  t348 = zext<?>(v9371)
  t349 = concat(0x0, ((v9388 == 1) ? 0x1 : 0x0))
  t350 = concat(0x0, ((v9409 == 1) ? 0x1 : 0x0))
  t351 = zext<?>(v9519)
  t352 = zext<?>(v9527)
  t353 = zext<?>(v9575)
  t354 = zext<?>(v9584)
  t355 = zext<?>(v9587)
  t356 = (v9598 & v9596)
  t357 = (v9588 << 0x2e)
  t358 = (v9600 | v9607)
  t359 = (v9634 - v9632)
  t360 = (v9644 + v9636)
  t361 = (v9699 * v9701)
  t362 = (v9707 + v9703)
  t363 = (v9729 + v9721)
  t364 = (v9751 + v9743)
  t365 = (v9773 + v9765)
  t366 = (v9795 + v9787)
  t367 = (v9701 * v9809)
  t368 = (v9815 + v9809)
  t369 = (v9811 + v9632)
  t370 = (v9891 + v9883)
  t371 = (v9893 + v9413)
  t372 = extract<63:56>(v2048)
  t373 = extract<55:48>(v2048)
  t374 = extract<47:40>(v2048)
  t375 = extract<39:32>(v2048)
  t376 = extract<31:24>(v2048)
  t377 = extract<23:16>(v2048)
  t378 = extract<15:8>(v2048)
  t379 = extract<63:56>(v2050)
  t380 = extract<55:48>(v2050)
  t381 = extract<47:40>(v2050)
  t382 = extract<39:32>(v2050)
  t383 = extract<31:24>(v2050)
  t384 = extract<23:16>(v2050)
  t385 = extract<15:8>(v2050)
  t386 = extract<63:56>(v2054)
  t387 = extract<55:48>(v2054)
  t388 = extract<47:40>(v2054)
  t389 = extract<39:32>(v2054)
  t390 = extract<31:24>(v2054)
  t391 = extract<23:16>(v2054)
  t392 = extract<15:8>(v2054)
  t393 = extract<63:56>(v2058)
  t394 = extract<55:48>(v2058)
  t395 = extract<47:40>(v2058)
  t396 = extract<39:32>(v2058)
  t397 = extract<31:24>(v2058)
  t398 = extract<23:16>(v2058)
  t399 = extract<15:8>(v2058)
  t400 = extract<63:56>(v2056)
  t401 = extract<55:48>(v2056)
  t402 = extract<47:40>(v2056)
  t403 = extract<39:32>(v2056)
  t404 = extract<31:24>(v2056)
  t405 = extract<23:16>(v2056)
  t406 = extract<15:8>(v2056)
  t407 = extract<63:56>(v2051)
  t408 = extract<55:48>(v2051)
  t409 = extract<47:40>(v2051)
  t410 = extract<39:32>(v2051)
  t411 = extract<31:24>(v2051)
  t412 = extract<23:16>(v2051)
  t413 = extract<15:8>(v2051)
  t414 = extract<63:56>(v2053)
  t415 = extract<55:48>(v2053)
  t416 = extract<47:40>(v2053)
  t417 = extract<39:32>(v2053)
  t418 = extract<31:24>(v2053)
  t419 = extract<23:16>(v2053)
  t420 = extract<15:8>(v2053)
  t421 = extract<63:56>(v2055)
  t422 = extract<55:48>(v2055)
  t423 = extract<47:40>(v2055)
  t424 = extract<39:32>(v2055)
  t425 = extract<31:24>(v2055)
  t426 = extract<23:16>(v2055)
  t427 = extract<15:8>(v2055)
  t428 = extract<63:56>(v2057)
  t429 = extract<55:48>(v2057)
  t430 = extract<47:40>(v2057)
  t431 = extract<39:32>(v2057)
  t432 = extract<31:24>(v2057)
  t433 = extract<23:16>(v2057)
  t434 = extract<15:8>(v2057)
  t435 = extract<63:56>(v2403)
  t436 = extract<55:48>(v2403)
  t437 = extract<47:40>(v2403)
  t438 = extract<39:32>(v2403)
  t439 = extract<31:24>(v2403)
  t440 = extract<23:16>(v2403)
  t441 = extract<15:8>(v2403)
  t442 = extract<63:56>(v2059)
  t443 = extract<55:48>(v2059)
  t444 = extract<47:40>(v2059)
  t445 = extract<39:32>(v2059)
  t446 = extract<31:24>(v2059)
  t447 = extract<23:16>(v2059)
  t448 = extract<15:8>(v2059)
  t449 = extract<63:56>(v2049)
  t450 = extract<55:48>(v2049)
  t451 = extract<47:40>(v2049)
  t452 = extract<39:32>(v2049)
  t453 = extract<31:24>(v2049)
  t454 = extract<23:16>(v2049)
  t455 = extract<15:8>(v2049)
  t456 = extract<63:56>(v4699)
  t457 = extract<55:48>(v4699)
  t458 = extract<47:40>(v4699)
  t459 = extract<39:32>(v4699)
  t460 = extract<31:24>(v4699)
  t461 = extract<23:16>(v4699)
  t462 = extract<15:8>(v4699)
  t463 = extract<63:56>(v5061)
  t464 = extract<55:48>(v5061)
  t465 = extract<47:40>(v5061)
  t466 = extract<39:32>(v5061)
  t467 = extract<31:24>(v5061)
  t468 = extract<23:16>(v5061)
  t469 = extract<15:8>(v5061)
  t470 = extract<63:56>(v5074)
  t471 = extract<55:48>(v5074)
  t472 = extract<47:40>(v5074)
  t473 = extract<39:32>(v5074)
  t474 = extract<31:24>(v5074)
  t475 = extract<23:16>(v5074)
  t476 = extract<15:8>(v5074)
  t477 = extract<63:56>(v5089)
  t478 = extract<55:48>(v5089)
  t479 = extract<47:40>(v5089)
  t480 = extract<39:32>(v5089)
  t481 = extract<31:24>(v5089)
  t482 = extract<23:16>(v5089)
  t483 = extract<15:8>(v5089)
  t484 = extract<63:56>(v5102)
  t485 = extract<55:48>(v5102)
  t486 = extract<47:40>(v5102)
  t487 = extract<39:32>(v5102)
  t488 = extract<31:24>(v5102)
  t489 = extract<23:16>(v5102)
  t490 = extract<15:8>(v5102)
  t491 = extract<63:56>(v5115)
  t492 = extract<55:48>(v5115)
  t493 = extract<47:40>(v5115)
  t494 = extract<39:32>(v5115)
  t495 = extract<31:24>(v5115)
  t496 = extract<23:16>(v5115)
  t497 = extract<15:8>(v5115)
  t498 = (v5154 - v5161)
  t499 = (extract<31:0>(v5180) & extract<31:0>(v5008))
  t500 = extract<63:56>(v5223)
  t501 = extract<55:48>(v5223)
  t502 = extract<47:40>(v5223)
  t503 = extract<39:32>(v5223)
  t504 = extract<31:24>(v5222)
  t505 = extract<23:16>(v5222)
  t506 = extract<15:8>(v5222)
  t507 = extract<63:56>(v5601)
  t508 = extract<55:48>(v5601)
  t509 = extract<47:40>(v5601)
  t510 = extract<39:32>(v5601)
  t511 = extract<31:24>(v5601)
  t512 = extract<23:16>(v5601)
  t513 = extract<15:8>(v5601)
  t514 = extract<63:56>(v6574)
  t515 = extract<55:48>(v6574)
  t516 = extract<47:40>(v6574)
  t517 = extract<39:32>(v6574)
  t518 = extract<31:24>(v6574)
  t519 = extract<23:16>(v6574)
  t520 = extract<15:8>(v6574)
  t521 = extract<63:56>(v6633)
  t522 = extract<55:48>(v6633)
  t523 = extract<47:40>(v6633)
  t524 = extract<39:32>(v6633)
  t525 = extract<63:56>(v6655)
  t526 = extract<55:48>(v6655)
  t527 = extract<47:40>(v6655)
  t528 = extract<39:32>(v6655)
  t529 = extract<31:24>(v6655)
  t530 = extract<23:16>(v6655)
  t531 = extract<15:8>(v6655)
  t532 = extract<31:0>(v6734)
  t533 = (v6736 & 0x862442)
  t534 = (v6739 + v6739)
  t535 = extract<31:0>((v6734 + v6756))
  t536 = (v6758 & 0x1ffffff)
  t537 = -(v6747)
  t538 = extract<31:0>((v6734 + v6772))
  t539 = (v6780 + 0x1862442)
  t540 = (v6783 & 0x1ffffff)
  t541 = (extract<31:0>(v6811) & 0x19252d7)
  t542 = (v6763 - 0x1862442)
  t543 = (v6792 - v6763)
  t544 = (extract<31:0>(v6802) + extract<31:0>(v6841))
  t545 = extract<31:0>((v6861 + v6869))
  t546 = (v6871 & 0x1ffffff)
  t547 = (v6871 - v6818)
  t548 = (v6884 - extract<31:0>(v6858))
  t549 = (v6893 & 0x1ffffff)
  t550 = (extract<31:0>(v6937) & 0x24d4)
  t551 = (v6876 - 0xc9296b)
  t552 = (v6860 & 0x1ffffff)
  t553 = (extract<31:0>(v6983) & extract<31:0>(v6841))
  t554 = (v6985 | extract<31:0>(v6967))
  t555 = (v6818 + extract<31:0>(v6858))
  t556 = -(v7001)
  t557 = (v7010 & 0x1ffffff)
  t558 = (extract<31:0>(v7033) & extract<31:0>(v6858))
  t559 = (v6904 - v6876)
  t560 = (extract<31:0>(v7058) | v7035)
  t561 = (v7060 | v6944)
  t562 = (v6993 + extract<31:0>(v6928))
  t563 = (v7076 - v7068)
  t564 = (v7085 + 0x326a)
  t565 = extract<63:56>(v7160)
  t566 = extract<55:48>(v7160)
  t567 = extract<47:40>(v7160)
  t568 = extract<39:32>(v7160)
  t569 = extract<31:24>(v7160)
  t570 = extract<23:16>(v7160)
  t571 = extract<15:8>(v7160)
  t572 = (v7181 & 0x7fffff)
  t573 = extract<31:0>(v7194)
  t574 = (v7203 | 0x1fff)
  t575 = extract<31:0>((0xffffffffffffffff + v6734))
  t576 = (v7214 & 0x7fffff)
  t577 = (v7219 - 0x7fffff)
  t578 = (v7184 - v7219)
  t579 = (extract<31:0>(v7194) + extract<31:0>(v7242))
  t580 = extract<31:0>((v7262 + v7201))
  t581 = (v7270 - v7206)
  t582 = (v7275 - extract<31:0>(v7259))
  t583 = extract<31:0>(v7217)
  t584 = (v7302 & 0x7fffff)
  t585 = (v7270 & 0x7fffff)
  t586 = (v7284 & 0x7fffff)
  t587 = extract<63:56>(v7333)
  t588 = extract<55:48>(v7333)
  t589 = extract<47:40>(v7333)
  t590 = extract<39:32>(v7333)
  t591 = extract<31:24>(v7332)
  t592 = extract<23:16>(v7332)
  t593 = extract<15:8>(v7332)
  t594 = (v7322 - 0x1fff)
  t595 = (v7261 & 0x7fffff)
  t596 = (extract<31:0>(v7379) & extract<31:0>(v7242))
  t597 = (v7381 | extract<31:0>(v7368))
  t598 = (v7332 - v7322)
  t599 = (v7206 + extract<31:0>(v7259))
  t600 = -(v7416)
  t601 = (v7425 & 0x7fe001)
  t602 = (extract<31:0>(v7448) & extract<31:0>(v7259))
  t603 = (v7450 | extract<31:0>(v7414))
  t604 = (v7389 - v7458)
  t605 = extract<63:56>(v7469)
  t606 = extract<55:48>(v7469)
  t607 = extract<47:40>(v7469)
  t608 = extract<39:32>(v7469)
  t609 = extract<31:24>(v7468)
  t610 = extract<23:16>(v7468)
  t611 = extract<15:8>(v7468)
  t612 = extract<31:0>(v7523)
  t613 = ((((v5520 == 0) ? 0x1 : 0x0) | 0x1) & 0x3)
  t614 = zext<?>(v7563)
  t615 = extract<63:56>(v7608)
  t616 = extract<55:48>(v7608)
  t617 = extract<47:40>(v7608)
  t618 = extract<39:32>(v7608)
  t619 = extract<31:24>(v7608)
  t620 = extract<23:16>(v7608)
  t621 = extract<15:8>(v7608)
  t622 = extract<63:56>(v7722)
  t623 = extract<55:48>(v7722)
  t624 = extract<47:40>(v7722)
  t625 = extract<39:32>(v7722)
  t626 = extract<31:24>(v7722)
  t627 = extract<23:16>(v7722)
  t628 = extract<15:8>(v7722)
  t629 = extract<63:56>(v7753)
  t630 = extract<55:48>(v7753)
  t631 = extract<47:40>(v7753)
  t632 = extract<39:32>(v7753)
  t633 = extract<31:24>(v7753)
  t634 = extract<23:16>(v7753)
  t635 = extract<15:8>(v7753)
  t636 = extract<63:56>(v7872)
  t637 = extract<55:48>(v7872)
  t638 = extract<47:40>(v7872)
  t639 = extract<39:32>(v7872)
  t640 = extract<31:24>(v7872)
  t641 = extract<23:16>(v7872)
  t642 = extract<15:8>(v7872)
  t643 = extract<63:56>(v7903)
  t644 = extract<55:48>(v7903)
  t645 = extract<47:40>(v7903)
  t646 = extract<39:32>(v7903)
  t647 = extract<31:24>(v7903)
  t648 = extract<23:16>(v7903)
  t649 = extract<15:8>(v7903)
  t650 = extract<63:56>(v7968)
  t651 = extract<55:48>(v7968)
  t652 = extract<47:40>(v7968)
  t653 = extract<39:32>(v7968)
  t654 = extract<31:24>(v7968)
  t655 = extract<23:16>(v7968)
  t656 = extract<15:8>(v7968)
  t657 = extract<31:0>(v8055)
  t658 = (v8057 & 0x3ff800)
  t659 = (v8070 & 0x7ff)
  t660 = extract<31:0>((v8074 + (v8074 * 0x2)))
  t661 = (v8060 >> 0xb)
  t662 = extract<31:0>((v8085 + (v8085 * 0x2)))
  t663 = (v8092 << 0xb)
  t664 = (v8097 + v8081)
  t665 = (v8105 & 0x3fffff)
  t666 = (v8105 & 0x7ff)
  t667 = (v8128 << 0x4)
  t668 = (v8105 << 0x4)
  t669 = (v8144 & 0x3f8000)
  t670 = (v8154 | v8136)
  t671 = (v8118 >> 0x12)
  t672 = (v8092 >> 0xb)
  t673 = (extract<31:0>(v8190) >> 0x16)
  t674 = (v8192 & 0x1)
  t675 = extract<31:0>((v8201 + (v7285 * 0x2)))
  t676 = (v8208 & 0x7ff)
  t677 = extract<31:0>((v8212 + (v8212 * 0x2)))
  t678 = extract<31:24>((v8212 + (v8212 * 0x2)))
  t679 = extract<23:16>((v8212 + (v8212 * 0x2)))
  t680 = extract<15:8>((v8212 + (v8212 * 0x2)))
  t681 = (v7284 >> 0xa)
  t682 = (v8229 & 0x7ff)
  t683 = extract<31:0>((v8238 + (v8238 * 0x2)))
  t684 = extract<31:24>((v8238 + (v8238 * 0x2)))
  t685 = extract<23:16>((v8238 + (v8238 * 0x2)))
  t686 = extract<15:8>((v8238 + (v8238 * 0x2)))
  t687 = extract<7:0>((v8238 + (v8238 * 0x2)))
  t688 = (v8245 << 0xb)
  t689 = (v8255 + v8219)
  t690 = (v8263 & 0x3fffff)
  t691 = extract<31:24>(v8274)
  t692 = extract<23:16>(v8274)
  t693 = extract<15:8>(v8274)
  t694 = (v8118 - v8081)
  t695 = ((v8263 + v8182) + zext<?>(v8291))
  t696 = (v8297 & 0x3fffff)
  t697 = extract<31:24>(v8308)
  t698 = extract<23:16>(v8308)
  t699 = extract<15:8>(v8308)
  t700 = (v8297 & 0x7ff)
  t701 = (v8325 << 0x4)
  t702 = (v8297 << 0x4)
  t703 = (v8341 & 0x3f8000)
  t704 = (v8349 | v8333)
  t705 = (v8174 | v8357)
  t706 = (v8164 - v8136)
  t707 = (v8365 + zext<?>(v8375))
  t708 = (0x3fffff & v8381)
  t709 = extract<31:24>(v8390)
  t710 = extract<23:16>(v8390)
  t711 = extract<15:8>(v8390)
  t712 = (v8381 << 0x16)
  t713 = (v8405 | v8164)
  t714 = (v8413 & 0x7ffff0)
  t715 = (v8413 + 0x18d524)
  t716 = (v8435 & 0x7fffff)
  t717 = extract<63:56>(v8447)
  t718 = extract<55:48>(v8447)
  t719 = extract<47:40>(v8447)
  t720 = extract<39:32>(v8447)
  t721 = extract<31:24>(v8446)
  t722 = extract<23:16>(v8446)
  t723 = extract<15:8>(v8446)
  t724 = (v8413 + 0x724942)
  t725 = (v8446 - 0x268be2)
  t726 = (v8600 & 0x7fffff)
  t727 = (v8423 - v8694)
  t728 = (((~(v8711) & ~(v8715)) == 1) ? 0x1 : 0x0)
  t729 = extract<31:0>(v8717)
  t730 = (v8390 >> 0x1)
  t731 = (v8308 >> 0x12)
  t732 = (v8357 - v8390)
  t733 = (v8357 - v8333)
  t734 = ((extract<31:0>(v8765) + v8742) + zext<?>(v8769))
  t735 = (v8245 >> 0xb)
  t736 = (v8219 - v8274)
  t737 = (v8308 - v8274)
  t738 = ((extract<31:0>(v8811) + v8786) + zext<?>(v8815))
  t739 = (v7332 >> 0x15)
  t740 = extract<31:0>((v8833 + (v8840 * 0x4)))
  t741 = (v8842 & 0x7ff)
  t742 = extract<31:0>((v8846 + (v8846 * 0x2)))
  t743 = (v7468 >> 0x9)
  t744 = (v8856 & 0x1ff)
  t745 = extract<31:0>((v8865 + (v8865 * 0x2)))
  t746 = (v8872 << 0xb)
  t747 = (v8875 + v8853)
  t748 = (v8883 + v8821)
  t749 = (0x7ff & v8892)
  t750 = (v8892 << 0x4)
  t751 = (v8909 & 0x3f8000)
  t752 = (v8901 << 0x4)
  t753 = (v8919 + v8927)
  t754 = (v8935 + v8775)
  t755 = (v8944 << 0x15)
  t756 = (v8955 | v8730)
  t757 = (v8971 + v8963)
  t758 = extract<31:0>((v8991 + v8983))
  t759 = (v8993 + 0x1e45b0)
  t760 = extract<63:56>(v9014)
  t761 = extract<55:48>(v9014)
  t762 = extract<47:40>(v9014)
  t763 = extract<39:32>(v9014)
  t764 = extract<31:24>(v9014)
  t765 = extract<23:16>(v9014)
  t766 = extract<15:8>(v9014)
  t767 = (v8944 & 0x3ffffc)
  t768 = (v8971 & 0x7fffff)
  t769 = (v8963 & 0x7fffff)
  t770 = extract<31:0>((v8983 + v8991))
  t771 = (v9058 & 0x7fffff)
  t772 = (v8996 & 0x7fffff)
  t773 = (v9032 >> 0x2)
  t774 = (v9042 - 0x578fc7)
  t775 = (extract<31:0>(v9308) & extract<31:0>(v8717))
  t776 = (v8982 + 0x287039)
  t777 = (v9318 & 0x7fffff)
  t778 = (v9050 - v9329)
  t779 = (extract<31:0>(v9352) | v9310)
  t780 = (v9069 - 0x75d577)
  t781 = (v9061 - 0x578fc7)
  t782 = extract<63:56>(v9413)
  t783 = extract<55:48>(v9413)
  t784 = extract<47:40>(v9413)
  t785 = extract<39:32>(v9413)
  t786 = extract<31:24>(v9413)
  t787 = extract<23:16>(v9413)
  t788 = extract<15:8>(v9413)
  t789 = extract<63:56>(v9426)
  t790 = extract<55:48>(v9426)
  t791 = extract<47:40>(v9426)
  t792 = extract<39:32>(v9426)
  t793 = extract<31:24>(v9426)
  t794 = extract<23:16>(v9426)
  t795 = extract<15:8>(v9426)
  t796 = extract<63:56>(v9439)
  t797 = extract<55:48>(v9439)
  t798 = extract<47:40>(v9439)
  t799 = extract<39:32>(v9439)
  t800 = extract<31:24>(v9439)
  t801 = extract<23:16>(v9439)
  t802 = extract<15:8>(v9439)
  t803 = extract<63:56>(v9452)
  t804 = extract<55:48>(v9452)
  t805 = extract<47:40>(v9452)
  t806 = extract<39:32>(v9452)
  t807 = extract<31:24>(v9452)
  t808 = extract<23:16>(v9452)
  t809 = extract<15:8>(v9452)
  t810 = extract<63:56>(v9465)
  t811 = extract<55:48>(v9465)
  t812 = extract<47:40>(v9465)
  t813 = extract<39:32>(v9465)
  t814 = extract<31:24>(v9465)
  t815 = extract<23:16>(v9465)
  t816 = extract<15:8>(v9465)
  t817 = extract<63:56>(v9478)
  t818 = extract<55:48>(v9478)
  t819 = extract<47:40>(v9478)
  t820 = extract<39:32>(v9478)
  t821 = extract<31:24>(v9478)
  t822 = extract<23:16>(v9478)
  t823 = extract<15:8>(v9478)
  t824 = extract<63:56>(v9491)
  t825 = extract<55:48>(v9491)
  t826 = extract<47:40>(v9491)
  t827 = extract<39:32>(v9491)
  t828 = extract<31:24>(v9491)
  t829 = extract<23:16>(v9491)
  t830 = extract<15:8>(v9491)
  t831 = extract<63:56>(v9504)
  t832 = extract<55:48>(v9504)
  t833 = extract<47:40>(v9504)
  t834 = extract<39:32>(v9504)
  t835 = extract<31:24>(v9504)
  t836 = extract<23:16>(v9504)
  t837 = extract<15:8>(v9504)
  t838 = (extract<31:0>(v9517) & concat(v8688, v8689, v8690, v8691))
  t839 = (v9519 | extract<31:0>(v9394))
  t840 = (v9285 + v9371)
  t841 = extract<31:0>((v9528 + v9576))
  t842 = (v9584 + 0xd149)
  t843 = extract<63:56>(v9614)
  t844 = extract<55:48>(v9614)
  t845 = extract<47:40>(v9614)
  t846 = extract<39:32>(v9614)
  t847 = extract<31:24>(v9614)
  t848 = extract<23:16>(v9614)
  t849 = extract<15:8>(v9614)
  t850 = extract<7:0>(v9969)
  t851 = (0x2 * extract<7:0>(v9969))
  t852 = (0x3 * extract<7:0>(v9969))
  t853 = (0x4 * extract<7:0>(v9969))
  t854 = (0x5 * extract<7:0>(v9969))
  t855 = (0x6 * extract<7:0>(v9969))
  t856 = (0x7 * extract<7:0>(v9969))
  t857 = (0x8 * extract<7:0>(v9969))
  t858 = (0x9 * extract<7:0>(v9969))
  t859 = (0xa * extract<7:0>(v9969))
  t860 = (0xb * extract<7:0>(v9969))
  t861 = (0xc * extract<7:0>(v9969))
  t862 = (0xd * extract<7:0>(v9969))
  t863 = (0xe * extract<7:0>(v9969))
  t864 = (0xf * extract<7:0>(v9969))
  t865 = (0x10 * extract<7:0>(v9969))
  t866 = (0x11 * extract<7:0>(v9969))
  t867 = (0x12 * extract<7:0>(v9969))
  t868 = (0x13 * extract<7:0>(v9969))
  t869 = (0x14 * extract<7:0>(v9969))
  t870 = (0x15 * extract<7:0>(v9969))
  t871 = (0x16 * extract<7:0>(v9969))
  t872 = (0x17 * extract<7:0>(v9969))
  t873 = (0x18 * extract<7:0>(v9969))
  t874 = (0x19 * extract<7:0>(v9969))
  t875 = (0x1a * extract<7:0>(v9969))
  t876 = (0x1b * extract<7:0>(v9969))
  t877 = (0x1c * extract<7:0>(v9969))
  t878 = (0x1d * extract<7:0>(v9969))
  t879 = (0x1e * extract<7:0>(v9969))
  t880 = (0x1f * extract<7:0>(v9969))
  t881 = (0x20 * extract<7:0>(v9969))
  t882 = (0x21 * extract<7:0>(v9969))
  t883 = (0x22 * extract<7:0>(v9969))
  t884 = (0x23 * extract<7:0>(v9969))
  t885 = (0x24 * extract<7:0>(v9969))
  t886 = (0x25 * extract<7:0>(v9969))
  t887 = (0x26 * extract<7:0>(v9969))
  t888 = (0x27 * extract<7:0>(v9969))
  t889 = (0x28 * extract<7:0>(v9969))
  t890 = (0x29 * extract<7:0>(v9969))
  t891 = (0x2a * extract<7:0>(v9969))
  t892 = (0x2b * extract<7:0>(v9969))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141094065: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1426cfe25: mov rbp, rsp
    rbp = v2770;

    // 0x1426cfe2f: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1426cfe37: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1426cfe91: mov rcx, rax
    rcx = v2880;

    // 0x1426cfebf: mov rdi, rsi
    rdi = v2925;

    // 0x1426cfeda: sub rdx, rcx
    rdx = v2960;

    // 0x1426cfefd: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1426cff0d: sub rax, rcx
    rax = v2880;

    // 0x1426cff10: sub rax, rsi
    rax = v3022;

    // 0x1426cff1a: add r8, rcx
    r8 = v3042;

    // 0x1426cff1d: add r8, rsi
    r8 = v3050;

    // 0x1426cff20: add r8, rax
    r8 = v3058;

    // 0x1426cff33: mov rsi, rdx
    rsi = v3007;

    // 0x1426cff3a: mov r12, rdx
    r12 = v3007;

    // 0x1426cff4e: mov rax, r15
    rax = v3134;

    // 0x1426cff5c: mov rcx, r8
    rcx = v3147;

    // 0x1426cff6a: add rcx, r13
    rcx = v3160;

    // 0x1426cff6d: mov r14, rcx
    r14 = v3164;

    // 0x1426cff70: add rcx, rax
    rcx = v3140;

    // 0x1426cffad: mov rdi, rcx
    rdi = v3174;

    // 0x1426cfff8: mov r12, qword ptr [rbp - 0x18]
    r12 = v3007;

    // 0x1426cfffc: mov rax, r12
    rax = v3390;

    // 0x1426d001f: mov rax, rdx
    rax = v3191;

    // 0x1426d009c: mov rbx, r12
    rbx = v3390;

    // 0x1426d00b0: mov rax, rcx
    rax = v3699;

    // 0x1426d00be: mov r9, r14
    r9 = v3712;

    // 0x1426d00d0: add r9, rdx
    r9 = v3725;

    // 0x1426d00d3: mov r15, r9
    r15 = v3740;

    // 0x1426d00d6: add r9, rax
    r9 = v3705;

    // 0x1426d00e6: mov r11, r9
    r11 = v3750;

    // 0x1426d011a: mov rsi, r11
    rsi = v3769;

    // 0x1426d0169: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3007;

    // 0x1426d0244: btr r10, 0x3f
    r10 = v4251;

    // 0x1426d0249: mov r11, qword ptr [rbp - 0x50]
    r11 = v3656;

    // 0x1426d0250: add r10, rax
    r10 = v4366;

    // 0x1426d0261: mov r12, qword ptr [rbp - 0x38]
    r12 = v2794;

    // 0x1426d0268: mov r14, qword ptr [rbp - 0xe0]
    r14 = v2673;

    // 0x1426d026f: mov r9, qword ptr [r14 + 0xc0]
    r9 = v2390;

    // 0x1426d027d: mov rax, r8
    rax = v4408;

    // 0x1426d0283: mov rdx, rax
    rdx = v4412;

    // 0x1426d02a3: mov r13, qword ptr [rbp - 0x10]
    r13 = v2792;

    // 0x1426d02a7: mov rsi, r13
    rsi = v4449;

    // 0x1426d02b3: mov r15, qword ptr [rbp - 0x28]
    r15 = v2925;

    // 0x1426d02bd: imul rcx, rdx
    rcx = v4432;

    // 0x1426d02da: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3009;

    // 0x1426d02e2: add r10, rdi
    r10 = v4520;

    // 0x1426d0309: imul rcx, rdx
    rcx = v4572;

    // 0x1426d032b: mov rcx, r13
    rcx = v4449;

    // 0x1426d0341: mov r10, rax
    r10 = v4651;

    // 0x1426d0368: mov r13, qword ptr [r14 + 0x158]
    r13 = v2059;

    // 0x1426d0379: mov rdx, r13
    rdx = v4699;

    // 0x1426d037c: xor rdx, rax
    rdx = t1;

    // 0x1426d037f: imul rdx, rax
    rdx = t2;

    // 0x1426d0383: mov rcx, rdx
    rcx = v4712;

    // 0x1426d0386: shr rcx, 0x3c
    rcx = t3;

    // 0x1426d038a: mov r9, rdx
    r9 = v4712;

    // 0x1426d038d: shr r9, 0x20
    r9 = t4;

    // 0x1426d0391: shr r9, cl
    r9 = t5;

    // 0x1426d039e: mov rdi, r13
    rdi = v4699;

    // 0x1426d03a1: xor rdi, rsi
    rdi = t6;

    // 0x1426d03a4: imul rdi, rsi
    rdi = t7;

    // 0x1426d03a8: mov rcx, rdi
    rcx = v4752;

    // 0x1426d03ab: shr rcx, 0x3c
    rcx = t8;

    // 0x1426d03af: mov r8, rdi
    r8 = v4752;

    // 0x1426d03b2: shr r8, 0x20
    r8 = t9;

    // 0x1426d03b6: shr r8, cl
    r8 = t10;

    // 0x1426d03b9: xor r9, rdx
    r9 = t11;

    // 0x1426d03bc: imul r9, rax
    r9 = t12;

    // 0x1426d03c0: xor r8, rdi
    r8 = t13;

    // 0x1426d03c3: imul r8, rsi
    r8 = t14;

    // 0x1426d03c7: xor r8, r9
    r8 = t15;

    // 0x1426d03d4: add rdx, r8
    rdx = t16;

    // 0x1426d03e1: mov rsi, r13
    rsi = v4699;

    // 0x1426d03e4: xor rsi, rax
    rsi = t17;

    // 0x1426d03e7: imul rsi, rax
    rsi = t18;

    // 0x1426d03eb: mov rcx, rsi
    rcx = v4831;

    // 0x1426d03ee: shr rcx, 0x3c
    rcx = t19;

    // 0x1426d03f2: mov rdi, rsi
    rdi = v4831;

    // 0x1426d03f5: shr rdi, 0x20
    rdi = t20;

    // 0x1426d03f9: shr rdi, cl
    rdi = t21;

    // 0x1426d03fc: xor rdi, rsi
    rdi = t22;

    // 0x1426d03ff: imul rdi, rax
    rdi = t23;

    // 0x1426d0403: xor rdi, r9
    rdi = t24;

    // 0x1426d0410: xor rax, rdi
    rax = t25;

    // 0x1426d041d: mov rdi, r13
    rdi = v4699;

    // 0x1426d0424: xor rdi, rsi
    rdi = t26;

    // 0x1426d0427: imul rdi, rsi
    rdi = t27;

    // 0x1426d042b: mov rcx, rdi
    rcx = v4909;

    // 0x1426d042e: shr rcx, 0x3c
    rcx = t28;

    // 0x1426d0432: mov r8, rdi
    r8 = v4909;

    // 0x1426d0435: shr r8, 0x20
    r8 = t29;

    // 0x1426d0439: shr r8, cl
    r8 = t30;

    // 0x1426d043c: xor r8, rdi
    r8 = t31;

    // 0x1426d043f: imul r8, rsi
    r8 = t32;

    // 0x1426d0443: xor r8, r9
    r8 = t33;

    // 0x1426d0450: xor rcx, r8
    rcx = t34;

    // 0x1426d0453: mov r8, qword ptr [rbp - 0x30]
    r8 = v4374;

    // 0x1426d045b: add r8, r11
    r8 = v4364;

    // 0x1426d046b: or rcx, rax
    rcx = t35;

    // 0x1426d046e: sete sil
    rsi = t36;

    // 0x1426d047c: xor r13, rax
    r13 = t37;

    // 0x1426d047f: imul r13, rax
    r13 = t38;

    // 0x1426d0483: mov rcx, r13
    rcx = v5019;

    // 0x1426d0486: shr rcx, 0x3c
    rcx = t39;

    // 0x1426d048a: mov rbx, r13
    rbx = v5019;

    // 0x1426d048d: shr rbx, 0x20
    rbx = t40;

    // 0x1426d0491: shr rbx, cl
    rbx = t41;

    // 0x1426d0494: mov rdi, qword ptr [r14]
    rdi = v2710;

    // 0x1426d049b: mov rdi, qword ptr [r14 + 8]
    rdi = v2048;

    // 0x1426d04a3: mov rdi, qword ptr [r14 + 0x50]
    rdi = v2054;

    // 0x1426d04ae: mov r11, qword ptr [r14 + 0x88]
    r11 = v2058;

    // 0x1426d04b5: mov rdi, qword ptr [r14 + 0x120]
    rdi = v2057;

    // 0x1426d04c3: mov rdi, qword ptr [r14 + 0x150]
    rdi = v2403;

    // 0x1426d04d1: mov rcx, qword ptr [r14 + 0x170]
    rcx = v2049;

    // 0x1426d04e9: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3066;

    // 0x1426d04f1: xor rbx, r13
    rbx = t42;

    // 0x1426d04f4: imul rbx, rax
    rbx = t43;

    // 0x1426d04f8: xor rbx, r9
    rbx = t44;

    // 0x1426d050a: sete cl
    rcx = t45;

    // 0x1426d050d: mov r10, rcx
    r10 = v5178;

    // 0x1426d051a: mov r9, r11
    r9 = v5087;

    // 0x1426d051d: xor r9, r8
    r9 = t46;

    // 0x1426d0520: imul r9, r8
    r9 = t47;

    // 0x1426d0524: mov rcx, r9
    rcx = v5193;

    // 0x1426d0527: shr rcx, 0x3c
    rcx = t48;

    // 0x1426d052b: mov rax, r9
    rax = v5193;

    // 0x1426d052e: shr rax, 0x20
    rax = t49;

    // 0x1426d0532: shr rax, cl
    rax = t50;

    // 0x1426d0535: and r10d, esi
    r10 = t51;

    // 0x1426d0538: mov rdi, r10
    rdi = v5223;

    // 0x1426d053f: xor rax, r9
    rax = t52;

    // 0x1426d0542: imul rax, r8
    rax = t53;

    // 0x1426d0550: mov r9, r11
    r9 = v5087;

    // 0x1426d0553: xor r9, r8
    r9 = t54;

    // 0x1426d0556: imul r9, r8
    r9 = t55;

    // 0x1426d055a: mov rcx, r9
    rcx = v5265;

    // 0x1426d055d: shr rcx, 0x3c
    rcx = t56;

    // 0x1426d0561: mov rsi, r9
    rsi = v5265;

    // 0x1426d0564: shr rsi, 0x20
    rsi = t57;

    // 0x1426d0568: shr rsi, cl
    rsi = t58;

    // 0x1426d056b: xor rsi, r9
    rsi = t59;

    // 0x1426d056e: imul rsi, r8
    rsi = t60;

    // 0x1426d0572: xor rax, rsi
    rax = t61;

    // 0x1426d057f: xor r8, rax
    r8 = t62;

    // 0x1426d058c: mov r10, r11
    r10 = v5087;

    // 0x1426d058f: xor r10, r9
    r10 = t63;

    // 0x1426d0592: imul r10, r9
    r10 = t64;

    // 0x1426d0596: mov rcx, r10
    rcx = v5332;

    // 0x1426d0599: shr rcx, 0x3c
    rcx = t65;

    // 0x1426d059d: mov rax, r10
    rax = v5332;

    // 0x1426d05a0: shr rax, 0x20
    rax = t66;

    // 0x1426d05a4: shr rax, cl
    rax = t67;

    // 0x1426d05a7: xor rax, r10
    rax = t68;

    // 0x1426d05aa: imul rax, r9
    rax = t69;

    // 0x1426d05ae: xor rax, rsi
    rax = t70;

    // 0x1426d05bb: mov r10, r11
    r10 = v5087;

    // 0x1426d05be: xor r10, r9
    r10 = t71;

    // 0x1426d05c1: imul r10, r9
    r10 = t72;

    // 0x1426d05c5: mov rcx, r10
    rcx = v5390;

    // 0x1426d05c8: shr rcx, 0x3c
    rcx = t73;

    // 0x1426d05cc: mov rbx, r10
    rbx = v5390;

    // 0x1426d05cf: shr rbx, 0x20
    rbx = t74;

    // 0x1426d05d3: shr rbx, cl
    rbx = t75;

    // 0x1426d05e0: xor rcx, rax
    rcx = t76;

    // 0x1426d05e3: or rcx, r8
    rcx = t77;

    // 0x1426d05e6: xor rbx, r10
    rbx = t78;

    // 0x1426d05e9: imul rbx, r9
    rbx = t79;

    // 0x1426d05ed: xor rbx, rsi
    rbx = t80;

    // 0x1426d05fa: xor rax, rbx
    rax = t81;

    // 0x1426d05fd: imul rdx, rdi
    rdx = t82;

    // 0x1426d060d: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2836;

    // 0x1426d0622: sub r8, rdx
    r8 = t83;

    // 0x1426d0629: or rax, rcx
    rax = t84;

    // 0x1426d0631: sete al
    rax = t85;

    // 0x1426d063d: mov rdi, rax
    rdi = v5530;

    // 0x1426d064e: mov r9, r11
    r9 = v5087;

    // 0x1426d0651: xor r9, rax
    r9 = t86;

    // 0x1426d0654: imul r9, rax
    r9 = t87;

    // 0x1426d0658: mov rcx, r9
    rcx = v5561;

    // 0x1426d065b: shr rcx, 0x3c
    rcx = t88;

    // 0x1426d065f: mov r10, r9
    r10 = v5561;

    // 0x1426d0662: shr r10, 0x20
    r10 = t89;

    // 0x1426d0666: shr r10, cl
    r10 = t90;

    // 0x1426d0669: xor r10, r9
    r10 = t91;

    // 0x1426d066c: imul r10, rax
    r10 = t92;

    // 0x1426d0670: xor r10, rsi
    r10 = t93;

    // 0x1426d067a: add r8, rdx
    r8 = v5462;

    // 0x1426d067d: mov rax, r10
    rax = v5601;

    // 0x1426d0680: sub rax, r8
    rax = t94;

    // 0x1426d068d: add r15, rax
    r15 = t95;

    // 0x1426d069a: mov r10, qword ptr [rbp - 0x18]
    r10 = v3007;

    // 0x1426d069e: mov rsi, r10
    rsi = v5649;

    // 0x1426d06a1: xor rsi, rax
    rsi = v5647;

    // 0x1426d06a8: mov rcx, rsi
    rcx = v5660;

    // 0x1426d06af: mov r9, rsi
    r9 = v5660;

    // 0x1426d06bd: add r15, r8
    r15 = v5619;

    // 0x1426d06d1: mov rsi, r10
    rsi = v5649;

    // 0x1426d06d4: xor rsi, rax
    rsi = v5712;

    // 0x1426d06db: mov rcx, rsi
    rcx = v5723;

    // 0x1426d06e2: mov r8, rsi
    r8 = v5723;

    // 0x1426d0700: mov rsi, r10
    rsi = v5649;

    // 0x1426d0703: mov rdi, r10
    rdi = v5649;

    // 0x1426d0706: xor rsi, rax
    rsi = v5770;

    // 0x1426d070d: mov rcx, rsi
    rcx = v5783;

    // 0x1426d0714: mov r10, rsi
    r10 = v5783;

    // 0x1426d0745: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2925;

    // 0x1426d0755: sub r10, r15
    r10 = t96;

    // 0x1426d077f: mov r8, rdi
    r8 = v5774;

    // 0x1426d0782: xor r8, rsi
    r8 = v5913;

    // 0x1426d0789: mov rcx, r8
    rcx = v5924;

    // 0x1426d0790: mov rbx, r8
    rbx = v5924;

    // 0x1426d07c5: mov rdx, rcx
    rdx = v5997;

    // 0x1426d07d6: mov rsi, rdi
    rsi = v5774;

    // 0x1426d07d9: xor rsi, rax
    rsi = v6017;

    // 0x1426d07e0: mov rcx, rsi
    rcx = v6028;

    // 0x1426d07e7: mov r8, rsi
    r8 = v6028;

    // 0x1426d07fb: sub r8, r15
    r8 = t97;

    // 0x1426d07fe: sub r8, r10
    r8 = v6075;

    // 0x1426d080b: add r9, r8
    r9 = t98;

    // 0x1426d0818: mov rsi, r11
    rsi = v5087;

    // 0x1426d081b: xor rsi, rax
    rsi = t99;

    // 0x1426d081e: imul rsi, rax
    rsi = t100;

    // 0x1426d0822: mov rcx, rsi
    rcx = v6112;

    // 0x1426d0825: shr rcx, 0x3c
    rcx = t101;

    // 0x1426d0829: mov rbx, rsi
    rbx = v6112;

    // 0x1426d082c: shr rbx, 0x20
    rbx = t102;

    // 0x1426d0830: shr rbx, cl
    rbx = t103;

    // 0x1426d0833: xor rbx, rsi
    rbx = t104;

    // 0x1426d0840: mov r14, r11
    r14 = v5087;

    // 0x1426d0843: xor r14, r8
    r14 = t105;

    // 0x1426d0846: imul r14, r8
    r14 = t106;

    // 0x1426d084a: mov rcx, r14
    rcx = v6159;

    // 0x1426d084d: shr rcx, 0x3c
    rcx = t107;

    // 0x1426d0851: mov rsi, r14
    rsi = v6159;

    // 0x1426d0854: shr rsi, 0x20
    rsi = t108;

    // 0x1426d0858: shr rsi, cl
    rsi = t109;

    // 0x1426d085b: imul rbx, rax
    rbx = t110;

    // 0x1426d085f: xor rsi, r14
    rsi = t111;

    // 0x1426d0862: imul rsi, r8
    rsi = t112;

    // 0x1426d0866: xor rsi, rbx
    rsi = t113;

    // 0x1426d0873: mov r8, r11
    r8 = v5087;

    // 0x1426d0876: xor r8, rax
    r8 = t114;

    // 0x1426d0879: imul r8, rax
    r8 = t115;

    // 0x1426d087d: mov rcx, r8
    rcx = v6221;

    // 0x1426d0880: shr rcx, 0x3c
    rcx = t116;

    // 0x1426d0884: mov r14, r8
    r14 = v6221;

    // 0x1426d0887: shr r14, 0x20
    r14 = t117;

    // 0x1426d088b: shr r14, cl
    r14 = t118;

    // 0x1426d0898: xor rcx, rsi
    rcx = t119;

    // 0x1426d089b: xor r14, r8
    r14 = t120;

    // 0x1426d089e: imul r14, rax
    r14 = t121;

    // 0x1426d08a2: xor r14, rbx
    r14 = t122;

    // 0x1426d08af: xor rax, r14
    rax = t123;

    // 0x1426d08b2: or rax, rcx
    rax = t124;

    // 0x1426d08bf: mov r8, r11
    r8 = v5087;

    // 0x1426d08c2: xor r8, rsi
    r8 = t125;

    // 0x1426d08c5: imul r8, rsi
    r8 = t126;

    // 0x1426d08c9: mov rcx, r8
    rcx = v6304;

    // 0x1426d08cc: shr rcx, 0x3c
    rcx = t127;

    // 0x1426d08d0: mov r14, r8
    r14 = v6304;

    // 0x1426d08d3: shr r14, 0x20
    r14 = t128;

    // 0x1426d08d7: shr r14, cl
    r14 = t129;

    // 0x1426d08da: xor r14, r8
    r14 = t130;

    // 0x1426d08dd: imul r14, rsi
    r14 = t131;

    // 0x1426d08e1: xor r14, rbx
    r14 = t132;

    // 0x1426d08ee: xor rcx, r14
    rcx = t133;

    // 0x1426d08f5: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3009;

    // 0x1426d0903: add rsi, r15
    rsi = v5693;

    // 0x1426d0910: sub r8, rsi
    r8 = t134;

    // 0x1426d0924: or rcx, rax
    rcx = t135;

    // 0x1426d0927: sete dil
    rdi = t136;

    // 0x1426d0935: xor r11, rax
    r11 = t137;

    // 0x1426d0938: imul r11, rax
    r11 = t138;

    // 0x1426d093c: mov rcx, r11
    rcx = v6437;

    // 0x1426d093f: shr rcx, 0x3c
    rcx = t139;

    // 0x1426d0943: mov r14, r11
    r14 = v6437;

    // 0x1426d0946: shr r14, 0x20
    r14 = t140;

    // 0x1426d094a: shr r14, cl
    r14 = t141;

    // 0x1426d094f: xor r14, r11
    r14 = t142;

    // 0x1426d0952: imul r14, rax
    r14 = t143;

    // 0x1426d0956: xor r14, rbx
    r14 = t144;

    // 0x1426d0959: sub r14, r15
    r14 = t145;

    // 0x1426d095c: sub r14, r10
    r14 = v6491;

    // 0x1426d095f: sub r14, r9
    r14 = v6499;

    // 0x1426d0962: sub r14, r8
    r14 = v6507;

    // 0x1426d096f: add rax, r14
    rax = t146;

    // 0x1426d0972: add rsi, qword ptr [rbp - 0x70]
    rsi = t147;

    // 0x1426d0976: add rsi, r8
    rsi = v6533;

    // 0x1426d0983: add rcx, rsi
    rcx = t148;

    // 0x1426d098e: add rcx, rax
    rcx = v6551;

    // 0x1426d09b2: mov rax, qword ptr [rbp - 0x48]
    rax = v4699;

    // 0x1426d09b6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5061;

    // 0x1426d09ba: sub rcx, rax
    rcx = t149;

    // 0x1426d09bd: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5483;

    // 0x1426d09c1: or rdx, qword ptr [rbp - 0x68]
    rdx = v5223;

    // 0x1426d09c5: or rdx, qword ptr [rbp - 0x58]
    rdx = v6626;

    // 0x1426d09cd: imul rcx, rdx
    rcx = t150;

    // 0x1426d09d1: add rcx, rax
    rcx = t151;

    // 0x1426d09d8: mov rax, qword ptr [rbp - 0x78]
    rax = v4406;

    // 0x1426d09dc: sub rax, rcx
    rax = t152;

    // 0x1426d09df: add r11, rax
    r11 = t153;

    // 0x1426d09e2: mov rax, qword ptr [rbp - 0x28]
    rax = v5997;

    // 0x1426d09e6: or rax, qword ptr [rbp - 0xd8]
    rax = v5869;

    // 0x1426d09f8: or rdi, r13
    rdi = v6395;

    // 0x1426d0a02: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5074;

    // 0x1426d0a09: mov eax, edi
    rax = t154;

    // 0x1426d0a0b: and eax, 0x862442
    rax = t155;

    // 0x1426d0a10: add eax, eax
    rax = t156;

    // 0x1426d0a17: lea r14d, [rdi + rcx]
    r14 = t157;

    // 0x1426d0a21: and r14d, r12d
    r14 = t158;

    // 0x1426d0a24: neg eax
    rax = t159;

    // 0x1426d0a26: lea r13d, [rdi + rax]
    r13 = t160;

    // 0x1426d0a2a: add r13d, 0x1862442
    r13 = t161;

    // 0x1426d0a31: and r13d, r12d
    r13 = t162;

    // 0x1426d0a34: mov r9, rdi
    r9 = v6734;

    // 0x1426d0a37: shr r9, 0x19
    r9 = t163;

    // 0x1426d0a3b: mov r8, rdi
    r8 = v6734;

    // 0x1426d0a3e: shr r8, 0x18
    r8 = t164;

    // 0x1426d0a42: and r8d, 0x19252d7
    r8 = t165;

    // 0x1426d0a4f: setb r10b
    r10 = t166;

    // 0x1426d0a58: seta bl
    rbx = t167;

    // 0x1426d0a5b: add r9d, r10d
    r9 = t168;

    // 0x1426d0a63: lea ecx, [r9 + rsi]
    rcx = t169;

    // 0x1426d0a67: mov r15d, ecx
    r15 = t169;

    // 0x1426d0a6a: and r15d, r12d
    r15 = t170;

    // 0x1426d0a6d: sub ecx, r8d
    rcx = t171;

    // 0x1426d0a70: sub ecx, ebx
    rcx = t172;

    // 0x1426d0a72: mov edx, ecx
    rdx = t172;

    // 0x1426d0a74: and edx, r12d
    rdx = t173;

    // 0x1426d0a77: shl rcx, 0x19
    rcx = t174;

    // 0x1426d0a7b: or rcx, r13
    rcx = t175;

    // 0x1426d0a7e: mov r13, rdi
    r13 = v6734;

    // 0x1426d0a81: shr r13, 0x32
    r13 = t176;

    // 0x1426d0a85: mov r14, rdi
    r14 = v6734;

    // 0x1426d0a88: shr r14, 0x31
    r14 = t177;

    // 0x1426d0a8c: and r14d, 0x24d4
    r14 = t178;

    // 0x1426d0a98: setb al
    rax = t179;

    // 0x1426d0aa5: sete r12b
    r12 = t180;

    // 0x1426d0aa9: and r12d, r10d
    r12 = t181;

    // 0x1426d0aac: or r12d, eax
    r12 = t182;

    // 0x1426d0aaf: add r8d, ebx
    r8 = t183;

    // 0x1426d0ab2: neg r8d
    r8 = t184;

    // 0x1426d0abe: sete al
    rax = t185;

    // 0x1426d0ac1: and eax, ebx
    rax = t186;

    // 0x1426d0ac8: seta sil
    rsi = t187;

    // 0x1426d0acc: or esi, eax
    rsi = t188;

    // 0x1426d0ace: or esi, r14d
    rsi = t189;

    // 0x1426d0ad1: add r12d, r13d
    r12 = t190;

    // 0x1426d0ad4: sub r12d, esi
    r12 = t191;

    // 0x1426d0ae1: and rbx, rcx
    rbx = t192;

    // 0x1426d0ae4: add r12d, 0x326a
    r12 = t193;

    // 0x1426d0aeb: shl r12, 0x32
    r12 = t194;

    // 0x1426d0aef: or rbx, r12
    rbx = t195;

    // 0x1426d0af2: mov rax, rbx
    rax = v7119;

    // 0x1426d0af5: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6655;

    // 0x1426d0af9: sub rax, rcx
    rax = t196;

    // 0x1426d0afc: sub rax, r11
    rax = v7130;

    // 0x1426d0aff: add r11, rcx
    r11 = v7128;

    // 0x1426d0b02: mov r13, qword ptr [rbp - 0xf0]
    r13 = v6716;

    // 0x1426d0b0d: add r11, rax
    r11 = v7146;

    // 0x1426d0b1c: mov edx, edi
    rdx = t197;

    // 0x1426d0b1e: and edx, ecx
    rdx = t198;

    // 0x1426d0b20: mov r15, rdi
    r15 = v6734;

    // 0x1426d0b23: shr r15, 0x17
    r15 = t199;

    // 0x1426d0b2d: mov eax, r15d
    rax = t200;

    // 0x1426d0b30: or eax, r9d
    rax = t201;

    // 0x1426d0b33: lea esi, [rdi - 1]
    rsi = t202;

    // 0x1426d0b36: mov r10, rdi
    r10 = v6734;

    // 0x1426d0b39: and esi, ecx
    rsi = t203;

    // 0x1426d0b40: setne r12b
    r12 = t204;

    // 0x1426d0b48: seta cl
    rcx = t205;

    // 0x1426d0b4b: add r15d, r12d
    r15 = t206;

    // 0x1426d0b4e: lea r14d, [r15 + r9]
    r14 = t207;

    // 0x1426d0b52: mov r11d, r14d
    r11 = t207;

    // 0x1426d0b55: sub r14d, eax
    r14 = t208;

    // 0x1426d0b58: sub r14d, ecx
    r14 = t209;

    // 0x1426d0b5b: mov rdx, r14
    rdx = v7285;

    // 0x1426d0b5e: shl rdx, 0x17
    rdx = t210;

    // 0x1426d0b62: mov r8d, r10d
    r8 = t211;

    // 0x1426d0b65: and r8d, 0x7fffff
    r8 = t212;

    // 0x1426d0b6c: or r8, rdx
    r8 = t213;

    // 0x1426d0b74: and r11d, edx
    r11 = t214;

    // 0x1426d0b77: mov esi, r14d
    rsi = t209;

    // 0x1426d0b7a: and esi, edx
    rsi = t215;

    // 0x1426d0b7c: mov rdi, rsi
    rdi = v7333;

    // 0x1426d0b8b: setb dl
    rdx = t216;

    // 0x1426d0b9a: sete sil
    rsi = t217;

    // 0x1426d0b9e: and esi, r12d
    rsi = t218;

    // 0x1426d0ba1: or esi, edx
    rsi = t219;

    // 0x1426d0ba3: mov r9, rsi
    r9 = v7390;

    // 0x1426d0bab: seta dl
    rdx = t220;

    // 0x1426d0bae: add eax, ecx
    rax = t221;

    // 0x1426d0bb0: neg eax
    rax = t222;

    // 0x1426d0bb9: sete sil
    rsi = t223;

    // 0x1426d0bbd: and esi, ecx
    rsi = t224;

    // 0x1426d0bbf: or esi, edx
    rsi = t225;

    // 0x1426d0bc1: mov rax, r9
    rax = v7397;

    // 0x1426d0bc4: sub eax, esi
    rax = t226;

    // 0x1426d0bcd: shl rax, 0x2e
    rax = t227;

    // 0x1426d0bdb: and r8, rcx
    r8 = t228;

    // 0x1426d0bde: or r8, rax
    r8 = t229;

    // 0x1426d0beb: imul rax, r8
    rax = t230;

    // 0x1426d0bf9: imul r11, r8
    r11 = t231;

    // 0x1426d0bfd: mov r9b, byte ptr [rbp - 0x1c]
    r9 = t232;

    // 0x1426d0c01: mov ecx, r9d
    rcx = t233;

    // 0x1426d0c07: or cl, dl
    rcx = t234;

    // 0x1426d0c09: mov sil, byte ptr [rbp - 0xa0]
    rsi = t235;

    // 0x1426d0c10: or sil, dl
    rsi = t236;

    // 0x1426d0c13: and sil, cl
    rsi = t237;

    // 0x1426d0c16: mov rcx, r10
    rcx = v7217;

    // 0x1426d0c19: add rcx, r11
    rcx = t238;

    // 0x1426d0c1c: movzx edx, sil
    rdx = t239;

    // 0x1426d0c20: mov r15, qword ptr [rbp - 0xf8]
    r15 = v6694;

    // 0x1426d0c27: or rdx, r15
    rdx = v7565;

    // 0x1426d0c2a: imul rdx, rcx
    rdx = t240;

    // 0x1426d0c2e: add r11, rbx
    r11 = t241;

    // 0x1426d0c31: add rax, rdx
    rax = t242;

    // 0x1426d0c34: sub r11, rdx
    r11 = t243;

    // 0x1426d0c3b: add r11, rax
    r11 = v7588;

    // 0x1426d0c45: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3007;

    // 0x1426d0c49: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3656;

    // 0x1426d0c50: imul rdx, qword ptr [rbp - 0x80]
    rdx = t244;

    // 0x1426d0c5f: mov r8, qword ptr [rbp - 0x38]
    r8 = v2794;

    // 0x1426d0c69: add rcx, rdx
    rcx = t245;

    // 0x1426d0c6c: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4374;

    // 0x1426d0c70: sub rsi, rdx
    rsi = t246;

    // 0x1426d0c73: sub rax, rdx
    rax = t247;

    // 0x1426d0c7a: add rcx, rsi
    rcx = v7662;

    // 0x1426d0c7d: sub rax, rsi
    rax = v7680;

    // 0x1426d0c8a: add rdx, rax
    rdx = t248;

    // 0x1426d0c91: add rdx, rcx
    rdx = v7692;

    // 0x1426d0ca2: mov rax, qword ptr [rbp - 0xa8]
    rax = v5089;

    // 0x1426d0ca9: imul rcx, rax
    rcx = t249;

    // 0x1426d0cb1: add rcx, rax
    rcx = v7743;

    // 0x1426d0cc8: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5102;

    // 0x1426d0ccf: mov rcx, r8
    rcx = v7781;

    // 0x1426d0cd2: sub rcx, rax
    rcx = t250;

    // 0x1426d0cdf: add rdx, rcx
    rdx = t251;

    // 0x1426d0ce2: mov bl, byte ptr [rbp - 0xd0]
    rbx = t252;

    // 0x1426d0ce8: or r9b, bl
    r9 = t253;

    // 0x1426d0ceb: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5973;

    // 0x1426d0d03: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4534;

    // 0x1426d0d18: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4603;

    // 0x1426d0d2f: or rcx, r13
    rcx = v7849;

    // 0x1426d0d32: imul rcx, rdx
    rcx = v7795;

    // 0x1426d0d43: add rdx, rcx
    rdx = t254;

    // 0x1426d0d54: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4699;

    // 0x1426d0d58: imul rax, rcx
    rax = t255;

    // 0x1426d0d60: add rax, rcx
    rax = v7893;

    // 0x1426d0d67: mov rcx, r8
    rcx = v7781;

    // 0x1426d0d6a: mov rax, qword ptr [rbp - 0xb8]
    rax = v5115;

    // 0x1426d0d71: sub rcx, rax
    rcx = t256;

    // 0x1426d0d78: mov rdx, r12
    rdx = v7825;

    // 0x1426d0d7b: sub rdx, rax
    rdx = t257;

    // 0x1426d0d7e: add rax, rcx
    rax = v7924;

    // 0x1426d0d81: sub rdx, rcx
    rdx = v7940;

    // 0x1426d0d88: add rdx, rax
    rdx = v7948;

    // 0x1426d0d92: mov r8, r12
    r8 = v7825;

    // 0x1426d0dbc: mov rbx, r10
    rbx = v7217;

    // 0x1426d0dbf: mov eax, ebx
    rax = t258;

    // 0x1426d0dc1: and eax, 0x3ff800
    rax = t259;

    // 0x1426d0dcc: mov ecx, ebx
    rcx = t260;

    // 0x1426d0dce: and ecx, r10d
    rcx = t261;

    // 0x1426d0dd1: lea r9d, [rcx + rcx*2]
    r9 = t262;

    // 0x1426d0dd5: shr eax, 0xb
    rax = t263;

    // 0x1426d0dd8: lea r12d, [rax + rax*2]
    r12 = t264;

    // 0x1426d0ddc: mov edx, r12d
    rdx = t264;

    // 0x1426d0ddf: shl edx, 0xb
    rdx = t265;

    // 0x1426d0de2: add edx, r9d
    rdx = t266;

    // 0x1426d0de5: mov r13d, edx
    r13 = t266;

    // 0x1426d0ded: and r13d, eax
    r13 = t267;

    // 0x1426d0df0: mov esi, edx
    rsi = t266;

    // 0x1426d0df2: and esi, r10d
    rsi = t268;

    // 0x1426d0df5: shl esi, 4
    rsi = t269;

    // 0x1426d0df8: shl edx, 4
    rdx = t270;

    // 0x1426d0e00: and edx, ecx
    rdx = t271;

    // 0x1426d0e08: or edx, esi
    rdx = t272;

    // 0x1426d0e0a: mov edi, r13d
    rdi = t267;

    // 0x1426d0e0d: shr edi, 0x12
    rdi = t273;

    // 0x1426d0e10: shr r12d, 0xb
    r12 = t274;

    // 0x1426d0e14: mov rcx, rbx
    rcx = v8055;

    // 0x1426d0e17: shr ecx, 0x16
    rcx = t275;

    // 0x1426d0e1a: and ecx, 1
    rcx = t276;

    // 0x1426d0e1d: lea ebx, [rcx + r14*2]
    rbx = t277;

    // 0x1426d0e21: and ebx, r10d
    rbx = t278;

    // 0x1426d0e24: lea ecx, [rbx + rbx*2]
    rcx = t279;

    // 0x1426d0e2d: shr r14d, 0xa
    r14 = t280;

    // 0x1426d0e31: and r14d, r10d
    r14 = t281;

    // 0x1426d0e34: lea ebx, [r14 + r14*2]
    rbx = t282;

    // 0x1426d0e3b: shl ebx, 0xb
    rbx = t283;

    // 0x1426d0e3e: add ebx, ecx
    rbx = t284;

    // 0x1426d0e40: mov ecx, ebx
    rcx = t284;

    // 0x1426d0e42: and ecx, eax
    rcx = t285;

    // 0x1426d0e4d: adc ebx, r12d
    rbx = t286;

    // 0x1426d0e50: mov ecx, ebx
    rcx = t286;

    // 0x1426d0e52: and ecx, eax
    rcx = t287;

    // 0x1426d0e5a: mov r9d, ebx
    r9 = t286;

    // 0x1426d0e5d: and r9d, r10d
    r9 = t288;

    // 0x1426d0e60: shl r9d, 4
    r9 = t289;

    // 0x1426d0e64: shl ebx, 4
    rbx = t290;

    // 0x1426d0e67: and ebx, r15d
    rbx = t291;

    // 0x1426d0e6a: or ebx, r9d
    rbx = t292;

    // 0x1426d0e6d: or edi, ebx
    rdi = t293;

    // 0x1426d0e71: adc edi, 0
    rdi = t294;

    // 0x1426d0e74: and eax, edi
    rax = t295;

    // 0x1426d0e79: shl edi, 0x16
    rdi = t296;

    // 0x1426d0e7c: or edi, edx
    rdi = t297;

    // 0x1426d0e7e: mov r12d, edi
    r12 = t297;

    // 0x1426d0e81: and r12d, 0x7ffff0
    r12 = t298;

    // 0x1426d0e8c: lea eax, [rdi + rdx]
    rax = t297;

    // 0x1426d0e8f: add eax, 0x18d524
    rax = t299;

    // 0x1426d0e9a: and eax, r15d
    rax = t300;

    // 0x1426d0ea1: mov rax, qword ptr [rbp - 0x18]
    rax = v7825;

    // 0x1426d0ea5: mov r13, rax
    r13 = v8465;

    // 0x1426d0eac: mov r14, rax
    r14 = v8465;

    // 0x1426d0ef7: add edi, edx
    rdi = t301;

    // 0x1426d0f20: mov r15, qword ptr [rbp - 0x10]
    r15 = v8447;

    // 0x1426d0f2b: setb cl
    rcx = t302;

    // 0x1426d0f32: and edi, eax
    rdi = t303;

    // 0x1426d0f39: seta al
    rax = t304;

    // 0x1426d0f3f: mov r11d, dword ptr [rbp - 0x80]
    r11 = t295;

    // 0x1426d0f43: mov eax, r11d
    rax = t295;

    // 0x1426d0f46: shr eax, 1
    rax = t305;

    // 0x1426d0f48: mov r12d, dword ptr [rbp - 0x88]
    r12 = t287;

    // 0x1426d0f4f: mov ecx, r12d
    rcx = t287;

    // 0x1426d0f52: shr ecx, 0x12
    rcx = t306;

    // 0x1426d0f5a: seta sil
    rsi = t307;

    // 0x1426d0f61: adc esi, ecx
    rsi = t308;

    // 0x1426d0f63: mov ecx, dword ptr [rbp - 0x1c]
    rcx = t282;

    // 0x1426d0f66: shr ecx, 0xb
    rcx = t309;

    // 0x1426d0f6b: mov ebx, dword ptr [rbp - 0x90]
    rbx = t285;

    // 0x1426d0f77: seta dil
    rdi = t310;

    // 0x1426d0f7e: adc edi, ecx
    rdi = t311;

    // 0x1426d0f80: mov rcx, qword ptr [rbp - 0x108]
    rcx = v7333;

    // 0x1426d0f87: shr ecx, 0x15
    rcx = t312;

    // 0x1426d0f8a: mov r11, qword ptr [rbp - 0x100]
    r11 = v7469;

    // 0x1426d0f91: lea ecx, [rcx + r11*4]
    rcx = t313;

    // 0x1426d0f95: and ecx, r10d
    rcx = t314;

    // 0x1426d0f98: lea ebx, [rcx + rcx*2]
    rbx = t315;

    // 0x1426d0f9b: shr r11d, 9
    r11 = t316;

    // 0x1426d0f9f: and r11d, 0x1ff
    r11 = t317;

    // 0x1426d0fa6: lea ecx, [r11 + r11*2]
    rcx = t318;

    // 0x1426d0faa: shl ecx, 0xb
    rcx = t319;

    // 0x1426d0fad: add ecx, ebx
    rcx = t320;

    // 0x1426d0faf: add ecx, edi
    rcx = t321;

    // 0x1426d0fb1: and r10d, ecx
    r10 = t322;

    // 0x1426d0fb4: shl ecx, 4
    rcx = t323;

    // 0x1426d0fbc: and ecx, edi
    rcx = t324;

    // 0x1426d0fbe: shl r10d, 4
    r10 = t325;

    // 0x1426d0fc2: add ecx, r10d
    rcx = t326;

    // 0x1426d0fc5: add ecx, esi
    rcx = t327;

    // 0x1426d0fc7: mov edi, ecx
    rdi = t327;

    // 0x1426d0fc9: shl ecx, 0x15
    rcx = t328;

    // 0x1426d0fcc: or ecx, eax
    rcx = t329;

    // 0x1426d0fce: add edx, dword ptr [rbp - 4]
    rdx = t330;

    // 0x1426d0fd1: mov ebx, edx
    rbx = t330;

    // 0x1426d0fd3: add edx, ecx
    rdx = t331;

    // 0x1426d0fd5: mov r9, qword ptr [rbp - 0x30]
    r9 = v8681;

    // 0x1426d0fd9: lea eax, [r9 + rdx]
    rax = t332;

    // 0x1426d0fdd: add eax, 0x1e45b0
    rax = t333;

    // 0x1426d0fe2: mov esi, eax
    rsi = t333;

    // 0x1426d0fe4: shl rax, 0x17
    rax = t334;

    // 0x1426d0fe8: or r15, rax
    r15 = t335;

    // 0x1426d0fef: and edi, 0x3ffffc
    rdi = t336;

    // 0x1426d0ffa: and ebx, eax
    rbx = t337;

    // 0x1426d0ffc: and ecx, eax
    rcx = t338;

    // 0x1426d0ffe: lea r15d, [rdx + r9]
    r15 = t339;

    // 0x1426d1002: and r15d, eax
    r15 = t340;

    // 0x1426d1005: and esi, eax
    rsi = t341;

    // 0x1426d100d: mov rax, qword ptr [rbp - 0x18]
    rax = v7825;

    // 0x1426d1011: mov r12, rax
    r12 = v9079;

    // 0x1426d109a: shr edi, 2
    rdi = t342;

    // 0x1426d10a2: sete al
    rax = t343;

    // 0x1426d10a5: and eax, dword ptr [rbp - 4]
    rax = t344;

    // 0x1426d10a8: add edx, r11d
    rdx = t345;

    // 0x1426d10b0: and edx, ebx
    rdx = t346;

    // 0x1426d10b6: seta bl
    rbx = t347;

    // 0x1426d10c0: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4680;

    // 0x1426d10c7: mov r14, qword ptr [rbp - 0x130]
    r14 = v4979;

    // 0x1426d10d2: or ebx, eax
    rbx = t348;

    // 0x1426d10dc: setb al
    rax = t349;

    // 0x1426d10e4: mov r14, qword ptr [rbp - 0xe0]
    r14 = v2673;

    // 0x1426d10eb: mov r15, qword ptr [rbp - 0x118]
    r15 = v6574;

    // 0x1426d10f5: mov rdx, qword ptr [rbp - 0x110]
    rdx = v7160;

    // 0x1426d1100: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7608;

    // 0x1426d110b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7722;

    // 0x1426d1116: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7753;

    // 0x1426d1124: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7872;

    // 0x1426d112f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7903;

    // 0x1426d113a: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v7968;

    // 0x1426d1148: sete cl
    rcx = t350;

    // 0x1426d114b: and ecx, dword ptr [rbp - 0x30]
    rcx = t351;

    // 0x1426d114e: or ecx, eax
    rcx = t352;

    // 0x1426d115a: add edi, r10d
    rdi = t342;

    // 0x1426d115d: add edi, r9d
    rdi = t342;

    // 0x1426d1160: add edi, ebx
    rdi = t353;

    // 0x1426d1162: lea eax, [rcx + rdi]
    rax = t354;

    // 0x1426d1165: add eax, 0xd149
    rax = t355;

    // 0x1426d1174: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9014;

    // 0x1426d1178: and rdx, rcx
    rdx = t356;

    // 0x1426d117b: shl rax, 0x2e
    rax = t357;

    // 0x1426d117f: or rdx, rax
    rdx = t358;

    // 0x1426d1189: mov r11, qword ptr [rbp - 0x78]
    r11 = v4406;

    // 0x1426d118d: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5601;

    // 0x1426d1194: sub rcx, r11
    rcx = t359;

    // 0x1426d11a1: add rax, rcx
    rax = t360;

    // 0x1426d11a4: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5048;

    // 0x1426d11b8: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5530;

    // 0x1426d11c0: add rcx, rax
    rcx = v9666;

    // 0x1426d11d4: mov r10, qword ptr [rbp - 0x68]
    r10 = v5223;

    // 0x1426d11d8: imul rax, r10
    rax = t361;

    // 0x1426d11e6: add rcx, rax
    rcx = t362;

    // 0x1426d11ee: sub rax, rcx
    rax = v9703;

    // 0x1426d11fb: add rdx, rax
    rdx = t363;

    // 0x1426d1202: sub rax, rdx
    rax = v9721;

    // 0x1426d120f: add rsi, rax
    rsi = t364;

    // 0x1426d121a: sub rax, rsi
    rax = v9743;

    // 0x1426d1227: add rdi, rax
    rdi = t365;

    // 0x1426d122f: sub rax, rdi
    rax = v9765;

    // 0x1426d123c: add r8, rax
    r8 = t366;

    // 0x1426d1251: imul r10, r9
    r10 = t367;

    // 0x1426d1255: sub rax, r8
    rax = v9787;

    // 0x1426d1258: add rax, r9
    rax = t368;

    // 0x1426d1260: add r10, r11
    r10 = t369;

    // 0x1426d1263: add r10, rcx
    r10 = v9835;

    // 0x1426d1266: add r10, rdx
    r10 = v9843;

    // 0x1426d1269: add r10, rsi
    r10 = v9851;

    // 0x1426d126c: add r10, rdi
    r10 = v9859;

    // 0x1426d126f: add r10, r8
    r10 = v9867;

    // 0x1426d1272: add r10, rax
    r10 = v9875;

    // 0x1426d127f: add rax, r10
    rax = t370;

    // 0x1426d1282: add rax, r15
    rax = t371;

    // 0x1426d1285: mov r12, r14
    r12 = v9411;

    // 0x1426d128f: pop rbp
    rbp = v2057;

    // 0x14043d594: mov rsp, r12
    rsp = v9909;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9426;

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
    r14 = v9439;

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
    rax = v9452;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9465;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9478;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9491;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9504;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043d5a4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t372;
    *(uint8_t*)0x7fff001fee4e = t373;
    *(uint8_t*)0x7fff001fee4d = t374;
    *(uint8_t*)0x7fff001fee4c = t375;
    *(uint8_t*)0x7fff001fee4b = t376;
    *(uint8_t*)0x7fff001fee4a = t377;
    *(uint8_t*)0x7fff001fee49 = t378;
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
    *(uint8_t*)0x7fff001fee77 = t379;
    *(uint8_t*)0x7fff001fee76 = t380;
    *(uint8_t*)0x7fff001fee75 = t381;
    *(uint8_t*)0x7fff001fee74 = t382;
    *(uint8_t*)0x7fff001fee73 = t383;
    *(uint8_t*)0x7fff001fee72 = t384;
    *(uint8_t*)0x7fff001fee71 = t385;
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
    *(uint8_t*)0x7fff001fee97 = t386;
    *(uint8_t*)0x7fff001fee96 = t387;
    *(uint8_t*)0x7fff001fee95 = t388;
    *(uint8_t*)0x7fff001fee94 = t389;
    *(uint8_t*)0x7fff001fee93 = t390;
    *(uint8_t*)0x7fff001fee92 = t391;
    *(uint8_t*)0x7fff001fee91 = t392;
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
    *(uint8_t*)0x7fff001feecf = t393;
    *(uint8_t*)0x7fff001feece = t394;
    *(uint8_t*)0x7fff001feecd = t395;
    *(uint8_t*)0x7fff001feecc = t396;
    *(uint8_t*)0x7fff001feecb = t397;
    *(uint8_t*)0x7fff001feeca = t398;
    *(uint8_t*)0x7fff001feec9 = t399;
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
    *(uint8_t*)0x7fff001fee27 = t400;
    *(uint8_t*)0x7fff001fee26 = t401;
    *(uint8_t*)0x7fff001fee25 = t402;
    *(uint8_t*)0x7fff001fee24 = t403;
    *(uint8_t*)0x7fff001fee23 = t404;
    *(uint8_t*)0x7fff001fee22 = t405;
    *(uint8_t*)0x7fff001fee21 = t406;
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
    *(uint8_t*)0x7fff001fef2f = t407;
    *(uint8_t*)0x7fff001fef2e = t408;
    *(uint8_t*)0x7fff001fef2d = t409;
    *(uint8_t*)0x7fff001fef2c = t410;
    *(uint8_t*)0x7fff001fef2b = t411;
    *(uint8_t*)0x7fff001fef2a = t412;
    *(uint8_t*)0x7fff001fef29 = t413;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t414;
    *(uint8_t*)0x7fff001fef3e = t415;
    *(uint8_t*)0x7fff001fef3d = t416;
    *(uint8_t*)0x7fff001fef3c = t417;
    *(uint8_t*)0x7fff001fef3b = t418;
    *(uint8_t*)0x7fff001fef3a = t419;
    *(uint8_t*)0x7fff001fef39 = t420;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t421;
    *(uint8_t*)0x7fff001fef46 = t422;
    *(uint8_t*)0x7fff001fef45 = t423;
    *(uint8_t*)0x7fff001fef44 = t424;
    *(uint8_t*)0x7fff001fef43 = t425;
    *(uint8_t*)0x7fff001fef42 = t426;
    *(uint8_t*)0x7fff001fef41 = t427;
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
    *(uint8_t*)0x7fff001fef67 = t428;
    *(uint8_t*)0x7fff001fef66 = t429;
    *(uint8_t*)0x7fff001fef65 = t430;
    *(uint8_t*)0x7fff001fef64 = t431;
    *(uint8_t*)0x7fff001fef63 = t432;
    *(uint8_t*)0x7fff001fef62 = t433;
    *(uint8_t*)0x7fff001fef61 = t434;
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
    *(uint8_t*)0x7fff001fef97 = t435;
    *(uint8_t*)0x7fff001fef96 = t436;
    *(uint8_t*)0x7fff001fef95 = t437;
    *(uint8_t*)0x7fff001fef94 = t438;
    *(uint8_t*)0x7fff001fef93 = t439;
    *(uint8_t*)0x7fff001fef92 = t440;
    *(uint8_t*)0x7fff001fef91 = t441;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t442;
    *(uint8_t*)0x7fff001fef9e = t443;
    *(uint8_t*)0x7fff001fef9d = t444;
    *(uint8_t*)0x7fff001fef9c = t445;
    *(uint8_t*)0x7fff001fef9b = t446;
    *(uint8_t*)0x7fff001fef9a = t447;
    *(uint8_t*)0x7fff001fef99 = t448;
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
    *(uint8_t*)0x7fff001fefb7 = t449;
    *(uint8_t*)0x7fff001fefb6 = t450;
    *(uint8_t*)0x7fff001fefb5 = t451;
    *(uint8_t*)0x7fff001fefb4 = t452;
    *(uint8_t*)0x7fff001fefb3 = t453;
    *(uint8_t*)0x7fff001fefb2 = t454;
    *(uint8_t*)0x7fff001fefb1 = t455;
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

    // 0x14049a3aa: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141094076: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141094087: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1426cfe24: push rbp
    *(uint8_t*)0x7fff001fee37 = t428;
    *(uint8_t*)0x7fff001fee36 = t429;
    *(uint8_t*)0x7fff001fee35 = t430;
    *(uint8_t*)0x7fff001fee34 = t431;
    *(uint8_t*)0x7fff001fee33 = t432;
    *(uint8_t*)0x7fff001fee32 = t433;
    *(uint8_t*)0x7fff001fee31 = t434;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1426cfe56: cmp r9, rax
    *(bytes<0>*)<sym> = 0xbf01ee0e7510f855;

    // 0x1426cfe69: cmp r9, rax
    *(bytes<0>*)<sym> = 0xbf01ee0e7510f856;

    // 0x1426cfe6f: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2836;

    // 0x1426cfe7d: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x1426cfea2: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x6a1e39b30ce98a79;

    // 0x1426cfeb8: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x6a1e39b30ce98a7a;

    // 0x1426cfec2: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2925;

    // 0x1426cfed3: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x1426cfefa: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x138f38d932189104;

    // 0x1426cff09: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3009;

    // 0x1426cff23: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3066;

    // 0x1426cff2c: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x1426cff36: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3007;

    // 0x1426cffc6: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426cffcc: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x10b5d0;

    // 0x1426d0028: cmp r13, r14
    *(bytes<0>*)<sym> = v3160;

    // 0x1426d002f: cmp rdx, r14
    *(bytes<0>*)<sym> = v3191;

    // 0x1426d004d: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d005b: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d0071: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x38c856;

    // 0x1426d0093: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3656;

    // 0x1426d00cc: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3725;

    // 0x1426d012e: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d0134: mov dword ptr [rbp - 0x70], edx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1426d0137: cmp edi, eax
    *(bytes<0>*)<sym> = 0x2a005;

    // 0x1426d0157: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x16bd68;

    // 0x1426d0181: cmp r15, r11
    *(bytes<0>*)<sym> = v3760;

    // 0x1426d019f: cmp r15, qword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = v3760;

    // 0x1426d01b2: cmp edi, esi
    *(bytes<0>*)<sym> = 0x16bd68;

    // 0x1426d01c6: cmp dword ptr [rbp - 0x60], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d01d9: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d0214: cmp r14d, edx
    *(bytes<0>*)<sym> = 0xfff8830d;

    // 0x1426d021d: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d022d: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d0253: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4374;

    // 0x1426d02e5: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v4534;

    // 0x1426d0310: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v4406;

    // 0x1426d0317: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x7d;
    *(uint8_t*)0x7fff001fed75 = 0xcc;
    *(uint8_t*)0x7fff001fed74 = 0xa;
    *(uint64_t*)0x7fff001fed70 = v4603;

    // 0x1426d0361: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0xb6;
    *(uint8_t*)0x7fff001fecfe = 0x62;
    *(uint8_t*)0x7fff001fecfd = 0x17;
    *(uint8_t*)0x7fff001fecfc = 0xc;
    *(uint8_t*)0x7fff001fecfb = 0x8c;
    *(uint8_t*)0x7fff001fecfa = 0xd7;
    *(uint8_t*)0x7fff001fecf9 = 0x71;
    *(uint64_t*)0x7fff001fecf8 = v4680;

    // 0x1426d0420: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t456;
    *(uint8_t*)0x7fff001fedee = t457;
    *(uint8_t*)0x7fff001feded = t458;
    *(uint8_t*)0x7fff001fedec = t459;
    *(uint8_t*)0x7fff001fedeb = t460;
    *(uint8_t*)0x7fff001fedea = t461;
    *(uint8_t*)0x7fff001fede9 = t462;
    *(uint64_t*)0x7fff001fede8 = v4699;

    // 0x1426d0462: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4979;

    // 0x1426d0497: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x9e;
    *(uint8_t*)0x7fff001fedc6 = 0x10;
    *(uint8_t*)0x7fff001fedc5 = 0xc3;
    *(uint8_t*)0x7fff001fedc4 = 0xdc;
    *(uint8_t*)0x7fff001fedc3 = 0x2;
    *(uint8_t*)0x7fff001fedc2 = 0xcd;
    *(uint8_t*)0x7fff001fedc1 = 0xef;
    *(uint64_t*)0x7fff001fedc0 = v5048;

    // 0x1426d049f: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t463;
    *(uint8_t*)0x7fff001fee26 = t464;
    *(uint8_t*)0x7fff001fee25 = t465;
    *(uint8_t*)0x7fff001fee24 = t466;
    *(uint8_t*)0x7fff001fee23 = t467;
    *(uint8_t*)0x7fff001fee22 = t468;
    *(uint8_t*)0x7fff001fee21 = t469;
    *(uint64_t*)0x7fff001fee20 = v5061;

    // 0x1426d04a7: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t470;
    *(uint8_t*)0x7fff001fedae = t471;
    *(uint8_t*)0x7fff001fedad = t472;
    *(uint8_t*)0x7fff001fedac = t473;
    *(uint8_t*)0x7fff001fedab = t474;
    *(uint8_t*)0x7fff001fedaa = t475;
    *(uint8_t*)0x7fff001feda9 = t476;
    *(uint64_t*)0x7fff001feda8 = v5074;

    // 0x1426d04bc: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t477;
    *(uint8_t*)0x7fff001fed8e = t478;
    *(uint8_t*)0x7fff001fed8d = t479;
    *(uint8_t*)0x7fff001fed8c = t480;
    *(uint8_t*)0x7fff001fed8b = t481;
    *(uint8_t*)0x7fff001fed8a = t482;
    *(uint8_t*)0x7fff001fed89 = t483;
    *(uint64_t*)0x7fff001fed88 = v5089;

    // 0x1426d04ca: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t484;
    *(uint8_t*)0x7fff001fed86 = t485;
    *(uint8_t*)0x7fff001fed85 = t486;
    *(uint8_t*)0x7fff001fed84 = t487;
    *(uint8_t*)0x7fff001fed83 = t488;
    *(uint8_t*)0x7fff001fed82 = t489;
    *(uint8_t*)0x7fff001fed81 = t490;
    *(uint64_t*)0x7fff001fed80 = v5102;

    // 0x1426d04d8: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t491;
    *(uint8_t*)0x7fff001fed7e = t492;
    *(uint8_t*)0x7fff001fed7d = t493;
    *(uint8_t*)0x7fff001fed7c = t494;
    *(uint8_t*)0x7fff001fed7b = t495;
    *(uint8_t*)0x7fff001fed7a = t496;
    *(uint8_t*)0x7fff001fed79 = t497;
    *(uint64_t*)0x7fff001fed78 = v5115;

    // 0x1426d04ed: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0xd7;
    *(uint8_t*)0x7fff001ff00e = 0xff;
    *(uint8_t*)0x7fff001ff00d = 0xbe;
    *(uint8_t*)0x7fff001ff00c = 0x32;
    *(uint8_t*)0x7fff001ff00b = 0x15;
    *(uint8_t*)0x7fff001ff00a = 0x90;
    *(uint8_t*)0x7fff001ff009 = 0xb5;
    *(uint64_t*)0x7fff001ff008 = v4971;

    // 0x1426d0507: cmp rbx, rax
    *(bytes<0>*)<sym> = t498;

    // 0x1426d0535: and r10d, esi
    *(bytes<0>*)<sym> = t499;

    // 0x1426d053b: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t500;
    *(uint8_t*)0x7fff001fedce = t501;
    *(uint8_t*)0x7fff001fedcd = t502;
    *(uint8_t*)0x7fff001fedcc = t503;
    *(uint8_t*)0x7fff001fedcb = t504;
    *(uint8_t*)0x7fff001fedca = t505;
    *(uint8_t*)0x7fff001fedc9 = t506;
    *(uint64_t*)0x7fff001fedc8 = v5223;

    // 0x1426d0614: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5483;

    // 0x1426d0640: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5530;

    // 0x1426d0673: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t507;
    *(uint8_t*)0x7fff001fed0e = t508;
    *(uint8_t*)0x7fff001fed0d = t509;
    *(uint8_t*)0x7fff001fed0c = t510;
    *(uint8_t*)0x7fff001fed0b = t511;
    *(uint8_t*)0x7fff001fed0a = t512;
    *(uint8_t*)0x7fff001fed09 = t513;
    *(uint64_t*)0x7fff001fed08 = v5601;

    // 0x1426d075b: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5869;

    // 0x1426d0769: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0xee;
    *(uint8_t*)0x7fff001fed9e = 0xbd;
    *(uint8_t*)0x7fff001fed9d = 0xf7;
    *(uint8_t*)0x7fff001fed9c = 0x13;
    *(uint64_t*)0x7fff001fed98 = v5886;

    // 0x1426d07b1: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xf4;
    *(uint8_t*)0x7fff001feda6 = 0x62;
    *(uint8_t*)0x7fff001feda5 = 0xa6;
    *(uint8_t*)0x7fff001feda4 = 0xdb;
    *(uint64_t*)0x7fff001feda0 = v5973;

    // 0x1426d07c8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5997;

    // 0x1426d091b: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6395;

    // 0x1426d098a: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6466;

    // 0x1426d0991: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t514;
    *(uint8_t*)0x7fff001fed1e = t515;
    *(uint8_t*)0x7fff001fed1d = t516;
    *(uint8_t*)0x7fff001fed1c = t517;
    *(uint8_t*)0x7fff001fed1b = t518;
    *(uint8_t*)0x7fff001fed1a = t519;
    *(uint8_t*)0x7fff001fed19 = t520;
    *(uint64_t*)0x7fff001fed18 = v6574;

    // 0x1426d09c9: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t521;
    *(uint8_t*)0x7fff001fedb6 = t522;
    *(uint8_t*)0x7fff001fedb5 = t523;
    *(uint8_t*)0x7fff001fedb4 = t524;
    *(uint8_t*)0x7fff001fedb3 = t504;
    *(uint8_t*)0x7fff001fedb2 = t505;
    *(uint8_t*)0x7fff001fedb1 = t506;
    *(uint64_t*)0x7fff001fedb0 = v6633;

    // 0x1426d09d4: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t525;
    *(uint8_t*)0x7fff001fee26 = t526;
    *(uint8_t*)0x7fff001fee25 = t527;
    *(uint8_t*)0x7fff001fee24 = t528;
    *(uint8_t*)0x7fff001fee23 = t529;
    *(uint8_t*)0x7fff001fee22 = t530;
    *(uint8_t*)0x7fff001fee21 = t531;
    *(uint64_t*)0x7fff001fee20 = v6655;

    // 0x1426d09ed: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6694;

    // 0x1426d09fb: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6716;

    // 0x1426d0a09: mov eax, edi
    *(bytes<0>*)<sym> = t532;

    // 0x1426d0a0b: and eax, 0x862442
    *(bytes<0>*)<sym> = t533;

    // 0x1426d0a10: add eax, eax
    *(bytes<0>*)<sym> = t534;

    // 0x1426d0a17: lea r14d, [rdi + rcx]
    *(bytes<0>*)<sym> = t535;

    // 0x1426d0a21: and r14d, r12d
    *(bytes<0>*)<sym> = t536;

    // 0x1426d0a24: neg eax
    *(bytes<0>*)<sym> = t537;

    // 0x1426d0a26: lea r13d, [rdi + rax]
    *(bytes<0>*)<sym> = t538;

    // 0x1426d0a2a: add r13d, 0x1862442
    *(bytes<0>*)<sym> = t539;

    // 0x1426d0a31: and r13d, r12d
    *(bytes<0>*)<sym> = t540;

    // 0x1426d0a42: and r8d, 0x19252d7
    *(bytes<0>*)<sym> = t541;

    // 0x1426d0a4c: cmp r14d, ecx
    *(bytes<0>*)<sym> = t542;

    // 0x1426d0a55: cmp r13d, r14d
    *(bytes<0>*)<sym> = t543;

    // 0x1426d0a5b: add r9d, r10d
    *(bytes<0>*)<sym> = t544;

    // 0x1426d0a63: lea ecx, [r9 + rsi]
    *(bytes<0>*)<sym> = t545;

    // 0x1426d0a6a: and r15d, r12d
    *(bytes<0>*)<sym> = t546;

    // 0x1426d0a6d: sub ecx, r8d
    *(bytes<0>*)<sym> = t547;

    // 0x1426d0a70: sub ecx, ebx
    *(bytes<0>*)<sym> = t548;

    // 0x1426d0a74: and edx, r12d
    *(bytes<0>*)<sym> = t549;

    // 0x1426d0a8c: and r14d, 0x24d4
    *(bytes<0>*)<sym> = t550;

    // 0x1426d0a95: cmp r15d, esi
    *(bytes<0>*)<sym> = t551;

    // 0x1426d0a9e: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t552;

    // 0x1426d0aa9: and r12d, r10d
    *(bytes<0>*)<sym> = t553;

    // 0x1426d0aac: or r12d, eax
    *(bytes<0>*)<sym> = t554;

    // 0x1426d0aaf: add r8d, ebx
    *(bytes<0>*)<sym> = t555;

    // 0x1426d0ab2: neg r8d
    *(bytes<0>*)<sym> = t556;

    // 0x1426d0ab7: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t557;

    // 0x1426d0ac1: and eax, ebx
    *(bytes<0>*)<sym> = t558;

    // 0x1426d0ac5: cmp edx, r15d
    *(bytes<0>*)<sym> = t559;

    // 0x1426d0acc: or esi, eax
    *(bytes<0>*)<sym> = t560;

    // 0x1426d0ace: or esi, r14d
    *(bytes<0>*)<sym> = t561;

    // 0x1426d0ad1: add r12d, r13d
    *(bytes<0>*)<sym> = t562;

    // 0x1426d0ad4: sub r12d, esi
    *(bytes<0>*)<sym> = t563;

    // 0x1426d0ae4: add r12d, 0x326a
    *(bytes<0>*)<sym> = t564;

    // 0x1426d0b10: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t565;
    *(uint8_t*)0x7fff001fed26 = t566;
    *(uint8_t*)0x7fff001fed25 = t567;
    *(uint8_t*)0x7fff001fed24 = t568;
    *(uint8_t*)0x7fff001fed23 = t569;
    *(uint8_t*)0x7fff001fed22 = t570;
    *(uint8_t*)0x7fff001fed21 = t571;
    *(uint64_t*)0x7fff001fed20 = v7160;

    // 0x1426d0b1c: mov edx, edi
    *(bytes<0>*)<sym> = t532;

    // 0x1426d0b1e: and edx, ecx
    *(bytes<0>*)<sym> = t572;

    // 0x1426d0b2d: mov eax, r15d
    *(bytes<0>*)<sym> = t573;

    // 0x1426d0b30: or eax, r9d
    *(bytes<0>*)<sym> = t574;

    // 0x1426d0b33: lea esi, [rdi - 1]
    *(bytes<0>*)<sym> = t575;

    // 0x1426d0b39: and esi, ecx
    *(bytes<0>*)<sym> = t576;

    // 0x1426d0b3e: cmp esi, ecx
    *(bytes<0>*)<sym> = t577;

    // 0x1426d0b46: cmp edx, esi
    *(bytes<0>*)<sym> = t578;

    // 0x1426d0b4b: add r15d, r12d
    *(bytes<0>*)<sym> = t579;

    // 0x1426d0b4e: lea r14d, [r15 + r9]
    *(bytes<0>*)<sym> = t580;

    // 0x1426d0b55: sub r14d, eax
    *(bytes<0>*)<sym> = t581;

    // 0x1426d0b58: sub r14d, ecx
    *(bytes<0>*)<sym> = t582;

    // 0x1426d0b62: mov r8d, r10d
    *(bytes<0>*)<sym> = t583;

    // 0x1426d0b65: and r8d, 0x7fffff
    *(bytes<0>*)<sym> = t584;

    // 0x1426d0b74: and r11d, edx
    *(bytes<0>*)<sym> = t585;

    // 0x1426d0b7a: and esi, edx
    *(bytes<0>*)<sym> = t586;

    // 0x1426d0b7f: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t587;
    *(uint8_t*)0x7fff001fed2e = t588;
    *(uint8_t*)0x7fff001fed2d = t589;
    *(uint8_t*)0x7fff001fed2c = t590;
    *(uint8_t*)0x7fff001fed2b = t591;
    *(uint8_t*)0x7fff001fed2a = t592;
    *(uint8_t*)0x7fff001fed29 = t593;
    *(uint64_t*)0x7fff001fed28 = v7333;

    // 0x1426d0b88: cmp r11d, r9d
    *(bytes<0>*)<sym> = t594;

    // 0x1426d0b8e: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = t595;

    // 0x1426d0b9e: and esi, r12d
    *(bytes<0>*)<sym> = t596;

    // 0x1426d0ba1: or esi, edx
    *(bytes<0>*)<sym> = t597;

    // 0x1426d0ba8: cmp edi, r11d
    *(bytes<0>*)<sym> = t598;

    // 0x1426d0bae: add eax, ecx
    *(bytes<0>*)<sym> = t599;

    // 0x1426d0bb0: neg eax
    *(bytes<0>*)<sym> = t600;

    // 0x1426d0bb4: test eax, 0x7fe001
    *(bytes<0>*)<sym> = t601;

    // 0x1426d0bbd: and esi, ecx
    *(bytes<0>*)<sym> = t602;

    // 0x1426d0bbf: or esi, edx
    *(bytes<0>*)<sym> = t603;

    // 0x1426d0bc4: sub eax, esi
    *(bytes<0>*)<sym> = t604;

    // 0x1426d0bc6: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t605;
    *(uint8_t*)0x7fff001fed36 = t606;
    *(uint8_t*)0x7fff001fed35 = t607;
    *(uint8_t*)0x7fff001fed34 = t608;
    *(uint8_t*)0x7fff001fed33 = t609;
    *(uint8_t*)0x7fff001fed32 = t610;
    *(uint8_t*)0x7fff001fed31 = t611;
    *(uint64_t*)0x7fff001fed30 = v7469;

    // 0x1426d0c01: mov ecx, r9d
    *(bytes<0>*)<sym> = t612;

    // 0x1426d0c1c: movzx edx, sil
    *(bytes<0>*)<sym> = t613;
    *(bytes<0>*)<sym> = t614;

    // 0x1426d0c3e: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t615;
    *(uint8_t*)0x7fff001fed96 = t616;
    *(uint8_t*)0x7fff001fed95 = t617;
    *(uint8_t*)0x7fff001fed94 = t618;
    *(uint8_t*)0x7fff001fed93 = t619;
    *(uint8_t*)0x7fff001fed92 = t620;
    *(uint8_t*)0x7fff001fed91 = t621;
    *(uint64_t*)0x7fff001fed90 = v7608;

    // 0x1426d0c94: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t622;
    *(uint8_t*)0x7fff001fede6 = t623;
    *(uint8_t*)0x7fff001fede5 = t624;
    *(uint8_t*)0x7fff001fede4 = t625;
    *(uint8_t*)0x7fff001fede3 = t626;
    *(uint8_t*)0x7fff001fede2 = t627;
    *(uint8_t*)0x7fff001fede1 = t628;
    *(uint64_t*)0x7fff001fede0 = v7722;

    // 0x1426d0cb4: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t629;
    *(uint8_t*)0x7fff001fed8e = t630;
    *(uint8_t*)0x7fff001fed8d = t631;
    *(uint8_t*)0x7fff001fed8c = t632;
    *(uint8_t*)0x7fff001fed8b = t633;
    *(uint8_t*)0x7fff001fed8a = t634;
    *(uint8_t*)0x7fff001fed89 = t635;
    *(uint64_t*)0x7fff001fed88 = v7753;

    // 0x1426d0d46: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t636;
    *(uint8_t*)0x7fff001fedfe = t637;
    *(uint8_t*)0x7fff001fedfd = t638;
    *(uint8_t*)0x7fff001fedfc = t639;
    *(uint8_t*)0x7fff001fedfb = t640;
    *(uint8_t*)0x7fff001fedfa = t641;
    *(uint8_t*)0x7fff001fedf9 = t642;
    *(uint64_t*)0x7fff001fedf8 = v7872;

    // 0x1426d0d63: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t643;
    *(uint8_t*)0x7fff001fedee = t644;
    *(uint8_t*)0x7fff001feded = t645;
    *(uint8_t*)0x7fff001fedec = t646;
    *(uint8_t*)0x7fff001fedeb = t647;
    *(uint8_t*)0x7fff001fedea = t648;
    *(uint8_t*)0x7fff001fede9 = t649;
    *(uint64_t*)0x7fff001fede8 = v7903;

    // 0x1426d0d8b: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t650;
    *(uint8_t*)0x7fff001fed66 = t651;
    *(uint8_t*)0x7fff001fed65 = t652;
    *(uint8_t*)0x7fff001fed64 = t653;
    *(uint8_t*)0x7fff001fed63 = t654;
    *(uint8_t*)0x7fff001fed62 = t655;
    *(uint8_t*)0x7fff001fed61 = t656;
    *(uint64_t*)0x7fff001fed60 = v7968;

    // 0x1426d0d95: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v7825;

    // 0x1426d0dbf: mov eax, ebx
    *(bytes<0>*)<sym> = t657;

    // 0x1426d0dc1: and eax, 0x3ff800
    *(bytes<0>*)<sym> = t658;

    // 0x1426d0dcc: mov ecx, ebx
    *(bytes<0>*)<sym> = t657;

    // 0x1426d0dce: and ecx, r10d
    *(bytes<0>*)<sym> = t659;

    // 0x1426d0dd1: lea r9d, [rcx + rcx*2]
    *(bytes<0>*)<sym> = t660;

    // 0x1426d0dd5: shr eax, 0xb
    *(bytes<0>*)<sym> = t661;

    // 0x1426d0dd8: lea r12d, [rax + rax*2]
    *(bytes<0>*)<sym> = t662;

    // 0x1426d0ddf: shl edx, 0xb
    *(bytes<0>*)<sym> = t663;

    // 0x1426d0de2: add edx, r9d
    *(bytes<0>*)<sym> = t664;

    // 0x1426d0ded: and r13d, eax
    *(bytes<0>*)<sym> = t665;

    // 0x1426d0df2: and esi, r10d
    *(bytes<0>*)<sym> = t666;

    // 0x1426d0df5: shl esi, 4
    *(bytes<0>*)<sym> = t667;

    // 0x1426d0df8: shl edx, 4
    *(bytes<0>*)<sym> = t668;

    // 0x1426d0e00: and edx, ecx
    *(bytes<0>*)<sym> = t669;

    // 0x1426d0e08: or edx, esi
    *(bytes<0>*)<sym> = t670;

    // 0x1426d0e0d: shr edi, 0x12
    *(bytes<0>*)<sym> = t671;

    // 0x1426d0e10: shr r12d, 0xb
    *(bytes<0>*)<sym> = t672;

    // 0x1426d0e17: shr ecx, 0x16
    *(bytes<0>*)<sym> = t673;

    // 0x1426d0e1a: and ecx, 1
    *(bytes<0>*)<sym> = t674;

    // 0x1426d0e1d: lea ebx, [rcx + r14*2]
    *(bytes<0>*)<sym> = t675;

    // 0x1426d0e21: and ebx, r10d
    *(bytes<0>*)<sym> = t676;

    // 0x1426d0e24: lea ecx, [rbx + rbx*2]
    *(bytes<0>*)<sym> = t677;

    // 0x1426d0e27: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = t678;
    *(uint8_t*)0x7fff001fed9a = t679;
    *(uint8_t*)0x7fff001fed99 = t680;
    *(uint32_t*)0x7fff001fed98 = v8219;

    // 0x1426d0e2d: shr r14d, 0xa
    *(bytes<0>*)<sym> = t681;

    // 0x1426d0e31: and r14d, r10d
    *(bytes<0>*)<sym> = t682;

    // 0x1426d0e34: lea ebx, [r14 + r14*2]
    *(bytes<0>*)<sym> = t683;

    // 0x1426d0e38: mov dword ptr [rbp - 0x1c], ebx
    *(uint8_t*)0x7fff001fee17 = t684;
    *(uint8_t*)0x7fff001fee16 = t685;
    *(uint8_t*)0x7fff001fee15 = t686;
    *(uint8_t*)0x7fff001fee14 = t687;
    *(uint32_t*)0x7fff001fee14 = v8245;

    // 0x1426d0e3b: shl ebx, 0xb
    *(bytes<0>*)<sym> = t688;

    // 0x1426d0e3e: add ebx, ecx
    *(bytes<0>*)<sym> = t689;

    // 0x1426d0e42: and ecx, eax
    *(bytes<0>*)<sym> = t690;

    // 0x1426d0e44: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = t691;
    *(uint8_t*)0x7fff001feda2 = t692;
    *(uint8_t*)0x7fff001feda1 = t693;
    *(uint32_t*)0x7fff001feda0 = v8274;

    // 0x1426d0e4a: cmp r13d, r9d
    *(bytes<0>*)<sym> = t694;

    // 0x1426d0e4d: adc ebx, r12d
    *(bytes<0>*)<sym> = t695;

    // 0x1426d0e52: and ecx, eax
    *(bytes<0>*)<sym> = t696;

    // 0x1426d0e54: mov dword ptr [rbp - 0x88], ecx
    *(uint8_t*)0x7fff001fedab = t697;
    *(uint8_t*)0x7fff001fedaa = t698;
    *(uint8_t*)0x7fff001feda9 = t699;
    *(uint32_t*)0x7fff001feda8 = v8308;

    // 0x1426d0e5d: and r9d, r10d
    *(bytes<0>*)<sym> = t700;

    // 0x1426d0e60: shl r9d, 4
    *(bytes<0>*)<sym> = t701;

    // 0x1426d0e64: shl ebx, 4
    *(bytes<0>*)<sym> = t702;

    // 0x1426d0e67: and ebx, r15d
    *(bytes<0>*)<sym> = t703;

    // 0x1426d0e6a: or ebx, r9d
    *(bytes<0>*)<sym> = t704;

    // 0x1426d0e6d: or edi, ebx
    *(bytes<0>*)<sym> = t705;

    // 0x1426d0e6f: cmp edx, esi
    *(bytes<0>*)<sym> = t706;

    // 0x1426d0e71: adc edi, 0
    *(bytes<0>*)<sym> = t707;

    // 0x1426d0e74: and eax, edi
    *(bytes<0>*)<sym> = t708;

    // 0x1426d0e76: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = t709;
    *(uint8_t*)0x7fff001fedb2 = t710;
    *(uint8_t*)0x7fff001fedb1 = t711;
    *(uint32_t*)0x7fff001fedb0 = v8390;

    // 0x1426d0e79: shl edi, 0x16
    *(bytes<0>*)<sym> = t712;

    // 0x1426d0e7c: or edi, edx
    *(bytes<0>*)<sym> = t713;

    // 0x1426d0e81: and r12d, 0x7ffff0
    *(bytes<0>*)<sym> = t714;

    // 0x1426d0e8f: add eax, 0x18d524
    *(bytes<0>*)<sym> = t715;

    // 0x1426d0e9a: and eax, r15d
    *(bytes<0>*)<sym> = t716;

    // 0x1426d0e9d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t717;
    *(uint8_t*)0x7fff001fee26 = t718;
    *(uint8_t*)0x7fff001fee25 = t719;
    *(uint8_t*)0x7fff001fee24 = t720;
    *(uint8_t*)0x7fff001fee23 = t721;
    *(uint8_t*)0x7fff001fee22 = t722;
    *(uint8_t*)0x7fff001fee21 = t723;
    *(uint64_t*)0x7fff001fee20 = v8447;

    // 0x1426d0ec7: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d0ecc: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x1426d0edb: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d0ee2: mov dword ptr [rbp - 0xb8], r15d
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1426d0ef7: add edi, edx
    *(bytes<0>*)<sym> = t724;

    // 0x1426d0f02: cmp r11d, edx
    *(bytes<0>*)<sym> = 0xff8db6be;

    // 0x1426d0f09: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8633;

    // 0x1426d0f18: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1426d0f24: cmp r15d, 0x268be2
    *(bytes<0>*)<sym> = t725;

    // 0x1426d0f2e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8681;

    // 0x1426d0f32: and edi, eax
    *(bytes<0>*)<sym> = t726;

    // 0x1426d0f36: cmp r12d, edi
    *(bytes<0>*)<sym> = t727;

    // 0x1426d0f3c: mov dword ptr [rbp - 4], eax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = t728;
    *(uint32_t*)0x7fff001fee2c = t729;

    // 0x1426d0f46: shr eax, 1
    *(bytes<0>*)<sym> = t730;

    // 0x1426d0f52: shr ecx, 0x12
    *(bytes<0>*)<sym> = t731;

    // 0x1426d0f57: cmp ebx, r11d
    *(bytes<0>*)<sym> = t732;

    // 0x1426d0f5e: cmp ebx, r9d
    *(bytes<0>*)<sym> = t733;

    // 0x1426d0f61: adc esi, ecx
    *(bytes<0>*)<sym> = t734;

    // 0x1426d0f66: shr ecx, 0xb
    *(bytes<0>*)<sym> = t735;

    // 0x1426d0f71: cmp dword ptr [rbp - 0x98], ebx
    *(bytes<0>*)<sym> = t736;

    // 0x1426d0f7b: cmp r12d, ebx
    *(bytes<0>*)<sym> = t737;

    // 0x1426d0f7e: adc edi, ecx
    *(bytes<0>*)<sym> = t738;

    // 0x1426d0f87: shr ecx, 0x15
    *(bytes<0>*)<sym> = t739;

    // 0x1426d0f91: lea ecx, [rcx + r11*4]
    *(bytes<0>*)<sym> = t740;

    // 0x1426d0f95: and ecx, r10d
    *(bytes<0>*)<sym> = t741;

    // 0x1426d0f98: lea ebx, [rcx + rcx*2]
    *(bytes<0>*)<sym> = t742;

    // 0x1426d0f9b: shr r11d, 9
    *(bytes<0>*)<sym> = t743;

    // 0x1426d0f9f: and r11d, 0x1ff
    *(bytes<0>*)<sym> = t744;

    // 0x1426d0fa6: lea ecx, [r11 + r11*2]
    *(bytes<0>*)<sym> = t745;

    // 0x1426d0faa: shl ecx, 0xb
    *(bytes<0>*)<sym> = t746;

    // 0x1426d0fad: add ecx, ebx
    *(bytes<0>*)<sym> = t747;

    // 0x1426d0faf: add ecx, edi
    *(bytes<0>*)<sym> = t748;

    // 0x1426d0fb1: and r10d, ecx
    *(bytes<0>*)<sym> = t749;

    // 0x1426d0fb4: shl ecx, 4
    *(bytes<0>*)<sym> = t750;

    // 0x1426d0fbc: and ecx, edi
    *(bytes<0>*)<sym> = t751;

    // 0x1426d0fbe: shl r10d, 4
    *(bytes<0>*)<sym> = t752;

    // 0x1426d0fc2: add ecx, r10d
    *(bytes<0>*)<sym> = t753;

    // 0x1426d0fc5: add ecx, esi
    *(bytes<0>*)<sym> = t754;

    // 0x1426d0fc9: shl ecx, 0x15
    *(bytes<0>*)<sym> = t755;

    // 0x1426d0fcc: or ecx, eax
    *(bytes<0>*)<sym> = t756;

    // 0x1426d0fce: add edx, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t729;

    // 0x1426d0fd3: add edx, ecx
    *(bytes<0>*)<sym> = t757;

    // 0x1426d0fd9: lea eax, [r9 + rdx]
    *(bytes<0>*)<sym> = t758;

    // 0x1426d0fdd: add eax, 0x1e45b0
    *(bytes<0>*)<sym> = t759;

    // 0x1426d0feb: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t760;
    *(uint8_t*)0x7fff001fee26 = t761;
    *(uint8_t*)0x7fff001fee25 = t762;
    *(uint8_t*)0x7fff001fee24 = t763;
    *(uint8_t*)0x7fff001fee23 = t764;
    *(uint8_t*)0x7fff001fee22 = t765;
    *(uint8_t*)0x7fff001fee21 = t766;
    *(uint64_t*)0x7fff001fee20 = v9014;

    // 0x1426d0fef: and edi, 0x3ffffc
    *(bytes<0>*)<sym> = t767;

    // 0x1426d0ffa: and ebx, eax
    *(bytes<0>*)<sym> = t768;

    // 0x1426d0ffc: and ecx, eax
    *(bytes<0>*)<sym> = t769;

    // 0x1426d0ffe: lea r15d, [rdx + r9]
    *(bytes<0>*)<sym> = t770;

    // 0x1426d1002: and r15d, eax
    *(bytes<0>*)<sym> = t771;

    // 0x1426d1005: and esi, eax
    *(bytes<0>*)<sym> = t772;

    // 0x1426d1021: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9097;

    // 0x1426d1027: test r13d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d1046: cmp r13d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d1058: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d106e: test r14d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d1088: cmp dword ptr [rbp - 0xc0], r13d
    *(bytes<0>*)<sym> = 0xffa87039;

    // 0x1426d109a: shr edi, 2
    *(bytes<0>*)<sym> = t773;

    // 0x1426d109f: cmp ebx, r13d
    *(bytes<0>*)<sym> = t774;

    // 0x1426d10a5: and eax, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t775;

    // 0x1426d10a8: add edx, r11d
    *(bytes<0>*)<sym> = t776;

    // 0x1426d10b0: and edx, ebx
    *(bytes<0>*)<sym> = t777;

    // 0x1426d10b4: cmp ecx, edx
    *(bytes<0>*)<sym> = t778;

    // 0x1426d10ce: mov qword ptr [r14 + rcx], rdx
    *(uint8_t*)0x7fff001fed4f = 0xb6;
    *(uint8_t*)0x7fff001fed4e = 0x62;
    *(uint8_t*)0x7fff001fed4d = 0x17;
    *(uint8_t*)0x7fff001fed4c = 0xc;
    *(uint8_t*)0x7fff001fed4b = 0x8c;
    *(uint8_t*)0x7fff001fed4a = 0xd7;
    *(uint8_t*)0x7fff001fed49 = 0x71;
    *(uint64_t*)0x7fff001fed48 = v9356;

    // 0x1426d10d2: or ebx, eax
    *(bytes<0>*)<sym> = t779;

    // 0x1426d10d6: cmp esi, 0x75d577
    *(bytes<0>*)<sym> = t780;

    // 0x1426d10e1: cmp r15d, r13d
    *(bytes<0>*)<sym> = t781;

    // 0x1426d10f2: mov qword ptr [r14], r15
    *(uint8_t*)0x7fff001fee47 = t782;
    *(uint8_t*)0x7fff001fee46 = t783;
    *(uint8_t*)0x7fff001fee45 = t784;
    *(uint8_t*)0x7fff001fee44 = t785;
    *(uint8_t*)0x7fff001fee43 = t786;
    *(uint8_t*)0x7fff001fee42 = t787;
    *(uint8_t*)0x7fff001fee41 = t788;
    *(uint64_t*)0x7fff001fee40 = v9413;

    // 0x1426d10fc: mov qword ptr [r14 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t789;
    *(uint8_t*)0x7fff001fee4e = t790;
    *(uint8_t*)0x7fff001fee4d = t791;
    *(uint8_t*)0x7fff001fee4c = t792;
    *(uint8_t*)0x7fff001fee4b = t793;
    *(uint8_t*)0x7fff001fee4a = t794;
    *(uint8_t*)0x7fff001fee49 = t795;
    *(uint64_t*)0x7fff001fee48 = v9426;

    // 0x1426d1107: mov qword ptr [r14 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t796;
    *(uint8_t*)0x7fff001fee96 = t797;
    *(uint8_t*)0x7fff001fee95 = t798;
    *(uint8_t*)0x7fff001fee94 = t799;
    *(uint8_t*)0x7fff001fee93 = t800;
    *(uint8_t*)0x7fff001fee92 = t801;
    *(uint8_t*)0x7fff001fee91 = t802;
    *(uint64_t*)0x7fff001fee90 = v9439;

    // 0x1426d110f: mov qword ptr [r14 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t803;
    *(uint8_t*)0x7fff001fef36 = t804;
    *(uint8_t*)0x7fff001fef35 = t805;
    *(uint8_t*)0x7fff001fef34 = t806;
    *(uint8_t*)0x7fff001fef33 = t807;
    *(uint8_t*)0x7fff001fef32 = t808;
    *(uint8_t*)0x7fff001fef31 = t809;
    *(uint64_t*)0x7fff001fef30 = v9452;

    // 0x1426d111d: mov qword ptr [r14 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t810;
    *(uint8_t*)0x7fff001fef66 = t811;
    *(uint8_t*)0x7fff001fef65 = t812;
    *(uint8_t*)0x7fff001fef64 = t813;
    *(uint8_t*)0x7fff001fef63 = t814;
    *(uint8_t*)0x7fff001fef62 = t815;
    *(uint8_t*)0x7fff001fef61 = t816;
    *(uint64_t*)0x7fff001fef60 = v9465;

    // 0x1426d1128: mov qword ptr [r14 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t817;
    *(uint8_t*)0x7fff001fef96 = t818;
    *(uint8_t*)0x7fff001fef95 = t819;
    *(uint8_t*)0x7fff001fef94 = t820;
    *(uint8_t*)0x7fff001fef93 = t821;
    *(uint8_t*)0x7fff001fef92 = t822;
    *(uint8_t*)0x7fff001fef91 = t823;
    *(uint64_t*)0x7fff001fef90 = v9478;

    // 0x1426d1133: mov qword ptr [r14 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t824;
    *(uint8_t*)0x7fff001fef9e = t825;
    *(uint8_t*)0x7fff001fef9d = t826;
    *(uint8_t*)0x7fff001fef9c = t827;
    *(uint8_t*)0x7fff001fef9b = t828;
    *(uint8_t*)0x7fff001fef9a = t829;
    *(uint8_t*)0x7fff001fef99 = t830;
    *(uint64_t*)0x7fff001fef98 = v9491;

    // 0x1426d1141: mov qword ptr [r14 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t831;
    *(uint8_t*)0x7fff001fefb6 = t832;
    *(uint8_t*)0x7fff001fefb5 = t833;
    *(uint8_t*)0x7fff001fefb4 = t834;
    *(uint8_t*)0x7fff001fefb3 = t835;
    *(uint8_t*)0x7fff001fefb2 = t836;
    *(uint8_t*)0x7fff001fefb1 = t837;
    *(uint64_t*)0x7fff001fefb0 = v9504;

    // 0x1426d114b: and ecx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t838;

    // 0x1426d114e: or ecx, eax
    *(bytes<0>*)<sym> = t839;

    // 0x1426d1160: add edi, ebx
    *(bytes<0>*)<sym> = t840;

    // 0x1426d1162: lea eax, [rcx + rdi]
    *(bytes<0>*)<sym> = t841;

    // 0x1426d1165: add eax, 0xd149
    *(bytes<0>*)<sym> = t842;

    // 0x1426d1182: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t843;
    *(uint8_t*)0x7fff001fefde = t844;
    *(uint8_t*)0x7fff001fefdd = t845;
    *(uint8_t*)0x7fff001fefdc = t846;
    *(uint8_t*)0x7fff001fefdb = t847;
    *(uint8_t*)0x7fff001fefda = t848;
    *(uint8_t*)0x7fff001fefd9 = t849;
    *(uint64_t*)0x7fff001fefd8 = v9614;

    // 0x1426d11c3: mov qword ptr [r14 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x41;
    *(uint8_t*)0x7fff001fefe1 = 0x26;
    *(uint64_t*)0x7fff001fefe0 = v9680;

    // 0x14043d597: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xd5;
    *(uint64_t*)0x7fff001fee38 = 0x14043d59c;

    // 0x14043d5a4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xd5;
    *(uint64_t*)0x7fff001feff8 = 0x14043d5a8;

    // 0xd7ffbe321590b5d0: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t850;
    *(uint8_t*)0xd7ffbe321590b5d0 = t850;

    // 0xd7ffbe321590b5d2: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t851;
    *(uint8_t*)0xd7ffbe321590b5d0 = t851;

    // 0xd7ffbe321590b5d4: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t852;
    *(uint8_t*)0xd7ffbe321590b5d0 = t852;

    // 0xd7ffbe321590b5d6: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t853;
    *(uint8_t*)0xd7ffbe321590b5d0 = t853;

    // 0xd7ffbe321590b5d8: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t854;
    *(uint8_t*)0xd7ffbe321590b5d0 = t854;

    // 0xd7ffbe321590b5da: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t855;
    *(uint8_t*)0xd7ffbe321590b5d0 = t855;

    // 0xd7ffbe321590b5dc: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t856;
    *(uint8_t*)0xd7ffbe321590b5d0 = t856;

    // 0xd7ffbe321590b5de: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t857;
    *(uint8_t*)0xd7ffbe321590b5d0 = t857;

    // 0xd7ffbe321590b5e0: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t858;
    *(uint8_t*)0xd7ffbe321590b5d0 = t858;

    // 0xd7ffbe321590b5e2: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t859;
    *(uint8_t*)0xd7ffbe321590b5d0 = t859;

    // 0xd7ffbe321590b5e4: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t860;
    *(uint8_t*)0xd7ffbe321590b5d0 = t860;

    // 0xd7ffbe321590b5e6: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t861;
    *(uint8_t*)0xd7ffbe321590b5d0 = t861;

    // 0xd7ffbe321590b5e8: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t862;
    *(uint8_t*)0xd7ffbe321590b5d0 = t862;

    // 0xd7ffbe321590b5ea: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t863;
    *(uint8_t*)0xd7ffbe321590b5d0 = t863;

    // 0xd7ffbe321590b5ec: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t864;
    *(uint8_t*)0xd7ffbe321590b5d0 = t864;

    // 0xd7ffbe321590b5ee: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t865;
    *(uint8_t*)0xd7ffbe321590b5d0 = t865;

    // 0xd7ffbe321590b5f0: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t866;
    *(uint8_t*)0xd7ffbe321590b5d0 = t866;

    // 0xd7ffbe321590b5f2: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t867;
    *(uint8_t*)0xd7ffbe321590b5d0 = t867;

    // 0xd7ffbe321590b5f4: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t868;
    *(uint8_t*)0xd7ffbe321590b5d0 = t868;

    // 0xd7ffbe321590b5f6: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t869;
    *(uint8_t*)0xd7ffbe321590b5d0 = t869;

    // 0xd7ffbe321590b5f8: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t870;
    *(uint8_t*)0xd7ffbe321590b5d0 = t870;

    // 0xd7ffbe321590b5fa: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t871;
    *(uint8_t*)0xd7ffbe321590b5d0 = t871;

    // 0xd7ffbe321590b5fc: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t872;
    *(uint8_t*)0xd7ffbe321590b5d0 = t872;

    // 0xd7ffbe321590b5fe: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t873;
    *(uint8_t*)0xd7ffbe321590b5d0 = t873;

    // 0xd7ffbe321590b600: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t874;
    *(uint8_t*)0xd7ffbe321590b5d0 = t874;

    // 0xd7ffbe321590b602: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t875;
    *(uint8_t*)0xd7ffbe321590b5d0 = t875;

    // 0xd7ffbe321590b604: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t876;
    *(uint8_t*)0xd7ffbe321590b5d0 = t876;

    // 0xd7ffbe321590b606: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t877;
    *(uint8_t*)0xd7ffbe321590b5d0 = t877;

    // 0xd7ffbe321590b608: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t878;
    *(uint8_t*)0xd7ffbe321590b5d0 = t878;

    // 0xd7ffbe321590b60a: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t879;
    *(uint8_t*)0xd7ffbe321590b5d0 = t879;

    // 0xd7ffbe321590b60c: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t880;
    *(uint8_t*)0xd7ffbe321590b5d0 = t880;

    // 0xd7ffbe321590b60e: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t881;
    *(uint8_t*)0xd7ffbe321590b5d0 = t881;

    // 0xd7ffbe321590b610: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t882;
    *(uint8_t*)0xd7ffbe321590b5d0 = t882;

    // 0xd7ffbe321590b612: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t883;
    *(uint8_t*)0xd7ffbe321590b5d0 = t883;

    // 0xd7ffbe321590b614: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t884;
    *(uint8_t*)0xd7ffbe321590b5d0 = t884;

    // 0xd7ffbe321590b616: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t885;
    *(uint8_t*)0xd7ffbe321590b5d0 = t885;

    // 0xd7ffbe321590b618: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t886;
    *(uint8_t*)0xd7ffbe321590b5d0 = t886;

    // 0xd7ffbe321590b61a: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t887;
    *(uint8_t*)0xd7ffbe321590b5d0 = t887;

    // 0xd7ffbe321590b61c: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t888;
    *(uint8_t*)0xd7ffbe321590b5d0 = t888;

    // 0xd7ffbe321590b61e: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t889;
    *(uint8_t*)0xd7ffbe321590b5d0 = t889;

    // 0xd7ffbe321590b620: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t890;
    *(uint8_t*)0xd7ffbe321590b5d0 = t890;

    // 0xd7ffbe321590b622: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t891;
    *(uint8_t*)0xd7ffbe321590b5d0 = t891;

    // 0xd7ffbe321590b624: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t892;
    *(uint8_t*)0xd7ffbe321590b5d0 = t892;
```
