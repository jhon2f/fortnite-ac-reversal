# Devirtualized pseudocode — chain driver_14039e2d8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039e2d8` |
| seed | `0x4c4ab2e632085c51` |
| insns_emulated | `3784` |
| expected_insns | `1390` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x108bda169a4bbfce` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1333 |
| raw mem_writes | 5979 |
| stmts after lifting | 2802 |
| constant-only writes before fold | 1599 |
| constant-only writes after fold  | 1599 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 901 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x4fac64a9e4cd8f1c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x108bda169a4bbfd0
```

## CSE common sub-expressions

```
    t1 = (v5648 ^ v5644)
    t2 = (v5650 * v5644)
    t3 = (v5661 >> 0x3c)
    t4 = (v5670 >> 0x20)
    t5 = (v5672 >> (zext<64>(extract<7:0>(v5663)) & 0x3f))
    t6 = (v5688 ^ v5686)
    t7 = (v5690 * v5686)
    t8 = (v5701 >> 0x3c)
    t9 = (v5710 >> 0x20)
   t10 = (v5712 >> (zext<64>(extract<7:0>(v5703)) & 0x3f))
   t11 = (v5679 ^ v5657)
   t12 = (v5726 * v5644)
   t13 = (v5719 ^ v5697)
   t14 = (v5737 * v5686)
   t15 = (v5744 ^ v5733)
   t16 = (v5755 ^ v5748)
   t17 = (v5766 ^ v5764)
   t18 = (v5768 * v5764)
   t19 = (v5779 >> 0x3c)
   t20 = (v5788 >> 0x20)
   t21 = (v5790 >> (zext<64>(extract<7:0>(v5781)) & 0x3f))
   t22 = (v5797 ^ v5775)
   t23 = (v5804 * v5764)
   t24 = (v5811 ^ v5733)
   t25 = (v5822 ^ v5815)
   t26 = (v5833 ^ v5831)
   t27 = (v5835 * v5831)
   t28 = (v5846 >> 0x3c)
   t29 = (v5855 >> 0x20)
   t30 = (v5857 >> (zext<64>(extract<7:0>(v5848)) & 0x3f))
   t31 = (v5824 | v5757)
   t32 = (v5864 ^ v5842)
   t33 = (v5878 * v5831)
   t34 = (v5885 ^ v5733)
   t35 = (v5896 ^ v5889)
   t36 = (v5898 | v5871)
   t37 = concat(0x0, ((v5940 == 1) ? 0x1 : 0x0))
   t38 = (v5646 ^ v5983)
   t39 = (v5985 * v5983)
   t40 = (v5996 >> 0x3c)
   t41 = (v6005 >> 0x20)
   t42 = (v6007 >> (zext<64>(extract<7:0>(v5998)) & 0x3f))
   t43 = (v6014 ^ v5992)
   t44 = (v6021 * v5983)
   t45 = (v6028 ^ v5733)
   t46 = (v6071 + v6063)
   t47 = zext<?>(v6283)
   t48 = zext<?>(v6288)
   t49 = zext<?>(v6296)
   t50 = zext<?>(v6305)
   t51 = zext<?>(v6314)
   t52 = (v6334 >> 0x14)
   t53 = zext<?>(v6343)
   t54 = zext<?>(v6362)
   t55 = zext<?>(v6370)
   t56 = (v6387 >> 0x15)
   t57 = zext<?>(v6396)
   t58 = concat(0x0, (((~(v6415) & ~(v6419)) == 1) ? 0x1 : 0x0))
   t59 = concat(0x0, (((~(v6432) & ~(v6436)) == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v6442)
   t61 = zext<?>(v6453)
   t62 = zext<?>(v6462)
   t63 = (v6463 << 0x15)
   t64 = (v6438 | v6473)
   t65 = (v6487 >> 0x29)
   t66 = zext<?>(v6505)
   t67 = zext<?>(v6526)
   t68 = zext<?>(v6534)
   t69 = (v6542 >> 0x2a)
   t70 = zext<?>(v6571)
   t71 = concat(0x0, (((~(v6596) & ~(v6600)) == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v6604)
   t73 = zext<?>(v6614)
   t74 = concat(0x0, ((v6635 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v6639)
   t76 = zext<?>(v6642)
   t77 = zext<?>(v6650)
   t78 = concat(0x0, (((~(v6667) & ~(v6671)) == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v6682)
   t80 = zext<?>(v6691)
   t81 = concat(0x0, ((v6712 == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v6716)
   t83 = zext<?>(v6719)
   t84 = zext<?>(v6727)
   t85 = zext<?>(v6735)
   t86 = zext<?>(v6746)
   t87 = zext<?>(v6755)
   t88 = (v6756 << 0x2a)
   t89 = (v6480 & v6773)
   t90 = (v6775 | v6766)
   t91 = (v6802 >> 0x3f)
   t92 = zext<?>(v6822)
   t93 = (v6830 >> 0x3e)
   t94 = zext<?>(v6862)
   t95 = zext<?>(v6870)
   t96 = concat(0x1fff, (((~(v6880) & ~(v6884)) == 1) ? 0x1 : 0x0))
   t97 = concat(0x0, (((v6635 == 1) ? 0x1 : 0x0) & v6611))
   t98 = concat(0x0, ((((~(v6596) & ~(v6600)) == 1) ? 0x1 : 0x0) | (((v6635 == 1) ? 0x1 : 0x0) & v6611)))
   t99 = zext<?>(v6902)
  t100 = concat(extract<63:8>(v6832), ((v6916 == 1) ? 0x1 : 0x0))
  t101 = concat(extract<63:8>(v6832), (((v6916 == 1) ? 0x1 : 0x0) & ((((~(v6596) & ~(v6600)) == 1) ? 0x1 : 0x0) | (((v6635 == 1) ? 0x1 : 0x0) & v6611))))
  t102 = concat(extract<63:8>(v6832), ((((v6916 == 1) ? 0x1 : 0x0) & ((((~(v6596) & ~(v6600)) == 1) ? 0x1 : 0x0) | (((v6635 == 1) ? 0x1 : 0x0) & v6611))) | (((~(v6880) & ~(v6884)) == 1) ? 0x1 : 0x0)))
  t103 = concat(extract<63:8>(v6832), (((((v6916 == 1) ? 0x1 : 0x0) & ((((~(v6596) & ~(v6600)) == 1) ? 0x1 : 0x0) | (((v6635 == 1) ? 0x1 : 0x0) & v6611))) | (((~(v6880) & ~(v6884)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v6804)))
  t104 = concat(0x1fff, (((~(v6943) & ~(v6947)) == 1) ? 0x1 : 0x0))
  t105 = concat(0x0, (((v6712 == 1) ? 0x1 : 0x0) & v6679))
  t106 = concat(0x0, ((((~(v6667) & ~(v6671)) == 1) ? 0x1 : 0x0) | (((v6712 == 1) ? 0x1 : 0x0) & v6679)))
  t107 = zext<?>(v6965)
  t108 = zext<?>(v6974)
  t109 = concat(extract<63:8>(v6804), ((v6988 == 1) ? 0x1 : 0x0))
  t110 = concat(extract<63:8>(v6804), (((v6988 == 1) ? 0x1 : 0x0) & ((((~(v6667) & ~(v6671)) == 1) ? 0x1 : 0x0) | (((v6712 == 1) ? 0x1 : 0x0) & v6679))))
  t111 = concat(extract<63:8>(v6804), ((((v6988 == 1) ? 0x1 : 0x0) & ((((~(v6667) & ~(v6671)) == 1) ? 0x1 : 0x0) | (((v6712 == 1) ? 0x1 : 0x0) & v6679))) | (((~(v6943) & ~(v6947)) == 1) ? 0x1 : 0x0)))
  t112 = concat(extract<63:8>(v6804), (((((v6988 == 1) ? 0x1 : 0x0) & ((((~(v6667) & ~(v6671)) == 1) ? 0x1 : 0x0) | (((v6712 == 1) ? 0x1 : 0x0) & v6679))) | (((~(v6943) & ~(v6947)) == 1) ? 0x1 : 0x0)) ^ (((((v6916 == 1) ? 0x1 : 0x0) & ((((~(v6596) & ~(v6600)) == 1) ? 0x1 : 0x0) | (((v6635 == 1) ? 0x1 : 0x0) & v6611))) | (((~(v6880) & ~(v6884)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v6804))))
  t113 = zext<?>(v7014)
  t114 = (v7015 << 0x3f)
  t115 = ((extract<0:0>((v7024 >> 0x3f)) == 0) ? v7024 : (v7024 & (v7024 - 0x8000000000000000)))
  t116 = (v7029 + v7017)
  t117 = zext<?>(v7069)
  t118 = zext<?>(v7072)
  t119 = zext<?>(v7080)
  t120 = zext<?>(v7089)
  t121 = zext<?>(v7094)
  t122 = zext<?>(v7102)
  t123 = zext<?>(v7111)
  t124 = zext<?>(v7114)
  t125 = zext<?>(v7123)
  t126 = (v7131 >> 0x18)
  t127 = (v7140 >> 0x17)
  t128 = zext<?>(v7151)
  t129 = concat(0x0, ((v7168 == 1) ? 0x1 : 0x0))
  t130 = concat(0x0, (((~(v7185) & ~(v7189)) == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v7193)
  t132 = zext<?>(v7204)
  t133 = zext<?>(v7209)
  t134 = zext<?>(v7218)
  t135 = (v7219 << 0x18)
  t136 = (v7124 | v7229)
  t137 = zext<?>(v7245)
  t138 = zext<?>(v7253)
  t139 = (v7261 >> 0x30)
  t140 = (v7142 >> 0x2f)
  t141 = zext<?>(v7277)
  t142 = concat(0x0, ((v7320 == 1) ? 0x1 : 0x0))
  t143 = concat(0x0, ((v7340 == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v7344)
  t145 = zext<?>(v7352)
  t146 = zext<?>(v7360)
  t147 = zext<?>(v7369)
  t148 = concat(0x0, ((v7390 == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v7394)
  t150 = concat(0x0, (((~(v7411) & ~(v7415)) == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v7419)
  t152 = zext<?>(v7427)
  t153 = zext<?>(v7435)
  t154 = zext<?>(v7444)
  t155 = zext<?>(v7449)
  t156 = zext<?>(v7458)
  t157 = (v7459 << 0x30)
  t158 = (v7236 & v7474)
  t159 = (v7485 + v7467)
  t160 = (v7540 - v7542)
  t161 = zext<?>(v8180)
  t162 = zext<?>(v8188)
  t163 = zext<?>(v8212)
  t164 = (v8245 >> 0x15)
  t165 = zext<?>(v8254)
  t166 = zext<?>(v8257)
  t167 = concat(0x0, (((~(v8274) & ~(v8278)) == 1) ? 0x1 : 0x0))
  t168 = concat(0x0, (((~(v8291) & ~(v8295)) == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v8299)
  t170 = zext<?>(v8310)
  t171 = zext<?>(v8319)
  t172 = zext<?>(v8328)
  t173 = (v8320 << 0x15)
  t174 = zext<?>(v8349)
  t175 = zext<?>(v8357)
  t176 = (v8178 >> 0x2a)
  t177 = zext<?>(v8395)
  t178 = zext<?>(v8398)
  t179 = concat(0x0, (((~(v8415) & ~(v8419)) == 1) ? 0x1 : 0x0))
  t180 = zext<?>(v8423)
  t181 = zext<?>(v8433)
  t182 = concat(0x0, ((v8454 == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v8458)
  t184 = zext<?>(v8461)
  t185 = zext<?>(v8469)
  t186 = concat(0x0, (((~(v8486) & ~(v8490)) == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v8501)
  t188 = zext<?>(v8510)
  t189 = concat(0x0, ((v8531 == 1) ? 0x1 : 0x0))
  t190 = (v8340 & v8535)
  t191 = zext<?>(v8544)
  t192 = zext<?>(v8547)
  t193 = zext<?>(v8555)
  t194 = zext<?>(v8563)
  t195 = zext<?>(v8574)
  t196 = zext<?>(v8583)
  t197 = (v8584 << 0x2a)
  t198 = (v8537 | v8594)
  t199 = (v8608 >> 0x3f)
  t200 = zext<?>(v8626)
  t201 = concat(extract<63:8>(v8627), extract<7:0>(v8610))
  t202 = concat(extract<63:8>(v8636), (extract<7:0>(v8636) ^ extract<7:0>(v8610)))
  t203 = zext<?>(v8652)
  t204 = zext<?>(v8660)
  t205 = concat(extract<63:8>(v8627), (((~(v8670) & ~(v8674)) == 1) ? 0x1 : 0x0))
  t206 = concat(0x0, (((v8454 == 1) ? 0x1 : 0x0) & v8430))
  t207 = concat(0x0, ((((~(v8415) & ~(v8419)) == 1) ? 0x1 : 0x0) | (((v8454 == 1) ? 0x1 : 0x0) & v8430)))
  t208 = zext<?>(v8692)
  t209 = concat(extract<63:8>(v8693), ((v8706 == 1) ? 0x1 : 0x0))
  t210 = concat(extract<63:8>(v8693), (((v8706 == 1) ? 0x1 : 0x0) & ((((~(v8415) & ~(v8419)) == 1) ? 0x1 : 0x0) | (((v8454 == 1) ? 0x1 : 0x0) & v8430))))
  t211 = concat(extract<63:8>(v8693), ((((v8706 == 1) ? 0x1 : 0x0) & ((((~(v8415) & ~(v8419)) == 1) ? 0x1 : 0x0) | (((v8454 == 1) ? 0x1 : 0x0) & v8430))) | (((~(v8670) & ~(v8674)) == 1) ? 0x1 : 0x0)))
  t212 = concat(extract<63:8>(v8693), (((((v8706 == 1) ? 0x1 : 0x0) & ((((~(v8415) & ~(v8419)) == 1) ? 0x1 : 0x0) | (((v8454 == 1) ? 0x1 : 0x0) & v8430))) | (((~(v8670) & ~(v8674)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8636) ^ extract<7:0>(v8610))))
  t213 = concat(0x1fff, (((~(v8733) & ~(v8737)) == 1) ? 0x1 : 0x0))
  t214 = concat(0x0, (((v8531 == 1) ? 0x1 : 0x0) & v8498))
  t215 = concat(0x0, ((((~(v8486) & ~(v8490)) == 1) ? 0x1 : 0x0) | (((v8531 == 1) ? 0x1 : 0x0) & v8498)))
  t216 = zext<?>(v8755)
  t217 = zext<?>(v8764)
  t218 = concat(extract<63:8>(v8636), ((v8778 == 1) ? 0x1 : 0x0))
  t219 = concat(extract<63:8>(v8636), (((v8778 == 1) ? 0x1 : 0x0) & ((((~(v8486) & ~(v8490)) == 1) ? 0x1 : 0x0) | (((v8531 == 1) ? 0x1 : 0x0) & v8498))))
  t220 = concat(extract<63:8>(v8636), ((((v8778 == 1) ? 0x1 : 0x0) & ((((~(v8486) & ~(v8490)) == 1) ? 0x1 : 0x0) | (((v8531 == 1) ? 0x1 : 0x0) & v8498))) | (((~(v8733) & ~(v8737)) == 1) ? 0x1 : 0x0)))
  t221 = concat(extract<63:8>(v8636), (((((v8778 == 1) ? 0x1 : 0x0) & ((((~(v8486) & ~(v8490)) == 1) ? 0x1 : 0x0) | (((v8531 == 1) ? 0x1 : 0x0) & v8498))) | (((~(v8733) & ~(v8737)) == 1) ? 0x1 : 0x0)) ^ (((((v8706 == 1) ? 0x1 : 0x0) & ((((~(v8415) & ~(v8419)) == 1) ? 0x1 : 0x0) | (((v8454 == 1) ? 0x1 : 0x0) & v8430))) | (((~(v8670) & ~(v8674)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8636) ^ extract<7:0>(v8610)))))
  t222 = zext<?>(v8804)
  t223 = (v8805 << 0x3f)
  t224 = ((extract<0:0>((v8601 >> 0x3f)) == 0) ? v8601 : (v8601 & (v8601 - 0x8000000000000000)))
  t225 = (v8815 | v8807)
  t226 = (v8824 - v8817)
  t227 = (v8842 - v8817)
  t228 = (v9503 - v9505)
  t229 = (v9589 - v9591)
  t230 = extract<63:56>(v2048)
  t231 = extract<55:48>(v2048)
  t232 = extract<47:40>(v2048)
  t233 = extract<39:32>(v2048)
  t234 = extract<31:24>(v2048)
  t235 = extract<23:16>(v2048)
  t236 = extract<15:8>(v2048)
  t237 = extract<63:56>(v2050)
  t238 = extract<55:48>(v2050)
  t239 = extract<47:40>(v2050)
  t240 = extract<39:32>(v2050)
  t241 = extract<31:24>(v2050)
  t242 = extract<23:16>(v2050)
  t243 = extract<15:8>(v2050)
  t244 = extract<63:56>(v2054)
  t245 = extract<55:48>(v2054)
  t246 = extract<47:40>(v2054)
  t247 = extract<39:32>(v2054)
  t248 = extract<31:24>(v2054)
  t249 = extract<23:16>(v2054)
  t250 = extract<15:8>(v2054)
  t251 = extract<63:56>(v2058)
  t252 = extract<55:48>(v2058)
  t253 = extract<47:40>(v2058)
  t254 = extract<39:32>(v2058)
  t255 = extract<31:24>(v2058)
  t256 = extract<23:16>(v2058)
  t257 = extract<15:8>(v2058)
  t258 = extract<63:56>(v2056)
  t259 = extract<55:48>(v2056)
  t260 = extract<47:40>(v2056)
  t261 = extract<39:32>(v2056)
  t262 = extract<31:24>(v2056)
  t263 = extract<23:16>(v2056)
  t264 = extract<15:8>(v2056)
  t265 = extract<63:56>(v2051)
  t266 = extract<55:48>(v2051)
  t267 = extract<47:40>(v2051)
  t268 = extract<39:32>(v2051)
  t269 = extract<31:24>(v2051)
  t270 = extract<23:16>(v2051)
  t271 = extract<15:8>(v2051)
  t272 = extract<63:56>(v2053)
  t273 = extract<55:48>(v2053)
  t274 = extract<47:40>(v2053)
  t275 = extract<39:32>(v2053)
  t276 = extract<31:24>(v2053)
  t277 = extract<23:16>(v2053)
  t278 = extract<15:8>(v2053)
  t279 = extract<63:56>(v2055)
  t280 = extract<55:48>(v2055)
  t281 = extract<47:40>(v2055)
  t282 = extract<39:32>(v2055)
  t283 = extract<31:24>(v2055)
  t284 = extract<23:16>(v2055)
  t285 = extract<15:8>(v2055)
  t286 = extract<63:56>(v2057)
  t287 = extract<55:48>(v2057)
  t288 = extract<47:40>(v2057)
  t289 = extract<39:32>(v2057)
  t290 = extract<31:24>(v2057)
  t291 = extract<23:16>(v2057)
  t292 = extract<15:8>(v2057)
  t293 = extract<63:56>(v2403)
  t294 = extract<55:48>(v2403)
  t295 = extract<47:40>(v2403)
  t296 = extract<39:32>(v2403)
  t297 = extract<31:24>(v2403)
  t298 = extract<23:16>(v2403)
  t299 = extract<15:8>(v2403)
  t300 = extract<63:56>(v2059)
  t301 = extract<55:48>(v2059)
  t302 = extract<47:40>(v2059)
  t303 = extract<39:32>(v2059)
  t304 = extract<31:24>(v2059)
  t305 = extract<23:16>(v2059)
  t306 = extract<15:8>(v2059)
  t307 = extract<63:56>(v2049)
  t308 = extract<55:48>(v2049)
  t309 = extract<47:40>(v2049)
  t310 = extract<39:32>(v2049)
  t311 = extract<31:24>(v2049)
  t312 = extract<23:16>(v2049)
  t313 = extract<15:8>(v2049)
  t314 = extract<63:56>(v3010)
  t315 = extract<55:48>(v3010)
  t316 = extract<47:40>(v3010)
  t317 = extract<39:32>(v3010)
  t318 = extract<31:24>(v3010)
  t319 = extract<23:16>(v3010)
  t320 = extract<15:8>(v3010)
  t321 = extract<63:56>(v3036)
  t322 = extract<55:48>(v3036)
  t323 = extract<47:40>(v3036)
  t324 = extract<39:32>(v3036)
  t325 = extract<31:24>(v3036)
  t326 = extract<23:16>(v3036)
  t327 = extract<15:8>(v3036)
  t328 = extract<63:56>(v3062)
  t329 = extract<55:48>(v3062)
  t330 = extract<47:40>(v3062)
  t331 = extract<39:32>(v3062)
  t332 = extract<31:24>(v3062)
  t333 = extract<23:16>(v3062)
  t334 = extract<15:8>(v3062)
  t335 = extract<63:56>(v3075)
  t336 = extract<55:48>(v3075)
  t337 = extract<47:40>(v3075)
  t338 = extract<39:32>(v3075)
  t339 = extract<31:24>(v3075)
  t340 = extract<23:16>(v3075)
  t341 = extract<15:8>(v3075)
  t342 = extract<63:56>(v3090)
  t343 = extract<55:48>(v3090)
  t344 = extract<47:40>(v3090)
  t345 = extract<39:32>(v3090)
  t346 = extract<31:24>(v3090)
  t347 = extract<23:16>(v3090)
  t348 = extract<15:8>(v3090)
  t349 = extract<63:56>(v3116)
  t350 = extract<55:48>(v3116)
  t351 = extract<47:40>(v3116)
  t352 = extract<39:32>(v3116)
  t353 = extract<31:24>(v3116)
  t354 = extract<23:16>(v3116)
  t355 = extract<15:8>(v3116)
  t356 = extract<63:56>(v3129)
  t357 = extract<55:48>(v3129)
  t358 = extract<47:40>(v3129)
  t359 = extract<39:32>(v3129)
  t360 = extract<31:24>(v3129)
  t361 = extract<23:16>(v3129)
  t362 = extract<15:8>(v3129)
  t363 = extract<63:56>(v3142)
  t364 = extract<55:48>(v3142)
  t365 = extract<47:40>(v3142)
  t366 = extract<39:32>(v3142)
  t367 = extract<31:24>(v3142)
  t368 = extract<23:16>(v3142)
  t369 = extract<15:8>(v3142)
  t370 = extract<63:56>(v3155)
  t371 = extract<55:48>(v3155)
  t372 = extract<47:40>(v3155)
  t373 = extract<39:32>(v3155)
  t374 = extract<31:24>(v3155)
  t375 = extract<23:16>(v3155)
  t376 = extract<15:8>(v3155)
  t377 = extract<63:56>(v3168)
  t378 = extract<55:48>(v3168)
  t379 = extract<47:40>(v3168)
  t380 = extract<39:32>(v3168)
  t381 = extract<31:24>(v3168)
  t382 = extract<23:16>(v3168)
  t383 = extract<15:8>(v3168)
  t384 = extract<31:0>(v6281)
  t385 = (v6283 & 0x400)
  t386 = (v6288 + v6288)
  t387 = extract<31:0>((v6281 + v4415))
  t388 = (v6305 - v6296)
  t389 = (extract<31:0>(v6336) & 0x6000000)
  t390 = (v6305 & 0x1fffff)
  t391 = (v6314 & 0x1fffff)
  t392 = extract<31:0>((v6389 + v6380))
  t393 = (0x400 - v6362)
  t394 = (v6370 - v6362)
  t395 = (v6396 + extract<31:0>(v6421))
  t396 = (v6442 - v6343)
  t397 = (v6453 - extract<31:0>(v6440))
  t398 = (extract<31:0>(v6489) & 0x30)
  t399 = extract<63:56>(v6506)
  t400 = extract<55:48>(v6506)
  t401 = extract<47:40>(v6506)
  t402 = extract<39:32>(v6506)
  t403 = extract<31:24>(v6505)
  t404 = extract<23:16>(v6505)
  t405 = extract<15:8>(v6505)
  t406 = (v6442 & 0x1fffff)
  t407 = (v6462 & 0x1fffff)
  t408 = extract<63:56>(v6544)
  t409 = extract<55:48>(v6544)
  t410 = extract<47:40>(v6544)
  t411 = extract<39:32>(v6544)
  t412 = extract<31:24>(v6544)
  t413 = extract<23:16>(v6544)
  t414 = extract<15:8>(v6544)
  t415 = (extract<31:0>(v6544) + 0x18)
  t416 = -(v6526)
  t417 = extract<31:0>(v6421)
  t418 = (((~(v6415) & ~(v6419)) == 1) ? 0x1 : 0x0)
  t419 = (extract<31:0>(v6389) + extract<31:0>(v6421))
  t420 = (v6614 & 0x1fffff)
  t421 = extract<31:0>(v6637)
  t422 = (v6639 & v6604)
  t423 = (v6642 | extract<31:0>(v6602))
  t424 = (v6534 - v6526)
  t425 = (((~(v6432) & ~(v6436)) == 1) ? 0x1 : 0x0)
  t426 = extract<31:0>(v6440)
  t427 = (v6343 + extract<31:0>(v6440))
  t428 = -(v6682)
  t429 = (v6691 & 0x1fffff)
  t430 = extract<31:0>(v6714)
  t431 = (v6716 & extract<31:0>(v6440))
  t432 = (v6719 | extract<31:0>(v6673))
  t433 = (v6571 + v6650)
  t434 = (v6735 - v6505)
  t435 = (v6746 - v6727)
  t436 = extract<63:56>(v6782)
  t437 = extract<55:48>(v6782)
  t438 = extract<47:40>(v6782)
  t439 = extract<39:32>(v6782)
  t440 = extract<31:24>(v6782)
  t441 = extract<23:16>(v6782)
  t442 = extract<15:8>(v6782)
  t443 = extract<31:0>(v6804)
  t444 = (v6735 & 0x1fffff)
  t445 = (v6755 & 0x1fffff)
  t446 = (0x18 - v6862)
  t447 = (v6650 + extract<31:0>(v6544))
  t448 = (v6902 & 0x1fffff)
  t449 = (v6870 - v6862)
  t450 = (v6727 + v6505)
  t451 = -(v6965)
  t452 = (v6974 & 0x1fffff)
  t453 = (((((v6988 == 1) ? 0x1 : 0x0) & ((((~(v6667) & ~(v6671)) == 1) ? 0x1 : 0x0) | (((v6712 == 1) ? 0x1 : 0x0) & v6679))) | (((~(v6943) & ~(v6947)) == 1) ? 0x1 : 0x0)) ^ (((((v6916 == 1) ? 0x1 : 0x0) & ((((~(v6596) & ~(v6600)) == 1) ? 0x1 : 0x0) | (((v6635 == 1) ? 0x1 : 0x0) & v6611))) | (((~(v6880) & ~(v6884)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v6804)))
  t454 = zext<?>(v7013)
  t455 = extract<31:0>(v6800)
  t456 = (v7069 & 0x7812a4)
  t457 = (v7072 + v7072)
  t458 = extract<31:0>((0xfffffffffff812a4 + v6800))
  t459 = (v7089 & 0xffffff)
  t460 = -(v7080)
  t461 = extract<31:0>((v6800 + v7103))
  t462 = (v7111 + 0xfff812a4)
  t463 = (v7114 & 0xffffff)
  t464 = (extract<31:0>(v7144) & 0xff91aaff)
  t465 = (v7094 - 0xf812a4)
  t466 = (v7123 - v7094)
  t467 = (extract<31:0>(v7133) + extract<31:0>(v7174))
  t468 = extract<31:0>((v7194 + v7202))
  t469 = (v7204 - v7151)
  t470 = (v7209 - extract<31:0>(v7191))
  t471 = (v7204 & 0xffffff)
  t472 = (v7218 & 0xffffff)
  t473 = (extract<31:0>(v7270) & 0x1ff12)
  t474 = (v7245 - 0x48d57f)
  t475 = (v7193 & 0xffffff)
  t476 = (extract<31:0>(v7342) & extract<31:0>(v7174))
  t477 = (v7344 | extract<31:0>(v7326))
  t478 = (v7151 + extract<31:0>(v7191))
  t479 = -(v7360)
  t480 = (v7369 & 0xffffff)
  t481 = (extract<31:0>(v7392) & extract<31:0>(v7191))
  t482 = (v7253 - v7245)
  t483 = (extract<31:0>(v7417) | v7394)
  t484 = (v7419 | v7277)
  t485 = (v7352 + extract<31:0>(v7263))
  t486 = (v7427 * 0x43ba972d)
  t487 = (v7444 + v7435)
  t488 = (v7449 + 0xffffff89)
  t489 = extract<31:0>(v8178)
  t490 = (v8188 & 0x1fffff)
  t491 = extract<31:0>(v8247)
  t492 = -(v8212)
  t493 = (v8254 + extract<31:0>(v8280))
  t494 = (v8299 - v8257)
  t495 = (v8310 - extract<31:0>(v8297))
  t496 = extract<31:0>(v8297)
  t497 = (v8299 & 0x1fffff)
  t498 = (v8319 & 0x1fffff)
  t499 = extract<31:0>(v8365)
  t500 = -(v8349)
  t501 = extract<31:0>(v8280)
  t502 = (extract<31:0>(v8247) + extract<31:0>(v8280))
  t503 = (v8433 & 0x1fffff)
  t504 = extract<31:0>(v8456)
  t505 = (v8458 & v8423)
  t506 = (v8461 | extract<31:0>(v8421))
  t507 = (v8357 - v8349)
  t508 = (v8257 + v8328)
  t509 = -(v8501)
  t510 = (v8510 & 0x1fffff)
  t511 = extract<31:0>(v8533)
  t512 = (v8544 & v8328)
  t513 = (v8547 | extract<31:0>(v8492))
  t514 = (v8395 + v8469)
  t515 = (v8563 - v8398)
  t516 = (v8574 - v8555)
  t517 = extract<31:0>(v8610)
  t518 = (v8563 & 0x1fffff)
  t519 = (v8583 & 0x1fffff)
  t520 = -(v8652)
  t521 = (v8469 + extract<31:0>(v8365))
  t522 = (v8692 & 0x1fffff)
  t523 = (v8660 - v8652)
  t524 = (v8555 + v8398)
  t525 = -(v8755)
  t526 = (v8764 & 0x1fffff)
  t527 = (((((v8778 == 1) ? 0x1 : 0x0) & ((((~(v8486) & ~(v8490)) == 1) ? 0x1 : 0x0) | (((v8531 == 1) ? 0x1 : 0x0) & v8498))) | (((~(v8733) & ~(v8737)) == 1) ? 0x1 : 0x0)) ^ (((((v8706 == 1) ? 0x1 : 0x0) & ((((~(v8415) & ~(v8419)) == 1) ? 0x1 : 0x0) | (((v8454 == 1) ? 0x1 : 0x0) & v8430))) | (((~(v8670) & ~(v8674)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8636) ^ extract<7:0>(v8610))))
  t528 = zext<?>(v8803)
  t529 = extract<63:56>(v8920)
  t530 = extract<55:48>(v8920)
  t531 = extract<47:40>(v8920)
  t532 = extract<39:32>(v8920)
  t533 = extract<31:24>(v8920)
  t534 = extract<23:16>(v8920)
  t535 = extract<15:8>(v8920)
  t536 = extract<63:56>(v9425)
  t537 = extract<55:48>(v9425)
  t538 = extract<47:40>(v9425)
  t539 = extract<39:32>(v9425)
  t540 = extract<31:24>(v9425)
  t541 = extract<23:16>(v9425)
  t542 = extract<15:8>(v9425)
  t543 = extract<63:56>(v9607)
  t544 = extract<55:48>(v9607)
  t545 = extract<47:40>(v9607)
  t546 = extract<39:32>(v9607)
  t547 = extract<31:24>(v9607)
  t548 = extract<23:16>(v9607)
  t549 = extract<15:8>(v9607)
  t550 = extract<63:56>(v9527)
  t551 = extract<55:48>(v9527)
  t552 = extract<47:40>(v9527)
  t553 = extract<39:32>(v9527)
  t554 = extract<31:24>(v9527)
  t555 = extract<23:16>(v9527)
  t556 = extract<15:8>(v9527)
  t557 = extract<63:56>(v10108)
  t558 = extract<55:48>(v10108)
  t559 = extract<47:40>(v10108)
  t560 = extract<39:32>(v10108)
  t561 = extract<31:24>(v10108)
  t562 = extract<23:16>(v10108)
  t563 = extract<15:8>(v10108)
  t564 = extract<63:56>(v10116)
  t565 = extract<55:48>(v10116)
  t566 = extract<47:40>(v10116)
  t567 = extract<39:32>(v10116)
  t568 = extract<31:24>(v10116)
  t569 = extract<23:16>(v10116)
  t570 = extract<15:8>(v10116)
  t571 = extract<63:56>(v10148)
  t572 = extract<55:48>(v10148)
  t573 = extract<47:40>(v10148)
  t574 = extract<39:32>(v10148)
  t575 = extract<31:24>(v10148)
  t576 = extract<23:16>(v10148)
  t577 = extract<15:8>(v10148)
  t578 = extract<63:56>(v10146)
  t579 = extract<55:48>(v10146)
  t580 = extract<47:40>(v10146)
  t581 = extract<39:32>(v10146)
  t582 = extract<31:24>(v10146)
  t583 = extract<23:16>(v10146)
  t584 = extract<15:8>(v10146)
  t585 = extract<7:0>(v10294)
  t586 = (0x2 * extract<7:0>(v10294))
  t587 = (0x3 * extract<7:0>(v10294))
  t588 = (0x4 * extract<7:0>(v10294))
  t589 = (0x5 * extract<7:0>(v10294))
  t590 = (0x6 * extract<7:0>(v10294))
  t591 = (0x7 * extract<7:0>(v10294))
  t592 = (0x8 * extract<7:0>(v10294))
  t593 = (0x9 * extract<7:0>(v10294))
  t594 = (0xa * extract<7:0>(v10294))
  t595 = (0xb * extract<7:0>(v10294))
  t596 = (0xc * extract<7:0>(v10294))
  t597 = (0xd * extract<7:0>(v10294))
  t598 = (0xe * extract<7:0>(v10294))
  t599 = (0xf * extract<7:0>(v10294))
  t600 = (0x10 * extract<7:0>(v10294))
  t601 = (0x11 * extract<7:0>(v10294))
  t602 = (0x12 * extract<7:0>(v10294))
  t603 = (0x13 * extract<7:0>(v10294))
  t604 = (0x14 * extract<7:0>(v10294))
  t605 = (0x15 * extract<7:0>(v10294))
  t606 = (0x16 * extract<7:0>(v10294))
  t607 = (0x17 * extract<7:0>(v10294))
  t608 = (0x18 * extract<7:0>(v10294))
  t609 = (0x19 * extract<7:0>(v10294))
  t610 = (0x1a * extract<7:0>(v10294))
  t611 = (0x1b * extract<7:0>(v10294))
  t612 = (0x1c * extract<7:0>(v10294))
  t613 = (0x1d * extract<7:0>(v10294))
  t614 = (0x1e * extract<7:0>(v10294))
  t615 = (0x1f * extract<7:0>(v10294))
  t616 = (0x20 * extract<7:0>(v10294))
  t617 = (0x21 * extract<7:0>(v10294))
  t618 = (0x22 * extract<7:0>(v10294))
  t619 = (0x23 * extract<7:0>(v10294))
  t620 = (0x24 * extract<7:0>(v10294))
  t621 = (0x25 * extract<7:0>(v10294))
  t622 = (0x26 * extract<7:0>(v10294))
  t623 = (0x27 * extract<7:0>(v10294))
  t624 = (0x28 * extract<7:0>(v10294))
  t625 = (0x29 * extract<7:0>(v10294))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142aee066: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ae3eac: mov rbp, rsp
    rbp = v2770;

    // 0x141ae3eb6: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x141ae3ebe: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141ae3f00: mov r8, rsi
    r8 = v2852;

    // 0x141ae3f0e: mov rcx, rax
    rcx = v2867;

    // 0x141ae3f36: add rdx, rsi
    rdx = v2912;

    // 0x141ae3f59: mov r8, rdi
    r8 = v2965;

    // 0x141ae3f60: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x141ae3f7a: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x141ae3f8b: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x141ae3f9d: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x141ae3fa6: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141ae3fb2: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x141ae3fba: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141ae3fc9: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141ae3fd5: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x141ae3fe4: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141ae3ff3: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x141ae4002: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x141ae4011: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141ae4053: mov rdx, rax
    rdx = v3224;

    // 0x141ae406e: imul rsi, rdx
    rsi = v3244;

    // 0x141ae40a2: mov rdi, rax
    rdi = v3224;

    // 0x141ae40b5: imul r8, rdx
    r8 = v3328;

    // 0x141ae40ea: imul rsi, rdx
    rsi = v3382;

    // 0x141ae4139: mov rax, r13
    rax = v3088;

    // 0x141ae417a: mov r12, r8
    r12 = v3412;

    // 0x141ae4184: mov rcx, r12
    rcx = v3543;

    // 0x141ae418b: mov rax, r12
    rax = v3543;

    // 0x141ae419f: mov r15, r8
    r15 = v3412;

    // 0x141ae41a9: mov rcx, r15
    rcx = v3583;

    // 0x141ae41b0: mov r11, r15
    r11 = v3583;

    // 0x141ae41cb: mov rsi, rax
    rsi = v3619;

    // 0x141ae41e9: mov r14, r8
    r14 = v3412;

    // 0x141ae41f3: mov rcx, r14
    rcx = v3674;

    // 0x141ae41fa: mov r15, r14
    r15 = v3674;

    // 0x141ae421f: mov r12, qword ptr [rbp - 0x70]
    r12 = v2852;

    // 0x141ae4249: mov rcx, r8
    rcx = v3783;

    // 0x141ae4250: mov r15, r8
    r15 = v3783;

    // 0x141ae4294: mov r14, rax
    r14 = v3854;

    // 0x141ae429f: mov r11, qword ptr [rbp - 0xd8]
    r11 = v2792;

    // 0x141ae42a9: sub rax, rdx
    rax = v3892;

    // 0x141ae42ac: add rax, rdi
    rax = v3900;

    // 0x141ae42b3: sub rcx, rdx
    rcx = v3916;

    // 0x141ae42b6: add rdx, qword ptr [rbp - 8]
    rdx = v3442;

    // 0x141ae42ba: mov r15, qword ptr [rbp - 0x60]
    r15 = v3023;

    // 0x141ae42c2: sub rcx, rax
    rcx = v3924;

    // 0x141ae42c5: add rdx, rax
    rdx = v3932;

    // 0x141ae42c8: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2965;

    // 0x141ae42d0: add rdx, rcx
    rdx = v3954;

    // 0x141ae431e: mov rsi, r12
    rsi = v3741;

    // 0x141ae4325: add r10, rax
    r10 = v3989;

    // 0x141ae432b: mov r8, qword ptr [rbp - 0x90]
    r8 = v3088;

    // 0x141ae4346: add rax, rdx
    rax = v4084;

    // 0x141ae434d: mov r12, r15
    r12 = v3940;

    // 0x141ae4360: sub rcx, rax
    rcx = v4119;

    // 0x141ae4373: add r10, rax
    r10 = v4145;

    // 0x141ae437a: add r10, rdx
    r10 = v4153;

    // 0x141ae438e: mov rbx, r9
    rbx = v2794;

    // 0x141ae43b5: mov r15, rsi
    r15 = v4050;

    // 0x141ae43b8: add rax, rcx
    rax = v4188;

    // 0x141ae43f0: sub rcx, rdx
    rcx = v4287;

    // 0x141ae4403: add rax, rdx
    rax = v4313;

    // 0x141ae4417: add rcx, rsi
    rcx = v4331;

    // 0x141ae442b: mov r9, qword ptr [rbp - 0x20]
    r9 = v3049;

    // 0x141ae442f: mov rsi, r9
    rsi = v4364;

    // 0x141ae4439: mov rcx, rsi
    rcx = v4375;

    // 0x141ae4440: mov rdx, rsi
    rdx = v4375;

    // 0x141ae4447: shr rdx, cl
    rdx = v4390;

    // 0x141ae4457: mov r8, r9
    r8 = v4364;

    // 0x141ae445a: mov r13, r9
    r13 = v4364;

    // 0x141ae4464: mov rcx, r8
    rcx = v4424;

    // 0x141ae446b: mov rsi, r8
    rsi = v4424;

    // 0x141ae448d: mov r8, r9
    r8 = v4364;

    // 0x141ae4497: mov rcx, r8
    rcx = v4486;

    // 0x141ae449e: mov r10, r8
    r10 = v4486;

    // 0x141ae44d6: mov r8, r9
    r8 = v4364;

    // 0x141ae44e0: mov rcx, r8
    rcx = v4563;

    // 0x141ae44e7: mov r10, r8
    r10 = v4563;

    // 0x141ae451b: mov r8, r9
    r8 = v4364;

    // 0x141ae4525: mov rcx, r8
    rcx = v4646;

    // 0x141ae452c: mov r10, r8
    r10 = v4646;

    // 0x141ae4557: mov r9, rcx
    r9 = v4707;

    // 0x141ae456b: mov r11, qword ptr [rbp - 0x78]
    r11 = v3103;

    // 0x141ae456f: mov rsi, r11
    rsi = v4729;

    // 0x141ae4572: xor rsi, rdi
    rsi = v4727;

    // 0x141ae4579: mov rcx, rsi
    rcx = v4740;

    // 0x141ae4580: mov rdx, rsi
    rdx = v4740;

    // 0x141ae4587: shr rdx, cl
    rdx = v4755;

    // 0x141ae4597: mov r10, r11
    r10 = v4729;

    // 0x141ae459a: mov r14, r11
    r14 = v4729;

    // 0x141ae459d: xor r10, r8
    r10 = v4776;

    // 0x141ae45a4: mov rcx, r10
    rcx = v4789;

    // 0x141ae45ab: mov rsi, r10
    rsi = v4789;

    // 0x141ae45cd: mov r8, r11
    r8 = v4729;

    // 0x141ae45d0: xor r8, rdi
    r8 = v4840;

    // 0x141ae45d7: mov rcx, r8
    rcx = v4851;

    // 0x141ae45de: mov r10, r8
    r10 = v4851;

    // 0x141ae4620: sub rdx, rax
    rdx = v4929;

    // 0x141ae4640: mov r10, r11
    r10 = v4729;

    // 0x141ae4643: xor r10, r8
    r10 = v4965;

    // 0x141ae464a: mov rcx, r10
    rcx = v4976;

    // 0x141ae4651: mov r11, r10
    r11 = v4976;

    // 0x141ae467c: mov r9, r8
    r9 = v5047;

    // 0x141ae4689: mov r10, r14
    r10 = v4780;

    // 0x141ae468c: xor r10, r8
    r10 = v5051;

    // 0x141ae4693: mov rcx, r10
    rcx = v5062;

    // 0x141ae469a: mov r11, r10
    r11 = v5062;

    // 0x141ae46c0: add rdx, rax
    rdx = v4916;

    // 0x141ae46c3: mov rdi, r11
    rdi = v5122;

    // 0x141ae46c6: sub rdi, rdx
    rdi = v5148;

    // 0x141ae46d3: mov r10, r14
    r10 = v4780;

    // 0x141ae46d6: xor r10, r8
    r10 = v5158;

    // 0x141ae46dd: mov rcx, r10
    rcx = v5169;

    // 0x141ae46e4: mov rsi, r10
    rsi = v5169;

    // 0x141ae470c: mov r8, r14
    r8 = v4780;

    // 0x141ae470f: xor r8, rdi
    r8 = v5219;

    // 0x141ae4716: mov rcx, r8
    rcx = v5230;

    // 0x141ae471d: mov r11, r8
    r11 = v5230;

    // 0x141ae4757: mov r8, r14
    r8 = v4780;

    // 0x141ae475a: xor r8, rdi
    r8 = v5306;

    // 0x141ae4761: mov rcx, r8
    rcx = v5317;

    // 0x141ae4768: mov r11, r8
    r11 = v5317;

    // 0x141ae4793: mov r11, r14
    r11 = v4780;

    // 0x141ae4796: xor r11, rdi
    r11 = v5373;

    // 0x141ae479d: mov rcx, r11
    rcx = v5384;

    // 0x141ae47a4: mov r14, r11
    r14 = v5384;

    // 0x141ae47d7: add rax, rdx
    rax = v5140;

    // 0x141ae47da: mov rdx, r12
    rdx = v4108;

    // 0x141ae47df: mov rsi, rcx
    rsi = v5484;

    // 0x141ae47e9: mov r9, qword ptr [rbp - 0x68]
    r9 = v3412;

    // 0x141ae47f4: mov rcx, r9
    rcx = v5513;

    // 0x141ae47fb: mov r8, r9
    r8 = v5513;

    // 0x141ae4805: mov r12, qword ptr [rbp - 0x40]
    r12 = v3854;

    // 0x141ae4825: sub rdx, rax
    rdx = v5580;

    // 0x141ae482c: sub r8, rax
    r8 = v5573;

    // 0x141ae482f: sub r8, rdx
    r8 = v5594;

    // 0x141ae4847: add rcx, rax
    rcx = v5474;

    // 0x141ae4854: sub r8, rcx
    r8 = v5634;

    // 0x141ae4861: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3062;

    // 0x141ae4865: mov r11, rbx
    r11 = v5646;

    // 0x141ae4868: xor r11, r10
    r11 = t1;

    // 0x141ae486b: imul r11, r10
    r11 = t2;

    // 0x141ae486f: mov rcx, r11
    rcx = v5657;

    // 0x141ae4872: shr rcx, 0x3c
    rcx = t3;

    // 0x141ae4876: mov rdi, r11
    rdi = v5657;

    // 0x141ae4879: shr rdi, 0x20
    rdi = t4;

    // 0x141ae487d: shr rdi, cl
    rdi = t5;

    // 0x141ae488a: mov r14, rbx
    r14 = v5646;

    // 0x141ae488d: xor r14, r9
    r14 = t6;

    // 0x141ae4890: imul r14, r9
    r14 = t7;

    // 0x141ae4894: mov rcx, r14
    rcx = v5697;

    // 0x141ae4897: shr rcx, 0x3c
    rcx = t8;

    // 0x141ae489b: mov r15, r14
    r15 = v5697;

    // 0x141ae489e: shr r15, 0x20
    r15 = t9;

    // 0x141ae48a2: shr r15, cl
    r15 = t10;

    // 0x141ae48a5: xor rdi, r11
    rdi = t11;

    // 0x141ae48a8: imul rdi, r10
    rdi = t12;

    // 0x141ae48ac: xor r15, r14
    r15 = t13;

    // 0x141ae48af: imul r15, r9
    r15 = t14;

    // 0x141ae48b3: xor r15, rdi
    r15 = t15;

    // 0x141ae48c0: xor r10, r15
    r10 = t16;

    // 0x141ae48cd: mov r11, rbx
    r11 = v5646;

    // 0x141ae48d0: xor r11, r9
    r11 = t17;

    // 0x141ae48d3: imul r11, r9
    r11 = t18;

    // 0x141ae48d7: mov rcx, r11
    rcx = v5775;

    // 0x141ae48da: shr rcx, 0x3c
    rcx = t19;

    // 0x141ae48de: mov r14, r11
    r14 = v5775;

    // 0x141ae48e1: shr r14, 0x20
    r14 = t20;

    // 0x141ae48e5: shr r14, cl
    r14 = t21;

    // 0x141ae48e8: xor r14, r11
    r14 = t22;

    // 0x141ae48eb: imul r14, r9
    r14 = t23;

    // 0x141ae48ef: xor r14, rdi
    r14 = t24;

    // 0x141ae48fc: xor r11, r14
    r11 = t25;

    // 0x141ae4909: mov r14, rbx
    r14 = v5646;

    // 0x141ae490c: xor r14, r9
    r14 = t26;

    // 0x141ae490f: imul r14, r9
    r14 = t27;

    // 0x141ae4913: mov rcx, r14
    rcx = v5842;

    // 0x141ae4916: shr rcx, 0x3c
    rcx = t28;

    // 0x141ae491a: mov r15, r14
    r15 = v5842;

    // 0x141ae491d: shr r15, 0x20
    r15 = t29;

    // 0x141ae4921: shr r15, cl
    r15 = t30;

    // 0x141ae4924: or r11, r10
    r11 = t31;

    // 0x141ae4927: xor r15, r14
    r15 = t32;

    // 0x141ae492a: imul r15, r9
    r15 = t33;

    // 0x141ae492e: xor r15, rdi
    r15 = t34;

    // 0x141ae493b: xor rcx, r15
    rcx = t35;

    // 0x141ae493e: mov r12, qword ptr [rbp - 0x50]
    r12 = v2794;

    // 0x141ae4945: mov r10, qword ptr [rbp - 0x18]
    r10 = v2965;

    // 0x141ae4958: or rcx, r11
    rcx = t36;

    // 0x141ae4965: mov r9, qword ptr [rbp - 8]
    r9 = v3968;

    // 0x141ae4976: sete cl
    rcx = t37;

    // 0x141ae497c: mov r11, rcx
    r11 = v5963;

    // 0x141ae498d: xor rbx, r9
    rbx = t38;

    // 0x141ae4990: imul rbx, r9
    rbx = t39;

    // 0x141ae4994: mov rcx, rbx
    rcx = v5992;

    // 0x141ae4997: shr rcx, 0x3c
    rcx = t40;

    // 0x141ae499b: mov r10, rbx
    r10 = v5992;

    // 0x141ae499e: shr r10, 0x20
    r10 = t41;

    // 0x141ae49a2: shr r10, cl
    r10 = t42;

    // 0x141ae49a5: xor r10, rbx
    r10 = t43;

    // 0x141ae49a8: imul r10, r9
    r10 = t44;

    // 0x141ae49ac: xor r10, rdi
    r10 = t45;

    // 0x141ae49af: sub r10, rax
    r10 = v6032;

    // 0x141ae49b2: sub r10, rdx
    r10 = v6039;

    // 0x141ae49b5: sub r10, r8
    r10 = v6047;

    // 0x141ae49b8: sub r10, rsi
    r10 = v6055;

    // 0x141ae49c5: add rcx, r10
    rcx = t46;

    // 0x141ae49c8: add rax, qword ptr [rbp - 0xe0]
    rax = v2980;

    // 0x141ae49cf: add rax, rdx
    rax = v6081;

    // 0x141ae49d2: add rax, rsi
    rax = v6089;

    // 0x141ae49d5: add rax, r8
    rax = v6097;

    // 0x141ae49e9: add rdx, rcx
    rdx = v6115;

    // 0x141ae49f9: mov rax, qword ptr [rbp - 0xa0]
    rax = v3183;

    // 0x141ae4a03: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3010;

    // 0x141ae4a07: sub rdx, rax
    rdx = v6172;

    // 0x141ae4a0a: mov rcx, rdx
    rcx = v6174;

    // 0x141ae4a0d: mov rsi, rdx
    rsi = v6174;

    // 0x141ae4a18: add rax, rcx
    rax = v6186;

    // 0x141ae4a1b: mov rdx, r14
    rdx = v5946;

    // 0x141ae4a1e: sub rdx, rax
    rdx = v6198;

    // 0x141ae4a26: add rax, rdx
    rax = v6208;

    // 0x141ae4a29: add rdx, rcx
    rdx = v6186;

    // 0x141ae4a2c: mov rcx, rsi
    rcx = v6184;

    // 0x141ae4a2f: sub rcx, rdx
    rcx = v6228;

    // 0x141ae4a32: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v5484;

    // 0x141ae4a39: or rbx, qword ptr [rbp - 0x70]
    rbx = v5093;

    // 0x141ae4a45: add rcx, rax
    rcx = v6212;

    // 0x141ae4a4c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3075;

    // 0x141ae4a50: mov ecx, edx
    rcx = t47;

    // 0x141ae4a52: mov rax, r13
    rax = v4415;

    // 0x141ae4a55: and ecx, eax
    rcx = t48;

    // 0x141ae4a57: add ecx, ecx
    rcx = t49;

    // 0x141ae4a59: lea esi, [rdx + r13]
    rsi = t50;

    // 0x141ae4a5d: mov r9, rdx
    r9 = v6281;

    // 0x141ae4a60: mov rdx, r13
    rdx = v4415;

    // 0x141ae4a63: mov eax, esi
    rax = t50;

    // 0x141ae4a65: sub esi, ecx
    rsi = t51;

    // 0x141ae4a67: mov rbx, rsi
    rbx = v6315;

    // 0x141ae4a6a: mov rcx, r13
    rcx = v4415;

    // 0x141ae4a71: mov rdi, r9
    rdi = v6308;

    // 0x141ae4a74: shr rdi, 0x14
    rdi = t52;

    // 0x141ae4a78: and edi, ecx
    rdi = t53;

    // 0x141ae4a85: and eax, r10d
    rax = t54;

    // 0x141ae4a88: and ebx, r10d
    rbx = t55;

    // 0x141ae4a8b: mov r11, r13
    r11 = v4415;

    // 0x141ae4a92: mov r8, r9
    r8 = v6308;

    // 0x141ae4a95: shr r8, 0x15
    r8 = t56;

    // 0x141ae4a99: lea esi, [r8 + r11]
    rsi = t57;

    // 0x141ae4aa5: seta r15b
    r15 = t58;

    // 0x141ae4aae: mov rdx, rbx
    rdx = v6371;

    // 0x141ae4ab1: seta r14b
    r14 = t59;

    // 0x141ae4ab5: add esi, r15d
    rsi = t60;

    // 0x141ae4ab8: mov r12d, esi
    r12 = t60;

    // 0x141ae4abb: sub esi, edi
    rsi = t61;

    // 0x141ae4abd: sub esi, r14d
    rsi = t62;

    // 0x141ae4ac0: mov ecx, esi
    rcx = t62;

    // 0x141ae4ac2: shl rsi, 0x15
    rsi = t63;

    // 0x141ae4ac6: or rdx, rsi
    rdx = t64;

    // 0x141ae4ac9: mov rsi, r9
    rsi = v6308;

    // 0x141ae4acc: shr rsi, 0x29
    rsi = t65;

    // 0x141ae4ad0: mov rax, r13
    rax = v4415;

    // 0x141ae4ad7: and esi, eax
    rsi = t66;

    // 0x141ae4ae5: and r12d, ebx
    r12 = t67;

    // 0x141ae4ae8: and ecx, ebx
    rcx = t68;

    // 0x141ae4aea: mov rax, r9
    rax = v6308;

    // 0x141ae4aed: shr rax, 0x2a
    rax = t69;

    // 0x141ae4af5: mov r9, r13
    r9 = v4415;

    // 0x141ae4afc: add eax, r9d
    rax = t70;

    // 0x141ae4b08: seta r10b
    r10 = t71;

    // 0x141ae4b0c: mov ebx, r15d
    rbx = t72;

    // 0x141ae4b16: add r8d, r15d
    r8 = t73;

    // 0x141ae4b23: sete r15b
    r15 = t74;

    // 0x141ae4b27: mov r13d, r15d
    r13 = t75;

    // 0x141ae4b2a: and r13d, ebx
    r13 = t76;

    // 0x141ae4b2d: or r13d, r10d
    r13 = t77;

    // 0x141ae4b36: seta r8b
    r8 = t78;

    // 0x141ae4b41: add edi, r14d
    rdi = t79;

    // 0x141ae4b44: neg edi
    rdi = t80;

    // 0x141ae4b4e: sete bl
    rbx = t81;

    // 0x141ae4b51: mov r11d, ebx
    r11 = t82;

    // 0x141ae4b54: and r11d, r14d
    r11 = t83;

    // 0x141ae4b57: or r11d, r8d
    r11 = t84;

    // 0x141ae4b5a: add eax, r13d
    rax = t85;

    // 0x141ae4b5d: mov r12d, eax
    r12 = t85;

    // 0x141ae4b60: sub eax, esi
    rax = t86;

    // 0x141ae4b62: sub eax, r11d
    rax = t87;

    // 0x141ae4b65: mov r14d, eax
    r14 = t87;

    // 0x141ae4b68: shl rax, 0x2a
    rax = t88;

    // 0x141ae4b76: and rdx, rcx
    rdx = t89;

    // 0x141ae4b79: or rdx, rax
    rdx = t90;

    // 0x141ae4b80: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3075;

    // 0x141ae4b84: mov rcx, rdi
    rcx = v6800;

    // 0x141ae4b87: shr rcx, 0x3f
    rcx = t91;

    // 0x141ae4b8b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3049;

    // 0x141ae4b8f: mov rax, rsi
    rax = v6811;

    // 0x141ae4b96: xor eax, ecx
    rax = t92;

    // 0x141ae4b98: mov rdx, rdi
    rdx = v6800;

    // 0x141ae4b9b: shr rdx, 0x3e
    rdx = t93;

    // 0x141ae4ba5: xor esi, eax
    rsi = t92;

    // 0x141ae4bac: and r12d, eax
    r12 = t94;

    // 0x141ae4baf: and r14d, eax
    r14 = t95;

    // 0x141ae4bb5: seta al
    rax = t96;

    // 0x141ae4bb8: and r15b, byte ptr [rbp - 0xb4]
    r15 = t97;

    // 0x141ae4bbf: or r10b, r15b
    r10 = t98;

    // 0x141ae4bc2: add r13d, dword ptr [rbp - 8]
    r13 = t99;

    // 0x141ae4bcd: sete dl
    rdx = t100;

    // 0x141ae4bd0: and dl, r10b
    rdx = t101;

    // 0x141ae4bd3: or dl, al
    rdx = t102;

    // 0x141ae4bd5: xor dl, sil
    rdx = t103;

    // 0x141ae4bdb: seta al
    rax = t104;

    // 0x141ae4bde: and bl, byte ptr [rbp - 0xb8]
    rbx = t105;

    // 0x141ae4be4: or r8b, bl
    r8 = t106;

    // 0x141ae4be7: add r11d, dword ptr [rbp - 0xe8]
    r11 = t107;

    // 0x141ae4bee: neg r11d
    r11 = t108;

    // 0x141ae4bf8: sete cl
    rcx = t109;

    // 0x141ae4bfb: and cl, r8b
    rcx = t110;

    // 0x141ae4bfe: or cl, al
    rcx = t111;

    // 0x141ae4c00: xor cl, dl
    rcx = t112;

    // 0x141ae4c02: movzx eax, cl
    rax = t113;

    // 0x141ae4c05: shl rax, 0x3f
    rax = t114;

    // 0x141ae4c09: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6782;

    // 0x141ae4c0d: btr rbx, 0x3f
    rbx = t115;

    // 0x141ae4c12: sub rbx, qword ptr [rbp - 0x10]
    rbx = v7027;

    // 0x141ae4c16: add rbx, rax
    rbx = t116;

    // 0x141ae4c1e: mov rax, qword ptr [rbp - 0x18]
    rax = v5963;

    // 0x141ae4c22: or rax, qword ptr [rbp - 0x30]
    rax = v5918;

    // 0x141ae4c2a: mov eax, edi
    rax = t117;

    // 0x141ae4c2c: and eax, 0x7812a4
    rax = t118;

    // 0x141ae4c31: add eax, eax
    rax = t119;

    // 0x141ae4c33: lea r9d, [rdi - 0x7ed5c]
    r9 = t120;

    // 0x141ae4c3f: and r9d, ecx
    r9 = t121;

    // 0x141ae4c42: neg eax
    rax = t122;

    // 0x141ae4c44: lea r13d, [rdi + rax]
    r13 = t123;

    // 0x141ae4c48: add r13d, 0xfff812a4
    r13 = t124;

    // 0x141ae4c4f: and r13d, ecx
    r13 = t125;

    // 0x141ae4c52: mov rsi, rdi
    rsi = v6800;

    // 0x141ae4c55: shr rsi, 0x18
    rsi = t126;

    // 0x141ae4c59: mov rcx, rdi
    rcx = v6800;

    // 0x141ae4c5c: mov r12, rdi
    r12 = v6800;

    // 0x141ae4c5f: shr rcx, 0x17
    rcx = t127;

    // 0x141ae4c63: and ecx, 0xff91aaff
    rcx = t128;

    // 0x141ae4c73: setb r8b
    r8 = t129;

    // 0x141ae4c7c: seta dl
    rdx = t130;

    // 0x141ae4c7f: add esi, r8d
    rsi = t131;

    // 0x141ae4c88: lea eax, [rsi + r14]
    rax = t132;

    // 0x141ae4c8c: mov r9d, eax
    r9 = t132;

    // 0x141ae4c8f: sub eax, ecx
    rax = t133;

    // 0x141ae4c91: sub eax, edx
    rax = t134;

    // 0x141ae4c93: mov r11d, eax
    r11 = t134;

    // 0x141ae4c96: shl rax, 0x18
    rax = t135;

    // 0x141ae4c9a: or r13, rax
    r13 = t136;

    // 0x141ae4ca2: and r9d, eax
    r9 = t137;

    // 0x141ae4ca5: and r11d, eax
    r11 = t138;

    // 0x141ae4ca8: mov r10, rdi
    r10 = v6800;

    // 0x141ae4cab: shr r10, 0x30
    r10 = t139;

    // 0x141ae4caf: shr r12, 0x2f
    r12 = t140;

    // 0x141ae4cb3: and r12d, 0x1ff12
    r12 = t141;

    // 0x141ae4cba: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2794;

    // 0x141ae4cd3: setb r15b
    r15 = t142;

    // 0x141ae4ce0: sete r14b
    r14 = t143;

    // 0x141ae4ce4: and r14d, r8d
    r14 = t144;

    // 0x141ae4ce7: or r14d, r15d
    r14 = t145;

    // 0x141ae4cea: add ecx, edx
    rcx = t146;

    // 0x141ae4cec: neg ecx
    rcx = t147;

    // 0x141ae4cf6: sete sil
    rsi = t148;

    // 0x141ae4cfa: and esi, edx
    rsi = t149;

    // 0x141ae4d01: seta cl
    rcx = t150;

    // 0x141ae4d04: or ecx, esi
    rcx = t151;

    // 0x141ae4d06: or ecx, r12d
    rcx = t152;

    // 0x141ae4d09: add r14d, r10d
    r14 = t153;

    // 0x141ae4d0c: imul ecx, eax
    rcx = t154;

    // 0x141ae4d0f: add ecx, r14d
    rcx = t155;

    // 0x141ae4d12: add ecx, -0x77
    rcx = t156;

    // 0x141ae4d15: shl rcx, 0x30
    rcx = t157;

    // 0x141ae4d23: and r13, rax
    r13 = t158;

    // 0x141ae4d26: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6262;

    // 0x141ae4d2a: sub r13, rdx
    r13 = v7476;

    // 0x141ae4d2d: add r13, rcx
    r13 = t159;

    // 0x141ae4d30: sub r13, rbx
    r13 = v7493;

    // 0x141ae4d38: add r13, rdx
    r13 = v7483;

    // 0x141ae4d3b: add r13, rbx
    r13 = v7045;

    // 0x141ae4d42: mov r13, qword ptr [rbp - 0x80]
    r13 = v3036;

    // 0x141ae4d46: mov rax, qword ptr [rbp - 0x20]
    rax = v3049;

    // 0x141ae4d4a: sub r13, rax
    r13 = t160;

    // 0x141ae4d4d: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4707;

    // 0x141ae4d65: lea r10, [rcx + rax]
    r10 = v7542;

    // 0x141ae4d69: mov r12, qword ptr [rbp - 0x90]
    r12 = v3088;

    // 0x141ae4d8d: add r10, rdx
    r10 = v7567;

    // 0x141ae4d90: add rdx, rcx
    rdx = v7554;

    // 0x141ae4d93: sub r13, rdx
    r13 = v7544;

    // 0x141ae4d96: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6240;

    // 0x141ae4d9a: mov r9, qword ptr [rbp - 0x40]
    r9 = v5544;

    // 0x141ae4d9e: or rcx, r9
    rcx = v7632;

    // 0x141ae4da5: mov rax, qword ptr [rbp - 0x78]
    rax = v3103;

    // 0x141ae4da9: mov rcx, rax
    rcx = v7645;

    // 0x141ae4dd9: add r11, rdx
    r11 = v7658;

    // 0x141ae4e0a: mov rcx, r11
    rcx = v7677;

    // 0x141ae4e1a: mov rsi, r11
    rsi = v7677;

    // 0x141ae4e50: mov rdi, r11
    rdi = v7677;

    // 0x141ae4eb1: sub rdx, r13
    rdx = v8012;

    // 0x141ae4eb9: add rdx, r10
    rdx = v7606;

    // 0x141ae4ebc: add rdx, r13
    rdx = v8032;

    // 0x141ae4ec3: mov rax, qword ptr [rbp - 0x20]
    rax = v3049;

    // 0x141ae4ecd: mov rcx, rax
    rcx = v8069;

    // 0x141ae4edd: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2794;

    // 0x141ae4ee9: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2822;

    // 0x141ae4ef0: or rdx, rcx
    rdx = v8102;

    // 0x141ae4ef3: or rdx, qword ptr [rbp - 0x30]
    rdx = v8104;

    // 0x141ae4ef7: or rdx, qword ptr [rbp - 0x18]
    rdx = v8111;

    // 0x141ae4efb: or rdx, qword ptr [rbp - 0x28]
    rdx = v8118;

    // 0x141ae4eff: or rdx, r9
    rdx = v8125;

    // 0x141ae4f02: imul rdx, rax
    rdx = v8081;

    // 0x141ae4f06: mov rax, qword ptr [rbp - 0x10]
    rax = v7571;

    // 0x141ae4f1e: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3183;

    // 0x141ae4f28: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3116;

    // 0x141ae4f2f: or eax, r13d
    rax = t161;

    // 0x141ae4f32: lea esi, [r11 + r13]
    rsi = t162;

    // 0x141ae4f36: mov edi, esi
    rdi = t162;

    // 0x141ae4f46: and edi, r8d
    rdi = t163;

    // 0x141ae4f4c: mov rcx, r11
    rcx = v8174;

    // 0x141ae4f58: mov rdx, r13
    rdx = v8178;

    // 0x141ae4f5b: shr rdx, 0x15
    rdx = t164;

    // 0x141ae4f5f: lea r9d, [rcx + rdx]
    r9 = t165;

    // 0x141ae4f63: or ecx, edx
    rcx = t166;

    // 0x141ae4f6a: seta r8b
    r8 = t167;

    // 0x141ae4f72: seta al
    rax = t168;

    // 0x141ae4f75: add r9d, r8d
    r9 = t169;

    // 0x141ae4f78: mov edi, r9d
    rdi = t169;

    // 0x141ae4f7b: sub r9d, ecx
    r9 = t170;

    // 0x141ae4f7e: sub r9d, eax
    r9 = t171;

    // 0x141ae4f81: mov r14d, eax
    r14 = t172;

    // 0x141ae4f84: mov r10d, r9d
    r10 = t171;

    // 0x141ae4f87: shl r9, 0x15
    r9 = t173;

    // 0x141ae4f8b: or rsi, r9
    rsi = v8333;

    // 0x141ae4f93: and edi, eax
    rdi = t174;

    // 0x141ae4f95: and r10d, eax
    r10 = t175;

    // 0x141ae4f98: shr r13, 0x2a
    r13 = t176;

    // 0x141ae4faa: lea eax, [r11 + r13]
    rax = t177;

    // 0x141ae4fae: or r11d, r13d
    r11 = t178;

    // 0x141ae4fb6: seta r15b
    r15 = t179;

    // 0x141ae4fba: mov r9d, r8d
    r9 = t180;

    // 0x141ae4fc4: add edx, r8d
    rdx = t181;

    // 0x141ae4fd0: sete r8b
    r8 = t182;

    // 0x141ae4fd4: mov ebx, r8d
    rbx = t183;

    // 0x141ae4fd7: and ebx, r9d
    rbx = t184;

    // 0x141ae4fda: or ebx, r15d
    rbx = t185;

    // 0x141ae4fe3: seta r12b
    r12 = t186;

    // 0x141ae4feb: add ecx, r14d
    rcx = t187;

    // 0x141ae4fee: neg ecx
    rcx = t188;

    // 0x141ae4ff9: sete r10b
    r10 = t189;

    // 0x141ae5007: and rsi, rcx
    rsi = t190;

    // 0x141ae500a: mov r9d, r10d
    r9 = t191;

    // 0x141ae500d: and r9d, r14d
    r9 = t192;

    // 0x141ae5010: or r9d, r12d
    r9 = t193;

    // 0x141ae5013: add eax, ebx
    rax = t194;

    // 0x141ae5015: mov edi, eax
    rdi = t194;

    // 0x141ae5017: sub eax, r11d
    rax = t195;

    // 0x141ae501a: sub eax, r9d
    rax = t196;

    // 0x141ae501d: mov r14d, eax
    r14 = t196;

    // 0x141ae5020: shl rax, 0x2a
    rax = t197;

    // 0x141ae5024: or rsi, rax
    rsi = t198;

    // 0x141ae5027: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3116;

    // 0x141ae502e: shr rcx, 0x3f
    rcx = t199;

    // 0x141ae5032: mov rax, qword ptr [rbp - 0xa0]
    rax = v3183;

    // 0x141ae503d: mov edx, ecx
    rdx = t200;

    // 0x141ae503f: xor dl, al
    rdx = t201;

    // 0x141ae5041: or cl, al
    rcx = v8610;

    // 0x141ae5043: xor cl, dl
    rcx = t202;

    // 0x141ae504a: and edi, eax
    rdi = t203;

    // 0x141ae504c: and r14d, eax
    r14 = t204;

    // 0x141ae5052: seta dl
    rdx = t205;

    // 0x141ae5055: and r8b, byte ptr [rbp - 0x88]
    r8 = t206;

    // 0x141ae505c: or r15b, r8b
    r15 = t207;

    // 0x141ae505f: add ebx, r13d
    rbx = t208;

    // 0x141ae5068: sete bl
    rbx = t209;

    // 0x141ae506b: and bl, r15b
    rbx = t210;

    // 0x141ae506e: or bl, dl
    rbx = t211;

    // 0x141ae5070: xor bl, cl
    rbx = t212;

    // 0x141ae5075: seta al
    rax = t213;

    // 0x141ae5078: and r10b, byte ptr [rbp - 0x48]
    r10 = t214;

    // 0x141ae507c: or r12b, r10b
    r12 = t215;

    // 0x141ae507f: add r9d, r11d
    r9 = t216;

    // 0x141ae5082: neg r9d
    r9 = t217;

    // 0x141ae508c: sete cl
    rcx = t218;

    // 0x141ae508f: and cl, r12b
    rcx = t219;

    // 0x141ae5092: or cl, al
    rcx = t220;

    // 0x141ae5094: xor cl, bl
    rcx = t221;

    // 0x141ae5096: movzx eax, cl
    rax = t222;

    // 0x141ae5099: shl rax, 0x3f
    rax = t223;

    // 0x141ae509d: btr rsi, 0x3f
    rsi = t224;

    // 0x141ae50a2: or rsi, rax
    rsi = t225;

    // 0x141ae50a5: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3090;

    // 0x141ae50ac: sub rdi, rsi
    rdi = t226;

    // 0x141ae50af: mov rax, rdi
    rax = v8826;

    // 0x141ae50b2: mov r14, qword ptr [rbp - 0x98]
    r14 = v4707;

    // 0x141ae50bd: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3142;

    // 0x141ae50c4: sub rcx, rsi
    rcx = t227;

    // 0x141ae50c7: lea rdx, [rax + rsi]
    rdx = v8817;

    // 0x141ae50cb: sub rcx, rax
    rcx = v8844;

    // 0x141ae50ce: sub rdi, rax
    rdi = v8826;

    // 0x141ae50d6: add rdx, rcx
    rdx = v8852;

    // 0x141ae50d9: sub rdi, rcx
    rdi = v8862;

    // 0x141ae50dc: mov rax, qword ptr [rbp - 0x28]
    rax = v6240;

    // 0x141ae50e0: mov r8, qword ptr [rbp - 8]
    r8 = v7051;

    // 0x141ae50e4: or rax, r8
    rax = v8892;

    // 0x141ae50e7: or rax, qword ptr [rbp - 0x40]
    rax = v5544;

    // 0x141ae50ef: add rdi, rdx
    rdi = v8874;

    // 0x141ae50f2: mov r11, rdi
    r11 = v8912;

    // 0x141ae5103: mov r9, qword ptr [rbp - 0x78]
    r9 = v3103;

    // 0x141ae5107: mov rdx, r9
    rdx = v8931;

    // 0x141ae5137: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3832;

    // 0x141ae5151: or rdx, r8
    rdx = v9008;

    // 0x141ae5154: imul rdx, rax
    rdx = v8945;

    // 0x141ae5168: mov rdi, r9
    rdi = v8931;

    // 0x141ae516b: mov rdx, r9
    rdx = v8931;

    // 0x141ae5196: mov r8, rdi
    r8 = v9044;

    // 0x141ae5199: mov r15, rdi
    r15 = v9044;

    // 0x141ae51d3: or rcx, r9
    rcx = v9191;

    // 0x141ae51e2: mov r9, r15
    r9 = v9125;

    // 0x141ae51fa: mov r15, qword ptr [rbp - 0x108]
    r15 = v4165;

    // 0x141ae5201: mov r12, qword ptr [rbp - 0x100]
    r12 = v4343;

    // 0x141ae5215: mov r13, qword ptr [rbp - 0x128]
    r13 = v2673;

    // 0x141ae521c: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6127;

    // 0x141ae5224: mov rdi, qword ptr [rbp - 0x58]
    rdi = v7521;

    // 0x141ae522c: mov rdi, qword ptr [rbp - 0x80]
    rdi = v8040;

    // 0x141ae5234: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8155;

    // 0x141ae5266: or rax, rcx
    rax = v9409;

    // 0x141ae5269: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3168;

    // 0x141ae5270: sub r12, qword ptr [rbp - 0x60]
    r12 = v9423;

    // 0x141ae529b: mov rsi, r14
    rsi = v8836;

    // 0x141ae529e: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4939;

    // 0x141ae52a2: or rsi, rbx
    rsi = v9462;

    // 0x141ae52a5: or rsi, qword ptr [rbp - 0x30]
    rsi = v5918;

    // 0x141ae52a9: mov r9, qword ptr [rbp - 0x28]
    r9 = v6240;

    // 0x141ae52ad: or rsi, r9
    rsi = v9478;

    // 0x141ae52b0: or rsi, qword ptr [rbp - 0x18]
    rsi = v5963;

    // 0x141ae52b4: mov r14, qword ptr [rbp - 0x40]
    r14 = v5544;

    // 0x141ae52b8: or rsi, r14
    rsi = v9494;

    // 0x141ae52bb: mov r8, qword ptr [rbp - 0x130]
    r8 = v3155;

    // 0x141ae52c2: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3116;

    // 0x141ae52c9: sub r8, r10
    r8 = t228;

    // 0x141ae52d0: add r8, r10
    r8 = v9505;

    // 0x141ae52d3: mov r11, r8
    r11 = v9519;

    // 0x141ae52d6: mov r8, r10
    r8 = v9505;

    // 0x141ae52d9: sub r8, rax
    r8 = v9529;

    // 0x141ae52e0: add r8, rax
    r8 = v9416;

    // 0x141ae530c: mov r8, rax
    r8 = v9581;

    // 0x141ae530f: mov r10, qword ptr [rbp - 0x138]
    r10 = v3129;

    // 0x141ae5316: sub r8, r10
    r8 = t229;

    // 0x141ae5319: mov r15, qword ptr [rbp - 8]
    r15 = v7051;

    // 0x141ae5321: add r8, r10
    r8 = v9591;

    // 0x141ae532b: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3142;

    // 0x141ae5332: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3103;

    // 0x141ae5336: sub r8, rdi
    r8 = v9626;

    // 0x141ae533d: add r8, rdi
    r8 = v9628;

    // 0x141ae534e: mov r11, qword ptr [rbp - 0x60]
    r11 = v5946;

    // 0x141ae5356: mov r8, r10
    r8 = v9591;

    // 0x141ae5359: sub r8, rsi
    r8 = v9676;

    // 0x141ae5360: add rsi, r8
    rsi = v9686;

    // 0x141ae5363: add r8, r12
    r8 = v9444;

    // 0x141ae5366: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v9425;

    // 0x141ae536d: sub rdi, r8
    rdi = v9706;

    // 0x141ae5374: sub rax, r8
    rax = v9581;

    // 0x141ae5377: sub rax, r11
    rax = v9720;

    // 0x141ae537a: add rsi, rdi
    rsi = v9716;

    // 0x141ae537d: mov r9, rdi
    r9 = v9716;

    // 0x141ae5380: add rdi, r8
    rdi = v9698;

    // 0x141ae5383: sub rax, r9
    rax = v9728;

    // 0x141ae538d: add rsi, rdi
    rsi = v9770;

    // 0x141ae5390: sub rax, rdi
    rax = v9754;

    // 0x141ae5397: add rax, rsi
    rax = v9774;

    // 0x141ae53ab: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5122;

    // 0x141ae53bc: mov rdi, rsi
    rdi = v9825;

    // 0x141ae53cc: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5484;

    // 0x141ae53d7: add rsi, rax
    rsi = v9837;

    // 0x141ae53eb: add rax, rdx
    rax = v9870;

    // 0x141ae53f2: sub rdx, rax
    rdx = v9456;

    // 0x141ae53ff: add rsi, rdx
    rsi = v9892;

    // 0x141ae5407: sub rdx, rsi
    rdx = v9884;

    // 0x141ae5414: add rdi, rdx
    rdi = v9914;

    // 0x141ae541b: sub rdx, rdi
    rdx = v9906;

    // 0x141ae5428: add r8, rdx
    r8 = v9936;

    // 0x141ae542f: sub rdx, r8
    rdx = v9928;

    // 0x141ae543c: add r9, rdx
    r9 = v9958;

    // 0x141ae5444: sub rdx, r9
    rdx = v9950;

    // 0x141ae5451: add r10, rdx
    r10 = v9980;

    // 0x141ae5459: add rcx, qword ptr [rbp - 0xd8]
    rcx = v2792;

    // 0x141ae5460: add rcx, rax
    rcx = v9994;

    // 0x141ae5463: add rcx, rsi
    rcx = v10002;

    // 0x141ae5466: add rcx, rdi
    rcx = v10010;

    // 0x141ae5469: add rcx, r8
    rcx = v10018;

    // 0x141ae546c: add rcx, r9
    rcx = v10026;

    // 0x141ae546f: add rcx, r10
    rcx = v10034;

    // 0x141ae5483: mov r12, r13
    r12 = v9306;

    // 0x141ae548d: pop rbp
    rbp = v2057;

    // 0x14045bb88: mov rsp, r12
    rsp = v10068;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9321;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9334;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9347;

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
    r9 = v8920;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9036;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9543;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9607;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9642;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9527;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9794;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10102;

    // 0x14014ff7b: mov rax, rcx
    rax = v10096;

    // 0x14014ff88: mov r10, rsi
    r10 = v10230;

    // 0x14014ff8b: imul r10, r8
    r10 = 0x5b8c3fb556333400;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10238;

    // 0x14014ff96: mov rcx, r10
    rcx = v10238;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10152;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x31d37f35acaf3399;

    // 0x14014ffb1: or rax, r9
    rax = v10126;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffeb: xor rcx, rdx
    rcx = 0x4fac64a9e4cd8f1c;

    // 0x140150003: sub r9, rdx
    r9 = 0x108bda169a4bade0;

    // 0x140150006: mov rdx, rax
    rdx = v10294;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t230;
    *(uint8_t*)0x7fff001fee4e = t231;
    *(uint8_t*)0x7fff001fee4d = t232;
    *(uint8_t*)0x7fff001fee4c = t233;
    *(uint8_t*)0x7fff001fee4b = t234;
    *(uint8_t*)0x7fff001fee4a = t235;
    *(uint8_t*)0x7fff001fee49 = t236;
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
    *(uint8_t*)0x7fff001fee77 = t237;
    *(uint8_t*)0x7fff001fee76 = t238;
    *(uint8_t*)0x7fff001fee75 = t239;
    *(uint8_t*)0x7fff001fee74 = t240;
    *(uint8_t*)0x7fff001fee73 = t241;
    *(uint8_t*)0x7fff001fee72 = t242;
    *(uint8_t*)0x7fff001fee71 = t243;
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
    *(uint8_t*)0x7fff001fee97 = t244;
    *(uint8_t*)0x7fff001fee96 = t245;
    *(uint8_t*)0x7fff001fee95 = t246;
    *(uint8_t*)0x7fff001fee94 = t247;
    *(uint8_t*)0x7fff001fee93 = t248;
    *(uint8_t*)0x7fff001fee92 = t249;
    *(uint8_t*)0x7fff001fee91 = t250;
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
    *(uint8_t*)0x7fff001feecf = t251;
    *(uint8_t*)0x7fff001feece = t252;
    *(uint8_t*)0x7fff001feecd = t253;
    *(uint8_t*)0x7fff001feecc = t254;
    *(uint8_t*)0x7fff001feecb = t255;
    *(uint8_t*)0x7fff001feeca = t256;
    *(uint8_t*)0x7fff001feec9 = t257;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t258;
    *(uint8_t*)0x7fff001fee26 = t259;
    *(uint8_t*)0x7fff001fee25 = t260;
    *(uint8_t*)0x7fff001fee24 = t261;
    *(uint8_t*)0x7fff001fee23 = t262;
    *(uint8_t*)0x7fff001fee22 = t263;
    *(uint8_t*)0x7fff001fee21 = t264;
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
    *(uint8_t*)0x7fff001fef2f = t265;
    *(uint8_t*)0x7fff001fef2e = t266;
    *(uint8_t*)0x7fff001fef2d = t267;
    *(uint8_t*)0x7fff001fef2c = t268;
    *(uint8_t*)0x7fff001fef2b = t269;
    *(uint8_t*)0x7fff001fef2a = t270;
    *(uint8_t*)0x7fff001fef29 = t271;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t272;
    *(uint8_t*)0x7fff001fef3e = t273;
    *(uint8_t*)0x7fff001fef3d = t274;
    *(uint8_t*)0x7fff001fef3c = t275;
    *(uint8_t*)0x7fff001fef3b = t276;
    *(uint8_t*)0x7fff001fef3a = t277;
    *(uint8_t*)0x7fff001fef39 = t278;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t279;
    *(uint8_t*)0x7fff001fef46 = t280;
    *(uint8_t*)0x7fff001fef45 = t281;
    *(uint8_t*)0x7fff001fef44 = t282;
    *(uint8_t*)0x7fff001fef43 = t283;
    *(uint8_t*)0x7fff001fef42 = t284;
    *(uint8_t*)0x7fff001fef41 = t285;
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
    *(uint8_t*)0x7fff001fef67 = t286;
    *(uint8_t*)0x7fff001fef66 = t287;
    *(uint8_t*)0x7fff001fef65 = t288;
    *(uint8_t*)0x7fff001fef64 = t289;
    *(uint8_t*)0x7fff001fef63 = t290;
    *(uint8_t*)0x7fff001fef62 = t291;
    *(uint8_t*)0x7fff001fef61 = t292;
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
    *(uint8_t*)0x7fff001fef97 = t293;
    *(uint8_t*)0x7fff001fef96 = t294;
    *(uint8_t*)0x7fff001fef95 = t295;
    *(uint8_t*)0x7fff001fef94 = t296;
    *(uint8_t*)0x7fff001fef93 = t297;
    *(uint8_t*)0x7fff001fef92 = t298;
    *(uint8_t*)0x7fff001fef91 = t299;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t300;
    *(uint8_t*)0x7fff001fef9e = t301;
    *(uint8_t*)0x7fff001fef9d = t302;
    *(uint8_t*)0x7fff001fef9c = t303;
    *(uint8_t*)0x7fff001fef9b = t304;
    *(uint8_t*)0x7fff001fef9a = t305;
    *(uint8_t*)0x7fff001fef99 = t306;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t307;
    *(uint8_t*)0x7fff001fefb6 = t308;
    *(uint8_t*)0x7fff001fefb5 = t309;
    *(uint8_t*)0x7fff001fefb4 = t310;
    *(uint8_t*)0x7fff001fefb3 = t311;
    *(uint8_t*)0x7fff001fefb2 = t312;
    *(uint8_t*)0x7fff001fefb1 = t313;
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

    // 0x14039e2ef: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142aee077: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142aee088: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ae3eab: push rbp
    *(uint8_t*)0x7fff001fee37 = t286;
    *(uint8_t*)0x7fff001fee36 = t287;
    *(uint8_t*)0x7fff001fee35 = t288;
    *(uint8_t*)0x7fff001fee34 = t289;
    *(uint8_t*)0x7fff001fee33 = t290;
    *(uint8_t*)0x7fff001fee32 = t291;
    *(uint8_t*)0x7fff001fee31 = t292;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ae3edf: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc80f760148be64bd;

    // 0x141ae3ee6: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2822;

    // 0x141ae3ef9: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc80f760148be64be;

    // 0x141ae3f03: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v2852;

    // 0x141ae3f14: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2871;

    // 0x141ae3f2f: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x141ae3f52: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x555316cbf00cbeec;

    // 0x141ae3f5c: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2965;

    // 0x141ae3f64: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x63;
    *(uint8_t*)0x7fff001fed56 = 0x75;
    *(uint8_t*)0x7fff001fed55 = 0xdb;
    *(uint8_t*)0x7fff001fed54 = 0x53;
    *(uint8_t*)0x7fff001fed53 = 0xa5;
    *(uint8_t*)0x7fff001fed52 = 0x22;
    *(uint8_t*)0x7fff001fed51 = 0x66;
    *(uint64_t*)0x7fff001fed50 = v2980;

    // 0x141ae3f77: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x7055c0c08178ef62;

    // 0x141ae3f7f: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t314;
    *(uint8_t*)0x7fff001fee26 = t315;
    *(uint8_t*)0x7fff001fee25 = t316;
    *(uint8_t*)0x7fff001fee24 = t317;
    *(uint8_t*)0x7fff001fee23 = t318;
    *(uint8_t*)0x7fff001fee22 = t319;
    *(uint8_t*)0x7fff001fee21 = t320;
    *(uint64_t*)0x7fff001fee20 = v3010;

    // 0x141ae3f87: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3023;

    // 0x141ae3f90: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t321;
    *(uint8_t*)0x7fff001fedb6 = t322;
    *(uint8_t*)0x7fff001fedb5 = t323;
    *(uint8_t*)0x7fff001fedb4 = t324;
    *(uint8_t*)0x7fff001fedb3 = t325;
    *(uint8_t*)0x7fff001fedb2 = t326;
    *(uint8_t*)0x7fff001fedb1 = t327;
    *(uint64_t*)0x7fff001fedb0 = v3036;

    // 0x141ae3f99: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x60;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3049;

    // 0x141ae3fa2: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t328;
    *(uint8_t*)0x7fff001fee0e = t329;
    *(uint8_t*)0x7fff001fee0d = t330;
    *(uint8_t*)0x7fff001fee0c = t331;
    *(uint8_t*)0x7fff001fee0b = t332;
    *(uint8_t*)0x7fff001fee0a = t333;
    *(uint8_t*)0x7fff001fee09 = t334;
    *(uint64_t*)0x7fff001fee08 = v3062;

    // 0x141ae3fae: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t335;
    *(uint8_t*)0x7fff001fedde = t336;
    *(uint8_t*)0x7fff001feddd = t337;
    *(uint8_t*)0x7fff001feddc = t338;
    *(uint8_t*)0x7fff001feddb = t339;
    *(uint8_t*)0x7fff001fedda = t340;
    *(uint8_t*)0x7fff001fedd9 = t341;
    *(uint64_t*)0x7fff001fedd8 = v3075;

    // 0x141ae3fc2: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t342;
    *(uint8_t*)0x7fff001fed16 = t343;
    *(uint8_t*)0x7fff001fed15 = t344;
    *(uint8_t*)0x7fff001fed14 = t345;
    *(uint8_t*)0x7fff001fed13 = t346;
    *(uint8_t*)0x7fff001fed12 = t347;
    *(uint8_t*)0x7fff001fed11 = t348;
    *(uint64_t*)0x7fff001fed10 = v3090;

    // 0x141ae3fd1: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3103;

    // 0x141ae3fdd: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t349;
    *(uint8_t*)0x7fff001fed8e = t350;
    *(uint8_t*)0x7fff001fed8d = t351;
    *(uint8_t*)0x7fff001fed8c = t352;
    *(uint8_t*)0x7fff001fed8b = t353;
    *(uint8_t*)0x7fff001fed8a = t354;
    *(uint8_t*)0x7fff001fed89 = t355;
    *(uint64_t*)0x7fff001fed88 = v3116;

    // 0x141ae3fec: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t356;
    *(uint8_t*)0x7fff001fecfe = t357;
    *(uint8_t*)0x7fff001fecfd = t358;
    *(uint8_t*)0x7fff001fecfc = t359;
    *(uint8_t*)0x7fff001fecfb = t360;
    *(uint8_t*)0x7fff001fecfa = t361;
    *(uint8_t*)0x7fff001fecf9 = t362;
    *(uint64_t*)0x7fff001fecf8 = v3129;

    // 0x141ae3ffb: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t363;
    *(uint8_t*)0x7fff001fed66 = t364;
    *(uint8_t*)0x7fff001fed65 = t365;
    *(uint8_t*)0x7fff001fed64 = t366;
    *(uint8_t*)0x7fff001fed63 = t367;
    *(uint8_t*)0x7fff001fed62 = t368;
    *(uint8_t*)0x7fff001fed61 = t369;
    *(uint64_t*)0x7fff001fed60 = v3142;

    // 0x141ae400a: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t370;
    *(uint8_t*)0x7fff001fed06 = t371;
    *(uint8_t*)0x7fff001fed05 = t372;
    *(uint8_t*)0x7fff001fed04 = t373;
    *(uint8_t*)0x7fff001fed03 = t374;
    *(uint8_t*)0x7fff001fed02 = t375;
    *(uint8_t*)0x7fff001fed01 = t376;
    *(uint64_t*)0x7fff001fed00 = v3155;

    // 0x141ae4019: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t377;
    *(uint8_t*)0x7fff001fed86 = t378;
    *(uint8_t*)0x7fff001fed85 = t379;
    *(uint8_t*)0x7fff001fed84 = t380;
    *(uint8_t*)0x7fff001fed83 = t381;
    *(uint8_t*)0x7fff001fed82 = t382;
    *(uint8_t*)0x7fff001fed81 = t383;
    *(uint64_t*)0x7fff001fed80 = v3168;

    // 0x141ae402e: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3183;

    // 0x141ae4041: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x7055c0c08178ef61;

    // 0x141ae404a: mov dword ptr [rbp - 0xc0], esi
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x1;
    *(uint32_t*)0x7fff001fed70 = 0x1;

    // 0x141ae40c9: mov word ptr [rdi + rcx], si
    *(uint8_t*)0x7fff001fece9 = 0x4c;
    *(uint8_t*)0x7fff001fece8 = 0xe2;
    *(uint16_t*)0x7fff001fece8 = 0x4ce2;

    // 0x141ae412e: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3442;

    // 0x141ae4132: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v3088;

    // 0x141ae4173: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x141ae41e5: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3412;

    // 0x141ae420e: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3641;

    // 0x141ae422d: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xff;
    *(uint8_t*)0x7fff001fed1e = 0x93;
    *(uint8_t*)0x7fff001fed1d = 0xb7;
    *(uint8_t*)0x7fff001fed1c = 0xfe;
    *(uint8_t*)0x7fff001fed1b = 0xff;
    *(uint8_t*)0x7fff001fed1a = 0xd7;
    *(uint8_t*)0x7fff001fed19 = 0xbb;
    *(uint64_t*)0x7fff001fed18 = v3754;

    // 0x141ae4271: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x82;
    *(uint8_t*)0x7fff001fed26 = 0xef;
    *(uint8_t*)0x7fff001fed25 = 0x1f;
    *(uint8_t*)0x7fff001fed24 = 0xa6;
    *(uint8_t*)0x7fff001fed23 = 0x3;
    *(uint8_t*)0x7fff001fed22 = 0xf0;
    *(uint8_t*)0x7fff001fed21 = 0xea;
    *(uint64_t*)0x7fff001fed20 = v3832;

    // 0x141ae4297: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3854;

    // 0x141ae42d3: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3968;

    // 0x141ae437d: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0xd7;
    *(uint8_t*)0x7fff001fed2e = 0x7c;
    *(uint8_t*)0x7fff001fed2d = 0x74;
    *(uint8_t*)0x7fff001fed2c = 0xbc;
    *(uint8_t*)0x7fff001fed2b = 0x7d;
    *(uint8_t*)0x7fff001fed2a = 0xd;
    *(uint8_t*)0x7fff001fed29 = 0x25;
    *(uint64_t*)0x7fff001fed28 = v4165;

    // 0x141ae43e9: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x32;
    *(uint8_t*)0x7fff001fede6 = 0x66;
    *(uint8_t*)0x7fff001fede5 = 0x49;
    *(uint8_t*)0x7fff001fede4 = 0xfc;
    *(uint8_t*)0x7fff001fede3 = 0x43;
    *(uint8_t*)0x7fff001fede2 = 0xba;
    *(uint8_t*)0x7fff001fede1 = 0x96;
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x141ae441a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x14;
    *(uint8_t*)0x7fff001fed31 = 0xff;
    *(uint64_t*)0x7fff001fed30 = v4343;

    // 0x141ae454a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6ce20e4285f8ab8;

    // 0x141ae455a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4707;

    // 0x141ae4627: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4939;

    // 0x141ae4675: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x54b28b8f747dcfc6;

    // 0x141ae46ab: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5093;

    // 0x141ae46b9: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0xd0;
    *(uint8_t*)0x7fff001fed3e = 0xb7;
    *(uint8_t*)0x7fff001fed3d = 0xef;
    *(uint8_t*)0x7fff001fed3c = 0x1e;
    *(uint8_t*)0x7fff001fed3b = 0x39;
    *(uint8_t*)0x7fff001fed3a = 0x7f;
    *(uint8_t*)0x7fff001fed39 = 0xc9;
    *(uint64_t*)0x7fff001fed38 = v5122;

    // 0x141ae4747: mov dword ptr [rbp - 0xbc], ecx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x141ae47c8: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x7c;
    *(uint8_t*)0x7fff001fed46 = 0xc0;
    *(uint8_t*)0x7fff001fed45 = 0x75;
    *(uint8_t*)0x7fff001fed44 = 0x5c;
    *(uint8_t*)0x7fff001fed43 = 0x6f;
    *(uint8_t*)0x7fff001fed42 = 0xe6;
    *(uint8_t*)0x7fff001fed41 = 0x1b;
    *(uint64_t*)0x7fff001fed40 = v5440;

    // 0x141ae47e2: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5484;

    // 0x141ae480c: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5544;

    // 0x141ae4950: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5918;

    // 0x141ae496d: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5946;

    // 0x141ae497f: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5963;

    // 0x141ae49ec: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x9;
    *(uint8_t*)0x7fff001fedce = 0xf3;
    *(uint8_t*)0x7fff001fedcd = 0x9a;
    *(uint8_t*)0x7fff001fedcc = 0x4a;
    *(uint8_t*)0x7fff001fedcb = 0x19;
    *(uint8_t*)0x7fff001fedca = 0x9;
    *(uint8_t*)0x7fff001fedc9 = 0x5c;
    *(uint64_t*)0x7fff001fedc8 = v6127;

    // 0x141ae4a3d: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6240;

    // 0x141ae4a48: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6262;

    // 0x141ae4a50: mov ecx, edx
    *(bytes<0>*)<sym> = t384;

    // 0x141ae4a55: and ecx, eax
    *(bytes<0>*)<sym> = t385;

    // 0x141ae4a57: add ecx, ecx
    *(bytes<0>*)<sym> = t386;

    // 0x141ae4a59: lea esi, [rdx + r13]
    *(bytes<0>*)<sym> = t387;

    // 0x141ae4a65: sub esi, ecx
    *(bytes<0>*)<sym> = t388;

    // 0x141ae4a78: and edi, ecx
    *(bytes<0>*)<sym> = t389;

    // 0x141ae4a85: and eax, r10d
    *(bytes<0>*)<sym> = t390;

    // 0x141ae4a88: and ebx, r10d
    *(bytes<0>*)<sym> = t391;

    // 0x141ae4a99: lea esi, [r8 + r11]
    *(bytes<0>*)<sym> = t392;

    // 0x141ae4aa3: cmp ecx, eax
    *(bytes<0>*)<sym> = t393;

    // 0x141ae4aac: cmp ebx, eax
    *(bytes<0>*)<sym> = t394;

    // 0x141ae4ab5: add esi, r15d
    *(bytes<0>*)<sym> = t395;

    // 0x141ae4abb: sub esi, edi
    *(bytes<0>*)<sym> = t396;

    // 0x141ae4abd: sub esi, r14d
    *(bytes<0>*)<sym> = t397;

    // 0x141ae4ad7: and esi, eax
    *(bytes<0>*)<sym> = t398;

    // 0x141ae4ad9: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t399;
    *(uint8_t*)0x7fff001fed4e = t400;
    *(uint8_t*)0x7fff001fed4d = t401;
    *(uint8_t*)0x7fff001fed4c = t402;
    *(uint8_t*)0x7fff001fed4b = t403;
    *(uint8_t*)0x7fff001fed4a = t404;
    *(uint8_t*)0x7fff001fed49 = t405;
    *(uint64_t*)0x7fff001fed48 = v6506;

    // 0x141ae4ae5: and r12d, ebx
    *(bytes<0>*)<sym> = t406;

    // 0x141ae4ae8: and ecx, ebx
    *(bytes<0>*)<sym> = t407;

    // 0x141ae4af1: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t408;
    *(uint8_t*)0x7fff001fee2e = t409;
    *(uint8_t*)0x7fff001fee2d = t410;
    *(uint8_t*)0x7fff001fee2c = t411;
    *(uint8_t*)0x7fff001fee2b = t412;
    *(uint8_t*)0x7fff001fee2a = t413;
    *(uint8_t*)0x7fff001fee29 = t414;
    *(uint64_t*)0x7fff001fee28 = v6544;

    // 0x141ae4afc: add eax, r9d
    *(bytes<0>*)<sym> = t415;

    // 0x141ae4b05: cmp r11d, r12d
    *(bytes<0>*)<sym> = t416;

    // 0x141ae4b0c: mov ebx, r15d
    *(bytes<0>*)<sym> = t417;

    // 0x141ae4b0f: mov dword ptr [rbp - 0xb4], r15d
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = t418;
    *(uint32_t*)0x7fff001fed7c = t417;

    // 0x141ae4b16: add r8d, r15d
    *(bytes<0>*)<sym> = t419;

    // 0x141ae4b1c: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t420;

    // 0x141ae4b27: mov r13d, r15d
    *(bytes<0>*)<sym> = t421;

    // 0x141ae4b2a: and r13d, ebx
    *(bytes<0>*)<sym> = t422;

    // 0x141ae4b2d: or r13d, r10d
    *(bytes<0>*)<sym> = t423;

    // 0x141ae4b33: cmp ecx, r12d
    *(bytes<0>*)<sym> = t424;

    // 0x141ae4b3a: mov dword ptr [rbp - 0xb8], r14d
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = t425;
    *(uint32_t*)0x7fff001fed78 = t426;

    // 0x141ae4b41: add edi, r14d
    *(bytes<0>*)<sym> = t427;

    // 0x141ae4b44: neg edi
    *(bytes<0>*)<sym> = t428;

    // 0x141ae4b48: test edi, 0x1fffff
    *(bytes<0>*)<sym> = t429;

    // 0x141ae4b51: mov r11d, ebx
    *(bytes<0>*)<sym> = t430;

    // 0x141ae4b54: and r11d, r14d
    *(bytes<0>*)<sym> = t431;

    // 0x141ae4b57: or r11d, r8d
    *(bytes<0>*)<sym> = t432;

    // 0x141ae4b5a: add eax, r13d
    *(bytes<0>*)<sym> = t433;

    // 0x141ae4b60: sub eax, esi
    *(bytes<0>*)<sym> = t434;

    // 0x141ae4b62: sub eax, r11d
    *(bytes<0>*)<sym> = t435;

    // 0x141ae4b7c: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t436;
    *(uint8_t*)0x7fff001fedee = t437;
    *(uint8_t*)0x7fff001feded = t438;
    *(uint8_t*)0x7fff001fedec = t439;
    *(uint8_t*)0x7fff001fedeb = t440;
    *(uint8_t*)0x7fff001fedea = t441;
    *(uint8_t*)0x7fff001fede9 = t442;
    *(uint64_t*)0x7fff001fede8 = v6782;

    // 0x141ae4b96: xor eax, ecx
    *(bytes<0>*)<sym> = t443;

    // 0x141ae4bac: and r12d, eax
    *(bytes<0>*)<sym> = t444;

    // 0x141ae4baf: and r14d, eax
    *(bytes<0>*)<sym> = t445;

    // 0x141ae4bb2: cmp r9d, r12d
    *(bytes<0>*)<sym> = t446;

    // 0x141ae4bc2: add r13d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t447;

    // 0x141ae4bc6: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = t448;

    // 0x141ae4bd8: cmp r14d, r12d
    *(bytes<0>*)<sym> = t449;

    // 0x141ae4be7: add r11d, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t450;

    // 0x141ae4bee: neg r11d
    *(bytes<0>*)<sym> = t451;

    // 0x141ae4bf1: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t452;

    // 0x141ae4c02: movzx eax, cl
    *(bytes<0>*)<sym> = t453;
    *(bytes<0>*)<sym> = t454;

    // 0x141ae4c26: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7051;

    // 0x141ae4c2a: mov eax, edi
    *(bytes<0>*)<sym> = t455;

    // 0x141ae4c2c: and eax, 0x7812a4
    *(bytes<0>*)<sym> = t456;

    // 0x141ae4c31: add eax, eax
    *(bytes<0>*)<sym> = t457;

    // 0x141ae4c33: lea r9d, [rdi - 0x7ed5c]
    *(bytes<0>*)<sym> = t458;

    // 0x141ae4c3f: and r9d, ecx
    *(bytes<0>*)<sym> = t459;

    // 0x141ae4c42: neg eax
    *(bytes<0>*)<sym> = t460;

    // 0x141ae4c44: lea r13d, [rdi + rax]
    *(bytes<0>*)<sym> = t461;

    // 0x141ae4c48: add r13d, 0xfff812a4
    *(bytes<0>*)<sym> = t462;

    // 0x141ae4c4f: and r13d, ecx
    *(bytes<0>*)<sym> = t463;

    // 0x141ae4c63: and ecx, 0xff91aaff
    *(bytes<0>*)<sym> = t464;

    // 0x141ae4c6c: cmp r9d, 0xf812a4
    *(bytes<0>*)<sym> = t465;

    // 0x141ae4c79: cmp r13d, r9d
    *(bytes<0>*)<sym> = t466;

    // 0x141ae4c7f: add esi, r8d
    *(bytes<0>*)<sym> = t467;

    // 0x141ae4c88: lea eax, [rsi + r14]
    *(bytes<0>*)<sym> = t468;

    // 0x141ae4c8f: sub eax, ecx
    *(bytes<0>*)<sym> = t469;

    // 0x141ae4c91: sub eax, edx
    *(bytes<0>*)<sym> = t470;

    // 0x141ae4ca2: and r9d, eax
    *(bytes<0>*)<sym> = t471;

    // 0x141ae4ca5: and r11d, eax
    *(bytes<0>*)<sym> = t472;

    // 0x141ae4cb3: and r12d, 0x1ff12
    *(bytes<0>*)<sym> = t473;

    // 0x141ae4cd0: cmp r9d, r14d
    *(bytes<0>*)<sym> = t474;

    // 0x141ae4cda: test esi, 0xffffff
    *(bytes<0>*)<sym> = t475;

    // 0x141ae4ce4: and r14d, r8d
    *(bytes<0>*)<sym> = t476;

    // 0x141ae4ce7: or r14d, r15d
    *(bytes<0>*)<sym> = t477;

    // 0x141ae4cea: add ecx, edx
    *(bytes<0>*)<sym> = t478;

    // 0x141ae4cec: neg ecx
    *(bytes<0>*)<sym> = t479;

    // 0x141ae4cf0: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t480;

    // 0x141ae4cfa: and esi, edx
    *(bytes<0>*)<sym> = t481;

    // 0x141ae4cfe: cmp r11d, r9d
    *(bytes<0>*)<sym> = t482;

    // 0x141ae4d04: or ecx, esi
    *(bytes<0>*)<sym> = t483;

    // 0x141ae4d06: or ecx, r12d
    *(bytes<0>*)<sym> = t484;

    // 0x141ae4d09: add r14d, r10d
    *(bytes<0>*)<sym> = t485;

    // 0x141ae4d0c: imul ecx, eax
    *(bytes<0>*)<sym> = t486;

    // 0x141ae4d0f: add ecx, r14d
    *(bytes<0>*)<sym> = t487;

    // 0x141ae4d12: add ecx, -0x77
    *(bytes<0>*)<sym> = t488;

    // 0x141ae4d3e: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7521;

    // 0x141ae4d74: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7571;

    // 0x141ae4e29: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ae4e2f: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0xa7568d;

    // 0x141ae4e65: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ae4e73: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ae4e8b: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xa84ba7;

    // 0x141ae4ebf: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x4;
    *(uint64_t*)0x7fff001fedb0 = v8040;

    // 0x141ae4f1a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x60;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x4;
    *(uint64_t*)0x7fff001fee20 = v8155;

    // 0x141ae4f2f: or eax, r13d
    *(bytes<0>*)<sym> = t489;

    // 0x141ae4f32: lea esi, [r11 + r13]
    *(bytes<0>*)<sym> = t489;

    // 0x141ae4f46: and edi, r8d
    *(bytes<0>*)<sym> = t490;

    // 0x141ae4f5f: lea r9d, [rcx + rdx]
    *(bytes<0>*)<sym> = t491;

    // 0x141ae4f63: or ecx, edx
    *(bytes<0>*)<sym> = t491;

    // 0x141ae4f68: cmp eax, edi
    *(bytes<0>*)<sym> = t492;

    // 0x141ae4f70: cmp esi, edi
    *(bytes<0>*)<sym> = t492;

    // 0x141ae4f75: add r9d, r8d
    *(bytes<0>*)<sym> = t493;

    // 0x141ae4f7b: sub r9d, ecx
    *(bytes<0>*)<sym> = t494;

    // 0x141ae4f7e: sub r9d, eax
    *(bytes<0>*)<sym> = t495;

    // 0x141ae4f81: mov r14d, eax
    *(bytes<0>*)<sym> = t496;

    // 0x141ae4f93: and edi, eax
    *(bytes<0>*)<sym> = t497;

    // 0x141ae4f95: and r10d, eax
    *(bytes<0>*)<sym> = t498;

    // 0x141ae4fa6: mov dword ptr [rbp - 0x20], r9d
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x141ae4faa: lea eax, [r11 + r13]
    *(bytes<0>*)<sym> = t499;

    // 0x141ae4fae: or r11d, r13d
    *(bytes<0>*)<sym> = t499;

    // 0x141ae4fb4: cmp ebx, edi
    *(bytes<0>*)<sym> = t500;

    // 0x141ae4fba: mov r9d, r8d
    *(bytes<0>*)<sym> = t501;

    // 0x141ae4fbd: mov dword ptr [rbp - 0x88], r8d
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = t501;

    // 0x141ae4fc4: add edx, r8d
    *(bytes<0>*)<sym> = t502;

    // 0x141ae4fca: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t503;

    // 0x141ae4fd4: mov ebx, r8d
    *(bytes<0>*)<sym> = t504;

    // 0x141ae4fd7: and ebx, r9d
    *(bytes<0>*)<sym> = t505;

    // 0x141ae4fda: or ebx, r15d
    *(bytes<0>*)<sym> = t506;

    // 0x141ae4fe0: cmp r10d, edi
    *(bytes<0>*)<sym> = t507;

    // 0x141ae4fe7: mov dword ptr [rbp - 0x48], r14d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = v8328;

    // 0x141ae4feb: add ecx, r14d
    *(bytes<0>*)<sym> = t508;

    // 0x141ae4fee: neg ecx
    *(bytes<0>*)<sym> = t509;

    // 0x141ae4ff3: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t510;

    // 0x141ae500a: mov r9d, r10d
    *(bytes<0>*)<sym> = t511;

    // 0x141ae500d: and r9d, r14d
    *(bytes<0>*)<sym> = t512;

    // 0x141ae5010: or r9d, r12d
    *(bytes<0>*)<sym> = t513;

    // 0x141ae5013: add eax, ebx
    *(bytes<0>*)<sym> = t514;

    // 0x141ae5017: sub eax, r11d
    *(bytes<0>*)<sym> = t515;

    // 0x141ae501a: sub eax, r9d
    *(bytes<0>*)<sym> = t516;

    // 0x141ae503d: mov edx, ecx
    *(bytes<0>*)<sym> = t517;

    // 0x141ae504a: and edi, eax
    *(bytes<0>*)<sym> = t518;

    // 0x141ae504c: and r14d, eax
    *(bytes<0>*)<sym> = t519;

    // 0x141ae504f: cmp dword ptr [rbp - 0x20], edi
    *(bytes<0>*)<sym> = t520;

    // 0x141ae505f: add ebx, r13d
    *(bytes<0>*)<sym> = t521;

    // 0x141ae5062: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = t522;

    // 0x141ae5072: cmp r14d, edi
    *(bytes<0>*)<sym> = t523;

    // 0x141ae507f: add r9d, r11d
    *(bytes<0>*)<sym> = t524;

    // 0x141ae5082: neg r9d
    *(bytes<0>*)<sym> = t525;

    // 0x141ae5085: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = t526;

    // 0x141ae5096: movzx eax, cl
    *(bytes<0>*)<sym> = t527;
    *(bytes<0>*)<sym> = t528;

    // 0x141ae511c: cmp qword ptr [rbp - 0xf0], 0
    *(bytes<0>*)<sym> = v5440;

    // 0x141ae51ad: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xffe00800;

    // 0x141ae51b5: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0xffe00800;

    // 0x141ae51e9: cmp edi, r8d
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x141ae5208: mov qword ptr [r10 + r15], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9271;

    // 0x141ae5212: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x141ae5220: mov qword ptr [r13], rdi
    *(uint8_t*)0x7fff001fee47 = 0x9;
    *(uint8_t*)0x7fff001fee46 = 0xf3;
    *(uint8_t*)0x7fff001fee45 = 0x9a;
    *(uint8_t*)0x7fff001fee44 = 0x4a;
    *(uint8_t*)0x7fff001fee43 = 0x19;
    *(uint8_t*)0x7fff001fee42 = 0x9;
    *(uint8_t*)0x7fff001fee41 = 0x5c;
    *(uint64_t*)0x7fff001fee40 = v9308;

    // 0x141ae5228: mov qword ptr [r13 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v9321;

    // 0x141ae5230: mov qword ptr [r13 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v9334;

    // 0x141ae5238: mov qword ptr [r13 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v9347;

    // 0x141ae523c: mov qword ptr [r13 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t529;
    *(uint8_t*)0x7fff001fef2e = t530;
    *(uint8_t*)0x7fff001fef2d = t531;
    *(uint8_t*)0x7fff001fef2c = t532;
    *(uint8_t*)0x7fff001fef2b = t533;
    *(uint8_t*)0x7fff001fef2a = t534;
    *(uint8_t*)0x7fff001fef29 = t535;
    *(uint64_t*)0x7fff001fef28 = v8920;

    // 0x141ae5243: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9036;

    // 0x141ae5274: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t536;
    *(uint8_t*)0x7fff001fed86 = t537;
    *(uint8_t*)0x7fff001fed85 = t538;
    *(uint8_t*)0x7fff001fed84 = t539;
    *(uint8_t*)0x7fff001fed83 = t540;
    *(uint8_t*)0x7fff001fed82 = t541;
    *(uint8_t*)0x7fff001fed81 = t542;
    *(uint64_t*)0x7fff001fed80 = v9425;

    // 0x141ae52e3: mov qword ptr [r13 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v9543;

    // 0x141ae5324: mov qword ptr [r13 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t543;
    *(uint8_t*)0x7fff001fef46 = t544;
    *(uint8_t*)0x7fff001fef45 = t545;
    *(uint8_t*)0x7fff001fef44 = t546;
    *(uint8_t*)0x7fff001fef43 = t547;
    *(uint8_t*)0x7fff001fef42 = t548;
    *(uint8_t*)0x7fff001fef41 = t549;
    *(uint64_t*)0x7fff001fef40 = v9607;

    // 0x141ae5340: mov qword ptr [r13 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v9642;

    // 0x141ae5347: mov qword ptr [r13 + 0x158], r11
    *(uint8_t*)0x7fff001fef9f = t550;
    *(uint8_t*)0x7fff001fef9e = t551;
    *(uint8_t*)0x7fff001fef9d = t552;
    *(uint8_t*)0x7fff001fef9c = t553;
    *(uint8_t*)0x7fff001fef9b = t554;
    *(uint8_t*)0x7fff001fef9a = t555;
    *(uint8_t*)0x7fff001fef99 = t556;
    *(uint64_t*)0x7fff001fef98 = v9527;

    // 0x141ae539a: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9794;

    // 0x141ae53da: mov qword ptr [r13 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v9851;

    // 0x14045bb8b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xbb;
    *(uint64_t*)0x7fff001fee38 = 0x14045bb90;

    // 0x14045bb98: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xbb;
    *(uint64_t*)0x7fff001feff8 = 0x14045bb9c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t557;
    *(uint8_t*)0x7fff001feff6 = t558;
    *(uint8_t*)0x7fff001feff5 = t559;
    *(uint8_t*)0x7fff001feff4 = t560;
    *(uint8_t*)0x7fff001feff3 = t561;
    *(uint8_t*)0x7fff001feff2 = t562;
    *(uint8_t*)0x7fff001feff1 = t563;
    *(uint64_t*)0x7fff001feff0 = v10108;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t564;
    *(uint8_t*)0x7fff001fefee = t565;
    *(uint8_t*)0x7fff001fefed = t566;
    *(uint8_t*)0x7fff001fefec = t567;
    *(uint8_t*)0x7fff001fefeb = t568;
    *(uint8_t*)0x7fff001fefea = t569;
    *(uint8_t*)0x7fff001fefe9 = t570;
    *(uint64_t*)0x7fff001fefe8 = v10116;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t571;
    *(uint8_t*)0x7fff001fefe6 = t572;
    *(uint8_t*)0x7fff001fefe5 = t573;
    *(uint8_t*)0x7fff001fefe4 = t574;
    *(uint8_t*)0x7fff001fefe3 = t575;
    *(uint8_t*)0x7fff001fefe2 = t576;
    *(uint8_t*)0x7fff001fefe1 = t577;
    *(uint64_t*)0x7fff001fefe0 = v10148;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t578;
    *(uint8_t*)0x7fff001fefde = t579;
    *(uint8_t*)0x7fff001fefdd = t580;
    *(uint8_t*)0x7fff001fefdc = t581;
    *(uint8_t*)0x7fff001fefdb = t582;
    *(uint8_t*)0x7fff001fefda = t583;
    *(uint8_t*)0x7fff001fefd9 = t584;
    *(uint64_t*)0x7fff001fefd8 = v10146;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x108bda169a4bade0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x108bda169a4bade2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x108bda169a4bade4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x108bda169a4bade6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x108bda169a4bade8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x108bda169a4badea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x108bda169a4badec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x108bda169a4badee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x108bda169a4badf0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x108bda169a4badf2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x108bda169a4badf4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x108bda169a4badf6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x108bda169a4badf8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x108bda169a4badfa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x108bda169a4badfc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x108bda169a4badfe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x108bda169a4bae00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x108bda169a4bae02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x108bda169a4bae04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x108bda169a4bae06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x108bda169a4bae08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x108bda169a4bae0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x108bda169a4bae0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x108bda169a4bae0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x108bda169a4bae10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x108bda169a4bae12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x108bda169a4bae14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x108bda169a4bae16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x108bda169a4bae18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x108bda169a4bae1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x108bda169a4bae1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x108bda169a4bae1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x108bda169a4bae20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x108bda169a4bae22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x108bda169a4bae24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x108bda169a4bae26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x108bda169a4bae28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x108bda169a4bae2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x108bda169a4bae2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x108bda169a4bae2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x108bda169a4bae30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;
```
