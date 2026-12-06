# Devirtualized pseudocode — chain driver_14048bc52

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048bc52` |
| seed | `0x9afc73fd7813138e` |
| insns_emulated | `4000` |
| expected_insns | `1485` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x132a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1374 |
| raw mem_writes | 6423 |
| stmts after lifting | 7797 |
| constant-only writes before fold | 6519 |
| constant-only writes after fold  | 6519 |
| byte-stores coalesced | 145 |
| stmts killed by DCE | 5759 |
| CSE duplicate RHS avoided | 28 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x132c
```

## CSE common sub-expressions

```
    t1 = (v2980 - v2897)
    t2 = zext<?>(v3131)
    t3 = (v2978 - v4500)
    t4 = (v4516 - v4500)
    t5 = (v4473 + v4526)
    t6 = (v4542 + v4534)
    t7 = (v4544 + v4552)
    t8 = (v4579 + v4526)
    t9 = (v4622 + v4614)
   t10 = (v5012 ^ v5008)
   t11 = (v5014 * v5008)
   t12 = (v5025 >> 0x3c)
   t13 = (v5051 >> 0x20)
   t14 = zext<?>(v5062)
   t15 = (v5055 >> (zext<64>(extract<7:0>(v5027)) & 0x3f))
   t16 = (v5065 ^ v5021)
   t17 = (v5072 * v5008)
   t18 = (v5085 ^ v5083)
   t19 = (v5087 * v5083)
   t20 = (v5098 >> 0x3c)
   t21 = (v5107 >> 0x20)
   t22 = zext<?>(v5118)
   t23 = (v5111 >> (zext<64>(extract<7:0>(v5100)) & 0x3f))
   t24 = (v5121 ^ v5094)
   t25 = (v5128 * v5083)
   t26 = (v5079 ^ v5135)
   t27 = (v5146 + v5139)
   t28 = (v5158 ^ v5156)
   t29 = (v5160 * v5156)
   t30 = (v5171 >> 0x3c)
   t31 = (v5180 >> 0x20)
   t32 = zext<?>(v5191)
   t33 = (v5184 >> (zext<64>(extract<7:0>(v5173)) & 0x3f))
   t34 = (v5194 ^ v5167)
   t35 = (v5201 * v5156)
   t36 = (v5208 ^ v5135)
   t37 = (v5219 ^ v5212)
   t38 = (v5230 ^ v5228)
   t39 = (v5234 * v5228)
   t40 = (v5245 >> 0x3c)
   t41 = (v5254 >> 0x20)
   t42 = zext<?>(v5265)
   t43 = (v5258 >> (zext<64>(extract<7:0>(v5247)) & 0x3f))
   t44 = (v5268 ^ v5241)
   t45 = (v5275 * v5228)
   t46 = (v5282 ^ v5135)
   t47 = (v5293 ^ v5286)
   t48 = (v5295 | v5221)
   t49 = concat(0x0, ((v5314 == 1) ? 0x1 : 0x0))
   t50 = (v5320 ^ v5318)
   t51 = (v5322 * v5318)
   t52 = (v5333 >> 0x3c)
   t53 = (v5342 >> 0x20)
   t54 = zext<?>(v5353)
   t55 = (v5346 >> (zext<64>(extract<7:0>(v5335)) & 0x3f))
   t56 = (v5356 ^ v5329)
   t57 = (v5363 * v5318)
   t58 = (v5370 ^ v5135)
   t59 = concat(0x0, ((v5396 == 1) ? 0x1 : 0x0))
   t60 = (v5406 ^ v5402)
   t61 = (v5408 * v5402)
   t62 = (v5419 >> 0x3c)
   t63 = (v5445 >> 0x22)
   t64 = zext<?>(v5456)
   t65 = (v5449 >> (zext<64>(extract<7:0>(v5421)) & 0x3f))
   t66 = zext<?>(v5466)
   t67 = (v5459 ^ v5415)
   t68 = (v5485 * v5402)
   t69 = (v5498 ^ v5496)
   t70 = (v5502 * v5496)
   t71 = (v5513 >> 0x3c)
   t72 = (v5522 >> 0x22)
   t73 = zext<?>(v5533)
   t74 = (v5526 >> (zext<64>(extract<7:0>(v5515)) & 0x3f))
   t75 = (v5536 ^ v5509)
   t76 = (v5543 * v5496)
   t77 = (v5550 ^ v5492)
   t78 = (v5561 ^ v5554)
   t79 = (v5572 ^ v5570)
   t80 = (v5576 * v5570)
   t81 = (v5587 >> 0x3c)
   t82 = (v5596 >> 0x22)
   t83 = zext<?>(v5607)
   t84 = (v5600 >> (zext<64>(extract<7:0>(v5589)) & 0x3f))
   t85 = (v5610 ^ v5583)
   t86 = (v5617 * v5570)
   t87 = (v5624 ^ v5492)
   t88 = (v5635 ^ v5628)
   t89 = (v5148 * v5467)
   t90 = (v5683 - v5644)
   t91 = (v5685 + 0x11496)
   t92 = (v5637 | v5563)
   t93 = concat(extract<63:8>(v5563), ((v5710 == 1) ? 0x1 : 0x0))
   t94 = (v5716 ^ v5714)
   t95 = (v5720 * v5714)
   t96 = (v5731 >> 0x3c)
   t97 = (v5740 >> 0x22)
   t98 = zext<?>(v5751)
   t99 = (v5744 >> (zext<64>(extract<7:0>(v5733)) & 0x3f))
  t100 = (v5754 ^ v5727)
  t101 = (v5761 * v5714)
  t102 = (v5768 ^ v5492)
  t103 = concat(0x0, ((v5796 == 1) ? 0x1 : 0x0))
  t104 = (v5826 ^ v5824)
  t105 = (v5828 * v5824)
  t106 = (v5839 >> 0x3c)
  t107 = (v5848 >> 0x22)
  t108 = zext<?>(v5859)
  t109 = (v5852 >> (zext<64>(extract<7:0>(v5841)) & 0x3f))
  t110 = (v5862 ^ v5835)
  t111 = (v5869 * v5824)
  t112 = (v5876 ^ v5492)
  t113 = (v5880 - v5887)
  t114 = (v5903 + v5895)
  t115 = (v6247 - v5917)
  t116 = (v6332 - v6330)
  t117 = (v6354 - v6346)
  t118 = (v6370 ^ v6366)
  t119 = (v6372 * v6366)
  t120 = (v6383 >> 0x3c)
  t121 = (v6420 >> 0x16)
  t122 = zext<?>(v6431)
  t123 = (v6424 >> (zext<64>(extract<7:0>(v6385)) & 0x3f))
  t124 = (v6434 ^ v6379)
  t125 = (v6450 ^ v6448)
  t126 = (v6454 * v6448)
  t127 = (v6465 >> 0x3c)
  t128 = (v6474 >> 0x16)
  t129 = zext<?>(v6485)
  t130 = (v6478 >> (zext<64>(extract<7:0>(v6467)) & 0x3f))
  t131 = (v6441 * v6366)
  t132 = (v6488 ^ v6461)
  t133 = (v6499 * v6448)
  t134 = (v6506 ^ v6495)
  t135 = concat(0x0, ((v6571 == 1) ? 0x1 : 0x0))
  t136 = (v6590 ^ v6588)
  t137 = (v6594 * v6588)
  t138 = (v6605 >> 0x3c)
  t139 = (v6614 >> 0x16)
  t140 = zext<?>(v6625)
  t141 = (v6618 >> (zext<64>(extract<7:0>(v6607)) & 0x3f))
  t142 = (v6628 ^ v6601)
  t143 = (v6635 * v6588)
  t144 = (v6642 ^ v6495)
  t145 = concat(extract<63:8>(v6452), ((v6661 == 1) ? 0x1 : 0x0))
  t146 = (v6671 ^ v6669)
  t147 = (v6675 * v6669)
  t148 = (v6686 >> 0x3c)
  t149 = (v6695 >> 0x16)
  t150 = zext<?>(v6706)
  t151 = (v6699 >> (zext<64>(extract<7:0>(v6688)) & 0x3f))
  t152 = (v6709 ^ v6682)
  t153 = (v6716 * v6669)
  t154 = zext<?>(v6727)
  t155 = concat(extract<63:8>(v6728), (((v6571 == 1) ? 0x1 : 0x0) & ((v6661 == 1) ? 0x1 : 0x0)))
  t156 = concat(extract<63:8>(v6728), 0x0)
  t157 = (v6723 ^ v6495)
  t158 = concat(0x0, ((v6766 == 1) ? 0x1 : 0x0))
  t159 = zext<?>(v6770)
  t160 = (v6673 ^ v6780)
  t161 = (v6782 * v6780)
  t162 = (v6793 >> 0x3c)
  t163 = (v6802 >> 0x16)
  t164 = zext<?>(v6813)
  t165 = (v6806 >> (zext<64>(extract<7:0>(v6795)) & 0x3f))
  t166 = (v6816 ^ v6789)
  t167 = (v6823 * v6780)
  t168 = (v6830 ^ v6495)
  t169 = (v6834 - v5917)
  t170 = (v6877 + v6869)
  t171 = (v5917 + v2792)
  t172 = (v6919 + v6911)
  t173 = (v6974 - v6976)
  t174 = (v6986 * v6978)
  t175 = zext<?>(v6996)
  t176 = zext<?>(v6999)
  t177 = zext<?>(v7009)
  t178 = zext<?>(v7012)
  t179 = zext<?>(v7020)
  t180 = zext<?>(v7029)
  t181 = zext<?>(v7038)
  t182 = zext<?>(v7046)
  t183 = zext<?>(v7055)
  t184 = zext<?>(v7058)
  t185 = zext<?>(v7067)
  t186 = (v7075 >> 0x19)
  t187 = zext<?>(v7084)
  t188 = zext<?>(v7087)
  t189 = (v7095 >> 0x18)
  t190 = zext<?>(v7106)
  t191 = concat(0x0, (((~(v7123) & ~(v7127)) == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v7139)
  t193 = zext<?>(v7150)
  t194 = zext<?>(v7159)
  t195 = (v7160 << 0x19)
  t196 = (v7068 | v7170)
  t197 = zext<?>(v7184)
  t198 = (v7192 >> 0x32)
  t199 = (v7097 >> 0x31)
  t200 = zext<?>(v7208)
  t201 = zext<?>(v7216)
  t202 = zext<?>(v7224)
  t203 = zext<?>(v7232)
  t204 = concat(0x0, ((v7253 == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v7257)
  t206 = concat(0x0, (((~(v7274) & ~(v7278)) == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v7282)
  t208 = zext<?>(v7290)
  t209 = concat(extract<63:16>(v7194), (extract<15:0>(v7194) + zext<?>(v7301)))
  t210 = zext<?>(v7315)
  t211 = zext<?>(v7324)
  t212 = (v7325 << 0x32)
  t213 = (v7177 & v7340)
  t214 = (v6976 + v6988)
  t215 = (v7342 - v7351)
  t216 = (v7353 + v7333)
  t217 = (v6978 - v7373)
  t218 = (v7389 * v6972)
  t219 = (v7426 - v7351)
  t220 = (v7391 - v7351)
  t221 = (v7514 - v7351)
  t222 = (v8119 - v8063)
  t223 = (v8063 + v8131)
  t224 = (v8143 - v8135)
  t225 = (v8121 - v8157)
  t226 = zext<?>(v8224)
  t227 = zext<?>(v8227)
  t228 = zext<?>(v8235)
  t229 = zext<?>(v8244)
  t230 = zext<?>(v8249)
  t231 = zext<?>(v8257)
  t232 = zext<?>(v8266)
  t233 = zext<?>(v8275)
  t234 = zext<?>(v8284)
  t235 = (v8292 >> 0x1d)
  t236 = (v8301 >> 0x1c)
  t237 = zext<?>(v8310)
  t238 = concat(0x0, ((v8327 == 1) ? 0x1 : 0x0))
  t239 = concat(0x0, (((~(v8344) & ~(v8348)) == 1) ? 0x1 : 0x0))
  t240 = zext<?>(v8352)
  t241 = zext<?>(v8363)
  t242 = zext<?>(v8368)
  t243 = zext<?>(v8377)
  t244 = (v8378 << 0x1d)
  t245 = (v8285 | v8388)
  t246 = zext<?>(v8402)
  t247 = zext<?>(v8410)
  t248 = (v8418 >> 0x3a)
  t249 = (v8222 >> 0x39)
  t250 = concat(extract<63:8>(v8427), (extract<7:0>(v8427) & 0x1b))
  t251 = concat(extract<63:8>(v8353), ((v8446 == 1) ? 0x1 : 0x0))
  t252 = concat(0x0, (((v8327 == 1) ? 0x1 : 0x0) & ((v8446 == 1) ? 0x1 : 0x0)))
  t253 = concat(0x18e213, ((v8459 == 1) ? 0x1 : 0x0))
  t254 = concat(0x18e213, (((v8459 == 1) ? 0x1 : 0x0) | (((v8327 == 1) ? 0x1 : 0x0) & ((v8446 == 1) ? 0x1 : 0x0))))
  t255 = concat(extract<63:8>(v8403), (((~(v8476) & ~(v8480)) == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v8484)
  t257 = zext<?>(v8492)
  t258 = concat(extract<63:8>(v8493), ((v8506 == 1) ? 0x1 : 0x0))
  t259 = concat(0x0, ((((~(v8344) & ~(v8348)) == 1) ? 0x1 : 0x0) & ((v8506 == 1) ? 0x1 : 0x0)))
  t260 = concat(0x0, (((((~(v8344) & ~(v8348)) == 1) ? 0x1 : 0x0) & ((v8506 == 1) ? 0x1 : 0x0)) | (((~(v8476) & ~(v8480)) == 1) ? 0x1 : 0x0)))
  t261 = concat(0x0, ((((((~(v8344) & ~(v8348)) == 1) ? 0x1 : 0x0) & ((v8506 == 1) ? 0x1 : 0x0)) | (((~(v8476) & ~(v8480)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8427) & 0x1b)))
  t262 = concat(0x18e213, ((((v8459 == 1) ? 0x1 : 0x0) | (((v8327 == 1) ? 0x1 : 0x0) & ((v8446 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8420)))
  t263 = concat(0x18e213, (((((v8459 == 1) ? 0x1 : 0x0) | (((v8327 == 1) ? 0x1 : 0x0) & ((v8446 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8420)) - ((((((~(v8344) & ~(v8348)) == 1) ? 0x1 : 0x0) & ((v8506 == 1) ? 0x1 : 0x0)) | (((~(v8476) & ~(v8480)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8427) & 0x1b))))
  t264 = concat(0x18e213, ((((((v8459 == 1) ? 0x1 : 0x0) | (((v8327 == 1) ? 0x1 : 0x0) & ((v8446 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8420)) - ((((((~(v8344) & ~(v8348)) == 1) ? 0x1 : 0x0) & ((v8506 == 1) ? 0x1 : 0x0)) | (((~(v8476) & ~(v8480)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8427) & 0x1b))) + 0x2d))
  t265 = zext<?>(v8557)
  t266 = (v8558 << 0x3a)
  t267 = (v8395 & v8567)
  t268 = (v8569 | v8560)
  t269 = (v8612 - v8576)
  t270 = (v8622 + v8576)
  t271 = (v8576 - v8135)
  t272 = (v9156 - v9163)
  t273 = (v9165 + v9147)
  t274 = (v9206 - v9185)
  t275 = (v9221 + v9213)
  t276 = zext<?>(v9233)
  t277 = zext<?>(v9236)
  t278 = zext<?>(v9244)
  t279 = zext<?>(v9249)
  t280 = zext<?>(v9262)
  t281 = zext<?>(v9267)
  t282 = zext<?>(v9275)
  t283 = zext<?>(v9283)
  t284 = (v9291 >> 0x1d)
  t285 = zext<?>(v9302)
  t286 = zext<?>(v9305)
  t287 = zext<?>(v9322)
  t288 = zext<?>(v9325)
  t289 = concat(0x0, (((~(v9342) & ~(v9346)) == 1) ? 0x1 : 0x0))
  t290 = concat(0x0, (((~(v9359) & ~(v9363)) == 1) ? 0x1 : 0x0))
  t291 = zext<?>(v9367)
  t292 = zext<?>(v9378)
  t293 = zext<?>(v9386)
  t294 = zext<?>(v9395)
  t295 = zext<?>(v9404)
  t296 = (v9396 << 0x1d)
  t297 = (v9284 | v9412)
  t298 = (v9433 >> 0x3a)
  t299 = concat(0x0, (0x2e | extract<7:0>(v9435)))
  t300 = concat(extract<63:8>(v9306), (((~(v9453) & ~(v9457)) == 1) ? 0x1 : 0x0))
  t301 = zext<?>(v9461)
  t302 = concat(extract<63:8>(v9462), ((v9475 == 1) ? 0x1 : 0x0))
  t303 = concat(0x0, ((((~(v9342) & ~(v9346)) == 1) ? 0x1 : 0x0) & ((v9475 == 1) ? 0x1 : 0x0)))
  t304 = concat(0x0, (((((~(v9342) & ~(v9346)) == 1) ? 0x1 : 0x0) & ((v9475 == 1) ? 0x1 : 0x0)) | (((~(v9453) & ~(v9457)) == 1) ? 0x1 : 0x0)))
  t305 = concat(extract<63:8>(v9553), (((~(v9495) & ~(v9499)) == 1) ? 0x1 : 0x0))
  t306 = zext<?>(v9583)
  t307 = zext<?>(v9592)
  t308 = concat(extract<63:8>(v9593), ((v9606 == 1) ? 0x1 : 0x0))
  t309 = concat(0x0, (0x2e + extract<7:0>(v9435)))
  t310 = concat(0x0, ((0x2e + extract<7:0>(v9435)) + (((((~(v9342) & ~(v9346)) == 1) ? 0x1 : 0x0) & ((v9475 == 1) ? 0x1 : 0x0)) | (((~(v9453) & ~(v9457)) == 1) ? 0x1 : 0x0))))
  t311 = concat(0x0, ((((~(v9359) & ~(v9363)) == 1) ? 0x1 : 0x0) & ((v9606 == 1) ? 0x1 : 0x0)))
  t312 = concat(0x0, (((((~(v9359) & ~(v9363)) == 1) ? 0x1 : 0x0) & ((v9606 == 1) ? 0x1 : 0x0)) | (((~(v9495) & ~(v9499)) == 1) ? 0x1 : 0x0)))
  t313 = concat(0x0, ((((((~(v9359) & ~(v9363)) == 1) ? 0x1 : 0x0) & ((v9606 == 1) ? 0x1 : 0x0)) | (((~(v9495) & ~(v9499)) == 1) ? 0x1 : 0x0)) + (0x2e | extract<7:0>(v9435))))
  t314 = concat(0x0, (((0x2e + extract<7:0>(v9435)) + (((((~(v9342) & ~(v9346)) == 1) ? 0x1 : 0x0) & ((v9475 == 1) ? 0x1 : 0x0)) | (((~(v9453) & ~(v9457)) == 1) ? 0x1 : 0x0))) - ((((((~(v9359) & ~(v9363)) == 1) ? 0x1 : 0x0) & ((v9606 == 1) ? 0x1 : 0x0)) | (((~(v9495) & ~(v9499)) == 1) ? 0x1 : 0x0)) + (0x2e | extract<7:0>(v9435)))))
  t315 = (v9419 & v9656)
  t316 = zext<?>(v9666)
  t317 = (v9667 << 0x3a)
  t318 = (v9658 - v9676)
  t319 = (v9678 + v9669)
  t320 = (v9863 * v9865)
  t321 = (v9871 * v9865)
  t322 = (v9873 + v3118)
  t323 = (v9885 + v9867)
  t324 = (v9959 - v9917)
  t325 = (v9961 + v9969)
  t326 = (v9986 + v9992)
  t327 = zext<?>(v10105)
  t328 = concat(extract<63:8>(v10106), (((v6766 == 1) ? 0x1 : 0x0) & ((v6661 == 1) ? 0x1 : 0x0)))
  t329 = concat(extract<63:8>(v10106), 0x0)
  t330 = (v10195 - v9917)
  t331 = (v10197 + v9969)
  t332 = (v10213 - v10207)
  t333 = (v10221 + v9969)
  t334 = (v10197 - v10207)
  t335 = (v10253 + v9969)
  t336 = (v10207 + v9992)
  t337 = (v10534 + v6953)
  t338 = extract<63:56>(v2048)
  t339 = extract<55:48>(v2048)
  t340 = extract<47:40>(v2048)
  t341 = extract<39:32>(v2048)
  t342 = extract<31:24>(v2048)
  t343 = extract<23:16>(v2048)
  t344 = extract<15:8>(v2048)
  t345 = extract<63:56>(v2050)
  t346 = extract<55:48>(v2050)
  t347 = extract<47:40>(v2050)
  t348 = extract<39:32>(v2050)
  t349 = extract<31:24>(v2050)
  t350 = extract<23:16>(v2050)
  t351 = extract<15:8>(v2050)
  t352 = extract<63:56>(v2054)
  t353 = extract<55:48>(v2054)
  t354 = extract<47:40>(v2054)
  t355 = extract<39:32>(v2054)
  t356 = extract<31:24>(v2054)
  t357 = extract<23:16>(v2054)
  t358 = extract<15:8>(v2054)
  t359 = extract<63:56>(v2058)
  t360 = extract<55:48>(v2058)
  t361 = extract<47:40>(v2058)
  t362 = extract<39:32>(v2058)
  t363 = extract<31:24>(v2058)
  t364 = extract<23:16>(v2058)
  t365 = extract<15:8>(v2058)
  t366 = extract<63:56>(v2056)
  t367 = extract<55:48>(v2056)
  t368 = extract<47:40>(v2056)
  t369 = extract<39:32>(v2056)
  t370 = extract<31:24>(v2056)
  t371 = extract<23:16>(v2056)
  t372 = extract<15:8>(v2056)
  t373 = extract<63:56>(v2051)
  t374 = extract<55:48>(v2051)
  t375 = extract<47:40>(v2051)
  t376 = extract<39:32>(v2051)
  t377 = extract<31:24>(v2051)
  t378 = extract<23:16>(v2051)
  t379 = extract<15:8>(v2051)
  t380 = extract<63:56>(v2053)
  t381 = extract<55:48>(v2053)
  t382 = extract<47:40>(v2053)
  t383 = extract<39:32>(v2053)
  t384 = extract<31:24>(v2053)
  t385 = extract<23:16>(v2053)
  t386 = extract<15:8>(v2053)
  t387 = extract<63:56>(v2055)
  t388 = extract<55:48>(v2055)
  t389 = extract<47:40>(v2055)
  t390 = extract<39:32>(v2055)
  t391 = extract<31:24>(v2055)
  t392 = extract<23:16>(v2055)
  t393 = extract<15:8>(v2055)
  t394 = extract<63:56>(v2057)
  t395 = extract<55:48>(v2057)
  t396 = extract<47:40>(v2057)
  t397 = extract<39:32>(v2057)
  t398 = extract<31:24>(v2057)
  t399 = extract<23:16>(v2057)
  t400 = extract<15:8>(v2057)
  t401 = extract<63:56>(v2403)
  t402 = extract<55:48>(v2403)
  t403 = extract<47:40>(v2403)
  t404 = extract<39:32>(v2403)
  t405 = extract<31:24>(v2403)
  t406 = extract<23:16>(v2403)
  t407 = extract<15:8>(v2403)
  t408 = extract<63:56>(v2059)
  t409 = extract<55:48>(v2059)
  t410 = extract<47:40>(v2059)
  t411 = extract<39:32>(v2059)
  t412 = extract<31:24>(v2059)
  t413 = extract<23:16>(v2059)
  t414 = extract<15:8>(v2059)
  t415 = extract<63:56>(v2049)
  t416 = extract<55:48>(v2049)
  t417 = extract<47:40>(v2049)
  t418 = extract<39:32>(v2049)
  t419 = extract<31:24>(v2049)
  t420 = extract<23:16>(v2049)
  t421 = extract<15:8>(v2049)
  t422 = extract<63:56>(v2897)
  t423 = extract<55:48>(v2897)
  t424 = extract<47:40>(v2897)
  t425 = extract<39:32>(v2897)
  t426 = extract<31:24>(v2897)
  t427 = extract<23:16>(v2897)
  t428 = extract<15:8>(v2897)
  t429 = extract<63:56>(v3012)
  t430 = extract<55:48>(v3012)
  t431 = extract<47:40>(v3012)
  t432 = extract<39:32>(v3012)
  t433 = extract<31:24>(v3012)
  t434 = extract<23:16>(v3012)
  t435 = extract<15:8>(v3012)
  t436 = extract<63:56>(v3025)
  t437 = extract<55:48>(v3025)
  t438 = extract<47:40>(v3025)
  t439 = extract<39:32>(v3025)
  t440 = extract<31:24>(v3025)
  t441 = extract<23:16>(v3025)
  t442 = extract<15:8>(v3025)
  t443 = extract<63:56>(v3051)
  t444 = extract<55:48>(v3051)
  t445 = extract<47:40>(v3051)
  t446 = extract<39:32>(v3051)
  t447 = extract<31:24>(v3051)
  t448 = extract<23:16>(v3051)
  t449 = extract<15:8>(v3051)
  t450 = extract<63:56>(v3064)
  t451 = extract<55:48>(v3064)
  t452 = extract<47:40>(v3064)
  t453 = extract<39:32>(v3064)
  t454 = extract<31:24>(v3064)
  t455 = extract<23:16>(v3064)
  t456 = extract<15:8>(v3064)
  t457 = extract<63:56>(v3092)
  t458 = extract<55:48>(v3092)
  t459 = extract<47:40>(v3092)
  t460 = extract<39:32>(v3092)
  t461 = extract<31:24>(v3092)
  t462 = extract<23:16>(v3092)
  t463 = extract<15:8>(v3092)
  t464 = extract<63:56>(v3118)
  t465 = extract<55:48>(v3118)
  t466 = extract<47:40>(v3118)
  t467 = extract<39:32>(v3118)
  t468 = extract<31:24>(v3118)
  t469 = extract<23:16>(v3118)
  t470 = extract<15:8>(v3118)
  t471 = extract<31:0>(v2057)
  t472 = extract<63:56>(v3132)
  t473 = extract<55:48>(v3132)
  t474 = extract<47:40>(v3132)
  t475 = extract<39:32>(v3132)
  t476 = extract<63:56>(v3145)
  t477 = extract<55:48>(v3145)
  t478 = extract<47:40>(v3145)
  t479 = extract<39:32>(v3145)
  t480 = extract<31:24>(v3145)
  t481 = extract<23:16>(v3145)
  t482 = extract<15:8>(v3145)
  t483 = extract<63:56>(v3184)
  t484 = extract<55:48>(v3184)
  t485 = extract<47:40>(v3184)
  t486 = extract<39:32>(v3184)
  t487 = extract<31:24>(v3184)
  t488 = extract<23:16>(v3184)
  t489 = extract<15:8>(v3184)
  t490 = extract<63:56>(v4234)
  t491 = extract<55:48>(v4234)
  t492 = extract<47:40>(v4234)
  t493 = extract<39:32>(v4234)
  t494 = extract<31:24>(v4234)
  t495 = extract<23:16>(v4234)
  t496 = extract<15:8>(v4234)
  t497 = extract<31:0>(v5027)
  t498 = extract<31:0>(v5100)
  t499 = extract<31:0>(v5173)
  t500 = extract<31:0>(v5247)
  t501 = extract<31:0>(v5335)
  t502 = (v5374 - v5381)
  t503 = extract<31:0>(v5421)
  t504 = (extract<31:0>(v5400) & extract<31:0>(v5316))
  t505 = extract<63:56>(v5467)
  t506 = extract<55:48>(v5467)
  t507 = extract<47:40>(v5467)
  t508 = extract<39:32>(v5467)
  t509 = extract<31:24>(v5466)
  t510 = extract<23:16>(v5466)
  t511 = extract<15:8>(v5466)
  t512 = extract<31:0>(v5515)
  t513 = extract<31:0>(v5589)
  t514 = extract<31:0>(v5733)
  t515 = (v5781 - v5788)
  t516 = extract<31:0>(v5841)
  t517 = extract<31:0>(v6385)
  t518 = extract<31:0>(v6467)
  t519 = (v6549 - v6556)
  t520 = extract<31:0>(v6607)
  t521 = (v6646 - v6653)
  t522 = ((v6661 == 1) ? 0x1 : 0x0)
  t523 = extract<31:0>(v6688)
  t524 = extract<31:0>(v6575)
  t525 = (v6744 - v6751)
  t526 = extract<31:0>(v6768)
  t527 = ((v6766 == 1) ? 0x1 : 0x0)
  t528 = extract<31:0>(v6795)
  t529 = extract<63:56>(v6953)
  t530 = extract<55:48>(v6953)
  t531 = extract<47:40>(v6953)
  t532 = extract<39:32>(v6953)
  t533 = extract<31:24>(v6953)
  t534 = extract<23:16>(v6953)
  t535 = extract<15:8>(v6953)
  t536 = extract<31:0>(v6994)
  t537 = (v6996 & 0x1ffffff)
  t538 = (v7009 & 0x9196c7)
  t539 = (v7012 + v7012)
  t540 = (0x9196c7 + extract<31:0>(v6994))
  t541 = (v7029 & 0x1ffffff)
  t542 = -(v7020)
  t543 = extract<31:0>((v6994 + v7047))
  t544 = (v7055 + 0x9196c7)
  t545 = (v7058 & 0x1ffffff)
  t546 = extract<31:0>(v7077)
  t547 = (v7084 & 0x1ffffff)
  t548 = (extract<31:0>(v7099) & 0x134e3ea)
  t549 = (v7067 - v7038)
  t550 = (v7038 - v6999)
  t551 = ((extract<31:0>(v7077) + 0x19a71f5) + zext<?>(v7133))
  t552 = (v7139 - v7106)
  t553 = (v7150 - extract<31:0>(v7129))
  t554 = (v7159 & 0x1ffffff)
  t555 = (extract<31:0>(v7201) & 0x3af9)
  t556 = (v7139 & 0x1ffffff)
  t557 = (v7106 | extract<31:0>(v7129))
  t558 = -(v7224)
  t559 = (v7232 & 0x1ffffff)
  t560 = (extract<31:0>(v7255) & extract<31:0>(v7129))
  t561 = (v7184 - v7216)
  t562 = (extract<31:0>(v7280) | v7257)
  t563 = (v7282 + v7208)
  t564 = (v7216 - v7087)
  t565 = (extract<31:0>(v7307) - v7290)
  t566 = (v7315 + 0x3d7c)
  t567 = extract<63:56>(v7639)
  t568 = extract<55:48>(v7639)
  t569 = extract<47:40>(v7639)
  t570 = extract<39:32>(v7639)
  t571 = extract<31:24>(v7639)
  t572 = extract<23:16>(v7639)
  t573 = extract<15:8>(v7639)
  t574 = extract<63:56>(v8165)
  t575 = extract<55:48>(v8165)
  t576 = extract<47:40>(v8165)
  t577 = extract<39:32>(v8165)
  t578 = extract<31:24>(v8165)
  t579 = extract<23:16>(v8165)
  t580 = extract<15:8>(v8165)
  t581 = extract<63:56>(v8201)
  t582 = extract<55:48>(v8201)
  t583 = extract<47:40>(v8201)
  t584 = extract<39:32>(v8201)
  t585 = extract<31:24>(v8201)
  t586 = extract<23:16>(v8201)
  t587 = extract<15:8>(v8201)
  t588 = extract<31:0>(v8222)
  t589 = (v8224 & 0xdf44dc9)
  t590 = (v8227 + v8227)
  t591 = extract<31:0>((v8222 + v8220))
  t592 = (v8244 & 0x1fffffff)
  t593 = -(v8235)
  t594 = (v8257 + extract<31:0>(v8222))
  t595 = (v8266 + 0xdf44dc9)
  t596 = (v8275 & 0x1fffffff)
  t597 = (extract<31:0>(v8303) & 0x11c4274c)
  t598 = (v8249 - 0xdf44dc9)
  t599 = (v8284 - v8249)
  t600 = (extract<31:0>(v8294) + extract<31:0>(v8333))
  t601 = extract<31:0>((v8353 + v8361))
  t602 = (v8363 - v8310)
  t603 = (v8368 - extract<31:0>(v8350))
  t604 = (v8363 & 0x1fffffff)
  t605 = (v8377 & 0x1fffffff)
  t606 = (v8352 & 0x1fffffff)
  t607 = (v8402 - 0x18e213a6)
  t608 = (v8410 - v8402)
  t609 = (v8310 | extract<31:0>(v8350))
  t610 = -(v8484)
  t611 = (v8492 & 0x1fffffff)
  t612 = ((((((v8459 == 1) ? 0x1 : 0x0) | (((v8327 == 1) ? 0x1 : 0x0) & ((v8446 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8420)) - ((((((~(v8344) & ~(v8348)) == 1) ? 0x1 : 0x0) & ((v8506 == 1) ? 0x1 : 0x0)) | (((~(v8476) & ~(v8480)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8427) & 0x1b))) + 0x2d)
  t613 = zext<?>(v8556)
  t614 = extract<63:56>(v8626)
  t615 = extract<55:48>(v8626)
  t616 = extract<47:40>(v8626)
  t617 = extract<39:32>(v8626)
  t618 = extract<31:24>(v8626)
  t619 = extract<23:16>(v8626)
  t620 = extract<15:8>(v8626)
  t621 = extract<63:56>(v8709)
  t622 = extract<55:48>(v8709)
  t623 = extract<47:40>(v8709)
  t624 = extract<39:32>(v8709)
  t625 = extract<31:24>(v8709)
  t626 = extract<23:16>(v8709)
  t627 = extract<15:8>(v8709)
  t628 = extract<63:56>(v9185)
  t629 = extract<55:48>(v9185)
  t630 = extract<47:40>(v9185)
  t631 = extract<39:32>(v9185)
  t632 = extract<31:24>(v9185)
  t633 = extract<23:16>(v9185)
  t634 = extract<15:8>(v9185)
  t635 = extract<31:0>(v9231)
  t636 = (v9233 | 0xd6a70972)
  t637 = extract<31:0>((v8881 + v9231))
  t638 = (v9244 - v9236)
  t639 = (v9262 & 0x1fffffff)
  t640 = (v9244 & 0x1fffffff)
  t641 = (v9249 & 0x1fffffff)
  t642 = extract<31:0>(v9295)
  t643 = (v9302 & 0x1fffffff)
  t644 = extract<31:0>((v9295 + v9315))
  t645 = (extract<31:0>(v9295) | 0xc4f32316)
  t646 = (v9267 - v9275)
  t647 = (v9283 - v9275)
  t648 = (v9322 + extract<31:0>(v9348))
  t649 = (v9367 & 0x1fffffff)
  t650 = (v9367 - v9325)
  t651 = (v9386 - extract<31:0>(v9365))
  t652 = (0x1fffffff & v9395)
  t653 = (v9305 - v9378)
  t654 = (0xc4f32316 + extract<31:0>(v9348))
  t655 = (v9461 & 0x1fffffff)
  t656 = (v9404 - v9378)
  t657 = extract<63:56>(v9503)
  t658 = extract<55:48>(v9503)
  t659 = extract<47:40>(v9503)
  t660 = extract<39:32>(v9503)
  t661 = extract<31:24>(v9503)
  t662 = extract<23:16>(v9503)
  t663 = extract<15:8>(v9503)
  t664 = extract<63:56>(v9516)
  t665 = extract<55:48>(v9516)
  t666 = extract<47:40>(v9516)
  t667 = extract<39:32>(v9516)
  t668 = extract<31:24>(v9516)
  t669 = extract<23:16>(v9516)
  t670 = extract<15:8>(v9516)
  t671 = extract<63:56>(v9529)
  t672 = extract<55:48>(v9529)
  t673 = extract<47:40>(v9529)
  t674 = extract<39:32>(v9529)
  t675 = extract<31:24>(v9529)
  t676 = extract<23:16>(v9529)
  t677 = extract<15:8>(v9529)
  t678 = extract<63:56>(v9553)
  t679 = extract<55:48>(v9553)
  t680 = extract<47:40>(v9553)
  t681 = extract<39:32>(v9553)
  t682 = extract<31:24>(v9553)
  t683 = extract<23:16>(v9553)
  t684 = extract<15:8>(v9553)
  t685 = (v9325 + extract<31:0>(v9365))
  t686 = -(v9583)
  t687 = (v9592 & 0x1fffffff)
  t688 = (((0x2e + extract<7:0>(v9435)) + (((((~(v9342) & ~(v9346)) == 1) ? 0x1 : 0x0) & ((v9475 == 1) ? 0x1 : 0x0)) | (((~(v9453) & ~(v9457)) == 1) ? 0x1 : 0x0))) - ((((((~(v9359) & ~(v9363)) == 1) ? 0x1 : 0x0) & ((v9606 == 1) ? 0x1 : 0x0)) | (((~(v9495) & ~(v9499)) == 1) ? 0x1 : 0x0)) + (0x2e | extract<7:0>(v9435))))
  t689 = zext<?>(v9665)
  t690 = extract<63:56>(v9748)
  t691 = extract<55:48>(v9748)
  t692 = extract<47:40>(v9748)
  t693 = extract<39:32>(v9748)
  t694 = extract<31:24>(v9748)
  t695 = extract<23:16>(v9748)
  t696 = extract<15:8>(v9748)
  t697 = extract<63:56>(v9889)
  t698 = extract<55:48>(v9889)
  t699 = extract<47:40>(v9889)
  t700 = extract<39:32>(v9889)
  t701 = extract<31:24>(v9889)
  t702 = extract<23:16>(v9889)
  t703 = extract<15:8>(v9889)
  t704 = extract<63:56>(v10000)
  t705 = extract<55:48>(v10000)
  t706 = extract<47:40>(v10000)
  t707 = extract<39:32>(v10000)
  t708 = extract<31:24>(v10000)
  t709 = extract<23:16>(v10000)
  t710 = extract<15:8>(v10000)
  t711 = extract<63:56>(v10043)
  t712 = extract<55:48>(v10043)
  t713 = extract<47:40>(v10043)
  t714 = extract<39:32>(v10043)
  t715 = extract<31:24>(v10043)
  t716 = extract<23:16>(v10043)
  t717 = extract<15:8>(v10043)
  t718 = extract<63:56>(v10423)
  t719 = extract<55:48>(v10423)
  t720 = extract<47:40>(v10423)
  t721 = extract<39:32>(v10423)
  t722 = extract<31:24>(v10423)
  t723 = extract<23:16>(v10423)
  t724 = extract<15:8>(v10423)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426870c1: mov rax, qword ptr [r12]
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

    // 0x1418e737d: mov rdx, r8
    rdx = v4327;

    // 0x1418e7380: sub rdx, rsi
    rdx = t4;

    // 0x1418e7383: sub rdx, r11
    rdx = v4518;

    // 0x1418e7386: add rax, rdx
    rax = t5;

    // 0x1418e7393: add rdi, rax
    rdi = t6;

    // 0x1418e7396: imul rcx, r10
    rcx = v4492;

    // 0x1418e739a: mov rbx, r10
    rbx = v4393;

    // 0x1418e73a1: add rdi, rcx
    rdi = t7;

    // 0x1418e73b1: add rax, rdx
    rax = t8;

    // 0x1418e73b4: add r11, rsi
    r11 = v4500;

    // 0x1418e73bb: add r11, rdi
    r11 = v4594;

    // 0x1418e73be: sub rax, rdi
    rax = v4586;

    // 0x1418e73cb: add rcx, rax
    rcx = t9;

    // 0x1418e7414: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3077;

    // 0x1418e7428: mov r11, rdx
    r11 = v4706;

    // 0x1418e743c: add r10, rax
    r10 = v4651;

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

    // 0x1418e74ab: sub rcx, rdi
    rcx = v4865;

    // 0x1418e74c5: sub rdx, rax
    rdx = v4896;

    // 0x1418e74e5: sub rdx, rax
    rdx = v4931;

    // 0x1418e74e8: add rax, rdi
    rax = v4636;

    // 0x1418e74ef: add rax, rsi
    rax = v4955;

    // 0x1418e74f2: sub rdx, rsi
    rdx = v4939;

    // 0x1418e7506: add rcx, rax
    rcx = v4959;

    // 0x1418e751a: mov r10, qword ptr [rbp - 0x48]
    r10 = v3064;

    // 0x1418e751e: mov r8, r10
    r8 = v5010;

    // 0x1418e7521: xor r8, rdi
    r8 = t10;

    // 0x1418e7524: imul r8, rdi
    r8 = t11;

    // 0x1418e7528: mov rsi, r8
    rsi = v5021;

    // 0x1418e752b: shr rsi, 0x3c
    rsi = t12;

    // 0x1418e7538: mov rax, r8
    rax = v5021;

    // 0x1418e753d: shr rax, cl
    rax = t13;

    // 0x1418e7540: mov ecx, esi
    rcx = t14;

    // 0x1418e7542: shr rax, cl
    rax = t15;

    // 0x1418e7545: xor rax, r8
    rax = t16;

    // 0x1418e7548: imul rax, rdi
    rax = t17;

    // 0x1418e7556: mov r9, r10
    r9 = v5010;

    // 0x1418e7559: xor r9, r8
    r9 = t18;

    // 0x1418e755c: imul r9, r8
    r9 = t19;

    // 0x1418e7560: mov rsi, r9
    rsi = v5094;

    // 0x1418e7563: shr rsi, 0x3c
    rsi = t20;

    // 0x1418e7567: mov rdi, r9
    rdi = v5094;

    // 0x1418e756c: shr rdi, cl
    rdi = t21;

    // 0x1418e756f: mov ecx, esi
    rcx = t22;

    // 0x1418e7571: shr rdi, cl
    rdi = t23;

    // 0x1418e7574: xor rdi, r9
    rdi = t24;

    // 0x1418e7577: imul rdi, r8
    rdi = t25;

    // 0x1418e757b: xor rax, rdi
    rax = t26;

    // 0x1418e7588: add r12, rax
    r12 = t27;

    // 0x1418e7595: mov r8, r10
    r8 = v5010;

    // 0x1418e7598: xor r8, rax
    r8 = t28;

    // 0x1418e759b: imul r8, rax
    r8 = t29;

    // 0x1418e759f: mov rsi, r8
    rsi = v5167;

    // 0x1418e75a2: shr rsi, 0x3c
    rsi = t30;

    // 0x1418e75a6: mov r9, r8
    r9 = v5167;

    // 0x1418e75ab: shr r9, cl
    r9 = t31;

    // 0x1418e75ae: mov ecx, esi
    rcx = t32;

    // 0x1418e75b0: shr r9, cl
    r9 = t33;

    // 0x1418e75b3: xor r9, r8
    r9 = t34;

    // 0x1418e75b6: imul r9, rax
    r9 = t35;

    // 0x1418e75ba: xor r9, rdi
    r9 = t36;

    // 0x1418e75c7: xor rax, r9
    rax = t37;

    // 0x1418e75d4: mov r9, r10
    r9 = v5010;

    // 0x1418e75d7: mov rbx, r10
    rbx = v5010;

    // 0x1418e75da: xor r9, r8
    r9 = t38;

    // 0x1418e75dd: imul r9, r8
    r9 = t39;

    // 0x1418e75e1: mov rsi, r9
    rsi = v5241;

    // 0x1418e75e4: shr rsi, 0x3c
    rsi = t40;

    // 0x1418e75e8: mov r10, r9
    r10 = v5241;

    // 0x1418e75ed: shr r10, cl
    r10 = t41;

    // 0x1418e75f0: mov ecx, esi
    rcx = t42;

    // 0x1418e75f2: shr r10, cl
    r10 = t43;

    // 0x1418e75f5: xor r10, r9
    r10 = t44;

    // 0x1418e75f8: imul r10, r8
    r10 = t45;

    // 0x1418e75fc: xor r10, rdi
    r10 = t46;

    // 0x1418e7609: xor rcx, r10
    rcx = t47;

    // 0x1418e760f: or rcx, rax
    rcx = t48;

    // 0x1418e7612: sete r11b
    r11 = t49;

    // 0x1418e7620: mov r8, rbx
    r8 = v5232;

    // 0x1418e7623: xor r8, rax
    r8 = t50;

    // 0x1418e7626: imul r8, rax
    r8 = t51;

    // 0x1418e762a: mov rsi, r8
    rsi = v5329;

    // 0x1418e762d: shr rsi, 0x3c
    rsi = t52;

    // 0x1418e7631: mov r10, r8
    r10 = v5329;

    // 0x1418e7636: shr r10, cl
    r10 = t53;

    // 0x1418e7639: mov ecx, esi
    rcx = t54;

    // 0x1418e763b: shr r10, cl
    r10 = t55;

    // 0x1418e763e: xor r10, r8
    r10 = t56;

    // 0x1418e7641: imul r10, rax
    r10 = t57;

    // 0x1418e7645: xor r10, rdi
    r10 = t58;

    // 0x1418e7657: sete cl
    rcx = t59;

    // 0x1418e765a: mov r9, rcx
    r9 = v5398;

    // 0x1418e7667: mov r8, qword ptr [rbp - 0x90]
    r8 = v2897;

    // 0x1418e766e: mov rdi, r8
    rdi = v5404;

    // 0x1418e7671: xor rdi, rax
    rdi = t60;

    // 0x1418e7674: imul rdi, rax
    rdi = t61;

    // 0x1418e7678: mov rsi, rdi
    rsi = v5415;

    // 0x1418e767b: shr rsi, 0x3c
    rsi = t62;

    // 0x1418e7688: mov r10, rdi
    r10 = v5415;

    // 0x1418e768d: shr r10, cl
    r10 = t63;

    // 0x1418e7690: mov ecx, esi
    rcx = t64;

    // 0x1418e7692: shr r10, cl
    r10 = t65;

    // 0x1418e7695: and r9d, r11d
    r9 = t66;

    // 0x1418e769c: xor r10, rdi
    r10 = t67;

    // 0x1418e769f: imul r10, rax
    r10 = t68;

    // 0x1418e76ad: mov rdi, r8
    rdi = v5404;

    // 0x1418e76b0: mov r11, r8
    r11 = v5404;

    // 0x1418e76b3: xor rdi, rax
    rdi = t69;

    // 0x1418e76b6: imul rdi, rax
    rdi = t70;

    // 0x1418e76ba: mov rsi, rdi
    rsi = v5509;

    // 0x1418e76bd: shr rsi, 0x3c
    rsi = t71;

    // 0x1418e76c1: mov r8, rdi
    r8 = v5509;

    // 0x1418e76c6: shr r8, cl
    r8 = t72;

    // 0x1418e76c9: mov ecx, esi
    rcx = t73;

    // 0x1418e76cb: shr r8, cl
    r8 = t74;

    // 0x1418e76ce: xor r8, rdi
    r8 = t75;

    // 0x1418e76d1: imul r8, rax
    r8 = t76;

    // 0x1418e76d5: xor r8, r10
    r8 = t77;

    // 0x1418e76e2: xor rax, r8
    rax = t78;

    // 0x1418e76ef: mov r8, r11
    r8 = v5500;

    // 0x1418e76f2: mov r14, r11
    r14 = v5500;

    // 0x1418e76f5: xor r8, rdi
    r8 = t79;

    // 0x1418e76f8: imul r8, rdi
    r8 = t80;

    // 0x1418e76fc: mov rsi, r8
    rsi = v5583;

    // 0x1418e76ff: shr rsi, 0x3c
    rsi = t81;

    // 0x1418e7703: mov r11, r8
    r11 = v5583;

    // 0x1418e7708: shr r11, cl
    r11 = t82;

    // 0x1418e770b: mov ecx, esi
    rcx = t83;

    // 0x1418e770d: shr r11, cl
    r11 = t84;

    // 0x1418e7710: xor r11, r8
    r11 = t85;

    // 0x1418e7713: imul r11, rdi
    r11 = t86;

    // 0x1418e7717: xor r11, r10
    r11 = t87;

    // 0x1418e7724: xor rcx, r11
    rcx = t88;

    // 0x1418e7727: imul r12, r9
    r12 = t89;

    // 0x1418e7739: mov r9, r15
    r9 = v4510;

    // 0x1418e774d: sub rdi, r12
    rdi = t90;

    // 0x1418e7750: add rdi, 0x11496
    rdi = t91;

    // 0x1418e775b: or rcx, rax
    rcx = t92;

    // 0x1418e775e: sete al
    rax = t93;

    // 0x1418e776b: mov r11, r14
    r11 = v5574;

    // 0x1418e776e: mov rbx, r14
    rbx = v5574;

    // 0x1418e7771: xor r11, r8
    r11 = t94;

    // 0x1418e7774: imul r11, r8
    r11 = t95;

    // 0x1418e7778: mov rsi, r11
    rsi = v5727;

    // 0x1418e777b: shr rsi, 0x3c
    rsi = t96;

    // 0x1418e777f: mov r14, r11
    r14 = v5727;

    // 0x1418e7784: shr r14, cl
    r14 = t97;

    // 0x1418e7787: mov ecx, esi
    rcx = t98;

    // 0x1418e7789: shr r14, cl
    r14 = t99;

    // 0x1418e778c: xor r14, r11
    r14 = t100;

    // 0x1418e778f: imul r14, r8
    r14 = t101;

    // 0x1418e7793: mov rsi, r15
    rsi = v4510;

    // 0x1418e7799: xor r14, r10
    r14 = t102;

    // 0x1418e77ae: sete cl
    rcx = t103;

    // 0x1418e77b7: mov r9, rcx
    r9 = v5804;

    // 0x1418e77cb: mov r8, rbx
    r8 = v5718;

    // 0x1418e77ce: xor r8, rax
    r8 = t104;

    // 0x1418e77d1: imul r8, rax
    r8 = t105;

    // 0x1418e77d5: mov rsi, r8
    rsi = v5835;

    // 0x1418e77d8: shr rsi, 0x3c
    rsi = t106;

    // 0x1418e77dc: mov r11, r8
    r11 = v5835;

    // 0x1418e77e1: shr r11, cl
    r11 = t107;

    // 0x1418e77e4: mov ecx, esi
    rcx = t108;

    // 0x1418e77e6: shr r11, cl
    r11 = t109;

    // 0x1418e77e9: xor r11, r8
    r11 = t110;

    // 0x1418e77ec: imul r11, rax
    r11 = t111;

    // 0x1418e77f0: xor r11, r10
    r11 = t112;

    // 0x1418e77f3: add rdi, r12
    rdi = v5644;

    // 0x1418e77f6: sub r11, rdi
    r11 = t113;

    // 0x1418e7803: add rsi, r11
    rsi = t114;

    // 0x1418e780a: add rsi, rdi
    rsi = v5887;

    // 0x1418e7817: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3105;

    // 0x1418e781e: mov rdi, rbx
    rdi = v5927;

    // 0x1418e7821: xor rdi, rax
    rdi = v5925;

    // 0x1418e7828: mov rdx, rdi
    rdx = v5938;

    // 0x1418e782f: mov r8, rdi
    r8 = v5938;

    // 0x1418e784e: mov r11, rbx
    r11 = v5927;

    // 0x1418e7851: mov r14, rbx
    r14 = v5927;

    // 0x1418e7854: xor r11, r10
    r11 = v5980;

    // 0x1418e785b: mov rdx, r11
    rdx = v5993;

    // 0x1418e7862: mov rdi, r11
    rdi = v5993;

    // 0x1418e788b: mov r11, r14
    r11 = v5984;

    // 0x1418e788e: xor r11, r10
    r11 = v6050;

    // 0x1418e7895: mov rdx, r11
    rdx = v6061;

    // 0x1418e789c: mov rax, r11
    rax = v6061;

    // 0x1418e78b7: mov r9, rcx
    r9 = v6096;

    // 0x1418e78d5: mov r10, r14
    r10 = v5984;

    // 0x1418e78d8: xor r10, r8
    r10 = v6134;

    // 0x1418e78df: mov rdx, r10
    rdx = v6145;

    // 0x1418e78e6: mov r11, r10
    r11 = v6145;

    // 0x1418e7925: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2916;

    // 0x1418e7938: sub r8, rsi
    r8 = t115;

    // 0x1418e794a: mov rax, rcx
    rax = v6180;

    // 0x1418e7962: lea rax, [rsi + r8]
    rax = v5917;

    // 0x1418e7970: sub r10, rax
    r10 = t116;

    // 0x1418e7977: add rax, r10
    rax = v6330;

    // 0x1418e7984: sub rcx, rax
    rcx = t117;

    // 0x1418e7987: mov r8, rcx
    r8 = v6356;

    // 0x1418e7994: mov r12, qword ptr [rbp - 0x30]
    r12 = v3051;

    // 0x1418e7998: mov r14, r12
    r14 = v6368;

    // 0x1418e799b: xor r14, r11
    r14 = t118;

    // 0x1418e799e: imul r14, r11
    r14 = t119;

    // 0x1418e79a2: mov rdx, r14
    rdx = v6379;

    // 0x1418e79a5: shr rdx, 0x3c
    rdx = t120;

    // 0x1418e79b7: mov rdi, r14
    rdi = v6379;

    // 0x1418e79bc: shr rdi, cl
    rdi = t121;

    // 0x1418e79bf: mov ecx, edx
    rcx = t122;

    // 0x1418e79c1: shr rdi, cl
    rdi = t123;

    // 0x1418e79c4: xor rdi, r14
    rdi = t124;

    // 0x1418e79d1: mov r15, r12
    r15 = v6368;

    // 0x1418e79d4: mov rbx, r12
    rbx = v6368;

    // 0x1418e79d7: xor r15, r14
    r15 = t125;

    // 0x1418e79da: imul r15, r14
    r15 = t126;

    // 0x1418e79de: mov rdx, r15
    rdx = v6461;

    // 0x1418e79e1: shr rdx, 0x3c
    rdx = t127;

    // 0x1418e79e5: mov r12, r15
    r12 = v6461;

    // 0x1418e79ea: shr r12, cl
    r12 = t128;

    // 0x1418e79ed: mov ecx, edx
    rcx = t129;

    // 0x1418e79ef: shr r12, cl
    r12 = t130;

    // 0x1418e79f2: imul rdi, r11
    rdi = t131;

    // 0x1418e79f6: xor r12, r15
    r12 = t132;

    // 0x1418e79f9: imul r12, r14
    r12 = t133;

    // 0x1418e7a00: mov r13, qword ptr [rbp - 0xa0]
    r13 = v2976;

    // 0x1418e7a19: xor r12, rdi
    r12 = t134;

    // 0x1418e7a2b: sete dl
    rdx = t135;

    // 0x1418e7a2e: mov r12, rdx
    r12 = v6573;

    // 0x1418e7a42: mov r14, rbx
    r14 = v6452;

    // 0x1418e7a45: mov r11, rbx
    r11 = v6452;

    // 0x1418e7a48: xor r14, r8
    r14 = t136;

    // 0x1418e7a4b: imul r14, r8
    r14 = t137;

    // 0x1418e7a4f: mov rdx, r14
    rdx = v6601;

    // 0x1418e7a52: shr rdx, 0x3c
    rdx = t138;

    // 0x1418e7a56: mov r15, r14
    r15 = v6601;

    // 0x1418e7a5b: shr r15, cl
    r15 = t139;

    // 0x1418e7a5e: mov ecx, edx
    rcx = t140;

    // 0x1418e7a60: shr r15, cl
    r15 = t141;

    // 0x1418e7a63: xor r15, r14
    r15 = t142;

    // 0x1418e7a66: imul r15, r8
    r15 = t143;

    // 0x1418e7a6a: xor r15, rdi
    r15 = t144;

    // 0x1418e7a7a: sete bl
    rbx = t145;

    // 0x1418e7a8a: mov r14, r11
    r14 = v6592;

    // 0x1418e7a8d: mov r8, r11
    r8 = v6592;

    // 0x1418e7a90: xor r14, r9
    r14 = t146;

    // 0x1418e7a93: imul r14, r9
    r14 = t147;

    // 0x1418e7a97: mov rdx, r14
    rdx = v6682;

    // 0x1418e7a9a: shr rdx, 0x3c
    rdx = t148;

    // 0x1418e7a9e: mov r15, r14
    r15 = v6682;

    // 0x1418e7aa3: shr r15, cl
    r15 = t149;

    // 0x1418e7aa6: mov ecx, edx
    rcx = t150;

    // 0x1418e7aa8: shr r15, cl
    r15 = t151;

    // 0x1418e7aab: xor r15, r14
    r15 = t152;

    // 0x1418e7aae: imul r15, r9
    r15 = t153;

    // 0x1418e7ab2: mov r11d, r12d
    r11 = t154;

    // 0x1418e7ab5: and r11b, bl
    r11 = t155;

    // 0x1418e7ab8: and r11b, r13b
    r11 = t156;

    // 0x1418e7abb: xor r15, rdi
    r15 = t157;

    // 0x1418e7acd: sete dl
    rdx = t158;

    // 0x1418e7ad0: mov ebx, edx
    rbx = t159;

    // 0x1418e7ae2: xor r8, r14
    r8 = t160;

    // 0x1418e7ae5: imul r8, r14
    r8 = t161;

    // 0x1418e7ae9: mov rdx, r8
    rdx = v6789;

    // 0x1418e7aec: shr rdx, 0x3c
    rdx = t162;

    // 0x1418e7af0: mov r12, r8
    r12 = v6789;

    // 0x1418e7af5: shr r12, cl
    r12 = t163;

    // 0x1418e7af8: mov ecx, edx
    rcx = t164;

    // 0x1418e7afa: shr r12, cl
    r12 = t165;

    // 0x1418e7afd: xor r12, r8
    r12 = t166;

    // 0x1418e7b00: imul r12, r14
    r12 = t167;

    // 0x1418e7b04: xor r12, rdi
    r12 = t168;

    // 0x1418e7b07: sub r12, rsi
    r12 = t169;

    // 0x1418e7b0a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6270;

    // 0x1418e7b0e: sub r12, rcx
    r12 = v6841;

    // 0x1418e7b11: sub r12, r10
    r12 = v6851;

    // 0x1418e7b14: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6534;

    // 0x1418e7b18: sub r12, rdx
    r12 = v6859;

    // 0x1418e7b25: add rax, r12
    rax = t170;

    // 0x1418e7b28: add rsi, qword ptr [rbp - 0x108]
    rsi = t171;

    // 0x1418e7b2f: add rsi, rcx
    rsi = v6887;

    // 0x1418e7b32: add rsi, r10
    rsi = v6895;

    // 0x1418e7b35: add rsi, rdx
    rsi = v6903;

    // 0x1418e7b42: add rcx, rsi
    rcx = t172;

    // 0x1418e7b53: add rcx, rax
    rcx = v6921;

    // 0x1418e7b5a: mov r12, qword ptr [rbp - 0x78]
    r12 = v3012;

    // 0x1418e7b5e: mov rax, r12
    rax = v6972;

    // 0x1418e7b61: mov r9, qword ptr [rbp - 0x90]
    r9 = v2897;

    // 0x1418e7b68: sub rax, r9
    rax = t173;

    // 0x1418e7b6b: mov r13, qword ptr [rbp - 0x68]
    r13 = v5467;

    // 0x1418e7b6f: imul r13, rax
    r13 = t174;

    // 0x1418e7b78: mov r10, qword ptr [rbp - 0x48]
    r10 = v3064;

    // 0x1418e7b7c: mov esi, r10d
    rsi = t175;

    // 0x1418e7b7f: and esi, ebx
    rsi = t176;

    // 0x1418e7b87: mov ecx, r10d
    rcx = t177;

    // 0x1418e7b8a: and ecx, r8d
    rcx = t178;

    // 0x1418e7b8d: add ecx, ecx
    rcx = t179;

    // 0x1418e7b8f: add r8d, r10d
    r8 = t180;

    // 0x1418e7b92: and r8d, ebx
    r8 = t181;

    // 0x1418e7b95: neg ecx
    rcx = t182;

    // 0x1418e7b97: lea r14d, [r10 + rcx]
    r14 = t183;

    // 0x1418e7b9b: add r14d, 0x9196c7
    r14 = t184;

    // 0x1418e7ba2: and r14d, ebx
    r14 = t185;

    // 0x1418e7ba5: mov rcx, r10
    rcx = v6994;

    // 0x1418e7ba8: shr rcx, 0x19
    rcx = t186;

    // 0x1418e7bac: mov edx, ecx
    rdx = t187;

    // 0x1418e7bae: and edx, ebx
    rdx = t188;

    // 0x1418e7bb0: mov rdi, r10
    rdi = v6994;

    // 0x1418e7bb3: mov r11, r10
    r11 = v6994;

    // 0x1418e7bb6: shr rdi, 0x18
    rdi = t189;

    // 0x1418e7bba: and edi, 0x134e3ea
    rdi = t190;

    // 0x1418e7bc6: seta r10b
    r10 = t191;

    // 0x1418e7bcd: adc ecx, 0x19a71f5
    rcx = t192;

    // 0x1418e7bd3: mov esi, ecx
    rsi = t192;

    // 0x1418e7bd5: sub esi, edi
    rsi = t193;

    // 0x1418e7bd7: sub esi, r10d
    rsi = t194;

    // 0x1418e7bda: mov r8d, esi
    r8 = t194;

    // 0x1418e7bdd: shl rsi, 0x19
    rsi = t195;

    // 0x1418e7be1: or r14, rsi
    r14 = t196;

    // 0x1418e7be4: and r8d, ebx
    r8 = t197;

    // 0x1418e7be7: mov rsi, r11
    rsi = v7097;

    // 0x1418e7bea: shr rsi, 0x32
    rsi = t198;

    // 0x1418e7bee: shr r11, 0x31
    r11 = t199;

    // 0x1418e7bf2: and r11d, 0x3af9
    r11 = t200;

    // 0x1418e7bf9: and ecx, ebx
    rcx = t201;

    // 0x1418e7bfb: or edi, r10d
    rdi = t202;

    // 0x1418e7bfe: neg edi
    rdi = t203;

    // 0x1418e7c09: sete r15b
    r15 = t204;

    // 0x1418e7c0d: and r15d, r10d
    r15 = t205;

    // 0x1418e7c15: seta dil
    rdi = t206;

    // 0x1418e7c19: or edi, r15d
    rdi = t207;

    // 0x1418e7c1c: add edi, r11d
    rdi = t208;

    // 0x1418e7c21: adc si, 0
    rsi = t209;

    // 0x1418e7c25: sub esi, edi
    rsi = t210;

    // 0x1418e7c27: add esi, 0x3d7c
    rsi = t211;

    // 0x1418e7c2d: shl rsi, 0x32
    rsi = t212;

    // 0x1418e7c3b: and r14, rcx
    r14 = t213;

    // 0x1418e7c3e: mov rcx, r13
    rcx = v6988;

    // 0x1418e7c41: lea rdx, [r9 + r13]
    rdx = t214;

    // 0x1418e7c45: sub r14, rdx
    r14 = t215;

    // 0x1418e7c48: add r14, rsi
    r14 = t216;

    // 0x1418e7c50: add rcx, r14
    rcx = v7349;

    // 0x1418e7c53: sub rax, rcx
    rax = t217;

    // 0x1418e7c60: imul rsi, r12
    rsi = t218;

    // 0x1418e7c64: mov r9, rax
    r9 = v7381;

    // 0x1418e7c67: mov r15, qword ptr [rbp - 0xc8]
    r15 = v5804;

    // 0x1418e7c72: mov r10, qword ptr [rbp - 0x88]
    r10 = v2805;

    // 0x1418e7c82: mov r8, qword ptr [rbp - 0x58]
    r8 = v4458;

    // 0x1418e7c86: mov rdi, r8
    rdi = v7422;

    // 0x1418e7c8c: sub rdi, rdx
    rdi = t219;

    // 0x1418e7c8f: sub rdi, r14
    rdi = v7433;

    // 0x1418e7c92: sub rdi, r9
    rdi = v7441;

    // 0x1418e7c95: mov r12, qword ptr [rbp - 0x40]
    r12 = v6257;

    // 0x1418e7c9d: sub rsi, rdx
    rsi = t220;

    // 0x1418e7ca0: sub rsi, r14
    rsi = v7463;

    // 0x1418e7ca3: sub rsi, r9
    rsi = v7471;

    // 0x1418e7ca6: sub rsi, rdi
    rsi = v7479;

    // 0x1418e7cb2: mov r10, r8
    r10 = v7422;

    // 0x1418e7cb8: sub r10, rdx
    r10 = t221;

    // 0x1418e7cbb: sub r10, r14
    r10 = v7521;

    // 0x1418e7cbe: sub r10, r9
    r10 = v7529;

    // 0x1418e7cc1: sub r10, rdi
    r10 = v7537;

    // 0x1418e7cc4: add rdi, r9
    rdi = v7399;

    // 0x1418e7cc7: add r14, rdx
    r14 = v7351;

    // 0x1418e7cca: sub rax, rdi
    rax = v7381;

    // 0x1418e7ccd: add r14, rdi
    r14 = v7561;

    // 0x1418e7cd0: mov r13, qword ptr [rbp - 0x38]
    r13 = v6312;

    // 0x1418e7cd8: sub r10, rsi
    r10 = v7545;

    // 0x1418e7cdb: sub rax, rsi
    rax = v7569;

    // 0x1418e7cde: add r14, rsi
    r14 = v7577;

    // 0x1418e7ce6: sub rax, r10
    rax = v7599;

    // 0x1418e7ce9: add r14, r10
    r14 = v7607;

    // 0x1418e7cf1: add r14, rax
    r14 = v7627;

    // 0x1418e7cf8: mov r8, qword ptr [rbp - 0x98]
    r8 = v3105;

    // 0x1418e7cff: mov rcx, r8
    rcx = v7658;

    // 0x1418e7d10: mov rax, rcx
    rax = v7662;

    // 0x1418e7d16: mov rsi, rax
    rsi = v7673;

    // 0x1418e7d19: mov rdi, rdx
    rdi = v7674;

    // 0x1418e7d3e: add rax, rsi
    rax = v7678;

    // 0x1418e7d6a: mov rcx, rax
    rcx = v7710;

    // 0x1418e7d75: mov r9, rax
    r9 = v7710;

    // 0x1418e7da8: mov r8, rax
    r8 = v7710;

    // 0x1418e7e1a: mov rax, r14
    rax = v8085;

    // 0x1418e7e1d: or rax, qword ptr [rbp - 0xf8]
    rax = v2854;

    // 0x1418e7e24: or rax, r15
    rax = v8094;

    // 0x1418e7e2b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3025;

    // 0x1418e7e2f: sub rdx, rdi
    rdx = t222;

    // 0x1418e7e32: mov rcx, rdx
    rcx = v8121;

    // 0x1418e7e35: imul rcx, rax
    rcx = v8129;

    // 0x1418e7e39: add rdi, rcx
    rdi = t223;

    // 0x1418e7e3c: mov r10, qword ptr [rbp - 0x30]
    r10 = v3051;

    // 0x1418e7e40: sub r10, rdi
    r10 = t224;

    // 0x1418e7e47: add rcx, r10
    rcx = v8131;

    // 0x1418e7e4a: sub rdx, rcx
    rdx = t225;

    // 0x1418e7e5c: lea rax, [rdi + r10]
    rax = v8135;

    // 0x1418e7e60: add rax, r13
    rax = v8199;

    // 0x1418e7e6f: mov rax, qword ptr [rbp - 0x48]
    rax = v3064;

    // 0x1418e7e73: mov ecx, eax
    rcx = t226;

    // 0x1418e7e75: and ecx, edx
    rcx = t227;

    // 0x1418e7e77: add ecx, ecx
    rcx = t228;

    // 0x1418e7e79: lea r8d, [rax + rdx]
    r8 = t229;

    // 0x1418e7e82: and r8d, ebx
    r8 = t230;

    // 0x1418e7e85: neg ecx
    rcx = t231;

    // 0x1418e7e87: add ecx, eax
    rcx = t232;

    // 0x1418e7e89: add ecx, 0xdf44dc9
    rcx = t233;

    // 0x1418e7e8f: and ecx, ebx
    rcx = t234;

    // 0x1418e7e91: mov r12, rax
    r12 = v8222;

    // 0x1418e7e94: shr r12, 0x1d
    r12 = t235;

    // 0x1418e7e98: mov rsi, rax
    rsi = v8222;

    // 0x1418e7e9b: shr rsi, 0x1c
    rsi = t236;

    // 0x1418e7e9f: and esi, 0x11c4274c
    rsi = t237;

    // 0x1418e7eab: setb r11b
    r11 = t238;

    // 0x1418e7eb4: seta dl
    rdx = t239;

    // 0x1418e7eb7: add r12d, r11d
    r12 = t240;

    // 0x1418e7ec0: lea r15d, [r12 + r9]
    r15 = t241;

    // 0x1418e7ec4: mov r8d, r15d
    r8 = t241;

    // 0x1418e7ec7: sub r15d, esi
    r15 = t242;

    // 0x1418e7eca: sub r15d, edx
    r15 = t243;

    // 0x1418e7ecd: mov r13d, r15d
    r13 = t243;

    // 0x1418e7ed0: shl r15, 0x1d
    r15 = t244;

    // 0x1418e7ed4: or rcx, r15
    rcx = t245;

    // 0x1418e7ed7: and r8d, ebx
    r8 = t246;

    // 0x1418e7eda: and r13d, ebx
    r13 = t247;

    // 0x1418e7edd: mov r15, rax
    r15 = v8222;

    // 0x1418e7ee0: shr r15, 0x3a
    r15 = t248;

    // 0x1418e7ee4: shr rax, 0x39
    rax = t249;

    // 0x1418e7ee8: and al, 0x1b
    rax = t250;

    // 0x1418e7ef1: sete r12b
    r12 = t251;

    // 0x1418e7ef5: and r11b, r12b
    r11 = t252;

    // 0x1418e7efb: setb r9b
    r9 = t253;

    // 0x1418e7eff: or r9b, r11b
    r9 = t254;

    // 0x1418e7f05: seta r8b
    r8 = t255;

    // 0x1418e7f09: or esi, edx
    rsi = t256;

    // 0x1418e7f0b: neg esi
    rsi = t257;

    // 0x1418e7f13: sete sil
    rsi = t258;

    // 0x1418e7f17: and dl, sil
    rdx = t259;

    // 0x1418e7f1a: or dl, r8b
    rdx = t260;

    // 0x1418e7f1d: add dl, al
    rdx = t261;

    // 0x1418e7f1f: add r9b, r15b
    r9 = t262;

    // 0x1418e7f22: sub r9b, dl
    r9 = t263;

    // 0x1418e7f25: add r9b, 0x2d
    r9 = t264;

    // 0x1418e7f29: movzx edx, r9b
    rdx = t265;

    // 0x1418e7f2d: shl rdx, 0x3a
    rdx = t266;

    // 0x1418e7f3b: and rcx, rax
    rcx = t267;

    // 0x1418e7f3e: or rcx, rdx
    rcx = t268;

    // 0x1418e7f41: mov r8, qword ptr [rbp - 0x10]
    r8 = v6931;

    // 0x1418e7f45: mov rdx, r14
    rdx = v8085;

    // 0x1418e7f48: or rdx, r8
    rdx = v8583;

    // 0x1418e7f4f: or rdx, qword ptr [rbp - 0x100]
    rdx = v2824;

    // 0x1418e7f56: mov rax, qword ptr [rbp - 0x30]
    rax = v3051;

    // 0x1418e7f5a: sub rax, rcx
    rax = t269;

    // 0x1418e7f5d: imul rax, rdx
    rax = v8614;

    // 0x1418e7f61: add rax, rcx
    rax = t270;

    // 0x1418e7f68: sub rcx, rdi
    rcx = t271;

    // 0x1418e7f6b: sub rcx, r10
    rcx = v8645;

    // 0x1418e7f6e: mov rsi, qword ptr [rbp - 0x110]
    rsi = v8184;

    // 0x1418e7f75: sub rcx, rsi
    rcx = v8653;

    // 0x1418e7f78: mov rax, qword ptr [rbp - 0x50]
    rax = v8165;

    // 0x1418e7f7c: sub rax, rsi
    rax = v8671;

    // 0x1418e7f7f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6521;

    // 0x1418e7f87: mov rsi, qword ptr [rbp - 0x118]
    rsi = v8201;

    // 0x1418e7f8e: add rsi, rcx
    rsi = v8687;

    // 0x1418e7f91: sub rax, rcx
    rax = v8673;

    // 0x1418e7f98: add rax, rsi
    rax = v8689;

    // 0x1418e7f9f: mov rax, qword ptr [rbp - 0x80]
    rax = v3038;

    // 0x1418e7fa3: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3077;

    // 0x1418e7fc1: imul r15, rdx
    r15 = v8750;

    // 0x1418e7fcc: mov rdx, qword ptr [rbp - 0x120]
    rdx = v6218;

    // 0x1418e7fda: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2946;

    // 0x1418e7fe1: or rcx, rdi
    rcx = v8779;

    // 0x1418e7feb: mov rax, r8
    rax = v8583;

    // 0x1418e7fee: or rax, rcx
    rax = v8781;

    // 0x1418e8000: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4393;

    // 0x1418e800b: or rdx, rax
    rdx = v8801;

    // 0x1418e801c: imul rax, rdx
    rax = v8850;

    // 0x1418e802d: imul rcx, rsi
    rcx = v8730;

    // 0x1418e8035: mov r10, qword ptr [rbp - 0x58]
    r10 = v4458;

    // 0x1418e8043: mov rcx, r10
    rcx = v8881;

    // 0x1418e806e: mov rdi, qword ptr [rbp - 0x148]
    rdi = v4827;

    // 0x1418e8075: mov r8, qword ptr [rbp - 0x140]
    r8 = v4989;

    // 0x1418e809d: mov rdi, r10
    rdi = v8881;

    // 0x1418e80f2: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3092;

    // 0x1418e80f9: sub r11, rdx
    r11 = t272;

    // 0x1418e80fc: add r11, rcx
    r11 = t273;

    // 0x1418e8104: add rdx, r11
    rdx = v9163;

    // 0x1418e811f: sub rax, rdx
    rax = t274;

    // 0x1418e812c: add rsi, rax
    rsi = t275;

    // 0x1418e812f: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3118;

    // 0x1418e8136: mov eax, edx
    rax = t276;

    // 0x1418e8138: or eax, r10d
    rax = t277;

    // 0x1418e813b: lea r12d, [r10 + rdx]
    r12 = t278;

    // 0x1418e813f: mov edi, r12d
    rdi = t278;

    // 0x1418e8142: sub r12d, eax
    r12 = t279;

    // 0x1418e814a: mov ecx, edx
    rcx = t280;

    // 0x1418e8151: and ecx, ebx
    rcx = t281;

    // 0x1418e8153: and edi, ebx
    rdi = t282;

    // 0x1418e8155: and r12d, ebx
    r12 = t283;

    // 0x1418e8158: mov rax, rdx
    rax = v9231;

    // 0x1418e815b: mov r14, rdx
    r14 = v9231;

    // 0x1418e815e: shr rax, 0x1d
    rax = t284;

    // 0x1418e8162: mov r9d, eax
    r9 = t285;

    // 0x1418e8165: and r9d, ebx
    r9 = t286;

    // 0x1418e8168: mov r13, r10
    r13 = v8881;

    // 0x1418e816f: lea r8d, [rax + r13]
    r8 = t287;

    // 0x1418e8173: or eax, r13d
    rax = t288;

    // 0x1418e817a: seta dl
    rdx = t289;

    // 0x1418e8182: seta cl
    rcx = t290;

    // 0x1418e8185: add r8d, edx
    r8 = t291;

    // 0x1418e8188: mov edi, r8d
    rdi = t291;

    // 0x1418e818b: and edi, ebx
    rdi = t292;

    // 0x1418e818d: sub r8d, eax
    r8 = t293;

    // 0x1418e8190: sub r8d, ecx
    r8 = t294;

    // 0x1418e8193: and ebx, r8d
    rbx = t295;

    // 0x1418e8196: shl r8, 0x1d
    r8 = t296;

    // 0x1418e819a: or r12, r8
    r12 = t297;

    // 0x1418e81a1: mov r8, r14
    r8 = v9293;

    // 0x1418e81a4: shr r8, 0x3a
    r8 = t298;

    // 0x1418e81ab: or r14b, r8b
    r14 = t299;

    // 0x1418e81b1: seta r9b
    r9 = t300;

    // 0x1418e81b5: add r13d, edx
    r13 = t301;

    // 0x1418e81bf: sete r13b
    r13 = t302;

    // 0x1418e81c3: and dl, r13b
    rdx = t303;

    // 0x1418e81c6: or dl, r9b
    rdx = t304;

    // 0x1418e81cb: mov r9, qword ptr [rbp - 0x188]
    r9 = v2673;

    // 0x1418e81d2: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6953;

    // 0x1418e81d9: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7639;

    // 0x1418e81e1: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8709;

    // 0x1418e81ed: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8626;

    // 0x1418e81f5: seta dil
    rdi = t305;

    // 0x1418e81f9: mov rbx, qword ptr [rbp - 0x80]
    rbx = v8866;

    // 0x1418e8204: mov r15, r9
    r15 = v9501;

    // 0x1418e8207: add eax, ecx
    rax = t306;

    // 0x1418e8209: neg eax
    rax = t307;

    // 0x1418e8210: sete al
    rax = t308;

    // 0x1418e8213: add r10b, r8b
    r10 = t309;

    // 0x1418e8216: add r10b, dl
    r10 = t310;

    // 0x1418e8219: and cl, al
    rcx = t311;

    // 0x1418e821b: or cl, dil
    rcx = t312;

    // 0x1418e821e: add cl, r14b
    rcx = t313;

    // 0x1418e8221: sub r10b, cl
    r10 = t314;

    // 0x1418e822e: and r12, rax
    r12 = t315;

    // 0x1418e8231: movzx eax, r10b
    rax = t316;

    // 0x1418e8235: shl rax, 0x3a
    rax = t317;

    // 0x1418e8239: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v9185;

    // 0x1418e8240: sub r12, rcx
    r12 = t318;

    // 0x1418e8243: add r12, rax
    r12 = t319;

    // 0x1418e8246: lea rax, [rcx + rsi]
    rax = v9676;

    // 0x1418e824a: sub r12, rsi
    r12 = v9686;

    // 0x1418e824d: add rsi, r11
    rsi = v9181;

    // 0x1418e8250: mov r13, qword ptr [rbp - 0x28]
    r13 = v6521;

    // 0x1418e8258: add rax, r12
    rax = v9694;

    // 0x1418e825b: add rsi, r12
    rsi = v9714;

    // 0x1418e8261: mov r12, qword ptr [rbp - 0x10]
    r12 = v6931;

    // 0x1418e8269: add rsi, rax
    rsi = v9718;

    // 0x1418e8273: mov rax, qword ptr [rbp - 0x170]
    rax = v4198;

    // 0x1418e827e: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4172;

    // 0x1418e8285: or rcx, rax
    rcx = v9776;

    // 0x1418e8295: mov rax, qword ptr [rbp - 0x168]
    rax = v4276;

    // 0x1418e82a0: or rcx, rax
    rcx = v9787;

    // 0x1418e82a3: mov rax, qword ptr [rbp - 0x98]
    rax = v3105;

    // 0x1418e82ad: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v8781;

    // 0x1418e82b4: mov r8, qword ptr [rbp - 0x48]
    r8 = v8587;

    // 0x1418e82b8: or rdi, r8
    rdi = v9820;

    // 0x1418e82bb: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6312;

    // 0x1418e82bf: or rdi, rbx
    rdi = v9824;

    // 0x1418e82c2: imul rax, rdi
    rax = v9812;

    // 0x1418e82da: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3132;

    // 0x1418e82e1: imul rax, rdx
    rax = t320;

    // 0x1418e82ef: imul rcx, rdx
    rcx = t321;

    // 0x1418e82f3: add rcx, qword ptr [rbp - 0xe0]
    rcx = t322;

    // 0x1418e82fa: imul rcx, qword ptr [rbp - 0x20]
    rcx = v9877;

    // 0x1418e82ff: add rcx, rax
    rcx = t323;

    // 0x1418e8321: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2854;

    // 0x1418e8328: or rsi, r13
    rsi = v9925;

    // 0x1418e832b: mov r14, qword ptr [rbp - 0x40]
    r14 = v6257;

    // 0x1418e832f: or rsi, r14
    rsi = v9927;

    // 0x1418e8332: mov r11, qword ptr [rbp - 0xc8]
    r11 = v5804;

    // 0x1418e8339: or rsi, r11
    rsi = v9936;

    // 0x1418e833c: or rsi, r8
    rsi = v9945;

    // 0x1418e833f: mov rax, qword ptr [rbp - 0xd0]
    rax = v3145;

    // 0x1418e8346: sub rax, rcx
    rax = t324;

    // 0x1418e8353: add rax, rdx
    rax = t325;

    // 0x1418e8356: or rsi, rbx
    rsi = v9952;

    // 0x1418e8359: imul rsi, rax
    rsi = v9971;

    // 0x1418e836a: add rsi, rax
    rsi = t326;

    // 0x1418e8374: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2897;

    // 0x1418e837b: mov r8, qword ptr [rbp - 0x180]
    r8 = v3197;

    // 0x1418e8382: sub rsi, r8
    rsi = v10019;

    // 0x1418e8385: imul rsi, rdi
    rsi = v10023;

    // 0x1418e8389: add rsi, r8
    rsi = v10031;

    // 0x1418e838c: mov r8, rsi
    r8 = v10035;

    // 0x1418e838f: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v3171;

    // 0x1418e83a7: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v3158;

    // 0x1418e83c8: mov r8, qword ptr [rbp - 0x100]
    r8 = v2824;

    // 0x1418e83d3: mov edi, dword ptr [rbp - 0xbc]
    rdi = t327;

    // 0x1418e83d9: and dil, byte ptr [rbp - 1]
    rdi = t328;

    // 0x1418e83dd: and dil, byte ptr [rbp - 0xa0]
    rdi = t329;

    // 0x1418e83e8: mov r10, qword ptr [rbp - 0x138]
    r10 = v6573;

    // 0x1418e83f9: or r10, rdi
    r10 = v10135;

    // 0x1418e8400: imul r10, rsi
    r10 = v10069;

    // 0x1418e8420: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v3184;

    // 0x1418e8427: sub r9, rcx
    r9 = t330;

    // 0x1418e842a: lea rsi, [r9 + rdx]
    rsi = t331;

    // 0x1418e842e: imul rsi, qword ptr [rbp - 0x78]
    rsi = v10205;

    // 0x1418e8433: mov rdi, qword ptr [rbp - 0x150]
    rdi = v4636;

    // 0x1418e843d: sub rdi, rsi
    rdi = t332;

    // 0x1418e8440: add rdi, rdx
    rdi = t333;

    // 0x1418e8443: mov rcx, rdi
    rcx = v10229;

    // 0x1418e8446: mov r10, rdi
    r10 = v10229;

    // 0x1418e844d: sub r9, rsi
    r9 = t334;

    // 0x1418e8450: sub r9, rcx
    r9 = v10245;

    // 0x1418e8453: add r9, rdx
    r9 = t335;

    // 0x1418e8456: add rsi, rax
    rsi = t336;

    // 0x1418e8459: sub r10, rcx
    r10 = v10239;

    // 0x1418e845c: add rsi, rcx
    rsi = v10269;

    // 0x1418e8469: mov r8, qword ptr [rbp - 0x60]
    r8 = v5665;

    // 0x1418e8489: add rcx, r8
    rcx = v10307;

    // 0x1418e8490: sub r8, rcx
    r8 = v10303;

    // 0x1418e849d: add rdx, r8
    rdx = v10329;

    // 0x1418e84a4: sub r8, rdx
    r8 = v10321;

    // 0x1418e84b1: add rdi, r8
    rdi = v10351;

    // 0x1418e84b4: mov r11, r8
    r11 = v10343;

    // 0x1418e84b7: mov r8, rbx
    r8 = v9831;

    // 0x1418e84c2: sub r10, r8
    r10 = v10277;

    // 0x1418e84c5: sub r9, r8
    r9 = v10261;

    // 0x1418e84c8: add rsi, r8
    rsi = v10285;

    // 0x1418e84cf: sub r9, r10
    r9 = v10381;

    // 0x1418e84d2: add rsi, r10
    rsi = v10389;

    // 0x1418e84d5: mov r8, r12
    r8 = v9742;

    // 0x1418e84dc: add rsi, r9
    rsi = v10409;

    // 0x1418e84fe: or r8, r13
    r8 = v9712;

    // 0x1418e8501: sub r11, rdi
    r11 = v10361;

    // 0x1418e850e: add rsi, r11
    rsi = v10478;

    // 0x1418e8515: add rax, qword ptr [rbp - 0xd8]
    rax = v3079;

    // 0x1418e851c: add rax, rcx
    rax = v10492;

    // 0x1418e851f: add rax, rdx
    rax = v10500;

    // 0x1418e8522: add rax, rdi
    rax = v10508;

    // 0x1418e8525: add rax, rsi
    rax = v10516;

    // 0x1418e8535: add rcx, qword ptr [rbp - 0x18]
    rcx = t337;

    // 0x1418e8539: mov r12, r15
    r12 = v9581;

    // 0x1418e8543: pop rbp
    rbp = v2057;

    // 0x14047a7a8: mov rsp, r12
    rsp = v10550;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9516;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9529;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8762;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9553;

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
    r9 = v9748;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9844;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9889;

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
    rbx = v10000;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10043;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10423;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14047a7b8: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t338;
    *(uint8_t*)0x7fff001fee4e = t339;
    *(uint8_t*)0x7fff001fee4d = t340;
    *(uint8_t*)0x7fff001fee4c = t341;
    *(uint8_t*)0x7fff001fee4b = t342;
    *(uint8_t*)0x7fff001fee4a = t343;
    *(uint8_t*)0x7fff001fee49 = t344;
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
    *(uint8_t*)0x7fff001fee77 = t345;
    *(uint8_t*)0x7fff001fee76 = t346;
    *(uint8_t*)0x7fff001fee75 = t347;
    *(uint8_t*)0x7fff001fee74 = t348;
    *(uint8_t*)0x7fff001fee73 = t349;
    *(uint8_t*)0x7fff001fee72 = t350;
    *(uint8_t*)0x7fff001fee71 = t351;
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
    *(uint8_t*)0x7fff001fee97 = t352;
    *(uint8_t*)0x7fff001fee96 = t353;
    *(uint8_t*)0x7fff001fee95 = t354;
    *(uint8_t*)0x7fff001fee94 = t355;
    *(uint8_t*)0x7fff001fee93 = t356;
    *(uint8_t*)0x7fff001fee92 = t357;
    *(uint8_t*)0x7fff001fee91 = t358;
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
    *(uint8_t*)0x7fff001feecf = t359;
    *(uint8_t*)0x7fff001feece = t360;
    *(uint8_t*)0x7fff001feecd = t361;
    *(uint8_t*)0x7fff001feecc = t362;
    *(uint8_t*)0x7fff001feecb = t363;
    *(uint8_t*)0x7fff001feeca = t364;
    *(uint8_t*)0x7fff001feec9 = t365;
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
    *(uint8_t*)0x7fff001fee27 = t366;
    *(uint8_t*)0x7fff001fee26 = t367;
    *(uint8_t*)0x7fff001fee25 = t368;
    *(uint8_t*)0x7fff001fee24 = t369;
    *(uint8_t*)0x7fff001fee23 = t370;
    *(uint8_t*)0x7fff001fee22 = t371;
    *(uint8_t*)0x7fff001fee21 = t372;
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
    *(uint8_t*)0x7fff001fef2f = t373;
    *(uint8_t*)0x7fff001fef2e = t374;
    *(uint8_t*)0x7fff001fef2d = t375;
    *(uint8_t*)0x7fff001fef2c = t376;
    *(uint8_t*)0x7fff001fef2b = t377;
    *(uint8_t*)0x7fff001fef2a = t378;
    *(uint8_t*)0x7fff001fef29 = t379;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t380;
    *(uint8_t*)0x7fff001fef3e = t381;
    *(uint8_t*)0x7fff001fef3d = t382;
    *(uint8_t*)0x7fff001fef3c = t383;
    *(uint8_t*)0x7fff001fef3b = t384;
    *(uint8_t*)0x7fff001fef3a = t385;
    *(uint8_t*)0x7fff001fef39 = t386;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t387;
    *(uint8_t*)0x7fff001fef46 = t388;
    *(uint8_t*)0x7fff001fef45 = t389;
    *(uint8_t*)0x7fff001fef44 = t390;
    *(uint8_t*)0x7fff001fef43 = t391;
    *(uint8_t*)0x7fff001fef42 = t392;
    *(uint8_t*)0x7fff001fef41 = t393;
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
    *(uint8_t*)0x7fff001fef67 = t394;
    *(uint8_t*)0x7fff001fef66 = t395;
    *(uint8_t*)0x7fff001fef65 = t396;
    *(uint8_t*)0x7fff001fef64 = t397;
    *(uint8_t*)0x7fff001fef63 = t398;
    *(uint8_t*)0x7fff001fef62 = t399;
    *(uint8_t*)0x7fff001fef61 = t400;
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
    *(uint8_t*)0x7fff001fef97 = t401;
    *(uint8_t*)0x7fff001fef96 = t402;
    *(uint8_t*)0x7fff001fef95 = t403;
    *(uint8_t*)0x7fff001fef94 = t404;
    *(uint8_t*)0x7fff001fef93 = t405;
    *(uint8_t*)0x7fff001fef92 = t406;
    *(uint8_t*)0x7fff001fef91 = t407;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t408;
    *(uint8_t*)0x7fff001fef9e = t409;
    *(uint8_t*)0x7fff001fef9d = t410;
    *(uint8_t*)0x7fff001fef9c = t411;
    *(uint8_t*)0x7fff001fef9b = t412;
    *(uint8_t*)0x7fff001fef9a = t413;
    *(uint8_t*)0x7fff001fef99 = t414;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t415;
    *(uint8_t*)0x7fff001fefb6 = t416;
    *(uint8_t*)0x7fff001fefb5 = t417;
    *(uint8_t*)0x7fff001fefb4 = t418;
    *(uint8_t*)0x7fff001fefb3 = t419;
    *(uint8_t*)0x7fff001fefb2 = t420;
    *(uint8_t*)0x7fff001fefb1 = t421;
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

    // 0x14048bc69: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426870d2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426870e3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1418e6e01: push rbp
    *(uint8_t*)0x7fff001fee37 = t394;
    *(uint8_t*)0x7fff001fee36 = t395;
    *(uint8_t*)0x7fff001fee35 = t396;
    *(uint8_t*)0x7fff001fee34 = t397;
    *(uint8_t*)0x7fff001fee33 = t398;
    *(uint8_t*)0x7fff001fee32 = t399;
    *(uint8_t*)0x7fff001fee31 = t400;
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
    *(bytes<0>*)<sym> = 0x75274ddaf2ab2969;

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
    *(bytes<0>*)<sym> = 0xf94fc8dd7cac0b85;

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
    *(bytes<0>*)<sym> = 0xf94fc8dd7cac0b86;

    // 0x1418e6e63: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2884;

    // 0x1418e6e7b: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa1ada966046eb0b6;

    // 0x1418e6e81: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2916;

    // 0x1418e6e91: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa1ada966046eb0b5;

    // 0x1418e6e97: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v2946;

    // 0x1418e6eaa: cmp r13, rax
    *(bytes<0>*)<sym> = 0x75274ddaf2ab296a;

    // 0x1418e6ebe: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t422;
    *(uint8_t*)0x7fff001feda6 = t423;
    *(uint8_t*)0x7fff001feda5 = t424;
    *(uint8_t*)0x7fff001feda4 = t425;
    *(uint8_t*)0x7fff001feda3 = t426;
    *(uint8_t*)0x7fff001feda2 = t427;
    *(uint8_t*)0x7fff001feda1 = t428;
    *(uint64_t*)0x7fff001feda0 = v2897;

    // 0x1418e6ed1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t429;
    *(uint8_t*)0x7fff001fedbe = t430;
    *(uint8_t*)0x7fff001fedbd = t431;
    *(uint8_t*)0x7fff001fedbc = t432;
    *(uint8_t*)0x7fff001fedbb = t433;
    *(uint8_t*)0x7fff001fedba = t434;
    *(uint8_t*)0x7fff001fedb9 = t435;
    *(uint64_t*)0x7fff001fedb8 = v3012;

    // 0x1418e6eda: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t436;
    *(uint8_t*)0x7fff001fede6 = t437;
    *(uint8_t*)0x7fff001fede5 = t438;
    *(uint8_t*)0x7fff001fede4 = t439;
    *(uint8_t*)0x7fff001fede3 = t440;
    *(uint8_t*)0x7fff001fede2 = t441;
    *(uint8_t*)0x7fff001fede1 = t442;
    *(uint64_t*)0x7fff001fede0 = v3025;

    // 0x1418e6ee3: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3038;

    // 0x1418e6eec: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t443;
    *(uint8_t*)0x7fff001fee06 = t444;
    *(uint8_t*)0x7fff001fee05 = t445;
    *(uint8_t*)0x7fff001fee04 = t446;
    *(uint8_t*)0x7fff001fee03 = t447;
    *(uint8_t*)0x7fff001fee02 = t448;
    *(uint8_t*)0x7fff001fee01 = t449;
    *(uint64_t*)0x7fff001fee00 = v3051;

    // 0x1418e6ef8: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t450;
    *(uint8_t*)0x7fff001fedee = t451;
    *(uint8_t*)0x7fff001feded = t452;
    *(uint8_t*)0x7fff001fedec = t453;
    *(uint8_t*)0x7fff001fedeb = t454;
    *(uint8_t*)0x7fff001fedea = t455;
    *(uint8_t*)0x7fff001fede9 = t456;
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
    *(uint8_t*)0x7fff001fed7f = t457;
    *(uint8_t*)0x7fff001fed7e = t458;
    *(uint8_t*)0x7fff001fed7d = t459;
    *(uint8_t*)0x7fff001fed7c = t460;
    *(uint8_t*)0x7fff001fed7b = t461;
    *(uint8_t*)0x7fff001fed7a = t462;
    *(uint8_t*)0x7fff001fed79 = t463;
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
    *(uint8_t*)0x7fff001fed57 = t464;
    *(uint8_t*)0x7fff001fed56 = t465;
    *(uint8_t*)0x7fff001fed55 = t466;
    *(uint8_t*)0x7fff001fed54 = t467;
    *(uint8_t*)0x7fff001fed53 = t468;
    *(uint8_t*)0x7fff001fed52 = t469;
    *(uint8_t*)0x7fff001fed51 = t470;
    *(uint64_t*)0x7fff001fed50 = v3118;

    // 0x1418e6f40: mov eax, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t471;

    // 0x1418e6f48: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t472;
    *(uint8_t*)0x7fff001fec9e = t473;
    *(uint8_t*)0x7fff001fec9d = t474;
    *(uint8_t*)0x7fff001fec9c = t475;
    *(uint8_t*)0x7fff001fec9b = t398;
    *(uint8_t*)0x7fff001fec9a = t399;
    *(uint8_t*)0x7fff001fec99 = t400;
    *(uint64_t*)0x7fff001fec98 = v3132;

    // 0x1418e6f57: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t476;
    *(uint8_t*)0x7fff001fed66 = t477;
    *(uint8_t*)0x7fff001fed65 = t478;
    *(uint8_t*)0x7fff001fed64 = t479;
    *(uint8_t*)0x7fff001fed63 = t480;
    *(uint8_t*)0x7fff001fed62 = t481;
    *(uint8_t*)0x7fff001fed61 = t482;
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
    *(uint8_t*)0x7fff001fec87 = t483;
    *(uint8_t*)0x7fff001fec86 = t484;
    *(uint8_t*)0x7fff001fec85 = t485;
    *(uint8_t*)0x7fff001fec84 = t486;
    *(uint8_t*)0x7fff001fec83 = t487;
    *(uint8_t*)0x7fff001fec82 = t488;
    *(uint8_t*)0x7fff001fec81 = t489;
    *(uint64_t*)0x7fff001fec80 = v3184;

    // 0x1418e6f9c: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0xec;
    *(uint8_t*)0x7fff001fecde = 0x15;
    *(uint8_t*)0x7fff001fecdd = 0x5f;
    *(uint8_t*)0x7fff001fecdc = 0xf2;
    *(uint8_t*)0x7fff001fecdb = 0xf8;
    *(uint8_t*)0x7fff001fecda = 0x42;
    *(uint8_t*)0x7fff001fecd9 = 0x51;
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
    *(uint8_t*)0x7fff001fecd7 = 0x96;
    *(uint8_t*)0x7fff001fecd6 = 0x9a;
    *(uint8_t*)0x7fff001fecd5 = 0xbb;
    *(uint8_t*)0x7fff001fecd4 = 0xa0;
    *(uint8_t*)0x7fff001fecd3 = 0x30;
    *(uint8_t*)0x7fff001fecd2 = 0xc6;
    *(uint8_t*)0x7fff001fecd1 = 0xe6;
    *(uint64_t*)0x7fff001fecd0 = v3240;

    // 0x1418e7005: mov qword ptr [rdx + r11], r8
    *(uint8_t*)0x7fff001fec67 = t476;
    *(uint8_t*)0x7fff001fec66 = t477;
    *(uint8_t*)0x7fff001fec65 = t478;
    *(uint8_t*)0x7fff001fec64 = t479;
    *(uint8_t*)0x7fff001fec63 = t480;
    *(uint8_t*)0x7fff001fec62 = t481;
    *(uint8_t*)0x7fff001fec61 = t482;
    *(uint64_t*)0x7fff001fec60 = v3145;

    // 0x1418e7039: mov dword ptr [rdx + r11], ecx
    *(uint32_t*)0x7fff001fec60 = 0xddd8f8ba;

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
    *(uint8_t*)0x7fff001feca7 = 0x79;
    *(uint8_t*)0x7fff001feca6 = 0x96;
    *(uint8_t*)0x7fff001feca5 = 0xf4;
    *(uint8_t*)0x7fff001feca4 = 0x13;
    *(uint8_t*)0x7fff001feca3 = 0x8b;
    *(uint8_t*)0x7fff001feca2 = 0x42;
    *(uint8_t*)0x7fff001feca1 = 0xca;
    *(uint64_t*)0x7fff001feca0 = v3501;

    // 0x1418e70b1: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xb8;
    *(uint8_t*)0x7fff001fed46 = 0x9e;
    *(uint8_t*)0x7fff001fed45 = 0x64;
    *(uint8_t*)0x7fff001fed44 = 0x62;
    *(uint8_t*)0x7fff001fed43 = 0xd6;
    *(uint8_t*)0x7fff001fed42 = 0xa7;
    *(uint8_t*)0x7fff001fed41 = 0x9;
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
    *(uint8_t*)0x7fff001fec67 = t490;
    *(uint8_t*)0x7fff001fec66 = t491;
    *(uint8_t*)0x7fff001fec65 = t492;
    *(uint8_t*)0x7fff001fec64 = t493;
    *(uint8_t*)0x7fff001fec63 = t494;
    *(uint8_t*)0x7fff001fec62 = t495;
    *(uint8_t*)0x7fff001fec61 = t496;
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
    *(uint8_t*)0x7fff001fec67 = 0xb8;
    *(uint8_t*)0x7fff001fec66 = 0x9e;
    *(uint8_t*)0x7fff001fec65 = 0x64;
    *(uint8_t*)0x7fff001fec64 = 0x62;
    *(uint8_t*)0x7fff001fec63 = 0xd6;
    *(uint8_t*)0x7fff001fec62 = 0xa7;
    *(uint8_t*)0x7fff001fec61 = 0x9;
    *(uint128_t*)0x7fff001fec60 = 0xffffffffffffffffb89e6462d6a70972;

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
    *(uint8_t*)0x7fff001feddf = 0xb8;
    *(uint8_t*)0x7fff001fedde = 0x9e;
    *(uint8_t*)0x7fff001feddd = 0x64;
    *(uint8_t*)0x7fff001feddc = 0x62;
    *(uint8_t*)0x7fff001feddb = 0xd6;
    *(uint8_t*)0x7fff001fedda = 0xa7;
    *(uint8_t*)0x7fff001fedd9 = 0x9;
    *(uint64_t*)0x7fff001fedd8 = v4458;

    // 0x1418e739d: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v4393;

    // 0x1418e73d6: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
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
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4989;

    // 0x1418e7540: mov ecx, esi
    *(bytes<0>*)<sym> = t497;

    // 0x1418e756f: mov ecx, esi
    *(bytes<0>*)<sym> = t498;

    // 0x1418e75ae: mov ecx, esi
    *(bytes<0>*)<sym> = t499;

    // 0x1418e75f0: mov ecx, esi
    *(bytes<0>*)<sym> = t500;

    // 0x1418e7639: mov ecx, esi
    *(bytes<0>*)<sym> = t501;

    // 0x1418e7654: cmp r10, rax
    *(bytes<0>*)<sym> = t502;

    // 0x1418e7690: mov ecx, esi
    *(bytes<0>*)<sym> = t503;

    // 0x1418e7695: and r9d, r11d
    *(bytes<0>*)<sym> = t504;

    // 0x1418e7698: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t505;
    *(uint8_t*)0x7fff001fedce = t506;
    *(uint8_t*)0x7fff001fedcd = t507;
    *(uint8_t*)0x7fff001fedcc = t508;
    *(uint8_t*)0x7fff001fedcb = t509;
    *(uint8_t*)0x7fff001fedca = t510;
    *(uint8_t*)0x7fff001fedc9 = t511;
    *(uint64_t*)0x7fff001fedc8 = v5467;

    // 0x1418e76c9: mov ecx, esi
    *(bytes<0>*)<sym> = t512;

    // 0x1418e770b: mov ecx, esi
    *(bytes<0>*)<sym> = t513;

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
    *(bytes<0>*)<sym> = t514;

    // 0x1418e77a6: cmp r14, rax
    *(bytes<0>*)<sym> = t515;

    // 0x1418e77ba: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5804;

    // 0x1418e77e4: mov ecx, esi
    *(bytes<0>*)<sym> = t516;

    // 0x1418e78ba: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x5c;
    *(uint8_t*)0x7fff001fed06 = 0xcb;
    *(uint8_t*)0x7fff001fed05 = 0x94;
    *(uint8_t*)0x7fff001fed04 = 0x17;
    *(uint8_t*)0x7fff001fed03 = 0xc9;
    *(uint8_t*)0x7fff001fed02 = 0x68;
    *(uint8_t*)0x7fff001fed01 = 0x8c;
    *(uint64_t*)0x7fff001fed00 = v6096;

    // 0x1418e7900: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xf8;
    *(uint8_t*)0x7fff001fed0e = 0x5a;
    *(uint8_t*)0x7fff001fed0d = 0x2f;
    *(uint8_t*)0x7fff001fed0c = 0x31;
    *(uint8_t*)0x7fff001fed0b = 0xab;
    *(uint8_t*)0x7fff001fed0a = 0x33;
    *(uint8_t*)0x7fff001fed09 = 0xa9;
    *(uint64_t*)0x7fff001fed08 = v6180;

    // 0x1418e791e: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0xe;
    *(uint8_t*)0x7fff001fed16 = 0xf9;
    *(uint8_t*)0x7fff001fed15 = 0x74;
    *(uint8_t*)0x7fff001fed14 = 0x34;
    *(uint8_t*)0x7fff001fed13 = 0xa0;
    *(uint8_t*)0x7fff001fed12 = 0xe2;
    *(uint8_t*)0x7fff001fed11 = 0x44;
    *(uint64_t*)0x7fff001fed10 = v6218;

    // 0x1418e793e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6257;

    // 0x1418e7946: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v6270;

    // 0x1418e795e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6312;

    // 0x1418e79ac: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x49;
    *(uint8_t*)0x7fff001fedae = 0xe5;
    *(uint8_t*)0x7fff001fedad = 0xc5;
    *(uint8_t*)0x7fff001fedac = 0x59;
    *(uint8_t*)0x7fff001fedab = 0xa9;
    *(uint8_t*)0x7fff001fedaa = 0xae;
    *(uint8_t*)0x7fff001feda9 = 0xda;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x1418e79bf: mov ecx, edx
    *(bytes<0>*)<sym> = t517;

    // 0x1418e79ed: mov ecx, edx
    *(bytes<0>*)<sym> = t518;

    // 0x1418e7a0d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6521;

    // 0x1418e7a15: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v6534;

    // 0x1418e7a28: cmp r12, rcx
    *(bytes<0>*)<sym> = t519;

    // 0x1418e7a31: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6573;

    // 0x1418e7a5e: mov ecx, edx
    *(bytes<0>*)<sym> = t520;

    // 0x1418e7a77: cmp r15, rcx
    *(bytes<0>*)<sym> = t521;

    // 0x1418e7a7d: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t522;
    *(uint8_t*)0x7fff001fee2f = t522;

    // 0x1418e7aa6: mov ecx, edx
    *(bytes<0>*)<sym> = t523;

    // 0x1418e7ab2: mov r11d, r12d
    *(bytes<0>*)<sym> = t524;

    // 0x1418e7aca: cmp r15, rcx
    *(bytes<0>*)<sym> = t525;

    // 0x1418e7ad0: mov ebx, edx
    *(bytes<0>*)<sym> = t526;

    // 0x1418e7ad2: mov dword ptr [rbp - 0xbc], edx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = t527;
    *(uint32_t*)0x7fff001fed74 = t526;

    // 0x1418e7af8: mov ecx, edx
    *(bytes<0>*)<sym> = t528;

    // 0x1418e7b4b: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6931;

    // 0x1418e7b56: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t529;
    *(uint8_t*)0x7fff001fee1e = t530;
    *(uint8_t*)0x7fff001fee1d = t531;
    *(uint8_t*)0x7fff001fee1c = t532;
    *(uint8_t*)0x7fff001fee1b = t533;
    *(uint8_t*)0x7fff001fee1a = t534;
    *(uint8_t*)0x7fff001fee19 = t535;
    *(uint64_t*)0x7fff001fee18 = v6953;

    // 0x1418e7b7c: mov esi, r10d
    *(bytes<0>*)<sym> = t536;

    // 0x1418e7b7f: and esi, ebx
    *(bytes<0>*)<sym> = t537;

    // 0x1418e7b87: mov ecx, r10d
    *(bytes<0>*)<sym> = t536;

    // 0x1418e7b8a: and ecx, r8d
    *(bytes<0>*)<sym> = t538;

    // 0x1418e7b8d: add ecx, ecx
    *(bytes<0>*)<sym> = t539;

    // 0x1418e7b8f: add r8d, r10d
    *(bytes<0>*)<sym> = t540;

    // 0x1418e7b92: and r8d, ebx
    *(bytes<0>*)<sym> = t541;

    // 0x1418e7b95: neg ecx
    *(bytes<0>*)<sym> = t542;

    // 0x1418e7b97: lea r14d, [r10 + rcx]
    *(bytes<0>*)<sym> = t543;

    // 0x1418e7b9b: add r14d, 0x9196c7
    *(bytes<0>*)<sym> = t544;

    // 0x1418e7ba2: and r14d, ebx
    *(bytes<0>*)<sym> = t545;

    // 0x1418e7bac: mov edx, ecx
    *(bytes<0>*)<sym> = t546;

    // 0x1418e7bae: and edx, ebx
    *(bytes<0>*)<sym> = t547;

    // 0x1418e7bba: and edi, 0x134e3ea
    *(bytes<0>*)<sym> = t548;

    // 0x1418e7bc3: cmp r14d, r8d
    *(bytes<0>*)<sym> = t549;

    // 0x1418e7bca: cmp r8d, esi
    *(bytes<0>*)<sym> = t550;

    // 0x1418e7bcd: adc ecx, 0x19a71f5
    *(bytes<0>*)<sym> = t551;

    // 0x1418e7bd5: sub esi, edi
    *(bytes<0>*)<sym> = t552;

    // 0x1418e7bd7: sub esi, r10d
    *(bytes<0>*)<sym> = t553;

    // 0x1418e7be4: and r8d, ebx
    *(bytes<0>*)<sym> = t554;

    // 0x1418e7bf2: and r11d, 0x3af9
    *(bytes<0>*)<sym> = t555;

    // 0x1418e7bf9: and ecx, ebx
    *(bytes<0>*)<sym> = t556;

    // 0x1418e7bfb: or edi, r10d
    *(bytes<0>*)<sym> = t557;

    // 0x1418e7bfe: neg edi
    *(bytes<0>*)<sym> = t558;

    // 0x1418e7c03: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t559;

    // 0x1418e7c0d: and r15d, r10d
    *(bytes<0>*)<sym> = t560;

    // 0x1418e7c12: cmp r8d, ecx
    *(bytes<0>*)<sym> = t561;

    // 0x1418e7c19: or edi, r15d
    *(bytes<0>*)<sym> = t562;

    // 0x1418e7c1c: add edi, r11d
    *(bytes<0>*)<sym> = t563;

    // 0x1418e7c1f: cmp ecx, edx
    *(bytes<0>*)<sym> = t564;

    // 0x1418e7c25: sub esi, edi
    *(bytes<0>*)<sym> = t565;

    // 0x1418e7c27: add esi, 0x3d7c
    *(bytes<0>*)<sym> = t566;

    // 0x1418e7cf4: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t567;
    *(uint8_t*)0x7fff001fedce = t568;
    *(uint8_t*)0x7fff001fedcd = t569;
    *(uint8_t*)0x7fff001fedcc = t570;
    *(uint8_t*)0x7fff001fedcb = t571;
    *(uint8_t*)0x7fff001fedca = t572;
    *(uint8_t*)0x7fff001fedc9 = t573;
    *(uint64_t*)0x7fff001fedc8 = v7639;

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
    *(uint64_t*)0x7fff001fedc0 = v8070;

    // 0x1418e7e27: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8101;

    // 0x1418e7e4d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t574;
    *(uint8_t*)0x7fff001fede6 = t575;
    *(uint8_t*)0x7fff001fede5 = t576;
    *(uint8_t*)0x7fff001fede4 = t577;
    *(uint8_t*)0x7fff001fede3 = t578;
    *(uint8_t*)0x7fff001fede2 = t579;
    *(uint8_t*)0x7fff001fede1 = t580;
    *(uint64_t*)0x7fff001fede0 = v8165;

    // 0x1418e7e55: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8184;

    // 0x1418e7e63: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t581;
    *(uint8_t*)0x7fff001fed1e = t582;
    *(uint8_t*)0x7fff001fed1d = t583;
    *(uint8_t*)0x7fff001fed1c = t584;
    *(uint8_t*)0x7fff001fed1b = t585;
    *(uint8_t*)0x7fff001fed1a = t586;
    *(uint8_t*)0x7fff001fed19 = t587;
    *(uint64_t*)0x7fff001fed18 = v8201;

    // 0x1418e7e73: mov ecx, eax
    *(bytes<0>*)<sym> = t588;

    // 0x1418e7e75: and ecx, edx
    *(bytes<0>*)<sym> = t589;

    // 0x1418e7e77: add ecx, ecx
    *(bytes<0>*)<sym> = t590;

    // 0x1418e7e79: lea r8d, [rax + rdx]
    *(bytes<0>*)<sym> = t591;

    // 0x1418e7e82: and r8d, ebx
    *(bytes<0>*)<sym> = t592;

    // 0x1418e7e85: neg ecx
    *(bytes<0>*)<sym> = t593;

    // 0x1418e7e87: add ecx, eax
    *(bytes<0>*)<sym> = t594;

    // 0x1418e7e89: add ecx, 0xdf44dc9
    *(bytes<0>*)<sym> = t595;

    // 0x1418e7e8f: and ecx, ebx
    *(bytes<0>*)<sym> = t596;

    // 0x1418e7e9f: and esi, 0x11c4274c
    *(bytes<0>*)<sym> = t597;

    // 0x1418e7ea8: cmp r8d, edx
    *(bytes<0>*)<sym> = t598;

    // 0x1418e7eb1: cmp ecx, r8d
    *(bytes<0>*)<sym> = t599;

    // 0x1418e7eb7: add r12d, r11d
    *(bytes<0>*)<sym> = t600;

    // 0x1418e7ec0: lea r15d, [r12 + r9]
    *(bytes<0>*)<sym> = t601;

    // 0x1418e7ec7: sub r15d, esi
    *(bytes<0>*)<sym> = t602;

    // 0x1418e7eca: sub r15d, edx
    *(bytes<0>*)<sym> = t603;

    // 0x1418e7ed7: and r8d, ebx
    *(bytes<0>*)<sym> = t604;

    // 0x1418e7eda: and r13d, ebx
    *(bytes<0>*)<sym> = t605;

    // 0x1418e7eea: test r12d, 0x1fffffff
    *(bytes<0>*)<sym> = t606;

    // 0x1418e7ef8: cmp r8d, r9d
    *(bytes<0>*)<sym> = t607;

    // 0x1418e7f02: cmp r13d, r8d
    *(bytes<0>*)<sym> = t608;

    // 0x1418e7f09: or esi, edx
    *(bytes<0>*)<sym> = t609;

    // 0x1418e7f0b: neg esi
    *(bytes<0>*)<sym> = t610;

    // 0x1418e7f0d: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t611;

    // 0x1418e7f29: movzx edx, r9b
    *(bytes<0>*)<sym> = t612;
    *(bytes<0>*)<sym> = t613;

    // 0x1418e7f4b: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8587;

    // 0x1418e7f64: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t614;
    *(uint8_t*)0x7fff001fee06 = t615;
    *(uint8_t*)0x7fff001fee05 = t616;
    *(uint8_t*)0x7fff001fee04 = t617;
    *(uint8_t*)0x7fff001fee03 = t618;
    *(uint8_t*)0x7fff001fee02 = t619;
    *(uint8_t*)0x7fff001fee01 = t620;
    *(uint64_t*)0x7fff001fee00 = v8626;

    // 0x1418e7f9b: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t621;
    *(uint8_t*)0x7fff001fede6 = t622;
    *(uint8_t*)0x7fff001fede5 = t623;
    *(uint8_t*)0x7fff001fede4 = t624;
    *(uint8_t*)0x7fff001fede3 = t625;
    *(uint8_t*)0x7fff001fede2 = t626;
    *(uint8_t*)0x7fff001fede1 = t627;
    *(uint64_t*)0x7fff001fede0 = v8709;

    // 0x1418e7fe4: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8781;

    // 0x1418e800e: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8832;

    // 0x1418e8031: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v8866;

    // 0x1418e8052: cmp edi, eax
    *(bytes<0>*)<sym> = 0xffe70972;

    // 0x1418e805f: cmp esi, edi
    *(bytes<0>*)<sym> = 0x1;

    // 0x1418e807c: mov qword ptr [rsi + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v8952;

    // 0x1418e80ae: test ebx, 0x3fffff
    *(bytes<0>*)<sym> = 0x118b5b;

    // 0x1418e80c4: cmp edx, r12d
    *(bytes<0>*)<sym> = 0xffd18b5b;

    // 0x1418e80cd: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418e8107: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t628;
    *(uint8_t*)0x7fff001fed7e = t629;
    *(uint8_t*)0x7fff001fed7d = t630;
    *(uint8_t*)0x7fff001fed7c = t631;
    *(uint8_t*)0x7fff001fed7b = t632;
    *(uint8_t*)0x7fff001fed7a = t633;
    *(uint8_t*)0x7fff001fed79 = t634;
    *(uint64_t*)0x7fff001fed78 = v9185;

    // 0x1418e8136: mov eax, edx
    *(bytes<0>*)<sym> = t635;

    // 0x1418e8138: or eax, r10d
    *(bytes<0>*)<sym> = t636;

    // 0x1418e813b: lea r12d, [r10 + rdx]
    *(bytes<0>*)<sym> = t637;

    // 0x1418e8142: sub r12d, eax
    *(bytes<0>*)<sym> = t638;

    // 0x1418e814a: mov ecx, edx
    *(bytes<0>*)<sym> = t635;

    // 0x1418e8151: and ecx, ebx
    *(bytes<0>*)<sym> = t639;

    // 0x1418e8153: and edi, ebx
    *(bytes<0>*)<sym> = t640;

    // 0x1418e8155: and r12d, ebx
    *(bytes<0>*)<sym> = t641;

    // 0x1418e8162: mov r9d, eax
    *(bytes<0>*)<sym> = t642;

    // 0x1418e8165: and r9d, ebx
    *(bytes<0>*)<sym> = t643;

    // 0x1418e816f: lea r8d, [rax + r13]
    *(bytes<0>*)<sym> = t644;

    // 0x1418e8173: or eax, r13d
    *(bytes<0>*)<sym> = t645;

    // 0x1418e8178: cmp ecx, edi
    *(bytes<0>*)<sym> = t646;

    // 0x1418e817f: cmp r12d, edi
    *(bytes<0>*)<sym> = t647;

    // 0x1418e8185: add r8d, edx
    *(bytes<0>*)<sym> = t648;

    // 0x1418e818b: and edi, ebx
    *(bytes<0>*)<sym> = t649;

    // 0x1418e818d: sub r8d, eax
    *(bytes<0>*)<sym> = t650;

    // 0x1418e8190: sub r8d, ecx
    *(bytes<0>*)<sym> = t651;

    // 0x1418e8193: and ebx, r8d
    *(bytes<0>*)<sym> = t652;

    // 0x1418e81ae: cmp r9d, edi
    *(bytes<0>*)<sym> = t653;

    // 0x1418e81b5: add r13d, edx
    *(bytes<0>*)<sym> = t654;

    // 0x1418e81b8: test r13d, 0x1fffffff
    *(bytes<0>*)<sym> = t655;

    // 0x1418e81c9: cmp ebx, edi
    *(bytes<0>*)<sym> = t656;

    // 0x1418e81d6: mov qword ptr [r9], rdi
    *(uint8_t*)0x7fff001fee47 = t657;
    *(uint8_t*)0x7fff001fee46 = t658;
    *(uint8_t*)0x7fff001fee45 = t659;
    *(uint8_t*)0x7fff001fee44 = t660;
    *(uint8_t*)0x7fff001fee43 = t661;
    *(uint8_t*)0x7fff001fee42 = t662;
    *(uint8_t*)0x7fff001fee41 = t663;
    *(uint64_t*)0x7fff001fee40 = v9503;

    // 0x1418e81dd: mov qword ptr [r9 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t664;
    *(uint8_t*)0x7fff001fee4e = t665;
    *(uint8_t*)0x7fff001fee4d = t666;
    *(uint8_t*)0x7fff001fee4c = t667;
    *(uint8_t*)0x7fff001fee4b = t668;
    *(uint8_t*)0x7fff001fee4a = t669;
    *(uint8_t*)0x7fff001fee49 = t670;
    *(uint64_t*)0x7fff001fee48 = v9516;

    // 0x1418e81e5: mov qword ptr [r9 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t671;
    *(uint8_t*)0x7fff001fee76 = t672;
    *(uint8_t*)0x7fff001fee75 = t673;
    *(uint8_t*)0x7fff001fee74 = t674;
    *(uint8_t*)0x7fff001fee73 = t675;
    *(uint8_t*)0x7fff001fee72 = t676;
    *(uint8_t*)0x7fff001fee71 = t677;
    *(uint64_t*)0x7fff001fee70 = v9529;

    // 0x1418e81e9: mov qword ptr [r9 + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8762;

    // 0x1418e81f1: mov qword ptr [r9 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t678;
    *(uint8_t*)0x7fff001fee96 = t679;
    *(uint8_t*)0x7fff001fee95 = t680;
    *(uint8_t*)0x7fff001fee94 = t681;
    *(uint8_t*)0x7fff001fee93 = t682;
    *(uint8_t*)0x7fff001fee92 = t683;
    *(uint8_t*)0x7fff001fee91 = t684;
    *(uint64_t*)0x7fff001fee90 = v9553;

    // 0x1418e81fd: mov qword ptr [r9 + 0xa8], rbx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9568;

    // 0x1418e8207: add eax, ecx
    *(bytes<0>*)<sym> = t685;

    // 0x1418e8209: neg eax
    *(bytes<0>*)<sym> = t686;

    // 0x1418e820b: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t687;

    // 0x1418e8231: movzx eax, r10b
    *(bytes<0>*)<sym> = t688;
    *(bytes<0>*)<sym> = t689;

    // 0x1418e826c: mov qword ptr [r9 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t690;
    *(uint8_t*)0x7fff001fef2e = t691;
    *(uint8_t*)0x7fff001fef2d = t692;
    *(uint8_t*)0x7fff001fef2c = t693;
    *(uint8_t*)0x7fff001fef2b = t694;
    *(uint8_t*)0x7fff001fef2a = t695;
    *(uint8_t*)0x7fff001fef29 = t696;
    *(uint64_t*)0x7fff001fef28 = v9748;

    // 0x1418e82c9: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9844;

    // 0x1418e8302: mov qword ptr [r9 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t697;
    *(uint8_t*)0x7fff001fef46 = t698;
    *(uint8_t*)0x7fff001fef45 = t699;
    *(uint8_t*)0x7fff001fef44 = t700;
    *(uint8_t*)0x7fff001fef43 = t701;
    *(uint8_t*)0x7fff001fef42 = t702;
    *(uint8_t*)0x7fff001fef41 = t703;
    *(uint64_t*)0x7fff001fef40 = v9889;

    // 0x1418e836d: mov qword ptr [r9 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t704;
    *(uint8_t*)0x7fff001fef96 = t705;
    *(uint8_t*)0x7fff001fef95 = t706;
    *(uint8_t*)0x7fff001fef94 = t707;
    *(uint8_t*)0x7fff001fef93 = t708;
    *(uint8_t*)0x7fff001fef92 = t709;
    *(uint8_t*)0x7fff001fef91 = t710;
    *(uint64_t*)0x7fff001fef90 = v10000;

    // 0x1418e83c1: mov qword ptr [r15 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t711;
    *(uint8_t*)0x7fff001fef9e = t712;
    *(uint8_t*)0x7fff001fef9d = t713;
    *(uint8_t*)0x7fff001fef9c = t714;
    *(uint8_t*)0x7fff001fef9b = t715;
    *(uint8_t*)0x7fff001fef9a = t716;
    *(uint8_t*)0x7fff001fef99 = t717;
    *(uint64_t*)0x7fff001fef98 = v10043;

    // 0x1418e83d3: mov edi, dword ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = t526;

    // 0x1418e8412: mov qword ptr [r15 + 0x168], r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v10165;

    // 0x1418e8419: mov qword ptr [r15 + 0x160], r10
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v10157;

    // 0x1418e84df: mov qword ptr [r15 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t718;
    *(uint8_t*)0x7fff001fefb6 = t719;
    *(uint8_t*)0x7fff001fefb5 = t720;
    *(uint8_t*)0x7fff001fefb4 = t721;
    *(uint8_t*)0x7fff001fefb3 = t722;
    *(uint8_t*)0x7fff001fefb2 = t723;
    *(uint8_t*)0x7fff001fefb1 = t724;
    *(uint64_t*)0x7fff001fefb0 = v10423;

    // 0x1418e84f7: mov qword ptr [r15 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0xf4;
    *(uint8_t*)0x7fff001fefde = 0x8c;
    *(uint8_t*)0x7fff001fefdd = 0xa;
    *(uint8_t*)0x7fff001fefdc = 0x23;
    *(uint8_t*)0x7fff001fefdb = 0x16;
    *(uint8_t*)0x7fff001fefda = 0x6c;
    *(uint8_t*)0x7fff001fefd9 = 0x53;
    *(uint64_t*)0x7fff001fefd8 = v10444;

    // 0x14047a7ab: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xa7;
    *(uint64_t*)0x7fff001fee38 = 0x14047a7b0;

    // 0x14047a7b8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xa7;
    *(uint64_t*)0x7fff001feff8 = 0x14047a7bc;

    // 0x132a: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
