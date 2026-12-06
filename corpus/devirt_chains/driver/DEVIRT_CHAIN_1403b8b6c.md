# Devirtualized pseudocode — chain driver_1403b8b6c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b8b6c` |
| seed | `0xe4d7ca1d82866230` |
| insns_emulated | `3532` |
| expected_insns | `1257` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x24f0e5e7c607f0c7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1228 |
| raw mem_writes | 5809 |
| stmts after lifting | 2793 |
| constant-only writes before fold | 1375 |
| constant-only writes after fold  | 1375 |
| byte-stores coalesced | 150 |
| stmts killed by DCE | 752 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.66 |

## Final register state (meta.final_regs)

```
   rax = 0x24f0e5e7c607dfdf
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0xdb352ff017efb987
   rsp = 0x7fff001fef18
   rip = 0x24f0e5e7c607f0c9
```

## CSE common sub-expressions

```
    t1 = (v3295 + v3099)
    t2 = (v3307 - v3303)
    t3 = (v3333 - v3359)
    t4 = (v3349 + v3359)
    t5 = (v3371 + v3379)
    t6 = (v4723 ^ v4719)
    t7 = (v4725 * v4719)
    t8 = (v4736 >> 0x3c)
    t9 = (v4745 >> 0x20)
   t10 = (v4747 >> (zext<64>(extract<7:0>(v4738)) & 0x3f))
   t11 = (v4754 ^ v4732)
   t12 = (v4769 * v4719)
   t13 = (v4782 ^ v4780)
   t14 = (v4784 * v4780)
   t15 = (v4795 >> 0x3c)
   t16 = (v4804 >> 0x20)
   t17 = (v4806 >> (zext<64>(extract<7:0>(v4797)) & 0x3f))
   t18 = (v4813 ^ v4791)
   t19 = (v4820 * v4780)
   t20 = (v4827 ^ v4776)
   t21 = (v4838 ^ v4831)
   t22 = (v4849 ^ v4847)
   t23 = (v4851 * v4847)
   t24 = (v4862 >> 0x3c)
   t25 = (v4871 >> 0x20)
   t26 = (v4873 >> (zext<64>(extract<7:0>(v4864)) & 0x3f))
   t27 = (v4880 ^ v4858)
   t28 = (v4887 * v4847)
   t29 = (v4894 ^ v4776)
   t30 = (v4907 ^ v4905)
   t31 = (v4909 * v4905)
   t32 = (v4920 >> 0x3c)
   t33 = (v4929 >> 0x20)
   t34 = (v4931 >> (zext<64>(extract<7:0>(v4922)) & 0x3f))
   t35 = (v4945 ^ v4898)
   t36 = (v4947 | v4840)
   t37 = (v4938 ^ v4916)
   t38 = (v4961 * v4905)
   t39 = (v4968 ^ v4776)
   t40 = (v4979 ^ v4972)
   t41 = (v4981 | v4954)
   t42 = concat(0x0, ((v5049 == 1) ? 0x1 : 0x0))
   t43 = (v5055 ^ v5053)
   t44 = (v5057 * v5053)
   t45 = (v5068 >> 0x3c)
   t46 = (v5077 >> 0x20)
   t47 = (v5079 >> (zext<64>(extract<7:0>(v5070)) & 0x3f))
   t48 = (v5086 ^ v5064)
   t49 = (v5093 * v5053)
   t50 = (v5100 ^ v4776)
   t51 = (v5122 - v4761)
   t52 = (v5124 - v5033)
   t53 = (v5142 ^ v5140)
   t54 = (v5144 * v5140)
   t55 = (v5155 >> 0x3c)
   t56 = (v5164 >> 0x20)
   t57 = (v5166 >> (zext<64>(extract<7:0>(v5157)) & 0x3f))
   t58 = (v5180 + v5132)
   t59 = (v5173 ^ v5151)
   t60 = (v5190 * v5140)
   t61 = (v5203 ^ v5201)
   t62 = (v5205 * v5201)
   t63 = (v5216 >> 0x3c)
   t64 = (v5225 >> 0x20)
   t65 = (v5227 >> (zext<64>(extract<7:0>(v5218)) & 0x3f))
   t66 = (v5234 ^ v5212)
   t67 = (v5241 * v5201)
   t68 = zext<?>(v5252)
   t69 = (v5182 * v5253)
   t70 = (v5033 + v5271)
   t71 = (v5286 + v4761)
   t72 = (v5296 - v5288)
   t73 = (v5197 ^ v5248)
   t74 = (v5346 ^ v5344)
   t75 = (v5348 * v5344)
   t76 = (v5359 >> 0x3c)
   t77 = (v5368 >> 0x20)
   t78 = (v5370 >> (zext<64>(extract<7:0>(v5361)) & 0x3f))
   t79 = (v5377 ^ v5355)
   t80 = (v5384 * v5344)
   t81 = (v5391 ^ v5248)
   t82 = concat(0xd63ee7ffd15122, ((v5410 == 1) ? 0x1 : 0x0))
   t83 = (v5420 ^ v5418)
   t84 = (v5422 * v5418)
   t85 = (v5433 >> 0x3c)
   t86 = (v5442 >> 0x20)
   t87 = (v5444 >> (zext<64>(extract<7:0>(v5435)) & 0x3f))
   t88 = (v5451 ^ v5429)
   t89 = (v5458 * v5418)
   t90 = (v5465 ^ v5248)
   t91 = concat(0x0, ((v5484 == 1) ? 0x1 : 0x0))
   t92 = (v4721 ^ v5492)
   t93 = (v5494 * v5492)
   t94 = (v5505 >> 0x3c)
   t95 = (v5514 >> 0x20)
   t96 = (v5516 >> (zext<64>(extract<7:0>(v5507)) & 0x3f))
   t97 = (v5523 ^ v5501)
   t98 = (v5530 * v5492)
   t99 = (v5537 ^ v5248)
  t100 = (v5559 - v4761)
  t101 = (v5561 - v5033)
  t102 = (v5569 - v5271)
  t103 = (v5577 - v5319)
  t104 = (v5593 + v5585)
  t105 = (v5288 + v2792)
  t106 = (v5603 + v5319)
  t107 = (v5619 + v5611)
  t108 = zext<?>(v5629)
  t109 = concat(extract<63:8>(v5630), (((v5410 == 1) ? 0x1 : 0x0) & ((v5338 == 1) ? 0x1 : 0x0)))
  t110 = concat(extract<63:8>(v5630), ((((v5410 == 1) ? 0x1 : 0x0) & ((v5338 == 1) ? 0x1 : 0x0)) & ((v5484 == 1) ? 0x1 : 0x0)))
  t111 = zext<?>(v5647)
  t112 = zext<?>(v5650)
  t113 = (v5595 * v5651)
  t114 = (v5621 + v5669)
  t115 = (v5784 - v5821)
  t116 = (v5849 * v5253)
  t117 = (v5833 + v5851)
  t118 = zext<?>(v5867)
  t119 = zext<?>(v5870)
  t120 = zext<?>(v5880)
  t121 = zext<?>(v5883)
  t122 = zext<?>(v5891)
  t123 = zext<?>(v5900)
  t124 = zext<?>(v5909)
  t125 = zext<?>(v5917)
  t126 = zext<?>(v5926)
  t127 = zext<?>(v5929)
  t128 = zext<?>(v5938)
  t129 = (v5946 >> 0x1f)
  t130 = zext<?>(v5955)
  t131 = zext<?>(v5958)
  t132 = (v5966 >> 0x1e)
  t133 = zext<?>(v5975)
  t134 = concat(0x0, (((~(v5992) & ~(v5996)) == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v6008)
  t136 = zext<?>(v6019)
  t137 = zext<?>(v6028)
  t138 = (v6029 << 0x1f)
  t139 = (v5939 | v6039)
  t140 = zext<?>(v6053)
  t141 = zext<?>(v6061)
  t142 = (v6069 >> 0x3e)
  t143 = zext<?>(v6078)
  t144 = zext<?>(v6086)
  t145 = concat(extract<63:8>(v6087), ((v6100 == 1) ? 0x1 : 0x0))
  t146 = concat(0x0, ((((~(v5992) & ~(v5996)) == 1) ? 0x1 : 0x0) & ((v6100 == 1) ? 0x1 : 0x0)))
  t147 = concat(extract<63:8>(v6087), (((~(v6113) & ~(v6117)) == 1) ? 0x1 : 0x0))
  t148 = concat(extract<63:8>(v6087), ((((~(v6113) & ~(v6117)) == 1) ? 0x1 : 0x0) | ((((~(v5992) & ~(v5996)) == 1) ? 0x1 : 0x0) & ((v6100 == 1) ? 0x1 : 0x0))))
  t149 = concat(extract<63:8>(v6071), (extract<7:0>(v6071) + zext<?>(v6130)))
  t150 = concat(extract<63:8>(v6071), ((extract<7:0>(v6071) + zext<?>(v6130)) - (((((~(v6113) & ~(v6117)) == 1) ? 0x1 : 0x0) | ((((~(v5992) & ~(v5996)) == 1) ? 0x1 : 0x0) & ((v6100 == 1) ? 0x1 : 0x0))) + zext<?>(v6161))))
  t151 = (v6171 & v6046)
  t152 = zext<?>(v6189)
  t153 = (v6190 << 0x3e)
  t154 = (v6180 + v6192)
  t155 = (v6207 - v5821)
  t156 = (v6215 - v5851)
  t157 = (v5841 - v5851)
  t158 = (v5855 + v6239)
  t159 = (v6231 - v6239)
  t160 = (v6251 * v5651)
  t161 = (v6259 + v6243)
  t162 = -(v6284)
  t163 = zext<?>(v6322)
  t164 = zext<?>(v6325)
  t165 = zext<?>(v6333)
  t166 = zext<?>(v6344)
  t167 = zext<?>(v6349)
  t168 = zext<?>(v6357)
  t169 = zext<?>(v6366)
  t170 = zext<?>(v6369)
  t171 = zext<?>(v6378)
  t172 = (v6386 >> 0x1c)
  t173 = (v6395 >> 0x1b)
  t174 = zext<?>(v6406)
  t175 = concat(0x0, ((v6423 == 1) ? 0x1 : 0x0))
  t176 = concat(0x0, (((~(v6440) & ~(v6444)) == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v6448)
  t178 = zext<?>(v6459)
  t179 = zext<?>(v6464)
  t180 = zext<?>(v6473)
  t181 = (v6474 << 0x1c)
  t182 = (v6379 | v6484)
  t183 = zext<?>(v6498)
  t184 = zext<?>(v6506)
  t185 = (v6516 >> 0x38)
  t186 = (v6514 >> 0x37)
  t187 = concat(extract<63:8>(v6525), (extract<7:0>(v6525) & 0xf3))
  t188 = concat(extract<63:8>(v6449), ((v6567 == 1) ? 0x1 : 0x0))
  t189 = concat(0x0, (((v6423 == 1) ? 0x1 : 0x0) & ((v6567 == 1) ? 0x1 : 0x0)))
  t190 = concat(extract<63:8>(v6449), ((v6582 == 1) ? 0x1 : 0x0))
  t191 = concat(extract<63:8>(v6449), (((v6582 == 1) ? 0x1 : 0x0) | (((v6423 == 1) ? 0x1 : 0x0) & ((v6567 == 1) ? 0x1 : 0x0))))
  t192 = concat(extract<63:8>(v6499), (((~(v6599) & ~(v6603)) == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v6607)
  t194 = concat(0x92ccc, ((v6614 == 1) ? 0x1 : 0x0))
  t195 = concat(0x0, ((((~(v6440) & ~(v6444)) == 1) ? 0x1 : 0x0) & ((v6614 == 1) ? 0x1 : 0x0)))
  t196 = concat(0x0, (((((~(v6440) & ~(v6444)) == 1) ? 0x1 : 0x0) & ((v6614 == 1) ? 0x1 : 0x0)) | (((~(v6599) & ~(v6603)) == 1) ? 0x1 : 0x0)))
  t197 = concat(0x0, ((((((~(v6440) & ~(v6444)) == 1) ? 0x1 : 0x0) & ((v6614 == 1) ? 0x1 : 0x0)) | (((~(v6599) & ~(v6603)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6525) & 0xf3)))
  t198 = concat(extract<63:8>(v6449), ((((v6582 == 1) ? 0x1 : 0x0) | (((v6423 == 1) ? 0x1 : 0x0) & ((v6567 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6518)))
  t199 = concat(0xa421, (0x43 * zext<16>(((((((~(v6440) & ~(v6444)) == 1) ? 0x1 : 0x0) & ((v6614 == 1) ? 0x1 : 0x0)) | (((~(v6599) & ~(v6603)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6525) & 0xf3)))))
  t200 = concat(extract<63:8>(v6449), (((((v6582 == 1) ? 0x1 : 0x0) | (((v6423 == 1) ? 0x1 : 0x0) & ((v6567 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6518)) + extract<7:0>((0x43 * zext<16>(((((((~(v6440) & ~(v6444)) == 1) ? 0x1 : 0x0) & ((v6614 == 1) ? 0x1 : 0x0)) | (((~(v6599) & ~(v6603)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6525) & 0xf3)))))))
  t201 = concat(extract<63:8>(v6449), ((((((v6582 == 1) ? 0x1 : 0x0) | (((v6423 == 1) ? 0x1 : 0x0) & ((v6567 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6518)) + extract<7:0>((0x43 * zext<16>(((((((~(v6440) & ~(v6444)) == 1) ? 0x1 : 0x0) & ((v6614 == 1) ? 0x1 : 0x0)) | (((~(v6599) & ~(v6603)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6525) & 0xf3)))))) + 0x79))
  t202 = zext<?>(v6671)
  t203 = (v6672 << 0x38)
  t204 = (v6491 & v6681)
  t205 = (v6683 | v6674)
  t206 = (v6690 + v6312)
  t207 = (v6302 + v6699)
  t208 = (v6312 + v2818)
  t209 = (v6711 - v6699)
  t210 = -(v6699)
  t211 = (v6737 | v5020)
  t212 = (v6746 * v6739)
  t213 = (v6703 + v6748)
  t214 = (v6727 - v6748)
  t215 = (v6719 - v6748)
  t216 = (v6752 + v6778)
  t217 = (v6768 - v6778)
  t218 = (v6790 * v6798)
  t219 = (v6800 + v6782)
  t220 = (v6776 | v6798)
  t221 = (v6827 | v6739)
  t222 = concat(extract<63:8>(v6798), 0x0)
  t223 = (v6904 - v6690)
  t224 = (v6906 * v6886)
  t225 = (v6914 + v6690)
  t226 = (v6937 - v6939)
  t227 = (v6941 * v6886)
  t228 = (v6949 + v6939)
  t229 = (v6972 * v6886)
  t230 = (v6974 + v6978)
  t231 = (v6980 + 0x1)
  t232 = concat(0x0, (((v5484 == 1) ? 0x1 : 0x0) & ((v5410 == 1) ? 0x1 : 0x0)))
  t233 = concat(0x0, ((((v5484 == 1) ? 0x1 : 0x0) & ((v5410 == 1) ? 0x1 : 0x0)) & ((v5338 == 1) ? 0x1 : 0x0)))
  t234 = zext<?>(v7093)
  t235 = zext<?>(v7096)
  t236 = (v7133 | v6735)
  t237 = (v7165 | v7097)
  t238 = (v7174 * v7167)
  t239 = (v7167 * v7180)
  t240 = extract<127:64>((zext<?>(v7167) * 0x733127157de4bc2a))
  t241 = (v7183 + v7176)
  t242 = (v6982 * v3216)
  t243 = (v7182 + v7210)
  t244 = ((v7220 + v7187) + zext<?>(v7214))
  t245 = (v7604 * v7613)
  t246 = (v7636 - v7621)
  t247 = (v7652 + v7644)
  t248 = (v7613 - v7621)
  t249 = (v7662 + v7672)
  t250 = (v7664 - v7672)
  t251 = (v7684 * v5651)
  t252 = (v7692 + v7676)
  t253 = (v7826 - v7806)
  t254 = (v7818 + v7850)
  t255 = -(v7850)
  t256 = (v7862 * v6834)
  t257 = (v7870 + v7854)
  t258 = (v7906 - v7897)
  t259 = (v7916 + v7908)
  t260 = (v7918 * v7936)
  t261 = (v7928 + v7938)
  t262 = (v7961 - v7963)
  t263 = (v7965 * v7936)
  t264 = (v7973 + v7963)
  t265 = (v7053 | v8204)
  t266 = (v8206 * v8213)
  t267 = (v8188 + v8235)
  t268 = (v8196 + zext<?>(v8241))
  t269 = (v8292 - v8235)
  t270 = -(zext<?>(v8310))
  t271 = (v8316 * v8324)
  t272 = (v8308 * v8324)
  t273 = (v8330 + v8239)
  t274 = ((v8326 + v8247) + zext<?>(v8336))
  t275 = (v8408 + v8416)
  t276 = (v8448 - v8444)
  t277 = (v8464 * v8416)
  t278 = (v8466 + v8408)
  t279 = (v8494 - v8520)
  t280 = (v8524 - v8444)
  t281 = (v8502 - v8520)
  t282 = (v8540 - v8444)
  t283 = (v8456 - v8520)
  t284 = (v8556 + v8520)
  t285 = (v8532 * v8204)
  t286 = (v8548 - v8580)
  t287 = (v8564 - v8580)
  t288 = (v8572 + v8580)
  t289 = (v8592 - v8608)
  t290 = (v8600 + v8608)
  t291 = (v8628 + v8620)
  t292 = (v8612 * v5651)
  t293 = (v8630 + v8638)
  t294 = (v8926 - v8924)
  t295 = (v8936 + v8928)
  t296 = (v8938 * v8946)
  t297 = (v8952 - v8924)
  t298 = (v8954 - v8948)
  t299 = (v8972 + v8970)
  t300 = (v8982 + v8948)
  t301 = (v8998 + v8990)
  t302 = (v8974 * v9008)
  t303 = (v9000 + v9010)
  t304 = (v9115 * v8946)
  t305 = (v9105 - v9123)
  t306 = (v9135 + v9127)
  t307 = (v9127 - v9145)
  t308 = (v9157 + v9149)
  t309 = (v9159 * v9008)
  t310 = (v9195 + v9123)
  t311 = (v9203 + v9145)
  t312 = (v9211 + v9167)
  t313 = (v9227 + v9219)
  t314 = (v9229 + v5673)
  t315 = zext<?>(v9325)
  t316 = zext<?>(v9454)
  t317 = (v9478 * v9476)
  t318 = (v9484 >> 0x20)
  t319 = (v9493 >> 0x3c)
  t320 = (v9486 >> (zext<64>(extract<7:0>(v9495)) & 0x3f))
  t321 = (v9502 ^ v9480)
  t322 = (v9509 * v9476)
  t323 = (v9516 ^ v9470)
  t324 = (v9527 * v9520)
  t325 = -(v9529)
  t326 = (v9545 * v9520)
  t327 = -(v9547)
  t328 = (v9563 * v9520)
  t329 = (v9569 ^ v9470)
  t330 = (v9571 ^ v9565)
  t331 = (v9472 * v9520)
  t332 = (v9605 - v9601)
  t333 = extract<63:56>(v2048)
  t334 = extract<55:48>(v2048)
  t335 = extract<47:40>(v2048)
  t336 = extract<39:32>(v2048)
  t337 = extract<31:24>(v2048)
  t338 = extract<23:16>(v2048)
  t339 = extract<15:8>(v2048)
  t340 = extract<63:56>(v2050)
  t341 = extract<55:48>(v2050)
  t342 = extract<47:40>(v2050)
  t343 = extract<39:32>(v2050)
  t344 = extract<31:24>(v2050)
  t345 = extract<23:16>(v2050)
  t346 = extract<15:8>(v2050)
  t347 = extract<63:56>(v2054)
  t348 = extract<55:48>(v2054)
  t349 = extract<47:40>(v2054)
  t350 = extract<39:32>(v2054)
  t351 = extract<31:24>(v2054)
  t352 = extract<23:16>(v2054)
  t353 = extract<15:8>(v2054)
  t354 = extract<63:56>(v2058)
  t355 = extract<55:48>(v2058)
  t356 = extract<47:40>(v2058)
  t357 = extract<39:32>(v2058)
  t358 = extract<31:24>(v2058)
  t359 = extract<23:16>(v2058)
  t360 = extract<15:8>(v2058)
  t361 = extract<63:56>(v2056)
  t362 = extract<55:48>(v2056)
  t363 = extract<47:40>(v2056)
  t364 = extract<39:32>(v2056)
  t365 = extract<31:24>(v2056)
  t366 = extract<23:16>(v2056)
  t367 = extract<15:8>(v2056)
  t368 = extract<63:56>(v2051)
  t369 = extract<55:48>(v2051)
  t370 = extract<47:40>(v2051)
  t371 = extract<39:32>(v2051)
  t372 = extract<31:24>(v2051)
  t373 = extract<23:16>(v2051)
  t374 = extract<15:8>(v2051)
  t375 = extract<63:56>(v2053)
  t376 = extract<55:48>(v2053)
  t377 = extract<47:40>(v2053)
  t378 = extract<39:32>(v2053)
  t379 = extract<31:24>(v2053)
  t380 = extract<23:16>(v2053)
  t381 = extract<15:8>(v2053)
  t382 = extract<63:56>(v2055)
  t383 = extract<55:48>(v2055)
  t384 = extract<47:40>(v2055)
  t385 = extract<39:32>(v2055)
  t386 = extract<31:24>(v2055)
  t387 = extract<23:16>(v2055)
  t388 = extract<15:8>(v2055)
  t389 = extract<63:56>(v2057)
  t390 = extract<55:48>(v2057)
  t391 = extract<47:40>(v2057)
  t392 = extract<39:32>(v2057)
  t393 = extract<31:24>(v2057)
  t394 = extract<23:16>(v2057)
  t395 = extract<15:8>(v2057)
  t396 = extract<63:56>(v2403)
  t397 = extract<55:48>(v2403)
  t398 = extract<47:40>(v2403)
  t399 = extract<39:32>(v2403)
  t400 = extract<31:24>(v2403)
  t401 = extract<23:16>(v2403)
  t402 = extract<15:8>(v2403)
  t403 = extract<63:56>(v2059)
  t404 = extract<55:48>(v2059)
  t405 = extract<47:40>(v2059)
  t406 = extract<39:32>(v2059)
  t407 = extract<31:24>(v2059)
  t408 = extract<23:16>(v2059)
  t409 = extract<15:8>(v2059)
  t410 = extract<63:56>(v2049)
  t411 = extract<55:48>(v2049)
  t412 = extract<47:40>(v2049)
  t413 = extract<39:32>(v2049)
  t414 = extract<31:24>(v2049)
  t415 = extract<23:16>(v2049)
  t416 = extract<15:8>(v2049)
  t417 = extract<63:56>(v2805)
  t418 = extract<55:48>(v2805)
  t419 = extract<47:40>(v2805)
  t420 = extract<39:32>(v2805)
  t421 = extract<31:24>(v2805)
  t422 = extract<23:16>(v2805)
  t423 = extract<15:8>(v2805)
  t424 = extract<63:56>(v2818)
  t425 = extract<55:48>(v2818)
  t426 = extract<47:40>(v2818)
  t427 = extract<39:32>(v2818)
  t428 = extract<31:24>(v2818)
  t429 = extract<23:16>(v2818)
  t430 = extract<15:8>(v2818)
  t431 = extract<63:56>(v2993)
  t432 = extract<55:48>(v2993)
  t433 = extract<47:40>(v2993)
  t434 = extract<39:32>(v2993)
  t435 = extract<31:24>(v2993)
  t436 = extract<23:16>(v2993)
  t437 = extract<15:8>(v2993)
  t438 = extract<63:56>(v3006)
  t439 = extract<55:48>(v3006)
  t440 = extract<47:40>(v3006)
  t441 = extract<39:32>(v3006)
  t442 = extract<31:24>(v3006)
  t443 = extract<23:16>(v3006)
  t444 = extract<15:8>(v3006)
  t445 = extract<63:56>(v3047)
  t446 = extract<55:48>(v3047)
  t447 = extract<47:40>(v3047)
  t448 = extract<39:32>(v3047)
  t449 = extract<31:24>(v3047)
  t450 = extract<23:16>(v3047)
  t451 = extract<15:8>(v3047)
  t452 = extract<63:56>(v3073)
  t453 = extract<55:48>(v3073)
  t454 = extract<47:40>(v3073)
  t455 = extract<39:32>(v3073)
  t456 = extract<31:24>(v3073)
  t457 = extract<23:16>(v3073)
  t458 = extract<15:8>(v3073)
  t459 = extract<63:56>(v3086)
  t460 = extract<55:48>(v3086)
  t461 = extract<47:40>(v3086)
  t462 = extract<39:32>(v3086)
  t463 = extract<31:24>(v3086)
  t464 = extract<23:16>(v3086)
  t465 = extract<15:8>(v3086)
  t466 = extract<63:56>(v3099)
  t467 = extract<55:48>(v3099)
  t468 = extract<47:40>(v3099)
  t469 = extract<39:32>(v3099)
  t470 = extract<31:24>(v3099)
  t471 = extract<23:16>(v3099)
  t472 = extract<15:8>(v3099)
  t473 = extract<63:56>(v3112)
  t474 = extract<55:48>(v3112)
  t475 = extract<47:40>(v3112)
  t476 = extract<39:32>(v3112)
  t477 = extract<31:24>(v3112)
  t478 = extract<23:16>(v3112)
  t479 = extract<15:8>(v3112)
  t480 = extract<63:56>(v3151)
  t481 = extract<55:48>(v3151)
  t482 = extract<47:40>(v3151)
  t483 = extract<39:32>(v3151)
  t484 = extract<31:24>(v3151)
  t485 = extract<23:16>(v3151)
  t486 = extract<15:8>(v3151)
  t487 = extract<63:56>(v5104)
  t488 = extract<55:48>(v5104)
  t489 = extract<47:40>(v5104)
  t490 = extract<39:32>(v5104)
  t491 = extract<31:24>(v5104)
  t492 = extract<23:16>(v5104)
  t493 = extract<15:8>(v5104)
  t494 = (extract<31:0>(v5051) & 0x1)
  t495 = extract<63:56>(v5253)
  t496 = extract<55:48>(v5253)
  t497 = extract<47:40>(v5253)
  t498 = extract<39:32>(v5253)
  t499 = extract<31:24>(v5252)
  t500 = extract<23:16>(v5252)
  t501 = extract<15:8>(v5252)
  t502 = (v5323 - v5330)
  t503 = (v5395 - v5402)
  t504 = ((v5410 == 1) ? 0x1 : 0x0)
  t505 = (v5469 - v5476)
  t506 = ((v5484 == 1) ? 0x1 : 0x0)
  t507 = extract<63:56>(v5541)
  t508 = extract<55:48>(v5541)
  t509 = extract<47:40>(v5541)
  t510 = extract<39:32>(v5541)
  t511 = extract<31:24>(v5541)
  t512 = extract<23:16>(v5541)
  t513 = extract<15:8>(v5541)
  t514 = extract<31:0>(v5412)
  t515 = ((((v5410 == 1) ? 0x1 : 0x0) & ((v5338 == 1) ? 0x1 : 0x0)) & ((v5484 == 1) ? 0x1 : 0x0))
  t516 = zext<?>(v5646)
  t517 = (v5647 & 0x1)
  t518 = extract<63:56>(v5651)
  t519 = extract<55:48>(v5651)
  t520 = extract<47:40>(v5651)
  t521 = extract<39:32>(v5651)
  t522 = extract<31:24>(v5650)
  t523 = extract<23:16>(v5650)
  t524 = extract<15:8>(v5650)
  t525 = extract<63:56>(v5673)
  t526 = extract<55:48>(v5673)
  t527 = extract<47:40>(v5673)
  t528 = extract<39:32>(v5673)
  t529 = extract<31:24>(v5673)
  t530 = extract<23:16>(v5673)
  t531 = extract<15:8>(v5673)
  t532 = extract<31:0>(v5865)
  t533 = (v5867 & 0x7fffffff)
  t534 = (v5880 & 0x23a5dd26)
  t535 = (v5883 + v5883)
  t536 = (0x23a5dd26 + extract<31:0>(v5865))
  t537 = (v5900 & 0x7fffffff)
  t538 = -(v5891)
  t539 = extract<31:0>((v5865 + v5918))
  t540 = (v5926 + 0x23a5dd26)
  t541 = (v5929 & 0x7fffffff)
  t542 = extract<31:0>(v5948)
  t543 = (v5955 & 0x7fffffff)
  t544 = (extract<31:0>(v5968) & 0x3f6e27e6)
  t545 = (v5938 - v5909)
  t546 = (v5909 - v5870)
  t547 = ((extract<31:0>(v5948) + 0x5fb713f3) + zext<?>(v6002))
  t548 = (v6008 - v5975)
  t549 = (v6019 - extract<31:0>(v5998))
  t550 = (v6028 & 0x7fffffff)
  t551 = (v6008 & 0x7fffffff)
  t552 = (v5975 | extract<31:0>(v5998))
  t553 = -(v6078)
  t554 = (v6086 & 0x7fffffff)
  t555 = (v6053 - v6061)
  t556 = (v6061 - v5958)
  t557 = ((extract<7:0>(v6071) + zext<?>(v6130)) - (((((~(v6113) & ~(v6117)) == 1) ? 0x1 : 0x0) | ((((~(v5992) & ~(v5996)) == 1) ? 0x1 : 0x0) & ((v6100 == 1) ? 0x1 : 0x0))) + zext<?>(v6161)))
  t558 = zext<?>(v6188)
  t559 = extract<63:56>(v6263)
  t560 = extract<55:48>(v6263)
  t561 = extract<47:40>(v6263)
  t562 = extract<39:32>(v6263)
  t563 = extract<31:24>(v6263)
  t564 = extract<23:16>(v6263)
  t565 = extract<15:8>(v6263)
  t566 = extract<31:0>(v6320)
  t567 = (v6322 & 0x5acc7eb)
  t568 = (v6325 + v6325)
  t569 = extract<31:0>((v6320 + v6342))
  t570 = (v6344 & 0xfffffff)
  t571 = -(v6333)
  t572 = extract<31:0>((v6320 + v6358))
  t573 = (v6366 + 0xdacc7eb)
  t574 = (v6369 & 0xfffffff)
  t575 = (extract<31:0>(v6399) & 0x2599807)
  t576 = (v6349 - 0xdacc7eb)
  t577 = (v6378 - v6349)
  t578 = (extract<31:0>(v6388) + extract<31:0>(v6429))
  t579 = extract<31:0>((v6449 + v6457))
  t580 = (v6459 - v6406)
  t581 = (v6464 - extract<31:0>(v6446))
  t582 = (v6459 & 0xfffffff)
  t583 = (v6473 & 0xfffffff)
  t584 = (v6448 & 0xfffffff)
  t585 = (v6498 - 0x92ccc03)
  t586 = (v6506 - v6498)
  t587 = (v6406 + extract<31:0>(v6446))
  t588 = ((((((v6582 == 1) ? 0x1 : 0x0) | (((v6423 == 1) ? 0x1 : 0x0) & ((v6567 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6518)) + extract<7:0>((0x43 * zext<16>(((((((~(v6440) & ~(v6444)) == 1) ? 0x1 : 0x0) & ((v6614 == 1) ? 0x1 : 0x0)) | (((~(v6599) & ~(v6603)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6525) & 0xf3)))))) + 0x79)
  t589 = zext<?>(v6670)
  t590 = extract<63:56>(v6886)
  t591 = extract<55:48>(v6886)
  t592 = extract<47:40>(v6886)
  t593 = extract<39:32>(v6886)
  t594 = extract<31:24>(v6886)
  t595 = extract<23:16>(v6886)
  t596 = extract<15:8>(v6886)
  t597 = extract<63:56>(v6918)
  t598 = extract<55:48>(v6918)
  t599 = extract<47:40>(v6918)
  t600 = extract<39:32>(v6918)
  t601 = extract<31:24>(v6918)
  t602 = extract<23:16>(v6918)
  t603 = extract<15:8>(v6918)
  t604 = extract<63:56>(v6953)
  t605 = extract<55:48>(v6953)
  t606 = extract<47:40>(v6953)
  t607 = extract<39:32>(v6953)
  t608 = extract<31:24>(v6953)
  t609 = extract<23:16>(v6953)
  t610 = extract<15:8>(v6953)
  t611 = ((((v5484 == 1) ? 0x1 : 0x0) & ((v5410 == 1) ? 0x1 : 0x0)) & ((v5338 == 1) ? 0x1 : 0x0))
  t612 = zext<?>(v7092)
  t613 = (v7093 & 0x1)
  t614 = extract<63:56>(v7097)
  t615 = extract<55:48>(v7097)
  t616 = extract<47:40>(v7097)
  t617 = extract<39:32>(v7097)
  t618 = extract<31:24>(v7096)
  t619 = extract<23:16>(v7096)
  t620 = extract<15:8>(v7096)
  t621 = extract<63:56>(v7147)
  t622 = extract<55:48>(v7147)
  t623 = extract<47:40>(v7147)
  t624 = extract<39:32>(v7147)
  t625 = extract<31:24>(v7147)
  t626 = extract<23:16>(v7147)
  t627 = extract<15:8>(v7147)
  t628 = extract<63:56>(v7195)
  t629 = extract<55:48>(v7195)
  t630 = extract<47:40>(v7195)
  t631 = extract<39:32>(v7195)
  t632 = extract<31:24>(v7195)
  t633 = extract<23:16>(v7195)
  t634 = extract<15:8>(v7195)
  t635 = extract<63:56>(v7469)
  t636 = extract<55:48>(v7469)
  t637 = extract<47:40>(v7469)
  t638 = extract<39:32>(v7469)
  t639 = extract<31:24>(v7469)
  t640 = extract<23:16>(v7469)
  t641 = extract<15:8>(v7469)
  t642 = extract<63:56>(v7484)
  t643 = extract<55:48>(v7484)
  t644 = extract<47:40>(v7484)
  t645 = extract<39:32>(v7484)
  t646 = extract<31:24>(v7484)
  t647 = extract<23:16>(v7484)
  t648 = extract<15:8>(v7484)
  t649 = extract<63:56>(v6804)
  t650 = extract<55:48>(v6804)
  t651 = extract<47:40>(v6804)
  t652 = extract<39:32>(v6804)
  t653 = extract<31:24>(v6804)
  t654 = extract<23:16>(v6804)
  t655 = extract<15:8>(v6804)
  t656 = extract<63:56>(v7508)
  t657 = extract<55:48>(v7508)
  t658 = extract<47:40>(v7508)
  t659 = extract<39:32>(v7508)
  t660 = extract<31:24>(v7508)
  t661 = extract<23:16>(v7508)
  t662 = extract<15:8>(v7508)
  t663 = extract<63:56>(v7521)
  t664 = extract<55:48>(v7521)
  t665 = extract<47:40>(v7521)
  t666 = extract<39:32>(v7521)
  t667 = extract<31:24>(v7521)
  t668 = extract<23:16>(v7521)
  t669 = extract<15:8>(v7521)
  t670 = extract<63:56>(v7534)
  t671 = extract<55:48>(v7534)
  t672 = extract<47:40>(v7534)
  t673 = extract<39:32>(v7534)
  t674 = extract<31:24>(v7534)
  t675 = extract<23:16>(v7534)
  t676 = extract<15:8>(v7534)
  t677 = extract<63:56>(v7696)
  t678 = extract<55:48>(v7696)
  t679 = extract<47:40>(v7696)
  t680 = extract<39:32>(v7696)
  t681 = extract<31:24>(v7696)
  t682 = extract<23:16>(v7696)
  t683 = extract<15:8>(v7696)
  t684 = extract<63:56>(v7874)
  t685 = extract<55:48>(v7874)
  t686 = extract<47:40>(v7874)
  t687 = extract<39:32>(v7874)
  t688 = extract<31:24>(v7874)
  t689 = extract<23:16>(v7874)
  t690 = extract<15:8>(v7874)
  t691 = extract<63:56>(v7942)
  t692 = extract<55:48>(v7942)
  t693 = extract<47:40>(v7942)
  t694 = extract<39:32>(v7942)
  t695 = extract<31:24>(v7942)
  t696 = extract<23:16>(v7942)
  t697 = extract<15:8>(v7942)
  t698 = extract<63:56>(v7977)
  t699 = extract<55:48>(v7977)
  t700 = extract<47:40>(v7977)
  t701 = extract<39:32>(v7977)
  t702 = extract<31:24>(v7977)
  t703 = extract<23:16>(v7977)
  t704 = extract<15:8>(v7977)
  t705 = extract<63:56>(v8352)
  t706 = extract<55:48>(v8352)
  t707 = extract<47:40>(v8352)
  t708 = extract<39:32>(v8352)
  t709 = extract<31:24>(v8352)
  t710 = extract<23:16>(v8352)
  t711 = extract<15:8>(v8352)
  t712 = extract<63:56>(v8334)
  t713 = extract<55:48>(v8334)
  t714 = extract<47:40>(v8334)
  t715 = extract<39:32>(v8334)
  t716 = extract<31:24>(v8334)
  t717 = extract<23:16>(v8334)
  t718 = extract<15:8>(v8334)
  t719 = extract<63:56>(v8342)
  t720 = extract<55:48>(v8342)
  t721 = extract<47:40>(v8342)
  t722 = extract<39:32>(v8342)
  t723 = extract<31:24>(v8342)
  t724 = extract<23:16>(v8342)
  t725 = extract<15:8>(v8342)
  t726 = extract<63:56>(v8642)
  t727 = extract<55:48>(v8642)
  t728 = extract<47:40>(v8642)
  t729 = extract<39:32>(v8642)
  t730 = extract<31:24>(v8642)
  t731 = extract<23:16>(v8642)
  t732 = extract<15:8>(v8642)
  t733 = extract<63:56>(v9014)
  t734 = extract<55:48>(v9014)
  t735 = extract<47:40>(v9014)
  t736 = extract<39:32>(v9014)
  t737 = extract<31:24>(v9014)
  t738 = extract<23:16>(v9014)
  t739 = extract<15:8>(v9014)
  t740 = concat(v8377, v8378, v8379, v8380, v8381, v8382, v8383, v8384, v8366, v8367, v8368, v8369, v8370, v8371, v8372, v8373)
  t741 = extract<63:56>(v9307)
  t742 = extract<55:48>(v9307)
  t743 = extract<47:40>(v9307)
  t744 = extract<39:32>(v9307)
  t745 = extract<31:24>(v9307)
  t746 = extract<23:16>(v9307)
  t747 = extract<15:8>(v9307)
  t748 = extract<63:56>(v9283)
  t749 = extract<55:48>(v9283)
  t750 = extract<47:40>(v9283)
  t751 = extract<39:32>(v9283)
  t752 = extract<31:24>(v9283)
  t753 = extract<23:16>(v9283)
  t754 = extract<15:8>(v9283)
  t755 = extract<63:56>(v9305)
  t756 = extract<55:48>(v9305)
  t757 = extract<47:40>(v9305)
  t758 = extract<39:32>(v9305)
  t759 = extract<31:24>(v9305)
  t760 = extract<23:16>(v9305)
  t761 = extract<15:8>(v9305)
  t762 = extract<63:56>(v9291)
  t763 = extract<55:48>(v9291)
  t764 = extract<47:40>(v9291)
  t765 = extract<39:32>(v9291)
  t766 = extract<31:24>(v9291)
  t767 = extract<23:16>(v9291)
  t768 = extract<15:8>(v9291)
  t769 = extract<63:56>(v9323)
  t770 = extract<55:48>(v9323)
  t771 = extract<47:40>(v9323)
  t772 = extract<39:32>(v9323)
  t773 = extract<31:24>(v9323)
  t774 = extract<23:16>(v9323)
  t775 = extract<15:8>(v9323)
  t776 = extract<63:56>(v9313)
  t777 = extract<55:48>(v9313)
  t778 = extract<47:40>(v9313)
  t779 = extract<39:32>(v9313)
  t780 = extract<31:24>(v9313)
  t781 = extract<23:16>(v9313)
  t782 = extract<15:8>(v9313)
  t783 = extract<63:56>(v9321)
  t784 = extract<55:48>(v9321)
  t785 = extract<47:40>(v9321)
  t786 = extract<39:32>(v9321)
  t787 = extract<31:24>(v9321)
  t788 = extract<23:16>(v9321)
  t789 = extract<15:8>(v9321)
  t790 = extract<31:0>(v9301)
  t791 = extract<63:56>(v9328)
  t792 = extract<55:48>(v9328)
  t793 = extract<47:40>(v9328)
  t794 = extract<39:32>(v9328)
  t795 = extract<31:24>(v9328)
  t796 = extract<23:16>(v9328)
  t797 = extract<15:8>(v9328)
  t798 = extract<7:0>(v9607)
  t799 = (0x2 * extract<7:0>(v9607))
  t800 = (0x3 * extract<7:0>(v9607))
  t801 = (0x4 * extract<7:0>(v9607))
  t802 = (0x5 * extract<7:0>(v9607))
  t803 = (0x6 * extract<7:0>(v9607))
  t804 = (0x7 * extract<7:0>(v9607))
  t805 = (0x8 * extract<7:0>(v9607))
  t806 = (0x9 * extract<7:0>(v9607))
  t807 = (0xa * extract<7:0>(v9607))
  t808 = (0xb * extract<7:0>(v9607))
  t809 = (0xc * extract<7:0>(v9607))
  t810 = (0xd * extract<7:0>(v9607))
  t811 = (0xe * extract<7:0>(v9607))
  t812 = (0xf * extract<7:0>(v9607))
  t813 = (0x10 * extract<7:0>(v9607))
  t814 = (0x11 * extract<7:0>(v9607))
  t815 = (0x12 * extract<7:0>(v9607))
  t816 = (0x13 * extract<7:0>(v9607))
  t817 = (0x14 * extract<7:0>(v9607))
  t818 = (0x15 * extract<7:0>(v9607))
  t819 = (0x16 * extract<7:0>(v9607))
  t820 = (0x17 * extract<7:0>(v9607))
  t821 = (0x18 * extract<7:0>(v9607))
  t822 = (0x19 * extract<7:0>(v9607))
  t823 = (0x1a * extract<7:0>(v9607))
  t824 = (0x1b * extract<7:0>(v9607))
  t825 = (0x1c * extract<7:0>(v9607))
  t826 = (0x1d * extract<7:0>(v9607))
  t827 = (0x1e * extract<7:0>(v9607))
  t828 = (0x1f * extract<7:0>(v9607))
  t829 = (0x20 * extract<7:0>(v9607))
  t830 = (0x21 * extract<7:0>(v9607))
  t831 = (0x22 * extract<7:0>(v9607))
  t832 = (0x23 * extract<7:0>(v9607))
  t833 = (0x24 * extract<7:0>(v9607))
  t834 = (0x25 * extract<7:0>(v9607))
  t835 = (0x26 * extract<7:0>(v9607))
  t836 = (0x27 * extract<7:0>(v9607))
  t837 = (0x28 * extract<7:0>(v9607))
  t838 = (0x29 * extract<7:0>(v9607))
  t839 = (0x2a * extract<7:0>(v9607))
  t840 = (0x2b * extract<7:0>(v9607))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423cf712: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1422e1f50: mov rbp, rsp
    rbp = v2770;

    // 0x1422e1f5a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1422e1f65: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1422e1f6e: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1422e1f7a: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1422e1f82: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1422e1f9c: mov r14, rdx
    r14 = v2852;

    // 0x1422e1fea: mov r15, rdx
    r15 = v2908;

    // 0x1422e200a: imul rsi, rcx
    rsi = v2948;

    // 0x1422e2016: mov rbx, rdi
    rbx = v2831;

    // 0x1422e2023: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1422e202c: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1422e2038: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1422e205e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1422e206d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1422e207c: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1422e208b: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1422e2097: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x1422e20a6: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1422e20d3: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1422e2122: mov rsi, rdx
    rsi = v3019;

    // 0x1422e2125: mov r9, rdx
    r9 = v3019;

    // 0x1422e213f: mov rdx, rsi
    rdx = v3218;

    // 0x1422e216c: imul rsi, r8
    rsi = v3285;

    // 0x1422e2170: lea rdx, [rcx + r11]
    rdx = t1;

    // 0x1422e2174: sub rdx, rsi
    rdx = t2;

    // 0x1422e218a: mov rsi, r15
    rsi = v2926;

    // 0x1422e218d: imul rdx, r15
    rdx = v3309;

    // 0x1422e2191: sub rcx, rdx
    rcx = t3;

    // 0x1422e2194: add rax, rdx
    rax = t4;

    // 0x1422e2197: imul rcx, r14
    rcx = v3363;

    // 0x1422e219b: add rax, rcx
    rax = t5;

    // 0x1422e21bd: mov rax, r9
    rax = v3216;

    // 0x1422e21f8: imul r15, r8
    r15 = v3461;

    // 0x1422e221c: imul rcx, rsi
    rcx = v3500;

    // 0x1422e2220: mov r11, rsi
    r11 = v3357;

    // 0x1422e224d: imul rdx, r14
    rdx = v3552;

    // 0x1422e2286: imul rdx, r8
    rdx = v3638;

    // 0x1422e228a: mov r15, r8
    r15 = v2873;

    // 0x1422e22b1: mov r12, r10
    r12 = v2833;

    // 0x1422e22b7: imul rsi, r11
    rsi = v3672;

    // 0x1422e22db: mov r9, rax
    r9 = v3731;

    // 0x1422e22e8: mov rsi, r13
    rsi = v2962;

    // 0x1422e22f2: mov rcx, rsi
    rcx = v3752;

    // 0x1422e22f9: mov r8, rsi
    r8 = v3752;

    // 0x1422e2303: imul rdx, r14
    rdx = v3713;

    // 0x1422e2307: add r9, rdx
    r9 = v3781;

    // 0x1422e2315: mov r10, r8
    r10 = v3811;

    // 0x1422e2322: mov rdx, r13
    rdx = v2962;

    // 0x1422e232c: mov rcx, rdx
    rcx = v3828;

    // 0x1422e2333: mov rsi, rdx
    rsi = v3828;

    // 0x1422e2347: mov r8, r13
    r8 = v2962;

    // 0x1422e2351: mov rcx, r8
    rcx = v3868;

    // 0x1422e2358: mov r9, r8
    r9 = v3868;

    // 0x1422e23b4: mov r8, r13
    r8 = v2962;

    // 0x1422e23be: mov rcx, r8
    rcx = v4005;

    // 0x1422e23c5: mov r9, r8
    r9 = v4005;

    // 0x1422e240b: mov rcx, r13
    rcx = v4106;

    // 0x1422e2412: mov r9, r13
    r9 = v4106;

    // 0x1422e244a: mov r11, rcx
    r11 = v4187;

    // 0x1422e245b: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3192;

    // 0x1422e2462: mov rdi, rsi
    rdi = v4209;

    // 0x1422e2465: xor rdi, rax
    rdi = v4207;

    // 0x1422e246c: mov rcx, rdi
    rcx = v4220;

    // 0x1422e2473: mov r8, rdi
    r8 = v4220;

    // 0x1422e247d: mov r9, rsi
    r9 = v4209;

    // 0x1422e2480: mov rbx, rsi
    rbx = v4209;

    // 0x1422e248d: xor r9, r10
    r9 = v4253;

    // 0x1422e2494: mov rcx, r9
    rcx = v4262;

    // 0x1422e249b: mov rsi, r9
    rsi = v4262;

    // 0x1422e24ce: sub rdi, rdx
    rdi = v4337;

    // 0x1422e24db: imul rdi, rax
    rdi = v4339;

    // 0x1422e24fb: mov r11, rax
    r11 = v4398;

    // 0x1422e2505: mov rax, rbx
    rax = v4251;

    // 0x1422e2512: xor rax, r8
    rax = v4415;

    // 0x1422e2519: mov rcx, rax
    rcx = v4424;

    // 0x1422e2520: mov r9, rax
    r9 = v4424;

    // 0x1422e2550: mov rax, rbx
    rax = v4251;

    // 0x1422e2553: mov r10, rbx
    r10 = v4251;

    // 0x1422e2560: xor rax, r8
    rax = v4501;

    // 0x1422e2567: mov rcx, rax
    rcx = v4510;

    // 0x1422e256e: mov r9, rax
    r9 = v4510;

    // 0x1422e25ad: mov rax, r10
    rax = v4499;

    // 0x1422e25ba: xor rax, r8
    rax = v4613;

    // 0x1422e25c1: mov rcx, rax
    rcx = v4622;

    // 0x1422e25c8: mov r9, rax
    r9 = v4622;

    // 0x1422e25dc: add rdi, rdx
    rdi = v4360;

    // 0x1422e260a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2993;

    // 0x1422e260e: mov r8, rsi
    r8 = v4721;

    // 0x1422e2611: xor r8, rax
    r8 = t6;

    // 0x1422e2614: imul r8, rax
    r8 = t7;

    // 0x1422e2618: mov rcx, r8
    rcx = v4732;

    // 0x1422e261b: shr rcx, 0x3c
    rcx = t8;

    // 0x1422e261f: mov rdx, r8
    rdx = v4732;

    // 0x1422e2622: shr rdx, 0x20
    rdx = t9;

    // 0x1422e2626: shr rdx, cl
    rdx = t10;

    // 0x1422e2629: add r15, rdi
    r15 = v4669;

    // 0x1422e262c: xor rdx, r8
    rdx = t11;

    // 0x1422e262f: imul rdx, rax
    rdx = t12;

    // 0x1422e263d: mov rdi, rsi
    rdi = v4721;

    // 0x1422e2640: xor rdi, rax
    rdi = t13;

    // 0x1422e2643: imul rdi, rax
    rdi = t14;

    // 0x1422e2647: mov rcx, rdi
    rcx = v4791;

    // 0x1422e264a: shr rcx, 0x3c
    rcx = t15;

    // 0x1422e264e: mov r8, rdi
    r8 = v4791;

    // 0x1422e2651: shr r8, 0x20
    r8 = t16;

    // 0x1422e2655: shr r8, cl
    r8 = t17;

    // 0x1422e2658: xor r8, rdi
    r8 = t18;

    // 0x1422e265b: imul r8, rax
    r8 = t19;

    // 0x1422e265f: xor r8, rdx
    r8 = t20;

    // 0x1422e266c: xor rdi, r8
    rdi = t21;

    // 0x1422e2679: mov r9, rsi
    r9 = v4721;

    // 0x1422e267c: xor r9, r8
    r9 = t22;

    // 0x1422e267f: imul r9, r8
    r9 = t23;

    // 0x1422e2683: mov rcx, r9
    rcx = v4858;

    // 0x1422e2686: shr rcx, 0x3c
    rcx = t24;

    // 0x1422e268a: mov rax, r9
    rax = v4858;

    // 0x1422e268d: shr rax, 0x20
    rax = t25;

    // 0x1422e2691: shr rax, cl
    rax = t26;

    // 0x1422e2694: xor rax, r9
    rax = t27;

    // 0x1422e2697: imul rax, r8
    rax = t28;

    // 0x1422e269b: xor rax, rdx
    rax = t29;

    // 0x1422e26a8: mov r9, rsi
    r9 = v4721;

    // 0x1422e26ab: xor r9, r8
    r9 = t30;

    // 0x1422e26ae: imul r9, r8
    r9 = t31;

    // 0x1422e26b2: mov rcx, r9
    rcx = v4916;

    // 0x1422e26b5: shr rcx, 0x3c
    rcx = t32;

    // 0x1422e26b9: mov r10, r9
    r10 = v4916;

    // 0x1422e26bc: shr r10, 0x20
    r10 = t33;

    // 0x1422e26c0: shr r10, cl
    r10 = t34;

    // 0x1422e26cd: xor rcx, rax
    rcx = t35;

    // 0x1422e26d0: or rcx, rdi
    rcx = t36;

    // 0x1422e26d3: xor r10, r9
    r10 = t37;

    // 0x1422e26d6: imul r10, r8
    r10 = t38;

    // 0x1422e26da: xor r10, rdx
    r10 = t39;

    // 0x1422e26e7: xor rax, r10
    rax = t40;

    // 0x1422e26f1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3357;

    // 0x1422e270d: imul r14, r8
    r14 = v5012;

    // 0x1422e2714: or rax, rcx
    rax = t41;

    // 0x1422e2717: sete r11b
    r11 = t42;

    // 0x1422e2725: mov r8, rsi
    r8 = v4721;

    // 0x1422e2728: xor r8, rax
    r8 = t43;

    // 0x1422e272b: imul r8, rax
    r8 = t44;

    // 0x1422e272f: mov rcx, r8
    rcx = v5064;

    // 0x1422e2732: shr rcx, 0x3c
    rcx = t45;

    // 0x1422e2736: mov r9, r8
    r9 = v5064;

    // 0x1422e2739: shr r9, 0x20
    r9 = t46;

    // 0x1422e273d: shr r9, cl
    r9 = t47;

    // 0x1422e2740: xor r9, r8
    r9 = t48;

    // 0x1422e2743: imul r9, rax
    r9 = t49;

    // 0x1422e2747: xor r9, rdx
    r9 = t50;

    // 0x1422e2751: mov rax, r9
    rax = v5104;

    // 0x1422e2754: sub rax, r15
    rax = t51;

    // 0x1422e2757: sub rax, r14
    rax = t52;

    // 0x1422e2764: mov r10, rsi
    r10 = v4721;

    // 0x1422e2767: xor r10, r8
    r10 = t53;

    // 0x1422e276a: imul r10, r8
    r10 = t54;

    // 0x1422e276e: mov rcx, r10
    rcx = v5151;

    // 0x1422e2771: shr rcx, 0x3c
    rcx = t55;

    // 0x1422e2775: mov rdx, r10
    rdx = v5151;

    // 0x1422e2778: shr rdx, 0x20
    rdx = t56;

    // 0x1422e277c: shr rdx, cl
    rdx = t57;

    // 0x1422e2789: add r9, rax
    r9 = t58;

    // 0x1422e278c: xor rdx, r10
    rdx = t59;

    // 0x1422e278f: imul rdx, r8
    rdx = t60;

    // 0x1422e279d: mov r8, rsi
    r8 = v4721;

    // 0x1422e27a0: xor r8, rax
    r8 = t61;

    // 0x1422e27a3: imul r8, rax
    r8 = t62;

    // 0x1422e27a7: mov rcx, r8
    rcx = v5212;

    // 0x1422e27aa: shr rcx, 0x3c
    rcx = t63;

    // 0x1422e27ae: mov rbx, r8
    rbx = v5212;

    // 0x1422e27b1: shr rbx, 0x20
    rbx = t64;

    // 0x1422e27b5: shr rbx, cl
    rbx = t65;

    // 0x1422e27b8: xor rbx, r8
    rbx = t66;

    // 0x1422e27bb: imul rbx, rax
    rbx = t67;

    // 0x1422e27bf: and r11d, edi
    r11 = t68;

    // 0x1422e27c6: imul r9, r11
    r9 = t69;

    // 0x1422e27cd: mov r12, qword ptr [rbp - 0x30]
    r12 = v2854;

    // 0x1422e27d4: lea r10, [r14 + r9]
    r10 = t70;

    // 0x1422e27d8: add r10, r15
    r10 = t71;

    // 0x1422e27e5: sub r11, r10
    r11 = t72;

    // 0x1422e27ef: imul r11, rax
    r11 = v5298;

    // 0x1422e27f3: xor rdx, rbx
    rdx = t73;

    // 0x1422e2811: mov rdx, rsi
    rdx = v4721;

    // 0x1422e2814: xor rdx, rax
    rdx = t74;

    // 0x1422e2817: imul rdx, rax
    rdx = t75;

    // 0x1422e281b: mov rcx, rdx
    rcx = v5355;

    // 0x1422e281e: shr rcx, 0x3c
    rcx = t76;

    // 0x1422e2822: mov r8, rdx
    r8 = v5355;

    // 0x1422e2825: shr r8, 0x20
    r8 = t77;

    // 0x1422e2829: shr r8, cl
    r8 = t78;

    // 0x1422e282c: xor r8, rdx
    r8 = t79;

    // 0x1422e282f: imul r8, rax
    r8 = t80;

    // 0x1422e2833: xor r8, rbx
    r8 = t81;

    // 0x1422e2843: sete r13b
    r13 = t82;

    // 0x1422e2855: mov rdx, rsi
    rdx = v4721;

    // 0x1422e2858: xor rdx, rax
    rdx = t83;

    // 0x1422e285b: imul rdx, rax
    rdx = t84;

    // 0x1422e285f: mov rcx, rdx
    rcx = v5429;

    // 0x1422e2862: shr rcx, 0x3c
    rcx = t85;

    // 0x1422e2866: mov r8, rdx
    r8 = v5429;

    // 0x1422e2869: shr r8, 0x20
    r8 = t86;

    // 0x1422e286d: shr r8, cl
    r8 = t87;

    // 0x1422e2870: xor r8, rdx
    r8 = t88;

    // 0x1422e2873: imul r8, rax
    r8 = t89;

    // 0x1422e2877: xor r8, rbx
    r8 = t90;

    // 0x1422e2887: sete dil
    rdi = t91;

    // 0x1422e2899: xor rsi, rax
    rsi = t92;

    // 0x1422e289c: imul rsi, rax
    rsi = t93;

    // 0x1422e28a0: mov rcx, rsi
    rcx = v5501;

    // 0x1422e28a3: shr rcx, 0x3c
    rcx = t94;

    // 0x1422e28a7: mov r8, rsi
    r8 = v5501;

    // 0x1422e28aa: shr r8, 0x20
    r8 = t95;

    // 0x1422e28ae: shr r8, cl
    r8 = t96;

    // 0x1422e28b1: xor r8, rsi
    r8 = t97;

    // 0x1422e28b4: imul r8, rax
    r8 = t98;

    // 0x1422e28b8: xor r8, rbx
    r8 = t99;

    // 0x1422e28c2: mov rax, r8
    rax = v5541;

    // 0x1422e28c5: sub rax, r15
    rax = t100;

    // 0x1422e28c8: sub rax, r14
    rax = t101;

    // 0x1422e28cb: sub rax, r9
    rax = t102;

    // 0x1422e28ce: sub rax, r11
    rax = t103;

    // 0x1422e28db: add rcx, rax
    rcx = t104;

    // 0x1422e28de: add r10, qword ptr [rbp - 0xf0]
    r10 = t105;

    // 0x1422e28e5: add r10, r11
    r10 = t106;

    // 0x1422e28f2: add rdx, r10
    rdx = t107;

    // 0x1422e28f5: mov eax, r13d
    rax = t108;

    // 0x1422e28f8: and al, byte ptr [rbp - 0x38]
    rax = t109;

    // 0x1422e28fb: and al, dil
    rax = t110;

    // 0x1422e28fe: movzx eax, al
    rax = t111;

    // 0x1422e2901: and eax, r12d
    rax = t112;

    // 0x1422e2908: imul rcx, rax
    rcx = t113;

    // 0x1422e290c: add rdx, rcx
    rdx = t114;

    // 0x1422e2916: mov r11, qword ptr [rbp - 0x10]
    r11 = v2805;

    // 0x1422e291a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3393;

    // 0x1422e2921: sub r11, rdx
    r11 = v5692;

    // 0x1422e2924: mov rax, r11
    rax = v5696;

    // 0x1422e292c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3689;

    // 0x1422e2936: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3192;

    // 0x1422e2940: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4697;

    // 0x1422e2947: or rcx, qword ptr [rbp - 0xe0]
    rcx = v4347;

    // 0x1422e2955: add rdx, rax
    rdx = v5706;

    // 0x1422e2958: sub rsi, rdx
    rsi = v5729;

    // 0x1422e295f: add rax, rsi
    rax = v5772;

    // 0x1422e2962: sub r11, rax
    r11 = v5696;

    // 0x1422e2965: mov r10, qword ptr [rbp - 0x48]
    r10 = v3086;

    // 0x1422e2970: sub r10, rdx
    r10 = v5792;

    // 0x1422e2973: sub r10, rsi
    r10 = v5805;

    // 0x1422e2976: imul r10, qword ptr [rbp - 0x70]
    r10 = v5813;

    // 0x1422e297b: add rdx, rsi
    rdx = v5772;

    // 0x1422e297e: add rdx, r10
    rdx = v5821;

    // 0x1422e2981: sub r11, r10
    r11 = t115;

    // 0x1422e2984: mov r9, r11
    r9 = v5841;

    // 0x1422e2987: imul r9, qword ptr [rbp - 0x50]
    r9 = t116;

    // 0x1422e298c: add rdx, r9
    rdx = t117;

    // 0x1422e2994: mov r15, qword ptr [rbp - 0x68]
    r15 = v3006;

    // 0x1422e2998: mov r8d, r15d
    r8 = t118;

    // 0x1422e299b: and r8d, ebx
    r8 = t119;

    // 0x1422e29a4: mov eax, r15d
    rax = t120;

    // 0x1422e29a7: and eax, r12d
    rax = t121;

    // 0x1422e29aa: add eax, eax
    rax = t122;

    // 0x1422e29ac: add r12d, r15d
    r12 = t123;

    // 0x1422e29af: and r12d, ebx
    r12 = t124;

    // 0x1422e29b2: neg eax
    rax = t125;

    // 0x1422e29b4: lea edi, [r15 + rax]
    rdi = t126;

    // 0x1422e29b8: add edi, 0x23a5dd26
    rdi = t127;

    // 0x1422e29be: and edi, ebx
    rdi = t128;

    // 0x1422e29c0: mov r14, r15
    r14 = v5865;

    // 0x1422e29c3: shr r14, 0x1f
    r14 = t129;

    // 0x1422e29c7: mov r13d, r14d
    r13 = t130;

    // 0x1422e29ca: and r13d, ebx
    r13 = t131;

    // 0x1422e29cd: mov rax, r15
    rax = v5865;

    // 0x1422e29d0: shr rax, 0x1e
    rax = t132;

    // 0x1422e29d4: and eax, 0x3f6e27e6
    rax = t133;

    // 0x1422e29de: seta cl
    rcx = t134;

    // 0x1422e29e4: adc r14d, 0x5fb713f3
    r14 = t135;

    // 0x1422e29eb: mov r8d, r14d
    r8 = t135;

    // 0x1422e29ee: sub r8d, eax
    r8 = t136;

    // 0x1422e29f1: sub r8d, ecx
    r8 = t137;

    // 0x1422e29f4: mov r12d, r8d
    r12 = t137;

    // 0x1422e29f7: shl r8, 0x1f
    r8 = t138;

    // 0x1422e29fb: or rdi, r8
    rdi = t139;

    // 0x1422e29fe: and r12d, ebx
    r12 = t140;

    // 0x1422e2a01: and r14d, ebx
    r14 = t141;

    // 0x1422e2a04: mov r8, r15
    r8 = v5865;

    // 0x1422e2a07: shr r8, 0x3e
    r8 = t142;

    // 0x1422e2a0b: or eax, ecx
    rax = t143;

    // 0x1422e2a0d: neg eax
    rax = t144;

    // 0x1422e2a14: sete al
    rax = t145;

    // 0x1422e2a17: and cl, al
    rcx = t146;

    // 0x1422e2a1c: seta al
    rax = t147;

    // 0x1422e2a1f: or al, cl
    rax = t148;

    // 0x1422e2a24: adc r8b, 0
    r8 = t149;

    // 0x1422e2a32: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3591;

    // 0x1422e2a36: mov r14, qword ptr [rbp - 0x78]
    r14 = v3785;

    // 0x1422e2a43: sbb r8b, al
    r8 = t150;

    // 0x1422e2a50: and rax, rdi
    rax = t151;

    // 0x1422e2a53: sub rax, qword ptr [rbp - 0x108]
    rax = v6173;

    // 0x1422e2a5a: movzx ecx, r8b
    rcx = t152;

    // 0x1422e2a5e: shl rcx, 0x3e
    rcx = t153;

    // 0x1422e2a62: add rax, rcx
    rax = t154;

    // 0x1422e2a65: sub rax, rsi
    rax = v6199;

    // 0x1422e2a68: sub rax, r10
    rax = t155;

    // 0x1422e2a6b: sub rax, r9
    rax = t156;

    // 0x1422e2a6e: sub r11, r9
    r11 = t157;

    // 0x1422e2a71: imul rax, qword ptr [rbp - 0x28]
    rax = v6223;

    // 0x1422e2a76: add rdx, rax
    rdx = t158;

    // 0x1422e2a79: sub r11, rax
    r11 = t159;

    // 0x1422e2a7c: imul r11, qword ptr [rbp - 0x20]
    r11 = t160;

    // 0x1422e2a81: add r11, rdx
    r11 = t161;

    // 0x1422e2a88: mov rax, qword ptr [rbp - 0x58]
    rax = v4187;

    // 0x1422e2a8c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3086;

    // 0x1422e2ab0: add r9, rcx
    r9 = v6284;

    // 0x1422e2ab3: mov r13, r10
    r13 = v6298;

    // 0x1422e2ab6: sub r13, rcx
    r13 = t162;

    // 0x1422e2ab9: mov r8, qword ptr [rbp - 0x10]
    r8 = v2805;

    // 0x1422e2abd: mov eax, r8d
    rax = t163;

    // 0x1422e2ac0: and eax, 0x5acc7eb
    rax = t164;

    // 0x1422e2ac5: add eax, eax
    rax = t165;

    // 0x1422e2acc: lea edx, [r8 + rcx]
    rdx = t166;

    // 0x1422e2ad6: and edx, r15d
    rdx = t167;

    // 0x1422e2ad9: neg eax
    rax = t168;

    // 0x1422e2adb: lea r14d, [r8 + rax]
    r14 = t169;

    // 0x1422e2adf: add r14d, 0xdacc7eb
    r14 = t170;

    // 0x1422e2ae6: and r14d, r15d
    r14 = t171;

    // 0x1422e2ae9: mov r11, r8
    r11 = v6320;

    // 0x1422e2aec: shr r11, 0x1c
    r11 = t172;

    // 0x1422e2af0: mov rsi, r8
    rsi = v6320;

    // 0x1422e2af3: mov rax, r8
    rax = v6320;

    // 0x1422e2af6: shr rsi, 0x1b
    rsi = t173;

    // 0x1422e2afa: and esi, 0x2599807
    rsi = t174;

    // 0x1422e2b04: setb dil
    rdi = t175;

    // 0x1422e2b0d: seta cl
    rcx = t176;

    // 0x1422e2b10: add r11d, edi
    r11 = t177;

    // 0x1422e2b18: lea ebx, [r11 + rdx]
    rbx = t178;

    // 0x1422e2b1c: mov edx, ebx
    rdx = t178;

    // 0x1422e2b1e: sub ebx, esi
    rbx = t179;

    // 0x1422e2b20: sub ebx, ecx
    rbx = t180;

    // 0x1422e2b22: mov r8d, ebx
    r8 = t180;

    // 0x1422e2b25: shl rbx, 0x1c
    rbx = t181;

    // 0x1422e2b29: or r14, rbx
    r14 = t182;

    // 0x1422e2b2c: and edx, r15d
    rdx = t183;

    // 0x1422e2b2f: and r8d, r15d
    r8 = t184;

    // 0x1422e2b32: mov rbx, rax
    rbx = v6397;

    // 0x1422e2b35: mov r15, rax
    r15 = v6397;

    // 0x1422e2b38: shr r15, 0x38
    r15 = t185;

    // 0x1422e2b3c: shr rbx, 0x37
    rbx = t186;

    // 0x1422e2b40: and bl, 0xf3
    rbx = t187;

    // 0x1422e2b43: mov rax, qword ptr [rbp - 0x18]
    rax = v3689;

    // 0x1422e2b5d: sete r11b
    r11 = t188;

    // 0x1422e2b61: and dil, r11b
    rdi = t189;

    // 0x1422e2b6b: setb r11b
    r11 = t190;

    // 0x1422e2b6f: or r11b, dil
    r11 = t191;

    // 0x1422e2b75: seta dl
    rdx = t192;

    // 0x1422e2b78: add esi, ecx
    rsi = t193;

    // 0x1422e2b7a: sete al
    rax = t194;

    // 0x1422e2b7d: and cl, al
    rcx = t195;

    // 0x1422e2b7f: or cl, dl
    rcx = t196;

    // 0x1422e2b81: add cl, bl
    rcx = t197;

    // 0x1422e2b83: add r11b, r15b
    r11 = t198;

    // 0x1422e2b89: mul cl
    rax = t199;

    // 0x1422e2b8b: add r11b, al
    r11 = t200;

    // 0x1422e2b8e: add r11b, 0x79
    r11 = t201;

    // 0x1422e2b92: movzx eax, r11b
    rax = t202;

    // 0x1422e2b96: shl rax, 0x38
    rax = t203;

    // 0x1422e2ba4: and r14, rcx
    r14 = t204;

    // 0x1422e2ba7: or r14, rax
    r14 = t205;

    // 0x1422e2baa: lea rax, [r14 + r13]
    rax = t206;

    // 0x1422e2bae: imul rax, qword ptr [rbp - 0x98]
    rax = v6697;

    // 0x1422e2bb6: add r9, rax
    r9 = t207;

    // 0x1422e2bb9: add r13, qword ptr [rbp - 0xf8]
    r13 = t208;

    // 0x1422e2bc0: sub r13, rax
    r13 = t209;

    // 0x1422e2bc3: sub r10, rax
    r10 = t210;

    // 0x1422e2bc6: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5253;

    // 0x1422e2bca: mov r11, rbx
    r11 = v6735;

    // 0x1422e2bcd: or r11, qword ptr [rbp - 0x70]
    r11 = t211;

    // 0x1422e2bd1: mov rax, r13
    rax = v6719;

    // 0x1422e2bd4: imul rax, r11
    rax = t212;

    // 0x1422e2bd8: add r9, rax
    r9 = t213;

    // 0x1422e2bdb: sub r10, rax
    r10 = t214;

    // 0x1422e2bde: sub r13, rax
    r13 = t215;

    // 0x1422e2be1: mov r15, qword ptr [rbp - 0x28]
    r15 = v5306;

    // 0x1422e2be5: imul r10, r15
    r10 = v6760;

    // 0x1422e2be9: add r9, r10
    r9 = t216;

    // 0x1422e2bec: sub r13, r10
    r13 = t217;

    // 0x1422e2bef: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5651;

    // 0x1422e2bf3: imul r13, rdx
    r13 = t218;

    // 0x1422e2bf7: add r13, r9
    r13 = t219;

    // 0x1422e2bfa: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4582;

    // 0x1422e2c08: mov r9, qword ptr [rbp - 0x18]
    r9 = v3689;

    // 0x1422e2c11: or r15, rdx
    r15 = t220;

    // 0x1422e2c14: or r15, r11
    r15 = t221;

    // 0x1422e2c17: mov dl, byte ptr [rbp - 0x88]
    rdx = t222;

    // 0x1422e2c37: or rcx, r15
    rcx = v6834;

    // 0x1422e2c3e: mov rax, qword ptr [rbp - 0x60]
    rax = v2993;

    // 0x1422e2c42: sub rax, r14
    rax = t223;

    // 0x1422e2c45: imul rax, rcx
    rax = t224;

    // 0x1422e2c49: add rax, r14
    rax = t225;

    // 0x1422e2c50: mov rax, qword ptr [rbp - 0x68]
    rax = v3006;

    // 0x1422e2c54: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2805;

    // 0x1422e2c58: sub rax, rdx
    rax = t226;

    // 0x1422e2c5b: imul rax, rcx
    rax = t227;

    // 0x1422e2c5f: add rax, rdx
    rax = t228;

    // 0x1422e2c70: imul rax, rcx
    rax = t229;

    // 0x1422e2c7e: lea r10, [rax + rcx]
    r10 = t230;

    // 0x1422e2c82: inc r10
    r10 = t231;

    // 0x1422e2c85: mov r8, qword ptr [rbp - 0x130]
    r8 = v4170;

    // 0x1422e2c9c: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3650;

    // 0x1422e2ca9: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4398;

    // 0x1422e2cb9: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2854;

    // 0x1422e2cbd: mov rax, qword ptr [rbp - 0x40]
    rax = v3357;

    // 0x1422e2cc7: mov rax, r9
    rax = v6821;

    // 0x1422e2ccd: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3970;

    // 0x1422e2cd7: or rcx, r8
    rcx = v7062;

    // 0x1422e2cda: mov r8b, byte ptr [rbp - 1]
    r8 = t91;

    // 0x1422e2cde: and r8b, byte ptr [rbp - 2]
    r8 = t232;

    // 0x1422e2ce2: and r8b, byte ptr [rbp - 0x38]
    r8 = t233;

    // 0x1422e2ce6: movzx r8d, r8b
    r8 = t234;

    // 0x1422e2cea: and r8d, edx
    r8 = t235;

    // 0x1422e2cfa: or rcx, rbx
    rcx = t236;

    // 0x1422e2cfd: or rcx, rdi
    rcx = v7140;

    // 0x1422e2d07: mov rax, rcx
    rax = v7147;

    // 0x1422e2d0a: or rax, r8
    rax = t237;

    // 0x1422e2d17: imul rcx, rax
    rcx = t238;

    // 0x1422e2d25: mul rdx
    rax = t239;
    rdx = t240;

    // 0x1422e2d28: add rdx, rcx
    rdx = t241;

    // 0x1422e2d2b: imul r10, qword ptr [rbp - 0x100]
    r10 = t242;

    // 0x1422e2d41: add rax, rcx
    rax = t243;

    // 0x1422e2d4e: adc rcx, rdx
    rcx = t244;

    // 0x1422e2d51: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3034;

    // 0x1422e2d5c: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3021;

    // 0x1422e2d6e: mov r9, rdx
    r9 = v7243;

    // 0x1422e2d71: add r9, rsi
    r9 = v7238;

    // 0x1422e2d74: add r9, rcx
    r9 = v7232;

    // 0x1422e2d77: mov rax, qword ptr [rbp - 0xa8]
    rax = v3192;

    // 0x1422e2d7e: mov r12, rax
    r12 = v7276;

    // 0x1422e2da3: or rsi, rdx
    rsi = v7316;

    // 0x1422e2def: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5673;

    // 0x1422e2df6: mov r10, qword ptr [rbp - 0x90]
    r10 = v2673;

    // 0x1422e2e00: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6263;

    // 0x1422e2e0c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6918;

    // 0x1422e2e14: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6953;

    // 0x1422e2e1f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7195;

    // 0x1422e2e2a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7242;

    // 0x1422e2e52: or rsi, rax
    rsi = v7590;

    // 0x1422e2e55: or r11, qword ptr [rbp - 0x88]
    r11 = v6739;

    // 0x1422e2e5c: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3047;

    // 0x1422e2e63: sub rdx, rsi
    rdx = v7611;

    // 0x1422e2e66: imul r11, rdx
    r11 = t245;

    // 0x1422e2e74: mov r9, qword ptr [rbp - 0x18]
    r9 = v3689;

    // 0x1422e2e7b: sub rax, rsi
    rax = v7629;

    // 0x1422e2e7e: sub rax, r11
    rax = t246;

    // 0x1422e2e8b: add rcx, rax
    rcx = t247;

    // 0x1422e2e8e: lea rax, [r11 + rsi]
    rax = v7621;

    // 0x1422e2e92: sub rdx, r11
    rdx = t248;

    // 0x1422e2e95: imul rcx, qword ptr [rbp - 0x28]
    rcx = v7654;

    // 0x1422e2e9a: add rax, rcx
    rax = t249;

    // 0x1422e2e9d: sub rdx, rcx
    rdx = t250;

    // 0x1422e2ea0: imul rdx, qword ptr [rbp - 0x20]
    rdx = t251;

    // 0x1422e2ea5: add rdx, rax
    rdx = t252;

    // 0x1422e2eaf: mov r8, qword ptr [rbp - 0x58]
    r8 = v4187;

    // 0x1422e2eb3: mov rax, r8
    rax = v7715;

    // 0x1422e2eb6: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3060;

    // 0x1422e2ecf: add rcx, rsi
    rcx = v7719;

    // 0x1422e2eee: add rdx, rsi
    rdx = v7747;

    // 0x1422e2ef1: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5738;

    // 0x1422e2efc: add rcx, rdx
    rcx = v7761;

    // 0x1422e2eff: sub rsi, rdx
    rsi = v7747;

    // 0x1422e2f06: add rsi, rcx
    rsi = v7765;

    // 0x1422e2f10: mov rax, r8
    rax = v7715;

    // 0x1422e2f13: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3073;

    // 0x1422e2f2c: add rcx, rsi
    rcx = v7806;

    // 0x1422e2f2f: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3151;

    // 0x1422e2f36: sub rdx, rsi
    rdx = t253;

    // 0x1422e2f47: add rdx, rsi
    rdx = v7828;

    // 0x1422e2f4a: imul rdx, rdi
    rdx = v7842;

    // 0x1422e2f4e: add rcx, rdx
    rcx = t254;

    // 0x1422e2f51: sub rsi, rdx
    rsi = t255;

    // 0x1422e2f54: imul rsi, r15
    rsi = t256;

    // 0x1422e2f58: add rsi, rcx
    rsi = t257;

    // 0x1422e2f5b: mov rdi, r10
    rdi = v7471;

    // 0x1422e2f72: mov r10, r9
    r10 = v7627;

    // 0x1422e2f75: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3099;

    // 0x1422e2f7c: sub rdx, rax
    rdx = t258;

    // 0x1422e2f89: add rcx, rdx
    rcx = t259;

    // 0x1422e2f99: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6886;

    // 0x1422e2f9d: imul rcx, rsi
    rcx = t260;

    // 0x1422e2fa1: add rdx, rcx
    rdx = t261;

    // 0x1422e2fab: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3112;

    // 0x1422e2fb2: mov rax, qword ptr [rbp - 0xf8]
    rax = v2818;

    // 0x1422e2fb9: sub rcx, rax
    rcx = t262;

    // 0x1422e2fbc: imul rcx, rsi
    rcx = t263;

    // 0x1422e2fc0: add rcx, rax
    rcx = t264;

    // 0x1422e2fca: mov rbx, qword ptr [rbp - 0x188]
    rbx = v3125;

    // 0x1422e2fd1: mov r9, rbx
    r9 = v7996;

    // 0x1422e2fd4: mov r15, r8
    r15 = v7715;

    // 0x1422e2fe5: mov rax, r9
    rax = v8002;

    // 0x1422e2feb: mov rcx, rax
    rcx = v8010;

    // 0x1422e2ffc: add rdx, rax
    rdx = v8019;

    // 0x1422e2fff: mov r12, qword ptr [rbp - 0x190]
    r12 = v3138;

    // 0x1422e3006: mov rdi, r12
    rdi = v8031;

    // 0x1422e3011: add rsi, rdx
    rsi = v8023;

    // 0x1422e3014: add rcx, rbx
    rcx = v7996;

    // 0x1422e301a: mov r13, qword ptr [rbp - 0xa0]
    r13 = v7020;

    // 0x1422e3021: or r13, qword ptr [rbp - 0x40]
    r13 = v7115;

    // 0x1422e303d: mov rax, r9
    rax = v8002;

    // 0x1422e3043: mov r9, rax
    r9 = v8086;

    // 0x1422e3046: add rdx, r8
    rdx = v8078;

    // 0x1422e304d: add rdi, rdx
    rdi = v8093;

    // 0x1422e305d: mov rdx, r9
    rdx = v8091;

    // 0x1422e3060: sub rdx, rbx
    rdx = v8122;

    // 0x1422e3063: mov r8, rdi
    r8 = v8105;

    // 0x1422e3066: sbb r8, r12
    r8 = v8132;

    // 0x1422e3069: add rdx, rax
    rdx = v8115;

    // 0x1422e3076: adc rax, r8
    rax = v8150;

    // 0x1422e3093: imul rdx, r13
    rdx = v8172;

    // 0x1422e3097: imul r8, r13
    r8 = v8162;

    // 0x1422e309b: add rcx, r8
    rcx = v8184;

    // 0x1422e309e: adc rsi, rdx
    rsi = v8180;

    // 0x1422e30a1: mov r13, qword ptr [rbp - 0x50]
    r13 = v5253;

    // 0x1422e30a5: or r14, r13
    r14 = t265;

    // 0x1422e30ab: sbb rdi, rdx
    rdi = v8105;

    // 0x1422e30ae: mov r8, rdi
    r8 = v8221;

    // 0x1422e30b5: imul r14, r9
    r14 = t266;

    // 0x1422e30b9: add rcx, r14
    rcx = t267;

    // 0x1422e30bc: adc rsi, r8
    rsi = t268;

    // 0x1422e30c9: mov rax, rbx
    rax = v7996;

    // 0x1422e30dd: add rdx, r11
    rdx = v8259;

    // 0x1422e30e0: mov r11, r12
    r11 = v8031;

    // 0x1422e30e7: add r11, rdx
    r11 = v8270;

    // 0x1422e30ea: add rax, r9
    rax = v8213;

    // 0x1422e30f0: sub rax, r14
    rax = t269;

    // 0x1422e30f3: sbb r11, r8
    r11 = t270;

    // 0x1422e30f6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7097;

    // 0x1422e30fa: imul r11, rdx
    r11 = t271;

    // 0x1422e30fe: imul rax, rdx
    rax = t272;

    // 0x1422e3102: add rax, rcx
    rax = t273;

    // 0x1422e3105: adc r11, rsi
    r11 = t274;

    // 0x1422e3108: mov r10, qword ptr [rbp - 0x90]
    r10 = v2673;

    // 0x1422e310f: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7977;

    // 0x1422e3139: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3218;

    // 0x1422e3150: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3151;

    // 0x1422e3157: lea rcx, [rdx + r8]
    rcx = t275;

    // 0x1422e315b: mov rdi, rcx
    rdi = v8418;

    // 0x1422e3162: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3393;

    // 0x1422e3169: add r9, rdx
    r9 = v8408;

    // 0x1422e316c: sub r9, rdi
    r9 = v8428;

    // 0x1422e316f: imul r9, qword ptr [rbp - 0x98]
    r9 = v8436;

    // 0x1422e3177: sub rcx, rdi
    rcx = v8418;

    // 0x1422e317a: sub rcx, r9
    rcx = t276;

    // 0x1422e3187: imul rsi, r8
    rsi = t277;

    // 0x1422e318b: add rsi, rdx
    rsi = t278;

    // 0x1422e319c: sub rsi, rdi
    rsi = v8470;

    // 0x1422e319f: sub rdx, rdi
    rdx = v8478;

    // 0x1422e31a2: add rax, rdi
    rax = v8486;

    // 0x1422e31a5: mov rdi, rcx
    rdi = v8456;

    // 0x1422e31a8: imul rdi, qword ptr [rbp - 0x70]
    rdi = v8518;

    // 0x1422e31ad: sub rsi, rdi
    rsi = t279;

    // 0x1422e31b0: sub rsi, r9
    rsi = t280;

    // 0x1422e31b3: sub rdx, rdi
    rdx = t281;

    // 0x1422e31b6: sub rdx, r9
    rdx = t282;

    // 0x1422e31bc: sub rcx, rdi
    rcx = t283;

    // 0x1422e31bf: add rax, rdi
    rax = t284;

    // 0x1422e31c2: imul rsi, r13
    rsi = t285;

    // 0x1422e31c6: sub rdx, rsi
    rdx = t286;

    // 0x1422e31c9: sub rcx, rsi
    rcx = t287;

    // 0x1422e31cc: add rax, rsi
    rax = t288;

    // 0x1422e31cf: imul rdx, qword ptr [rbp - 0x28]
    rdx = v8584;

    // 0x1422e31d4: sub rcx, rdx
    rcx = t289;

    // 0x1422e31d7: add rax, rdx
    rax = t290;

    // 0x1422e31e4: add rsi, rax
    rsi = t291;

    // 0x1422e31e7: imul rcx, qword ptr [rbp - 0x20]
    rcx = t292;

    // 0x1422e31ec: add rsi, rcx
    rsi = t293;

    // 0x1422e31f9: mov r13, qword ptr [rbp - 0x1a8]
    r13 = v3177;

    // 0x1422e3200: mov rcx, r13
    rcx = v8652;

    // 0x1422e3211: mov rax, r13
    rax = v8652;

    // 0x1422e3217: mov r10, rax
    r10 = v8664;

    // 0x1422e321a: add rdx, rcx
    rdx = v8656;

    // 0x1422e321d: mov r12, qword ptr [rbp - 0x1b0]
    r12 = v3164;

    // 0x1422e3228: add rbx, rdx
    rbx = v8671;

    // 0x1422e322b: mov rax, qword ptr [rbp - 0xb0]
    rax = v7147;

    // 0x1422e3232: mov rdi, rax
    rdi = v8693;

    // 0x1422e3238: mov r9, rax
    r9 = v8697;

    // 0x1422e323b: mov rcx, rdx
    rcx = v8698;

    // 0x1422e3242: add rcx, rdi
    rcx = v8706;

    // 0x1422e324f: mov r14, rcx
    r14 = v8710;

    // 0x1422e3267: mov r8, rax
    r8 = v8732;

    // 0x1422e326a: mov rdi, rdx
    rdi = v8733;

    // 0x1422e326d: add rdi, r15
    rdi = v8728;

    // 0x1422e3270: add rdi, r14
    rdi = v8722;

    // 0x1422e3273: add r8, r10
    r8 = v8669;

    // 0x1422e3283: mov rax, r13
    rax = v8652;

    // 0x1422e3289: mov r10, rax
    r10 = v8777;

    // 0x1422e329a: add rdx, rax
    rdx = v8786;

    // 0x1422e329d: mov rax, r12
    rax = v8679;

    // 0x1422e32a4: add rax, rdx
    rax = v8790;

    // 0x1422e32a7: mov rbx, rax
    rbx = v8804;

    // 0x1422e32bc: mov rax, r9
    rax = v8702;

    // 0x1422e32c2: add rdx, r11
    rdx = v8820;

    // 0x1422e32c5: add rdx, rcx
    rdx = v8816;

    // 0x1422e32c8: add rax, r10
    rax = v8782;

    // 0x1422e32ce: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7097;

    // 0x1422e32da: add rax, r8
    rax = v8757;

    // 0x1422e32e0: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x1422e32ff: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3919;

    // 0x1422e3306: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5104;

    // 0x1422e330d: sub rcx, rdx
    rcx = t294;

    // 0x1422e331a: add rax, rcx
    rax = t295;

    // 0x1422e331d: mov r9, qword ptr [rbp - 0x50]
    r9 = v5253;

    // 0x1422e3321: imul rax, r9
    rax = t296;

    // 0x1422e3325: mov rcx, qword ptr [rbp - 0x140]
    rcx = v5541;

    // 0x1422e332c: sub rcx, rdx
    rcx = t297;

    // 0x1422e332f: sub rcx, rax
    rcx = t298;

    // 0x1422e3332: mov rsi, rcx
    rsi = v8962;

    // 0x1422e333f: add rcx, rsi
    rcx = t299;

    // 0x1422e3349: add rdx, rax
    rdx = t300;

    // 0x1422e3356: add rax, rdx
    rax = t301;

    // 0x1422e3359: mov r11, qword ptr [rbp - 0x20]
    r11 = v5651;

    // 0x1422e335d: imul rcx, r11
    rcx = t302;

    // 0x1422e3361: add rax, rcx
    rax = t303;

    // 0x1422e3376: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4187;

    // 0x1422e3396: add rcx, rdx
    rcx = v9047;

    // 0x1422e3399: imul rcx, qword ptr [rbp - 0xe0]
    rcx = v9049;

    // 0x1422e33b9: sub rdx, rsi
    rdx = v9061;

    // 0x1422e33c9: imul rdi, qword ptr [rbp - 0x70]
    rdi = v9093;

    // 0x1422e33de: imul r8, r9
    r8 = t304;

    // 0x1422e33e2: sub rdx, r8
    rdx = t305;

    // 0x1422e33ef: add r9, rdx
    r9 = t306;

    // 0x1422e33f2: imul r9, qword ptr [rbp - 0x28]
    r9 = v9137;

    // 0x1422e33f7: sub rdx, r9
    rdx = t307;

    // 0x1422e3404: add r10, rdx
    r10 = t308;

    // 0x1422e3407: imul r10, r11
    r10 = t309;

    // 0x1422e340b: add rax, qword ptr [rbp - 0x1b8]
    rax = v2831;

    // 0x1422e3415: add rax, rsi
    rax = v9179;

    // 0x1422e341b: add rax, r8
    rax = t310;

    // 0x1422e341e: add rax, r9
    rax = t311;

    // 0x1422e3421: add rax, r10
    rax = t312;

    // 0x1422e342e: add rcx, rax
    rcx = t313;

    // 0x1422e3431: add rcx, qword ptr [rbp - 0xd0]
    rcx = t314;

    // 0x1422e343f: pop rbp
    rbp = v2057;

    // 0x1403fa888: mov rsp, r12
    rsp = v8889;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7484;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6804;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7508;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7521;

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
    rax = v7785;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7874;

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
    rbx = v7942;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8352;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t315;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8642;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401d986f: mov ebp, r9d
    rbp = t316;

    // 0x1401d9872: mov rdi, r8
    rdi = v9277;

    // 0x1401d987a: mov rsi, rcx
    rsi = v9271;

    // 0x1401d989b: mov rdx, rcx
    rdx = v9271;

    // 0x1401d989e: imul rdx, rax
    rdx = t317;

    // 0x1401d98a2: mov r13, rdx
    r13 = v9480;

    // 0x1401d98a5: shr r13, 0x20
    r13 = t318;

    // 0x1401d98a9: mov rcx, rdx
    rcx = v9480;

    // 0x1401d98ac: shr rcx, 0x3c
    rcx = t319;

    // 0x1401d98b0: shr r13, cl
    r13 = t320;

    // 0x1401d98b3: xor r13, rdx
    r13 = t321;

    // 0x1401d98b6: imul r13, rax
    r13 = t322;

    // 0x1401d98ba: xor r13, rsi
    r13 = t323;

    // 0x1401d98c7: imul rax, r13
    rax = t324;

    // 0x1401d98d2: neg rax
    rax = t325;

    // 0x1401d98e3: imul rax, r13
    rax = t326;

    // 0x1401d98ee: neg rax
    rax = t327;

    // 0x1401d98f1: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401d98ff: imul rax, r13
    rax = t328;

    // 0x1401d990d: xor r15, rsi
    r15 = t329;

    // 0x1401d9910: xor r15, rax
    r15 = t330;

    // 0x1401d9913: mov r9, rcx
    r9 = v9543;

    // 0x1401d9916: and r9, r8
    r9 = 0x0;

    // 0x1401d9919: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401d991d: imul rbx, r13
    rbx = t331;

    // 0x1401d9928: sub rax, rbx
    rax = t332;

    // 0x1401d992b: mov r8, r15
    r8 = v9578;

    // 0x1401d992e: call rax
    rsp = 0x7fff001fef18;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t333;
    *(uint8_t*)0x7fff001fee4e = t334;
    *(uint8_t*)0x7fff001fee4d = t335;
    *(uint8_t*)0x7fff001fee4c = t336;
    *(uint8_t*)0x7fff001fee4b = t337;
    *(uint8_t*)0x7fff001fee4a = t338;
    *(uint8_t*)0x7fff001fee49 = t339;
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
    *(uint8_t*)0x7fff001fee77 = t340;
    *(uint8_t*)0x7fff001fee76 = t341;
    *(uint8_t*)0x7fff001fee75 = t342;
    *(uint8_t*)0x7fff001fee74 = t343;
    *(uint8_t*)0x7fff001fee73 = t344;
    *(uint8_t*)0x7fff001fee72 = t345;
    *(uint8_t*)0x7fff001fee71 = t346;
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
    *(uint8_t*)0x7fff001fee97 = t347;
    *(uint8_t*)0x7fff001fee96 = t348;
    *(uint8_t*)0x7fff001fee95 = t349;
    *(uint8_t*)0x7fff001fee94 = t350;
    *(uint8_t*)0x7fff001fee93 = t351;
    *(uint8_t*)0x7fff001fee92 = t352;
    *(uint8_t*)0x7fff001fee91 = t353;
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
    *(uint8_t*)0x7fff001feecf = t354;
    *(uint8_t*)0x7fff001feece = t355;
    *(uint8_t*)0x7fff001feecd = t356;
    *(uint8_t*)0x7fff001feecc = t357;
    *(uint8_t*)0x7fff001feecb = t358;
    *(uint8_t*)0x7fff001feeca = t359;
    *(uint8_t*)0x7fff001feec9 = t360;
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
    *(uint8_t*)0x7fff001fee27 = t361;
    *(uint8_t*)0x7fff001fee26 = t362;
    *(uint8_t*)0x7fff001fee25 = t363;
    *(uint8_t*)0x7fff001fee24 = t364;
    *(uint8_t*)0x7fff001fee23 = t365;
    *(uint8_t*)0x7fff001fee22 = t366;
    *(uint8_t*)0x7fff001fee21 = t367;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t368;
    *(uint8_t*)0x7fff001fef2e = t369;
    *(uint8_t*)0x7fff001fef2d = t370;
    *(uint8_t*)0x7fff001fef2c = t371;
    *(uint8_t*)0x7fff001fef2b = t372;
    *(uint8_t*)0x7fff001fef2a = t373;
    *(uint8_t*)0x7fff001fef29 = t374;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t375;
    *(uint8_t*)0x7fff001fef3e = t376;
    *(uint8_t*)0x7fff001fef3d = t377;
    *(uint8_t*)0x7fff001fef3c = t378;
    *(uint8_t*)0x7fff001fef3b = t379;
    *(uint8_t*)0x7fff001fef3a = t380;
    *(uint8_t*)0x7fff001fef39 = t381;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t382;
    *(uint8_t*)0x7fff001fef46 = t383;
    *(uint8_t*)0x7fff001fef45 = t384;
    *(uint8_t*)0x7fff001fef44 = t385;
    *(uint8_t*)0x7fff001fef43 = t386;
    *(uint8_t*)0x7fff001fef42 = t387;
    *(uint8_t*)0x7fff001fef41 = t388;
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
    *(uint8_t*)0x7fff001fef67 = t389;
    *(uint8_t*)0x7fff001fef66 = t390;
    *(uint8_t*)0x7fff001fef65 = t391;
    *(uint8_t*)0x7fff001fef64 = t392;
    *(uint8_t*)0x7fff001fef63 = t393;
    *(uint8_t*)0x7fff001fef62 = t394;
    *(uint8_t*)0x7fff001fef61 = t395;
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
    *(uint8_t*)0x7fff001fef97 = t396;
    *(uint8_t*)0x7fff001fef96 = t397;
    *(uint8_t*)0x7fff001fef95 = t398;
    *(uint8_t*)0x7fff001fef94 = t399;
    *(uint8_t*)0x7fff001fef93 = t400;
    *(uint8_t*)0x7fff001fef92 = t401;
    *(uint8_t*)0x7fff001fef91 = t402;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t403;
    *(uint8_t*)0x7fff001fef9e = t404;
    *(uint8_t*)0x7fff001fef9d = t405;
    *(uint8_t*)0x7fff001fef9c = t406;
    *(uint8_t*)0x7fff001fef9b = t407;
    *(uint8_t*)0x7fff001fef9a = t408;
    *(uint8_t*)0x7fff001fef99 = t409;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t410;
    *(uint8_t*)0x7fff001fefb6 = t411;
    *(uint8_t*)0x7fff001fefb5 = t412;
    *(uint8_t*)0x7fff001fefb4 = t413;
    *(uint8_t*)0x7fff001fefb3 = t414;
    *(uint8_t*)0x7fff001fefb2 = t415;
    *(uint8_t*)0x7fff001fefb1 = t416;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403b8b83: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423cf723: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423cf734: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1422e1f4f: push rbp
    *(uint8_t*)0x7fff001fee37 = t389;
    *(uint8_t*)0x7fff001fee36 = t390;
    *(uint8_t*)0x7fff001fee35 = t391;
    *(uint8_t*)0x7fff001fee34 = t392;
    *(uint8_t*)0x7fff001fee33 = t393;
    *(uint8_t*)0x7fff001fee32 = t394;
    *(uint8_t*)0x7fff001fee31 = t395;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1422e1f5e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xe9;
    *(uint8_t*)0x7fff001fed46 = 0xc2;
    *(uint8_t*)0x7fff001fed45 = 0x8e;
    *(uint8_t*)0x7fff001fed44 = 0xe9;
    *(uint8_t*)0x7fff001fed43 = 0x75;
    *(uint8_t*)0x7fff001fed42 = 0xd3;
    *(uint8_t*)0x7fff001fed41 = 0x1e;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x1422e1f6a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t417;
    *(uint8_t*)0x7fff001fee26 = t418;
    *(uint8_t*)0x7fff001fee25 = t419;
    *(uint8_t*)0x7fff001fee24 = t420;
    *(uint8_t*)0x7fff001fee23 = t421;
    *(uint8_t*)0x7fff001fee22 = t422;
    *(uint8_t*)0x7fff001fee21 = t423;
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x1422e1f73: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t424;
    *(uint8_t*)0x7fff001fed3e = t425;
    *(uint8_t*)0x7fff001fed3d = t426;
    *(uint8_t*)0x7fff001fed3c = t427;
    *(uint8_t*)0x7fff001fed3b = t428;
    *(uint8_t*)0x7fff001fed3a = t429;
    *(uint8_t*)0x7fff001fed39 = t430;
    *(uint64_t*)0x7fff001fed38 = v2818;

    // 0x1422e1f96: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2cec4f3973f5eb58;

    // 0x1422e1fac: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9c9b77a82be7ad60;

    // 0x1422e1fbd: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9c9b77a82be7ad5f;

    // 0x1422e1fd5: cmp r10, rax
    *(bytes<0>*)<sym> = 0x57301e899d95b3ae;

    // 0x1422e201c: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x1422e2028: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t431;
    *(uint8_t*)0x7fff001fedd6 = t432;
    *(uint8_t*)0x7fff001fedd5 = t433;
    *(uint8_t*)0x7fff001fedd4 = t434;
    *(uint8_t*)0x7fff001fedd3 = t435;
    *(uint8_t*)0x7fff001fedd2 = t436;
    *(uint8_t*)0x7fff001fedd1 = t437;
    *(uint64_t*)0x7fff001fedd0 = v2993;

    // 0x1422e2034: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t438;
    *(uint8_t*)0x7fff001fedce = t439;
    *(uint8_t*)0x7fff001fedcd = t440;
    *(uint8_t*)0x7fff001fedcc = t441;
    *(uint8_t*)0x7fff001fedcb = t442;
    *(uint8_t*)0x7fff001fedca = t443;
    *(uint8_t*)0x7fff001fedc9 = t444;
    *(uint64_t*)0x7fff001fedc8 = v3006;

    // 0x1422e2048: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3021;

    // 0x1422e2057: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3034;

    // 0x1422e2066: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t445;
    *(uint8_t*)0x7fff001fecd6 = t446;
    *(uint8_t*)0x7fff001fecd5 = t447;
    *(uint8_t*)0x7fff001fecd4 = t448;
    *(uint8_t*)0x7fff001fecd3 = t449;
    *(uint8_t*)0x7fff001fecd2 = t450;
    *(uint8_t*)0x7fff001fecd1 = t451;
    *(uint64_t*)0x7fff001fecd0 = v3047;

    // 0x1422e2075: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3060;

    // 0x1422e2084: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t452;
    *(uint8_t*)0x7fff001fecb6 = t453;
    *(uint8_t*)0x7fff001fecb5 = t454;
    *(uint8_t*)0x7fff001fecb4 = t455;
    *(uint8_t*)0x7fff001fecb3 = t456;
    *(uint8_t*)0x7fff001fecb2 = t457;
    *(uint8_t*)0x7fff001fecb1 = t458;
    *(uint64_t*)0x7fff001fecb0 = v3073;

    // 0x1422e2093: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t459;
    *(uint8_t*)0x7fff001fedee = t460;
    *(uint8_t*)0x7fff001feded = t461;
    *(uint8_t*)0x7fff001fedec = t462;
    *(uint8_t*)0x7fff001fedeb = t463;
    *(uint8_t*)0x7fff001fedea = t464;
    *(uint8_t*)0x7fff001fede9 = t465;
    *(uint64_t*)0x7fff001fede8 = v3086;

    // 0x1422e209f: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = t466;
    *(uint8_t*)0x7fff001fecbe = t467;
    *(uint8_t*)0x7fff001fecbd = t468;
    *(uint8_t*)0x7fff001fecbc = t469;
    *(uint8_t*)0x7fff001fecbb = t470;
    *(uint8_t*)0x7fff001fecba = t471;
    *(uint8_t*)0x7fff001fecb9 = t472;
    *(uint64_t*)0x7fff001fecb8 = v3099;

    // 0x1422e20ae: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t473;
    *(uint8_t*)0x7fff001fed7e = t474;
    *(uint8_t*)0x7fff001fed7d = t475;
    *(uint8_t*)0x7fff001fed7c = t476;
    *(uint8_t*)0x7fff001fed7b = t477;
    *(uint8_t*)0x7fff001fed7a = t478;
    *(uint8_t*)0x7fff001fed79 = t479;
    *(uint64_t*)0x7fff001fed78 = v3112;

    // 0x1422e20bd: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3125;

    // 0x1422e20cc: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3138;

    // 0x1422e20db: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t480;
    *(uint8_t*)0x7fff001fed4e = t481;
    *(uint8_t*)0x7fff001fed4d = t482;
    *(uint8_t*)0x7fff001fed4c = t483;
    *(uint8_t*)0x7fff001fed4b = t484;
    *(uint8_t*)0x7fff001fed4a = t485;
    *(uint8_t*)0x7fff001fed49 = t486;
    *(uint64_t*)0x7fff001fed48 = v3151;

    // 0x1422e20ea: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3164;

    // 0x1422e20f9: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3177;

    // 0x1422e210e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3192;

    // 0x1422e212b: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0xff;
    *(uint8_t*)0x7fff001fec96 = 0xff;
    *(uint8_t*)0x7fff001fec95 = 0x80;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0xff;
    *(uint8_t*)0x7fff001fec92 = 0xe0;
    *(uint8_t*)0x7fff001fec91 = 0x10;
    *(uint64_t*)0x7fff001fec90 = v3218;

    // 0x1422e2148: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x40;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x3d;
    *(uint64_t*)0x7fff001fec78 = v2831;

    // 0x1422e21ac: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3393;

    // 0x1422e21c0: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v3216;

    // 0x1422e2223: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3357;

    // 0x1422e2251: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v2854;

    // 0x1422e2258: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v3591;

    // 0x1422e230a: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x1d;
    *(uint8_t*)0x7fff001fedb9 = 0x98;
    *(uint64_t*)0x7fff001fedb8 = v3785;

    // 0x1422e2373: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fec9f = 0xdd;
    *(uint8_t*)0x7fff001fec9e = 0x7a;
    *(uint8_t*)0x7fff001fec9d = 0x6;
    *(uint8_t*)0x7fff001fec9c = 0x16;
    *(uint8_t*)0x7fff001fec9b = 0x45;
    *(uint8_t*)0x7fff001fec9a = 0xac;
    *(uint8_t*)0x7fff001fec99 = 0x32;
    *(uint64_t*)0x7fff001fec98 = v3919;

    // 0x1422e239c: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3970;

    // 0x1422e23ad: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x60;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x4;
    *(uint64_t*)0x7fff001fecc8 = v2962;

    // 0x1422e23eb: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4068;

    // 0x1422e2432: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3df3d88f10acefbe;

    // 0x1422e2439: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4170;

    // 0x1422e244d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4187;

    // 0x1422e24b7: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3650;

    // 0x1422e24d4: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4347;

    // 0x1422e24f1: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xca;
    *(uint8_t*)0x7fff001fed16 = 0x58;
    *(uint8_t*)0x7fff001fed15 = 0x3f;
    *(uint8_t*)0x7fff001fed14 = 0xa1;
    *(uint8_t*)0x7fff001fed13 = 0x75;
    *(uint8_t*)0x7fff001fed12 = 0xe3;
    *(uint8_t*)0x7fff001fed11 = 0xd3;
    *(uint64_t*)0x7fff001fed10 = v4380;

    // 0x1422e24fe: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4398;

    // 0x1422e2541: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x76;
    *(uint8_t*)0x7fff001fed1e = 0xb9;
    *(uint8_t*)0x7fff001fed1d = 0x6b;
    *(uint8_t*)0x7fff001fed1c = 0xb1;
    *(uint8_t*)0x7fff001fed1b = 0x8d;
    *(uint8_t*)0x7fff001fed1a = 0xc6;
    *(uint8_t*)0x7fff001fed19 = 0xd3;
    *(uint64_t*)0x7fff001fed18 = v4473;

    // 0x1422e254c: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1422e259a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xf0;
    *(uint8_t*)0x7fff001fed26 = 0x84;
    *(uint8_t*)0x7fff001fed25 = 0x80;
    *(uint8_t*)0x7fff001fed24 = 0x56;
    *(uint8_t*)0x7fff001fed23 = 0xb3;
    *(uint8_t*)0x7fff001fed22 = 0x87;
    *(uint8_t*)0x7fff001fed21 = 0x22;
    *(uint64_t*)0x7fff001fed20 = v4582;

    // 0x1422e25a7: mov dword ptr [rbp - 0xbc], eax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x1422e25f5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4697;

    // 0x1422e26ea: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0xf0;
    *(uint8_t*)0x7fff001fee1e = 0xf3;
    *(uint8_t*)0x7fff001fee1d = 0x5e;
    *(uint8_t*)0x7fff001fee1c = 0xdc;
    *(uint8_t*)0x7fff001fee1b = 0xa4;
    *(uint8_t*)0x7fff001fee1a = 0x21;
    *(uint8_t*)0x7fff001fee19 = 0x52;
    *(uint64_t*)0x7fff001fee18 = v3689;

    // 0x1422e2709: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5020;

    // 0x1422e274a: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t487;
    *(uint8_t*)0x7fff001fecee = t488;
    *(uint8_t*)0x7fff001feced = t489;
    *(uint8_t*)0x7fff001fecec = t490;
    *(uint8_t*)0x7fff001feceb = t491;
    *(uint8_t*)0x7fff001fecea = t492;
    *(uint8_t*)0x7fff001fece9 = t493;
    *(uint64_t*)0x7fff001fece8 = v5104;

    // 0x1422e27bf: and r11d, edi
    *(bytes<0>*)<sym> = t494;

    // 0x1422e27c2: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t495;
    *(uint8_t*)0x7fff001fede6 = t496;
    *(uint8_t*)0x7fff001fede5 = t497;
    *(uint8_t*)0x7fff001fede4 = t498;
    *(uint8_t*)0x7fff001fede3 = t499;
    *(uint8_t*)0x7fff001fede2 = t500;
    *(uint8_t*)0x7fff001fede1 = t501;
    *(uint64_t*)0x7fff001fede0 = v5253;

    // 0x1422e27eb: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5306;

    // 0x1422e2800: cmp rdx, rax
    *(bytes<0>*)<sym> = t502;

    // 0x1422e2840: cmp r8, rax
    *(bytes<0>*)<sym> = t503;

    // 0x1422e2847: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = t504;
    *(uint8_t*)0x7fff001fee2e = t504;

    // 0x1422e2884: cmp r8, rax
    *(bytes<0>*)<sym> = t505;

    // 0x1422e288b: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = t506;
    *(uint8_t*)0x7fff001fee2f = t506;

    // 0x1422e28bb: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t507;
    *(uint8_t*)0x7fff001fecf6 = t508;
    *(uint8_t*)0x7fff001fecf5 = t509;
    *(uint8_t*)0x7fff001fecf4 = t510;
    *(uint8_t*)0x7fff001fecf3 = t511;
    *(uint8_t*)0x7fff001fecf2 = t512;
    *(uint8_t*)0x7fff001fecf1 = t513;
    *(uint64_t*)0x7fff001fecf0 = v5541;

    // 0x1422e28f5: mov eax, r13d
    *(bytes<0>*)<sym> = t514;

    // 0x1422e28fe: movzx eax, al
    *(bytes<0>*)<sym> = t515;
    *(bytes<0>*)<sym> = t516;

    // 0x1422e2901: and eax, r12d
    *(bytes<0>*)<sym> = t517;

    // 0x1422e2904: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t518;
    *(uint8_t*)0x7fff001fee16 = t519;
    *(uint8_t*)0x7fff001fee15 = t520;
    *(uint8_t*)0x7fff001fee14 = t521;
    *(uint8_t*)0x7fff001fee13 = t522;
    *(uint8_t*)0x7fff001fee12 = t523;
    *(uint8_t*)0x7fff001fee11 = t524;
    *(uint64_t*)0x7fff001fee10 = v5651;

    // 0x1422e290f: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t525;
    *(uint8_t*)0x7fff001fed66 = t526;
    *(uint8_t*)0x7fff001fed65 = t527;
    *(uint8_t*)0x7fff001fed64 = t528;
    *(uint8_t*)0x7fff001fed63 = t529;
    *(uint8_t*)0x7fff001fed62 = t530;
    *(uint8_t*)0x7fff001fed61 = t531;
    *(uint64_t*)0x7fff001fed60 = v5673;

    // 0x1422e294e: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5738;

    // 0x1422e2969: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5756;

    // 0x1422e2998: mov r8d, r15d
    *(bytes<0>*)<sym> = t532;

    // 0x1422e299b: and r8d, ebx
    *(bytes<0>*)<sym> = t533;

    // 0x1422e29a4: mov eax, r15d
    *(bytes<0>*)<sym> = t532;

    // 0x1422e29a7: and eax, r12d
    *(bytes<0>*)<sym> = t534;

    // 0x1422e29aa: add eax, eax
    *(bytes<0>*)<sym> = t535;

    // 0x1422e29ac: add r12d, r15d
    *(bytes<0>*)<sym> = t536;

    // 0x1422e29af: and r12d, ebx
    *(bytes<0>*)<sym> = t537;

    // 0x1422e29b2: neg eax
    *(bytes<0>*)<sym> = t538;

    // 0x1422e29b4: lea edi, [r15 + rax]
    *(bytes<0>*)<sym> = t539;

    // 0x1422e29b8: add edi, 0x23a5dd26
    *(bytes<0>*)<sym> = t540;

    // 0x1422e29be: and edi, ebx
    *(bytes<0>*)<sym> = t541;

    // 0x1422e29c7: mov r13d, r14d
    *(bytes<0>*)<sym> = t542;

    // 0x1422e29ca: and r13d, ebx
    *(bytes<0>*)<sym> = t543;

    // 0x1422e29d4: and eax, 0x3f6e27e6
    *(bytes<0>*)<sym> = t544;

    // 0x1422e29db: cmp edi, r12d
    *(bytes<0>*)<sym> = t545;

    // 0x1422e29e1: cmp r12d, r8d
    *(bytes<0>*)<sym> = t546;

    // 0x1422e29e4: adc r14d, 0x5fb713f3
    *(bytes<0>*)<sym> = t547;

    // 0x1422e29ee: sub r8d, eax
    *(bytes<0>*)<sym> = t548;

    // 0x1422e29f1: sub r8d, ecx
    *(bytes<0>*)<sym> = t549;

    // 0x1422e29fe: and r12d, ebx
    *(bytes<0>*)<sym> = t550;

    // 0x1422e2a01: and r14d, ebx
    *(bytes<0>*)<sym> = t551;

    // 0x1422e2a0b: or eax, ecx
    *(bytes<0>*)<sym> = t552;

    // 0x1422e2a0d: neg eax
    *(bytes<0>*)<sym> = t553;

    // 0x1422e2a0f: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = t554;

    // 0x1422e2a19: cmp r12d, r14d
    *(bytes<0>*)<sym> = t555;

    // 0x1422e2a21: cmp r14d, r13d
    *(bytes<0>*)<sym> = t556;

    // 0x1422e2a3a: mov qword ptr [rcx + rbx], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1d;
    *(uint8_t*)0x7fff001ff009 = 0x98;
    *(uint64_t*)0x7fff001ff008 = v6148;

    // 0x1422e2a5a: movzx ecx, r8b
    *(bytes<0>*)<sym> = t557;
    *(bytes<0>*)<sym> = t558;

    // 0x1422e2a84: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t559;
    *(uint8_t*)0x7fff001fedb6 = t560;
    *(uint8_t*)0x7fff001fedb5 = t561;
    *(uint8_t*)0x7fff001fedb4 = t562;
    *(uint8_t*)0x7fff001fedb3 = t563;
    *(uint8_t*)0x7fff001fedb2 = t564;
    *(uint8_t*)0x7fff001fedb1 = t565;
    *(uint64_t*)0x7fff001fedb0 = v6263;

    // 0x1422e2abd: mov eax, r8d
    *(bytes<0>*)<sym> = t566;

    // 0x1422e2ac0: and eax, 0x5acc7eb
    *(bytes<0>*)<sym> = t567;

    // 0x1422e2ac5: add eax, eax
    *(bytes<0>*)<sym> = t568;

    // 0x1422e2acc: lea edx, [r8 + rcx]
    *(bytes<0>*)<sym> = t569;

    // 0x1422e2ad6: and edx, r15d
    *(bytes<0>*)<sym> = t570;

    // 0x1422e2ad9: neg eax
    *(bytes<0>*)<sym> = t571;

    // 0x1422e2adb: lea r14d, [r8 + rax]
    *(bytes<0>*)<sym> = t572;

    // 0x1422e2adf: add r14d, 0xdacc7eb
    *(bytes<0>*)<sym> = t573;

    // 0x1422e2ae6: and r14d, r15d
    *(bytes<0>*)<sym> = t574;

    // 0x1422e2afa: and esi, 0x2599807
    *(bytes<0>*)<sym> = t575;

    // 0x1422e2b02: cmp edx, ecx
    *(bytes<0>*)<sym> = t576;

    // 0x1422e2b0a: cmp r14d, edx
    *(bytes<0>*)<sym> = t577;

    // 0x1422e2b10: add r11d, edi
    *(bytes<0>*)<sym> = t578;

    // 0x1422e2b18: lea ebx, [r11 + rdx]
    *(bytes<0>*)<sym> = t579;

    // 0x1422e2b1e: sub ebx, esi
    *(bytes<0>*)<sym> = t580;

    // 0x1422e2b20: sub ebx, ecx
    *(bytes<0>*)<sym> = t581;

    // 0x1422e2b2c: and edx, r15d
    *(bytes<0>*)<sym> = t582;

    // 0x1422e2b2f: and r8d, r15d
    *(bytes<0>*)<sym> = t583;

    // 0x1422e2b56: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = t584;

    // 0x1422e2b69: cmp edx, eax
    *(bytes<0>*)<sym> = t585;

    // 0x1422e2b72: cmp r8d, edx
    *(bytes<0>*)<sym> = t586;

    // 0x1422e2b78: add esi, ecx
    *(bytes<0>*)<sym> = t587;

    // 0x1422e2b92: movzx eax, r11b
    *(bytes<0>*)<sym> = t588;
    *(bytes<0>*)<sym> = t589;

    // 0x1422e2c30: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6873;

    // 0x1422e2c3a: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t590;
    *(uint8_t*)0x7fff001fedee = t591;
    *(uint8_t*)0x7fff001feded = t592;
    *(uint8_t*)0x7fff001fedec = t593;
    *(uint8_t*)0x7fff001fedeb = t594;
    *(uint8_t*)0x7fff001fedea = t595;
    *(uint8_t*)0x7fff001fede9 = t596;
    *(uint64_t*)0x7fff001fede8 = v6886;

    // 0x1422e2c4c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t597;
    *(uint8_t*)0x7fff001fedd6 = t598;
    *(uint8_t*)0x7fff001fedd5 = t599;
    *(uint8_t*)0x7fff001fedd4 = t600;
    *(uint8_t*)0x7fff001fedd3 = t601;
    *(uint8_t*)0x7fff001fedd2 = t602;
    *(uint8_t*)0x7fff001fedd1 = t603;
    *(uint64_t*)0x7fff001fedd0 = v6918;

    // 0x1422e2c62: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t604;
    *(uint8_t*)0x7fff001fedce = t605;
    *(uint8_t*)0x7fff001fedcd = t606;
    *(uint8_t*)0x7fff001fedcc = t607;
    *(uint8_t*)0x7fff001fedcb = t608;
    *(uint8_t*)0x7fff001fedca = t609;
    *(uint8_t*)0x7fff001fedc9 = t610;
    *(uint64_t*)0x7fff001fedc8 = v6953;

    // 0x1422e2cb2: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7020;

    // 0x1422e2ce6: movzx r8d, r8b
    *(bytes<0>*)<sym> = t611;
    *(bytes<0>*)<sym> = t612;

    // 0x1422e2cea: and r8d, edx
    *(bytes<0>*)<sym> = t613;

    // 0x1422e2ced: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t614;
    *(uint8_t*)0x7fff001fee26 = t615;
    *(uint8_t*)0x7fff001fee25 = t616;
    *(uint8_t*)0x7fff001fee24 = t617;
    *(uint8_t*)0x7fff001fee23 = t618;
    *(uint8_t*)0x7fff001fee22 = t619;
    *(uint8_t*)0x7fff001fee21 = t620;
    *(uint64_t*)0x7fff001fee20 = v7097;

    // 0x1422e2cf3: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7115;

    // 0x1422e2d00: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t621;
    *(uint8_t*)0x7fff001fed86 = t622;
    *(uint8_t*)0x7fff001fed85 = t623;
    *(uint8_t*)0x7fff001fed84 = t624;
    *(uint8_t*)0x7fff001fed83 = t625;
    *(uint8_t*)0x7fff001fed82 = t626;
    *(uint8_t*)0x7fff001fed81 = t627;
    *(uint64_t*)0x7fff001fed80 = v7147;

    // 0x1422e2d33: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t628;
    *(uint8_t*)0x7fff001fedfe = t629;
    *(uint8_t*)0x7fff001fedfd = t630;
    *(uint8_t*)0x7fff001fedfc = t631;
    *(uint8_t*)0x7fff001fedfb = t632;
    *(uint8_t*)0x7fff001fedfa = t633;
    *(uint8_t*)0x7fff001fedf9 = t634;
    *(uint64_t*)0x7fff001fedf8 = v7195;

    // 0x1422e2d6a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7242;

    // 0x1422e2dc3: cmp edx, eax
    *(bytes<0>*)<sym> = 0xf0000001;

    // 0x1422e2dd7: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0xfffff;

    // 0x1422e2de2: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xfff00001;

    // 0x1422e2ded: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xfffff;

    // 0x1422e2dfd: mov qword ptr [r10], rcx
    *(uint8_t*)0x7fff001fee47 = t635;
    *(uint8_t*)0x7fff001fee46 = t636;
    *(uint8_t*)0x7fff001fee45 = t637;
    *(uint8_t*)0x7fff001fee44 = t638;
    *(uint8_t*)0x7fff001fee43 = t639;
    *(uint8_t*)0x7fff001fee42 = t640;
    *(uint8_t*)0x7fff001fee41 = t641;
    *(uint64_t*)0x7fff001fee40 = v7469;

    // 0x1422e2e04: mov qword ptr [r10 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t642;
    *(uint8_t*)0x7fff001fee4e = t643;
    *(uint8_t*)0x7fff001fee4d = t644;
    *(uint8_t*)0x7fff001fee4c = t645;
    *(uint8_t*)0x7fff001fee4b = t646;
    *(uint8_t*)0x7fff001fee4a = t647;
    *(uint8_t*)0x7fff001fee49 = t648;
    *(uint64_t*)0x7fff001fee48 = v7484;

    // 0x1422e2e08: mov qword ptr [r10 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t649;
    *(uint8_t*)0x7fff001fee76 = t650;
    *(uint8_t*)0x7fff001fee75 = t651;
    *(uint8_t*)0x7fff001fee74 = t652;
    *(uint8_t*)0x7fff001fee73 = t653;
    *(uint8_t*)0x7fff001fee72 = t654;
    *(uint8_t*)0x7fff001fee71 = t655;
    *(uint64_t*)0x7fff001fee70 = v6804;

    // 0x1422e2e10: mov qword ptr [r10 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t656;
    *(uint8_t*)0x7fff001fee96 = t657;
    *(uint8_t*)0x7fff001fee95 = t658;
    *(uint8_t*)0x7fff001fee94 = t659;
    *(uint8_t*)0x7fff001fee93 = t660;
    *(uint8_t*)0x7fff001fee92 = t661;
    *(uint8_t*)0x7fff001fee91 = t662;
    *(uint64_t*)0x7fff001fee90 = v7508;

    // 0x1422e2e18: mov qword ptr [r10 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t663;
    *(uint8_t*)0x7fff001feece = t664;
    *(uint8_t*)0x7fff001feecd = t665;
    *(uint8_t*)0x7fff001feecc = t666;
    *(uint8_t*)0x7fff001feecb = t667;
    *(uint8_t*)0x7fff001feeca = t668;
    *(uint8_t*)0x7fff001feec9 = t669;
    *(uint64_t*)0x7fff001feec8 = v7521;

    // 0x1422e2e23: mov qword ptr [r10 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t670;
    *(uint8_t*)0x7fff001feeee = t671;
    *(uint8_t*)0x7fff001feeed = t672;
    *(uint8_t*)0x7fff001feeec = t673;
    *(uint8_t*)0x7fff001feeeb = t674;
    *(uint8_t*)0x7fff001feeea = t675;
    *(uint8_t*)0x7fff001feee9 = t676;
    *(uint64_t*)0x7fff001feee8 = v7534;

    // 0x1422e2e2e: mov qword ptr [r10 + 0xd8], rcx
    *(uint64_t*)0x7fff001fef18 = v7547;

    // 0x1422e2e35: mov qword ptr [r10 + 0xe0], r9
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7268;

    // 0x1422e2ea8: mov qword ptr [r10 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t677;
    *(uint8_t*)0x7fff001fef2e = t678;
    *(uint8_t*)0x7fff001fef2d = t679;
    *(uint8_t*)0x7fff001fef2c = t680;
    *(uint8_t*)0x7fff001fef2b = t681;
    *(uint8_t*)0x7fff001fef2a = t682;
    *(uint8_t*)0x7fff001fef29 = t683;
    *(uint64_t*)0x7fff001fef28 = v7696;

    // 0x1422e2f09: mov qword ptr [r10 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7785;

    // 0x1422e2f5e: mov qword ptr [r10 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t684;
    *(uint8_t*)0x7fff001fef46 = t685;
    *(uint8_t*)0x7fff001fef45 = t686;
    *(uint8_t*)0x7fff001fef44 = t687;
    *(uint8_t*)0x7fff001fef43 = t688;
    *(uint8_t*)0x7fff001fef42 = t689;
    *(uint8_t*)0x7fff001fef41 = t690;
    *(uint64_t*)0x7fff001fef40 = v7874;

    // 0x1422e2fa4: mov qword ptr [rdi + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t691;
    *(uint8_t*)0x7fff001fef96 = t692;
    *(uint8_t*)0x7fff001fef95 = t693;
    *(uint8_t*)0x7fff001fef94 = t694;
    *(uint8_t*)0x7fff001fef93 = t695;
    *(uint8_t*)0x7fff001fef92 = t696;
    *(uint8_t*)0x7fff001fef91 = t697;
    *(uint64_t*)0x7fff001fef90 = v7942;

    // 0x1422e2fc3: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t698;
    *(uint8_t*)0x7fff001fed7e = t699;
    *(uint8_t*)0x7fff001fed7d = t700;
    *(uint8_t*)0x7fff001fed7c = t701;
    *(uint8_t*)0x7fff001fed7b = t702;
    *(uint8_t*)0x7fff001fed7a = t703;
    *(uint8_t*)0x7fff001fed79 = t704;
    *(uint64_t*)0x7fff001fed78 = v7977;

    // 0x1422e3116: mov qword ptr [r10 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t705;
    *(uint8_t*)0x7fff001fef9e = t706;
    *(uint8_t*)0x7fff001fef9d = t707;
    *(uint8_t*)0x7fff001fef9c = t708;
    *(uint8_t*)0x7fff001fef9b = t709;
    *(uint8_t*)0x7fff001fef9a = t710;
    *(uint8_t*)0x7fff001fef99 = t711;
    *(uint64_t*)0x7fff001fef98 = v8352;

    // 0x1422e311d: mov qword ptr [r10 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t712;
    *(uint8_t*)0x7fff001fefa6 = t713;
    *(uint8_t*)0x7fff001fefa5 = t714;
    *(uint8_t*)0x7fff001fefa4 = t715;
    *(uint8_t*)0x7fff001fefa3 = t716;
    *(uint8_t*)0x7fff001fefa2 = t717;
    *(uint8_t*)0x7fff001fefa1 = t718;
    *(uint64_t*)0x7fff001fefa0 = v8334;

    // 0x1422e3124: mov qword ptr [r10 + 0x168], r11
    *(uint8_t*)0x7fff001fefaf = t719;
    *(uint8_t*)0x7fff001fefae = t720;
    *(uint8_t*)0x7fff001fefad = t721;
    *(uint8_t*)0x7fff001fefac = t722;
    *(uint8_t*)0x7fff001fefab = t723;
    *(uint8_t*)0x7fff001fefaa = t724;
    *(uint8_t*)0x7fff001fefa9 = t725;
    *(uint64_t*)0x7fff001fefa8 = v8342;

    // 0x1422e32e7: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t726;
    *(uint8_t*)0x7fff001fefb6 = t727;
    *(uint8_t*)0x7fff001fefb5 = t728;
    *(uint8_t*)0x7fff001fefb4 = t729;
    *(uint8_t*)0x7fff001fefb3 = t730;
    *(uint8_t*)0x7fff001fefb2 = t731;
    *(uint8_t*)0x7fff001fefb1 = t732;
    *(uint64_t*)0x7fff001fefb0 = v8642;

    // 0x1422e32ef: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v8873;

    // 0x1422e32f7: mov qword ptr [r12 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v8881;

    // 0x1422e3364: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t733;
    *(uint8_t*)0x7fff001fefde = t734;
    *(uint8_t*)0x7fff001fefdd = t735;
    *(uint8_t*)0x7fff001fefdc = t736;
    *(uint8_t*)0x7fff001fefdb = t737;
    *(uint8_t*)0x7fff001fefda = t738;
    *(uint8_t*)0x7fff001fefd9 = t739;
    *(uint64_t*)0x7fff001fefd8 = v9014;

    // 0x1403fa88b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xa8;
    *(uint64_t*)0x7fff001fee38 = 0x1403fa890;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t740;

    // 0x1403fa898: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xa8;
    *(uint64_t*)0x7fff001feff8 = 0x1403fa89c;

    // 0x1401d985c: push r15
    *(uint8_t*)0x7fff001feff7 = t741;
    *(uint8_t*)0x7fff001feff6 = t742;
    *(uint8_t*)0x7fff001feff5 = t743;
    *(uint8_t*)0x7fff001feff4 = t744;
    *(uint8_t*)0x7fff001feff3 = t745;
    *(uint8_t*)0x7fff001feff2 = t746;
    *(uint8_t*)0x7fff001feff1 = t747;
    *(uint64_t*)0x7fff001feff0 = v9307;

    // 0x1401d985e: push r14
    *(uint8_t*)0x7fff001fefef = t748;
    *(uint8_t*)0x7fff001fefee = t749;
    *(uint8_t*)0x7fff001fefed = t750;
    *(uint8_t*)0x7fff001fefec = t751;
    *(uint8_t*)0x7fff001fefeb = t752;
    *(uint8_t*)0x7fff001fefea = t753;
    *(uint8_t*)0x7fff001fefe9 = t754;
    *(uint64_t*)0x7fff001fefe8 = v9283;

    // 0x1401d9860: push r13
    *(uint8_t*)0x7fff001fefe7 = t755;
    *(uint8_t*)0x7fff001fefe6 = t756;
    *(uint8_t*)0x7fff001fefe5 = t757;
    *(uint8_t*)0x7fff001fefe4 = t758;
    *(uint8_t*)0x7fff001fefe3 = t759;
    *(uint8_t*)0x7fff001fefe2 = t760;
    *(uint8_t*)0x7fff001fefe1 = t761;
    *(uint64_t*)0x7fff001fefe0 = v9305;

    // 0x1401d9862: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9281;

    // 0x1401d9864: push rsi
    *(uint8_t*)0x7fff001fefd7 = t762;
    *(uint8_t*)0x7fff001fefd6 = t763;
    *(uint8_t*)0x7fff001fefd5 = t764;
    *(uint8_t*)0x7fff001fefd4 = t765;
    *(uint8_t*)0x7fff001fefd3 = t766;
    *(uint8_t*)0x7fff001fefd2 = t767;
    *(uint8_t*)0x7fff001fefd1 = t768;
    *(uint64_t*)0x7fff001fefd0 = v9291;

    // 0x1401d9865: push rdi
    *(uint8_t*)0x7fff001fefcf = t769;
    *(uint8_t*)0x7fff001fefce = t770;
    *(uint8_t*)0x7fff001fefcd = t771;
    *(uint8_t*)0x7fff001fefcc = t772;
    *(uint8_t*)0x7fff001fefcb = t773;
    *(uint8_t*)0x7fff001fefca = t774;
    *(uint8_t*)0x7fff001fefc9 = t775;
    *(uint64_t*)0x7fff001fefc8 = v9323;

    // 0x1401d9866: push rbp
    *(uint8_t*)0x7fff001fefc7 = t776;
    *(uint8_t*)0x7fff001fefc6 = t777;
    *(uint8_t*)0x7fff001fefc5 = t778;
    *(uint8_t*)0x7fff001fefc4 = t779;
    *(uint8_t*)0x7fff001fefc3 = t780;
    *(uint8_t*)0x7fff001fefc2 = t781;
    *(uint8_t*)0x7fff001fefc1 = t782;
    *(uint64_t*)0x7fff001fefc0 = v9313;

    // 0x1401d9867: push rbx
    *(uint8_t*)0x7fff001fefbf = t783;
    *(uint8_t*)0x7fff001fefbe = t784;
    *(uint8_t*)0x7fff001fefbd = t785;
    *(uint8_t*)0x7fff001fefbc = t786;
    *(uint8_t*)0x7fff001fefbb = t787;
    *(uint8_t*)0x7fff001fefba = t788;
    *(uint8_t*)0x7fff001fefb9 = t789;
    *(uint64_t*)0x7fff001fefb8 = v9321;

    // 0x1401d986f: mov ebp, r9d
    *(bytes<0>*)<sym> = t790;

    // 0x1401d9875: mov qword ptr [rsp + 0x48], rdx
    *(uint8_t*)0x7fff001fef6f = t791;
    *(uint8_t*)0x7fff001fef6e = t792;
    *(uint8_t*)0x7fff001fef6d = t793;
    *(uint8_t*)0x7fff001fef6c = t794;
    *(uint8_t*)0x7fff001fef6b = t795;
    *(uint8_t*)0x7fff001fef6a = t796;
    *(uint8_t*)0x7fff001fef69 = t797;
    *(uint64_t*)0x7fff001fef68 = v9328;

    // 0x1401d992e: call rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0x1d;
    *(uint8_t*)0x7fff001fef19 = 0x99;
    *(uint64_t*)0x7fff001fef18 = 0x1401d9930;

    // 0x24f0e5e7c607dfdf: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t798;
    *(uint8_t*)0x24f0e5e7c607dfdf = t798;

    // 0x24f0e5e7c607dfe1: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t799;
    *(uint8_t*)0x24f0e5e7c607dfdf = t799;

    // 0x24f0e5e7c607dfe3: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t800;
    *(uint8_t*)0x24f0e5e7c607dfdf = t800;

    // 0x24f0e5e7c607dfe5: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t801;
    *(uint8_t*)0x24f0e5e7c607dfdf = t801;

    // 0x24f0e5e7c607dfe7: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t802;
    *(uint8_t*)0x24f0e5e7c607dfdf = t802;

    // 0x24f0e5e7c607dfe9: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t803;
    *(uint8_t*)0x24f0e5e7c607dfdf = t803;

    // 0x24f0e5e7c607dfeb: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t804;
    *(uint8_t*)0x24f0e5e7c607dfdf = t804;

    // 0x24f0e5e7c607dfed: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t805;
    *(uint8_t*)0x24f0e5e7c607dfdf = t805;

    // 0x24f0e5e7c607dfef: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t806;
    *(uint8_t*)0x24f0e5e7c607dfdf = t806;

    // 0x24f0e5e7c607dff1: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t807;
    *(uint8_t*)0x24f0e5e7c607dfdf = t807;

    // 0x24f0e5e7c607dff3: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t808;
    *(uint8_t*)0x24f0e5e7c607dfdf = t808;

    // 0x24f0e5e7c607dff5: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t809;
    *(uint8_t*)0x24f0e5e7c607dfdf = t809;

    // 0x24f0e5e7c607dff7: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t810;
    *(uint8_t*)0x24f0e5e7c607dfdf = t810;

    // 0x24f0e5e7c607dff9: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t811;
    *(uint8_t*)0x24f0e5e7c607dfdf = t811;

    // 0x24f0e5e7c607dffb: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t812;
    *(uint8_t*)0x24f0e5e7c607dfdf = t812;

    // 0x24f0e5e7c607dffd: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t813;
    *(uint8_t*)0x24f0e5e7c607dfdf = t813;

    // 0x24f0e5e7c607dfff: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t814;
    *(uint8_t*)0x24f0e5e7c607dfdf = t814;

    // 0x24f0e5e7c607e001: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t815;
    *(uint8_t*)0x24f0e5e7c607dfdf = t815;

    // 0x24f0e5e7c607e003: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t816;
    *(uint8_t*)0x24f0e5e7c607dfdf = t816;

    // 0x24f0e5e7c607e005: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t817;
    *(uint8_t*)0x24f0e5e7c607dfdf = t817;

    // 0x24f0e5e7c607e007: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t818;
    *(uint8_t*)0x24f0e5e7c607dfdf = t818;

    // 0x24f0e5e7c607e009: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t819;
    *(uint8_t*)0x24f0e5e7c607dfdf = t819;

    // 0x24f0e5e7c607e00b: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t820;
    *(uint8_t*)0x24f0e5e7c607dfdf = t820;

    // 0x24f0e5e7c607e00d: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t821;
    *(uint8_t*)0x24f0e5e7c607dfdf = t821;

    // 0x24f0e5e7c607e00f: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t822;
    *(uint8_t*)0x24f0e5e7c607dfdf = t822;

    // 0x24f0e5e7c607e011: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t823;
    *(uint8_t*)0x24f0e5e7c607dfdf = t823;

    // 0x24f0e5e7c607e013: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t824;
    *(uint8_t*)0x24f0e5e7c607dfdf = t824;

    // 0x24f0e5e7c607e015: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t825;
    *(uint8_t*)0x24f0e5e7c607dfdf = t825;

    // 0x24f0e5e7c607e017: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t826;
    *(uint8_t*)0x24f0e5e7c607dfdf = t826;

    // 0x24f0e5e7c607e019: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t827;
    *(uint8_t*)0x24f0e5e7c607dfdf = t827;

    // 0x24f0e5e7c607e01b: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t828;
    *(uint8_t*)0x24f0e5e7c607dfdf = t828;

    // 0x24f0e5e7c607e01d: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t829;
    *(uint8_t*)0x24f0e5e7c607dfdf = t829;

    // 0x24f0e5e7c607e01f: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t830;
    *(uint8_t*)0x24f0e5e7c607dfdf = t830;

    // 0x24f0e5e7c607e021: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t831;
    *(uint8_t*)0x24f0e5e7c607dfdf = t831;

    // 0x24f0e5e7c607e023: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t832;
    *(uint8_t*)0x24f0e5e7c607dfdf = t832;

    // 0x24f0e5e7c607e025: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t833;
    *(uint8_t*)0x24f0e5e7c607dfdf = t833;

    // 0x24f0e5e7c607e027: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t834;
    *(uint8_t*)0x24f0e5e7c607dfdf = t834;

    // 0x24f0e5e7c607e029: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t835;
    *(uint8_t*)0x24f0e5e7c607dfdf = t835;

    // 0x24f0e5e7c607e02b: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t836;
    *(uint8_t*)0x24f0e5e7c607dfdf = t836;

    // 0x24f0e5e7c607e02d: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t837;
    *(uint8_t*)0x24f0e5e7c607dfdf = t837;

    // 0x24f0e5e7c607e02f: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t838;
    *(uint8_t*)0x24f0e5e7c607dfdf = t838;

    // 0x24f0e5e7c607e031: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t839;
    *(uint8_t*)0x24f0e5e7c607dfdf = t839;

    // 0x24f0e5e7c607e033: add byte ptr [rax], al
    *(uint8_t*)0x24f0e5e7c607dfdf = t840;
    *(uint8_t*)0x24f0e5e7c607dfdf = t840;
```
