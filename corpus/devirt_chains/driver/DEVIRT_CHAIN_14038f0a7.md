# Devirtualized pseudocode — chain driver_14038f0a7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038f0a7` |
| seed | `0xd95ba5458e1d8c00` |
| insns_emulated | `1280` |
| expected_insns | `1136` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1130 |
| raw mem_writes | 1619 |
| stmts after lifting | 2749 |
| constant-only writes before fold | 1330 |
| constant-only writes after fold  | 1330 |
| byte-stores coalesced | 169 |
| stmts killed by DCE | 795 |
| CSE duplicate RHS avoided | 20 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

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
    t1 = zext<?>(v2795)
    t2 = (v2920 ^ v2918)
    t3 = (v2924 * v2918)
    t4 = (v2935 >> 0x3c)
    t5 = (v2961 >> 0x2a)
    t6 = zext<?>(v2972)
    t7 = (v2965 >> (zext<64>(extract<7:0>(v2937)) & 0x3f))
    t8 = (v2975 ^ v2931)
    t9 = (v2991 ^ v2989)
   t10 = (v2995 * v2989)
   t11 = (v3006 >> 0x3c)
   t12 = (v3015 >> 0x2a)
   t13 = zext<?>(v3026)
   t14 = (v3019 >> (zext<64>(extract<7:0>(v3008)) & 0x3f))
   t15 = (v2982 * v2918)
   t16 = (v3029 ^ v3002)
   t17 = (v3040 * v2989)
   t18 = (v3036 ^ v3047)
   t19 = (v3071 ^ v3058)
   t20 = (v3073 * v3058)
   t21 = (v3084 >> 0x3c)
   t22 = (v3093 >> 0x2a)
   t23 = zext<?>(v3108)
   t24 = (v3101 >> (zext<64>(extract<7:0>(v3086)) & 0x3f))
   t25 = (v3118 ^ v3051)
   t26 = (v3111 ^ v3080)
   t27 = (v3127 * v3058)
   t28 = (v3134 ^ v3047)
   t29 = (v3156 ^ v3149)
   t30 = (v3158 | v3120)
   t31 = concat(0x0, ((v3198 == 1) ? 0x1 : 0x0))
   t32 = (v2993 ^ v3202)
   t33 = (v3204 * v3202)
   t34 = (v3215 >> 0x3c)
   t35 = (v3224 >> 0x2a)
   t36 = zext<?>(v3235)
   t37 = (v3228 >> (zext<64>(extract<7:0>(v3217)) & 0x3f))
   t38 = (v3238 ^ v3211)
   t39 = (v3245 * v3202)
   t40 = (v3252 ^ v3047)
   t41 = concat(0x0, ((v3278 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v3282)
   t43 = (v2910 * v3283)
   t44 = (v3311 + v3319)
   t45 = (v3335 ^ v3333)
   t46 = (v3337 * v3333)
   t47 = (v3348 >> 0x3c)
   t48 = (v3376 >> 0x26)
   t49 = zext<?>(v3387)
   t50 = (v3380 >> (zext<64>(extract<7:0>(v3350)) & 0x3f))
   t51 = (v3390 ^ v3344)
   t52 = (v3397 * v3333)
   t53 = (v3410 ^ v3408)
   t54 = (v3412 * v3408)
   t55 = (v3423 >> 0x3c)
   t56 = (v3432 >> 0x26)
   t57 = zext<?>(v3443)
   t58 = (v3436 >> (zext<64>(extract<7:0>(v3425)) & 0x3f))
   t59 = (v3446 ^ v3419)
   t60 = (v3473 ^ v3471)
   t61 = (v3486 * v3471)
   t62 = (v3497 >> 0x3c)
   t63 = (v3506 >> 0x26)
   t64 = zext<?>(v3521)
   t65 = (v3514 >> (zext<64>(extract<7:0>(v3499)) & 0x3f))
   t66 = (v3453 * v3408)
   t67 = (v3331 ^ v3535)
   t68 = (v3537 * v3535)
   t69 = (v3548 >> 0x3c)
   t70 = (v3557 >> 0x26)
   t71 = zext<?>(v3568)
   t72 = (v3561 >> (zext<64>(extract<7:0>(v3550)) & 0x3f))
   t73 = (v3524 ^ v3493)
   t74 = (v3578 * v3471)
   t75 = (v3571 ^ v3544)
   t76 = (v3589 * v3535)
   t77 = (v3531 ^ v3404)
   t78 = (v3585 ^ v3404)
   t79 = (v3596 ^ v3404)
   t80 = concat(0x0, ((v3649 == 0) ? 0x1 : 0x0))
   t81 = concat(0x0, ((v3649 == 1) ? 0x1 : 0x0))
   t82 = (v3668 ^ v3613)
   t83 = concat(0x0, ((v3682 == 0) ? 0x1 : 0x0))
   t84 = (v3697 ^ v3606)
   t85 = concat(0x0, ((v3711 == 0) ? 0x1 : 0x0))
   t86 = (v3706 | v3677)
   t87 = concat(0x0, ((v3738 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v3742)
   t89 = (v3937 * v3965)
   t90 = (v3957 + v3967)
   t91 = (v3743 * v3880)
   t92 = (v4005 * v3990)
   t93 = (v4007 - v3880)
   t94 = (v3895 + v4011)
   t95 = (v3897 + v4011)
   t96 = (v4143 * v3965)
   t97 = (v4175 + v4183)
   t98 = zext<?>(v4199)
   t99 = (v4383 * v4187)
  t100 = (v4415 + v4423)
  t101 = (v4658 * v3882)
  t102 = (v4863 ^ v4861)
  t103 = (v4865 * v4861)
  t104 = (v4876 >> 0x3c)
  t105 = concat(extract<63:8>(v4872), 0x66)
  t106 = (v4885 >> 0x26)
  t107 = zext<?>(v4898)
  t108 = (v4891 >> (zext<64>(extract<7:0>(v4878)) & 0x3f))
  t109 = (v4901 ^ v4887)
  t110 = (v4908 * v4861)
  t111 = (v4915 ^ v3404)
  t112 = (v4939 ^ v4937)
  t113 = (v4941 * v4937)
  t114 = (v4952 >> 0x3c)
  t115 = (v4978 >> 0x24)
  t116 = zext<?>(v4989)
  t117 = (v4982 >> (zext<64>(extract<7:0>(v4954)) & 0x3f))
  t118 = (v4992 ^ v4948)
  t119 = (v4673 ^ v5006)
  t120 = (v5010 * v5006)
  t121 = (v5021 >> 0x3c)
  t122 = (v5030 >> 0x24)
  t123 = zext<?>(v5041)
  t124 = (v5034 >> (zext<64>(extract<7:0>(v5023)) & 0x3f))
  t125 = (v4999 * v4937)
  t126 = (v5044 ^ v5017)
  t127 = (v5055 * v5006)
  t128 = (v5051 ^ v5062)
  t129 = (v5075 ^ v5073)
  t130 = (v5079 * v5073)
  t131 = (v5090 >> 0x3c)
  t132 = (v5099 >> 0x24)
  t133 = zext<?>(v5110)
  t134 = (v5103 >> (zext<64>(extract<7:0>(v5092)) & 0x3f))
  t135 = (v5120 ^ v5066)
  t136 = (v5113 ^ v5086)
  t137 = (v5129 * v5073)
  t138 = (v5136 ^ v5062)
  t139 = (v5147 ^ v5140)
  t140 = (v5156 + v4919)
  t141 = (v5158 * v3743)
  t142 = (v5192 - v5166)
  t143 = (v5149 | v5122)
  t144 = concat(0x59945dd5d774dd, ((v5211 == 1) ? 0x1 : 0x0))
  t145 = (v5225 ^ v5223)
  t146 = (v5238 * v5223)
  t147 = (v5249 >> 0x3c)
  t148 = (v5258 >> 0x24)
  t149 = zext<?>(v5269)
  t150 = (v5262 >> (zext<64>(extract<7:0>(v5251)) & 0x3f))
  t151 = (v5272 ^ v5245)
  t152 = (v5285 * v5223)
  t153 = concat(0x0, (0x1 & ((v5211 == 1) ? 0x1 : 0x0)))
  t154 = (v5292 ^ v5062)
  t155 = concat(0x0, ((v5320 == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v5327)
  t157 = zext<?>(v5330)
  t158 = (v5351 ^ v5349)
  t159 = (v5353 * v5349)
  t160 = (v5364 >> 0x3c)
  t161 = (v5373 >> 0x24)
  t162 = zext<?>(v5384)
  t163 = (v5377 >> (zext<64>(extract<7:0>(v5366)) & 0x3f))
  t164 = (v5387 ^ v5360)
  t165 = (v5394 * v5349)
  t166 = (v5401 ^ v5062)
  t167 = (v5202 + v5166)
  t168 = (v5405 - v5412)
  t169 = (v5428 + v5420)
  t170 = (v5442 ^ v5438)
  t171 = (v5444 * v5438)
  t172 = (v5455 >> 0x3c)
  t173 = (v5483 >> 0x20)
  t174 = zext<?>(v5494)
  t175 = (v5487 >> (zext<64>(extract<7:0>(v5457)) & 0x3f))
  t176 = (v5430 * v5331)
  t177 = (v5504 + v5412)
  t178 = (v5497 ^ v5451)
  t179 = (v5516 * v5438)
  t180 = (v5529 ^ v5527)
  t181 = (v5531 * v5527)
  t182 = (v5542 >> 0x3c)
  t183 = (v5551 >> 0x20)
  t184 = zext<?>(v5562)
  t185 = (v5555 >> (zext<64>(extract<7:0>(v5544)) & 0x3f))
  t186 = (v5565 ^ v5538)
  t187 = (v5572 * v5527)
  t188 = (v5523 ^ v5579)
  t189 = (v5590 ^ v5583)
  t190 = (v5601 ^ v5599)
  t191 = (v5603 * v5599)
  t192 = (v5614 >> 0x3c)
  t193 = (v5623 >> 0x20)
  t194 = zext<?>(v5634)
  t195 = (v5627 >> (zext<64>(extract<7:0>(v5616)) & 0x3f))
  t196 = (v5637 ^ v5610)
  t197 = (v5644 * v5599)
  t198 = (v5651 ^ v5579)
  t199 = (v5662 ^ v5655)
  t200 = (v5682 - v5508)
  t201 = (v5664 | v5592)
  t202 = concat(extract<63:8>(v5709), ((v5714 == 1) ? 0x1 : 0x0))
  t203 = concat(extract<63:8>(v5709), (((v5714 == 1) ? 0x1 : 0x0) & 0x1))
  t204 = (v5727 ^ v5725)
  t205 = (v5729 * v5725)
  t206 = (v5740 >> 0x3c)
  t207 = (v5749 >> 0x20)
  t208 = zext<?>(v5760)
  t209 = (v5753 >> (zext<64>(extract<7:0>(v5742)) & 0x3f))
  t210 = (v5763 ^ v5736)
  t211 = (v5770 * v5725)
  t212 = (v5777 ^ v5579)
  t213 = concat(0x0, ((v5796 == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v5803)
  t215 = zext<?>(v5806)
  t216 = (v5827 ^ v5825)
  t217 = (v5829 * v5825)
  t218 = (v5840 >> 0x3c)
  t219 = (v5849 >> 0x20)
  t220 = zext<?>(v5862)
  t221 = (v5855 >> (zext<64>(extract<7:0>(v5842)) & 0x3f))
  t222 = (v5865 ^ v5851)
  t223 = (v5872 * v5825)
  t224 = (v5879 ^ v5579)
  t225 = (v5883 - v5508)
  t226 = (v5890 - v5705)
  t227 = (v5954 + v5898)
  t228 = (v5956 * v5807)
  t229 = (v5705 + v6197)
  t230 = (v6214 + v5508)
  t231 = (v6224 - v6216)
  t232 = (v6293 ^ v6291)
  t233 = (v6295 * v6291)
  t234 = (v6306 >> 0x3c)
  t235 = (v6315 >> 0x2a)
  t236 = zext<?>(v6328)
  t237 = (v6321 >> (zext<64>(extract<7:0>(v6308)) & 0x3f))
  t238 = (v6331 ^ v6317)
  t239 = (v6338 * v6291)
  t240 = (v6345 ^ v3047)
  t241 = (v6367 - v5508)
  t242 = (v6369 - v5705)
  t243 = (v6377 - v6197)
  t244 = (v6401 + v6393)
  t245 = (v6216 + v3763)
  t246 = (v6427 + v6419)
  t247 = (v6460 * v3990)
  t248 = (v6479 + v4011)
  t249 = (v6516 & 0xffffffffffffff00)
  t250 = (v6525 | v6518)
  t251 = (v6556 | v6543)
  t252 = (v6558 | v3651)
  t253 = (v6565 | v3684)
  t254 = (v6799 * v6599)
  t255 = (v6816 * v6599)
  t256 = (v6822 * v6527)
  t257 = (v6824 - v6514)
  t258 = (v6828 + v6838)
  t259 = (v6527 - v6842)
  t260 = (v6861 * v6869)
  t261 = (v6709 * v6869)
  t262 = (v6765 * v6869)
  t263 = (v6941 * v6869)
  t264 = (v6599 * v6964)
  t265 = (v6981 * v3882)
  t266 = (v6987 * v6966)
  t267 = (v6989 - v6964)
  t268 = (v6983 + v6993)
  t269 = (v7024 + v6993)
  t270 = (v7026 - v7009)
  t271 = (v7034 * v6869)
  t272 = (v7057 + v6818)
  t273 = (v6818 - v7067)
  t274 = (v7090 + v7082)
  t275 = (v7092 * v6869)
  t276 = (v7115 | v6666)
  t277 = (v7126 | v7124)
  t278 = (v7128 | v7117)
  t279 = (v7117 * v7153)
  t280 = (v6487 - v7155)
  t281 = (v7167 + v7159)
  t282 = (v6462 + v7177)
  t283 = (v7155 + v7189)
  t284 = (v7179 + v7193)
  t285 = (v7153 - v7193)
  t286 = (v7211 - v7155)
  t287 = (v7213 - v7189)
  t288 = (v7229 * v7124)
  t289 = (v7195 + v7231)
  t290 = (v7221 - v7231)
  t291 = (v7203 - v7231)
  t292 = (v7321 - v7325)
  t293 = -(v7325)
  t294 = (v7325 + v7345)
  t295 = (v7327 - v7345)
  t296 = (v6838 + v7345)
  t297 = (v7337 - v7345)
  t298 = (v7347 + v7381)
  t299 = (v7363 + v7381)
  t300 = (v7371 - v7381)
  t301 = -(v7393)
  t302 = (v7417 * v7124)
  t303 = (v7385 + v7419)
  t304 = (v7401 - v7419)
  t305 = (v7409 - v7419)
  t306 = (v7499 * v7492)
  t307 = (v7505 + v7501)
  t308 = (v7507 * v2792)
  t309 = (v7545 ^ v7323)
  t310 = (v7588 - v7581)
  t311 = (v7614 + v7581)
  t312 = (v7671 - v7679)
  t313 = (v7681 - v7689)
  t314 = (v7714 + v6993)
  t315 = (v7716 - v7679)
  t316 = (v7724 - v7689)
  t317 = (v7732 - v7699)
  t318 = (v7748 * v7651)
  t319 = (v7082 - v7100)
  t320 = (v7762 + v7754)
  t321 = (v7754 - v7772)
  t322 = (v7795 + v7787)
  t323 = (v7797 * v7651)
  t324 = (v7651 | v7379)
  t325 = (v7818 + v7846)
  t326 = (v7828 - v7846)
  t327 = (v7838 - v7846)
  t328 = (v7809 * v7856)
  t329 = (v7848 + v7872)
  t330 = (v7864 - v7872)
  t331 = (v7856 - v7872)
  t332 = (v7949 + v6732)
  t333 = -(v7951)
  t334 = (v6536 | v7651)
  t335 = (v7969 * v7979)
  t336 = (v7986 + v7961)
  t337 = (v8009 + v6916)
  t338 = -(v8011)
  t339 = (v8029 * v7979)
  t340 = (v8037 + v8021)
  t341 = (v8060 - v7581)
  t342 = (v8070 + v7581)
  t343 = (v8095 * v6966)
  t344 = (v6993 + v4200)
  t345 = (v8097 + v3789)
  t346 = (v8101 - v8117)
  t347 = (v8109 + v8117)
  t348 = (v8119 - v8135)
  t349 = (v8127 + v8135)
  t350 = (v8137 - v8153)
  t351 = (v8145 + v8153)
  t352 = (v8155 - v7750)
  t353 = (v7740 - v7750)
  t354 = (v8163 + v7750)
  t355 = (v8240 - v8242)
  t356 = (v8256 - v8242)
  t357 = (v8258 - v8252)
  t358 = (v8276 + v8274)
  t359 = (v8242 + v3763)
  t360 = (v8286 + v8252)
  t361 = (v8302 + v8294)
  t362 = (v7787 - v7805)
  t363 = (v8343 + v8335)
  t364 = (v8365 + v8357)
  t365 = (v8379 + v3815)
  t366 = (v8381 + v7067)
  t367 = (v8389 + v7100)
  t368 = (v8397 + v7772)
  t369 = (v8405 + v7805)
  t370 = (v8429 + v6441)
  t371 = (v8445 + v8437)
  t372 = (v8539 * v8754)
  t373 = (v8760 >> 0x20)
  t374 = (v8769 >> 0x3c)
  t375 = (v8762 >> (zext<64>(extract<7:0>(v8771)) & 0x3f))
  t376 = (v8778 ^ v8756)
  t377 = (v8787 * v8754)
  t378 = (v8794 ^ v8750)
  t379 = (v8805 * v8798)
  t380 = (v8811 ^ v8807)
  t381 = concat(extract<63:8>(v8813), 0x0)
  t382 = concat(extract<63:8>(v8813), 0x8)
  t383 = extract<63:56>(v2048)
  t384 = extract<55:48>(v2048)
  t385 = extract<47:40>(v2048)
  t386 = extract<39:32>(v2048)
  t387 = extract<31:24>(v2048)
  t388 = extract<23:16>(v2048)
  t389 = extract<15:8>(v2048)
  t390 = extract<63:56>(v2050)
  t391 = extract<55:48>(v2050)
  t392 = extract<47:40>(v2050)
  t393 = extract<39:32>(v2050)
  t394 = extract<31:24>(v2050)
  t395 = extract<23:16>(v2050)
  t396 = extract<15:8>(v2050)
  t397 = extract<63:56>(v2054)
  t398 = extract<55:48>(v2054)
  t399 = extract<47:40>(v2054)
  t400 = extract<39:32>(v2054)
  t401 = extract<31:24>(v2054)
  t402 = extract<23:16>(v2054)
  t403 = extract<15:8>(v2054)
  t404 = extract<63:56>(v2058)
  t405 = extract<55:48>(v2058)
  t406 = extract<47:40>(v2058)
  t407 = extract<39:32>(v2058)
  t408 = extract<31:24>(v2058)
  t409 = extract<23:16>(v2058)
  t410 = extract<15:8>(v2058)
  t411 = extract<63:56>(v2056)
  t412 = extract<55:48>(v2056)
  t413 = extract<47:40>(v2056)
  t414 = extract<39:32>(v2056)
  t415 = extract<31:24>(v2056)
  t416 = extract<23:16>(v2056)
  t417 = extract<15:8>(v2056)
  t418 = extract<63:56>(v2051)
  t419 = extract<55:48>(v2051)
  t420 = extract<47:40>(v2051)
  t421 = extract<39:32>(v2051)
  t422 = extract<31:24>(v2051)
  t423 = extract<23:16>(v2051)
  t424 = extract<15:8>(v2051)
  t425 = extract<63:56>(v2053)
  t426 = extract<55:48>(v2053)
  t427 = extract<47:40>(v2053)
  t428 = extract<39:32>(v2053)
  t429 = extract<31:24>(v2053)
  t430 = extract<23:16>(v2053)
  t431 = extract<15:8>(v2053)
  t432 = extract<63:56>(v2055)
  t433 = extract<55:48>(v2055)
  t434 = extract<47:40>(v2055)
  t435 = extract<39:32>(v2055)
  t436 = extract<31:24>(v2055)
  t437 = extract<23:16>(v2055)
  t438 = extract<15:8>(v2055)
  t439 = extract<63:56>(v2057)
  t440 = extract<55:48>(v2057)
  t441 = extract<47:40>(v2057)
  t442 = extract<39:32>(v2057)
  t443 = extract<31:24>(v2057)
  t444 = extract<23:16>(v2057)
  t445 = extract<15:8>(v2057)
  t446 = extract<63:56>(v2403)
  t447 = extract<55:48>(v2403)
  t448 = extract<47:40>(v2403)
  t449 = extract<39:32>(v2403)
  t450 = extract<31:24>(v2403)
  t451 = extract<23:16>(v2403)
  t452 = extract<15:8>(v2403)
  t453 = extract<63:56>(v2059)
  t454 = extract<55:48>(v2059)
  t455 = extract<47:40>(v2059)
  t456 = extract<39:32>(v2059)
  t457 = extract<31:24>(v2059)
  t458 = extract<23:16>(v2059)
  t459 = extract<15:8>(v2059)
  t460 = extract<63:56>(v2049)
  t461 = extract<55:48>(v2049)
  t462 = extract<47:40>(v2049)
  t463 = extract<39:32>(v2049)
  t464 = extract<31:24>(v2049)
  t465 = extract<23:16>(v2049)
  t466 = extract<15:8>(v2049)
  t467 = extract<15:0>(v2057)
  t468 = zext<?>(v2794)
  t469 = extract<31:0>(v2937)
  t470 = extract<31:0>(v3008)
  t471 = extract<63:56>(v2993)
  t472 = extract<55:48>(v2993)
  t473 = extract<47:40>(v2993)
  t474 = extract<39:32>(v2993)
  t475 = extract<31:24>(v2795)
  t476 = extract<23:16>(v2795)
  t477 = extract<31:0>(v3086)
  t478 = extract<63:56>(v3047)
  t479 = extract<55:48>(v3047)
  t480 = extract<47:40>(v3047)
  t481 = extract<39:32>(v3047)
  t482 = extract<31:24>(v3047)
  t483 = extract<23:16>(v3047)
  t484 = extract<15:8>(v3047)
  t485 = extract<31:0>(v3217)
  t486 = (v3256 - v3263)
  t487 = (extract<31:0>(v3280) & extract<31:0>(v3200))
  t488 = extract<63:56>(v3283)
  t489 = extract<55:48>(v3283)
  t490 = extract<47:40>(v3283)
  t491 = extract<39:32>(v3283)
  t492 = extract<31:24>(v3282)
  t493 = extract<23:16>(v3282)
  t494 = extract<15:8>(v3282)
  t495 = extract<31:0>(v3350)
  t496 = extract<31:0>(v3425)
  t497 = extract<63:56>(v3331)
  t498 = extract<55:48>(v3331)
  t499 = extract<47:40>(v3331)
  t500 = extract<39:32>(v3331)
  t501 = extract<31:24>(v3331)
  t502 = extract<23:16>(v3331)
  t503 = extract<15:8>(v3331)
  t504 = extract<31:0>(v3499)
  t505 = extract<31:0>(v3550)
  t506 = (v3620 - v3627)
  t507 = (extract<31:0>(v3666) & extract<31:0>(v3740))
  t508 = extract<63:56>(v3743)
  t509 = extract<55:48>(v3743)
  t510 = extract<47:40>(v3743)
  t511 = extract<39:32>(v3743)
  t512 = extract<31:24>(v3742)
  t513 = extract<23:16>(v3742)
  t514 = extract<15:8>(v3742)
  t515 = extract<63:56>(v3776)
  t516 = extract<55:48>(v3776)
  t517 = extract<47:40>(v3776)
  t518 = extract<39:32>(v3776)
  t519 = extract<31:24>(v3776)
  t520 = extract<23:16>(v3776)
  t521 = extract<15:8>(v3776)
  t522 = extract<63:56>(v3789)
  t523 = extract<55:48>(v3789)
  t524 = extract<47:40>(v3789)
  t525 = extract<39:32>(v3789)
  t526 = extract<31:24>(v3789)
  t527 = extract<23:16>(v3789)
  t528 = extract<15:8>(v3789)
  t529 = extract<63:56>(v3802)
  t530 = extract<55:48>(v3802)
  t531 = extract<47:40>(v3802)
  t532 = extract<39:32>(v3802)
  t533 = extract<31:24>(v3802)
  t534 = extract<23:16>(v3802)
  t535 = extract<15:8>(v3802)
  t536 = extract<63:56>(v3828)
  t537 = extract<55:48>(v3828)
  t538 = extract<47:40>(v3828)
  t539 = extract<39:32>(v3828)
  t540 = extract<31:24>(v3828)
  t541 = extract<23:16>(v3828)
  t542 = extract<15:8>(v3828)
  t543 = extract<63:56>(v3882)
  t544 = extract<55:48>(v3882)
  t545 = extract<47:40>(v3882)
  t546 = extract<39:32>(v3882)
  t547 = extract<31:24>(v3882)
  t548 = extract<23:16>(v3882)
  t549 = extract<15:8>(v3882)
  t550 = extract<63:56>(v3880)
  t551 = extract<55:48>(v3880)
  t552 = extract<47:40>(v3880)
  t553 = extract<39:32>(v3880)
  t554 = extract<31:24>(v3880)
  t555 = extract<23:16>(v3880)
  t556 = extract<15:8>(v3880)
  t557 = extract<63:56>(v3990)
  t558 = extract<55:48>(v3990)
  t559 = extract<47:40>(v3990)
  t560 = extract<39:32>(v3990)
  t561 = extract<31:24>(v3990)
  t562 = extract<23:16>(v3990)
  t563 = extract<15:8>(v3990)
  t564 = extract<63:56>(v4011)
  t565 = extract<55:48>(v4011)
  t566 = extract<47:40>(v4011)
  t567 = extract<39:32>(v4011)
  t568 = extract<31:24>(v4011)
  t569 = extract<23:16>(v4011)
  t570 = extract<15:8>(v4011)
  t571 = extract<63:56>(v4030)
  t572 = extract<55:48>(v4030)
  t573 = extract<47:40>(v4030)
  t574 = extract<39:32>(v4030)
  t575 = extract<31:24>(v4030)
  t576 = extract<23:16>(v4030)
  t577 = extract<15:8>(v4030)
  t578 = extract<63:56>(v4049)
  t579 = extract<55:48>(v4049)
  t580 = extract<47:40>(v4049)
  t581 = extract<39:32>(v4049)
  t582 = extract<31:24>(v4049)
  t583 = extract<23:16>(v4049)
  t584 = extract<15:8>(v4049)
  t585 = extract<31:0>(v3789)
  t586 = extract<63:56>(v4200)
  t587 = extract<55:48>(v4200)
  t588 = extract<47:40>(v4200)
  t589 = extract<39:32>(v4200)
  t590 = extract<31:24>(v4660)
  t591 = extract<23:16>(v4660)
  t592 = extract<15:8>(v4660)
  t593 = extract<31:0>(v4660)
  t594 = extract<31:0>(v4878)
  t595 = extract<63:56>(v4919)
  t596 = extract<55:48>(v4919)
  t597 = extract<47:40>(v4919)
  t598 = extract<39:32>(v4919)
  t599 = extract<31:24>(v4919)
  t600 = extract<23:16>(v4919)
  t601 = extract<15:8>(v4919)
  t602 = extract<31:0>(v4954)
  t603 = extract<31:0>(v5023)
  t604 = extract<31:0>(v5092)
  t605 = extract<63:56>(v5077)
  t606 = extract<55:48>(v5077)
  t607 = extract<47:40>(v5077)
  t608 = extract<39:32>(v5077)
  t609 = extract<31:24>(v5077)
  t610 = extract<23:16>(v5077)
  t611 = extract<15:8>(v5077)
  t612 = extract<31:0>(v5251)
  t613 = (v5305 - v5312)
  t614 = (0x1 & ((v5211 == 1) ? 0x1 : 0x0))
  t615 = zext<?>(v5326)
  t616 = (extract<31:0>(v5324) & v5327)
  t617 = extract<63:56>(v5331)
  t618 = extract<55:48>(v5331)
  t619 = extract<47:40>(v5331)
  t620 = extract<39:32>(v5331)
  t621 = extract<31:24>(v5330)
  t622 = extract<23:16>(v5330)
  t623 = extract<15:8>(v5330)
  t624 = extract<31:0>(v5366)
  t625 = extract<31:0>(v5457)
  t626 = extract<31:0>(v5544)
  t627 = extract<31:0>(v5616)
  t628 = extract<31:0>(v5742)
  t629 = (v5781 - v5788)
  t630 = (((v5714 == 1) ? 0x1 : 0x0) & 0x1)
  t631 = zext<?>(v5802)
  t632 = (extract<31:0>(v5800) & v5803)
  t633 = extract<63:56>(v5807)
  t634 = extract<55:48>(v5807)
  t635 = extract<47:40>(v5807)
  t636 = extract<39:32>(v5807)
  t637 = extract<31:24>(v5806)
  t638 = extract<23:16>(v5806)
  t639 = extract<15:8>(v5806)
  t640 = extract<31:0>(v5842)
  t641 = extract<31:0>(v6308)
  t642 = extract<63:56>(v6349)
  t643 = extract<55:48>(v6349)
  t644 = extract<47:40>(v6349)
  t645 = extract<39:32>(v6349)
  t646 = extract<31:24>(v6349)
  t647 = extract<23:16>(v6349)
  t648 = extract<15:8>(v6349)
  t649 = extract<63:56>(v6441)
  t650 = extract<55:48>(v6441)
  t651 = extract<47:40>(v6441)
  t652 = extract<39:32>(v6441)
  t653 = extract<31:24>(v6441)
  t654 = extract<23:16>(v6441)
  t655 = extract<15:8>(v6441)
  t656 = extract<63:56>(v6572)
  t657 = extract<55:48>(v6572)
  t658 = extract<47:40>(v6572)
  t659 = extract<39:32>(v6572)
  t660 = extract<31:24>(v6572)
  t661 = extract<23:16>(v6572)
  t662 = extract<15:8>(v6572)
  t663 = extract<63:56>(v6801)
  t664 = extract<55:48>(v6801)
  t665 = extract<47:40>(v6801)
  t666 = extract<39:32>(v6801)
  t667 = extract<31:24>(v6801)
  t668 = extract<23:16>(v6801)
  t669 = extract<15:8>(v6801)
  t670 = extract<63:56>(v6842)
  t671 = extract<55:48>(v6842)
  t672 = extract<47:40>(v6842)
  t673 = extract<39:32>(v6842)
  t674 = extract<31:24>(v6842)
  t675 = extract<23:16>(v6842)
  t676 = extract<15:8>(v6842)
  t677 = extract<63:56>(v6871)
  t678 = extract<55:48>(v6871)
  t679 = extract<47:40>(v6871)
  t680 = extract<39:32>(v6871)
  t681 = extract<31:24>(v6871)
  t682 = extract<23:16>(v6871)
  t683 = extract<15:8>(v6871)
  t684 = extract<63:56>(v6886)
  t685 = extract<55:48>(v6886)
  t686 = extract<47:40>(v6886)
  t687 = extract<39:32>(v6886)
  t688 = extract<31:24>(v6886)
  t689 = extract<23:16>(v6886)
  t690 = extract<15:8>(v6886)
  t691 = extract<63:56>(v6901)
  t692 = extract<55:48>(v6901)
  t693 = extract<47:40>(v6901)
  t694 = extract<39:32>(v6901)
  t695 = extract<31:24>(v6901)
  t696 = extract<23:16>(v6901)
  t697 = extract<15:8>(v6901)
  t698 = extract<63:56>(v6949)
  t699 = extract<55:48>(v6949)
  t700 = extract<47:40>(v6949)
  t701 = extract<39:32>(v6949)
  t702 = extract<31:24>(v6949)
  t703 = extract<23:16>(v6949)
  t704 = extract<15:8>(v6949)
  t705 = extract<63:56>(v6966)
  t706 = extract<55:48>(v6966)
  t707 = extract<47:40>(v6966)
  t708 = extract<39:32>(v6966)
  t709 = extract<31:24>(v6966)
  t710 = extract<23:16>(v6966)
  t711 = extract<15:8>(v6966)
  t712 = extract<63:56>(v7009)
  t713 = extract<55:48>(v7009)
  t714 = extract<47:40>(v7009)
  t715 = extract<39:32>(v7009)
  t716 = extract<31:24>(v7009)
  t717 = extract<23:16>(v7009)
  t718 = extract<15:8>(v7009)
  t719 = extract<63:56>(v7042)
  t720 = extract<55:48>(v7042)
  t721 = extract<47:40>(v7042)
  t722 = extract<39:32>(v7042)
  t723 = extract<31:24>(v7042)
  t724 = extract<23:16>(v7042)
  t725 = extract<15:8>(v7042)
  t726 = extract<63:56>(v7067)
  t727 = extract<55:48>(v7067)
  t728 = extract<47:40>(v7067)
  t729 = extract<39:32>(v7067)
  t730 = extract<31:24>(v7067)
  t731 = extract<23:16>(v7067)
  t732 = extract<15:8>(v7067)
  t733 = extract<63:56>(v7100)
  t734 = extract<55:48>(v7100)
  t735 = extract<47:40>(v7100)
  t736 = extract<39:32>(v7100)
  t737 = extract<31:24>(v7100)
  t738 = extract<23:16>(v7100)
  t739 = extract<15:8>(v7100)
  t740 = extract<63:56>(v7135)
  t741 = extract<55:48>(v7135)
  t742 = extract<47:40>(v7135)
  t743 = extract<39:32>(v7135)
  t744 = extract<31:24>(v7135)
  t745 = extract<23:16>(v7135)
  t746 = extract<15:8>(v7135)
  t747 = extract<63:56>(v7297)
  t748 = extract<55:48>(v7297)
  t749 = extract<47:40>(v7297)
  t750 = extract<39:32>(v7297)
  t751 = extract<31:24>(v7297)
  t752 = extract<23:16>(v7297)
  t753 = extract<15:8>(v7297)
  t754 = extract<63:56>(v7287)
  t755 = extract<55:48>(v7287)
  t756 = extract<47:40>(v7287)
  t757 = extract<39:32>(v7287)
  t758 = extract<31:24>(v7287)
  t759 = extract<23:16>(v7287)
  t760 = extract<15:8>(v7287)
  t761 = extract<63:56>(v7471)
  t762 = extract<55:48>(v7471)
  t763 = extract<47:40>(v7471)
  t764 = extract<39:32>(v7471)
  t765 = extract<31:24>(v7471)
  t766 = extract<23:16>(v7471)
  t767 = extract<15:8>(v7471)
  t768 = extract<63:56>(v7515)
  t769 = extract<55:48>(v7515)
  t770 = extract<47:40>(v7515)
  t771 = extract<39:32>(v7515)
  t772 = extract<31:24>(v7515)
  t773 = extract<23:16>(v7515)
  t774 = extract<15:8>(v7515)
  t775 = extract<63:56>(v7618)
  t776 = extract<55:48>(v7618)
  t777 = extract<47:40>(v7618)
  t778 = extract<39:32>(v7618)
  t779 = extract<31:24>(v7618)
  t780 = extract<23:16>(v7618)
  t781 = extract<15:8>(v7618)
  t782 = extract<63:56>((v6536 | v7651))
  t783 = extract<55:48>((v6536 | v7651))
  t784 = extract<47:40>((v6536 | v7651))
  t785 = extract<39:32>((v6536 | v7651))
  t786 = extract<31:24>((v6536 | v7651))
  t787 = extract<23:16>((v6536 | v7651))
  t788 = extract<15:8>((v6536 | v7651))
  t789 = extract<63:56>(v7699)
  t790 = extract<55:48>(v7699)
  t791 = extract<47:40>(v7699)
  t792 = extract<39:32>(v7699)
  t793 = extract<31:24>(v7699)
  t794 = extract<23:16>(v7699)
  t795 = extract<15:8>(v7699)
  t796 = extract<63:56>(v7772)
  t797 = extract<55:48>(v7772)
  t798 = extract<47:40>(v7772)
  t799 = extract<39:32>(v7772)
  t800 = extract<31:24>(v7772)
  t801 = extract<23:16>(v7772)
  t802 = extract<15:8>(v7772)
  t803 = extract<63:56>(v7928)
  t804 = extract<55:48>(v7928)
  t805 = extract<47:40>(v7928)
  t806 = extract<39:32>(v7928)
  t807 = extract<31:24>(v7928)
  t808 = extract<23:16>(v7928)
  t809 = extract<15:8>(v7928)
  t810 = extract<63:56>(v7990)
  t811 = extract<55:48>(v7990)
  t812 = extract<47:40>(v7990)
  t813 = extract<39:32>(v7990)
  t814 = extract<31:24>(v7990)
  t815 = extract<23:16>(v7990)
  t816 = extract<15:8>(v7990)
  t817 = extract<63:56>(v8041)
  t818 = extract<55:48>(v8041)
  t819 = extract<47:40>(v8041)
  t820 = extract<39:32>(v8041)
  t821 = extract<31:24>(v8041)
  t822 = extract<23:16>(v8041)
  t823 = extract<15:8>(v8041)
  t824 = extract<63:56>(v8074)
  t825 = extract<55:48>(v8074)
  t826 = extract<47:40>(v8074)
  t827 = extract<39:32>(v8074)
  t828 = extract<31:24>(v8074)
  t829 = extract<23:16>(v8074)
  t830 = extract<15:8>(v8074)
  t831 = extract<63:56>(v8221)
  t832 = extract<55:48>(v8221)
  t833 = extract<47:40>(v8221)
  t834 = extract<39:32>(v8221)
  t835 = extract<31:24>(v8221)
  t836 = extract<23:16>(v8221)
  t837 = extract<15:8>(v8221)
  t838 = extract<63:56>(v8316)
  t839 = extract<55:48>(v8316)
  t840 = extract<47:40>(v8316)
  t841 = extract<39:32>(v8316)
  t842 = extract<31:24>(v8316)
  t843 = extract<23:16>(v8316)
  t844 = extract<15:8>(v8316)
  t845 = extract<63:56>(v8519)
  t846 = extract<55:48>(v8519)
  t847 = extract<47:40>(v8519)
  t848 = extract<39:32>(v8519)
  t849 = extract<31:24>(v8519)
  t850 = extract<23:16>(v8519)
  t851 = extract<15:8>(v8519)
  t852 = extract<63:56>(v8495)
  t853 = extract<55:48>(v8495)
  t854 = extract<47:40>(v8495)
  t855 = extract<39:32>(v8495)
  t856 = extract<31:24>(v8495)
  t857 = extract<23:16>(v8495)
  t858 = extract<15:8>(v8495)
  t859 = extract<63:56>(v8517)
  t860 = extract<55:48>(v8517)
  t861 = extract<47:40>(v8517)
  t862 = extract<39:32>(v8517)
  t863 = extract<31:24>(v8517)
  t864 = extract<23:16>(v8517)
  t865 = extract<15:8>(v8517)
  t866 = extract<63:56>(v8503)
  t867 = extract<55:48>(v8503)
  t868 = extract<47:40>(v8503)
  t869 = extract<39:32>(v8503)
  t870 = extract<31:24>(v8503)
  t871 = extract<23:16>(v8503)
  t872 = extract<15:8>(v8503)
  t873 = extract<63:56>(v8535)
  t874 = extract<55:48>(v8535)
  t875 = extract<47:40>(v8535)
  t876 = extract<39:32>(v8535)
  t877 = extract<31:24>(v8535)
  t878 = extract<23:16>(v8535)
  t879 = extract<15:8>(v8535)
  t880 = extract<63:56>(v8533)
  t881 = extract<55:48>(v8533)
  t882 = extract<47:40>(v8533)
  t883 = extract<39:32>(v8533)
  t884 = extract<31:24>(v8533)
  t885 = extract<23:16>(v8533)
  t886 = extract<15:8>(v8533)
  t887 = (v8813 - 0x40)
  t888 = (v8813 - 0x320)
  t889 = extract<63:56>(v8752)
  t890 = extract<55:48>(v8752)
  t891 = extract<47:40>(v8752)
  t892 = extract<39:32>(v8752)
  t893 = extract<31:24>(v8752)
  t894 = extract<23:16>(v8752)
  t895 = extract<15:8>(v8752)
  t896 = extract<63:56>(v8813)
  t897 = extract<55:48>(v8813)
  t898 = extract<47:40>(v8813)
  t899 = extract<39:32>(v8813)
  t900 = extract<31:24>(v8813)
  t901 = extract<23:16>(v8813)
  t902 = extract<15:8>(v8813)
  t903 = extract<63:56>(v8750)
  t904 = extract<55:48>(v8750)
  t905 = extract<47:40>(v8750)
  t906 = extract<39:32>(v8750)
  t907 = extract<31:24>(v8750)
  t908 = extract<23:16>(v8750)
  t909 = extract<15:8>(v8750)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410e285d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14062dcb4: mov rbp, rsp
    rbp = v2770;

    // 0x14062dcbe: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x14062dcc6: movzx ecx, word ptr [r12 + 0x120]
    rcx = t1;

    // 0x14062dccf: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14062dcf7: mov rax, rsi
    rax = v2798;

    // 0x14062dd0e: mov r8, rax
    r8 = v2831;

    // 0x14062dd44: mov rax, rcx
    rax = v2796;

    // 0x14062dd47: mov rdi, rcx
    rdi = v2796;

    // 0x14062dd4a: xor rax, r9
    rax = t2;

    // 0x14062dd4d: imul rax, r9
    rax = t3;

    // 0x14062dd51: mov rdx, rax
    rdx = v2931;

    // 0x14062dd54: shr rdx, 0x3c
    rdx = t4;

    // 0x14062dd63: mov r8, rax
    r8 = v2931;

    // 0x14062dd69: shr r8, cl
    r8 = t5;

    // 0x14062dd6c: mov ecx, edx
    rcx = t6;

    // 0x14062dd6e: shr r8, cl
    r8 = t7;

    // 0x14062dd71: xor r8, rax
    r8 = t8;

    // 0x14062dd7e: mov r11, rdi
    r11 = v2922;

    // 0x14062dd81: mov rbx, rdi
    rbx = v2922;

    // 0x14062dd84: xor r11, rax
    r11 = t9;

    // 0x14062dd87: imul r11, rax
    r11 = t10;

    // 0x14062dd8b: mov rdx, r11
    rdx = v3002;

    // 0x14062dd8e: shr rdx, 0x3c
    rdx = t11;

    // 0x14062dd92: mov rdi, r11
    rdi = v3002;

    // 0x14062dd98: shr rdi, cl
    rdi = t12;

    // 0x14062dd9b: mov ecx, edx
    rcx = t13;

    // 0x14062dd9d: shr rdi, cl
    rdi = t14;

    // 0x14062dda0: imul r8, r9
    r8 = t15;

    // 0x14062dda4: xor rdi, r11
    rdi = t16;

    // 0x14062dda7: imul rdi, rax
    rdi = t17;

    // 0x14062ddab: xor r8, rdi
    r8 = t18;

    // 0x14062ddbc: mov r9, rbx
    r9 = v2993;

    // 0x14062ddbf: xor r9, rax
    r9 = t19;

    // 0x14062ddc2: imul r9, rax
    r9 = t20;

    // 0x14062ddc6: mov rdx, r9
    rdx = v3080;

    // 0x14062ddc9: shr rdx, 0x3c
    rdx = t21;

    // 0x14062ddcd: mov r11, r9
    r11 = v3080;

    // 0x14062ddda: shr r11, cl
    r11 = t22;

    // 0x14062dddd: mov ecx, edx
    rcx = t23;

    // 0x14062dddf: shr r11, cl
    r11 = t24;

    // 0x14062ddec: xor rcx, r8
    rcx = t25;

    // 0x14062ddef: xor r11, r9
    r11 = t26;

    // 0x14062ddf2: imul r11, rax
    r11 = t27;

    // 0x14062ddfd: xor r11, rdi
    r11 = t28;

    // 0x14062de0a: xor rdx, r11
    rdx = t29;

    // 0x14062de1d: or rdx, rcx
    rdx = t30;

    // 0x14062de20: sete al
    rax = t31;

    // 0x14062de2d: xor rbx, r11
    rbx = t32;

    // 0x14062de30: imul rbx, r11
    rbx = t33;

    // 0x14062de34: mov rdx, rbx
    rdx = v3211;

    // 0x14062de37: shr rdx, 0x3c
    rdx = t34;

    // 0x14062de3b: mov r14, rbx
    r14 = v3211;

    // 0x14062de41: shr r14, cl
    r14 = t35;

    // 0x14062de44: mov ecx, edx
    rcx = t36;

    // 0x14062de46: shr r14, cl
    r14 = t37;

    // 0x14062de49: xor r14, rbx
    r14 = t38;

    // 0x14062de4c: imul r14, r11
    r14 = t39;

    // 0x14062de50: xor r14, rdi
    r14 = t40;

    // 0x14062de62: sete dl
    rdx = t41;

    // 0x14062de65: and edx, eax
    rdx = t42;

    // 0x14062de7b: imul r10, rdx
    r10 = t43;

    // 0x14062de7f: add r11, r10
    r11 = t44;

    // 0x14062de82: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x14062de94: mov r14, rdx
    r14 = v3331;

    // 0x14062de97: xor r14, rax
    r14 = t45;

    // 0x14062de9a: imul r14, rax
    r14 = t46;

    // 0x14062de9e: mov rsi, r14
    rsi = v3344;

    // 0x14062dea1: shr rsi, 0x3c
    rsi = t47;

    // 0x14062dea5: mov r9, qword ptr [rbp - 0x78]
    r9 = v2831;

    // 0x14062deb4: mov rbx, r14
    rbx = v3344;

    // 0x14062deba: shr rbx, cl
    rbx = t48;

    // 0x14062debd: mov ecx, esi
    rcx = t49;

    // 0x14062debf: shr rbx, cl
    rbx = t50;

    // 0x14062dec2: xor rbx, r14
    rbx = t51;

    // 0x14062dec5: imul rbx, rax
    rbx = t52;

    // 0x14062ded3: mov rax, rdx
    rax = v3331;

    // 0x14062ded6: xor rax, r13
    rax = t53;

    // 0x14062ded9: imul rax, r13
    rax = t54;

    // 0x14062dedd: mov rsi, rax
    rsi = v3419;

    // 0x14062dee0: shr rsi, 0x3c
    rsi = t55;

    // 0x14062dee4: mov r14, rax
    r14 = v3419;

    // 0x14062deea: shr r14, cl
    r14 = t56;

    // 0x14062deed: mov ecx, esi
    rcx = t57;

    // 0x14062deef: shr r14, cl
    r14 = t58;

    // 0x14062def2: xor r14, rax
    r14 = t59;

    // 0x14062df06: mov rsi, rdx
    rsi = v3331;

    // 0x14062df0d: xor rsi, r12
    rsi = t60;

    // 0x14062df10: imul rsi, r12
    rsi = t61;

    // 0x14062df14: mov rax, rsi
    rax = v3493;

    // 0x14062df17: shr rax, 0x3c
    rax = t62;

    // 0x14062df1b: mov r15, rsi
    r15 = v3493;

    // 0x14062df25: shr r15, cl
    r15 = t63;

    // 0x14062df28: mov ecx, eax
    rcx = t64;

    // 0x14062df2a: shr r15, cl
    r15 = t65;

    // 0x14062df2d: imul r14, r13
    r14 = t66;

    // 0x14062df3b: xor rdx, r13
    rdx = t67;

    // 0x14062df3e: imul rdx, r13
    rdx = t68;

    // 0x14062df42: mov rdi, rdx
    rdi = v3544;

    // 0x14062df45: shr rdi, 0x3c
    rdi = t69;

    // 0x14062df49: mov rax, rdx
    rax = v3544;

    // 0x14062df4f: shr rax, cl
    rax = t70;

    // 0x14062df52: mov ecx, edi
    rcx = t71;

    // 0x14062df54: shr rax, cl
    rax = t72;

    // 0x14062df57: xor r15, rsi
    r15 = t73;

    // 0x14062df5a: imul r15, r12
    r15 = t74;

    // 0x14062df5e: xor rax, rdx
    rax = t75;

    // 0x14062df61: imul rax, r13
    rax = t76;

    // 0x14062df65: mov r10, qword ptr [rbp - 0x30]
    r10 = v2833;

    // 0x14062df6d: xor r14, rbx
    r14 = t77;

    // 0x14062df70: xor r15, rbx
    r15 = t78;

    // 0x14062df73: xor rax, rbx
    rax = t79;

    // 0x14062df87: setne sil
    rsi = t80;

    // 0x14062df8f: sete dl
    rdx = t81;

    // 0x14062df92: mov rsi, rdx
    rsi = v3664;

    // 0x14062dfa1: xor rax, r15
    rax = t82;

    // 0x14062dfa4: setne cl
    rcx = t83;

    // 0x14062dfb7: xor rcx, r14
    rcx = t84;

    // 0x14062dfba: setne dl
    rdx = t85;

    // 0x14062dfc3: or rcx, rax
    rcx = t86;

    // 0x14062dfc6: sete dl
    rdx = t87;

    // 0x14062dfc9: and esi, edx
    rsi = t88;

    // 0x14062dfcf: mov rax, qword ptr [rbp - 0xd0]
    rax = v2673;

    // 0x14062dfd6: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x14062dfe0: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x14062dfeb: mov rdx, qword ptr [rax + 0x50]
    rdx = v2054;

    // 0x14062dff6: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x14062e001: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x14062e00f: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x14062e01d: mov rcx, qword ptr [rax + 0xf0]
    rcx = v2406;

    // 0x14062e047: mov r8, qword ptr [rax + 0x150]
    r8 = v2403;

    // 0x14062e04e: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x14062e05c: mov r15, qword ptr [rax + 8]
    r15 = v2048;

    // 0x14062e060: mov rdi, qword ptr [rax + 0xf8]
    rdi = v2053;

    // 0x14062e07c: mov r12, r9
    r12 = v3357;

    // 0x14062e082: mov r13, qword ptr [rbp - 0x28]
    r13 = v2870;

    // 0x14062e086: mov rcx, r13
    rcx = v3923;

    // 0x14062e099: mov r9, qword ptr [rbp - 0x10]
    r9 = v3167;

    // 0x14062e0ad: mov r11, qword ptr [rbp - 0x20]
    r11 = v3283;

    // 0x14062e0b1: imul rdx, r11
    rdx = t89;

    // 0x14062e0b5: add rcx, rdx
    rcx = t90;

    // 0x14062e0bf: imul rsi, r8
    rsi = t91;

    // 0x14062e0d4: imul rax, rsi
    rax = t92;

    // 0x14062e0d8: sub rax, r8
    rax = t93;

    // 0x14062e0e2: add r15, rax
    r15 = t94;

    // 0x14062e0ec: add rdi, rax
    rdi = t95;

    // 0x14062e0f6: mov r8, r10
    r8 = v3600;

    // 0x14062e10f: mov r14, rdx
    r14 = v4091;

    // 0x14062e13c: mov rsi, r13
    rsi = v3923;

    // 0x14062e152: imul rax, r14
    rax = v4114;

    // 0x14062e156: mov r15, r14
    r15 = v4093;

    // 0x14062e169: imul rdi, r11
    rdi = t96;

    // 0x14062e16d: mov r10, r11
    r10 = v3965;

    // 0x14062e170: add rsi, rdi
    rsi = t97;

    // 0x14062e17a: mov ecx, dword ptr [rcx + r9]
    rcx = t98;

    // 0x14062e18c: mov r14, r8
    r14 = v4068;

    // 0x14062e1a1: mov rsi, r12
    rsi = v3914;

    // 0x14062e1c7: mov r8, rsi
    r8 = v4242;

    // 0x14062e1d4: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2792;

    // 0x14062e1de: mov rdx, r9
    rdx = v4297;

    // 0x14062e1f1: imul rsi, rcx
    rsi = v4317;

    // 0x14062e232: imul rax, r15
    rax = v4356;

    // 0x14062e236: mov rcx, r15
    rcx = v4163;

    // 0x14062e24c: imul rdi, r10
    rdi = t99;

    // 0x14062e250: add r15, rdi
    r15 = t100;

    // 0x14062e25d: add rsi, r15
    rsi = v4443;

    // 0x14062e28e: imul rdi, rcx
    rdi = v4491;

    // 0x14062e2cd: add rdx, r15
    rdx = v4567;

    // 0x14062e2eb: mov rdx, r9
    rdx = v4297;

    // 0x14062e305: imul rsi, rcx
    rsi = v4621;

    // 0x14062e319: imul rsi, qword ptr [rbp - 0xc8]
    rsi = t101;

    // 0x14062e32e: mov r12, rsi
    r12 = v4660;

    // 0x14062e33e: mov rdx, r9
    rdx = v4297;

    // 0x14062e351: imul rsi, rcx
    rsi = v4696;

    // 0x14062e381: mov r14, r8
    r14 = v4280;

    // 0x14062e387: mov rdx, r9
    rdx = v4297;

    // 0x14062e3cb: imul r15, rcx
    r15 = v4773;

    // 0x14062e3cf: imul rax, rcx
    rax = v4829;

    // 0x14062e3e3: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3331;

    // 0x14062e3e7: xor rcx, rax
    rcx = t102;

    // 0x14062e3ea: imul rcx, rax
    rcx = t103;

    // 0x14062e3ee: mov rsi, rcx
    rsi = v4872;

    // 0x14062e3f1: shr rsi, 0x3c
    rsi = t104;

    // 0x14062e3f5: mov r13, rcx
    r13 = v4872;

    // 0x14062e3f8: mov r8, rcx
    r8 = v4872;

    // 0x14062e3fb: mov cl, byte ptr [rbp - 0x70]
    rcx = t105;

    // 0x14062e3fe: shr r13, cl
    r13 = t106;

    // 0x14062e401: mov ecx, esi
    rcx = t107;

    // 0x14062e403: shr r13, cl
    r13 = t108;

    // 0x14062e406: xor r13, r8
    r13 = t109;

    // 0x14062e409: imul r13, rax
    r13 = t110;

    // 0x14062e40d: xor r13, rbx
    r13 = t111;

    // 0x14062e421: mov rax, r12
    rax = v4673;

    // 0x14062e424: xor rax, rbx
    rax = t112;

    // 0x14062e427: imul rax, rbx
    rax = t113;

    // 0x14062e42b: mov rsi, rax
    rsi = v4948;

    // 0x14062e42e: shr rsi, 0x3c
    rsi = t114;

    // 0x14062e43b: mov r10, rax
    r10 = v4948;

    // 0x14062e440: shr r10, cl
    r10 = t115;

    // 0x14062e443: mov ecx, esi
    rcx = t116;

    // 0x14062e445: shr r10, cl
    r10 = t117;

    // 0x14062e448: xor r10, rax
    r10 = t118;

    // 0x14062e455: mov rax, r12
    rax = v4673;

    // 0x14062e458: xor r12, r8
    r12 = t119;

    // 0x14062e45b: imul r12, r8
    r12 = t120;

    // 0x14062e45f: mov rsi, r12
    rsi = v5017;

    // 0x14062e462: shr rsi, 0x3c
    rsi = t121;

    // 0x14062e466: mov r9, r12
    r9 = v5017;

    // 0x14062e46b: shr r9, cl
    r9 = t122;

    // 0x14062e46e: mov ecx, esi
    rcx = t123;

    // 0x14062e470: shr r9, cl
    r9 = t124;

    // 0x14062e473: imul r10, rbx
    r10 = t125;

    // 0x14062e477: xor r9, r12
    r9 = t126;

    // 0x14062e47a: imul r9, r8
    r9 = t127;

    // 0x14062e47e: xor r10, r9
    r10 = t128;

    // 0x14062e48b: mov rbx, rax
    rbx = v5008;

    // 0x14062e48e: mov r8, rax
    r8 = v5008;

    // 0x14062e491: xor rbx, r11
    rbx = t129;

    // 0x14062e494: imul rbx, r11
    rbx = t130;

    // 0x14062e498: mov rsi, rbx
    rsi = v5086;

    // 0x14062e49b: shr rsi, 0x3c
    rsi = t131;

    // 0x14062e49f: mov r12, rbx
    r12 = v5086;

    // 0x14062e4a4: shr r12, cl
    r12 = t132;

    // 0x14062e4a7: mov ecx, esi
    rcx = t133;

    // 0x14062e4a9: shr r12, cl
    r12 = t134;

    // 0x14062e4b6: xor rcx, r10
    rcx = t135;

    // 0x14062e4b9: xor r12, rbx
    r12 = t136;

    // 0x14062e4bc: imul r12, r11
    r12 = t137;

    // 0x14062e4c0: xor r12, r9
    r12 = t138;

    // 0x14062e4cd: xor rax, r12
    rax = t139;

    // 0x14062e4da: add rbx, r13
    rbx = t140;

    // 0x14062e4dd: imul rbx, qword ptr [rbp - 0x38]
    rbx = t141;

    // 0x14062e4e5: mov r14, qword ptr [rbp - 0x88]
    r14 = v4282;

    // 0x14062e4fd: sub r10, rbx
    r10 = t142;

    // 0x14062e500: imul r10, rsi
    r10 = v5194;

    // 0x14062e504: or rax, rcx
    rax = t143;

    // 0x14062e507: mov rax, qword ptr [rbp - 0xb8]
    rax = v3880;

    // 0x14062e50e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4791;

    // 0x14062e516: sete r11b
    r11 = t144;

    // 0x14062e524: mov r12, r8
    r12 = v5077;

    // 0x14062e52b: xor r12, r15
    r12 = t145;

    // 0x14062e52e: imul r12, r15
    r12 = t146;

    // 0x14062e532: mov rsi, r12
    rsi = v5245;

    // 0x14062e535: shr rsi, 0x3c
    rsi = t147;

    // 0x14062e539: mov r13, r12
    r13 = v5245;

    // 0x14062e53e: shr r13, cl
    r13 = t148;

    // 0x14062e541: mov ecx, esi
    rcx = t149;

    // 0x14062e543: shr r13, cl
    r13 = t150;

    // 0x14062e553: xor r13, r12
    r13 = t151;

    // 0x14062e556: imul r13, r15
    r13 = t152;

    // 0x14062e55a: mov rcx, r14
    rcx = v5172;

    // 0x14062e55d: and cl, r11b
    rcx = t153;

    // 0x14062e560: xor r13, r9
    r13 = t154;

    // 0x14062e576: sete r13b
    r13 = t155;

    // 0x14062e57a: movzx eax, cl
    rax = t156;

    // 0x14062e57d: and r13d, eax
    r13 = t157;

    // 0x14062e591: mov rdi, r8
    rdi = v5077;

    // 0x14062e594: xor rdi, rax
    rdi = t158;

    // 0x14062e597: imul rdi, rax
    rdi = t159;

    // 0x14062e59b: mov rsi, rdi
    rsi = v5360;

    // 0x14062e59e: shr rsi, 0x3c
    rsi = t160;

    // 0x14062e5a2: mov r8, rdi
    r8 = v5360;

    // 0x14062e5a7: shr r8, cl
    r8 = t161;

    // 0x14062e5aa: mov ecx, esi
    rcx = t162;

    // 0x14062e5ac: shr r8, cl
    r8 = t163;

    // 0x14062e5af: xor r8, rdi
    r8 = t164;

    // 0x14062e5b2: imul r8, rax
    r8 = t165;

    // 0x14062e5b6: xor r8, r9
    r8 = t166;

    // 0x14062e5b9: add r10, rbx
    r10 = t167;

    // 0x14062e5bc: sub r8, r10
    r8 = t168;

    // 0x14062e5c9: add rdi, r8
    rdi = t169;

    // 0x14062e5d6: mov r14, qword ptr [rbp - 0x58]
    r14 = v3802;

    // 0x14062e5da: mov r9, r14
    r9 = v5440;

    // 0x14062e5dd: xor r9, r8
    r9 = t170;

    // 0x14062e5e0: imul r9, r8
    r9 = t171;

    // 0x14062e5e4: mov rsi, r9
    rsi = v5451;

    // 0x14062e5e7: shr rsi, 0x3c
    rsi = t172;

    // 0x14062e5eb: mov r11, qword ptr [rbp - 0x78]
    r11 = v2831;

    // 0x14062e5f8: mov rax, r9
    rax = v5451;

    // 0x14062e5fd: shr rax, cl
    rax = t173;

    // 0x14062e600: mov ecx, esi
    rcx = t174;

    // 0x14062e602: shr rax, cl
    rax = t175;

    // 0x14062e605: imul rdi, r13
    rdi = t176;

    // 0x14062e609: add rdi, r10
    rdi = t177;

    // 0x14062e60c: xor rax, r9
    rax = t178;

    // 0x14062e60f: imul rax, r8
    rax = t179;

    // 0x14062e61d: mov r10, r14
    r10 = v5440;

    // 0x14062e620: xor r10, r8
    r10 = t180;

    // 0x14062e623: imul r10, r8
    r10 = t181;

    // 0x14062e627: mov rsi, r10
    rsi = v5538;

    // 0x14062e62a: shr rsi, 0x3c
    rsi = t182;

    // 0x14062e62e: mov r9, r10
    r9 = v5538;

    // 0x14062e633: shr r9, cl
    r9 = t183;

    // 0x14062e636: mov ecx, esi
    rcx = t184;

    // 0x14062e638: shr r9, cl
    r9 = t185;

    // 0x14062e63b: xor r9, r10
    r9 = t186;

    // 0x14062e63e: imul r9, r8
    r9 = t187;

    // 0x14062e642: xor rax, r9
    rax = t188;

    // 0x14062e64f: xor r10, rax
    r10 = t189;

    // 0x14062e65c: mov r8, r14
    r8 = v5440;

    // 0x14062e65f: xor r8, rax
    r8 = t190;

    // 0x14062e662: imul r8, rax
    r8 = t191;

    // 0x14062e666: mov rsi, r8
    rsi = v5610;

    // 0x14062e669: shr rsi, 0x3c
    rsi = t192;

    // 0x14062e66d: mov rbx, r8
    rbx = v5610;

    // 0x14062e672: shr rbx, cl
    rbx = t193;

    // 0x14062e675: mov ecx, esi
    rcx = t194;

    // 0x14062e677: shr rbx, cl
    rbx = t195;

    // 0x14062e67a: xor rbx, r8
    rbx = t196;

    // 0x14062e67d: imul rbx, rax
    rbx = t197;

    // 0x14062e681: xor rbx, r9
    rbx = t198;

    // 0x14062e68e: xor rax, rbx
    rax = t199;

    // 0x14062e694: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4395;

    // 0x14062e6a5: sub r8, rdi
    r8 = t200;

    // 0x14062e6af: imul r8, rcx
    r8 = v5684;

    // 0x14062e6b3: or rax, r10
    rax = t201;

    // 0x14062e6b6: sete al
    rax = t202;

    // 0x14062e6b9: and al, sil
    rax = t203;

    // 0x14062e6c6: mov r11, r14
    r11 = v5440;

    // 0x14062e6c9: xor r11, r10
    r11 = t204;

    // 0x14062e6cc: imul r11, r10
    r11 = t205;

    // 0x14062e6d0: mov rsi, r11
    rsi = v5736;

    // 0x14062e6d3: shr rsi, 0x3c
    rsi = t206;

    // 0x14062e6d7: mov rbx, r11
    rbx = v5736;

    // 0x14062e6dc: shr rbx, cl
    rbx = t207;

    // 0x14062e6df: mov ecx, esi
    rcx = t208;

    // 0x14062e6e1: shr rbx, cl
    rbx = t209;

    // 0x14062e6e4: xor rbx, r11
    rbx = t210;

    // 0x14062e6e7: imul rbx, r10
    rbx = t211;

    // 0x14062e6eb: xor rbx, r9
    rbx = t212;

    // 0x14062e701: sete r13b
    r13 = t213;

    // 0x14062e705: movzx eax, al
    rax = t214;

    // 0x14062e708: and r13d, eax
    r13 = t215;

    // 0x14062e719: mov rcx, r14
    rcx = v5440;

    // 0x14062e71c: xor rcx, rax
    rcx = t216;

    // 0x14062e71f: imul rcx, rax
    rcx = t217;

    // 0x14062e723: mov rsi, rcx
    rsi = v5836;

    // 0x14062e726: shr rsi, 0x3c
    rsi = t218;

    // 0x14062e72a: mov r11, rcx
    r11 = v5836;

    // 0x14062e72d: mov r10, rcx
    r10 = v5836;

    // 0x14062e732: shr r11, cl
    r11 = t219;

    // 0x14062e735: mov ecx, esi
    rcx = t220;

    // 0x14062e737: shr r11, cl
    r11 = t221;

    // 0x14062e73a: xor r11, r10
    r11 = t222;

    // 0x14062e73d: imul r11, rax
    r11 = t223;

    // 0x14062e741: xor r11, r9
    r11 = t224;

    // 0x14062e744: sub r11, rdi
    r11 = t225;

    // 0x14062e747: sub r11, r8
    r11 = t226;

    // 0x14062e754: mov r9, qword ptr [rbp - 0x10]
    r9 = v4227;

    // 0x14062e758: mov rax, r9
    rax = v5908;

    // 0x14062e75b: xor rax, rbx
    rax = v5906;

    // 0x14062e762: mov rdx, rax
    rdx = v5919;

    // 0x14062e769: mov r10, rax
    r10 = v5919;

    // 0x14062e788: add rsi, r11
    rsi = t227;

    // 0x14062e795: mov r14, r9
    r14 = v5908;

    // 0x14062e798: mov r12, r9
    r12 = v5908;

    // 0x14062e79b: xor r14, r11
    r14 = v5964;

    // 0x14062e7a2: mov rdx, r14
    rdx = v5977;

    // 0x14062e7a9: mov r9, r14
    r9 = v5977;

    // 0x14062e7d2: mov r11, r12
    r11 = v5968;

    // 0x14062e7d5: xor r11, rax
    r11 = v6039;

    // 0x14062e7dc: mov rdx, r11
    rdx = v6050;

    // 0x14062e7e3: mov rbx, r11
    rbx = v6050;

    // 0x14062e822: mov r10, r12
    r10 = v5968;

    // 0x14062e825: xor r10, rax
    r10 = v6126;

    // 0x14062e82c: mov rdx, r10
    rdx = v6137;

    // 0x14062e833: mov rbx, r10
    rbx = v6137;

    // 0x14062e858: imul rsi, r13
    rsi = t228;

    // 0x14062e85c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2833;

    // 0x14062e862: mov r12, qword ptr [rbp - 0x78]
    r12 = v2831;

    // 0x14062e869: lea r9, [r8 + rsi]
    r9 = t229;

    // 0x14062e86d: add r9, rdi
    r9 = t230;

    // 0x14062e87a: sub r10, r9
    r10 = t231;

    // 0x14062e884: mov r13, rcx
    r13 = v6234;

    // 0x14062e896: or eax, dword ptr [rbp - 0x20]
    rax = t42;

    // 0x14062e89b: mov r14, rax
    r14 = v6271;

    // 0x14062e8ac: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2993;

    // 0x14062e8b0: xor rcx, rax
    rcx = t232;

    // 0x14062e8b3: imul rcx, rax
    rcx = t233;

    // 0x14062e8b7: mov rdx, rcx
    rdx = v6302;

    // 0x14062e8ba: shr rdx, 0x3c
    rdx = t234;

    // 0x14062e8be: mov rbx, rcx
    rbx = v6302;

    // 0x14062e8c1: mov r11, rcx
    r11 = v6302;

    // 0x14062e8c7: shr rbx, cl
    rbx = t235;

    // 0x14062e8ca: mov ecx, edx
    rcx = t236;

    // 0x14062e8cc: shr rbx, cl
    rbx = t237;

    // 0x14062e8cf: xor rbx, r11
    rbx = t238;

    // 0x14062e8d2: imul rbx, rax
    rbx = t239;

    // 0x14062e8d6: xor rbx, qword ptr [rbp - 0xa8]
    rbx = t240;

    // 0x14062e8e4: mov rax, rbx
    rax = v6349;

    // 0x14062e8e7: sub rax, rdi
    rax = t241;

    // 0x14062e8ea: sub rax, r8
    rax = t242;

    // 0x14062e8ed: sub rax, rsi
    rax = t243;

    // 0x14062e8f0: sub rax, r10
    rax = v6385;

    // 0x14062e8fd: add rcx, rax
    rcx = t244;

    // 0x14062e900: add r9, qword ptr [rbp - 0x100]
    r9 = t245;

    // 0x14062e907: add r9, r10
    r9 = v6411;

    // 0x14062e914: add rax, r9
    rax = t246;

    // 0x14062e91b: add rax, rcx
    rax = v6429;

    // 0x14062e92c: imul r14, qword ptr [rbp - 0x90]
    r14 = t247;

    // 0x14062e93e: mov rcx, r12
    rcx = v6205;

    // 0x14062e944: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2792;

    // 0x14062e94e: add rbx, qword ptr [rbp - 0x98]
    rbx = t248;

    // 0x14062e957: mov rdx, r12
    rdx = v6205;

    // 0x14062e95e: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3776;

    // 0x14062e965: mov rcx, r12
    rcx = v6514;

    // 0x14062e968: and rcx, 0xffffffffffffff00
    rcx = t249;

    // 0x14062e973: or r15, rcx
    r15 = t250;

    // 0x14062e976: mov rax, r13
    rax = v6240;

    // 0x14062e979: or rax, qword ptr [rbp - 0x50]
    rax = v5692;

    // 0x14062e97d: mov rcx, rax
    rcx = v6536;

    // 0x14062e984: mov rax, qword ptr [rbp - 0x18]
    rax = v3713;

    // 0x14062e988: or rax, rcx
    rax = t251;

    // 0x14062e98b: or rax, qword ptr [rbp - 0x48]
    rax = t252;

    // 0x14062e98f: or rax, qword ptr [rbp - 0x40]
    rax = t253;

    // 0x14062e9a4: mov r8, qword ptr [rbp - 0x38]
    r8 = v3743;

    // 0x14062e9a8: mov rdi, r8
    rdi = v6599;

    // 0x14062e9ab: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3841;

    // 0x14062e9d2: sub r10, rcx
    r10 = v6622;

    // 0x14062e9e3: add rcx, r10
    rcx = v6656;

    // 0x14062e9e6: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5174;

    // 0x14062e9ea: imul rcx, rdi
    rcx = v6658;

    // 0x14062e9f5: add rax, r10
    rax = v6592;

    // 0x14062ea08: mov r13, rcx
    r13 = v6701;

    // 0x14062ea22: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3854;

    // 0x14062ea29: sub r9, rcx
    r9 = v6720;

    // 0x14062ea2c: imul r9, rdi
    r9 = v6724;

    // 0x14062ea37: sub rax, rcx
    rax = v6713;

    // 0x14062ea58: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3867;

    // 0x14062ea5f: sub rax, rcx
    rax = v6775;

    // 0x14062ea79: imul r9, r8
    r9 = t254;

    // 0x14062ea8e: imul r11, r8
    r11 = t255;

    // 0x14062ea9c: imul rax, r15
    rax = t256;

    // 0x14062eaa0: mov r9, r12
    r9 = v6514;

    // 0x14062eaa3: sub rax, r12
    rax = t257;

    // 0x14062eaa6: imul rax, rdi
    rax = v6830;

    // 0x14062eaaa: add r9, rax
    r9 = t258;

    // 0x14062eab4: sub r15, r9
    r15 = t259;

    // 0x14062eab7: mov r9, qword ptr [rbp - 0x88]
    r9 = v5331;

    // 0x14062eabe: imul r15, r9
    r15 = t260;

    // 0x14062eac9: imul r13, r9
    r13 = t261;

    // 0x14062ead4: imul rdx, r9
    rdx = t262;

    // 0x14062eadf: imul rsi, rdi
    rsi = v6791;

    // 0x14062eaea: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4791;

    // 0x14062eaee: sub rdx, rcx
    rdx = v6931;

    // 0x14062eaf4: imul rdx, r9
    rdx = t263;

    // 0x14062eafc: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3789;

    // 0x14062eb03: imul r8, rcx
    r8 = t264;

    // 0x14062eb18: imul r10, qword ptr [rbp - 0xc8]
    r10 = t265;

    // 0x14062eb2a: imul rsi, r8
    rsi = t266;

    // 0x14062eb2e: sub rsi, rcx
    rsi = t267;

    // 0x14062eb31: add r10, rsi
    r10 = t268;

    // 0x14062eb34: imul r10, rdi
    r10 = v7001;

    // 0x14062eb3c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5077;

    // 0x14062eb40: add rcx, rsi
    rcx = t269;

    // 0x14062eb43: sub rcx, r10
    rcx = t270;

    // 0x14062eb46: imul rcx, r9
    rcx = t271;

    // 0x14062eb58: add rcx, r11
    rcx = t272;

    // 0x14062eb5b: imul rcx, rdi
    rcx = v7059;

    // 0x14062eb66: sub r11, rcx
    r11 = t273;

    // 0x14062eb73: add rcx, r11
    rcx = t274;

    // 0x14062eb76: imul rcx, r9
    rcx = t275;

    // 0x14062eb7e: mov rdx, r9
    rdx = v6869;

    // 0x14062eb81: or rdx, rdi
    rdx = t276;

    // 0x14062eb84: mov r10, qword ptr [rbp - 0x68]
    r10 = v5807;

    // 0x14062eb88: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6572;

    // 0x14062eb8c: or rcx, r10
    rcx = t277;

    // 0x14062eb8f: or rcx, rdx
    rcx = t278;

    // 0x14062eb96: mov r15, qword ptr [rbp - 0x158]
    r15 = v4030;

    // 0x14062eb9d: imul rdx, r15
    rdx = t279;

    // 0x14062eba1: sub rbx, rdx
    rbx = t280;

    // 0x14062ebae: add rdi, rbx
    rdi = t281;

    // 0x14062ebb1: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3880;

    // 0x14062ebb8: add r14, rcx
    r14 = t282;

    // 0x14062ebbb: mov r12, qword ptr [rbp - 0x50]
    r12 = v5692;

    // 0x14062ebbf: imul rdi, r12
    rdi = v7169;

    // 0x14062ebc3: lea r9, [rdx + rdi]
    r9 = t283;

    // 0x14062ebc7: add r14, r9
    r14 = t284;

    // 0x14062ebca: sub r15, r9
    r15 = t285;

    // 0x14062ebcd: mov r9, qword ptr [rbp - 0x160]
    r9 = v4049;

    // 0x14062ebd4: sub r9, rdx
    r9 = t286;

    // 0x14062ebd7: sub r9, rdi
    r9 = t287;

    // 0x14062ebda: mov rdx, r15
    rdx = v7203;

    // 0x14062ebdd: imul rdx, r10
    rdx = t288;

    // 0x14062ebe1: add r14, rdx
    r14 = t289;

    // 0x14062ebe4: sub r9, rdx
    r9 = t290;

    // 0x14062ebe7: sub r15, rdx
    r15 = t291;

    // 0x14062ebea: mov r8, qword ptr [rbp - 0x58]
    r8 = v6234;

    // 0x14062ebf2: add r14, r9
    r14 = v7235;

    // 0x14062ebf5: sub r15, r9
    r15 = v7251;

    // 0x14062ebf8: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6271;

    // 0x14062ec00: add r15, r14
    r15 = v7265;

    // 0x14062ec03: mov r14, qword ptr [rbp - 0xd0]
    r14 = v2673;

    // 0x14062ec0a: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6441;

    // 0x14062ec15: mov rdx, rcx
    rdx = v7177;

    // 0x14062ec18: mov r13, rcx
    r13 = v7177;

    // 0x14062ec1b: mov r9, qword ptr [rbp - 0xc0]
    r9 = v6842;

    // 0x14062ec22: sub rdx, r9
    rdx = t292;

    // 0x14062ec25: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4227;

    // 0x14062ec29: sub rdi, r9
    rdi = t293;

    // 0x14062ec2c: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6871;

    // 0x14062ec33: add r9, rcx
    r9 = t294;

    // 0x14062ec36: sub rdx, rcx
    rdx = t295;

    // 0x14062ec39: add rax, rcx
    rax = t296;

    // 0x14062ec3c: sub rdi, rcx
    rdi = t297;

    // 0x14062ec3f: mov r15, r12
    r15 = v7187;

    // 0x14062ec42: imul rdx, r12
    rdx = v7355;

    // 0x14062ec46: add r9, rdx
    r9 = t298;

    // 0x14062ec49: add rax, rdx
    rax = t299;

    // 0x14062ec4c: sub rdi, rdx
    rdi = t300;

    // 0x14062ec4f: neg rax
    rax = t301;

    // 0x14062ec52: mov rdx, rax
    rdx = v7409;

    // 0x14062ec55: imul rdx, r10
    rdx = t302;

    // 0x14062ec59: add r9, rdx
    r9 = t303;

    // 0x14062ec5c: sub rdi, rdx
    rdi = t304;

    // 0x14062ec5f: sub rax, rdx
    rax = t305;

    // 0x14062ec66: add r9, rdi
    r9 = v7423;

    // 0x14062ec69: sub rax, rdi
    rax = v7439;

    // 0x14062ec70: add rax, r9
    rax = v7451;

    // 0x14062ec77: mov r12, qword ptr [rbp - 0x18]
    r12 = v7135;

    // 0x14062ec7b: or r12, rbx
    r12 = v7490;

    // 0x14062ec88: imul rax, r12
    rax = t306;

    // 0x14062ec96: add rdx, rax
    rdx = t307;

    // 0x14062ec99: imul rdx, qword ptr [rbp - 0xb0]
    rdx = t308;

    // 0x14062eca8: mov rdx, r14
    rdx = v7295;

    // 0x14062ecb5: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2831;

    // 0x14062ecd4: xor r14, r13
    r14 = t309;

    // 0x14062ecd7: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3828;

    // 0x14062ecde: sub rcx, r14
    rcx = t310;

    // 0x14062ece9: or r10, rbx
    r10 = v7600;

    // 0x14062ecec: imul rcx, r10
    rcx = v7590;

    // 0x14062ecf0: add rcx, r14
    rcx = t311;

    // 0x14062ed0c: add rcx, qword ptr [rbp - 0xd8]
    rcx = v3841;

    // 0x14062ed13: mov rax, qword ptr [rbp - 0x68]
    rax = v5807;

    // 0x14062ed1b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4227;

    // 0x14062ed1f: add rdx, rsi
    rdx = v6993;

    // 0x14062ed22: mov r12, qword ptr [rbp - 0x40]
    r12 = v7009;

    // 0x14062ed26: sub rdx, r12
    rdx = t312;

    // 0x14062ed29: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7042;

    // 0x14062ed2d: sub rdx, rdi
    rdx = t313;

    // 0x14062ed30: imul rdx, r15
    rdx = v7691;

    // 0x14062ed38: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3882;

    // 0x14062ed3f: add r9, rsi
    r9 = t314;

    // 0x14062ed42: sub r9, r12
    r9 = t315;

    // 0x14062ed45: sub r9, rdi
    r9 = t316;

    // 0x14062ed48: sub r9, rdx
    r9 = t317;

    // 0x14062ed4b: mov r12, r9
    r12 = v7740;

    // 0x14062ed4e: imul r12, rax
    r12 = t318;

    // 0x14062ed52: sub r11, qword ptr [rbp - 0x38]
    r11 = t319;

    // 0x14062ed60: add rdi, r11
    rdi = t320;

    // 0x14062ed63: imul rdi, r15
    rdi = v7764;

    // 0x14062ed6b: sub r11, rdi
    r11 = t321;

    // 0x14062ed78: add r13, r11
    r13 = t322;

    // 0x14062ed7b: imul r13, rax
    r13 = t323;

    // 0x14062ed7f: or rax, r15
    rax = t324;

    // 0x14062ed82: mov r15, qword ptr [rbp - 0x98]
    r15 = v6668;

    // 0x14062ed89: add rcx, r15
    rcx = v7816;

    // 0x14062ed8c: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v6622;

    // 0x14062ed96: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7545;

    // 0x14062ed9d: mov r15, qword ptr [rbp - 0x120]
    r15 = v6886;

    // 0x14062eda4: add rcx, r15
    rcx = t325;

    // 0x14062eda7: sub rbx, r15
    rbx = t326;

    // 0x14062edaa: sub rdi, r15
    rdi = t327;

    // 0x14062edad: imul rax, rbx
    rax = t328;

    // 0x14062edb1: add rcx, rax
    rcx = t329;

    // 0x14062edb4: sub rdi, rax
    rdi = t330;

    // 0x14062edb7: sub rbx, rax
    rbx = t331;

    // 0x14062edba: mov r15, qword ptr [rbp - 0x58]
    r15 = v6234;

    // 0x14062edc2: add rcx, rdi
    rcx = v7876;

    // 0x14062edc5: sub rbx, rdi
    rbx = v7892;

    // 0x14062edc8: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6271;

    // 0x14062edd0: add rbx, rcx
    rbx = v7906;

    // 0x14062edd3: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2673;

    // 0x14062ede1: mov rdi, qword ptr [rbp - 0x128]
    rdi = v6901;

    // 0x14062ede8: add rdi, qword ptr [rbp - 0x148]
    rdi = t332;

    // 0x14062edef: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3854;

    // 0x14062edf6: add rcx, rdi
    rcx = v7951;

    // 0x14062edf9: neg rdi
    rdi = t333;

    // 0x14062edfc: mov rbx, qword ptr [rbp - 0x60]
    rbx = t334;

    // 0x14062ee00: or rbx, rdx
    rbx = v7977;

    // 0x14062ee03: imul rdi, rbx
    rdi = t335;

    // 0x14062ee07: add rdi, rcx
    rdi = t336;

    // 0x14062ee11: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6949;

    // 0x14062ee15: add rcx, qword ptr [rbp - 0x130]
    rcx = t337;

    // 0x14062ee1c: mov rax, qword ptr [rbp - 0xe8]
    rax = v3867;

    // 0x14062ee23: add rax, rcx
    rax = v8011;

    // 0x14062ee26: neg rcx
    rcx = t338;

    // 0x14062ee29: imul rcx, rbx
    rcx = t339;

    // 0x14062ee2d: add rcx, rax
    rcx = t340;

    // 0x14062ee37: mov rax, qword ptr [rbp - 0xb8]
    rax = v3880;

    // 0x14062ee3e: sub rax, r14
    rax = t341;

    // 0x14062ee41: imul rax, r10
    rax = v8062;

    // 0x14062ee45: add rax, r14
    rax = t342;

    // 0x14062ee4f: mov rdi, r8
    rdi = v7936;

    // 0x14062ee5c: imul rax, qword ptr [rbp - 0x138]
    rax = t343;

    // 0x14062ee64: add rsi, qword ptr [rbp - 0x168]
    rsi = t344;

    // 0x14062ee6b: add rax, qword ptr [rbp - 0xf0]
    rax = t345;

    // 0x14062ee72: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7009;

    // 0x14062ee76: sub rsi, rcx
    rsi = t346;

    // 0x14062ee79: add rax, rcx
    rax = t347;

    // 0x14062ee7c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7042;

    // 0x14062ee80: sub rsi, rcx
    rsi = t348;

    // 0x14062ee83: add rax, rcx
    rax = t349;

    // 0x14062ee86: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7699;

    // 0x14062ee8a: sub rsi, rcx
    rsi = t350;

    // 0x14062ee8d: add rax, rcx
    rax = t351;

    // 0x14062ee90: sub rsi, r12
    rsi = t352;

    // 0x14062ee93: sub r9, r12
    r9 = t353;

    // 0x14062ee96: add rax, r12
    rax = t354;

    // 0x14062ee9d: sub r9, rsi
    r9 = v8179;

    // 0x14062eea0: add rax, rsi
    rax = v8187;

    // 0x14062eea3: mov r8, qword ptr [rbp - 0x20]
    r8 = v6271;

    // 0x14062eeab: add rax, r9
    rax = v8207;

    // 0x14062eebf: mov rdx, qword ptr [rbp - 0x150]
    rdx = v4919;

    // 0x14062eec6: sub rax, rdx
    rax = t355;

    // 0x14062eec9: imul rax, qword ptr [rbp - 0x70]
    rax = v8244;

    // 0x14062eece: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6349;

    // 0x14062eed5: sub rcx, rdx
    rcx = t356;

    // 0x14062eed8: sub rcx, rax
    rcx = t357;

    // 0x14062eedb: mov rsi, rcx
    rsi = v8266;

    // 0x14062eee8: add rcx, rsi
    rcx = t358;

    // 0x14062eeeb: add rdx, qword ptr [rbp - 0x100]
    rdx = t359;

    // 0x14062eef2: add rdx, rax
    rdx = t360;

    // 0x14062eeff: add rax, rdx
    rax = t361;

    // 0x14062ef06: add rax, rcx
    rax = v8304;

    // 0x14062ef10: sub r11, r13
    r11 = t362;

    // 0x14062ef1d: add rax, r11
    rax = t363;

    // 0x14062ef24: sub r11, rax
    r11 = v8335;

    // 0x14062ef31: add rcx, r11
    rcx = t364;

    // 0x14062ef38: mov rdx, qword ptr [rbp - 0x118]
    rdx = v6801;

    // 0x14062ef3f: add rdx, qword ptr [rbp - 0xf8]
    rdx = t365;

    // 0x14062ef46: add rdx, qword ptr [rbp - 0x140]
    rdx = t366;

    // 0x14062ef4d: add rdx, qword ptr [rbp - 0x38]
    rdx = t367;

    // 0x14062ef51: add rdx, qword ptr [rbp - 0x18]
    rdx = t368;

    // 0x14062ef55: add rdx, r13
    rdx = t369;

    // 0x14062ef58: add rdx, rax
    rdx = v8413;

    // 0x14062ef5b: add rdx, rcx
    rdx = v8421;

    // 0x14062ef5e: add rdx, qword ptr [rbp - 0x30]
    rdx = t370;

    // 0x14062ef6c: add rax, rdx
    rax = t371;

    // 0x14062ef6f: mov r12, rdi
    r12 = v8093;

    // 0x14062ef79: pop rbp
    rbp = v2057;

    // 0x140432394: mov rsp, r12
    rsp = v8455;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7287;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7471;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    r9 = v7618;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7928;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7990;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8041;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8074;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8221;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v8489;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v8539;

    // 0x14001ac30: mov rdi, rcx
    rdi = v8483;

    // 0x14001ac3d: imul rdx, rax
    rdx = t372;

    // 0x14001ac41: mov r15, rdx
    r15 = v8756;

    // 0x14001ac44: shr r15, 0x20
    r15 = t373;

    // 0x14001ac48: mov rcx, rdx
    rcx = v8756;

    // 0x14001ac4b: shr rcx, 0x3c
    rcx = t374;

    // 0x14001ac4f: shr r15, cl
    r15 = t375;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = t376;

    // 0x14001ac5f: imul r15, rax
    r15 = t377;

    // 0x14001ac63: xor r15, rbx
    r15 = t378;

    // 0x14001ac70: imul rax, r15
    rax = t379;

    // 0x14001ac7e: xor r8, rax
    r8 = t380;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v8827;

    // 0x14027c200: mov rax, rcx
    rax = v8829;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t381;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t382;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t383;
    *(uint8_t*)0x7fff001fee4e = t384;
    *(uint8_t*)0x7fff001fee4d = t385;
    *(uint8_t*)0x7fff001fee4c = t386;
    *(uint8_t*)0x7fff001fee4b = t387;
    *(uint8_t*)0x7fff001fee4a = t388;
    *(uint8_t*)0x7fff001fee49 = t389;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t390;
    *(uint8_t*)0x7fff001fee76 = t391;
    *(uint8_t*)0x7fff001fee75 = t392;
    *(uint8_t*)0x7fff001fee74 = t393;
    *(uint8_t*)0x7fff001fee73 = t394;
    *(uint8_t*)0x7fff001fee72 = t395;
    *(uint8_t*)0x7fff001fee71 = t396;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t397;
    *(uint8_t*)0x7fff001fee96 = t398;
    *(uint8_t*)0x7fff001fee95 = t399;
    *(uint8_t*)0x7fff001fee94 = t400;
    *(uint8_t*)0x7fff001fee93 = t401;
    *(uint8_t*)0x7fff001fee92 = t402;
    *(uint8_t*)0x7fff001fee91 = t403;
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
    *(uint8_t*)0x7fff001feecf = t404;
    *(uint8_t*)0x7fff001feece = t405;
    *(uint8_t*)0x7fff001feecd = t406;
    *(uint8_t*)0x7fff001feecc = t407;
    *(uint8_t*)0x7fff001feecb = t408;
    *(uint8_t*)0x7fff001feeca = t409;
    *(uint8_t*)0x7fff001feec9 = t410;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t411;
    *(uint8_t*)0x7fff001fee26 = t412;
    *(uint8_t*)0x7fff001fee25 = t413;
    *(uint8_t*)0x7fff001fee24 = t414;
    *(uint8_t*)0x7fff001fee23 = t415;
    *(uint8_t*)0x7fff001fee22 = t416;
    *(uint8_t*)0x7fff001fee21 = t417;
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
    *(uint8_t*)0x7fff001fef2f = t418;
    *(uint8_t*)0x7fff001fef2e = t419;
    *(uint8_t*)0x7fff001fef2d = t420;
    *(uint8_t*)0x7fff001fef2c = t421;
    *(uint8_t*)0x7fff001fef2b = t422;
    *(uint8_t*)0x7fff001fef2a = t423;
    *(uint8_t*)0x7fff001fef29 = t424;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t425;
    *(uint8_t*)0x7fff001fef3e = t426;
    *(uint8_t*)0x7fff001fef3d = t427;
    *(uint8_t*)0x7fff001fef3c = t428;
    *(uint8_t*)0x7fff001fef3b = t429;
    *(uint8_t*)0x7fff001fef3a = t430;
    *(uint8_t*)0x7fff001fef39 = t431;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t432;
    *(uint8_t*)0x7fff001fef46 = t433;
    *(uint8_t*)0x7fff001fef45 = t434;
    *(uint8_t*)0x7fff001fef44 = t435;
    *(uint8_t*)0x7fff001fef43 = t436;
    *(uint8_t*)0x7fff001fef42 = t437;
    *(uint8_t*)0x7fff001fef41 = t438;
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
    *(uint8_t*)0x7fff001fef67 = t439;
    *(uint8_t*)0x7fff001fef66 = t440;
    *(uint8_t*)0x7fff001fef65 = t441;
    *(uint8_t*)0x7fff001fef64 = t442;
    *(uint8_t*)0x7fff001fef63 = t443;
    *(uint8_t*)0x7fff001fef62 = t444;
    *(uint8_t*)0x7fff001fef61 = t445;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t446;
    *(uint8_t*)0x7fff001fef96 = t447;
    *(uint8_t*)0x7fff001fef95 = t448;
    *(uint8_t*)0x7fff001fef94 = t449;
    *(uint8_t*)0x7fff001fef93 = t450;
    *(uint8_t*)0x7fff001fef92 = t451;
    *(uint8_t*)0x7fff001fef91 = t452;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t453;
    *(uint8_t*)0x7fff001fef9e = t454;
    *(uint8_t*)0x7fff001fef9d = t455;
    *(uint8_t*)0x7fff001fef9c = t456;
    *(uint8_t*)0x7fff001fef9b = t457;
    *(uint8_t*)0x7fff001fef9a = t458;
    *(uint8_t*)0x7fff001fef99 = t459;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t460;
    *(uint8_t*)0x7fff001fefb6 = t461;
    *(uint8_t*)0x7fff001fefb5 = t462;
    *(uint8_t*)0x7fff001fefb4 = t463;
    *(uint8_t*)0x7fff001fefb3 = t464;
    *(uint8_t*)0x7fff001fefb2 = t465;
    *(uint8_t*)0x7fff001fefb1 = t466;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14038f0be: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410e286e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410e287f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14062dcb3: push rbp
    *(uint8_t*)0x7fff001fee37 = t439;
    *(uint8_t*)0x7fff001fee36 = t440;
    *(uint8_t*)0x7fff001fee35 = t441;
    *(uint8_t*)0x7fff001fee34 = t442;
    *(uint8_t*)0x7fff001fee33 = t443;
    *(uint8_t*)0x7fff001fee32 = t444;
    *(uint8_t*)0x7fff001fee31 = t445;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14062dcc6: movzx ecx, word ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t467;
    *(bytes<0>*)<sym> = t468;

    // 0x14062dce1: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xefc54805a14e65a1;

    // 0x14062dcf4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xefc54805a14e65a2;

    // 0x14062dcfd: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2833;

    // 0x14062dd11: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xc0;
    *(uint8_t*)0x7fff001fedbe = 0xcd;
    *(uint8_t*)0x7fff001fedbd = 0xb5;
    *(uint8_t*)0x7fff001fedbc = 0x3f;
    *(uint8_t*)0x7fff001fedbb = 0xd2;
    *(uint8_t*)0x7fff001fedba = 0xbe;
    *(uint8_t*)0x7fff001fedb9 = 0x6d;
    *(uint64_t*)0x7fff001fedb8 = v2831;

    // 0x14062dd1f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2870;

    // 0x14062dd23: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x14062dd6c: mov ecx, edx
    *(bytes<0>*)<sym> = t469;

    // 0x14062dd9b: mov ecx, edx
    *(bytes<0>*)<sym> = t470;

    // 0x14062ddb8: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t471;
    *(uint8_t*)0x7fff001fedd6 = t472;
    *(uint8_t*)0x7fff001fedd5 = t473;
    *(uint8_t*)0x7fff001fedd4 = t474;
    *(uint8_t*)0x7fff001fedd3 = t475;
    *(uint8_t*)0x7fff001fedd2 = t476;
    *(uint8_t*)0x7fff001fedd1 = t445;
    *(uint64_t*)0x7fff001fedd0 = v2993;

    // 0x14062dddd: mov ecx, edx
    *(bytes<0>*)<sym> = t477;

    // 0x14062ddf6: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t478;
    *(uint8_t*)0x7fff001fed8e = t479;
    *(uint8_t*)0x7fff001fed8d = t480;
    *(uint8_t*)0x7fff001fed8c = t481;
    *(uint8_t*)0x7fff001fed8b = t482;
    *(uint8_t*)0x7fff001fed8a = t483;
    *(uint8_t*)0x7fff001fed89 = t484;
    *(uint64_t*)0x7fff001fed88 = v3047;

    // 0x14062de17: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3167;

    // 0x14062de44: mov ecx, edx
    *(bytes<0>*)<sym> = t485;

    // 0x14062de5f: cmp r14, rcx
    *(bytes<0>*)<sym> = t486;

    // 0x14062de65: and edx, eax
    *(bytes<0>*)<sym> = t487;

    // 0x14062de67: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t488;
    *(uint8_t*)0x7fff001fee16 = t489;
    *(uint8_t*)0x7fff001fee15 = t490;
    *(uint8_t*)0x7fff001fee14 = t491;
    *(uint8_t*)0x7fff001fee13 = t492;
    *(uint8_t*)0x7fff001fee12 = t493;
    *(uint8_t*)0x7fff001fee11 = t494;
    *(uint64_t*)0x7fff001fee10 = v3283;

    // 0x14062debd: mov ecx, esi
    *(bytes<0>*)<sym> = t495;

    // 0x14062deed: mov ecx, esi
    *(bytes<0>*)<sym> = t496;

    // 0x14062def5: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x14062df09: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t497;
    *(uint8_t*)0x7fff001fede6 = t498;
    *(uint8_t*)0x7fff001fede5 = t499;
    *(uint8_t*)0x7fff001fede4 = t500;
    *(uint8_t*)0x7fff001fede3 = t501;
    *(uint8_t*)0x7fff001fede2 = t502;
    *(uint8_t*)0x7fff001fede1 = t503;
    *(uint64_t*)0x7fff001fede0 = v3331;

    // 0x14062df28: mov ecx, eax
    *(bytes<0>*)<sym> = t504;

    // 0x14062df52: mov ecx, edi
    *(bytes<0>*)<sym> = t505;

    // 0x14062df84: cmp rax, rcx
    *(bytes<0>*)<sym> = t506;

    // 0x14062df8b: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3651;

    // 0x14062dfa7: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3684;

    // 0x14062dfbd: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3713;

    // 0x14062dfc9: and esi, edx
    *(bytes<0>*)<sym> = t507;

    // 0x14062dfcb: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t508;
    *(uint8_t*)0x7fff001fedfe = t509;
    *(uint8_t*)0x7fff001fedfd = t510;
    *(uint8_t*)0x7fff001fedfc = t511;
    *(uint8_t*)0x7fff001fedfb = t512;
    *(uint8_t*)0x7fff001fedfa = t513;
    *(uint8_t*)0x7fff001fedf9 = t514;
    *(uint64_t*)0x7fff001fedf8 = v3743;

    // 0x14062dfd9: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xf8;
    *(uint8_t*)0x7fff001fed36 = 0x11;
    *(uint8_t*)0x7fff001fed35 = 0x52;
    *(uint8_t*)0x7fff001fed34 = 0x27;
    *(uint8_t*)0x7fff001fed33 = 0x42;
    *(uint8_t*)0x7fff001fed32 = 0xaa;
    *(uint8_t*)0x7fff001fed31 = 0x7f;
    *(uint64_t*)0x7fff001fed30 = v3763;

    // 0x14062dfe4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t515;
    *(uint8_t*)0x7fff001fed76 = t516;
    *(uint8_t*)0x7fff001fed75 = t517;
    *(uint8_t*)0x7fff001fed74 = t518;
    *(uint8_t*)0x7fff001fed73 = t519;
    *(uint8_t*)0x7fff001fed72 = t520;
    *(uint8_t*)0x7fff001fed71 = t521;
    *(uint64_t*)0x7fff001fed70 = v3776;

    // 0x14062dfef: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t522;
    *(uint8_t*)0x7fff001fed46 = t523;
    *(uint8_t*)0x7fff001fed45 = t524;
    *(uint8_t*)0x7fff001fed44 = t525;
    *(uint8_t*)0x7fff001fed43 = t526;
    *(uint8_t*)0x7fff001fed42 = t527;
    *(uint8_t*)0x7fff001fed41 = t528;
    *(uint64_t*)0x7fff001fed40 = v3789;

    // 0x14062dffd: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t529;
    *(uint8_t*)0x7fff001fedde = t530;
    *(uint8_t*)0x7fff001feddd = t531;
    *(uint8_t*)0x7fff001feddc = t532;
    *(uint8_t*)0x7fff001feddb = t533;
    *(uint8_t*)0x7fff001fedda = t534;
    *(uint8_t*)0x7fff001fedd9 = t535;
    *(uint64_t*)0x7fff001fedd8 = v3802;

    // 0x14062e008: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v3815;

    // 0x14062e016: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t536;
    *(uint8_t*)0x7fff001fecc6 = t537;
    *(uint8_t*)0x7fff001fecc5 = t538;
    *(uint8_t*)0x7fff001fecc4 = t539;
    *(uint8_t*)0x7fff001fecc3 = t540;
    *(uint8_t*)0x7fff001fecc2 = t541;
    *(uint8_t*)0x7fff001fecc1 = t542;
    *(uint64_t*)0x7fff001fecc0 = v3828;

    // 0x14062e024: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3841;

    // 0x14062e032: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3854;

    // 0x14062e040: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3867;

    // 0x14062e055: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t543;
    *(uint8_t*)0x7fff001fed6e = t544;
    *(uint8_t*)0x7fff001fed6d = t545;
    *(uint8_t*)0x7fff001fed6c = t546;
    *(uint8_t*)0x7fff001fed6b = t547;
    *(uint8_t*)0x7fff001fed6a = t548;
    *(uint8_t*)0x7fff001fed69 = t549;
    *(uint64_t*)0x7fff001fed68 = v3882;

    // 0x14062e06e: mov qword ptr [r11 + rax], rdx
    *(uint8_t*)0x7fff001fed2f = t522;
    *(uint8_t*)0x7fff001fed2e = t523;
    *(uint8_t*)0x7fff001fed2d = t524;
    *(uint8_t*)0x7fff001fed2c = t525;
    *(uint8_t*)0x7fff001fed2b = t526;
    *(uint8_t*)0x7fff001fed2a = t527;
    *(uint8_t*)0x7fff001fed29 = t528;
    *(uint64_t*)0x7fff001fed28 = v3789;

    // 0x14062e0b8: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t550;
    *(uint8_t*)0x7fff001fed7e = t551;
    *(uint8_t*)0x7fff001fed7d = t552;
    *(uint8_t*)0x7fff001fed7c = t553;
    *(uint8_t*)0x7fff001fed7b = t554;
    *(uint8_t*)0x7fff001fed7a = t555;
    *(uint8_t*)0x7fff001fed79 = t556;
    *(uint64_t*)0x7fff001fed78 = v3880;

    // 0x14062e0c3: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t557;
    *(uint8_t*)0x7fff001feda6 = t558;
    *(uint8_t*)0x7fff001feda5 = t559;
    *(uint8_t*)0x7fff001feda4 = t560;
    *(uint8_t*)0x7fff001feda3 = t561;
    *(uint8_t*)0x7fff001feda2 = t562;
    *(uint8_t*)0x7fff001feda1 = t563;
    *(uint64_t*)0x7fff001feda0 = v3990;

    // 0x14062e0db: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t564;
    *(uint8_t*)0x7fff001fed9e = t565;
    *(uint8_t*)0x7fff001fed9d = t566;
    *(uint8_t*)0x7fff001fed9c = t567;
    *(uint8_t*)0x7fff001fed9b = t568;
    *(uint8_t*)0x7fff001fed9a = t569;
    *(uint8_t*)0x7fff001fed99 = t570;
    *(uint64_t*)0x7fff001fed98 = v4011;

    // 0x14062e0e5: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = t571;
    *(uint8_t*)0x7fff001fecde = t572;
    *(uint8_t*)0x7fff001fecdd = t573;
    *(uint8_t*)0x7fff001fecdc = t574;
    *(uint8_t*)0x7fff001fecdb = t575;
    *(uint8_t*)0x7fff001fecda = t576;
    *(uint8_t*)0x7fff001fecd9 = t577;
    *(uint64_t*)0x7fff001fecd8 = v4030;

    // 0x14062e0ef: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t578;
    *(uint8_t*)0x7fff001fecd6 = t579;
    *(uint8_t*)0x7fff001fecd5 = t580;
    *(uint8_t*)0x7fff001fecd4 = t581;
    *(uint8_t*)0x7fff001fecd3 = t582;
    *(uint8_t*)0x7fff001fecd2 = t583;
    *(uint8_t*)0x7fff001fecd1 = t584;
    *(uint64_t*)0x7fff001fecd0 = v4049;

    // 0x14062e109: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2d36dca5000b626c;

    // 0x14062e17a: mov ecx, dword ptr [rcx + r9]
    *(bytes<0>*)<sym> = t585;

    // 0x14062e17e: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t586;
    *(uint8_t*)0x7fff001fecce = t587;
    *(uint8_t*)0x7fff001feccd = t588;
    *(uint8_t*)0x7fff001feccc = t589;
    *(uint8_t*)0x7fff001feccb = t526;
    *(uint8_t*)0x7fff001fecca = t527;
    *(uint8_t*)0x7fff001fecc9 = t528;
    *(uint64_t*)0x7fff001fecc8 = v4200;

    // 0x14062e193: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4227;

    // 0x14062e1b1: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x611264b72ba6f015;

    // 0x14062e1c4: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x611264b72ba6f016;

    // 0x14062e1cd: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4282;

    // 0x14062e28a: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4395;

    // 0x14062e2da: mov qword ptr [rax + rsi], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v4579;

    // 0x14062e32b: mov dword ptr [rdx + rax], esi
    *(uint8_t*)0x7fff001fed2b = t590;
    *(uint8_t*)0x7fff001fed2a = t591;
    *(uint8_t*)0x7fff001fed29 = t592;
    *(uint32_t*)0x7fff001fed28 = t593;

    // 0x14062e374: mov dword ptr [rsi + rax], edx
    *(uint8_t*)0x7fff001fed2b = 0x54;
    *(uint8_t*)0x7fff001fed2a = 0xa9;
    *(uint8_t*)0x7fff001fed29 = 0xce;
    *(uint32_t*)0x7fff001fed28 = 0x54a9cee9;

    // 0x14062e3aa: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4791;

    // 0x14062e401: mov ecx, esi
    *(bytes<0>*)<sym> = t594;

    // 0x14062e410: mov qword ptr [rbp - 0x150], r13
    *(uint8_t*)0x7fff001fece7 = t595;
    *(uint8_t*)0x7fff001fece6 = t596;
    *(uint8_t*)0x7fff001fece5 = t597;
    *(uint8_t*)0x7fff001fece4 = t598;
    *(uint8_t*)0x7fff001fece3 = t599;
    *(uint8_t*)0x7fff001fece2 = t600;
    *(uint8_t*)0x7fff001fece1 = t601;
    *(uint64_t*)0x7fff001fece0 = v4919;

    // 0x14062e443: mov ecx, esi
    *(bytes<0>*)<sym> = t602;

    // 0x14062e46e: mov ecx, esi
    *(bytes<0>*)<sym> = t603;

    // 0x14062e4a7: mov ecx, esi
    *(bytes<0>*)<sym> = t604;

    // 0x14062e4ef: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5174;

    // 0x14062e527: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t605;
    *(uint8_t*)0x7fff001fedb6 = t606;
    *(uint8_t*)0x7fff001fedb5 = t607;
    *(uint8_t*)0x7fff001fedb4 = t608;
    *(uint8_t*)0x7fff001fedb3 = t609;
    *(uint8_t*)0x7fff001fedb2 = t610;
    *(uint8_t*)0x7fff001fedb1 = t611;
    *(uint64_t*)0x7fff001fedb0 = v5077;

    // 0x14062e541: mov ecx, esi
    *(bytes<0>*)<sym> = t612;

    // 0x14062e56d: cmp r13, rax
    *(bytes<0>*)<sym> = t613;

    // 0x14062e57a: movzx eax, cl
    *(bytes<0>*)<sym> = t614;
    *(bytes<0>*)<sym> = t615;

    // 0x14062e57d: and r13d, eax
    *(bytes<0>*)<sym> = t616;

    // 0x14062e580: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t617;
    *(uint8_t*)0x7fff001fedae = t618;
    *(uint8_t*)0x7fff001fedad = t619;
    *(uint8_t*)0x7fff001fedac = t620;
    *(uint8_t*)0x7fff001fedab = t621;
    *(uint8_t*)0x7fff001fedaa = t622;
    *(uint8_t*)0x7fff001feda9 = t623;
    *(uint64_t*)0x7fff001feda8 = v5331;

    // 0x14062e5aa: mov ecx, esi
    *(bytes<0>*)<sym> = t624;

    // 0x14062e600: mov ecx, esi
    *(bytes<0>*)<sym> = t625;

    // 0x14062e636: mov ecx, esi
    *(bytes<0>*)<sym> = t626;

    // 0x14062e675: mov ecx, esi
    *(bytes<0>*)<sym> = t627;

    // 0x14062e6ab: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5692;

    // 0x14062e6df: mov ecx, esi
    *(bytes<0>*)<sym> = t628;

    // 0x14062e6f8: cmp rbx, rcx
    *(bytes<0>*)<sym> = t629;

    // 0x14062e705: movzx eax, al
    *(bytes<0>*)<sym> = t630;
    *(bytes<0>*)<sym> = t631;

    // 0x14062e708: and r13d, eax
    *(bytes<0>*)<sym> = t632;

    // 0x14062e70b: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t633;
    *(uint8_t*)0x7fff001fedce = t634;
    *(uint8_t*)0x7fff001fedcd = t635;
    *(uint8_t*)0x7fff001fedcc = t636;
    *(uint8_t*)0x7fff001fedcb = t637;
    *(uint8_t*)0x7fff001fedca = t638;
    *(uint8_t*)0x7fff001fedc9 = t639;
    *(uint64_t*)0x7fff001fedc8 = v5807;

    // 0x14062e735: mov ecx, esi
    *(bytes<0>*)<sym> = t640;

    // 0x14062e887: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6234;

    // 0x14062e89e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6271;

    // 0x14062e8ca: mov ecx, edx
    *(bytes<0>*)<sym> = t641;

    // 0x14062e8dd: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t642;
    *(uint8_t*)0x7fff001fed8e = t643;
    *(uint8_t*)0x7fff001fed8d = t644;
    *(uint8_t*)0x7fff001fed8c = t645;
    *(uint8_t*)0x7fff001fed8b = t646;
    *(uint8_t*)0x7fff001fed8a = t647;
    *(uint8_t*)0x7fff001fed89 = t648;
    *(uint64_t*)0x7fff001fed88 = v6349;

    // 0x14062e91e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t649;
    *(uint8_t*)0x7fff001fee06 = t650;
    *(uint8_t*)0x7fff001fee05 = t651;
    *(uint8_t*)0x7fff001fee04 = t652;
    *(uint8_t*)0x7fff001fee03 = t653;
    *(uint8_t*)0x7fff001fee02 = t654;
    *(uint8_t*)0x7fff001fee01 = t655;
    *(uint64_t*)0x7fff001fee00 = v6441;

    // 0x14062e980: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v6536;

    // 0x14062e993: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t656;
    *(uint8_t*)0x7fff001fee1e = t657;
    *(uint8_t*)0x7fff001fee1d = t658;
    *(uint8_t*)0x7fff001fee1c = t659;
    *(uint8_t*)0x7fff001fee1b = t660;
    *(uint8_t*)0x7fff001fee1a = t661;
    *(uint8_t*)0x7fff001fee19 = t662;
    *(uint64_t*)0x7fff001fee18 = v6572;

    // 0x14062e9b6: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6605;

    // 0x14062e9cb: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6622;

    // 0x14062e9d5: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v6637;

    // 0x14062e9ee: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xc1;
    *(uint8_t*)0x7fff001fed9e = 0x28;
    *(uint8_t*)0x7fff001fed9d = 0x16;
    *(uint8_t*)0x7fff001fed9c = 0xb;
    *(uint8_t*)0x7fff001fed9b = 0x7e;
    *(uint8_t*)0x7fff001fed9a = 0x17;
    *(uint8_t*)0x7fff001fed99 = 0xbe;
    *(uint64_t*)0x7fff001fed98 = v6668;

    // 0x14062ea30: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x7e;
    *(uint8_t*)0x7fff001fecee = 0xd3;
    *(uint8_t*)0x7fff001feced = 0x59;
    *(uint8_t*)0x7fff001fecec = 0xb8;
    *(uint8_t*)0x7fff001feceb = 0x66;
    *(uint8_t*)0x7fff001fecea = 0x6f;
    *(uint8_t*)0x7fff001fece9 = 0x45;
    *(uint64_t*)0x7fff001fece8 = v6732;

    // 0x14062ea7d: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t663;
    *(uint8_t*)0x7fff001fed1e = t664;
    *(uint8_t*)0x7fff001fed1d = t665;
    *(uint8_t*)0x7fff001fed1c = t666;
    *(uint8_t*)0x7fff001fed1b = t667;
    *(uint8_t*)0x7fff001fed1a = t668;
    *(uint8_t*)0x7fff001fed19 = t669;
    *(uint64_t*)0x7fff001fed18 = v6801;

    // 0x14062eaad: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t670;
    *(uint8_t*)0x7fff001fed76 = t671;
    *(uint8_t*)0x7fff001fed75 = t672;
    *(uint8_t*)0x7fff001fed74 = t673;
    *(uint8_t*)0x7fff001fed73 = t674;
    *(uint8_t*)0x7fff001fed72 = t675;
    *(uint8_t*)0x7fff001fed71 = t676;
    *(uint64_t*)0x7fff001fed70 = v6842;

    // 0x14062eac2: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t677;
    *(uint8_t*)0x7fff001fed26 = t678;
    *(uint8_t*)0x7fff001fed25 = t679;
    *(uint8_t*)0x7fff001fed24 = t680;
    *(uint8_t*)0x7fff001fed23 = t681;
    *(uint8_t*)0x7fff001fed22 = t682;
    *(uint8_t*)0x7fff001fed21 = t683;
    *(uint64_t*)0x7fff001fed20 = v6871;

    // 0x14062eacd: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = t684;
    *(uint8_t*)0x7fff001fed16 = t685;
    *(uint8_t*)0x7fff001fed15 = t686;
    *(uint8_t*)0x7fff001fed14 = t687;
    *(uint8_t*)0x7fff001fed13 = t688;
    *(uint8_t*)0x7fff001fed12 = t689;
    *(uint8_t*)0x7fff001fed11 = t690;
    *(uint64_t*)0x7fff001fed10 = v6886;

    // 0x14062ead8: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t691;
    *(uint8_t*)0x7fff001fed0e = t692;
    *(uint8_t*)0x7fff001fed0d = t693;
    *(uint8_t*)0x7fff001fed0c = t694;
    *(uint8_t*)0x7fff001fed0b = t695;
    *(uint8_t*)0x7fff001fed0a = t696;
    *(uint8_t*)0x7fff001fed09 = t697;
    *(uint64_t*)0x7fff001fed08 = v6901;

    // 0x14062eae3: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x2d;
    *(uint8_t*)0x7fff001fed06 = 0xb5;
    *(uint8_t*)0x7fff001fed05 = 0x2d;
    *(uint8_t*)0x7fff001fed04 = 0xfa;
    *(uint8_t*)0x7fff001fed03 = 0xb0;
    *(uint8_t*)0x7fff001fed02 = 0x1e;
    *(uint8_t*)0x7fff001fed01 = 0xc3;
    *(uint64_t*)0x7fff001fed00 = v6916;

    // 0x14062eaf8: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t698;
    *(uint8_t*)0x7fff001fee0e = t699;
    *(uint8_t*)0x7fff001fee0d = t700;
    *(uint8_t*)0x7fff001fee0c = t701;
    *(uint8_t*)0x7fff001fee0b = t702;
    *(uint8_t*)0x7fff001fee0a = t703;
    *(uint8_t*)0x7fff001fee09 = t704;
    *(uint64_t*)0x7fff001fee08 = v6949;

    // 0x14062eb07: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t705;
    *(uint8_t*)0x7fff001fecfe = t706;
    *(uint8_t*)0x7fff001fecfd = t707;
    *(uint8_t*)0x7fff001fecfc = t708;
    *(uint8_t*)0x7fff001fecfb = t709;
    *(uint8_t*)0x7fff001fecfa = t710;
    *(uint8_t*)0x7fff001fecf9 = t711;
    *(uint64_t*)0x7fff001fecf8 = v6966;

    // 0x14062eb38: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t712;
    *(uint8_t*)0x7fff001fedf6 = t713;
    *(uint8_t*)0x7fff001fedf5 = t714;
    *(uint8_t*)0x7fff001fedf4 = t715;
    *(uint8_t*)0x7fff001fedf3 = t716;
    *(uint8_t*)0x7fff001fedf2 = t717;
    *(uint8_t*)0x7fff001fedf1 = t718;
    *(uint64_t*)0x7fff001fedf0 = v7009;

    // 0x14062eb4a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t719;
    *(uint8_t*)0x7fff001fedb6 = t720;
    *(uint8_t*)0x7fff001fedb5 = t721;
    *(uint8_t*)0x7fff001fedb4 = t722;
    *(uint8_t*)0x7fff001fedb3 = t723;
    *(uint8_t*)0x7fff001fedb2 = t724;
    *(uint8_t*)0x7fff001fedb1 = t725;
    *(uint64_t*)0x7fff001fedb0 = v7042;

    // 0x14062eb5f: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t726;
    *(uint8_t*)0x7fff001fecf6 = t727;
    *(uint8_t*)0x7fff001fecf5 = t728;
    *(uint8_t*)0x7fff001fecf4 = t729;
    *(uint8_t*)0x7fff001fecf3 = t730;
    *(uint8_t*)0x7fff001fecf2 = t731;
    *(uint8_t*)0x7fff001fecf1 = t732;
    *(uint64_t*)0x7fff001fecf0 = v7067;

    // 0x14062eb7a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t733;
    *(uint8_t*)0x7fff001fedfe = t734;
    *(uint8_t*)0x7fff001fedfd = t735;
    *(uint8_t*)0x7fff001fedfc = t736;
    *(uint8_t*)0x7fff001fedfb = t737;
    *(uint8_t*)0x7fff001fedfa = t738;
    *(uint8_t*)0x7fff001fedf9 = t739;
    *(uint64_t*)0x7fff001fedf8 = v7100;

    // 0x14062eb92: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t740;
    *(uint8_t*)0x7fff001fee1e = t741;
    *(uint8_t*)0x7fff001fee1d = t742;
    *(uint8_t*)0x7fff001fee1c = t743;
    *(uint8_t*)0x7fff001fee1b = t744;
    *(uint8_t*)0x7fff001fee1a = t745;
    *(uint8_t*)0x7fff001fee19 = t746;
    *(uint64_t*)0x7fff001fee18 = v7135;

    // 0x14062ec0e: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001fee47 = t747;
    *(uint8_t*)0x7fff001fee46 = t748;
    *(uint8_t*)0x7fff001fee45 = t749;
    *(uint8_t*)0x7fff001fee44 = t750;
    *(uint8_t*)0x7fff001fee43 = t751;
    *(uint8_t*)0x7fff001fee42 = t752;
    *(uint8_t*)0x7fff001fee41 = t753;
    *(uint64_t*)0x7fff001fee40 = v7297;

    // 0x14062ec11: mov qword ptr [r14 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t754;
    *(uint8_t*)0x7fff001fee4e = t755;
    *(uint8_t*)0x7fff001fee4d = t756;
    *(uint8_t*)0x7fff001fee4c = t757;
    *(uint8_t*)0x7fff001fee4b = t758;
    *(uint8_t*)0x7fff001fee4a = t759;
    *(uint8_t*)0x7fff001fee49 = t760;
    *(uint64_t*)0x7fff001fee48 = v7287;

    // 0x14062ec73: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t761;
    *(uint8_t*)0x7fff001fee76 = t762;
    *(uint8_t*)0x7fff001fee75 = t763;
    *(uint8_t*)0x7fff001fee74 = t764;
    *(uint8_t*)0x7fff001fee73 = t765;
    *(uint8_t*)0x7fff001fee72 = t766;
    *(uint8_t*)0x7fff001fee71 = t767;
    *(uint64_t*)0x7fff001fee70 = v7471;

    // 0x14062eca1: mov qword ptr [r14 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t768;
    *(uint8_t*)0x7fff001feeee = t769;
    *(uint8_t*)0x7fff001feeed = t770;
    *(uint8_t*)0x7fff001feeec = t771;
    *(uint8_t*)0x7fff001feeeb = t772;
    *(uint8_t*)0x7fff001feeea = t773;
    *(uint8_t*)0x7fff001feee9 = t774;
    *(uint64_t*)0x7fff001feee8 = v7515;

    // 0x14062ecd0: add qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0xff;
    *(uint8_t*)0x7fff001fedee = 0x81;
    *(uint8_t*)0x7fff001feded = 0xee;
    *(uint8_t*)0x7fff001fedec = 0x75;
    *(uint8_t*)0x7fff001fedeb = 0xb2;
    *(uint8_t*)0x7fff001fedea = 0x21;
    *(uint8_t*)0x7fff001fede9 = 0xa4;
    *(uint64_t*)0x7fff001fede8 = v7545;

    // 0x14062ecf3: mov qword ptr [rdx + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t775;
    *(uint8_t*)0x7fff001fef2e = t776;
    *(uint8_t*)0x7fff001fef2d = t777;
    *(uint8_t*)0x7fff001fef2c = t778;
    *(uint8_t*)0x7fff001fef2b = t779;
    *(uint8_t*)0x7fff001fef2a = t780;
    *(uint8_t*)0x7fff001fef29 = t781;
    *(uint64_t*)0x7fff001fef28 = v7618;

    // 0x14062ed17: or qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t782;
    *(uint8_t*)0x7fff001fedd6 = t783;
    *(uint8_t*)0x7fff001fedd5 = t784;
    *(uint8_t*)0x7fff001fedd4 = t785;
    *(uint8_t*)0x7fff001fedd3 = t786;
    *(uint8_t*)0x7fff001fedd2 = t787;
    *(uint8_t*)0x7fff001fedd1 = t788;
    *(uint64_t*)0x7fff001fedd0 = t334;

    // 0x14062ed34: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t789;
    *(uint8_t*)0x7fff001fee26 = t790;
    *(uint8_t*)0x7fff001fee25 = t791;
    *(uint8_t*)0x7fff001fee24 = t792;
    *(uint8_t*)0x7fff001fee23 = t793;
    *(uint8_t*)0x7fff001fee22 = t794;
    *(uint8_t*)0x7fff001fee21 = t795;
    *(uint64_t*)0x7fff001fee20 = v7699;

    // 0x14062ed67: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t796;
    *(uint8_t*)0x7fff001fee1e = t797;
    *(uint8_t*)0x7fff001fee1d = t798;
    *(uint8_t*)0x7fff001fee1c = t799;
    *(uint8_t*)0x7fff001fee1b = t800;
    *(uint8_t*)0x7fff001fee1a = t801;
    *(uint8_t*)0x7fff001fee19 = t802;
    *(uint64_t*)0x7fff001fee18 = v7772;

    // 0x14062edda: mov qword ptr [r8 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t803;
    *(uint8_t*)0x7fff001fef36 = t804;
    *(uint8_t*)0x7fff001fef35 = t805;
    *(uint8_t*)0x7fff001fef34 = t806;
    *(uint8_t*)0x7fff001fef33 = t807;
    *(uint8_t*)0x7fff001fef32 = t808;
    *(uint8_t*)0x7fff001fef31 = t809;
    *(uint64_t*)0x7fff001fef30 = v7928;

    // 0x14062ee0a: mov qword ptr [r8 + 0x108], rdi
    *(uint8_t*)0x7fff001fef4f = t810;
    *(uint8_t*)0x7fff001fef4e = t811;
    *(uint8_t*)0x7fff001fef4d = t812;
    *(uint8_t*)0x7fff001fef4c = t813;
    *(uint8_t*)0x7fff001fef4b = t814;
    *(uint8_t*)0x7fff001fef4a = t815;
    *(uint8_t*)0x7fff001fef49 = t816;
    *(uint64_t*)0x7fff001fef48 = v7990;

    // 0x14062ee30: mov qword ptr [r8 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = t817;
    *(uint8_t*)0x7fff001fef6e = t818;
    *(uint8_t*)0x7fff001fef6d = t819;
    *(uint8_t*)0x7fff001fef6c = t820;
    *(uint8_t*)0x7fff001fef6b = t821;
    *(uint8_t*)0x7fff001fef6a = t822;
    *(uint8_t*)0x7fff001fef69 = t823;
    *(uint64_t*)0x7fff001fef68 = v8041;

    // 0x14062ee48: mov qword ptr [r8 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t824;
    *(uint8_t*)0x7fff001fef96 = t825;
    *(uint8_t*)0x7fff001fef95 = t826;
    *(uint8_t*)0x7fff001fef94 = t827;
    *(uint8_t*)0x7fff001fef93 = t828;
    *(uint8_t*)0x7fff001fef92 = t829;
    *(uint8_t*)0x7fff001fef91 = t830;
    *(uint64_t*)0x7fff001fef90 = v8074;

    // 0x14062eeae: mov qword ptr [rdi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t831;
    *(uint8_t*)0x7fff001fefb6 = t832;
    *(uint8_t*)0x7fff001fefb5 = t833;
    *(uint8_t*)0x7fff001fefb4 = t834;
    *(uint8_t*)0x7fff001fefb3 = t835;
    *(uint8_t*)0x7fff001fefb2 = t836;
    *(uint8_t*)0x7fff001fefb1 = t837;
    *(uint64_t*)0x7fff001fefb0 = v8221;

    // 0x14062ef09: mov qword ptr [rdi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t838;
    *(uint8_t*)0x7fff001fefde = t839;
    *(uint8_t*)0x7fff001fefdd = t840;
    *(uint8_t*)0x7fff001fefdc = t841;
    *(uint8_t*)0x7fff001fefdb = t842;
    *(uint8_t*)0x7fff001fefda = t843;
    *(uint8_t*)0x7fff001fefd9 = t844;
    *(uint64_t*)0x7fff001fefd8 = v8316;

    // 0x140432397: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x23;
    *(uint64_t*)0x7fff001fee38 = 0x14043239c;

    // 0x1404323a4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x23;
    *(uint64_t*)0x7fff001feff8 = 0x1404323a8;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t845;
    *(uint8_t*)0x7fff001feff6 = t846;
    *(uint8_t*)0x7fff001feff5 = t847;
    *(uint8_t*)0x7fff001feff4 = t848;
    *(uint8_t*)0x7fff001feff3 = t849;
    *(uint8_t*)0x7fff001feff2 = t850;
    *(uint8_t*)0x7fff001feff1 = t851;
    *(uint64_t*)0x7fff001feff0 = v8519;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t852;
    *(uint8_t*)0x7fff001fefee = t853;
    *(uint8_t*)0x7fff001fefed = t854;
    *(uint8_t*)0x7fff001fefec = t855;
    *(uint8_t*)0x7fff001fefeb = t856;
    *(uint8_t*)0x7fff001fefea = t857;
    *(uint8_t*)0x7fff001fefe9 = t858;
    *(uint64_t*)0x7fff001fefe8 = v8495;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t859;
    *(uint8_t*)0x7fff001fefe6 = t860;
    *(uint8_t*)0x7fff001fefe5 = t861;
    *(uint8_t*)0x7fff001fefe4 = t862;
    *(uint8_t*)0x7fff001fefe3 = t863;
    *(uint8_t*)0x7fff001fefe2 = t864;
    *(uint8_t*)0x7fff001fefe1 = t865;
    *(uint64_t*)0x7fff001fefe0 = v8517;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8493;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t866;
    *(uint8_t*)0x7fff001fefd6 = t867;
    *(uint8_t*)0x7fff001fefd5 = t868;
    *(uint8_t*)0x7fff001fefd4 = t869;
    *(uint8_t*)0x7fff001fefd3 = t870;
    *(uint8_t*)0x7fff001fefd2 = t871;
    *(uint8_t*)0x7fff001fefd1 = t872;
    *(uint64_t*)0x7fff001fefd0 = v8503;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t873;
    *(uint8_t*)0x7fff001fefce = t874;
    *(uint8_t*)0x7fff001fefcd = t875;
    *(uint8_t*)0x7fff001fefcc = t876;
    *(uint8_t*)0x7fff001fefcb = t877;
    *(uint8_t*)0x7fff001fefca = t878;
    *(uint8_t*)0x7fff001fefc9 = t879;
    *(uint64_t*)0x7fff001fefc8 = v8535;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t880;
    *(uint8_t*)0x7fff001fefc6 = t881;
    *(uint8_t*)0x7fff001fefc5 = t882;
    *(uint8_t*)0x7fff001fefc4 = t883;
    *(uint8_t*)0x7fff001fefc3 = t884;
    *(uint8_t*)0x7fff001fefc2 = t885;
    *(uint8_t*)0x7fff001fefc1 = t886;
    *(uint64_t*)0x7fff001fefc0 = v8533;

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
    *(uint8_t*)0x7fff001fefa8 = 0x0;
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
    *(bytes<0>*)<sym> = t887;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t888;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = t889;
    *(uint8_t*)0x7fff001fee96 = t890;
    *(uint8_t*)0x7fff001fee95 = t891;
    *(uint8_t*)0x7fff001fee94 = t892;
    *(uint8_t*)0x7fff001fee93 = t893;
    *(uint8_t*)0x7fff001fee92 = t894;
    *(uint8_t*)0x7fff001fee91 = t895;
    *(uint64_t*)0x7fff001fee90 = v8752;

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
    *(uint64_t*)0x7fff001fee80 = v8854;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = t896;
    *(uint8_t*)0x7fff001fee7e = t897;
    *(uint8_t*)0x7fff001fee7d = t898;
    *(uint8_t*)0x7fff001fee7c = t899;
    *(uint8_t*)0x7fff001fee7b = t900;
    *(uint8_t*)0x7fff001fee7a = t901;
    *(uint8_t*)0x7fff001fee79 = t902;
    *(uint64_t*)0x7fff001fee78 = v8813;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v8856;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v8829;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v8850;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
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
    *(uint8_t*)0x7fff001fee27 = t903;
    *(uint8_t*)0x7fff001fee26 = t904;
    *(uint8_t*)0x7fff001fee25 = t905;
    *(uint8_t*)0x7fff001fee24 = t906;
    *(uint8_t*)0x7fff001fee23 = t907;
    *(uint8_t*)0x7fff001fee22 = t908;
    *(uint8_t*)0x7fff001fee21 = t909;
    *(uint64_t*)0x7fff001fee20 = v8750;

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
