# Devirtualized pseudocode — chain bdll_1803ce0dd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ce0dd` |
| seed | `0x92a378688d3df6be` |
| insns_emulated | `1210` |
| expected_insns | `1118` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1065 |
| raw mem_writes | 1412 |
| stmts after lifting | 2477 |
| constant-only writes before fold | 1177 |
| constant-only writes after fold  | 1177 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 585 |
| CSE duplicate RHS avoided | 31 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0xd82d21e9a3d83a40
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2842 * v2792)
    t2 = zext<?>(v2875)
    t3 = concat(0x0, -(zext<?>(v2891)))
    t4 = (v3018 - v3031)
    t5 = (v3179 + v3005)
    t6 = (v3331 - v3031)
    t7 = (v3419 + v3151)
    t8 = (v3421 + v3401)
    t9 = (v3688 * v3690)
   t10 = (v3692 + v3031)
   t11 = (v3166 - v3031)
   t12 = (v3744 + v3717)
   t13 = (v3801 + v3751)
   t14 = (v4033 * v3690)
   t15 = (v4203 ^ v4199)
   t16 = (v4205 * v4199)
   t17 = (v4216 >> 0x3c)
   t18 = (v4225 >> 0x20)
   t19 = (v4227 >> (zext<64>(extract<7:0>(v4218)) & 0x3f))
   t20 = (v4243 ^ v4241)
   t21 = (v4245 * v4241)
   t22 = (v4256 >> 0x3c)
   t23 = (v4265 >> 0x20)
   t24 = (v4267 >> (zext<64>(extract<7:0>(v4258)) & 0x3f))
   t25 = (v4234 ^ v4212)
   t26 = (v4281 * v4199)
   t27 = (v4274 ^ v4252)
   t28 = (v4292 * v4241)
   t29 = (v4299 ^ v4288)
   t30 = (v4310 ^ v4303)
   t31 = (v4321 ^ v4319)
   t32 = (v4323 * v4319)
   t33 = (v4334 >> 0x3c)
   t34 = (v4343 >> 0x20)
   t35 = (v4345 >> (zext<64>(extract<7:0>(v4336)) & 0x3f))
   t36 = (v4352 ^ v4330)
   t37 = (v4359 * v4319)
   t38 = (v4366 ^ v4288)
   t39 = (v4377 ^ v4370)
   t40 = (v4388 ^ v4386)
   t41 = (v4390 * v4386)
   t42 = (v4401 >> 0x3c)
   t43 = (v4410 >> 0x20)
   t44 = (v4412 >> (zext<64>(extract<7:0>(v4403)) & 0x3f))
   t45 = (v4379 | v4312)
   t46 = (v4419 ^ v4397)
   t47 = (v4433 * v4386)
   t48 = (v4440 ^ v4288)
   t49 = (v4451 ^ v4444)
   t50 = (v4453 | v4426)
   t51 = concat(0x0, ((v4512 == 1) ? 0x1 : 0x0))
   t52 = (v4201 ^ v4516)
   t53 = (v4518 * v4516)
   t54 = (v4529 >> 0x3c)
   t55 = (v4538 >> 0x20)
   t56 = (v4540 >> (zext<64>(extract<7:0>(v4531)) & 0x3f))
   t57 = (v4547 ^ v4525)
   t58 = (v4554 * v4516)
   t59 = (v4561 ^ v4288)
   t60 = (v4591 - v4583)
   t61 = (v4601 + v4593)
   t62 = zext<?>(v4717)
   t63 = (v4603 * v4718)
   t64 = (v4736 + v4583)
   t65 = (v5092 - v5078)
   t66 = (v5142 + v5094)
   t67 = (v5078 + v5299)
   t68 = (v5316 - v5314)
   t69 = (v5527 - v5078)
   t70 = (v5529 - v5299)
   t71 = (v5537 - v5328)
   t72 = (v5553 + v5545)
   t73 = (v5314 + v3045)
   t74 = (v5563 + v5328)
   t75 = zext<?>(v5617)
   t76 = zext<?>(v5620)
   t77 = zext<?>(v5628)
   t78 = zext<?>(v5631)
   t79 = (v5639 >> 0x1c)
   t80 = zext<?>(v5648)
   t81 = zext<?>(v5651)
   t82 = zext<?>(v5667)
   t83 = (v5668 << 0x1c)
   t84 = (v5678 | v5632)
   t85 = zext<?>(v5692)
   t86 = (v5700 >> 0x38)
   t87 = concat(extract<63:8>(v5702), (extract<7:0>(v5702) + zext<?>(v5711)))
   t88 = zext<?>(v5730)
   t89 = (v5731 << 0x38)
   t90 = (v5685 & v5740)
   t91 = (v5742 | v5733)
   t92 = (v5756 * v5749)
   t93 = (v5758 - v5762)
   t94 = (v5774 + v5762)
   t95 = (v5786 * v3071)
   t96 = (v5788 - v5778)
   t97 = (v5792 * v5800)
   t98 = (v5802 + v5778)
   t99 = (v5615 - v5806)
  t100 = -(v5806)
  t101 = (v5806 + v5824)
  t102 = (v5828 - v5824)
  t103 = (v5859 + v5836)
  t104 = (v5915 * v5917)
  t105 = (v5923 * v5917)
  t106 = (v5917 + v5929)
  t107 = (v5919 + v5929)
  t108 = (v5943 - v5939)
  t109 = (v5951 * v5800)
  t110 = (v5925 + v5929)
  t111 = (v5963 - v5939)
  t112 = (v5971 - v5959)
  t113 = (v5987 - v5939)
  t114 = (v5989 - v5959)
  t115 = (v5939 + v5902)
  t116 = (v6005 + v5959)
  t117 = (v5997 - v6023)
  t118 = (v6013 + v6023)
  t119 = (v6035 + v6043)
  t120 = (v6066 + v3151)
  t121 = (v6068 + v6089)
  t122 = (v6115 * v6117)
  t123 = (v6123 * v6117)
  t124 = (v6099 + v6117)
  t125 = (v6119 + v6099)
  t126 = (v6135 - v6131)
  t127 = (v6143 * v5800)
  t128 = (v6125 + v6099)
  t129 = (v6155 - v6131)
  t130 = (v6163 - v6151)
  t131 = (v6183 - v6131)
  t132 = (v6185 - v6151)
  t133 = (v6193 - v6179)
  t134 = (v6209 + v6201)
  t135 = (v6131 + v6229)
  t136 = (v6237 + v6151)
  t137 = (v6245 + v6179)
  t138 = (v6253 + v6272)
  t139 = (v6295 * v6297)
  t140 = (v6297 + v6099)
  t141 = (v6299 + v6099)
  t142 = (v6311 - v6319)
  t143 = (v6303 - v6319)
  t144 = (v6319 + v6229)
  t145 = (v6323 * v5800)
  t146 = (v6331 - v6347)
  t147 = (v6339 + v6347)
  t148 = (v6359 + v6387)
  t149 = zext<?>(v6417)
  t150 = zext<?>(v6463)
  t151 = zext<?>(v6466)
  t152 = zext<?>(v6474)
  t153 = zext<?>(v6484)
  t154 = (v6513 & v6509)
  t155 = zext<?>(v6533)
  t156 = zext<?>(v6541)
  t157 = zext<?>(v6569)
  t158 = concat(0x0, (((~(v6587) & ~(v6591)) == 1) ? 0x1 : 0x0))
  t159 = zext<?>(v6612)
  t160 = (v6631 << 0x1c)
  t161 = (v6641 | v6542)
  t162 = zext<?>(v6673)
  t163 = zext<?>(v6681)
  t164 = concat(0xf3f5c976ca5bec, (((~(v6721) & ~(v6725)) == 1) ? 0x1 : 0x0))
  t165 = concat(extract<63:8>(v6475), ((v6735 == 1) ? 0x1 : 0x0))
  t166 = concat(0x0, ((((~(v6587) & ~(v6591)) == 1) ? 0x1 : 0x0) & ((v6735 == 1) ? 0x1 : 0x0)))
  t167 = concat(0x0, (((((~(v6587) & ~(v6591)) == 1) ? 0x1 : 0x0) & ((v6735 == 1) ? 0x1 : 0x0)) | (((~(v6721) & ~(v6725)) == 1) ? 0x1 : 0x0)))
  t168 = concat(extract<63:8>(v6475), 0x0)
  t169 = concat(0x0, ((((((~(v6587) & ~(v6591)) == 1) ? 0x1 : 0x0) & ((v6735 == 1) ? 0x1 : 0x0)) | (((~(v6721) & ~(v6725)) == 1) ? 0x1 : 0x0)) + v2924))
  t170 = zext<?>(v6831)
  t171 = (v6832 << 0x38)
  t172 = (v6648 & v6852)
  t173 = (v6854 | v6845)
  t174 = (v6868 & v6870)
  t175 = (v6890 >> 0x1f)
  t176 = (v6892 & v6870)
  t177 = (v6861 >> 0x1f)
  t178 = (v6906 & v6870)
  t179 = (v6920 * v6515)
  t180 = (v6872 * v6899)
  t181 = (v6952 << 0x1f)
  t182 = (v6954 + v6933)
  t183 = (v6969 * v6515)
  t184 = (v6971 << 0x1f)
  t185 = (v6986 + v6961)
  t186 = zext<?>(v7001)
  t187 = zext<?>(v7006)
  t188 = zext<?>(v7016)
  t189 = zext<?>(v7019)
  t190 = zext<?>(v7026)
  t191 = (v6961 & v7035)
  t192 = (v7035 & v6993)
  t193 = (v7062 >> 0x1b)
  t194 = zext<?>(v7071)
  t195 = (v6993 >> 0x1b)
  t196 = zext<?>(v7083)
  t197 = zext<?>(v7093)
  t198 = zext<?>(v7101)
  t199 = zext<?>(v7109)
  t200 = (v7117 >> 0x1c)
  t201 = (v7074 >> 0x1c)
  t202 = zext<?>(v7133)
  t203 = zext<?>(v7136)
  t204 = zext<?>(v7146)
  t205 = concat(0x0, (((~(v7164) & ~(v7168)) == 1) ? 0x1 : 0x0))
  t206 = concat(0x0, (((~(v7181) & ~(v7185)) == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v7189)
  t208 = zext<?>(v7200)
  t209 = zext<?>(v7208)
  t210 = zext<?>(v7217)
  t211 = zext<?>(v7226)
  t212 = (v7218 << 0x1c)
  t213 = (v7110 | v7241)
  t214 = (v7268 >> 0x38)
  t215 = concat(extract<63:8>(v7137), (((~(v7290) & ~(v7294)) == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v7298)
  t217 = concat(extract<63:8>(v7241), ((v7312 == 1) ? 0x1 : 0x0))
  t218 = concat(extract<63:8>(v7316), (v6830 >> 0x6))
  t219 = zext<?>(v7326)
  t220 = zext<?>(v7331)
  t221 = (v7336 >> 0x3e)
  t222 = zext<?>(v7345)
  t223 = zext<?>(v7350)
  t224 = zext<?>(v7359)
  t225 = zext<?>(v7364)
  t226 = (v6948 >> 0x1f)
  t227 = zext<?>(v7380)
  t228 = (v7389 >> 0x1f)
  t229 = zext<?>(v7398)
  t230 = concat(0x0, ((((~(v7164) & ~(v7168)) == 1) ? 0x1 : 0x0) & ((v7312 == 1) ? 0x1 : 0x0)))
  t231 = concat(0x0, (((((~(v7164) & ~(v7168)) == 1) ? 0x1 : 0x0) & ((v7312 == 1) ? 0x1 : 0x0)) | (((~(v7290) & ~(v7294)) == 1) ? 0x1 : 0x0)))
  t232 = (v7423 >> 0x38)
  t233 = concat(0x0, (((~(v7443) & ~(v7447)) == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v7451)
  t235 = concat(0x0, (((~(v7469) & ~(v7473)) == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v7477)
  t237 = (v7055 >> 0x37)
  t238 = concat(extract<63:8>(v7478), (extract<7:0>(v7477) << 0x7))
  t239 = concat(extract<63:8>(v7486), (extract<7:0>(v7486) | (extract<7:0>(v7477) << 0x7)))
  t240 = (v7266 >> 0x37)
  t241 = concat(extract<63:8>(v7486), ((extract<7:0>(v7486) | (extract<7:0>(v7477) << 0x7)) & extract<7:0>(v7509)))
  t242 = concat(extract<63:8>(v7493), (extract<7:0>(v7477) << 0x6))
  t243 = (0xe43d + (v7538 + v7540))
  t244 = concat(extract<63:8>(v7594), (((~(v7532) & ~(v7536)) == 1) ? 0x1 : 0x0))
  t245 = zext<?>(v7624)
  t246 = zext<?>(v7633)
  t247 = concat(extract<63:8>(v7634), ((v7647 == 1) ? 0x1 : 0x0))
  t248 = concat(0x0, ((((~(v7181) & ~(v7185)) == 1) ? 0x1 : 0x0) & ((v7647 == 1) ? 0x1 : 0x0)))
  t249 = concat(0x0, (((((~(v7181) & ~(v7185)) == 1) ? 0x1 : 0x0) & ((v7647 == 1) ? 0x1 : 0x0)) | (((~(v7532) & ~(v7536)) == 1) ? 0x1 : 0x0)))
  t250 = concat(0x0, ((((((~(v7181) & ~(v7185)) == 1) ? 0x1 : 0x0) & ((v7647 == 1) ? 0x1 : 0x0)) | (((~(v7532) & ~(v7536)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v7486) | (extract<7:0>(v7477) << 0x7)) & extract<7:0>(v7509))))
  t251 = concat(extract<63:8>(v7425), (extract<7:0>(v7425) + v7285))
  t252 = concat(extract<63:8>(v7425), ((extract<7:0>(v7425) + v7285) + (extract<7:0>(v7477) << 0x6)))
  t253 = concat(extract<63:8>(v7425), (((extract<7:0>(v7425) + v7285) + (extract<7:0>(v7477) << 0x6)) + (((((~(v7164) & ~(v7168)) == 1) ? 0x1 : 0x0) & ((v7312 == 1) ? 0x1 : 0x0)) | (((~(v7290) & ~(v7294)) == 1) ? 0x1 : 0x0))))
  t254 = (v7699 & v7697)
  t255 = zext<?>(v7708)
  t256 = concat(extract<63:16>(v7709), (zext<16>(((((((~(v7181) & ~(v7185)) == 1) ? 0x1 : 0x0) & ((v7647 == 1) ? 0x1 : 0x0)) | (((~(v7532) & ~(v7536)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v7486) | (extract<7:0>(v7477) << 0x7)) & extract<7:0>(v7509)))) * 0xb1))
  t257 = concat(extract<63:8>(v7425), ((((extract<7:0>(v7425) + v7285) + (extract<7:0>(v7477) << 0x6)) + (((((~(v7164) & ~(v7168)) == 1) ? 0x1 : 0x0) & ((v7312 == 1) ? 0x1 : 0x0)) | (((~(v7290) & ~(v7294)) == 1) ? 0x1 : 0x0))) + extract<7:0>((zext<16>(((((((~(v7181) & ~(v7185)) == 1) ? 0x1 : 0x0) & ((v7647 == 1) ? 0x1 : 0x0)) | (((~(v7532) & ~(v7536)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v7486) | (extract<7:0>(v7477) << 0x7)) & extract<7:0>(v7509)))) * 0xb1))))
  t258 = zext<?>(v7724)
  t259 = (v7725 << 0x38)
  t260 = (v7701 | v7727)
  t261 = (v7766 * v7734)
  t262 = (v7768 + v3125)
  t263 = (v7793 * v7734)
  t264 = (v7789 + v7795)
  t265 = (v7822 & 0xffffffffffffff00)
  t266 = (v7839 * v7831)
  t267 = (v7845 * v2792)
  t268 = (v7841 - v7851)
  t269 = (v7863 + v7851)
  t270 = (v7847 - v7867)
  t271 = (v7875 * v7883)
  t272 = (v7820 - v7867)
  t273 = (v7889 - v7885)
  t274 = (v7905 - v7867)
  t275 = (v7907 - v7885)
  t276 = (v7885 + v7867)
  t277 = (v7915 - v7935)
  t278 = (v7923 + v7935)
  t279 = (v7947 + v7955)
  t280 = (v7978 * v7980)
  t281 = (v7986 + v7980)
  t282 = (v7982 + v7986)
  t283 = (v7998 * v7734)
  t284 = (v7990 - v8071)
  t285 = (v8075 * v7883)
  t286 = (v7988 - v8071)
  t287 = (v8087 - v8083)
  t288 = (v8071 + v5894)
  t289 = (v8107 + v8083)
  t290 = (v8115 + v8103)
  t291 = (v8152 - v8144)
  t292 = (v8162 + v8154)
  t293 = (v8164 * v7883)
  t294 = (v8172 + v8144)
  t295 = (v8184 - v8176)
  t296 = (v8194 + v8186)
  t297 = (v8220 * v7883)
  t298 = (v8210 - v8228)
  t299 = (v8240 + v8232)
  t300 = (v8204 | v7883)
  t301 = -(v8016)
  t302 = (v8267 * v8254)
  t303 = (v8348 + v8016)
  t304 = -(v8350)
  t305 = (v8376 + v8360)
  t306 = (v8399 - v8176)
  t307 = (v8401 - v8206)
  t308 = (v8419 + v8417)
  t309 = (v8176 + v3045)
  t310 = (v8429 + v8206)
  t311 = (v8445 + v8437)
  t312 = (v8232 - v8250)
  t313 = (v8494 + v8486)
  t314 = (v8486 - v8504)
  t315 = (v8516 + v8508)
  t316 = (v8538 + v8228)
  t317 = (v8546 + v8250)
  t318 = (v8554 + v8504)
  t319 = (v8578 + v8570)
  t320 = (v8580 + v7542)
  t321 = (v8744 * v8742)
  t322 = (v8750 >> 0x20)
  t323 = (v8759 >> 0x3c)
  t324 = (v8752 >> (zext<64>(extract<7:0>(v8761)) & 0x3f))
  t325 = (v8768 ^ v8746)
  t326 = (v8775 * v8742)
  t327 = (v8782 ^ v8740)
  t328 = (v8793 * v8786)
  t329 = (v8799 ^ v8795)
  t330 = (v8786 * v8816)
  t331 = (v8822 ^ v8818)
  t332 = (v8841 * v8738)
  t333 = extract<127:64>((zext<?>(v8841) * zext<?>(v8738)))
  t334 = extract<63:0>(bvudiv(concat(v8844, v8843), zext<?>(v8630)))
  t335 = extract<63:0>(bvurem(concat(v8844, v8843), zext<?>(v8630)))
  t336 = extract<63:56>(v2059)
  t337 = extract<55:48>(v2059)
  t338 = extract<47:40>(v2059)
  t339 = extract<39:32>(v2059)
  t340 = extract<31:24>(v2059)
  t341 = extract<23:16>(v2059)
  t342 = extract<15:8>(v2059)
  t343 = extract<63:56>(v2050)
  t344 = extract<55:48>(v2050)
  t345 = extract<47:40>(v2050)
  t346 = extract<39:32>(v2050)
  t347 = extract<31:24>(v2050)
  t348 = extract<23:16>(v2050)
  t349 = extract<15:8>(v2050)
  t350 = extract<63:56>(v2056)
  t351 = extract<55:48>(v2056)
  t352 = extract<47:40>(v2056)
  t353 = extract<39:32>(v2056)
  t354 = extract<31:24>(v2056)
  t355 = extract<23:16>(v2056)
  t356 = extract<15:8>(v2056)
  t357 = extract<63:56>(v2048)
  t358 = extract<55:48>(v2048)
  t359 = extract<47:40>(v2048)
  t360 = extract<39:32>(v2048)
  t361 = extract<31:24>(v2048)
  t362 = extract<23:16>(v2048)
  t363 = extract<15:8>(v2048)
  t364 = extract<63:56>(v2049)
  t365 = extract<55:48>(v2049)
  t366 = extract<47:40>(v2049)
  t367 = extract<39:32>(v2049)
  t368 = extract<31:24>(v2049)
  t369 = extract<23:16>(v2049)
  t370 = extract<15:8>(v2049)
  t371 = extract<63:56>(v2055)
  t372 = extract<55:48>(v2055)
  t373 = extract<47:40>(v2055)
  t374 = extract<39:32>(v2055)
  t375 = extract<31:24>(v2055)
  t376 = extract<23:16>(v2055)
  t377 = extract<15:8>(v2055)
  t378 = extract<63:56>(v2054)
  t379 = extract<55:48>(v2054)
  t380 = extract<47:40>(v2054)
  t381 = extract<39:32>(v2054)
  t382 = extract<31:24>(v2054)
  t383 = extract<23:16>(v2054)
  t384 = extract<15:8>(v2054)
  t385 = extract<63:56>(v2051)
  t386 = extract<55:48>(v2051)
  t387 = extract<47:40>(v2051)
  t388 = extract<39:32>(v2051)
  t389 = extract<31:24>(v2051)
  t390 = extract<23:16>(v2051)
  t391 = extract<15:8>(v2051)
  t392 = extract<63:56>(v2247)
  t393 = extract<55:48>(v2247)
  t394 = extract<47:40>(v2247)
  t395 = extract<39:32>(v2247)
  t396 = extract<31:24>(v2247)
  t397 = extract<23:16>(v2247)
  t398 = extract<15:8>(v2247)
  t399 = extract<63:56>(v2058)
  t400 = extract<55:48>(v2058)
  t401 = extract<47:40>(v2058)
  t402 = extract<39:32>(v2058)
  t403 = extract<31:24>(v2058)
  t404 = extract<23:16>(v2058)
  t405 = extract<15:8>(v2058)
  t406 = extract<63:56>(v2053)
  t407 = extract<55:48>(v2053)
  t408 = extract<47:40>(v2053)
  t409 = extract<39:32>(v2053)
  t410 = extract<31:24>(v2053)
  t411 = extract<23:16>(v2053)
  t412 = extract<15:8>(v2053)
  t413 = extract<63:56>(v2057)
  t414 = extract<55:48>(v2057)
  t415 = extract<47:40>(v2057)
  t416 = extract<39:32>(v2057)
  t417 = extract<31:24>(v2057)
  t418 = extract<23:16>(v2057)
  t419 = extract<15:8>(v2057)
  t420 = extract<63:56>(v2792)
  t421 = extract<55:48>(v2792)
  t422 = extract<47:40>(v2792)
  t423 = extract<39:32>(v2792)
  t424 = extract<31:24>(v2792)
  t425 = extract<23:16>(v2792)
  t426 = extract<15:8>(v2792)
  t427 = extract<63:56>(v2844)
  t428 = extract<55:48>(v2844)
  t429 = extract<47:40>(v2844)
  t430 = extract<39:32>(v2844)
  t431 = extract<31:24>(v2844)
  t432 = extract<23:16>(v2844)
  t433 = extract<15:8>(v2844)
  t434 = -(zext<?>(v2873))
  t435 = extract<31:24>(v2875)
  t436 = extract<23:16>(v2875)
  t437 = extract<15:8>(v2875)
  t438 = extract<63:56>(v3018)
  t439 = extract<55:48>(v3018)
  t440 = extract<47:40>(v3018)
  t441 = extract<39:32>(v3018)
  t442 = extract<31:24>(v3018)
  t443 = extract<23:16>(v3018)
  t444 = extract<15:8>(v3018)
  t445 = extract<63:56>(v3058)
  t446 = extract<55:48>(v3058)
  t447 = extract<47:40>(v3058)
  t448 = extract<39:32>(v3058)
  t449 = extract<31:24>(v3058)
  t450 = extract<23:16>(v3058)
  t451 = extract<15:8>(v3058)
  t452 = extract<63:56>(v3071)
  t453 = extract<55:48>(v3071)
  t454 = extract<47:40>(v3071)
  t455 = extract<39:32>(v3071)
  t456 = extract<31:24>(v3071)
  t457 = extract<23:16>(v3071)
  t458 = extract<15:8>(v3071)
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
  t480 = extract<63:56>(v3125)
  t481 = extract<55:48>(v3125)
  t482 = extract<47:40>(v3125)
  t483 = extract<39:32>(v3125)
  t484 = extract<31:24>(v3125)
  t485 = extract<23:16>(v3125)
  t486 = extract<15:8>(v3125)
  t487 = extract<63:56>(v3151)
  t488 = extract<55:48>(v3151)
  t489 = extract<47:40>(v3151)
  t490 = extract<39:32>(v3151)
  t491 = extract<31:24>(v3151)
  t492 = extract<23:16>(v3151)
  t493 = extract<15:8>(v3151)
  t494 = extract<63:56>(v3166)
  t495 = extract<55:48>(v3166)
  t496 = extract<47:40>(v3166)
  t497 = extract<39:32>(v3166)
  t498 = extract<31:24>(v3166)
  t499 = extract<23:16>(v3166)
  t500 = extract<15:8>(v3166)
  t501 = extract<63:56>(v3194)
  t502 = extract<55:48>(v3194)
  t503 = extract<47:40>(v3194)
  t504 = extract<39:32>(v3194)
  t505 = extract<31:24>(v3194)
  t506 = extract<23:16>(v3194)
  t507 = extract<15:8>(v3194)
  t508 = extract<63:56>(v3429)
  t509 = extract<55:48>(v3429)
  t510 = extract<47:40>(v3429)
  t511 = extract<39:32>(v3429)
  t512 = extract<31:24>(v3429)
  t513 = extract<23:16>(v3429)
  t514 = extract<15:8>(v3429)
  t515 = extract<63:56>(v3727)
  t516 = extract<55:48>(v3727)
  t517 = extract<47:40>(v3727)
  t518 = extract<39:32>(v3727)
  t519 = extract<31:24>(v3727)
  t520 = extract<23:16>(v3727)
  t521 = extract<15:8>(v3727)
  t522 = extract<63:56>(v4035)
  t523 = extract<55:48>(v4035)
  t524 = extract<47:40>(v4035)
  t525 = extract<39:32>(v4035)
  t526 = extract<31:24>(v4035)
  t527 = extract<23:16>(v4035)
  t528 = extract<15:8>(v4035)
  t529 = extract<63:56>(v4050)
  t530 = extract<55:48>(v4050)
  t531 = extract<47:40>(v4050)
  t532 = extract<39:32>(v4050)
  t533 = extract<31:24>(v4050)
  t534 = extract<23:16>(v4050)
  t535 = extract<15:8>(v4050)
  t536 = extract<63:56>(v4565)
  t537 = extract<55:48>(v4565)
  t538 = extract<47:40>(v4565)
  t539 = extract<39:32>(v4565)
  t540 = extract<31:24>(v4565)
  t541 = extract<23:16>(v4565)
  t542 = extract<15:8>(v4565)
  t543 = (extract<31:0>(v4715) & 0x1)
  t544 = extract<63:56>(v4718)
  t545 = extract<55:48>(v4718)
  t546 = extract<47:40>(v4718)
  t547 = extract<39:32>(v4718)
  t548 = extract<31:24>(v4717)
  t549 = extract<23:16>(v4717)
  t550 = extract<15:8>(v4717)
  t551 = extract<63:56>(v5594)
  t552 = extract<55:48>(v5594)
  t553 = extract<47:40>(v5594)
  t554 = extract<39:32>(v5594)
  t555 = extract<31:24>(v5594)
  t556 = extract<23:16>(v5594)
  t557 = extract<15:8>(v5594)
  t558 = extract<31:0>(v5615)
  t559 = (v5617 & 0xfffffff)
  t560 = extract<31:0>((0x1 + v5615))
  t561 = (v5628 & 0xfffffff)
  t562 = extract<31:0>(v5641)
  t563 = (v5648 & 0xfffffff)
  t564 = (v5631 - v5620)
  t565 = (extract<31:0>(v5641) + zext<?>(v5661))
  t566 = (v5667 & 0xfffffff)
  t567 = (v5692 - v5651)
  t568 = (extract<7:0>(v5702) + zext<?>(v5711))
  t569 = zext<?>(v5729)
  t570 = extract<63:56>(v5863)
  t571 = extract<55:48>(v5863)
  t572 = extract<47:40>(v5863)
  t573 = extract<39:32>(v5863)
  t574 = extract<31:24>(v5863)
  t575 = extract<23:16>(v5863)
  t576 = extract<15:8>(v5863)
  t577 = extract<63:56>(v6047)
  t578 = extract<55:48>(v6047)
  t579 = extract<47:40>(v6047)
  t580 = extract<39:32>(v6047)
  t581 = extract<31:24>(v6047)
  t582 = extract<23:16>(v6047)
  t583 = extract<15:8>(v6047)
  t584 = extract<63:56>(v6276)
  t585 = extract<55:48>(v6276)
  t586 = extract<47:40>(v6276)
  t587 = extract<39:32>(v6276)
  t588 = extract<31:24>(v6276)
  t589 = extract<23:16>(v6276)
  t590 = extract<15:8>(v6276)
  t591 = extract<63:56>(v6391)
  t592 = extract<55:48>(v6391)
  t593 = extract<47:40>(v6391)
  t594 = extract<39:32>(v6391)
  t595 = extract<31:24>(v6391)
  t596 = extract<23:16>(v6391)
  t597 = extract<15:8>(v6391)
  t598 = extract<7:0>(v6414)
  t599 = sext<?>(v6416)
  t600 = extract<31:0>(v6414)
  t601 = (v6463 >> 0x7)
  t602 = (v6466 & 0x1)
  t603 = -(v6474)
  t604 = (v6417 & 0xfffffff)
  t605 = -(v6533)
  t606 = (v6569 + extract<31:0>(v6593))
  t607 = (v6612 & 0xfffffff)
  t608 = -(v6673)
  t609 = (extract<31:0>(v6593) - v6474)
  t610 = ((((((~(v6587) & ~(v6591)) == 1) ? 0x1 : 0x0) & ((v6735 == 1) ? 0x1 : 0x0)) | (((~(v6721) & ~(v6725)) == 1) ? 0x1 : 0x0)) + v2924)
  t611 = zext<?>(v6830)
  t612 = extract<63:56>(v6832)
  t613 = extract<55:48>(v6832)
  t614 = extract<47:40>(v6832)
  t615 = extract<39:32>(v6832)
  t616 = extract<31:24>(v6831)
  t617 = extract<23:16>(v6831)
  t618 = extract<15:8>(v6831)
  t619 = extract<63:56>(v6872)
  t620 = extract<55:48>(v6872)
  t621 = extract<47:40>(v6872)
  t622 = extract<39:32>(v6872)
  t623 = extract<31:24>(v6872)
  t624 = extract<23:16>(v6872)
  t625 = extract<15:8>(v6872)
  t626 = extract<63:56>(v6515)
  t627 = extract<55:48>(v6515)
  t628 = extract<47:40>(v6515)
  t629 = extract<39:32>(v6515)
  t630 = extract<31:24>(v6515)
  t631 = extract<23:16>(v6515)
  t632 = extract<15:8>(v6515)
  t633 = extract<63:56>(v6933)
  t634 = extract<55:48>(v6933)
  t635 = extract<47:40>(v6933)
  t636 = extract<39:32>(v6933)
  t637 = extract<31:24>(v6933)
  t638 = extract<23:16>(v6933)
  t639 = extract<15:8>(v6933)
  t640 = extract<63:56>(v6971)
  t641 = extract<55:48>(v6971)
  t642 = extract<47:40>(v6971)
  t643 = extract<39:32>(v6971)
  t644 = extract<31:24>(v6971)
  t645 = extract<23:16>(v6971)
  t646 = extract<15:8>(v6971)
  t647 = extract<31:0>(v6993)
  t648 = (v7001 & extract<31:0>(v7004))
  t649 = extract<31:0>((v7007 * 0x2))
  t650 = extract<31:0>((v6993 + v7004))
  t651 = (v7019 - v7016)
  t652 = extract<63:56>(v7037)
  t653 = extract<55:48>(v7037)
  t654 = extract<47:40>(v7037)
  t655 = extract<39:32>(v7037)
  t656 = extract<31:24>(v7037)
  t657 = extract<23:16>(v7037)
  t658 = extract<15:8>(v7037)
  t659 = (extract<31:0>(v7076) & extract<31:0>(v7064))
  t660 = (v7071 & 0xfffffff)
  t661 = (v7019 & 0xfffffff)
  t662 = (v7026 & 0xfffffff)
  t663 = extract<31:0>(v7126)
  t664 = (v7133 & 0xfffffff)
  t665 = (extract<31:0>(v7126) + extract<31:0>(v7119))
  t666 = (v7093 - v7101)
  t667 = (v7109 - v7101)
  t668 = (v7146 + extract<31:0>(v7170))
  t669 = (v7189 & 0xfffffff)
  t670 = (v7189 - v7083)
  t671 = (v7208 - extract<31:0>(v7187))
  t672 = (0xfffffff & v7217)
  t673 = extract<31:24>(v7226)
  t674 = extract<23:16>(v7226)
  t675 = extract<15:8>(v7226)
  t676 = extract<63:56>(v7248)
  t677 = extract<55:48>(v7248)
  t678 = extract<47:40>(v7248)
  t679 = extract<39:32>(v7248)
  t680 = extract<31:24>(v7248)
  t681 = extract<23:16>(v7248)
  t682 = extract<15:8>(v7248)
  t683 = extract<63:56>(v7270)
  t684 = extract<55:48>(v7270)
  t685 = extract<47:40>(v7270)
  t686 = extract<39:32>(v7270)
  t687 = extract<31:24>(v7270)
  t688 = extract<23:16>(v7270)
  t689 = extract<15:8>(v7270)
  t690 = (v7136 - v7200)
  t691 = (extract<31:0>(v7119) + extract<31:0>(v7170))
  t692 = (v7298 & 0xfffffff)
  t693 = (v6830 >> 0x6)
  t694 = zext<?>(v7325)
  t695 = (extract<31:0>(v7329) * v7326)
  t696 = (extract<31:0>(v7338) * extract<31:0>(v6872))
  t697 = (v7345 + v7331)
  t698 = (extract<31:0>(v6899) * extract<31:0>(v6913))
  t699 = (v7359 + v7350)
  t700 = (extract<31:0>(v7373) + v7364)
  t701 = (extract<31:0>(v7391) + v7380)
  t702 = (v6933 - v7439)
  t703 = (extract<31:0>(v7449) + v7398)
  t704 = (v7439 - v7055)
  t705 = (extract<31:0>(v7475) + v7451)
  t706 = (v7226 - v7200)
  t707 = extract<63:56>(v7542)
  t708 = extract<55:48>(v7542)
  t709 = extract<47:40>(v7542)
  t710 = extract<39:32>(v7542)
  t711 = extract<31:24>(v7542)
  t712 = extract<23:16>(v7542)
  t713 = extract<15:8>(v7542)
  t714 = extract<63:56>(v7568)
  t715 = extract<55:48>(v7568)
  t716 = extract<47:40>(v7568)
  t717 = extract<39:32>(v7568)
  t718 = extract<31:24>(v7568)
  t719 = extract<23:16>(v7568)
  t720 = extract<15:8>(v7568)
  t721 = extract<63:56>(v7581)
  t722 = extract<55:48>(v7581)
  t723 = extract<47:40>(v7581)
  t724 = extract<39:32>(v7581)
  t725 = extract<31:24>(v7581)
  t726 = extract<23:16>(v7581)
  t727 = extract<15:8>(v7581)
  t728 = extract<63:56>(v7594)
  t729 = extract<55:48>(v7594)
  t730 = extract<47:40>(v7594)
  t731 = extract<39:32>(v7594)
  t732 = extract<31:24>(v7594)
  t733 = extract<23:16>(v7594)
  t734 = extract<15:8>(v7594)
  t735 = extract<63:56>(v7609)
  t736 = extract<55:48>(v7609)
  t737 = extract<47:40>(v7609)
  t738 = extract<39:32>(v7609)
  t739 = extract<31:24>(v7609)
  t740 = extract<23:16>(v7609)
  t741 = extract<15:8>(v7609)
  t742 = (v7083 + extract<31:0>(v7187))
  t743 = -(v7624)
  t744 = (v7633 & 0xfffffff)
  t745 = extract<31:0>(v7665)
  t746 = ((((extract<7:0>(v7425) + v7285) + (extract<7:0>(v7477) << 0x6)) + (((((~(v7164) & ~(v7168)) == 1) ? 0x1 : 0x0) & ((v7312 == 1) ? 0x1 : 0x0)) | (((~(v7290) & ~(v7294)) == 1) ? 0x1 : 0x0))) + extract<7:0>((zext<16>(((((((~(v7181) & ~(v7185)) == 1) ? 0x1 : 0x0) & ((v7647 == 1) ? 0x1 : 0x0)) | (((~(v7532) & ~(v7536)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v7486) | (extract<7:0>(v7477) << 0x7)) & extract<7:0>(v7509)))) * 0xb1)))
  t747 = zext<?>(v7723)
  t748 = extract<63:56>(v7799)
  t749 = extract<55:48>(v7799)
  t750 = extract<47:40>(v7799)
  t751 = extract<39:32>(v7799)
  t752 = extract<31:24>(v7799)
  t753 = extract<23:16>(v7799)
  t754 = extract<15:8>(v7799)
  t755 = extract<63:56>(v7959)
  t756 = extract<55:48>(v7959)
  t757 = extract<47:40>(v7959)
  t758 = extract<39:32>(v7959)
  t759 = extract<31:24>(v7959)
  t760 = extract<23:16>(v7959)
  t761 = extract<15:8>(v7959)
  t762 = extract<63:56>(v8123)
  t763 = extract<55:48>(v8123)
  t764 = extract<47:40>(v8123)
  t765 = extract<39:32>(v8123)
  t766 = extract<31:24>(v8123)
  t767 = extract<23:16>(v8123)
  t768 = extract<15:8>(v8123)
  t769 = extract<63:56>(v8380)
  t770 = extract<55:48>(v8380)
  t771 = extract<47:40>(v8380)
  t772 = extract<39:32>(v8380)
  t773 = extract<31:24>(v8380)
  t774 = extract<23:16>(v8380)
  t775 = extract<15:8>(v8380)
  t776 = extract<63:56>(v8461)
  t777 = extract<55:48>(v8461)
  t778 = extract<47:40>(v8461)
  t779 = extract<39:32>(v8461)
  t780 = extract<31:24>(v8461)
  t781 = extract<23:16>(v8461)
  t782 = extract<15:8>(v8461)
  t783 = extract<63:56>(v8666)
  t784 = extract<55:48>(v8666)
  t785 = extract<47:40>(v8666)
  t786 = extract<39:32>(v8666)
  t787 = extract<31:24>(v8666)
  t788 = extract<23:16>(v8666)
  t789 = extract<15:8>(v8666)
  t790 = extract<63:56>(v8624)
  t791 = extract<55:48>(v8624)
  t792 = extract<47:40>(v8624)
  t793 = extract<39:32>(v8624)
  t794 = extract<31:24>(v8624)
  t795 = extract<23:16>(v8624)
  t796 = extract<15:8>(v8624)
  t797 = extract<63:56>(v8658)
  t798 = extract<55:48>(v8658)
  t799 = extract<47:40>(v8658)
  t800 = extract<39:32>(v8658)
  t801 = extract<31:24>(v8658)
  t802 = extract<23:16>(v8658)
  t803 = extract<15:8>(v8658)
  t804 = (v8652 & v8801)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f0a037: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18107e395: mov rbp, rsp
    rbp = v2770;

    // 0x18107e39f: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x18107e3df: imul rax, rdx
    rax = t1;

    // 0x18107e3f4: sbb edx, edx
    rdx = t2;

    // 0x18107e400: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x18107e40c: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x18107e414: sbb cl, 0
    rcx = t3;

    // 0x18107e441: mov rax, rdx
    rax = v2893;

    // 0x18107e45e: mov r14, rcx
    r14 = v2997;

    // 0x18107e468: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x18107e47e: sub rax, rdx
    rax = t4;

    // 0x18107e481: imul rax, rbx
    rax = v3033;

    // 0x18107e485: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x18107e490: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x18107e49c: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x18107e4a5: mov r10, qword ptr [r12 + 0x50]
    r10 = v2234;

    // 0x18107e4aa: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x18107e4b3: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18107e4bf: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v2055;

    // 0x18107e4cb: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x18107e4e6: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x18107e4f2: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x18107e4fa: mov r13, qword ptr [r12 + 0x178]
    r13 = v2057;

    // 0x18107e506: mov r15, qword ptr [r12 + 0x138]
    r15 = v2053;

    // 0x18107e523: add r15, r14
    r15 = t5;

    // 0x18107e53c: add rsi, rax
    rsi = v3243;

    // 0x18107e55c: imul rsi, rbx
    rsi = v3251;

    // 0x18107e585: mov rax, rdi
    rax = v3112;

    // 0x18107e588: sub rax, rdx
    rax = t6;

    // 0x18107e58b: imul rax, rbx
    rax = v3333;

    // 0x18107e5a0: mov rcx, r10
    rcx = v3084;

    // 0x18107e5b6: imul rdi, rbx
    rdi = v3385;

    // 0x18107e5c4: mov rax, r8
    rax = v2906;

    // 0x18107e5d8: add r8, r9
    r8 = t7;

    // 0x18107e5db: add r8, rcx
    r8 = t8;

    // 0x18107e5eb: mov r14, rax
    r14 = v3399;

    // 0x18107e622: mov rdi, rdx
    rdi = v3031;

    // 0x18107e63f: imul r8, rsi
    r8 = v3550;

    // 0x18107e669: imul r9, rbx
    r9 = v3589;

    // 0x18107e681: sub rdi, r11
    rdi = v3627;

    // 0x18107e691: imul r8, rbx
    r8 = v3655;

    // 0x18107e695: add r8, r11
    r8 = v3663;

    // 0x18107e6b0: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3071;

    // 0x18107e6b4: imul rcx, rsi
    rcx = t9;

    // 0x18107e6b8: add rcx, rdx
    rcx = t10;

    // 0x18107e6bb: mov r8, rax
    r8 = v3465;

    // 0x18107e6be: or r8, rbx
    r8 = v2944;

    // 0x18107e6c1: imul r8, rcx
    r8 = v3696;

    // 0x18107e6c5: sub r13, rdx
    r13 = t11;

    // 0x18107e6c8: mov rax, rbx
    rax = v2944;

    // 0x18107e6cb: imul rax, r13
    rax = v3717;

    // 0x18107e6e0: add r9, r13
    r9 = t12;

    // 0x18107e6ed: mov rax, r11
    rax = v3164;

    // 0x18107e6f0: mov r14, r11
    r14 = v3164;

    // 0x18107e6f3: xor r14, r10
    r14 = v3759;

    // 0x18107e6fa: mov rcx, r14
    rcx = v3772;

    // 0x18107e701: mov r11, r14
    r11 = v3772;

    // 0x18107e708: shr r11, cl
    r11 = v3787;

    // 0x18107e715: add rcx, r9
    rcx = t13;

    // 0x18107e718: mov rdx, rcx
    rdx = v3803;

    // 0x18107e72c: mov r10, rax
    r10 = v3761;

    // 0x18107e72f: xor r10, r9
    r10 = v3824;

    // 0x18107e736: mov rcx, r10
    rcx = v3835;

    // 0x18107e73d: mov r14, r10
    r14 = v3835;

    // 0x18107e74a: mov r13, r14
    r13 = v3864;

    // 0x18107e757: mov r15, rax
    r15 = v3761;

    // 0x18107e75a: xor r15, r14
    r15 = v3873;

    // 0x18107e761: mov rcx, r15
    rcx = v3884;

    // 0x18107e768: mov r10, r15
    r10 = v3884;

    // 0x18107e78a: mov r14, rax
    r14 = v3761;

    // 0x18107e794: xor r14, r9
    r14 = v3935;

    // 0x18107e79b: mov rcx, r14
    rcx = v3957;

    // 0x18107e7a2: mov r15, r14
    r15 = v3957;

    // 0x18107e7e1: imul rdi, rsi
    rdi = t14;

    // 0x18107e7e9: imul rdx, rbx
    rdx = v3811;

    // 0x18107e81c: mov r12, rax
    r12 = v3761;

    // 0x18107e81f: xor r12, r15
    r12 = v4109;

    // 0x18107e826: mov rcx, r12
    rcx = v4120;

    // 0x18107e82d: mov r13, r12
    r13 = v4120;

    // 0x18107e86b: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3125;

    // 0x18107e872: mov r15, rdx
    r15 = v4201;

    // 0x18107e875: xor r15, r11
    r15 = t15;

    // 0x18107e878: imul r15, r11
    r15 = t16;

    // 0x18107e87c: mov rcx, r15
    rcx = v4212;

    // 0x18107e87f: shr rcx, 0x3c
    rcx = t17;

    // 0x18107e883: mov r14, r15
    r14 = v4212;

    // 0x18107e886: shr r14, 0x20
    r14 = t18;

    // 0x18107e88a: shr r14, cl
    r14 = t19;

    // 0x18107e897: mov rax, rdx
    rax = v4201;

    // 0x18107e89a: xor rax, r12
    rax = t20;

    // 0x18107e89d: imul rax, r12
    rax = t21;

    // 0x18107e8a1: mov rcx, rax
    rcx = v4252;

    // 0x18107e8a4: shr rcx, 0x3c
    rcx = t22;

    // 0x18107e8a8: mov r13, rax
    r13 = v4252;

    // 0x18107e8ab: shr r13, 0x20
    r13 = t23;

    // 0x18107e8af: shr r13, cl
    r13 = t24;

    // 0x18107e8b2: xor r14, r15
    r14 = t25;

    // 0x18107e8b5: imul r14, r11
    r14 = t26;

    // 0x18107e8b9: xor r13, rax
    r13 = t27;

    // 0x18107e8bc: imul r13, r12
    r13 = t28;

    // 0x18107e8c0: xor r13, r14
    r13 = t29;

    // 0x18107e8cd: xor r11, r13
    r11 = t30;

    // 0x18107e8da: mov r15, rdx
    r15 = v4201;

    // 0x18107e8dd: xor r15, rax
    r15 = t31;

    // 0x18107e8e0: imul r15, rax
    r15 = t32;

    // 0x18107e8e4: mov rcx, r15
    rcx = v4330;

    // 0x18107e8e7: shr rcx, 0x3c
    rcx = t33;

    // 0x18107e8eb: mov r12, r15
    r12 = v4330;

    // 0x18107e8ee: shr r12, 0x20
    r12 = t34;

    // 0x18107e8f2: shr r12, cl
    r12 = t35;

    // 0x18107e8f5: xor r12, r15
    r12 = t36;

    // 0x18107e8f8: imul r12, rax
    r12 = t37;

    // 0x18107e8fc: xor r12, r14
    r12 = t38;

    // 0x18107e909: xor r15, r12
    r15 = t39;

    // 0x18107e916: mov r12, rdx
    r12 = v4201;

    // 0x18107e919: xor r12, rax
    r12 = t40;

    // 0x18107e91c: imul r12, rax
    r12 = t41;

    // 0x18107e920: mov rcx, r12
    rcx = v4397;

    // 0x18107e923: shr rcx, 0x3c
    rcx = t42;

    // 0x18107e927: mov r13, r12
    r13 = v4397;

    // 0x18107e92a: shr r13, 0x20
    r13 = t43;

    // 0x18107e92e: shr r13, cl
    r13 = t44;

    // 0x18107e931: or r15, r11
    r15 = t45;

    // 0x18107e934: xor r13, r12
    r13 = t46;

    // 0x18107e937: imul r13, rax
    r13 = t47;

    // 0x18107e93b: xor r13, r14
    r13 = t48;

    // 0x18107e948: xor rax, r13
    rax = t49;

    // 0x18107e94f: mov rcx, qword ptr [rbp - 8]
    rcx = v3446;

    // 0x18107e953: mov r10, qword ptr [rbp - 0x20]
    r10 = v3495;

    // 0x18107e96b: sub r11, r9
    r11 = v4486;

    // 0x18107e96e: imul r11, rcx
    r11 = v4488;

    // 0x18107e974: or rax, r15
    rax = t50;

    // 0x18107e977: sete sil
    rsi = t51;

    // 0x18107e985: xor rdx, rax
    rdx = t52;

    // 0x18107e988: imul rdx, rax
    rdx = t53;

    // 0x18107e98c: mov rcx, rdx
    rcx = v4525;

    // 0x18107e98f: shr rcx, 0x3c
    rcx = t54;

    // 0x18107e993: mov r12, rdx
    r12 = v4525;

    // 0x18107e996: shr r12, 0x20
    r12 = t55;

    // 0x18107e99a: shr r12, cl
    r12 = t56;

    // 0x18107e99d: xor r12, rdx
    r12 = t57;

    // 0x18107e9a0: imul r12, rax
    r12 = t58;

    // 0x18107e9a4: xor r12, r14
    r12 = t59;

    // 0x18107e9ae: add r11, r9
    r11 = v4496;

    // 0x18107e9b1: mov rax, r12
    rax = v4565;

    // 0x18107e9b4: sub rax, r11
    rax = t60;

    // 0x18107e9c1: add r9, rax
    r9 = t61;

    // 0x18107e9d3: mov r12, rdi
    r12 = v4611;

    // 0x18107e9d6: xor r12, r15
    r12 = v4613;

    // 0x18107e9dd: mov rcx, r12
    rcx = v4624;

    // 0x18107e9e4: mov r14, r12
    r14 = v4624;

    // 0x18107e9f8: mov r13, rdi
    r13 = v4611;

    // 0x18107e9fb: xor r13, rax
    r13 = v4653;

    // 0x18107ea02: mov rcx, r13
    rcx = v4664;

    // 0x18107ea09: mov r8, r13
    r8 = v4664;

    // 0x18107ea21: mov rax, rsi
    rax = v4514;

    // 0x18107ea24: and eax, r10d
    rax = t62;

    // 0x18107ea2e: imul r9, rax
    r9 = t63;

    // 0x18107ea58: mov r14, rdi
    r14 = v4611;

    // 0x18107ea5b: xor r14, rax
    r14 = v4776;

    // 0x18107ea62: mov rcx, r14
    rcx = v4787;

    // 0x18107ea69: mov r12, r14
    r12 = v4787;

    // 0x18107ea96: or rax, r15
    rax = v4756;

    // 0x18107eaa6: mov r15, rdi
    r15 = v4611;

    // 0x18107eab0: xor r15, r14
    r15 = v4872;

    // 0x18107eab7: mov rcx, r15
    rcx = v4894;

    // 0x18107eabe: mov r12, r15
    r12 = v4894;

    // 0x18107eaf3: mov rdx, rcx
    rdx = v4985;

    // 0x18107eb04: xor rdi, rsi
    rdi = v4991;

    // 0x18107eb0b: mov rcx, rdi
    rcx = v5000;

    // 0x18107eb12: mov r15, rdi
    r15 = v5000;

    // 0x18107eb1e: mov r10, rdx
    r10 = v5029;

    // 0x18107eb36: add r9, r11
    r9 = t64;

    // 0x18107eb40: mov rax, qword ptr [rbp - 0x80]
    rax = v3727;

    // 0x18107eb44: mov rdx, qword ptr [rax + r13]
    rdx = v3312;

    // 0x18107eb48: mov r8, r15
    r8 = v5060;

    // 0x18107eb4b: sub r8, r9
    r8 = t65;

    // 0x18107eb58: mov r11, rdx
    r11 = v5090;

    // 0x18107eb62: mov rcx, r11
    rcx = v5113;

    // 0x18107eb69: mov rsi, r11
    rsi = v5113;

    // 0x18107eb7d: add rdi, r8
    rdi = t66;

    // 0x18107eb91: mov r8, rdx
    r8 = v5090;

    // 0x18107eb9b: mov rcx, r8
    rcx = v5174;

    // 0x18107eba2: mov r11, r8
    r11 = v5174;

    // 0x18107ebc0: mov r8, rdx
    r8 = v5090;

    // 0x18107ebc3: mov r15, rdx
    r15 = v5090;

    // 0x18107ebcd: mov rcx, r8
    rcx = v5234;

    // 0x18107ebd4: mov r14, r8
    r14 = v5234;

    // 0x18107ebdb: shr r14, cl
    r14 = v5249;

    // 0x18107ec02: imul rdi, r10
    rdi = v5144;

    // 0x18107ec06: mov rdx, qword ptr [rbp - 8]
    rdx = v3446;

    // 0x18107ec10: lea r10, [r9 + rdi]
    r10 = t67;

    // 0x18107ec1e: sub r8, r10
    r8 = t68;

    // 0x18107ec25: imul r8, r12
    r8 = v5318;

    // 0x18107ec41: mov r14, r15
    r14 = v5225;

    // 0x18107ec44: mov rax, r15
    rax = v5225;

    // 0x18107ec55: mov rcx, r14
    rcx = v5376;

    // 0x18107ec5c: mov r15, r14
    r15 = v5376;

    // 0x18107ec85: mov rbx, rcx
    rbx = v5447;

    // 0x18107ec99: mov rcx, rax
    rcx = v5460;

    // 0x18107eca0: mov r14, rax
    r14 = v5460;

    // 0x18107ecbe: mov rax, r14
    rax = v5509;

    // 0x18107ecc1: sub rax, r9
    rax = t69;

    // 0x18107ecc4: sub rax, rdi
    rax = t70;

    // 0x18107ecc7: sub rax, r8
    rax = t71;

    // 0x18107ecd4: add rcx, rax
    rcx = t72;

    // 0x18107ecd7: add r10, qword ptr [rbp - 0xd8]
    r10 = t73;

    // 0x18107ecde: add r10, r8
    r10 = t74;

    // 0x18107ecec: add r10, rcx
    r10 = v5571;

    // 0x18107ecfb: mov r8, qword ptr [rbp - 0x30]
    r8 = v4035;

    // 0x18107ecff: mov eax, r8d
    rax = t75;

    // 0x18107ed02: and eax, edi
    rax = t76;

    // 0x18107ed04: lea edx, [r8 + 1]
    rdx = t77;

    // 0x18107ed08: and edx, edi
    rdx = t78;

    // 0x18107ed0a: mov rcx, r8
    rcx = v5615;

    // 0x18107ed0d: shr rcx, 0x1c
    rcx = t79;

    // 0x18107ed11: mov esi, ecx
    rsi = t80;

    // 0x18107ed13: and esi, edi
    rsi = t81;

    // 0x18107ed17: adc ecx, 0
    rcx = t82;

    // 0x18107ed1a: mov eax, ecx
    rax = t82;

    // 0x18107ed1c: shl rcx, 0x1c
    rcx = t83;

    // 0x18107ed20: or rcx, rdx
    rcx = t84;

    // 0x18107ed23: and eax, edi
    rax = t85;

    // 0x18107ed25: mov rdx, r8
    rdx = v5615;

    // 0x18107ed28: shr rdx, 0x38
    rdx = t86;

    // 0x18107ed2e: adc dl, 0
    rdx = t87;

    // 0x18107ed31: mov rax, qword ptr [rbp - 0x38]
    rax = v4050;

    // 0x18107ed39: movzx eax, dl
    rax = t88;

    // 0x18107ed3c: shl rax, 0x38
    rax = t89;

    // 0x18107ed4a: and rcx, rdx
    rcx = t90;

    // 0x18107ed4d: or rcx, rax
    rcx = t91;

    // 0x18107ed5a: imul rax, rcx
    rax = t92;

    // 0x18107ed5e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3138;

    // 0x18107ed62: sub rax, rcx
    rax = t93;

    // 0x18107ed65: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4468;

    // 0x18107ed6c: imul rax, r11
    rax = v5764;

    // 0x18107ed70: add rax, rcx
    rax = t94;

    // 0x18107ed7d: imul rcx, qword ptr [rbp - 0x18]
    rcx = t95;

    // 0x18107ed82: sub rcx, rax
    rcx = t96;

    // 0x18107ed85: mov r13, qword ptr [rbp - 0xb0]
    r13 = v4718;

    // 0x18107ed8c: imul rcx, r13
    rcx = t97;

    // 0x18107ed90: add rcx, rax
    rcx = t98;

    // 0x18107ed93: sub r8, rcx
    r8 = t99;

    // 0x18107ed96: mov r10, qword ptr [rbp - 0x20]
    r10 = v5029;

    // 0x18107ed9a: imul r8, r10
    r8 = v5814;

    // 0x18107ed9e: sub rdi, rcx
    rdi = t100;

    // 0x18107eda1: add rcx, r8
    rcx = t101;

    // 0x18107eda4: sub rdi, r8
    rdi = t102;

    // 0x18107eda7: or rbx, r12
    rbx = v5326;

    // 0x18107edaa: imul rdi, rbx
    rdi = v5844;

    // 0x18107edae: add rdi, rcx
    rdi = t103;

    // 0x18107edbf: mov r9, qword ptr [rbp - 0x10]
    r9 = v2893;

    // 0x18107edca: mov r8, rax
    r8 = v5894;

    // 0x18107eddb: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3086;

    // 0x18107eddf: imul rax, rdi
    rax = t104;

    // 0x18107eded: imul rcx, rdi
    rcx = t105;

    // 0x18107edf1: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2997;

    // 0x18107edf8: add rdi, rdx
    rdi = t106;

    // 0x18107edfb: imul rdi, r11
    rdi = v5931;

    // 0x18107edff: add rax, rdx
    rax = t107;

    // 0x18107ee02: sub rax, rdi
    rax = t108;

    // 0x18107ee05: imul rax, r13
    rax = t109;

    // 0x18107ee09: add rcx, rdx
    rcx = t110;

    // 0x18107ee0c: sub rcx, rdi
    rcx = t111;

    // 0x18107ee0f: sub rcx, rax
    rcx = t112;

    // 0x18107ee12: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3194;

    // 0x18107ee16: sub rdx, rdi
    rdx = t113;

    // 0x18107ee19: sub rdx, rax
    rdx = t114;

    // 0x18107ee1c: add rdi, r8
    rdi = t115;

    // 0x18107ee1f: add rdi, rax
    rdi = t116;

    // 0x18107ee22: mov r12, r10
    r12 = v5822;

    // 0x18107ee25: imul rcx, r10
    rcx = v5979;

    // 0x18107ee29: sub rdx, rcx
    rdx = t117;

    // 0x18107ee2c: add rdi, rcx
    rdi = t118;

    // 0x18107ee2f: imul rdx, rbx
    rdx = v6027;

    // 0x18107ee33: add rdi, rdx
    rdi = t119;

    // 0x18107ee3a: mov r8, qword ptr [rbp - 0x48]
    r8 = v3401;

    // 0x18107ee3e: add r8, qword ptr [rbp - 0x50]
    r8 = t120;

    // 0x18107ee4c: mov r10, qword ptr [rbp - 8]
    r10 = v3446;

    // 0x18107ee53: mov rax, qword ptr [rbp - 0x88]
    rax = v2968;

    // 0x18107ee6a: add r8, rax
    r8 = t121;

    // 0x18107ee77: mov rax, qword ptr [rbp - 0x78]
    rax = v3099;

    // 0x18107ee7b: imul rsi, rax
    rsi = t122;

    // 0x18107ee89: imul rdi, rax
    rdi = t123;

    // 0x18107ee8d: lea r14, [rcx + rax]
    r14 = t124;

    // 0x18107ee91: imul r14, r11
    r14 = v6129;

    // 0x18107ee95: add rsi, rcx
    rsi = t125;

    // 0x18107ee98: sub rsi, r14
    rsi = t126;

    // 0x18107ee9b: imul rsi, r13
    rsi = t127;

    // 0x18107ee9f: add rdi, rcx
    rdi = t128;

    // 0x18107eea2: sub rdi, r14
    rdi = t129;

    // 0x18107eea5: sub rdi, rsi
    rdi = t130;

    // 0x18107eea8: imul rdi, r12
    rdi = v6171;

    // 0x18107eeac: mov rax, r8
    rax = v6107;

    // 0x18107eeaf: sub rax, r14
    rax = t131;

    // 0x18107eeb2: sub rax, rsi
    rax = t132;

    // 0x18107eeb5: sub rax, rdi
    rax = t133;

    // 0x18107eec2: add r8, rax
    r8 = t134;

    // 0x18107eed5: add r14, rax
    r14 = t135;

    // 0x18107eed8: add r14, rsi
    r14 = t136;

    // 0x18107eedb: add r14, rdi
    r14 = t137;

    // 0x18107eee2: imul r8, rbx
    r8 = v6211;

    // 0x18107eee6: add r14, r8
    r14 = t138;

    // 0x18107eef7: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3112;

    // 0x18107eefb: imul rdx, rsi
    rdx = t139;

    // 0x18107eeff: add rsi, rcx
    rsi = t140;

    // 0x18107ef02: add rdx, rcx
    rdx = t141;

    // 0x18107ef05: imul r11, rsi
    r11 = v6303;

    // 0x18107ef09: sub rdx, r11
    rdx = t142;

    // 0x18107ef0c: sub rsi, r11
    rsi = t143;

    // 0x18107ef0f: add r11, rax
    r11 = t144;

    // 0x18107ef12: imul rdx, r13
    rdx = t145;

    // 0x18107ef16: sub rsi, rdx
    rsi = t146;

    // 0x18107ef19: add r11, rdx
    r11 = t147;

    // 0x18107ef1c: mov rax, rbx
    rax = v5852;

    // 0x18107ef1f: or rax, r12
    rax = v6367;

    // 0x18107ef29: imul rsi, rax
    rsi = v6351;

    // 0x18107ef2d: add r11, rsi
    r11 = t148;

    // 0x18107ef39: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2844;

    // 0x18107ef40: movsx ecx, sil
    rcx = t149;

    // 0x18107ef44: mov r13, qword ptr [rbp - 0x90]
    r13 = v2827;

    // 0x18107ef4b: lea r9d, [rcx + r13]
    r9 = t149;

    // 0x18107ef5f: mov r15d, r9d
    r15 = t149;

    // 0x18107ef62: sub r9d, eax
    r9 = t149;

    // 0x18107ef65: mov ebx, esi
    rbx = t150;

    // 0x18107ef67: shr ebx, 7
    rbx = t151;

    // 0x18107ef6a: and ebx, 1
    rbx = t152;

    // 0x18107ef6d: mov eax, ebx
    rax = t152;

    // 0x18107ef6f: neg eax
    rax = t153;

    // 0x18107ef71: mov r8, r13
    r8 = v6420;

    // 0x18107ef80: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3018;

    // 0x18107ef87: mov rdx, r12
    rdx = v6511;

    // 0x18107ef8a: and rdx, rax
    rdx = t154;

    // 0x18107ef97: and r15d, edi
    r15 = t155;

    // 0x18107ef9a: and r9d, edi
    r9 = t156;

    // 0x18107ef9d: mov rcx, r13
    rcx = v6420;

    // 0x18107efaf: sub ecx, ebx
    rcx = t157;

    // 0x18107efb6: seta dil
    rdi = t158;

    // 0x18107efc2: add ecx, edi
    rcx = t159;

    // 0x18107efc4: mov r10d, ecx
    r10 = t159;

    // 0x18107efc7: sub ecx, r8d
    rcx = t159;

    // 0x18107efca: sub ecx, eax
    rcx = t159;

    // 0x18107efcc: mov r11d, ecx
    r11 = t159;

    // 0x18107efcf: shl rcx, 0x1c
    rcx = t160;

    // 0x18107efd3: or rcx, r9
    rcx = t161;

    // 0x18107efd6: mov r9, r13
    r9 = v6420;

    // 0x18107efe4: mov r15, r9
    r15 = v6664;

    // 0x18107efe7: and r10d, esi
    r10 = t162;

    // 0x18107efea: and r11d, esi
    r11 = t163;

    // 0x18107efed: mov r9, qword ptr [rbp - 8]
    r9 = v3446;

    // 0x18107eff9: mov rsi, r9
    rsi = v6698;

    // 0x18107f003: seta r9b
    r9 = t164;

    // 0x18107f009: sete bl
    rbx = t165;

    // 0x18107f00c: and dil, bl
    rdi = t166;

    // 0x18107f00f: or dil, r9b
    rdi = t167;

    // 0x18107f015: seta bl
    rbx = t168;

    // 0x18107f031: add dil, byte ptr [rbp - 0xa0]
    rdi = t169;

    // 0x18107f03b: add dil, al
    rdi = t169;

    // 0x18107f03e: movzx eax, dil
    rax = t170;

    // 0x18107f049: shl rax, 0x38
    rax = t171;

    // 0x18107f057: and rcx, rdi
    rcx = t172;

    // 0x18107f05a: or rcx, rax
    rcx = t173;

    // 0x18107f05d: mov r14, rcx
    r14 = v6861;

    // 0x18107f065: and r14, rax
    r14 = t174;

    // 0x18107f06c: mov r15, r12
    r15 = v6511;

    // 0x18107f06f: shr r15, 0x1f
    r15 = t175;

    // 0x18107f073: and r15, rax
    r15 = t176;

    // 0x18107f076: shr rcx, 0x1f
    rcx = t177;

    // 0x18107f07a: and rcx, rax
    rcx = t178;

    // 0x18107f07d: mov rsi, r14
    rsi = v6872;

    // 0x18107f084: imul rsi, rdx
    rsi = t179;

    // 0x18107f08f: imul r14, r15
    r14 = t180;

    // 0x18107f093: mov rax, r14
    rax = v6948;

    // 0x18107f096: shl rax, 0x1f
    rax = t181;

    // 0x18107f09a: add rax, rsi
    rax = t182;

    // 0x18107f09d: mov rsi, rcx
    rsi = v6913;

    // 0x18107f0a0: imul rsi, rdx
    rsi = t183;

    // 0x18107f0ab: shl rsi, 0x1f
    rsi = t184;

    // 0x18107f0af: add rsi, rax
    rsi = t185;

    // 0x18107f0b2: mov edi, esi
    rdi = t186;

    // 0x18107f0b4: mov r8, qword ptr [rbp - 0x28]
    r8 = v3166;

    // 0x18107f0b8: and edi, r8d
    rdi = t187;

    // 0x18107f0bb: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6433;

    // 0x18107f0bf: lea edx, [rdx + rdi*2]
    rdx = t188;

    // 0x18107f0c2: lea r11d, [rsi + r8]
    r11 = t189;

    // 0x18107f0c6: mov r9, r8
    r9 = v7004;

    // 0x18107f0c9: mov ebx, r11d
    rbx = t189;

    // 0x18107f0cc: sub r11d, edx
    r11 = t190;

    // 0x18107f0d9: and rax, r13
    rax = t191;

    // 0x18107f0e0: and r13, rsi
    r13 = t192;

    // 0x18107f0e3: mov rax, r8
    rax = v7004;

    // 0x18107f0e6: shr rax, 0x1b
    rax = t193;

    // 0x18107f0ea: mov edi, esi
    rdi = t194;

    // 0x18107f0ec: mov r12, rsi
    r12 = v6993;

    // 0x18107f0ef: shr rsi, 0x1b
    rsi = t195;

    // 0x18107f0f3: and esi, eax
    rsi = t196;

    // 0x18107f0fb: and edi, r8d
    rdi = t197;

    // 0x18107f0fe: and ebx, r8d
    rbx = t198;

    // 0x18107f101: and r11d, r8d
    r11 = t199;

    // 0x18107f104: mov rax, r9
    rax = v7022;

    // 0x18107f107: shr rax, 0x1c
    rax = t200;

    // 0x18107f10b: shr r12, 0x1c
    r12 = t201;

    // 0x18107f10f: mov r9d, r12d
    r9 = t202;

    // 0x18107f112: and r9d, r8d
    r9 = t203;

    // 0x18107f11a: add r12d, eax
    r12 = t204;

    // 0x18107f122: seta r10b
    r10 = t205;

    // 0x18107f12c: seta r8b
    r8 = t206;

    // 0x18107f130: add r12d, r10d
    r12 = t207;

    // 0x18107f133: mov ebx, r12d
    rbx = t207;

    // 0x18107f136: and ebx, edx
    rbx = t208;

    // 0x18107f138: sub r12d, esi
    r12 = t209;

    // 0x18107f13b: sub r12d, r8d
    r12 = t210;

    // 0x18107f13e: and edx, r12d
    rdx = t211;

    // 0x18107f144: shl r12, 0x1c
    r12 = t212;

    // 0x18107f148: or r11, r12
    r11 = t213;

    // 0x18107f14f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3166;

    // 0x18107f153: mov rdi, rdx
    rdi = v7266;

    // 0x18107f156: shr rdi, 0x38
    rdi = t214;

    // 0x18107f161: seta r9b
    r9 = t215;

    // 0x18107f165: add eax, r10d
    rax = t216;

    // 0x18107f16d: sete r12b
    r12 = t217;

    // 0x18107f171: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6832;

    // 0x18107f178: shr dil, 6
    rdi = t218;

    // 0x18107f17c: movzx edi, dil
    rdi = t219;

    // 0x18107f180: mov rax, qword ptr [rbp - 0x38]
    rax = v6515;

    // 0x18107f184: imul eax, edi
    rax = t220;

    // 0x18107f187: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3018;

    // 0x18107f18e: shr rdi, 0x3e
    rdi = t221;

    // 0x18107f192: imul edi, dword ptr [rbp - 0x58]
    rdi = t222;

    // 0x18107f196: add edi, eax
    rdi = t223;

    // 0x18107f198: imul r15d, ecx
    r15 = t224;

    // 0x18107f19c: add r15d, edi
    r15 = t225;

    // 0x18107f19f: shr r14, 0x1f
    r14 = t226;

    // 0x18107f1a3: add r14d, r15d
    r14 = t227;

    // 0x18107f1a6: mov rax, qword ptr [rbp - 0x90]
    rax = v6971;

    // 0x18107f1ad: shr rax, 0x1f
    rax = t228;

    // 0x18107f1b1: add eax, r14d
    rax = t229;

    // 0x18107f1b4: mov rcx, rax
    rcx = v7399;

    // 0x18107f1b7: and r10b, r12b
    r10 = t230;

    // 0x18107f1ba: or r10b, r9b
    r10 = t231;

    // 0x18107f1bd: mov r11, r13
    r11 = v7055;

    // 0x18107f1c0: shr r11, 0x38
    r11 = t232;

    // 0x18107f1c6: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7037;

    // 0x18107f1d1: seta al
    rax = t233;

    // 0x18107f1d4: add eax, ecx
    rax = t234;

    // 0x18107f1db: seta cl
    rcx = t235;

    // 0x18107f1de: add ecx, eax
    rcx = t236;

    // 0x18107f1e0: shr r13, 0x37
    r13 = t237;

    // 0x18107f1e4: mov eax, ecx
    rax = t236;

    // 0x18107f1e6: shl cl, 7
    rcx = t238;

    // 0x18107f1e9: or r13b, cl
    r13 = t239;

    // 0x18107f1ec: shr rdx, 0x37
    rdx = t240;

    // 0x18107f1f0: and r13b, dl
    r13 = t241;

    // 0x18107f1f3: shl al, 6
    rax = t242;

    // 0x18107f203: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5594;

    // 0x18107f20a: lea rdi, [rdi + rcx + 0xe43d]
    rdi = t243;

    // 0x18107f216: mov rcx, qword ptr [rbp - 0x128]
    rcx = v2673;

    // 0x18107f220: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5863;

    // 0x18107f228: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6047;

    // 0x18107f230: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6276;

    // 0x18107f23b: seta dil
    rdi = t244;

    // 0x18107f23f: mov r9, qword ptr [rbp - 0x70]
    r9 = v6391;

    // 0x18107f24a: mov r9, rcx
    r9 = v7555;

    // 0x18107f24d: add esi, r8d
    rsi = t245;

    // 0x18107f250: neg esi
    rsi = t246;

    // 0x18107f258: sete sil
    rsi = t247;

    // 0x18107f25c: and r8b, sil
    r8 = t248;

    // 0x18107f25f: or r8b, dil
    r8 = t249;

    // 0x18107f262: add r8b, r13b
    r8 = t250;

    // 0x18107f265: add r11b, byte ptr [rbp - 0x48]
    r11 = t251;

    // 0x18107f269: add r11b, al
    r11 = t252;

    // 0x18107f26c: add r11b, r10b
    r11 = t253;

    // 0x18107f279: mov r10, qword ptr [rbp - 0x10]
    r10 = v7248;

    // 0x18107f27d: and r10, rax
    r10 = t254;

    // 0x18107f280: mov eax, r8d
    rax = t255;

    // 0x18107f283: mul byte ptr [rbp - 8]
    rax = t256;

    // 0x18107f286: add r11b, al
    r11 = t257;

    // 0x18107f289: movzx eax, r11b
    rax = t258;

    // 0x18107f28d: shl rax, 0x38
    rax = t259;

    // 0x18107f291: or r10, rax
    r10 = t260;

    // 0x18107f294: mov rax, qword ptr [rbp - 0x118]
    rax = v4763;

    // 0x18107f29b: or rax, qword ptr [rbp - 0x140]
    rax = v3465;

    // 0x18107f2a2: or rax, qword ptr [rbp - 0x100]
    rax = v4972;

    // 0x18107f2a9: or rax, qword ptr [rbp - 0x110]
    rax = v4850;

    // 0x18107f2b0: mov rcx, rax
    rcx = v7757;

    // 0x18107f2bd: imul rax, r10
    rax = t261;

    // 0x18107f2c1: add rax, qword ptr [rbp - 0xc8]
    rax = t262;

    // 0x18107f2c8: mov r8, qword ptr [rbp - 0x18]
    r8 = v5852;

    // 0x18107f2cc: or rcx, r8
    rcx = v7780;

    // 0x18107f2cf: imul rax, rcx
    rax = v7772;

    // 0x18107f2dd: imul rdx, r10
    rdx = t263;

    // 0x18107f2e1: add rax, rdx
    rax = t264;

    // 0x18107f2e4: mov r15, r9
    r15 = v7622;

    // 0x18107f2ee: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2844;

    // 0x18107f2f5: mov rax, rsi
    rax = v7820;

    // 0x18107f2f8: and rax, 0xffffffffffffff00
    rax = t265;

    // 0x18107f2fe: add rax, qword ptr [rbp - 0x108]
    rax = v7824;

    // 0x18107f30f: imul rdx, rax
    rdx = t266;

    // 0x18107f31d: imul rax, qword ptr [rbp - 0x160]
    rax = t267;

    // 0x18107f325: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3058;

    // 0x18107f32c: sub rdx, rdi
    rdx = t268;

    // 0x18107f32f: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4468;

    // 0x18107f336: imul rdx, r9
    rdx = v7853;

    // 0x18107f33a: add rdx, rdi
    rdx = t269;

    // 0x18107f33d: sub rax, rdx
    rax = t270;

    // 0x18107f340: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4718;

    // 0x18107f347: imul rax, r11
    rax = t271;

    // 0x18107f34b: sub rsi, rdx
    rsi = t272;

    // 0x18107f34e: sub rsi, rax
    rsi = t273;

    // 0x18107f351: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5225;

    // 0x18107f358: sub rcx, rdx
    rcx = t274;

    // 0x18107f35b: sub rcx, rax
    rcx = t275;

    // 0x18107f35e: add rax, rdx
    rax = t276;

    // 0x18107f361: mov rdx, rsi
    rdx = v7897;

    // 0x18107f364: mov r14, qword ptr [rbp - 0x20]
    r14 = v5029;

    // 0x18107f368: imul rdx, r14
    rdx = v7931;

    // 0x18107f36c: sub rcx, rdx
    rcx = t277;

    // 0x18107f36f: add rax, rdx
    rax = t278;

    // 0x18107f372: imul rcx, r8
    rcx = v7939;

    // 0x18107f376: add rax, rcx
    rax = t279;

    // 0x18107f38a: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3018;

    // 0x18107f391: imul rax, rdx
    rax = t280;

    // 0x18107f395: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2997;

    // 0x18107f39c: lea rsi, [rcx + rdx]
    rsi = t281;

    // 0x18107f3a0: add rax, rcx
    rax = t282;

    // 0x18107f3ad: imul rdx, r10
    rdx = t283;

    // 0x18107f3b1: mov r12, qword ptr [rbp - 0x170]
    r12 = v2805;

    // 0x18107f3b8: sub rdx, r12
    rdx = v8000;

    // 0x18107f3bb: mov r8, r9
    r8 = v7861;

    // 0x18107f3be: imul rdx, r9
    rdx = v8006;

    // 0x18107f3cc: mov r10, qword ptr [rbp - 0x148]
    r10 = v4065;

    // 0x18107f3d6: imul r9, r8
    r9 = v8024;

    // 0x18107f3e4: mov rbx, qword ptr [rbp - 0x138]
    rbx = v4181;

    // 0x18107f3f9: add rcx, rdi
    rcx = v8044;

    // 0x18107f3fc: imul rcx, r8
    rcx = v8046;

    // 0x18107f400: mov r13, rcx
    r13 = v8054;

    // 0x18107f407: imul r8, rsi
    r8 = v7988;

    // 0x18107f40b: sub rax, r8
    rax = t284;

    // 0x18107f40e: imul rax, r11
    rax = t285;

    // 0x18107f412: sub rsi, r8
    rsi = t286;

    // 0x18107f415: sub rsi, rax
    rsi = t287;

    // 0x18107f418: imul rsi, qword ptr [rbp - 0x88]
    rsi = v8095;

    // 0x18107f420: add r8, qword ptr [rbp - 0x68]
    r8 = t288;

    // 0x18107f424: add r8, rax
    r8 = t289;

    // 0x18107f427: add r8, rsi
    r8 = t290;

    // 0x18107f42a: mov rcx, r15
    rcx = v7807;

    // 0x18107f437: mov rax, qword ptr [rbp - 0x130]
    rax = v4565;

    // 0x18107f43e: sub rax, r9
    rax = t291;

    // 0x18107f44b: add r10, rax
    r10 = t292;

    // 0x18107f44e: imul r10, r11
    r10 = t293;

    // 0x18107f452: add r10, r9
    r10 = t294;

    // 0x18107f455: mov rax, qword ptr [rbp - 0x120]
    rax = v5060;

    // 0x18107f45c: sub rax, r10
    rax = t295;

    // 0x18107f469: add r9, rax
    r9 = t296;

    // 0x18107f46c: mov r8, r14
    r8 = v7933;

    // 0x18107f46f: imul r9, r14
    r9 = v8196;

    // 0x18107f483: imul rax, r11
    rax = t297;

    // 0x18107f487: sub rdi, rax
    rdi = t298;

    // 0x18107f494: add rsi, rdi
    rsi = t299;

    // 0x18107f497: imul rsi, r14
    rsi = v8242;

    // 0x18107f49b: or r8, r11
    r8 = t300;

    // 0x18107f4ac: sub r15, rdx
    r15 = t301;

    // 0x18107f4af: imul r15, r8
    r15 = t302;

    // 0x18107f4b3: mov r13, qword ptr [rbp - 0x150]
    r13 = v3761;

    // 0x18107f4da: add r11, r13
    r11 = v8279;

    // 0x18107f4dd: mov r8, qword ptr [rbp - 0x178]
    r8 = v3312;

    // 0x18107f4e4: sub r8, r13
    r8 = v8305;

    // 0x18107f4e7: add r8, r14
    r8 = v8307;

    // 0x18107f4ea: mov r14, qword ptr [rbp - 0x18]
    r14 = v5852;

    // 0x18107f4ee: imul r8, r14
    r8 = v8315;

    // 0x18107f4f2: add r8, r11
    r8 = v8325;

    // 0x18107f4fc: mov r8, r15
    r8 = v8275;

    // 0x18107f4ff: add r8, rdx
    r8 = t303;

    // 0x18107f502: mov rdx, r12
    rdx = v8004;

    // 0x18107f505: add rdx, r8
    rdx = v8350;

    // 0x18107f508: neg r8
    r8 = t304;

    // 0x18107f50b: imul r8, r14
    r8 = v8368;

    // 0x18107f50f: add r8, rdx
    r8 = t305;

    // 0x18107f519: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5509;

    // 0x18107f51d: sub rdx, r10
    rdx = t306;

    // 0x18107f520: sub rdx, r9
    rdx = t307;

    // 0x18107f523: mov r8, rdx
    r8 = v8409;

    // 0x18107f530: add rdx, r8
    rdx = t308;

    // 0x18107f533: add r10, qword ptr [rbp - 0xd8]
    r10 = t309;

    // 0x18107f53a: add r10, r9
    r10 = t310;

    // 0x18107f547: add r8, r10
    r8 = t311;

    // 0x18107f54a: mov r10, qword ptr [rbp - 0xf0]
    r10 = v5491;

    // 0x18107f555: add r8, rdx
    r8 = v8447;

    // 0x18107f56d: sub rdi, rsi
    rdi = t312;

    // 0x18107f57a: add r8, rdi
    r8 = t313;

    // 0x18107f57d: imul r8, qword ptr [rbp - 0xf8]
    r8 = v8496;

    // 0x18107f585: sub rdi, r8
    rdi = t314;

    // 0x18107f592: add r9, rdi
    r9 = t315;

    // 0x18107f599: add rdx, qword ptr [rbp - 0x168]
    rdx = v3084;

    // 0x18107f5a4: add rdx, rax
    rdx = t316;

    // 0x18107f5a7: add rdx, rsi
    rdx = t317;

    // 0x18107f5aa: add rdx, r8
    rdx = t318;

    // 0x18107f5ad: add rdx, r9
    rdx = v8562;

    // 0x18107f5ba: add rax, rdx
    rax = t319;

    // 0x18107f5bd: add rax, qword ptr [rbp - 0x28]
    rax = t320;

    // 0x18107f5c1: mov r12, rcx
    r12 = v8131;

    // 0x18107f5cb: pop rbp
    rbp = v2057;

    // 0x18039596c: mov rsp, r12
    rsp = v8596;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7568;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7581;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7594;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7609;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7799;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7959;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8123;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8329;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8380;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v8640;

    // 0x18014a178: mov rax, rcx
    rax = v8638;

    // 0x18014a185: mov rsi, rcx
    rsi = v8638;

    // 0x18014a188: imul rsi, r11
    rsi = t321;

    // 0x18014a18c: mov rdx, rsi
    rdx = v8746;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t322;

    // 0x18014a193: mov rcx, rsi
    rcx = v8746;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t323;

    // 0x18014a19a: shr rdx, cl
    rdx = t324;

    // 0x18014a19d: xor rdx, rsi
    rdx = t325;

    // 0x18014a1a0: imul rdx, r11
    rdx = t326;

    // 0x18014a1a4: xor rdx, rax
    rdx = t327;

    // 0x18014a1b1: imul rax, rdx
    rax = t328;

    // 0x18014a1bf: xor rcx, rax
    rcx = t329;

    // 0x18014a1d1: imul rdx, rax
    rdx = t330;

    // 0x18014a1df: xor rsi, rdx
    rsi = t331;

    // 0x18014a1e2: mov r11, rcx
    r11 = v8801;

    // 0x18014a1ea: mov rax, r11
    rax = v8831;

    // 0x18014a1ed: mul r10
    rax = t332;
    rdx = t333;

    // 0x18014a1f0: div r8
    rax = t334;
    rdx = t335;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t336;
    *(uint8_t*)0x7fff001fee4e = t337;
    *(uint8_t*)0x7fff001fee4d = t338;
    *(uint8_t*)0x7fff001fee4c = t339;
    *(uint8_t*)0x7fff001fee4b = t340;
    *(uint8_t*)0x7fff001fee4a = t341;
    *(uint8_t*)0x7fff001fee49 = t342;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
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
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t343;
    *(uint8_t*)0x7fff001fee7e = t344;
    *(uint8_t*)0x7fff001fee7d = t345;
    *(uint8_t*)0x7fff001fee7c = t346;
    *(uint8_t*)0x7fff001fee7b = t347;
    *(uint8_t*)0x7fff001fee7a = t348;
    *(uint8_t*)0x7fff001fee79 = t349;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t350;
    *(uint8_t*)0x7fff001fee26 = t351;
    *(uint8_t*)0x7fff001fee25 = t352;
    *(uint8_t*)0x7fff001fee24 = t353;
    *(uint8_t*)0x7fff001fee23 = t354;
    *(uint8_t*)0x7fff001fee22 = t355;
    *(uint8_t*)0x7fff001fee21 = t356;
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
    *(uint8_t*)0x7fff001feebf = t357;
    *(uint8_t*)0x7fff001feebe = t358;
    *(uint8_t*)0x7fff001feebd = t359;
    *(uint8_t*)0x7fff001feebc = t360;
    *(uint8_t*)0x7fff001feebb = t361;
    *(uint8_t*)0x7fff001feeba = t362;
    *(uint8_t*)0x7fff001feeb9 = t363;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t364;
    *(uint8_t*)0x7fff001feec6 = t365;
    *(uint8_t*)0x7fff001feec5 = t366;
    *(uint8_t*)0x7fff001feec4 = t367;
    *(uint8_t*)0x7fff001feec3 = t368;
    *(uint8_t*)0x7fff001feec2 = t369;
    *(uint8_t*)0x7fff001feec1 = t370;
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
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t371;
    *(uint8_t*)0x7fff001feee6 = t372;
    *(uint8_t*)0x7fff001feee5 = t373;
    *(uint8_t*)0x7fff001feee4 = t374;
    *(uint8_t*)0x7fff001feee3 = t375;
    *(uint8_t*)0x7fff001feee2 = t376;
    *(uint8_t*)0x7fff001feee1 = t377;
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
    *(uint8_t*)0x7fff001feeff = t378;
    *(uint8_t*)0x7fff001feefe = t379;
    *(uint8_t*)0x7fff001feefd = t380;
    *(uint8_t*)0x7fff001feefc = t381;
    *(uint8_t*)0x7fff001feefb = t382;
    *(uint8_t*)0x7fff001feefa = t383;
    *(uint8_t*)0x7fff001feef9 = t384;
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
    *(uint8_t*)0x7fff001fef0f = t385;
    *(uint8_t*)0x7fff001fef0e = t386;
    *(uint8_t*)0x7fff001fef0d = t387;
    *(uint8_t*)0x7fff001fef0c = t388;
    *(uint8_t*)0x7fff001fef0b = t389;
    *(uint8_t*)0x7fff001fef0a = t390;
    *(uint8_t*)0x7fff001fef09 = t391;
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
    *(uint8_t*)0x7fff001fef37 = t392;
    *(uint8_t*)0x7fff001fef36 = t393;
    *(uint8_t*)0x7fff001fef35 = t394;
    *(uint8_t*)0x7fff001fef34 = t395;
    *(uint8_t*)0x7fff001fef33 = t396;
    *(uint8_t*)0x7fff001fef32 = t397;
    *(uint8_t*)0x7fff001fef31 = t398;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t399;
    *(uint8_t*)0x7fff001fef66 = t400;
    *(uint8_t*)0x7fff001fef65 = t401;
    *(uint8_t*)0x7fff001fef64 = t402;
    *(uint8_t*)0x7fff001fef63 = t403;
    *(uint8_t*)0x7fff001fef62 = t404;
    *(uint8_t*)0x7fff001fef61 = t405;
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
    *(uint8_t*)0x7fff001fef7f = t406;
    *(uint8_t*)0x7fff001fef7e = t407;
    *(uint8_t*)0x7fff001fef7d = t408;
    *(uint8_t*)0x7fff001fef7c = t409;
    *(uint8_t*)0x7fff001fef7b = t410;
    *(uint8_t*)0x7fff001fef7a = t411;
    *(uint8_t*)0x7fff001fef79 = t412;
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
    *(uint8_t*)0x7fff001fefbf = t413;
    *(uint8_t*)0x7fff001fefbe = t414;
    *(uint8_t*)0x7fff001fefbd = t415;
    *(uint8_t*)0x7fff001fefbc = t416;
    *(uint8_t*)0x7fff001fefbb = t417;
    *(uint8_t*)0x7fff001fefba = t418;
    *(uint8_t*)0x7fff001fefb9 = t419;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ce0f4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f0a048: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f0a059: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18107e394: push rbp
    *(uint8_t*)0x7fff001fee37 = t413;
    *(uint8_t*)0x7fff001fee36 = t414;
    *(uint8_t*)0x7fff001fee35 = t415;
    *(uint8_t*)0x7fff001fee34 = t416;
    *(uint8_t*)0x7fff001fee33 = t417;
    *(uint8_t*)0x7fff001fee32 = t418;
    *(uint8_t*)0x7fff001fee31 = t419;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18107e3a7: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t420;
    *(uint8_t*)0x7fff001fecd6 = t421;
    *(uint8_t*)0x7fff001fecd5 = t422;
    *(uint8_t*)0x7fff001fecd4 = t423;
    *(uint8_t*)0x7fff001fecd3 = t424;
    *(uint8_t*)0x7fff001fecd2 = t425;
    *(uint8_t*)0x7fff001fecd1 = t426;
    *(uint64_t*)0x7fff001fecd0 = v2792;

    // 0x18107e3b6: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v2805;

    // 0x18107e3ce: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v2827;

    // 0x18107e3e3: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t427;
    *(uint8_t*)0x7fff001fed66 = t428;
    *(uint8_t*)0x7fff001fed65 = t429;
    *(uint8_t*)0x7fff001fed64 = t430;
    *(uint8_t*)0x7fff001fed63 = t431;
    *(uint8_t*)0x7fff001fed62 = t432;
    *(uint8_t*)0x7fff001fed61 = t433;
    *(uint64_t*)0x7fff001fed60 = v2844;

    // 0x18107e3f4: sbb edx, edx
    *(bytes<0>*)<sym> = t434;

    // 0x18107e3f6: mov dword ptr [rbp - 0x98], edx
    *(uint8_t*)0x7fff001fed9b = t435;
    *(uint8_t*)0x7fff001fed9a = t436;
    *(uint8_t*)0x7fff001fed99 = t437;
    *(uint32_t*)0x7fff001fed98 = v2875;

    // 0x18107e408: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2893;

    // 0x18107e417: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v2908;

    // 0x18107e42a: cmp r8, rax
    *(bytes<0>*)<sym> = 0x122119447e37dcb6;

    // 0x18107e43d: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v2948;

    // 0x18107e447: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v2968;

    // 0x18107e461: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xa8;
    *(uint8_t*)0x7fff001fed76 = 0xa4;
    *(uint8_t*)0x7fff001fed75 = 0x87;
    *(uint8_t*)0x7fff001fed74 = 0x79;
    *(uint8_t*)0x7fff001fed73 = 0xa2;
    *(uint8_t*)0x7fff001fed72 = 0x88;
    *(uint8_t*)0x7fff001fed71 = 0x6f;
    *(uint64_t*)0x7fff001fed70 = v2997;

    // 0x18107e470: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t438;
    *(uint8_t*)0x7fff001fed8e = t439;
    *(uint8_t*)0x7fff001fed8d = t440;
    *(uint8_t*)0x7fff001fed8c = t441;
    *(uint8_t*)0x7fff001fed8b = t442;
    *(uint8_t*)0x7fff001fed8a = t443;
    *(uint8_t*)0x7fff001fed89 = t444;
    *(uint64_t*)0x7fff001fed88 = v3018;

    // 0x18107e489: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xd4;
    *(uint8_t*)0x7fff001fed5e = 0xeb;
    *(uint8_t*)0x7fff001fed5d = 0x36;
    *(uint8_t*)0x7fff001fed5c = 0x2a;
    *(uint8_t*)0x7fff001fed5b = 0xbc;
    *(uint8_t*)0x7fff001fed5a = 0x3a;
    *(uint8_t*)0x7fff001fed59 = 0xf;
    *(uint64_t*)0x7fff001fed58 = v3045;

    // 0x18107e495: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t445;
    *(uint8_t*)0x7fff001fecde = t446;
    *(uint8_t*)0x7fff001fecdd = t447;
    *(uint8_t*)0x7fff001fecdc = t448;
    *(uint8_t*)0x7fff001fecdb = t449;
    *(uint8_t*)0x7fff001fecda = t450;
    *(uint8_t*)0x7fff001fecd9 = t451;
    *(uint64_t*)0x7fff001fecd8 = v3058;

    // 0x18107e4a1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t452;
    *(uint8_t*)0x7fff001fee1e = t453;
    *(uint8_t*)0x7fff001fee1d = t454;
    *(uint8_t*)0x7fff001fee1c = t455;
    *(uint8_t*)0x7fff001fee1b = t456;
    *(uint8_t*)0x7fff001fee1a = t457;
    *(uint8_t*)0x7fff001fee19 = t458;
    *(uint64_t*)0x7fff001fee18 = v3071;

    // 0x18107e4af: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t459;
    *(uint8_t*)0x7fff001fedd6 = t460;
    *(uint8_t*)0x7fff001fedd5 = t461;
    *(uint8_t*)0x7fff001fedd4 = t462;
    *(uint8_t*)0x7fff001fedd3 = t463;
    *(uint8_t*)0x7fff001fedd2 = t464;
    *(uint8_t*)0x7fff001fedd1 = t465;
    *(uint64_t*)0x7fff001fedd0 = v3086;

    // 0x18107e4bb: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t466;
    *(uint8_t*)0x7fff001fedbe = t467;
    *(uint8_t*)0x7fff001fedbd = t468;
    *(uint8_t*)0x7fff001fedbc = t469;
    *(uint8_t*)0x7fff001fedbb = t470;
    *(uint8_t*)0x7fff001fedba = t471;
    *(uint8_t*)0x7fff001fedb9 = t472;
    *(uint64_t*)0x7fff001fedb8 = v3099;

    // 0x18107e4c7: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t473;
    *(uint8_t*)0x7fff001fedc6 = t474;
    *(uint8_t*)0x7fff001fedc5 = t475;
    *(uint8_t*)0x7fff001fedc4 = t476;
    *(uint8_t*)0x7fff001fedc3 = t477;
    *(uint8_t*)0x7fff001fedc2 = t478;
    *(uint8_t*)0x7fff001fedc1 = t479;
    *(uint64_t*)0x7fff001fedc0 = v3112;

    // 0x18107e4d3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t480;
    *(uint8_t*)0x7fff001fed6e = t481;
    *(uint8_t*)0x7fff001fed6d = t482;
    *(uint8_t*)0x7fff001fed6c = t483;
    *(uint8_t*)0x7fff001fed6b = t484;
    *(uint8_t*)0x7fff001fed6a = t485;
    *(uint8_t*)0x7fff001fed69 = t486;
    *(uint64_t*)0x7fff001fed68 = v3125;

    // 0x18107e4e2: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3138;

    // 0x18107e4ee: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t487;
    *(uint8_t*)0x7fff001fede6 = t488;
    *(uint8_t*)0x7fff001fede5 = t489;
    *(uint8_t*)0x7fff001fede4 = t490;
    *(uint8_t*)0x7fff001fede3 = t491;
    *(uint8_t*)0x7fff001fede2 = t492;
    *(uint8_t*)0x7fff001fede1 = t493;
    *(uint64_t*)0x7fff001fede0 = v3151;

    // 0x18107e502: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t494;
    *(uint8_t*)0x7fff001fee0e = t495;
    *(uint8_t*)0x7fff001fee0d = t496;
    *(uint8_t*)0x7fff001fee0c = t497;
    *(uint8_t*)0x7fff001fee0b = t498;
    *(uint8_t*)0x7fff001fee0a = t499;
    *(uint8_t*)0x7fff001fee09 = t500;
    *(uint64_t*)0x7fff001fee08 = v3166;

    // 0x18107e526: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t501;
    *(uint8_t*)0x7fff001fedde = t502;
    *(uint8_t*)0x7fff001feddd = t503;
    *(uint8_t*)0x7fff001feddc = t504;
    *(uint8_t*)0x7fff001feddb = t505;
    *(uint8_t*)0x7fff001fedda = t506;
    *(uint8_t*)0x7fff001fedd9 = t507;
    *(uint64_t*)0x7fff001fedd8 = v3194;

    // 0x18107e52e: cmp rsi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18107e560: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x34;
    *(uint8_t*)0x19 = 0xf;
    *(uint64_t*)0x18 = v3278;

    // 0x18107e57e: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0xa8;
    *(uint8_t*)0x7fff001fecbe = 0xa0;
    *(uint8_t*)0x7fff001fecbd = 0x22;
    *(uint8_t*)0x7fff001fecbc = 0x65;
    *(uint8_t*)0x7fff001fecbb = 0x93;
    *(uint8_t*)0x7fff001fecba = 0x76;
    *(uint8_t*)0x7fff001fecb9 = 0xdb;
    *(uint64_t*)0x7fff001fecb8 = v3312;

    // 0x18107e58f: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7 = 0xa8;
    *(uint8_t*)0x6 = 0xa0;
    *(uint8_t*)0x5 = 0x22;
    *(uint8_t*)0x4 = 0x65;
    *(uint8_t*)0x3 = 0x93;
    *(uint8_t*)0x2 = 0x76;
    *(uint8_t*)0x1 = 0xdb;
    *(uint64_t*)0x0 = v3312;

    // 0x18107e5ca: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3401;

    // 0x18107e5fa: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xbafb30eee673c1e5;

    // 0x18107e600: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3465;

    // 0x18107e613: cmp r14, r9
    *(bytes<0>*)<sym> = 0xbafb30eee673c1e6;

    // 0x18107e61a: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3495;

    // 0x18107e61e: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x180320787 = t508;
    *(uint8_t*)0x180320786 = t509;
    *(uint8_t*)0x180320785 = t510;
    *(uint8_t*)0x180320784 = t511;
    *(uint8_t*)0x180320783 = t512;
    *(uint8_t*)0x180320782 = t513;
    *(uint8_t*)0x180320781 = t514;
    *(uint64_t*)0x180320780 = v3429;

    // 0x18107e625: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x7f;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xb6;
    *(uint64_t*)0x7fff001fecc8 = v3084;

    // 0x18107e67d: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v3446;

    // 0x18107e6a2: mov qword ptr [rdi + rcx], r8
    *(uint8_t*)0x18032078f = 0x0;
    *(uint8_t*)0x18032078e = 0x0;
    *(uint8_t*)0x18032078d = 0x0;
    *(uint8_t*)0x18032078c = 0x0;
    *(uint8_t*)0x18032078b = 0x18;
    *(uint8_t*)0x18032078a = 0x8b;
    *(uint8_t*)0x180320789 = 0xc5;
    *(uint64_t*)0x180320788 = v3667;

    // 0x18107e6cf: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t515;
    *(uint8_t*)0x7fff001fedb6 = t516;
    *(uint8_t*)0x7fff001fedb5 = t517;
    *(uint8_t*)0x7fff001fedb4 = t518;
    *(uint8_t*)0x7fff001fedb3 = t519;
    *(uint8_t*)0x7fff001fedb2 = t520;
    *(uint8_t*)0x7fff001fedb1 = t521;
    *(uint64_t*)0x7fff001fedb0 = v3727;

    // 0x18107e78d: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3761;

    // 0x18107e7c3: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x18107e7e5: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t522;
    *(uint8_t*)0x7fff001fee06 = t523;
    *(uint8_t*)0x7fff001fee05 = t524;
    *(uint8_t*)0x7fff001fee04 = t525;
    *(uint8_t*)0x7fff001fee03 = t526;
    *(uint8_t*)0x7fff001fee02 = t527;
    *(uint8_t*)0x7fff001fee01 = t528;
    *(uint64_t*)0x7fff001fee00 = v4035;

    // 0x18107e7ed: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t529;
    *(uint8_t*)0x7fff001fedfe = t530;
    *(uint8_t*)0x7fff001fedfd = t531;
    *(uint8_t*)0x7fff001fedfc = t532;
    *(uint8_t*)0x7fff001fedfb = t533;
    *(uint8_t*)0x7fff001fedfa = t534;
    *(uint8_t*)0x7fff001fedf9 = t535;
    *(uint64_t*)0x7fff001fedf8 = v4050;

    // 0x18107e7f4: mov qword ptr [rbp - 0x148], r13
    *(uint8_t*)0x7fff001fecef = 0x72;
    *(uint8_t*)0x7fff001fecee = 0xa3;
    *(uint8_t*)0x7fff001feced = 0x59;
    *(uint8_t*)0x7fff001fecec = 0xbc;
    *(uint8_t*)0x7fff001feceb = 0x3f;
    *(uint8_t*)0x7fff001fecea = 0xef;
    *(uint8_t*)0x7fff001fece9 = 0x59;
    *(uint64_t*)0x7fff001fece8 = v4065;

    // 0x18107e84b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x486334197b347c35;

    // 0x18107e85a: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4181;

    // 0x18107e95a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4468;

    // 0x18107e9a7: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = t536;
    *(uint8_t*)0x7fff001fed06 = t537;
    *(uint8_t*)0x7fff001fed05 = t538;
    *(uint8_t*)0x7fff001fed04 = t539;
    *(uint8_t*)0x7fff001fed03 = t540;
    *(uint8_t*)0x7fff001fed02 = t541;
    *(uint8_t*)0x7fff001fed01 = t542;
    *(uint64_t*)0x7fff001fed00 = v4565;

    // 0x18107ea24: and eax, r10d
    *(bytes<0>*)<sym> = t543;

    // 0x18107ea27: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t544;
    *(uint8_t*)0x7fff001fed86 = t545;
    *(uint8_t*)0x7fff001fed85 = t546;
    *(uint8_t*)0x7fff001fed84 = t547;
    *(uint8_t*)0x7fff001fed83 = t548;
    *(uint8_t*)0x7fff001fed82 = t549;
    *(uint8_t*)0x7fff001fed81 = t550;
    *(uint64_t*)0x7fff001fed80 = v4718;

    // 0x18107ea47: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4763;

    // 0x18107ea8f: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4850;

    // 0x18107eaa9: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4611;

    // 0x18107eae3: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18107eae9: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4972;

    // 0x18107eb21: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5029;

    // 0x18107eb2f: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x8;
    *(uint8_t*)0x7fff001fed16 = 0xa1;
    *(uint8_t*)0x7fff001fed15 = 0x78;
    *(uint8_t*)0x7fff001fed14 = 0xcb;
    *(uint8_t*)0x7fff001fed13 = 0xec;
    *(uint8_t*)0x7fff001fed12 = 0xf5;
    *(uint8_t*)0x7fff001fed11 = 0x19;
    *(uint64_t*)0x7fff001fed10 = v5060;

    // 0x18107ec29: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5326;

    // 0x18107ec47: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0xa8;
    *(uint8_t*)0x7fff001fed4e = 0xa0;
    *(uint8_t*)0x7fff001fed4d = 0x22;
    *(uint8_t*)0x7fff001fed4c = 0x65;
    *(uint8_t*)0x7fff001fed4b = 0x93;
    *(uint8_t*)0x7fff001fed4a = 0x76;
    *(uint8_t*)0x7fff001fed49 = 0xdb;
    *(uint64_t*)0x7fff001fed48 = v5225;

    // 0x18107ec7f: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x931d40387da2c8b8;

    // 0x18107ecba: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0xd;
    *(uint8_t*)0x7fff001fedb6 = 0x32;
    *(uint8_t*)0x7fff001fedb5 = 0x4a;
    *(uint8_t*)0x7fff001fedb4 = 0x86;
    *(uint8_t*)0x7fff001fedb3 = 0x6f;
    *(uint8_t*)0x7fff001fedb2 = 0x68;
    *(uint8_t*)0x7fff001fedb1 = 0xbb;
    *(uint64_t*)0x7fff001fedb0 = v5509;

    // 0x18107ece5: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5491;

    // 0x18107ecef: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t551;
    *(uint8_t*)0x7fff001fed56 = t552;
    *(uint8_t*)0x7fff001fed55 = t553;
    *(uint8_t*)0x7fff001fed54 = t554;
    *(uint8_t*)0x7fff001fed53 = t555;
    *(uint8_t*)0x7fff001fed52 = t556;
    *(uint8_t*)0x7fff001fed51 = t557;
    *(uint64_t*)0x7fff001fed50 = v5594;

    // 0x18107ecff: mov eax, r8d
    *(bytes<0>*)<sym> = t558;

    // 0x18107ed02: and eax, edi
    *(bytes<0>*)<sym> = t559;

    // 0x18107ed04: lea edx, [r8 + 1]
    *(bytes<0>*)<sym> = t560;

    // 0x18107ed08: and edx, edi
    *(bytes<0>*)<sym> = t561;

    // 0x18107ed11: mov esi, ecx
    *(bytes<0>*)<sym> = t562;

    // 0x18107ed13: and esi, edi
    *(bytes<0>*)<sym> = t563;

    // 0x18107ed15: cmp edx, eax
    *(bytes<0>*)<sym> = t564;

    // 0x18107ed17: adc ecx, 0
    *(bytes<0>*)<sym> = t565;

    // 0x18107ed23: and eax, edi
    *(bytes<0>*)<sym> = t566;

    // 0x18107ed2c: cmp eax, esi
    *(bytes<0>*)<sym> = t567;

    // 0x18107ed39: movzx eax, dl
    *(bytes<0>*)<sym> = t568;
    *(bytes<0>*)<sym> = t569;

    // 0x18107edb1: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t570;
    *(uint8_t*)0x7fff001fedf6 = t571;
    *(uint8_t*)0x7fff001fedf5 = t572;
    *(uint8_t*)0x7fff001fedf4 = t573;
    *(uint8_t*)0x7fff001fedf3 = t574;
    *(uint8_t*)0x7fff001fedf2 = t575;
    *(uint8_t*)0x7fff001fedf1 = t576;
    *(uint64_t*)0x7fff001fedf0 = v5863;

    // 0x18107edcd: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x57;
    *(uint8_t*)0x7fff001fedce = 0x5b;
    *(uint8_t*)0x7fff001fedcd = 0x78;
    *(uint8_t*)0x7fff001fedcc = 0x86;
    *(uint8_t*)0x7fff001fedcb = 0x5d;
    *(uint8_t*)0x7fff001fedca = 0x77;
    *(uint8_t*)0x7fff001fedc9 = 0x90;
    *(uint64_t*)0x7fff001fedc8 = v5894;

    // 0x18107ee36: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t577;
    *(uint8_t*)0x7fff001fedd6 = t578;
    *(uint8_t*)0x7fff001fedd5 = t579;
    *(uint8_t*)0x7fff001fedd4 = t580;
    *(uint8_t*)0x7fff001fedd3 = t581;
    *(uint8_t*)0x7fff001fedd2 = t582;
    *(uint8_t*)0x7fff001fedd1 = t583;
    *(uint64_t*)0x7fff001fedd0 = v6047;

    // 0x18107eede: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5852;

    // 0x18107eee9: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t584;
    *(uint8_t*)0x7fff001fedbe = t585;
    *(uint8_t*)0x7fff001fedbd = t586;
    *(uint8_t*)0x7fff001fedbc = t587;
    *(uint8_t*)0x7fff001fedbb = t588;
    *(uint8_t*)0x7fff001fedba = t589;
    *(uint8_t*)0x7fff001fedb9 = t590;
    *(uint64_t*)0x7fff001fedb8 = v6276;

    // 0x18107ef22: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6369;

    // 0x18107ef30: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t591;
    *(uint8_t*)0x7fff001fedc6 = t592;
    *(uint8_t*)0x7fff001fedc5 = t593;
    *(uint8_t*)0x7fff001fedc4 = t594;
    *(uint8_t*)0x7fff001fedc3 = t595;
    *(uint8_t*)0x7fff001fedc2 = t596;
    *(uint8_t*)0x7fff001fedc1 = t597;
    *(uint64_t*)0x7fff001fedc0 = v6391;

    // 0x18107ef40: movsx ecx, sil
    *(bytes<0>*)<sym> = t598;
    *(bytes<0>*)<sym> = t599;

    // 0x18107ef58: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6433;

    // 0x18107ef65: mov ebx, esi
    *(bytes<0>*)<sym> = t600;

    // 0x18107ef67: shr ebx, 7
    *(bytes<0>*)<sym> = t601;

    // 0x18107ef6a: and ebx, 1
    *(bytes<0>*)<sym> = t602;

    // 0x18107ef6f: neg eax
    *(bytes<0>*)<sym> = t603;

    // 0x18107ef97: and r15d, edi
    *(bytes<0>*)<sym> = t604;

    // 0x18107ef9a: and r9d, edi
    *(bytes<0>*)<sym> = t604;

    // 0x18107efaf: sub ecx, ebx
    *(bytes<0>*)<sym> = t603;

    // 0x18107efb3: cmp eax, r15d
    *(bytes<0>*)<sym> = t605;

    // 0x18107efbc: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18107efc2: add ecx, edi
    *(bytes<0>*)<sym> = t606;

    // 0x18107efe7: and r10d, esi
    *(bytes<0>*)<sym> = t607;

    // 0x18107efea: and r11d, esi
    *(bytes<0>*)<sym> = t607;

    // 0x18107effc: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v6698;

    // 0x18107f000: cmp r14d, r10d
    *(bytes<0>*)<sym> = t608;

    // 0x18107f007: cmp edi, ebx
    *(bytes<0>*)<sym> = t609;

    // 0x18107f012: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18107f01e: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18107f03e: movzx eax, dil
    *(bytes<0>*)<sym> = t610;
    *(bytes<0>*)<sym> = t611;

    // 0x18107f042: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t612;
    *(uint8_t*)0x7fff001fed9e = t613;
    *(uint8_t*)0x7fff001fed9d = t614;
    *(uint8_t*)0x7fff001fed9c = t615;
    *(uint8_t*)0x7fff001fed9b = t616;
    *(uint8_t*)0x7fff001fed9a = t617;
    *(uint8_t*)0x7fff001fed99 = t618;
    *(uint64_t*)0x7fff001fed98 = v6832;

    // 0x18107f068: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t619;
    *(uint8_t*)0x7fff001fedde = t620;
    *(uint8_t*)0x7fff001feddd = t621;
    *(uint8_t*)0x7fff001feddc = t622;
    *(uint8_t*)0x7fff001feddb = t623;
    *(uint8_t*)0x7fff001fedda = t624;
    *(uint8_t*)0x7fff001fedd9 = t625;
    *(uint64_t*)0x7fff001fedd8 = v6872;

    // 0x18107f080: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t626;
    *(uint8_t*)0x7fff001fedfe = t627;
    *(uint8_t*)0x7fff001fedfd = t628;
    *(uint8_t*)0x7fff001fedfc = t629;
    *(uint8_t*)0x7fff001fedfb = t630;
    *(uint8_t*)0x7fff001fedfa = t631;
    *(uint8_t*)0x7fff001fedf9 = t632;
    *(uint64_t*)0x7fff001fedf8 = v6515;

    // 0x18107f088: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t633;
    *(uint8_t*)0x7fff001fed96 = t634;
    *(uint8_t*)0x7fff001fed95 = t635;
    *(uint8_t*)0x7fff001fed94 = t636;
    *(uint8_t*)0x7fff001fed93 = t637;
    *(uint8_t*)0x7fff001fed92 = t638;
    *(uint8_t*)0x7fff001fed91 = t639;
    *(uint64_t*)0x7fff001fed90 = v6933;

    // 0x18107f0a4: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t640;
    *(uint8_t*)0x7fff001feda6 = t641;
    *(uint8_t*)0x7fff001feda5 = t642;
    *(uint8_t*)0x7fff001feda4 = t643;
    *(uint8_t*)0x7fff001feda3 = t644;
    *(uint8_t*)0x7fff001feda2 = t645;
    *(uint8_t*)0x7fff001feda1 = t646;
    *(uint64_t*)0x7fff001feda0 = v6971;

    // 0x18107f0b2: mov edi, esi
    *(bytes<0>*)<sym> = t647;

    // 0x18107f0b8: and edi, r8d
    *(bytes<0>*)<sym> = t648;

    // 0x18107f0bf: lea edx, [rdx + rdi*2]
    *(bytes<0>*)<sym> = t649;

    // 0x18107f0c2: lea r11d, [rsi + r8]
    *(bytes<0>*)<sym> = t650;

    // 0x18107f0cc: sub r11d, edx
    *(bytes<0>*)<sym> = t651;

    // 0x18107f0dc: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t652;
    *(uint8_t*)0x7fff001fede6 = t653;
    *(uint8_t*)0x7fff001fede5 = t654;
    *(uint8_t*)0x7fff001fede4 = t655;
    *(uint8_t*)0x7fff001fede3 = t656;
    *(uint8_t*)0x7fff001fede2 = t657;
    *(uint8_t*)0x7fff001fede1 = t658;
    *(uint64_t*)0x7fff001fede0 = v7037;

    // 0x18107f0ea: mov edi, esi
    *(bytes<0>*)<sym> = t647;

    // 0x18107f0f3: and esi, eax
    *(bytes<0>*)<sym> = t659;

    // 0x18107f0fb: and edi, r8d
    *(bytes<0>*)<sym> = t660;

    // 0x18107f0fe: and ebx, r8d
    *(bytes<0>*)<sym> = t661;

    // 0x18107f101: and r11d, r8d
    *(bytes<0>*)<sym> = t662;

    // 0x18107f10f: mov r9d, r12d
    *(bytes<0>*)<sym> = t663;

    // 0x18107f112: and r9d, r8d
    *(bytes<0>*)<sym> = t664;

    // 0x18107f11a: add r12d, eax
    *(bytes<0>*)<sym> = t665;

    // 0x18107f120: cmp edi, ebx
    *(bytes<0>*)<sym> = t666;

    // 0x18107f129: cmp r11d, ebx
    *(bytes<0>*)<sym> = t667;

    // 0x18107f130: add r12d, r10d
    *(bytes<0>*)<sym> = t668;

    // 0x18107f136: and ebx, edx
    *(bytes<0>*)<sym> = t669;

    // 0x18107f138: sub r12d, esi
    *(bytes<0>*)<sym> = t670;

    // 0x18107f13b: sub r12d, r8d
    *(bytes<0>*)<sym> = t671;

    // 0x18107f13e: and edx, r12d
    *(bytes<0>*)<sym> = t672;

    // 0x18107f141: mov dword ptr [rbp - 0x30], edx
    *(uint8_t*)0x7fff001fee03 = t673;
    *(uint8_t*)0x7fff001fee02 = t674;
    *(uint8_t*)0x7fff001fee01 = t675;
    *(uint32_t*)0x7fff001fee00 = v7226;

    // 0x18107f14b: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t676;
    *(uint8_t*)0x7fff001fee26 = t677;
    *(uint8_t*)0x7fff001fee25 = t678;
    *(uint8_t*)0x7fff001fee24 = t679;
    *(uint8_t*)0x7fff001fee23 = t680;
    *(uint8_t*)0x7fff001fee22 = t681;
    *(uint8_t*)0x7fff001fee21 = t682;
    *(uint64_t*)0x7fff001fee20 = v7248;

    // 0x18107f15a: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t683;
    *(uint8_t*)0x7fff001fedee = t684;
    *(uint8_t*)0x7fff001feded = t685;
    *(uint8_t*)0x7fff001fedec = t686;
    *(uint8_t*)0x7fff001fedeb = t687;
    *(uint8_t*)0x7fff001fedea = t688;
    *(uint8_t*)0x7fff001fede9 = t689;
    *(uint64_t*)0x7fff001fede8 = v7270;

    // 0x18107f15e: cmp r9d, ebx
    *(bytes<0>*)<sym> = t690;

    // 0x18107f165: add eax, r10d
    *(bytes<0>*)<sym> = t691;

    // 0x18107f168: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t692;

    // 0x18107f17c: movzx edi, dil
    *(bytes<0>*)<sym> = t693;
    *(bytes<0>*)<sym> = t694;

    // 0x18107f184: imul eax, edi
    *(bytes<0>*)<sym> = t695;

    // 0x18107f192: imul edi, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t696;

    // 0x18107f196: add edi, eax
    *(bytes<0>*)<sym> = t697;

    // 0x18107f198: imul r15d, ecx
    *(bytes<0>*)<sym> = t698;

    // 0x18107f19c: add r15d, edi
    *(bytes<0>*)<sym> = t699;

    // 0x18107f1a3: add r14d, r15d
    *(bytes<0>*)<sym> = t700;

    // 0x18107f1b1: add eax, r14d
    *(bytes<0>*)<sym> = t701;

    // 0x18107f1ca: cmp qword ptr [rbp - 0xa0], rdi
    *(bytes<0>*)<sym> = t702;

    // 0x18107f1d4: add eax, ecx
    *(bytes<0>*)<sym> = t703;

    // 0x18107f1d8: cmp rdi, r13
    *(bytes<0>*)<sym> = t704;

    // 0x18107f1de: add ecx, eax
    *(bytes<0>*)<sym> = t705;

    // 0x18107f1f6: cmp dword ptr [rbp - 0x30], ebx
    *(bytes<0>*)<sym> = t706;

    // 0x18107f212: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t707;
    *(uint8_t*)0x7fff001fee0e = t708;
    *(uint8_t*)0x7fff001fee0d = t709;
    *(uint8_t*)0x7fff001fee0c = t710;
    *(uint8_t*)0x7fff001fee0b = t711;
    *(uint8_t*)0x7fff001fee0a = t712;
    *(uint8_t*)0x7fff001fee09 = t713;
    *(uint64_t*)0x7fff001fee08 = v7542;

    // 0x18107f21d: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = t707;
    *(uint8_t*)0x7fff001fee46 = t708;
    *(uint8_t*)0x7fff001fee45 = t709;
    *(uint8_t*)0x7fff001fee44 = t710;
    *(uint8_t*)0x7fff001fee43 = t711;
    *(uint8_t*)0x7fff001fee42 = t712;
    *(uint8_t*)0x7fff001fee41 = t713;
    *(uint64_t*)0x7fff001fee40 = v7542;

    // 0x18107f224: mov qword ptr [rcx + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t714;
    *(uint8_t*)0x7fff001fee7e = t715;
    *(uint8_t*)0x7fff001fee7d = t716;
    *(uint8_t*)0x7fff001fee7c = t717;
    *(uint8_t*)0x7fff001fee7b = t718;
    *(uint8_t*)0x7fff001fee7a = t719;
    *(uint8_t*)0x7fff001fee79 = t720;
    *(uint64_t*)0x7fff001fee78 = v7568;

    // 0x18107f22c: mov qword ptr [rcx + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t721;
    *(uint8_t*)0x7fff001feebe = t722;
    *(uint8_t*)0x7fff001feebd = t723;
    *(uint8_t*)0x7fff001feebc = t724;
    *(uint8_t*)0x7fff001feebb = t725;
    *(uint8_t*)0x7fff001feeba = t726;
    *(uint8_t*)0x7fff001feeb9 = t727;
    *(uint64_t*)0x7fff001feeb8 = v7581;

    // 0x18107f234: mov qword ptr [rcx + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t728;
    *(uint8_t*)0x7fff001feec6 = t729;
    *(uint8_t*)0x7fff001feec5 = t730;
    *(uint8_t*)0x7fff001feec4 = t731;
    *(uint8_t*)0x7fff001feec3 = t732;
    *(uint8_t*)0x7fff001feec2 = t733;
    *(uint8_t*)0x7fff001feec1 = t734;
    *(uint64_t*)0x7fff001feec0 = v7594;

    // 0x18107f243: mov qword ptr [rcx + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t735;
    *(uint8_t*)0x7fff001feee6 = t736;
    *(uint8_t*)0x7fff001feee5 = t737;
    *(uint8_t*)0x7fff001feee4 = t738;
    *(uint8_t*)0x7fff001feee3 = t739;
    *(uint8_t*)0x7fff001feee2 = t740;
    *(uint8_t*)0x7fff001feee1 = t741;
    *(uint64_t*)0x7fff001feee0 = v7609;

    // 0x18107f24d: add esi, r8d
    *(bytes<0>*)<sym> = t742;

    // 0x18107f250: neg esi
    *(bytes<0>*)<sym> = t743;

    // 0x18107f252: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t744;

    // 0x18107f280: mov eax, r8d
    *(bytes<0>*)<sym> = t745;

    // 0x18107f289: movzx eax, r11b
    *(bytes<0>*)<sym> = t746;
    *(bytes<0>*)<sym> = t747;

    // 0x18107f2e7: mov qword ptr [r9 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t748;
    *(uint8_t*)0x7fff001feefe = t749;
    *(uint8_t*)0x7fff001feefd = t750;
    *(uint8_t*)0x7fff001feefc = t751;
    *(uint8_t*)0x7fff001feefb = t752;
    *(uint8_t*)0x7fff001feefa = t753;
    *(uint8_t*)0x7fff001feef9 = t754;
    *(uint64_t*)0x7fff001feef8 = v7799;

    // 0x18107f379: mov qword ptr [r15 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t755;
    *(uint8_t*)0x7fff001fef0e = t756;
    *(uint8_t*)0x7fff001fef0d = t757;
    *(uint8_t*)0x7fff001fef0c = t758;
    *(uint8_t*)0x7fff001fef0b = t759;
    *(uint8_t*)0x7fff001fef0a = t760;
    *(uint8_t*)0x7fff001fef09 = t761;
    *(uint64_t*)0x7fff001fef08 = v7959;

    // 0x18107f403: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0xad;
    *(uint8_t*)0x7fff001fee2e = 0x20;
    *(uint8_t*)0x7fff001fee2d = 0x1e;
    *(uint8_t*)0x7fff001fee2c = 0x24;
    *(uint8_t*)0x7fff001fee2b = 0xcc;
    *(uint8_t*)0x7fff001fee2a = 0x9;
    *(uint8_t*)0x7fff001fee29 = 0xb2;
    *(uint64_t*)0x7fff001fee28 = v8054;

    // 0x18107f42d: mov qword ptr [r15 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t762;
    *(uint8_t*)0x7fff001fef36 = t763;
    *(uint8_t*)0x7fff001fef35 = t764;
    *(uint8_t*)0x7fff001fef34 = t765;
    *(uint8_t*)0x7fff001fef33 = t766;
    *(uint8_t*)0x7fff001fef32 = t767;
    *(uint8_t*)0x7fff001fef31 = t768;
    *(uint64_t*)0x7fff001fef30 = v8123;

    // 0x18107f4f5: mov qword ptr [rcx + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0xa8;
    *(uint8_t*)0x7fff001fefb6 = 0xa0;
    *(uint8_t*)0x7fff001fefb5 = 0x22;
    *(uint8_t*)0x7fff001fefb4 = 0x65;
    *(uint8_t*)0x7fff001fefb3 = 0x93;
    *(uint8_t*)0x7fff001fefb2 = 0x76;
    *(uint8_t*)0x7fff001fefb1 = 0xdb;
    *(uint64_t*)0x7fff001fefb0 = v8329;

    // 0x18107f512: mov qword ptr [rcx + 0x190], r8
    *(uint8_t*)0x7fff001fefd7 = t769;
    *(uint8_t*)0x7fff001fefd6 = t770;
    *(uint8_t*)0x7fff001fefd5 = t771;
    *(uint8_t*)0x7fff001fefd4 = t772;
    *(uint8_t*)0x7fff001fefd3 = t773;
    *(uint8_t*)0x7fff001fefd2 = t774;
    *(uint8_t*)0x7fff001fefd1 = t775;
    *(uint64_t*)0x7fff001fefd0 = v8380;

    // 0x18107f558: mov qword ptr [rcx + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t776;
    *(uint8_t*)0x7fff001fefde = t777;
    *(uint8_t*)0x7fff001fefdd = t778;
    *(uint8_t*)0x7fff001fefdc = t779;
    *(uint8_t*)0x7fff001fefdb = t780;
    *(uint8_t*)0x7fff001fefda = t781;
    *(uint8_t*)0x7fff001fefd9 = t782;
    *(uint64_t*)0x7fff001fefd8 = v8461;

    // 0x18039596f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x59;
    *(uint64_t*)0x7fff001fee38 = 0x180395974;

    // 0x18039597c: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x59;
    *(uint64_t*)0x7fff001feff8 = 0x180395981;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t783;
    *(uint8_t*)0x7fff001feff6 = t784;
    *(uint8_t*)0x7fff001feff5 = t785;
    *(uint8_t*)0x7fff001feff4 = t786;
    *(uint8_t*)0x7fff001feff3 = t787;
    *(uint8_t*)0x7fff001feff2 = t788;
    *(uint8_t*)0x7fff001feff1 = t789;
    *(uint64_t*)0x7fff001feff0 = v8666;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t790;
    *(uint8_t*)0x7fff001fefee = t791;
    *(uint8_t*)0x7fff001fefed = t792;
    *(uint8_t*)0x7fff001fefec = t793;
    *(uint8_t*)0x7fff001fefeb = t794;
    *(uint8_t*)0x7fff001fefea = t795;
    *(uint8_t*)0x7fff001fefe9 = t796;
    *(uint64_t*)0x7fff001fefe8 = v8624;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t797;
    *(uint8_t*)0x7fff001fefe6 = t798;
    *(uint8_t*)0x7fff001fefe5 = t799;
    *(uint8_t*)0x7fff001fefe4 = t800;
    *(uint8_t*)0x7fff001fefe3 = t801;
    *(uint8_t*)0x7fff001fefe2 = t802;
    *(uint8_t*)0x7fff001fefe1 = t803;
    *(uint64_t*)0x7fff001fefe0 = v8658;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v8652;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t804;
```
