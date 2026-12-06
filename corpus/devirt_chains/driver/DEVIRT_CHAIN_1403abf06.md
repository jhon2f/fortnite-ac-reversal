# Devirtualized pseudocode — chain driver_1403abf06

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403abf06` |
| seed | `0xaca91912690f76a` |
| insns_emulated | `1474` |
| expected_insns | `1330` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1300 |
| raw mem_writes | 1933 |
| stmts after lifting | 3233 |
| constant-only writes before fold | 1783 |
| constant-only writes after fold  | 1783 |
| byte-stores coalesced | 215 |
| stmts killed by DCE | 1043 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x21ad7d4647644a01
   r13 = 0x0
   rsp = 0x7fff001fee10
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v2980 ^ v2978)
    t2 = (v2982 * v2978)
    t3 = (v2993 >> 0x3c)
    t4 = (v3002 >> 0x20)
    t5 = (v3004 >> (zext<64>(extract<7:0>(v2995)) & 0x3f))
    t6 = (v3020 ^ v3018)
    t7 = (v3022 * v3018)
    t8 = (v3033 >> 0x3c)
    t9 = (v3042 >> 0x20)
   t10 = (v3044 >> (zext<64>(extract<7:0>(v3035)) & 0x3f))
   t11 = (v3011 ^ v2989)
   t12 = (v3058 * v2978)
   t13 = (v3051 ^ v3029)
   t14 = (v3069 * v3018)
   t15 = (v3076 ^ v3065)
   t16 = (v3114 ^ v3101)
   t17 = (v3116 * v3101)
   t18 = (v3127 >> 0x3c)
   t19 = (v3136 >> 0x20)
   t20 = (v3138 >> (zext<64>(extract<7:0>(v3129)) & 0x3f))
   t21 = (v3145 ^ v3123)
   t22 = (v3152 * v3101)
   t23 = (v3159 ^ v3065)
   t24 = (v3197 ^ v3195)
   t25 = (v3199 * v3195)
   t26 = (v3210 >> 0x3c)
   t27 = (v3219 >> 0x20)
   t28 = (v3221 >> (zext<64>(extract<7:0>(v3212)) & 0x3f))
   t29 = (v3228 ^ v3206)
   t30 = (v3235 * v3195)
   t31 = (v3242 ^ v3065)
   t32 = (v3580 ^ v3578)
   t33 = (v3584 * v3578)
   t34 = (v3595 >> 0x3c)
   t35 = (v3604 >> 0x20)
   t36 = (v3606 >> (zext<64>(extract<7:0>(v3597)) & 0x3f))
   t37 = (v3613 ^ v3591)
   t38 = (v3620 * v3578)
   t39 = (v3635 ^ v3633)
   t40 = (v3637 * v3633)
   t41 = (v3648 >> 0x3c)
   t42 = (v3657 >> 0x20)
   t43 = (v3659 >> (zext<64>(extract<7:0>(v3650)) & 0x3f))
   t44 = (v3666 ^ v3644)
   t45 = (v3673 * v3633)
   t46 = (v3680 ^ v3631)
   t47 = concat(0x0, ((v3739 == 1) ? 0x1 : 0x0))
   t48 = (v3758 ^ v3745)
   t49 = (v3760 * v3745)
   t50 = (v3771 >> 0x3c)
   t51 = (v3780 >> 0x20)
   t52 = (v3782 >> (zext<64>(extract<7:0>(v3773)) & 0x3f))
   t53 = (v3789 ^ v3767)
   t54 = (v3796 * v3745)
   t55 = (v3803 ^ v3631)
   t56 = concat(0x7c7cade36b54bd, ((v3833 == 1) ? 0x1 : 0x0))
   t57 = (v3839 ^ v3837)
   t58 = (v3841 * v3837)
   t59 = (v3854 >> 0x3c)
   t60 = (v3863 >> 0x20)
   t61 = (v3865 >> (zext<64>(extract<7:0>(v3856)) & 0x3f))
   t62 = (v3872 ^ v3848)
   t63 = zext<?>(v3886)
   t64 = concat(extract<63:8>(v3887), (((v3739 == 1) ? 0x1 : 0x0) & ((v3833 == 1) ? 0x1 : 0x0)))
   t65 = concat(extract<63:8>(v3887), 0x0)
   t66 = (v3879 * v3852)
   t67 = (v3903 ^ v3631)
   t68 = concat(0x0, ((v3929 == 1) ? 0x1 : 0x0))
   t69 = concat(0x0, (((v3929 == 1) ? 0x1 : 0x0) & ((v3833 == 1) ? 0x1 : 0x0)))
   t70 = concat(0x0, ((v3095 == 1) ? 0x1 : 0x0))
   t71 = concat(0x0, (((v3095 == 1) ? 0x1 : 0x0) & ((v3261 == 1) ? 0x1 : 0x0)))
   t72 = concat(0x0, ((((v3095 == 1) ? 0x1 : 0x0) & ((v3261 == 1) ? 0x1 : 0x0)) & ((v3189 == 1) ? 0x1 : 0x0)))
   t73 = zext<?>(v4081)
   t74 = zext<?>(v4084)
   t75 = (v4137 | v4103)
   t76 = (v4166 * v4164)
   t77 = extract<127:64>((zext<?>(v4166) * 0x588cb38aa659ea96))
   t78 = (v4177 * v4157)
   t79 = (v4175 + v4179)
   t80 = (v4202 * v4157)
   t81 = (v4210 * v4208)
   t82 = extract<127:64>((zext<?>(v4210) * 0x66d08de5ef6bd1b2))
   t83 = (v4217 + v4204)
   t84 = (v4212 + v4365)
   t85 = ((v4386 + v4219) + zext<?>(v4369))
   t86 = (v4449 + v4173)
   t87 = ((v4470 + v4194) + zext<?>(v4453))
   t88 = (v5241 * v5237)
   t89 = (v5229 + v5243)
   t90 = (v5255 * v5239)
   t91 = (v5274 + v5257)
   t92 = (v5477 ^ v5473)
   t93 = (v5479 * v5473)
   t94 = (v5490 >> 0x3c)
   t95 = (v5499 >> 0x20)
   t96 = (v5501 >> (zext<64>(extract<7:0>(v5492)) & 0x3f))
   t97 = (v5508 ^ v5486)
   t98 = (v5525 * v5473)
   t99 = (v5538 ^ v5542)
  t100 = (v5544 * v5542)
  t101 = (v5555 >> 0x3c)
  t102 = (v5564 >> 0x20)
  t103 = (v5566 >> (zext<64>(extract<7:0>(v5557)) & 0x3f))
  t104 = (v5573 ^ v5551)
  t105 = (v5589 ^ v5587)
  t106 = (v5591 * v5587)
  t107 = (v5602 >> 0x3c)
  t108 = (v5611 >> 0x20)
  t109 = (v5613 >> (zext<64>(extract<7:0>(v5604)) & 0x3f))
  t110 = (v5580 * v5542)
  t111 = (v5620 ^ v5598)
  t112 = (v5631 * v5587)
  t113 = (v4871 + v5693)
  t114 = (v5536 ^ v5627)
  t115 = (v5768 + v5750)
  t116 = (v5638 ^ v5627)
  t117 = (v5785 ^ v5778)
  t118 = concat(0x0, ((v5799 == 0) ? 0x1 : 0x0))
  t119 = (v5540 ^ v5814)
  t120 = (v5818 * v5814)
  t121 = (v5829 >> 0x3c)
  t122 = (v5838 >> 0x20)
  t123 = (v5840 >> (zext<64>(extract<7:0>(v5831)) & 0x3f))
  t124 = (v5847 ^ v5825)
  t125 = (v5863 * v5814)
  t126 = (v5870 ^ v5627)
  t127 = (v5881 ^ v5874)
  t128 = concat(0x0, ((v5895 == 0) ? 0x1 : 0x0))
  t129 = (v5890 | v5794)
  t130 = concat(0x0, ((v5922 == 1) ? 0x1 : 0x0))
  t131 = (v5928 ^ v5926)
  t132 = (v5930 * v5926)
  t133 = (v5941 >> 0x3c)
  t134 = (v5950 >> 0x20)
  t135 = (v5952 >> (zext<64>(extract<7:0>(v5943)) & 0x3f))
  t136 = (v5959 ^ v5937)
  t137 = (v5966 * v5926)
  t138 = (v5973 ^ v5627)
  t139 = concat(0x0, ((v5999 == 0) ? 0x1 : 0x0))
  t140 = concat(0x0, ((v5999 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v6007)
  t142 = concat(0x935d361b3b6932, ((v3189 == 1) ? 0x1 : 0x0))
  t143 = concat(0x935d361b3b6932, (((v3189 == 1) ? 0x1 : 0x0) & ((v3095 == 1) ? 0x1 : 0x0)))
  t144 = concat(0x935d361b3b6932, ((((v3189 == 1) ? 0x1 : 0x0) & ((v3095 == 1) ? 0x1 : 0x0)) & ((v3261 == 1) ? 0x1 : 0x0)))
  t145 = zext<?>(v6031)
  t146 = (v6036 ^ v6034)
  t147 = (v6038 * v6034)
  t148 = (v6049 >> 0x3c)
  t149 = (v6058 >> 0x20)
  t150 = (v6060 >> (zext<64>(extract<7:0>(v6051)) & 0x3f))
  t151 = zext<?>(v6075)
  t152 = zext<?>(v6078)
  t153 = (v6067 ^ v6045)
  t154 = (v6086 * v6034)
  t155 = (v6093 ^ v3065)
  t156 = (v5770 * v6008)
  t157 = (v6119 - v6104)
  t158 = (v6129 + v6104)
  t159 = (v6097 - v6133)
  t160 = (v6149 + v6141)
  t161 = (v6151 * v6079)
  t162 = (v6199 + v6133)
  t163 = (v6275 - v6214)
  t164 = (v6289 - v6214)
  t165 = (v6291 - v6285)
  t166 = (v6307 + v6299)
  t167 = (v6328 ^ v6326)
  t168 = (v6330 * v6326)
  t169 = (v6341 >> 0x3c)
  t170 = (v6350 >> 0x20)
  t171 = (v6352 >> (zext<64>(extract<7:0>(v6343)) & 0x3f))
  t172 = (v6359 ^ v6337)
  t173 = (v6366 * v6326)
  t174 = (v6373 ^ v3631)
  t175 = (v6399 - v6214)
  t176 = (v6401 - v6285)
  t177 = (v6214 + v6417)
  t178 = -(v6427)
  t179 = (v6462 + v6454)
  t180 = (v6214 + v4533)
  t181 = (v6472 + v6417)
  t182 = (v6496 + v6488)
  t183 = (v6531 * v6533)
  t184 = (v6535 + v5693)
  t185 = (v6541 * v6008)
  t186 = (v6572 + v6549)
  t187 = (v6566 - v6574)
  t188 = (v6576 + v6557)
  t189 = (v6079 | v6592)
  t190 = (v6539 + v6533)
  t191 = (v6612 - v6549)
  t192 = (v6616 * v6594)
  t193 = (v6584 - v6624)
  t194 = (v6636 + v6628)
  t195 = (v6568 - v6574)
  t196 = (v6646 - v6624)
  t197 = (v6658 - v6654)
  t198 = (v6674 + v6666)
  t199 = (v6684 * v6533)
  t200 = (v6707 & 0xffffffffffffff00)
  t201 = (v6709 | v6716)
  t202 = (v6725 * v6718)
  t203 = (v6727 + v6614)
  t204 = (v6686 + v6614)
  t205 = (v6731 - v6549)
  t206 = (v6768 - v6624)
  t207 = (v6739 - v6549)
  t208 = (v6784 - v6624)
  t209 = (v6549 + v6749)
  t210 = (v6800 + v6624)
  t211 = (v6776 - v6654)
  t212 = (v6792 - v6654)
  t213 = (v6808 + v6654)
  t214 = (v6900 | v5801)
  t215 = (v6001 | v6902)
  t216 = (v6909 | v4011)
  t217 = (v6959 | v6592)
  t218 = (v6966 | v4103)
  t219 = (v7327 | v7329)
  t220 = (v7421 - v7423)
  t221 = (v7439 * v7419)
  t222 = (v7441 - v7423)
  t223 = (v7445 - v7435)
  t224 = (v7475 * v7423)
  t225 = (v7481 * v7423)
  t226 = (v7423 + v7467)
  t227 = (v7477 - v7467)
  t228 = (v7483 - v7467)
  t229 = (v7631 | v6079)
  t230 = (v7661 * v7654)
  t231 = (v7667 + v7663)
  t232 = (v7669 * v3273)
  t233 = concat(extract<63:8>(v7749), 0x0)
  t234 = (v7755 * v7753)
  t235 = (v7761 * v7753)
  t236 = (v7763 + v7747)
  t237 = (v7775 | v7329)
  t238 = (v7767 * v7779)
  t239 = (v7797 + v7757)
  t240 = (v7880 * v7842)
  t241 = extract<127:64>((zext<?>(v7880) * 0x615f4987a3b4354a))
  t242 = (v7850 * v7331)
  t243 = (v7883 + v7887)
  t244 = (v7882 + v7811)
  t245 = ((v7891 + v7828) + zext<?>(v7901))
  t246 = (v7915 + v7899)
  t247 = ((v7925 + v7907) + zext<?>(v7919))
  t248 = (v7970 * v7974)
  t249 = (v7980 * v7976)
  t250 = (v7986 * v7976)
  t251 = (v7982 + v7974)
  t252 = (v8000 * v7974)
  t253 = (v8002 + v7988)
  t254 = (v8006 * v8014)
  t255 = (v7992 + v8016)
  t256 = (v7988 - v8016)
  t257 = (v8036 * v7974)
  t258 = (v8042 * v7974)
  t259 = (v8048 * v7974)
  t260 = (v8038 + v8028)
  t261 = (v8044 + v8028)
  t262 = (v8050 + v8028)
  t263 = (v8020 + v8078)
  t264 = (v8054 - v8078)
  t265 = (v8062 - v8078)
  t266 = (v8070 - v8078)
  t267 = (v8260 * v8014)
  t268 = -(v8268)
  t269 = (v8314 + v8298)
  t270 = (v8339 * v2956)
  t271 = (v8346 * v7654)
  t272 = (v8350 + v5257)
  t273 = (v8426 * v5695)
  t274 = (v8428 + v6749)
  t275 = -(v8939)
  t276 = (v8966 * v8939)
  t277 = (v8939 + v8962)
  t278 = (v8968 - v8962)
  t279 = (v9147 + v5750)
  t280 = (v9149 * v9157)
  t281 = (v9163 - v9159)
  t282 = (v9175 + v9159)
  t283 = (v9187 - v9179)
  t284 = (v9197 + v9189)
  t285 = (v9211 - v9179)
  t286 = (v9235 - v9179)
  t287 = (v9263 + v9261)
  t288 = (v9179 + v4533)
  t289 = (v9297 + v9289)
  t290 = (v9332 * v9157)
  t291 = (v9338 * v9157)
  t292 = (v9344 + v9340)
  t293 = (v9340 - v9354)
  t294 = (v9366 + v9358)
  t295 = (v9368 * v6079)
  t296 = (v9358 - v9376)
  t297 = (v9388 + v9380)
  t298 = (v9380 - v9398)
  t299 = (v9410 + v9402)
  t300 = (v9446 + v9436)
  t301 = (v9334 + v2857)
  t302 = (v9460 + v9354)
  t303 = (v9468 + v9376)
  t304 = (v9476 + v9398)
  t305 = (v9508 + v7235)
  t306 = (v9524 + v9516)
  t307 = zext<?>(v9586)
  t308 = (v9619 * v9834)
  t309 = (v9840 >> 0x20)
  t310 = (v9849 >> 0x3c)
  t311 = (v9842 >> (zext<64>(extract<7:0>(v9851)) & 0x3f))
  t312 = (v9858 ^ v9836)
  t313 = (v9867 * v9834)
  t314 = (v9874 ^ v9830)
  t315 = (v9885 * v9878)
  t316 = (v9891 ^ v9887)
  t317 = concat(extract<63:8>(v9893), 0x0)
  t318 = concat(extract<63:8>(v9893), 0x8)
  t319 = extract<63:56>(v2048)
  t320 = extract<55:48>(v2048)
  t321 = extract<47:40>(v2048)
  t322 = extract<39:32>(v2048)
  t323 = extract<31:24>(v2048)
  t324 = extract<23:16>(v2048)
  t325 = extract<15:8>(v2048)
  t326 = extract<63:56>(v2050)
  t327 = extract<55:48>(v2050)
  t328 = extract<47:40>(v2050)
  t329 = extract<39:32>(v2050)
  t330 = extract<31:24>(v2050)
  t331 = extract<23:16>(v2050)
  t332 = extract<15:8>(v2050)
  t333 = extract<63:56>(v2054)
  t334 = extract<55:48>(v2054)
  t335 = extract<47:40>(v2054)
  t336 = extract<39:32>(v2054)
  t337 = extract<31:24>(v2054)
  t338 = extract<23:16>(v2054)
  t339 = extract<15:8>(v2054)
  t340 = extract<63:56>(v2058)
  t341 = extract<55:48>(v2058)
  t342 = extract<47:40>(v2058)
  t343 = extract<39:32>(v2058)
  t344 = extract<31:24>(v2058)
  t345 = extract<23:16>(v2058)
  t346 = extract<15:8>(v2058)
  t347 = extract<63:56>(v2056)
  t348 = extract<55:48>(v2056)
  t349 = extract<47:40>(v2056)
  t350 = extract<39:32>(v2056)
  t351 = extract<31:24>(v2056)
  t352 = extract<23:16>(v2056)
  t353 = extract<15:8>(v2056)
  t354 = extract<63:56>(v2051)
  t355 = extract<55:48>(v2051)
  t356 = extract<47:40>(v2051)
  t357 = extract<39:32>(v2051)
  t358 = extract<31:24>(v2051)
  t359 = extract<23:16>(v2051)
  t360 = extract<15:8>(v2051)
  t361 = extract<63:56>(v2053)
  t362 = extract<55:48>(v2053)
  t363 = extract<47:40>(v2053)
  t364 = extract<39:32>(v2053)
  t365 = extract<31:24>(v2053)
  t366 = extract<23:16>(v2053)
  t367 = extract<15:8>(v2053)
  t368 = extract<63:56>(v2055)
  t369 = extract<55:48>(v2055)
  t370 = extract<47:40>(v2055)
  t371 = extract<39:32>(v2055)
  t372 = extract<31:24>(v2055)
  t373 = extract<23:16>(v2055)
  t374 = extract<15:8>(v2055)
  t375 = extract<63:56>(v2057)
  t376 = extract<55:48>(v2057)
  t377 = extract<47:40>(v2057)
  t378 = extract<39:32>(v2057)
  t379 = extract<31:24>(v2057)
  t380 = extract<23:16>(v2057)
  t381 = extract<15:8>(v2057)
  t382 = extract<63:56>(v2403)
  t383 = extract<55:48>(v2403)
  t384 = extract<47:40>(v2403)
  t385 = extract<39:32>(v2403)
  t386 = extract<31:24>(v2403)
  t387 = extract<23:16>(v2403)
  t388 = extract<15:8>(v2403)
  t389 = extract<63:56>(v2059)
  t390 = extract<55:48>(v2059)
  t391 = extract<47:40>(v2059)
  t392 = extract<39:32>(v2059)
  t393 = extract<31:24>(v2059)
  t394 = extract<23:16>(v2059)
  t395 = extract<15:8>(v2059)
  t396 = extract<63:56>(v2049)
  t397 = extract<55:48>(v2049)
  t398 = extract<47:40>(v2049)
  t399 = extract<39:32>(v2049)
  t400 = extract<31:24>(v2049)
  t401 = extract<23:16>(v2049)
  t402 = extract<15:8>(v2049)
  t403 = (v3080 - v3087)
  t404 = extract<63:56>(v2956)
  t405 = extract<55:48>(v2956)
  t406 = extract<47:40>(v2956)
  t407 = extract<39:32>(v2956)
  t408 = extract<31:24>(v2956)
  t409 = extract<23:16>(v2956)
  t410 = extract<15:8>(v2956)
  t411 = extract<63:56>(v3065)
  t412 = extract<55:48>(v3065)
  t413 = extract<47:40>(v3065)
  t414 = extract<39:32>(v3065)
  t415 = extract<31:24>(v3065)
  t416 = extract<23:16>(v3065)
  t417 = extract<15:8>(v3065)
  t418 = (v3174 - v3181)
  t419 = (v3246 - v3253)
  t420 = (v3717 - v3724)
  t421 = extract<63:56>(v3582)
  t422 = extract<55:48>(v3582)
  t423 = extract<47:40>(v3582)
  t424 = extract<39:32>(v3582)
  t425 = extract<31:24>(v3582)
  t426 = extract<23:16>(v3582)
  t427 = extract<15:8>(v3582)
  t428 = extract<63:56>(v3631)
  t429 = extract<55:48>(v3631)
  t430 = extract<47:40>(v3631)
  t431 = extract<39:32>(v3631)
  t432 = extract<31:24>(v3631)
  t433 = extract<23:16>(v3631)
  t434 = extract<15:8>(v3631)
  t435 = (v3807 - v3825)
  t436 = extract<31:0>(v3743)
  t437 = (v3907 - v3914)
  t438 = ((((v3095 == 1) ? 0x1 : 0x0) & ((v3261 == 1) ? 0x1 : 0x0)) & ((v3189 == 1) ? 0x1 : 0x0))
  t439 = zext<?>(v4080)
  t440 = (v4081 & 0x1)
  t441 = extract<63:56>(v4085)
  t442 = extract<55:48>(v4085)
  t443 = extract<47:40>(v4085)
  t444 = extract<39:32>(v4085)
  t445 = extract<31:24>(v4084)
  t446 = extract<23:16>(v4084)
  t447 = extract<15:8>(v4084)
  t448 = extract<63:56>(v4103)
  t449 = extract<55:48>(v4103)
  t450 = extract<47:40>(v4103)
  t451 = extract<39:32>(v4103)
  t452 = extract<63:56>(v4157)
  t453 = extract<55:48>(v4157)
  t454 = extract<47:40>(v4157)
  t455 = extract<39:32>(v4157)
  t456 = extract<31:24>(v4157)
  t457 = extract<23:16>(v4157)
  t458 = extract<15:8>(v4157)
  t459 = extract<63:56>(v4367)
  t460 = extract<55:48>(v4367)
  t461 = extract<47:40>(v4367)
  t462 = extract<39:32>(v4367)
  t463 = extract<31:24>(v4367)
  t464 = extract<23:16>(v4367)
  t465 = extract<15:8>(v4367)
  t466 = extract<63:56>(v4388)
  t467 = extract<55:48>(v4388)
  t468 = extract<47:40>(v4388)
  t469 = extract<39:32>(v4388)
  t470 = extract<31:24>(v4388)
  t471 = extract<23:16>(v4388)
  t472 = extract<15:8>(v4388)
  t473 = extract<63:56>(v4451)
  t474 = extract<55:48>(v4451)
  t475 = extract<47:40>(v4451)
  t476 = extract<39:32>(v4451)
  t477 = extract<31:24>(v4451)
  t478 = extract<23:16>(v4451)
  t479 = extract<15:8>(v4451)
  t480 = extract<63:56>(v4472)
  t481 = extract<55:48>(v4472)
  t482 = extract<47:40>(v4472)
  t483 = extract<39:32>(v4472)
  t484 = extract<31:24>(v4472)
  t485 = extract<23:16>(v4472)
  t486 = extract<15:8>(v4472)
  t487 = extract<63:56>(v4516)
  t488 = extract<55:48>(v4516)
  t489 = extract<47:40>(v4516)
  t490 = extract<39:32>(v4516)
  t491 = extract<31:24>(v4516)
  t492 = extract<23:16>(v4516)
  t493 = extract<15:8>(v4516)
  t494 = extract<63:56>(v4546)
  t495 = extract<55:48>(v4546)
  t496 = extract<47:40>(v4546)
  t497 = extract<39:32>(v4546)
  t498 = extract<31:24>(v4546)
  t499 = extract<23:16>(v4546)
  t500 = extract<15:8>(v4546)
  t501 = extract<63:56>(v4611)
  t502 = extract<55:48>(v4611)
  t503 = extract<47:40>(v4611)
  t504 = extract<39:32>(v4611)
  t505 = extract<31:24>(v4611)
  t506 = extract<23:16>(v4611)
  t507 = extract<15:8>(v4611)
  t508 = extract<63:56>(v4650)
  t509 = extract<55:48>(v4650)
  t510 = extract<47:40>(v4650)
  t511 = extract<39:32>(v4650)
  t512 = extract<31:24>(v4650)
  t513 = extract<23:16>(v4650)
  t514 = extract<15:8>(v4650)
  t515 = extract<63:56>(v4691)
  t516 = extract<55:48>(v4691)
  t517 = extract<47:40>(v4691)
  t518 = extract<39:32>(v4691)
  t519 = extract<31:24>(v4691)
  t520 = extract<23:16>(v4691)
  t521 = extract<15:8>(v4691)
  t522 = extract<63:56>(v4769)
  t523 = extract<55:48>(v4769)
  t524 = extract<47:40>(v4769)
  t525 = extract<39:32>(v4769)
  t526 = extract<31:24>(v4769)
  t527 = extract<23:16>(v4769)
  t528 = extract<15:8>(v4769)
  t529 = extract<63:56>(v5257)
  t530 = extract<55:48>(v5257)
  t531 = extract<47:40>(v5257)
  t532 = extract<39:32>(v5257)
  t533 = extract<31:24>(v5257)
  t534 = extract<23:16>(v5257)
  t535 = extract<15:8>(v5257)
  t536 = extract<63:56>(v5278)
  t537 = extract<55:48>(v5278)
  t538 = extract<47:40>(v5278)
  t539 = extract<39:32>(v5278)
  t540 = extract<31:24>(v5278)
  t541 = extract<23:16>(v5278)
  t542 = extract<15:8>(v5278)
  t543 = extract<63:56>(v5695)
  t544 = extract<55:48>(v5695)
  t545 = extract<47:40>(v5695)
  t546 = extract<39:32>(v5695)
  t547 = extract<31:24>(v5695)
  t548 = extract<23:16>(v5695)
  t549 = extract<15:8>(v5695)
  t550 = extract<63:56>(v5750)
  t551 = extract<55:48>(v5750)
  t552 = extract<47:40>(v5750)
  t553 = extract<39:32>(v5750)
  t554 = extract<31:24>(v5750)
  t555 = extract<23:16>(v5750)
  t556 = extract<15:8>(v5750)
  t557 = (v5977 - v5984)
  t558 = (extract<31:0>(v6005) & extract<31:0>(v5924))
  t559 = extract<31:0>(v6024)
  t560 = ((((v3189 == 1) ? 0x1 : 0x0) & ((v3095 == 1) ? 0x1 : 0x0)) & ((v3261 == 1) ? 0x1 : 0x0))
  t561 = zext<?>(v6074)
  t562 = (v6075 & 0x1)
  t563 = extract<63:56>(v6008)
  t564 = extract<55:48>(v6008)
  t565 = extract<47:40>(v6008)
  t566 = extract<39:32>(v6008)
  t567 = extract<31:24>(v6007)
  t568 = extract<23:16>(v6007)
  t569 = extract<15:8>(v6007)
  t570 = extract<63:56>(v6079)
  t571 = extract<55:48>(v6079)
  t572 = extract<47:40>(v6079)
  t573 = extract<39:32>(v6079)
  t574 = extract<31:24>(v6078)
  t575 = extract<23:16>(v6078)
  t576 = extract<15:8>(v6078)
  t577 = extract<63:56>(v6377)
  t578 = extract<55:48>(v6377)
  t579 = extract<47:40>(v6377)
  t580 = extract<39:32>(v6377)
  t581 = extract<31:24>(v6377)
  t582 = extract<23:16>(v6377)
  t583 = extract<15:8>(v6377)
  t584 = extract<63:56>(v6512)
  t585 = extract<55:48>(v6512)
  t586 = extract<47:40>(v6512)
  t587 = extract<39:32>(v6512)
  t588 = extract<31:24>(v6512)
  t589 = extract<23:16>(v6512)
  t590 = extract<15:8>(v6512)
  t591 = extract<63:56>(v6594)
  t592 = extract<55:48>(v6594)
  t593 = extract<47:40>(v6594)
  t594 = extract<39:32>(v6594)
  t595 = extract<31:24>(v6594)
  t596 = extract<23:16>(v6594)
  t597 = extract<15:8>(v6594)
  t598 = extract<63:56>(v7235)
  t599 = extract<55:48>(v7235)
  t600 = extract<47:40>(v7235)
  t601 = extract<39:32>(v7235)
  t602 = extract<31:24>(v7235)
  t603 = extract<23:16>(v7235)
  t604 = extract<15:8>(v7235)
  t605 = extract<63:56>(v6892)
  t606 = extract<55:48>(v6892)
  t607 = extract<47:40>(v6892)
  t608 = extract<39:32>(v6892)
  t609 = extract<31:24>(v6892)
  t610 = extract<23:16>(v6892)
  t611 = extract<15:8>(v6892)
  t612 = extract<63:56>(v7539)
  t613 = extract<55:48>(v7539)
  t614 = extract<47:40>(v7539)
  t615 = extract<39:32>(v7539)
  t616 = extract<31:24>(v7539)
  t617 = extract<23:16>(v7539)
  t618 = extract<15:8>(v7539)
  t619 = extract<63:56>(v7677)
  t620 = extract<55:48>(v7677)
  t621 = extract<47:40>(v7677)
  t622 = extract<39:32>(v7677)
  t623 = extract<31:24>(v7677)
  t624 = extract<23:16>(v7677)
  t625 = extract<15:8>(v7677)
  t626 = extract<63:56>(v7692)
  t627 = extract<55:48>(v7692)
  t628 = extract<47:40>(v7692)
  t629 = extract<39:32>(v7692)
  t630 = extract<31:24>(v7692)
  t631 = extract<23:16>(v7692)
  t632 = extract<15:8>(v7692)
  t633 = extract<63:56>(v7779)
  t634 = extract<55:48>(v7779)
  t635 = extract<47:40>(v7779)
  t636 = extract<39:32>(v7779)
  t637 = extract<31:24>(v7779)
  t638 = extract<23:16>(v7779)
  t639 = extract<15:8>(v7779)
  t640 = extract<63:56>(v7331)
  t641 = extract<55:48>(v7331)
  t642 = extract<47:40>(v7331)
  t643 = extract<39:32>(v7331)
  t644 = extract<31:24>(v7331)
  t645 = extract<23:16>(v7331)
  t646 = extract<15:8>(v7331)
  t647 = extract<63:56>(v7801)
  t648 = extract<55:48>(v7801)
  t649 = extract<47:40>(v7801)
  t650 = extract<39:32>(v7801)
  t651 = extract<31:24>(v7801)
  t652 = extract<23:16>(v7801)
  t653 = extract<15:8>(v7801)
  t654 = extract<63:56>(v7927)
  t655 = extract<55:48>(v7927)
  t656 = extract<47:40>(v7927)
  t657 = extract<39:32>(v7927)
  t658 = extract<31:24>(v7927)
  t659 = extract<23:16>(v7927)
  t660 = extract<15:8>(v7927)
  t661 = extract<63:56>(v7917)
  t662 = extract<55:48>(v7917)
  t663 = extract<47:40>(v7917)
  t664 = extract<39:32>(v7917)
  t665 = extract<31:24>(v7917)
  t666 = extract<23:16>(v7917)
  t667 = extract<15:8>(v7917)
  t668 = extract<63:56>(v8172)
  t669 = extract<55:48>(v8172)
  t670 = extract<47:40>(v8172)
  t671 = extract<39:32>(v8172)
  t672 = extract<31:24>(v8172)
  t673 = extract<23:16>(v8172)
  t674 = extract<15:8>(v8172)
  t675 = extract<63:56>(v8318)
  t676 = extract<55:48>(v8318)
  t677 = extract<47:40>(v8318)
  t678 = extract<39:32>(v8318)
  t679 = extract<31:24>(v8318)
  t680 = extract<23:16>(v8318)
  t681 = extract<15:8>(v8318)
  t682 = extract<63:56>(v8354)
  t683 = extract<55:48>(v8354)
  t684 = extract<47:40>(v8354)
  t685 = extract<39:32>(v8354)
  t686 = extract<31:24>(v8354)
  t687 = extract<23:16>(v8354)
  t688 = extract<15:8>(v8354)
  t689 = extract<63:56>(v8432)
  t690 = extract<55:48>(v8432)
  t691 = extract<47:40>(v8432)
  t692 = extract<39:32>(v8432)
  t693 = extract<31:24>(v8432)
  t694 = extract<23:16>(v8432)
  t695 = extract<15:8>(v8432)
  t696 = extract<63:56>(v8833)
  t697 = extract<55:48>(v8833)
  t698 = extract<47:40>(v8833)
  t699 = extract<39:32>(v8833)
  t700 = extract<31:24>(v8833)
  t701 = extract<23:16>(v8833)
  t702 = extract<15:8>(v8833)
  t703 = extract<63:56>(v8992)
  t704 = extract<55:48>(v8992)
  t705 = extract<47:40>(v8992)
  t706 = extract<39:32>(v8992)
  t707 = extract<31:24>(v8992)
  t708 = extract<23:16>(v8992)
  t709 = extract<15:8>(v8992)
  t710 = extract<63:56>(v9313)
  t711 = extract<55:48>(v9313)
  t712 = extract<47:40>(v9313)
  t713 = extract<39:32>(v9313)
  t714 = extract<31:24>(v9313)
  t715 = extract<23:16>(v9313)
  t716 = extract<15:8>(v9313)
  t717 = concat(v7949, v7950, v7951, v7952, v7953, v7954, v7955, v7956, v7960, v7961, v7962, v7963, v7964, v7965, v7966, v7967)
  t718 = extract<63:56>(v9599)
  t719 = extract<55:48>(v9599)
  t720 = extract<47:40>(v9599)
  t721 = extract<39:32>(v9599)
  t722 = extract<31:24>(v9599)
  t723 = extract<23:16>(v9599)
  t724 = extract<15:8>(v9599)
  t725 = extract<63:56>(v9574)
  t726 = extract<55:48>(v9574)
  t727 = extract<47:40>(v9574)
  t728 = extract<39:32>(v9574)
  t729 = extract<31:24>(v9574)
  t730 = extract<23:16>(v9574)
  t731 = extract<15:8>(v9574)
  t732 = extract<63:56>(v9597)
  t733 = extract<55:48>(v9597)
  t734 = extract<47:40>(v9597)
  t735 = extract<39:32>(v9597)
  t736 = extract<31:24>(v9597)
  t737 = extract<23:16>(v9597)
  t738 = extract<15:8>(v9597)
  t739 = extract<63:56>(v9572)
  t740 = extract<55:48>(v9572)
  t741 = extract<47:40>(v9572)
  t742 = extract<39:32>(v9572)
  t743 = extract<31:24>(v9572)
  t744 = extract<23:16>(v9572)
  t745 = extract<15:8>(v9572)
  t746 = extract<63:56>(v9582)
  t747 = extract<55:48>(v9582)
  t748 = extract<47:40>(v9582)
  t749 = extract<39:32>(v9582)
  t750 = extract<31:24>(v9582)
  t751 = extract<23:16>(v9582)
  t752 = extract<15:8>(v9582)
  t753 = extract<63:56>(v9615)
  t754 = extract<55:48>(v9615)
  t755 = extract<47:40>(v9615)
  t756 = extract<39:32>(v9615)
  t757 = extract<31:24>(v9615)
  t758 = extract<23:16>(v9615)
  t759 = extract<15:8>(v9615)
  t760 = extract<63:56>(v9613)
  t761 = extract<55:48>(v9613)
  t762 = extract<47:40>(v9613)
  t763 = extract<39:32>(v9613)
  t764 = extract<31:24>(v9613)
  t765 = extract<23:16>(v9613)
  t766 = extract<15:8>(v9613)
  t767 = (v9893 - 0x40)
  t768 = (v9893 - 0x320)
  t769 = extract<63:56>(v9832)
  t770 = extract<55:48>(v9832)
  t771 = extract<47:40>(v9832)
  t772 = extract<39:32>(v9832)
  t773 = extract<31:24>(v9832)
  t774 = extract<23:16>(v9832)
  t775 = extract<15:8>(v9832)
  t776 = extract<63:56>(v9893)
  t777 = extract<55:48>(v9893)
  t778 = extract<47:40>(v9893)
  t779 = extract<39:32>(v9893)
  t780 = extract<31:24>(v9893)
  t781 = extract<23:16>(v9893)
  t782 = extract<15:8>(v9893)
  t783 = extract<63:56>(v9830)
  t784 = extract<55:48>(v9830)
  t785 = extract<47:40>(v9830)
  t786 = extract<39:32>(v9830)
  t787 = extract<31:24>(v9830)
  t788 = extract<23:16>(v9830)
  t789 = extract<15:8>(v9830)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14223b318: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428d9cb6: mov rbp, rsp
    rbp = v2770;

    // 0x1428d9cc0: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1428d9d10: mov r11, rdx
    r11 = v2853;

    // 0x1428d9d13: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1428d9d73: mov r13, qword ptr [r12 + 0xf8]
    r13 = v2053;

    // 0x1428d9d7b: imul rcx, rbx
    rcx = v2948;

    // 0x1428d9d8f: mov rdx, r13
    rdx = v2956;

    // 0x1428d9d92: xor rdx, rax
    rdx = t1;

    // 0x1428d9d95: imul rdx, rax
    rdx = t2;

    // 0x1428d9d99: mov rcx, rdx
    rcx = v2989;

    // 0x1428d9d9c: shr rcx, 0x3c
    rcx = t3;

    // 0x1428d9da0: mov r14, rdx
    r14 = v2989;

    // 0x1428d9da3: shr r14, 0x20
    r14 = t4;

    // 0x1428d9da7: shr r14, cl
    r14 = t5;

    // 0x1428d9db4: mov r8, r13
    r8 = v2956;

    // 0x1428d9db7: xor r8, rdi
    r8 = t6;

    // 0x1428d9dba: imul r8, rdi
    r8 = t7;

    // 0x1428d9dbe: mov rcx, r8
    rcx = v3029;

    // 0x1428d9dc1: shr rcx, 0x3c
    rcx = t8;

    // 0x1428d9dc5: mov r9, r8
    r9 = v3029;

    // 0x1428d9dc8: shr r9, 0x20
    r9 = t9;

    // 0x1428d9dcc: shr r9, cl
    r9 = t10;

    // 0x1428d9dcf: xor r14, rdx
    r14 = t11;

    // 0x1428d9dd2: imul r14, rax
    r14 = t12;

    // 0x1428d9dd6: xor r9, r8
    r9 = t13;

    // 0x1428d9dd9: imul r9, rdi
    r9 = t14;

    // 0x1428d9ddd: xor r9, r14
    r9 = t15;

    // 0x1428d9dff: mov rdx, r13
    rdx = v2956;

    // 0x1428d9e02: xor rdx, rax
    rdx = t16;

    // 0x1428d9e05: imul rdx, rax
    rdx = t17;

    // 0x1428d9e09: mov rcx, rdx
    rcx = v3123;

    // 0x1428d9e0c: shr rcx, 0x3c
    rcx = t18;

    // 0x1428d9e10: mov rdi, rdx
    rdi = v3123;

    // 0x1428d9e13: shr rdi, 0x20
    rdi = t19;

    // 0x1428d9e17: shr rdi, cl
    rdi = t20;

    // 0x1428d9e1a: xor rdi, rdx
    rdi = t21;

    // 0x1428d9e1d: imul rdi, rax
    rdi = t22;

    // 0x1428d9e25: xor rdi, r14
    rdi = t23;

    // 0x1428d9e43: mov rdx, r13
    rdx = v2956;

    // 0x1428d9e46: xor rdx, rax
    rdx = t24;

    // 0x1428d9e49: imul rdx, rax
    rdx = t25;

    // 0x1428d9e4d: mov rcx, rdx
    rcx = v3206;

    // 0x1428d9e50: shr rcx, 0x3c
    rcx = t26;

    // 0x1428d9e54: mov rdi, rdx
    rdi = v3206;

    // 0x1428d9e57: shr rdi, 0x20
    rdi = t27;

    // 0x1428d9e5b: shr rdi, cl
    rdi = t28;

    // 0x1428d9e5e: xor rdi, rdx
    rdi = t29;

    // 0x1428d9e61: imul rdi, rax
    rdi = t30;

    // 0x1428d9e65: xor rdi, r14
    rdi = t31;

    // 0x1428d9e88: mov rdx, rcx
    rdx = v3267;

    // 0x1428d9e8b: mov r8, rcx
    r8 = v3267;

    // 0x1428d9e95: mov rcx, rdx
    rcx = v3282;

    // 0x1428d9e9c: mov rdi, rdx
    rdi = v3282;

    // 0x1428d9ead: mov r9, rdi
    r9 = v3318;

    // 0x1428d9eba: mov rdi, r8
    rdi = v3273;

    // 0x1428d9ec4: mov rcx, rdi
    rcx = v3335;

    // 0x1428d9ecb: mov rax, rdi
    rax = v3335;

    // 0x1428d9edf: mov r14, r9
    r14 = v3322;

    // 0x1428d9eec: mov rdi, r8
    rdi = v3273;

    // 0x1428d9eef: mov r9, r8
    r9 = v3273;

    // 0x1428d9f00: mov rcx, rdi
    rcx = v3408;

    // 0x1428d9f07: mov r8, rdi
    r8 = v3408;

    // 0x1428d9f46: mov rdi, r9
    rdi = v3388;

    // 0x1428d9f50: mov rcx, rdi
    rcx = v3502;

    // 0x1428d9f57: mov r8, rdi
    r8 = v3502;

    // 0x1428d9f80: mov rdi, rdx
    rdi = v3572;

    // 0x1428d9f83: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1428d9f95: mov rdx, rcx
    rdx = v3576;

    // 0x1428d9f98: mov r14, rcx
    r14 = v3576;

    // 0x1428d9f9b: xor rdx, rax
    rdx = t32;

    // 0x1428d9f9e: imul rdx, rax
    rdx = t33;

    // 0x1428d9fa2: mov rcx, rdx
    rcx = v3591;

    // 0x1428d9fa5: shr rcx, 0x3c
    rcx = t34;

    // 0x1428d9fa9: mov r8, rdx
    r8 = v3591;

    // 0x1428d9fac: shr r8, 0x20
    r8 = t35;

    // 0x1428d9fb0: shr r8, cl
    r8 = t36;

    // 0x1428d9fb3: xor r8, rdx
    r8 = t37;

    // 0x1428d9fb6: imul r8, rax
    r8 = t38;

    // 0x1428d9fba: mov r9, r8
    r9 = v3627;

    // 0x1428d9fc7: mov rdx, r14
    rdx = v3582;

    // 0x1428d9fca: xor rdx, rax
    rdx = t39;

    // 0x1428d9fcd: imul rdx, rax
    rdx = t40;

    // 0x1428d9fd1: mov rcx, rdx
    rcx = v3644;

    // 0x1428d9fd4: shr rcx, 0x3c
    rcx = t41;

    // 0x1428d9fd8: mov r8, rdx
    r8 = v3644;

    // 0x1428d9fdb: shr r8, 0x20
    r8 = t42;

    // 0x1428d9fdf: shr r8, cl
    r8 = t43;

    // 0x1428d9fe2: xor r8, rdx
    r8 = t44;

    // 0x1428d9fe5: imul r8, rax
    r8 = t45;

    // 0x1428d9fe9: mov r13, r11
    r13 = v2855;

    // 0x1428d9ff3: mov r11, rdi
    r11 = v3697;

    // 0x1428d9ffd: xor r8, r9
    r8 = t46;

    // 0x1428da00f: sete cl
    rcx = t47;

    // 0x1428da012: mov rdi, rcx
    rdi = v3741;

    // 0x1428da026: mov rdx, r14
    rdx = v3582;

    // 0x1428da029: xor rdx, rax
    rdx = t48;

    // 0x1428da02c: imul rdx, rax
    rdx = t49;

    // 0x1428da030: mov rcx, rdx
    rcx = v3767;

    // 0x1428da033: shr rcx, 0x3c
    rcx = t50;

    // 0x1428da037: mov r8, rdx
    r8 = v3767;

    // 0x1428da03a: shr r8, 0x20
    r8 = t51;

    // 0x1428da03e: shr r8, cl
    r8 = t52;

    // 0x1428da041: xor r8, rdx
    r8 = t53;

    // 0x1428da044: imul r8, rax
    r8 = t54;

    // 0x1428da048: xor r8, r9
    r8 = t55;

    // 0x1428da05f: sete al
    rax = t56;

    // 0x1428da06c: mov rdx, r14
    rdx = v3582;

    // 0x1428da06f: xor rdx, rcx
    rdx = t57;

    // 0x1428da072: imul rdx, rcx
    rdx = t58;

    // 0x1428da076: mov r14, rcx
    r14 = v3837;

    // 0x1428da079: mov rcx, rdx
    rcx = v3848;

    // 0x1428da07c: shr rcx, 0x3c
    rcx = t59;

    // 0x1428da080: mov r8, rdx
    r8 = v3848;

    // 0x1428da083: shr r8, 0x20
    r8 = t60;

    // 0x1428da087: shr r8, cl
    r8 = t61;

    // 0x1428da08a: xor r8, rdx
    r8 = t62;

    // 0x1428da08d: mov edx, edi
    rdx = t63;

    // 0x1428da08f: and dl, al
    rdx = t64;

    // 0x1428da091: and dl, r10b
    rdx = t65;

    // 0x1428da094: imul r8, r14
    r8 = t66;

    // 0x1428da098: xor r8, r9
    r8 = t67;

    // 0x1428da0aa: sete cl
    rcx = t68;

    // 0x1428da0b6: and cl, al
    rcx = t69;

    // 0x1428da0c9: mov r8, rax
    r8 = v3989;

    // 0x1428da0d8: mov rcx, rax
    rcx = v4011;

    // 0x1428da0e4: mov r13, rsi
    r13 = v2792;

    // 0x1428da0f1: mov al, byte ptr [rbp - 0x20]
    rax = t70;

    // 0x1428da0f4: and al, byte ptr [rbp - 0x30]
    rax = t71;

    // 0x1428da0f7: and al, byte ptr [rbp - 0x18]
    rax = t72;

    // 0x1428da0fa: movzx eax, al
    rax = t73;

    // 0x1428da0fd: and eax, ebx
    rax = t74;

    // 0x1428da106: or rax, r11
    rax = v4085;

    // 0x1428da110: mov rsi, rdx
    rsi = v4046;

    // 0x1428da113: or rsi, rcx
    rsi = v4121;

    // 0x1428da116: or rsi, r8
    rsi = v4123;

    // 0x1428da119: or rsi, rdi
    rsi = v4130;

    // 0x1428da11c: mov r9, rdi
    r9 = v3980;

    // 0x1428da126: or rsi, rax
    rsi = t75;

    // 0x1428da133: mov rax, rsi
    rax = v4157;

    // 0x1428da136: mul rcx
    rax = t76;
    rdx = t77;

    // 0x1428da139: mov r10, rax
    r10 = v4168;

    // 0x1428da13c: mov r8, rdx
    r8 = v4169;

    // 0x1428da149: imul rax, rsi
    rax = t78;

    // 0x1428da154: add r8, rax
    r8 = t79;

    // 0x1428da161: imul r14, rsi
    r14 = t80;

    // 0x1428da16f: mov rax, rsi
    rax = v4157;

    // 0x1428da172: mul rdx
    rax = t81;
    rdx = t82;

    // 0x1428da175: mov rdi, rdx
    rdi = v4213;

    // 0x1428da178: add rdi, r14
    rdi = t83;

    // 0x1428da189: mov r14, rdx
    r14 = v4240;

    // 0x1428da18c: or r14, r9
    r14 = v4247;

    // 0x1428da199: imul rbx, r14
    rbx = v4256;

    // 0x1428da19d: mov r9, r12
    r9 = v2673;

    // 0x1428da1aa: imul r12, r14
    r12 = v4264;

    // 0x1428da1b8: imul rcx, r14
    rcx = v4270;

    // 0x1428da1c6: imul rsi, r14
    rsi = v4276;

    // 0x1428da224: add rax, rcx
    rax = t84;

    // 0x1428da238: adc rax, rdi
    rax = t85;

    // 0x1428da274: add rax, r10
    rax = t86;

    // 0x1428da288: adc rax, r8
    rax = t87;

    // 0x1428da292: or rdx, qword ptr [rbp - 0x48]
    rdx = v4240;

    // 0x1428da2a0: imul rax, rdx
    rax = v4498;

    // 0x1428da2b1: mov rax, r9
    rax = v4262;

    // 0x1428da2b4: imul rcx, qword ptr [r9 + 0x50]
    rcx = v2054;

    // 0x1428da2c8: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x1428da2d2: mov rcx, qword ptr [r9 + 8]
    rcx = v2048;

    // 0x1428da309: mov rcx, qword ptr [r9 + 0x30]
    rcx = v2050;

    // 0x1428da32a: mov rcx, qword ptr [r9 + 0x88]
    rcx = v2058;

    // 0x1428da338: mov r9, qword ptr [r9 + 0xa8]
    r9 = v2315;

    // 0x1428da35b: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x1428da369: mov rcx, qword ptr [rax + 0xf0]
    rcx = v2406;

    // 0x1428da3af: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x1428da40c: mov r14, qword ptr [rax + 0x120]
    r14 = v2057;

    // 0x1428da437: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2919;

    // 0x1428da44b: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2906;

    // 0x1428da44f: imul rcx, rdi
    rcx = v4900;

    // 0x1428da453: mov rbx, qword ptr [rbp - 0x100]
    rbx = v2857;

    // 0x1428da483: mov rax, r11
    rax = v4945;

    // 0x1428da489: mov rdx, rax
    rdx = v4949;

    // 0x1428da49c: imul rsi, rdi
    rsi = v4969;

    // 0x1428da4c3: mov rdx, rax
    rdx = v4949;

    // 0x1428da4dc: mov r8, qword ptr [rbp - 0x50]
    r8 = v2887;

    // 0x1428da4ed: add rcx, rdx
    rcx = v5051;

    // 0x1428da512: mov rsi, rax
    rsi = v4949;

    // 0x1428da525: mov rsi, rdx
    rsi = v5103;

    // 0x1428da528: imul rsi, rdi
    rsi = v5111;

    // 0x1428da555: mov r15, qword ptr [rbp - 0x58]
    r15 = v2855;

    // 0x1428da559: imul r10, r15
    r10 = v5144;

    // 0x1428da567: add rcx, rdx
    rcx = v5190;

    // 0x1428da591: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2956;

    // 0x1428da595: mov rdx, rdi
    rdx = v5239;

    // 0x1428da598: imul rdx, r10
    rdx = t88;

    // 0x1428da59c: add rsi, rdx
    rsi = t89;

    // 0x1428da5a9: imul rdx, rdi
    rdx = t90;

    // 0x1428da5b4: mov rdi, r15
    rdi = v5176;

    // 0x1428da5b7: imul rsi, r15
    rsi = v5247;

    // 0x1428da5bb: add rsi, rdx
    rsi = t91;

    // 0x1428da5f2: imul rax, rdx
    rax = v5318;

    // 0x1428da624: mov rcx, r9
    rcx = v4663;

    // 0x1428da63a: mov r9, r8
    r9 = v5036;

    // 0x1428da667: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4611;

    // 0x1428da66e: mov rdi, rbx
    rdi = v5475;

    // 0x1428da671: xor rdi, rsi
    rdi = t92;

    // 0x1428da674: imul rdi, rsi
    rdi = t93;

    // 0x1428da678: mov rcx, rdi
    rcx = v5486;

    // 0x1428da67b: shr rcx, 0x3c
    rcx = t94;

    // 0x1428da67f: mov r10, rdi
    r10 = v5486;

    // 0x1428da682: shr r10, 0x20
    r10 = t95;

    // 0x1428da686: shr r10, cl
    r10 = t96;

    // 0x1428da696: xor r10, rdi
    r10 = t97;

    // 0x1428da699: imul r10, rsi
    r10 = t98;

    // 0x1428da69d: mov r11, r10
    r11 = v5532;

    // 0x1428da6a0: mov rdx, rbx
    rdx = v5475;

    // 0x1428da6a3: mov r15, rbx
    r15 = v5475;

    // 0x1428da6b0: xor rdx, r8
    rdx = t99;

    // 0x1428da6b3: imul rdx, r8
    rdx = t100;

    // 0x1428da6b7: mov rcx, rdx
    rcx = v5551;

    // 0x1428da6ba: shr rcx, 0x3c
    rcx = t101;

    // 0x1428da6be: mov r10, rdx
    r10 = v5551;

    // 0x1428da6c1: shr r10, 0x20
    r10 = t102;

    // 0x1428da6c5: shr r10, cl
    r10 = t103;

    // 0x1428da6c8: xor r10, rdx
    r10 = t104;

    // 0x1428da6d5: mov rsi, rbx
    rsi = v5475;

    // 0x1428da6d8: xor rsi, rdx
    rsi = t105;

    // 0x1428da6db: imul rsi, rdx
    rsi = t106;

    // 0x1428da6df: mov rcx, rsi
    rcx = v5598;

    // 0x1428da6e2: shr rcx, 0x3c
    rcx = t107;

    // 0x1428da6e6: mov rdi, rsi
    rdi = v5598;

    // 0x1428da6e9: shr rdi, 0x20
    rdi = t108;

    // 0x1428da6ed: shr rdi, cl
    rdi = t109;

    // 0x1428da6f0: imul r10, r8
    r10 = t110;

    // 0x1428da6f4: xor rdi, rsi
    rdi = t111;

    // 0x1428da6f7: imul rdi, rdx
    rdi = t112;

    // 0x1428da6fb: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4821;

    // 0x1428da70b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4834;

    // 0x1428da71b: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4858;

    // 0x1428da731: mov r8, qword ptr [rbp - 0x120]
    r8 = v4304;

    // 0x1428da738: add r14, r8
    r14 = t113;

    // 0x1428da764: xor r11, r10
    r11 = t114;

    // 0x1428da775: add rsi, r11
    rsi = t115;

    // 0x1428da778: xor rdi, r10
    rdi = t116;

    // 0x1428da787: xor r14, rdi
    r14 = t117;

    // 0x1428da78a: setne cl
    rcx = t118;

    // 0x1428da79e: mov rdx, r15
    rdx = v5540;

    // 0x1428da7a1: xor r15, rdi
    r15 = t119;

    // 0x1428da7a4: imul r15, rdi
    r15 = t120;

    // 0x1428da7a8: mov rcx, r15
    rcx = v5825;

    // 0x1428da7ab: shr rcx, 0x3c
    rcx = t121;

    // 0x1428da7af: mov r12, r15
    r12 = v5825;

    // 0x1428da7b2: shr r12, 0x20
    r12 = t122;

    // 0x1428da7b6: shr r12, cl
    r12 = t123;

    // 0x1428da7c3: xor r12, r15
    r12 = t124;

    // 0x1428da7c6: imul r12, rdi
    r12 = t125;

    // 0x1428da7ca: xor r12, r10
    r12 = t126;

    // 0x1428da7d9: xor rcx, r12
    rcx = t127;

    // 0x1428da7dc: setne al
    rax = t128;

    // 0x1428da7e8: or rcx, r14
    rcx = t129;

    // 0x1428da7eb: sete bl
    rbx = t130;

    // 0x1428da7f8: mov r14, rdx
    r14 = v5816;

    // 0x1428da7fb: xor r14, rdi
    r14 = t131;

    // 0x1428da7fe: imul r14, rdi
    r14 = t132;

    // 0x1428da802: mov rcx, r14
    rcx = v5937;

    // 0x1428da805: shr rcx, 0x3c
    rcx = t133;

    // 0x1428da809: mov r12, r14
    r12 = v5937;

    // 0x1428da80c: shr r12, 0x20
    r12 = t134;

    // 0x1428da810: shr r12, cl
    r12 = t135;

    // 0x1428da813: xor r12, r14
    r12 = t136;

    // 0x1428da816: imul r12, rdi
    r12 = t137;

    // 0x1428da81a: xor r12, r10
    r12 = t138;

    // 0x1428da82d: setne r13b
    r13 = t139;

    // 0x1428da836: sete al
    rax = t140;

    // 0x1428da839: and eax, ebx
    rax = t141;

    // 0x1428da83b: mov cl, byte ptr [rbp - 0x18]
    rcx = t142;

    // 0x1428da83e: and cl, byte ptr [rbp - 0x20]
    rcx = t143;

    // 0x1428da841: and cl, byte ptr [rbp - 0x30]
    rcx = t144;

    // 0x1428da844: mov r9d, ecx
    r9 = t145;

    // 0x1428da851: mov r10, qword ptr [rbp - 0x28]
    r10 = v2956;

    // 0x1428da855: xor r10, rdi
    r10 = t146;

    // 0x1428da858: imul r10, rdi
    r10 = t147;

    // 0x1428da85c: mov rcx, r10
    rcx = v6045;

    // 0x1428da85f: shr rcx, 0x3c
    rcx = t148;

    // 0x1428da863: mov rbx, r10
    rbx = v6045;

    // 0x1428da866: shr rbx, 0x20
    rbx = t149;

    // 0x1428da86a: shr rbx, cl
    rbx = t150;

    // 0x1428da86d: movzx r14d, r9b
    r14 = t151;

    // 0x1428da871: and r14d, dword ptr [rbp - 0x60]
    r14 = t152;

    // 0x1428da875: xor rbx, r10
    rbx = t153;

    // 0x1428da878: imul rbx, rdi
    rbx = t154;

    // 0x1428da87c: xor rbx, qword ptr [rbp - 0x78]
    rbx = t155;

    // 0x1428da880: imul rsi, rax
    rsi = t156;

    // 0x1428da892: sub r10, rsi
    r10 = t157;

    // 0x1428da895: imul r10, qword ptr [rbp - 0x40]
    r10 = v6121;

    // 0x1428da89a: add r10, rsi
    r10 = t158;

    // 0x1428da89d: sub rbx, r10
    rbx = t159;

    // 0x1428da8aa: add rsi, rbx
    rsi = t160;

    // 0x1428da8b7: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3273;

    // 0x1428da8c5: mov rcx, r11
    rcx = v6170;

    // 0x1428da8cc: mov rbx, r11
    rbx = v6170;

    // 0x1428da8d6: imul rsi, r14
    rsi = t161;

    // 0x1428da8de: add rsi, r10
    rsi = t162;

    // 0x1428da8f0: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4033;

    // 0x1428da8f7: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2855;

    // 0x1428da90e: sub r10, rsi
    r10 = t163;

    // 0x1428da911: imul r10, rcx
    r10 = v6277;

    // 0x1428da915: mov rcx, rbx
    rcx = v6233;

    // 0x1428da918: sub rcx, rsi
    rcx = t164;

    // 0x1428da91b: sub rcx, r10
    rcx = t165;

    // 0x1428da928: add r11, rcx
    r11 = t166;

    // 0x1428da93a: mov r12, qword ptr [rbp - 0x158]
    r12 = v3582;

    // 0x1428da941: xor r12, rdi
    r12 = t167;

    // 0x1428da944: imul r12, rdi
    r12 = t168;

    // 0x1428da948: mov rcx, r12
    rcx = v6337;

    // 0x1428da94b: shr rcx, 0x3c
    rcx = t169;

    // 0x1428da94f: mov r9, r12
    r9 = v6337;

    // 0x1428da952: shr r9, 0x20
    r9 = t170;

    // 0x1428da956: shr r9, cl
    r9 = t171;

    // 0x1428da959: xor r9, r12
    r9 = t172;

    // 0x1428da95c: imul r9, rdi
    r9 = t173;

    // 0x1428da960: xor r9, qword ptr [rbp - 0x148]
    r9 = t174;

    // 0x1428da973: mov rcx, r9
    rcx = v6377;

    // 0x1428da976: sub rcx, rsi
    rcx = t175;

    // 0x1428da979: sub rcx, r10
    rcx = t176;

    // 0x1428da97c: lea rdi, [r10 + r11]
    rdi = v6285;

    // 0x1428da980: sub rcx, r11
    rcx = v6409;

    // 0x1428da983: lea r9, [rsi + rdi]
    r9 = t177;

    // 0x1428da987: neg r9
    r9 = t178;

    // 0x1428da996: sub rcx, r9
    rcx = v6419;

    // 0x1428da9a3: add r10, rcx
    r10 = t179;

    // 0x1428da9a6: add rsi, qword ptr [rbp - 0x110]
    rsi = t180;

    // 0x1428da9ad: add rsi, rdi
    rsi = t181;

    // 0x1428da9b0: add rsi, r9
    rsi = v6480;

    // 0x1428da9bd: add rcx, rsi
    rcx = t182;

    // 0x1428da9c0: mov r12, qword ptr [rbp - 0x48]
    r12 = v3935;

    // 0x1428da9c8: add rcx, r10
    rcx = v6498;

    // 0x1428da9d9: mov rbx, qword ptr [rbp - 0x138]
    rbx = v4546;

    // 0x1428da9e0: imul r15, rbx
    r15 = t183;

    // 0x1428da9e4: mov rdi, r8
    rdi = v5693;

    // 0x1428da9e7: add r15, r8
    r15 = t184;

    // 0x1428da9ea: imul r15, rax
    r15 = t185;

    // 0x1428da9f8: mov r11, rdx
    r11 = v6251;

    // 0x1428daa08: mov r8, qword ptr [rbp - 0x128]
    r8 = v4663;

    // 0x1428daa13: mov rax, qword ptr [rbp - 0x140]
    rax = v4284;

    // 0x1428daa1a: lea r10, [rax + r15]
    r10 = t186;

    // 0x1428daa1e: sub r8, r10
    r8 = t187;

    // 0x1428daa21: add r8, rcx
    r8 = t188;

    // 0x1428daa24: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4046;

    // 0x1428daa28: or r14, rsi
    r14 = t189;

    // 0x1428daa2f: lea rcx, [rdi + rbx]
    rcx = t190;

    // 0x1428daa33: mov rdx, rdi
    rdx = v6539;

    // 0x1428daa36: sub rcx, r15
    rcx = t191;

    // 0x1428daa39: imul rcx, r14
    rcx = t192;

    // 0x1428daa3d: sub r8, rcx
    r8 = t193;

    // 0x1428daa4a: add rdi, r8
    rdi = t194;

    // 0x1428daa4d: sub r9, r10
    r9 = t195;

    // 0x1428daa50: imul rdi, qword ptr [rbp - 0x20]
    rdi = v6638;

    // 0x1428daa55: sub r9, rcx
    r9 = t196;

    // 0x1428daa58: sub r9, rdi
    r9 = t197;

    // 0x1428daa65: add r8, r9
    r8 = t198;

    // 0x1428daa72: imul r9, rbx
    r9 = t199;

    // 0x1428daa7f: mov r11, r9
    r11 = v6686;

    // 0x1428daa82: and r11, 0xffffffffffffff00
    r11 = t200;

    // 0x1428daa8d: or r11, r10
    r11 = t201;

    // 0x1428daa9a: imul r10, r11
    r10 = t202;

    // 0x1428daa9e: add r10, rdx
    r10 = t203;

    // 0x1428daaa1: add r9, rdx
    r9 = t204;

    // 0x1428daab5: sub r10, r15
    r10 = t205;

    // 0x1428daab8: sub r10, rcx
    r10 = t206;

    // 0x1428daabb: sub r9, r15
    r9 = t207;

    // 0x1428daabe: sub r9, rcx
    r9 = t208;

    // 0x1428daac1: add r15, rdx
    r15 = t209;

    // 0x1428daac4: add r15, rcx
    r15 = t210;

    // 0x1428daac7: sub r10, rdi
    r10 = t211;

    // 0x1428daaca: sub r9, rdi
    r9 = t212;

    // 0x1428daacd: add r15, rdi
    r15 = t213;

    // 0x1428daad8: sub r10, r8
    r10 = v6816;

    // 0x1428daadb: sub r9, r8
    r9 = v6824;

    // 0x1428daade: add r15, r8
    r15 = v6832;

    // 0x1428daae6: sub r9, r10
    r9 = v6852;

    // 0x1428daae9: add r15, r10
    r15 = v6860;

    // 0x1428daaf0: add r15, r9
    r15 = v6880;

    // 0x1428daaf3: mov rax, qword ptr [rbp - 0x118]
    rax = v5897;

    // 0x1428daafa: or rax, qword ptr [rbp - 0x130]
    rax = t214;

    // 0x1428dab01: or r13, rax
    r13 = t215;

    // 0x1428dab0e: mov r12, qword ptr [rbp - 0x150]
    r12 = v4572;

    // 0x1428dab15: mov rcx, r12
    rcx = v6918;

    // 0x1428dab26: mov rax, r12
    rax = v6918;

    // 0x1428dab2c: mov r14, rax
    r14 = v6930;

    // 0x1428dab2f: add rdx, rcx
    rdx = v6922;

    // 0x1428dab32: mov rax, qword ptr [rbp - 0xa0]
    rax = v4559;

    // 0x1428dab3d: add r8, rdx
    r8 = v6937;

    // 0x1428dab40: or r13, qword ptr [rbp - 0x108]
    r13 = t216;

    // 0x1428dab47: or r13, rsi
    r13 = t217;

    // 0x1428dab4a: or r13, qword ptr [rbp - 0x160]
    r13 = t218;

    // 0x1428dab51: mov rcx, r13
    rcx = v6973;

    // 0x1428dab58: mov rax, r13
    rax = v6973;

    // 0x1428dab5e: mov r9, rax
    r9 = v6988;

    // 0x1428dab61: mov r13, rdx
    r13 = v6989;

    // 0x1428dab64: add r13, rcx
    r13 = v6982;

    // 0x1428dab71: mov r11, rax
    r11 = v6988;

    // 0x1428dab85: mov rbx, rax
    rbx = v7015;

    // 0x1428dab88: mov rsi, rdx
    rsi = v7016;

    // 0x1428dab8b: add rsi, r11
    rsi = v7009;

    // 0x1428dab8e: mov rax, r13
    rax = v6997;

    // 0x1428dab95: add rsi, rax
    rsi = v7034;

    // 0x1428dab98: add rbx, r14
    rbx = v6935;

    // 0x1428daba8: mov rax, r12
    rax = v6918;

    // 0x1428dabae: mov rdi, rax
    rdi = v7066;

    // 0x1428dabbf: add rdx, rax
    rdx = v7075;

    // 0x1428dabca: add r14, rdx
    r14 = v7079;

    // 0x1428dabe9: mov rax, r9
    rax = v6993;

    // 0x1428dabef: mov r11, rax
    r11 = v7113;

    // 0x1428dabf2: mov r8, rdx
    r8 = v7114;

    // 0x1428dabf5: add r8, rcx
    r8 = v7107;

    // 0x1428dabf8: add r8, r13
    r8 = v7101;

    // 0x1428dabfb: add rdi, rax
    rdi = v7113;

    // 0x1428dac01: mov rax, qword ptr [rbp - 0xd0]
    rax = v3989;

    // 0x1428dac10: add rbx, rdi
    rbx = v7160;

    // 0x1428dac1a: mov rax, r12
    rax = v6918;

    // 0x1428dac2a: mov r9, rax
    r9 = v7188;

    // 0x1428dac2d: add rdx, r10
    rdx = v7180;

    // 0x1428dac30: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4559;

    // 0x1428dac3b: add r10, rdx
    r10 = v7195;

    // 0x1428dac3e: add r9, r11
    r9 = v7118;

    // 0x1428dac44: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4514;

    // 0x1428dac4b: mov rax, qword ptr [rbp - 0x70]
    rax = v6512;

    // 0x1428dac52: sub r9, rdi
    r9 = v7217;

    // 0x1428dac55: sbb r10, r14
    r10 = v7225;

    // 0x1428dac5c: mov rax, qword ptr [rbp - 0xc8]
    rax = v3980;

    // 0x1428dac6b: add r9, rbx
    r9 = v7164;

    // 0x1428dac7b: mov rdx, qword ptr [rbp - 0x168]
    rdx = v4598;

    // 0x1428dac82: sub rdx, rcx
    rdx = v7305;

    // 0x1428dac8a: mov rdi, qword ptr [rbp - 0x170]
    rdi = v4585;

    // 0x1428dac91: sbb rdi, rsi
    rdi = v7317;

    // 0x1428dac94: mov r14, qword ptr [rbp - 0xb0]
    r14 = v4157;

    // 0x1428dac9b: mov r11, qword ptr [rbp - 0x68]
    r11 = v6008;

    // 0x1428dac9f: or r14, r11
    r14 = t219;

    // 0x1428daca2: mov rax, r14
    rax = v7331;

    // 0x1428dacb0: add rdi, rdx
    rdi = v7341;

    // 0x1428dacb3: add rax, rcx
    rax = v7303;

    // 0x1428dacc5: mov rdi, r8
    rdi = v7233;

    // 0x1428dacc8: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2956;

    // 0x1428daccc: mov rax, rdx
    rax = v7419;

    // 0x1428daccf: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4611;

    // 0x1428dacd6: sub rax, rsi
    rax = t220;

    // 0x1428dacd9: mov r9, qword ptr [rbp - 0x20]
    r9 = v6262;

    // 0x1428dacdd: imul rax, r9
    rax = v7425;

    // 0x1428daceb: imul rcx, rdx
    rcx = t221;

    // 0x1428dacef: sub rcx, rsi
    rcx = t222;

    // 0x1428dacf2: sub rcx, rax
    rcx = t223;

    // 0x1428dacf5: mov r13, qword ptr [rbp - 0x98]
    r13 = v3697;

    // 0x1428dad00: add rcx, rax
    rcx = v7435;

    // 0x1428dad0d: imul rax, rsi
    rax = t224;

    // 0x1428dad1b: imul rdx, rsi
    rdx = t225;

    // 0x1428dad1f: add rsi, rcx
    rsi = t226;

    // 0x1428dad22: sub rax, rcx
    rax = t227;

    // 0x1428dad25: sub rdx, rcx
    rdx = t228;

    // 0x1428dad28: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6437;

    // 0x1428dad30: add rsi, rax
    rsi = v7487;

    // 0x1428dad33: sub rdx, rax
    rdx = v7503;

    // 0x1428dad36: mov r10, qword ptr [rbp - 0x48]
    r10 = v3935;

    // 0x1428dad3e: add rdx, rsi
    rdx = v7517;

    // 0x1428dad45: mov rax, qword ptr [rbp - 0xd8]
    rax = v4451;

    // 0x1428dad4c: mov r8, qword ptr [rbp - 0x180]
    r8 = v4624;

    // 0x1428dad56: mov rsi, qword ptr [rbp - 0x188]
    rsi = v4472;

    // 0x1428dad61: add rdx, rsi
    rdx = v7569;

    // 0x1428dad64: add rdx, qword ptr [rbp - 0x38]
    rdx = v5644;

    // 0x1428dad70: mov rsi, rcx
    rsi = v7511;

    // 0x1428dad73: or rsi, r9
    rsi = v7433;

    // 0x1428dad7e: mov r8, r10
    r8 = v7533;

    // 0x1428dad81: or r8, r13
    r8 = v7461;

    // 0x1428dad84: or rsi, qword ptr [rbp - 0x30]
    rsi = t229;

    // 0x1428dad88: or rsi, r8
    rsi = v7647;

    // 0x1428dad95: imul rax, rsi
    rax = t230;

    // 0x1428dada3: add rcx, rax
    rcx = t231;

    // 0x1428dada6: imul rcx, qword ptr [rbp - 0xf8]
    rcx = t232;

    // 0x1428dadb2: mov rax, qword ptr [rbp - 0x198]
    rax = v4516;

    // 0x1428dadbd: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v4430;

    // 0x1428dadc4: mov rdx, qword ptr [rbp - 0x190]
    rdx = v4637;

    // 0x1428dadcf: mov rax, qword ptr [rbp - 0xe0]
    rax = v4409;

    // 0x1428dadd9: add rdx, rcx
    rdx = v7709;

    // 0x1428daddc: add rdx, qword ptr [rbp - 0x10]
    rdx = v5661;

    // 0x1428dade4: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v4650;

    // 0x1428dadeb: mov rcx, r10
    rcx = v7747;

    // 0x1428dadf1: mov cl, dl
    rcx = t233;

    // 0x1428dadfd: imul rdx, rcx
    rdx = t234;

    // 0x1428dae0b: imul r9, rcx
    r9 = t235;

    // 0x1428dae0f: add r9, r10
    r9 = t236;

    // 0x1428dae12: mov r10, rsi
    r10 = v7654;

    // 0x1428dae15: mov rcx, r11
    rcx = v7329;

    // 0x1428dae18: or r10, r11
    r10 = t237;

    // 0x1428dae1f: imul r9, r10
    r9 = t238;

    // 0x1428dae23: add r9, rdx
    r9 = t239;

    // 0x1428dae37: mov r15, qword ptr [rbp - 0x1b0]
    r15 = v4665;

    // 0x1428dae4b: mov rbx, qword ptr [rbp - 0x1b8]
    rbx = v4678;

    // 0x1428dae70: mov rax, r14
    rax = v7331;

    // 0x1428dae73: mul rdx
    rax = t240;
    rdx = t241;

    // 0x1428dae76: imul rbx, r14
    rbx = t242;

    // 0x1428dae7a: add rdx, rbx
    rdx = t243;

    // 0x1428dae7d: add rax, r10
    rax = t244;

    // 0x1428dae80: adc rdx, r11
    rdx = t245;

    // 0x1428dae8d: add r10, rax
    r10 = t246;

    // 0x1428dae9a: adc rax, rdx
    rax = t247;

    // 0x1428dae9d: mov rbx, rdi
    rbx = v7417;

    // 0x1428daeb5: mov r9, rcx
    r9 = v7777;

    // 0x1428daeb8: mov r15, rcx
    r15 = v7777;

    // 0x1428daebb: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v4691;

    // 0x1428daec2: imul r9, rcx
    r9 = t248;

    // 0x1428daed0: imul rax, r9
    rax = t249;

    // 0x1428daede: imul rdx, r9
    rdx = t250;

    // 0x1428daee2: add rax, rcx
    rax = t251;

    // 0x1428daeef: imul r9, rcx
    r9 = t252;

    // 0x1428daef3: add r9, rdx
    r9 = t253;

    // 0x1428daef6: mov r12, qword ptr [rbp - 0x78]
    r12 = v6594;

    // 0x1428daefa: imul r9, r12
    r9 = t254;

    // 0x1428daefe: add rax, r9
    rax = t255;

    // 0x1428daf01: sub rdx, r9
    rdx = t256;

    // 0x1428daf0e: imul r9, rcx
    r9 = t257;

    // 0x1428daf1c: imul r10, rcx
    r10 = t258;

    // 0x1428daf2a: imul r11, rcx
    r11 = t259;

    // 0x1428daf2e: add r9, rdx
    r9 = t260;

    // 0x1428daf31: add r10, rdx
    r10 = t261;

    // 0x1428daf34: add r11, rdx
    r11 = t262;

    // 0x1428daf37: imul rdx, qword ptr [rbp - 0x20]
    rdx = v8028;

    // 0x1428daf3c: add rax, rdx
    rax = t263;

    // 0x1428daf3f: sub r9, rdx
    r9 = t264;

    // 0x1428daf42: sub r10, rdx
    r10 = t265;

    // 0x1428daf45: sub r11, rdx
    r11 = t266;

    // 0x1428daf48: mov rdi, r13
    rdi = v7461;

    // 0x1428daf4f: add rax, r9
    rax = v8082;

    // 0x1428daf52: sub r10, r9
    r10 = v8098;

    // 0x1428daf55: sub r11, r9
    r11 = v8106;

    // 0x1428daf58: mov r14, qword ptr [rbp - 0x18]
    r14 = v6437;

    // 0x1428daf60: add rax, r10
    rax = v8120;

    // 0x1428daf63: sub r11, r10
    r11 = v8136;

    // 0x1428daf66: mov r13, qword ptr [rbp - 0x48]
    r13 = v3935;

    // 0x1428daf6e: add r11, rax
    r11 = v8150;

    // 0x1428daf82: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v4704;

    // 0x1428daf8d: mov r9, r15
    r9 = v7972;

    // 0x1428dafa2: add rax, rdx
    rax = v8195;

    // 0x1428dafc0: mov r11, rcx
    r11 = v8193;

    // 0x1428dafc7: add r10, r11
    r10 = v8221;

    // 0x1428dafe5: add r9, r11
    r9 = v8252;

    // 0x1428dafe8: imul r9, r12
    r9 = t267;

    // 0x1428dafec: or r8, qword ptr [rbp - 0x38]
    r8 = v7613;

    // 0x1428daff7: add rdx, r11
    rdx = v8246;

    // 0x1428daffa: add rax, r9
    rax = v8268;

    // 0x1428daffd: sub rdx, r9
    rdx = t268;

    // 0x1428db000: imul rdx, r8
    rdx = v8306;

    // 0x1428db004: add rdx, rax
    rdx = t269;

    // 0x1428db01b: imul rax, qword ptr [rbp - 0x28]
    rax = t270;

    // 0x1428db020: imul rax, rsi
    rax = t271;

    // 0x1428db024: add rax, qword ptr [rbp - 0x1c0]
    rax = t272;

    // 0x1428db032: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v4388;

    // 0x1428db039: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v4717;

    // 0x1428db044: mov rax, qword ptr [rbp - 0xf0]
    rax = v4367;

    // 0x1428db04e: add rdx, rcx
    rdx = v8377;

    // 0x1428db051: add rdx, qword ptr [rbp - 0xa8]
    rdx = v5678;

    // 0x1428db066: mov rax, qword ptr [rbp - 0x10]
    rax = v7779;

    // 0x1428db06a: imul rax, qword ptr [rbp - 0x178]
    rax = t273;

    // 0x1428db072: add rax, qword ptr [rbp - 0x50]
    rax = t274;

    // 0x1428db07a: mov rax, rdi
    rax = v8114;

    // 0x1428db07d: mov r15, rdi
    r15 = v8114;

    // 0x1428db080: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v4730;

    // 0x1428db099: add rdx, rcx
    rdx = v8455;

    // 0x1428db0b8: add rdi, rsi
    rdi = v8477;

    // 0x1428db0bb: or r13, r14
    r13 = v8144;

    // 0x1428db0c6: add rdi, rdx
    rdi = v8467;

    // 0x1428db0d3: mov rax, qword ptr [rbp - 0x1c8]
    rax = v5370;

    // 0x1428db0e8: mov r14, rax
    r14 = v8527;

    // 0x1428db0ee: add rdx, r8
    rdx = v8529;

    // 0x1428db0f1: mov rsi, qword ptr [rbp - 0x200]
    rsi = v4756;

    // 0x1428db0f8: sub rax, rsi
    rax = v8537;

    // 0x1428db0fb: mov r12, qword ptr [rbp - 0x208]
    r12 = v4743;

    // 0x1428db102: sbb rdx, r12
    rdx = v8542;

    // 0x1428db105: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4046;

    // 0x1428db111: mov r9, rax
    r9 = v8576;

    // 0x1428db114: add r9, rsi
    r9 = v8550;

    // 0x1428db117: mov r10, rdx
    r10 = v8572;

    // 0x1428db120: sub r14, rsi
    r14 = v8535;

    // 0x1428db128: sbb rbx, r12
    rbx = v8615;

    // 0x1428db12b: mov r11, rax
    r11 = v8576;

    // 0x1428db131: sbb r8, rdx
    r8 = v8600;

    // 0x1428db134: sub r14, rax
    r14 = v8607;

    // 0x1428db137: sbb rbx, rdx
    rbx = v8617;

    // 0x1428db13a: mov rax, qword ptr [rbp - 0x230]
    rax = v4085;

    // 0x1428db149: add r9, r14
    r9 = v8665;

    // 0x1428db14f: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4011;

    // 0x1428db156: or rcx, r15
    rcx = v8685;

    // 0x1428db159: mov r13, r15
    r13 = v8453;

    // 0x1428db15c: sub r11, r14
    r11 = v8627;

    // 0x1428db15f: sbb r8, rbx
    r8 = v8635;

    // 0x1428db162: mov rbx, r8
    rbx = v8704;

    // 0x1428db16d: add r9, rcx
    r9 = v8718;

    // 0x1428db18b: mov rax, rsi
    rax = v8550;

    // 0x1428db191: add rdx, r14
    rdx = v8740;

    // 0x1428db198: add r12, rdx
    r12 = v8753;

    // 0x1428db19b: add rax, r11
    rax = v8696;

    // 0x1428db1a1: sub rax, rcx
    rax = v8773;

    // 0x1428db1a4: sbb r12, rbx
    r12 = v8781;

    // 0x1428db1a7: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3989;

    // 0x1428db1b6: add r9, rax
    r9 = v8811;

    // 0x1428db1bc: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4514;

    // 0x1428db1c3: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8432;

    // 0x1428db1ce: sub r11, rcx
    r11 = v8696;

    // 0x1428db1d1: sbb r8, rbx
    r8 = v8704;

    // 0x1428db1d4: sub r11, rax
    r11 = v8846;

    // 0x1428db1d7: sbb r8, r12
    r8 = v8854;

    // 0x1428db1da: mov rax, qword ptr [rbp - 0xc8]
    rax = v3980;

    // 0x1428db1e9: add r11, r9
    r11 = v8815;

    // 0x1428db1ef: mov r10, rdx
    r10 = v8831;

    // 0x1428db207: mov rdx, qword ptr [rbp - 0x210]
    rdx = v4769;

    // 0x1428db20e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5069;

    // 0x1428db215: sub rcx, rdx
    rcx = t275;

    // 0x1428db218: mov rax, r13
    rax = v8694;

    // 0x1428db21b: mov r14, qword ptr [rbp - 0x20]
    r14 = v6262;

    // 0x1428db21f: or rax, r14
    rax = v8953;

    // 0x1428db222: imul rax, rcx
    rax = v8943;

    // 0x1428db230: imul rcx, rdx
    rcx = t276;

    // 0x1428db234: add rdx, rax
    rdx = t277;

    // 0x1428db237: sub rcx, rax
    rcx = t278;

    // 0x1428db23f: add rcx, rdx
    rcx = v8972;

    // 0x1428db249: mov rcx, qword ptr [rbp - 0x238]
    rcx = v4346;

    // 0x1428db250: mov rdx, qword ptr [rbp - 0x218]
    rdx = v4782;

    // 0x1428db25b: mov rax, qword ptr [rbp - 0xe8]
    rax = v4325;

    // 0x1428db265: add rdx, rcx
    rdx = v9015;

    // 0x1428db268: add rdx, qword ptr [rbp - 0x1d8]
    rdx = v5714;

    // 0x1428db287: mov rdx, qword ptr [rbp - 0x220]
    rdx = v4808;

    // 0x1428db28e: sub rdx, rcx
    rdx = v9068;

    // 0x1428db296: mov rdi, qword ptr [rbp - 0x228]
    rdi = v4795;

    // 0x1428db29d: sbb rdi, rsi
    rdi = v9080;

    // 0x1428db2a0: mov rax, qword ptr [rbp - 0xb0]
    rax = v7331;

    // 0x1428db2ae: add rdi, rdx
    rdi = v9097;

    // 0x1428db2b1: add rax, rcx
    rax = v9066;

    // 0x1428db2cf: add rcx, qword ptr [rbp - 0x80]
    rcx = t279;

    // 0x1428db2d3: mov r15, qword ptr [rbp - 0x68]
    r15 = v6008;

    // 0x1428db2d7: imul rcx, r15
    rcx = t280;

    // 0x1428db2e5: sub rax, rcx
    rax = t281;

    // 0x1428db2e8: mov r12, qword ptr [rbp - 0x40]
    r12 = v4046;

    // 0x1428db2ec: imul rax, r12
    rax = v9165;

    // 0x1428db2f0: add rax, rcx
    rax = t282;

    // 0x1428db2f3: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6233;

    // 0x1428db2f7: sub rdx, rax
    rdx = t283;

    // 0x1428db304: add rcx, rdx
    rcx = t284;

    // 0x1428db315: sub rsi, rax
    rsi = t285;

    // 0x1428db318: sub rsi, rcx
    rsi = v9213;

    // 0x1428db31b: mov r9, qword ptr [rbp - 0x18]
    r9 = v6437;

    // 0x1428db323: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6377;

    // 0x1428db327: sub rdx, rax
    rdx = t286;

    // 0x1428db32a: sub rdx, rcx
    rdx = v9237;

    // 0x1428db32d: sub rdx, rsi
    rdx = v9245;

    // 0x1428db330: mov rdi, rdx
    rdi = v9253;

    // 0x1428db33d: add rdx, rdi
    rdx = t287;

    // 0x1428db340: add rax, qword ptr [rbp - 0x110]
    rax = t288;

    // 0x1428db347: add rax, rcx
    rax = v9273;

    // 0x1428db34a: add rax, rsi
    rax = v9281;

    // 0x1428db357: add rcx, rax
    rcx = t289;

    // 0x1428db35a: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3935;

    // 0x1428db362: add rcx, rdx
    rcx = v9299;

    // 0x1428db376: imul rax, r15
    rax = t290;

    // 0x1428db384: imul rdx, r15
    rdx = t291;

    // 0x1428db392: add rcx, rdx
    rcx = t292;

    // 0x1428db395: imul rcx, r12
    rcx = v9346;

    // 0x1428db399: sub rdx, rcx
    rdx = t293;

    // 0x1428db3a6: add rsi, rdx
    rsi = t294;

    // 0x1428db3a9: imul rsi, qword ptr [rbp - 0x30]
    rsi = t295;

    // 0x1428db3ae: sub rdx, rsi
    rdx = t296;

    // 0x1428db3bb: add rdi, rdx
    rdi = t297;

    // 0x1428db3be: imul rdi, r14
    rdi = v9390;

    // 0x1428db3c2: sub rdx, rdi
    rdx = t298;

    // 0x1428db3cf: add r8, rdx
    r8 = t299;

    // 0x1428db3d6: sub rdx, r8
    rdx = v9402;

    // 0x1428db3dd: sub rdx, r9
    rdx = v9424;

    // 0x1428db3e0: mov r11, r9
    r11 = v9432;

    // 0x1428db3ed: add r9, rdx
    r9 = t300;

    // 0x1428db3f4: add rax, qword ptr [rbp - 0x100]
    rax = t301;

    // 0x1428db3fb: add rax, rcx
    rax = t302;

    // 0x1428db3fe: add rax, rsi
    rax = t303;

    // 0x1428db401: add rax, rdi
    rax = t304;

    // 0x1428db404: add rax, r8
    rax = v9484;

    // 0x1428db407: add rax, r11
    rax = v9492;

    // 0x1428db40a: add rax, r9
    rax = v9500;

    // 0x1428db40d: add rax, qword ptr [r10]
    rax = t305;

    // 0x1428db41a: add rcx, rax
    rcx = t306;

    // 0x1428db41d: mov r12, r10
    r12 = v8904;

    // 0x1428db427: pop rbp
    rbp = v2057;

    // 0x14049377a: mov rsp, r12
    rsp = v9534;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6892;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7539;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7677;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7692;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7801;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = t307;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8172;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8318;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8354;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8833;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8517;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8992;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v9568;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v9619;

    // 0x14001ac30: mov rdi, rcx
    rdi = v9562;

    // 0x14001ac3d: imul rdx, rax
    rdx = t308;

    // 0x14001ac41: mov r15, rdx
    r15 = v9836;

    // 0x14001ac44: shr r15, 0x20
    r15 = t309;

    // 0x14001ac48: mov rcx, rdx
    rcx = v9836;

    // 0x14001ac4b: shr rcx, 0x3c
    rcx = t310;

    // 0x14001ac4f: shr r15, cl
    r15 = t311;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = t312;

    // 0x14001ac5f: imul r15, rax
    r15 = t313;

    // 0x14001ac63: xor r15, rbx
    r15 = t314;

    // 0x14001ac70: imul rax, r15
    rax = t315;

    // 0x14001ac7e: xor r8, rax
    r8 = t316;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v9907;

    // 0x14027c200: mov rax, rcx
    rax = v9909;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t317;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t318;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t319;
    *(uint8_t*)0x7fff001fee4e = t320;
    *(uint8_t*)0x7fff001fee4d = t321;
    *(uint8_t*)0x7fff001fee4c = t322;
    *(uint8_t*)0x7fff001fee4b = t323;
    *(uint8_t*)0x7fff001fee4a = t324;
    *(uint8_t*)0x7fff001fee49 = t325;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t326;
    *(uint8_t*)0x7fff001fee76 = t327;
    *(uint8_t*)0x7fff001fee75 = t328;
    *(uint8_t*)0x7fff001fee74 = t329;
    *(uint8_t*)0x7fff001fee73 = t330;
    *(uint8_t*)0x7fff001fee72 = t331;
    *(uint8_t*)0x7fff001fee71 = t332;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t333;
    *(uint8_t*)0x7fff001fee96 = t334;
    *(uint8_t*)0x7fff001fee95 = t335;
    *(uint8_t*)0x7fff001fee94 = t336;
    *(uint8_t*)0x7fff001fee93 = t337;
    *(uint8_t*)0x7fff001fee92 = t338;
    *(uint8_t*)0x7fff001fee91 = t339;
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
    *(uint8_t*)0x7fff001feecf = t340;
    *(uint8_t*)0x7fff001feece = t341;
    *(uint8_t*)0x7fff001feecd = t342;
    *(uint8_t*)0x7fff001feecc = t343;
    *(uint8_t*)0x7fff001feecb = t344;
    *(uint8_t*)0x7fff001feeca = t345;
    *(uint8_t*)0x7fff001feec9 = t346;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t347;
    *(uint8_t*)0x7fff001fee26 = t348;
    *(uint8_t*)0x7fff001fee25 = t349;
    *(uint8_t*)0x7fff001fee24 = t350;
    *(uint8_t*)0x7fff001fee23 = t351;
    *(uint8_t*)0x7fff001fee22 = t352;
    *(uint8_t*)0x7fff001fee21 = t353;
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
    *(uint8_t*)0x7fff001fef2f = t354;
    *(uint8_t*)0x7fff001fef2e = t355;
    *(uint8_t*)0x7fff001fef2d = t356;
    *(uint8_t*)0x7fff001fef2c = t357;
    *(uint8_t*)0x7fff001fef2b = t358;
    *(uint8_t*)0x7fff001fef2a = t359;
    *(uint8_t*)0x7fff001fef29 = t360;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t361;
    *(uint8_t*)0x7fff001fef3e = t362;
    *(uint8_t*)0x7fff001fef3d = t363;
    *(uint8_t*)0x7fff001fef3c = t364;
    *(uint8_t*)0x7fff001fef3b = t365;
    *(uint8_t*)0x7fff001fef3a = t366;
    *(uint8_t*)0x7fff001fef39 = t367;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t368;
    *(uint8_t*)0x7fff001fef46 = t369;
    *(uint8_t*)0x7fff001fef45 = t370;
    *(uint8_t*)0x7fff001fef44 = t371;
    *(uint8_t*)0x7fff001fef43 = t372;
    *(uint8_t*)0x7fff001fef42 = t373;
    *(uint8_t*)0x7fff001fef41 = t374;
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
    *(uint8_t*)0x7fff001fef67 = t375;
    *(uint8_t*)0x7fff001fef66 = t376;
    *(uint8_t*)0x7fff001fef65 = t377;
    *(uint8_t*)0x7fff001fef64 = t378;
    *(uint8_t*)0x7fff001fef63 = t379;
    *(uint8_t*)0x7fff001fef62 = t380;
    *(uint8_t*)0x7fff001fef61 = t381;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t382;
    *(uint8_t*)0x7fff001fef96 = t383;
    *(uint8_t*)0x7fff001fef95 = t384;
    *(uint8_t*)0x7fff001fef94 = t385;
    *(uint8_t*)0x7fff001fef93 = t386;
    *(uint8_t*)0x7fff001fef92 = t387;
    *(uint8_t*)0x7fff001fef91 = t388;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t389;
    *(uint8_t*)0x7fff001fef9e = t390;
    *(uint8_t*)0x7fff001fef9d = t391;
    *(uint8_t*)0x7fff001fef9c = t392;
    *(uint8_t*)0x7fff001fef9b = t393;
    *(uint8_t*)0x7fff001fef9a = t394;
    *(uint8_t*)0x7fff001fef99 = t395;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t396;
    *(uint8_t*)0x7fff001fefb6 = t397;
    *(uint8_t*)0x7fff001fefb5 = t398;
    *(uint8_t*)0x7fff001fefb4 = t399;
    *(uint8_t*)0x7fff001fefb3 = t400;
    *(uint8_t*)0x7fff001fefb2 = t401;
    *(uint8_t*)0x7fff001fefb1 = t402;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403abf1d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14223b329: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14223b33a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1428d9cb5: push rbp
    *(uint8_t*)0x7fff001fee37 = t375;
    *(uint8_t*)0x7fff001fee36 = t376;
    *(uint8_t*)0x7fff001fee35 = t377;
    *(uint8_t*)0x7fff001fee34 = t378;
    *(uint8_t*)0x7fff001fee33 = t379;
    *(uint8_t*)0x7fff001fee32 = t380;
    *(uint8_t*)0x7fff001fee31 = t381;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428d9cd2: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x38a59e203df8f129;

    // 0x1428d9ce3: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x19278d2e9215575b;

    // 0x1428d9cf7: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xe6aeb90d779ace49;

    // 0x1428d9d0a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x19278d2e9215575c;

    // 0x1428d9d1b: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v2857;

    // 0x1428d9d2f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xe6aeb90d779ace4a;

    // 0x1428d9d42: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x38a59e203df8f12a;

    // 0x1428d9d5f: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v2919;

    // 0x1428d9dea: cmp r9, rax
    *(bytes<0>*)<sym> = t403;

    // 0x1428d9dfb: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t404;
    *(uint8_t*)0x7fff001fee0e = t405;
    *(uint8_t*)0x7fff001fee0d = t406;
    *(uint8_t*)0x7fff001fee0c = t407;
    *(uint8_t*)0x7fff001fee0b = t408;
    *(uint8_t*)0x7fff001fee0a = t409;
    *(uint8_t*)0x7fff001fee09 = t410;
    *(uint64_t*)0x7fff001fee08 = v2956;

    // 0x1428d9e21: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t411;
    *(uint8_t*)0x7fff001fedbe = t412;
    *(uint8_t*)0x7fff001fedbd = t413;
    *(uint8_t*)0x7fff001fedbc = t414;
    *(uint8_t*)0x7fff001fedbb = t415;
    *(uint8_t*)0x7fff001fedba = t416;
    *(uint8_t*)0x7fff001fedb9 = t417;
    *(uint64_t*)0x7fff001fedb8 = v3065;

    // 0x1428d9e32: cmp rdi, rax
    *(bytes<0>*)<sym> = t418;

    // 0x1428d9e72: cmp rdi, rax
    *(bytes<0>*)<sym> = t419;

    // 0x1428d9ef2: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v3273;

    // 0x1428d9f28: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v3382;

    // 0x1428d9fec: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v2855;

    // 0x1428d9ff6: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3697;

    // 0x1428da00c: cmp r8, rax
    *(bytes<0>*)<sym> = t420;

    // 0x1428da01f: mov qword ptr [rbp - 0x158], r14
    *(uint8_t*)0x7fff001fecdf = t421;
    *(uint8_t*)0x7fff001fecde = t422;
    *(uint8_t*)0x7fff001fecdd = t423;
    *(uint8_t*)0x7fff001fecdc = t424;
    *(uint8_t*)0x7fff001fecdb = t425;
    *(uint8_t*)0x7fff001fecda = t426;
    *(uint8_t*)0x7fff001fecd9 = t427;
    *(uint64_t*)0x7fff001fecd8 = v3582;

    // 0x1428da04b: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t428;
    *(uint8_t*)0x7fff001fecee = t429;
    *(uint8_t*)0x7fff001feced = t430;
    *(uint8_t*)0x7fff001fecec = t431;
    *(uint8_t*)0x7fff001feceb = t432;
    *(uint8_t*)0x7fff001fecea = t433;
    *(uint8_t*)0x7fff001fece9 = t434;
    *(uint64_t*)0x7fff001fece8 = v3631;

    // 0x1428da05c: cmp r8, rax
    *(bytes<0>*)<sym> = t435;

    // 0x1428da08d: mov edx, edi
    *(bytes<0>*)<sym> = t436;

    // 0x1428da0a7: cmp r8, r14
    *(bytes<0>*)<sym> = t437;

    // 0x1428da0b2: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3935;

    // 0x1428da0b8: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v2887;

    // 0x1428da0cc: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3989;

    // 0x1428da0db: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4011;

    // 0x1428da0e7: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v2906;

    // 0x1428da0ed: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4046;

    // 0x1428da0fa: movzx eax, al
    *(bytes<0>*)<sym> = t438;
    *(bytes<0>*)<sym> = t439;

    // 0x1428da0fd: and eax, ebx
    *(bytes<0>*)<sym> = t440;

    // 0x1428da0ff: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = t441;
    *(uint8_t*)0x7fff001fec06 = t442;
    *(uint8_t*)0x7fff001fec05 = t443;
    *(uint8_t*)0x7fff001fec04 = t444;
    *(uint8_t*)0x7fff001fec03 = t445;
    *(uint8_t*)0x7fff001fec02 = t446;
    *(uint8_t*)0x7fff001fec01 = t447;
    *(uint64_t*)0x7fff001fec00 = v4085;

    // 0x1428da109: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t448;
    *(uint8_t*)0x7fff001fecd6 = t449;
    *(uint8_t*)0x7fff001fecd5 = t450;
    *(uint8_t*)0x7fff001fecd4 = t451;
    *(uint8_t*)0x7fff001fecd3 = t445;
    *(uint8_t*)0x7fff001fecd2 = t446;
    *(uint8_t*)0x7fff001fecd1 = t447;
    *(uint64_t*)0x7fff001fecd0 = v4103;

    // 0x1428da11f: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3980;

    // 0x1428da14d: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t452;
    *(uint8_t*)0x7fff001fed86 = t453;
    *(uint8_t*)0x7fff001fed85 = t454;
    *(uint8_t*)0x7fff001fed84 = t455;
    *(uint8_t*)0x7fff001fed83 = t456;
    *(uint8_t*)0x7fff001fed82 = t457;
    *(uint8_t*)0x7fff001fed81 = t458;
    *(uint64_t*)0x7fff001fed80 = v4157;

    // 0x1428da1d7: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0xef;
    *(uint8_t*)0x7fff001fecf6 = 0xfb;
    *(uint8_t*)0x7fff001fecf5 = 0x98;
    *(uint8_t*)0x7fff001fecf4 = 0x99;
    *(uint8_t*)0x7fff001fecf3 = 0xf2;
    *(uint8_t*)0x7fff001fecf2 = 0xa1;
    *(uint8_t*)0x7fff001fecf1 = 0x6c;
    *(uint64_t*)0x7fff001fecf0 = v4284;

    // 0x1428da1eb: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x60;
    *(uint8_t*)0x7fff001fed16 = 0xa1;
    *(uint8_t*)0x7fff001fed15 = 0x39;
    *(uint8_t*)0x7fff001fed14 = 0x77;
    *(uint8_t*)0x7fff001fed13 = 0x6c;
    *(uint8_t*)0x7fff001fed12 = 0x3c;
    *(uint8_t*)0x7fff001fed11 = 0x3a;
    *(uint64_t*)0x7fff001fed10 = v4304;

    // 0x1428da1ff: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4325;

    // 0x1428da213: mov qword ptr [rbp - 0x238], rsi
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v4346;

    // 0x1428da227: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t459;
    *(uint8_t*)0x7fff001fed46 = t460;
    *(uint8_t*)0x7fff001fed45 = t461;
    *(uint8_t*)0x7fff001fed44 = t462;
    *(uint8_t*)0x7fff001fed43 = t463;
    *(uint8_t*)0x7fff001fed42 = t464;
    *(uint8_t*)0x7fff001fed41 = t465;
    *(uint64_t*)0x7fff001fed40 = v4367;

    // 0x1428da23b: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = t466;
    *(uint8_t*)0x7fff001fec3e = t467;
    *(uint8_t*)0x7fff001fec3d = t468;
    *(uint8_t*)0x7fff001fec3c = t469;
    *(uint8_t*)0x7fff001fec3b = t470;
    *(uint8_t*)0x7fff001fec3a = t471;
    *(uint8_t*)0x7fff001fec39 = t472;
    *(uint64_t*)0x7fff001fec38 = v4388;

    // 0x1428da24f: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4409;

    // 0x1428da263: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4430;

    // 0x1428da277: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t473;
    *(uint8_t*)0x7fff001fed5e = t474;
    *(uint8_t*)0x7fff001fed5d = t475;
    *(uint8_t*)0x7fff001fed5c = t476;
    *(uint8_t*)0x7fff001fed5b = t477;
    *(uint8_t*)0x7fff001fed5a = t478;
    *(uint8_t*)0x7fff001fed59 = t479;
    *(uint64_t*)0x7fff001fed58 = v4451;

    // 0x1428da28b: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t480;
    *(uint8_t*)0x7fff001fecae = t481;
    *(uint8_t*)0x7fff001fecad = t482;
    *(uint8_t*)0x7fff001fecac = t483;
    *(uint8_t*)0x7fff001fecab = t484;
    *(uint8_t*)0x7fff001fecaa = t485;
    *(uint8_t*)0x7fff001feca9 = t486;
    *(uint64_t*)0x7fff001feca8 = v4472;

    // 0x1428da2b9: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t487;
    *(uint8_t*)0x7fff001fec9e = t488;
    *(uint8_t*)0x7fff001fec9d = t489;
    *(uint8_t*)0x7fff001fec9c = t490;
    *(uint8_t*)0x7fff001fec9b = t491;
    *(uint8_t*)0x7fff001fec9a = t492;
    *(uint8_t*)0x7fff001fec99 = t493;
    *(uint64_t*)0x7fff001fec98 = v4516;

    // 0x1428da2cb: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xcc;
    *(uint8_t*)0x7fff001fed26 = 0xef;
    *(uint8_t*)0x7fff001fed25 = 0x33;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x2e;
    *(uint8_t*)0x7fff001fed22 = 0x17;
    *(uint8_t*)0x7fff001fed21 = 0xa7;
    *(uint64_t*)0x7fff001fed20 = v4533;

    // 0x1428da2d6: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t494;
    *(uint8_t*)0x7fff001fecfe = t495;
    *(uint8_t*)0x7fff001fecfd = t496;
    *(uint8_t*)0x7fff001fecfc = t497;
    *(uint8_t*)0x7fff001fecfb = t498;
    *(uint8_t*)0x7fff001fecfa = t499;
    *(uint8_t*)0x7fff001fecf9 = t500;
    *(uint64_t*)0x7fff001fecf8 = v4546;

    // 0x1428da2e1: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4559;

    // 0x1428da2ec: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4572;

    // 0x1428da2f7: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4585;

    // 0x1428da302: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4598;

    // 0x1428da30d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t501;
    *(uint8_t*)0x7fff001fed7e = t502;
    *(uint8_t*)0x7fff001fed7d = t503;
    *(uint8_t*)0x7fff001fed7c = t504;
    *(uint8_t*)0x7fff001fed7b = t505;
    *(uint8_t*)0x7fff001fed7a = t506;
    *(uint8_t*)0x7fff001fed79 = t507;
    *(uint64_t*)0x7fff001fed78 = v4611;

    // 0x1428da318: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4624;

    // 0x1428da323: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4637;

    // 0x1428da331: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t508;
    *(uint8_t*)0x7fff001fec96 = t509;
    *(uint8_t*)0x7fff001fec95 = t510;
    *(uint8_t*)0x7fff001fec94 = t511;
    *(uint8_t*)0x7fff001fec93 = t512;
    *(uint8_t*)0x7fff001fec92 = t513;
    *(uint8_t*)0x7fff001fec91 = t514;
    *(uint64_t*)0x7fff001fec90 = v4650;

    // 0x1428da346: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4665;

    // 0x1428da354: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4678;

    // 0x1428da362: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t515;
    *(uint8_t*)0x7fff001fec66 = t516;
    *(uint8_t*)0x7fff001fec65 = t517;
    *(uint8_t*)0x7fff001fec64 = t518;
    *(uint8_t*)0x7fff001fec63 = t519;
    *(uint8_t*)0x7fff001fec62 = t520;
    *(uint8_t*)0x7fff001fec61 = t521;
    *(uint64_t*)0x7fff001fec60 = v4691;

    // 0x1428da370: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v4704;

    // 0x1428da37e: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v4717;

    // 0x1428da38c: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v4730;

    // 0x1428da39a: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v4743;

    // 0x1428da3a8: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v4756;

    // 0x1428da3b6: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = t522;
    *(uint8_t*)0x7fff001fec26 = t523;
    *(uint8_t*)0x7fff001fec25 = t524;
    *(uint8_t*)0x7fff001fec24 = t525;
    *(uint8_t*)0x7fff001fec23 = t526;
    *(uint8_t*)0x7fff001fec22 = t527;
    *(uint8_t*)0x7fff001fec21 = t528;
    *(uint64_t*)0x7fff001fec20 = v4769;

    // 0x1428da3c4: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v4782;

    // 0x1428da3d2: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v4795;

    // 0x1428da3e0: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v4808;

    // 0x1428da3eb: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4821;

    // 0x1428da3f3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4834;

    // 0x1428da3f7: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v4514;

    // 0x1428da405: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4858;

    // 0x1428da4fe: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5069;

    // 0x1428da5ad: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = t529;
    *(uint8_t*)0x7fff001fec76 = t530;
    *(uint8_t*)0x7fff001fec75 = t531;
    *(uint8_t*)0x7fff001fec74 = t532;
    *(uint8_t*)0x7fff001fec73 = t533;
    *(uint8_t*)0x7fff001fec72 = t534;
    *(uint8_t*)0x7fff001fec71 = t535;
    *(uint64_t*)0x7fff001fec70 = v5257;

    // 0x1428da5c8: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = t536;
    *(uint8_t*)0x7fff001ff00e = t537;
    *(uint8_t*)0x7fff001ff00d = t538;
    *(uint8_t*)0x7fff001ff00c = t539;
    *(uint8_t*)0x7fff001ff00b = t540;
    *(uint8_t*)0x7fff001ff00a = t541;
    *(uint8_t*)0x7fff001ff009 = t542;
    *(uint64_t*)0x7fff001ff008 = v5278;

    // 0x1428da5f6: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v4663;

    // 0x1428da610: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v5370;

    // 0x1428da641: movups xmmword ptr [rdx + r11], xmm2
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint8_t*)0x7fff001febe8 = 0x0;
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint128_t*)0x7fff001febe0 = 0x0;

    // 0x1428da653: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x86;
    *(uint8_t*)0x7fff001feda6 = 0x36;
    *(uint8_t*)0x7fff001feda5 = 0xef;
    *(uint8_t*)0x7fff001feda4 = 0x9c;
    *(uint8_t*)0x7fff001feda3 = 0x14;
    *(uint8_t*)0x7fff001feda2 = 0xbe;
    *(uint8_t*)0x7fff001feda1 = 0xd5;
    *(uint64_t*)0x7fff001feda0 = v4033;

    // 0x1428da707: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5644;

    // 0x1428da717: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5661;

    // 0x1428da72a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5678;

    // 0x1428da73b: mov qword ptr [rbp - 0x178], r14
    *(uint8_t*)0x7fff001fecbf = t543;
    *(uint8_t*)0x7fff001fecbe = t544;
    *(uint8_t*)0x7fff001fecbd = t545;
    *(uint8_t*)0x7fff001fecbc = t546;
    *(uint8_t*)0x7fff001fecbb = t547;
    *(uint8_t*)0x7fff001fecba = t548;
    *(uint8_t*)0x7fff001fecb9 = t549;
    *(uint64_t*)0x7fff001fecb8 = v5695;

    // 0x1428da74a: mov qword ptr [rbp - 0x1d8], r12
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v5714;

    // 0x1428da767: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t550;
    *(uint8_t*)0x7fff001fedb6 = t551;
    *(uint8_t*)0x7fff001fedb5 = t552;
    *(uint8_t*)0x7fff001fedb4 = t553;
    *(uint8_t*)0x7fff001fedb3 = t554;
    *(uint8_t*)0x7fff001fedb2 = t555;
    *(uint8_t*)0x7fff001fedb1 = t556;
    *(uint64_t*)0x7fff001fedb0 = v5750;

    // 0x1428da78d: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5801;

    // 0x1428da7c0: mov dword ptr [rax + rcx], ebx
    *(uint8_t*)0x7fff001febe3 = 0x77;
    *(uint8_t*)0x7fff001febe2 = 0xad;
    *(uint8_t*)0x7fff001febe1 = 0x2b;
    *(uint32_t*)0x7fff001febe0 = 0x77ad2b5c;

    // 0x1428da7df: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5897;

    // 0x1428da82a: cmp r12, rcx
    *(bytes<0>*)<sym> = t557;

    // 0x1428da839: and eax, ebx
    *(bytes<0>*)<sym> = t558;

    // 0x1428da844: mov r9d, ecx
    *(bytes<0>*)<sym> = t559;

    // 0x1428da86d: movzx r14d, r9b
    *(bytes<0>*)<sym> = t560;
    *(bytes<0>*)<sym> = t561;

    // 0x1428da871: and r14d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t562;

    // 0x1428da884: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t563;
    *(uint8_t*)0x7fff001fedce = t564;
    *(uint8_t*)0x7fff001fedcd = t565;
    *(uint8_t*)0x7fff001fedcc = t566;
    *(uint8_t*)0x7fff001fedcb = t567;
    *(uint8_t*)0x7fff001fedca = t568;
    *(uint8_t*)0x7fff001fedc9 = t569;
    *(uint64_t*)0x7fff001fedc8 = v6008;

    // 0x1428da8da: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t570;
    *(uint8_t*)0x7fff001fee06 = t571;
    *(uint8_t*)0x7fff001fee05 = t572;
    *(uint8_t*)0x7fff001fee04 = t573;
    *(uint8_t*)0x7fff001fee03 = t574;
    *(uint8_t*)0x7fff001fee02 = t575;
    *(uint8_t*)0x7fff001fee01 = t576;
    *(uint64_t*)0x7fff001fee00 = v6079;

    // 0x1428da8ec: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x42;
    *(uint8_t*)0x7fff001fedd6 = 0xd2;
    *(uint8_t*)0x7fff001fedd5 = 0x3e;
    *(uint8_t*)0x7fff001fedd4 = 0xcd;
    *(uint8_t*)0x7fff001fedd3 = 0x80;
    *(uint8_t*)0x7fff001fedd2 = 0x79;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v6233;

    // 0x1428da900: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6262;

    // 0x1428da967: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t577;
    *(uint8_t*)0x7fff001fedde = t578;
    *(uint8_t*)0x7fff001feddd = t579;
    *(uint8_t*)0x7fff001feddc = t580;
    *(uint8_t*)0x7fff001feddb = t581;
    *(uint8_t*)0x7fff001fedda = t582;
    *(uint8_t*)0x7fff001fedd9 = t583;
    *(uint64_t*)0x7fff001fedd8 = v6377;

    // 0x1428da98e: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v6437;

    // 0x1428da9cb: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t584;
    *(uint8_t*)0x7fff001fedc6 = t585;
    *(uint8_t*)0x7fff001fedc5 = t586;
    *(uint8_t*)0x7fff001fedc4 = t587;
    *(uint8_t*)0x7fff001fedc3 = t588;
    *(uint8_t*)0x7fff001fedc2 = t589;
    *(uint8_t*)0x7fff001fedc1 = t590;
    *(uint64_t*)0x7fff001fedc0 = v6512;

    // 0x1428daa2b: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t591;
    *(uint8_t*)0x7fff001fedbe = t592;
    *(uint8_t*)0x7fff001fedbd = t593;
    *(uint8_t*)0x7fff001fedbc = t594;
    *(uint8_t*)0x7fff001fedbb = t595;
    *(uint8_t*)0x7fff001fedba = t596;
    *(uint8_t*)0x7fff001fedb9 = t597;
    *(uint64_t*)0x7fff001fedb8 = v6594;

    // 0x1428daab1: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x9f;
    *(uint8_t*)0x7fff001fede6 = 0x5e;
    *(uint8_t*)0x7fff001fede5 = 0xc6;
    *(uint8_t*)0x7fff001fede4 = 0x88;
    *(uint8_t*)0x7fff001fede3 = 0x93;
    *(uint8_t*)0x7fff001fede2 = 0xc3;
    *(uint8_t*)0x7fff001fede1 = 0xc5;
    *(uint64_t*)0x7fff001fede0 = v6749;

    // 0x1428dac4f: mov qword ptr [r8], rax
    *(uint8_t*)0x7fff001fee47 = t598;
    *(uint8_t*)0x7fff001fee46 = t599;
    *(uint8_t*)0x7fff001fee45 = t600;
    *(uint8_t*)0x7fff001fee44 = t601;
    *(uint8_t*)0x7fff001fee43 = t602;
    *(uint8_t*)0x7fff001fee42 = t603;
    *(uint8_t*)0x7fff001fee41 = t604;
    *(uint64_t*)0x7fff001fee40 = v7235;

    // 0x1428dac58: mov qword ptr [r8 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t605;
    *(uint8_t*)0x7fff001fee4e = t606;
    *(uint8_t*)0x7fff001fee4d = t607;
    *(uint8_t*)0x7fff001fee4c = t608;
    *(uint8_t*)0x7fff001fee4b = t609;
    *(uint8_t*)0x7fff001fee4a = t610;
    *(uint8_t*)0x7fff001fee49 = t611;
    *(uint64_t*)0x7fff001fee48 = v6892;

    // 0x1428daca8: mov qword ptr [r8 + 0x10], r9
    *(uint64_t*)0x7fff001fee50 = v7285;

    // 0x1428dacb9: mov qword ptr [r8 + 0x18], r10
    *(uint64_t*)0x7fff001fee58 = v7293;

    // 0x1428dacbd: mov qword ptr [r8 + 0x20], rax
    *(uint64_t*)0x7fff001fee60 = v7368;

    // 0x1428dacc1: mov qword ptr [r8 + 0x28], rdi
    *(uint64_t*)0x7fff001fee68 = v7376;

    // 0x1428dad41: mov qword ptr [r8 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t612;
    *(uint8_t*)0x7fff001fee76 = t613;
    *(uint8_t*)0x7fff001fee75 = t614;
    *(uint8_t*)0x7fff001fee74 = t615;
    *(uint8_t*)0x7fff001fee73 = t616;
    *(uint8_t*)0x7fff001fee72 = t617;
    *(uint8_t*)0x7fff001fee71 = t618;
    *(uint64_t*)0x7fff001fee70 = v7539;

    // 0x1428dad68: mov qword ptr [rdi + 0x38], rax
    *(uint64_t*)0x7fff001fee78 = v7562;

    // 0x1428dad6c: mov qword ptr [rdi + 0x40], rdx
    *(uint64_t*)0x7fff001fee80 = v7581;

    // 0x1428dad76: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7613;

    // 0x1428dadae: mov qword ptr [rdi + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t619;
    *(uint8_t*)0x7fff001fee8e = t620;
    *(uint8_t*)0x7fff001fee8d = t621;
    *(uint8_t*)0x7fff001fee8c = t622;
    *(uint8_t*)0x7fff001fee8b = t623;
    *(uint8_t*)0x7fff001fee8a = t624;
    *(uint8_t*)0x7fff001fee89 = t625;
    *(uint64_t*)0x7fff001fee88 = v7677;

    // 0x1428dadb9: mov qword ptr [rdi + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t626;
    *(uint8_t*)0x7fff001fee96 = t627;
    *(uint8_t*)0x7fff001fee95 = t628;
    *(uint8_t*)0x7fff001fee94 = t629;
    *(uint8_t*)0x7fff001fee93 = t630;
    *(uint8_t*)0x7fff001fee92 = t631;
    *(uint8_t*)0x7fff001fee91 = t632;
    *(uint64_t*)0x7fff001fee90 = v7692;

    // 0x1428dade0: mov qword ptr [rdi + 0x60], rdx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v7728;

    // 0x1428dae1b: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t633;
    *(uint8_t*)0x7fff001fee26 = t634;
    *(uint8_t*)0x7fff001fee25 = t635;
    *(uint8_t*)0x7fff001fee24 = t636;
    *(uint8_t*)0x7fff001fee23 = t637;
    *(uint8_t*)0x7fff001fee22 = t638;
    *(uint8_t*)0x7fff001fee21 = t639;
    *(uint64_t*)0x7fff001fee20 = v7779;

    // 0x1428dae65: mov qword ptr [rdi + 0x58], rax
    *(uint64_t*)0x7fff001fee98 = v7715;

    // 0x1428dae69: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t640;
    *(uint8_t*)0x7fff001fed86 = t641;
    *(uint8_t*)0x7fff001fed85 = t642;
    *(uint8_t*)0x7fff001fed84 = t643;
    *(uint8_t*)0x7fff001fed83 = t644;
    *(uint8_t*)0x7fff001fed82 = t645;
    *(uint8_t*)0x7fff001fed81 = t646;
    *(uint64_t*)0x7fff001fed80 = v7331;

    // 0x1428daea0: mov qword ptr [rdi + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t647;
    *(uint8_t*)0x7fff001feece = t648;
    *(uint8_t*)0x7fff001feecd = t649;
    *(uint8_t*)0x7fff001feecc = t650;
    *(uint8_t*)0x7fff001feecb = t651;
    *(uint8_t*)0x7fff001feeca = t652;
    *(uint8_t*)0x7fff001feec9 = t653;
    *(uint64_t*)0x7fff001feec8 = v7801;

    // 0x1428daea7: mov qword ptr [rdi + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t654;
    *(uint8_t*)0x7fff001feefe = t655;
    *(uint8_t*)0x7fff001feefd = t656;
    *(uint8_t*)0x7fff001feefc = t657;
    *(uint8_t*)0x7fff001feefb = t658;
    *(uint8_t*)0x7fff001feefa = t659;
    *(uint8_t*)0x7fff001feef9 = t660;
    *(uint64_t*)0x7fff001feef8 = v7927;

    // 0x1428daeae: mov qword ptr [rdi + 0xb0], r10
    *(uint8_t*)0x7fff001feef7 = t661;
    *(uint8_t*)0x7fff001feef6 = t662;
    *(uint8_t*)0x7fff001feef5 = t663;
    *(uint8_t*)0x7fff001feef4 = t664;
    *(uint8_t*)0x7fff001feef3 = t665;
    *(uint8_t*)0x7fff001feef2 = t666;
    *(uint8_t*)0x7fff001feef1 = t667;
    *(uint64_t*)0x7fff001feef0 = v7917;

    // 0x1428daf71: mov qword ptr [rbx + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t668;
    *(uint8_t*)0x7fff001fef2e = t669;
    *(uint8_t*)0x7fff001fef2d = t670;
    *(uint8_t*)0x7fff001fef2c = t671;
    *(uint8_t*)0x7fff001fef2b = t672;
    *(uint8_t*)0x7fff001fef2a = t673;
    *(uint8_t*)0x7fff001fef29 = t674;
    *(uint64_t*)0x7fff001fef28 = v8172;

    // 0x1428db007: mov qword ptr [rbx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t675;
    *(uint8_t*)0x7fff001fef36 = t676;
    *(uint8_t*)0x7fff001fef35 = t677;
    *(uint8_t*)0x7fff001fef34 = t678;
    *(uint8_t*)0x7fff001fef33 = t679;
    *(uint8_t*)0x7fff001fef32 = t680;
    *(uint8_t*)0x7fff001fef31 = t681;
    *(uint64_t*)0x7fff001fef30 = v8318;

    // 0x1428db02b: mov qword ptr [rbx + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t682;
    *(uint8_t*)0x7fff001fef3e = t683;
    *(uint8_t*)0x7fff001fef3d = t684;
    *(uint8_t*)0x7fff001fef3c = t685;
    *(uint8_t*)0x7fff001fef3b = t686;
    *(uint8_t*)0x7fff001fef3a = t687;
    *(uint8_t*)0x7fff001fef39 = t688;
    *(uint64_t*)0x7fff001fef38 = v8354;

    // 0x1428db058: mov qword ptr [rbx + 0x110], rax
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v8383;

    // 0x1428db05f: mov qword ptr [rbx + 0x118], rdx
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v8396;

    // 0x1428db076: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t689;
    *(uint8_t*)0x7fff001fee26 = t690;
    *(uint8_t*)0x7fff001fee25 = t691;
    *(uint8_t*)0x7fff001fee24 = t692;
    *(uint8_t*)0x7fff001fee23 = t693;
    *(uint8_t*)0x7fff001fee22 = t694;
    *(uint8_t*)0x7fff001fee21 = t695;
    *(uint64_t*)0x7fff001fee20 = v8432;

    // 0x1428db0be: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8495;

    // 0x1428db1c7: mov qword ptr [rdx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t696;
    *(uint8_t*)0x7fff001fef66 = t697;
    *(uint8_t*)0x7fff001fef65 = t698;
    *(uint8_t*)0x7fff001fef64 = t699;
    *(uint8_t*)0x7fff001fef63 = t700;
    *(uint8_t*)0x7fff001fef62 = t701;
    *(uint8_t*)0x7fff001fef61 = t702;
    *(uint64_t*)0x7fff001fef60 = v8833;

    // 0x1428db1f2: mov qword ptr [rdx + 0x128], rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8517;

    // 0x1428db1f9: mov qword ptr [rdx + 0x160], r11
    *(uint64_t*)0x7fff001fefa0 = v8888;

    // 0x1428db200: mov qword ptr [rdx + 0x168], r8
    *(uint64_t*)0x7fff001fefa8 = v8896;

    // 0x1428db242: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t703;
    *(uint8_t*)0x7fff001fefb6 = t704;
    *(uint8_t*)0x7fff001fefb5 = t705;
    *(uint8_t*)0x7fff001fefb4 = t706;
    *(uint8_t*)0x7fff001fefb3 = t707;
    *(uint8_t*)0x7fff001fefb2 = t708;
    *(uint8_t*)0x7fff001fefb1 = t709;
    *(uint64_t*)0x7fff001fefb0 = v8992;

    // 0x1428db26f: mov qword ptr [r10 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v9034;

    // 0x1428db276: mov qword ptr [r10 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v9021;

    // 0x1428db2b7: mov qword ptr [r10 + 0x190], rdi
    *(uint64_t*)0x7fff001fefd0 = v9117;

    // 0x1428db2be: mov qword ptr [r10 + 0x188], rax
    *(uint64_t*)0x7fff001fefc8 = v9109;

    // 0x1428db365: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t710;
    *(uint8_t*)0x7fff001fefde = t711;
    *(uint8_t*)0x7fff001fefdd = t712;
    *(uint8_t*)0x7fff001fefdc = t713;
    *(uint8_t*)0x7fff001fefdb = t714;
    *(uint8_t*)0x7fff001fefda = t715;
    *(uint8_t*)0x7fff001fefd9 = t716;
    *(uint64_t*)0x7fff001fefd8 = v9313;

    // 0x14049377d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x37;
    *(uint64_t*)0x7fff001fee38 = 0x140493782;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    *(bytes<0>*)<sym> = t717;

    // 0x14049378a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x37;
    *(uint64_t*)0x7fff001feff8 = 0x14049378e;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t718;
    *(uint8_t*)0x7fff001feff6 = t719;
    *(uint8_t*)0x7fff001feff5 = t720;
    *(uint8_t*)0x7fff001feff4 = t721;
    *(uint8_t*)0x7fff001feff3 = t722;
    *(uint8_t*)0x7fff001feff2 = t723;
    *(uint8_t*)0x7fff001feff1 = t724;
    *(uint64_t*)0x7fff001feff0 = v9599;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t725;
    *(uint8_t*)0x7fff001fefee = t726;
    *(uint8_t*)0x7fff001fefed = t727;
    *(uint8_t*)0x7fff001fefec = t728;
    *(uint8_t*)0x7fff001fefeb = t729;
    *(uint8_t*)0x7fff001fefea = t730;
    *(uint8_t*)0x7fff001fefe9 = t731;
    *(uint64_t*)0x7fff001fefe8 = v9574;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t732;
    *(uint8_t*)0x7fff001fefe6 = t733;
    *(uint8_t*)0x7fff001fefe5 = t734;
    *(uint8_t*)0x7fff001fefe4 = t735;
    *(uint8_t*)0x7fff001fefe3 = t736;
    *(uint8_t*)0x7fff001fefe2 = t737;
    *(uint8_t*)0x7fff001fefe1 = t738;
    *(uint64_t*)0x7fff001fefe0 = v9597;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = t739;
    *(uint8_t*)0x7fff001fefde = t740;
    *(uint8_t*)0x7fff001fefdd = t741;
    *(uint8_t*)0x7fff001fefdc = t742;
    *(uint8_t*)0x7fff001fefdb = t743;
    *(uint8_t*)0x7fff001fefda = t744;
    *(uint8_t*)0x7fff001fefd9 = t745;
    *(uint64_t*)0x7fff001fefd8 = v9572;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t746;
    *(uint8_t*)0x7fff001fefd6 = t747;
    *(uint8_t*)0x7fff001fefd5 = t748;
    *(uint8_t*)0x7fff001fefd4 = t749;
    *(uint8_t*)0x7fff001fefd3 = t750;
    *(uint8_t*)0x7fff001fefd2 = t751;
    *(uint8_t*)0x7fff001fefd1 = t752;
    *(uint64_t*)0x7fff001fefd0 = v9582;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t753;
    *(uint8_t*)0x7fff001fefce = t754;
    *(uint8_t*)0x7fff001fefcd = t755;
    *(uint8_t*)0x7fff001fefcc = t756;
    *(uint8_t*)0x7fff001fefcb = t757;
    *(uint8_t*)0x7fff001fefca = t758;
    *(uint8_t*)0x7fff001fefc9 = t759;
    *(uint64_t*)0x7fff001fefc8 = v9615;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t760;
    *(uint8_t*)0x7fff001fefc6 = t761;
    *(uint8_t*)0x7fff001fefc5 = t762;
    *(uint8_t*)0x7fff001fefc4 = t763;
    *(uint8_t*)0x7fff001fefc3 = t764;
    *(uint8_t*)0x7fff001fefc2 = t765;
    *(uint8_t*)0x7fff001fefc1 = t766;
    *(uint64_t*)0x7fff001fefc0 = v9613;

    // 0x14001abfa: movdqa xmmword ptr [rsp + 0x110], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14001ac04: movdqa xmmword ptr [rsp + 0x100], xmm9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14001ac0e: movdqa xmmword ptr [rsp + 0xf0], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14001ac18: movdqa xmmword ptr [rsp + 0xe0], xmm7
    *(uint8_t*)0x7fff001fef8f = v7949;
    *(uint8_t*)0x7fff001fef8e = v7950;
    *(uint8_t*)0x7fff001fef8d = v7951;
    *(uint8_t*)0x7fff001fef8c = v7952;
    *(uint8_t*)0x7fff001fef8b = v7953;
    *(uint8_t*)0x7fff001fef8a = v7954;
    *(uint8_t*)0x7fff001fef89 = v7955;
    *(uint8_t*)0x7fff001fef88 = v7956;
    *(uint8_t*)0x7fff001fef87 = v7960;
    *(uint8_t*)0x7fff001fef86 = v7961;
    *(uint8_t*)0x7fff001fef85 = v7962;
    *(uint8_t*)0x7fff001fef84 = v7963;
    *(uint8_t*)0x7fff001fef83 = v7964;
    *(uint8_t*)0x7fff001fef82 = v7965;
    *(uint8_t*)0x7fff001fef81 = v7966;
    *(uint128_t*)0x7fff001fef80 = v9586;

    // 0x14001ac21: movdqa xmmword ptr [rsp + 0xd0], xmm6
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

    // 0x14001ac8e: call 0x14027c200
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x1;
    *(uint8_t*)0x7fff001fee99 = 0xac;
    *(uint64_t*)0x7fff001fee98 = 0x14001ac93;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t767;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t768;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = t769;
    *(uint8_t*)0x7fff001fee96 = t770;
    *(uint8_t*)0x7fff001fee95 = t771;
    *(uint8_t*)0x7fff001fee94 = t772;
    *(uint8_t*)0x7fff001fee93 = t773;
    *(uint8_t*)0x7fff001fee92 = t774;
    *(uint8_t*)0x7fff001fee91 = t775;
    *(uint64_t*)0x7fff001fee90 = v9832;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x27;
    *(uint8_t*)0x7fff001fee89 = 0xc3;
    *(uint64_t*)0x7fff001fee88 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee87 = 0x1;
    *(uint8_t*)0x7fff001fee86 = 0x1;
    *(uint8_t*)0x7fff001fee85 = 0x1;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x1;
    *(uint8_t*)0x7fff001fee82 = 0x1;
    *(uint8_t*)0x7fff001fee81 = 0x1;
    *(uint64_t*)0x7fff001fee80 = v9934;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = t776;
    *(uint8_t*)0x7fff001fee7e = t777;
    *(uint8_t*)0x7fff001fee7d = t778;
    *(uint8_t*)0x7fff001fee7c = t779;
    *(uint8_t*)0x7fff001fee7b = t780;
    *(uint8_t*)0x7fff001fee7a = t781;
    *(uint8_t*)0x7fff001fee79 = t782;
    *(uint64_t*)0x7fff001fee78 = v9893;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v9936;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v9909;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v9930;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x27;
    *(uint8_t*)0x7fff001fee29 = 0xc3;
    *(uint64_t*)0x7fff001fee28 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee27 = t783;
    *(uint8_t*)0x7fff001fee26 = t784;
    *(uint8_t*)0x7fff001fee25 = t785;
    *(uint8_t*)0x7fff001fee24 = t786;
    *(uint8_t*)0x7fff001fee23 = t787;
    *(uint8_t*)0x7fff001fee22 = t788;
    *(uint8_t*)0x7fff001fee21 = t789;
    *(uint64_t*)0x7fff001fee20 = v9830;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x3;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint32_t*)0x7fff001fee10 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee17 = 0x2;
    *(uint8_t*)0x7fff001fee16 = 0x10;
    *(uint8_t*)0x7fff001fee15 = 0x8;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee1b = 0x7f;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0xe3;
    *(uint32_t*)0x7fff001fee18 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee1f = 0xbf;
    *(uint8_t*)0x7fff001fee1e = 0xeb;
    *(uint8_t*)0x7fff001fee1d = 0xfb;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint32_t*)0x7fff001fee1c = 0xbfebfbff;
```
