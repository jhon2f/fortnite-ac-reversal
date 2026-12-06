# Devirtualized pseudocode — chain driver_1403d7dfb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d7dfb` |
| seed | `0x29a44336923dddfe` |
| insns_emulated | `3988` |
| expected_insns | `1485` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfdbebec25ab01638` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1411 |
| raw mem_writes | 6377 |
| stmts after lifting | 3060 |
| constant-only writes before fold | 1498 |
| constant-only writes after fold  | 1498 |
| byte-stores coalesced | 148 |
| stmts killed by DCE | 814 |
| CSE duplicate RHS avoided | 87 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.64 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x3a8cf1c456dfa29d
   rdx = 0x0
   r12 = 0x7fff001ff0e8
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xfdbebec25ab0163a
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
   t11 = (v4594 + v4602)
   t12 = (v4586 - v4602)
   t13 = (v4622 + v4614)
   t14 = (v5012 ^ v5008)
   t15 = (v5014 * v5008)
   t16 = (v5025 >> 0x3c)
   t17 = (v5051 >> 0x1a)
   t18 = zext<?>(v5062)
   t19 = (v5055 >> (zext<64>(extract<7:0>(v5027)) & 0x3f))
   t20 = (v5065 ^ v5021)
   t21 = (v5072 * v5008)
   t22 = (v5085 ^ v5083)
   t23 = (v5087 * v5083)
   t24 = (v5098 >> 0x3c)
   t25 = (v5107 >> 0x1a)
   t26 = zext<?>(v5118)
   t27 = (v5111 >> (zext<64>(extract<7:0>(v5100)) & 0x3f))
   t28 = (v5121 ^ v5094)
   t29 = (v5128 * v5083)
   t30 = (v5079 ^ v5135)
   t31 = (v5146 + v5139)
   t32 = (v5158 ^ v5156)
   t33 = (v5160 * v5156)
   t34 = (v5171 >> 0x3c)
   t35 = (v5180 >> 0x1a)
   t36 = zext<?>(v5191)
   t37 = (v5184 >> (zext<64>(extract<7:0>(v5173)) & 0x3f))
   t38 = (v5194 ^ v5167)
   t39 = (v5201 * v5156)
   t40 = (v5208 ^ v5135)
   t41 = (v5219 ^ v5212)
   t42 = (v5230 ^ v5228)
   t43 = (v5234 * v5228)
   t44 = (v5245 >> 0x3c)
   t45 = (v5254 >> 0x1a)
   t46 = zext<?>(v5265)
   t47 = (v5258 >> (zext<64>(extract<7:0>(v5247)) & 0x3f))
   t48 = (v5268 ^ v5241)
   t49 = (v5275 * v5228)
   t50 = (v5282 ^ v5135)
   t51 = (v5293 ^ v5286)
   t52 = (v5295 | v5221)
   t53 = concat(0x0, ((v5314 == 1) ? 0x1 : 0x0))
   t54 = (v5320 ^ v5318)
   t55 = (v5322 * v5318)
   t56 = (v5333 >> 0x3c)
   t57 = (v5342 >> 0x1a)
   t58 = zext<?>(v5353)
   t59 = (v5346 >> (zext<64>(extract<7:0>(v5335)) & 0x3f))
   t60 = (v5356 ^ v5329)
   t61 = (v5363 * v5318)
   t62 = (v5370 ^ v5135)
   t63 = concat(0x0, ((v5396 == 1) ? 0x1 : 0x0))
   t64 = (v5406 ^ v5402)
   t65 = (v5408 * v5402)
   t66 = (v5419 >> 0x3c)
   t67 = (v5445 >> 0x1c)
   t68 = zext<?>(v5456)
   t69 = (v5449 >> (zext<64>(extract<7:0>(v5421)) & 0x3f))
   t70 = zext<?>(v5466)
   t71 = (v5459 ^ v5415)
   t72 = (v5485 * v5402)
   t73 = (v5498 ^ v5496)
   t74 = (v5502 * v5496)
   t75 = (v5513 >> 0x3c)
   t76 = (v5522 >> 0x1c)
   t77 = zext<?>(v5533)
   t78 = (v5526 >> (zext<64>(extract<7:0>(v5515)) & 0x3f))
   t79 = (v5536 ^ v5509)
   t80 = (v5543 * v5496)
   t81 = (v5550 ^ v5492)
   t82 = (v5561 ^ v5554)
   t83 = (v5572 ^ v5570)
   t84 = (v5576 * v5570)
   t85 = (v5587 >> 0x3c)
   t86 = (v5596 >> 0x1c)
   t87 = zext<?>(v5607)
   t88 = (v5600 >> (zext<64>(extract<7:0>(v5589)) & 0x3f))
   t89 = (v5610 ^ v5583)
   t90 = (v5617 * v5570)
   t91 = (v5624 ^ v5492)
   t92 = (v5635 ^ v5628)
   t93 = (v5148 * v5467)
   t94 = (v5683 - v5644)
   t95 = (v5685 + 0x11496)
   t96 = (v5637 | v5563)
   t97 = concat(extract<63:8>(v5563), ((v5710 == 1) ? 0x1 : 0x0))
   t98 = (v5716 ^ v5714)
   t99 = (v5720 * v5714)
  t100 = (v5731 >> 0x3c)
  t101 = (v5740 >> 0x1c)
  t102 = zext<?>(v5751)
  t103 = (v5744 >> (zext<64>(extract<7:0>(v5733)) & 0x3f))
  t104 = (v5754 ^ v5727)
  t105 = (v5761 * v5714)
  t106 = concat(0x0, (0x1 & ((v5710 == 1) ? 0x1 : 0x0)))
  t107 = (v5768 ^ v5492)
  t108 = concat(0x0, ((v5796 == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v5803)
  t110 = zext<?>(v5806)
  t111 = (v5829 ^ v5827)
  t112 = (v5831 * v5827)
  t113 = (v5842 >> 0x3c)
  t114 = (v5851 >> 0x1c)
  t115 = zext<?>(v5862)
  t116 = (v5855 >> (zext<64>(extract<7:0>(v5844)) & 0x3f))
  t117 = (v5865 ^ v5838)
  t118 = (v5872 * v5827)
  t119 = (v5879 ^ v5492)
  t120 = (v5701 + v5644)
  t121 = (v5883 - v5890)
  t122 = (v5906 + v5898)
  t123 = (v5908 * v5814)
  t124 = (v5916 + v5890)
  t125 = concat(extract<63:8>(v5814), 0x5a)
  t126 = zext<?>(v5958)
  t127 = zext<?>(v6012)
  t128 = zext<?>(v6015)
  t129 = zext<?>(v6082)
  t130 = (v6254 - v5920)
  t131 = (v5920 + v6277)
  t132 = (v6339 - v6337)
  t133 = (v6337 + v6349)
  t134 = (v6361 - v6353)
  t135 = (v6377 ^ v6373)
  t136 = (v6379 * v6373)
  t137 = (v6390 >> 0x3c)
  t138 = (v6427 >> 0x20)
  t139 = zext<?>(v6438)
  t140 = (v6431 >> (zext<64>(extract<7:0>(v6392)) & 0x3f))
  t141 = (v6441 ^ v6386)
  t142 = (v6457 ^ v6455)
  t143 = (v6461 * v6455)
  t144 = (v6472 >> 0x3c)
  t145 = (v6481 >> 0x20)
  t146 = zext<?>(v6492)
  t147 = (v6485 >> (zext<64>(extract<7:0>(v6474)) & 0x3f))
  t148 = (v6448 * v6373)
  t149 = (v6495 ^ v6468)
  t150 = (v6506 * v6455)
  t151 = (v6513 ^ v6502)
  t152 = concat(0x0, ((v6578 == 1) ? 0x1 : 0x0))
  t153 = (v6597 ^ v6595)
  t154 = (v6601 * v6595)
  t155 = (v6612 >> 0x3c)
  t156 = (v6621 >> 0x20)
  t157 = zext<?>(v6632)
  t158 = (v6625 >> (zext<64>(extract<7:0>(v6614)) & 0x3f))
  t159 = (v6635 ^ v6608)
  t160 = (v6642 * v6595)
  t161 = (v6649 ^ v6502)
  t162 = concat(extract<63:8>(v6459), ((v6668 == 1) ? 0x1 : 0x0))
  t163 = (v6678 ^ v6676)
  t164 = (v6682 * v6676)
  t165 = (v6693 >> 0x3c)
  t166 = (v6702 >> 0x20)
  t167 = zext<?>(v6713)
  t168 = (v6706 >> (zext<64>(extract<7:0>(v6695)) & 0x3f))
  t169 = (v6716 ^ v6689)
  t170 = (v6723 * v6676)
  t171 = zext<?>(v6734)
  t172 = concat(extract<63:8>(v6735), (((v6578 == 1) ? 0x1 : 0x0) & ((v6668 == 1) ? 0x1 : 0x0)))
  t173 = concat(extract<63:8>(v6735), ((((v6578 == 1) ? 0x1 : 0x0) & ((v6668 == 1) ? 0x1 : 0x0)) & 0x1))
  t174 = (v6730 ^ v6502)
  t175 = concat(0x0, ((v6773 == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v6777)
  t177 = (v6680 ^ v6787)
  t178 = (v6789 * v6787)
  t179 = (v6800 >> 0x3c)
  t180 = (v6809 >> 0x20)
  t181 = zext<?>(v6820)
  t182 = (v6813 >> (zext<64>(extract<7:0>(v6802)) & 0x3f))
  t183 = (v6823 ^ v6796)
  t184 = (v6830 * v6787)
  t185 = (v6837 ^ v6502)
  t186 = (v6841 - v5920)
  t187 = (v6848 - v6856)
  t188 = (v6858 - v6349)
  t189 = (v6866 - v6874)
  t190 = (v6884 + v6876)
  t191 = (v5920 + v2792)
  t192 = (v6894 + v6856)
  t193 = (v6902 + v6349)
  t194 = (v6910 + v6874)
  t195 = (v6926 + v6918)
  t196 = zext<?>(v6937)
  t197 = zext<?>(v6940)
  t198 = (v6886 * v6941)
  t199 = (v6928 + v6959)
  t200 = (v6984 - v6986)
  t201 = (v6996 * v6988)
  t202 = zext<?>(v7006)
  t203 = zext<?>(v7009)
  t204 = zext<?>(v7019)
  t205 = zext<?>(v7022)
  t206 = zext<?>(v7030)
  t207 = zext<?>(v7039)
  t208 = zext<?>(v7048)
  t209 = zext<?>(v7056)
  t210 = zext<?>(v7065)
  t211 = zext<?>(v7068)
  t212 = zext<?>(v7077)
  t213 = (v7085 >> 0x19)
  t214 = zext<?>(v7094)
  t215 = zext<?>(v7097)
  t216 = (v7105 >> 0x18)
  t217 = zext<?>(v7116)
  t218 = concat(0x0, (((~(v7133) & ~(v7137)) == 1) ? 0x1 : 0x0))
  t219 = zext<?>(v7149)
  t220 = zext<?>(v7160)
  t221 = zext<?>(v7169)
  t222 = (v7170 << 0x19)
  t223 = (v7078 | v7180)
  t224 = zext<?>(v7194)
  t225 = (v7202 >> 0x32)
  t226 = (v7107 >> 0x31)
  t227 = zext<?>(v7218)
  t228 = zext<?>(v7226)
  t229 = zext<?>(v7234)
  t230 = zext<?>(v7242)
  t231 = concat(0x0, ((v7263 == 1) ? 0x1 : 0x0))
  t232 = zext<?>(v7267)
  t233 = concat(0x0, (((~(v7284) & ~(v7288)) == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v7292)
  t235 = zext<?>(v7300)
  t236 = concat(extract<63:16>(v7204), (extract<15:0>(v7204) + zext<?>(v7311)))
  t237 = zext<?>(v7325)
  t238 = zext<?>(v7334)
  t239 = (v7335 << 0x32)
  t240 = (v7187 & v7350)
  t241 = (v6986 + v6998)
  t242 = (v7352 - v7361)
  t243 = (v7363 + v7343)
  t244 = (v7359 + v7379)
  t245 = (v6988 - v7383)
  t246 = (v7399 * v6982)
  t247 = (v7405 * v7407)
  t248 = -(v7361)
  t249 = (v7443 - v7379)
  t250 = (v7451 - v7409)
  t251 = (v7401 - v7361)
  t252 = (v7473 - v7379)
  t253 = (v7481 - v7409)
  t254 = (v7489 - v7469)
  t255 = (v7531 - v7379)
  t256 = (v7539 - v7409)
  t257 = (v7547 - v7469)
  t258 = (v7469 + v7409)
  t259 = (v7379 + v7361)
  t260 = (v7391 - v7563)
  t261 = (v7571 + v7563)
  t262 = (v7555 - v7597)
  t263 = (v7579 - v7597)
  t264 = (v7587 + v7597)
  t265 = (v7609 - v7625)
  t266 = (v7617 + v7625)
  t267 = (v7629 * v6941)
  t268 = (v7637 + v7645)
  t269 = (v8129 - v8073)
  t270 = (v8139 * v8111)
  t271 = (v8073 + v8141)
  t272 = (v8153 - v8145)
  t273 = (v8141 + v8163)
  t274 = (v8131 - v8167)
  t275 = (v8145 + v8163)
  t276 = (v8209 + v8194)
  t277 = zext<?>(v8234)
  t278 = zext<?>(v8237)
  t279 = zext<?>(v8245)
  t280 = zext<?>(v8254)
  t281 = zext<?>(v8259)
  t282 = zext<?>(v8267)
  t283 = zext<?>(v8276)
  t284 = zext<?>(v8285)
  t285 = zext<?>(v8294)
  t286 = (v8302 >> 0x1d)
  t287 = (v8311 >> 0x1c)
  t288 = zext<?>(v8320)
  t289 = concat(0x0, ((v8337 == 1) ? 0x1 : 0x0))
  t290 = concat(0x0, (((~(v8354) & ~(v8358)) == 1) ? 0x1 : 0x0))
  t291 = zext<?>(v8362)
  t292 = zext<?>(v8373)
  t293 = zext<?>(v8378)
  t294 = zext<?>(v8387)
  t295 = (v8388 << 0x1d)
  t296 = (v8295 | v8398)
  t297 = zext<?>(v8412)
  t298 = zext<?>(v8420)
  t299 = (v8428 >> 0x3a)
  t300 = (v8232 >> 0x39)
  t301 = concat(extract<63:8>(v8437), (extract<7:0>(v8437) & 0x1b))
  t302 = concat(extract<63:8>(v8363), ((v8456 == 1) ? 0x1 : 0x0))
  t303 = concat(0x0, (((v8337 == 1) ? 0x1 : 0x0) & ((v8456 == 1) ? 0x1 : 0x0)))
  t304 = concat(0x18e213, ((v8469 == 1) ? 0x1 : 0x0))
  t305 = concat(0x18e213, (((v8469 == 1) ? 0x1 : 0x0) | (((v8337 == 1) ? 0x1 : 0x0) & ((v8456 == 1) ? 0x1 : 0x0))))
  t306 = concat(extract<63:8>(v8413), (((~(v8486) & ~(v8490)) == 1) ? 0x1 : 0x0))
  t307 = zext<?>(v8494)
  t308 = zext<?>(v8502)
  t309 = concat(extract<63:8>(v8503), ((v8516 == 1) ? 0x1 : 0x0))
  t310 = concat(0x0, ((((~(v8354) & ~(v8358)) == 1) ? 0x1 : 0x0) & ((v8516 == 1) ? 0x1 : 0x0)))
  t311 = concat(0x0, (((((~(v8354) & ~(v8358)) == 1) ? 0x1 : 0x0) & ((v8516 == 1) ? 0x1 : 0x0)) | (((~(v8486) & ~(v8490)) == 1) ? 0x1 : 0x0)))
  t312 = concat(0x0, ((((((~(v8354) & ~(v8358)) == 1) ? 0x1 : 0x0) & ((v8516 == 1) ? 0x1 : 0x0)) | (((~(v8486) & ~(v8490)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8437) & 0x1b)))
  t313 = concat(0x18e213, ((((v8469 == 1) ? 0x1 : 0x0) | (((v8337 == 1) ? 0x1 : 0x0) & ((v8456 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8430)))
  t314 = concat(0x18e213, (((((v8469 == 1) ? 0x1 : 0x0) | (((v8337 == 1) ? 0x1 : 0x0) & ((v8456 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8430)) - ((((((~(v8354) & ~(v8358)) == 1) ? 0x1 : 0x0) & ((v8516 == 1) ? 0x1 : 0x0)) | (((~(v8486) & ~(v8490)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8437) & 0x1b))))
  t315 = concat(0x18e213, ((((((v8469 == 1) ? 0x1 : 0x0) | (((v8337 == 1) ? 0x1 : 0x0) & ((v8456 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8430)) - ((((((~(v8354) & ~(v8358)) == 1) ? 0x1 : 0x0) & ((v8516 == 1) ? 0x1 : 0x0)) | (((~(v8486) & ~(v8490)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8437) & 0x1b))) + 0x2d))
  t316 = zext<?>(v8567)
  t317 = (v8568 << 0x3a)
  t318 = (v8405 & v8577)
  t319 = (v8579 | v8570)
  t320 = (v8622 - v8586)
  t321 = (v8624 * v8615)
  t322 = (v8632 + v8586)
  t323 = (v8586 - v8145)
  t324 = (v8655 - v8163)
  t325 = (v8663 - v8671)
  t326 = (v8681 - v8671)
  t327 = (v8697 + v8693)
  t328 = (v8683 - v8693)
  t329 = (v8707 * v8593)
  t330 = (v8715 + v8699)
  t331 = (v8760 * v8615)
  t332 = (v8768 + v3240)
  t333 = (v8809 | v8791)
  t334 = (v8860 * v8842)
  t335 = (v8866 + v8862)
  t336 = (v8868 * v8740)
  t337 = -(v9173)
  t338 = (v9173 + v9191)
  t339 = (v9216 - v9195)
  t340 = (v9231 + v9223)
  t341 = zext<?>(v9243)
  t342 = zext<?>(v9253)
  t343 = zext<?>(v9270)
  t344 = zext<?>(v9275)
  t345 = zext<?>(v9283)
  t346 = (v9298 >> 0x1d)
  t347 = zext<?>(v9309)
  t348 = zext<?>(v9312)
  t349 = zext<?>(v9329)
  t350 = zext<?>(v9332)
  t351 = concat(0x0, (((~(v9366) & ~(v9370)) == 1) ? 0x1 : 0x0))
  t352 = zext<?>(v9384)
  t353 = zext<?>(v9400)
  t354 = zext<?>(v9409)
  t355 = (v9401 << 0x1d)
  t356 = (v9438 >> 0x3a)
  t357 = concat(0x0, extract<7:0>(v9440))
  t358 = concat(extract<63:8>(v9313), 0x0)
  t359 = concat(extract<63:8>(v9557), (((~(v9499) & ~(v9503)) == 1) ? 0x1 : 0x0))
  t360 = zext<?>(v9587)
  t361 = zext<?>(v9596)
  t362 = concat(extract<63:8>(v9597), ((v9610 == 1) ? 0x1 : 0x0))
  t363 = concat(0x0, ((((~(v9366) & ~(v9370)) == 1) ? 0x1 : 0x0) & ((v9610 == 1) ? 0x1 : 0x0)))
  t364 = concat(0x0, (((((~(v9366) & ~(v9370)) == 1) ? 0x1 : 0x0) & ((v9610 == 1) ? 0x1 : 0x0)) | (((~(v9499) & ~(v9503)) == 1) ? 0x1 : 0x0)))
  t365 = concat(0x0, ((((((~(v9366) & ~(v9370)) == 1) ? 0x1 : 0x0) & ((v9610 == 1) ? 0x1 : 0x0)) | (((~(v9499) & ~(v9503)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9440)))
  t366 = concat(0x0, (extract<7:0>(v9440) - ((((((~(v9366) & ~(v9370)) == 1) ? 0x1 : 0x0) & ((v9610 == 1) ? 0x1 : 0x0)) | (((~(v9499) & ~(v9503)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9440))))
  t367 = (v9424 & v9660)
  t368 = zext<?>(v9670)
  t369 = (v9671 << 0x3a)
  t370 = (v9662 - v9680)
  t371 = (v9682 + v9673)
  t372 = (v9680 + v9266)
  t373 = (v9690 - v9266)
  t374 = (v9266 + v9191)
  t375 = (v9698 + v9718)
  t376 = (v9708 + v9718)
  t377 = -(v9730)
  t378 = (v9738 * v9746)
  t379 = (v9748 + v9722)
  t380 = (v9824 | v9826)
  t381 = (v9828 | v9835)
  t382 = (v9816 * v9837)
  t383 = (v9844 + v9807)
  t384 = (v9867 * v9869)
  t385 = (v9875 * v9869)
  t386 = (v9877 + v3118)
  t387 = (v9881 * v8842)
  t388 = (v9889 + v9871)
  t389 = (v9940 | v9947)
  t390 = (v9949 | v9826)
  t391 = (v9963 - v9921)
  t392 = (v9965 + v9973)
  t393 = (v9956 | v9835)
  t394 = (v9983 * v9975)
  t395 = (v9990 + v9996)
  t396 = (v10027 * v9837)
  t397 = zext<?>(v10109)
  t398 = concat(extract<63:8>(v10110), (((v6773 == 1) ? 0x1 : 0x0) & ((v6668 == 1) ? 0x1 : 0x0)))
  t399 = concat(extract<63:8>(v10110), ((((v6773 == 1) ? 0x1 : 0x0) & ((v6668 == 1) ? 0x1 : 0x0)) & v3466))
  t400 = zext<?>(v10127)
  t401 = zext<?>(v10132)
  t402 = (v10202 - v9921)
  t403 = (v10204 + v9973)
  t404 = (v10212 * v8111)
  t405 = (v10220 - v10214)
  t406 = (v10228 + v9973)
  t407 = (v10204 - v10214)
  t408 = (v10252 - v10248)
  t409 = (v10260 + v9973)
  t410 = (v10214 + v9996)
  t411 = (v10246 - v10248)
  t412 = (v10276 + v10248)
  t413 = (v10316 * v9947)
  t414 = (v10310 - v10324)
  t415 = (v10336 + v10328)
  t416 = (v10328 - v10346)
  t417 = (v10358 + v10350)
  t418 = (v10284 - v10376)
  t419 = (v10268 - v10376)
  t420 = (v10292 + v10376)
  t421 = (v10388 - v10404)
  t422 = (v10396 + v10404)
  t423 = (v10408 * v9746)
  t424 = (v10416 + v10426)
  t425 = (v10424 | v9716)
  t426 = (v10368 - v10372)
  t427 = (v10485 + v10477)
  t428 = (v10487 * v10470)
  t429 = (v10499 + v10324)
  t430 = (v10507 + v10346)
  t431 = (v10515 + v10372)
  t432 = (v10523 + v10495)
  t433 = (v10539 + v10531)
  t434 = (v10541 + v6963)
  t435 = (v10725 * v10723)
  t436 = (v10731 >> 0x20)
  t437 = (v10740 >> 0x3c)
  t438 = (v10733 >> (zext<64>(extract<7:0>(v10742)) & 0x3f))
  t439 = (v10749 ^ v10727)
  t440 = (v10758 * v10723)
  t441 = (v10765 ^ v10719)
  t442 = (v10721 << 0x30)
  t443 = (v10776 | v10615)
  t444 = (v10790 * v10769)
  t445 = -(v10792)
  t446 = (v10808 * v10769)
  t447 = (v10814 ^ v10719)
  t448 = (v10816 ^ v10810)
  t449 = (v10830 * v10769)
  t450 = (v10836 - v10832)
  t451 = extract<63:56>(v2048)
  t452 = extract<55:48>(v2048)
  t453 = extract<47:40>(v2048)
  t454 = extract<39:32>(v2048)
  t455 = extract<31:24>(v2048)
  t456 = extract<23:16>(v2048)
  t457 = extract<15:8>(v2048)
  t458 = extract<63:56>(v2050)
  t459 = extract<55:48>(v2050)
  t460 = extract<47:40>(v2050)
  t461 = extract<39:32>(v2050)
  t462 = extract<31:24>(v2050)
  t463 = extract<23:16>(v2050)
  t464 = extract<15:8>(v2050)
  t465 = extract<63:56>(v2054)
  t466 = extract<55:48>(v2054)
  t467 = extract<47:40>(v2054)
  t468 = extract<39:32>(v2054)
  t469 = extract<31:24>(v2054)
  t470 = extract<23:16>(v2054)
  t471 = extract<15:8>(v2054)
  t472 = extract<63:56>(v2058)
  t473 = extract<55:48>(v2058)
  t474 = extract<47:40>(v2058)
  t475 = extract<39:32>(v2058)
  t476 = extract<31:24>(v2058)
  t477 = extract<23:16>(v2058)
  t478 = extract<15:8>(v2058)
  t479 = extract<63:56>(v2056)
  t480 = extract<55:48>(v2056)
  t481 = extract<47:40>(v2056)
  t482 = extract<39:32>(v2056)
  t483 = extract<31:24>(v2056)
  t484 = extract<23:16>(v2056)
  t485 = extract<15:8>(v2056)
  t486 = extract<63:56>(v2051)
  t487 = extract<55:48>(v2051)
  t488 = extract<47:40>(v2051)
  t489 = extract<39:32>(v2051)
  t490 = extract<31:24>(v2051)
  t491 = extract<23:16>(v2051)
  t492 = extract<15:8>(v2051)
  t493 = extract<63:56>(v2053)
  t494 = extract<55:48>(v2053)
  t495 = extract<47:40>(v2053)
  t496 = extract<39:32>(v2053)
  t497 = extract<31:24>(v2053)
  t498 = extract<23:16>(v2053)
  t499 = extract<15:8>(v2053)
  t500 = extract<63:56>(v2055)
  t501 = extract<55:48>(v2055)
  t502 = extract<47:40>(v2055)
  t503 = extract<39:32>(v2055)
  t504 = extract<31:24>(v2055)
  t505 = extract<23:16>(v2055)
  t506 = extract<15:8>(v2055)
  t507 = extract<63:56>(v2057)
  t508 = extract<55:48>(v2057)
  t509 = extract<47:40>(v2057)
  t510 = extract<39:32>(v2057)
  t511 = extract<31:24>(v2057)
  t512 = extract<23:16>(v2057)
  t513 = extract<15:8>(v2057)
  t514 = extract<63:56>(v2403)
  t515 = extract<55:48>(v2403)
  t516 = extract<47:40>(v2403)
  t517 = extract<39:32>(v2403)
  t518 = extract<31:24>(v2403)
  t519 = extract<23:16>(v2403)
  t520 = extract<15:8>(v2403)
  t521 = extract<63:56>(v2059)
  t522 = extract<55:48>(v2059)
  t523 = extract<47:40>(v2059)
  t524 = extract<39:32>(v2059)
  t525 = extract<31:24>(v2059)
  t526 = extract<23:16>(v2059)
  t527 = extract<15:8>(v2059)
  t528 = extract<63:56>(v2049)
  t529 = extract<55:48>(v2049)
  t530 = extract<47:40>(v2049)
  t531 = extract<39:32>(v2049)
  t532 = extract<31:24>(v2049)
  t533 = extract<23:16>(v2049)
  t534 = extract<15:8>(v2049)
  t535 = extract<63:56>(v2897)
  t536 = extract<55:48>(v2897)
  t537 = extract<47:40>(v2897)
  t538 = extract<39:32>(v2897)
  t539 = extract<31:24>(v2897)
  t540 = extract<23:16>(v2897)
  t541 = extract<15:8>(v2897)
  t542 = extract<63:56>(v3012)
  t543 = extract<55:48>(v3012)
  t544 = extract<47:40>(v3012)
  t545 = extract<39:32>(v3012)
  t546 = extract<31:24>(v3012)
  t547 = extract<23:16>(v3012)
  t548 = extract<15:8>(v3012)
  t549 = extract<63:56>(v3025)
  t550 = extract<55:48>(v3025)
  t551 = extract<47:40>(v3025)
  t552 = extract<39:32>(v3025)
  t553 = extract<31:24>(v3025)
  t554 = extract<23:16>(v3025)
  t555 = extract<15:8>(v3025)
  t556 = extract<63:56>(v3051)
  t557 = extract<55:48>(v3051)
  t558 = extract<47:40>(v3051)
  t559 = extract<39:32>(v3051)
  t560 = extract<31:24>(v3051)
  t561 = extract<23:16>(v3051)
  t562 = extract<15:8>(v3051)
  t563 = extract<63:56>(v3064)
  t564 = extract<55:48>(v3064)
  t565 = extract<47:40>(v3064)
  t566 = extract<39:32>(v3064)
  t567 = extract<31:24>(v3064)
  t568 = extract<23:16>(v3064)
  t569 = extract<15:8>(v3064)
  t570 = extract<63:56>(v3092)
  t571 = extract<55:48>(v3092)
  t572 = extract<47:40>(v3092)
  t573 = extract<39:32>(v3092)
  t574 = extract<31:24>(v3092)
  t575 = extract<23:16>(v3092)
  t576 = extract<15:8>(v3092)
  t577 = extract<63:56>(v3118)
  t578 = extract<55:48>(v3118)
  t579 = extract<47:40>(v3118)
  t580 = extract<39:32>(v3118)
  t581 = extract<31:24>(v3118)
  t582 = extract<23:16>(v3118)
  t583 = extract<15:8>(v3118)
  t584 = extract<31:0>(v2057)
  t585 = extract<63:56>(v3132)
  t586 = extract<55:48>(v3132)
  t587 = extract<47:40>(v3132)
  t588 = extract<39:32>(v3132)
  t589 = extract<63:56>(v3145)
  t590 = extract<55:48>(v3145)
  t591 = extract<47:40>(v3145)
  t592 = extract<39:32>(v3145)
  t593 = extract<31:24>(v3145)
  t594 = extract<23:16>(v3145)
  t595 = extract<15:8>(v3145)
  t596 = extract<63:56>(v3184)
  t597 = extract<55:48>(v3184)
  t598 = extract<47:40>(v3184)
  t599 = extract<39:32>(v3184)
  t600 = extract<31:24>(v3184)
  t601 = extract<23:16>(v3184)
  t602 = extract<15:8>(v3184)
  t603 = extract<63:56>(v4234)
  t604 = extract<55:48>(v4234)
  t605 = extract<47:40>(v4234)
  t606 = extract<39:32>(v4234)
  t607 = extract<31:24>(v4234)
  t608 = extract<23:16>(v4234)
  t609 = extract<15:8>(v4234)
  t610 = extract<31:0>(v5027)
  t611 = extract<31:0>(v5100)
  t612 = extract<31:0>(v5173)
  t613 = extract<31:0>(v5247)
  t614 = extract<31:0>(v5335)
  t615 = (v5374 - v5381)
  t616 = extract<31:0>(v5421)
  t617 = (extract<31:0>(v5400) & extract<31:0>(v5316))
  t618 = extract<63:56>(v5467)
  t619 = extract<55:48>(v5467)
  t620 = extract<47:40>(v5467)
  t621 = extract<39:32>(v5467)
  t622 = extract<31:24>(v5466)
  t623 = extract<23:16>(v5466)
  t624 = extract<15:8>(v5466)
  t625 = extract<31:0>(v5515)
  t626 = extract<31:0>(v5589)
  t627 = extract<31:0>(v5733)
  t628 = (v5781 - v5788)
  t629 = (0x1 & ((v5710 == 1) ? 0x1 : 0x0))
  t630 = zext<?>(v5802)
  t631 = (extract<31:0>(v5800) & v5803)
  t632 = extract<63:56>(v5807)
  t633 = extract<55:48>(v5807)
  t634 = extract<47:40>(v5807)
  t635 = extract<39:32>(v5807)
  t636 = extract<31:24>(v5806)
  t637 = extract<23:16>(v5806)
  t638 = extract<15:8>(v5806)
  t639 = extract<31:0>(v5844)
  t640 = extract<31:0>(v5956)
  t641 = extract<63:56>(v6277)
  t642 = extract<55:48>(v6277)
  t643 = extract<47:40>(v6277)
  t644 = extract<39:32>(v6277)
  t645 = extract<31:24>(v6277)
  t646 = extract<23:16>(v6277)
  t647 = extract<15:8>(v6277)
  t648 = extract<31:0>(v6392)
  t649 = extract<31:0>(v6474)
  t650 = extract<63:56>(v6541)
  t651 = extract<55:48>(v6541)
  t652 = extract<47:40>(v6541)
  t653 = extract<39:32>(v6541)
  t654 = extract<31:24>(v6541)
  t655 = extract<23:16>(v6541)
  t656 = extract<15:8>(v6541)
  t657 = (v6556 - v6563)
  t658 = extract<31:0>(v6614)
  t659 = (v6653 - v6660)
  t660 = ((v6668 == 1) ? 0x1 : 0x0)
  t661 = extract<31:0>(v6695)
  t662 = extract<31:0>(v6582)
  t663 = (v6751 - v6758)
  t664 = extract<31:0>(v6775)
  t665 = ((v6773 == 1) ? 0x1 : 0x0)
  t666 = extract<31:0>(v6802)
  t667 = ((((v6578 == 1) ? 0x1 : 0x0) & ((v6668 == 1) ? 0x1 : 0x0)) & 0x1)
  t668 = zext<?>(v6936)
  t669 = (v6937 & v6777)
  t670 = extract<63:56>(v6941)
  t671 = extract<55:48>(v6941)
  t672 = extract<47:40>(v6941)
  t673 = extract<39:32>(v6941)
  t674 = extract<31:24>(v6940)
  t675 = extract<23:16>(v6940)
  t676 = extract<15:8>(v6940)
  t677 = extract<63:56>(v6963)
  t678 = extract<55:48>(v6963)
  t679 = extract<47:40>(v6963)
  t680 = extract<39:32>(v6963)
  t681 = extract<31:24>(v6963)
  t682 = extract<23:16>(v6963)
  t683 = extract<15:8>(v6963)
  t684 = extract<31:0>(v7004)
  t685 = (v7006 & 0x1ffffff)
  t686 = (v7019 & 0x9196c7)
  t687 = (v7022 + v7022)
  t688 = (0x9196c7 + extract<31:0>(v7004))
  t689 = (v7039 & 0x1ffffff)
  t690 = -(v7030)
  t691 = extract<31:0>((v7004 + v7057))
  t692 = (v7065 + 0x9196c7)
  t693 = (v7068 & 0x1ffffff)
  t694 = extract<31:0>(v7087)
  t695 = (v7094 & 0x1ffffff)
  t696 = (extract<31:0>(v7109) & 0x134e3ea)
  t697 = (v7077 - v7048)
  t698 = (v7048 - v7009)
  t699 = ((extract<31:0>(v7087) + 0x19a71f5) + zext<?>(v7143))
  t700 = (v7149 - v7116)
  t701 = (v7160 - extract<31:0>(v7139))
  t702 = (v7169 & 0x1ffffff)
  t703 = (extract<31:0>(v7211) & 0x3af9)
  t704 = (v7149 & 0x1ffffff)
  t705 = (v7116 | extract<31:0>(v7139))
  t706 = -(v7234)
  t707 = (v7242 & 0x1ffffff)
  t708 = (extract<31:0>(v7265) & extract<31:0>(v7139))
  t709 = (v7194 - v7226)
  t710 = (extract<31:0>(v7290) | v7267)
  t711 = (v7292 + v7218)
  t712 = (v7226 - v7097)
  t713 = (extract<31:0>(v7317) - v7300)
  t714 = (v7325 + 0x3d7c)
  t715 = extract<63:56>(v7649)
  t716 = extract<55:48>(v7649)
  t717 = extract<47:40>(v7649)
  t718 = extract<39:32>(v7649)
  t719 = extract<31:24>(v7649)
  t720 = extract<23:16>(v7649)
  t721 = extract<15:8>(v7649)
  t722 = extract<63:56>(v8111)
  t723 = extract<55:48>(v8111)
  t724 = extract<47:40>(v8111)
  t725 = extract<39:32>(v8111)
  t726 = extract<63:56>(v8175)
  t727 = extract<55:48>(v8175)
  t728 = extract<47:40>(v8175)
  t729 = extract<39:32>(v8175)
  t730 = extract<31:24>(v8175)
  t731 = extract<23:16>(v8175)
  t732 = extract<15:8>(v8175)
  t733 = extract<63:56>(v8194)
  t734 = extract<55:48>(v8194)
  t735 = extract<47:40>(v8194)
  t736 = extract<39:32>(v8194)
  t737 = extract<31:24>(v8194)
  t738 = extract<23:16>(v8194)
  t739 = extract<15:8>(v8194)
  t740 = extract<63:56>(v8211)
  t741 = extract<55:48>(v8211)
  t742 = extract<47:40>(v8211)
  t743 = extract<39:32>(v8211)
  t744 = extract<31:24>(v8211)
  t745 = extract<23:16>(v8211)
  t746 = extract<15:8>(v8211)
  t747 = extract<31:0>(v8232)
  t748 = (v8234 & 0xdf44dc9)
  t749 = (v8237 + v8237)
  t750 = extract<31:0>((v8232 + v8230))
  t751 = (v8254 & 0x1fffffff)
  t752 = -(v8245)
  t753 = (v8267 + extract<31:0>(v8232))
  t754 = (v8276 + 0xdf44dc9)
  t755 = (v8285 & 0x1fffffff)
  t756 = (extract<31:0>(v8313) & 0x11c4274c)
  t757 = (v8259 - 0xdf44dc9)
  t758 = (v8294 - v8259)
  t759 = (extract<31:0>(v8304) + extract<31:0>(v8343))
  t760 = extract<31:0>((v8363 + v8371))
  t761 = (v8373 - v8320)
  t762 = (v8378 - extract<31:0>(v8360))
  t763 = (v8373 & 0x1fffffff)
  t764 = (v8387 & 0x1fffffff)
  t765 = (v8362 & 0x1fffffff)
  t766 = (v8412 - 0x18e213a6)
  t767 = (v8420 - v8412)
  t768 = (v8320 | extract<31:0>(v8360))
  t769 = -(v8494)
  t770 = (v8502 & 0x1fffffff)
  t771 = ((((((v8469 == 1) ? 0x1 : 0x0) | (((v8337 == 1) ? 0x1 : 0x0) & ((v8456 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8430)) - ((((((~(v8354) & ~(v8358)) == 1) ? 0x1 : 0x0) & ((v8516 == 1) ? 0x1 : 0x0)) | (((~(v8486) & ~(v8490)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8437) & 0x1b))) + 0x2d)
  t772 = zext<?>(v8566)
  t773 = extract<63:56>(v8597)
  t774 = extract<55:48>(v8597)
  t775 = extract<47:40>(v8597)
  t776 = extract<39:32>(v8597)
  t777 = extract<63:56>(v8636)
  t778 = extract<55:48>(v8636)
  t779 = extract<47:40>(v8636)
  t780 = extract<39:32>(v8636)
  t781 = extract<31:24>(v8636)
  t782 = extract<23:16>(v8636)
  t783 = extract<15:8>(v8636)
  t784 = extract<63:56>(v8719)
  t785 = extract<55:48>(v8719)
  t786 = extract<47:40>(v8719)
  t787 = extract<39:32>(v8719)
  t788 = extract<31:24>(v8719)
  t789 = extract<23:16>(v8719)
  t790 = extract<15:8>(v8719)
  t791 = extract<63:56>(v8842)
  t792 = extract<55:48>(v8842)
  t793 = extract<47:40>(v8842)
  t794 = extract<39:32>(v8842)
  t795 = extract<31:24>(v8842)
  t796 = extract<23:16>(v8842)
  t797 = extract<15:8>(v8842)
  t798 = extract<63:56>(v8876)
  t799 = extract<55:48>(v8876)
  t800 = extract<47:40>(v8876)
  t801 = extract<39:32>(v8876)
  t802 = extract<31:24>(v8876)
  t803 = extract<23:16>(v8876)
  t804 = extract<15:8>(v8876)
  t805 = extract<63:56>(v9195)
  t806 = extract<55:48>(v9195)
  t807 = extract<47:40>(v9195)
  t808 = extract<39:32>(v9195)
  t809 = extract<31:24>(v9195)
  t810 = extract<23:16>(v9195)
  t811 = extract<15:8>(v9195)
  t812 = extract<31:0>(v9241)
  t813 = (v9270 & 0x1fffffff)
  t814 = (v9253 & 0x1fffffff)
  t815 = extract<31:0>(v9302)
  t816 = (v9309 & 0x1fffffff)
  t817 = -(v9283)
  t818 = (v9329 & 0x1fffffff)
  t819 = -(extract<31:0>(v9372))
  t820 = (0x1fffffff & v9400)
  t821 = (v9409 - v9384)
  t822 = extract<63:56>(v9507)
  t823 = extract<55:48>(v9507)
  t824 = extract<47:40>(v9507)
  t825 = extract<39:32>(v9507)
  t826 = extract<31:24>(v9507)
  t827 = extract<23:16>(v9507)
  t828 = extract<15:8>(v9507)
  t829 = extract<63:56>(v9520)
  t830 = extract<55:48>(v9520)
  t831 = extract<47:40>(v9520)
  t832 = extract<39:32>(v9520)
  t833 = extract<31:24>(v9520)
  t834 = extract<23:16>(v9520)
  t835 = extract<15:8>(v9520)
  t836 = extract<63:56>(v9533)
  t837 = extract<55:48>(v9533)
  t838 = extract<47:40>(v9533)
  t839 = extract<39:32>(v9533)
  t840 = extract<31:24>(v9533)
  t841 = extract<23:16>(v9533)
  t842 = extract<15:8>(v9533)
  t843 = extract<63:56>(v8772)
  t844 = extract<55:48>(v8772)
  t845 = extract<47:40>(v8772)
  t846 = extract<39:32>(v8772)
  t847 = extract<31:24>(v8772)
  t848 = extract<23:16>(v8772)
  t849 = extract<15:8>(v8772)
  t850 = extract<63:56>(v9557)
  t851 = extract<55:48>(v9557)
  t852 = extract<47:40>(v9557)
  t853 = extract<39:32>(v9557)
  t854 = extract<31:24>(v9557)
  t855 = extract<23:16>(v9557)
  t856 = extract<15:8>(v9557)
  t857 = extract<63:56>(v9572)
  t858 = extract<55:48>(v9572)
  t859 = extract<47:40>(v9572)
  t860 = extract<39:32>(v9572)
  t861 = extract<31:24>(v9572)
  t862 = extract<23:16>(v9572)
  t863 = extract<15:8>(v9572)
  t864 = (v9332 + extract<31:0>(v9372))
  t865 = -(v9587)
  t866 = (v9596 & 0x1fffffff)
  t867 = (extract<7:0>(v9440) - ((((((~(v9366) & ~(v9370)) == 1) ? 0x1 : 0x0) & ((v9610 == 1) ? 0x1 : 0x0)) | (((~(v9499) & ~(v9503)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9440)))
  t868 = zext<?>(v9669)
  t869 = extract<63:56>(v9752)
  t870 = extract<55:48>(v9752)
  t871 = extract<47:40>(v9752)
  t872 = extract<39:32>(v9752)
  t873 = extract<31:24>(v9752)
  t874 = extract<23:16>(v9752)
  t875 = extract<15:8>(v9752)
  t876 = extract<63:56>(v9848)
  t877 = extract<55:48>(v9848)
  t878 = extract<47:40>(v9848)
  t879 = extract<39:32>(v9848)
  t880 = extract<31:24>(v9848)
  t881 = extract<23:16>(v9848)
  t882 = extract<15:8>(v9848)
  t883 = extract<63:56>(v9893)
  t884 = extract<55:48>(v9893)
  t885 = extract<47:40>(v9893)
  t886 = extract<39:32>(v9893)
  t887 = extract<31:24>(v9893)
  t888 = extract<23:16>(v9893)
  t889 = extract<15:8>(v9893)
  t890 = extract<63:56>(v10004)
  t891 = extract<55:48>(v10004)
  t892 = extract<47:40>(v10004)
  t893 = extract<39:32>(v10004)
  t894 = extract<31:24>(v10004)
  t895 = extract<23:16>(v10004)
  t896 = extract<15:8>(v10004)
  t897 = extract<63:56>(v10047)
  t898 = extract<55:48>(v10047)
  t899 = extract<47:40>(v10047)
  t900 = extract<39:32>(v10047)
  t901 = extract<31:24>(v10047)
  t902 = extract<23:16>(v10047)
  t903 = extract<15:8>(v10047)
  t904 = ((((v6773 == 1) ? 0x1 : 0x0) & ((v6668 == 1) ? 0x1 : 0x0)) & v3466)
  t905 = zext<?>(v10126)
  t906 = (extract<31:0>(v10130) & v10127)
  t907 = extract<63:56>(v10430)
  t908 = extract<55:48>(v10430)
  t909 = extract<47:40>(v10430)
  t910 = extract<39:32>(v10430)
  t911 = extract<31:24>(v10430)
  t912 = extract<23:16>(v10430)
  t913 = extract<15:8>(v10430)
  t914 = extract<63:56>(v10597)
  t915 = extract<55:48>(v10597)
  t916 = extract<47:40>(v10597)
  t917 = extract<39:32>(v10597)
  t918 = extract<31:24>(v10597)
  t919 = extract<23:16>(v10597)
  t920 = extract<15:8>(v10597)
  t921 = extract<63:56>(v10605)
  t922 = extract<55:48>(v10605)
  t923 = extract<47:40>(v10605)
  t924 = extract<39:32>(v10605)
  t925 = extract<31:24>(v10605)
  t926 = extract<23:16>(v10605)
  t927 = extract<15:8>(v10605)
  t928 = extract<63:56>(v10637)
  t929 = extract<55:48>(v10637)
  t930 = extract<47:40>(v10637)
  t931 = extract<39:32>(v10637)
  t932 = extract<31:24>(v10637)
  t933 = extract<23:16>(v10637)
  t934 = extract<15:8>(v10637)
  t935 = extract<63:56>(v10635)
  t936 = extract<55:48>(v10635)
  t937 = extract<47:40>(v10635)
  t938 = extract<39:32>(v10635)
  t939 = extract<31:24>(v10635)
  t940 = extract<23:16>(v10635)
  t941 = extract<15:8>(v10635)
  t942 = extract<7:0>(v10783)
  t943 = (0x2 * extract<7:0>(v10783))
  t944 = (0x3 * extract<7:0>(v10783))
  t945 = (0x4 * extract<7:0>(v10783))
  t946 = (0x5 * extract<7:0>(v10783))
  t947 = (0x6 * extract<7:0>(v10783))
  t948 = (0x7 * extract<7:0>(v10783))
  t949 = (0x8 * extract<7:0>(v10783))
  t950 = (0x9 * extract<7:0>(v10783))
  t951 = (0xa * extract<7:0>(v10783))
  t952 = (0xb * extract<7:0>(v10783))
  t953 = (0xc * extract<7:0>(v10783))
  t954 = (0xd * extract<7:0>(v10783))
  t955 = (0xe * extract<7:0>(v10783))
  t956 = (0xf * extract<7:0>(v10783))
  t957 = (0x10 * extract<7:0>(v10783))
  t958 = (0x11 * extract<7:0>(v10783))
  t959 = (0x12 * extract<7:0>(v10783))
  t960 = (0x13 * extract<7:0>(v10783))
  t961 = (0x14 * extract<7:0>(v10783))
  t962 = (0x15 * extract<7:0>(v10783))
  t963 = (0x16 * extract<7:0>(v10783))
  t964 = (0x17 * extract<7:0>(v10783))
  t965 = (0x18 * extract<7:0>(v10783))
  t966 = (0x19 * extract<7:0>(v10783))
  t967 = (0x1a * extract<7:0>(v10783))
  t968 = (0x1b * extract<7:0>(v10783))
  t969 = (0x1c * extract<7:0>(v10783))
  t970 = (0x1d * extract<7:0>(v10783))
  t971 = (0x1e * extract<7:0>(v10783))
  t972 = (0x1f * extract<7:0>(v10783))
  t973 = (0x20 * extract<7:0>(v10783))
  t974 = (0x21 * extract<7:0>(v10783))
  t975 = (0x22 * extract<7:0>(v10783))
  t976 = (0x23 * extract<7:0>(v10783))
  t977 = (0x24 * extract<7:0>(v10783))
  t978 = (0x25 * extract<7:0>(v10783))
  t979 = (0x26 * extract<7:0>(v10783))
  t980 = (0x27 * extract<7:0>(v10783))
  t981 = (0x28 * extract<7:0>(v10783))
  t982 = (0x29 * extract<7:0>(v10783))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423fb1a8: mov rax, qword ptr [r12]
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
    rcx = v2976;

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

    // 0x1418e6fc7: imul rax, rdi
    rax = v3261;

    // 0x1418e6feb: mov rax, rdx
    rax = v3077;

    // 0x1418e7001: imul rdx, rdi
    rdx = v3326;

    // 0x1418e7026: imul rdx, rdi
    rdx = v3368;

    // 0x1418e707e: imul rdx, rdi
    rdx = v3423;

    // 0x1418e7086: imul rax, rdi
    rax = v3450;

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

    // 0x1418e7320: imul rax, r14
    rax = v4395;

    // 0x1418e7337: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2976;

    // 0x1418e733e: imul rdx, r9
    rdx = v4436;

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

    // 0x1418e73b7: imul rdi, r14
    rdi = v4569;

    // 0x1418e73bb: add r11, rdi
    r11 = t11;

    // 0x1418e73be: sub rax, rdi
    rax = t12;

    // 0x1418e73cb: add rcx, rax
    rcx = t13;

    // 0x1418e73ce: imul rcx, r9
    rcx = v4624;

    // 0x1418e7414: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3077;

    // 0x1418e7428: mov r11, rdx
    r11 = v4706;

    // 0x1418e7438: imul r10, r15
    r10 = v4677;

    // 0x1418e744f: imul rdx, rbx
    rdx = v4718;

    // 0x1418e7456: imul rax, r14
    rax = v4760;

    // 0x1418e7480: imul rdx, r9
    rdx = v4799;

    // 0x1418e74a8: mov rcx, r8
    rcx = v4327;

    // 0x1418e74ab: sub rcx, rdi
    rcx = v4865;

    // 0x1418e74b1: imul rax, r15
    rax = v4875;

    // 0x1418e74e8: add rax, rdi
    rax = v4883;

    // 0x1418e74eb: imul rsi, r14
    rsi = v4914;

    // 0x1418e7502: imul rcx, r9
    rcx = v4977;

    // 0x1418e751a: mov r10, qword ptr [rbp - 0x48]
    r10 = v3064;

    // 0x1418e751e: mov r8, r10
    r8 = v5010;

    // 0x1418e7521: xor r8, rdi
    r8 = t14;

    // 0x1418e7524: imul r8, rdi
    r8 = t15;

    // 0x1418e7528: mov rsi, r8
    rsi = v5021;

    // 0x1418e752b: shr rsi, 0x3c
    rsi = t16;

    // 0x1418e7538: mov rax, r8
    rax = v5021;

    // 0x1418e753d: shr rax, cl
    rax = t17;

    // 0x1418e7540: mov ecx, esi
    rcx = t18;

    // 0x1418e7542: shr rax, cl
    rax = t19;

    // 0x1418e7545: xor rax, r8
    rax = t20;

    // 0x1418e7548: imul rax, rdi
    rax = t21;

    // 0x1418e7556: mov r9, r10
    r9 = v5010;

    // 0x1418e7559: xor r9, r8
    r9 = t22;

    // 0x1418e755c: imul r9, r8
    r9 = t23;

    // 0x1418e7560: mov rsi, r9
    rsi = v5094;

    // 0x1418e7563: shr rsi, 0x3c
    rsi = t24;

    // 0x1418e7567: mov rdi, r9
    rdi = v5094;

    // 0x1418e756c: shr rdi, cl
    rdi = t25;

    // 0x1418e756f: mov ecx, esi
    rcx = t26;

    // 0x1418e7571: shr rdi, cl
    rdi = t27;

    // 0x1418e7574: xor rdi, r9
    rdi = t28;

    // 0x1418e7577: imul rdi, r8
    rdi = t29;

    // 0x1418e757b: xor rax, rdi
    rax = t30;

    // 0x1418e7588: add r12, rax
    r12 = t31;

    // 0x1418e7595: mov r8, r10
    r8 = v5010;

    // 0x1418e7598: xor r8, rax
    r8 = t32;

    // 0x1418e759b: imul r8, rax
    r8 = t33;

    // 0x1418e759f: mov rsi, r8
    rsi = v5167;

    // 0x1418e75a2: shr rsi, 0x3c
    rsi = t34;

    // 0x1418e75a6: mov r9, r8
    r9 = v5167;

    // 0x1418e75ab: shr r9, cl
    r9 = t35;

    // 0x1418e75ae: mov ecx, esi
    rcx = t36;

    // 0x1418e75b0: shr r9, cl
    r9 = t37;

    // 0x1418e75b3: xor r9, r8
    r9 = t38;

    // 0x1418e75b6: imul r9, rax
    r9 = t39;

    // 0x1418e75ba: xor r9, rdi
    r9 = t40;

    // 0x1418e75c7: xor rax, r9
    rax = t41;

    // 0x1418e75d4: mov r9, r10
    r9 = v5010;

    // 0x1418e75d7: mov rbx, r10
    rbx = v5010;

    // 0x1418e75da: xor r9, r8
    r9 = t42;

    // 0x1418e75dd: imul r9, r8
    r9 = t43;

    // 0x1418e75e1: mov rsi, r9
    rsi = v5241;

    // 0x1418e75e4: shr rsi, 0x3c
    rsi = t44;

    // 0x1418e75e8: mov r10, r9
    r10 = v5241;

    // 0x1418e75ed: shr r10, cl
    r10 = t45;

    // 0x1418e75f0: mov ecx, esi
    rcx = t46;

    // 0x1418e75f2: shr r10, cl
    r10 = t47;

    // 0x1418e75f5: xor r10, r9
    r10 = t48;

    // 0x1418e75f8: imul r10, r8
    r10 = t49;

    // 0x1418e75fc: xor r10, rdi
    r10 = t50;

    // 0x1418e7609: xor rcx, r10
    rcx = t51;

    // 0x1418e760f: or rcx, rax
    rcx = t52;

    // 0x1418e7612: sete r11b
    r11 = t53;

    // 0x1418e7620: mov r8, rbx
    r8 = v5232;

    // 0x1418e7623: xor r8, rax
    r8 = t54;

    // 0x1418e7626: imul r8, rax
    r8 = t55;

    // 0x1418e762a: mov rsi, r8
    rsi = v5329;

    // 0x1418e762d: shr rsi, 0x3c
    rsi = t56;

    // 0x1418e7631: mov r10, r8
    r10 = v5329;

    // 0x1418e7636: shr r10, cl
    r10 = t57;

    // 0x1418e7639: mov ecx, esi
    rcx = t58;

    // 0x1418e763b: shr r10, cl
    r10 = t59;

    // 0x1418e763e: xor r10, r8
    r10 = t60;

    // 0x1418e7641: imul r10, rax
    r10 = t61;

    // 0x1418e7645: xor r10, rdi
    r10 = t62;

    // 0x1418e7657: sete cl
    rcx = t63;

    // 0x1418e765a: mov r9, rcx
    r9 = v5398;

    // 0x1418e7667: mov r8, qword ptr [rbp - 0x90]
    r8 = v2897;

    // 0x1418e766e: mov rdi, r8
    rdi = v5404;

    // 0x1418e7671: xor rdi, rax
    rdi = t64;

    // 0x1418e7674: imul rdi, rax
    rdi = t65;

    // 0x1418e7678: mov rsi, rdi
    rsi = v5415;

    // 0x1418e767b: shr rsi, 0x3c
    rsi = t66;

    // 0x1418e7688: mov r10, rdi
    r10 = v5415;

    // 0x1418e768d: shr r10, cl
    r10 = t67;

    // 0x1418e7690: mov ecx, esi
    rcx = t68;

    // 0x1418e7692: shr r10, cl
    r10 = t69;

    // 0x1418e7695: and r9d, r11d
    r9 = t70;

    // 0x1418e769c: xor r10, rdi
    r10 = t71;

    // 0x1418e769f: imul r10, rax
    r10 = t72;

    // 0x1418e76ad: mov rdi, r8
    rdi = v5404;

    // 0x1418e76b0: mov r11, r8
    r11 = v5404;

    // 0x1418e76b3: xor rdi, rax
    rdi = t73;

    // 0x1418e76b6: imul rdi, rax
    rdi = t74;

    // 0x1418e76ba: mov rsi, rdi
    rsi = v5509;

    // 0x1418e76bd: shr rsi, 0x3c
    rsi = t75;

    // 0x1418e76c1: mov r8, rdi
    r8 = v5509;

    // 0x1418e76c6: shr r8, cl
    r8 = t76;

    // 0x1418e76c9: mov ecx, esi
    rcx = t77;

    // 0x1418e76cb: shr r8, cl
    r8 = t78;

    // 0x1418e76ce: xor r8, rdi
    r8 = t79;

    // 0x1418e76d1: imul r8, rax
    r8 = t80;

    // 0x1418e76d5: xor r8, r10
    r8 = t81;

    // 0x1418e76e2: xor rax, r8
    rax = t82;

    // 0x1418e76ef: mov r8, r11
    r8 = v5500;

    // 0x1418e76f2: mov r14, r11
    r14 = v5500;

    // 0x1418e76f5: xor r8, rdi
    r8 = t83;

    // 0x1418e76f8: imul r8, rdi
    r8 = t84;

    // 0x1418e76fc: mov rsi, r8
    rsi = v5583;

    // 0x1418e76ff: shr rsi, 0x3c
    rsi = t85;

    // 0x1418e7703: mov r11, r8
    r11 = v5583;

    // 0x1418e7708: shr r11, cl
    r11 = t86;

    // 0x1418e770b: mov ecx, esi
    rcx = t87;

    // 0x1418e770d: shr r11, cl
    r11 = t88;

    // 0x1418e7710: xor r11, r8
    r11 = t89;

    // 0x1418e7713: imul r11, rdi
    r11 = t90;

    // 0x1418e7717: xor r11, r10
    r11 = t91;

    // 0x1418e7724: xor rcx, r11
    rcx = t92;

    // 0x1418e7727: imul r12, r9
    r12 = t93;

    // 0x1418e7739: mov r9, r15
    r9 = v4510;

    // 0x1418e774d: sub rdi, r12
    rdi = t94;

    // 0x1418e7750: add rdi, 0x11496
    rdi = t95;

    // 0x1418e7757: imul rdi, rsi
    rdi = v5693;

    // 0x1418e775b: or rcx, rax
    rcx = t96;

    // 0x1418e775e: sete al
    rax = t97;

    // 0x1418e776b: mov r11, r14
    r11 = v5574;

    // 0x1418e776e: mov rbx, r14
    rbx = v5574;

    // 0x1418e7771: xor r11, r8
    r11 = t98;

    // 0x1418e7774: imul r11, r8
    r11 = t99;

    // 0x1418e7778: mov rsi, r11
    rsi = v5727;

    // 0x1418e777b: shr rsi, 0x3c
    rsi = t100;

    // 0x1418e777f: mov r14, r11
    r14 = v5727;

    // 0x1418e7784: shr r14, cl
    r14 = t101;

    // 0x1418e7787: mov ecx, esi
    rcx = t102;

    // 0x1418e7789: shr r14, cl
    r14 = t103;

    // 0x1418e778c: xor r14, r11
    r14 = t104;

    // 0x1418e778f: imul r14, r8
    r14 = t105;

    // 0x1418e7793: mov rsi, r15
    rsi = v4510;

    // 0x1418e7796: and sil, al
    rsi = t106;

    // 0x1418e7799: xor r14, r10
    r14 = t107;

    // 0x1418e77ae: sete cl
    rcx = t108;

    // 0x1418e77b1: movzx eax, sil
    rax = t109;

    // 0x1418e77b5: and ecx, eax
    rcx = t110;

    // 0x1418e77b7: mov r9, rcx
    r9 = v5807;

    // 0x1418e77cb: mov r8, rbx
    r8 = v5718;

    // 0x1418e77ce: xor r8, rax
    r8 = t111;

    // 0x1418e77d1: imul r8, rax
    r8 = t112;

    // 0x1418e77d5: mov rsi, r8
    rsi = v5838;

    // 0x1418e77d8: shr rsi, 0x3c
    rsi = t113;

    // 0x1418e77dc: mov r11, r8
    r11 = v5838;

    // 0x1418e77e1: shr r11, cl
    r11 = t114;

    // 0x1418e77e4: mov ecx, esi
    rcx = t115;

    // 0x1418e77e6: shr r11, cl
    r11 = t116;

    // 0x1418e77e9: xor r11, r8
    r11 = t117;

    // 0x1418e77ec: imul r11, rax
    r11 = t118;

    // 0x1418e77f0: xor r11, r10
    r11 = t119;

    // 0x1418e77f3: add rdi, r12
    rdi = t120;

    // 0x1418e77f6: sub r11, rdi
    r11 = t121;

    // 0x1418e7803: add rsi, r11
    rsi = t122;

    // 0x1418e7806: imul rsi, r9
    rsi = t123;

    // 0x1418e780a: add rsi, rdi
    rsi = t124;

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
    r9 = t125;

    // 0x1418e7836: mov ecx, r9d
    rcx = t126;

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
    rcx = t127;

    // 0x1418e7868: mov ebx, r9d
    rbx = t128;

    // 0x1418e788b: mov r11, r14
    r11 = v5988;

    // 0x1418e788e: xor r11, r10
    r11 = v6056;

    // 0x1418e7895: mov rdx, r11
    rdx = v6067;

    // 0x1418e789c: mov rax, r11
    rax = v6067;

    // 0x1418e789f: mov ecx, r9d
    rcx = t129;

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
    rcx = t128;

    // 0x1418e7925: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2916;

    // 0x1418e7938: sub r8, rsi
    r8 = t130;

    // 0x1418e7942: imul r8, rax
    r8 = v6256;

    // 0x1418e794a: mov rax, rcx
    rax = v6187;

    // 0x1418e7962: lea rax, [rsi + r8]
    rax = t131;

    // 0x1418e7970: sub r10, rax
    r10 = t132;

    // 0x1418e7973: imul r10, rcx
    r10 = v6341;

    // 0x1418e7977: add rax, r10
    rax = t133;

    // 0x1418e7984: sub rcx, rax
    rcx = t134;

    // 0x1418e7987: mov r8, rcx
    r8 = v6363;

    // 0x1418e7994: mov r12, qword ptr [rbp - 0x30]
    r12 = v3051;

    // 0x1418e7998: mov r14, r12
    r14 = v6375;

    // 0x1418e799b: xor r14, r11
    r14 = t135;

    // 0x1418e799e: imul r14, r11
    r14 = t136;

    // 0x1418e79a2: mov rdx, r14
    rdx = v6386;

    // 0x1418e79a5: shr rdx, 0x3c
    rdx = t137;

    // 0x1418e79b7: mov rdi, r14
    rdi = v6386;

    // 0x1418e79bc: shr rdi, cl
    rdi = t138;

    // 0x1418e79bf: mov ecx, edx
    rcx = t139;

    // 0x1418e79c1: shr rdi, cl
    rdi = t140;

    // 0x1418e79c4: xor rdi, r14
    rdi = t141;

    // 0x1418e79d1: mov r15, r12
    r15 = v6375;

    // 0x1418e79d4: mov rbx, r12
    rbx = v6375;

    // 0x1418e79d7: xor r15, r14
    r15 = t142;

    // 0x1418e79da: imul r15, r14
    r15 = t143;

    // 0x1418e79de: mov rdx, r15
    rdx = v6468;

    // 0x1418e79e1: shr rdx, 0x3c
    rdx = t144;

    // 0x1418e79e5: mov r12, r15
    r12 = v6468;

    // 0x1418e79ea: shr r12, cl
    r12 = t145;

    // 0x1418e79ed: mov ecx, edx
    rcx = t146;

    // 0x1418e79ef: shr r12, cl
    r12 = t147;

    // 0x1418e79f2: imul rdi, r11
    rdi = t148;

    // 0x1418e79f6: xor r12, r15
    r12 = t149;

    // 0x1418e79f9: imul r12, r14
    r12 = t150;

    // 0x1418e7a00: mov r13, qword ptr [rbp - 0xa0]
    r13 = v2976;

    // 0x1418e7a11: imul r8, rcx
    r8 = v6371;

    // 0x1418e7a19: xor r12, rdi
    r12 = t151;

    // 0x1418e7a2b: sete dl
    rdx = t152;

    // 0x1418e7a2e: mov r12, rdx
    r12 = v6580;

    // 0x1418e7a42: mov r14, rbx
    r14 = v6459;

    // 0x1418e7a45: mov r11, rbx
    r11 = v6459;

    // 0x1418e7a48: xor r14, r8
    r14 = t153;

    // 0x1418e7a4b: imul r14, r8
    r14 = t154;

    // 0x1418e7a4f: mov rdx, r14
    rdx = v6608;

    // 0x1418e7a52: shr rdx, 0x3c
    rdx = t155;

    // 0x1418e7a56: mov r15, r14
    r15 = v6608;

    // 0x1418e7a5b: shr r15, cl
    r15 = t156;

    // 0x1418e7a5e: mov ecx, edx
    rcx = t157;

    // 0x1418e7a60: shr r15, cl
    r15 = t158;

    // 0x1418e7a63: xor r15, r14
    r15 = t159;

    // 0x1418e7a66: imul r15, r8
    r15 = t160;

    // 0x1418e7a6a: xor r15, rdi
    r15 = t161;

    // 0x1418e7a7a: sete bl
    rbx = t162;

    // 0x1418e7a8a: mov r14, r11
    r14 = v6599;

    // 0x1418e7a8d: mov r8, r11
    r8 = v6599;

    // 0x1418e7a90: xor r14, r9
    r14 = t163;

    // 0x1418e7a93: imul r14, r9
    r14 = t164;

    // 0x1418e7a97: mov rdx, r14
    rdx = v6689;

    // 0x1418e7a9a: shr rdx, 0x3c
    rdx = t165;

    // 0x1418e7a9e: mov r15, r14
    r15 = v6689;

    // 0x1418e7aa3: shr r15, cl
    r15 = t166;

    // 0x1418e7aa6: mov ecx, edx
    rcx = t167;

    // 0x1418e7aa8: shr r15, cl
    r15 = t168;

    // 0x1418e7aab: xor r15, r14
    r15 = t169;

    // 0x1418e7aae: imul r15, r9
    r15 = t170;

    // 0x1418e7ab2: mov r11d, r12d
    r11 = t171;

    // 0x1418e7ab5: and r11b, bl
    r11 = t172;

    // 0x1418e7ab8: and r11b, r13b
    r11 = t173;

    // 0x1418e7abb: xor r15, rdi
    r15 = t174;

    // 0x1418e7acd: sete dl
    rdx = t175;

    // 0x1418e7ad0: mov ebx, edx
    rbx = t176;

    // 0x1418e7ae2: xor r8, r14
    r8 = t177;

    // 0x1418e7ae5: imul r8, r14
    r8 = t178;

    // 0x1418e7ae9: mov rdx, r8
    rdx = v6796;

    // 0x1418e7aec: shr rdx, 0x3c
    rdx = t179;

    // 0x1418e7af0: mov r12, r8
    r12 = v6796;

    // 0x1418e7af5: shr r12, cl
    r12 = t180;

    // 0x1418e7af8: mov ecx, edx
    rcx = t181;

    // 0x1418e7afa: shr r12, cl
    r12 = t182;

    // 0x1418e7afd: xor r12, r8
    r12 = t183;

    // 0x1418e7b00: imul r12, r14
    r12 = t184;

    // 0x1418e7b04: xor r12, rdi
    r12 = t185;

    // 0x1418e7b07: sub r12, rsi
    r12 = t186;

    // 0x1418e7b0a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6277;

    // 0x1418e7b0e: sub r12, rcx
    r12 = t187;

    // 0x1418e7b11: sub r12, r10
    r12 = t188;

    // 0x1418e7b14: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6541;

    // 0x1418e7b18: sub r12, rdx
    r12 = t189;

    // 0x1418e7b25: add rax, r12
    rax = t190;

    // 0x1418e7b28: add rsi, qword ptr [rbp - 0x108]
    rsi = t191;

    // 0x1418e7b2f: add rsi, rcx
    rsi = t192;

    // 0x1418e7b32: add rsi, r10
    rsi = t193;

    // 0x1418e7b35: add rsi, rdx
    rsi = t194;

    // 0x1418e7b42: add rcx, rsi
    rcx = t195;

    // 0x1418e7b45: movzx edx, r11b
    rdx = t196;

    // 0x1418e7b49: and edx, ebx
    rdx = t197;

    // 0x1418e7b4f: imul rax, rdx
    rax = t198;

    // 0x1418e7b53: add rcx, rax
    rcx = t199;

    // 0x1418e7b5a: mov r12, qword ptr [rbp - 0x78]
    r12 = v3012;

    // 0x1418e7b5e: mov rax, r12
    rax = v6982;

    // 0x1418e7b61: mov r9, qword ptr [rbp - 0x90]
    r9 = v2897;

    // 0x1418e7b68: sub rax, r9
    rax = t200;

    // 0x1418e7b6b: mov r13, qword ptr [rbp - 0x68]
    r13 = v5467;

    // 0x1418e7b6f: imul r13, rax
    r13 = t201;

    // 0x1418e7b78: mov r10, qword ptr [rbp - 0x48]
    r10 = v3064;

    // 0x1418e7b7c: mov esi, r10d
    rsi = t202;

    // 0x1418e7b7f: and esi, ebx
    rsi = t203;

    // 0x1418e7b87: mov ecx, r10d
    rcx = t204;

    // 0x1418e7b8a: and ecx, r8d
    rcx = t205;

    // 0x1418e7b8d: add ecx, ecx
    rcx = t206;

    // 0x1418e7b8f: add r8d, r10d
    r8 = t207;

    // 0x1418e7b92: and r8d, ebx
    r8 = t208;

    // 0x1418e7b95: neg ecx
    rcx = t209;

    // 0x1418e7b97: lea r14d, [r10 + rcx]
    r14 = t210;

    // 0x1418e7b9b: add r14d, 0x9196c7
    r14 = t211;

    // 0x1418e7ba2: and r14d, ebx
    r14 = t212;

    // 0x1418e7ba5: mov rcx, r10
    rcx = v7004;

    // 0x1418e7ba8: shr rcx, 0x19
    rcx = t213;

    // 0x1418e7bac: mov edx, ecx
    rdx = t214;

    // 0x1418e7bae: and edx, ebx
    rdx = t215;

    // 0x1418e7bb0: mov rdi, r10
    rdi = v7004;

    // 0x1418e7bb3: mov r11, r10
    r11 = v7004;

    // 0x1418e7bb6: shr rdi, 0x18
    rdi = t216;

    // 0x1418e7bba: and edi, 0x134e3ea
    rdi = t217;

    // 0x1418e7bc6: seta r10b
    r10 = t218;

    // 0x1418e7bcd: adc ecx, 0x19a71f5
    rcx = t219;

    // 0x1418e7bd3: mov esi, ecx
    rsi = t219;

    // 0x1418e7bd5: sub esi, edi
    rsi = t220;

    // 0x1418e7bd7: sub esi, r10d
    rsi = t221;

    // 0x1418e7bda: mov r8d, esi
    r8 = t221;

    // 0x1418e7bdd: shl rsi, 0x19
    rsi = t222;

    // 0x1418e7be1: or r14, rsi
    r14 = t223;

    // 0x1418e7be4: and r8d, ebx
    r8 = t224;

    // 0x1418e7be7: mov rsi, r11
    rsi = v7107;

    // 0x1418e7bea: shr rsi, 0x32
    rsi = t225;

    // 0x1418e7bee: shr r11, 0x31
    r11 = t226;

    // 0x1418e7bf2: and r11d, 0x3af9
    r11 = t227;

    // 0x1418e7bf9: and ecx, ebx
    rcx = t228;

    // 0x1418e7bfb: or edi, r10d
    rdi = t229;

    // 0x1418e7bfe: neg edi
    rdi = t230;

    // 0x1418e7c09: sete r15b
    r15 = t231;

    // 0x1418e7c0d: and r15d, r10d
    r15 = t232;

    // 0x1418e7c15: seta dil
    rdi = t233;

    // 0x1418e7c19: or edi, r15d
    rdi = t234;

    // 0x1418e7c1c: add edi, r11d
    rdi = t235;

    // 0x1418e7c21: adc si, 0
    rsi = t236;

    // 0x1418e7c25: sub esi, edi
    rsi = t237;

    // 0x1418e7c27: add esi, 0x3d7c
    rsi = t238;

    // 0x1418e7c2d: shl rsi, 0x32
    rsi = t239;

    // 0x1418e7c3b: and r14, rcx
    r14 = t240;

    // 0x1418e7c3e: mov rcx, r13
    rcx = v6998;

    // 0x1418e7c41: lea rdx, [r9 + r13]
    rdx = t241;

    // 0x1418e7c45: sub r14, rdx
    r14 = t242;

    // 0x1418e7c48: add r14, rsi
    r14 = t243;

    // 0x1418e7c4b: imul r14, qword ptr [rbp - 0x60]
    r14 = v7371;

    // 0x1418e7c50: add rcx, r14
    rcx = t244;

    // 0x1418e7c53: sub rax, rcx
    rax = t245;

    // 0x1418e7c60: imul rsi, r12
    rsi = t246;

    // 0x1418e7c64: mov r9, rax
    r9 = v7391;

    // 0x1418e7c67: mov r15, qword ptr [rbp - 0xc8]
    r15 = v5807;

    // 0x1418e7c6e: imul r9, r15
    r9 = t247;

    // 0x1418e7c72: mov r10, qword ptr [rbp - 0x88]
    r10 = v2805;

    // 0x1418e7c82: mov r8, qword ptr [rbp - 0x58]
    r8 = v4458;

    // 0x1418e7c86: mov rdi, r8
    rdi = v7432;

    // 0x1418e7c8c: sub rdi, rdx
    rdi = t248;

    // 0x1418e7c8f: sub rdi, r14
    rdi = t249;

    // 0x1418e7c92: sub rdi, r9
    rdi = t250;

    // 0x1418e7c95: mov r12, qword ptr [rbp - 0x40]
    r12 = v6264;

    // 0x1418e7c99: imul rdi, r12
    rdi = v7459;

    // 0x1418e7c9d: sub rsi, rdx
    rsi = t251;

    // 0x1418e7ca0: sub rsi, r14
    rsi = t252;

    // 0x1418e7ca3: sub rsi, r9
    rsi = t253;

    // 0x1418e7ca6: sub rsi, rdi
    rsi = t254;

    // 0x1418e7cb2: mov r10, r8
    r10 = v7432;

    // 0x1418e7cb8: sub r10, rdx
    r10 = t248;

    // 0x1418e7cbb: sub r10, r14
    r10 = t255;

    // 0x1418e7cbe: sub r10, r9
    r10 = t256;

    // 0x1418e7cc1: sub r10, rdi
    r10 = t257;

    // 0x1418e7cc4: add rdi, r9
    rdi = t258;

    // 0x1418e7cc7: add r14, rdx
    r14 = t259;

    // 0x1418e7cca: sub rax, rdi
    rax = t260;

    // 0x1418e7ccd: add r14, rdi
    r14 = t261;

    // 0x1418e7cd0: mov r13, qword ptr [rbp - 0x38]
    r13 = v6319;

    // 0x1418e7cd4: imul rsi, r13
    rsi = v7497;

    // 0x1418e7cd8: sub r10, rsi
    r10 = t262;

    // 0x1418e7cdb: sub rax, rsi
    rax = t263;

    // 0x1418e7cde: add r14, rsi
    r14 = t264;

    // 0x1418e7ce1: imul r10, qword ptr [rbp - 0x28]
    r10 = v7601;

    // 0x1418e7ce6: sub rax, r10
    rax = t265;

    // 0x1418e7ce9: add r14, r10
    r14 = t266;

    // 0x1418e7cec: imul rax, qword ptr [rbp - 0x10]
    rax = t267;

    // 0x1418e7cf1: add r14, rax
    r14 = t268;

    // 0x1418e7cf8: mov r8, qword ptr [rbp - 0x98]
    r8 = v3105;

    // 0x1418e7cff: mov rcx, r8
    rcx = v7668;

    // 0x1418e7d10: mov rax, rcx
    rax = v7672;

    // 0x1418e7d16: mov rsi, rax
    rsi = v7683;

    // 0x1418e7d19: mov rdi, rdx
    rdi = v7684;

    // 0x1418e7d3e: add rax, rsi
    rax = v7688;

    // 0x1418e7d6a: mov rcx, rax
    rcx = v7720;

    // 0x1418e7d75: mov r9, rax
    r9 = v7720;

    // 0x1418e7da8: mov r8, rax
    r8 = v7720;

    // 0x1418e7e1a: mov rax, r14
    rax = v8095;

    // 0x1418e7e1d: or rax, qword ptr [rbp - 0xf8]
    rax = v2854;

    // 0x1418e7e24: or rax, r15
    rax = v7407;

    // 0x1418e7e2b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3025;

    // 0x1418e7e2f: sub rdx, rdi
    rdx = t269;

    // 0x1418e7e32: mov rcx, rdx
    rcx = v8131;

    // 0x1418e7e35: imul rcx, rax
    rcx = t270;

    // 0x1418e7e39: add rdi, rcx
    rdi = t271;

    // 0x1418e7e3c: mov r10, qword ptr [rbp - 0x30]
    r10 = v3051;

    // 0x1418e7e40: sub r10, rdi
    r10 = t272;

    // 0x1418e7e43: imul r10, r12
    r10 = v8155;

    // 0x1418e7e47: add rcx, r10
    rcx = t273;

    // 0x1418e7e4a: sub rdx, rcx
    rdx = t274;

    // 0x1418e7e51: imul r13, rdx
    r13 = v8175;

    // 0x1418e7e5c: lea rax, [rdi + r10]
    rax = t275;

    // 0x1418e7e60: add rax, r13
    rax = t276;

    // 0x1418e7e6f: mov rax, qword ptr [rbp - 0x48]
    rax = v3064;

    // 0x1418e7e73: mov ecx, eax
    rcx = t277;

    // 0x1418e7e75: and ecx, edx
    rcx = t278;

    // 0x1418e7e77: add ecx, ecx
    rcx = t279;

    // 0x1418e7e79: lea r8d, [rax + rdx]
    r8 = t280;

    // 0x1418e7e82: and r8d, ebx
    r8 = t281;

    // 0x1418e7e85: neg ecx
    rcx = t282;

    // 0x1418e7e87: add ecx, eax
    rcx = t283;

    // 0x1418e7e89: add ecx, 0xdf44dc9
    rcx = t284;

    // 0x1418e7e8f: and ecx, ebx
    rcx = t285;

    // 0x1418e7e91: mov r12, rax
    r12 = v8232;

    // 0x1418e7e94: shr r12, 0x1d
    r12 = t286;

    // 0x1418e7e98: mov rsi, rax
    rsi = v8232;

    // 0x1418e7e9b: shr rsi, 0x1c
    rsi = t287;

    // 0x1418e7e9f: and esi, 0x11c4274c
    rsi = t288;

    // 0x1418e7eab: setb r11b
    r11 = t289;

    // 0x1418e7eb4: seta dl
    rdx = t290;

    // 0x1418e7eb7: add r12d, r11d
    r12 = t291;

    // 0x1418e7ec0: lea r15d, [r12 + r9]
    r15 = t292;

    // 0x1418e7ec4: mov r8d, r15d
    r8 = t292;

    // 0x1418e7ec7: sub r15d, esi
    r15 = t293;

    // 0x1418e7eca: sub r15d, edx
    r15 = t294;

    // 0x1418e7ecd: mov r13d, r15d
    r13 = t294;

    // 0x1418e7ed0: shl r15, 0x1d
    r15 = t295;

    // 0x1418e7ed4: or rcx, r15
    rcx = t296;

    // 0x1418e7ed7: and r8d, ebx
    r8 = t297;

    // 0x1418e7eda: and r13d, ebx
    r13 = t298;

    // 0x1418e7edd: mov r15, rax
    r15 = v8232;

    // 0x1418e7ee0: shr r15, 0x3a
    r15 = t299;

    // 0x1418e7ee4: shr rax, 0x39
    rax = t300;

    // 0x1418e7ee8: and al, 0x1b
    rax = t301;

    // 0x1418e7ef1: sete r12b
    r12 = t302;

    // 0x1418e7ef5: and r11b, r12b
    r11 = t303;

    // 0x1418e7efb: setb r9b
    r9 = t304;

    // 0x1418e7eff: or r9b, r11b
    r9 = t305;

    // 0x1418e7f05: seta r8b
    r8 = t306;

    // 0x1418e7f09: or esi, edx
    rsi = t307;

    // 0x1418e7f0b: neg esi
    rsi = t308;

    // 0x1418e7f13: sete sil
    rsi = t309;

    // 0x1418e7f17: and dl, sil
    rdx = t310;

    // 0x1418e7f1a: or dl, r8b
    rdx = t311;

    // 0x1418e7f1d: add dl, al
    rdx = t312;

    // 0x1418e7f1f: add r9b, r15b
    r9 = t313;

    // 0x1418e7f22: sub r9b, dl
    r9 = t314;

    // 0x1418e7f25: add r9b, 0x2d
    r9 = t315;

    // 0x1418e7f29: movzx edx, r9b
    rdx = t316;

    // 0x1418e7f2d: shl rdx, 0x3a
    rdx = t317;

    // 0x1418e7f3b: and rcx, rax
    rcx = t318;

    // 0x1418e7f3e: or rcx, rdx
    rcx = t319;

    // 0x1418e7f41: mov r8, qword ptr [rbp - 0x10]
    r8 = v6941;

    // 0x1418e7f45: mov rdx, r14
    rdx = v8095;

    // 0x1418e7f48: or rdx, r8
    rdx = v8593;

    // 0x1418e7f4f: or rdx, qword ptr [rbp - 0x100]
    rdx = v8597;

    // 0x1418e7f56: mov rax, qword ptr [rbp - 0x30]
    rax = v3051;

    // 0x1418e7f5a: sub rax, rcx
    rax = t320;

    // 0x1418e7f5d: imul rax, rdx
    rax = t321;

    // 0x1418e7f61: add rax, rcx
    rax = t322;

    // 0x1418e7f68: sub rcx, rdi
    rcx = t323;

    // 0x1418e7f6b: sub rcx, r10
    rcx = t324;

    // 0x1418e7f6e: mov rsi, qword ptr [rbp - 0x110]
    rsi = v8194;

    // 0x1418e7f75: sub rcx, rsi
    rcx = t325;

    // 0x1418e7f78: mov rax, qword ptr [rbp - 0x50]
    rax = v8175;

    // 0x1418e7f7c: sub rax, rsi
    rax = t326;

    // 0x1418e7f7f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6528;

    // 0x1418e7f83: imul rcx, rdi
    rcx = v8673;

    // 0x1418e7f87: mov rsi, qword ptr [rbp - 0x118]
    rsi = v8211;

    // 0x1418e7f8e: add rsi, rcx
    rsi = t327;

    // 0x1418e7f91: sub rax, rcx
    rax = t328;

    // 0x1418e7f94: imul rax, r8
    rax = t329;

    // 0x1418e7f98: add rax, rsi
    rax = t330;

    // 0x1418e7f9f: mov rax, qword ptr [rbp - 0x80]
    rax = v3038;

    // 0x1418e7fa3: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3077;

    // 0x1418e7fc1: imul r15, rdx
    r15 = t331;

    // 0x1418e7fc5: add r15, qword ptr [rbp - 0x160]
    r15 = t332;

    // 0x1418e7fcc: mov rdx, qword ptr [rbp - 0x120]
    rdx = v6225;

    // 0x1418e7fda: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2946;

    // 0x1418e7fe1: or rcx, rdi
    rcx = v8691;

    // 0x1418e7feb: mov rax, r8
    rax = v8593;

    // 0x1418e7fee: or rax, rcx
    rax = t333;

    // 0x1418e8000: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4393;

    // 0x1418e800b: or rdx, rax
    rdx = v8811;

    // 0x1418e801c: imul rax, rdx
    rax = t334;

    // 0x1418e802a: add rcx, rax
    rcx = t335;

    // 0x1418e802d: imul rcx, rsi
    rcx = t336;

    // 0x1418e8035: mov r10, qword ptr [rbp - 0x58]
    r10 = v4458;

    // 0x1418e8043: mov rcx, r10
    rcx = v8891;

    // 0x1418e806e: mov rdi, qword ptr [rbp - 0x148]
    rdi = v4827;

    // 0x1418e8075: mov r8, qword ptr [rbp - 0x140]
    r8 = v4989;

    // 0x1418e8097: or r11, rdi
    r11 = v8989;

    // 0x1418e809d: mov rdi, r10
    rdi = v8891;

    // 0x1418e80f2: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3092;

    // 0x1418e80f9: sub r11, rdx
    r11 = t337;

    // 0x1418e80fc: add r11, rcx
    r11 = v9175;

    // 0x1418e80ff: imul r11, qword ptr [rbp - 0x40]
    r11 = v9183;

    // 0x1418e8104: add rdx, r11
    rdx = t338;

    // 0x1418e811f: sub rax, rdx
    rax = t339;

    // 0x1418e812c: add rsi, rax
    rsi = t340;

    // 0x1418e812f: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3118;

    // 0x1418e8136: mov eax, edx
    rax = t341;

    // 0x1418e8138: or eax, r10d
    rax = t341;

    // 0x1418e813b: lea r12d, [r10 + rdx]
    r12 = t342;

    // 0x1418e813f: mov edi, r12d
    rdi = t342;

    // 0x1418e8145: imul rsi, qword ptr [rbp - 0x38]
    rsi = v9233;

    // 0x1418e814a: mov ecx, edx
    rcx = t343;

    // 0x1418e8151: and ecx, ebx
    rcx = t344;

    // 0x1418e8153: and edi, ebx
    rdi = t345;

    // 0x1418e8158: mov rax, rdx
    rax = v9241;

    // 0x1418e815b: mov r14, rdx
    r14 = v9241;

    // 0x1418e815e: shr rax, 0x1d
    rax = t346;

    // 0x1418e8162: mov r9d, eax
    r9 = t347;

    // 0x1418e8165: and r9d, ebx
    r9 = t348;

    // 0x1418e8168: mov r13, r10
    r13 = v8891;

    // 0x1418e816f: lea r8d, [rax + r13]
    r8 = t349;

    // 0x1418e8173: or eax, r13d
    rax = t350;

    // 0x1418e8182: seta cl
    rcx = t351;

    // 0x1418e8185: add r8d, edx
    r8 = t349;

    // 0x1418e8188: mov edi, r8d
    rdi = t349;

    // 0x1418e818b: and edi, ebx
    rdi = t352;

    // 0x1418e8190: sub r8d, ecx
    r8 = t353;

    // 0x1418e8193: and ebx, r8d
    rbx = t354;

    // 0x1418e8196: shl r8, 0x1d
    r8 = t355;

    // 0x1418e819a: or r12, r8
    r12 = v9417;

    // 0x1418e81a1: mov r8, r14
    r8 = v9300;

    // 0x1418e81a4: shr r8, 0x3a
    r8 = t356;

    // 0x1418e81ab: or r14b, r8b
    r14 = t357;

    // 0x1418e81b1: seta r9b
    r9 = t358;

    // 0x1418e81cb: mov r9, qword ptr [rbp - 0x188]
    r9 = v2673;

    // 0x1418e81d2: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6963;

    // 0x1418e81d9: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7649;

    // 0x1418e81e1: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8719;

    // 0x1418e81ed: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8636;

    // 0x1418e81f5: seta dil
    rdi = t359;

    // 0x1418e81f9: mov rbx, qword ptr [rbp - 0x80]
    rbx = v8876;

    // 0x1418e8204: mov r15, r9
    r15 = v9505;

    // 0x1418e8207: add eax, ecx
    rax = t360;

    // 0x1418e8209: neg eax
    rax = t361;

    // 0x1418e8210: sete al
    rax = t362;

    // 0x1418e8213: add r10b, r8b
    r10 = t357;

    // 0x1418e8216: add r10b, dl
    r10 = t357;

    // 0x1418e8219: and cl, al
    rcx = t363;

    // 0x1418e821b: or cl, dil
    rcx = t364;

    // 0x1418e821e: add cl, r14b
    rcx = t365;

    // 0x1418e8221: sub r10b, cl
    r10 = t366;

    // 0x1418e822e: and r12, rax
    r12 = t367;

    // 0x1418e8231: movzx eax, r10b
    rax = t368;

    // 0x1418e8235: shl rax, 0x3a
    rax = t369;

    // 0x1418e8239: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v9195;

    // 0x1418e8240: sub r12, rcx
    r12 = t370;

    // 0x1418e8243: add r12, rax
    r12 = t371;

    // 0x1418e8246: lea rax, [rcx + rsi]
    rax = t372;

    // 0x1418e824a: sub r12, rsi
    r12 = t373;

    // 0x1418e824d: add rsi, r11
    rsi = t374;

    // 0x1418e8250: mov r13, qword ptr [rbp - 0x28]
    r13 = v6528;

    // 0x1418e8254: imul r12, r13
    r12 = v9700;

    // 0x1418e8258: add rax, r12
    rax = t375;

    // 0x1418e825b: add rsi, r12
    rsi = t376;

    // 0x1418e825e: neg rsi
    rsi = t377;

    // 0x1418e8261: mov r12, qword ptr [rbp - 0x10]
    r12 = v6941;

    // 0x1418e8265: imul rsi, r12
    rsi = t378;

    // 0x1418e8269: add rsi, rax
    rsi = t379;

    // 0x1418e8273: mov rax, qword ptr [rbp - 0x170]
    rax = v4198;

    // 0x1418e827e: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4172;

    // 0x1418e8285: or rcx, rax
    rcx = v9780;

    // 0x1418e8295: mov rax, qword ptr [rbp - 0x168]
    rax = v4276;

    // 0x1418e82a0: or rcx, rax
    rcx = v9791;

    // 0x1418e82a3: mov rax, qword ptr [rbp - 0x98]
    rax = v3105;

    // 0x1418e82ad: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v8791;

    // 0x1418e82b4: mov r8, qword ptr [rbp - 0x48]
    r8 = v8597;

    // 0x1418e82b8: or rdi, r8
    rdi = t380;

    // 0x1418e82bb: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6319;

    // 0x1418e82bf: or rdi, rbx
    rdi = t381;

    // 0x1418e82c2: imul rax, rdi
    rax = t382;

    // 0x1418e82c6: add rax, rcx
    rax = t383;

    // 0x1418e82da: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3132;

    // 0x1418e82e1: imul rax, rdx
    rax = t384;

    // 0x1418e82ef: imul rcx, rdx
    rcx = t385;

    // 0x1418e82f3: add rcx, qword ptr [rbp - 0xe0]
    rcx = t386;

    // 0x1418e82fa: imul rcx, qword ptr [rbp - 0x20]
    rcx = t387;

    // 0x1418e82ff: add rcx, rax
    rcx = t388;

    // 0x1418e8321: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2854;

    // 0x1418e8328: or rsi, r13
    rsi = v9716;

    // 0x1418e832b: mov r14, qword ptr [rbp - 0x40]
    r14 = v6264;

    // 0x1418e8332: mov r11, qword ptr [rbp - 0xc8]
    r11 = v5807;

    // 0x1418e8339: or rsi, r11
    rsi = t389;

    // 0x1418e833c: or rsi, r8
    rsi = t390;

    // 0x1418e833f: mov rax, qword ptr [rbp - 0xd0]
    rax = v3145;

    // 0x1418e8346: sub rax, rcx
    rax = t391;

    // 0x1418e8353: add rax, rdx
    rax = t392;

    // 0x1418e8356: or rsi, rbx
    rsi = t393;

    // 0x1418e8359: imul rsi, rax
    rsi = t394;

    // 0x1418e836a: add rsi, rax
    rsi = t395;

    // 0x1418e8374: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2897;

    // 0x1418e837b: mov r8, qword ptr [rbp - 0x180]
    r8 = v3197;

    // 0x1418e8382: sub rsi, r8
    rsi = v10023;

    // 0x1418e8385: imul rsi, rdi
    rsi = t396;

    // 0x1418e8389: add rsi, r8
    rsi = v10035;

    // 0x1418e838c: mov r8, rsi
    r8 = v10039;

    // 0x1418e838f: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v3171;

    // 0x1418e83a7: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v3158;

    // 0x1418e83c8: mov r8, qword ptr [rbp - 0x100]
    r8 = v2824;

    // 0x1418e83d3: mov edi, dword ptr [rbp - 0xbc]
    rdi = t397;

    // 0x1418e83d9: and dil, byte ptr [rbp - 1]
    rdi = t398;

    // 0x1418e83dd: and dil, byte ptr [rbp - 0xa0]
    rdi = t399;

    // 0x1418e83e4: movzx edi, dil
    rdi = t400;

    // 0x1418e83e8: mov r10, qword ptr [rbp - 0x138]
    r10 = v6580;

    // 0x1418e83ef: and r10d, edi
    r10 = t401;

    // 0x1418e83f9: or r10, rdi
    r10 = v10133;

    // 0x1418e8404: add r10, qword ptr [rbp - 0xf0]
    r10 = v3528;

    // 0x1418e8420: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v3184;

    // 0x1418e8427: sub r9, rcx
    r9 = t402;

    // 0x1418e842a: lea rsi, [r9 + rdx]
    rsi = t403;

    // 0x1418e842e: imul rsi, qword ptr [rbp - 0x78]
    rsi = t404;

    // 0x1418e8433: mov rdi, qword ptr [rbp - 0x150]
    rdi = v4636;

    // 0x1418e843d: sub rdi, rsi
    rdi = t405;

    // 0x1418e8440: add rdi, rdx
    rdi = t406;

    // 0x1418e8443: mov rcx, rdi
    rcx = v10236;

    // 0x1418e8446: mov r10, rdi
    r10 = v10236;

    // 0x1418e8449: imul rcx, r14
    rcx = v10244;

    // 0x1418e844d: sub r9, rsi
    r9 = t407;

    // 0x1418e8450: sub r9, rcx
    r9 = t408;

    // 0x1418e8453: add r9, rdx
    r9 = t409;

    // 0x1418e8456: add rsi, rax
    rsi = t410;

    // 0x1418e8459: sub r10, rcx
    r10 = t411;

    // 0x1418e845c: add rsi, rcx
    rsi = t412;

    // 0x1418e8469: mov r8, qword ptr [rbp - 0x60]
    r8 = v5665;

    // 0x1418e846d: imul rax, r8
    rax = v10300;

    // 0x1418e847b: imul r8, rcx
    r8 = v10308;

    // 0x1418e848c: imul rcx, r11
    rcx = t413;

    // 0x1418e8490: sub r8, rcx
    r8 = t414;

    // 0x1418e849d: add rdx, r8
    rdx = t415;

    // 0x1418e84a0: imul rdx, r14
    rdx = v10338;

    // 0x1418e84a4: sub r8, rdx
    r8 = t416;

    // 0x1418e84b1: add rdi, r8
    rdi = t417;

    // 0x1418e84b4: mov r11, r8
    r11 = v10350;

    // 0x1418e84b7: mov r8, rbx
    r8 = v9835;

    // 0x1418e84ba: imul rdi, rbx
    rdi = v10360;

    // 0x1418e84be: imul r8, r9
    r8 = v10268;

    // 0x1418e84c2: sub r10, r8
    r10 = t418;

    // 0x1418e84c5: sub r9, r8
    r9 = t419;

    // 0x1418e84c8: add rsi, r8
    rsi = t420;

    // 0x1418e84cb: imul r10, r13
    r10 = v10380;

    // 0x1418e84cf: sub r9, r10
    r9 = t421;

    // 0x1418e84d2: add rsi, r10
    rsi = t422;

    // 0x1418e84d5: mov r8, r12
    r8 = v9746;

    // 0x1418e84d8: imul r9, r12
    r9 = t423;

    // 0x1418e84dc: add rsi, r9
    rsi = t424;

    // 0x1418e84fe: or r8, r13
    r8 = t425;

    // 0x1418e8501: sub r11, rdi
    r11 = t426;

    // 0x1418e850e: add rsi, r11
    rsi = t427;

    // 0x1418e8511: imul rsi, r8
    rsi = t428;

    // 0x1418e851c: add rax, rcx
    rax = t429;

    // 0x1418e851f: add rax, rdx
    rax = t430;

    // 0x1418e8522: add rax, rdi
    rax = t431;

    // 0x1418e8525: add rax, rsi
    rax = t432;

    // 0x1418e8532: add rcx, rax
    rcx = t433;

    // 0x1418e8535: add rcx, qword ptr [rbp - 0x18]
    rcx = t434;

    // 0x1418e8539: mov r12, r15
    r12 = v9585;

    // 0x1418e8543: pop rbp
    rbp = v2057;

    // 0x1403ca308: mov rsp, r12
    rsp = v10557;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9520;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9533;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8772;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9557;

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
    r9 = v9752;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9848;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9893;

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
    rbx = v10004;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10047;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10430;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10591;

    // 0x14014ff7b: mov rax, rcx
    rax = v10585;

    // 0x14014ff88: mov r10, rsi
    r10 = v10719;

    // 0x14014ff8b: imul r10, r8
    r10 = t435;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10727;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t436;

    // 0x14014ff96: mov rcx, r10
    rcx = v10727;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t437;

    // 0x14014ff9d: shr rbx, cl
    rbx = t438;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10641;

    // 0x14014ffa3: xor rbx, r10
    rbx = t439;

    // 0x14014ffa6: imul rbx, r8
    rbx = t440;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t441;

    // 0x14014ffad: shl rax, 0x30
    rax = t442;

    // 0x14014ffb1: or rax, r9
    rax = t443;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t444;

    // 0x14014ffc9: neg rcx
    rcx = t445;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t446;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t447;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t448;

    // 0x14014fff8: imul rdx, rbx
    rdx = t449;

    // 0x140150003: sub r9, rdx
    r9 = t450;

    // 0x140150006: mov rdx, rax
    rdx = v10783;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t451;
    *(uint8_t*)0x7fff001fee4e = t452;
    *(uint8_t*)0x7fff001fee4d = t453;
    *(uint8_t*)0x7fff001fee4c = t454;
    *(uint8_t*)0x7fff001fee4b = t455;
    *(uint8_t*)0x7fff001fee4a = t456;
    *(uint8_t*)0x7fff001fee49 = t457;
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
    *(uint8_t*)0x7fff001fee77 = t458;
    *(uint8_t*)0x7fff001fee76 = t459;
    *(uint8_t*)0x7fff001fee75 = t460;
    *(uint8_t*)0x7fff001fee74 = t461;
    *(uint8_t*)0x7fff001fee73 = t462;
    *(uint8_t*)0x7fff001fee72 = t463;
    *(uint8_t*)0x7fff001fee71 = t464;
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
    *(uint8_t*)0x7fff001fee97 = t465;
    *(uint8_t*)0x7fff001fee96 = t466;
    *(uint8_t*)0x7fff001fee95 = t467;
    *(uint8_t*)0x7fff001fee94 = t468;
    *(uint8_t*)0x7fff001fee93 = t469;
    *(uint8_t*)0x7fff001fee92 = t470;
    *(uint8_t*)0x7fff001fee91 = t471;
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
    *(uint8_t*)0x7fff001feecf = t472;
    *(uint8_t*)0x7fff001feece = t473;
    *(uint8_t*)0x7fff001feecd = t474;
    *(uint8_t*)0x7fff001feecc = t475;
    *(uint8_t*)0x7fff001feecb = t476;
    *(uint8_t*)0x7fff001feeca = t477;
    *(uint8_t*)0x7fff001feec9 = t478;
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
    *(uint8_t*)0x7fff001fee27 = t479;
    *(uint8_t*)0x7fff001fee26 = t480;
    *(uint8_t*)0x7fff001fee25 = t481;
    *(uint8_t*)0x7fff001fee24 = t482;
    *(uint8_t*)0x7fff001fee23 = t483;
    *(uint8_t*)0x7fff001fee22 = t484;
    *(uint8_t*)0x7fff001fee21 = t485;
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
    *(uint8_t*)0x7fff001fef2f = t486;
    *(uint8_t*)0x7fff001fef2e = t487;
    *(uint8_t*)0x7fff001fef2d = t488;
    *(uint8_t*)0x7fff001fef2c = t489;
    *(uint8_t*)0x7fff001fef2b = t490;
    *(uint8_t*)0x7fff001fef2a = t491;
    *(uint8_t*)0x7fff001fef29 = t492;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t493;
    *(uint8_t*)0x7fff001fef3e = t494;
    *(uint8_t*)0x7fff001fef3d = t495;
    *(uint8_t*)0x7fff001fef3c = t496;
    *(uint8_t*)0x7fff001fef3b = t497;
    *(uint8_t*)0x7fff001fef3a = t498;
    *(uint8_t*)0x7fff001fef39 = t499;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t500;
    *(uint8_t*)0x7fff001fef46 = t501;
    *(uint8_t*)0x7fff001fef45 = t502;
    *(uint8_t*)0x7fff001fef44 = t503;
    *(uint8_t*)0x7fff001fef43 = t504;
    *(uint8_t*)0x7fff001fef42 = t505;
    *(uint8_t*)0x7fff001fef41 = t506;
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
    *(uint8_t*)0x7fff001fef67 = t507;
    *(uint8_t*)0x7fff001fef66 = t508;
    *(uint8_t*)0x7fff001fef65 = t509;
    *(uint8_t*)0x7fff001fef64 = t510;
    *(uint8_t*)0x7fff001fef63 = t511;
    *(uint8_t*)0x7fff001fef62 = t512;
    *(uint8_t*)0x7fff001fef61 = t513;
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
    *(uint8_t*)0x7fff001fef97 = t514;
    *(uint8_t*)0x7fff001fef96 = t515;
    *(uint8_t*)0x7fff001fef95 = t516;
    *(uint8_t*)0x7fff001fef94 = t517;
    *(uint8_t*)0x7fff001fef93 = t518;
    *(uint8_t*)0x7fff001fef92 = t519;
    *(uint8_t*)0x7fff001fef91 = t520;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t521;
    *(uint8_t*)0x7fff001fef9e = t522;
    *(uint8_t*)0x7fff001fef9d = t523;
    *(uint8_t*)0x7fff001fef9c = t524;
    *(uint8_t*)0x7fff001fef9b = t525;
    *(uint8_t*)0x7fff001fef9a = t526;
    *(uint8_t*)0x7fff001fef99 = t527;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t528;
    *(uint8_t*)0x7fff001fefb6 = t529;
    *(uint8_t*)0x7fff001fefb5 = t530;
    *(uint8_t*)0x7fff001fefb4 = t531;
    *(uint8_t*)0x7fff001fefb3 = t532;
    *(uint8_t*)0x7fff001fefb2 = t533;
    *(uint8_t*)0x7fff001fefb1 = t534;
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

    // 0x1403d7e12: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423fb1b9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423fb1ca: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1418e6e01: push rbp
    *(uint8_t*)0x7fff001fee37 = t507;
    *(uint8_t*)0x7fff001fee36 = t508;
    *(uint8_t*)0x7fff001fee35 = t509;
    *(uint8_t*)0x7fff001fee34 = t510;
    *(uint8_t*)0x7fff001fee33 = t511;
    *(uint8_t*)0x7fff001fee32 = t512;
    *(uint8_t*)0x7fff001fee31 = t513;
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
    *(bytes<0>*)<sym> = 0x1bcd477bdf741ef3;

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
    *(bytes<0>*)<sym> = 0x9ff5c27e6975010f;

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
    *(bytes<0>*)<sym> = 0x9ff5c27e69750110;

    // 0x1418e6e63: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2884;

    // 0x1418e6e7b: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4853a306f137a640;

    // 0x1418e6e81: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2916;

    // 0x1418e6e91: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4853a306f137a63f;

    // 0x1418e6e97: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v2946;

    // 0x1418e6eaa: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1bcd477bdf741ef4;

    // 0x1418e6ebe: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t535;
    *(uint8_t*)0x7fff001feda6 = t536;
    *(uint8_t*)0x7fff001feda5 = t537;
    *(uint8_t*)0x7fff001feda4 = t538;
    *(uint8_t*)0x7fff001feda3 = t539;
    *(uint8_t*)0x7fff001feda2 = t540;
    *(uint8_t*)0x7fff001feda1 = t541;
    *(uint64_t*)0x7fff001feda0 = v2897;

    // 0x1418e6ed1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t542;
    *(uint8_t*)0x7fff001fedbe = t543;
    *(uint8_t*)0x7fff001fedbd = t544;
    *(uint8_t*)0x7fff001fedbc = t545;
    *(uint8_t*)0x7fff001fedbb = t546;
    *(uint8_t*)0x7fff001fedba = t547;
    *(uint8_t*)0x7fff001fedb9 = t548;
    *(uint64_t*)0x7fff001fedb8 = v3012;

    // 0x1418e6eda: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t549;
    *(uint8_t*)0x7fff001fede6 = t550;
    *(uint8_t*)0x7fff001fede5 = t551;
    *(uint8_t*)0x7fff001fede4 = t552;
    *(uint8_t*)0x7fff001fede3 = t553;
    *(uint8_t*)0x7fff001fede2 = t554;
    *(uint8_t*)0x7fff001fede1 = t555;
    *(uint64_t*)0x7fff001fede0 = v3025;

    // 0x1418e6ee3: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3038;

    // 0x1418e6eec: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t556;
    *(uint8_t*)0x7fff001fee06 = t557;
    *(uint8_t*)0x7fff001fee05 = t558;
    *(uint8_t*)0x7fff001fee04 = t559;
    *(uint8_t*)0x7fff001fee03 = t560;
    *(uint8_t*)0x7fff001fee02 = t561;
    *(uint8_t*)0x7fff001fee01 = t562;
    *(uint64_t*)0x7fff001fee00 = v3051;

    // 0x1418e6ef8: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t563;
    *(uint8_t*)0x7fff001fedee = t564;
    *(uint8_t*)0x7fff001feded = t565;
    *(uint8_t*)0x7fff001fedec = t566;
    *(uint8_t*)0x7fff001fedeb = t567;
    *(uint8_t*)0x7fff001fedea = t568;
    *(uint8_t*)0x7fff001fede9 = t569;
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
    *(uint8_t*)0x7fff001fed7f = t570;
    *(uint8_t*)0x7fff001fed7e = t571;
    *(uint8_t*)0x7fff001fed7d = t572;
    *(uint8_t*)0x7fff001fed7c = t573;
    *(uint8_t*)0x7fff001fed7b = t574;
    *(uint8_t*)0x7fff001fed7a = t575;
    *(uint8_t*)0x7fff001fed79 = t576;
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
    *(uint8_t*)0x7fff001fed57 = t577;
    *(uint8_t*)0x7fff001fed56 = t578;
    *(uint8_t*)0x7fff001fed55 = t579;
    *(uint8_t*)0x7fff001fed54 = t580;
    *(uint8_t*)0x7fff001fed53 = t581;
    *(uint8_t*)0x7fff001fed52 = t582;
    *(uint8_t*)0x7fff001fed51 = t583;
    *(uint64_t*)0x7fff001fed50 = v3118;

    // 0x1418e6f40: mov eax, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t584;

    // 0x1418e6f48: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t585;
    *(uint8_t*)0x7fff001fec9e = t586;
    *(uint8_t*)0x7fff001fec9d = t587;
    *(uint8_t*)0x7fff001fec9c = t588;
    *(uint8_t*)0x7fff001fec9b = t511;
    *(uint8_t*)0x7fff001fec9a = t512;
    *(uint8_t*)0x7fff001fec99 = t513;
    *(uint64_t*)0x7fff001fec98 = v3132;

    // 0x1418e6f57: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t589;
    *(uint8_t*)0x7fff001fed66 = t590;
    *(uint8_t*)0x7fff001fed65 = t591;
    *(uint8_t*)0x7fff001fed64 = t592;
    *(uint8_t*)0x7fff001fed63 = t593;
    *(uint8_t*)0x7fff001fed62 = t594;
    *(uint8_t*)0x7fff001fed61 = t595;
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
    *(uint8_t*)0x7fff001fec87 = t596;
    *(uint8_t*)0x7fff001fec86 = t597;
    *(uint8_t*)0x7fff001fec85 = t598;
    *(uint8_t*)0x7fff001fec84 = t599;
    *(uint8_t*)0x7fff001fec83 = t600;
    *(uint8_t*)0x7fff001fec82 = t601;
    *(uint8_t*)0x7fff001fec81 = t602;
    *(uint64_t*)0x7fff001fec80 = v3184;

    // 0x1418e6f9c: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x55;
    *(uint8_t*)0x7fff001fecde = 0x7b;
    *(uint8_t*)0x7fff001fecdd = 0x24;
    *(uint8_t*)0x7fff001fecdc = 0x51;
    *(uint8_t*)0x7fff001fecdb = 0xc7;
    *(uint8_t*)0x7fff001fecda = 0x9b;
    *(uint8_t*)0x7fff001fecd9 = 0x5b;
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
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xf0;
    *(uint64_t*)0x7fff001fecd0 = v3240;

    // 0x1418e6fda: mov dword ptr [rax + r11], ecx
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint8_t*)0x7fff001ff0e8 = 0x30;
    *(uint32_t*)0x7fff001ff0e8 = 0x30;

    // 0x1418e7005: mov qword ptr [rdx + r11], r8
    *(uint8_t*)0x7fff001ff0f7 = t589;
    *(uint8_t*)0x7fff001ff0f6 = t590;
    *(uint8_t*)0x7fff001ff0f5 = t591;
    *(uint8_t*)0x7fff001ff0f4 = t592;
    *(uint8_t*)0x7fff001ff0f3 = t593;
    *(uint8_t*)0x7fff001ff0f2 = t594;
    *(uint8_t*)0x7fff001ff0f1 = t595;
    *(uint64_t*)0x7fff001ff0f0 = v3145;

    // 0x1418e7039: mov dword ptr [rdx + r11], ecx
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x2;
    *(uint8_t*)0x7fff001ff100 = 0x40;
    *(uint32_t*)0x7fff001ff100 = 0x240;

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
    *(uint8_t*)0x7fff001feca7 = 0xc0;
    *(uint8_t*)0x7fff001feca6 = 0xf8;
    *(uint8_t*)0x7fff001feca5 = 0x8f;
    *(uint8_t*)0x7fff001feca4 = 0xb0;
    *(uint8_t*)0x7fff001feca3 = 0xb4;
    *(uint8_t*)0x7fff001feca2 = 0x9b;
    *(uint8_t*)0x7fff001feca1 = 0xc0;
    *(uint64_t*)0x7fff001feca0 = v3501;

    // 0x1418e70b1: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3528;

    // 0x1418e70bc: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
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
    *(uint8_t*)0x7fff001ff0ff = t603;
    *(uint8_t*)0x7fff001ff0fe = t604;
    *(uint8_t*)0x7fff001ff0fd = t605;
    *(uint8_t*)0x7fff001ff0fc = t606;
    *(uint8_t*)0x7fff001ff0fb = t607;
    *(uint8_t*)0x7fff001ff0fa = t608;
    *(uint8_t*)0x7fff001ff0f9 = t609;
    *(uint64_t*)0x7fff001ff0f8 = v4234;

    // 0x1418e72b5: movups xmmword ptr [rcx + r11], xmm0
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
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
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
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x14;
    *(uint8_t*)0x7fff001fecf1 = 0xff;
    *(uint64_t*)0x7fff001fecf0 = v4989;

    // 0x1418e7540: mov ecx, esi
    *(bytes<0>*)<sym> = t610;

    // 0x1418e756f: mov ecx, esi
    *(bytes<0>*)<sym> = t611;

    // 0x1418e75ae: mov ecx, esi
    *(bytes<0>*)<sym> = t612;

    // 0x1418e75f0: mov ecx, esi
    *(bytes<0>*)<sym> = t613;

    // 0x1418e7639: mov ecx, esi
    *(bytes<0>*)<sym> = t614;

    // 0x1418e7654: cmp r10, rax
    *(bytes<0>*)<sym> = t615;

    // 0x1418e7690: mov ecx, esi
    *(bytes<0>*)<sym> = t616;

    // 0x1418e7695: and r9d, r11d
    *(bytes<0>*)<sym> = t617;

    // 0x1418e7698: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t618;
    *(uint8_t*)0x7fff001fedce = t619;
    *(uint8_t*)0x7fff001fedcd = t620;
    *(uint8_t*)0x7fff001fedcc = t621;
    *(uint8_t*)0x7fff001fedcb = t622;
    *(uint8_t*)0x7fff001fedca = t623;
    *(uint8_t*)0x7fff001fedc9 = t624;
    *(uint64_t*)0x7fff001fedc8 = v5467;

    // 0x1418e76c9: mov ecx, esi
    *(bytes<0>*)<sym> = t625;

    // 0x1418e770b: mov ecx, esi
    *(bytes<0>*)<sym> = t626;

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
    *(bytes<0>*)<sym> = t627;

    // 0x1418e77a6: cmp r14, rax
    *(bytes<0>*)<sym> = t628;

    // 0x1418e77b1: movzx eax, sil
    *(bytes<0>*)<sym> = t629;
    *(bytes<0>*)<sym> = t630;

    // 0x1418e77b5: and ecx, eax
    *(bytes<0>*)<sym> = t631;

    // 0x1418e77ba: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t632;
    *(uint8_t*)0x7fff001fed6e = t633;
    *(uint8_t*)0x7fff001fed6d = t634;
    *(uint8_t*)0x7fff001fed6c = t635;
    *(uint8_t*)0x7fff001fed6b = t636;
    *(uint8_t*)0x7fff001fed6a = t637;
    *(uint8_t*)0x7fff001fed69 = t638;
    *(uint64_t*)0x7fff001fed68 = v5807;

    // 0x1418e77e4: mov ecx, esi
    *(bytes<0>*)<sym> = t639;

    // 0x1418e7836: mov ecx, r9d
    *(bytes<0>*)<sym> = t640;

    // 0x1418e7865: mov ecx, r9d
    *(bytes<0>*)<sym> = t640;

    // 0x1418e7868: mov ebx, r9d
    *(bytes<0>*)<sym> = t640;

    // 0x1418e789f: mov ecx, r9d
    *(bytes<0>*)<sym> = t640;

    // 0x1418e78ba: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0xe1;
    *(uint8_t*)0x7fff001fed06 = 0x9c;
    *(uint8_t*)0x7fff001fed05 = 0x92;
    *(uint8_t*)0x7fff001fed04 = 0x84;
    *(uint8_t*)0x7fff001fed03 = 0x6f;
    *(uint8_t*)0x7fff001fed02 = 0x8c;
    *(uint8_t*)0x7fff001fed01 = 0x80;
    *(uint64_t*)0x7fff001fed00 = v6103;

    // 0x1418e7900: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xc6;
    *(uint8_t*)0x7fff001fed0e = 0x48;
    *(uint8_t*)0x7fff001fed0d = 0x7a;
    *(uint8_t*)0x7fff001fed0c = 0x2d;
    *(uint8_t*)0x7fff001fed0b = 0x3c;
    *(uint8_t*)0x7fff001fed0a = 0x41;
    *(uint8_t*)0x7fff001fed09 = 0x6f;
    *(uint64_t*)0x7fff001fed08 = v6187;

    // 0x1418e791e: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x23;
    *(uint8_t*)0x7fff001fed16 = 0x96;
    *(uint8_t*)0x7fff001fed15 = 0x7;
    *(uint8_t*)0x7fff001fed14 = 0x72;
    *(uint8_t*)0x7fff001fed13 = 0x45;
    *(uint8_t*)0x7fff001fed12 = 0xb5;
    *(uint8_t*)0x7fff001fed11 = 0x89;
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
    *(uint8_t*)0x7fff001fee27 = t641;
    *(uint8_t*)0x7fff001fee26 = t642;
    *(uint8_t*)0x7fff001fee25 = t643;
    *(uint8_t*)0x7fff001fee24 = t644;
    *(uint8_t*)0x7fff001fee23 = t645;
    *(uint8_t*)0x7fff001fee22 = t646;
    *(uint8_t*)0x7fff001fee21 = t647;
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
    *(uint8_t*)0x7fff001fedaf = 0xf0;
    *(uint8_t*)0x7fff001fedae = 0x8b;
    *(uint8_t*)0x7fff001fedad = 0xbe;
    *(uint8_t*)0x7fff001fedac = 0xfa;
    *(uint8_t*)0x7fff001fedab = 0x96;
    *(uint8_t*)0x7fff001fedaa = 0x77;
    *(uint8_t*)0x7fff001feda9 = 0xd0;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x1418e79bf: mov ecx, edx
    *(bytes<0>*)<sym> = t648;

    // 0x1418e79ed: mov ecx, edx
    *(bytes<0>*)<sym> = t649;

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
    *(uint8_t*)0x7fff001fee1f = t650;
    *(uint8_t*)0x7fff001fee1e = t651;
    *(uint8_t*)0x7fff001fee1d = t652;
    *(uint8_t*)0x7fff001fee1c = t653;
    *(uint8_t*)0x7fff001fee1b = t654;
    *(uint8_t*)0x7fff001fee1a = t655;
    *(uint8_t*)0x7fff001fee19 = t656;
    *(uint64_t*)0x7fff001fee18 = v6541;

    // 0x1418e7a28: cmp r12, rcx
    *(bytes<0>*)<sym> = t657;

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
    *(bytes<0>*)<sym> = t658;

    // 0x1418e7a77: cmp r15, rcx
    *(bytes<0>*)<sym> = t659;

    // 0x1418e7a7d: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t660;
    *(uint8_t*)0x7fff001fee2f = t660;

    // 0x1418e7aa6: mov ecx, edx
    *(bytes<0>*)<sym> = t661;

    // 0x1418e7ab2: mov r11d, r12d
    *(bytes<0>*)<sym> = t662;

    // 0x1418e7aca: cmp r15, rcx
    *(bytes<0>*)<sym> = t663;

    // 0x1418e7ad0: mov ebx, edx
    *(bytes<0>*)<sym> = t664;

    // 0x1418e7ad2: mov dword ptr [rbp - 0xbc], edx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = t665;
    *(uint32_t*)0x7fff001fed74 = t664;

    // 0x1418e7af8: mov ecx, edx
    *(bytes<0>*)<sym> = t666;

    // 0x1418e7b45: movzx edx, r11b
    *(bytes<0>*)<sym> = t667;
    *(bytes<0>*)<sym> = t668;

    // 0x1418e7b49: and edx, ebx
    *(bytes<0>*)<sym> = t669;

    // 0x1418e7b4b: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t670;
    *(uint8_t*)0x7fff001fee26 = t671;
    *(uint8_t*)0x7fff001fee25 = t672;
    *(uint8_t*)0x7fff001fee24 = t673;
    *(uint8_t*)0x7fff001fee23 = t674;
    *(uint8_t*)0x7fff001fee22 = t675;
    *(uint8_t*)0x7fff001fee21 = t676;
    *(uint64_t*)0x7fff001fee20 = v6941;

    // 0x1418e7b56: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t677;
    *(uint8_t*)0x7fff001fee1e = t678;
    *(uint8_t*)0x7fff001fee1d = t679;
    *(uint8_t*)0x7fff001fee1c = t680;
    *(uint8_t*)0x7fff001fee1b = t681;
    *(uint8_t*)0x7fff001fee1a = t682;
    *(uint8_t*)0x7fff001fee19 = t683;
    *(uint64_t*)0x7fff001fee18 = v6963;

    // 0x1418e7b7c: mov esi, r10d
    *(bytes<0>*)<sym> = t684;

    // 0x1418e7b7f: and esi, ebx
    *(bytes<0>*)<sym> = t685;

    // 0x1418e7b87: mov ecx, r10d
    *(bytes<0>*)<sym> = t684;

    // 0x1418e7b8a: and ecx, r8d
    *(bytes<0>*)<sym> = t686;

    // 0x1418e7b8d: add ecx, ecx
    *(bytes<0>*)<sym> = t687;

    // 0x1418e7b8f: add r8d, r10d
    *(bytes<0>*)<sym> = t688;

    // 0x1418e7b92: and r8d, ebx
    *(bytes<0>*)<sym> = t689;

    // 0x1418e7b95: neg ecx
    *(bytes<0>*)<sym> = t690;

    // 0x1418e7b97: lea r14d, [r10 + rcx]
    *(bytes<0>*)<sym> = t691;

    // 0x1418e7b9b: add r14d, 0x9196c7
    *(bytes<0>*)<sym> = t692;

    // 0x1418e7ba2: and r14d, ebx
    *(bytes<0>*)<sym> = t693;

    // 0x1418e7bac: mov edx, ecx
    *(bytes<0>*)<sym> = t694;

    // 0x1418e7bae: and edx, ebx
    *(bytes<0>*)<sym> = t695;

    // 0x1418e7bba: and edi, 0x134e3ea
    *(bytes<0>*)<sym> = t696;

    // 0x1418e7bc3: cmp r14d, r8d
    *(bytes<0>*)<sym> = t697;

    // 0x1418e7bca: cmp r8d, esi
    *(bytes<0>*)<sym> = t698;

    // 0x1418e7bcd: adc ecx, 0x19a71f5
    *(bytes<0>*)<sym> = t699;

    // 0x1418e7bd5: sub esi, edi
    *(bytes<0>*)<sym> = t700;

    // 0x1418e7bd7: sub esi, r10d
    *(bytes<0>*)<sym> = t701;

    // 0x1418e7be4: and r8d, ebx
    *(bytes<0>*)<sym> = t702;

    // 0x1418e7bf2: and r11d, 0x3af9
    *(bytes<0>*)<sym> = t703;

    // 0x1418e7bf9: and ecx, ebx
    *(bytes<0>*)<sym> = t704;

    // 0x1418e7bfb: or edi, r10d
    *(bytes<0>*)<sym> = t705;

    // 0x1418e7bfe: neg edi
    *(bytes<0>*)<sym> = t706;

    // 0x1418e7c03: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t707;

    // 0x1418e7c0d: and r15d, r10d
    *(bytes<0>*)<sym> = t708;

    // 0x1418e7c12: cmp r8d, ecx
    *(bytes<0>*)<sym> = t709;

    // 0x1418e7c19: or edi, r15d
    *(bytes<0>*)<sym> = t710;

    // 0x1418e7c1c: add edi, r11d
    *(bytes<0>*)<sym> = t711;

    // 0x1418e7c1f: cmp ecx, edx
    *(bytes<0>*)<sym> = t712;

    // 0x1418e7c25: sub esi, edi
    *(bytes<0>*)<sym> = t713;

    // 0x1418e7c27: add esi, 0x3d7c
    *(bytes<0>*)<sym> = t714;

    // 0x1418e7cf4: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t715;
    *(uint8_t*)0x7fff001fedce = t716;
    *(uint8_t*)0x7fff001fedcd = t717;
    *(uint8_t*)0x7fff001fedcc = t718;
    *(uint8_t*)0x7fff001fedcb = t719;
    *(uint8_t*)0x7fff001fedca = t720;
    *(uint8_t*)0x7fff001fedc9 = t721;
    *(uint64_t*)0x7fff001fedc8 = v7649;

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
    *(uint64_t*)0x7fff001fedc0 = v8080;

    // 0x1418e7e27: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t722;
    *(uint8_t*)0x7fff001fedbe = t723;
    *(uint8_t*)0x7fff001fedbd = t724;
    *(uint8_t*)0x7fff001fedbc = t725;
    *(uint8_t*)0x7fff001fedbb = t636;
    *(uint8_t*)0x7fff001fedba = t637;
    *(uint8_t*)0x7fff001fedb9 = t638;
    *(uint64_t*)0x7fff001fedb8 = v8111;

    // 0x1418e7e4d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t726;
    *(uint8_t*)0x7fff001fede6 = t727;
    *(uint8_t*)0x7fff001fede5 = t728;
    *(uint8_t*)0x7fff001fede4 = t729;
    *(uint8_t*)0x7fff001fede3 = t730;
    *(uint8_t*)0x7fff001fede2 = t731;
    *(uint8_t*)0x7fff001fede1 = t732;
    *(uint64_t*)0x7fff001fede0 = v8175;

    // 0x1418e7e55: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = t733;
    *(uint8_t*)0x7fff001fed26 = t734;
    *(uint8_t*)0x7fff001fed25 = t735;
    *(uint8_t*)0x7fff001fed24 = t736;
    *(uint8_t*)0x7fff001fed23 = t737;
    *(uint8_t*)0x7fff001fed22 = t738;
    *(uint8_t*)0x7fff001fed21 = t739;
    *(uint64_t*)0x7fff001fed20 = v8194;

    // 0x1418e7e63: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t740;
    *(uint8_t*)0x7fff001fed1e = t741;
    *(uint8_t*)0x7fff001fed1d = t742;
    *(uint8_t*)0x7fff001fed1c = t743;
    *(uint8_t*)0x7fff001fed1b = t744;
    *(uint8_t*)0x7fff001fed1a = t745;
    *(uint8_t*)0x7fff001fed19 = t746;
    *(uint64_t*)0x7fff001fed18 = v8211;

    // 0x1418e7e73: mov ecx, eax
    *(bytes<0>*)<sym> = t747;

    // 0x1418e7e75: and ecx, edx
    *(bytes<0>*)<sym> = t748;

    // 0x1418e7e77: add ecx, ecx
    *(bytes<0>*)<sym> = t749;

    // 0x1418e7e79: lea r8d, [rax + rdx]
    *(bytes<0>*)<sym> = t750;

    // 0x1418e7e82: and r8d, ebx
    *(bytes<0>*)<sym> = t751;

    // 0x1418e7e85: neg ecx
    *(bytes<0>*)<sym> = t752;

    // 0x1418e7e87: add ecx, eax
    *(bytes<0>*)<sym> = t753;

    // 0x1418e7e89: add ecx, 0xdf44dc9
    *(bytes<0>*)<sym> = t754;

    // 0x1418e7e8f: and ecx, ebx
    *(bytes<0>*)<sym> = t755;

    // 0x1418e7e9f: and esi, 0x11c4274c
    *(bytes<0>*)<sym> = t756;

    // 0x1418e7ea8: cmp r8d, edx
    *(bytes<0>*)<sym> = t757;

    // 0x1418e7eb1: cmp ecx, r8d
    *(bytes<0>*)<sym> = t758;

    // 0x1418e7eb7: add r12d, r11d
    *(bytes<0>*)<sym> = t759;

    // 0x1418e7ec0: lea r15d, [r12 + r9]
    *(bytes<0>*)<sym> = t760;

    // 0x1418e7ec7: sub r15d, esi
    *(bytes<0>*)<sym> = t761;

    // 0x1418e7eca: sub r15d, edx
    *(bytes<0>*)<sym> = t762;

    // 0x1418e7ed7: and r8d, ebx
    *(bytes<0>*)<sym> = t763;

    // 0x1418e7eda: and r13d, ebx
    *(bytes<0>*)<sym> = t764;

    // 0x1418e7eea: test r12d, 0x1fffffff
    *(bytes<0>*)<sym> = t765;

    // 0x1418e7ef8: cmp r8d, r9d
    *(bytes<0>*)<sym> = t766;

    // 0x1418e7f02: cmp r13d, r8d
    *(bytes<0>*)<sym> = t767;

    // 0x1418e7f09: or esi, edx
    *(bytes<0>*)<sym> = t768;

    // 0x1418e7f0b: neg esi
    *(bytes<0>*)<sym> = t769;

    // 0x1418e7f0d: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t770;

    // 0x1418e7f29: movzx edx, r9b
    *(bytes<0>*)<sym> = t771;
    *(bytes<0>*)<sym> = t772;

    // 0x1418e7f4b: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t773;
    *(uint8_t*)0x7fff001fedee = t774;
    *(uint8_t*)0x7fff001feded = t775;
    *(uint8_t*)0x7fff001fedec = t776;
    *(uint8_t*)0x7fff001fedeb = t674;
    *(uint8_t*)0x7fff001fedea = t675;
    *(uint8_t*)0x7fff001fede9 = t676;
    *(uint64_t*)0x7fff001fede8 = v8597;

    // 0x1418e7f64: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t777;
    *(uint8_t*)0x7fff001fee06 = t778;
    *(uint8_t*)0x7fff001fee05 = t779;
    *(uint8_t*)0x7fff001fee04 = t780;
    *(uint8_t*)0x7fff001fee03 = t781;
    *(uint8_t*)0x7fff001fee02 = t782;
    *(uint8_t*)0x7fff001fee01 = t783;
    *(uint64_t*)0x7fff001fee00 = v8636;

    // 0x1418e7f9b: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t784;
    *(uint8_t*)0x7fff001fede6 = t785;
    *(uint8_t*)0x7fff001fede5 = t786;
    *(uint8_t*)0x7fff001fede4 = t787;
    *(uint8_t*)0x7fff001fede3 = t788;
    *(uint8_t*)0x7fff001fede2 = t789;
    *(uint8_t*)0x7fff001fede1 = t790;
    *(uint64_t*)0x7fff001fede0 = v8719;

    // 0x1418e7fe4: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8791;

    // 0x1418e800e: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t791;
    *(uint8_t*)0x7fff001fee16 = t792;
    *(uint8_t*)0x7fff001fee15 = t793;
    *(uint8_t*)0x7fff001fee14 = t794;
    *(uint8_t*)0x7fff001fee13 = t795;
    *(uint8_t*)0x7fff001fee12 = t796;
    *(uint8_t*)0x7fff001fee11 = t797;
    *(uint64_t*)0x7fff001fee10 = v8842;

    // 0x1418e8031: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t798;
    *(uint8_t*)0x7fff001fedb6 = t799;
    *(uint8_t*)0x7fff001fedb5 = t800;
    *(uint8_t*)0x7fff001fedb4 = t801;
    *(uint8_t*)0x7fff001fedb3 = t802;
    *(uint8_t*)0x7fff001fedb2 = t803;
    *(uint8_t*)0x7fff001fedb1 = t804;
    *(uint64_t*)0x7fff001fedb0 = v8876;

    // 0x1418e8052: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418e805f: cmp esi, edi
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x1418e807c: mov qword ptr [rsi + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8962;

    // 0x1418e80ae: test ebx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418e80c4: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418e80cd: cmp esi, edx
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x1418e8107: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t805;
    *(uint8_t*)0x7fff001fed7e = t806;
    *(uint8_t*)0x7fff001fed7d = t807;
    *(uint8_t*)0x7fff001fed7c = t808;
    *(uint8_t*)0x7fff001fed7b = t809;
    *(uint8_t*)0x7fff001fed7a = t810;
    *(uint8_t*)0x7fff001fed79 = t811;
    *(uint64_t*)0x7fff001fed78 = v9195;

    // 0x1418e8136: mov eax, edx
    *(bytes<0>*)<sym> = t812;

    // 0x1418e813b: lea r12d, [r10 + rdx]
    *(bytes<0>*)<sym> = t812;

    // 0x1418e814a: mov ecx, edx
    *(bytes<0>*)<sym> = t812;

    // 0x1418e8151: and ecx, ebx
    *(bytes<0>*)<sym> = t813;

    // 0x1418e8153: and edi, ebx
    *(bytes<0>*)<sym> = t814;

    // 0x1418e8162: mov r9d, eax
    *(bytes<0>*)<sym> = t815;

    // 0x1418e8165: and r9d, ebx
    *(bytes<0>*)<sym> = t816;

    // 0x1418e816f: lea r8d, [rax + r13]
    *(bytes<0>*)<sym> = t815;

    // 0x1418e8173: or eax, r13d
    *(bytes<0>*)<sym> = t815;

    // 0x1418e8178: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418e817f: cmp r12d, edi
    *(bytes<0>*)<sym> = t817;

    // 0x1418e818b: and edi, ebx
    *(bytes<0>*)<sym> = t818;

    // 0x1418e8190: sub r8d, ecx
    *(bytes<0>*)<sym> = t819;

    // 0x1418e8193: and ebx, r8d
    *(bytes<0>*)<sym> = t820;

    // 0x1418e81ae: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418e81b8: test r13d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418e81c9: cmp ebx, edi
    *(bytes<0>*)<sym> = t821;

    // 0x1418e81d6: mov qword ptr [r9], rdi
    *(uint8_t*)0x7fff001fee47 = t822;
    *(uint8_t*)0x7fff001fee46 = t823;
    *(uint8_t*)0x7fff001fee45 = t824;
    *(uint8_t*)0x7fff001fee44 = t825;
    *(uint8_t*)0x7fff001fee43 = t826;
    *(uint8_t*)0x7fff001fee42 = t827;
    *(uint8_t*)0x7fff001fee41 = t828;
    *(uint64_t*)0x7fff001fee40 = v9507;

    // 0x1418e81dd: mov qword ptr [r9 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t829;
    *(uint8_t*)0x7fff001fee4e = t830;
    *(uint8_t*)0x7fff001fee4d = t831;
    *(uint8_t*)0x7fff001fee4c = t832;
    *(uint8_t*)0x7fff001fee4b = t833;
    *(uint8_t*)0x7fff001fee4a = t834;
    *(uint8_t*)0x7fff001fee49 = t835;
    *(uint64_t*)0x7fff001fee48 = v9520;

    // 0x1418e81e5: mov qword ptr [r9 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t836;
    *(uint8_t*)0x7fff001fee76 = t837;
    *(uint8_t*)0x7fff001fee75 = t838;
    *(uint8_t*)0x7fff001fee74 = t839;
    *(uint8_t*)0x7fff001fee73 = t840;
    *(uint8_t*)0x7fff001fee72 = t841;
    *(uint8_t*)0x7fff001fee71 = t842;
    *(uint64_t*)0x7fff001fee70 = v9533;

    // 0x1418e81e9: mov qword ptr [r9 + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = t843;
    *(uint8_t*)0x7fff001fee8e = t844;
    *(uint8_t*)0x7fff001fee8d = t845;
    *(uint8_t*)0x7fff001fee8c = t846;
    *(uint8_t*)0x7fff001fee8b = t847;
    *(uint8_t*)0x7fff001fee8a = t848;
    *(uint8_t*)0x7fff001fee89 = t849;
    *(uint64_t*)0x7fff001fee88 = v8772;

    // 0x1418e81f1: mov qword ptr [r9 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t850;
    *(uint8_t*)0x7fff001fee96 = t851;
    *(uint8_t*)0x7fff001fee95 = t852;
    *(uint8_t*)0x7fff001fee94 = t853;
    *(uint8_t*)0x7fff001fee93 = t854;
    *(uint8_t*)0x7fff001fee92 = t855;
    *(uint8_t*)0x7fff001fee91 = t856;
    *(uint64_t*)0x7fff001fee90 = v9557;

    // 0x1418e81fd: mov qword ptr [r9 + 0xa8], rbx
    *(uint8_t*)0x7fff001feeef = t857;
    *(uint8_t*)0x7fff001feeee = t858;
    *(uint8_t*)0x7fff001feeed = t859;
    *(uint8_t*)0x7fff001feeec = t860;
    *(uint8_t*)0x7fff001feeeb = t861;
    *(uint8_t*)0x7fff001feeea = t862;
    *(uint8_t*)0x7fff001feee9 = t863;
    *(uint64_t*)0x7fff001feee8 = v9572;

    // 0x1418e8207: add eax, ecx
    *(bytes<0>*)<sym> = t864;

    // 0x1418e8209: neg eax
    *(bytes<0>*)<sym> = t865;

    // 0x1418e820b: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t866;

    // 0x1418e8231: movzx eax, r10b
    *(bytes<0>*)<sym> = t867;
    *(bytes<0>*)<sym> = t868;

    // 0x1418e826c: mov qword ptr [r9 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t869;
    *(uint8_t*)0x7fff001fef2e = t870;
    *(uint8_t*)0x7fff001fef2d = t871;
    *(uint8_t*)0x7fff001fef2c = t872;
    *(uint8_t*)0x7fff001fef2b = t873;
    *(uint8_t*)0x7fff001fef2a = t874;
    *(uint8_t*)0x7fff001fef29 = t875;
    *(uint64_t*)0x7fff001fef28 = v9752;

    // 0x1418e82c9: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t876;
    *(uint8_t*)0x7fff001fef36 = t877;
    *(uint8_t*)0x7fff001fef35 = t878;
    *(uint8_t*)0x7fff001fef34 = t879;
    *(uint8_t*)0x7fff001fef33 = t880;
    *(uint8_t*)0x7fff001fef32 = t881;
    *(uint8_t*)0x7fff001fef31 = t882;
    *(uint64_t*)0x7fff001fef30 = v9848;

    // 0x1418e8302: mov qword ptr [r9 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t883;
    *(uint8_t*)0x7fff001fef46 = t884;
    *(uint8_t*)0x7fff001fef45 = t885;
    *(uint8_t*)0x7fff001fef44 = t886;
    *(uint8_t*)0x7fff001fef43 = t887;
    *(uint8_t*)0x7fff001fef42 = t888;
    *(uint8_t*)0x7fff001fef41 = t889;
    *(uint64_t*)0x7fff001fef40 = v9893;

    // 0x1418e836d: mov qword ptr [r9 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t890;
    *(uint8_t*)0x7fff001fef96 = t891;
    *(uint8_t*)0x7fff001fef95 = t892;
    *(uint8_t*)0x7fff001fef94 = t893;
    *(uint8_t*)0x7fff001fef93 = t894;
    *(uint8_t*)0x7fff001fef92 = t895;
    *(uint8_t*)0x7fff001fef91 = t896;
    *(uint64_t*)0x7fff001fef90 = v10004;

    // 0x1418e83c1: mov qword ptr [r15 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t897;
    *(uint8_t*)0x7fff001fef9e = t898;
    *(uint8_t*)0x7fff001fef9d = t899;
    *(uint8_t*)0x7fff001fef9c = t900;
    *(uint8_t*)0x7fff001fef9b = t901;
    *(uint8_t*)0x7fff001fef9a = t902;
    *(uint8_t*)0x7fff001fef99 = t903;
    *(uint64_t*)0x7fff001fef98 = v10047;

    // 0x1418e83d3: mov edi, dword ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = t664;

    // 0x1418e83e4: movzx edi, dil
    *(bytes<0>*)<sym> = t904;
    *(bytes<0>*)<sym> = t905;

    // 0x1418e83ef: and r10d, edi
    *(bytes<0>*)<sym> = t906;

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
    *(uint8_t*)0x7fff001fefb7 = t907;
    *(uint8_t*)0x7fff001fefb6 = t908;
    *(uint8_t*)0x7fff001fefb5 = t909;
    *(uint8_t*)0x7fff001fefb4 = t910;
    *(uint8_t*)0x7fff001fefb3 = t911;
    *(uint8_t*)0x7fff001fefb2 = t912;
    *(uint8_t*)0x7fff001fefb1 = t913;
    *(uint64_t*)0x7fff001fefb0 = v10430;

    // 0x1418e84f7: mov qword ptr [r15 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v10451;

    // 0x1403ca30b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xa3;
    *(uint64_t*)0x7fff001fee38 = 0x1403ca310;

    // 0x1403ca318: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xa3;
    *(uint64_t*)0x7fff001feff8 = 0x1403ca31c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t914;
    *(uint8_t*)0x7fff001feff6 = t915;
    *(uint8_t*)0x7fff001feff5 = t916;
    *(uint8_t*)0x7fff001feff4 = t917;
    *(uint8_t*)0x7fff001feff3 = t918;
    *(uint8_t*)0x7fff001feff2 = t919;
    *(uint8_t*)0x7fff001feff1 = t920;
    *(uint64_t*)0x7fff001feff0 = v10597;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t921;
    *(uint8_t*)0x7fff001fefee = t922;
    *(uint8_t*)0x7fff001fefed = t923;
    *(uint8_t*)0x7fff001fefec = t924;
    *(uint8_t*)0x7fff001fefeb = t925;
    *(uint8_t*)0x7fff001fefea = t926;
    *(uint8_t*)0x7fff001fefe9 = t927;
    *(uint64_t*)0x7fff001fefe8 = v10605;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t928;
    *(uint8_t*)0x7fff001fefe6 = t929;
    *(uint8_t*)0x7fff001fefe5 = t930;
    *(uint8_t*)0x7fff001fefe4 = t931;
    *(uint8_t*)0x7fff001fefe3 = t932;
    *(uint8_t*)0x7fff001fefe2 = t933;
    *(uint8_t*)0x7fff001fefe1 = t934;
    *(uint64_t*)0x7fff001fefe0 = v10637;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t935;
    *(uint8_t*)0x7fff001fefde = t936;
    *(uint8_t*)0x7fff001fefdd = t937;
    *(uint8_t*)0x7fff001fefdc = t938;
    *(uint8_t*)0x7fff001fefdb = t939;
    *(uint8_t*)0x7fff001fefda = t940;
    *(uint8_t*)0x7fff001fefd9 = t941;
    *(uint64_t*)0x7fff001fefd8 = v10635;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0xfdbebec25ab00370: add byte ptr [rax], al
    *(uint8_t*)0x0 = t942;
    *(uint8_t*)0x0 = t942;

    // 0xfdbebec25ab00372: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0xfdbebec25ab00374: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0xfdbebec25ab00376: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;

    // 0xfdbebec25ab00378: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0xfdbebec25ab0037a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0xfdbebec25ab0037c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0xfdbebec25ab0037e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0xfdbebec25ab00380: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0xfdbebec25ab00382: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0xfdbebec25ab00384: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0xfdbebec25ab00386: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0xfdbebec25ab00388: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0xfdbebec25ab0038a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0xfdbebec25ab0038c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0xfdbebec25ab0038e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0xfdbebec25ab00390: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0xfdbebec25ab00392: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0xfdbebec25ab00394: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0xfdbebec25ab00396: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0xfdbebec25ab00398: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0xfdbebec25ab0039a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0xfdbebec25ab0039c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0xfdbebec25ab0039e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0xfdbebec25ab003a0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0xfdbebec25ab003a2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0xfdbebec25ab003a4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0xfdbebec25ab003a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0xfdbebec25ab003a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0xfdbebec25ab003aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;

    // 0xfdbebec25ab003ac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0xfdbebec25ab003ae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0xfdbebec25ab003b0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0xfdbebec25ab003b2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0xfdbebec25ab003b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0xfdbebec25ab003b6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0xfdbebec25ab003b8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0xfdbebec25ab003ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0xfdbebec25ab003bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;

    // 0xfdbebec25ab003be: add byte ptr [rax], al
    *(uint8_t*)0x0 = t981;
    *(uint8_t*)0x0 = t981;

    // 0xfdbebec25ab003c0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;
```
