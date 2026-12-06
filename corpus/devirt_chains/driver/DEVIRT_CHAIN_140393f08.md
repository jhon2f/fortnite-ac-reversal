# Devirtualized pseudocode — chain driver_140393f08

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140393f08` |
| seed | `0x2bf6259cd33454c0` |
| insns_emulated | `4417` |
| expected_insns | `1339` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7ef24d32e412f73e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1591 |
| raw mem_writes | 8674 |
| stmts after lifting | 5587 |
| constant-only writes before fold | 3386 |
| constant-only writes after fold  | 3386 |
| byte-stores coalesced | 415 |
| stmts killed by DCE | 2494 |
| CSE duplicate RHS avoided | 85 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.65 |

## Final register state (meta.final_regs)

```
   rax = 0x107df725c1f9f68a
   rcx = 0xcfa930bc9245252e
   rdx = 0x0
   r12 = 0x7fff001feec4
   r13 = 0x2000000
   rsp = 0x7fff001fedf8
   rip = 0x7ef24d32e412f740
```

## CSE common sub-expressions

```
    t1 = (v3341 + v3333)
    t2 = (v3333 + v2055)
    t3 = (v4024 - v4026)
    t4 = (v4028 + v4064)
    t5 = (v4097 + v4026)
    t6 = (v4652 ^ v4648)
    t7 = (v4654 * v4648)
    t8 = (v4665 >> 0x3c)
    t9 = (v4674 >> 0x20)
   t10 = (v4676 >> (zext<64>(extract<7:0>(v4667)) & 0x3f))
   t11 = (v4683 ^ v4661)
   t12 = (v4709 * v4648)
   t13 = (v4724 ^ v4722)
   t14 = (v4726 * v4722)
   t15 = (v4737 >> 0x3c)
   t16 = (v4746 >> 0x20)
   t17 = (v4748 >> (zext<64>(extract<7:0>(v4739)) & 0x3f))
   t18 = (v4755 ^ v4733)
   t19 = (v4771 ^ v4769)
   t20 = (v4773 * v4769)
   t21 = (v4784 >> 0x3c)
   t22 = (v4793 >> 0x20)
   t23 = (v4795 >> (zext<64>(extract<7:0>(v4786)) & 0x3f))
   t24 = (v4762 * v4722)
   t25 = (v4802 ^ v4780)
   t26 = (v4813 * v4769)
   t27 = (v4839 ^ v4809)
   t28 = (v4859 + v4841)
   t29 = (v4820 ^ v4809)
   t30 = concat(0x0, ((v4891 == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v4895)
   t32 = (v4907 ^ v4905)
   t33 = (v4911 * v4905)
   t34 = (v4922 >> 0x3c)
   t35 = (v4931 >> 0x20)
   t36 = (v4933 >> (zext<64>(extract<7:0>(v4924)) & 0x3f))
   t37 = (v4940 ^ v4918)
   t38 = (v4953 * v4905)
   t39 = (v4960 ^ v4809)
   t40 = concat(extract<63:8>(v4650), ((v4979 == 1) ? 0x1 : 0x0))
   t41 = (v4909 ^ v4987)
   t42 = (v4989 * v4987)
   t43 = (v5000 >> 0x3c)
   t44 = (v5009 >> 0x20)
   t45 = (v5011 >> (zext<64>(extract<7:0>(v5002)) & 0x3f))
   t46 = (v5018 ^ v4996)
   t47 = (v5048 * v4987)
   t48 = (v5055 ^ v4809)
   t49 = concat(extract<63:8>(v4650), (((v4979 == 1) ? 0x1 : 0x0) & ((v4891 == 1) ? 0x1 : 0x0)))
   t50 = concat(0x0, ((v5088 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v5092)
   t52 = zext<?>(v5372)
   t53 = zext<?>(v5375)
   t54 = (v4861 * v5376)
   t55 = (v5429 - v5394)
   t56 = (v5549 - v5541)
   t57 = (v5559 + v5551)
   t58 = (v5577 ^ v5573)
   t59 = (v5579 * v5573)
   t60 = (v5590 >> 0x3c)
   t61 = (v5599 >> 0x20)
   t62 = (v5601 >> (zext<64>(extract<7:0>(v5592)) & 0x3f))
   t63 = (v5608 ^ v5586)
   t64 = (v5623 * v5573)
   t65 = (v5636 ^ v5634)
   t66 = (v5638 * v5634)
   t67 = (v5649 >> 0x3c)
   t68 = (v5658 >> 0x20)
   t69 = (v5660 >> (zext<64>(extract<7:0>(v5651)) & 0x3f))
   t70 = (v5667 ^ v5645)
   t71 = (v5674 * v5634)
   t72 = (v5694 - v5615)
   t73 = (v5630 ^ v5681)
   t74 = concat(0x16ba88e8ac130c, ((v5747 == 1) ? 0x1 : 0x0))
   t75 = (v5757 ^ v5755)
   t76 = (v5759 * v5755)
   t77 = (v5770 >> 0x3c)
   t78 = (v5779 >> 0x20)
   t79 = (v5781 >> (zext<64>(extract<7:0>(v5772)) & 0x3f))
   t80 = (v5788 ^ v5766)
   t81 = (v5818 * v5755)
   t82 = (v5825 ^ v5681)
   t83 = concat(0x0, ((v5844 == 1) ? 0x1 : 0x0))
   t84 = (v5854 ^ v5852)
   t85 = (v5856 * v5852)
   t86 = (v5867 >> 0x3c)
   t87 = (v5876 >> 0x20)
   t88 = (v5878 >> (zext<64>(extract<7:0>(v5869)) & 0x3f))
   t89 = (v5885 ^ v5863)
   t90 = (v5892 * v5852)
   t91 = concat(0x0, (((v5844 == 1) ? 0x1 : 0x0) & ((v5747 == 1) ? 0x1 : 0x0)))
   t92 = (v5899 ^ v5681)
   t93 = concat(0x16ba88e8ac130c, ((v5925 == 1) ? 0x1 : 0x0))
   t94 = (v5937 ^ v5933)
   t95 = (v5939 * v5933)
   t96 = (v5950 >> 0x3c)
   t97 = (v5959 >> 0x20)
   t98 = (v5961 >> (zext<64>(extract<7:0>(v5952)) & 0x3f))
   t99 = (v5968 ^ v5946)
  t100 = (v5984 ^ v5982)
  t101 = (v5986 * v5982)
  t102 = (v5997 >> 0x3c)
  t103 = (v6006 >> 0x20)
  t104 = (v6008 >> (zext<64>(extract<7:0>(v5999)) & 0x3f))
  t105 = (v5975 * v5933)
  t106 = (v6015 ^ v5993)
  t107 = (v6026 * v5982)
  t108 = concat(0x0, ((((v5844 == 1) ? 0x1 : 0x0) & ((v5747 == 1) ? 0x1 : 0x0)) & ((v5925 == 1) ? 0x1 : 0x0)))
  t109 = (v6033 ^ v6022)
  t110 = concat(extract<63:8>(v6044), ((v6059 == 1) ? 0x1 : 0x0))
  t111 = (v6069 ^ v6067)
  t112 = (v6071 * v6067)
  t113 = (v6082 >> 0x3c)
  t114 = (v6091 >> 0x20)
  t115 = (v6093 >> (zext<64>(extract<7:0>(v6084)) & 0x3f))
  t116 = (v6100 ^ v6078)
  t117 = (v6124 * v6067)
  t118 = (v6131 ^ v6022)
  t119 = concat(0x41fa000d87c320, ((v6150 == 1) ? 0x1 : 0x0))
  t120 = (v6154 ^ v6175)
  t121 = (v6177 * v6175)
  t122 = (v6188 >> 0x3c)
  t123 = (v6197 >> 0x20)
  t124 = (v6199 >> (zext<64>(extract<7:0>(v6190)) & 0x3f))
  t125 = (v6206 ^ v6184)
  t126 = (v6213 * v6175)
  t127 = (v6220 ^ v6022)
  t128 = concat(0x41fa000d87c320, (((v6150 == 1) ? 0x1 : 0x0) & ((v6059 == 1) ? 0x1 : 0x0)))
  t129 = concat(extract<63:8>(v6044), ((v6246 == 1) ? 0x1 : 0x0))
  t130 = (v5575 ^ v6254)
  t131 = (v6256 * v6254)
  t132 = (v6267 >> 0x3c)
  t133 = (v6276 >> 0x20)
  t134 = (v6278 >> (zext<64>(extract<7:0>(v6269)) & 0x3f))
  t135 = (v6285 ^ v6263)
  t136 = (v6292 * v6254)
  t137 = (v6299 ^ v5681)
  t138 = (v6321 - v5615)
  t139 = (v6341 + v6333)
  t140 = concat(0x41fa000d87c320, ((((v6150 == 1) ? 0x1 : 0x0) & ((v6059 == 1) ? 0x1 : 0x0)) & ((v6246 == 1) ? 0x1 : 0x0)))
  t141 = concat(0x41fa000d87c320, (((((v6150 == 1) ? 0x1 : 0x0) & ((v6059 == 1) ? 0x1 : 0x0)) & ((v6246 == 1) ? 0x1 : 0x0)) | ((((v5844 == 1) ? 0x1 : 0x0) & ((v5747 == 1) ? 0x1 : 0x0)) & ((v5925 == 1) ? 0x1 : 0x0))))
  t142 = zext<?>(v6476)
  t143 = (v6533 - v6514)
  t144 = concat(extract<63:8>(v6263), 0x0)
  t145 = (v6815 - v5615)
  t146 = (v6849 + v6841)
  t147 = (v6859 + v3381)
  t148 = zext<?>(v6879)
  t149 = concat(extract<63:8>(v6880), 0x0)
  t150 = (v6943 & v6939)
  t151 = (v6945 + v6945)
  t152 = (v6939 + v6941)
  t153 = (v6960 - v6952)
  t154 = (v6980 & v6978)
  t155 = (v6968 & v6978)
  t156 = (v6970 & v6978)
  t157 = (v7020 - v7016)
  t158 = (v7022 + v7030)
  t159 = (v7032 * v7034)
  t160 = (v7040 >> 0x25)
  t161 = (v6941 >> 0x24)
  t162 = zext<?>(v7056)
  t163 = concat(0x0, (((~(v7073) & ~(v7077)) == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v7081)
  t165 = zext<?>(v7144)
  t166 = zext<?>(v7153)
  t167 = zext<?>(v7162)
  t168 = (v7163 << 0x25)
  t169 = (v7171 + v6996)
  t170 = (v7186 * v7018)
  t171 = (v7030 - v7036)
  t172 = (v7188 + v7192)
  t173 = (v7200 - v7014)
  t174 = (v7208 - v7007)
  t175 = (v7178 + v7192)
  t176 = (v7224 - v7016)
  t177 = (v7022 + v7192)
  t178 = (v7192 - v7016)
  t179 = (v7036 + v7016)
  t180 = (v7414 + v7406)
  t181 = (v7485 * v3343)
  t182 = (v7496 - v7492)
  t183 = (v7492 + v3562)
  t184 = (v7601 ^ v7597)
  t185 = (v7603 * v7597)
  t186 = (v7614 >> 0x3c)
  t187 = (v7623 >> 0x20)
  t188 = (v7625 >> (zext<64>(extract<7:0>(v7616)) & 0x3f))
  t189 = (v7632 ^ v7610)
  t190 = (v7645 * v7597)
  t191 = (v7658 ^ v7656)
  t192 = (v7660 * v7656)
  t193 = (v7671 >> 0x3c)
  t194 = (v7680 >> 0x20)
  t195 = (v7682 >> (zext<64>(extract<7:0>(v7673)) & 0x3f))
  t196 = (v7689 ^ v7667)
  t197 = (v7696 * v7656)
  t198 = (v7703 ^ v7652)
  t199 = (v7714 ^ v7707)
  t200 = (v7716 * v7723)
  t201 = (v7729 + v7735)
  t202 = (v7771 + v7763)
  t203 = zext<?>(v7859)
  t204 = zext<?>(v7867)
  t205 = zext<?>(v7880)
  t206 = zext<?>(v7885)
  t207 = zext<?>(v7893)
  t208 = (v7908 >> 0x15)
  t209 = zext<?>(v7917)
  t210 = zext<?>(v7920)
  t211 = zext<?>(v7937)
  t212 = zext<?>(v7940)
  t213 = concat(0x0, (((~(v7974) & ~(v7978)) == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v8007)
  t215 = (v8008 << 0x15)
  t216 = zext<?>(v8034)
  t217 = zext<?>(v8042)
  t218 = (v7857 >> 0x2a)
  t219 = zext<?>(v8057)
  t220 = zext<?>(v8060)
  t221 = zext<?>(v8082)
  t222 = zext<?>(v8085)
  t223 = concat(0x0, (((~(v8183) & ~(v8187)) == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v8191)
  t225 = zext<?>(v8194)
  t226 = zext<?>(v8203)
  t227 = concat(0x0, ((v8224 == 1) ? 0x1 : 0x0))
  t228 = (v8025 & v8228)
  t229 = zext<?>(v8237)
  t230 = zext<?>(v8240)
  t231 = zext<?>(v8248)
  t232 = zext<?>(v8268)
  t233 = zext<?>(v8284)
  t234 = zext<?>(v8293)
  t235 = (v8285 << 0x2a)
  t236 = (v8230 | v8308)
  t237 = (v8331 >> 0x3f)
  t238 = zext<?>(v8340)
  t239 = concat(extract<63:8>(v8341), extract<7:0>(v8333))
  t240 = concat(extract<63:8>(v8350), (extract<7:0>(v8350) ^ extract<7:0>(v8333)))
  t241 = concat(0x0, (extract<7:0>(v8350) ^ extract<7:0>(v8333)))
  t242 = (0xee4aa + (v8434 + v8436))
  t243 = concat(0x7fff001fee, (((~(v8428) & ~(v8432)) == 1) ? 0x1 : 0x0))
  t244 = concat(0x0, (((v8224 == 1) ? 0x1 : 0x0) & v7986))
  t245 = concat(0x0, ((((~(v8183) & ~(v8187)) == 1) ? 0x1 : 0x0) | (((v8224 == 1) ? 0x1 : 0x0) & v7986)))
  t246 = zext<?>(v8519)
  t247 = zext<?>(v8528)
  t248 = concat(extract<63:8>(v8477), ((v8542 == 1) ? 0x1 : 0x0))
  t249 = concat(extract<63:8>(v8477), (((v8542 == 1) ? 0x1 : 0x0) & ((((~(v8183) & ~(v8187)) == 1) ? 0x1 : 0x0) | (((v8224 == 1) ? 0x1 : 0x0) & v7986))))
  t250 = concat(extract<63:8>(v8477), ((((v8542 == 1) ? 0x1 : 0x0) & ((((~(v8183) & ~(v8187)) == 1) ? 0x1 : 0x0) | (((v8224 == 1) ? 0x1 : 0x0) & v7986))) | (((~(v8428) & ~(v8432)) == 1) ? 0x1 : 0x0)))
  t251 = concat(extract<63:8>(v8477), (((((v8542 == 1) ? 0x1 : 0x0) & ((((~(v8183) & ~(v8187)) == 1) ? 0x1 : 0x0) | (((v8224 == 1) ? 0x1 : 0x0) & v7986))) | (((~(v8428) & ~(v8432)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8350) ^ extract<7:0>(v8333))))
  t252 = zext<?>(v8568)
  t253 = (v8569 << 0x3f)
  t254 = ((extract<0:0>((v8315 >> 0x3f)) == 0) ? v8315 : (v8315 & (v8315 - 0x8000000000000000)))
  t255 = (v8579 - v8581)
  t256 = (v8583 + v8571)
  t257 = (v8640 * v7467)
  t258 = (v8680 - v8648)
  t259 = (v8688 - v8648)
  t260 = (v8648 + v4137)
  t261 = (v8787 * v8767)
  t262 = zext<?>(v8947)
  t263 = concat(extract<63:8>(v8948), (((v5088 == 1) ? 0x1 : 0x0) & ((v4979 == 1) ? 0x1 : 0x0)))
  t264 = zext<?>(v8958)
  t265 = zext<?>(v8961)
  t266 = zext<?>(v8964)
  t267 = concat(extract<63:8>(v8959), ((v6059 == 1) ? 0x1 : 0x0))
  t268 = concat(extract<63:8>(v8959), (((v6059 == 1) ? 0x1 : 0x0) & ((v6246 == 1) ? 0x1 : 0x0)))
  t269 = concat(extract<63:8>(v8959), ((((v6059 == 1) ? 0x1 : 0x0) & ((v6246 == 1) ? 0x1 : 0x0)) & ((v6150 == 1) ? 0x1 : 0x0)))
  t270 = zext<?>(v8988)
  t271 = concat(extract<63:8>(v8959), ((v5747 == 1) ? 0x1 : 0x0))
  t272 = concat(extract<63:8>(v8959), (((v5747 == 1) ? 0x1 : 0x0) & ((v5925 == 1) ? 0x1 : 0x0)))
  t273 = concat(extract<63:8>(v8959), ((((v5747 == 1) ? 0x1 : 0x0) & ((v5925 == 1) ? 0x1 : 0x0)) & ((v5844 == 1) ? 0x1 : 0x0)))
  t274 = concat(extract<63:8>(v8959), (((((v5747 == 1) ? 0x1 : 0x0) & ((v5925 == 1) ? 0x1 : 0x0)) & ((v5844 == 1) ? 0x1 : 0x0)) | ((((v6059 == 1) ? 0x1 : 0x0) & ((v6246 == 1) ? 0x1 : 0x0)) & ((v6150 == 1) ? 0x1 : 0x0))))
  t275 = zext<?>(v9015)
  t276 = (v9089 * v8898)
  t277 = extract<127:64>((zext<?>(v9089) * 0xffffffffffffffff))
  t278 = (v8910 * v9082)
  t279 = (v9100 + v9092)
  t280 = (v9091 + v8894)
  t281 = ((v9102 + v8906) + zext<?>(v9112))
  t282 = (v9150 - v9148)
  t283 = (v9160 * v9164)
  t284 = (v9148 + v9166)
  t285 = (v9178 - v9170)
  t286 = (v9162 - v9202)
  t287 = (v9218 * v9164)
  t288 = (v9226 + v9220)
  t289 = (v9248 + v9240)
  t290 = (v8434 + v9262)
  t291 = -(v9293)
  t292 = (v9336 - v9334)
  t293 = (v9346 + v9338)
  t294 = (v9368 - v9360)
  t295 = (v9382 - v9360)
  t296 = (v9402 + v9400)
  t297 = (v9416 - v9360)
  t298 = (v9444 + v9442)
  t299 = (v9360 + v3381)
  t300 = (v9478 + v9470)
  t301 = (v9511 * v9224)
  t302 = (v9525 + v9517)
  t303 = (v9547 + v9539)
  t304 = (v9513 + v2794)
  t305 = (v9609 + v9601)
  t306 = (v9611 + v8438)
  t307 = zext<?>(v9709)
  t308 = zext<?>(v10436)
  t309 = zext<?>(v10513)
  t310 = zext<?>(v10590)
  t311 = zext<?>(v10743)
  t312 = zext<?>(v10972)
  t313 = zext<?>(v11011)
  t314 = zext<?>(v11088)
  t315 = zext<?>(v11203)
  t316 = zext<?>(v11242)
  t317 = zext<?>(v11281)
  t318 = (v11636 ^ v11622)
  t319 = zext<?>(v11863)
  t320 = zext<?>(v12742)
  t321 = zext<?>(v12895)
  t322 = zext<?>(v13124)
  t323 = zext<?>(v13163)
  t324 = zext<?>(v13354)
  t325 = zext<?>(v13393)
  t326 = zext<?>(v13432)
  t327 = (v13742 ^ v13590)
  t328 = (v13808 ^ v13590)
  t329 = (v13847 ^ v13590)
  t330 = zext<?>(v13997)
  t331 = (v14072 * v14070)
  t332 = (v14078 >> 0x20)
  t333 = (v14087 >> 0x3c)
  t334 = (v14080 >> (zext<64>(extract<7:0>(v14089)) & 0x3f))
  t335 = (v14096 ^ v14074)
  t336 = (v14103 * v14070)
  t337 = (v14110 ^ v14068)
  t338 = (v14121 * v14114)
  t339 = (v14127 ^ v14068)
  t340 = (v14129 ^ v14123)
  t341 = (v14143 * v14114)
  t342 = (v14149 ^ v14145)
  t343 = (v14158 * v14114)
  t344 = (v14164 - v14160)
  t345 = extract<63:56>(v2048)
  t346 = extract<55:48>(v2048)
  t347 = extract<47:40>(v2048)
  t348 = extract<39:32>(v2048)
  t349 = extract<31:24>(v2048)
  t350 = extract<23:16>(v2048)
  t351 = extract<15:8>(v2048)
  t352 = extract<63:56>(v2050)
  t353 = extract<55:48>(v2050)
  t354 = extract<47:40>(v2050)
  t355 = extract<39:32>(v2050)
  t356 = extract<31:24>(v2050)
  t357 = extract<23:16>(v2050)
  t358 = extract<15:8>(v2050)
  t359 = extract<63:56>(v2054)
  t360 = extract<55:48>(v2054)
  t361 = extract<47:40>(v2054)
  t362 = extract<39:32>(v2054)
  t363 = extract<31:24>(v2054)
  t364 = extract<23:16>(v2054)
  t365 = extract<15:8>(v2054)
  t366 = extract<63:56>(v2058)
  t367 = extract<55:48>(v2058)
  t368 = extract<47:40>(v2058)
  t369 = extract<39:32>(v2058)
  t370 = extract<31:24>(v2058)
  t371 = extract<23:16>(v2058)
  t372 = extract<15:8>(v2058)
  t373 = extract<63:56>(v2056)
  t374 = extract<55:48>(v2056)
  t375 = extract<47:40>(v2056)
  t376 = extract<39:32>(v2056)
  t377 = extract<31:24>(v2056)
  t378 = extract<23:16>(v2056)
  t379 = extract<15:8>(v2056)
  t380 = extract<63:56>(v2051)
  t381 = extract<55:48>(v2051)
  t382 = extract<47:40>(v2051)
  t383 = extract<39:32>(v2051)
  t384 = extract<31:24>(v2051)
  t385 = extract<23:16>(v2051)
  t386 = extract<15:8>(v2051)
  t387 = extract<63:56>(v2053)
  t388 = extract<55:48>(v2053)
  t389 = extract<47:40>(v2053)
  t390 = extract<39:32>(v2053)
  t391 = extract<31:24>(v2053)
  t392 = extract<23:16>(v2053)
  t393 = extract<15:8>(v2053)
  t394 = extract<63:56>(v2055)
  t395 = extract<55:48>(v2055)
  t396 = extract<47:40>(v2055)
  t397 = extract<39:32>(v2055)
  t398 = extract<31:24>(v2055)
  t399 = extract<23:16>(v2055)
  t400 = extract<15:8>(v2055)
  t401 = extract<63:56>(v2057)
  t402 = extract<55:48>(v2057)
  t403 = extract<47:40>(v2057)
  t404 = extract<39:32>(v2057)
  t405 = extract<31:24>(v2057)
  t406 = extract<23:16>(v2057)
  t407 = extract<15:8>(v2057)
  t408 = extract<63:56>(v2403)
  t409 = extract<55:48>(v2403)
  t410 = extract<47:40>(v2403)
  t411 = extract<39:32>(v2403)
  t412 = extract<31:24>(v2403)
  t413 = extract<23:16>(v2403)
  t414 = extract<15:8>(v2403)
  t415 = extract<63:56>(v2059)
  t416 = extract<55:48>(v2059)
  t417 = extract<47:40>(v2059)
  t418 = extract<39:32>(v2059)
  t419 = extract<31:24>(v2059)
  t420 = extract<23:16>(v2059)
  t421 = extract<15:8>(v2059)
  t422 = extract<63:56>(v2049)
  t423 = extract<55:48>(v2049)
  t424 = extract<47:40>(v2049)
  t425 = extract<39:32>(v2049)
  t426 = extract<31:24>(v2049)
  t427 = extract<23:16>(v2049)
  t428 = extract<15:8>(v2049)
  t429 = extract<63:56>(v3343)
  t430 = extract<55:48>(v3343)
  t431 = extract<47:40>(v3343)
  t432 = extract<39:32>(v3343)
  t433 = extract<31:24>(v3343)
  t434 = extract<23:16>(v3343)
  t435 = extract<15:8>(v3343)
  t436 = extract<63:56>(v3362)
  t437 = extract<55:48>(v3362)
  t438 = extract<47:40>(v3362)
  t439 = extract<39:32>(v3362)
  t440 = extract<31:24>(v3362)
  t441 = extract<23:16>(v3362)
  t442 = extract<15:8>(v3362)
  t443 = extract<63:56>(v3394)
  t444 = extract<55:48>(v3394)
  t445 = extract<47:40>(v3394)
  t446 = extract<39:32>(v3394)
  t447 = extract<31:24>(v3394)
  t448 = extract<23:16>(v3394)
  t449 = extract<15:8>(v3394)
  t450 = extract<63:56>(v3409)
  t451 = extract<55:48>(v3409)
  t452 = extract<47:40>(v3409)
  t453 = extract<39:32>(v3409)
  t454 = extract<31:24>(v3409)
  t455 = extract<23:16>(v3409)
  t456 = extract<15:8>(v3409)
  t457 = extract<63:56>(v3422)
  t458 = extract<55:48>(v3422)
  t459 = extract<47:40>(v3422)
  t460 = extract<39:32>(v3422)
  t461 = extract<31:24>(v3422)
  t462 = extract<23:16>(v3422)
  t463 = extract<15:8>(v3422)
  t464 = extract<63:56>(v3435)
  t465 = extract<55:48>(v3435)
  t466 = extract<47:40>(v3435)
  t467 = extract<39:32>(v3435)
  t468 = extract<31:24>(v3435)
  t469 = extract<23:16>(v3435)
  t470 = extract<15:8>(v3435)
  t471 = extract<63:56>(v3448)
  t472 = extract<55:48>(v3448)
  t473 = extract<47:40>(v3448)
  t474 = extract<39:32>(v3448)
  t475 = extract<31:24>(v3448)
  t476 = extract<23:16>(v3448)
  t477 = extract<15:8>(v3448)
  t478 = extract<63:56>(v3461)
  t479 = extract<55:48>(v3461)
  t480 = extract<47:40>(v3461)
  t481 = extract<39:32>(v3461)
  t482 = extract<31:24>(v3461)
  t483 = extract<23:16>(v3461)
  t484 = extract<15:8>(v3461)
  t485 = extract<63:56>(v3474)
  t486 = extract<55:48>(v3474)
  t487 = extract<47:40>(v3474)
  t488 = extract<39:32>(v3474)
  t489 = extract<31:24>(v3474)
  t490 = extract<23:16>(v3474)
  t491 = extract<15:8>(v3474)
  t492 = extract<63:56>(v3487)
  t493 = extract<55:48>(v3487)
  t494 = extract<47:40>(v3487)
  t495 = extract<39:32>(v3487)
  t496 = extract<31:24>(v3487)
  t497 = extract<23:16>(v3487)
  t498 = extract<15:8>(v3487)
  t499 = extract<63:56>(v3526)
  t500 = extract<55:48>(v3526)
  t501 = extract<47:40>(v3526)
  t502 = extract<39:32>(v3526)
  t503 = extract<31:24>(v3526)
  t504 = extract<23:16>(v3526)
  t505 = extract<15:8>(v3526)
  t506 = extract<63:56>(v4489)
  t507 = extract<55:48>(v4489)
  t508 = extract<47:40>(v4489)
  t509 = extract<39:32>(v4489)
  t510 = extract<31:24>(v4489)
  t511 = extract<23:16>(v4489)
  t512 = extract<15:8>(v4489)
  t513 = extract<63:56>(v4841)
  t514 = extract<55:48>(v4841)
  t515 = extract<47:40>(v4841)
  t516 = extract<39:32>(v4841)
  t517 = extract<31:24>(v4841)
  t518 = extract<23:16>(v4841)
  t519 = extract<15:8>(v4841)
  t520 = (v4869 - v4876)
  t521 = extract<31:0>(v4893)
  t522 = (v4964 - v4971)
  t523 = ((v4979 == 1) ? 0x1 : 0x0)
  t524 = (v5059 - v5073)
  t525 = extract<31:0>(v5090)
  t526 = ((v5088 == 1) ? 0x1 : 0x0)
  t527 = (((v4979 == 1) ? 0x1 : 0x0) & ((v4891 == 1) ? 0x1 : 0x0))
  t528 = zext<?>(v5371)
  t529 = (v5372 & v5092)
  t530 = extract<63:56>(v5376)
  t531 = extract<55:48>(v5376)
  t532 = extract<47:40>(v5376)
  t533 = extract<39:32>(v5376)
  t534 = extract<31:24>(v5375)
  t535 = extract<23:16>(v5375)
  t536 = extract<15:8>(v5375)
  t537 = (v5732 - v5739)
  t538 = (v5829 - v5836)
  t539 = (v5910 - v5917)
  t540 = ((v5925 == 1) ? 0x1 : 0x0)
  t541 = (v6044 - v6051)
  t542 = ((v6059 == 1) ? 0x1 : 0x0)
  t543 = extract<63:56>(v6109)
  t544 = extract<55:48>(v6109)
  t545 = extract<47:40>(v6109)
  t546 = extract<39:32>(v6109)
  t547 = extract<31:24>(v6109)
  t548 = extract<23:16>(v6109)
  t549 = extract<15:8>(v6109)
  t550 = (v6135 - v6142)
  t551 = extract<63:56>(v6152)
  t552 = extract<55:48>(v6152)
  t553 = extract<47:40>(v6152)
  t554 = extract<39:32>(v6152)
  t555 = extract<31:24>(v6152)
  t556 = extract<23:16>(v6152)
  t557 = extract<15:8>(v6152)
  t558 = ((v6150 == 1) ? 0x1 : 0x0)
  t559 = (v6224 - v6238)
  t560 = ((v6246 == 1) ? 0x1 : 0x0)
  t561 = extract<63:56>(v6303)
  t562 = extract<55:48>(v6303)
  t563 = extract<47:40>(v6303)
  t564 = extract<39:32>(v6303)
  t565 = extract<31:24>(v6303)
  t566 = extract<23:16>(v6303)
  t567 = extract<15:8>(v6303)
  t568 = (((((v6150 == 1) ? 0x1 : 0x0) & ((v6059 == 1) ? 0x1 : 0x0)) & ((v6246 == 1) ? 0x1 : 0x0)) | ((((v5844 == 1) ? 0x1 : 0x0) & ((v5747 == 1) ? 0x1 : 0x0)) & ((v5925 == 1) ? 0x1 : 0x0)))
  t569 = zext<?>(v6475)
  t570 = extract<63:56>(v6514)
  t571 = extract<55:48>(v6514)
  t572 = extract<47:40>(v6514)
  t573 = extract<39:32>(v6514)
  t574 = extract<31:24>(v6514)
  t575 = extract<23:16>(v6514)
  t576 = extract<15:8>(v6514)
  t577 = extract<31:0>(v6651)
  t578 = extract<63:56>(v6920)
  t579 = extract<55:48>(v6920)
  t580 = extract<47:40>(v6920)
  t581 = extract<39:32>(v6920)
  t582 = extract<31:24>(v6920)
  t583 = extract<23:16>(v6920)
  t584 = extract<15:8>(v6920)
  t585 = (extract<31:0>(v7049) & 0x54f99e0)
  t586 = (v6996 - v6989)
  t587 = (extract<31:0>(v7079) | v7056)
  t588 = (v6989 - v6982)
  t589 = (extract<31:0>(v7042) + zext<?>(v7091))
  t590 = (v7144 - v7081)
  t591 = (v7153 + 0x6a7ccf0)
  t592 = extract<63:56>(v7439)
  t593 = extract<55:48>(v7439)
  t594 = extract<47:40>(v7439)
  t595 = extract<39:32>(v7439)
  t596 = extract<31:24>(v7439)
  t597 = extract<23:16>(v7439)
  t598 = extract<15:8>(v7439)
  t599 = extract<63:56>(v7467)
  t600 = extract<55:48>(v7467)
  t601 = extract<47:40>(v7467)
  t602 = extract<39:32>(v7467)
  t603 = extract<63:56>(v7531)
  t604 = extract<55:48>(v7531)
  t605 = extract<47:40>(v7531)
  t606 = extract<39:32>(v7531)
  t607 = extract<31:24>(v7531)
  t608 = extract<23:16>(v7531)
  t609 = extract<15:8>(v7531)
  t610 = extract<31:0>(v7857)
  t611 = (v7880 & 0x1fffff)
  t612 = (v7867 & 0x1fffff)
  t613 = extract<31:0>(v7910)
  t614 = (v7917 & 0x1fffff)
  t615 = -(v7893)
  t616 = extract<31:0>(v7980)
  t617 = -(extract<31:0>(v7980))
  t618 = (v7937 & 0x1fffff)
  t619 = (v8007 & 0x1fffff)
  t620 = extract<31:0>(v8050)
  t621 = (v8057 & 0x1fffff)
  t622 = extract<31:24>(v8060)
  t623 = extract<23:16>(v8060)
  t624 = extract<15:8>(v8060)
  t625 = (v8042 - v8034)
  t626 = (v7940 + v8191)
  t627 = -(v8194)
  t628 = (v8203 & 0x1fffff)
  t629 = extract<31:0>(v8226)
  t630 = (v8237 & v8191)
  t631 = (v8240 | extract<31:0>(v8189))
  t632 = (v8082 & 0x1fffff)
  t633 = -(v8248)
  t634 = (0x1fffff & v8284)
  t635 = extract<31:24>(v8293)
  t636 = extract<23:16>(v8293)
  t637 = extract<15:8>(v8293)
  t638 = extract<31:0>(v8333)
  t639 = (v8293 - v8268)
  t640 = extract<63:56>(v8438)
  t641 = extract<55:48>(v8438)
  t642 = extract<47:40>(v8438)
  t643 = extract<39:32>(v8438)
  t644 = extract<31:24>(v8438)
  t645 = extract<23:16>(v8438)
  t646 = extract<15:8>(v8438)
  t647 = extract<63:56>(v8464)
  t648 = extract<55:48>(v8464)
  t649 = extract<47:40>(v8464)
  t650 = extract<39:32>(v8464)
  t651 = extract<31:24>(v8464)
  t652 = extract<23:16>(v8464)
  t653 = extract<15:8>(v8464)
  t654 = extract<63:56>(v8477)
  t655 = extract<55:48>(v8477)
  t656 = extract<47:40>(v8477)
  t657 = extract<39:32>(v8477)
  t658 = extract<31:24>(v8477)
  t659 = extract<23:16>(v8477)
  t660 = extract<15:8>(v8477)
  t661 = (v8248 + v8085)
  t662 = -(v8519)
  t663 = (v8528 & 0x1fffff)
  t664 = (((((v8542 == 1) ? 0x1 : 0x0) & ((((~(v8183) & ~(v8187)) == 1) ? 0x1 : 0x0) | (((v8224 == 1) ? 0x1 : 0x0) & v7986))) | (((~(v8428) & ~(v8432)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8350) ^ extract<7:0>(v8333)))
  t665 = zext<?>(v8567)
  t666 = extract<63:56>(v8605)
  t667 = extract<55:48>(v8605)
  t668 = extract<47:40>(v8605)
  t669 = extract<39:32>(v8605)
  t670 = extract<31:24>(v8605)
  t671 = extract<23:16>(v8605)
  t672 = extract<15:8>(v8605)
  t673 = extract<63:56>(v8746)
  t674 = extract<55:48>(v8746)
  t675 = extract<47:40>(v8746)
  t676 = extract<39:32>(v8746)
  t677 = extract<31:24>(v8746)
  t678 = extract<23:16>(v8746)
  t679 = extract<15:8>(v8746)
  t680 = extract<63:56>(v8811)
  t681 = extract<55:48>(v8811)
  t682 = extract<47:40>(v8811)
  t683 = extract<39:32>(v8811)
  t684 = extract<31:24>(v8811)
  t685 = extract<23:16>(v8811)
  t686 = extract<15:8>(v8811)
  t687 = extract<63:56>(v8873)
  t688 = extract<55:48>(v8873)
  t689 = extract<47:40>(v8873)
  t690 = extract<39:32>(v8873)
  t691 = extract<31:24>(v8873)
  t692 = extract<23:16>(v8873)
  t693 = extract<15:8>(v8873)
  t694 = (((v5088 == 1) ? 0x1 : 0x0) & ((v4979 == 1) ? 0x1 : 0x0))
  t695 = zext<?>(v8957)
  t696 = (v8961 & v8958)
  t697 = extract<31:0>(v8981)
  t698 = (((((v5747 == 1) ? 0x1 : 0x0) & ((v5925 == 1) ? 0x1 : 0x0)) & ((v5844 == 1) ? 0x1 : 0x0)) | ((((v6059 == 1) ? 0x1 : 0x0) & ((v6246 == 1) ? 0x1 : 0x0)) & ((v6150 == 1) ? 0x1 : 0x0)))
  t699 = zext<?>(v9014)
  t700 = extract<63:56>(v9118)
  t701 = extract<55:48>(v9118)
  t702 = extract<47:40>(v9118)
  t703 = extract<39:32>(v9118)
  t704 = extract<31:24>(v9118)
  t705 = extract<23:16>(v9118)
  t706 = extract<15:8>(v9118)
  t707 = extract<63:56>(v9110)
  t708 = extract<55:48>(v9110)
  t709 = extract<47:40>(v9110)
  t710 = extract<39:32>(v9110)
  t711 = extract<31:24>(v9110)
  t712 = extract<23:16>(v9110)
  t713 = extract<15:8>(v9110)
  t714 = extract<63:56>(v9315)
  t715 = extract<55:48>(v9315)
  t716 = extract<47:40>(v9315)
  t717 = extract<39:32>(v9315)
  t718 = extract<31:24>(v9315)
  t719 = extract<23:16>(v9315)
  t720 = extract<15:8>(v9315)
  t721 = extract<63:56>(v9492)
  t722 = extract<55:48>(v9492)
  t723 = extract<47:40>(v9492)
  t724 = extract<39:32>(v9492)
  t725 = extract<31:24>(v9492)
  t726 = extract<23:16>(v9492)
  t727 = extract<15:8>(v9492)
  t728 = concat(v9127, v9128, v9129, v9130, v9131, v9132, v9133, v9134, v9138, v9139, v9140, v9141, v9142, v9143, v9144, v9145)
  t729 = extract<63:56>(v9655)
  t730 = extract<55:48>(v9655)
  t731 = extract<47:40>(v9655)
  t732 = extract<39:32>(v9655)
  t733 = extract<31:24>(v9655)
  t734 = extract<23:16>(v9655)
  t735 = extract<15:8>(v9655)
  t736 = extract<63:56>(v9661)
  t737 = extract<55:48>(v9661)
  t738 = extract<47:40>(v9661)
  t739 = extract<39:32>(v9661)
  t740 = extract<31:24>(v9661)
  t741 = extract<23:16>(v9661)
  t742 = extract<15:8>(v9661)
  t743 = extract<63:56>(v9667)
  t744 = extract<55:48>(v9667)
  t745 = extract<47:40>(v9667)
  t746 = extract<39:32>(v9667)
  t747 = extract<31:24>(v9667)
  t748 = extract<23:16>(v9667)
  t749 = extract<15:8>(v9667)
  t750 = extract<63:56>(v9675)
  t751 = extract<55:48>(v9675)
  t752 = extract<47:40>(v9675)
  t753 = extract<39:32>(v9675)
  t754 = extract<31:24>(v9675)
  t755 = extract<23:16>(v9675)
  t756 = extract<15:8>(v9675)
  t757 = extract<63:56>(v9687)
  t758 = extract<55:48>(v9687)
  t759 = extract<47:40>(v9687)
  t760 = extract<39:32>(v9687)
  t761 = extract<31:24>(v9687)
  t762 = extract<23:16>(v9687)
  t763 = extract<15:8>(v9687)
  t764 = extract<63:56>(v9956)
  t765 = extract<55:48>(v9956)
  t766 = extract<47:40>(v9956)
  t767 = extract<39:32>(v9956)
  t768 = extract<31:24>(v9956)
  t769 = extract<23:16>(v9956)
  t770 = extract<15:8>(v9956)
  t771 = extract<63:56>(v10003)
  t772 = extract<55:48>(v10003)
  t773 = extract<47:40>(v10003)
  t774 = extract<39:32>(v10003)
  t775 = extract<31:24>(v10003)
  t776 = extract<23:16>(v10003)
  t777 = extract<15:8>(v10003)
  t778 = extract<63:56>(v9705)
  t779 = extract<55:48>(v9705)
  t780 = extract<47:40>(v9705)
  t781 = extract<39:32>(v9705)
  t782 = extract<31:24>(v9705)
  t783 = extract<23:16>(v9705)
  t784 = extract<15:8>(v9705)
  t785 = extract<63:56>(v9685)
  t786 = extract<55:48>(v9685)
  t787 = extract<47:40>(v9685)
  t788 = extract<39:32>(v9685)
  t789 = extract<31:24>(v9685)
  t790 = extract<23:16>(v9685)
  t791 = extract<15:8>(v9685)
  t792 = extract<63:56>(v10081)
  t793 = extract<55:48>(v10081)
  t794 = extract<47:40>(v10081)
  t795 = extract<39:32>(v10081)
  t796 = extract<31:24>(v10081)
  t797 = extract<23:16>(v10081)
  t798 = extract<15:8>(v10081)
  t799 = extract<63:56>(v9689)
  t800 = extract<55:48>(v9689)
  t801 = extract<47:40>(v9689)
  t802 = extract<39:32>(v9689)
  t803 = extract<31:24>(v9689)
  t804 = extract<23:16>(v9689)
  t805 = extract<15:8>(v9689)
  t806 = extract<63:56>(v9691)
  t807 = extract<55:48>(v9691)
  t808 = extract<47:40>(v9691)
  t809 = extract<39:32>(v9691)
  t810 = extract<31:24>(v9691)
  t811 = extract<23:16>(v9691)
  t812 = extract<15:8>(v9691)
  t813 = extract<63:56>(v9697)
  t814 = extract<55:48>(v9697)
  t815 = extract<47:40>(v9697)
  t816 = extract<39:32>(v9697)
  t817 = extract<31:24>(v9697)
  t818 = extract<23:16>(v9697)
  t819 = extract<15:8>(v9697)
  t820 = extract<63:56>(v10078)
  t821 = extract<55:48>(v10078)
  t822 = extract<47:40>(v10078)
  t823 = extract<39:32>(v10078)
  t824 = extract<31:24>(v10078)
  t825 = extract<23:16>(v10078)
  t826 = extract<15:8>(v10078)
  t827 = extract<63:56>(v9707)
  t828 = extract<55:48>(v9707)
  t829 = extract<47:40>(v9707)
  t830 = extract<39:32>(v9707)
  t831 = extract<31:24>(v9707)
  t832 = extract<23:16>(v9707)
  t833 = extract<15:8>(v9707)
  t834 = extract<63:56>(v9712)
  t835 = extract<55:48>(v9712)
  t836 = extract<47:40>(v9712)
  t837 = extract<39:32>(v9712)
  t838 = extract<31:24>(v9712)
  t839 = extract<23:16>(v9712)
  t840 = extract<15:8>(v9712)
  t841 = concat(v9769, v9770, v9771, v9772, v9773, v9774, v9775, v9776, v9750, v9751, v9752, v9753, v9754, v9755, v9756, v9757)
  t842 = concat(v9799, v9800, v9801, v9802, v9803, v9804, v9805, v9806, v9780, v9781, v9782, v9783, v9784, v9785, v9786, v9787)
  t843 = concat(v9840, v9841, v9842, v9843, v9844, v9845, v9846, v9847, v9829, v9830, v9831, v9832, v9833, v9834, v9835, v9836)
  t844 = concat(v9946, v9947, v9948, v9949, v9950, v9951, v9952, v9953, v9908, v9909, v9910, v9911, v9912, v9913, v9914, v9915)
  t845 = concat(v10136, v10137, v10138, v10139, v10140, v10141, v10142, v10143, v10125, v10126, v10127, v10128, v10129, v10130, v10131, v10132)
  t846 = concat(v10158, v10159, v10160, v10161, v10162, v10163, v10164, v10165, v10147, v10148, v10149, v10150, v10151, v10152, v10153, v10154)
  t847 = concat(v10199, v10200, v10201, v10202, v10203, v10204, v10205, v10206, v10180, v10181, v10182, v10183, v10184, v10185, v10186, v10187)
  t848 = concat(v10259, v10260, v10261, v10262, v10263, v10264, v10265, v10266, v10240, v10241, v10242, v10243, v10244, v10245, v10246, v10247)
  t849 = concat(v10289, v10290, v10291, v10292, v10293, v10294, v10295, v10296, v10270, v10271, v10272, v10273, v10274, v10275, v10276, v10277)
  t850 = concat(v10300, v10301, v10302, v10303, v10304, v10305, v10306, v10307, v10281, v10282, v10283, v10284, v10285, v10286, v10287, v10288)
  t851 = extract<63:56>(v11425)
  t852 = extract<55:48>(v11425)
  t853 = extract<47:40>(v11425)
  t854 = extract<39:32>(v11425)
  t855 = extract<31:24>(v11425)
  t856 = extract<23:16>(v11425)
  t857 = extract<15:8>(v11425)
  t858 = extract<63:56>(v11417)
  t859 = extract<55:48>(v11417)
  t860 = extract<47:40>(v11417)
  t861 = extract<39:32>(v11417)
  t862 = extract<31:24>(v11417)
  t863 = extract<23:16>(v11417)
  t864 = extract<15:8>(v11417)
  t865 = extract<63:56>(v11419)
  t866 = extract<55:48>(v11419)
  t867 = extract<47:40>(v11419)
  t868 = extract<39:32>(v11419)
  t869 = extract<31:24>(v11419)
  t870 = extract<23:16>(v11419)
  t871 = extract<15:8>(v11419)
  t872 = extract<63:56>(v11429)
  t873 = extract<55:48>(v11429)
  t874 = extract<47:40>(v11429)
  t875 = extract<39:32>(v11429)
  t876 = extract<31:24>(v11429)
  t877 = extract<23:16>(v11429)
  t878 = extract<15:8>(v11429)
  t879 = extract<63:56>(v11427)
  t880 = extract<55:48>(v11427)
  t881 = extract<47:40>(v11427)
  t882 = extract<39:32>(v11427)
  t883 = extract<31:24>(v11427)
  t884 = extract<23:16>(v11427)
  t885 = extract<15:8>(v11427)
  t886 = extract<63:56>(v11415)
  t887 = extract<55:48>(v11415)
  t888 = extract<47:40>(v11415)
  t889 = extract<39:32>(v11415)
  t890 = extract<31:24>(v11415)
  t891 = extract<23:16>(v11415)
  t892 = extract<15:8>(v11415)
  t893 = extract<63:56>(v11679)
  t894 = extract<55:48>(v11679)
  t895 = extract<47:40>(v11679)
  t896 = extract<39:32>(v11679)
  t897 = extract<31:24>(v11679)
  t898 = extract<23:16>(v11679)
  t899 = extract<15:8>(v11679)
  t900 = extract<63:56>(v11685)
  t901 = extract<55:48>(v11685)
  t902 = extract<47:40>(v11685)
  t903 = extract<39:32>(v11685)
  t904 = extract<31:24>(v11685)
  t905 = extract<23:16>(v11685)
  t906 = extract<15:8>(v11685)
  t907 = extract<63:56>(v11768)
  t908 = extract<55:48>(v11768)
  t909 = extract<47:40>(v11768)
  t910 = extract<39:32>(v11768)
  t911 = extract<31:24>(v11768)
  t912 = extract<23:16>(v11768)
  t913 = extract<15:8>(v11768)
  t914 = concat(v11293, v11294, v11295, v11296, v11297, v11298, v11299, v11300, v11246, v11247, v11248, v11249, v11250, v11251, v11252, v11253)
  t915 = extract<63:56>(v11821)
  t916 = extract<55:48>(v11821)
  t917 = extract<47:40>(v11821)
  t918 = extract<39:32>(v11821)
  t919 = extract<31:24>(v11821)
  t920 = extract<23:16>(v11821)
  t921 = extract<15:8>(v11821)
  t922 = extract<63:56>(v11829)
  t923 = extract<55:48>(v11829)
  t924 = extract<47:40>(v11829)
  t925 = extract<39:32>(v11829)
  t926 = extract<31:24>(v11829)
  t927 = extract<23:16>(v11829)
  t928 = extract<15:8>(v11829)
  t929 = extract<63:56>(v11859)
  t930 = extract<55:48>(v11859)
  t931 = extract<47:40>(v11859)
  t932 = extract<39:32>(v11859)
  t933 = extract<31:24>(v11859)
  t934 = extract<23:16>(v11859)
  t935 = extract<15:8>(v11859)
  t936 = extract<63:56>(v11839)
  t937 = extract<55:48>(v11839)
  t938 = extract<47:40>(v11839)
  t939 = extract<39:32>(v11839)
  t940 = extract<31:24>(v11839)
  t941 = extract<23:16>(v11839)
  t942 = extract<15:8>(v11839)
  t943 = extract<63:56>(v11843)
  t944 = extract<55:48>(v11843)
  t945 = extract<47:40>(v11843)
  t946 = extract<39:32>(v11843)
  t947 = extract<31:24>(v11843)
  t948 = extract<23:16>(v11843)
  t949 = extract<15:8>(v11843)
  t950 = extract<63:56>(v11845)
  t951 = extract<55:48>(v11845)
  t952 = extract<47:40>(v11845)
  t953 = extract<39:32>(v11845)
  t954 = extract<31:24>(v11845)
  t955 = extract<23:16>(v11845)
  t956 = extract<15:8>(v11845)
  t957 = extract<63:56>(v12232)
  t958 = extract<55:48>(v12232)
  t959 = extract<47:40>(v12232)
  t960 = extract<39:32>(v12232)
  t961 = extract<31:24>(v12232)
  t962 = extract<23:16>(v12232)
  t963 = extract<15:8>(v12232)
  t964 = extract<63:56>(v11866)
  t965 = extract<55:48>(v11866)
  t966 = extract<47:40>(v11866)
  t967 = extract<39:32>(v11866)
  t968 = extract<31:24>(v11866)
  t969 = extract<23:16>(v11866)
  t970 = extract<15:8>(v11866)
  t971 = concat(v11994, v11995, v11996, v11997, v11998, v11999, v12000, v12001, v11983, v11984, v11985, v11986, v11987, v11988, v11989, v11990)
  t972 = concat(v12100, v12101, v12102, v12103, v12104, v12105, v12106, v12107, v12062, v12063, v12064, v12065, v12066, v12067, v12068, v12069)
  t973 = concat(v12290, v12291, v12292, v12293, v12294, v12295, v12296, v12297, v12279, v12280, v12281, v12282, v12283, v12284, v12285, v12286)
  t974 = concat(v12312, v12313, v12314, v12315, v12316, v12317, v12318, v12319, v12301, v12302, v12303, v12304, v12305, v12306, v12307, v12308)
  t975 = concat(v12413, v12414, v12415, v12416, v12417, v12418, v12419, v12420, v12394, v12395, v12396, v12397, v12398, v12399, v12400, v12401)
  t976 = concat(v12443, v12444, v12445, v12446, v12447, v12448, v12449, v12450, v12424, v12425, v12426, v12427, v12428, v12429, v12430, v12431)
  t977 = concat(v12454, v12455, v12456, v12457, v12458, v12459, v12460, v12461, v12435, v12436, v12437, v12438, v12439, v12440, v12441, v12442)
  t978 = extract<63:56>(v13582)
  t979 = extract<55:48>(v13582)
  t980 = extract<47:40>(v13582)
  t981 = extract<39:32>(v13582)
  t982 = extract<31:24>(v13582)
  t983 = extract<23:16>(v13582)
  t984 = extract<15:8>(v13582)
  t985 = extract<63:56>(v13572)
  t986 = extract<55:48>(v13572)
  t987 = extract<47:40>(v13572)
  t988 = extract<39:32>(v13572)
  t989 = extract<31:24>(v13572)
  t990 = extract<23:16>(v13572)
  t991 = extract<15:8>(v13572)
  t992 = extract<63:56>(v13580)
  t993 = extract<55:48>(v13580)
  t994 = extract<47:40>(v13580)
  t995 = extract<39:32>(v13580)
  t996 = extract<31:24>(v13580)
  t997 = extract<23:16>(v13580)
  t998 = extract<15:8>(v13580)
  t999 = extract<63:56>(v13574)
  t1000 = extract<55:48>(v13574)
  t1001 = extract<47:40>(v13574)
  t1002 = extract<39:32>(v13574)
  t1003 = extract<31:24>(v13574)
  t1004 = extract<23:16>(v13574)
  t1005 = extract<15:8>(v13574)
  t1006 = extract<63:56>(v13586)
  t1007 = extract<55:48>(v13586)
  t1008 = extract<47:40>(v13586)
  t1009 = extract<39:32>(v13586)
  t1010 = extract<31:24>(v13586)
  t1011 = extract<23:16>(v13586)
  t1012 = extract<15:8>(v13586)
  t1013 = extract<63:56>(v13744)
  t1014 = extract<55:48>(v13744)
  t1015 = extract<47:40>(v13744)
  t1016 = extract<39:32>(v13744)
  t1017 = extract<31:24>(v13744)
  t1018 = extract<23:16>(v13744)
  t1019 = extract<15:8>(v13744)
  t1020 = extract<63:56>(v13810)
  t1021 = extract<55:48>(v13810)
  t1022 = extract<47:40>(v13810)
  t1023 = extract<39:32>(v13810)
  t1024 = extract<31:24>(v13810)
  t1025 = extract<23:16>(v13810)
  t1026 = extract<15:8>(v13810)
  t1027 = extract<63:56>(v13849)
  t1028 = extract<55:48>(v13849)
  t1029 = extract<47:40>(v13849)
  t1030 = extract<39:32>(v13849)
  t1031 = extract<31:24>(v13849)
  t1032 = extract<23:16>(v13849)
  t1033 = extract<15:8>(v13849)
  t1034 = extract<63:56>(v13883)
  t1035 = extract<55:48>(v13883)
  t1036 = extract<47:40>(v13883)
  t1037 = extract<39:32>(v13883)
  t1038 = extract<31:24>(v13883)
  t1039 = extract<23:16>(v13883)
  t1040 = extract<15:8>(v13883)
  t1041 = concat(v13444, v13445, v13446, v13447, v13448, v13449, v13450, v13451, v13397, v13398, v13399, v13400, v13401, v13402, v13403, v13404)
  t1042 = extract<63:56>(v13993)
  t1043 = extract<55:48>(v13993)
  t1044 = extract<47:40>(v13993)
  t1045 = extract<39:32>(v13993)
  t1046 = extract<31:24>(v13993)
  t1047 = extract<23:16>(v13993)
  t1048 = extract<15:8>(v13993)
  t1049 = extract<7:0>(v14160)
  t1050 = (0x2 * extract<7:0>(v14160))
  t1051 = (0x3 * extract<7:0>(v14160))
  t1052 = (0x4 * extract<7:0>(v14160))
  t1053 = (0x5 * extract<7:0>(v14160))
  t1054 = (0x6 * extract<7:0>(v14160))
  t1055 = (0x7 * extract<7:0>(v14160))
  t1056 = (0x8 * extract<7:0>(v14160))
  t1057 = (0x9 * extract<7:0>(v14160))
  t1058 = (0xa * extract<7:0>(v14160))
  t1059 = (0xb * extract<7:0>(v14160))
  t1060 = (0xc * extract<7:0>(v14160))
  t1061 = (0xd * extract<7:0>(v14160))
  t1062 = (0xe * extract<7:0>(v14160))
  t1063 = (0xf * extract<7:0>(v14160))
  t1064 = (0x10 * extract<7:0>(v14160))
  t1065 = (0x11 * extract<7:0>(v14160))
  t1066 = (0x12 * extract<7:0>(v14160))
  t1067 = (0x13 * extract<7:0>(v14160))
  t1068 = (0x14 * extract<7:0>(v14160))
  t1069 = (0x15 * extract<7:0>(v14160))
  t1070 = (0x16 * extract<7:0>(v14160))
  t1071 = (0x17 * extract<7:0>(v14160))
  t1072 = (0x18 * extract<7:0>(v14160))
  t1073 = (0x19 * extract<7:0>(v14160))
  t1074 = (0x1a * extract<7:0>(v14160))
  t1075 = (0x1b * extract<7:0>(v14160))
  t1076 = (0x1c * extract<7:0>(v14160))
  t1077 = (0x1d * extract<7:0>(v14160))
  t1078 = (0x1e * extract<7:0>(v14160))
  t1079 = (0x1f * extract<7:0>(v14160))
  t1080 = (0x20 * extract<7:0>(v14160))
  t1081 = (0x21 * extract<7:0>(v14160))
  t1082 = (0x22 * extract<7:0>(v14160))
  t1083 = (0x23 * extract<7:0>(v14160))
  t1084 = (0x24 * extract<7:0>(v14160))
  t1085 = (0x25 * extract<7:0>(v14160))
  t1086 = (0x26 * extract<7:0>(v14160))
  t1087 = (0x27 * extract<7:0>(v14160))
  t1088 = (0x28 * extract<7:0>(v14160))
  t1089 = (0x29 * extract<7:0>(v14160))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140019ccd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1405910fc: mov rbp, rsp
    rbp = v2770;

    // 0x140591106: mov r13, r12
    r13 = v2673;

    // 0x140591109: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140591118: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140591120: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x140591147: mov rdi, rcx
    rdi = v2837;

    // 0x14059115c: mov rax, rcx
    rax = v2854;

    // 0x140591176: add r11, rcx
    r11 = v2897;

    // 0x140591183: mov rdi, rsi
    rdi = v2807;

    // 0x14059119e: mov rax, rdi
    rax = v2935;

    // 0x1405911a4: mov r8, rax
    r8 = v2946;

    // 0x1405911bb: mov rax, rcx
    rax = v2928;

    // 0x1405911c1: add rax, r8
    rax = v2951;

    // 0x1405911e0: mov rdi, rax
    rdi = v2974;

    // 0x140591206: mov r8, rax
    r8 = v2974;

    // 0x1405912a9: btr rcx, 0x3f
    rcx = v3177;

    // 0x1405912d2: mov r12, qword ptr [r13 + 0xa8]
    r12 = v2315;

    // 0x1405912d9: mov rax, rdx
    rax = v3310;

    // 0x1405912df: mov rdi, qword ptr [r13 + 0x30]
    rdi = v2050;

    // 0x1405912e3: add rdi, rax
    rdi = t1;

    // 0x1405912ed: add rax, qword ptr [r13 + 0x100]
    rax = t2;

    // 0x1405912fb: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x140591306: mov rax, qword ptr [r13 + 8]
    rax = v2048;

    // 0x140591315: mov rax, qword ptr [r13 + 0x50]
    rax = v2054;

    // 0x14059131d: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x140591328: mov rax, qword ptr [r13 + 0xe8]
    rax = v2051;

    // 0x140591336: mov rax, qword ptr [r13 + 0xf8]
    rax = v2053;

    // 0x140591344: mov rax, qword ptr [r13 + 0x120]
    rax = v2057;

    // 0x140591352: mov rax, qword ptr [r13 + 0x150]
    rax = v2403;

    // 0x140591360: mov rax, qword ptr [r13 + 0x158]
    rax = v2059;

    // 0x140591387: mov rax, qword ptr [r13 + 0x170]
    rax = v2049;

    // 0x1405913c1: mov rdi, r9
    rdi = v3581;

    // 0x1405913ca: mov r10, qword ptr [rbp - 0x38]
    r10 = v2837;

    // 0x1405913e3: mov rsi, rdi
    rsi = v3585;

    // 0x1405913fd: add rdx, r8
    rdx = v3659;

    // 0x140591429: mov r11, qword ptr [rbp - 0x48]
    r11 = v2854;

    // 0x14059142d: mov rdx, r11
    rdx = v3710;

    // 0x140591444: mov r15, qword ptr [rbp - 0x108]
    r15 = v2794;

    // 0x14059144e: add rax, rsi
    rax = v3738;

    // 0x140591462: mov rsi, r9
    rsi = v3581;

    // 0x140591468: mov rdx, rsi
    rdx = v3776;

    // 0x140591482: add rax, r8
    rax = v3808;

    // 0x140591496: mov rcx, r11
    rcx = v3710;

    // 0x1405914b0: add rax, r8
    rax = v3868;

    // 0x1405914c4: mov r8, rsi
    r8 = v3776;

    // 0x1405914e2: add rax, r11
    rax = v3939;

    // 0x140591510: add rax, r11
    rax = v3997;

    // 0x14059151a: mov rax, r9
    rax = v3581;

    // 0x14059151d: mov r11, qword ptr [rbp - 0x18]
    r11 = v3409;

    // 0x140591521: sub rax, r11
    rax = t3;

    // 0x140591524: mov rdx, r10
    rdx = v3601;

    // 0x140591549: add rax, rsi
    rax = t4;

    // 0x14059157f: mov r10, r12
    r10 = v3329;

    // 0x1405915bf: mov r13, r10
    r13 = v4127;

    // 0x1405915c9: mov r8, r9
    r8 = v3581;

    // 0x1405915df: mov r9, r15
    r9 = v3736;

    // 0x1405915e2: mov r12, r15
    r12 = v3736;

    // 0x140591661: mov r15, qword ptr [rbp - 0x38]
    r15 = v2837;

    // 0x14059167b: mov rax, rcx
    rax = v4411;

    // 0x140591692: add r14, r12
    r14 = v4055;

    // 0x140591698: sub rsi, r12
    rsi = v4426;

    // 0x14059169f: sub rcx, rsi
    rcx = v4451;

    // 0x1405916af: lea rax, [rdx + r11]
    rax = t5;

    // 0x1405916ba: add rdx, r12
    rdx = v4502;

    // 0x1405916bd: add rdx, rsi
    rdx = v4510;

    // 0x1405916d1: mov r11, rbx
    r11 = v2809;

    // 0x140591708: sub r12, r14
    r12 = v4588;

    // 0x14059171b: add rcx, r14
    rcx = v4614;

    // 0x14059172b: mov rdx, rax
    rdx = v4632;

    // 0x14059172e: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4187;

    // 0x140591743: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3422;

    // 0x140591747: mov r12, rbx
    r12 = v4650;

    // 0x14059174a: xor r12, r14
    r12 = t6;

    // 0x14059174d: imul r12, r14
    r12 = t7;

    // 0x140591751: mov rcx, r12
    rcx = v4661;

    // 0x140591754: shr rcx, 0x3c
    rcx = t8;

    // 0x140591758: mov rax, r12
    rax = v4661;

    // 0x14059175b: shr rax, 0x20
    rax = t9;

    // 0x14059175f: shr rax, cl
    rax = t10;

    // 0x140591762: add rdx, rsi
    rdx = v4640;

    // 0x14059176c: xor rax, r12
    rax = t11;

    // 0x14059176f: imul rax, r14
    rax = t12;

    // 0x140591773: mov rdx, rax
    rdx = v4716;

    // 0x140591780: mov r12, rbx
    r12 = v4650;

    // 0x140591783: xor r12, r14
    r12 = t13;

    // 0x140591786: imul r12, r14
    r12 = t14;

    // 0x14059178a: mov rcx, r12
    rcx = v4733;

    // 0x14059178d: shr rcx, 0x3c
    rcx = t15;

    // 0x140591791: mov rsi, r12
    rsi = v4733;

    // 0x140591794: shr rsi, 0x20
    rsi = t16;

    // 0x140591798: shr rsi, cl
    rsi = t17;

    // 0x14059179b: xor rsi, r12
    rsi = t18;

    // 0x1405917a8: mov rax, rbx
    rax = v4650;

    // 0x1405917ab: xor rax, r12
    rax = t19;

    // 0x1405917ae: imul rax, r12
    rax = t20;

    // 0x1405917b2: mov rcx, rax
    rcx = v4780;

    // 0x1405917b5: shr rcx, 0x3c
    rcx = t21;

    // 0x1405917b9: mov r13, rax
    r13 = v4780;

    // 0x1405917bc: shr r13, 0x20
    r13 = t22;

    // 0x1405917c0: shr r13, cl
    r13 = t23;

    // 0x1405917c3: imul rsi, r14
    rsi = t24;

    // 0x1405917c7: xor r13, rax
    r13 = t25;

    // 0x1405917ca: imul r13, r12
    r13 = t26;

    // 0x1405917d9: mov rdi, rdx
    rdi = v4720;

    // 0x1405917dc: xor rdi, rsi
    rdi = t27;

    // 0x1405917f0: add r14, rdi
    r14 = t28;

    // 0x1405917f3: xor r13, rsi
    r13 = t29;

    // 0x140591805: sete cl
    rcx = t30;

    // 0x140591808: mov edi, ecx
    rdi = t31;

    // 0x14059181a: mov r12, rbx
    r12 = v4650;

    // 0x14059181d: mov r10, rbx
    r10 = v4650;

    // 0x140591820: xor r12, rax
    r12 = t32;

    // 0x140591823: imul r12, rax
    r12 = t33;

    // 0x140591827: mov rcx, r12
    rcx = v4918;

    // 0x14059182a: shr rcx, 0x3c
    rcx = t34;

    // 0x14059182e: mov r13, r12
    r13 = v4918;

    // 0x140591831: shr r13, 0x20
    r13 = t35;

    // 0x140591835: shr r13, cl
    r13 = t36;

    // 0x140591842: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3746;

    // 0x14059184a: xor r13, r12
    r13 = t37;

    // 0x14059184d: imul r13, rax
    r13 = t38;

    // 0x140591851: xor r13, rsi
    r13 = t39;

    // 0x140591861: sete bl
    rbx = t40;

    // 0x140591871: xor r10, rax
    r10 = t41;

    // 0x140591874: imul r10, rax
    r10 = t42;

    // 0x140591878: mov rcx, r10
    rcx = v4996;

    // 0x14059187b: shr rcx, 0x3c
    rcx = t43;

    // 0x14059187f: mov r12, r10
    r12 = v4996;

    // 0x140591882: shr r12, 0x20
    r12 = t44;

    // 0x140591886: shr r12, cl
    r12 = t45;

    // 0x140591893: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3816;

    // 0x14059189b: xor r12, r10
    r12 = t46;

    // 0x14059189e: imul r12, rax
    r12 = t47;

    // 0x1405918a2: xor r12, rsi
    r12 = t48;

    // 0x1405918a5: and bl, dil
    rbx = t49;

    // 0x1405918b7: sete cl
    rcx = t50;

    // 0x1405918ba: mov edi, ecx
    rdi = t51;

    // 0x1405918cc: mov r8, qword ptr [rbp - 0x28]
    r8 = v3407;

    // 0x1405918d0: mov r10, r8
    r10 = v5104;

    // 0x1405918da: mov rcx, r10
    rcx = v5115;

    // 0x1405918e1: mov rsi, r10
    rsi = v5115;

    // 0x1405918f5: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3876;

    // 0x14059190f: mov rdx, r8
    rdx = v5104;

    // 0x140591919: mov rcx, rdx
    rcx = v5172;

    // 0x140591920: mov r10, rdx
    r10 = v5172;

    // 0x14059194b: mov r12, r8
    r12 = v5104;

    // 0x140591955: mov rcx, r12
    rcx = v5239;

    // 0x14059195c: mov r10, r12
    r10 = v5239;

    // 0x14059197a: mov r12, r8
    r12 = v5104;

    // 0x14059197d: mov r9, r8
    r9 = v5104;

    // 0x140591987: mov rcx, r12
    rcx = v5299;

    // 0x14059198e: mov r13, r12
    r13 = v5299;

    // 0x1405919bf: movzx edx, bl
    rdx = t52;

    // 0x1405919c2: and edx, edi
    rdx = t53;

    // 0x1405919c8: imul r14, rdx
    r14 = t54;

    // 0x1405919e7: sub rdx, r14
    rdx = t55;

    // 0x1405919fc: mov r8, rax
    r8 = v5454;

    // 0x140591a17: mov rcx, r9
    rcx = v5483;

    // 0x140591a1e: mov rdi, r9
    rdi = v5483;

    // 0x140591a39: add rdx, r14
    rdx = v5394;

    // 0x140591a3c: mov rax, rdi
    rax = v5523;

    // 0x140591a3f: sub rax, rdx
    rax = t56;

    // 0x140591a4c: add r9, rax
    r9 = t57;

    // 0x140591a5d: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3474;

    // 0x140591a64: mov r10, r13
    r10 = v5575;

    // 0x140591a67: xor r10, rax
    r10 = t58;

    // 0x140591a6a: imul r10, rax
    r10 = t59;

    // 0x140591a6e: mov rcx, r10
    rcx = v5586;

    // 0x140591a71: shr rcx, 0x3c
    rcx = t60;

    // 0x140591a75: mov rsi, r10
    rsi = v5586;

    // 0x140591a78: shr rsi, 0x20
    rsi = t61;

    // 0x140591a7c: shr rsi, cl
    rsi = t62;

    // 0x140591a7f: add r9, rdx
    r9 = v5541;

    // 0x140591a82: xor rsi, r10
    rsi = t63;

    // 0x140591a85: imul rsi, rax
    rsi = t64;

    // 0x140591a93: mov rdx, r13
    rdx = v5575;

    // 0x140591a96: xor rdx, rax
    rdx = t65;

    // 0x140591a99: imul rdx, rax
    rdx = t66;

    // 0x140591a9d: mov rcx, rdx
    rcx = v5645;

    // 0x140591aa0: shr rcx, 0x3c
    rcx = t67;

    // 0x140591aa4: mov rbx, rdx
    rbx = v5645;

    // 0x140591aa7: shr rbx, 0x20
    rbx = t68;

    // 0x140591aab: shr rbx, cl
    rbx = t69;

    // 0x140591aae: xor rbx, rdx
    rbx = t70;

    // 0x140591ab1: imul rbx, rax
    rbx = t71;

    // 0x140591ab5: mov rax, qword ptr [rbp - 0x48]
    rax = v4411;

    // 0x140591ac6: sub rcx, r9
    rcx = t72;

    // 0x140591adb: xor rsi, rbx
    rsi = t73;

    // 0x140591aeb: sete dil
    rdi = t74;

    // 0x140591afd: mov rsi, r13
    rsi = v5575;

    // 0x140591b00: xor rsi, rax
    rsi = t75;

    // 0x140591b03: imul rsi, rax
    rsi = t76;

    // 0x140591b07: mov rcx, rsi
    rcx = v5766;

    // 0x140591b0a: shr rcx, 0x3c
    rcx = t77;

    // 0x140591b0e: mov r10, rsi
    r10 = v5766;

    // 0x140591b11: shr r10, 0x20
    r10 = t78;

    // 0x140591b15: shr r10, cl
    r10 = t79;

    // 0x140591b22: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3947;

    // 0x140591b2e: xor r10, rsi
    r10 = t80;

    // 0x140591b31: imul r10, rax
    r10 = t81;

    // 0x140591b35: xor r10, rbx
    r10 = t82;

    // 0x140591b45: sete r15b
    r15 = t83;

    // 0x140591b5a: mov rsi, r13
    rsi = v5575;

    // 0x140591b5d: xor rsi, rax
    rsi = t84;

    // 0x140591b60: imul rsi, rax
    rsi = t85;

    // 0x140591b64: mov rcx, rsi
    rcx = v5863;

    // 0x140591b67: shr rcx, 0x3c
    rcx = t86;

    // 0x140591b6b: mov r10, rsi
    r10 = v5863;

    // 0x140591b6e: shr r10, 0x20
    r10 = t87;

    // 0x140591b72: shr r10, cl
    r10 = t88;

    // 0x140591b75: xor r10, rsi
    r10 = t89;

    // 0x140591b78: imul r10, rax
    r10 = t90;

    // 0x140591b7c: and r15b, dil
    r15 = t91;

    // 0x140591b7f: xor r10, rbx
    r10 = t92;

    // 0x140591b8f: sete dil
    rdi = t93;

    // 0x140591ba1: mov r8, qword ptr [rbp - 0x18]
    r8 = v3409;

    // 0x140591ba5: mov rax, r8
    rax = v5935;

    // 0x140591ba8: xor rax, r10
    rax = t94;

    // 0x140591bab: imul rax, r10
    rax = t95;

    // 0x140591baf: mov rcx, rax
    rcx = v5946;

    // 0x140591bb2: shr rcx, 0x3c
    rcx = t96;

    // 0x140591bb6: mov rsi, rax
    rsi = v5946;

    // 0x140591bb9: shr rsi, 0x20
    rsi = t97;

    // 0x140591bbd: shr rsi, cl
    rsi = t98;

    // 0x140591bc0: xor rsi, rax
    rsi = t99;

    // 0x140591bcd: mov r14, r8
    r14 = v5935;

    // 0x140591bd0: xor r14, rax
    r14 = t100;

    // 0x140591bd3: imul r14, rax
    r14 = t101;

    // 0x140591bd7: mov rcx, r14
    rcx = v5993;

    // 0x140591bda: shr rcx, 0x3c
    rcx = t102;

    // 0x140591bde: mov r12, r14
    r12 = v5993;

    // 0x140591be1: shr r12, 0x20
    r12 = t103;

    // 0x140591be5: shr r12, cl
    r12 = t104;

    // 0x140591be8: imul rsi, r10
    rsi = t105;

    // 0x140591bec: xor r12, r14
    r12 = t106;

    // 0x140591bef: imul r12, rax
    r12 = t107;

    // 0x140591bf3: and r15b, dil
    r15 = t108;

    // 0x140591bf6: xor r12, rsi
    r12 = t109;

    // 0x140591c06: sete r12b
    r12 = t110;

    // 0x140591c18: mov r10, r8
    r10 = v5935;

    // 0x140591c1b: xor r10, rax
    r10 = t111;

    // 0x140591c1e: imul r10, rax
    r10 = t112;

    // 0x140591c22: mov rcx, r10
    rcx = v6078;

    // 0x140591c25: shr rcx, 0x3c
    rcx = t113;

    // 0x140591c29: mov r14, r10
    r14 = v6078;

    // 0x140591c2c: shr r14, 0x20
    r14 = t114;

    // 0x140591c30: shr r14, cl
    r14 = t115;

    // 0x140591c3d: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3487;

    // 0x140591c41: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4005;

    // 0x140591c4c: xor r14, r10
    r14 = t116;

    // 0x140591c4f: imul r14, rax
    r14 = t117;

    // 0x140591c53: xor r14, rsi
    r14 = t118;

    // 0x140591c63: mov rax, qword ptr [rbp - 0x110]
    rax = v3461;

    // 0x140591c6a: mov rdi, r8
    rdi = v5935;

    // 0x140591c6d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4038;

    // 0x140591c75: sete r11b
    r11 = t119;

    // 0x140591c87: xor rdi, rax
    rdi = t120;

    // 0x140591c8a: imul rdi, rax
    rdi = t121;

    // 0x140591c8e: mov rcx, rdi
    rcx = v6184;

    // 0x140591c91: shr rcx, 0x3c
    rcx = t122;

    // 0x140591c95: mov r8, rdi
    r8 = v6184;

    // 0x140591c98: shr r8, 0x20
    r8 = t123;

    // 0x140591c9c: shr r8, cl
    r8 = t124;

    // 0x140591c9f: xor r8, rdi
    r8 = t125;

    // 0x140591ca2: imul r8, rax
    r8 = t126;

    // 0x140591ca6: xor r8, rsi
    r8 = t127;

    // 0x140591ca9: and r11b, r12b
    r11 = t128;

    // 0x140591cb9: sete r12b
    r12 = t129;

    // 0x140591ccb: xor r13, rax
    r13 = t130;

    // 0x140591cce: imul r13, rax
    r13 = t131;

    // 0x140591cd2: mov rcx, r13
    rcx = v6263;

    // 0x140591cd5: shr rcx, 0x3c
    rcx = t132;

    // 0x140591cd9: mov rdi, r13
    rdi = v6263;

    // 0x140591cdc: shr rdi, 0x20
    rdi = t133;

    // 0x140591ce0: shr rdi, cl
    rdi = t134;

    // 0x140591ce3: xor rdi, r13
    rdi = t135;

    // 0x140591ce6: imul rdi, rax
    rdi = t136;

    // 0x140591cea: xor rdi, rbx
    rdi = t137;

    // 0x140591cf4: mov rax, rdi
    rax = v6303;

    // 0x140591cf7: sub rax, r9
    rax = t138;

    // 0x140591cfa: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5717;

    // 0x140591cfe: sub rax, rdx
    rax = v6323;

    // 0x140591d0b: add r8, rax
    r8 = t139;

    // 0x140591d2b: mov rax, rdi
    rax = v6355;

    // 0x140591d35: mov rcx, rax
    rcx = v6370;

    // 0x140591d3c: mov rsi, rax
    rsi = v6370;

    // 0x140591d53: mov rbx, rdi
    rbx = v6355;

    // 0x140591d5d: mov rcx, rbx
    rcx = v6417;

    // 0x140591d64: mov r14, rbx
    r14 = v6417;

    // 0x140591d79: and r11b, r12b
    r11 = t140;

    // 0x140591d7c: or r11b, r15b
    r11 = t141;

    // 0x140591d7f: movzx eax, r11b
    rax = t142;

    // 0x140591d8e: mov r15, qword ptr [rbp - 0xd8]
    r15 = v4187;

    // 0x140591da2: add rcx, r9
    rcx = v5615;

    // 0x140591db3: sub rbx, rcx
    rbx = t143;

    // 0x140591de3: mov r10, rdi
    r10 = v6355;

    // 0x140591ded: mov rcx, r10
    rcx = v6594;

    // 0x140591df4: mov r11, r10
    r11 = v6594;

    // 0x140591e15: sete r13b
    r13 = t144;

    // 0x140591e27: mov r10, rdi
    r10 = v6355;

    // 0x140591e31: mov rcx, r10
    rcx = v6668;

    // 0x140591e38: mov r11, r10
    r11 = v6668;

    // 0x140591e70: mov rcx, rdi
    rcx = v6740;

    // 0x140591e77: mov r10, rdi
    r10 = v6740;

    // 0x140591e81: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4137;

    // 0x140591e88: mov r11, qword ptr [rbp - 0x78]
    r11 = v4080;

    // 0x140591e8c: mov r12, qword ptr [rbp - 0x70]
    r12 = v4489;

    // 0x140591ea2: mov rax, r10
    rax = v6797;

    // 0x140591ea5: sub rax, r9
    rax = t145;

    // 0x140591ea8: sub rax, qword ptr [rbp - 0x20]
    rax = v6817;

    // 0x140591eac: sub rax, r8
    rax = v6825;

    // 0x140591eaf: sub rax, rbx
    rax = v6833;

    // 0x140591ebc: add rcx, rax
    rcx = t146;

    // 0x140591ebf: mov rax, qword ptr [rbp - 0x18]
    rax = v6514;

    // 0x140591ec3: add rax, qword ptr [rbp - 0x118]
    rax = t147;

    // 0x140591eca: add rax, rbx
    rax = v6861;

    // 0x140591ecd: mov rsi, rax
    rsi = v6869;

    // 0x140591ed0: mov eax, r13d
    rax = t148;

    // 0x140591ed3: and al, r14b
    rax = t149;

    // 0x140591ed6: and al, dl
    rax = t149;

    // 0x140591ee6: add rsi, rcx
    rsi = v6877;

    // 0x140591ef7: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3422;

    // 0x140591efb: mov rax, rsi
    rax = v6941;

    // 0x140591efe: and rax, rcx
    rax = t150;

    // 0x140591f01: add rax, rax
    rax = t151;

    // 0x140591f04: add rcx, rsi
    rcx = t152;

    // 0x140591f07: mov r11, rcx
    r11 = v6960;

    // 0x140591f0a: sub rcx, rax
    rcx = t153;

    // 0x140591f17: mov rbx, rsi
    rbx = v6941;

    // 0x140591f1a: and rbx, rax
    rbx = t154;

    // 0x140591f1d: and r11, rax
    r11 = t155;

    // 0x140591f20: and rcx, rax
    rcx = t156;

    // 0x140591f2d: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4539;

    // 0x140591f37: mov r14, qword ptr [rbp - 0xf8]
    r14 = v4127;

    // 0x140591f42: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3394;

    // 0x140591f49: mov rdi, r13
    rdi = v7018;

    // 0x140591f4c: sub rdi, r15
    rdi = t157;

    // 0x140591f59: lea r8, [rdi + rdx]
    r8 = t158;

    // 0x140591f5d: mov rax, qword ptr [rbp - 0x40]
    rax = v5376;

    // 0x140591f61: imul r8, rax
    r8 = t159;

    // 0x140591f65: mov r9, rsi
    r9 = v6941;

    // 0x140591f68: shr r9, 0x25
    r9 = t160;

    // 0x140591f6c: shr rsi, 0x24
    rsi = t161;

    // 0x140591f70: and esi, 0x54f99e0
    rsi = t162;

    // 0x140591f7b: seta al
    rax = t163;

    // 0x140591f7e: or eax, esi
    rax = t164;

    // 0x140591f8a: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4343;

    // 0x140591f96: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4358;

    // 0x140591fa2: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4373;

    // 0x140591fb4: adc r9d, 0
    r9 = t165;

    // 0x140591fb8: sub r9d, eax
    r9 = t166;

    // 0x140591fbb: add r9d, 0x6a7ccf0
    r9 = t167;

    // 0x140591fc2: shl r9, 0x25
    r9 = t168;

    // 0x140591fc6: add r9, rcx
    r9 = t169;

    // 0x140591fd3: imul rax, r13
    rax = t170;

    // 0x140591fd7: sub rdx, r8
    rdx = t171;

    // 0x140591fda: add rax, rdx
    rax = t172;

    // 0x140591fdd: sub rax, r14
    rax = t173;

    // 0x140591fe0: sub rax, r10
    rax = t174;

    // 0x140591fe3: add r9, rdx
    r9 = t175;

    // 0x140591fe6: sub r9, r15
    r9 = t176;

    // 0x140591fe9: mov r14, qword ptr [rbp - 0x60]
    r14 = v5411;

    // 0x140591ff1: sub rax, r9
    rax = v7216;

    // 0x140591ff4: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5454;

    // 0x140591fff: add rdi, rdx
    rdi = t177;

    // 0x140592002: mov r11, r12
    r11 = v7005;

    // 0x14059200e: mov r10, rbx
    r10 = v7116;

    // 0x140592014: sub rdx, r15
    rdx = t178;

    // 0x140592017: sub rdx, r9
    rdx = v7296;

    // 0x14059201a: sub rdx, rax
    rdx = v7304;

    // 0x14059201d: add rdx, r10
    rdx = v7312;

    // 0x140592020: add r8, r15
    r8 = t179;

    // 0x140592023: sub rdi, r9
    rdi = v7260;

    // 0x140592026: add r8, r9
    r8 = v7328;

    // 0x140592029: sub rdi, rax
    rdi = v7336;

    // 0x14059202c: add r8, rax
    r8 = v7344;

    // 0x14059202f: mov r15, qword ptr [rbp - 0x58]
    r15 = v6479;

    // 0x140592033: mov rax, r15
    rax = v7368;

    // 0x140592036: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v5704;

    // 0x14059203d: or rax, rbx
    rax = v7372;

    // 0x140592044: mov rcx, rax
    rcx = v7374;

    // 0x14059204e: sub rdx, rdi
    rdx = v7320;

    // 0x140592051: add r8, rdi
    r8 = v7360;

    // 0x14059205e: add r9, r8
    r9 = t180;

    // 0x140592061: mov rax, qword ptr [rbp - 0x20]
    rax = v6898;

    // 0x140592065: or rax, qword ptr [rbp - 0x38]
    rax = v6543;

    // 0x14059206d: mov rdi, rax
    rdi = v7426;

    // 0x140592070: add r9, rdx
    r9 = v7416;

    // 0x14059207a: mov rax, qword ptr [rbp - 0x40]
    rax = v5376;

    // 0x14059207e: or rax, r14
    rax = v7458;

    // 0x140592081: or rax, rsi
    rax = v7460;

    // 0x140592088: or rcx, rax
    rcx = v7467;

    // 0x14059208b: imul rcx, qword ptr [rbp - 0xc0]
    rcx = t181;

    // 0x140592093: mov rax, qword ptr [rbp - 0xb8]
    rax = v3362;

    // 0x14059209a: sub rax, rcx
    rax = t182;

    // 0x14059209d: add rcx, qword ptr [rbp - 0xb0]
    rcx = t183;

    // 0x1405920a8: mov r12, rdi
    r12 = v7437;

    // 0x1405920af: add rcx, rax
    rcx = v7506;

    // 0x1405920c0: mov r10, qword ptr [rbp - 0x28]
    r10 = v3407;

    // 0x1405920c4: mov rcx, r10
    rcx = v7567;

    // 0x1405920f0: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3474;

    // 0x1405920f7: mov r9, r11
    r9 = v7599;

    // 0x1405920fa: xor r9, r8
    r9 = t184;

    // 0x1405920fd: imul r9, r8
    r9 = t185;

    // 0x140592101: mov rcx, r9
    rcx = v7610;

    // 0x140592104: shr rcx, 0x3c
    rcx = t186;

    // 0x140592108: mov rdi, r9
    rdi = v7610;

    // 0x14059210b: shr rdi, 0x20
    rdi = t187;

    // 0x14059210f: shr rdi, cl
    rdi = t188;

    // 0x140592120: xor rdi, r9
    rdi = t189;

    // 0x140592123: imul rdi, r8
    rdi = t190;

    // 0x140592131: mov r8, r11
    r8 = v7599;

    // 0x140592134: xor r8, rsi
    r8 = t191;

    // 0x140592137: imul r8, rsi
    r8 = t192;

    // 0x14059213b: mov rcx, r8
    rcx = v7667;

    // 0x14059213e: shr rcx, 0x3c
    rcx = t193;

    // 0x140592142: mov r9, r8
    r9 = v7667;

    // 0x140592145: shr r9, 0x20
    r9 = t194;

    // 0x140592149: shr r9, cl
    r9 = t195;

    // 0x14059214c: xor r9, r8
    r9 = t196;

    // 0x14059214f: imul r9, rsi
    r9 = t197;

    // 0x140592153: xor r9, rdi
    r9 = t198;

    // 0x140592160: xor rcx, r9
    rcx = t199;

    // 0x140592171: imul rcx, rsi
    rcx = t200;

    // 0x140592175: mov rsi, r13
    rsi = v7641;

    // 0x14059217e: add rcx, rsi
    rcx = t201;

    // 0x140592185: sub rcx, rdx
    rcx = v7751;

    // 0x140592192: add rsi, rcx
    rsi = t202;

    // 0x140592195: mov rcx, r10
    rcx = v7567;

    // 0x140592198: add rax, r10
    rax = v7567;

    // 0x1405921a9: add rax, rdx
    rax = v7783;

    // 0x1405921ac: sub r13, rdx
    r13 = v7641;

    // 0x1405921af: add r13, rcx
    r13 = v7793;

    // 0x1405921b6: add rax, rsi
    rax = v7797;

    // 0x1405921b9: sub r13, rsi
    r13 = v7813;

    // 0x1405921c0: add r13, rax
    r13 = v7825;

    // 0x1405921c3: mov r15, qword ptr [rbp - 0x50]
    r15 = v7116;

    // 0x1405921ca: mov r14, qword ptr [rbp - 0x68]
    r14 = v3487;

    // 0x1405921ce: or eax, r14d
    rax = t203;

    // 0x1405921d1: lea r9d, [r15 + r14]
    r9 = t204;

    // 0x1405921d5: mov ebx, r9d
    rbx = t204;

    // 0x1405921db: mov eax, r14d
    rax = t205;

    // 0x1405921e4: and eax, r8d
    rax = t206;

    // 0x1405921e7: and ebx, r8d
    rbx = t207;

    // 0x1405921ed: mov rcx, r14
    rcx = v7857;

    // 0x1405921f0: shr rcx, 0x15
    rcx = t208;

    // 0x1405921f4: mov edi, ecx
    rdi = t209;

    // 0x1405921f6: and edi, r8d
    rdi = t210;

    // 0x1405921f9: mov rsi, r15
    rsi = v7853;

    // 0x140592200: lea r8d, [rsi + rcx]
    r8 = t211;

    // 0x140592204: or ecx, esi
    rcx = t212;

    // 0x140592212: seta al
    rax = t213;

    // 0x140592218: add r8d, edx
    r8 = t211;

    // 0x14059221b: mov ebx, r8d
    rbx = t211;

    // 0x140592221: sub r8d, eax
    r8 = t214;

    // 0x140592224: mov r10d, r8d
    r10 = t214;

    // 0x140592227: shl r8, 0x15
    r8 = t215;

    // 0x14059222b: or r9, r8
    r9 = v8018;

    // 0x140592233: and ebx, eax
    rbx = t216;

    // 0x140592235: and r10d, eax
    r10 = t217;

    // 0x140592238: shr r14, 0x2a
    r14 = t218;

    // 0x14059223c: mov r8d, r14d
    r8 = t219;

    // 0x14059223f: and r8d, eax
    r8 = t220;

    // 0x14059224d: lea eax, [r15 + r14]
    rax = t221;

    // 0x140592251: or r14d, r15d
    r14 = t222;

    // 0x14059225d: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4518;

    // 0x140592264: mov r8, qword ptr [rbp - 0x130]
    r8 = v4690;

    // 0x14059226b: mov r12, qword ptr [rbp - 0x128]
    r12 = v4824;

    // 0x140592297: seta r12b
    r12 = t223;

    // 0x14059229b: mov edx, dword ptr [rbp - 0x28]
    rdx = t224;

    // 0x14059229e: add ecx, edx
    rcx = t225;

    // 0x1405922a0: neg ecx
    rcx = t226;

    // 0x1405922ab: sete r8b
    r8 = t227;

    // 0x1405922b9: and r9, rcx
    r9 = t228;

    // 0x1405922bc: mov ebx, r8d
    rbx = t229;

    // 0x1405922bf: and ebx, edx
    rbx = t230;

    // 0x1405922c1: or ebx, r12d
    rbx = t231;

    // 0x1405922c4: add eax, esi
    rax = t221;

    // 0x1405922c6: mov r10d, eax
    r10 = t221;

    // 0x1405922ce: and r10d, ecx
    r10 = t232;

    // 0x1405922d4: sub eax, ebx
    rax = t233;

    // 0x1405922d6: and ecx, eax
    rcx = t234;

    // 0x1405922de: shl rax, 0x2a
    rax = t235;

    // 0x1405922e2: or r9, rax
    r9 = t236;

    // 0x1405922e5: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7116;

    // 0x1405922ed: mov rax, qword ptr [rbp - 0x68]
    rax = v3487;

    // 0x1405922f1: shr rax, 0x3f
    rax = t237;

    // 0x1405922f5: mov edx, eax
    rdx = t238;

    // 0x1405922f7: xor dl, cl
    rdx = t239;

    // 0x1405922f9: or al, cl
    rax = v8333;

    // 0x1405922fb: xor al, dl
    rax = t240;

    // 0x140592324: xor r15b, al
    r15 = t241;

    // 0x140592338: mov rax, qword ptr [rbp - 0x18]
    rax = v6920;

    // 0x14059233c: lea rcx, [rdi + rax + 0xee4aa]
    rcx = t242;

    // 0x140592348: mov rax, qword ptr [rbp - 0x150]
    rax = v2792;

    // 0x140592352: mov rcx, qword ptr [rbp - 0x120]
    rcx = v7439;

    // 0x14059235d: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7531;

    // 0x14059236c: mov r13, rax
    r13 = v8451;

    // 0x14059236f: seta al
    rax = t243;

    // 0x140592372: and r8b, byte ptr [rbp - 0x28]
    r8 = t244;

    // 0x140592376: or r12b, r8b
    r12 = t245;

    // 0x140592379: add ebx, r14d
    rbx = t246;

    // 0x14059237c: neg ebx
    rbx = t247;

    // 0x140592384: sete cl
    rcx = t248;

    // 0x140592387: and cl, r12b
    rcx = t249;

    // 0x14059238a: or cl, al
    rcx = t250;

    // 0x14059238c: xor cl, r15b
    rcx = t251;

    // 0x14059238f: movzx eax, cl
    rax = t252;

    // 0x140592392: shl rax, 0x3f
    rax = t253;

    // 0x140592396: btr r9, 0x3f
    r9 = t254;

    // 0x14059239b: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3435;

    // 0x1405923a2: sub r9, rcx
    r9 = t255;

    // 0x1405923a5: add r9, rax
    r9 = t256;

    // 0x1405923a8: mov r11, qword ptr [rbp - 0x30]
    r11 = v7437;

    // 0x1405923b0: add r9, rcx
    r9 = v8581;

    // 0x1405923cb: mov r9, qword ptr [rbp - 0x180]
    r9 = v2807;

    // 0x1405923d2: lea rax, [rdx + r9]
    rax = v8626;

    // 0x1405923d6: mov r10, qword ptr [rbp - 0x140]
    r10 = v4107;

    // 0x1405923e0: imul rax, qword ptr [rbp - 0x80]
    rax = t257;

    // 0x140592401: add rcx, rdx
    rcx = v8626;

    // 0x140592404: add r8, rdx
    r8 = v8626;

    // 0x14059240d: sub rcx, rax
    rcx = t258;

    // 0x140592410: sub r8, rax
    r8 = t259;

    // 0x140592413: add rax, qword ptr [rbp - 0x100]
    rax = t260;

    // 0x14059241a: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v7374;

    // 0x140592425: sub r8, rcx
    r8 = v8704;

    // 0x140592428: add rax, rcx
    rax = v8712;

    // 0x14059242f: add rax, r8
    rax = v8734;

    // 0x140592439: mov rax, rsi
    rax = v8720;

    // 0x14059243c: mov r8, qword ptr [rbp - 0x110]
    r8 = v3461;

    // 0x140592455: add rcx, r8
    rcx = v8767;

    // 0x140592462: imul rdx, r8
    rdx = t261;

    // 0x140592474: add r8, rdx
    r8 = v8789;

    // 0x14059247b: add r8, rcx
    r8 = v8779;

    // 0x14059248b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7101;

    // 0x14059248f: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3474;

    // 0x140592496: sub rdx, rcx
    rdx = v8841;

    // 0x14059249f: mov r14, qword ptr [rbp - 0x20]
    r14 = v6898;

    // 0x1405924a3: or rax, r14
    rax = v8853;

    // 0x1405924a6: imul rax, rdx
    rax = v8843;

    // 0x1405924aa: add rax, rcx
    rax = v8869;

    // 0x1405924be: mov r11, qword ptr [rbp - 0x160]
    r11 = v3513;

    // 0x1405924cd: mov r10, qword ptr [rbp - 0x168]
    r10 = v3500;

    // 0x1405924d7: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4539;

    // 0x1405924e1: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v4187;

    // 0x1405924ea: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4411;

    // 0x1405924f4: mov eax, dword ptr [rbp - 0xdc]
    rax = t262;

    // 0x1405924fa: and al, byte ptr [rbp - 9]
    rax = t263;

    // 0x1405924fd: movzx eax, al
    rax = t264;

    // 0x140592500: mov r15d, dword ptr [rbp - 0xe0]
    r15 = t265;

    // 0x140592507: and r15d, eax
    r15 = t266;

    // 0x14059250a: mov al, byte ptr [rbp - 5]
    rax = t267;

    // 0x14059250d: and al, byte ptr [rbp - 4]
    rax = t268;

    // 0x140592510: and al, byte ptr [rbp - 6]
    rax = t269;

    // 0x140592513: mov r12d, eax
    r12 = t270;

    // 0x140592516: mov al, byte ptr [rbp - 8]
    rax = t271;

    // 0x140592519: and al, byte ptr [rbp - 7]
    rax = t272;

    // 0x14059251c: and al, byte ptr [rbp - 0x90]
    rax = t273;

    // 0x140592522: or al, r12b
    rax = t274;

    // 0x140592525: movzx eax, al
    rax = t275;

    // 0x140592538: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5411;

    // 0x14059253f: or r9d, r15d
    r9 = t266;

    // 0x140592542: mov r15, qword ptr [rbp - 0xf0]
    r15 = v5454;

    // 0x140592549: or r9d, r15d
    r9 = t266;

    // 0x14059254c: or r9d, eax
    r9 = t266;

    // 0x14059254f: or r9d, edx
    r9 = t266;

    // 0x140592552: mov rax, r9
    rax = v9082;

    // 0x140592555: mul r11
    rax = t276;
    rdx = t277;

    // 0x140592558: imul r10, r9
    r10 = t278;

    // 0x14059255c: mov r9, r10
    r9 = v9096;

    // 0x14059255f: add r9, rdx
    r9 = t279;

    // 0x140592562: add rax, rcx
    rax = t280;

    // 0x140592565: adc r9, r8
    r9 = t281;

    // 0x140592576: mov r9, qword ptr [rbp - 0x178]
    r9 = v3448;

    // 0x14059257d: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3526;

    // 0x140592584: sub rcx, r9
    rcx = t282;

    // 0x140592587: mov rax, rcx
    rax = v9152;

    // 0x14059258a: mov r10, rcx
    r10 = v9152;

    // 0x14059258d: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5376;

    // 0x140592591: imul rax, rdx
    rax = t283;

    // 0x140592595: add r9, rax
    r9 = t284;

    // 0x140592598: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3487;

    // 0x14059259c: sub rcx, r9
    rcx = t285;

    // 0x1405925a3: mov r8, rbx
    r8 = v9050;

    // 0x1405925a6: add r9, rcx
    r9 = v9170;

    // 0x1405925a9: add rcx, rax
    rcx = v9166;

    // 0x1405925ac: sub r10, rcx
    r10 = t286;

    // 0x1405925b9: imul rcx, rdx
    rcx = t287;

    // 0x1405925bd: mov rbx, rdx
    rbx = v9164;

    // 0x1405925ca: add rax, rcx
    rax = t288;

    // 0x1405925d1: sub rcx, rax
    rcx = v9220;

    // 0x1405925de: add rdx, rcx
    rdx = t289;

    // 0x1405925e5: sub rcx, rdx
    rcx = v9240;

    // 0x1405925e8: add rdi, rcx
    rdi = t290;

    // 0x1405925ef: or rsi, r15
    rsi = v9066;

    // 0x1405925f6: add r10, r9
    r10 = v9194;

    // 0x1405925f9: mov r8, qword ptr [rbp - 0x88]
    r8 = v7131;

    // 0x140592600: sub r8, r10
    r8 = t291;

    // 0x140592608: add r8, r10
    r8 = v9293;

    // 0x140592612: mov r9, qword ptr [rbp - 0x148]
    r9 = v4841;

    // 0x140592619: mov r10, qword ptr [rbp - 0x138]
    r10 = v5523;

    // 0x140592620: sub r10, r9
    r10 = t292;

    // 0x14059262d: add r8, r10
    r8 = t293;

    // 0x140592634: add r8, r9
    r8 = v9334;

    // 0x140592641: sub r9, r8
    r9 = t294;

    // 0x14059264c: mov r10, qword ptr [rbp - 0x98]
    r10 = v6303;

    // 0x140592653: sub r10, r8
    r10 = t295;

    // 0x140592656: sub r10, r9
    r10 = v9384;

    // 0x140592659: mov r11, r10
    r11 = v9392;

    // 0x140592666: add r10, r11
    r10 = t296;

    // 0x14059266e: mov r11, qword ptr [rbp - 0x78]
    r11 = v6797;

    // 0x140592672: sub r11, r8
    r11 = t297;

    // 0x140592675: sub r11, r9
    r11 = v9418;

    // 0x140592678: sub r11, r10
    r11 = v9426;

    // 0x14059267b: mov r15, r11
    r15 = v9434;

    // 0x140592688: add r11, r15
    r11 = t298;

    // 0x14059268b: add r8, qword ptr [rbp - 0x118]
    r8 = t299;

    // 0x140592692: add r8, r9
    r8 = v9454;

    // 0x140592695: add r8, r10
    r8 = v9462;

    // 0x1405926a2: add r9, r8
    r9 = t300;

    // 0x1405926a9: add r9, r11
    r9 = v9480;

    // 0x1405926bd: imul r8, rbx
    r8 = t301;

    // 0x1405926c1: sub rcx, rdi
    rcx = v9262;

    // 0x1405926ce: add r9, rcx
    r9 = t302;

    // 0x1405926d6: sub rcx, r9
    rcx = v9517;

    // 0x1405926e3: add r10, rcx
    r10 = t303;

    // 0x1405926ea: add r8, qword ptr [rbp - 0x108]
    r8 = t304;

    // 0x1405926f1: add r8, rax
    r8 = v9561;

    // 0x1405926f4: add r8, rdx
    r8 = v9569;

    // 0x1405926f7: add r8, rdi
    r8 = v9577;

    // 0x1405926fa: add r8, r9
    r8 = v9585;

    // 0x1405926fd: add r8, r10
    r8 = v9593;

    // 0x14059270a: add rax, r8
    rax = t305;

    // 0x14059270d: add rax, qword ptr [rbp - 0x18]
    rax = t306;

    // 0x140592711: mov r12, r13
    r12 = v8501;

    // 0x14059271b: pop rbp
    rbp = v2057;

    // 0x14048679f: mov rsp, r12
    rsp = v9627;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8464;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8477;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7845;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8605;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8746;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8811;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8873;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t307;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9315;

    // 0x14038d2f8: pop rax
    rax = v9687;

    // 0x14038d313: pop rax
    rax = v9956;

    // 0x14038d3d5: pop rbx
    rbx = v9705;

    // 0x14038d3d6: pop rax
    rax = v10003;

    // 0x14021fee5: mov rax, qword ptr [r12 + 0xb8]
    rax = v10065;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v10381;

    // 0x14038efcd: mov rsp, r12
    rsp = v10348;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t308;
    zmm0 = t309;
    zmm0 = t310;
    zmm0 = t311;
    zmm0 = t312;
    zmm0 = t313;
    zmm0 = t314;
    zmm0 = t315;
    zmm0 = t316;
    zmm0 = t317;

    // 0x14038f004: mov r12, rsp
    r12 = v10421;

    // 0x140ed4edd: mov rcx, qword ptr [r12]
    rcx = v9655;

    // 0x140ed4ee1: mov rdx, qword ptr [r12 + 0x48]
    rdx = v9667;

    // 0x140ed4ee6: mov rsi, qword ptr [r12 + 0x80]
    rsi = v9675;

    // 0x140ed4efe: mov r8, qword ptr [r12 + 0x118]
    r8 = v9697;

    // 0x140ed4f06: mov r9, qword ptr [r12 + 0x148]
    r9 = v10078;

    // 0x140ed4f0e: mov r10, qword ptr [r12 + 0x150]
    r10 = v9707;

    // 0x14042d442: mov rbp, qword ptr [r12 + 0x190]
    rbp = v11553;

    // 0x140080a06: mov rbp, rsp
    rbp = v11592;

    // 0x140080a0a: mov r8, qword ptr [r12 + 0xa0]
    r8 = v11523;

    // 0x140080a1a: mov rcx, qword ptr [r12 + 0x168]
    rcx = v9712;

    // 0x140080a22: mov rdx, qword ptr [r12 + 0x190]
    rdx = v11577;

    // 0x140080a3f: xor rsi, rcx
    rsi = t318;

    // 0x140080a59: cmove r11, r8
    r11 = v11626;

    // 0x140080a5d: cmovne r10, qword ptr [r12]
    r10 = v11655;

    // 0x140080a62: mov r8, qword ptr [r12 + 0x28]
    r8 = v9661;

    // 0x140080a67: mov rbx, qword ptr [r12 + 0x80]
    rbx = v9675;

    // 0x140080a6f: cmove rbx, r8
    rbx = v11675;

    // 0x140080a73: cmovne rdx, qword ptr [r12 + 0xe8]
    rdx = v11624;

    // 0x140080a7c: mov r14, qword ptr [r12 + 0x148]
    r14 = v10078;

    // 0x140080a84: cmove r14, rcx
    r14 = v11622;

    // 0x140080a91: cmovne r9, r8
    r9 = v11698;

    // 0x140080ac2: cmovne rsi, rcx
    rsi = v11638;

    // 0x140080ace: cmovne rax, rdi
    rax = v11647;

    // 0x140080ad6: pop rbp
    rbp = v11575;

    // 0x1403fe230: mov rsp, r12
    rsp = v11396;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v11673;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v11700;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v9667;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v11679;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v9685;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v11681;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v9689;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v9691;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v11486;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v11685;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = t319;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v11768;

    // 0x14038d2f8: pop rax
    rax = v11841;

    // 0x14038d313: pop rax
    rax = v12110;

    // 0x14038d3d5: pop rbx
    rbx = v11859;

    // 0x14038d3d6: pop rax
    rax = v12157;

    // 0x14189ddb2: mov rax, qword ptr [r12 + 0xb8]
    rax = v12219;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v12535;

    // 0x14038efcd: mov rsp, r12
    rsp = v12502;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t320;
    zmm0 = t321;
    zmm0 = t322;
    zmm0 = t323;
    zmm0 = t324;
    zmm0 = t325;
    zmm0 = t326;

    // 0x14038f004: mov r12, rsp
    r12 = v12575;

    // 0x141d0f85d: mov r9, qword ptr [r12 + 0x48]
    r9 = v11821;

    // 0x141d0f862: mov r10, qword ptr [r12 + 0x80]
    r10 = v11829;

    // 0x141d0f87a: mov r11, qword ptr [r12 + 0xf0]
    r11 = v11843;

    // 0x141d0f882: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v11845;

    // 0x141d0f892: mov r15, qword ptr [r12 + 0x148]
    r15 = v12232;

    // 0x141d0f8a2: mov rdx, qword ptr [r12 + 0x168]
    rdx = v11866;

    // 0x141d0f8fe: xor rsi, rdx
    rsi = t327;

    // 0x141d0f943: xor rsi, rdx
    rsi = t328;

    // 0x141d0f964: xor rcx, rdx
    rcx = t329;

    // 0x14130e962: mov rax, qword ptr [r12 + 0xa0]
    rax = v13773;

    // 0x14130e97a: mov rsi, qword ptr [r12 + 0x148]
    rsi = v13849;

    // 0x14045d391: mov rsp, r12
    rsp = v13547;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v13883;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v13729;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v13744;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v11839;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = 0x2000000;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v13810;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v13828;

    // 0x14038d470: mov r10, qword ptr [rsp + 0x128]
    r10 = 0x0;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v13849;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = t330;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v13881;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v14000;

    // 0x1401b0888: mov rdi, rcx
    rdi = v13943;

    // 0x1401b0895: mov rdx, rcx
    rdx = v13943;

    // 0x1401b0898: imul rdx, rax
    rdx = t331;

    // 0x1401b089c: mov rbx, rdx
    rbx = v14074;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t332;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v14074;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t333;

    // 0x1401b08aa: shr rbx, cl
    rbx = t334;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t335;

    // 0x1401b08b0: imul rbx, rax
    rbx = t336;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t337;

    // 0x1401b08c1: imul rax, rbx
    rax = t338;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t339;

    // 0x1401b08d2: xor rcx, rax
    rcx = t340;

    // 0x1401b08df: imul rax, rbx
    rax = t341;

    // 0x1401b08ed: xor r8, rax
    r8 = t342;

    // 0x1401b08fa: imul rax, rbx
    rax = t343;

    // 0x1401b0905: sub r9, rax
    r9 = t344;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fedf8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t345;
    *(uint8_t*)0x7fff001fee4e = t346;
    *(uint8_t*)0x7fff001fee4d = t347;
    *(uint8_t*)0x7fff001fee4c = t348;
    *(uint8_t*)0x7fff001fee4b = t349;
    *(uint8_t*)0x7fff001fee4a = t350;
    *(uint8_t*)0x7fff001fee49 = t351;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t352;
    *(uint8_t*)0x7fff001fee76 = t353;
    *(uint8_t*)0x7fff001fee75 = t354;
    *(uint8_t*)0x7fff001fee74 = t355;
    *(uint8_t*)0x7fff001fee73 = t356;
    *(uint8_t*)0x7fff001fee72 = t357;
    *(uint8_t*)0x7fff001fee71 = t358;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t359;
    *(uint8_t*)0x7fff001fee96 = t360;
    *(uint8_t*)0x7fff001fee95 = t361;
    *(uint8_t*)0x7fff001fee94 = t362;
    *(uint8_t*)0x7fff001fee93 = t363;
    *(uint8_t*)0x7fff001fee92 = t364;
    *(uint8_t*)0x7fff001fee91 = t365;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t366;
    *(uint8_t*)0x7fff001feece = t367;
    *(uint8_t*)0x7fff001feecd = t368;
    *(uint8_t*)0x7fff001feecc = t369;
    *(uint8_t*)0x7fff001feecb = t370;
    *(uint8_t*)0x7fff001feeca = t371;
    *(uint8_t*)0x7fff001feec9 = t372;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t373;
    *(uint8_t*)0x7fff001fee26 = t374;
    *(uint8_t*)0x7fff001fee25 = t375;
    *(uint8_t*)0x7fff001fee24 = t376;
    *(uint8_t*)0x7fff001fee23 = t377;
    *(uint8_t*)0x7fff001fee22 = t378;
    *(uint8_t*)0x7fff001fee21 = t379;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t380;
    *(uint8_t*)0x7fff001fef2e = t381;
    *(uint8_t*)0x7fff001fef2d = t382;
    *(uint8_t*)0x7fff001fef2c = t383;
    *(uint8_t*)0x7fff001fef2b = t384;
    *(uint8_t*)0x7fff001fef2a = t385;
    *(uint8_t*)0x7fff001fef29 = t386;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t387;
    *(uint8_t*)0x7fff001fef3e = t388;
    *(uint8_t*)0x7fff001fef3d = t389;
    *(uint8_t*)0x7fff001fef3c = t390;
    *(uint8_t*)0x7fff001fef3b = t391;
    *(uint8_t*)0x7fff001fef3a = t392;
    *(uint8_t*)0x7fff001fef39 = t393;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t394;
    *(uint8_t*)0x7fff001fef46 = t395;
    *(uint8_t*)0x7fff001fef45 = t396;
    *(uint8_t*)0x7fff001fef44 = t397;
    *(uint8_t*)0x7fff001fef43 = t398;
    *(uint8_t*)0x7fff001fef42 = t399;
    *(uint8_t*)0x7fff001fef41 = t400;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t401;
    *(uint8_t*)0x7fff001fef66 = t402;
    *(uint8_t*)0x7fff001fef65 = t403;
    *(uint8_t*)0x7fff001fef64 = t404;
    *(uint8_t*)0x7fff001fef63 = t405;
    *(uint8_t*)0x7fff001fef62 = t406;
    *(uint8_t*)0x7fff001fef61 = t407;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t408;
    *(uint8_t*)0x7fff001fef96 = t409;
    *(uint8_t*)0x7fff001fef95 = t410;
    *(uint8_t*)0x7fff001fef94 = t411;
    *(uint8_t*)0x7fff001fef93 = t412;
    *(uint8_t*)0x7fff001fef92 = t413;
    *(uint8_t*)0x7fff001fef91 = t414;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t415;
    *(uint8_t*)0x7fff001fef9e = t416;
    *(uint8_t*)0x7fff001fef9d = t417;
    *(uint8_t*)0x7fff001fef9c = t418;
    *(uint8_t*)0x7fff001fef9b = t419;
    *(uint8_t*)0x7fff001fef9a = t420;
    *(uint8_t*)0x7fff001fef99 = t421;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t422;
    *(uint8_t*)0x7fff001fefb6 = t423;
    *(uint8_t*)0x7fff001fefb5 = t424;
    *(uint8_t*)0x7fff001fefb4 = t425;
    *(uint8_t*)0x7fff001fefb3 = t426;
    *(uint8_t*)0x7fff001fefb2 = t427;
    *(uint8_t*)0x7fff001fefb1 = t428;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140393f1f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140019cde: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140019cef: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1405910fb: push rbp
    *(uint8_t*)0x7fff001fee37 = t401;
    *(uint8_t*)0x7fff001fee36 = t402;
    *(uint8_t*)0x7fff001fee35 = t403;
    *(uint8_t*)0x7fff001fee34 = t404;
    *(uint8_t*)0x7fff001fee33 = t405;
    *(uint8_t*)0x7fff001fee32 = t406;
    *(uint8_t*)0x7fff001fee31 = t407;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140591111: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v2794;

    // 0x140591141: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe7ed317a668dbeea;

    // 0x14059114a: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2837;

    // 0x140591158: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2854;

    // 0x140591186: mov qword ptr [rbp - 0x180], rsi
    *(uint64_t*)0x7fff001fecb0 = v2807;

    // 0x1405911e9: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14059121d: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14059122f: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14059127c: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140591289: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405912cb: mov qword ptr [rbp - 0x150], r13
    *(uint64_t*)0x7fff001fece0 = v2792;

    // 0x1405912e6: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t429;
    *(uint8_t*)0x7fff001fed76 = t430;
    *(uint8_t*)0x7fff001fed75 = t431;
    *(uint8_t*)0x7fff001fed74 = t432;
    *(uint8_t*)0x7fff001fed73 = t433;
    *(uint8_t*)0x7fff001fed72 = t434;
    *(uint8_t*)0x7fff001fed71 = t435;
    *(uint64_t*)0x7fff001fed70 = v3343;

    // 0x1405912f4: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t436;
    *(uint8_t*)0x7fff001fed7e = t437;
    *(uint8_t*)0x7fff001fed7d = t438;
    *(uint8_t*)0x7fff001fed7c = t439;
    *(uint8_t*)0x7fff001fed7b = t440;
    *(uint8_t*)0x7fff001fed7a = t441;
    *(uint8_t*)0x7fff001fed79 = t442;
    *(uint64_t*)0x7fff001fed78 = v3362;

    // 0x1405912ff: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v3381;

    // 0x14059130a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t443;
    *(uint8_t*)0x7fff001fed96 = t444;
    *(uint8_t*)0x7fff001fed95 = t445;
    *(uint8_t*)0x7fff001fed94 = t446;
    *(uint8_t*)0x7fff001fed93 = t447;
    *(uint8_t*)0x7fff001fed92 = t448;
    *(uint8_t*)0x7fff001fed91 = t449;
    *(uint64_t*)0x7fff001fed90 = v3394;

    // 0x140591319: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t450;
    *(uint8_t*)0x7fff001fee1e = t451;
    *(uint8_t*)0x7fff001fee1d = t452;
    *(uint8_t*)0x7fff001fee1c = t453;
    *(uint8_t*)0x7fff001fee1b = t454;
    *(uint8_t*)0x7fff001fee1a = t455;
    *(uint8_t*)0x7fff001fee19 = t456;
    *(uint64_t*)0x7fff001fee18 = v3409;

    // 0x140591324: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t457;
    *(uint8_t*)0x7fff001fee06 = t458;
    *(uint8_t*)0x7fff001fee05 = t459;
    *(uint8_t*)0x7fff001fee04 = t460;
    *(uint8_t*)0x7fff001fee03 = t461;
    *(uint8_t*)0x7fff001fee02 = t462;
    *(uint8_t*)0x7fff001fee01 = t463;
    *(uint64_t*)0x7fff001fee00 = v3422;

    // 0x14059132f: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t464;
    *(uint8_t*)0x7fff001fecde = t465;
    *(uint8_t*)0x7fff001fecdd = t466;
    *(uint8_t*)0x7fff001fecdc = t467;
    *(uint8_t*)0x7fff001fecdb = t468;
    *(uint8_t*)0x7fff001fecda = t469;
    *(uint8_t*)0x7fff001fecd9 = t470;
    *(uint64_t*)0x7fff001fecd8 = v3435;

    // 0x14059133d: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t471;
    *(uint8_t*)0x7fff001fecbe = t472;
    *(uint8_t*)0x7fff001fecbd = t473;
    *(uint8_t*)0x7fff001fecbc = t474;
    *(uint8_t*)0x7fff001fecbb = t475;
    *(uint8_t*)0x7fff001fecba = t476;
    *(uint8_t*)0x7fff001fecb9 = t477;
    *(uint64_t*)0x7fff001fecb8 = v3448;

    // 0x14059134b: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t478;
    *(uint8_t*)0x7fff001fed26 = t479;
    *(uint8_t*)0x7fff001fed25 = t480;
    *(uint8_t*)0x7fff001fed24 = t481;
    *(uint8_t*)0x7fff001fed23 = t482;
    *(uint8_t*)0x7fff001fed22 = t483;
    *(uint8_t*)0x7fff001fed21 = t484;
    *(uint64_t*)0x7fff001fed20 = v3461;

    // 0x140591359: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t485;
    *(uint8_t*)0x7fff001fed66 = t486;
    *(uint8_t*)0x7fff001fed65 = t487;
    *(uint8_t*)0x7fff001fed64 = t488;
    *(uint8_t*)0x7fff001fed63 = t489;
    *(uint8_t*)0x7fff001fed62 = t490;
    *(uint8_t*)0x7fff001fed61 = t491;
    *(uint64_t*)0x7fff001fed60 = v3474;

    // 0x140591367: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t492;
    *(uint8_t*)0x7fff001fedce = t493;
    *(uint8_t*)0x7fff001fedcd = t494;
    *(uint8_t*)0x7fff001fedcc = t495;
    *(uint8_t*)0x7fff001fedcb = t496;
    *(uint8_t*)0x7fff001fedca = t497;
    *(uint8_t*)0x7fff001fedc9 = t498;
    *(uint64_t*)0x7fff001fedc8 = v3487;

    // 0x140591372: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v3500;

    // 0x140591380: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v3513;

    // 0x14059138e: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t499;
    *(uint8_t*)0x7fff001fecc6 = t500;
    *(uint8_t*)0x7fff001fecc5 = t501;
    *(uint8_t*)0x7fff001fecc4 = t502;
    *(uint8_t*)0x7fff001fecc3 = t503;
    *(uint8_t*)0x7fff001fecc2 = t504;
    *(uint8_t*)0x7fff001fecc1 = t505;
    *(uint64_t*)0x7fff001fecc0 = v3526;

    // 0x14059139f: mov qword ptr [r8 + r11], rcx
    *(uint8_t*)0x140329167 = 0xd5;
    *(uint8_t*)0x140329166 = 0x79;
    *(uint8_t*)0x140329165 = 0x94;
    *(uint8_t*)0x140329164 = 0xbc;
    *(uint8_t*)0x140329163 = 0x48;
    *(uint8_t*)0x140329162 = 0xfc;
    *(uint8_t*)0x140329161 = 0x34;
    *(uint64_t*)0x140329160 = v3292;

    // 0x1405913b3: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3562;

    // 0x1405913d2: movups xmmword ptr [rdx + rax], xmm0
    *(uint8_t*)0x7fff001ff18f = 0x0;
    *(uint8_t*)0x7fff001ff18e = 0x0;
    *(uint8_t*)0x7fff001ff18d = 0x0;
    *(uint8_t*)0x7fff001ff18c = 0x0;
    *(uint8_t*)0x7fff001ff18b = 0x0;
    *(uint8_t*)0x7fff001ff18a = 0x0;
    *(uint8_t*)0x7fff001ff189 = 0x0;
    *(uint8_t*)0x7fff001ff188 = 0x0;
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint128_t*)0x7fff001ff180 = 0x0;

    // 0x140591418: mov dword ptr [r8 + rdx], esi
    *(uint8_t*)0x7fff001ff193 = 0xd6;
    *(uint8_t*)0x7fff001ff192 = 0x63;
    *(uint8_t*)0x7fff001ff191 = 0x3;
    *(uint8_t*)0x7fff001ff190 = 0x45;
    *(uint32_t*)0x7fff001ff190 = 0xd6630345;

    // 0x140591451: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3746;

    // 0x140591485: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3816;

    // 0x1405914b3: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3876;

    // 0x1405914db: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3407;

    // 0x1405914e5: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3947;

    // 0x140591513: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4005;

    // 0x14059152b: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4038;

    // 0x140591550: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4080;

    // 0x14059156e: mov qword ptr [rbp - 0x140], r8
    *(uint64_t*)0x7fff001fecf0 = v4107;

    // 0x140591588: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v4137;

    // 0x140591599: cmp rbx, r12
    *(bytes<0>*)<sym> = 0x7c03e4e1656da419;

    // 0x1405915ac: cmp rbx, r12
    *(bytes<0>*)<sym> = 0x7c03e4e1656da41a;

    // 0x1405915c2: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v4127;

    // 0x14059163f: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v4187;

    // 0x14059164a: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4343;

    // 0x140591652: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v4358;

    // 0x14059165a: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v4373;

    // 0x140591675: cmp rbx, r13
    *(bytes<0>*)<sym> = 0xd43c8e439ab92b36;

    // 0x14059167e: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4411;

    // 0x1405916b3: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t506;
    *(uint8_t*)0x7fff001fedc6 = t507;
    *(uint8_t*)0x7fff001fedc5 = t508;
    *(uint8_t*)0x7fff001fedc4 = t509;
    *(uint8_t*)0x7fff001fedc3 = t510;
    *(uint8_t*)0x7fff001fedc2 = t511;
    *(uint8_t*)0x7fff001fedc1 = t512;
    *(uint64_t*)0x7fff001fedc0 = v4489;

    // 0x1405916c0: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v4518;

    // 0x140591765: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v4690;

    // 0x1405917d2: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v4824;

    // 0x1405917df: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t513;
    *(uint8_t*)0x7fff001fecee = t514;
    *(uint8_t*)0x7fff001feced = t515;
    *(uint8_t*)0x7fff001fecec = t516;
    *(uint8_t*)0x7fff001feceb = t517;
    *(uint8_t*)0x7fff001fecea = t518;
    *(uint8_t*)0x7fff001fece9 = t519;
    *(uint64_t*)0x7fff001fece8 = v4841;

    // 0x140591802: cmp r13, rax
    *(bytes<0>*)<sym> = t520;

    // 0x140591808: mov edi, ecx
    *(bytes<0>*)<sym> = t521;

    // 0x14059180a: mov dword ptr [rbp - 0xe0], ecx
    *(uint32_t*)0x7fff001fed50 = t521;

    // 0x14059185e: cmp r13, rax
    *(bytes<0>*)<sym> = t522;

    // 0x140591864: mov byte ptr [rbp - 9], bl
    *(uint8_t*)0x7fff001fee27 = t523;
    *(uint8_t*)0x7fff001fee27 = t523;

    // 0x140591897: movups xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x6000000003ef = 0xff;
    *(uint8_t*)0x6000000003ee = 0x8d;
    *(uint8_t*)0x6000000003ed = 0x45;
    *(uint8_t*)0x6000000003ec = 0xd3;
    *(uint8_t*)0x6000000003eb = 0x8b;
    *(uint8_t*)0x6000000003ea = 0xc9;
    *(uint8_t*)0x6000000003e9 = 0x33;
    *(uint8_t*)0x6000000003e8 = 0x45;
    *(uint8_t*)0x6000000003e7 = 0x80;
    *(uint8_t*)0x6000000003e6 = 0x0;
    *(uint8_t*)0x6000000003e5 = 0x0;
    *(uint8_t*)0x6000000003e4 = 0x0;
    *(uint8_t*)0x6000000003e3 = 0x0;
    *(uint8_t*)0x6000000003e2 = 0x0;
    *(uint8_t*)0x6000000003e1 = 0x0;
    *(uint128_t*)0x6000000003e0 = 0xff8d45d38bc933458000000000000007;

    // 0x1405918b4: cmp r12, rax
    *(bytes<0>*)<sym> = t524;

    // 0x1405918ba: mov edi, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x1405918bc: mov dword ptr [rbp - 0xdc], ecx
    *(uint8_t*)0x7fff001fed54 = t526;
    *(uint32_t*)0x7fff001fed54 = t525;

    // 0x1405919bf: movzx edx, bl
    *(bytes<0>*)<sym> = t527;
    *(bytes<0>*)<sym> = t528;

    // 0x1405919c2: and edx, edi
    *(bytes<0>*)<sym> = t529;

    // 0x1405919c4: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t530;
    *(uint8_t*)0x7fff001fedf6 = t531;
    *(uint8_t*)0x7fff001fedf5 = t532;
    *(uint8_t*)0x7fff001fedf4 = t533;
    *(uint8_t*)0x7fff001fedf3 = t534;
    *(uint8_t*)0x7fff001fedf2 = t535;
    *(uint8_t*)0x7fff001fedf1 = t536;
    *(uint64_t*)0x7fff001fedf0 = v5376;

    // 0x1405919cc: mov qword ptr [rbp - 0xc8], r11
    *(uint64_t*)0x7fff001fed68 = v4539;

    // 0x1405919d9: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v5411;

    // 0x1405919ff: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v5454;

    // 0x140591a32: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v5523;

    // 0x140591acc: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v5704;

    // 0x140591ad7: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5717;

    // 0x140591ae8: cmp rsi, rax
    *(bytes<0>*)<sym> = t537;

    // 0x140591b29: movdqu xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x6000000003df = 0x0;
    *(uint8_t*)0x6000000003de = 0x0;
    *(uint8_t*)0x6000000003dd = 0x0;
    *(uint8_t*)0x6000000003dc = 0x0;
    *(uint8_t*)0x6000000003db = 0x45;
    *(uint8_t*)0x6000000003da = 0x47;
    *(uint8_t*)0x6000000003d9 = 0x41;
    *(uint8_t*)0x6000000003d8 = 0x50;
    *(uint8_t*)0x6000000003d7 = 0x0;
    *(uint8_t*)0x6000000003d6 = 0x0;
    *(uint8_t*)0x6000000003d5 = 0x0;
    *(uint8_t*)0x6000000003d4 = 0x0;
    *(uint8_t*)0x6000000003d3 = 0x0;
    *(uint8_t*)0x6000000003d2 = 0x0;
    *(uint8_t*)0x6000000003d1 = 0x0;
    *(uint128_t*)0x6000000003d0 = 0x454741500000000000000001;

    // 0x140591b42: cmp r10, rax
    *(bytes<0>*)<sym> = t538;

    // 0x140591b8c: cmp r10, rax
    *(bytes<0>*)<sym> = t539;

    // 0x140591b93: mov byte ptr [rbp - 7], dil
    *(uint8_t*)0x7fff001fee29 = t540;
    *(uint8_t*)0x7fff001fee29 = t540;

    // 0x140591c03: cmp r12, rax
    *(bytes<0>*)<sym> = t541;

    // 0x140591c0a: mov byte ptr [rbp - 5], r12b
    *(uint8_t*)0x7fff001fee2b = t542;
    *(uint8_t*)0x7fff001fee2b = t542;

    // 0x140591c48: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x6000000003f7 = t543;
    *(uint8_t*)0x6000000003f6 = t544;
    *(uint8_t*)0x6000000003f5 = t545;
    *(uint8_t*)0x6000000003f4 = t546;
    *(uint8_t*)0x6000000003f3 = t547;
    *(uint8_t*)0x6000000003f2 = t548;
    *(uint8_t*)0x6000000003f1 = t549;
    *(uint64_t*)0x6000000003f0 = v6109;

    // 0x140591c60: cmp r14, rax
    *(bytes<0>*)<sym> = t550;

    // 0x140591c71: mov qword ptr [rcx + r8], rax
    *(uint8_t*)0x7 = t551;
    *(uint8_t*)0x6 = t552;
    *(uint8_t*)0x5 = t553;
    *(uint8_t*)0x4 = t554;
    *(uint8_t*)0x3 = t555;
    *(uint8_t*)0x2 = t556;
    *(uint8_t*)0x1 = t557;
    *(uint64_t*)0x0 = v6152;

    // 0x140591c79: mov byte ptr [rbp - 6], r11b
    *(uint8_t*)0x7fff001fee2a = t558;
    *(uint8_t*)0x7fff001fee2a = t558;

    // 0x140591cb6: cmp r8, rax
    *(bytes<0>*)<sym> = t559;

    // 0x140591cbd: mov byte ptr [rbp - 4], r12b
    *(uint8_t*)0x7fff001fee2c = t560;
    *(uint8_t*)0x7fff001fee2c = t560;

    // 0x140591ced: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t561;
    *(uint8_t*)0x7fff001fed9e = t562;
    *(uint8_t*)0x7fff001fed9d = t563;
    *(uint8_t*)0x7fff001fed9c = t564;
    *(uint8_t*)0x7fff001fed9b = t565;
    *(uint8_t*)0x7fff001fed9a = t566;
    *(uint8_t*)0x7fff001fed99 = t567;
    *(uint64_t*)0x7fff001fed98 = v6303;

    // 0x140591d7f: movzx eax, r11b
    *(bytes<0>*)<sym> = t568;
    *(bytes<0>*)<sym> = t569;

    // 0x140591d86: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6479;

    // 0x140591da5: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t570;
    *(uint8_t*)0x7fff001fee1e = t571;
    *(uint8_t*)0x7fff001fee1d = t572;
    *(uint8_t*)0x7fff001fee1c = t573;
    *(uint8_t*)0x7fff001fee1b = t574;
    *(uint8_t*)0x7fff001fee1a = t575;
    *(uint8_t*)0x7fff001fee19 = t576;
    *(uint64_t*)0x7fff001fee18 = v6514;

    // 0x140591db9: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6543;

    // 0x140591dce: cmp r14, rax
    *(bytes<0>*)<sym> = 0x5cff912d2c4430d1;

    // 0x140591e12: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb1144f0b04d2ddd5;

    // 0x140591e56: cmp r11, rax
    *(bytes<0>*)<sym> = 0x77cb7614cdcf22fa;

    // 0x140591e90: mov qword ptr [r11 + r12], rcx
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x7f;
    *(uint8_t*)0xc = 0xff;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x1f;
    *(uint8_t*)0x9 = 0xf0;
    *(uint64_t*)0x8 = v6769;

    // 0x140591e9e: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v6797;

    // 0x140591ed0: mov eax, r13d
    *(bytes<0>*)<sym> = t577;

    // 0x140591ede: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6898;

    // 0x140591ee9: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t578;
    *(uint8_t*)0x7fff001fee1e = t579;
    *(uint8_t*)0x7fff001fee1d = t580;
    *(uint8_t*)0x7fff001fee1c = t581;
    *(uint8_t*)0x7fff001fee1b = t582;
    *(uint8_t*)0x7fff001fee1a = t583;
    *(uint8_t*)0x7fff001fee19 = t584;
    *(uint64_t*)0x7fff001fee18 = v6920;

    // 0x140591f70: and esi, 0x54f99e0
    *(bytes<0>*)<sym> = t585;

    // 0x140591f78: cmp rcx, r11
    *(bytes<0>*)<sym> = t586;

    // 0x140591f7e: or eax, esi
    *(bytes<0>*)<sym> = t587;

    // 0x140591f80: cmp r11, rbx
    *(bytes<0>*)<sym> = t588;

    // 0x140591f92: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v7101;

    // 0x140591f9e: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v7116;

    // 0x140591fad: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v7131;

    // 0x140591fb4: adc r9d, 0
    *(bytes<0>*)<sym> = t589;

    // 0x140591fb8: sub r9d, eax
    *(bytes<0>*)<sym> = t590;

    // 0x140591fbb: add r9d, 0x6a7ccf0
    *(bytes<0>*)<sym> = t591;

    // 0x140592047: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v7374;

    // 0x140592073: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t592;
    *(uint8_t*)0x7fff001fed16 = t593;
    *(uint8_t*)0x7fff001fed15 = t594;
    *(uint8_t*)0x7fff001fed14 = t595;
    *(uint8_t*)0x7fff001fed13 = t596;
    *(uint8_t*)0x7fff001fed12 = t597;
    *(uint8_t*)0x7fff001fed11 = t598;
    *(uint64_t*)0x7fff001fed10 = v7439;

    // 0x140592084: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t599;
    *(uint8_t*)0x7fff001fedb6 = t600;
    *(uint8_t*)0x7fff001fedb5 = t601;
    *(uint8_t*)0x7fff001fedb4 = t602;
    *(uint8_t*)0x7fff001fedb3 = t534;
    *(uint8_t*)0x7fff001fedb2 = t535;
    *(uint8_t*)0x7fff001fedb1 = t536;
    *(uint64_t*)0x7fff001fedb0 = v7467;

    // 0x1405920ab: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v7437;

    // 0x1405920b2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t603;
    *(uint8_t*)0x7fff001fed76 = t604;
    *(uint8_t*)0x7fff001fed75 = t605;
    *(uint8_t*)0x7fff001fed74 = t606;
    *(uint8_t*)0x7fff001fed73 = t607;
    *(uint8_t*)0x7fff001fed72 = t608;
    *(uint8_t*)0x7fff001fed71 = t609;
    *(uint64_t*)0x7fff001fed70 = v7531;

    // 0x1405921ce: or eax, r14d
    *(bytes<0>*)<sym> = t610;

    // 0x1405921d1: lea r9d, [r15 + r14]
    *(bytes<0>*)<sym> = t610;

    // 0x1405921db: mov eax, r14d
    *(bytes<0>*)<sym> = t610;

    // 0x1405921e4: and eax, r8d
    *(bytes<0>*)<sym> = t611;

    // 0x1405921e7: and ebx, r8d
    *(bytes<0>*)<sym> = t612;

    // 0x1405921f4: mov edi, ecx
    *(bytes<0>*)<sym> = t613;

    // 0x1405921f6: and edi, r8d
    *(bytes<0>*)<sym> = t614;

    // 0x140592200: lea r8d, [rsi + rcx]
    *(bytes<0>*)<sym> = t613;

    // 0x140592204: or ecx, esi
    *(bytes<0>*)<sym> = t613;

    // 0x140592208: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14059220f: cmp r9d, ebx
    *(bytes<0>*)<sym> = t615;

    // 0x140592215: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = t616;

    // 0x140592221: sub r8d, eax
    *(bytes<0>*)<sym> = t617;

    // 0x140592233: and ebx, eax
    *(bytes<0>*)<sym> = t618;

    // 0x140592235: and r10d, eax
    *(bytes<0>*)<sym> = t619;

    // 0x14059223c: mov r8d, r14d
    *(bytes<0>*)<sym> = t620;

    // 0x14059223f: and r8d, eax
    *(bytes<0>*)<sym> = t621;

    // 0x140592242: mov dword ptr [rbp - 0xb8], r8d
    *(uint8_t*)0x7fff001fed7b = t622;
    *(uint8_t*)0x7fff001fed7a = t623;
    *(uint8_t*)0x7fff001fed79 = t624;
    *(uint32_t*)0x7fff001fed78 = v8060;

    // 0x14059224d: lea eax, [r15 + r14]
    *(bytes<0>*)<sym> = t620;

    // 0x140592251: or r14d, r15d
    *(bytes<0>*)<sym> = t620;

    // 0x140592257: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140592272: mov qword ptr [r12 + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x22;
    *(uint8_t*)0x7fff001ff009 = 0x94;
    *(uint64_t*)0x7fff001ff008 = v8112;

    // 0x140592276: mov dword ptr [rbp - 0xb0], edx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x140592280: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140592294: cmp r10d, ebx
    *(bytes<0>*)<sym> = t625;

    // 0x14059229b: mov edx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t616;

    // 0x14059229e: add ecx, edx
    *(bytes<0>*)<sym> = t626;

    // 0x1405922a0: neg ecx
    *(bytes<0>*)<sym> = t627;

    // 0x1405922a5: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t628;

    // 0x1405922bc: mov ebx, r8d
    *(bytes<0>*)<sym> = t629;

    // 0x1405922bf: and ebx, edx
    *(bytes<0>*)<sym> = t630;

    // 0x1405922c1: or ebx, r12d
    *(bytes<0>*)<sym> = t631;

    // 0x1405922ce: and r10d, ecx
    *(bytes<0>*)<sym> = t632;

    // 0x1405922d4: sub eax, ebx
    *(bytes<0>*)<sym> = t633;

    // 0x1405922d6: and ecx, eax
    *(bytes<0>*)<sym> = t634;

    // 0x1405922d8: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = t635;
    *(uint8_t*)0x7fff001fed8a = t636;
    *(uint8_t*)0x7fff001fed89 = t637;
    *(uint32_t*)0x7fff001fed88 = v8293;

    // 0x1405922f5: mov edx, eax
    *(bytes<0>*)<sym> = t638;

    // 0x1405922fd: cmp dword ptr [rbp - 0xb8], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140592314: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140592327: cmp dword ptr [rbp - 0xa8], r10d
    *(bytes<0>*)<sym> = t639;

    // 0x140592344: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t640;
    *(uint8_t*)0x7fff001fee1e = t641;
    *(uint8_t*)0x7fff001fee1d = t642;
    *(uint8_t*)0x7fff001fee1c = t643;
    *(uint8_t*)0x7fff001fee1b = t644;
    *(uint8_t*)0x7fff001fee1a = t645;
    *(uint8_t*)0x7fff001fee19 = t646;
    *(uint64_t*)0x7fff001fee18 = v8438;

    // 0x14059234f: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t640;
    *(uint8_t*)0x7fff001fee46 = t641;
    *(uint8_t*)0x7fff001fee45 = t642;
    *(uint8_t*)0x7fff001fee44 = t643;
    *(uint8_t*)0x7fff001fee43 = t644;
    *(uint8_t*)0x7fff001fee42 = t645;
    *(uint8_t*)0x7fff001fee41 = t646;
    *(uint64_t*)0x7fff001fee40 = v8438;

    // 0x140592359: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t647;
    *(uint8_t*)0x7fff001fee4e = t648;
    *(uint8_t*)0x7fff001fee4d = t649;
    *(uint8_t*)0x7fff001fee4c = t650;
    *(uint8_t*)0x7fff001fee4b = t651;
    *(uint8_t*)0x7fff001fee4a = t652;
    *(uint8_t*)0x7fff001fee49 = t653;
    *(uint64_t*)0x7fff001fee48 = v8464;

    // 0x140592364: mov qword ptr [rax + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t654;
    *(uint8_t*)0x7fff001fee76 = t655;
    *(uint8_t*)0x7fff001fee75 = t656;
    *(uint8_t*)0x7fff001fee74 = t657;
    *(uint8_t*)0x7fff001fee73 = t658;
    *(uint8_t*)0x7fff001fee72 = t659;
    *(uint8_t*)0x7fff001fee71 = t660;
    *(uint64_t*)0x7fff001fee70 = v8477;

    // 0x140592368: mov qword ptr [rax + 0x48], r13
    *(uint64_t*)0x7fff001fee88 = v7845;

    // 0x140592379: add ebx, r14d
    *(bytes<0>*)<sym> = t661;

    // 0x14059237c: neg ebx
    *(bytes<0>*)<sym> = t662;

    // 0x14059237e: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = t663;

    // 0x14059238f: movzx eax, cl
    *(bytes<0>*)<sym> = t664;
    *(bytes<0>*)<sym> = t665;

    // 0x1405923b3: mov qword ptr [r13 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t666;
    *(uint8_t*)0x7fff001fef2e = t667;
    *(uint8_t*)0x7fff001fef2d = t668;
    *(uint8_t*)0x7fff001fef2c = t669;
    *(uint8_t*)0x7fff001fef2b = t670;
    *(uint8_t*)0x7fff001fef2a = t671;
    *(uint8_t*)0x7fff001fef29 = t672;
    *(uint64_t*)0x7fff001fef28 = v8605;

    // 0x140592432: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t673;
    *(uint8_t*)0x7fff001fef36 = t674;
    *(uint8_t*)0x7fff001fef35 = t675;
    *(uint8_t*)0x7fff001fef34 = t676;
    *(uint8_t*)0x7fff001fef33 = t677;
    *(uint8_t*)0x7fff001fef32 = t678;
    *(uint8_t*)0x7fff001fef31 = t679;
    *(uint64_t*)0x7fff001fef30 = v8746;

    // 0x14059247e: mov qword ptr [r13 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t680;
    *(uint8_t*)0x7fff001fef66 = t681;
    *(uint8_t*)0x7fff001fef65 = t682;
    *(uint8_t*)0x7fff001fef64 = t683;
    *(uint8_t*)0x7fff001fef63 = t684;
    *(uint8_t*)0x7fff001fef62 = t685;
    *(uint8_t*)0x7fff001fef61 = t686;
    *(uint64_t*)0x7fff001fef60 = v8811;

    // 0x1405924ad: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t687;
    *(uint8_t*)0x7fff001fef96 = t688;
    *(uint8_t*)0x7fff001fef95 = t689;
    *(uint8_t*)0x7fff001fef94 = t690;
    *(uint8_t*)0x7fff001fef93 = t691;
    *(uint8_t*)0x7fff001fef92 = t692;
    *(uint8_t*)0x7fff001fef91 = t693;
    *(uint64_t*)0x7fff001fef90 = v8873;

    // 0x1405924f4: mov eax, dword ptr [rbp - 0xdc]
    *(bytes<0>*)<sym> = t525;

    // 0x1405924fd: movzx eax, al
    *(bytes<0>*)<sym> = t694;
    *(bytes<0>*)<sym> = t695;

    // 0x140592500: mov r15d, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t521;

    // 0x140592507: and r15d, eax
    *(bytes<0>*)<sym> = t696;

    // 0x140592513: mov r12d, eax
    *(bytes<0>*)<sym> = t697;

    // 0x140592525: movzx eax, al
    *(bytes<0>*)<sym> = t698;
    *(bytes<0>*)<sym> = t699;

    // 0x140592568: mov qword ptr [r13 + 0x168], r9
    *(uint8_t*)0x7fff001fefaf = t700;
    *(uint8_t*)0x7fff001fefae = t701;
    *(uint8_t*)0x7fff001fefad = t702;
    *(uint8_t*)0x7fff001fefac = t703;
    *(uint8_t*)0x7fff001fefab = t704;
    *(uint8_t*)0x7fff001fefaa = t705;
    *(uint8_t*)0x7fff001fefa9 = t706;
    *(uint64_t*)0x7fff001fefa8 = v9118;

    // 0x14059256f: mov qword ptr [r13 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t707;
    *(uint8_t*)0x7fff001fefa6 = t708;
    *(uint8_t*)0x7fff001fefa5 = t709;
    *(uint8_t*)0x7fff001fefa4 = t710;
    *(uint8_t*)0x7fff001fefa3 = t711;
    *(uint8_t*)0x7fff001fefa2 = t712;
    *(uint8_t*)0x7fff001fefa1 = t713;
    *(uint64_t*)0x7fff001fefa0 = v9110;

    // 0x14059260b: mov qword ptr [r13 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t714;
    *(uint8_t*)0x7fff001fefb6 = t715;
    *(uint8_t*)0x7fff001fefb5 = t716;
    *(uint8_t*)0x7fff001fefb4 = t717;
    *(uint8_t*)0x7fff001fefb3 = t718;
    *(uint8_t*)0x7fff001fefb2 = t719;
    *(uint8_t*)0x7fff001fefb1 = t720;
    *(uint64_t*)0x7fff001fefb0 = v9315;

    // 0x1405926ac: mov qword ptr [r13 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t721;
    *(uint8_t*)0x7fff001fefde = t722;
    *(uint8_t*)0x7fff001fefdd = t723;
    *(uint8_t*)0x7fff001fefdc = t724;
    *(uint8_t*)0x7fff001fefdb = t725;
    *(uint8_t*)0x7fff001fefda = t726;
    *(uint8_t*)0x7fff001fefd9 = t727;
    *(uint64_t*)0x7fff001fefd8 = v9492;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t728;

    // 0x1404867af: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x67;
    *(uint64_t*)0x7fff001feff8 = 0x1404867b3;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t729;
    *(uint8_t*)0x7fff001fee3e = t730;
    *(uint8_t*)0x7fff001fee3d = t731;
    *(uint8_t*)0x7fff001fee3c = t732;
    *(uint8_t*)0x7fff001fee3b = t733;
    *(uint8_t*)0x7fff001fee3a = t734;
    *(uint8_t*)0x7fff001fee39 = t735;
    *(uint64_t*)0x7fff001fee38 = v9655;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t736;
    *(uint8_t*)0x7fff001fee66 = t737;
    *(uint8_t*)0x7fff001fee65 = t738;
    *(uint8_t*)0x7fff001fee64 = t739;
    *(uint8_t*)0x7fff001fee63 = t740;
    *(uint8_t*)0x7fff001fee62 = t741;
    *(uint8_t*)0x7fff001fee61 = t742;
    *(uint64_t*)0x7fff001fee60 = v9661;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v9665;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t743;
    *(uint8_t*)0x7fff001fee86 = t744;
    *(uint8_t*)0x7fff001fee85 = t745;
    *(uint8_t*)0x7fff001fee84 = t746;
    *(uint8_t*)0x7fff001fee83 = t747;
    *(uint8_t*)0x7fff001fee82 = t748;
    *(uint8_t*)0x7fff001fee81 = t749;
    *(uint64_t*)0x7fff001fee80 = v9667;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t750;
    *(uint8_t*)0x7fff001feebe = t751;
    *(uint8_t*)0x7fff001feebd = t752;
    *(uint8_t*)0x7fff001feebc = t753;
    *(uint8_t*)0x7fff001feebb = t754;
    *(uint8_t*)0x7fff001feeba = t755;
    *(uint8_t*)0x7fff001feeb9 = t756;
    *(uint64_t*)0x7fff001feeb8 = v9675;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fee2f = t757;
    *(uint8_t*)0x7fff001fee2e = t758;
    *(uint8_t*)0x7fff001fee2d = t759;
    *(uint8_t*)0x7fff001fee2c = t760;
    *(uint8_t*)0x7fff001fee2b = t761;
    *(uint8_t*)0x7fff001fee2a = t762;
    *(uint8_t*)0x7fff001fee29 = t763;
    *(uint64_t*)0x7fff001fee28 = v9687;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v9942;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fee2f = t764;
    *(uint8_t*)0x7fff001fee2e = t765;
    *(uint8_t*)0x7fff001fee2d = t766;
    *(uint8_t*)0x7fff001fee2c = t767;
    *(uint8_t*)0x7fff001fee2b = t768;
    *(uint8_t*)0x7fff001fee2a = t769;
    *(uint8_t*)0x7fff001fee29 = t770;
    *(uint64_t*)0x7fff001fee28 = v9956;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v9990;

    // 0x14038d314: movups xmmword ptr [rsp + 0xb0], xmm7
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = t771;
    *(uint8_t*)0x7fff001fee26 = t772;
    *(uint8_t*)0x7fff001fee25 = t773;
    *(uint8_t*)0x7fff001fee24 = t774;
    *(uint8_t*)0x7fff001fee23 = t775;
    *(uint8_t*)0x7fff001fee22 = t776;
    *(uint8_t*)0x7fff001fee21 = t777;
    *(uint64_t*)0x7fff001fee20 = v10003;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t778;
    *(uint8_t*)0x7fff001fee1e = t779;
    *(uint8_t*)0x7fff001fee1d = t780;
    *(uint8_t*)0x7fff001fee1c = t781;
    *(uint8_t*)0x7fff001fee1b = t782;
    *(uint8_t*)0x7fff001fee1a = t783;
    *(uint8_t*)0x7fff001fee19 = t784;
    *(uint64_t*)0x7fff001fee18 = v9705;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v10065;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t785;
    *(uint8_t*)0x7fff001fef1e = t786;
    *(uint8_t*)0x7fff001fef1d = t787;
    *(uint8_t*)0x7fff001fef1c = t788;
    *(uint8_t*)0x7fff001fef1b = t789;
    *(uint8_t*)0x7fff001fef1a = t790;
    *(uint8_t*)0x7fff001fef19 = t791;
    *(uint64_t*)0x7fff001fef18 = v9685;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = t792;
    *(uint8_t*)0x7fff001fef26 = t793;
    *(uint8_t*)0x7fff001fef25 = t794;
    *(uint8_t*)0x7fff001fef24 = t795;
    *(uint8_t*)0x7fff001fef23 = t796;
    *(uint8_t*)0x7fff001fef22 = t797;
    *(uint8_t*)0x7fff001fef21 = t798;
    *(uint64_t*)0x7fff001fef20 = v10081;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t799;
    *(uint8_t*)0x7fff001fef2e = t800;
    *(uint8_t*)0x7fff001fef2d = t801;
    *(uint8_t*)0x7fff001fef2c = t802;
    *(uint8_t*)0x7fff001fef2b = t803;
    *(uint8_t*)0x7fff001fef2a = t804;
    *(uint8_t*)0x7fff001fef29 = t805;
    *(uint64_t*)0x7fff001fef28 = v9689;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t806;
    *(uint8_t*)0x7fff001fef36 = t807;
    *(uint8_t*)0x7fff001fef35 = t808;
    *(uint8_t*)0x7fff001fef34 = t809;
    *(uint8_t*)0x7fff001fef33 = t810;
    *(uint8_t*)0x7fff001fef32 = t811;
    *(uint8_t*)0x7fff001fef31 = t812;
    *(uint64_t*)0x7fff001fef30 = v9691;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v9693;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t813;
    *(uint8_t*)0x7fff001fef56 = t814;
    *(uint8_t*)0x7fff001fef55 = t815;
    *(uint8_t*)0x7fff001fef54 = t816;
    *(uint8_t*)0x7fff001fef53 = t817;
    *(uint8_t*)0x7fff001fef52 = t818;
    *(uint8_t*)0x7fff001fef51 = t819;
    *(uint64_t*)0x7fff001fef50 = v9697;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v9699;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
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

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t820;
    *(uint8_t*)0x7fff001fef86 = t821;
    *(uint8_t*)0x7fff001fef85 = t822;
    *(uint8_t*)0x7fff001fef84 = t823;
    *(uint8_t*)0x7fff001fef83 = t824;
    *(uint8_t*)0x7fff001fef82 = t825;
    *(uint8_t*)0x7fff001fef81 = t826;
    *(uint64_t*)0x7fff001fef80 = v10078;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t827;
    *(uint8_t*)0x7fff001fef8e = t828;
    *(uint8_t*)0x7fff001fef8d = t829;
    *(uint8_t*)0x7fff001fef8c = t830;
    *(uint8_t*)0x7fff001fef8b = t831;
    *(uint8_t*)0x7fff001fef8a = t832;
    *(uint8_t*)0x7fff001fef89 = t833;
    *(uint64_t*)0x7fff001fef88 = v9707;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = v9127;
    *(uint8_t*)0x7fff001fef9e = v9128;
    *(uint8_t*)0x7fff001fef9d = v9129;
    *(uint8_t*)0x7fff001fef9c = v9130;
    *(uint8_t*)0x7fff001fef9b = v9131;
    *(uint8_t*)0x7fff001fef9a = v9132;
    *(uint8_t*)0x7fff001fef99 = v9133;
    *(uint8_t*)0x7fff001fef97 = v9138;
    *(uint8_t*)0x7fff001fef96 = v9139;
    *(uint8_t*)0x7fff001fef95 = v9140;
    *(uint8_t*)0x7fff001fef94 = v9141;
    *(uint8_t*)0x7fff001fef93 = v9142;
    *(uint8_t*)0x7fff001fef92 = v9143;
    *(uint8_t*)0x7fff001fef91 = v9144;
    *(uint128_t*)0x7fff001fef90 = v9709;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t834;
    *(uint8_t*)0x7fff001fefa6 = t835;
    *(uint8_t*)0x7fff001fefa5 = t836;
    *(uint8_t*)0x7fff001fefa4 = t837;
    *(uint8_t*)0x7fff001fefa3 = t838;
    *(uint8_t*)0x7fff001fefa2 = t839;
    *(uint8_t*)0x7fff001fefa1 = t840;
    *(uint64_t*)0x7fff001fefa0 = v9712;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x14021feed: mov qword ptr [r12 + 0x190], 0xffffffffffffff18
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff18;

    // 0x14021ff00: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v10381;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v10403;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t841;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = v9769;
    *(uint8_t*)0x7fff001fed5e = v9770;
    *(uint8_t*)0x7fff001fed5d = v9771;
    *(uint8_t*)0x7fff001fed5c = v9772;
    *(uint8_t*)0x7fff001fed5b = v9773;
    *(uint8_t*)0x7fff001fed5a = v9774;
    *(uint8_t*)0x7fff001fed59 = v9775;
    *(uint8_t*)0x7fff001fed57 = v9750;
    *(uint8_t*)0x7fff001fed56 = v9751;
    *(uint8_t*)0x7fff001fed55 = v9752;
    *(uint8_t*)0x7fff001fed54 = v9753;
    *(uint8_t*)0x7fff001fed53 = v9754;
    *(uint8_t*)0x7fff001fed52 = v9755;
    *(uint8_t*)0x7fff001fed51 = v9756;
    *(uint128_t*)0x7fff001fed50 = v10436;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t842;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v9799;
    *(uint8_t*)0x7fff001fed7e = v9800;
    *(uint8_t*)0x7fff001fed7d = v9801;
    *(uint8_t*)0x7fff001fed7c = v9802;
    *(uint8_t*)0x7fff001fed7b = v9803;
    *(uint8_t*)0x7fff001fed7a = v9804;
    *(uint8_t*)0x7fff001fed79 = v9805;
    *(uint8_t*)0x7fff001fed77 = v9780;
    *(uint8_t*)0x7fff001fed76 = v9781;
    *(uint8_t*)0x7fff001fed75 = v9782;
    *(uint8_t*)0x7fff001fed74 = v9783;
    *(uint8_t*)0x7fff001fed73 = v9784;
    *(uint8_t*)0x7fff001fed72 = v9785;
    *(uint8_t*)0x7fff001fed71 = v9786;
    *(uint128_t*)0x7fff001fed70 = v10513;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t843;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = v9840;
    *(uint8_t*)0x7fff001fed9e = v9841;
    *(uint8_t*)0x7fff001fed9d = v9842;
    *(uint8_t*)0x7fff001fed9c = v9843;
    *(uint8_t*)0x7fff001fed9b = v9844;
    *(uint8_t*)0x7fff001fed9a = v9845;
    *(uint8_t*)0x7fff001fed99 = v9846;
    *(uint8_t*)0x7fff001fed97 = v9829;
    *(uint8_t*)0x7fff001fed96 = v9830;
    *(uint8_t*)0x7fff001fed95 = v9831;
    *(uint8_t*)0x7fff001fed94 = v9832;
    *(uint8_t*)0x7fff001fed93 = v9833;
    *(uint8_t*)0x7fff001fed92 = v9834;
    *(uint8_t*)0x7fff001fed91 = v9835;
    *(uint128_t*)0x7fff001fed90 = v10590;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t844;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v9946;
    *(uint8_t*)0x7fff001fedde = v9947;
    *(uint8_t*)0x7fff001feddd = v9948;
    *(uint8_t*)0x7fff001feddc = v9949;
    *(uint8_t*)0x7fff001feddb = v9950;
    *(uint8_t*)0x7fff001fedda = v9951;
    *(uint8_t*)0x7fff001fedd9 = v9952;
    *(uint8_t*)0x7fff001fedd7 = v9908;
    *(uint8_t*)0x7fff001fedd6 = v9909;
    *(uint8_t*)0x7fff001fedd5 = v9910;
    *(uint8_t*)0x7fff001fedd4 = v9911;
    *(uint8_t*)0x7fff001fedd3 = v9912;
    *(uint8_t*)0x7fff001fedd2 = v9913;
    *(uint8_t*)0x7fff001fedd1 = v9914;
    *(uint128_t*)0x7fff001fedd0 = v10743;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t845;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = v10136;
    *(uint8_t*)0x7fff001fee3e = v10137;
    *(uint8_t*)0x7fff001fee3d = v10138;
    *(uint8_t*)0x7fff001fee3c = v10139;
    *(uint8_t*)0x7fff001fee3b = v10140;
    *(uint8_t*)0x7fff001fee3a = v10141;
    *(uint8_t*)0x7fff001fee39 = v10142;
    *(uint8_t*)0x7fff001fee37 = v10125;
    *(uint8_t*)0x7fff001fee36 = v10126;
    *(uint8_t*)0x7fff001fee35 = v10127;
    *(uint8_t*)0x7fff001fee34 = v10128;
    *(uint8_t*)0x7fff001fee33 = v10129;
    *(uint8_t*)0x7fff001fee32 = v10130;
    *(uint8_t*)0x7fff001fee31 = v10131;
    *(uint128_t*)0x7fff001fee30 = v10972;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t846;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = v10158;
    *(uint8_t*)0x7fff001fee4e = v10159;
    *(uint8_t*)0x7fff001fee4d = v10160;
    *(uint8_t*)0x7fff001fee4c = v10161;
    *(uint8_t*)0x7fff001fee4b = v10162;
    *(uint8_t*)0x7fff001fee4a = v10163;
    *(uint8_t*)0x7fff001fee49 = v10164;
    *(uint8_t*)0x7fff001fee47 = v10147;
    *(uint8_t*)0x7fff001fee46 = v10148;
    *(uint8_t*)0x7fff001fee45 = v10149;
    *(uint8_t*)0x7fff001fee44 = v10150;
    *(uint8_t*)0x7fff001fee43 = v10151;
    *(uint8_t*)0x7fff001fee42 = v10152;
    *(uint8_t*)0x7fff001fee41 = v10153;
    *(uint128_t*)0x7fff001fee40 = v11011;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t847;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v10199;
    *(uint8_t*)0x7fff001fee6e = v10200;
    *(uint8_t*)0x7fff001fee6d = v10201;
    *(uint8_t*)0x7fff001fee6c = v10202;
    *(uint8_t*)0x7fff001fee6b = v10203;
    *(uint8_t*)0x7fff001fee6a = v10204;
    *(uint8_t*)0x7fff001fee69 = v10205;
    *(uint8_t*)0x7fff001fee67 = v10180;
    *(uint8_t*)0x7fff001fee66 = v10181;
    *(uint8_t*)0x7fff001fee65 = v10182;
    *(uint8_t*)0x7fff001fee64 = v10183;
    *(uint8_t*)0x7fff001fee63 = v10184;
    *(uint8_t*)0x7fff001fee62 = v10185;
    *(uint8_t*)0x7fff001fee61 = v10186;
    *(uint128_t*)0x7fff001fee60 = v11088;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t848;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v10259;
    *(uint8_t*)0x7fff001fee9e = v10260;
    *(uint8_t*)0x7fff001fee9d = v10261;
    *(uint8_t*)0x7fff001fee9c = v10262;
    *(uint8_t*)0x7fff001fee9b = v10263;
    *(uint8_t*)0x7fff001fee9a = v10264;
    *(uint8_t*)0x7fff001fee99 = v10265;
    *(uint8_t*)0x7fff001fee97 = v10240;
    *(uint8_t*)0x7fff001fee96 = v10241;
    *(uint8_t*)0x7fff001fee95 = v10242;
    *(uint8_t*)0x7fff001fee94 = v10243;
    *(uint8_t*)0x7fff001fee93 = v10244;
    *(uint8_t*)0x7fff001fee92 = v10245;
    *(uint8_t*)0x7fff001fee91 = v10246;
    *(uint128_t*)0x7fff001fee90 = v11203;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t849;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = v10289;
    *(uint8_t*)0x7fff001feeae = v10290;
    *(uint8_t*)0x7fff001feead = v10291;
    *(uint8_t*)0x7fff001feeac = v10292;
    *(uint8_t*)0x7fff001feeab = v10293;
    *(uint8_t*)0x7fff001feeaa = v10294;
    *(uint8_t*)0x7fff001feea9 = v10295;
    *(uint8_t*)0x7fff001feea7 = v10270;
    *(uint8_t*)0x7fff001feea6 = v10271;
    *(uint8_t*)0x7fff001feea5 = v10272;
    *(uint8_t*)0x7fff001feea4 = v10273;
    *(uint8_t*)0x7fff001feea3 = v10274;
    *(uint8_t*)0x7fff001feea2 = v10275;
    *(uint8_t*)0x7fff001feea1 = v10276;
    *(uint128_t*)0x7fff001feea0 = v11242;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t850;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v10300;
    *(uint8_t*)0x7fff001feebe = v10301;
    *(uint8_t*)0x7fff001feebd = v10302;
    *(uint8_t*)0x7fff001feebc = v10303;
    *(uint8_t*)0x7fff001feebb = v10304;
    *(uint8_t*)0x7fff001feeba = v10305;
    *(uint8_t*)0x7fff001feeb9 = v10306;
    *(uint8_t*)0x7fff001feeb7 = v10281;
    *(uint8_t*)0x7fff001feeb6 = v10282;
    *(uint8_t*)0x7fff001feeb5 = v10283;
    *(uint8_t*)0x7fff001feeb4 = v10284;
    *(uint8_t*)0x7fff001feeb3 = v10285;
    *(uint8_t*)0x7fff001feeb2 = v10286;
    *(uint8_t*)0x7fff001feeb1 = v10287;
    *(uint128_t*)0x7fff001feeb0 = v11281;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed4f16: mov qword ptr [rdi - 8], r8
    *(uint8_t*)0x7fff001feff7 = t851;
    *(uint8_t*)0x7fff001feff6 = t852;
    *(uint8_t*)0x7fff001feff5 = t853;
    *(uint8_t*)0x7fff001feff4 = t854;
    *(uint8_t*)0x7fff001feff3 = t855;
    *(uint8_t*)0x7fff001feff2 = t856;
    *(uint8_t*)0x7fff001feff1 = t857;
    *(uint64_t*)0x7fff001feff0 = v11425;

    // 0x140ed4f1a: mov qword ptr [rdi - 0x10], rdx
    *(uint8_t*)0x7fff001fefef = t858;
    *(uint8_t*)0x7fff001fefee = t859;
    *(uint8_t*)0x7fff001fefed = t860;
    *(uint8_t*)0x7fff001fefec = t861;
    *(uint8_t*)0x7fff001fefeb = t862;
    *(uint8_t*)0x7fff001fefea = t863;
    *(uint8_t*)0x7fff001fefe9 = t864;
    *(uint64_t*)0x7fff001fefe8 = v11417;

    // 0x140ed4f1e: mov qword ptr [rdi - 0x18], rsi
    *(uint8_t*)0x7fff001fefe7 = t865;
    *(uint8_t*)0x7fff001fefe6 = t866;
    *(uint8_t*)0x7fff001fefe5 = t867;
    *(uint8_t*)0x7fff001fefe4 = t868;
    *(uint8_t*)0x7fff001fefe3 = t869;
    *(uint8_t*)0x7fff001fefe2 = t870;
    *(uint8_t*)0x7fff001fefe1 = t871;
    *(uint64_t*)0x7fff001fefe0 = v11419;

    // 0x140ed4f22: mov qword ptr [rdi - 0x20], r10
    *(uint8_t*)0x7fff001fefdf = t872;
    *(uint8_t*)0x7fff001fefde = t873;
    *(uint8_t*)0x7fff001fefdd = t874;
    *(uint8_t*)0x7fff001fefdc = t875;
    *(uint8_t*)0x7fff001fefdb = t876;
    *(uint8_t*)0x7fff001fefda = t877;
    *(uint8_t*)0x7fff001fefd9 = t878;
    *(uint64_t*)0x7fff001fefd8 = v11429;

    // 0x140ed4f26: mov qword ptr [rdi - 0x28], r9
    *(uint8_t*)0x7fff001fefd7 = t879;
    *(uint8_t*)0x7fff001fefd6 = t880;
    *(uint8_t*)0x7fff001fefd5 = t881;
    *(uint8_t*)0x7fff001fefd4 = t882;
    *(uint8_t*)0x7fff001fefd3 = t883;
    *(uint8_t*)0x7fff001fefd2 = t884;
    *(uint8_t*)0x7fff001fefd1 = t885;
    *(uint64_t*)0x7fff001fefd0 = v11427;

    // 0x140ed4f2e: mov qword ptr [rdi - 0x68], rcx
    *(uint8_t*)0x7fff001fef97 = t886;
    *(uint8_t*)0x7fff001fef96 = t887;
    *(uint8_t*)0x7fff001fef95 = t888;
    *(uint8_t*)0x7fff001fef94 = t889;
    *(uint8_t*)0x7fff001fef93 = t890;
    *(uint8_t*)0x7fff001fef92 = t891;
    *(uint8_t*)0x7fff001fef91 = t892;
    *(uint64_t*)0x7fff001fef90 = v11415;

    // 0x140ed4f36: mov qword ptr [rdi - 0x70], 0xeacc227
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0xe;
    *(uint8_t*)0x7fff001fef8a = 0xac;
    *(uint8_t*)0x7fff001fef89 = 0xc2;
    *(uint64_t*)0x7fff001fef88 = 0xeacc227;

    // 0x140ed4f3e: mov qword ptr [rax + 0x373f55], rcx
    *(uint64_t*)0x140377d18 = v11499;

    // 0x140ed4f4c: mov qword ptr [r12 + 0xa0], rdi
    *(uint64_t*)0x7fff001fedf0 = v11523;

    // 0x140ed4f54: mov qword ptr [r12 + 0x118], rdx
    *(uint64_t*)0x7fff001fee68 = v11486;

    // 0x140ed4f63: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001feee0 = v11553;

    // 0x14042d44e: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001feee0 = v11577;

    // 0x140080a05: push rbp
    *(uint64_t*)0x7fff001fed40 = v11575;

    // 0x140080a09: push rax
    *(uint64_t*)0x7fff001fed38 = v11577;

    // 0x140080a52: test dl, 0xfe
    *(bytes<0>*)<sym> = 0x0;

    // 0x140080a88: mov qword ptr [r11], r9
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0xf7;
    *(uint64_t*)0x7fff001fef18 = v11634;

    // 0x140080a95: mov qword ptr [r12], r10
    *(uint64_t*)0x7fff001fed50 = v11673;

    // 0x140080a99: mov qword ptr [r12 + 0x28], r9
    *(uint64_t*)0x7fff001fed78 = v11700;

    // 0x140080a9e: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001fedd7 = t893;
    *(uint8_t*)0x7fff001fedd6 = t894;
    *(uint8_t*)0x7fff001fedd5 = t895;
    *(uint8_t*)0x7fff001fedd4 = t896;
    *(uint8_t*)0x7fff001fedd3 = t897;
    *(uint8_t*)0x7fff001fedd2 = t898;
    *(uint8_t*)0x7fff001fedd1 = t899;
    *(uint64_t*)0x7fff001fedd0 = v11679;

    // 0x140080aa6: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee38 = v11681;

    // 0x140080aae: mov qword ptr [r12 + 0x148], r14
    *(uint8_t*)0x7fff001fee9f = t900;
    *(uint8_t*)0x7fff001fee9e = t901;
    *(uint8_t*)0x7fff001fee9d = t902;
    *(uint8_t*)0x7fff001fee9c = t903;
    *(uint8_t*)0x7fff001fee9b = t904;
    *(uint8_t*)0x7fff001fee9a = t905;
    *(uint8_t*)0x7fff001fee99 = t906;
    *(uint64_t*)0x7fff001fee98 = v11685;

    // 0x140080ac6: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001feebf = t907;
    *(uint8_t*)0x7fff001feebe = t908;
    *(uint8_t*)0x7fff001feebd = t909;
    *(uint8_t*)0x7fff001feebc = t910;
    *(uint8_t*)0x7fff001feebb = t911;
    *(uint8_t*)0x7fff001feeba = t912;
    *(uint8_t*)0x7fff001feeb9 = t913;
    *(uint64_t*)0x7fff001feeb8 = v11768;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    *(bytes<0>*)<sym> = t914;

    // 0x1403fe240: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0x3f;
    *(uint8_t*)0x7fff001fef09 = 0xe2;
    *(uint64_t*)0x7fff001fef08 = 0x1403fe244;

    // 0x14042044d: call 0x14038d2b0
    *(uint64_t*)0x7fff001fed40 = 0x140420452;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed48 = v11809;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint64_t*)0x7fff001fed70 = v11815;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fed78 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fed88 = v11819;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fed97 = t915;
    *(uint8_t*)0x7fff001fed96 = t916;
    *(uint8_t*)0x7fff001fed95 = t917;
    *(uint8_t*)0x7fff001fed94 = t918;
    *(uint8_t*)0x7fff001fed93 = t919;
    *(uint8_t*)0x7fff001fed92 = t920;
    *(uint8_t*)0x7fff001fed91 = t921;
    *(uint64_t*)0x7fff001fed90 = v11821;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fed98 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001feda8 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fedb8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001fedcf = t922;
    *(uint8_t*)0x7fff001fedce = t923;
    *(uint8_t*)0x7fff001fedcd = t924;
    *(uint8_t*)0x7fff001fedcc = t925;
    *(uint8_t*)0x7fff001fedcb = t926;
    *(uint8_t*)0x7fff001fedca = t927;
    *(uint8_t*)0x7fff001fedc9 = t928;
    *(uint64_t*)0x7fff001fedc8 = v11829;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fed38 = v11841;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fedd0 = v12096;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001fedd8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fed38 = v12110;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fede8 = v12144;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fed38 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fed30 = v12157;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fed2f = t929;
    *(uint8_t*)0x7fff001fed2e = t930;
    *(uint8_t*)0x7fff001fed2d = t931;
    *(uint8_t*)0x7fff001fed2c = t932;
    *(uint8_t*)0x7fff001fed2b = t933;
    *(uint8_t*)0x7fff001fed2a = t934;
    *(uint8_t*)0x7fff001fed29 = t935;
    *(uint64_t*)0x7fff001fed28 = v11859;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fee00 = v12219;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee08 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fee2f = t936;
    *(uint8_t*)0x7fff001fee2e = t937;
    *(uint8_t*)0x7fff001fee2d = t938;
    *(uint8_t*)0x7fff001fee2c = t939;
    *(uint8_t*)0x7fff001fee2b = t940;
    *(uint8_t*)0x7fff001fee2a = t941;
    *(uint8_t*)0x7fff001fee29 = t942;
    *(uint64_t*)0x7fff001fee28 = v11839;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fee30 = v12235;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fee3f = t943;
    *(uint8_t*)0x7fff001fee3e = t944;
    *(uint8_t*)0x7fff001fee3d = t945;
    *(uint8_t*)0x7fff001fee3c = t946;
    *(uint8_t*)0x7fff001fee3b = t947;
    *(uint8_t*)0x7fff001fee3a = t948;
    *(uint8_t*)0x7fff001fee39 = t949;
    *(uint64_t*)0x7fff001fee38 = v11843;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fee47 = t950;
    *(uint8_t*)0x7fff001fee46 = t951;
    *(uint8_t*)0x7fff001fee45 = t952;
    *(uint8_t*)0x7fff001fee44 = t953;
    *(uint8_t*)0x7fff001fee43 = t954;
    *(uint8_t*)0x7fff001fee42 = t955;
    *(uint8_t*)0x7fff001fee41 = t956;
    *(uint64_t*)0x7fff001fee40 = v11845;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fee48 = v11847;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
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

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xef;
    *(uint64_t*)0x7fff001fee60 = v11851;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v11853;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fee97 = t957;
    *(uint8_t*)0x7fff001fee96 = t958;
    *(uint8_t*)0x7fff001fee95 = t959;
    *(uint8_t*)0x7fff001fee94 = t960;
    *(uint8_t*)0x7fff001fee93 = t961;
    *(uint8_t*)0x7fff001fee92 = t962;
    *(uint8_t*)0x7fff001fee91 = t963;
    *(uint64_t*)0x7fff001fee90 = v12232;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint64_t*)0x7fff001fee98 = v11861;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001feeaf = v11293;
    *(uint8_t*)0x7fff001feeae = v11294;
    *(uint8_t*)0x7fff001feead = v11295;
    *(uint8_t*)0x7fff001feeac = v11296;
    *(uint8_t*)0x7fff001feeab = v11297;
    *(uint8_t*)0x7fff001feeaa = v11298;
    *(uint8_t*)0x7fff001feea9 = v11299;
    *(uint8_t*)0x7fff001feea7 = v11246;
    *(uint8_t*)0x7fff001feea6 = v11247;
    *(uint8_t*)0x7fff001feea5 = v11248;
    *(uint8_t*)0x7fff001feea4 = v11249;
    *(uint8_t*)0x7fff001feea3 = v11250;
    *(uint8_t*)0x7fff001feea2 = v11251;
    *(uint8_t*)0x7fff001feea1 = v11252;
    *(uint128_t*)0x7fff001feea0 = v11863;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001feeb7 = t964;
    *(uint8_t*)0x7fff001feeb6 = t965;
    *(uint8_t*)0x7fff001feeb5 = t966;
    *(uint8_t*)0x7fff001feeb4 = t967;
    *(uint8_t*)0x7fff001feeb3 = t968;
    *(uint8_t*)0x7fff001feeb2 = t969;
    *(uint8_t*)0x7fff001feeb1 = t970;
    *(uint64_t*)0x7fff001feeb0 = v11866;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14189ddcd: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001feee0 = v12535;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v12557;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0xb;
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0xb0000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t971;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feccf = v11994;
    *(uint8_t*)0x7fff001fecce = v11995;
    *(uint8_t*)0x7fff001feccd = v11996;
    *(uint8_t*)0x7fff001feccc = v11997;
    *(uint8_t*)0x7fff001feccb = v11998;
    *(uint8_t*)0x7fff001fecca = v11999;
    *(uint8_t*)0x7fff001fecc9 = v12000;
    *(uint8_t*)0x7fff001fecc7 = v11983;
    *(uint8_t*)0x7fff001fecc6 = v11984;
    *(uint8_t*)0x7fff001fecc5 = v11985;
    *(uint8_t*)0x7fff001fecc4 = v11986;
    *(uint8_t*)0x7fff001fecc3 = v11987;
    *(uint8_t*)0x7fff001fecc2 = v11988;
    *(uint8_t*)0x7fff001fecc1 = v11989;
    *(uint128_t*)0x7fff001fecc0 = v12742;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t972;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed0f = v12100;
    *(uint8_t*)0x7fff001fed0e = v12101;
    *(uint8_t*)0x7fff001fed0d = v12102;
    *(uint8_t*)0x7fff001fed0c = v12103;
    *(uint8_t*)0x7fff001fed0b = v12104;
    *(uint8_t*)0x7fff001fed0a = v12105;
    *(uint8_t*)0x7fff001fed09 = v12106;
    *(uint8_t*)0x7fff001fed07 = v12062;
    *(uint8_t*)0x7fff001fed06 = v12063;
    *(uint8_t*)0x7fff001fed05 = v12064;
    *(uint8_t*)0x7fff001fed04 = v12065;
    *(uint8_t*)0x7fff001fed03 = v12066;
    *(uint8_t*)0x7fff001fed02 = v12067;
    *(uint8_t*)0x7fff001fed01 = v12068;
    *(uint128_t*)0x7fff001fed00 = v12895;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x7fff001fef08;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t973;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = v12290;
    *(uint8_t*)0x7fff001fed6e = v12291;
    *(uint8_t*)0x7fff001fed6d = v12292;
    *(uint8_t*)0x7fff001fed6c = v12293;
    *(uint8_t*)0x7fff001fed6b = v12294;
    *(uint8_t*)0x7fff001fed6a = v12295;
    *(uint8_t*)0x7fff001fed69 = v12296;
    *(uint8_t*)0x7fff001fed67 = v12279;
    *(uint8_t*)0x7fff001fed66 = v12280;
    *(uint8_t*)0x7fff001fed65 = v12281;
    *(uint8_t*)0x7fff001fed64 = v12282;
    *(uint8_t*)0x7fff001fed63 = v12283;
    *(uint8_t*)0x7fff001fed62 = v12284;
    *(uint8_t*)0x7fff001fed61 = v12285;
    *(uint128_t*)0x7fff001fed60 = v13124;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t974;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v12312;
    *(uint8_t*)0x7fff001fed7e = v12313;
    *(uint8_t*)0x7fff001fed7d = v12314;
    *(uint8_t*)0x7fff001fed7c = v12315;
    *(uint8_t*)0x7fff001fed7b = v12316;
    *(uint8_t*)0x7fff001fed7a = v12317;
    *(uint8_t*)0x7fff001fed79 = v12318;
    *(uint8_t*)0x7fff001fed77 = v12301;
    *(uint8_t*)0x7fff001fed76 = v12302;
    *(uint8_t*)0x7fff001fed75 = v12303;
    *(uint8_t*)0x7fff001fed74 = v12304;
    *(uint8_t*)0x7fff001fed73 = v12305;
    *(uint8_t*)0x7fff001fed72 = v12306;
    *(uint8_t*)0x7fff001fed71 = v12307;
    *(uint128_t*)0x7fff001fed70 = v13163;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x7fff001fef900000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t975;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v12413;
    *(uint8_t*)0x7fff001fedce = v12414;
    *(uint8_t*)0x7fff001fedcd = v12415;
    *(uint8_t*)0x7fff001fedcc = v12416;
    *(uint8_t*)0x7fff001fedcb = v12417;
    *(uint8_t*)0x7fff001fedca = v12418;
    *(uint8_t*)0x7fff001fedc9 = v12419;
    *(uint8_t*)0x7fff001fedc7 = v12394;
    *(uint8_t*)0x7fff001fedc6 = v12395;
    *(uint8_t*)0x7fff001fedc5 = v12396;
    *(uint8_t*)0x7fff001fedc4 = v12397;
    *(uint8_t*)0x7fff001fedc3 = v12398;
    *(uint8_t*)0x7fff001fedc2 = v12399;
    *(uint8_t*)0x7fff001fedc1 = v12400;
    *(uint128_t*)0x7fff001fedc0 = v13354;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t976;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v12443;
    *(uint8_t*)0x7fff001fedde = v12444;
    *(uint8_t*)0x7fff001feddd = v12445;
    *(uint8_t*)0x7fff001feddc = v12446;
    *(uint8_t*)0x7fff001feddb = v12447;
    *(uint8_t*)0x7fff001fedda = v12448;
    *(uint8_t*)0x7fff001fedd9 = v12449;
    *(uint8_t*)0x7fff001fedd7 = v12424;
    *(uint8_t*)0x7fff001fedd6 = v12425;
    *(uint8_t*)0x7fff001fedd5 = v12426;
    *(uint8_t*)0x7fff001fedd4 = v12427;
    *(uint8_t*)0x7fff001fedd3 = v12428;
    *(uint8_t*)0x7fff001fedd2 = v12429;
    *(uint8_t*)0x7fff001fedd1 = v12430;
    *(uint128_t*)0x7fff001fedd0 = v13393;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t977;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v12454;
    *(uint8_t*)0x7fff001fedee = v12455;
    *(uint8_t*)0x7fff001feded = v12456;
    *(uint8_t*)0x7fff001fedec = v12457;
    *(uint8_t*)0x7fff001fedeb = v12458;
    *(uint8_t*)0x7fff001fedea = v12459;
    *(uint8_t*)0x7fff001fede9 = v12460;
    *(uint8_t*)0x7fff001fede7 = v12435;
    *(uint8_t*)0x7fff001fede6 = v12436;
    *(uint8_t*)0x7fff001fede5 = v12437;
    *(uint8_t*)0x7fff001fede4 = v12438;
    *(uint8_t*)0x7fff001fede3 = v12439;
    *(uint8_t*)0x7fff001fede2 = v12440;
    *(uint8_t*)0x7fff001fede1 = v12441;
    *(uint128_t*)0x7fff001fede0 = v13432;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d0f8aa: mov qword ptr [rcx - 8], r14
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xef;
    *(uint64_t*)0x7fff001fef00 = v13584;

    // 0x141d0f8ae: mov qword ptr [rcx - 0x10], rbx
    *(uint8_t*)0x7fff001feeff = t978;
    *(uint8_t*)0x7fff001feefe = t979;
    *(uint8_t*)0x7fff001feefd = t980;
    *(uint8_t*)0x7fff001feefc = t981;
    *(uint8_t*)0x7fff001feefb = t982;
    *(uint8_t*)0x7fff001feefa = t983;
    *(uint8_t*)0x7fff001feef9 = t984;
    *(uint64_t*)0x7fff001feef8 = v13582;

    // 0x141d0f8b2: mov qword ptr [rcx - 0x18], r9
    *(uint8_t*)0x7fff001feef7 = t985;
    *(uint8_t*)0x7fff001feef6 = t986;
    *(uint8_t*)0x7fff001feef5 = t987;
    *(uint8_t*)0x7fff001feef4 = t988;
    *(uint8_t*)0x7fff001feef3 = t989;
    *(uint8_t*)0x7fff001feef2 = t990;
    *(uint8_t*)0x7fff001feef1 = t991;
    *(uint64_t*)0x7fff001feef0 = v13572;

    // 0x141d0f8b6: mov qword ptr [rcx - 0x20], r11
    *(uint8_t*)0x7fff001feeef = t992;
    *(uint8_t*)0x7fff001feeee = t993;
    *(uint8_t*)0x7fff001feeed = t994;
    *(uint8_t*)0x7fff001feeec = t995;
    *(uint8_t*)0x7fff001feeeb = t996;
    *(uint8_t*)0x7fff001feeea = t997;
    *(uint8_t*)0x7fff001feee9 = t998;
    *(uint64_t*)0x7fff001feee8 = v13580;

    // 0x141d0f8ba: mov qword ptr [rcx - 0x28], r8
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x60;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x4;
    *(uint64_t*)0x7fff001feee0 = v13570;

    // 0x141d0f8be: mov qword ptr [rcx - 0x30], r10
    *(uint8_t*)0x7fff001feedf = t999;
    *(uint8_t*)0x7fff001feede = t1000;
    *(uint8_t*)0x7fff001feedd = t1001;
    *(uint8_t*)0x7fff001feedc = t1002;
    *(uint8_t*)0x7fff001feedb = t1003;
    *(uint8_t*)0x7fff001feeda = t1004;
    *(uint8_t*)0x7fff001feed9 = t1005;
    *(uint64_t*)0x7fff001feed8 = v13574;

    // 0x141d0f8c2: mov qword ptr [rcx - 0x38], r13
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v13588;

    // 0x141d0f8c6: mov qword ptr [rcx - 0x40], r15
    *(uint8_t*)0x7fff001feecf = t1006;
    *(uint8_t*)0x7fff001feece = t1007;
    *(uint8_t*)0x7fff001feecd = t1008;
    *(uint8_t*)0x7fff001feecc = t1009;
    *(uint8_t*)0x7fff001feecb = t1010;
    *(uint8_t*)0x7fff001feeca = t1011;
    *(uint8_t*)0x7fff001feec9 = t1012;
    *(uint64_t*)0x7fff001feec8 = v13586;

    // 0x141d0f8ca: mov qword ptr [rcx - 0x68], rsi
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v13566;

    // 0x141d0f8ce: mov dword ptr [rcx - 0x60], edi
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint32_t*)0x7fff001feea8 = 0xb;

    // 0x141d0f8d5: mov qword ptr [rcx - 0x70], 0xeacde35
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0xe;
    *(uint8_t*)0x7fff001fee9a = 0xac;
    *(uint8_t*)0x7fff001fee99 = 0xde;
    *(uint64_t*)0x7fff001fee98 = 0xeacde35;

    // 0x141d0f8dd: mov qword ptr [rax + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xee;
    *(uint64_t*)0x140377d18 = v13698;

    // 0x141d0f8e4: mov dword ptr [rcx - 0x4c], 0x1000
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x10;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint32_t*)0x7fff001feebc = 0x1000;

    // 0x141d0f8ef: mov qword ptr [r12 + 0x40], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v13729;

    // 0x141d0f901: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001feccf = t1013;
    *(uint8_t*)0x7fff001fecce = t1014;
    *(uint8_t*)0x7fff001feccd = t1015;
    *(uint8_t*)0x7fff001feccc = t1016;
    *(uint8_t*)0x7fff001feccb = t1017;
    *(uint8_t*)0x7fff001fecca = t1018;
    *(uint8_t*)0x7fff001fecc9 = t1019;
    *(uint64_t*)0x7fff001fecc8 = v13744;

    // 0x141d0f906: mov qword ptr [r12 + 0x80], 0
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = 0x0;

    // 0x141d0f919: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v13773;

    // 0x141d0f921: mov qword ptr [r12 + 0xe8], 0x1000
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x10;
    *(uint64_t*)0x7fff001fed68 = 0x1000;

    // 0x141d0f92d: mov qword ptr [r12 + 0xf0], 0x2000000
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x2;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = 0x2000000;

    // 0x141d0f946: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fed7f = t1020;
    *(uint8_t*)0x7fff001fed7e = t1021;
    *(uint8_t*)0x7fff001fed7d = t1022;
    *(uint8_t*)0x7fff001fed7c = t1023;
    *(uint8_t*)0x7fff001fed7b = t1024;
    *(uint8_t*)0x7fff001fed7a = t1025;
    *(uint8_t*)0x7fff001fed79 = t1026;
    *(uint64_t*)0x7fff001fed78 = v13810;

    // 0x141d0f952: mov qword ptr [r12 + 0x118], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v13828;

    // 0x141d0f967: mov qword ptr [r12 + 0x148], rcx
    *(uint8_t*)0x7fff001fedcf = t1027;
    *(uint8_t*)0x7fff001fedce = t1028;
    *(uint8_t*)0x7fff001fedcd = t1029;
    *(uint8_t*)0x7fff001fedcc = t1030;
    *(uint8_t*)0x7fff001fedcb = t1031;
    *(uint8_t*)0x7fff001fedca = t1032;
    *(uint8_t*)0x7fff001fedc9 = t1033;
    *(uint64_t*)0x7fff001fedc8 = v13849;

    // 0x14130e989: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x1b;
    *(uint8_t*)0x7fff001fee49 = 0x8;
    *(uint64_t*)0x7fff001fee48 = v13885;

    // 0x14130e98d: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fec87 = t1034;
    *(uint8_t*)0x7fff001fec86 = t1035;
    *(uint8_t*)0x7fff001fec85 = t1036;
    *(uint8_t*)0x7fff001fec84 = t1037;
    *(uint8_t*)0x7fff001fec83 = t1038;
    *(uint8_t*)0x7fff001fec82 = t1039;
    *(uint8_t*)0x7fff001fec81 = t1040;
    *(uint64_t*)0x7fff001fec80 = v13883;

    // 0x14130e991: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x10;
    *(uint64_t*)0x7fff001fede8 = v13881;

    // 0x14045d394: call 0x14038d3d8
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x40;
    *(uint8_t*)0x7fff001fec7a = 0x45;
    *(uint8_t*)0x7fff001fec79 = 0xd3;
    *(uint64_t*)0x7fff001fec78 = 0x14045d399;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    *(bytes<0>*)<sym> = t1041;

    // 0x14045d3a1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xd3;
    *(uint64_t*)0x7fff001fee38 = 0x14045d3a5;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v13963;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v13995;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fee27 = t1042;
    *(uint8_t*)0x7fff001fee26 = t1043;
    *(uint8_t*)0x7fff001fee25 = t1044;
    *(uint8_t*)0x7fff001fee24 = t1045;
    *(uint8_t*)0x7fff001fee23 = t1046;
    *(uint8_t*)0x7fff001fee22 = t1047;
    *(uint8_t*)0x7fff001fee21 = t1048;
    *(uint64_t*)0x7fff001fee20 = v13993;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x1b;
    *(uint8_t*)0x7fff001fedf9 = 0x9;
    *(uint64_t*)0x7fff001fedf8 = 0x1401b090d;

    // 0x7ef24d32e412e4a8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1049;
    *(uint8_t*)0x107df725c1f9f68a = t1049;

    // 0x7ef24d32e412e4aa: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1050;
    *(uint8_t*)0x107df725c1f9f68a = t1050;

    // 0x7ef24d32e412e4ac: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1051;
    *(uint8_t*)0x107df725c1f9f68a = t1051;

    // 0x7ef24d32e412e4ae: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1052;
    *(uint8_t*)0x107df725c1f9f68a = t1052;

    // 0x7ef24d32e412e4b0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1053;
    *(uint8_t*)0x107df725c1f9f68a = t1053;

    // 0x7ef24d32e412e4b2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1054;
    *(uint8_t*)0x107df725c1f9f68a = t1054;

    // 0x7ef24d32e412e4b4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1055;
    *(uint8_t*)0x107df725c1f9f68a = t1055;

    // 0x7ef24d32e412e4b6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1056;
    *(uint8_t*)0x107df725c1f9f68a = t1056;

    // 0x7ef24d32e412e4b8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1057;
    *(uint8_t*)0x107df725c1f9f68a = t1057;

    // 0x7ef24d32e412e4ba: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1058;
    *(uint8_t*)0x107df725c1f9f68a = t1058;

    // 0x7ef24d32e412e4bc: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1059;
    *(uint8_t*)0x107df725c1f9f68a = t1059;

    // 0x7ef24d32e412e4be: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1060;
    *(uint8_t*)0x107df725c1f9f68a = t1060;

    // 0x7ef24d32e412e4c0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1061;
    *(uint8_t*)0x107df725c1f9f68a = t1061;

    // 0x7ef24d32e412e4c2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1062;
    *(uint8_t*)0x107df725c1f9f68a = t1062;

    // 0x7ef24d32e412e4c4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1063;
    *(uint8_t*)0x107df725c1f9f68a = t1063;

    // 0x7ef24d32e412e4c6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1064;
    *(uint8_t*)0x107df725c1f9f68a = t1064;

    // 0x7ef24d32e412e4c8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1065;
    *(uint8_t*)0x107df725c1f9f68a = t1065;

    // 0x7ef24d32e412e4ca: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1066;
    *(uint8_t*)0x107df725c1f9f68a = t1066;

    // 0x7ef24d32e412e4cc: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1067;
    *(uint8_t*)0x107df725c1f9f68a = t1067;

    // 0x7ef24d32e412e4ce: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1068;
    *(uint8_t*)0x107df725c1f9f68a = t1068;

    // 0x7ef24d32e412e4d0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1069;
    *(uint8_t*)0x107df725c1f9f68a = t1069;

    // 0x7ef24d32e412e4d2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1070;
    *(uint8_t*)0x107df725c1f9f68a = t1070;

    // 0x7ef24d32e412e4d4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1071;
    *(uint8_t*)0x107df725c1f9f68a = t1071;

    // 0x7ef24d32e412e4d6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1072;
    *(uint8_t*)0x107df725c1f9f68a = t1072;

    // 0x7ef24d32e412e4d8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1073;
    *(uint8_t*)0x107df725c1f9f68a = t1073;

    // 0x7ef24d32e412e4da: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1074;
    *(uint8_t*)0x107df725c1f9f68a = t1074;

    // 0x7ef24d32e412e4dc: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1075;
    *(uint8_t*)0x107df725c1f9f68a = t1075;

    // 0x7ef24d32e412e4de: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1076;
    *(uint8_t*)0x107df725c1f9f68a = t1076;

    // 0x7ef24d32e412e4e0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1077;
    *(uint8_t*)0x107df725c1f9f68a = t1077;

    // 0x7ef24d32e412e4e2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1078;
    *(uint8_t*)0x107df725c1f9f68a = t1078;

    // 0x7ef24d32e412e4e4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1079;
    *(uint8_t*)0x107df725c1f9f68a = t1079;

    // 0x7ef24d32e412e4e6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1080;
    *(uint8_t*)0x107df725c1f9f68a = t1080;

    // 0x7ef24d32e412e4e8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1081;
    *(uint8_t*)0x107df725c1f9f68a = t1081;

    // 0x7ef24d32e412e4ea: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1082;
    *(uint8_t*)0x107df725c1f9f68a = t1082;

    // 0x7ef24d32e412e4ec: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1083;
    *(uint8_t*)0x107df725c1f9f68a = t1083;

    // 0x7ef24d32e412e4ee: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1084;
    *(uint8_t*)0x107df725c1f9f68a = t1084;

    // 0x7ef24d32e412e4f0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1085;
    *(uint8_t*)0x107df725c1f9f68a = t1085;

    // 0x7ef24d32e412e4f2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1086;
    *(uint8_t*)0x107df725c1f9f68a = t1086;

    // 0x7ef24d32e412e4f4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1087;
    *(uint8_t*)0x107df725c1f9f68a = t1087;

    // 0x7ef24d32e412e4f6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1088;
    *(uint8_t*)0x107df725c1f9f68a = t1088;

    // 0x7ef24d32e412e4f8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1089;
    *(uint8_t*)0x107df725c1f9f68a = t1089;
```
