# Devirtualized pseudocode — chain driver_1403d13ec

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d13ec` |
| seed | `0xd7774278cb4305db` |
| insns_emulated | `3811` |
| expected_insns | `1230` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5e29dd821d8cfe28` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1164 |
| raw mem_writes | 6403 |
| stmts after lifting | 2667 |
| constant-only writes before fold | 1194 |
| constant-only writes after fold  | 1194 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 652 |
| CSE duplicate RHS avoided | 113 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.64 |

## Final register state (meta.final_regs)

```
   rax = 0x641101dc2bea8b30
   rcx = 0x8ad99a6bc9d16c62
   rdx = 0x5e29dd821d8ceab0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x5e29dd821d8cfe2a
```

## CSE common sub-expressions

```
    t1 = (v3864 >> 0x25)
    t2 = (v3862 + v3873)
    t3 = (v3875 & v3877)
    t4 = zext<?>(v3894)
    t5 = (v3895 << 0x25)
    t6 = (v3879 - v3921)
    t7 = (v3923 + v3914)
    t8 = zext<?>(v3956)
    t9 = (v4475 - v2805)
   t10 = (v4978 ^ v4974)
   t11 = (v4980 * v4974)
   t12 = (v4991 >> 0x3c)
   t13 = (v5000 >> 0x20)
   t14 = (v5002 >> (zext<64>(extract<7:0>(v4993)) & 0x3f))
   t15 = (v5036 ^ v4723)
   t16 = (v5038 * v4723)
   t17 = (v5049 >> 0x3c)
   t18 = (v5058 >> 0x20)
   t19 = (v5060 >> (zext<64>(extract<7:0>(v5051)) & 0x3f))
   t20 = (v5009 ^ v4987)
   t21 = (v5074 * v4974)
   t22 = (v5067 ^ v5045)
   t23 = (v5085 * v4723)
   t24 = (v5092 ^ v5081)
   t25 = (v5167 ^ v5160)
   t26 = (v5184 ^ v5180)
   t27 = (v5186 * v5180)
   t28 = (v5197 >> 0x3c)
   t29 = (v5206 >> 0x20)
   t30 = (v5208 >> (zext<64>(extract<7:0>(v5199)) & 0x3f))
   t31 = (v5215 ^ v5193)
   t32 = (v5222 * v5180)
   t33 = (v5229 ^ v5081)
   t34 = (v5240 ^ v5233)
   t35 = (v5255 ^ v5253)
   t36 = (v5257 * v5253)
   t37 = (v5268 >> 0x3c)
   t38 = (v5277 >> 0x20)
   t39 = (v5279 >> (zext<64>(extract<7:0>(v5270)) & 0x3f))
   t40 = (v5286 ^ v5264)
   t41 = (v5308 * v5253)
   t42 = (v5315 ^ v5081)
   t43 = (v5326 ^ v5319)
   t44 = (v5242 | v5169)
   t45 = (v5339 | v5328)
   t46 = concat(0x0, ((v5351 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v5357)
   t48 = (v5380 ^ v5378)
   t49 = (v5382 * v5378)
   t50 = (v5393 >> 0x3c)
   t51 = (v5402 >> 0x20)
   t52 = (v5404 >> (zext<64>(extract<7:0>(v5395)) & 0x3f))
   t53 = (v5411 ^ v5389)
   t54 = (v5418 * v5378)
   t55 = (v5425 ^ v5081)
   t56 = (v5455 - v5447)
   t57 = (v5465 + v5457)
   t58 = (v5479 ^ v5475)
   t59 = (v5481 * v5475)
   t60 = (v5492 >> 0x3c)
   t61 = (v5501 >> 0x20)
   t62 = (v5503 >> (zext<64>(extract<7:0>(v5494)) & 0x3f))
   t63 = (v5467 * v5365)
   t64 = (v5517 + v5447)
   t65 = (v5510 ^ v5488)
   t66 = (v5529 * v5475)
   t67 = (v5542 ^ v5540)
   t68 = (v5544 * v5540)
   t69 = (v5555 >> 0x3c)
   t70 = (v5564 >> 0x20)
   t71 = (v5566 >> (zext<64>(extract<7:0>(v5557)) & 0x3f))
   t72 = (v5573 ^ v5551)
   t73 = (v5580 * v5540)
   t74 = (v5602 - v5521)
   t75 = (v5536 ^ v5587)
   t76 = (v5654 ^ v5652)
   t77 = (v5656 * v5652)
   t78 = (v5667 >> 0x3c)
   t79 = (v5676 >> 0x20)
   t80 = (v5678 >> (zext<64>(extract<7:0>(v5669)) & 0x3f))
   t81 = (v5685 ^ v5663)
   t82 = (v5703 * v5652)
   t83 = (v5710 ^ v5587)
   t84 = concat(extract<63:8>(v5182), ((v5729 == 1) ? 0x1 : 0x0))
   t85 = (v5739 ^ v5737)
   t86 = (v5741 * v5737)
   t87 = (v5752 >> 0x3c)
   t88 = (v5761 >> 0x20)
   t89 = (v5763 >> (zext<64>(extract<7:0>(v5754)) & 0x3f))
   t90 = (v5770 ^ v5748)
   t91 = (v5790 * v5737)
   t92 = (v5797 ^ v5587)
   t93 = concat(extract<63:8>(v5365), ((v5816 == 1) ? 0x1 : 0x0))
   t94 = (v5826 ^ v5824)
   t95 = (v5828 * v5824)
   t96 = (v5839 >> 0x3c)
   t97 = (v5848 >> 0x20)
   t98 = (v5850 >> (zext<64>(extract<7:0>(v5841)) & 0x3f))
   t99 = (v5857 ^ v5835)
  t100 = (v5864 * v5824)
  t101 = (v5871 ^ v5587)
  t102 = (v5893 - v5521)
  t103 = (v5895 - v5629)
  t104 = (v5924 * v5926)
  t105 = (v5934 ^ v5932)
  t106 = (v5936 * v5932)
  t107 = (v5947 >> 0x3c)
  t108 = (v5956 >> 0x20)
  t109 = (v5958 >> (zext<64>(extract<7:0>(v5949)) & 0x3f))
  t110 = (v5972 + v5916)
  t111 = (v5965 ^ v5943)
  t112 = (v5982 * v5932)
  t113 = (v5995 ^ v5993)
  t114 = (v5997 * v5993)
  t115 = (v6008 >> 0x3c)
  t116 = (v6017 >> 0x20)
  t117 = (v6019 >> (zext<64>(extract<7:0>(v6010)) & 0x3f))
  t118 = (v6026 ^ v6004)
  t119 = (v6033 * v5993)
  t120 = zext<?>(v6044)
  t121 = concat(extract<63:8>(v6045), (((v5729 == 1) ? 0x1 : 0x0) & ((v5646 == 1) ? 0x1 : 0x0)))
  t122 = concat(extract<63:8>(v6045), ((((v5729 == 1) ? 0x1 : 0x0) & ((v5646 == 1) ? 0x1 : 0x0)) & ((v5816 == 1) ? 0x1 : 0x0)))
  t123 = zext<?>(v6062)
  t124 = zext<?>(v6065)
  t125 = (v5974 * v6066)
  t126 = (v5903 + v6084)
  t127 = (v6101 + v5521)
  t128 = (v6111 - v6103)
  t129 = (v5989 ^ v6040)
  t130 = (v6161 ^ v6159)
  t131 = (v6163 * v6159)
  t132 = (v6174 >> 0x3c)
  t133 = (v6183 >> 0x20)
  t134 = (v6185 >> (zext<64>(extract<7:0>(v6176)) & 0x3f))
  t135 = (v6192 ^ v6170)
  t136 = (v6199 * v6159)
  t137 = (v6206 ^ v6040)
  t138 = concat(extract<63:8>(v5926), ((v6225 == 1) ? 0x1 : 0x0))
  t139 = (v6239 ^ v6237)
  t140 = (v6241 * v6237)
  t141 = (v6252 >> 0x3c)
  t142 = (v6261 >> 0x20)
  t143 = (v6263 >> (zext<64>(extract<7:0>(v6254)) & 0x3f))
  t144 = (v6270 ^ v6248)
  t145 = (v6313 * v6237)
  t146 = (v6320 ^ v6040)
  t147 = concat(extract<63:8>(v6324), ((v6339 == 1) ? 0x1 : 0x0))
  t148 = (v5928 ^ v6347)
  t149 = (v6349 * v6347)
  t150 = (v6360 >> 0x3c)
  t151 = (v6369 >> 0x20)
  t152 = (v6371 >> (zext<64>(extract<7:0>(v6362)) & 0x3f))
  t153 = (v6378 ^ v6356)
  t154 = (v6385 * v6347)
  t155 = (v6392 ^ v6040)
  t156 = (v6414 - v5521)
  t157 = (v6416 - v5629)
  t158 = (v6424 - v6084)
  t159 = (v6448 + v6440)
  t160 = (v6103 + v2792)
  t161 = zext<?>(v6474)
  t162 = concat(extract<63:8>(v6475), (((v6225 == 1) ? 0x1 : 0x0) & ((v6153 == 1) ? 0x1 : 0x0)))
  t163 = concat(extract<63:8>(v6475), ((((v6225 == 1) ? 0x1 : 0x0) & ((v6153 == 1) ? 0x1 : 0x0)) & ((v6339 == 1) ? 0x1 : 0x0)))
  t164 = zext<?>(v6492)
  t165 = zext<?>(v6531)
  t166 = zext<?>(v6534)
  t167 = zext<?>(v6542)
  t168 = zext<?>(v6545)
  t169 = zext<?>(v6553)
  t170 = zext<?>(v6562)
  t171 = zext<?>(v6565)
  t172 = zext<?>(v6573)
  t173 = zext<?>(v6582)
  t174 = zext<?>(v6591)
  t175 = zext<?>(v6600)
  t176 = (v6608 >> 0x19)
  t177 = zext<?>(v6617)
  t178 = zext<?>(v6620)
  t179 = (v6628 >> 0x18)
  t180 = zext<?>(v6637)
  t181 = concat(0x0, (((~(v6654) & ~(v6658)) == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v6670)
  t183 = zext<?>(v6681)
  t184 = zext<?>(v6690)
  t185 = (v6691 << 0x19)
  t186 = (v6601 | v6701)
  t187 = zext<?>(v6715)
  t188 = zext<?>(v6723)
  t189 = (v6731 >> 0x32)
  t190 = (v6740 >> 0x31)
  t191 = zext<?>(v6749)
  t192 = concat(0x0, (((~(v6766) & ~(v6770)) == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v6774)
  t194 = zext<?>(v6783)
  t195 = concat(0x0, ((v6804 == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v6808)
  t197 = zext<?>(v6816)
  t198 = zext<?>(v6824)
  t199 = concat(extract<63:16>(v6733), (extract<15:0>(v6733) + zext<?>(v6835)))
  t200 = zext<?>(v6849)
  t201 = (v6858 & v6708)
  t202 = zext<?>(v6867)
  t203 = (v6868 << 0x32)
  t204 = (v6860 | v6876)
  t205 = (v6892 & v6890)
  t206 = (v6894 + v6894)
  t207 = (v6890 + v6529)
  t208 = (v6909 - v6901)
  t209 = (v6911 & v6921)
  t210 = (v6913 & v6921)
  t211 = (v6975 - v6883)
  t212 = (v6977 * v6957)
  t213 = (v7002 >> 0x25)
  t214 = (v7011 >> 0x24)
  t215 = zext<?>(v7020)
  t216 = concat(0x0, (((~(v7037) & ~(v7041)) == 1) ? 0x1 : 0x0))
  t217 = zext<?>(v7045)
  t218 = zext<?>(v7061)
  t219 = zext<?>(v7070)
  t220 = zext<?>(v7079)
  t221 = (v7080 << 0x25)
  t222 = (v7088 | v6930)
  t223 = (v7095 - v6883)
  t224 = (v7102 - v6985)
  t225 = (v7135 + v6883)
  t226 = (v7151 + v6519)
  t227 = (v7153 + 0xb5042)
  t228 = concat(extract<63:8>(v7161), ((v5174 == 0) ? 0x1 : 0x0))
  t229 = concat(extract<63:8>(v7161), (((v5174 == 0) ? 0x1 : 0x0) | ((v5247 == 0) ? 0x1 : 0x0)))
  t230 = concat(extract<63:8>(v6883), ((v5333 == 0) ? 0x1 : 0x0))
  t231 = concat(extract<63:8>(v6985), 0x0)
  t232 = concat(extract<63:8>(v6883), (((v5333 == 0) ? 0x1 : 0x0) | (((v5174 == 0) ? 0x1 : 0x0) | ((v5247 == 0) ? 0x1 : 0x0))))
  t233 = (v7233 - v7239)
  t234 = (v7249 | v5612)
  t235 = concat(extract<63:8>(v6883), ((((v5333 == 0) ? 0x1 : 0x0) | (((v5174 == 0) ? 0x1 : 0x0) | ((v5247 == 0) ? 0x1 : 0x0))) & 0xa8))
  t236 = zext<?>(v7279)
  t237 = (v7282 | v7251)
  t238 = (v7284 * v7241)
  t239 = (v7235 - v7239)
  t240 = (v7295 - v7291)
  t241 = (v7291 + v7239)
  t242 = (v7342 - v7344)
  t243 = (v7280 | v7363)
  t244 = (v7346 * v7370)
  t245 = (v7377 + v7344)
  t246 = (v6529 - v7400)
  t247 = (v7402 * v7370)
  t248 = (v7410 + v7400)
  t249 = (v7478 * v7486)
  t250 = (v7488 + v7453)
  t251 = (v7492 + v7435)
  t252 = -(v7492)
  t253 = (v7502 * v7363)
  t254 = (v7510 + v7500)
  t255 = zext<?>(v7533)
  t256 = (v7538 | v7536)
  t257 = -(v7540)
  t258 = (v7547 + v7534)
  t259 = (v7555 + 0x7fffffff)
  t260 = (v7534 + v7536)
  t261 = concat(0x0, ((v7588 == 1) ? 0x1 : 0x0))
  t262 = zext<?>(v7604)
  t263 = (v7605 << 0x24)
  t264 = (v7563 & v7620)
  t265 = (v7622 | v7613)
  t266 = (v7636 * v7629)
  t267 = (v7638 - v7400)
  t268 = (v7629 - v7400)
  t269 = (v7654 - v7650)
  t270 = (v7662 * v7486)
  t271 = (v7670 + v7650)
  t272 = (v7674 + v7400)
  t273 = -(v7674)
  t274 = (v7684 * v7363)
  t275 = (v7692 + v7682)
  t276 = (v7732 >> 0x39)
  t277 = (v7741 * v7734)
  t278 = (v7761 - v7757)
  t279 = (v7769 * v7486)
  t280 = (v7777 + v7757)
  t281 = -(v7781)
  t282 = (v7797 * v7363)
  t283 = (v7805 + v7789)
  t284 = (v7830 - v7834)
  t285 = (v7844 + v7836)
  t286 = (v7858 - v7834)
  t287 = (v7860 - v7854)
  t288 = (v7868 * v7486)
  t289 = (v7876 + v7854)
  t290 = (v7888 * v7834)
  t291 = (v7880 + v7834)
  t292 = (v7890 - v7880)
  t293 = -(v7880)
  t294 = (v7904 * v7251)
  t295 = (v7894 + v7912)
  t296 = (v7896 - v7912)
  t297 = (v7959 - v7963)
  t298 = (v7973 + v7965)
  t299 = (v7957 - v7963)
  t300 = (v7992 + v7985)
  t301 = (v8000 - v8008)
  t302 = (v8020 + v8012)
  t303 = (v8022 * v7486)
  t304 = (v8030 + v8008)
  t305 = (v8034 + v7963)
  t306 = -(v8034)
  t307 = (v8044 * v7363)
  t308 = (v8052 + v8042)
  t309 = (v8075 - v7239)
  t310 = zext<?>(v8103)
  t311 = (v8106 * v8104)
  t312 = (v8108 - v8095)
  t313 = (v8104 - v8095)
  t314 = (v8095 + v8120)
  t315 = (v8124 - v8120)
  t316 = (v8079 - v8148)
  t317 = (v8140 * v7486)
  t318 = (v8132 + v8164)
  t319 = (v8156 - v8164)
  t320 = (v8176 * v7363)
  t321 = (v8184 + v8168)
  t322 = (v8207 * v8209)
  t323 = (v8233 & v7400)
  t324 = (v8235 + v8235)
  t325 = (v8250 + v7400)
  t326 = (v8252 - v8242)
  t327 = (v8272 * v8270)
  t328 = (v8278 & v7620)
  t329 = (v8260 & v7620)
  t330 = (v8296 >> 0x24)
  t331 = (v7400 >> 0x23)
  t332 = zext<?>(v8312)
  t333 = zext<?>(v8328)
  t334 = (v8262 & v8280)
  t335 = zext<?>(v8352)
  t336 = zext<?>(v8361)
  t337 = (v8362 << 0x24)
  t338 = (v8370 | v8337)
  t339 = (v8390 * v8377)
  t340 = (v8392 + v8396)
  t341 = (v8396 + v8377)
  t342 = (v8420 * v8209)
  t343 = (v8225 + v8431)
  t344 = (v8412 - v8431)
  t345 = -(v8431)
  t346 = (v8451 + v8427)
  t347 = (v8443 * v8467)
  t348 = (v8435 + v8469)
  t349 = (v8459 - v8469)
  t350 = (v8481 * v7363)
  t351 = (v8489 + v8473)
  t352 = concat(extract<63:8>(v8527), ((v6153 == 1) ? 0x1 : 0x0))
  t353 = concat(extract<63:8>(v8527), (((v6153 == 1) ? 0x1 : 0x0) & ((v6339 == 1) ? 0x1 : 0x0)))
  t354 = concat(extract<63:8>(v8527), ((((v6153 == 1) ? 0x1 : 0x0) & ((v6339 == 1) ? 0x1 : 0x0)) & ((v6225 == 1) ? 0x1 : 0x0)))
  t355 = zext<?>(v8557)
  t356 = concat(extract<63:8>(v7363), ((v5816 == 1) ? 0x1 : 0x0))
  t357 = concat(extract<63:8>(v7363), (((v5816 == 1) ? 0x1 : 0x0) & ((v5646 == 1) ? 0x1 : 0x0)))
  t358 = concat(extract<63:8>(v7363), ((((v5816 == 1) ? 0x1 : 0x0) & ((v5646 == 1) ? 0x1 : 0x0)) & ((v5729 == 1) ? 0x1 : 0x0)))
  t359 = zext<?>(v8604)
  t360 = zext<?>(v8607)
  t361 = zext<?>(v8615)
  t362 = concat(0x0, ((v5174 == 0) ? 0x1 : 0x0))
  t363 = concat(0x0, (((v5174 == 0) ? 0x1 : 0x0) | ((v5333 == 0) ? 0x1 : 0x0)))
  t364 = concat(extract<63:8>(v7363), ((v5247 == 0) ? 0x1 : 0x0))
  t365 = concat(extract<63:8>(v7363), (((v5247 == 0) ? 0x1 : 0x0) | (((v5174 == 0) ? 0x1 : 0x0) | ((v5333 == 0) ? 0x1 : 0x0))))
  t366 = concat(extract<63:8>(v7363), ((((v5247 == 0) ? 0x1 : 0x0) | (((v5174 == 0) ? 0x1 : 0x0) | ((v5333 == 0) ? 0x1 : 0x0))) & 0xa8))
  t367 = zext<?>(v8663)
  t368 = (v8664 | v8623)
  t369 = (v8507 * v8666)
  t370 = extract<127:64>((0xc204f039568a08e0 * zext<?>(v8666)))
  t371 = (v8666 * v8519)
  t372 = (v8689 + v8674)
  t373 = (v8673 + v8503)
  t374 = (v8693 + zext<?>(v8703))
  t375 = (v8741 - v8739)
  t376 = (v8743 * v6957)
  t377 = (v8755 - v8739)
  t378 = (v8739 + v8751)
  t379 = (v8757 - v8751)
  t380 = (v8812 + v5429)
  t381 = (v8828 + v5875)
  t382 = (v8820 * v8467)
  t383 = (v8806 - v8838)
  t384 = (v8830 + v8842)
  t385 = (v8850 * v8858)
  t386 = (v8842 - v8860)
  t387 = (v8866 - v8864)
  t388 = (v8882 + v8874)
  t389 = (v8898 + v8838)
  t390 = (v8906 + v8860)
  t391 = (v8922 + v8914)
  t392 = (v8959 + v6396)
  t393 = (v9024 * v8467)
  t394 = (v9014 - v9032)
  t395 = (v9044 + v9036)
  t396 = (v9036 - v9054)
  t397 = (v9066 + v9058)
  t398 = (v9068 * v8858)
  t399 = (v9058 - v9076)
  t400 = (v9088 + v9080)
  t401 = (v9110 + v9102)
  t402 = (v9132 + v9032)
  t403 = (v9140 + v9054)
  t404 = (v9148 + v9076)
  t405 = (v9180 + v9172)
  t406 = (v9182 + v7161)
  t407 = zext<?>(v9278)
  t408 = (v9339 * v9337)
  t409 = (v9345 >> 0x20)
  t410 = (v9354 >> 0x3c)
  t411 = (v9347 >> (zext<64>(extract<7:0>(v9356)) & 0x3f))
  t412 = (v9363 ^ v9341)
  t413 = (v9370 * v9337)
  t414 = (v9377 ^ v9335)
  t415 = concat(extract<63:8>(v9274), 0x0)
  t416 = (v9392 * v9381)
  t417 = (v9398 ^ v9335)
  t418 = (v9400 ^ v9394)
  t419 = (v9414 * v9381)
  t420 = (v9420 - v9416)
  t421 = extract<63:56>(v2048)
  t422 = extract<55:48>(v2048)
  t423 = extract<47:40>(v2048)
  t424 = extract<39:32>(v2048)
  t425 = extract<31:24>(v2048)
  t426 = extract<23:16>(v2048)
  t427 = extract<15:8>(v2048)
  t428 = extract<63:56>(v2050)
  t429 = extract<55:48>(v2050)
  t430 = extract<47:40>(v2050)
  t431 = extract<39:32>(v2050)
  t432 = extract<31:24>(v2050)
  t433 = extract<23:16>(v2050)
  t434 = extract<15:8>(v2050)
  t435 = extract<63:56>(v2054)
  t436 = extract<55:48>(v2054)
  t437 = extract<47:40>(v2054)
  t438 = extract<39:32>(v2054)
  t439 = extract<31:24>(v2054)
  t440 = extract<23:16>(v2054)
  t441 = extract<15:8>(v2054)
  t442 = extract<63:56>(v2058)
  t443 = extract<55:48>(v2058)
  t444 = extract<47:40>(v2058)
  t445 = extract<39:32>(v2058)
  t446 = extract<31:24>(v2058)
  t447 = extract<23:16>(v2058)
  t448 = extract<15:8>(v2058)
  t449 = extract<63:56>(v2056)
  t450 = extract<55:48>(v2056)
  t451 = extract<47:40>(v2056)
  t452 = extract<39:32>(v2056)
  t453 = extract<31:24>(v2056)
  t454 = extract<23:16>(v2056)
  t455 = extract<15:8>(v2056)
  t456 = extract<63:56>(v2051)
  t457 = extract<55:48>(v2051)
  t458 = extract<47:40>(v2051)
  t459 = extract<39:32>(v2051)
  t460 = extract<31:24>(v2051)
  t461 = extract<23:16>(v2051)
  t462 = extract<15:8>(v2051)
  t463 = extract<63:56>(v2053)
  t464 = extract<55:48>(v2053)
  t465 = extract<47:40>(v2053)
  t466 = extract<39:32>(v2053)
  t467 = extract<31:24>(v2053)
  t468 = extract<23:16>(v2053)
  t469 = extract<15:8>(v2053)
  t470 = extract<63:56>(v2055)
  t471 = extract<55:48>(v2055)
  t472 = extract<47:40>(v2055)
  t473 = extract<39:32>(v2055)
  t474 = extract<31:24>(v2055)
  t475 = extract<23:16>(v2055)
  t476 = extract<15:8>(v2055)
  t477 = extract<63:56>(v2057)
  t478 = extract<55:48>(v2057)
  t479 = extract<47:40>(v2057)
  t480 = extract<39:32>(v2057)
  t481 = extract<31:24>(v2057)
  t482 = extract<23:16>(v2057)
  t483 = extract<15:8>(v2057)
  t484 = extract<63:56>(v2403)
  t485 = extract<55:48>(v2403)
  t486 = extract<47:40>(v2403)
  t487 = extract<39:32>(v2403)
  t488 = extract<31:24>(v2403)
  t489 = extract<23:16>(v2403)
  t490 = extract<15:8>(v2403)
  t491 = extract<63:56>(v2059)
  t492 = extract<55:48>(v2059)
  t493 = extract<47:40>(v2059)
  t494 = extract<39:32>(v2059)
  t495 = extract<31:24>(v2059)
  t496 = extract<23:16>(v2059)
  t497 = extract<15:8>(v2059)
  t498 = extract<63:56>(v2049)
  t499 = extract<55:48>(v2049)
  t500 = extract<47:40>(v2049)
  t501 = extract<39:32>(v2049)
  t502 = extract<31:24>(v2049)
  t503 = extract<23:16>(v2049)
  t504 = extract<15:8>(v2049)
  t505 = extract<63:56>(v2805)
  t506 = extract<55:48>(v2805)
  t507 = extract<47:40>(v2805)
  t508 = extract<39:32>(v2805)
  t509 = extract<31:24>(v2805)
  t510 = extract<23:16>(v2805)
  t511 = extract<15:8>(v2805)
  t512 = extract<63:56>(v2999)
  t513 = extract<55:48>(v2999)
  t514 = extract<47:40>(v2999)
  t515 = extract<39:32>(v2999)
  t516 = extract<31:24>(v2999)
  t517 = extract<23:16>(v2999)
  t518 = extract<15:8>(v2999)
  t519 = extract<63:56>(v3025)
  t520 = extract<55:48>(v3025)
  t521 = extract<47:40>(v3025)
  t522 = extract<39:32>(v3025)
  t523 = extract<31:24>(v3025)
  t524 = extract<23:16>(v3025)
  t525 = extract<15:8>(v3025)
  t526 = extract<63:56>(v3038)
  t527 = extract<55:48>(v3038)
  t528 = extract<47:40>(v3038)
  t529 = extract<39:32>(v3038)
  t530 = extract<31:24>(v3038)
  t531 = extract<23:16>(v3038)
  t532 = extract<15:8>(v3038)
  t533 = extract<63:56>(v3064)
  t534 = extract<55:48>(v3064)
  t535 = extract<47:40>(v3064)
  t536 = extract<39:32>(v3064)
  t537 = extract<31:24>(v3064)
  t538 = extract<23:16>(v3064)
  t539 = extract<15:8>(v3064)
  t540 = extract<63:56>(v3092)
  t541 = extract<55:48>(v3092)
  t542 = extract<47:40>(v3092)
  t543 = extract<39:32>(v3092)
  t544 = extract<31:24>(v3092)
  t545 = extract<23:16>(v3092)
  t546 = extract<15:8>(v3092)
  t547 = extract<63:56>(v3105)
  t548 = extract<55:48>(v3105)
  t549 = extract<47:40>(v3105)
  t550 = extract<39:32>(v3105)
  t551 = extract<31:24>(v3105)
  t552 = extract<23:16>(v3105)
  t553 = extract<15:8>(v3105)
  t554 = extract<63:56>(v3118)
  t555 = extract<55:48>(v3118)
  t556 = extract<47:40>(v3118)
  t557 = extract<39:32>(v3118)
  t558 = extract<31:24>(v3118)
  t559 = extract<23:16>(v3118)
  t560 = extract<15:8>(v3118)
  t561 = extract<63:56>(v3131)
  t562 = extract<55:48>(v3131)
  t563 = extract<47:40>(v3131)
  t564 = extract<39:32>(v3131)
  t565 = extract<31:24>(v3131)
  t566 = extract<23:16>(v3131)
  t567 = extract<15:8>(v3131)
  t568 = extract<63:56>(v3170)
  t569 = extract<55:48>(v3170)
  t570 = extract<47:40>(v3170)
  t571 = extract<39:32>(v3170)
  t572 = extract<31:24>(v3170)
  t573 = extract<23:16>(v3170)
  t574 = extract<15:8>(v3170)
  t575 = extract<63:56>(v3090)
  t576 = extract<55:48>(v3090)
  t577 = extract<47:40>(v3090)
  t578 = extract<39:32>(v3090)
  t579 = extract<31:24>(v3090)
  t580 = extract<23:16>(v3090)
  t581 = extract<15:8>(v3090)
  t582 = extract<63:56>(v3574)
  t583 = extract<55:48>(v3574)
  t584 = extract<47:40>(v3574)
  t585 = extract<39:32>(v3574)
  t586 = extract<31:24>(v3574)
  t587 = extract<23:16>(v3574)
  t588 = extract<15:8>(v3574)
  t589 = extract<63:56>(v3760)
  t590 = extract<55:48>(v3760)
  t591 = extract<47:40>(v3760)
  t592 = extract<39:32>(v3760)
  t593 = extract<31:24>(v3760)
  t594 = extract<23:16>(v3760)
  t595 = extract<15:8>(v3760)
  t596 = (v3879 - v3873)
  t597 = (extract<31:0>(v3866) + zext<?>(v3888))
  t598 = (extract<31:0>(v3324) * 0x7b09)
  t599 = extract<15:8>(v3956)
  t600 = extract<15:0>(v3956)
  t601 = extract<63:56>(v4485)
  t602 = extract<55:48>(v4485)
  t603 = extract<47:40>(v4485)
  t604 = extract<39:32>(v4485)
  t605 = extract<31:24>(v4485)
  t606 = extract<23:16>(v4485)
  t607 = extract<15:8>(v4485)
  t608 = ((v5174 == 0) ? 0x1 : 0x0)
  t609 = ((v5247 == 0) ? 0x1 : 0x0)
  t610 = (extract<31:0>(v5355) & 0x1)
  t611 = extract<63:56>(v5358)
  t612 = extract<55:48>(v5358)
  t613 = extract<47:40>(v5358)
  t614 = extract<39:32>(v5358)
  t615 = extract<31:24>(v5357)
  t616 = extract<23:16>(v5357)
  t617 = extract<15:8>(v5357)
  t618 = extract<63:56>(v5429)
  t619 = extract<55:48>(v5429)
  t620 = extract<47:40>(v5429)
  t621 = extract<39:32>(v5429)
  t622 = extract<31:24>(v5429)
  t623 = extract<23:16>(v5429)
  t624 = extract<15:8>(v5429)
  t625 = (v5631 - v5638)
  t626 = (v5714 - v5721)
  t627 = ((v5729 == 1) ? 0x1 : 0x0)
  t628 = (v5801 - v5808)
  t629 = ((v5816 == 1) ? 0x1 : 0x0)
  t630 = extract<63:56>(v5875)
  t631 = extract<55:48>(v5875)
  t632 = extract<47:40>(v5875)
  t633 = extract<39:32>(v5875)
  t634 = extract<31:24>(v5875)
  t635 = extract<23:16>(v5875)
  t636 = extract<15:8>(v5875)
  t637 = extract<63:56>(v5629)
  t638 = extract<55:48>(v5629)
  t639 = extract<47:40>(v5629)
  t640 = extract<39:32>(v5629)
  t641 = extract<31:24>(v5629)
  t642 = extract<23:16>(v5629)
  t643 = extract<15:8>(v5629)
  t644 = extract<31:0>(v5731)
  t645 = ((((v5729 == 1) ? 0x1 : 0x0) & ((v5646 == 1) ? 0x1 : 0x0)) & ((v5816 == 1) ? 0x1 : 0x0))
  t646 = zext<?>(v6061)
  t647 = (v6062 & 0x1)
  t648 = extract<63:56>(v6066)
  t649 = extract<55:48>(v6066)
  t650 = extract<47:40>(v6066)
  t651 = extract<39:32>(v6066)
  t652 = extract<31:24>(v6065)
  t653 = extract<23:16>(v6065)
  t654 = extract<15:8>(v6065)
  t655 = (v6138 - v6145)
  t656 = (v6210 - v6217)
  t657 = (v6324 - v6331)
  t658 = ((v6339 == 1) ? 0x1 : 0x0)
  t659 = extract<63:56>(v6396)
  t660 = extract<55:48>(v6396)
  t661 = extract<47:40>(v6396)
  t662 = extract<39:32>(v6396)
  t663 = extract<31:24>(v6396)
  t664 = extract<23:16>(v6396)
  t665 = extract<15:8>(v6396)
  t666 = extract<31:0>(v6231)
  t667 = ((((v6225 == 1) ? 0x1 : 0x0) & ((v6153 == 1) ? 0x1 : 0x0)) & ((v6339 == 1) ? 0x1 : 0x0))
  t668 = zext<?>(v6491)
  t669 = extract<31:0>(v6529)
  t670 = (v6531 & 0x1ffffff)
  t671 = (v6542 & 0x8aac3)
  t672 = (v6545 + v6545)
  t673 = extract<31:0>((0x108aac3 + v6529))
  t674 = (v6562 & 0x1ffffff)
  t675 = -(v6553)
  t676 = (v6573 + extract<31:0>(v6529))
  t677 = (v6582 + 0x108aac3)
  t678 = (v6591 & 0x1ffffff)
  t679 = extract<31:0>(v6610)
  t680 = (v6617 & 0x1ffffff)
  t681 = (extract<31:0>(v6630) & 0x9ad4fd)
  t682 = (v6600 - v6565)
  t683 = (v6565 - v6534)
  t684 = ((extract<31:0>(v6610) + 0x14d6a7e) + zext<?>(v6664))
  t685 = (v6670 - v6637)
  t686 = (v6681 - extract<31:0>(v6660))
  t687 = (v6690 & 0x1ffffff)
  t688 = (v6670 & 0x1ffffff)
  t689 = (extract<31:0>(v6742) & 0x2a2d)
  t690 = (v6715 - v6723)
  t691 = (v6637 + extract<31:0>(v6660))
  t692 = -(v6774)
  t693 = (v6783 & 0x1ffffff)
  t694 = (extract<31:0>(v6806) & extract<31:0>(v6660))
  t695 = (v6808 | extract<31:0>(v6772))
  t696 = (v6816 + v6749)
  t697 = (v6723 - v6620)
  t698 = (extract<31:0>(v6841) - v6824)
  t699 = (v6849 + 0x3516)
  t700 = extract<63:56>(v6957)
  t701 = extract<55:48>(v6957)
  t702 = extract<47:40>(v6957)
  t703 = extract<39:32>(v6957)
  t704 = (extract<31:0>(v7013) & 0x732a42)
  t705 = (v6930 - v6923)
  t706 = (extract<31:0>(v7043) | v7020)
  t707 = (v6923 - v6890)
  t708 = (extract<31:0>(v7004) + zext<?>(v7055))
  t709 = (v7061 - v7045)
  t710 = (v7070 + 0x4399521)
  t711 = extract<63:56>(v7161)
  t712 = extract<55:48>(v7161)
  t713 = extract<47:40>(v7161)
  t714 = extract<39:32>(v7161)
  t715 = extract<31:24>(v7161)
  t716 = extract<23:16>(v7161)
  t717 = extract<15:8>(v7161)
  t718 = extract<63:56>(v7143)
  t719 = extract<55:48>(v7143)
  t720 = extract<47:40>(v7143)
  t721 = extract<39:32>(v7143)
  t722 = extract<31:24>(v7143)
  t723 = extract<23:16>(v7143)
  t724 = extract<15:8>(v7143)
  t725 = ((((v5333 == 0) ? 0x1 : 0x0) | (((v5174 == 0) ? 0x1 : 0x0) | ((v5247 == 0) ? 0x1 : 0x0))) & 0xa8)
  t726 = zext<?>(v7278)
  t727 = extract<63:56>(v7323)
  t728 = extract<55:48>(v7323)
  t729 = extract<47:40>(v7323)
  t730 = extract<39:32>(v7323)
  t731 = extract<31:24>(v7323)
  t732 = extract<23:16>(v7323)
  t733 = extract<15:8>(v7323)
  t734 = extract<63:56>(v7381)
  t735 = extract<55:48>(v7381)
  t736 = extract<47:40>(v7381)
  t737 = extract<39:32>(v7381)
  t738 = extract<31:24>(v7381)
  t739 = extract<23:16>(v7381)
  t740 = extract<15:8>(v7381)
  t741 = extract<63:56>(v7414)
  t742 = extract<55:48>(v7414)
  t743 = extract<47:40>(v7414)
  t744 = extract<39:32>(v7414)
  t745 = extract<31:24>(v7414)
  t746 = extract<23:16>(v7414)
  t747 = extract<15:8>(v7414)
  t748 = extract<63:56>(v7514)
  t749 = extract<55:48>(v7514)
  t750 = extract<47:40>(v7514)
  t751 = extract<39:32>(v7514)
  t752 = extract<31:24>(v7514)
  t753 = extract<23:16>(v7514)
  t754 = extract<15:8>(v7514)
  t755 = extract<31:0>(v7239)
  t756 = (v7571 - v7536)
  t757 = (v7571 - v7563)
  t758 = (extract<31:0>(v7594) - zext<?>(v7598))
  t759 = extract<63:56>(v7696)
  t760 = extract<55:48>(v7696)
  t761 = extract<47:40>(v7696)
  t762 = extract<39:32>(v7696)
  t763 = extract<31:24>(v7696)
  t764 = extract<23:16>(v7696)
  t765 = extract<15:8>(v7696)
  t766 = extract<63:56>(v7809)
  t767 = extract<55:48>(v7809)
  t768 = extract<47:40>(v7809)
  t769 = extract<39:32>(v7809)
  t770 = extract<31:24>(v7809)
  t771 = extract<23:16>(v7809)
  t772 = extract<15:8>(v7809)
  t773 = extract<63:56>(v7936)
  t774 = extract<55:48>(v7936)
  t775 = extract<47:40>(v7936)
  t776 = extract<39:32>(v7936)
  t777 = extract<31:24>(v7936)
  t778 = extract<23:16>(v7936)
  t779 = extract<15:8>(v7936)
  t780 = extract<63:56>(v8056)
  t781 = extract<55:48>(v8056)
  t782 = extract<47:40>(v8056)
  t783 = extract<39:32>(v8056)
  t784 = extract<31:24>(v8056)
  t785 = extract<23:16>(v8056)
  t786 = extract<15:8>(v8056)
  t787 = extract<31:0>(v3170)
  t788 = extract<63:56>(v8188)
  t789 = extract<55:48>(v8188)
  t790 = extract<47:40>(v8188)
  t791 = extract<39:32>(v8188)
  t792 = extract<31:24>(v8188)
  t793 = extract<23:16>(v8188)
  t794 = extract<15:8>(v8188)
  t795 = (extract<31:0>(v8305) & 0x3056941)
  t796 = (v8289 - v8282)
  t797 = (extract<31:0>(v8298) + zext<?>(v8322))
  t798 = (v8289 - v8337)
  t799 = (v8328 - (v8312 + zext<?>(v8346)))
  t800 = (v8352 + 0x982b4a0)
  t801 = extract<63:56>(v8527)
  t802 = extract<55:48>(v8527)
  t803 = extract<47:40>(v8527)
  t804 = extract<39:32>(v8527)
  t805 = extract<31:24>(v8527)
  t806 = extract<23:16>(v8527)
  t807 = extract<15:8>(v8527)
  t808 = ((((v6153 == 1) ? 0x1 : 0x0) & ((v6339 == 1) ? 0x1 : 0x0)) & ((v6225 == 1) ? 0x1 : 0x0))
  t809 = zext<?>(v8556)
  t810 = ((((v5816 == 1) ? 0x1 : 0x0) & ((v5646 == 1) ? 0x1 : 0x0)) & ((v5729 == 1) ? 0x1 : 0x0))
  t811 = zext<?>(v8603)
  t812 = (v8604 & 0x1)
  t813 = (v8607 | 0x1)
  t814 = ((((v5247 == 0) ? 0x1 : 0x0) | (((v5174 == 0) ? 0x1 : 0x0) | ((v5333 == 0) ? 0x1 : 0x0))) & 0xa8)
  t815 = zext<?>(v8662)
  t816 = extract<63:56>(v8493)
  t817 = extract<55:48>(v8493)
  t818 = extract<47:40>(v8493)
  t819 = extract<39:32>(v8493)
  t820 = extract<31:24>(v8493)
  t821 = extract<23:16>(v8493)
  t822 = extract<15:8>(v8493)
  t823 = extract<63:56>(v8701)
  t824 = extract<55:48>(v8701)
  t825 = extract<47:40>(v8701)
  t826 = extract<39:32>(v8701)
  t827 = extract<31:24>(v8701)
  t828 = extract<23:16>(v8701)
  t829 = extract<15:8>(v8701)
  t830 = extract<63:56>(v8709)
  t831 = extract<55:48>(v8709)
  t832 = extract<47:40>(v8709)
  t833 = extract<39:32>(v8709)
  t834 = extract<31:24>(v8709)
  t835 = extract<23:16>(v8709)
  t836 = extract<15:8>(v8709)
  t837 = extract<63:56>(v8785)
  t838 = extract<55:48>(v8785)
  t839 = extract<47:40>(v8785)
  t840 = extract<39:32>(v8785)
  t841 = extract<31:24>(v8785)
  t842 = extract<23:16>(v8785)
  t843 = extract<15:8>(v8785)
  t844 = extract<63:56>(v8938)
  t845 = extract<55:48>(v8938)
  t846 = extract<47:40>(v8938)
  t847 = extract<39:32>(v8938)
  t848 = extract<31:24>(v8938)
  t849 = extract<23:16>(v8938)
  t850 = extract<15:8>(v8938)
  t851 = extract<63:56>(v8967)
  t852 = extract<55:48>(v8967)
  t853 = extract<47:40>(v8967)
  t854 = extract<39:32>(v8967)
  t855 = extract<31:24>(v8967)
  t856 = extract<23:16>(v8967)
  t857 = extract<15:8>(v8967)
  t858 = concat(v8729, v8730, v8731, v8732, v8733, v8734, v8735, v8736, v8718, v8719, v8720, v8721, v8722, v8723, v8724, v8725)
  t859 = extract<63:56>(v9244)
  t860 = extract<55:48>(v9244)
  t861 = extract<47:40>(v9244)
  t862 = extract<39:32>(v9244)
  t863 = extract<31:24>(v9244)
  t864 = extract<23:16>(v9244)
  t865 = extract<15:8>(v9244)
  t866 = extract<63:56>(v9274)
  t867 = extract<55:48>(v9274)
  t868 = extract<47:40>(v9274)
  t869 = extract<39:32>(v9274)
  t870 = extract<31:24>(v9274)
  t871 = extract<23:16>(v9274)
  t872 = extract<15:8>(v9274)
  t873 = extract<7:0>(v9416)
  t874 = (0x2 * extract<7:0>(v9416))
  t875 = (0x3 * extract<7:0>(v9416))
  t876 = (0x4 * extract<7:0>(v9416))
  t877 = (0x5 * extract<7:0>(v9416))
  t878 = (0x6 * extract<7:0>(v9416))
  t879 = (0x7 * extract<7:0>(v9416))
  t880 = (0x8 * extract<7:0>(v9416))
  t881 = (0x9 * extract<7:0>(v9416))
  t882 = (0xa * extract<7:0>(v9416))
  t883 = (0xb * extract<7:0>(v9416))
  t884 = (0xc * extract<7:0>(v9416))
  t885 = (0xd * extract<7:0>(v9416))
  t886 = (0xe * extract<7:0>(v9416))
  t887 = (0xf * extract<7:0>(v9416))
  t888 = (0x10 * extract<7:0>(v9416))
  t889 = (0x11 * extract<7:0>(v9416))
  t890 = (0x12 * extract<7:0>(v9416))
  t891 = (0x13 * extract<7:0>(v9416))
  t892 = (0x14 * extract<7:0>(v9416))
  t893 = (0x15 * extract<7:0>(v9416))
  t894 = (0x16 * extract<7:0>(v9416))
  t895 = (0x17 * extract<7:0>(v9416))
  t896 = (0x18 * extract<7:0>(v9416))
  t897 = (0x19 * extract<7:0>(v9416))
  t898 = (0x1a * extract<7:0>(v9416))
  t899 = (0x1b * extract<7:0>(v9416))
  t900 = (0x1c * extract<7:0>(v9416))
  t901 = (0x1d * extract<7:0>(v9416))
  t902 = (0x1e * extract<7:0>(v9416))
  t903 = (0x1f * extract<7:0>(v9416))
  t904 = (0x20 * extract<7:0>(v9416))
  t905 = (0x21 * extract<7:0>(v9416))
  t906 = (0x22 * extract<7:0>(v9416))
  t907 = (0x23 * extract<7:0>(v9416))
  t908 = (0x24 * extract<7:0>(v9416))
  t909 = (0x25 * extract<7:0>(v9416))
  t910 = (0x26 * extract<7:0>(v9416))
  t911 = (0x27 * extract<7:0>(v9416))
  t912 = (0x28 * extract<7:0>(v9416))
  t913 = (0x29 * extract<7:0>(v9416))
  t914 = (0x2a * extract<7:0>(v9416))
  t915 = (0x2b * extract<7:0>(v9416))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d07cda: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1409bf5cd: mov rbp, rsp
    rbp = v2770;

    // 0x1409bf5d7: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1409bf5e2: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1409bf5eb: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x1409bf5f3: mov r8, r12
    r8 = v2673;

    // 0x1409bf5f6: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1409bf632: mov r10, rsi
    r10 = v2864;

    // 0x1409bf66d: mov rax, r15
    rax = v2927;

    // 0x1409bf688: imul rsi, rax
    rsi = v2947;

    // 0x1409bf68c: mov r13, rax
    r13 = v2964;

    // 0x1409bf69c: mov rax, qword ptr [r8 + 0x30]
    rax = v2050;

    // 0x1409bf6b2: mov rdi, qword ptr [r8 + 0x50]
    rdi = v2054;

    // 0x1409bf6bd: mov r10, qword ptr [r8 + 0x88]
    r10 = v2058;

    // 0x1409bf6cb: mov rax, qword ptr [r8 + 0xc0]
    rax = v2390;

    // 0x1409bf6d9: mov rax, qword ptr [r8 + 0xe8]
    rax = v2051;

    // 0x1409bf6e7: mov rax, qword ptr [r8 + 0xf0]
    rax = v2406;

    // 0x1409bf6f5: mov rbx, qword ptr [r8 + 0xf8]
    rbx = v2053;

    // 0x1409bf6fc: mov rcx, qword ptr [r8 + 0x100]
    rcx = v2055;

    // 0x1409bf70a: mov rax, qword ptr [r8 + 0x120]
    rax = v2057;

    // 0x1409bf715: mov r14, qword ptr [r8 + 0x150]
    r14 = v2403;

    // 0x1409bf723: mov rax, qword ptr [r8 + 0x158]
    rax = v2059;

    // 0x1409bf74d: mov rsi, qword ptr [r8 + 0x170]
    rsi = v2049;

    // 0x1409bf776: mov rsi, r15
    rsi = v2927;

    // 0x1409bf789: imul r8, r13
    r8 = v3217;

    // 0x1409bf7ae: mov rsi, r15
    rsi = v2927;

    // 0x1409bf7c1: imul r8, r13
    r8 = v3279;

    // 0x1409bf7c5: mov rcx, r13
    rcx = v2970;

    // 0x1409bf7cb: mov r13, r11
    r13 = v2818;

    // 0x1409bf7df: mov r11, rbx
    r11 = v3090;

    // 0x1409bf7f6: mov rsi, r15
    rsi = v2927;

    // 0x1409bf809: imul r8, rcx
    r8 = v3358;

    // 0x1409bf82e: mov rsi, r15
    rsi = v2927;

    // 0x1409bf841: imul r8, rcx
    r8 = v3420;

    // 0x1409bf866: mov rsi, r15
    rsi = v2927;

    // 0x1409bf879: imul r8, rcx
    r8 = v3482;

    // 0x1409bf89e: mov rsi, r15
    rsi = v2927;

    // 0x1409bf8b1: imul r8, rcx
    r8 = v3544;

    // 0x1409bf8c5: mov rax, qword ptr [rbp - 0x38]
    rax = v3105;

    // 0x1409bf8da: mov rdx, r15
    rdx = v2927;

    // 0x1409bf8ed: imul rsi, rcx
    rsi = v3608;

    // 0x1409bf933: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2896;

    // 0x1409bf937: imul rsi, rdi
    rsi = v3688;

    // 0x1409bf93b: mov rdx, r15
    rdx = v2927;

    // 0x1409bf957: imul r8, qword ptr [rbp - 0x70]
    r8 = v3722;

    // 0x1409bf969: mov rax, qword ptr [rdx + rax]
    rax = v3118;

    // 0x1409bf981: mov rax, r15
    rax = v2927;

    // 0x1409bf9ae: imul rsi, rcx
    rsi = v3794;

    // 0x1409bf9d6: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3025;

    // 0x1409bf9dd: mov r9, r14
    r9 = v3862;

    // 0x1409bf9e0: shr r9, 0x25
    r9 = t1;

    // 0x1409bf9e9: lea rbx, [r14 + rcx]
    rbx = t2;

    // 0x1409bf9f7: and rbx, r14
    rbx = t3;

    // 0x1409bf9fd: adc r9d, 0
    r9 = t4;

    // 0x1409bfa05: shl r9, 0x25
    r9 = t5;

    // 0x1409bfa10: sub rbx, r14
    rbx = t6;

    // 0x1409bfa13: add rbx, r9
    rbx = t7;

    // 0x1409bfa1a: mov rcx, r10
    rcx = v3860;

    // 0x1409bfa21: imul esi, r11d, 0x7b09
    rsi = t8;

    // 0x1409bfa3a: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3051;

    // 0x1409bfa41: mov r8, r11
    r8 = v3975;

    // 0x1409bfa57: imul rsi, rdi
    rsi = v3997;

    // 0x1409bfa68: mov r9, r13
    r9 = v3301;

    // 0x1409bfa97: mov r9, qword ptr [rbp - 0x70]
    r9 = v2864;

    // 0x1409bfa9b: imul r10, r9
    r10 = v4046;

    // 0x1409bfaba: mov rsi, r11
    rsi = v3975;

    // 0x1409bfaf3: imul r11, r9
    r11 = v4178;

    // 0x1409bfb0e: add r11, rdx
    r11 = v4233;

    // 0x1409bfb1e: mov rax, r15
    rax = v2927;

    // 0x1409bfb31: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3291;

    // 0x1409bfb35: imul rdx, rsi
    rdx = v4274;

    // 0x1409bfb50: mov rax, r15
    rax = v2927;

    // 0x1409bfb63: imul rdx, rsi
    rdx = v4336;

    // 0x1409bfb7e: mov rax, r15
    rax = v2927;

    // 0x1409bfb91: mov rax, rsi
    rax = v4282;

    // 0x1409bfb94: imul rdx, rsi
    rdx = v4396;

    // 0x1409bfbc6: mov rcx, r14
    rcx = v3921;

    // 0x1409bfbc9: sub rcx, qword ptr [rbp - 0x20]
    rcx = t9;

    // 0x1409bfbcd: imul rcx, rax
    rcx = v4477;

    // 0x1409bfbd5: imul rsi, rax
    rsi = v4467;

    // 0x1409bfbea: mov rax, qword ptr [rbp - 0xc0]
    rax = v3012;

    // 0x1409bfbf1: mov rdi, rax
    rdi = v4517;

    // 0x1409bfbfb: mov rcx, rdi
    rcx = v4528;

    // 0x1409bfc02: mov r9, rdi
    r9 = v4528;

    // 0x1409bfc34: mov rdi, rax
    rdi = v4517;

    // 0x1409bfc3e: mov rcx, rdi
    rcx = v4608;

    // 0x1409bfc45: mov rsi, rdi
    rsi = v4608;

    // 0x1409bfc63: mov r10, rax
    r10 = v4517;

    // 0x1409bfc6d: mov rcx, r10
    rcx = v4666;

    // 0x1409bfc74: mov rdx, r10
    rdx = v4666;

    // 0x1409bfc9f: mov rsi, rax
    rsi = v4517;

    // 0x1409bfca9: mov rcx, rsi
    rcx = v4734;

    // 0x1409bfcb0: mov r8, rsi
    r8 = v4734;

    // 0x1409bfcde: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4122;

    // 0x1409bfd3b: mov rcx, rax
    rcx = v4906;

    // 0x1409bfd42: mov rsi, rax
    rsi = v4906;

    // 0x1409bfd68: mov r9, rcx
    r9 = v4970;

    // 0x1409bfd75: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3064;

    // 0x1409bfd7c: mov rdx, r10
    rdx = v4976;

    // 0x1409bfd7f: xor rdx, rax
    rdx = t10;

    // 0x1409bfd82: imul rdx, rax
    rdx = t11;

    // 0x1409bfd86: mov rcx, rdx
    rcx = v4987;

    // 0x1409bfd89: shr rcx, 0x3c
    rcx = t12;

    // 0x1409bfd8d: mov rsi, rdx
    rsi = v4987;

    // 0x1409bfd90: shr rsi, 0x20
    rsi = t13;

    // 0x1409bfd94: shr rsi, cl
    rsi = t14;

    // 0x1409bfd9a: mov r13, r9
    r13 = v5016;

    // 0x1409bfda4: mov r8, r10
    r8 = v4976;

    // 0x1409bfda7: xor r8, r14
    r8 = t15;

    // 0x1409bfdaa: imul r8, r14
    r8 = t16;

    // 0x1409bfdae: mov rcx, r8
    rcx = v5045;

    // 0x1409bfdb1: shr rcx, 0x3c
    rcx = t17;

    // 0x1409bfdb5: mov r9, r8
    r9 = v5045;

    // 0x1409bfdb8: shr r9, 0x20
    r9 = t18;

    // 0x1409bfdbc: shr r9, cl
    r9 = t19;

    // 0x1409bfdbf: xor rsi, rdx
    rsi = t20;

    // 0x1409bfdc2: imul rsi, rax
    rsi = t21;

    // 0x1409bfdc6: xor r9, r8
    r9 = t22;

    // 0x1409bfdc9: imul r9, r14
    r9 = t23;

    // 0x1409bfde0: mov r13, qword ptr [rbp - 0x30]
    r13 = v2896;

    // 0x1409bfdf8: sub r8, rbx
    r8 = v5146;

    // 0x1409bfdfb: imul r8, rax
    r8 = v5148;

    // 0x1409bfdff: xor r9, rsi
    r9 = t24;

    // 0x1409bfe0c: xor rdi, r9
    rdi = t25;

    // 0x1409bfe1d: mov r12, r10
    r12 = v4976;

    // 0x1409bfe20: mov r9, r10
    r9 = v4976;

    // 0x1409bfe23: xor r9, rax
    r9 = t26;

    // 0x1409bfe26: imul r9, rax
    r9 = t27;

    // 0x1409bfe2a: mov rcx, r9
    rcx = v5193;

    // 0x1409bfe2d: shr rcx, 0x3c
    rcx = t28;

    // 0x1409bfe31: mov r10, r9
    r10 = v5193;

    // 0x1409bfe34: shr r10, 0x20
    r10 = t29;

    // 0x1409bfe38: shr r10, cl
    r10 = t30;

    // 0x1409bfe3b: xor r10, r9
    r10 = t31;

    // 0x1409bfe3e: imul r10, rax
    r10 = t32;

    // 0x1409bfe42: xor r10, rsi
    r10 = t33;

    // 0x1409bfe4f: xor rdx, r10
    rdx = t34;

    // 0x1409bfe60: mov rax, r12
    rax = v5182;

    // 0x1409bfe63: xor rax, r9
    rax = t35;

    // 0x1409bfe66: imul rax, r9
    rax = t36;

    // 0x1409bfe6a: mov rcx, rax
    rcx = v5264;

    // 0x1409bfe6d: shr rcx, 0x3c
    rcx = t37;

    // 0x1409bfe71: mov r10, rax
    r10 = v5264;

    // 0x1409bfe74: shr r10, 0x20
    r10 = t38;

    // 0x1409bfe78: shr r10, cl
    r10 = t39;

    // 0x1409bfe7b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4093;

    // 0x1409bfe7f: mov r14, qword ptr [rbp - 0x18]
    r14 = v4801;

    // 0x1409bfe87: xor r10, rax
    r10 = t40;

    // 0x1409bfe8a: imul r10, r9
    r10 = t41;

    // 0x1409bfe8e: xor r10, rsi
    r10 = t42;

    // 0x1409bfe9b: xor rax, r10
    rax = t43;

    // 0x1409bfea2: or rdx, rdi
    rdx = t44;

    // 0x1409bfea5: or rdx, rax
    rdx = t45;

    // 0x1409bfead: sete al
    rax = t46;

    // 0x1409bfeb0: and eax, r13d
    rax = t47;

    // 0x1409bfeb3: mov r10, rax
    r10 = v5358;

    // 0x1409bfec7: mov rdx, r12
    rdx = v5182;

    // 0x1409bfeca: xor rdx, rax
    rdx = t48;

    // 0x1409bfecd: imul rdx, rax
    rdx = t49;

    // 0x1409bfed1: mov rcx, rdx
    rcx = v5389;

    // 0x1409bfed4: shr rcx, 0x3c
    rcx = t50;

    // 0x1409bfed8: mov rdi, rdx
    rdi = v5389;

    // 0x1409bfedb: shr rdi, 0x20
    rdi = t51;

    // 0x1409bfedf: shr rdi, cl
    rdi = t52;

    // 0x1409bfee2: xor rdi, rdx
    rdi = t53;

    // 0x1409bfee5: imul rdi, rax
    rdi = t54;

    // 0x1409bfee9: xor rdi, rsi
    rdi = t55;

    // 0x1409bfef3: add r8, rbx
    r8 = v5156;

    // 0x1409bfef6: mov rax, rdi
    rax = v5429;

    // 0x1409bfef9: sub rax, r8
    rax = t56;

    // 0x1409bff06: add r9, rax
    r9 = t57;

    // 0x1409bff13: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3038;

    // 0x1409bff1a: mov rdx, r13
    rdx = v5477;

    // 0x1409bff1d: xor rdx, rax
    rdx = t58;

    // 0x1409bff20: imul rdx, rax
    rdx = t59;

    // 0x1409bff24: mov rcx, rdx
    rcx = v5488;

    // 0x1409bff27: shr rcx, 0x3c
    rcx = t60;

    // 0x1409bff2b: mov rdi, rdx
    rdi = v5488;

    // 0x1409bff2e: shr rdi, 0x20
    rdi = t61;

    // 0x1409bff32: shr rdi, cl
    rdi = t62;

    // 0x1409bff35: imul r9, r10
    r9 = t63;

    // 0x1409bff39: add r9, r8
    r9 = t64;

    // 0x1409bff3c: xor rdi, rdx
    rdi = t65;

    // 0x1409bff3f: imul rdi, rax
    rdi = t66;

    // 0x1409bff4d: mov rsi, r13
    rsi = v5477;

    // 0x1409bff50: xor rsi, rdx
    rsi = t67;

    // 0x1409bff53: imul rsi, rdx
    rsi = t68;

    // 0x1409bff57: mov rcx, rsi
    rcx = v5551;

    // 0x1409bff5a: shr rcx, 0x3c
    rcx = t69;

    // 0x1409bff5e: mov rax, rsi
    rax = v5551;

    // 0x1409bff61: shr rax, 0x20
    rax = t70;

    // 0x1409bff65: shr rax, cl
    rax = t71;

    // 0x1409bff68: xor rax, rsi
    rax = t72;

    // 0x1409bff6b: imul rax, rdx
    rax = t73;

    // 0x1409bff6f: mov r11, qword ptr [rbp - 0x70]
    r11 = v2864;

    // 0x1409bff83: sub rdx, r9
    rdx = t74;

    // 0x1409bff8d: imul rdx, rcx
    rdx = v5604;

    // 0x1409bff91: mov r14, rdx
    r14 = v5625;

    // 0x1409bff94: xor rdi, rax
    rdi = t75;

    // 0x1409bffb2: mov rsi, r13
    rsi = v5477;

    // 0x1409bffb5: xor rsi, rdx
    rsi = t76;

    // 0x1409bffb8: imul rsi, rdx
    rsi = t77;

    // 0x1409bffbc: mov rcx, rsi
    rcx = v5663;

    // 0x1409bffbf: shr rcx, 0x3c
    rcx = t78;

    // 0x1409bffc3: mov rdi, rsi
    rdi = v5663;

    // 0x1409bffc6: shr rdi, 0x20
    rdi = t79;

    // 0x1409bffca: shr rdi, cl
    rdi = t80;

    // 0x1409bffd7: mov r8, qword ptr [rbp - 0x48]
    r8 = v4296;

    // 0x1409bffdf: xor rdi, rsi
    rdi = t81;

    // 0x1409bffe2: imul rdi, rdx
    rdi = t82;

    // 0x1409bffe6: xor rdi, rax
    rdi = t83;

    // 0x1409bfff6: sete r12b
    r12 = t84;

    // 0x1409c0008: mov rsi, r13
    rsi = v5477;

    // 0x1409c000b: xor rsi, rdx
    rsi = t85;

    // 0x1409c000e: imul rsi, rdx
    rsi = t86;

    // 0x1409c0012: mov rcx, rsi
    rcx = v5748;

    // 0x1409c0015: shr rcx, 0x3c
    rcx = t87;

    // 0x1409c0019: mov rdi, rsi
    rdi = v5748;

    // 0x1409c001c: shr rdi, 0x20
    rdi = t88;

    // 0x1409c0020: shr rdi, cl
    rdi = t89;

    // 0x1409c002d: mov r8, qword ptr [rbp - 0x58]
    r8 = v4356;

    // 0x1409c0038: xor rdi, rsi
    rdi = t90;

    // 0x1409c003b: imul rdi, rdx
    rdi = t91;

    // 0x1409c003f: xor rdi, rax
    rdi = t92;

    // 0x1409c004f: sete r10b
    r10 = t93;

    // 0x1409c0061: mov rsi, r13
    rsi = v5477;

    // 0x1409c0064: xor rsi, rdx
    rsi = t94;

    // 0x1409c0067: imul rsi, rdx
    rsi = t95;

    // 0x1409c006b: mov rcx, rsi
    rcx = v5835;

    // 0x1409c006e: shr rcx, 0x3c
    rcx = t96;

    // 0x1409c0072: mov rdi, rsi
    rdi = v5835;

    // 0x1409c0075: shr rdi, 0x20
    rdi = t97;

    // 0x1409c0079: shr rdi, cl
    rdi = t98;

    // 0x1409c007c: xor rdi, rsi
    rdi = t99;

    // 0x1409c007f: imul rdi, rdx
    rdi = t100;

    // 0x1409c0083: xor rdi, rax
    rdi = t101;

    // 0x1409c008d: mov rax, rdi
    rax = v5875;

    // 0x1409c0090: sub rax, r9
    rax = t102;

    // 0x1409c0093: mov r8, r14
    r8 = v5629;

    // 0x1409c009a: sub rax, r14
    rax = t103;

    // 0x1409c00a7: mov r13, qword ptr [rbp - 0x20]
    r13 = v2805;

    // 0x1409c00ab: imul rdi, r13
    rdi = t104;

    // 0x1409c00b9: mov rsi, rdi
    rsi = v5928;

    // 0x1409c00bc: xor rsi, rdx
    rsi = t105;

    // 0x1409c00bf: imul rsi, rdx
    rsi = t106;

    // 0x1409c00c3: mov rcx, rsi
    rcx = v5943;

    // 0x1409c00c6: shr rcx, 0x3c
    rcx = t107;

    // 0x1409c00ca: mov r15, rsi
    r15 = v5943;

    // 0x1409c00cd: shr r15, 0x20
    r15 = t108;

    // 0x1409c00d1: shr r15, cl
    r15 = t109;

    // 0x1409c00de: add rbx, rax
    rbx = t110;

    // 0x1409c00e1: xor r15, rsi
    r15 = t111;

    // 0x1409c00e4: imul r15, rdx
    r15 = t112;

    // 0x1409c00f2: mov rdx, rdi
    rdx = v5928;

    // 0x1409c00f5: xor rdx, rax
    rdx = t113;

    // 0x1409c00f8: imul rdx, rax
    rdx = t114;

    // 0x1409c00fc: mov rcx, rdx
    rcx = v6004;

    // 0x1409c00ff: shr rcx, 0x3c
    rcx = t115;

    // 0x1409c0103: mov r14, rdx
    r14 = v6004;

    // 0x1409c0106: shr r14, 0x20
    r14 = t116;

    // 0x1409c010a: shr r14, cl
    r14 = t117;

    // 0x1409c010d: xor r14, rdx
    r14 = t118;

    // 0x1409c0110: imul r14, rax
    r14 = t119;

    // 0x1409c0114: mov eax, r12d
    rax = t120;

    // 0x1409c0117: and al, byte ptr [rbp - 0x30]
    rax = t121;

    // 0x1409c011a: and al, r10b
    rax = t122;

    // 0x1409c011d: movzx eax, al
    rax = t123;

    // 0x1409c0120: and eax, r11d
    rax = t124;

    // 0x1409c0127: imul rbx, rax
    rbx = t125;

    // 0x1409c012b: mov rax, qword ptr [rbp - 0x68]
    rax = v2822;

    // 0x1409c0131: mov r12, qword ptr [rbp - 0x38]
    r12 = v3860;

    // 0x1409c0138: lea rdx, [r8 + rbx]
    rdx = t126;

    // 0x1409c013c: add rdx, r9
    rdx = t127;

    // 0x1409c0149: sub rax, rdx
    rax = t128;

    // 0x1409c0157: xor r15, r14
    r15 = t129;

    // 0x1409c0175: mov r10, rdi
    r10 = v5928;

    // 0x1409c0178: xor r10, rsi
    r10 = t130;

    // 0x1409c017b: imul r10, rsi
    r10 = t131;

    // 0x1409c017f: mov rcx, r10
    rcx = v6170;

    // 0x1409c0182: shr rcx, 0x3c
    rcx = t132;

    // 0x1409c0186: mov r11, r10
    r11 = v6170;

    // 0x1409c0189: shr r11, 0x20
    r11 = t133;

    // 0x1409c018d: shr r11, cl
    r11 = t134;

    // 0x1409c0190: xor r11, r10
    r11 = t135;

    // 0x1409c0193: imul r11, rsi
    r11 = t136;

    // 0x1409c0197: xor r11, r14
    r11 = t137;

    // 0x1409c01a7: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4485;

    // 0x1409c01b1: sete r13b
    r13 = t138;

    // 0x1409c01c3: mov r10, rdi
    r10 = v5928;

    // 0x1409c01c6: xor r10, rsi
    r10 = t139;

    // 0x1409c01c9: imul r10, rsi
    r10 = t140;

    // 0x1409c01cd: mov rcx, r10
    rcx = v6248;

    // 0x1409c01d0: shr rcx, 0x3c
    rcx = t141;

    // 0x1409c01d4: mov r11, r10
    r11 = v6248;

    // 0x1409c01d7: shr r11, 0x20
    r11 = t142;

    // 0x1409c01db: shr r11, cl
    r11 = t143;

    // 0x1409c01e8: mov r15, qword ptr [rbp - 0x50]
    r15 = v4429;

    // 0x1409c01f2: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4567;

    // 0x1409c01f9: mov r15, qword ptr [rbp - 0x88]
    r15 = v4500;

    // 0x1409c0208: xor r11, r10
    r11 = t144;

    // 0x1409c020b: imul r11, rsi
    r11 = t145;

    // 0x1409c020f: xor r11, r14
    r11 = t146;

    // 0x1409c021f: sete r11b
    r11 = t147;

    // 0x1409c0231: xor rdi, rsi
    rdi = t148;

    // 0x1409c0234: imul rdi, rsi
    rdi = t149;

    // 0x1409c0238: mov rcx, rdi
    rcx = v6356;

    // 0x1409c023b: shr rcx, 0x3c
    rcx = t150;

    // 0x1409c023f: mov r10, rdi
    r10 = v6356;

    // 0x1409c0242: shr r10, 0x20
    r10 = t151;

    // 0x1409c0246: shr r10, cl
    r10 = t152;

    // 0x1409c0249: xor r10, rdi
    r10 = t153;

    // 0x1409c024c: imul r10, rsi
    r10 = t154;

    // 0x1409c0250: xor r10, r14
    r10 = t155;

    // 0x1409c025a: mov rcx, r10
    rcx = v6396;

    // 0x1409c025d: sub rcx, r9
    rcx = t156;

    // 0x1409c0260: sub rcx, qword ptr [rbp - 0x78]
    rcx = t157;

    // 0x1409c0264: sub rcx, rbx
    rcx = t158;

    // 0x1409c0267: sub rcx, rax
    rcx = v6432;

    // 0x1409c0274: add rsi, rcx
    rsi = t159;

    // 0x1409c0277: add rdx, qword ptr [rbp - 0xf0]
    rdx = t160;

    // 0x1409c027e: add rdx, rax
    rdx = v6458;

    // 0x1409c0281: mov eax, r13d
    rax = t161;

    // 0x1409c0284: and al, byte ptr [rbp - 0x58]
    rax = t162;

    // 0x1409c0287: and al, r11b
    rax = t163;

    // 0x1409c028a: movzx eax, al
    rax = t164;

    // 0x1409c0294: mov r15, rax
    r15 = v6495;

    // 0x1409c029b: add rdx, rsi
    rdx = v6466;

    // 0x1409c02a3: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3038;

    // 0x1409c02aa: mov r9d, r13d
    r9 = t165;

    // 0x1409c02ad: and r9d, edi
    r9 = t166;

    // 0x1409c02b0: mov eax, r13d
    rax = t167;

    // 0x1409c02b3: and eax, 0x8aac3
    rax = t168;

    // 0x1409c02b8: add eax, eax
    rax = t169;

    // 0x1409c02ba: lea r10d, [r13 + 0x108aac3]
    r10 = t170;

    // 0x1409c02c1: and r10d, edi
    r10 = t171;

    // 0x1409c02c4: neg eax
    rax = t172;

    // 0x1409c02c6: add eax, r13d
    rax = t173;

    // 0x1409c02c9: add eax, 0x108aac3
    rax = t174;

    // 0x1409c02ce: and eax, edi
    rax = t175;

    // 0x1409c02d0: mov rcx, r13
    rcx = v6529;

    // 0x1409c02d3: shr rcx, 0x19
    rcx = t176;

    // 0x1409c02d7: mov esi, ecx
    rsi = t177;

    // 0x1409c02d9: and esi, edi
    rsi = t178;

    // 0x1409c02db: mov r8, r13
    r8 = v6529;

    // 0x1409c02de: shr r8, 0x18
    r8 = t179;

    // 0x1409c02e2: and r8d, 0x9ad4fd
    r8 = t180;

    // 0x1409c02ee: seta bl
    rbx = t181;

    // 0x1409c02f4: adc ecx, 0x14d6a7e
    rcx = t182;

    // 0x1409c02fa: mov r9d, ecx
    r9 = t182;

    // 0x1409c02fd: sub r9d, r8d
    r9 = t183;

    // 0x1409c0300: sub r9d, ebx
    r9 = t184;

    // 0x1409c0303: mov r10d, r9d
    r10 = t184;

    // 0x1409c0306: shl r9, 0x19
    r9 = t185;

    // 0x1409c030a: or rax, r9
    rax = t186;

    // 0x1409c030d: and r10d, edi
    r10 = t187;

    // 0x1409c0310: and ecx, edi
    rcx = t188;

    // 0x1409c0312: mov rdi, r13
    rdi = v6529;

    // 0x1409c0315: shr rdi, 0x32
    rdi = t189;

    // 0x1409c0319: mov r9, r13
    r9 = v6529;

    // 0x1409c031c: shr r9, 0x31
    r9 = t190;

    // 0x1409c0320: and r9d, 0x2a2d
    r9 = t191;

    // 0x1409c032d: seta r11b
    r11 = t192;

    // 0x1409c0331: add r8d, ebx
    r8 = t193;

    // 0x1409c0334: neg r8d
    r8 = t194;

    // 0x1409c0341: sete r10b
    r10 = t195;

    // 0x1409c0345: and r10d, ebx
    r10 = t196;

    // 0x1409c0348: or r10d, r11d
    r10 = t197;

    // 0x1409c034b: add r10d, r9d
    r10 = t198;

    // 0x1409c0350: adc di, 0
    rdi = t199;

    // 0x1409c0354: sub edi, r10d
    rdi = t200;

    // 0x1409c0361: and rcx, rax
    rcx = t201;

    // 0x1409c0364: add edi, 0x3516
    rdi = t202;

    // 0x1409c036a: shl rdi, 0x32
    rdi = t203;

    // 0x1409c036e: or rcx, rdi
    rcx = t204;

    // 0x1409c037b: mov rsi, r13
    rsi = v6529;

    // 0x1409c037e: and rsi, rdi
    rsi = t205;

    // 0x1409c0381: add rsi, rsi
    rsi = t206;

    // 0x1409c0384: lea rax, [rdi + r13]
    rax = t207;

    // 0x1409c0388: mov r14, rax
    r14 = v6909;

    // 0x1409c038b: sub rax, rsi
    rax = t208;

    // 0x1409c0398: and r14, rsi
    r14 = t209;

    // 0x1409c039b: and rax, rsi
    rax = t210;

    // 0x1409c03af: mov r11, qword ptr [rbp - 0x40]
    r11 = v6066;

    // 0x1409c03b3: or r8, r11
    r8 = v6955;

    // 0x1409c03ba: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2805;

    // 0x1409c03be: sub rsi, rcx
    rsi = t211;

    // 0x1409c03c1: imul rsi, r8
    rsi = t212;

    // 0x1409c03c5: mov r8, r15
    r8 = v6506;

    // 0x1409c03c8: mov r15, qword ptr [rbp - 0x48]
    r15 = v6121;

    // 0x1409c03cc: or r8, r15
    r8 = v6991;

    // 0x1409c03cf: mov rbx, r8
    rbx = v6993;

    // 0x1409c03d2: mov r8, r13
    r8 = v6529;

    // 0x1409c03d5: shr r8, 0x25
    r8 = t213;

    // 0x1409c03d9: mov r9, r13
    r9 = v6529;

    // 0x1409c03dc: shr r9, 0x24
    r9 = t214;

    // 0x1409c03e0: and r9d, 0x732a42
    r9 = t215;

    // 0x1409c03ed: seta r10b
    r10 = t216;

    // 0x1409c03f1: or r10d, r9d
    r10 = t217;

    // 0x1409c03f7: adc r8d, 0
    r8 = t218;

    // 0x1409c03fb: sub r8d, r10d
    r8 = t219;

    // 0x1409c03fe: add r8d, 0x4399521
    r8 = t220;

    // 0x1409c0405: shl r8, 0x25
    r8 = t221;

    // 0x1409c0409: or r8, rax
    r8 = t222;

    // 0x1409c040c: sub r8, rcx
    r8 = t223;

    // 0x1409c040f: sub r8, rsi
    r8 = t224;

    // 0x1409c0416: mov r9, rbx
    r9 = v7000;

    // 0x1409c041d: add r8, rsi
    r8 = v6985;

    // 0x1409c0420: add r8, rcx
    r8 = t225;

    // 0x1409c042d: add rax, rdx
    rax = t226;

    // 0x1409c0430: add rax, 0xb5042
    rax = t227;

    // 0x1409c043d: mov r12, qword ptr [rbp - 0x128]
    r12 = v2820;

    // 0x1409c044d: mov al, byte ptr [rbp - 2]
    rax = t228;

    // 0x1409c0450: or al, byte ptr [rbp - 1]
    rax = t229;

    // 0x1409c0453: mov cl, byte ptr [rbp - 0x60]
    rcx = t230;

    // 0x1409c0456: mov sil, byte ptr [rbp - 3]
    rsi = t231;

    // 0x1409c045a: or cl, sil
    rcx = t230;

    // 0x1409c045d: or cl, al
    rcx = t232;

    // 0x1409c0469: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3012;

    // 0x1409c0474: mov r10, qword ptr [rbp - 0x118]
    r10 = v3760;

    // 0x1409c047b: sub rdx, r10
    rdx = t233;

    // 0x1409c047e: mov rdi, r11
    rdi = v6955;

    // 0x1409c0481: or rdi, qword ptr [rbp - 0x18]
    rdi = t234;

    // 0x1409c048e: and cl, bl
    rcx = t235;

    // 0x1409c0490: movzx ecx, cl
    rcx = t236;

    // 0x1409c0493: mov r8, rcx
    r8 = v7280;

    // 0x1409c0496: or r8, rdi
    r8 = t237;

    // 0x1409c0499: imul r8, rdx
    r8 = t238;

    // 0x1409c049d: sub rax, r10
    rax = t239;

    // 0x1409c04a0: sub rax, r8
    rax = t240;

    // 0x1409c04a3: add r8, r10
    r8 = t241;

    // 0x1409c04aa: add rax, r8
    rax = v7311;

    // 0x1409c04b2: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3025;

    // 0x1409c04b9: mov rax, qword ptr [rbp - 0x130]
    rax = v2999;

    // 0x1409c04c0: sub rdx, rax
    rdx = t242;

    // 0x1409c04c3: mov rbx, rdi
    rbx = v7251;

    // 0x1409c04c6: or rbx, r15
    rbx = v7354;

    // 0x1409c04c9: or rbx, qword ptr [rbp - 0x50]
    rbx = v7356;

    // 0x1409c04cd: or rcx, rbx
    rcx = t243;

    // 0x1409c04d0: imul rdx, rcx
    rdx = t244;

    // 0x1409c04d4: add rdx, rax
    rdx = t245;

    // 0x1409c04dc: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3064;

    // 0x1409c04e3: sub r13, rsi
    r13 = t246;

    // 0x1409c04e6: imul r13, rcx
    r13 = t247;

    // 0x1409c04ea: add r13, rsi
    r13 = t248;

    // 0x1409c04ff: mov rax, qword ptr [rbp - 0x100]
    rax = v3301;

    // 0x1409c0517: mov r15, qword ptr [rbp - 0xf8]
    r15 = v5128;

    // 0x1409c051e: imul rdx, r15
    rdx = v7443;

    // 0x1409c052c: mov r11, qword ptr [rbp - 0x68]
    r11 = v2822;

    // 0x1409c0543: mov r14, qword ptr [rbp - 0xa8]
    r14 = v5358;

    // 0x1409c054a: imul r8, r14
    r8 = t249;

    // 0x1409c054e: add r8, rdx
    r8 = t250;

    // 0x1409c0551: lea rcx, [r8 + rax]
    rcx = t251;

    // 0x1409c0555: neg r8
    r8 = t252;

    // 0x1409c0558: imul r8, rbx
    r8 = t253;

    // 0x1409c055c: add r8, rcx
    r8 = t254;

    // 0x1409c0567: mov edx, r10d
    rdx = t255;

    // 0x1409c0570: mov rcx, rdx
    rcx = v7534;

    // 0x1409c0573: or rcx, r8
    rcx = t256;

    // 0x1409c0576: neg rcx
    rcx = t257;

    // 0x1409c0579: add rcx, rdx
    rcx = t258;

    // 0x1409c057c: add rcx, 0x7fffffff
    rcx = t259;

    // 0x1409c0583: add rdx, r8
    rdx = t260;

    // 0x1409c058c: setb r9b
    r9 = t261;

    // 0x1409c0593: sbb r9d, 0
    r9 = t262;

    // 0x1409c0597: shl r9, 0x24
    r9 = t263;

    // 0x1409c05a5: and rcx, r13
    rcx = t264;

    // 0x1409c05a8: or rcx, r9
    rcx = t265;

    // 0x1409c05b5: imul r8, rcx
    r8 = t266;

    // 0x1409c05b9: sub r8, rsi
    r8 = t267;

    // 0x1409c05bc: imul r8, r15
    r8 = v7642;

    // 0x1409c05c0: sub rcx, rsi
    rcx = t268;

    // 0x1409c05c3: sub rcx, r8
    rcx = t269;

    // 0x1409c05c6: imul rcx, r14
    rcx = t270;

    // 0x1409c05ca: add rcx, r8
    rcx = t271;

    // 0x1409c05cd: lea r8, [rcx + rsi]
    r8 = t272;

    // 0x1409c05d1: neg rcx
    rcx = t273;

    // 0x1409c05d4: imul rcx, rbx
    rcx = t274;

    // 0x1409c05d8: add rcx, r8
    rcx = t275;

    // 0x1409c05ec: mov r8, r10
    r8 = v7239;

    // 0x1409c05ef: shr r8, cl
    r8 = t276;

    // 0x1409c05fc: imul rcx, r8
    rcx = t277;

    // 0x1409c0600: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3077;

    // 0x1409c0607: sub rcx, rdx
    rcx = v7743;

    // 0x1409c060a: imul rcx, r15
    rcx = v7749;

    // 0x1409c060e: sub r8, rdx
    r8 = v7734;

    // 0x1409c0611: sub r8, rcx
    r8 = t278;

    // 0x1409c0614: imul r8, r14
    r8 = t279;

    // 0x1409c0618: add r8, rcx
    r8 = t280;

    // 0x1409c061b: add rdx, r8
    rdx = v7781;

    // 0x1409c061e: neg r8
    r8 = t281;

    // 0x1409c0621: imul r8, rbx
    r8 = t282;

    // 0x1409c0625: add r8, rdx
    r8 = t283;

    // 0x1409c063e: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3090;

    // 0x1409c0645: sub rcx, rdx
    rcx = t284;

    // 0x1409c0652: add r8, rcx
    r8 = t285;

    // 0x1409c0655: imul r8, r15
    r8 = v7846;

    // 0x1409c0659: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4567;

    // 0x1409c0660: sub r9, rdx
    r9 = t286;

    // 0x1409c0663: sub r9, r8
    r9 = t287;

    // 0x1409c0666: imul r9, r14
    r9 = t288;

    // 0x1409c066a: add r9, r8
    r9 = t289;

    // 0x1409c0677: imul rcx, rdx
    rcx = t290;

    // 0x1409c067b: lea r8, [r9 + rdx]
    r8 = t291;

    // 0x1409c067f: sub rcx, r9
    rcx = t292;

    // 0x1409c0682: neg r9
    r9 = t293;

    // 0x1409c0685: imul r9, rdi
    r9 = t294;

    // 0x1409c0689: add r8, r9
    r8 = t295;

    // 0x1409c068c: sub rcx, r9
    rcx = t296;

    // 0x1409c0694: add rcx, r8
    rcx = v7916;

    // 0x1409c06a9: mov rdx, rax
    rdx = v7435;

    // 0x1409c06b0: mov rax, qword ptr [rbp - 0xd8]
    rax = v3092;

    // 0x1409c06b7: sub rcx, rax
    rcx = t297;

    // 0x1409c06c4: add rdi, rcx
    rdi = t298;

    // 0x1409c06d4: sub rdx, rax
    rdx = t299;

    // 0x1409c06d7: add rdx, rcx
    rdx = t300;

    // 0x1409c06da: imul rdi, r15
    rdi = v7975;

    // 0x1409c06de: sub rdx, rdi
    rdx = t301;

    // 0x1409c06eb: add rcx, rdx
    rcx = t302;

    // 0x1409c06ee: imul rcx, r14
    rcx = t303;

    // 0x1409c06f2: add rcx, rdi
    rcx = t304;

    // 0x1409c06f5: lea rdi, [rcx + rax]
    rdi = t305;

    // 0x1409c06f9: neg rcx
    rcx = t306;

    // 0x1409c06fc: imul rcx, rbx
    rcx = t307;

    // 0x1409c0700: add rcx, rdi
    rcx = t308;

    // 0x1409c070b: mov rax, qword ptr [rbp - 0x98]
    rax = v3118;

    // 0x1409c0712: mov r9, r10
    r9 = v7239;

    // 0x1409c0715: sub rax, r10
    rax = t309;

    // 0x1409c0718: mov rcx, rax
    rcx = v8079;

    // 0x1409c071b: mov r11, qword ptr [rbp - 0xc8]
    r11 = v5016;

    // 0x1409c0726: add r9, rcx
    r9 = v8077;

    // 0x1409c0729: mov edi, dword ptr [rbp - 0xe8]
    rdi = t310;

    // 0x1409c0739: imul r8, rdi
    r8 = t311;

    // 0x1409c073d: sub r8, r9
    r8 = t312;

    // 0x1409c0740: imul r8, r15
    r8 = v8112;

    // 0x1409c0744: sub rdi, r9
    rdi = t313;

    // 0x1409c0747: add r9, r8
    r9 = t314;

    // 0x1409c074a: sub rdi, r8
    rdi = t315;

    // 0x1409c074d: add r8, rcx
    r8 = v8120;

    // 0x1409c0750: sub rax, r8
    rax = t316;

    // 0x1409c0753: imul rdi, r14
    rdi = t317;

    // 0x1409c0757: add r9, rdi
    r9 = t318;

    // 0x1409c075a: sub rax, rdi
    rax = t319;

    // 0x1409c075d: imul rax, rbx
    rax = t320;

    // 0x1409c0761: add rax, r9
    rax = t321;

    // 0x1409c0775: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3131;

    // 0x1409c077c: imul rcx, rdx
    rcx = t322;

    // 0x1409c0792: add rdi, rcx
    rdi = v8211;

    // 0x1409c079f: and r8, rsi
    r8 = t323;

    // 0x1409c07a2: add r8, r8
    r8 = t324;

    // 0x1409c07af: add rcx, rsi
    rcx = t325;

    // 0x1409c07b2: mov r9, rcx
    r9 = v8252;

    // 0x1409c07b5: sub rcx, r8
    rcx = t326;

    // 0x1409c07c2: mov r8, rdx
    r8 = v8209;

    // 0x1409c07c5: imul r8, r10
    r8 = t327;

    // 0x1409c07c9: mov rax, rsi
    rax = v7400;

    // 0x1409c07cc: mov r14, r13
    r14 = v7620;

    // 0x1409c07cf: and rax, r13
    rax = t328;

    // 0x1409c07d2: and r9, r13
    r9 = t329;

    // 0x1409c07d5: mov r13, rsi
    r13 = v7400;

    // 0x1409c07d8: shr r13, 0x24
    r13 = t330;

    // 0x1409c07dc: shr rsi, 0x23
    rsi = t331;

    // 0x1409c07e0: and esi, 0x3056941
    rsi = t332;

    // 0x1409c07e9: adc r13d, 0
    r13 = t333;

    // 0x1409c07ed: and rcx, r14
    rcx = t334;

    // 0x1409c07f3: sbb r13d, esi
    r13 = t335;

    // 0x1409c07f6: add r13d, 0x982b4a0
    r13 = t336;

    // 0x1409c07fd: shl r13, 0x24
    r13 = t337;

    // 0x1409c0801: or r13, rcx
    r13 = t338;

    // 0x1409c081c: imul rax, r13
    rax = t339;

    // 0x1409c0820: add r8, rcx
    r8 = v8274;

    // 0x1409c0823: add rax, r8
    rax = t340;

    // 0x1409c0826: add r8, r13
    r8 = t341;

    // 0x1409c082c: imul r10, rdx
    r10 = t342;

    // 0x1409c0830: imul rax, r15
    rax = v8404;

    // 0x1409c0834: add rdi, rax
    rdi = t343;

    // 0x1409c0837: sub r8, rax
    r8 = t344;

    // 0x1409c083a: sub rcx, rax
    rcx = t345;

    // 0x1409c083d: add rcx, r10
    rcx = t346;

    // 0x1409c0840: mov r14, qword ptr [rbp - 0xa8]
    r14 = v5358;

    // 0x1409c0847: imul r8, r14
    r8 = t347;

    // 0x1409c084b: add rdi, r8
    rdi = t348;

    // 0x1409c084e: sub rcx, r8
    rcx = t349;

    // 0x1409c0851: imul rcx, rbx
    rcx = t350;

    // 0x1409c0855: add rcx, rdi
    rcx = t351;

    // 0x1409c0862: mov rax, qword ptr [rbp - 0x148]
    rax = v3157;

    // 0x1409c0871: mov r10, qword ptr [rbp - 0x150]
    r10 = v3144;

    // 0x1409c087b: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8188;

    // 0x1409c088a: mov dl, byte ptr [rbp - 0x58]
    rdx = t352;

    // 0x1409c088d: and dl, byte ptr [rbp - 0xc]
    rdx = t353;

    // 0x1409c0890: and dl, byte ptr [rbp - 0x80]
    rdx = t354;

    // 0x1409c0893: movzx r11d, dl
    r11 = t355;

    // 0x1409c0897: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3860;

    // 0x1409c089e: mov r9, qword ptr [rbp - 0x70]
    r9 = v2864;

    // 0x1409c08ab: mov bl, byte ptr [rbp - 4]
    rbx = t356;

    // 0x1409c08ae: and bl, byte ptr [rbp - 0x30]
    rbx = t357;

    // 0x1409c08b1: and bl, byte ptr [rbp - 5]
    rbx = t358;

    // 0x1409c08b4: movzx esi, bl
    rsi = t359;

    // 0x1409c08b7: and esi, r9d
    rsi = t360;

    // 0x1409c08ba: or esi, edx
    rsi = t361;

    // 0x1409c08bc: or r11d, esi
    r11 = t361;

    // 0x1409c08bf: mov dl, byte ptr [rbp - 2]
    rdx = t362;

    // 0x1409c08c2: or dl, byte ptr [rbp - 0x60]
    rdx = t363;

    // 0x1409c08c5: mov bl, byte ptr [rbp - 1]
    rbx = t364;

    // 0x1409c08c8: or bl, byte ptr [rbp - 3]
    rbx = t364;

    // 0x1409c08cb: or bl, dl
    rbx = t365;

    // 0x1409c08cd: and bl, byte ptr [rbp - 0x28]
    rbx = t366;

    // 0x1409c08d0: movzx esi, bl
    rsi = t367;

    // 0x1409c08d3: or rsi, r11
    rsi = t368;

    // 0x1409c08d6: mul rsi
    rax = t369;
    rdx = t370;

    // 0x1409c08e1: imul rsi, r10
    rsi = t371;

    // 0x1409c08e5: add rsi, rdx
    rsi = t372;

    // 0x1409c08e8: add rax, rdi
    rax = t373;

    // 0x1409c08eb: adc rsi, r8
    rsi = t374;

    // 0x1409c08fe: mov rax, qword ptr [rbp - 0xa0]
    rax = v3025;

    // 0x1409c0905: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3170;

    // 0x1409c090c: sub rdx, rax
    rdx = t375;

    // 0x1409c090f: imul rdx, qword ptr [rbp - 0x78]
    rdx = t376;

    // 0x1409c0914: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3092;

    // 0x1409c091b: sub rcx, rax
    rcx = t377;

    // 0x1409c091e: add rax, rdx
    rax = t378;

    // 0x1409c0921: sub rcx, rdx
    rcx = t379;

    // 0x1409c0929: add rcx, rax
    rcx = v8765;

    // 0x1409c093e: imul rcx, r15
    rcx = v8804;

    // 0x1409c094f: add rax, qword ptr [rbp - 0x110]
    rax = t380;

    // 0x1409c0960: add rdx, qword ptr [rbp - 0x108]
    rdx = t381;

    // 0x1409c0967: imul rax, r14
    rax = t382;

    // 0x1409c096b: sub rcx, rax
    rcx = t383;

    // 0x1409c096e: add rdx, rcx
    rdx = t384;

    // 0x1409c0971: mov r9, qword ptr [rbp - 0x40]
    r9 = v6066;

    // 0x1409c0975: imul rdx, r9
    rdx = t385;

    // 0x1409c0979: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v2792;

    // 0x1409c0980: sub rcx, rdx
    rcx = t386;

    // 0x1409c0983: sub rcx, rdi
    rcx = t387;

    // 0x1409c0990: add rsi, rcx
    rsi = t388;

    // 0x1409c099d: imul rcx, r15
    rcx = v8892;

    // 0x1409c09a4: add rcx, rax
    rcx = t389;

    // 0x1409c09a7: add rcx, rdx
    rcx = t390;

    // 0x1409c09b4: add rax, rcx
    rax = t391;

    // 0x1409c09b7: mov r10, qword ptr [rbp - 0x50]
    r10 = v6495;

    // 0x1409c09bf: add rax, rsi
    rax = v8924;

    // 0x1409c09d7: add rax, qword ptr [rbp - 0x88]
    rax = t392;

    // 0x1409c09f0: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5016;

    // 0x1409c0a13: add rcx, rdx
    rcx = v9000;

    // 0x1409c0a16: imul rcx, r15
    rcx = v9002;

    // 0x1409c0a2a: imul r11, r14
    r11 = t393;

    // 0x1409c0a2e: sub rdx, r11
    rdx = t394;

    // 0x1409c0a3b: add rsi, rdx
    rsi = t395;

    // 0x1409c0a3e: imul rsi, qword ptr [rbp - 0x18]
    rsi = v9046;

    // 0x1409c0a43: sub rdx, rsi
    rdx = t396;

    // 0x1409c0a50: add rdi, rdx
    rdi = t397;

    // 0x1409c0a53: imul rdi, r9
    rdi = t398;

    // 0x1409c0a57: sub rdx, rdi
    rdx = t399;

    // 0x1409c0a64: add r8, rdx
    r8 = t400;

    // 0x1409c0a6c: sub rdx, r8
    rdx = v9080;

    // 0x1409c0a79: add r9, rdx
    r9 = t401;

    // 0x1409c0a80: add rax, qword ptr [rbp - 0xe0]
    rax = v3051;

    // 0x1409c0a8a: add rax, r11
    rax = t402;

    // 0x1409c0a8d: add rax, rsi
    rax = t403;

    // 0x1409c0a90: add rax, rdi
    rax = t404;

    // 0x1409c0a93: add rax, r8
    rax = v9156;

    // 0x1409c0a96: add rax, r9
    rax = v9164;

    // 0x1409c0aa3: add rcx, rax
    rcx = t405;

    // 0x1409c0aa6: add rcx, qword ptr [rbp - 0x90]
    rcx = t406;

    // 0x1409c0ab4: pop rbp
    rbp = v2057;

    // 0x14041cd61: mov rsp, r12
    rsp = v7180;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7143;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7323;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7381;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7414;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7696;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7809;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7936;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8056;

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
    rbx = v8527;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8493;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t407;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8785;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v9224;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v9224;

    // 0x140016112: imul r9, r8
    r9 = t408;

    // 0x140016116: mov r10, r9
    r10 = v9341;

    // 0x140016119: shr r10, 0x20
    r10 = t409;

    // 0x14001611d: mov rcx, r9
    rcx = v9341;

    // 0x140016120: shr rcx, 0x3c
    rcx = t410;

    // 0x140016124: shr r10, cl
    r10 = t411;

    // 0x140016127: xor r10, r9
    r10 = t412;

    // 0x14001612a: imul r10, r8
    r10 = t413;

    // 0x14001612e: xor r10, rax
    r10 = t414;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t415;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t416;

    // 0x140016155: xor rcx, rax
    rcx = t417;

    // 0x140016158: xor rcx, rdx
    rcx = t418;

    // 0x140016165: imul rax, r10
    rax = t419;

    // 0x140016170: sub rdx, rax
    rdx = t420;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t421;
    *(uint8_t*)0x7fff001fee4e = t422;
    *(uint8_t*)0x7fff001fee4d = t423;
    *(uint8_t*)0x7fff001fee4c = t424;
    *(uint8_t*)0x7fff001fee4b = t425;
    *(uint8_t*)0x7fff001fee4a = t426;
    *(uint8_t*)0x7fff001fee49 = t427;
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
    *(uint8_t*)0x7fff001fee77 = t428;
    *(uint8_t*)0x7fff001fee76 = t429;
    *(uint8_t*)0x7fff001fee75 = t430;
    *(uint8_t*)0x7fff001fee74 = t431;
    *(uint8_t*)0x7fff001fee73 = t432;
    *(uint8_t*)0x7fff001fee72 = t433;
    *(uint8_t*)0x7fff001fee71 = t434;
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
    *(uint8_t*)0x7fff001fee97 = t435;
    *(uint8_t*)0x7fff001fee96 = t436;
    *(uint8_t*)0x7fff001fee95 = t437;
    *(uint8_t*)0x7fff001fee94 = t438;
    *(uint8_t*)0x7fff001fee93 = t439;
    *(uint8_t*)0x7fff001fee92 = t440;
    *(uint8_t*)0x7fff001fee91 = t441;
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
    *(uint8_t*)0x7fff001feecf = t442;
    *(uint8_t*)0x7fff001feece = t443;
    *(uint8_t*)0x7fff001feecd = t444;
    *(uint8_t*)0x7fff001feecc = t445;
    *(uint8_t*)0x7fff001feecb = t446;
    *(uint8_t*)0x7fff001feeca = t447;
    *(uint8_t*)0x7fff001feec9 = t448;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t449;
    *(uint8_t*)0x7fff001fee26 = t450;
    *(uint8_t*)0x7fff001fee25 = t451;
    *(uint8_t*)0x7fff001fee24 = t452;
    *(uint8_t*)0x7fff001fee23 = t453;
    *(uint8_t*)0x7fff001fee22 = t454;
    *(uint8_t*)0x7fff001fee21 = t455;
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
    *(uint8_t*)0x7fff001fef2f = t456;
    *(uint8_t*)0x7fff001fef2e = t457;
    *(uint8_t*)0x7fff001fef2d = t458;
    *(uint8_t*)0x7fff001fef2c = t459;
    *(uint8_t*)0x7fff001fef2b = t460;
    *(uint8_t*)0x7fff001fef2a = t461;
    *(uint8_t*)0x7fff001fef29 = t462;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t463;
    *(uint8_t*)0x7fff001fef3e = t464;
    *(uint8_t*)0x7fff001fef3d = t465;
    *(uint8_t*)0x7fff001fef3c = t466;
    *(uint8_t*)0x7fff001fef3b = t467;
    *(uint8_t*)0x7fff001fef3a = t468;
    *(uint8_t*)0x7fff001fef39 = t469;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t470;
    *(uint8_t*)0x7fff001fef46 = t471;
    *(uint8_t*)0x7fff001fef45 = t472;
    *(uint8_t*)0x7fff001fef44 = t473;
    *(uint8_t*)0x7fff001fef43 = t474;
    *(uint8_t*)0x7fff001fef42 = t475;
    *(uint8_t*)0x7fff001fef41 = t476;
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
    *(uint8_t*)0x7fff001fef67 = t477;
    *(uint8_t*)0x7fff001fef66 = t478;
    *(uint8_t*)0x7fff001fef65 = t479;
    *(uint8_t*)0x7fff001fef64 = t480;
    *(uint8_t*)0x7fff001fef63 = t481;
    *(uint8_t*)0x7fff001fef62 = t482;
    *(uint8_t*)0x7fff001fef61 = t483;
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
    *(uint8_t*)0x7fff001fef97 = t484;
    *(uint8_t*)0x7fff001fef96 = t485;
    *(uint8_t*)0x7fff001fef95 = t486;
    *(uint8_t*)0x7fff001fef94 = t487;
    *(uint8_t*)0x7fff001fef93 = t488;
    *(uint8_t*)0x7fff001fef92 = t489;
    *(uint8_t*)0x7fff001fef91 = t490;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t491;
    *(uint8_t*)0x7fff001fef9e = t492;
    *(uint8_t*)0x7fff001fef9d = t493;
    *(uint8_t*)0x7fff001fef9c = t494;
    *(uint8_t*)0x7fff001fef9b = t495;
    *(uint8_t*)0x7fff001fef9a = t496;
    *(uint8_t*)0x7fff001fef99 = t497;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t498;
    *(uint8_t*)0x7fff001fefb6 = t499;
    *(uint8_t*)0x7fff001fefb5 = t500;
    *(uint8_t*)0x7fff001fefb4 = t501;
    *(uint8_t*)0x7fff001fefb3 = t502;
    *(uint8_t*)0x7fff001fefb2 = t503;
    *(uint8_t*)0x7fff001fefb1 = t504;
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

    // 0x1403d1403: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d07ceb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d07cfc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1409bf5cc: push rbp
    *(uint8_t*)0x7fff001fee37 = t477;
    *(uint8_t*)0x7fff001fee36 = t478;
    *(uint8_t*)0x7fff001fee35 = t479;
    *(uint8_t*)0x7fff001fee34 = t480;
    *(uint8_t*)0x7fff001fee33 = t481;
    *(uint8_t*)0x7fff001fee32 = t482;
    *(uint8_t*)0x7fff001fee31 = t483;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1409bf5db: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xfd;
    *(uint8_t*)0x7fff001fed46 = 0xdd;
    *(uint8_t*)0x7fff001fed45 = 0x9d;
    *(uint8_t*)0x7fff001fed44 = 0x85;
    *(uint8_t*)0x7fff001fed43 = 0x6f;
    *(uint8_t*)0x7fff001fed42 = 0xb6;
    *(uint8_t*)0x7fff001fed41 = 0xe;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x1409bf5e7: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t505;
    *(uint8_t*)0x7fff001fee16 = t506;
    *(uint8_t*)0x7fff001fee15 = t507;
    *(uint8_t*)0x7fff001fee14 = t508;
    *(uint8_t*)0x7fff001fee13 = t509;
    *(uint8_t*)0x7fff001fee12 = t510;
    *(uint8_t*)0x7fff001fee11 = t511;
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x1409bf615: cmp r12, rax
    *(bytes<0>*)<sym> = 0x3d8177266d2adf55;

    // 0x1409bf62b: cmp r12, rax
    *(bytes<0>*)<sym> = 0x3d8177266d2adf56;

    // 0x1409bf635: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2864;

    // 0x1409bf645: cmp r12, rax
    *(bytes<0>*)<sym> = 0x3e4f2b31e9cc7092;

    // 0x1409bf64c: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2896;

    // 0x1409bf65a: cmp r12, rax
    *(bytes<0>*)<sym> = 0x3e4f2b31e9cc7091;

    // 0x1409bf660: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1409bf695: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2820;

    // 0x1409bf6a0: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t512;
    *(uint8_t*)0x7fff001fed06 = t513;
    *(uint8_t*)0x7fff001fed05 = t514;
    *(uint8_t*)0x7fff001fed04 = t515;
    *(uint8_t*)0x7fff001fed03 = t516;
    *(uint8_t*)0x7fff001fed02 = t517;
    *(uint8_t*)0x7fff001fed01 = t518;
    *(uint64_t*)0x7fff001fed00 = v2999;

    // 0x1409bf6ab: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v3012;

    // 0x1409bf6b6: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t519;
    *(uint8_t*)0x7fff001fed96 = t520;
    *(uint8_t*)0x7fff001fed95 = t521;
    *(uint8_t*)0x7fff001fed94 = t522;
    *(uint8_t*)0x7fff001fed93 = t523;
    *(uint8_t*)0x7fff001fed92 = t524;
    *(uint8_t*)0x7fff001fed91 = t525;
    *(uint64_t*)0x7fff001fed90 = v3025;

    // 0x1409bf6c4: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t526;
    *(uint8_t*)0x7fff001fed7e = t527;
    *(uint8_t*)0x7fff001fed7d = t528;
    *(uint8_t*)0x7fff001fed7c = t529;
    *(uint8_t*)0x7fff001fed7b = t530;
    *(uint8_t*)0x7fff001fed7a = t531;
    *(uint8_t*)0x7fff001fed79 = t532;
    *(uint64_t*)0x7fff001fed78 = v3038;

    // 0x1409bf6d2: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3051;

    // 0x1409bf6e0: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t533;
    *(uint8_t*)0x7fff001fed86 = t534;
    *(uint8_t*)0x7fff001fed85 = t535;
    *(uint8_t*)0x7fff001fed84 = t536;
    *(uint8_t*)0x7fff001fed83 = t537;
    *(uint8_t*)0x7fff001fed82 = t538;
    *(uint8_t*)0x7fff001fed81 = t539;
    *(uint64_t*)0x7fff001fed80 = v3064;

    // 0x1409bf6ee: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3077;

    // 0x1409bf703: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t540;
    *(uint8_t*)0x7fff001fed5e = t541;
    *(uint8_t*)0x7fff001fed5d = t542;
    *(uint8_t*)0x7fff001fed5c = t543;
    *(uint8_t*)0x7fff001fed5b = t544;
    *(uint8_t*)0x7fff001fed5a = t545;
    *(uint8_t*)0x7fff001fed59 = t546;
    *(uint64_t*)0x7fff001fed58 = v3092;

    // 0x1409bf711: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t547;
    *(uint8_t*)0x7fff001fedfe = t548;
    *(uint8_t*)0x7fff001fedfd = t549;
    *(uint8_t*)0x7fff001fedfc = t550;
    *(uint8_t*)0x7fff001fedfb = t551;
    *(uint8_t*)0x7fff001fedfa = t552;
    *(uint8_t*)0x7fff001fedf9 = t553;
    *(uint64_t*)0x7fff001fedf8 = v3105;

    // 0x1409bf71c: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t554;
    *(uint8_t*)0x7fff001fed9e = t555;
    *(uint8_t*)0x7fff001fed9d = t556;
    *(uint8_t*)0x7fff001fed9c = t557;
    *(uint8_t*)0x7fff001fed9b = t558;
    *(uint8_t*)0x7fff001fed9a = t559;
    *(uint8_t*)0x7fff001fed99 = t560;
    *(uint64_t*)0x7fff001fed98 = v3118;

    // 0x1409bf72a: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t561;
    *(uint8_t*)0x7fff001fecf6 = t562;
    *(uint8_t*)0x7fff001fecf5 = t563;
    *(uint8_t*)0x7fff001fecf4 = t564;
    *(uint8_t*)0x7fff001fecf3 = t565;
    *(uint8_t*)0x7fff001fecf2 = t566;
    *(uint8_t*)0x7fff001fecf1 = t567;
    *(uint64_t*)0x7fff001fecf0 = v3131;

    // 0x1409bf738: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3144;

    // 0x1409bf746: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3157;

    // 0x1409bf754: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t568;
    *(uint8_t*)0x7fff001fed4e = t569;
    *(uint8_t*)0x7fff001fed4d = t570;
    *(uint8_t*)0x7fff001fed4c = t571;
    *(uint8_t*)0x7fff001fed4b = t572;
    *(uint8_t*)0x7fff001fed4a = t573;
    *(uint8_t*)0x7fff001fed49 = t574;
    *(uint64_t*)0x7fff001fed48 = v3170;

    // 0x1409bf765: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001fecd7 = t540;
    *(uint8_t*)0x7fff001fecd6 = t541;
    *(uint8_t*)0x7fff001fecd5 = t542;
    *(uint8_t*)0x7fff001fecd4 = t543;
    *(uint8_t*)0x7fff001fecd3 = t544;
    *(uint8_t*)0x7fff001fecd2 = t545;
    *(uint8_t*)0x7fff001fecd1 = t546;
    *(uint64_t*)0x7fff001fecd0 = v3092;

    // 0x1409bf79d: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001fecd7 = t519;
    *(uint8_t*)0x7fff001fecd6 = t520;
    *(uint8_t*)0x7fff001fecd5 = t521;
    *(uint8_t*)0x7fff001fecd4 = t522;
    *(uint8_t*)0x7fff001fecd3 = t523;
    *(uint8_t*)0x7fff001fecd2 = t524;
    *(uint8_t*)0x7fff001fecd1 = t525;
    *(uint64_t*)0x7fff001fecd0 = v3025;

    // 0x1409bf7db: mov qword ptr [rsi + rdx], rbx
    *(uint8_t*)0x7fff001fecd7 = t575;
    *(uint8_t*)0x7fff001fecd6 = t576;
    *(uint8_t*)0x7fff001fecd5 = t577;
    *(uint8_t*)0x7fff001fecd4 = t578;
    *(uint8_t*)0x7fff001fecd3 = t579;
    *(uint8_t*)0x7fff001fecd2 = t580;
    *(uint8_t*)0x7fff001fecd1 = t581;
    *(uint64_t*)0x7fff001fecd0 = v3090;

    // 0x1409bf7e2: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = t575;
    *(uint8_t*)0x7fff001fed16 = t576;
    *(uint8_t*)0x7fff001fed15 = t577;
    *(uint8_t*)0x7fff001fed14 = t578;
    *(uint8_t*)0x7fff001fed13 = t579;
    *(uint8_t*)0x7fff001fed12 = t580;
    *(uint8_t*)0x7fff001fed11 = t581;
    *(uint64_t*)0x7fff001fed10 = v3090;

    // 0x1409bf81d: mov qword ptr [rsi + rdx], r9
    *(uint64_t*)0x7fff001fecd0 = v3012;

    // 0x1409bf855: mov qword ptr [rsi + rdx], r10
    *(uint8_t*)0x7fff001fecd7 = t526;
    *(uint8_t*)0x7fff001fecd6 = t527;
    *(uint8_t*)0x7fff001fecd5 = t528;
    *(uint8_t*)0x7fff001fecd4 = t529;
    *(uint8_t*)0x7fff001fecd3 = t530;
    *(uint8_t*)0x7fff001fecd2 = t531;
    *(uint8_t*)0x7fff001fecd1 = t532;
    *(uint64_t*)0x7fff001fecd0 = v3038;

    // 0x1409bf88d: mov qword ptr [rsi + rdx], rax
    *(uint8_t*)0x7fff001fecd7 = t561;
    *(uint8_t*)0x7fff001fecd6 = t562;
    *(uint8_t*)0x7fff001fecd5 = t563;
    *(uint8_t*)0x7fff001fecd4 = t564;
    *(uint8_t*)0x7fff001fecd3 = t565;
    *(uint8_t*)0x7fff001fecd2 = t566;
    *(uint8_t*)0x7fff001fecd1 = t567;
    *(uint64_t*)0x7fff001fecd0 = v3131;

    // 0x1409bf8c9: mov qword ptr [rsi + rdx], rax
    *(uint8_t*)0x7fff001fecd7 = t582;
    *(uint8_t*)0x7fff001fecd6 = t583;
    *(uint8_t*)0x7fff001fecd5 = t584;
    *(uint8_t*)0x7fff001fecd4 = t585;
    *(uint8_t*)0x7fff001fecd3 = t586;
    *(uint8_t*)0x7fff001fecd2 = t587;
    *(uint8_t*)0x7fff001fecd1 = t588;
    *(uint64_t*)0x7fff001fecd0 = v3574;

    // 0x1409bf8f1: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3291;

    // 0x1409bf905: mov qword ptr [rdx + rax], r14
    *(uint8_t*)0x7fff001fecd7 = t554;
    *(uint8_t*)0x7fff001fecd6 = t555;
    *(uint8_t*)0x7fff001fecd5 = t556;
    *(uint8_t*)0x7fff001fecd4 = t557;
    *(uint8_t*)0x7fff001fecd3 = t558;
    *(uint8_t*)0x7fff001fecd2 = t559;
    *(uint8_t*)0x7fff001fecd1 = t560;
    *(uint64_t*)0x7fff001fecd0 = v3118;

    // 0x1409bf96d: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t589;
    *(uint8_t*)0x7fff001fed1e = t590;
    *(uint8_t*)0x7fff001fed1d = t591;
    *(uint8_t*)0x7fff001fed1c = t592;
    *(uint8_t*)0x7fff001fed1b = t593;
    *(uint8_t*)0x7fff001fed1a = t594;
    *(uint8_t*)0x7fff001fed19 = t595;
    *(uint64_t*)0x7fff001fed18 = v3760;

    // 0x1409bf9cf: cmp r12, r9
    *(bytes<0>*)<sym> = 0xe385b4b7fa8c4820;

    // 0x1409bf9fa: cmp rbx, rcx
    *(bytes<0>*)<sym> = t596;

    // 0x1409bf9fd: adc r9d, 0
    *(bytes<0>*)<sym> = t597;

    // 0x1409bfa01: mov qword ptr [rsi + rax], r8
    *(uint64_t*)0x7fff001fecd0 = v3813;

    // 0x1409bfa1d: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3860;

    // 0x1409bfa21: imul esi, r11d, 0x7b09
    *(bytes<0>*)<sym> = t598;

    // 0x1409bfa28: mov word ptr [rbx + r14], si
    *(uint8_t*)0x7fff001fecd1 = t599;
    *(uint16_t*)0x7fff001fecd0 = t600;

    // 0x1409bfaa2: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v4093;

    // 0x1409bfab6: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4122;

    // 0x1409bfb3f: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4296;

    // 0x1409bfb6d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x37;
    *(uint8_t*)0x7fff001fedde = 0x31;
    *(uint8_t*)0x7fff001feddd = 0x4a;
    *(uint8_t*)0x7fff001feddc = 0xad;
    *(uint8_t*)0x7fff001feddb = 0xa;
    *(uint8_t*)0x7fff001fedda = 0x41;
    *(uint8_t*)0x7fff001fedd9 = 0x52;
    *(uint64_t*)0x7fff001fedd8 = v4356;

    // 0x1409bfb9b: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v3301;

    // 0x1409bfba5: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4429;

    // 0x1409bfbd1: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t601;
    *(uint8_t*)0x7fff001fedb6 = t602;
    *(uint8_t*)0x7fff001fedb5 = t603;
    *(uint8_t*)0x7fff001fedb4 = t604;
    *(uint8_t*)0x7fff001fedb3 = t605;
    *(uint8_t*)0x7fff001fedb2 = t606;
    *(uint8_t*)0x7fff001fedb1 = t607;
    *(uint64_t*)0x7fff001fedb0 = v4485;

    // 0x1409bfbd9: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4500;

    // 0x1409bfc1c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xbe;
    *(uint8_t*)0x7fff001fed66 = 0x3;
    *(uint8_t*)0x7fff001fed65 = 0x70;
    *(uint8_t*)0x7fff001fed64 = 0x28;
    *(uint8_t*)0x7fff001fed63 = 0xd2;
    *(uint8_t*)0x7fff001fed62 = 0xa5;
    *(uint8_t*)0x7fff001fed61 = 0xc1;
    *(uint64_t*)0x7fff001fed60 = v4567;

    // 0x1409bfce7: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4801;

    // 0x1409bfd0b: mov dword ptr [rbp - 0x40], esi
    *(uint32_t*)0x7fff001fedf0 = 0xa975f720;

    // 0x1409bfd1d: mov dword ptr [rbp - 0xc], esi
    *(uint8_t*)0x7fff001fee27 = 0xdd;
    *(uint8_t*)0x7fff001fee26 = 0x79;
    *(uint8_t*)0x7fff001fee25 = 0xcc;
    *(uint32_t*)0x7fff001fee24 = 0xdd79ccfa;

    // 0x1409bfd62: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x43f5979ab766565a;

    // 0x1409bfd9d: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5016;

    // 0x1409bfdd1: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0xb4;
    *(uint8_t*)0x7fff001fedce = 0xbe;
    *(uint8_t*)0x7fff001fedcd = 0xa0;
    *(uint8_t*)0x7fff001fedcc = 0x9f;
    *(uint8_t*)0x7fff001fedcb = 0xd6;
    *(uint8_t*)0x7fff001fedca = 0x35;
    *(uint8_t*)0x7fff001fedc9 = 0xcb;
    *(uint64_t*)0x7fff001fedc8 = v2822;

    // 0x1409bfde7: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5128;

    // 0x1409bfe0f: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t608;
    *(uint8_t*)0x7fff001fee2e = t608;

    // 0x1409bfe52: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t609;
    *(uint8_t*)0x7fff001fee2f = t609;

    // 0x1409bfe83: mov qword ptr [r14 + rcx], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v4245;

    // 0x1409bfeb0: and eax, r13d
    *(bytes<0>*)<sym> = t610;

    // 0x1409bfeb6: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t611;
    *(uint8_t*)0x7fff001fed8e = t612;
    *(uint8_t*)0x7fff001fed8d = t613;
    *(uint8_t*)0x7fff001fed8c = t614;
    *(uint8_t*)0x7fff001fed8b = t615;
    *(uint8_t*)0x7fff001fed8a = t616;
    *(uint8_t*)0x7fff001fed89 = t617;
    *(uint64_t*)0x7fff001fed88 = v5358;

    // 0x1409bfeec: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t618;
    *(uint8_t*)0x7fff001fed26 = t619;
    *(uint8_t*)0x7fff001fed25 = t620;
    *(uint8_t*)0x7fff001fed24 = t621;
    *(uint8_t*)0x7fff001fed23 = t622;
    *(uint8_t*)0x7fff001fed22 = t623;
    *(uint8_t*)0x7fff001fed21 = t624;
    *(uint64_t*)0x7fff001fed20 = v5429;

    // 0x1409bff89: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5612;

    // 0x1409bffa1: cmp rdi, rcx
    *(bytes<0>*)<sym> = t625;

    // 0x1409bfff3: cmp rdi, rcx
    *(bytes<0>*)<sym> = t626;

    // 0x1409bfffa: mov byte ptr [rbp - 5], r12b
    *(uint8_t*)0x7fff001fee2b = t627;
    *(uint8_t*)0x7fff001fee2b = t627;

    // 0x1409c004c: cmp rdi, rcx
    *(bytes<0>*)<sym> = t628;

    // 0x1409c0053: mov byte ptr [rbp - 4], r10b
    *(uint8_t*)0x7fff001fee2c = t629;
    *(uint8_t*)0x7fff001fee2c = t629;

    // 0x1409c0086: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t630;
    *(uint8_t*)0x7fff001fed2e = t631;
    *(uint8_t*)0x7fff001fed2d = t632;
    *(uint8_t*)0x7fff001fed2c = t633;
    *(uint8_t*)0x7fff001fed2b = t634;
    *(uint8_t*)0x7fff001fed2a = t635;
    *(uint8_t*)0x7fff001fed29 = t636;
    *(uint64_t*)0x7fff001fed28 = v5875;

    // 0x1409c0096: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t637;
    *(uint8_t*)0x7fff001fedbe = t638;
    *(uint8_t*)0x7fff001fedbd = t639;
    *(uint8_t*)0x7fff001fedbc = t640;
    *(uint8_t*)0x7fff001fedbb = t641;
    *(uint8_t*)0x7fff001fedba = t642;
    *(uint8_t*)0x7fff001fedb9 = t643;
    *(uint64_t*)0x7fff001fedb8 = v5629;

    // 0x1409c0114: mov eax, r12d
    *(bytes<0>*)<sym> = t644;

    // 0x1409c011d: movzx eax, al
    *(bytes<0>*)<sym> = t645;
    *(bytes<0>*)<sym> = t646;

    // 0x1409c0120: and eax, r11d
    *(bytes<0>*)<sym> = t647;

    // 0x1409c0123: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t648;
    *(uint8_t*)0x7fff001fedf6 = t649;
    *(uint8_t*)0x7fff001fedf5 = t650;
    *(uint8_t*)0x7fff001fedf4 = t651;
    *(uint8_t*)0x7fff001fedf3 = t652;
    *(uint8_t*)0x7fff001fedf2 = t653;
    *(uint8_t*)0x7fff001fedf1 = t654;
    *(uint64_t*)0x7fff001fedf0 = v6066;

    // 0x1409c014f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6121;

    // 0x1409c0164: cmp r15, rcx
    *(bytes<0>*)<sym> = t655;

    // 0x1409c01a4: cmp r11, rcx
    *(bytes<0>*)<sym> = t656;

    // 0x1409c01ec: movdqu xmmword ptr [rcx + r15], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint8_t*)0x7fff001fecd7 = 0x3d;
    *(uint8_t*)0x7fff001fecd6 = 0xfb;
    *(uint8_t*)0x7fff001fecd5 = 0xf;
    *(uint8_t*)0x7fff001fecd4 = 0xc6;
    *(uint128_t*)0x7fff001fecd0 = 0x3dfb0fc6a975f720;

    // 0x1409c0204: mov dword ptr [r15 + rcx], r8d
    *(uint8_t*)0x7fff001fecd3 = 0xdd;
    *(uint8_t*)0x7fff001fecd2 = 0x79;
    *(uint8_t*)0x7fff001fecd1 = 0xcc;
    *(uint32_t*)0x7fff001fecd0 = 0xdd79ccfa;

    // 0x1409c021c: cmp r11, rcx
    *(bytes<0>*)<sym> = t657;

    // 0x1409c0223: mov byte ptr [rbp - 0xc], r11b
    *(uint8_t*)0x7fff001fee24 = t658;
    *(uint8_t*)0x7fff001fee24 = t658;

    // 0x1409c0253: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t659;
    *(uint8_t*)0x7fff001fedae = t660;
    *(uint8_t*)0x7fff001fedad = t661;
    *(uint8_t*)0x7fff001fedac = t662;
    *(uint8_t*)0x7fff001fedab = t663;
    *(uint8_t*)0x7fff001fedaa = t664;
    *(uint8_t*)0x7fff001feda9 = t665;
    *(uint64_t*)0x7fff001feda8 = v6396;

    // 0x1409c0281: mov eax, r13d
    *(bytes<0>*)<sym> = t666;

    // 0x1409c028a: movzx eax, al
    *(bytes<0>*)<sym> = t667;
    *(bytes<0>*)<sym> = t668;

    // 0x1409c0297: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6495;

    // 0x1409c02aa: mov r9d, r13d
    *(bytes<0>*)<sym> = t669;

    // 0x1409c02ad: and r9d, edi
    *(bytes<0>*)<sym> = t670;

    // 0x1409c02b0: mov eax, r13d
    *(bytes<0>*)<sym> = t669;

    // 0x1409c02b3: and eax, 0x8aac3
    *(bytes<0>*)<sym> = t671;

    // 0x1409c02b8: add eax, eax
    *(bytes<0>*)<sym> = t672;

    // 0x1409c02ba: lea r10d, [r13 + 0x108aac3]
    *(bytes<0>*)<sym> = t673;

    // 0x1409c02c1: and r10d, edi
    *(bytes<0>*)<sym> = t674;

    // 0x1409c02c4: neg eax
    *(bytes<0>*)<sym> = t675;

    // 0x1409c02c6: add eax, r13d
    *(bytes<0>*)<sym> = t676;

    // 0x1409c02c9: add eax, 0x108aac3
    *(bytes<0>*)<sym> = t677;

    // 0x1409c02ce: and eax, edi
    *(bytes<0>*)<sym> = t678;

    // 0x1409c02d7: mov esi, ecx
    *(bytes<0>*)<sym> = t679;

    // 0x1409c02d9: and esi, edi
    *(bytes<0>*)<sym> = t680;

    // 0x1409c02e2: and r8d, 0x9ad4fd
    *(bytes<0>*)<sym> = t681;

    // 0x1409c02eb: cmp eax, r10d
    *(bytes<0>*)<sym> = t682;

    // 0x1409c02f1: cmp r10d, r9d
    *(bytes<0>*)<sym> = t683;

    // 0x1409c02f4: adc ecx, 0x14d6a7e
    *(bytes<0>*)<sym> = t684;

    // 0x1409c02fd: sub r9d, r8d
    *(bytes<0>*)<sym> = t685;

    // 0x1409c0300: sub r9d, ebx
    *(bytes<0>*)<sym> = t686;

    // 0x1409c030d: and r10d, edi
    *(bytes<0>*)<sym> = t687;

    // 0x1409c0310: and ecx, edi
    *(bytes<0>*)<sym> = t688;

    // 0x1409c0320: and r9d, 0x2a2d
    *(bytes<0>*)<sym> = t689;

    // 0x1409c032a: cmp r10d, ecx
    *(bytes<0>*)<sym> = t690;

    // 0x1409c0331: add r8d, ebx
    *(bytes<0>*)<sym> = t691;

    // 0x1409c0334: neg r8d
    *(bytes<0>*)<sym> = t692;

    // 0x1409c033a: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t693;

    // 0x1409c0345: and r10d, ebx
    *(bytes<0>*)<sym> = t694;

    // 0x1409c0348: or r10d, r11d
    *(bytes<0>*)<sym> = t695;

    // 0x1409c034b: add r10d, r9d
    *(bytes<0>*)<sym> = t696;

    // 0x1409c034e: cmp ecx, esi
    *(bytes<0>*)<sym> = t697;

    // 0x1409c0354: sub edi, r10d
    *(bytes<0>*)<sym> = t698;

    // 0x1409c0364: add edi, 0x3516
    *(bytes<0>*)<sym> = t699;

    // 0x1409c03b6: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t700;
    *(uint8_t*)0x7fff001fedbe = t701;
    *(uint8_t*)0x7fff001fedbd = t702;
    *(uint8_t*)0x7fff001fedbc = t703;
    *(uint8_t*)0x7fff001fedbb = t652;
    *(uint8_t*)0x7fff001fedba = t653;
    *(uint8_t*)0x7fff001fedb9 = t654;
    *(uint64_t*)0x7fff001fedb8 = v6957;

    // 0x1409c03e0: and r9d, 0x732a42
    *(bytes<0>*)<sym> = t704;

    // 0x1409c03ea: cmp rax, r14
    *(bytes<0>*)<sym> = t705;

    // 0x1409c03f1: or r10d, r9d
    *(bytes<0>*)<sym> = t706;

    // 0x1409c03f4: cmp r14, rdi
    *(bytes<0>*)<sym> = t707;

    // 0x1409c03f7: adc r8d, 0
    *(bytes<0>*)<sym> = t708;

    // 0x1409c03fb: sub r8d, r10d
    *(bytes<0>*)<sym> = t709;

    // 0x1409c03fe: add r8d, 0x4399521
    *(bytes<0>*)<sym> = t710;

    // 0x1409c0419: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7000;

    // 0x1409c0436: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t711;
    *(uint8_t*)0x7fff001feda6 = t712;
    *(uint8_t*)0x7fff001feda5 = t713;
    *(uint8_t*)0x7fff001feda4 = t714;
    *(uint8_t*)0x7fff001feda3 = t715;
    *(uint8_t*)0x7fff001feda2 = t716;
    *(uint8_t*)0x7fff001feda1 = t717;
    *(uint64_t*)0x7fff001feda0 = v7161;

    // 0x1409c0444: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t711;
    *(uint8_t*)0x7fff001fee46 = t712;
    *(uint8_t*)0x7fff001fee45 = t713;
    *(uint8_t*)0x7fff001fee44 = t714;
    *(uint8_t*)0x7fff001fee43 = t715;
    *(uint8_t*)0x7fff001fee42 = t716;
    *(uint8_t*)0x7fff001fee41 = t717;
    *(uint64_t*)0x7fff001fee40 = v7161;

    // 0x1409c0448: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t718;
    *(uint8_t*)0x7fff001fee4e = t719;
    *(uint8_t*)0x7fff001fee4d = t720;
    *(uint8_t*)0x7fff001fee4c = t721;
    *(uint8_t*)0x7fff001fee4b = t722;
    *(uint8_t*)0x7fff001fee4a = t723;
    *(uint8_t*)0x7fff001fee49 = t724;
    *(uint64_t*)0x7fff001fee48 = v7143;

    // 0x1409c0490: movzx ecx, cl
    *(bytes<0>*)<sym> = t725;
    *(bytes<0>*)<sym> = t726;

    // 0x1409c04ad: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t727;
    *(uint8_t*)0x7fff001fee8e = t728;
    *(uint8_t*)0x7fff001fee8d = t729;
    *(uint8_t*)0x7fff001fee8c = t730;
    *(uint8_t*)0x7fff001fee8b = t731;
    *(uint8_t*)0x7fff001fee8a = t732;
    *(uint8_t*)0x7fff001fee89 = t733;
    *(uint64_t*)0x7fff001fee88 = v7323;

    // 0x1409c04d7: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t734;
    *(uint8_t*)0x7fff001fee96 = t735;
    *(uint8_t*)0x7fff001fee95 = t736;
    *(uint8_t*)0x7fff001fee94 = t737;
    *(uint8_t*)0x7fff001fee93 = t738;
    *(uint8_t*)0x7fff001fee92 = t739;
    *(uint8_t*)0x7fff001fee91 = t740;
    *(uint64_t*)0x7fff001fee90 = v7381;

    // 0x1409c04ed: mov qword ptr [r12 + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t741;
    *(uint8_t*)0x7fff001feece = t742;
    *(uint8_t*)0x7fff001feecd = t743;
    *(uint8_t*)0x7fff001feecc = t744;
    *(uint8_t*)0x7fff001feecb = t745;
    *(uint8_t*)0x7fff001feeca = t746;
    *(uint8_t*)0x7fff001feec9 = t747;
    *(uint64_t*)0x7fff001feec8 = v7414;

    // 0x1409c055f: mov qword ptr [r12 + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = t748;
    *(uint8_t*)0x7fff001feeee = t749;
    *(uint8_t*)0x7fff001feeed = t750;
    *(uint8_t*)0x7fff001feeec = t751;
    *(uint8_t*)0x7fff001feeeb = t752;
    *(uint8_t*)0x7fff001feeea = t753;
    *(uint8_t*)0x7fff001feee9 = t754;
    *(uint64_t*)0x7fff001feee8 = v7514;

    // 0x1409c0567: mov edx, r10d
    *(bytes<0>*)<sym> = t755;

    // 0x1409c0589: cmp rdx, r8
    *(bytes<0>*)<sym> = t756;

    // 0x1409c0590: cmp rdx, rcx
    *(bytes<0>*)<sym> = t757;

    // 0x1409c0593: sbb r9d, 0
    *(bytes<0>*)<sym> = t758;

    // 0x1409c05db: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t759;
    *(uint8_t*)0x7fff001fef2e = t760;
    *(uint8_t*)0x7fff001fef2d = t761;
    *(uint8_t*)0x7fff001fef2c = t762;
    *(uint8_t*)0x7fff001fef2b = t763;
    *(uint8_t*)0x7fff001fef2a = t764;
    *(uint8_t*)0x7fff001fef29 = t765;
    *(uint64_t*)0x7fff001fef28 = v7696;

    // 0x1409c0628: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t766;
    *(uint8_t*)0x7fff001fef36 = t767;
    *(uint8_t*)0x7fff001fef35 = t768;
    *(uint8_t*)0x7fff001fef34 = t769;
    *(uint8_t*)0x7fff001fef33 = t770;
    *(uint8_t*)0x7fff001fef32 = t771;
    *(uint8_t*)0x7fff001fef31 = t772;
    *(uint64_t*)0x7fff001fef30 = v7809;

    // 0x1409c0697: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t773;
    *(uint8_t*)0x7fff001fef3e = t774;
    *(uint8_t*)0x7fff001fef3d = t775;
    *(uint8_t*)0x7fff001fef3c = t776;
    *(uint8_t*)0x7fff001fef3b = t777;
    *(uint8_t*)0x7fff001fef3a = t778;
    *(uint8_t*)0x7fff001fef39 = t779;
    *(uint64_t*)0x7fff001fef38 = v7936;

    // 0x1409c0703: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t780;
    *(uint8_t*)0x7fff001fef46 = t781;
    *(uint8_t*)0x7fff001fef45 = t782;
    *(uint8_t*)0x7fff001fef44 = t783;
    *(uint8_t*)0x7fff001fef43 = t784;
    *(uint8_t*)0x7fff001fef42 = t785;
    *(uint8_t*)0x7fff001fef41 = t786;
    *(uint64_t*)0x7fff001fef40 = v8056;

    // 0x1409c0729: mov edi, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t787;

    // 0x1409c0764: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t788;
    *(uint8_t*)0x7fff001fed9e = t789;
    *(uint8_t*)0x7fff001fed9d = t790;
    *(uint8_t*)0x7fff001fed9c = t791;
    *(uint8_t*)0x7fff001fed9b = t792;
    *(uint8_t*)0x7fff001fed9a = t793;
    *(uint8_t*)0x7fff001fed99 = t794;
    *(uint64_t*)0x7fff001fed98 = v8188;

    // 0x1409c07e0: and esi, 0x3056941
    *(bytes<0>*)<sym> = t795;

    // 0x1409c07e6: cmp r9, rax
    *(bytes<0>*)<sym> = t796;

    // 0x1409c07e9: adc r13d, 0
    *(bytes<0>*)<sym> = t797;

    // 0x1409c07f0: cmp r9, rcx
    *(bytes<0>*)<sym> = t798;

    // 0x1409c07f3: sbb r13d, esi
    *(bytes<0>*)<sym> = t799;

    // 0x1409c07f6: add r13d, 0x982b4a0
    *(bytes<0>*)<sym> = t800;

    // 0x1409c0882: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t801;
    *(uint8_t*)0x7fff001fef96 = t802;
    *(uint8_t*)0x7fff001fef95 = t803;
    *(uint8_t*)0x7fff001fef94 = t804;
    *(uint8_t*)0x7fff001fef93 = t805;
    *(uint8_t*)0x7fff001fef92 = t806;
    *(uint8_t*)0x7fff001fef91 = t807;
    *(uint64_t*)0x7fff001fef90 = v8527;

    // 0x1409c0893: movzx r11d, dl
    *(bytes<0>*)<sym> = t808;
    *(bytes<0>*)<sym> = t809;

    // 0x1409c08b4: movzx esi, bl
    *(bytes<0>*)<sym> = t810;
    *(bytes<0>*)<sym> = t811;

    // 0x1409c08b7: and esi, r9d
    *(bytes<0>*)<sym> = t812;

    // 0x1409c08ba: or esi, edx
    *(bytes<0>*)<sym> = t813;

    // 0x1409c08d0: movzx esi, bl
    *(bytes<0>*)<sym> = t814;
    *(bytes<0>*)<sym> = t815;

    // 0x1409c08d9: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t816;
    *(uint8_t*)0x7fff001fef9e = t817;
    *(uint8_t*)0x7fff001fef9d = t818;
    *(uint8_t*)0x7fff001fef9c = t819;
    *(uint8_t*)0x7fff001fef9b = t820;
    *(uint8_t*)0x7fff001fef9a = t821;
    *(uint8_t*)0x7fff001fef99 = t822;
    *(uint64_t*)0x7fff001fef98 = v8493;

    // 0x1409c08ee: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t823;
    *(uint8_t*)0x7fff001fefa6 = t824;
    *(uint8_t*)0x7fff001fefa5 = t825;
    *(uint8_t*)0x7fff001fefa4 = t826;
    *(uint8_t*)0x7fff001fefa3 = t827;
    *(uint8_t*)0x7fff001fefa2 = t828;
    *(uint8_t*)0x7fff001fefa1 = t829;
    *(uint64_t*)0x7fff001fefa0 = v8701;

    // 0x1409c08f6: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = t830;
    *(uint8_t*)0x7fff001fefae = t831;
    *(uint8_t*)0x7fff001fefad = t832;
    *(uint8_t*)0x7fff001fefac = t833;
    *(uint8_t*)0x7fff001fefab = t834;
    *(uint8_t*)0x7fff001fefaa = t835;
    *(uint8_t*)0x7fff001fefa9 = t836;
    *(uint64_t*)0x7fff001fefa8 = v8709;

    // 0x1409c092c: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t837;
    *(uint8_t*)0x7fff001fefb6 = t838;
    *(uint8_t*)0x7fff001fefb5 = t839;
    *(uint8_t*)0x7fff001fefb4 = t840;
    *(uint8_t*)0x7fff001fefb3 = t841;
    *(uint8_t*)0x7fff001fefb2 = t842;
    *(uint8_t*)0x7fff001fefb1 = t843;
    *(uint64_t*)0x7fff001fefb0 = v8785;

    // 0x1409c09c2: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t844;
    *(uint8_t*)0x7fff001fefde = t845;
    *(uint8_t*)0x7fff001fefdd = t846;
    *(uint8_t*)0x7fff001fefdc = t847;
    *(uint8_t*)0x7fff001fefdb = t848;
    *(uint8_t*)0x7fff001fefda = t849;
    *(uint8_t*)0x7fff001fefd9 = t850;
    *(uint64_t*)0x7fff001fefd8 = v8938;

    // 0x1409c09de: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t851;
    *(uint8_t*)0x7fff001fefe6 = t852;
    *(uint8_t*)0x7fff001fefe5 = t853;
    *(uint8_t*)0x7fff001fefe4 = t854;
    *(uint8_t*)0x7fff001fefe3 = t855;
    *(uint8_t*)0x7fff001fefe2 = t856;
    *(uint8_t*)0x7fff001fefe1 = t857;
    *(uint64_t*)0x7fff001fefe0 = v8967;

    // 0x14041cd64: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xcd;
    *(uint64_t*)0x7fff001fee38 = 0x14041cd69;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t858;

    // 0x14041cd71: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xcd;
    *(uint64_t*)0x7fff001feff8 = 0x14041cd75;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t859;
    *(uint8_t*)0x7fff001feff6 = t860;
    *(uint8_t*)0x7fff001feff5 = t861;
    *(uint8_t*)0x7fff001feff4 = t862;
    *(uint8_t*)0x7fff001feff3 = t863;
    *(uint8_t*)0x7fff001feff2 = t864;
    *(uint8_t*)0x7fff001feff1 = t865;
    *(uint64_t*)0x7fff001feff0 = v9244;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t866;
    *(uint8_t*)0x7fff001fefee = t867;
    *(uint8_t*)0x7fff001fefed = t868;
    *(uint8_t*)0x7fff001fefec = t869;
    *(uint8_t*)0x7fff001fefeb = t870;
    *(uint8_t*)0x7fff001fefea = t871;
    *(uint8_t*)0x7fff001fefe9 = t872;
    *(uint64_t*)0x7fff001fefe8 = v9274;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0x5e29dd821d8ceab0: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t873;
    *(uint8_t*)0x641101dc2bea8b30 = t873;

    // 0x5e29dd821d8ceab2: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t874;
    *(uint8_t*)0x641101dc2bea8b30 = t874;

    // 0x5e29dd821d8ceab4: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t875;
    *(uint8_t*)0x641101dc2bea8b30 = t875;

    // 0x5e29dd821d8ceab6: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t876;
    *(uint8_t*)0x641101dc2bea8b30 = t876;

    // 0x5e29dd821d8ceab8: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t877;
    *(uint8_t*)0x641101dc2bea8b30 = t877;

    // 0x5e29dd821d8ceaba: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t878;
    *(uint8_t*)0x641101dc2bea8b30 = t878;

    // 0x5e29dd821d8ceabc: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t879;
    *(uint8_t*)0x641101dc2bea8b30 = t879;

    // 0x5e29dd821d8ceabe: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t880;
    *(uint8_t*)0x641101dc2bea8b30 = t880;

    // 0x5e29dd821d8ceac0: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t881;
    *(uint8_t*)0x641101dc2bea8b30 = t881;

    // 0x5e29dd821d8ceac2: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t882;
    *(uint8_t*)0x641101dc2bea8b30 = t882;

    // 0x5e29dd821d8ceac4: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t883;
    *(uint8_t*)0x641101dc2bea8b30 = t883;

    // 0x5e29dd821d8ceac6: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t884;
    *(uint8_t*)0x641101dc2bea8b30 = t884;

    // 0x5e29dd821d8ceac8: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t885;
    *(uint8_t*)0x641101dc2bea8b30 = t885;

    // 0x5e29dd821d8ceaca: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t886;
    *(uint8_t*)0x641101dc2bea8b30 = t886;

    // 0x5e29dd821d8ceacc: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t887;
    *(uint8_t*)0x641101dc2bea8b30 = t887;

    // 0x5e29dd821d8ceace: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t888;
    *(uint8_t*)0x641101dc2bea8b30 = t888;

    // 0x5e29dd821d8cead0: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t889;
    *(uint8_t*)0x641101dc2bea8b30 = t889;

    // 0x5e29dd821d8cead2: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t890;
    *(uint8_t*)0x641101dc2bea8b30 = t890;

    // 0x5e29dd821d8cead4: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t891;
    *(uint8_t*)0x641101dc2bea8b30 = t891;

    // 0x5e29dd821d8cead6: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t892;
    *(uint8_t*)0x641101dc2bea8b30 = t892;

    // 0x5e29dd821d8cead8: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t893;
    *(uint8_t*)0x641101dc2bea8b30 = t893;

    // 0x5e29dd821d8ceada: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t894;
    *(uint8_t*)0x641101dc2bea8b30 = t894;

    // 0x5e29dd821d8ceadc: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t895;
    *(uint8_t*)0x641101dc2bea8b30 = t895;

    // 0x5e29dd821d8ceade: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t896;
    *(uint8_t*)0x641101dc2bea8b30 = t896;

    // 0x5e29dd821d8ceae0: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t897;
    *(uint8_t*)0x641101dc2bea8b30 = t897;

    // 0x5e29dd821d8ceae2: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t898;
    *(uint8_t*)0x641101dc2bea8b30 = t898;

    // 0x5e29dd821d8ceae4: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t899;
    *(uint8_t*)0x641101dc2bea8b30 = t899;

    // 0x5e29dd821d8ceae6: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t900;
    *(uint8_t*)0x641101dc2bea8b30 = t900;

    // 0x5e29dd821d8ceae8: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t901;
    *(uint8_t*)0x641101dc2bea8b30 = t901;

    // 0x5e29dd821d8ceaea: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t902;
    *(uint8_t*)0x641101dc2bea8b30 = t902;

    // 0x5e29dd821d8ceaec: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t903;
    *(uint8_t*)0x641101dc2bea8b30 = t903;

    // 0x5e29dd821d8ceaee: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t904;
    *(uint8_t*)0x641101dc2bea8b30 = t904;

    // 0x5e29dd821d8ceaf0: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t905;
    *(uint8_t*)0x641101dc2bea8b30 = t905;

    // 0x5e29dd821d8ceaf2: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t906;
    *(uint8_t*)0x641101dc2bea8b30 = t906;

    // 0x5e29dd821d8ceaf4: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t907;
    *(uint8_t*)0x641101dc2bea8b30 = t907;

    // 0x5e29dd821d8ceaf6: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t908;
    *(uint8_t*)0x641101dc2bea8b30 = t908;

    // 0x5e29dd821d8ceaf8: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t909;
    *(uint8_t*)0x641101dc2bea8b30 = t909;

    // 0x5e29dd821d8ceafa: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t910;
    *(uint8_t*)0x641101dc2bea8b30 = t910;

    // 0x5e29dd821d8ceafc: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t911;
    *(uint8_t*)0x641101dc2bea8b30 = t911;

    // 0x5e29dd821d8ceafe: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t912;
    *(uint8_t*)0x641101dc2bea8b30 = t912;

    // 0x5e29dd821d8ceb00: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t913;
    *(uint8_t*)0x641101dc2bea8b30 = t913;

    // 0x5e29dd821d8ceb02: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t914;
    *(uint8_t*)0x641101dc2bea8b30 = t914;

    // 0x5e29dd821d8ceb04: add byte ptr [rax], al
    *(uint8_t*)0x641101dc2bea8b30 = t915;
    *(uint8_t*)0x641101dc2bea8b30 = t915;
```
