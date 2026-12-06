# Devirtualized pseudocode — chain driver_1404306b9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404306b9` |
| seed | `0x71e7e00a3148b6a1` |
| insns_emulated | `2372` |
| expected_insns | `2311` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403ed747` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2106 |
| raw mem_writes | 2264 |
| stmts after lifting | 4370 |
| constant-only writes before fold | 2493 |
| constant-only writes after fold  | 2493 |
| byte-stores coalesced | 219 |
| stmts killed by DCE | 1509 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff220
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3209 ^ v3205)
    t2 = (v3211 * v3205)
    t3 = (v3222 >> 0x3c)
    t4 = (v3231 >> 0x20)
    t5 = (v3233 >> (zext<64>(extract<7:0>(v3224)) & 0x3f))
    t6 = (v3240 ^ v3218)
    t7 = (v3255 * v3205)
    t8 = (v3268 ^ v3266)
    t9 = (v3270 * v3266)
   t10 = (v3281 >> 0x3c)
   t11 = (v3290 >> 0x20)
   t12 = (v3292 >> (zext<64>(extract<7:0>(v3283)) & 0x3f))
   t13 = (v3299 ^ v3277)
   t14 = (v3306 * v3266)
   t15 = (v3262 ^ v3313)
   t16 = (v3324 ^ v3317)
   t17 = (v2832 ^ v3333)
   t18 = (v3335 * v3333)
   t19 = (v3346 >> 0x3c)
   t20 = (v3355 >> 0x20)
   t21 = (v3357 >> (zext<64>(extract<7:0>(v3348)) & 0x3f))
   t22 = (v3364 ^ v3342)
   t23 = (v3383 * v3333)
   t24 = (v3390 ^ v3313)
   t25 = (v3401 ^ v3394)
   t26 = (v3403 | v3326)
   t27 = concat(extract<63:8>(v3410), ((v3415 == 1) ? 0x1 : 0x0))
   t28 = (v3428 ^ v3426)
   t29 = (v3430 * v3426)
   t30 = (v3441 >> 0x3c)
   t31 = (v3450 >> 0x20)
   t32 = (v3452 >> (zext<64>(extract<7:0>(v3443)) & 0x3f))
   t33 = (v3461 ^ v3437)
   t34 = (v3468 * v3426)
   t35 = (v3475 ^ v3313)
   t36 = concat(0x0, ((v3501 == 1) ? 0x1 : 0x0))
   t37 = (v3529 ^ v3527)
   t38 = (v3531 * v3527)
   t39 = (v3542 >> 0x3c)
   t40 = (v3551 >> 0x20)
   t41 = (v3553 >> (zext<64>(extract<7:0>(v3544)) & 0x3f))
   t42 = (v3562 ^ v3538)
   t43 = (v3569 * v3527)
   t44 = (v3576 ^ v3313)
   t45 = (v3605 + v3597)
   t46 = (v3781 * v3560)
   t47 = (v3787 + v3783)
   t48 = (v3903 + v3895)
   t49 = (v5222 ^ v5220)
   t50 = (v5224 * v5220)
   t51 = (v5235 >> 0x3c)
   t52 = (v5244 >> 0x20)
   t53 = (v5246 >> (zext<64>(extract<7:0>(v5237)) & 0x3f))
   t54 = (v5262 ^ v5260)
   t55 = (v5264 * v5260)
   t56 = (v5275 >> 0x3c)
   t57 = (v5284 >> 0x20)
   t58 = (v5286 >> (zext<64>(extract<7:0>(v5277)) & 0x3f))
   t59 = (v5253 ^ v5231)
   t60 = (v5300 * v5220)
   t61 = (v5293 ^ v5271)
   t62 = (v5311 * v5260)
   t63 = (v5318 ^ v5307)
   t64 = (v5329 + v5322)
   t65 = (v5341 ^ v5339)
   t66 = (v5343 * v5339)
   t67 = (v5354 >> 0x3c)
   t68 = (v5363 >> 0x20)
   t69 = (v5365 >> (zext<64>(extract<7:0>(v5356)) & 0x3f))
   t70 = (v5372 ^ v5350)
   t71 = (v5379 * v5339)
   t72 = (v5386 ^ v5307)
   t73 = (v5397 ^ v5390)
   t74 = (v5408 ^ v5406)
   t75 = (v5421 * v5406)
   t76 = (v5432 >> 0x3c)
   t77 = (v5441 >> 0x20)
   t78 = (v5443 >> (zext<64>(extract<7:0>(v5434)) & 0x3f))
   t79 = (v5450 ^ v5428)
   t80 = (v5457 * v5406)
   t81 = (v5464 ^ v5307)
   t82 = (v5475 ^ v5468)
   t83 = (v5477 | v5399)
   t84 = concat(0x0, ((v5496 == 1) ? 0x1 : 0x0))
   t85 = (v5502 ^ v5500)
   t86 = (v5504 * v5500)
   t87 = (v5515 >> 0x3c)
   t88 = (v5524 >> 0x20)
   t89 = (v5526 >> (zext<64>(extract<7:0>(v5517)) & 0x3f))
   t90 = (v5533 ^ v5511)
   t91 = (v5540 * v5500)
   t92 = (v5547 ^ v5307)
   t93 = concat(0x0, ((v5566 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v5572)
   t95 = (v5331 * v5580)
   t96 = (v5889 - v5854)
   t97 = (v5899 + v5854)
   t98 = (v6011 - v6003)
   t99 = (v6021 + v6013)
  t100 = (v6265 - v6077)
  t101 = (v6490 - v6077)
  t102 = (v6492 - v6288)
  t103 = (v6512 ^ v6508)
  t104 = (v6514 * v6508)
  t105 = (v6525 >> 0x3c)
  t106 = (v6534 >> 0x20)
  t107 = (v6536 >> (zext<64>(extract<7:0>(v6527)) & 0x3f))
  t108 = (v6550 + v6500)
  t109 = (v6543 ^ v6521)
  t110 = (v6560 * v6508)
  t111 = (v6573 ^ v6571)
  t112 = (v6575 * v6571)
  t113 = (v6586 >> 0x3c)
  t114 = (v6595 >> 0x20)
  t115 = (v6597 >> (zext<64>(extract<7:0>(v6588)) & 0x3f))
  t116 = (v6604 ^ v6582)
  t117 = (v6611 * v6571)
  t118 = (v6567 ^ v6618)
  t119 = (v6629 ^ v6622)
  t120 = (v6640 ^ v6638)
  t121 = (v6642 * v6638)
  t122 = (v6653 >> 0x3c)
  t123 = (v6662 >> 0x20)
  t124 = (v6664 >> (zext<64>(extract<7:0>(v6655)) & 0x3f))
  t125 = (v6671 ^ v6649)
  t126 = (v6678 * v6638)
  t127 = (v6685 ^ v6618)
  t128 = (v6696 ^ v6689)
  t129 = (v6722 + v6077)
  t130 = (v6732 - v6724)
  t131 = (v6698 | v6631)
  t132 = concat(extract<63:8>(v6631), ((v6764 == 1) ? 0x1 : 0x0))
  t133 = (v6770 ^ v6768)
  t134 = (v6772 * v6768)
  t135 = (v6783 >> 0x3c)
  t136 = (v6792 >> 0x20)
  t137 = (v6794 >> (zext<64>(extract<7:0>(v6785)) & 0x3f))
  t138 = concat(extract<63:8>(v6631), 0x0)
  t139 = (v6801 ^ v6779)
  t140 = (v6815 * v6768)
  t141 = (v6822 ^ v6618)
  t142 = concat(0x0, ((v6848 == 1) ? 0x1 : 0x0))
  t143 = (v6510 ^ v6852)
  t144 = (v6854 * v6852)
  t145 = (v6865 >> 0x3c)
  t146 = (v6885 >> 0x20)
  t147 = (v6887 >> (zext<64>(extract<7:0>(v6867)) & 0x3f))
  t148 = (v6894 ^ v6861)
  t149 = (v6910 * v6852)
  t150 = (v6917 ^ v6618)
  t151 = (v6939 - v6077)
  t152 = (v6941 - v6288)
  t153 = (v6973 + v6965)
  t154 = (v6724 + v4354)
  t155 = (v6999 + v6991)
  t156 = zext<?>(v7038)
  t157 = zext<?>(v7041)
  t158 = zext<?>(v7049)
  t159 = zext<?>(v7058)
  t160 = zext<?>(v7063)
  t161 = zext<?>(v7071)
  t162 = zext<?>(v7080)
  t163 = zext<?>(v7089)
  t164 = zext<?>(v7098)
  t165 = (v7106 >> 0x1c)
  t166 = (v7115 >> 0x1b)
  t167 = zext<?>(v7126)
  t168 = concat(0x0, ((v7143 == 1) ? 0x1 : 0x0))
  t169 = concat(0x0, (((~(v7160) & ~(v7164)) == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v7168)
  t171 = zext<?>(v7179)
  t172 = zext<?>(v7184)
  t173 = zext<?>(v7192)
  t174 = zext<?>(v7201)
  t175 = zext<?>(v7210)
  t176 = (v7202 << 0x1c)
  t177 = (v7099 | v7218)
  t178 = (v7234 >> 0x38)
  t179 = (v7232 >> 0x37)
  t180 = concat(extract<63:8>(v7243), (extract<7:0>(v7243) & 0xcb))
  t181 = concat(0xd78ad, ((v7259 == 1) ? 0x1 : 0x0))
  t182 = concat(extract<63:8>(v7169), ((v7272 == 1) ? 0x1 : 0x0))
  t183 = concat(0x0, (((v7143 == 1) ? 0x1 : 0x0) & ((v7272 == 1) ? 0x1 : 0x0)))
  t184 = concat(0x0, ((((v7143 == 1) ? 0x1 : 0x0) & ((v7272 == 1) ? 0x1 : 0x0)) | ((v7259 == 1) ? 0x1 : 0x0)))
  t185 = concat(extract<63:8>(v7185), (((~(v7292) & ~(v7296)) == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v7300)
  t187 = zext<?>(v7308)
  t188 = concat(extract<63:8>(v7211), ((v7322 == 1) ? 0x1 : 0x0))
  t189 = concat(0x0, ((((~(v7160) & ~(v7164)) == 1) ? 0x1 : 0x0) & ((v7322 == 1) ? 0x1 : 0x0)))
  t190 = concat(0x0, (((((~(v7160) & ~(v7164)) == 1) ? 0x1 : 0x0) & ((v7322 == 1) ? 0x1 : 0x0)) | (((~(v7292) & ~(v7296)) == 1) ? 0x1 : 0x0)))
  t191 = concat(0x0, ((((((~(v7160) & ~(v7164)) == 1) ? 0x1 : 0x0) & ((v7322 == 1) ? 0x1 : 0x0)) | (((~(v7292) & ~(v7296)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7243) & 0xcb)))
  t192 = concat(0x0, (((((v7143 == 1) ? 0x1 : 0x0) & ((v7272 == 1) ? 0x1 : 0x0)) | ((v7259 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7236)))
  t193 = concat(0x0, ((((((v7143 == 1) ? 0x1 : 0x0) & ((v7272 == 1) ? 0x1 : 0x0)) | ((v7259 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7236)) - ((((((~(v7160) & ~(v7164)) == 1) ? 0x1 : 0x0) & ((v7322 == 1) ? 0x1 : 0x0)) | (((~(v7292) & ~(v7296)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7243) & 0xcb))))
  t194 = (v7364 & v7225)
  t195 = concat(0x0, (((((((v7143 == 1) ? 0x1 : 0x0) & ((v7272 == 1) ? 0x1 : 0x0)) | ((v7259 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7236)) - ((((((~(v7160) & ~(v7164)) == 1) ? 0x1 : 0x0) & ((v7322 == 1) ? 0x1 : 0x0)) | (((~(v7292) & ~(v7296)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7243) & 0xcb))) + 0x65))
  t196 = zext<?>(v7382)
  t197 = (v7383 << 0x38)
  t198 = (v7366 | v7385)
  t199 = (v7439 - v7392)
  t200 = -(v7392)
  t201 = (v7392 + v7451)
  t202 = (v7457 - v7451)
  t203 = (v7441 - v7451)
  t204 = concat(extract<63:8>(v7534), 0x1)
  t205 = concat(extract<63:8>(v7534), 0x0)
  t206 = -(v8090)
  t207 = (v8100 + v8090)
  t208 = (v8156 * v5573)
  t209 = (v8162 + v8158)
  t210 = (v8176 * v8178)
  t211 = (v8180 - v8104)
  t212 = (v8158 - v8172)
  t213 = (v8204 + v8196)
  t214 = (v8178 - v8104)
  t215 = (v8248 + v8240)
  t216 = (v8270 - v8104)
  t217 = (v8285 - v8262)
  t218 = (v8301 + v8293)
  t219 = (v8226 - v8262)
  t220 = (v8311 + v8262)
  t221 = (v8456 + v6921)
  t222 = (v8560 * v5573)
  t223 = (v8240 - v8258)
  t224 = (v8574 + v8566)
  t225 = (v8596 + v8588)
  t226 = (v8562 + v8519)
  t227 = (v8610 + v8172)
  t228 = (v8626 + v8258)
  t229 = (v8658 + v8650)
  t230 = (v8660 + v7013)
  t231 = zext<?>(v8776)
  t232 = zext<?>(v8987)
  t233 = zext<?>(v9048)
  t234 = zext<?>(v9379)
  t235 = zext<?>(v9470)
  t236 = (v9523 + v9521)
  t237 = (v9544 + v9521)
  t238 = (v9525 + 0x140003dc3)
  t239 = (v9573 + v9565)
  t240 = concat(0x0, (((~(v9763) & ~(v9767)) == 1) ? 0x1 : 0x0))
  t241 = (v9773 * v9769)
  t242 = concat(0x0, (((~(v9809) & ~(v9813)) == 1) ? 0x1 : 0x0))
  t243 = concat(0x0, (((~(v10156) & ~(v10160)) == 1) ? 0x1 : 0x0))
  t244 = zext<?>(v10456)
  t245 = zext<?>(v10472)
  t246 = zext<?>(v10799)
  t247 = concat(extract<63:8>(v10800), ((((~(v9809) & ~(v9813)) == 1) ? 0x1 : 0x0) & extract<7:0>(v9609)))
  t248 = (v10840 ^ v10838)
  t249 = (v10842 * v10838)
  t250 = (v10853 >> 0x3c)
  t251 = (v10862 >> 0x20)
  t252 = (v10864 >> (zext<64>(extract<7:0>(v10855)) & 0x3f))
  t253 = (v10871 ^ v10849)
  t254 = (v10878 * v10838)
  t255 = (v10891 ^ v10889)
  t256 = (v10893 * v10889)
  t257 = (v10904 >> 0x3c)
  t258 = (v10913 >> 0x20)
  t259 = (v10915 >> (zext<64>(extract<7:0>(v10906)) & 0x3f))
  t260 = (v10922 ^ v10900)
  t261 = (v10929 * v10889)
  t262 = (v10936 ^ v10885)
  t263 = (v10949 ^ v10947)
  t264 = (v10962 * v10947)
  t265 = (v10973 >> 0x3c)
  t266 = (v10982 >> 0x20)
  t267 = (v10984 >> (zext<64>(extract<7:0>(v10975)) & 0x3f))
  t268 = (v10998 ^ v10940)
  t269 = (v10991 ^ v10969)
  t270 = (v11007 * v10947)
  t271 = (v11014 ^ v10885)
  t272 = (v11036 ^ v11018)
  t273 = zext<?>(v11054)
  t274 = zext<?>(v11075)
  t275 = concat(extract<63:8>(v11076), ((((~(v10156) & ~(v10160)) == 1) ? 0x1 : 0x0) & extract<7:0>(v9609)))
  t276 = (v11038 | v11000)
  t277 = concat(extract<63:8>(v11085), ((v11090 == 1) ? 0x1 : 0x0))
  t278 = (v10836 ^ v11094)
  t279 = (v11096 * v11094)
  t280 = (v11107 >> 0x3c)
  t281 = (v11116 >> 0x20)
  t282 = (v11118 >> (zext<64>(extract<7:0>(v11109)) & 0x3f))
  t283 = (v11125 ^ v11103)
  t284 = (v11132 * v11094)
  t285 = concat(extract<63:8>(v11085), (((v11090 == 1) ? 0x1 : 0x0) & (((~(v10156) & ~(v10160)) == 1) ? 0x1 : 0x0)))
  t286 = (v11139 ^ v10885)
  t287 = concat(0x0, ((v11165 == 1) ? 0x1 : 0x0))
  t288 = zext<?>(v11172)
  t289 = zext<?>(v11175)
  t290 = zext<?>(v11195)
  t291 = zext<?>(v11210)
  t292 = (v11224 | v11211)
  t293 = (v11226 | v10473)
  t294 = (v11244 | v11253)
  t295 = (v11271 | v11055)
  t296 = (v11296 * v11278)
  t297 = (v11302 + v11298)
  t298 = concat(extract<63:8>(v11456), 0x1)
  t299 = (v11726 * v11734)
  t300 = zext<?>(v11762)
  t301 = zext<?>(v11783)
  t302 = zext<?>(v11797)
  t303 = zext<?>(v11805)
  t304 = zext<?>(v11813)
  t305 = zext<?>(v11821)
  t306 = zext<?>(v11824)
  t307 = concat(0x0, extract<15:0>(v11824))
  t308 = zext<?>(v11878)
  t309 = zext<?>(v11887)
  t310 = zext<?>(v11895)
  t311 = (v11903 ^ v11905)
  t312 = (v11914 ^ v11905)
  t313 = (v11916 - v11907)
  t314 = (v11931 + v11923)
  t315 = (v11933 * v11734)
  t316 = (v11959 ^ v11905)
  t317 = (v11970 - v11961)
  t318 = (v11986 + v11978)
  t319 = (v12002 + v11907)
  t320 = (v11961 - v12004)
  t321 = (v12020 + v12012)
  t322 = (v12022 + v11998)
  t323 = (v12030 * v9817)
  t324 = (v12042 - v12004)
  t325 = (v12044 - v11376)
  t326 = (v12052 - v12038)
  t327 = (v12070 + v12068)
  t328 = (v12072 * v10162)
  t329 = (v12004 + v11376)
  t330 = (v12084 + v12038)
  t331 = (v12092 + v12080)
  t332 = (v12143 ^ v11905)
  t333 = (v12518 + v12145)
  t334 = (v12528 - v12520)
  t335 = (v12538 + v12530)
  t336 = (v12540 * v9796)
  t337 = (v12552 ^ v9609)
  t338 = (v12554 - v12145)
  t339 = (v12561 - v12548)
  t340 = (v12577 + v12569)
  t341 = (v12579 * v9817)
  t342 = (v12548 + v12520)
  t343 = (v12599 + v12591)
  t344 = (v12601 + v12587)
  t345 = (v13080 * v13088)
  t346 = (v13102 - v13094)
  t347 = (v13112 + v13104)
  t348 = (v13207 - v13128)
  t349 = (v13209 * v13217)
  t350 = (v13189 - v13128)
  t351 = (v13223 - v13219)
  t352 = (v13241 ^ v13239)
  t353 = (v13243 * v13239)
  t354 = (v13254 >> 0x3c)
  t355 = (v13263 >> 0x20)
  t356 = (v13265 >> (zext<64>(extract<7:0>(v13256)) & 0x3f))
  t357 = (v13279 + v13231)
  t358 = (v13272 ^ v13250)
  t359 = (v13289 * v13239)
  t360 = (v13296 ^ v10885)
  t361 = (v13281 * v13307)
  t362 = (v13219 + v13309)
  t363 = (v13313 + v13128)
  t364 = (v13300 - v13128)
  t365 = (v13323 - v13219)
  t366 = (v13331 - v13309)
  t367 = (v13347 - v13315)
  t368 = (v13349 * v13357)
  t369 = (v13339 - v13359)
  t370 = (v13371 + v13363)
  t371 = (v13315 + v11335)
  t372 = (v13381 + v13359)
  t373 = (v13397 + v13389)
  t374 = (v13373 * v13407)
  t375 = (v13399 + v13409)
  t376 = zext<?>(v13432)
  t377 = (v13435 - v13433)
  t378 = -(v13451)
  t379 = (v13463 * v13088)
  t380 = (v13437 - v13475)
  t381 = (v13451 + v13471)
  t382 = (v13493 - v13471)
  t383 = (v13407 | v13357)
  t384 = (v13549 * v13217)
  t385 = (v13541 + v13565)
  t386 = (v13577 - v13565)
  t387 = (v13587 | v13307)
  t388 = (v13579 * v13589)
  t389 = (v13607 + v13569)
  t390 = (v13999 + v13991)
  t391 = (v14017 + v11335)
  t392 = (v14019 + v13056)
  t393 = (v14047 * v14055)
  t394 = -(v14057)
  t395 = (v14080 + v14072)
  t396 = (v14112 * v14105)
  t397 = (v13983 + v14114)
  t398 = (v14009 - v14114)
  t399 = (v14001 - v14114)
  t400 = (v14126 * v11196)
  t401 = (v14118 + v14144)
  t402 = (v14142 - v14144)
  t403 = (v14156 * v13589)
  t404 = (v14164 + v14148)
  t405 = (v14187 ^ v14189)
  t406 = (v14198 - v14191)
  t407 = (v14208 + v14200)
  t408 = (v14252 * v14210)
  t409 = (v14263 + v14191)
  t410 = (v14265 + v14259)
  t411 = (v14336 * v14055)
  t412 = (v14348 | v11226)
  t413 = -(v14344)
  t414 = (v14350 | v14392)
  t415 = (v14384 * v14394)
  t416 = (v14401 + v14376)
  t417 = (v14424 ^ v14189)
  t418 = zext<?>(v14433)
  t419 = concat(extract<63:8>(v14434), ~(extract<7:0>(v14189)))
  t420 = concat(extract<63:8>(v14434), (~(extract<7:0>(v14189)) | ((v11949 == 1) ? 0x1 : 0x0)))
  t421 = zext<?>(v14458)
  t422 = zext<?>(v14461)
  t423 = (v14462 | v14392)
  t424 = (v14469 * v14449)
  t425 = -(v14476)
  t426 = (v14498 * v14506)
  t427 = (v14508 + v14490)
  t428 = (v14105 * v14625)
  t429 = (v14633 - v14641)
  t430 = (v14653 + v14645)
  t431 = (v14625 - v14641)
  t432 = (v14655 * v14679)
  t433 = (v14663 + v14681)
  t434 = (v14671 - v14681)
  t435 = (v14693 * v13589)
  t436 = (v14701 + v14685)
  t437 = (v14726 + v14724)
  t438 = (v14746 + v14744)
  t439 = (v14748 * v14392)
  t440 = (v14758 + v14766)
  t441 = (v14815 + v14724)
  t442 = (v14817 + v12866)
  t443 = (v14854 + v14846)
  t444 = (v14856 * v14679)
  t445 = (v14846 - v14864)
  t446 = (v14876 + v14868)
  t447 = (v14878 * v14392)
  t448 = (v14868 - v14886)
  t449 = (v14898 + v14890)
  t450 = (v14900 * v14506)
  t451 = (v14912 + v14057)
  t452 = (v14928 + v14864)
  t453 = (v14936 + v14886)
  t454 = (v14944 + v14908)
  t455 = (v14960 + v14952)
  t456 = (v14962 + v13413)
  t457 = extract<63:56>(v2048)
  t458 = extract<55:48>(v2048)
  t459 = extract<47:40>(v2048)
  t460 = extract<39:32>(v2048)
  t461 = extract<31:24>(v2048)
  t462 = extract<23:16>(v2048)
  t463 = extract<15:8>(v2048)
  t464 = extract<63:56>(v2050)
  t465 = extract<55:48>(v2050)
  t466 = extract<47:40>(v2050)
  t467 = extract<39:32>(v2050)
  t468 = extract<31:24>(v2050)
  t469 = extract<23:16>(v2050)
  t470 = extract<15:8>(v2050)
  t471 = extract<63:56>(v2054)
  t472 = extract<55:48>(v2054)
  t473 = extract<47:40>(v2054)
  t474 = extract<39:32>(v2054)
  t475 = extract<31:24>(v2054)
  t476 = extract<23:16>(v2054)
  t477 = extract<15:8>(v2054)
  t478 = extract<63:56>(v2058)
  t479 = extract<55:48>(v2058)
  t480 = extract<47:40>(v2058)
  t481 = extract<39:32>(v2058)
  t482 = extract<31:24>(v2058)
  t483 = extract<23:16>(v2058)
  t484 = extract<15:8>(v2058)
  t485 = extract<63:56>(v2056)
  t486 = extract<55:48>(v2056)
  t487 = extract<47:40>(v2056)
  t488 = extract<39:32>(v2056)
  t489 = extract<31:24>(v2056)
  t490 = extract<23:16>(v2056)
  t491 = extract<15:8>(v2056)
  t492 = extract<63:56>(v2051)
  t493 = extract<55:48>(v2051)
  t494 = extract<47:40>(v2051)
  t495 = extract<39:32>(v2051)
  t496 = extract<31:24>(v2051)
  t497 = extract<23:16>(v2051)
  t498 = extract<15:8>(v2051)
  t499 = extract<63:56>(v2053)
  t500 = extract<55:48>(v2053)
  t501 = extract<47:40>(v2053)
  t502 = extract<39:32>(v2053)
  t503 = extract<31:24>(v2053)
  t504 = extract<23:16>(v2053)
  t505 = extract<15:8>(v2053)
  t506 = extract<63:56>(v2055)
  t507 = extract<55:48>(v2055)
  t508 = extract<47:40>(v2055)
  t509 = extract<39:32>(v2055)
  t510 = extract<31:24>(v2055)
  t511 = extract<23:16>(v2055)
  t512 = extract<15:8>(v2055)
  t513 = extract<63:56>(v2057)
  t514 = extract<55:48>(v2057)
  t515 = extract<47:40>(v2057)
  t516 = extract<39:32>(v2057)
  t517 = extract<31:24>(v2057)
  t518 = extract<23:16>(v2057)
  t519 = extract<15:8>(v2057)
  t520 = extract<63:56>(v2403)
  t521 = extract<55:48>(v2403)
  t522 = extract<47:40>(v2403)
  t523 = extract<39:32>(v2403)
  t524 = extract<31:24>(v2403)
  t525 = extract<23:16>(v2403)
  t526 = extract<15:8>(v2403)
  t527 = extract<63:56>(v2059)
  t528 = extract<55:48>(v2059)
  t529 = extract<47:40>(v2059)
  t530 = extract<39:32>(v2059)
  t531 = extract<31:24>(v2059)
  t532 = extract<23:16>(v2059)
  t533 = extract<15:8>(v2059)
  t534 = extract<63:56>(v2049)
  t535 = extract<55:48>(v2049)
  t536 = extract<47:40>(v2049)
  t537 = extract<39:32>(v2049)
  t538 = extract<31:24>(v2049)
  t539 = extract<23:16>(v2049)
  t540 = extract<15:8>(v2049)
  t541 = (v3479 - v3486)
  t542 = extract<63:56>(v3697)
  t543 = extract<55:48>(v3697)
  t544 = extract<47:40>(v3697)
  t545 = extract<39:32>(v3697)
  t546 = extract<31:24>(v3697)
  t547 = extract<23:16>(v3697)
  t548 = extract<15:8>(v3697)
  t549 = extract<63:56>(v3831)
  t550 = extract<55:48>(v3831)
  t551 = extract<47:40>(v3831)
  t552 = extract<39:32>(v3831)
  t553 = extract<31:24>(v3831)
  t554 = extract<23:16>(v3831)
  t555 = extract<15:8>(v3831)
  t556 = extract<63:56>(v3866)
  t557 = extract<55:48>(v3866)
  t558 = extract<47:40>(v3866)
  t559 = extract<39:32>(v3866)
  t560 = extract<31:24>(v3866)
  t561 = extract<23:16>(v3866)
  t562 = extract<15:8>(v3866)
  t563 = extract<63:56>(v4022)
  t564 = extract<55:48>(v4022)
  t565 = extract<47:40>(v4022)
  t566 = extract<39:32>(v4022)
  t567 = extract<31:24>(v4022)
  t568 = extract<23:16>(v4022)
  t569 = extract<15:8>(v4022)
  t570 = extract<63:56>(v4367)
  t571 = extract<55:48>(v4367)
  t572 = extract<47:40>(v4367)
  t573 = extract<39:32>(v4367)
  t574 = extract<31:24>(v4367)
  t575 = extract<23:16>(v4367)
  t576 = extract<15:8>(v4367)
  t577 = extract<63:56>(v4393)
  t578 = extract<55:48>(v4393)
  t579 = extract<47:40>(v4393)
  t580 = extract<39:32>(v4393)
  t581 = extract<31:24>(v4393)
  t582 = extract<23:16>(v4393)
  t583 = extract<15:8>(v4393)
  t584 = extract<63:56>(v4406)
  t585 = extract<55:48>(v4406)
  t586 = extract<47:40>(v4406)
  t587 = extract<39:32>(v4406)
  t588 = extract<31:24>(v4406)
  t589 = extract<23:16>(v4406)
  t590 = extract<15:8>(v4406)
  t591 = extract<63:56>(v4432)
  t592 = extract<55:48>(v4432)
  t593 = extract<47:40>(v4432)
  t594 = extract<39:32>(v4432)
  t595 = extract<31:24>(v4432)
  t596 = extract<23:16>(v4432)
  t597 = extract<15:8>(v4432)
  t598 = extract<63:56>(v4445)
  t599 = extract<55:48>(v4445)
  t600 = extract<47:40>(v4445)
  t601 = extract<39:32>(v4445)
  t602 = extract<31:24>(v4445)
  t603 = extract<23:16>(v4445)
  t604 = extract<15:8>(v4445)
  t605 = extract<63:56>(v4458)
  t606 = extract<55:48>(v4458)
  t607 = extract<47:40>(v4458)
  t608 = extract<39:32>(v4458)
  t609 = extract<31:24>(v4458)
  t610 = extract<23:16>(v4458)
  t611 = extract<15:8>(v4458)
  t612 = extract<63:56>(v4486)
  t613 = extract<55:48>(v4486)
  t614 = extract<47:40>(v4486)
  t615 = extract<39:32>(v4486)
  t616 = extract<31:24>(v4486)
  t617 = extract<23:16>(v4486)
  t618 = extract<15:8>(v4486)
  t619 = extract<63:56>(v4499)
  t620 = extract<55:48>(v4499)
  t621 = extract<47:40>(v4499)
  t622 = extract<39:32>(v4499)
  t623 = extract<31:24>(v4499)
  t624 = extract<23:16>(v4499)
  t625 = extract<15:8>(v4499)
  t626 = extract<63:56>(v4484)
  t627 = extract<55:48>(v4484)
  t628 = extract<47:40>(v4484)
  t629 = extract<39:32>(v4484)
  t630 = extract<31:24>(v4484)
  t631 = extract<23:16>(v4484)
  t632 = extract<15:8>(v4484)
  t633 = (v5551 - v5558)
  t634 = (extract<31:0>(v5570) & extract<31:0>(v5498))
  t635 = extract<63:56>(v5573)
  t636 = extract<55:48>(v5573)
  t637 = extract<47:40>(v5573)
  t638 = extract<39:32>(v5573)
  t639 = extract<31:24>(v5572)
  t640 = extract<23:16>(v5572)
  t641 = extract<15:8>(v5572)
  t642 = (v6826 - v6833)
  t643 = extract<63:56>(v6921)
  t644 = extract<55:48>(v6921)
  t645 = extract<47:40>(v6921)
  t646 = extract<39:32>(v6921)
  t647 = extract<31:24>(v6921)
  t648 = extract<23:16>(v6921)
  t649 = extract<15:8>(v6921)
  t650 = extract<63:56>(v7013)
  t651 = extract<55:48>(v7013)
  t652 = extract<47:40>(v7013)
  t653 = extract<39:32>(v7013)
  t654 = extract<31:24>(v7013)
  t655 = extract<23:16>(v7013)
  t656 = extract<15:8>(v7013)
  t657 = extract<31:0>(v7036)
  t658 = (v7038 & 0x3f22609)
  t659 = (v7041 + v7041)
  t660 = extract<31:0>((v7036 + v7034))
  t661 = (v7058 & 0xfffffff)
  t662 = -(v7049)
  t663 = (v7071 + extract<31:0>(v7036))
  t664 = (v7080 + 0x3f22609)
  t665 = (v7089 & 0xfffffff)
  t666 = (extract<31:0>(v7119) & 0xaf15b7a)
  t667 = (v7063 - 0x3f22609)
  t668 = (v7098 - v7063)
  t669 = (extract<31:0>(v7108) + extract<31:0>(v7149))
  t670 = extract<31:0>((v7169 + v7177))
  t671 = (v7179 & 0xfffffff)
  t672 = (v7179 - v7126)
  t673 = (v7192 - extract<31:0>(v7166))
  t674 = (0xfffffff & v7201)
  t675 = (v7184 - 0xd78adbd)
  t676 = (v7168 & 0xfffffff)
  t677 = (v7210 - v7184)
  t678 = (v7126 | extract<31:0>(v7166))
  t679 = -(v7300)
  t680 = (v7308 & 0xfffffff)
  t681 = (((((((v7143 == 1) ? 0x1 : 0x0) & ((v7272 == 1) ? 0x1 : 0x0)) | ((v7259 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7236)) - ((((((~(v7160) & ~(v7164)) == 1) ? 0x1 : 0x0) & ((v7322 == 1) ? 0x1 : 0x0)) | (((~(v7292) & ~(v7296)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7243) & 0xcb))) + 0x65)
  t682 = zext<?>(v7381)
  t683 = extract<63:56>(v7021)
  t684 = extract<55:48>(v7021)
  t685 = extract<47:40>(v7021)
  t686 = extract<39:32>(v7021)
  t687 = extract<31:24>(v7021)
  t688 = extract<23:16>(v7021)
  t689 = extract<15:8>(v7021)
  t690 = extract<63:56>(v7534)
  t691 = extract<55:48>(v7534)
  t692 = extract<47:40>(v7534)
  t693 = extract<39:32>(v7534)
  t694 = extract<31:24>(v7534)
  t695 = extract<23:16>(v7534)
  t696 = extract<15:8>(v7534)
  t697 = extract<63:56>(v8363)
  t698 = extract<55:48>(v8363)
  t699 = extract<47:40>(v8363)
  t700 = extract<39:32>(v8363)
  t701 = extract<31:24>(v8363)
  t702 = extract<23:16>(v8363)
  t703 = extract<15:8>(v8363)
  t704 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v8372, v8373, v8374, v8375, v8376, v8377, v8378, v8379)
  t705 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t706 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t707 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t708 = concat(v7602, v7603, v7604, v7605, v7606, v7607, v7608, v7609, v7591, v7592, v7593, v7594, v7595, v7596, v7597, v7598)
  t709 = extract<63:56>(v9525)
  t710 = extract<55:48>(v9525)
  t711 = extract<47:40>(v9525)
  t712 = extract<39:32>(v9525)
  t713 = extract<31:24>(v9525)
  t714 = extract<23:16>(v9525)
  t715 = extract<15:8>(v9525)
  t716 = extract<63:56>(v9546)
  t717 = extract<55:48>(v9546)
  t718 = extract<47:40>(v9546)
  t719 = extract<39:32>(v9546)
  t720 = extract<31:24>(v9546)
  t721 = extract<23:16>(v9546)
  t722 = extract<15:8>(v9546)
  t723 = extract<63:56>(v8686)
  t724 = extract<55:48>(v8686)
  t725 = extract<47:40>(v8686)
  t726 = extract<39:32>(v8686)
  t727 = extract<31:24>(v8686)
  t728 = extract<23:16>(v8686)
  t729 = extract<15:8>(v8686)
  t730 = (v9609 - v9752)
  t731 = extract<63:56>(v9781)
  t732 = extract<55:48>(v9781)
  t733 = extract<47:40>(v9781)
  t734 = extract<39:32>(v9781)
  t735 = extract<31:24>(v9781)
  t736 = extract<23:16>(v9781)
  t737 = extract<15:8>(v9781)
  t738 = (v9609 - v9798)
  t739 = (v9609 - v10145)
  t740 = extract<31:0>(v9609)
  t741 = (v10456 & extract<31:0>(v10459))
  t742 = extract<63:56>(v10473)
  t743 = extract<55:48>(v10473)
  t744 = extract<47:40>(v10473)
  t745 = extract<39:32>(v10473)
  t746 = extract<31:24>(v10472)
  t747 = extract<23:16>(v10472)
  t748 = extract<15:8>(v10472)
  t749 = extract<31:0>(v10797)
  t750 = extract<63:56>(v9609)
  t751 = extract<55:48>(v9609)
  t752 = extract<47:40>(v9609)
  t753 = extract<39:32>(v9609)
  t754 = extract<31:24>(v9609)
  t755 = extract<23:16>(v9609)
  t756 = extract<15:8>(v9609)
  t757 = extract<63:56>(v10836)
  t758 = extract<55:48>(v10836)
  t759 = extract<47:40>(v10836)
  t760 = extract<39:32>(v10836)
  t761 = extract<31:24>(v10836)
  t762 = extract<23:16>(v10836)
  t763 = extract<15:8>(v10836)
  t764 = extract<63:56>(v10885)
  t765 = extract<55:48>(v10885)
  t766 = extract<47:40>(v10885)
  t767 = extract<39:32>(v10885)
  t768 = extract<31:24>(v10885)
  t769 = extract<23:16>(v10885)
  t770 = extract<15:8>(v10885)
  t771 = (0x1 & extract<31:0>(v10797))
  t772 = extract<63:56>(v11055)
  t773 = extract<55:48>(v11055)
  t774 = extract<47:40>(v11055)
  t775 = extract<39:32>(v11055)
  t776 = extract<31:24>(v11054)
  t777 = extract<23:16>(v11054)
  t778 = extract<15:8>(v11054)
  t779 = extract<31:0>(v11073)
  t780 = (v11150 - v11157)
  t781 = (((v11090 == 1) ? 0x1 : 0x0) & (((~(v10156) & ~(v10160)) == 1) ? 0x1 : 0x0))
  t782 = zext<?>(v11171)
  t783 = (extract<31:0>(v11169) & v11172)
  t784 = extract<63:56>(v11176)
  t785 = extract<55:48>(v11176)
  t786 = extract<47:40>(v11176)
  t787 = extract<39:32>(v11176)
  t788 = extract<31:24>(v11175)
  t789 = extract<23:16>(v11175)
  t790 = extract<15:8>(v11175)
  t791 = ((((~(v9809) & ~(v9813)) == 1) ? 0x1 : 0x0) & extract<7:0>(v9609))
  t792 = zext<?>(v11194)
  t793 = extract<63:56>(v11196)
  t794 = extract<55:48>(v11196)
  t795 = extract<47:40>(v11196)
  t796 = extract<39:32>(v11196)
  t797 = extract<31:24>(v11195)
  t798 = extract<23:16>(v11195)
  t799 = extract<15:8>(v11195)
  t800 = ((((~(v10156) & ~(v10160)) == 1) ? 0x1 : 0x0) & extract<7:0>(v9609))
  t801 = zext<?>(v11209)
  t802 = extract<63:56>(v11211)
  t803 = extract<55:48>(v11211)
  t804 = extract<47:40>(v11211)
  t805 = extract<39:32>(v11211)
  t806 = extract<31:24>(v11210)
  t807 = extract<23:16>(v11210)
  t808 = extract<15:8>(v11210)
  t809 = extract<63:56>(v11226)
  t810 = extract<55:48>(v11226)
  t811 = extract<47:40>(v11226)
  t812 = extract<39:32>(v11226)
  t813 = extract<31:24>(v11226)
  t814 = extract<23:16>(v11226)
  t815 = extract<15:8>(v11226)
  t816 = extract<63:56>(v11253)
  t817 = extract<55:48>(v11253)
  t818 = extract<47:40>(v11253)
  t819 = extract<39:32>(v11253)
  t820 = extract<63:56>(v11278)
  t821 = extract<55:48>(v11278)
  t822 = extract<47:40>(v11278)
  t823 = extract<39:32>(v11278)
  t824 = extract<31:24>(v11278)
  t825 = extract<23:16>(v11278)
  t826 = extract<15:8>(v11278)
  t827 = extract<63:56>(v11335)
  t828 = extract<55:48>(v11335)
  t829 = extract<47:40>(v11335)
  t830 = extract<39:32>(v11335)
  t831 = extract<31:24>(v11335)
  t832 = extract<23:16>(v11335)
  t833 = extract<15:8>(v11335)
  t834 = extract<63:56>(v11348)
  t835 = extract<55:48>(v11348)
  t836 = extract<47:40>(v11348)
  t837 = extract<39:32>(v11348)
  t838 = extract<31:24>(v11348)
  t839 = extract<23:16>(v11348)
  t840 = extract<15:8>(v11348)
  t841 = extract<63:56>(v11391)
  t842 = extract<55:48>(v11391)
  t843 = extract<47:40>(v11391)
  t844 = extract<39:32>(v11391)
  t845 = extract<31:24>(v11391)
  t846 = extract<23:16>(v11391)
  t847 = extract<15:8>(v11391)
  t848 = extract<63:56>(v11417)
  t849 = extract<55:48>(v11417)
  t850 = extract<47:40>(v11417)
  t851 = extract<39:32>(v11417)
  t852 = extract<31:24>(v11417)
  t853 = extract<23:16>(v11417)
  t854 = extract<15:8>(v11417)
  t855 = extract<63:56>(v11736)
  t856 = extract<55:48>(v11736)
  t857 = extract<47:40>(v11736)
  t858 = extract<39:32>(v11736)
  t859 = extract<31:24>(v11736)
  t860 = extract<23:16>(v11736)
  t861 = extract<15:8>(v11736)
  t862 = extract<31:0>(v11361)
  t863 = extract<63:56>(v11361)
  t864 = extract<55:48>(v11361)
  t865 = extract<47:40>(v11361)
  t866 = extract<39:32>(v11361)
  t867 = extract<31:24>(v11361)
  t868 = extract<23:16>(v11361)
  t869 = extract<15:8>(v11361)
  t870 = (v11783 & 0x7ffff)
  t871 = (v11762 & 0x7ffff)
  t872 = (v11821 >> 0x13)
  t873 = extract<31:0>(v11870)
  t874 = (v11878 << 0x13)
  t875 = (v11887 | v11813)
  t876 = (v11905 - v11945)
  t877 = extract<63:56>(v12100)
  t878 = extract<55:48>(v12100)
  t879 = extract<47:40>(v12100)
  t880 = extract<39:32>(v12100)
  t881 = extract<31:24>(v12100)
  t882 = extract<23:16>(v12100)
  t883 = extract<15:8>(v12100)
  t884 = extract<63:56>(v12609)
  t885 = extract<55:48>(v12609)
  t886 = extract<47:40>(v12609)
  t887 = extract<39:32>(v12609)
  t888 = extract<31:24>(v12609)
  t889 = extract<23:16>(v12609)
  t890 = extract<15:8>(v12609)
  t891 = extract<31:24>(v11895)
  t892 = extract<23:16>(v11895)
  t893 = extract<15:8>(v11895)
  t894 = extract<63:56>(v13413)
  t895 = extract<55:48>(v13413)
  t896 = extract<47:40>(v13413)
  t897 = extract<39:32>(v13413)
  t898 = extract<31:24>(v13413)
  t899 = extract<23:16>(v13413)
  t900 = extract<15:8>(v13413)
  t901 = extract<31:0>(v11391)
  t902 = extract<63:56>(v13517)
  t903 = extract<55:48>(v13517)
  t904 = extract<47:40>(v13517)
  t905 = extract<39:32>(v13517)
  t906 = extract<31:24>(v13517)
  t907 = extract<23:16>(v13517)
  t908 = extract<15:8>(v13517)
  t909 = extract<63:56>(v13589)
  t910 = extract<55:48>(v13589)
  t911 = extract<47:40>(v13589)
  t912 = extract<39:32>(v13589)
  t913 = extract<31:24>(v13589)
  t914 = extract<23:16>(v13589)
  t915 = extract<15:8>(v13589)
  t916 = extract<63:56>(v13829)
  t917 = extract<55:48>(v13829)
  t918 = extract<47:40>(v13829)
  t919 = extract<39:32>(v13829)
  t920 = extract<31:24>(v13829)
  t921 = extract<23:16>(v13829)
  t922 = extract<15:8>(v13829)
  t923 = extract<63:56>(v13890)
  t924 = extract<55:48>(v13890)
  t925 = extract<47:40>(v13890)
  t926 = extract<39:32>(v13890)
  t927 = extract<31:24>(v13890)
  t928 = extract<23:16>(v13890)
  t929 = extract<15:8>(v13890)
  t930 = extract<63:56>(v13611)
  t931 = extract<55:48>(v13611)
  t932 = extract<47:40>(v13611)
  t933 = extract<39:32>(v13611)
  t934 = extract<31:24>(v13611)
  t935 = extract<23:16>(v13611)
  t936 = extract<15:8>(v13611)
  t937 = extract<63:56>(v14057)
  t938 = extract<55:48>(v14057)
  t939 = extract<47:40>(v14057)
  t940 = extract<39:32>(v14057)
  t941 = extract<31:24>(v14057)
  t942 = extract<23:16>(v14057)
  t943 = extract<15:8>(v14057)
  t944 = extract<63:56>(v14168)
  t945 = extract<55:48>(v14168)
  t946 = extract<47:40>(v14168)
  t947 = extract<39:32>(v14168)
  t948 = extract<31:24>(v14168)
  t949 = extract<23:16>(v14168)
  t950 = extract<15:8>(v14168)
  t951 = extract<63:56>(v14273)
  t952 = extract<55:48>(v14273)
  t953 = extract<47:40>(v14273)
  t954 = extract<39:32>(v14273)
  t955 = extract<31:24>(v14273)
  t956 = extract<23:16>(v14273)
  t957 = extract<15:8>(v14273)
  t958 = extract<63:56>(v14405)
  t959 = extract<55:48>(v14405)
  t960 = extract<47:40>(v14405)
  t961 = extract<39:32>(v14405)
  t962 = extract<31:24>(v14405)
  t963 = extract<23:16>(v14405)
  t964 = extract<15:8>(v14405)
  t965 = extract<31:0>(v14189)
  t966 = (~(extract<7:0>(v14189)) | ((v11949 == 1) ? 0x1 : 0x0))
  t967 = zext<?>(v14457)
  t968 = (v14458 & 0x1)
  t969 = extract<63:56>(v14512)
  t970 = extract<55:48>(v14512)
  t971 = extract<47:40>(v14512)
  t972 = extract<39:32>(v14512)
  t973 = extract<31:24>(v14512)
  t974 = extract<23:16>(v14512)
  t975 = extract<15:8>(v14512)
  t976 = extract<63:56>(v14705)
  t977 = extract<55:48>(v14705)
  t978 = extract<47:40>(v14705)
  t979 = extract<39:32>(v14705)
  t980 = extract<31:24>(v14705)
  t981 = extract<23:16>(v14705)
  t982 = extract<15:8>(v14705)
  t983 = extract<63:56>(v14770)
  t984 = extract<55:48>(v14770)
  t985 = extract<47:40>(v14770)
  t986 = extract<39:32>(v14770)
  t987 = extract<31:24>(v14770)
  t988 = extract<23:16>(v14770)
  t989 = extract<15:8>(v14770)
  t990 = extract<63:56>(v14825)
  t991 = extract<55:48>(v14825)
  t992 = extract<47:40>(v14825)
  t993 = extract<39:32>(v14825)
  t994 = extract<31:24>(v14825)
  t995 = extract<23:16>(v14825)
  t996 = extract<15:8>(v14825)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417a617a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1414d4a6e: mov r8, rdx
    r8 = v2790;

    // 0x1414d4a78: mov rcx, r8
    rcx = v2803;

    // 0x1414d4a7f: mov rsi, r8
    rsi = v2803;

    // 0x1414d4a89: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1414d4a9f: mov r8, rdx
    r8 = v2790;

    // 0x1414d4aa9: mov rcx, r8
    rcx = v2856;

    // 0x1414d4ab0: mov r9, r8
    r9 = v2856;

    // 0x1414d4adb: mov r9, rdx
    r9 = v2790;

    // 0x1414d4ae5: mov rcx, r9
    rcx = v2924;

    // 0x1414d4aec: mov r10, r9
    r10 = v2924;

    // 0x1414d4b14: mov r11, rdx
    r11 = v2790;

    // 0x1414d4b1e: mov rcx, r11
    rcx = v2984;

    // 0x1414d4b25: mov rbx, r11
    rbx = v2984;

    // 0x1414d4b62: mov rcx, rdx
    rcx = v3072;

    // 0x1414d4b69: mov r10, rdx
    r10 = v3072;

    // 0x1414d4b73: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1414d4ba0: mov rbx, qword ptr [r12]
    rbx = v2710;

    // 0x1414d4ba4: add rbx, r8
    rbx = v3151;

    // 0x1414d4be6: mov rsi, rax
    rsi = v2832;

    // 0x1414d4be9: mov r13, rax
    r13 = v2832;

    // 0x1414d4bec: xor r13, r15
    r13 = t1;

    // 0x1414d4bef: imul r13, r15
    r13 = t2;

    // 0x1414d4bf3: mov rcx, r13
    rcx = v3218;

    // 0x1414d4bf6: shr rcx, 0x3c
    rcx = t3;

    // 0x1414d4bfa: mov r14, r13
    r14 = v3218;

    // 0x1414d4bfd: shr r14, 0x20
    r14 = t4;

    // 0x1414d4c01: shr r14, cl
    r14 = t5;

    // 0x1414d4c04: sub r10, r8
    r10 = v3203;

    // 0x1414d4c07: xor r14, r13
    r14 = t6;

    // 0x1414d4c0a: imul r14, r15
    r14 = t7;

    // 0x1414d4c18: mov rbp, rax
    rbp = v2832;

    // 0x1414d4c1b: xor rbp, r13
    rbp = t8;

    // 0x1414d4c1e: imul rbp, r13
    rbp = t9;

    // 0x1414d4c22: mov rcx, rbp
    rcx = v3277;

    // 0x1414d4c25: shr rcx, 0x3c
    rcx = t10;

    // 0x1414d4c29: mov r15, rbp
    r15 = v3277;

    // 0x1414d4c2c: shr r15, 0x20
    r15 = t11;

    // 0x1414d4c30: shr r15, cl
    r15 = t12;

    // 0x1414d4c33: xor r15, rbp
    r15 = t13;

    // 0x1414d4c36: imul r15, r13
    r15 = t14;

    // 0x1414d4c3a: xor r14, r15
    r14 = t15;

    // 0x1414d4c47: xor r13, r14
    r13 = t16;

    // 0x1414d4c54: xor rax, r14
    rax = t17;

    // 0x1414d4c57: imul rax, r14
    rax = t18;

    // 0x1414d4c5b: mov rcx, rax
    rcx = v3342;

    // 0x1414d4c5e: shr rcx, 0x3c
    rcx = t19;

    // 0x1414d4c62: mov rbp, rax
    rbp = v3342;

    // 0x1414d4c65: shr rbp, 0x20
    rbp = t20;

    // 0x1414d4c69: shr rbp, cl
    rbp = t21;

    // 0x1414d4c77: xor rbp, rax
    rbp = t22;

    // 0x1414d4c7a: imul rbp, r14
    rbp = t23;

    // 0x1414d4c7e: xor rbp, r15
    rbp = t24;

    // 0x1414d4c8b: xor rax, rbp
    rax = t25;

    // 0x1414d4c8e: or rax, r13
    rax = t26;

    // 0x1414d4c91: sete al
    rax = t27;

    // 0x1414d4ca1: mov r14, rsi
    r14 = v3207;

    // 0x1414d4ca4: xor r14, rax
    r14 = t28;

    // 0x1414d4ca7: imul r14, rax
    r14 = t29;

    // 0x1414d4cab: mov rcx, r14
    rcx = v3437;

    // 0x1414d4cae: shr rcx, 0x3c
    rcx = t30;

    // 0x1414d4cb2: mov rbp, r14
    rbp = v3437;

    // 0x1414d4cb5: shr rbp, 0x20
    rbp = t31;

    // 0x1414d4cb9: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1414d4cc1: shr rbp, cl
    rbp = t32;

    // 0x1414d4cc4: xor rbp, r14
    rbp = t33;

    // 0x1414d4cc7: imul rbp, rax
    rbp = t34;

    // 0x1414d4ccb: xor rbp, r15
    rbp = t35;

    // 0x1414d4cde: sete r14b
    r14 = t36;

    // 0x1414d4d05: mov r11, rsi
    r11 = v3207;

    // 0x1414d4d08: xor r11, rdx
    r11 = t37;

    // 0x1414d4d0b: imul r11, rdx
    r11 = t38;

    // 0x1414d4d0f: mov rcx, r11
    rcx = v3538;

    // 0x1414d4d12: shr rcx, 0x3c
    rcx = t39;

    // 0x1414d4d16: mov r9, r11
    r9 = v3538;

    // 0x1414d4d19: shr r9, 0x20
    r9 = t40;

    // 0x1414d4d1d: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x1414d4d25: shr r9, cl
    r9 = t41;

    // 0x1414d4d28: xor r9, r11
    r9 = t42;

    // 0x1414d4d2b: imul r9, rdx
    r9 = t43;

    // 0x1414d4d2f: xor r9, r15
    r9 = t44;

    // 0x1414d4d32: sub r9, r8
    r9 = v3580;

    // 0x1414d4d35: mov rcx, r9
    rcx = v3587;

    // 0x1414d4d38: sub rcx, r10
    rcx = v3595;

    // 0x1414d4d45: add rdx, rcx
    rdx = t45;

    // 0x1414d4d4c: mov r11, rbx
    r11 = v3153;

    // 0x1414d4d4f: add r10, rbx
    r10 = v3153;

    // 0x1414d4d5f: add r15, rdx
    r15 = v3631;

    // 0x1414d4d6f: or rcx, r14
    rcx = v3667;

    // 0x1414d4d7c: imul rax, rcx
    rax = v3681;

    // 0x1414d4d8d: imul rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1414d4dac: mov rdx, rdi
    rdx = v3196;

    // 0x1414d4dc1: add r10, rax
    r10 = v3714;

    // 0x1414d4de0: add rbx, rax
    rbx = v3740;

    // 0x1414d4de7: add rbx, r10
    rbx = v3730;

    // 0x1414d4dfc: imul rax, rsi
    rax = t46;

    // 0x1414d4e0a: add rdx, rax
    rdx = t47;

    // 0x1414d4e11: add rsi, rdx
    rsi = v3560;

    // 0x1414d4e14: sub rbp, rdx
    rbp = v3507;

    // 0x1414d4e28: add rax, rsi
    rax = v3801;

    // 0x1414d4e3d: imul rax, rcx
    rax = v3850;

    // 0x1414d4e4e: imul rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1414d4e69: sub rax, r8
    rax = v3881;

    // 0x1414d4e70: sub r9, rax
    r9 = v3587;

    // 0x1414d4e7d: add rcx, r9
    rcx = t48;

    // 0x1414d4e80: add rax, r11
    rax = v3619;

    // 0x1414d4e94: add rdx, rcx
    rdx = v3923;

    // 0x1414d4ec5: add rcx, rdi
    rcx = v3966;

    // 0x1414d4ecc: add rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1414d4ed4: add rax, rcx
    rax = v3980;

    // 0x1414d4eeb: pop rbp
    rbp = v2057;

    // 0x14006ca08: mov rbp, rsp
    rbp = v4027;

    // 0x14006ca12: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14006ca1a: mov r15, qword ptr [r12 + 0x198]
    r15 = v3935;

    // 0x14006ca4b: mov r8, rsi
    r8 = v4083;

    // 0x14006ca5e: mov r8, rdi
    r8 = v4103;

    // 0x14006ca61: imul r8, rax
    r8 = v4111;

    // 0x14006ca65: mov r11, rax
    r11 = v4079;

    // 0x14006caaf: imul rbx, rax
    rbx = v4181;

    // 0x14006cace: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x14006cae0: add r9, rdi
    r9 = v4250;

    // 0x14006cb24: imul rbx, rax
    rbx = v4313;

    // 0x14006cb2f: mov rdi, qword ptr [r12]
    rdi = v3639;

    // 0x14006cb37: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x14006cb4f: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x14006cb5b: mov rdi, qword ptr [r12 + 0x88]
    rdi = v3697;

    // 0x14006cb6a: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v3762;

    // 0x14006cb76: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x14006cb82: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x14006cb91: mov rdi, qword ptr [r12 + 0x120]
    rdi = v3831;

    // 0x14006cbaf: mov r14, qword ptr [r12 + 0x150]
    r14 = v2403;

    // 0x14006cbb7: mov rdi, qword ptr [r12 + 0x158]
    rdi = v3866;

    // 0x14006cbc3: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x14006cbed: mov rdi, rsi
    rdi = v4083;

    // 0x14006cc0f: add r8, r9
    r8 = v4569;

    // 0x14006cc31: mov r9, rsi
    r9 = v4083;

    // 0x14006cc4b: add r8, rbx
    r8 = v4633;

    // 0x14006cc70: mov r9, rsi
    r9 = v4083;

    // 0x14006cc8a: add r8, rbx
    r8 = v4697;

    // 0x14006ccaf: mov r9, rsi
    r9 = v4083;

    // 0x14006ccc9: add r8, rbx
    r8 = v4761;

    // 0x14006ccee: mov r9, rsi
    r9 = v4083;

    // 0x14006cd08: add r8, rbx
    r8 = v4825;

    // 0x14006cd2d: mov r9, rsi
    r9 = v4083;

    // 0x14006cd47: add r8, rbx
    r8 = v4889;

    // 0x14006cd83: add r8, r9
    r8 = v4951;

    // 0x14006cdc2: imul rdi, r11
    rdi = v5011;

    // 0x14006cdc6: mov r13, r11
    r13 = v4117;

    // 0x14006cdff: imul r8, rax
    r8 = v5052;

    // 0x14006ce72: mov rdi, r14
    rdi = v4484;

    // 0x14006ce75: xor rdi, rdx
    rdi = t49;

    // 0x14006ce78: imul rdi, rdx
    rdi = t50;

    // 0x14006ce7c: mov rcx, rdi
    rcx = v5231;

    // 0x14006ce7f: shr rcx, 0x3c
    rcx = t51;

    // 0x14006ce83: mov rsi, rdi
    rsi = v5231;

    // 0x14006ce86: shr rsi, 0x20
    rsi = t52;

    // 0x14006ce8a: shr rsi, cl
    rsi = t53;

    // 0x14006ce97: mov r9, r14
    r9 = v4484;

    // 0x14006ce9a: xor r9, r8
    r9 = t54;

    // 0x14006ce9d: imul r9, r8
    r9 = t55;

    // 0x14006cea1: mov rcx, r9
    rcx = v5271;

    // 0x14006cea4: shr rcx, 0x3c
    rcx = t56;

    // 0x14006cea8: mov rbx, r9
    rbx = v5271;

    // 0x14006ceab: shr rbx, 0x20
    rbx = t57;

    // 0x14006ceaf: shr rbx, cl
    rbx = t58;

    // 0x14006ceb2: xor rsi, rdi
    rsi = t59;

    // 0x14006ceb5: imul rsi, rdx
    rsi = t60;

    // 0x14006ceb9: xor rbx, r9
    rbx = t61;

    // 0x14006cebc: imul rbx, r8
    rbx = t62;

    // 0x14006cec0: xor rbx, rsi
    rbx = t63;

    // 0x14006cecd: add r11, rbx
    r11 = t64;

    // 0x14006ceda: mov r8, r14
    r8 = v4484;

    // 0x14006cedd: xor r8, rdi
    r8 = t65;

    // 0x14006cee0: imul r8, rdi
    r8 = t66;

    // 0x14006cee4: mov rcx, r8
    rcx = v5350;

    // 0x14006cee7: shr rcx, 0x3c
    rcx = t67;

    // 0x14006ceeb: mov r9, r8
    r9 = v5350;

    // 0x14006ceee: shr r9, 0x20
    r9 = t68;

    // 0x14006cef2: shr r9, cl
    r9 = t69;

    // 0x14006cef5: xor r9, r8
    r9 = t70;

    // 0x14006cef8: imul r9, rdi
    r9 = t71;

    // 0x14006cefc: xor r9, rsi
    r9 = t72;

    // 0x14006cf09: xor r8, r9
    r8 = t73;

    // 0x14006cf16: mov r9, r14
    r9 = v4484;

    // 0x14006cf20: xor r9, rdi
    r9 = t74;

    // 0x14006cf23: imul r9, rdi
    r9 = t75;

    // 0x14006cf27: mov rcx, r9
    rcx = v5428;

    // 0x14006cf2a: shr rcx, 0x3c
    rcx = t76;

    // 0x14006cf2e: mov rbx, r9
    rbx = v5428;

    // 0x14006cf31: shr rbx, 0x20
    rbx = t77;

    // 0x14006cf35: shr rbx, cl
    rbx = t78;

    // 0x14006cf38: xor rbx, r9
    rbx = t79;

    // 0x14006cf3b: imul rbx, rdi
    rbx = t80;

    // 0x14006cf3f: xor rbx, rsi
    rbx = t81;

    // 0x14006cf4c: xor rcx, rbx
    rcx = t82;

    // 0x14006cf51: or rcx, r8
    rcx = t83;

    // 0x14006cf54: sete dil
    rdi = t84;

    // 0x14006cf62: mov r9, r14
    r9 = v4484;

    // 0x14006cf65: xor r9, r8
    r9 = t85;

    // 0x14006cf68: imul r9, r8
    r9 = t86;

    // 0x14006cf6c: mov rcx, r9
    rcx = v5511;

    // 0x14006cf6f: shr rcx, 0x3c
    rcx = t87;

    // 0x14006cf73: mov rbx, r9
    rbx = v5511;

    // 0x14006cf76: shr rbx, 0x20
    rbx = t88;

    // 0x14006cf7a: shr rbx, cl
    rbx = t89;

    // 0x14006cf7d: xor rbx, r9
    rbx = t90;

    // 0x14006cf80: imul rbx, r8
    rbx = t91;

    // 0x14006cf84: xor rbx, rsi
    rbx = t92;

    // 0x14006cf99: sete cl
    rcx = t93;

    // 0x14006cf9c: and ecx, edi
    rcx = t94;

    // 0x14006cf9e: mov r10, rcx
    r10 = v5573;

    // 0x14006cfaf: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4419;

    // 0x14006cfb3: mov r9, rdx
    r9 = v5595;

    // 0x14006cfb6: xor r9, rdi
    r9 = v5593;

    // 0x14006cfbd: mov rcx, r9
    rcx = v5606;

    // 0x14006cfc4: mov r8, r9
    r8 = v5606;

    // 0x14006cfd8: mov r14, rdx
    r14 = v5595;

    // 0x14006cfdb: xor r14, rbx
    r14 = v5635;

    // 0x14006cfe2: mov rcx, r14
    rcx = v5646;

    // 0x14006cfe9: mov rsi, r14
    rsi = v5646;

    // 0x14006d01b: mov r9, rdx
    r9 = v5595;

    // 0x14006d01e: xor r9, r8
    r9 = v5713;

    // 0x14006d025: mov rcx, r9
    rcx = v5724;

    // 0x14006d02c: mov rbx, r9
    rbx = v5724;

    // 0x14006d057: mov rbx, rdx
    rbx = v5595;

    // 0x14006d05a: xor rbx, r9
    rbx = v5780;

    // 0x14006d061: mov rcx, rbx
    rcx = v5791;

    // 0x14006d068: mov r14, rbx
    r14 = v5791;

    // 0x14006d08c: imul r11, r10
    r11 = t95;

    // 0x14006d0ab: sub rdi, r11
    rdi = t96;

    // 0x14006d0ae: imul rdi, r9
    rdi = v5891;

    // 0x14006d0c0: mov r9, rcx
    r9 = v5914;

    // 0x14006d0d4: mov r8, rdx
    r8 = v5595;

    // 0x14006d0d7: xor r8, rax
    r8 = v5934;

    // 0x14006d0de: mov rcx, r8
    rcx = v5945;

    // 0x14006d0e5: mov rdx, r8
    rdx = v5945;

    // 0x14006d100: add rdi, r11
    rdi = t97;

    // 0x14006d103: mov rax, rdx
    rax = v5985;

    // 0x14006d106: sub rax, rdi
    rax = t98;

    // 0x14006d113: add r10, rax
    r10 = t99;

    // 0x14006d120: mov r8, qword ptr [rbp - 0x40]
    r8 = v4587;

    // 0x14006d124: mov rsi, r8
    rsi = v6033;

    // 0x14006d127: xor rsi, rax
    rsi = v6031;

    // 0x14006d12e: mov rcx, rsi
    rcx = v6044;

    // 0x14006d135: mov rdx, rsi
    rdx = v6044;

    // 0x14006d143: add r10, rdi
    r10 = v6003;

    // 0x14006d157: mov rdi, r8
    rdi = v6033;

    // 0x14006d15a: xor rdi, rsi
    rdi = v6096;

    // 0x14006d161: mov rcx, rdi
    rcx = v6107;

    // 0x14006d168: mov rax, rdi
    rax = v6107;

    // 0x14006d186: mov rdi, r8
    rdi = v6033;

    // 0x14006d189: xor rdi, rsi
    rdi = v6154;

    // 0x14006d190: mov rcx, rdi
    rcx = v6165;

    // 0x14006d197: mov r9, rdi
    r9 = v6165;

    // 0x14006d1ae: mov rbx, rcx
    rbx = v6196;

    // 0x14006d1d9: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4152;

    // 0x14006d1ea: sub r11, r10
    r11 = t100;

    // 0x14006d1f4: imul r11, rcx
    r11 = v6267;

    // 0x14006d1f8: mov rcx, rbx
    rcx = v6203;

    // 0x14006d20e: mov rdi, r8
    rdi = v6033;

    // 0x14006d211: mov r9, r8
    r9 = v6033;

    // 0x14006d214: xor rdi, rsi
    rdi = v6310;

    // 0x14006d21b: mov rcx, rdi
    rcx = v6323;

    // 0x14006d222: mov rbx, rdi
    rbx = v6323;

    // 0x14006d24c: mov r8, rcx
    r8 = v6397;

    // 0x14006d259: mov rdi, r9
    rdi = v6314;

    // 0x14006d25c: xor rdi, rsi
    rdi = v6401;

    // 0x14006d263: mov rcx, rdi
    rcx = v6412;

    // 0x14006d26a: mov rbx, rdi
    rbx = v6412;

    // 0x14006d28f: mov rax, rbx
    rax = v6472;

    // 0x14006d292: sub rax, r10
    rax = t101;

    // 0x14006d295: sub rax, r11
    rax = t102;

    // 0x14006d2a2: mov r14, qword ptr [rbp - 0x50]
    r14 = v4486;

    // 0x14006d2a6: mov rbx, r14
    rbx = v6510;

    // 0x14006d2a9: xor rbx, rsi
    rbx = t103;

    // 0x14006d2ac: imul rbx, rsi
    rbx = t104;

    // 0x14006d2b0: mov rcx, rbx
    rcx = v6521;

    // 0x14006d2b3: shr rcx, 0x3c
    rcx = t105;

    // 0x14006d2b7: mov rdx, rbx
    rdx = v6521;

    // 0x14006d2ba: shr rdx, 0x20
    rdx = t106;

    // 0x14006d2be: shr rdx, cl
    rdx = t107;

    // 0x14006d2cb: add r9, rax
    r9 = t108;

    // 0x14006d2ce: xor rdx, rbx
    rdx = t109;

    // 0x14006d2d1: imul rdx, rsi
    rdx = t110;

    // 0x14006d2df: mov rbx, r14
    rbx = v6510;

    // 0x14006d2e2: xor rbx, rsi
    rbx = t111;

    // 0x14006d2e5: imul rbx, rsi
    rbx = t112;

    // 0x14006d2e9: mov rcx, rbx
    rcx = v6582;

    // 0x14006d2ec: shr rcx, 0x3c
    rcx = t113;

    // 0x14006d2f0: mov rdi, rbx
    rdi = v6582;

    // 0x14006d2f3: shr rdi, 0x20
    rdi = t114;

    // 0x14006d2f7: shr rdi, cl
    rdi = t115;

    // 0x14006d2fa: xor rdi, rbx
    rdi = t116;

    // 0x14006d2fd: imul rdi, rsi
    rdi = t117;

    // 0x14006d301: xor rdx, rdi
    rdx = t118;

    // 0x14006d30e: xor rbx, rdx
    rbx = t119;

    // 0x14006d31b: mov rsi, r14
    rsi = v6510;

    // 0x14006d31e: xor rsi, rdx
    rsi = t120;

    // 0x14006d321: imul rsi, rdx
    rsi = t121;

    // 0x14006d325: mov rcx, rsi
    rcx = v6649;

    // 0x14006d328: shr rcx, 0x3c
    rcx = t122;

    // 0x14006d32c: mov r15, rsi
    r15 = v6649;

    // 0x14006d32f: shr r15, 0x20
    r15 = t123;

    // 0x14006d333: shr r15, cl
    r15 = t124;

    // 0x14006d336: xor r15, rsi
    r15 = t125;

    // 0x14006d339: imul r15, rdx
    r15 = t126;

    // 0x14006d33d: xor r15, rdi
    r15 = t127;

    // 0x14006d34a: xor rcx, r15
    rcx = t128;

    // 0x14006d351: mov rax, qword ptr [rbp - 0x28]
    rax = v4051;

    // 0x14006d358: mov r8, qword ptr [rbp - 0x20]
    r8 = v4210;

    // 0x14006d35f: lea rdx, [r11 + r9]
    rdx = v6288;

    // 0x14006d363: add rdx, r10
    rdx = t129;

    // 0x14006d370: sub rsi, rdx
    rsi = t130;

    // 0x14006d37f: or rcx, rbx
    rcx = t131;

    // 0x14006d382: sete bl
    rbx = t132;

    // 0x14006d38f: mov r13, r14
    r13 = v6510;

    // 0x14006d392: xor r13, r15
    r13 = t133;

    // 0x14006d395: imul r13, r15
    r13 = t134;

    // 0x14006d399: mov rcx, r13
    rcx = v6779;

    // 0x14006d39c: shr rcx, 0x3c
    rcx = t135;

    // 0x14006d3a0: mov rax, r13
    rax = v6779;

    // 0x14006d3a3: shr rax, 0x20
    rax = t136;

    // 0x14006d3a7: shr rax, cl
    rax = t137;

    // 0x14006d3aa: and bl, r8b
    rbx = t138;

    // 0x14006d3ad: xor rax, r13
    rax = t139;

    // 0x14006d3b0: imul rax, r15
    rax = t140;

    // 0x14006d3b4: xor rax, rdi
    rax = t141;

    // 0x14006d3c7: sete r13b
    r13 = t142;

    // 0x14006d3d5: xor r14, rax
    r14 = t143;

    // 0x14006d3d8: imul r14, rax
    r14 = t144;

    // 0x14006d3dc: mov rcx, r14
    rcx = v6861;

    // 0x14006d3df: shr rcx, 0x3c
    rcx = t145;

    // 0x14006d3e7: mov r8, r14
    r8 = v6861;

    // 0x14006d3ea: shr r8, 0x20
    r8 = t146;

    // 0x14006d3ee: shr r8, cl
    r8 = t147;

    // 0x14006d3f7: xor r8, r14
    r8 = t148;

    // 0x14006d3fa: imul r8, rax
    r8 = t149;

    // 0x14006d3fe: xor r8, rdi
    r8 = t150;

    // 0x14006d405: mov rax, r8
    rax = v6921;

    // 0x14006d408: sub rax, r10
    rax = t151;

    // 0x14006d40b: sub rax, r11
    rax = t152;

    // 0x14006d40e: sub rax, r9
    rax = v6949;

    // 0x14006d411: sub rax, rsi
    rax = v6957;

    // 0x14006d41e: add rcx, rax
    rcx = t153;

    // 0x14006d421: add rdx, qword ptr [rbp - 0x30]
    rdx = t154;

    // 0x14006d425: add rdx, rsi
    rdx = v6983;

    // 0x14006d432: add rax, rdx
    rax = t155;

    // 0x14006d439: add rax, rcx
    rax = v7001;

    // 0x14006d43c: mov r11, rax
    r11 = v7013;

    // 0x14006d44b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4432;

    // 0x14006d44f: mov ecx, edx
    rcx = t156;

    // 0x14006d451: and ecx, eax
    rcx = t157;

    // 0x14006d453: add ecx, ecx
    rcx = t158;

    // 0x14006d455: lea ebx, [rdx + rax]
    rbx = t159;

    // 0x14006d45d: and ebx, esi
    rbx = t160;

    // 0x14006d45f: neg ecx
    rcx = t161;

    // 0x14006d461: add ecx, edx
    rcx = t162;

    // 0x14006d463: add ecx, 0x3f22609
    rcx = t163;

    // 0x14006d469: and ecx, esi
    rcx = t164;

    // 0x14006d46b: mov r9, rdx
    r9 = v7036;

    // 0x14006d46e: shr r9, 0x1c
    r9 = t165;

    // 0x14006d472: mov r8, rdx
    r8 = v7036;

    // 0x14006d475: mov r14, rdx
    r14 = v7036;

    // 0x14006d478: shr r8, 0x1b
    r8 = t166;

    // 0x14006d47c: and r8d, 0xaf15b7a
    r8 = t167;

    // 0x14006d487: setb dl
    rdx = t168;

    // 0x14006d48e: seta dil
    rdi = t169;

    // 0x14006d492: add r9d, edx
    r9 = t170;

    // 0x14006d49b: lea ebx, [r9 + r10]
    rbx = t171;

    // 0x14006d49f: mov eax, ebx
    rax = t171;

    // 0x14006d4a1: and eax, esi
    rax = t172;

    // 0x14006d4a3: sub ebx, r8d
    rbx = t173;

    // 0x14006d4a6: sub ebx, edi
    rbx = t174;

    // 0x14006d4a8: and esi, ebx
    rsi = t175;

    // 0x14006d4aa: shl rbx, 0x1c
    rbx = t176;

    // 0x14006d4ae: or rcx, rbx
    rcx = t177;

    // 0x14006d4b1: mov r15, r14
    r15 = v7117;

    // 0x14006d4b4: mov rbx, r14
    rbx = v7117;

    // 0x14006d4b7: shr rbx, 0x38
    rbx = t178;

    // 0x14006d4bb: shr r15, 0x37
    r15 = t179;

    // 0x14006d4bf: and r15b, 0xcb
    r15 = t180;

    // 0x14006d4c6: setb r10b
    r10 = t181;

    // 0x14006d4d1: sete r9b
    r9 = t182;

    // 0x14006d4d5: and dl, r9b
    rdx = t183;

    // 0x14006d4d8: or dl, r10b
    rdx = t184;

    // 0x14006d4dd: seta al
    rax = t185;

    // 0x14006d4e0: or r8d, edi
    r8 = t186;

    // 0x14006d4e3: neg r8d
    r8 = t187;

    // 0x14006d4ed: sete sil
    rsi = t188;

    // 0x14006d4f1: and dil, sil
    rdi = t189;

    // 0x14006d4f4: or dil, al
    rdi = t190;

    // 0x14006d4f7: add dil, r15b
    rdi = t191;

    // 0x14006d4fa: add dl, bl
    rdx = t192;

    // 0x14006d4fc: sub dl, dil
    rdx = t193;

    // 0x14006d509: and rsi, rcx
    rsi = t194;

    // 0x14006d50c: add dl, 0x65
    rdx = t195;

    // 0x14006d50f: movzx eax, dl
    rax = t196;

    // 0x14006d512: shl rax, 0x38
    rax = t197;

    // 0x14006d516: or rsi, rax
    rsi = t198;

    // 0x14006d519: mov rax, qword ptr [rbp - 0x18]
    rax = v6275;

    // 0x14006d51d: or rax, qword ptr [rbp - 0x10]
    rax = v7399;

    // 0x14006d525: mov r15, qword ptr [rbp - 0xa8]
    r15 = v5871;

    // 0x14006d52c: mov r10, r15
    r10 = v7419;

    // 0x14006d52f: mov r12, qword ptr [rbp - 0xa0]
    r12 = v5914;

    // 0x14006d536: or r10, r12
    r10 = v7421;

    // 0x14006d53c: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4367;

    // 0x14006d543: sub rdi, rsi
    rdi = t199;

    // 0x14006d546: mov rcx, r10
    rcx = v7432;

    // 0x14006d549: imul rcx, rdi
    rcx = v7441;

    // 0x14006d54d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5138;

    // 0x14006d551: sub rdx, rsi
    rdx = t200;

    // 0x14006d554: add rsi, rcx
    rsi = t201;

    // 0x14006d557: sub rdx, rcx
    rdx = t202;

    // 0x14006d55a: sub rdi, rcx
    rdi = t203;

    // 0x14006d55d: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6742;

    // 0x14006d565: add rsi, rdx
    rsi = v7465;

    // 0x14006d568: sub rdi, rdx
    rdi = v7481;

    // 0x14006d573: add rdi, rsi
    rdi = v7495;

    // 0x14006d576: mov rdx, rdi
    rdx = v7526;

    // 0x14006d579: mov rax, qword ptr [rbp - 0x80]
    rax = v6379;

    // 0x14006d584: mov r8, qword ptr [rbp - 0x28]
    r8 = v4051;

    // 0x14006d58d: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v4380;

    // 0x14006d594: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4843;

    // 0x14006d59b: sub rdi, r9
    rdi = v7551;

    // 0x14006d59e: mov rsi, r13
    rsi = v6903;

    // 0x14006d5a1: or rsi, rbx
    rsi = v7489;

    // 0x14006d5b0: mov r13, qword ptr [rbp - 0x70]
    r13 = v2673;

    // 0x14006d5bc: setne dl
    rdx = t204;

    // 0x14006d5bf: or dl, bl
    rdx = t204;

    // 0x14006d5c1: and dl, cl
    rdx = t205;

    // 0x14006d5c6: or rdx, rsi
    rdx = v7565;

    // 0x14006d5c9: mov rcx, rdi
    rcx = v7555;

    // 0x14006d5d0: add rcx, r9
    rcx = v7553;

    // 0x14006d5d7: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4393;

    // 0x14006d5de: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4969;

    // 0x14006d5e5: sub rcx, rdi
    rcx = v7662;

    // 0x14006d5ec: add rcx, rdi
    rcx = v7664;

    // 0x14006d5f3: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4406;

    // 0x14006d5fa: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4779;

    // 0x14006d601: sub rcx, rdi
    rcx = v7697;

    // 0x14006d608: add rcx, rdi
    rcx = v7699;

    // 0x14006d629: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4419;

    // 0x14006d650: imul rbx, r15
    rbx = v7765;

    // 0x14006d657: add r8, r9
    r8 = v7771;

    // 0x14006d65a: add r11, r9
    r11 = v7771;

    // 0x14006d66d: sub r11, r8
    r11 = v7811;

    // 0x14006d670: sub r9, r8
    r9 = v7795;

    // 0x14006d673: add rbx, r8
    rbx = v7819;

    // 0x14006d67b: sub r9, r11
    r9 = v7839;

    // 0x14006d67e: add rbx, r11
    rbx = v7847;

    // 0x14006d692: add rcx, r9
    rcx = v7885;

    // 0x14006d69c: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4432;

    // 0x14006d6a0: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4907;

    // 0x14006d6a7: sub rcx, rdi
    rcx = v7908;

    // 0x14006d6ae: add rcx, rdi
    rcx = v7910;

    // 0x14006d6b8: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4458;

    // 0x14006d6bf: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4651;

    // 0x14006d6c6: sub rcx, rdi
    rcx = v7943;

    // 0x14006d6cd: add rcx, rdi
    rcx = v7945;

    // 0x14006d6d7: or rsi, r10
    rsi = v7432;

    // 0x14006d6e4: imul rax, rsi
    rax = v7985;

    // 0x14006d704: mov rax, qword ptr [rbp - 0xc0]
    rax = v4484;

    // 0x14006d70b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4587;

    // 0x14006d70f: sub rax, rcx
    rax = v8016;

    // 0x14006d716: add rax, rcx
    rax = v8018;

    // 0x14006d720: mov rax, qword ptr [rbp - 0x50]
    rax = v4486;

    // 0x14006d724: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4715;

    // 0x14006d72b: sub rax, rcx
    rax = v8051;

    // 0x14006d732: add rax, rcx
    rax = v8053;

    // 0x14006d73c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5138;

    // 0x14006d740: mov rdi, rcx
    rdi = v8086;

    // 0x14006d743: mov rax, qword ptr [rbp - 0x130]
    rax = v4445;

    // 0x14006d74a: sub rdi, rax
    rdi = t206;

    // 0x14006d74d: imul rdi, r15
    rdi = v8092;

    // 0x14006d751: add rdi, rax
    rdi = t207;

    // 0x14006d765: mov r8, r12
    r8 = v7423;

    // 0x14006d76c: add rdx, qword ptr [rbp - 0x30]
    rdx = v4354;

    // 0x14006d770: mov rax, rcx
    rax = v8086;

    // 0x14006d78d: imul r11, qword ptr [rbp - 0x60]
    r11 = t208;

    // 0x14006d79c: add r12, r11
    r12 = t209;

    // 0x14006d79f: imul r12, r15
    r12 = v8164;

    // 0x14006d7ad: mov rax, qword ptr [rbp - 0x138]
    rax = v4499;

    // 0x14006d7b4: imul r9, rax
    r9 = t210;

    // 0x14006d7b8: sub r9, rdi
    r9 = t211;

    // 0x14006d7bf: sub r11, r12
    r11 = t212;

    // 0x14006d7cc: add r14, r11
    r14 = t213;

    // 0x14006d7d3: sub rax, rdi
    rax = t214;

    // 0x14006d7d6: sub rax, r9
    rax = v8218;

    // 0x14006d7d9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7401;

    // 0x14006d7dd: imul rsi, rcx
    rsi = v8148;

    // 0x14006d7e1: sub r11, r14
    r11 = v8196;

    // 0x14006d7ee: add r8, r11
    r8 = t215;

    // 0x14006d7f1: imul r8, rcx
    r8 = v8250;

    // 0x14006d7f5: imul rcx, rax
    rcx = v8226;

    // 0x14006d803: mov r15, qword ptr [rbp - 0x28]
    r15 = v4051;

    // 0x14006d80a: sub r10, rdi
    r10 = t216;

    // 0x14006d80d: sub r10, r9
    r10 = v8277;

    // 0x14006d810: sub r10, rcx
    r10 = t217;

    // 0x14006d81d: add rbx, r10
    rbx = t218;

    // 0x14006d820: add r9, rdi
    r9 = v8104;

    // 0x14006d823: sub rax, rcx
    rax = t219;

    // 0x14006d826: add r9, rcx
    r9 = t220;

    // 0x14006d829: mov r10, qword ptr [rbp - 0x38]
    r10 = v6742;

    // 0x14006d831: sub rax, rbx
    rax = v8319;

    // 0x14006d834: add r9, rbx
    r9 = v8327;

    // 0x14006d837: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6903;

    // 0x14006d83f: add r9, rax
    r9 = v8349;

    // 0x14006d86a: add rcx, rax
    rcx = v8410;

    // 0x14006d881: mov r9, qword ptr [rbp - 0x30]
    r9 = v4354;

    // 0x14006d885: mov rcx, r9
    rcx = v8442;

    // 0x14006d898: add rdx, qword ptr [rbp - 0x20]
    rdx = t221;

    // 0x14006d8ad: add rcx, rdx
    rcx = v8474;

    // 0x14006d8cd: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4236;

    // 0x14006d8d4: mov rdx, r9
    rdx = v8442;

    // 0x14006d8e7: add rcx, rax
    rcx = v8533;

    // 0x14006d8fb: imul rax, qword ptr [rbp - 0x60]
    rax = t222;

    // 0x14006d900: sub r11, r8
    r11 = t223;

    // 0x14006d90d: add rcx, r11
    rcx = t224;

    // 0x14006d914: sub r11, rcx
    r11 = v8566;

    // 0x14006d921: add rdx, r11
    rdx = t225;

    // 0x14006d928: add rax, rsi
    rax = t226;

    // 0x14006d92b: add rax, r12
    rax = t227;

    // 0x14006d92e: add rax, r14
    rax = v8618;

    // 0x14006d931: add rax, r8
    rax = t228;

    // 0x14006d934: add rax, rcx
    rax = v8634;

    // 0x14006d937: add rax, rdx
    rax = v8642;

    // 0x14006d944: add rcx, rax
    rcx = t229;

    // 0x14006d947: add rcx, qword ptr [rbp - 0x88]
    rcx = t230;

    // 0x14006d94e: mov r12, r13
    r12 = v7588;

    // 0x14006d958: pop rbp
    rbp = v4022;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v8486;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v8541;

    // 0x14038d65a: mov rsp, r12
    rsp = v8676;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t231;
    zmm0 = t232;
    zmm0 = t233;
    zmm0 = t234;
    zmm0 = t235;

    // 0x14038d691: mov r12, rsp
    r12 = v9493;

    // 0x1400d5a8d: mov rax, qword ptr [r12]
    rax = v7021;

    // 0x1400d5a9b: add rcx, rax
    rcx = t236;

    // 0x1400d5aac: add rdx, rax
    rdx = t237;

    // 0x1400d5ab7: add rcx, qword ptr [r12 + 0xc0]
    rcx = t238;

    // 0x1400d5ac9: add rax, rcx
    rax = t239;

    // 0x1420b7829: mov rbp, rsp
    rbp = v9585;

    // 0x1420b7838: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v9546;

    // 0x1420b784c: mov rcx, r14
    rcx = v9607;

    // 0x1420b7862: mov rdx, rcx
    rdx = v9659;

    // 0x1420b7869: or r15, rdx
    r15 = v9615;

    // 0x1420b786c: mov rdx, r14
    rdx = v9607;

    // 0x1420b7898: or r15, rax
    r15 = v9738;

    // 0x1420b78aa: seta cl
    rcx = t240;

    // 0x1420b78b7: imul rax, rcx
    rax = t241;

    // 0x1420b78bf: mov rdi, rcx
    rdi = v9769;

    // 0x1420b78d9: seta dl
    rdx = t242;

    // 0x1420b78ea: mov r8, rcx
    r8 = v9815;

    // 0x1420b78ed: mov rsi, rcx
    rsi = v9815;

    // 0x1420b78f0: xor r8, rax
    r8 = v9830;

    // 0x1420b78f7: mov rcx, r8
    rcx = v9843;

    // 0x1420b78fe: mov rdx, r8
    rdx = v9843;

    // 0x1420b7905: shr rdx, cl
    rdx = v9858;

    // 0x1420b7912: mov r10, rsi
    r10 = v9834;

    // 0x1420b7915: xor r10, r9
    r10 = v9872;

    // 0x1420b791c: mov rcx, r10
    rcx = v9883;

    // 0x1420b7923: mov r11, r10
    r11 = v9883;

    // 0x1420b7959: mov r9, rsi
    r9 = v9834;

    // 0x1420b795c: xor r9, r8
    r9 = v9950;

    // 0x1420b7963: mov rcx, r9
    rcx = v9972;

    // 0x1420b796a: mov r10, r9
    r10 = v9972;

    // 0x1420b7991: or rcx, rax
    rcx = v9943;

    // 0x1420b79a1: mov r8, rsi
    r8 = v9834;

    // 0x1420b79a4: xor r8, rax
    r8 = v10055;

    // 0x1420b79ab: mov rcx, r8
    rcx = v10066;

    // 0x1420b79b2: mov r9, r8
    r9 = v10066;

    // 0x1420b79f0: seta al
    rax = t243;

    // 0x1420b7a01: mov r9, r14
    r9 = v9607;

    // 0x1420b7a04: xor r9, r8
    r9 = v10175;

    // 0x1420b7a0b: mov rcx, r9
    rcx = v10186;

    // 0x1420b7a12: mov rax, r9
    rax = v10186;

    // 0x1420b7a26: mov r11, r14
    r11 = v9607;

    // 0x1420b7a29: xor r11, r10
    r11 = v10215;

    // 0x1420b7a30: mov rcx, r11
    rcx = v10226;

    // 0x1420b7a37: mov rbx, r11
    rbx = v10226;

    // 0x1420b7a70: mov r10, r14
    r10 = v9607;

    // 0x1420b7a73: xor r10, r9
    r10 = v10293;

    // 0x1420b7a7a: mov rcx, r10
    rcx = v10315;

    // 0x1420b7a81: mov r11, r10
    r11 = v10315;

    // 0x1420b7ab0: mov r11, r14
    r11 = v9607;

    // 0x1420b7ab3: xor r11, r10
    r11 = v10382;

    // 0x1420b7aba: mov rcx, r11
    rcx = v10393;

    // 0x1420b7ac1: mov rbx, r11
    rbx = v10393;

    // 0x1420b7ae5: mov eax, r13d
    rax = t244;

    // 0x1420b7ae8: mov rdx, rdi
    rdx = v9796;

    // 0x1420b7aef: and eax, edx
    rax = t245;

    // 0x1420b7b10: mov rbx, r8
    rbx = v10507;

    // 0x1420b7b13: xor rbx, r11
    rbx = v10509;

    // 0x1420b7b1a: mov rcx, rbx
    rcx = v10520;

    // 0x1420b7b21: mov r10, rbx
    r10 = v10520;

    // 0x1420b7b35: mov rsi, r12
    rsi = v9502;

    // 0x1420b7b3f: mov r12, r8
    r12 = v10507;

    // 0x1420b7b42: xor r12, r14
    r12 = v10549;

    // 0x1420b7b49: mov rcx, r12
    rcx = v10573;

    // 0x1420b7b50: mov r9, r12
    r9 = v10573;

    // 0x1420b7b82: mov rbx, r8
    rbx = v10507;

    // 0x1420b7b85: xor rbx, r10
    rbx = v10640;

    // 0x1420b7b8c: mov rcx, rbx
    rcx = v10651;

    // 0x1420b7b93: mov r14, rbx
    r14 = v10651;

    // 0x1420b7bc1: xor r8, r11
    r8 = v10714;

    // 0x1420b7bc8: mov rcx, r8
    rcx = v10723;

    // 0x1420b7bcf: mov rbx, r8
    rbx = v10723;

    // 0x1420b7bf9: mov rax, qword ptr [rbp - 8]
    rax = v9817;

    // 0x1420b7bfd: mov ebx, eax
    rbx = t246;

    // 0x1420b7c03: and bl, r13b
    rbx = t247;

    // 0x1420b7c10: mov rdx, qword ptr [rsi + 0x170]
    rdx = v8363;

    // 0x1420b7c21: mov r9, rdx
    r9 = v10836;

    // 0x1420b7c24: xor r9, r8
    r9 = t248;

    // 0x1420b7c27: imul r9, r8
    r9 = t249;

    // 0x1420b7c2b: mov rcx, r9
    rcx = v10849;

    // 0x1420b7c2e: shr rcx, 0x3c
    rcx = t250;

    // 0x1420b7c32: mov r12, r9
    r12 = v10849;

    // 0x1420b7c35: shr r12, 0x20
    r12 = t251;

    // 0x1420b7c39: shr r12, cl
    r12 = t252;

    // 0x1420b7c3c: xor r12, r9
    r12 = t253;

    // 0x1420b7c3f: imul r12, r8
    r12 = t254;

    // 0x1420b7c4d: mov r10, rdx
    r10 = v10836;

    // 0x1420b7c50: xor r10, r9
    r10 = t255;

    // 0x1420b7c53: imul r10, r9
    r10 = t256;

    // 0x1420b7c57: mov rcx, r10
    rcx = v10900;

    // 0x1420b7c5a: shr rcx, 0x3c
    rcx = t257;

    // 0x1420b7c5e: mov r8, r10
    r8 = v10900;

    // 0x1420b7c61: shr r8, 0x20
    r8 = t258;

    // 0x1420b7c65: shr r8, cl
    r8 = t259;

    // 0x1420b7c68: xor r8, r10
    r8 = t260;

    // 0x1420b7c6b: imul r8, r9
    r8 = t261;

    // 0x1420b7c6f: xor r8, r12
    r8 = t262;

    // 0x1420b7c7c: mov r10, rdx
    r10 = v10836;

    // 0x1420b7c86: xor r10, r9
    r10 = t263;

    // 0x1420b7c89: imul r10, r9
    r10 = t264;

    // 0x1420b7c8d: mov rcx, r10
    rcx = v10969;

    // 0x1420b7c90: shr rcx, 0x3c
    rcx = t265;

    // 0x1420b7c94: mov r11, r10
    r11 = v10969;

    // 0x1420b7c97: shr r11, 0x20
    r11 = t266;

    // 0x1420b7c9b: shr r11, cl
    r11 = t267;

    // 0x1420b7ca8: xor rcx, r8
    rcx = t268;

    // 0x1420b7cab: xor r11, r10
    r11 = t269;

    // 0x1420b7cae: imul r11, r9
    r11 = t270;

    // 0x1420b7cb2: xor r11, r12
    r11 = t271;

    // 0x1420b7cc6: xor r9, r11
    r9 = t272;

    // 0x1420b7cc9: mov rsi, r14
    rsi = v10834;

    // 0x1420b7ccf: and esi, eax
    rsi = t273;

    // 0x1420b7cd8: mov rax, qword ptr [rbp - 0x18]
    rax = v10162;

    // 0x1420b7cdc: mov r8d, eax
    r8 = t274;

    // 0x1420b7cdf: and r8b, r13b
    r8 = t275;

    // 0x1420b7ce2: or r9, rcx
    r9 = t276;

    // 0x1420b7ce5: sete r9b
    r9 = t277;

    // 0x1420b7cf3: xor rdx, r10
    rdx = t278;

    // 0x1420b7cf6: imul rdx, r10
    rdx = t279;

    // 0x1420b7cfa: mov rcx, rdx
    rcx = v11103;

    // 0x1420b7cfd: shr rcx, 0x3c
    rcx = t280;

    // 0x1420b7d01: mov r14, rdx
    r14 = v11103;

    // 0x1420b7d04: shr r14, 0x20
    r14 = t281;

    // 0x1420b7d08: shr r14, cl
    r14 = t282;

    // 0x1420b7d0b: xor r14, rdx
    r14 = t283;

    // 0x1420b7d0e: imul r14, r10
    r14 = t284;

    // 0x1420b7d12: and r9b, al
    r9 = t285;

    // 0x1420b7d15: xor r14, r12
    r14 = t286;

    // 0x1420b7d2b: sete r10b
    r10 = t287;

    // 0x1420b7d2f: movzx ecx, r9b
    rcx = t288;

    // 0x1420b7d33: and r10d, ecx
    r10 = t289;

    // 0x1420b7d3a: movzx ecx, bl
    rcx = t290;

    // 0x1420b7d41: movzx eax, r8b
    rax = t291;

    // 0x1420b7d4c: mov r8, rcx
    r8 = v11196;

    // 0x1420b7d4f: or r8, rax
    r8 = t292;

    // 0x1420b7d59: or r8, qword ptr [rbp - 0x78]
    r8 = t293;

    // 0x1420b7d5d: mov rcx, r10
    rcx = v11176;

    // 0x1420b7d60: or rcx, rdi
    rcx = v11251;

    // 0x1420b7d6a: or r8, rcx
    r8 = t294;

    // 0x1420b7d6d: or r8, rsi
    r8 = t295;

    // 0x1420b7d81: imul rcx, r8
    rcx = t296;

    // 0x1420b7d8f: add rax, rcx
    rax = t297;

    // 0x1420b7d92: mov r13, qword ptr [rbp - 0x98]
    r13 = v9502;

    // 0x1420b7db7: mov rax, qword ptr [r13]
    rax = v9525;

    // 0x1420b7dbf: mov rax, qword ptr [r13 + 8]
    rax = v7534;

    // 0x1420b7dca: mov rdx, qword ptr [r13 + 0x30]
    rdx = v2050;

    // 0x1420b7df1: mov rax, qword ptr [r13 + 0xe8]
    rax = v2051;

    // 0x1420b7e0a: mov rax, qword ptr [r13 + 0x100]
    rax = v2055;

    // 0x1420b7e34: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9781;

    // 0x1420b7e3f: mov rax, r9
    rax = v11331;

    // 0x1420b7e95: mov rdi, qword ptr [rbp - 0x88]
    rdi = v9607;

    // 0x1420b7eb2: mov rax, qword ptr [rbp - 0x38]
    rax = v9624;

    // 0x1420b7eb8: mov r8, rax
    r8 = v11649;

    // 0x1420b7ebf: or r13, r8
    r13 = v11623;

    // 0x1420b7ec7: sete sil
    rsi = t298;

    // 0x1420b7ee7: or r13, rsi
    r13 = v11708;

    // 0x1420b7ef1: mov rsi, r11
    rsi = v11722;

    // 0x1420b7ef7: mov rax, qword ptr [rbp - 0x28]
    rax = v9796;

    // 0x1420b7efb: imul rsi, rax
    rsi = t299;

    // 0x1420b7f0c: lea esi, [r15 + rdx]
    rsi = t300;

    // 0x1420b7f10: mov r8d, esi
    r8 = t300;

    // 0x1420b7f13: sub esi, edi
    rsi = t300;

    // 0x1420b7f15: sub esi, edi
    rsi = t300;

    // 0x1420b7f17: mov r9d, edx
    r9 = t301;

    // 0x1420b7f21: and r9d, ebx
    r9 = t302;

    // 0x1420b7f24: and r8d, ebx
    r8 = t303;

    // 0x1420b7f27: and esi, ebx
    rsi = t304;

    // 0x1420b7f29: mov ebx, edx
    rbx = t305;

    // 0x1420b7f2b: shr ebx, 0x13
    rbx = t306;

    // 0x1420b7f3f: adc r15w, bx
    r15 = t307;

    // 0x1420b7f43: sub r15d, edi
    r15 = t308;

    // 0x1420b7f46: shl r15d, 0x13
    r15 = t309;

    // 0x1420b7f4a: or r15d, esi
    r15 = t310;

    // 0x1420b7f57: mov r10, qword ptr [rbp - 0x80]
    r10 = v9609;

    // 0x1420b7f5b: xor rsi, r10
    rsi = t311;

    // 0x1420b7f68: xor rdi, r10
    rdi = t312;

    // 0x1420b7f6b: sub rdi, rsi
    rdi = t313;

    // 0x1420b7f78: add rdx, rdi
    rdx = t314;

    // 0x1420b7f7b: imul rdx, rax
    rdx = t315;

    // 0x1420b7f9a: xor rdi, r10
    rdi = t316;

    // 0x1420b7fa7: sub r8, rdi
    r8 = t317;

    // 0x1420b7fb4: add r9, r8
    r9 = t318;

    // 0x1420b7fb7: mov rax, qword ptr [rbp - 0x20]
    rax = v10127;

    // 0x1420b7fbb: imul rax, r9
    rax = v11988;

    // 0x1420b7fbf: mov r8, rdx
    r8 = v11941;

    // 0x1420b7fc2: add r8, rsi
    r8 = t319;

    // 0x1420b7fc5: sub rdi, r8
    rdi = t320;

    // 0x1420b7fd2: add rsi, rdi
    rsi = t321;

    // 0x1420b7fd5: add rsi, rax
    rsi = t322;

    // 0x1420b7fd8: imul rsi, qword ptr [rbp - 8]
    rsi = t323;

    // 0x1420b7fdd: mov rax, r11
    rax = v11722;

    // 0x1420b7fe0: sub rax, r8
    rax = t324;

    // 0x1420b7fe3: sub rax, rcx
    rax = t325;

    // 0x1420b7fe6: sub rax, rsi
    rax = t326;

    // 0x1420b7fe9: mov rdx, rax
    rdx = v12060;

    // 0x1420b7ff6: add rax, rdx
    rax = t327;

    // 0x1420b7ff9: imul rax, qword ptr [rbp - 0x18]
    rax = t328;

    // 0x1420b7ffe: add r8, rcx
    r8 = t329;

    // 0x1420b8001: add r8, rsi
    r8 = t330;

    // 0x1420b8004: add r8, rax
    r8 = t331;

    // 0x1420b800b: mov rdi, qword ptr [rbp - 0x30]
    rdi = v9834;

    // 0x1420b800f: mov rcx, rdi
    rcx = v12119;

    // 0x1420b8020: mov rax, rcx
    rax = v12123;

    // 0x1420b8026: mov rsi, rax
    rsi = v12134;

    // 0x1420b8036: xor r12, r10
    r12 = t332;

    // 0x1420b8053: mov r9, rdx
    r9 = v12164;

    // 0x1420b8056: mov rdx, rax
    rdx = v12163;

    // 0x1420b8059: add rdx, rsi
    rdx = v12139;

    // 0x1420b808b: mov rsi, rdx
    rsi = v12172;

    // 0x1420b8098: mov rdi, rdx
    rdi = v12172;

    // 0x1420b80cd: mov rcx, rdx
    rcx = v12172;

    // 0x1420b811c: mov rax, qword ptr [rbp - 0xb0]
    rax = v11378;

    // 0x1420b8123: add rax, r12
    rax = t333;

    // 0x1420b8126: mov rcx, rdx
    rcx = v12500;

    // 0x1420b8129: sub rcx, rax
    rcx = t334;

    // 0x1420b8136: add rdx, rcx
    rdx = t335;

    // 0x1420b8139: imul rdx, qword ptr [rbp - 0x28]
    rdx = t336;

    // 0x1420b8148: xor rcx, qword ptr [rbp - 0x80]
    rcx = t337;

    // 0x1420b814c: sub rcx, r12
    rcx = t338;

    // 0x1420b814f: sub rcx, rdx
    rcx = t339;

    // 0x1420b815c: add rsi, rcx
    rsi = t340;

    // 0x1420b815f: imul rsi, qword ptr [rbp - 8]
    rsi = t341;

    // 0x1420b8164: add rdx, rax
    rdx = t342;

    // 0x1420b8171: add rax, rdx
    rax = t343;

    // 0x1420b8174: add rax, rsi
    rax = t344;

    // 0x1420b8188: mov r14, qword ptr [rbp - 0xc0]
    r14 = v11363;

    // 0x1420b818f: mov rdi, r14
    rdi = v12630;

    // 0x1420b8192: xor rdi, rax
    rdi = v12628;

    // 0x1420b8199: mov rcx, rdi
    rcx = v12641;

    // 0x1420b81a0: mov rsi, rdi
    rsi = v12641;

    // 0x1420b81b4: mov r8, r14
    r8 = v12630;

    // 0x1420b81b7: xor r8, rdx
    r8 = v12670;

    // 0x1420b81be: mov rcx, r8
    rcx = v12681;

    // 0x1420b81c5: mov r9, r8
    r9 = v12681;

    // 0x1420b81e7: mov rdi, r14
    rdi = v12630;

    // 0x1420b81ea: xor rdi, rdx
    rdi = v12732;

    // 0x1420b81f1: mov rcx, rdi
    rcx = v12743;

    // 0x1420b81f8: mov rax, rdi
    rax = v12743;

    // 0x1420b8216: mov rdi, r14
    rdi = v12630;

    // 0x1420b8219: xor rdi, rdx
    rdi = v12790;

    // 0x1420b8220: mov rcx, rdi
    rcx = v12801;

    // 0x1420b8227: mov r8, rdi
    r8 = v12801;

    // 0x1420b827c: mov r8, r14
    r8 = v12630;

    // 0x1420b827f: mov r12, r14
    r12 = v12630;

    // 0x1420b8282: xor r8, rdx
    r8 = v12910;

    // 0x1420b8289: mov rcx, r8
    rcx = v12923;

    // 0x1420b8290: mov r9, r8
    r9 = v12923;

    // 0x1420b829a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11736;

    // 0x1420b82ca: mov r8, qword ptr [rbp - 0x88]
    r8 = v9607;

    // 0x1420b82d1: xor r8, rdx
    r8 = v12998;

    // 0x1420b82d8: mov rcx, r8
    rcx = v13009;

    // 0x1420b82df: mov r15, r8
    r15 = v13009;

    // 0x1420b8309: sub rcx, rax
    rcx = v13078;

    // 0x1420b830c: mov rsi, qword ptr [rbp - 0x78]
    rsi = v10473;

    // 0x1420b8310: imul rcx, rsi
    rcx = t345;

    // 0x1420b8314: add rcx, rax
    rcx = v13090;

    // 0x1420b8317: mov rax, r15
    rax = v13056;

    // 0x1420b831a: sub rax, rcx
    rax = t346;

    // 0x1420b8327: add rdi, rax
    rdi = t347;

    // 0x1420b832a: mov r13, qword ptr [rbp - 0xd0]
    r13 = v10779;

    // 0x1420b8335: add rdi, rcx
    rdi = v13094;

    // 0x1420b8342: mov rbx, qword ptr [rbp - 0x30]
    rbx = v9834;

    // 0x1420b8346: mov rdx, rbx
    rdx = v13138;

    // 0x1420b8349: xor rdx, rax
    rdx = v13136;

    // 0x1420b8350: mov rcx, rdx
    rcx = v13149;

    // 0x1420b8357: mov r8, rdx
    r8 = v13149;

    // 0x1420b837a: sub rax, rdi
    rax = t348;

    // 0x1420b837d: mov r11, qword ptr [rbp - 0x60]
    r11 = v11196;

    // 0x1420b8381: imul rax, r11
    rax = t349;

    // 0x1420b8385: sub r8, rdi
    r8 = t350;

    // 0x1420b8388: sub r8, rax
    r8 = t351;

    // 0x1420b8395: mov r10, qword ptr [rbp - 0xb8]
    r10 = v10836;

    // 0x1420b839c: xor r10, rdx
    r10 = t352;

    // 0x1420b839f: imul r10, rdx
    r10 = t353;

    // 0x1420b83a3: mov rcx, r10
    rcx = v13250;

    // 0x1420b83a6: shr rcx, 0x3c
    rcx = t354;

    // 0x1420b83aa: mov r9, r10
    r9 = v13250;

    // 0x1420b83ad: shr r9, 0x20
    r9 = t355;

    // 0x1420b83b1: shr r9, cl
    r9 = t356;

    // 0x1420b83be: add rcx, r8
    rcx = t357;

    // 0x1420b83c1: xor r9, r10
    r9 = t358;

    // 0x1420b83c4: imul r9, rdx
    r9 = t359;

    // 0x1420b83c8: xor r9, qword ptr [rbp - 0xe8]
    r9 = t360;

    // 0x1420b83cf: mov r10, qword ptr [rbp - 0x90]
    r10 = v11055;

    // 0x1420b83d6: imul rcx, r10
    rcx = t361;

    // 0x1420b83da: lea rdx, [rax + rcx]
    rdx = t362;

    // 0x1420b83de: add rdx, rdi
    rdx = t363;

    // 0x1420b83e1: sub r9, rdi
    r9 = t364;

    // 0x1420b83e4: sub r9, rax
    r9 = t365;

    // 0x1420b83e7: sub r9, rcx
    r9 = t366;

    // 0x1420b83f4: sub rax, rdx
    rax = t367;

    // 0x1420b83f7: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v11211;

    // 0x1420b83fe: imul rax, rdi
    rax = t368;

    // 0x1420b8402: sub r9, rax
    r9 = t369;

    // 0x1420b840f: add rcx, r9
    rcx = t370;

    // 0x1420b8412: add rdx, qword ptr [rbp - 0x68]
    rdx = t371;

    // 0x1420b8416: add rdx, rax
    rdx = t372;

    // 0x1420b8423: add rax, rdx
    rax = t373;

    // 0x1420b8426: mov r8, qword ptr [rbp - 0x70]
    r8 = v11176;

    // 0x1420b842a: imul rcx, r8
    rcx = t374;

    // 0x1420b842e: add rax, rcx
    rax = t375;

    // 0x1420b8435: mov eax, dword ptr [rbp - 0xa0]
    rax = t376;

    // 0x1420b843b: mov r9, qword ptr [rbp - 0xd8]
    r9 = v11348;

    // 0x1420b8442: sub r9, rax
    r9 = t377;

    // 0x1420b8445: mov rcx, r14
    rcx = v13038;

    // 0x1420b844c: add rax, rcx
    rax = v13433;

    // 0x1420b844f: mov rdx, r12
    rdx = v12914;

    // 0x1420b8452: mov r14, r12
    r14 = v12914;

    // 0x1420b8455: sub rdx, rax
    rdx = t378;

    // 0x1420b8458: imul rdx, rsi
    rdx = t379;

    // 0x1420b845c: add rcx, rdx
    rcx = v13471;

    // 0x1420b845f: sub r9, rcx
    r9 = t380;

    // 0x1420b8462: mov rcx, rbx
    rcx = v13138;

    // 0x1420b8465: sub rcx, rax
    rcx = t378;

    // 0x1420b8468: add rax, rdx
    rax = t381;

    // 0x1420b846b: sub rcx, rdx
    rcx = t382;

    // 0x1420b846e: or r8, rdi
    r8 = t383;

    // 0x1420b8475: mov rdx, r13
    rdx = v13122;

    // 0x1420b847c: add rax, rdx
    rax = v13501;

    // 0x1420b847f: sub rcx, rdx
    rcx = v13509;

    // 0x1420b8482: sub r9, rdx
    r9 = v13483;

    // 0x1420b8485: imul rcx, r11
    rcx = t384;

    // 0x1420b8489: add rax, rcx
    rax = t385;

    // 0x1420b848c: mov rdi, r9
    rdi = v13557;

    // 0x1420b848f: sub rdi, rcx
    rdi = t386;

    // 0x1420b8492: mov rcx, r8
    rcx = v13517;

    // 0x1420b8495: or rcx, r10
    rcx = t387;

    // 0x1420b849c: imul rdi, rcx
    rdi = t388;

    // 0x1420b84a0: add rdi, rax
    rdi = t389;

    // 0x1420b84a3: mov r9, qword ptr [rbp - 0x40]
    r9 = v11404;

    // 0x1420b84d2: mov rcx, r9
    rcx = v13619;

    // 0x1420b84df: mov r10, r9
    r10 = v13619;

    // 0x1420b84e2: mov rbx, r9
    rbx = v13619;

    // 0x1420b852a: mov rsi, qword ptr [rbp - 0x38]
    rsi = v12100;

    // 0x1420b852e: mov r12, qword ptr [rbp - 0xc8]
    r12 = v12609;

    // 0x1420b8552: mov r10, qword ptr [rbp - 0x98]
    r10 = v9502;

    // 0x1420b8559: mov rcx, qword ptr [rbp - 0x18]
    rcx = v13413;

    // 0x1420b8584: mov rax, r11
    rax = v13956;

    // 0x1420b8587: mov rbx, qword ptr [rbp - 0x10]
    rbx = v13038;

    // 0x1420b85ab: add rdx, r11
    rdx = v13956;

    // 0x1420b85b1: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v11361;

    // 0x1420b85b8: add rcx, r8
    rcx = t390;

    // 0x1420b85bb: add r8, r14
    r8 = v13991;

    // 0x1420b85c8: add r9, qword ptr [rbp - 0x68]
    r9 = t391;

    // 0x1420b85cc: add r9, r15
    r9 = t392;

    // 0x1420b85eb: add rax, r11
    rax = v14045;

    // 0x1420b85ee: mov rdi, qword ptr [rbp - 0x78]
    rdi = v10473;

    // 0x1420b85f2: imul rax, rdi
    rax = t393;

    // 0x1420b85fa: sub r11, rax
    r11 = t394;

    // 0x1420b8607: add rax, r11
    rax = t395;

    // 0x1420b8612: or r13, rdi
    r13 = v14055;

    // 0x1420b8615: mov rax, rcx
    rax = v14001;

    // 0x1420b8618: imul rax, r13
    rax = t396;

    // 0x1420b861c: add rdx, rax
    rdx = t397;

    // 0x1420b861f: sub r8, rax
    r8 = t398;

    // 0x1420b8622: sub rcx, rax
    rcx = t399;

    // 0x1420b8625: mov rax, rcx
    rax = v14134;

    // 0x1420b8628: imul r8, qword ptr [rbp - 0x60]
    r8 = t400;

    // 0x1420b862d: add rdx, r8
    rdx = t401;

    // 0x1420b8630: sub rax, r8
    rax = t402;

    // 0x1420b8633: imul rax, qword ptr [rbp - 8]
    rax = t403;

    // 0x1420b8638: add rax, rdx
    rax = t404;

    // 0x1420b8649: mov r15, qword ptr [rbp - 0x80]
    r15 = v9609;

    // 0x1420b864d: xor rcx, r15
    rcx = t405;

    // 0x1420b8650: mov rax, qword ptr [rbp - 0xa0]
    rax = v11391;

    // 0x1420b8657: sub rax, rcx
    rax = t406;

    // 0x1420b8664: add r8, rax
    r8 = t407;

    // 0x1420b8667: mov r14, rbx
    r14 = v13965;

    // 0x1420b866a: mov rax, qword ptr [rbp - 0xa8]
    rax = v11430;

    // 0x1420b8691: add rsi, r12
    rsi = v14228;

    // 0x1420b8694: mov r12, qword ptr [rbp - 0x100]
    r12 = v11278;

    // 0x1420b869f: or r12, rbx
    r12 = v14246;

    // 0x1420b86a2: imul r12, r8
    r12 = t408;

    // 0x1420b86b0: add r8, rcx
    r8 = t409;

    // 0x1420b86b3: add r8, r12
    r8 = t410;

    // 0x1420b86bd: mov rcx, rbx
    rcx = v13965;

    // 0x1420b86c0: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9834;

    // 0x1420b86d6: add r8, qword ptr [rbp - 0xf8]
    r8 = v11462;

    // 0x1420b86f5: mov rax, rdx
    rax = v14294;

    // 0x1420b86fc: add rax, r12
    rax = v14316;

    // 0x1420b86ff: add rax, qword ptr [rbp - 0x20]
    rax = v12500;

    // 0x1420b8703: imul rax, rdi
    rax = t411;

    // 0x1420b8707: mov rdi, qword ptr [rbp - 0x118]
    rdi = v11253;

    // 0x1420b870e: or rdi, qword ptr [rbp - 0x120]
    rdi = t412;

    // 0x1420b871c: add rcx, r12
    rcx = v14316;

    // 0x1420b871f: add r8, rax
    r8 = v14344;

    // 0x1420b8722: sub rcx, rax
    rcx = t413;

    // 0x1420b8725: mov r12, qword ptr [rbp - 0x90]
    r12 = v11055;

    // 0x1420b872c: or rdi, r12
    rdi = t414;

    // 0x1420b872f: imul rcx, rdi
    rcx = t415;

    // 0x1420b8733: add rcx, r8
    rcx = t416;

    // 0x1420b8747: xor r8, r15
    r8 = t417;

    // 0x1420b874a: mov eax, r15d
    rax = t418;

    // 0x1420b874d: not al
    rax = t419;

    // 0x1420b874f: or al, byte ptr [rbp - 0x50]
    rax = t420;

    // 0x1420b8752: mov rcx, rdx
    rcx = v14294;

    // 0x1420b8755: mov rdx, qword ptr [rbp - 0x108]
    rdx = v11417;

    // 0x1420b875c: sub rdx, rcx
    rdx = v14447;

    // 0x1420b875f: movzx eax, al
    rax = t421;

    // 0x1420b8762: and eax, 1
    rax = t422;

    // 0x1420b8765: or rax, r12
    rax = t423;

    // 0x1420b8768: imul rax, rdx
    rax = t424;

    // 0x1420b876c: mov rdx, qword ptr [rbp - 0x110]
    rdx = v11443;

    // 0x1420b8773: sub rdx, rcx
    rdx = v14480;

    // 0x1420b8776: add rcx, rax
    rcx = v14476;

    // 0x1420b8779: sub rdx, rax
    rdx = t425;

    // 0x1420b877c: mov r15, qword ptr [rbp - 0x70]
    r15 = v13517;

    // 0x1420b8780: imul rdx, r15
    rdx = t426;

    // 0x1420b8784: add rdx, rcx
    rdx = t427;

    // 0x1420b878e: mov rax, qword ptr [rbp - 0x128]
    rax = v11314;

    // 0x1420b87bc: add rcx, rax
    rcx = v14546;

    // 0x1420b87bf: add rsi, rcx
    rsi = v14556;

    // 0x1420b87d7: mov rsi, qword ptr [rbp - 0x88]
    rsi = v9607;

    // 0x1420b87fe: add rax, rsi
    rax = v14589;

    // 0x1420b8801: sub rcx, rsi
    rcx = v14603;

    // 0x1420b8804: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v10836;

    // 0x1420b880b: add rsi, rcx
    rsi = v14623;

    // 0x1420b880e: add r8, rcx
    r8 = v14426;

    // 0x1420b8811: imul r13, rsi
    r13 = t428;

    // 0x1420b8815: sub r8, r13
    r8 = t429;

    // 0x1420b8822: add rcx, r8
    rcx = t430;

    // 0x1420b8825: add rax, r13
    rax = v14641;

    // 0x1420b8828: sub rsi, r13
    rsi = t431;

    // 0x1420b882b: mov r8, qword ptr [rbp - 0x60]
    r8 = v11196;

    // 0x1420b882f: imul rcx, r8
    rcx = t432;

    // 0x1420b8833: add rax, rcx
    rax = t433;

    // 0x1420b8836: sub rsi, rcx
    rsi = t434;

    // 0x1420b8839: imul rsi, qword ptr [rbp - 8]
    rsi = t435;

    // 0x1420b883e: add rsi, rax
    rsi = t436;

    // 0x1420b8848: mov rsi, qword ptr [rbp - 0x68]
    rsi = v11335;

    // 0x1420b884c: mov rax, qword ptr [rbp - 0x58]
    rax = v13189;

    // 0x1420b8850: add rax, rsi
    rax = t437;

    // 0x1420b8853: sub rax, r9
    rax = v14728;

    // 0x1420b8856: mov rcx, rax
    rcx = v14736;

    // 0x1420b8863: add rax, rcx
    rax = t438;

    // 0x1420b8870: add rcx, r9
    rcx = v14756;

    // 0x1420b8873: imul rax, r12
    rax = t439;

    // 0x1420b8877: add rcx, rax
    rcx = t440;

    // 0x1420b88ad: add rax, rsi
    rax = t441;

    // 0x1420b88b0: add rax, qword ptr [rbp - 0x28]
    rax = t442;

    // 0x1420b88bb: mov r9, qword ptr [rbp - 0x40]
    r9 = v14090;

    // 0x1420b88bf: sub r11, r9
    r11 = v14072;

    // 0x1420b88cc: add rax, r11
    rax = t443;

    // 0x1420b88cf: imul rax, r8
    rax = t444;

    // 0x1420b88d3: sub r11, rax
    r11 = t445;

    // 0x1420b88e0: add rcx, r11
    rcx = t446;

    // 0x1420b88e3: imul rcx, r12
    rcx = t447;

    // 0x1420b88e7: sub r11, rcx
    r11 = t448;

    // 0x1420b88f4: add rsi, r11
    rsi = t449;

    // 0x1420b88f7: imul rsi, r15
    rsi = t450;

    // 0x1420b88fb: add rdx, qword ptr [rbp - 0xb0]
    rdx = v11378;

    // 0x1420b8902: add rdx, qword ptr [rbp - 0x48]
    rdx = t451;

    // 0x1420b8906: add rdx, r9
    rdx = v14920;

    // 0x1420b8909: add rdx, rax
    rdx = t452;

    // 0x1420b890c: add rdx, rcx
    rdx = t453;

    // 0x1420b890f: add rdx, rsi
    rdx = t454;

    // 0x1420b891c: add rax, rdx
    rax = t455;

    // 0x1420b891f: add rax, qword ptr [rbp - 0x18]
    rax = t456;

    // 0x1420b8923: mov r12, r10
    r12 = v13888;

    // 0x1420b892d: pop rbp
    rbp = v8686;

    // 0x1403ed737: mov rsp, r12
    rsp = v14978;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13611;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14168;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = 0x0;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v14273;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14405;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = 0x0;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v14512;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v14531;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = 0x0;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v14564;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14705;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ed747: ret
    rsp = 0x7fff001ff220;

    // 0x1404306c1: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1404306c6;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t457;
    *(uint8_t*)0x7fff001fee4e = t458;
    *(uint8_t*)0x7fff001fee4d = t459;
    *(uint8_t*)0x7fff001fee4c = t460;
    *(uint8_t*)0x7fff001fee4b = t461;
    *(uint8_t*)0x7fff001fee4a = t462;
    *(uint8_t*)0x7fff001fee49 = t463;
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
    *(uint8_t*)0x7fff001fee77 = t464;
    *(uint8_t*)0x7fff001fee76 = t465;
    *(uint8_t*)0x7fff001fee75 = t466;
    *(uint8_t*)0x7fff001fee74 = t467;
    *(uint8_t*)0x7fff001fee73 = t468;
    *(uint8_t*)0x7fff001fee72 = t469;
    *(uint8_t*)0x7fff001fee71 = t470;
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
    *(uint8_t*)0x7fff001fee97 = t471;
    *(uint8_t*)0x7fff001fee96 = t472;
    *(uint8_t*)0x7fff001fee95 = t473;
    *(uint8_t*)0x7fff001fee94 = t474;
    *(uint8_t*)0x7fff001fee93 = t475;
    *(uint8_t*)0x7fff001fee92 = t476;
    *(uint8_t*)0x7fff001fee91 = t477;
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
    *(uint8_t*)0x7fff001feecf = t478;
    *(uint8_t*)0x7fff001feece = t479;
    *(uint8_t*)0x7fff001feecd = t480;
    *(uint8_t*)0x7fff001feecc = t481;
    *(uint8_t*)0x7fff001feecb = t482;
    *(uint8_t*)0x7fff001feeca = t483;
    *(uint8_t*)0x7fff001feec9 = t484;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t485;
    *(uint8_t*)0x7fff001fee26 = t486;
    *(uint8_t*)0x7fff001fee25 = t487;
    *(uint8_t*)0x7fff001fee24 = t488;
    *(uint8_t*)0x7fff001fee23 = t489;
    *(uint8_t*)0x7fff001fee22 = t490;
    *(uint8_t*)0x7fff001fee21 = t491;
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
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t492;
    *(uint8_t*)0x7fff001fef2e = t493;
    *(uint8_t*)0x7fff001fef2d = t494;
    *(uint8_t*)0x7fff001fef2c = t495;
    *(uint8_t*)0x7fff001fef2b = t496;
    *(uint8_t*)0x7fff001fef2a = t497;
    *(uint8_t*)0x7fff001fef29 = t498;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t499;
    *(uint8_t*)0x7fff001fef3e = t500;
    *(uint8_t*)0x7fff001fef3d = t501;
    *(uint8_t*)0x7fff001fef3c = t502;
    *(uint8_t*)0x7fff001fef3b = t503;
    *(uint8_t*)0x7fff001fef3a = t504;
    *(uint8_t*)0x7fff001fef39 = t505;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t506;
    *(uint8_t*)0x7fff001fef46 = t507;
    *(uint8_t*)0x7fff001fef45 = t508;
    *(uint8_t*)0x7fff001fef44 = t509;
    *(uint8_t*)0x7fff001fef43 = t510;
    *(uint8_t*)0x7fff001fef42 = t511;
    *(uint8_t*)0x7fff001fef41 = t512;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t513;
    *(uint8_t*)0x7fff001fef66 = t514;
    *(uint8_t*)0x7fff001fef65 = t515;
    *(uint8_t*)0x7fff001fef64 = t516;
    *(uint8_t*)0x7fff001fef63 = t517;
    *(uint8_t*)0x7fff001fef62 = t518;
    *(uint8_t*)0x7fff001fef61 = t519;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t520;
    *(uint8_t*)0x7fff001fef96 = t521;
    *(uint8_t*)0x7fff001fef95 = t522;
    *(uint8_t*)0x7fff001fef94 = t523;
    *(uint8_t*)0x7fff001fef93 = t524;
    *(uint8_t*)0x7fff001fef92 = t525;
    *(uint8_t*)0x7fff001fef91 = t526;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t527;
    *(uint8_t*)0x7fff001fef9e = t528;
    *(uint8_t*)0x7fff001fef9d = t529;
    *(uint8_t*)0x7fff001fef9c = t530;
    *(uint8_t*)0x7fff001fef9b = t531;
    *(uint8_t*)0x7fff001fef9a = t532;
    *(uint8_t*)0x7fff001fef99 = t533;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t534;
    *(uint8_t*)0x7fff001fefb6 = t535;
    *(uint8_t*)0x7fff001fefb5 = t536;
    *(uint8_t*)0x7fff001fefb4 = t537;
    *(uint8_t*)0x7fff001fefb3 = t538;
    *(uint8_t*)0x7fff001fefb2 = t539;
    *(uint8_t*)0x7fff001fefb1 = t540;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404306d0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1417a618b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1417a619c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1414d4a5a: push rbp
    *(uint8_t*)0x7fff001fee37 = t513;
    *(uint8_t*)0x7fff001fee36 = t514;
    *(uint8_t*)0x7fff001fee35 = t515;
    *(uint8_t*)0x7fff001fee34 = t516;
    *(uint8_t*)0x7fff001fee33 = t517;
    *(uint8_t*)0x7fff001fee32 = t518;
    *(uint8_t*)0x7fff001fee31 = t519;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1414d4b92: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe8f6b144202bacc3;

    // 0x1414d4bb1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9113817ed00a47fd;

    // 0x1414d4bc5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9113817ed00a47fe;

    // 0x1414d4cdb: cmp rbp, rax
    *(bytes<0>*)<sym> = t541;

    // 0x1414d4d62: mov qword ptr [r12], r15
    *(uint64_t*)0x7fff001fee40 = v3639;

    // 0x1414d4d96: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t542;
    *(uint8_t*)0x7fff001feece = t543;
    *(uint8_t*)0x7fff001feecd = t544;
    *(uint8_t*)0x7fff001feecc = t545;
    *(uint8_t*)0x7fff001feecb = t546;
    *(uint8_t*)0x7fff001feeca = t547;
    *(uint8_t*)0x7fff001feec9 = t548;
    *(uint64_t*)0x7fff001feec8 = v3697;

    // 0x1414d4dea: mov qword ptr [r12 + 0xf0], rbx
    *(uint64_t*)0x7fff001fef30 = v3762;

    // 0x1414d4e2b: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t549;
    *(uint8_t*)0x7fff001fef66 = t550;
    *(uint8_t*)0x7fff001fef65 = t551;
    *(uint8_t*)0x7fff001fef64 = t552;
    *(uint8_t*)0x7fff001fef63 = t553;
    *(uint8_t*)0x7fff001fef62 = t554;
    *(uint8_t*)0x7fff001fef61 = t555;
    *(uint64_t*)0x7fff001fef60 = v3831;

    // 0x1414d4e57: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t556;
    *(uint8_t*)0x7fff001fef9e = t557;
    *(uint8_t*)0x7fff001fef9d = t558;
    *(uint8_t*)0x7fff001fef9c = t559;
    *(uint8_t*)0x7fff001fef9b = t560;
    *(uint8_t*)0x7fff001fef9a = t561;
    *(uint8_t*)0x7fff001fef99 = t562;
    *(uint64_t*)0x7fff001fef98 = v3866;

    // 0x1414d4e97: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v3935;

    // 0x14006ca07: push rbp
    *(uint8_t*)0x7fff001fee37 = t563;
    *(uint8_t*)0x7fff001fee36 = t564;
    *(uint8_t*)0x7fff001fee35 = t565;
    *(uint8_t*)0x7fff001fee34 = t566;
    *(uint8_t*)0x7fff001fee33 = t567;
    *(uint8_t*)0x7fff001fee32 = t568;
    *(uint8_t*)0x7fff001fee31 = t569;
    *(uint64_t*)0x7fff001fee30 = v4022;

    // 0x14006ca3b: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x5a150a8be25d2428;

    // 0x14006ca72: cmp r15, r10
    *(bytes<0>*)<sym> = 0x19337d1adc838705;

    // 0x14006ca79: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14006ca89: cmp r15, r10
    *(bytes<0>*)<sym> = 0x19337d1adc838706;

    // 0x14006cabf: cmp r15, r14
    *(bytes<0>*)<sym> = 0xc3a8b4bb10586258;

    // 0x14006cb00: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v4236;

    // 0x14006cb28: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4152;

    // 0x14006cb33: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0xb0;
    *(uint8_t*)0x7fff001fee06 = 0xa2;
    *(uint8_t*)0x7fff001fee05 = 0x1;
    *(uint8_t*)0x7fff001fee04 = 0xc7;
    *(uint8_t*)0x7fff001fee03 = 0x86;
    *(uint8_t*)0x7fff001fee02 = 0xf9;
    *(uint8_t*)0x7fff001fee01 = 0x5c;
    *(uint64_t*)0x7fff001fee00 = v4354;

    // 0x14006cb3c: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t570;
    *(uint8_t*)0x7fff001fed56 = t571;
    *(uint8_t*)0x7fff001fed55 = t572;
    *(uint8_t*)0x7fff001fed54 = t573;
    *(uint8_t*)0x7fff001fed53 = t574;
    *(uint8_t*)0x7fff001fed52 = t575;
    *(uint8_t*)0x7fff001fed51 = t576;
    *(uint64_t*)0x7fff001fed50 = v4367;

    // 0x14006cb48: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v4380;

    // 0x14006cb54: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t577;
    *(uint8_t*)0x7fff001fed3e = t578;
    *(uint8_t*)0x7fff001fed3d = t579;
    *(uint8_t*)0x7fff001fed3c = t580;
    *(uint8_t*)0x7fff001fed3b = t581;
    *(uint8_t*)0x7fff001fed3a = t582;
    *(uint8_t*)0x7fff001fed39 = t583;
    *(uint64_t*)0x7fff001fed38 = v4393;

    // 0x14006cb63: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t584;
    *(uint8_t*)0x7fff001fed36 = t585;
    *(uint8_t*)0x7fff001fed35 = t586;
    *(uint8_t*)0x7fff001fed34 = t587;
    *(uint8_t*)0x7fff001fed33 = t588;
    *(uint8_t*)0x7fff001fed32 = t589;
    *(uint8_t*)0x7fff001fed31 = t590;
    *(uint64_t*)0x7fff001fed30 = v4406;

    // 0x14006cb72: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4419;

    // 0x14006cb7e: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t591;
    *(uint8_t*)0x7fff001fedce = t592;
    *(uint8_t*)0x7fff001fedcd = t593;
    *(uint8_t*)0x7fff001fedcc = t594;
    *(uint8_t*)0x7fff001fedcb = t595;
    *(uint8_t*)0x7fff001fedca = t596;
    *(uint8_t*)0x7fff001fedc9 = t597;
    *(uint64_t*)0x7fff001fedc8 = v4432;

    // 0x14006cb8a: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t598;
    *(uint8_t*)0x7fff001fed06 = t599;
    *(uint8_t*)0x7fff001fed05 = t600;
    *(uint8_t*)0x7fff001fed04 = t601;
    *(uint8_t*)0x7fff001fed03 = t602;
    *(uint8_t*)0x7fff001fed02 = t603;
    *(uint8_t*)0x7fff001fed01 = t604;
    *(uint64_t*)0x7fff001fed00 = v4445;

    // 0x14006cb99: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t605;
    *(uint8_t*)0x7fff001fed1e = t606;
    *(uint8_t*)0x7fff001fed1d = t607;
    *(uint8_t*)0x7fff001fed1c = t608;
    *(uint8_t*)0x7fff001fed1b = t609;
    *(uint8_t*)0x7fff001fed1a = t610;
    *(uint8_t*)0x7fff001fed19 = t611;
    *(uint64_t*)0x7fff001fed18 = v4458;

    // 0x14006cba8: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4471;

    // 0x14006cbbf: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t612;
    *(uint8_t*)0x7fff001fede6 = t613;
    *(uint8_t*)0x7fff001fede5 = t614;
    *(uint8_t*)0x7fff001fede4 = t615;
    *(uint8_t*)0x7fff001fede3 = t616;
    *(uint8_t*)0x7fff001fede2 = t617;
    *(uint8_t*)0x7fff001fede1 = t618;
    *(uint64_t*)0x7fff001fede0 = v4486;

    // 0x14006cbcb: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t619;
    *(uint8_t*)0x7fff001fecfe = t620;
    *(uint8_t*)0x7fff001fecfd = t621;
    *(uint8_t*)0x7fff001fecfc = t622;
    *(uint8_t*)0x7fff001fecfb = t623;
    *(uint8_t*)0x7fff001fecfa = t624;
    *(uint8_t*)0x7fff001fecf9 = t625;
    *(uint64_t*)0x7fff001fecf8 = v4499;

    // 0x14006cbdc: mov qword ptr [rdi + r9], r8
    *(uint64_t*)0x7fff001ff0c8 = v4346;

    // 0x14006cc20: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4587;

    // 0x14006cc5c: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4651;

    // 0x14006cc9b: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4715;

    // 0x14006ccda: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4779;

    // 0x14006cd19: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4843;

    // 0x14006cd58: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4907;

    // 0x14006cd94: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4969;

    // 0x14006ce16: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4210;

    // 0x14006ce22: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5138;

    // 0x14006ce64: mov qword ptr [rcx + r9], rdi
    *(uint8_t*)0x7fff001fecf7 = 0xe8;
    *(uint8_t*)0x7fff001fecf6 = 0x98;
    *(uint8_t*)0x7fff001fecf5 = 0xe3;
    *(uint8_t*)0x7fff001fecf4 = 0xc2;
    *(uint8_t*)0x7fff001fecf3 = 0xa4;
    *(uint8_t*)0x7fff001fecf2 = 0x98;
    *(uint8_t*)0x7fff001fecf1 = 0x88;
    *(uint64_t*)0x7fff001fecf0 = v5197;

    // 0x14006cf19: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t626;
    *(uint8_t*)0x7fff001fed76 = t627;
    *(uint8_t*)0x7fff001fed75 = t628;
    *(uint8_t*)0x7fff001fed74 = t629;
    *(uint8_t*)0x7fff001fed73 = t630;
    *(uint8_t*)0x7fff001fed72 = t631;
    *(uint8_t*)0x7fff001fed71 = t632;
    *(uint64_t*)0x7fff001fed70 = v4484;

    // 0x14006cf91: cmp rbx, rcx
    *(bytes<0>*)<sym> = t633;

    // 0x14006cf9c: and ecx, edi
    *(bytes<0>*)<sym> = t634;

    // 0x14006cfa1: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t635;
    *(uint8_t*)0x7fff001fedd6 = t636;
    *(uint8_t*)0x7fff001fedd5 = t637;
    *(uint8_t*)0x7fff001fedd4 = t638;
    *(uint8_t*)0x7fff001fedd3 = t639;
    *(uint8_t*)0x7fff001fedd2 = t640;
    *(uint8_t*)0x7fff001fedd1 = t641;
    *(uint64_t*)0x7fff001fedd0 = v5573;

    // 0x14006d090: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x99;
    *(uint8_t*)0x7fff001fee0e = 0x42;
    *(uint8_t*)0x7fff001fee0d = 0x82;
    *(uint8_t*)0x7fff001fee0c = 0xdd;
    *(uint8_t*)0x7fff001fee0b = 0x7;
    *(uint8_t*)0x7fff001fee0a = 0xf1;
    *(uint8_t*)0x7fff001fee09 = 0x79;
    *(uint64_t*)0x7fff001fee08 = v4051;

    // 0x14006d09a: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5871;

    // 0x14006d0c3: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5914;

    // 0x14006d0f9: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x6f;
    *(uint8_t*)0x7fff001fed86 = 0xc6;
    *(uint8_t*)0x7fff001fed85 = 0x16;
    *(uint8_t*)0x7fff001fed84 = 0x34;
    *(uint8_t*)0x7fff001fed83 = 0x8e;
    *(uint8_t*)0x7fff001fed82 = 0x2c;
    *(uint8_t*)0x7fff001fed81 = 0x9d;
    *(uint64_t*)0x7fff001fed80 = v5985;

    // 0x14006d1b1: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xc9;
    *(uint8_t*)0x7fff001feda6 = 0x94;
    *(uint8_t*)0x7fff001feda5 = 0xe0;
    *(uint8_t*)0x7fff001feda4 = 0x62;
    *(uint8_t*)0x7fff001feda3 = 0x1a;
    *(uint8_t*)0x7fff001feda2 = 0x96;
    *(uint8_t*)0x7fff001feda1 = 0x4a;
    *(uint64_t*)0x7fff001feda0 = v6196;

    // 0x14006d1cf: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x9c;
    *(uint8_t*)0x7fff001fed9e = 0x30;
    *(uint8_t*)0x7fff001fed9d = 0x15;
    *(uint8_t*)0x7fff001fed9c = 0xa1;
    *(uint8_t*)0x7fff001fed9b = 0xbf;
    *(uint8_t*)0x7fff001fed9a = 0xb9;
    *(uint8_t*)0x7fff001fed99 = 0x7b;
    *(uint64_t*)0x7fff001fed98 = v6236;

    // 0x14006d1f0: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6275;

    // 0x14006d245: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x39;
    *(uint8_t*)0x7fff001fedb6 = 0x7d;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xdd;
    *(uint8_t*)0x7fff001fedb3 = 0x30;
    *(uint8_t*)0x7fff001fedb2 = 0x16;
    *(uint8_t*)0x7fff001fedb1 = 0x52;
    *(uint64_t*)0x7fff001fedb0 = v6379;

    // 0x14006d27a: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6443;

    // 0x14006d288: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0xed;
    *(uint8_t*)0x7fff001fed7e = 0x8f;
    *(uint8_t*)0x7fff001fed7d = 0x3d;
    *(uint8_t*)0x7fff001fed7c = 0x30;
    *(uint8_t*)0x7fff001fed7b = 0xa2;
    *(uint8_t*)0x7fff001fed7a = 0x7;
    *(uint8_t*)0x7fff001fed79 = 0x3c;
    *(uint64_t*)0x7fff001fed78 = v6472;

    // 0x14006d377: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6742;

    // 0x14006d3c4: cmp rax, rcx
    *(bytes<0>*)<sym> = t642;

    // 0x14006d3e3: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x14006d401: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t643;
    *(uint8_t*)0x7fff001fee16 = t644;
    *(uint8_t*)0x7fff001fee15 = t645;
    *(uint8_t*)0x7fff001fee14 = t646;
    *(uint8_t*)0x7fff001fee13 = t647;
    *(uint8_t*)0x7fff001fee12 = t648;
    *(uint8_t*)0x7fff001fee11 = t649;
    *(uint64_t*)0x7fff001fee10 = v6921;

    // 0x14006d43f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t650;
    *(uint8_t*)0x7fff001fedae = t651;
    *(uint8_t*)0x7fff001fedad = t652;
    *(uint8_t*)0x7fff001fedac = t653;
    *(uint8_t*)0x7fff001fedab = t654;
    *(uint8_t*)0x7fff001fedaa = t655;
    *(uint8_t*)0x7fff001feda9 = t656;
    *(uint64_t*)0x7fff001feda8 = v7013;

    // 0x14006d44f: mov ecx, edx
    *(bytes<0>*)<sym> = t657;

    // 0x14006d451: and ecx, eax
    *(bytes<0>*)<sym> = t658;

    // 0x14006d453: add ecx, ecx
    *(bytes<0>*)<sym> = t659;

    // 0x14006d455: lea ebx, [rdx + rax]
    *(bytes<0>*)<sym> = t660;

    // 0x14006d45d: and ebx, esi
    *(bytes<0>*)<sym> = t661;

    // 0x14006d45f: neg ecx
    *(bytes<0>*)<sym> = t662;

    // 0x14006d461: add ecx, edx
    *(bytes<0>*)<sym> = t663;

    // 0x14006d463: add ecx, 0x3f22609
    *(bytes<0>*)<sym> = t664;

    // 0x14006d469: and ecx, esi
    *(bytes<0>*)<sym> = t665;

    // 0x14006d47c: and r8d, 0xaf15b7a
    *(bytes<0>*)<sym> = t666;

    // 0x14006d485: cmp ebx, eax
    *(bytes<0>*)<sym> = t667;

    // 0x14006d48c: cmp ecx, ebx
    *(bytes<0>*)<sym> = t668;

    // 0x14006d492: add r9d, edx
    *(bytes<0>*)<sym> = t669;

    // 0x14006d49b: lea ebx, [r9 + r10]
    *(bytes<0>*)<sym> = t670;

    // 0x14006d4a1: and eax, esi
    *(bytes<0>*)<sym> = t671;

    // 0x14006d4a3: sub ebx, r8d
    *(bytes<0>*)<sym> = t672;

    // 0x14006d4a6: sub ebx, edi
    *(bytes<0>*)<sym> = t673;

    // 0x14006d4a8: and esi, ebx
    *(bytes<0>*)<sym> = t674;

    // 0x14006d4c3: cmp eax, r10d
    *(bytes<0>*)<sym> = t675;

    // 0x14006d4ca: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = t676;

    // 0x14006d4db: cmp esi, eax
    *(bytes<0>*)<sym> = t677;

    // 0x14006d4e0: or r8d, edi
    *(bytes<0>*)<sym> = t678;

    // 0x14006d4e3: neg r8d
    *(bytes<0>*)<sym> = t679;

    // 0x14006d4e6: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = t680;

    // 0x14006d50f: movzx eax, dl
    *(bytes<0>*)<sym> = t681;
    *(bytes<0>*)<sym> = t682;

    // 0x14006d521: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7401;

    // 0x14006d56b: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6903;

    // 0x14006d5b4: mov qword ptr [r13], r11
    *(uint8_t*)0x7fff001fee47 = t683;
    *(uint8_t*)0x7fff001fee46 = t684;
    *(uint8_t*)0x7fff001fee45 = t685;
    *(uint8_t*)0x7fff001fee44 = t686;
    *(uint8_t*)0x7fff001fee43 = t687;
    *(uint8_t*)0x7fff001fee42 = t688;
    *(uint8_t*)0x7fff001fee41 = t689;
    *(uint64_t*)0x7fff001fee40 = v7021;

    // 0x14006d5b8: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t690;
    *(uint8_t*)0x7fff001fee4e = t691;
    *(uint8_t*)0x7fff001fee4d = t692;
    *(uint8_t*)0x7fff001fee4c = t693;
    *(uint8_t*)0x7fff001fee4b = t694;
    *(uint8_t*)0x7fff001fee4a = t695;
    *(uint8_t*)0x7fff001fee49 = t696;
    *(uint64_t*)0x7fff001fee48 = v7534;

    // 0x14006d5d3: mov qword ptr [r13 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v7643;

    // 0x14006d5ef: mov qword ptr [r13 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v7678;

    // 0x14006d60b: mov qword ptr [r13 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7713;

    // 0x14006d695: mov qword ptr [r13 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v7889;

    // 0x14006d6b1: mov qword ptr [r13 + 0xf8], rcx
    *(uint64_t*)0x7fff001fef38 = v7924;

    // 0x14006d6d0: mov qword ptr [r13 + 0x120], rcx
    *(uint64_t*)0x7fff001fef60 = v7959;

    // 0x14006d6fd: mov qword ptr [r13 + 0x128], rcx
    *(uint64_t*)0x7fff001fef68 = v8001;

    // 0x14006d719: mov qword ptr [r13 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v8032;

    // 0x14006d735: mov qword ptr [r13 + 0x158], rax
    *(uint64_t*)0x7fff001fef98 = v8067;

    // 0x14006d842: mov qword ptr [r13 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t697;
    *(uint8_t*)0x7fff001fefb6 = t698;
    *(uint8_t*)0x7fff001fefb5 = t699;
    *(uint8_t*)0x7fff001fefb4 = t700;
    *(uint8_t*)0x7fff001fefb3 = t701;
    *(uint8_t*)0x7fff001fefb2 = t702;
    *(uint8_t*)0x7fff001fefb1 = t703;
    *(uint64_t*)0x7fff001fefb0 = v8363;

    // 0x14006d86d: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8414;

    // 0x14006d8b0: mov qword ptr [r13 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8486;

    // 0x14006d8ea: mov qword ptr [r13 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8541;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v8690;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x0;
    *(uint8_t*)0x7fff001ff1ec = 0x0;
    *(uint8_t*)0x7fff001ff1eb = 0x0;
    *(uint8_t*)0x7fff001ff1ea = 0x0;
    *(uint8_t*)0x7fff001ff1e9 = 0x0;
    *(uint128_t*)0x7fff001ff1e8 = 0x0;
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint8_t*)0x7fff001ff1e0 = 0x0;
    *(uint8_t*)0x7fff001ff1df = 0x0;
    *(uint8_t*)0x7fff001ff1de = 0x0;
    *(uint8_t*)0x7fff001ff1dd = 0x0;
    *(uint8_t*)0x7fff001ff1dc = 0x0;
    *(uint8_t*)0x7fff001ff1db = 0x0;
    *(uint8_t*)0x7fff001ff1da = 0x0;
    *(uint8_t*)0x7fff001ff1d9 = 0x0;
    *(uint128_t*)0x7fff001ff1d8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t704;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1d7 = v2644;
    *(uint8_t*)0x7fff001ff1d6 = v2645;
    *(uint8_t*)0x7fff001ff1d5 = v2646;
    *(uint8_t*)0x7fff001ff1d4 = v2647;
    *(uint8_t*)0x7fff001ff1d3 = v2648;
    *(uint8_t*)0x7fff001ff1d2 = v2649;
    *(uint8_t*)0x7fff001ff1d1 = v2650;
    *(uint8_t*)0x7fff001ff1d0 = v2651;
    *(uint8_t*)0x7fff001ff1cf = v8372;
    *(uint8_t*)0x7fff001ff1ce = v8373;
    *(uint8_t*)0x7fff001ff1cd = v8374;
    *(uint8_t*)0x7fff001ff1cc = v8375;
    *(uint8_t*)0x7fff001ff1cb = v8376;
    *(uint8_t*)0x7fff001ff1ca = v8377;
    *(uint8_t*)0x7fff001ff1c9 = v8378;
    *(uint128_t*)0x7fff001ff1c8 = v8776;
    *(uint8_t*)0x7fff001ff1c7 = 0x0;
    *(uint8_t*)0x7fff001ff1c6 = 0x0;
    *(uint8_t*)0x7fff001ff1c5 = 0x0;
    *(uint8_t*)0x7fff001ff1c4 = 0x0;
    *(uint8_t*)0x7fff001ff1c3 = 0x0;
    *(uint8_t*)0x7fff001ff1c2 = 0x0;
    *(uint8_t*)0x7fff001ff1c1 = 0x0;
    *(uint8_t*)0x7fff001ff1c0 = 0x0;
    *(uint8_t*)0x7fff001ff1bf = 0x0;
    *(uint8_t*)0x7fff001ff1be = 0x0;
    *(uint8_t*)0x7fff001ff1bd = 0x0;
    *(uint8_t*)0x7fff001ff1bc = 0x0;
    *(uint8_t*)0x7fff001ff1bb = 0x0;
    *(uint8_t*)0x7fff001ff1ba = 0x0;
    *(uint8_t*)0x7fff001ff1b9 = 0x0;
    *(uint128_t*)0x7fff001ff1b8 = 0x0;
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint8_t*)0x7fff001ff1b0 = 0x0;
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint128_t*)0x7fff001ff1a8 = 0x0;
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint8_t*)0x7fff001ff1a0 = 0x0;
    *(uint8_t*)0x7fff001ff19f = 0x0;
    *(uint8_t*)0x7fff001ff19e = 0x0;
    *(uint8_t*)0x7fff001ff19d = 0x0;
    *(uint8_t*)0x7fff001ff19c = 0x0;
    *(uint8_t*)0x7fff001ff19b = 0x0;
    *(uint8_t*)0x7fff001ff19a = 0x0;
    *(uint8_t*)0x7fff001ff199 = 0x0;
    *(uint128_t*)0x7fff001ff198 = 0x0;
    *(uint8_t*)0x7fff001ff197 = 0x0;
    *(uint8_t*)0x7fff001ff196 = 0x0;
    *(uint8_t*)0x7fff001ff195 = 0x0;
    *(uint8_t*)0x7fff001ff194 = 0x0;
    *(uint8_t*)0x7fff001ff193 = 0x0;
    *(uint8_t*)0x7fff001ff192 = 0x0;
    *(uint8_t*)0x7fff001ff191 = 0x0;
    *(uint8_t*)0x7fff001ff190 = 0x0;
    *(uint8_t*)0x7fff001ff18f = 0x0;
    *(uint8_t*)0x7fff001ff18e = 0x0;
    *(uint8_t*)0x7fff001ff18d = 0x0;
    *(uint8_t*)0x7fff001ff18c = 0x0;
    *(uint8_t*)0x7fff001ff18b = 0x0;
    *(uint8_t*)0x7fff001ff18a = 0x0;
    *(uint8_t*)0x7fff001ff189 = 0x0;
    *(uint128_t*)0x7fff001ff188 = 0x0;
    *(uint8_t*)0x7fff001ff17f = 0x0;
    *(uint8_t*)0x7fff001ff17e = 0x0;
    *(uint8_t*)0x7fff001ff17d = 0x0;
    *(uint8_t*)0x7fff001ff17c = 0x0;
    *(uint8_t*)0x7fff001ff17b = 0x0;
    *(uint8_t*)0x7fff001ff17a = 0x0;
    *(uint8_t*)0x7fff001ff179 = 0x0;
    *(uint128_t*)0x7fff001ff178 = 0x0;
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint8_t*)0x7fff001ff170 = 0x0;
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint128_t*)0x7fff001ff168 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t705;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff167 = v2494;
    *(uint8_t*)0x7fff001ff166 = v2495;
    *(uint8_t*)0x7fff001ff165 = v2496;
    *(uint8_t*)0x7fff001ff164 = v2497;
    *(uint8_t*)0x7fff001ff163 = v2498;
    *(uint8_t*)0x7fff001ff162 = v2499;
    *(uint8_t*)0x7fff001ff161 = v2500;
    *(uint8_t*)0x7fff001ff15f = v2483;
    *(uint8_t*)0x7fff001ff15e = v2484;
    *(uint8_t*)0x7fff001ff15d = v2485;
    *(uint8_t*)0x7fff001ff15c = v2486;
    *(uint8_t*)0x7fff001ff15b = v2487;
    *(uint8_t*)0x7fff001ff15a = v2488;
    *(uint8_t*)0x7fff001ff159 = v2489;
    *(uint128_t*)0x7fff001ff158 = v8987;
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint8_t*)0x7fff001ff150 = 0x0;
    *(uint128_t*)0x7fff001ff148 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t706;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff147 = v2450;
    *(uint8_t*)0x7fff001ff146 = v2451;
    *(uint8_t*)0x7fff001ff145 = v2452;
    *(uint8_t*)0x7fff001ff144 = v2453;
    *(uint8_t*)0x7fff001ff143 = v2454;
    *(uint8_t*)0x7fff001ff142 = v2455;
    *(uint8_t*)0x7fff001ff141 = v2456;
    *(uint8_t*)0x7fff001ff13f = v2431;
    *(uint8_t*)0x7fff001ff13e = v2432;
    *(uint8_t*)0x7fff001ff13d = v2433;
    *(uint8_t*)0x7fff001ff13c = v2434;
    *(uint8_t*)0x7fff001ff13b = v2435;
    *(uint8_t*)0x7fff001ff13a = v2436;
    *(uint8_t*)0x7fff001ff139 = v2437;
    *(uint128_t*)0x7fff001ff138 = v9048;
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint8_t*)0x7fff001ff130 = 0x0;
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint128_t*)0x7fff001ff128 = 0x0;
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint8_t*)0x7fff001ff120 = 0x0;
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x1;
    *(uint8_t*)0x7fff001ff11b = 0x40;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x3d;
    *(uint128_t*)0x7fff001ff118 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint8_t*)0x7fff001ff110 = 0x0;
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint128_t*)0x7fff001ff108 = 0x0;
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x7f;
    *(uint8_t*)0x7fff001ff104 = 0xff;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x1f;
    *(uint8_t*)0x7fff001ff101 = 0xf0;
    *(uint8_t*)0x7fff001ff100 = 0x0;
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint128_t*)0x7fff001ff0f8 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint8_t*)0x7fff001ff0f0 = 0x0;
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint128_t*)0x7fff001ff0e8 = 0x2;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint8_t*)0x7fff001ff0e0 = 0x0;
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint128_t*)0x7fff001ff0d8 = 0x0;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint8_t*)0x7fff001ff0d0 = 0x0;
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint128_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint8_t*)0x7fff001ff0c0 = 0x0;
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t707;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff097 = v2143;
    *(uint8_t*)0x7fff001ff096 = v2144;
    *(uint8_t*)0x7fff001ff095 = v2145;
    *(uint8_t*)0x7fff001ff094 = v2146;
    *(uint8_t*)0x7fff001ff093 = v2147;
    *(uint8_t*)0x7fff001ff092 = v2148;
    *(uint8_t*)0x7fff001ff091 = v2149;
    *(uint8_t*)0x7fff001ff090 = v2150;
    *(uint8_t*)0x7fff001ff08f = v2124;
    *(uint8_t*)0x7fff001ff08e = v2125;
    *(uint8_t*)0x7fff001ff08d = v2126;
    *(uint8_t*)0x7fff001ff08c = v2127;
    *(uint8_t*)0x7fff001ff08b = v2128;
    *(uint8_t*)0x7fff001ff08a = v2129;
    *(uint8_t*)0x7fff001ff089 = v2130;
    *(uint128_t*)0x7fff001ff088 = v9379;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t708;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = v7602;
    *(uint8_t*)0x7fff001ff066 = v7603;
    *(uint8_t*)0x7fff001ff065 = v7604;
    *(uint8_t*)0x7fff001ff064 = v7605;
    *(uint8_t*)0x7fff001ff063 = v7606;
    *(uint8_t*)0x7fff001ff062 = v7607;
    *(uint8_t*)0x7fff001ff061 = v7608;
    *(uint8_t*)0x7fff001ff05f = v7591;
    *(uint8_t*)0x7fff001ff05e = v7592;
    *(uint8_t*)0x7fff001ff05d = v7593;
    *(uint8_t*)0x7fff001ff05c = v7594;
    *(uint8_t*)0x7fff001ff05b = v7595;
    *(uint8_t*)0x7fff001ff05a = v7596;
    *(uint8_t*)0x7fff001ff059 = v7597;
    *(uint128_t*)0x7fff001ff058 = v9470;

    // 0x1400d5a9e: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001ff05f = t709;
    *(uint8_t*)0x7fff001ff05e = t710;
    *(uint8_t*)0x7fff001ff05d = t711;
    *(uint8_t*)0x7fff001ff05c = t712;
    *(uint8_t*)0x7fff001ff05b = t713;
    *(uint8_t*)0x7fff001ff05a = t714;
    *(uint8_t*)0x7fff001ff059 = t715;
    *(uint64_t*)0x7fff001ff058 = v9525;

    // 0x1400d5aaf: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff1ff = t716;
    *(uint8_t*)0x7fff001ff1fe = t717;
    *(uint8_t*)0x7fff001ff1fd = t718;
    *(uint8_t*)0x7fff001ff1fc = t719;
    *(uint8_t*)0x7fff001ff1fb = t720;
    *(uint8_t*)0x7fff001ff1fa = t721;
    *(uint8_t*)0x7fff001ff1f9 = t722;
    *(uint64_t*)0x7fff001ff1f8 = v9546;

    // 0x1420b7828: push rbp
    *(uint8_t*)0x7fff001ff047 = t723;
    *(uint8_t*)0x7fff001ff046 = t724;
    *(uint8_t*)0x7fff001ff045 = t725;
    *(uint8_t*)0x7fff001ff044 = t726;
    *(uint8_t*)0x7fff001ff043 = t727;
    *(uint8_t*)0x7fff001ff042 = t728;
    *(uint8_t*)0x7fff001ff041 = t729;
    *(uint64_t*)0x7fff001ff040 = v8686;

    // 0x1420b7853: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001ff008 = v9624;

    // 0x1420b7859: cmp r15d, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b7873: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v9685;

    // 0x1420b7877: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b78a7: cmp r13, rax
    *(bytes<0>*)<sym> = t730;

    // 0x1420b78bb: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001ff037 = t731;
    *(uint8_t*)0x7fff001ff036 = t732;
    *(uint8_t*)0x7fff001ff035 = t733;
    *(uint8_t*)0x7fff001ff034 = t734;
    *(uint8_t*)0x7fff001ff033 = t735;
    *(uint8_t*)0x7fff001ff032 = t736;
    *(uint8_t*)0x7fff001ff031 = t737;
    *(uint64_t*)0x7fff001ff030 = v9781;

    // 0x1420b78ce: cmp r13, rax
    *(bytes<0>*)<sym> = t738;

    // 0x1420b78dc: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001ff038 = v9817;

    // 0x1420b7955: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint64_t*)0x7fff001ff010 = v9834;

    // 0x1420b797b: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fefe8 = v9919;

    // 0x1420b79d0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b79dd: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001ff020 = v10127;

    // 0x1420b79ed: cmp r13, rcx
    *(bytes<0>*)<sym> = t739;

    // 0x1420b79f3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001ff028 = v10162;

    // 0x1420b7a69: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v9607;

    // 0x1420b7a95: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001feff8 = v10262;

    // 0x1420b7ae5: mov eax, r13d
    *(bytes<0>*)<sym> = t740;

    // 0x1420b7aeb: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001ff018 = v9796;

    // 0x1420b7aef: and eax, edx
    *(bytes<0>*)<sym> = t741;

    // 0x1420b7af1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fefcf = t742;
    *(uint8_t*)0x7fff001fefce = t743;
    *(uint8_t*)0x7fff001fefcd = t744;
    *(uint8_t*)0x7fff001fefcc = t745;
    *(uint8_t*)0x7fff001fefcb = t746;
    *(uint8_t*)0x7fff001fefca = t747;
    *(uint8_t*)0x7fff001fefc9 = t748;
    *(uint64_t*)0x7fff001fefc8 = v10473;

    // 0x1420b7b38: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x7f;
    *(uint8_t*)0x7fff001fefac = 0xff;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x1f;
    *(uint8_t*)0x7fff001fefa9 = 0xf0;
    *(uint64_t*)0x7fff001fefa8 = v9502;

    // 0x1420b7bf2: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v10779;

    // 0x1420b7bfd: mov ebx, eax
    *(bytes<0>*)<sym> = t749;

    // 0x1420b7bff: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fefc7 = t750;
    *(uint8_t*)0x7fff001fefc6 = t751;
    *(uint8_t*)0x7fff001fefc5 = t752;
    *(uint8_t*)0x7fff001fefc4 = t753;
    *(uint8_t*)0x7fff001fefc3 = t754;
    *(uint8_t*)0x7fff001fefc2 = t755;
    *(uint8_t*)0x7fff001fefc1 = t756;
    *(uint64_t*)0x7fff001fefc0 = v9609;

    // 0x1420b7c7f: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fef8f = t757;
    *(uint8_t*)0x7fff001fef8e = t758;
    *(uint8_t*)0x7fff001fef8d = t759;
    *(uint8_t*)0x7fff001fef8c = t760;
    *(uint8_t*)0x7fff001fef8b = t761;
    *(uint8_t*)0x7fff001fef8a = t762;
    *(uint8_t*)0x7fff001fef89 = t763;
    *(uint64_t*)0x7fff001fef88 = v10836;

    // 0x1420b7cb5: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fef5f = t764;
    *(uint8_t*)0x7fff001fef5e = t765;
    *(uint8_t*)0x7fff001fef5d = t766;
    *(uint8_t*)0x7fff001fef5c = t767;
    *(uint8_t*)0x7fff001fef5b = t768;
    *(uint8_t*)0x7fff001fef5a = t769;
    *(uint8_t*)0x7fff001fef59 = t770;
    *(uint64_t*)0x7fff001fef58 = v10885;

    // 0x1420b7ccf: and esi, eax
    *(bytes<0>*)<sym> = t771;

    // 0x1420b7cd1: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001fefb7 = t772;
    *(uint8_t*)0x7fff001fefb6 = t773;
    *(uint8_t*)0x7fff001fefb5 = t774;
    *(uint8_t*)0x7fff001fefb4 = t775;
    *(uint8_t*)0x7fff001fefb3 = t776;
    *(uint8_t*)0x7fff001fefb2 = t777;
    *(uint8_t*)0x7fff001fefb1 = t778;
    *(uint64_t*)0x7fff001fefb0 = v11055;

    // 0x1420b7cdc: mov r8d, eax
    *(bytes<0>*)<sym> = t779;

    // 0x1420b7d22: cmp r14, rcx
    *(bytes<0>*)<sym> = t780;

    // 0x1420b7d2f: movzx ecx, r9b
    *(bytes<0>*)<sym> = t781;
    *(bytes<0>*)<sym> = t782;

    // 0x1420b7d33: and r10d, ecx
    *(bytes<0>*)<sym> = t783;

    // 0x1420b7d36: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fefd7 = t784;
    *(uint8_t*)0x7fff001fefd6 = t785;
    *(uint8_t*)0x7fff001fefd5 = t786;
    *(uint8_t*)0x7fff001fefd4 = t787;
    *(uint8_t*)0x7fff001fefd3 = t788;
    *(uint8_t*)0x7fff001fefd2 = t789;
    *(uint8_t*)0x7fff001fefd1 = t790;
    *(uint64_t*)0x7fff001fefd0 = v11176;

    // 0x1420b7d3a: movzx ecx, bl
    *(bytes<0>*)<sym> = t791;
    *(bytes<0>*)<sym> = t792;

    // 0x1420b7d3d: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fefe7 = t793;
    *(uint8_t*)0x7fff001fefe6 = t794;
    *(uint8_t*)0x7fff001fefe5 = t795;
    *(uint8_t*)0x7fff001fefe4 = t796;
    *(uint8_t*)0x7fff001fefe3 = t797;
    *(uint8_t*)0x7fff001fefe2 = t798;
    *(uint8_t*)0x7fff001fefe1 = t799;
    *(uint64_t*)0x7fff001fefe0 = v11196;

    // 0x1420b7d41: movzx eax, r8b
    *(bytes<0>*)<sym> = t800;
    *(bytes<0>*)<sym> = t801;

    // 0x1420b7d45: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fef67 = t802;
    *(uint8_t*)0x7fff001fef66 = t803;
    *(uint8_t*)0x7fff001fef65 = t804;
    *(uint8_t*)0x7fff001fef64 = t805;
    *(uint8_t*)0x7fff001fef63 = t806;
    *(uint8_t*)0x7fff001fef62 = t807;
    *(uint8_t*)0x7fff001fef61 = t808;
    *(uint64_t*)0x7fff001fef60 = v11211;

    // 0x1420b7d52: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fef27 = t809;
    *(uint8_t*)0x7fff001fef26 = t810;
    *(uint8_t*)0x7fff001fef25 = t811;
    *(uint8_t*)0x7fff001fef24 = t812;
    *(uint8_t*)0x7fff001fef23 = t813;
    *(uint8_t*)0x7fff001fef22 = t814;
    *(uint8_t*)0x7fff001fef21 = t815;
    *(uint64_t*)0x7fff001fef20 = v11226;

    // 0x1420b7d63: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fef2f = t816;
    *(uint8_t*)0x7fff001fef2e = t817;
    *(uint8_t*)0x7fff001fef2d = t818;
    *(uint8_t*)0x7fff001fef2c = t819;
    *(uint8_t*)0x7fff001fef2b = t788;
    *(uint8_t*)0x7fff001fef2a = t789;
    *(uint8_t*)0x7fff001fef29 = t790;
    *(uint64_t*)0x7fff001fef28 = v11253;

    // 0x1420b7d70: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t820;
    *(uint8_t*)0x7fff001fef46 = t821;
    *(uint8_t*)0x7fff001fef45 = t822;
    *(uint8_t*)0x7fff001fef44 = t823;
    *(uint8_t*)0x7fff001fef43 = t824;
    *(uint8_t*)0x7fff001fef42 = t825;
    *(uint8_t*)0x7fff001fef41 = t826;
    *(uint64_t*)0x7fff001fef40 = v11278;

    // 0x1420b7da1: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v11314;

    // 0x1420b7dbb: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fefdf = t827;
    *(uint8_t*)0x7fff001fefde = t828;
    *(uint8_t*)0x7fff001fefdd = t829;
    *(uint8_t*)0x7fff001fefdc = t830;
    *(uint8_t*)0x7fff001fefdb = t831;
    *(uint8_t*)0x7fff001fefda = t832;
    *(uint8_t*)0x7fff001fefd9 = t833;
    *(uint64_t*)0x7fff001fefd8 = v11335;

    // 0x1420b7dc3: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fef6f = t834;
    *(uint8_t*)0x7fff001fef6e = t835;
    *(uint8_t*)0x7fff001fef6d = t836;
    *(uint8_t*)0x7fff001fef6c = t837;
    *(uint8_t*)0x7fff001fef6b = t838;
    *(uint8_t*)0x7fff001fef6a = t839;
    *(uint8_t*)0x7fff001fef69 = t840;
    *(uint64_t*)0x7fff001fef68 = v11348;

    // 0x1420b7dd5: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v11363;

    // 0x1420b7dea: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x40;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x3d;
    *(uint64_t*)0x7fff001fef90 = v11378;

    // 0x1420b7df8: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fefa7 = t841;
    *(uint8_t*)0x7fff001fefa6 = t842;
    *(uint8_t*)0x7fff001fefa5 = t843;
    *(uint8_t*)0x7fff001fefa4 = t844;
    *(uint8_t*)0x7fff001fefa3 = t845;
    *(uint8_t*)0x7fff001fefa2 = t846;
    *(uint8_t*)0x7fff001fefa1 = t847;
    *(uint64_t*)0x7fff001fefa0 = v11391;

    // 0x1420b7e06: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001ff000 = v11404;

    // 0x1420b7e11: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fef3f = t848;
    *(uint8_t*)0x7fff001fef3e = t849;
    *(uint8_t*)0x7fff001fef3d = t850;
    *(uint8_t*)0x7fff001fef3c = t851;
    *(uint8_t*)0x7fff001fef3b = t852;
    *(uint8_t*)0x7fff001fef3a = t853;
    *(uint8_t*)0x7fff001fef39 = t854;
    *(uint64_t*)0x7fff001fef38 = v11417;

    // 0x1420b7e1f: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v11430;

    // 0x1420b7e2d: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11443;

    // 0x1420b7e48: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v11462;

    // 0x1420b7e78: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b7e80: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b7eaa: cmp r13d, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b7ec2: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b7eff: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001ff037 = t855;
    *(uint8_t*)0x7fff001ff036 = t856;
    *(uint8_t*)0x7fff001ff035 = t857;
    *(uint8_t*)0x7fff001ff034 = t858;
    *(uint8_t*)0x7fff001ff033 = t859;
    *(uint8_t*)0x7fff001ff032 = t860;
    *(uint8_t*)0x7fff001ff031 = t861;
    *(uint64_t*)0x7fff001ff030 = v11736;

    // 0x1420b7f0c: lea esi, [r15 + rdx]
    *(bytes<0>*)<sym> = t862;

    // 0x1420b7f17: mov r9d, edx
    *(bytes<0>*)<sym> = t862;

    // 0x1420b7f1a: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fef57 = t863;
    *(uint8_t*)0x7fff001fef56 = t864;
    *(uint8_t*)0x7fff001fef55 = t865;
    *(uint8_t*)0x7fff001fef54 = t866;
    *(uint8_t*)0x7fff001fef53 = t867;
    *(uint8_t*)0x7fff001fef52 = t868;
    *(uint8_t*)0x7fff001fef51 = t869;
    *(uint64_t*)0x7fff001fef50 = v11361;

    // 0x1420b7f21: and r9d, ebx
    *(bytes<0>*)<sym> = t870;

    // 0x1420b7f24: and r8d, ebx
    *(bytes<0>*)<sym> = t871;

    // 0x1420b7f27: and esi, ebx
    *(bytes<0>*)<sym> = t871;

    // 0x1420b7f29: mov ebx, edx
    *(bytes<0>*)<sym> = t862;

    // 0x1420b7f2b: shr ebx, 0x13
    *(bytes<0>*)<sym> = t872;

    // 0x1420b7f35: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b7f3c: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b7f43: sub r15d, edi
    *(bytes<0>*)<sym> = t873;

    // 0x1420b7f46: shl r15d, 0x13
    *(bytes<0>*)<sym> = t874;

    // 0x1420b7f4a: or r15d, esi
    *(bytes<0>*)<sym> = t875;

    // 0x1420b7f89: cmp r10, rdi
    *(bytes<0>*)<sym> = t876;

    // 0x1420b8007: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001ff00f = t877;
    *(uint8_t*)0x7fff001ff00e = t878;
    *(uint8_t*)0x7fff001ff00d = t879;
    *(uint8_t*)0x7fff001ff00c = t880;
    *(uint8_t*)0x7fff001ff00b = t881;
    *(uint8_t*)0x7fff001ff00a = t882;
    *(uint8_t*)0x7fff001ff009 = t883;
    *(uint64_t*)0x7fff001ff008 = v12100;

    // 0x1420b80a7: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b80ad: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x7c8ba93;

    // 0x1420b80e4: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b80f6: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x39f73d6;

    // 0x1420b8118: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001ff027 = 0xb4;
    *(uint8_t*)0x7fff001ff026 = 0x73;
    *(uint8_t*)0x7fff001ff025 = 0xee;
    *(uint8_t*)0x7fff001ff024 = 0x7a;
    *(uint8_t*)0x7fff001ff023 = 0xc7;
    *(uint8_t*)0x7fff001ff022 = 0xc8;
    *(uint8_t*)0x7fff001ff021 = 0xba;
    *(uint64_t*)0x7fff001ff020 = v12500;

    // 0x1420b8177: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fef7f = t884;
    *(uint8_t*)0x7fff001fef7e = t885;
    *(uint8_t*)0x7fff001fef7d = t886;
    *(uint8_t*)0x7fff001fef7c = t887;
    *(uint8_t*)0x7fff001fef7b = t888;
    *(uint8_t*)0x7fff001fef7a = t889;
    *(uint8_t*)0x7fff001fef79 = t890;
    *(uint64_t*)0x7fff001fef78 = v12609;

    // 0x1420b8258: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0xb;
    *(uint8_t*)0x7fff001ff01d = 0xfc;
    *(uint8_t*)0x7fff001ff01c = 0xd5;
    *(uint8_t*)0x7fff001ff01b = 0xde;
    *(uint8_t*)0x7fff001ff01a = 0x1d;
    *(uint8_t*)0x7fff001ff019 = 0x62;
    *(uint64_t*)0x7fff001ff018 = v12866;

    // 0x1420b829e: mov dword ptr [rcx + r13], r15d
    *(uint8_t*)0x7fff001fef13 = t891;
    *(uint8_t*)0x7fff001fef12 = t892;
    *(uint8_t*)0x7fff001fef11 = t893;
    *(uint32_t*)0x7fff001fef10 = v11895;

    // 0x1420b82b9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x768372a2fb973dbd;

    // 0x1420b82fb: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v13038;

    // 0x1420b836c: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001fefef = 0xf9;
    *(uint8_t*)0x7fff001fefee = 0x92;
    *(uint8_t*)0x7fff001fefed = 0x77;
    *(uint8_t*)0x7fff001fefec = 0x9e;
    *(uint8_t*)0x7fff001fefeb = 0xe9;
    *(uint8_t*)0x7fff001fefea = 0x1a;
    *(uint8_t*)0x7fff001fefe9 = 0x91;
    *(uint64_t*)0x7fff001fefe8 = v13189;

    // 0x1420b8431: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001ff02f = t894;
    *(uint8_t*)0x7fff001ff02e = t895;
    *(uint8_t*)0x7fff001ff02d = t896;
    *(uint8_t*)0x7fff001ff02c = t897;
    *(uint8_t*)0x7fff001ff02b = t898;
    *(uint8_t*)0x7fff001ff02a = t899;
    *(uint8_t*)0x7fff001ff029 = t900;
    *(uint64_t*)0x7fff001ff028 = v13413;

    // 0x1420b8435: mov eax, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t901;

    // 0x1420b8471: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fefd7 = t902;
    *(uint8_t*)0x7fff001fefd6 = t903;
    *(uint8_t*)0x7fff001fefd5 = t904;
    *(uint8_t*)0x7fff001fefd4 = t905;
    *(uint8_t*)0x7fff001fefd3 = t906;
    *(uint8_t*)0x7fff001fefd2 = t907;
    *(uint8_t*)0x7fff001fefd1 = t908;
    *(uint64_t*)0x7fff001fefd0 = v13517;

    // 0x1420b8498: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001ff03f = t909;
    *(uint8_t*)0x7fff001ff03e = t910;
    *(uint8_t*)0x7fff001ff03d = t911;
    *(uint8_t*)0x7fff001ff03c = t912;
    *(uint8_t*)0x7fff001ff03b = t913;
    *(uint8_t*)0x7fff001ff03a = t914;
    *(uint8_t*)0x7fff001ff039 = t915;
    *(uint64_t*)0x7fff001ff038 = v13589;

    // 0x1420b84f3: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b84fa: cmp eax, edx
    *(bytes<0>*)<sym> = 0x15882193;

    // 0x1420b851b: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b8535: mov qword ptr [rdx + rsi], r12
    *(uint8_t*)0x7fff001fef17 = t916;
    *(uint8_t*)0x7fff001fef16 = t917;
    *(uint8_t*)0x7fff001fef15 = t918;
    *(uint8_t*)0x7fff001fef14 = t919;
    *(uint8_t*)0x7fff001fef13 = t920;
    *(uint8_t*)0x7fff001fef12 = t921;
    *(uint8_t*)0x7fff001fef11 = t922;
    *(uint64_t*)0x7fff001fef10 = v13829;

    // 0x1420b853f: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b854f: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x1794374c;

    // 0x1420b855d: mov qword ptr [r10], rcx
    *(uint8_t*)0x7fff001ff05f = t923;
    *(uint8_t*)0x7fff001ff05e = t924;
    *(uint8_t*)0x7fff001ff05d = t925;
    *(uint8_t*)0x7fff001ff05c = t926;
    *(uint8_t*)0x7fff001ff05b = t927;
    *(uint8_t*)0x7fff001ff05a = t928;
    *(uint8_t*)0x7fff001ff059 = t929;
    *(uint64_t*)0x7fff001ff058 = v13890;

    // 0x1420b8560: mov qword ptr [r10 + 8], rdi
    *(uint8_t*)0x7fff001ff067 = t930;
    *(uint8_t*)0x7fff001ff066 = t931;
    *(uint8_t*)0x7fff001ff065 = t932;
    *(uint8_t*)0x7fff001ff064 = t933;
    *(uint8_t*)0x7fff001ff063 = t934;
    *(uint8_t*)0x7fff001ff062 = t935;
    *(uint8_t*)0x7fff001ff061 = t936;
    *(uint64_t*)0x7fff001ff060 = v13611;

    // 0x1420b85f6: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fefff = t937;
    *(uint8_t*)0x7fff001feffe = t938;
    *(uint8_t*)0x7fff001feffd = t939;
    *(uint8_t*)0x7fff001feffc = t940;
    *(uint8_t*)0x7fff001feffb = t941;
    *(uint8_t*)0x7fff001feffa = t942;
    *(uint8_t*)0x7fff001feff9 = t943;
    *(uint64_t*)0x7fff001feff8 = v14057;

    // 0x1420b860e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint64_t*)0x7fff001ff000 = v14090;

    // 0x1420b863b: mov qword ptr [r10 + 0x30], rax
    *(uint8_t*)0x7fff001ff08f = t944;
    *(uint8_t*)0x7fff001ff08e = t945;
    *(uint8_t*)0x7fff001ff08d = t946;
    *(uint8_t*)0x7fff001ff08c = t947;
    *(uint8_t*)0x7fff001ff08b = t948;
    *(uint8_t*)0x7fff001ff08a = t949;
    *(uint8_t*)0x7fff001ff089 = t950;
    *(uint64_t*)0x7fff001ff088 = v14168;

    // 0x1420b86b6: mov qword ptr [r10 + 0xe8], r8
    *(uint8_t*)0x7fff001ff147 = t951;
    *(uint8_t*)0x7fff001ff146 = t952;
    *(uint8_t*)0x7fff001ff145 = t953;
    *(uint8_t*)0x7fff001ff144 = t954;
    *(uint8_t*)0x7fff001ff143 = t955;
    *(uint8_t*)0x7fff001ff142 = t956;
    *(uint8_t*)0x7fff001ff141 = t957;
    *(uint64_t*)0x7fff001ff140 = v14273;

    // 0x1420b8736: mov qword ptr [r10 + 0xf0], rcx
    *(uint8_t*)0x7fff001ff14f = t958;
    *(uint8_t*)0x7fff001ff14e = t959;
    *(uint8_t*)0x7fff001ff14d = t960;
    *(uint8_t*)0x7fff001ff14c = t961;
    *(uint8_t*)0x7fff001ff14b = t962;
    *(uint8_t*)0x7fff001ff14a = t963;
    *(uint8_t*)0x7fff001ff149 = t964;
    *(uint64_t*)0x7fff001ff148 = v14405;

    // 0x1420b874a: mov eax, r15d
    *(bytes<0>*)<sym> = t965;

    // 0x1420b875f: movzx eax, al
    *(bytes<0>*)<sym> = t966;
    *(bytes<0>*)<sym> = t967;

    // 0x1420b8762: and eax, 1
    *(bytes<0>*)<sym> = t968;

    // 0x1420b8787: mov qword ptr [r10 + 0x100], rdx
    *(uint8_t*)0x7fff001ff15f = t969;
    *(uint8_t*)0x7fff001ff15e = t970;
    *(uint8_t*)0x7fff001ff15d = t971;
    *(uint8_t*)0x7fff001ff15c = t972;
    *(uint8_t*)0x7fff001ff15b = t973;
    *(uint8_t*)0x7fff001ff15a = t974;
    *(uint8_t*)0x7fff001ff159 = t975;
    *(uint64_t*)0x7fff001ff158 = v14512;

    // 0x1420b8795: mov qword ptr [r10 + 0x108], rax
    *(uint8_t*)0x7fff001ff167 = 0x0;
    *(uint8_t*)0x7fff001ff166 = 0x0;
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint64_t*)0x7fff001ff160 = v14531;

    // 0x1420b87c2: mov qword ptr [r10 + 0x128], rsi
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint64_t*)0x7fff001ff180 = v14564;

    // 0x1420b8841: mov qword ptr [r10 + 0x170], rsi
    *(uint8_t*)0x7fff001ff1cf = t976;
    *(uint8_t*)0x7fff001ff1ce = t977;
    *(uint8_t*)0x7fff001ff1cd = t978;
    *(uint8_t*)0x7fff001ff1cc = t979;
    *(uint8_t*)0x7fff001ff1cb = t980;
    *(uint8_t*)0x7fff001ff1ca = t981;
    *(uint8_t*)0x7fff001ff1c9 = t982;
    *(uint64_t*)0x7fff001ff1c8 = v14705;

    // 0x1420b887a: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001ff1f7 = t983;
    *(uint8_t*)0x7fff001ff1f6 = t984;
    *(uint8_t*)0x7fff001ff1f5 = t985;
    *(uint8_t*)0x7fff001ff1f4 = t986;
    *(uint8_t*)0x7fff001ff1f3 = t987;
    *(uint8_t*)0x7fff001ff1f2 = t988;
    *(uint8_t*)0x7fff001ff1f1 = t989;
    *(uint64_t*)0x7fff001ff1f0 = v14770;

    // 0x1420b888b: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff1ff = 0x4d;
    *(uint8_t*)0x7fff001ff1fe = 0xcf;
    *(uint8_t*)0x7fff001ff1fd = 0x6c;
    *(uint8_t*)0x7fff001ff1fc = 0xfc;
    *(uint8_t*)0x7fff001ff1fb = 0x6d;
    *(uint8_t*)0x7fff001ff1fa = 0xcb;
    *(uint8_t*)0x7fff001ff1f9 = 0xd8;
    *(uint64_t*)0x7fff001ff1f8 = v14789;

    // 0x1420b889c: mov qword ptr [r10 + 0x1a8], rax
    *(uint8_t*)0x7fff001ff207 = 0x5a;
    *(uint8_t*)0x7fff001ff206 = 0x8c;
    *(uint8_t*)0x7fff001ff205 = 0x1d;
    *(uint8_t*)0x7fff001ff204 = 0x3e;
    *(uint8_t*)0x7fff001ff203 = 0x6f;
    *(uint8_t*)0x7fff001ff202 = 0x15;
    *(uint8_t*)0x7fff001ff201 = 0xc3;
    *(uint64_t*)0x7fff001ff200 = v14802;

    // 0x1420b88b4: mov qword ptr [r10 + 0x1b0], rax
    *(uint8_t*)0x7fff001ff20f = t990;
    *(uint8_t*)0x7fff001ff20e = t991;
    *(uint8_t*)0x7fff001ff20d = t992;
    *(uint8_t*)0x7fff001ff20c = t993;
    *(uint8_t*)0x7fff001ff20b = t994;
    *(uint8_t*)0x7fff001ff20a = t995;
    *(uint8_t*)0x7fff001ff209 = t996;
    *(uint64_t*)0x7fff001ff208 = v14825;

    // 0x1403ed73a: call 0x14038d18e
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x1;
    *(uint8_t*)0x7fff001ff053 = 0x40;
    *(uint8_t*)0x7fff001ff052 = 0x3e;
    *(uint8_t*)0x7fff001ff051 = 0xd7;
    *(uint64_t*)0x7fff001ff050 = 0x1403ed73f;
```
