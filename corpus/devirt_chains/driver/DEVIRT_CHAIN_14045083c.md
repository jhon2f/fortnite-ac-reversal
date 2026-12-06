# Devirtualized pseudocode — chain driver_14045083c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045083c` |
| seed | `0xe5c6bc796415053` |
| insns_emulated | `4000` |
| expected_insns | `1452` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8c0626d6462bf8e4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1321 |
| raw mem_writes | 6731 |
| stmts after lifting | 8052 |
| constant-only writes before fold | 6761 |
| constant-only writes after fold  | 6761 |
| byte-stores coalesced | 172 |
| stmts killed by DCE | 6044 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x8c0626d6462be578
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x8c0626d6462bf8e6
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2907)
    t2 = zext<?>(v2912)
    t3 = (v2920 >> 0x1d)
    t4 = concat(0x0, ((v2951 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v2959)
    t6 = (v2968 << 0x1d)
    t7 = (v2913 | v2970)
    t8 = (v2984 >> 0x3a)
    t9 = concat(extract<63:8>(v2960), ((v2998 == 1) ? 0x1 : 0x0))
   t10 = concat(0x0, (((v2951 == 1) ? 0x1 : 0x0) & ((v2998 == 1) ? 0x1 : 0x0)))
   t11 = concat(0x0, ((((v2951 == 1) ? 0x1 : 0x0) & ((v2998 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2986)))
   t12 = zext<?>(v3018)
   t13 = (v3019 << 0x3a)
   t14 = (v2977 & v3028)
   t15 = (v3030 - v3037)
   t16 = (v3039 + v3021)
   t17 = (v3419 * v3404)
   t18 = (v3426 - v3037)
   t19 = (v3281 + v3430)
   t20 = (v3575 + v3430)
   t21 = (v3594 + v3430)
   t22 = (v3613 + v3430)
   t23 = (v3632 + v3430)
   t24 = (v3651 + v3430)
   t25 = (v5398 ^ v5394)
   t26 = (v5400 * v5394)
   t27 = (v5411 >> 0x3c)
   t28 = (v5420 >> 0x20)
   t29 = (v5422 >> (zext<64>(extract<7:0>(v5413)) & 0x3f))
   t30 = (v5429 ^ v5407)
   t31 = (v5445 ^ v5443)
   t32 = (v5447 * v5443)
   t33 = (v5458 >> 0x3c)
   t34 = (v5467 >> 0x20)
   t35 = (v5469 >> (zext<64>(extract<7:0>(v5460)) & 0x3f))
   t36 = (v5436 * v5394)
   t37 = (v5476 ^ v5454)
   t38 = (v5487 * v5443)
   t39 = (v5494 ^ v5483)
   t40 = (v5507 ^ v5505)
   t41 = (v5509 * v5505)
   t42 = (v5520 >> 0x3c)
   t43 = (v5529 >> 0x20)
   t44 = (v5531 >> (zext<64>(extract<7:0>(v5522)) & 0x3f))
   t45 = (v5545 + v5498)
   t46 = (v5538 ^ v5516)
   t47 = (v5555 * v5505)
   t48 = (v5562 ^ v5483)
   t49 = (v5573 ^ v5566)
   t50 = (v5584 ^ v5582)
   t51 = (v5586 * v5582)
   t52 = (v5597 >> 0x3c)
   t53 = (v5606 >> 0x20)
   t54 = (v5608 >> (zext<64>(extract<7:0>(v5599)) & 0x3f))
   t55 = (v5615 ^ v5593)
   t56 = (v5622 * v5582)
   t57 = (v5629 ^ v5483)
   t58 = (v5640 ^ v5633)
   t59 = (v5642 | v5575)
   t60 = concat(0x0, ((v5661 == 1) ? 0x1 : 0x0))
   t61 = (v5797 ^ v5795)
   t62 = (v5799 * v5795)
   t63 = (v5810 >> 0x3c)
   t64 = (v5819 >> 0x20)
   t65 = (v5821 >> (zext<64>(extract<7:0>(v5812)) & 0x3f))
   t66 = (v5828 ^ v5806)
   t67 = (v5871 * v5795)
   t68 = (v5878 ^ v5483)
   t69 = concat(0x0, ((v5904 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v5998)
   t71 = (v5547 * v5999)
   t72 = (v6225 - v6188)
   t73 = (v6425 - v6432)
   t74 = (v6448 + v6440)
   t75 = (v6472 ^ v6470)
   t76 = (v6474 * v6470)
   t77 = (v6485 >> 0x3c)
   t78 = (v6494 >> 0x20)
   t79 = (v6496 >> (zext<64>(extract<7:0>(v6487)) & 0x3f))
   t80 = (v6512 ^ v6510)
   t81 = (v6514 * v6510)
   t82 = (v6525 >> 0x3c)
   t83 = (v6534 >> 0x20)
   t84 = (v6536 >> (zext<64>(extract<7:0>(v6527)) & 0x3f))
   t85 = (v6503 ^ v6481)
   t86 = (v6550 * v6470)
   t87 = (v6543 ^ v6521)
   t88 = (v6561 * v6510)
   t89 = (v6568 ^ v6557)
   t90 = (v6579 ^ v6572)
   t91 = (v6590 ^ v6588)
   t92 = (v6592 * v6588)
   t93 = (v6603 >> 0x3c)
   t94 = (v6612 >> 0x20)
   t95 = (v6614 >> (zext<64>(extract<7:0>(v6605)) & 0x3f))
   t96 = (v6621 ^ v6599)
   t97 = (v6628 * v6588)
   t98 = (v6635 ^ v6557)
   t99 = (v6646 ^ v6639)
  t100 = (v6657 ^ v6655)
  t101 = (v6659 * v6655)
  t102 = (v6670 >> 0x3c)
  t103 = (v6679 >> 0x20)
  t104 = (v6681 >> (zext<64>(extract<7:0>(v6672)) & 0x3f))
  t105 = (v6648 | v6581)
  t106 = (v6688 ^ v6666)
  t107 = (v6702 * v6655)
  t108 = (v6709 ^ v6557)
  t109 = (v6720 ^ v6713)
  t110 = (v6753 - v6462)
  t111 = (v6722 | v6695)
  t112 = concat(0x0, ((v6785 == 1) ? 0x1 : 0x0))
  t113 = (v5396 ^ v6811)
  t114 = (v6813 * v6811)
  t115 = (v6824 >> 0x3c)
  t116 = (v6833 >> 0x20)
  t117 = (v6835 >> (zext<64>(extract<7:0>(v6826)) & 0x3f))
  t118 = (v6842 ^ v6820)
  t119 = (v6849 * v6811)
  t120 = (v6856 ^ v6557)
  t121 = (v6860 - v6462)
  t122 = (v6896 + v6888)
  t123 = (v6910 ^ v6906)
  t124 = (v6912 * v6906)
  t125 = (v6923 >> 0x3c)
  t126 = (v6932 >> 0x20)
  t127 = (v6934 >> (zext<64>(extract<7:0>(v6925)) & 0x3f))
  t128 = (v6941 ^ v6919)
  t129 = (v6957 ^ v6955)
  t130 = (v6959 * v6955)
  t131 = (v6970 >> 0x3c)
  t132 = (v6979 >> 0x20)
  t133 = (v6981 >> (zext<64>(extract<7:0>(v6972)) & 0x3f))
  t134 = (v6948 * v6906)
  t135 = (v6988 ^ v6966)
  t136 = (v6999 * v6955)
  t137 = (v7035 - v7027)
  t138 = (v6995 ^ v7006)
  t139 = concat(0x6e1f5b614403e8, ((v7077 == 1) ? 0x1 : 0x0))
  t140 = (v7087 ^ v7085)
  t141 = (v7091 * v7085)
  t142 = (v7102 >> 0x3c)
  t143 = (v7111 >> 0x20)
  t144 = (v7113 >> (zext<64>(extract<7:0>(v7104)) & 0x3f))
  t145 = (v7120 ^ v7098)
  t146 = (v7127 * v7085)
  t147 = (v7134 ^ v7006)
  t148 = concat(0x0, ((v7160 == 1) ? 0x1 : 0x0))
  t149 = (v7177 ^ v7175)
  t150 = (v7179 * v7175)
  t151 = (v7190 >> 0x3c)
  t152 = (v7199 >> 0x20)
  t153 = (v7201 >> (zext<64>(extract<7:0>(v7192)) & 0x3f))
  t154 = (v7208 ^ v7186)
  t155 = (v7215 * v7175)
  t156 = zext<?>(v7226)
  t157 = concat(extract<63:8>(v7227), (((v7077 == 1) ? 0x1 : 0x0) & ((v7160 == 1) ? 0x1 : 0x0)))
  t158 = concat(extract<63:8>(v7227), 0x0)
  t159 = (v7222 ^ v7006)
  t160 = concat(0x0, ((v7265 == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v7286)
  t162 = (v7089 ^ v7296)
  t163 = (v7298 * v7296)
  t164 = (v7309 >> 0x3c)
  t165 = (v7318 >> 0x20)
  t166 = (v7320 >> (zext<64>(extract<7:0>(v7311)) & 0x3f))
  t167 = (v7327 ^ v7305)
  t168 = (v7334 * v7296)
  t169 = (v7341 ^ v7006)
  t170 = (v7345 - v6462)
  t171 = (v7384 + v7376)
  t172 = (v7027 + v4826)
  t173 = (v7410 + v7402)
  t174 = -(v7495)
  t175 = (v7517 - v7509)
  t176 = -(v7509)
  t177 = (v7616 - v7509)
  t178 = (v7726 - v7271)
  t179 = concat(extract<63:8>(v7705), 0x74)
  t180 = concat(extract<63:8>(v7705), 0x75)
  t181 = zext<?>(v7841)
  t182 = zext<?>(v7844)
  t183 = zext<?>(v7852)
  t184 = zext<?>(v7861)
  t185 = zext<?>(v7866)
  t186 = zext<?>(v7874)
  t187 = zext<?>(v7883)
  t188 = zext<?>(v7886)
  t189 = zext<?>(v7897)
  t190 = (v7905 >> 0x1f)
  t191 = (v7914 >> 0x1e)
  t192 = zext<?>(v7923)
  t193 = concat(0x0, ((v7940 == 1) ? 0x1 : 0x0))
  t194 = concat(0x0, (((~(v7957) & ~(v7961)) == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v7980)
  t196 = zext<?>(v7991)
  t197 = zext<?>(v7996)
  t198 = zext<?>(v8005)
  t199 = (v8006 << 0x1f)
  t200 = (v7898 | v8016)
  t201 = zext<?>(v8030)
  t202 = zext<?>(v8038)
  t203 = (v8046 >> 0x3e)
  t204 = concat(extract<63:8>(v7981), ((v8060 == 1) ? 0x1 : 0x0))
  t205 = concat(0x0, (((v7940 == 1) ? 0x1 : 0x0) & ((v8060 == 1) ? 0x1 : 0x0)))
  t206 = concat(0x6695e2, ((v8073 == 1) ? 0x1 : 0x0))
  t207 = concat(0x6695e2, (((v8073 == 1) ? 0x1 : 0x0) | (((v7940 == 1) ? 0x1 : 0x0) & ((v8060 == 1) ? 0x1 : 0x0))))
  t208 = concat(0x0, (((~(v8090) & ~(v8094)) == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v8115)
  t210 = zext<?>(v8123)
  t211 = concat(0x8c0626d6462be5, ((v8137 == 1) ? 0x1 : 0x0))
  t212 = concat(0x6695e2, ((((v8073 == 1) ? 0x1 : 0x0) | (((v7940 == 1) ? 0x1 : 0x0) & ((v8060 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8048)))
  t213 = concat(0x0, ((((~(v7957) & ~(v7961)) == 1) ? 0x1 : 0x0) & ((v8137 == 1) ? 0x1 : 0x0)))
  t214 = concat(0x0, (((((~(v7957) & ~(v7961)) == 1) ? 0x1 : 0x0) & ((v8137 == 1) ? 0x1 : 0x0)) | (((~(v8090) & ~(v8094)) == 1) ? 0x1 : 0x0)))
  t215 = concat(0x6695e2, (((((v8073 == 1) ? 0x1 : 0x0) | (((v7940 == 1) ? 0x1 : 0x0) & ((v8060 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8048)) - ((((((~(v7957) & ~(v7961)) == 1) ? 0x1 : 0x0) & ((v8137 == 1) ? 0x1 : 0x0)) | (((~(v8090) & ~(v8094)) == 1) ? 0x1 : 0x0)) + zext<?>(v8163))))
  t216 = zext<?>(v8174)
  t217 = (v8175 << 0x3e)
  t218 = (v8023 & v8184)
  t219 = (v8186 | v8177)
  t220 = (v8193 - v8200)
  t221 = (v8221 - v7835)
  t222 = (v7728 - v7835)
  t223 = (v7835 + v8200)
  t224 = (v8461 - v8454)
  t225 = (v8471 + v8463)
  t226 = (v8495 - v8491)
  t227 = (v8513 + v8511)
  t228 = (v8473 - v8491)
  t229 = (v8491 + v8454)
  t230 = (v8561 + v8553)
  t231 = zext<?>(v8625)
  t232 = zext<?>(v8633)
  t233 = zext<?>(v8638)
  t234 = zext<?>(v8658)
  t235 = zext<?>(v8666)
  t236 = (v8623 >> 0x1d)
  t237 = zext<?>(v8703)
  t238 = zext<?>(v8706)
  t239 = concat(0x0, (((~(v8723) & ~(v8727)) == 1) ? 0x1 : 0x0))
  t240 = concat(0x0, (((~(v8740) & ~(v8744)) == 1) ? 0x1 : 0x0))
  t241 = zext<?>(v8748)
  t242 = zext<?>(v8759)
  t243 = zext<?>(v8767)
  t244 = zext<?>(v8776)
  t245 = zext<?>(v8785)
  t246 = (v8777 << 0x1d)
  t247 = (v8667 | v8793)
  t248 = (v8816 >> 0x3a)
  t249 = concat(0x0, extract<7:0>(v8818))
  t250 = concat(0x0, (((~(v8836) & ~(v8840)) == 1) ? 0x1 : 0x0))
  t251 = zext<?>(v8844)
  t252 = concat(extract<63:8>(v8845), ((v8858 == 1) ? 0x1 : 0x0))
  t253 = concat(0x0, ((((~(v8723) & ~(v8727)) == 1) ? 0x1 : 0x0) & ((v8858 == 1) ? 0x1 : 0x0)))
  t254 = concat(0x0, (((((~(v8723) & ~(v8727)) == 1) ? 0x1 : 0x0) & ((v8858 == 1) ? 0x1 : 0x0)) | (((~(v8836) & ~(v8840)) == 1) ? 0x1 : 0x0)))
  t255 = concat(extract<63:8>(v8845), (((~(v8878) & ~(v8882)) == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v8886)
  t257 = zext<?>(v8895)
  t258 = concat(extract<63:8>(v8760), ((v8909 == 1) ? 0x1 : 0x0))
  t259 = concat(0x0, (extract<7:0>(v8818) + (((((~(v8723) & ~(v8727)) == 1) ? 0x1 : 0x0) & ((v8858 == 1) ? 0x1 : 0x0)) | (((~(v8836) & ~(v8840)) == 1) ? 0x1 : 0x0))))
  t260 = concat(0x0, ((((~(v8740) & ~(v8744)) == 1) ? 0x1 : 0x0) & ((v8909 == 1) ? 0x1 : 0x0)))
  t261 = concat(0x0, (((((~(v8740) & ~(v8744)) == 1) ? 0x1 : 0x0) & ((v8909 == 1) ? 0x1 : 0x0)) | (((~(v8878) & ~(v8882)) == 1) ? 0x1 : 0x0)))
  t262 = concat(0x0, ((((((~(v8740) & ~(v8744)) == 1) ? 0x1 : 0x0) & ((v8909 == 1) ? 0x1 : 0x0)) | (((~(v8878) & ~(v8882)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8818)))
  t263 = concat(0x0, ((extract<7:0>(v8818) + (((((~(v8723) & ~(v8727)) == 1) ? 0x1 : 0x0) & ((v8858 == 1) ? 0x1 : 0x0)) | (((~(v8836) & ~(v8840)) == 1) ? 0x1 : 0x0))) - ((((((~(v8740) & ~(v8744)) == 1) ? 0x1 : 0x0) & ((v8909 == 1) ? 0x1 : 0x0)) | (((~(v8878) & ~(v8882)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8818))))
  t264 = (v8800 & v8959)
  t265 = zext<?>(v8969)
  t266 = (v8970 << 0x3a)
  t267 = (v8961 | v8972)
  t268 = (v8988 | v8990)
  t269 = (v8619 + v8990)
  t270 = (v8999 - v8992)
  t271 = (v9011 - v8979)
  t272 = (v9027 & v9029)
  t273 = (v9001 & v9029)
  t274 = (v8990 >> 0x29)
  t275 = zext<?>(v9061)
  t276 = zext<?>(v9077)
  t277 = (v9003 & v9029)
  t278 = zext<?>(v9101)
  t279 = (v9102 << 0x29)
  t280 = (v8979 + v9023)
  t281 = (v9086 - v9119)
  t282 = (v9127 + v9110)
  t283 = (v9013 - v9147)
  t284 = (v9366 - v9119)
  t285 = (v9621 * v9623)
  t286 = (v9643 - v9641)
  t287 = (v9659 * v9661)
  t288 = (v9757 - v9641)
  t289 = (v9780 - v9776)
  t290 = (v9759 - v9776)
  t291 = (v9776 + v9641)
  t292 = (v9849 * v9851)
  t293 = (v9657 + v9641)
  t294 = zext<?>(v9919)
  t295 = concat(extract<63:8>(v9920), (((v7265 == 1) ? 0x1 : 0x0) & ((v7077 == 1) ? 0x1 : 0x0)))
  t296 = concat(extract<63:8>(v9920), 0x0)
  t297 = (v9991 - v9989)
  t298 = concat(extract<63:8>(v10154), 0x1)
  t299 = (v10233 * v9989)
  t300 = -(v9989)
  t301 = (v10273 + v7271)
  t302 = (v10336 * v10338)
  t303 = (v10344 * v10338)
  t304 = (v10350 + v10346)
  t305 = (v10372 + v10364)
  t306 = (v10394 + v10386)
  t307 = (v10416 + v10408)
  t308 = (v10438 + v10430)
  t309 = (v10340 + v3169)
  t310 = (v10492 + v10010)
  t311 = (v10508 + v10500)
  t312 = extract<63:56>(v2048)
  t313 = extract<55:48>(v2048)
  t314 = extract<47:40>(v2048)
  t315 = extract<39:32>(v2048)
  t316 = extract<31:24>(v2048)
  t317 = extract<23:16>(v2048)
  t318 = extract<15:8>(v2048)
  t319 = extract<63:56>(v2050)
  t320 = extract<55:48>(v2050)
  t321 = extract<47:40>(v2050)
  t322 = extract<39:32>(v2050)
  t323 = extract<31:24>(v2050)
  t324 = extract<23:16>(v2050)
  t325 = extract<15:8>(v2050)
  t326 = extract<63:56>(v2054)
  t327 = extract<55:48>(v2054)
  t328 = extract<47:40>(v2054)
  t329 = extract<39:32>(v2054)
  t330 = extract<31:24>(v2054)
  t331 = extract<23:16>(v2054)
  t332 = extract<15:8>(v2054)
  t333 = extract<63:56>(v2058)
  t334 = extract<55:48>(v2058)
  t335 = extract<47:40>(v2058)
  t336 = extract<39:32>(v2058)
  t337 = extract<31:24>(v2058)
  t338 = extract<23:16>(v2058)
  t339 = extract<15:8>(v2058)
  t340 = extract<63:56>(v2056)
  t341 = extract<55:48>(v2056)
  t342 = extract<47:40>(v2056)
  t343 = extract<39:32>(v2056)
  t344 = extract<31:24>(v2056)
  t345 = extract<23:16>(v2056)
  t346 = extract<15:8>(v2056)
  t347 = extract<63:56>(v2051)
  t348 = extract<55:48>(v2051)
  t349 = extract<47:40>(v2051)
  t350 = extract<39:32>(v2051)
  t351 = extract<31:24>(v2051)
  t352 = extract<23:16>(v2051)
  t353 = extract<15:8>(v2051)
  t354 = extract<63:56>(v2053)
  t355 = extract<55:48>(v2053)
  t356 = extract<47:40>(v2053)
  t357 = extract<39:32>(v2053)
  t358 = extract<31:24>(v2053)
  t359 = extract<23:16>(v2053)
  t360 = extract<15:8>(v2053)
  t361 = extract<63:56>(v2055)
  t362 = extract<55:48>(v2055)
  t363 = extract<47:40>(v2055)
  t364 = extract<39:32>(v2055)
  t365 = extract<31:24>(v2055)
  t366 = extract<23:16>(v2055)
  t367 = extract<15:8>(v2055)
  t368 = extract<63:56>(v2057)
  t369 = extract<55:48>(v2057)
  t370 = extract<47:40>(v2057)
  t371 = extract<39:32>(v2057)
  t372 = extract<31:24>(v2057)
  t373 = extract<23:16>(v2057)
  t374 = extract<15:8>(v2057)
  t375 = extract<63:56>(v2403)
  t376 = extract<55:48>(v2403)
  t377 = extract<47:40>(v2403)
  t378 = extract<39:32>(v2403)
  t379 = extract<31:24>(v2403)
  t380 = extract<23:16>(v2403)
  t381 = extract<15:8>(v2403)
  t382 = extract<63:56>(v2059)
  t383 = extract<55:48>(v2059)
  t384 = extract<47:40>(v2059)
  t385 = extract<39:32>(v2059)
  t386 = extract<31:24>(v2059)
  t387 = extract<23:16>(v2059)
  t388 = extract<15:8>(v2059)
  t389 = extract<63:56>(v2049)
  t390 = extract<55:48>(v2049)
  t391 = extract<47:40>(v2049)
  t392 = extract<39:32>(v2049)
  t393 = extract<31:24>(v2049)
  t394 = extract<23:16>(v2049)
  t395 = extract<15:8>(v2049)
  t396 = extract<31:0>((0x30 + v2903))
  t397 = (v2907 & 0x1fffffff)
  t398 = extract<63:56>(v2903)
  t399 = extract<55:48>(v2903)
  t400 = extract<47:40>(v2903)
  t401 = extract<39:32>(v2903)
  t402 = extract<31:24>(v2903)
  t403 = extract<23:16>(v2903)
  t404 = extract<15:8>(v2903)
  t405 = (v2912 - 0x30)
  t406 = (extract<31:0>(v2935) + extract<31:0>(v2957))
  t407 = (v2959 & 0x1fffffff)
  t408 = ((((v2951 == 1) ? 0x1 : 0x0) & ((v2998 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2986))
  t409 = zext<?>(v3017)
  t410 = extract<63:56>(v3404)
  t411 = extract<55:48>(v3404)
  t412 = extract<47:40>(v3404)
  t413 = extract<39:32>(v3404)
  t414 = extract<31:24>(v3404)
  t415 = extract<23:16>(v3404)
  t416 = extract<15:8>(v3404)
  t417 = extract<63:56>(v3659)
  t418 = extract<55:48>(v3659)
  t419 = extract<47:40>(v3659)
  t420 = extract<39:32>(v3659)
  t421 = extract<31:24>(v3659)
  t422 = extract<23:16>(v3659)
  t423 = extract<15:8>(v3659)
  t424 = extract<63:56>(v3678)
  t425 = extract<55:48>(v3678)
  t426 = extract<47:40>(v3678)
  t427 = extract<39:32>(v3678)
  t428 = extract<31:24>(v3678)
  t429 = extract<23:16>(v3678)
  t430 = extract<15:8>(v3678)
  t431 = extract<63:56>(v3697)
  t432 = extract<55:48>(v3697)
  t433 = extract<47:40>(v3697)
  t434 = extract<39:32>(v3697)
  t435 = extract<31:24>(v3697)
  t436 = extract<23:16>(v3697)
  t437 = extract<15:8>(v3697)
  t438 = extract<63:56>(v3716)
  t439 = extract<55:48>(v3716)
  t440 = extract<47:40>(v3716)
  t441 = extract<39:32>(v3716)
  t442 = extract<31:24>(v3716)
  t443 = extract<23:16>(v3716)
  t444 = extract<15:8>(v3716)
  t445 = extract<63:56>(v3750)
  t446 = extract<55:48>(v3750)
  t447 = extract<47:40>(v3750)
  t448 = extract<39:32>(v3750)
  t449 = extract<31:24>(v3750)
  t450 = extract<23:16>(v3750)
  t451 = extract<15:8>(v3750)
  t452 = extract<63:56>(v4839)
  t453 = extract<55:48>(v4839)
  t454 = extract<47:40>(v4839)
  t455 = extract<39:32>(v4839)
  t456 = extract<31:24>(v4839)
  t457 = extract<23:16>(v4839)
  t458 = extract<15:8>(v4839)
  t459 = extract<63:56>(v4852)
  t460 = extract<55:48>(v4852)
  t461 = extract<47:40>(v4852)
  t462 = extract<39:32>(v4852)
  t463 = extract<31:24>(v4852)
  t464 = extract<23:16>(v4852)
  t465 = extract<15:8>(v4852)
  t466 = extract<63:56>(v4865)
  t467 = extract<55:48>(v4865)
  t468 = extract<47:40>(v4865)
  t469 = extract<39:32>(v4865)
  t470 = extract<31:24>(v4865)
  t471 = extract<23:16>(v4865)
  t472 = extract<15:8>(v4865)
  t473 = extract<63:56>(v4878)
  t474 = extract<55:48>(v4878)
  t475 = extract<47:40>(v4878)
  t476 = extract<39:32>(v4878)
  t477 = extract<31:24>(v4878)
  t478 = extract<23:16>(v4878)
  t479 = extract<15:8>(v4878)
  t480 = extract<63:56>(v4891)
  t481 = extract<55:48>(v4891)
  t482 = extract<47:40>(v4891)
  t483 = extract<39:32>(v4891)
  t484 = extract<31:24>(v4891)
  t485 = extract<23:16>(v4891)
  t486 = extract<15:8>(v4891)
  t487 = extract<63:56>(v4904)
  t488 = extract<55:48>(v4904)
  t489 = extract<47:40>(v4904)
  t490 = extract<39:32>(v4904)
  t491 = extract<31:24>(v4904)
  t492 = extract<23:16>(v4904)
  t493 = extract<15:8>(v4904)
  t494 = extract<63:56>(v4917)
  t495 = extract<55:48>(v4917)
  t496 = extract<47:40>(v4917)
  t497 = extract<39:32>(v4917)
  t498 = extract<31:24>(v4917)
  t499 = extract<23:16>(v4917)
  t500 = extract<15:8>(v4917)
  t501 = extract<63:56>(v4930)
  t502 = extract<55:48>(v4930)
  t503 = extract<47:40>(v4930)
  t504 = extract<39:32>(v4930)
  t505 = extract<31:24>(v4930)
  t506 = extract<23:16>(v4930)
  t507 = extract<15:8>(v4930)
  t508 = extract<63:56>(v4982)
  t509 = extract<55:48>(v4982)
  t510 = extract<47:40>(v4982)
  t511 = extract<39:32>(v4982)
  t512 = extract<31:24>(v4982)
  t513 = extract<23:16>(v4982)
  t514 = extract<15:8>(v4982)
  t515 = (v5882 - v5889)
  t516 = (extract<31:0>(v5956) & extract<31:0>(v5793))
  t517 = extract<63:56>(v5999)
  t518 = extract<55:48>(v5999)
  t519 = extract<47:40>(v5999)
  t520 = extract<39:32>(v5999)
  t521 = extract<31:24>(v5998)
  t522 = extract<23:16>(v5998)
  t523 = extract<15:8>(v5998)
  t524 = extract<63:56>(v6462)
  t525 = extract<55:48>(v6462)
  t526 = extract<47:40>(v6462)
  t527 = extract<39:32>(v6462)
  t528 = extract<31:24>(v6462)
  t529 = extract<23:16>(v6462)
  t530 = extract<15:8>(v6462)
  t531 = (v7062 - v7069)
  t532 = (v7138 - v7145)
  t533 = extract<31:0>(v7079)
  t534 = (v7243 - v7250)
  t535 = extract<31:0>(v7284)
  t536 = extract<63:56>(v7446)
  t537 = extract<55:48>(v7446)
  t538 = extract<47:40>(v7446)
  t539 = extract<39:32>(v7446)
  t540 = extract<31:24>(v7446)
  t541 = extract<23:16>(v7446)
  t542 = extract<15:8>(v7446)
  t543 = extract<63:56>(v7705)
  t544 = extract<55:48>(v7705)
  t545 = extract<47:40>(v7705)
  t546 = extract<39:32>(v7705)
  t547 = extract<31:24>(v7705)
  t548 = extract<23:16>(v7705)
  t549 = extract<15:8>(v7705)
  t550 = extract<31:0>(v7724)
  t551 = (v7841 & 0x1776ae29)
  t552 = (v7844 + v7844)
  t553 = extract<31:0>((v7724 + v7839))
  t554 = (v7861 & 0x7fffffff)
  t555 = -(v7852)
  t556 = extract<31:0>((v7724 + v7875))
  t557 = (v7883 + 0x1776ae29)
  t558 = (v7886 & 0x7fffffff)
  t559 = (extract<31:0>(v7916) & 0x4d2bc4d0)
  t560 = (v7866 - 0x1776ae29)
  t561 = (v7897 - v7866)
  t562 = extract<63:56>(v7724)
  t563 = extract<55:48>(v7724)
  t564 = extract<47:40>(v7724)
  t565 = extract<39:32>(v7724)
  t566 = extract<31:24>(v7724)
  t567 = extract<23:16>(v7724)
  t568 = extract<15:8>(v7724)
  t569 = (extract<31:0>(v7907) + extract<31:0>(v7946))
  t570 = extract<31:0>((v7981 + v7989))
  t571 = (v7991 - v7923)
  t572 = (v7996 - extract<31:0>(v7963))
  t573 = (v7991 & 0x7fffffff)
  t574 = (v8005 & 0x7fffffff)
  t575 = (v7980 & 0x7fffffff)
  t576 = (v8030 - 0x6695e268)
  t577 = (v8038 - v8030)
  t578 = (v7923 | extract<31:0>(v7963))
  t579 = -(v8115)
  t580 = (v8123 & 0x7fffffff)
  t581 = (((((v8073 == 1) ? 0x1 : 0x0) | (((v7940 == 1) ? 0x1 : 0x0) & ((v8060 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8048)) - ((((((~(v7957) & ~(v7961)) == 1) ? 0x1 : 0x0) & ((v8137 == 1) ? 0x1 : 0x0)) | (((~(v8090) & ~(v8094)) == 1) ? 0x1 : 0x0)) + zext<?>(v8163)))
  t582 = zext<?>(v8173)
  t583 = extract<63:56>(v8202)
  t584 = extract<55:48>(v8202)
  t585 = extract<47:40>(v8202)
  t586 = extract<39:32>(v8202)
  t587 = extract<31:24>(v8202)
  t588 = extract<23:16>(v8202)
  t589 = extract<15:8>(v8202)
  t590 = extract<63:56>(v8275)
  t591 = extract<55:48>(v8275)
  t592 = extract<47:40>(v8275)
  t593 = extract<39:32>(v8275)
  t594 = extract<31:24>(v8275)
  t595 = extract<23:16>(v8275)
  t596 = extract<15:8>(v8275)
  t597 = extract<63:56>(v8575)
  t598 = extract<55:48>(v8575)
  t599 = extract<47:40>(v8575)
  t600 = extract<39:32>(v8575)
  t601 = extract<31:24>(v8575)
  t602 = extract<23:16>(v8575)
  t603 = extract<15:8>(v8575)
  t604 = (0x2779 | extract<31:0>(v8623))
  t605 = extract<31:0>((v8619 + v8623))
  t606 = (v8633 - v8625)
  t607 = (v8633 & 0x1fffffff)
  t608 = (v8638 & 0x1fffffff)
  t609 = extract<31:0>(v8678)
  t610 = (0x2779 - v8658)
  t611 = (v8666 - v8658)
  t612 = (v8703 + extract<31:0>(v8729))
  t613 = (v8748 & 0x1fffffff)
  t614 = (v8748 - v8706)
  t615 = (v8767 - extract<31:0>(v8746))
  t616 = (0x1fffffff & v8776)
  t617 = -(v8759)
  t618 = (extract<31:0>(v8678) + extract<31:0>(v8729))
  t619 = (v8844 & 0x1fffffff)
  t620 = (v8785 - v8759)
  t621 = (v8706 + extract<31:0>(v8746))
  t622 = -(v8886)
  t623 = (v8895 & 0x1fffffff)
  t624 = ((extract<7:0>(v8818) + (((((~(v8723) & ~(v8727)) == 1) ? 0x1 : 0x0) & ((v8858 == 1) ? 0x1 : 0x0)) | (((~(v8836) & ~(v8840)) == 1) ? 0x1 : 0x0))) - ((((((~(v8740) & ~(v8744)) == 1) ? 0x1 : 0x0) & ((v8909 == 1) ? 0x1 : 0x0)) | (((~(v8878) & ~(v8882)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8818)))
  t625 = zext<?>(v8968)
  t626 = extract<31:0>(v9052)
  t627 = (v9038 - v9031)
  t628 = (extract<31:0>(v9052) + zext<?>(v9071))
  t629 = (v9038 - v9086)
  t630 = (v9077 - (v9061 + zext<?>(v9095)))
  t631 = extract<63:56>(v9830)
  t632 = extract<55:48>(v9830)
  t633 = extract<47:40>(v9830)
  t634 = extract<39:32>(v9830)
  t635 = extract<31:24>(v9830)
  t636 = extract<23:16>(v9830)
  t637 = extract<15:8>(v9830)
  t638 = extract<63:56>(v10010)
  t639 = extract<55:48>(v10010)
  t640 = extract<47:40>(v10010)
  t641 = extract<39:32>(v10010)
  t642 = extract<31:24>(v10010)
  t643 = extract<23:16>(v10010)
  t644 = extract<15:8>(v10010)
  t645 = extract<63:56>(v10023)
  t646 = extract<55:48>(v10023)
  t647 = extract<47:40>(v10023)
  t648 = extract<39:32>(v10023)
  t649 = extract<31:24>(v10023)
  t650 = extract<23:16>(v10023)
  t651 = extract<15:8>(v10023)
  t652 = extract<63:56>(v10036)
  t653 = extract<55:48>(v10036)
  t654 = extract<47:40>(v10036)
  t655 = extract<39:32>(v10036)
  t656 = extract<31:24>(v10036)
  t657 = extract<23:16>(v10036)
  t658 = extract<15:8>(v10036)
  t659 = extract<63:56>(v10062)
  t660 = extract<55:48>(v10062)
  t661 = extract<47:40>(v10062)
  t662 = extract<39:32>(v10062)
  t663 = extract<31:24>(v10062)
  t664 = extract<23:16>(v10062)
  t665 = extract<15:8>(v10062)
  t666 = extract<63:56>(v9472)
  t667 = extract<55:48>(v9472)
  t668 = extract<47:40>(v9472)
  t669 = extract<39:32>(v9472)
  t670 = extract<31:24>(v9472)
  t671 = extract<23:16>(v9472)
  t672 = extract<15:8>(v9472)
  t673 = extract<63:56>(v9633)
  t674 = extract<55:48>(v9633)
  t675 = extract<47:40>(v9633)
  t676 = extract<39:32>(v9633)
  t677 = extract<31:24>(v9633)
  t678 = extract<23:16>(v9633)
  t679 = extract<15:8>(v9633)
  t680 = extract<63:56>(v9877)
  t681 = extract<55:48>(v9877)
  t682 = extract<47:40>(v9877)
  t683 = extract<39:32>(v9877)
  t684 = extract<31:24>(v9877)
  t685 = extract<23:16>(v9877)
  t686 = extract<15:8>(v9877)
  t687 = extract<63:56>(v9671)
  t688 = extract<55:48>(v9671)
  t689 = extract<47:40>(v9671)
  t690 = extract<39:32>(v9671)
  t691 = extract<31:24>(v9671)
  t692 = extract<23:16>(v9671)
  t693 = extract<15:8>(v9671)
  t694 = extract<63:56>(v10154)
  t695 = extract<55:48>(v10154)
  t696 = extract<47:40>(v10154)
  t697 = extract<39:32>(v10154)
  t698 = extract<31:24>(v10154)
  t699 = extract<23:16>(v10154)
  t700 = extract<15:8>(v10154)
  t701 = extract<63:56>(v9861)
  t702 = extract<55:48>(v9861)
  t703 = extract<47:40>(v9861)
  t704 = extract<39:32>(v9861)
  t705 = extract<31:24>(v9861)
  t706 = extract<23:16>(v9861)
  t707 = extract<15:8>(v9861)
  t708 = extract<63:56>(v10317)
  t709 = extract<55:48>(v10317)
  t710 = extract<47:40>(v10317)
  t711 = extract<39:32>(v10317)
  t712 = extract<31:24>(v10317)
  t713 = extract<23:16>(v10317)
  t714 = extract<15:8>(v10317)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401dd6a2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141fd838c: mov rbp, rsp
    rbp = v2770;

    // 0x141fd8396: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x141fd839e: mov rsi, r12
    rsi = v2673;

    // 0x141fd83e9: mov r9, rdx
    r9 = v2855;

    // 0x141fd83fe: mov r14, rdx
    r14 = v2876;

    // 0x141fd8410: mov r12, rcx
    r12 = v2792;

    // 0x141fd8416: mov r15, rdx
    r15 = v2899;

    // 0x141fd8419: mov rdx, qword ptr [rsi + 0x150]
    rdx = v2403;

    // 0x141fd8420: mov rdi, rsi
    rdi = v2794;

    // 0x141fd8423: lea eax, [rdx + 0x30]
    rax = t1;

    // 0x141fd842b: and eax, ecx
    rax = t2;

    // 0x141fd842d: mov rcx, rdx
    rcx = v2903;

    // 0x141fd8430: mov r8, rdx
    r8 = v2903;

    // 0x141fd843a: shr rcx, 0x1d
    rcx = t3;

    // 0x141fd8443: setb dl
    rdx = t4;

    // 0x141fd8446: add ecx, edx
    rcx = t5;

    // 0x141fd8448: mov rsi, rcx
    rsi = v2960;

    // 0x141fd844b: shl rsi, 0x1d
    rsi = t6;

    // 0x141fd844f: or rax, rsi
    rax = t7;

    // 0x141fd8452: mov rsi, r8
    rsi = v2922;

    // 0x141fd8455: shr rsi, 0x3a
    rsi = t8;

    // 0x141fd845f: sete cl
    rcx = t9;

    // 0x141fd8462: and dl, cl
    rdx = t10;

    // 0x141fd8464: add dl, sil
    rdx = t11;

    // 0x141fd8467: movzx ecx, dl
    rcx = t12;

    // 0x141fd846a: shl rcx, 0x3a
    rcx = t13;

    // 0x141fd8478: and rax, rdx
    rax = t14;

    // 0x141fd8482: sub rax, r13
    rax = t15;

    // 0x141fd8485: add rax, rcx
    rax = t16;

    // 0x141fd84a1: mov rcx, rsi
    rcx = v3055;

    // 0x141fd84ae: mov rdx, rsi
    rdx = v3055;

    // 0x141fd84c5: sub r10, rax
    r10 = v3132;

    // 0x141fd84cc: add r10, rax
    r10 = v3068;

    // 0x141fd84dc: mov rax, qword ptr [rdi + 0xc0]
    rax = v2390;

    // 0x141fd8518: sub rcx, rdx
    rcx = v3232;

    // 0x141fd852c: add r8, rdx
    r8 = v3219;

    // 0x141fd8549: lea rcx, [r10 + rbp]
    rcx = v2782;

    // 0x141fd8580: lea rdx, [r8 + rbp]
    rdx = v2782;

    // 0x141fd859a: mov r8, qword ptr [rdi + 0x158]
    r8 = v2059;

    // 0x141fd85b5: imul rdx, r8
    rdx = t17;

    // 0x141fd85b9: sub rdx, r13
    rdx = t18;

    // 0x141fd85bc: add r11, rdx
    r11 = t19;

    // 0x141fd85c3: mov rdi, r9
    rdi = v2857;

    // 0x141fd8697: add rsi, rdx
    rsi = t20;

    // 0x141fd869e: add r8, rdx
    r8 = t21;

    // 0x141fd86a5: add r11, rdx
    r11 = t22;

    // 0x141fd86ac: add r9, rdx
    r9 = t23;

    // 0x141fd86be: add rbx, rdx
    rbx = t24;

    // 0x141fd8700: mov r9, rdx
    r9 = v3810;

    // 0x141fd8734: sub rcx, rdx
    rcx = v3860;

    // 0x141fd8754: sub rcx, rdx
    rcx = v3895;

    // 0x141fd8757: add rdx, r13
    rdx = v3037;

    // 0x141fd875e: add rdx, rsi
    rdx = v3911;

    // 0x141fd8768: sub rcx, rsi
    rcx = v3903;

    // 0x141fd877c: mov rbx, qword ptr [rbp - 0x110]
    rbx = v2905;

    // 0x141fd8783: mov rdx, qword ptr [rbx + 0xa8]
    rdx = v2315;

    // 0x141fd878a: mov rcx, rdx
    rcx = v3973;

    // 0x141fd878d: mov r8, rdx
    r8 = v3973;

    // 0x141fd87c8: sub rdx, rsi
    rdx = v4023;

    // 0x141fd87e8: sub rdx, rsi
    rdx = v4073;

    // 0x141fd87eb: lea rax, [rsi + r13]
    rax = v3037;

    // 0x141fd87f7: add rax, rcx
    rax = v4089;

    // 0x141fd87fe: sub rdx, rcx
    rdx = v4081;

    // 0x141fd882c: mov rsi, rcx
    rsi = v4165;

    // 0x141fd884f: mov rax, rcx
    rax = v4190;

    // 0x141fd8855: mov r13, r9
    r13 = v3818;

    // 0x141fd8882: mov r9, rsi
    r9 = v4263;

    // 0x141fd88b3: add rsi, rax
    rsi = v4275;

    // 0x141fd88f5: sub rdx, rcx
    rdx = v4380;

    // 0x141fd8908: add rsi, rcx
    rsi = v4410;

    // 0x141fd890b: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2857;

    // 0x141fd8913: add rsi, rax
    rsi = v4418;

    // 0x141fd891d: mov rax, qword ptr [rbx + 0xf0]
    rax = v2406;

    // 0x141fd8924: mov rsi, rax
    rsi = v4451;

    // 0x141fd8927: mov r8, rax
    r8 = v4451;

    // 0x141fd893f: mov rax, rsi
    rax = v4468;

    // 0x141fd8945: mov rcx, rax
    rcx = v4479;

    // 0x141fd8950: mov rax, qword ptr [rbp - 0x20]
    rax = v3659;

    // 0x141fd895c: mov rax, qword ptr [rbp - 0x18]
    rax = v3678;

    // 0x141fd8968: mov rax, qword ptr [rbp - 0x28]
    rax = v3697;

    // 0x141fd8974: mov rax, qword ptr [rbp - 0x40]
    rax = v3716;

    // 0x141fd8980: mov rax, qword ptr [rbp - 0x38]
    rax = v3750;

    // 0x141fd899f: mov rax, qword ptr [rbp - 0x10]
    rax = v3952;

    // 0x141fd89ab: mov rax, qword ptr [rbp - 0x30]
    rax = v4135;

    // 0x141fd89dc: mov rdi, rax
    rdi = v4673;

    // 0x141fd89df: add rdi, rcx
    rdi = v4484;

    // 0x141fd8a16: mov rcx, rdi
    rcx = v4680;

    // 0x141fd8a23: mov r8, rdi
    r8 = v4680;

    // 0x141fd8a39: mov rax, qword ptr [rbp - 0x110]
    rax = v2905;

    // 0x141fd8a40: mov r13, qword ptr [rax]
    r13 = v2710;

    // 0x141fd8a4a: mov r13, qword ptr [rax + 8]
    r13 = v2048;

    // 0x141fd8a55: mov r13, qword ptr [rax + 0x30]
    r13 = v2050;

    // 0x141fd8a60: mov r13, qword ptr [rax + 0x50]
    r13 = v2054;

    // 0x141fd8a6b: mov r13, qword ptr [rax + 0x88]
    r13 = v2058;

    // 0x141fd8a76: mov r13, qword ptr [rax + 0xe8]
    r13 = v2051;

    // 0x141fd8a84: mov r13, qword ptr [rax + 0xf8]
    r13 = v2053;

    // 0x141fd8a92: mov r13, qword ptr [rax + 0x100]
    r13 = v2055;

    // 0x141fd8aa0: mov r13, qword ptr [rax + 0x120]
    r13 = v2057;

    // 0x141fd8ad8: mov rax, qword ptr [rax + 0x170]
    rax = v2049;

    // 0x141fd8ae6: mov rax, qword ptr [rbp - 0xd8]
    rax = v3291;

    // 0x141fd8b15: mov r10, rdi
    r10 = v4680;

    // 0x141fd8b6e: mov rdx, rax
    rdx = v5208;

    // 0x141fd8b8b: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3169;

    // 0x141fd8b95: mov rdi, rdx
    rdi = v5215;

    // 0x141fd8ba2: mov r14, qword ptr [rbp - 0x50]
    r14 = v2901;

    // 0x141fd8bba: sub rdx, rax
    rdx = v5282;

    // 0x141fd8bda: sub rdx, rax
    rdx = v5317;

    // 0x141fd8bdd: add rax, rdi
    rax = v5246;

    // 0x141fd8be5: add rax, rsi
    rax = v5333;

    // 0x141fd8be8: sub rdx, rsi
    rdx = v5325;

    // 0x141fd8bfd: add rcx, rax
    rcx = v5345;

    // 0x141fd8c11: mov r15, qword ptr [rbp - 0x58]
    r15 = v4878;

    // 0x141fd8c15: mov rsi, r15
    rsi = v5396;

    // 0x141fd8c18: xor rsi, rax
    rsi = t25;

    // 0x141fd8c1b: imul rsi, rax
    rsi = t26;

    // 0x141fd8c1f: mov rcx, rsi
    rcx = v5407;

    // 0x141fd8c22: shr rcx, 0x3c
    rcx = t27;

    // 0x141fd8c26: mov rdx, rsi
    rdx = v5407;

    // 0x141fd8c29: shr rdx, 0x20
    rdx = t28;

    // 0x141fd8c2d: shr rdx, cl
    rdx = t29;

    // 0x141fd8c30: xor rdx, rsi
    rdx = t30;

    // 0x141fd8c3d: mov r8, r15
    r8 = v5396;

    // 0x141fd8c40: xor r8, rdi
    r8 = t31;

    // 0x141fd8c43: imul r8, rdi
    r8 = t32;

    // 0x141fd8c47: mov rcx, r8
    rcx = v5454;

    // 0x141fd8c4a: shr rcx, 0x3c
    rcx = t33;

    // 0x141fd8c4e: mov rsi, r8
    rsi = v5454;

    // 0x141fd8c51: shr rsi, 0x20
    rsi = t34;

    // 0x141fd8c55: shr rsi, cl
    rsi = t35;

    // 0x141fd8c58: imul rdx, rax
    rdx = t36;

    // 0x141fd8c5c: xor rsi, r8
    rsi = t37;

    // 0x141fd8c5f: imul rsi, rdi
    rsi = t38;

    // 0x141fd8c63: xor rsi, rdx
    rsi = t39;

    // 0x141fd8c70: mov r8, r15
    r8 = v5396;

    // 0x141fd8c73: xor r8, rdi
    r8 = t40;

    // 0x141fd8c76: imul r8, rdi
    r8 = t41;

    // 0x141fd8c7a: mov rcx, r8
    rcx = v5516;

    // 0x141fd8c7d: shr rcx, 0x3c
    rcx = t42;

    // 0x141fd8c81: mov r9, r8
    r9 = v5516;

    // 0x141fd8c84: shr r9, 0x20
    r9 = t43;

    // 0x141fd8c88: shr r9, cl
    r9 = t44;

    // 0x141fd8c95: add rax, rsi
    rax = t45;

    // 0x141fd8c98: xor r9, r8
    r9 = t46;

    // 0x141fd8c9b: imul r9, rdi
    r9 = t47;

    // 0x141fd8c9f: xor r9, rdx
    r9 = t48;

    // 0x141fd8cac: xor rdi, r9
    rdi = t49;

    // 0x141fd8cb9: mov r8, r15
    r8 = v5396;

    // 0x141fd8cbc: xor r8, rsi
    r8 = t50;

    // 0x141fd8cbf: imul r8, rsi
    r8 = t51;

    // 0x141fd8cc3: mov rcx, r8
    rcx = v5593;

    // 0x141fd8cc6: shr rcx, 0x3c
    rcx = t52;

    // 0x141fd8cca: mov r9, r8
    r9 = v5593;

    // 0x141fd8ccd: shr r9, 0x20
    r9 = t53;

    // 0x141fd8cd1: shr r9, cl
    r9 = t54;

    // 0x141fd8cd4: xor r9, r8
    r9 = t55;

    // 0x141fd8cd7: imul r9, rsi
    r9 = t56;

    // 0x141fd8cdb: xor r9, rdx
    r9 = t57;

    // 0x141fd8ce8: xor rcx, r9
    rcx = t58;

    // 0x141fd8ced: or rcx, rdi
    rcx = t59;

    // 0x141fd8cf0: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3362;

    // 0x141fd8cf4: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3389;

    // 0x141fd8d1a: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3446;

    // 0x141fd8d26: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4500;

    // 0x141fd8d2f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4517;

    // 0x141fd8d38: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4534;

    // 0x141fd8d41: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4551;

    // 0x141fd8d4a: sete sil
    rsi = t60;

    // 0x141fd8d58: mov r8, r15
    r8 = v5396;

    // 0x141fd8d5b: xor r8, rdi
    r8 = t61;

    // 0x141fd8d5e: imul r8, rdi
    r8 = t62;

    // 0x141fd8d62: mov rcx, r8
    rcx = v5806;

    // 0x141fd8d65: shr rcx, 0x3c
    rcx = t63;

    // 0x141fd8d69: mov r9, r8
    r9 = v5806;

    // 0x141fd8d6c: shr r9, 0x20
    r9 = t64;

    // 0x141fd8d70: shr r9, cl
    r9 = t65;

    // 0x141fd8d73: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3735;

    // 0x141fd8d7f: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3780;

    // 0x141fd8d86: mov r10, qword ptr [rbp - 0x38]
    r10 = v4568;

    // 0x141fd8d8e: xor r9, r8
    r9 = t66;

    // 0x141fd8d91: imul r9, rdi
    r9 = t67;

    // 0x141fd8d95: xor r9, rdx
    r9 = t68;

    // 0x141fd8da7: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4583;

    // 0x141fd8db3: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4598;

    // 0x141fd8dbc: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3923;

    // 0x141fd8dc3: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4615;

    // 0x141fd8dcb: sete dl
    rdx = t69;

    // 0x141fd8dce: mov r9, rdx
    r9 = v5954;

    // 0x141fd8ddb: mov r8, r11
    r8 = v5952;

    // 0x141fd8de5: mov rcx, r8
    rcx = v5969;

    // 0x141fd8dec: mov rdx, r8
    rdx = v5969;

    // 0x141fd8df6: and r9d, esi
    r9 = t70;

    // 0x141fd8e11: mov rdi, r11
    rdi = v5952;

    // 0x141fd8e1b: mov rcx, rdi
    rcx = v6039;

    // 0x141fd8e22: mov r8, rdi
    r8 = v6039;

    // 0x141fd8e43: mov r10, rcx
    r10 = v6088;

    // 0x141fd8e57: mov rdi, r11
    rdi = v5952;

    // 0x141fd8e61: mov rcx, rdi
    rcx = v6119;

    // 0x141fd8e68: mov r8, rdi
    r8 = v6119;

    // 0x141fd8e89: mov rdi, rcx
    rdi = v6168;

    // 0x141fd8e93: imul rax, r9
    rax = t71;

    // 0x141fd8eb4: sub rsi, rax
    rsi = t72;

    // 0x141fd8ebb: mov rcx, r10
    rcx = v6095;

    // 0x141fd8ed2: mov r8, r11
    r8 = v5952;

    // 0x141fd8edc: mov rcx, r8
    rcx = v6272;

    // 0x141fd8ee3: mov r9, r8
    r9 = v6272;

    // 0x141fd8ef4: mov r8, r14
    r8 = v5267;

    // 0x141fd8f20: mov r10, rdi
    r10 = v6354;

    // 0x141fd8f31: mov r8, r11
    r8 = v5952;

    // 0x141fd8f3b: mov rcx, r8
    rcx = v6385;

    // 0x141fd8f42: mov r9, r8
    r9 = v6385;

    // 0x141fd8f56: add rsi, rax
    rsi = v6188;

    // 0x141fd8f59: sub r9, rsi
    r9 = t73;

    // 0x141fd8f66: add rax, r9
    rax = t74;

    // 0x141fd8f6d: add rax, rsi
    rax = v6432;

    // 0x141fd8f7a: mov rdi, r15
    rdi = v5396;

    // 0x141fd8f7d: xor rdi, rdx
    rdi = t75;

    // 0x141fd8f80: imul rdi, rdx
    rdi = t76;

    // 0x141fd8f84: mov rcx, rdi
    rcx = v6481;

    // 0x141fd8f87: shr rcx, 0x3c
    rcx = t77;

    // 0x141fd8f8b: mov rsi, rdi
    rsi = v6481;

    // 0x141fd8f8e: shr rsi, 0x20
    rsi = t78;

    // 0x141fd8f92: shr rsi, cl
    rsi = t79;

    // 0x141fd8f9f: mov r9, r15
    r9 = v5396;

    // 0x141fd8fa2: xor r9, r8
    r9 = t80;

    // 0x141fd8fa5: imul r9, r8
    r9 = t81;

    // 0x141fd8fa9: mov rcx, r9
    rcx = v6521;

    // 0x141fd8fac: shr rcx, 0x3c
    rcx = t82;

    // 0x141fd8fb0: mov r10, r9
    r10 = v6521;

    // 0x141fd8fb3: shr r10, 0x20
    r10 = t83;

    // 0x141fd8fb7: shr r10, cl
    r10 = t84;

    // 0x141fd8fba: xor rsi, rdi
    rsi = t85;

    // 0x141fd8fbd: imul rsi, rdx
    rsi = t86;

    // 0x141fd8fc1: xor r10, r9
    r10 = t87;

    // 0x141fd8fc4: imul r10, r8
    r10 = t88;

    // 0x141fd8fc8: xor r10, rsi
    r10 = t89;

    // 0x141fd8fd5: xor rdx, r10
    rdx = t90;

    // 0x141fd8fe2: mov r8, r15
    r8 = v5396;

    // 0x141fd8fe5: xor r8, rdi
    r8 = t91;

    // 0x141fd8fe8: imul r8, rdi
    r8 = t92;

    // 0x141fd8fec: mov rcx, r8
    rcx = v6599;

    // 0x141fd8fef: shr rcx, 0x3c
    rcx = t93;

    // 0x141fd8ff3: mov r9, r8
    r9 = v6599;

    // 0x141fd8ff6: shr r9, 0x20
    r9 = t94;

    // 0x141fd8ffa: shr r9, cl
    r9 = t95;

    // 0x141fd8ffd: xor r9, r8
    r9 = t96;

    // 0x141fd9000: imul r9, rdi
    r9 = t97;

    // 0x141fd9004: xor r9, rsi
    r9 = t98;

    // 0x141fd9011: xor rdi, r9
    rdi = t99;

    // 0x141fd901e: mov r9, r15
    r9 = v5396;

    // 0x141fd9021: xor r9, r8
    r9 = t100;

    // 0x141fd9024: imul r9, r8
    r9 = t101;

    // 0x141fd9028: mov rcx, r9
    rcx = v6666;

    // 0x141fd902b: shr rcx, 0x3c
    rcx = t102;

    // 0x141fd902f: mov r10, r9
    r10 = v6666;

    // 0x141fd9032: shr r10, 0x20
    r10 = t103;

    // 0x141fd9036: shr r10, cl
    r10 = t104;

    // 0x141fd9039: or rdi, rdx
    rdi = t105;

    // 0x141fd903c: xor r10, r9
    r10 = t106;

    // 0x141fd903f: imul r10, r8
    r10 = t107;

    // 0x141fd9043: xor r10, rsi
    r10 = t108;

    // 0x141fd9050: xor rcx, r10
    rcx = t109;

    // 0x141fd9053: mov r8, qword ptr [rbp - 0x48]
    r8 = v2878;

    // 0x141fd905a: mov rdx, r12
    rdx = v2897;

    // 0x141fd9070: sub r13, rax
    r13 = t110;

    // 0x141fd907f: or rcx, rdi
    rcx = t111;

    // 0x141fd9087: sete cl
    rcx = t112;

    // 0x141fd908d: mov r11, rcx
    r11 = v6791;

    // 0x141fd909e: xor r15, rdi
    r15 = t113;

    // 0x141fd90a1: imul r15, rdi
    r15 = t114;

    // 0x141fd90a5: mov rcx, r15
    rcx = v6820;

    // 0x141fd90a8: shr rcx, 0x3c
    rcx = t115;

    // 0x141fd90ac: mov r9, r15
    r9 = v6820;

    // 0x141fd90af: shr r9, 0x20
    r9 = t116;

    // 0x141fd90b3: shr r9, cl
    r9 = t117;

    // 0x141fd90b6: xor r9, r15
    r9 = t118;

    // 0x141fd90b9: imul r9, rdi
    r9 = t119;

    // 0x141fd90bd: xor r9, rsi
    r9 = t120;

    // 0x141fd90c0: sub r9, rax
    r9 = t121;

    // 0x141fd90c3: mov rsi, rax
    rsi = v6462;

    // 0x141fd90ca: sub r9, r13
    r9 = v6867;

    // 0x141fd90d7: add r15, r9
    r15 = t122;

    // 0x141fd90e4: mov rax, qword ptr [rbp - 0xf8]
    rax = v4917;

    // 0x141fd90eb: mov r9, rax
    r9 = v6908;

    // 0x141fd90ee: xor r9, r8
    r9 = t123;

    // 0x141fd90f1: imul r9, r8
    r9 = t124;

    // 0x141fd90f5: mov rcx, r9
    rcx = v6919;

    // 0x141fd90f8: shr rcx, 0x3c
    rcx = t125;

    // 0x141fd90fc: mov rdi, r9
    rdi = v6919;

    // 0x141fd90ff: shr rdi, 0x20
    rdi = t126;

    // 0x141fd9103: shr rdi, cl
    rdi = t127;

    // 0x141fd9106: xor rdi, r9
    rdi = t128;

    // 0x141fd9113: mov r10, rax
    r10 = v6908;

    // 0x141fd9116: xor r10, r9
    r10 = t129;

    // 0x141fd9119: imul r10, r9
    r10 = t130;

    // 0x141fd911d: mov rcx, r10
    rcx = v6966;

    // 0x141fd9120: shr rcx, 0x3c
    rcx = t131;

    // 0x141fd9124: mov rbx, r10
    rbx = v6966;

    // 0x141fd9127: shr rbx, 0x20
    rbx = t132;

    // 0x141fd912b: shr rbx, cl
    rbx = t133;

    // 0x141fd912e: imul rdi, r8
    rdi = t134;

    // 0x141fd9132: xor rbx, r10
    rbx = t135;

    // 0x141fd9135: imul rbx, r9
    rbx = t136;

    // 0x141fd913f: mov r14, qword ptr [rbp - 0x78]
    r14 = v2857;

    // 0x141fd914a: add r9, rsi
    r9 = v6875;

    // 0x141fd9157: sub r10, r9
    r10 = t137;

    // 0x141fd9165: xor rdi, rbx
    rdi = t138;

    // 0x141fd9175: sete r12b
    r12 = t139;

    // 0x141fd918a: mov r8, rax
    r8 = v6908;

    // 0x141fd918d: mov rdx, rax
    rdx = v6908;

    // 0x141fd9190: xor r8, rdi
    r8 = t140;

    // 0x141fd9193: imul r8, rdi
    r8 = t141;

    // 0x141fd9197: mov rcx, r8
    rcx = v7098;

    // 0x141fd919a: shr rcx, 0x3c
    rcx = t142;

    // 0x141fd919e: mov r11, r8
    r11 = v7098;

    // 0x141fd91a1: shr r11, 0x20
    r11 = t143;

    // 0x141fd91a5: shr r11, cl
    r11 = t144;

    // 0x141fd91a8: xor r11, r8
    r11 = t145;

    // 0x141fd91ab: imul r11, rdi
    r11 = t146;

    // 0x141fd91af: xor r11, rbx
    r11 = t147;

    // 0x141fd91c1: sete dil
    rdi = t148;

    // 0x141fd91d6: mov r8, rax
    r8 = v6908;

    // 0x141fd91d9: xor r8, rsi
    r8 = t149;

    // 0x141fd91dc: imul r8, rsi
    r8 = t150;

    // 0x141fd91e0: mov rcx, r8
    rcx = v7186;

    // 0x141fd91e3: shr rcx, 0x3c
    rcx = t151;

    // 0x141fd91e7: mov r11, r8
    r11 = v7186;

    // 0x141fd91ea: shr r11, 0x20
    r11 = t152;

    // 0x141fd91ee: shr r11, cl
    r11 = t153;

    // 0x141fd91f1: xor r11, r8
    r11 = t154;

    // 0x141fd91f4: imul r11, rsi
    r11 = t155;

    // 0x141fd91f8: mov r8d, r12d
    r8 = t156;

    // 0x141fd91fb: and r8b, dil
    r8 = t157;

    // 0x141fd91fe: and r8b, r14b
    r8 = t158;

    // 0x141fd9201: xor r11, rbx
    r11 = t159;

    // 0x141fd9213: mov rax, qword ptr [rbp - 0x60]
    rax = v4106;

    // 0x141fd9217: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4632;

    // 0x141fd9223: sete dil
    rdi = t160;

    // 0x141fd9227: mov r12d, edi
    r12 = t161;

    // 0x141fd9237: xor rdx, rdi
    rdx = t162;

    // 0x141fd923a: imul rdx, rdi
    rdx = t163;

    // 0x141fd923e: mov rcx, rdx
    rcx = v7305;

    // 0x141fd9241: shr rcx, 0x3c
    rcx = t164;

    // 0x141fd9245: mov r14, rdx
    r14 = v7305;

    // 0x141fd9248: shr r14, 0x20
    r14 = t165;

    // 0x141fd924c: shr r14, cl
    r14 = t166;

    // 0x141fd924f: xor r14, rdx
    r14 = t167;

    // 0x141fd9252: imul r14, rdi
    r14 = t168;

    // 0x141fd9256: xor r14, rbx
    r14 = t169;

    // 0x141fd9259: sub r14, qword ptr [rbp - 0x50]
    r14 = t170;

    // 0x141fd925d: sub r14, r13
    r14 = v7352;

    // 0x141fd9260: sub r14, r15
    r14 = v7360;

    // 0x141fd9263: sub r14, r10
    r14 = v7368;

    // 0x141fd9270: add rax, r14
    rax = t171;

    // 0x141fd9273: add r9, qword ptr [rbp - 0x88]
    r9 = t172;

    // 0x141fd927a: add r9, r10
    r9 = v7394;

    // 0x141fd9287: add rcx, r9
    rcx = t173;

    // 0x141fd9295: mov r9, rdx
    r9 = v7422;

    // 0x141fd929c: add rcx, rax
    rcx = v7412;

    // 0x141fd92a6: mov r15, qword ptr [rbp - 0xf0]
    r15 = v2897;

    // 0x141fd92b6: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5667;

    // 0x141fd92ba: mov rax, rsi
    rax = v7484;

    // 0x141fd92c0: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4878;

    // 0x141fd92c4: sub rax, rcx
    rax = t174;

    // 0x141fd92cc: add rax, rcx
    rax = v7495;

    // 0x141fd92cf: mov r11, qword ptr [rbp - 0x100]
    r11 = v4839;

    // 0x141fd92d6: sub r11, rax
    r11 = t175;

    // 0x141fd92e5: mov r10, qword ptr [rbp - 0x10]
    r10 = v6354;

    // 0x141fd92e9: mov rdi, r10
    rdi = v7551;

    // 0x141fd92f0: sub rsi, rax
    rsi = t176;

    // 0x141fd92f3: sub rsi, rdi
    rsi = v7559;

    // 0x141fd92ff: sub r11, rdx
    r11 = v7519;

    // 0x141fd9302: add rdx, rax
    rdx = v7509;

    // 0x141fd930e: mov r8, qword ptr [rbp - 0x40]
    r8 = v5952;

    // 0x141fd9315: sub r8, rax
    r8 = t177;

    // 0x141fd9318: sub r8, rdi
    r8 = v7623;

    // 0x141fd931b: sub r8, rsi
    r8 = v7631;

    // 0x141fd931e: mov rax, r11
    rax = v7581;

    // 0x141fd9321: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6791;

    // 0x141fd9329: add rdx, rax
    rdx = v7589;

    // 0x141fd932c: sub r8, rax
    r8 = v7639;

    // 0x141fd932f: sub r11, rax
    r11 = v7581;

    // 0x141fd9337: add rdx, r8
    rdx = v7655;

    // 0x141fd933a: mov rax, r11
    rax = v7671;

    // 0x141fd933d: sub rax, r8
    rax = v7691;

    // 0x141fd9344: add rax, rdx
    rax = v7683;

    // 0x141fd934e: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4852;

    // 0x141fd9355: mov r12, rdi
    r12 = v7724;

    // 0x141fd9358: sub r12, qword ptr [rbp - 0x30]
    r12 = t178;

    // 0x141fd9362: mov al, byte ptr [rbp - 0x70]
    rax = t179;

    // 0x141fd9367: or al, byte ptr [rbp - 1]
    rax = t180;

    // 0x141fd9374: mov rax, r10
    rax = v7551;

    // 0x141fd9377: or rax, rdx
    rax = v7756;

    // 0x141fd9392: imul rax, r12
    rax = v7728;

    // 0x141fd939b: mov ecx, edi
    rcx = t181;

    // 0x141fd939d: and ecx, edx
    rcx = t182;

    // 0x141fd939f: add ecx, ecx
    rcx = t183;

    // 0x141fd93a1: lea esi, [rdi + rdx]
    rsi = t184;

    // 0x141fd93aa: and esi, r9d
    rsi = t185;

    // 0x141fd93ad: neg ecx
    rcx = t186;

    // 0x141fd93af: lea r15d, [rdi + rcx]
    r15 = t187;

    // 0x141fd93b3: add r15d, 0x1776ae29
    r15 = t188;

    // 0x141fd93ba: mov r13, rdi
    r13 = v7724;

    // 0x141fd93bd: and r15d, r9d
    r15 = t189;

    // 0x141fd93c0: mov r14, rdi
    r14 = v7724;

    // 0x141fd93c3: shr r14, 0x1f
    r14 = t190;

    // 0x141fd93c7: mov r10, rdi
    r10 = v7724;

    // 0x141fd93ca: shr r10, 0x1e
    r10 = t191;

    // 0x141fd93ce: and r10d, 0x4d2bc4d0
    r10 = t192;

    // 0x141fd93d9: setb cl
    rcx = t193;

    // 0x141fd93e2: seta r8b
    r8 = t194;

    // 0x141fd93e6: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4647;

    // 0x141fd93f8: add r14d, ecx
    r14 = t195;

    // 0x141fd9400: lea esi, [r14 + rdx]
    rsi = t196;

    // 0x141fd9404: mov ebx, esi
    rbx = t196;

    // 0x141fd9406: sub esi, r10d
    rsi = t197;

    // 0x141fd9409: sub esi, r8d
    rsi = t198;

    // 0x141fd940c: mov r11d, esi
    r11 = t198;

    // 0x141fd940f: shl rsi, 0x1f
    rsi = t199;

    // 0x141fd9413: or r15, rsi
    r15 = t200;

    // 0x141fd9416: and ebx, r9d
    rbx = t201;

    // 0x141fd9419: and r11d, r9d
    r11 = t202;

    // 0x141fd941c: mov rsi, rdi
    rsi = v7724;

    // 0x141fd941f: shr rsi, 0x3e
    rsi = t203;

    // 0x141fd942a: sete r14b
    r14 = t204;

    // 0x141fd942e: and cl, r14b
    rcx = t205;

    // 0x141fd9433: setb dl
    rdx = t206;

    // 0x141fd9436: or dl, cl
    rdx = t207;

    // 0x141fd943b: seta cl
    rcx = t208;

    // 0x141fd9448: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4432;

    // 0x141fd944f: mov rbx, qword ptr [rbp - 0x148]
    rbx = v5375;

    // 0x141fd945a: or r10d, r8d
    r10 = t209;

    // 0x141fd945d: neg r10d
    r10 = t210;

    // 0x141fd9467: sete bl
    rbx = t211;

    // 0x141fd946a: add dl, sil
    rdx = t212;

    // 0x141fd946d: and r8b, bl
    r8 = t213;

    // 0x141fd9470: or r8b, cl
    r8 = t214;

    // 0x141fd9478: sbb dl, r8b
    rdx = t215;

    // 0x141fd947b: movzx ecx, dl
    rcx = t216;

    // 0x141fd947e: shl rcx, 0x3e
    rcx = t217;

    // 0x141fd948c: and r15, rdx
    r15 = t218;

    // 0x141fd948f: or r15, rcx
    r15 = t219;

    // 0x141fd9492: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7271;

    // 0x141fd9496: sub r15, rdx
    r15 = t220;

    // 0x141fd94a0: mov rcx, r15
    rcx = v8202;

    // 0x141fd94a3: sub rcx, rax
    rcx = t221;

    // 0x141fd94a6: sub r12, rax
    r12 = t222;

    // 0x141fd94a9: add rax, rdx
    rax = t223;

    // 0x141fd94ac: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7045;

    // 0x141fd94b4: add rax, rcx
    rax = v8239;

    // 0x141fd94b7: sub r12, rcx
    r12 = v8231;

    // 0x141fd94ba: mov r8, qword ptr [rbp - 0x60]
    r8 = v7422;

    // 0x141fd94c2: add r12, rax
    r12 = v8253;

    // 0x141fd94d6: mov r10, qword ptr [rbp - 0xf0]
    r10 = v2897;

    // 0x141fd94f7: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3055;

    // 0x141fd9508: mov rax, qword ptr [rbp - 0x48]
    rax = v7756;

    // 0x141fd950c: or rax, qword ptr [rbp - 0x20]
    rax = v8339;

    // 0x141fd9510: or rax, qword ptr [rbp - 0x18]
    rax = v8341;

    // 0x141fd9518: or rax, qword ptr [rbp - 0x10]
    rax = v8348;

    // 0x141fd951c: imul rsi, rax
    rsi = v8323;

    // 0x141fd9533: mov rsi, r8
    rsi = v8269;

    // 0x141fd9536: mov r9, r8
    r9 = v8269;

    // 0x141fd9539: or rsi, rdi
    rsi = v8247;

    // 0x141fd953c: mov r8, rdi
    r8 = v8247;

    // 0x141fd9543: mov r11, rsi
    r11 = v8407;

    // 0x141fd954d: add rcx, rdx
    rcx = v8395;

    // 0x141fd9564: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4878;

    // 0x141fd9568: sub rsi, rdx
    rsi = t224;

    // 0x141fd9575: add rcx, rsi
    rcx = t225;

    // 0x141fd9578: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4227;

    // 0x141fd9586: imul rax, rcx
    rax = v8473;

    // 0x141fd958d: sub rsi, rax
    rsi = t226;

    // 0x141fd9590: mov rdi, rsi
    rdi = v8503;

    // 0x141fd959d: add rsi, rdi
    rsi = t227;

    // 0x141fd95a0: sub rcx, rax
    rcx = t228;

    // 0x141fd95a3: add rax, rdx
    rax = t229;

    // 0x141fd95aa: mov r10, r8
    r10 = v8414;

    // 0x141fd95ad: sub rcx, rsi
    rcx = v8523;

    // 0x141fd95b0: add rax, rsi
    rax = v8531;

    // 0x141fd95bd: add rdx, rax
    rdx = t230;

    // 0x141fd95c4: add rdx, rcx
    rdx = v8563;

    // 0x141fd95cb: mov rax, qword ptr [rbp - 0x108]
    rax = v4348;

    // 0x141fd95d6: add rax, qword ptr [rbp - 0x150]
    rax = v3977;

    // 0x141fd95e4: mov r9, qword ptr [rbp - 0x68]
    r9 = v5667;

    // 0x141fd95eb: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4917;

    // 0x141fd95f2: or eax, ecx
    rax = t231;

    // 0x141fd95f4: lea r12d, [r9 + rcx]
    r12 = t232;

    // 0x141fd95f8: mov edx, r12d
    rdx = t232;

    // 0x141fd95fb: sub r12d, eax
    r12 = t233;

    // 0x141fd9608: and edx, eax
    rdx = t234;

    // 0x141fd960a: and r12d, eax
    r12 = t235;

    // 0x141fd9612: mov r15, rcx
    r15 = v8623;

    // 0x141fd9615: shr rcx, 0x1d
    rcx = t236;

    // 0x141fd9619: mov r13, r9
    r13 = v8619;

    // 0x141fd9626: lea ebx, [rcx + r13]
    rbx = t237;

    // 0x141fd962a: or r13d, ecx
    r13 = t238;

    // 0x141fd9631: seta al
    rax = t239;

    // 0x141fd963a: seta r8b
    r8 = t240;

    // 0x141fd963e: add ebx, eax
    rbx = t241;

    // 0x141fd9640: mov esi, ebx
    rsi = t241;

    // 0x141fd9642: and esi, edi
    rsi = t242;

    // 0x141fd9644: sub ebx, r13d
    rbx = t243;

    // 0x141fd9647: sub ebx, r8d
    rbx = t244;

    // 0x141fd964a: and edi, ebx
    rdi = t245;

    // 0x141fd964c: shl rbx, 0x1d
    rbx = t246;

    // 0x141fd9650: or r12, rbx
    r12 = t247;

    // 0x141fd9653: mov r14, r9
    r14 = v8619;

    // 0x141fd965a: mov rdx, r15
    rdx = v8676;

    // 0x141fd965d: shr rdx, 0x3a
    rdx = t248;

    // 0x141fd9664: or bl, dl
    rbx = t249;

    // 0x141fd9669: seta r11b
    r11 = t250;

    // 0x141fd966d: add ecx, eax
    rcx = t251;

    // 0x141fd9675: sete cl
    rcx = t252;

    // 0x141fd9678: and al, cl
    rax = t253;

    // 0x141fd967a: or al, r11b
    rax = t254;

    // 0x141fd967f: seta cl
    rcx = t255;

    // 0x141fd9682: add r13d, r8d
    r13 = t256;

    // 0x141fd9685: neg r13d
    r13 = t257;

    // 0x141fd968f: sete sil
    rsi = t258;

    // 0x141fd9693: add r14b, dl
    r14 = t249;

    // 0x141fd9696: add r14b, al
    r14 = t259;

    // 0x141fd9699: and r8b, sil
    r8 = t260;

    // 0x141fd969c: or r8b, cl
    r8 = t261;

    // 0x141fd969f: add r8b, bl
    r8 = t262;

    // 0x141fd96a2: sub r14b, r8b
    r14 = t263;

    // 0x141fd96af: and r12, rax
    r12 = t264;

    // 0x141fd96b2: movzx eax, r14b
    rax = t265;

    // 0x141fd96b6: shl rax, 0x3a
    rax = t266;

    // 0x141fd96ba: or r12, rax
    r12 = t267;

    // 0x141fd96bd: mov r11, r9
    r11 = v8619;

    // 0x141fd96c0: mov rcx, r9
    rcx = v8619;

    // 0x141fd96c3: mov rdi, qword ptr [rbp - 0x168]
    rdi = v4865;

    // 0x141fd96ca: or rcx, rdi
    rcx = t268;

    // 0x141fd96cd: lea rax, [r9 + rdi]
    rax = t269;

    // 0x141fd96d1: mov rdx, rax
    rdx = v8999;

    // 0x141fd96d4: sub rax, rcx
    rax = t270;

    // 0x141fd96d7: mov r9, qword ptr [rbp - 0x170]
    r9 = v4891;

    // 0x141fd96de: sub r9, r12
    r9 = t271;

    // 0x141fd96e1: mov rbx, qword ptr [rbp - 0x50]
    rbx = v7776;

    // 0x141fd96e5: imul rbx, r9
    rbx = v9013;

    // 0x141fd96e9: mov rcx, rdi
    rcx = v8990;

    // 0x141fd96f6: and rcx, r8
    rcx = t272;

    // 0x141fd96f9: and rdx, r8
    rdx = t273;

    // 0x141fd9700: shr rdi, 0x29
    rdi = t274;

    // 0x141fd9707: or esi, edi
    rsi = t275;

    // 0x141fd970c: adc r11d, edi
    r11 = t276;

    // 0x141fd970f: and rax, r8
    rax = t277;

    // 0x141fd9715: sbb r11d, esi
    r11 = t278;

    // 0x141fd9718: shl r11, 0x29
    r11 = t279;

    // 0x141fd971c: mov rcx, rbx
    rcx = v9023;

    // 0x141fd971f: add r12, rbx
    r12 = t280;

    // 0x141fd9722: sub rax, r12
    rax = t281;

    // 0x141fd9725: add rax, r11
    rax = t282;

    // 0x141fd972d: add rcx, rax
    rcx = v9117;

    // 0x141fd9730: sub r9, rcx
    r9 = t283;

    // 0x141fd9733: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5952;

    // 0x141fd9737: mov r8, rbx
    r8 = v9163;

    // 0x141fd9761: mov rdi, r9
    rdi = v9155;

    // 0x141fd97cc: sub rcx, r12
    rcx = t284;

    // 0x141fd97cf: add rcx, rdx
    rcx = v9390;

    // 0x141fd97d2: sub rcx, rax
    rcx = v9398;

    // 0x141fd97d5: add rax, r12
    rax = v9119;

    // 0x141fd97d8: sub rcx, rdi
    rcx = v9406;

    // 0x141fd97db: sub r9, rdi
    r9 = v9155;

    // 0x141fd97de: add rax, rdi
    rax = v9414;

    // 0x141fd97e5: sub r9, rcx
    r9 = v9430;

    // 0x141fd97e8: add rax, rcx
    rax = v9438;

    // 0x141fd97eb: mov r14, qword ptr [rbp - 0x60]
    r14 = v7422;

    // 0x141fd97f3: add rax, r9
    rax = v9458;

    // 0x141fd97f6: mov r10, qword ptr [rbp - 0x48]
    r10 = v8348;

    // 0x141fd97fa: mov r15, qword ptr [rbp - 0x90]
    r15 = v8407;

    // 0x141fd9801: or r10, r15
    r10 = v9480;

    // 0x141fd9804: mov r8, qword ptr [rbp - 0x10]
    r8 = v6354;

    // 0x141fd9808: or r10, r8
    r10 = v9484;

    // 0x141fd980b: mov r9, r10
    r9 = v9493;

    // 0x141fd980e: or r8, qword ptr [rbp - 0x38]
    r8 = v6207;

    // 0x141fd9820: mov rsi, qword ptr [rbp - 0x190]
    rsi = v4451;

    // 0x141fd982b: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5215;

    // 0x141fd9839: add rcx, rdx
    rcx = v9528;

    // 0x141fd983c: mov r10, qword ptr [rbp - 0x18]
    r10 = v6791;

    // 0x141fd9840: mov rdx, r10
    rdx = v9550;

    // 0x141fd9843: or rdx, qword ptr [rbp - 0x20]
    rdx = v6763;

    // 0x141fd986d: sub rdx, rdi
    rdx = v9585;

    // 0x141fd9870: add rdi, rcx
    rdi = v9542;

    // 0x141fd9877: add rdi, rdx
    rdi = v9601;

    // 0x141fd9884: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4904;

    // 0x141fd988b: imul r12, rcx
    r12 = t285;

    // 0x141fd9893: add r12, rcx
    r12 = v9623;

    // 0x141fd9896: mov r8, qword ptr [rbp - 0x30]
    r8 = v7271;

    // 0x141fd989a: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4917;

    // 0x141fd98a1: sub rcx, r8
    rcx = t286;

    // 0x141fd98a4: imul r9, rcx
    r9 = v9645;

    // 0x141fd98a8: mov rcx, r9
    rcx = v9653;

    // 0x141fd98b5: mov rdx, qword ptr [rbp - 0x180]
    rdx = v4930;

    // 0x141fd98bc: imul r9, rdx
    r9 = t287;

    // 0x141fd98c4: add r9, rdx
    r9 = v9661;

    // 0x141fd98d8: mov r11, qword ptr [rbp - 0x188]
    r11 = v4943;

    // 0x141fd98fd: mov rbx, r13
    rbx = v9719;

    // 0x141fd9900: or rbx, r14
    rbx = v9726;

    // 0x141fd9903: imul rbx, rsi
    rbx = v9700;

    // 0x141fd9917: mov rsi, qword ptr [rbp - 0x118]
    rsi = v2903;

    // 0x141fd991e: sub rsi, r8
    rsi = t288;

    // 0x141fd9921: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v7803;

    // 0x141fd9928: or rdx, r10
    rdx = v9767;

    // 0x141fd992b: imul rdx, rsi
    rdx = v9759;

    // 0x141fd992f: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v8202;

    // 0x141fd9936: sub rbx, rdx
    rbx = t289;

    // 0x141fd9939: sub rsi, rdx
    rsi = t290;

    // 0x141fd993c: add rdx, r8
    rdx = t291;

    // 0x141fd9944: add rdx, rbx
    rdx = v9798;

    // 0x141fd9947: sub rsi, rbx
    rsi = v9790;

    // 0x141fd994e: add rsi, rdx
    rsi = v9810;

    // 0x141fd9962: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v3404;

    // 0x141fd9969: imul r10, rsi
    r10 = t292;

    // 0x141fd9971: add r10, rsi
    r10 = v9851;

    // 0x141fd9974: add rcx, r8
    rcx = t293;

    // 0x141fd9977: mov r8, rcx
    r8 = v9869;

    // 0x141fd997a: mov r14, qword ptr [rbp - 0x198]
    r14 = v4969;

    // 0x141fd9992: mov rbx, qword ptr [rbp - 0x1a0]
    rbx = v4956;

    // 0x141fd99ac: mov edx, dword ptr [rbp - 0x80]
    rdx = t294;

    // 0x141fd99af: and dl, byte ptr [rbp - 0x98]
    rdx = t295;

    // 0x141fd99b5: and dl, byte ptr [rbp - 0x78]
    rdx = t296;

    // 0x141fd99bb: mov r14, qword ptr [rbp - 0xa0]
    r14 = v7162;

    // 0x141fd99c5: or r14, r13
    r14 = v9719;

    // 0x141fd99c8: imul rbx, r14
    rbx = v9911;

    // 0x141fd99cc: imul r14, rsi
    r14 = v9903;

    // 0x141fd99d7: mov r15, r14
    r15 = v9962;

    // 0x141fd99e1: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6330;

    // 0x141fd99ef: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v4982;

    // 0x141fd99f6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5952;

    // 0x141fd99fa: sub rcx, rsi
    rcx = t297;

    // 0x141fd9a04: mov rdx, qword ptr [rbp - 0x110]
    rdx = v2905;

    // 0x141fd9a0b: mov r14, qword ptr [rbp - 0x88]
    r14 = v7446;

    // 0x141fd9a15: mov r13, qword ptr [rbp - 0x100]
    r13 = v7705;

    // 0x141fd9a20: mov r13, qword ptr [rbp - 0xb0]
    r13 = v8275;

    // 0x141fd9a2b: mov r13, qword ptr [rbp - 0xe8]
    r13 = v8433;

    // 0x141fd9a36: mov r13, qword ptr [rbp - 0x58]
    r13 = v8575;

    // 0x141fd9a41: mov r13, qword ptr [rbp - 0x108]
    r13 = v8600;

    // 0x141fd9a79: mov rax, qword ptr [rbp - 0x118]
    rax = v9830;

    // 0x141fd9a9c: mov r12, rdx
    r12 = v10008;

    // 0x141fd9a9f: setne al
    rax = t298;

    // 0x141fd9aa2: or al, byte ptr [rbp - 1]
    rax = t298;

    // 0x141fd9aab: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6763;

    // 0x141fd9aaf: or rax, rdi
    rax = v10220;

    // 0x141fd9ac0: imul rcx, rsi
    rcx = t299;

    // 0x141fd9ac4: sub rcx, rax
    rcx = v10235;

    // 0x141fd9ac7: mov r8, qword ptr [rbp - 0x18]
    r8 = v6791;

    // 0x141fd9acf: add rcx, rax
    rcx = v10229;

    // 0x141fd9ad2: lea rax, [rcx + rsi]
    rax = v9989;

    // 0x141fd9ad9: mov rdx, rcx
    rdx = v10263;

    // 0x141fd9adc: sub rdx, rsi
    rdx = t300;

    // 0x141fd9adf: add rdx, qword ptr [rbp - 0x30]
    rdx = t301;

    // 0x141fd9ae3: mov r9, qword ptr [rbp - 0x28]
    r9 = v7045;

    // 0x141fd9aeb: add rax, rdx
    rax = v10261;

    // 0x141fd9aee: sub rcx, rdx
    rcx = v10263;

    // 0x141fd9af1: mov r10, qword ptr [rbp - 0x60]
    r10 = v7422;

    // 0x141fd9af9: add rcx, rax
    rcx = v10295;

    // 0x141fd9b0e: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5999;

    // 0x141fd9b15: imul rax, rcx
    rax = t302;

    // 0x141fd9b23: imul rdx, rcx
    rdx = t303;

    // 0x141fd9b31: add rcx, rdx
    rcx = t304;

    // 0x141fd9b39: sub rdx, rcx
    rdx = v10346;

    // 0x141fd9b46: add rsi, rdx
    rsi = t305;

    // 0x141fd9b4d: sub rdx, rsi
    rdx = v10364;

    // 0x141fd9b5a: add rdi, rdx
    rdi = t306;

    // 0x141fd9b61: sub rdx, rdi
    rdx = v10386;

    // 0x141fd9b6e: add r8, rdx
    r8 = t307;

    // 0x141fd9b75: sub rdx, r8
    rdx = v10408;

    // 0x141fd9b82: add r9, rdx
    r9 = t308;

    // 0x141fd9b89: add rax, qword ptr [rbp - 0x130]
    rax = t309;

    // 0x141fd9b90: add rax, rcx
    rax = v10452;

    // 0x141fd9b93: add rax, rsi
    rax = v10460;

    // 0x141fd9b96: add rax, rdi
    rax = v10468;

    // 0x141fd9b99: add rax, r8
    rax = v10476;

    // 0x141fd9b9c: add rax, r9
    rax = v10484;

    // 0x141fd9b9f: add rax, r14
    rax = t310;

    // 0x141fd9bac: add rcx, rax
    rcx = t311;

    // 0x141fd9bb6: pop rbp
    rbp = v2057;

    // 0x140444e97: mov rsp, r12
    rsp = v10200;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10023;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10036;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10049;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10062;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9472;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9613;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9633;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9877;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9671;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9749;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10154;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9861;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10317;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140444ea7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t312;
    *(uint8_t*)0x7fff001fee4e = t313;
    *(uint8_t*)0x7fff001fee4d = t314;
    *(uint8_t*)0x7fff001fee4c = t315;
    *(uint8_t*)0x7fff001fee4b = t316;
    *(uint8_t*)0x7fff001fee4a = t317;
    *(uint8_t*)0x7fff001fee49 = t318;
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
    *(uint8_t*)0x7fff001fee77 = t319;
    *(uint8_t*)0x7fff001fee76 = t320;
    *(uint8_t*)0x7fff001fee75 = t321;
    *(uint8_t*)0x7fff001fee74 = t322;
    *(uint8_t*)0x7fff001fee73 = t323;
    *(uint8_t*)0x7fff001fee72 = t324;
    *(uint8_t*)0x7fff001fee71 = t325;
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
    *(uint8_t*)0x7fff001fee97 = t326;
    *(uint8_t*)0x7fff001fee96 = t327;
    *(uint8_t*)0x7fff001fee95 = t328;
    *(uint8_t*)0x7fff001fee94 = t329;
    *(uint8_t*)0x7fff001fee93 = t330;
    *(uint8_t*)0x7fff001fee92 = t331;
    *(uint8_t*)0x7fff001fee91 = t332;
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
    *(uint8_t*)0x7fff001feecf = t333;
    *(uint8_t*)0x7fff001feece = t334;
    *(uint8_t*)0x7fff001feecd = t335;
    *(uint8_t*)0x7fff001feecc = t336;
    *(uint8_t*)0x7fff001feecb = t337;
    *(uint8_t*)0x7fff001feeca = t338;
    *(uint8_t*)0x7fff001feec9 = t339;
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
    *(uint8_t*)0x7fff001fee27 = t340;
    *(uint8_t*)0x7fff001fee26 = t341;
    *(uint8_t*)0x7fff001fee25 = t342;
    *(uint8_t*)0x7fff001fee24 = t343;
    *(uint8_t*)0x7fff001fee23 = t344;
    *(uint8_t*)0x7fff001fee22 = t345;
    *(uint8_t*)0x7fff001fee21 = t346;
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
    *(uint8_t*)0x7fff001fef2f = t347;
    *(uint8_t*)0x7fff001fef2e = t348;
    *(uint8_t*)0x7fff001fef2d = t349;
    *(uint8_t*)0x7fff001fef2c = t350;
    *(uint8_t*)0x7fff001fef2b = t351;
    *(uint8_t*)0x7fff001fef2a = t352;
    *(uint8_t*)0x7fff001fef29 = t353;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t354;
    *(uint8_t*)0x7fff001fef3e = t355;
    *(uint8_t*)0x7fff001fef3d = t356;
    *(uint8_t*)0x7fff001fef3c = t357;
    *(uint8_t*)0x7fff001fef3b = t358;
    *(uint8_t*)0x7fff001fef3a = t359;
    *(uint8_t*)0x7fff001fef39 = t360;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t361;
    *(uint8_t*)0x7fff001fef46 = t362;
    *(uint8_t*)0x7fff001fef45 = t363;
    *(uint8_t*)0x7fff001fef44 = t364;
    *(uint8_t*)0x7fff001fef43 = t365;
    *(uint8_t*)0x7fff001fef42 = t366;
    *(uint8_t*)0x7fff001fef41 = t367;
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
    *(uint8_t*)0x7fff001fef67 = t368;
    *(uint8_t*)0x7fff001fef66 = t369;
    *(uint8_t*)0x7fff001fef65 = t370;
    *(uint8_t*)0x7fff001fef64 = t371;
    *(uint8_t*)0x7fff001fef63 = t372;
    *(uint8_t*)0x7fff001fef62 = t373;
    *(uint8_t*)0x7fff001fef61 = t374;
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
    *(uint8_t*)0x7fff001fef97 = t375;
    *(uint8_t*)0x7fff001fef96 = t376;
    *(uint8_t*)0x7fff001fef95 = t377;
    *(uint8_t*)0x7fff001fef94 = t378;
    *(uint8_t*)0x7fff001fef93 = t379;
    *(uint8_t*)0x7fff001fef92 = t380;
    *(uint8_t*)0x7fff001fef91 = t381;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t382;
    *(uint8_t*)0x7fff001fef9e = t383;
    *(uint8_t*)0x7fff001fef9d = t384;
    *(uint8_t*)0x7fff001fef9c = t385;
    *(uint8_t*)0x7fff001fef9b = t386;
    *(uint8_t*)0x7fff001fef9a = t387;
    *(uint8_t*)0x7fff001fef99 = t388;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t389;
    *(uint8_t*)0x7fff001fefb6 = t390;
    *(uint8_t*)0x7fff001fefb5 = t391;
    *(uint8_t*)0x7fff001fefb4 = t392;
    *(uint8_t*)0x7fff001fefb3 = t393;
    *(uint8_t*)0x7fff001fefb2 = t394;
    *(uint8_t*)0x7fff001fefb1 = t395;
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

    // 0x140450853: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401dd6b3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401dd6c4: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x6e;
    *(uint8_t*)0x7fff001fefde = 0x1f;
    *(uint8_t*)0x7fff001fefdd = 0x5b;
    *(uint8_t*)0x7fff001fefdc = 0x61;
    *(uint8_t*)0x7fff001fefdb = 0x44;
    *(uint8_t*)0x7fff001fefda = 0x3;
    *(uint8_t*)0x7fff001fefd9 = 0xe8;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141fd838b: push rbp
    *(uint8_t*)0x7fff001fee37 = t368;
    *(uint8_t*)0x7fff001fee36 = t369;
    *(uint8_t*)0x7fff001fee35 = t370;
    *(uint8_t*)0x7fff001fee34 = t371;
    *(uint8_t*)0x7fff001fee33 = t372;
    *(uint8_t*)0x7fff001fee32 = t373;
    *(uint8_t*)0x7fff001fee31 = t374;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141fd83ab: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x9df617d3bf7d7cbd;

    // 0x141fd83ae: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141fd83bc: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf08826c8abf8dcd9;

    // 0x141fd83bf: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141fd83cd: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xd53d03a833dc664f;

    // 0x141fd83e3: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x9df617d3bf7d7cbe;

    // 0x141fd83f8: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xd53d03a833dc6650;

    // 0x141fd840d: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf08826c8abf8dcda;

    // 0x141fd8423: lea eax, [rdx + 0x30]
    *(bytes<0>*)<sym> = t396;

    // 0x141fd842b: and eax, ecx
    *(bytes<0>*)<sym> = t397;

    // 0x141fd8433: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t398;
    *(uint8_t*)0x7fff001fed1e = t399;
    *(uint8_t*)0x7fff001fed1d = t400;
    *(uint8_t*)0x7fff001fed1c = t401;
    *(uint8_t*)0x7fff001fed1b = t402;
    *(uint8_t*)0x7fff001fed1a = t403;
    *(uint8_t*)0x7fff001fed19 = t404;
    *(uint64_t*)0x7fff001fed18 = v2903;

    // 0x141fd8440: cmp eax, 0x30
    *(bytes<0>*)<sym> = t405;

    // 0x141fd8446: add ecx, edx
    *(bytes<0>*)<sym> = t406;

    // 0x141fd8459: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t407;

    // 0x141fd8467: movzx ecx, dl
    *(bytes<0>*)<sym> = t408;
    *(bytes<0>*)<sym> = t409;

    // 0x141fd848c: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v3055;

    // 0x141fd84b5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x30;

    // 0x141fd84e3: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2905;

    // 0x141fd84ea: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v3169;

    // 0x141fd8554: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3291;

    // 0x141fd858b: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xec;
    *(uint64_t*)0x7fff001fedc0 = v3362;

    // 0x141fd8596: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3389;

    // 0x141fd85a1: mov qword ptr [rbp - 0x1b8], r8
    *(uint8_t*)0x7fff001fec7f = t410;
    *(uint8_t*)0x7fff001fec7e = t411;
    *(uint8_t*)0x7fff001fec7d = t412;
    *(uint8_t*)0x7fff001fec7c = t413;
    *(uint8_t*)0x7fff001fec7b = t414;
    *(uint8_t*)0x7fff001fec7a = t415;
    *(uint8_t*)0x7fff001fec79 = t416;
    *(uint64_t*)0x7fff001fec78 = v3404;

    // 0x141fd85c6: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2857;

    // 0x141fd85ca: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v3446;

    // 0x141fd85de: mov qword ptr [rbp - 0x1b0], rbx
    *(uint8_t*)0x7fff001fec87 = 0xcf;
    *(uint8_t*)0x7fff001fec86 = 0xdf;
    *(uint8_t*)0x7fff001fec85 = 0x34;
    *(uint8_t*)0x7fff001fec84 = 0xac;
    *(uint8_t*)0x7fff001fec83 = 0xf9;
    *(uint8_t*)0x7fff001fec82 = 0x26;
    *(uint8_t*)0x7fff001fec81 = 0xa0;
    *(uint64_t*)0x7fff001fec80 = v3476;

    // 0x141fd85f5: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x58;
    *(uint8_t*)0x7fff001fed0e = 0xb5;
    *(uint8_t*)0x7fff001fed0d = 0xd9;
    *(uint8_t*)0x7fff001fed0c = 0x16;
    *(uint8_t*)0x7fff001fed0b = 0x6c;
    *(uint8_t*)0x7fff001fed0a = 0xa8;
    *(uint8_t*)0x7fff001fed09 = 0xc2;
    *(uint64_t*)0x7fff001fed08 = v3503;

    // 0x141fd8600: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3522;

    // 0x141fd860f: mov dword ptr [rbp - 0xa0], ecx
    *(uint32_t*)0x7fff001fed90 = 0xbbfc2779;

    // 0x141fd869a: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t417;
    *(uint8_t*)0x7fff001fee16 = t418;
    *(uint8_t*)0x7fff001fee15 = t419;
    *(uint8_t*)0x7fff001fee14 = t420;
    *(uint8_t*)0x7fff001fee13 = t421;
    *(uint8_t*)0x7fff001fee12 = t422;
    *(uint8_t*)0x7fff001fee11 = t423;
    *(uint64_t*)0x7fff001fee10 = v3659;

    // 0x141fd86a1: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t424;
    *(uint8_t*)0x7fff001fee1e = t425;
    *(uint8_t*)0x7fff001fee1d = t426;
    *(uint8_t*)0x7fff001fee1c = t427;
    *(uint8_t*)0x7fff001fee1b = t428;
    *(uint8_t*)0x7fff001fee1a = t429;
    *(uint8_t*)0x7fff001fee19 = t430;
    *(uint64_t*)0x7fff001fee18 = v3678;

    // 0x141fd86a8: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t431;
    *(uint8_t*)0x7fff001fee0e = t432;
    *(uint8_t*)0x7fff001fee0d = t433;
    *(uint8_t*)0x7fff001fee0c = t434;
    *(uint8_t*)0x7fff001fee0b = t435;
    *(uint8_t*)0x7fff001fee0a = t436;
    *(uint8_t*)0x7fff001fee09 = t437;
    *(uint64_t*)0x7fff001fee08 = v3697;

    // 0x141fd86af: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t438;
    *(uint8_t*)0x7fff001fedf6 = t439;
    *(uint8_t*)0x7fff001fedf5 = t440;
    *(uint8_t*)0x7fff001fedf4 = t441;
    *(uint8_t*)0x7fff001fedf3 = t442;
    *(uint8_t*)0x7fff001fedf2 = t443;
    *(uint8_t*)0x7fff001fedf1 = t444;
    *(uint64_t*)0x7fff001fedf0 = v3716;

    // 0x141fd86b7: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v3735;

    // 0x141fd86c1: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t445;
    *(uint8_t*)0x7fff001fedfe = t446;
    *(uint8_t*)0x7fff001fedfd = t447;
    *(uint8_t*)0x7fff001fedfc = t448;
    *(uint8_t*)0x7fff001fedfb = t449;
    *(uint8_t*)0x7fff001fedfa = t450;
    *(uint8_t*)0x7fff001fedf9 = t451;
    *(uint64_t*)0x7fff001fedf8 = v3750;

    // 0x141fd86df: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3780;

    // 0x141fd8761: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v3923;

    // 0x141fd8778: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3952;

    // 0x141fd87c4: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v2901;

    // 0x141fd87f3: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v2878;

    // 0x141fd87fa: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4106;

    // 0x141fd880e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4135;

    // 0x141fd883d: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xf0;
    *(uint64_t*)0x7fff001fece0 = v3977;

    // 0x141fd8848: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0xbc;
    *(uint8_t*)0x7fff001fecd6 = 0x16;
    *(uint8_t*)0x7fff001fecd5 = 0x5b;
    *(uint8_t*)0x7fff001fecd4 = 0xcc;
    *(uint8_t*)0x7fff001fecd3 = 0x8;
    *(uint8_t*)0x7fff001fecd2 = 0xa7;
    *(uint8_t*)0x7fff001fecd1 = 0x30;
    *(uint64_t*)0x7fff001fecd0 = v4190;

    // 0x141fd8868: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x9c;
    *(uint8_t*)0x7fff001fecde = 0x79;
    *(uint8_t*)0x7fff001fecdd = 0xa4;
    *(uint8_t*)0x7fff001fecdc = 0xab;
    *(uint8_t*)0x7fff001fecdb = 0xc7;
    *(uint8_t*)0x7fff001fecda = 0x93;
    *(uint8_t*)0x7fff001fecd9 = 0xcd;
    *(uint64_t*)0x7fff001fecd8 = v4227;

    // 0x141fd88d7: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v4348;

    // 0x141fd8916: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v4432;

    // 0x141fd892a: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4451;

    // 0x141fd8958: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4500;

    // 0x141fd8964: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4517;

    // 0x141fd8970: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4534;

    // 0x141fd897c: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4551;

    // 0x141fd8988: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4568;

    // 0x141fd8990: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4583;

    // 0x141fd899b: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4598;

    // 0x141fd89a7: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4615;

    // 0x141fd89b3: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4632;

    // 0x141fd89bb: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v4647;

    // 0x141fd8a33: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fd8a43: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v4826;

    // 0x141fd8a4e: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = t452;
    *(uint8_t*)0x7fff001fed36 = t453;
    *(uint8_t*)0x7fff001fed35 = t454;
    *(uint8_t*)0x7fff001fed34 = t455;
    *(uint8_t*)0x7fff001fed33 = t456;
    *(uint8_t*)0x7fff001fed32 = t457;
    *(uint8_t*)0x7fff001fed31 = t458;
    *(uint64_t*)0x7fff001fed30 = v4839;

    // 0x141fd8a59: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t459;
    *(uint8_t*)0x7fff001feda6 = t460;
    *(uint8_t*)0x7fff001feda5 = t461;
    *(uint8_t*)0x7fff001feda4 = t462;
    *(uint8_t*)0x7fff001feda3 = t463;
    *(uint8_t*)0x7fff001feda2 = t464;
    *(uint8_t*)0x7fff001feda1 = t465;
    *(uint64_t*)0x7fff001feda0 = v4852;

    // 0x141fd8a64: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = t466;
    *(uint8_t*)0x7fff001fecce = t467;
    *(uint8_t*)0x7fff001feccd = t468;
    *(uint8_t*)0x7fff001feccc = t469;
    *(uint8_t*)0x7fff001feccb = t470;
    *(uint8_t*)0x7fff001fecca = t471;
    *(uint8_t*)0x7fff001fecc9 = t472;
    *(uint64_t*)0x7fff001fecc8 = v4865;

    // 0x141fd8a72: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t473;
    *(uint8_t*)0x7fff001fedde = t474;
    *(uint8_t*)0x7fff001feddd = t475;
    *(uint8_t*)0x7fff001feddc = t476;
    *(uint8_t*)0x7fff001feddb = t477;
    *(uint8_t*)0x7fff001fedda = t478;
    *(uint8_t*)0x7fff001fedd9 = t479;
    *(uint64_t*)0x7fff001fedd8 = v4878;

    // 0x141fd8a7d: mov qword ptr [rbp - 0x170], r13
    *(uint8_t*)0x7fff001fecc7 = t480;
    *(uint8_t*)0x7fff001fecc6 = t481;
    *(uint8_t*)0x7fff001fecc5 = t482;
    *(uint8_t*)0x7fff001fecc4 = t483;
    *(uint8_t*)0x7fff001fecc3 = t484;
    *(uint8_t*)0x7fff001fecc2 = t485;
    *(uint8_t*)0x7fff001fecc1 = t486;
    *(uint64_t*)0x7fff001fecc0 = v4891;

    // 0x141fd8a8b: mov qword ptr [rbp - 0x178], r13
    *(uint8_t*)0x7fff001fecbf = t487;
    *(uint8_t*)0x7fff001fecbe = t488;
    *(uint8_t*)0x7fff001fecbd = t489;
    *(uint8_t*)0x7fff001fecbc = t490;
    *(uint8_t*)0x7fff001fecbb = t491;
    *(uint8_t*)0x7fff001fecba = t492;
    *(uint8_t*)0x7fff001fecb9 = t493;
    *(uint64_t*)0x7fff001fecb8 = v4904;

    // 0x141fd8a99: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t494;
    *(uint8_t*)0x7fff001fed3e = t495;
    *(uint8_t*)0x7fff001fed3d = t496;
    *(uint8_t*)0x7fff001fed3c = t497;
    *(uint8_t*)0x7fff001fed3b = t498;
    *(uint8_t*)0x7fff001fed3a = t499;
    *(uint8_t*)0x7fff001fed39 = t500;
    *(uint64_t*)0x7fff001fed38 = v4917;

    // 0x141fd8aa7: mov qword ptr [rbp - 0x180], r13
    *(uint8_t*)0x7fff001fecb7 = t501;
    *(uint8_t*)0x7fff001fecb6 = t502;
    *(uint8_t*)0x7fff001fecb5 = t503;
    *(uint8_t*)0x7fff001fecb4 = t504;
    *(uint8_t*)0x7fff001fecb3 = t505;
    *(uint8_t*)0x7fff001fecb2 = t506;
    *(uint8_t*)0x7fff001fecb1 = t507;
    *(uint64_t*)0x7fff001fecb0 = v4930;

    // 0x141fd8ab5: mov qword ptr [rbp - 0x188], r13
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4943;

    // 0x141fd8ac3: mov qword ptr [rbp - 0x1a0], r13
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4956;

    // 0x141fd8ad1: mov qword ptr [rbp - 0x198], r13
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4969;

    // 0x141fd8adf: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t508;
    *(uint8_t*)0x7fff001fec8e = t509;
    *(uint8_t*)0x7fff001fec8d = t510;
    *(uint8_t*)0x7fff001fec8c = t511;
    *(uint8_t*)0x7fff001fec8b = t512;
    *(uint8_t*)0x7fff001fec8a = t513;
    *(uint8_t*)0x7fff001fec89 = t514;
    *(uint64_t*)0x7fff001fec88 = v4982;

    // 0x141fd8af4: mov word ptr [r10 + rax], r13w
    *(uint16_t*)0x7fff001fecf0 = 0x2779;

    // 0x141fd8af9: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x2be578;

    // 0x141fd8b41: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fd8b4c: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x4dac8c;

    // 0x141fd8b98: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x8c;
    *(uint8_t*)0x7fff001fed5e = 0x6;
    *(uint8_t*)0x7fff001fed5d = 0x26;
    *(uint8_t*)0x7fff001fed5c = 0xd6;
    *(uint8_t*)0x7fff001fed5b = 0x46;
    *(uint8_t*)0x7fff001fed5a = 0x2b;
    *(uint8_t*)0x7fff001fed59 = 0xe5;
    *(uint64_t*)0x7fff001fed58 = v5215;

    // 0x141fd8c00: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x8c;
    *(uint8_t*)0x7fff001fecee = 0x6;
    *(uint8_t*)0x7fff001feced = 0x26;
    *(uint8_t*)0x7fff001fecec = 0xd6;
    *(uint8_t*)0x7fff001feceb = 0x46;
    *(uint8_t*)0x7fff001fecea = 0x2b;
    *(uint8_t*)0x7fff001fece9 = 0xe5;
    *(uint64_t*)0x7fff001fece8 = v5375;

    // 0x141fd8cfc: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x27;
    *(uint64_t*)0x7fff001fedc8 = v5667;

    // 0x141fd8d8a: mov qword ptr [r10 + r13], rcx
    *(uint64_t*)0x7fff001fecf0 = v5856;

    // 0x141fd8da4: cmp r9, rcx
    *(bytes<0>*)<sym> = t515;

    // 0x141fd8db7: movups xmmword ptr [rcx + r13], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x58b5d9166ca8c276;

    // 0x141fd8df6: and r9d, esi
    *(bytes<0>*)<sym> = t516;

    // 0x141fd8df9: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t517;
    *(uint8_t*)0x7fff001fed66 = t518;
    *(uint8_t*)0x7fff001fed65 = t519;
    *(uint8_t*)0x7fff001fed64 = t520;
    *(uint8_t*)0x7fff001fed63 = t521;
    *(uint8_t*)0x7fff001fed62 = t522;
    *(uint8_t*)0x7fff001fed61 = t523;
    *(uint64_t*)0x7fff001fed60 = v5999;

    // 0x141fd8e46: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x6e;
    *(uint8_t*)0x7fff001fed6e = 0x5e;
    *(uint8_t*)0x7fff001fed6d = 0xc3;
    *(uint8_t*)0x7fff001fed6c = 0x4e;
    *(uint8_t*)0x7fff001fed6b = 0x43;
    *(uint8_t*)0x7fff001fed6a = 0xa;
    *(uint8_t*)0x7fff001fed69 = 0xda;
    *(uint64_t*)0x7fff001fed68 = v6088;

    // 0x141fd8e8c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xac;
    *(uint8_t*)0x7fff001fed76 = 0xbd;
    *(uint8_t*)0x7fff001fed75 = 0xde;
    *(uint8_t*)0x7fff001fed74 = 0xa6;
    *(uint8_t*)0x7fff001fed73 = 0xec;
    *(uint8_t*)0x7fff001fed72 = 0x28;
    *(uint8_t*)0x7fff001fed71 = 0x5c;
    *(uint64_t*)0x7fff001fed70 = v6168;

    // 0x141fd8ea6: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6207;

    // 0x141fd8ece: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x58;
    *(uint8_t*)0x7fff001fedf6 = 0xb5;
    *(uint8_t*)0x7fff001fedf5 = 0xd9;
    *(uint8_t*)0x7fff001fedf4 = 0x16;
    *(uint8_t*)0x7fff001fedf3 = 0x6c;
    *(uint8_t*)0x7fff001fedf2 = 0xa8;
    *(uint8_t*)0x7fff001fedf1 = 0xc2;
    *(uint64_t*)0x7fff001fedf0 = v5952;

    // 0x141fd8f0a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x47;
    *(uint8_t*)0x7fff001fed7e = 0xc6;
    *(uint8_t*)0x7fff001fed7d = 0x4e;
    *(uint8_t*)0x7fff001fed7c = 0x74;
    *(uint8_t*)0x7fff001fed7b = 0x53;
    *(uint8_t*)0x7fff001fed7a = 0x59;
    *(uint8_t*)0x7fff001fed79 = 0x9f;
    *(uint64_t*)0x7fff001fed78 = v6330;

    // 0x141fd8f23: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6354;

    // 0x141fd905d: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x6e;
    *(uint8_t*)0x7fff001fed46 = 0x1f;
    *(uint8_t*)0x7fff001fed45 = 0x5b;
    *(uint8_t*)0x7fff001fed44 = 0x61;
    *(uint8_t*)0x7fff001fed43 = 0x44;
    *(uint8_t*)0x7fff001fed42 = 0x3;
    *(uint8_t*)0x7fff001fed41 = 0xe8;
    *(uint64_t*)0x7fff001fed40 = v2897;

    // 0x141fd9077: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6763;

    // 0x141fd9090: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6791;

    // 0x141fd90c6: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t524;
    *(uint8_t*)0x7fff001fede6 = t525;
    *(uint8_t*)0x7fff001fede5 = t526;
    *(uint8_t*)0x7fff001fede4 = t527;
    *(uint8_t*)0x7fff001fede3 = t528;
    *(uint8_t*)0x7fff001fede2 = t529;
    *(uint8_t*)0x7fff001fede1 = t530;
    *(uint64_t*)0x7fff001fede0 = v6462;

    // 0x141fd915d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7045;

    // 0x141fd9172: cmp rdi, rcx
    *(bytes<0>*)<sym> = t531;

    // 0x141fd91be: cmp r11, rcx
    *(bytes<0>*)<sym> = t532;

    // 0x141fd91c5: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7162;

    // 0x141fd91f8: mov r8d, r12d
    *(bytes<0>*)<sym> = t533;

    // 0x141fd9210: cmp r11, rcx
    *(bytes<0>*)<sym> = t534;

    // 0x141fd921f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x58;
    *(uint8_t*)0x7fff001fee06 = 0xb5;
    *(uint8_t*)0x7fff001fee05 = 0xd9;
    *(uint8_t*)0x7fff001fee04 = 0x16;
    *(uint8_t*)0x7fff001fee03 = 0x6c;
    *(uint8_t*)0x7fff001fee02 = 0xa8;
    *(uint8_t*)0x7fff001fee01 = 0xc2;
    *(uint64_t*)0x7fff001fee00 = v7271;

    // 0x141fd9227: mov r12d, edi
    *(bytes<0>*)<sym> = t535;

    // 0x141fd922a: mov dword ptr [rbp - 0x80], edi
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = t535;

    // 0x141fd9298: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7422;

    // 0x141fd929f: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t536;
    *(uint8_t*)0x7fff001fedae = t537;
    *(uint8_t*)0x7fff001fedad = t538;
    *(uint8_t*)0x7fff001fedac = t539;
    *(uint8_t*)0x7fff001fedab = t540;
    *(uint8_t*)0x7fff001fedaa = t541;
    *(uint8_t*)0x7fff001feda9 = t542;
    *(uint64_t*)0x7fff001feda8 = v7446;

    // 0x141fd9347: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t543;
    *(uint8_t*)0x7fff001fed36 = t544;
    *(uint8_t*)0x7fff001fed35 = t545;
    *(uint8_t*)0x7fff001fed34 = t546;
    *(uint8_t*)0x7fff001fed33 = t547;
    *(uint8_t*)0x7fff001fed32 = t548;
    *(uint8_t*)0x7fff001fed31 = t549;
    *(uint64_t*)0x7fff001fed30 = v7705;

    // 0x141fd9370: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v7756;

    // 0x141fd937a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7776;

    // 0x141fd9386: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7803;

    // 0x141fd939b: mov ecx, edi
    *(bytes<0>*)<sym> = t550;

    // 0x141fd939d: and ecx, edx
    *(bytes<0>*)<sym> = t551;

    // 0x141fd939f: add ecx, ecx
    *(bytes<0>*)<sym> = t552;

    // 0x141fd93a1: lea esi, [rdi + rdx]
    *(bytes<0>*)<sym> = t553;

    // 0x141fd93aa: and esi, r9d
    *(bytes<0>*)<sym> = t554;

    // 0x141fd93ad: neg ecx
    *(bytes<0>*)<sym> = t555;

    // 0x141fd93af: lea r15d, [rdi + rcx]
    *(bytes<0>*)<sym> = t556;

    // 0x141fd93b3: add r15d, 0x1776ae29
    *(bytes<0>*)<sym> = t557;

    // 0x141fd93bd: and r15d, r9d
    *(bytes<0>*)<sym> = t558;

    // 0x141fd93ce: and r10d, 0x4d2bc4d0
    *(bytes<0>*)<sym> = t559;

    // 0x141fd93d7: cmp esi, edx
    *(bytes<0>*)<sym> = t560;

    // 0x141fd93df: cmp r15d, esi
    *(bytes<0>*)<sym> = t561;

    // 0x141fd93f4: mov qword ptr [rdx + rsi], rdi
    *(uint8_t*)0x7fff001fecf7 = t562;
    *(uint8_t*)0x7fff001fecf6 = t563;
    *(uint8_t*)0x7fff001fecf5 = t564;
    *(uint8_t*)0x7fff001fecf4 = t565;
    *(uint8_t*)0x7fff001fecf3 = t566;
    *(uint8_t*)0x7fff001fecf2 = t567;
    *(uint8_t*)0x7fff001fecf1 = t568;
    *(uint64_t*)0x7fff001fecf0 = v7724;

    // 0x141fd93f8: add r14d, ecx
    *(bytes<0>*)<sym> = t569;

    // 0x141fd9400: lea esi, [r14 + rdx]
    *(bytes<0>*)<sym> = t570;

    // 0x141fd9406: sub esi, r10d
    *(bytes<0>*)<sym> = t571;

    // 0x141fd9409: sub esi, r8d
    *(bytes<0>*)<sym> = t572;

    // 0x141fd9416: and ebx, r9d
    *(bytes<0>*)<sym> = t573;

    // 0x141fd9419: and r11d, r9d
    *(bytes<0>*)<sym> = t574;

    // 0x141fd9423: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = t575;

    // 0x141fd9431: cmp ebx, edx
    *(bytes<0>*)<sym> = t576;

    // 0x141fd9438: cmp r11d, ebx
    *(bytes<0>*)<sym> = t577;

    // 0x141fd9456: mov qword ptr [r11 + rdi], rbx
    *(uint8_t*)0x7fff001ff00f = 0x8c;
    *(uint8_t*)0x7fff001ff00e = 0x6;
    *(uint8_t*)0x7fff001ff00d = 0x26;
    *(uint8_t*)0x7fff001ff00c = 0xd6;
    *(uint8_t*)0x7fff001ff00b = 0x46;
    *(uint8_t*)0x7fff001ff00a = 0x2b;
    *(uint8_t*)0x7fff001ff009 = 0xe5;
    *(uint64_t*)0x7fff001ff008 = v8102;

    // 0x141fd945a: or r10d, r8d
    *(bytes<0>*)<sym> = t578;

    // 0x141fd945d: neg r10d
    *(bytes<0>*)<sym> = t579;

    // 0x141fd9460: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = t580;

    // 0x141fd947b: movzx ecx, dl
    *(bytes<0>*)<sym> = t581;
    *(bytes<0>*)<sym> = t582;

    // 0x141fd9499: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t583;
    *(uint8_t*)0x7fff001fed8e = t584;
    *(uint8_t*)0x7fff001fed8d = t585;
    *(uint8_t*)0x7fff001fed8c = t586;
    *(uint8_t*)0x7fff001fed8b = t587;
    *(uint8_t*)0x7fff001fed8a = t588;
    *(uint8_t*)0x7fff001fed89 = t589;
    *(uint64_t*)0x7fff001fed88 = v8202;

    // 0x141fd94c5: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t590;
    *(uint8_t*)0x7fff001fed86 = t591;
    *(uint8_t*)0x7fff001fed85 = t592;
    *(uint8_t*)0x7fff001fed84 = t593;
    *(uint8_t*)0x7fff001fed83 = t594;
    *(uint8_t*)0x7fff001fed82 = t595;
    *(uint8_t*)0x7fff001fed81 = t596;
    *(uint64_t*)0x7fff001fed80 = v8275;

    // 0x141fd9514: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8348;

    // 0x141fd9546: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8407;

    // 0x141fd9550: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v8433;

    // 0x141fd95c7: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t597;
    *(uint8_t*)0x7fff001fedde = t598;
    *(uint8_t*)0x7fff001feddd = t599;
    *(uint8_t*)0x7fff001feddc = t600;
    *(uint8_t*)0x7fff001feddb = t601;
    *(uint8_t*)0x7fff001fedda = t602;
    *(uint8_t*)0x7fff001fedd9 = t603;
    *(uint64_t*)0x7fff001fedd8 = v8575;

    // 0x141fd95dd: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v8600;

    // 0x141fd95f2: or eax, ecx
    *(bytes<0>*)<sym> = t604;

    // 0x141fd95f4: lea r12d, [r9 + rcx]
    *(bytes<0>*)<sym> = t605;

    // 0x141fd95fb: sub r12d, eax
    *(bytes<0>*)<sym> = t606;

    // 0x141fd9608: and edx, eax
    *(bytes<0>*)<sym> = t607;

    // 0x141fd960a: and r12d, eax
    *(bytes<0>*)<sym> = t608;

    // 0x141fd9626: lea ebx, [rcx + r13]
    *(bytes<0>*)<sym> = t609;

    // 0x141fd962a: or r13d, ecx
    *(bytes<0>*)<sym> = t609;

    // 0x141fd962f: cmp esi, edx
    *(bytes<0>*)<sym> = t610;

    // 0x141fd9637: cmp r12d, edx
    *(bytes<0>*)<sym> = t611;

    // 0x141fd963e: add ebx, eax
    *(bytes<0>*)<sym> = t612;

    // 0x141fd9642: and esi, edi
    *(bytes<0>*)<sym> = t613;

    // 0x141fd9644: sub ebx, r13d
    *(bytes<0>*)<sym> = t614;

    // 0x141fd9647: sub ebx, r8d
    *(bytes<0>*)<sym> = t615;

    // 0x141fd964a: and edi, ebx
    *(bytes<0>*)<sym> = t616;

    // 0x141fd9666: cmp r11d, esi
    *(bytes<0>*)<sym> = t617;

    // 0x141fd966d: add ecx, eax
    *(bytes<0>*)<sym> = t618;

    // 0x141fd966f: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t619;

    // 0x141fd967d: cmp edi, esi
    *(bytes<0>*)<sym> = t620;

    // 0x141fd9682: add r13d, r8d
    *(bytes<0>*)<sym> = t621;

    // 0x141fd9685: neg r13d
    *(bytes<0>*)<sym> = t622;

    // 0x141fd9688: test r13d, 0x1fffffff
    *(bytes<0>*)<sym> = t623;

    // 0x141fd96b2: movzx eax, r14b
    *(bytes<0>*)<sym> = t624;
    *(bytes<0>*)<sym> = t625;

    // 0x141fd9707: or esi, edi
    *(bytes<0>*)<sym> = t626;

    // 0x141fd9709: cmp rdx, rcx
    *(bytes<0>*)<sym> = t627;

    // 0x141fd970c: adc r11d, edi
    *(bytes<0>*)<sym> = t628;

    // 0x141fd9712: cmp rdx, rax
    *(bytes<0>*)<sym> = t629;

    // 0x141fd9715: sbb r11d, esi
    *(bytes<0>*)<sym> = t630;

    // 0x141fd9785: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x1;

    // 0x141fd979b: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x316c0000;

    // 0x141fd97a8: cmp r14d, edx
    *(bytes<0>*)<sym> = 0xce940000;

    // 0x141fd97b1: cmp edx, esi
    *(bytes<0>*)<sym> = 0x20000;

    // 0x141fd9812: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9502;

    // 0x141fd9951: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t631;
    *(uint8_t*)0x7fff001fed1e = t632;
    *(uint8_t*)0x7fff001fed1d = t633;
    *(uint8_t*)0x7fff001fed1c = t634;
    *(uint8_t*)0x7fff001fed1b = t635;
    *(uint8_t*)0x7fff001fed1a = t636;
    *(uint8_t*)0x7fff001fed19 = t637;
    *(uint64_t*)0x7fff001fed18 = v9830;

    // 0x141fd99ac: mov edx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t535;

    // 0x141fd9a12: mov qword ptr [rdx], r14
    *(uint8_t*)0x7fff001fee47 = t638;
    *(uint8_t*)0x7fff001fee46 = t639;
    *(uint8_t*)0x7fff001fee45 = t640;
    *(uint8_t*)0x7fff001fee44 = t641;
    *(uint8_t*)0x7fff001fee43 = t642;
    *(uint8_t*)0x7fff001fee42 = t643;
    *(uint8_t*)0x7fff001fee41 = t644;
    *(uint64_t*)0x7fff001fee40 = v10010;

    // 0x141fd9a1c: mov qword ptr [rdx + 8], r13
    *(uint8_t*)0x7fff001fee4f = t645;
    *(uint8_t*)0x7fff001fee4e = t646;
    *(uint8_t*)0x7fff001fee4d = t647;
    *(uint8_t*)0x7fff001fee4c = t648;
    *(uint8_t*)0x7fff001fee4b = t649;
    *(uint8_t*)0x7fff001fee4a = t650;
    *(uint8_t*)0x7fff001fee49 = t651;
    *(uint64_t*)0x7fff001fee48 = v10023;

    // 0x141fd9a27: mov qword ptr [rdx + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t652;
    *(uint8_t*)0x7fff001fee76 = t653;
    *(uint8_t*)0x7fff001fee75 = t654;
    *(uint8_t*)0x7fff001fee74 = t655;
    *(uint8_t*)0x7fff001fee73 = t656;
    *(uint8_t*)0x7fff001fee72 = t657;
    *(uint8_t*)0x7fff001fee71 = t658;
    *(uint64_t*)0x7fff001fee70 = v10036;

    // 0x141fd9a32: mov qword ptr [rdx + 0x48], r13
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v10049;

    // 0x141fd9a3a: mov qword ptr [rdx + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t659;
    *(uint8_t*)0x7fff001feece = t660;
    *(uint8_t*)0x7fff001feecd = t661;
    *(uint8_t*)0x7fff001feecc = t662;
    *(uint8_t*)0x7fff001feecb = t663;
    *(uint8_t*)0x7fff001feeca = t664;
    *(uint8_t*)0x7fff001feec9 = t665;
    *(uint64_t*)0x7fff001feec8 = v10062;

    // 0x141fd9a48: mov qword ptr [rdx + 0xa8], r13
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v10075;

    // 0x141fd9a4f: mov qword ptr [rdx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t666;
    *(uint8_t*)0x7fff001fef2e = t667;
    *(uint8_t*)0x7fff001fef2d = t668;
    *(uint8_t*)0x7fff001fef2c = t669;
    *(uint8_t*)0x7fff001fef2b = t670;
    *(uint8_t*)0x7fff001fef2a = t671;
    *(uint8_t*)0x7fff001fef29 = t672;
    *(uint64_t*)0x7fff001fef28 = v9472;

    // 0x141fd9a56: mov qword ptr [rdx + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x8c;
    *(uint8_t*)0x7fff001fef36 = 0x6;
    *(uint8_t*)0x7fff001fef35 = 0x26;
    *(uint8_t*)0x7fff001fef34 = 0xd6;
    *(uint8_t*)0x7fff001fef33 = 0x46;
    *(uint8_t*)0x7fff001fef32 = 0x2b;
    *(uint8_t*)0x7fff001fef31 = 0xe5;
    *(uint64_t*)0x7fff001fef30 = v9613;

    // 0x141fd9a5d: mov qword ptr [rdx + 0xf8], r12
    *(uint8_t*)0x7fff001fef3f = t673;
    *(uint8_t*)0x7fff001fef3e = t674;
    *(uint8_t*)0x7fff001fef3d = t675;
    *(uint8_t*)0x7fff001fef3c = t676;
    *(uint8_t*)0x7fff001fef3b = t677;
    *(uint8_t*)0x7fff001fef3a = t678;
    *(uint8_t*)0x7fff001fef39 = t679;
    *(uint64_t*)0x7fff001fef38 = v9633;

    // 0x141fd9a64: mov qword ptr [rdx + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t680;
    *(uint8_t*)0x7fff001fef46 = t681;
    *(uint8_t*)0x7fff001fef45 = t682;
    *(uint8_t*)0x7fff001fef44 = t683;
    *(uint8_t*)0x7fff001fef43 = t684;
    *(uint8_t*)0x7fff001fef42 = t685;
    *(uint8_t*)0x7fff001fef41 = t686;
    *(uint64_t*)0x7fff001fef40 = v9877;

    // 0x141fd9a6b: mov qword ptr [rdx + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t687;
    *(uint8_t*)0x7fff001fef66 = t688;
    *(uint8_t*)0x7fff001fef65 = t689;
    *(uint8_t*)0x7fff001fef64 = t690;
    *(uint8_t*)0x7fff001fef63 = t691;
    *(uint8_t*)0x7fff001fef62 = t692;
    *(uint8_t*)0x7fff001fef61 = t693;
    *(uint64_t*)0x7fff001fef60 = v9671;

    // 0x141fd9a72: mov qword ptr [rdx + 0x128], r11
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9749;

    // 0x141fd9a80: mov qword ptr [rdx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t694;
    *(uint8_t*)0x7fff001fef96 = t695;
    *(uint8_t*)0x7fff001fef95 = t696;
    *(uint8_t*)0x7fff001fef94 = t697;
    *(uint8_t*)0x7fff001fef93 = t698;
    *(uint8_t*)0x7fff001fef92 = t699;
    *(uint8_t*)0x7fff001fef91 = t700;
    *(uint64_t*)0x7fff001fef90 = v10154;

    // 0x141fd9a87: mov qword ptr [rdx + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t701;
    *(uint8_t*)0x7fff001fef9e = t702;
    *(uint8_t*)0x7fff001fef9d = t703;
    *(uint8_t*)0x7fff001fef9c = t704;
    *(uint8_t*)0x7fff001fef9b = t705;
    *(uint8_t*)0x7fff001fef9a = t706;
    *(uint8_t*)0x7fff001fef99 = t707;
    *(uint64_t*)0x7fff001fef98 = v9861;

    // 0x141fd9a8e: mov qword ptr [rdx + 0x168], rbx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9972;

    // 0x141fd9a95: mov qword ptr [rdx + 0x160], r15
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9970;

    // 0x141fd9afc: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t708;
    *(uint8_t*)0x7fff001fefb6 = t709;
    *(uint8_t*)0x7fff001fefb5 = t710;
    *(uint8_t*)0x7fff001fefb4 = t711;
    *(uint8_t*)0x7fff001fefb3 = t712;
    *(uint8_t*)0x7fff001fefb2 = t713;
    *(uint8_t*)0x7fff001fefb1 = t714;
    *(uint64_t*)0x7fff001fefb0 = v10317;

    // 0x140444e9a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x4e;
    *(uint64_t*)0x7fff001fee38 = 0x140444e9f;

    // 0x140444ea7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x4e;
    *(uint64_t*)0x7fff001feff8 = 0x140444eab;

    // 0x8c0626d6462bf8e4: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = 0xc8;
```
