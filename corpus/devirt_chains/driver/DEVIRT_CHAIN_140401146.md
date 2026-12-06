# Devirtualized pseudocode — chain driver_140401146

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140401146` |
| seed | `0x183987ce329c3012` |
| insns_emulated | `4000` |
| expected_insns | `1408` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13c4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1317 |
| raw mem_writes | 6463 |
| stmts after lifting | 2800 |
| constant-only writes before fold | 1303 |
| constant-only writes after fold  | 1303 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 743 |
| CSE duplicate RHS avoided | 101 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.26 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13c6
```

## CSE common sub-expressions

```
    t1 = (v3627 - v3629)
    t2 = (v3690 & v3688)
    t3 = (0x8 + v3675)
    t4 = (v3699 & v3688)
    t5 = (v3675 >> 0x28)
    t6 = zext<?>(v3723)
    t7 = (v3724 << 0x28)
    t8 = (v3732 | v3701)
    t9 = (v3776 - v3629)
   t10 = (v3853 - v3817)
   t11 = (v3863 & v3865)
   t12 = (v3768 * v3113)
   t13 = (v3790 + v3874)
   t14 = (v3878 & v3865)
   t15 = (v3790 >> 0x28)
   t16 = (v3874 >> 0x28)
   t17 = zext<?>(v3909)
   t18 = (v3910 << 0x28)
   t19 = (v3918 | v3880)
   t20 = (v3934 ^ v3932)
   t21 = (v3936 * v3932)
   t22 = (v3947 >> 0x3c)
   t23 = (v3956 >> 0x20)
   t24 = (v3958 >> (zext<64>(extract<7:0>(v3949)) & 0x3f))
   t25 = (v3965 ^ v3943)
   t26 = (v3994 ^ v3979)
   t27 = (v3996 * v3979)
   t28 = (v4007 >> 0x3c)
   t29 = (v4016 >> 0x20)
   t30 = (v4018 >> (zext<64>(extract<7:0>(v4009)) & 0x3f))
   t31 = (v3972 * v3932)
   t32 = (v4025 ^ v4003)
   t33 = (v4036 * v3979)
   t34 = (v4032 ^ v4043)
   t35 = concat(0x0, ((v4071 == 1) ? 0x1 : 0x0))
   t36 = (v4077 ^ v4075)
   t37 = (v4090 * v4075)
   t38 = (v4101 >> 0x3c)
   t39 = (v4110 >> 0x20)
   t40 = (v4112 >> (zext<64>(extract<7:0>(v4103)) & 0x3f))
   t41 = (v4119 ^ v4097)
   t42 = (v4126 * v4075)
   t43 = (v4133 ^ v4054)
   t44 = concat(0x0, ((v4163 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v4169)
   t46 = (v4188 ^ v4186)
   t47 = (v4190 * v4186)
   t48 = (v4201 >> 0x3c)
   t49 = (v4210 >> 0x20)
   t50 = (v4212 >> (zext<64>(extract<7:0>(v4203)) & 0x3f))
   t51 = (v4219 ^ v4197)
   t52 = (v4226 * v4186)
   t53 = (v4233 ^ v4054)
   t54 = concat(0x0, ((v4259 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v4272)
   t56 = (v3855 * v4273)
   t57 = (v4296 + v4280)
   t58 = (v4342 - v4344)
   t59 = (v4410 & v4412)
   t60 = (0x8 + v4408)
   t61 = (v4421 & v4412)
   t62 = (v4408 >> 0x28)
   t63 = zext<?>(v4445)
   t64 = (v4446 << 0x28)
   t65 = (v4423 - v4461)
   t66 = (v4463 + v4454)
   t67 = (v4471 * v4284)
   t68 = (v4493 + v4479)
   t69 = (v4543 - v4545)
   t70 = (v3739 - v4607)
   t71 = (v4609 * v4483)
   t72 = (v4625 + v4619)
   t73 = (v4670 - v4661)
   t74 = (v4680 + v4672)
   t75 = (v4776 - v4778)
   t76 = (v4780 * v4617)
   t77 = (v4808 + v4788)
   t78 = (v4593 + v4668)
   t79 = (v4852 - v4860)
   t80 = (v4926 * v4617)
   t81 = (v4983 + v4975)
   t82 = (v4953 * v4617)
   t83 = (v4997 + v4975)
   t84 = (v5064 * v4617)
   t85 = (v5128 + v5072)
   t86 = (v5197 >> 0x21)
   t87 = (v5241 & v5239)
   t88 = zext<?>(v5313)
   t89 = (v5326 >> 0x19)
   t90 = zext<?>(v5369)
   t91 = zext<?>(v5377)
   t92 = (v5385 >> 0x1a)
   t93 = zext<?>(v5412)
   t94 = concat(0x0, (((~(v5430) & ~(v5434)) == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v5455)
   t96 = zext<?>(v5466)
   t97 = zext<?>(v5490)
   t98 = (v5482 << 0x1a)
   t99 = (v5378 | v5498)
  t100 = (v5535 >> 0x34)
  t101 = concat(0x0, (((~(v5567) & ~(v5571)) == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v5575)
  t103 = concat(0x0, ((v5596 == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v5600)
  t105 = zext<?>(v5608)
  t106 = zext<?>(v5687)
  t107 = zext<?>(v5696)
  t108 = (v5713 & v5505)
  t109 = (v5705 << 0x34)
  t110 = (v5715 | v5722)
  t111 = (v5736 - v5729)
  t112 = (v5776 - v5746)
  t113 = (v5800 + v5792)
  t114 = (v5879 & v5875)
  t115 = (0xc8 + v5877)
  t116 = (v5888 & v5875)
  t117 = (v5877 >> 0x26)
  t118 = zext<?>(v5912)
  t119 = (v5913 << 0x26)
  t120 = (v5921 | v5890)
  t121 = (v5832 - v5928)
  t122 = (v5967 ^ v5963)
  t123 = (v5969 * v5963)
  t124 = (v5980 >> 0x3c)
  t125 = (v5989 >> 0x20)
  t126 = (v5991 >> (zext<64>(extract<7:0>(v5982)) & 0x3f))
  t127 = (v5998 ^ v5976)
  t128 = (v6022 * v5963)
  t129 = (v6035 ^ v6033)
  t130 = (v6037 * v6033)
  t131 = (v6048 >> 0x3c)
  t132 = (v6057 >> 0x20)
  t133 = (v6059 >> (zext<64>(extract<7:0>(v6050)) & 0x3f))
  t134 = (v6066 ^ v6044)
  t135 = (v6084 ^ v6082)
  t136 = (v6086 * v6082)
  t137 = (v6097 >> 0x3c)
  t138 = (v6106 >> 0x20)
  t139 = (v6108 >> (zext<64>(extract<7:0>(v6099)) & 0x3f))
  t140 = (v6080 * v6033)
  t141 = (v6115 ^ v6093)
  t142 = (v6126 * v6082)
  t143 = (v6133 ^ v6029)
  t144 = (v6146 ^ v6144)
  t145 = (v6148 * v6144)
  t146 = (v6159 >> 0x3c)
  t147 = (v6168 >> 0x20)
  t148 = (v6170 >> (zext<64>(extract<7:0>(v6161)) & 0x3f))
  t149 = (v6184 ^ v6137)
  t150 = (v6177 ^ v6155)
  t151 = (v6193 * v6144)
  t152 = (v6200 ^ v6029)
  t153 = (v6211 ^ v6204)
  t154 = (v6122 ^ v6029)
  t155 = (v6259 + v6241)
  t156 = (v6213 | v6186)
  t157 = concat(0x0, ((v6281 == 1) ? 0x1 : 0x0))
  t158 = (v6287 ^ v6285)
  t159 = (v6289 * v6285)
  t160 = (v6300 >> 0x3c)
  t161 = (v6309 >> 0x20)
  t162 = (v6311 >> (zext<64>(extract<7:0>(v6302)) & 0x3f))
  t163 = (v6318 ^ v6296)
  t164 = (v6325 * v6285)
  t165 = (v6332 ^ v6029)
  t166 = concat(0x0, ((v6351 == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v6357)
  t168 = (v6382 ^ v6378)
  t169 = (v6384 * v6378)
  t170 = (v6395 >> 0x3c)
  t171 = (v6404 >> 0x20)
  t172 = (v6406 >> (zext<64>(extract<7:0>(v6397)) & 0x3f))
  t173 = (v6413 ^ v6391)
  t174 = (v6429 ^ v6427)
  t175 = (v6431 * v6427)
  t176 = (v6442 >> 0x3c)
  t177 = (v6451 >> 0x20)
  t178 = (v6453 >> (zext<64>(extract<7:0>(v6444)) & 0x3f))
  t179 = (v6420 * v6378)
  t180 = (v6460 ^ v6438)
  t181 = (v6471 * v6427)
  t182 = (v6467 ^ v6478)
  t183 = (v6491 ^ v6489)
  t184 = (v6493 * v6489)
  t185 = (v6504 >> 0x3c)
  t186 = (v6513 >> 0x20)
  t187 = (v6515 >> (zext<64>(extract<7:0>(v6506)) & 0x3f))
  t188 = (v6529 ^ v6482)
  t189 = (v6522 ^ v6500)
  t190 = (v6538 * v6489)
  t191 = (v6545 ^ v6478)
  t192 = (v6556 ^ v6549)
  t193 = (v6558 | v6531)
  t194 = (v6574 ^ v6572)
  t195 = (v6576 * v6572)
  t196 = (v6587 >> 0x3c)
  t197 = (v6596 >> 0x20)
  t198 = (v6598 >> (zext<64>(extract<7:0>(v6589)) & 0x3f))
  t199 = (v6605 ^ v6583)
  t200 = (v6612 * v6572)
  t201 = (v6619 ^ v6478)
  t202 = (v6630 ^ v6623)
  t203 = (v6261 * v6365)
  t204 = (v6656 - v6639)
  t205 = (v6632 | v6565)
  t206 = concat(0x0, ((v6688 == 1) ? 0x1 : 0x0))
  t207 = (v6716 ^ v6714)
  t208 = (v6718 * v6714)
  t209 = (v6729 >> 0x3c)
  t210 = (v6738 >> 0x20)
  t211 = (v6740 >> (zext<64>(extract<7:0>(v6731)) & 0x3f))
  t212 = (v6747 ^ v6725)
  t213 = (v6754 * v6714)
  t214 = (v6761 ^ v6478)
  t215 = (v6791 - v6783)
  t216 = (v6801 + v6793)
  t217 = -(v7023)
  t218 = (v7033 - v6857)
  t219 = (v7266 + v7256)
  t220 = (v7313 + v7305)
  t221 = (v7626 ^ v7624)
  t222 = (v7628 * v7624)
  t223 = (v7639 >> 0x3c)
  t224 = (v7648 >> 0x20)
  t225 = (v7650 >> (zext<64>(extract<7:0>(v7641)) & 0x3f))
  t226 = (v7657 ^ v7635)
  t227 = (v7678 * v7624)
  t228 = (v7685 ^ v4054)
  t229 = (v7696 + v7689)
  t230 = (v7720 + v7712)
  t231 = (v6857 + v2792)
  t232 = (v7754 + v7746)
  t233 = -(v6380)
  t234 = (v7836 + v7844)
  t235 = (v7892 + v7885)
  t236 = (v8094 - v8096)
  t237 = zext<?>(v8133)
  t238 = zext<?>(v8136)
  t239 = zext<?>(v8144)
  t240 = zext<?>(v8147)
  t241 = (v8155 >> 0x1e)
  t242 = zext<?>(v8166)
  t243 = zext<?>(v8169)
  t244 = zext<?>(v8185)
  t245 = (v8186 << 0x1e)
  t246 = (v8148 | v8196)
  t247 = zext<?>(v8210)
  t248 = (v8218 >> 0x3c)
  t249 = concat(extract<63:8>(v8220), (extract<7:0>(v8220) + zext<?>(v8229)))
  t250 = zext<?>(v8254)
  t251 = (v8255 << 0x3c)
  t252 = (v8203 & v8264)
  t253 = (v8266 | v8257)
  t254 = (v8291 * v8273)
  t255 = (v8293 + v3022)
  t256 = (v8305 * v8273)
  t257 = (v8311 + v8307)
  t258 = (v8332 - v8325)
  t259 = (v8342 + v8334)
  t260 = (v8354 + v8362)
  t261 = (v8444 * v8446)
  t262 = (v8516 * v8510)
  t263 = (v8518 + v8448)
  t264 = (v8446 * v8514)
  t265 = (v8510 * v8442)
  t266 = (v8639 + v8530)
  t267 = (v8651 + v8659)
  t268 = -(v8696)
  t269 = (v8706 * v6358)
  t270 = (v8696 + v8710)
  t271 = (v8690 - v8714)
  t272 = (v8730 + v8722)
  t273 = (v8708 - v8744)
  t274 = (v8773 - v8714)
  t275 = zext<?>(v8852)
  t276 = zext<?>(v8855)
  t277 = zext<?>(v8863)
  t278 = zext<?>(v8874)
  t279 = zext<?>(v8879)
  t280 = zext<?>(v8887)
  t281 = zext<?>(v8896)
  t282 = zext<?>(v8899)
  t283 = zext<?>(v8908)
  t284 = (v8918 >> 0x1e)
  t285 = (v8927 >> 0x1d)
  t286 = zext<?>(v8936)
  t287 = concat(0x0, ((v8953 == 1) ? 0x1 : 0x0))
  t288 = concat(0x0, (((~(v8970) & ~(v8974)) == 1) ? 0x1 : 0x0))
  t289 = zext<?>(v8978)
  t290 = zext<?>(v8989)
  t291 = zext<?>(v8994)
  t292 = zext<?>(v9002)
  t293 = zext<?>(v9011)
  t294 = zext<?>(v9020)
  t295 = (v9012 << 0x1e)
  t296 = (v8909 | v9028)
  t297 = (v9042 >> 0x3c)
  t298 = (v9051 >> 0x3b)
  t299 = concat(extract<63:8>(v9053), (extract<7:0>(v9053) & 0xb))
  t300 = concat(0x33253a, ((v9069 == 1) ? 0x1 : 0x0))
  t301 = concat(extract<63:8>(v8979), ((v9082 == 1) ? 0x1 : 0x0))
  t302 = concat(0x0, (((v8953 == 1) ? 0x1 : 0x0) & ((v9082 == 1) ? 0x1 : 0x0)))
  t303 = concat(0x0, ((((v8953 == 1) ? 0x1 : 0x0) & ((v9082 == 1) ? 0x1 : 0x0)) | ((v9069 == 1) ? 0x1 : 0x0)))
  t304 = zext<?>(v9100)
  t305 = zext<?>(v9109)
  t306 = concat(extract<63:8>(v9110), ((v9123 == 1) ? 0x1 : 0x0))
  t307 = concat(0x0, ((((~(v8970) & ~(v8974)) == 1) ? 0x1 : 0x0) & ((v9123 == 1) ? 0x1 : 0x0)))
  t308 = concat(extract<63:8>(v9244), (((~(v9136) & ~(v9140)) == 1) ? 0x1 : 0x0))
  t309 = concat(extract<63:8>(v9244), ((((~(v9136) & ~(v9140)) == 1) ? 0x1 : 0x0) | ((((~(v8970) & ~(v8974)) == 1) ? 0x1 : 0x0) & ((v9123 == 1) ? 0x1 : 0x0))))
  t310 = concat(extract<63:8>(v9244), (((((~(v9136) & ~(v9140)) == 1) ? 0x1 : 0x0) | ((((~(v8970) & ~(v8974)) == 1) ? 0x1 : 0x0) & ((v9123 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v9053) & 0xb)))
  t311 = concat(0x0, (((((v8953 == 1) ? 0x1 : 0x0) & ((v9082 == 1) ? 0x1 : 0x0)) | ((v9069 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9044)))
  t312 = (v9035 & v9282)
  t313 = concat(0x0, ((((((v8953 == 1) ? 0x1 : 0x0) & ((v9082 == 1) ? 0x1 : 0x0)) | ((v9069 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9044)) - (((((~(v9136) & ~(v9140)) == 1) ? 0x1 : 0x0) | ((((~(v8970) & ~(v8974)) == 1) ? 0x1 : 0x0) & ((v9123 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v9053) & 0xb))))
  t314 = concat(0x0, (((((((v8953 == 1) ? 0x1 : 0x0) & ((v9082 == 1) ? 0x1 : 0x0)) | ((v9069 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9044)) - (((((~(v9136) & ~(v9140)) == 1) ? 0x1 : 0x0) | ((((~(v8970) & ~(v8974)) == 1) ? 0x1 : 0x0) & ((v9123 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v9053) & 0xb))) + 0x5))
  t315 = zext<?>(v9308)
  t316 = (v9309 << 0x3c)
  t317 = (v9284 | v9311)
  t318 = (v9325 * v9318)
  t319 = (v9331 * v9318)
  t320 = (v9333 + v3087)
  t321 = (v9345 + v9327)
  t322 = (v9368 * v9370)
  t323 = (v9370 - v8850)
  t324 = (v9372 - v8850)
  t325 = (v9395 + v8850)
  t326 = (v9399 - v9395)
  t327 = (v9376 - v9395)
  t328 = (v9468 * v9470)
  t329 = (v9476 * v9470)
  t330 = (v9478 + v3113)
  t331 = (v9490 + v9472)
  t332 = (v9522 - v9515)
  t333 = (v9532 + v9524)
  t334 = (v9548 + v9542)
  t335 = (v9575 - v9577)
  t336 = (v9612 - v9614)
  t337 = (v9638 - v9630)
  t338 = (v9648 + v9640)
  t339 = (v9664 - v9630)
  t340 = (v9686 - v9630)
  t341 = (v9712 + v9704)
  t342 = (v9726 * v9728)
  t343 = (v9730 + v9734)
  t344 = (v9734 - v9630)
  t345 = (v9776 + v9768)
  t346 = (v9630 + v2792)
  t347 = (v9818 + v9810)
  t348 = (v9853 * v9728)
  t349 = (v9859 + v9855)
  t350 = (v9881 + v9873)
  t351 = (v9903 + v9895)
  t352 = (v9925 + v9917)
  t353 = (v9947 + v9939)
  t354 = (v9993 + v7768)
  t355 = (v10009 + v10001)
  t356 = extract<63:56>(v2048)
  t357 = extract<55:48>(v2048)
  t358 = extract<47:40>(v2048)
  t359 = extract<39:32>(v2048)
  t360 = extract<31:24>(v2048)
  t361 = extract<23:16>(v2048)
  t362 = extract<15:8>(v2048)
  t363 = extract<63:56>(v2050)
  t364 = extract<55:48>(v2050)
  t365 = extract<47:40>(v2050)
  t366 = extract<39:32>(v2050)
  t367 = extract<31:24>(v2050)
  t368 = extract<23:16>(v2050)
  t369 = extract<15:8>(v2050)
  t370 = extract<63:56>(v2054)
  t371 = extract<55:48>(v2054)
  t372 = extract<47:40>(v2054)
  t373 = extract<39:32>(v2054)
  t374 = extract<31:24>(v2054)
  t375 = extract<23:16>(v2054)
  t376 = extract<15:8>(v2054)
  t377 = extract<63:56>(v2058)
  t378 = extract<55:48>(v2058)
  t379 = extract<47:40>(v2058)
  t380 = extract<39:32>(v2058)
  t381 = extract<31:24>(v2058)
  t382 = extract<23:16>(v2058)
  t383 = extract<15:8>(v2058)
  t384 = extract<63:56>(v2056)
  t385 = extract<55:48>(v2056)
  t386 = extract<47:40>(v2056)
  t387 = extract<39:32>(v2056)
  t388 = extract<31:24>(v2056)
  t389 = extract<23:16>(v2056)
  t390 = extract<15:8>(v2056)
  t391 = extract<63:56>(v2051)
  t392 = extract<55:48>(v2051)
  t393 = extract<47:40>(v2051)
  t394 = extract<39:32>(v2051)
  t395 = extract<31:24>(v2051)
  t396 = extract<23:16>(v2051)
  t397 = extract<15:8>(v2051)
  t398 = extract<63:56>(v2053)
  t399 = extract<55:48>(v2053)
  t400 = extract<47:40>(v2053)
  t401 = extract<39:32>(v2053)
  t402 = extract<31:24>(v2053)
  t403 = extract<23:16>(v2053)
  t404 = extract<15:8>(v2053)
  t405 = extract<63:56>(v2055)
  t406 = extract<55:48>(v2055)
  t407 = extract<47:40>(v2055)
  t408 = extract<39:32>(v2055)
  t409 = extract<31:24>(v2055)
  t410 = extract<23:16>(v2055)
  t411 = extract<15:8>(v2055)
  t412 = extract<63:56>(v2057)
  t413 = extract<55:48>(v2057)
  t414 = extract<47:40>(v2057)
  t415 = extract<39:32>(v2057)
  t416 = extract<31:24>(v2057)
  t417 = extract<23:16>(v2057)
  t418 = extract<15:8>(v2057)
  t419 = extract<63:56>(v2403)
  t420 = extract<55:48>(v2403)
  t421 = extract<47:40>(v2403)
  t422 = extract<39:32>(v2403)
  t423 = extract<31:24>(v2403)
  t424 = extract<23:16>(v2403)
  t425 = extract<15:8>(v2403)
  t426 = extract<63:56>(v2059)
  t427 = extract<55:48>(v2059)
  t428 = extract<47:40>(v2059)
  t429 = extract<39:32>(v2059)
  t430 = extract<31:24>(v2059)
  t431 = extract<23:16>(v2059)
  t432 = extract<15:8>(v2059)
  t433 = extract<63:56>(v2049)
  t434 = extract<55:48>(v2049)
  t435 = extract<47:40>(v2049)
  t436 = extract<39:32>(v2049)
  t437 = extract<31:24>(v2049)
  t438 = extract<23:16>(v2049)
  t439 = extract<15:8>(v2049)
  t440 = extract<63:56>(v2983)
  t441 = extract<55:48>(v2983)
  t442 = extract<47:40>(v2983)
  t443 = extract<39:32>(v2983)
  t444 = extract<31:24>(v2983)
  t445 = extract<23:16>(v2983)
  t446 = extract<15:8>(v2983)
  t447 = extract<63:56>(v2996)
  t448 = extract<55:48>(v2996)
  t449 = extract<47:40>(v2996)
  t450 = extract<39:32>(v2996)
  t451 = extract<31:24>(v2996)
  t452 = extract<23:16>(v2996)
  t453 = extract<15:8>(v2996)
  t454 = extract<63:56>(v3022)
  t455 = extract<55:48>(v3022)
  t456 = extract<47:40>(v3022)
  t457 = extract<39:32>(v3022)
  t458 = extract<31:24>(v3022)
  t459 = extract<23:16>(v3022)
  t460 = extract<15:8>(v3022)
  t461 = extract<63:56>(v3035)
  t462 = extract<55:48>(v3035)
  t463 = extract<47:40>(v3035)
  t464 = extract<39:32>(v3035)
  t465 = extract<31:24>(v3035)
  t466 = extract<23:16>(v3035)
  t467 = extract<15:8>(v3035)
  t468 = extract<63:56>(v3061)
  t469 = extract<55:48>(v3061)
  t470 = extract<47:40>(v3061)
  t471 = extract<39:32>(v3061)
  t472 = extract<31:24>(v3061)
  t473 = extract<23:16>(v3061)
  t474 = extract<15:8>(v3061)
  t475 = extract<63:56>(v3087)
  t476 = extract<55:48>(v3087)
  t477 = extract<47:40>(v3087)
  t478 = extract<39:32>(v3087)
  t479 = extract<31:24>(v3087)
  t480 = extract<23:16>(v3087)
  t481 = extract<15:8>(v3087)
  t482 = extract<63:56>(v3100)
  t483 = extract<55:48>(v3100)
  t484 = extract<47:40>(v3100)
  t485 = extract<39:32>(v3100)
  t486 = extract<31:24>(v3100)
  t487 = extract<23:16>(v3100)
  t488 = extract<15:8>(v3100)
  t489 = extract<63:56>(v3113)
  t490 = extract<55:48>(v3113)
  t491 = extract<47:40>(v3113)
  t492 = extract<39:32>(v3113)
  t493 = extract<31:24>(v3113)
  t494 = extract<23:16>(v3113)
  t495 = extract<15:8>(v3113)
  t496 = extract<63:56>(v3126)
  t497 = extract<55:48>(v3126)
  t498 = extract<47:40>(v3126)
  t499 = extract<39:32>(v3126)
  t500 = extract<31:24>(v3126)
  t501 = extract<23:16>(v3126)
  t502 = extract<15:8>(v3126)
  t503 = extract<63:56>(v3139)
  t504 = extract<55:48>(v3139)
  t505 = extract<47:40>(v3139)
  t506 = extract<39:32>(v3139)
  t507 = extract<31:24>(v3139)
  t508 = extract<23:16>(v3139)
  t509 = extract<15:8>(v3139)
  t510 = extract<63:56>(v3152)
  t511 = extract<55:48>(v3152)
  t512 = extract<47:40>(v3152)
  t513 = extract<39:32>(v3152)
  t514 = extract<31:24>(v3152)
  t515 = extract<23:16>(v3152)
  t516 = extract<15:8>(v3152)
  t517 = extract<63:56>(v3539)
  t518 = extract<55:48>(v3539)
  t519 = extract<47:40>(v3539)
  t520 = extract<39:32>(v3539)
  t521 = extract<31:24>(v3539)
  t522 = extract<23:16>(v3539)
  t523 = extract<15:8>(v3539)
  t524 = extract<63:56>(v3675)
  t525 = extract<55:48>(v3675)
  t526 = extract<47:40>(v3675)
  t527 = extract<39:32>(v3675)
  t528 = extract<31:24>(v3675)
  t529 = extract<23:16>(v3675)
  t530 = extract<15:8>(v3675)
  t531 = (v3701 - v3692)
  t532 = (extract<31:0>(v3708) + zext<?>(v3717))
  t533 = (v3880 - v3867)
  t534 = ((extract<31:0>(v3894) + extract<31:0>(v3887)) + zext<?>(v3903))
  t535 = (v4047 - v4056)
  t536 = extract<63:56>(v3992)
  t537 = extract<55:48>(v3992)
  t538 = extract<47:40>(v3992)
  t539 = extract<39:32>(v3992)
  t540 = extract<31:24>(v3992)
  t541 = extract<23:16>(v3992)
  t542 = extract<15:8>(v3992)
  t543 = extract<63:56>(v4054)
  t544 = extract<55:48>(v4054)
  t545 = extract<47:40>(v4054)
  t546 = extract<39:32>(v4054)
  t547 = extract<31:24>(v4054)
  t548 = extract<23:16>(v4054)
  t549 = extract<15:8>(v4054)
  t550 = (v4148 - v4155)
  t551 = (extract<31:0>(v4167) & extract<31:0>(v4073))
  t552 = extract<31:24>(v4169)
  t553 = extract<23:16>(v4169)
  t554 = extract<15:8>(v4169)
  t555 = (v4237 - v4244)
  t556 = extract<31:0>(v4261)
  t557 = (v4169 & extract<31:0>(v4261))
  t558 = extract<63:56>(v4358)
  t559 = extract<55:48>(v4358)
  t560 = extract<47:40>(v4358)
  t561 = extract<39:32>(v4358)
  t562 = extract<31:24>(v4358)
  t563 = extract<23:16>(v4358)
  t564 = extract<15:8>(v4358)
  t565 = (v4423 - v4414)
  t566 = (extract<31:0>(v4430) + zext<?>(v4439))
  t567 = extract<63:56>(v4559)
  t568 = extract<55:48>(v4559)
  t569 = extract<47:40>(v4559)
  t570 = extract<39:32>(v4559)
  t571 = extract<31:24>(v4559)
  t572 = extract<23:16>(v4559)
  t573 = extract<15:8>(v4559)
  t574 = extract<31:0>(v5296)
  t575 = (v5313 & 0x3ffffff)
  t576 = extract<31:0>(v5387)
  t577 = -(v5369)
  t578 = (v5412 + extract<31:0>(v5436))
  t579 = (v5455 & 0x3ffffff)
  t580 = (0x3ffffff & v5455)
  t581 = -(v5466)
  t582 = (extract<31:0>(v5387) + extract<31:0>(v5436))
  t583 = (v5575 & 0x3ffffff)
  t584 = (extract<31:0>(v5598) & extract<31:0>(v5436))
  t585 = (v5600 | extract<31:0>(v5573))
  t586 = extract<31:0>(v5537)
  t587 = (v5687 + v5608)
  t588 = extract<63:56>(v5729)
  t589 = extract<55:48>(v5729)
  t590 = extract<47:40>(v5729)
  t591 = extract<39:32>(v5729)
  t592 = extract<31:24>(v5729)
  t593 = extract<23:16>(v5729)
  t594 = extract<15:8>(v5729)
  t595 = extract<63:56>(v5824)
  t596 = extract<55:48>(v5824)
  t597 = extract<47:40>(v5824)
  t598 = extract<39:32>(v5824)
  t599 = extract<31:24>(v5824)
  t600 = extract<23:16>(v5824)
  t601 = extract<15:8>(v5824)
  t602 = (v5890 - v5881)
  t603 = (extract<31:0>(v5897) + zext<?>(v5906))
  t604 = extract<63:56>(v5928)
  t605 = extract<55:48>(v5928)
  t606 = extract<47:40>(v5928)
  t607 = extract<39:32>(v5928)
  t608 = extract<31:24>(v5928)
  t609 = extract<23:16>(v5928)
  t610 = extract<15:8>(v5928)
  t611 = extract<63:56>(v6007)
  t612 = extract<55:48>(v6007)
  t613 = extract<47:40>(v6007)
  t614 = extract<39:32>(v6007)
  t615 = extract<31:24>(v6007)
  t616 = extract<23:16>(v6007)
  t617 = extract<15:8>(v6007)
  t618 = extract<63:56>(v6241)
  t619 = extract<55:48>(v6241)
  t620 = extract<47:40>(v6241)
  t621 = extract<39:32>(v6241)
  t622 = extract<31:24>(v6241)
  t623 = extract<23:16>(v6241)
  t624 = extract<15:8>(v6241)
  t625 = (v6336 - v6343)
  t626 = (extract<31:0>(v6355) & extract<31:0>(v6283))
  t627 = extract<63:56>(v6358)
  t628 = extract<55:48>(v6358)
  t629 = extract<47:40>(v6358)
  t630 = extract<39:32>(v6358)
  t631 = extract<31:24>(v6357)
  t632 = extract<23:16>(v6357)
  t633 = extract<15:8>(v6357)
  t634 = extract<63:56>(v6765)
  t635 = extract<55:48>(v6765)
  t636 = extract<47:40>(v6765)
  t637 = extract<39:32>(v6765)
  t638 = extract<31:24>(v6765)
  t639 = extract<23:16>(v6765)
  t640 = extract<15:8>(v6765)
  t641 = extract<63:56>(v7768)
  t642 = extract<55:48>(v7768)
  t643 = extract<47:40>(v7768)
  t644 = extract<39:32>(v7768)
  t645 = extract<31:24>(v7768)
  t646 = extract<23:16>(v7768)
  t647 = extract<15:8>(v7768)
  t648 = extract<63:56>(v7928)
  t649 = extract<55:48>(v7928)
  t650 = extract<47:40>(v7928)
  t651 = extract<39:32>(v7928)
  t652 = extract<31:24>(v7928)
  t653 = extract<23:16>(v7928)
  t654 = extract<15:8>(v7928)
  t655 = extract<63:56>(v8110)
  t656 = extract<55:48>(v8110)
  t657 = extract<47:40>(v8110)
  t658 = extract<39:32>(v8110)
  t659 = extract<31:24>(v8110)
  t660 = extract<23:16>(v8110)
  t661 = extract<15:8>(v8110)
  t662 = extract<31:0>(v8131)
  t663 = (v8133 & 0x3fffffff)
  t664 = extract<31:0>((0x28 + v8131))
  t665 = (v8144 & 0x3fffffff)
  t666 = extract<31:0>(v8159)
  t667 = (v8166 & 0x3fffffff)
  t668 = (v8147 - v8136)
  t669 = (extract<31:0>(v8159) + zext<?>(v8179))
  t670 = (v8185 & 0x3fffffff)
  t671 = (v8210 - v8169)
  t672 = (extract<7:0>(v8220) + zext<?>(v8229))
  t673 = zext<?>(v8253)
  t674 = extract<63:56>(v8273)
  t675 = extract<55:48>(v8273)
  t676 = extract<47:40>(v8273)
  t677 = extract<39:32>(v8273)
  t678 = extract<31:24>(v8273)
  t679 = extract<23:16>(v8273)
  t680 = extract<15:8>(v8273)
  t681 = extract<63:56>(v8366)
  t682 = extract<55:48>(v8366)
  t683 = extract<47:40>(v8366)
  t684 = extract<39:32>(v8366)
  t685 = extract<31:24>(v8366)
  t686 = extract<23:16>(v8366)
  t687 = extract<15:8>(v8366)
  t688 = extract<63:56>(v8831)
  t689 = extract<55:48>(v8831)
  t690 = extract<47:40>(v8831)
  t691 = extract<39:32>(v8831)
  t692 = extract<31:24>(v8831)
  t693 = extract<23:16>(v8831)
  t694 = extract<15:8>(v8831)
  t695 = extract<31:0>(v8850)
  t696 = (v8852 & 0xde0a859)
  t697 = (v8855 + v8855)
  t698 = extract<31:0>((v8850 + v8872))
  t699 = (v8874 & 0x3fffffff)
  t700 = -(v8863)
  t701 = extract<31:0>((v8850 + v8888))
  t702 = (v8896 + 0x2de0a859)
  t703 = (v8899 & 0x3fffffff)
  t704 = (extract<31:0>(v8929) & 0x264a750f)
  t705 = (v8879 - 0x2de0a859)
  t706 = (v8908 - v8879)
  t707 = (extract<31:0>(v8920) + extract<31:0>(v8959))
  t708 = extract<31:0>((v8979 + v8987))
  t709 = (v8989 & 0x3fffffff)
  t710 = (v8989 - v8936)
  t711 = (v9002 - extract<31:0>(v8976))
  t712 = (0x3fffffff & v9011)
  t713 = (v8994 - 0x33253a87)
  t714 = (v8978 & 0x3fffffff)
  t715 = (v8936 + extract<31:0>(v8976))
  t716 = -(v9100)
  t717 = (v9109 & 0x3fffffff)
  t718 = (v9020 - v8994)
  t719 = extract<63:56>(v9144)
  t720 = extract<55:48>(v9144)
  t721 = extract<47:40>(v9144)
  t722 = extract<39:32>(v9144)
  t723 = extract<31:24>(v9144)
  t724 = extract<23:16>(v9144)
  t725 = extract<15:8>(v9144)
  t726 = extract<63:56>(v9157)
  t727 = extract<55:48>(v9157)
  t728 = extract<47:40>(v9157)
  t729 = extract<39:32>(v9157)
  t730 = extract<31:24>(v9157)
  t731 = extract<23:16>(v9157)
  t732 = extract<15:8>(v9157)
  t733 = extract<63:56>(v9170)
  t734 = extract<55:48>(v9170)
  t735 = extract<47:40>(v9170)
  t736 = extract<39:32>(v9170)
  t737 = extract<31:24>(v9170)
  t738 = extract<23:16>(v9170)
  t739 = extract<15:8>(v9170)
  t740 = extract<63:56>(v8315)
  t741 = extract<55:48>(v8315)
  t742 = extract<47:40>(v8315)
  t743 = extract<39:32>(v8315)
  t744 = extract<31:24>(v8315)
  t745 = extract<23:16>(v8315)
  t746 = extract<15:8>(v8315)
  t747 = extract<63:56>(v9207)
  t748 = extract<55:48>(v9207)
  t749 = extract<47:40>(v9207)
  t750 = extract<39:32>(v9207)
  t751 = extract<31:24>(v9207)
  t752 = extract<23:16>(v9207)
  t753 = extract<15:8>(v9207)
  t754 = extract<63:56>(v8680)
  t755 = extract<55:48>(v8680)
  t756 = extract<47:40>(v8680)
  t757 = extract<39:32>(v8680)
  t758 = extract<31:24>(v8680)
  t759 = extract<23:16>(v8680)
  t760 = extract<15:8>(v8680)
  t761 = extract<63:56>(v9244)
  t762 = extract<55:48>(v9244)
  t763 = extract<47:40>(v9244)
  t764 = extract<39:32>(v9244)
  t765 = extract<31:24>(v9244)
  t766 = extract<23:16>(v9244)
  t767 = extract<15:8>(v9244)
  t768 = (((((((v8953 == 1) ? 0x1 : 0x0) & ((v9082 == 1) ? 0x1 : 0x0)) | ((v9069 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9044)) - (((((~(v9136) & ~(v9140)) == 1) ? 0x1 : 0x0) | ((((~(v8970) & ~(v8974)) == 1) ? 0x1 : 0x0) & ((v9123 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v9053) & 0xb))) + 0x5)
  t769 = zext<?>(v9307)
  t770 = extract<63:56>(v9349)
  t771 = extract<55:48>(v9349)
  t772 = extract<47:40>(v9349)
  t773 = extract<39:32>(v9349)
  t774 = extract<31:24>(v9349)
  t775 = extract<23:16>(v9349)
  t776 = extract<15:8>(v9349)
  t777 = extract<63:56>(v9449)
  t778 = extract<55:48>(v9449)
  t779 = extract<47:40>(v9449)
  t780 = extract<39:32>(v9449)
  t781 = extract<31:24>(v9449)
  t782 = extract<23:16>(v9449)
  t783 = extract<15:8>(v9449)
  t784 = extract<63:56>(v9494)
  t785 = extract<55:48>(v9494)
  t786 = extract<47:40>(v9494)
  t787 = extract<39:32>(v9494)
  t788 = extract<31:24>(v9494)
  t789 = extract<23:16>(v9494)
  t790 = extract<15:8>(v9494)
  t791 = extract<63:56>(v9556)
  t792 = extract<55:48>(v9556)
  t793 = extract<47:40>(v9556)
  t794 = extract<39:32>(v9556)
  t795 = extract<31:24>(v9556)
  t796 = extract<23:16>(v9556)
  t797 = extract<15:8>(v9556)
  t798 = extract<63:56>(v9593)
  t799 = extract<55:48>(v9593)
  t800 = extract<47:40>(v9593)
  t801 = extract<39:32>(v9593)
  t802 = extract<31:24>(v9593)
  t803 = extract<23:16>(v9593)
  t804 = extract<15:8>(v9593)
  t805 = extract<63:56>(v9834)
  t806 = extract<55:48>(v9834)
  t807 = extract<47:40>(v9834)
  t808 = extract<39:32>(v9834)
  t809 = extract<31:24>(v9834)
  t810 = extract<23:16>(v9834)
  t811 = extract<15:8>(v9834)
  t812 = extract<7:0>(v10079)
  t813 = (0x2 * extract<7:0>(v10079))
  t814 = (0x3 * extract<7:0>(v10079))
  t815 = (0x4 * extract<7:0>(v10079))
  t816 = (0x5 * extract<7:0>(v10079))
  t817 = (0x6 * extract<7:0>(v10079))
  t818 = (0x7 * extract<7:0>(v10079))
  t819 = (0x8 * extract<7:0>(v10079))
  t820 = (0x9 * extract<7:0>(v10079))
  t821 = (0xa * extract<7:0>(v10079))
  t822 = (0xb * extract<7:0>(v10079))
  t823 = (0xc * extract<7:0>(v10079))
  t824 = (0xd * extract<7:0>(v10079))
  t825 = (0xe * extract<7:0>(v10079))
  t826 = (0xf * extract<7:0>(v10079))
  t827 = (0x10 * extract<7:0>(v10079))
  t828 = (0x11 * extract<7:0>(v10079))
  t829 = (0x12 * extract<7:0>(v10079))
  t830 = (0x13 * extract<7:0>(v10079))
  t831 = (0x14 * extract<7:0>(v10079))
  t832 = (0x15 * extract<7:0>(v10079))
  t833 = (0x16 * extract<7:0>(v10079))
  t834 = (0x17 * extract<7:0>(v10079))
  t835 = (0x18 * extract<7:0>(v10079))
  t836 = (0x19 * extract<7:0>(v10079))
  t837 = (0x1a * extract<7:0>(v10079))
  t838 = (0x1b * extract<7:0>(v10079))
  t839 = (0x1c * extract<7:0>(v10079))
  t840 = (0x1d * extract<7:0>(v10079))
  t841 = (0x1e * extract<7:0>(v10079))
  t842 = (0x1f * extract<7:0>(v10079))
  t843 = (0x20 * extract<7:0>(v10079))
  t844 = (0x21 * extract<7:0>(v10079))
  t845 = (0x22 * extract<7:0>(v10079))
  t846 = (0x23 * extract<7:0>(v10079))
  t847 = (0x24 * extract<7:0>(v10079))
  t848 = (0x25 * extract<7:0>(v10079))
  t849 = (0x26 * extract<7:0>(v10079))
  t850 = (0x27 * extract<7:0>(v10079))
  t851 = (0x28 * extract<7:0>(v10079))
  t852 = (0x29 * extract<7:0>(v10079))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421aeb2c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1411c62f2: mov rbp, rsp
    rbp = v2770;

    // 0x1411c62fc: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1411c6307: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1411c630f: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1411c6348: mov r11, rdi
    r11 = v2849;

    // 0x1411c6388: mov rcx, rdx
    rcx = v2926;

    // 0x1411c638b: mov r13, rdx
    r13 = v2926;

    // 0x1411c639e: or r10, r11
    r10 = v2911;

    // 0x1411c63a1: imul rdi, r10
    rdi = v2948;

    // 0x1411c63ab: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1411c63b4: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1411c63cc: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1411c63d5: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1411c63e1: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1411c63f0: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1411c63ff: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1411c640e: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x1411c641d: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x1411c642c: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1411c6438: mov r14, qword ptr [r12 + 0x150]
    r14 = v2403;

    // 0x1411c6447: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x1411c6453: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1411c647d: mov rcx, r13
    rcx = v2936;

    // 0x1411c6490: imul rdi, r10
    rdi = v3199;

    // 0x1411c64b5: mov rcx, r13
    rcx = v2936;

    // 0x1411c64c8: imul rdi, r10
    rdi = v3261;

    // 0x1411c64ed: mov rcx, r13
    rcx = v2936;

    // 0x1411c6500: imul rdi, r10
    rdi = v3323;

    // 0x1411c6525: mov rcx, r13
    rcx = v2936;

    // 0x1411c6538: imul rdi, r10
    rdi = v3385;

    // 0x1411c655d: mov rcx, r13
    rcx = v2936;

    // 0x1411c6570: imul rdi, r10
    rdi = v3447;

    // 0x1411c6595: mov rcx, r13
    rcx = v2936;

    // 0x1411c65a8: imul rdi, r10
    rdi = v3509;

    // 0x1411c65bc: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3113;

    // 0x1411c65d1: mov rcx, r13
    rcx = v2936;

    // 0x1411c65e8: imul rdi, r10
    rdi = v3584;

    // 0x1411c65ef: mov r11, r8
    r11 = v2805;

    // 0x1411c6603: mov rax, rsi
    rax = v3539;

    // 0x1411c660a: sub rax, rbx
    rax = t1;

    // 0x1411c6623: mov rsi, rdx
    rsi = v3656;

    // 0x1411c662a: mov r8, qword ptr [rax + rbx]
    r8 = v3126;

    // 0x1411c663c: mov rax, r8
    rax = v3675;

    // 0x1411c663f: and rax, rdx
    rax = t2;

    // 0x1411c6642: lea rcx, [r8 + 8]
    rcx = t3;

    // 0x1411c6646: and rcx, rdx
    rcx = t4;

    // 0x1411c6649: shr r8, 0x28
    r8 = t5;

    // 0x1411c6650: adc r8d, 0
    r8 = t6;

    // 0x1411c6654: shl r8, 0x28
    r8 = t7;

    // 0x1411c6658: or r8, rcx
    r8 = t8;

    // 0x1411c6679: mov rax, r8
    rax = v3739;

    // 0x1411c667c: sub rax, rbx
    rax = t9;

    // 0x1411c6683: mov rcx, qword ptr [rax + rbx]
    rcx = v3126;

    // 0x1411c66a5: imul rdi, r10
    rdi = v3811;

    // 0x1411c66b0: mov rax, rdx
    rax = v3817;

    // 0x1411c66ba: mov r13, r11
    r13 = v3604;

    // 0x1411c66c1: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3022;

    // 0x1411c66c5: sub rsi, rdx
    rsi = t10;

    // 0x1411c66c8: mov r11, rcx
    r11 = v3790;

    // 0x1411c66d5: and r11, rax
    r11 = t11;

    // 0x1411c66d8: imul r14, qword ptr [rbp - 0x78]
    r14 = t12;

    // 0x1411c66dd: lea rbx, [rcx + r14]
    rbx = t13;

    // 0x1411c66e1: and rbx, rax
    rbx = t14;

    // 0x1411c66e4: shr rcx, 0x28
    rcx = t15;

    // 0x1411c66e8: shr r14, 0x28
    r14 = t16;

    // 0x1411c66ef: adc r14d, ecx
    r14 = t17;

    // 0x1411c66f2: shl r14, 0x28
    r14 = t18;

    // 0x1411c66f6: or r14, rbx
    r14 = t19;

    // 0x1411c6703: mov rax, r14
    rax = v3925;

    // 0x1411c6706: xor rax, rbx
    rax = t20;

    // 0x1411c6709: imul rax, rbx
    rax = t21;

    // 0x1411c670d: mov rcx, rax
    rcx = v3943;

    // 0x1411c6710: shr rcx, 0x3c
    rcx = t22;

    // 0x1411c6714: mov r11, rax
    r11 = v3943;

    // 0x1411c6717: shr r11, 0x20
    r11 = t23;

    // 0x1411c671b: shr r11, cl
    r11 = t24;

    // 0x1411c671e: xor r11, rax
    r11 = t25;

    // 0x1411c6732: mov rax, r14
    rax = v3925;

    // 0x1411c6735: mov r12, r14
    r12 = v3925;

    // 0x1411c6738: xor r12, rdx
    r12 = t26;

    // 0x1411c673b: imul r12, rdx
    r12 = t27;

    // 0x1411c673f: mov rcx, r12
    rcx = v4003;

    // 0x1411c6742: shr rcx, 0x3c
    rcx = t28;

    // 0x1411c6746: mov r14, r12
    r14 = v4003;

    // 0x1411c6749: shr r14, 0x20
    r14 = t29;

    // 0x1411c674d: shr r14, cl
    r14 = t30;

    // 0x1411c6750: imul r11, rbx
    r11 = t31;

    // 0x1411c6754: xor r14, r12
    r14 = t32;

    // 0x1411c6757: imul r14, rdx
    r14 = t33;

    // 0x1411c675b: xor r11, r14
    r11 = t34;

    // 0x1411c675e: mov rdx, r14
    rdx = v4043;

    // 0x1411c6770: sete bl
    rbx = t35;

    // 0x1411c677d: mov r14, rax
    r14 = v3992;

    // 0x1411c6784: xor r14, r11
    r14 = t36;

    // 0x1411c6787: imul r14, r11
    r14 = t37;

    // 0x1411c678b: mov rcx, r14
    rcx = v4097;

    // 0x1411c678e: shr rcx, 0x3c
    rcx = t38;

    // 0x1411c6792: mov r12, r14
    r12 = v4097;

    // 0x1411c6795: shr r12, 0x20
    r12 = t39;

    // 0x1411c6799: shr r12, cl
    r12 = t40;

    // 0x1411c679c: xor r12, r14
    r12 = t41;

    // 0x1411c679f: imul r12, r11
    r12 = t42;

    // 0x1411c67aa: xor r12, rdx
    r12 = t43;

    // 0x1411c67bf: sete cl
    rcx = t44;

    // 0x1411c67c2: and ecx, ebx
    rcx = t45;

    // 0x1411c67c4: mov r12d, ecx
    r12 = t45;

    // 0x1411c67d7: mov rbx, rax
    rbx = v3992;

    // 0x1411c67da: xor rbx, r11
    rbx = t46;

    // 0x1411c67dd: imul rbx, r11
    rbx = t47;

    // 0x1411c67e1: mov rcx, rbx
    rcx = v4197;

    // 0x1411c67e4: shr rcx, 0x3c
    rcx = t48;

    // 0x1411c67e8: mov r14, rbx
    r14 = v4197;

    // 0x1411c67eb: shr r14, 0x20
    r14 = t49;

    // 0x1411c67ef: shr r14, cl
    r14 = t50;

    // 0x1411c67f2: xor r14, rbx
    r14 = t51;

    // 0x1411c67f5: imul r14, r11
    r14 = t52;

    // 0x1411c67f9: xor r14, rdx
    r14 = t53;

    // 0x1411c680b: sete al
    rax = t54;

    // 0x1411c6814: mov ecx, r12d
    rcx = t45;

    // 0x1411c6817: and ecx, eax
    rcx = t55;

    // 0x1411c6819: imul rsi, rcx
    rsi = t56;

    // 0x1411c681d: mov r14, rcx
    r14 = v4273;

    // 0x1411c6820: mov r12, qword ptr [rbp - 0x38]
    r12 = v3821;

    // 0x1411c682a: add r15, rsi
    r15 = t57;

    // 0x1411c6833: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3656;

    // 0x1411c683b: add r9, r15
    r9 = v4320;

    // 0x1411c683e: mov rax, qword ptr [rbp - 0x70]
    rax = v3675;

    // 0x1411c6842: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3061;

    // 0x1411c6849: sub rax, rcx
    rax = t58;

    // 0x1411c6850: add rax, rcx
    rax = v4344;

    // 0x1411c686b: mov r13, qword ptr [rbp - 0x68]
    r13 = v2807;

    // 0x1411c687f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2936;

    // 0x1411c6887: imul r9, r10
    r9 = v4402;

    // 0x1411c688b: mov r15, qword ptr [rbp - 0x20]
    r15 = v3022;

    // 0x1411c688f: mov r11, r15
    r11 = v4408;

    // 0x1411c689c: and r11, rdi
    r11 = t59;

    // 0x1411c689f: lea rbx, [r15 + 8]
    rbx = t60;

    // 0x1411c68a3: and rbx, rdi
    rbx = t61;

    // 0x1411c68a6: shr r15, 0x28
    r15 = t62;

    // 0x1411c68ad: adc r15d, 0
    r15 = t63;

    // 0x1411c68b1: shl r15, 0x28
    r15 = t64;

    // 0x1411c68bc: sub rbx, rdx
    rbx = t65;

    // 0x1411c68bf: add rbx, r15
    rbx = t66;

    // 0x1411c68c2: imul rbx, r14
    rbx = t67;

    // 0x1411c68c6: mov r11, r14
    r11 = v4284;

    // 0x1411c68cf: add rcx, rbx
    rcx = t68;

    // 0x1411c68d2: mov r15, qword ptr [rbp - 0x30]
    r15 = v3604;

    // 0x1411c68dc: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3656;

    // 0x1411c68e4: add rax, rcx
    rax = v4519;

    // 0x1411c68e7: mov r14, qword ptr [rbp - 0x78]
    r14 = v3113;

    // 0x1411c68eb: mov rcx, r14
    rcx = v4541;

    // 0x1411c68ee: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2983;

    // 0x1411c68f2: sub rcx, rdx
    rcx = t69;

    // 0x1411c68f9: add rcx, rdx
    rcx = v4545;

    // 0x1411c6914: mov rdi, r13
    rdi = v4381;

    // 0x1411c692b: imul r9, r10
    r9 = v4601;

    // 0x1411c6936: sub r8, rcx
    r8 = t70;

    // 0x1411c6939: mov r13, r11
    r13 = v4483;

    // 0x1411c693c: imul r8, r11
    r8 = t71;

    // 0x1411c6947: add r11, r8
    r11 = t72;

    // 0x1411c6967: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3022;

    // 0x1411c696b: mov rbx, rdx
    rbx = v4668;

    // 0x1411c696e: sub rbx, r8
    rbx = t73;

    // 0x1411c697b: add r15, rbx
    r15 = t74;

    // 0x1411c698b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3656;

    // 0x1411c6993: add rbx, r15
    rbx = v4692;

    // 0x1411c699a: mov r15, rsi
    r15 = v4700;

    // 0x1411c69bb: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3048;

    // 0x1411c69d0: imul r11, r10
    r11 = v4764;

    // 0x1411c69d4: mov rsi, r14
    rsi = v4541;

    // 0x1411c69de: sub rsi, r12
    rsi = t75;

    // 0x1411c69e1: imul rsi, r13
    rsi = t76;

    // 0x1411c69ee: add r9, rsi
    r9 = t77;

    // 0x1411c69fb: add r8, r9
    r8 = v4832;

    // 0x1411c69fe: add rax, rdx
    rax = t78;

    // 0x1411c6a01: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3604;

    // 0x1411c6a05: sub rax, rdx
    rax = t79;

    // 0x1411c6a0c: add rax, rcx
    rax = v4651;

    // 0x1411c6a27: mov r10, rdi
    r10 = v4582;

    // 0x1411c6a2d: mov rcx, rbx
    rcx = v4750;

    // 0x1411c6a60: mov rcx, rdx
    rcx = v4860;

    // 0x1411c6a63: mov rdi, r12
    rdi = v4778;

    // 0x1411c6a70: imul rsi, r13
    rsi = t80;

    // 0x1411c6a74: add rsi, rdi
    rsi = t81;

    // 0x1411c6a77: mov r9, rsi
    r9 = v4987;

    // 0x1411c6a7a: imul rbx, r13
    rbx = t82;

    // 0x1411c6a7e: add rbx, rdi
    rbx = t83;

    // 0x1411c6ac8: imul rsi, r13
    rsi = t84;

    // 0x1411c6ad9: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2936;

    // 0x1411c6ae9: sub rdi, rax
    rdi = v5088;

    // 0x1411c6af1: sub rcx, rax
    rcx = v5096;

    // 0x1411c6af4: sub rcx, rdi
    rcx = v5120;

    // 0x1411c6af7: add rcx, rsi
    rcx = t85;

    // 0x1411c6afd: add r8, rax
    r8 = v5144;

    // 0x1411c6b00: add r8, rdi
    r8 = v5152;

    // 0x1411c6b07: add r8, rcx
    r8 = v5160;

    // 0x1411c6b0a: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3074;

    // 0x1411c6b11: mov rax, rdx
    rax = v5180;

    // 0x1411c6b18: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3126;

    // 0x1411c6b23: mov rsi, rcx
    rsi = v5191;

    // 0x1411c6b26: mov rdi, rcx
    rdi = v5191;

    // 0x1411c6b29: shr rsi, 0x21
    rsi = t86;

    // 0x1411c6b31: add rsi, rax
    rsi = v5193;

    // 0x1411c6b4a: mov rax, rdi
    rax = v5199;

    // 0x1411c6b4d: and rax, rcx
    rax = t87;

    // 0x1411c6b56: mov rcx, rsi
    rcx = v5212;

    // 0x1411c6b61: add rcx, rax
    rcx = v5257;

    // 0x1411c6b68: mov rax, qword ptr [rbp - 0x60]
    rax = v3035;

    // 0x1411c6b70: lea edi, [rcx + rax]
    rdi = t88;

    // 0x1411c6b73: mov r13d, edi
    r13 = t88;

    // 0x1411c6b76: sub edi, edx
    rdi = t88;

    // 0x1411c6b78: mov r9, rax
    r9 = v5296;

    // 0x1411c6b7b: shr r9, 0x19
    r9 = t89;

    // 0x1411c6b7f: mov rdx, rcx
    rdx = v5278;

    // 0x1411c6b98: and r13d, r10d
    r13 = t90;

    // 0x1411c6b9b: and edi, r10d
    rdi = t91;

    // 0x1411c6b9e: mov r11, rax
    r11 = v5296;

    // 0x1411c6ba1: shr r11, 0x1a
    r11 = t92;

    // 0x1411c6ba5: mov r9, rcx
    r9 = v5278;

    // 0x1411c6bb2: add r9d, r11d
    r9 = t93;

    // 0x1411c6bbb: seta r15b
    r15 = t94;

    // 0x1411c6bc9: add r9d, r15d
    r9 = t95;

    // 0x1411c6bcc: mov r13d, r9d
    r13 = t95;

    // 0x1411c6bcf: and r13d, r10d
    r13 = t96;

    // 0x1411c6bd2: sub r9d, edx
    r9 = t95;

    // 0x1411c6bd5: sub r9d, r14d
    r9 = t95;

    // 0x1411c6bd8: and r10d, r9d
    r10 = t97;

    // 0x1411c6bdb: shl r9, 0x1a
    r9 = t98;

    // 0x1411c6bdf: or rdi, r9
    rdi = t99;

    // 0x1411c6be2: mov r9, rcx
    r9 = v5278;

    // 0x1411c6bef: mov r9, rax
    r9 = v5296;

    // 0x1411c6bf2: shr r9, 0x34
    r9 = t100;

    // 0x1411c6c02: seta al
    rax = t101;

    // 0x1411c6c05: add r11d, r15d
    r11 = t102;

    // 0x1411c6c12: sete r12b
    r12 = t103;

    // 0x1411c6c16: and r12d, r15d
    r12 = t104;

    // 0x1411c6c19: or r12d, eax
    r12 = t105;

    // 0x1411c6c3f: add esi, r9d
    rsi = t106;

    // 0x1411c6c42: add esi, r12d
    rsi = t107;

    // 0x1411c6c45: sub esi, r10d
    rsi = t107;

    // 0x1411c6c52: and rcx, rdi
    rcx = t108;

    // 0x1411c6c55: shl rsi, 0x34
    rsi = t109;

    // 0x1411c6c59: or rcx, rsi
    rcx = t110;

    // 0x1411c6c5c: mov rax, qword ptr [rbp - 0xb0]
    rax = v3152;

    // 0x1411c6c63: sub rax, rcx
    rax = t111;

    // 0x1411c6c66: mov rsi, rcx
    rsi = v5729;

    // 0x1411c6c70: mov r10, qword ptr [rbp - 0x28]
    r10 = v2881;

    // 0x1411c6c82: mov r14, qword ptr [rbp - 0x68]
    r14 = v2807;

    // 0x1411c6c90: sub rcx, rsi
    rcx = t112;

    // 0x1411c6c93: sub rcx, rax
    rcx = v5784;

    // 0x1411c6ca0: add rdx, rcx
    rdx = t113;

    // 0x1411c6ca3: add rax, rsi
    rax = v5746;

    // 0x1411c6ca6: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3656;

    // 0x1411c6cae: add rdx, rax
    rdx = v5810;

    // 0x1411c6cb5: mov rax, qword ptr [rbp - 0x18]
    rax = v5220;

    // 0x1411c6cb9: mov rax, qword ptr [rax + r15]
    rax = v4874;

    // 0x1411c6cc4: mov rax, qword ptr [rbx + r15]
    rax = v4874;

    // 0x1411c6ce7: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3022;

    // 0x1411c6ceb: mov rcx, rsi
    rcx = v5877;

    // 0x1411c6cee: and rcx, rax
    rcx = t114;

    // 0x1411c6cf1: lea rdx, [rsi + 0xc8]
    rdx = t115;

    // 0x1411c6cf8: and rdx, rax
    rdx = t116;

    // 0x1411c6cfb: shr rsi, 0x26
    rsi = t117;

    // 0x1411c6d02: adc esi, 0
    rsi = t118;

    // 0x1411c6d05: shl rsi, 0x26
    rsi = t119;

    // 0x1411c6d09: or rsi, rdx
    rsi = t120;

    // 0x1411c6d19: sub r15, rsi
    r15 = t121;

    // 0x1411c6d26: mov r11, qword ptr [rbp - 0x58]
    r11 = v3139;

    // 0x1411c6d2a: mov rdi, r11
    rdi = v5965;

    // 0x1411c6d2d: xor rdi, rsi
    rdi = t122;

    // 0x1411c6d30: imul rdi, rsi
    rdi = t123;

    // 0x1411c6d34: mov rcx, rdi
    rcx = v5976;

    // 0x1411c6d37: shr rcx, 0x3c
    rcx = t124;

    // 0x1411c6d3b: mov rdx, rdi
    rdx = v5976;

    // 0x1411c6d3e: shr rdx, 0x20
    rdx = t125;

    // 0x1411c6d42: shr rdx, cl
    rdx = t126;

    // 0x1411c6d48: imul r15, rax
    r15 = v5955;

    // 0x1411c6d53: xor rdx, rdi
    rdx = t127;

    // 0x1411c6d56: imul rdx, rsi
    rdx = t128;

    // 0x1411c6d64: mov rsi, r11
    rsi = v5965;

    // 0x1411c6d67: xor rsi, rax
    rsi = t129;

    // 0x1411c6d6a: imul rsi, rax
    rsi = t130;

    // 0x1411c6d6e: mov rcx, rsi
    rcx = v6044;

    // 0x1411c6d71: shr rcx, 0x3c
    rcx = t131;

    // 0x1411c6d75: mov rdi, rsi
    rdi = v6044;

    // 0x1411c6d78: shr rdi, 0x20
    rdi = t132;

    // 0x1411c6d7c: shr rdi, cl
    rdi = t133;

    // 0x1411c6d7f: xor rdi, rsi
    rdi = t134;

    // 0x1411c6d82: mov r9, rdi
    r9 = v6073;

    // 0x1411c6d8f: mov r8, r11
    r8 = v5965;

    // 0x1411c6d92: xor r8, rdi
    r8 = t135;

    // 0x1411c6d95: imul r8, rdi
    r8 = t136;

    // 0x1411c6d99: mov rcx, r8
    rcx = v6093;

    // 0x1411c6d9c: shr rcx, 0x3c
    rcx = t137;

    // 0x1411c6da0: mov rsi, r8
    rsi = v6093;

    // 0x1411c6da3: shr rsi, 0x20
    rsi = t138;

    // 0x1411c6da7: shr rsi, cl
    rsi = t139;

    // 0x1411c6daa: imul r9, rax
    r9 = t140;

    // 0x1411c6dae: xor rsi, r8
    rsi = t141;

    // 0x1411c6db1: imul rsi, rdi
    rsi = t142;

    // 0x1411c6db5: xor rsi, rdx
    rsi = t143;

    // 0x1411c6dc2: mov rdi, r11
    rdi = v5965;

    // 0x1411c6dc5: xor rdi, rax
    rdi = t144;

    // 0x1411c6dc8: imul rdi, rax
    rdi = t145;

    // 0x1411c6dcc: mov rcx, rdi
    rcx = v6155;

    // 0x1411c6dcf: shr rcx, 0x3c
    rcx = t146;

    // 0x1411c6dd3: mov r8, rdi
    r8 = v6155;

    // 0x1411c6dd6: shr r8, 0x20
    r8 = t147;

    // 0x1411c6dda: shr r8, cl
    r8 = t148;

    // 0x1411c6de7: xor rcx, rsi
    rcx = t149;

    // 0x1411c6dea: xor r8, rdi
    r8 = t150;

    // 0x1411c6ded: imul r8, rax
    r8 = t151;

    // 0x1411c6df1: xor r8, rdx
    r8 = t152;

    // 0x1411c6dfe: xor rdi, r8
    rdi = t153;

    // 0x1411c6e0b: xor r9, rdx
    r9 = t154;

    // 0x1411c6e1f: add rax, r9
    rax = t155;

    // 0x1411c6e24: or rdi, rcx
    rdi = t156;

    // 0x1411c6e27: sete sil
    rsi = t157;

    // 0x1411c6e35: mov r9, r11
    r9 = v5965;

    // 0x1411c6e38: xor r9, rdi
    r9 = t158;

    // 0x1411c6e3b: imul r9, rdi
    r9 = t159;

    // 0x1411c6e3f: mov rcx, r9
    rcx = v6296;

    // 0x1411c6e42: shr rcx, 0x3c
    rcx = t160;

    // 0x1411c6e46: mov r8, r9
    r8 = v6296;

    // 0x1411c6e49: shr r8, 0x20
    r8 = t161;

    // 0x1411c6e4d: shr r8, cl
    r8 = t162;

    // 0x1411c6e50: xor r8, r9
    r8 = t163;

    // 0x1411c6e53: imul r8, rdi
    r8 = t164;

    // 0x1411c6e57: xor r8, rdx
    r8 = t165;

    // 0x1411c6e6c: sete cl
    rcx = t166;

    // 0x1411c6e6f: and ecx, esi
    rcx = t167;

    // 0x1411c6e71: mov r11, rcx
    r11 = v6358;

    // 0x1411c6e82: mov r13, qword ptr [rbp - 0x50]
    r13 = v2983;

    // 0x1411c6e86: mov rdx, r13
    rdx = v6380;

    // 0x1411c6e89: xor rdx, rdi
    rdx = t168;

    // 0x1411c6e8c: imul rdx, rdi
    rdx = t169;

    // 0x1411c6e90: mov rcx, rdx
    rcx = v6391;

    // 0x1411c6e93: shr rcx, 0x3c
    rcx = t170;

    // 0x1411c6e97: mov rsi, rdx
    rsi = v6391;

    // 0x1411c6e9a: shr rsi, 0x20
    rsi = t171;

    // 0x1411c6e9e: shr rsi, cl
    rsi = t172;

    // 0x1411c6ea1: xor rsi, rdx
    rsi = t173;

    // 0x1411c6eae: mov r9, r13
    r9 = v6380;

    // 0x1411c6eb1: xor r9, r8
    r9 = t174;

    // 0x1411c6eb4: imul r9, r8
    r9 = t175;

    // 0x1411c6eb8: mov rcx, r9
    rcx = v6438;

    // 0x1411c6ebb: shr rcx, 0x3c
    rcx = t176;

    // 0x1411c6ebf: mov rdx, r9
    rdx = v6438;

    // 0x1411c6ec2: shr rdx, 0x20
    rdx = t177;

    // 0x1411c6ec6: shr rdx, cl
    rdx = t178;

    // 0x1411c6ec9: imul rsi, rdi
    rsi = t179;

    // 0x1411c6ecd: xor rdx, r9
    rdx = t180;

    // 0x1411c6ed0: imul rdx, r8
    rdx = t181;

    // 0x1411c6ed4: xor rsi, rdx
    rsi = t182;

    // 0x1411c6ee1: mov r8, r13
    r8 = v6380;

    // 0x1411c6ee4: xor r8, rdi
    r8 = t183;

    // 0x1411c6ee7: imul r8, rdi
    r8 = t184;

    // 0x1411c6eeb: mov rcx, r8
    rcx = v6500;

    // 0x1411c6eee: shr rcx, 0x3c
    rcx = t185;

    // 0x1411c6ef2: mov r9, r8
    r9 = v6500;

    // 0x1411c6ef5: shr r9, 0x20
    r9 = t186;

    // 0x1411c6ef9: shr r9, cl
    r9 = t187;

    // 0x1411c6f06: xor rcx, rsi
    rcx = t188;

    // 0x1411c6f09: xor r9, r8
    r9 = t189;

    // 0x1411c6f0c: imul r9, rdi
    r9 = t190;

    // 0x1411c6f10: xor r9, rdx
    r9 = t191;

    // 0x1411c6f1d: xor rsi, r9
    rsi = t192;

    // 0x1411c6f20: or rsi, rcx
    rsi = t193;

    // 0x1411c6f2d: mov r8, r13
    r8 = v6380;

    // 0x1411c6f30: xor r8, rdi
    r8 = t194;

    // 0x1411c6f33: imul r8, rdi
    r8 = t195;

    // 0x1411c6f37: mov rcx, r8
    rcx = v6583;

    // 0x1411c6f3a: shr rcx, 0x3c
    rcx = t196;

    // 0x1411c6f3e: mov r9, r8
    r9 = v6583;

    // 0x1411c6f41: shr r9, 0x20
    r9 = t197;

    // 0x1411c6f45: shr r9, cl
    r9 = t198;

    // 0x1411c6f48: xor r9, r8
    r9 = t199;

    // 0x1411c6f4b: imul r9, rdi
    r9 = t200;

    // 0x1411c6f4f: xor r9, rdx
    r9 = t201;

    // 0x1411c6f5c: xor rcx, r9
    rcx = t202;

    // 0x1411c6f5f: imul rax, r11
    rax = t203;

    // 0x1411c6f63: mov r8, r10
    r8 = v5759;

    // 0x1411c6f69: mov r11, r14
    r11 = v5767;

    // 0x1411c6f79: sub rdi, rax
    rdi = t204;

    // 0x1411c6f88: or rcx, rsi
    rcx = t205;

    // 0x1411c6f90: sete cl
    rcx = t206;

    // 0x1411c6f96: mov r10, rcx
    r10 = v6694;

    // 0x1411c6fa7: mov r8, r13
    r8 = v6380;

    // 0x1411c6faa: xor r8, rsi
    r8 = t207;

    // 0x1411c6fad: imul r8, rsi
    r8 = t208;

    // 0x1411c6fb1: mov rcx, r8
    rcx = v6725;

    // 0x1411c6fb4: shr rcx, 0x3c
    rcx = t209;

    // 0x1411c6fb8: mov r9, r8
    r9 = v6725;

    // 0x1411c6fbb: shr r9, 0x20
    r9 = t210;

    // 0x1411c6fbf: shr r9, cl
    r9 = t211;

    // 0x1411c6fc2: xor r9, r8
    r9 = t212;

    // 0x1411c6fc5: imul r9, rsi
    r9 = t213;

    // 0x1411c6fc9: xor r9, rdx
    r9 = t214;

    // 0x1411c6fd3: add rdi, rax
    rdi = v6639;

    // 0x1411c6fd6: mov rcx, r9
    rcx = v6765;

    // 0x1411c6fd9: sub rcx, rdi
    rcx = t215;

    // 0x1411c6fe6: add rax, rcx
    rax = t216;

    // 0x1411c6ff3: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3074;

    // 0x1411c6ffa: mov r8, r9
    r8 = v6813;

    // 0x1411c6ffd: xor r8, rdx
    r8 = v6811;

    // 0x1411c7004: mov rcx, r8
    rcx = v6824;

    // 0x1411c700b: mov rsi, r8
    rsi = v6824;

    // 0x1411c7019: add rax, rdi
    rax = v6783;

    // 0x1411c702d: mov r8, r9
    r8 = v6813;

    // 0x1411c7030: mov r10, r9
    r10 = v6813;

    // 0x1411c7033: xor r8, rdi
    r8 = v6876;

    // 0x1411c703a: mov rcx, r8
    rcx = v6889;

    // 0x1411c7041: mov rdx, r8
    rdx = v6889;

    // 0x1411c705f: mov r8, r9
    r8 = v6813;

    // 0x1411c7062: xor r8, rdi
    r8 = v6936;

    // 0x1411c7069: mov rcx, r8
    rcx = v6947;

    // 0x1411c7070: mov r9, r8
    r9 = v6947;

    // 0x1411c70a1: mov r14, qword ptr [rbp - 0x40]
    r14 = v2849;

    // 0x1411c70a8: mov r9, rax
    r9 = v6857;

    // 0x1411c70ab: neg r9
    r9 = t217;

    // 0x1411c70b8: sub rdx, rax
    rdx = t218;

    // 0x1411c70de: mov rbx, r10
    rbx = v6880;

    // 0x1411c70e1: xor r10, r8
    r10 = v7080;

    // 0x1411c70e8: mov rcx, r10
    rcx = v7091;

    // 0x1411c70ef: mov r11, r10
    r11 = v7091;

    // 0x1411c712b: mov r10, rbx
    r10 = v7082;

    // 0x1411c712e: mov r14, rbx
    r14 = v7082;

    // 0x1411c7131: xor r10, r8
    r10 = v7174;

    // 0x1411c7138: mov rcx, r10
    rcx = v7187;

    // 0x1411c713f: mov rbx, r10
    rbx = v7187;

    // 0x1411c7161: mov rsi, r9
    rsi = v7025;

    // 0x1411c7164: sub rsi, rdx
    rsi = v7254;

    // 0x1411c7174: add rdi, rsi
    rdi = t219;

    // 0x1411c7182: add rdx, rdi
    rdx = v7282;

    // 0x1411c7185: sub r9, rdx
    r9 = v7025;

    // 0x1411c7192: add r8, r9
    r8 = t220;

    // 0x1411c719f: mov r15, r14
    r15 = v7178;

    // 0x1411c71a2: mov r11, r14
    r11 = v7178;

    // 0x1411c71a5: xor r11, r10
    r11 = v7323;

    // 0x1411c71ac: mov rcx, r11
    rcx = v7336;

    // 0x1411c71b3: mov r9, r11
    r9 = v7336;

    // 0x1411c71ca: xor r14, rbx
    r14 = v7372;

    // 0x1411c71d1: mov rcx, r14
    rcx = v7381;

    // 0x1411c71d8: mov r11, r14
    r11 = v7381;

    // 0x1411c71fa: mov rbx, r15
    rbx = v7325;

    // 0x1411c71fd: xor rbx, r10
    rbx = v7432;

    // 0x1411c7204: mov rcx, rbx
    rcx = v7443;

    // 0x1411c720b: mov r14, rbx
    r14 = v7443;

    // 0x1411c7246: mov rbx, r15
    rbx = v7325;

    // 0x1411c7249: xor rbx, r11
    rbx = v7515;

    // 0x1411c7250: mov rcx, rbx
    rcx = v7526;

    // 0x1411c7257: mov r14, rbx
    r14 = v7526;

    // 0x1411c7278: mov r9, qword ptr [rbp - 0x10]
    r9 = v3656;

    // 0x1411c727f: mov r14, qword ptr [rbp - 0x68]
    r14 = v2807;

    // 0x1411c72a3: mov r11, qword ptr [rbp - 0x48]
    r11 = v3992;

    // 0x1411c72a7: xor r11, r9
    r11 = t221;

    // 0x1411c72aa: imul r11, r9
    r11 = t222;

    // 0x1411c72ae: mov rcx, r11
    rcx = v7635;

    // 0x1411c72b1: shr rcx, 0x3c
    rcx = t223;

    // 0x1411c72b5: mov r10, r11
    r10 = v7635;

    // 0x1411c72b8: shr r10, 0x20
    r10 = t224;

    // 0x1411c72bc: shr r10, cl
    r10 = t225;

    // 0x1411c72cb: xor r10, r11
    r10 = t226;

    // 0x1411c72ce: imul r10, r9
    r10 = t227;

    // 0x1411c72d2: xor r10, qword ptr [rbp - 0x98]
    r10 = t228;

    // 0x1411c72d9: sub rsi, rdi
    rsi = v7256;

    // 0x1411c72dc: add rsi, r10
    rsi = t229;

    // 0x1411c72df: sub rsi, r8
    rsi = v7704;

    // 0x1411c72ec: add rcx, rsi
    rcx = t230;

    // 0x1411c72ef: add rax, qword ptr [rbp - 0xe8]
    rax = t231;

    // 0x1411c72f6: add rax, rdx
    rax = v7730;

    // 0x1411c72f9: add rax, r8
    rax = v7738;

    // 0x1411c7306: add rdx, rax
    rdx = t232;

    // 0x1411c730d: add rdx, rcx
    rdx = v7756;

    // 0x1411c7314: or r12, qword ptr [rbp - 0x58]
    r12 = v7043;

    // 0x1411c7318: mov rcx, r12
    rcx = v7787;

    // 0x1411c7349: mov rdi, r14
    rdi = v7586;

    // 0x1411c735c: sub rax, r13
    rax = t233;

    // 0x1411c735f: add rdx, rax
    rdx = t234;

    // 0x1411c736e: mov r10, qword ptr [rbp - 0x110]
    r10 = v5836;

    // 0x1411c7375: mov rsi, r10
    rsi = v7881;

    // 0x1411c737b: sub rax, rdx
    rax = v7844;

    // 0x1411c737e: add rax, rsi
    rax = t235;

    // 0x1411c7381: add r9, r13
    r9 = v6380;

    // 0x1411c7384: add r9, rdx
    r9 = v7908;

    // 0x1411c738b: add r9, rax
    r9 = v7916;

    // 0x1411c739f: mov rsi, r14
    rsi = v7586;

    // 0x1411c73a5: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3009;

    // 0x1411c73ac: mov rax, rdi
    rax = v7958;

    // 0x1411c73c1: mov r11, r14
    r11 = v7586;

    // 0x1411c73d0: or r13, qword ptr [rbp - 0xa0]
    r13 = v2911;

    // 0x1411c73e8: or r13, r15
    r13 = v8002;

    // 0x1411c73eb: mov r9, r15
    r9 = v7595;

    // 0x1411c73ee: or r13, qword ptr [rbp - 0x28]
    r13 = v8030;

    // 0x1411c73f2: or r13, r12
    r13 = v8039;

    // 0x1411c73f9: or r13, rbx
    r13 = v8046;

    // 0x1411c73fc: imul rcx, r13
    rcx = v7972;

    // 0x1411c740a: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3087;

    // 0x1411c7411: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2996;

    // 0x1411c7418: sub rcx, rdx
    rcx = t236;

    // 0x1411c741f: add rcx, rdx
    rcx = v8096;

    // 0x1411c742e: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3152;

    // 0x1411c7435: mov ecx, esi
    rcx = t237;

    // 0x1411c7437: and ecx, ebx
    rcx = t238;

    // 0x1411c7439: lea r14d, [rsi + 0x28]
    r14 = t239;

    // 0x1411c743d: and r14d, ebx
    r14 = t240;

    // 0x1411c7440: mov rdx, rsi
    rdx = v8131;

    // 0x1411c7443: mov r8, rsi
    r8 = v8131;

    // 0x1411c7446: shr rdx, 0x1e
    rdx = t241;

    // 0x1411c744a: mov esi, edx
    rsi = t242;

    // 0x1411c744c: and esi, ebx
    rsi = t243;

    // 0x1411c7451: adc edx, 0
    rdx = t244;

    // 0x1411c7454: mov ecx, edx
    rcx = t244;

    // 0x1411c7456: shl rdx, 0x1e
    rdx = t245;

    // 0x1411c745a: or r14, rdx
    r14 = t246;

    // 0x1411c745d: and ecx, ebx
    rcx = t247;

    // 0x1411c745f: mov rdx, r8
    rdx = v8157;

    // 0x1411c7462: shr rdx, 0x3c
    rdx = t248;

    // 0x1411c7468: adc dl, 0
    rdx = t249;

    // 0x1411c746b: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5928;

    // 0x1411c7472: mov rsi, qword ptr [rbp - 0x118]
    rsi = v6007;

    // 0x1411c747f: movzx ecx, dl
    rcx = t250;

    // 0x1411c7482: shl rcx, 0x3c
    rcx = t251;

    // 0x1411c7490: and r14, rdx
    r14 = t252;

    // 0x1411c7493: or r14, rcx
    r14 = t253;

    // 0x1411c74a7: imul r12, r14
    r12 = t254;

    // 0x1411c74ab: add r12, qword ptr [rbp - 0x20]
    r12 = t255;

    // 0x1411c74b9: imul rcx, r14
    rcx = t256;

    // 0x1411c74bd: imul r12, r13
    r12 = v8297;

    // 0x1411c74c1: add r12, rcx
    r12 = t257;

    // 0x1411c74d1: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3035;

    // 0x1411c74d5: sub rsi, rcx
    rsi = t258;

    // 0x1411c74e2: add rdx, rsi
    rdx = t259;

    // 0x1411c74f2: imul rdx, r13
    rdx = v8344;

    // 0x1411c74f6: add rsi, rdx
    rsi = t260;

    // 0x1411c7507: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3604;

    // 0x1411c7537: imul rdx, r13
    rdx = v8395;

    // 0x1411c7550: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3061;

    // 0x1411c7557: imul rdx, rcx
    rdx = t261;

    // 0x1411c7562: mov r8, qword ptr [rbp - 0xf8]
    r8 = v7154;

    // 0x1411c757b: mov r14, r9
    r14 = v8037;

    // 0x1411c758b: imul r9, rcx
    r9 = v8446;

    // 0x1411c759d: imul r8, r9
    r8 = t262;

    // 0x1411c75a1: add r8, rdx
    r8 = t263;

    // 0x1411c75a4: imul rcx, rsi
    rcx = t264;

    // 0x1411c75a8: mov rsi, r10
    rsi = v7881;

    // 0x1411c75ab: mov r11, r10
    r11 = v7881;

    // 0x1411c75b5: mov r10, rdi
    r10 = v7958;

    // 0x1411c75b8: mov rdi, rdx
    rdi = v8545;

    // 0x1411c75be: mov rax, rsi
    rax = v8534;

    // 0x1411c75ec: imul r9, r15
    r9 = t265;

    // 0x1411c75f0: add r9, rcx
    r9 = t266;

    // 0x1411c75f3: add r9, rdx
    r9 = v8643;

    // 0x1411c75fa: add r9, rsi
    r9 = t267;

    // 0x1411c75fd: mov r10, qword ptr [rbp - 0x48]
    r10 = v7671;

    // 0x1411c7605: add r9, r8
    r9 = v8522;

    // 0x1411c7617: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3074;

    // 0x1411c761e: mov rdi, qword ptr [rbp - 0x138]
    rdi = v5729;

    // 0x1411c7625: sub rdx, rdi
    rdx = t268;

    // 0x1411c7628: mov rcx, rdx
    rcx = v8698;

    // 0x1411c762b: mov rsi, rdx
    rsi = v8698;

    // 0x1411c762e: imul rcx, qword ptr [rbp - 0x18]
    rcx = t269;

    // 0x1411c7633: add rdi, rcx
    rdi = t270;

    // 0x1411c7636: sub rax, rdi
    rax = t271;

    // 0x1411c7643: add rdx, rax
    rdx = t272;

    // 0x1411c764b: add rcx, rdx
    rcx = v8710;

    // 0x1411c764e: sub rsi, rcx
    rsi = t273;

    // 0x1411c7651: mov rax, qword ptr [rbp - 0x10]
    rax = v7787;

    // 0x1411c7655: or rax, qword ptr [rbp - 0x28]
    rax = v6694;

    // 0x1411c765d: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3675;

    // 0x1411c7661: sub rcx, rdi
    rcx = t274;

    // 0x1411c7664: lea rax, [rdi + rdx]
    rax = v8714;

    // 0x1411c7668: sub rcx, rdx
    rcx = v8775;

    // 0x1411c766b: add rax, rsi
    rax = v8783;

    // 0x1411c766e: sub rcx, rsi
    rcx = v8785;

    // 0x1411c7671: or r10, r14
    r10 = v8488;

    // 0x1411c767c: add rcx, rax
    rcx = v8793;

    // 0x1411c7683: mov r14, qword ptr [rbp - 0xd8]
    r14 = v2996;

    // 0x1411c768a: mov eax, r14d
    rax = t275;

    // 0x1411c768d: and eax, 0xde0a859
    rax = t276;

    // 0x1411c7692: add eax, eax
    rax = t277;

    // 0x1411c7699: lea r8d, [r14 + rdx]
    r8 = t278;

    // 0x1411c76a2: and r8d, ecx
    r8 = t279;

    // 0x1411c76a5: neg eax
    rax = t280;

    // 0x1411c76a7: lea edi, [r14 + rax]
    rdi = t281;

    // 0x1411c76ab: add edi, 0x2de0a859
    rdi = t282;

    // 0x1411c76b1: and edi, ecx
    rdi = t283;

    // 0x1411c76b9: mov rsi, r14
    rsi = v8850;

    // 0x1411c76bc: shr rsi, 0x1e
    rsi = t284;

    // 0x1411c76c0: mov rax, r14
    rax = v8850;

    // 0x1411c76c3: shr rax, 0x1d
    rax = t285;

    // 0x1411c76c7: and eax, 0x264a750f
    rax = t286;

    // 0x1411c76d1: setb cl
    rcx = t287;

    // 0x1411c76d9: seta bl
    rbx = t288;

    // 0x1411c76dc: add esi, ecx
    rsi = t289;

    // 0x1411c76e4: lea edx, [rsi + r10]
    rdx = t290;

    // 0x1411c76e8: mov r8d, edx
    r8 = t290;

    // 0x1411c76eb: and r8d, r15d
    r8 = t291;

    // 0x1411c76ee: sub edx, eax
    rdx = t292;

    // 0x1411c76f0: sub edx, ebx
    rdx = t293;

    // 0x1411c76f2: and r15d, edx
    r15 = t294;

    // 0x1411c76f5: shl rdx, 0x1e
    rdx = t295;

    // 0x1411c76f9: or rdi, rdx
    rdi = t296;

    // 0x1411c76fc: mov r11, r14
    r11 = v8850;

    // 0x1411c76ff: shr r11, 0x3c
    r11 = t297;

    // 0x1411c7703: mov rdx, r14
    rdx = v8850;

    // 0x1411c7706: shr rdx, 0x3b
    rdx = t298;

    // 0x1411c770a: and dl, 0xb
    rdx = t299;

    // 0x1411c7710: setb r10b
    r10 = t300;

    // 0x1411c771a: sete sil
    rsi = t301;

    // 0x1411c771e: and cl, sil
    rcx = t302;

    // 0x1411c7721: or cl, r10b
    rcx = t303;

    // 0x1411c7724: add eax, ebx
    rax = t304;

    // 0x1411c7726: neg eax
    rax = t305;

    // 0x1411c772d: sete al
    rax = t306;

    // 0x1411c7730: and bl, al
    rbx = t307;

    // 0x1411c7735: mov r10, qword ptr [rbp - 0x158]
    r10 = v2673;

    // 0x1411c773c: mov rax, qword ptr [rbp - 0x40]
    rax = v7768;

    // 0x1411c7743: mov rax, qword ptr [rbp - 0x98]
    rax = v7928;

    // 0x1411c774e: mov rax, qword ptr [rbp - 0x90]
    rax = v8110;

    // 0x1411c7759: mov rax, qword ptr [rbp - 0xa0]
    rax = v8075;

    // 0x1411c7768: mov rax, qword ptr [rbp - 0x20]
    rax = v8366;

    // 0x1411c7773: mov rax, qword ptr [rbp - 0x60]
    rax = v8423;

    // 0x1411c7785: mov rax, qword ptr [rbp - 0x70]
    rax = v8831;

    // 0x1411c7790: seta al
    rax = t308;

    // 0x1411c7793: or al, bl
    rax = t309;

    // 0x1411c7795: add al, dl
    rax = t310;

    // 0x1411c7797: add cl, r11b
    rcx = t311;

    // 0x1411c77a4: and rdi, rdx
    rdi = t312;

    // 0x1411c77a7: sub cl, al
    rcx = t313;

    // 0x1411c77a9: add cl, 5
    rcx = t314;

    // 0x1411c77ac: movzx eax, cl
    rax = t315;

    // 0x1411c77af: shl rax, 0x3c
    rax = t316;

    // 0x1411c77b3: or rdi, rax
    rdi = t317;

    // 0x1411c77c0: imul rax, rdi
    rax = t318;

    // 0x1411c77ce: imul rcx, rdi
    rcx = t319;

    // 0x1411c77d2: add rcx, qword ptr [rbp - 0xe0]
    rcx = t320;

    // 0x1411c77d9: imul rcx, r13
    rcx = v9337;

    // 0x1411c77dd: add rcx, rax
    rcx = t321;

    // 0x1411c77f1: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3100;

    // 0x1411c77f8: imul rax, rcx
    rax = t322;

    // 0x1411c77fc: sub rcx, r14
    rcx = t323;

    // 0x1411c77ff: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6694;

    // 0x1411c7803: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8002;

    // 0x1411c7807: or rdi, rsi
    rdi = v9386;

    // 0x1411c780a: imul rdi, rcx
    rdi = v9376;

    // 0x1411c780e: sub rax, r14
    rax = t324;

    // 0x1411c7811: lea rdx, [rdi + r14]
    rdx = t325;

    // 0x1411c7815: sub rax, rdi
    rax = t326;

    // 0x1411c7818: sub rcx, rdi
    rcx = t327;

    // 0x1411c7820: add rdx, rax
    rdx = v9407;

    // 0x1411c7823: sub rcx, rax
    rcx = v9417;

    // 0x1411c782b: add rcx, rdx
    rcx = v9429;

    // 0x1411c783f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8273;

    // 0x1411c7846: imul rax, rdx
    rax = t328;

    // 0x1411c7854: imul rcx, rdx
    rcx = t329;

    // 0x1411c7858: add rcx, qword ptr [rbp - 0x78]
    rcx = t330;

    // 0x1411c785c: imul rcx, r13
    rcx = v9482;

    // 0x1411c7860: add rcx, rax
    rcx = t331;

    // 0x1411c7878: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3126;

    // 0x1411c787f: sub rdx, rax
    rdx = t332;

    // 0x1411c788c: add rcx, rdx
    rcx = t333;

    // 0x1411c788f: imul rcx, r13
    rcx = v9534;

    // 0x1411c78a0: add rdx, rcx
    rdx = t334;

    // 0x1411c78aa: mov rax, qword ptr [rbp - 0x148]
    rax = v5849;

    // 0x1411c78b1: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3152;

    // 0x1411c78b8: sub rax, rcx
    rax = t335;

    // 0x1411c78bb: mov r12, qword ptr [rbp - 0x48]
    r12 = v7671;

    // 0x1411c78c3: add rax, rcx
    rax = v9577;

    // 0x1411c78d7: mov rcx, qword ptr [rbp - 0x140]
    rcx = v6241;

    // 0x1411c78de: sub rax, rcx
    rax = t336;

    // 0x1411c78e1: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6666;

    // 0x1411c78e9: add rax, rcx
    rax = v9614;

    // 0x1411c78ec: mov rdx, qword ptr [rbp - 0x130]
    rdx = v6765;

    // 0x1411c78f3: sub rdx, rax
    rdx = t337;

    // 0x1411c7900: add rcx, rdx
    rcx = t338;

    // 0x1411c7907: mov r14, rsi
    r14 = v9384;

    // 0x1411c7914: sub rdx, rax
    rdx = t339;

    // 0x1411c7917: sub rdx, rcx
    rdx = v9666;

    // 0x1411c791f: mov rsi, qword ptr [rbp - 0x120]
    rsi = v7236;

    // 0x1411c7926: sub rsi, rax
    rsi = t340;

    // 0x1411c7929: sub rsi, rcx
    rsi = v9688;

    // 0x1411c792c: sub rsi, rdx
    rsi = v9696;

    // 0x1411c7939: add rdi, rsi
    rdi = t341;

    // 0x1411c794e: mov r11, qword ptr [rbp - 0x18]
    r11 = v6358;

    // 0x1411c7952: imul rsi, r11
    rsi = t342;

    // 0x1411c7956: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3048;

    // 0x1411c795d: add rsi, r8
    rsi = t343;

    // 0x1411c7960: sub r8, rax
    r8 = t344;

    // 0x1411c7963: sub r8, rcx
    r8 = v9744;

    // 0x1411c7966: sub r8, rdx
    r8 = v9752;

    // 0x1411c7969: sub r8, rdi
    r8 = v9760;

    // 0x1411c7976: add r9, r8
    r9 = t345;

    // 0x1411c7979: add rax, qword ptr [rbp - 0xe8]
    rax = t346;

    // 0x1411c7980: add rax, rcx
    rax = v9786;

    // 0x1411c7983: add rax, rdx
    rax = v9794;

    // 0x1411c7986: add rax, rdi
    rax = v9802;

    // 0x1411c7993: add rcx, rax
    rcx = t347;

    // 0x1411c7996: mov r15, qword ptr [rbp - 0xf0]
    r15 = v8037;

    // 0x1411c79a1: add rcx, r9
    rcx = v9820;

    // 0x1411c79b5: imul rax, r11
    rax = t348;

    // 0x1411c79c3: add rcx, rax
    rcx = t349;

    // 0x1411c79ca: sub rax, rcx
    rax = v9855;

    // 0x1411c79d7: add rdx, rax
    rdx = t350;

    // 0x1411c79de: sub rax, rdx
    rax = v9873;

    // 0x1411c79eb: add rdi, rax
    rdi = t351;

    // 0x1411c79f3: sub rax, rdi
    rax = v9895;

    // 0x1411c7a00: add r8, rax
    r8 = t352;

    // 0x1411c7a07: sub rax, r8
    rax = v9917;

    // 0x1411c7a14: add r9, rax
    r9 = t353;

    // 0x1411c7a1b: add rsi, rcx
    rsi = v9736;

    // 0x1411c7a1e: add rsi, rdx
    rsi = v9961;

    // 0x1411c7a21: add rsi, rdi
    rsi = v9969;

    // 0x1411c7a24: add rsi, r8
    rsi = v9977;

    // 0x1411c7a27: add rsi, r9
    rsi = v9985;

    // 0x1411c7a2a: add rsi, qword ptr [rbp - 0x40]
    rsi = t354;

    // 0x1411c7a38: add rax, rsi
    rax = t355;

    // 0x1411c7a3b: mov r12, r10
    r12 = v9142;

    // 0x1411c7a45: pop rbp
    rbp = v2057;

    // 0x14044554b: mov rsp, r12
    rsp = v10019;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9157;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9170;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9183;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8315;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9207;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8680;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9244;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9349;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9449;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9494;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9556;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9593;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14044555b: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t356;
    *(uint8_t*)0x7fff001fee4e = t357;
    *(uint8_t*)0x7fff001fee4d = t358;
    *(uint8_t*)0x7fff001fee4c = t359;
    *(uint8_t*)0x7fff001fee4b = t360;
    *(uint8_t*)0x7fff001fee4a = t361;
    *(uint8_t*)0x7fff001fee49 = t362;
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
    *(uint8_t*)0x7fff001fee77 = t363;
    *(uint8_t*)0x7fff001fee76 = t364;
    *(uint8_t*)0x7fff001fee75 = t365;
    *(uint8_t*)0x7fff001fee74 = t366;
    *(uint8_t*)0x7fff001fee73 = t367;
    *(uint8_t*)0x7fff001fee72 = t368;
    *(uint8_t*)0x7fff001fee71 = t369;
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
    *(uint8_t*)0x7fff001fee97 = t370;
    *(uint8_t*)0x7fff001fee96 = t371;
    *(uint8_t*)0x7fff001fee95 = t372;
    *(uint8_t*)0x7fff001fee94 = t373;
    *(uint8_t*)0x7fff001fee93 = t374;
    *(uint8_t*)0x7fff001fee92 = t375;
    *(uint8_t*)0x7fff001fee91 = t376;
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
    *(uint8_t*)0x7fff001feecf = t377;
    *(uint8_t*)0x7fff001feece = t378;
    *(uint8_t*)0x7fff001feecd = t379;
    *(uint8_t*)0x7fff001feecc = t380;
    *(uint8_t*)0x7fff001feecb = t381;
    *(uint8_t*)0x7fff001feeca = t382;
    *(uint8_t*)0x7fff001feec9 = t383;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t384;
    *(uint8_t*)0x7fff001fee26 = t385;
    *(uint8_t*)0x7fff001fee25 = t386;
    *(uint8_t*)0x7fff001fee24 = t387;
    *(uint8_t*)0x7fff001fee23 = t388;
    *(uint8_t*)0x7fff001fee22 = t389;
    *(uint8_t*)0x7fff001fee21 = t390;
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
    *(uint8_t*)0x7fff001fef2f = t391;
    *(uint8_t*)0x7fff001fef2e = t392;
    *(uint8_t*)0x7fff001fef2d = t393;
    *(uint8_t*)0x7fff001fef2c = t394;
    *(uint8_t*)0x7fff001fef2b = t395;
    *(uint8_t*)0x7fff001fef2a = t396;
    *(uint8_t*)0x7fff001fef29 = t397;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t398;
    *(uint8_t*)0x7fff001fef3e = t399;
    *(uint8_t*)0x7fff001fef3d = t400;
    *(uint8_t*)0x7fff001fef3c = t401;
    *(uint8_t*)0x7fff001fef3b = t402;
    *(uint8_t*)0x7fff001fef3a = t403;
    *(uint8_t*)0x7fff001fef39 = t404;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t405;
    *(uint8_t*)0x7fff001fef46 = t406;
    *(uint8_t*)0x7fff001fef45 = t407;
    *(uint8_t*)0x7fff001fef44 = t408;
    *(uint8_t*)0x7fff001fef43 = t409;
    *(uint8_t*)0x7fff001fef42 = t410;
    *(uint8_t*)0x7fff001fef41 = t411;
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
    *(uint8_t*)0x7fff001fef67 = t412;
    *(uint8_t*)0x7fff001fef66 = t413;
    *(uint8_t*)0x7fff001fef65 = t414;
    *(uint8_t*)0x7fff001fef64 = t415;
    *(uint8_t*)0x7fff001fef63 = t416;
    *(uint8_t*)0x7fff001fef62 = t417;
    *(uint8_t*)0x7fff001fef61 = t418;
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
    *(uint8_t*)0x7fff001fef97 = t419;
    *(uint8_t*)0x7fff001fef96 = t420;
    *(uint8_t*)0x7fff001fef95 = t421;
    *(uint8_t*)0x7fff001fef94 = t422;
    *(uint8_t*)0x7fff001fef93 = t423;
    *(uint8_t*)0x7fff001fef92 = t424;
    *(uint8_t*)0x7fff001fef91 = t425;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t426;
    *(uint8_t*)0x7fff001fef9e = t427;
    *(uint8_t*)0x7fff001fef9d = t428;
    *(uint8_t*)0x7fff001fef9c = t429;
    *(uint8_t*)0x7fff001fef9b = t430;
    *(uint8_t*)0x7fff001fef9a = t431;
    *(uint8_t*)0x7fff001fef99 = t432;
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
    *(uint8_t*)0x7fff001fefb7 = t433;
    *(uint8_t*)0x7fff001fefb6 = t434;
    *(uint8_t*)0x7fff001fefb5 = t435;
    *(uint8_t*)0x7fff001fefb4 = t436;
    *(uint8_t*)0x7fff001fefb3 = t437;
    *(uint8_t*)0x7fff001fefb2 = t438;
    *(uint8_t*)0x7fff001fefb1 = t439;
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

    // 0x14040115d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421aeb3d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421aeb4e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1411c62f1: push rbp
    *(uint8_t*)0x7fff001fee37 = t412;
    *(uint8_t*)0x7fff001fee36 = t413;
    *(uint8_t*)0x7fff001fee35 = t414;
    *(uint8_t*)0x7fff001fee34 = t415;
    *(uint8_t*)0x7fff001fee33 = t416;
    *(uint8_t*)0x7fff001fee32 = t417;
    *(uint8_t*)0x7fff001fee31 = t418;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1411c6300: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xf0;
    *(uint8_t*)0x7fff001fed4e = 0xd4;
    *(uint8_t*)0x7fff001fed4d = 0xf1;
    *(uint8_t*)0x7fff001fed4c = 0xae;
    *(uint8_t*)0x7fff001fed4b = 0x27;
    *(uint8_t*)0x7fff001fed4a = 0xb2;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x1411c632e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb71fb9383bcd2013;

    // 0x1411c6331: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1411c6341: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb71fb9383bcd2014;

    // 0x1411c634b: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2849;

    // 0x1411c635b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xedb9d0c731d4a46e;

    // 0x1411c6362: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2881;

    // 0x1411c6373: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xedb9d0c731d4a46d;

    // 0x1411c637a: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v2911;

    // 0x1411c63b0: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t440;
    *(uint8_t*)0x7fff001fede6 = t441;
    *(uint8_t*)0x7fff001fede5 = t442;
    *(uint8_t*)0x7fff001fede4 = t443;
    *(uint8_t*)0x7fff001fede3 = t444;
    *(uint8_t*)0x7fff001fede2 = t445;
    *(uint8_t*)0x7fff001fede1 = t446;
    *(uint64_t*)0x7fff001fede0 = v2983;

    // 0x1411c63b9: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t447;
    *(uint8_t*)0x7fff001fed5e = t448;
    *(uint8_t*)0x7fff001fed5d = t449;
    *(uint8_t*)0x7fff001fed5c = t450;
    *(uint8_t*)0x7fff001fed5b = t451;
    *(uint8_t*)0x7fff001fed5a = t452;
    *(uint8_t*)0x7fff001fed59 = t453;
    *(uint64_t*)0x7fff001fed58 = v2996;

    // 0x1411c63c5: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x60;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x4;
    *(uint64_t*)0x7fff001fece0 = v3009;

    // 0x1411c63d1: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t454;
    *(uint8_t*)0x7fff001fee16 = t455;
    *(uint8_t*)0x7fff001fee15 = t456;
    *(uint8_t*)0x7fff001fee14 = t457;
    *(uint8_t*)0x7fff001fee13 = t458;
    *(uint8_t*)0x7fff001fee12 = t459;
    *(uint8_t*)0x7fff001fee11 = t460;
    *(uint64_t*)0x7fff001fee10 = v3022;

    // 0x1411c63dd: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t461;
    *(uint8_t*)0x7fff001fedd6 = t462;
    *(uint8_t*)0x7fff001fedd5 = t463;
    *(uint8_t*)0x7fff001fedd4 = t464;
    *(uint8_t*)0x7fff001fedd3 = t465;
    *(uint8_t*)0x7fff001fedd2 = t466;
    *(uint8_t*)0x7fff001fedd1 = t467;
    *(uint64_t*)0x7fff001fedd0 = v3035;

    // 0x1411c63e9: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3048;

    // 0x1411c63f8: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t468;
    *(uint8_t*)0x7fff001fed6e = t469;
    *(uint8_t*)0x7fff001fed6d = t470;
    *(uint8_t*)0x7fff001fed6c = t471;
    *(uint8_t*)0x7fff001fed6b = t472;
    *(uint8_t*)0x7fff001fed6a = t473;
    *(uint8_t*)0x7fff001fed69 = t474;
    *(uint64_t*)0x7fff001fed68 = v3061;

    // 0x1411c6407: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3074;

    // 0x1411c6416: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t475;
    *(uint8_t*)0x7fff001fed56 = t476;
    *(uint8_t*)0x7fff001fed55 = t477;
    *(uint8_t*)0x7fff001fed54 = t478;
    *(uint8_t*)0x7fff001fed53 = t479;
    *(uint8_t*)0x7fff001fed52 = t480;
    *(uint8_t*)0x7fff001fed51 = t481;
    *(uint64_t*)0x7fff001fed50 = v3087;

    // 0x1411c6425: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t482;
    *(uint8_t*)0x7fff001fecd6 = t483;
    *(uint8_t*)0x7fff001fecd5 = t484;
    *(uint8_t*)0x7fff001fecd4 = t485;
    *(uint8_t*)0x7fff001fecd3 = t486;
    *(uint8_t*)0x7fff001fecd2 = t487;
    *(uint8_t*)0x7fff001fecd1 = t488;
    *(uint64_t*)0x7fff001fecd0 = v3100;

    // 0x1411c6434: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t489;
    *(uint8_t*)0x7fff001fedbe = t490;
    *(uint8_t*)0x7fff001fedbd = t491;
    *(uint8_t*)0x7fff001fedbc = t492;
    *(uint8_t*)0x7fff001fedbb = t493;
    *(uint8_t*)0x7fff001fedba = t494;
    *(uint8_t*)0x7fff001fedb9 = t495;
    *(uint64_t*)0x7fff001fedb8 = v3113;

    // 0x1411c6440: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t496;
    *(uint8_t*)0x7fff001fed66 = t497;
    *(uint8_t*)0x7fff001fed65 = t498;
    *(uint8_t*)0x7fff001fed64 = t499;
    *(uint8_t*)0x7fff001fed63 = t500;
    *(uint8_t*)0x7fff001fed62 = t501;
    *(uint8_t*)0x7fff001fed61 = t502;
    *(uint64_t*)0x7fff001fed60 = v3126;

    // 0x1411c644f: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t503;
    *(uint8_t*)0x7fff001fedde = t504;
    *(uint8_t*)0x7fff001feddd = t505;
    *(uint8_t*)0x7fff001feddc = t506;
    *(uint8_t*)0x7fff001feddb = t507;
    *(uint8_t*)0x7fff001fedda = t508;
    *(uint8_t*)0x7fff001fedd9 = t509;
    *(uint64_t*)0x7fff001fedd8 = v3139;

    // 0x1411c645b: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t510;
    *(uint8_t*)0x7fff001fed86 = t511;
    *(uint8_t*)0x7fff001fed85 = t512;
    *(uint8_t*)0x7fff001fed84 = t513;
    *(uint8_t*)0x7fff001fed83 = t514;
    *(uint8_t*)0x7fff001fed82 = t515;
    *(uint8_t*)0x7fff001fed81 = t516;
    *(uint64_t*)0x7fff001fed80 = v3152;

    // 0x1411c646c: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001fedb7 = t482;
    *(uint8_t*)0x7fff001fedb6 = t483;
    *(uint8_t*)0x7fff001fedb5 = t484;
    *(uint8_t*)0x7fff001fedb4 = t485;
    *(uint8_t*)0x7fff001fedb3 = t486;
    *(uint8_t*)0x7fff001fedb2 = t487;
    *(uint8_t*)0x7fff001fedb1 = t488;
    *(uint64_t*)0x7fff001fedb0 = v3100;

    // 0x1411c64a4: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fedb7 = t454;
    *(uint8_t*)0x7fff001fedb6 = t455;
    *(uint8_t*)0x7fff001fedb5 = t456;
    *(uint8_t*)0x7fff001fedb4 = t457;
    *(uint8_t*)0x7fff001fedb3 = t458;
    *(uint8_t*)0x7fff001fedb2 = t459;
    *(uint8_t*)0x7fff001fedb1 = t460;
    *(uint64_t*)0x7fff001fedb0 = v3022;

    // 0x1411c64dc: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001fedb7 = t475;
    *(uint8_t*)0x7fff001fedb6 = t476;
    *(uint8_t*)0x7fff001fedb5 = t477;
    *(uint8_t*)0x7fff001fedb4 = t478;
    *(uint8_t*)0x7fff001fedb3 = t479;
    *(uint8_t*)0x7fff001fedb2 = t480;
    *(uint8_t*)0x7fff001fedb1 = t481;
    *(uint64_t*)0x7fff001fedb0 = v3087;

    // 0x1411c6514: mov qword ptr [rcx + rax], r11
    *(uint64_t*)0x7fff001fedb0 = v3009;

    // 0x1411c654c: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fedb7 = t461;
    *(uint8_t*)0x7fff001fedb6 = t462;
    *(uint8_t*)0x7fff001fedb5 = t463;
    *(uint8_t*)0x7fff001fedb4 = t464;
    *(uint8_t*)0x7fff001fedb3 = t465;
    *(uint8_t*)0x7fff001fedb2 = t466;
    *(uint8_t*)0x7fff001fedb1 = t467;
    *(uint64_t*)0x7fff001fedb0 = v3035;

    // 0x1411c6584: mov qword ptr [rcx + rax], rbx
    *(uint8_t*)0x7fff001fedb7 = t503;
    *(uint8_t*)0x7fff001fedb6 = t504;
    *(uint8_t*)0x7fff001fedb5 = t505;
    *(uint8_t*)0x7fff001fedb4 = t506;
    *(uint8_t*)0x7fff001fedb3 = t507;
    *(uint8_t*)0x7fff001fedb2 = t508;
    *(uint8_t*)0x7fff001fedb1 = t509;
    *(uint64_t*)0x7fff001fedb0 = v3139;

    // 0x1411c65c0: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fedb7 = t517;
    *(uint8_t*)0x7fff001fedb6 = t518;
    *(uint8_t*)0x7fff001fedb5 = t519;
    *(uint8_t*)0x7fff001fedb4 = t520;
    *(uint8_t*)0x7fff001fedb3 = t521;
    *(uint8_t*)0x7fff001fedb2 = t522;
    *(uint8_t*)0x7fff001fedb1 = t523;
    *(uint64_t*)0x7fff001fedb0 = v3539;

    // 0x1411c65d4: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2936;

    // 0x1411c65ff: mov qword ptr [rcx + rax], r14
    *(uint8_t*)0x7fff001fedb7 = t496;
    *(uint8_t*)0x7fff001fedb6 = t497;
    *(uint8_t*)0x7fff001fedb5 = t498;
    *(uint8_t*)0x7fff001fedb4 = t499;
    *(uint8_t*)0x7fff001fedb3 = t500;
    *(uint8_t*)0x7fff001fedb2 = t501;
    *(uint8_t*)0x7fff001fedb1 = t502;
    *(uint64_t*)0x7fff001fedb0 = v3126;

    // 0x1411c6619: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7ee75d875500101c;

    // 0x1411c6626: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3656;

    // 0x1411c662e: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t524;
    *(uint8_t*)0x7fff001fedc6 = t525;
    *(uint8_t*)0x7fff001fedc5 = t526;
    *(uint8_t*)0x7fff001fedc4 = t527;
    *(uint8_t*)0x7fff001fedc3 = t528;
    *(uint8_t*)0x7fff001fedc2 = t529;
    *(uint8_t*)0x7fff001fedc1 = t530;
    *(uint64_t*)0x7fff001fedc0 = v3675;

    // 0x1411c664d: cmp rcx, rax
    *(bytes<0>*)<sym> = t531;

    // 0x1411c6650: adc r8d, 0
    *(bytes<0>*)<sym> = t532;

    // 0x1411c6665: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x79;
    *(uint8_t*)0x7fff001fedce = 0xa6;
    *(uint8_t*)0x7fff001fedcd = 0xc4;
    *(uint8_t*)0x7fff001fedcc = 0x91;
    *(uint8_t*)0x7fff001fedcb = 0xe8;
    *(uint8_t*)0x7fff001fedca = 0x99;
    *(uint8_t*)0x7fff001fedc9 = 0xa2;
    *(uint64_t*)0x7fff001fedc8 = v2807;

    // 0x1411c66b6: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3821;

    // 0x1411c66bd: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3604;

    // 0x1411c66ec: cmp rbx, r11
    *(bytes<0>*)<sym> = t533;

    // 0x1411c66ef: adc r14d, ecx
    *(bytes<0>*)<sym> = t534;

    // 0x1411c672b: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x1411c676d: cmp r11, rcx
    *(bytes<0>*)<sym> = t535;

    // 0x1411c6780: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t536;
    *(uint8_t*)0x7fff001fedee = t537;
    *(uint8_t*)0x7fff001feded = t538;
    *(uint8_t*)0x7fff001fedec = t539;
    *(uint8_t*)0x7fff001fedeb = t540;
    *(uint8_t*)0x7fff001fedea = t541;
    *(uint8_t*)0x7fff001fede9 = t542;
    *(uint64_t*)0x7fff001fede8 = v3992;

    // 0x1411c67a3: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t543;
    *(uint8_t*)0x7fff001fed9e = t544;
    *(uint8_t*)0x7fff001fed9d = t545;
    *(uint8_t*)0x7fff001fed9c = t546;
    *(uint8_t*)0x7fff001fed9b = t547;
    *(uint8_t*)0x7fff001fed9a = t548;
    *(uint8_t*)0x7fff001fed99 = t549;
    *(uint64_t*)0x7fff001fed98 = v4054;

    // 0x1411c67b7: cmp r12, rcx
    *(bytes<0>*)<sym> = t550;

    // 0x1411c67c2: and ecx, ebx
    *(bytes<0>*)<sym> = t551;

    // 0x1411c67c7: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = t552;
    *(uint8_t*)0x7fff001feda2 = t553;
    *(uint8_t*)0x7fff001feda1 = t554;
    *(uint32_t*)0x7fff001feda0 = v4169;

    // 0x1411c6808: cmp r14, rcx
    *(bytes<0>*)<sym> = t555;

    // 0x1411c680e: mov dword ptr [rbp - 0x88], eax
    *(uint32_t*)0x7fff001feda8 = t556;

    // 0x1411c6817: and ecx, eax
    *(bytes<0>*)<sym> = t557;

    // 0x1411c685d: mov qword ptr [rcx + r9], rax
    *(uint8_t*)0x7fff001fedb7 = t558;
    *(uint8_t*)0x7fff001fedb6 = t559;
    *(uint8_t*)0x7fff001fedb5 = t560;
    *(uint8_t*)0x7fff001fedb4 = t561;
    *(uint8_t*)0x7fff001fedb3 = t562;
    *(uint8_t*)0x7fff001fedb2 = t563;
    *(uint8_t*)0x7fff001fedb1 = t564;
    *(uint64_t*)0x7fff001fedb0 = v4358;

    // 0x1411c68aa: cmp rbx, r11
    *(bytes<0>*)<sym> = t565;

    // 0x1411c68ad: adc r15d, 0
    *(bytes<0>*)<sym> = t566;

    // 0x1411c6906: mov qword ptr [r9 + rax], rcx
    *(uint8_t*)0x7fff001fedb7 = t567;
    *(uint8_t*)0x7fff001fedb6 = t568;
    *(uint8_t*)0x7fff001fedb5 = t569;
    *(uint8_t*)0x7fff001fedb4 = t570;
    *(uint8_t*)0x7fff001fedb3 = t571;
    *(uint8_t*)0x7fff001fedb2 = t572;
    *(uint8_t*)0x7fff001fedb1 = t573;
    *(uint64_t*)0x7fff001fedb0 = v4559;

    // 0x1411c69a0: mov qword ptr [r11 + r9], rbx
    *(uint64_t*)0x7fff001fedb0 = v4706;

    // 0x1411c6a19: mov qword ptr [rcx + r8], rax
    *(uint8_t*)0x7fff001fedb7 = 0x9f;
    *(uint8_t*)0x7fff001fedb6 = 0x7b;
    *(uint8_t*)0x7fff001fedb5 = 0x55;
    *(uint8_t*)0x7fff001fedb4 = 0x6b;
    *(uint8_t*)0x7fff001fedb3 = 0xd2;
    *(uint8_t*)0x7fff001fedb2 = 0xe4;
    *(uint8_t*)0x7fff001fedb1 = 0x93;
    *(uint64_t*)0x7fff001fedb0 = v4874;

    // 0x1411c6b38: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v5220;

    // 0x1411c6b70: lea edi, [rcx + rax]
    *(bytes<0>*)<sym> = t574;

    // 0x1411c6b98: and r13d, r10d
    *(bytes<0>*)<sym> = t575;

    // 0x1411c6b9b: and edi, r10d
    *(bytes<0>*)<sym> = t575;

    // 0x1411c6bb2: add r9d, r11d
    *(bytes<0>*)<sym> = t576;

    // 0x1411c6bb8: cmp r14d, r13d
    *(bytes<0>*)<sym> = t577;

    // 0x1411c6bc2: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c6bc9: add r9d, r15d
    *(bytes<0>*)<sym> = t578;

    // 0x1411c6bcf: and r13d, r10d
    *(bytes<0>*)<sym> = t579;

    // 0x1411c6bd8: and r10d, r9d
    *(bytes<0>*)<sym> = t580;

    // 0x1411c6bff: cmp r12d, r13d
    *(bytes<0>*)<sym> = t581;

    // 0x1411c6c05: add r11d, r15d
    *(bytes<0>*)<sym> = t582;

    // 0x1411c6c0b: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = t583;

    // 0x1411c6c16: and r12d, r15d
    *(bytes<0>*)<sym> = t584;

    // 0x1411c6c19: or r12d, eax
    *(bytes<0>*)<sym> = t585;

    // 0x1411c6c1e: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c6c2c: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c6c3f: add esi, r9d
    *(bytes<0>*)<sym> = t586;

    // 0x1411c6c42: add esi, r12d
    *(bytes<0>*)<sym> = t587;

    // 0x1411c6c69: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t588;
    *(uint8_t*)0x7fff001fecfe = t589;
    *(uint8_t*)0x7fff001fecfd = t590;
    *(uint8_t*)0x7fff001fecfc = t591;
    *(uint8_t*)0x7fff001fecfb = t592;
    *(uint8_t*)0x7fff001fecfa = t593;
    *(uint8_t*)0x7fff001fecf9 = t594;
    *(uint64_t*)0x7fff001fecf8 = v5729;

    // 0x1411c6cbd: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x9f;
    *(uint8_t*)0x7fff001fed26 = 0x7b;
    *(uint8_t*)0x7fff001fed25 = 0x55;
    *(uint8_t*)0x7fff001fed24 = 0x6b;
    *(uint8_t*)0x7fff001fed23 = 0xd2;
    *(uint8_t*)0x7fff001fed22 = 0xe4;
    *(uint8_t*)0x7fff001fed21 = 0x93;
    *(uint64_t*)0x7fff001fed20 = v5836;

    // 0x1411c6cc8: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x9f;
    *(uint8_t*)0x7fff001fecee = 0x7b;
    *(uint8_t*)0x7fff001feced = 0x55;
    *(uint8_t*)0x7fff001fecec = 0x6b;
    *(uint8_t*)0x7fff001feceb = 0xd2;
    *(uint8_t*)0x7fff001fecea = 0xe4;
    *(uint8_t*)0x7fff001fece9 = 0x93;
    *(uint64_t*)0x7fff001fece8 = v5849;

    // 0x1411c6cd9: mov qword ptr [rax + r8], rdx
    *(uint8_t*)0x7fff001ff00f = t595;
    *(uint8_t*)0x7fff001ff00e = t596;
    *(uint8_t*)0x7fff001ff00d = t597;
    *(uint8_t*)0x7fff001ff00c = t598;
    *(uint8_t*)0x7fff001ff00b = t599;
    *(uint8_t*)0x7fff001ff00a = t600;
    *(uint8_t*)0x7fff001ff009 = t601;
    *(uint64_t*)0x7fff001ff008 = v5824;

    // 0x1411c6cff: cmp rdx, rcx
    *(bytes<0>*)<sym> = t602;

    // 0x1411c6d02: adc esi, 0
    *(bytes<0>*)<sym> = t603;

    // 0x1411c6d0c: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t604;
    *(uint8_t*)0x7fff001fed0e = t605;
    *(uint8_t*)0x7fff001fed0d = t606;
    *(uint8_t*)0x7fff001fed0c = t607;
    *(uint8_t*)0x7fff001fed0b = t608;
    *(uint8_t*)0x7fff001fed0a = t609;
    *(uint8_t*)0x7fff001fed09 = t610;
    *(uint64_t*)0x7fff001fed08 = v5928;

    // 0x1411c6d4c: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = t611;
    *(uint8_t*)0x7fff001fed1e = t612;
    *(uint8_t*)0x7fff001fed1d = t613;
    *(uint8_t*)0x7fff001fed1c = t614;
    *(uint8_t*)0x7fff001fed1b = t615;
    *(uint8_t*)0x7fff001fed1a = t616;
    *(uint8_t*)0x7fff001fed19 = t617;
    *(uint64_t*)0x7fff001fed18 = v6007;

    // 0x1411c6e08: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x9b;

    // 0x1411c6e0e: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t618;
    *(uint8_t*)0x7fff001fecf6 = t619;
    *(uint8_t*)0x7fff001fecf5 = t620;
    *(uint8_t*)0x7fff001fecf4 = t621;
    *(uint8_t*)0x7fff001fecf3 = t622;
    *(uint8_t*)0x7fff001fecf2 = t623;
    *(uint8_t*)0x7fff001fecf1 = t624;
    *(uint64_t*)0x7fff001fecf0 = v6241;

    // 0x1411c6e64: cmp r8, rcx
    *(bytes<0>*)<sym> = t625;

    // 0x1411c6e6f: and ecx, esi
    *(bytes<0>*)<sym> = t626;

    // 0x1411c6e74: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t627;
    *(uint8_t*)0x7fff001fee1e = t628;
    *(uint8_t*)0x7fff001fee1d = t629;
    *(uint8_t*)0x7fff001fee1c = t630;
    *(uint8_t*)0x7fff001fee1b = t631;
    *(uint8_t*)0x7fff001fee1a = t632;
    *(uint8_t*)0x7fff001fee19 = t633;
    *(uint64_t*)0x7fff001fee18 = v6358;

    // 0x1411c6f80: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6666;

    // 0x1411c6f99: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6694;

    // 0x1411c6fcc: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t634;
    *(uint8_t*)0x7fff001fed06 = t635;
    *(uint8_t*)0x7fff001fed05 = t636;
    *(uint8_t*)0x7fff001fed04 = t637;
    *(uint8_t*)0x7fff001fed03 = t638;
    *(uint8_t*)0x7fff001fed02 = t639;
    *(uint8_t*)0x7fff001fed01 = t640;
    *(uint64_t*)0x7fff001fed00 = v6765;

    // 0x1411c70be: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7043;

    // 0x1411c70c9: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x5e;
    *(uint8_t*)0x7fff001fed36 = 0xdf;
    *(uint8_t*)0x7fff001fed35 = 0x15;
    *(uint8_t*)0x7fff001fed34 = 0xbf;
    *(uint8_t*)0x7fff001fed33 = 0xbf;
    *(uint8_t*)0x7fff001fed32 = 0xdb;
    *(uint8_t*)0x7fff001fed31 = 0xbb;
    *(uint64_t*)0x7fff001fed30 = v7060;

    // 0x1411c7116: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x7e;
    *(uint8_t*)0x7fff001fed3e = 0xd6;
    *(uint8_t*)0x7fff001fed3d = 0x37;
    *(uint8_t*)0x7fff001fed3c = 0x1c;
    *(uint8_t*)0x7fff001fed3b = 0x6e;
    *(uint8_t*)0x7fff001fed3a = 0x68;
    *(uint8_t*)0x7fff001fed39 = 0x92;
    *(uint64_t*)0x7fff001fed38 = v7154;

    // 0x1411c715a: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x97;
    *(uint8_t*)0x7fff001fed16 = 0x7d;
    *(uint8_t*)0x7fff001fed15 = 0x83;
    *(uint8_t*)0x7fff001fed14 = 0xf9;
    *(uint8_t*)0x7fff001fed13 = 0xa2;
    *(uint8_t*)0x7fff001fed12 = 0xde;
    *(uint8_t*)0x7fff001fed11 = 0x21;
    *(uint64_t*)0x7fff001fed10 = v7236;

    // 0x1411c717b: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7218;

    // 0x1411c7310: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t641;
    *(uint8_t*)0x7fff001fedf6 = t642;
    *(uint8_t*)0x7fff001fedf5 = t643;
    *(uint8_t*)0x7fff001fedf4 = t644;
    *(uint8_t*)0x7fff001fedf3 = t645;
    *(uint8_t*)0x7fff001fedf2 = t646;
    *(uint8_t*)0x7fff001fedf1 = t647;
    *(uint64_t*)0x7fff001fedf0 = v7768;

    // 0x1411c731b: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7787;

    // 0x1411c738e: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t648;
    *(uint8_t*)0x7fff001fed9e = t649;
    *(uint8_t*)0x7fff001fed9d = t650;
    *(uint8_t*)0x7fff001fed9c = t651;
    *(uint8_t*)0x7fff001fed9b = t652;
    *(uint8_t*)0x7fff001fed9a = t653;
    *(uint8_t*)0x7fff001fed99 = t654;
    *(uint64_t*)0x7fff001fed98 = v7928;

    // 0x1411c73d7: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8002;

    // 0x1411c73f5: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7671;

    // 0x1411c7403: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v8075;

    // 0x1411c7422: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t655;
    *(uint8_t*)0x7fff001feda6 = t656;
    *(uint8_t*)0x7fff001feda5 = t657;
    *(uint8_t*)0x7fff001feda4 = t658;
    *(uint8_t*)0x7fff001feda3 = t659;
    *(uint8_t*)0x7fff001feda2 = t660;
    *(uint8_t*)0x7fff001feda1 = t661;
    *(uint64_t*)0x7fff001feda0 = v8110;

    // 0x1411c7435: mov ecx, esi
    *(bytes<0>*)<sym> = t662;

    // 0x1411c7437: and ecx, ebx
    *(bytes<0>*)<sym> = t663;

    // 0x1411c7439: lea r14d, [rsi + 0x28]
    *(bytes<0>*)<sym> = t664;

    // 0x1411c743d: and r14d, ebx
    *(bytes<0>*)<sym> = t665;

    // 0x1411c744a: mov esi, edx
    *(bytes<0>*)<sym> = t666;

    // 0x1411c744c: and esi, ebx
    *(bytes<0>*)<sym> = t667;

    // 0x1411c744e: cmp r14d, ecx
    *(bytes<0>*)<sym> = t668;

    // 0x1411c7451: adc edx, 0
    *(bytes<0>*)<sym> = t669;

    // 0x1411c745d: and ecx, ebx
    *(bytes<0>*)<sym> = t670;

    // 0x1411c7466: cmp ecx, esi
    *(bytes<0>*)<sym> = t671;

    // 0x1411c747f: movzx ecx, dl
    *(bytes<0>*)<sym> = t672;
    *(bytes<0>*)<sym> = t673;

    // 0x1411c7496: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t674;
    *(uint8_t*)0x7fff001fedae = t675;
    *(uint8_t*)0x7fff001fedad = t676;
    *(uint8_t*)0x7fff001fedac = t677;
    *(uint8_t*)0x7fff001fedab = t678;
    *(uint8_t*)0x7fff001fedaa = t679;
    *(uint8_t*)0x7fff001feda9 = t680;
    *(uint64_t*)0x7fff001feda8 = v8273;

    // 0x1411c74f9: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t681;
    *(uint8_t*)0x7fff001fee16 = t682;
    *(uint8_t*)0x7fff001fee15 = t683;
    *(uint8_t*)0x7fff001fee14 = t684;
    *(uint8_t*)0x7fff001fee13 = t685;
    *(uint8_t*)0x7fff001fee12 = t686;
    *(uint8_t*)0x7fff001fee11 = t687;
    *(uint64_t*)0x7fff001fee10 = v8366;

    // 0x1411c753e: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v8423;

    // 0x1411c757e: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8037;

    // 0x1411c75de: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x400;

    // 0x1411c75e7: cmp rdi, rdx
    *(bytes<0>*)<sym> = v8570;

    // 0x1411c7674: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8809;

    // 0x1411c767f: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t688;
    *(uint8_t*)0x7fff001fedc6 = t689;
    *(uint8_t*)0x7fff001fedc5 = t690;
    *(uint8_t*)0x7fff001fedc4 = t691;
    *(uint8_t*)0x7fff001fedc3 = t692;
    *(uint8_t*)0x7fff001fedc2 = t693;
    *(uint8_t*)0x7fff001fedc1 = t694;
    *(uint64_t*)0x7fff001fedc0 = v8831;

    // 0x1411c768a: mov eax, r14d
    *(bytes<0>*)<sym> = t695;

    // 0x1411c768d: and eax, 0xde0a859
    *(bytes<0>*)<sym> = t696;

    // 0x1411c7692: add eax, eax
    *(bytes<0>*)<sym> = t697;

    // 0x1411c7699: lea r8d, [r14 + rdx]
    *(bytes<0>*)<sym> = t698;

    // 0x1411c76a2: and r8d, ecx
    *(bytes<0>*)<sym> = t699;

    // 0x1411c76a5: neg eax
    *(bytes<0>*)<sym> = t700;

    // 0x1411c76a7: lea edi, [r14 + rax]
    *(bytes<0>*)<sym> = t701;

    // 0x1411c76ab: add edi, 0x2de0a859
    *(bytes<0>*)<sym> = t702;

    // 0x1411c76b1: and edi, ecx
    *(bytes<0>*)<sym> = t703;

    // 0x1411c76c7: and eax, 0x264a750f
    *(bytes<0>*)<sym> = t704;

    // 0x1411c76ce: cmp r8d, edx
    *(bytes<0>*)<sym> = t705;

    // 0x1411c76d6: cmp edi, r8d
    *(bytes<0>*)<sym> = t706;

    // 0x1411c76dc: add esi, ecx
    *(bytes<0>*)<sym> = t707;

    // 0x1411c76e4: lea edx, [rsi + r10]
    *(bytes<0>*)<sym> = t708;

    // 0x1411c76eb: and r8d, r15d
    *(bytes<0>*)<sym> = t709;

    // 0x1411c76ee: sub edx, eax
    *(bytes<0>*)<sym> = t710;

    // 0x1411c76f0: sub edx, ebx
    *(bytes<0>*)<sym> = t711;

    // 0x1411c76f2: and r15d, edx
    *(bytes<0>*)<sym> = t712;

    // 0x1411c770d: cmp r8d, r10d
    *(bytes<0>*)<sym> = t713;

    // 0x1411c7714: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t714;

    // 0x1411c7724: add eax, ebx
    *(bytes<0>*)<sym> = t715;

    // 0x1411c7726: neg eax
    *(bytes<0>*)<sym> = t716;

    // 0x1411c7728: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = t717;

    // 0x1411c7732: cmp r15d, r8d
    *(bytes<0>*)<sym> = t718;

    // 0x1411c7740: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee47 = t719;
    *(uint8_t*)0x7fff001fee46 = t720;
    *(uint8_t*)0x7fff001fee45 = t721;
    *(uint8_t*)0x7fff001fee44 = t722;
    *(uint8_t*)0x7fff001fee43 = t723;
    *(uint8_t*)0x7fff001fee42 = t724;
    *(uint8_t*)0x7fff001fee41 = t725;
    *(uint64_t*)0x7fff001fee40 = v9144;

    // 0x1411c774a: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t726;
    *(uint8_t*)0x7fff001fee4e = t727;
    *(uint8_t*)0x7fff001fee4d = t728;
    *(uint8_t*)0x7fff001fee4c = t729;
    *(uint8_t*)0x7fff001fee4b = t730;
    *(uint8_t*)0x7fff001fee4a = t731;
    *(uint8_t*)0x7fff001fee49 = t732;
    *(uint64_t*)0x7fff001fee48 = v9157;

    // 0x1411c7755: mov qword ptr [r10 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t733;
    *(uint8_t*)0x7fff001fee76 = t734;
    *(uint8_t*)0x7fff001fee75 = t735;
    *(uint8_t*)0x7fff001fee74 = t736;
    *(uint8_t*)0x7fff001fee73 = t737;
    *(uint8_t*)0x7fff001fee72 = t738;
    *(uint8_t*)0x7fff001fee71 = t739;
    *(uint64_t*)0x7fff001fee70 = v9170;

    // 0x1411c7760: mov qword ptr [r10 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v9183;

    // 0x1411c7764: mov qword ptr [r10 + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t740;
    *(uint8_t*)0x7fff001fee96 = t741;
    *(uint8_t*)0x7fff001fee95 = t742;
    *(uint8_t*)0x7fff001fee94 = t743;
    *(uint8_t*)0x7fff001fee93 = t744;
    *(uint8_t*)0x7fff001fee92 = t745;
    *(uint8_t*)0x7fff001fee91 = t746;
    *(uint64_t*)0x7fff001fee90 = v8315;

    // 0x1411c776c: mov qword ptr [r10 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t747;
    *(uint8_t*)0x7fff001feece = t748;
    *(uint8_t*)0x7fff001feecd = t749;
    *(uint8_t*)0x7fff001feecc = t750;
    *(uint8_t*)0x7fff001feecb = t751;
    *(uint8_t*)0x7fff001feeca = t752;
    *(uint8_t*)0x7fff001feec9 = t753;
    *(uint64_t*)0x7fff001feec8 = v9207;

    // 0x1411c7777: mov qword ptr [r10 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9220;

    // 0x1411c777e: mov qword ptr [r10 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t754;
    *(uint8_t*)0x7fff001fef2e = t755;
    *(uint8_t*)0x7fff001fef2d = t756;
    *(uint8_t*)0x7fff001fef2c = t757;
    *(uint8_t*)0x7fff001fef2b = t758;
    *(uint8_t*)0x7fff001fef2a = t759;
    *(uint8_t*)0x7fff001fef29 = t760;
    *(uint64_t*)0x7fff001fef28 = v8680;

    // 0x1411c7789: mov qword ptr [r10 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t761;
    *(uint8_t*)0x7fff001fef36 = t762;
    *(uint8_t*)0x7fff001fef35 = t763;
    *(uint8_t*)0x7fff001fef34 = t764;
    *(uint8_t*)0x7fff001fef33 = t765;
    *(uint8_t*)0x7fff001fef32 = t766;
    *(uint8_t*)0x7fff001fef31 = t767;
    *(uint64_t*)0x7fff001fef30 = v9244;

    // 0x1411c77ac: movzx eax, cl
    *(bytes<0>*)<sym> = t768;
    *(bytes<0>*)<sym> = t769;

    // 0x1411c77e0: mov qword ptr [r10 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t770;
    *(uint8_t*)0x7fff001fef3e = t771;
    *(uint8_t*)0x7fff001fef3d = t772;
    *(uint8_t*)0x7fff001fef3c = t773;
    *(uint8_t*)0x7fff001fef3b = t774;
    *(uint8_t*)0x7fff001fef3a = t775;
    *(uint8_t*)0x7fff001fef39 = t776;
    *(uint64_t*)0x7fff001fef38 = v9349;

    // 0x1411c782e: mov qword ptr [r10 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t777;
    *(uint8_t*)0x7fff001fef46 = t778;
    *(uint8_t*)0x7fff001fef45 = t779;
    *(uint8_t*)0x7fff001fef44 = t780;
    *(uint8_t*)0x7fff001fef43 = t781;
    *(uint8_t*)0x7fff001fef42 = t782;
    *(uint8_t*)0x7fff001fef41 = t783;
    *(uint64_t*)0x7fff001fef40 = v9449;

    // 0x1411c7863: mov qword ptr [r10 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t784;
    *(uint8_t*)0x7fff001fef66 = t785;
    *(uint8_t*)0x7fff001fef65 = t786;
    *(uint8_t*)0x7fff001fef64 = t787;
    *(uint8_t*)0x7fff001fef63 = t788;
    *(uint8_t*)0x7fff001fef62 = t789;
    *(uint8_t*)0x7fff001fef61 = t790;
    *(uint64_t*)0x7fff001fef60 = v9494;

    // 0x1411c78a3: mov qword ptr [r10 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t791;
    *(uint8_t*)0x7fff001fef96 = t792;
    *(uint8_t*)0x7fff001fef95 = t793;
    *(uint8_t*)0x7fff001fef94 = t794;
    *(uint8_t*)0x7fff001fef93 = t795;
    *(uint8_t*)0x7fff001fef92 = t796;
    *(uint8_t*)0x7fff001fef91 = t797;
    *(uint64_t*)0x7fff001fef90 = v9556;

    // 0x1411c78c6: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t798;
    *(uint8_t*)0x7fff001fefb6 = t799;
    *(uint8_t*)0x7fff001fefb5 = t800;
    *(uint8_t*)0x7fff001fefb4 = t801;
    *(uint8_t*)0x7fff001fefb3 = t802;
    *(uint8_t*)0x7fff001fefb2 = t803;
    *(uint8_t*)0x7fff001fefb1 = t804;
    *(uint64_t*)0x7fff001fefb0 = v9593;

    // 0x1411c79a4: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t805;
    *(uint8_t*)0x7fff001fefde = t806;
    *(uint8_t*)0x7fff001fefdd = t807;
    *(uint8_t*)0x7fff001fefdc = t808;
    *(uint8_t*)0x7fff001fefdb = t809;
    *(uint8_t*)0x7fff001fefda = t810;
    *(uint8_t*)0x7fff001fefd9 = t811;
    *(uint64_t*)0x7fff001fefd8 = v9834;

    // 0x14044554e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x55;
    *(uint64_t*)0x7fff001fee38 = 0x140445553;

    // 0x14044555b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x55;
    *(uint64_t*)0x7fff001feff8 = 0x14044555f;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;
```
