# Devirtualized pseudocode — chain driver_1403f9ba7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f9ba7` |
| seed | `0x9ef3bdf0a3b78d0` |
| insns_emulated | `1041` |
| expected_insns | `945` |
| halt_reason | `cpu_fault=3 (disasm='int 0x29' va=0x1400f8723)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1400f8723` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 929 |
| raw mem_writes | 1122 |
| stmts after lifting | 2051 |
| constant-only writes before fold | 1008 |
| constant-only writes after fold  | 1008 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 461 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xb7ee5fdb
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb0
   rip = 0x1400f8723
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2983)
    t2 = zext<?>(v2986)
    t3 = zext<?>(v2994)
    t4 = zext<?>(v3014)
    t5 = zext<?>(v3017)
    t6 = zext<?>(v3026)
    t7 = zext<?>(v3037)
    t8 = (v3058 >> 0x18)
    t9 = (v3067 >> 0x17)
   t10 = zext<?>(v3076)
   t11 = zext<?>(v3084)
   t12 = zext<?>(v3095)
   t13 = concat(0x0, ((v3112 == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v3120)
   t15 = zext<?>(v3131)
   t16 = concat(0x0, (((~(v3149) & ~(v3153)) == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v3157)
   t18 = zext<?>(v3179)
   t19 = zext<?>(v3195)
   t20 = (v3210 << 0x18)
   t21 = (v3212 | v3045)
   t22 = (v3239 >> 0x30)
   t23 = (v3226 >> 0x2f)
   t24 = zext<?>(v3255)
   t25 = zext<?>(v3263)
   t26 = zext<?>(v3272)
   t27 = concat(0x0, ((v3289 == 1) ? 0x1 : 0x0))
   t28 = concat(0x0, ((v3309 == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v3313)
   t30 = zext<?>(v3321)
   t31 = concat(0x0, (((~(v3338) & ~(v3342)) == 1) ? 0x1 : 0x0))
   t32 = zext<?>(v3353)
   t33 = concat(0x0, ((v3359 == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v3363)
   t35 = zext<?>(v3371)
   t36 = zext<?>(v3379)
   t37 = zext<?>(v3388)
   t38 = zext<?>(v3397)
   t39 = zext<?>(v3406)
   t40 = (v3407 << 0x30)
   t41 = (v3219 & v3422)
   t42 = (v3424 | v3415)
   t43 = (v3431 >> 0xd)
   t44 = (v4152 ^ v4148)
   t45 = (v4154 * v4148)
   t46 = (v4165 >> 0x3c)
   t47 = (v4174 >> 0x20)
   t48 = (v4176 >> (zext<64>(extract<7:0>(v4167)) & 0x3f))
   t49 = (v4183 ^ v4161)
   t50 = (v4215 * v4148)
   t51 = (v4228 ^ v4226)
   t52 = (v4232 * v4226)
   t53 = (v4243 >> 0x3c)
   t54 = (v4252 >> 0x20)
   t55 = (v4254 >> (zext<64>(extract<7:0>(v4245)) & 0x3f))
   t56 = (v4261 ^ v4239)
   t57 = (v4268 * v4226)
   t58 = (v4222 ^ v4275)
   t59 = (v4288 ^ v4286)
   t60 = (v4290 * v4286)
   t61 = (v4301 >> 0x3c)
   t62 = (v4310 >> 0x20)
   t63 = (v4312 >> (zext<64>(extract<7:0>(v4303)) & 0x3f))
   t64 = (v4326 + v4279)
   t65 = (v4319 ^ v4297)
   t66 = (v4336 * v4286)
   t67 = (v4343 ^ v4275)
   t68 = (v4356 ^ v4354)
   t69 = (v4358 * v4354)
   t70 = (v4369 >> 0x3c)
   t71 = (v4378 >> 0x20)
   t72 = (v4380 >> (zext<64>(extract<7:0>(v4371)) & 0x3f))
   t73 = (v4394 ^ v4347)
   t74 = (v4387 ^ v4365)
   t75 = (v4403 * v4354)
   t76 = (v4410 ^ v4275)
   t77 = (v4421 ^ v4414)
   t78 = (v4423 | v4396)
   t79 = concat(0x0, ((v4457 == 1) ? 0x1 : 0x0))
   t80 = (v4463 ^ v4461)
   t81 = (v4465 * v4461)
   t82 = (v4476 >> 0x3c)
   t83 = (v4485 >> 0x20)
   t84 = (v4487 >> (zext<64>(extract<7:0>(v4478)) & 0x3f))
   t85 = (v4494 ^ v4472)
   t86 = (v4501 * v4461)
   t87 = (v4508 ^ v4275)
   t88 = concat(0x0, ((v4534 == 1) ? 0x1 : 0x0))
   t89 = (v4544 ^ v4542)
   t90 = (v4546 * v4542)
   t91 = (v4557 >> 0x3c)
   t92 = (v4566 >> 0x20)
   t93 = (v4568 >> (zext<64>(extract<7:0>(v4559)) & 0x3f))
   t94 = zext<?>(v4703)
   t95 = (v4575 ^ v4553)
   t96 = (v4724 * v4542)
   t97 = (v4737 ^ v4735)
   t98 = (v4739 * v4735)
   t99 = (v4750 >> 0x3c)
  t100 = (v4759 >> 0x20)
  t101 = (v4761 >> (zext<64>(extract<7:0>(v4752)) & 0x3f))
  t102 = (v4768 ^ v4746)
  t103 = (v4775 * v4735)
  t104 = (v4731 ^ v4782)
  t105 = (v4795 ^ v4793)
  t106 = (v4797 * v4793)
  t107 = (v4808 >> 0x3c)
  t108 = (v4817 >> 0x20)
  t109 = (v4819 >> (zext<64>(extract<7:0>(v4810)) & 0x3f))
  t110 = (v4833 ^ v4786)
  t111 = (v4826 ^ v4804)
  t112 = (v4842 * v4793)
  t113 = (v4849 ^ v4782)
  t114 = (v4540 ^ v4860)
  t115 = (v4862 * v4860)
  t116 = (v4873 >> 0x3c)
  t117 = (v4882 >> 0x20)
  t118 = (v4884 >> (zext<64>(extract<7:0>(v4875)) & 0x3f))
  t119 = (v4898 ^ v4853)
  t120 = (v4900 | v4835)
  t121 = (v4891 ^ v4869)
  t122 = (v4914 * v4860)
  t123 = (v4921 ^ v4782)
  t124 = (v4932 ^ v4925)
  t125 = (v4328 * v4711)
  t126 = (v4984 - v4941)
  t127 = (v4934 | v4907)
  t128 = concat(0x0, ((v5003 == 0) ? 0x1 : 0x0))
  t129 = zext<?>(v5016)
  t130 = zext<?>(v5024)
  t131 = (v4994 + v4941)
  t132 = -(v5101)
  t133 = (v5130 * v5032)
  t134 = (v5180 + v5101)
  t135 = (v5374 - v5184)
  t136 = (v5599 - v5184)
  t137 = (v5601 - v5397)
  t138 = (v5621 ^ v5617)
  t139 = (v5623 * v5617)
  t140 = (v5634 >> 0x3c)
  t141 = (v5643 >> 0x20)
  t142 = (v5645 >> (zext<64>(extract<7:0>(v5636)) & 0x3f))
  t143 = (v5659 + v5609)
  t144 = (v5652 ^ v5630)
  t145 = (v5669 * v5617)
  t146 = (v5682 ^ v5680)
  t147 = (v5684 * v5680)
  t148 = (v5695 >> 0x3c)
  t149 = (v5704 >> 0x20)
  t150 = (v5706 >> (zext<64>(extract<7:0>(v5697)) & 0x3f))
  t151 = (v5713 ^ v5691)
  t152 = (v5720 * v5680)
  t153 = (v5676 ^ v5727)
  t154 = (v5738 ^ v5731)
  t155 = (v5749 ^ v5747)
  t156 = (v5751 * v5747)
  t157 = (v5762 >> 0x3c)
  t158 = (v5771 >> 0x20)
  t159 = (v5773 >> (zext<64>(extract<7:0>(v5764)) & 0x3f))
  t160 = (v5780 ^ v5758)
  t161 = (v5787 * v5747)
  t162 = (v5794 ^ v5727)
  t163 = (v5807 ^ v5805)
  t164 = (v5809 * v5805)
  t165 = (v5820 >> 0x3c)
  t166 = (v5829 >> 0x20)
  t167 = (v5831 >> (zext<64>(extract<7:0>(v5822)) & 0x3f))
  t168 = (v5845 ^ v5798)
  t169 = (v5847 | v5740)
  t170 = (v5838 ^ v5816)
  t171 = (v5861 * v5805)
  t172 = (v5868 ^ v5727)
  t173 = (v5879 ^ v5872)
  t174 = (v5903 + v5184)
  t175 = (v5913 - v5905)
  t176 = (v5881 | v5854)
  t177 = concat(0x0, ((v5952 == 1) ? 0x1 : 0x0))
  t178 = (v5958 ^ v5956)
  t179 = (v5960 * v5956)
  t180 = (v5971 >> 0x3c)
  t181 = (v5980 >> 0x20)
  t182 = (v5982 >> (zext<64>(extract<7:0>(v5973)) & 0x3f))
  t183 = zext<?>(v5998)
  t184 = zext<?>(v6007)
  t185 = zext<?>(v6016)
  t186 = zext<?>(v6025)
  t187 = (v5989 ^ v5967)
  t188 = (v6033 * v6040)
  t189 = (v6042 ^ v5727)
  t190 = (v6046 - v5184)
  t191 = (v6064 - v5397)
  t192 = (v6080 - v5936)
  t193 = (v6096 + v6088)
  t194 = (v5905 + v4593)
  t195 = (v6106 + v5936)
  t196 = (v6122 + v6114)
  t197 = (v6098 * v6026)
  t198 = (v6124 + v6132)
  t199 = (v4606 - v6189)
  t200 = (v6198 + v6206)
  t201 = concat(extract<63:8>(v6132), 0x0)
  t202 = concat(extract<63:8>(v6132), 0xa6)
  t203 = (v6241 * v6208)
  t204 = (v6189 + v6243)
  t205 = (v6249 - v6247)
  t206 = (v6179 + v6251)
  t207 = (v6273 - v6269)
  t208 = (v6275 - v6189)
  t209 = (v6208 - v6269)
  t210 = (v6291 - v6243)
  t211 = (v6283 - v6243)
  t212 = (v6321 + v6206)
  t213 = (v6269 + v6247)
  t214 = (v6353 + v6345)
  t215 = (v6363 | v5923)
  t216 = (v6329 * v6365)
  t217 = (v6355 + v6372)
  t218 = (v6393 - v6386)
  t219 = (v6395 + v6403)
  t220 = (v6413 * v6405)
  t221 = zext<?>(v6428)
  t222 = zext<?>(v6438)
  t223 = zext<?>(v6441)
  t224 = zext<?>(v6454)
  t225 = (v6442 << 0x18)
  t226 = (v6462 | v6469)
  t227 = zext<?>(v6478)
  t228 = concat(0x0, (((~(v6495) & ~(v6499)) == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v6503)
  t230 = zext<?>(v6512)
  t231 = zext<?>(v6523)
  t232 = zext<?>(v6531)
  t233 = zext<?>(v6540)
  t234 = concat(0x0, ((v6561 == 1) ? 0x1 : 0x0))
  t235 = zext<?>(v6565)
  t236 = concat(0x0, (((~(v6582) & ~(v6586)) == 1) ? 0x1 : 0x0))
  t237 = zext<?>(v6590)
  t238 = concat(extract<63:16>(v6591), (extract<15:0>(v6590) - zext<?>(v6600)))
  t239 = (v6471 & v6631)
  t240 = zext<?>(v6640)
  t241 = (v6641 << 0x30)
  t242 = (v6649 + v6656)
  t243 = (v6386 + v6415)
  t244 = (v6633 - v6666)
  t245 = (v6658 + v6674)
  t246 = (v6405 - v6415)
  t247 = (v6690 - v6698)
  t248 = (v6698 + v6666)
  t249 = (v6718 + v6710)
  t250 = (v6702 * v6365)
  t251 = (v6720 + v6728)
  t252 = (v6759 - v6751)
  t253 = (v6761 + v6769)
  t254 = (v6779 * v6771)
  t255 = (v6802 >> 0x3)
  t256 = (v6811 - v6751)
  t257 = (v6813 - v6781)
  t258 = (v6821 + v6769)
  t259 = (v6771 - v6781)
  t260 = (v6781 + v6751)
  t261 = (v6841 - v6837)
  t262 = (v6849 + v6837)
  t263 = (v6873 + v6865)
  t264 = (v6857 * v6365)
  t265 = (v6875 + v6883)
  t266 = concat(extract<63:8>(v6837), 0x0)
  t267 = concat(extract<63:8>(v6887), 0x1)
  t268 = concat(extract<63:8>(v6887), 0x0)
  t269 = -(v6995)
  t270 = (v6999 * v6988)
  t271 = (v7007 + v6995)
  t272 = (v7041 & v6800)
  t273 = (v7049 - v6804)
  t274 = (v7058 * v6988)
  t275 = (v7066 + v6804)
  t276 = (v7091 - v7089)
  t277 = (v6234 * v7093)
  t278 = (v7089 + v7101)
  t279 = (v7051 - v7105)
  t280 = (v7101 + v7125)
  t281 = (v7093 - v7129)
  t282 = (v7151 - v7121)
  t283 = (v7153 - v7125)
  t284 = (v7169 * v6365)
  t285 = (v7125 + v7121)
  t286 = (v7189 + v7177)
  t287 = (v7218 + v7216)
  t288 = (v7228 + v7220)
  t289 = (v7244 * v7268)
  t290 = (v7260 + v7270)
  t291 = (v7364 * v7366)
  t292 = (v7372 * v7366)
  t293 = (v7378 + v7374)
  t294 = (v7374 - v7388)
  t295 = (v7293 * v7392)
  t296 = (v7392 - v7400)
  t297 = (v7414 + v7404)
  t298 = (v7404 - v7424)
  t299 = (v7452 + v7442)
  t300 = (v7442 - v7462)
  t301 = (v7474 + v7466)
  t302 = (v7476 * v7268)
  t303 = (v7368 + v4107)
  t304 = (v7488 + v7388)
  t305 = (v7496 + v7412)
  t306 = (v7504 + v7424)
  t307 = (v7520 + v7462)
  t308 = (v7528 + v7484)
  t309 = (v7544 + v7536)
  t310 = (v7546 + v6924)
  t311 = (v7726 * v7724)
  t312 = (v7732 >> 0x20)
  t313 = (v7741 >> 0x3c)
  t314 = (v7734 >> (zext<64>(extract<7:0>(v7743)) & 0x3f))
  t315 = concat(v1055, v1053, v1051, v1049, v1047, v1045, v1043, v1041)
  t316 = (v7757 + 0x8)
  t317 = (v7728 ^ v7750)
  t318 = (v7778 * v7724)
  t319 = (v7785 ^ v7722)
  t320 = (v7796 * v7789)
  t321 = (v7802 ^ v7722)
  t322 = (v7804 ^ v7798)
  t323 = (v7818 * v7789)
  t324 = (v7824 - v7820)
  t325 = zext<?>(v7843)
  t326 = zext<?>(v7848)
  t327 = extract<63:56>(v2048)
  t328 = extract<55:48>(v2048)
  t329 = extract<47:40>(v2048)
  t330 = extract<39:32>(v2048)
  t331 = extract<31:24>(v2048)
  t332 = extract<23:16>(v2048)
  t333 = extract<15:8>(v2048)
  t334 = extract<63:56>(v2050)
  t335 = extract<55:48>(v2050)
  t336 = extract<47:40>(v2050)
  t337 = extract<39:32>(v2050)
  t338 = extract<31:24>(v2050)
  t339 = extract<23:16>(v2050)
  t340 = extract<15:8>(v2050)
  t341 = extract<63:56>(v2054)
  t342 = extract<55:48>(v2054)
  t343 = extract<47:40>(v2054)
  t344 = extract<39:32>(v2054)
  t345 = extract<31:24>(v2054)
  t346 = extract<23:16>(v2054)
  t347 = extract<15:8>(v2054)
  t348 = extract<63:56>(v2058)
  t349 = extract<55:48>(v2058)
  t350 = extract<47:40>(v2058)
  t351 = extract<39:32>(v2058)
  t352 = extract<31:24>(v2058)
  t353 = extract<23:16>(v2058)
  t354 = extract<15:8>(v2058)
  t355 = extract<63:56>(v2056)
  t356 = extract<55:48>(v2056)
  t357 = extract<47:40>(v2056)
  t358 = extract<39:32>(v2056)
  t359 = extract<31:24>(v2056)
  t360 = extract<23:16>(v2056)
  t361 = extract<15:8>(v2056)
  t362 = extract<63:56>(v2051)
  t363 = extract<55:48>(v2051)
  t364 = extract<47:40>(v2051)
  t365 = extract<39:32>(v2051)
  t366 = extract<31:24>(v2051)
  t367 = extract<23:16>(v2051)
  t368 = extract<15:8>(v2051)
  t369 = extract<63:56>(v2053)
  t370 = extract<55:48>(v2053)
  t371 = extract<47:40>(v2053)
  t372 = extract<39:32>(v2053)
  t373 = extract<31:24>(v2053)
  t374 = extract<23:16>(v2053)
  t375 = extract<15:8>(v2053)
  t376 = extract<63:56>(v2055)
  t377 = extract<55:48>(v2055)
  t378 = extract<47:40>(v2055)
  t379 = extract<39:32>(v2055)
  t380 = extract<31:24>(v2055)
  t381 = extract<23:16>(v2055)
  t382 = extract<15:8>(v2055)
  t383 = extract<63:56>(v2057)
  t384 = extract<55:48>(v2057)
  t385 = extract<47:40>(v2057)
  t386 = extract<39:32>(v2057)
  t387 = extract<31:24>(v2057)
  t388 = extract<23:16>(v2057)
  t389 = extract<15:8>(v2057)
  t390 = extract<63:56>(v2403)
  t391 = extract<55:48>(v2403)
  t392 = extract<47:40>(v2403)
  t393 = extract<39:32>(v2403)
  t394 = extract<31:24>(v2403)
  t395 = extract<23:16>(v2403)
  t396 = extract<15:8>(v2403)
  t397 = extract<63:56>(v2059)
  t398 = extract<55:48>(v2059)
  t399 = extract<47:40>(v2059)
  t400 = extract<39:32>(v2059)
  t401 = extract<31:24>(v2059)
  t402 = extract<23:16>(v2059)
  t403 = extract<15:8>(v2059)
  t404 = extract<63:56>(v2049)
  t405 = extract<55:48>(v2049)
  t406 = extract<47:40>(v2049)
  t407 = extract<39:32>(v2049)
  t408 = extract<31:24>(v2049)
  t409 = extract<23:16>(v2049)
  t410 = extract<15:8>(v2049)
  t411 = extract<31:0>(v2981)
  t412 = (v2983 & 0x658890)
  t413 = (v2986 + v2986)
  t414 = extract<63:56>(v2995)
  t415 = extract<55:48>(v2995)
  t416 = extract<47:40>(v2995)
  t417 = extract<39:32>(v2995)
  t418 = extract<31:24>(v2994)
  t419 = extract<23:16>(v2994)
  t420 = extract<15:8>(v2994)
  t421 = (v3014 - v2994)
  t422 = (v3017 + 0x658890)
  t423 = (v3026 & 0xffffff)
  t424 = extract<63:56>(v3038)
  t425 = extract<55:48>(v3038)
  t426 = extract<47:40>(v3038)
  t427 = extract<39:32>(v3038)
  t428 = extract<31:24>(v3037)
  t429 = extract<23:16>(v3037)
  t430 = extract<15:8>(v3037)
  t431 = (extract<31:0>(v3069) & 0x14e8b0)
  t432 = (extract<31:0>(v2792) + 0x658890)
  t433 = (v3084 & 0xffffff)
  t434 = (v3095 - 0x658890)
  t435 = (extract<31:0>(v3060) + extract<31:0>(v3118))
  t436 = (v3120 - v3076)
  t437 = (v3037 - v3095)
  t438 = (v3131 - extract<31:0>(v3155))
  t439 = extract<63:56>(v3158)
  t440 = extract<55:48>(v3158)
  t441 = extract<47:40>(v3158)
  t442 = extract<39:32>(v3158)
  t443 = extract<31:24>(v3157)
  t444 = extract<23:16>(v3157)
  t445 = extract<15:8>(v3157)
  t446 = extract<31:0>((v3158 + v3177))
  t447 = extract<63:56>(v3180)
  t448 = extract<55:48>(v3180)
  t449 = extract<47:40>(v3180)
  t450 = extract<39:32>(v3180)
  t451 = extract<31:24>((v3158 + v3177))
  t452 = extract<23:16>((v3158 + v3177))
  t453 = extract<15:8>((v3158 + v3177))
  t454 = (v3179 & 0xffffff)
  t455 = extract<31:24>(v3195)
  t456 = extract<23:16>(v3195)
  t457 = extract<15:8>(v3195)
  t458 = extract<7:0>(v3195)
  t459 = extract<63:56>(v3093)
  t460 = extract<55:48>(v3093)
  t461 = extract<47:40>(v3093)
  t462 = extract<39:32>(v3093)
  t463 = extract<31:24>(v3093)
  t464 = extract<23:16>(v3093)
  t465 = extract<15:8>(v3093)
  t466 = (extract<31:0>(v3248) & 0x44d3)
  t467 = (0xff8a7458 + v3120)
  t468 = (v3263 & 0xffffff)
  t469 = (v3272 - 0x8a7458)
  t470 = (v3120 & 0xffffff)
  t471 = (extract<31:0>(v3311) & extract<31:0>(v3118))
  t472 = (v3313 | extract<31:0>(v3295))
  t473 = (v3195 - v3272)
  t474 = (v3076 | extract<31:0>(v3155))
  t475 = (extract<31:0>(v3361) & extract<31:0>(v3155))
  t476 = (v3363 | extract<31:0>(v3344))
  t477 = (v3371 + v3255)
  t478 = (v3321 + extract<31:0>(v3241))
  t479 = (v3388 - v3379)
  t480 = (v3397 + 0x2269)
  t481 = extract<63:56>(v3440)
  t482 = extract<55:48>(v3440)
  t483 = extract<47:40>(v3440)
  t484 = extract<39:32>(v3440)
  t485 = extract<31:24>(v3440)
  t486 = extract<23:16>(v3440)
  t487 = extract<15:8>(v3440)
  t488 = (v4512 - v4519)
  t489 = extract<63:56>(v4608)
  t490 = extract<55:48>(v4608)
  t491 = extract<47:40>(v4608)
  t492 = extract<39:32>(v4608)
  t493 = extract<31:24>(v4608)
  t494 = extract<23:16>(v4608)
  t495 = extract<15:8>(v4608)
  t496 = extract<63:56>(v4634)
  t497 = extract<55:48>(v4634)
  t498 = extract<47:40>(v4634)
  t499 = extract<39:32>(v4634)
  t500 = extract<31:24>(v4634)
  t501 = extract<23:16>(v4634)
  t502 = extract<15:8>(v4634)
  t503 = extract<63:56>(v4647)
  t504 = extract<55:48>(v4647)
  t505 = extract<47:40>(v4647)
  t506 = extract<39:32>(v4647)
  t507 = extract<31:24>(v4647)
  t508 = extract<23:16>(v4647)
  t509 = extract<15:8>(v4647)
  t510 = extract<63:56>(v4660)
  t511 = extract<55:48>(v4660)
  t512 = extract<47:40>(v4660)
  t513 = extract<39:32>(v4660)
  t514 = extract<31:24>(v4660)
  t515 = extract<23:16>(v4660)
  t516 = extract<15:8>(v4660)
  t517 = extract<63:56>(v4673)
  t518 = extract<55:48>(v4673)
  t519 = extract<47:40>(v4673)
  t520 = extract<39:32>(v4673)
  t521 = extract<31:24>(v4673)
  t522 = extract<23:16>(v4673)
  t523 = extract<15:8>(v4673)
  t524 = extract<63:56>(v4688)
  t525 = extract<55:48>(v4688)
  t526 = extract<47:40>(v4688)
  t527 = extract<39:32>(v4688)
  t528 = extract<31:24>(v4688)
  t529 = extract<23:16>(v4688)
  t530 = extract<15:8>(v4688)
  t531 = (extract<31:0>(v4538) & extract<31:0>(v4459))
  t532 = extract<63:56>(v4704)
  t533 = extract<55:48>(v4704)
  t534 = extract<47:40>(v4704)
  t535 = extract<39:32>(v4704)
  t536 = extract<31:24>(v4703)
  t537 = extract<23:16>(v4703)
  t538 = extract<15:8>(v4703)
  t539 = (extract<31:0>(v5007) & 0x1)
  t540 = (v5016 & 0x1)
  t541 = extract<63:56>(v5025)
  t542 = extract<55:48>(v5025)
  t543 = extract<47:40>(v5025)
  t544 = extract<39:32>(v5025)
  t545 = extract<31:24>(v5024)
  t546 = extract<23:16>(v5024)
  t547 = extract<15:8>(v5024)
  t548 = -(v2994)
  t549 = (extract<31:0>(v5619) + v5998)
  t550 = (v6007 + 0x65888f)
  t551 = (extract<31:0>(v5954) & 0x1)
  t552 = extract<63:56>(v6046)
  t553 = extract<55:48>(v6046)
  t554 = extract<47:40>(v6046)
  t555 = extract<39:32>(v6046)
  t556 = extract<31:24>(v6046)
  t557 = extract<23:16>(v6046)
  t558 = extract<15:8>(v6046)
  t559 = extract<63:56>(v6026)
  t560 = extract<55:48>(v6026)
  t561 = extract<47:40>(v6026)
  t562 = extract<39:32>(v6026)
  t563 = extract<31:24>(v6025)
  t564 = extract<23:16>(v6025)
  t565 = extract<15:8>(v6025)
  t566 = extract<63:56>(v6149)
  t567 = extract<55:48>(v6149)
  t568 = extract<47:40>(v6149)
  t569 = extract<39:32>(v6149)
  t570 = extract<31:24>(v6149)
  t571 = extract<23:16>(v6149)
  t572 = extract<15:8>(v6149)
  t573 = (v3179 | 0x7ffff)
  t574 = extract<31:0>((0xffffffffff927457 + v6436))
  t575 = (v6438 - v6428)
  t576 = (v6441 & 0xffffff)
  t577 = (v6016 & 0xffffff)
  t578 = (v3037 - v6478)
  t579 = (v3157 + extract<31:0>(v6501))
  t580 = (v6503 + 0xff927457)
  t581 = (v6512 & 0xffffff)
  t582 = (v6428 + extract<31:0>(v6501))
  t583 = -(v6531)
  t584 = (v6540 & 0xf80001)
  t585 = (extract<31:0>(v6563) & extract<31:0>(v6501))
  t586 = (v6454 - v6523)
  t587 = (extract<31:0>(v6588) | v6565)
  t588 = (v6523 - v3195)
  t589 = -(extract<31:0>(v6606))
  t590 = extract<63:56>(v6924)
  t591 = extract<55:48>(v6924)
  t592 = extract<47:40>(v6924)
  t593 = extract<39:32>(v6924)
  t594 = extract<31:24>(v6924)
  t595 = extract<23:16>(v6924)
  t596 = extract<15:8>(v6924)
  t597 = extract<63:56>(v6376)
  t598 = extract<55:48>(v6376)
  t599 = extract<47:40>(v6376)
  t600 = extract<39:32>(v6376)
  t601 = extract<31:24>(v6376)
  t602 = extract<23:16>(v6376)
  t603 = extract<15:8>(v6376)
  t604 = extract<63:56>(v6732)
  t605 = extract<55:48>(v6732)
  t606 = extract<47:40>(v6732)
  t607 = extract<39:32>(v6732)
  t608 = extract<31:24>(v6732)
  t609 = extract<23:16>(v6732)
  t610 = extract<15:8>(v6732)
  t611 = extract<63:56>(v6887)
  t612 = extract<55:48>(v6887)
  t613 = extract<47:40>(v6887)
  t614 = extract<39:32>(v6887)
  t615 = extract<31:24>(v6887)
  t616 = extract<23:16>(v6887)
  t617 = extract<15:8>(v6887)
  t618 = extract<63:56>(v7011)
  t619 = extract<55:48>(v7011)
  t620 = extract<47:40>(v7011)
  t621 = extract<39:32>(v7011)
  t622 = extract<31:24>(v7011)
  t623 = extract<23:16>(v7011)
  t624 = extract<15:8>(v7011)
  t625 = extract<63:56>(v7070)
  t626 = extract<55:48>(v7070)
  t627 = extract<47:40>(v7070)
  t628 = extract<39:32>(v7070)
  t629 = extract<31:24>(v7070)
  t630 = extract<23:16>(v7070)
  t631 = extract<15:8>(v7070)
  t632 = extract<63:56>(v7197)
  t633 = extract<55:48>(v7197)
  t634 = extract<47:40>(v7197)
  t635 = extract<39:32>(v7197)
  t636 = extract<31:24>(v7197)
  t637 = extract<23:16>(v7197)
  t638 = extract<15:8>(v7197)
  t639 = extract<63:56>(v7274)
  t640 = extract<55:48>(v7274)
  t641 = extract<47:40>(v7274)
  t642 = extract<39:32>(v7274)
  t643 = extract<31:24>(v7274)
  t644 = extract<23:16>(v7274)
  t645 = extract<15:8>(v7274)
  t646 = extract<63:56>(v7600)
  t647 = extract<55:48>(v7600)
  t648 = extract<47:40>(v7600)
  t649 = extract<39:32>(v7600)
  t650 = extract<31:24>(v7600)
  t651 = extract<23:16>(v7600)
  t652 = extract<15:8>(v7600)
  t653 = extract<63:56>(v7608)
  t654 = extract<55:48>(v7608)
  t655 = extract<47:40>(v7608)
  t656 = extract<39:32>(v7608)
  t657 = extract<31:24>(v7608)
  t658 = extract<23:16>(v7608)
  t659 = extract<15:8>(v7608)
  t660 = extract<63:56>(v7640)
  t661 = extract<55:48>(v7640)
  t662 = extract<47:40>(v7640)
  t663 = extract<39:32>(v7640)
  t664 = extract<31:24>(v7640)
  t665 = extract<23:16>(v7640)
  t666 = extract<15:8>(v7640)
  t667 = extract<63:56>(v7638)
  t668 = extract<55:48>(v7638)
  t669 = extract<47:40>(v7638)
  t670 = extract<39:32>(v7638)
  t671 = extract<31:24>(v7638)
  t672 = extract<23:16>(v7638)
  t673 = extract<15:8>(v7638)
  t674 = (v7759 - v7761)
  t675 = -(v7761)
  t676 = (extract<31:0>(v7789) * 0xe31258cb)
  t677 = (v7843 ^ 0xb7ee5fdb)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140eca7a4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140972032: mov rbp, rsp
    rbp = v2770;

    // 0x14097203c: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x140972044: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14097204c: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1409720c4: imul rsi, rcx
    rsi = v2923;

    // 0x1409720e2: mov rcx, r8
    rcx = v2792;

    // 0x1409720e5: mov edx, ecx
    rdx = t1;

    // 0x1409720e7: and edx, edi
    rdx = t2;

    // 0x1409720e9: add edx, edx
    rdx = t3;

    // 0x1409720ef: mov eax, ecx
    rax = t4;

    // 0x1409720f1: sub eax, edx
    rax = t5;

    // 0x1409720f3: add eax, edi
    rax = t6;

    // 0x1409720fb: and eax, r10d
    rax = t7;

    // 0x1409720fe: mov r9, rax
    r9 = v3038;

    // 0x140972108: mov rsi, r8
    rsi = v2792;

    // 0x14097210b: shr rsi, 0x18
    rsi = t8;

    // 0x14097210f: mov rdx, r8
    rdx = v2792;

    // 0x140972112: shr rdx, 0x17
    rdx = t9;

    // 0x140972116: and edx, 0x14e8b0
    rdx = t10;

    // 0x14097211c: add r8d, edi
    r8 = t11;

    // 0x14097211f: mov r14, rcx
    r14 = v2981;

    // 0x140972122: and r8d, r10d
    r8 = t12;

    // 0x14097212a: setb bl
    rbx = t13;

    // 0x14097212d: add esi, ebx
    rsi = t14;

    // 0x14097212f: mov eax, esi
    rax = t14;

    // 0x140972131: sub eax, edx
    rax = t15;

    // 0x140972138: seta dil
    rdi = t16;

    // 0x14097213c: sub eax, edi
    rax = t17;

    // 0x14097214b: lea r8d, [rax + r11]
    r8 = t18;

    // 0x140972156: mov ecx, r8d
    rcx = t18;

    // 0x140972159: and ecx, r10d
    rcx = t19;

    // 0x14097215f: mov rax, r8
    rax = v3180;

    // 0x140972162: shl rax, 0x18
    rax = t20;

    // 0x140972166: or rax, r9
    rax = t21;

    // 0x140972169: mov r9, r14
    r9 = v3093;

    // 0x140972170: mov r8, r14
    r8 = v3093;

    // 0x140972173: shr r8, 0x30
    r8 = t22;

    // 0x140972177: shr r9, 0x2f
    r9 = t23;

    // 0x14097217b: and r9d, 0x44d3
    r9 = t24;

    // 0x140972182: add r11d, esi
    r11 = t25;

    // 0x140972185: and r11d, r10d
    r11 = t26;

    // 0x140972192: setb r14b
    r14 = t27;

    // 0x14097219f: sete r10b
    r10 = t28;

    // 0x1409721a3: and r10d, ebx
    r10 = t29;

    // 0x1409721a6: or r10d, r14d
    r10 = t30;

    // 0x1409721ae: seta sil
    rsi = t31;

    // 0x1409721b4: or edx, edi
    rdx = t32;

    // 0x1409721b6: sete bl
    rbx = t33;

    // 0x1409721b9: and ebx, edi
    rbx = t34;

    // 0x1409721bb: or ebx, esi
    rbx = t35;

    // 0x1409721bd: add ebx, r9d
    rbx = t36;

    // 0x1409721c0: add r10d, r8d
    r10 = t37;

    // 0x1409721c3: sub r10d, ebx
    r10 = t38;

    // 0x1409721c6: add r10d, 0x2269
    r10 = t39;

    // 0x1409721cd: shl r10, 0x30
    r10 = t40;

    // 0x1409721db: and rax, rcx
    rax = t41;

    // 0x1409721de: or rax, r10
    rax = t42;

    // 0x1409721e4: shr rax, cl
    rax = t43;

    // 0x14097220e: mov rdx, rax
    rdx = v3489;

    // 0x140972222: mov r15, r13
    r15 = v2796;

    // 0x14097222c: mov r13, qword ptr [rbp - 0x50]
    r13 = v2794;

    // 0x140972243: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14097224f: mov rsi, r12
    rsi = v2673;

    // 0x140972260: mov r10, r12
    r10 = v3560;

    // 0x140972263: xor r10, rdi
    r10 = v3562;

    // 0x14097226a: mov rcx, r10
    rcx = v3573;

    // 0x140972271: mov rbx, r10
    rbx = v3573;

    // 0x140972288: mov r11, r12
    r11 = v3560;

    // 0x14097228b: xor r11, r10
    r11 = v3609;

    // 0x140972292: mov rcx, r11
    rcx = v3620;

    // 0x140972299: mov r14, r11
    r14 = v3620;

    // 0x1409722ce: mov r11, r12
    r11 = v3560;

    // 0x1409722d1: xor r11, r10
    r11 = v3690;

    // 0x1409722d8: mov rcx, r11
    rcx = v3701;

    // 0x1409722df: mov r14, r11
    r14 = v3701;

    // 0x140972314: mov r11, r12
    r11 = v3560;

    // 0x140972317: xor r11, rdi
    r11 = v3774;

    // 0x14097231e: mov rcx, r11
    rcx = v3785;

    // 0x140972325: mov r14, r11
    r14 = v3785;

    // 0x140972357: imul r11, r9
    r11 = v3537;

    // 0x14097235b: mov rcx, r13
    rcx = v3517;

    // 0x14097237b: imul r9, rdx
    r9 = v3896;

    // 0x1409723b5: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2854;

    // 0x1409723b9: imul r11, rdi
    r11 = v3935;

    // 0x1409723d7: mov rdx, rax
    rdx = v4011;

    // 0x140972408: imul r9, rdi
    r9 = v4060;

    // 0x14097242c: mov rax, qword ptr [rsi + 0xc0]
    rax = v2390;

    // 0x14097244d: mov rdi, rax
    rdi = v4138;

    // 0x14097245a: mov r15, qword ptr [rbp - 0x18]
    r15 = v3093;

    // 0x14097245e: mov r14, r15
    r14 = v4150;

    // 0x140972461: xor r14, r9
    r14 = t44;

    // 0x140972464: imul r14, r9
    r14 = t45;

    // 0x140972468: mov rcx, r14
    rcx = v4161;

    // 0x14097246b: shr rcx, 0x3c
    rcx = t46;

    // 0x14097246f: mov r11, r14
    r11 = v4161;

    // 0x140972472: shr r11, 0x20
    r11 = t47;

    // 0x140972476: shr r11, cl
    r11 = t48;

    // 0x140972479: mov rax, qword ptr [rbp - 0x30]
    rax = v2824;

    // 0x14097247d: imul r8, rax
    r8 = v4099;

    // 0x14097248b: xor r11, r14
    r11 = t49;

    // 0x14097248e: imul r11, r9
    r11 = t50;

    // 0x14097249c: mov r14, r15
    r14 = v4150;

    // 0x14097249f: mov rdi, r15
    rdi = v4150;

    // 0x1409724a2: xor r14, r9
    r14 = t51;

    // 0x1409724a5: imul r14, r9
    r14 = t52;

    // 0x1409724a9: mov rcx, r14
    rcx = v4239;

    // 0x1409724ac: shr rcx, 0x3c
    rcx = t53;

    // 0x1409724b0: mov r8, r14
    r8 = v4239;

    // 0x1409724b3: shr r8, 0x20
    r8 = t54;

    // 0x1409724b7: shr r8, cl
    r8 = t55;

    // 0x1409724ba: xor r8, r14
    r8 = t56;

    // 0x1409724bd: imul r8, r9
    r8 = t57;

    // 0x1409724c1: xor r11, r8
    r11 = t58;

    // 0x1409724ce: mov r13, rdi
    r13 = v4230;

    // 0x1409724d1: xor r13, r15
    r13 = t59;

    // 0x1409724d4: imul r13, r15
    r13 = t60;

    // 0x1409724d8: mov rcx, r13
    rcx = v4297;

    // 0x1409724db: shr rcx, 0x3c
    rcx = t61;

    // 0x1409724df: mov r14, r13
    r14 = v4297;

    // 0x1409724e2: shr r14, 0x20
    r14 = t62;

    // 0x1409724e6: shr r14, cl
    r14 = t63;

    // 0x1409724f3: add r9, r11
    r9 = t64;

    // 0x1409724f6: xor r14, r13
    r14 = t65;

    // 0x1409724f9: imul r14, r15
    r14 = t66;

    // 0x1409724fd: xor r14, r8
    r14 = t67;

    // 0x14097250a: mov r15, rdi
    r15 = v4230;

    // 0x14097250d: xor r15, r11
    r15 = t68;

    // 0x140972510: imul r15, r11
    r15 = t69;

    // 0x140972514: mov rcx, r15
    rcx = v4365;

    // 0x140972517: shr rcx, 0x3c
    rcx = t70;

    // 0x14097251b: mov r13, r15
    r13 = v4365;

    // 0x14097251e: shr r13, 0x20
    r13 = t71;

    // 0x140972522: shr r13, cl
    r13 = t72;

    // 0x14097252f: xor rcx, r14
    rcx = t73;

    // 0x140972532: xor r13, r15
    r13 = t74;

    // 0x140972535: imul r13, r11
    r13 = t75;

    // 0x140972539: xor r13, r8
    r13 = t76;

    // 0x140972546: xor r11, r13
    r11 = t77;

    // 0x140972549: imul rdx, rax
    rdx = v4019;

    // 0x140972557: or r11, rcx
    r11 = t78;

    // 0x14097255a: sete r14b
    r14 = t79;

    // 0x140972568: mov r15, rdi
    r15 = v4230;

    // 0x14097256b: xor r15, r11
    r15 = t80;

    // 0x14097256e: imul r15, r11
    r15 = t81;

    // 0x140972572: mov rcx, r15
    rcx = v4472;

    // 0x140972575: shr rcx, 0x3c
    rcx = t82;

    // 0x140972579: mov r13, r15
    r13 = v4472;

    // 0x14097257c: shr r13, 0x20
    r13 = t83;

    // 0x140972580: shr r13, cl
    r13 = t84;

    // 0x140972583: xor r13, r15
    r13 = t85;

    // 0x140972586: imul r13, r11
    r13 = t86;

    // 0x14097258a: xor r13, r8
    r13 = t87;

    // 0x14097259c: sete al
    rax = t88;

    // 0x14097259f: mov r8, rax
    r8 = v4536;

    // 0x1409725a2: mov rdx, qword ptr [rsi + 0x50]
    rdx = v2054;

    // 0x1409725b0: mov r15, rdx
    r15 = v4540;

    // 0x1409725b3: xor r15, r13
    r15 = t89;

    // 0x1409725b6: imul r15, r13
    r15 = t90;

    // 0x1409725ba: mov rcx, r15
    rcx = v4553;

    // 0x1409725bd: shr rcx, 0x3c
    rcx = t91;

    // 0x1409725c1: mov rax, r15
    rax = v4553;

    // 0x1409725c4: shr rax, 0x20
    rax = t92;

    // 0x1409725c8: shr rax, cl
    rax = t93;

    // 0x1409725d2: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x1409725d9: mov r11, qword ptr [rsi + 8]
    r11 = v2048;

    // 0x1409725dd: mov rcx, qword ptr [rsi + 0x30]
    rcx = v2050;

    // 0x1409725f3: mov rcx, qword ptr [rsi + 0xe8]
    rcx = v2051;

    // 0x140972601: mov rcx, qword ptr [rsi + 0x100]
    rcx = v2055;

    // 0x14097260c: mov rcx, qword ptr [rsi + 0x158]
    rcx = v2059;

    // 0x14097261a: mov rcx, qword ptr [rsi + 0x170]
    rcx = v2049;

    // 0x140972632: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3440;

    // 0x140972636: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2943;

    // 0x14097263e: and r8d, r14d
    r8 = t94;

    // 0x140972641: mov rdi, r8
    rdi = v4704;

    // 0x14097264b: xor rax, r15
    rax = t95;

    // 0x14097264e: imul rax, r13
    rax = t96;

    // 0x14097265c: mov r13, rdx
    r13 = v4540;

    // 0x14097265f: xor r13, r14
    r13 = t97;

    // 0x140972662: imul r13, r14
    r13 = t98;

    // 0x140972666: mov rcx, r13
    rcx = v4746;

    // 0x140972669: shr rcx, 0x3c
    rcx = t99;

    // 0x14097266d: mov r15, r13
    r15 = v4746;

    // 0x140972670: shr r15, 0x20
    r15 = t100;

    // 0x140972674: shr r15, cl
    r15 = t101;

    // 0x140972677: xor r15, r13
    r15 = t102;

    // 0x14097267a: imul r15, r14
    r15 = t103;

    // 0x14097267e: xor rax, r15
    rax = t104;

    // 0x14097268b: mov r8, rdx
    r8 = v4540;

    // 0x14097268e: xor r8, r13
    r8 = t105;

    // 0x140972691: imul r8, r13
    r8 = t106;

    // 0x140972695: mov rcx, r8
    rcx = v4804;

    // 0x140972698: shr rcx, 0x3c
    rcx = t107;

    // 0x14097269c: mov r14, r8
    r14 = v4804;

    // 0x14097269f: shr r14, 0x20
    r14 = t108;

    // 0x1409726a3: shr r14, cl
    r14 = t109;

    // 0x1409726b0: xor rsi, rax
    rsi = t110;

    // 0x1409726b3: xor r14, r8
    r14 = t111;

    // 0x1409726b6: imul r14, r13
    r14 = t112;

    // 0x1409726ba: xor r14, r15
    r14 = t113;

    // 0x1409726c7: xor rdx, rax
    rdx = t114;

    // 0x1409726ca: imul rdx, rax
    rdx = t115;

    // 0x1409726ce: mov rcx, rdx
    rcx = v4869;

    // 0x1409726d1: shr rcx, 0x3c
    rcx = t116;

    // 0x1409726d5: mov r8, rdx
    r8 = v4869;

    // 0x1409726d8: shr r8, 0x20
    r8 = t117;

    // 0x1409726dc: shr r8, cl
    r8 = t118;

    // 0x1409726e9: xor rcx, r14
    rcx = t119;

    // 0x1409726ec: or rcx, rsi
    rcx = t120;

    // 0x1409726ef: xor r8, rdx
    r8 = t121;

    // 0x1409726f2: imul r8, rax
    r8 = t122;

    // 0x1409726f6: xor r8, r15
    r8 = t123;

    // 0x140972703: xor rax, r8
    rax = t124;

    // 0x140972706: imul r9, rdi
    r9 = t125;

    // 0x14097270a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3513;

    // 0x14097271a: mov r14, rdx
    r14 = v4945;

    // 0x14097271d: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3489;

    // 0x140972734: sub r8, r9
    r8 = t126;

    // 0x140972737: imul r8, rsi
    r8 = v4986;

    // 0x14097273b: or rax, rcx
    rax = t127;

    // 0x140972743: setne al
    rax = t128;

    // 0x140972749: and eax, dword ptr [rbp - 0x28]
    rax = t129;

    // 0x14097274c: and eax, r10d
    rax = t130;

    // 0x14097274f: mov rdi, rax
    rdi = v5025;

    // 0x140972760: xor r12, rax
    r12 = v5045;

    // 0x140972767: mov rcx, r12
    rcx = v5054;

    // 0x14097276e: mov rdx, r12
    rdx = v5054;

    // 0x140972775: shr rdx, cl
    rdx = v5069;

    // 0x140972782: add r8, r9
    r8 = t131;

    // 0x140972799: sub r15, r8
    r15 = t132;

    // 0x1409727a6: mov r9, qword ptr [rbp - 0x68]
    r9 = v3545;

    // 0x1409727aa: mov rsi, r9
    rsi = v5140;

    // 0x1409727ad: xor rsi, rdx
    rsi = v5138;

    // 0x1409727b4: mov rcx, rsi
    rcx = v5151;

    // 0x1409727bb: mov rax, rsi
    rax = v5151;

    // 0x1409727c2: shr rax, cl
    rax = v5166;

    // 0x1409727c5: imul r15, rdi
    r15 = t133;

    // 0x1409727c9: add r15, r8
    r15 = t134;

    // 0x1409727dd: mov rdi, r9
    rdi = v5140;

    // 0x1409727e0: xor rdi, rsi
    rdi = v5203;

    // 0x1409727e7: mov rcx, rdi
    rcx = v5214;

    // 0x1409727ee: mov rdx, rdi
    rdx = v5214;

    // 0x14097280c: mov rdi, r9
    rdi = v5140;

    // 0x14097280f: xor rdi, rsi
    rdi = v5261;

    // 0x140972816: mov rcx, rdi
    rcx = v5272;

    // 0x14097281d: mov r8, rdi
    r8 = v5272;

    // 0x140972834: mov rdx, rcx
    rdx = v5303;

    // 0x14097285f: mov r12, r14
    r12 = v4962;

    // 0x140972862: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2854;

    // 0x140972873: sub r10, r15
    r10 = t135;

    // 0x14097287d: imul r10, rcx
    r10 = v5376;

    // 0x140972881: mov rcx, rdx
    rcx = v5310;

    // 0x140972897: mov rdi, r9
    rdi = v5140;

    // 0x14097289a: xor rdi, rsi
    rdi = v5419;

    // 0x1409728a1: mov rcx, rdi
    rcx = v5430;

    // 0x1409728a8: mov r8, rdi
    r8 = v5430;

    // 0x1409728d5: mov rbx, rcx
    rbx = v5504;

    // 0x1409728e2: mov rdi, r9
    rdi = v5140;

    // 0x1409728e5: xor rdi, rsi
    rdi = v5508;

    // 0x1409728ec: mov rcx, rdi
    rcx = v5519;

    // 0x1409728f3: mov r8, rdi
    r8 = v5519;

    // 0x140972902: mov r14, rbx
    r14 = v5550;

    // 0x14097291a: mov rax, r8
    rax = v5581;

    // 0x14097291d: sub rax, r15
    rax = t136;

    // 0x140972920: sub rax, r10
    rax = t137;

    // 0x14097292d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3093;

    // 0x140972931: mov rdi, rbx
    rdi = v5619;

    // 0x140972934: xor rdi, rsi
    rdi = t138;

    // 0x140972937: imul rdi, rsi
    rdi = t139;

    // 0x14097293b: mov rcx, rdi
    rcx = v5630;

    // 0x14097293e: shr rcx, 0x3c
    rcx = t140;

    // 0x140972942: mov rdx, rdi
    rdx = v5630;

    // 0x140972945: shr rdx, 0x20
    rdx = t141;

    // 0x140972949: shr rdx, cl
    rdx = t142;

    // 0x140972956: add r9, rax
    r9 = t143;

    // 0x140972959: xor rdx, rdi
    rdx = t144;

    // 0x14097295c: imul rdx, rsi
    rdx = t145;

    // 0x14097296a: mov rsi, rbx
    rsi = v5619;

    // 0x14097296d: xor rsi, rax
    rsi = t146;

    // 0x140972970: imul rsi, rax
    rsi = t147;

    // 0x140972974: mov rcx, rsi
    rcx = v5691;

    // 0x140972977: shr rcx, 0x3c
    rcx = t148;

    // 0x14097297b: mov r13, rsi
    r13 = v5691;

    // 0x14097297e: shr r13, 0x20
    r13 = t149;

    // 0x140972982: shr r13, cl
    r13 = t150;

    // 0x140972985: xor r13, rsi
    r13 = t151;

    // 0x140972988: imul r13, rax
    r13 = t152;

    // 0x14097298c: xor rdx, r13
    rdx = t153;

    // 0x140972999: xor rax, rdx
    rax = t154;

    // 0x1409729a6: mov rdi, rbx
    rdi = v5619;

    // 0x1409729a9: xor rdi, rsi
    rdi = t155;

    // 0x1409729ac: imul rdi, rsi
    rdi = t156;

    // 0x1409729b0: mov rcx, rdi
    rcx = v5758;

    // 0x1409729b3: shr rcx, 0x3c
    rcx = t157;

    // 0x1409729b7: mov rdx, rdi
    rdx = v5758;

    // 0x1409729ba: shr rdx, 0x20
    rdx = t158;

    // 0x1409729be: shr rdx, cl
    rdx = t159;

    // 0x1409729c1: xor rdx, rdi
    rdx = t160;

    // 0x1409729c4: imul rdx, rsi
    rdx = t161;

    // 0x1409729c8: xor rdx, r13
    rdx = t162;

    // 0x1409729d5: mov rdi, rbx
    rdi = v5619;

    // 0x1409729d8: xor rdi, rsi
    rdi = t163;

    // 0x1409729db: imul rdi, rsi
    rdi = t164;

    // 0x1409729df: mov rcx, rdi
    rcx = v5816;

    // 0x1409729e2: shr rcx, 0x3c
    rcx = t165;

    // 0x1409729e6: mov r8, rdi
    r8 = v5816;

    // 0x1409729e9: shr r8, 0x20
    r8 = t166;

    // 0x1409729ed: shr r8, cl
    r8 = t167;

    // 0x1409729fa: xor rcx, rdx
    rcx = t168;

    // 0x1409729fd: or rcx, rax
    rcx = t169;

    // 0x140972a00: xor r8, rdi
    r8 = t170;

    // 0x140972a03: imul r8, rsi
    r8 = t171;

    // 0x140972a07: xor r8, r13
    r8 = t172;

    // 0x140972a14: xor rsi, r8
    rsi = t173;

    // 0x140972a1e: mov r14, qword ptr [rbp - 0x30]
    r14 = v2824;

    // 0x140972a25: lea rax, [r10 + r9]
    rax = v5397;

    // 0x140972a29: add rax, r15
    rax = t174;

    // 0x140972a36: sub r8, rax
    r8 = t175;

    // 0x140972a41: imul r8, rdi
    r8 = v5915;

    // 0x140972a47: or rsi, rcx
    rsi = t176;

    // 0x140972a4a: sete dil
    rdi = t177;

    // 0x140972a58: mov rsi, rbx
    rsi = v5619;

    // 0x140972a5b: xor rsi, rcx
    rsi = t178;

    // 0x140972a5e: imul rsi, rcx
    rsi = t179;

    // 0x140972a62: mov rcx, rsi
    rcx = v5967;

    // 0x140972a65: shr rcx, 0x3c
    rcx = t180;

    // 0x140972a69: mov rdx, rsi
    rdx = v5967;

    // 0x140972a6c: shr rdx, 0x20
    rdx = t181;

    // 0x140972a70: shr rdx, cl
    rdx = t182;

    // 0x140972a73: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2995;

    // 0x140972a77: neg ecx
    rcx = t183;

    // 0x140972a79: add ebx, ecx
    rbx = t184;

    // 0x140972a7b: add ebx, 0x65888f
    rbx = t185;

    // 0x140972a81: and edi, r14d
    rdi = t186;

    // 0x140972a84: xor rdx, rsi
    rdx = t187;

    // 0x140972a91: imul rdx, rcx
    rdx = t188;

    // 0x140972a95: xor rdx, r13
    rdx = t189;

    // 0x140972a9c: sub rdx, r15
    rdx = t190;

    // 0x140972a9f: sub rdx, r10
    rdx = t191;

    // 0x140972aa2: sub rdx, r9
    rdx = v6072;

    // 0x140972aa5: sub rdx, r8
    rdx = t192;

    // 0x140972ab2: add rsi, rdx
    rsi = t193;

    // 0x140972ab5: add rax, qword ptr [rbp - 0x78]
    rax = t194;

    // 0x140972ab9: add rax, r8
    rax = t195;

    // 0x140972ac6: add rcx, rax
    rcx = t196;

    // 0x140972ac9: imul rsi, rdi
    rsi = t197;

    // 0x140972acd: mov r8, rdi
    r8 = v6026;

    // 0x140972ad4: add rcx, rsi
    rcx = t198;

    // 0x140972b02: mov r13, r12
    r13 = v5363;

    // 0x140972b05: sub r11, rcx
    r11 = t199;

    // 0x140972b12: add r11, rdx
    r11 = t200;

    // 0x140972b15: mov sil, byte ptr [rbp - 1]
    rsi = t201;

    // 0x140972b19: or sil, byte ptr [rbp - 0x38]
    rsi = t202;

    // 0x140972b25: or r14, qword ptr [rbp - 0x28]
    r14 = v5025;

    // 0x140972b29: mov r9, r14
    r9 = v6234;

    // 0x140972b2c: imul r9, r11
    r9 = t203;

    // 0x140972b30: lea r10, [rcx + r9]
    r10 = t204;

    // 0x140972b34: mov r12, qword ptr [rbp - 0x50]
    r12 = v2794;

    // 0x140972b38: sub r12, r10
    r12 = t205;

    // 0x140972b3b: add rax, r12
    rax = t206;

    // 0x140972b3e: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5384;

    // 0x140972b42: imul rax, rdi
    rax = v6259;

    // 0x140972b46: mov r12, qword ptr [rbp - 0x70]
    r12 = v4647;

    // 0x140972b4a: sub r12, rax
    r12 = t207;

    // 0x140972b4d: sub r12, rcx
    r12 = t208;

    // 0x140972b50: sub r11, rax
    r11 = t209;

    // 0x140972b53: sub r11, r9
    r11 = t210;

    // 0x140972b56: sub r12, r9
    r12 = t211;

    // 0x140972b59: mov r15, qword ptr [rbp - 0x60]
    r15 = v5550;

    // 0x140972b61: sub r12, r11
    r12 = v6307;

    // 0x140972b64: add r12, rdx
    r12 = t212;

    // 0x140972b67: add rax, r10
    rax = t213;

    // 0x140972b6a: add rax, r11
    rax = v6337;

    // 0x140972b77: add r9, rax
    r9 = t214;

    // 0x140972b7a: mov r10, r8
    r10 = v6136;

    // 0x140972b7d: or r10, qword ptr [rbp - 0x10]
    r10 = t215;

    // 0x140972b81: imul r12, r10
    r12 = t216;

    // 0x140972b85: add r9, r12
    r9 = t217;

    // 0x140972b95: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4608;

    // 0x140972b9c: sub rsi, r8
    rsi = t218;

    // 0x140972ba9: add rsi, rax
    rsi = t219;

    // 0x140972bac: mov r11, r14
    r11 = v6234;

    // 0x140972baf: imul r11, rsi
    r11 = t220;

    // 0x140972bb3: or r15, rdi
    r15 = v6267;

    // 0x140972bb6: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3180;

    // 0x140972bbd: or edx, 0x7ffff
    rdx = t221;

    // 0x140972bc3: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3158;

    // 0x140972bca: lea r13d, [rdi - 0x6d8ba9]
    r13 = t222;

    // 0x140972bd1: sub r13d, edx
    r13 = t223;

    // 0x140972bd4: mov r12d, r13d
    r12 = t223;

    // 0x140972bdc: and r12d, eax
    r12 = t224;

    // 0x140972bdf: shl r13, 0x18
    r13 = t225;

    // 0x140972be3: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3038;

    // 0x140972bea: or r13, rcx
    r13 = t226;

    // 0x140972bed: and ebx, eax
    rbx = t227;

    // 0x140972bf3: seta al
    rax = t228;

    // 0x140972bf6: add edi, eax
    rdi = t229;

    // 0x140972bf8: add edi, 0xff927457
    rdi = t230;

    // 0x140972c03: and edi, ecx
    rdi = t231;

    // 0x140972c05: add edx, eax
    rdx = t232;

    // 0x140972c07: neg edx
    rdx = t233;

    // 0x140972c11: sete cl
    rcx = t234;

    // 0x140972c14: and ecx, eax
    rcx = t235;

    // 0x140972c1b: seta al
    rax = t236;

    // 0x140972c1e: or eax, ecx
    rax = t237;

    // 0x140972c23: sbb ax, 0
    rax = t238;

    // 0x140972c27: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3982;

    // 0x140972c2e: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4196;

    // 0x140972c35: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4430;

    // 0x140972c4a: and r13, rcx
    r13 = t239;

    // 0x140972c4d: neg eax
    rax = t240;

    // 0x140972c4f: shl rax, 0x30
    rax = t241;

    // 0x140972c5d: add rax, rcx
    rax = t242;

    // 0x140972c60: add r8, r11
    r8 = t243;

    // 0x140972c63: sub r13, r8
    r13 = t244;

    // 0x140972c66: add rax, r13
    rax = t245;

    // 0x140972c69: sub rsi, r11
    rsi = t246;

    // 0x140972c6c: imul rax, r15
    rax = v6682;

    // 0x140972c70: sub rsi, rax
    rsi = t247;

    // 0x140972c73: add rax, r8
    rax = t248;

    // 0x140972c80: add rdi, rax
    rdi = t249;

    // 0x140972c83: imul rsi, r10
    rsi = t250;

    // 0x140972c87: add rdi, rsi
    rdi = t251;

    // 0x140972c94: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3513;

    // 0x140972c9f: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v4634;

    // 0x140972ca6: sub rbx, rax
    rbx = t252;

    // 0x140972cb3: add rbx, rdx
    rbx = t253;

    // 0x140972cb6: mov r13, r14
    r13 = v6234;

    // 0x140972cb9: imul r13, rbx
    r13 = t254;

    // 0x140972cc3: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4660;

    // 0x140972cca: mov r11, rsi
    r11 = v6800;

    // 0x140972ccd: shr r11, cl
    r11 = t255;

    // 0x140972cd0: mov rcx, r11
    rcx = v6804;

    // 0x140972cd3: sub rcx, rax
    rcx = t256;

    // 0x140972cd6: sub rcx, r13
    rcx = t257;

    // 0x140972cd9: add rcx, rdx
    rcx = t258;

    // 0x140972cdc: imul rcx, r15
    rcx = v6829;

    // 0x140972ce0: sub rbx, r13
    rbx = t259;

    // 0x140972ce3: add r13, rax
    r13 = t260;

    // 0x140972ce6: sub rbx, rcx
    rbx = t261;

    // 0x140972ce9: add r13, rcx
    r13 = t262;

    // 0x140972cf6: add rax, r13
    rax = t263;

    // 0x140972cf9: imul rbx, r10
    rbx = t264;

    // 0x140972cfd: add rax, rbx
    rax = t265;

    // 0x140972d00: mov r8, qword ptr [rbp - 0x88]
    r8 = v5486;

    // 0x140972d0e: mov cl, byte ptr [rbp - 2]
    rcx = t266;

    // 0x140972d1d: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3558;

    // 0x140972d24: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6149;

    // 0x140972d3e: setne al
    rax = t267;

    // 0x140972d41: or al, cl
    rax = t267;

    // 0x140972d43: and al, dl
    rax = t268;

    // 0x140972d48: or rcx, r10
    rcx = v6365;

    // 0x140972d4b: mov rax, qword ptr [rbp - 0x80]
    rax = v3440;

    // 0x140972d4f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3545;

    // 0x140972d53: sub rdx, rax
    rdx = t269;

    // 0x140972d56: imul rdx, rcx
    rdx = t270;

    // 0x140972d5a: add rdx, rax
    rdx = t271;

    // 0x140972d80: mov rdx, rsi
    rdx = v6800;

    // 0x140972d83: and rax, rsi
    rax = t272;

    // 0x140972d86: sub rdx, r11
    rdx = t273;

    // 0x140972d89: imul rdx, rcx
    rdx = t274;

    // 0x140972d8d: add rdx, r11
    rdx = t275;

    // 0x140972d98: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4647;

    // 0x140972d9c: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4673;

    // 0x140972da3: sub rsi, rcx
    rsi = t276;

    // 0x140972da6: imul r14, rsi
    r14 = t277;

    // 0x140972daa: add rcx, r14
    rcx = t278;

    // 0x140972dad: sub rax, rcx
    rax = t279;

    // 0x140972db0: mov rdx, rcx
    rdx = v7105;

    // 0x140972db3: mov r15, qword ptr [rbp - 0x20]
    r15 = v5384;

    // 0x140972db7: imul rax, r15
    rax = v7113;

    // 0x140972dbb: add r14, rax
    r14 = t280;

    // 0x140972dbe: sub rsi, r14
    rsi = t281;

    // 0x140972dc1: mov r8, qword ptr [rbp - 0x60]
    r8 = v5550;

    // 0x140972dc9: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4621;

    // 0x140972dd0: sub rcx, rdx
    rcx = t282;

    // 0x140972dd3: sub rcx, rax
    rcx = t283;

    // 0x140972dd6: sub rcx, rsi
    rcx = v7161;

    // 0x140972dd9: imul rcx, r10
    rcx = t284;

    // 0x140972ddd: add rax, rdx
    rax = t285;

    // 0x140972de0: add rax, rsi
    rax = v7181;

    // 0x140972de3: add rax, rcx
    rax = t286;

    // 0x140972dee: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4593;

    // 0x140972df2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6046;

    // 0x140972df6: add rcx, rsi
    rcx = t287;

    // 0x140972e03: add rax, rcx
    rax = t288;

    // 0x140972e14: add rax, rcx
    rax = v7230;

    // 0x140972e2f: add rdx, rcx
    rdx = v7258;

    // 0x140972e32: mov r11, qword ptr [rbp - 0x18]
    r11 = v6026;

    // 0x140972e36: imul rax, r11
    rax = t289;

    // 0x140972e3a: add rdx, rax
    rdx = t290;

    // 0x140972e45: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5025;

    // 0x140972e49: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5111;

    // 0x140972e54: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5581;

    // 0x140972e5b: sub rdx, rcx
    rdx = v7301;

    // 0x140972e6b: add rcx, rsi
    rcx = v7216;

    // 0x140972e6e: mov rdx, rcx
    rdx = v7321;

    // 0x140972e82: add rcx, rax
    rcx = v7333;

    // 0x140972e97: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4704;

    // 0x140972e9e: imul rax, rcx
    rax = t291;

    // 0x140972eac: imul rdx, rcx
    rdx = t292;

    // 0x140972eba: add rcx, rdx
    rcx = t293;

    // 0x140972ebd: imul rcx, qword ptr [rbp - 0xe0]
    rcx = v7380;

    // 0x140972ec5: sub rdx, rcx
    rdx = t294;

    // 0x140972ec8: imul rdi, rdx
    rdi = t295;

    // 0x140972ecc: sub rdx, rdi
    rdx = t296;

    // 0x140972ecf: mov r9, rdi
    r9 = v7400;

    // 0x140972edc: add rsi, rdx
    rsi = t297;

    // 0x140972edf: imul rsi, r15
    rsi = v7416;

    // 0x140972ee3: sub rdx, rsi
    rdx = t298;

    // 0x140972ee6: mov rdi, r8
    rdi = v7145;

    // 0x140972eed: sub rdx, rdi
    rdx = v7428;

    // 0x140972ef0: mov r10, rdi
    r10 = v7438;

    // 0x140972efd: add rdi, rdx
    rdi = t299;

    // 0x140972f00: imul rdi, qword ptr [rbp - 0x10]
    rdi = v7454;

    // 0x140972f05: sub rdx, rdi
    rdx = t300;

    // 0x140972f12: add r8, rdx
    r8 = t301;

    // 0x140972f15: imul r8, r11
    r8 = t302;

    // 0x140972f19: add rax, qword ptr [rbp - 0x120]
    rax = t303;

    // 0x140972f20: add rax, rcx
    rax = t304;

    // 0x140972f23: add rax, r9
    rax = t305;

    // 0x140972f26: add rax, rsi
    rax = t306;

    // 0x140972f29: add rax, r10
    rax = v7512;

    // 0x140972f2c: add rax, rdi
    rax = t307;

    // 0x140972f2f: add rax, r8
    rax = t308;

    // 0x140972f3c: add rcx, rax
    rcx = t309;

    // 0x140972f3f: add rcx, rbx
    rcx = t310;

    // 0x140972f49: pop rbp
    rbp = v2057;

    // 0x140492b2e: mov rsp, r12
    rsp = v6922;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6376;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6732;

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
    r9 = v6887;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7011;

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
    rdi = v7070;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7197;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400f8670: sub rsp, 0x28
    rsp = 0x7fff001fefb0;

    // 0x1400f8674: mov rax, rcx
    rax = v7588;

    // 0x1400f8677: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x1400f8681: mov rbx, rcx
    rbx = v7588;

    // 0x1400f8684: imul rbx, r8
    rbx = t311;

    // 0x1400f8688: mov r9, rbx
    r9 = v7728;

    // 0x1400f868b: shr r9, 0x20
    r9 = t312;

    // 0x1400f868f: mov rcx, rbx
    rcx = v7728;

    // 0x1400f8692: shr rcx, 0x3c
    rcx = t313;

    // 0x1400f8696: shr r9, cl
    r9 = t314;

    // 0x1400f8699: mov rsi, rdx
    rsi = v7644;

    // 0x1400f869c: mov rdx, qword ptr [rdx + 8]
    rdx = t315;

    // 0x1400f86a0: add rsi, 8
    rsi = t316;

    // 0x1400f86a9: xor rbx, r9
    rbx = t317;

    // 0x1400f86ac: imul rbx, r8
    rbx = t318;

    // 0x1400f86b0: xor rbx, rax
    rbx = t319;

    // 0x1400f86bd: imul rcx, rbx
    rcx = t320;

    // 0x1400f86cb: xor rdi, rax
    rdi = t321;

    // 0x1400f86ce: xor rdi, rcx
    rdi = t322;

    // 0x1400f86db: imul rax, rbx
    rax = t323;

    // 0x1400f86e6: sub r14, rax
    r14 = t324;

    // 0x1400f8717: imul ecx, ebx, 0xe31258cb
    rcx = t325;

    // 0x1400f871d: xor ecx, 0xb7ee5fdb
    rcx = t326;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t327;
    *(uint8_t*)0x7fff001fee4e = t328;
    *(uint8_t*)0x7fff001fee4d = t329;
    *(uint8_t*)0x7fff001fee4c = t330;
    *(uint8_t*)0x7fff001fee4b = t331;
    *(uint8_t*)0x7fff001fee4a = t332;
    *(uint8_t*)0x7fff001fee49 = t333;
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
    *(uint8_t*)0x7fff001fee77 = t334;
    *(uint8_t*)0x7fff001fee76 = t335;
    *(uint8_t*)0x7fff001fee75 = t336;
    *(uint8_t*)0x7fff001fee74 = t337;
    *(uint8_t*)0x7fff001fee73 = t338;
    *(uint8_t*)0x7fff001fee72 = t339;
    *(uint8_t*)0x7fff001fee71 = t340;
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
    *(uint8_t*)0x7fff001fee97 = t341;
    *(uint8_t*)0x7fff001fee96 = t342;
    *(uint8_t*)0x7fff001fee95 = t343;
    *(uint8_t*)0x7fff001fee94 = t344;
    *(uint8_t*)0x7fff001fee93 = t345;
    *(uint8_t*)0x7fff001fee92 = t346;
    *(uint8_t*)0x7fff001fee91 = t347;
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
    *(uint8_t*)0x7fff001feecf = t348;
    *(uint8_t*)0x7fff001feece = t349;
    *(uint8_t*)0x7fff001feecd = t350;
    *(uint8_t*)0x7fff001feecc = t351;
    *(uint8_t*)0x7fff001feecb = t352;
    *(uint8_t*)0x7fff001feeca = t353;
    *(uint8_t*)0x7fff001feec9 = t354;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t355;
    *(uint8_t*)0x7fff001fee26 = t356;
    *(uint8_t*)0x7fff001fee25 = t357;
    *(uint8_t*)0x7fff001fee24 = t358;
    *(uint8_t*)0x7fff001fee23 = t359;
    *(uint8_t*)0x7fff001fee22 = t360;
    *(uint8_t*)0x7fff001fee21 = t361;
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
    *(uint8_t*)0x7fff001fef2f = t362;
    *(uint8_t*)0x7fff001fef2e = t363;
    *(uint8_t*)0x7fff001fef2d = t364;
    *(uint8_t*)0x7fff001fef2c = t365;
    *(uint8_t*)0x7fff001fef2b = t366;
    *(uint8_t*)0x7fff001fef2a = t367;
    *(uint8_t*)0x7fff001fef29 = t368;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t369;
    *(uint8_t*)0x7fff001fef3e = t370;
    *(uint8_t*)0x7fff001fef3d = t371;
    *(uint8_t*)0x7fff001fef3c = t372;
    *(uint8_t*)0x7fff001fef3b = t373;
    *(uint8_t*)0x7fff001fef3a = t374;
    *(uint8_t*)0x7fff001fef39 = t375;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t376;
    *(uint8_t*)0x7fff001fef46 = t377;
    *(uint8_t*)0x7fff001fef45 = t378;
    *(uint8_t*)0x7fff001fef44 = t379;
    *(uint8_t*)0x7fff001fef43 = t380;
    *(uint8_t*)0x7fff001fef42 = t381;
    *(uint8_t*)0x7fff001fef41 = t382;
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
    *(uint8_t*)0x7fff001fef67 = t383;
    *(uint8_t*)0x7fff001fef66 = t384;
    *(uint8_t*)0x7fff001fef65 = t385;
    *(uint8_t*)0x7fff001fef64 = t386;
    *(uint8_t*)0x7fff001fef63 = t387;
    *(uint8_t*)0x7fff001fef62 = t388;
    *(uint8_t*)0x7fff001fef61 = t389;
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
    *(uint8_t*)0x7fff001fef97 = t390;
    *(uint8_t*)0x7fff001fef96 = t391;
    *(uint8_t*)0x7fff001fef95 = t392;
    *(uint8_t*)0x7fff001fef94 = t393;
    *(uint8_t*)0x7fff001fef93 = t394;
    *(uint8_t*)0x7fff001fef92 = t395;
    *(uint8_t*)0x7fff001fef91 = t396;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t397;
    *(uint8_t*)0x7fff001fef9e = t398;
    *(uint8_t*)0x7fff001fef9d = t399;
    *(uint8_t*)0x7fff001fef9c = t400;
    *(uint8_t*)0x7fff001fef9b = t401;
    *(uint8_t*)0x7fff001fef9a = t402;
    *(uint8_t*)0x7fff001fef99 = t403;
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
    *(uint8_t*)0x7fff001fefb7 = t404;
    *(uint8_t*)0x7fff001fefb6 = t405;
    *(uint8_t*)0x7fff001fefb5 = t406;
    *(uint8_t*)0x7fff001fefb4 = t407;
    *(uint8_t*)0x7fff001fefb3 = t408;
    *(uint8_t*)0x7fff001fefb2 = t409;
    *(uint8_t*)0x7fff001fefb1 = t410;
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

    // 0x1403f9bbe: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140eca7b5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140eca7c6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140972031: push rbp
    *(uint8_t*)0x7fff001fee37 = t383;
    *(uint8_t*)0x7fff001fee36 = t384;
    *(uint8_t*)0x7fff001fee35 = t385;
    *(uint8_t*)0x7fff001fee34 = t386;
    *(uint8_t*)0x7fff001fee33 = t387;
    *(uint8_t*)0x7fff001fee32 = t388;
    *(uint8_t*)0x7fff001fee31 = t389;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14097206d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x574398baf0602aa;

    // 0x140972073: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2824;

    // 0x140972083: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5085991410969698;

    // 0x14097208a: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2854;

    // 0x140972098: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5085991410969697;

    // 0x14097209e: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1409720ad: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x1409720ce: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x21;
    *(uint8_t*)0x7fff001fedfe = 0x65;
    *(uint8_t*)0x7fff001fedfd = 0x6c;
    *(uint8_t*)0x7fff001fedfc = 0x35;
    *(uint8_t*)0x7fff001fedfb = 0x62;
    *(uint8_t*)0x7fff001fedfa = 0x54;
    *(uint8_t*)0x7fff001fedf9 = 0xe0;
    *(uint64_t*)0x7fff001fedf8 = v2943;

    // 0x1409720e5: mov edx, ecx
    *(bytes<0>*)<sym> = t411;

    // 0x1409720e7: and edx, edi
    *(bytes<0>*)<sym> = t412;

    // 0x1409720e9: add edx, edx
    *(bytes<0>*)<sym> = t413;

    // 0x1409720eb: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t414;
    *(uint8_t*)0x7fff001fedf6 = t415;
    *(uint8_t*)0x7fff001fedf5 = t416;
    *(uint8_t*)0x7fff001fedf4 = t417;
    *(uint8_t*)0x7fff001fedf3 = t418;
    *(uint8_t*)0x7fff001fedf2 = t419;
    *(uint8_t*)0x7fff001fedf1 = t420;
    *(uint64_t*)0x7fff001fedf0 = v2995;

    // 0x1409720ef: mov eax, ecx
    *(bytes<0>*)<sym> = t411;

    // 0x1409720f1: sub eax, edx
    *(bytes<0>*)<sym> = t421;

    // 0x1409720f3: add eax, edi
    *(bytes<0>*)<sym> = t422;

    // 0x1409720fb: and eax, r10d
    *(bytes<0>*)<sym> = t423;

    // 0x140972101: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t424;
    *(uint8_t*)0x7fff001fed26 = t425;
    *(uint8_t*)0x7fff001fed25 = t426;
    *(uint8_t*)0x7fff001fed24 = t427;
    *(uint8_t*)0x7fff001fed23 = t428;
    *(uint8_t*)0x7fff001fed22 = t429;
    *(uint8_t*)0x7fff001fed21 = t430;
    *(uint64_t*)0x7fff001fed20 = v3038;

    // 0x140972116: and edx, 0x14e8b0
    *(bytes<0>*)<sym> = t431;

    // 0x14097211c: add r8d, edi
    *(bytes<0>*)<sym> = t432;

    // 0x140972122: and r8d, r10d
    *(bytes<0>*)<sym> = t433;

    // 0x140972127: cmp r8d, edi
    *(bytes<0>*)<sym> = t434;

    // 0x14097212d: add esi, ebx
    *(bytes<0>*)<sym> = t435;

    // 0x140972131: sub eax, edx
    *(bytes<0>*)<sym> = t436;

    // 0x140972135: cmp r9d, r8d
    *(bytes<0>*)<sym> = t437;

    // 0x14097213c: sub eax, edi
    *(bytes<0>*)<sym> = t438;

    // 0x14097213e: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t439;
    *(uint8_t*)0x7fff001fed1e = t440;
    *(uint8_t*)0x7fff001fed1d = t441;
    *(uint8_t*)0x7fff001fed1c = t442;
    *(uint8_t*)0x7fff001fed1b = t443;
    *(uint8_t*)0x7fff001fed1a = t444;
    *(uint8_t*)0x7fff001fed19 = t445;
    *(uint64_t*)0x7fff001fed18 = v3158;

    // 0x14097214b: lea r8d, [rax + r11]
    *(bytes<0>*)<sym> = t446;

    // 0x14097214f: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t447;
    *(uint8_t*)0x7fff001fed2e = t448;
    *(uint8_t*)0x7fff001fed2d = t449;
    *(uint8_t*)0x7fff001fed2c = t450;
    *(uint8_t*)0x7fff001fed2b = t451;
    *(uint8_t*)0x7fff001fed2a = t452;
    *(uint8_t*)0x7fff001fed29 = t453;
    *(uint64_t*)0x7fff001fed28 = v3180;

    // 0x140972159: and ecx, r10d
    *(bytes<0>*)<sym> = t454;

    // 0x14097215c: mov dword ptr [rbp - 0x54], ecx
    *(uint8_t*)0x7fff001feddf = t455;
    *(uint8_t*)0x7fff001fedde = t456;
    *(uint8_t*)0x7fff001feddd = t457;
    *(uint8_t*)0x7fff001feddc = t458;
    *(uint32_t*)0x7fff001feddc = v3195;

    // 0x14097216c: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t459;
    *(uint8_t*)0x7fff001fee1e = t460;
    *(uint8_t*)0x7fff001fee1d = t461;
    *(uint8_t*)0x7fff001fee1c = t462;
    *(uint8_t*)0x7fff001fee1b = t463;
    *(uint8_t*)0x7fff001fee1a = t464;
    *(uint8_t*)0x7fff001fee19 = t465;
    *(uint64_t*)0x7fff001fee18 = v3093;

    // 0x14097217b: and r9d, 0x44d3
    *(bytes<0>*)<sym> = t466;

    // 0x140972182: add r11d, esi
    *(bytes<0>*)<sym> = t467;

    // 0x140972185: and r11d, r10d
    *(bytes<0>*)<sym> = t468;

    // 0x14097218b: cmp r11d, 0x8a7458
    *(bytes<0>*)<sym> = t469;

    // 0x140972199: test esi, 0xffffff
    *(bytes<0>*)<sym> = t470;

    // 0x1409721a3: and r10d, ebx
    *(bytes<0>*)<sym> = t471;

    // 0x1409721a6: or r10d, r14d
    *(bytes<0>*)<sym> = t472;

    // 0x1409721ab: cmp ecx, r11d
    *(bytes<0>*)<sym> = t473;

    // 0x1409721b4: or edx, edi
    *(bytes<0>*)<sym> = t474;

    // 0x1409721b9: and ebx, edi
    *(bytes<0>*)<sym> = t475;

    // 0x1409721bb: or ebx, esi
    *(bytes<0>*)<sym> = t476;

    // 0x1409721bd: add ebx, r9d
    *(bytes<0>*)<sym> = t477;

    // 0x1409721c0: add r10d, r8d
    *(bytes<0>*)<sym> = t478;

    // 0x1409721c3: sub r10d, ebx
    *(bytes<0>*)<sym> = t479;

    // 0x1409721c6: add r10d, 0x2269
    *(bytes<0>*)<sym> = t480;

    // 0x1409721e7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t481;
    *(uint8_t*)0x7fff001fedb6 = t482;
    *(uint8_t*)0x7fff001fedb5 = t483;
    *(uint8_t*)0x7fff001fedb4 = t484;
    *(uint8_t*)0x7fff001fedb3 = t485;
    *(uint8_t*)0x7fff001fedb2 = t486;
    *(uint8_t*)0x7fff001fedb1 = t487;
    *(uint64_t*)0x7fff001fedb0 = v3440;

    // 0x1409721f5: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7b8e8e922f3ad3a5;

    // 0x1409721f8: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140972208: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7b8e8e922f3ad3a6;

    // 0x140972211: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3489;

    // 0x14097224b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3545;

    // 0x1409722bd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140972300: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140972343: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14097234e: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x1409723c0: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xcc;
    *(uint8_t*)0x7fff001fed36 = 0x8a;
    *(uint8_t*)0x7fff001fed35 = 0x77;
    *(uint8_t*)0x7fff001fed34 = 0xde;
    *(uint8_t*)0x7fff001fed33 = 0x21;
    *(uint8_t*)0x7fff001fed32 = 0x3b;
    *(uint8_t*)0x7fff001fed31 = 0xa0;
    *(uint64_t*)0x7fff001fed30 = v3982;

    // 0x1409723f4: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0xed;
    *(uint8_t*)0x7fff001fedee = 0x65;
    *(uint8_t*)0x7fff001feded = 0xea;
    *(uint8_t*)0x7fff001fedec = 0x29;
    *(uint8_t*)0x7fff001fedeb = 0x27;
    *(uint8_t*)0x7fff001fedea = 0xcf;
    *(uint8_t*)0x7fff001fede9 = 0x26;
    *(uint64_t*)0x7fff001fede8 = v3513;

    // 0x140972433: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v4107;

    // 0x140972484: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0xf;
    *(uint8_t*)0x7fff001fed41 = 0x86;
    *(uint64_t*)0x7fff001fed40 = v4196;

    // 0x14097254d: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x33;
    *(uint8_t*)0x7fff001fed6e = 0x76;
    *(uint8_t*)0x7fff001fed6d = 0x8;
    *(uint8_t*)0x7fff001fed6c = 0x20;
    *(uint8_t*)0x7fff001fed6b = 0xde;
    *(uint8_t*)0x7fff001fed6a = 0xe4;
    *(uint8_t*)0x7fff001fed69 = 0x4f;
    *(uint64_t*)0x7fff001fed68 = v4430;

    // 0x140972599: cmp r13, rcx
    *(bytes<0>*)<sym> = t488;

    // 0x1409725cb: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v3558;

    // 0x1409725d5: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xf9;
    *(uint8_t*)0x7fff001fedbe = 0xcd;
    *(uint8_t*)0x7fff001fedbd = 0xee;
    *(uint8_t*)0x7fff001fedbc = 0x5c;
    *(uint8_t*)0x7fff001fedbb = 0x5;
    *(uint8_t*)0x7fff001fedba = 0x33;
    *(uint8_t*)0x7fff001fedb9 = 0xfd;
    *(uint64_t*)0x7fff001fedb8 = v4593;

    // 0x1409725e1: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t489;
    *(uint8_t*)0x7fff001fed8e = t490;
    *(uint8_t*)0x7fff001fed8d = t491;
    *(uint8_t*)0x7fff001fed8c = t492;
    *(uint8_t*)0x7fff001fed8b = t493;
    *(uint8_t*)0x7fff001fed8a = t494;
    *(uint8_t*)0x7fff001fed89 = t495;
    *(uint64_t*)0x7fff001fed88 = v4608;

    // 0x1409725ec: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v4621;

    // 0x1409725fa: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t496;
    *(uint8_t*)0x7fff001fed86 = t497;
    *(uint8_t*)0x7fff001fed85 = t498;
    *(uint8_t*)0x7fff001fed84 = t499;
    *(uint8_t*)0x7fff001fed83 = t500;
    *(uint8_t*)0x7fff001fed82 = t501;
    *(uint8_t*)0x7fff001fed81 = t502;
    *(uint64_t*)0x7fff001fed80 = v4634;

    // 0x140972608: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t503;
    *(uint8_t*)0x7fff001fedc6 = t504;
    *(uint8_t*)0x7fff001fedc5 = t505;
    *(uint8_t*)0x7fff001fedc4 = t506;
    *(uint8_t*)0x7fff001fedc3 = t507;
    *(uint8_t*)0x7fff001fedc2 = t508;
    *(uint8_t*)0x7fff001fedc1 = t509;
    *(uint64_t*)0x7fff001fedc0 = v4647;

    // 0x140972613: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t510;
    *(uint8_t*)0x7fff001fed7e = t511;
    *(uint8_t*)0x7fff001fed7d = t512;
    *(uint8_t*)0x7fff001fed7c = t513;
    *(uint8_t*)0x7fff001fed7b = t514;
    *(uint8_t*)0x7fff001fed7a = t515;
    *(uint8_t*)0x7fff001fed79 = t516;
    *(uint64_t*)0x7fff001fed78 = v4660;

    // 0x140972621: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t517;
    *(uint8_t*)0x7fff001fed4e = t518;
    *(uint8_t*)0x7fff001fed4d = t519;
    *(uint8_t*)0x7fff001fed4c = t520;
    *(uint8_t*)0x7fff001fed4b = t521;
    *(uint8_t*)0x7fff001fed4a = t522;
    *(uint8_t*)0x7fff001fed49 = t523;
    *(uint64_t*)0x7fff001fed48 = v4673;

    // 0x14097263a: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001fed0f = t524;
    *(uint8_t*)0x7fff001fed0e = t525;
    *(uint8_t*)0x7fff001fed0d = t526;
    *(uint8_t*)0x7fff001fed0c = t527;
    *(uint8_t*)0x7fff001fed0b = t528;
    *(uint8_t*)0x7fff001fed0a = t529;
    *(uint8_t*)0x7fff001fed09 = t530;
    *(uint64_t*)0x7fff001fed08 = v4688;

    // 0x14097263e: and r8d, r14d
    *(bytes<0>*)<sym> = t531;

    // 0x140972644: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t532;
    *(uint8_t*)0x7fff001fed5e = t533;
    *(uint8_t*)0x7fff001fed5d = t534;
    *(uint8_t*)0x7fff001fed5c = t535;
    *(uint8_t*)0x7fff001fed5b = t536;
    *(uint8_t*)0x7fff001fed5a = t537;
    *(uint8_t*)0x7fff001fed59 = t538;
    *(uint64_t*)0x7fff001fed58 = v4704;

    // 0x140972723: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4966;

    // 0x140972749: and eax, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t539;

    // 0x14097274c: and eax, r10d
    *(bytes<0>*)<sym> = t540;

    // 0x140972752: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t541;
    *(uint8_t*)0x7fff001fee0e = t542;
    *(uint8_t*)0x7fff001fee0d = t543;
    *(uint8_t*)0x7fff001fee0c = t544;
    *(uint8_t*)0x7fff001fee0b = t545;
    *(uint8_t*)0x7fff001fee0a = t546;
    *(uint8_t*)0x7fff001fee09 = t547;
    *(uint64_t*)0x7fff001fee08 = v5025;

    // 0x140972792: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5111;

    // 0x140972837: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x30;
    *(uint8_t*)0x7fff001feda6 = 0x32;
    *(uint8_t*)0x7fff001feda5 = 0x7b;
    *(uint8_t*)0x7fff001feda4 = 0xd2;
    *(uint8_t*)0x7fff001feda3 = 0x2d;
    *(uint8_t*)0x7fff001feda2 = 0xc8;
    *(uint8_t*)0x7fff001feda1 = 0xe3;
    *(uint64_t*)0x7fff001feda0 = v5303;

    // 0x140972855: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0xa1;
    *(uint8_t*)0x7fff001fed9e = 0x67;
    *(uint8_t*)0x7fff001fed9d = 0x7b;
    *(uint8_t*)0x7fff001fed9c = 0x67;
    *(uint8_t*)0x7fff001fed9b = 0x20;
    *(uint8_t*)0x7fff001fed9a = 0xa2;
    *(uint8_t*)0x7fff001fed99 = 0x6e;
    *(uint64_t*)0x7fff001fed98 = v5343;

    // 0x140972879: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5384;

    // 0x1409728cb: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x30;
    *(uint8_t*)0x7fff001fedae = 0x88;
    *(uint8_t*)0x7fff001fedad = 0xce;
    *(uint8_t*)0x7fff001fedac = 0xe6;
    *(uint8_t*)0x7fff001fedab = 0xde;
    *(uint8_t*)0x7fff001fedaa = 0x6a;
    *(uint8_t*)0x7fff001feda9 = 0x69;
    *(uint64_t*)0x7fff001feda8 = v5486;

    // 0x140972905: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5550;

    // 0x140972913: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0xc8;
    *(uint8_t*)0x7fff001fed96 = 0x97;
    *(uint8_t*)0x7fff001fed95 = 0x39;
    *(uint8_t*)0x7fff001fed94 = 0x9f;
    *(uint8_t*)0x7fff001fed93 = 0x87;
    *(uint8_t*)0x7fff001fed92 = 0x88;
    *(uint8_t*)0x7fff001fed91 = 0xc2;
    *(uint64_t*)0x7fff001fed90 = v5581;

    // 0x140972a3d: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5923;

    // 0x140972a77: neg ecx
    *(bytes<0>*)<sym> = t548;

    // 0x140972a79: add ebx, ecx
    *(bytes<0>*)<sym> = t549;

    // 0x140972a7b: add ebx, 0x65888f
    *(bytes<0>*)<sym> = t550;

    // 0x140972a81: and edi, r14d
    *(bytes<0>*)<sym> = t551;

    // 0x140972a98: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t552;
    *(uint8_t*)0x7fff001fee06 = t553;
    *(uint8_t*)0x7fff001fee05 = t554;
    *(uint8_t*)0x7fff001fee04 = t555;
    *(uint8_t*)0x7fff001fee03 = t556;
    *(uint8_t*)0x7fff001fee02 = t557;
    *(uint8_t*)0x7fff001fee01 = t558;
    *(uint64_t*)0x7fff001fee00 = v6046;

    // 0x140972ad0: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t559;
    *(uint8_t*)0x7fff001fee1e = t560;
    *(uint8_t*)0x7fff001fee1d = t561;
    *(uint8_t*)0x7fff001fee1c = t562;
    *(uint8_t*)0x7fff001fee1b = t563;
    *(uint8_t*)0x7fff001fee1a = t564;
    *(uint8_t*)0x7fff001fee19 = t565;
    *(uint64_t*)0x7fff001fee18 = v6026;

    // 0x140972ad7: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t566;
    *(uint8_t*)0x7fff001fedf6 = t567;
    *(uint8_t*)0x7fff001fedf5 = t568;
    *(uint8_t*)0x7fff001fedf4 = t569;
    *(uint8_t*)0x7fff001fedf3 = t570;
    *(uint8_t*)0x7fff001fedf2 = t571;
    *(uint8_t*)0x7fff001fedf1 = t572;
    *(uint64_t*)0x7fff001fedf0 = v6149;

    // 0x140972bbd: or edx, 0x7ffff
    *(bytes<0>*)<sym> = t573;

    // 0x140972bca: lea r13d, [rdi - 0x6d8ba9]
    *(bytes<0>*)<sym> = t574;

    // 0x140972bd1: sub r13d, edx
    *(bytes<0>*)<sym> = t575;

    // 0x140972bdc: and r12d, eax
    *(bytes<0>*)<sym> = t576;

    // 0x140972bed: and ebx, eax
    *(bytes<0>*)<sym> = t577;

    // 0x140972bf1: cmp ecx, ebx
    *(bytes<0>*)<sym> = t578;

    // 0x140972bf6: add edi, eax
    *(bytes<0>*)<sym> = t579;

    // 0x140972bf8: add edi, 0xff927457
    *(bytes<0>*)<sym> = t580;

    // 0x140972c03: and edi, ecx
    *(bytes<0>*)<sym> = t581;

    // 0x140972c05: add edx, eax
    *(bytes<0>*)<sym> = t582;

    // 0x140972c07: neg edx
    *(bytes<0>*)<sym> = t583;

    // 0x140972c0b: test edx, 0xf80001
    *(bytes<0>*)<sym> = t584;

    // 0x140972c14: and ecx, eax
    *(bytes<0>*)<sym> = t585;

    // 0x140972c18: cmp r12d, edi
    *(bytes<0>*)<sym> = t586;

    // 0x140972c1e: or eax, ecx
    *(bytes<0>*)<sym> = t587;

    // 0x140972c20: cmp edi, dword ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = t588;

    // 0x140972c3c: mov qword ptr [rdi + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xf;
    *(uint8_t*)0x7fff001ff009 = 0x86;
    *(uint64_t*)0x7fff001ff008 = v6616;

    // 0x140972c4d: neg eax
    *(bytes<0>*)<sym> = t589;

    // 0x140972d28: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t590;
    *(uint8_t*)0x7fff001fee46 = t591;
    *(uint8_t*)0x7fff001fee45 = t592;
    *(uint8_t*)0x7fff001fee44 = t593;
    *(uint8_t*)0x7fff001fee43 = t594;
    *(uint8_t*)0x7fff001fee42 = t595;
    *(uint8_t*)0x7fff001fee41 = t596;
    *(uint64_t*)0x7fff001fee40 = v6924;

    // 0x140972d2c: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t597;
    *(uint8_t*)0x7fff001fee4e = t598;
    *(uint8_t*)0x7fff001fee4d = t599;
    *(uint8_t*)0x7fff001fee4c = t600;
    *(uint8_t*)0x7fff001fee4b = t601;
    *(uint8_t*)0x7fff001fee4a = t602;
    *(uint8_t*)0x7fff001fee49 = t603;
    *(uint64_t*)0x7fff001fee48 = v6376;

    // 0x140972d31: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t604;
    *(uint8_t*)0x7fff001fee76 = t605;
    *(uint8_t*)0x7fff001fee75 = t606;
    *(uint8_t*)0x7fff001fee74 = t607;
    *(uint8_t*)0x7fff001fee73 = t608;
    *(uint8_t*)0x7fff001fee72 = t609;
    *(uint8_t*)0x7fff001fee71 = t610;
    *(uint64_t*)0x7fff001fee70 = v6732;

    // 0x140972d36: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t611;
    *(uint8_t*)0x7fff001fef2e = t612;
    *(uint8_t*)0x7fff001fef2d = t613;
    *(uint8_t*)0x7fff001fef2c = t614;
    *(uint8_t*)0x7fff001fef2b = t615;
    *(uint8_t*)0x7fff001fef2a = t616;
    *(uint8_t*)0x7fff001fef29 = t617;
    *(uint64_t*)0x7fff001fef28 = v6887;

    // 0x140972d5d: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t618;
    *(uint8_t*)0x7fff001fef36 = t619;
    *(uint8_t*)0x7fff001fef35 = t620;
    *(uint8_t*)0x7fff001fef34 = t621;
    *(uint8_t*)0x7fff001fef33 = t622;
    *(uint8_t*)0x7fff001fef32 = t623;
    *(uint8_t*)0x7fff001fef31 = t624;
    *(uint64_t*)0x7fff001fef30 = v7011;

    // 0x140972d90: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t625;
    *(uint8_t*)0x7fff001fef9e = t626;
    *(uint8_t*)0x7fff001fef9d = t627;
    *(uint8_t*)0x7fff001fef9c = t628;
    *(uint8_t*)0x7fff001fef9b = t629;
    *(uint8_t*)0x7fff001fef9a = t630;
    *(uint8_t*)0x7fff001fef99 = t631;
    *(uint64_t*)0x7fff001fef98 = v7070;

    // 0x140972de6: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t632;
    *(uint8_t*)0x7fff001fefb6 = t633;
    *(uint8_t*)0x7fff001fefb5 = t634;
    *(uint8_t*)0x7fff001fefb4 = t635;
    *(uint8_t*)0x7fff001fefb3 = t636;
    *(uint8_t*)0x7fff001fefb2 = t637;
    *(uint8_t*)0x7fff001fefb1 = t638;
    *(uint64_t*)0x7fff001fefb0 = v7197;

    // 0x140972e3d: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t639;
    *(uint8_t*)0x7fff001fefde = t640;
    *(uint8_t*)0x7fff001fefdd = t641;
    *(uint8_t*)0x7fff001fefdc = t642;
    *(uint8_t*)0x7fff001fefdb = t643;
    *(uint8_t*)0x7fff001fefda = t644;
    *(uint8_t*)0x7fff001fefd9 = t645;
    *(uint64_t*)0x7fff001fefd8 = v7274;

    // 0x140972e85: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7345;

    // 0x140492b31: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x2b;
    *(uint64_t*)0x7fff001fee38 = 0x140492b36;

    // 0x140492b3e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x2b;
    *(uint64_t*)0x7fff001feff8 = 0x140492b42;

    // 0x1400f866b: push r14
    *(uint8_t*)0x7fff001feff7 = t646;
    *(uint8_t*)0x7fff001feff6 = t647;
    *(uint8_t*)0x7fff001feff5 = t648;
    *(uint8_t*)0x7fff001feff4 = t649;
    *(uint8_t*)0x7fff001feff3 = t650;
    *(uint8_t*)0x7fff001feff2 = t651;
    *(uint8_t*)0x7fff001feff1 = t652;
    *(uint64_t*)0x7fff001feff0 = v7600;

    // 0x1400f866d: push rsi
    *(uint8_t*)0x7fff001fefef = t653;
    *(uint8_t*)0x7fff001fefee = t654;
    *(uint8_t*)0x7fff001fefed = t655;
    *(uint8_t*)0x7fff001fefec = t656;
    *(uint8_t*)0x7fff001fefeb = t657;
    *(uint8_t*)0x7fff001fefea = t658;
    *(uint8_t*)0x7fff001fefe9 = t659;
    *(uint64_t*)0x7fff001fefe8 = v7608;

    // 0x1400f866e: push rdi
    *(uint8_t*)0x7fff001fefe7 = t660;
    *(uint8_t*)0x7fff001fefe6 = t661;
    *(uint8_t*)0x7fff001fefe5 = t662;
    *(uint8_t*)0x7fff001fefe4 = t663;
    *(uint8_t*)0x7fff001fefe3 = t664;
    *(uint8_t*)0x7fff001fefe2 = t665;
    *(uint8_t*)0x7fff001fefe1 = t666;
    *(uint64_t*)0x7fff001fefe0 = v7640;

    // 0x1400f866f: push rbx
    *(uint8_t*)0x7fff001fefdf = t667;
    *(uint8_t*)0x7fff001fefde = t668;
    *(uint8_t*)0x7fff001fefdd = t669;
    *(uint8_t*)0x7fff001fefdc = t670;
    *(uint8_t*)0x7fff001fefdb = t671;
    *(uint8_t*)0x7fff001fefda = t672;
    *(uint8_t*)0x7fff001fefd9 = t673;
    *(uint64_t*)0x7fff001fefd8 = v7638;

    // 0x1400f86a4: cmp rdx, rsi
    *(bytes<0>*)<sym> = t674;

    // 0x1400f86e9: cmp qword ptr [rdx + 8], rsi
    *(bytes<0>*)<sym> = t675;

    // 0x1400f8717: imul ecx, ebx, 0xe31258cb
    *(bytes<0>*)<sym> = t676;

    // 0x1400f871d: xor ecx, 0xb7ee5fdb
    *(bytes<0>*)<sym> = t677;
```
