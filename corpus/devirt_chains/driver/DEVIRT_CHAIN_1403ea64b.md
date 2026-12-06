# Devirtualized pseudocode — chain driver_1403ea64b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ea64b` |
| seed | `0xf95565ece4d4f499` |
| insns_emulated | `3994` |
| expected_insns | `1485` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x61973336f44d1347` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1404 |
| raw mem_writes | 6410 |
| stmts after lifting | 3062 |
| constant-only writes before fold | 1603 |
| constant-only writes after fold  | 1603 |
| byte-stores coalesced | 151 |
| stmts killed by DCE | 865 |
| CSE duplicate RHS avoided | 76 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.10 |

## Final register state (meta.final_regs)

```
   rax = 0x61973336f44d0067
   rcx = 0x6f0baf0e404e3ecf
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x61973336f44d1349
```

## CSE common sub-expressions

```
    t1 = (v2980 - v2897)
    t2 = zext<?>(v3131)
    t3 = (v2978 - v4500)
    t4 = (v4516 - v4500)
    t5 = (v4518 - v4512)
    t6 = (v4473 + v4526)
    t7 = (v4542 + v4534)
    t8 = (v4544 + v4552)
    t9 = (v4579 + v4526)
   t10 = (v4512 + v4500)
   t11 = (v4622 + v4614)
   t12 = (v5012 ^ v5008)
   t13 = (v5014 * v5008)
   t14 = (v5025 >> 0x3c)
   t15 = (v5051 >> 0x1e)
   t16 = zext<?>(v5062)
   t17 = (v5055 >> (zext<64>(extract<7:0>(v5027)) & 0x3f))
   t18 = (v5065 ^ v5021)
   t19 = (v5072 * v5008)
   t20 = (v5085 ^ v5083)
   t21 = (v5087 * v5083)
   t22 = (v5098 >> 0x3c)
   t23 = (v5107 >> 0x1e)
   t24 = zext<?>(v5118)
   t25 = (v5111 >> (zext<64>(extract<7:0>(v5100)) & 0x3f))
   t26 = (v5121 ^ v5094)
   t27 = (v5128 * v5083)
   t28 = (v5079 ^ v5135)
   t29 = (v5146 + v5139)
   t30 = (v5158 ^ v5156)
   t31 = (v5160 * v5156)
   t32 = (v5171 >> 0x3c)
   t33 = (v5180 >> 0x1e)
   t34 = zext<?>(v5191)
   t35 = (v5184 >> (zext<64>(extract<7:0>(v5173)) & 0x3f))
   t36 = (v5194 ^ v5167)
   t37 = (v5201 * v5156)
   t38 = (v5208 ^ v5135)
   t39 = (v5219 ^ v5212)
   t40 = (v5230 ^ v5228)
   t41 = (v5234 * v5228)
   t42 = (v5245 >> 0x3c)
   t43 = (v5254 >> 0x1e)
   t44 = zext<?>(v5265)
   t45 = (v5258 >> (zext<64>(extract<7:0>(v5247)) & 0x3f))
   t46 = (v5268 ^ v5241)
   t47 = (v5275 * v5228)
   t48 = (v5282 ^ v5135)
   t49 = (v5293 ^ v5286)
   t50 = (v5295 | v5221)
   t51 = concat(0x0, ((v5314 == 1) ? 0x1 : 0x0))
   t52 = (v5320 ^ v5318)
   t53 = (v5322 * v5318)
   t54 = (v5333 >> 0x3c)
   t55 = (v5342 >> 0x1e)
   t56 = zext<?>(v5353)
   t57 = (v5346 >> (zext<64>(extract<7:0>(v5335)) & 0x3f))
   t58 = (v5356 ^ v5329)
   t59 = (v5363 * v5318)
   t60 = (v5370 ^ v5135)
   t61 = concat(0x0, ((v5396 == 1) ? 0x1 : 0x0))
   t62 = (v5406 ^ v5402)
   t63 = (v5408 * v5402)
   t64 = (v5419 >> 0x3c)
   t65 = (v5445 >> 0x20)
   t66 = zext<?>(v5456)
   t67 = (v5449 >> (zext<64>(extract<7:0>(v5421)) & 0x3f))
   t68 = zext<?>(v5466)
   t69 = (v5459 ^ v5415)
   t70 = (v5485 * v5402)
   t71 = (v5498 ^ v5496)
   t72 = (v5502 * v5496)
   t73 = (v5513 >> 0x3c)
   t74 = (v5522 >> 0x20)
   t75 = zext<?>(v5533)
   t76 = (v5526 >> (zext<64>(extract<7:0>(v5515)) & 0x3f))
   t77 = (v5536 ^ v5509)
   t78 = (v5543 * v5496)
   t79 = (v5550 ^ v5492)
   t80 = (v5561 ^ v5554)
   t81 = (v5572 ^ v5570)
   t82 = (v5576 * v5570)
   t83 = (v5587 >> 0x3c)
   t84 = (v5596 >> 0x20)
   t85 = zext<?>(v5607)
   t86 = (v5600 >> (zext<64>(extract<7:0>(v5589)) & 0x3f))
   t87 = (v5610 ^ v5583)
   t88 = (v5617 * v5570)
   t89 = (v5624 ^ v5492)
   t90 = (v5635 ^ v5628)
   t91 = (v5148 * v5467)
   t92 = (v5683 - v5644)
   t93 = (v5685 + 0x11496)
   t94 = (v5637 | v5563)
   t95 = concat(extract<63:8>(v5563), ((v5710 == 1) ? 0x1 : 0x0))
   t96 = (v5716 ^ v5714)
   t97 = (v5720 * v5714)
   t98 = (v5731 >> 0x3c)
   t99 = (v5740 >> 0x20)
  t100 = zext<?>(v5751)
  t101 = (v5744 >> (zext<64>(extract<7:0>(v5733)) & 0x3f))
  t102 = (v5754 ^ v5727)
  t103 = (v5761 * v5714)
  t104 = concat(0x0, (0x1 & ((v5710 == 1) ? 0x1 : 0x0)))
  t105 = (v5768 ^ v5492)
  t106 = concat(0x0, ((v5796 == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v5803)
  t108 = zext<?>(v5806)
  t109 = (v5829 ^ v5827)
  t110 = (v5831 * v5827)
  t111 = (v5842 >> 0x3c)
  t112 = (v5851 >> 0x20)
  t113 = zext<?>(v5862)
  t114 = (v5855 >> (zext<64>(extract<7:0>(v5844)) & 0x3f))
  t115 = (v5865 ^ v5838)
  t116 = (v5872 * v5827)
  t117 = (v5879 ^ v5492)
  t118 = (v5701 + v5644)
  t119 = (v5883 - v5890)
  t120 = (v5906 + v5898)
  t121 = (v5908 * v5814)
  t122 = (v5916 + v5890)
  t123 = concat(extract<63:8>(v5814), 0xa6)
  t124 = zext<?>(v5958)
  t125 = zext<?>(v6012)
  t126 = zext<?>(v6015)
  t127 = zext<?>(v6082)
  t128 = (v6254 - v5920)
  t129 = (v6339 - v6337)
  t130 = (v6361 - v6353)
  t131 = (v6377 ^ v6373)
  t132 = (v6379 * v6373)
  t133 = (v6390 >> 0x3c)
  t134 = (v6427 >> 0x14)
  t135 = zext<?>(v6438)
  t136 = (v6431 >> (zext<64>(extract<7:0>(v6392)) & 0x3f))
  t137 = (v6441 ^ v6386)
  t138 = (v6457 ^ v6455)
  t139 = (v6461 * v6455)
  t140 = (v6472 >> 0x3c)
  t141 = (v6481 >> 0x14)
  t142 = zext<?>(v6492)
  t143 = (v6485 >> (zext<64>(extract<7:0>(v6474)) & 0x3f))
  t144 = (v6448 * v6373)
  t145 = (v6495 ^ v6468)
  t146 = (v6506 * v6455)
  t147 = (v6513 ^ v6502)
  t148 = concat(0x0, ((v6578 == 1) ? 0x1 : 0x0))
  t149 = (v6597 ^ v6595)
  t150 = (v6601 * v6595)
  t151 = (v6612 >> 0x3c)
  t152 = (v6621 >> 0x14)
  t153 = zext<?>(v6632)
  t154 = (v6625 >> (zext<64>(extract<7:0>(v6614)) & 0x3f))
  t155 = (v6635 ^ v6608)
  t156 = (v6642 * v6595)
  t157 = (v6649 ^ v6502)
  t158 = concat(extract<63:8>(v6459), ((v6668 == 1) ? 0x1 : 0x0))
  t159 = (v6678 ^ v6676)
  t160 = (v6682 * v6676)
  t161 = (v6693 >> 0x3c)
  t162 = (v6702 >> 0x14)
  t163 = zext<?>(v6713)
  t164 = (v6706 >> (zext<64>(extract<7:0>(v6695)) & 0x3f))
  t165 = (v6716 ^ v6689)
  t166 = (v6723 * v6676)
  t167 = zext<?>(v6734)
  t168 = concat(extract<63:8>(v6735), (((v6578 == 1) ? 0x1 : 0x0) & ((v6668 == 1) ? 0x1 : 0x0)))
  t169 = concat(extract<63:8>(v6735), 0x0)
  t170 = (v6730 ^ v6502)
  t171 = concat(0x0, ((v6773 == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v6777)
  t173 = (v6680 ^ v6787)
  t174 = (v6789 * v6787)
  t175 = (v6800 >> 0x3c)
  t176 = (v6809 >> 0x14)
  t177 = zext<?>(v6820)
  t178 = (v6813 >> (zext<64>(extract<7:0>(v6802)) & 0x3f))
  t179 = (v6823 ^ v6796)
  t180 = (v6830 * v6787)
  t181 = (v6837 ^ v6502)
  t182 = (v6841 - v5920)
  t183 = (v6884 + v6876)
  t184 = (v5920 + v2792)
  t185 = (v6926 + v6918)
  t186 = (v6981 - v6983)
  t187 = (v6993 * v6985)
  t188 = zext<?>(v7003)
  t189 = zext<?>(v7006)
  t190 = zext<?>(v7016)
  t191 = zext<?>(v7019)
  t192 = zext<?>(v7027)
  t193 = zext<?>(v7036)
  t194 = zext<?>(v7045)
  t195 = zext<?>(v7053)
  t196 = zext<?>(v7062)
  t197 = zext<?>(v7065)
  t198 = zext<?>(v7074)
  t199 = (v7082 >> 0x19)
  t200 = zext<?>(v7091)
  t201 = zext<?>(v7094)
  t202 = (v7102 >> 0x18)
  t203 = zext<?>(v7113)
  t204 = concat(0x0, (((~(v7130) & ~(v7134)) == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v7146)
  t206 = zext<?>(v7157)
  t207 = zext<?>(v7166)
  t208 = (v7167 << 0x19)
  t209 = (v7075 | v7177)
  t210 = zext<?>(v7191)
  t211 = (v7199 >> 0x32)
  t212 = (v7104 >> 0x31)
  t213 = zext<?>(v7215)
  t214 = zext<?>(v7223)
  t215 = zext<?>(v7231)
  t216 = zext<?>(v7239)
  t217 = concat(0x0, ((v7260 == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v7264)
  t219 = concat(0x0, (((~(v7281) & ~(v7285)) == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v7289)
  t221 = zext<?>(v7297)
  t222 = concat(extract<63:16>(v7201), (extract<15:0>(v7201) + zext<?>(v7308)))
  t223 = zext<?>(v7322)
  t224 = zext<?>(v7331)
  t225 = (v7332 << 0x32)
  t226 = (v7184 & v7347)
  t227 = (v6983 + v6995)
  t228 = (v7349 - v7358)
  t229 = (v7360 + v7340)
  t230 = (v7356 + v7376)
  t231 = (v6985 - v7380)
  t232 = (v7396 * v6979)
  t233 = (v7402 * v7404)
  t234 = (v7433 - v7358)
  t235 = (v7440 - v7376)
  t236 = (v7448 - v7406)
  t237 = (v7398 - v7358)
  t238 = (v7470 - v7376)
  t239 = (v7478 - v7406)
  t240 = (v7521 - v7358)
  t241 = (v7528 - v7376)
  t242 = (v7536 - v7406)
  t243 = (v7376 + v7358)
  t244 = (v7388 - v7560)
  t245 = (v7568 + v7560)
  t246 = (v8126 - v8070)
  t247 = (v8136 * v8108)
  t248 = (v8070 + v8138)
  t249 = (v8150 - v8142)
  t250 = (v8128 - v8164)
  t251 = zext<?>(v8231)
  t252 = zext<?>(v8234)
  t253 = zext<?>(v8242)
  t254 = zext<?>(v8251)
  t255 = zext<?>(v8256)
  t256 = zext<?>(v8264)
  t257 = zext<?>(v8273)
  t258 = zext<?>(v8282)
  t259 = zext<?>(v8291)
  t260 = (v8299 >> 0x1d)
  t261 = (v8308 >> 0x1c)
  t262 = zext<?>(v8317)
  t263 = concat(0x0, ((v8334 == 1) ? 0x1 : 0x0))
  t264 = concat(0x0, (((~(v8351) & ~(v8355)) == 1) ? 0x1 : 0x0))
  t265 = zext<?>(v8359)
  t266 = zext<?>(v8370)
  t267 = zext<?>(v8375)
  t268 = zext<?>(v8384)
  t269 = (v8385 << 0x1d)
  t270 = (v8292 | v8395)
  t271 = zext<?>(v8409)
  t272 = zext<?>(v8417)
  t273 = (v8425 >> 0x3a)
  t274 = (v8229 >> 0x39)
  t275 = concat(extract<63:8>(v8434), (extract<7:0>(v8434) & 0x1b))
  t276 = concat(extract<63:8>(v8360), ((v8453 == 1) ? 0x1 : 0x0))
  t277 = concat(0x0, (((v8334 == 1) ? 0x1 : 0x0) & ((v8453 == 1) ? 0x1 : 0x0)))
  t278 = concat(0x18e213, ((v8466 == 1) ? 0x1 : 0x0))
  t279 = concat(0x18e213, (((v8466 == 1) ? 0x1 : 0x0) | (((v8334 == 1) ? 0x1 : 0x0) & ((v8453 == 1) ? 0x1 : 0x0))))
  t280 = concat(extract<63:8>(v8410), (((~(v8483) & ~(v8487)) == 1) ? 0x1 : 0x0))
  t281 = zext<?>(v8491)
  t282 = zext<?>(v8499)
  t283 = concat(extract<63:8>(v8500), ((v8513 == 1) ? 0x1 : 0x0))
  t284 = concat(0x0, ((((~(v8351) & ~(v8355)) == 1) ? 0x1 : 0x0) & ((v8513 == 1) ? 0x1 : 0x0)))
  t285 = concat(0x0, (((((~(v8351) & ~(v8355)) == 1) ? 0x1 : 0x0) & ((v8513 == 1) ? 0x1 : 0x0)) | (((~(v8483) & ~(v8487)) == 1) ? 0x1 : 0x0)))
  t286 = concat(0x0, ((((((~(v8351) & ~(v8355)) == 1) ? 0x1 : 0x0) & ((v8513 == 1) ? 0x1 : 0x0)) | (((~(v8483) & ~(v8487)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8434) & 0x1b)))
  t287 = concat(0x18e213, ((((v8466 == 1) ? 0x1 : 0x0) | (((v8334 == 1) ? 0x1 : 0x0) & ((v8453 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8427)))
  t288 = concat(0x18e213, (((((v8466 == 1) ? 0x1 : 0x0) | (((v8334 == 1) ? 0x1 : 0x0) & ((v8453 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8427)) - ((((((~(v8351) & ~(v8355)) == 1) ? 0x1 : 0x0) & ((v8513 == 1) ? 0x1 : 0x0)) | (((~(v8483) & ~(v8487)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8434) & 0x1b))))
  t289 = concat(0x18e213, ((((((v8466 == 1) ? 0x1 : 0x0) | (((v8334 == 1) ? 0x1 : 0x0) & ((v8453 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8427)) - ((((((~(v8351) & ~(v8355)) == 1) ? 0x1 : 0x0) & ((v8513 == 1) ? 0x1 : 0x0)) | (((~(v8483) & ~(v8487)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8434) & 0x1b))) + 0x2d))
  t290 = zext<?>(v8564)
  t291 = (v8565 << 0x3a)
  t292 = (v8402 & v8574)
  t293 = (v8576 | v8567)
  t294 = (v8619 - v8583)
  t295 = (v8629 + v8583)
  t296 = (v8583 - v8142)
  t297 = (v9163 - v9170)
  t298 = (v9172 + v9154)
  t299 = (v9213 - v9192)
  t300 = (v9228 + v9220)
  t301 = zext<?>(v9240)
  t302 = zext<?>(v9243)
  t303 = zext<?>(v9251)
  t304 = zext<?>(v9256)
  t305 = zext<?>(v9269)
  t306 = zext<?>(v9274)
  t307 = zext<?>(v9282)
  t308 = zext<?>(v9290)
  t309 = (v9298 >> 0x1d)
  t310 = zext<?>(v9309)
  t311 = zext<?>(v9312)
  t312 = zext<?>(v9329)
  t313 = zext<?>(v9332)
  t314 = concat(0x0, (((~(v9349) & ~(v9353)) == 1) ? 0x1 : 0x0))
  t315 = concat(0x0, (((~(v9366) & ~(v9370)) == 1) ? 0x1 : 0x0))
  t316 = zext<?>(v9374)
  t317 = zext<?>(v9385)
  t318 = zext<?>(v9393)
  t319 = zext<?>(v9402)
  t320 = zext<?>(v9411)
  t321 = (v9403 << 0x1d)
  t322 = (v9291 | v9419)
  t323 = (v9440 >> 0x3a)
  t324 = concat(0x0, (0x28 | extract<7:0>(v9442)))
  t325 = concat(extract<63:8>(v9313), (((~(v9460) & ~(v9464)) == 1) ? 0x1 : 0x0))
  t326 = zext<?>(v9468)
  t327 = concat(extract<63:8>(v9469), ((v9482 == 1) ? 0x1 : 0x0))
  t328 = concat(0x0, ((((~(v9349) & ~(v9353)) == 1) ? 0x1 : 0x0) & ((v9482 == 1) ? 0x1 : 0x0)))
  t329 = concat(0x0, (((((~(v9349) & ~(v9353)) == 1) ? 0x1 : 0x0) & ((v9482 == 1) ? 0x1 : 0x0)) | (((~(v9460) & ~(v9464)) == 1) ? 0x1 : 0x0)))
  t330 = concat(extract<63:8>(v9560), (((~(v9502) & ~(v9506)) == 1) ? 0x1 : 0x0))
  t331 = zext<?>(v9590)
  t332 = zext<?>(v9599)
  t333 = concat(extract<63:8>(v9600), ((v9613 == 1) ? 0x1 : 0x0))
  t334 = concat(0x0, (0x28 + extract<7:0>(v9442)))
  t335 = concat(0x0, ((0x28 + extract<7:0>(v9442)) + (((((~(v9349) & ~(v9353)) == 1) ? 0x1 : 0x0) & ((v9482 == 1) ? 0x1 : 0x0)) | (((~(v9460) & ~(v9464)) == 1) ? 0x1 : 0x0))))
  t336 = concat(0x0, ((((~(v9366) & ~(v9370)) == 1) ? 0x1 : 0x0) & ((v9613 == 1) ? 0x1 : 0x0)))
  t337 = concat(0x0, (((((~(v9366) & ~(v9370)) == 1) ? 0x1 : 0x0) & ((v9613 == 1) ? 0x1 : 0x0)) | (((~(v9502) & ~(v9506)) == 1) ? 0x1 : 0x0)))
  t338 = concat(0x0, ((((((~(v9366) & ~(v9370)) == 1) ? 0x1 : 0x0) & ((v9613 == 1) ? 0x1 : 0x0)) | (((~(v9502) & ~(v9506)) == 1) ? 0x1 : 0x0)) + (0x28 | extract<7:0>(v9442))))
  t339 = concat(0x0, (((0x28 + extract<7:0>(v9442)) + (((((~(v9349) & ~(v9353)) == 1) ? 0x1 : 0x0) & ((v9482 == 1) ? 0x1 : 0x0)) | (((~(v9460) & ~(v9464)) == 1) ? 0x1 : 0x0))) - ((((((~(v9366) & ~(v9370)) == 1) ? 0x1 : 0x0) & ((v9613 == 1) ? 0x1 : 0x0)) | (((~(v9502) & ~(v9506)) == 1) ? 0x1 : 0x0)) + (0x28 | extract<7:0>(v9442)))))
  t340 = (v9426 & v9663)
  t341 = zext<?>(v9673)
  t342 = (v9674 << 0x3a)
  t343 = (v9665 - v9683)
  t344 = (v9685 + v9676)
  t345 = (v9870 * v9872)
  t346 = (v9878 * v9872)
  t347 = (v9880 + v3118)
  t348 = (v9892 + v9874)
  t349 = (v9966 - v9924)
  t350 = (v9968 + v9976)
  t351 = (v9986 * v9978)
  t352 = (v9993 + v9999)
  t353 = zext<?>(v10112)
  t354 = concat(extract<63:8>(v10113), (((v6773 == 1) ? 0x1 : 0x0) & ((v6668 == 1) ? 0x1 : 0x0)))
  t355 = concat(extract<63:8>(v10113), 0x0)
  t356 = (v10202 - v9924)
  t357 = (v10204 + v9976)
  t358 = (v10212 * v8108)
  t359 = (v10220 - v10214)
  t360 = (v10228 + v9976)
  t361 = (v10204 - v10214)
  t362 = (v10260 + v9976)
  t363 = (v10214 + v9999)
  t364 = (v10316 * v9950)
  t365 = (v10310 - v10324)
  t366 = (v10336 + v10328)
  t367 = (v10358 + v10350)
  t368 = (v10485 + v10477)
  t369 = (v10499 + v10324)
  t370 = (v10539 + v10531)
  t371 = (v10541 + v6960)
  t372 = (v10727 * v10725)
  t373 = (v10733 >> 0x20)
  t374 = (v10742 >> 0x3c)
  t375 = (v10735 >> (zext<64>(extract<7:0>(v10744)) & 0x3f))
  t376 = (v10751 ^ v10729)
  t377 = (v10758 * v10725)
  t378 = (v10765 ^ v10721)
  t379 = (v10789 * v10769)
  t380 = (v10795 ^ v10721)
  t381 = (v10797 ^ v10791)
  t382 = (v10769 * v10723)
  t383 = (v10815 - v10811)
  t384 = extract<63:56>(v2048)
  t385 = extract<55:48>(v2048)
  t386 = extract<47:40>(v2048)
  t387 = extract<39:32>(v2048)
  t388 = extract<31:24>(v2048)
  t389 = extract<23:16>(v2048)
  t390 = extract<15:8>(v2048)
  t391 = extract<63:56>(v2050)
  t392 = extract<55:48>(v2050)
  t393 = extract<47:40>(v2050)
  t394 = extract<39:32>(v2050)
  t395 = extract<31:24>(v2050)
  t396 = extract<23:16>(v2050)
  t397 = extract<15:8>(v2050)
  t398 = extract<63:56>(v2054)
  t399 = extract<55:48>(v2054)
  t400 = extract<47:40>(v2054)
  t401 = extract<39:32>(v2054)
  t402 = extract<31:24>(v2054)
  t403 = extract<23:16>(v2054)
  t404 = extract<15:8>(v2054)
  t405 = extract<63:56>(v2058)
  t406 = extract<55:48>(v2058)
  t407 = extract<47:40>(v2058)
  t408 = extract<39:32>(v2058)
  t409 = extract<31:24>(v2058)
  t410 = extract<23:16>(v2058)
  t411 = extract<15:8>(v2058)
  t412 = extract<63:56>(v2056)
  t413 = extract<55:48>(v2056)
  t414 = extract<47:40>(v2056)
  t415 = extract<39:32>(v2056)
  t416 = extract<31:24>(v2056)
  t417 = extract<23:16>(v2056)
  t418 = extract<15:8>(v2056)
  t419 = extract<63:56>(v2051)
  t420 = extract<55:48>(v2051)
  t421 = extract<47:40>(v2051)
  t422 = extract<39:32>(v2051)
  t423 = extract<31:24>(v2051)
  t424 = extract<23:16>(v2051)
  t425 = extract<15:8>(v2051)
  t426 = extract<63:56>(v2053)
  t427 = extract<55:48>(v2053)
  t428 = extract<47:40>(v2053)
  t429 = extract<39:32>(v2053)
  t430 = extract<31:24>(v2053)
  t431 = extract<23:16>(v2053)
  t432 = extract<15:8>(v2053)
  t433 = extract<63:56>(v2055)
  t434 = extract<55:48>(v2055)
  t435 = extract<47:40>(v2055)
  t436 = extract<39:32>(v2055)
  t437 = extract<31:24>(v2055)
  t438 = extract<23:16>(v2055)
  t439 = extract<15:8>(v2055)
  t440 = extract<63:56>(v2057)
  t441 = extract<55:48>(v2057)
  t442 = extract<47:40>(v2057)
  t443 = extract<39:32>(v2057)
  t444 = extract<31:24>(v2057)
  t445 = extract<23:16>(v2057)
  t446 = extract<15:8>(v2057)
  t447 = extract<63:56>(v2403)
  t448 = extract<55:48>(v2403)
  t449 = extract<47:40>(v2403)
  t450 = extract<39:32>(v2403)
  t451 = extract<31:24>(v2403)
  t452 = extract<23:16>(v2403)
  t453 = extract<15:8>(v2403)
  t454 = extract<63:56>(v2059)
  t455 = extract<55:48>(v2059)
  t456 = extract<47:40>(v2059)
  t457 = extract<39:32>(v2059)
  t458 = extract<31:24>(v2059)
  t459 = extract<23:16>(v2059)
  t460 = extract<15:8>(v2059)
  t461 = extract<63:56>(v2049)
  t462 = extract<55:48>(v2049)
  t463 = extract<47:40>(v2049)
  t464 = extract<39:32>(v2049)
  t465 = extract<31:24>(v2049)
  t466 = extract<23:16>(v2049)
  t467 = extract<15:8>(v2049)
  t468 = extract<63:56>(v2897)
  t469 = extract<55:48>(v2897)
  t470 = extract<47:40>(v2897)
  t471 = extract<39:32>(v2897)
  t472 = extract<31:24>(v2897)
  t473 = extract<23:16>(v2897)
  t474 = extract<15:8>(v2897)
  t475 = extract<63:56>(v3012)
  t476 = extract<55:48>(v3012)
  t477 = extract<47:40>(v3012)
  t478 = extract<39:32>(v3012)
  t479 = extract<31:24>(v3012)
  t480 = extract<23:16>(v3012)
  t481 = extract<15:8>(v3012)
  t482 = extract<63:56>(v3025)
  t483 = extract<55:48>(v3025)
  t484 = extract<47:40>(v3025)
  t485 = extract<39:32>(v3025)
  t486 = extract<31:24>(v3025)
  t487 = extract<23:16>(v3025)
  t488 = extract<15:8>(v3025)
  t489 = extract<63:56>(v3051)
  t490 = extract<55:48>(v3051)
  t491 = extract<47:40>(v3051)
  t492 = extract<39:32>(v3051)
  t493 = extract<31:24>(v3051)
  t494 = extract<23:16>(v3051)
  t495 = extract<15:8>(v3051)
  t496 = extract<63:56>(v3064)
  t497 = extract<55:48>(v3064)
  t498 = extract<47:40>(v3064)
  t499 = extract<39:32>(v3064)
  t500 = extract<31:24>(v3064)
  t501 = extract<23:16>(v3064)
  t502 = extract<15:8>(v3064)
  t503 = extract<63:56>(v3092)
  t504 = extract<55:48>(v3092)
  t505 = extract<47:40>(v3092)
  t506 = extract<39:32>(v3092)
  t507 = extract<31:24>(v3092)
  t508 = extract<23:16>(v3092)
  t509 = extract<15:8>(v3092)
  t510 = extract<63:56>(v3118)
  t511 = extract<55:48>(v3118)
  t512 = extract<47:40>(v3118)
  t513 = extract<39:32>(v3118)
  t514 = extract<31:24>(v3118)
  t515 = extract<23:16>(v3118)
  t516 = extract<15:8>(v3118)
  t517 = extract<31:0>(v2057)
  t518 = extract<63:56>(v3132)
  t519 = extract<55:48>(v3132)
  t520 = extract<47:40>(v3132)
  t521 = extract<39:32>(v3132)
  t522 = extract<63:56>(v3145)
  t523 = extract<55:48>(v3145)
  t524 = extract<47:40>(v3145)
  t525 = extract<39:32>(v3145)
  t526 = extract<31:24>(v3145)
  t527 = extract<23:16>(v3145)
  t528 = extract<15:8>(v3145)
  t529 = extract<63:56>(v3184)
  t530 = extract<55:48>(v3184)
  t531 = extract<47:40>(v3184)
  t532 = extract<39:32>(v3184)
  t533 = extract<31:24>(v3184)
  t534 = extract<23:16>(v3184)
  t535 = extract<15:8>(v3184)
  t536 = extract<63:56>(v4234)
  t537 = extract<55:48>(v4234)
  t538 = extract<47:40>(v4234)
  t539 = extract<39:32>(v4234)
  t540 = extract<31:24>(v4234)
  t541 = extract<23:16>(v4234)
  t542 = extract<15:8>(v4234)
  t543 = extract<31:0>(v5027)
  t544 = extract<31:0>(v5100)
  t545 = extract<31:0>(v5173)
  t546 = extract<31:0>(v5247)
  t547 = extract<31:0>(v5335)
  t548 = (v5374 - v5381)
  t549 = extract<31:0>(v5421)
  t550 = (extract<31:0>(v5400) & extract<31:0>(v5316))
  t551 = extract<63:56>(v5467)
  t552 = extract<55:48>(v5467)
  t553 = extract<47:40>(v5467)
  t554 = extract<39:32>(v5467)
  t555 = extract<31:24>(v5466)
  t556 = extract<23:16>(v5466)
  t557 = extract<15:8>(v5466)
  t558 = extract<31:0>(v5515)
  t559 = extract<31:0>(v5589)
  t560 = extract<31:0>(v5733)
  t561 = (v5781 - v5788)
  t562 = (0x1 & ((v5710 == 1) ? 0x1 : 0x0))
  t563 = zext<?>(v5802)
  t564 = (extract<31:0>(v5800) & v5803)
  t565 = extract<63:56>(v5807)
  t566 = extract<55:48>(v5807)
  t567 = extract<47:40>(v5807)
  t568 = extract<39:32>(v5807)
  t569 = extract<31:24>(v5806)
  t570 = extract<23:16>(v5806)
  t571 = extract<15:8>(v5806)
  t572 = extract<31:0>(v5844)
  t573 = extract<31:0>(v5956)
  t574 = extract<31:0>(v6392)
  t575 = extract<31:0>(v6474)
  t576 = (v6556 - v6563)
  t577 = extract<31:0>(v6614)
  t578 = (v6653 - v6660)
  t579 = ((v6668 == 1) ? 0x1 : 0x0)
  t580 = extract<31:0>(v6695)
  t581 = extract<31:0>(v6582)
  t582 = (v6751 - v6758)
  t583 = extract<31:0>(v6775)
  t584 = ((v6773 == 1) ? 0x1 : 0x0)
  t585 = extract<31:0>(v6802)
  t586 = extract<63:56>(v6960)
  t587 = extract<55:48>(v6960)
  t588 = extract<47:40>(v6960)
  t589 = extract<39:32>(v6960)
  t590 = extract<31:24>(v6960)
  t591 = extract<23:16>(v6960)
  t592 = extract<15:8>(v6960)
  t593 = extract<31:0>(v7001)
  t594 = (v7003 & 0x1ffffff)
  t595 = (v7016 & 0x9196c7)
  t596 = (v7019 + v7019)
  t597 = (0x9196c7 + extract<31:0>(v7001))
  t598 = (v7036 & 0x1ffffff)
  t599 = -(v7027)
  t600 = extract<31:0>((v7001 + v7054))
  t601 = (v7062 + 0x9196c7)
  t602 = (v7065 & 0x1ffffff)
  t603 = extract<31:0>(v7084)
  t604 = (v7091 & 0x1ffffff)
  t605 = (extract<31:0>(v7106) & 0x134e3ea)
  t606 = (v7074 - v7045)
  t607 = (v7045 - v7006)
  t608 = ((extract<31:0>(v7084) + 0x19a71f5) + zext<?>(v7140))
  t609 = (v7146 - v7113)
  t610 = (v7157 - extract<31:0>(v7136))
  t611 = (v7166 & 0x1ffffff)
  t612 = (extract<31:0>(v7208) & 0x3af9)
  t613 = (v7146 & 0x1ffffff)
  t614 = (v7113 | extract<31:0>(v7136))
  t615 = -(v7231)
  t616 = (v7239 & 0x1ffffff)
  t617 = (extract<31:0>(v7262) & extract<31:0>(v7136))
  t618 = (v7191 - v7223)
  t619 = (extract<31:0>(v7287) | v7264)
  t620 = (v7289 + v7215)
  t621 = (v7223 - v7094)
  t622 = (extract<31:0>(v7314) - v7297)
  t623 = (v7322 + 0x3d7c)
  t624 = extract<63:56>(v7646)
  t625 = extract<55:48>(v7646)
  t626 = extract<47:40>(v7646)
  t627 = extract<39:32>(v7646)
  t628 = extract<31:24>(v7646)
  t629 = extract<23:16>(v7646)
  t630 = extract<15:8>(v7646)
  t631 = extract<63:56>(v8108)
  t632 = extract<55:48>(v8108)
  t633 = extract<47:40>(v8108)
  t634 = extract<39:32>(v8108)
  t635 = extract<63:56>(v8172)
  t636 = extract<55:48>(v8172)
  t637 = extract<47:40>(v8172)
  t638 = extract<39:32>(v8172)
  t639 = extract<31:24>(v8172)
  t640 = extract<23:16>(v8172)
  t641 = extract<15:8>(v8172)
  t642 = extract<63:56>(v8208)
  t643 = extract<55:48>(v8208)
  t644 = extract<47:40>(v8208)
  t645 = extract<39:32>(v8208)
  t646 = extract<31:24>(v8208)
  t647 = extract<23:16>(v8208)
  t648 = extract<15:8>(v8208)
  t649 = extract<31:0>(v8229)
  t650 = (v8231 & 0xdf44dc9)
  t651 = (v8234 + v8234)
  t652 = extract<31:0>((v8229 + v8227))
  t653 = (v8251 & 0x1fffffff)
  t654 = -(v8242)
  t655 = (v8264 + extract<31:0>(v8229))
  t656 = (v8273 + 0xdf44dc9)
  t657 = (v8282 & 0x1fffffff)
  t658 = (extract<31:0>(v8310) & 0x11c4274c)
  t659 = (v8256 - 0xdf44dc9)
  t660 = (v8291 - v8256)
  t661 = (extract<31:0>(v8301) + extract<31:0>(v8340))
  t662 = extract<31:0>((v8360 + v8368))
  t663 = (v8370 - v8317)
  t664 = (v8375 - extract<31:0>(v8357))
  t665 = (v8370 & 0x1fffffff)
  t666 = (v8384 & 0x1fffffff)
  t667 = (v8359 & 0x1fffffff)
  t668 = (v8409 - 0x18e213a6)
  t669 = (v8417 - v8409)
  t670 = (v8317 | extract<31:0>(v8357))
  t671 = -(v8491)
  t672 = (v8499 & 0x1fffffff)
  t673 = ((((((v8466 == 1) ? 0x1 : 0x0) | (((v8334 == 1) ? 0x1 : 0x0) & ((v8453 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8427)) - ((((((~(v8351) & ~(v8355)) == 1) ? 0x1 : 0x0) & ((v8513 == 1) ? 0x1 : 0x0)) | (((~(v8483) & ~(v8487)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8434) & 0x1b))) + 0x2d)
  t674 = zext<?>(v8563)
  t675 = extract<63:56>(v8633)
  t676 = extract<55:48>(v8633)
  t677 = extract<47:40>(v8633)
  t678 = extract<39:32>(v8633)
  t679 = extract<31:24>(v8633)
  t680 = extract<23:16>(v8633)
  t681 = extract<15:8>(v8633)
  t682 = extract<63:56>(v8716)
  t683 = extract<55:48>(v8716)
  t684 = extract<47:40>(v8716)
  t685 = extract<39:32>(v8716)
  t686 = extract<31:24>(v8716)
  t687 = extract<23:16>(v8716)
  t688 = extract<15:8>(v8716)
  t689 = extract<63:56>(v9192)
  t690 = extract<55:48>(v9192)
  t691 = extract<47:40>(v9192)
  t692 = extract<39:32>(v9192)
  t693 = extract<31:24>(v9192)
  t694 = extract<23:16>(v9192)
  t695 = extract<15:8>(v9192)
  t696 = extract<31:0>(v9238)
  t697 = (v9240 | 0x32223e34)
  t698 = extract<31:0>((v8888 + v9238))
  t699 = (v9251 - v9243)
  t700 = (v9269 & 0x1fffffff)
  t701 = (v9251 & 0x1fffffff)
  t702 = (v9256 & 0x1fffffff)
  t703 = extract<31:0>(v9302)
  t704 = (v9309 & 0x1fffffff)
  t705 = extract<31:0>((v9302 + v9322))
  t706 = (extract<31:0>(v9302) | 0x9e0581)
  t707 = (v9274 - v9282)
  t708 = (v9290 - v9282)
  t709 = (v9329 + extract<31:0>(v9355))
  t710 = (v9374 & 0x1fffffff)
  t711 = (v9374 - v9332)
  t712 = (v9393 - extract<31:0>(v9372))
  t713 = (0x1fffffff & v9402)
  t714 = (v9312 - v9385)
  t715 = (0x9e0581 + extract<31:0>(v9355))
  t716 = (v9468 & 0x1fffffff)
  t717 = (v9411 - v9385)
  t718 = extract<63:56>(v9510)
  t719 = extract<55:48>(v9510)
  t720 = extract<47:40>(v9510)
  t721 = extract<39:32>(v9510)
  t722 = extract<31:24>(v9510)
  t723 = extract<23:16>(v9510)
  t724 = extract<15:8>(v9510)
  t725 = extract<63:56>(v9523)
  t726 = extract<55:48>(v9523)
  t727 = extract<47:40>(v9523)
  t728 = extract<39:32>(v9523)
  t729 = extract<31:24>(v9523)
  t730 = extract<23:16>(v9523)
  t731 = extract<15:8>(v9523)
  t732 = extract<63:56>(v9536)
  t733 = extract<55:48>(v9536)
  t734 = extract<47:40>(v9536)
  t735 = extract<39:32>(v9536)
  t736 = extract<31:24>(v9536)
  t737 = extract<23:16>(v9536)
  t738 = extract<15:8>(v9536)
  t739 = extract<63:56>(v9560)
  t740 = extract<55:48>(v9560)
  t741 = extract<47:40>(v9560)
  t742 = extract<39:32>(v9560)
  t743 = extract<31:24>(v9560)
  t744 = extract<23:16>(v9560)
  t745 = extract<15:8>(v9560)
  t746 = (v9332 + extract<31:0>(v9372))
  t747 = -(v9590)
  t748 = (v9599 & 0x1fffffff)
  t749 = (((0x28 + extract<7:0>(v9442)) + (((((~(v9349) & ~(v9353)) == 1) ? 0x1 : 0x0) & ((v9482 == 1) ? 0x1 : 0x0)) | (((~(v9460) & ~(v9464)) == 1) ? 0x1 : 0x0))) - ((((((~(v9366) & ~(v9370)) == 1) ? 0x1 : 0x0) & ((v9613 == 1) ? 0x1 : 0x0)) | (((~(v9502) & ~(v9506)) == 1) ? 0x1 : 0x0)) + (0x28 | extract<7:0>(v9442))))
  t750 = zext<?>(v9672)
  t751 = extract<63:56>(v9755)
  t752 = extract<55:48>(v9755)
  t753 = extract<47:40>(v9755)
  t754 = extract<39:32>(v9755)
  t755 = extract<31:24>(v9755)
  t756 = extract<23:16>(v9755)
  t757 = extract<15:8>(v9755)
  t758 = extract<63:56>(v9896)
  t759 = extract<55:48>(v9896)
  t760 = extract<47:40>(v9896)
  t761 = extract<39:32>(v9896)
  t762 = extract<31:24>(v9896)
  t763 = extract<23:16>(v9896)
  t764 = extract<15:8>(v9896)
  t765 = extract<63:56>(v10007)
  t766 = extract<55:48>(v10007)
  t767 = extract<47:40>(v10007)
  t768 = extract<39:32>(v10007)
  t769 = extract<31:24>(v10007)
  t770 = extract<23:16>(v10007)
  t771 = extract<15:8>(v10007)
  t772 = extract<63:56>(v10050)
  t773 = extract<55:48>(v10050)
  t774 = extract<47:40>(v10050)
  t775 = extract<39:32>(v10050)
  t776 = extract<31:24>(v10050)
  t777 = extract<23:16>(v10050)
  t778 = extract<15:8>(v10050)
  t779 = extract<63:56>(v10430)
  t780 = extract<55:48>(v10430)
  t781 = extract<47:40>(v10430)
  t782 = extract<39:32>(v10430)
  t783 = extract<31:24>(v10430)
  t784 = extract<23:16>(v10430)
  t785 = extract<15:8>(v10430)
  t786 = extract<63:56>(v10597)
  t787 = extract<55:48>(v10597)
  t788 = extract<47:40>(v10597)
  t789 = extract<39:32>(v10597)
  t790 = extract<31:24>(v10597)
  t791 = extract<23:16>(v10597)
  t792 = extract<15:8>(v10597)
  t793 = extract<63:56>(v10605)
  t794 = extract<55:48>(v10605)
  t795 = extract<47:40>(v10605)
  t796 = extract<39:32>(v10605)
  t797 = extract<31:24>(v10605)
  t798 = extract<23:16>(v10605)
  t799 = extract<15:8>(v10605)
  t800 = extract<63:56>(v10637)
  t801 = extract<55:48>(v10637)
  t802 = extract<47:40>(v10637)
  t803 = extract<39:32>(v10637)
  t804 = extract<31:24>(v10637)
  t805 = extract<23:16>(v10637)
  t806 = extract<15:8>(v10637)
  t807 = extract<63:56>(v10635)
  t808 = extract<55:48>(v10635)
  t809 = extract<47:40>(v10635)
  t810 = extract<39:32>(v10635)
  t811 = extract<31:24>(v10635)
  t812 = extract<23:16>(v10635)
  t813 = extract<15:8>(v10635)
  t814 = extract<63:56>(v10591)
  t815 = extract<55:48>(v10591)
  t816 = extract<47:40>(v10591)
  t817 = extract<39:32>(v10591)
  t818 = extract<31:24>(v10591)
  t819 = extract<23:16>(v10591)
  t820 = extract<15:8>(v10591)
  t821 = extract<7:0>(v10817)
  t822 = (0x2 * extract<7:0>(v10817))
  t823 = (0x3 * extract<7:0>(v10817))
  t824 = (0x4 * extract<7:0>(v10817))
  t825 = (0x5 * extract<7:0>(v10817))
  t826 = (0x6 * extract<7:0>(v10817))
  t827 = (0x7 * extract<7:0>(v10817))
  t828 = (0x8 * extract<7:0>(v10817))
  t829 = (0x9 * extract<7:0>(v10817))
  t830 = (0xa * extract<7:0>(v10817))
  t831 = (0xb * extract<7:0>(v10817))
  t832 = (0xc * extract<7:0>(v10817))
  t833 = (0xd * extract<7:0>(v10817))
  t834 = (0xe * extract<7:0>(v10817))
  t835 = (0xf * extract<7:0>(v10817))
  t836 = (0x10 * extract<7:0>(v10817))
  t837 = (0x11 * extract<7:0>(v10817))
  t838 = (0x12 * extract<7:0>(v10817))
  t839 = (0x13 * extract<7:0>(v10817))
  t840 = (0x14 * extract<7:0>(v10817))
  t841 = (0x15 * extract<7:0>(v10817))
  t842 = (0x16 * extract<7:0>(v10817))
  t843 = (0x17 * extract<7:0>(v10817))
  t844 = (0x18 * extract<7:0>(v10817))
  t845 = (0x19 * extract<7:0>(v10817))
  t846 = (0x1a * extract<7:0>(v10817))
  t847 = (0x1b * extract<7:0>(v10817))
  t848 = (0x1c * extract<7:0>(v10817))
  t849 = (0x1d * extract<7:0>(v10817))
  t850 = (0x1e * extract<7:0>(v10817))
  t851 = (0x1f * extract<7:0>(v10817))
  t852 = (0x20 * extract<7:0>(v10817))
  t853 = (0x21 * extract<7:0>(v10817))
  t854 = (0x22 * extract<7:0>(v10817))
  t855 = (0x23 * extract<7:0>(v10817))
  t856 = (0x24 * extract<7:0>(v10817))
  t857 = (0x25 * extract<7:0>(v10817))
  t858 = (0x26 * extract<7:0>(v10817))
  t859 = (0x27 * extract<7:0>(v10817))
  t860 = (0x28 * extract<7:0>(v10817))
  t861 = (0x29 * extract<7:0>(v10817))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414fc371: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1418e6e02: mov rbp, rsp
    rbp = v2770;

    // 0x1418e6e0c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1418e6e17: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1418e6e67: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1418e6eb8: mov rax, r11
    rax = v2978;

    // 0x1418e6ebb: sub rax, rsi
    rax = t1;

    // 0x1418e6ec5: or rcx, rdi
    rcx = v2946;

    // 0x1418e6ec8: imul rcx, rax
    rcx = v2982;

    // 0x1418e6ecc: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1418e6ed5: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1418e6ee7: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1418e6ef0: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1418e6efc: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1418e6f04: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1418e6f13: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1418e6f22: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1418e6f31: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1418e6f40: mov eax, dword ptr [r12 + 0x120]
    rax = t2;

    // 0x1418e6f4f: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1418e6f7c: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1418e6fc1: mov rax, rcx
    rax = v3240;

    // 0x1418e6feb: mov rax, rdx
    rax = v3077;

    // 0x1418e70f6: mov r14, r10
    r14 = v3197;

    // 0x1418e70f9: xor r14, rdi
    r14 = v3626;

    // 0x1418e7100: mov rdx, r14
    rdx = v3637;

    // 0x1418e7110: mov r9, r14
    r9 = v3637;

    // 0x1418e713b: mov rdi, r10
    rdi = v3197;

    // 0x1418e713e: xor rdi, rax
    rdi = v3708;

    // 0x1418e7145: mov rdx, rdi
    rdx = v3719;

    // 0x1418e714c: mov r14, rdi
    r14 = v3719;

    // 0x1418e717a: mov rdx, r10
    rdx = v3197;

    // 0x1418e717d: xor rdx, r8
    rdx = v3779;

    // 0x1418e7184: mov rax, rdx
    rax = v3790;

    // 0x1418e718b: mov r14, rdx
    r14 = v3790;

    // 0x1418e71bf: mov r8, r10
    r8 = v3197;

    // 0x1418e71c2: xor r8, rdi
    r8 = v3861;

    // 0x1418e71c9: mov rdx, r8
    rdx = v3872;

    // 0x1418e71d0: mov r14, r8
    r14 = v3872;

    // 0x1418e71fb: mov r9, r10
    r9 = v3197;

    // 0x1418e7202: mov rsi, r10
    rsi = v3197;

    // 0x1418e7292: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3051;

    // 0x1418e7296: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3469;

    // 0x1418e72b1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3484;

    // 0x1418e72d4: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3079;

    // 0x1418e72db: mov rdi, r8
    rdi = v4327;

    // 0x1418e72e1: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3568;

    // 0x1418e7302: imul r12, rcx
    r12 = v3689;

    // 0x1418e7306: mov r10, rcx
    r10 = v4387;

    // 0x1418e731c: mov r14, qword ptr [rbp - 0x28]
    r14 = v2916;

    // 0x1418e7324: sub rcx, rax
    rcx = v4412;

    // 0x1418e7334: add rax, r11
    rax = v2978;

    // 0x1418e7337: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2976;

    // 0x1418e7357: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3599;

    // 0x1418e736b: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3145;

    // 0x1418e7372: sub r11, rsi
    r11 = t3;

    // 0x1418e7375: mov r15, qword ptr [rbp - 0x40]
    r15 = v2884;

    // 0x1418e7379: imul r11, r15
    r11 = v4502;

    // 0x1418e737d: mov rdx, r8
    rdx = v4327;

    // 0x1418e7380: sub rdx, rsi
    rdx = t4;

    // 0x1418e7383: sub rdx, r11
    rdx = t5;

    // 0x1418e7386: add rax, rdx
    rax = t6;

    // 0x1418e7393: add rdi, rax
    rdi = t7;

    // 0x1418e7396: imul rcx, r10
    rcx = v4492;

    // 0x1418e739a: mov rbx, r10
    rbx = v4393;

    // 0x1418e73a1: add rdi, rcx
    rdi = t8;

    // 0x1418e73b1: add rax, rdx
    rax = t9;

    // 0x1418e73b4: add r11, rsi
    r11 = t10;

    // 0x1418e73bb: add r11, rdi
    r11 = v4594;

    // 0x1418e73be: sub rax, rdi
    rax = v4586;

    // 0x1418e73cb: add rcx, rax
    rcx = t11;

    // 0x1418e7414: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3077;

    // 0x1418e7428: mov r11, rdx
    r11 = v4706;

    // 0x1418e7438: imul r10, r15
    r10 = v4677;

    // 0x1418e744f: imul rdx, rbx
    rdx = v4718;

    // 0x1418e746a: sub rcx, rax
    rcx = v4781;

    // 0x1418e747d: add r10, rax
    r10 = v4807;

    // 0x1418e7484: add r10, rdx
    r10 = v4815;

    // 0x1418e74a8: mov rcx, r8
    rcx = v4327;

    // 0x1418e74b1: imul rax, r15
    rax = v4875;

    // 0x1418e74ef: add rax, rsi
    rax = v4947;

    // 0x1418e74f2: sub rdx, rsi
    rdx = v4939;

    // 0x1418e7506: add rcx, rax
    rcx = v4959;

    // 0x1418e751a: mov r10, qword ptr [rbp - 0x48]
    r10 = v3064;

    // 0x1418e751e: mov r8, r10
    r8 = v5010;

    // 0x1418e7521: xor r8, rdi
    r8 = t12;

    // 0x1418e7524: imul r8, rdi
    r8 = t13;

    // 0x1418e7528: mov rsi, r8
    rsi = v5021;

    // 0x1418e752b: shr rsi, 0x3c
    rsi = t14;

    // 0x1418e7538: mov rax, r8
    rax = v5021;

    // 0x1418e753d: shr rax, cl
    rax = t15;

    // 0x1418e7540: mov ecx, esi
    rcx = t16;

    // 0x1418e7542: shr rax, cl
    rax = t17;

    // 0x1418e7545: xor rax, r8
    rax = t18;

    // 0x1418e7548: imul rax, rdi
    rax = t19;

    // 0x1418e7556: mov r9, r10
    r9 = v5010;

    // 0x1418e7559: xor r9, r8
    r9 = t20;

    // 0x1418e755c: imul r9, r8
    r9 = t21;

    // 0x1418e7560: mov rsi, r9
    rsi = v5094;

    // 0x1418e7563: shr rsi, 0x3c
    rsi = t22;

    // 0x1418e7567: mov rdi, r9
    rdi = v5094;

    // 0x1418e756c: shr rdi, cl
    rdi = t23;

    // 0x1418e756f: mov ecx, esi
    rcx = t24;

    // 0x1418e7571: shr rdi, cl
    rdi = t25;

    // 0x1418e7574: xor rdi, r9
    rdi = t26;

    // 0x1418e7577: imul rdi, r8
    rdi = t27;

    // 0x1418e757b: xor rax, rdi
    rax = t28;

    // 0x1418e7588: add r12, rax
    r12 = t29;

    // 0x1418e7595: mov r8, r10
    r8 = v5010;

    // 0x1418e7598: xor r8, rax
    r8 = t30;

    // 0x1418e759b: imul r8, rax
    r8 = t31;

    // 0x1418e759f: mov rsi, r8
    rsi = v5167;

    // 0x1418e75a2: shr rsi, 0x3c
    rsi = t32;

    // 0x1418e75a6: mov r9, r8
    r9 = v5167;

    // 0x1418e75ab: shr r9, cl
    r9 = t33;

    // 0x1418e75ae: mov ecx, esi
    rcx = t34;

    // 0x1418e75b0: shr r9, cl
    r9 = t35;

    // 0x1418e75b3: xor r9, r8
    r9 = t36;

    // 0x1418e75b6: imul r9, rax
    r9 = t37;

    // 0x1418e75ba: xor r9, rdi
    r9 = t38;

    // 0x1418e75c7: xor rax, r9
    rax = t39;

    // 0x1418e75d4: mov r9, r10
    r9 = v5010;

    // 0x1418e75d7: mov rbx, r10
    rbx = v5010;

    // 0x1418e75da: xor r9, r8
    r9 = t40;

    // 0x1418e75dd: imul r9, r8
    r9 = t41;

    // 0x1418e75e1: mov rsi, r9
    rsi = v5241;

    // 0x1418e75e4: shr rsi, 0x3c
    rsi = t42;

    // 0x1418e75e8: mov r10, r9
    r10 = v5241;

    // 0x1418e75ed: shr r10, cl
    r10 = t43;

    // 0x1418e75f0: mov ecx, esi
    rcx = t44;

    // 0x1418e75f2: shr r10, cl
    r10 = t45;

    // 0x1418e75f5: xor r10, r9
    r10 = t46;

    // 0x1418e75f8: imul r10, r8
    r10 = t47;

    // 0x1418e75fc: xor r10, rdi
    r10 = t48;

    // 0x1418e7609: xor rcx, r10
    rcx = t49;

    // 0x1418e760f: or rcx, rax
    rcx = t50;

    // 0x1418e7612: sete r11b
    r11 = t51;

    // 0x1418e7620: mov r8, rbx
    r8 = v5232;

    // 0x1418e7623: xor r8, rax
    r8 = t52;

    // 0x1418e7626: imul r8, rax
    r8 = t53;

    // 0x1418e762a: mov rsi, r8
    rsi = v5329;

    // 0x1418e762d: shr rsi, 0x3c
    rsi = t54;

    // 0x1418e7631: mov r10, r8
    r10 = v5329;

    // 0x1418e7636: shr r10, cl
    r10 = t55;

    // 0x1418e7639: mov ecx, esi
    rcx = t56;

    // 0x1418e763b: shr r10, cl
    r10 = t57;

    // 0x1418e763e: xor r10, r8
    r10 = t58;

    // 0x1418e7641: imul r10, rax
    r10 = t59;

    // 0x1418e7645: xor r10, rdi
    r10 = t60;

    // 0x1418e7657: sete cl
    rcx = t61;

    // 0x1418e765a: mov r9, rcx
    r9 = v5398;

    // 0x1418e7667: mov r8, qword ptr [rbp - 0x90]
    r8 = v2897;

    // 0x1418e766e: mov rdi, r8
    rdi = v5404;

    // 0x1418e7671: xor rdi, rax
    rdi = t62;

    // 0x1418e7674: imul rdi, rax
    rdi = t63;

    // 0x1418e7678: mov rsi, rdi
    rsi = v5415;

    // 0x1418e767b: shr rsi, 0x3c
    rsi = t64;

    // 0x1418e7688: mov r10, rdi
    r10 = v5415;

    // 0x1418e768d: shr r10, cl
    r10 = t65;

    // 0x1418e7690: mov ecx, esi
    rcx = t66;

    // 0x1418e7692: shr r10, cl
    r10 = t67;

    // 0x1418e7695: and r9d, r11d
    r9 = t68;

    // 0x1418e769c: xor r10, rdi
    r10 = t69;

    // 0x1418e769f: imul r10, rax
    r10 = t70;

    // 0x1418e76ad: mov rdi, r8
    rdi = v5404;

    // 0x1418e76b0: mov r11, r8
    r11 = v5404;

    // 0x1418e76b3: xor rdi, rax
    rdi = t71;

    // 0x1418e76b6: imul rdi, rax
    rdi = t72;

    // 0x1418e76ba: mov rsi, rdi
    rsi = v5509;

    // 0x1418e76bd: shr rsi, 0x3c
    rsi = t73;

    // 0x1418e76c1: mov r8, rdi
    r8 = v5509;

    // 0x1418e76c6: shr r8, cl
    r8 = t74;

    // 0x1418e76c9: mov ecx, esi
    rcx = t75;

    // 0x1418e76cb: shr r8, cl
    r8 = t76;

    // 0x1418e76ce: xor r8, rdi
    r8 = t77;

    // 0x1418e76d1: imul r8, rax
    r8 = t78;

    // 0x1418e76d5: xor r8, r10
    r8 = t79;

    // 0x1418e76e2: xor rax, r8
    rax = t80;

    // 0x1418e76ef: mov r8, r11
    r8 = v5500;

    // 0x1418e76f2: mov r14, r11
    r14 = v5500;

    // 0x1418e76f5: xor r8, rdi
    r8 = t81;

    // 0x1418e76f8: imul r8, rdi
    r8 = t82;

    // 0x1418e76fc: mov rsi, r8
    rsi = v5583;

    // 0x1418e76ff: shr rsi, 0x3c
    rsi = t83;

    // 0x1418e7703: mov r11, r8
    r11 = v5583;

    // 0x1418e7708: shr r11, cl
    r11 = t84;

    // 0x1418e770b: mov ecx, esi
    rcx = t85;

    // 0x1418e770d: shr r11, cl
    r11 = t86;

    // 0x1418e7710: xor r11, r8
    r11 = t87;

    // 0x1418e7713: imul r11, rdi
    r11 = t88;

    // 0x1418e7717: xor r11, r10
    r11 = t89;

    // 0x1418e7724: xor rcx, r11
    rcx = t90;

    // 0x1418e7727: imul r12, r9
    r12 = t91;

    // 0x1418e7739: mov r9, r15
    r9 = v4510;

    // 0x1418e774d: sub rdi, r12
    rdi = t92;

    // 0x1418e7750: add rdi, 0x11496
    rdi = t93;

    // 0x1418e7757: imul rdi, rsi
    rdi = v5693;

    // 0x1418e775b: or rcx, rax
    rcx = t94;

    // 0x1418e775e: sete al
    rax = t95;

    // 0x1418e776b: mov r11, r14
    r11 = v5574;

    // 0x1418e776e: mov rbx, r14
    rbx = v5574;

    // 0x1418e7771: xor r11, r8
    r11 = t96;

    // 0x1418e7774: imul r11, r8
    r11 = t97;

    // 0x1418e7778: mov rsi, r11
    rsi = v5727;

    // 0x1418e777b: shr rsi, 0x3c
    rsi = t98;

    // 0x1418e777f: mov r14, r11
    r14 = v5727;

    // 0x1418e7784: shr r14, cl
    r14 = t99;

    // 0x1418e7787: mov ecx, esi
    rcx = t100;

    // 0x1418e7789: shr r14, cl
    r14 = t101;

    // 0x1418e778c: xor r14, r11
    r14 = t102;

    // 0x1418e778f: imul r14, r8
    r14 = t103;

    // 0x1418e7793: mov rsi, r15
    rsi = v4510;

    // 0x1418e7796: and sil, al
    rsi = t104;

    // 0x1418e7799: xor r14, r10
    r14 = t105;

    // 0x1418e77ae: sete cl
    rcx = t106;

    // 0x1418e77b1: movzx eax, sil
    rax = t107;

    // 0x1418e77b5: and ecx, eax
    rcx = t108;

    // 0x1418e77b7: mov r9, rcx
    r9 = v5807;

    // 0x1418e77cb: mov r8, rbx
    r8 = v5718;

    // 0x1418e77ce: xor r8, rax
    r8 = t109;

    // 0x1418e77d1: imul r8, rax
    r8 = t110;

    // 0x1418e77d5: mov rsi, r8
    rsi = v5838;

    // 0x1418e77d8: shr rsi, 0x3c
    rsi = t111;

    // 0x1418e77dc: mov r11, r8
    r11 = v5838;

    // 0x1418e77e1: shr r11, cl
    r11 = t112;

    // 0x1418e77e4: mov ecx, esi
    rcx = t113;

    // 0x1418e77e6: shr r11, cl
    r11 = t114;

    // 0x1418e77e9: xor r11, r8
    r11 = t115;

    // 0x1418e77ec: imul r11, rax
    r11 = t116;

    // 0x1418e77f0: xor r11, r10
    r11 = t117;

    // 0x1418e77f3: add rdi, r12
    rdi = t118;

    // 0x1418e77f6: sub r11, rdi
    r11 = t119;

    // 0x1418e7803: add rsi, r11
    rsi = t120;

    // 0x1418e7806: imul rsi, r9
    rsi = t121;

    // 0x1418e780a: add rsi, rdi
    rsi = t122;

    // 0x1418e7817: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3105;

    // 0x1418e781e: mov rdi, rbx
    rdi = v5930;

    // 0x1418e7821: xor rdi, rax
    rdi = v5928;

    // 0x1418e7828: mov rdx, rdi
    rdx = v5941;

    // 0x1418e782f: mov r8, rdi
    r8 = v5941;

    // 0x1418e7832: mov r9b, byte ptr [rbp - 0x10]
    r9 = t123;

    // 0x1418e7836: mov ecx, r9d
    rcx = t124;

    // 0x1418e784e: mov r11, rbx
    r11 = v5930;

    // 0x1418e7851: mov r14, rbx
    r14 = v5930;

    // 0x1418e7854: xor r11, r10
    r11 = v5984;

    // 0x1418e785b: mov rdx, r11
    rdx = v5997;

    // 0x1418e7862: mov rdi, r11
    rdi = v5997;

    // 0x1418e7865: mov ecx, r9d
    rcx = t125;

    // 0x1418e7868: mov ebx, r9d
    rbx = t126;

    // 0x1418e788b: mov r11, r14
    r11 = v5988;

    // 0x1418e788e: xor r11, r10
    r11 = v6056;

    // 0x1418e7895: mov rdx, r11
    rdx = v6067;

    // 0x1418e789c: mov rax, r11
    rax = v6067;

    // 0x1418e789f: mov ecx, r9d
    rcx = t127;

    // 0x1418e78b7: mov r9, rcx
    r9 = v6103;

    // 0x1418e78d5: mov r10, r14
    r10 = v5988;

    // 0x1418e78d8: xor r10, r8
    r10 = v6141;

    // 0x1418e78df: mov rdx, r10
    rdx = v6152;

    // 0x1418e78e6: mov r11, r10
    r11 = v6152;

    // 0x1418e78e9: mov ecx, ebx
    rcx = t126;

    // 0x1418e7925: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2916;

    // 0x1418e7938: sub r8, rsi
    r8 = t128;

    // 0x1418e794a: mov rax, rcx
    rax = v6187;

    // 0x1418e7962: lea rax, [rsi + r8]
    rax = v5920;

    // 0x1418e7970: sub r10, rax
    r10 = t129;

    // 0x1418e7977: add rax, r10
    rax = v6337;

    // 0x1418e7984: sub rcx, rax
    rcx = t130;

    // 0x1418e7987: mov r8, rcx
    r8 = v6363;

    // 0x1418e7994: mov r12, qword ptr [rbp - 0x30]
    r12 = v3051;

    // 0x1418e7998: mov r14, r12
    r14 = v6375;

    // 0x1418e799b: xor r14, r11
    r14 = t131;

    // 0x1418e799e: imul r14, r11
    r14 = t132;

    // 0x1418e79a2: mov rdx, r14
    rdx = v6386;

    // 0x1418e79a5: shr rdx, 0x3c
    rdx = t133;

    // 0x1418e79b7: mov rdi, r14
    rdi = v6386;

    // 0x1418e79bc: shr rdi, cl
    rdi = t134;

    // 0x1418e79bf: mov ecx, edx
    rcx = t135;

    // 0x1418e79c1: shr rdi, cl
    rdi = t136;

    // 0x1418e79c4: xor rdi, r14
    rdi = t137;

    // 0x1418e79d1: mov r15, r12
    r15 = v6375;

    // 0x1418e79d4: mov rbx, r12
    rbx = v6375;

    // 0x1418e79d7: xor r15, r14
    r15 = t138;

    // 0x1418e79da: imul r15, r14
    r15 = t139;

    // 0x1418e79de: mov rdx, r15
    rdx = v6468;

    // 0x1418e79e1: shr rdx, 0x3c
    rdx = t140;

    // 0x1418e79e5: mov r12, r15
    r12 = v6468;

    // 0x1418e79ea: shr r12, cl
    r12 = t141;

    // 0x1418e79ed: mov ecx, edx
    rcx = t142;

    // 0x1418e79ef: shr r12, cl
    r12 = t143;

    // 0x1418e79f2: imul rdi, r11
    rdi = t144;

    // 0x1418e79f6: xor r12, r15
    r12 = t145;

    // 0x1418e79f9: imul r12, r14
    r12 = t146;

    // 0x1418e7a00: mov r13, qword ptr [rbp - 0xa0]
    r13 = v2976;

    // 0x1418e7a19: xor r12, rdi
    r12 = t147;

    // 0x1418e7a2b: sete dl
    rdx = t148;

    // 0x1418e7a2e: mov r12, rdx
    r12 = v6580;

    // 0x1418e7a42: mov r14, rbx
    r14 = v6459;

    // 0x1418e7a45: mov r11, rbx
    r11 = v6459;

    // 0x1418e7a48: xor r14, r8
    r14 = t149;

    // 0x1418e7a4b: imul r14, r8
    r14 = t150;

    // 0x1418e7a4f: mov rdx, r14
    rdx = v6608;

    // 0x1418e7a52: shr rdx, 0x3c
    rdx = t151;

    // 0x1418e7a56: mov r15, r14
    r15 = v6608;

    // 0x1418e7a5b: shr r15, cl
    r15 = t152;

    // 0x1418e7a5e: mov ecx, edx
    rcx = t153;

    // 0x1418e7a60: shr r15, cl
    r15 = t154;

    // 0x1418e7a63: xor r15, r14
    r15 = t155;

    // 0x1418e7a66: imul r15, r8
    r15 = t156;

    // 0x1418e7a6a: xor r15, rdi
    r15 = t157;

    // 0x1418e7a7a: sete bl
    rbx = t158;

    // 0x1418e7a8a: mov r14, r11
    r14 = v6599;

    // 0x1418e7a8d: mov r8, r11
    r8 = v6599;

    // 0x1418e7a90: xor r14, r9
    r14 = t159;

    // 0x1418e7a93: imul r14, r9
    r14 = t160;

    // 0x1418e7a97: mov rdx, r14
    rdx = v6689;

    // 0x1418e7a9a: shr rdx, 0x3c
    rdx = t161;

    // 0x1418e7a9e: mov r15, r14
    r15 = v6689;

    // 0x1418e7aa3: shr r15, cl
    r15 = t162;

    // 0x1418e7aa6: mov ecx, edx
    rcx = t163;

    // 0x1418e7aa8: shr r15, cl
    r15 = t164;

    // 0x1418e7aab: xor r15, r14
    r15 = t165;

    // 0x1418e7aae: imul r15, r9
    r15 = t166;

    // 0x1418e7ab2: mov r11d, r12d
    r11 = t167;

    // 0x1418e7ab5: and r11b, bl
    r11 = t168;

    // 0x1418e7ab8: and r11b, r13b
    r11 = t169;

    // 0x1418e7abb: xor r15, rdi
    r15 = t170;

    // 0x1418e7acd: sete dl
    rdx = t171;

    // 0x1418e7ad0: mov ebx, edx
    rbx = t172;

    // 0x1418e7ae2: xor r8, r14
    r8 = t173;

    // 0x1418e7ae5: imul r8, r14
    r8 = t174;

    // 0x1418e7ae9: mov rdx, r8
    rdx = v6796;

    // 0x1418e7aec: shr rdx, 0x3c
    rdx = t175;

    // 0x1418e7af0: mov r12, r8
    r12 = v6796;

    // 0x1418e7af5: shr r12, cl
    r12 = t176;

    // 0x1418e7af8: mov ecx, edx
    rcx = t177;

    // 0x1418e7afa: shr r12, cl
    r12 = t178;

    // 0x1418e7afd: xor r12, r8
    r12 = t179;

    // 0x1418e7b00: imul r12, r14
    r12 = t180;

    // 0x1418e7b04: xor r12, rdi
    r12 = t181;

    // 0x1418e7b07: sub r12, rsi
    r12 = t182;

    // 0x1418e7b0a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6277;

    // 0x1418e7b0e: sub r12, rcx
    r12 = v6848;

    // 0x1418e7b11: sub r12, r10
    r12 = v6858;

    // 0x1418e7b14: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6541;

    // 0x1418e7b18: sub r12, rdx
    r12 = v6866;

    // 0x1418e7b25: add rax, r12
    rax = t183;

    // 0x1418e7b28: add rsi, qword ptr [rbp - 0x108]
    rsi = t184;

    // 0x1418e7b2f: add rsi, rcx
    rsi = v6894;

    // 0x1418e7b32: add rsi, r10
    rsi = v6902;

    // 0x1418e7b35: add rsi, rdx
    rsi = v6910;

    // 0x1418e7b42: add rcx, rsi
    rcx = t185;

    // 0x1418e7b53: add rcx, rax
    rcx = v6928;

    // 0x1418e7b5a: mov r12, qword ptr [rbp - 0x78]
    r12 = v3012;

    // 0x1418e7b5e: mov rax, r12
    rax = v6979;

    // 0x1418e7b61: mov r9, qword ptr [rbp - 0x90]
    r9 = v2897;

    // 0x1418e7b68: sub rax, r9
    rax = t186;

    // 0x1418e7b6b: mov r13, qword ptr [rbp - 0x68]
    r13 = v5467;

    // 0x1418e7b6f: imul r13, rax
    r13 = t187;

    // 0x1418e7b78: mov r10, qword ptr [rbp - 0x48]
    r10 = v3064;

    // 0x1418e7b7c: mov esi, r10d
    rsi = t188;

    // 0x1418e7b7f: and esi, ebx
    rsi = t189;

    // 0x1418e7b87: mov ecx, r10d
    rcx = t190;

    // 0x1418e7b8a: and ecx, r8d
    rcx = t191;

    // 0x1418e7b8d: add ecx, ecx
    rcx = t192;

    // 0x1418e7b8f: add r8d, r10d
    r8 = t193;

    // 0x1418e7b92: and r8d, ebx
    r8 = t194;

    // 0x1418e7b95: neg ecx
    rcx = t195;

    // 0x1418e7b97: lea r14d, [r10 + rcx]
    r14 = t196;

    // 0x1418e7b9b: add r14d, 0x9196c7
    r14 = t197;

    // 0x1418e7ba2: and r14d, ebx
    r14 = t198;

    // 0x1418e7ba5: mov rcx, r10
    rcx = v7001;

    // 0x1418e7ba8: shr rcx, 0x19
    rcx = t199;

    // 0x1418e7bac: mov edx, ecx
    rdx = t200;

    // 0x1418e7bae: and edx, ebx
    rdx = t201;

    // 0x1418e7bb0: mov rdi, r10
    rdi = v7001;

    // 0x1418e7bb3: mov r11, r10
    r11 = v7001;

    // 0x1418e7bb6: shr rdi, 0x18
    rdi = t202;

    // 0x1418e7bba: and edi, 0x134e3ea
    rdi = t203;

    // 0x1418e7bc6: seta r10b
    r10 = t204;

    // 0x1418e7bcd: adc ecx, 0x19a71f5
    rcx = t205;

    // 0x1418e7bd3: mov esi, ecx
    rsi = t205;

    // 0x1418e7bd5: sub esi, edi
    rsi = t206;

    // 0x1418e7bd7: sub esi, r10d
    rsi = t207;

    // 0x1418e7bda: mov r8d, esi
    r8 = t207;

    // 0x1418e7bdd: shl rsi, 0x19
    rsi = t208;

    // 0x1418e7be1: or r14, rsi
    r14 = t209;

    // 0x1418e7be4: and r8d, ebx
    r8 = t210;

    // 0x1418e7be7: mov rsi, r11
    rsi = v7104;

    // 0x1418e7bea: shr rsi, 0x32
    rsi = t211;

    // 0x1418e7bee: shr r11, 0x31
    r11 = t212;

    // 0x1418e7bf2: and r11d, 0x3af9
    r11 = t213;

    // 0x1418e7bf9: and ecx, ebx
    rcx = t214;

    // 0x1418e7bfb: or edi, r10d
    rdi = t215;

    // 0x1418e7bfe: neg edi
    rdi = t216;

    // 0x1418e7c09: sete r15b
    r15 = t217;

    // 0x1418e7c0d: and r15d, r10d
    r15 = t218;

    // 0x1418e7c15: seta dil
    rdi = t219;

    // 0x1418e7c19: or edi, r15d
    rdi = t220;

    // 0x1418e7c1c: add edi, r11d
    rdi = t221;

    // 0x1418e7c21: adc si, 0
    rsi = t222;

    // 0x1418e7c25: sub esi, edi
    rsi = t223;

    // 0x1418e7c27: add esi, 0x3d7c
    rsi = t224;

    // 0x1418e7c2d: shl rsi, 0x32
    rsi = t225;

    // 0x1418e7c3b: and r14, rcx
    r14 = t226;

    // 0x1418e7c3e: mov rcx, r13
    rcx = v6995;

    // 0x1418e7c41: lea rdx, [r9 + r13]
    rdx = t227;

    // 0x1418e7c45: sub r14, rdx
    r14 = t228;

    // 0x1418e7c48: add r14, rsi
    r14 = t229;

    // 0x1418e7c4b: imul r14, qword ptr [rbp - 0x60]
    r14 = v7368;

    // 0x1418e7c50: add rcx, r14
    rcx = t230;

    // 0x1418e7c53: sub rax, rcx
    rax = t231;

    // 0x1418e7c60: imul rsi, r12
    rsi = t232;

    // 0x1418e7c64: mov r9, rax
    r9 = v7388;

    // 0x1418e7c67: mov r15, qword ptr [rbp - 0xc8]
    r15 = v5807;

    // 0x1418e7c6e: imul r9, r15
    r9 = t233;

    // 0x1418e7c72: mov r10, qword ptr [rbp - 0x88]
    r10 = v2805;

    // 0x1418e7c82: mov r8, qword ptr [rbp - 0x58]
    r8 = v4458;

    // 0x1418e7c86: mov rdi, r8
    rdi = v7429;

    // 0x1418e7c8c: sub rdi, rdx
    rdi = t234;

    // 0x1418e7c8f: sub rdi, r14
    rdi = t235;

    // 0x1418e7c92: sub rdi, r9
    rdi = t236;

    // 0x1418e7c95: mov r12, qword ptr [rbp - 0x40]
    r12 = v6264;

    // 0x1418e7c9d: sub rsi, rdx
    rsi = t237;

    // 0x1418e7ca0: sub rsi, r14
    rsi = t238;

    // 0x1418e7ca3: sub rsi, r9
    rsi = t239;

    // 0x1418e7ca6: sub rsi, rdi
    rsi = v7486;

    // 0x1418e7cb2: mov r10, r8
    r10 = v7429;

    // 0x1418e7cb8: sub r10, rdx
    r10 = t240;

    // 0x1418e7cbb: sub r10, r14
    r10 = t241;

    // 0x1418e7cbe: sub r10, r9
    r10 = t242;

    // 0x1418e7cc1: sub r10, rdi
    r10 = v7544;

    // 0x1418e7cc4: add rdi, r9
    rdi = v7406;

    // 0x1418e7cc7: add r14, rdx
    r14 = t243;

    // 0x1418e7cca: sub rax, rdi
    rax = t244;

    // 0x1418e7ccd: add r14, rdi
    r14 = t245;

    // 0x1418e7cd0: mov r13, qword ptr [rbp - 0x38]
    r13 = v6319;

    // 0x1418e7cd8: sub r10, rsi
    r10 = v7552;

    // 0x1418e7cdb: sub rax, rsi
    rax = v7576;

    // 0x1418e7cde: add r14, rsi
    r14 = v7584;

    // 0x1418e7ce6: sub rax, r10
    rax = v7606;

    // 0x1418e7ce9: add r14, r10
    r14 = v7614;

    // 0x1418e7cf1: add r14, rax
    r14 = v7634;

    // 0x1418e7cf8: mov r8, qword ptr [rbp - 0x98]
    r8 = v3105;

    // 0x1418e7cff: mov rcx, r8
    rcx = v7665;

    // 0x1418e7d10: mov rax, rcx
    rax = v7669;

    // 0x1418e7d16: mov rsi, rax
    rsi = v7680;

    // 0x1418e7d19: mov rdi, rdx
    rdi = v7681;

    // 0x1418e7d3e: add rax, rsi
    rax = v7685;

    // 0x1418e7d6a: mov rcx, rax
    rcx = v7717;

    // 0x1418e7d75: mov r9, rax
    r9 = v7717;

    // 0x1418e7da8: mov r8, rax
    r8 = v7717;

    // 0x1418e7e1a: mov rax, r14
    rax = v8092;

    // 0x1418e7e1d: or rax, qword ptr [rbp - 0xf8]
    rax = v2854;

    // 0x1418e7e24: or rax, r15
    rax = v7404;

    // 0x1418e7e2b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3025;

    // 0x1418e7e2f: sub rdx, rdi
    rdx = t246;

    // 0x1418e7e32: mov rcx, rdx
    rcx = v8128;

    // 0x1418e7e35: imul rcx, rax
    rcx = t247;

    // 0x1418e7e39: add rdi, rcx
    rdi = t248;

    // 0x1418e7e3c: mov r10, qword ptr [rbp - 0x30]
    r10 = v3051;

    // 0x1418e7e40: sub r10, rdi
    r10 = t249;

    // 0x1418e7e47: add rcx, r10
    rcx = v8138;

    // 0x1418e7e4a: sub rdx, rcx
    rdx = t250;

    // 0x1418e7e5c: lea rax, [rdi + r10]
    rax = v8142;

    // 0x1418e7e60: add rax, r13
    rax = v8206;

    // 0x1418e7e6f: mov rax, qword ptr [rbp - 0x48]
    rax = v3064;

    // 0x1418e7e73: mov ecx, eax
    rcx = t251;

    // 0x1418e7e75: and ecx, edx
    rcx = t252;

    // 0x1418e7e77: add ecx, ecx
    rcx = t253;

    // 0x1418e7e79: lea r8d, [rax + rdx]
    r8 = t254;

    // 0x1418e7e82: and r8d, ebx
    r8 = t255;

    // 0x1418e7e85: neg ecx
    rcx = t256;

    // 0x1418e7e87: add ecx, eax
    rcx = t257;

    // 0x1418e7e89: add ecx, 0xdf44dc9
    rcx = t258;

    // 0x1418e7e8f: and ecx, ebx
    rcx = t259;

    // 0x1418e7e91: mov r12, rax
    r12 = v8229;

    // 0x1418e7e94: shr r12, 0x1d
    r12 = t260;

    // 0x1418e7e98: mov rsi, rax
    rsi = v8229;

    // 0x1418e7e9b: shr rsi, 0x1c
    rsi = t261;

    // 0x1418e7e9f: and esi, 0x11c4274c
    rsi = t262;

    // 0x1418e7eab: setb r11b
    r11 = t263;

    // 0x1418e7eb4: seta dl
    rdx = t264;

    // 0x1418e7eb7: add r12d, r11d
    r12 = t265;

    // 0x1418e7ec0: lea r15d, [r12 + r9]
    r15 = t266;

    // 0x1418e7ec4: mov r8d, r15d
    r8 = t266;

    // 0x1418e7ec7: sub r15d, esi
    r15 = t267;

    // 0x1418e7eca: sub r15d, edx
    r15 = t268;

    // 0x1418e7ecd: mov r13d, r15d
    r13 = t268;

    // 0x1418e7ed0: shl r15, 0x1d
    r15 = t269;

    // 0x1418e7ed4: or rcx, r15
    rcx = t270;

    // 0x1418e7ed7: and r8d, ebx
    r8 = t271;

    // 0x1418e7eda: and r13d, ebx
    r13 = t272;

    // 0x1418e7edd: mov r15, rax
    r15 = v8229;

    // 0x1418e7ee0: shr r15, 0x3a
    r15 = t273;

    // 0x1418e7ee4: shr rax, 0x39
    rax = t274;

    // 0x1418e7ee8: and al, 0x1b
    rax = t275;

    // 0x1418e7ef1: sete r12b
    r12 = t276;

    // 0x1418e7ef5: and r11b, r12b
    r11 = t277;

    // 0x1418e7efb: setb r9b
    r9 = t278;

    // 0x1418e7eff: or r9b, r11b
    r9 = t279;

    // 0x1418e7f05: seta r8b
    r8 = t280;

    // 0x1418e7f09: or esi, edx
    rsi = t281;

    // 0x1418e7f0b: neg esi
    rsi = t282;

    // 0x1418e7f13: sete sil
    rsi = t283;

    // 0x1418e7f17: and dl, sil
    rdx = t284;

    // 0x1418e7f1a: or dl, r8b
    rdx = t285;

    // 0x1418e7f1d: add dl, al
    rdx = t286;

    // 0x1418e7f1f: add r9b, r15b
    r9 = t287;

    // 0x1418e7f22: sub r9b, dl
    r9 = t288;

    // 0x1418e7f25: add r9b, 0x2d
    r9 = t289;

    // 0x1418e7f29: movzx edx, r9b
    rdx = t290;

    // 0x1418e7f2d: shl rdx, 0x3a
    rdx = t291;

    // 0x1418e7f3b: and rcx, rax
    rcx = t292;

    // 0x1418e7f3e: or rcx, rdx
    rcx = t293;

    // 0x1418e7f41: mov r8, qword ptr [rbp - 0x10]
    r8 = v6938;

    // 0x1418e7f45: mov rdx, r14
    rdx = v8092;

    // 0x1418e7f48: or rdx, r8
    rdx = v8590;

    // 0x1418e7f4f: or rdx, qword ptr [rbp - 0x100]
    rdx = v2824;

    // 0x1418e7f56: mov rax, qword ptr [rbp - 0x30]
    rax = v3051;

    // 0x1418e7f5a: sub rax, rcx
    rax = t294;

    // 0x1418e7f5d: imul rax, rdx
    rax = v8621;

    // 0x1418e7f61: add rax, rcx
    rax = t295;

    // 0x1418e7f68: sub rcx, rdi
    rcx = t296;

    // 0x1418e7f6b: sub rcx, r10
    rcx = v8652;

    // 0x1418e7f6e: mov rsi, qword ptr [rbp - 0x110]
    rsi = v8191;

    // 0x1418e7f75: sub rcx, rsi
    rcx = v8660;

    // 0x1418e7f78: mov rax, qword ptr [rbp - 0x50]
    rax = v8172;

    // 0x1418e7f7c: sub rax, rsi
    rax = v8678;

    // 0x1418e7f7f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6528;

    // 0x1418e7f87: mov rsi, qword ptr [rbp - 0x118]
    rsi = v8208;

    // 0x1418e7f8e: add rsi, rcx
    rsi = v8694;

    // 0x1418e7f91: sub rax, rcx
    rax = v8680;

    // 0x1418e7f98: add rax, rsi
    rax = v8696;

    // 0x1418e7f9f: mov rax, qword ptr [rbp - 0x80]
    rax = v3038;

    // 0x1418e7fa3: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3077;

    // 0x1418e7fc1: imul r15, rdx
    r15 = v8757;

    // 0x1418e7fcc: mov rdx, qword ptr [rbp - 0x120]
    rdx = v6225;

    // 0x1418e7fda: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2946;

    // 0x1418e7fe1: or rcx, rdi
    rcx = v8786;

    // 0x1418e7feb: mov rax, r8
    rax = v8590;

    // 0x1418e7fee: or rax, rcx
    rax = v8788;

    // 0x1418e8000: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4393;

    // 0x1418e800b: or rdx, rax
    rdx = v8808;

    // 0x1418e801c: imul rax, rdx
    rax = v8857;

    // 0x1418e802d: imul rcx, rsi
    rcx = v8737;

    // 0x1418e8035: mov r10, qword ptr [rbp - 0x58]
    r10 = v4458;

    // 0x1418e8043: mov rcx, r10
    rcx = v8888;

    // 0x1418e806e: mov rdi, qword ptr [rbp - 0x148]
    rdi = v4827;

    // 0x1418e8075: mov r8, qword ptr [rbp - 0x140]
    r8 = v4989;

    // 0x1418e809d: mov rdi, r10
    rdi = v8888;

    // 0x1418e80f2: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3092;

    // 0x1418e80f9: sub r11, rdx
    r11 = t297;

    // 0x1418e80fc: add r11, rcx
    r11 = t298;

    // 0x1418e8104: add rdx, r11
    rdx = v9170;

    // 0x1418e811f: sub rax, rdx
    rax = t299;

    // 0x1418e812c: add rsi, rax
    rsi = t300;

    // 0x1418e812f: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3118;

    // 0x1418e8136: mov eax, edx
    rax = t301;

    // 0x1418e8138: or eax, r10d
    rax = t302;

    // 0x1418e813b: lea r12d, [r10 + rdx]
    r12 = t303;

    // 0x1418e813f: mov edi, r12d
    rdi = t303;

    // 0x1418e8142: sub r12d, eax
    r12 = t304;

    // 0x1418e814a: mov ecx, edx
    rcx = t305;

    // 0x1418e8151: and ecx, ebx
    rcx = t306;

    // 0x1418e8153: and edi, ebx
    rdi = t307;

    // 0x1418e8155: and r12d, ebx
    r12 = t308;

    // 0x1418e8158: mov rax, rdx
    rax = v9238;

    // 0x1418e815b: mov r14, rdx
    r14 = v9238;

    // 0x1418e815e: shr rax, 0x1d
    rax = t309;

    // 0x1418e8162: mov r9d, eax
    r9 = t310;

    // 0x1418e8165: and r9d, ebx
    r9 = t311;

    // 0x1418e8168: mov r13, r10
    r13 = v8888;

    // 0x1418e816f: lea r8d, [rax + r13]
    r8 = t312;

    // 0x1418e8173: or eax, r13d
    rax = t313;

    // 0x1418e817a: seta dl
    rdx = t314;

    // 0x1418e8182: seta cl
    rcx = t315;

    // 0x1418e8185: add r8d, edx
    r8 = t316;

    // 0x1418e8188: mov edi, r8d
    rdi = t316;

    // 0x1418e818b: and edi, ebx
    rdi = t317;

    // 0x1418e818d: sub r8d, eax
    r8 = t318;

    // 0x1418e8190: sub r8d, ecx
    r8 = t319;

    // 0x1418e8193: and ebx, r8d
    rbx = t320;

    // 0x1418e8196: shl r8, 0x1d
    r8 = t321;

    // 0x1418e819a: or r12, r8
    r12 = t322;

    // 0x1418e81a1: mov r8, r14
    r8 = v9300;

    // 0x1418e81a4: shr r8, 0x3a
    r8 = t323;

    // 0x1418e81ab: or r14b, r8b
    r14 = t324;

    // 0x1418e81b1: seta r9b
    r9 = t325;

    // 0x1418e81b5: add r13d, edx
    r13 = t326;

    // 0x1418e81bf: sete r13b
    r13 = t327;

    // 0x1418e81c3: and dl, r13b
    rdx = t328;

    // 0x1418e81c6: or dl, r9b
    rdx = t329;

    // 0x1418e81cb: mov r9, qword ptr [rbp - 0x188]
    r9 = v2673;

    // 0x1418e81d2: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6960;

    // 0x1418e81d9: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7646;

    // 0x1418e81e1: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8716;

    // 0x1418e81ed: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8633;

    // 0x1418e81f5: seta dil
    rdi = t330;

    // 0x1418e81f9: mov rbx, qword ptr [rbp - 0x80]
    rbx = v8873;

    // 0x1418e8204: mov r15, r9
    r15 = v9508;

    // 0x1418e8207: add eax, ecx
    rax = t331;

    // 0x1418e8209: neg eax
    rax = t332;

    // 0x1418e8210: sete al
    rax = t333;

    // 0x1418e8213: add r10b, r8b
    r10 = t334;

    // 0x1418e8216: add r10b, dl
    r10 = t335;

    // 0x1418e8219: and cl, al
    rcx = t336;

    // 0x1418e821b: or cl, dil
    rcx = t337;

    // 0x1418e821e: add cl, r14b
    rcx = t338;

    // 0x1418e8221: sub r10b, cl
    r10 = t339;

    // 0x1418e822e: and r12, rax
    r12 = t340;

    // 0x1418e8231: movzx eax, r10b
    rax = t341;

    // 0x1418e8235: shl rax, 0x3a
    rax = t342;

    // 0x1418e8239: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v9192;

    // 0x1418e8240: sub r12, rcx
    r12 = t343;

    // 0x1418e8243: add r12, rax
    r12 = t344;

    // 0x1418e8246: lea rax, [rcx + rsi]
    rax = v9683;

    // 0x1418e824a: sub r12, rsi
    r12 = v9693;

    // 0x1418e824d: add rsi, r11
    rsi = v9188;

    // 0x1418e8250: mov r13, qword ptr [rbp - 0x28]
    r13 = v6528;

    // 0x1418e8258: add rax, r12
    rax = v9701;

    // 0x1418e825b: add rsi, r12
    rsi = v9721;

    // 0x1418e8261: mov r12, qword ptr [rbp - 0x10]
    r12 = v6938;

    // 0x1418e8269: add rsi, rax
    rsi = v9725;

    // 0x1418e8273: mov rax, qword ptr [rbp - 0x170]
    rax = v4198;

    // 0x1418e827e: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4172;

    // 0x1418e8285: or rcx, rax
    rcx = v9783;

    // 0x1418e8295: mov rax, qword ptr [rbp - 0x168]
    rax = v4276;

    // 0x1418e82a0: or rcx, rax
    rcx = v9794;

    // 0x1418e82a3: mov rax, qword ptr [rbp - 0x98]
    rax = v3105;

    // 0x1418e82ad: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v8788;

    // 0x1418e82b4: mov r8, qword ptr [rbp - 0x48]
    r8 = v8594;

    // 0x1418e82b8: or rdi, r8
    rdi = v9827;

    // 0x1418e82bb: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6319;

    // 0x1418e82bf: or rdi, rbx
    rdi = v9831;

    // 0x1418e82c2: imul rax, rdi
    rax = v9819;

    // 0x1418e82da: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3132;

    // 0x1418e82e1: imul rax, rdx
    rax = t345;

    // 0x1418e82ef: imul rcx, rdx
    rcx = t346;

    // 0x1418e82f3: add rcx, qword ptr [rbp - 0xe0]
    rcx = t347;

    // 0x1418e82fa: imul rcx, qword ptr [rbp - 0x20]
    rcx = v9884;

    // 0x1418e82ff: add rcx, rax
    rcx = t348;

    // 0x1418e8321: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2854;

    // 0x1418e8328: or rsi, r13
    rsi = v9719;

    // 0x1418e832b: mov r14, qword ptr [rbp - 0x40]
    r14 = v6264;

    // 0x1418e832f: or rsi, r14
    rsi = v9941;

    // 0x1418e8332: mov r11, qword ptr [rbp - 0xc8]
    r11 = v5807;

    // 0x1418e8339: or rsi, r11
    rsi = v9950;

    // 0x1418e833c: or rsi, r8
    rsi = v9952;

    // 0x1418e833f: mov rax, qword ptr [rbp - 0xd0]
    rax = v3145;

    // 0x1418e8346: sub rax, rcx
    rax = t349;

    // 0x1418e8353: add rax, rdx
    rax = t350;

    // 0x1418e8356: or rsi, rbx
    rsi = v9959;

    // 0x1418e8359: imul rsi, rax
    rsi = t351;

    // 0x1418e836a: add rsi, rax
    rsi = t352;

    // 0x1418e8374: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2897;

    // 0x1418e837b: mov r8, qword ptr [rbp - 0x180]
    r8 = v3197;

    // 0x1418e8382: sub rsi, r8
    rsi = v10026;

    // 0x1418e8385: imul rsi, rdi
    rsi = v10030;

    // 0x1418e8389: add rsi, r8
    rsi = v10038;

    // 0x1418e838c: mov r8, rsi
    r8 = v10042;

    // 0x1418e838f: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v3171;

    // 0x1418e83a7: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v3158;

    // 0x1418e83c8: mov r8, qword ptr [rbp - 0x100]
    r8 = v2824;

    // 0x1418e83d3: mov edi, dword ptr [rbp - 0xbc]
    rdi = t353;

    // 0x1418e83d9: and dil, byte ptr [rbp - 1]
    rdi = t354;

    // 0x1418e83dd: and dil, byte ptr [rbp - 0xa0]
    rdi = t355;

    // 0x1418e83e8: mov r10, qword ptr [rbp - 0x138]
    r10 = v6580;

    // 0x1418e83f9: or r10, rdi
    r10 = v10142;

    // 0x1418e8400: imul r10, rsi
    r10 = v10076;

    // 0x1418e8420: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v3184;

    // 0x1418e8427: sub r9, rcx
    r9 = t356;

    // 0x1418e842a: lea rsi, [r9 + rdx]
    rsi = t357;

    // 0x1418e842e: imul rsi, qword ptr [rbp - 0x78]
    rsi = t358;

    // 0x1418e8433: mov rdi, qword ptr [rbp - 0x150]
    rdi = v4636;

    // 0x1418e843d: sub rdi, rsi
    rdi = t359;

    // 0x1418e8440: add rdi, rdx
    rdi = t360;

    // 0x1418e8443: mov rcx, rdi
    rcx = v10236;

    // 0x1418e8446: mov r10, rdi
    r10 = v10236;

    // 0x1418e844d: sub r9, rsi
    r9 = t361;

    // 0x1418e8450: sub r9, rcx
    r9 = v10252;

    // 0x1418e8453: add r9, rdx
    r9 = t362;

    // 0x1418e8456: add rsi, rax
    rsi = t363;

    // 0x1418e8459: sub r10, rcx
    r10 = v10246;

    // 0x1418e845c: add rsi, rcx
    rsi = v10276;

    // 0x1418e8469: mov r8, qword ptr [rbp - 0x60]
    r8 = v5665;

    // 0x1418e846d: imul rax, r8
    rax = v10300;

    // 0x1418e847b: imul r8, rcx
    r8 = v10308;

    // 0x1418e848c: imul rcx, r11
    rcx = t364;

    // 0x1418e8490: sub r8, rcx
    r8 = t365;

    // 0x1418e849d: add rdx, r8
    rdx = t366;

    // 0x1418e84a4: sub r8, rdx
    r8 = v10328;

    // 0x1418e84b1: add rdi, r8
    rdi = t367;

    // 0x1418e84b4: mov r11, r8
    r11 = v10350;

    // 0x1418e84b7: mov r8, rbx
    r8 = v9838;

    // 0x1418e84c2: sub r10, r8
    r10 = v10284;

    // 0x1418e84c5: sub r9, r8
    r9 = v10268;

    // 0x1418e84c8: add rsi, r8
    rsi = v10292;

    // 0x1418e84cf: sub r9, r10
    r9 = v10388;

    // 0x1418e84d2: add rsi, r10
    rsi = v10396;

    // 0x1418e84d5: mov r8, r12
    r8 = v9749;

    // 0x1418e84dc: add rsi, r9
    rsi = v10416;

    // 0x1418e84fe: or r8, r13
    r8 = v9719;

    // 0x1418e8501: sub r11, rdi
    r11 = v10368;

    // 0x1418e850e: add rsi, r11
    rsi = t368;

    // 0x1418e851c: add rax, rcx
    rax = t369;

    // 0x1418e851f: add rax, rdx
    rax = v10507;

    // 0x1418e8522: add rax, rdi
    rax = v10515;

    // 0x1418e8525: add rax, rsi
    rax = v10523;

    // 0x1418e8532: add rcx, rax
    rcx = t370;

    // 0x1418e8535: add rcx, qword ptr [rbp - 0x18]
    rcx = t371;

    // 0x1418e8539: mov r12, r15
    r12 = v9588;

    // 0x1418e8543: pop rbp
    rbp = v2057;

    // 0x14048bc3e: mov rsp, r12
    rsp = v10557;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9523;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9536;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8769;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9560;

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
    r9 = v9755;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9851;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9896;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10007;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10050;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10430;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v10641;

    // 0x14001603c: mov rax, rcx
    rax = v10585;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v10585;

    // 0x140016056: imul r10, r9
    r10 = t372;

    // 0x14001605a: mov rbx, r10
    rbx = v10729;

    // 0x14001605d: shr rbx, 0x20
    rbx = t373;

    // 0x140016061: mov rcx, r10
    rcx = v10729;

    // 0x140016064: shr rcx, 0x3c
    rcx = t374;

    // 0x140016068: shr rbx, cl
    rbx = t375;

    // 0x14001606b: xor rbx, r10
    rbx = t376;

    // 0x14001606e: imul rbx, r9
    rbx = t377;

    // 0x140016072: xor rbx, rax
    rbx = t378;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t379;

    // 0x140016099: xor rdi, rax
    rdi = t380;

    // 0x14001609c: xor rdi, rcx
    rdi = t381;

    // 0x14001609f: imul rbx, rdx
    rbx = t382;

    // 0x1400160aa: sub rax, rbx
    rax = t383;

    // 0x1400160ad: mov rcx, rdi
    rcx = v10804;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t384;
    *(uint8_t*)0x7fff001fee4e = t385;
    *(uint8_t*)0x7fff001fee4d = t386;
    *(uint8_t*)0x7fff001fee4c = t387;
    *(uint8_t*)0x7fff001fee4b = t388;
    *(uint8_t*)0x7fff001fee4a = t389;
    *(uint8_t*)0x7fff001fee49 = t390;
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
    *(uint8_t*)0x7fff001fee77 = t391;
    *(uint8_t*)0x7fff001fee76 = t392;
    *(uint8_t*)0x7fff001fee75 = t393;
    *(uint8_t*)0x7fff001fee74 = t394;
    *(uint8_t*)0x7fff001fee73 = t395;
    *(uint8_t*)0x7fff001fee72 = t396;
    *(uint8_t*)0x7fff001fee71 = t397;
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
    *(uint8_t*)0x7fff001fee97 = t398;
    *(uint8_t*)0x7fff001fee96 = t399;
    *(uint8_t*)0x7fff001fee95 = t400;
    *(uint8_t*)0x7fff001fee94 = t401;
    *(uint8_t*)0x7fff001fee93 = t402;
    *(uint8_t*)0x7fff001fee92 = t403;
    *(uint8_t*)0x7fff001fee91 = t404;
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
    *(uint8_t*)0x7fff001feecf = t405;
    *(uint8_t*)0x7fff001feece = t406;
    *(uint8_t*)0x7fff001feecd = t407;
    *(uint8_t*)0x7fff001feecc = t408;
    *(uint8_t*)0x7fff001feecb = t409;
    *(uint8_t*)0x7fff001feeca = t410;
    *(uint8_t*)0x7fff001feec9 = t411;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t412;
    *(uint8_t*)0x7fff001fee26 = t413;
    *(uint8_t*)0x7fff001fee25 = t414;
    *(uint8_t*)0x7fff001fee24 = t415;
    *(uint8_t*)0x7fff001fee23 = t416;
    *(uint8_t*)0x7fff001fee22 = t417;
    *(uint8_t*)0x7fff001fee21 = t418;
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
    *(uint8_t*)0x7fff001fef2f = t419;
    *(uint8_t*)0x7fff001fef2e = t420;
    *(uint8_t*)0x7fff001fef2d = t421;
    *(uint8_t*)0x7fff001fef2c = t422;
    *(uint8_t*)0x7fff001fef2b = t423;
    *(uint8_t*)0x7fff001fef2a = t424;
    *(uint8_t*)0x7fff001fef29 = t425;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t426;
    *(uint8_t*)0x7fff001fef3e = t427;
    *(uint8_t*)0x7fff001fef3d = t428;
    *(uint8_t*)0x7fff001fef3c = t429;
    *(uint8_t*)0x7fff001fef3b = t430;
    *(uint8_t*)0x7fff001fef3a = t431;
    *(uint8_t*)0x7fff001fef39 = t432;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t433;
    *(uint8_t*)0x7fff001fef46 = t434;
    *(uint8_t*)0x7fff001fef45 = t435;
    *(uint8_t*)0x7fff001fef44 = t436;
    *(uint8_t*)0x7fff001fef43 = t437;
    *(uint8_t*)0x7fff001fef42 = t438;
    *(uint8_t*)0x7fff001fef41 = t439;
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
    *(uint8_t*)0x7fff001fef67 = t440;
    *(uint8_t*)0x7fff001fef66 = t441;
    *(uint8_t*)0x7fff001fef65 = t442;
    *(uint8_t*)0x7fff001fef64 = t443;
    *(uint8_t*)0x7fff001fef63 = t444;
    *(uint8_t*)0x7fff001fef62 = t445;
    *(uint8_t*)0x7fff001fef61 = t446;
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
    *(uint8_t*)0x7fff001fef97 = t447;
    *(uint8_t*)0x7fff001fef96 = t448;
    *(uint8_t*)0x7fff001fef95 = t449;
    *(uint8_t*)0x7fff001fef94 = t450;
    *(uint8_t*)0x7fff001fef93 = t451;
    *(uint8_t*)0x7fff001fef92 = t452;
    *(uint8_t*)0x7fff001fef91 = t453;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t454;
    *(uint8_t*)0x7fff001fef9e = t455;
    *(uint8_t*)0x7fff001fef9d = t456;
    *(uint8_t*)0x7fff001fef9c = t457;
    *(uint8_t*)0x7fff001fef9b = t458;
    *(uint8_t*)0x7fff001fef9a = t459;
    *(uint8_t*)0x7fff001fef99 = t460;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t461;
    *(uint8_t*)0x7fff001fefb6 = t462;
    *(uint8_t*)0x7fff001fefb5 = t463;
    *(uint8_t*)0x7fff001fefb4 = t464;
    *(uint8_t*)0x7fff001fefb3 = t465;
    *(uint8_t*)0x7fff001fefb2 = t466;
    *(uint8_t*)0x7fff001fefb1 = t467;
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

    // 0x1403ea662: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414fc382: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414fc393: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1418e6e01: push rbp
    *(uint8_t*)0x7fff001fee37 = t440;
    *(uint8_t*)0x7fff001fee36 = t441;
    *(uint8_t*)0x7fff001fee35 = t442;
    *(uint8_t*)0x7fff001fee34 = t443;
    *(uint8_t*)0x7fff001fee33 = t444;
    *(uint8_t*)0x7fff001fee32 = t445;
    *(uint8_t*)0x7fff001fee31 = t446;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1418e6e10: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x6c;
    *(uint8_t*)0x7fff001fed2e = 0x8b;
    *(uint8_t*)0x7fff001fed2d = 0x36;
    *(uint8_t*)0x7fff001fed2c = 0x46;
    *(uint8_t*)0x7fff001fed2b = 0xf2;
    *(uint8_t*)0x7fff001fed2a = 0x8;
    *(uint8_t*)0x7fff001fed29 = 0xe0;
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x1418e6e2b: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7cc0e9ac0d4e3ca7;

    // 0x1418e6e31: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2824;

    // 0x1418e6e44: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe964ae974f1ec3;

    // 0x1418e6e4a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v2854;

    // 0x1418e6e5d: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe964ae974f1ec4;

    // 0x1418e6e63: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2884;

    // 0x1418e6e7b: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa94745371f11c3f4;

    // 0x1418e6e81: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2916;

    // 0x1418e6e91: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa94745371f11c3f3;

    // 0x1418e6e97: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v2946;

    // 0x1418e6eaa: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7cc0e9ac0d4e3ca8;

    // 0x1418e6ebe: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t468;
    *(uint8_t*)0x7fff001feda6 = t469;
    *(uint8_t*)0x7fff001feda5 = t470;
    *(uint8_t*)0x7fff001feda4 = t471;
    *(uint8_t*)0x7fff001feda3 = t472;
    *(uint8_t*)0x7fff001feda2 = t473;
    *(uint8_t*)0x7fff001feda1 = t474;
    *(uint64_t*)0x7fff001feda0 = v2897;

    // 0x1418e6ed1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t475;
    *(uint8_t*)0x7fff001fedbe = t476;
    *(uint8_t*)0x7fff001fedbd = t477;
    *(uint8_t*)0x7fff001fedbc = t478;
    *(uint8_t*)0x7fff001fedbb = t479;
    *(uint8_t*)0x7fff001fedba = t480;
    *(uint8_t*)0x7fff001fedb9 = t481;
    *(uint64_t*)0x7fff001fedb8 = v3012;

    // 0x1418e6eda: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t482;
    *(uint8_t*)0x7fff001fede6 = t483;
    *(uint8_t*)0x7fff001fede5 = t484;
    *(uint8_t*)0x7fff001fede4 = t485;
    *(uint8_t*)0x7fff001fede3 = t486;
    *(uint8_t*)0x7fff001fede2 = t487;
    *(uint8_t*)0x7fff001fede1 = t488;
    *(uint64_t*)0x7fff001fede0 = v3025;

    // 0x1418e6ee3: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3038;

    // 0x1418e6eec: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t489;
    *(uint8_t*)0x7fff001fee06 = t490;
    *(uint8_t*)0x7fff001fee05 = t491;
    *(uint8_t*)0x7fff001fee04 = t492;
    *(uint8_t*)0x7fff001fee03 = t493;
    *(uint8_t*)0x7fff001fee02 = t494;
    *(uint8_t*)0x7fff001fee01 = t495;
    *(uint64_t*)0x7fff001fee00 = v3051;

    // 0x1418e6ef8: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t496;
    *(uint8_t*)0x7fff001fedee = t497;
    *(uint8_t*)0x7fff001feded = t498;
    *(uint8_t*)0x7fff001fedec = t499;
    *(uint8_t*)0x7fff001fedeb = t500;
    *(uint8_t*)0x7fff001fedea = t501;
    *(uint8_t*)0x7fff001fede9 = t502;
    *(uint64_t*)0x7fff001fede8 = v3064;

    // 0x1418e6f0c: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3079;

    // 0x1418e6f1b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t503;
    *(uint8_t*)0x7fff001fed7e = t504;
    *(uint8_t*)0x7fff001fed7d = t505;
    *(uint8_t*)0x7fff001fed7c = t506;
    *(uint8_t*)0x7fff001fed7b = t507;
    *(uint8_t*)0x7fff001fed7a = t508;
    *(uint8_t*)0x7fff001fed79 = t509;
    *(uint64_t*)0x7fff001fed78 = v3092;

    // 0x1418e6f2a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3105;

    // 0x1418e6f39: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t510;
    *(uint8_t*)0x7fff001fed56 = t511;
    *(uint8_t*)0x7fff001fed55 = t512;
    *(uint8_t*)0x7fff001fed54 = t513;
    *(uint8_t*)0x7fff001fed53 = t514;
    *(uint8_t*)0x7fff001fed52 = t515;
    *(uint8_t*)0x7fff001fed51 = t516;
    *(uint64_t*)0x7fff001fed50 = v3118;

    // 0x1418e6f40: mov eax, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t517;

    // 0x1418e6f48: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t518;
    *(uint8_t*)0x7fff001fec9e = t519;
    *(uint8_t*)0x7fff001fec9d = t520;
    *(uint8_t*)0x7fff001fec9c = t521;
    *(uint8_t*)0x7fff001fec9b = t444;
    *(uint8_t*)0x7fff001fec9a = t445;
    *(uint8_t*)0x7fff001fec99 = t446;
    *(uint64_t*)0x7fff001fec98 = v3132;

    // 0x1418e6f57: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t522;
    *(uint8_t*)0x7fff001fed66 = t523;
    *(uint8_t*)0x7fff001fed65 = t524;
    *(uint8_t*)0x7fff001fed64 = t525;
    *(uint8_t*)0x7fff001fed63 = t526;
    *(uint8_t*)0x7fff001fed62 = t527;
    *(uint8_t*)0x7fff001fed61 = t528;
    *(uint64_t*)0x7fff001fed60 = v3145;

    // 0x1418e6f66: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3158;

    // 0x1418e6f75: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3171;

    // 0x1418e6f84: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t529;
    *(uint8_t*)0x7fff001fec86 = t530;
    *(uint8_t*)0x7fff001fec85 = t531;
    *(uint8_t*)0x7fff001fec84 = t532;
    *(uint8_t*)0x7fff001fec83 = t533;
    *(uint8_t*)0x7fff001fec82 = t534;
    *(uint8_t*)0x7fff001fec81 = t535;
    *(uint64_t*)0x7fff001fec80 = v3184;

    // 0x1418e6f9c: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0xf4;
    *(uint8_t*)0x7fff001fecde = 0x8f;
    *(uint8_t*)0x7fff001fecdd = 0xfb;
    *(uint8_t*)0x7fff001fecdc = 0x81;
    *(uint8_t*)0x7fff001fecdb = 0x95;
    *(uint8_t*)0x7fff001fecda = 0xbd;
    *(uint8_t*)0x7fff001fecd9 = 0x65;
    *(uint64_t*)0x7fff001fecd8 = v3201;

    // 0x1418e6fb0: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v3077;

    // 0x1418e6fba: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x9f;
    *(uint8_t*)0x7fff001fecd6 = 0x15;
    *(uint8_t*)0x7fff001fecd5 = 0x57;
    *(uint8_t*)0x7fff001fecd4 = 0x2e;
    *(uint8_t*)0x7fff001fecd3 = 0xce;
    *(uint8_t*)0x7fff001fecd2 = 0x41;
    *(uint8_t*)0x7fff001fecd1 = 0xfb;
    *(uint64_t*)0x7fff001fecd0 = v3240;

    // 0x1418e7005: mov qword ptr [rdx + r11], r8
    *(uint8_t*)0x7fff001fec67 = t522;
    *(uint8_t*)0x7fff001fec66 = t523;
    *(uint8_t*)0x7fff001fec65 = t524;
    *(uint8_t*)0x7fff001fec64 = t525;
    *(uint8_t*)0x7fff001fec63 = t526;
    *(uint8_t*)0x7fff001fec62 = t527;
    *(uint8_t*)0x7fff001fec61 = t528;
    *(uint64_t*)0x7fff001fec60 = v3145;

    // 0x1418e7039: mov dword ptr [rdx + r11], ecx
    *(uint32_t*)0x7fff001fec60 = 0xb221c3fc;

    // 0x1418e7077: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2976;

    // 0x1418e7082: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3469;

    // 0x1418e708a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3484;

    // 0x1418e709b: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x61;
    *(uint8_t*)0x7fff001feca6 = 0xc;
    *(uint8_t*)0x7fff001feca5 = 0x50;
    *(uint8_t*)0x7fff001feca4 = 0x60;
    *(uint8_t*)0x7fff001feca3 = 0xe6;
    *(uint8_t*)0x7fff001feca2 = 0xbd;
    *(uint8_t*)0x7fff001feca1 = 0xfe;
    *(uint64_t*)0x7fff001feca0 = v3501;

    // 0x1418e70b1: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xa0;
    *(uint8_t*)0x7fff001fed46 = 0x13;
    *(uint8_t*)0x7fff001fed45 = 0xc0;
    *(uint8_t*)0x7fff001fed44 = 0xb0;
    *(uint8_t*)0x7fff001fed43 = 0x32;
    *(uint8_t*)0x7fff001fed42 = 0x22;
    *(uint8_t*)0x7fff001fed41 = 0x3e;
    *(uint64_t*)0x7fff001fed40 = v3528;

    // 0x1418e70bc: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xff;
    *(uint8_t*)0x7fff001fed4e = 0xff;
    *(uint8_t*)0x7fff001fed4d = 0xff;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0xff;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xff;
    *(uint64_t*)0x7fff001fed48 = v3547;

    // 0x1418e70d0: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3568;

    // 0x1418e70d4: mov qword ptr [rbp - 0x188], r12
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xee;
    *(uint64_t*)0x7fff001feca8 = v2673;

    // 0x1418e70e5: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3599;

    // 0x1418e723a: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3197;

    // 0x1418e7244: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x1;

    // 0x1418e7253: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418e7265: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418e7278: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4172;

    // 0x1418e727f: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x2;

    // 0x1418e7284: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4198;

    // 0x1418e728f: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418e729a: mov qword ptr [rdx + r11], rcx
    *(uint8_t*)0x7fff001fec67 = t536;
    *(uint8_t*)0x7fff001fec66 = t537;
    *(uint8_t*)0x7fff001fec65 = t538;
    *(uint8_t*)0x7fff001fec64 = t539;
    *(uint8_t*)0x7fff001fec63 = t540;
    *(uint8_t*)0x7fff001fec62 = t541;
    *(uint8_t*)0x7fff001fec61 = t542;
    *(uint64_t*)0x7fff001fec60 = v4234;

    // 0x1418e72b5: movups xmmword ptr [rcx + r11], xmm0
    *(uint8_t*)0x7fff001fec6f = 0xff;
    *(uint8_t*)0x7fff001fec6e = 0xff;
    *(uint8_t*)0x7fff001fec6d = 0xff;
    *(uint8_t*)0x7fff001fec6c = 0xff;
    *(uint8_t*)0x7fff001fec6b = 0xff;
    *(uint8_t*)0x7fff001fec6a = 0xff;
    *(uint8_t*)0x7fff001fec69 = 0xff;
    *(uint8_t*)0x7fff001fec68 = 0xff;
    *(uint8_t*)0x7fff001fec67 = 0xa0;
    *(uint8_t*)0x7fff001fec66 = 0x13;
    *(uint8_t*)0x7fff001fec65 = 0xc0;
    *(uint8_t*)0x7fff001fec64 = 0xb0;
    *(uint8_t*)0x7fff001fec63 = 0x32;
    *(uint8_t*)0x7fff001fec62 = 0x22;
    *(uint8_t*)0x7fff001fec61 = 0x3e;
    *(uint128_t*)0x7fff001fec60 = 0xffffffffffffffffa013c0b032223e34;

    // 0x1418e72be: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4276;

    // 0x1418e7346: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xa0;
    *(uint8_t*)0x7fff001fedde = 0x13;
    *(uint8_t*)0x7fff001feddd = 0xc0;
    *(uint8_t*)0x7fff001feddc = 0xb0;
    *(uint8_t*)0x7fff001feddb = 0x32;
    *(uint8_t*)0x7fff001fedda = 0x22;
    *(uint8_t*)0x7fff001fedd9 = 0x3e;
    *(uint64_t*)0x7fff001fedd8 = v4458;

    // 0x1418e739d: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v4393;

    // 0x1418e73d6: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0xa0;
    *(uint8_t*)0x7fff001fece6 = 0x13;
    *(uint8_t*)0x7fff001fece5 = 0xc0;
    *(uint8_t*)0x7fff001fece4 = 0xb0;
    *(uint8_t*)0x7fff001fece3 = 0x32;
    *(uint8_t*)0x7fff001fece2 = 0x22;
    *(uint8_t*)0x7fff001fece1 = 0x3e;
    *(uint64_t*)0x7fff001fece0 = v4636;

    // 0x1418e7487: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0xc3;
    *(uint8_t*)0x7fff001fecee = 0x4f;
    *(uint8_t*)0x7fff001feced = 0x40;
    *(uint8_t*)0x7fff001fecec = 0x50;
    *(uint8_t*)0x7fff001feceb = 0xa6;
    *(uint8_t*)0x7fff001fecea = 0xdd;
    *(uint8_t*)0x7fff001fece9 = 0x7a;
    *(uint64_t*)0x7fff001fece8 = v4827;

    // 0x1418e7509: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x1;
    *(uint8_t*)0x7fff001fecf1 = 0x60;
    *(uint64_t*)0x7fff001fecf0 = v4989;

    // 0x1418e7540: mov ecx, esi
    *(bytes<0>*)<sym> = t543;

    // 0x1418e756f: mov ecx, esi
    *(bytes<0>*)<sym> = t544;

    // 0x1418e75ae: mov ecx, esi
    *(bytes<0>*)<sym> = t545;

    // 0x1418e75f0: mov ecx, esi
    *(bytes<0>*)<sym> = t546;

    // 0x1418e7639: mov ecx, esi
    *(bytes<0>*)<sym> = t547;

    // 0x1418e7654: cmp r10, rax
    *(bytes<0>*)<sym> = t548;

    // 0x1418e7690: mov ecx, esi
    *(bytes<0>*)<sym> = t549;

    // 0x1418e7695: and r9d, r11d
    *(bytes<0>*)<sym> = t550;

    // 0x1418e7698: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t551;
    *(uint8_t*)0x7fff001fedce = t552;
    *(uint8_t*)0x7fff001fedcd = t553;
    *(uint8_t*)0x7fff001fedcc = t554;
    *(uint8_t*)0x7fff001fedcb = t555;
    *(uint8_t*)0x7fff001fedca = t556;
    *(uint8_t*)0x7fff001fedc9 = t557;
    *(uint64_t*)0x7fff001fedc8 = v5467;

    // 0x1418e76c9: mov ecx, esi
    *(bytes<0>*)<sym> = t558;

    // 0x1418e770b: mov ecx, esi
    *(bytes<0>*)<sym> = t559;

    // 0x1418e773f: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5665;

    // 0x1418e7787: mov ecx, esi
    *(bytes<0>*)<sym> = t560;

    // 0x1418e77a6: cmp r14, rax
    *(bytes<0>*)<sym> = t561;

    // 0x1418e77b1: movzx eax, sil
    *(bytes<0>*)<sym> = t562;
    *(bytes<0>*)<sym> = t563;

    // 0x1418e77b5: and ecx, eax
    *(bytes<0>*)<sym> = t564;

    // 0x1418e77ba: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t565;
    *(uint8_t*)0x7fff001fed6e = t566;
    *(uint8_t*)0x7fff001fed6d = t567;
    *(uint8_t*)0x7fff001fed6c = t568;
    *(uint8_t*)0x7fff001fed6b = t569;
    *(uint8_t*)0x7fff001fed6a = t570;
    *(uint8_t*)0x7fff001fed69 = t571;
    *(uint64_t*)0x7fff001fed68 = v5807;

    // 0x1418e77e4: mov ecx, esi
    *(bytes<0>*)<sym> = t572;

    // 0x1418e7836: mov ecx, r9d
    *(bytes<0>*)<sym> = t573;

    // 0x1418e7865: mov ecx, r9d
    *(bytes<0>*)<sym> = t573;

    // 0x1418e7868: mov ebx, r9d
    *(bytes<0>*)<sym> = t573;

    // 0x1418e789f: mov ecx, r9d
    *(bytes<0>*)<sym> = t573;

    // 0x1418e78ba: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0xbb;
    *(uint8_t*)0x7fff001fed06 = 0x56;
    *(uint8_t*)0x7fff001fed05 = 0xd;
    *(uint8_t*)0x7fff001fed04 = 0xb;
    *(uint8_t*)0x7fff001fed03 = 0xd3;
    *(uint8_t*)0x7fff001fed02 = 0x81;
    *(uint8_t*)0x7fff001fed01 = 0x12;
    *(uint64_t*)0x7fff001fed00 = v6103;

    // 0x1418e7900: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xf5;
    *(uint8_t*)0x7fff001fed0e = 0x12;
    *(uint8_t*)0x7fff001fed0d = 0x74;
    *(uint8_t*)0x7fff001fed0c = 0xcb;
    *(uint8_t*)0x7fff001fed0b = 0x9f;
    *(uint8_t*)0x7fff001fed0a = 0xab;
    *(uint8_t*)0x7fff001fed09 = 0x25;
    *(uint64_t*)0x7fff001fed08 = v6187;

    // 0x1418e791e: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x84;
    *(uint8_t*)0x7fff001fed16 = 0x41;
    *(uint8_t*)0x7fff001fed15 = 0xfe;
    *(uint8_t*)0x7fff001fed14 = 0x19;
    *(uint8_t*)0x7fff001fed13 = 0x65;
    *(uint8_t*)0x7fff001fed12 = 0xda;
    *(uint8_t*)0x7fff001fed11 = 0x6f;
    *(uint64_t*)0x7fff001fed10 = v6225;

    // 0x1418e793e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6264;

    // 0x1418e7946: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v6277;

    // 0x1418e795e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6319;

    // 0x1418e79ac: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x51;
    *(uint8_t*)0x7fff001fedae = 0x7f;
    *(uint8_t*)0x7fff001fedad = 0x61;
    *(uint8_t*)0x7fff001fedac = 0x2a;
    *(uint8_t*)0x7fff001fedab = 0xc4;
    *(uint8_t*)0x7fff001fedaa = 0x51;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x1418e79bf: mov ecx, edx
    *(bytes<0>*)<sym> = t574;

    // 0x1418e79ed: mov ecx, edx
    *(bytes<0>*)<sym> = t575;

    // 0x1418e7a0d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6528;

    // 0x1418e7a15: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v6541;

    // 0x1418e7a28: cmp r12, rcx
    *(bytes<0>*)<sym> = t576;

    // 0x1418e7a31: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6580;

    // 0x1418e7a5e: mov ecx, edx
    *(bytes<0>*)<sym> = t577;

    // 0x1418e7a77: cmp r15, rcx
    *(bytes<0>*)<sym> = t578;

    // 0x1418e7a7d: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t579;
    *(uint8_t*)0x7fff001fee2f = t579;

    // 0x1418e7aa6: mov ecx, edx
    *(bytes<0>*)<sym> = t580;

    // 0x1418e7ab2: mov r11d, r12d
    *(bytes<0>*)<sym> = t581;

    // 0x1418e7aca: cmp r15, rcx
    *(bytes<0>*)<sym> = t582;

    // 0x1418e7ad0: mov ebx, edx
    *(bytes<0>*)<sym> = t583;

    // 0x1418e7ad2: mov dword ptr [rbp - 0xbc], edx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = t584;
    *(uint32_t*)0x7fff001fed74 = t583;

    // 0x1418e7af8: mov ecx, edx
    *(bytes<0>*)<sym> = t585;

    // 0x1418e7b4b: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6938;

    // 0x1418e7b56: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t586;
    *(uint8_t*)0x7fff001fee1e = t587;
    *(uint8_t*)0x7fff001fee1d = t588;
    *(uint8_t*)0x7fff001fee1c = t589;
    *(uint8_t*)0x7fff001fee1b = t590;
    *(uint8_t*)0x7fff001fee1a = t591;
    *(uint8_t*)0x7fff001fee19 = t592;
    *(uint64_t*)0x7fff001fee18 = v6960;

    // 0x1418e7b7c: mov esi, r10d
    *(bytes<0>*)<sym> = t593;

    // 0x1418e7b7f: and esi, ebx
    *(bytes<0>*)<sym> = t594;

    // 0x1418e7b87: mov ecx, r10d
    *(bytes<0>*)<sym> = t593;

    // 0x1418e7b8a: and ecx, r8d
    *(bytes<0>*)<sym> = t595;

    // 0x1418e7b8d: add ecx, ecx
    *(bytes<0>*)<sym> = t596;

    // 0x1418e7b8f: add r8d, r10d
    *(bytes<0>*)<sym> = t597;

    // 0x1418e7b92: and r8d, ebx
    *(bytes<0>*)<sym> = t598;

    // 0x1418e7b95: neg ecx
    *(bytes<0>*)<sym> = t599;

    // 0x1418e7b97: lea r14d, [r10 + rcx]
    *(bytes<0>*)<sym> = t600;

    // 0x1418e7b9b: add r14d, 0x9196c7
    *(bytes<0>*)<sym> = t601;

    // 0x1418e7ba2: and r14d, ebx
    *(bytes<0>*)<sym> = t602;

    // 0x1418e7bac: mov edx, ecx
    *(bytes<0>*)<sym> = t603;

    // 0x1418e7bae: and edx, ebx
    *(bytes<0>*)<sym> = t604;

    // 0x1418e7bba: and edi, 0x134e3ea
    *(bytes<0>*)<sym> = t605;

    // 0x1418e7bc3: cmp r14d, r8d
    *(bytes<0>*)<sym> = t606;

    // 0x1418e7bca: cmp r8d, esi
    *(bytes<0>*)<sym> = t607;

    // 0x1418e7bcd: adc ecx, 0x19a71f5
    *(bytes<0>*)<sym> = t608;

    // 0x1418e7bd5: sub esi, edi
    *(bytes<0>*)<sym> = t609;

    // 0x1418e7bd7: sub esi, r10d
    *(bytes<0>*)<sym> = t610;

    // 0x1418e7be4: and r8d, ebx
    *(bytes<0>*)<sym> = t611;

    // 0x1418e7bf2: and r11d, 0x3af9
    *(bytes<0>*)<sym> = t612;

    // 0x1418e7bf9: and ecx, ebx
    *(bytes<0>*)<sym> = t613;

    // 0x1418e7bfb: or edi, r10d
    *(bytes<0>*)<sym> = t614;

    // 0x1418e7bfe: neg edi
    *(bytes<0>*)<sym> = t615;

    // 0x1418e7c03: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t616;

    // 0x1418e7c0d: and r15d, r10d
    *(bytes<0>*)<sym> = t617;

    // 0x1418e7c12: cmp r8d, ecx
    *(bytes<0>*)<sym> = t618;

    // 0x1418e7c19: or edi, r15d
    *(bytes<0>*)<sym> = t619;

    // 0x1418e7c1c: add edi, r11d
    *(bytes<0>*)<sym> = t620;

    // 0x1418e7c1f: cmp ecx, edx
    *(bytes<0>*)<sym> = t621;

    // 0x1418e7c25: sub esi, edi
    *(bytes<0>*)<sym> = t622;

    // 0x1418e7c27: add esi, 0x3d7c
    *(bytes<0>*)<sym> = t623;

    // 0x1418e7cf4: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t624;
    *(uint8_t*)0x7fff001fedce = t625;
    *(uint8_t*)0x7fff001fedcd = t626;
    *(uint8_t*)0x7fff001fedcc = t627;
    *(uint8_t*)0x7fff001fedcb = t628;
    *(uint8_t*)0x7fff001fedca = t629;
    *(uint8_t*)0x7fff001fedc9 = t630;
    *(uint64_t*)0x7fff001fedc8 = v7646;

    // 0x1418e7d86: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418e7d8d: cmp r11d, edi
    *(bytes<0>*)<sym> = 0xefe44c;

    // 0x1418e7dc5: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418e7dd4: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418e7de8: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xa25af9;

    // 0x1418e7e0f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8077;

    // 0x1418e7e27: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t631;
    *(uint8_t*)0x7fff001fedbe = t632;
    *(uint8_t*)0x7fff001fedbd = t633;
    *(uint8_t*)0x7fff001fedbc = t634;
    *(uint8_t*)0x7fff001fedbb = t569;
    *(uint8_t*)0x7fff001fedba = t570;
    *(uint8_t*)0x7fff001fedb9 = t571;
    *(uint64_t*)0x7fff001fedb8 = v8108;

    // 0x1418e7e4d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t635;
    *(uint8_t*)0x7fff001fede6 = t636;
    *(uint8_t*)0x7fff001fede5 = t637;
    *(uint8_t*)0x7fff001fede4 = t638;
    *(uint8_t*)0x7fff001fede3 = t639;
    *(uint8_t*)0x7fff001fede2 = t640;
    *(uint8_t*)0x7fff001fede1 = t641;
    *(uint64_t*)0x7fff001fede0 = v8172;

    // 0x1418e7e55: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8191;

    // 0x1418e7e63: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t642;
    *(uint8_t*)0x7fff001fed1e = t643;
    *(uint8_t*)0x7fff001fed1d = t644;
    *(uint8_t*)0x7fff001fed1c = t645;
    *(uint8_t*)0x7fff001fed1b = t646;
    *(uint8_t*)0x7fff001fed1a = t647;
    *(uint8_t*)0x7fff001fed19 = t648;
    *(uint64_t*)0x7fff001fed18 = v8208;

    // 0x1418e7e73: mov ecx, eax
    *(bytes<0>*)<sym> = t649;

    // 0x1418e7e75: and ecx, edx
    *(bytes<0>*)<sym> = t650;

    // 0x1418e7e77: add ecx, ecx
    *(bytes<0>*)<sym> = t651;

    // 0x1418e7e79: lea r8d, [rax + rdx]
    *(bytes<0>*)<sym> = t652;

    // 0x1418e7e82: and r8d, ebx
    *(bytes<0>*)<sym> = t653;

    // 0x1418e7e85: neg ecx
    *(bytes<0>*)<sym> = t654;

    // 0x1418e7e87: add ecx, eax
    *(bytes<0>*)<sym> = t655;

    // 0x1418e7e89: add ecx, 0xdf44dc9
    *(bytes<0>*)<sym> = t656;

    // 0x1418e7e8f: and ecx, ebx
    *(bytes<0>*)<sym> = t657;

    // 0x1418e7e9f: and esi, 0x11c4274c
    *(bytes<0>*)<sym> = t658;

    // 0x1418e7ea8: cmp r8d, edx
    *(bytes<0>*)<sym> = t659;

    // 0x1418e7eb1: cmp ecx, r8d
    *(bytes<0>*)<sym> = t660;

    // 0x1418e7eb7: add r12d, r11d
    *(bytes<0>*)<sym> = t661;

    // 0x1418e7ec0: lea r15d, [r12 + r9]
    *(bytes<0>*)<sym> = t662;

    // 0x1418e7ec7: sub r15d, esi
    *(bytes<0>*)<sym> = t663;

    // 0x1418e7eca: sub r15d, edx
    *(bytes<0>*)<sym> = t664;

    // 0x1418e7ed7: and r8d, ebx
    *(bytes<0>*)<sym> = t665;

    // 0x1418e7eda: and r13d, ebx
    *(bytes<0>*)<sym> = t666;

    // 0x1418e7eea: test r12d, 0x1fffffff
    *(bytes<0>*)<sym> = t667;

    // 0x1418e7ef8: cmp r8d, r9d
    *(bytes<0>*)<sym> = t668;

    // 0x1418e7f02: cmp r13d, r8d
    *(bytes<0>*)<sym> = t669;

    // 0x1418e7f09: or esi, edx
    *(bytes<0>*)<sym> = t670;

    // 0x1418e7f0b: neg esi
    *(bytes<0>*)<sym> = t671;

    // 0x1418e7f0d: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t672;

    // 0x1418e7f29: movzx edx, r9b
    *(bytes<0>*)<sym> = t673;
    *(bytes<0>*)<sym> = t674;

    // 0x1418e7f4b: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8594;

    // 0x1418e7f64: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t675;
    *(uint8_t*)0x7fff001fee06 = t676;
    *(uint8_t*)0x7fff001fee05 = t677;
    *(uint8_t*)0x7fff001fee04 = t678;
    *(uint8_t*)0x7fff001fee03 = t679;
    *(uint8_t*)0x7fff001fee02 = t680;
    *(uint8_t*)0x7fff001fee01 = t681;
    *(uint64_t*)0x7fff001fee00 = v8633;

    // 0x1418e7f9b: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t682;
    *(uint8_t*)0x7fff001fede6 = t683;
    *(uint8_t*)0x7fff001fede5 = t684;
    *(uint8_t*)0x7fff001fede4 = t685;
    *(uint8_t*)0x7fff001fede3 = t686;
    *(uint8_t*)0x7fff001fede2 = t687;
    *(uint8_t*)0x7fff001fede1 = t688;
    *(uint64_t*)0x7fff001fede0 = v8716;

    // 0x1418e7fe4: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8788;

    // 0x1418e800e: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8839;

    // 0x1418e8031: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v8873;

    // 0x1418e8052: cmp edi, eax
    *(bytes<0>*)<sym> = 0xffe23e34;

    // 0x1418e805f: cmp esi, edi
    *(bytes<0>*)<sym> = 0x1;

    // 0x1418e807c: mov qword ptr [rsi + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v8959;

    // 0x1418e80ae: test ebx, 0x3fffff
    *(bytes<0>*)<sym> = 0x2c0c9;

    // 0x1418e80c4: cmp edx, r12d
    *(bytes<0>*)<sym> = 0xffc2c0c9;

    // 0x1418e80cd: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418e8107: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t689;
    *(uint8_t*)0x7fff001fed7e = t690;
    *(uint8_t*)0x7fff001fed7d = t691;
    *(uint8_t*)0x7fff001fed7c = t692;
    *(uint8_t*)0x7fff001fed7b = t693;
    *(uint8_t*)0x7fff001fed7a = t694;
    *(uint8_t*)0x7fff001fed79 = t695;
    *(uint64_t*)0x7fff001fed78 = v9192;

    // 0x1418e8136: mov eax, edx
    *(bytes<0>*)<sym> = t696;

    // 0x1418e8138: or eax, r10d
    *(bytes<0>*)<sym> = t697;

    // 0x1418e813b: lea r12d, [r10 + rdx]
    *(bytes<0>*)<sym> = t698;

    // 0x1418e8142: sub r12d, eax
    *(bytes<0>*)<sym> = t699;

    // 0x1418e814a: mov ecx, edx
    *(bytes<0>*)<sym> = t696;

    // 0x1418e8151: and ecx, ebx
    *(bytes<0>*)<sym> = t700;

    // 0x1418e8153: and edi, ebx
    *(bytes<0>*)<sym> = t701;

    // 0x1418e8155: and r12d, ebx
    *(bytes<0>*)<sym> = t702;

    // 0x1418e8162: mov r9d, eax
    *(bytes<0>*)<sym> = t703;

    // 0x1418e8165: and r9d, ebx
    *(bytes<0>*)<sym> = t704;

    // 0x1418e816f: lea r8d, [rax + r13]
    *(bytes<0>*)<sym> = t705;

    // 0x1418e8173: or eax, r13d
    *(bytes<0>*)<sym> = t706;

    // 0x1418e8178: cmp ecx, edi
    *(bytes<0>*)<sym> = t707;

    // 0x1418e817f: cmp r12d, edi
    *(bytes<0>*)<sym> = t708;

    // 0x1418e8185: add r8d, edx
    *(bytes<0>*)<sym> = t709;

    // 0x1418e818b: and edi, ebx
    *(bytes<0>*)<sym> = t710;

    // 0x1418e818d: sub r8d, eax
    *(bytes<0>*)<sym> = t711;

    // 0x1418e8190: sub r8d, ecx
    *(bytes<0>*)<sym> = t712;

    // 0x1418e8193: and ebx, r8d
    *(bytes<0>*)<sym> = t713;

    // 0x1418e81ae: cmp r9d, edi
    *(bytes<0>*)<sym> = t714;

    // 0x1418e81b5: add r13d, edx
    *(bytes<0>*)<sym> = t715;

    // 0x1418e81b8: test r13d, 0x1fffffff
    *(bytes<0>*)<sym> = t716;

    // 0x1418e81c9: cmp ebx, edi
    *(bytes<0>*)<sym> = t717;

    // 0x1418e81d6: mov qword ptr [r9], rdi
    *(uint8_t*)0x7fff001fee47 = t718;
    *(uint8_t*)0x7fff001fee46 = t719;
    *(uint8_t*)0x7fff001fee45 = t720;
    *(uint8_t*)0x7fff001fee44 = t721;
    *(uint8_t*)0x7fff001fee43 = t722;
    *(uint8_t*)0x7fff001fee42 = t723;
    *(uint8_t*)0x7fff001fee41 = t724;
    *(uint64_t*)0x7fff001fee40 = v9510;

    // 0x1418e81dd: mov qword ptr [r9 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t725;
    *(uint8_t*)0x7fff001fee4e = t726;
    *(uint8_t*)0x7fff001fee4d = t727;
    *(uint8_t*)0x7fff001fee4c = t728;
    *(uint8_t*)0x7fff001fee4b = t729;
    *(uint8_t*)0x7fff001fee4a = t730;
    *(uint8_t*)0x7fff001fee49 = t731;
    *(uint64_t*)0x7fff001fee48 = v9523;

    // 0x1418e81e5: mov qword ptr [r9 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t732;
    *(uint8_t*)0x7fff001fee76 = t733;
    *(uint8_t*)0x7fff001fee75 = t734;
    *(uint8_t*)0x7fff001fee74 = t735;
    *(uint8_t*)0x7fff001fee73 = t736;
    *(uint8_t*)0x7fff001fee72 = t737;
    *(uint8_t*)0x7fff001fee71 = t738;
    *(uint64_t*)0x7fff001fee70 = v9536;

    // 0x1418e81e9: mov qword ptr [r9 + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8769;

    // 0x1418e81f1: mov qword ptr [r9 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t739;
    *(uint8_t*)0x7fff001fee96 = t740;
    *(uint8_t*)0x7fff001fee95 = t741;
    *(uint8_t*)0x7fff001fee94 = t742;
    *(uint8_t*)0x7fff001fee93 = t743;
    *(uint8_t*)0x7fff001fee92 = t744;
    *(uint8_t*)0x7fff001fee91 = t745;
    *(uint64_t*)0x7fff001fee90 = v9560;

    // 0x1418e81fd: mov qword ptr [r9 + 0xa8], rbx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9575;

    // 0x1418e8207: add eax, ecx
    *(bytes<0>*)<sym> = t746;

    // 0x1418e8209: neg eax
    *(bytes<0>*)<sym> = t747;

    // 0x1418e820b: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t748;

    // 0x1418e8231: movzx eax, r10b
    *(bytes<0>*)<sym> = t749;
    *(bytes<0>*)<sym> = t750;

    // 0x1418e826c: mov qword ptr [r9 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t751;
    *(uint8_t*)0x7fff001fef2e = t752;
    *(uint8_t*)0x7fff001fef2d = t753;
    *(uint8_t*)0x7fff001fef2c = t754;
    *(uint8_t*)0x7fff001fef2b = t755;
    *(uint8_t*)0x7fff001fef2a = t756;
    *(uint8_t*)0x7fff001fef29 = t757;
    *(uint64_t*)0x7fff001fef28 = v9755;

    // 0x1418e82c9: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9851;

    // 0x1418e8302: mov qword ptr [r9 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t758;
    *(uint8_t*)0x7fff001fef46 = t759;
    *(uint8_t*)0x7fff001fef45 = t760;
    *(uint8_t*)0x7fff001fef44 = t761;
    *(uint8_t*)0x7fff001fef43 = t762;
    *(uint8_t*)0x7fff001fef42 = t763;
    *(uint8_t*)0x7fff001fef41 = t764;
    *(uint64_t*)0x7fff001fef40 = v9896;

    // 0x1418e836d: mov qword ptr [r9 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t765;
    *(uint8_t*)0x7fff001fef96 = t766;
    *(uint8_t*)0x7fff001fef95 = t767;
    *(uint8_t*)0x7fff001fef94 = t768;
    *(uint8_t*)0x7fff001fef93 = t769;
    *(uint8_t*)0x7fff001fef92 = t770;
    *(uint8_t*)0x7fff001fef91 = t771;
    *(uint64_t*)0x7fff001fef90 = v10007;

    // 0x1418e83c1: mov qword ptr [r15 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t772;
    *(uint8_t*)0x7fff001fef9e = t773;
    *(uint8_t*)0x7fff001fef9d = t774;
    *(uint8_t*)0x7fff001fef9c = t775;
    *(uint8_t*)0x7fff001fef9b = t776;
    *(uint8_t*)0x7fff001fef9a = t777;
    *(uint8_t*)0x7fff001fef99 = t778;
    *(uint64_t*)0x7fff001fef98 = v10050;

    // 0x1418e83d3: mov edi, dword ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = t583;

    // 0x1418e8412: mov qword ptr [r15 + 0x168], r9
    *(uint64_t*)0x7fff001fefa8 = v10172;

    // 0x1418e8419: mov qword ptr [r15 + 0x160], r10
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v10164;

    // 0x1418e84df: mov qword ptr [r15 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t779;
    *(uint8_t*)0x7fff001fefb6 = t780;
    *(uint8_t*)0x7fff001fefb5 = t781;
    *(uint8_t*)0x7fff001fefb4 = t782;
    *(uint8_t*)0x7fff001fefb3 = t783;
    *(uint8_t*)0x7fff001fefb2 = t784;
    *(uint8_t*)0x7fff001fefb1 = t785;
    *(uint64_t*)0x7fff001fefb0 = v10430;

    // 0x1418e84f7: mov qword ptr [r15 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v10451;

    // 0x14048bc41: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xbc;
    *(uint64_t*)0x7fff001fee38 = 0x14048bc46;

    // 0x14048bc4e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xbc;
    *(uint64_t*)0x7fff001feff8 = 0x14048bc52;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t786;
    *(uint8_t*)0x7fff001feff6 = t787;
    *(uint8_t*)0x7fff001feff5 = t788;
    *(uint8_t*)0x7fff001feff4 = t789;
    *(uint8_t*)0x7fff001feff3 = t790;
    *(uint8_t*)0x7fff001feff2 = t791;
    *(uint8_t*)0x7fff001feff1 = t792;
    *(uint64_t*)0x7fff001feff0 = v10597;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t793;
    *(uint8_t*)0x7fff001fefee = t794;
    *(uint8_t*)0x7fff001fefed = t795;
    *(uint8_t*)0x7fff001fefec = t796;
    *(uint8_t*)0x7fff001fefeb = t797;
    *(uint8_t*)0x7fff001fefea = t798;
    *(uint8_t*)0x7fff001fefe9 = t799;
    *(uint64_t*)0x7fff001fefe8 = v10605;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t800;
    *(uint8_t*)0x7fff001fefe6 = t801;
    *(uint8_t*)0x7fff001fefe5 = t802;
    *(uint8_t*)0x7fff001fefe4 = t803;
    *(uint8_t*)0x7fff001fefe3 = t804;
    *(uint8_t*)0x7fff001fefe2 = t805;
    *(uint8_t*)0x7fff001fefe1 = t806;
    *(uint64_t*)0x7fff001fefe0 = v10637;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t807;
    *(uint8_t*)0x7fff001fefde = t808;
    *(uint8_t*)0x7fff001fefdd = t809;
    *(uint8_t*)0x7fff001fefdc = t810;
    *(uint8_t*)0x7fff001fefdb = t811;
    *(uint8_t*)0x7fff001fefda = t812;
    *(uint8_t*)0x7fff001fefd9 = t813;
    *(uint64_t*)0x7fff001fefd8 = v10635;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff067 = t814;
    *(uint8_t*)0x7fff001ff066 = t815;
    *(uint8_t*)0x7fff001ff065 = t816;
    *(uint8_t*)0x7fff001ff064 = t817;
    *(uint8_t*)0x7fff001ff063 = t818;
    *(uint8_t*)0x7fff001ff062 = t819;
    *(uint8_t*)0x7fff001ff061 = t820;
    *(uint64_t*)0x7fff001ff060 = v10591;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0x61973336f44d0067: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t821;
    *(uint8_t*)0x61973336f44d0067 = t821;

    // 0x61973336f44d0069: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t822;
    *(uint8_t*)0x61973336f44d0067 = t822;

    // 0x61973336f44d006b: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t823;
    *(uint8_t*)0x61973336f44d0067 = t823;

    // 0x61973336f44d006d: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t824;
    *(uint8_t*)0x61973336f44d0067 = t824;

    // 0x61973336f44d006f: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t825;
    *(uint8_t*)0x61973336f44d0067 = t825;

    // 0x61973336f44d0071: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t826;
    *(uint8_t*)0x61973336f44d0067 = t826;

    // 0x61973336f44d0073: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t827;
    *(uint8_t*)0x61973336f44d0067 = t827;

    // 0x61973336f44d0075: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t828;
    *(uint8_t*)0x61973336f44d0067 = t828;

    // 0x61973336f44d0077: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t829;
    *(uint8_t*)0x61973336f44d0067 = t829;

    // 0x61973336f44d0079: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t830;
    *(uint8_t*)0x61973336f44d0067 = t830;

    // 0x61973336f44d007b: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t831;
    *(uint8_t*)0x61973336f44d0067 = t831;

    // 0x61973336f44d007d: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t832;
    *(uint8_t*)0x61973336f44d0067 = t832;

    // 0x61973336f44d007f: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t833;
    *(uint8_t*)0x61973336f44d0067 = t833;

    // 0x61973336f44d0081: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t834;
    *(uint8_t*)0x61973336f44d0067 = t834;

    // 0x61973336f44d0083: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t835;
    *(uint8_t*)0x61973336f44d0067 = t835;

    // 0x61973336f44d0085: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t836;
    *(uint8_t*)0x61973336f44d0067 = t836;

    // 0x61973336f44d0087: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t837;
    *(uint8_t*)0x61973336f44d0067 = t837;

    // 0x61973336f44d0089: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t838;
    *(uint8_t*)0x61973336f44d0067 = t838;

    // 0x61973336f44d008b: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t839;
    *(uint8_t*)0x61973336f44d0067 = t839;

    // 0x61973336f44d008d: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t840;
    *(uint8_t*)0x61973336f44d0067 = t840;

    // 0x61973336f44d008f: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t841;
    *(uint8_t*)0x61973336f44d0067 = t841;

    // 0x61973336f44d0091: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t842;
    *(uint8_t*)0x61973336f44d0067 = t842;

    // 0x61973336f44d0093: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t843;
    *(uint8_t*)0x61973336f44d0067 = t843;

    // 0x61973336f44d0095: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t844;
    *(uint8_t*)0x61973336f44d0067 = t844;

    // 0x61973336f44d0097: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t845;
    *(uint8_t*)0x61973336f44d0067 = t845;

    // 0x61973336f44d0099: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t846;
    *(uint8_t*)0x61973336f44d0067 = t846;

    // 0x61973336f44d009b: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t847;
    *(uint8_t*)0x61973336f44d0067 = t847;

    // 0x61973336f44d009d: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t848;
    *(uint8_t*)0x61973336f44d0067 = t848;

    // 0x61973336f44d009f: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t849;
    *(uint8_t*)0x61973336f44d0067 = t849;

    // 0x61973336f44d00a1: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t850;
    *(uint8_t*)0x61973336f44d0067 = t850;

    // 0x61973336f44d00a3: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t851;
    *(uint8_t*)0x61973336f44d0067 = t851;

    // 0x61973336f44d00a5: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t852;
    *(uint8_t*)0x61973336f44d0067 = t852;

    // 0x61973336f44d00a7: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t853;
    *(uint8_t*)0x61973336f44d0067 = t853;

    // 0x61973336f44d00a9: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t854;
    *(uint8_t*)0x61973336f44d0067 = t854;

    // 0x61973336f44d00ab: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t855;
    *(uint8_t*)0x61973336f44d0067 = t855;

    // 0x61973336f44d00ad: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t856;
    *(uint8_t*)0x61973336f44d0067 = t856;

    // 0x61973336f44d00af: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t857;
    *(uint8_t*)0x61973336f44d0067 = t857;

    // 0x61973336f44d00b1: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t858;
    *(uint8_t*)0x61973336f44d0067 = t858;

    // 0x61973336f44d00b3: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t859;
    *(uint8_t*)0x61973336f44d0067 = t859;

    // 0x61973336f44d00b5: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t860;
    *(uint8_t*)0x61973336f44d0067 = t860;

    // 0x61973336f44d00b7: add byte ptr [rax], al
    *(uint8_t*)0x61973336f44d0067 = t861;
    *(uint8_t*)0x61973336f44d0067 = t861;
```
