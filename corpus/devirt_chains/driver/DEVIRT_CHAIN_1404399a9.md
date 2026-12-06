# Devirtualized pseudocode — chain driver_1404399a9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404399a9` |
| seed | `0x7867d492962b3b57` |
| insns_emulated | `3981` |
| expected_insns | `1348` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1416` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1246 |
| raw mem_writes | 6693 |
| stmts after lifting | 2881 |
| constant-only writes before fold | 1190 |
| constant-only writes after fold  | 1190 |
| byte-stores coalesced | 145 |
| stmts killed by DCE | 630 |
| CSE duplicate RHS avoided | 86 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1418
```

## CSE common sub-expressions

```
    t1 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
    t2 = (v4629 ^ v4625)
    t3 = (v4631 * v4625)
    t4 = (v4642 >> 0x3c)
    t5 = (v4651 >> 0x20)
    t6 = (v4653 >> (zext<64>(extract<7:0>(v4644)) & 0x3f))
    t7 = (v4669 ^ v4667)
    t8 = (v4671 * v4667)
    t9 = (v4682 >> 0x3c)
   t10 = (v4691 >> 0x20)
   t11 = (v4693 >> (zext<64>(extract<7:0>(v4684)) & 0x3f))
   t12 = (v4660 ^ v4638)
   t13 = (v4707 * v4625)
   t14 = (v4700 ^ v4678)
   t15 = (v4718 * v4667)
   t16 = (v4714 ^ v4725)
   t17 = (v4736 ^ v4729)
   t18 = (v4760 ^ v4758)
   t19 = (v4762 * v4758)
   t20 = (v4773 >> 0x3c)
   t21 = (v4782 >> 0x20)
   t22 = (v4784 >> (zext<64>(extract<7:0>(v4775)) & 0x3f))
   t23 = (v4791 ^ v4769)
   t24 = (v4798 * v4758)
   t25 = (v4805 ^ v4725)
   t26 = (v4816 ^ v4809)
   t27 = (v4818 | v4745)
   t28 = concat(0x0, ((v4848 == 1) ? 0x1 : 0x0))
   t29 = (v4854 ^ v4852)
   t30 = (v4858 * v4852)
   t31 = (v4869 >> 0x3c)
   t32 = (v4878 >> 0x20)
   t33 = (v4880 >> (zext<64>(extract<7:0>(v4871)) & 0x3f))
   t34 = (v4887 ^ v4865)
   t35 = (v4894 * v4852)
   t36 = (v4901 ^ v4725)
   t37 = (v4912 ^ v4905)
   t38 = concat(0x0, ((v4919 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v4936)
   t40 = (v4957 * v4937)
   t41 = (v4948 - v4979)
   t42 = (v5000 + v4996)
   t43 = (v5016 + v5008)
   t44 = (v5032 - v4979)
   t45 = (v5050 - v5026)
   t46 = (v5066 + v5058)
   t47 = (v4979 + v2831)
   t48 = (v5078 + v5026)
   t49 = (v5158 + v4612)
   t50 = (v5204 ^ v5202)
   t51 = (v5206 * v5202)
   t52 = (v5217 >> 0x3c)
   t53 = (v5226 >> 0x20)
   t54 = (v5228 >> (zext<64>(extract<7:0>(v5219)) & 0x3f))
   t55 = (v5192 + v5244)
   t56 = (v5235 ^ v5213)
   t57 = (v5267 * v5202)
   t58 = (v5284 ^ v5280)
   t59 = (v5286 * v5280)
   t60 = (v5297 >> 0x3c)
   t61 = (v5306 >> 0x20)
   t62 = (v5308 >> (zext<64>(extract<7:0>(v5299)) & 0x3f))
   t63 = (v5278 ^ v4725)
   t64 = (v5315 ^ v5293)
   t65 = (v5342 * v5280)
   t66 = (v5355 ^ v5353)
   t67 = (v5357 * v5353)
   t68 = (v5368 >> 0x3c)
   t69 = (v5377 >> 0x20)
   t70 = (v5379 >> (zext<64>(extract<7:0>(v5370)) & 0x3f))
   t71 = (v5386 ^ v5364)
   t72 = (v5393 * v5353)
   t73 = (v5400 ^ v5349)
   t74 = (v5411 ^ v5404)
   t75 = (v5422 ^ v5420)
   t76 = (v5424 * v5420)
   t77 = (v5435 >> 0x3c)
   t78 = (v5444 >> 0x20)
   t79 = (v5446 >> (zext<64>(extract<7:0>(v5437)) & 0x3f))
   t80 = (v5453 ^ v5431)
   t81 = (v5460 * v5420)
   t82 = (v5467 ^ v5349)
   t83 = (v5478 ^ v5471)
   t84 = (v5502 + v5329)
   t85 = (v5504 * v4983)
   t86 = (v5480 | v5413)
   t87 = concat(0x0, ((v5528 == 1) ? 0x1 : 0x0))
   t88 = (v5545 ^ v5543)
   t89 = (v5549 * v5543)
   t90 = (v5560 >> 0x3c)
   t91 = (v5569 >> 0x20)
   t92 = (v5571 >> (zext<64>(extract<7:0>(v5562)) & 0x3f))
   t93 = (v5578 ^ v5556)
   t94 = (v5585 * v5543)
   t95 = (v5592 ^ v5349)
   t96 = (v5603 ^ v5596)
   t97 = concat(0x0, ((v5617 == 1) ? 0x1 : 0x0))
   t98 = (v5634 ^ v5632)
   t99 = (v5636 * v5632)
  t100 = (v5647 >> 0x3c)
  t101 = (v5656 >> 0x20)
  t102 = (v5658 >> (zext<64>(extract<7:0>(v5649)) & 0x3f))
  t103 = zext<?>(v5672)
  t104 = (v5665 ^ v5643)
  t105 = (v5693 * v5632)
  t106 = (v5700 ^ v5349)
  t107 = (v5722 - v5512)
  t108 = (v5732 + v5724)
  t109 = (v5746 ^ v5742)
  t110 = (v5748 * v5742)
  t111 = (v5759 >> 0x3c)
  t112 = (v5768 >> 0x20)
  t113 = (v5770 >> (zext<64>(extract<7:0>(v5761)) & 0x3f))
  t114 = (v5734 * v5680)
  t115 = (v5784 + v5512)
  t116 = (v5777 ^ v5755)
  t117 = (v5796 * v5742)
  t118 = (v5809 ^ v5807)
  t119 = (v5811 * v5807)
  t120 = (v5822 >> 0x3c)
  t121 = (v5831 >> 0x20)
  t122 = (v5833 >> (zext<64>(extract<7:0>(v5824)) & 0x3f))
  t123 = (v5840 ^ v5818)
  t124 = (v5847 * v5807)
  t125 = (v5854 ^ v5803)
  t126 = (v5867 ^ v5865)
  t127 = (v5869 * v5865)
  t128 = (v5880 >> 0x3c)
  t129 = (v5889 >> 0x20)
  t130 = (v5891 >> (zext<64>(extract<7:0>(v5882)) & 0x3f))
  t131 = (v5905 ^ v5858)
  t132 = (v5898 ^ v5876)
  t133 = (v5914 * v5865)
  t134 = (v5921 ^ v5803)
  t135 = (v5932 ^ v5925)
  t136 = (v5934 | v5907)
  t137 = (v5950 ^ v5948)
  t138 = (v5954 * v5948)
  t139 = (v5965 >> 0x3c)
  t140 = (v5974 >> 0x20)
  t141 = (v5976 >> (zext<64>(extract<7:0>(v5967)) & 0x3f))
  t142 = (v5983 ^ v5961)
  t143 = (v5990 * v5948)
  t144 = (v5997 ^ v5803)
  t145 = (v6008 ^ v6001)
  t146 = (v6037 - v5788)
  t147 = (v6010 | v5941)
  t148 = concat(0x0, ((v6063 == 1) ? 0x1 : 0x0))
  t149 = (v6069 ^ v6067)
  t150 = (v6071 * v6067)
  t151 = (v6082 >> 0x3c)
  t152 = (v6091 >> 0x20)
  t153 = (v6093 >> (zext<64>(extract<7:0>(v6084)) & 0x3f))
  t154 = (v6100 ^ v6078)
  t155 = (v6107 * v6067)
  t156 = (v6114 ^ v5803)
  t157 = (v5788 + v6047)
  t158 = (v6118 - v6125)
  t159 = (v6186 + v6127)
  t160 = zext<?>(v6227)
  t161 = (v6188 * v6228)
  t162 = (v6250 - v6125)
  t163 = (v6252 - v6246)
  t164 = (v6268 + v6260)
  t165 = (v6047 + v6246)
  t166 = (v6302 + v5788)
  t167 = (v6310 + v6298)
  t168 = (v6320 - v6312)
  t169 = (v6334 ^ v6330)
  t170 = (v6336 * v6330)
  t171 = (v6347 >> 0x3c)
  t172 = (v6356 >> 0x20)
  t173 = (v6358 >> (zext<64>(extract<7:0>(v6349)) & 0x3f))
  t174 = (v6365 ^ v6343)
  t175 = (v6381 ^ v6379)
  t176 = (v6383 * v6379)
  t177 = (v6394 >> 0x3c)
  t178 = (v6403 >> 0x20)
  t179 = (v6405 >> (zext<64>(extract<7:0>(v6396)) & 0x3f))
  t180 = (v6372 * v6330)
  t181 = (v6412 ^ v6390)
  t182 = (v6423 * v6379)
  t183 = (v6430 ^ v6419)
  t184 = concat(0x0, ((v6484 == 1) ? 0x1 : 0x0))
  t185 = (v6503 ^ v6501)
  t186 = (v6505 * v6501)
  t187 = (v6516 >> 0x3c)
  t188 = (v6525 >> 0x20)
  t189 = (v6527 >> (zext<64>(extract<7:0>(v6518)) & 0x3f))
  t190 = (v6534 ^ v6512)
  t191 = (v6541 * v6501)
  t192 = (v6548 ^ v6419)
  t193 = concat(0xf48b304e4d203a, ((v6567 == 1) ? 0x1 : 0x0))
  t194 = (v6577 ^ v6575)
  t195 = (v6579 * v6575)
  t196 = (v6590 >> 0x3c)
  t197 = (v6599 >> 0x20)
  t198 = (v6601 >> (zext<64>(extract<7:0>(v6592)) & 0x3f))
  t199 = (v6608 ^ v6586)
  t200 = (v6615 * v6575)
  t201 = zext<?>(v6626)
  t202 = concat(extract<63:8>(v6627), (((v6484 == 1) ? 0x1 : 0x0) & ((v6567 == 1) ? 0x1 : 0x0)))
  t203 = concat(extract<63:8>(v6627), ((((v6484 == 1) ? 0x1 : 0x0) & ((v6567 == 1) ? 0x1 : 0x0)) & 0x1))
  t204 = (v6622 ^ v6419)
  t205 = concat(0x0, ((v6665 == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v6669)
  t207 = (v6332 ^ v6679)
  t208 = (v6681 * v6679)
  t209 = (v6692 >> 0x3c)
  t210 = (v6701 >> 0x20)
  t211 = (v6703 >> (zext<64>(extract<7:0>(v6694)) & 0x3f))
  t212 = (v6710 ^ v6688)
  t213 = (v6717 * v6679)
  t214 = (v6724 ^ v6419)
  t215 = (v6728 - v6125)
  t216 = (v6735 - v6246)
  t217 = (v6743 - v6298)
  t218 = (v6751 - v6458)
  t219 = (v6767 + v6759)
  t220 = (v5788 + v2792)
  t221 = (v6777 + v6302)
  t222 = (v6785 + v6298)
  t223 = (v6793 + v6458)
  t224 = (v6809 + v6801)
  t225 = zext<?>(v6820)
  t226 = zext<?>(v6823)
  t227 = (v6769 * v6824)
  t228 = (v6811 + v6842)
  t229 = (v6865 | v4738)
  t230 = (v6867 | v4818)
  t231 = concat(0x0, ((v6879 == 0) ? 0x1 : 0x0))
  t232 = (v6883 | v5673)
  t233 = zext<?>(v6907)
  t234 = zext<?>(v6910)
  t235 = zext<?>(v6918)
  t236 = zext<?>(v6927)
  t237 = zext<?>(v6932)
  t238 = zext<?>(v6940)
  t239 = zext<?>(v6949)
  t240 = zext<?>(v6958)
  t241 = zext<?>(v6967)
  t242 = (v6975 >> 0x18)
  t243 = (v6984 >> 0x17)
  t244 = zext<?>(v6993)
  t245 = concat(0x0, ((v7010 == 1) ? 0x1 : 0x0))
  t246 = concat(0x0, (((~(v7027) & ~(v7031)) == 1) ? 0x1 : 0x0))
  t247 = zext<?>(v7035)
  t248 = zext<?>(v7046)
  t249 = zext<?>(v7051)
  t250 = zext<?>(v7060)
  t251 = (v7061 << 0x18)
  t252 = (v6968 | v7071)
  t253 = zext<?>(v7085)
  t254 = zext<?>(v7093)
  t255 = (v7101 >> 0x30)
  t256 = (v7110 >> 0x2f)
  t257 = zext<?>(v7119)
  t258 = concat(0x0, ((v7139 == 1) ? 0x1 : 0x0))
  t259 = zext<?>(v7143)
  t260 = concat(0x0, ((v7160 == 1) ? 0x1 : 0x0))
  t261 = zext<?>(v7168)
  t262 = concat(0x0, (((~(v7185) & ~(v7189)) == 1) ? 0x1 : 0x0))
  t263 = zext<?>(v7210)
  t264 = zext<?>(v7218)
  t265 = concat(0x0, ((v7239 == 1) ? 0x1 : 0x0))
  t266 = zext<?>(v7243)
  t267 = zext<?>(v7251)
  t268 = zext<?>(v7259)
  t269 = zext<?>(v7267)
  t270 = zext<?>(v7276)
  t271 = zext<?>(v7285)
  t272 = (v7286 << 0x30)
  t273 = (v7078 & v7301)
  t274 = (v7303 - v6905)
  t275 = (v7310 + v7294)
  t276 = (v7318 * v6885)
  t277 = (v7326 + v6905)
  t278 = (v7332 - v7330)
  t279 = (v7348 - v7330)
  t280 = (v7330 + v7344)
  t281 = (v7326 + v7344)
  t282 = (v7350 - v7344)
  t283 = (v7384 | v7386)
  t284 = -(v7366)
  t285 = (v7406 * v7388)
  t286 = (v7358 + v7414)
  t287 = (v7374 - v7414)
  t288 = (v7436 | v7438)
  t289 = (v7426 * v7440)
  t290 = (v7458 + v7418)
  t291 = (v7494 - v7485)
  t292 = (v7504 + v7496)
  t293 = (v7516 | v7386)
  t294 = (v7523 | v7434)
  t295 = (v7537 | v5523)
  t296 = concat(0x0, ((v7544 == 0) ? 0x1 : 0x0))
  t297 = zext<?>(v7562)
  t298 = (v7563 | v7382)
  t299 = (v7581 | v7530)
  t300 = (v7506 * v7588)
  t301 = (v7552 + v7595)
  t302 = (v7629 - v7622)
  t303 = (v7639 + v7631)
  t304 = (v7665 ^ v7661)
  t305 = (v7667 * v7661)
  t306 = (v7678 >> 0x3c)
  t307 = (v7687 >> 0x20)
  t308 = (v7689 >> (zext<64>(extract<7:0>(v7680)) & 0x3f))
  t309 = (v7641 * v7599)
  t310 = (v7659 + v7703)
  t311 = (v7696 ^ v7674)
  t312 = (v7739 * v7661)
  t313 = (v7752 ^ v7750)
  t314 = (v7756 * v7750)
  t315 = (v7767 >> 0x3c)
  t316 = (v7776 >> 0x20)
  t317 = (v7778 >> (zext<64>(extract<7:0>(v7769)) & 0x3f))
  t318 = (v7785 ^ v7763)
  t319 = (v7792 * v7750)
  t320 = (v7799 ^ v7746)
  t321 = (v7810 ^ v7803)
  t322 = (v7819 + v7812)
  t323 = (v7829 - v7663)
  t324 = (v7831 * v7707)
  t325 = (v7839 + v7663)
  t326 = zext<?>(v7880)
  t327 = zext<?>(v7883)
  t328 = zext<?>(v7891)
  t329 = zext<?>(v7894)
  t330 = (v7927 >> 0x18)
  t331 = zext<?>(v7936)
  t332 = zext<?>(v7939)
  t333 = concat(0x0, (((~(v7956) & ~(v7960)) == 1) ? 0x1 : 0x0))
  t334 = zext<?>(v7964)
  t335 = zext<?>(v7967)
  t336 = (v7968 << 0x18)
  t337 = (v7895 | v7978)
  t338 = zext<?>(v7992)
  t339 = (v7821 >> 0x30)
  t340 = zext<?>(v8027)
  t341 = concat(0x0, (((~(v8045) & ~(v8049)) == 1) ? 0x1 : 0x0))
  t342 = concat(0x0, ((v8065 == 1) ? 0x1 : 0x0))
  t343 = zext<?>(v8069)
  t344 = zext<?>(v8077)
  t345 = zext<?>(v8085)
  t346 = (v8086 << 0x30)
  t347 = (v7985 & v8101)
  t348 = (v8103 | v8094)
  t349 = (v8117 * v8110)
  t350 = (v8119 - v7862)
  t351 = (v8125 * v7560)
  t352 = (v8139 - v8133)
  t353 = (v8154 + v8146)
  t354 = (v8156 * v5673)
  t355 = (v8164 + v8133)
  t356 = (v8176 + v8168)
  t357 = (v7530 | v6280)
  t358 = -(v8168)
  t359 = (v8193 * v8186)
  t360 = (v8201 + v8178)
  t361 = zext<?>(v8215)
  t362 = zext<?>(v8218)
  t363 = (v8226 >> 0x18)
  t364 = zext<?>(v8237)
  t365 = zext<?>(v8240)
  t366 = zext<?>(v8248)
  t367 = zext<?>(v8253)
  t368 = concat(0x0, ((v8274 == 0) ? 0x1 : 0x0))
  t369 = concat(0x0, (((~(v8287) & ~(v8291)) == 1) ? 0x1 : 0x0))
  t370 = zext<?>(v8295)
  t371 = zext<?>(v8304)
  t372 = zext<?>(v8309)
  t373 = zext<?>(v8318)
  t374 = (v8319 << 0x18)
  t375 = zext<?>(v8336)
  t376 = zext<?>(v8339)
  t377 = (v8340 | v8329)
  t378 = zext<?>(v8354)
  t379 = zext<?>(v8362)
  t380 = concat(0x0, ((v8382 == 1) ? 0x1 : 0x0))
  t381 = zext<?>(v8386)
  t382 = concat(0x0, ((v8403 == 1) ? 0x1 : 0x0))
  t383 = zext<?>(v8411)
  t384 = zext<?>(v8419)
  t385 = zext<?>(v8428)
  t386 = concat(0x0, ((v8449 == 1) ? 0x1 : 0x0))
  t387 = zext<?>(v8453)
  t388 = concat(0x0, (((~(v8470) & ~(v8474)) == 1) ? 0x1 : 0x0))
  t389 = zext<?>(v8478)
  t390 = zext<?>(v8486)
  t391 = (v8487 << 0x30)
  t392 = (v8347 & v8502)
  t393 = (v8504 - v8511)
  t394 = (v8513 + v8495)
  t395 = (v8521 * v8529)
  t396 = (v8535 * v8511)
  t397 = (v8537 - v8531)
  t398 = (v8551 + v8531)
  t399 = (v8511 + v8555)
  t400 = (v8571 | v7440)
  t401 = -(v8555)
  t402 = (v8580 * v8573)
  t403 = (v8588 + v8563)
  t404 = (v8600 ^ v7803)
  t405 = (v8609 + v8602)
  t406 = zext<?>(v8621)
  t407 = zext<?>(v8630)
  t408 = (v8638 >> 0x18)
  t409 = concat(0x0, (((~(v8656) & ~(v8660)) == 1) ? 0x1 : 0x0))
  t410 = zext<?>(v8664)
  t411 = zext<?>(v8673)
  t412 = zext<?>(v8682)
  t413 = (v8674 << 0x18)
  t414 = (v8631 | v8690)
  t415 = (v8611 >> 0x30)
  t416 = zext<?>(v8711)
  t417 = concat(0x0, (((~(v8729) & ~(v8733)) == 1) ? 0x1 : 0x0))
  t418 = concat(0x0, ((v8838 == 1) ? 0x1 : 0x0))
  t419 = zext<?>(v8842)
  t420 = zext<?>(v8850)
  t421 = zext<?>(v8858)
  t422 = (v8697 & v8502)
  t423 = (v8859 << 0x30)
  t424 = (v8867 | v8874)
  t425 = (v8888 * v8881)
  t426 = (v8894 * v8881)
  t427 = (v8900 + v8896)
  t428 = (v8902 * v8529)
  t429 = (v8890 + v8910)
  t430 = (v8896 - v8910)
  t431 = (v8943 + v8922)
  t432 = (v8914 + v8967)
  t433 = (v8959 - v8967)
  t434 = (v8979 * v8573)
  t435 = (v8987 + v8971)
  t436 = zext<?>(v9012)
  t437 = (v9017 - v9013)
  t438 = (v9019 * v9027)
  t439 = (v9029 + v9013)
  t440 = (v9052 - v9054)
  t441 = (v9056 * v9027)
  t442 = (v9064 + v9054)
  t443 = (v9096 - v9089)
  t444 = (v9106 + v9098)
  t445 = (v9108 * v9027)
  t446 = (v9122 + v9116)
  t447 = zext<?>(v9200)
  t448 = concat(extract<63:8>(v9201), (((v6665 == 1) ? 0x1 : 0x0) & ((v6567 == 1) ? 0x1 : 0x0)))
  t449 = concat(extract<63:8>(v9201), ((((v6665 == 1) ? 0x1 : 0x0) & ((v6567 == 1) ? 0x1 : 0x0)) & 0x1))
  t450 = zext<?>(v9243)
  t451 = zext<?>(v9248)
  t452 = (v9235 | v9285)
  t453 = (v9287 | v9278)
  t454 = (v9294 | v9249)
  t455 = (v9181 * v9301)
  t456 = (v9301 * v9173)
  t457 = extract<127:64>((zext<?>(v9301) * 0x7e2789ee2371565e))
  t458 = (v9313 + v9308)
  t459 = (v9312 + v4163)
  t460 = (v9317 + zext<?>(v9327))
  t461 = (v9380 >> 0x2)
  t462 = (v9389 | v8549)
  t463 = (v9391 | v7388)
  t464 = (v9405 - v9382)
  t465 = (v9398 * v9407)
  t466 = zext<?>(v9419)
  t467 = (v9420 - v9382)
  t468 = (v9422 - v9415)
  t469 = (v9430 * v7440)
  t470 = (v9438 + v9415)
  t471 = (v9442 + v9382)
  t472 = (v9471 - v9469)
  t473 = (v9481 + v9473)
  t474 = (v9483 * v9491)
  t475 = (v9493 + v9469)
  t476 = (v9505 - v9497)
  t477 = (v9515 + v9519)
  t478 = (v9521 + v9497)
  t479 = (v9531 - v9523)
  t480 = (v9497 + v9519)
  t481 = (v9541 + v9515)
  t482 = (v9557 + v9549)
  t483 = (v9559 + v9569)
  t484 = (v9621 * v9623)
  t485 = (v9629 * v9623)
  t486 = (v9635 + v9631)
  t487 = (v9637 * v9491)
  t488 = (v9631 - v9645)
  t489 = (v9657 + v9649)
  t490 = (v9649 - v9667)
  t491 = (v9679 + v9671)
  t492 = (v9681 * v9285)
  t493 = (v9671 - v9689)
  t494 = (v9701 + v9693)
  t495 = (v9693 - v9711)
  t496 = (v9723 + v9715)
  t497 = (v9715 - v9733)
  t498 = (v9745 + v9737)
  t499 = (v9747 * v6824)
  t500 = (v9625 + v2970)
  t501 = (v9759 + v9645)
  t502 = (v9767 + v9667)
  t503 = (v9775 + v9689)
  t504 = (v9783 + v9711)
  t505 = (v9791 + v9733)
  t506 = (v9799 + v9755)
  t507 = (v9815 + v9807)
  t508 = (v9817 + v8737)
  t509 = zext<?>(v9913)
  t510 = extract<63:56>(v2048)
  t511 = extract<55:48>(v2048)
  t512 = extract<47:40>(v2048)
  t513 = extract<39:32>(v2048)
  t514 = extract<31:24>(v2048)
  t515 = extract<23:16>(v2048)
  t516 = extract<15:8>(v2048)
  t517 = extract<63:56>(v2050)
  t518 = extract<55:48>(v2050)
  t519 = extract<47:40>(v2050)
  t520 = extract<39:32>(v2050)
  t521 = extract<31:24>(v2050)
  t522 = extract<23:16>(v2050)
  t523 = extract<15:8>(v2050)
  t524 = extract<63:56>(v2054)
  t525 = extract<55:48>(v2054)
  t526 = extract<47:40>(v2054)
  t527 = extract<39:32>(v2054)
  t528 = extract<31:24>(v2054)
  t529 = extract<23:16>(v2054)
  t530 = extract<15:8>(v2054)
  t531 = extract<63:56>(v2058)
  t532 = extract<55:48>(v2058)
  t533 = extract<47:40>(v2058)
  t534 = extract<39:32>(v2058)
  t535 = extract<31:24>(v2058)
  t536 = extract<23:16>(v2058)
  t537 = extract<15:8>(v2058)
  t538 = extract<63:56>(v2056)
  t539 = extract<55:48>(v2056)
  t540 = extract<47:40>(v2056)
  t541 = extract<39:32>(v2056)
  t542 = extract<31:24>(v2056)
  t543 = extract<23:16>(v2056)
  t544 = extract<15:8>(v2056)
  t545 = extract<63:56>(v2051)
  t546 = extract<55:48>(v2051)
  t547 = extract<47:40>(v2051)
  t548 = extract<39:32>(v2051)
  t549 = extract<31:24>(v2051)
  t550 = extract<23:16>(v2051)
  t551 = extract<15:8>(v2051)
  t552 = extract<63:56>(v2053)
  t553 = extract<55:48>(v2053)
  t554 = extract<47:40>(v2053)
  t555 = extract<39:32>(v2053)
  t556 = extract<31:24>(v2053)
  t557 = extract<23:16>(v2053)
  t558 = extract<15:8>(v2053)
  t559 = extract<63:56>(v2055)
  t560 = extract<55:48>(v2055)
  t561 = extract<47:40>(v2055)
  t562 = extract<39:32>(v2055)
  t563 = extract<31:24>(v2055)
  t564 = extract<23:16>(v2055)
  t565 = extract<15:8>(v2055)
  t566 = extract<63:56>(v2057)
  t567 = extract<55:48>(v2057)
  t568 = extract<47:40>(v2057)
  t569 = extract<39:32>(v2057)
  t570 = extract<31:24>(v2057)
  t571 = extract<23:16>(v2057)
  t572 = extract<15:8>(v2057)
  t573 = extract<63:56>(v2403)
  t574 = extract<55:48>(v2403)
  t575 = extract<47:40>(v2403)
  t576 = extract<39:32>(v2403)
  t577 = extract<31:24>(v2403)
  t578 = extract<23:16>(v2403)
  t579 = extract<15:8>(v2403)
  t580 = extract<63:56>(v2059)
  t581 = extract<55:48>(v2059)
  t582 = extract<47:40>(v2059)
  t583 = extract<39:32>(v2059)
  t584 = extract<31:24>(v2059)
  t585 = extract<23:16>(v2059)
  t586 = extract<15:8>(v2059)
  t587 = extract<63:56>(v2049)
  t588 = extract<55:48>(v2049)
  t589 = extract<47:40>(v2049)
  t590 = extract<39:32>(v2049)
  t591 = extract<31:24>(v2049)
  t592 = extract<23:16>(v2049)
  t593 = extract<15:8>(v2049)
  t594 = extract<63:56>(v2805)
  t595 = extract<55:48>(v2805)
  t596 = extract<47:40>(v2805)
  t597 = extract<39:32>(v2805)
  t598 = extract<31:24>(v2805)
  t599 = extract<23:16>(v2805)
  t600 = extract<15:8>(v2805)
  t601 = extract<63:56>(v2818)
  t602 = extract<55:48>(v2818)
  t603 = extract<47:40>(v2818)
  t604 = extract<39:32>(v2818)
  t605 = extract<31:24>(v2818)
  t606 = extract<23:16>(v2818)
  t607 = extract<15:8>(v2818)
  t608 = extract<63:56>(v2944)
  t609 = extract<55:48>(v2944)
  t610 = extract<47:40>(v2944)
  t611 = extract<39:32>(v2944)
  t612 = extract<31:24>(v2944)
  t613 = extract<23:16>(v2944)
  t614 = extract<15:8>(v2944)
  t615 = extract<63:56>(v2957)
  t616 = extract<55:48>(v2957)
  t617 = extract<47:40>(v2957)
  t618 = extract<39:32>(v2957)
  t619 = extract<31:24>(v2957)
  t620 = extract<23:16>(v2957)
  t621 = extract<15:8>(v2957)
  t622 = extract<63:56>(v2983)
  t623 = extract<55:48>(v2983)
  t624 = extract<47:40>(v2983)
  t625 = extract<39:32>(v2983)
  t626 = extract<31:24>(v2983)
  t627 = extract<23:16>(v2983)
  t628 = extract<15:8>(v2983)
  t629 = extract<63:56>(v3009)
  t630 = extract<55:48>(v3009)
  t631 = extract<47:40>(v3009)
  t632 = extract<39:32>(v3009)
  t633 = extract<31:24>(v3009)
  t634 = extract<23:16>(v3009)
  t635 = extract<15:8>(v3009)
  t636 = extract<63:56>(v3022)
  t637 = extract<55:48>(v3022)
  t638 = extract<47:40>(v3022)
  t639 = extract<39:32>(v3022)
  t640 = extract<31:24>(v3022)
  t641 = extract<23:16>(v3022)
  t642 = extract<15:8>(v3022)
  t643 = extract<63:56>(v3035)
  t644 = extract<55:48>(v3035)
  t645 = extract<47:40>(v3035)
  t646 = extract<39:32>(v3035)
  t647 = extract<31:24>(v3035)
  t648 = extract<23:16>(v3035)
  t649 = extract<15:8>(v3035)
  t650 = extract<63:56>(v3048)
  t651 = extract<55:48>(v3048)
  t652 = extract<47:40>(v3048)
  t653 = extract<39:32>(v3048)
  t654 = extract<31:24>(v3048)
  t655 = extract<23:16>(v3048)
  t656 = extract<15:8>(v3048)
  t657 = extract<63:56>(v3087)
  t658 = extract<55:48>(v3087)
  t659 = extract<47:40>(v3087)
  t660 = extract<39:32>(v3087)
  t661 = extract<31:24>(v3087)
  t662 = extract<23:16>(v3087)
  t663 = extract<15:8>(v3087)
  t664 = extract<63:56>(v3855)
  t665 = extract<55:48>(v3855)
  t666 = extract<47:40>(v3855)
  t667 = extract<39:32>(v3855)
  t668 = extract<31:24>(v3855)
  t669 = extract<23:16>(v3855)
  t670 = extract<15:8>(v3855)
  t671 = extract<63:56>(v3969)
  t672 = extract<55:48>(v3969)
  t673 = extract<47:40>(v3969)
  t674 = extract<39:32>(v3969)
  t675 = extract<31:24>(v3969)
  t676 = extract<23:16>(v3969)
  t677 = extract<15:8>(v3969)
  t678 = extract<63:56>(v4738)
  t679 = extract<55:48>(v4738)
  t680 = extract<47:40>(v4738)
  t681 = extract<39:32>(v4738)
  t682 = extract<31:24>(v4738)
  t683 = extract<23:16>(v4738)
  t684 = extract<15:8>(v4738)
  t685 = extract<63:56>(v4818)
  t686 = extract<55:48>(v4818)
  t687 = extract<47:40>(v4818)
  t688 = extract<39:32>(v4818)
  t689 = extract<31:24>(v4818)
  t690 = extract<23:16>(v4818)
  t691 = extract<15:8>(v4818)
  t692 = extract<63:56>(v4914)
  t693 = extract<55:48>(v4914)
  t694 = extract<47:40>(v4914)
  t695 = extract<39:32>(v4914)
  t696 = extract<31:24>(v4914)
  t697 = extract<23:16>(v4914)
  t698 = extract<15:8>(v4914)
  t699 = (extract<31:0>(v4934) & extract<31:0>(v4850))
  t700 = extract<63:56>(v4944)
  t701 = extract<55:48>(v4944)
  t702 = extract<47:40>(v4944)
  t703 = extract<39:32>(v4944)
  t704 = extract<31:24>(v4936)
  t705 = extract<23:16>(v4936)
  t706 = extract<15:8>(v4936)
  t707 = extract<63:56>(v5086)
  t708 = extract<55:48>(v5086)
  t709 = extract<47:40>(v5086)
  t710 = extract<39:32>(v5086)
  t711 = extract<31:24>(v5086)
  t712 = extract<23:16>(v5086)
  t713 = extract<15:8>(v5086)
  t714 = extract<63:56>(v5248)
  t715 = extract<55:48>(v5248)
  t716 = extract<47:40>(v5248)
  t717 = extract<39:32>(v5248)
  t718 = extract<31:24>(v5248)
  t719 = extract<23:16>(v5248)
  t720 = extract<15:8>(v5248)
  t721 = extract<63:56>(v5322)
  t722 = extract<55:48>(v5322)
  t723 = extract<47:40>(v5322)
  t724 = extract<39:32>(v5322)
  t725 = extract<31:24>(v5322)
  t726 = extract<23:16>(v5322)
  t727 = extract<15:8>(v5322)
  t728 = extract<63:56>(v5487)
  t729 = extract<55:48>(v5487)
  t730 = extract<47:40>(v5487)
  t731 = extract<39:32>(v5487)
  t732 = extract<31:24>(v5487)
  t733 = extract<23:16>(v5487)
  t734 = extract<15:8>(v5487)
  t735 = extract<63:56>(v5523)
  t736 = extract<55:48>(v5523)
  t737 = extract<47:40>(v5523)
  t738 = extract<39:32>(v5523)
  t739 = extract<31:24>(v5523)
  t740 = extract<23:16>(v5523)
  t741 = extract<15:8>(v5523)
  t742 = extract<63:56>(v5612)
  t743 = extract<55:48>(v5612)
  t744 = extract<47:40>(v5612)
  t745 = extract<39:32>(v5612)
  t746 = extract<31:24>(v5612)
  t747 = extract<23:16>(v5612)
  t748 = extract<15:8>(v5612)
  t749 = (extract<31:0>(v5630) & extract<31:0>(v5541))
  t750 = extract<63:56>(v5673)
  t751 = extract<55:48>(v5673)
  t752 = extract<47:40>(v5673)
  t753 = extract<39:32>(v5673)
  t754 = extract<31:24>(v5672)
  t755 = extract<23:16>(v5672)
  t756 = extract<15:8>(v5672)
  t757 = extract<63:56>(v5704)
  t758 = extract<55:48>(v5704)
  t759 = extract<47:40>(v5704)
  t760 = extract<39:32>(v5704)
  t761 = extract<31:24>(v5704)
  t762 = extract<23:16>(v5704)
  t763 = extract<15:8>(v5704)
  t764 = extract<63:56>(v6125)
  t765 = extract<55:48>(v6125)
  t766 = extract<47:40>(v6125)
  t767 = extract<39:32>(v6125)
  t768 = extract<31:24>(v6125)
  t769 = extract<23:16>(v6125)
  t770 = extract<15:8>(v6125)
  t771 = (extract<31:0>(v6065) & 0x1)
  t772 = extract<63:56>(v6228)
  t773 = extract<55:48>(v6228)
  t774 = extract<47:40>(v6228)
  t775 = extract<39:32>(v6228)
  t776 = extract<31:24>(v6227)
  t777 = extract<23:16>(v6227)
  t778 = extract<15:8>(v6227)
  t779 = (v6462 - v6469)
  t780 = (v6552 - v6559)
  t781 = ((v6567 == 1) ? 0x1 : 0x0)
  t782 = extract<31:0>(v6488)
  t783 = (v6643 - v6650)
  t784 = extract<31:0>(v6667)
  t785 = ((v6665 == 1) ? 0x1 : 0x0)
  t786 = ((((v6484 == 1) ? 0x1 : 0x0) & ((v6567 == 1) ? 0x1 : 0x0)) & 0x1)
  t787 = zext<?>(v6819)
  t788 = (v6820 & v6669)
  t789 = extract<63:56>(v6824)
  t790 = extract<55:48>(v6824)
  t791 = extract<47:40>(v6824)
  t792 = extract<39:32>(v6824)
  t793 = extract<31:24>(v6823)
  t794 = extract<23:16>(v6823)
  t795 = extract<15:8>(v6823)
  t796 = extract<63:56>(v6846)
  t797 = extract<55:48>(v6846)
  t798 = extract<47:40>(v6846)
  t799 = extract<39:32>(v6846)
  t800 = extract<31:24>(v6846)
  t801 = extract<23:16>(v6846)
  t802 = extract<15:8>(v6846)
  t803 = extract<63:56>(v6885)
  t804 = extract<55:48>(v6885)
  t805 = extract<47:40>(v6885)
  t806 = extract<39:32>(v6885)
  t807 = extract<31:24>(v6885)
  t808 = extract<23:16>(v6885)
  t809 = extract<15:8>(v6885)
  t810 = extract<31:0>(v6905)
  t811 = (v6907 & 0xbfd82)
  t812 = (v6910 + v6910)
  t813 = extract<31:0>((v6905 + v6903))
  t814 = (v6927 & 0xffffff)
  t815 = -(v6918)
  t816 = (v6940 + extract<31:0>(v6905))
  t817 = (v6949 + 0xbfd82)
  t818 = (v6958 & 0xffffff)
  t819 = (extract<31:0>(v6986) & 0xffe6a4f6)
  t820 = (v6932 - 0xbfd82)
  t821 = (v6967 - v6932)
  t822 = (extract<31:0>(v6977) + extract<31:0>(v7016))
  t823 = extract<31:0>((v7036 + v7044))
  t824 = (v7046 - v6993)
  t825 = (v7051 - extract<31:0>(v7033))
  t826 = (v7046 & 0xffffff)
  t827 = (v7060 & 0xffffff)
  t828 = (extract<31:0>(v7112) & 0x5c0c)
  t829 = (v7035 & 0xffffff)
  t830 = (extract<31:0>(v7141) & extract<31:0>(v7016))
  t831 = (v7085 - 0x73527b)
  t832 = (extract<31:0>(v7166) | v7143)
  t833 = (v7093 - v7085)
  t834 = extract<63:56>(v7195)
  t835 = extract<55:48>(v7195)
  t836 = extract<47:40>(v7195)
  t837 = extract<39:32>(v7195)
  t838 = extract<31:24>(v7195)
  t839 = extract<23:16>(v7195)
  t840 = extract<15:8>(v7195)
  t841 = (v6993 | extract<31:0>(v7033))
  t842 = -(v7210)
  t843 = (v7218 & 0xffffff)
  t844 = (extract<31:0>(v7241) & extract<31:0>(v7033))
  t845 = (v7243 | extract<31:0>(v7191))
  t846 = (v7251 | v7119)
  t847 = (v7168 + extract<31:0>(v7103))
  t848 = (v7267 - v7259)
  t849 = (v7276 + 0xffffae06)
  t850 = extract<63:56>(v7388)
  t851 = extract<55:48>(v7388)
  t852 = extract<47:40>(v7388)
  t853 = extract<39:32>(v7388)
  t854 = extract<31:24>(v7388)
  t855 = extract<23:16>(v7388)
  t856 = extract<15:8>(v7388)
  t857 = extract<63:56>(v7440)
  t858 = extract<55:48>(v7440)
  t859 = extract<47:40>(v7440)
  t860 = extract<39:32>(v7440)
  t861 = extract<31:24>(v7440)
  t862 = extract<23:16>(v7440)
  t863 = extract<15:8>(v7440)
  t864 = extract<63:56>(v7462)
  t865 = extract<55:48>(v7462)
  t866 = extract<47:40>(v7462)
  t867 = extract<39:32>(v7462)
  t868 = extract<31:24>(v7462)
  t869 = extract<23:16>(v7462)
  t870 = extract<15:8>(v7462)
  t871 = (extract<31:0>(v7548) & v4936)
  t872 = extract<63:56>(v7563)
  t873 = extract<55:48>(v7563)
  t874 = extract<47:40>(v7563)
  t875 = extract<39:32>(v7563)
  t876 = extract<31:24>(v7562)
  t877 = extract<23:16>(v7562)
  t878 = extract<15:8>(v7562)
  t879 = extract<63:56>(v7601)
  t880 = extract<55:48>(v7601)
  t881 = extract<47:40>(v7601)
  t882 = extract<39:32>(v7601)
  t883 = extract<31:24>(v7601)
  t884 = extract<23:16>(v7601)
  t885 = extract<15:8>(v7601)
  t886 = extract<63:56>(v7599)
  t887 = extract<55:48>(v7599)
  t888 = extract<47:40>(v7599)
  t889 = extract<39:32>(v7599)
  t890 = extract<31:24>(v7599)
  t891 = extract<23:16>(v7599)
  t892 = extract<15:8>(v7599)
  t893 = extract<63:56>(v7720)
  t894 = extract<55:48>(v7720)
  t895 = extract<47:40>(v7720)
  t896 = extract<39:32>(v7720)
  t897 = extract<31:24>(v7720)
  t898 = extract<23:16>(v7720)
  t899 = extract<15:8>(v7720)
  t900 = extract<63:56>(v7843)
  t901 = extract<55:48>(v7843)
  t902 = extract<47:40>(v7843)
  t903 = extract<39:32>(v7843)
  t904 = extract<31:24>(v7843)
  t905 = extract<23:16>(v7843)
  t906 = extract<15:8>(v7843)
  t907 = extract<31:0>(v7821)
  t908 = (v7880 & 0xffffff)
  t909 = extract<31:0>((v7821 + v7862))
  t910 = (v7891 & 0xffffff)
  t911 = extract<31:0>(v7929)
  t912 = (v7936 & 0xffffff)
  t913 = (v7883 - v7894)
  t914 = extract<31:0>((v7962 + v7904))
  t915 = (extract<31:0>(v7929) + v7964)
  t916 = (v7967 & 0xffffff)
  t917 = extract<31:0>(v8020)
  t918 = (v7939 - v7992)
  t919 = (v7964 & 0xffffff)
  t920 = (extract<31:0>(v8067) & extract<31:0>(v7962))
  t921 = (v8069 | extract<31:0>(v8051))
  t922 = (v8077 + v8027)
  t923 = extract<31:0>(v8213)
  t924 = (v8215 & 0xffffff)
  t925 = extract<31:0>(v8228)
  t926 = (v8237 | 0xfff)
  t927 = extract<31:0>((0xffffffffffffffff + v7754))
  t928 = (v8248 & 0xffffff)
  t929 = (v8253 - 0xffffff)
  t930 = (v8218 - v8253)
  t931 = (extract<31:0>(v8228) + extract<31:0>(v8276))
  t932 = extract<31:0>((v8296 + v8235))
  t933 = (v8304 - v8240)
  t934 = (v8309 - extract<31:0>(v8293))
  t935 = extract<31:0>(v8251)
  t936 = (v8336 & 0xffffff)
  t937 = (v8304 & 0xffffff)
  t938 = (v8318 & 0xffffff)
  t939 = (v8295 & 0xffffff)
  t940 = (extract<31:0>(v8384) & extract<31:0>(v8276))
  t941 = (v8354 - 0xfff)
  t942 = (extract<31:0>(v8409) | v8386)
  t943 = (v8240 + extract<31:0>(v8293))
  t944 = -(v8419)
  t945 = (v8428 & 0xfff001)
  t946 = (extract<31:0>(v8451) & extract<31:0>(v8293))
  t947 = (v8362 - v8354)
  t948 = (extract<31:0>(v8476) | v8453)
  t949 = (v8411 - v8478)
  t950 = (0x1ff000 + extract<31:0>(v8611))
  t951 = (v8621 & 0xffffff)
  t952 = (0x1ff000 - v8630)
  t953 = (extract<31:0>(v8640) + extract<31:0>(v8662))
  t954 = (0x7fff00 + v8664)
  t955 = (0xffffff & v8673)
  t956 = extract<31:0>(v8704)
  t957 = (0x7fff00 - v8682)
  t958 = extract<63:56>(v8737)
  t959 = extract<55:48>(v8737)
  t960 = extract<47:40>(v8737)
  t961 = extract<39:32>(v8737)
  t962 = extract<31:24>(v8737)
  t963 = extract<23:16>(v8737)
  t964 = extract<15:8>(v8737)
  t965 = extract<63:56>(v8750)
  t966 = extract<55:48>(v8750)
  t967 = extract<47:40>(v8750)
  t968 = extract<39:32>(v8750)
  t969 = extract<31:24>(v8750)
  t970 = extract<23:16>(v8750)
  t971 = extract<15:8>(v8750)
  t972 = extract<63:56>(v8763)
  t973 = extract<55:48>(v8763)
  t974 = extract<47:40>(v8763)
  t975 = extract<39:32>(v8763)
  t976 = extract<31:24>(v8763)
  t977 = extract<23:16>(v8763)
  t978 = extract<15:8>(v8763)
  t979 = extract<63:56>(v8776)
  t980 = extract<55:48>(v8776)
  t981 = extract<47:40>(v8776)
  t982 = extract<39:32>(v8776)
  t983 = extract<31:24>(v8776)
  t984 = extract<23:16>(v8776)
  t985 = extract<15:8>(v8776)
  t986 = extract<63:56>(v8789)
  t987 = extract<55:48>(v8789)
  t988 = extract<47:40>(v8789)
  t989 = extract<39:32>(v8789)
  t990 = extract<31:24>(v8789)
  t991 = extract<23:16>(v8789)
  t992 = extract<15:8>(v8789)
  t993 = extract<63:56>(v8205)
  t994 = extract<55:48>(v8205)
  t995 = extract<47:40>(v8205)
  t996 = extract<39:32>(v8205)
  t997 = extract<31:24>(v8205)
  t998 = extract<23:16>(v8205)
  t999 = extract<15:8>(v8205)
  t1000 = extract<63:56>(v8592)
  t1001 = extract<55:48>(v8592)
  t1002 = extract<47:40>(v8592)
  t1003 = extract<39:32>(v8592)
  t1004 = extract<31:24>(v8592)
  t1005 = extract<23:16>(v8592)
  t1006 = extract<15:8>(v8592)
  t1007 = (v8664 & 0xffffff)
  t1008 = (extract<31:0>(v8840) & extract<31:0>(v8662))
  t1009 = (v8842 | extract<31:0>(v8824))
  t1010 = (v8850 + v8711)
  t1011 = extract<63:56>(v8991)
  t1012 = extract<55:48>(v8991)
  t1013 = extract<47:40>(v8991)
  t1014 = extract<39:32>(v8991)
  t1015 = extract<31:24>(v8991)
  t1016 = extract<23:16>(v8991)
  t1017 = extract<15:8>(v8991)
  t1018 = extract<31:0>(v9010)
  t1019 = extract<63:56>(v9033)
  t1020 = extract<55:48>(v9033)
  t1021 = extract<47:40>(v9033)
  t1022 = extract<39:32>(v9033)
  t1023 = extract<31:24>(v9033)
  t1024 = extract<23:16>(v9033)
  t1025 = extract<15:8>(v9033)
  t1026 = extract<63:56>(v9068)
  t1027 = extract<55:48>(v9068)
  t1028 = extract<47:40>(v9068)
  t1029 = extract<39:32>(v9068)
  t1030 = extract<31:24>(v9068)
  t1031 = extract<23:16>(v9068)
  t1032 = extract<15:8>(v9068)
  t1033 = extract<63:56>(v9130)
  t1034 = extract<55:48>(v9130)
  t1035 = extract<47:40>(v9130)
  t1036 = extract<39:32>(v9130)
  t1037 = extract<31:24>(v9130)
  t1038 = extract<23:16>(v9130)
  t1039 = extract<15:8>(v9130)
  t1040 = ((((v6665 == 1) ? 0x1 : 0x0) & ((v6567 == 1) ? 0x1 : 0x0)) & 0x1)
  t1041 = zext<?>(v9242)
  t1042 = (extract<31:0>(v9246) & v9243)
  t1043 = extract<63:56>(v9325)
  t1044 = extract<55:48>(v9325)
  t1045 = extract<47:40>(v9325)
  t1046 = extract<39:32>(v9325)
  t1047 = extract<31:24>(v9325)
  t1048 = extract<23:16>(v9325)
  t1049 = extract<15:8>(v9325)
  t1050 = extract<63:56>(v9333)
  t1051 = extract<55:48>(v9333)
  t1052 = extract<47:40>(v9333)
  t1053 = extract<39:32>(v9333)
  t1054 = extract<31:24>(v9333)
  t1055 = extract<23:16>(v9333)
  t1056 = extract<15:8>(v9333)
  t1057 = extract<31:0>(v9015)
  t1058 = extract<63:56>(v9450)
  t1059 = extract<55:48>(v9450)
  t1060 = extract<47:40>(v9450)
  t1061 = extract<39:32>(v9450)
  t1062 = extract<31:24>(v9450)
  t1063 = extract<23:16>(v9450)
  t1064 = extract<15:8>(v9450)
  t1065 = extract<63:56>(v9573)
  t1066 = extract<55:48>(v9573)
  t1067 = extract<47:40>(v9573)
  t1068 = extract<39:32>(v9573)
  t1069 = extract<31:24>(v9573)
  t1070 = extract<23:16>(v9573)
  t1071 = extract<15:8>(v9573)
  t1072 = concat(v9353, v9354, v9355, v9356, v9357, v9358, v9359, v9360, v9342, v9343, v9344, v9345, v9346, v9347, v9348, v9349)
  t1073 = extract<7:0>(v9891)
  t1074 = (0x2 * extract<7:0>(v9891))
  t1075 = (0x3 * extract<7:0>(v9891))
  t1076 = (0x4 * extract<7:0>(v9891))
  t1077 = (0x5 * extract<7:0>(v9891))
  t1078 = (0x6 * extract<7:0>(v9891))
  t1079 = (0x7 * extract<7:0>(v9891))
  t1080 = (0x8 * extract<7:0>(v9891))
  t1081 = (0x9 * extract<7:0>(v9891))
  t1082 = (0xa * extract<7:0>(v9891))
  t1083 = (0xb * extract<7:0>(v9891))
  t1084 = (0xc * extract<7:0>(v9891))
  t1085 = (0xd * extract<7:0>(v9891))
  t1086 = (0xe * extract<7:0>(v9891))
  t1087 = (0xf * extract<7:0>(v9891))
  t1088 = (0x10 * extract<7:0>(v9891))
  t1089 = (0x11 * extract<7:0>(v9891))
  t1090 = (0x12 * extract<7:0>(v9891))
  t1091 = (0x13 * extract<7:0>(v9891))
  t1092 = (0x14 * extract<7:0>(v9891))
  t1093 = (0x15 * extract<7:0>(v9891))
  t1094 = (0x16 * extract<7:0>(v9891))
  t1095 = (0x17 * extract<7:0>(v9891))
  t1096 = (0x18 * extract<7:0>(v9891))
  t1097 = (0x19 * extract<7:0>(v9891))
  t1098 = (0x1a * extract<7:0>(v9891))
  t1099 = (0x1b * extract<7:0>(v9891))
  t1100 = (0x1c * extract<7:0>(v9891))
  t1101 = (0x1d * extract<7:0>(v9891))
  t1102 = (0x1e * extract<7:0>(v9891))
  t1103 = (0x1f * extract<7:0>(v9891))
  t1104 = (0x20 * extract<7:0>(v9891))
  t1105 = (0x21 * extract<7:0>(v9891))
  t1106 = (0x22 * extract<7:0>(v9891))
  t1107 = (0x23 * extract<7:0>(v9891))
  t1108 = (0x24 * extract<7:0>(v9891))
  t1109 = (0x25 * extract<7:0>(v9891))
  t1110 = (0x26 * extract<7:0>(v9891))
  t1111 = (0x27 * extract<7:0>(v9891))
  t1112 = (0x28 * extract<7:0>(v9891))
  t1113 = (0x29 * extract<7:0>(v9891))
  t1114 = (0x2a * extract<7:0>(v9891))
  t1115 = (0x2b * extract<7:0>(v9891))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14242fefd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14171fab5: mov rbp, rsp
    rbp = v2770;

    // 0x14171fabf: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14171faca: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14171fad6: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14171fae2: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14171faea: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14171fb23: mov r11, rsi
    r11 = v2875;

    // 0x14171fb30: mov rcx, rdx
    rcx = v2881;

    // 0x14171fb33: mov r15, rdx
    r15 = v2881;

    // 0x14171fb4f: imul rdx, rsi
    rdx = v2903;

    // 0x14171fb59: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2054;

    // 0x14171fb62: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x14171fb71: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14171fb80: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14171fb8f: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x14171fb9e: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14171fbad: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14171fbbc: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14171fbcb: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x14171fbf8: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14171fc22: mov rcx, r15
    rcx = v2891;

    // 0x14171fc35: imul rdx, r11
    rdx = v3134;

    // 0x14171fc5a: mov rcx, r15
    rcx = v2891;

    // 0x14171fc6d: imul rdx, r11
    rdx = v3196;

    // 0x14171fc92: mov rcx, r15
    rcx = v2891;

    // 0x14171fca5: imul rdx, r11
    rdx = v3258;

    // 0x14171fcca: mov rcx, r15
    rcx = v2891;

    // 0x14171fcdd: imul rdx, r11
    rdx = v3320;

    // 0x14171fd02: mov rdx, r15
    rdx = v2891;

    // 0x14171fd05: mov rax, r15
    rax = v2891;

    // 0x14171fd1f: imul rcx, r11
    rcx = v3384;

    // 0x14171fd36: mov rax, rdx
    rax = v3370;

    // 0x14171fd4d: imul rcx, r11
    rcx = v3455;

    // 0x14171fd68: mov rax, rdx
    rax = v3370;

    // 0x14171fda7: mov r10, r13
    r10 = v3553;

    // 0x14171fdaa: xor r10, rax
    r10 = v3555;

    // 0x14171fdb1: mov rcx, r10
    rcx = v3566;

    // 0x14171fdb8: mov rdx, r10
    rdx = v3566;

    // 0x14171fdcc: mov rbx, r13
    rbx = v3553;

    // 0x14171fdcf: xor rbx, r11
    rbx = v3595;

    // 0x14171fdd6: mov rcx, rbx
    rcx = v3606;

    // 0x14171fde4: mov r12, rbx
    r12 = v3606;

    // 0x14171fdeb: shr r12, cl
    r12 = v3632;

    // 0x14171fdf5: mov rcx, rdx
    rcx = v3653;

    // 0x14171fdff: imul rsi, qword ptr [rbp - 0xd0]
    rsi = v3515;

    // 0x14171fe41: mov r11, rdx
    r11 = v3736;

    // 0x14171fe54: mov r10, rax
    r10 = v3756;

    // 0x14171fe5e: mov rsi, rcx
    rsi = v3657;

    // 0x14171fe84: mov rax, r13
    rax = v3553;

    // 0x14171fe87: xor rax, rbx
    rax = v3802;

    // 0x14171fe8e: mov rcx, rax
    rcx = v3824;

    // 0x14171fe95: mov r12, rax
    r12 = v3824;

    // 0x14171fea9: mov r9, qword ptr [rbp - 0x108]
    r9 = v3022;

    // 0x14171fed4: mov r9, rcx
    r9 = v3914;

    // 0x14171fee8: xor r13, rax
    r13 = v3929;

    // 0x14171feef: mov rcx, r13
    rcx = v3938;

    // 0x14171fef6: mov rbx, r13
    rbx = v3938;

    // 0x14171ff0a: mov r12, qword ptr [rbp - 0x110]
    r12 = v3035;

    // 0x14171ff49: imul rcx, rax
    rcx = v4039;

    // 0x14171ff4d: mov r8, rax
    r8 = v4032;

    // 0x14171ff63: mov r15, qword ptr [rbp - 0x100]
    r15 = v3706;

    // 0x14171ff6a: mov rax, qword ptr [rbp - 0x38]
    rax = v3534;

    // 0x14171ff6e: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3670;

    // 0x14171ff7f: mov r9, rsi
    r9 = v4064;

    // 0x14171ff82: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3370;

    // 0x14171ff8f: imul rdx, rax
    rdx = v4104;

    // 0x141720010: imul rsi, r8
    rsi = v4247;

    // 0x141720014: mov r12, r8
    r12 = v4045;

    // 0x14172001a: imul rdx, rax
    rdx = v4274;

    // 0x14172001e: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2831;

    // 0x14172002b: mov r10, r14
    r10 = v2833;

    // 0x141720055: mov rax, r11
    rax = v3744;

    // 0x141720075: mov r8, qword ptr [rbp - 0xe0]
    r8 = v2970;

    // 0x14172007c: mov r11, r8
    r11 = v4378;

    // 0x141720082: mov rsi, r11
    rsi = v4382;

    // 0x14172009b: imul rdx, r12
    rdx = v4361;

    // 0x14172009f: mov r13, r12
    r13 = v4272;

    // 0x1417200a9: mov r14, qword ptr [rbp - 0xd0]
    r14 = v2877;

    // 0x1417200b0: imul rbx, r14
    rbx = v4443;

    // 0x1417200ce: mov rdx, r8
    rdx = v4378;

    // 0x1417200de: imul rcx, r9
    rcx = v4477;

    // 0x1417200f2: mov r8, r10
    r8 = v4312;

    // 0x14172010c: imul rcx, r14
    rcx = v4563;

    // 0x141720110: mov r10, r14
    r10 = v4451;

    // 0x141720124: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2911;

    // 0x14172012b: imul rcx, r9
    rcx = v4600;

    // 0x14172012f: mov rax, qword ptr [rcx + r12]
    rax = t1;

    // 0x141720141: mov rax, qword ptr [rbp - 0xc0]
    rax = v2818;

    // 0x141720148: mov r9, rax
    r9 = v4627;

    // 0x14172014b: xor r9, rdi
    r9 = t2;

    // 0x14172014e: imul r9, rdi
    r9 = t3;

    // 0x141720152: mov rcx, r9
    rcx = v4638;

    // 0x141720155: shr rcx, 0x3c
    rcx = t4;

    // 0x141720159: mov rdx, r9
    rdx = v4638;

    // 0x14172015c: shr rdx, 0x20
    rdx = t5;

    // 0x141720160: shr rdx, cl
    rdx = t6;

    // 0x14172016d: mov rbx, rax
    rbx = v4627;

    // 0x141720170: xor rbx, rsi
    rbx = t7;

    // 0x141720173: imul rbx, rsi
    rbx = t8;

    // 0x141720177: mov rcx, rbx
    rcx = v4678;

    // 0x14172017a: shr rcx, 0x3c
    rcx = t9;

    // 0x14172017e: mov r14, rbx
    r14 = v4678;

    // 0x141720181: shr r14, 0x20
    r14 = t10;

    // 0x141720185: shr r14, cl
    r14 = t11;

    // 0x141720188: xor rdx, r9
    rdx = t12;

    // 0x14172018b: imul rdx, rdi
    rdx = t13;

    // 0x14172018f: xor r14, rbx
    r14 = t14;

    // 0x141720192: imul r14, rsi
    r14 = t15;

    // 0x141720196: xor rdx, r14
    rdx = t16;

    // 0x1417201a3: xor rcx, rdx
    rcx = t17;

    // 0x1417201a6: mov r9, rcx
    r9 = v4738;

    // 0x1417201ba: mov rsi, rax
    rsi = v4627;

    // 0x1417201bd: xor rsi, rdx
    rsi = t18;

    // 0x1417201c0: imul rsi, rdx
    rsi = t19;

    // 0x1417201c4: mov rcx, rsi
    rcx = v4769;

    // 0x1417201c7: shr rcx, 0x3c
    rcx = t20;

    // 0x1417201cb: mov rdi, rsi
    rdi = v4769;

    // 0x1417201ce: shr rdi, 0x20
    rdi = t21;

    // 0x1417201d2: shr rdi, cl
    rdi = t22;

    // 0x1417201d5: xor rdi, rsi
    rdi = t23;

    // 0x1417201d8: imul rdi, rdx
    rdi = t24;

    // 0x1417201dc: xor rdi, r14
    rdi = t25;

    // 0x1417201e9: xor rcx, rdi
    rcx = t26;

    // 0x1417201f5: or rcx, r9
    rcx = t27;

    // 0x1417201f8: sete dl
    rdx = t28;

    // 0x141720205: mov rdi, rax
    rdi = v4627;

    // 0x141720208: mov rbx, rax
    rbx = v4627;

    // 0x14172020b: xor rdi, rsi
    rdi = t29;

    // 0x14172020e: imul rdi, rsi
    rdi = t30;

    // 0x141720212: mov rcx, rdi
    rcx = v4865;

    // 0x141720215: shr rcx, 0x3c
    rcx = t31;

    // 0x141720219: mov r9, rdi
    r9 = v4865;

    // 0x14172021c: shr r9, 0x20
    r9 = t32;

    // 0x141720220: shr r9, cl
    r9 = t33;

    // 0x141720223: xor r9, rdi
    r9 = t34;

    // 0x141720226: imul r9, rsi
    r9 = t35;

    // 0x14172022a: xor r9, r14
    r9 = t36;

    // 0x141720237: xor rax, r9
    rax = t37;

    // 0x141720246: sete al
    rax = t38;

    // 0x141720249: and eax, edx
    rax = t39;

    // 0x14172024b: mov rsi, rax
    rsi = v4937;

    // 0x14172025b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3744;

    // 0x141720269: mov rdi, rdx
    rdi = v4959;

    // 0x141720279: imul r9, rax
    r9 = t40;

    // 0x14172027d: mov r15, rax
    r15 = v4937;

    // 0x141720284: imul rdx, r13
    rdx = v4971;

    // 0x141720288: sub rcx, r9
    rcx = t41;

    // 0x14172028b: add rcx, rdx
    rcx = t42;

    // 0x141720298: add rdx, rcx
    rdx = t43;

    // 0x14172029b: imul rdx, r10
    rdx = v5018;

    // 0x1417202b0: sub rcx, r9
    rcx = t44;

    // 0x1417202b3: sub rcx, rdx
    rcx = t45;

    // 0x1417202c0: add rsi, rcx
    rsi = t46;

    // 0x1417202c3: mov r13, rsi
    r13 = v5068;

    // 0x1417202c6: add r9, qword ptr [rbp - 0x68]
    r9 = t47;

    // 0x1417202ca: add r9, rdx
    r9 = t48;

    // 0x1417202e1: mov rax, qword ptr [rbp - 0x40]
    rax = v3756;

    // 0x1417202f5: imul rsi, r10
    rsi = v5134;

    // 0x1417202f9: mov r12, r10
    r12 = v4575;

    // 0x141720323: mov r8, rax
    r8 = v5184;

    // 0x141720326: add rdx, qword ptr [rbp - 0x10]
    rdx = t49;

    // 0x141720334: mov rdi, rbx
    rdi = v4856;

    // 0x141720337: xor rdi, rsi
    rdi = t50;

    // 0x14172033a: imul rdi, rsi
    rdi = t51;

    // 0x14172033e: mov rcx, rdi
    rcx = v5213;

    // 0x141720341: shr rcx, 0x3c
    rcx = t52;

    // 0x141720345: mov rax, rdi
    rax = v5213;

    // 0x141720348: shr rax, 0x20
    rax = t53;

    // 0x14172034c: shr rax, cl
    rax = t54;

    // 0x14172034f: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4092;

    // 0x141720356: imul rdx, r10
    rdx = v5194;

    // 0x14172035a: add r8, rdx
    r8 = t55;

    // 0x141720364: xor rax, rdi
    rax = t56;

    // 0x141720367: imul rax, rsi
    rax = t57;

    // 0x14172036b: mov r8, rax
    r8 = v5274;

    // 0x141720378: mov rax, qword ptr [rbp - 0xf0]
    rax = v3087;

    // 0x14172037f: mov rsi, rax
    rsi = v5282;

    // 0x141720382: xor rsi, rdx
    rsi = t58;

    // 0x141720385: imul rsi, rdx
    rsi = t59;

    // 0x141720389: mov rcx, rsi
    rcx = v5293;

    // 0x14172038c: shr rcx, 0x3c
    rcx = t60;

    // 0x141720390: mov rdi, rsi
    rdi = v5293;

    // 0x141720393: shr rdi, 0x20
    rdi = t61;

    // 0x141720397: shr rdi, cl
    rdi = t62;

    // 0x14172039a: xor r8, r14
    r8 = t63;

    // 0x14172039d: mov r11, r8
    r11 = v5322;

    // 0x1417203a7: xor rdi, rsi
    rdi = t64;

    // 0x1417203aa: imul rdi, rdx
    rdi = t65;

    // 0x1417203b8: mov rsi, rax
    rsi = v5282;

    // 0x1417203bb: xor rsi, rdx
    rsi = t66;

    // 0x1417203be: imul rsi, rdx
    rsi = t67;

    // 0x1417203c2: mov rcx, rsi
    rcx = v5364;

    // 0x1417203c5: shr rcx, 0x3c
    rcx = t68;

    // 0x1417203c9: mov r9, rsi
    r9 = v5364;

    // 0x1417203cc: shr r9, 0x20
    r9 = t69;

    // 0x1417203d0: shr r9, cl
    r9 = t70;

    // 0x1417203d3: xor r9, rsi
    r9 = t71;

    // 0x1417203d6: imul r9, rdx
    r9 = t72;

    // 0x1417203da: xor r9, rdi
    r9 = t73;

    // 0x1417203e7: xor r8, r9
    r8 = t74;

    // 0x1417203f4: mov rsi, rax
    rsi = v5282;

    // 0x1417203f7: xor rsi, rdx
    rsi = t75;

    // 0x1417203fa: imul rsi, rdx
    rsi = t76;

    // 0x1417203fe: mov rcx, rsi
    rcx = v5431;

    // 0x141720401: shr rcx, 0x3c
    rcx = t77;

    // 0x141720405: mov r9, rsi
    r9 = v5431;

    // 0x141720408: shr r9, 0x20
    r9 = t78;

    // 0x14172040c: shr r9, cl
    r9 = t79;

    // 0x14172040f: xor r9, rsi
    r9 = t80;

    // 0x141720412: imul r9, rdx
    r9 = t81;

    // 0x141720416: xor r9, rdi
    r9 = t82;

    // 0x141720423: xor rcx, r9
    rcx = t83;

    // 0x141720426: imul r13, r10
    r13 = v5076;

    // 0x141720438: add rdx, r11
    rdx = t84;

    // 0x14172043b: imul rdx, r15
    rdx = t85;

    // 0x141720441: or rcx, r8
    rcx = t86;

    // 0x14172044b: sete bl
    rbx = t87;

    // 0x141720458: mov r8, rax
    r8 = v5282;

    // 0x14172045b: mov r10, rax
    r10 = v5282;

    // 0x14172045e: xor r8, rsi
    r8 = t88;

    // 0x141720461: imul r8, rsi
    r8 = t89;

    // 0x141720465: mov rcx, r8
    rcx = v5556;

    // 0x141720468: shr rcx, 0x3c
    rcx = t90;

    // 0x14172046c: mov r9, r8
    r9 = v5556;

    // 0x14172046f: shr r9, 0x20
    r9 = t91;

    // 0x141720473: shr r9, cl
    r9 = t92;

    // 0x141720476: xor r9, r8
    r9 = t93;

    // 0x141720479: imul r9, rsi
    r9 = t94;

    // 0x14172047d: xor r9, rdi
    r9 = t95;

    // 0x14172048c: xor rcx, r9
    rcx = t96;

    // 0x141720493: sete al
    rax = t97;

    // 0x1417204a0: mov r8, r10
    r8 = v5547;

    // 0x1417204a3: xor r8, rsi
    r8 = t98;

    // 0x1417204a6: imul r8, rsi
    r8 = t99;

    // 0x1417204aa: mov rcx, r8
    rcx = v5643;

    // 0x1417204ad: shr rcx, 0x3c
    rcx = t100;

    // 0x1417204b1: mov r9, r8
    r9 = v5643;

    // 0x1417204b4: shr r9, 0x20
    r9 = t101;

    // 0x1417204b8: shr r9, cl
    r9 = t102;

    // 0x1417204bb: and eax, ebx
    rax = t103;

    // 0x1417204bd: mov r10, rax
    r10 = v5673;

    // 0x1417204c4: xor r9, r8
    r9 = t104;

    // 0x1417204c7: imul r9, rsi
    r9 = t105;

    // 0x1417204cb: xor r9, rdi
    r9 = t106;

    // 0x1417204d5: mov rcx, r9
    rcx = v5704;

    // 0x1417204d8: sub rcx, rdx
    rcx = t107;

    // 0x1417204e5: add r8, rcx
    r8 = t108;

    // 0x1417204f2: mov rax, qword ptr [rbp - 0x60]
    rax = v2944;

    // 0x1417204f6: mov r9, rax
    r9 = v5744;

    // 0x1417204f9: xor r9, rsi
    r9 = t109;

    // 0x1417204fc: imul r9, rsi
    r9 = t110;

    // 0x141720500: mov rcx, r9
    rcx = v5755;

    // 0x141720503: shr rcx, 0x3c
    rcx = t111;

    // 0x141720507: mov rdi, r9
    rdi = v5755;

    // 0x14172050a: shr rdi, 0x20
    rdi = t112;

    // 0x14172050e: shr rdi, cl
    rdi = t113;

    // 0x141720511: imul r8, r10
    r8 = t114;

    // 0x141720515: add r8, rdx
    r8 = t115;

    // 0x141720518: xor rdi, r9
    rdi = t116;

    // 0x14172051b: imul rdi, rsi
    rdi = t117;

    // 0x141720529: mov r9, rax
    r9 = v5744;

    // 0x14172052c: xor r9, rsi
    r9 = t118;

    // 0x14172052f: imul r9, rsi
    r9 = t119;

    // 0x141720533: mov rcx, r9
    rcx = v5818;

    // 0x141720536: shr rcx, 0x3c
    rcx = t120;

    // 0x14172053a: mov rdx, r9
    rdx = v5818;

    // 0x14172053d: shr rdx, 0x20
    rdx = t121;

    // 0x141720541: shr rdx, cl
    rdx = t122;

    // 0x141720544: xor rdx, r9
    rdx = t123;

    // 0x141720547: imul rdx, rsi
    rdx = t124;

    // 0x14172054b: xor rdx, rdi
    rdx = t125;

    // 0x141720558: mov r9, rax
    r9 = v5744;

    // 0x14172055b: xor r9, rsi
    r9 = t126;

    // 0x14172055e: imul r9, rsi
    r9 = t127;

    // 0x141720562: mov rcx, r9
    rcx = v5876;

    // 0x141720565: shr rcx, 0x3c
    rcx = t128;

    // 0x141720569: mov r10, r9
    r10 = v5876;

    // 0x14172056c: shr r10, 0x20
    r10 = t129;

    // 0x141720570: shr r10, cl
    r10 = t130;

    // 0x14172057d: xor rcx, rdx
    rcx = t131;

    // 0x141720580: xor r10, r9
    r10 = t132;

    // 0x141720583: imul r10, rsi
    r10 = t133;

    // 0x141720587: xor r10, rdi
    r10 = t134;

    // 0x141720594: xor rdx, r10
    rdx = t135;

    // 0x141720597: or rdx, rcx
    rdx = t136;

    // 0x1417205a4: mov r9, rax
    r9 = v5744;

    // 0x1417205a7: mov r11, rax
    r11 = v5744;

    // 0x1417205aa: xor r9, rsi
    r9 = t137;

    // 0x1417205ad: imul r9, rsi
    r9 = t138;

    // 0x1417205b1: mov rcx, r9
    rcx = v5961;

    // 0x1417205b4: shr rcx, 0x3c
    rcx = t139;

    // 0x1417205b8: mov r10, r9
    r10 = v5961;

    // 0x1417205bb: shr r10, 0x20
    r10 = t140;

    // 0x1417205bf: shr r10, cl
    r10 = t141;

    // 0x1417205c2: xor r10, r9
    r10 = t142;

    // 0x1417205c5: imul r10, rsi
    r10 = t143;

    // 0x1417205c9: xor r10, rdi
    r10 = t144;

    // 0x1417205d6: xor rcx, r10
    rcx = t145;

    // 0x1417205d9: mov rax, qword ptr [rbp - 0x28]
    rax = v4535;

    // 0x1417205ee: sub r15, r8
    r15 = t146;

    // 0x1417205f1: imul r15, rax
    r15 = v6039;

    // 0x1417205f8: or rcx, rdx
    rcx = t147;

    // 0x1417205fb: sete r10b
    r10 = t148;

    // 0x141720609: mov r9, r11
    r9 = v5952;

    // 0x14172060c: xor r9, rsi
    r9 = t149;

    // 0x14172060f: imul r9, rsi
    r9 = t150;

    // 0x141720613: mov rcx, r9
    rcx = v6078;

    // 0x141720616: shr rcx, 0x3c
    rcx = t151;

    // 0x14172061a: mov rdx, r9
    rdx = v6078;

    // 0x14172061d: shr rdx, 0x20
    rdx = t152;

    // 0x141720621: shr rdx, cl
    rdx = t153;

    // 0x141720624: xor rdx, r9
    rdx = t154;

    // 0x141720627: imul rdx, rsi
    rdx = t155;

    // 0x14172062b: xor rdx, rdi
    rdx = t156;

    // 0x14172062e: lea rdi, [r8 + r15]
    rdi = t157;

    // 0x141720632: sub rdx, rdi
    rdx = t158;

    // 0x141720643: mov rax, qword ptr [rbp - 0x58]
    rax = v3553;

    // 0x141720647: xor rax, rsi
    rax = v6146;

    // 0x14172064e: mov rcx, rax
    rcx = v6157;

    // 0x141720655: mov r9, rax
    r9 = v6157;

    // 0x141720669: add r11, rdx
    r11 = t159;

    // 0x14172067e: mov rax, r12
    rax = v5146;

    // 0x141720681: and r10d, eax
    r10 = t160;

    // 0x141720688: imul r11, r10
    r11 = t161;

    // 0x14172068c: mov rcx, r9
    rcx = v6207;

    // 0x14172068f: sub rcx, rdi
    rcx = t162;

    // 0x141720692: sub rcx, r11
    rcx = t163;

    // 0x14172069f: add r9, rcx
    r9 = t164;

    // 0x1417206a2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4272;

    // 0x1417206ac: imul r9, rcx
    r9 = v6270;

    // 0x1417206b0: add r15, r11
    r15 = t165;

    // 0x1417206b3: lea rcx, [r15 + r8]
    rcx = t166;

    // 0x1417206b7: add rcx, r9
    rcx = t167;

    // 0x1417206c4: sub r10, rcx
    r10 = t168;

    // 0x1417206d1: mov r13, qword ptr [rbp - 0x10]
    r13 = v4612;

    // 0x1417206d5: mov rbx, r13
    rbx = v6332;

    // 0x1417206d8: xor rbx, rsi
    rbx = t169;

    // 0x1417206db: imul rbx, rsi
    rbx = t170;

    // 0x1417206df: mov rcx, rbx
    rcx = v6343;

    // 0x1417206e2: shr rcx, 0x3c
    rcx = t171;

    // 0x1417206e6: mov r14, rbx
    r14 = v6343;

    // 0x1417206e9: shr r14, 0x20
    r14 = t172;

    // 0x1417206ed: shr r14, cl
    r14 = t173;

    // 0x1417206f0: xor r14, rbx
    r14 = t174;

    // 0x1417206fd: mov rax, r13
    rax = v6332;

    // 0x141720700: xor rax, rbx
    rax = t175;

    // 0x141720703: imul rax, rbx
    rax = t176;

    // 0x141720707: mov rcx, rax
    rcx = v6390;

    // 0x14172070a: shr rcx, 0x3c
    rcx = t177;

    // 0x14172070e: mov r12, rax
    r12 = v6390;

    // 0x141720711: shr r12, 0x20
    r12 = t178;

    // 0x141720715: shr r12, cl
    r12 = t179;

    // 0x141720718: imul r14, rsi
    r14 = t180;

    // 0x14172071c: xor r12, rax
    r12 = t181;

    // 0x14172071f: imul r12, rbx
    r12 = t182;

    // 0x141720723: mov rax, qword ptr [rbp - 0x28]
    rax = v4535;

    // 0x141720727: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4092;

    // 0x141720737: imul r10, rax
    r10 = v6322;

    // 0x14172073b: xor r12, r14
    r12 = t183;

    // 0x14172074d: sete cl
    rcx = t184;

    // 0x141720750: mov r12, rcx
    r12 = v6486;

    // 0x141720764: mov rsi, r13
    rsi = v6332;

    // 0x141720767: xor rsi, rax
    rsi = t185;

    // 0x14172076a: imul rsi, rax
    rsi = t186;

    // 0x14172076e: mov rcx, rsi
    rcx = v6512;

    // 0x141720771: shr rcx, 0x3c
    rcx = t187;

    // 0x141720775: mov rbx, rsi
    rbx = v6512;

    // 0x141720778: shr rbx, 0x20
    rbx = t188;

    // 0x14172077c: shr rbx, cl
    rbx = t189;

    // 0x14172077f: xor rbx, rsi
    rbx = t190;

    // 0x141720782: imul rbx, rax
    rbx = t191;

    // 0x141720786: xor rbx, r14
    rbx = t192;

    // 0x141720796: sete al
    rax = t193;

    // 0x1417207a6: mov rsi, r13
    rsi = v6332;

    // 0x1417207a9: xor rsi, rdi
    rsi = t194;

    // 0x1417207ac: imul rsi, rdi
    rsi = t195;

    // 0x1417207b0: mov rcx, rsi
    rcx = v6586;

    // 0x1417207b3: shr rcx, 0x3c
    rcx = t196;

    // 0x1417207b7: mov rbx, rsi
    rbx = v6586;

    // 0x1417207ba: shr rbx, 0x20
    rbx = t197;

    // 0x1417207be: shr rbx, cl
    rbx = t198;

    // 0x1417207c1: xor rbx, rsi
    rbx = t199;

    // 0x1417207c4: imul rbx, rdi
    rbx = t200;

    // 0x1417207c8: mov esi, r12d
    rsi = t201;

    // 0x1417207cb: and sil, al
    rsi = t202;

    // 0x1417207ce: and sil, dl
    rsi = t203;

    // 0x1417207d1: xor rbx, r14
    rbx = t204;

    // 0x1417207e3: sete cl
    rcx = t205;

    // 0x1417207e6: mov edi, ecx
    rdi = t206;

    // 0x1417207f8: xor r13, rax
    r13 = t207;

    // 0x1417207fb: imul r13, rax
    r13 = t208;

    // 0x1417207ff: mov rcx, r13
    rcx = v6688;

    // 0x141720802: shr rcx, 0x3c
    rcx = t209;

    // 0x141720806: mov rbx, r13
    rbx = v6688;

    // 0x141720809: shr rbx, 0x20
    rbx = t210;

    // 0x14172080d: shr rbx, cl
    rbx = t211;

    // 0x141720810: xor rbx, r13
    rbx = t212;

    // 0x141720813: imul rbx, rax
    rbx = t213;

    // 0x141720817: xor rbx, r14
    rbx = t214;

    // 0x14172081a: sub rbx, qword ptr [rbp - 0x78]
    rbx = t215;

    // 0x14172081e: sub rbx, r11
    rbx = t216;

    // 0x141720821: sub rbx, r9
    rbx = t217;

    // 0x141720824: sub rbx, r10
    rbx = t218;

    // 0x141720831: add rax, rbx
    rax = t219;

    // 0x141720834: add r8, qword ptr [rbp - 0x118]
    r8 = t220;

    // 0x14172083b: add r8, r15
    r8 = t221;

    // 0x14172083e: add r8, r9
    r8 = t222;

    // 0x141720841: add r8, r10
    r8 = t223;

    // 0x14172084e: add rcx, r8
    rcx = t224;

    // 0x141720851: movzx edx, sil
    rdx = t225;

    // 0x141720855: and edx, edi
    rdx = t226;

    // 0x14172085b: imul rax, rdx
    rax = t227;

    // 0x14172085f: add rcx, rax
    rcx = t228;

    // 0x141720866: mov rax, qword ptr [rbp - 0x88]
    rax = v4914;

    // 0x14172086d: or rax, qword ptr [rbp - 0xa0]
    rax = t229;

    // 0x141720874: or rax, qword ptr [rbp - 0xa8]
    rax = t230;

    // 0x141720881: setne r13b
    r13 = t231;

    // 0x141720885: or r13, qword ptr [rbp - 0x20]
    r13 = t232;

    // 0x141720895: mov r11, qword ptr [rbp - 0xf8]
    r11 = v2805;

    // 0x14172089c: mov eax, r11d
    rax = t233;

    // 0x14172089f: and eax, edx
    rax = t234;

    // 0x1417208a1: add eax, eax
    rax = t235;

    // 0x1417208a3: lea ebx, [r11 + rdx]
    rbx = t236;

    // 0x1417208ad: and ebx, r12d
    rbx = t237;

    // 0x1417208b0: neg eax
    rax = t238;

    // 0x1417208b2: add eax, r11d
    rax = t239;

    // 0x1417208b5: add eax, 0xbfd82
    rax = t240;

    // 0x1417208ba: and eax, r12d
    rax = t241;

    // 0x1417208bd: mov rsi, r11
    rsi = v6905;

    // 0x1417208c0: shr rsi, 0x18
    rsi = t242;

    // 0x1417208c4: mov rcx, r11
    rcx = v6905;

    // 0x1417208c7: shr rcx, 0x17
    rcx = t243;

    // 0x1417208cb: and ecx, 0xffe6a4f6
    rcx = t244;

    // 0x1417208d5: setb dil
    rdi = t245;

    // 0x1417208dd: seta dl
    rdx = t246;

    // 0x1417208e0: add esi, edi
    rsi = t247;

    // 0x1417208e8: lea r8d, [rsi + r9]
    r8 = t248;

    // 0x1417208ec: mov ebx, r8d
    rbx = t248;

    // 0x1417208ef: sub r8d, ecx
    r8 = t249;

    // 0x1417208f2: sub r8d, edx
    r8 = t250;

    // 0x1417208f5: mov r14d, r8d
    r14 = t250;

    // 0x1417208f8: shl r8, 0x18
    r8 = t251;

    // 0x1417208fc: or rax, r8
    rax = t252;

    // 0x1417208ff: and ebx, r12d
    rbx = t253;

    // 0x141720902: and r14d, r12d
    r14 = t254;

    // 0x141720905: mov r8, r11
    r8 = v6905;

    // 0x141720908: shr r8, 0x30
    r8 = t255;

    // 0x14172090c: mov r10, r11
    r10 = v6905;

    // 0x14172090f: shr r10, 0x2f
    r10 = t256;

    // 0x141720913: and r10d, 0x5c0c
    r10 = t257;

    // 0x141720923: sete r15b
    r15 = t258;

    // 0x141720927: and r15d, edi
    r15 = t259;

    // 0x14172092f: setb sil
    rsi = t260;

    // 0x141720933: or esi, r15d
    rsi = t261;

    // 0x14172093b: seta dil
    rdi = t262;

    // 0x14172093f: mov r9, qword ptr [rbp - 0x18]
    r9 = v5086;

    // 0x141720943: mov rbx, qword ptr [rbp - 0x90]
    rbx = v5248;

    // 0x14172094a: mov r14, qword ptr [rbp - 0x70]
    r14 = v5487;

    // 0x141720956: or ecx, edx
    rcx = t263;

    // 0x141720958: neg ecx
    rcx = t264;

    // 0x141720962: sete bl
    rbx = t265;

    // 0x141720965: and ebx, edx
    rbx = t266;

    // 0x141720967: or ebx, edi
    rbx = t267;

    // 0x141720969: or ebx, r10d
    rbx = t268;

    // 0x14172096c: add esi, r8d
    rsi = t269;

    // 0x14172096f: sub esi, ebx
    rsi = t270;

    // 0x141720971: add esi, 0xffffae06
    rsi = t271;

    // 0x141720977: shl rsi, 0x30
    rsi = t272;

    // 0x141720985: and rax, rcx
    rax = t273;

    // 0x141720988: sub rax, r11
    rax = t274;

    // 0x14172098b: add rax, rsi
    rax = t275;

    // 0x14172098e: imul rax, r13
    rax = t276;

    // 0x141720992: lea rcx, [rax + r11]
    rcx = t277;

    // 0x1417209a0: sub rdx, rcx
    rdx = t278;

    // 0x1417209a3: mov r10, qword ptr [rbp - 0x38]
    r10 = v6019;

    // 0x1417209a7: imul rdx, r10
    rdx = v7334;

    // 0x1417209ab: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3009;

    // 0x1417209b2: sub rsi, rcx
    rsi = t279;

    // 0x1417209b5: add rcx, rdx
    rcx = t280;

    // 0x1417209b8: add rax, rdx
    rax = t281;

    // 0x1417209bb: sub rsi, rdx
    rsi = t282;

    // 0x1417209be: mov r9, qword ptr [rbp - 0x30]
    r9 = v6280;

    // 0x1417209c2: mov rdx, r9
    rdx = v7382;

    // 0x1417209c5: mov r8, qword ptr [rbp - 0x40]
    r8 = v6228;

    // 0x1417209c9: or rdx, r8
    rdx = t283;

    // 0x1417209d0: neg rax
    rax = t284;

    // 0x1417209d3: imul rax, rdx
    rax = t285;

    // 0x1417209d7: add rcx, rax
    rcx = t286;

    // 0x1417209da: sub rsi, rax
    rsi = t287;

    // 0x1417209dd: mov r14, qword ptr [rbp - 0x10]
    r14 = v6824;

    // 0x1417209e1: mov rax, r14
    rax = v7434;

    // 0x1417209e4: mov r11, qword ptr [rbp - 0x58]
    r11 = v6445;

    // 0x1417209e8: or rax, r11
    rax = t288;

    // 0x1417209ef: imul rsi, rax
    rsi = t289;

    // 0x1417209f3: add rsi, rcx
    rsi = t290;

    // 0x141720a07: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4535;

    // 0x141720a0e: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v2818;

    // 0x141720a15: mov rdx, rbx
    rdx = v7492;

    // 0x141720a18: sub rdx, rcx
    rdx = t291;

    // 0x141720a25: add rax, rdx
    rax = t292;

    // 0x141720a28: mov rsi, r10
    rsi = v7342;

    // 0x141720a2e: or rsi, r8
    rsi = t293;

    // 0x141720a31: or rsi, r14
    rsi = t294;

    // 0x141720a34: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5612;

    // 0x141720a38: or rdx, qword ptr [rbp - 0x98]
    rdx = t295;

    // 0x141720a44: setne dl
    rdx = t296;

    // 0x141720a54: mov r13, qword ptr [rbp - 0x50]
    r13 = v4944;

    // 0x141720a58: and edx, r13d
    rdx = t297;

    // 0x141720a62: or rdx, r9
    rdx = t298;

    // 0x141720a65: or rdx, rsi
    rdx = t299;

    // 0x141720a68: imul rax, rdx
    rax = t300;

    // 0x141720a6c: mov r11, rdx
    r11 = v7588;

    // 0x141720a6f: add r8, rax
    r8 = t301;

    // 0x141720a86: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2957;

    // 0x141720a8d: sub rcx, rax
    rcx = t302;

    // 0x141720a9a: add rdx, rcx
    rdx = t303;

    // 0x141720aaa: mov r14, rcx
    r14 = v7651;

    // 0x141720ab7: mov r9, rbx
    r9 = v7492;

    // 0x141720aba: mov r8, rbx
    r8 = v7492;

    // 0x141720abd: xor r8, rdi
    r8 = t304;

    // 0x141720ac0: imul r8, rdi
    r8 = t305;

    // 0x141720ac4: mov rcx, r8
    rcx = v7674;

    // 0x141720ac7: shr rcx, 0x3c
    rcx = t306;

    // 0x141720acb: mov rax, r8
    rax = v7674;

    // 0x141720ace: shr rax, 0x20
    rax = t307;

    // 0x141720ad2: shr rax, cl
    rax = t308;

    // 0x141720ad5: imul rdx, r11
    rdx = t309;

    // 0x141720ad9: mov rbx, r11
    rbx = v7599;

    // 0x141720ae3: add r14, rdx
    r14 = t310;

    // 0x141720aed: xor rax, r8
    rax = t311;

    // 0x141720af0: imul rax, rdi
    rax = t312;

    // 0x141720afe: mov rdi, r9
    rdi = v7663;

    // 0x141720b01: mov r11, r9
    r11 = v7663;

    // 0x141720b04: xor rdi, rdx
    rdi = t313;

    // 0x141720b07: imul rdi, rdx
    rdi = t314;

    // 0x141720b0b: mov rcx, rdi
    rcx = v7763;

    // 0x141720b0e: shr rcx, 0x3c
    rcx = t315;

    // 0x141720b12: mov r14, rdi
    r14 = v7763;

    // 0x141720b15: shr r14, 0x20
    r14 = t316;

    // 0x141720b19: shr r14, cl
    r14 = t317;

    // 0x141720b1c: xor r14, rdi
    r14 = t318;

    // 0x141720b1f: imul r14, rdx
    r14 = t319;

    // 0x141720b23: xor r14, rax
    r14 = t320;

    // 0x141720b30: xor rax, r14
    rax = t321;

    // 0x141720b3d: add rcx, rax
    rcx = t322;

    // 0x141720b40: mov rax, qword ptr [rbp - 0x60]
    rax = v2944;

    // 0x141720b44: sub rax, r9
    rax = t323;

    // 0x141720b47: imul rax, rbx
    rax = t324;

    // 0x141720b4b: add rax, r9
    rax = t325;

    // 0x141720b52: mov r10, qword ptr [rbp - 0x68]
    r10 = v2831;

    // 0x141720b5f: mov ebx, ecx
    rbx = t326;

    // 0x141720b61: and ebx, r12d
    rbx = t327;

    // 0x141720b64: lea eax, [rcx + r10]
    rax = t328;

    // 0x141720b68: and eax, r12d
    rax = t329;

    // 0x141720b6b: mov r15, r10
    r15 = v7862;

    // 0x141720b7e: mov r8, rcx
    r8 = v7821;

    // 0x141720b81: shr r8, 0x18
    r8 = t330;

    // 0x141720b85: mov edi, r8d
    rdi = t331;

    // 0x141720b88: and edi, r12d
    rdi = t332;

    // 0x141720b8f: seta dl
    rdx = t333;

    // 0x141720b92: lea ebx, [rdx + r15]
    rbx = t334;

    // 0x141720b96: add r8d, ebx
    r8 = t335;

    // 0x141720b99: mov r9d, r8d
    r9 = t335;

    // 0x141720b9c: shl r8, 0x18
    r8 = t336;

    // 0x141720ba0: or rax, r8
    rax = t337;

    // 0x141720ba3: and r9d, r12d
    r9 = t338;

    // 0x141720ba6: mov r8, r10
    r8 = v7862;

    // 0x141720bb1: shr rcx, 0x30
    rcx = t339;

    // 0x141720bb5: add ecx, r8d
    rcx = t340;

    // 0x141720bbe: seta r8b
    r8 = t341;

    // 0x141720bca: sete dil
    rdi = t342;

    // 0x141720bce: and edi, edx
    rdi = t343;

    // 0x141720bd0: or edi, r8d
    rdi = t344;

    // 0x141720bd3: add edi, ecx
    rdi = t345;

    // 0x141720bd5: shl rdi, 0x30
    rdi = t346;

    // 0x141720be3: and rax, rcx
    rax = t347;

    // 0x141720be6: or rax, rdi
    rax = t348;

    // 0x141720bf3: imul rcx, rax
    rcx = t349;

    // 0x141720bf7: mov rdx, r10
    rdx = v7862;

    // 0x141720bfa: sub rcx, r10
    rcx = t350;

    // 0x141720bfd: imul rcx, r13
    rcx = t351;

    // 0x141720c0f: sub rax, rcx
    rax = t352;

    // 0x141720c1c: add r10, rax
    r10 = t353;

    // 0x141720c1f: imul r10, qword ptr [rbp - 0x20]
    r10 = t354;

    // 0x141720c24: add r10, rcx
    r10 = t355;

    // 0x141720c27: mov rax, rdx
    rax = v8123;

    // 0x141720c2a: add rax, r10
    rax = t356;

    // 0x141720c2d: or rsi, qword ptr [rbp - 0x30]
    rsi = t357;

    // 0x141720c31: neg r10
    r10 = t358;

    // 0x141720c34: imul r10, rsi
    r10 = t359;

    // 0x141720c38: add r10, rax
    r10 = t360;

    // 0x141720c3b: mov rax, r11
    rax = v7754;

    // 0x141720c3e: mov esi, eax
    rsi = t361;

    // 0x141720c40: and esi, r12d
    rsi = t362;

    // 0x141720c43: mov rdx, r11
    rdx = v7754;

    // 0x141720c46: shr rdx, 0x18
    rdx = t363;

    // 0x141720c50: mov edi, edx
    rdi = t364;

    // 0x141720c52: or edi, r13d
    rdi = t365;

    // 0x141720c55: lea ebx, [r11 - 1]
    rbx = t366;

    // 0x141720c59: mov rcx, r11
    rcx = v7754;

    // 0x141720c5c: and ebx, r12d
    rbx = t367;

    // 0x141720c65: setne r8b
    r8 = t368;

    // 0x141720c6e: seta r9b
    r9 = t369;

    // 0x141720c72: add edx, r8d
    rdx = t370;

    // 0x141720c75: lea eax, [rdx + r13]
    rax = t371;

    // 0x141720c79: mov ebx, eax
    rbx = t371;

    // 0x141720c7b: sub eax, edi
    rax = t372;

    // 0x141720c7d: sub eax, r9d
    rax = t373;

    // 0x141720c80: mov r11d, eax
    r11 = t373;

    // 0x141720c83: shl rax, 0x18
    rax = t374;

    // 0x141720c87: mov esi, ecx
    rsi = t375;

    // 0x141720c89: and esi, 0xffffff
    rsi = t376;

    // 0x141720c8f: or rsi, rax
    rsi = t377;

    // 0x141720c92: and ebx, r12d
    rbx = t378;

    // 0x141720c95: and r11d, r12d
    r11 = t379;

    // 0x141720ca0: sete cl
    rcx = t380;

    // 0x141720ca3: and ecx, r8d
    rcx = t381;

    // 0x141720cab: setb al
    rax = t382;

    // 0x141720cae: or eax, ecx
    rax = t383;

    // 0x141720cb0: add edi, r9d
    rdi = t384;

    // 0x141720cb3: neg edi
    rdi = t385;

    // 0x141720cbd: sete cl
    rcx = t386;

    // 0x141720cc0: and ecx, r9d
    rcx = t387;

    // 0x141720cc8: seta dl
    rdx = t388;

    // 0x141720ccb: or edx, ecx
    rdx = t389;

    // 0x141720ccd: sub eax, edx
    rax = t390;

    // 0x141720ccf: shl rax, 0x30
    rax = t391;

    // 0x141720cdd: and rsi, r13
    rsi = t392;

    // 0x141720ce0: mov rdx, qword ptr [rbp - 0x168]
    rdx = v2983;

    // 0x141720ce7: sub rsi, rdx
    rsi = t393;

    // 0x141720cea: add rsi, rax
    rsi = t394;

    // 0x141720ced: mov r9, qword ptr [rbp - 0xa0]
    r9 = v6885;

    // 0x141720cf4: imul rsi, r9
    rsi = t395;

    // 0x141720d02: imul rcx, rdx
    rcx = t396;

    // 0x141720d06: sub rcx, rsi
    rcx = t397;

    // 0x141720d09: mov r11, qword ptr [rbp - 0x38]
    r11 = v6019;

    // 0x141720d0d: imul rcx, r11
    rcx = v8541;

    // 0x141720d11: add rcx, rsi
    rcx = t398;

    // 0x141720d14: add rdx, rcx
    rdx = t399;

    // 0x141720d17: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7388;

    // 0x141720d1b: or rsi, qword ptr [rbp - 0x48]
    rsi = t400;

    // 0x141720d1f: neg rcx
    rcx = t401;

    // 0x141720d22: imul rcx, rsi
    rcx = t402;

    // 0x141720d26: add rcx, rdx
    rcx = t403;

    // 0x141720d33: xor rdx, r14
    rdx = t404;

    // 0x141720d40: add rax, rdx
    rax = t405;

    // 0x141720d43: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2831;

    // 0x141720d47: add edx, eax
    rdx = t406;

    // 0x141720d49: and edx, r12d
    rdx = t407;

    // 0x141720d4c: mov rdi, rax
    rdi = v8611;

    // 0x141720d4f: shr rdi, 0x18
    rdi = t408;

    // 0x141720d58: seta bl
    rbx = t409;

    // 0x141720d5b: add edi, ebx
    rdi = t410;

    // 0x141720d5d: add r15d, edi
    r15 = t411;

    // 0x141720d60: and r12d, r15d
    r12 = t412;

    // 0x141720d63: shl r15, 0x18
    r15 = t413;

    // 0x141720d67: or rdx, r15
    rdx = t414;

    // 0x141720d6a: shr rax, 0x30
    rax = t415;

    // 0x141720d6e: add eax, dword ptr [rbp - 0x70]
    rax = t416;

    // 0x141720d7b: mov r12, qword ptr [rbp - 0x148]
    r12 = v2673;

    // 0x141720d82: mov r15, qword ptr [rbp - 0x78]
    r15 = v6846;

    // 0x141720d8a: mov r14, qword ptr [rbp - 0xd8]
    r14 = v7462;

    // 0x141720d96: mov r14, qword ptr [rbp - 0x98]
    r14 = v7601;

    // 0x141720da2: mov r14, qword ptr [rbp - 0x60]
    r14 = v7843;

    // 0x141720dab: mov r14, qword ptr [rbp - 0xb0]
    r14 = v7720;

    // 0x141720dca: seta r8b
    r8 = t417;

    // 0x141720dd6: sete cl
    rcx = t418;

    // 0x141720dd9: and ecx, ebx
    rcx = t419;

    // 0x141720ddb: or ecx, r8d
    rcx = t420;

    // 0x141720dde: add ecx, eax
    rcx = t421;

    // 0x141720de0: and rdx, r13
    rdx = t422;

    // 0x141720de3: shl rcx, 0x30
    rcx = t423;

    // 0x141720de7: or rdx, rcx
    rdx = t424;

    // 0x141720df4: imul rax, rdx
    rax = t425;

    // 0x141720e02: imul rcx, rdx
    rcx = t426;

    // 0x141720e06: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3706;

    // 0x141720e0d: add rdx, rcx
    rdx = t427;

    // 0x141720e10: imul rdx, r9
    rdx = t428;

    // 0x141720e14: add rax, rdx
    rax = t429;

    // 0x141720e17: sub rcx, rdx
    rcx = t430;

    // 0x141720e24: mov r9, qword ptr [rbp - 0x28]
    r9 = v4535;

    // 0x141720e38: add rdi, rcx
    rdi = t431;

    // 0x141720e3b: add rcx, qword ptr [rbp - 0x160]
    rcx = v8922;

    // 0x141720e42: imul rdi, r11
    rdi = v8951;

    // 0x141720e46: add rax, rdi
    rax = t432;

    // 0x141720e49: sub rcx, rdi
    rcx = t433;

    // 0x141720e4c: imul rcx, rsi
    rcx = t434;

    // 0x141720e50: add rcx, rax
    rcx = t435;

    // 0x141720e5b: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3087;

    // 0x141720e62: mov eax, r10d
    rax = t436;

    // 0x141720e65: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3022;

    // 0x141720e6c: mov rcx, rsi
    rcx = v9015;

    // 0x141720e6f: sub rcx, rax
    rcx = t437;

    // 0x141720e72: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7599;

    // 0x141720e79: imul rcx, rdi
    rcx = t438;

    // 0x141720e7d: add rcx, rax
    rcx = t439;

    // 0x141720e88: mov rax, qword ptr [rbp - 0x110]
    rax = v3035;

    // 0x141720e8f: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2805;

    // 0x141720e96: sub rax, rcx
    rax = t440;

    // 0x141720e99: imul rax, rdi
    rax = t441;

    // 0x141720e9d: add rax, rcx
    rax = t442;

    // 0x141720eb5: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3048;

    // 0x141720ebc: sub rdx, rax
    rdx = t443;

    // 0x141720ec9: add rcx, rdx
    rcx = t444;

    // 0x141720ecc: imul rcx, rdi
    rcx = t445;

    // 0x141720edd: add rdx, rcx
    rdx = t446;

    // 0x141720ee8: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3074;

    // 0x141720f00: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3061;

    // 0x141720f22: mov ebx, dword ptr [rbp - 0xe4]
    rbx = t447;

    // 0x141720f28: and bl, byte ptr [rbp - 2]
    rbx = t448;

    // 0x141720f31: mov rax, qword ptr [rbp - 0xc8]
    rax = v4092;

    // 0x141720f38: and bl, al
    rbx = t449;

    // 0x141720f3d: or rax, rdx
    rax = v9228;

    // 0x141720f40: movzx edx, bl
    rdx = t450;

    // 0x141720f43: mov rbx, qword ptr [rbp - 0x120]
    rbx = v6486;

    // 0x141720f4a: and ebx, edx
    rbx = t451;

    // 0x141720f4c: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2877;

    // 0x141720f63: mov r8, qword ptr [rbp - 0x158]
    r8 = v3914;

    // 0x141720f6d: mov r14, qword ptr [rbp - 0x40]
    r14 = v6228;

    // 0x141720f71: or rax, r14
    rax = t452;

    // 0x141720f74: or rax, r8
    rax = t453;

    // 0x141720f77: or rax, rbx
    rax = t454;

    // 0x141720f7a: imul rdi, rax
    rdi = t455;

    // 0x141720f7e: mul rcx
    rax = t456;
    rdx = t457;

    // 0x141720f81: add rdx, rdi
    rdx = t458;

    // 0x141720f84: add rax, qword ptr [rbp - 0x150]
    rax = t459;

    // 0x141720f8b: adc rdx, qword ptr [rbp - 0xb8]
    rdx = t460;

    // 0x141720fa2: mov rcx, r9
    rcx = v8932;

    // 0x141720fab: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2818;

    // 0x141720fb2: shr rdi, cl
    rdi = t461;

    // 0x141720fb5: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7563;

    // 0x141720fbc: or rdx, r11
    rdx = t462;

    // 0x141720fbf: or rdx, qword ptr [rbp - 0x18]
    rdx = t463;

    // 0x141720fc3: mov rax, r10
    rax = v9010;

    // 0x141720fc6: sub rax, rdi
    rax = t464;

    // 0x141720fc9: imul rdx, rax
    rdx = t465;

    // 0x141720fcd: mov eax, esi
    rax = t466;

    // 0x141720fcf: sub rax, rdi
    rax = t467;

    // 0x141720fd2: sub rax, rdx
    rax = t468;

    // 0x141720fd5: imul rax, qword ptr [rbp - 0x48]
    rax = t469;

    // 0x141720fda: add rax, rdx
    rax = t470;

    // 0x141720fdd: add rax, rdi
    rax = t471;

    // 0x141720fe8: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5322;

    // 0x141720fef: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5704;

    // 0x141720ff6: sub rdx, rcx
    rdx = t472;

    // 0x141721003: add rax, rdx
    rax = t473;

    // 0x141721006: mov r8, qword ptr [rbp - 0x20]
    r8 = v5673;

    // 0x14172100a: imul rax, r8
    rax = t474;

    // 0x14172100e: add rax, rcx
    rax = t475;

    // 0x14172101b: sub rcx, rax
    rcx = t476;

    // 0x14172101e: imul rcx, r11
    rcx = v9507;

    // 0x141721022: mov rdi, qword ptr [rbp - 0x118]
    rdi = v2792;

    // 0x141721029: lea rdx, [rcx + rdi]
    rdx = t477;

    // 0x14172102d: add rdx, rax
    rdx = t478;

    // 0x14172103a: sub rsi, rdx
    rsi = t479;

    // 0x14172103d: add rax, rdi
    rax = t480;

    // 0x141721040: add rax, rcx
    rax = t481;

    // 0x14172104d: add rcx, rax
    rcx = t482;

    // 0x141721050: mov r10, qword ptr [rbp - 0x30]
    r10 = v6280;

    // 0x141721054: imul rsi, r10
    rsi = v9533;

    // 0x141721058: add rcx, rsi
    rcx = t483;

    // 0x141721089: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4944;

    // 0x14172108d: imul rax, rcx
    rax = t484;

    // 0x14172109b: imul rdx, rcx
    rdx = t485;

    // 0x1417210a9: add rcx, rdx
    rcx = t486;

    // 0x1417210ac: imul rcx, r8
    rcx = t487;

    // 0x1417210b0: sub rdx, rcx
    rdx = t488;

    // 0x1417210bd: add rsi, rdx
    rsi = t489;

    // 0x1417210c0: imul rsi, r11
    rsi = v9659;

    // 0x1417210c4: sub rdx, rsi
    rdx = t490;

    // 0x1417210d1: add rdi, rdx
    rdi = t491;

    // 0x1417210d4: imul rdi, r14
    rdi = t492;

    // 0x1417210d8: sub rdx, rdi
    rdx = t493;

    // 0x1417210e5: add r8, rdx
    r8 = t494;

    // 0x1417210e8: imul r8, r10
    r8 = v9703;

    // 0x1417210ec: sub rdx, r8
    rdx = t495;

    // 0x1417210f9: add r9, rdx
    r9 = t496;

    // 0x1417210fc: imul r9, qword ptr [rbp - 0x58]
    r9 = v9725;

    // 0x141721101: sub rdx, r9
    rdx = t497;

    // 0x14172110e: add r10, rdx
    r10 = t498;

    // 0x141721111: imul r10, qword ptr [rbp - 0x10]
    r10 = t499;

    // 0x141721116: add rax, qword ptr [rbp - 0xe0]
    rax = t500;

    // 0x14172111d: add rax, rcx
    rax = t501;

    // 0x141721120: add rax, rsi
    rax = t502;

    // 0x141721123: add rax, rdi
    rax = t503;

    // 0x141721126: add rax, r8
    rax = t504;

    // 0x141721129: add rax, r9
    rax = t505;

    // 0x14172112c: add rax, r10
    rax = t506;

    // 0x141721139: add rcx, rax
    rcx = t507;

    // 0x14172113c: add rcx, r15
    rcx = t508;

    // 0x141721146: pop rbp
    rbp = v2057;

    // 0x14049bac2: mov rsp, r12
    rsp = v8735;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8750;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8763;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8776;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8789;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8592;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8991;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9033;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9068;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9130;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t509;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9450;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14049bad2: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t510;
    *(uint8_t*)0x7fff001fee4e = t511;
    *(uint8_t*)0x7fff001fee4d = t512;
    *(uint8_t*)0x7fff001fee4c = t513;
    *(uint8_t*)0x7fff001fee4b = t514;
    *(uint8_t*)0x7fff001fee4a = t515;
    *(uint8_t*)0x7fff001fee49 = t516;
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
    *(uint8_t*)0x7fff001fee77 = t517;
    *(uint8_t*)0x7fff001fee76 = t518;
    *(uint8_t*)0x7fff001fee75 = t519;
    *(uint8_t*)0x7fff001fee74 = t520;
    *(uint8_t*)0x7fff001fee73 = t521;
    *(uint8_t*)0x7fff001fee72 = t522;
    *(uint8_t*)0x7fff001fee71 = t523;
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
    *(uint8_t*)0x7fff001fee97 = t524;
    *(uint8_t*)0x7fff001fee96 = t525;
    *(uint8_t*)0x7fff001fee95 = t526;
    *(uint8_t*)0x7fff001fee94 = t527;
    *(uint8_t*)0x7fff001fee93 = t528;
    *(uint8_t*)0x7fff001fee92 = t529;
    *(uint8_t*)0x7fff001fee91 = t530;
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
    *(uint8_t*)0x7fff001feecf = t531;
    *(uint8_t*)0x7fff001feece = t532;
    *(uint8_t*)0x7fff001feecd = t533;
    *(uint8_t*)0x7fff001feecc = t534;
    *(uint8_t*)0x7fff001feecb = t535;
    *(uint8_t*)0x7fff001feeca = t536;
    *(uint8_t*)0x7fff001feec9 = t537;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t538;
    *(uint8_t*)0x7fff001fee26 = t539;
    *(uint8_t*)0x7fff001fee25 = t540;
    *(uint8_t*)0x7fff001fee24 = t541;
    *(uint8_t*)0x7fff001fee23 = t542;
    *(uint8_t*)0x7fff001fee22 = t543;
    *(uint8_t*)0x7fff001fee21 = t544;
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
    *(uint8_t*)0x7fff001fef2f = t545;
    *(uint8_t*)0x7fff001fef2e = t546;
    *(uint8_t*)0x7fff001fef2d = t547;
    *(uint8_t*)0x7fff001fef2c = t548;
    *(uint8_t*)0x7fff001fef2b = t549;
    *(uint8_t*)0x7fff001fef2a = t550;
    *(uint8_t*)0x7fff001fef29 = t551;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t552;
    *(uint8_t*)0x7fff001fef3e = t553;
    *(uint8_t*)0x7fff001fef3d = t554;
    *(uint8_t*)0x7fff001fef3c = t555;
    *(uint8_t*)0x7fff001fef3b = t556;
    *(uint8_t*)0x7fff001fef3a = t557;
    *(uint8_t*)0x7fff001fef39 = t558;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t559;
    *(uint8_t*)0x7fff001fef46 = t560;
    *(uint8_t*)0x7fff001fef45 = t561;
    *(uint8_t*)0x7fff001fef44 = t562;
    *(uint8_t*)0x7fff001fef43 = t563;
    *(uint8_t*)0x7fff001fef42 = t564;
    *(uint8_t*)0x7fff001fef41 = t565;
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
    *(uint8_t*)0x7fff001fef67 = t566;
    *(uint8_t*)0x7fff001fef66 = t567;
    *(uint8_t*)0x7fff001fef65 = t568;
    *(uint8_t*)0x7fff001fef64 = t569;
    *(uint8_t*)0x7fff001fef63 = t570;
    *(uint8_t*)0x7fff001fef62 = t571;
    *(uint8_t*)0x7fff001fef61 = t572;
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
    *(uint8_t*)0x7fff001fef97 = t573;
    *(uint8_t*)0x7fff001fef96 = t574;
    *(uint8_t*)0x7fff001fef95 = t575;
    *(uint8_t*)0x7fff001fef94 = t576;
    *(uint8_t*)0x7fff001fef93 = t577;
    *(uint8_t*)0x7fff001fef92 = t578;
    *(uint8_t*)0x7fff001fef91 = t579;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t580;
    *(uint8_t*)0x7fff001fef9e = t581;
    *(uint8_t*)0x7fff001fef9d = t582;
    *(uint8_t*)0x7fff001fef9c = t583;
    *(uint8_t*)0x7fff001fef9b = t584;
    *(uint8_t*)0x7fff001fef9a = t585;
    *(uint8_t*)0x7fff001fef99 = t586;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t587;
    *(uint8_t*)0x7fff001fefb6 = t588;
    *(uint8_t*)0x7fff001fefb5 = t589;
    *(uint8_t*)0x7fff001fefb4 = t590;
    *(uint8_t*)0x7fff001fefb3 = t591;
    *(uint8_t*)0x7fff001fefb2 = t592;
    *(uint8_t*)0x7fff001fefb1 = t593;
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

    // 0x1404399c0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14242ff0e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14242ff1f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14171fab4: push rbp
    *(uint8_t*)0x7fff001fee37 = t566;
    *(uint8_t*)0x7fff001fee36 = t567;
    *(uint8_t*)0x7fff001fee35 = t568;
    *(uint8_t*)0x7fff001fee34 = t569;
    *(uint8_t*)0x7fff001fee33 = t570;
    *(uint8_t*)0x7fff001fee32 = t571;
    *(uint8_t*)0x7fff001fee31 = t572;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14171fac3: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x8f;
    *(uint8_t*)0x7fff001fed1e = 0xb8;
    *(uint8_t*)0x7fff001fed1d = 0xd8;
    *(uint8_t*)0x7fff001fed1c = 0x19;
    *(uint8_t*)0x7fff001fed1b = 0x98;
    *(uint8_t*)0x7fff001fed1a = 0x29;
    *(uint8_t*)0x7fff001fed19 = 0x97;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x14171facf: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t594;
    *(uint8_t*)0x7fff001fed3e = t595;
    *(uint8_t*)0x7fff001fed3d = t596;
    *(uint8_t*)0x7fff001fed3c = t597;
    *(uint8_t*)0x7fff001fed3b = t598;
    *(uint8_t*)0x7fff001fed3a = t599;
    *(uint8_t*)0x7fff001fed39 = t600;
    *(uint64_t*)0x7fff001fed38 = v2805;

    // 0x14171fadb: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t601;
    *(uint8_t*)0x7fff001fed76 = t602;
    *(uint8_t*)0x7fff001fed75 = t603;
    *(uint8_t*)0x7fff001fed74 = t604;
    *(uint8_t*)0x7fff001fed73 = t605;
    *(uint8_t*)0x7fff001fed72 = t606;
    *(uint8_t*)0x7fff001fed71 = t607;
    *(uint64_t*)0x7fff001fed70 = v2818;

    // 0x14171fb09: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb802eafcf9245be7;

    // 0x14171fb0c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14171fb1c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb802eafcf9245be8;

    // 0x14171fb4b: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2911;

    // 0x14171fb5e: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t608;
    *(uint8_t*)0x7fff001fedd6 = t609;
    *(uint8_t*)0x7fff001fedd5 = t610;
    *(uint8_t*)0x7fff001fedd4 = t611;
    *(uint8_t*)0x7fff001fedd3 = t612;
    *(uint8_t*)0x7fff001fedd2 = t613;
    *(uint8_t*)0x7fff001fedd1 = t614;
    *(uint64_t*)0x7fff001fedd0 = v2944;

    // 0x14171fb6a: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t615;
    *(uint8_t*)0x7fff001fed86 = t616;
    *(uint8_t*)0x7fff001fed85 = t617;
    *(uint8_t*)0x7fff001fed84 = t618;
    *(uint8_t*)0x7fff001fed83 = t619;
    *(uint8_t*)0x7fff001fed82 = t620;
    *(uint8_t*)0x7fff001fed81 = t621;
    *(uint64_t*)0x7fff001fed80 = v2957;

    // 0x14171fb79: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v2970;

    // 0x14171fb88: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t622;
    *(uint8_t*)0x7fff001fecce = t623;
    *(uint8_t*)0x7fff001feccd = t624;
    *(uint8_t*)0x7fff001feccc = t625;
    *(uint8_t*)0x7fff001feccb = t626;
    *(uint8_t*)0x7fff001fecca = t627;
    *(uint8_t*)0x7fff001fecc9 = t628;
    *(uint64_t*)0x7fff001fecc8 = v2983;

    // 0x14171fb97: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v2996;

    // 0x14171fba6: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t629;
    *(uint8_t*)0x7fff001fed5e = t630;
    *(uint8_t*)0x7fff001fed5d = t631;
    *(uint8_t*)0x7fff001fed5c = t632;
    *(uint8_t*)0x7fff001fed5b = t633;
    *(uint8_t*)0x7fff001fed5a = t634;
    *(uint8_t*)0x7fff001fed59 = t635;
    *(uint64_t*)0x7fff001fed58 = v3009;

    // 0x14171fbb5: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t636;
    *(uint8_t*)0x7fff001fed2e = t637;
    *(uint8_t*)0x7fff001fed2d = t638;
    *(uint8_t*)0x7fff001fed2c = t639;
    *(uint8_t*)0x7fff001fed2b = t640;
    *(uint8_t*)0x7fff001fed2a = t641;
    *(uint8_t*)0x7fff001fed29 = t642;
    *(uint64_t*)0x7fff001fed28 = v3022;

    // 0x14171fbc4: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t643;
    *(uint8_t*)0x7fff001fed26 = t644;
    *(uint8_t*)0x7fff001fed25 = t645;
    *(uint8_t*)0x7fff001fed24 = t646;
    *(uint8_t*)0x7fff001fed23 = t647;
    *(uint8_t*)0x7fff001fed22 = t648;
    *(uint8_t*)0x7fff001fed21 = t649;
    *(uint64_t*)0x7fff001fed20 = v3035;

    // 0x14171fbd3: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t650;
    *(uint8_t*)0x7fff001fecc6 = t651;
    *(uint8_t*)0x7fff001fecc5 = t652;
    *(uint8_t*)0x7fff001fecc4 = t653;
    *(uint8_t*)0x7fff001fecc3 = t654;
    *(uint8_t*)0x7fff001fecc2 = t655;
    *(uint8_t*)0x7fff001fecc1 = t656;
    *(uint64_t*)0x7fff001fecc0 = v3048;

    // 0x14171fbe2: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3061;

    // 0x14171fbf1: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3074;

    // 0x14171fc00: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t657;
    *(uint8_t*)0x7fff001fed46 = t658;
    *(uint8_t*)0x7fff001fed45 = t659;
    *(uint8_t*)0x7fff001fed44 = t660;
    *(uint8_t*)0x7fff001fed43 = t661;
    *(uint8_t*)0x7fff001fed42 = t662;
    *(uint8_t*)0x7fff001fed41 = t663;
    *(uint64_t*)0x7fff001fed40 = v3087;

    // 0x14171fc11: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001feca7 = t629;
    *(uint8_t*)0x7fff001feca6 = t630;
    *(uint8_t*)0x7fff001feca5 = t631;
    *(uint8_t*)0x7fff001feca4 = t632;
    *(uint8_t*)0x7fff001feca3 = t633;
    *(uint8_t*)0x7fff001feca2 = t634;
    *(uint8_t*)0x7fff001feca1 = t635;
    *(uint64_t*)0x7fff001feca0 = v3009;

    // 0x14171fc49: mov qword ptr [rcx + rax], rbx
    *(uint8_t*)0x7fff001feca7 = t608;
    *(uint8_t*)0x7fff001feca6 = t609;
    *(uint8_t*)0x7fff001feca5 = t610;
    *(uint8_t*)0x7fff001feca4 = t611;
    *(uint8_t*)0x7fff001feca3 = t612;
    *(uint8_t*)0x7fff001feca2 = t613;
    *(uint8_t*)0x7fff001feca1 = t614;
    *(uint64_t*)0x7fff001feca0 = v2944;

    // 0x14171fc81: mov qword ptr [rcx + rax], r8
    *(uint64_t*)0x7fff001feca0 = v2911;

    // 0x14171fcb9: mov qword ptr [rcx + rax], r10
    *(uint8_t*)0x7fff001feca7 = t615;
    *(uint8_t*)0x7fff001feca6 = t616;
    *(uint8_t*)0x7fff001feca5 = t617;
    *(uint8_t*)0x7fff001feca4 = t618;
    *(uint8_t*)0x7fff001feca3 = t619;
    *(uint8_t*)0x7fff001feca2 = t620;
    *(uint8_t*)0x7fff001feca1 = t621;
    *(uint64_t*)0x7fff001feca0 = v2957;

    // 0x14171fcf1: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001feca7 = t650;
    *(uint8_t*)0x7fff001feca6 = t651;
    *(uint8_t*)0x7fff001feca5 = t652;
    *(uint8_t*)0x7fff001feca4 = t653;
    *(uint8_t*)0x7fff001feca3 = t654;
    *(uint8_t*)0x7fff001feca2 = t655;
    *(uint8_t*)0x7fff001feca1 = t656;
    *(uint64_t*)0x7fff001feca0 = v3048;

    // 0x14171fd18: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2877;

    // 0x14171fd39: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3370;

    // 0x14171fd64: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3485;

    // 0x14171fd95: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3534;

    // 0x14171fddd: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x14171fe07: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3670;

    // 0x14171fe18: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v2831;

    // 0x14171fe23: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xb1;
    *(uint8_t*)0x7fff001fed36 = 0x84;
    *(uint8_t*)0x7fff001fed35 = 0x70;
    *(uint8_t*)0x7fff001fed34 = 0xf0;
    *(uint8_t*)0x7fff001fed33 = 0x7c;
    *(uint8_t*)0x7fff001fed32 = 0x12;
    *(uint8_t*)0x7fff001fed31 = 0xe1;
    *(uint64_t*)0x7fff001fed30 = v3706;

    // 0x14171fe57: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3756;

    // 0x14171fe6b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14171fe72: mov byte ptr [rbp - 3], dil
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14171fe80: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v3553;

    // 0x14171feb0: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001feca7 = t664;
    *(uint8_t*)0x7fff001feca6 = t665;
    *(uint8_t*)0x7fff001feca5 = t666;
    *(uint8_t*)0x7fff001feca4 = t667;
    *(uint8_t*)0x7fff001feca3 = t668;
    *(uint8_t*)0x7fff001feca2 = t669;
    *(uint8_t*)0x7fff001feca1 = t670;
    *(uint64_t*)0x7fff001feca0 = v3855;

    // 0x14171febe: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3784;

    // 0x14171fece: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14171fed7: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3914;

    // 0x14171ff11: mov qword ptr [rcx + r15], r12
    *(uint8_t*)0x7fff001feca7 = t671;
    *(uint8_t*)0x7fff001feca6 = t672;
    *(uint8_t*)0x7fff001feca5 = t673;
    *(uint8_t*)0x7fff001feca4 = t674;
    *(uint8_t*)0x7fff001feca3 = t675;
    *(uint8_t*)0x7fff001feca2 = t676;
    *(uint8_t*)0x7fff001feca1 = t677;
    *(uint64_t*)0x7fff001feca0 = v3969;

    // 0x14171ff2f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14171ff3a: mov dword ptr [rbp - 0xe8], ecx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x1;
    *(uint32_t*)0x7fff001fed48 = 0x1;

    // 0x14171ff5c: cmp r14, rax
    *(bytes<0>*)<sym> = 0x79abe96fd4586760;

    // 0x14171ff75: mov qword ptr [rdi + r15], rax
    *(uint64_t*)0x7fff001feca0 = v4068;

    // 0x14171ffa6: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0xd7;
    *(uint8_t*)0x7fff001fecf6 = 0x33;
    *(uint8_t*)0x7fff001fecf5 = 0x24;
    *(uint8_t*)0x7fff001fecf4 = 0x11;
    *(uint8_t*)0x7fff001fecf3 = 0x78;
    *(uint8_t*)0x7fff001fecf2 = 0x1d;
    *(uint8_t*)0x7fff001fecf1 = 0x33;
    *(uint64_t*)0x7fff001fecf0 = v4136;

    // 0x14171ffbc: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x81;
    *(uint8_t*)0x7fff001fece6 = 0xd8;
    *(uint8_t*)0x7fff001fece5 = 0x76;
    *(uint8_t*)0x7fff001fece4 = 0x11;
    *(uint8_t*)0x7fff001fece3 = 0xdc;
    *(uint8_t*)0x7fff001fece2 = 0x8e;
    *(uint8_t*)0x7fff001fece1 = 0xa9;
    *(uint64_t*)0x7fff001fece0 = v4163;

    // 0x14171ffc7: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4182;

    // 0x14171ffe6: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0x81d87611dc8ea9a2;

    // 0x141720009: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3744;

    // 0x141720045: mov dword ptr [rdx + rcx], eax
    *(uint32_t*)0x7fff001feca0 = 0xe293869e;

    // 0x1417200a2: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v4272;

    // 0x1417200d7: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4092;

    // 0x141720120: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001feca7 = 0x81;
    *(uint8_t*)0x7fff001feca6 = 0x96;
    *(uint8_t*)0x7fff001feca5 = 0x87;
    *(uint8_t*)0x7fff001feca4 = 0x52;
    *(uint8_t*)0x7fff001feca3 = 0xdf;
    *(uint8_t*)0x7fff001feca2 = 0xa2;
    *(uint8_t*)0x7fff001feca1 = 0x9e;
    *(uint64_t*)0x7fff001feca0 = v4577;

    // 0x141720133: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = v1039;
    *(uint8_t*)0x7fff001fee26 = v1037;
    *(uint8_t*)0x7fff001fee25 = v1035;
    *(uint8_t*)0x7fff001fee24 = v1033;
    *(uint8_t*)0x7fff001fee23 = v1031;
    *(uint8_t*)0x7fff001fee22 = v1029;
    *(uint8_t*)0x7fff001fee21 = v1027;
    *(uint64_t*)0x7fff001fee20 = v4612;

    // 0x1417201a9: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t678;
    *(uint8_t*)0x7fff001fed96 = t679;
    *(uint8_t*)0x7fff001fed95 = t680;
    *(uint8_t*)0x7fff001fed94 = t681;
    *(uint8_t*)0x7fff001fed93 = t682;
    *(uint8_t*)0x7fff001fed92 = t683;
    *(uint8_t*)0x7fff001fed91 = t684;
    *(uint64_t*)0x7fff001fed90 = v4738;

    // 0x1417201ec: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t685;
    *(uint8_t*)0x7fff001fed8e = t686;
    *(uint8_t*)0x7fff001fed8d = t687;
    *(uint8_t*)0x7fff001fed8c = t688;
    *(uint8_t*)0x7fff001fed8b = t689;
    *(uint8_t*)0x7fff001fed8a = t690;
    *(uint8_t*)0x7fff001fed89 = t691;
    *(uint64_t*)0x7fff001fed88 = v4818;

    // 0x14172023a: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t692;
    *(uint8_t*)0x7fff001fedae = t693;
    *(uint8_t*)0x7fff001fedad = t694;
    *(uint8_t*)0x7fff001fedac = t695;
    *(uint8_t*)0x7fff001fedab = t696;
    *(uint8_t*)0x7fff001fedaa = t697;
    *(uint8_t*)0x7fff001feda9 = t698;
    *(uint64_t*)0x7fff001feda8 = v4914;

    // 0x141720249: and eax, edx
    *(bytes<0>*)<sym> = t699;

    // 0x141720280: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t700;
    *(uint8_t*)0x7fff001fede6 = t701;
    *(uint8_t*)0x7fff001fede5 = t702;
    *(uint8_t*)0x7fff001fede4 = t703;
    *(uint8_t*)0x7fff001fede3 = t704;
    *(uint8_t*)0x7fff001fede2 = t705;
    *(uint8_t*)0x7fff001fede1 = t706;
    *(uint64_t*)0x7fff001fede0 = v4944;

    // 0x1417202ac: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0xdc;
    *(uint8_t*)0x7fff001fee0e = 0x78;
    *(uint8_t*)0x7fff001fee0d = 0xe6;
    *(uint8_t*)0x7fff001fee0c = 0x87;
    *(uint8_t*)0x7fff001fee0b = 0x6a;
    *(uint8_t*)0x7fff001fee0a = 0x13;
    *(uint8_t*)0x7fff001fee09 = 0x3f;
    *(uint64_t*)0x7fff001fee08 = v4535;

    // 0x1417202cd: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t707;
    *(uint8_t*)0x7fff001fee1e = t708;
    *(uint8_t*)0x7fff001fee1d = t709;
    *(uint8_t*)0x7fff001fee1c = t710;
    *(uint8_t*)0x7fff001fee1b = t711;
    *(uint8_t*)0x7fff001fee1a = t712;
    *(uint8_t*)0x7fff001fee19 = t713;
    *(uint64_t*)0x7fff001fee18 = v5086;

    // 0x14172035d: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t714;
    *(uint8_t*)0x7fff001feda6 = t715;
    *(uint8_t*)0x7fff001feda5 = t716;
    *(uint8_t*)0x7fff001feda4 = t717;
    *(uint8_t*)0x7fff001feda3 = t718;
    *(uint8_t*)0x7fff001feda2 = t719;
    *(uint8_t*)0x7fff001feda1 = t720;
    *(uint64_t*)0x7fff001feda0 = v5248;

    // 0x1417203a0: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t721;
    *(uint8_t*)0x7fff001fecfe = t722;
    *(uint8_t*)0x7fff001fecfd = t723;
    *(uint8_t*)0x7fff001fecfc = t724;
    *(uint8_t*)0x7fff001fecfb = t725;
    *(uint8_t*)0x7fff001fecfa = t726;
    *(uint8_t*)0x7fff001fecf9 = t727;
    *(uint64_t*)0x7fff001fecf8 = v5322;

    // 0x14172042a: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t728;
    *(uint8_t*)0x7fff001fedc6 = t729;
    *(uint8_t*)0x7fff001fedc5 = t730;
    *(uint8_t*)0x7fff001fedc4 = t731;
    *(uint8_t*)0x7fff001fedc3 = t732;
    *(uint8_t*)0x7fff001fedc2 = t733;
    *(uint8_t*)0x7fff001fedc1 = t734;
    *(uint64_t*)0x7fff001fedc0 = v5487;

    // 0x141720444: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t735;
    *(uint8_t*)0x7fff001fed9e = t736;
    *(uint8_t*)0x7fff001fed9d = t737;
    *(uint8_t*)0x7fff001fed9c = t738;
    *(uint8_t*)0x7fff001fed9b = t739;
    *(uint8_t*)0x7fff001fed9a = t740;
    *(uint8_t*)0x7fff001fed99 = t741;
    *(uint64_t*)0x7fff001fed98 = v5523;

    // 0x14172048f: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t742;
    *(uint8_t*)0x7fff001fedb6 = t743;
    *(uint8_t*)0x7fff001fedb5 = t744;
    *(uint8_t*)0x7fff001fedb4 = t745;
    *(uint8_t*)0x7fff001fedb3 = t746;
    *(uint8_t*)0x7fff001fedb2 = t747;
    *(uint8_t*)0x7fff001fedb1 = t748;
    *(uint64_t*)0x7fff001fedb0 = v5612;

    // 0x1417204bb: and eax, ebx
    *(bytes<0>*)<sym> = t749;

    // 0x1417204c0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t750;
    *(uint8_t*)0x7fff001fee16 = t751;
    *(uint8_t*)0x7fff001fee15 = t752;
    *(uint8_t*)0x7fff001fee14 = t753;
    *(uint8_t*)0x7fff001fee13 = t754;
    *(uint8_t*)0x7fff001fee12 = t755;
    *(uint8_t*)0x7fff001fee11 = t756;
    *(uint64_t*)0x7fff001fee10 = v5673;

    // 0x1417204ce: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t757;
    *(uint8_t*)0x7fff001fed06 = t758;
    *(uint8_t*)0x7fff001fed05 = t759;
    *(uint8_t*)0x7fff001fed04 = t760;
    *(uint8_t*)0x7fff001fed03 = t761;
    *(uint8_t*)0x7fff001fed02 = t762;
    *(uint8_t*)0x7fff001fed01 = t763;
    *(uint64_t*)0x7fff001fed00 = v5704;

    // 0x1417205e0: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6019;

    // 0x141720635: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t764;
    *(uint8_t*)0x7fff001fedbe = t765;
    *(uint8_t*)0x7fff001fedbd = t766;
    *(uint8_t*)0x7fff001fedbc = t767;
    *(uint8_t*)0x7fff001fedbb = t768;
    *(uint8_t*)0x7fff001fedba = t769;
    *(uint8_t*)0x7fff001fedb9 = t770;
    *(uint64_t*)0x7fff001fedb8 = v6125;

    // 0x141720677: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x56;
    *(uint8_t*)0x7fff001fed0e = 0xd9;
    *(uint8_t*)0x7fff001fed0d = 0x48;
    *(uint8_t*)0x7fff001fed0c = 0x25;
    *(uint8_t*)0x7fff001fed0b = 0x7b;
    *(uint8_t*)0x7fff001fed0a = 0xad;
    *(uint8_t*)0x7fff001fed09 = 0x8e;
    *(uint64_t*)0x7fff001fed08 = v6207;

    // 0x141720681: and r10d, eax
    *(bytes<0>*)<sym> = t771;

    // 0x141720684: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t772;
    *(uint8_t*)0x7fff001fedf6 = t773;
    *(uint8_t*)0x7fff001fedf5 = t774;
    *(uint8_t*)0x7fff001fedf4 = t775;
    *(uint8_t*)0x7fff001fedf3 = t776;
    *(uint8_t*)0x7fff001fedf2 = t777;
    *(uint8_t*)0x7fff001fedf1 = t778;
    *(uint64_t*)0x7fff001fedf0 = v6228;

    // 0x1417206a8: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6280;

    // 0x141720733: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6445;

    // 0x14172074a: cmp r12, rax
    *(bytes<0>*)<sym> = t779;

    // 0x141720753: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6486;

    // 0x141720793: cmp rbx, rax
    *(bytes<0>*)<sym> = t780;

    // 0x141720799: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = t781;
    *(uint8_t*)0x7fff001fee2e = t781;

    // 0x1417207c8: mov esi, r12d
    *(bytes<0>*)<sym> = t782;

    // 0x1417207e0: cmp rbx, rax
    *(bytes<0>*)<sym> = t783;

    // 0x1417207e6: mov edi, ecx
    *(bytes<0>*)<sym> = t784;

    // 0x1417207e8: mov dword ptr [rbp - 0xe4], ecx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = t785;
    *(uint32_t*)0x7fff001fed4c = t784;

    // 0x141720851: movzx edx, sil
    *(bytes<0>*)<sym> = t786;
    *(bytes<0>*)<sym> = t787;

    // 0x141720855: and edx, edi
    *(bytes<0>*)<sym> = t788;

    // 0x141720857: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t789;
    *(uint8_t*)0x7fff001fee26 = t790;
    *(uint8_t*)0x7fff001fee25 = t791;
    *(uint8_t*)0x7fff001fee24 = t792;
    *(uint8_t*)0x7fff001fee23 = t793;
    *(uint8_t*)0x7fff001fee22 = t794;
    *(uint8_t*)0x7fff001fee21 = t795;
    *(uint64_t*)0x7fff001fee20 = v6824;

    // 0x141720862: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t796;
    *(uint8_t*)0x7fff001fedbe = t797;
    *(uint8_t*)0x7fff001fedbd = t798;
    *(uint8_t*)0x7fff001fedbc = t799;
    *(uint8_t*)0x7fff001fedbb = t800;
    *(uint8_t*)0x7fff001fedba = t801;
    *(uint8_t*)0x7fff001fedb9 = t802;
    *(uint64_t*)0x7fff001fedb8 = v6846;

    // 0x141720889: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t803;
    *(uint8_t*)0x7fff001fed96 = t804;
    *(uint8_t*)0x7fff001fed95 = t805;
    *(uint8_t*)0x7fff001fed94 = t806;
    *(uint8_t*)0x7fff001fed93 = t807;
    *(uint8_t*)0x7fff001fed92 = t808;
    *(uint8_t*)0x7fff001fed91 = t809;
    *(uint64_t*)0x7fff001fed90 = v6885;

    // 0x14172089c: mov eax, r11d
    *(bytes<0>*)<sym> = t810;

    // 0x14172089f: and eax, edx
    *(bytes<0>*)<sym> = t811;

    // 0x1417208a1: add eax, eax
    *(bytes<0>*)<sym> = t812;

    // 0x1417208a3: lea ebx, [r11 + rdx]
    *(bytes<0>*)<sym> = t813;

    // 0x1417208ad: and ebx, r12d
    *(bytes<0>*)<sym> = t814;

    // 0x1417208b0: neg eax
    *(bytes<0>*)<sym> = t815;

    // 0x1417208b2: add eax, r11d
    *(bytes<0>*)<sym> = t816;

    // 0x1417208b5: add eax, 0xbfd82
    *(bytes<0>*)<sym> = t817;

    // 0x1417208ba: and eax, r12d
    *(bytes<0>*)<sym> = t818;

    // 0x1417208cb: and ecx, 0xffe6a4f6
    *(bytes<0>*)<sym> = t819;

    // 0x1417208d3: cmp ebx, edx
    *(bytes<0>*)<sym> = t820;

    // 0x1417208db: cmp eax, ebx
    *(bytes<0>*)<sym> = t821;

    // 0x1417208e0: add esi, edi
    *(bytes<0>*)<sym> = t822;

    // 0x1417208e8: lea r8d, [rsi + r9]
    *(bytes<0>*)<sym> = t823;

    // 0x1417208ef: sub r8d, ecx
    *(bytes<0>*)<sym> = t824;

    // 0x1417208f2: sub r8d, edx
    *(bytes<0>*)<sym> = t825;

    // 0x1417208ff: and ebx, r12d
    *(bytes<0>*)<sym> = t826;

    // 0x141720902: and r14d, r12d
    *(bytes<0>*)<sym> = t827;

    // 0x141720913: and r10d, 0x5c0c
    *(bytes<0>*)<sym> = t828;

    // 0x14172091d: test esi, 0xffffff
    *(bytes<0>*)<sym> = t829;

    // 0x141720927: and r15d, edi
    *(bytes<0>*)<sym> = t830;

    // 0x14172092c: cmp ebx, r9d
    *(bytes<0>*)<sym> = t831;

    // 0x141720933: or esi, r15d
    *(bytes<0>*)<sym> = t832;

    // 0x141720938: cmp r14d, ebx
    *(bytes<0>*)<sym> = t833;

    // 0x14172094e: mov qword ptr [r14 + r9 - 0xe0], rbx
    *(uint8_t*)0x7fff001ff00f = t834;
    *(uint8_t*)0x7fff001ff00e = t835;
    *(uint8_t*)0x7fff001ff00d = t836;
    *(uint8_t*)0x7fff001ff00c = t837;
    *(uint8_t*)0x7fff001ff00b = t838;
    *(uint8_t*)0x7fff001ff00a = t839;
    *(uint8_t*)0x7fff001ff009 = t840;
    *(uint64_t*)0x7fff001ff008 = v7195;

    // 0x141720956: or ecx, edx
    *(bytes<0>*)<sym> = t841;

    // 0x141720958: neg ecx
    *(bytes<0>*)<sym> = t842;

    // 0x14172095c: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t843;

    // 0x141720965: and ebx, edx
    *(bytes<0>*)<sym> = t844;

    // 0x141720967: or ebx, edi
    *(bytes<0>*)<sym> = t845;

    // 0x141720969: or ebx, r10d
    *(bytes<0>*)<sym> = t846;

    // 0x14172096c: add esi, r8d
    *(bytes<0>*)<sym> = t847;

    // 0x14172096f: sub esi, ebx
    *(bytes<0>*)<sym> = t848;

    // 0x141720971: add esi, 0xffffae06
    *(bytes<0>*)<sym> = t849;

    // 0x1417209cc: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t850;
    *(uint8_t*)0x7fff001fee1e = t851;
    *(uint8_t*)0x7fff001fee1d = t852;
    *(uint8_t*)0x7fff001fee1c = t853;
    *(uint8_t*)0x7fff001fee1b = t854;
    *(uint8_t*)0x7fff001fee1a = t855;
    *(uint8_t*)0x7fff001fee19 = t856;
    *(uint64_t*)0x7fff001fee18 = v7388;

    // 0x1417209eb: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t857;
    *(uint8_t*)0x7fff001fedee = t858;
    *(uint8_t*)0x7fff001feded = t859;
    *(uint8_t*)0x7fff001fedec = t860;
    *(uint8_t*)0x7fff001fedeb = t861;
    *(uint8_t*)0x7fff001fedea = t862;
    *(uint8_t*)0x7fff001fede9 = t863;
    *(uint64_t*)0x7fff001fede8 = v7440;

    // 0x1417209f6: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t864;
    *(uint8_t*)0x7fff001fed5e = t865;
    *(uint8_t*)0x7fff001fed5d = t866;
    *(uint8_t*)0x7fff001fed5c = t867;
    *(uint8_t*)0x7fff001fed5b = t868;
    *(uint8_t*)0x7fff001fed5a = t869;
    *(uint8_t*)0x7fff001fed59 = t870;
    *(uint64_t*)0x7fff001fed58 = v7462;

    // 0x141720a58: and edx, r13d
    *(bytes<0>*)<sym> = t871;

    // 0x141720a5b: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t872;
    *(uint8_t*)0x7fff001fed8e = t873;
    *(uint8_t*)0x7fff001fed8d = t874;
    *(uint8_t*)0x7fff001fed8c = t875;
    *(uint8_t*)0x7fff001fed8b = t876;
    *(uint8_t*)0x7fff001fed8a = t877;
    *(uint8_t*)0x7fff001fed89 = t878;
    *(uint64_t*)0x7fff001fed88 = v7563;

    // 0x141720a72: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t879;
    *(uint8_t*)0x7fff001fed9e = t880;
    *(uint8_t*)0x7fff001fed9d = t881;
    *(uint8_t*)0x7fff001fed9c = t882;
    *(uint8_t*)0x7fff001fed9b = t883;
    *(uint8_t*)0x7fff001fed9a = t884;
    *(uint8_t*)0x7fff001fed99 = t885;
    *(uint64_t*)0x7fff001fed98 = v7601;

    // 0x141720adc: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t886;
    *(uint8_t*)0x7fff001feda6 = t887;
    *(uint8_t*)0x7fff001feda5 = t888;
    *(uint8_t*)0x7fff001feda4 = t889;
    *(uint8_t*)0x7fff001feda3 = t890;
    *(uint8_t*)0x7fff001feda2 = t891;
    *(uint8_t*)0x7fff001feda1 = t892;
    *(uint64_t*)0x7fff001feda0 = v7599;

    // 0x141720ae6: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t893;
    *(uint8_t*)0x7fff001fed86 = t894;
    *(uint8_t*)0x7fff001fed85 = t895;
    *(uint8_t*)0x7fff001fed84 = t896;
    *(uint8_t*)0x7fff001fed83 = t897;
    *(uint8_t*)0x7fff001fed82 = t898;
    *(uint8_t*)0x7fff001fed81 = t899;
    *(uint64_t*)0x7fff001fed80 = v7720;

    // 0x141720b4e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t900;
    *(uint8_t*)0x7fff001fedd6 = t901;
    *(uint8_t*)0x7fff001fedd5 = t902;
    *(uint8_t*)0x7fff001fedd4 = t903;
    *(uint8_t*)0x7fff001fedd3 = t904;
    *(uint8_t*)0x7fff001fedd2 = t905;
    *(uint8_t*)0x7fff001fedd1 = t906;
    *(uint64_t*)0x7fff001fedd0 = v7843;

    // 0x141720b5c: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint32_t*)0x7fff001fedb0 = 0x1ff000;

    // 0x141720b5f: mov ebx, ecx
    *(bytes<0>*)<sym> = t907;

    // 0x141720b61: and ebx, r12d
    *(bytes<0>*)<sym> = t908;

    // 0x141720b64: lea eax, [rcx + r10]
    *(bytes<0>*)<sym> = t909;

    // 0x141720b68: and eax, r12d
    *(bytes<0>*)<sym> = t910;

    // 0x141720b78: mov dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x7f;
    *(uint8_t*)0x7fff001feda9 = 0xff;
    *(uint32_t*)0x7fff001feda8 = 0x7fff00;

    // 0x141720b85: mov edi, r8d
    *(bytes<0>*)<sym> = t911;

    // 0x141720b88: and edi, r12d
    *(bytes<0>*)<sym> = t912;

    // 0x141720b8d: cmp ebx, eax
    *(bytes<0>*)<sym> = t913;

    // 0x141720b92: lea ebx, [rdx + r15]
    *(bytes<0>*)<sym> = t914;

    // 0x141720b96: add r8d, ebx
    *(bytes<0>*)<sym> = t915;

    // 0x141720ba3: and r9d, r12d
    *(bytes<0>*)<sym> = t916;

    // 0x141720bad: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8002;

    // 0x141720bb5: add ecx, r8d
    *(bytes<0>*)<sym> = t917;

    // 0x141720bbb: cmp edi, r9d
    *(bytes<0>*)<sym> = t918;

    // 0x141720bc4: test ebx, 0xffffff
    *(bytes<0>*)<sym> = t919;

    // 0x141720bce: and edi, edx
    *(bytes<0>*)<sym> = t920;

    // 0x141720bd0: or edi, r8d
    *(bytes<0>*)<sym> = t921;

    // 0x141720bd3: add edi, ecx
    *(bytes<0>*)<sym> = t922;

    // 0x141720c3e: mov esi, eax
    *(bytes<0>*)<sym> = t923;

    // 0x141720c40: and esi, r12d
    *(bytes<0>*)<sym> = t924;

    // 0x141720c50: mov edi, edx
    *(bytes<0>*)<sym> = t925;

    // 0x141720c52: or edi, r13d
    *(bytes<0>*)<sym> = t926;

    // 0x141720c55: lea ebx, [r11 - 1]
    *(bytes<0>*)<sym> = t927;

    // 0x141720c5c: and ebx, r12d
    *(bytes<0>*)<sym> = t928;

    // 0x141720c62: cmp ebx, r12d
    *(bytes<0>*)<sym> = t929;

    // 0x141720c6c: cmp esi, ebx
    *(bytes<0>*)<sym> = t930;

    // 0x141720c72: add edx, r8d
    *(bytes<0>*)<sym> = t931;

    // 0x141720c75: lea eax, [rdx + r13]
    *(bytes<0>*)<sym> = t932;

    // 0x141720c7b: sub eax, edi
    *(bytes<0>*)<sym> = t933;

    // 0x141720c7d: sub eax, r9d
    *(bytes<0>*)<sym> = t934;

    // 0x141720c87: mov esi, ecx
    *(bytes<0>*)<sym> = t935;

    // 0x141720c89: and esi, 0xffffff
    *(bytes<0>*)<sym> = t936;

    // 0x141720c92: and ebx, r12d
    *(bytes<0>*)<sym> = t937;

    // 0x141720c95: and r11d, r12d
    *(bytes<0>*)<sym> = t938;

    // 0x141720c9a: test edx, 0xffffff
    *(bytes<0>*)<sym> = t939;

    // 0x141720ca3: and ecx, r8d
    *(bytes<0>*)<sym> = t940;

    // 0x141720ca8: cmp ebx, r13d
    *(bytes<0>*)<sym> = t941;

    // 0x141720cae: or eax, ecx
    *(bytes<0>*)<sym> = t942;

    // 0x141720cb0: add edi, r9d
    *(bytes<0>*)<sym> = t943;

    // 0x141720cb3: neg edi
    *(bytes<0>*)<sym> = t944;

    // 0x141720cb7: test edi, 0xfff001
    *(bytes<0>*)<sym> = t945;

    // 0x141720cc0: and ecx, r9d
    *(bytes<0>*)<sym> = t946;

    // 0x141720cc5: cmp r11d, ebx
    *(bytes<0>*)<sym> = t947;

    // 0x141720ccb: or edx, ecx
    *(bytes<0>*)<sym> = t948;

    // 0x141720ccd: sub eax, edx
    *(bytes<0>*)<sym> = t949;

    // 0x141720d47: add edx, eax
    *(bytes<0>*)<sym> = t950;

    // 0x141720d49: and edx, r12d
    *(bytes<0>*)<sym> = t951;

    // 0x141720d55: cmp dword ptr [rbp - 0x80], edx
    *(bytes<0>*)<sym> = t952;

    // 0x141720d5b: add edi, ebx
    *(bytes<0>*)<sym> = t953;

    // 0x141720d5d: add r15d, edi
    *(bytes<0>*)<sym> = t954;

    // 0x141720d60: and r12d, r15d
    *(bytes<0>*)<sym> = t955;

    // 0x141720d6e: add eax, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t956;

    // 0x141720d74: cmp dword ptr [rbp - 0x88], r12d
    *(bytes<0>*)<sym> = t957;

    // 0x141720d86: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t958;
    *(uint8_t*)0x7fff001fee46 = t959;
    *(uint8_t*)0x7fff001fee45 = t960;
    *(uint8_t*)0x7fff001fee44 = t961;
    *(uint8_t*)0x7fff001fee43 = t962;
    *(uint8_t*)0x7fff001fee42 = t963;
    *(uint8_t*)0x7fff001fee41 = t964;
    *(uint64_t*)0x7fff001fee40 = v8737;

    // 0x141720d91: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t965;
    *(uint8_t*)0x7fff001fee4e = t966;
    *(uint8_t*)0x7fff001fee4d = t967;
    *(uint8_t*)0x7fff001fee4c = t968;
    *(uint8_t*)0x7fff001fee4b = t969;
    *(uint8_t*)0x7fff001fee4a = t970;
    *(uint8_t*)0x7fff001fee49 = t971;
    *(uint64_t*)0x7fff001fee48 = v8750;

    // 0x141720d9d: mov qword ptr [r12 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t972;
    *(uint8_t*)0x7fff001fee76 = t973;
    *(uint8_t*)0x7fff001fee75 = t974;
    *(uint8_t*)0x7fff001fee74 = t975;
    *(uint8_t*)0x7fff001fee73 = t976;
    *(uint8_t*)0x7fff001fee72 = t977;
    *(uint8_t*)0x7fff001fee71 = t978;
    *(uint64_t*)0x7fff001fee70 = v8763;

    // 0x141720da6: mov qword ptr [r12 + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t979;
    *(uint8_t*)0x7fff001fee96 = t980;
    *(uint8_t*)0x7fff001fee95 = t981;
    *(uint8_t*)0x7fff001fee94 = t982;
    *(uint8_t*)0x7fff001fee93 = t983;
    *(uint8_t*)0x7fff001fee92 = t984;
    *(uint8_t*)0x7fff001fee91 = t985;
    *(uint64_t*)0x7fff001fee90 = v8776;

    // 0x141720db2: mov qword ptr [r12 + 0x88], r14
    *(uint8_t*)0x7fff001feecf = t986;
    *(uint8_t*)0x7fff001feece = t987;
    *(uint8_t*)0x7fff001feecd = t988;
    *(uint8_t*)0x7fff001feecc = t989;
    *(uint8_t*)0x7fff001feecb = t990;
    *(uint8_t*)0x7fff001feeca = t991;
    *(uint8_t*)0x7fff001feec9 = t992;
    *(uint64_t*)0x7fff001feec8 = v8789;

    // 0x141720dba: mov qword ptr [r12 + 0xa8], r10
    *(uint8_t*)0x7fff001feeef = t993;
    *(uint8_t*)0x7fff001feeee = t994;
    *(uint8_t*)0x7fff001feeed = t995;
    *(uint8_t*)0x7fff001feeec = t996;
    *(uint8_t*)0x7fff001feeeb = t997;
    *(uint8_t*)0x7fff001feeea = t998;
    *(uint8_t*)0x7fff001feee9 = t999;
    *(uint64_t*)0x7fff001feee8 = v8205;

    // 0x141720dc2: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t1000;
    *(uint8_t*)0x7fff001fef2e = t1001;
    *(uint8_t*)0x7fff001fef2d = t1002;
    *(uint8_t*)0x7fff001fef2c = t1003;
    *(uint8_t*)0x7fff001fef2b = t1004;
    *(uint8_t*)0x7fff001fef2a = t1005;
    *(uint8_t*)0x7fff001fef29 = t1006;
    *(uint64_t*)0x7fff001fef28 = v8592;

    // 0x141720dd0: test edi, 0xffffff
    *(bytes<0>*)<sym> = t1007;

    // 0x141720dd9: and ecx, ebx
    *(bytes<0>*)<sym> = t1008;

    // 0x141720ddb: or ecx, r8d
    *(bytes<0>*)<sym> = t1009;

    // 0x141720dde: add ecx, eax
    *(bytes<0>*)<sym> = t1010;

    // 0x141720e53: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t1011;
    *(uint8_t*)0x7fff001fef36 = t1012;
    *(uint8_t*)0x7fff001fef35 = t1013;
    *(uint8_t*)0x7fff001fef34 = t1014;
    *(uint8_t*)0x7fff001fef33 = t1015;
    *(uint8_t*)0x7fff001fef32 = t1016;
    *(uint8_t*)0x7fff001fef31 = t1017;
    *(uint64_t*)0x7fff001fef30 = v8991;

    // 0x141720e62: mov eax, r10d
    *(bytes<0>*)<sym> = t1018;

    // 0x141720e80: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t1019;
    *(uint8_t*)0x7fff001fef66 = t1020;
    *(uint8_t*)0x7fff001fef65 = t1021;
    *(uint8_t*)0x7fff001fef64 = t1022;
    *(uint8_t*)0x7fff001fef63 = t1023;
    *(uint8_t*)0x7fff001fef62 = t1024;
    *(uint8_t*)0x7fff001fef61 = t1025;
    *(uint64_t*)0x7fff001fef60 = v9033;

    // 0x141720ea0: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t1026;
    *(uint8_t*)0x7fff001fef96 = t1027;
    *(uint8_t*)0x7fff001fef95 = t1028;
    *(uint8_t*)0x7fff001fef94 = t1029;
    *(uint8_t*)0x7fff001fef93 = t1030;
    *(uint8_t*)0x7fff001fef92 = t1031;
    *(uint8_t*)0x7fff001fef91 = t1032;
    *(uint64_t*)0x7fff001fef90 = v9068;

    // 0x141720ee0: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t1033;
    *(uint8_t*)0x7fff001fef9e = t1034;
    *(uint8_t*)0x7fff001fef9d = t1035;
    *(uint8_t*)0x7fff001fef9c = t1036;
    *(uint8_t*)0x7fff001fef9b = t1037;
    *(uint8_t*)0x7fff001fef9a = t1038;
    *(uint8_t*)0x7fff001fef99 = t1039;
    *(uint64_t*)0x7fff001fef98 = v9130;

    // 0x141720f22: mov ebx, dword ptr [rbp - 0xe4]
    *(bytes<0>*)<sym> = t784;

    // 0x141720f40: movzx edx, bl
    *(bytes<0>*)<sym> = t1040;
    *(bytes<0>*)<sym> = t1041;

    // 0x141720f4a: and ebx, edx
    *(bytes<0>*)<sym> = t1042;

    // 0x141720f92: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t1043;
    *(uint8_t*)0x7fff001fefa6 = t1044;
    *(uint8_t*)0x7fff001fefa5 = t1045;
    *(uint8_t*)0x7fff001fefa4 = t1046;
    *(uint8_t*)0x7fff001fefa3 = t1047;
    *(uint8_t*)0x7fff001fefa2 = t1048;
    *(uint8_t*)0x7fff001fefa1 = t1049;
    *(uint64_t*)0x7fff001fefa0 = v9325;

    // 0x141720f9a: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t1050;
    *(uint8_t*)0x7fff001fefae = t1051;
    *(uint8_t*)0x7fff001fefad = t1052;
    *(uint8_t*)0x7fff001fefac = t1053;
    *(uint8_t*)0x7fff001fefab = t1054;
    *(uint8_t*)0x7fff001fefaa = t1055;
    *(uint8_t*)0x7fff001fefa9 = t1056;
    *(uint64_t*)0x7fff001fefa8 = v9333;

    // 0x141720fcd: mov eax, esi
    *(bytes<0>*)<sym> = t1057;

    // 0x141720fe0: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1058;
    *(uint8_t*)0x7fff001fefb6 = t1059;
    *(uint8_t*)0x7fff001fefb5 = t1060;
    *(uint8_t*)0x7fff001fefb4 = t1061;
    *(uint8_t*)0x7fff001fefb3 = t1062;
    *(uint8_t*)0x7fff001fefb2 = t1063;
    *(uint8_t*)0x7fff001fefb1 = t1064;
    *(uint64_t*)0x7fff001fefb0 = v9450;

    // 0x14172105b: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1065;
    *(uint8_t*)0x7fff001fefde = t1066;
    *(uint8_t*)0x7fff001fefdd = t1067;
    *(uint8_t*)0x7fff001fefdc = t1068;
    *(uint8_t*)0x7fff001fefdb = t1069;
    *(uint8_t*)0x7fff001fefda = t1070;
    *(uint8_t*)0x7fff001fefd9 = t1071;
    *(uint64_t*)0x7fff001fefd8 = v9573;

    // 0x141721077: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xa0;
    *(uint8_t*)0x7fff001fefe6 = 0xdb;
    *(uint8_t*)0x7fff001fefe5 = 0x5e;
    *(uint8_t*)0x7fff001fefe4 = 0x5f;
    *(uint8_t*)0x7fff001fefe3 = 0x3a;
    *(uint8_t*)0x7fff001fefe2 = 0x43;
    *(uint8_t*)0x7fff001fefe1 = 0xa1;
    *(uint64_t*)0x7fff001fefe0 = v9602;

    // 0x14049bac5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xba;
    *(uint64_t*)0x7fff001fee38 = 0x14049baca;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t1072;

    // 0x14049bad2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xba;
    *(uint64_t*)0x7fff001feff8 = 0x14049bad6;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1073;
    *(uint8_t*)0x0 = t1073;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1074;
    *(uint8_t*)0x0 = t1074;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1075;
    *(uint8_t*)0x0 = t1075;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1076;
    *(uint8_t*)0x0 = t1076;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1077;
    *(uint8_t*)0x0 = t1077;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1078;
    *(uint8_t*)0x0 = t1078;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1079;
    *(uint8_t*)0x0 = t1079;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1080;
    *(uint8_t*)0x0 = t1080;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1081;
    *(uint8_t*)0x0 = t1081;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1082;
    *(uint8_t*)0x0 = t1082;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1083;
    *(uint8_t*)0x0 = t1083;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1084;
    *(uint8_t*)0x0 = t1084;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1085;
    *(uint8_t*)0x0 = t1085;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1086;
    *(uint8_t*)0x0 = t1086;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1087;
    *(uint8_t*)0x0 = t1087;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1088;
    *(uint8_t*)0x0 = t1088;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1089;
    *(uint8_t*)0x0 = t1089;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1090;
    *(uint8_t*)0x0 = t1090;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1091;
    *(uint8_t*)0x0 = t1091;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1092;
    *(uint8_t*)0x0 = t1092;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1093;
    *(uint8_t*)0x0 = t1093;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1094;
    *(uint8_t*)0x0 = t1094;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1095;
    *(uint8_t*)0x0 = t1095;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1096;
    *(uint8_t*)0x0 = t1096;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1097;
    *(uint8_t*)0x0 = t1097;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1098;
    *(uint8_t*)0x0 = t1098;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1099;
    *(uint8_t*)0x0 = t1099;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1100;
    *(uint8_t*)0x0 = t1100;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1101;
    *(uint8_t*)0x0 = t1101;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1102;
    *(uint8_t*)0x0 = t1102;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1103;
    *(uint8_t*)0x0 = t1103;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1104;
    *(uint8_t*)0x0 = t1104;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1105;
    *(uint8_t*)0x0 = t1105;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1106;
    *(uint8_t*)0x0 = t1106;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1107;
    *(uint8_t*)0x0 = t1107;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1108;
    *(uint8_t*)0x0 = t1108;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1109;
    *(uint8_t*)0x0 = t1109;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1110;
    *(uint8_t*)0x0 = t1110;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1111;
    *(uint8_t*)0x0 = t1111;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1112;
    *(uint8_t*)0x0 = t1112;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1113;
    *(uint8_t*)0x0 = t1113;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1114;
    *(uint8_t*)0x0 = t1114;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1115;
    *(uint8_t*)0x0 = t1115;
```
