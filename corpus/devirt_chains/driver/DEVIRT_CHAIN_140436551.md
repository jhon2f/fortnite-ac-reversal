# Devirtualized pseudocode — chain driver_140436551

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140436551` |
| seed | `0x955d4e58823ce9a3` |
| insns_emulated | `3861` |
| expected_insns | `1269` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8ce57` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1197 |
| raw mem_writes | 6295 |
| stmts after lifting | 2516 |
| constant-only writes before fold | 1161 |
| constant-only writes after fold  | 1161 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 608 |
| CSE duplicate RHS avoided | 72 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.66 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8ce59
```

## CSE common sub-expressions

```
    t1 = (v3760 >> 0x36)
    t2 = (v3883 >> 0x1b)
    t3 = zext<?>(v3892)
    t4 = zext<?>(v3895)
    t5 = zext<?>(v3903)
    t6 = zext<?>(v3906)
    t7 = zext<?>(v3914)
    t8 = zext<?>(v3947)
    t9 = zext<?>(v3982)
   t10 = zext<?>(v3991)
   t11 = zext<?>(v4054)
   t12 = zext<?>(v4073)
   t13 = zext<?>(v4081)
   t14 = (v4089 >> 0x3f)
   t15 = zext<?>(v4116)
   t16 = concat(extract<63:8>(v4117), extract<7:0>(v4091))
   t17 = zext<?>(v4126)
   t18 = concat(extract<63:8>(v4127), (extract<7:0>(v4091) ^ extract<7:0>(v4081)))
   t19 = concat(extract<63:8>(v4127), ((extract<7:0>(v4091) ^ extract<7:0>(v4081)) & extract<7:0>(v4091)))
   t20 = concat(extract<63:8>(v4127), (((extract<7:0>(v4091) ^ extract<7:0>(v4081)) & extract<7:0>(v4091)) ^ extract<7:0>(v4081)))
   t21 = (v3983 << 0x1b)
   t22 = (v3948 | v4150)
   t23 = (v4157 & v4164)
   t24 = (v4063 << 0x36)
   t25 = (v4166 | v4173)
   t26 = (v4189 ^ v4187)
   t27 = (v4191 * v4187)
   t28 = (v4202 >> 0x3c)
   t29 = (v4211 >> 0x20)
   t30 = (v4213 >> (zext<64>(extract<7:0>(v4204)) & 0x3f))
   t31 = (v4229 ^ v4227)
   t32 = (v4231 * v4227)
   t33 = (v4242 >> 0x3c)
   t34 = (v4251 >> 0x20)
   t35 = (v4253 >> (zext<64>(extract<7:0>(v4244)) & 0x3f))
   t36 = (v4220 ^ v4198)
   t37 = (v4267 * v4187)
   t38 = (v4260 ^ v4238)
   t39 = (v4278 * v4227)
   t40 = (v4285 ^ v4274)
   t41 = (v4296 ^ v4289)
   t42 = (v4307 ^ v4305)
   t43 = (v4309 * v4305)
   t44 = (v4320 >> 0x3c)
   t45 = (v4329 >> 0x20)
   t46 = (v4331 >> (zext<64>(extract<7:0>(v4322)) & 0x3f))
   t47 = (v4338 ^ v4316)
   t48 = (v4345 * v4305)
   t49 = (v4352 ^ v4274)
   t50 = (v4363 ^ v4356)
   t51 = (v4365 | v4298)
   t52 = (v4180 ^ v4379)
   t53 = (v4381 * v4379)
   t54 = (v4392 >> 0x3c)
   t55 = (v4401 >> 0x20)
   t56 = (v4403 >> (zext<64>(extract<7:0>(v4394)) & 0x3f))
   t57 = (v4410 ^ v4388)
   t58 = (v4417 * v4379)
   t59 = (v4424 ^ v4274)
   t60 = (v4435 ^ v4428)
   t61 = (v4437 | v4372)
   t62 = concat(extract<63:8>(v4127), ~((((extract<7:0>(v4091) ^ extract<7:0>(v4081)) & extract<7:0>(v4091)) ^ extract<7:0>(v4081))))
   t63 = concat(extract<63:8>(v4444), ((v4449 == 0) ? 0x1 : 0x0))
   t64 = concat(extract<63:8>(v4444), (((v4449 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4091) ^ extract<7:0>(v4081)) & extract<7:0>(v4091)) ^ extract<7:0>(v4081)))))
   t65 = concat(extract<63:8>(v4091), (extract<7:0>(v4091) ^ (((v4449 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4091) ^ extract<7:0>(v4081)) & extract<7:0>(v4091)) ^ extract<7:0>(v4081))))))
   t66 = concat(extract<63:8>(v4091), ((extract<7:0>(v4091) ^ (((v4449 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4091) ^ extract<7:0>(v4081)) & extract<7:0>(v4091)) ^ extract<7:0>(v4081))))) & extract<7:0>(v4091)))
   t67 = concat(extract<63:8>(v4091), (((extract<7:0>(v4091) ^ (((v4449 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4091) ^ extract<7:0>(v4081)) & extract<7:0>(v4091)) ^ extract<7:0>(v4081))))) & extract<7:0>(v4091)) ^ (((v4449 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4091) ^ extract<7:0>(v4081)) & extract<7:0>(v4091)) ^ extract<7:0>(v4081))))))
   t68 = zext<?>(v4484)
   t69 = (v3752 * v4485)
   t70 = (v4487 + v2782)
   t71 = (v4504 + 0xfffffffffffffec8)
   t72 = (v4514 - v4506)
   t73 = (v4541 - v4506)
   t74 = (v4543 + v4532)
   t75 = (v4551 - v4528)
   t76 = (v4567 + v4559)
   t77 = (v4528 + v4506)
   t78 = (v4785 * v4491)
   t79 = (v4812 + v4820)
   t80 = (v4795 + v4881)
   t81 = (v5064 - v5082)
   t82 = (v5084 - v4539)
   t83 = (v5100 + v5092)
   t84 = (v5112 - v5082)
   t85 = (v5119 - v5127)
   t86 = (v5139 + v5131)
   t87 = (v5149 + v4881)
   t88 = (v5157 + v5127)
   t89 = (v5173 + v5165)
   t90 = (v5634 ^ v5630)
   t91 = (v5636 * v5630)
   t92 = (v5647 >> 0x3c)
   t93 = (v5656 >> 0x20)
   t94 = (v5658 >> (zext<64>(extract<7:0>(v5649)) & 0x3f))
   t95 = (v5674 ^ v5672)
   t96 = (v5676 * v5672)
   t97 = (v5687 >> 0x3c)
   t98 = (v5696 >> 0x20)
   t99 = (v5698 >> (zext<64>(extract<7:0>(v5689)) & 0x3f))
  t100 = (v5665 ^ v5643)
  t101 = (v5712 * v5630)
  t102 = (v5705 ^ v5683)
  t103 = (v5723 * v5672)
  t104 = (v5730 ^ v5719)
  t105 = (v5741 ^ v5734)
  t106 = (v5752 ^ v5750)
  t107 = (v5754 * v5750)
  t108 = (v5765 >> 0x3c)
  t109 = (v5774 >> 0x20)
  t110 = (v5776 >> (zext<64>(extract<7:0>(v5767)) & 0x3f))
  t111 = (v5783 ^ v5761)
  t112 = (v5790 * v5750)
  t113 = (v5797 ^ v5719)
  t114 = (v5808 ^ v5801)
  t115 = (v5819 ^ v5817)
  t116 = (v5821 * v5817)
  t117 = (v5832 >> 0x3c)
  t118 = (v5841 >> 0x20)
  t119 = (v5843 >> (zext<64>(extract<7:0>(v5834)) & 0x3f))
  t120 = (v5810 | v5743)
  t121 = (v5850 ^ v5828)
  t122 = (v5864 * v5817)
  t123 = (v5871 ^ v5719)
  t124 = (v5882 ^ v5875)
  t125 = (v5884 | v5857)
  t126 = concat(extract<63:8>(v5901), ((v5906 == 1) ? 0x1 : 0x0))
  t127 = concat(extract<63:8>(v5910), (v4483 | ((v5906 == 1) ? 0x1 : 0x0)))
  t128 = zext<?>(v5920)
  t129 = (v5927 ^ v5923)
  t130 = (v5929 * v5923)
  t131 = (v5940 >> 0x3c)
  t132 = (v5949 >> 0x20)
  t133 = (v5951 >> (zext<64>(extract<7:0>(v5942)) & 0x3f))
  t134 = zext<?>(v5965)
  t135 = (v5958 ^ v5936)
  t136 = (v5986 * v5923)
  t137 = (v5999 ^ v5997)
  t138 = (v6001 * v5997)
  t139 = (v6012 >> 0x3c)
  t140 = (v6021 >> 0x20)
  t141 = (v6023 >> (zext<64>(extract<7:0>(v6014)) & 0x3f))
  t142 = (v6030 ^ v6008)
  t143 = (v6037 * v5997)
  t144 = (v5993 ^ v6044)
  t145 = (v6055 ^ v6048)
  t146 = (v6066 ^ v6064)
  t147 = (v6070 * v6064)
  t148 = (v6081 >> 0x3c)
  t149 = (v6090 >> 0x20)
  t150 = (v6092 >> (zext<64>(extract<7:0>(v6083)) & 0x3f))
  t151 = (v6099 ^ v6077)
  t152 = (v6106 * v6064)
  t153 = (v6113 ^ v6044)
  t154 = (v6124 ^ v6117)
  t155 = (v6133 * v5973)
  t156 = (v5622 + v6135)
  t157 = (v6178 - v6163)
  t158 = -(v6163)
  t159 = (v6126 | v6057)
  t160 = concat(0xf72d69, ((v6218 == 1) ? 0x1 : 0x0))
  t161 = (v6224 ^ v6222)
  t162 = (v6226 * v6222)
  t163 = (v6237 >> 0x3c)
  t164 = (v6246 >> 0x20)
  t165 = (v6248 >> (zext<64>(extract<7:0>(v6239)) & 0x3f))
  t166 = concat(0xf72d69, (((v6218 == 1) ? 0x1 : 0x0) & 0x1))
  t167 = (v6255 ^ v6233)
  t168 = (v6269 * v6222)
  t169 = (v6276 ^ v6044)
  t170 = concat(0x0, ((v6295 == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v6302)
  t172 = zext<?>(v6305)
  t173 = (v6328 ^ v6326)
  t174 = (v6330 * v6326)
  t175 = (v6341 >> 0x3c)
  t176 = (v6350 >> 0x20)
  t177 = (v6352 >> (zext<64>(extract<7:0>(v6343)) & 0x3f))
  t178 = (v6359 ^ v6337)
  t179 = (v6366 * v6326)
  t180 = (v6373 ^ v6044)
  t181 = (v6395 - v5622)
  t182 = (v6397 - v6165)
  t183 = (v6405 - v6209)
  t184 = (v6421 + v6413)
  t185 = (v6423 * v6313)
  t186 = (v6209 + v6431)
  t187 = (v6188 - v6435)
  t188 = (v6460 ^ v6456)
  t189 = (v6462 * v6456)
  t190 = (v6473 >> 0x3c)
  t191 = (v6482 >> 0x20)
  t192 = (v6484 >> (zext<64>(extract<7:0>(v6475)) & 0x3f))
  t193 = (v6498 + v6448)
  t194 = (v6491 ^ v6469)
  t195 = (v6508 * v6456)
  t196 = (v6521 ^ v6519)
  t197 = (v6523 * v6519)
  t198 = (v6534 >> 0x3c)
  t199 = (v6543 >> 0x20)
  t200 = (v6545 >> (zext<64>(extract<7:0>(v6536)) & 0x3f))
  t201 = (v6552 ^ v6530)
  t202 = (v6559 * v6519)
  t203 = (v6566 ^ v6515)
  t204 = (v6577 ^ v6570)
  t205 = (v6588 ^ v6586)
  t206 = (v6590 * v6586)
  t207 = (v6601 >> 0x3c)
  t208 = (v6610 >> 0x20)
  t209 = (v6612 >> (zext<64>(extract<7:0>(v6603)) & 0x3f))
  t210 = (v6619 ^ v6597)
  t211 = (v6626 * v6586)
  t212 = (v6633 ^ v6515)
  t213 = (v6646 ^ v6644)
  t214 = (v6648 * v6644)
  t215 = (v6659 >> 0x3c)
  t216 = (v6668 >> 0x20)
  t217 = (v6670 >> (zext<64>(extract<7:0>(v6661)) & 0x3f))
  t218 = (v6684 ^ v6637)
  t219 = (v6686 | v6579)
  t220 = (v6677 ^ v6655)
  t221 = (v6700 * v6644)
  t222 = (v6707 ^ v6515)
  t223 = (v6718 ^ v6711)
  t224 = (v6720 | v6693)
  t225 = concat(0x0, ((v6767 == 1) ? 0x1 : 0x0))
  t226 = (v6790 ^ v6788)
  t227 = (v6792 * v6788)
  t228 = (v6803 >> 0x3c)
  t229 = (v6812 >> 0x20)
  t230 = (v6814 >> (zext<64>(extract<7:0>(v6805)) & 0x3f))
  t231 = (v6821 ^ v6799)
  t232 = (v6852 * v6788)
  t233 = (v6859 ^ v6515)
  t234 = (v6863 - v5622)
  t235 = (v6870 - v6878)
  t236 = (v6880 - v6209)
  t237 = (v6888 - v6431)
  t238 = (v6912 + v6904)
  t239 = (v6922 + v6878)
  t240 = (v6930 + v6435)
  t241 = (v6946 + v6960)
  t242 = zext<?>(v6991)
  t243 = zext<?>(v6994)
  t244 = zext<?>(v7002)
  t245 = zext<?>(v7011)
  t246 = zext<?>(v7016)
  t247 = zext<?>(v7024)
  t248 = zext<?>(v7033)
  t249 = zext<?>(v7042)
  t250 = zext<?>(v7051)
  t251 = (v7059 >> 0x1e)
  t252 = (v7068 >> 0x1d)
  t253 = zext<?>(v7079)
  t254 = concat(0x0, ((v7096 == 1) ? 0x1 : 0x0))
  t255 = concat(0x0, (((~(v7113) & ~(v7117)) == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v7121)
  t257 = zext<?>(v7132)
  t258 = zext<?>(v7137)
  t259 = zext<?>(v7145)
  t260 = zext<?>(v7154)
  t261 = zext<?>(v7163)
  t262 = (v7155 << 0x1e)
  t263 = (v7052 | v7171)
  t264 = (v7185 >> 0x3c)
  t265 = (v7070 >> 0x3b)
  t266 = concat(extract<63:8>(v7194), (extract<7:0>(v7194) & 0xc))
  t267 = concat(extract<63:8>(v7171), ((v7213 == 1) ? 0x1 : 0x0))
  t268 = concat(0x0, (((v7096 == 1) ? 0x1 : 0x0) & ((v7213 == 1) ? 0x1 : 0x0)))
  t269 = concat(extract<63:8>(v7122), ((v7226 == 1) ? 0x1 : 0x0))
  t270 = concat(extract<63:8>(v7122), (((v7226 == 1) ? 0x1 : 0x0) | (((v7096 == 1) ? 0x1 : 0x0) & ((v7213 == 1) ? 0x1 : 0x0))))
  t271 = zext<?>(v7241)
  t272 = zext<?>(v7249)
  t273 = concat(extract<63:8>(v7250), ((v7263 == 1) ? 0x1 : 0x0))
  t274 = concat(0x0, ((((~(v7113) & ~(v7117)) == 1) ? 0x1 : 0x0) & ((v7263 == 1) ? 0x1 : 0x0)))
  t275 = concat(extract<63:8>(v7164), (((~(v7276) & ~(v7280)) == 1) ? 0x1 : 0x0))
  t276 = concat(extract<63:8>(v7164), ((((~(v7276) & ~(v7280)) == 1) ? 0x1 : 0x0) | ((((~(v7113) & ~(v7117)) == 1) ? 0x1 : 0x0) & ((v7263 == 1) ? 0x1 : 0x0))))
  t277 = concat(extract<63:8>(v7164), (((((~(v7276) & ~(v7280)) == 1) ? 0x1 : 0x0) | ((((~(v7113) & ~(v7117)) == 1) ? 0x1 : 0x0) & ((v7263 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7194) & 0xc)))
  t278 = concat(extract<63:8>(v7122), ((((v7226 == 1) ? 0x1 : 0x0) | (((v7096 == 1) ? 0x1 : 0x0) & ((v7213 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7187)))
  t279 = (v7306 & v7178)
  t280 = concat(extract<63:8>(v7122), (((((v7226 == 1) ? 0x1 : 0x0) | (((v7096 == 1) ? 0x1 : 0x0) & ((v7213 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7187)) - (((((~(v7276) & ~(v7280)) == 1) ? 0x1 : 0x0) | ((((~(v7113) & ~(v7117)) == 1) ? 0x1 : 0x0) & ((v7263 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7194) & 0xc))))
  t281 = concat(extract<63:8>(v7122), ((((((v7226 == 1) ? 0x1 : 0x0) | (((v7096 == 1) ? 0x1 : 0x0) & ((v7213 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7187)) - (((((~(v7276) & ~(v7280)) == 1) ? 0x1 : 0x0) | ((((~(v7113) & ~(v7117)) == 1) ? 0x1 : 0x0) & ((v7263 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7194) & 0xc))) + 0x6))
  t282 = zext<?>(v7332)
  t283 = (v7333 << 0x3c)
  t284 = (v7308 | v7335)
  t285 = (v7349 - v7342)
  t286 = (v7373 - v7365)
  t287 = (v7391 - v7365)
  t288 = (v7393 - v7387)
  t289 = (v7401 * v7409)
  t290 = (v7375 - v7387)
  t291 = (v7417 - v7411)
  t292 = (v7351 - v7433)
  t293 = -(v7365)
  t294 = (v7365 + v7387)
  t295 = (v7479 - v7387)
  t296 = (v7441 - v7499)
  t297 = (v7503 - v7415)
  t298 = (v7489 - v7499)
  t299 = (v7521 - v7415)
  t300 = (v7511 + v7487)
  t301 = (v7537 + v7499)
  t302 = (v7553 * v7555)
  t303 = (v7529 - v7557)
  t304 = (v7513 - v7557)
  t305 = (v7545 + v7557)
  t306 = (v7643 - v7650)
  t307 = (v7660 + v7652)
  t308 = (v7650 + v7670)
  t309 = -(v7674)
  t310 = (v7684 * v7409)
  t311 = (v7696 - v7674)
  t312 = (v7674 + v7692)
  t313 = (v7670 + v7692)
  t314 = (v7698 - v7692)
  t315 = (v7730 | v7497)
  t316 = -(v7714)
  t317 = (v7758 * v7732)
  t318 = (v7706 + v7760)
  t319 = (v7722 - v7760)
  t320 = (v7750 - v7760)
  t321 = zext<?>(v7826)
  t322 = zext<?>(v7834)
  t323 = zext<?>(v7851)
  t324 = zext<?>(v7854)
  t325 = zext<?>(v7862)
  t326 = (v7877 >> 0x15)
  t327 = zext<?>(v7888)
  t328 = zext<?>(v7891)
  t329 = zext<?>(v7908)
  t330 = zext<?>(v7911)
  t331 = concat(0x0, (((~(v7945) & ~(v7949)) == 1) ? 0x1 : 0x0))
  t332 = zext<?>(v7978)
  t333 = (v7979 << 0x15)
  t334 = zext<?>(v8003)
  t335 = zext<?>(v8011)
  t336 = (v8039 >> 0x2a)
  t337 = zext<?>(v8048)
  t338 = zext<?>(v8051)
  t339 = zext<?>(v8066)
  t340 = zext<?>(v8069)
  t341 = concat(0x0, (((~(v8152) & ~(v8156)) == 1) ? 0x1 : 0x0))
  t342 = zext<?>(v8160)
  t343 = zext<?>(v8163)
  t344 = zext<?>(v8172)
  t345 = concat(0x0, ((v8193 == 1) ? 0x1 : 0x0))
  t346 = (v8197 & v7996)
  t347 = zext<?>(v8206)
  t348 = zext<?>(v8209)
  t349 = zext<?>(v8217)
  t350 = zext<?>(v8235)
  t351 = zext<?>(v8251)
  t352 = zext<?>(v8260)
  t353 = (v8252 << 0x2a)
  t354 = (v8199 | v8268)
  t355 = (v8282 >> 0x3f)
  t356 = zext<?>(v8291)
  t357 = concat(extract<63:8>(v8292), extract<7:0>(v8284))
  t358 = concat(extract<63:8>(v8303), (extract<7:0>(v8303) ^ extract<7:0>(v8284)))
  t359 = concat(extract<63:8>(v8292), 0x1)
  t360 = concat(extract<63:8>(v8292), 0x0)
  t361 = concat(extract<63:8>(v8292), (extract<7:0>(v8303) ^ extract<7:0>(v8284)))
  t362 = concat(extract<63:8>(v8402), (((~(v8381) & ~(v8385)) == 1) ? 0x1 : 0x0))
  t363 = concat(0x0, (((v8193 == 1) ? 0x1 : 0x0) & v7957))
  t364 = concat(0x0, ((((~(v8152) & ~(v8156)) == 1) ? 0x1 : 0x0) | (((v8193 == 1) ? 0x1 : 0x0) & v7957)))
  t365 = zext<?>(v8442)
  t366 = zext<?>(v8451)
  t367 = concat(0x0, ((v8465 == 1) ? 0x1 : 0x0))
  t368 = concat(0x0, (((v8465 == 1) ? 0x1 : 0x0) & ((((~(v8152) & ~(v8156)) == 1) ? 0x1 : 0x0) | (((v8193 == 1) ? 0x1 : 0x0) & v7957))))
  t369 = concat(0x0, ((((v8465 == 1) ? 0x1 : 0x0) & ((((~(v8152) & ~(v8156)) == 1) ? 0x1 : 0x0) | (((v8193 == 1) ? 0x1 : 0x0) & v7957))) | (((~(v8381) & ~(v8385)) == 1) ? 0x1 : 0x0)))
  t370 = concat(0x0, (((((v8465 == 1) ? 0x1 : 0x0) & ((((~(v8152) & ~(v8156)) == 1) ? 0x1 : 0x0) | (((v8193 == 1) ? 0x1 : 0x0) & v7957))) | (((~(v8381) & ~(v8385)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8303) ^ extract<7:0>(v8284))))
  t371 = zext<?>(v8491)
  t372 = (v8492 << 0x3f)
  t373 = ((extract<0:0>((v8275 >> 0x3f)) == 0) ? v8275 : (v8275 & (v8275 - 0x8000000000000000)))
  t374 = (v8502 | v8494)
  t375 = (v8549 - v8504)
  t376 = (v8559 + v8504)
  t377 = (v8582 - v8504)
  t378 = (v8592 + v8504)
  t379 = (v8617 - v8615)
  t380 = (v8692 * v8694)
  t381 = (v8694 - v8660)
  t382 = (v8718 - v8714)
  t383 = (v8726 * v8734)
  t384 = (v8781 * v8734)
  t385 = (v8734 | v8712)
  t386 = (v8793 * v8812)
  t387 = (v8824 - v8820)
  t388 = (v8842 + v8820)
  t389 = -(v8846)
  t390 = (v8887 * v8903)
  t391 = (v8879 + v8905)
  t392 = (v8895 - v8905)
  t393 = (v9004 - v8996)
  t394 = (v9026 + v9042)
  t395 = (v9006 - v9042)
  t396 = (v9034 - v9042)
  t397 = (v9068 * v9052)
  t398 = (v9060 - v9070)
  t399 = (v9044 + v9070)
  t400 = (v9052 - v9070)
  t401 = (v9155 * v8903)
  t402 = (v9167 + v9175)
  t403 = (v9200 + v6377)
  t404 = (v8771 - v8789)
  t405 = (v9249 + v9241)
  t406 = (v9241 - v9259)
  t407 = (v9271 + v9263)
  t408 = (v9273 * v8903)
  t409 = (v9263 - v9281)
  t410 = (v9293 + v9285)
  t411 = (v9317 + v8789)
  t412 = (v9325 + v9259)
  t413 = (v9333 + v9281)
  t414 = (v9357 + v9349)
  t415 = (v9359 + v6970)
  t416 = extract<63:56>(v2048)
  t417 = extract<55:48>(v2048)
  t418 = extract<47:40>(v2048)
  t419 = extract<39:32>(v2048)
  t420 = extract<31:24>(v2048)
  t421 = extract<23:16>(v2048)
  t422 = extract<15:8>(v2048)
  t423 = extract<63:56>(v2050)
  t424 = extract<55:48>(v2050)
  t425 = extract<47:40>(v2050)
  t426 = extract<39:32>(v2050)
  t427 = extract<31:24>(v2050)
  t428 = extract<23:16>(v2050)
  t429 = extract<15:8>(v2050)
  t430 = extract<63:56>(v2054)
  t431 = extract<55:48>(v2054)
  t432 = extract<47:40>(v2054)
  t433 = extract<39:32>(v2054)
  t434 = extract<31:24>(v2054)
  t435 = extract<23:16>(v2054)
  t436 = extract<15:8>(v2054)
  t437 = extract<63:56>(v2058)
  t438 = extract<55:48>(v2058)
  t439 = extract<47:40>(v2058)
  t440 = extract<39:32>(v2058)
  t441 = extract<31:24>(v2058)
  t442 = extract<23:16>(v2058)
  t443 = extract<15:8>(v2058)
  t444 = extract<63:56>(v2056)
  t445 = extract<55:48>(v2056)
  t446 = extract<47:40>(v2056)
  t447 = extract<39:32>(v2056)
  t448 = extract<31:24>(v2056)
  t449 = extract<23:16>(v2056)
  t450 = extract<15:8>(v2056)
  t451 = extract<63:56>(v2051)
  t452 = extract<55:48>(v2051)
  t453 = extract<47:40>(v2051)
  t454 = extract<39:32>(v2051)
  t455 = extract<31:24>(v2051)
  t456 = extract<23:16>(v2051)
  t457 = extract<15:8>(v2051)
  t458 = extract<63:56>(v2053)
  t459 = extract<55:48>(v2053)
  t460 = extract<47:40>(v2053)
  t461 = extract<39:32>(v2053)
  t462 = extract<31:24>(v2053)
  t463 = extract<23:16>(v2053)
  t464 = extract<15:8>(v2053)
  t465 = extract<63:56>(v2055)
  t466 = extract<55:48>(v2055)
  t467 = extract<47:40>(v2055)
  t468 = extract<39:32>(v2055)
  t469 = extract<31:24>(v2055)
  t470 = extract<23:16>(v2055)
  t471 = extract<15:8>(v2055)
  t472 = extract<63:56>(v2057)
  t473 = extract<55:48>(v2057)
  t474 = extract<47:40>(v2057)
  t475 = extract<39:32>(v2057)
  t476 = extract<31:24>(v2057)
  t477 = extract<23:16>(v2057)
  t478 = extract<15:8>(v2057)
  t479 = extract<63:56>(v2403)
  t480 = extract<55:48>(v2403)
  t481 = extract<47:40>(v2403)
  t482 = extract<39:32>(v2403)
  t483 = extract<31:24>(v2403)
  t484 = extract<23:16>(v2403)
  t485 = extract<15:8>(v2403)
  t486 = extract<63:56>(v2059)
  t487 = extract<55:48>(v2059)
  t488 = extract<47:40>(v2059)
  t489 = extract<39:32>(v2059)
  t490 = extract<31:24>(v2059)
  t491 = extract<23:16>(v2059)
  t492 = extract<15:8>(v2059)
  t493 = extract<63:56>(v2049)
  t494 = extract<55:48>(v2049)
  t495 = extract<47:40>(v2049)
  t496 = extract<39:32>(v2049)
  t497 = extract<31:24>(v2049)
  t498 = extract<23:16>(v2049)
  t499 = extract<15:8>(v2049)
  t500 = extract<63:56>(v3562)
  t501 = extract<55:48>(v3562)
  t502 = extract<47:40>(v3562)
  t503 = extract<39:32>(v3562)
  t504 = extract<31:24>(v3562)
  t505 = extract<23:16>(v3562)
  t506 = extract<15:8>(v3562)
  t507 = extract<63:56>(v3575)
  t508 = extract<55:48>(v3575)
  t509 = extract<47:40>(v3575)
  t510 = extract<39:32>(v3575)
  t511 = extract<31:24>(v3575)
  t512 = extract<23:16>(v3575)
  t513 = extract<15:8>(v3575)
  t514 = extract<63:56>(v3601)
  t515 = extract<55:48>(v3601)
  t516 = extract<47:40>(v3601)
  t517 = extract<39:32>(v3601)
  t518 = extract<31:24>(v3601)
  t519 = extract<23:16>(v3601)
  t520 = extract<15:8>(v3601)
  t521 = extract<63:56>(v3614)
  t522 = extract<55:48>(v3614)
  t523 = extract<47:40>(v3614)
  t524 = extract<39:32>(v3614)
  t525 = extract<31:24>(v3614)
  t526 = extract<23:16>(v3614)
  t527 = extract<15:8>(v3614)
  t528 = extract<63:56>(v3627)
  t529 = extract<55:48>(v3627)
  t530 = extract<47:40>(v3627)
  t531 = extract<39:32>(v3627)
  t532 = extract<31:24>(v3627)
  t533 = extract<23:16>(v3627)
  t534 = extract<15:8>(v3627)
  t535 = extract<63:56>(v3642)
  t536 = extract<55:48>(v3642)
  t537 = extract<47:40>(v3642)
  t538 = extract<39:32>(v3642)
  t539 = extract<31:24>(v3642)
  t540 = extract<23:16>(v3642)
  t541 = extract<15:8>(v3642)
  t542 = extract<63:56>(v3655)
  t543 = extract<55:48>(v3655)
  t544 = extract<47:40>(v3655)
  t545 = extract<39:32>(v3655)
  t546 = extract<31:24>(v3655)
  t547 = extract<23:16>(v3655)
  t548 = extract<15:8>(v3655)
  t549 = extract<63:56>(v3668)
  t550 = extract<55:48>(v3668)
  t551 = extract<47:40>(v3668)
  t552 = extract<39:32>(v3668)
  t553 = extract<31:24>(v3668)
  t554 = extract<23:16>(v3668)
  t555 = extract<15:8>(v3668)
  t556 = extract<63:56>(v3681)
  t557 = extract<55:48>(v3681)
  t558 = extract<47:40>(v3681)
  t559 = extract<39:32>(v3681)
  t560 = extract<31:24>(v3681)
  t561 = extract<23:16>(v3681)
  t562 = extract<15:8>(v3681)
  t563 = extract<31:0>(v3885)
  t564 = (v3892 & 0x7ffffff)
  t565 = extract<31:0>(v3640)
  t566 = (v3903 & 0x7ffffff)
  t567 = extract<63:56>(v3640)
  t568 = extract<55:48>(v3640)
  t569 = extract<47:40>(v3640)
  t570 = extract<39:32>(v3640)
  t571 = extract<31:24>(v3640)
  t572 = extract<23:16>(v3640)
  t573 = extract<15:8>(v3640)
  t574 = (v3914 & 0x7ffffff)
  t575 = (0x7ffffff & v3982)
  t576 = extract<31:0>(v3762)
  t577 = (v4054 >> 0x9)
  t578 = (v4073 & 0x1)
  t579 = extract<31:0>(v4091)
  t580 = (((extract<7:0>(v4091) ^ (((v4449 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4091) ^ extract<7:0>(v4081)) & extract<7:0>(v4091)) ^ extract<7:0>(v4081))))) & extract<7:0>(v4091)) ^ (((v4449 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4091) ^ extract<7:0>(v4081)) & extract<7:0>(v4091)) ^ extract<7:0>(v4081)))))
  t581 = zext<?>(v4483)
  t582 = extract<63:56>(v4485)
  t583 = extract<55:48>(v4485)
  t584 = extract<47:40>(v4485)
  t585 = extract<39:32>(v4485)
  t586 = extract<31:24>(v4484)
  t587 = extract<23:16>(v4484)
  t588 = extract<15:8>(v4484)
  t589 = extract<63:56>(v4577)
  t590 = extract<55:48>(v4577)
  t591 = extract<47:40>(v4577)
  t592 = extract<39:32>(v4577)
  t593 = extract<31:24>(v4577)
  t594 = extract<23:16>(v4577)
  t595 = extract<15:8>(v4577)
  t596 = extract<63:56>(v5187)
  t597 = extract<55:48>(v5187)
  t598 = extract<47:40>(v5187)
  t599 = extract<39:32>(v5187)
  t600 = extract<31:24>(v5187)
  t601 = extract<23:16>(v5187)
  t602 = extract<15:8>(v5187)
  t603 = (v4483 | ((v5906 == 1) ? 0x1 : 0x0))
  t604 = zext<?>(v5919)
  t605 = (v5920 & 0x1)
  t606 = extract<63:56>(v5966)
  t607 = extract<55:48>(v5966)
  t608 = extract<47:40>(v5966)
  t609 = extract<39:32>(v5966)
  t610 = extract<31:24>(v5965)
  t611 = extract<23:16>(v5965)
  t612 = extract<15:8>(v5965)
  t613 = extract<63:56>(v6135)
  t614 = extract<55:48>(v6135)
  t615 = extract<47:40>(v6135)
  t616 = extract<39:32>(v6135)
  t617 = extract<31:24>(v6135)
  t618 = extract<23:16>(v6135)
  t619 = extract<15:8>(v6135)
  t620 = (v6280 - v6287)
  t621 = (((v6218 == 1) ? 0x1 : 0x0) & 0x1)
  t622 = zext<?>(v6301)
  t623 = (extract<31:0>(v6299) & v6302)
  t624 = extract<63:56>(v6306)
  t625 = extract<55:48>(v6306)
  t626 = extract<47:40>(v6306)
  t627 = extract<39:32>(v6306)
  t628 = extract<31:24>(v6305)
  t629 = extract<23:16>(v6305)
  t630 = extract<15:8>(v6305)
  t631 = extract<63:56>(v6377)
  t632 = extract<55:48>(v6377)
  t633 = extract<47:40>(v6377)
  t634 = extract<39:32>(v6377)
  t635 = extract<31:24>(v6377)
  t636 = extract<23:16>(v6377)
  t637 = extract<15:8>(v6377)
  t638 = extract<63:56>(v6435)
  t639 = extract<55:48>(v6435)
  t640 = extract<47:40>(v6435)
  t641 = extract<39:32>(v6435)
  t642 = extract<31:24>(v6435)
  t643 = extract<23:16>(v6435)
  t644 = extract<15:8>(v6435)
  t645 = extract<63:56>(v6832)
  t646 = extract<55:48>(v6832)
  t647 = extract<47:40>(v6832)
  t648 = extract<39:32>(v6832)
  t649 = extract<31:24>(v6832)
  t650 = extract<23:16>(v6832)
  t651 = extract<15:8>(v6832)
  t652 = extract<63:56>(v6970)
  t653 = extract<55:48>(v6970)
  t654 = extract<47:40>(v6970)
  t655 = extract<39:32>(v6970)
  t656 = extract<31:24>(v6970)
  t657 = extract<23:16>(v6970)
  t658 = extract<15:8>(v6970)
  t659 = extract<31:0>(v6458)
  t660 = (v6991 & 0x19614e85)
  t661 = (v6994 + v6994)
  t662 = extract<31:0>((v6458 + v6989))
  t663 = (v7011 & 0x3fffffff)
  t664 = -(v7002)
  t665 = (v7024 + extract<31:0>(v6458))
  t666 = (v7033 + 0x19614e85)
  t667 = (v7042 & 0x3fffffff)
  t668 = (extract<31:0>(v7072) & 0x357e257e)
  t669 = (v7016 - 0x19614e85)
  t670 = (v7051 - v7016)
  t671 = (extract<31:0>(v7061) + extract<31:0>(v7102))
  t672 = extract<31:0>((v7122 + v7130))
  t673 = (v7132 & 0x3fffffff)
  t674 = (v7132 - v7079)
  t675 = (v7145 - extract<31:0>(v7119))
  t676 = (0x3fffffff & v7154)
  t677 = (v7121 & 0x3fffffff)
  t678 = (v7137 - 0x1abf12bf)
  t679 = (v7079 | extract<31:0>(v7119))
  t680 = -(v7241)
  t681 = (v7249 & 0x3fffffff)
  t682 = (v7163 - v7137)
  t683 = ((((((v7226 == 1) ? 0x1 : 0x0) | (((v7096 == 1) ? 0x1 : 0x0) & ((v7213 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7187)) - (((((~(v7276) & ~(v7280)) == 1) ? 0x1 : 0x0) | ((((~(v7113) & ~(v7117)) == 1) ? 0x1 : 0x0) & ((v7263 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7194) & 0xc))) + 0x6)
  t684 = zext<?>(v7331)
  t685 = extract<63:56>(v7622)
  t686 = extract<55:48>(v7622)
  t687 = extract<47:40>(v7622)
  t688 = extract<39:32>(v7622)
  t689 = extract<31:24>(v7622)
  t690 = extract<23:16>(v7622)
  t691 = extract<15:8>(v7622)
  t692 = extract<63:56>(v7732)
  t693 = extract<55:48>(v7732)
  t694 = extract<47:40>(v7732)
  t695 = extract<39:32>(v7732)
  t696 = extract<31:24>(v7732)
  t697 = extract<23:16>(v7732)
  t698 = extract<15:8>(v7732)
  t699 = extract<31:0>(v7824)
  t700 = (v7851 & 0x1fffff)
  t701 = (v7834 & 0x1fffff)
  t702 = extract<31:0>(v7881)
  t703 = (v7888 & 0x1fffff)
  t704 = -(v7862)
  t705 = extract<31:0>(v7951)
  t706 = -(extract<31:0>(v7951))
  t707 = (v7908 & 0x1fffff)
  t708 = (v7978 & 0x1fffff)
  t709 = extract<31:0>(v8041)
  t710 = (v8048 & 0x1fffff)
  t711 = extract<31:24>(v8051)
  t712 = extract<23:16>(v8051)
  t713 = extract<15:8>(v8051)
  t714 = (v8011 - v8003)
  t715 = (v7911 + v8160)
  t716 = -(v8163)
  t717 = (v8172 & 0x1fffff)
  t718 = extract<31:0>(v8195)
  t719 = (v8206 & v8160)
  t720 = (v8209 | extract<31:0>(v8158))
  t721 = (v8066 & 0x1fffff)
  t722 = -(v8217)
  t723 = (0x1fffff & v8251)
  t724 = extract<31:0>(v8284)
  t725 = (v8260 - v8235)
  t726 = extract<63:56>(v8389)
  t727 = extract<55:48>(v8389)
  t728 = extract<47:40>(v8389)
  t729 = extract<39:32>(v8389)
  t730 = extract<31:24>(v8389)
  t731 = extract<23:16>(v8389)
  t732 = extract<15:8>(v8389)
  t733 = extract<63:56>(v8402)
  t734 = extract<55:48>(v8402)
  t735 = extract<47:40>(v8402)
  t736 = extract<39:32>(v8402)
  t737 = extract<31:24>(v8402)
  t738 = extract<23:16>(v8402)
  t739 = extract<15:8>(v8402)
  t740 = extract<63:56>(v7812)
  t741 = extract<55:48>(v7812)
  t742 = extract<47:40>(v7812)
  t743 = extract<39:32>(v7812)
  t744 = extract<31:24>(v7812)
  t745 = extract<23:16>(v7812)
  t746 = extract<15:8>(v7812)
  t747 = (v8217 + v8069)
  t748 = -(v8442)
  t749 = (v8451 & 0x1fffff)
  t750 = (((((v8465 == 1) ? 0x1 : 0x0) & ((((~(v8152) & ~(v8156)) == 1) ? 0x1 : 0x0) | (((v8193 == 1) ? 0x1 : 0x0) & v7957))) | (((~(v8381) & ~(v8385)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8303) ^ extract<7:0>(v8284)))
  t751 = zext<?>(v8490)
  t752 = extract<63:56>(v8563)
  t753 = extract<55:48>(v8563)
  t754 = extract<47:40>(v8563)
  t755 = extract<39:32>(v8563)
  t756 = extract<31:24>(v8563)
  t757 = extract<23:16>(v8563)
  t758 = extract<15:8>(v8563)
  t759 = extract<63:56>(v8596)
  t760 = extract<55:48>(v8596)
  t761 = extract<47:40>(v8596)
  t762 = extract<39:32>(v8596)
  t763 = extract<31:24>(v8596)
  t764 = extract<23:16>(v8596)
  t765 = extract<15:8>(v8596)
  t766 = extract<63:56>(v8619)
  t767 = extract<55:48>(v8619)
  t768 = extract<47:40>(v8619)
  t769 = extract<39:32>(v8619)
  t770 = extract<31:24>(v8619)
  t771 = extract<23:16>(v8619)
  t772 = extract<15:8>(v8619)
  t773 = extract<63:56>(v8736)
  t774 = extract<55:48>(v8736)
  t775 = extract<47:40>(v8736)
  t776 = extract<39:32>(v8736)
  t777 = extract<31:24>(v8736)
  t778 = extract<23:16>(v8736)
  t779 = extract<15:8>(v8736)
  t780 = extract<63:56>(v8929)
  t781 = extract<55:48>(v8929)
  t782 = extract<47:40>(v8929)
  t783 = extract<39:32>(v8929)
  t784 = extract<31:24>(v8929)
  t785 = extract<23:16>(v8929)
  t786 = extract<15:8>(v8929)
  t787 = extract<63:56>(v8704)
  t788 = extract<55:48>(v8704)
  t789 = extract<47:40>(v8704)
  t790 = extract<39:32>(v8704)
  t791 = extract<31:24>(v8704)
  t792 = extract<23:16>(v8704)
  t793 = extract<15:8>(v8704)
  t794 = extract<63:56>(v8977)
  t795 = extract<55:48>(v8977)
  t796 = extract<47:40>(v8977)
  t797 = extract<39:32>(v8977)
  t798 = extract<31:24>(v8977)
  t799 = extract<23:16>(v8977)
  t800 = extract<15:8>(v8977)
  t801 = extract<63:56>(v9122)
  t802 = extract<55:48>(v9122)
  t803 = extract<47:40>(v9122)
  t804 = extract<39:32>(v9122)
  t805 = extract<31:24>(v9122)
  t806 = extract<23:16>(v9122)
  t807 = extract<15:8>(v9122)
  t808 = extract<63:56>(v9179)
  t809 = extract<55:48>(v9179)
  t810 = extract<47:40>(v9179)
  t811 = extract<39:32>(v9179)
  t812 = extract<31:24>(v9179)
  t813 = extract<23:16>(v9179)
  t814 = extract<15:8>(v9179)
  t815 = extract<63:56>(v9208)
  t816 = extract<55:48>(v9208)
  t817 = extract<47:40>(v9208)
  t818 = extract<39:32>(v9208)
  t819 = extract<31:24>(v9208)
  t820 = extract<23:16>(v9208)
  t821 = extract<15:8>(v9208)
  t822 = extract<7:0>(v9435)
  t823 = (0x2 * extract<7:0>(v9435))
  t824 = (0x3 * extract<7:0>(v9435))
  t825 = (0x4 * extract<7:0>(v9435))
  t826 = (0x5 * extract<7:0>(v9435))
  t827 = (0x6 * extract<7:0>(v9435))
  t828 = (0x7 * extract<7:0>(v9435))
  t829 = (0x8 * extract<7:0>(v9435))
  t830 = (0x9 * extract<7:0>(v9435))
  t831 = (0xa * extract<7:0>(v9435))
  t832 = (0xb * extract<7:0>(v9435))
  t833 = (0xc * extract<7:0>(v9435))
  t834 = (0xd * extract<7:0>(v9435))
  t835 = (0xe * extract<7:0>(v9435))
  t836 = (0xf * extract<7:0>(v9435))
  t837 = (0x10 * extract<7:0>(v9435))
  t838 = (0x11 * extract<7:0>(v9435))
  t839 = (0x12 * extract<7:0>(v9435))
  t840 = (0x13 * extract<7:0>(v9435))
  t841 = (0x14 * extract<7:0>(v9435))
  t842 = (0x15 * extract<7:0>(v9435))
  t843 = (0x16 * extract<7:0>(v9435))
  t844 = (0x17 * extract<7:0>(v9435))
  t845 = (0x18 * extract<7:0>(v9435))
  t846 = (0x19 * extract<7:0>(v9435))
  t847 = (0x1a * extract<7:0>(v9435))
  t848 = (0x1b * extract<7:0>(v9435))
  t849 = (0x1c * extract<7:0>(v9435))
  t850 = (0x1d * extract<7:0>(v9435))
  t851 = (0x1e * extract<7:0>(v9435))
  t852 = (0x1f * extract<7:0>(v9435))
  t853 = (0x20 * extract<7:0>(v9435))
  t854 = (0x21 * extract<7:0>(v9435))
  t855 = (0x22 * extract<7:0>(v9435))
  t856 = (0x23 * extract<7:0>(v9435))
  t857 = (0x24 * extract<7:0>(v9435))
  t858 = (0x25 * extract<7:0>(v9435))
  t859 = (0x26 * extract<7:0>(v9435))
  t860 = (0x27 * extract<7:0>(v9435))
  t861 = (0x28 * extract<7:0>(v9435))
  t862 = (0x29 * extract<7:0>(v9435))
  t863 = (0x2a * extract<7:0>(v9435))
  t864 = (0x2b * extract<7:0>(v9435))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fab296: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e708c8: mov rbp, rsp
    rbp = v2770;

    // 0x141e708d2: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141e708de: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141e708e6: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141e70911: mov rsi, rcx
    rsi = v2840;

    // 0x141e7092c: mov rcx, rdi
    rcx = v2792;

    // 0x141e70950: mov rsi, rdx
    rsi = v2805;

    // 0x141e7096f: mov rax, rsi
    rax = v2920;

    // 0x141e70975: mov rdi, rax
    rdi = v2933;

    // 0x141e70978: mov r8, rdx
    r8 = v2934;

    // 0x141e7098c: mov rax, rcx
    rax = v2913;

    // 0x141e7099c: add rax, rdi
    rax = v2938;

    // 0x141e709ca: mov r8, rax
    r8 = v2973;

    // 0x141e709d1: mov rdx, rax
    rdx = v2973;

    // 0x141e70a13: mov r14, rax
    r14 = v2973;

    // 0x141e70a99: mov r14, r15
    r14 = v2807;

    // 0x141e70ad6: mov rdx, r8
    rdx = v3453;

    // 0x141e70ae3: imul rdx, rax
    rdx = v3457;

    // 0x141e70af4: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141e70b20: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141e70b2b: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141e70b34: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141e70b46: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141e70b4f: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141e70b5b: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141e70b6a: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141e70b72: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141e70b81: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141e70b90: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141e70b9c: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141e70bc9: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2792;

    // 0x141e70bed: mov r8, rsi
    r8 = v3640;

    // 0x141e70bf0: shr r8, 0x36
    r8 = t1;

    // 0x141e70bf4: mov rdi, rax
    rdi = v3719;

    // 0x141e70bf7: mov r10, rax
    r10 = v3719;

    // 0x141e70bfe: mov r15, rax
    r15 = v3719;

    // 0x141e70c3f: mov r12, rsi
    r12 = v3640;

    // 0x141e70c42: shr r12, 0x1b
    r12 = t2;

    // 0x141e70c46: mov r13d, r12d
    r13 = t3;

    // 0x141e70c49: and r13d, ecx
    r13 = t4;

    // 0x141e70c4c: mov eax, esi
    rax = t5;

    // 0x141e70c4e: and eax, ecx
    rax = t6;

    // 0x141e70c50: mov r11d, esi
    r11 = t7;

    // 0x141e70c57: sub r11d, edi
    r11 = t7;

    // 0x141e70c5e: and r11d, ecx
    r11 = t8;

    // 0x141e70c6e: add r12d, eax
    r12 = t9;

    // 0x141e70c71: and ecx, r12d
    rcx = t10;

    // 0x141e70c90: add ecx, r8d
    rcx = t11;

    // 0x141e70c93: sub ecx, ebx
    rcx = t11;

    // 0x141e70c95: mov eax, ecx
    rax = t11;

    // 0x141e70c97: shr eax, 9
    rax = t12;

    // 0x141e70c9a: and eax, 1
    rax = t13;

    // 0x141e70c9d: mov rbx, rsi
    rbx = v3640;

    // 0x141e70ca0: shr rbx, 0x3f
    rbx = t14;

    // 0x141e70caf: mov r15d, ebx
    r15 = t15;

    // 0x141e70cb2: xor r15b, dil
    r15 = t16;

    // 0x141e70cb5: mov edi, ebx
    rdi = t17;

    // 0x141e70cb7: xor dil, al
    rdi = t18;

    // 0x141e70cba: and dil, r15b
    rdi = t19;

    // 0x141e70cbd: xor dil, al
    rdi = t20;

    // 0x141e70cc0: shl r12, 0x1b
    r12 = t21;

    // 0x141e70cc4: or r11, r12
    r11 = t22;

    // 0x141e70cd1: and r11, rax
    r11 = t23;

    // 0x141e70cd4: shl rcx, 0x36
    rcx = t24;

    // 0x141e70cd8: or r11, rcx
    r11 = t25;

    // 0x141e70ce5: mov r12, r11
    r12 = v4180;

    // 0x141e70ce8: xor r12, r10
    r12 = t26;

    // 0x141e70ceb: imul r12, r10
    r12 = t27;

    // 0x141e70cef: mov rcx, r12
    rcx = v4198;

    // 0x141e70cf2: shr rcx, 0x3c
    rcx = t28;

    // 0x141e70cf6: mov rsi, r12
    rsi = v4198;

    // 0x141e70cf9: shr rsi, 0x20
    rsi = t29;

    // 0x141e70cfd: shr rsi, cl
    rsi = t30;

    // 0x141e70d0a: mov rdx, r11
    rdx = v4180;

    // 0x141e70d0d: xor rdx, rax
    rdx = t31;

    // 0x141e70d10: imul rdx, rax
    rdx = t32;

    // 0x141e70d14: mov rcx, rdx
    rcx = v4238;

    // 0x141e70d17: shr rcx, 0x3c
    rcx = t33;

    // 0x141e70d1b: mov r13, rdx
    r13 = v4238;

    // 0x141e70d1e: shr r13, 0x20
    r13 = t34;

    // 0x141e70d22: shr r13, cl
    r13 = t35;

    // 0x141e70d25: xor rsi, r12
    rsi = t36;

    // 0x141e70d28: imul rsi, r10
    rsi = t37;

    // 0x141e70d2c: xor r13, rdx
    r13 = t38;

    // 0x141e70d2f: imul r13, rax
    r13 = t39;

    // 0x141e70d33: xor r13, rsi
    r13 = t40;

    // 0x141e70d40: xor rax, r13
    rax = t41;

    // 0x141e70d4d: mov r10, r11
    r10 = v4180;

    // 0x141e70d50: xor r10, rdx
    r10 = t42;

    // 0x141e70d53: imul r10, rdx
    r10 = t43;

    // 0x141e70d57: mov rcx, r10
    rcx = v4316;

    // 0x141e70d5a: shr rcx, 0x3c
    rcx = t44;

    // 0x141e70d5e: mov r12, r10
    r12 = v4316;

    // 0x141e70d61: shr r12, 0x20
    r12 = t45;

    // 0x141e70d65: shr r12, cl
    r12 = t46;

    // 0x141e70d68: xor r12, r10
    r12 = t47;

    // 0x141e70d6b: imul r12, rdx
    r12 = t48;

    // 0x141e70d6f: xor r12, rsi
    r12 = t49;

    // 0x141e70d7c: xor rdx, r12
    rdx = t50;

    // 0x141e70d7f: or rdx, rax
    rdx = t51;

    // 0x141e70d8c: xor r11, rax
    r11 = t52;

    // 0x141e70d8f: imul r11, rax
    r11 = t53;

    // 0x141e70d93: mov rcx, r11
    rcx = v4388;

    // 0x141e70d96: shr rcx, 0x3c
    rcx = t54;

    // 0x141e70d9a: mov r10, r11
    r10 = v4388;

    // 0x141e70d9d: shr r10, 0x20
    r10 = t55;

    // 0x141e70da1: shr r10, cl
    r10 = t56;

    // 0x141e70da4: xor r10, r11
    r10 = t57;

    // 0x141e70da7: imul r10, rax
    r10 = t58;

    // 0x141e70dab: xor r10, rsi
    r10 = t59;

    // 0x141e70db8: xor rax, r10
    rax = t60;

    // 0x141e70dbb: or rax, rdx
    rax = t61;

    // 0x141e70dbe: not dil
    rdi = t62;

    // 0x141e70dc1: setne al
    rax = t63;

    // 0x141e70dc4: and al, dil
    rax = t64;

    // 0x141e70dc7: xor bl, al
    rbx = t65;

    // 0x141e70dc9: and bl, r15b
    rbx = t66;

    // 0x141e70dcc: xor bl, al
    rbx = t67;

    // 0x141e70dce: movzx eax, bl
    rax = t68;

    // 0x141e70dd1: imul r9, rax
    r9 = t69;

    // 0x141e70dd5: mov rdi, rax
    rdi = v4485;

    // 0x141e70ddc: lea rax, [r9 + rbp]
    rax = t70;

    // 0x141e70de0: add rax, -0x138
    rax = t71;

    // 0x141e70ded: sub rcx, rax
    rcx = t72;

    // 0x141e70df0: imul rcx, qword ptr [rbp - 0x10]
    rcx = v4516;

    // 0x141e70df5: mov rsi, rcx
    rsi = v4524;

    // 0x141e70e05: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3491;

    // 0x141e70e0c: mov rdx, r13
    rdx = v4539;

    // 0x141e70e0f: sub rdx, rax
    rdx = t73;

    // 0x141e70e12: add rdx, rcx
    rdx = t74;

    // 0x141e70e15: sub rdx, rsi
    rdx = t75;

    // 0x141e70e22: add r11, rdx
    r11 = t76;

    // 0x141e70e25: add rsi, rax
    rsi = t77;

    // 0x141e70e46: mov rbx, r14
    rbx = v3381;

    // 0x141e70e59: mov r14, qword ptr [rbp - 0x40]
    r14 = v3421;

    // 0x141e70e5d: imul rsi, r14
    rsi = v4626;

    // 0x141e70e81: mov r12, qword ptr [rbp - 0x48]
    r12 = v3391;

    // 0x141e70e85: imul rcx, r12
    rcx = v4667;

    // 0x141e70eb0: mov r10, qword ptr [rbp - 0x18]
    r10 = v2840;

    // 0x141e70eb8: add rsi, rdx
    rsi = v4724;

    // 0x141e70f09: imul rdx, rdi
    rdx = t78;

    // 0x141e70f0d: add rsi, rdx
    rsi = t79;

    // 0x141e70f10: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2805;

    // 0x141e70f17: mov rcx, r8
    rcx = v4832;

    // 0x141e70f28: mov rax, rcx
    rax = v4836;

    // 0x141e70f2e: mov rdi, rax
    rdi = v4847;

    // 0x141e70f41: imul rsi, r14
    rsi = v4824;

    // 0x141e70f5f: add rax, rdi
    rax = v4852;

    // 0x141e70f6e: mov r8, rax
    r8 = v4901;

    // 0x141e70f74: add r8, r8
    r8 = v4921;

    // 0x141e70f77: lea rcx, [rax + r9]
    rcx = v4917;

    // 0x141e70f7b: mov rdi, rcx
    rdi = v4936;

    // 0x141e70f7e: sub rcx, r8
    rcx = v4936;

    // 0x141e70f81: mov r8, rax
    r8 = v4901;

    // 0x141e70fd1: lea rax, [r15 + rsi]
    rax = t80;

    // 0x141e70fd5: sub rdx, rax
    rdx = t81;

    // 0x141e70fd8: sub rdx, r13
    rdx = t82;

    // 0x141e70fe5: add rcx, rdx
    rcx = t83;

    // 0x141e70ff5: sub rdx, rax
    rdx = t84;

    // 0x141e70ff8: imul rcx, r12
    rcx = v5102;

    // 0x141e70ffc: sub rdx, rcx
    rdx = t85;

    // 0x141e71009: add rax, rdx
    rax = t86;

    // 0x141e7100f: add r15, rsi
    r15 = t87;

    // 0x141e71012: add r15, rcx
    r15 = t88;

    // 0x141e7101f: add rcx, r15
    rcx = t89;

    // 0x141e71026: add rcx, rax
    rcx = v5175;

    // 0x141e7103a: mov r9, qword ptr [rbp - 0x50]
    r9 = v3588;

    // 0x141e7103e: mov rsi, r9
    rsi = v5208;

    // 0x141e71048: mov rcx, rsi
    rcx = v5219;

    // 0x141e7104f: mov rax, rsi
    rax = v5219;

    // 0x141e71063: mov r8, r9
    r8 = v5208;

    // 0x141e71066: mov r10, r9
    r10 = v5208;

    // 0x141e71070: mov rcx, r8
    rcx = v5261;

    // 0x141e71077: mov r9, r8
    r9 = v5261;

    // 0x141e71099: mov rdi, r10
    rdi = v5252;

    // 0x141e710a3: mov rcx, rdi
    rcx = v5323;

    // 0x141e710aa: mov rdx, rdi
    rdx = v5323;

    // 0x141e710c8: mov rdi, r10
    rdi = v5252;

    // 0x141e710d2: mov rcx, rdi
    rcx = v5381;

    // 0x141e710d9: mov r8, rdi
    r8 = v5381;

    // 0x141e71131: mov r8, r10
    r8 = v5252;

    // 0x141e7113b: mov rcx, r8
    rcx = v5501;

    // 0x141e71142: mov r10, r8
    r10 = v5501;

    // 0x141e71178: mov r15, rbx
    r15 = v4614;

    // 0x141e71188: sub r11, rdx
    r11 = v5595;

    // 0x141e71195: imul r11, rax
    r11 = v5597;

    // 0x141e71199: add r11, rdx
    r11 = v5618;

    // 0x141e711a6: mov r9, qword ptr [rbp - 0x28]
    r9 = v3668;

    // 0x141e711aa: mov rsi, r9
    rsi = v5632;

    // 0x141e711ad: xor rsi, rdx
    rsi = t90;

    // 0x141e711b0: imul rsi, rdx
    rsi = t91;

    // 0x141e711b4: mov rcx, rsi
    rcx = v5643;

    // 0x141e711b7: shr rcx, 0x3c
    rcx = t92;

    // 0x141e711bb: mov rax, rsi
    rax = v5643;

    // 0x141e711be: shr rax, 0x20
    rax = t93;

    // 0x141e711c2: shr rax, cl
    rax = t94;

    // 0x141e711cf: mov r8, r9
    r8 = v5632;

    // 0x141e711d2: xor r8, rdi
    r8 = t95;

    // 0x141e711d5: imul r8, rdi
    r8 = t96;

    // 0x141e711d9: mov rcx, r8
    rcx = v5683;

    // 0x141e711dc: shr rcx, 0x3c
    rcx = t97;

    // 0x141e711e0: mov r10, r8
    r10 = v5683;

    // 0x141e711e3: shr r10, 0x20
    r10 = t98;

    // 0x141e711e7: shr r10, cl
    r10 = t99;

    // 0x141e711ea: xor rax, rsi
    rax = t100;

    // 0x141e711ed: imul rax, rdx
    rax = t101;

    // 0x141e711f1: xor r10, r8
    r10 = t102;

    // 0x141e711f4: imul r10, rdi
    r10 = t103;

    // 0x141e711f8: xor r10, rax
    r10 = t104;

    // 0x141e71205: xor rdx, r10
    rdx = t105;

    // 0x141e71212: mov rdi, r9
    rdi = v5632;

    // 0x141e71215: xor rdi, rsi
    rdi = t106;

    // 0x141e71218: imul rdi, rsi
    rdi = t107;

    // 0x141e7121c: mov rcx, rdi
    rcx = v5761;

    // 0x141e7121f: shr rcx, 0x3c
    rcx = t108;

    // 0x141e71223: mov r8, rdi
    r8 = v5761;

    // 0x141e71226: shr r8, 0x20
    r8 = t109;

    // 0x141e7122a: shr r8, cl
    r8 = t110;

    // 0x141e7122d: xor r8, rdi
    r8 = t111;

    // 0x141e71230: imul r8, rsi
    r8 = t112;

    // 0x141e71234: xor r8, rax
    r8 = t113;

    // 0x141e71241: xor rdi, r8
    rdi = t114;

    // 0x141e7124e: mov r8, r9
    r8 = v5632;

    // 0x141e71251: xor r8, rsi
    r8 = t115;

    // 0x141e71254: imul r8, rsi
    r8 = t116;

    // 0x141e71258: mov rcx, r8
    rcx = v5828;

    // 0x141e7125b: shr rcx, 0x3c
    rcx = t117;

    // 0x141e7125f: mov r10, r8
    r10 = v5828;

    // 0x141e71262: shr r10, 0x20
    r10 = t118;

    // 0x141e71266: shr r10, cl
    r10 = t119;

    // 0x141e71269: or rdi, rdx
    rdi = t120;

    // 0x141e7126c: xor r10, r8
    r10 = t121;

    // 0x141e7126f: imul r10, rsi
    r10 = t122;

    // 0x141e71273: xor r10, rax
    r10 = t123;

    // 0x141e71280: xor rax, r10
    rax = t124;

    // 0x141e71290: or rax, rdi
    rax = t125;

    // 0x141e71293: sete al
    rax = t126;

    // 0x141e71296: mov r13, qword ptr [rbp - 0x30]
    r13 = v4485;

    // 0x141e7129a: or r13b, al
    r13 = t127;

    // 0x141e7129d: movzx r8d, r13b
    r8 = t128;

    // 0x141e712ab: mov r10, r9
    r10 = v5632;

    // 0x141e712ae: mov rdi, r9
    rdi = v5632;

    // 0x141e712b1: xor rdi, rax
    rdi = t129;

    // 0x141e712b4: imul rdi, rax
    rdi = t130;

    // 0x141e712b8: mov rcx, rdi
    rcx = v5936;

    // 0x141e712bb: shr rcx, 0x3c
    rcx = t131;

    // 0x141e712bf: mov rdx, rdi
    rdx = v5936;

    // 0x141e712c2: shr rdx, 0x20
    rdx = t132;

    // 0x141e712c6: shr rdx, cl
    rdx = t133;

    // 0x141e712c9: and r8d, r14d
    r8 = t134;

    // 0x141e712cc: mov r9, r8
    r9 = v5966;

    // 0x141e712d6: xor rdx, rdi
    rdx = t135;

    // 0x141e712d9: imul rdx, rax
    rdx = t136;

    // 0x141e712e7: mov r8, r10
    r8 = v5925;

    // 0x141e712ea: xor r8, rdi
    r8 = t137;

    // 0x141e712ed: imul r8, rdi
    r8 = t138;

    // 0x141e712f1: mov rcx, r8
    rcx = v6008;

    // 0x141e712f4: shr rcx, 0x3c
    rcx = t139;

    // 0x141e712f8: mov rax, r8
    rax = v6008;

    // 0x141e712fb: shr rax, 0x20
    rax = t140;

    // 0x141e712ff: shr rax, cl
    rax = t141;

    // 0x141e71302: xor rax, r8
    rax = t142;

    // 0x141e71305: imul rax, rdi
    rax = t143;

    // 0x141e71309: xor rdx, rax
    rdx = t144;

    // 0x141e71316: xor rdi, rdx
    rdi = t145;

    // 0x141e71323: mov r8, r10
    r8 = v5925;

    // 0x141e71326: mov rsi, r10
    rsi = v5925;

    // 0x141e71329: xor r8, rdx
    r8 = t146;

    // 0x141e7132c: imul r8, rdx
    r8 = t147;

    // 0x141e71330: mov rcx, r8
    rcx = v6077;

    // 0x141e71333: shr rcx, 0x3c
    rcx = t148;

    // 0x141e71337: mov r10, r8
    r10 = v6077;

    // 0x141e7133a: shr r10, 0x20
    r10 = t149;

    // 0x141e7133e: shr r10, cl
    r10 = t150;

    // 0x141e71341: xor r10, r8
    r10 = t151;

    // 0x141e71344: imul r10, rdx
    r10 = t152;

    // 0x141e71348: xor r10, rax
    r10 = t153;

    // 0x141e71355: xor rcx, r10
    rcx = t154;

    // 0x141e71358: mov r8, rbx
    r8 = v5893;

    // 0x141e7135b: imul r8, r9
    r8 = t155;

    // 0x141e71362: mov r13, r15
    r13 = v5586;

    // 0x141e7136c: mov r9, r12
    r9 = v4675;

    // 0x141e71372: lea rdx, [r11 + r8]
    rdx = t156;

    // 0x141e71376: mov r14, r8
    r14 = v6135;

    // 0x141e7138a: sub r15, rdx
    r15 = t157;

    // 0x141e7138d: neg rdx
    rdx = t158;

    // 0x141e71398: imul r15, r8
    r15 = v6180;

    // 0x141e7139c: or rcx, rdi
    rcx = t159;

    // 0x141e7139f: sete bl
    rbx = t160;

    // 0x141e713ac: mov r8, rsi
    r8 = v6068;

    // 0x141e713af: xor r8, rdi
    r8 = t161;

    // 0x141e713b2: imul r8, rdi
    r8 = t162;

    // 0x141e713b6: mov rcx, r8
    rcx = v6233;

    // 0x141e713b9: shr rcx, 0x3c
    rcx = t163;

    // 0x141e713bd: mov r10, r8
    r10 = v6233;

    // 0x141e713c0: shr r10, 0x20
    r10 = t164;

    // 0x141e713c4: shr r10, cl
    r10 = t165;

    // 0x141e713c7: and bl, r9b
    rbx = t166;

    // 0x141e713ca: xor r10, r8
    r10 = t167;

    // 0x141e713cd: imul r10, rdi
    r10 = t168;

    // 0x141e713d1: xor r10, rax
    r10 = t169;

    // 0x141e713e6: sete dil
    rdi = t170;

    // 0x141e713ea: movzx ecx, bl
    rcx = t171;

    // 0x141e713ed: and edi, ecx
    rdi = t172;

    // 0x141e713ef: mov r10, rdi
    r10 = v6306;

    // 0x141e71400: mov r8, rsi
    r8 = v6068;

    // 0x141e71403: xor r8, rdi
    r8 = t173;

    // 0x141e71406: imul r8, rdi
    r8 = t174;

    // 0x141e7140a: mov rcx, r8
    rcx = v6337;

    // 0x141e7140d: shr rcx, 0x3c
    rcx = t175;

    // 0x141e71411: mov r9, r8
    r9 = v6337;

    // 0x141e71414: shr r9, 0x20
    r9 = t176;

    // 0x141e71418: shr r9, cl
    r9 = t177;

    // 0x141e7141b: xor r9, r8
    r9 = t178;

    // 0x141e7141e: imul r9, rdi
    r9 = t179;

    // 0x141e71422: xor r9, rax
    r9 = t180;

    // 0x141e7142c: mov rax, r9
    rax = v6377;

    // 0x141e7142f: sub rax, r11
    rax = t181;

    // 0x141e71432: sub rax, r14
    rax = t182;

    // 0x141e71435: sub rax, r15
    rax = t183;

    // 0x141e71442: add rbx, rax
    rbx = t184;

    // 0x141e71445: imul rbx, r10
    rbx = t185;

    // 0x141e71449: lea rax, [r15 + rbx]
    rax = t186;

    // 0x141e71454: sub rdx, rax
    rdx = t187;

    // 0x141e71461: mov r14, qword ptr [rbp - 0x58]
    r14 = v3601;

    // 0x141e71465: mov r10, r14
    r10 = v6458;

    // 0x141e71468: xor r10, r8
    r10 = t188;

    // 0x141e7146b: imul r10, r8
    r10 = t189;

    // 0x141e7146f: mov rcx, r10
    rcx = v6469;

    // 0x141e71472: shr rcx, 0x3c
    rcx = t190;

    // 0x141e71476: mov rdi, r10
    rdi = v6469;

    // 0x141e71479: shr rdi, 0x20
    rdi = t191;

    // 0x141e7147d: shr rdi, cl
    rdi = t192;

    // 0x141e7148a: add rsi, rdx
    rsi = t193;

    // 0x141e7148d: xor rdi, r10
    rdi = t194;

    // 0x141e71490: imul rdi, r8
    rdi = t195;

    // 0x141e7149e: mov r8, r14
    r8 = v6458;

    // 0x141e714a1: xor r8, rdx
    r8 = t196;

    // 0x141e714a4: imul r8, rdx
    r8 = t197;

    // 0x141e714a8: mov rcx, r8
    rcx = v6530;

    // 0x141e714ab: shr rcx, 0x3c
    rcx = t198;

    // 0x141e714af: mov r10, r8
    r10 = v6530;

    // 0x141e714b2: shr r10, 0x20
    r10 = t199;

    // 0x141e714b6: shr r10, cl
    r10 = t200;

    // 0x141e714b9: xor r10, r8
    r10 = t201;

    // 0x141e714bc: imul r10, rdx
    r10 = t202;

    // 0x141e714c0: xor r10, rdi
    r10 = t203;

    // 0x141e714cd: xor rdx, r10
    rdx = t204;

    // 0x141e714da: mov r12, r14
    r12 = v6458;

    // 0x141e714dd: xor r12, r8
    r12 = t205;

    // 0x141e714e0: imul r12, r8
    r12 = t206;

    // 0x141e714e4: mov rcx, r12
    rcx = v6597;

    // 0x141e714e7: shr rcx, 0x3c
    rcx = t207;

    // 0x141e714eb: mov r10, r12
    r10 = v6597;

    // 0x141e714ee: shr r10, 0x20
    r10 = t208;

    // 0x141e714f2: shr r10, cl
    r10 = t209;

    // 0x141e714f5: xor r10, r12
    r10 = t210;

    // 0x141e714f8: imul r10, r8
    r10 = t211;

    // 0x141e714fc: xor r10, rdi
    r10 = t212;

    // 0x141e71509: mov r9, r14
    r9 = v6458;

    // 0x141e7150c: xor r9, r8
    r9 = t213;

    // 0x141e7150f: imul r9, r8
    r9 = t214;

    // 0x141e71513: mov rcx, r9
    rcx = v6655;

    // 0x141e71516: shr rcx, 0x3c
    rcx = t215;

    // 0x141e7151a: mov r12, r9
    r12 = v6655;

    // 0x141e7151d: shr r12, 0x20
    r12 = t216;

    // 0x141e71521: shr r12, cl
    r12 = t217;

    // 0x141e7152e: xor rcx, r10
    rcx = t218;

    // 0x141e71531: or rcx, rdx
    rcx = t219;

    // 0x141e71534: xor r12, r9
    r12 = t220;

    // 0x141e71537: imul r12, r8
    r12 = t221;

    // 0x141e7153b: xor r12, rdi
    r12 = t222;

    // 0x141e71548: xor rdx, r12
    rdx = t223;

    // 0x141e7154b: mov r10, qword ptr [rbp - 0x18]
    r10 = v2840;

    // 0x141e71563: or rdx, rcx
    rdx = t224;

    // 0x141e71566: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4577;

    // 0x141e7156a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4866;

    // 0x141e71576: sete al
    rax = t225;

    // 0x141e71583: mov r8, r14
    r8 = v6458;

    // 0x141e71586: xor r8, rdx
    r8 = t226;

    // 0x141e71589: imul r8, rdx
    r8 = t227;

    // 0x141e7158d: mov rcx, r8
    rcx = v6799;

    // 0x141e71590: shr rcx, 0x3c
    rcx = t228;

    // 0x141e71594: mov r9, r8
    r9 = v6799;

    // 0x141e71597: shr r9, 0x20
    r9 = t229;

    // 0x141e7159b: shr r9, cl
    r9 = t230;

    // 0x141e715a8: mov r12, qword ptr [rbp - 0xf8]
    r12 = v4738;

    // 0x141e715af: mov r13, qword ptr [rbp - 0xf0]
    r13 = v5187;

    // 0x141e715bd: xor r9, r8
    r9 = t231;

    // 0x141e715c0: imul r9, rdx
    r9 = t232;

    // 0x141e715c4: xor r9, rdi
    r9 = t233;

    // 0x141e715c7: sub r9, r11
    r9 = t234;

    // 0x141e715ca: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v6135;

    // 0x141e715d1: sub r9, rdx
    r9 = t235;

    // 0x141e715d4: sub r9, r15
    r9 = t236;

    // 0x141e715d7: sub r9, rbx
    r9 = t237;

    // 0x141e715da: sub r9, rsi
    r9 = v6896;

    // 0x141e715e7: add rcx, r9
    rcx = t238;

    // 0x141e715f1: add r11, rdx
    r11 = t239;

    // 0x141e715f4: add r11, qword ptr [rbp - 0xe8]
    r11 = t240;

    // 0x141e715fb: add r11, rsi
    r11 = v6938;

    // 0x141e71602: mov r15, rax
    r15 = v6845;

    // 0x141e7160f: add r11, rax
    r11 = t241;

    // 0x141e71612: add r11, rcx
    r11 = v6962;

    // 0x141e7161e: mov ecx, r14d
    rcx = t242;

    // 0x141e71621: and ecx, esi
    rcx = t243;

    // 0x141e71623: add ecx, ecx
    rcx = t244;

    // 0x141e71625: lea ebx, [r14 + rsi]
    rbx = t245;

    // 0x141e7162e: and ebx, eax
    rbx = t246;

    // 0x141e71630: neg ecx
    rcx = t247;

    // 0x141e71632: add ecx, r14d
    rcx = t248;

    // 0x141e71635: add ecx, 0x19614e85
    rcx = t249;

    // 0x141e7163b: and ecx, eax
    rcx = t250;

    // 0x141e7163d: mov r10, r14
    r10 = v6458;

    // 0x141e71640: shr r10, 0x1e
    r10 = t251;

    // 0x141e71644: mov rdx, r14
    rdx = v6458;

    // 0x141e71647: mov r9, r14
    r9 = v6458;

    // 0x141e7164a: shr rdx, 0x1d
    rdx = t252;

    // 0x141e7164e: and edx, 0x357e257e
    rdx = t253;

    // 0x141e71658: setb dil
    rdi = t254;

    // 0x141e71660: seta sil
    rsi = t255;

    // 0x141e71664: add r10d, edi
    r10 = t256;

    // 0x141e7166d: lea r8d, [r10 + r14]
    r8 = t257;

    // 0x141e71671: mov ebx, r8d
    rbx = t257;

    // 0x141e71674: and ebx, eax
    rbx = t258;

    // 0x141e71676: sub r8d, edx
    r8 = t259;

    // 0x141e71679: sub r8d, esi
    r8 = t260;

    // 0x141e7167c: and eax, r8d
    rax = t261;

    // 0x141e7167f: shl r8, 0x1e
    r8 = t262;

    // 0x141e71683: or rcx, r8
    rcx = t263;

    // 0x141e71686: mov r11, r9
    r11 = v7070;

    // 0x141e71689: shr r11, 0x3c
    r11 = t264;

    // 0x141e7168d: shr r9, 0x3b
    r9 = t265;

    // 0x141e71691: and r9b, 0xc
    r9 = t266;

    // 0x141e7169c: sete r8b
    r8 = t267;

    // 0x141e716a0: and dil, r8b
    rdi = t268;

    // 0x141e716a6: setb r10b
    r10 = t269;

    // 0x141e716aa: or r10b, dil
    r10 = t270;

    // 0x141e716ad: or edx, esi
    rdx = t271;

    // 0x141e716af: neg edx
    rdx = t272;

    // 0x141e716b7: sete dl
    rdx = t273;

    // 0x141e716ba: and sil, dl
    rsi = t274;

    // 0x141e716bf: seta al
    rax = t275;

    // 0x141e716c2: or al, sil
    rax = t276;

    // 0x141e716c5: or al, r9b
    rax = t277;

    // 0x141e716c8: add r10b, r11b
    r10 = t278;

    // 0x141e716d5: and rdx, rcx
    rdx = t279;

    // 0x141e716d8: sub r10b, al
    r10 = t280;

    // 0x141e716db: add r10b, 6
    r10 = t281;

    // 0x141e716df: movzx eax, r10b
    rax = t282;

    // 0x141e716e3: shl rax, 0x3c
    rax = t283;

    // 0x141e716e7: or rdx, rax
    rdx = t284;

    // 0x141e716ea: mov r9, qword ptr [rbp - 0x60]
    r9 = v3562;

    // 0x141e716ee: sub r9, rdx
    r9 = t285;

    // 0x141e716f1: mov rcx, r9
    rcx = v7351;

    // 0x141e716f9: add rdx, rcx
    rdx = v7342;

    // 0x141e716fc: mov rax, qword ptr [rbp - 0xc8]
    rax = v3655;

    // 0x141e71703: sub rax, rdx
    rax = t286;

    // 0x141e71706: mov rdi, rax
    rdi = v7375;

    // 0x141e71709: mov r11, qword ptr [rbp - 0xa8]
    r11 = v5605;

    // 0x141e71710: imul rdi, r11
    rdi = v7383;

    // 0x141e71714: mov r8, qword ptr [rbp - 0x70]
    r8 = v3640;

    // 0x141e71718: sub r8, rdx
    r8 = t287;

    // 0x141e7171b: sub r8, rdi
    r8 = t288;

    // 0x141e7171e: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v5966;

    // 0x141e71725: imul r8, rbx
    r8 = t289;

    // 0x141e71729: mov r14, r8
    r14 = v7411;

    // 0x141e7172c: sub rax, rdi
    rax = t290;

    // 0x141e7172f: sub rax, r8
    rax = t291;

    // 0x141e71732: add rcx, rdi
    rcx = v7387;

    // 0x141e71735: sub r9, rcx
    r9 = t292;

    // 0x141e71738: mov r8, qword ptr [rbp - 0x98]
    r8 = v5586;

    // 0x141e71748: mov r10, qword ptr [rbp - 0x78]
    r10 = v3769;

    // 0x141e7174c: mov rsi, r10
    rsi = v7468;

    // 0x141e71752: sub rsi, rdx
    rsi = t293;

    // 0x141e71755: lea rcx, [rdx + rdi]
    rcx = t294;

    // 0x141e71759: sub rsi, rdi
    rsi = t295;

    // 0x141e7175c: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6196;

    // 0x141e71760: imul rax, rdi
    rax = v7425;

    // 0x141e71764: sub r9, rax
    r9 = t296;

    // 0x141e71767: mov rdx, r14
    rdx = v7415;

    // 0x141e7176a: sub r9, r14
    r9 = t297;

    // 0x141e7176d: sub rsi, rax
    rsi = t298;

    // 0x141e71770: sub rsi, r14
    rsi = t299;

    // 0x141e71773: add rdx, rcx
    rdx = t300;

    // 0x141e71776: add rdx, rax
    rdx = t301;

    // 0x141e71779: mov rax, r9
    rax = v7513;

    // 0x141e7177c: mov r14, qword ptr [rbp - 0x48]
    r14 = v6306;

    // 0x141e71780: imul rax, r14
    rax = t302;

    // 0x141e71784: sub rsi, rax
    rsi = t303;

    // 0x141e71787: sub r9, rax
    r9 = t304;

    // 0x141e7178a: add rdx, rax
    rdx = t305;

    // 0x141e7178d: mov r12, qword ptr [rbp - 0x30]
    r12 = v6738;

    // 0x141e71795: sub r9, rsi
    r9 = v7569;

    // 0x141e71798: add rdx, rsi
    rdx = v7577;

    // 0x141e717a3: add rdx, r9
    rdx = v7599;

    // 0x141e717b7: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3575;

    // 0x141e717bb: sub rax, rcx
    rax = t306;

    // 0x141e717c8: add r9, rax
    r9 = t307;

    // 0x141e717cb: imul r9, r11
    r9 = v7662;

    // 0x141e717cf: add rcx, r9
    rcx = t308;

    // 0x141e717d2: mov rax, qword ptr [rbp - 0x10]
    rax = v6773;

    // 0x141e717d6: sub rax, rcx
    rax = t309;

    // 0x141e717d9: imul rax, rbx
    rax = t310;

    // 0x141e717dd: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3668;

    // 0x141e717e1: sub rdx, rcx
    rdx = t311;

    // 0x141e717e4: add rcx, rax
    rcx = t312;

    // 0x141e717e7: add r9, rax
    r9 = t313;

    // 0x141e717ea: sub rdx, rax
    rdx = t314;

    // 0x141e717ed: mov rsi, r14
    rsi = v7555;

    // 0x141e717f0: or rsi, rdi
    rsi = t315;

    // 0x141e717f7: neg r9
    r9 = t316;

    // 0x141e717fa: mov rax, r9
    rax = v7750;

    // 0x141e717fd: imul rax, rsi
    rax = t317;

    // 0x141e71801: add rcx, rax
    rcx = t318;

    // 0x141e71804: sub rdx, rax
    rdx = t319;

    // 0x141e71807: sub r9, rax
    r9 = t320;

    // 0x141e7180e: add rcx, rdx
    rcx = v7764;

    // 0x141e71811: sub r9, rdx
    r9 = v7780;

    // 0x141e71818: add r9, rcx
    r9 = v7792;

    // 0x141e7181b: mov rdx, r10
    rdx = v7468;

    // 0x141e71820: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3614;

    // 0x141e71824: or eax, ecx
    rax = t321;

    // 0x141e71826: lea r14d, [r10 + rcx]
    r14 = t322;

    // 0x141e7182a: mov r15, r10
    r15 = v7468;

    // 0x141e7182d: mov esi, r14d
    rsi = t322;

    // 0x141e71839: mov eax, ecx
    rax = t323;

    // 0x141e7183b: and eax, r11d
    rax = t324;

    // 0x141e7183e: and esi, r11d
    rsi = t325;

    // 0x141e71844: mov r8, rcx
    r8 = v7824;

    // 0x141e71847: mov r13, rcx
    r13 = v7824;

    // 0x141e7184a: shr r8, 0x15
    r8 = t326;

    // 0x141e7184e: mov r12d, r8d
    r12 = t327;

    // 0x141e71851: and r12d, r11d
    r12 = t328;

    // 0x141e71854: mov rcx, r10
    rcx = v7468;

    // 0x141e7185b: lea r10d, [rcx + r8]
    r10 = t329;

    // 0x141e7185f: or r8d, ecx
    r8 = t330;

    // 0x141e7186e: seta al
    rax = t331;

    // 0x141e71874: add r10d, edx
    r10 = t329;

    // 0x141e71877: mov ebx, r10d
    rbx = t329;

    // 0x141e7187d: sub r10d, eax
    r10 = t332;

    // 0x141e71880: mov edi, r10d
    rdi = t332;

    // 0x141e71883: shl r10, 0x15
    r10 = t333;

    // 0x141e71887: or r14, r10
    r14 = v7989;

    // 0x141e7188a: and ebx, r11d
    rbx = t334;

    // 0x141e7188d: and edi, r11d
    rdi = t335;

    // 0x141e71890: mov rsi, r15
    rsi = v7837;

    // 0x141e7189b: mov r15, r13
    r15 = v7879;

    // 0x141e7189e: shr r15, 0x2a
    r15 = t336;

    // 0x141e718a2: mov eax, r15d
    rax = t337;

    // 0x141e718a5: and eax, r11d
    rax = t338;

    // 0x141e718ab: lea eax, [rsi + r15]
    rax = t339;

    // 0x141e718af: or r15d, esi
    r15 = t340;

    // 0x141e718dd: seta r10b
    r10 = t341;

    // 0x141e718e1: mov ecx, dword ptr [rbp - 0x28]
    rcx = t342;

    // 0x141e718e4: add r8d, ecx
    r8 = t343;

    // 0x141e718e7: neg r8d
    r8 = t344;

    // 0x141e718f3: sete bl
    rbx = t345;

    // 0x141e71900: and r8, r14
    r8 = t346;

    // 0x141e71903: mov r14d, ebx
    r14 = t347;

    // 0x141e71906: and r14d, ecx
    r14 = t348;

    // 0x141e71909: or r14d, r10d
    r14 = t349;

    // 0x141e7190c: add eax, edx
    rax = t339;

    // 0x141e7190e: mov edi, eax
    rdi = t339;

    // 0x141e71910: and edi, r11d
    rdi = t350;

    // 0x141e71916: sub eax, r14d
    rax = t351;

    // 0x141e71919: and r11d, eax
    r11 = t352;

    // 0x141e7191c: shl rax, 0x2a
    rax = t353;

    // 0x141e71920: or r8, rax
    r8 = t354;

    // 0x141e71923: mov rax, qword ptr [rbp - 0x80]
    rax = v3614;

    // 0x141e71927: shr rax, 0x3f
    rax = t355;

    // 0x141e7192b: mov ecx, eax
    rcx = t356;

    // 0x141e7192d: mov r12, qword ptr [rbp - 0x118]
    r12 = v4098;

    // 0x141e71934: xor cl, r12b
    rcx = t357;

    // 0x141e71937: or al, r12b
    rax = v8284;

    // 0x141e7193a: xor al, cl
    rax = t358;

    // 0x141e71953: sete cl
    rcx = t359;

    // 0x141e71956: and cl, r13b
    rcx = t360;

    // 0x141e71959: or cl, r12b
    rcx = t360;

    // 0x141e7195c: xor cl, al
    rcx = t361;

    // 0x141e71961: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x141e71968: mov rax, qword ptr [rbp - 0x18]
    rax = v6970;

    // 0x141e71970: mov rax, qword ptr [rbp - 0x70]
    rax = v7622;

    // 0x141e7197e: seta al
    rax = t362;

    // 0x141e71981: and bl, byte ptr [rbp - 0x28]
    rbx = t363;

    // 0x141e71984: or r10b, bl
    r10 = t364;

    // 0x141e71987: add r14d, r15d
    r14 = t365;

    // 0x141e7198a: neg r14d
    r14 = t366;

    // 0x141e71994: sete dl
    rdx = t367;

    // 0x141e71997: and dl, r10b
    rdx = t368;

    // 0x141e7199a: or dl, al
    rdx = t369;

    // 0x141e7199c: xor dl, cl
    rdx = t370;

    // 0x141e7199e: movzx eax, dl
    rax = t371;

    // 0x141e719a1: shl rax, 0x3f
    rax = t372;

    // 0x141e719a5: btr r8, 0x3f
    r8 = t373;

    // 0x141e719aa: or r8, rax
    r8 = t374;

    // 0x141e719b7: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5586;

    // 0x141e719cc: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6958;

    // 0x141e719d0: or rdx, rdi
    rdx = v8533;

    // 0x141e719d3: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3614;

    // 0x141e719d7: sub rcx, r8
    rcx = t375;

    // 0x141e719da: imul rcx, rdx
    rcx = v8551;

    // 0x141e719de: add rcx, r8
    rcx = t376;

    // 0x141e719e9: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3627;

    // 0x141e719f0: sub rcx, r8
    rcx = t377;

    // 0x141e719f3: imul rcx, rdx
    rcx = v8584;

    // 0x141e719f7: add rcx, r8
    rcx = t378;

    // 0x141e71a02: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3588;

    // 0x141e71a06: mov r8, qword ptr [rbp - 0x88]
    r8 = v3681;

    // 0x141e71a0d: sub r8, rcx
    r8 = t379;

    // 0x141e71a17: mov r11, qword ptr [rbp - 0x20]
    r11 = v5562;

    // 0x141e71a1f: add rcx, r8
    rcx = v8615;

    // 0x141e71a25: mov rsi, rcx
    rsi = v8644;

    // 0x141e71a39: mov r12, rdi
    r12 = v8540;

    // 0x141e71a3c: or r12, qword ptr [rbp - 0x30]
    r12 = v6738;

    // 0x141e71a4a: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3642;

    // 0x141e71a51: imul r10, rdi
    r10 = t380;

    // 0x141e71a59: add r10, rdi
    r10 = v8694;

    // 0x141e71a5c: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5605;

    // 0x141e71a63: imul r9, rcx
    r9 = v8675;

    // 0x141e71a67: sub rdi, rsi
    rdi = t381;

    // 0x141e71a6a: sub rdi, r9
    rdi = t382;

    // 0x141e71a6d: mov rax, qword ptr [rbp - 0xa0]
    rax = v5966;

    // 0x141e71a74: imul rdi, rax
    rdi = t383;

    // 0x141e71a97: add rbx, rsi
    rbx = v8757;

    // 0x141e71a9a: imul rbx, rcx
    rbx = v8759;

    // 0x141e71aae: imul r14, rax
    r14 = t384;

    // 0x141e71ab2: or rax, rcx
    rax = t385;

    // 0x141e71abf: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2805;

    // 0x141e71ac6: mov r11, r15
    r11 = v8802;

    // 0x141e71acd: mov r13, qword ptr [rbp - 0x128]
    r13 = v3365;

    // 0x141e71ad4: add r13, r11
    r13 = v8810;

    // 0x141e71ad7: imul rax, r13
    rax = t386;

    // 0x141e71adb: add r11, qword ptr [rbp - 0x110]
    r11 = v5064;

    // 0x141e71ae2: sub r11, rax
    r11 = t387;

    // 0x141e71ae5: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6196;

    // 0x141e71ae9: imul r11, rdi
    r11 = v8832;

    // 0x141e71aed: add r11, rax
    r11 = t388;

    // 0x141e71b05: mov r13, r15
    r13 = v8802;

    // 0x141e71b16: add rax, r11
    rax = v8846;

    // 0x141e71b19: sub rcx, r11
    rcx = t389;

    // 0x141e71b1c: sub r15, r11
    r15 = t389;

    // 0x141e71b1f: mov r11, qword ptr [rbp - 0x48]
    r11 = v6306;

    // 0x141e71b23: imul rcx, r11
    rcx = t390;

    // 0x141e71b27: add rax, rcx
    rax = t391;

    // 0x141e71b2a: sub r15, rcx
    r15 = t392;

    // 0x141e71b31: add r15, rax
    r15 = v8909;

    // 0x141e71b34: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2673;

    // 0x141e71b49: mov rax, qword ptr [rbp - 0xc8]
    rax = v3655;

    // 0x141e71b50: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3694;

    // 0x141e71b57: sub rax, rcx
    rax = v8961;

    // 0x141e71b5a: imul rax, rdx
    rax = v8965;

    // 0x141e71b5e: add rax, rcx
    rax = v8973;

    // 0x141e71b68: add r8, r9
    r8 = v8714;

    // 0x141e71b6b: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8619;

    // 0x141e71b72: sub rcx, r8
    rcx = t393;

    // 0x141e71b75: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6773;

    // 0x141e71b79: mov rax, qword ptr [rbp - 0x50]
    rax = v8644;

    // 0x141e71b86: mov r8, qword ptr [rbp - 0x90]
    r8 = v8736;

    // 0x141e71b8d: add rax, r8
    rax = t394;

    // 0x141e71b90: sub rcx, r8
    rcx = t395;

    // 0x141e71b93: sub rdx, r8
    rdx = t396;

    // 0x141e71b96: mov r8, qword ptr [rbp - 0x68]
    r8 = v7732;

    // 0x141e71b9a: imul r8, rcx
    r8 = t397;

    // 0x141e71b9e: sub rdx, r8
    rdx = t398;

    // 0x141e71ba6: add rax, r8
    rax = t399;

    // 0x141e71ba9: sub rcx, r8
    rcx = t400;

    // 0x141e71bac: add rax, rdx
    rax = v9086;

    // 0x141e71baf: sub rcx, rdx
    rcx = v9094;

    // 0x141e71bb7: add rcx, rax
    rcx = v9102;

    // 0x141e71bc1: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3549;

    // 0x141e71bc8: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5446;

    // 0x141e71bdf: mov r8, rcx
    r8 = v9145;

    // 0x141e71bef: imul rax, r11
    rax = t401;

    // 0x141e71bf3: add rcx, rax
    rcx = t402;

    // 0x141e71c0a: add rax, qword ptr [rbp - 0x100]
    rax = t403;

    // 0x141e71c2e: sub rsi, r14
    rsi = t404;

    // 0x141e71c3b: add rax, rsi
    rax = t405;

    // 0x141e71c3e: imul rax, rdi
    rax = v9251;

    // 0x141e71c42: sub rsi, rax
    rsi = t406;

    // 0x141e71c4f: add rcx, rsi
    rcx = t407;

    // 0x141e71c52: imul rcx, r11
    rcx = t408;

    // 0x141e71c56: sub rsi, rcx
    rsi = t409;

    // 0x141e71c63: add rdx, rsi
    rdx = t410;

    // 0x141e71c6a: mov rsi, r8
    rsi = v9237;

    // 0x141e71c6d: add rsi, qword ptr [rbp - 0xb0]
    rsi = v3491;

    // 0x141e71c77: add rsi, r14
    rsi = t411;

    // 0x141e71c7a: add rsi, rax
    rsi = t412;

    // 0x141e71c7d: add rsi, rcx
    rsi = t413;

    // 0x141e71c80: add rsi, rdx
    rsi = v9341;

    // 0x141e71c8d: add rax, rsi
    rax = t414;

    // 0x141e71c90: add rax, qword ptr [rbp - 0x18]
    rax = t415;

    // 0x141e71c94: mov r12, r13
    r12 = v8937;

    // 0x141e71c9e: pop rbp
    rbp = v2057;

    // 0x140474380: mov rsp, r12
    rsp = v9375;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8402;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7812;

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
    rsi = v8563;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8596;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8929;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8704;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8977;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9122;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140474390: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t416;
    *(uint8_t*)0x7fff001fee4e = t417;
    *(uint8_t*)0x7fff001fee4d = t418;
    *(uint8_t*)0x7fff001fee4c = t419;
    *(uint8_t*)0x7fff001fee4b = t420;
    *(uint8_t*)0x7fff001fee4a = t421;
    *(uint8_t*)0x7fff001fee49 = t422;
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
    *(uint8_t*)0x7fff001fee77 = t423;
    *(uint8_t*)0x7fff001fee76 = t424;
    *(uint8_t*)0x7fff001fee75 = t425;
    *(uint8_t*)0x7fff001fee74 = t426;
    *(uint8_t*)0x7fff001fee73 = t427;
    *(uint8_t*)0x7fff001fee72 = t428;
    *(uint8_t*)0x7fff001fee71 = t429;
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
    *(uint8_t*)0x7fff001fee97 = t430;
    *(uint8_t*)0x7fff001fee96 = t431;
    *(uint8_t*)0x7fff001fee95 = t432;
    *(uint8_t*)0x7fff001fee94 = t433;
    *(uint8_t*)0x7fff001fee93 = t434;
    *(uint8_t*)0x7fff001fee92 = t435;
    *(uint8_t*)0x7fff001fee91 = t436;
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
    *(uint8_t*)0x7fff001feecf = t437;
    *(uint8_t*)0x7fff001feece = t438;
    *(uint8_t*)0x7fff001feecd = t439;
    *(uint8_t*)0x7fff001feecc = t440;
    *(uint8_t*)0x7fff001feecb = t441;
    *(uint8_t*)0x7fff001feeca = t442;
    *(uint8_t*)0x7fff001feec9 = t443;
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
    *(uint8_t*)0x7fff001fee27 = t444;
    *(uint8_t*)0x7fff001fee26 = t445;
    *(uint8_t*)0x7fff001fee25 = t446;
    *(uint8_t*)0x7fff001fee24 = t447;
    *(uint8_t*)0x7fff001fee23 = t448;
    *(uint8_t*)0x7fff001fee22 = t449;
    *(uint8_t*)0x7fff001fee21 = t450;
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
    *(uint8_t*)0x7fff001fef2f = t451;
    *(uint8_t*)0x7fff001fef2e = t452;
    *(uint8_t*)0x7fff001fef2d = t453;
    *(uint8_t*)0x7fff001fef2c = t454;
    *(uint8_t*)0x7fff001fef2b = t455;
    *(uint8_t*)0x7fff001fef2a = t456;
    *(uint8_t*)0x7fff001fef29 = t457;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t458;
    *(uint8_t*)0x7fff001fef3e = t459;
    *(uint8_t*)0x7fff001fef3d = t460;
    *(uint8_t*)0x7fff001fef3c = t461;
    *(uint8_t*)0x7fff001fef3b = t462;
    *(uint8_t*)0x7fff001fef3a = t463;
    *(uint8_t*)0x7fff001fef39 = t464;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t465;
    *(uint8_t*)0x7fff001fef46 = t466;
    *(uint8_t*)0x7fff001fef45 = t467;
    *(uint8_t*)0x7fff001fef44 = t468;
    *(uint8_t*)0x7fff001fef43 = t469;
    *(uint8_t*)0x7fff001fef42 = t470;
    *(uint8_t*)0x7fff001fef41 = t471;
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
    *(uint8_t*)0x7fff001fef67 = t472;
    *(uint8_t*)0x7fff001fef66 = t473;
    *(uint8_t*)0x7fff001fef65 = t474;
    *(uint8_t*)0x7fff001fef64 = t475;
    *(uint8_t*)0x7fff001fef63 = t476;
    *(uint8_t*)0x7fff001fef62 = t477;
    *(uint8_t*)0x7fff001fef61 = t478;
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
    *(uint8_t*)0x7fff001fef97 = t479;
    *(uint8_t*)0x7fff001fef96 = t480;
    *(uint8_t*)0x7fff001fef95 = t481;
    *(uint8_t*)0x7fff001fef94 = t482;
    *(uint8_t*)0x7fff001fef93 = t483;
    *(uint8_t*)0x7fff001fef92 = t484;
    *(uint8_t*)0x7fff001fef91 = t485;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t486;
    *(uint8_t*)0x7fff001fef9e = t487;
    *(uint8_t*)0x7fff001fef9d = t488;
    *(uint8_t*)0x7fff001fef9c = t489;
    *(uint8_t*)0x7fff001fef9b = t490;
    *(uint8_t*)0x7fff001fef9a = t491;
    *(uint8_t*)0x7fff001fef99 = t492;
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
    *(uint8_t*)0x7fff001fefb7 = t493;
    *(uint8_t*)0x7fff001fefb6 = t494;
    *(uint8_t*)0x7fff001fefb5 = t495;
    *(uint8_t*)0x7fff001fefb4 = t496;
    *(uint8_t*)0x7fff001fefb3 = t497;
    *(uint8_t*)0x7fff001fefb2 = t498;
    *(uint8_t*)0x7fff001fefb1 = t499;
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

    // 0x140436568: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fab2a7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fab2b8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141e708c7: push rbp
    *(uint8_t*)0x7fff001fee37 = t472;
    *(uint8_t*)0x7fff001fee36 = t473;
    *(uint8_t*)0x7fff001fee35 = t474;
    *(uint8_t*)0x7fff001fee34 = t475;
    *(uint8_t*)0x7fff001fee33 = t476;
    *(uint8_t*)0x7fff001fee32 = t477;
    *(uint8_t*)0x7fff001fee31 = t478;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e708da: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x141e708f8: cmp r15, rax
    *(bytes<0>*)<sym> = 0xea4b22326aeac44d;

    // 0x141e708fb: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141e7090b: cmp r15, rax
    *(bytes<0>*)<sym> = 0xea4b22326aeac44e;

    // 0x141e70914: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2840;

    // 0x141e70953: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x141e709e1: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e709e9: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e70a2d: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e70a44: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e70a54: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e70a62: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e70a9c: cmp r15, rax
    *(bytes<0>*)<sym> = 0x3dbcb35b0e59342e;

    // 0x141e70aa2: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3391;

    // 0x141e70ab2: cmp r15, rax
    *(bytes<0>*)<sym> = 0x3fef89f9210444aa;

    // 0x141e70ab9: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3421;

    // 0x141e70ac7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x3fef89f9210444a9;

    // 0x141e70adf: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3465;

    // 0x141e70afc: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3491;

    // 0x141e70b09: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = 0x92;
    *(uint8_t*)0x7fff001fed0e = 0x9a;
    *(uint8_t*)0x7fff001fed0d = 0x67;
    *(uint8_t*)0x7fff001fed0c = 0x74;
    *(uint8_t*)0x7fff001fed0b = 0x8a;
    *(uint8_t*)0x7fff001fed0a = 0x5d;
    *(uint8_t*)0x7fff001fed09 = 0x17;
    *(uint64_t*)0x7fff001fed08 = v3365;

    // 0x141e70b24: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x98;
    *(uint8_t*)0x7fff001fed66 = 0x50;
    *(uint8_t*)0x7fff001fed65 = 0x83;
    *(uint8_t*)0x7fff001fed64 = 0xa;
    *(uint8_t*)0x7fff001fed63 = 0x8b;
    *(uint8_t*)0x7fff001fed62 = 0x75;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v3549;

    // 0x141e70b30: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t500;
    *(uint8_t*)0x7fff001fedd6 = t501;
    *(uint8_t*)0x7fff001fedd5 = t502;
    *(uint8_t*)0x7fff001fedd4 = t503;
    *(uint8_t*)0x7fff001fedd3 = t504;
    *(uint8_t*)0x7fff001fedd2 = t505;
    *(uint8_t*)0x7fff001fedd1 = t506;
    *(uint64_t*)0x7fff001fedd0 = v3562;

    // 0x141e70b39: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t507;
    *(uint8_t*)0x7fff001fedce = t508;
    *(uint8_t*)0x7fff001fedcd = t509;
    *(uint8_t*)0x7fff001fedcc = t510;
    *(uint8_t*)0x7fff001fedcb = t511;
    *(uint8_t*)0x7fff001fedca = t512;
    *(uint8_t*)0x7fff001fedc9 = t513;
    *(uint64_t*)0x7fff001fedc8 = v3575;

    // 0x141e70b42: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3588;

    // 0x141e70b4b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t514;
    *(uint8_t*)0x7fff001fedde = t515;
    *(uint8_t*)0x7fff001feddd = t516;
    *(uint8_t*)0x7fff001feddc = t517;
    *(uint8_t*)0x7fff001feddb = t518;
    *(uint8_t*)0x7fff001fedda = t519;
    *(uint8_t*)0x7fff001fedd9 = t520;
    *(uint64_t*)0x7fff001fedd8 = v3601;

    // 0x141e70b57: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t521;
    *(uint8_t*)0x7fff001fedb6 = t522;
    *(uint8_t*)0x7fff001fedb5 = t523;
    *(uint8_t*)0x7fff001fedb4 = t524;
    *(uint8_t*)0x7fff001fedb3 = t525;
    *(uint8_t*)0x7fff001fedb2 = t526;
    *(uint8_t*)0x7fff001fedb1 = t527;
    *(uint64_t*)0x7fff001fedb0 = v3614;

    // 0x141e70b63: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t528;
    *(uint8_t*)0x7fff001fed16 = t529;
    *(uint8_t*)0x7fff001fed15 = t530;
    *(uint8_t*)0x7fff001fed14 = t531;
    *(uint8_t*)0x7fff001fed13 = t532;
    *(uint8_t*)0x7fff001fed12 = t533;
    *(uint8_t*)0x7fff001fed11 = t534;
    *(uint64_t*)0x7fff001fed10 = v3627;

    // 0x141e70b7a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t535;
    *(uint8_t*)0x7fff001feda6 = t536;
    *(uint8_t*)0x7fff001feda5 = t537;
    *(uint8_t*)0x7fff001feda4 = t538;
    *(uint8_t*)0x7fff001feda3 = t539;
    *(uint8_t*)0x7fff001feda2 = t540;
    *(uint8_t*)0x7fff001feda1 = t541;
    *(uint64_t*)0x7fff001feda0 = v3642;

    // 0x141e70b89: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t542;
    *(uint8_t*)0x7fff001fed6e = t543;
    *(uint8_t*)0x7fff001fed6d = t544;
    *(uint8_t*)0x7fff001fed6c = t545;
    *(uint8_t*)0x7fff001fed6b = t546;
    *(uint8_t*)0x7fff001fed6a = t547;
    *(uint8_t*)0x7fff001fed69 = t548;
    *(uint64_t*)0x7fff001fed68 = v3655;

    // 0x141e70b98: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t549;
    *(uint8_t*)0x7fff001fee0e = t550;
    *(uint8_t*)0x7fff001fee0d = t551;
    *(uint8_t*)0x7fff001fee0c = t552;
    *(uint8_t*)0x7fff001fee0b = t553;
    *(uint8_t*)0x7fff001fee0a = t554;
    *(uint8_t*)0x7fff001fee09 = t555;
    *(uint64_t*)0x7fff001fee08 = v3668;

    // 0x141e70ba4: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t556;
    *(uint8_t*)0x7fff001fedae = t557;
    *(uint8_t*)0x7fff001fedad = t558;
    *(uint8_t*)0x7fff001fedac = t559;
    *(uint8_t*)0x7fff001fedab = t560;
    *(uint8_t*)0x7fff001fedaa = t561;
    *(uint8_t*)0x7fff001feda9 = t562;
    *(uint64_t*)0x7fff001feda8 = v3681;

    // 0x141e70baf: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3694;

    // 0x141e70c0c: test ebx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e70c19: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x141e70c2b: test r12d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e70c46: mov r13d, r12d
    *(bytes<0>*)<sym> = t563;

    // 0x141e70c49: and r13d, ecx
    *(bytes<0>*)<sym> = t564;

    // 0x141e70c4c: mov eax, esi
    *(bytes<0>*)<sym> = t565;

    // 0x141e70c4e: and eax, ecx
    *(bytes<0>*)<sym> = t566;

    // 0x141e70c50: mov r11d, esi
    *(bytes<0>*)<sym> = t565;

    // 0x141e70c53: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t567;
    *(uint8_t*)0x7fff001fedc6 = t568;
    *(uint8_t*)0x7fff001fedc5 = t569;
    *(uint8_t*)0x7fff001fedc4 = t570;
    *(uint8_t*)0x7fff001fedc3 = t571;
    *(uint8_t*)0x7fff001fedc2 = t572;
    *(uint8_t*)0x7fff001fedc1 = t573;
    *(uint64_t*)0x7fff001fedc0 = v3640;

    // 0x141e70c5a: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v3769;

    // 0x141e70c5e: and r11d, ecx
    *(bytes<0>*)<sym> = t574;

    // 0x141e70c63: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e70c6e: add r12d, eax
    *(bytes<0>*)<sym> = t563;

    // 0x141e70c71: and ecx, r12d
    *(bytes<0>*)<sym> = t575;

    // 0x141e70c77: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e70c80: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e70c90: add ecx, r8d
    *(bytes<0>*)<sym> = t576;

    // 0x141e70c97: shr eax, 9
    *(bytes<0>*)<sym> = t577;

    // 0x141e70c9a: and eax, 1
    *(bytes<0>*)<sym> = t578;

    // 0x141e70ca8: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4098;

    // 0x141e70caf: mov r15d, ebx
    *(bytes<0>*)<sym> = t579;

    // 0x141e70cb5: mov edi, ebx
    *(bytes<0>*)<sym> = t579;

    // 0x141e70dce: movzx eax, bl
    *(bytes<0>*)<sym> = t580;
    *(bytes<0>*)<sym> = t581;

    // 0x141e70dd8: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t582;
    *(uint8_t*)0x7fff001fee06 = t583;
    *(uint8_t*)0x7fff001fee05 = t584;
    *(uint8_t*)0x7fff001fee04 = t585;
    *(uint8_t*)0x7fff001fee03 = t586;
    *(uint8_t*)0x7fff001fee02 = t587;
    *(uint8_t*)0x7fff001fee01 = t588;
    *(uint64_t*)0x7fff001fee00 = v4485;

    // 0x141e70e28: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t589;
    *(uint8_t*)0x7fff001fee26 = t590;
    *(uint8_t*)0x7fff001fee25 = t591;
    *(uint8_t*)0x7fff001fee24 = t592;
    *(uint8_t*)0x7fff001fee23 = t593;
    *(uint8_t*)0x7fff001fee22 = t594;
    *(uint8_t*)0x7fff001fee21 = t595;
    *(uint64_t*)0x7fff001fee20 = v4577;

    // 0x141e70ebb: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0xf6;
    *(uint8_t*)0x7fff001fed3e = 0x75;
    *(uint8_t*)0x7fff001fed3d = 0x92;
    *(uint8_t*)0x7fff001fed3c = 0x91;
    *(uint8_t*)0x7fff001fed3b = 0xed;
    *(uint8_t*)0x7fff001fed3a = 0x2e;
    *(uint8_t*)0x7fff001fed39 = 0x80;
    *(uint64_t*)0x7fff001fed38 = v4738;

    // 0x141e70f3d: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v4866;

    // 0x141e70faa: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e70fb4: cmp rdi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e70fca: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0xb4;
    *(uint8_t*)0x7fff001fed26 = 0x73;
    *(uint8_t*)0x7fff001fed25 = 0xee;
    *(uint8_t*)0x7fff001fed24 = 0x7a;
    *(uint8_t*)0x7fff001fed23 = 0xc7;
    *(uint8_t*)0x7fff001fed22 = 0xc8;
    *(uint8_t*)0x7fff001fed21 = 0xba;
    *(uint64_t*)0x7fff001fed20 = v5064;

    // 0x141e71029: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t596;
    *(uint8_t*)0x7fff001fed46 = t597;
    *(uint8_t*)0x7fff001fed45 = t598;
    *(uint8_t*)0x7fff001fed44 = t599;
    *(uint8_t*)0x7fff001fed43 = t600;
    *(uint8_t*)0x7fff001fed42 = t601;
    *(uint8_t*)0x7fff001fed41 = t602;
    *(uint64_t*)0x7fff001fed40 = v5187;

    // 0x141e7110a: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0xd0;
    *(uint8_t*)0x7fff001fed2e = 0xaf;
    *(uint8_t*)0x7fff001fed2d = 0x95;
    *(uint8_t*)0x7fff001fed2c = 0xa9;
    *(uint8_t*)0x7fff001fed2b = 0xb8;
    *(uint8_t*)0x7fff001fed2a = 0x50;
    *(uint8_t*)0x7fff001fed29 = 0xd5;
    *(uint64_t*)0x7fff001fed28 = v5446;

    // 0x141e71160: cmp r10, rax
    *(bytes<0>*)<sym> = 0x796abec094a1f1a1;

    // 0x141e7116d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5562;

    // 0x141e7118e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5605;

    // 0x141e7129d: movzx r8d, r13b
    *(bytes<0>*)<sym> = t603;
    *(bytes<0>*)<sym> = t604;

    // 0x141e712c9: and r8d, r14d
    *(bytes<0>*)<sym> = t605;

    // 0x141e712cf: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t606;
    *(uint8_t*)0x7fff001fed96 = t607;
    *(uint8_t*)0x7fff001fed95 = t608;
    *(uint8_t*)0x7fff001fed94 = t609;
    *(uint8_t*)0x7fff001fed93 = t610;
    *(uint8_t*)0x7fff001fed92 = t611;
    *(uint8_t*)0x7fff001fed91 = t612;
    *(uint64_t*)0x7fff001fed90 = v5966;

    // 0x141e71365: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0xce;
    *(uint8_t*)0x7fff001fed9e = 0x26;
    *(uint8_t*)0x7fff001fed9d = 0xb6;
    *(uint8_t*)0x7fff001fed9c = 0xce;
    *(uint8_t*)0x7fff001fed9b = 0xf7;
    *(uint8_t*)0x7fff001fed9a = 0x2d;
    *(uint8_t*)0x7fff001fed99 = 0x69;
    *(uint64_t*)0x7fff001fed98 = v5586;

    // 0x141e71379: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t613;
    *(uint8_t*)0x7fff001fed56 = t614;
    *(uint8_t*)0x7fff001fed55 = t615;
    *(uint8_t*)0x7fff001fed54 = t616;
    *(uint8_t*)0x7fff001fed53 = t617;
    *(uint8_t*)0x7fff001fed52 = t618;
    *(uint8_t*)0x7fff001fed51 = t619;
    *(uint64_t*)0x7fff001fed50 = v6135;

    // 0x141e71394: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6196;

    // 0x141e713de: cmp r10, rcx
    *(bytes<0>*)<sym> = t620;

    // 0x141e713ea: movzx ecx, bl
    *(bytes<0>*)<sym> = t621;
    *(bytes<0>*)<sym> = t622;

    // 0x141e713ed: and edi, ecx
    *(bytes<0>*)<sym> = t623;

    // 0x141e713f2: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t624;
    *(uint8_t*)0x7fff001fedee = t625;
    *(uint8_t*)0x7fff001feded = t626;
    *(uint8_t*)0x7fff001fedec = t627;
    *(uint8_t*)0x7fff001fedeb = t628;
    *(uint8_t*)0x7fff001fedea = t629;
    *(uint8_t*)0x7fff001fede9 = t630;
    *(uint64_t*)0x7fff001fede8 = v6306;

    // 0x141e71425: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t631;
    *(uint8_t*)0x7fff001fed36 = t632;
    *(uint8_t*)0x7fff001fed35 = t633;
    *(uint8_t*)0x7fff001fed34 = t634;
    *(uint8_t*)0x7fff001fed33 = t635;
    *(uint8_t*)0x7fff001fed32 = t636;
    *(uint8_t*)0x7fff001fed31 = t637;
    *(uint64_t*)0x7fff001fed30 = v6377;

    // 0x141e7144d: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t638;
    *(uint8_t*)0x7fff001fed4e = t639;
    *(uint8_t*)0x7fff001fed4d = t640;
    *(uint8_t*)0x7fff001fed4c = t641;
    *(uint8_t*)0x7fff001fed4b = t642;
    *(uint8_t*)0x7fff001fed4a = t643;
    *(uint8_t*)0x7fff001fed49 = t644;
    *(uint64_t*)0x7fff001fed48 = v6435;

    // 0x141e71559: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6738;

    // 0x141e71572: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6773;

    // 0x141e715b6: mov qword ptr [rcx + r12], r13
    *(uint8_t*)0x7fff001ff00f = t645;
    *(uint8_t*)0x7fff001ff00e = t646;
    *(uint8_t*)0x7fff001ff00d = t647;
    *(uint8_t*)0x7fff001ff00c = t648;
    *(uint8_t*)0x7fff001ff00b = t649;
    *(uint8_t*)0x7fff001ff00a = t650;
    *(uint8_t*)0x7fff001ff009 = t651;
    *(uint64_t*)0x7fff001ff008 = v6832;

    // 0x141e71615: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t652;
    *(uint8_t*)0x7fff001fee1e = t653;
    *(uint8_t*)0x7fff001fee1d = t654;
    *(uint8_t*)0x7fff001fee1c = t655;
    *(uint8_t*)0x7fff001fee1b = t656;
    *(uint8_t*)0x7fff001fee1a = t657;
    *(uint8_t*)0x7fff001fee19 = t658;
    *(uint64_t*)0x7fff001fee18 = v6970;

    // 0x141e7161e: mov ecx, r14d
    *(bytes<0>*)<sym> = t659;

    // 0x141e71621: and ecx, esi
    *(bytes<0>*)<sym> = t660;

    // 0x141e71623: add ecx, ecx
    *(bytes<0>*)<sym> = t661;

    // 0x141e71625: lea ebx, [r14 + rsi]
    *(bytes<0>*)<sym> = t662;

    // 0x141e7162e: and ebx, eax
    *(bytes<0>*)<sym> = t663;

    // 0x141e71630: neg ecx
    *(bytes<0>*)<sym> = t664;

    // 0x141e71632: add ecx, r14d
    *(bytes<0>*)<sym> = t665;

    // 0x141e71635: add ecx, 0x19614e85
    *(bytes<0>*)<sym> = t666;

    // 0x141e7163b: and ecx, eax
    *(bytes<0>*)<sym> = t667;

    // 0x141e7164e: and edx, 0x357e257e
    *(bytes<0>*)<sym> = t668;

    // 0x141e71656: cmp ebx, esi
    *(bytes<0>*)<sym> = t669;

    // 0x141e7165e: cmp ecx, ebx
    *(bytes<0>*)<sym> = t670;

    // 0x141e71664: add r10d, edi
    *(bytes<0>*)<sym> = t671;

    // 0x141e7166d: lea r8d, [r10 + r14]
    *(bytes<0>*)<sym> = t672;

    // 0x141e71674: and ebx, eax
    *(bytes<0>*)<sym> = t673;

    // 0x141e71676: sub r8d, edx
    *(bytes<0>*)<sym> = t674;

    // 0x141e71679: sub r8d, esi
    *(bytes<0>*)<sym> = t675;

    // 0x141e7167c: and eax, r8d
    *(bytes<0>*)<sym> = t676;

    // 0x141e71695: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t677;

    // 0x141e716a3: cmp ebx, r14d
    *(bytes<0>*)<sym> = t678;

    // 0x141e716ad: or edx, esi
    *(bytes<0>*)<sym> = t679;

    // 0x141e716af: neg edx
    *(bytes<0>*)<sym> = t680;

    // 0x141e716b1: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t681;

    // 0x141e716bd: cmp eax, ebx
    *(bytes<0>*)<sym> = t682;

    // 0x141e716df: movzx eax, r10b
    *(bytes<0>*)<sym> = t683;
    *(bytes<0>*)<sym> = t684;

    // 0x141e7179b: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6958;

    // 0x141e717a6: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t685;
    *(uint8_t*)0x7fff001fedc6 = t686;
    *(uint8_t*)0x7fff001fedc5 = t687;
    *(uint8_t*)0x7fff001fedc4 = t688;
    *(uint8_t*)0x7fff001fedc3 = t689;
    *(uint8_t*)0x7fff001fedc2 = t690;
    *(uint8_t*)0x7fff001fedc1 = t691;
    *(uint64_t*)0x7fff001fedc0 = v7622;

    // 0x141e717f3: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t692;
    *(uint8_t*)0x7fff001fedce = t693;
    *(uint8_t*)0x7fff001fedcd = t694;
    *(uint8_t*)0x7fff001fedcc = t695;
    *(uint8_t*)0x7fff001fedcb = t696;
    *(uint8_t*)0x7fff001fedca = t697;
    *(uint8_t*)0x7fff001fedc9 = t698;
    *(uint64_t*)0x7fff001fedc8 = v7732;

    // 0x141e71824: or eax, ecx
    *(bytes<0>*)<sym> = t699;

    // 0x141e71826: lea r14d, [r10 + rcx]
    *(bytes<0>*)<sym> = t699;

    // 0x141e71839: mov eax, ecx
    *(bytes<0>*)<sym> = t699;

    // 0x141e7183b: and eax, r11d
    *(bytes<0>*)<sym> = t700;

    // 0x141e7183e: and esi, r11d
    *(bytes<0>*)<sym> = t701;

    // 0x141e7184e: mov r12d, r8d
    *(bytes<0>*)<sym> = t702;

    // 0x141e71851: and r12d, r11d
    *(bytes<0>*)<sym> = t703;

    // 0x141e7185b: lea r10d, [rcx + r8]
    *(bytes<0>*)<sym> = t702;

    // 0x141e7185f: or r8d, ecx
    *(bytes<0>*)<sym> = t702;

    // 0x141e71864: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e7186b: cmp r14d, esi
    *(bytes<0>*)<sym> = t704;

    // 0x141e71871: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = t705;

    // 0x141e7187d: sub r10d, eax
    *(bytes<0>*)<sym> = t706;

    // 0x141e7188a: and ebx, r11d
    *(bytes<0>*)<sym> = t707;

    // 0x141e7188d: and edi, r11d
    *(bytes<0>*)<sym> = t708;

    // 0x141e71897: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8021;

    // 0x141e718a2: mov eax, r15d
    *(bytes<0>*)<sym> = t709;

    // 0x141e718a5: and eax, r11d
    *(bytes<0>*)<sym> = t710;

    // 0x141e718a8: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = t711;
    *(uint8_t*)0x7fff001fedd2 = t712;
    *(uint8_t*)0x7fff001fedd1 = t713;
    *(uint32_t*)0x7fff001fedd0 = v8051;

    // 0x141e718ab: lea eax, [rsi + r15]
    *(bytes<0>*)<sym> = t709;

    // 0x141e718af: or r15d, esi
    *(bytes<0>*)<sym> = t709;

    // 0x141e718b5: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e718bf: mov dword ptr [rbp - 0x58], edx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x141e718c6: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e718db: cmp edi, ebx
    *(bytes<0>*)<sym> = t714;

    // 0x141e718e1: mov ecx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t705;

    // 0x141e718e4: add r8d, ecx
    *(bytes<0>*)<sym> = t715;

    // 0x141e718e7: neg r8d
    *(bytes<0>*)<sym> = t716;

    // 0x141e718ec: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t717;

    // 0x141e71903: mov r14d, ebx
    *(bytes<0>*)<sym> = t718;

    // 0x141e71906: and r14d, ecx
    *(bytes<0>*)<sym> = t719;

    // 0x141e71909: or r14d, r10d
    *(bytes<0>*)<sym> = t720;

    // 0x141e71910: and edi, r11d
    *(bytes<0>*)<sym> = t721;

    // 0x141e71916: sub eax, r14d
    *(bytes<0>*)<sym> = t722;

    // 0x141e71919: and r11d, eax
    *(bytes<0>*)<sym> = t723;

    // 0x141e7192b: mov ecx, eax
    *(bytes<0>*)<sym> = t724;

    // 0x141e7193c: cmp dword ptr [rbp - 0x60], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e7194d: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e7195e: cmp r11d, edi
    *(bytes<0>*)<sym> = t725;

    // 0x141e7196c: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t726;
    *(uint8_t*)0x7fff001fee46 = t727;
    *(uint8_t*)0x7fff001fee45 = t728;
    *(uint8_t*)0x7fff001fee44 = t729;
    *(uint8_t*)0x7fff001fee43 = t730;
    *(uint8_t*)0x7fff001fee42 = t731;
    *(uint8_t*)0x7fff001fee41 = t732;
    *(uint64_t*)0x7fff001fee40 = v8389;

    // 0x141e71974: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t733;
    *(uint8_t*)0x7fff001fee4e = t734;
    *(uint8_t*)0x7fff001fee4d = t735;
    *(uint8_t*)0x7fff001fee4c = t736;
    *(uint8_t*)0x7fff001fee4b = t737;
    *(uint8_t*)0x7fff001fee4a = t738;
    *(uint8_t*)0x7fff001fee49 = t739;
    *(uint64_t*)0x7fff001fee48 = v8402;

    // 0x141e71979: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t740;
    *(uint8_t*)0x7fff001fee76 = t741;
    *(uint8_t*)0x7fff001fee75 = t742;
    *(uint8_t*)0x7fff001fee74 = t743;
    *(uint8_t*)0x7fff001fee73 = t744;
    *(uint8_t*)0x7fff001fee72 = t745;
    *(uint8_t*)0x7fff001fee71 = t746;
    *(uint64_t*)0x7fff001fee70 = v7812;

    // 0x141e71987: add r14d, r15d
    *(bytes<0>*)<sym> = t747;

    // 0x141e7198a: neg r14d
    *(bytes<0>*)<sym> = t748;

    // 0x141e7198d: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = t749;

    // 0x141e7199e: movzx eax, dl
    *(bytes<0>*)<sym> = t750;
    *(bytes<0>*)<sym> = t751;

    // 0x141e719e1: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t752;
    *(uint8_t*)0x7fff001feece = t753;
    *(uint8_t*)0x7fff001feecd = t754;
    *(uint8_t*)0x7fff001feecc = t755;
    *(uint8_t*)0x7fff001feecb = t756;
    *(uint8_t*)0x7fff001feeca = t757;
    *(uint8_t*)0x7fff001feec9 = t758;
    *(uint64_t*)0x7fff001feec8 = v8563;

    // 0x141e719fa: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t759;
    *(uint8_t*)0x7fff001fef2e = t760;
    *(uint8_t*)0x7fff001fef2d = t761;
    *(uint8_t*)0x7fff001fef2c = t762;
    *(uint8_t*)0x7fff001fef2b = t763;
    *(uint8_t*)0x7fff001fef2a = t764;
    *(uint8_t*)0x7fff001fef29 = t765;
    *(uint64_t*)0x7fff001fef28 = v8596;

    // 0x141e71a10: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t766;
    *(uint8_t*)0x7fff001fedae = t767;
    *(uint8_t*)0x7fff001fedad = t768;
    *(uint8_t*)0x7fff001fedac = t769;
    *(uint8_t*)0x7fff001fedab = t770;
    *(uint8_t*)0x7fff001fedaa = t771;
    *(uint8_t*)0x7fff001feda9 = t772;
    *(uint64_t*)0x7fff001feda8 = v8619;

    // 0x141e71a28: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x60;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x4;
    *(uint64_t*)0x7fff001fede0 = v8644;

    // 0x141e71a78: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t773;
    *(uint8_t*)0x7fff001feda6 = t774;
    *(uint8_t*)0x7fff001feda5 = t775;
    *(uint8_t*)0x7fff001feda4 = t776;
    *(uint8_t*)0x7fff001feda3 = t777;
    *(uint8_t*)0x7fff001feda2 = t778;
    *(uint8_t*)0x7fff001feda1 = t779;
    *(uint64_t*)0x7fff001feda0 = v8736;

    // 0x141e71b3b: mov qword ptr [r13 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t780;
    *(uint8_t*)0x7fff001fef36 = t781;
    *(uint8_t*)0x7fff001fef35 = t782;
    *(uint8_t*)0x7fff001fef34 = t783;
    *(uint8_t*)0x7fff001fef33 = t784;
    *(uint8_t*)0x7fff001fef32 = t785;
    *(uint8_t*)0x7fff001fef31 = t786;
    *(uint64_t*)0x7fff001fef30 = v8929;

    // 0x141e71b42: mov qword ptr [r13 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t787;
    *(uint8_t*)0x7fff001fef66 = t788;
    *(uint8_t*)0x7fff001fef65 = t789;
    *(uint8_t*)0x7fff001fef64 = t790;
    *(uint8_t*)0x7fff001fef63 = t791;
    *(uint8_t*)0x7fff001fef62 = t792;
    *(uint8_t*)0x7fff001fef61 = t793;
    *(uint64_t*)0x7fff001fef60 = v8704;

    // 0x141e71b61: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t794;
    *(uint8_t*)0x7fff001fef96 = t795;
    *(uint8_t*)0x7fff001fef95 = t796;
    *(uint8_t*)0x7fff001fef94 = t797;
    *(uint8_t*)0x7fff001fef93 = t798;
    *(uint8_t*)0x7fff001fef92 = t799;
    *(uint8_t*)0x7fff001fef91 = t800;
    *(uint64_t*)0x7fff001fef90 = v8977;

    // 0x141e71bba: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t801;
    *(uint8_t*)0x7fff001fefb6 = t802;
    *(uint8_t*)0x7fff001fefb5 = t803;
    *(uint8_t*)0x7fff001fefb4 = t804;
    *(uint8_t*)0x7fff001fefb3 = t805;
    *(uint8_t*)0x7fff001fefb2 = t806;
    *(uint8_t*)0x7fff001fefb1 = t807;
    *(uint64_t*)0x7fff001fefb0 = v9122;

    // 0x141e71bf6: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t808;
    *(uint8_t*)0x7fff001fefde = t809;
    *(uint8_t*)0x7fff001fefdd = t810;
    *(uint8_t*)0x7fff001fefdc = t811;
    *(uint8_t*)0x7fff001fefdb = t812;
    *(uint8_t*)0x7fff001fefda = t813;
    *(uint8_t*)0x7fff001fefd9 = t814;
    *(uint64_t*)0x7fff001fefd8 = v9179;

    // 0x141e71c11: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t815;
    *(uint8_t*)0x7fff001fefe6 = t816;
    *(uint8_t*)0x7fff001fefe5 = t817;
    *(uint8_t*)0x7fff001fefe4 = t818;
    *(uint8_t*)0x7fff001fefe3 = t819;
    *(uint8_t*)0x7fff001fefe2 = t820;
    *(uint8_t*)0x7fff001fefe1 = t821;
    *(uint64_t*)0x7fff001fefe0 = v9208;

    // 0x140474383: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x43;
    *(uint64_t*)0x7fff001fee38 = 0x140474388;

    // 0x140474390: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x43;
    *(uint64_t*)0x7fff001feff8 = 0x140474394;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t822;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t822;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t823;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t823;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t824;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t824;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t825;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t825;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t826;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t826;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t827;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t827;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t828;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t828;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t829;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t829;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t830;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t830;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t831;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t831;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t832;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t832;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t833;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t833;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t834;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t834;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t835;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t835;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t836;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t836;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t837;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t837;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t838;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t838;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t839;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t839;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t840;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t840;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t841;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t841;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t842;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t842;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t843;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t843;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t844;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t844;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t845;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t845;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t846;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t846;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t847;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t847;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t848;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t848;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t849;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t849;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t850;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t850;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t851;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t851;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t852;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t852;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t853;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t853;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t854;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t854;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t855;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t855;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t856;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t856;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t857;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t857;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t858;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t858;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t859;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t859;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t860;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t860;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t861;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t861;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t862;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t862;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t863;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t863;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t864;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t864;
```
