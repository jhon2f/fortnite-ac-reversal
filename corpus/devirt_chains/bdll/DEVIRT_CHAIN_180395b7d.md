# Devirtualized pseudocode — chain bdll_180395b7d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180395b7d` |
| seed | `0x4442c21a58e24a87` |
| insns_emulated | `1552` |
| expected_insns | `1368` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1378 |
| raw mem_writes | 1774 |
| stmts after lifting | 3152 |
| constant-only writes before fold | 1485 |
| constant-only writes after fold  | 1485 |
| byte-stores coalesced | 179 |
| stmts killed by DCE | 866 |
| CSE duplicate RHS avoided | 83 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x7fff001ff0c0
   r13 = 0x0
   rsp = 0x7fff001fedf0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v3058 + v3039)
    t2 = zext<?>(v4251)
    t3 = zext<?>(v4254)
    t4 = (v4262 >> 0x19)
    t5 = concat(0x0, ((v4280 == 1) ? 0x1 : 0x0))
    t6 = zext<?>(v4288)
    t7 = (v4297 << 0x19)
    t8 = (v4255 | v4299)
    t9 = (v4313 >> 0x32)
   t10 = concat(0x0, ((v4334 == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v4338)
   t12 = zext<?>(v4346)
   t13 = (v4347 << 0x32)
   t14 = (v4306 & v4362)
   t15 = (v4364 | v4355)
   t16 = (v4378 - v4371)
   t17 = (v4457 + v3182)
   t18 = (v4472 - v4186)
   t19 = (v4474 - v4407)
   t20 = (v4482 - v4432)
   t21 = (v4498 + v4490)
   t22 = (v4464 - v3670)
   t23 = (v4602 - v4542)
   t24 = (v4638 + v4630)
   t25 = (v5091 ^ v5087)
   t26 = (v5093 * v5087)
   t27 = (v5104 >> 0x3c)
   t28 = (v5113 >> 0x20)
   t29 = (v5115 >> (zext<64>(extract<7:0>(v5106)) & 0x3f))
   t30 = (v5122 ^ v5100)
   t31 = (v5148 * v5087)
   t32 = (v5161 ^ v5159)
   t33 = (v5165 * v5159)
   t34 = (v5176 >> 0x3c)
   t35 = (v5185 >> 0x20)
   t36 = (v5187 >> (zext<64>(extract<7:0>(v5178)) & 0x3f))
   t37 = (v5194 ^ v5172)
   t38 = (v5201 * v5159)
   t39 = (v5155 ^ v5208)
   t40 = (v5219 + v5212)
   t41 = (v5089 ^ v5229)
   t42 = (v5231 * v5229)
   t43 = (v5242 >> 0x3c)
   t44 = (v5251 >> 0x20)
   t45 = (v5253 >> (zext<64>(extract<7:0>(v5244)) & 0x3f))
   t46 = (v5260 ^ v5238)
   t47 = (v5267 * v5229)
   t48 = (v5274 ^ v5208)
   t49 = (v5287 ^ v5285)
   t50 = (v5291 * v5285)
   t51 = (v5302 >> 0x3c)
   t52 = (v5311 >> 0x20)
   t53 = (v5313 >> (zext<64>(extract<7:0>(v5304)) & 0x3f))
   t54 = (v5327 ^ v5278)
   t55 = (v5320 ^ v5298)
   t56 = (v5336 * v5285)
   t57 = (v5343 ^ v5208)
   t58 = (v5354 ^ v5347)
   t59 = (v5356 | v5329)
   t60 = concat(0x0, ((v5453 == 1) ? 0x1 : 0x0))
   t61 = (v5459 ^ v5457)
   t62 = (v5461 * v5457)
   t63 = (v5472 >> 0x3c)
   t64 = (v5481 >> 0x20)
   t65 = (v5483 >> (zext<64>(extract<7:0>(v5474)) & 0x3f))
   t66 = (v5490 ^ v5468)
   t67 = (v5497 * v5457)
   t68 = (v5504 ^ v5208)
   t69 = concat(0x0, ((v5523 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v5529)
   t71 = (v5554 ^ v5550)
   t72 = (v5556 * v5550)
   t73 = (v5567 >> 0x3c)
   t74 = (v5576 >> 0x20)
   t75 = (v5578 >> (zext<64>(extract<7:0>(v5569)) & 0x3f))
   t76 = (v5594 ^ v5592)
   t77 = (v5596 * v5592)
   t78 = (v5607 >> 0x3c)
   t79 = (v5616 >> 0x20)
   t80 = (v5618 >> (zext<64>(extract<7:0>(v5609)) & 0x3f))
   t81 = (v5585 ^ v5563)
   t82 = (v5632 * v5550)
   t83 = (v5625 ^ v5603)
   t84 = (v5643 * v5592)
   t85 = (v5639 ^ v5650)
   t86 = (v5661 ^ v5654)
   t87 = (v5685 ^ v5683)
   t88 = (v5687 * v5683)
   t89 = (v5698 >> 0x3c)
   t90 = (v5707 >> 0x20)
   t91 = (v5709 >> (zext<64>(extract<7:0>(v5700)) & 0x3f))
   t92 = (v5716 ^ v5694)
   t93 = (v5723 * v5683)
   t94 = (v5730 ^ v5650)
   t95 = (v5741 ^ v5734)
   t96 = (v5765 ^ v5763)
   t97 = (v5767 * v5763)
   t98 = (v5778 >> 0x3c)
   t99 = (v5787 >> 0x20)
  t100 = (v5789 >> (zext<64>(extract<7:0>(v5780)) & 0x3f))
  t101 = (v5796 ^ v5774)
  t102 = (v5803 * v5763)
  t103 = (v5810 ^ v5650)
  t104 = (v5821 ^ v5814)
  t105 = (v5221 * v5537)
  t106 = (v5893 - v5843)
  t107 = (v5907 | v5670)
  t108 = (v5909 | v5830)
  t109 = concat(0x0, ((v5928 == 1) ? 0x1 : 0x0))
  t110 = (v5936 ^ v5934)
  t111 = (v5938 * v5934)
  t112 = (v5949 >> 0x3c)
  t113 = (v5958 >> 0x20)
  t114 = (v5960 >> (zext<64>(extract<7:0>(v5951)) & 0x3f))
  t115 = (v5967 ^ v5945)
  t116 = (v5974 * v5934)
  t117 = (v5981 ^ v5650)
  t118 = (v5985 - v5992)
  t119 = (v6008 + v6000)
  t120 = (v6040 ^ v6036)
  t121 = (v6042 * v6036)
  t122 = (v6053 >> 0x3c)
  t123 = (v6062 >> 0x20)
  t124 = (v6064 >> (zext<64>(extract<7:0>(v6055)) & 0x3f))
  t125 = (v6071 ^ v6049)
  t126 = (v6090 * v6036)
  t127 = (v6103 ^ v6101)
  t128 = (v6105 * v6101)
  t129 = (v6116 >> 0x3c)
  t130 = (v6125 >> 0x20)
  t131 = (v6127 >> (zext<64>(extract<7:0>(v6118)) & 0x3f))
  t132 = (v6134 ^ v6112)
  t133 = (v6141 * v6101)
  t134 = (v6163 - v6082)
  t135 = (v6148 ^ v6097)
  t136 = concat(extract<63:8>(v5945), ((v6205 == 1) ? 0x1 : 0x0))
  t137 = (v6215 ^ v6213)
  t138 = (v6217 * v6213)
  t139 = (v6228 >> 0x3c)
  t140 = (v6237 >> 0x20)
  t141 = (v6239 >> (zext<64>(extract<7:0>(v6230)) & 0x3f))
  t142 = (v6246 ^ v6224)
  t143 = (v6253 * v6213)
  t144 = (v6260 ^ v6097)
  t145 = concat(0x0, ((v6279 == 1) ? 0x1 : 0x0))
  t146 = (v6289 ^ v6287)
  t147 = (v6291 * v6287)
  t148 = (v6302 >> 0x3c)
  t149 = (v6311 >> 0x20)
  t150 = (v6313 >> (zext<64>(extract<7:0>(v6304)) & 0x3f))
  t151 = (v6320 ^ v6298)
  t152 = (v6327 * v6287)
  t153 = (v6334 ^ v6097)
  t154 = concat(0xbc4f92, ((v6353 == 1) ? 0x1 : 0x0))
  t155 = (v6363 ^ v6361)
  t156 = (v6365 * v6361)
  t157 = (v6376 >> 0x3c)
  t158 = (v6385 >> 0x20)
  t159 = (v6387 >> (zext<64>(extract<7:0>(v6378)) & 0x3f))
  t160 = (v6394 ^ v6372)
  t161 = (v6401 * v6361)
  t162 = (v6408 ^ v6097)
  t163 = (v6430 - v6082)
  t164 = (v6448 * v3260)
  t165 = (v6456 ^ v6454)
  t166 = (v6460 * v6454)
  t167 = (v6471 >> 0x3c)
  t168 = (v6480 >> 0x20)
  t169 = (v6482 >> (zext<64>(extract<7:0>(v6473)) & 0x3f))
  t170 = (v6496 + v6440)
  t171 = (v6489 ^ v6467)
  t172 = (v6506 * v6454)
  t173 = (v6519 ^ v6517)
  t174 = (v6521 * v6517)
  t175 = (v6532 >> 0x3c)
  t176 = (v6541 >> 0x20)
  t177 = (v6543 >> (zext<64>(extract<7:0>(v6534)) & 0x3f))
  t178 = (v6550 ^ v6528)
  t179 = (v6557 * v6517)
  t180 = zext<?>(v6568)
  t181 = concat(extract<63:8>(v6569), (((v6279 == 1) ? 0x1 : 0x0) & ((v6205 == 1) ? 0x1 : 0x0)))
  t182 = concat(extract<63:8>(v6569), ((((v6279 == 1) ? 0x1 : 0x0) & ((v6205 == 1) ? 0x1 : 0x0)) & ((v6353 == 1) ? 0x1 : 0x0)))
  t183 = zext<?>(v6586)
  t184 = (v6632 - v6624)
  t185 = (v6564 ^ v6513)
  t186 = concat(0x0, ((v6681 == 1) ? 0x1 : 0x0))
  t187 = (v6698 ^ v6696)
  t188 = (v6702 * v6696)
  t189 = (v6713 >> 0x3c)
  t190 = (v6722 >> 0x20)
  t191 = (v6724 >> (zext<64>(extract<7:0>(v6715)) & 0x3f))
  t192 = (v6731 ^ v6709)
  t193 = (v6738 * v6696)
  t194 = (v6745 ^ v6513)
  t195 = concat(0xbc4f92, ((v6764 == 1) ? 0x1 : 0x0))
  t196 = (v6774 ^ v6772)
  t197 = (v6787 * v6772)
  t198 = (v6798 >> 0x3c)
  t199 = (v6807 >> 0x20)
  t200 = (v6809 >> (zext<64>(extract<7:0>(v6800)) & 0x3f))
  t201 = (v6816 ^ v6794)
  t202 = (v6823 * v6772)
  t203 = zext<?>(v6834)
  t204 = concat(extract<63:8>(v6835), (((v6681 == 1) ? 0x1 : 0x0) & ((v6764 == 1) ? 0x1 : 0x0)))
  t205 = concat(extract<63:8>(v6835), 0x0)
  t206 = (v6830 ^ v6513)
  t207 = concat(0x0, ((v6873 == 1) ? 0x1 : 0x0))
  t208 = (v6886 ^ v6884)
  t209 = (v6888 * v6884)
  t210 = (v6899 >> 0x3c)
  t211 = (v6908 >> 0x20)
  t212 = (v6910 >> (zext<64>(extract<7:0>(v6901)) & 0x3f))
  t213 = (v6917 ^ v6895)
  t214 = (v6941 * v6884)
  t215 = (v6948 ^ v6513)
  t216 = (v6970 - v6082)
  t217 = (v7004 + v6996)
  t218 = (v6624 + v3117)
  t219 = (v7030 + v7022)
  t220 = (v7094 - v7087)
  t221 = (v7104 + v7096)
  t222 = (v7114 | v5663)
  t223 = (v7116 | v5743)
  t224 = concat(0x0, ((v7143 == 0) ? 0x1 : 0x0))
  t225 = concat(0x0, (((v7143 == 0) ? 0x1 : 0x0) | 0x1))
  t226 = concat(0x0, ((((v7143 == 0) ? 0x1 : 0x0) | 0x1) & 0x4f))
  t227 = zext<?>(v7199)
  t228 = (v7106 * v7222)
  t229 = (v7149 + v7229)
  t230 = (v7273 * v7275)
  t231 = (v7292 - v7275)
  t232 = (v7294 * v7222)
  t233 = (v7302 + v7275)
  t234 = (v7325 - v5363)
  t235 = (v7327 + v7335)
  t236 = (v7407 * v7337)
  t237 = (v7386 - v7409)
  t238 = (v7377 + v7428)
  t239 = (v7436 + v7421)
  t240 = (v7337 - v7409)
  t241 = (v7428 + v7277)
  t242 = (v7409 + v5401)
  t243 = (v7586 * v7588)
  t244 = (v7588 - v7579)
  t245 = (v7594 + v7602)
  t246 = (v7612 * v7604)
  t247 = (v7579 + v7614)
  t248 = (v7620 - v7627)
  t249 = (v7643 + v7635)
  t250 = (v7604 - v7614)
  t251 = (v7590 - v7627)
  t252 = (v7693 + v7602)
  t253 = (v7725 + v7717)
  t254 = (v7769 - v7762)
  t255 = (v7779 + v7771)
  t256 = (v7791 * v7781)
  t257 = (v7806 - v7793)
  t258 = (v7822 + v7814)
  t259 = (v7781 - v7793)
  t260 = (v7793 + v7762)
  t261 = (v7868 + v7860)
  t262 = (v7901 * v7903)
  t263 = (v7903 - v7909)
  t264 = (v7911 * v7789)
  t265 = (v7905 - v7909)
  t266 = (v7923 - v7919)
  t267 = (v7919 + v7909)
  t268 = (v7972 + v3221)
  t269 = (v7982 * v7222)
  t270 = (v7974 * v7222)
  t271 = (v7984 + v7992)
  t272 = (v7988 + v7992)
  t273 = (v8072 * v8034)
  t274 = (v8079 + v8083)
  t275 = (v8065 * v8108)
  t276 = zext<?>(v8150)
  t277 = zext<?>(v8180)
  t278 = (v8188 >> 0x15)
  t279 = concat(0x0, (((~(v8215) & ~(v8219)) == 1) ? 0x1 : 0x0))
  t280 = zext<?>(v8239)
  t281 = (v8258 << 0x15)
  t282 = (v8181 | v8268)
  t283 = zext<?>(v8282)
  t284 = (v8290 >> 0x2a)
  t285 = concat(0x0, ((v8320 == 1) ? 0x1 : 0x0))
  t286 = zext<?>(v8324)
  t287 = zext<?>(v8327)
  t288 = concat(0x0, (((~(v8367) & ~(v8371)) == 1) ? 0x1 : 0x0))
  t289 = zext<?>(v8402)
  t290 = zext<?>(v8435)
  t291 = (v8275 & v8444)
  t292 = (v8479 << 0x2a)
  t293 = (v8446 | v8489)
  t294 = (v8148 >> 0x3f)
  t295 = zext<?>(v8519)
  t296 = concat(0x0, (((v8320 == 1) ? 0x1 : 0x0) & (((~(v8215) & ~(v8219)) == 1) ? 0x1 : 0x0)))
  t297 = concat(0x0, ((((~(v8367) & ~(v8371)) == 1) ? 0x1 : 0x0) | (((v8320 == 1) ? 0x1 : 0x0) & (((~(v8215) & ~(v8219)) == 1) ? 0x1 : 0x0))))
  t298 = zext<?>(v8543)
  t299 = concat(0x0, ((v8556 == 1) ? 0x1 : 0x0))
  t300 = concat(0x0, (((v8556 == 1) ? 0x1 : 0x0) & ((((~(v8367) & ~(v8371)) == 1) ? 0x1 : 0x0) | (((v8320 == 1) ? 0x1 : 0x0) & (((~(v8215) & ~(v8219)) == 1) ? 0x1 : 0x0)))))
  t301 = concat(extract<63:8>(v8436), (((~(v8592) & ~(v8596)) == 1) ? 0x1 : 0x0))
  t302 = concat(extract<63:8>(v8436), ((((~(v8592) & ~(v8596)) == 1) ? 0x1 : 0x0) | (((v8556 == 1) ? 0x1 : 0x0) & ((((~(v8367) & ~(v8371)) == 1) ? 0x1 : 0x0) | (((v8320 == 1) ? 0x1 : 0x0) & (((~(v8215) & ~(v8219)) == 1) ? 0x1 : 0x0))))))
  t303 = concat(0x0, extract<7:0>(v8503))
  t304 = concat(0x0, (extract<7:0>(v8503) ^ ((((~(v8592) & ~(v8596)) == 1) ? 0x1 : 0x0) | (((v8556 == 1) ? 0x1 : 0x0) & ((((~(v8367) & ~(v8371)) == 1) ? 0x1 : 0x0) | (((v8320 == 1) ? 0x1 : 0x0) & (((~(v8215) & ~(v8219)) == 1) ? 0x1 : 0x0)))))))
  t305 = zext<?>(v8661)
  t306 = (v8662 << 0x3f)
  t307 = ((extract<0:0>((v8496 >> 0x3f)) == 0) ? v8496 : (v8496 & (v8496 - 0x8000000000000000)))
  t308 = (v8672 | v8664)
  t309 = (v8683 ^ v8681)
  t310 = (v8685 * v8681)
  t311 = (v8696 >> 0x3c)
  t312 = (v8705 >> 0x20)
  t313 = (v8707 >> (zext<64>(extract<7:0>(v8698)) & 0x3f))
  t314 = (v8714 ^ v8692)
  t315 = (v8731 * v8681)
  t316 = (v8744 ^ v8742)
  t317 = (v8746 * v8742)
  t318 = (v8757 >> 0x3c)
  t319 = (v8766 >> 0x20)
  t320 = (v8768 >> (zext<64>(extract<7:0>(v8759)) & 0x3f))
  t321 = (v8775 ^ v8753)
  t322 = (v8782 * v8742)
  t323 = (v8789 ^ v8738)
  t324 = (v8802 ^ v8800)
  t325 = (v8804 * v8800)
  t326 = (v8815 >> 0x3c)
  t327 = (v8824 >> 0x20)
  t328 = (v8826 >> (zext<64>(extract<7:0>(v8817)) & 0x3f))
  t329 = (v8840 ^ v8793)
  t330 = (v8833 ^ v8811)
  t331 = (v8849 * v8800)
  t332 = (v8856 ^ v8738)
  t333 = (v8674 ^ v8867)
  t334 = (v8869 * v8867)
  t335 = (v8880 >> 0x3c)
  t336 = (v8889 >> 0x20)
  t337 = (v8891 >> (zext<64>(extract<7:0>(v8882)) & 0x3f))
  t338 = (v8905 ^ v8860)
  t339 = (v8907 | v8842)
  t340 = (v8898 ^ v8876)
  t341 = (v8921 * v8867)
  t342 = (v8928 ^ v8738)
  t343 = (v8939 ^ v8932)
  t344 = (v8941 | v8914)
  t345 = concat(0x0, ((v8960 == 0) ? 0x1 : 0x0))
  t346 = (v9096 & 0xffffffffffffff00)
  t347 = (v9094 | v9098)
  t348 = (v9112 * v9105)
  t349 = -(v9120)
  t350 = (v9122 + v9114)
  t351 = (v9138 - v9120)
  t352 = (v9203 - v9205)
  t353 = (v9207 * v9215)
  t354 = (v9221 - v9205)
  t355 = (v9205 + v9217)
  t356 = (v9223 - v9217)
  t357 = (v9276 * v9215)
  t358 = (v9274 + v9284)
  t359 = (v9288 - v9284)
  t360 = (v9335 * v9337)
  t361 = zext<?>(v9399)
  t362 = concat(extract<63:8>(v9400), (((v6873 == 1) ? 0x1 : 0x0) & ((v6764 == 1) ? 0x1 : 0x0)))
  t363 = concat(extract<63:8>(v9400), 0x0)
  t364 = zext<?>(v9418)
  t365 = concat(extract<63:8>(v9400), ((v6279 == 1) ? 0x1 : 0x0))
  t366 = concat(extract<63:8>(v9400), (((v6279 == 1) ? 0x1 : 0x0) & ((v6353 == 1) ? 0x1 : 0x0)))
  t367 = concat(extract<63:8>(v9400), ((((v6279 == 1) ? 0x1 : 0x0) & ((v6353 == 1) ? 0x1 : 0x0)) & ((v6205 == 1) ? 0x1 : 0x0)))
  t368 = zext<?>(v9452)
  t369 = (v9575 + v6952)
  t370 = (v9615 + v9607)
  t371 = (v9666 + v6412)
  t372 = (v9721 * v9462)
  t373 = (v9727 * v9462)
  t374 = (v9733 + v9729)
  t375 = (v9755 + v9747)
  t376 = (v9777 + v9769)
  t377 = (v9799 + v9791)
  t378 = (v9821 + v9813)
  t379 = (v9723 + v9682)
  t380 = (v9883 + v9875)
  t381 = (v9885 + v8964)
  t382 = (v9943 * v10113)
  t383 = (v10119 >> 0x20)
  t384 = (v10128 >> 0x3c)
  t385 = (v10121 >> (zext<64>(extract<7:0>(v10130)) & 0x3f))
  t386 = (v10137 ^ v10115)
  t387 = (v10144 * v10113)
  t388 = (v10151 ^ v10109)
  t389 = (v10184 * v10155)
  t390 = (v10190 ^ v10109)
  t391 = (v10192 ^ v10186)
  t392 = (v10206 * v10155)
  t393 = (v10212 ^ v10208)
  t394 = (v10221 * v10155)
  t395 = (v10227 - v10223)
  t396 = (v10337 * v10335)
  t397 = (v10343 >> 0x20)
  t398 = (v10352 >> 0x3c)
  t399 = (v10345 >> (zext<64>(extract<7:0>(v10354)) & 0x3f))
  t400 = (v10361 ^ v10339)
  t401 = (v10368 * v10335)
  t402 = (v10375 ^ v10333)
  t403 = (v10386 * v10379)
  t404 = -(v10388)
  t405 = (v10404 * v10379)
  t406 = -(v10406)
  t407 = (v10422 * v10379)
  t408 = -(v10424)
  t409 = (v10440 * v10379)
  t410 = -(v10442)
  t411 = (v10458 * v10379)
  t412 = (v10464 ^ v10333)
  t413 = (v10466 ^ v10460)
  t414 = (v10480 * v10379)
  t415 = (v10486 - v10482)
  t416 = (v10550 * v10548)
  t417 = (v10556 >> 0x20)
  t418 = (v10565 >> 0x3c)
  t419 = (v10558 >> (zext<64>(extract<7:0>(v10567)) & 0x3f))
  t420 = (v10574 ^ v10552)
  t421 = (v10581 * v10548)
  t422 = (v10588 ^ v10473)
  t423 = (v10599 * v10592)
  t424 = (v10605 ^ v10601)
  t425 = (v10614 * v10592)
  t426 = (v10620 ^ v10616)
  t427 = (v10629 * v10592)
  t428 = (v10635 ^ v10631)
  t429 = extract<63:56>(v2059)
  t430 = extract<55:48>(v2059)
  t431 = extract<47:40>(v2059)
  t432 = extract<39:32>(v2059)
  t433 = extract<31:24>(v2059)
  t434 = extract<23:16>(v2059)
  t435 = extract<15:8>(v2059)
  t436 = extract<63:56>(v2050)
  t437 = extract<55:48>(v2050)
  t438 = extract<47:40>(v2050)
  t439 = extract<39:32>(v2050)
  t440 = extract<31:24>(v2050)
  t441 = extract<23:16>(v2050)
  t442 = extract<15:8>(v2050)
  t443 = extract<63:56>(v2056)
  t444 = extract<55:48>(v2056)
  t445 = extract<47:40>(v2056)
  t446 = extract<39:32>(v2056)
  t447 = extract<31:24>(v2056)
  t448 = extract<23:16>(v2056)
  t449 = extract<15:8>(v2056)
  t450 = extract<63:56>(v2048)
  t451 = extract<55:48>(v2048)
  t452 = extract<47:40>(v2048)
  t453 = extract<39:32>(v2048)
  t454 = extract<31:24>(v2048)
  t455 = extract<23:16>(v2048)
  t456 = extract<15:8>(v2048)
  t457 = extract<63:56>(v2049)
  t458 = extract<55:48>(v2049)
  t459 = extract<47:40>(v2049)
  t460 = extract<39:32>(v2049)
  t461 = extract<31:24>(v2049)
  t462 = extract<23:16>(v2049)
  t463 = extract<15:8>(v2049)
  t464 = extract<63:56>(v2055)
  t465 = extract<55:48>(v2055)
  t466 = extract<47:40>(v2055)
  t467 = extract<39:32>(v2055)
  t468 = extract<31:24>(v2055)
  t469 = extract<23:16>(v2055)
  t470 = extract<15:8>(v2055)
  t471 = extract<63:56>(v2054)
  t472 = extract<55:48>(v2054)
  t473 = extract<47:40>(v2054)
  t474 = extract<39:32>(v2054)
  t475 = extract<31:24>(v2054)
  t476 = extract<23:16>(v2054)
  t477 = extract<15:8>(v2054)
  t478 = extract<63:56>(v2051)
  t479 = extract<55:48>(v2051)
  t480 = extract<47:40>(v2051)
  t481 = extract<39:32>(v2051)
  t482 = extract<31:24>(v2051)
  t483 = extract<23:16>(v2051)
  t484 = extract<15:8>(v2051)
  t485 = extract<63:56>(v2247)
  t486 = extract<55:48>(v2247)
  t487 = extract<47:40>(v2247)
  t488 = extract<39:32>(v2247)
  t489 = extract<31:24>(v2247)
  t490 = extract<23:16>(v2247)
  t491 = extract<15:8>(v2247)
  t492 = extract<63:56>(v2058)
  t493 = extract<55:48>(v2058)
  t494 = extract<47:40>(v2058)
  t495 = extract<39:32>(v2058)
  t496 = extract<31:24>(v2058)
  t497 = extract<23:16>(v2058)
  t498 = extract<15:8>(v2058)
  t499 = extract<63:56>(v2053)
  t500 = extract<55:48>(v2053)
  t501 = extract<47:40>(v2053)
  t502 = extract<39:32>(v2053)
  t503 = extract<31:24>(v2053)
  t504 = extract<23:16>(v2053)
  t505 = extract<15:8>(v2053)
  t506 = extract<63:56>(v2057)
  t507 = extract<55:48>(v2057)
  t508 = extract<47:40>(v2057)
  t509 = extract<39:32>(v2057)
  t510 = extract<31:24>(v2057)
  t511 = extract<23:16>(v2057)
  t512 = extract<15:8>(v2057)
  t513 = extract<63:56>(v3060)
  t514 = extract<55:48>(v3060)
  t515 = extract<47:40>(v3060)
  t516 = extract<39:32>(v3060)
  t517 = extract<31:24>(v3060)
  t518 = extract<23:16>(v3060)
  t519 = extract<15:8>(v3060)
  t520 = extract<63:56>(v3130)
  t521 = extract<55:48>(v3130)
  t522 = extract<47:40>(v3130)
  t523 = extract<39:32>(v3130)
  t524 = extract<31:24>(v3130)
  t525 = extract<23:16>(v3130)
  t526 = extract<15:8>(v3130)
  t527 = extract<63:56>(v3156)
  t528 = extract<55:48>(v3156)
  t529 = extract<47:40>(v3156)
  t530 = extract<39:32>(v3156)
  t531 = extract<31:24>(v3156)
  t532 = extract<23:16>(v3156)
  t533 = extract<15:8>(v3156)
  t534 = extract<63:56>(v3169)
  t535 = extract<55:48>(v3169)
  t536 = extract<47:40>(v3169)
  t537 = extract<39:32>(v3169)
  t538 = extract<31:24>(v3169)
  t539 = extract<23:16>(v3169)
  t540 = extract<15:8>(v3169)
  t541 = extract<63:56>(v3182)
  t542 = extract<55:48>(v3182)
  t543 = extract<47:40>(v3182)
  t544 = extract<39:32>(v3182)
  t545 = extract<31:24>(v3182)
  t546 = extract<23:16>(v3182)
  t547 = extract<15:8>(v3182)
  t548 = extract<63:56>(v3195)
  t549 = extract<55:48>(v3195)
  t550 = extract<47:40>(v3195)
  t551 = extract<39:32>(v3195)
  t552 = extract<31:24>(v3195)
  t553 = extract<23:16>(v3195)
  t554 = extract<15:8>(v3195)
  t555 = extract<63:56>(v3208)
  t556 = extract<55:48>(v3208)
  t557 = extract<47:40>(v3208)
  t558 = extract<39:32>(v3208)
  t559 = extract<31:24>(v3208)
  t560 = extract<23:16>(v3208)
  t561 = extract<15:8>(v3208)
  t562 = extract<63:56>(v3221)
  t563 = extract<55:48>(v3221)
  t564 = extract<47:40>(v3221)
  t565 = extract<39:32>(v3221)
  t566 = extract<31:24>(v3221)
  t567 = extract<23:16>(v3221)
  t568 = extract<15:8>(v3221)
  t569 = extract<63:56>(v3247)
  t570 = extract<55:48>(v3247)
  t571 = extract<47:40>(v3247)
  t572 = extract<39:32>(v3247)
  t573 = extract<31:24>(v3247)
  t574 = extract<23:16>(v3247)
  t575 = extract<15:8>(v3247)
  t576 = extract<63:56>(v3260)
  t577 = extract<55:48>(v3260)
  t578 = extract<47:40>(v3260)
  t579 = extract<39:32>(v3260)
  t580 = extract<31:24>(v3260)
  t581 = extract<23:16>(v3260)
  t582 = extract<15:8>(v3260)
  t583 = extract<63:56>(v3297)
  t584 = extract<55:48>(v3297)
  t585 = extract<47:40>(v3297)
  t586 = extract<39:32>(v3297)
  t587 = extract<31:24>(v3297)
  t588 = extract<23:16>(v3297)
  t589 = extract<15:8>(v3297)
  t590 = extract<63:56>(v3690)
  t591 = extract<55:48>(v3690)
  t592 = extract<47:40>(v3690)
  t593 = extract<39:32>(v3690)
  t594 = extract<31:24>(v3690)
  t595 = extract<23:16>(v3690)
  t596 = extract<15:8>(v3690)
  t597 = extract<31:0>((0xc + v4249))
  t598 = (v4251 & 0x1ffffff)
  t599 = (v4254 - 0xc)
  t600 = (extract<31:0>(v4264) + extract<31:0>(v4286))
  t601 = (v4288 & 0x1ffffff)
  t602 = (extract<31:0>(v4336) & extract<31:0>(v4286))
  t603 = (v4338 + extract<31:0>(v4315))
  t604 = (v5508 - v5515)
  t605 = (extract<31:0>(v5527) & extract<31:0>(v5455))
  t606 = extract<63:56>(v5530)
  t607 = extract<55:48>(v5530)
  t608 = extract<47:40>(v5530)
  t609 = extract<39:32>(v5530)
  t610 = extract<31:24>(v5529)
  t611 = extract<23:16>(v5529)
  t612 = extract<15:8>(v5529)
  t613 = extract<63:56>(v5663)
  t614 = extract<55:48>(v5663)
  t615 = extract<47:40>(v5663)
  t616 = extract<39:32>(v5663)
  t617 = extract<31:24>(v5663)
  t618 = extract<23:16>(v5663)
  t619 = extract<15:8>(v5663)
  t620 = extract<63:56>(v5743)
  t621 = extract<55:48>(v5743)
  t622 = extract<47:40>(v5743)
  t623 = extract<39:32>(v5743)
  t624 = extract<31:24>(v5743)
  t625 = extract<23:16>(v5743)
  t626 = extract<15:8>(v5743)
  t627 = extract<63:56>(v5823)
  t628 = extract<55:48>(v5823)
  t629 = extract<47:40>(v5823)
  t630 = extract<39:32>(v5823)
  t631 = extract<31:24>(v5823)
  t632 = extract<23:16>(v5823)
  t633 = extract<15:8>(v5823)
  t634 = (v6190 - v6197)
  t635 = ((v6205 == 1) ? 0x1 : 0x0)
  t636 = (v6264 - v6271)
  t637 = ((v6279 == 1) ? 0x1 : 0x0)
  t638 = (v6338 - v6345)
  t639 = ((v6353 == 1) ? 0x1 : 0x0)
  t640 = extract<63:56>(v6412)
  t641 = extract<55:48>(v6412)
  t642 = extract<47:40>(v6412)
  t643 = extract<39:32>(v6412)
  t644 = extract<31:24>(v6412)
  t645 = extract<23:16>(v6412)
  t646 = extract<15:8>(v6412)
  t647 = extract<31:0>(v6281)
  t648 = ((((v6279 == 1) ? 0x1 : 0x0) & ((v6205 == 1) ? 0x1 : 0x0)) & ((v6353 == 1) ? 0x1 : 0x0))
  t649 = zext<?>(v6585)
  t650 = (v6659 - v6666)
  t651 = (v6749 - v6756)
  t652 = ((v6764 == 1) ? 0x1 : 0x0)
  t653 = extract<63:56>(v6700)
  t654 = extract<55:48>(v6700)
  t655 = extract<47:40>(v6700)
  t656 = extract<39:32>(v6700)
  t657 = extract<31:24>(v6700)
  t658 = extract<23:16>(v6700)
  t659 = extract<15:8>(v6700)
  t660 = extract<31:0>(v6683)
  t661 = (v6851 - v6858)
  t662 = ((v6873 == 1) ? 0x1 : 0x0)
  t663 = extract<31:0>(v6875)
  t664 = extract<63:56>(v6952)
  t665 = extract<55:48>(v6952)
  t666 = extract<47:40>(v6952)
  t667 = extract<39:32>(v6952)
  t668 = extract<31:24>(v6952)
  t669 = extract<23:16>(v6952)
  t670 = extract<15:8>(v6952)
  t671 = extract<63:56>(v7064)
  t672 = extract<55:48>(v7064)
  t673 = extract<47:40>(v7064)
  t674 = extract<39:32>(v7064)
  t675 = extract<31:24>(v7064)
  t676 = extract<23:16>(v7064)
  t677 = extract<15:8>(v7064)
  t678 = ((((v7143 == 0) ? 0x1 : 0x0) | 0x1) & 0x4f)
  t679 = zext<?>(v7198)
  t680 = extract<63:56>(v7202)
  t681 = extract<55:48>(v7202)
  t682 = extract<47:40>(v7202)
  t683 = extract<39:32>(v7202)
  t684 = extract<31:24>(v7199)
  t685 = extract<23:16>(v7199)
  t686 = extract<15:8>(v7199)
  t687 = extract<63:56>(v7233)
  t688 = extract<55:48>(v7233)
  t689 = extract<47:40>(v7233)
  t690 = extract<39:32>(v7233)
  t691 = extract<31:24>(v7233)
  t692 = extract<23:16>(v7233)
  t693 = extract<15:8>(v7233)
  t694 = extract<63:56>(v7277)
  t695 = extract<55:48>(v7277)
  t696 = extract<47:40>(v7277)
  t697 = extract<39:32>(v7277)
  t698 = extract<31:24>(v7277)
  t699 = extract<23:16>(v7277)
  t700 = extract<15:8>(v7277)
  t701 = extract<63:56>(v7306)
  t702 = extract<55:48>(v7306)
  t703 = extract<47:40>(v7306)
  t704 = extract<39:32>(v7306)
  t705 = extract<31:24>(v7306)
  t706 = extract<23:16>(v7306)
  t707 = extract<15:8>(v7306)
  t708 = extract<63:56>(v7556)
  t709 = extract<55:48>(v7556)
  t710 = extract<47:40>(v7556)
  t711 = extract<39:32>(v7556)
  t712 = extract<31:24>(v7556)
  t713 = extract<23:16>(v7556)
  t714 = extract<15:8>(v7556)
  t715 = extract<63:56>(v7741)
  t716 = extract<55:48>(v7741)
  t717 = extract<47:40>(v7741)
  t718 = extract<39:32>(v7741)
  t719 = extract<31:24>(v7741)
  t720 = extract<23:16>(v7741)
  t721 = extract<15:8>(v7741)
  t722 = extract<63:56>(v7882)
  t723 = extract<55:48>(v7882)
  t724 = extract<47:40>(v7882)
  t725 = extract<39:32>(v7882)
  t726 = extract<31:24>(v7882)
  t727 = extract<23:16>(v7882)
  t728 = extract<15:8>(v7882)
  t729 = extract<63:56>(v7953)
  t730 = extract<55:48>(v7953)
  t731 = extract<47:40>(v7953)
  t732 = extract<39:32>(v7953)
  t733 = extract<31:24>(v7953)
  t734 = extract<23:16>(v7953)
  t735 = extract<15:8>(v7953)
  t736 = extract<63:56>(v7994)
  t737 = extract<55:48>(v7994)
  t738 = extract<47:40>(v7994)
  t739 = extract<39:32>(v7994)
  t740 = extract<31:24>(v7994)
  t741 = extract<23:16>(v7994)
  t742 = extract<15:8>(v7994)
  t743 = extract<63:56>(v8013)
  t744 = extract<55:48>(v8013)
  t745 = extract<47:40>(v8013)
  t746 = extract<39:32>(v8013)
  t747 = extract<31:24>(v8013)
  t748 = extract<23:16>(v8013)
  t749 = extract<15:8>(v8013)
  t750 = extract<63:56>(v8085)
  t751 = extract<55:48>(v8085)
  t752 = extract<47:40>(v8085)
  t753 = extract<39:32>(v8085)
  t754 = extract<31:24>(v8085)
  t755 = extract<23:16>(v8085)
  t756 = extract<15:8>(v8085)
  t757 = extract<63:56>(v8108)
  t758 = extract<55:48>(v8108)
  t759 = extract<47:40>(v8108)
  t760 = extract<39:32>(v8108)
  t761 = extract<31:24>(v8108)
  t762 = extract<23:16>(v8108)
  t763 = extract<15:8>(v8108)
  t764 = extract<63:56>(v8127)
  t765 = extract<55:48>(v8127)
  t766 = extract<47:40>(v8127)
  t767 = extract<39:32>(v8127)
  t768 = extract<31:24>(v8127)
  t769 = extract<23:16>(v8127)
  t770 = extract<15:8>(v8127)
  t771 = extract<31:0>(v8148)
  t772 = (v8150 & 0x1fffff)
  t773 = -(v8180)
  t774 = (extract<31:0>(v8190) + extract<31:0>(v8221))
  t775 = (v8239 & 0x1fffff)
  t776 = extract<31:0>(v8322)
  t777 = (v8324 & extract<31:0>(v8221))
  t778 = -(v8282)
  t779 = (v8327 | extract<31:0>(v8379))
  t780 = (v8402 + extract<31:0>(v8292))
  t781 = extract<31:0>(v8503)
  t782 = (v8435 & 0x1fffff)
  t783 = -(v8543)
  t784 = (extract<7:0>(v8503) ^ ((((~(v8592) & ~(v8596)) == 1) ? 0x1 : 0x0) | (((v8556 == 1) ? 0x1 : 0x0) & ((((~(v8367) & ~(v8371)) == 1) ? 0x1 : 0x0) | (((v8320 == 1) ? 0x1 : 0x0) & (((~(v8215) & ~(v8219)) == 1) ? 0x1 : 0x0))))))
  t785 = zext<?>(v8660)
  t786 = extract<63:56>(v8964)
  t787 = extract<55:48>(v8964)
  t788 = extract<47:40>(v8964)
  t789 = extract<39:32>(v8964)
  t790 = extract<31:24>(v8964)
  t791 = extract<23:16>(v8964)
  t792 = extract<15:8>(v8964)
  t793 = extract<63:56>(v8977)
  t794 = extract<55:48>(v8977)
  t795 = extract<47:40>(v8977)
  t796 = extract<39:32>(v8977)
  t797 = extract<31:24>(v8977)
  t798 = extract<23:16>(v8977)
  t799 = extract<15:8>(v8977)
  t800 = extract<63:56>(v8990)
  t801 = extract<55:48>(v8990)
  t802 = extract<47:40>(v8990)
  t803 = extract<39:32>(v8990)
  t804 = extract<31:24>(v8990)
  t805 = extract<23:16>(v8990)
  t806 = extract<15:8>(v8990)
  t807 = extract<63:56>(v9003)
  t808 = extract<55:48>(v9003)
  t809 = extract<47:40>(v9003)
  t810 = extract<39:32>(v9003)
  t811 = extract<31:24>(v9003)
  t812 = extract<23:16>(v9003)
  t813 = extract<15:8>(v9003)
  t814 = extract<63:56>(v9016)
  t815 = extract<55:48>(v9016)
  t816 = extract<47:40>(v9016)
  t817 = extract<39:32>(v9016)
  t818 = extract<31:24>(v9016)
  t819 = extract<23:16>(v9016)
  t820 = extract<15:8>(v9016)
  t821 = extract<63:56>(v9029)
  t822 = extract<55:48>(v9029)
  t823 = extract<47:40>(v9029)
  t824 = extract<39:32>(v9029)
  t825 = extract<31:24>(v9029)
  t826 = extract<23:16>(v9029)
  t827 = extract<15:8>(v9029)
  t828 = extract<63:56>(v9042)
  t829 = extract<55:48>(v9042)
  t830 = extract<47:40>(v9042)
  t831 = extract<39:32>(v9042)
  t832 = extract<31:24>(v9042)
  t833 = extract<23:16>(v9042)
  t834 = extract<15:8>(v9042)
  t835 = extract<63:56>(v9055)
  t836 = extract<55:48>(v9055)
  t837 = extract<47:40>(v9055)
  t838 = extract<39:32>(v9055)
  t839 = extract<31:24>(v9055)
  t840 = extract<23:16>(v9055)
  t841 = extract<15:8>(v9055)
  t842 = extract<63:56>(v9068)
  t843 = extract<55:48>(v9068)
  t844 = extract<47:40>(v9068)
  t845 = extract<39:32>(v9068)
  t846 = extract<31:24>(v9068)
  t847 = extract<23:16>(v9068)
  t848 = extract<15:8>(v9068)
  t849 = extract<63:56>(v9081)
  t850 = extract<55:48>(v9081)
  t851 = extract<47:40>(v9081)
  t852 = extract<39:32>(v9081)
  t853 = extract<31:24>(v9081)
  t854 = extract<23:16>(v9081)
  t855 = extract<15:8>(v9081)
  t856 = extract<63:56>(v9184)
  t857 = extract<55:48>(v9184)
  t858 = extract<47:40>(v9184)
  t859 = extract<39:32>(v9184)
  t860 = extract<31:24>(v9184)
  t861 = extract<23:16>(v9184)
  t862 = extract<15:8>(v9184)
  t863 = extract<63:56>(v9253)
  t864 = extract<55:48>(v9253)
  t865 = extract<47:40>(v9253)
  t866 = extract<39:32>(v9253)
  t867 = extract<31:24>(v9253)
  t868 = extract<23:16>(v9253)
  t869 = extract<15:8>(v9253)
  t870 = extract<63:56>(v9316)
  t871 = extract<55:48>(v9316)
  t872 = extract<47:40>(v9316)
  t873 = extract<39:32>(v9316)
  t874 = extract<31:24>(v9316)
  t875 = extract<23:16>(v9316)
  t876 = extract<15:8>(v9316)
  t877 = extract<63:56>(v9347)
  t878 = extract<55:48>(v9347)
  t879 = extract<47:40>(v9347)
  t880 = extract<39:32>(v9347)
  t881 = extract<31:24>(v9347)
  t882 = extract<23:16>(v9347)
  t883 = extract<15:8>(v9347)
  t884 = extract<31:0>(v9411)
  t885 = ((((v6279 == 1) ? 0x1 : 0x0) & ((v6353 == 1) ? 0x1 : 0x0)) & ((v6205 == 1) ? 0x1 : 0x0))
  t886 = zext<?>(v9451)
  t887 = extract<63:56>(v9949)
  t888 = extract<55:48>(v9949)
  t889 = extract<47:40>(v9949)
  t890 = extract<39:32>(v9949)
  t891 = extract<31:24>(v9949)
  t892 = extract<23:16>(v9949)
  t893 = extract<15:8>(v9949)
  t894 = extract<63:56>(v9953)
  t895 = extract<55:48>(v9953)
  t896 = extract<47:40>(v9953)
  t897 = extract<39:32>(v9953)
  t898 = extract<31:24>(v9953)
  t899 = extract<23:16>(v9953)
  t900 = extract<15:8>(v9953)
  t901 = extract<63:56>(v9973)
  t902 = extract<55:48>(v9973)
  t903 = extract<47:40>(v9973)
  t904 = extract<39:32>(v9973)
  t905 = extract<31:24>(v9973)
  t906 = extract<23:16>(v9973)
  t907 = extract<15:8>(v9973)
  t908 = extract<63:56>(v9963)
  t909 = extract<55:48>(v9963)
  t910 = extract<47:40>(v9963)
  t911 = extract<39:32>(v9963)
  t912 = extract<31:24>(v9963)
  t913 = extract<23:16>(v9963)
  t914 = extract<15:8>(v9963)
  t915 = extract<63:56>(v9969)
  t916 = extract<55:48>(v9969)
  t917 = extract<47:40>(v9969)
  t918 = extract<39:32>(v9969)
  t919 = extract<31:24>(v9969)
  t920 = extract<23:16>(v9969)
  t921 = extract<15:8>(v9969)
  t922 = extract<63:56>(v9927)
  t923 = extract<55:48>(v9927)
  t924 = extract<47:40>(v9927)
  t925 = extract<39:32>(v9927)
  t926 = extract<31:24>(v9927)
  t927 = extract<23:16>(v9927)
  t928 = extract<15:8>(v9927)
  t929 = extract<63:56>(v9983)
  t930 = extract<55:48>(v9983)
  t931 = extract<47:40>(v9983)
  t932 = extract<39:32>(v9983)
  t933 = extract<31:24>(v9983)
  t934 = extract<23:16>(v9983)
  t935 = extract<15:8>(v9983)
  t936 = extract<63:56>(v9961)
  t937 = extract<55:48>(v9961)
  t938 = extract<47:40>(v9961)
  t939 = extract<39:32>(v9961)
  t940 = extract<31:24>(v9961)
  t941 = extract<23:16>(v9961)
  t942 = extract<15:8>(v9961)
  t943 = extract<63:56>(v10111)
  t944 = extract<55:48>(v10111)
  t945 = extract<47:40>(v10111)
  t946 = extract<39:32>(v10111)
  t947 = extract<31:24>(v10111)
  t948 = extract<23:16>(v10111)
  t949 = extract<15:8>(v10111)
  t950 = extract<63:56>(v10155)
  t951 = extract<55:48>(v10155)
  t952 = extract<47:40>(v10155)
  t953 = extract<39:32>(v10155)
  t954 = extract<31:24>(v10155)
  t955 = extract<23:16>(v10155)
  t956 = extract<15:8>(v10155)
  t957 = extract<63:56>(v10214)
  t958 = extract<55:48>(v10214)
  t959 = extract<47:40>(v10214)
  t960 = extract<39:32>(v10214)
  t961 = extract<31:24>(v10214)
  t962 = extract<23:16>(v10214)
  t963 = extract<15:8>(v10214)
  t964 = extract<63:56>(v10109)
  t965 = extract<55:48>(v10109)
  t966 = extract<47:40>(v10109)
  t967 = extract<39:32>(v10109)
  t968 = extract<31:24>(v10109)
  t969 = extract<23:16>(v10109)
  t970 = extract<15:8>(v10109)
  t971 = extract<63:56>(v10331)
  t972 = extract<55:48>(v10331)
  t973 = extract<47:40>(v10331)
  t974 = extract<39:32>(v10331)
  t975 = extract<31:24>(v10331)
  t976 = extract<23:16>(v10331)
  t977 = extract<15:8>(v10331)
  t978 = extract<63:56>(v10333)
  t979 = extract<55:48>(v10333)
  t980 = extract<47:40>(v10333)
  t981 = extract<39:32>(v10333)
  t982 = extract<31:24>(v10333)
  t983 = extract<23:16>(v10333)
  t984 = extract<15:8>(v10333)
  t985 = (v10622 & v10607)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801faa03: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1813a40c1: mov rbp, rsp
    rbp = v2770;

    // 0x1813a40cb: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1813a40d3: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1813a4135: mov rax, rsi
    rax = v2792;

    // 0x1813a413b: mov rsi, r13
    rsi = v2894;

    // 0x1813a414e: imul rdi, rdx
    rdi = v2914;

    // 0x1813a4155: mov rdx, rax
    rdx = v2892;

    // 0x1813a418e: add rax, r8
    rax = v2966;

    // 0x1813a4195: mov r11, r8
    r11 = v2966;

    // 0x1813a41cb: mov rbx, qword ptr [r12 + 0x38]
    rbx = v2050;

    // 0x1813a41d0: add rbx, rax
    rbx = t1;

    // 0x1813a41f8: mov r10, qword ptr [r12]
    r10 = v2710;

    // 0x1813a4203: mov rbx, qword ptr [r12 + 8]
    rbx = v2059;

    // 0x1813a420c: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1813a4218: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1813a4221: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1813a4230: mov r11, qword ptr [r12 + 0xa0]
    r11 = v2055;

    // 0x1813a423c: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1813a424b: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1813a4257: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1813a4272: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x1813a4281: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1813a4290: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x1813a42a6: mov r10, qword ptr [r12 + 0x178]
    r10 = v2057;

    // 0x1813a42d0: mov r10, r13
    r10 = v2894;

    // 0x1813a42e3: mov r12, qword ptr [rbp - 0x18]
    r12 = v2877;

    // 0x1813a42e7: imul r11, r12
    r11 = v3344;

    // 0x1813a430c: mov r10, r13
    r10 = v2894;

    // 0x1813a431f: imul r11, r12
    r11 = v3408;

    // 0x1813a4344: mov r10, r13
    r10 = v2894;

    // 0x1813a4357: imul r11, r12
    r11 = v3470;

    // 0x1813a437c: mov r10, r13
    r10 = v2894;

    // 0x1813a438f: imul r11, r12
    r11 = v3532;

    // 0x1813a43b4: mov r10, r13
    r10 = v2894;

    // 0x1813a43c7: imul r11, r12
    r11 = v3594;

    // 0x1813a43ec: mov r10, r13
    r10 = v2894;

    // 0x1813a43ef: mov rsi, r13
    rsi = v2894;

    // 0x1813a4402: imul r11, r12
    r11 = v3658;

    // 0x1813a4406: mov r13, rdx
    r13 = v2934;

    // 0x1813a4419: mov rax, qword ptr [rbp - 0x128]
    rax = v3297;

    // 0x1813a4452: mov r10, rsi
    r10 = v3646;

    // 0x1813a4458: sub r10, r11
    r10 = v3745;

    // 0x1813a446b: add r9, r11
    r9 = v3771;

    // 0x1813a446e: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2822;

    // 0x1813a4476: add r9, rbx
    r9 = v3779;

    // 0x1813a44ae: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3221;

    // 0x1813a44b2: lea r10, [rdx + rcx]
    r10 = v3852;

    // 0x1813a44ba: add r10, rax
    r10 = v3833;

    // 0x1813a44f9: mov rdx, rsi
    rdx = v3646;

    // 0x1813a4500: mov r10, rsi
    r10 = v3646;

    // 0x1813a4506: sub r10, r11
    r10 = v3936;

    // 0x1813a4519: add r9, r11
    r9 = v3962;

    // 0x1813a4520: add r9, rbx
    r9 = v3970;

    // 0x1813a4527: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2986;

    // 0x1813a452f: mov r11, r14
    r11 = v2852;

    // 0x1813a4554: add rcx, r10
    rcx = v4011;

    // 0x1813a4585: mov rdi, rdx
    rdi = v3921;

    // 0x1813a45c2: imul r8, r12
    r8 = v4113;

    // 0x1813a45de: mov rsi, rdx
    rsi = v4182;

    // 0x1813a45e1: mov r14, qword ptr [rbp - 0x108]
    r14 = v3143;

    // 0x1813a45eb: mov r9, rsi
    r9 = v4188;

    // 0x1813a45fe: imul r10, r12
    r10 = v4208;

    // 0x1813a4616: mov rax, qword ptr [rbp - 0x28]
    rax = v3156;

    // 0x1813a461a: lea edi, [rax + 0xc]
    rdi = t2;

    // 0x1813a461d: and edi, 0x1ffffff
    rdi = t3;

    // 0x1813a4623: mov r8, rax
    r8 = v4249;

    // 0x1813a4626: shr r8, 0x19
    r8 = t4;

    // 0x1813a462f: setb bl
    rbx = t5;

    // 0x1813a4632: add r8d, ebx
    r8 = t6;

    // 0x1813a4635: mov r9, r8
    r9 = v4289;

    // 0x1813a4638: shl r9, 0x19
    r9 = t7;

    // 0x1813a463c: or rdi, r9
    rdi = t8;

    // 0x1813a463f: mov r9, rax
    r9 = v4249;

    // 0x1813a4642: shr r9, 0x32
    r9 = t9;

    // 0x1813a4650: sete r10b
    r10 = t10;

    // 0x1813a4654: and r10d, ebx
    r10 = t11;

    // 0x1813a4657: add r10d, r9d
    r10 = t12;

    // 0x1813a465a: shl r10, 0x32
    r10 = t13;

    // 0x1813a4668: and rdi, rax
    rdi = t14;

    // 0x1813a466b: or rdi, r10
    rdi = t15;

    // 0x1813a466e: mov rax, rdx
    rax = v4182;

    // 0x1813a4671: sub rax, rdi
    rax = t16;

    // 0x1813a4674: imul rax, r12
    rax = v4380;

    // 0x1813a469f: imul r8, r12
    r8 = v4424;

    // 0x1813a46c2: add rcx, qword ptr [rbp - 0x68]
    rcx = t17;

    // 0x1813a46c6: mov rsi, rcx
    rsi = v4464;

    // 0x1813a46c9: sub rsi, r14
    rsi = t18;

    // 0x1813a46cc: sub rsi, rdi
    rsi = t19;

    // 0x1813a46cf: sub rsi, r8
    rsi = t20;

    // 0x1813a46dc: add r9, rsi
    r9 = t21;

    // 0x1813a46e9: add rdi, r9
    rdi = v4516;

    // 0x1813a46f6: mov rdx, qword ptr [rsi + rdi]
    rdx = v4131;

    // 0x1813a4728: lea r9, [rsi + r8]
    r9 = v4542;

    // 0x1813a472c: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3646;

    // 0x1813a4740: sub rcx, r13
    rcx = t22;

    // 0x1813a4743: sub rcx, rsi
    rcx = t23;

    // 0x1813a4746: sub rcx, r8
    rcx = v4610;

    // 0x1813a474e: sub rcx, r10
    rcx = v4618;

    // 0x1813a475b: add rsi, rcx
    rsi = t24;

    // 0x1813a475e: mov rcx, r9
    rcx = v4580;

    // 0x1813a4764: add rcx, r10
    rcx = v4650;

    // 0x1813a476b: mov r9, rax
    r9 = v4453;

    // 0x1813a4775: add rcx, rsi
    rcx = v4658;

    // 0x1813a4785: mov r8, rdx
    r8 = v4538;

    // 0x1813a4788: mov rsi, rdx
    rsi = v4538;

    // 0x1813a4795: mov rax, qword ptr [rbp - 0xc0]
    rax = v3812;

    // 0x1813a479c: lea r14, [rax + rsi]
    r14 = v4723;

    // 0x1813a47a4: mov r12, r11
    r12 = v4000;

    // 0x1813a47b3: mov rsi, r8
    rsi = v4719;

    // 0x1813a47b6: mov rdx, r8
    rdx = v4719;

    // 0x1813a47c6: mov r8, rsi
    r8 = v4791;

    // 0x1813a47d0: mov r8, rdx
    r8 = v4766;

    // 0x1813a47d3: mov r11, rdx
    r11 = v4766;

    // 0x1813a480d: mov rdi, r11
    rdi = v4817;

    // 0x1813a4820: btr rcx, 0x3f
    rcx = v4898;

    // 0x1813a4825: mov rsi, rax
    rsi = v4741;

    // 0x1813a4828: sub rsi, r14
    rsi = v4933;

    // 0x1813a482b: add rsi, rcx
    rsi = v4931;

    // 0x1813a4835: add rsi, rcx
    rsi = v4943;

    // 0x1813a483c: add r14, qword ptr [rbp - 0x110]
    r14 = v3833;

    // 0x1813a4843: add r14, rsi
    r14 = v4968;

    // 0x1813a4867: mov rcx, rax
    rcx = v5010;

    // 0x1813a487b: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3646;

    // 0x1813a4893: imul rdi, qword ptr [rbp - 0x18]
    rdi = v5054;

    // 0x1813a48a2: mov r10, rax
    r10 = v5066;

    // 0x1813a48af: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3247;

    // 0x1813a48b6: mov rdx, r8
    rdx = v5089;

    // 0x1813a48b9: xor rdx, rax
    rdx = t25;

    // 0x1813a48bc: imul rdx, rax
    rdx = t26;

    // 0x1813a48c0: mov rcx, rdx
    rcx = v5100;

    // 0x1813a48c3: shr rcx, 0x3c
    rcx = t27;

    // 0x1813a48c7: mov rsi, rdx
    rsi = v5100;

    // 0x1813a48ca: shr rsi, 0x20
    rsi = t28;

    // 0x1813a48ce: shr rsi, cl
    rsi = t29;

    // 0x1813a48db: xor rsi, rdx
    rsi = t30;

    // 0x1813a48de: imul rsi, rax
    rsi = t31;

    // 0x1813a48ec: mov rdi, r8
    rdi = v5089;

    // 0x1813a48ef: mov r10, r8
    r10 = v5089;

    // 0x1813a48f2: xor rdi, rdx
    rdi = t32;

    // 0x1813a48f5: imul rdi, rdx
    rdi = t33;

    // 0x1813a48f9: mov rcx, rdi
    rcx = v5172;

    // 0x1813a48fc: shr rcx, 0x3c
    rcx = t34;

    // 0x1813a4900: mov rax, rdi
    rax = v5172;

    // 0x1813a4903: shr rax, 0x20
    rax = t35;

    // 0x1813a4907: shr rax, cl
    rax = t36;

    // 0x1813a490a: xor rax, rdi
    rax = t37;

    // 0x1813a490d: imul rax, rdx
    rax = t38;

    // 0x1813a4911: xor rsi, rax
    rsi = t39;

    // 0x1813a491e: add rdx, rsi
    rdx = t40;

    // 0x1813a492b: xor r8, rdi
    r8 = t41;

    // 0x1813a492e: imul r8, rdi
    r8 = t42;

    // 0x1813a4932: mov rcx, r8
    rcx = v5238;

    // 0x1813a4935: shr rcx, 0x3c
    rcx = t43;

    // 0x1813a4939: mov rsi, r8
    rsi = v5238;

    // 0x1813a493c: shr rsi, 0x20
    rsi = t44;

    // 0x1813a4940: shr rsi, cl
    rsi = t45;

    // 0x1813a4943: xor rsi, r8
    rsi = t46;

    // 0x1813a4946: imul rsi, rdi
    rsi = t47;

    // 0x1813a494a: xor rsi, rax
    rsi = t48;

    // 0x1813a4957: mov r8, r10
    r8 = v5163;

    // 0x1813a495a: mov r11, r10
    r11 = v5163;

    // 0x1813a495d: xor r8, rdi
    r8 = t49;

    // 0x1813a4960: imul r8, rdi
    r8 = t50;

    // 0x1813a4964: mov rcx, r8
    rcx = v5298;

    // 0x1813a4967: shr rcx, 0x3c
    rcx = t51;

    // 0x1813a496b: mov r10, r8
    r10 = v5298;

    // 0x1813a496e: shr r10, 0x20
    r10 = t52;

    // 0x1813a4972: shr r10, cl
    r10 = t53;

    // 0x1813a497f: xor rcx, rsi
    rcx = t54;

    // 0x1813a4982: xor r10, r8
    r10 = t55;

    // 0x1813a4985: imul r10, rdi
    r10 = t56;

    // 0x1813a4989: xor r10, rax
    r10 = t57;

    // 0x1813a4996: xor rdi, r10
    rdi = t58;

    // 0x1813a49a3: mov r13, r12
    r13 = v4749;

    // 0x1813a49d3: or rdi, rcx
    rdi = t59;

    // 0x1813a49d6: sete sil
    rsi = t60;

    // 0x1813a49e4: mov r8, r11
    r8 = v5289;

    // 0x1813a49e7: xor r8, rdi
    r8 = t61;

    // 0x1813a49ea: imul r8, rdi
    r8 = t62;

    // 0x1813a49ee: mov rcx, r8
    rcx = v5468;

    // 0x1813a49f1: shr rcx, 0x3c
    rcx = t63;

    // 0x1813a49f5: mov r10, r8
    r10 = v5468;

    // 0x1813a49f8: shr r10, 0x20
    r10 = t64;

    // 0x1813a49fc: shr r10, cl
    r10 = t65;

    // 0x1813a49ff: xor r10, r8
    r10 = t66;

    // 0x1813a4a02: imul r10, rdi
    r10 = t67;

    // 0x1813a4a06: xor r10, rax
    r10 = t68;

    // 0x1813a4a1b: sete al
    rax = t69;

    // 0x1813a4a1e: and eax, esi
    rax = t70;

    // 0x1813a4a20: mov r9, rax
    r9 = v5530;

    // 0x1813a4a34: mov r12, qword ptr [rbp - 0x28]
    r12 = v3156;

    // 0x1813a4a38: mov r8, r12
    r8 = v5552;

    // 0x1813a4a3b: xor r8, rdi
    r8 = t71;

    // 0x1813a4a3e: imul r8, rdi
    r8 = t72;

    // 0x1813a4a42: mov rcx, r8
    rcx = v5563;

    // 0x1813a4a45: shr rcx, 0x3c
    rcx = t73;

    // 0x1813a4a49: mov rsi, r8
    rsi = v5563;

    // 0x1813a4a4c: shr rsi, 0x20
    rsi = t74;

    // 0x1813a4a50: shr rsi, cl
    rsi = t75;

    // 0x1813a4a5d: mov r11, r12
    r11 = v5552;

    // 0x1813a4a60: xor r11, r10
    r11 = t76;

    // 0x1813a4a63: imul r11, r10
    r11 = t77;

    // 0x1813a4a67: mov rcx, r11
    rcx = v5603;

    // 0x1813a4a6a: shr rcx, 0x3c
    rcx = t78;

    // 0x1813a4a6e: mov rax, r11
    rax = v5603;

    // 0x1813a4a71: shr rax, 0x20
    rax = t79;

    // 0x1813a4a75: shr rax, cl
    rax = t80;

    // 0x1813a4a78: xor rsi, r8
    rsi = t81;

    // 0x1813a4a7b: imul rsi, rdi
    rsi = t82;

    // 0x1813a4a7f: xor rax, r11
    rax = t83;

    // 0x1813a4a82: imul rax, r10
    rax = t84;

    // 0x1813a4a86: xor rsi, rax
    rsi = t85;

    // 0x1813a4a93: xor rcx, rsi
    rcx = t86;

    // 0x1813a4a96: mov r10, rcx
    r10 = v5663;

    // 0x1813a4aa7: mov rdi, r12
    rdi = v5552;

    // 0x1813a4aaa: xor rdi, rsi
    rdi = t87;

    // 0x1813a4aad: imul rdi, rsi
    rdi = t88;

    // 0x1813a4ab1: mov rcx, rdi
    rcx = v5694;

    // 0x1813a4ab4: shr rcx, 0x3c
    rcx = t89;

    // 0x1813a4ab8: mov r8, rdi
    r8 = v5694;

    // 0x1813a4abb: shr r8, 0x20
    r8 = t90;

    // 0x1813a4abf: shr r8, cl
    r8 = t91;

    // 0x1813a4ac2: xor r8, rdi
    r8 = t92;

    // 0x1813a4ac5: imul r8, rsi
    r8 = t93;

    // 0x1813a4ac9: xor r8, rax
    r8 = t94;

    // 0x1813a4ad6: xor rcx, r8
    rcx = t95;

    // 0x1813a4ad9: mov r11, rcx
    r11 = v5743;

    // 0x1813a4aea: mov rdi, r12
    rdi = v5552;

    // 0x1813a4aed: xor rdi, rsi
    rdi = t96;

    // 0x1813a4af0: imul rdi, rsi
    rdi = t97;

    // 0x1813a4af4: mov rcx, rdi
    rcx = v5774;

    // 0x1813a4af7: shr rcx, 0x3c
    rcx = t98;

    // 0x1813a4afb: mov r8, rdi
    r8 = v5774;

    // 0x1813a4afe: shr r8, 0x20
    r8 = t99;

    // 0x1813a4b02: shr r8, cl
    r8 = t100;

    // 0x1813a4b05: xor r8, rdi
    r8 = t101;

    // 0x1813a4b08: imul r8, rsi
    r8 = t102;

    // 0x1813a4b0c: xor r8, rax
    r8 = t103;

    // 0x1813a4b19: xor rcx, r8
    rcx = t104;

    // 0x1813a4b1c: mov r8, rcx
    r8 = v5823;

    // 0x1813a4b23: imul rdx, r9
    rdx = t105;

    // 0x1813a4b27: mov r9, r15
    r9 = v2794;

    // 0x1813a4b34: mov r15, r13
    r15 = v5382;

    // 0x1813a4b52: sub rsi, rdx
    rsi = t106;

    // 0x1813a4b59: mov rcx, r11
    rcx = v5750;

    // 0x1813a4b5c: or rcx, r10
    rcx = t107;

    // 0x1813a4b61: or rcx, r8
    rcx = t108;

    // 0x1813a4b64: sete dil
    rdi = t109;

    // 0x1813a4b68: mov r11, rdi
    r11 = v5930;

    // 0x1813a4b75: mov r8, r12
    r8 = v5552;

    // 0x1813a4b78: xor r8, rdi
    r8 = t110;

    // 0x1813a4b7b: imul r8, rdi
    r8 = t111;

    // 0x1813a4b7f: mov rcx, r8
    rcx = v5945;

    // 0x1813a4b82: shr rcx, 0x3c
    rcx = t112;

    // 0x1813a4b86: mov r10, r8
    r10 = v5945;

    // 0x1813a4b89: shr r10, 0x20
    r10 = t113;

    // 0x1813a4b8d: shr r10, cl
    r10 = t114;

    // 0x1813a4b90: xor r10, r8
    r10 = t115;

    // 0x1813a4b93: imul r10, rdi
    r10 = t116;

    // 0x1813a4b97: xor r10, rax
    r10 = t117;

    // 0x1813a4b9a: add rsi, rdx
    rsi = v5843;

    // 0x1813a4b9d: sub r10, rsi
    r10 = t118;

    // 0x1813a4baa: add r14, r10
    r14 = t119;

    // 0x1813a4bc1: mov r10, qword ptr [rbp - 0x50]
    r10 = v3208;

    // 0x1813a4bc5: mov rdi, r10
    rdi = v6038;

    // 0x1813a4bc8: xor rdi, rdx
    rdi = t120;

    // 0x1813a4bcb: imul rdi, rdx
    rdi = t121;

    // 0x1813a4bcf: mov rcx, rdi
    rcx = v6049;

    // 0x1813a4bd2: shr rcx, 0x3c
    rcx = t122;

    // 0x1813a4bd6: mov rax, rdi
    rax = v6049;

    // 0x1813a4bd9: shr rax, 0x20
    rax = t123;

    // 0x1813a4bdd: shr rax, cl
    rax = t124;

    // 0x1813a4be4: add r14, rsi
    r14 = v5992;

    // 0x1813a4be7: xor rax, rdi
    rax = t125;

    // 0x1813a4bea: imul rax, rdx
    rax = t126;

    // 0x1813a4bf8: mov rsi, r10
    rsi = v6038;

    // 0x1813a4bfb: xor rsi, rdx
    rsi = t127;

    // 0x1813a4bfe: imul rsi, rdx
    rsi = t128;

    // 0x1813a4c02: mov rcx, rsi
    rcx = v6112;

    // 0x1813a4c05: shr rcx, 0x3c
    rcx = t129;

    // 0x1813a4c09: mov rdi, rsi
    rdi = v6112;

    // 0x1813a4c0c: shr rdi, 0x20
    rdi = t130;

    // 0x1813a4c10: shr rdi, cl
    rdi = t131;

    // 0x1813a4c13: xor rdi, rsi
    rdi = t132;

    // 0x1813a4c16: imul rdi, rdx
    rdi = t133;

    // 0x1813a4c1a: mov r13, qword ptr [rbp - 0x60]
    r13 = v2822;

    // 0x1813a4c2e: sub r11, r14
    r11 = t134;

    // 0x1813a4c3c: xor rdi, rax
    rdi = t135;

    // 0x1813a4c4c: sete r8b
    r8 = t136;

    // 0x1813a4c5e: mov rsi, r10
    rsi = v6038;

    // 0x1813a4c61: xor rsi, rdx
    rsi = t137;

    // 0x1813a4c64: imul rsi, rdx
    rsi = t138;

    // 0x1813a4c68: mov rcx, rsi
    rcx = v6224;

    // 0x1813a4c6b: shr rcx, 0x3c
    rcx = t139;

    // 0x1813a4c6f: mov rdi, rsi
    rdi = v6224;

    // 0x1813a4c72: shr rdi, 0x20
    rdi = t140;

    // 0x1813a4c76: shr rdi, cl
    rdi = t141;

    // 0x1813a4c79: xor rdi, rsi
    rdi = t142;

    // 0x1813a4c7c: imul rdi, rdx
    rdi = t143;

    // 0x1813a4c80: xor rdi, rax
    rdi = t144;

    // 0x1813a4c90: sete r15b
    r15 = t145;

    // 0x1813a4ca2: mov rsi, r10
    rsi = v6038;

    // 0x1813a4ca5: xor rsi, rdx
    rsi = t146;

    // 0x1813a4ca8: imul rsi, rdx
    rsi = t147;

    // 0x1813a4cac: mov rcx, rsi
    rcx = v6298;

    // 0x1813a4caf: shr rcx, 0x3c
    rcx = t148;

    // 0x1813a4cb3: mov rdi, rsi
    rdi = v6298;

    // 0x1813a4cb6: shr rdi, 0x20
    rdi = t149;

    // 0x1813a4cba: shr rdi, cl
    rdi = t150;

    // 0x1813a4cbd: xor rdi, rsi
    rdi = t151;

    // 0x1813a4cc0: imul rdi, rdx
    rdi = t152;

    // 0x1813a4cc4: xor rdi, rax
    rdi = t153;

    // 0x1813a4cd4: sete bl
    rbx = t154;

    // 0x1813a4ce4: mov rsi, r10
    rsi = v6038;

    // 0x1813a4ce7: xor rsi, rdx
    rsi = t155;

    // 0x1813a4cea: imul rsi, rdx
    rsi = t156;

    // 0x1813a4cee: mov rcx, rsi
    rcx = v6372;

    // 0x1813a4cf1: shr rcx, 0x3c
    rcx = t157;

    // 0x1813a4cf5: mov rdi, rsi
    rdi = v6372;

    // 0x1813a4cf8: shr rdi, 0x20
    rdi = t158;

    // 0x1813a4cfc: shr rdi, cl
    rdi = t159;

    // 0x1813a4cff: xor rdi, rsi
    rdi = t160;

    // 0x1813a4d02: imul rdi, rdx
    rdi = t161;

    // 0x1813a4d06: xor rdi, rax
    rdi = t162;

    // 0x1813a4d10: mov rdx, rdi
    rdx = v6412;

    // 0x1813a4d13: sub rdx, r14
    rdx = t163;

    // 0x1813a4d16: sub rdx, r11
    rdx = v6432;

    // 0x1813a4d23: imul rax, qword ptr [rbp - 0x130]
    rax = t164;

    // 0x1813a4d35: mov r10, rax
    r10 = v6450;

    // 0x1813a4d38: mov r12, rax
    r12 = v6450;

    // 0x1813a4d3b: xor r10, rsi
    r10 = t165;

    // 0x1813a4d3e: imul r10, rsi
    r10 = t166;

    // 0x1813a4d42: mov rcx, r10
    rcx = v6467;

    // 0x1813a4d45: shr rcx, 0x3c
    rcx = t167;

    // 0x1813a4d49: mov rax, r10
    rax = v6467;

    // 0x1813a4d4c: shr rax, 0x20
    rax = t168;

    // 0x1813a4d50: shr rax, cl
    rax = t169;

    // 0x1813a4d5d: add r9, rdx
    r9 = t170;

    // 0x1813a4d60: xor rax, r10
    rax = t171;

    // 0x1813a4d63: imul rax, rsi
    rax = t172;

    // 0x1813a4d71: mov rsi, r12
    rsi = v6458;

    // 0x1813a4d74: xor rsi, rdx
    rsi = t173;

    // 0x1813a4d77: imul rsi, rdx
    rsi = t174;

    // 0x1813a4d7b: mov rcx, rsi
    rcx = v6528;

    // 0x1813a4d7e: shr rcx, 0x3c
    rcx = t175;

    // 0x1813a4d82: mov r10, rsi
    r10 = v6528;

    // 0x1813a4d85: shr r10, 0x20
    r10 = t176;

    // 0x1813a4d89: shr r10, cl
    r10 = t177;

    // 0x1813a4d8c: xor r10, rsi
    r10 = t178;

    // 0x1813a4d8f: imul r10, rdx
    r10 = t179;

    // 0x1813a4d93: mov ecx, r15d
    rcx = t180;

    // 0x1813a4d96: and cl, r8b
    rcx = t181;

    // 0x1813a4d99: and cl, bl
    rcx = t182;

    // 0x1813a4d9b: movzx ecx, cl
    rcx = t183;

    // 0x1813a4da9: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2794;

    // 0x1813a4db0: mov r13, qword ptr [rbp - 0xf8]
    r13 = v4453;

    // 0x1813a4dbe: add rdx, r14
    rdx = v6082;

    // 0x1813a4dcb: sub rdi, rdx
    rdi = t184;

    // 0x1813a4dd9: xor r10, rax
    r10 = t185;

    // 0x1813a4dec: sete r8b
    r8 = t186;

    // 0x1813a4e01: mov r15, r12
    r15 = v6458;

    // 0x1813a4e04: mov rsi, r12
    rsi = v6458;

    // 0x1813a4e07: xor r15, r10
    r15 = t187;

    // 0x1813a4e0a: imul r15, r10
    r15 = t188;

    // 0x1813a4e0e: mov rcx, r15
    rcx = v6709;

    // 0x1813a4e11: shr rcx, 0x3c
    rcx = t189;

    // 0x1813a4e15: mov r12, r15
    r12 = v6709;

    // 0x1813a4e18: shr r12, 0x20
    r12 = t190;

    // 0x1813a4e1c: shr r12, cl
    r12 = t191;

    // 0x1813a4e1f: xor r12, r15
    r12 = t192;

    // 0x1813a4e22: imul r12, r10
    r12 = t193;

    // 0x1813a4e26: xor r12, rax
    r12 = t194;

    // 0x1813a4e36: sete bl
    rbx = t195;

    // 0x1813a4e46: mov r15, rsi
    r15 = v6700;

    // 0x1813a4e50: xor r15, r10
    r15 = t196;

    // 0x1813a4e53: imul r15, r10
    r15 = t197;

    // 0x1813a4e57: mov rcx, r15
    rcx = v6794;

    // 0x1813a4e5a: shr rcx, 0x3c
    rcx = t198;

    // 0x1813a4e5e: mov r12, r15
    r12 = v6794;

    // 0x1813a4e61: shr r12, 0x20
    r12 = t199;

    // 0x1813a4e65: shr r12, cl
    r12 = t200;

    // 0x1813a4e68: xor r12, r15
    r12 = t201;

    // 0x1813a4e6b: imul r12, r10
    r12 = t202;

    // 0x1813a4e6f: mov r10d, r8d
    r10 = t203;

    // 0x1813a4e72: and r10b, bl
    r10 = t204;

    // 0x1813a4e75: and r10b, r13b
    r10 = t205;

    // 0x1813a4e78: xor r12, rax
    r12 = t206;

    // 0x1813a4e8a: sete bl
    rbx = t207;

    // 0x1813a4e9d: mov r12, rsi
    r12 = v6700;

    // 0x1813a4ea0: xor r12, r15
    r12 = t208;

    // 0x1813a4ea3: imul r12, r15
    r12 = t209;

    // 0x1813a4ea7: mov rcx, r12
    rcx = v6895;

    // 0x1813a4eaa: shr rcx, 0x3c
    rcx = t210;

    // 0x1813a4eae: mov r8, r12
    r8 = v6895;

    // 0x1813a4eb1: shr r8, 0x20
    r8 = t211;

    // 0x1813a4eb5: shr r8, cl
    r8 = t212;

    // 0x1813a4ec2: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4683;

    // 0x1813a4ec6: mov r13, qword ptr [rbp - 0x88]
    r13 = v4980;

    // 0x1813a4ed1: xor r8, r12
    r8 = t213;

    // 0x1813a4ed4: imul r8, r15
    r8 = t214;

    // 0x1813a4ed8: xor r8, rax
    r8 = t215;

    // 0x1813a4ee2: mov rax, r8
    rax = v6952;

    // 0x1813a4ee5: sub rax, r14
    rax = t216;

    // 0x1813a4ee8: sub rax, r11
    rax = v6972;

    // 0x1813a4eeb: sub rax, r9
    rax = v6980;

    // 0x1813a4eee: sub rax, rdi
    rax = v6988;

    // 0x1813a4efb: add rcx, rax
    rcx = t217;

    // 0x1813a4efe: add rdx, qword ptr [rbp - 0x140]
    rdx = t218;

    // 0x1813a4f05: add rdx, rdi
    rdx = v7014;

    // 0x1813a4f12: add rax, rdx
    rax = t219;

    // 0x1813a4f24: add rax, rcx
    rax = v7032;

    // 0x1813a4f38: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2794;

    // 0x1813a4f42: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3130;

    // 0x1813a4f46: sub rdx, rax
    rdx = t220;

    // 0x1813a4f53: add rcx, rdx
    rcx = t221;

    // 0x1813a4f56: mov r8, qword ptr [rbp - 0x70]
    r8 = v5823;

    // 0x1813a4f5a: or r8, qword ptr [rbp - 0x78]
    r8 = t222;

    // 0x1813a4f60: mov r14, rsi
    r14 = v7085;

    // 0x1813a4f6c: or r8, qword ptr [rbp - 0x80]
    r8 = t223;

    // 0x1813a4f70: setne bl
    rbx = t224;

    // 0x1813a4f80: or bl, sil
    rbx = t225;

    // 0x1813a4f83: and bl, dl
    rbx = t226;

    // 0x1813a4f85: or r15, qword ptr [rbp - 0x20]
    r15 = v6642;

    // 0x1813a4f8d: mov rax, qword ptr [rbp - 0x18]
    rax = v6173;

    // 0x1813a4f91: or rax, qword ptr [rbp - 0x30]
    rax = v6589;

    // 0x1813a4f95: movzx esi, bl
    rsi = t227;

    // 0x1813a4f98: or rsi, rax
    rsi = v7200;

    // 0x1813a4f9f: mov rbx, rax
    rbx = v7191;

    // 0x1813a4fa2: or r15, rsi
    r15 = v7202;

    // 0x1813a4fa5: imul rcx, r15
    rcx = t228;

    // 0x1813a4fa9: add r8, rcx
    r8 = t229;

    // 0x1813a4fd2: mov rax, qword ptr [rbp - 0x28]
    rax = v3156;

    // 0x1813a4fd6: imul r10, rax
    r10 = t230;

    // 0x1813a4fde: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3182;

    // 0x1813a4fe2: sub rcx, rax
    rcx = t231;

    // 0x1813a4fe5: imul rcx, r15
    rcx = t232;

    // 0x1813a4fe9: add rcx, rax
    rcx = t233;

    // 0x1813a4ff0: mov rcx, rax
    rcx = v7275;

    // 0x1813a4ff3: sub rcx, qword ptr [rbp - 0x150]
    rcx = t234;

    // 0x1813a5004: add rcx, rdx
    rcx = t235;

    // 0x1813a5007: mov r8, qword ptr [rbp - 0x170]
    r8 = v4766;

    // 0x1813a500e: mov rsi, r8
    rsi = v7345;

    // 0x1813a502d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5010;

    // 0x1813a503c: mov r11, qword ptr [rbp - 0xb0]
    r11 = v5530;

    // 0x1813a5043: mov rdx, r11
    rdx = v7405;

    // 0x1813a5046: imul rdx, rcx
    rdx = t236;

    // 0x1813a5050: sub rdi, rdx
    rdi = t237;

    // 0x1813a5053: add r8, rdi
    r8 = t238;

    // 0x1813a5056: add r8, rsi
    r8 = t239;

    // 0x1813a5059: mov r13, qword ptr [rbp - 0xe0]
    r13 = v6018;

    // 0x1813a5060: mov rsi, r13
    rsi = v7452;

    // 0x1813a5063: mov r12, qword ptr [rbp - 0xe8]
    r12 = v5875;

    // 0x1813a506a: or rsi, r12
    rsi = v7456;

    // 0x1813a5071: sub rcx, rdx
    rcx = t240;

    // 0x1813a5074: sub rcx, r8
    rcx = v7469;

    // 0x1813a5077: add rdi, r10
    rdi = t241;

    // 0x1813a507a: sub rdi, r8
    rdi = v7485;

    // 0x1813a507d: add rdx, qword ptr [rbp - 0xf0]
    rdx = t242;

    // 0x1813a5084: add rdx, r8
    rdx = v7501;

    // 0x1813a5087: mov rax, rbx
    rax = v7220;

    // 0x1813a5092: sub rdi, rcx
    rdi = v7493;

    // 0x1813a5095: add rdx, rcx
    rdx = v7509;

    // 0x1813a5098: mov r9, qword ptr [rbp - 0x38]
    r9 = v7171;

    // 0x1813a50a0: add rdx, rdi
    rdx = v7542;

    // 0x1813a50b1: mov rdx, r14
    rdx = v7125;

    // 0x1813a50c1: mov r8, qword ptr [rbp - 0x98]
    r8 = v3169;

    // 0x1813a50c8: imul rdi, r8
    rdi = t243;

    // 0x1813a50cc: sub r8, rcx
    r8 = t244;

    // 0x1813a50d9: add r8, r14
    r8 = t245;

    // 0x1813a50dc: mov r10, r11
    r10 = v7405;

    // 0x1813a50df: imul r10, r8
    r10 = t246;

    // 0x1813a50f0: add rcx, r10
    rcx = t247;

    // 0x1813a50f3: sub r11, rcx
    r11 = t248;

    // 0x1813a5100: add rbx, r11
    rbx = t249;

    // 0x1813a5107: sub r8, r10
    r8 = t250;

    // 0x1813a510a: sub r8, rbx
    r8 = v7657;

    // 0x1813a5111: sub rdi, rcx
    rdi = t251;

    // 0x1813a5114: sub rdi, rbx
    rdi = v7677;

    // 0x1813a5117: sub rdi, r8
    rdi = v7685;

    // 0x1813a511a: add rdi, r14
    rdi = t252;

    // 0x1813a511d: add rbx, rcx
    rbx = v7627;

    // 0x1813a5120: add rbx, r8
    rbx = v7709;

    // 0x1813a512d: add rax, rbx
    rax = t253;

    // 0x1813a5134: mov r11, r9
    r11 = v7550;

    // 0x1813a5137: add rax, rdi
    rax = v7727;

    // 0x1813a514e: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3195;

    // 0x1813a5155: sub rdi, rsi
    rdi = t254;

    // 0x1813a5162: add rcx, rdi
    rcx = t255;

    // 0x1813a5165: mov r10, qword ptr [rbp - 0x40]
    r10 = v7202;

    // 0x1813a5169: mov rdi, r10
    rdi = v7789;

    // 0x1813a516c: imul rdi, rcx
    rdi = t256;

    // 0x1813a5180: sub r8, rdi
    r8 = t257;

    // 0x1813a518d: add r9, r8
    r9 = t258;

    // 0x1813a5190: sub rcx, rdi
    rcx = t259;

    // 0x1813a5193: add rdi, rsi
    rdi = t260;

    // 0x1813a519b: sub rcx, r9
    rcx = v7832;

    // 0x1813a519e: add rdi, r9
    rdi = v7840;

    // 0x1813a51ab: add rax, rdi
    rax = t261;

    // 0x1813a51b3: add rax, rcx
    rax = v7870;

    // 0x1813a51c7: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3208;

    // 0x1813a51cb: imul rdi, rcx
    rdi = t262;

    // 0x1813a51cf: mov rax, qword ptr [rbp - 0x100]
    rax = v4392;

    // 0x1813a51d6: sub rcx, rax
    rcx = t263;

    // 0x1813a51d9: imul rcx, r10
    rcx = t264;

    // 0x1813a51dd: sub rdi, rax
    rdi = t265;

    // 0x1813a51e0: sub rdi, rcx
    rdi = t266;

    // 0x1813a51e3: add rcx, rax
    rcx = t267;

    // 0x1813a51e6: mov rax, r11
    rax = v7739;

    // 0x1813a51ed: add rdi, rcx
    rdi = v7939;

    // 0x1813a51f4: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3039;

    // 0x1813a51fb: add rcx, qword ptr [rbp - 0x58]
    rcx = t268;

    // 0x1813a51ff: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3060;

    // 0x1813a5206: imul rsi, r15
    rsi = t269;

    // 0x1813a520a: imul rcx, r15
    rcx = t270;

    // 0x1813a520e: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7254;

    // 0x1813a5215: add rsi, rdi
    rsi = t271;

    // 0x1813a521f: add rcx, rdi
    rcx = t272;

    // 0x1813a5229: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7386;

    // 0x1813a5234: mov r15, qword ptr [rbp - 0x18]
    r15 = v6173;

    // 0x1813a5238: or r15, r12
    r15 = v7456;

    // 0x1813a523b: or r15, qword ptr [rbp - 0xb0]
    r15 = v5530;

    // 0x1813a5242: or r15, qword ptr [rbp - 0x30]
    r15 = v8051;

    // 0x1813a5246: or r15, r13
    r15 = v8058;

    // 0x1813a5249: or rax, r15
    rax = v8065;

    // 0x1813a524c: imul rax, rcx
    rax = t273;

    // 0x1813a5250: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v5401;

    // 0x1813a5257: add rax, rbx
    rax = t274;

    // 0x1813a525e: mov rax, qword ptr [rbp - 0xc0]
    rax = v3812;

    // 0x1813a5265: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3247;

    // 0x1813a526c: add rax, rcx
    rax = v8106;

    // 0x1813a5273: imul r15, rax
    r15 = t275;

    // 0x1813a528d: mov r15, qword ptr [rbp - 0x70]
    r15 = v7277;

    // 0x1813a5291: mov r8d, r15d
    r8 = t276;

    // 0x1813a5294: sub r8d, r10d
    r8 = t276;

    // 0x1813a52a3: and r8d, eax
    r8 = t277;

    // 0x1813a52a6: mov rcx, r15
    rcx = v8148;

    // 0x1813a52a9: shr rcx, 0x15
    rcx = t278;

    // 0x1813a52ad: mov r13, r10
    r13 = v8144;

    // 0x1813a52ba: seta r11b
    r11 = t279;

    // 0x1813a52c7: add ecx, r11d
    rcx = t280;

    // 0x1813a52ca: mov edx, ecx
    rdx = t280;

    // 0x1813a52cc: sub edx, r13d
    rdx = t280;

    // 0x1813a52cf: sub edx, r9d
    rdx = t280;

    // 0x1813a52d2: mov esi, edx
    rsi = t280;

    // 0x1813a52d4: shl rdx, 0x15
    rdx = t281;

    // 0x1813a52d8: or r8, rdx
    r8 = t282;

    // 0x1813a52db: and esi, eax
    rsi = t283;

    // 0x1813a52dd: mov r12, r15
    r12 = v8148;

    // 0x1813a52e0: shr r12, 0x2a
    r12 = t284;

    // 0x1813a52e4: mov r14, r10
    r14 = v8144;

    // 0x1813a52f3: sete dil
    rdi = t285;

    // 0x1813a52f7: mov ecx, edi
    rcx = t286;

    // 0x1813a52f9: and ecx, r11d
    rcx = t287;

    // 0x1813a531d: seta dl
    rdx = t288;

    // 0x1813a5320: mov rax, qword ptr [rbp - 0x178]
    rax = v5384;

    // 0x1813a532b: or ecx, edx
    rcx = t289;

    // 0x1813a533b: add ecx, r12d
    rcx = t290;

    // 0x1813a5348: and r8, rax
    r8 = t291;

    // 0x1813a5354: mov eax, ecx
    rax = t290;

    // 0x1813a5356: sub eax, r14d
    rax = t290;

    // 0x1813a5359: sub eax, r13d
    rax = t290;

    // 0x1813a535c: mov r12d, eax
    r12 = t290;

    // 0x1813a535f: shl rax, 0x2a
    rax = t292;

    // 0x1813a5363: or r8, rax
    r8 = t293;

    // 0x1813a5366: shr r15, 0x3f
    r15 = t294;

    // 0x1813a536a: mov rax, r10
    rax = v8144;

    // 0x1813a5371: xor r15d, eax
    r15 = t295;

    // 0x1813a5374: and dil, r11b
    rdi = t296;

    // 0x1813a5377: or dl, dil
    rdx = t297;

    // 0x1813a537f: and r12d, edi
    r12 = t298;

    // 0x1813a5388: sete al
    rax = t299;

    // 0x1813a538b: and al, dl
    rax = t300;

    // 0x1813a5399: seta cl
    rcx = t301;

    // 0x1813a53a2: or cl, al
    rcx = t302;

    // 0x1813a53b1: xor dl, r15b
    rdx = t303;

    // 0x1813a53b4: xor dl, cl
    rdx = t304;

    // 0x1813a53b6: movzx eax, dl
    rax = t305;

    // 0x1813a53b9: shl rax, 0x3f
    rax = t306;

    // 0x1813a53bd: btr r8, 0x3f
    r8 = t307;

    // 0x1813a53c2: or r8, rax
    r8 = t308;

    // 0x1813a53cf: mov rdx, r8
    rdx = v8674;

    // 0x1813a53d2: xor rdx, rax
    rdx = t309;

    // 0x1813a53d5: imul rdx, rax
    rdx = t310;

    // 0x1813a53d9: mov rcx, rdx
    rcx = v8692;

    // 0x1813a53dc: shr rcx, 0x3c
    rcx = t311;

    // 0x1813a53e0: mov rdi, rdx
    rdi = v8692;

    // 0x1813a53e3: shr rdi, 0x20
    rdi = t312;

    // 0x1813a53e7: shr rdi, cl
    rdi = t313;

    // 0x1813a53f4: mov rsi, qword ptr [rbp - 0x198]
    rsi = v5129;

    // 0x1813a5401: xor rdi, rdx
    rdi = t314;

    // 0x1813a5404: imul rdi, rax
    rdi = t315;

    // 0x1813a5412: mov rdx, r8
    rdx = v8674;

    // 0x1813a5415: xor rdx, rax
    rdx = t316;

    // 0x1813a5418: imul rdx, rax
    rdx = t317;

    // 0x1813a541c: mov rcx, rdx
    rcx = v8753;

    // 0x1813a541f: shr rcx, 0x3c
    rcx = t318;

    // 0x1813a5423: mov rsi, rdx
    rsi = v8753;

    // 0x1813a5426: shr rsi, 0x20
    rsi = t319;

    // 0x1813a542a: shr rsi, cl
    rsi = t320;

    // 0x1813a542d: xor rsi, rdx
    rsi = t321;

    // 0x1813a5430: imul rsi, rax
    rsi = t322;

    // 0x1813a5434: xor rsi, rdi
    rsi = t323;

    // 0x1813a5441: mov r9, r8
    r9 = v8674;

    // 0x1813a5444: xor r9, rax
    r9 = t324;

    // 0x1813a5447: imul r9, rax
    r9 = t325;

    // 0x1813a544b: mov rcx, r9
    rcx = v8811;

    // 0x1813a544e: shr rcx, 0x3c
    rcx = t326;

    // 0x1813a5452: mov rdx, r9
    rdx = v8811;

    // 0x1813a5455: shr rdx, 0x20
    rdx = t327;

    // 0x1813a5459: shr rdx, cl
    rdx = t328;

    // 0x1813a5466: xor r11, rsi
    r11 = t329;

    // 0x1813a5469: xor rdx, r9
    rdx = t330;

    // 0x1813a546c: imul rdx, rax
    rdx = t331;

    // 0x1813a5470: xor rdx, rdi
    rdx = t332;

    // 0x1813a547d: xor r8, rax
    r8 = t333;

    // 0x1813a5480: imul r8, rax
    r8 = t334;

    // 0x1813a5484: mov rcx, r8
    rcx = v8876;

    // 0x1813a5487: shr rcx, 0x3c
    rcx = t335;

    // 0x1813a548b: mov rsi, r8
    rsi = v8876;

    // 0x1813a548e: shr rsi, 0x20
    rsi = t336;

    // 0x1813a5492: shr rsi, cl
    rsi = t337;

    // 0x1813a549f: xor rcx, rdx
    rcx = t338;

    // 0x1813a54a2: or rcx, r11
    rcx = t339;

    // 0x1813a54a5: xor rsi, r8
    rsi = t340;

    // 0x1813a54a8: imul rsi, rax
    rsi = t341;

    // 0x1813a54ac: xor rsi, rdi
    rsi = t342;

    // 0x1813a54b9: xor rax, rsi
    rax = t343;

    // 0x1813a54be: or rax, rcx
    rax = t344;

    // 0x1813a54c1: mov r12, qword ptr [rbp - 0x188]
    r12 = v2673;

    // 0x1813a54c8: mov r11, qword ptr [rbp - 0x148]
    r11 = v7064;

    // 0x1813a54d3: mov rax, qword ptr [rbp - 0x78]
    rax = v7233;

    // 0x1813a54dc: mov rax, qword ptr [rbp - 0xd0]
    rax = v7994;

    // 0x1813a54e8: mov rax, qword ptr [rbp - 0x28]
    rax = v7556;

    // 0x1813a54f1: mov rax, qword ptr [rbp - 0x98]
    rax = v7741;

    // 0x1813a5500: mov rax, qword ptr [rbp - 0x68]
    rax = v7306;

    // 0x1813a550c: mov rax, qword ptr [rbp - 0xa0]
    rax = v7882;

    // 0x1813a551b: mov rax, qword ptr [rbp - 0x50]
    rax = v7953;

    // 0x1813a5527: mov rax, qword ptr [rbp - 0xc8]
    rax = v8013;

    // 0x1813a5536: mov rax, qword ptr [rbp - 0x58]
    rax = v8085;

    // 0x1813a5542: setne dl
    rdx = t345;

    // 0x1813a5545: mov rax, qword ptr [rbp - 0xb8]
    rax = v3247;

    // 0x1813a554c: and rax, 0xffffffffffffff00
    rax = t346;

    // 0x1813a5552: or rdx, rax
    rdx = t347;

    // 0x1813a555f: imul rax, rdx
    rax = t348;

    // 0x1813a5563: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3812;

    // 0x1813a556a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8127;

    // 0x1813a556e: sub rcx, rdx
    rcx = t349;

    // 0x1813a5571: add rcx, rax
    rcx = t350;

    // 0x1813a5574: mov rax, qword ptr [rbp - 0x10]
    rax = v8108;

    // 0x1813a5578: sub rax, rdx
    rax = t351;

    // 0x1813a557b: add rdx, qword ptr [rbp - 0x110]
    rdx = v9120;

    // 0x1813a5582: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6642;

    // 0x1813a558a: sub rax, rcx
    rax = v9140;

    // 0x1813a558d: add rdx, rcx
    rdx = v9148;

    // 0x1813a5590: mov rbx, qword ptr [rbp - 0x48]
    rbx = v7042;

    // 0x1813a5598: add rdx, rax
    rdx = v9170;

    // 0x1813a55a3: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3260;

    // 0x1813a55aa: mov rax, qword ptr [rbp - 0x100]
    rax = v4392;

    // 0x1813a55b1: sub rcx, rax
    rcx = t352;

    // 0x1813a55b4: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7202;

    // 0x1813a55b8: imul rcx, rdi
    rcx = t353;

    // 0x1813a55bc: mov rdx, qword ptr [rbp - 0x160]
    rdx = v6700;

    // 0x1813a55c3: sub rdx, rax
    rdx = t354;

    // 0x1813a55c6: add rax, rcx
    rax = t355;

    // 0x1813a55c9: sub rdx, rcx
    rdx = t356;

    // 0x1813a55cc: mov r8, qword ptr [rbp - 0x38]
    r8 = v7171;

    // 0x1813a55d4: add rdx, rax
    rdx = v9231;

    // 0x1813a55df: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3273;

    // 0x1813a55e6: mov rax, qword ptr [rbp - 0x1a8]
    rax = v4723;

    // 0x1813a55f0: imul rcx, rdi
    rcx = t357;

    // 0x1813a55f7: add rax, rcx
    rax = t358;

    // 0x1813a55fa: sub r10, rcx
    r10 = t359;

    // 0x1813a5601: add r10, rax
    r10 = v9296;

    // 0x1813a5616: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3297;

    // 0x1813a561d: imul rax, rcx
    rax = t360;

    // 0x1813a5625: add rax, rcx
    rax = v9337;

    // 0x1813a5630: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2822;

    // 0x1813a5634: mov rax, qword ptr [rbp - 0x190]
    rax = v5382;

    // 0x1813a5645: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2794;

    // 0x1813a5654: mov ecx, dword ptr [rbp - 0xd4]
    rcx = t361;

    // 0x1813a565a: and cl, byte ptr [rbp - 1]
    rcx = t362;

    // 0x1813a565d: mov rax, qword ptr [rbp - 0xf8]
    rax = v4453;

    // 0x1813a5664: and cl, al
    rcx = t363;

    // 0x1813a5666: mov edi, ecx
    rdi = t364;

    // 0x1813a566e: mov cl, byte ptr [rbp - 3]
    rcx = t365;

    // 0x1813a5671: and cl, byte ptr [rbp - 2]
    rcx = t366;

    // 0x1813a5674: and cl, byte ptr [rbp - 4]
    rcx = t367;

    // 0x1813a5677: movzx ecx, cl
    rcx = t368;

    // 0x1813a567c: mov r14, qword ptr [rbp - 0xb0]
    r14 = v5530;

    // 0x1813a5683: or eax, r14d
    rax = t70;

    // 0x1813a5686: mov r8, qword ptr [rbp - 0xe0]
    r8 = v6018;

    // 0x1813a568d: or eax, r8d
    rax = t70;

    // 0x1813a5690: or ecx, eax
    rcx = t70;

    // 0x1813a5696: mov rax, qword ptr [rbp - 0x168]
    rax = v6683;

    // 0x1813a569f: or eax, ecx
    rax = t70;

    // 0x1813a56a1: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v3098;

    // 0x1813a56b3: add rdx, rcx
    rdx = v9507;

    // 0x1813a56b6: add rax, qword ptr [rbp - 0x118]
    rax = v4011;

    // 0x1813a56e1: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3117;

    // 0x1813a56e8: mov rcx, rdi
    rcx = v9571;

    // 0x1813a56fb: add rcx, qword ptr [rbp - 0x88]
    rcx = t369;

    // 0x1813a5706: mov r9, rsi
    r9 = v9156;

    // 0x1813a5709: sub rcx, rdx
    rcx = v9593;

    // 0x1813a5716: add rsi, rcx
    rsi = t370;

    // 0x1813a5719: add rdx, rax
    rdx = v9564;

    // 0x1813a572d: add rax, rsi
    rax = v9635;

    // 0x1813a5742: add rax, qword ptr [rbp - 0x180]
    rax = t371;

    // 0x1813a574e: mov rdx, rdi
    rdx = v9571;

    // 0x1813a5751: mov r10, qword ptr [rbp - 0x108]
    r10 = v3143;

    // 0x1813a5768: add rcx, rax
    rcx = v9694;

    // 0x1813a577d: imul rax, r14
    rax = t372;

    // 0x1813a578b: imul rdx, r14
    rdx = t373;

    // 0x1813a5799: add rcx, rdx
    rcx = t374;

    // 0x1813a57a4: sub rdx, rcx
    rdx = v9729;

    // 0x1813a57b1: add rsi, rdx
    rsi = t375;

    // 0x1813a57b8: sub rdx, rsi
    rdx = v9747;

    // 0x1813a57c5: add rdi, rdx
    rdi = t376;

    // 0x1813a57cd: sub rdx, rdi
    rdx = v9769;

    // 0x1813a57da: add r8, rdx
    r8 = t377;

    // 0x1813a57e1: sub rdx, r8
    rdx = v9791;

    // 0x1813a57ee: add r9, rdx
    r9 = t378;

    // 0x1813a57f5: add rax, r10
    rax = t379;

    // 0x1813a57f8: add rax, rcx
    rax = v9835;

    // 0x1813a57fb: add rax, rsi
    rax = v9843;

    // 0x1813a57fe: add rax, rdi
    rax = v9851;

    // 0x1813a5801: add rax, r8
    rax = v9859;

    // 0x1813a5804: add rax, r9
    rax = v9867;

    // 0x1813a5811: add rcx, rax
    rcx = t380;

    // 0x1813a5814: add rcx, r11
    rcx = t381;

    // 0x1813a581e: pop rbp
    rbp = v2057;

    // 0x1803a72b5: mov rsp, r12
    rsp = v8962;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8977;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8990;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9003;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9016;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9029;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9042;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9055;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9068;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9081;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9184;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9253;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9316;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9347;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1800cc5b4: mov rbx, rdx
    rbx = v9943;

    // 0x1800cc5b7: mov r8, rcx
    r8 = v9941;

    // 0x1800cc5c4: imul rdx, rax
    rdx = t382;

    // 0x1800cc5c8: mov r14, rdx
    r14 = v10115;

    // 0x1800cc5cb: shr r14, 0x20
    r14 = t383;

    // 0x1800cc5cf: mov rcx, rdx
    rcx = v10115;

    // 0x1800cc5d2: shr rcx, 0x3c
    rcx = t384;

    // 0x1800cc5d6: shr r14, cl
    r14 = t385;

    // 0x1800cc5d9: xor r14, rdx
    r14 = t386;

    // 0x1800cc5dc: imul r14, rax
    r14 = t387;

    // 0x1800cc5e0: xor r14, rbx
    r14 = t388;

    // 0x1800cc5ff: imul rax, r14
    rax = t389;

    // 0x1800cc60d: xor rcx, rbx
    rcx = t390;

    // 0x1800cc610: xor rcx, rax
    rcx = t391;

    // 0x1800cc61d: imul rax, r14
    rax = t392;

    // 0x1800cc62b: xor rsi, rax
    rsi = t393;

    // 0x1800cc638: imul rax, r14
    rax = t394;

    // 0x1800cc643: sub r8, rax
    r8 = t395;

    // 0x1800cc646: mov rdx, rsi
    rdx = v10214;

    // 0x180185a9d: mov rsi, rdx
    rsi = v10237;

    // 0x180185aa0: mov rbx, rcx
    rbx = v10199;

    // 0x180185aad: mov rdx, rcx
    rdx = v10199;

    // 0x180185ab0: imul rdx, rax
    rdx = t396;

    // 0x180185ab4: mov r15, rdx
    r15 = v10339;

    // 0x180185ab7: shr r15, 0x20
    r15 = t397;

    // 0x180185abb: mov rcx, rdx
    rcx = v10339;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t398;

    // 0x180185ac2: shr r15, cl
    r15 = t399;

    // 0x180185ac5: xor r15, rdx
    r15 = t400;

    // 0x180185ac8: imul r15, rax
    r15 = t401;

    // 0x180185acc: xor r15, rbx
    r15 = t402;

    // 0x180185ad9: imul rax, r15
    rax = t403;

    // 0x180185ae4: neg rax
    rax = t404;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t405;

    // 0x180185b00: neg rax
    rax = t406;

    // 0x180185b11: imul rax, r15
    rax = t407;

    // 0x180185b1c: neg rax
    rax = t408;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t409;

    // 0x180185b38: neg rax
    rax = t410;

    // 0x180185b49: imul rax, r15
    rax = t411;

    // 0x180185b57: xor r8, rbx
    r8 = t412;

    // 0x180185b5a: xor r8, rax
    r8 = t413;

    // 0x180185b67: imul rax, r15
    rax = t414;

    // 0x180185b72: sub r9, rax
    r9 = t415;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fedf0;

    // 0x18000fb79: mov r11, rdx
    r11 = v10456;

    // 0x18000fb7c: mov r9, rcx
    r9 = v10420;

    // 0x18000fb89: mov rdx, r8
    rdx = v10473;

    // 0x18000fb8c: imul rdx, rax
    rdx = t416;

    // 0x18000fb90: mov r10, rdx
    r10 = v10552;

    // 0x18000fb93: shr r10, 0x20
    r10 = t417;

    // 0x18000fb97: mov rcx, rdx
    rcx = v10552;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t418;

    // 0x18000fb9e: shr r10, cl
    r10 = t419;

    // 0x18000fba1: xor r10, rdx
    r10 = t420;

    // 0x18000fba4: imul r10, rax
    r10 = t421;

    // 0x18000fba8: xor r10, r8
    r10 = t422;

    // 0x18000fbb5: imul rax, r10
    rax = t423;

    // 0x18000fbc3: xor rcx, rax
    rcx = t424;

    // 0x18000fbd0: imul rax, r10
    rax = t425;

    // 0x18000fbde: xor r8, rax
    r8 = t426;

    // 0x18000fbeb: imul rax, r10
    rax = t427;

    // 0x18000fbf9: xor rsi, rax
    rsi = t428;

    // 0x18000fbfc: mov r10, rcx
    r10 = v10607;

    // 0x18000fc04: mov rax, r10
    rax = v10644;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t429;
    *(uint8_t*)0x7fff001fee4e = t430;
    *(uint8_t*)0x7fff001fee4d = t431;
    *(uint8_t*)0x7fff001fee4c = t432;
    *(uint8_t*)0x7fff001fee4b = t433;
    *(uint8_t*)0x7fff001fee4a = t434;
    *(uint8_t*)0x7fff001fee49 = t435;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t436;
    *(uint8_t*)0x7fff001fee7e = t437;
    *(uint8_t*)0x7fff001fee7d = t438;
    *(uint8_t*)0x7fff001fee7c = t439;
    *(uint8_t*)0x7fff001fee7b = t440;
    *(uint8_t*)0x7fff001fee7a = t441;
    *(uint8_t*)0x7fff001fee79 = t442;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t443;
    *(uint8_t*)0x7fff001fee26 = t444;
    *(uint8_t*)0x7fff001fee25 = t445;
    *(uint8_t*)0x7fff001fee24 = t446;
    *(uint8_t*)0x7fff001fee23 = t447;
    *(uint8_t*)0x7fff001fee22 = t448;
    *(uint8_t*)0x7fff001fee21 = t449;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t450;
    *(uint8_t*)0x7fff001feebe = t451;
    *(uint8_t*)0x7fff001feebd = t452;
    *(uint8_t*)0x7fff001feebc = t453;
    *(uint8_t*)0x7fff001feebb = t454;
    *(uint8_t*)0x7fff001feeba = t455;
    *(uint8_t*)0x7fff001feeb9 = t456;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t457;
    *(uint8_t*)0x7fff001feec6 = t458;
    *(uint8_t*)0x7fff001feec5 = t459;
    *(uint8_t*)0x7fff001feec4 = t460;
    *(uint8_t*)0x7fff001feec3 = t461;
    *(uint8_t*)0x7fff001feec2 = t462;
    *(uint8_t*)0x7fff001feec1 = t463;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t464;
    *(uint8_t*)0x7fff001feee6 = t465;
    *(uint8_t*)0x7fff001feee5 = t466;
    *(uint8_t*)0x7fff001feee4 = t467;
    *(uint8_t*)0x7fff001feee3 = t468;
    *(uint8_t*)0x7fff001feee2 = t469;
    *(uint8_t*)0x7fff001feee1 = t470;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t471;
    *(uint8_t*)0x7fff001feefe = t472;
    *(uint8_t*)0x7fff001feefd = t473;
    *(uint8_t*)0x7fff001feefc = t474;
    *(uint8_t*)0x7fff001feefb = t475;
    *(uint8_t*)0x7fff001feefa = t476;
    *(uint8_t*)0x7fff001feef9 = t477;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t478;
    *(uint8_t*)0x7fff001fef0e = t479;
    *(uint8_t*)0x7fff001fef0d = t480;
    *(uint8_t*)0x7fff001fef0c = t481;
    *(uint8_t*)0x7fff001fef0b = t482;
    *(uint8_t*)0x7fff001fef0a = t483;
    *(uint8_t*)0x7fff001fef09 = t484;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t485;
    *(uint8_t*)0x7fff001fef36 = t486;
    *(uint8_t*)0x7fff001fef35 = t487;
    *(uint8_t*)0x7fff001fef34 = t488;
    *(uint8_t*)0x7fff001fef33 = t489;
    *(uint8_t*)0x7fff001fef32 = t490;
    *(uint8_t*)0x7fff001fef31 = t491;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t492;
    *(uint8_t*)0x7fff001fef66 = t493;
    *(uint8_t*)0x7fff001fef65 = t494;
    *(uint8_t*)0x7fff001fef64 = t495;
    *(uint8_t*)0x7fff001fef63 = t496;
    *(uint8_t*)0x7fff001fef62 = t497;
    *(uint8_t*)0x7fff001fef61 = t498;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t499;
    *(uint8_t*)0x7fff001fef7e = t500;
    *(uint8_t*)0x7fff001fef7d = t501;
    *(uint8_t*)0x7fff001fef7c = t502;
    *(uint8_t*)0x7fff001fef7b = t503;
    *(uint8_t*)0x7fff001fef7a = t504;
    *(uint8_t*)0x7fff001fef79 = t505;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t506;
    *(uint8_t*)0x7fff001fefbe = t507;
    *(uint8_t*)0x7fff001fefbd = t508;
    *(uint8_t*)0x7fff001fefbc = t509;
    *(uint8_t*)0x7fff001fefbb = t510;
    *(uint8_t*)0x7fff001fefba = t511;
    *(uint8_t*)0x7fff001fefb9 = t512;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180395b94: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801faa14: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801faa25: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1813a40c0: push rbp
    *(uint8_t*)0x7fff001fee37 = t506;
    *(uint8_t*)0x7fff001fee36 = t507;
    *(uint8_t*)0x7fff001fee35 = t508;
    *(uint8_t*)0x7fff001fee34 = t509;
    *(uint8_t*)0x7fff001fee33 = t510;
    *(uint8_t*)0x7fff001fee32 = t511;
    *(uint8_t*)0x7fff001fee31 = t512;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1813a40f4: cmp r15, rax
    *(bytes<0>*)<sym> = 0x719d259ac019d3d6;

    // 0x1813a40fa: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2822;

    // 0x1813a410b: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe293352a230033b4;

    // 0x1813a411c: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe293352a230033b3;

    // 0x1813a412a: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2877;

    // 0x1813a4168: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2946;

    // 0x1813a4191: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2986;

    // 0x1813a41b0: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3019;

    // 0x1813a41c4: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3039;

    // 0x1813a41d3: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t513;
    *(uint8_t*)0x7fff001fed66 = t514;
    *(uint8_t*)0x7fff001fed65 = t515;
    *(uint8_t*)0x7fff001fed64 = t516;
    *(uint8_t*)0x7fff001fed63 = t517;
    *(uint8_t*)0x7fff001fed62 = t518;
    *(uint8_t*)0x7fff001fed61 = t519;
    *(uint64_t*)0x7fff001fed60 = v3060;

    // 0x1813a41e2: mov qword ptr [rbp - 0x1b8], r11
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3079;

    // 0x1813a41f1: mov qword ptr [rbp - 0x1b0], r10
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3098;

    // 0x1813a41fc: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x1;
    *(uint8_t*)0x7fff001fecf6 = 0x3c;
    *(uint8_t*)0x7fff001fecf5 = 0xea;
    *(uint8_t*)0x7fff001fecf4 = 0xb6;
    *(uint8_t*)0x7fff001fecf3 = 0x20;
    *(uint8_t*)0x7fff001fecf2 = 0xd5;
    *(uint8_t*)0x7fff001fecf1 = 0x46;
    *(uint64_t*)0x7fff001fecf0 = v3117;

    // 0x1813a4208: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t520;
    *(uint8_t*)0x7fff001fedfe = t521;
    *(uint8_t*)0x7fff001fedfd = t522;
    *(uint8_t*)0x7fff001fedfc = t523;
    *(uint8_t*)0x7fff001fedfb = t524;
    *(uint8_t*)0x7fff001fedfa = t525;
    *(uint8_t*)0x7fff001fedf9 = t526;
    *(uint64_t*)0x7fff001fedf8 = v3130;

    // 0x1813a4211: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v3143;

    // 0x1813a421d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t527;
    *(uint8_t*)0x7fff001fee0e = t528;
    *(uint8_t*)0x7fff001fee0d = t529;
    *(uint8_t*)0x7fff001fee0c = t530;
    *(uint8_t*)0x7fff001fee0b = t531;
    *(uint8_t*)0x7fff001fee0a = t532;
    *(uint8_t*)0x7fff001fee09 = t533;
    *(uint64_t*)0x7fff001fee08 = v3156;

    // 0x1813a4229: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t534;
    *(uint8_t*)0x7fff001fed9e = t535;
    *(uint8_t*)0x7fff001fed9d = t536;
    *(uint8_t*)0x7fff001fed9c = t537;
    *(uint8_t*)0x7fff001fed9b = t538;
    *(uint8_t*)0x7fff001fed9a = t539;
    *(uint8_t*)0x7fff001fed99 = t540;
    *(uint64_t*)0x7fff001fed98 = v3169;

    // 0x1813a4238: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t541;
    *(uint8_t*)0x7fff001fedce = t542;
    *(uint8_t*)0x7fff001fedcd = t543;
    *(uint8_t*)0x7fff001fedcc = t544;
    *(uint8_t*)0x7fff001fedcb = t545;
    *(uint8_t*)0x7fff001fedca = t546;
    *(uint8_t*)0x7fff001fedc9 = t547;
    *(uint64_t*)0x7fff001fedc8 = v3182;

    // 0x1813a4244: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t548;
    *(uint8_t*)0x7fff001fed96 = t549;
    *(uint8_t*)0x7fff001fed95 = t550;
    *(uint8_t*)0x7fff001fed94 = t551;
    *(uint8_t*)0x7fff001fed93 = t552;
    *(uint8_t*)0x7fff001fed92 = t553;
    *(uint8_t*)0x7fff001fed91 = t554;
    *(uint64_t*)0x7fff001fed90 = v3195;

    // 0x1813a4253: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t555;
    *(uint8_t*)0x7fff001fede6 = t556;
    *(uint8_t*)0x7fff001fede5 = t557;
    *(uint8_t*)0x7fff001fede4 = t558;
    *(uint8_t*)0x7fff001fede3 = t559;
    *(uint8_t*)0x7fff001fede2 = t560;
    *(uint8_t*)0x7fff001fede1 = t561;
    *(uint64_t*)0x7fff001fede0 = v3208;

    // 0x1813a425f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t562;
    *(uint8_t*)0x7fff001fedde = t563;
    *(uint8_t*)0x7fff001feddd = t564;
    *(uint8_t*)0x7fff001feddc = t565;
    *(uint8_t*)0x7fff001feddb = t566;
    *(uint8_t*)0x7fff001fedda = t567;
    *(uint8_t*)0x7fff001fedd9 = t568;
    *(uint64_t*)0x7fff001fedd8 = v3221;

    // 0x1813a426b: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x60;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x4;
    *(uint64_t*)0x7fff001fec90 = v3234;

    // 0x1813a427a: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t569;
    *(uint8_t*)0x7fff001fed7e = t570;
    *(uint8_t*)0x7fff001fed7d = t571;
    *(uint8_t*)0x7fff001fed7c = t572;
    *(uint8_t*)0x7fff001fed7b = t573;
    *(uint8_t*)0x7fff001fed7a = t574;
    *(uint8_t*)0x7fff001fed79 = t575;
    *(uint64_t*)0x7fff001fed78 = v3247;

    // 0x1813a4289: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t576;
    *(uint8_t*)0x7fff001fed06 = t577;
    *(uint8_t*)0x7fff001fed05 = t578;
    *(uint8_t*)0x7fff001fed04 = t579;
    *(uint8_t*)0x7fff001fed03 = t580;
    *(uint8_t*)0x7fff001fed02 = t581;
    *(uint8_t*)0x7fff001fed01 = t582;
    *(uint64_t*)0x7fff001fed00 = v3260;

    // 0x1813a4298: mov qword ptr [rbp - 0x188], r12
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xee;
    *(uint64_t*)0x7fff001feca8 = v2673;

    // 0x1813a429f: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3273;

    // 0x1813a42ae: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t583;
    *(uint8_t*)0x7fff001fed0e = t584;
    *(uint8_t*)0x7fff001fed0d = t585;
    *(uint8_t*)0x7fff001fed0c = t586;
    *(uint8_t*)0x7fff001fed0b = t587;
    *(uint8_t*)0x7fff001fed0a = t588;
    *(uint8_t*)0x7fff001fed09 = t589;
    *(uint64_t*)0x7fff001fed08 = v3297;

    // 0x1813a42bf: mov qword ptr [r10 + r9], r11
    *(uint8_t*)0x7fff001fec67 = t541;
    *(uint8_t*)0x7fff001fec66 = t542;
    *(uint8_t*)0x7fff001fec65 = t543;
    *(uint8_t*)0x7fff001fec64 = t544;
    *(uint8_t*)0x7fff001fec63 = t545;
    *(uint8_t*)0x7fff001fec62 = t546;
    *(uint8_t*)0x7fff001fec61 = t547;
    *(uint64_t*)0x7fff001fec60 = v3182;

    // 0x1813a42fb: mov qword ptr [r10 + r9], rcx
    *(uint8_t*)0x7fff001fec67 = t548;
    *(uint8_t*)0x7fff001fec66 = t549;
    *(uint8_t*)0x7fff001fec65 = t550;
    *(uint8_t*)0x7fff001fec64 = t551;
    *(uint8_t*)0x7fff001fec63 = t552;
    *(uint8_t*)0x7fff001fec62 = t553;
    *(uint8_t*)0x7fff001fec61 = t554;
    *(uint64_t*)0x7fff001fec60 = v3195;

    // 0x1813a4333: mov qword ptr [r10 + r9], rax
    *(uint8_t*)0x7fff001fec67 = t576;
    *(uint8_t*)0x7fff001fec66 = t577;
    *(uint8_t*)0x7fff001fec65 = t578;
    *(uint8_t*)0x7fff001fec64 = t579;
    *(uint8_t*)0x7fff001fec63 = t580;
    *(uint8_t*)0x7fff001fec62 = t581;
    *(uint8_t*)0x7fff001fec61 = t582;
    *(uint64_t*)0x7fff001fec60 = v3260;

    // 0x1813a436b: mov qword ptr [r10 + r9], rsi
    *(uint64_t*)0x7fff001fec60 = v3234;

    // 0x1813a43a3: mov qword ptr [r10 + r9], rdi
    *(uint8_t*)0x7fff001fec67 = t569;
    *(uint8_t*)0x7fff001fec66 = t570;
    *(uint8_t*)0x7fff001fec65 = t571;
    *(uint8_t*)0x7fff001fec64 = t572;
    *(uint8_t*)0x7fff001fec63 = t573;
    *(uint8_t*)0x7fff001fec62 = t574;
    *(uint8_t*)0x7fff001fec61 = t575;
    *(uint64_t*)0x7fff001fec60 = v3247;

    // 0x1813a43db: mov qword ptr [r10 + r9], rbx
    *(uint8_t*)0x7fff001fec67 = t520;
    *(uint8_t*)0x7fff001fec66 = t521;
    *(uint8_t*)0x7fff001fec65 = t522;
    *(uint8_t*)0x7fff001fec64 = t523;
    *(uint8_t*)0x7fff001fec63 = t524;
    *(uint8_t*)0x7fff001fec62 = t525;
    *(uint8_t*)0x7fff001fec61 = t526;
    *(uint64_t*)0x7fff001fec60 = v3130;

    // 0x1813a4420: mov qword ptr [r10 + r9], rax
    *(uint8_t*)0x7fff001fec67 = t590;
    *(uint8_t*)0x7fff001fec66 = t591;
    *(uint8_t*)0x7fff001fec65 = t592;
    *(uint8_t*)0x7fff001fec64 = t593;
    *(uint8_t*)0x7fff001fec63 = t594;
    *(uint8_t*)0x7fff001fec62 = t595;
    *(uint8_t*)0x7fff001fec61 = t596;
    *(uint64_t*)0x7fff001fec60 = v3690;

    // 0x1813a4493: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3812;

    // 0x1813a44a7: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3833;

    // 0x1813a44c7: mov qword ptr [r11 + r9], r10
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v3860;

    // 0x1813a44fc: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3646;

    // 0x1813a4542: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4011;

    // 0x1813a454d: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4030;

    // 0x1813a4572: movdqu xmmword ptr [rsi + r9], xmm1
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint128_t*)0x7fff001ff030 = 0x0;

    // 0x1813a45c6: mov qword ptr [r8 + rdi], r9
    *(uint64_t*)0x7fff001fec60 = v4150;

    // 0x1813a4612: mov qword ptr [r9 + r8], rdi
    *(uint8_t*)0x7fff001fec67 = 0x72;
    *(uint8_t*)0x7fff001fec66 = 0x2a;
    *(uint8_t*)0x7fff001fec65 = 0x4a;
    *(uint8_t*)0x7fff001fec64 = 0x54;
    *(uint8_t*)0x7fff001fec63 = 0x2e;
    *(uint8_t*)0x7fff001fec62 = 0x5c;
    *(uint8_t*)0x7fff001fec61 = 0x8e;
    *(uint64_t*)0x7fff001fec60 = v4131;

    // 0x1813a461a: lea edi, [rax + 0xc]
    *(bytes<0>*)<sym> = t597;

    // 0x1813a461d: and edi, 0x1ffffff
    *(bytes<0>*)<sym> = t598;

    // 0x1813a462c: cmp edi, 0xc
    *(bytes<0>*)<sym> = t599;

    // 0x1813a4632: add r8d, ebx
    *(bytes<0>*)<sym> = t600;

    // 0x1813a4649: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t601;

    // 0x1813a4654: and r10d, ebx
    *(bytes<0>*)<sym> = t602;

    // 0x1813a4657: add r10d, r9d
    *(bytes<0>*)<sym> = t603;

    // 0x1813a467b: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x2e;
    *(uint8_t*)0x7fff001fed32 = 0x5c;
    *(uint8_t*)0x7fff001fed31 = 0x8e;
    *(uint64_t*)0x7fff001fed30 = v4392;

    // 0x1813a46af: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5c760854433e19d8;

    // 0x1813a476e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4453;

    // 0x1813a4778: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4683;

    // 0x1813a478e: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x1c;
    *(uint8_t*)0x7fff001fec8e = 0x8a;
    *(uint8_t*)0x7fff001fec8d = 0x92;
    *(uint8_t*)0x7fff001fec8c = 0x95;
    *(uint8_t*)0x7fff001fec8b = 0xb;
    *(uint8_t*)0x7fff001fec8a = 0x97;
    *(uint8_t*)0x7fff001fec89 = 0x23;
    *(uint64_t*)0x7fff001fec88 = v4723;

    // 0x1813a47bf: test ecx, ecx
    *(bytes<0>*)<sym> = 0x1c8ee9;

    // 0x1813a47d6: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x72;
    *(uint8_t*)0x7fff001fecc6 = 0x2a;
    *(uint8_t*)0x7fff001fecc5 = 0x4a;
    *(uint8_t*)0x7fff001fecc4 = 0x54;
    *(uint8_t*)0x7fff001fecc3 = 0x2e;
    *(uint8_t*)0x7fff001fecc2 = 0x5c;
    *(uint8_t*)0x7fff001fecc1 = 0x8e;
    *(uint64_t*)0x7fff001fecc0 = v4766;

    // 0x1813a47e4: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x12a172;

    // 0x1813a4814: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x1eaffb;

    // 0x1813a4846: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v4980;

    // 0x1813a486a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5010;

    // 0x1813a489b: mov qword ptr [rbp - 0x158], r13
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xf0;
    *(uint64_t*)0x7fff001fecd8 = v3670;

    // 0x1813a48d4: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fec9f = 0x58;
    *(uint8_t*)0x7fff001fec9e = 0xb5;
    *(uint8_t*)0x7fff001fec9d = 0x4b;
    *(uint8_t*)0x7fff001fec9c = 0xfe;
    *(uint8_t*)0x7fff001fec9b = 0x73;
    *(uint8_t*)0x7fff001fec9a = 0xb9;
    *(uint8_t*)0x7fff001fec99 = 0xe4;
    *(uint64_t*)0x7fff001fec98 = v5129;

    // 0x1813a499c: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = 0x6e;
    *(uint8_t*)0x7fff001fece6 = 0xa1;
    *(uint8_t*)0x7fff001fece5 = 0x85;
    *(uint8_t*)0x7fff001fece4 = 0xf;
    *(uint8_t*)0x7fff001fece3 = 0xb8;
    *(uint8_t*)0x7fff001fece2 = 0x1d;
    *(uint8_t*)0x7fff001fece1 = 0x4c;
    *(uint64_t*)0x7fff001fece0 = v5363;

    // 0x1813a49aa: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5384;

    // 0x1813a49be: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v5401;

    // 0x1813a49ce: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = 0x88;

    // 0x1813a4a13: cmp r10, rax
    *(bytes<0>*)<sym> = t604;

    // 0x1813a4a1e: and eax, esi
    *(bytes<0>*)<sym> = t605;

    // 0x1813a4a23: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t606;
    *(uint8_t*)0x7fff001fed86 = t607;
    *(uint8_t*)0x7fff001fed85 = t608;
    *(uint8_t*)0x7fff001fed84 = t609;
    *(uint8_t*)0x7fff001fed83 = t610;
    *(uint8_t*)0x7fff001fed82 = t611;
    *(uint8_t*)0x7fff001fed81 = t612;
    *(uint64_t*)0x7fff001fed80 = v5530;

    // 0x1813a4a99: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t613;
    *(uint8_t*)0x7fff001fedbe = t614;
    *(uint8_t*)0x7fff001fedbd = t615;
    *(uint8_t*)0x7fff001fedbc = t616;
    *(uint8_t*)0x7fff001fedbb = t617;
    *(uint8_t*)0x7fff001fedba = t618;
    *(uint8_t*)0x7fff001fedb9 = t619;
    *(uint64_t*)0x7fff001fedb8 = v5663;

    // 0x1813a4adc: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t620;
    *(uint8_t*)0x7fff001fedb6 = t621;
    *(uint8_t*)0x7fff001fedb5 = t622;
    *(uint8_t*)0x7fff001fedb4 = t623;
    *(uint8_t*)0x7fff001fedb3 = t624;
    *(uint8_t*)0x7fff001fedb2 = t625;
    *(uint8_t*)0x7fff001fedb1 = t626;
    *(uint64_t*)0x7fff001fedb0 = v5743;

    // 0x1813a4b1f: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t627;
    *(uint8_t*)0x7fff001fedc6 = t628;
    *(uint8_t*)0x7fff001fedc5 = t629;
    *(uint8_t*)0x7fff001fedc4 = t630;
    *(uint8_t*)0x7fff001fedc3 = t631;
    *(uint8_t*)0x7fff001fedc2 = t632;
    *(uint8_t*)0x7fff001fedc1 = t633;
    *(uint64_t*)0x7fff001fedc0 = v5823;

    // 0x1813a4b2a: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x3e;
    *(uint8_t*)0x7fff001fed8e = 0x6;
    *(uint8_t*)0x7fff001fed8d = 0x17;
    *(uint8_t*)0x7fff001fed8c = 0x82;
    *(uint8_t*)0x7fff001fed8b = 0xbc;
    *(uint8_t*)0x7fff001fed8a = 0x4f;
    *(uint8_t*)0x7fff001fed89 = 0x92;
    *(uint64_t*)0x7fff001fed88 = v2794;

    // 0x1813a4b37: mov qword ptr [rbp - 0x190], r13
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5382;

    // 0x1813a4b41: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5875;

    // 0x1813a4bb0: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6018;

    // 0x1813a4c34: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6173;

    // 0x1813a4c49: cmp rdi, rcx
    *(bytes<0>*)<sym> = t634;

    // 0x1813a4c50: mov byte ptr [rbp - 4], r8b
    *(uint8_t*)0x7fff001fee2c = t635;
    *(uint8_t*)0x7fff001fee2c = t635;

    // 0x1813a4c8d: cmp rdi, rcx
    *(bytes<0>*)<sym> = t636;

    // 0x1813a4c94: mov byte ptr [rbp - 3], r15b
    *(uint8_t*)0x7fff001fee2d = t637;
    *(uint8_t*)0x7fff001fee2d = t637;

    // 0x1813a4cd1: cmp rdi, rcx
    *(bytes<0>*)<sym> = t638;

    // 0x1813a4cd7: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t639;
    *(uint8_t*)0x7fff001fee2e = t639;

    // 0x1813a4d09: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t640;
    *(uint8_t*)0x7fff001fecb6 = t641;
    *(uint8_t*)0x7fff001fecb5 = t642;
    *(uint8_t*)0x7fff001fecb4 = t643;
    *(uint8_t*)0x7fff001fecb3 = t644;
    *(uint8_t*)0x7fff001fecb2 = t645;
    *(uint8_t*)0x7fff001fecb1 = t646;
    *(uint64_t*)0x7fff001fecb0 = v6412;

    // 0x1813a4d93: mov ecx, r15d
    *(bytes<0>*)<sym> = t647;

    // 0x1813a4d9b: movzx ecx, cl
    *(bytes<0>*)<sym> = t648;
    *(bytes<0>*)<sym> = t649;

    // 0x1813a4da1: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6589;

    // 0x1813a4dd1: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6642;

    // 0x1813a4de9: cmp r10, rcx
    *(bytes<0>*)<sym> = t650;

    // 0x1813a4df0: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6683;

    // 0x1813a4e33: cmp r12, rcx
    *(bytes<0>*)<sym> = t651;

    // 0x1813a4e39: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t652;
    *(uint8_t*)0x7fff001fee2f = t652;

    // 0x1813a4e49: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t653;
    *(uint8_t*)0x7fff001fecd6 = t654;
    *(uint8_t*)0x7fff001fecd5 = t655;
    *(uint8_t*)0x7fff001fecd4 = t656;
    *(uint8_t*)0x7fff001fecd3 = t657;
    *(uint8_t*)0x7fff001fecd2 = t658;
    *(uint8_t*)0x7fff001fecd1 = t659;
    *(uint64_t*)0x7fff001fecd0 = v6700;

    // 0x1813a4e6f: mov r10d, r8d
    *(bytes<0>*)<sym> = t660;

    // 0x1813a4e87: cmp r12, rcx
    *(bytes<0>*)<sym> = t661;

    // 0x1813a4e8d: mov dword ptr [rbp - 0xd4], ebx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = t662;
    *(uint32_t*)0x7fff001fed5c = t663;

    // 0x1813a4ecd: mov qword ptr [rcx + rsi], r13
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint64_t*)0x7fff001ff0d0 = v6928;

    // 0x1813a4edb: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t664;
    *(uint8_t*)0x7fff001fedae = t665;
    *(uint8_t*)0x7fff001fedad = t666;
    *(uint8_t*)0x7fff001fedac = t667;
    *(uint8_t*)0x7fff001fedab = t668;
    *(uint8_t*)0x7fff001fedaa = t669;
    *(uint8_t*)0x7fff001feda9 = t670;
    *(uint64_t*)0x7fff001feda8 = v6952;

    // 0x1813a4f20: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7042;

    // 0x1813a4f27: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t671;
    *(uint8_t*)0x7fff001fecee = t672;
    *(uint8_t*)0x7fff001feced = t673;
    *(uint8_t*)0x7fff001fecec = t674;
    *(uint8_t*)0x7fff001feceb = t675;
    *(uint8_t*)0x7fff001fecea = t676;
    *(uint8_t*)0x7fff001fece9 = t677;
    *(uint64_t*)0x7fff001fece8 = v7064;

    // 0x1813a4f89: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v7171;

    // 0x1813a4f95: movzx esi, bl
    *(bytes<0>*)<sym> = t678;
    *(bytes<0>*)<sym> = t679;

    // 0x1813a4f9b: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t680;
    *(uint8_t*)0x7fff001fedf6 = t681;
    *(uint8_t*)0x7fff001fedf5 = t682;
    *(uint8_t*)0x7fff001fedf4 = t683;
    *(uint8_t*)0x7fff001fedf3 = t684;
    *(uint8_t*)0x7fff001fedf2 = t685;
    *(uint8_t*)0x7fff001fedf1 = t686;
    *(uint64_t*)0x7fff001fedf0 = v7202;

    // 0x1813a4fac: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t687;
    *(uint8_t*)0x7fff001fedbe = t688;
    *(uint8_t*)0x7fff001fedbd = t689;
    *(uint8_t*)0x7fff001fedbc = t690;
    *(uint8_t*)0x7fff001fedbb = t691;
    *(uint8_t*)0x7fff001fedba = t692;
    *(uint8_t*)0x7fff001fedb9 = t693;
    *(uint64_t*)0x7fff001fedb8 = v7233;

    // 0x1813a4fc1: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xef;
    *(uint8_t*)0x7fff001feda6 = 0x2f;
    *(uint8_t*)0x7fff001feda5 = 0x22;
    *(uint8_t*)0x7fff001feda4 = 0x24;
    *(uint8_t*)0x7fff001feda3 = 0x7;
    *(uint8_t*)0x7fff001feda2 = 0xb0;
    *(uint8_t*)0x7fff001feda1 = 0x62;
    *(uint64_t*)0x7fff001feda0 = v7254;

    // 0x1813a4fda: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t694;
    *(uint8_t*)0x7fff001fedc6 = t695;
    *(uint8_t*)0x7fff001fedc5 = t696;
    *(uint8_t*)0x7fff001fedc4 = t697;
    *(uint8_t*)0x7fff001fedc3 = t698;
    *(uint8_t*)0x7fff001fedc2 = t699;
    *(uint8_t*)0x7fff001fedc1 = t700;
    *(uint64_t*)0x7fff001fedc0 = v7277;

    // 0x1813a4fec: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t701;
    *(uint8_t*)0x7fff001fedce = t702;
    *(uint8_t*)0x7fff001fedcd = t703;
    *(uint8_t*)0x7fff001fedcc = t704;
    *(uint8_t*)0x7fff001fedcb = t705;
    *(uint8_t*)0x7fff001fedca = t706;
    *(uint8_t*)0x7fff001fedc9 = t707;
    *(uint64_t*)0x7fff001fedc8 = v7306;

    // 0x1813a5038: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v7386;

    // 0x1813a508a: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7220;

    // 0x1813a50a3: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t708;
    *(uint8_t*)0x7fff001fee0e = t709;
    *(uint8_t*)0x7fff001fee0d = t710;
    *(uint8_t*)0x7fff001fee0c = t711;
    *(uint8_t*)0x7fff001fee0b = t712;
    *(uint8_t*)0x7fff001fee0a = t713;
    *(uint8_t*)0x7fff001fee09 = t714;
    *(uint64_t*)0x7fff001fee08 = v7556;

    // 0x1813a513a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t715;
    *(uint8_t*)0x7fff001fed9e = t716;
    *(uint8_t*)0x7fff001fed9d = t717;
    *(uint8_t*)0x7fff001fed9c = t718;
    *(uint8_t*)0x7fff001fed9b = t719;
    *(uint8_t*)0x7fff001fed9a = t720;
    *(uint8_t*)0x7fff001fed99 = t721;
    *(uint64_t*)0x7fff001fed98 = v7741;

    // 0x1813a51b6: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t722;
    *(uint8_t*)0x7fff001fed96 = t723;
    *(uint8_t*)0x7fff001fed95 = t724;
    *(uint8_t*)0x7fff001fed94 = t725;
    *(uint8_t*)0x7fff001fed93 = t726;
    *(uint8_t*)0x7fff001fed92 = t727;
    *(uint8_t*)0x7fff001fed91 = t728;
    *(uint64_t*)0x7fff001fed90 = v7882;

    // 0x1813a51f0: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t729;
    *(uint8_t*)0x7fff001fede6 = t730;
    *(uint8_t*)0x7fff001fede5 = t731;
    *(uint8_t*)0x7fff001fede4 = t732;
    *(uint8_t*)0x7fff001fede3 = t733;
    *(uint8_t*)0x7fff001fede2 = t734;
    *(uint8_t*)0x7fff001fede1 = t735;
    *(uint64_t*)0x7fff001fede0 = v7953;

    // 0x1813a5218: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t736;
    *(uint8_t*)0x7fff001fed66 = t737;
    *(uint8_t*)0x7fff001fed65 = t738;
    *(uint8_t*)0x7fff001fed64 = t739;
    *(uint8_t*)0x7fff001fed63 = t740;
    *(uint8_t*)0x7fff001fed62 = t741;
    *(uint8_t*)0x7fff001fed61 = t742;
    *(uint64_t*)0x7fff001fed60 = v7994;

    // 0x1813a5222: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t743;
    *(uint8_t*)0x7fff001fed6e = t744;
    *(uint8_t*)0x7fff001fed6d = t745;
    *(uint8_t*)0x7fff001fed6c = t746;
    *(uint8_t*)0x7fff001fed6b = t747;
    *(uint8_t*)0x7fff001fed6a = t748;
    *(uint8_t*)0x7fff001fed69 = t749;
    *(uint64_t*)0x7fff001fed68 = v8013;

    // 0x1813a525a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t750;
    *(uint8_t*)0x7fff001fedde = t751;
    *(uint8_t*)0x7fff001feddd = t752;
    *(uint8_t*)0x7fff001feddc = t753;
    *(uint8_t*)0x7fff001feddb = t754;
    *(uint8_t*)0x7fff001fedda = t755;
    *(uint8_t*)0x7fff001fedd9 = t756;
    *(uint64_t*)0x7fff001fedd8 = v8085;

    // 0x1813a526f: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t757;
    *(uint8_t*)0x7fff001fee26 = t758;
    *(uint8_t*)0x7fff001fee25 = t759;
    *(uint8_t*)0x7fff001fee24 = t760;
    *(uint8_t*)0x7fff001fee23 = t761;
    *(uint8_t*)0x7fff001fee22 = t762;
    *(uint8_t*)0x7fff001fee21 = t763;
    *(uint64_t*)0x7fff001fee20 = v8108;

    // 0x1813a5277: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t764;
    *(uint8_t*)0x7fff001fee1e = t765;
    *(uint8_t*)0x7fff001fee1d = t766;
    *(uint8_t*)0x7fff001fee1c = t767;
    *(uint8_t*)0x7fff001fee1b = t768;
    *(uint8_t*)0x7fff001fee1a = t769;
    *(uint8_t*)0x7fff001fee19 = t770;
    *(uint64_t*)0x7fff001fee18 = v8127;

    // 0x1813a5291: mov r8d, r15d
    *(bytes<0>*)<sym> = t771;

    // 0x1813a52a3: and r8d, eax
    *(bytes<0>*)<sym> = t772;

    // 0x1813a52b7: cmp edx, r8d
    *(bytes<0>*)<sym> = t773;

    // 0x1813a52c1: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813a52c7: add ecx, r11d
    *(bytes<0>*)<sym> = t774;

    // 0x1813a52db: and esi, eax
    *(bytes<0>*)<sym> = t775;

    // 0x1813a52ed: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t775;

    // 0x1813a52f7: mov ecx, edi
    *(bytes<0>*)<sym> = t776;

    // 0x1813a52f9: and ecx, r11d
    *(bytes<0>*)<sym> = t777;

    // 0x1813a5307: cmp r13d, esi
    *(bytes<0>*)<sym> = t778;

    // 0x1813a5327: movups xmmword ptr [rax + rbx], xmm0
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint8_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint128_t*)0x7fff001ff0c0 = 0x0;

    // 0x1813a532b: or ecx, edx
    *(bytes<0>*)<sym> = t779;

    // 0x1813a5331: test r13d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813a533b: add ecx, r12d
    *(bytes<0>*)<sym> = t780;

    // 0x1813a5371: xor r15d, eax
    *(bytes<0>*)<sym> = t781;

    // 0x1813a537f: and r12d, edi
    *(bytes<0>*)<sym> = t782;

    // 0x1813a5382: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t782;

    // 0x1813a5396: cmp r13d, r12d
    *(bytes<0>*)<sym> = t783;

    // 0x1813a53a4: test r13d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813a53b6: movzx eax, dl
    *(bytes<0>*)<sym> = t784;
    *(bytes<0>*)<sym> = t785;

    // 0x1813a54cf: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t786;
    *(uint8_t*)0x7fff001fee46 = t787;
    *(uint8_t*)0x7fff001fee45 = t788;
    *(uint8_t*)0x7fff001fee44 = t789;
    *(uint8_t*)0x7fff001fee43 = t790;
    *(uint8_t*)0x7fff001fee42 = t791;
    *(uint8_t*)0x7fff001fee41 = t792;
    *(uint64_t*)0x7fff001fee40 = v8964;

    // 0x1813a54d7: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t793;
    *(uint8_t*)0x7fff001fee4e = t794;
    *(uint8_t*)0x7fff001fee4d = t795;
    *(uint8_t*)0x7fff001fee4c = t796;
    *(uint8_t*)0x7fff001fee4b = t797;
    *(uint8_t*)0x7fff001fee4a = t798;
    *(uint8_t*)0x7fff001fee49 = t799;
    *(uint64_t*)0x7fff001fee48 = v8977;

    // 0x1813a54e3: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t800;
    *(uint8_t*)0x7fff001fee7e = t801;
    *(uint8_t*)0x7fff001fee7d = t802;
    *(uint8_t*)0x7fff001fee7c = t803;
    *(uint8_t*)0x7fff001fee7b = t804;
    *(uint8_t*)0x7fff001fee7a = t805;
    *(uint8_t*)0x7fff001fee79 = t806;
    *(uint64_t*)0x7fff001fee78 = v8990;

    // 0x1813a54ec: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t807;
    *(uint8_t*)0x7fff001feebe = t808;
    *(uint8_t*)0x7fff001feebd = t809;
    *(uint8_t*)0x7fff001feebc = t810;
    *(uint8_t*)0x7fff001feebb = t811;
    *(uint8_t*)0x7fff001feeba = t812;
    *(uint8_t*)0x7fff001feeb9 = t813;
    *(uint64_t*)0x7fff001feeb8 = v9003;

    // 0x1813a54f8: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t814;
    *(uint8_t*)0x7fff001feec6 = t815;
    *(uint8_t*)0x7fff001feec5 = t816;
    *(uint8_t*)0x7fff001feec4 = t817;
    *(uint8_t*)0x7fff001feec3 = t818;
    *(uint8_t*)0x7fff001feec2 = t819;
    *(uint8_t*)0x7fff001feec1 = t820;
    *(uint64_t*)0x7fff001feec0 = v9016;

    // 0x1813a5504: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t821;
    *(uint8_t*)0x7fff001feee6 = t822;
    *(uint8_t*)0x7fff001feee5 = t823;
    *(uint8_t*)0x7fff001feee4 = t824;
    *(uint8_t*)0x7fff001feee3 = t825;
    *(uint8_t*)0x7fff001feee2 = t826;
    *(uint8_t*)0x7fff001feee1 = t827;
    *(uint64_t*)0x7fff001feee0 = v9029;

    // 0x1813a5513: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t828;
    *(uint8_t*)0x7fff001feefe = t829;
    *(uint8_t*)0x7fff001feefd = t830;
    *(uint8_t*)0x7fff001feefc = t831;
    *(uint8_t*)0x7fff001feefb = t832;
    *(uint8_t*)0x7fff001feefa = t833;
    *(uint8_t*)0x7fff001feef9 = t834;
    *(uint64_t*)0x7fff001feef8 = v9042;

    // 0x1813a551f: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t835;
    *(uint8_t*)0x7fff001fef0e = t836;
    *(uint8_t*)0x7fff001fef0d = t837;
    *(uint8_t*)0x7fff001fef0c = t838;
    *(uint8_t*)0x7fff001fef0b = t839;
    *(uint8_t*)0x7fff001fef0a = t840;
    *(uint8_t*)0x7fff001fef09 = t841;
    *(uint64_t*)0x7fff001fef08 = v9055;

    // 0x1813a552e: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t842;
    *(uint8_t*)0x7fff001fef36 = t843;
    *(uint8_t*)0x7fff001fef35 = t844;
    *(uint8_t*)0x7fff001fef34 = t845;
    *(uint8_t*)0x7fff001fef33 = t846;
    *(uint8_t*)0x7fff001fef32 = t847;
    *(uint8_t*)0x7fff001fef31 = t848;
    *(uint64_t*)0x7fff001fef30 = v9068;

    // 0x1813a553a: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t849;
    *(uint8_t*)0x7fff001fef3e = t850;
    *(uint8_t*)0x7fff001fef3d = t851;
    *(uint8_t*)0x7fff001fef3c = t852;
    *(uint8_t*)0x7fff001fef3b = t853;
    *(uint8_t*)0x7fff001fef3a = t854;
    *(uint8_t*)0x7fff001fef39 = t855;
    *(uint64_t*)0x7fff001fef38 = v9081;

    // 0x1813a559b: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t856;
    *(uint8_t*)0x7fff001fef66 = t857;
    *(uint8_t*)0x7fff001fef65 = t858;
    *(uint8_t*)0x7fff001fef64 = t859;
    *(uint8_t*)0x7fff001fef63 = t860;
    *(uint8_t*)0x7fff001fef62 = t861;
    *(uint8_t*)0x7fff001fef61 = t862;
    *(uint64_t*)0x7fff001fef60 = v9184;

    // 0x1813a55d7: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t863;
    *(uint8_t*)0x7fff001fef7e = t864;
    *(uint8_t*)0x7fff001fef7d = t865;
    *(uint8_t*)0x7fff001fef7c = t866;
    *(uint8_t*)0x7fff001fef7b = t867;
    *(uint8_t*)0x7fff001fef7a = t868;
    *(uint8_t*)0x7fff001fef79 = t869;
    *(uint64_t*)0x7fff001fef78 = v9253;

    // 0x1813a5604: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t870;
    *(uint8_t*)0x7fff001fefb6 = t871;
    *(uint8_t*)0x7fff001fefb5 = t872;
    *(uint8_t*)0x7fff001fefb4 = t873;
    *(uint8_t*)0x7fff001fefb3 = t874;
    *(uint8_t*)0x7fff001fefb2 = t875;
    *(uint8_t*)0x7fff001fefb1 = t876;
    *(uint64_t*)0x7fff001fefb0 = v9316;

    // 0x1813a5628: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t877;
    *(uint8_t*)0x7fff001fefbe = t878;
    *(uint8_t*)0x7fff001fefbd = t879;
    *(uint8_t*)0x7fff001fefbc = t880;
    *(uint8_t*)0x7fff001fefbb = t881;
    *(uint8_t*)0x7fff001fefba = t882;
    *(uint8_t*)0x7fff001fefb9 = t883;
    *(uint64_t*)0x7fff001fefb8 = v9347;

    // 0x1813a5654: mov ecx, dword ptr [rbp - 0xd4]
    *(bytes<0>*)<sym> = t663;

    // 0x1813a5666: mov edi, ecx
    *(bytes<0>*)<sym> = t884;

    // 0x1813a5677: movzx ecx, cl
    *(bytes<0>*)<sym> = t885;
    *(bytes<0>*)<sym> = t886;

    // 0x1813a56c4: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v9532;

    // 0x1813a56cc: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v9524;

    // 0x1813a5730: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9647;

    // 0x1813a576b: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9702;

    // 0x1803a72c5: call 0x1800cc5a1
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x72;
    *(uint64_t*)0x7fff001feff8 = 0x1803a72ca;

    // 0x1800cc5a1: push r15
    *(uint8_t*)0x7fff001feff7 = t887;
    *(uint8_t*)0x7fff001feff6 = t888;
    *(uint8_t*)0x7fff001feff5 = t889;
    *(uint8_t*)0x7fff001feff4 = t890;
    *(uint8_t*)0x7fff001feff3 = t891;
    *(uint8_t*)0x7fff001feff2 = t892;
    *(uint8_t*)0x7fff001feff1 = t893;
    *(uint64_t*)0x7fff001feff0 = v9949;

    // 0x1800cc5a3: push r14
    *(uint8_t*)0x7fff001fefef = t894;
    *(uint8_t*)0x7fff001fefee = t895;
    *(uint8_t*)0x7fff001fefed = t896;
    *(uint8_t*)0x7fff001fefec = t897;
    *(uint8_t*)0x7fff001fefeb = t898;
    *(uint8_t*)0x7fff001fefea = t899;
    *(uint8_t*)0x7fff001fefe9 = t900;
    *(uint64_t*)0x7fff001fefe8 = v9953;

    // 0x1800cc5a5: push r13
    *(uint8_t*)0x7fff001fefe7 = t901;
    *(uint8_t*)0x7fff001fefe6 = t902;
    *(uint8_t*)0x7fff001fefe5 = t903;
    *(uint8_t*)0x7fff001fefe4 = t904;
    *(uint8_t*)0x7fff001fefe3 = t905;
    *(uint8_t*)0x7fff001fefe2 = t906;
    *(uint8_t*)0x7fff001fefe1 = t907;
    *(uint64_t*)0x7fff001fefe0 = v9973;

    // 0x1800cc5a7: push r12
    *(uint8_t*)0x7fff001fefdf = t908;
    *(uint8_t*)0x7fff001fefde = t909;
    *(uint8_t*)0x7fff001fefdd = t910;
    *(uint8_t*)0x7fff001fefdc = t911;
    *(uint8_t*)0x7fff001fefdb = t912;
    *(uint8_t*)0x7fff001fefda = t913;
    *(uint8_t*)0x7fff001fefd9 = t914;
    *(uint64_t*)0x7fff001fefd8 = v9963;

    // 0x1800cc5a9: push rsi
    *(uint8_t*)0x7fff001fefd7 = t915;
    *(uint8_t*)0x7fff001fefd6 = t916;
    *(uint8_t*)0x7fff001fefd5 = t917;
    *(uint8_t*)0x7fff001fefd4 = t918;
    *(uint8_t*)0x7fff001fefd3 = t919;
    *(uint8_t*)0x7fff001fefd2 = t920;
    *(uint8_t*)0x7fff001fefd1 = t921;
    *(uint64_t*)0x7fff001fefd0 = v9969;

    // 0x1800cc5aa: push rdi
    *(uint8_t*)0x7fff001fefcf = t922;
    *(uint8_t*)0x7fff001fefce = t923;
    *(uint8_t*)0x7fff001fefcd = t924;
    *(uint8_t*)0x7fff001fefcc = t925;
    *(uint8_t*)0x7fff001fefcb = t926;
    *(uint8_t*)0x7fff001fefca = t927;
    *(uint8_t*)0x7fff001fefc9 = t928;
    *(uint64_t*)0x7fff001fefc8 = v9927;

    // 0x1800cc5ab: push rbp
    *(uint8_t*)0x7fff001fefc7 = t929;
    *(uint8_t*)0x7fff001fefc6 = t930;
    *(uint8_t*)0x7fff001fefc5 = t931;
    *(uint8_t*)0x7fff001fefc4 = t932;
    *(uint8_t*)0x7fff001fefc3 = t933;
    *(uint8_t*)0x7fff001fefc2 = t934;
    *(uint8_t*)0x7fff001fefc1 = t935;
    *(uint64_t*)0x7fff001fefc0 = v9983;

    // 0x1800cc5ac: push rbx
    *(uint8_t*)0x7fff001fefbf = t936;
    *(uint8_t*)0x7fff001fefbe = t937;
    *(uint8_t*)0x7fff001fefbd = t938;
    *(uint8_t*)0x7fff001fefbc = t939;
    *(uint8_t*)0x7fff001fefbb = t940;
    *(uint8_t*)0x7fff001fefba = t941;
    *(uint8_t*)0x7fff001fefb9 = t942;
    *(uint64_t*)0x7fff001fefb8 = v9961;

    // 0x1800cc5e6: cmp rax, qword ptr [r8 + 8]
    *(bytes<0>*)<sym> = v10162;

    // 0x1800cc5f0: mov qword ptr [rsp + 0x60], r8
    *(uint8_t*)0x7fff001feed7 = t943;
    *(uint8_t*)0x7fff001feed6 = t944;
    *(uint8_t*)0x7fff001feed5 = t945;
    *(uint8_t*)0x7fff001feed4 = t946;
    *(uint8_t*)0x7fff001feed3 = t947;
    *(uint8_t*)0x7fff001feed2 = t948;
    *(uint8_t*)0x7fff001feed1 = t949;
    *(uint64_t*)0x7fff001feed0 = v10111;

    // 0x1800cc649: call r8
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x1;
    *(uint8_t*)0x7fff001fee6b = 0x80;
    *(uint8_t*)0x7fff001fee6a = 0xc;
    *(uint8_t*)0x7fff001fee69 = 0xc6;
    *(uint64_t*)0x7fff001fee68 = 0x1800cc64c;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001fee67 = t887;
    *(uint8_t*)0x7fff001fee66 = t888;
    *(uint8_t*)0x7fff001fee65 = t889;
    *(uint8_t*)0x7fff001fee64 = t890;
    *(uint8_t*)0x7fff001fee63 = t891;
    *(uint8_t*)0x7fff001fee62 = t892;
    *(uint8_t*)0x7fff001fee61 = t893;
    *(uint64_t*)0x7fff001fee60 = v9949;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fee5f = t950;
    *(uint8_t*)0x7fff001fee5e = t951;
    *(uint8_t*)0x7fff001fee5d = t952;
    *(uint8_t*)0x7fff001fee5c = t953;
    *(uint8_t*)0x7fff001fee5b = t954;
    *(uint8_t*)0x7fff001fee5a = t955;
    *(uint8_t*)0x7fff001fee59 = t956;
    *(uint64_t*)0x7fff001fee58 = v10155;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fee57 = t908;
    *(uint8_t*)0x7fff001fee56 = t909;
    *(uint8_t*)0x7fff001fee55 = t910;
    *(uint8_t*)0x7fff001fee54 = t911;
    *(uint8_t*)0x7fff001fee53 = t912;
    *(uint8_t*)0x7fff001fee52 = t913;
    *(uint8_t*)0x7fff001fee51 = t914;
    *(uint64_t*)0x7fff001fee50 = v9963;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fee4f = t957;
    *(uint8_t*)0x7fff001fee4e = t958;
    *(uint8_t*)0x7fff001fee4d = t959;
    *(uint8_t*)0x7fff001fee4c = t960;
    *(uint8_t*)0x7fff001fee4b = t961;
    *(uint8_t*)0x7fff001fee4a = t962;
    *(uint8_t*)0x7fff001fee49 = t963;
    *(uint64_t*)0x7fff001fee48 = v10214;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fee47 = t922;
    *(uint8_t*)0x7fff001fee46 = t923;
    *(uint8_t*)0x7fff001fee45 = t924;
    *(uint8_t*)0x7fff001fee44 = t925;
    *(uint8_t*)0x7fff001fee43 = t926;
    *(uint8_t*)0x7fff001fee42 = t927;
    *(uint8_t*)0x7fff001fee41 = t928;
    *(uint64_t*)0x7fff001fee40 = v9927;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fee3f = t964;
    *(uint8_t*)0x7fff001fee3e = t965;
    *(uint8_t*)0x7fff001fee3d = t966;
    *(uint8_t*)0x7fff001fee3c = t967;
    *(uint8_t*)0x7fff001fee3b = t968;
    *(uint8_t*)0x7fff001fee3a = t969;
    *(uint8_t*)0x7fff001fee39 = t970;
    *(uint64_t*)0x7fff001fee38 = v10109;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x80;
    *(uint8_t*)0x7fff001fee0a = 0x18;
    *(uint8_t*)0x7fff001fee09 = 0x5b;
    *(uint64_t*)0x7fff001fee08 = 0x180185b78;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fee07 = t971;
    *(uint8_t*)0x7fff001fee06 = t972;
    *(uint8_t*)0x7fff001fee05 = t973;
    *(uint8_t*)0x7fff001fee04 = t974;
    *(uint8_t*)0x7fff001fee03 = t975;
    *(uint8_t*)0x7fff001fee02 = t976;
    *(uint8_t*)0x7fff001fee01 = t977;
    *(uint64_t*)0x7fff001fee00 = v10331;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10402;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fedf7 = t978;
    *(uint8_t*)0x7fff001fedf6 = t979;
    *(uint8_t*)0x7fff001fedf5 = t980;
    *(uint8_t*)0x7fff001fedf4 = t981;
    *(uint8_t*)0x7fff001fedf3 = t982;
    *(uint8_t*)0x7fff001fedf2 = t983;
    *(uint8_t*)0x7fff001fedf1 = t984;
    *(uint64_t*)0x7fff001fedf0 = v10333;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t985;
```
