# Devirtualized pseudocode — chain driver_1403bdc2c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bdc2c` |
| seed | `0x8d8d3fde9e8fe06a` |
| insns_emulated | `4000` |
| expected_insns | `1939` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60cea90` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1828 |
| raw mem_writes | 5655 |
| stmts after lifting | 3628 |
| constant-only writes before fold | 1756 |
| constant-only writes after fold  | 1756 |
| byte-stores coalesced | 159 |
| stmts killed by DCE | 1131 |
| CSE duplicate RHS avoided | 114 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60cea92
```

## CSE common sub-expressions

```
    t1 = (v5396 ^ v5394)
    t2 = (v5400 * v5394)
    t3 = (v5411 >> 0x3c)
    t4 = (v5420 >> 0x20)
    t5 = (v5422 >> (zext<64>(extract<7:0>(v5413)) & 0x3f))
    t6 = (v5429 ^ v5407)
    t7 = (v5445 ^ v5443)
    t8 = (v5449 * v5443)
    t9 = (v5460 >> 0x3c)
   t10 = (v5469 >> 0x20)
   t11 = (v5471 >> (zext<64>(extract<7:0>(v5462)) & 0x3f))
   t12 = (v5436 * v5394)
   t13 = (v5478 ^ v5456)
   t14 = (v5489 * v5443)
   t15 = (v5496 ^ v5485)
   t16 = (v5507 ^ v5500)
   t17 = concat(0x0, ((v5521 == 1) ? 0x1 : 0x0))
   t18 = (v5538 ^ v5536)
   t19 = (v5540 * v5536)
   t20 = (v5551 >> 0x3c)
   t21 = (v5560 >> 0x20)
   t22 = (v5562 >> (zext<64>(extract<7:0>(v5553)) & 0x3f))
   t23 = (v5569 ^ v5547)
   t24 = (v5583 * v5536)
   t25 = (v5590 ^ v5485)
   t26 = (v5603 ^ v5601)
   t27 = (v5616 * v5601)
   t28 = (v5627 >> 0x3c)
   t29 = (v5636 >> 0x20)
   t30 = (v5638 >> (zext<64>(extract<7:0>(v5629)) & 0x3f))
   t31 = (v5652 ^ v5594)
   t32 = (v5645 ^ v5623)
   t33 = (v5661 * v5601)
   t34 = (v5668 ^ v5485)
   t35 = (v5679 ^ v5672)
   t36 = (v5681 | v5654)
   t37 = (v5516 | v5688)
   t38 = concat(extract<63:8>(v5654), ((v5700 == 0) ? 0x1 : 0x0))
   t39 = zext<?>(v5712)
   t40 = (v5726 * v5713)
   t41 = (v5732 - v5728)
   t42 = (v5728 + v2948)
   t43 = (v5869 ^ v5867)
   t44 = (v5871 * v5867)
   t45 = (v5882 >> 0x3c)
   t46 = (v5891 >> 0x20)
   t47 = (v5893 >> (zext<64>(extract<7:0>(v5884)) & 0x3f))
   t48 = (v5900 ^ v5878)
   t49 = (v5936 * v5867)
   t50 = (v5943 ^ v5485)
   t51 = (v5984 + v5947)
   t52 = concat(0x0, ((v6019 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v6067)
   t54 = (v5986 * v6068)
   t55 = (v6465 + v6441)
   t56 = (v6488 - v6137)
   t57 = (v6498 + v6490)
   t58 = (v6785 - v6554)
   t59 = (v6890 - v6554)
   t60 = (v6908 + v6900)
   t61 = (v6554 + v7127)
   t62 = (v7316 - v6554)
   t63 = (v7347 + v7339)
   t64 = (v7377 - v7369)
   t65 = (v7391 ^ v7387)
   t66 = (v7393 * v7387)
   t67 = (v7404 >> 0x3c)
   t68 = (v7413 >> 0x20)
   t69 = (v7415 >> (zext<64>(extract<7:0>(v7406)) & 0x3f))
   t70 = (v7422 ^ v7400)
   t71 = (v7438 ^ v7436)
   t72 = (v7440 * v7436)
   t73 = (v7451 >> 0x3c)
   t74 = (v7460 >> 0x20)
   t75 = (v7462 >> (zext<64>(extract<7:0>(v7453)) & 0x3f))
   t76 = (v7429 * v7387)
   t77 = (v7469 ^ v7447)
   t78 = (v7480 * v7436)
   t79 = (v7487 ^ v7476)
   t80 = (v7500 ^ v7498)
   t81 = (v7502 * v7498)
   t82 = (v7513 >> 0x3c)
   t83 = (v7522 >> 0x20)
   t84 = (v7524 >> (zext<64>(extract<7:0>(v7515)) & 0x3f))
   t85 = (v7538 ^ v7491)
   t86 = (v7531 ^ v7509)
   t87 = (v7547 * v7498)
   t88 = (v7554 ^ v7476)
   t89 = (v7565 ^ v7558)
   t90 = (v7567 | v7540)
   t91 = (v7583 ^ v7581)
   t92 = (v7585 * v7581)
   t93 = (v7596 >> 0x3c)
   t94 = (v7605 >> 0x20)
   t95 = (v7607 >> (zext<64>(extract<7:0>(v7598)) & 0x3f))
   t96 = (v7614 ^ v7592)
   t97 = (v7621 * v7581)
   t98 = (v7628 ^ v7476)
   t99 = (v7639 ^ v7632)
  t100 = (v7648 + v7667)
  t101 = (v7641 | v7574)
  t102 = concat(0x0, ((v7704 == 1) ? 0x1 : 0x0))
  t103 = (v7389 ^ v7710)
  t104 = (v7712 * v7710)
  t105 = (v7723 >> 0x3c)
  t106 = (v7732 >> 0x20)
  t107 = (v7734 >> (zext<64>(extract<7:0>(v7725)) & 0x3f))
  t108 = zext<?>(v7748)
  t109 = (v7741 ^ v7719)
  t110 = (v7756 * v7710)
  t111 = (v7763 ^ v7476)
  t112 = (v7785 - v6554)
  t113 = (v7811 - v7667)
  t114 = (v7827 + v7819)
  t115 = (v7829 * v7749)
  t116 = (v7839 + v7684)
  t117 = (v7862 * v7864)
  t118 = (v7866 * v7749)
  t119 = (v7870 + v7864)
  t120 = concat(extract<63:8>(v7893), (v5711 | 0x1))
  t121 = concat(extract<63:8>(v7874), 0x1)
  t122 = concat(extract<63:8>(v7874), (0x1 | (v5711 | 0x1)))
  t123 = zext<?>(v7937)
  t124 = zext<?>(v7942)
  t125 = (v7952 * v7954)
  t126 = (v7943 | v7964)
  t127 = (v7982 * v7954)
  t128 = (v7995 * v7989)
  t129 = (v7997 + v7956)
  t130 = (v8009 * v7993)
  t131 = (v7989 * v7950)
  t132 = (v8015 + v8011)
  t133 = (v8019 * v7837)
  t134 = (v8027 + v8001)
  t135 = (v8068 ^ v8064)
  t136 = (v8070 * v8064)
  t137 = (v8081 >> 0x3c)
  t138 = (v8090 >> 0x20)
  t139 = (v8092 >> (zext<64>(extract<7:0>(v8083)) & 0x3f))
  t140 = (v8099 ^ v8077)
  t141 = (v8066 ^ v8113)
  t142 = (v8115 * v8113)
  t143 = (v8126 >> 0x3c)
  t144 = (v8135 >> 0x20)
  t145 = (v8137 >> (zext<64>(extract<7:0>(v8128)) & 0x3f))
  t146 = (v8106 * v8064)
  t147 = (v8144 ^ v8122)
  t148 = (v8155 * v8113)
  t149 = (v8194 - v8192)
  t150 = (v8196 * v8213)
  t151 = (v8242 + v8192)
  t152 = zext<?>(v8265)
  t153 = zext<?>(v8268)
  t154 = zext<?>(v8283)
  t155 = zext<?>(v8293)
  t156 = zext<?>(v8302)
  t157 = zext<?>(v8311)
  t158 = zext<?>(v8322)
  t159 = zext<?>(v8330)
  t160 = concat(extract<63:16>(v8331), ((extract<15:0>(v8330) + 0x481) + zext<?>(v8340)))
  t161 = zext<?>(v8354)
  t162 = zext<?>(v8362)
  t163 = (v8370 * v8363)
  t164 = (v8376 * v8363)
  t165 = (v8372 + v8060)
  t166 = (v8382 * v6068)
  t167 = (v8054 + v8390)
  t168 = (v8060 - v8390)
  t169 = (v8378 + v8402)
  t170 = (v8500 + v8402)
  t171 = (v8682 + v8706)
  t172 = (v8698 - v8706)
  t173 = (v8718 * v7837)
  t174 = (v8726 + v8710)
  t175 = concat(extract<63:8>(v8854), (extract<7:0>(v8268) ^ 0xce))
  t176 = concat(extract<63:8>(v8854), ((extract<7:0>(v8268) ^ 0xce) + 0xb0))
  t177 = concat(extract<63:8>(v8871), (extract<7:0>(v8268) ^ 0x9d))
  t178 = concat(extract<63:8>(v8871), ((extract<7:0>(v8268) ^ 0x9d) + 0xc7))
  t179 = concat(extract<63:8>(v8854), (((extract<7:0>(v8268) ^ 0xce) + 0xb0) + 0x3c))
  t180 = zext<?>(v8898)
  t181 = zext<?>(v8903)
  t182 = concat(extract<63:8>(v8899), (((extract<7:0>(v8268) ^ 0x9d) + 0xc7) | (((extract<7:0>(v8268) ^ 0xce) + 0xb0) + 0x3c)))
  t183 = concat(extract<63:8>(v8904), (extract<7:0>((v8899 + v8888)) - (((extract<7:0>(v8268) ^ 0x9d) + 0xc7) | (((extract<7:0>(v8268) ^ 0xce) + 0xb0) + 0x3c))))
  t184 = concat(extract<63:8>(v8901), (((extract<7:0>(v8268) ^ 0x9d) + 0xc7) & 0x1f))
  t185 = zext<?>(v8930)
  t186 = concat(extract<63:8>(v8931), ((((extract<7:0>(v8268) ^ 0xce) + 0xb0) + 0x3c) & 0x1f))
  t187 = concat(extract<63:8>(v8913), (extract<7:0>((v8899 + v8888)) & 0x1f))
  t188 = concat(extract<63:8>(v8871), (((extract<7:0>(v8268) ^ 0x9d) + 0xc7) >> 0x5))
  t189 = zext<?>(v8954)
  t190 = concat(extract<63:8>(v8955), ((((extract<7:0>(v8268) ^ 0xce) + 0xb0) + 0x3c) >> 0x5))
  t191 = concat(extract<63:8>(v8871), ((((extract<7:0>(v8268) ^ 0x9d) + 0xc7) >> 0x5) + zext<?>(v8966)))
  t192 = zext<?>(v8980)
  t193 = concat(extract<63:8>(v8981), (((((extract<7:0>(v8268) ^ 0x9d) + 0xc7) >> 0x5) + zext<?>(v8966)) | ((((extract<7:0>(v8268) ^ 0xce) + 0xb0) + 0x3c) >> 0x5)))
  t194 = concat(extract<63:8>(v8871), ((((((extract<7:0>(v8268) ^ 0x9d) + 0xc7) >> 0x5) + zext<?>(v8966)) + ((((extract<7:0>(v8268) ^ 0xce) + 0xb0) + 0x3c) >> 0x5)) + zext<?>(v8992)))
  t195 = concat(extract<63:8>(v8904), ((extract<7:0>((v8899 + v8888)) - (((extract<7:0>(v8268) ^ 0x9d) + 0xc7) | (((extract<7:0>(v8268) ^ 0xce) + 0xb0) + 0x3c))) & 0x1f))
  t196 = concat(extract<63:8>(v8871), (((((((extract<7:0>(v8268) ^ 0x9d) + 0xc7) >> 0x5) + zext<?>(v8966)) + ((((extract<7:0>(v8268) ^ 0xce) + 0xb0) + 0x3c) >> 0x5)) + zext<?>(v8992)) - ((((((extract<7:0>(v8268) ^ 0x9d) + 0xc7) >> 0x5) + zext<?>(v8966)) | ((((extract<7:0>(v8268) ^ 0xce) + 0xb0) + 0x3c) >> 0x5)) + zext<?>(v9015))))
  t197 = concat(extract<63:8>(v8871), ((((((((extract<7:0>(v8268) ^ 0x9d) + 0xc7) >> 0x5) + zext<?>(v8966)) + ((((extract<7:0>(v8268) ^ 0xce) + 0xb0) + 0x3c) >> 0x5)) + zext<?>(v8992)) - ((((((extract<7:0>(v8268) ^ 0x9d) + 0xc7) >> 0x5) + zext<?>(v8966)) | ((((extract<7:0>(v8268) ^ 0xce) + 0xb0) + 0x3c) >> 0x5)) + zext<?>(v9015))) << 0x5))
  t198 = concat(extract<63:8>(v8871), (((((((((extract<7:0>(v8268) ^ 0x9d) + 0xc7) >> 0x5) + zext<?>(v8966)) + ((((extract<7:0>(v8268) ^ 0xce) + 0xb0) + 0x3c) >> 0x5)) + zext<?>(v8992)) - ((((((extract<7:0>(v8268) ^ 0x9d) + 0xc7) >> 0x5) + zext<?>(v8966)) | ((((extract<7:0>(v8268) ^ 0xce) + 0xb0) + 0x3c) >> 0x5)) + zext<?>(v9015))) << 0x5) | ((extract<7:0>((v8899 + v8888)) - (((extract<7:0>(v8268) ^ 0x9d) + 0xc7) | (((extract<7:0>(v8268) ^ 0xce) + 0xb0) + 0x3c))) & 0x1f)))
  t199 = (v9193 * v9195)
  t200 = (v9209 * v9195)
  t201 = (v9223 * v9195)
  t202 = (v9373 | v7660)
  t203 = (v9365 * v9375)
  t204 = (v9470 ^ v8151)
  t205 = (v9479 ^ v9472)
  t206 = (v9490 + v9481)
  t207 = zext<?>(v9504)
  t208 = concat(extract<63:8>(v9505), 0x0)
  t209 = concat(extract<63:8>(v9514), ((((extract<7:0>(v8268) ^ 0xce) + 0xb0) + 0x3c) & 0x1f))
  t210 = concat(0x0, ((((extract<7:0>(v8268) ^ 0xce) + 0xb0) + 0x3c) >> 0x5))
  t211 = concat(extract<63:8>(v8955), (((((extract<7:0>(v8268) ^ 0xce) + 0xb0) + 0x3c) >> 0x5) - (((((extract<7:0>(v8268) ^ 0xce) + 0xb0) + 0x3c) >> 0x5) + zext<?>(v9572))))
  t212 = concat(extract<63:8>(v8955), ((((((extract<7:0>(v8268) ^ 0xce) + 0xb0) + 0x3c) >> 0x5) - (((((extract<7:0>(v8268) ^ 0xce) + 0xb0) + 0x3c) >> 0x5) + zext<?>(v9572))) << 0x5))
  t213 = (v9604 ^ v9488)
  t214 = (v9624 + v9617)
  t215 = (v9647 ^ v9488)
  t216 = (v9656 + v9649)
  t217 = zext<?>(v9708)
  t218 = zext<?>(v9727)
  t219 = zext<?>(v9743)
  t220 = (v9634 & v9758)
  t221 = zext<?>(v9782)
  t222 = zext<?>(v9790)
  t223 = zext<?>(v9797)
  t224 = (v9805 & v9758)
  t225 = (v9658 >> 0x12)
  t226 = (v9909 & v9916)
  t227 = zext<?>(v9965)
  t228 = zext<?>(v9976)
  t229 = concat(extract<63:8>(v9995), (extract<7:0>(v8268) ^ 0x33))
  t230 = concat(extract<63:8>(v9995), ((extract<7:0>(v8268) ^ 0x33) + 0x26))
  t231 = zext<?>(v10012)
  t232 = concat(0x0, (extract<15:0>(v10012) + zext<?>(v10029)))
  t233 = zext<?>(v10043)
  t234 = zext<?>(v10046)
  t235 = zext<?>(v10054)
  t236 = zext<?>(v10062)
  t237 = zext<?>(v10070)
  t238 = zext<?>(v10073)
  t239 = zext<?>(v10081)
  t240 = concat(extract<63:8>(v10090), (extract<7:0>(v8268) ^ 0xfa))
  t241 = concat(extract<63:8>(v10090), ((extract<7:0>(v8268) ^ 0xfa) + 0xea))
  t242 = zext<?>(v10126)
  t243 = zext<?>(v10141)
  t244 = zext<?>(v10154)
  t245 = zext<?>(v10162)
  t246 = zext<?>(v10174)
  t247 = zext<?>(v10188)
  t248 = zext<?>(v10196)
  t249 = zext<?>(v10206)
  t250 = zext<?>(v10218)
  t251 = zext<?>(v10223)
  t252 = zext<?>(v10231)
  t253 = zext<?>(v10245)
  t254 = zext<?>(v10250)
  t255 = zext<?>(v10258)
  t256 = zext<?>(v10265)
  t257 = zext<?>(v10273)
  t258 = zext<?>(v10287)
  t259 = zext<?>(v10295)
  t260 = zext<?>(v10306)
  t261 = zext<?>(v10317)
  t262 = zext<?>(v10332)
  t263 = zext<?>(v10349)
  t264 = zext<?>(v10357)
  t265 = zext<?>(v10373)
  t266 = zext<?>(v10386)
  t267 = zext<?>(v10408)
  t268 = zext<?>(v10416)
  t269 = zext<?>(v10428)
  t270 = zext<?>(v10445)
  t271 = zext<?>(v10453)
  t272 = zext<?>(v10460)
  t273 = concat(0x0, (((~(v10477) & ~(v10481)) == 1) ? 0x1 : 0x0))
  t274 = zext<?>(v10494)
  t275 = zext<?>(v10502)
  t276 = zext<?>(v10507)
  t277 = zext<?>(v10515)
  t278 = zext<?>(v10525)
  t279 = zext<?>(v10533)
  t280 = zext<?>(v10541)
  t281 = concat(extract<63:16>(v10516), (extract<15:0>(v10515) + zext<?>(v10546)))
  t282 = concat(extract<63:16>(v10534), ((extract<15:0>(v10533) + (extract<15:0>(v10012) + zext<?>(v10029))) + zext<?>(v10562)))
  t283 = zext<?>(v10576)
  t284 = zext<?>(v10585)
  t285 = zext<?>(v10590)
  t286 = zext<?>(v10598)
  t287 = zext<?>(v10607)
  t288 = zext<?>(v10615)
  t289 = zext<?>(v10620)
  t290 = zext<?>(v10628)
  t291 = zext<?>(v10633)
  t292 = zext<?>(v10642)
  t293 = zext<?>(v10651)
  t294 = zext<?>(v10660)
  t295 = zext<?>(v10669)
  t296 = zext<?>(v10678)
  t297 = zext<?>(v10687)
  t298 = zext<?>(v10705)
  t299 = zext<?>(v10714)
  t300 = zext<?>(v10723)
  t301 = zext<?>(v10734)
  t302 = zext<?>(v10742)
  t303 = concat(0x2bb36a, (0xb7 ^ v8280))
  t304 = zext<?>(v10778)
  t305 = zext<?>(v10786)
  t306 = zext<?>(v10795)
  t307 = zext<?>(v10808)
  t308 = concat(0x2bb36a, ((0xb7 ^ v8280) + 0x51))
  t309 = zext<?>(v10824)
  t310 = zext<?>(v10832)
  t311 = concat(extract<63:16>(v10779), (extract<15:0>(v10778) + zext<?>(v10842)))
  t312 = concat(extract<63:16>(v10825), ((extract<15:0>(v10824) + extract<15:0>(v10576)) + zext<?>(v10858)))
  t313 = zext<?>(v10872)
  t314 = zext<?>(v10883)
  t315 = zext<?>(v10891)
  t316 = zext<?>(v10899)
  t317 = zext<?>(v10939)
  t318 = zext<?>(v10942)
  t319 = zext<?>(v10950)
  t320 = zext<?>(v10961)
  t321 = zext<?>(v10970)
  t322 = zext<?>(v10978)
  t323 = zext<?>(v10985)
  t324 = zext<?>(v10993)
  t325 = zext<?>(v11003)
  t326 = zext<?>(v11011)
  t327 = zext<?>(v11019)
  t328 = zext<?>(v11027)
  t329 = concat(extract<63:16>(v10994), (extract<15:0>(v10993) + zext<?>(v11039)))
  t330 = concat(extract<63:16>(v11020), ((extract<15:0>(v11019) + extract<15:0>(v10872)) + zext<?>(v11055)))
  t331 = zext<?>(v11069)
  t332 = zext<?>(v11078)
  t333 = zext<?>(v11086)
  t334 = (v11094 & v11096)
  t335 = (v11098 * v9760)
  t336 = (v11111 >> 0x12)
  t337 = (v11113 & v11096)
  t338 = (v11120 * v11087)
  t339 = zext<?>(v11131)
  t340 = (v11132 * v11109)
  t341 = (v11139 + v11127)
  t342 = (v11143 << 0x12)
  t343 = (v11151 + v11105)
  t344 = zext<?>(v11168)
  t345 = zext<?>(v11178)
  t346 = zext<?>(v11187)
  t347 = (v11158 >> 0x13)
  t348 = zext<?>(v11203)
  t349 = concat(extract<63:16>(v11196), ((extract<15:0>(v11196) + extract<15:0>(v9743)) + zext<?>(v11213)))
  t350 = zext<?>(v11309)
  t351 = zext<?>(v11319)
  t352 = zext<?>(v11329)
  t353 = zext<?>(v11337)
  t354 = zext<?>(v11345)
  t355 = zext<?>(v11353)
  t356 = zext<?>(v11361)
  t357 = zext<?>(v11371)
  t358 = zext<?>(v11381)
  t359 = zext<?>(v11391)
  t360 = zext<?>(v11399)
  t361 = zext<?>(v11407)
  t362 = zext<?>(v11415)
  t363 = concat(extract<63:8>(v11400), ((((((extract<7:0>(v8268) ^ 0xce) + 0xb0) + 0x3c) >> 0x5) - (((((extract<7:0>(v8268) ^ 0xce) + 0xb0) + 0x3c) >> 0x5) + zext<?>(v9572))) << 0x5))
  t364 = zext<?>(v11425)
  t365 = zext<?>(v11435)
  t366 = concat(0x0, (0xb9 & extract<7:0>(v11425)))
  t367 = concat(0x0, (0x2 * (0xb9 & extract<7:0>(v11425))))
  t368 = concat(extract<63:8>(v11436), (extract<7:0>((v11426 + v11433)) - (0x2 * (0xb9 & extract<7:0>(v11425)))))
  t369 = concat(extract<63:8>(v11465), (extract<7:0>(v11425) >> 0x4))
  t370 = concat(extract<63:8>(v11465), ((extract<7:0>(v11425) >> 0x4) & 0xb))
  t371 = concat(extract<63:8>(v11481), (extract<7:0>(v11425) & 0x1f))
  t372 = concat(extract<63:8>(v11455), (extract<7:0>((v11426 + v11433)) & 0x1f))
  t373 = concat(extract<63:8>(v11497), (extract<7:0>(v11425) >> 0x5))
  t374 = concat(extract<63:8>(v11497), (((extract<7:0>(v11425) >> 0x5) + 0x5) + zext<?>(v11508)))
  t375 = concat(extract<63:8>(v11436), ((extract<7:0>((v11426 + v11433)) - (0x2 * (0xb9 & extract<7:0>(v11425)))) & 0x1f))
  t376 = concat(extract<63:8>(v11497), ((((extract<7:0>(v11425) >> 0x5) + 0x5) + zext<?>(v11508)) - (((extract<7:0>(v11425) >> 0x4) & 0xb) + zext<?>(v11531))))
  t377 = concat(extract<63:8>(v11497), (((((extract<7:0>(v11425) >> 0x5) + 0x5) + zext<?>(v11508)) - (((extract<7:0>(v11425) >> 0x4) & 0xb) + zext<?>(v11531))) << 0x5))
  t378 = concat(extract<63:8>(v11497), ((((((extract<7:0>(v11425) >> 0x5) + 0x5) + zext<?>(v11508)) - (((extract<7:0>(v11425) >> 0x4) & 0xb) + zext<?>(v11531))) << 0x5) | ((extract<7:0>((v11426 + v11433)) - (0x2 * (0xb9 & extract<7:0>(v11425)))) & 0x1f)))
  t379 = zext<?>(v11561)
  t380 = zext<?>(v11570)
  t381 = (v11571 | v11562)
  t382 = (v11580 * v11573)
  t383 = (v11586 * v11573)
  t384 = (v11582 + v11592)
  t385 = (v11594 * v11602)
  t386 = (v11608 + v11604)
  t387 = (v11592 - v11604)
  t388 = (v11588 + v11618)
  t389 = (v11634 * v11636)
  t390 = (v11638 + v11618)
  t391 = (v11650 * v11636)
  t392 = (v11652 + v11618)
  t393 = (v11664 * v11636)
  t394 = (v11666 + v11618)
  t395 = (v11618 + v11636)
  t396 = (v11818 * v9375)
  t397 = (v11826 + v11810)
  t398 = (v11849 ^ v9488)
  t399 = (v11866 * v11851)
  t400 = (v11874 + v11868)
  t401 = (v11890 * v11851)
  t402 = (v11896 + v11892)
  t403 = (v11882 * v11602)
  t404 = -(v11906)
  t405 = (v11898 + v11918)
  t406 = (v11946 - v11938)
  t407 = (v12054 + v12070)
  t408 = (v12090 + v12082)
  t409 = (v12137 * v11602)
  t410 = (v12131 - v12149)
  t411 = -(v12171)
  t412 = (v12291 + v12263)
  t413 = (v12299 - v12263)
  t414 = (v12315 * v12100)
  t415 = (v12323 + v12307)
  t416 = (v12346 - v2792)
  t417 = (v12348 - v8453)
  t418 = (v12366 + v12364)
  t419 = (v12368 * v8213)
  t420 = (v12376 + v8481)
  t421 = (v12399 + v5947)
  t422 = (v12401 * v11602)
  t423 = (v12415 - v12411)
  t424 = (v12425 + v12417)
  t425 = (v12437 * v11602)
  t426 = (v12449 * v12451)
  t427 = (v12457 * v12453)
  t428 = (v12453 * v12463)
  t429 = (v12469 * v12451)
  t430 = (v12471 + v12459)
  t431 = (v12445 + v12487)
  t432 = (v12463 * v12451)
  t433 = (v12510 + v12514)
  t434 = (v12560 - v12552)
  t435 = (v12574 - v12552)
  t436 = (v12592 + v12584)
  t437 = (v12602 * v12604)
  t438 = (v12604 + v12610)
  t439 = (v12644 + v12636)
  t440 = (v12465 + v12751)
  t441 = (v12761 * v12751)
  t442 = (v12763 + v12514)
  t443 = (v12514 - v12751)
  t444 = (v12775 + v12744)
  t445 = (v12831 - v12849)
  t446 = (v12839 + v12849)
  t447 = (v12853 * v12869)
  t448 = (v12861 + v12871)
  t449 = (v12896 - v12552)
  t450 = (v12924 + v12922)
  t451 = (v12552 + v3528)
  t452 = (v12958 + v12950)
  t453 = (v12926 * v12869)
  t454 = (v12960 + v12968)
  t455 = (v13005 + v12997)
  t456 = (v13027 + v13019)
  t457 = (v13019 - v13037)
  t458 = (v13049 + v13041)
  t459 = (v13051 * v12972)
  t460 = (v12606 + v3593)
  t461 = (v13095 + v13037)
  t462 = (v13103 + v13059)
  t463 = (v13111 + v7843)
  t464 = (v13127 + v13119)
  t465 = (v13291 * v13289)
  t466 = (v13297 >> 0x20)
  t467 = (v13306 >> 0x3c)
  t468 = (v13299 >> (zext<64>(extract<7:0>(v13308)) & 0x3f))
  t469 = (v13315 ^ v13293)
  t470 = (v13322 * v13289)
  t471 = (v13329 ^ v13287)
  t472 = (v13340 * v13333)
  t473 = (v13346 ^ v13287)
  t474 = (v13348 ^ v13342)
  t475 = (v13362 * v13333)
  t476 = (v13368 ^ v13364)
  t477 = (v13377 * v13333)
  t478 = (v13383 - v13379)
  t479 = extract<63:56>(v2048)
  t480 = extract<55:48>(v2048)
  t481 = extract<47:40>(v2048)
  t482 = extract<39:32>(v2048)
  t483 = extract<31:24>(v2048)
  t484 = extract<23:16>(v2048)
  t485 = extract<15:8>(v2048)
  t486 = extract<63:56>(v2050)
  t487 = extract<55:48>(v2050)
  t488 = extract<47:40>(v2050)
  t489 = extract<39:32>(v2050)
  t490 = extract<31:24>(v2050)
  t491 = extract<23:16>(v2050)
  t492 = extract<15:8>(v2050)
  t493 = extract<63:56>(v2054)
  t494 = extract<55:48>(v2054)
  t495 = extract<47:40>(v2054)
  t496 = extract<39:32>(v2054)
  t497 = extract<31:24>(v2054)
  t498 = extract<23:16>(v2054)
  t499 = extract<15:8>(v2054)
  t500 = extract<63:56>(v2058)
  t501 = extract<55:48>(v2058)
  t502 = extract<47:40>(v2058)
  t503 = extract<39:32>(v2058)
  t504 = extract<31:24>(v2058)
  t505 = extract<23:16>(v2058)
  t506 = extract<15:8>(v2058)
  t507 = extract<63:56>(v2056)
  t508 = extract<55:48>(v2056)
  t509 = extract<47:40>(v2056)
  t510 = extract<39:32>(v2056)
  t511 = extract<31:24>(v2056)
  t512 = extract<23:16>(v2056)
  t513 = extract<15:8>(v2056)
  t514 = extract<63:56>(v2051)
  t515 = extract<55:48>(v2051)
  t516 = extract<47:40>(v2051)
  t517 = extract<39:32>(v2051)
  t518 = extract<31:24>(v2051)
  t519 = extract<23:16>(v2051)
  t520 = extract<15:8>(v2051)
  t521 = extract<63:56>(v2053)
  t522 = extract<55:48>(v2053)
  t523 = extract<47:40>(v2053)
  t524 = extract<39:32>(v2053)
  t525 = extract<31:24>(v2053)
  t526 = extract<23:16>(v2053)
  t527 = extract<15:8>(v2053)
  t528 = extract<63:56>(v2055)
  t529 = extract<55:48>(v2055)
  t530 = extract<47:40>(v2055)
  t531 = extract<39:32>(v2055)
  t532 = extract<31:24>(v2055)
  t533 = extract<23:16>(v2055)
  t534 = extract<15:8>(v2055)
  t535 = extract<63:56>(v2057)
  t536 = extract<55:48>(v2057)
  t537 = extract<47:40>(v2057)
  t538 = extract<39:32>(v2057)
  t539 = extract<31:24>(v2057)
  t540 = extract<23:16>(v2057)
  t541 = extract<15:8>(v2057)
  t542 = extract<63:56>(v2403)
  t543 = extract<55:48>(v2403)
  t544 = extract<47:40>(v2403)
  t545 = extract<39:32>(v2403)
  t546 = extract<31:24>(v2403)
  t547 = extract<23:16>(v2403)
  t548 = extract<15:8>(v2403)
  t549 = extract<63:56>(v2059)
  t550 = extract<55:48>(v2059)
  t551 = extract<47:40>(v2059)
  t552 = extract<39:32>(v2059)
  t553 = extract<31:24>(v2059)
  t554 = extract<23:16>(v2059)
  t555 = extract<15:8>(v2059)
  t556 = extract<63:56>(v2049)
  t557 = extract<55:48>(v2049)
  t558 = extract<47:40>(v2049)
  t559 = extract<39:32>(v2049)
  t560 = extract<31:24>(v2049)
  t561 = extract<23:16>(v2049)
  t562 = extract<15:8>(v2049)
  t563 = extract<63:56>(v3541)
  t564 = extract<55:48>(v3541)
  t565 = extract<47:40>(v3541)
  t566 = extract<39:32>(v3541)
  t567 = extract<31:24>(v3541)
  t568 = extract<23:16>(v3541)
  t569 = extract<15:8>(v3541)
  t570 = extract<63:56>(v3554)
  t571 = extract<55:48>(v3554)
  t572 = extract<47:40>(v3554)
  t573 = extract<39:32>(v3554)
  t574 = extract<31:24>(v3554)
  t575 = extract<23:16>(v3554)
  t576 = extract<15:8>(v3554)
  t577 = extract<63:56>(v3580)
  t578 = extract<55:48>(v3580)
  t579 = extract<47:40>(v3580)
  t580 = extract<39:32>(v3580)
  t581 = extract<31:24>(v3580)
  t582 = extract<23:16>(v3580)
  t583 = extract<15:8>(v3580)
  t584 = extract<63:56>(v3606)
  t585 = extract<55:48>(v3606)
  t586 = extract<47:40>(v3606)
  t587 = extract<39:32>(v3606)
  t588 = extract<31:24>(v3606)
  t589 = extract<23:16>(v3606)
  t590 = extract<15:8>(v3606)
  t591 = extract<63:56>(v3619)
  t592 = extract<55:48>(v3619)
  t593 = extract<47:40>(v3619)
  t594 = extract<39:32>(v3619)
  t595 = extract<31:24>(v3619)
  t596 = extract<23:16>(v3619)
  t597 = extract<15:8>(v3619)
  t598 = extract<63:56>(v3632)
  t599 = extract<55:48>(v3632)
  t600 = extract<47:40>(v3632)
  t601 = extract<39:32>(v3632)
  t602 = extract<31:24>(v3632)
  t603 = extract<23:16>(v3632)
  t604 = extract<15:8>(v3632)
  t605 = extract<63:56>(v3671)
  t606 = extract<55:48>(v3671)
  t607 = extract<47:40>(v3671)
  t608 = extract<39:32>(v3671)
  t609 = extract<31:24>(v3671)
  t610 = extract<23:16>(v3671)
  t611 = extract<15:8>(v3671)
  t612 = extract<63:56>(v3684)
  t613 = extract<55:48>(v3684)
  t614 = extract<47:40>(v3684)
  t615 = extract<39:32>(v3684)
  t616 = extract<31:24>(v3684)
  t617 = extract<23:16>(v3684)
  t618 = extract<15:8>(v3684)
  t619 = extract<63:56>(v5447)
  t620 = extract<55:48>(v5447)
  t621 = extract<47:40>(v5447)
  t622 = extract<39:32>(v5447)
  t623 = extract<31:24>(v5447)
  t624 = extract<23:16>(v5447)
  t625 = extract<15:8>(v5447)
  t626 = ((v5700 == 0) ? 0x1 : 0x0)
  t627 = zext<?>(v5711)
  t628 = extract<63:56>(v5713)
  t629 = extract<55:48>(v5713)
  t630 = extract<47:40>(v5713)
  t631 = extract<39:32>(v5713)
  t632 = extract<31:24>(v5712)
  t633 = extract<23:16>(v5712)
  t634 = extract<15:8>(v5712)
  t635 = extract<63:56>(v5947)
  t636 = extract<55:48>(v5947)
  t637 = extract<47:40>(v5947)
  t638 = extract<39:32>(v5947)
  t639 = extract<31:24>(v5947)
  t640 = extract<23:16>(v5947)
  t641 = extract<15:8>(v5947)
  t642 = (extract<31:0>(v6065) & extract<31:0>(v6021))
  t643 = extract<63:56>(v6068)
  t644 = extract<55:48>(v6068)
  t645 = extract<47:40>(v6068)
  t646 = extract<39:32>(v6068)
  t647 = extract<31:24>(v6067)
  t648 = extract<23:16>(v6067)
  t649 = extract<15:8>(v6067)
  t650 = extract<63:56>(v6469)
  t651 = extract<55:48>(v6469)
  t652 = extract<47:40>(v6469)
  t653 = extract<39:32>(v6469)
  t654 = extract<31:24>(v6469)
  t655 = extract<23:16>(v6469)
  t656 = extract<15:8>(v6469)
  t657 = (extract<31:0>(v7708) & 0x1)
  t658 = extract<63:56>(v7767)
  t659 = extract<55:48>(v7767)
  t660 = extract<47:40>(v7767)
  t661 = extract<39:32>(v7767)
  t662 = extract<31:24>(v7767)
  t663 = extract<23:16>(v7767)
  t664 = extract<15:8>(v7767)
  t665 = extract<63:56>(v7843)
  t666 = extract<55:48>(v7843)
  t667 = extract<47:40>(v7843)
  t668 = extract<39:32>(v7843)
  t669 = extract<31:24>(v7843)
  t670 = extract<23:16>(v7843)
  t671 = extract<15:8>(v7843)
  t672 = extract<63:56>(v7874)
  t673 = extract<55:48>(v7874)
  t674 = extract<47:40>(v7874)
  t675 = extract<39:32>(v7874)
  t676 = extract<31:24>(v7874)
  t677 = extract<23:16>(v7874)
  t678 = extract<15:8>(v7874)
  t679 = (0x1 | (v5711 | 0x1))
  t680 = zext<?>(v7936)
  t681 = (0x1 & v7937)
  t682 = extract<63:56>(v8031)
  t683 = extract<55:48>(v8031)
  t684 = extract<47:40>(v8031)
  t685 = extract<39:32>(v8031)
  t686 = extract<31:24>(v8031)
  t687 = extract<23:16>(v8031)
  t688 = extract<15:8>(v8031)
  t689 = extract<63:56>(v8162)
  t690 = extract<55:48>(v8162)
  t691 = extract<47:40>(v8162)
  t692 = extract<39:32>(v8162)
  t693 = extract<31:24>(v8162)
  t694 = extract<23:16>(v8162)
  t695 = extract<15:8>(v8162)
  t696 = extract<63:56>(v8213)
  t697 = extract<55:48>(v8213)
  t698 = extract<47:40>(v8213)
  t699 = extract<39:32>(v8213)
  t700 = extract<31:24>(v7748)
  t701 = extract<23:16>(v7748)
  t702 = extract<15:8>(v7748)
  t703 = extract<63:56>(v7837)
  t704 = extract<55:48>(v7837)
  t705 = extract<47:40>(v7837)
  t706 = extract<39:32>(v7837)
  t707 = extract<63:56>(v8246)
  t708 = extract<55:48>(v8246)
  t709 = extract<47:40>(v8246)
  t710 = extract<39:32>(v8246)
  t711 = extract<31:24>(v8246)
  t712 = extract<23:16>(v8246)
  t713 = extract<15:8>(v8246)
  t714 = extract<31:0>(v8166)
  t715 = (v8265 ^ extract<31:0>(v8151))
  t716 = extract<31:24>(v8268)
  t717 = extract<23:16>(v8268)
  t718 = extract<15:8>(v8268)
  t719 = (v8268 ^ 0x5c42c61b)
  t720 = (0x2408d300 + v8283)
  t721 = (v8293 + 0xac69db33)
  t722 = (v8283 + 0xac69db33)
  t723 = (v8302 & 0x7ffff)
  t724 = (v8311 >> 0x13)
  t725 = (v8322 - 0xd300)
  t726 = (extract<31:0>(v8346) << 0x13)
  t727 = (v8354 | v8322)
  t728 = extract<63:56>(v8730)
  t729 = extract<55:48>(v8730)
  t730 = extract<47:40>(v8730)
  t731 = extract<39:32>(v8730)
  t732 = extract<31:24>(v8730)
  t733 = extract<23:16>(v8730)
  t734 = extract<15:8>(v8730)
  t735 = extract<31:0>(v8880)
  t736 = extract<31:0>((v8899 + v8888))
  t737 = extract<31:0>(v8888)
  t738 = (((extract<7:0>(v8268) ^ 0x9d) + 0xc7) & 0x1f)
  t739 = extract<31:0>(v8972)
  t740 = ((extract<7:0>((v8899 + v8888)) & 0x1f) - (((extract<7:0>(v8268) ^ 0x9d) + 0xc7) & 0x1f))
  t741 = ((extract<7:0>((v8899 + v8888)) & 0x1f) - ((extract<7:0>((v8899 + v8888)) - (((extract<7:0>(v8268) ^ 0x9d) + 0xc7) | (((extract<7:0>(v8268) ^ 0xce) + 0xb0) + 0x3c))) & 0x1f))
  t742 = extract<63:56>(v9375)
  t743 = extract<55:48>(v9375)
  t744 = extract<47:40>(v9375)
  t745 = extract<39:32>(v9375)
  t746 = extract<31:24>(v9375)
  t747 = extract<23:16>(v9375)
  t748 = extract<15:8>(v9375)
  t749 = extract<63:56>(v9397)
  t750 = extract<55:48>(v9397)
  t751 = extract<47:40>(v9397)
  t752 = extract<39:32>(v9397)
  t753 = extract<31:24>(v9397)
  t754 = extract<23:16>(v9397)
  t755 = extract<15:8>(v9397)
  t756 = ((((extract<7:0>(v8268) ^ 0xce) + 0xb0) + 0x3c) & 0x1f)
  t757 = extract<63:56>(v9488)
  t758 = extract<55:48>(v9488)
  t759 = extract<47:40>(v9488)
  t760 = extract<39:32>(v9488)
  t761 = extract<31:24>(v9488)
  t762 = extract<23:16>(v9488)
  t763 = extract<15:8>(v9488)
  t764 = extract<63:56>(v9626)
  t765 = extract<55:48>(v9626)
  t766 = extract<47:40>(v9626)
  t767 = extract<39:32>(v9626)
  t768 = extract<31:24>(v9626)
  t769 = extract<23:16>(v9626)
  t770 = extract<15:8>(v9626)
  t771 = (v8268 ^ 0x52e260a2)
  t772 = extract<63:56>(v9709)
  t773 = extract<55:48>(v9709)
  t774 = extract<47:40>(v9709)
  t775 = extract<39:32>(v9709)
  t776 = extract<31:24>(v9708)
  t777 = extract<23:16>(v9708)
  t778 = extract<15:8>(v9708)
  t779 = (v9708 + 0xba07d3c2)
  t780 = extract<31:24>(v9727)
  t781 = extract<23:16>(v9727)
  t782 = extract<15:8>(v9727)
  t783 = extract<7:0>(v9727)
  t784 = (v9727 >> 0x13)
  t785 = extract<31:24>(v9743)
  t786 = extract<23:16>(v9743)
  t787 = extract<15:8>(v9743)
  t788 = extract<7:0>(v9743)
  t789 = extract<63:56>(v9760)
  t790 = extract<55:48>(v9760)
  t791 = extract<47:40>(v9760)
  t792 = extract<39:32>(v9760)
  t793 = extract<31:24>(v9760)
  t794 = extract<23:16>(v9760)
  t795 = extract<15:8>(v9760)
  t796 = (v8268 ^ 0x7750fb5)
  t797 = extract<31:0>((0xffffffffbed339c1 + v9783))
  t798 = (v9790 & 0x7ffff)
  t799 = (v9782 + 0xbed339c1)
  t800 = (v9965 & 0x7ffff)
  t801 = extract<63:56>(v9977)
  t802 = extract<55:48>(v9977)
  t803 = extract<47:40>(v9977)
  t804 = extract<39:32>(v9977)
  t805 = extract<31:24>(v9976)
  t806 = extract<23:16>(v9976)
  t807 = extract<15:8>(v9976)
  t808 = (v9790 >> 0x13)
  t809 = (v9976 - v9797)
  t810 = extract<31:0>(v10035)
  t811 = (v10043 << 0x13)
  t812 = (v10046 | v9976)
  t813 = (v10054 >> (zext<32>(((extract<7:0>(v8268) ^ 0x33) + 0x26)) & 0x1f))
  t814 = extract<31:0>((v10063 + v9966))
  t815 = (v9965 & v10062)
  t816 = (v10073 + v10073)
  t817 = (0x97724db9 << (zext<32>(((extract<7:0>(v8268) ^ 0xfa) + 0xea)) & 0x1f))
  t818 = extract<31:24>((v10063 + v9966))
  t819 = extract<23:16>((v10063 + v9966))
  t820 = extract<15:8>((v10063 + v9966))
  t821 = (v10070 - v10081)
  t822 = (v10141 & 0x3fe00)
  t823 = (0x3fe00 & v10126)
  t824 = (v10126 & 0x1ff)
  t825 = (v10141 & 0x1ff)
  t826 = (v10154 >> 0x9)
  t827 = (v10126 >> 0x12)
  t828 = (v10196 * v10206)
  t829 = (v10206 & 0x1ff)
  t830 = (v10223 * v10188)
  t831 = extract<31:24>(v10174)
  t832 = extract<23:16>(v10174)
  t833 = extract<15:8>(v10174)
  t834 = extract<7:0>(v10174)
  t835 = (v10188 * v10174)
  t836 = (v10162 >> 0x9)
  t837 = (v10188 * v10250)
  t838 = (v10258 << 0x9)
  t839 = (v10196 * v10174)
  t840 = extract<31:24>(v10273)
  t841 = extract<23:16>(v10273)
  t842 = extract<15:8>(v10273)
  t843 = extract<7:0>(v10273)
  t844 = (v10273 << 0x9)
  t845 = (v10287 + v10245)
  t846 = (v10295 + v10265)
  t847 = (v10295 & 0x3ffff)
  t848 = extract<31:24>(v10317)
  t849 = extract<23:16>(v10317)
  t850 = extract<15:8>(v10317)
  t851 = (0x3ffff & v10306)
  t852 = extract<31:24>(v10332)
  t853 = extract<23:16>(v10332)
  t854 = extract<15:8>(v10332)
  t855 = extract<7:0>(v10332)
  t856 = (v10306 & v10141)
  t857 = (v10349 + v10349)
  t858 = extract<31:24>(v10141)
  t859 = extract<23:16>(v10141)
  t860 = extract<15:8>(v10141)
  t861 = extract<7:0>(v10141)
  t862 = (v10141 - v10357)
  t863 = (v10062 & 0x7ffff)
  t864 = extract<31:24>((v10070 & 0x7ffff))
  t865 = extract<23:16>((v10070 & 0x7ffff))
  t866 = extract<15:8>((v10070 & 0x7ffff))
  t867 = (v10070 & 0x7ffff)
  t868 = (v10141 & 0x7ffff)
  t869 = (v10196 * v10250)
  t870 = extract<31:24>(v10416)
  t871 = extract<23:16>(v10416)
  t872 = extract<15:8>(v10416)
  t873 = extract<7:0>(v10416)
  t874 = (v10258 >> 0x9)
  t875 = extract<31:24>(v10428)
  t876 = extract<23:16>(v10428)
  t877 = extract<15:8>(v10428)
  t878 = extract<7:0>(v10428)
  t879 = (v10126 >> 0x1b)
  t880 = (v10445 * v10141)
  t881 = (v10273 >> 0x9)
  t882 = (v10245 - v10317)
  t883 = (((~(v10477) & ~(v10481)) == 1) ? 0x1 : 0x0)
  t884 = extract<31:0>(v10483)
  t885 = (v9976 >> 0x12)
  t886 = extract<31:0>((v10495 + (v10035 * 0x2)))
  t887 = (v10062 >> 0x12)
  t888 = (v10507 & v10502)
  t889 = (v10408 >> 0x12)
  t890 = (v10062 >> 0x13)
  t891 = (v10541 - v10408)
  t892 = (v10541 - v10386)
  t893 = (extract<31:0>(v10568) - extract<31:0>(v10552))
  t894 = extract<31:0>((v10526 + (v10577 * 0x2)))
  t895 = (0x1ff & v10585)
  t896 = (v10590 * v10174)
  t897 = (v10585 & 0x3fff)
  t898 = (v10250 * v10607)
  t899 = (v10607 >> 0x9)
  t900 = (v10620 * v10126)
  t901 = (v10453 + v10218)
  t902 = (v10633 + v10615)
  t903 = (v10642 + v10628)
  t904 = (v10231 + v10416)
  t905 = (v10660 + v10428)
  t906 = (v10669 + v10460)
  t907 = (v10651 << 0x9)
  t908 = (v10332 - v10317)
  t909 = ((v10678 + extract<31:0>(v10483)) + zext<?>(v10699))
  t910 = (v10687 + v10598)
  t911 = (v10714 + v10705)
  t912 = (v10723 << 0x12)
  t913 = (v10734 | v10332)
  t914 = (v10723 & v10585)
  t915 = (v10373 + v10742)
  t916 = (v10742 + v10141)
  t917 = (v10786 & 0x7ffff)
  t918 = (v10723 >> 0x1)
  t919 = (v10795 & 0x7ffff)
  t920 = (v10832 - v10808)
  t921 = (v10832 - v10408)
  t922 = (extract<31:0>(v10864) - extract<31:0>(v10848))
  t923 = (v10872 << 0x13)
  t924 = (v10883 | v10808)
  t925 = (v10891 >> (zext<32>(((0xb7 ^ v8280) + 0x51)) & 0x1f))
  t926 = extract<31:0>((v10900 + v10787))
  t927 = (v10786 & v10899)
  t928 = (v10942 + v10942)
  t929 = (v10939 - v10950)
  t930 = (v10808 >> 0x12)
  t931 = extract<31:0>((v10971 + (v10873 * 0x2)))
  t932 = (v10899 >> 0x12)
  t933 = (v10985 & v10978)
  t934 = (v10899 & 0x7ffff)
  t935 = (v10939 & 0x7ffff)
  t936 = (v10899 >> 0x13)
  t937 = (v10961 & 0x7ffff)
  t938 = (v11011 - v11027)
  t939 = (v11011 - v11003)
  t940 = (extract<31:0>(v11061) - extract<31:0>(v11045))
  t941 = (v11069 << 0x13)
  t942 = (v11078 | v11027)
  t943 = (v11086 >> 0x12)
  t944 = (v9727 & 0x7ffff)
  t945 = (v9708 + extract<31:0>(v11158))
  t946 = (v11178 + 0xba07d3c2)
  t947 = (0x7ffff & v11187)
  t948 = (v11203 - v11168)
  t949 = extract<63:56>(v11221)
  t950 = extract<55:48>(v11221)
  t951 = extract<47:40>(v11221)
  t952 = extract<39:32>(v11221)
  t953 = extract<31:24>(v11221)
  t954 = extract<23:16>(v11221)
  t955 = extract<15:8>(v11221)
  t956 = extract<63:56>(v11234)
  t957 = extract<55:48>(v11234)
  t958 = extract<47:40>(v11234)
  t959 = extract<39:32>(v11234)
  t960 = extract<31:24>(v11234)
  t961 = extract<23:16>(v11234)
  t962 = extract<15:8>(v11234)
  t963 = extract<63:56>(v11247)
  t964 = extract<55:48>(v11247)
  t965 = extract<47:40>(v11247)
  t966 = extract<39:32>(v11247)
  t967 = extract<31:24>(v11247)
  t968 = extract<23:16>(v11247)
  t969 = extract<15:8>(v11247)
  t970 = extract<63:56>(v11260)
  t971 = extract<55:48>(v11260)
  t972 = extract<47:40>(v11260)
  t973 = extract<39:32>(v11260)
  t974 = extract<31:24>(v11260)
  t975 = extract<23:16>(v11260)
  t976 = extract<15:8>(v11260)
  t977 = extract<63:56>(v11273)
  t978 = extract<55:48>(v11273)
  t979 = extract<47:40>(v11273)
  t980 = extract<39:32>(v11273)
  t981 = extract<31:24>(v11273)
  t982 = extract<23:16>(v11273)
  t983 = extract<15:8>(v11273)
  t984 = extract<63:56>(v11286)
  t985 = extract<55:48>(v11286)
  t986 = extract<47:40>(v11286)
  t987 = extract<39:32>(v11286)
  t988 = extract<31:24>(v11286)
  t989 = extract<23:16>(v11286)
  t990 = extract<15:8>(v11286)
  t991 = (v11187 >> 0x8)
  t992 = (v11309 & 0x700)
  t993 = (0x1fe0 & extract<31:0>(v11299))
  t994 = (v11329 >> 0x5)
  t995 = (v11319 | v11337)
  t996 = (extract<31:0>(v11299) << 0xb)
  t997 = (v11353 | v11345)
  t998 = (v11187 << 0x8)
  t999 = (v11371 & 0xff0000)
  t1000 = (v11361 & 0xffff)
  t1001 = (v11391 | v11381)
  t1002 = (v11187 << 0x18)
  t1003 = (v11407 | v11399)
  t1004 = (v11415 >> (zext<32>(((((((extract<7:0>(v8268) ^ 0xce) + 0xb0) + 0x3c) >> 0x5) - (((((extract<7:0>(v8268) ^ 0xce) + 0xb0) + 0x3c) >> 0x5) + zext<?>(v9572))) << 0x5)) & 0x1f))
  t1005 = extract<31:0>((v11426 + v11433))
  t1006 = ((extract<7:0>((v11426 + v11433)) & 0x1f) - (extract<7:0>(v11425) & 0x1f))
  t1007 = ((extract<7:0>((v11426 + v11433)) & 0x1f) - ((extract<7:0>((v11426 + v11433)) - (0x2 * (0xb9 & extract<7:0>(v11425)))) & 0x1f))
  t1008 = (v11425 & 0xffffff00)
  t1009 = ((((((extract<7:0>(v11425) >> 0x5) + 0x5) + zext<?>(v11508)) - (((extract<7:0>(v11425) >> 0x4) & 0xb) + zext<?>(v11531))) << 0x5) | ((extract<7:0>((v11426 + v11433)) - (0x2 * (0xb9 & extract<7:0>(v11425)))) & 0x1f))
  t1010 = zext<?>(v11569)
  t1011 = extract<63:56>(v11830)
  t1012 = extract<55:48>(v11830)
  t1013 = extract<47:40>(v11830)
  t1014 = extract<39:32>(v11830)
  t1015 = extract<31:24>(v11830)
  t1016 = extract<23:16>(v11830)
  t1017 = extract<15:8>(v11830)
  t1018 = extract<63:56>(v12106)
  t1019 = extract<55:48>(v12106)
  t1020 = extract<47:40>(v12106)
  t1021 = extract<39:32>(v12106)
  t1022 = extract<31:24>(v12106)
  t1023 = extract<23:16>(v12106)
  t1024 = extract<15:8>(v12106)
  t1025 = extract<63:56>(v12327)
  t1026 = extract<55:48>(v12327)
  t1027 = extract<47:40>(v12327)
  t1028 = extract<39:32>(v12327)
  t1029 = extract<31:24>(v12327)
  t1030 = extract<23:16>(v12327)
  t1031 = extract<15:8>(v12327)
  t1032 = extract<63:56>(v12380)
  t1033 = extract<55:48>(v12380)
  t1034 = extract<47:40>(v12380)
  t1035 = extract<39:32>(v12380)
  t1036 = extract<31:24>(v12380)
  t1037 = extract<23:16>(v12380)
  t1038 = extract<15:8>(v12380)
  t1039 = extract<63:56>(v12875)
  t1040 = extract<55:48>(v12875)
  t1041 = extract<47:40>(v12875)
  t1042 = extract<39:32>(v12875)
  t1043 = extract<31:24>(v12875)
  t1044 = extract<23:16>(v12875)
  t1045 = extract<15:8>(v12875)
  t1046 = extract<63:56>(v12974)
  t1047 = extract<55:48>(v12974)
  t1048 = extract<47:40>(v12974)
  t1049 = extract<39:32>(v12974)
  t1050 = extract<31:24>(v12974)
  t1051 = extract<23:16>(v12974)
  t1052 = extract<15:8>(v12974)
  t1053 = extract<63:56>(v13183)
  t1054 = extract<55:48>(v13183)
  t1055 = extract<47:40>(v13183)
  t1056 = extract<39:32>(v13183)
  t1057 = extract<31:24>(v13183)
  t1058 = extract<23:16>(v13183)
  t1059 = extract<15:8>(v13183)
  t1060 = extract<63:56>(v13215)
  t1061 = extract<55:48>(v13215)
  t1062 = extract<47:40>(v13215)
  t1063 = extract<39:32>(v13215)
  t1064 = extract<31:24>(v13215)
  t1065 = extract<23:16>(v13215)
  t1066 = extract<15:8>(v13215)
  t1067 = extract<63:56>(v13213)
  t1068 = extract<55:48>(v13213)
  t1069 = extract<47:40>(v13213)
  t1070 = extract<39:32>(v13213)
  t1071 = extract<31:24>(v13213)
  t1072 = extract<23:16>(v13213)
  t1073 = extract<15:8>(v13213)
  t1074 = extract<7:0>(v13379)
  t1075 = (0x2 * extract<7:0>(v13379))
  t1076 = (0x3 * extract<7:0>(v13379))
  t1077 = (0x4 * extract<7:0>(v13379))
  t1078 = (0x5 * extract<7:0>(v13379))
  t1079 = (0x6 * extract<7:0>(v13379))
  t1080 = (0x7 * extract<7:0>(v13379))
  t1081 = (0x8 * extract<7:0>(v13379))
  t1082 = (0x9 * extract<7:0>(v13379))
  t1083 = (0xa * extract<7:0>(v13379))
  t1084 = (0xb * extract<7:0>(v13379))
  t1085 = (0xc * extract<7:0>(v13379))
  t1086 = (0xd * extract<7:0>(v13379))
  t1087 = (0xe * extract<7:0>(v13379))
  t1088 = (0xf * extract<7:0>(v13379))
  t1089 = (0x10 * extract<7:0>(v13379))
  t1090 = (0x11 * extract<7:0>(v13379))
  t1091 = (0x12 * extract<7:0>(v13379))
  t1092 = (0x13 * extract<7:0>(v13379))
  t1093 = (0x14 * extract<7:0>(v13379))
  t1094 = (0x15 * extract<7:0>(v13379))
  t1095 = (0x16 * extract<7:0>(v13379))
  t1096 = (0x17 * extract<7:0>(v13379))
  t1097 = (0x18 * extract<7:0>(v13379))
  t1098 = (0x19 * extract<7:0>(v13379))
  t1099 = (0x1a * extract<7:0>(v13379))
  t1100 = (0x1b * extract<7:0>(v13379))
  t1101 = (0x1c * extract<7:0>(v13379))
  t1102 = (0x1d * extract<7:0>(v13379))
  t1103 = (0x1e * extract<7:0>(v13379))
  t1104 = (0x1f * extract<7:0>(v13379))
  t1105 = (0x20 * extract<7:0>(v13379))
  t1106 = (0x21 * extract<7:0>(v13379))
  t1107 = (0x22 * extract<7:0>(v13379))
  t1108 = (0x23 * extract<7:0>(v13379))
  t1109 = (0x24 * extract<7:0>(v13379))
  t1110 = (0x25 * extract<7:0>(v13379))
  t1111 = (0x26 * extract<7:0>(v13379))
  t1112 = (0x27 * extract<7:0>(v13379))
  t1113 = (0x28 * extract<7:0>(v13379))
  t1114 = (0x29 * extract<7:0>(v13379))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400583f8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a4b71c: mov rbp, rsp
    rbp = v2770;

    // 0x142a4b726: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x142a4b72e: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x142a4b743: mov rdi, rax
    rdi = v2798;

    // 0x142a4b79f: imul r11, rsi
    r11 = v2915;

    // 0x142a4b7b7: mov rsi, r12
    rsi = v2673;

    // 0x142a4b7d8: mov r12, rax
    r12 = v2991;

    // 0x142a4b7ec: mov rax, qword ptr [rsi + 0xf0]
    rax = v2406;

    // 0x142a4b84d: mov r13, rsi
    r13 = v3136;

    // 0x142a4b850: xor r13, rax
    r13 = v3138;

    // 0x142a4b857: mov rcx, r13
    rcx = v3149;

    // 0x142a4b85e: mov r15, r13
    r15 = v3149;

    // 0x142a4b87f: mov r13, rsi
    r13 = v3136;

    // 0x142a4b882: xor r13, r8
    r13 = v3203;

    // 0x142a4b889: mov rcx, r13
    rcx = v3214;

    // 0x142a4b890: mov r14, r13
    r14 = v3214;

    // 0x142a4b8ae: mov rdx, rsi
    rdx = v3136;

    // 0x142a4b8b8: xor rdx, r8
    rdx = v3261;

    // 0x142a4b8bf: mov rcx, rdx
    rcx = v3283;

    // 0x142a4b8c6: mov r13, rdx
    r13 = v3283;

    // 0x142a4b901: xor rsi, rdx
    rsi = v3355;

    // 0x142a4b908: mov rcx, rsi
    rcx = v3364;

    // 0x142a4b90f: mov r13, rsi
    r13 = v3364;

    // 0x142a4b953: mov r12, qword ptr [rbp - 0x40]
    r12 = v2886;

    // 0x142a4b95a: sub rdi, rax
    rdi = v3482;

    // 0x142a4b961: add r9, rax
    r9 = v3498;

    // 0x142a4b964: imul rdi, qword ptr [rbp - 0x10]
    rdi = v3490;

    // 0x142a4b96c: mov r8, qword ptr [rbp - 0x138]
    r8 = v2673;

    // 0x142a4b973: mov rax, qword ptr [r8]
    rax = v2710;

    // 0x142a4b97d: mov rax, qword ptr [r8 + 8]
    rax = v2048;

    // 0x142a4b988: mov rax, qword ptr [r8 + 0x30]
    rax = v2050;

    // 0x142a4b99e: mov rax, qword ptr [r8 + 0x88]
    rax = v2058;

    // 0x142a4b9ac: mov rax, qword ptr [r8 + 0xc0]
    rax = v2390;

    // 0x142a4b9ba: mov rax, qword ptr [r8 + 0xe8]
    rax = v2051;

    // 0x142a4b9c5: mov rax, qword ptr [r8 + 0xf8]
    rax = v2053;

    // 0x142a4b9d3: mov rax, qword ptr [r8 + 0x100]
    rax = v2055;

    // 0x142a4b9fd: mov rax, qword ptr [r8 + 0x150]
    rax = v2403;

    // 0x142a4ba0b: mov rax, qword ptr [r8 + 0x170]
    rax = v2049;

    // 0x142a4ba19: mov rax, qword ptr [rbp - 0x20]
    rax = v2948;

    // 0x142a4ba36: mov r11, r9
    r11 = v3518;

    // 0x142a4baf8: add rdi, rdx
    rdi = v4008;

    // 0x142a4bb0f: mov r9, rdi
    r9 = v4027;

    // 0x142a4bc1e: mov rcx, rsi
    rcx = v4471;

    // 0x142a4bc2e: mov r8, rsi
    r8 = v4490;

    // 0x142a4bc89: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3645;

    // 0x142a4bcbe: add rcx, rdx
    rcx = v4679;

    // 0x142a4bcc1: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2991;

    // 0x142a4bcd5: add rdi, rax
    rdi = v4723;

    // 0x142a4bcd8: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3461;

    // 0x142a4bce0: sub rcx, rdx
    rcx = v4715;

    // 0x142a4bce3: add rdi, rdx
    rdi = v4731;

    // 0x142a4bce6: mov r15, qword ptr [rbp - 0x10]
    r15 = v2860;

    // 0x142a4bcea: imul rcx, r15
    rcx = v4745;

    // 0x142a4bcf1: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3699;

    // 0x142a4bcf8: mov r9, qword ptr [rbp - 0x120]
    r9 = v3136;

    // 0x142a4bd10: mov rax, rdx
    rax = v4775;

    // 0x142a4bd21: or rax, rcx
    rax = v4783;

    // 0x142a4bd2e: mov r14, r11
    r14 = v3716;

    // 0x142a4bd3c: sub rcx, rax
    rcx = v4840;

    // 0x142a4bd43: mov rdx, rcx
    rdx = v4850;

    // 0x142a4bd4d: sub r11, rax
    r11 = v4856;

    // 0x142a4bd50: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3037;

    // 0x142a4bd62: sub r11, rdx
    r11 = v4858;

    // 0x142a4bd65: mov rcx, r8
    rcx = v4870;

    // 0x142a4bd94: imul r11, r15
    r11 = v4879;

    // 0x142a4be3e: mov r12, qword ptr [rbp - 0x18]
    r12 = v2991;

    // 0x142a4be4a: mov r14, qword ptr [rbp - 0x28]
    r14 = v3461;

    // 0x142a4be52: sub rax, rcx
    rax = v5213;

    // 0x142a4be55: mov r13, qword ptr [rbp - 0x48]
    r13 = v2792;

    // 0x142a4be5c: add rdx, rcx
    rdx = v5237;

    // 0x142a4be5f: imul rax, r15
    rax = v5227;

    // 0x142a4bea8: mov rbx, rcx
    rbx = v5346;

    // 0x142a4bec3: mov rax, qword ptr [rbp - 0x38]
    rax = v4664;

    // 0x142a4bec7: add rax, qword ptr [rbp - 0x68]
    rax = v3606;

    // 0x142a4bed5: mov r8, rax
    r8 = v5386;

    // 0x142a4bed8: mov r10, rax
    r10 = v5386;

    // 0x142a4bedb: xor r8, rsi
    r8 = t1;

    // 0x142a4bede: imul r8, rsi
    r8 = t2;

    // 0x142a4bee2: mov rcx, r8
    rcx = v5407;

    // 0x142a4bee5: shr rcx, 0x3c
    rcx = t3;

    // 0x142a4bee9: mov rax, r8
    rax = v5407;

    // 0x142a4beec: shr rax, 0x20
    rax = t4;

    // 0x142a4bef0: shr rax, cl
    rax = t5;

    // 0x142a4bef3: xor rax, r8
    rax = t6;

    // 0x142a4bf00: mov r9, r10
    r9 = v5398;

    // 0x142a4bf03: mov r15, r10
    r15 = v5398;

    // 0x142a4bf06: xor r9, r8
    r9 = t7;

    // 0x142a4bf09: imul r9, r8
    r9 = t8;

    // 0x142a4bf0d: mov rcx, r9
    rcx = v5456;

    // 0x142a4bf10: shr rcx, 0x3c
    rcx = t9;

    // 0x142a4bf14: mov r10, r9
    r10 = v5456;

    // 0x142a4bf17: shr r10, 0x20
    r10 = t10;

    // 0x142a4bf1b: shr r10, cl
    r10 = t11;

    // 0x142a4bf1e: imul rax, rsi
    rax = t12;

    // 0x142a4bf22: xor r10, r9
    r10 = t13;

    // 0x142a4bf25: imul r10, r8
    r10 = t14;

    // 0x142a4bf29: xor r10, rax
    r10 = t15;

    // 0x142a4bf38: xor r11, r10
    r11 = t16;

    // 0x142a4bf3b: sete cl
    rcx = t17;

    // 0x142a4bf4c: mov r9, r15
    r9 = v5447;

    // 0x142a4bf4f: xor r9, r8
    r9 = t18;

    // 0x142a4bf52: imul r9, r8
    r9 = t19;

    // 0x142a4bf56: mov rcx, r9
    rcx = v5547;

    // 0x142a4bf59: shr rcx, 0x3c
    rcx = t20;

    // 0x142a4bf5d: mov rsi, r9
    rsi = v5547;

    // 0x142a4bf60: shr rsi, 0x20
    rsi = t21;

    // 0x142a4bf64: shr rsi, cl
    rsi = t22;

    // 0x142a4bf6a: xor rsi, r9
    rsi = t23;

    // 0x142a4bf6d: imul rsi, r8
    rsi = t24;

    // 0x142a4bf71: xor rsi, rax
    rsi = t25;

    // 0x142a4bf7e: mov rdi, r15
    rdi = v5447;

    // 0x142a4bf85: xor rdi, rdx
    rdi = t26;

    // 0x142a4bf88: imul rdi, rdx
    rdi = t27;

    // 0x142a4bf8c: mov rcx, rdi
    rcx = v5623;

    // 0x142a4bf8f: shr rcx, 0x3c
    rcx = t28;

    // 0x142a4bf93: mov r8, rdi
    r8 = v5623;

    // 0x142a4bf96: shr r8, 0x20
    r8 = t29;

    // 0x142a4bf9a: shr r8, cl
    r8 = t30;

    // 0x142a4bfa7: xor rcx, rsi
    rcx = t31;

    // 0x142a4bfaa: xor r8, rdi
    r8 = t32;

    // 0x142a4bfad: imul r8, rdx
    r8 = t33;

    // 0x142a4bfb1: xor r8, rax
    r8 = t34;

    // 0x142a4bfbe: xor rdx, r8
    rdx = t35;

    // 0x142a4bfc1: or rdx, rcx
    rdx = t36;

    // 0x142a4bfc4: or r11, rdx
    r11 = t37;

    // 0x142a4bfc7: setne cl
    rcx = t38;

    // 0x142a4bfca: or cl, r14b
    rcx = t38;

    // 0x142a4bfcd: movzx ecx, cl
    rcx = t39;

    // 0x142a4bfd7: mov rsi, r12
    rsi = v5376;

    // 0x142a4bfda: imul rsi, rcx
    rsi = t40;

    // 0x142a4bfde: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2915;

    // 0x142a4bfe2: sub rcx, rsi
    rcx = t41;

    // 0x142a4bfe5: add rsi, qword ptr [rbp - 0x20]
    rsi = t42;

    // 0x142a4bfe9: mov r10, qword ptr [rbp - 0x10]
    r10 = v2860;

    // 0x142a4bfed: imul rcx, r10
    rcx = v5734;

    // 0x142a4bfff: mov r12, qword ptr [rbp - 0x30]
    r12 = v2794;

    // 0x142a4c020: mov r11, r8
    r11 = v5789;

    // 0x142a4c061: mov r14, rsi
    r14 = v5848;

    // 0x142a4c07b: mov r8, r15
    r8 = v5447;

    // 0x142a4c07e: xor r8, rdi
    r8 = t43;

    // 0x142a4c081: imul r8, rdi
    r8 = t44;

    // 0x142a4c085: mov rcx, r8
    rcx = v5878;

    // 0x142a4c088: shr rcx, 0x3c
    rcx = t45;

    // 0x142a4c08c: mov r9, r8
    r9 = v5878;

    // 0x142a4c08f: shr r9, 0x20
    r9 = t46;

    // 0x142a4c093: shr r9, cl
    r9 = t47;

    // 0x142a4c0b1: xor r9, r8
    r9 = t48;

    // 0x142a4c0b4: imul r9, rdi
    r9 = t49;

    // 0x142a4c0b8: xor r9, rax
    r9 = t50;

    // 0x142a4c0bb: imul r11, r10
    r11 = v5797;

    // 0x142a4c0c6: imul r14, r10
    r14 = v5856;

    // 0x142a4c0db: add rax, r9
    rax = t51;

    // 0x142a4c0de: mov r11, r9
    r11 = v5947;

    // 0x142a4c0ed: sete sil
    rsi = t52;

    // 0x142a4c0fb: mov r9, rbx
    r9 = v5756;

    // 0x142a4c0fe: mov r8, rbx
    r8 = v5756;

    // 0x142a4c108: mov rcx, r8
    rcx = v6036;

    // 0x142a4c10f: mov rdx, r8
    rdx = v6036;

    // 0x142a4c119: mov r10, qword ptr [rbp - 0x18]
    r10 = v5523;

    // 0x142a4c11d: and r10d, esi
    r10 = t53;

    // 0x142a4c131: mov rdi, rbx
    rdi = v5756;

    // 0x142a4c13b: mov rcx, rdi
    rcx = v6097;

    // 0x142a4c142: mov r8, rdi
    r8 = v6097;

    // 0x142a4c153: imul rax, r10
    rax = t54;

    // 0x142a4c157: mov rbx, r10
    rbx = v6068;

    // 0x142a4c185: mov r10, r9
    r10 = v6025;

    // 0x142a4c188: mov r8, r9
    r8 = v6025;

    // 0x142a4c192: mov rcx, r8
    rcx = v6197;

    // 0x142a4c199: mov r9, r8
    r9 = v6197;

    // 0x142a4c1d2: mov r9, r10
    r9 = v6186;

    // 0x142a4c1d5: mov r14, r10
    r14 = v6186;

    // 0x142a4c1e6: mov rcx, r9
    rcx = v6291;

    // 0x142a4c1ed: mov r10, r9
    r10 = v6291;

    // 0x142a4c221: mov r9, rcx
    r9 = v6370;

    // 0x142a4c232: mov rdi, r14
    rdi = v6271;

    // 0x142a4c23c: mov rcx, rdi
    rcx = v6401;

    // 0x142a4c243: mov r8, rdi
    r8 = v6401;

    // 0x142a4c266: add r11, r8
    r11 = t55;

    // 0x142a4c270: mov rcx, r11
    rcx = v6469;

    // 0x142a4c273: sub rcx, rax
    rcx = t56;

    // 0x142a4c280: add r15, rcx
    r15 = t57;

    // 0x142a4c28d: mov r8, qword ptr [rbp - 0x130]
    r8 = v3699;

    // 0x142a4c294: mov rsi, r8
    rsi = v6510;

    // 0x142a4c297: xor rsi, rdx
    rsi = v6508;

    // 0x142a4c29e: mov rcx, rsi
    rcx = v6521;

    // 0x142a4c2a5: mov rdi, rsi
    rdi = v6521;

    // 0x142a4c2b3: add r15, rax
    r15 = v6137;

    // 0x142a4c2c7: mov rsi, r8
    rsi = v6510;

    // 0x142a4c2ca: xor rsi, rdx
    rsi = v6573;

    // 0x142a4c2d1: mov rcx, rsi
    rcx = v6584;

    // 0x142a4c2d8: mov rax, rsi
    rax = v6584;

    // 0x142a4c2f6: mov rsi, r8
    rsi = v6510;

    // 0x142a4c2f9: mov r9, r8
    r9 = v6510;

    // 0x142a4c2fc: xor rsi, rdx
    rsi = v6631;

    // 0x142a4c303: mov rcx, rsi
    rcx = v6644;

    // 0x142a4c30a: mov r8, rsi
    r8 = v6644;

    // 0x142a4c338: or rax, rcx
    rax = v6675;

    // 0x142a4c345: mov rsi, r9
    rsi = v6635;

    // 0x142a4c348: mov r14, r9
    r14 = v6635;

    // 0x142a4c34b: xor rsi, rdx
    rsi = v6716;

    // 0x142a4c352: mov rcx, rsi
    rcx = v6729;

    // 0x142a4c359: mov r8, rsi
    r8 = v6729;

    // 0x142a4c384: sub r12, r15
    r12 = t58;

    // 0x142a4c387: mov r9, qword ptr [rbp - 0x28]
    r9 = v3461;

    // 0x142a4c392: or rcx, rax
    rcx = v6709;

    // 0x142a4c3a7: mov rdx, r14
    rdx = v6720;

    // 0x142a4c3aa: xor rdx, rax
    rdx = v6821;

    // 0x142a4c3b1: mov rcx, rdx
    rcx = v6832;

    // 0x142a4c3b8: mov rsi, rdx
    rsi = v6832;

    // 0x142a4c3d3: mov rax, rsi
    rax = v6872;

    // 0x142a4c3d6: sub rax, r15
    rax = t59;

    // 0x142a4c3d9: sub rax, r12
    rax = v6892;

    // 0x142a4c3e6: add rbx, rax
    rbx = t60;

    // 0x142a4c3f3: mov r11, qword ptr [rbp - 0x110]
    r11 = v3567;

    // 0x142a4c3fa: mov rsi, r11
    rsi = v6920;

    // 0x142a4c404: mov rcx, rsi
    rcx = v6931;

    // 0x142a4c40b: mov rdx, rsi
    rdx = v6931;

    // 0x142a4c41f: mov r8, r11
    r8 = v6920;

    // 0x142a4c429: mov rcx, r8
    rcx = v6971;

    // 0x142a4c430: mov r13, r8
    r13 = v6971;

    // 0x142a4c462: mov rdi, r11
    rdi = v6920;

    // 0x142a4c46c: mov rcx, rdi
    rcx = v7049;

    // 0x142a4c473: mov r8, rdi
    r8 = v7049;

    // 0x142a4c49f: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3528;

    // 0x142a4c4a6: lea r14, [r15 + rsi]
    r14 = t61;

    // 0x142a4c4b5: add r14, r13
    r14 = v7129;

    // 0x142a4c4cb: mov rax, r11
    rax = v6920;

    // 0x142a4c4d5: mov rcx, rax
    rcx = v7179;

    // 0x142a4c4dc: mov rdi, rax
    rdi = v7179;

    // 0x142a4c502: mov r8, rcx
    r8 = v7243;

    // 0x142a4c50f: mov rdi, r11
    rdi = v6920;

    // 0x142a4c519: mov rcx, rdi
    rcx = v7258;

    // 0x142a4c51c: mov r9, rdi
    r9 = v7258;

    // 0x142a4c53b: sub rdi, r15
    rdi = t62;

    // 0x142a4c53e: sub rdi, r12
    rdi = v7323;

    // 0x142a4c541: sub rdi, rbx
    rdi = v7331;

    // 0x142a4c54e: add r10, rdi
    r10 = t63;

    // 0x142a4c555: add r13, r15
    r13 = v6554;

    // 0x142a4c558: add r13, r10
    r13 = v7361;

    // 0x142a4c565: sub rbx, r13
    rbx = t64;

    // 0x142a4c572: mov r11, qword ptr [rbp - 0x88]
    r11 = v3580;

    // 0x142a4c579: mov rax, r11
    rax = v7389;

    // 0x142a4c57c: xor rax, r9
    rax = t65;

    // 0x142a4c57f: imul rax, r9
    rax = t66;

    // 0x142a4c583: mov rcx, rax
    rcx = v7400;

    // 0x142a4c586: shr rcx, 0x3c
    rcx = t67;

    // 0x142a4c58a: mov r13, rax
    r13 = v7400;

    // 0x142a4c58d: shr r13, 0x20
    r13 = t68;

    // 0x142a4c591: shr r13, cl
    r13 = t69;

    // 0x142a4c594: xor r13, rax
    r13 = t70;

    // 0x142a4c5a1: mov rdx, r11
    rdx = v7389;

    // 0x142a4c5a4: xor rdx, r8
    rdx = t71;

    // 0x142a4c5a7: imul rdx, r8
    rdx = t72;

    // 0x142a4c5ab: mov rcx, rdx
    rcx = v7447;

    // 0x142a4c5ae: shr rcx, 0x3c
    rcx = t73;

    // 0x142a4c5b2: mov rax, rdx
    rax = v7447;

    // 0x142a4c5b5: shr rax, 0x20
    rax = t74;

    // 0x142a4c5b9: shr rax, cl
    rax = t75;

    // 0x142a4c5bc: imul r13, r9
    r13 = t76;

    // 0x142a4c5c0: xor rax, rdx
    rax = t77;

    // 0x142a4c5c3: imul rax, r8
    rax = t78;

    // 0x142a4c5c7: xor rax, r13
    rax = t79;

    // 0x142a4c5d4: mov r8, r11
    r8 = v7389;

    // 0x142a4c5d7: xor r8, rdx
    r8 = t80;

    // 0x142a4c5da: imul r8, rdx
    r8 = t81;

    // 0x142a4c5de: mov rcx, r8
    rcx = v7509;

    // 0x142a4c5e1: shr rcx, 0x3c
    rcx = t82;

    // 0x142a4c5e5: mov r9, r8
    r9 = v7509;

    // 0x142a4c5e8: shr r9, 0x20
    r9 = t83;

    // 0x142a4c5ec: shr r9, cl
    r9 = t84;

    // 0x142a4c5f9: xor rcx, rax
    rcx = t85;

    // 0x142a4c5fc: xor r9, r8
    r9 = t86;

    // 0x142a4c5ff: imul r9, rdx
    r9 = t87;

    // 0x142a4c603: xor r9, r13
    r9 = t88;

    // 0x142a4c610: xor rdx, r9
    rdx = t89;

    // 0x142a4c613: or rdx, rcx
    rdx = t90;

    // 0x142a4c620: mov r8, r11
    r8 = v7389;

    // 0x142a4c623: xor r8, rax
    r8 = t91;

    // 0x142a4c626: imul r8, rax
    r8 = t92;

    // 0x142a4c62a: mov rcx, r8
    rcx = v7592;

    // 0x142a4c62d: shr rcx, 0x3c
    rcx = t93;

    // 0x142a4c631: mov r9, r8
    r9 = v7592;

    // 0x142a4c634: shr r9, 0x20
    r9 = t94;

    // 0x142a4c638: shr r9, cl
    r9 = t95;

    // 0x142a4c63b: xor r9, r8
    r9 = t96;

    // 0x142a4c63e: imul r9, rax
    r9 = t97;

    // 0x142a4c642: xor r9, r13
    r9 = t98;

    // 0x142a4c64f: xor rax, r9
    rax = t99;

    // 0x142a4c652: add r14, r10
    r14 = v7144;

    // 0x142a4c655: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2794;

    // 0x142a4c659: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2860;

    // 0x142a4c65f: imul rbx, rcx
    rbx = v7379;

    // 0x142a4c663: mov r8, rcx
    r8 = v7660;

    // 0x142a4c66a: add r14, rbx
    r14 = t100;

    // 0x142a4c66f: or rax, rdx
    rax = t101;

    // 0x142a4c672: sete cl
    rcx = t102;

    // 0x142a4c675: mov rdx, rcx
    rdx = v7706;

    // 0x142a4c682: xor r11, rdi
    r11 = t103;

    // 0x142a4c685: imul r11, rdi
    r11 = t104;

    // 0x142a4c689: mov rcx, r11
    rcx = v7719;

    // 0x142a4c68c: shr rcx, 0x3c
    rcx = t105;

    // 0x142a4c690: mov r9, r11
    r9 = v7719;

    // 0x142a4c693: shr r9, 0x20
    r9 = t106;

    // 0x142a4c697: shr r9, cl
    r9 = t107;

    // 0x142a4c69a: and edx, esi
    rdx = t108;

    // 0x142a4c69c: xor r9, r11
    r9 = t109;

    // 0x142a4c69f: imul r9, rdi
    r9 = t110;

    // 0x142a4c6a3: xor r9, r13
    r9 = t111;

    // 0x142a4c6ad: mov rax, r9
    rax = v7767;

    // 0x142a4c6b0: sub rax, r15
    rax = t112;

    // 0x142a4c6b3: sub rax, r12
    rax = v7787;

    // 0x142a4c6b6: sub rax, qword ptr [rbp - 0xb0]
    rax = v7795;

    // 0x142a4c6bd: sub rax, r10
    rax = v7803;

    // 0x142a4c6c0: sub rax, rbx
    rax = t113;

    // 0x142a4c6cd: add rcx, rax
    rcx = t114;

    // 0x142a4c6d0: mov r11, rdx
    r11 = v7749;

    // 0x142a4c6d3: imul rcx, rdx
    rcx = t115;

    // 0x142a4c6d7: add rcx, r14
    rcx = t116;

    // 0x142a4c6eb: mov rax, qword ptr [rbp - 0xd0]
    rax = v3554;

    // 0x142a4c6f2: imul rcx, rax
    rcx = t117;

    // 0x142a4c6f6: imul rcx, rdx
    rcx = t118;

    // 0x142a4c6fa: add rcx, rax
    rcx = t119;

    // 0x142a4c704: mov rax, qword ptr [rbp - 0xa8]
    rax = v5713;

    // 0x142a4c70b: or al, byte ptr [rbp - 0x98]
    rax = t120;

    // 0x142a4c711: mov cl, byte ptr [rbp - 0x54]
    rcx = t121;

    // 0x142a4c714: or cl, byte ptr [rbp - 0x90]
    rcx = t121;

    // 0x142a4c71a: or cl, al
    rcx = t122;

    // 0x142a4c71c: mov r14, qword ptr [rbp - 0x28]
    r14 = v3461;

    // 0x142a4c728: movzx ecx, cl
    rcx = t123;

    // 0x142a4c72f: and r9d, ecx
    r9 = t124;

    // 0x142a4c740: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3606;

    // 0x142a4c744: imul rcx, rdx
    rcx = t125;

    // 0x142a4c748: mov rdi, r8
    rdi = v7671;

    // 0x142a4c74b: mov r13, qword ptr [rbp - 0x20]
    r13 = v7287;

    // 0x142a4c74f: or rdi, r13
    rdi = v7960;

    // 0x142a4c759: or r9, rdi
    r9 = t126;

    // 0x142a4c75c: imul r9, rdx
    r9 = t127;

    // 0x142a4c760: mov rdi, rdx
    rdi = v7954;

    // 0x142a4c76d: imul rdx, r9
    rdx = t128;

    // 0x142a4c771: add rdx, rcx
    rdx = t129;

    // 0x142a4c77e: imul rcx, rdi
    rcx = t130;

    // 0x142a4c782: imul r9, rax
    r9 = t131;

    // 0x142a4c786: add r9, rcx
    r9 = t132;

    // 0x142a4c789: imul r9, r11
    r9 = t133;

    // 0x142a4c78d: add r9, rdx
    r9 = t134;

    // 0x142a4c7a1: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5346;

    // 0x142a4c7c4: mov r10, qword ptr [rbp - 0x38]
    r10 = v5447;

    // 0x142a4c7c8: mov rsi, r10
    rsi = v8066;

    // 0x142a4c7cb: xor rsi, rdx
    rsi = t135;

    // 0x142a4c7ce: imul rsi, rdx
    rsi = t136;

    // 0x142a4c7d2: mov rcx, rsi
    rcx = v8077;

    // 0x142a4c7d5: shr rcx, 0x3c
    rcx = t137;

    // 0x142a4c7d9: mov r15, rsi
    r15 = v8077;

    // 0x142a4c7dc: shr r15, 0x20
    r15 = t138;

    // 0x142a4c7e0: shr r15, cl
    r15 = t139;

    // 0x142a4c7e3: xor r15, rsi
    r15 = t140;

    // 0x142a4c7f0: xor r10, rsi
    r10 = t141;

    // 0x142a4c7f3: imul r10, rsi
    r10 = t142;

    // 0x142a4c7f7: mov rcx, r10
    rcx = v8122;

    // 0x142a4c7fa: shr rcx, 0x3c
    rcx = t143;

    // 0x142a4c7fe: mov r9, r10
    r9 = v8122;

    // 0x142a4c801: shr r9, 0x20
    r9 = t144;

    // 0x142a4c805: shr r9, cl
    r9 = t145;

    // 0x142a4c808: imul r15, rdx
    r15 = t146;

    // 0x142a4c80c: xor r9, r10
    r9 = t147;

    // 0x142a4c80f: imul r9, rsi
    r9 = t148;

    // 0x142a4c813: mov r10, r9
    r10 = v8162;

    // 0x142a4c81a: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2794;

    // 0x142a4c828: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3632;

    // 0x142a4c82f: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3541;

    // 0x142a4c836: sub rsi, rdx
    rsi = t149;

    // 0x142a4c83f: or rcx, r11
    rcx = v7837;

    // 0x142a4c84d: imul rsi, rcx
    rsi = t150;

    // 0x142a4c851: add rsi, rdx
    rsi = t151;

    // 0x142a4c85b: mov ecx, r10d
    rcx = t152;

    // 0x142a4c85e: xor ecx, r15d
    rcx = t153;

    // 0x142a4c864: xor ecx, 0x5c42c61b
    rcx = t154;

    // 0x142a4c86a: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5267;

    // 0x142a4c871: add edx, ecx
    rdx = t155;

    // 0x142a4c873: add edx, 0xac69db33
    rdx = t156;

    // 0x142a4c879: add ecx, 0xac69db33
    rcx = t157;

    // 0x142a4c884: and edx, esi
    rdx = t158;

    // 0x142a4c886: shr ecx, 0x13
    rcx = t159;

    // 0x142a4c88f: adc cx, word ptr [rbp - 0xc0]
    rcx = t160;

    // 0x142a4c896: shl ecx, 0x13
    rcx = t161;

    // 0x142a4c899: or ecx, edx
    rcx = t162;

    // 0x142a4c8a5: imul rsi, rcx
    rsi = t163;

    // 0x142a4c8b3: imul rdx, rcx
    rdx = t164;

    // 0x142a4c8b7: add rsi, rax
    rsi = t165;

    // 0x142a4c8ba: imul rsi, qword ptr [rbp - 0x18]
    rsi = t166;

    // 0x142a4c8bf: add r8, rsi
    r8 = t167;

    // 0x142a4c8c2: sub rax, rsi
    rax = t168;

    // 0x142a4c8c5: add rdx, rax
    rdx = t169;

    // 0x142a4c8d2: mov r10, qword ptr [rbp - 0x108]
    r10 = v3022;

    // 0x142a4c8dd: add rsi, rax
    rsi = v8402;

    // 0x142a4c92c: add r9, rax
    r9 = v8402;

    // 0x142a4c92f: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3037;

    // 0x142a4c933: lea rdi, [rax + rcx]
    rdi = v8402;

    // 0x142a4c937: lea rcx, [r12 + rax]
    rcx = t170;

    // 0x142a4c93b: add rax, r10
    rax = v8402;

    // 0x142a4c943: add r8, rdx
    r8 = v8394;

    // 0x142a4c946: sub rsi, rdx
    rsi = v8426;

    // 0x142a4c949: sub r9, rdx
    r9 = v8524;

    // 0x142a4c94c: sub rdi, rdx
    rdi = v8534;

    // 0x142a4c94f: sub rcx, rdx
    rcx = v8536;

    // 0x142a4c952: sub rax, rdx
    rax = v8538;

    // 0x142a4c959: add r8, rsi
    r8 = v8550;

    // 0x142a4c95c: sub r9, rsi
    r9 = v8566;

    // 0x142a4c95f: sub rdi, rsi
    rdi = v8574;

    // 0x142a4c962: sub rcx, rsi
    rcx = v8582;

    // 0x142a4c965: sub rax, rsi
    rax = v8590;

    // 0x142a4c96d: add r8, r9
    r8 = v8602;

    // 0x142a4c970: sub rdi, r9
    rdi = v8618;

    // 0x142a4c973: sub rcx, r9
    rcx = v8626;

    // 0x142a4c976: sub rax, r9
    rax = v8634;

    // 0x142a4c97d: add r8, rdi
    r8 = v8646;

    // 0x142a4c980: sub rcx, rdi
    rcx = v8662;

    // 0x142a4c983: sub rax, rdi
    rax = v8670;

    // 0x142a4c986: imul rcx, qword ptr [rbp - 0x40]
    rcx = v8690;

    // 0x142a4c98b: add r8, rcx
    r8 = t171;

    // 0x142a4c98e: sub rax, rcx
    rax = t172;

    // 0x142a4c991: imul rax, r11
    rax = t173;

    // 0x142a4c995: add rax, r8
    rax = t174;

    // 0x142a4c99f: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3821;

    // 0x142a4c9a6: add rdx, rdx
    rdx = v8749;

    // 0x142a4c9a9: mov r12, qword ptr [rbp - 0xe8]
    r12 = v3714;

    // 0x142a4c9b0: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3801;

    // 0x142a4c9bb: mov rcx, rax
    rcx = v8763;

    // 0x142a4c9be: sub rcx, rdx
    rcx = v8765;

    // 0x142a4c9e0: or rcx, rdx
    rcx = v8808;

    // 0x142a4ca04: mov edx, dword ptr [rbp - 0x68]
    rdx = t153;

    // 0x142a4ca07: mov r8d, edx
    r8 = t153;

    // 0x142a4ca0a: xor r8b, 0xce
    r8 = t175;

    // 0x142a4ca0e: add r8b, cl
    r8 = t176;

    // 0x142a4ca11: mov ecx, edx
    rcx = t153;

    // 0x142a4ca13: xor cl, 0x9d
    rcx = t177;

    // 0x142a4ca16: add cl, 0xc7
    rcx = t178;

    // 0x142a4ca19: add r8b, 0x3c
    r8 = t179;

    // 0x142a4ca1d: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3731;

    // 0x142a4ca24: lea edi, [rcx + r10]
    rdi = t180;

    // 0x142a4ca28: mov ebx, edi
    rbx = t180;

    // 0x142a4ca2a: lea edx, [rdi + r8]
    rdx = t181;

    // 0x142a4ca2e: or dil, r8b
    rdi = t182;

    // 0x142a4ca31: mov r9d, edx
    r9 = t181;

    // 0x142a4ca34: sub dl, dil
    rdx = t183;

    // 0x142a4ca37: and bl, 0x1f
    rbx = t184;

    // 0x142a4ca3a: mov r13d, r8d
    r13 = t185;

    // 0x142a4ca3d: and r13b, 0x1f
    r13 = t186;

    // 0x142a4ca41: and r9b, 0x1f
    r9 = t187;

    // 0x142a4ca45: shr cl, 5
    rcx = t188;

    // 0x142a4ca48: mov r14d, r8d
    r14 = t189;

    // 0x142a4ca4b: shr r14b, 5
    r14 = t190;

    // 0x142a4ca52: adc cl, 0
    rcx = t191;

    // 0x142a4ca55: mov edi, ecx
    rdi = t192;

    // 0x142a4ca57: or dil, r14b
    rdi = t193;

    // 0x142a4ca5d: adc cl, r14b
    rcx = t194;

    // 0x142a4ca60: and dl, 0x1f
    rdx = t195;

    // 0x142a4ca66: sbb cl, dil
    rcx = t196;

    // 0x142a4ca69: shl cl, 5
    rcx = t197;

    // 0x142a4ca6c: or cl, dl
    rcx = t198;

    // 0x142a4ca6e: mov r9, r12
    r9 = v8759;

    // 0x142a4ca7b: mov rdi, r12
    rdi = v8759;

    // 0x142a4ca7e: add rdi, rdx
    rdi = v9047;

    // 0x142a4ca81: mov r9, rdi
    r9 = v9065;

    // 0x142a4ca84: sub r9, rcx
    r9 = v9073;

    // 0x142a4ca87: sub r9, rcx
    r9 = v9075;

    // 0x142a4caa2: or r9, r10
    r9 = v9131;

    // 0x142a4cac1: add r10, rax
    r10 = v8839;

    // 0x142a4cac9: add rsi, r10
    rsi = v9165;

    // 0x142a4cacc: sub rax, r10
    rax = v8839;

    // 0x142a4cacf: add rdi, rax
    rdi = v9177;

    // 0x142a4cadc: mov rbx, qword ptr [rbp - 0x118]
    rbx = v3619;

    // 0x142a4cae3: imul r10, rbx
    r10 = t199;

    // 0x142a4cae7: add r10, rax
    r10 = v9197;

    // 0x142a4caf4: imul r9, rbx
    r9 = t200;

    // 0x142a4caf8: add r9, rax
    r9 = v9211;

    // 0x142a4cb05: imul r11, rbx
    r11 = t201;

    // 0x142a4cb09: add r11, rax
    r11 = v9225;

    // 0x142a4cb0c: add rax, rbx
    rax = v9195;

    // 0x142a4cb14: add rsi, rdi
    rsi = v9245;

    // 0x142a4cb17: sub r10, rdi
    r10 = v9201;

    // 0x142a4cb1a: sub r9, rdi
    r9 = v9215;

    // 0x142a4cb1d: sub r11, rdi
    r11 = v9229;

    // 0x142a4cb20: sub rax, rdi
    rax = v9237;

    // 0x142a4cb28: add rsi, r10
    rsi = v9289;

    // 0x142a4cb2b: sub r9, r10
    r9 = v9265;

    // 0x142a4cb2e: sub r11, r10
    r11 = v9273;

    // 0x142a4cb31: sub rax, r10
    rax = v9281;

    // 0x142a4cb39: add rsi, r9
    rsi = v9325;

    // 0x142a4cb3c: sub r11, r9
    r11 = v9309;

    // 0x142a4cb3f: sub rax, r9
    rax = v9317;

    // 0x142a4cb47: add rsi, r11
    rsi = v9353;

    // 0x142a4cb4a: sub rax, r11
    rax = v9345;

    // 0x142a4cb4d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7837;

    // 0x142a4cb51: or rdi, qword ptr [rbp - 0x40]
    rdi = t202;

    // 0x142a4cb5c: imul rax, rdi
    rax = t203;

    // 0x142a4cb60: add rax, rsi
    rax = v9393;

    // 0x142a4cb6f: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4870;

    // 0x142a4cb7c: or rsi, rdi
    rsi = v9420;

    // 0x142a4cba9: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8162;

    // 0x142a4cbad: xor rdi, r15
    rdi = t204;

    // 0x142a4cbba: xor rsi, rdi
    rsi = t205;

    // 0x142a4cbbd: mov r9, rdi
    r9 = v9472;

    // 0x142a4cbca: add rdi, rsi
    rdi = t206;

    // 0x142a4cbd2: lea esi, [rdi + r8]
    rsi = t207;

    // 0x142a4cbd6: or r8b, dil
    r8 = t179;

    // 0x142a4cbd9: mov ebx, esi
    rbx = t207;

    // 0x142a4cbdb: sub sil, r8b
    rsi = t208;

    // 0x142a4cbde: and bl, 0x1f
    rbx = t209;

    // 0x142a4cbe6: or al, r14b
    rax = t210;

    // 0x142a4cbec: adc r14b, dil
    r14 = t190;

    // 0x142a4cbef: and sil, 0x1f
    rsi = t208;

    // 0x142a4cbf6: sbb r14b, al
    r14 = t211;

    // 0x142a4cbf9: shl r14b, 5
    r14 = t212;

    // 0x142a4cbfd: or r14b, sil
    r14 = t212;

    // 0x142a4cc15: xor rax, r9
    rax = t213;

    // 0x142a4cc22: add rsi, rax
    rsi = t214;

    // 0x142a4cc25: mov rdi, rsi
    rdi = v9626;

    // 0x142a4cc39: xor rsi, r9
    rsi = t215;

    // 0x142a4cc42: add r10, rsi
    r10 = t216;

    // 0x142a4cc5a: mov esi, dword ptr [rbp - 0x68]
    rsi = t153;

    // 0x142a4cc5d: mov r8d, esi
    r8 = t153;

    // 0x142a4cc60: xor r8d, 0x52e260a2
    r8 = t217;

    // 0x142a4cc6e: add r8d, 0xba07d3c2
    r8 = t218;

    // 0x142a4cc79: shr r8d, 0x13
    r8 = t219;

    // 0x142a4cc87: and rdi, r15
    rdi = t220;

    // 0x142a4cc91: mov r8d, esi
    r8 = t153;

    // 0x142a4cc94: mov r12d, esi
    r12 = t153;

    // 0x142a4cc97: xor r8d, 0x7750fb5
    r8 = t221;

    // 0x142a4cc9e: lea esi, [r8 - 0x412cc63f]
    rsi = t222;

    // 0x142a4cca5: mov edi, esi
    rdi = t222;

    // 0x142a4ccad: and edi, r14d
    rdi = t223;

    // 0x142a4ccb0: mov r9, r10
    r9 = v9658;

    // 0x142a4ccb3: and r9, r15
    r9 = t224;

    // 0x142a4ccdf: shr r10, 0x12
    r10 = t225;

    // 0x142a4cce8: and r10, rax
    r10 = t226;

    // 0x142a4ccf6: add r10, rdx
    r10 = v9905;

    // 0x142a4ccfd: add r10, rcx
    r10 = v9936;

    // 0x142a4cd00: lea edx, [r10 + r8]
    rdx = t221;

    // 0x142a4cd04: add edx, 0xbed339c1
    rdx = t227;

    // 0x142a4cd0a: mov eax, edx
    rax = t227;

    // 0x142a4cd0c: and eax, r14d
    rax = t228;

    // 0x142a4cd16: mov ecx, r12d
    rcx = t153;

    // 0x142a4cd19: xor cl, 0x33
    rcx = t229;

    // 0x142a4cd1c: add cl, 0x26
    rcx = t230;

    // 0x142a4cd1f: shr esi, 0x13
    rsi = t231;

    // 0x142a4cd28: adc r10w, si
    r10 = t232;

    // 0x142a4cd2c: mov r14d, r10d
    r14 = t233;

    // 0x142a4cd2f: shl r14d, 0x13
    r14 = t234;

    // 0x142a4cd33: or r14d, eax
    r14 = t235;

    // 0x142a4cd36: shr r14d, cl
    r14 = t236;

    // 0x142a4cd39: lea ebx, [r14 + rdx]
    rbx = t237;

    // 0x142a4cd3d: and edx, r14d
    rdx = t238;

    // 0x142a4cd40: add edx, edx
    rdx = t239;

    // 0x142a4cd42: mov ecx, r12d
    rcx = t153;

    // 0x142a4cd45: xor cl, 0xfa
    rcx = t240;

    // 0x142a4cd48: add cl, 0xea
    rcx = t241;

    // 0x142a4cd4b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2794;

    // 0x142a4cd60: shl r11d, cl
    r11 = t242;

    // 0x142a4cd66: sub ebx, edx
    rbx = t243;

    // 0x142a4cd6d: mov r15d, ebx
    r15 = t243;

    // 0x142a4cd70: and r15d, edi
    r15 = t244;

    // 0x142a4cd73: and edi, r11d
    rdi = t245;

    // 0x142a4cd76: mov edx, r11d
    rdx = t242;

    // 0x142a4cd7e: and edx, ecx
    rdx = t246;

    // 0x142a4cd80: mov r13d, edx
    r13 = t246;

    // 0x142a4cd83: mov esi, ebx
    rsi = t243;

    // 0x142a4cd85: mov r8d, ebx
    r8 = t243;

    // 0x142a4cd88: and esi, ecx
    rsi = t247;

    // 0x142a4cd8a: shr r15d, 9
    r15 = t248;

    // 0x142a4cd8e: mov r9d, r11d
    r9 = t242;

    // 0x142a4cd91: shr r9d, 0x12
    r9 = t249;

    // 0x142a4cd95: mov eax, r15d
    rax = t248;

    // 0x142a4cd98: mov r12d, r15d
    r12 = t248;

    // 0x142a4cd9b: imul r15d, r9d
    r15 = t250;

    // 0x142a4cd9f: and r9d, ecx
    r9 = t251;

    // 0x142a4cda2: imul r9d, esi
    r9 = t252;

    // 0x142a4cda6: mov ecx, esi
    rcx = t247;

    // 0x142a4cdae: imul esi, edx
    rsi = t253;

    // 0x142a4cdb1: shr edi, 9
    rdi = t254;

    // 0x142a4cdb4: imul ecx, edi
    rcx = t255;

    // 0x142a4cdb7: mov edx, ecx
    rdx = t255;

    // 0x142a4cdb9: shl edx, 9
    rdx = t256;

    // 0x142a4cdbc: imul eax, r13d
    rax = t257;

    // 0x142a4cdc3: mov ebx, eax
    rbx = t257;

    // 0x142a4cdc5: shl ebx, 9
    rbx = t258;

    // 0x142a4cdc8: add ebx, esi
    rbx = t259;

    // 0x142a4cdca: mov eax, ebx
    rax = t259;

    // 0x142a4cdcc: add ebx, edx
    rbx = t260;

    // 0x142a4cdd3: and eax, edx
    rax = t261;

    // 0x142a4cdd8: and edx, ebx
    rdx = t262;

    // 0x142a4cddd: mov eax, r8d
    rax = t243;

    // 0x142a4cde0: and ebx, r8d
    rbx = t263;

    // 0x142a4cde3: add ebx, ebx
    rbx = t264;

    // 0x142a4cde9: sub r8d, ebx
    r8 = t265;

    // 0x142a4cdec: mov ebx, r14d
    rbx = t236;

    // 0x142a4cdf4: and ebx, edx
    rbx = t266;

    // 0x142a4cdf9: mov r13d, eax
    r13 = t243;

    // 0x142a4cdfc: and r13d, edx
    r13 = t267;

    // 0x142a4cdff: imul r12d, edi
    r12 = t268;

    // 0x142a4ce0a: shr ecx, 9
    rcx = t269;

    // 0x142a4ce13: mov edx, r11d
    rdx = t242;

    // 0x142a4ce16: shr edx, 0x1b
    rdx = t270;

    // 0x142a4ce19: imul edx, eax
    rdx = t271;

    // 0x142a4ce1c: mov r12d, dword ptr [rbp - 0x4c]
    r12 = t257;

    // 0x142a4ce20: shr r12d, 9
    r12 = t272;

    // 0x142a4ce29: seta al
    rax = t273;

    // 0x142a4ce2f: mov rax, qword ptr [rbp - 0x90]
    rax = v9977;

    // 0x142a4ce36: shr eax, 0x12
    rax = t274;

    // 0x142a4ce39: lea ecx, [rax + r10*2]
    rcx = t275;

    // 0x142a4ce3d: mov esi, r14d
    rsi = t236;

    // 0x142a4ce40: shr r14d, 0x12
    r14 = t276;

    // 0x142a4ce44: and r14d, ecx
    r14 = t277;

    // 0x142a4ce47: mov ecx, r13d
    rcx = t267;

    // 0x142a4ce4a: shr ecx, 0x12
    rcx = t278;

    // 0x142a4ce4d: shr esi, 0x13
    rsi = t279;

    // 0x142a4ce50: mov eax, dword ptr [rbp - 0x70]
    rax = t280;

    // 0x142a4ce56: adc r14w, 0
    r14 = t281;

    // 0x142a4ce5d: adc si, r10w
    rsi = t282;

    // 0x142a4ce61: sub esi, r14d
    rsi = t283;

    // 0x142a4ce64: lea r14d, [rcx + rsi*2]
    r14 = t284;

    // 0x142a4ce6d: and eax, r14d
    rax = t285;

    // 0x142a4ce70: imul eax, dword ptr [rbp - 0x144]
    rax = t286;

    // 0x142a4ce77: mov ecx, eax
    rcx = t286;

    // 0x142a4ce79: mov eax, r14d
    rax = t284;

    // 0x142a4ce7c: and eax, 0x3fff
    rax = t287;

    // 0x142a4ce81: imul edi, eax
    rdi = t288;

    // 0x142a4ce84: shr eax, 9
    rax = t289;

    // 0x142a4ce87: imul eax, r11d
    rax = t290;

    // 0x142a4ce8b: add edx, r15d
    rdx = t291;

    // 0x142a4ce8e: add edx, edi
    rdx = t292;

    // 0x142a4ce90: add edx, eax
    rdx = t293;

    // 0x142a4ce92: add r9d, dword ptr [rbp - 0x14c]
    r9 = t294;

    // 0x142a4ce99: add r9d, dword ptr [rbp - 0x148]
    r9 = t295;

    // 0x142a4cea0: add r9d, r12d
    r9 = t296;

    // 0x142a4cea3: shl edx, 9
    rdx = t297;

    // 0x142a4cea6: mov eax, dword ptr [rbp - 0x50]
    rax = t262;

    // 0x142a4ceac: adc r9d, dword ptr [rbp - 0x4c]
    r9 = t298;

    // 0x142a4ceb0: add edx, ecx
    rdx = t299;

    // 0x142a4ceb2: add edx, r9d
    rdx = t300;

    // 0x142a4ceb5: mov ebx, edx
    rbx = t300;

    // 0x142a4ceb7: shl ebx, 0x12
    rbx = t301;

    // 0x142a4ceba: or ebx, eax
    rbx = t302;

    // 0x142a4cebc: mov rax, qword ptr [rbp - 0x30]
    rax = v2794;

    // 0x142a4cec8: xor cl, byte ptr [rbp - 0x68]
    rcx = t303;

    // 0x142a4cecb: mov eax, edx
    rax = t300;

    // 0x142a4cecd: and edx, r14d
    rdx = t304;

    // 0x142a4ced0: add r8d, ebx
    r8 = t305;

    // 0x142a4ced3: add ebx, dword ptr [rbp - 0x54]
    rbx = t306;

    // 0x142a4ced6: mov edi, r8d
    rdi = t305;

    // 0x142a4cedf: and edi, r9d
    rdi = t307;

    // 0x142a4cee2: add cl, 0x51
    rcx = t308;

    // 0x142a4cee5: shr eax, 1
    rax = t309;

    // 0x142a4cee7: and ebx, r9d
    rbx = t310;

    // 0x142a4ceec: adc dx, 0
    rdx = t311;

    // 0x142a4cef3: adc ax, si
    rax = t312;

    // 0x142a4cef6: sub eax, edx
    rax = t313;

    // 0x142a4cef8: mov edx, eax
    rdx = t313;

    // 0x142a4cefa: shl edx, 0x13
    rdx = t314;

    // 0x142a4cefd: or edx, edi
    rdx = t315;

    // 0x142a4ceff: shr edx, cl
    rdx = t316;

    // 0x142a4cf08: mov rsi, qword ptr [rbp - 0x198]
    rsi = v5810;

    // 0x142a4cf0f: mov r9, qword ptr [rbp - 0x188]
    r9 = v5954;

    // 0x142a4cf1a: mov rsi, qword ptr [rbp - 0x190]
    rsi = v5917;

    // 0x142a4cf21: mov r9, qword ptr [rbp - 0x180]
    r9 = v5969;

    // 0x142a4cf2c: lea ebx, [rdx + r8]
    rbx = t317;

    // 0x142a4cf30: and r8d, edx
    r8 = t318;

    // 0x142a4cf33: add r8d, r8d
    r8 = t319;

    // 0x142a4cf36: mov esi, ebx
    rsi = t317;

    // 0x142a4cf38: sub ebx, r8d
    rbx = t320;

    // 0x142a4cf3b: shr edi, 0x12
    rdi = t321;

    // 0x142a4cf3e: lea edi, [rdi + rax*2]
    rdi = t322;

    // 0x142a4cf41: mov r8d, edx
    r8 = t316;

    // 0x142a4cf44: mov ecx, edx
    rcx = t316;

    // 0x142a4cf46: shr edx, 0x12
    rdx = t323;

    // 0x142a4cf49: and edx, edi
    rdx = t324;

    // 0x142a4cf50: and r8d, edi
    r8 = t325;

    // 0x142a4cf53: and esi, edi
    rsi = t326;

    // 0x142a4cf55: shr ecx, 0x13
    rcx = t327;

    // 0x142a4cf58: and ebx, edi
    rbx = t328;

    // 0x142a4cf62: adc dx, 0
    rdx = t329;

    // 0x142a4cf69: adc cx, ax
    rcx = t330;

    // 0x142a4cf6c: sub ecx, edx
    rcx = t331;

    // 0x142a4cf6e: shl ecx, 0x13
    rcx = t332;

    // 0x142a4cf71: or ecx, ebx
    rcx = t333;

    // 0x142a4cf73: mov rax, rcx
    rax = v11087;

    // 0x142a4cf7b: and rax, rdi
    rax = t334;

    // 0x142a4cf7e: imul rax, qword ptr [rbp - 0x98]
    rax = t335;

    // 0x142a4cf86: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v9626;

    // 0x142a4cf8d: mov rdx, rsi
    rdx = v11109;

    // 0x142a4cf90: shr rdx, 0x12
    rdx = t336;

    // 0x142a4cf94: and rdx, rdi
    rdx = t337;

    // 0x142a4cf97: imul rdx, rcx
    rdx = t338;

    // 0x142a4cf9b: shr ecx, 0x12
    rcx = t339;

    // 0x142a4cf9e: imul rcx, rsi
    rcx = t340;

    // 0x142a4cfa2: add rcx, rdx
    rcx = t341;

    // 0x142a4cfa5: shl rcx, 0x12
    rcx = t342;

    // 0x142a4cfa9: add rcx, rax
    rcx = t343;

    // 0x142a4cfac: mov edx, dword ptr [rbp - 0x58]
    rdx = t218;

    // 0x142a4cfaf: and edx, r9d
    rdx = t344;

    // 0x142a4cfb2: mov rax, qword ptr [rbp - 0xe8]
    rax = v9709;

    // 0x142a4cfb9: add eax, ecx
    rax = t345;

    // 0x142a4cfbb: add eax, 0xba07d3c2
    rax = t346;

    // 0x142a4cfc0: shr rcx, 0x13
    rcx = t347;

    // 0x142a4cfc4: and r9d, eax
    r9 = t348;

    // 0x142a4cfca: mov r15, qword ptr [rbp - 0x138]
    r15 = v2673;

    // 0x142a4cfd1: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7843;

    // 0x142a4cfdb: mov rsi, qword ptr [rbp - 0x128]
    rsi = v8246;

    // 0x142a4cfe6: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7874;

    // 0x142a4cff1: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8031;

    // 0x142a4cfff: mov rsi, qword ptr [rbp - 0x108]
    rsi = v8730;

    // 0x142a4d00d: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v9397;

    // 0x142a4d01b: adc cx, word ptr [rbp - 0x5c]
    rcx = t349;

    // 0x142a4d01f: mov edx, eax
    rdx = t346;

    // 0x142a4d021: shr edx, 8
    rdx = t350;

    // 0x142a4d029: and edx, esi
    rdx = t351;

    // 0x142a4d030: and esi, ecx
    rsi = t352;

    // 0x142a4d032: shr esi, 5
    rsi = t353;

    // 0x142a4d035: or edx, esi
    rdx = t354;

    // 0x142a4d037: shl ecx, 0xb
    rcx = t355;

    // 0x142a4d03a: or ecx, edx
    rcx = t356;

    // 0x142a4d03c: mov edx, eax
    rdx = t346;

    // 0x142a4d03e: shl edx, 8
    rdx = t357;

    // 0x142a4d046: and edx, esi
    rdx = t358;

    // 0x142a4d04d: and ecx, esi
    rcx = t359;

    // 0x142a4d04f: or ecx, edx
    rcx = t360;

    // 0x142a4d051: shl eax, 0x18
    rax = t361;

    // 0x142a4d054: or eax, ecx
    rax = t362;

    // 0x142a4d056: mov cl, byte ptr [rbp - 0xd8]
    rcx = t363;

    // 0x142a4d05c: shr eax, cl
    rax = t364;

    // 0x142a4d05e: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v4902;

    // 0x142a4d065: lea ecx, [rax + rdx]
    rcx = t365;

    // 0x142a4d068: and dl, al
    rdx = t366;

    // 0x142a4d06a: add dl, dl
    rdx = t367;

    // 0x142a4d06c: mov rsi, rdx
    rsi = v11445;

    // 0x142a4d06f: mov edx, ecx
    rdx = t365;

    // 0x142a4d071: sub cl, sil
    rcx = t368;

    // 0x142a4d074: mov ebx, eax
    rbx = t364;

    // 0x142a4d076: shr bl, 4
    rbx = t369;

    // 0x142a4d079: and bl, byte ptr [rbp - 1]
    rbx = t370;

    // 0x142a4d07c: mov esi, eax
    rsi = t364;

    // 0x142a4d07e: and sil, 0x1f
    rsi = t371;

    // 0x142a4d082: and dl, 0x1f
    rdx = t372;

    // 0x142a4d085: mov edi, eax
    rdi = t364;

    // 0x142a4d087: shr dil, 5
    rdi = t373;

    // 0x142a4d08e: adc dil, byte ptr [rbp - 0x120]
    rdi = t374;

    // 0x142a4d095: and cl, 0x1f
    rcx = t375;

    // 0x142a4d09a: sbb dil, bl
    rdi = t376;

    // 0x142a4d09d: shl dil, 5
    rdi = t377;

    // 0x142a4d0a1: or dil, cl
    rdi = t378;

    // 0x142a4d0a9: and eax, ecx
    rax = t379;

    // 0x142a4d0ab: movzx ecx, dil
    rcx = t380;

    // 0x142a4d0af: or rcx, rax
    rcx = t381;

    // 0x142a4d0bc: imul rdx, rcx
    rdx = t382;

    // 0x142a4d0ca: imul rax, rcx
    rax = t383;

    // 0x142a4d0ce: mov r8, qword ptr [rbp - 0xf0]
    r8 = v9455;

    // 0x142a4d0d5: add rdx, r8
    rdx = t384;

    // 0x142a4d0d8: mov r12, qword ptr [rbp - 0x18]
    r12 = v6068;

    // 0x142a4d0dc: imul rdx, r12
    rdx = t385;

    // 0x142a4d0e0: mov r9, qword ptr [rbp - 0xf8]
    r9 = v9438;

    // 0x142a4d0e7: add r9, rdx
    r9 = t386;

    // 0x142a4d0ea: sub r8, rdx
    r8 = t387;

    // 0x142a4d0ed: add rax, r8
    rax = t388;

    // 0x142a4d0fa: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3632;

    // 0x142a4d101: imul rcx, rdi
    rcx = t389;

    // 0x142a4d105: add rcx, r8
    rcx = t390;

    // 0x142a4d112: imul rdx, rdi
    rdx = t391;

    // 0x142a4d116: add rdx, r8
    rdx = t392;

    // 0x142a4d123: imul rsi, rdi
    rsi = t393;

    // 0x142a4d127: add rsi, r8
    rsi = t394;

    // 0x142a4d12a: add r8, rdi
    r8 = t395;

    // 0x142a4d12d: mov r10, qword ptr [rbp - 0x80]
    r10 = v6370;

    // 0x142a4d135: mov rdi, r9
    rdi = v11610;

    // 0x142a4d138: add rdi, rax
    rdi = v11692;

    // 0x142a4d13b: sub rcx, rax
    rcx = v11642;

    // 0x142a4d13e: sub rdx, rax
    rdx = v11656;

    // 0x142a4d141: sub rsi, rax
    rsi = v11670;

    // 0x142a4d144: sub r8, rax
    r8 = v11678;

    // 0x142a4d147: mov r14, qword ptr [rbp - 0x28]
    r14 = v3461;

    // 0x142a4d14f: add rdi, rcx
    rdi = v11694;

    // 0x142a4d152: sub rdx, rcx
    rdx = v11710;

    // 0x142a4d155: sub rsi, rcx
    rsi = v11718;

    // 0x142a4d158: mov rax, r8
    rax = v11726;

    // 0x142a4d15b: sub rax, rcx
    rax = v11764;

    // 0x142a4d15e: mov rbx, qword ptr [rbp - 0x78]
    rbx = v7105;

    // 0x142a4d166: add rdi, rdx
    rdi = v11740;

    // 0x142a4d169: sub rsi, rdx
    rsi = v11756;

    // 0x142a4d16c: sub rax, rdx
    rax = v11766;

    // 0x142a4d16f: mov r11, qword ptr [rbp - 0x20]
    r11 = v7287;

    // 0x142a4d177: add rdi, rsi
    rdi = v11780;

    // 0x142a4d17a: sub rax, rsi
    rax = v11796;

    // 0x142a4d17d: imul rax, qword ptr [rbp - 0x118]
    rax = t396;

    // 0x142a4d185: add rax, rdi
    rax = t397;

    // 0x142a4d199: xor rcx, qword ptr [rbp - 0x38]
    rcx = t398;

    // 0x142a4d1a7: mov r9, qword ptr [rbp - 0x160]
    r9 = v3645;

    // 0x142a4d1bc: imul rdx, rcx
    rdx = t399;

    // 0x142a4d1ca: add rsi, rax
    rsi = v11872;

    // 0x142a4d1cd: add rsi, rdx
    rsi = t400;

    // 0x142a4d1da: imul rdx, rcx
    rdx = t401;

    // 0x142a4d1e8: add rcx, rdx
    rcx = t402;

    // 0x142a4d1eb: imul rsi, r12
    rsi = t403;

    // 0x142a4d1fd: mov rdi, rdx
    rdi = v11912;

    // 0x142a4d200: sub rdi, rsi
    rdi = t404;

    // 0x142a4d203: add rcx, rdi
    rcx = t405;

    // 0x142a4d20a: add rcx, rsi
    rcx = v11906;

    // 0x142a4d217: sub rsi, rcx
    rsi = t406;

    // 0x142a4d236: add rcx, r9
    rcx = v11938;

    // 0x142a4d239: add rax, rsi
    rax = v11948;

    // 0x142a4d240: sub rsi, rax
    rsi = v11948;

    // 0x142a4d243: add rcx, rax
    rcx = v11968;

    // 0x142a4d246: add rdx, rsi
    rdx = v11988;

    // 0x142a4d24d: sub rsi, rdx
    rsi = v11988;

    // 0x142a4d250: add rcx, rdx
    rcx = v11996;

    // 0x142a4d253: mov rax, r8
    rax = v11958;

    // 0x142a4d256: add rax, rsi
    rax = v12016;

    // 0x142a4d25d: sub rsi, rax
    rsi = v12016;

    // 0x142a4d260: add rcx, rax
    rcx = v12024;

    // 0x142a4d263: add rdi, rsi
    rdi = v12046;

    // 0x142a4d266: imul rsi, qword ptr [rbp - 0x40]
    rsi = v12046;

    // 0x142a4d26e: add rcx, rsi
    rcx = t407;

    // 0x142a4d27b: add rax, rcx
    rax = t408;

    // 0x142a4d27e: mov r9, qword ptr [rbp - 0x10]
    r9 = v7837;

    // 0x142a4d286: add rax, rdi
    rax = v12092;

    // 0x142a4d29e: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v6186;

    // 0x142a4d2a9: mov r8, qword ptr [rbp - 0x130]
    r8 = v3699;

    // 0x142a4d2b0: sub rsi, r8
    rsi = v12129;

    // 0x142a4d2b3: imul rsi, r12
    rsi = t409;

    // 0x142a4d2b7: lea rax, [rsi + r8]
    rax = v12145;

    // 0x142a4d2bb: sub rdx, rax
    rdx = t410;

    // 0x142a4d2c2: add rax, rdx
    rax = v12149;

    // 0x142a4d2c5: add rdx, rsi
    rdx = v12145;

    // 0x142a4d2cc: sub rcx, rdx
    rcx = t411;

    // 0x142a4d2d9: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v3658;

    // 0x142a4d2e4: sub rdi, rdx
    rdi = t411;

    // 0x142a4d2e7: sub rsi, rdx
    rsi = t411;

    // 0x142a4d2ea: neg rdx
    rdx = t411;

    // 0x142a4d2f1: sub rcx, rdx
    rcx = v12183;

    // 0x142a4d2f8: sub rdi, r8
    rdi = v12199;

    // 0x142a4d2fb: sub rdi, rdx
    rdi = v12239;

    // 0x142a4d2fe: sub rdi, rcx
    rdi = v12247;

    // 0x142a4d301: imul rdi, qword ptr [rbp - 0xd0]
    rdi = v12255;

    // 0x142a4d309: sub rsi, r8
    rsi = v12207;

    // 0x142a4d30c: add rax, rdx
    rax = v12163;

    // 0x142a4d30f: sub rsi, rdx
    rsi = v12267;

    // 0x142a4d312: add rax, rcx
    rax = v12275;

    // 0x142a4d315: sub rsi, rcx
    rsi = v12283;

    // 0x142a4d318: add rax, rdi
    rax = t412;

    // 0x142a4d31b: sub rsi, rdi
    rsi = t413;

    // 0x142a4d31e: imul rsi, r9
    rsi = t414;

    // 0x142a4d322: add rsi, rax
    rsi = t415;

    // 0x142a4d32c: mov rax, qword ptr [rbp - 0x1d0]
    rax = v3671;

    // 0x142a4d333: sub rax, qword ptr [rbp - 0x48]
    rax = t416;

    // 0x142a4d337: sub rax, qword ptr [rbp - 0xb8]
    rax = t417;

    // 0x142a4d33e: mov rcx, rax
    rcx = v12356;

    // 0x142a4d34b: add rax, rcx
    rax = t418;

    // 0x142a4d34e: imul rax, qword ptr [rbp - 0xc8]
    rax = t419;

    // 0x142a4d356: add rax, qword ptr [rbp - 0xc0]
    rax = t420;

    // 0x142a4d36e: add rsi, qword ptr [rbp - 0x1b8]
    rsi = t421;

    // 0x142a4d375: mov r13, r12
    r13 = v11602;

    // 0x142a4d378: imul rsi, r12
    rsi = t422;

    // 0x142a4d37c: mov rax, qword ptr [rbp - 0x1b0]
    rax = v6469;

    // 0x142a4d383: sub rax, rsi
    rax = t423;

    // 0x142a4d390: add rcx, rax
    rcx = t424;

    // 0x142a4d3a4: imul rdx, r12
    rdx = t425;

    // 0x142a4d3a8: mov r11, r12
    r11 = v11602;

    // 0x142a4d3ab: mov rax, qword ptr [rbp - 0x168]
    rax = v3684;

    // 0x142a4d3b2: imul r11, rax
    r11 = t426;

    // 0x142a4d3c0: imul rbx, r11
    rbx = t427;

    // 0x142a4d3ce: imul r11, r9
    r11 = t428;

    // 0x142a4d3dc: imul r8, rax
    r8 = t429;

    // 0x142a4d3e0: add r8, rbx
    r8 = t430;

    // 0x142a4d3f1: lea r12, [rdx + rdi]
    r12 = t431;

    // 0x142a4d401: imul r9, rax
    r9 = t432;

    // 0x142a4d405: sub rbx, r10
    rbx = v12459;

    // 0x142a4d408: add r9, rbx
    r9 = t433;

    // 0x142a4d40b: mov rax, r14
    rax = v11734;

    // 0x142a4d412: sub r8, r10
    r8 = v12475;

    // 0x142a4d415: sub r8, r9
    r8 = v12536;

    // 0x142a4d418: add rcx, rsi
    rcx = v12411;

    // 0x142a4d425: sub r14, rcx
    r14 = t434;

    // 0x142a4d42c: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v6872;

    // 0x142a4d433: sub rsi, rcx
    rsi = t435;

    // 0x142a4d436: sub rsi, r14
    rsi = v12576;

    // 0x142a4d443: add r15, rsi
    r15 = t436;

    // 0x142a4d446: mov rsi, r13
    rsi = v12409;

    // 0x142a4d453: imul rsi, rdi
    rsi = t437;

    // 0x142a4d457: sub rdx, r12
    rdx = v12445;

    // 0x142a4d45a: add rdi, rdx
    rdi = t438;

    // 0x142a4d461: mov r12, qword ptr [rbp - 0x78]
    r12 = v7105;

    // 0x142a4d469: sub rdx, rdi
    rdx = v12610;

    // 0x142a4d476: add rax, rdx
    rax = t439;

    // 0x142a4d481: or r12, qword ptr [rbp - 0x20]
    r12 = v7287;

    // 0x142a4d493: mov rax, qword ptr [rbp - 0x30]
    rax = v2794;

    // 0x142a4d4cf: mov r13, qword ptr [rbp - 0x168]
    r13 = v3684;

    // 0x142a4d4d6: add r11, r13
    r11 = t440;

    // 0x142a4d4e3: imul r12, r13
    r12 = t441;

    // 0x142a4d4e7: add r12, rbx
    r12 = t442;

    // 0x142a4d4ea: sub rbx, r13
    rbx = t443;

    // 0x142a4d4ed: add rbx, rax
    rbx = t444;

    // 0x142a4d4f0: add r10, r11
    r10 = v12753;

    // 0x142a4d4f3: sub rbx, r9
    rbx = v12783;

    // 0x142a4d4f6: sub r12, r9
    r12 = v12767;

    // 0x142a4d4f9: add r10, r9
    r10 = v12791;

    // 0x142a4d4fc: sub rbx, r8
    rbx = v12799;

    // 0x142a4d4ff: sub r12, r8
    r12 = v12807;

    // 0x142a4d502: add r10, r8
    r10 = v12815;

    // 0x142a4d505: mov r11, qword ptr [rbp - 0x40]
    r11 = v7660;

    // 0x142a4d509: imul rbx, r11
    rbx = v12823;

    // 0x142a4d50d: sub r12, rbx
    r12 = t445;

    // 0x142a4d510: add r10, rbx
    r10 = t446;

    // 0x142a4d513: mov rax, qword ptr [rbp - 0x10]
    rax = v7837;

    // 0x142a4d517: imul r12, rax
    r12 = t447;

    // 0x142a4d51b: add r10, r12
    r10 = t448;

    // 0x142a4d51e: mov r12, qword ptr [rbp - 0x138]
    r12 = v2673;

    // 0x142a4d52d: mov r8, qword ptr [rbp - 0x110]
    r8 = v7767;

    // 0x142a4d534: sub r8, rcx
    r8 = t449;

    // 0x142a4d537: sub r8, r14
    r8 = v12898;

    // 0x142a4d53a: sub r8, r15
    r8 = v12906;

    // 0x142a4d53d: mov r9, r8
    r9 = v12914;

    // 0x142a4d54a: add r8, r9
    r8 = t450;

    // 0x142a4d54d: add rcx, qword ptr [rbp - 0x170]
    rcx = t451;

    // 0x142a4d554: add rcx, r14
    rcx = v12934;

    // 0x142a4d557: add rcx, r15
    rcx = v12942;

    // 0x142a4d564: add r9, rcx
    r9 = t452;

    // 0x142a4d567: imul r8, rax
    r8 = t453;

    // 0x142a4d56b: mov r10, rax
    r10 = v12869;

    // 0x142a4d56e: add r9, r8
    r9 = t454;

    // 0x142a4d579: mov rcx, rdx
    rcx = v12636;

    // 0x142a4d57c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v12654;

    // 0x142a4d580: sub rcx, rdx
    rcx = v12993;

    // 0x142a4d58d: add rax, rcx
    rax = t455;

    // 0x142a4d595: sub rcx, rax
    rcx = v12997;

    // 0x142a4d5a2: add r8, rcx
    r8 = t456;

    // 0x142a4d5a5: imul r8, r11
    r8 = v13029;

    // 0x142a4d5a9: sub rcx, r8
    rcx = t457;

    // 0x142a4d5b6: add r9, rcx
    r9 = t458;

    // 0x142a4d5b9: imul r9, r10
    r9 = t459;

    // 0x142a4d5bd: add rsi, qword ptr [rbp - 0x178]
    rsi = t460;

    // 0x142a4d5c4: add rsi, qword ptr [rbp - 0x48]
    rsi = v13063;

    // 0x142a4d5c8: add rsi, rdi
    rsi = v13071;

    // 0x142a4d5cb: add rsi, rdx
    rsi = v13079;

    // 0x142a4d5ce: add rsi, rax
    rsi = v13087;

    // 0x142a4d5d1: add rsi, r8
    rsi = t461;

    // 0x142a4d5d4: add rsi, r9
    rsi = t462;

    // 0x142a4d5d7: add rsi, qword ptr [rbp - 0x88]
    rsi = t463;

    // 0x142a4d5e8: add rax, rsi
    rax = t464;

    // 0x142a4d5f2: pop rbp
    rbp = v2057;

    // 0x14047a624: mov rsp, r12
    rsp = v12883;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11234;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11247;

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
    r9 = v11260;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11273;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11286;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11830;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v12106;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v12327;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12380;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12875;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v13219;

    // 0x1401b0888: mov rdi, rcx
    rdi = v13163;

    // 0x1401b0895: mov rdx, rcx
    rdx = v13163;

    // 0x1401b0898: imul rdx, rax
    rdx = t465;

    // 0x1401b089c: mov rbx, rdx
    rbx = v13293;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t466;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v13293;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t467;

    // 0x1401b08aa: shr rbx, cl
    rbx = t468;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t469;

    // 0x1401b08b0: imul rbx, rax
    rbx = t470;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t471;

    // 0x1401b08c1: imul rax, rbx
    rax = t472;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t473;

    // 0x1401b08d2: xor rcx, rax
    rcx = t474;

    // 0x1401b08df: imul rax, rbx
    rax = t475;

    // 0x1401b08ed: xor r8, rax
    r8 = t476;

    // 0x1401b08fa: imul rax, rbx
    rax = t477;

    // 0x1401b0905: sub r9, rax
    r9 = t478;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t479;
    *(uint8_t*)0x7fff001fee4e = t480;
    *(uint8_t*)0x7fff001fee4d = t481;
    *(uint8_t*)0x7fff001fee4c = t482;
    *(uint8_t*)0x7fff001fee4b = t483;
    *(uint8_t*)0x7fff001fee4a = t484;
    *(uint8_t*)0x7fff001fee49 = t485;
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
    *(uint8_t*)0x7fff001fee77 = t486;
    *(uint8_t*)0x7fff001fee76 = t487;
    *(uint8_t*)0x7fff001fee75 = t488;
    *(uint8_t*)0x7fff001fee74 = t489;
    *(uint8_t*)0x7fff001fee73 = t490;
    *(uint8_t*)0x7fff001fee72 = t491;
    *(uint8_t*)0x7fff001fee71 = t492;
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
    *(uint8_t*)0x7fff001fee97 = t493;
    *(uint8_t*)0x7fff001fee96 = t494;
    *(uint8_t*)0x7fff001fee95 = t495;
    *(uint8_t*)0x7fff001fee94 = t496;
    *(uint8_t*)0x7fff001fee93 = t497;
    *(uint8_t*)0x7fff001fee92 = t498;
    *(uint8_t*)0x7fff001fee91 = t499;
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
    *(uint8_t*)0x7fff001feecf = t500;
    *(uint8_t*)0x7fff001feece = t501;
    *(uint8_t*)0x7fff001feecd = t502;
    *(uint8_t*)0x7fff001feecc = t503;
    *(uint8_t*)0x7fff001feecb = t504;
    *(uint8_t*)0x7fff001feeca = t505;
    *(uint8_t*)0x7fff001feec9 = t506;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t507;
    *(uint8_t*)0x7fff001fee26 = t508;
    *(uint8_t*)0x7fff001fee25 = t509;
    *(uint8_t*)0x7fff001fee24 = t510;
    *(uint8_t*)0x7fff001fee23 = t511;
    *(uint8_t*)0x7fff001fee22 = t512;
    *(uint8_t*)0x7fff001fee21 = t513;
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
    *(uint8_t*)0x7fff001fef2f = t514;
    *(uint8_t*)0x7fff001fef2e = t515;
    *(uint8_t*)0x7fff001fef2d = t516;
    *(uint8_t*)0x7fff001fef2c = t517;
    *(uint8_t*)0x7fff001fef2b = t518;
    *(uint8_t*)0x7fff001fef2a = t519;
    *(uint8_t*)0x7fff001fef29 = t520;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t521;
    *(uint8_t*)0x7fff001fef3e = t522;
    *(uint8_t*)0x7fff001fef3d = t523;
    *(uint8_t*)0x7fff001fef3c = t524;
    *(uint8_t*)0x7fff001fef3b = t525;
    *(uint8_t*)0x7fff001fef3a = t526;
    *(uint8_t*)0x7fff001fef39 = t527;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t528;
    *(uint8_t*)0x7fff001fef46 = t529;
    *(uint8_t*)0x7fff001fef45 = t530;
    *(uint8_t*)0x7fff001fef44 = t531;
    *(uint8_t*)0x7fff001fef43 = t532;
    *(uint8_t*)0x7fff001fef42 = t533;
    *(uint8_t*)0x7fff001fef41 = t534;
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
    *(uint8_t*)0x7fff001fef67 = t535;
    *(uint8_t*)0x7fff001fef66 = t536;
    *(uint8_t*)0x7fff001fef65 = t537;
    *(uint8_t*)0x7fff001fef64 = t538;
    *(uint8_t*)0x7fff001fef63 = t539;
    *(uint8_t*)0x7fff001fef62 = t540;
    *(uint8_t*)0x7fff001fef61 = t541;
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
    *(uint8_t*)0x7fff001fef97 = t542;
    *(uint8_t*)0x7fff001fef96 = t543;
    *(uint8_t*)0x7fff001fef95 = t544;
    *(uint8_t*)0x7fff001fef94 = t545;
    *(uint8_t*)0x7fff001fef93 = t546;
    *(uint8_t*)0x7fff001fef92 = t547;
    *(uint8_t*)0x7fff001fef91 = t548;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t549;
    *(uint8_t*)0x7fff001fef9e = t550;
    *(uint8_t*)0x7fff001fef9d = t551;
    *(uint8_t*)0x7fff001fef9c = t552;
    *(uint8_t*)0x7fff001fef9b = t553;
    *(uint8_t*)0x7fff001fef9a = t554;
    *(uint8_t*)0x7fff001fef99 = t555;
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
    *(uint8_t*)0x7fff001fefb7 = t556;
    *(uint8_t*)0x7fff001fefb6 = t557;
    *(uint8_t*)0x7fff001fefb5 = t558;
    *(uint8_t*)0x7fff001fefb4 = t559;
    *(uint8_t*)0x7fff001fefb3 = t560;
    *(uint8_t*)0x7fff001fefb2 = t561;
    *(uint8_t*)0x7fff001fefb1 = t562;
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

    // 0x1403bdc43: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140058409: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14005841a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142a4b71b: push rbp
    *(uint8_t*)0x7fff001fee37 = t535;
    *(uint8_t*)0x7fff001fee36 = t536;
    *(uint8_t*)0x7fff001fee35 = t537;
    *(uint8_t*)0x7fff001fee34 = t538;
    *(uint8_t*)0x7fff001fee33 = t539;
    *(uint8_t*)0x7fff001fee32 = t540;
    *(uint8_t*)0x7fff001fee31 = t541;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a4b746: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v2798;

    // 0x142a4b754: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x3bc67047cb1f7177;

    // 0x142a4b76a: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x3bc67047cb1f7178;

    // 0x142a4b76d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xd7;
    *(uint8_t*)0x7fff001fee06 = 0x83;
    *(uint8_t*)0x7fff001fee05 = 0x10;
    *(uint8_t*)0x7fff001fee04 = 0xc;
    *(uint8_t*)0x7fff001fee03 = 0x2b;
    *(uint8_t*)0x7fff001fee02 = 0xb3;
    *(uint8_t*)0x7fff001fee01 = 0x6a;
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x142a4b775: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2860;

    // 0x142a4b780: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x142a4b787: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2886;

    // 0x142a4b79b: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v2915;

    // 0x142a4b7b3: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2948;

    // 0x142a4b7ba: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x142a4b7db: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2991;

    // 0x142a4b7f3: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v3022;

    // 0x142a4b820: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x78001;

    // 0x142a4b832: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3037;

    // 0x142a4b8b1: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3136;

    // 0x142a4b947: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3461;

    // 0x142a4b976: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x74;
    *(uint8_t*)0x7fff001fecc6 = 0xdc;
    *(uint8_t*)0x7fff001fecc5 = 0x5a;
    *(uint8_t*)0x7fff001fecc4 = 0x60;
    *(uint8_t*)0x7fff001fecc3 = 0x21;
    *(uint8_t*)0x7fff001fecc2 = 0xdd;
    *(uint8_t*)0x7fff001fecc1 = 0x62;
    *(uint64_t*)0x7fff001fecc0 = v3528;

    // 0x142a4b981: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t563;
    *(uint8_t*)0x7fff001fed0e = t564;
    *(uint8_t*)0x7fff001fed0d = t565;
    *(uint8_t*)0x7fff001fed0c = t566;
    *(uint8_t*)0x7fff001fed0b = t567;
    *(uint8_t*)0x7fff001fed0a = t568;
    *(uint8_t*)0x7fff001fed09 = t569;
    *(uint64_t*)0x7fff001fed08 = v3541;

    // 0x142a4b98c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t570;
    *(uint8_t*)0x7fff001fed66 = t571;
    *(uint8_t*)0x7fff001fed65 = t572;
    *(uint8_t*)0x7fff001fed64 = t573;
    *(uint8_t*)0x7fff001fed63 = t574;
    *(uint8_t*)0x7fff001fed62 = t575;
    *(uint8_t*)0x7fff001fed61 = t576;
    *(uint64_t*)0x7fff001fed60 = v3554;

    // 0x142a4b997: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v3567;

    // 0x142a4b9a5: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t577;
    *(uint8_t*)0x7fff001fedae = t578;
    *(uint8_t*)0x7fff001fedad = t579;
    *(uint8_t*)0x7fff001fedac = t580;
    *(uint8_t*)0x7fff001fedab = t581;
    *(uint8_t*)0x7fff001fedaa = t582;
    *(uint8_t*)0x7fff001feda9 = t583;
    *(uint64_t*)0x7fff001feda8 = v3580;

    // 0x142a4b9b3: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x40;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x3d;
    *(uint64_t*)0x7fff001fecb8 = v3593;

    // 0x142a4b9c1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t584;
    *(uint8_t*)0x7fff001fedce = t585;
    *(uint8_t*)0x7fff001fedcd = t586;
    *(uint8_t*)0x7fff001fedcc = t587;
    *(uint8_t*)0x7fff001fedcb = t588;
    *(uint8_t*)0x7fff001fedca = t589;
    *(uint8_t*)0x7fff001fedc9 = t590;
    *(uint64_t*)0x7fff001fedc8 = v3606;

    // 0x142a4b9cc: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t591;
    *(uint8_t*)0x7fff001fed1e = t592;
    *(uint8_t*)0x7fff001fed1d = t593;
    *(uint8_t*)0x7fff001fed1c = t594;
    *(uint8_t*)0x7fff001fed1b = t595;
    *(uint8_t*)0x7fff001fed1a = t596;
    *(uint8_t*)0x7fff001fed19 = t597;
    *(uint64_t*)0x7fff001fed18 = v3619;

    // 0x142a4b9da: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t598;
    *(uint8_t*)0x7fff001fecde = t599;
    *(uint8_t*)0x7fff001fecdd = t600;
    *(uint8_t*)0x7fff001fecdc = t601;
    *(uint8_t*)0x7fff001fecdb = t602;
    *(uint8_t*)0x7fff001fecda = t603;
    *(uint8_t*)0x7fff001fecd9 = t604;
    *(uint64_t*)0x7fff001fecd8 = v3632;

    // 0x142a4b9e8: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3645;

    // 0x142a4b9f6: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3658;

    // 0x142a4ba04: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = t605;
    *(uint8_t*)0x7fff001fec66 = t606;
    *(uint8_t*)0x7fff001fec65 = t607;
    *(uint8_t*)0x7fff001fec64 = t608;
    *(uint8_t*)0x7fff001fec63 = t609;
    *(uint8_t*)0x7fff001fec62 = t610;
    *(uint8_t*)0x7fff001fec61 = t611;
    *(uint64_t*)0x7fff001fec60 = v3671;

    // 0x142a4ba12: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t612;
    *(uint8_t*)0x7fff001fecce = t613;
    *(uint8_t*)0x7fff001feccd = t614;
    *(uint8_t*)0x7fff001feccc = t615;
    *(uint8_t*)0x7fff001feccb = t616;
    *(uint8_t*)0x7fff001fecca = t617;
    *(uint8_t*)0x7fff001fecc9 = t618;
    *(uint64_t*)0x7fff001fecc8 = v3684;

    // 0x142a4ba21: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3699;

    // 0x142a4ba49: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v3731;

    // 0x142a4ba53: cmp al, 0x1f
    *(bytes<0>*)<sym> = 0xef;

    // 0x142a4ba5b: cmp al, dl
    *(bytes<0>*)<sym> = 0xff;

    // 0x142a4ba6b: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v3801;

    // 0x142a4ba77: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v3821;

    // 0x142a4ba82: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v3714;

    // 0x142a4babc: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4bac3: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4bb16: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4bb9f: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x4e00;

    // 0x142a4bba7: cmp r15d, edx
    *(bytes<0>*)<sym> = 0xfffd2721;

    // 0x142a4bbe3: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x4;

    // 0x142a4bbf1: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4bc33: cmp edx, eax
    *(bytes<0>*)<sym> = 0xfffcb1eb;

    // 0x142a4bcb0: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4664;

    // 0x142a4bd17: cmp rcx, r9
    *(bytes<0>*)<sym> = v4783;

    // 0x142a4bd68: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x24;
    *(uint8_t*)0x7fff001fed5a = 0x8;
    *(uint8_t*)0x7fff001fed59 = 0xd3;
    *(uint64_t*)0x7fff001fed58 = v4870;

    // 0x142a4bd7e: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4902;

    // 0x142a4bdb6: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xb;

    // 0x142a4bdc3: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0xf9;

    // 0x142a4bdcc: cmp r9b, sil
    *(bytes<0>*)<sym> = 0x12;

    // 0x142a4be0c: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4be14: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4be74: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v5267;

    // 0x142a4be85: mov dword ptr [rbp - 0xb8], esi
    *(uint32_t*)0x7fff001fed78 = 0xd300;

    // 0x142a4be97: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = 0x481;

    // 0x142a4be9d: cmp eax, esi
    *(bytes<0>*)<sym> = 0x1;

    // 0x142a4beab: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v5346;

    // 0x142a4bf3e: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5523;

    // 0x142a4bf67: mov dword ptr [rdi + rdx], ebx
    *(uint8_t*)0x7fff001fecf3 = 0x24;
    *(uint8_t*)0x7fff001fecf2 = 0x8;
    *(uint8_t*)0x7fff001fecf1 = 0xd3;
    *(uint8_t*)0x7fff001fecf0 = 0x1;
    *(uint32_t*)0x7fff001fecf0 = 0x2408d301;

    // 0x142a4bf81: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t619;
    *(uint8_t*)0x7fff001fedfe = t620;
    *(uint8_t*)0x7fff001fedfd = t621;
    *(uint8_t*)0x7fff001fedfc = t622;
    *(uint8_t*)0x7fff001fedfb = t623;
    *(uint8_t*)0x7fff001fedfa = t624;
    *(uint8_t*)0x7fff001fedf9 = t625;
    *(uint64_t*)0x7fff001fedf8 = v5447;

    // 0x142a4bfcd: movzx ecx, cl
    *(bytes<0>*)<sym> = t626;
    *(bytes<0>*)<sym> = t627;

    // 0x142a4bfd0: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t628;
    *(uint8_t*)0x7fff001fed8e = t629;
    *(uint8_t*)0x7fff001fed8d = t630;
    *(uint8_t*)0x7fff001fed8c = t631;
    *(uint8_t*)0x7fff001fed8b = t632;
    *(uint8_t*)0x7fff001fed8a = t633;
    *(uint8_t*)0x7fff001fed89 = t634;
    *(uint64_t*)0x7fff001fed88 = v5713;

    // 0x142a4c03d: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v5810;

    // 0x142a4c0aa: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x40;
    *(uint8_t*)0x7fff001feca2 = 0x1b;
    *(uint8_t*)0x7fff001feca1 = 0x8;
    *(uint64_t*)0x7fff001feca0 = v5917;

    // 0x142a4c0bf: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x3;
    *(uint64_t*)0x7fff001feca8 = v5954;

    // 0x142a4c0ca: mov qword ptr [rbp - 0x180], r14
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x3;
    *(uint64_t*)0x7fff001fecb0 = v5969;

    // 0x142a4c0e1: mov qword ptr [rbp - 0x1b8], r9
    *(uint8_t*)0x7fff001fec7f = t635;
    *(uint8_t*)0x7fff001fec7e = t636;
    *(uint8_t*)0x7fff001fec7d = t637;
    *(uint8_t*)0x7fff001fec7c = t638;
    *(uint8_t*)0x7fff001fec7b = t639;
    *(uint8_t*)0x7fff001fec7a = t640;
    *(uint8_t*)0x7fff001fec79 = t641;
    *(uint64_t*)0x7fff001fec78 = v5947;

    // 0x142a4c0ea: test rdx, rdx
    *(bytes<0>*)<sym> = v5688;

    // 0x142a4c11d: and r10d, esi
    *(bytes<0>*)<sym> = t642;

    // 0x142a4c15a: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t643;
    *(uint8_t*)0x7fff001fee1e = t644;
    *(uint8_t*)0x7fff001fee1d = t645;
    *(uint8_t*)0x7fff001fee1c = t646;
    *(uint8_t*)0x7fff001fee1b = t647;
    *(uint8_t*)0x7fff001fee1a = t648;
    *(uint8_t*)0x7fff001fee19 = t649;
    *(uint64_t*)0x7fff001fee18 = v6068;

    // 0x142a4c16d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x13b65a40ae0f6545;

    // 0x142a4c1ba: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8be889b1046c439;

    // 0x142a4c1d8: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x24;
    *(uint8_t*)0x7fff001fec92 = 0x8;
    *(uint8_t*)0x7fff001fec91 = 0xd3;
    *(uint64_t*)0x7fff001fec90 = v6186;

    // 0x142a4c20b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xdb672bc822045722;

    // 0x142a4c224: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6370;

    // 0x142a4c269: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = t650;
    *(uint8_t*)0x7fff001fec86 = t651;
    *(uint8_t*)0x7fff001fec85 = t652;
    *(uint8_t*)0x7fff001fec84 = t653;
    *(uint8_t*)0x7fff001fec83 = t654;
    *(uint8_t*)0x7fff001fec82 = t655;
    *(uint8_t*)0x7fff001fec81 = t656;
    *(uint64_t*)0x7fff001fec80 = v6469;

    // 0x142a4c3cc: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x55;
    *(uint8_t*)0x7fff001fec8e = 0x59;
    *(uint8_t*)0x7fff001fec8d = 0x2a;
    *(uint8_t*)0x7fff001fec8c = 0x4f;
    *(uint8_t*)0x7fff001fec8b = 0x8f;
    *(uint8_t*)0x7fff001fec8a = 0x79;
    *(uint8_t*)0x7fff001fec89 = 0x76;
    *(uint64_t*)0x7fff001fec88 = v6872;

    // 0x142a4c497: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7105;

    // 0x142a4c4ae: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v7123;

    // 0x142a4c4fc: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xd6d88256e25faeac;

    // 0x142a4c52d: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7287;

    // 0x142a4c666: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7660;

    // 0x142a4c69a: and edx, esi
    *(bytes<0>*)<sym> = t657;

    // 0x142a4c6a6: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t658;
    *(uint8_t*)0x7fff001fed26 = t659;
    *(uint8_t*)0x7fff001fed25 = t660;
    *(uint8_t*)0x7fff001fed24 = t661;
    *(uint8_t*)0x7fff001fed23 = t662;
    *(uint8_t*)0x7fff001fed22 = t663;
    *(uint8_t*)0x7fff001fed21 = t664;
    *(uint64_t*)0x7fff001fed20 = v7767;

    // 0x142a4c6da: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t665;
    *(uint8_t*)0x7fff001fedae = t666;
    *(uint8_t*)0x7fff001fedad = t667;
    *(uint8_t*)0x7fff001fedac = t668;
    *(uint8_t*)0x7fff001fedab = t669;
    *(uint8_t*)0x7fff001fedaa = t670;
    *(uint8_t*)0x7fff001feda9 = t671;
    *(uint64_t*)0x7fff001feda8 = v7843;

    // 0x142a4c6fd: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t672;
    *(uint8_t*)0x7fff001fed86 = t673;
    *(uint8_t*)0x7fff001fed85 = t674;
    *(uint8_t*)0x7fff001fed84 = t675;
    *(uint8_t*)0x7fff001fed83 = t676;
    *(uint8_t*)0x7fff001fed82 = t677;
    *(uint8_t*)0x7fff001fed81 = t678;
    *(uint64_t*)0x7fff001fed80 = v7874;

    // 0x142a4c728: movzx ecx, cl
    *(bytes<0>*)<sym> = t679;
    *(bytes<0>*)<sym> = t680;

    // 0x142a4c72f: and r9d, ecx
    *(bytes<0>*)<sym> = t681;

    // 0x142a4c752: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7964;

    // 0x142a4c790: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t682;
    *(uint8_t*)0x7fff001fed8e = t683;
    *(uint8_t*)0x7fff001fed8d = t684;
    *(uint8_t*)0x7fff001fed8c = t685;
    *(uint8_t*)0x7fff001fed8b = t686;
    *(uint8_t*)0x7fff001fed8a = t687;
    *(uint8_t*)0x7fff001fed89 = t688;
    *(uint64_t*)0x7fff001fed88 = v8031;

    // 0x142a4c816: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t689;
    *(uint8_t*)0x7fff001fedfe = t690;
    *(uint8_t*)0x7fff001fedfd = t691;
    *(uint8_t*)0x7fff001fedfc = t692;
    *(uint8_t*)0x7fff001fedfb = t693;
    *(uint8_t*)0x7fff001fedfa = t694;
    *(uint8_t*)0x7fff001fedf9 = t695;
    *(uint64_t*)0x7fff001fedf8 = v8162;

    // 0x142a4c842: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t696;
    *(uint8_t*)0x7fff001fed6e = t697;
    *(uint8_t*)0x7fff001fed6d = t698;
    *(uint8_t*)0x7fff001fed6c = t699;
    *(uint8_t*)0x7fff001fed6b = t700;
    *(uint8_t*)0x7fff001fed6a = t701;
    *(uint8_t*)0x7fff001fed69 = t702;
    *(uint64_t*)0x7fff001fed68 = v8213;

    // 0x142a4c849: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t703;
    *(uint8_t*)0x7fff001fee26 = t704;
    *(uint8_t*)0x7fff001fee25 = t705;
    *(uint8_t*)0x7fff001fee24 = t706;
    *(uint8_t*)0x7fff001fee23 = t700;
    *(uint8_t*)0x7fff001fee22 = t701;
    *(uint8_t*)0x7fff001fee21 = t702;
    *(uint64_t*)0x7fff001fee20 = v7837;

    // 0x142a4c854: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t707;
    *(uint8_t*)0x7fff001fed0e = t708;
    *(uint8_t*)0x7fff001fed0d = t709;
    *(uint8_t*)0x7fff001fed0c = t710;
    *(uint8_t*)0x7fff001fed0b = t711;
    *(uint8_t*)0x7fff001fed0a = t712;
    *(uint8_t*)0x7fff001fed09 = t713;
    *(uint64_t*)0x7fff001fed08 = v8246;

    // 0x142a4c85b: mov ecx, r10d
    *(bytes<0>*)<sym> = t714;

    // 0x142a4c85e: xor ecx, r15d
    *(bytes<0>*)<sym> = t715;

    // 0x142a4c861: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = t716;
    *(uint8_t*)0x7fff001fedca = t717;
    *(uint8_t*)0x7fff001fedc9 = t718;
    *(uint32_t*)0x7fff001fedc8 = v8268;

    // 0x142a4c864: xor ecx, 0x5c42c61b
    *(bytes<0>*)<sym> = t719;

    // 0x142a4c871: add edx, ecx
    *(bytes<0>*)<sym> = t720;

    // 0x142a4c873: add edx, 0xac69db33
    *(bytes<0>*)<sym> = t721;

    // 0x142a4c879: add ecx, 0xac69db33
    *(bytes<0>*)<sym> = t722;

    // 0x142a4c884: and edx, esi
    *(bytes<0>*)<sym> = t723;

    // 0x142a4c886: shr ecx, 0x13
    *(bytes<0>*)<sym> = t724;

    // 0x142a4c889: cmp edx, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t725;

    // 0x142a4c896: shl ecx, 0x13
    *(bytes<0>*)<sym> = t726;

    // 0x142a4c899: or ecx, edx
    *(bytes<0>*)<sym> = t727;

    // 0x142a4c8f5: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0xe1;
    *(uint8_t*)0x7fff001fed7e = 0x2e;
    *(uint8_t*)0x7fff001fed7d = 0xcd;
    *(uint8_t*)0x7fff001fed7c = 0x5e;
    *(uint8_t*)0x7fff001fed7b = 0x93;
    *(uint8_t*)0x7fff001fed7a = 0x55;
    *(uint8_t*)0x7fff001fed79 = 0xd9;
    *(uint64_t*)0x7fff001fed78 = v8453;

    // 0x142a4c90d: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v8481;

    // 0x142a4c917: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1;
    *(uint8_t*)0x7fff001fed31 = 0xff;
    *(uint64_t*)0x7fff001fed30 = v8500;

    // 0x142a4c998: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t728;
    *(uint8_t*)0x7fff001fed2e = t729;
    *(uint8_t*)0x7fff001fed2d = t730;
    *(uint8_t*)0x7fff001fed2c = t731;
    *(uint8_t*)0x7fff001fed2b = t732;
    *(uint8_t*)0x7fff001fed2a = t733;
    *(uint8_t*)0x7fff001fed29 = t734;
    *(uint64_t*)0x7fff001fed28 = v8730;

    // 0x142a4c9c3: cmp rsi, rax
    *(bytes<0>*)<sym> = v8761;

    // 0x142a4c9c9: cmp rax, rcx
    *(bytes<0>*)<sym> = v8763;

    // 0x142a4ca24: lea edi, [rcx + r10]
    *(bytes<0>*)<sym> = t735;

    // 0x142a4ca2a: lea edx, [rdi + r8]
    *(bytes<0>*)<sym> = t736;

    // 0x142a4ca3a: mov r13d, r8d
    *(bytes<0>*)<sym> = t737;

    // 0x142a4ca48: mov r14d, r8d
    *(bytes<0>*)<sym> = t737;

    // 0x142a4ca4f: cmp bl, r10b
    *(bytes<0>*)<sym> = t738;

    // 0x142a4ca55: mov edi, ecx
    *(bytes<0>*)<sym> = t739;

    // 0x142a4ca5a: cmp r9b, bl
    *(bytes<0>*)<sym> = t740;

    // 0x142a4ca63: cmp r9b, dl
    *(bytes<0>*)<sym> = t741;

    // 0x142a4ca8d: cmp rdx, rdi
    *(bytes<0>*)<sym> = v9047;

    // 0x142a4ca94: cmp rdi, r9
    *(bytes<0>*)<sym> = v9065;

    // 0x142a4cb55: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t742;
    *(uint8_t*)0x7fff001fed1e = t743;
    *(uint8_t*)0x7fff001fed1d = t744;
    *(uint8_t*)0x7fff001fed1c = t745;
    *(uint8_t*)0x7fff001fed1b = t746;
    *(uint8_t*)0x7fff001fed1a = t747;
    *(uint8_t*)0x7fff001fed19 = t748;
    *(uint64_t*)0x7fff001fed18 = v9375;

    // 0x142a4cb63: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t749;
    *(uint8_t*)0x7fff001fed56 = t750;
    *(uint8_t*)0x7fff001fed55 = t751;
    *(uint8_t*)0x7fff001fed54 = t752;
    *(uint8_t*)0x7fff001fed53 = t753;
    *(uint8_t*)0x7fff001fed52 = t754;
    *(uint8_t*)0x7fff001fed51 = t755;
    *(uint64_t*)0x7fff001fed50 = v9397;

    // 0x142a4cb8d: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x53;
    *(uint8_t*)0x7fff001fed3e = 0xb7;
    *(uint8_t*)0x7fff001fed3d = 0x5f;
    *(uint8_t*)0x7fff001fed3c = 0xc3;
    *(uint8_t*)0x7fff001fed3b = 0x34;
    *(uint8_t*)0x7fff001fed3a = 0xbe;
    *(uint8_t*)0x7fff001fed39 = 0xcd;
    *(uint64_t*)0x7fff001fed38 = v9438;

    // 0x142a4cba2: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xac;
    *(uint8_t*)0x7fff001fed46 = 0x48;
    *(uint8_t*)0x7fff001fed45 = 0xa0;
    *(uint8_t*)0x7fff001fed44 = 0x3c;
    *(uint8_t*)0x7fff001fed43 = 0xcb;
    *(uint8_t*)0x7fff001fed42 = 0x41;
    *(uint8_t*)0x7fff001fed41 = 0x33;
    *(uint64_t*)0x7fff001fed40 = v9455;

    // 0x142a4cbd2: lea esi, [rdi + r8]
    *(bytes<0>*)<sym> = t737;

    // 0x142a4cbe9: cmp bl, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4cbf3: cmp bl, sil
    *(bytes<0>*)<sym> = t756;

    // 0x142a4cc11: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t757;
    *(uint8_t*)0x7fff001fedfe = t758;
    *(uint8_t*)0x7fff001fedfd = t759;
    *(uint8_t*)0x7fff001fedfc = t760;
    *(uint8_t*)0x7fff001fedfb = t761;
    *(uint8_t*)0x7fff001fedfa = t762;
    *(uint8_t*)0x7fff001fedf9 = t763;
    *(uint64_t*)0x7fff001fedf8 = v9488;

    // 0x142a4cc28: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t764;
    *(uint8_t*)0x7fff001fed96 = t765;
    *(uint8_t*)0x7fff001fed95 = t766;
    *(uint8_t*)0x7fff001fed94 = t767;
    *(uint8_t*)0x7fff001fed93 = t768;
    *(uint8_t*)0x7fff001fed92 = t769;
    *(uint8_t*)0x7fff001fed91 = t770;
    *(uint64_t*)0x7fff001fed90 = v9626;

    // 0x142a4cc60: xor r8d, 0x52e260a2
    *(bytes<0>*)<sym> = t771;

    // 0x142a4cc67: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t772;
    *(uint8_t*)0x7fff001fed4e = t773;
    *(uint8_t*)0x7fff001fed4d = t774;
    *(uint8_t*)0x7fff001fed4c = t775;
    *(uint8_t*)0x7fff001fed4b = t776;
    *(uint8_t*)0x7fff001fed4a = t777;
    *(uint8_t*)0x7fff001fed49 = t778;
    *(uint64_t*)0x7fff001fed48 = v9709;

    // 0x142a4cc6e: add r8d, 0xba07d3c2
    *(bytes<0>*)<sym> = t779;

    // 0x142a4cc75: mov dword ptr [rbp - 0x58], r8d
    *(uint8_t*)0x7fff001feddb = t780;
    *(uint8_t*)0x7fff001fedda = t781;
    *(uint8_t*)0x7fff001fedd9 = t782;
    *(uint8_t*)0x7fff001fedd8 = t783;
    *(uint32_t*)0x7fff001fedd8 = v9727;

    // 0x142a4cc79: shr r8d, 0x13
    *(bytes<0>*)<sym> = t784;

    // 0x142a4cc7d: mov dword ptr [rbp - 0x5c], r8d
    *(uint8_t*)0x7fff001fedd7 = t785;
    *(uint8_t*)0x7fff001fedd6 = t786;
    *(uint8_t*)0x7fff001fedd5 = t787;
    *(uint8_t*)0x7fff001fedd4 = t788;
    *(uint32_t*)0x7fff001fedd4 = v9743;

    // 0x142a4cc8a: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t789;
    *(uint8_t*)0x7fff001fed9e = t790;
    *(uint8_t*)0x7fff001fed9d = t791;
    *(uint8_t*)0x7fff001fed9c = t792;
    *(uint8_t*)0x7fff001fed9b = t793;
    *(uint8_t*)0x7fff001fed9a = t794;
    *(uint8_t*)0x7fff001fed99 = t795;
    *(uint64_t*)0x7fff001fed98 = v9760;

    // 0x142a4cc97: xor r8d, 0x7750fb5
    *(bytes<0>*)<sym> = t796;

    // 0x142a4cc9e: lea esi, [r8 - 0x412cc63f]
    *(bytes<0>*)<sym> = t797;

    // 0x142a4ccad: and edi, r14d
    *(bytes<0>*)<sym> = t798;

    // 0x142a4ccc2: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4ccc8: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4cd04: add edx, 0xbed339c1
    *(bytes<0>*)<sym> = t799;

    // 0x142a4cd0c: and eax, r14d
    *(bytes<0>*)<sym> = t800;

    // 0x142a4cd0f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t801;
    *(uint8_t*)0x7fff001feda6 = t802;
    *(uint8_t*)0x7fff001feda5 = t803;
    *(uint8_t*)0x7fff001feda4 = t804;
    *(uint8_t*)0x7fff001feda3 = t805;
    *(uint8_t*)0x7fff001feda2 = t806;
    *(uint8_t*)0x7fff001feda1 = t807;
    *(uint64_t*)0x7fff001feda0 = v9977;

    // 0x142a4cd1f: shr esi, 0x13
    *(bytes<0>*)<sym> = t808;

    // 0x142a4cd26: cmp eax, edi
    *(bytes<0>*)<sym> = t809;

    // 0x142a4cd2c: mov r14d, r10d
    *(bytes<0>*)<sym> = t810;

    // 0x142a4cd2f: shl r14d, 0x13
    *(bytes<0>*)<sym> = t811;

    // 0x142a4cd33: or r14d, eax
    *(bytes<0>*)<sym> = t812;

    // 0x142a4cd36: shr r14d, cl
    *(bytes<0>*)<sym> = t813;

    // 0x142a4cd39: lea ebx, [r14 + rdx]
    *(bytes<0>*)<sym> = t814;

    // 0x142a4cd3d: and edx, r14d
    *(bytes<0>*)<sym> = t815;

    // 0x142a4cd40: add edx, edx
    *(bytes<0>*)<sym> = t816;

    // 0x142a4cd60: shl r11d, cl
    *(bytes<0>*)<sym> = t817;

    // 0x142a4cd63: mov dword ptr [rbp - 0x70], ebx
    *(uint8_t*)0x7fff001fedc3 = t818;
    *(uint8_t*)0x7fff001fedc2 = t819;
    *(uint8_t*)0x7fff001fedc1 = t820;
    *(uint32_t*)0x7fff001fedc0 = v10070;

    // 0x142a4cd66: sub ebx, edx
    *(bytes<0>*)<sym> = t821;

    // 0x142a4cd70: and r15d, edi
    *(bytes<0>*)<sym> = t822;

    // 0x142a4cd73: and edi, r11d
    *(bytes<0>*)<sym> = t823;

    // 0x142a4cd7e: and edx, ecx
    *(bytes<0>*)<sym> = t824;

    // 0x142a4cd88: and esi, ecx
    *(bytes<0>*)<sym> = t825;

    // 0x142a4cd8a: shr r15d, 9
    *(bytes<0>*)<sym> = t826;

    // 0x142a4cd91: shr r9d, 0x12
    *(bytes<0>*)<sym> = t827;

    // 0x142a4cd9b: imul r15d, r9d
    *(bytes<0>*)<sym> = t828;

    // 0x142a4cd9f: and r9d, ecx
    *(bytes<0>*)<sym> = t829;

    // 0x142a4cda2: imul r9d, esi
    *(bytes<0>*)<sym> = t830;

    // 0x142a4cda8: mov dword ptr [rbp - 0x144], edx
    *(uint8_t*)0x7fff001fecef = t831;
    *(uint8_t*)0x7fff001fecee = t832;
    *(uint8_t*)0x7fff001feced = t833;
    *(uint8_t*)0x7fff001fecec = t834;
    *(uint32_t*)0x7fff001fecec = v10174;

    // 0x142a4cdae: imul esi, edx
    *(bytes<0>*)<sym> = t835;

    // 0x142a4cdb1: shr edi, 9
    *(bytes<0>*)<sym> = t836;

    // 0x142a4cdb4: imul ecx, edi
    *(bytes<0>*)<sym> = t837;

    // 0x142a4cdb9: shl edx, 9
    *(bytes<0>*)<sym> = t838;

    // 0x142a4cdbc: imul eax, r13d
    *(bytes<0>*)<sym> = t839;

    // 0x142a4cdc0: mov dword ptr [rbp - 0x4c], eax
    *(uint8_t*)0x7fff001fede7 = t840;
    *(uint8_t*)0x7fff001fede6 = t841;
    *(uint8_t*)0x7fff001fede5 = t842;
    *(uint8_t*)0x7fff001fede4 = t843;
    *(uint32_t*)0x7fff001fede4 = v10273;

    // 0x142a4cdc5: shl ebx, 9
    *(bytes<0>*)<sym> = t844;

    // 0x142a4cdc8: add ebx, esi
    *(bytes<0>*)<sym> = t845;

    // 0x142a4cdcc: add ebx, edx
    *(bytes<0>*)<sym> = t846;

    // 0x142a4cdd3: and eax, edx
    *(bytes<0>*)<sym> = t847;

    // 0x142a4cdd5: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = t848;
    *(uint8_t*)0x7fff001fee2a = t849;
    *(uint8_t*)0x7fff001fee29 = t850;
    *(uint32_t*)0x7fff001fee28 = v10317;

    // 0x142a4cdd8: and edx, ebx
    *(bytes<0>*)<sym> = t851;

    // 0x142a4cdda: mov dword ptr [rbp - 0x50], edx
    *(uint8_t*)0x7fff001fede3 = t852;
    *(uint8_t*)0x7fff001fede2 = t853;
    *(uint8_t*)0x7fff001fede1 = t854;
    *(uint8_t*)0x7fff001fede0 = t855;
    *(uint32_t*)0x7fff001fede0 = v10332;

    // 0x142a4cde0: and ebx, r8d
    *(bytes<0>*)<sym> = t856;

    // 0x142a4cde3: add ebx, ebx
    *(bytes<0>*)<sym> = t857;

    // 0x142a4cde5: mov dword ptr [rbp - 0x54], r8d
    *(uint8_t*)0x7fff001feddf = t858;
    *(uint8_t*)0x7fff001fedde = t859;
    *(uint8_t*)0x7fff001feddd = t860;
    *(uint8_t*)0x7fff001feddc = t861;
    *(uint32_t*)0x7fff001feddc = v10141;

    // 0x142a4cde9: sub r8d, ebx
    *(bytes<0>*)<sym> = t862;

    // 0x142a4cdf4: and ebx, edx
    *(bytes<0>*)<sym> = t863;

    // 0x142a4cdf6: and dword ptr [rbp - 0x70], edx
    *(uint8_t*)0x7fff001fedc3 = t864;
    *(uint8_t*)0x7fff001fedc2 = t865;
    *(uint8_t*)0x7fff001fedc1 = t866;
    *(uint32_t*)0x7fff001fedc0 = t867;

    // 0x142a4cdfc: and r13d, edx
    *(bytes<0>*)<sym> = t868;

    // 0x142a4cdff: imul r12d, edi
    *(bytes<0>*)<sym> = t869;

    // 0x142a4ce03: mov dword ptr [rbp - 0x14c], r12d
    *(uint8_t*)0x7fff001fece7 = t870;
    *(uint8_t*)0x7fff001fece6 = t871;
    *(uint8_t*)0x7fff001fece5 = t872;
    *(uint8_t*)0x7fff001fece4 = t873;
    *(uint32_t*)0x7fff001fece4 = v10416;

    // 0x142a4ce0a: shr ecx, 9
    *(bytes<0>*)<sym> = t874;

    // 0x142a4ce0d: mov dword ptr [rbp - 0x148], ecx
    *(uint8_t*)0x7fff001feceb = t875;
    *(uint8_t*)0x7fff001fecea = t876;
    *(uint8_t*)0x7fff001fece9 = t877;
    *(uint8_t*)0x7fff001fece8 = t878;
    *(uint32_t*)0x7fff001fece8 = v10428;

    // 0x142a4ce16: shr edx, 0x1b
    *(bytes<0>*)<sym> = t879;

    // 0x142a4ce19: imul edx, eax
    *(bytes<0>*)<sym> = t880;

    // 0x142a4ce20: shr r12d, 9
    *(bytes<0>*)<sym> = t881;

    // 0x142a4ce26: cmp esi, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t882;

    // 0x142a4ce2c: mov dword ptr [rbp - 0x4c], eax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = t883;
    *(uint32_t*)0x7fff001fede4 = t884;

    // 0x142a4ce36: shr eax, 0x12
    *(bytes<0>*)<sym> = t885;

    // 0x142a4ce39: lea ecx, [rax + r10*2]
    *(bytes<0>*)<sym> = t886;

    // 0x142a4ce40: shr r14d, 0x12
    *(bytes<0>*)<sym> = t887;

    // 0x142a4ce44: and r14d, ecx
    *(bytes<0>*)<sym> = t888;

    // 0x142a4ce4a: shr ecx, 0x12
    *(bytes<0>*)<sym> = t889;

    // 0x142a4ce4d: shr esi, 0x13
    *(bytes<0>*)<sym> = t890;

    // 0x142a4ce50: mov eax, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t867;

    // 0x142a4ce53: cmp eax, r13d
    *(bytes<0>*)<sym> = t891;

    // 0x142a4ce5b: cmp eax, ebx
    *(bytes<0>*)<sym> = t892;

    // 0x142a4ce61: sub esi, r14d
    *(bytes<0>*)<sym> = t893;

    // 0x142a4ce64: lea r14d, [rcx + rsi*2]
    *(bytes<0>*)<sym> = t894;

    // 0x142a4ce6d: and eax, r14d
    *(bytes<0>*)<sym> = t895;

    // 0x142a4ce70: imul eax, dword ptr [rbp - 0x144]
    *(bytes<0>*)<sym> = t896;

    // 0x142a4ce7c: and eax, 0x3fff
    *(bytes<0>*)<sym> = t897;

    // 0x142a4ce81: imul edi, eax
    *(bytes<0>*)<sym> = t898;

    // 0x142a4ce84: shr eax, 9
    *(bytes<0>*)<sym> = t899;

    // 0x142a4ce87: imul eax, r11d
    *(bytes<0>*)<sym> = t900;

    // 0x142a4ce8b: add edx, r15d
    *(bytes<0>*)<sym> = t901;

    // 0x142a4ce8e: add edx, edi
    *(bytes<0>*)<sym> = t902;

    // 0x142a4ce90: add edx, eax
    *(bytes<0>*)<sym> = t903;

    // 0x142a4ce92: add r9d, dword ptr [rbp - 0x14c]
    *(bytes<0>*)<sym> = t904;

    // 0x142a4ce99: add r9d, dword ptr [rbp - 0x148]
    *(bytes<0>*)<sym> = t905;

    // 0x142a4cea0: add r9d, r12d
    *(bytes<0>*)<sym> = t906;

    // 0x142a4cea3: shl edx, 9
    *(bytes<0>*)<sym> = t907;

    // 0x142a4cea9: cmp eax, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t908;

    // 0x142a4ceac: adc r9d, dword ptr [rbp - 0x4c]
    *(bytes<0>*)<sym> = t909;

    // 0x142a4ceb0: add edx, ecx
    *(bytes<0>*)<sym> = t910;

    // 0x142a4ceb2: add edx, r9d
    *(bytes<0>*)<sym> = t911;

    // 0x142a4ceb7: shl ebx, 0x12
    *(bytes<0>*)<sym> = t912;

    // 0x142a4ceba: or ebx, eax
    *(bytes<0>*)<sym> = t913;

    // 0x142a4cecd: and edx, r14d
    *(bytes<0>*)<sym> = t914;

    // 0x142a4ced0: add r8d, ebx
    *(bytes<0>*)<sym> = t915;

    // 0x142a4ced3: add ebx, dword ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = t916;

    // 0x142a4cedf: and edi, r9d
    *(bytes<0>*)<sym> = t917;

    // 0x142a4cee5: shr eax, 1
    *(bytes<0>*)<sym> = t918;

    // 0x142a4cee7: and ebx, r9d
    *(bytes<0>*)<sym> = t919;

    // 0x142a4ceea: cmp ebx, edi
    *(bytes<0>*)<sym> = t920;

    // 0x142a4cef0: cmp ebx, r13d
    *(bytes<0>*)<sym> = t921;

    // 0x142a4cef6: sub eax, edx
    *(bytes<0>*)<sym> = t922;

    // 0x142a4cefa: shl edx, 0x13
    *(bytes<0>*)<sym> = t923;

    // 0x142a4cefd: or edx, edi
    *(bytes<0>*)<sym> = t924;

    // 0x142a4ceff: shr edx, cl
    *(bytes<0>*)<sym> = t925;

    // 0x142a4cf16: mov qword ptr [r9 + rcx], rsi
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint64_t*)0x7fff001ff038 = v10909;

    // 0x142a4cf28: mov qword ptr [r9 + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v10924;

    // 0x142a4cf2c: lea ebx, [rdx + r8]
    *(bytes<0>*)<sym> = t926;

    // 0x142a4cf30: and r8d, edx
    *(bytes<0>*)<sym> = t927;

    // 0x142a4cf33: add r8d, r8d
    *(bytes<0>*)<sym> = t928;

    // 0x142a4cf38: sub ebx, r8d
    *(bytes<0>*)<sym> = t929;

    // 0x142a4cf3b: shr edi, 0x12
    *(bytes<0>*)<sym> = t930;

    // 0x142a4cf3e: lea edi, [rdi + rax*2]
    *(bytes<0>*)<sym> = t931;

    // 0x142a4cf46: shr edx, 0x12
    *(bytes<0>*)<sym> = t932;

    // 0x142a4cf49: and edx, edi
    *(bytes<0>*)<sym> = t933;

    // 0x142a4cf50: and r8d, edi
    *(bytes<0>*)<sym> = t934;

    // 0x142a4cf53: and esi, edi
    *(bytes<0>*)<sym> = t935;

    // 0x142a4cf55: shr ecx, 0x13
    *(bytes<0>*)<sym> = t936;

    // 0x142a4cf58: and ebx, edi
    *(bytes<0>*)<sym> = t937;

    // 0x142a4cf60: cmp esi, ebx
    *(bytes<0>*)<sym> = t938;

    // 0x142a4cf66: cmp esi, r8d
    *(bytes<0>*)<sym> = t939;

    // 0x142a4cf6c: sub ecx, edx
    *(bytes<0>*)<sym> = t940;

    // 0x142a4cf6e: shl ecx, 0x13
    *(bytes<0>*)<sym> = t941;

    // 0x142a4cf71: or ecx, ebx
    *(bytes<0>*)<sym> = t942;

    // 0x142a4cf9b: shr ecx, 0x12
    *(bytes<0>*)<sym> = t943;

    // 0x142a4cfaf: and edx, r9d
    *(bytes<0>*)<sym> = t944;

    // 0x142a4cfb9: add eax, ecx
    *(bytes<0>*)<sym> = t945;

    // 0x142a4cfbb: add eax, 0xba07d3c2
    *(bytes<0>*)<sym> = t946;

    // 0x142a4cfc4: and r9d, eax
    *(bytes<0>*)<sym> = t947;

    // 0x142a4cfc7: cmp r9d, edx
    *(bytes<0>*)<sym> = t948;

    // 0x142a4cfd8: mov qword ptr [r15], rsi
    *(uint8_t*)0x7fff001fee47 = t949;
    *(uint8_t*)0x7fff001fee46 = t950;
    *(uint8_t*)0x7fff001fee45 = t951;
    *(uint8_t*)0x7fff001fee44 = t952;
    *(uint8_t*)0x7fff001fee43 = t953;
    *(uint8_t*)0x7fff001fee42 = t954;
    *(uint8_t*)0x7fff001fee41 = t955;
    *(uint64_t*)0x7fff001fee40 = v11221;

    // 0x142a4cfe2: mov qword ptr [r15 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t956;
    *(uint8_t*)0x7fff001fee4e = t957;
    *(uint8_t*)0x7fff001fee4d = t958;
    *(uint8_t*)0x7fff001fee4c = t959;
    *(uint8_t*)0x7fff001fee4b = t960;
    *(uint8_t*)0x7fff001fee4a = t961;
    *(uint8_t*)0x7fff001fee49 = t962;
    *(uint64_t*)0x7fff001fee48 = v11234;

    // 0x142a4cfed: mov qword ptr [r15 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t963;
    *(uint8_t*)0x7fff001fee76 = t964;
    *(uint8_t*)0x7fff001fee75 = t965;
    *(uint8_t*)0x7fff001fee74 = t966;
    *(uint8_t*)0x7fff001fee73 = t967;
    *(uint8_t*)0x7fff001fee72 = t968;
    *(uint8_t*)0x7fff001fee71 = t969;
    *(uint64_t*)0x7fff001fee70 = v11247;

    // 0x142a4cff8: mov qword ptr [r15 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t970;
    *(uint8_t*)0x7fff001fef2e = t971;
    *(uint8_t*)0x7fff001fef2d = t972;
    *(uint8_t*)0x7fff001fef2c = t973;
    *(uint8_t*)0x7fff001fef2b = t974;
    *(uint8_t*)0x7fff001fef2a = t975;
    *(uint8_t*)0x7fff001fef29 = t976;
    *(uint64_t*)0x7fff001fef28 = v11260;

    // 0x142a4d006: mov qword ptr [r15 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t977;
    *(uint8_t*)0x7fff001fef36 = t978;
    *(uint8_t*)0x7fff001fef35 = t979;
    *(uint8_t*)0x7fff001fef34 = t980;
    *(uint8_t*)0x7fff001fef33 = t981;
    *(uint8_t*)0x7fff001fef32 = t982;
    *(uint8_t*)0x7fff001fef31 = t983;
    *(uint64_t*)0x7fff001fef30 = v11273;

    // 0x142a4d014: mov qword ptr [r15 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t984;
    *(uint8_t*)0x7fff001fef3e = t985;
    *(uint8_t*)0x7fff001fef3d = t986;
    *(uint8_t*)0x7fff001fef3c = t987;
    *(uint8_t*)0x7fff001fef3b = t988;
    *(uint8_t*)0x7fff001fef3a = t989;
    *(uint8_t*)0x7fff001fef39 = t990;
    *(uint64_t*)0x7fff001fef38 = v11286;

    // 0x142a4d021: shr edx, 8
    *(bytes<0>*)<sym> = t991;

    // 0x142a4d029: and edx, esi
    *(bytes<0>*)<sym> = t992;

    // 0x142a4d030: and esi, ecx
    *(bytes<0>*)<sym> = t993;

    // 0x142a4d032: shr esi, 5
    *(bytes<0>*)<sym> = t994;

    // 0x142a4d035: or edx, esi
    *(bytes<0>*)<sym> = t995;

    // 0x142a4d037: shl ecx, 0xb
    *(bytes<0>*)<sym> = t996;

    // 0x142a4d03a: or ecx, edx
    *(bytes<0>*)<sym> = t997;

    // 0x142a4d03e: shl edx, 8
    *(bytes<0>*)<sym> = t998;

    // 0x142a4d046: and edx, esi
    *(bytes<0>*)<sym> = t999;

    // 0x142a4d04d: and ecx, esi
    *(bytes<0>*)<sym> = t1000;

    // 0x142a4d04f: or ecx, edx
    *(bytes<0>*)<sym> = t1001;

    // 0x142a4d051: shl eax, 0x18
    *(bytes<0>*)<sym> = t1002;

    // 0x142a4d054: or eax, ecx
    *(bytes<0>*)<sym> = t1003;

    // 0x142a4d05c: shr eax, cl
    *(bytes<0>*)<sym> = t1004;

    // 0x142a4d065: lea ecx, [rax + rdx]
    *(bytes<0>*)<sym> = t1005;

    // 0x142a4d08b: cmp dl, sil
    *(bytes<0>*)<sym> = t1006;

    // 0x142a4d098: cmp dl, cl
    *(bytes<0>*)<sym> = t1007;

    // 0x142a4d0a9: and eax, ecx
    *(bytes<0>*)<sym> = t1008;

    // 0x142a4d0ab: movzx ecx, dil
    *(bytes<0>*)<sym> = t1009;
    *(bytes<0>*)<sym> = t1010;

    // 0x142a4d188: mov qword ptr [r15 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t1011;
    *(uint8_t*)0x7fff001fef46 = t1012;
    *(uint8_t*)0x7fff001fef45 = t1013;
    *(uint8_t*)0x7fff001fef44 = t1014;
    *(uint8_t*)0x7fff001fef43 = t1015;
    *(uint8_t*)0x7fff001fef42 = t1016;
    *(uint8_t*)0x7fff001fef41 = t1017;
    *(uint64_t*)0x7fff001fef40 = v11830;

    // 0x142a4d289: mov qword ptr [r15 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = t1018;
    *(uint8_t*)0x7fff001fef4e = t1019;
    *(uint8_t*)0x7fff001fef4d = t1020;
    *(uint8_t*)0x7fff001fef4c = t1021;
    *(uint8_t*)0x7fff001fef4b = t1022;
    *(uint8_t*)0x7fff001fef4a = t1023;
    *(uint8_t*)0x7fff001fef49 = t1024;
    *(uint64_t*)0x7fff001fef48 = v12106;

    // 0x142a4d325: mov qword ptr [r15 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = t1025;
    *(uint8_t*)0x7fff001fef6e = t1026;
    *(uint8_t*)0x7fff001fef6d = t1027;
    *(uint8_t*)0x7fff001fef6c = t1028;
    *(uint8_t*)0x7fff001fef6b = t1029;
    *(uint8_t*)0x7fff001fef6a = t1030;
    *(uint8_t*)0x7fff001fef69 = t1031;
    *(uint64_t*)0x7fff001fef68 = v12327;

    // 0x142a4d35d: mov qword ptr [r15 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t1032;
    *(uint8_t*)0x7fff001fef96 = t1033;
    *(uint8_t*)0x7fff001fef95 = t1034;
    *(uint8_t*)0x7fff001fef94 = t1035;
    *(uint8_t*)0x7fff001fef93 = t1036;
    *(uint8_t*)0x7fff001fef92 = t1037;
    *(uint8_t*)0x7fff001fef91 = t1038;
    *(uint64_t*)0x7fff001fef90 = v12380;

    // 0x142a4d3f9: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12491;

    // 0x142a4d47d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12654;

    // 0x142a4d525: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t1039;
    *(uint8_t*)0x7fff001fefb6 = t1040;
    *(uint8_t*)0x7fff001fefb5 = t1041;
    *(uint8_t*)0x7fff001fefb4 = t1042;
    *(uint8_t*)0x7fff001fefb3 = t1043;
    *(uint8_t*)0x7fff001fefb2 = t1044;
    *(uint8_t*)0x7fff001fefb1 = t1045;
    *(uint64_t*)0x7fff001fefb0 = v12875;

    // 0x142a4d571: mov qword ptr [r12 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t1046;
    *(uint8_t*)0x7fff001fefde = t1047;
    *(uint8_t*)0x7fff001fefdd = t1048;
    *(uint8_t*)0x7fff001fefdc = t1049;
    *(uint8_t*)0x7fff001fefdb = t1050;
    *(uint8_t*)0x7fff001fefda = t1051;
    *(uint8_t*)0x7fff001fefd9 = t1052;
    *(uint64_t*)0x7fff001fefd8 = v12974;

    // 0x14047a627: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xa6;
    *(uint64_t*)0x7fff001fee38 = 0x14047a62c;

    // 0x14047a634: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xa6;
    *(uint64_t*)0x7fff001feff8 = 0x14047a638;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t1053;
    *(uint8_t*)0x7fff001feff6 = t1054;
    *(uint8_t*)0x7fff001feff5 = t1055;
    *(uint8_t*)0x7fff001feff4 = t1056;
    *(uint8_t*)0x7fff001feff3 = t1057;
    *(uint8_t*)0x7fff001feff2 = t1058;
    *(uint8_t*)0x7fff001feff1 = t1059;
    *(uint64_t*)0x7fff001feff0 = v13183;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t1060;
    *(uint8_t*)0x7fff001fefee = t1061;
    *(uint8_t*)0x7fff001fefed = t1062;
    *(uint8_t*)0x7fff001fefec = t1063;
    *(uint8_t*)0x7fff001fefeb = t1064;
    *(uint8_t*)0x7fff001fefea = t1065;
    *(uint8_t*)0x7fff001fefe9 = t1066;
    *(uint64_t*)0x7fff001fefe8 = v13215;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t1067;
    *(uint8_t*)0x7fff001fefe6 = t1068;
    *(uint8_t*)0x7fff001fefe5 = t1069;
    *(uint8_t*)0x7fff001fefe4 = t1070;
    *(uint8_t*)0x7fff001fefe3 = t1071;
    *(uint8_t*)0x7fff001fefe2 = t1072;
    *(uint8_t*)0x7fff001fefe1 = t1073;
    *(uint64_t*)0x7fff001fefe0 = v13213;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1074;
    *(uint8_t*)0x0 = t1074;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1075;
    *(uint8_t*)0x0 = t1075;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1076;
    *(uint8_t*)0x0 = t1076;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1077;
    *(uint8_t*)0x0 = t1077;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1078;
    *(uint8_t*)0x0 = t1078;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1079;
    *(uint8_t*)0x0 = t1079;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1080;
    *(uint8_t*)0x0 = t1080;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1081;
    *(uint8_t*)0x0 = t1081;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1082;
    *(uint8_t*)0x0 = t1082;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1083;
    *(uint8_t*)0x0 = t1083;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1084;
    *(uint8_t*)0x0 = t1084;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1085;
    *(uint8_t*)0x0 = t1085;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1086;
    *(uint8_t*)0x0 = t1086;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1087;
    *(uint8_t*)0x0 = t1087;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1088;
    *(uint8_t*)0x0 = t1088;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1089;
    *(uint8_t*)0x0 = t1089;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1090;
    *(uint8_t*)0x0 = t1090;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1091;
    *(uint8_t*)0x0 = t1091;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1092;
    *(uint8_t*)0x0 = t1092;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1093;
    *(uint8_t*)0x0 = t1093;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1094;
    *(uint8_t*)0x0 = t1094;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1095;
    *(uint8_t*)0x0 = t1095;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1096;
    *(uint8_t*)0x0 = t1096;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1097;
    *(uint8_t*)0x0 = t1097;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1098;
    *(uint8_t*)0x0 = t1098;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1099;
    *(uint8_t*)0x0 = t1099;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1100;
    *(uint8_t*)0x0 = t1100;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1101;
    *(uint8_t*)0x0 = t1101;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1102;
    *(uint8_t*)0x0 = t1102;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1103;
    *(uint8_t*)0x0 = t1103;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1104;
    *(uint8_t*)0x0 = t1104;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1105;
    *(uint8_t*)0x0 = t1105;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1106;
    *(uint8_t*)0x0 = t1106;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1107;
    *(uint8_t*)0x0 = t1107;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1108;
    *(uint8_t*)0x0 = t1108;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1109;
    *(uint8_t*)0x0 = t1109;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1110;
    *(uint8_t*)0x0 = t1110;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1111;
    *(uint8_t*)0x0 = t1111;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1112;
    *(uint8_t*)0x0 = t1112;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1113;
    *(uint8_t*)0x0 = t1113;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1114;
    *(uint8_t*)0x0 = t1114;
```
