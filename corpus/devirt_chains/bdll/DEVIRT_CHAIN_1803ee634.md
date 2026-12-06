# Devirtualized pseudocode — chain bdll_1803ee634

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ee634` |
| seed | `0x6cf669ece8ec8e26` |
| insns_emulated | `4000` |
| expected_insns | `2240` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb92d03ea3cd45868` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2119 |
| raw mem_writes | 5296 |
| stmts after lifting | 4211 |
| constant-only writes before fold | 2414 |
| constant-only writes after fold  | 2414 |
| byte-stores coalesced | 209 |
| stmts killed by DCE | 1734 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.19 |

## Final register state (meta.final_regs)

```
   rax = 0xb92d03ea3cd44b94
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x78bb7aeabba68be2
   rsp = 0x7fff001fef18
   rip = 0xb92d03ea3cd4586a
```

## CSE common sub-expressions

```
    t1 = (v2935 + v2805)
    t2 = (v2935 & v2805)
    t3 = (v2941 + v2941)
    t4 = (v2939 - v2959)
    t5 = (v2990 & v2977)
    t6 = (v2999 & v2977)
    t7 = (v2937 & v2977)
    t8 = (v2967 & v2977)
    t9 = (v2822 >> 0x23)
   t10 = (v3038 >> 0x23)
   t11 = (v2805 >> 0x22)
   t12 = (v3054 >> 0x22)
   t13 = zext<?>(v3071)
   t14 = zext<?>(v3080)
   t15 = zext<?>(v3083)
   t16 = zext<?>(v3099)
   t17 = (v2969 & v2977)
   t18 = zext<?>(v3123)
   t19 = (v3124 << 0x23)
   t20 = (v3132 | v3108)
   t21 = (v3974 ^ v3972)
   t22 = (v3976 * v3972)
   t23 = (v3987 >> 0x3c)
   t24 = (v3996 >> 0x20)
   t25 = (v3998 >> (zext<64>(extract<7:0>(v3989)) & 0x3f))
   t26 = (v4005 ^ v3983)
   t27 = (v4021 ^ v4019)
   t28 = (v4023 * v4019)
   t29 = (v4034 >> 0x3c)
   t30 = (v4043 >> 0x20)
   t31 = (v4045 >> (zext<64>(extract<7:0>(v4036)) & 0x3f))
   t32 = (v4012 * v3972)
   t33 = (v4052 ^ v4030)
   t34 = (v4063 * v4019)
   t35 = (v4059 ^ v4074)
   t36 = concat(0x0, ((v4133 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v4137)
   t38 = (v4160 ^ v4147)
   t39 = (v4162 * v4147)
   t40 = (v4173 >> 0x3c)
   t41 = (v4182 >> 0x20)
   t42 = (v4184 >> (zext<64>(extract<7:0>(v4175)) & 0x3f))
   t43 = (v4191 ^ v4169)
   t44 = (v4198 * v4147)
   t45 = (v4205 ^ v4116)
   t46 = concat(0x0, ((v4235 == 1) ? 0x1 : 0x0))
   t47 = (v3970 ^ v4243)
   t48 = (v4245 * v4243)
   t49 = (v4256 >> 0x3c)
   t50 = (v4265 >> 0x20)
   t51 = (v4267 >> (zext<64>(extract<7:0>(v4258)) & 0x3f))
   t52 = (v4274 ^ v4252)
   t53 = (v4281 * v4243)
   t54 = concat(extract<63:8>(v4292), (((v4133 == 1) ? 0x1 : 0x0) & ((v4235 == 1) ? 0x1 : 0x0)))
   t55 = concat(extract<63:8>(v4292), 0x0)
   t56 = (v4288 ^ v4116)
   t57 = concat(0x0, ((v4330 == 1) ? 0x1 : 0x0))
   t58 = (v4484 - v4482)
   t59 = (v4549 - v4482)
   t60 = (v4551 + v4542)
   t61 = (v4559 - v4507)
   t62 = (v4575 + v4567)
   t63 = (v4507 + v4482)
   t64 = zext<?>(v4646)
   t65 = zext<?>(v4653)
   t66 = zext<?>(v4656)
   t67 = zext<?>(v4664)
   t68 = zext<?>(v4675)
   t69 = zext<?>(v4721)
   t70 = zext<?>(v4724)
   t71 = zext<?>(v4743)
   t72 = zext<?>(v4751)
   t73 = zext<?>(v4759)
   t74 = (v4644 >> 0x1d)
   t75 = (v4774 >> 0x1d)
   t76 = zext<?>(v4783)
   t77 = zext<?>(v4786)
   t78 = concat(0x0, (((~(v4826) & ~(v4830)) == 1) ? 0x1 : 0x0))
   t79 = concat(0x0, (((~(v4843) & ~(v4847)) == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v4851)
   t81 = (v4868 >> 0x1c)
   t82 = zext<?>(v4877)
   t83 = zext<?>(v4885)
   t84 = zext<?>(v4888)
   t85 = zext<?>(v4896)
   t86 = zext<?>(v4905)
   t87 = zext<?>(v4916)
   t88 = zext<?>(v4926)
   t89 = concat(0x0, (((~(v4943) & ~(v4947)) == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v4951)
   t91 = zext<?>(v4960)
   t92 = zext<?>(v4971)
   t93 = (v4961 << 0x1d)
   t94 = (v4979 | v4760)
   t95 = (v4651 >> 0x3a)
   t96 = (v5020 >> 0x3a)
   t97 = concat(0x0, (((~(v5031) & ~(v5035)) == 1) ? 0x1 : 0x0))
   t98 = concat(extract<63:8>(v4852), ((v5044 == 1) ? 0x1 : 0x0))
   t99 = concat(0x0, ((((~(v4826) & ~(v4830)) == 1) ? 0x1 : 0x0) & ((v5044 == 1) ? 0x1 : 0x0)))
  t100 = concat(0x0, (((((~(v4826) & ~(v4830)) == 1) ? 0x1 : 0x0) & ((v5044 == 1) ? 0x1 : 0x0)) | (((~(v5031) & ~(v5035)) == 1) ? 0x1 : 0x0)))
  t101 = zext<?>(v5225)
  t102 = concat(extract<63:8>(v5226), ((v5239 == 1) ? 0x1 : 0x0))
  t103 = concat(extract<63:8>(v5243), (extract<7:0>(v5243) + (((((~(v4826) & ~(v4830)) == 1) ? 0x1 : 0x0) & ((v5044 == 1) ? 0x1 : 0x0)) | (((~(v5031) & ~(v5035)) == 1) ? 0x1 : 0x0))))
  t104 = zext<?>(v5259)
  t105 = zext<?>(v5267)
  t106 = concat(extract<63:8>(v5268), (extract<7:0>((v5251 + v5251)) | extract<7:0>(v5259)))
  t107 = (v5277 >> 0x39)
  t108 = concat(extract<63:8>(v5268), ((extract<7:0>((v5251 + v5251)) | extract<7:0>(v5259)) & extract<7:0>(v5279)))
  t109 = concat(0x0, ((((~(v4843) & ~(v4847)) == 1) ? 0x1 : 0x0) & ((v5239 == 1) ? 0x1 : 0x0)))
  t110 = concat(0x0, (((((~(v4843) & ~(v4847)) == 1) ? 0x1 : 0x0) & ((v5239 == 1) ? 0x1 : 0x0)) | (((~(v5064) & ~(v5068)) == 1) ? 0x1 : 0x0)))
  t111 = concat(extract<63:8>(v5226), (((~(v5309) & ~(v5313)) == 1) ? 0x1 : 0x0))
  t112 = concat(extract<63:8>(v5279), ((v5322 == 1) ? 0x1 : 0x0))
  t113 = concat(0x0, ((((~(v4943) & ~(v4947)) == 1) ? 0x1 : 0x0) & ((v5322 == 1) ? 0x1 : 0x0)))
  t114 = concat(0x0, (((((~(v4943) & ~(v4947)) == 1) ? 0x1 : 0x0) & ((v5322 == 1) ? 0x1 : 0x0)) | (((~(v5309) & ~(v5313)) == 1) ? 0x1 : 0x0)))
  t115 = concat(0x0, ((((((~(v4943) & ~(v4947)) == 1) ? 0x1 : 0x0) & ((v5322 == 1) ? 0x1 : 0x0)) | (((~(v5309) & ~(v5313)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>((v5251 + v5251)) | extract<7:0>(v5259)) & extract<7:0>(v5279))))
  t116 = concat(extract<63:8>(v5243), ((extract<7:0>(v5243) + (((((~(v4826) & ~(v4830)) == 1) ? 0x1 : 0x0) & ((v5044 == 1) ? 0x1 : 0x0)) | (((~(v5031) & ~(v5035)) == 1) ? 0x1 : 0x0))) + v5008))
  t117 = concat(extract<63:8>(v5243), (((extract<7:0>(v5243) + (((((~(v4826) & ~(v4830)) == 1) ? 0x1 : 0x0) & ((v5044 == 1) ? 0x1 : 0x0)) | (((~(v5031) & ~(v5035)) == 1) ? 0x1 : 0x0))) + v5008) + (((((~(v4843) & ~(v4847)) == 1) ? 0x1 : 0x0) & ((v5239 == 1) ? 0x1 : 0x0)) | (((~(v5064) & ~(v5068)) == 1) ? 0x1 : 0x0))))
  t118 = concat(extract<63:8>(v5243), ((((extract<7:0>(v5243) + (((((~(v4826) & ~(v4830)) == 1) ? 0x1 : 0x0) & ((v5044 == 1) ? 0x1 : 0x0)) | (((~(v5031) & ~(v5035)) == 1) ? 0x1 : 0x0))) + v5008) + (((((~(v4843) & ~(v4847)) == 1) ? 0x1 : 0x0) & ((v5239 == 1) ? 0x1 : 0x0)) | (((~(v5064) & ~(v5068)) == 1) ? 0x1 : 0x0))) - ((((((~(v4943) & ~(v4947)) == 1) ? 0x1 : 0x0) & ((v5322 == 1) ? 0x1 : 0x0)) | (((~(v5309) & ~(v5313)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>((v5251 + v5251)) | extract<7:0>(v5259)) & extract<7:0>(v5279)))))
  t119 = (v5372 & v4986)
  t120 = zext<?>(v5382)
  t121 = (v5383 << 0x3a)
  t122 = (v5374 + v5396)
  t123 = (v5415 + v5385)
  t124 = (v5494 - v5485)
  t125 = (v5504 + v5496)
  t126 = (v5531 - v5518)
  t127 = (v5547 + v5539)
  t128 = (v5506 - v5518)
  t129 = (v5485 + v5565)
  t130 = (v5567 + v5518)
  t131 = (v5696 - v5689)
  t132 = (v5706 + v5698)
  t133 = (v5731 - v5718)
  t134 = (v5747 + v5739)
  t135 = (v5708 - v5718)
  t136 = (v5689 + v5565)
  t137 = (v5765 + v5718)
  t138 = (v5920 - v5916)
  t139 = (v5922 - v5884)
  t140 = (v5930 - v5875)
  t141 = (v5938 + v5904)
  t142 = (v6844 - v6470)
  t143 = (v6842 ^ v7550)
  t144 = (v7552 * v7550)
  t145 = (v7563 >> 0x3c)
  t146 = (v7572 >> 0x20)
  t147 = (v7574 >> (zext<64>(extract<7:0>(v7565)) & 0x3f))
  t148 = (v7581 ^ v7559)
  t149 = (v7598 * v7550)
  t150 = (v7605 ^ v4116)
  t151 = (v7616 - v7428)
  t152 = (v7654 + v7646)
  t153 = (v7736 - v7738)
  t154 = (v7766 + v7738)
  t155 = (v7834 + v7842)
  t156 = (v7844 + v7852)
  t157 = (v7870 - v7858)
  t158 = (v7886 * v7842)
  t159 = (v7852 - v7858)
  t160 = (v7828 + v7892)
  t161 = (v7888 + v7908)
  t162 = (v7936 + v7928)
  t163 = (v7892 + v7844)
  t164 = (v7954 * v7842)
  t165 = (v7960 + v7908)
  t166 = (v7956 + v7908)
  t167 = (v7984 + v7858)
  t168 = (v8122 + v8114)
  t169 = (v8204 * v8206)
  t170 = (v8212 + v8220)
  t171 = (v8242 - v8234)
  t172 = (v8222 - v8256)
  t173 = (v8276 - v8234)
  t174 = (v8304 + v8302)
  t175 = (v8208 - v8234)
  t176 = (v8342 + v8220)
  t177 = (v8382 + v8374)
  t178 = (v8428 - v8421)
  t179 = (v8438 + v8430)
  t180 = (v8454 + v8448)
  t181 = zext<?>(v8863)
  t182 = concat(extract<63:8>(v8864), (((v4330 == 1) ? 0x1 : 0x0) & ((v4235 == 1) ? 0x1 : 0x0)))
  t183 = concat(extract<63:8>(v8864), 0x0)
  t184 = zext<?>(v8882)
  t185 = zext<?>(v8896)
  t186 = (v9306 + v9298)
  t187 = (v10882 ^ v10880)
  t188 = (v10884 * v10880)
  t189 = (v10895 >> 0x3c)
  t190 = (v10904 >> 0x20)
  t191 = (v10906 >> (zext<64>(extract<7:0>(v10897)) & 0x3f))
  t192 = (v10922 ^ v10920)
  t193 = (v10924 * v10920)
  t194 = (v10935 >> 0x3c)
  t195 = (v10944 >> 0x20)
  t196 = (v10946 >> (zext<64>(extract<7:0>(v10937)) & 0x3f))
  t197 = (v10913 ^ v10891)
  t198 = (v10960 * v10880)
  t199 = (v10953 ^ v10931)
  t200 = (v10971 * v10920)
  t201 = (v10978 ^ v10967)
  t202 = concat(0x0, ((v11042 == 1) ? 0x1 : 0x0))
  t203 = (v11055 ^ v11053)
  t204 = (v11057 * v11053)
  t205 = (v11068 >> 0x3c)
  t206 = (v11077 >> 0x20)
  t207 = (v11079 >> (zext<64>(extract<7:0>(v11070)) & 0x3f))
  t208 = (v11086 ^ v11064)
  t209 = (v11093 * v11053)
  t210 = (v11100 ^ v10967)
  t211 = concat(0x0, ((v11126 == 1) ? 0x1 : 0x0))
  t212 = (v11132 ^ v11130)
  t213 = (v11134 * v11130)
  t214 = (v11145 >> 0x3c)
  t215 = (v11154 >> 0x20)
  t216 = (v11156 >> (zext<64>(extract<7:0>(v11147)) & 0x3f))
  t217 = (v11163 ^ v11141)
  t218 = (v11170 * v11130)
  t219 = (v11177 ^ v10967)
  t220 = concat(0x0, ((v11196 == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v11202)
  t222 = (v9931 ^ v11230)
  t223 = (v11232 * v11230)
  t224 = (v11243 >> 0x3c)
  t225 = (v11252 >> 0x20)
  t226 = (v11254 >> (zext<64>(extract<7:0>(v11245)) & 0x3f))
  t227 = (v11261 ^ v11239)
  t228 = (v11268 * v11230)
  t229 = (v11275 ^ v10967)
  t230 = (v11315 + v11307)
  t231 = zext<?>(v12330)
  t232 = (v12351 >> 0x16)
  t233 = zext<?>(v12378)
  t234 = zext<?>(v12381)
  t235 = zext<?>(v12389)
  t236 = zext<?>(v12399)
  t237 = zext<?>(v12407)
  t238 = zext<?>(v12416)
  t239 = (v12424 >> 0x17)
  t240 = zext<?>(v12442)
  t241 = zext<?>(v12445)
  t242 = zext<?>(v12497)
  t243 = zext<?>(v12523)
  t244 = zext<?>(v12539)
  t245 = zext<?>(v12548)
  t246 = (v12540 << 0x17)
  t247 = (v12417 | v12556)
  t248 = (v12310 >> 0x2d)
  t249 = (v12595 >> 0x2e)
  t250 = concat(0x0, (((~(v12622) & ~(v12626)) == 1) ? 0x1 : 0x0))
  t251 = zext<?>(v12661)
  t252 = zext<?>(v12740)
  t253 = zext<?>(v12757)
  t254 = (v12774 & v12563)
  t255 = zext<?>(v12783)
  t256 = (v12784 << 0x2e)
  t257 = (v12776 | v12792)
  t258 = (v12853 - v12799)
  t259 = (v12851 >> 0x25)
  t260 = (v12863 + v12799)
  t261 = (v12889 & v12924)
  t262 = (v12879 & v12924)
  t263 = (v12940 & v12924)
  t264 = (v12881 + v12949)
  t265 = (v12891 >> 0x26)
  t266 = concat(0x0, (((~(v12982) & ~(v12986)) == 1) ? 0x1 : 0x0))
  t267 = zext<?>(v12990)
  t268 = (v12951 & v12924)
  t269 = zext<?>(v13014)
  t270 = zext<?>(v13057)
  t271 = zext<?>(v13066)
  t272 = (v13067 << 0x26)
  t273 = (v13075 | v12999)
  t274 = (v13089 * v13091)
  t275 = (v13091 - v13082)
  t276 = (v13132 - v13124)
  t277 = (v12799 - v13124)
  t278 = (v13290 + v13298)
  t279 = (v13349 * v13298)
  t280 = (v13351 + v13290)
  t281 = (v13445 * v13298)
  t282 = (v13447 + v13290)
  t283 = (v13562 - v9916)
  t284 = (v13564 - v10029)
  t285 = (v13588 + v13596)
  t286 = (v13751 - v13743)
  t287 = (v13761 + v13753)
  t288 = (v13093 - v13124)
  t289 = (v14403 + v11279)
  t290 = (v14846 * v14844)
  t291 = (v14852 >> 0x20)
  t292 = (v14861 >> 0x3c)
  t293 = (v14854 >> (zext<64>(extract<7:0>(v14863)) & 0x3f))
  t294 = (v14870 ^ v14848)
  t295 = (v14877 * v14844)
  t296 = (v14884 ^ v14834)
  t297 = (v14836 * v14888)
  t298 = -(v14921)
  t299 = (v14840 * v14888)
  t300 = -(v14937)
  t301 = (v14842 * v14888)
  t302 = (v14959 * v14888)
  t303 = (v14965 ^ v14834)
  t304 = (v14967 ^ v14961)
  t305 = -(v14953)
  t306 = (v14838 * v14888)
  t307 = (v15006 - v15002)
  t308 = extract<63:56>(v2059)
  t309 = extract<55:48>(v2059)
  t310 = extract<47:40>(v2059)
  t311 = extract<39:32>(v2059)
  t312 = extract<31:24>(v2059)
  t313 = extract<23:16>(v2059)
  t314 = extract<15:8>(v2059)
  t315 = extract<63:56>(v2050)
  t316 = extract<55:48>(v2050)
  t317 = extract<47:40>(v2050)
  t318 = extract<39:32>(v2050)
  t319 = extract<31:24>(v2050)
  t320 = extract<23:16>(v2050)
  t321 = extract<15:8>(v2050)
  t322 = extract<63:56>(v2056)
  t323 = extract<55:48>(v2056)
  t324 = extract<47:40>(v2056)
  t325 = extract<39:32>(v2056)
  t326 = extract<31:24>(v2056)
  t327 = extract<23:16>(v2056)
  t328 = extract<15:8>(v2056)
  t329 = extract<63:56>(v2048)
  t330 = extract<55:48>(v2048)
  t331 = extract<47:40>(v2048)
  t332 = extract<39:32>(v2048)
  t333 = extract<31:24>(v2048)
  t334 = extract<23:16>(v2048)
  t335 = extract<15:8>(v2048)
  t336 = extract<63:56>(v2049)
  t337 = extract<55:48>(v2049)
  t338 = extract<47:40>(v2049)
  t339 = extract<39:32>(v2049)
  t340 = extract<31:24>(v2049)
  t341 = extract<23:16>(v2049)
  t342 = extract<15:8>(v2049)
  t343 = extract<63:56>(v2055)
  t344 = extract<55:48>(v2055)
  t345 = extract<47:40>(v2055)
  t346 = extract<39:32>(v2055)
  t347 = extract<31:24>(v2055)
  t348 = extract<23:16>(v2055)
  t349 = extract<15:8>(v2055)
  t350 = extract<63:56>(v2054)
  t351 = extract<55:48>(v2054)
  t352 = extract<47:40>(v2054)
  t353 = extract<39:32>(v2054)
  t354 = extract<31:24>(v2054)
  t355 = extract<23:16>(v2054)
  t356 = extract<15:8>(v2054)
  t357 = extract<63:56>(v2051)
  t358 = extract<55:48>(v2051)
  t359 = extract<47:40>(v2051)
  t360 = extract<39:32>(v2051)
  t361 = extract<31:24>(v2051)
  t362 = extract<23:16>(v2051)
  t363 = extract<15:8>(v2051)
  t364 = extract<63:56>(v2247)
  t365 = extract<55:48>(v2247)
  t366 = extract<47:40>(v2247)
  t367 = extract<39:32>(v2247)
  t368 = extract<31:24>(v2247)
  t369 = extract<23:16>(v2247)
  t370 = extract<15:8>(v2247)
  t371 = extract<63:56>(v2058)
  t372 = extract<55:48>(v2058)
  t373 = extract<47:40>(v2058)
  t374 = extract<39:32>(v2058)
  t375 = extract<31:24>(v2058)
  t376 = extract<23:16>(v2058)
  t377 = extract<15:8>(v2058)
  t378 = extract<63:56>(v2053)
  t379 = extract<55:48>(v2053)
  t380 = extract<47:40>(v2053)
  t381 = extract<39:32>(v2053)
  t382 = extract<31:24>(v2053)
  t383 = extract<23:16>(v2053)
  t384 = extract<15:8>(v2053)
  t385 = extract<63:56>(v2057)
  t386 = extract<55:48>(v2057)
  t387 = extract<47:40>(v2057)
  t388 = extract<39:32>(v2057)
  t389 = extract<31:24>(v2057)
  t390 = extract<23:16>(v2057)
  t391 = extract<15:8>(v2057)
  t392 = extract<63:56>(v2805)
  t393 = extract<55:48>(v2805)
  t394 = extract<47:40>(v2805)
  t395 = extract<39:32>(v2805)
  t396 = extract<31:24>(v2805)
  t397 = extract<23:16>(v2805)
  t398 = extract<15:8>(v2805)
  t399 = extract<63:56>(v2822)
  t400 = extract<55:48>(v2822)
  t401 = extract<47:40>(v2822)
  t402 = extract<39:32>(v2822)
  t403 = extract<31:24>(v2822)
  t404 = extract<23:16>(v2822)
  t405 = extract<15:8>(v2822)
  t406 = (v3008 - v2992)
  t407 = (extract<31:0>(v3022) + zext<?>(v3065))
  t408 = extract<31:0>((v3056 + (v3072 * 0x2)))
  t409 = (v3080 & extract<31:0>(v3047))
  t410 = (v3015 - v3001)
  t411 = ((v3071 + extract<31:0>(v3040)) + zext<?>(v3093))
  t412 = (v3015 - v3108)
  t413 = (v3099 - (v3083 + zext<?>(v3117)))
  t414 = extract<63:56>(v3139)
  t415 = extract<55:48>(v3139)
  t416 = extract<47:40>(v3139)
  t417 = extract<39:32>(v3139)
  t418 = extract<31:24>(v3139)
  t419 = extract<23:16>(v3139)
  t420 = extract<15:8>(v3139)
  t421 = (v4109 - v4118)
  t422 = extract<31:0>(v4135)
  t423 = extract<63:56>(v3970)
  t424 = extract<55:48>(v3970)
  t425 = extract<47:40>(v3970)
  t426 = extract<39:32>(v3970)
  t427 = extract<31:24>(v3970)
  t428 = extract<23:16>(v3970)
  t429 = extract<15:8>(v3970)
  t430 = extract<63:56>(v4116)
  t431 = extract<55:48>(v4116)
  t432 = extract<47:40>(v4116)
  t433 = extract<39:32>(v4116)
  t434 = extract<31:24>(v4116)
  t435 = extract<23:16>(v4116)
  t436 = extract<15:8>(v4116)
  t437 = (v4209 - v4227)
  t438 = ((v4235 == 1) ? 0x1 : 0x0)
  t439 = (v4308 - v4315)
  t440 = ((v4330 == 1) ? 0x1 : 0x0)
  t441 = extract<31:0>(v4332)
  t442 = extract<63:56>(v4482)
  t443 = extract<55:48>(v4482)
  t444 = extract<47:40>(v4482)
  t445 = extract<39:32>(v4482)
  t446 = extract<31:24>(v4482)
  t447 = extract<23:16>(v4482)
  t448 = extract<15:8>(v4482)
  t449 = extract<63:56>(v4486)
  t450 = extract<55:48>(v4486)
  t451 = extract<47:40>(v4486)
  t452 = extract<39:32>(v4486)
  t453 = extract<31:24>(v4486)
  t454 = extract<23:16>(v4486)
  t455 = extract<15:8>(v4486)
  t456 = extract<63:56>(v4591)
  t457 = extract<55:48>(v4591)
  t458 = extract<47:40>(v4591)
  t459 = extract<39:32>(v4591)
  t460 = extract<31:24>(v4591)
  t461 = extract<23:16>(v4591)
  t462 = extract<15:8>(v4591)
  t463 = extract<31:0>(v4644)
  t464 = extract<31:0>((v4647 + v4651))
  t465 = (v4646 & extract<31:0>(v4651))
  t466 = (v4656 + v4656)
  t467 = (v4653 - v4664)
  t468 = extract<31:0>(v4651)
  t469 = (v4721 & 0x1fffffff)
  t470 = (v4646 & 0x1fffffff)
  t471 = (v4653 & 0x1fffffff)
  t472 = (v4675 & 0x1fffffff)
  t473 = extract<31:0>(v4776)
  t474 = (v4783 & 0x1fffffff)
  t475 = extract<31:24>(v4786)
  t476 = extract<23:16>(v4786)
  t477 = extract<15:8>(v4786)
  t478 = -(v4743)
  t479 = (v4724 - v4751)
  t480 = (extract<31:0>(v4767) + extract<31:0>(v4832))
  t481 = (v4743 >> 0x1c)
  t482 = extract<31:0>((v4878 + (v4860 * 0x2)))
  t483 = (v4885 & extract<31:0>(v4870))
  t484 = (extract<31:0>(v4776) + extract<31:0>(v4849))
  t485 = (v4896 + v4851)
  t486 = (v4905 & 0x1fffffff)
  t487 = (v4851 & 0x1fffffff)
  t488 = (v4759 - v4751)
  t489 = (v4888 + extract<31:0>(v4949))
  t490 = (v4905 - v4951)
  t491 = (v4960 & 0x1fffffff)
  t492 = extract<63:56>(v4993)
  t493 = extract<55:48>(v4993)
  t494 = extract<47:40>(v4993)
  t495 = extract<39:32>(v4993)
  t496 = extract<31:24>(v4993)
  t497 = extract<23:16>(v4993)
  t498 = extract<15:8>(v4993)
  t499 = -(v4926)
  t500 = (v4786 - v4916)
  t501 = extract<63:56>(v5091)
  t502 = extract<55:48>(v5091)
  t503 = extract<47:40>(v5091)
  t504 = extract<39:32>(v5091)
  t505 = extract<31:24>(v5091)
  t506 = extract<23:16>(v5091)
  t507 = extract<15:8>(v5091)
  t508 = extract<63:56>(v5104)
  t509 = extract<55:48>(v5104)
  t510 = extract<47:40>(v5104)
  t511 = extract<39:32>(v5104)
  t512 = extract<31:24>(v5104)
  t513 = extract<23:16>(v5104)
  t514 = extract<15:8>(v5104)
  t515 = extract<63:56>(v5117)
  t516 = extract<55:48>(v5117)
  t517 = extract<47:40>(v5117)
  t518 = extract<39:32>(v5117)
  t519 = extract<31:24>(v5117)
  t520 = extract<23:16>(v5117)
  t521 = extract<15:8>(v5117)
  t522 = extract<63:56>(v5143)
  t523 = extract<55:48>(v5143)
  t524 = extract<47:40>(v5143)
  t525 = extract<39:32>(v5143)
  t526 = extract<31:24>(v5143)
  t527 = extract<23:16>(v5143)
  t528 = extract<15:8>(v5143)
  t529 = extract<63:56>(v5169)
  t530 = extract<55:48>(v5169)
  t531 = extract<47:40>(v5169)
  t532 = extract<39:32>(v5169)
  t533 = extract<31:24>(v5169)
  t534 = extract<23:16>(v5169)
  t535 = extract<15:8>(v5169)
  t536 = extract<63:56>(v5212)
  t537 = extract<55:48>(v5212)
  t538 = extract<47:40>(v5212)
  t539 = extract<39:32>(v5212)
  t540 = extract<31:24>(v5212)
  t541 = extract<23:16>(v5212)
  t542 = extract<15:8>(v5212)
  t543 = (v4851 + extract<31:0>(v4849))
  t544 = (v5225 & 0x1fffffff)
  t545 = (v4926 >> 0x1c)
  t546 = extract<31:0>((v5251 + v5251))
  t547 = (v4971 - v4916)
  t548 = (v4951 & 0x1fffffff)
  t549 = ((((extract<7:0>(v5243) + (((((~(v4826) & ~(v4830)) == 1) ? 0x1 : 0x0) & ((v5044 == 1) ? 0x1 : 0x0)) | (((~(v5031) & ~(v5035)) == 1) ? 0x1 : 0x0))) + v5008) + (((((~(v4843) & ~(v4847)) == 1) ? 0x1 : 0x0) & ((v5239 == 1) ? 0x1 : 0x0)) | (((~(v5064) & ~(v5068)) == 1) ? 0x1 : 0x0))) - ((((((~(v4943) & ~(v4947)) == 1) ? 0x1 : 0x0) & ((v5322 == 1) ? 0x1 : 0x0)) | (((~(v5309) & ~(v5313)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>((v5251 + v5251)) | extract<7:0>(v5259)) & extract<7:0>(v5279))))
  t550 = zext<?>(v5381)
  t551 = extract<63:56>(v7778)
  t552 = extract<55:48>(v7778)
  t553 = extract<47:40>(v7778)
  t554 = extract<39:32>(v7778)
  t555 = extract<31:24>(v7778)
  t556 = extract<23:16>(v7778)
  t557 = extract<15:8>(v7778)
  t558 = extract<63:56>(v8138)
  t559 = extract<55:48>(v8138)
  t560 = extract<47:40>(v8138)
  t561 = extract<39:32>(v8138)
  t562 = extract<31:24>(v8138)
  t563 = extract<23:16>(v8138)
  t564 = extract<15:8>(v8138)
  t565 = extract<63:56>(v8398)
  t566 = extract<55:48>(v8398)
  t567 = extract<47:40>(v8398)
  t568 = extract<39:32>(v8398)
  t569 = extract<31:24>(v8398)
  t570 = extract<23:16>(v8398)
  t571 = extract<15:8>(v8398)
  t572 = extract<63:56>(v8462)
  t573 = extract<55:48>(v8462)
  t574 = extract<47:40>(v8462)
  t575 = extract<39:32>(v8462)
  t576 = extract<31:24>(v8462)
  t577 = extract<23:16>(v8462)
  t578 = extract<15:8>(v8462)
  t579 = extract<31:0>(v8875)
  t580 = extract<63:56>(v9561)
  t581 = extract<55:48>(v9561)
  t582 = extract<47:40>(v9561)
  t583 = extract<39:32>(v9561)
  t584 = extract<31:24>(v9561)
  t585 = extract<23:16>(v9561)
  t586 = extract<15:8>(v9561)
  t587 = extract<63:56>(v9850)
  t588 = extract<55:48>(v9850)
  t589 = extract<47:40>(v9850)
  t590 = extract<39:32>(v9850)
  t591 = extract<31:24>(v9850)
  t592 = extract<23:16>(v9850)
  t593 = extract<15:8>(v9850)
  t594 = extract<63:56>(v9877)
  t595 = extract<55:48>(v9877)
  t596 = extract<47:40>(v9877)
  t597 = extract<39:32>(v9877)
  t598 = extract<31:24>(v9877)
  t599 = extract<23:16>(v9877)
  t600 = extract<15:8>(v9877)
  t601 = extract<63:56>(v9890)
  t602 = extract<55:48>(v9890)
  t603 = extract<47:40>(v9890)
  t604 = extract<39:32>(v9890)
  t605 = extract<31:24>(v9890)
  t606 = extract<23:16>(v9890)
  t607 = extract<15:8>(v9890)
  t608 = extract<63:56>(v9903)
  t609 = extract<55:48>(v9903)
  t610 = extract<47:40>(v9903)
  t611 = extract<39:32>(v9903)
  t612 = extract<31:24>(v9903)
  t613 = extract<23:16>(v9903)
  t614 = extract<15:8>(v9903)
  t615 = extract<63:56>(v9918)
  t616 = extract<55:48>(v9918)
  t617 = extract<47:40>(v9918)
  t618 = extract<39:32>(v9918)
  t619 = extract<31:24>(v9918)
  t620 = extract<23:16>(v9918)
  t621 = extract<15:8>(v9918)
  t622 = extract<63:56>(v9933)
  t623 = extract<55:48>(v9933)
  t624 = extract<47:40>(v9933)
  t625 = extract<39:32>(v9933)
  t626 = extract<31:24>(v9933)
  t627 = extract<23:16>(v9933)
  t628 = extract<15:8>(v9933)
  t629 = extract<63:56>(v9931)
  t630 = extract<55:48>(v9931)
  t631 = extract<47:40>(v9931)
  t632 = extract<39:32>(v9931)
  t633 = extract<31:24>(v9931)
  t634 = extract<23:16>(v9931)
  t635 = extract<15:8>(v9931)
  t636 = (v11020 - v11027)
  t637 = (v11104 - v11111)
  t638 = (v11181 - v11188)
  t639 = (extract<31:0>(v11200) & extract<31:0>(v11128))
  t640 = extract<63:56>(v11279)
  t641 = extract<55:48>(v11279)
  t642 = extract<47:40>(v11279)
  t643 = extract<39:32>(v11279)
  t644 = extract<31:24>(v11279)
  t645 = extract<23:16>(v11279)
  t646 = extract<15:8>(v11279)
  t647 = extract<31:0>(v12310)
  t648 = (v12378 & 0x7fffff)
  t649 = (v12330 & 0x7fffff)
  t650 = (v12330 + 0x268be2)
  t651 = (v12407 & 0x7fffff)
  t652 = extract<31:0>(v12426)
  t653 = (extract<31:0>(v12426) & 0x7fffff)
  t654 = (v12442 & 0x7fffff)
  t655 = (v12416 - v12399)
  t656 = ((v12442 + 0x75d577) + zext<?>(v12533))
  t657 = (0x7fffff & v12539)
  t658 = (v12445 - v12497)
  t659 = extract<31:0>(v12628)
  t660 = extract<31:0>(v12597)
  t661 = (v12548 - v12523)
  t662 = ((v12740 + v12661) + zext<?>(v12751))
  t663 = (v12757 + 0x1e2ed)
  t664 = (v12926 - v12933)
  t665 = extract<31:0>(v12966)
  t666 = (v12999 - v12949)
  t667 = ((v12990 + extract<31:0>(v12988)) + zext<?>(v13008))
  t668 = (v12933 - v12942)
  t669 = extract<63:56>(v12916)
  t670 = extract<55:48>(v12916)
  t671 = extract<47:40>(v12916)
  t672 = extract<39:32>(v12916)
  t673 = extract<31:24>(v12916)
  t674 = extract<23:16>(v12916)
  t675 = extract<15:8>(v12916)
  t676 = (v13014 - zext<?>(v13025))
  t677 = (v13057 + 0x1e2edeb)
  t678 = extract<63:56>(v13228)
  t679 = extract<55:48>(v13228)
  t680 = extract<47:40>(v13228)
  t681 = extract<39:32>(v13228)
  t682 = extract<31:24>(v13228)
  t683 = extract<23:16>(v13228)
  t684 = extract<15:8>(v13228)
  t685 = extract<63:56>(v13930)
  t686 = extract<55:48>(v13930)
  t687 = extract<47:40>(v13930)
  t688 = extract<39:32>(v13930)
  t689 = extract<31:24>(v13930)
  t690 = extract<23:16>(v13930)
  t691 = extract<15:8>(v13930)
  t692 = extract<63:56>(v14411)
  t693 = extract<55:48>(v14411)
  t694 = extract<47:40>(v14411)
  t695 = extract<39:32>(v14411)
  t696 = extract<31:24>(v14411)
  t697 = extract<23:16>(v14411)
  t698 = extract<15:8>(v14411)
  t699 = extract<63:56>(v14656)
  t700 = extract<55:48>(v14656)
  t701 = extract<47:40>(v14656)
  t702 = extract<39:32>(v14656)
  t703 = extract<31:24>(v14656)
  t704 = extract<23:16>(v14656)
  t705 = extract<15:8>(v14656)
  t706 = extract<63:56>(v14660)
  t707 = extract<55:48>(v14660)
  t708 = extract<47:40>(v14660)
  t709 = extract<39:32>(v14660)
  t710 = extract<31:24>(v14660)
  t711 = extract<23:16>(v14660)
  t712 = extract<15:8>(v14660)
  t713 = extract<63:56>(v14680)
  t714 = extract<55:48>(v14680)
  t715 = extract<47:40>(v14680)
  t716 = extract<39:32>(v14680)
  t717 = extract<31:24>(v14680)
  t718 = extract<23:16>(v14680)
  t719 = extract<15:8>(v14680)
  t720 = extract<63:56>(v14676)
  t721 = extract<55:48>(v14676)
  t722 = extract<47:40>(v14676)
  t723 = extract<39:32>(v14676)
  t724 = extract<31:24>(v14676)
  t725 = extract<23:16>(v14676)
  t726 = extract<15:8>(v14676)
  t727 = extract<63:56>(v14634)
  t728 = extract<55:48>(v14634)
  t729 = extract<47:40>(v14634)
  t730 = extract<39:32>(v14634)
  t731 = extract<31:24>(v14634)
  t732 = extract<23:16>(v14634)
  t733 = extract<15:8>(v14634)
  t734 = extract<63:56>(v14690)
  t735 = extract<55:48>(v14690)
  t736 = extract<47:40>(v14690)
  t737 = extract<39:32>(v14690)
  t738 = extract<31:24>(v14690)
  t739 = extract<23:16>(v14690)
  t740 = extract<15:8>(v14690)
  t741 = extract<63:56>(v14668)
  t742 = extract<55:48>(v14668)
  t743 = extract<47:40>(v14668)
  t744 = extract<39:32>(v14668)
  t745 = extract<31:24>(v14668)
  t746 = extract<23:16>(v14668)
  t747 = extract<15:8>(v14668)
  t748 = extract<63:56>(v14640)
  t749 = extract<55:48>(v14640)
  t750 = extract<47:40>(v14640)
  t751 = extract<39:32>(v14640)
  t752 = extract<31:24>(v14640)
  t753 = extract<23:16>(v14640)
  t754 = extract<15:8>(v14640)
  t755 = extract<63:56>(v14953)
  t756 = extract<55:48>(v14953)
  t757 = extract<47:40>(v14953)
  t758 = extract<39:32>(v14953)
  t759 = extract<31:24>(v14953)
  t760 = extract<23:16>(v14953)
  t761 = extract<15:8>(v14953)
  t762 = extract<63:56>(v15002)
  t763 = extract<55:48>(v15002)
  t764 = extract<47:40>(v15002)
  t765 = extract<39:32>(v15002)
  t766 = extract<31:24>(v15002)
  t767 = extract<23:16>(v15002)
  t768 = extract<15:8>(v15002)
  t769 = extract<63:56>(v14974)
  t770 = extract<55:48>(v14974)
  t771 = extract<47:40>(v14974)
  t772 = extract<39:32>(v14974)
  t773 = extract<31:24>(v14974)
  t774 = extract<23:16>(v14974)
  t775 = extract<15:8>(v14974)
  t776 = extract<7:0>(v15019)
  t777 = (0x2 * extract<7:0>(v15019))
  t778 = (0x3 * extract<7:0>(v15019))
  t779 = (0x4 * extract<7:0>(v15019))
  t780 = (0x5 * extract<7:0>(v15019))
  t781 = (0x6 * extract<7:0>(v15019))
  t782 = (0x7 * extract<7:0>(v15019))
  t783 = (0x8 * extract<7:0>(v15019))
  t784 = (0x9 * extract<7:0>(v15019))
  t785 = (0xa * extract<7:0>(v15019))
  t786 = (0xb * extract<7:0>(v15019))
  t787 = (0xc * extract<7:0>(v15019))
  t788 = (0xd * extract<7:0>(v15019))
  t789 = (0xe * extract<7:0>(v15019))
  t790 = (0xf * extract<7:0>(v15019))
  t791 = (0x10 * extract<7:0>(v15019))
  t792 = (0x11 * extract<7:0>(v15019))
  t793 = (0x12 * extract<7:0>(v15019))
  t794 = (0x13 * extract<7:0>(v15019))
  t795 = (0x14 * extract<7:0>(v15019))
  t796 = (0x15 * extract<7:0>(v15019))
  t797 = (0x16 * extract<7:0>(v15019))
  t798 = (0x17 * extract<7:0>(v15019))
  t799 = (0x18 * extract<7:0>(v15019))
  t800 = (0x19 * extract<7:0>(v15019))
  t801 = (0x1a * extract<7:0>(v15019))
  t802 = (0x1b * extract<7:0>(v15019))
  t803 = (0x1c * extract<7:0>(v15019))
  t804 = (0x1d * extract<7:0>(v15019))
  t805 = (0x1e * extract<7:0>(v15019))
  t806 = (0x1f * extract<7:0>(v15019))
  t807 = (0x20 * extract<7:0>(v15019))
  t808 = (0x21 * extract<7:0>(v15019))
  t809 = (0x22 * extract<7:0>(v15019))
  t810 = (0x23 * extract<7:0>(v15019))
  t811 = (0x24 * extract<7:0>(v15019))
  t812 = (0x25 * extract<7:0>(v15019))
  t813 = (0x26 * extract<7:0>(v15019))
  t814 = (0x27 * extract<7:0>(v15019))
  t815 = (0x28 * extract<7:0>(v15019))
  t816 = (0x29 * extract<7:0>(v15019))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ce2e9d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180adf2aa: mov rbp, rsp
    rbp = v2770;

    // 0x180adf2b4: mov rax, r12
    rax = v2673;

    // 0x180adf2bb: mov rbx, qword ptr [r12 + 8]
    rbx = v2059;

    // 0x180adf2c0: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x180adf2cc: mov r12, qword ptr [r12 + 0x170]
    r12 = v2411;

    // 0x180adf2d4: mov r10, qword ptr [rax + 0x178]
    r10 = v2057;

    // 0x180adf2db: mov r13, qword ptr [rax + 0x198]
    r13 = v2731;

    // 0x180adf334: imul rdx, rsi
    rdx = v2904;

    // 0x180adf342: lea rdx, [r10 + r12]
    rdx = v2822;

    // 0x180adf346: mov rsi, rdx
    rsi = v2935;

    // 0x180adf349: lea rax, [rdx + rbx]
    rax = t1;

    // 0x180adf34d: and rdx, rbx
    rdx = t2;

    // 0x180adf354: add rdx, rdx
    rdx = t3;

    // 0x180adf357: mov rcx, rax
    rcx = v2939;

    // 0x180adf35a: sub rax, rdx
    rax = t4;

    // 0x180adf36b: mov rdi, r10
    rdi = v2822;

    // 0x180adf36e: and rdi, rdx
    rdi = t5;

    // 0x180adf371: mov r8, rbx
    r8 = v2805;

    // 0x180adf374: and r8, rdx
    r8 = t6;

    // 0x180adf377: and rsi, rdx
    rsi = t7;

    // 0x180adf37a: and rcx, rdx
    rcx = t8;

    // 0x180adf37d: shr r10, 0x23
    r10 = t9;

    // 0x180adf381: mov r15, r12
    r15 = v2820;

    // 0x180adf388: mov r11, rbx
    r11 = v2805;

    // 0x180adf38b: shr r11, 0x23
    r11 = t10;

    // 0x180adf38f: shr rbx, 0x22
    rbx = t11;

    // 0x180adf393: mov r14, rsi
    r14 = v3008;

    // 0x180adf396: shr r14, 0x22
    r14 = t12;

    // 0x180adf39d: adc r15d, r10d
    r15 = t13;

    // 0x180adf3a0: lea esi, [r14 + r15*2]
    rsi = t14;

    // 0x180adf3a4: and esi, ebx
    rsi = t15;

    // 0x180adf3a9: adc r15d, r11d
    r15 = t16;

    // 0x180adf3ac: and rax, rdx
    rax = t17;

    // 0x180adf3b2: sbb r15d, esi
    r15 = t18;

    // 0x180adf3b5: shl r15, 0x23
    r15 = t19;

    // 0x180adf3b9: or r15, rax
    r15 = t20;

    // 0x180adf3d2: mov r15, rcx
    r15 = v3174;

    // 0x180adf3f5: mov rdx, r12
    rdx = v2820;

    // 0x180adf3f8: xor rdx, rax
    rdx = v3208;

    // 0x180adf3ff: mov rcx, rdx
    rcx = v3219;

    // 0x180adf406: mov r11, rdx
    r11 = v3219;

    // 0x180adf41d: mov rdi, r12
    rdi = v2820;

    // 0x180adf420: xor rdi, rdx
    rdi = v3255;

    // 0x180adf427: mov rcx, rdi
    rcx = v3266;

    // 0x180adf42e: mov rsi, rdi
    rsi = v3266;

    // 0x180adf44d: mov rdi, r12
    rdi = v2820;

    // 0x180adf450: xor rdi, rdx
    rdi = v3310;

    // 0x180adf457: mov rcx, rdi
    rcx = v3321;

    // 0x180adf45e: mov rax, rdi
    rax = v3321;

    // 0x180adf475: mov r8, r12
    r8 = v2820;

    // 0x180adf478: xor r8, rdi
    r8 = v3357;

    // 0x180adf47f: mov rcx, r8
    rcx = v3368;

    // 0x180adf486: mov r10, r8
    r10 = v3368;

    // 0x180adf516: mov rdi, r12
    rdi = v2820;

    // 0x180adf519: xor rdi, rsi
    rdi = v3586;

    // 0x180adf520: mov rcx, rdi
    rcx = v3597;

    // 0x180adf527: mov r8, rdi
    r8 = v3597;

    // 0x180adf538: mov r10, r8
    r10 = v3633;

    // 0x180adf545: mov rdi, r12
    rdi = v2820;

    // 0x180adf548: mov rbx, r12
    rbx = v2820;

    // 0x180adf54b: xor rdi, rsi
    rdi = v3639;

    // 0x180adf552: mov rcx, rdi
    rcx = v3652;

    // 0x180adf559: mov r8, rdi
    r8 = v3652;

    // 0x180adf56a: mov rdx, r13
    rdx = v2824;

    // 0x180adf574: mov rax, r15
    rax = v3176;

    // 0x180adf584: mov r14, r10
    r14 = v3637;

    // 0x180adf5a6: mov r8, rbx
    r8 = v3643;

    // 0x180adf5ad: xor r8, rdi
    r8 = v3752;

    // 0x180adf5b4: mov rcx, r8
    rcx = v3774;

    // 0x180adf5bb: mov r10, r8
    r10 = v3774;

    // 0x180adf5cf: mov r15, r14
    r15 = v3734;

    // 0x180adf5ec: mov r14, rdi
    r14 = v3851;

    // 0x180adf600: mov r8, rbx
    r8 = v3643;

    // 0x180adf603: xor r8, rdi
    r8 = v3866;

    // 0x180adf60a: mov rcx, r8
    rcx = v3877;

    // 0x180adf611: mov r10, r8
    r10 = v3877;

    // 0x180adf64c: mov rax, qword ptr [rbp - 0x28]
    rax = v2673;

    // 0x180adf650: mov rax, qword ptr [rax + 0x120]
    rax = v2058;

    // 0x180adf661: mov r11, rax
    r11 = v3970;

    // 0x180adf664: xor r11, r10
    r11 = t21;

    // 0x180adf667: imul r11, r10
    r11 = t22;

    // 0x180adf66b: mov rcx, r11
    rcx = v3983;

    // 0x180adf66e: shr rcx, 0x3c
    rcx = t23;

    // 0x180adf672: mov r8, r11
    r8 = v3983;

    // 0x180adf675: shr r8, 0x20
    r8 = t24;

    // 0x180adf679: shr r8, cl
    r8 = t25;

    // 0x180adf67c: xor r8, r11
    r8 = t26;

    // 0x180adf689: mov r14, rax
    r14 = v3970;

    // 0x180adf68c: xor r14, r11
    r14 = t27;

    // 0x180adf68f: imul r14, r11
    r14 = t28;

    // 0x180adf693: mov rcx, r14
    rcx = v4030;

    // 0x180adf696: shr rcx, 0x3c
    rcx = t29;

    // 0x180adf69a: mov r13, r14
    r13 = v4030;

    // 0x180adf69d: shr r13, 0x20
    r13 = t30;

    // 0x180adf6a1: shr r13, cl
    r13 = t31;

    // 0x180adf6a4: imul r8, r10
    r8 = t32;

    // 0x180adf6a8: xor r13, r14
    r13 = t33;

    // 0x180adf6ab: imul r13, r11
    r13 = t34;

    // 0x180adf6af: mov r10, r13
    r10 = v4070;

    // 0x180adf6b9: mov r13, rcx
    r13 = v4078;

    // 0x180adf6c3: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3195;

    // 0x180adf6cc: xor r8, r10
    r8 = t35;

    // 0x180adf6cf: mov rdx, r10
    rdx = v4074;

    // 0x180adf6e2: sete r10b
    r10 = t36;

    // 0x180adf6e6: mov r14d, r10d
    r14 = t37;

    // 0x180adf701: mov r10, rax
    r10 = v3970;

    // 0x180adf704: xor r10, r8
    r10 = t38;

    // 0x180adf707: imul r10, r8
    r10 = t39;

    // 0x180adf70b: mov rcx, r10
    rcx = v4169;

    // 0x180adf70e: shr rcx, 0x3c
    rcx = t40;

    // 0x180adf712: mov r11, r10
    r11 = v4169;

    // 0x180adf715: shr r11, 0x20
    r11 = t41;

    // 0x180adf719: shr r11, cl
    r11 = t42;

    // 0x180adf71c: xor r11, r10
    r11 = t43;

    // 0x180adf71f: imul r11, r8
    r11 = t44;

    // 0x180adf723: xor r11, rdx
    r11 = t45;

    // 0x180adf73a: sete r15b
    r15 = t46;

    // 0x180adf74c: xor rax, r8
    rax = t47;

    // 0x180adf74f: imul rax, r8
    rax = t48;

    // 0x180adf753: mov rcx, rax
    rcx = v4252;

    // 0x180adf756: shr rcx, 0x3c
    rcx = t49;

    // 0x180adf75a: mov r11, rax
    r11 = v4252;

    // 0x180adf75d: shr r11, 0x20
    r11 = t50;

    // 0x180adf761: shr r11, cl
    r11 = t51;

    // 0x180adf764: xor r11, rax
    r11 = t52;

    // 0x180adf767: imul r11, r8
    r11 = t53;

    // 0x180adf76b: mov ecx, r14d
    rcx = t37;

    // 0x180adf76e: and cl, r15b
    rcx = t54;

    // 0x180adf771: and cl, bl
    rcx = t55;

    // 0x180adf773: xor r11, rdx
    r11 = t56;

    // 0x180adf786: sete r10b
    r10 = t57;

    // 0x180adf79c: or r9, rax
    r9 = v4341;

    // 0x180adf79f: or r9, qword ptr [rbp - 0x10]
    r9 = v3573;

    // 0x180adf7a7: or r9, qword ptr [rbp - 0x58]
    r9 = v4368;

    // 0x180adf7bd: mov rdx, rcx
    rdx = v4384;

    // 0x180adf7c0: or rdx, rax
    rdx = v4402;

    // 0x180adf7ca: or r9, r13
    r9 = v4375;

    // 0x180adf7cd: or r9, rdx
    r9 = v4435;

    // 0x180adf7da: imul rax, r9
    rax = v4449;

    // 0x180adf7eb: mov rax, qword ptr [rbp - 0x28]
    rax = v2673;

    // 0x180adf7fe: mov rsi, qword ptr [rax + 0xa0]
    rsi = v2055;

    // 0x180adf80c: sub rdx, rsi
    rdx = t58;

    // 0x180adf813: mov rax, qword ptr [rbp - 0x80]
    rax = v2871;

    // 0x180adf817: imul rax, rdx
    rax = v4486;

    // 0x180adf81b: mov rdi, rdx
    rdi = v4486;

    // 0x180adf82c: mov r8, qword ptr [rbp - 0x68]
    r8 = v2824;

    // 0x180adf847: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2807;

    // 0x180adf84e: sub rdx, rsi
    rdx = t59;

    // 0x180adf851: add rdx, rcx
    rdx = t60;

    // 0x180adf854: sub rdx, rax
    rdx = t61;

    // 0x180adf861: add rcx, rdx
    rcx = t62;

    // 0x180adf86c: lea rdx, [rax + rsi]
    rdx = t63;

    // 0x180adf870: add rdx, rcx
    rdx = v4589;

    // 0x180adf88e: sub rdi, rcx
    rdi = v4624;

    // 0x180adf891: mov rsi, rdi
    rsi = v4632;

    // 0x180adf894: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3643;

    // 0x180adf898: mov r11, qword ptr [rbp - 0x50]
    r11 = v2822;

    // 0x180adf89c: lea eax, [r11 + rdx]
    rax = t64;

    // 0x180adf8a0: mov ecx, eax
    rcx = t64;

    // 0x180adf8a2: mov r14, qword ptr [rbp - 0x48]
    r14 = v2805;

    // 0x180adf8a6: lea r9d, [rax + r14]
    r9 = t65;

    // 0x180adf8aa: and eax, r14d
    rax = t66;

    // 0x180adf8ad: add eax, eax
    rax = t67;

    // 0x180adf8af: mov r15d, r9d
    r15 = t65;

    // 0x180adf8b2: sub r9d, eax
    r9 = t68;

    // 0x180adf8da: mov esi, r14d
    rsi = t69;

    // 0x180adf8dd: and esi, r8d
    rsi = t70;

    // 0x180adf8e2: mov rax, rdx
    rax = v4642;

    // 0x180adf8e8: and ecx, r8d
    rcx = t71;

    // 0x180adf8eb: and r15d, r8d
    r15 = t72;

    // 0x180adf8ee: and r9d, r8d
    r9 = t73;

    // 0x180adf8f1: shr r11, 0x1d
    r11 = t74;

    // 0x180adf8f5: mov rdx, r14
    rdx = v4651;

    // 0x180adf8f8: shr rdx, 0x1d
    rdx = t75;

    // 0x180adf8fc: mov edi, edx
    rdi = t76;

    // 0x180adf8fe: and edi, r8d
    rdi = t77;

    // 0x180adf912: seta dil
    rdi = t78;

    // 0x180adf91b: seta bl
    rbx = t79;

    // 0x180adf91e: add r11d, edi
    r11 = t80;

    // 0x180adf921: add eax, r11d
    rax = t80;

    // 0x180adf924: mov rsi, r14
    rsi = v4651;

    // 0x180adf927: shr rsi, 0x1c
    rsi = t81;

    // 0x180adf92b: shr ecx, 0x1c
    rcx = t82;

    // 0x180adf92e: lea r10d, [rcx + rax*2]
    r10 = t83;

    // 0x180adf932: and r10d, esi
    r10 = t84;

    // 0x180adf935: add edx, ebx
    rdx = t85;

    // 0x180adf937: add edx, eax
    rdx = t86;

    // 0x180adf939: mov r13d, edx
    r13 = t86;

    // 0x180adf93c: and r13d, r8d
    r13 = t87;

    // 0x180adf93f: mov esi, eax
    rsi = t80;

    // 0x180adf941: and esi, r8d
    rsi = t88;

    // 0x180adf949: seta cl
    rcx = t89;

    // 0x180adf94c: add r10d, ecx
    r10 = t90;

    // 0x180adf94f: sub edx, r10d
    rdx = t91;

    // 0x180adf952: mov r15d, edx
    r15 = t91;

    // 0x180adf955: and r15d, r8d
    r15 = t92;

    // 0x180adf958: shl rdx, 0x1d
    rdx = t93;

    // 0x180adf95c: or rdx, r9
    rdx = t94;

    // 0x180adf95f: shr r14, 0x3a
    r14 = t95;

    // 0x180adf96a: mov r9, qword ptr [rbp - 0x70]
    r9 = v3643;

    // 0x180adf972: mov r8, qword ptr [rbp - 0x50]
    r8 = v2822;

    // 0x180adf976: shr r8, 0x3a
    r8 = t96;

    // 0x180adf97d: seta r12b
    r12 = t97;

    // 0x180adf988: sete r11b
    r11 = t98;

    // 0x180adf98c: and dil, r11b
    rdi = t99;

    // 0x180adf98f: or dil, r12b
    rdi = t100;

    // 0x180adf996: mov r14d, r13d
    r14 = t87;

    // 0x180adf99d: mov r13, qword ptr [rbp - 0x28]
    r13 = v2673;

    // 0x180adf9a1: mov r11, qword ptr [r13]
    r11 = v2710;

    // 0x180adf9a9: mov r11, qword ptr [r13 + 0x38]
    r11 = v2050;

    // 0x180adf9b4: mov r11, qword ptr [r13 + 0x78]
    r11 = v2048;

    // 0x180adf9bf: mov r11, qword ptr [r13 + 0x80]
    r11 = v2049;

    // 0x180adf9cd: mov r11, qword ptr [r13 + 0xc0]
    r11 = v2398;

    // 0x180adf9db: mov r11, qword ptr [r13 + 0xc8]
    r11 = v2051;

    // 0x180adf9f4: mov r11, qword ptr [r13 + 0x138]
    r11 = v2053;

    // 0x180adfa28: mov r11, qword ptr [rbp - 0xc8]
    r11 = v2916;

    // 0x180adfa2f: mov r12, qword ptr [rbp - 0x38]
    r12 = v3139;

    // 0x180adfa38: add eax, ebx
    rax = t101;

    // 0x180adfa3f: sete al
    rax = t102;

    // 0x180adfa42: add r8b, r9b
    r8 = v5022;

    // 0x180adfa45: add r8b, dil
    r8 = t103;

    // 0x180adfa48: shr esi, 0x1c
    rsi = t104;

    // 0x180adfa4b: lea edi, [r8 + r8]
    rdi = t105;

    // 0x180adfa4f: or dil, sil
    rdi = t106;

    // 0x180adfa52: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2805;

    // 0x180adfa56: shr rsi, 0x39
    rsi = t107;

    // 0x180adfa5a: and dil, sil
    rdi = t108;

    // 0x180adfa5d: and bl, al
    rbx = t109;

    // 0x180adfa5f: or bl, byte ptr [rbp - 0x30]
    rbx = t110;

    // 0x180adfa65: seta al
    rax = t111;

    // 0x180adfa6f: sete sil
    rsi = t112;

    // 0x180adfa73: and cl, sil
    rcx = t113;

    // 0x180adfa76: or cl, al
    rcx = t114;

    // 0x180adfa78: add cl, dil
    rcx = t115;

    // 0x180adfa7b: add r8b, byte ptr [rbp - 0xa0]
    r8 = t116;

    // 0x180adfa82: add r8b, bl
    r8 = t117;

    // 0x180adfa85: sub r8b, cl
    r8 = t118;

    // 0x180adfa92: and rax, rdx
    rax = t119;

    // 0x180adfa95: movzx ecx, r8b
    rcx = t120;

    // 0x180adfa99: shl rcx, 0x3a
    rcx = t121;

    // 0x180adfaa7: mov r12, qword ptr [rbp - 0xa8]
    r12 = v4701;

    // 0x180adfab8: add rax, rdx
    rax = t122;

    // 0x180adfabb: add rax, rcx
    rax = t123;

    // 0x180adfabe: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3176;

    // 0x180adfada: add rax, rcx
    rax = v5439;

    // 0x180adfadd: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4591;

    // 0x180adfae4: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4684;

    // 0x180adfaf9: mov r9, qword ptr [rbp - 0x68]
    r9 = v2824;

    // 0x180adfb00: mov r8, qword ptr [rbp - 0x40]
    r8 = v4486;

    // 0x180adfb04: mov rdx, r8
    rdx = v5492;

    // 0x180adfb07: sub rdx, rax
    rdx = t124;

    // 0x180adfb14: add rcx, rdx
    rcx = t125;

    // 0x180adfb17: mov rdx, rcx
    rdx = v5506;

    // 0x180adfb1a: mov r15, qword ptr [rbp - 0x80]
    r15 = v2871;

    // 0x180adfb1e: imul rdx, r15
    rdx = v5514;

    // 0x180adfb32: sub rsi, rdx
    rsi = t126;

    // 0x180adfb3f: add rdi, rsi
    rdi = t127;

    // 0x180adfb42: sub rcx, rdx
    rcx = t128;

    // 0x180adfb45: mov r14, qword ptr [rbp - 0x10]
    r14 = v4482;

    // 0x180adfb49: add rax, r14
    rax = t129;

    // 0x180adfb4c: add rax, rdx
    rax = t130;

    // 0x180adfb53: sub rcx, rdi
    rcx = v5557;

    // 0x180adfb56: add rax, rdi
    rax = v5575;

    // 0x180adfb59: mov r13, qword ptr [rbp - 0x78]
    r13 = v3195;

    // 0x180adfb61: add rax, rcx
    rax = v5595;

    // 0x180adfbaa: mov rsi, r8
    rsi = v5492;

    // 0x180adfbad: sub rsi, rcx
    rsi = t131;

    // 0x180adfbba: add rax, rsi
    rax = t132;

    // 0x180adfbbd: mov rsi, rax
    rsi = v5708;

    // 0x180adfbc0: imul rsi, r15
    rsi = v5716;

    // 0x180adfbd4: sub rdi, rsi
    rdi = t133;

    // 0x180adfbe1: add r8, rdi
    r8 = t134;

    // 0x180adfbe4: sub rax, rsi
    rax = t135;

    // 0x180adfbe7: add rcx, r14
    rcx = t136;

    // 0x180adfbea: add rcx, rsi
    rcx = t137;

    // 0x180adfbf1: sub rax, r8
    rax = v5757;

    // 0x180adfbf4: add rcx, r8
    rcx = v5773;

    // 0x180adfbfb: add rcx, rax
    rcx = v5793;

    // 0x180adfbfe: mov rbx, r9
    rbx = v5483;

    // 0x180adfc41: mov rax, qword ptr [rbp - 0x18]
    rax = v5156;

    // 0x180adfc48: mov rsi, r11
    rsi = v5886;

    // 0x180adfc5b: mov r8, rsi
    r8 = v5906;

    // 0x180adfc5e: imul r8, r15
    r8 = v5914;

    // 0x180adfc62: mov r9, r14
    r9 = v5565;

    // 0x180adfc65: sub r9, r8
    r9 = t138;

    // 0x180adfc68: sub r9, rax
    r9 = t139;

    // 0x180adfc6b: sub r9, rcx
    r9 = t140;

    // 0x180adfc6e: add r9, rdx
    r9 = t141;

    // 0x180adfc77: mov rdx, rax
    rdx = v5884;

    // 0x180adfc81: sub rsi, r9
    rsi = v5954;

    // 0x180adfc84: add rcx, r9
    rcx = v5972;

    // 0x180adfc8b: add rcx, rsi
    rcx = v5992;

    // 0x180adfcab: mov r9, rdi
    r9 = v6031;

    // 0x180adfcc2: mov rdi, r11
    rdi = v5886;

    // 0x180adfce0: mov r14, r13
    r14 = v5603;

    // 0x180adfce7: imul rdi, r8
    rdi = v6073;

    // 0x180adfcf5: mov rdi, r10
    rdi = v5431;

    // 0x180adfcf8: mov r12, qword ptr [rbp - 0x48]
    r12 = v5439;

    // 0x180adfcfc: add r9, r12
    r9 = v6122;

    // 0x180adfd12: mov r8, r13
    r8 = v6156;

    // 0x180adfd15: imul r8, r11
    r8 = v5886;

    // 0x180adfd8e: mov r10, r15
    r10 = v6228;

    // 0x180adfdc2: add r10, r15
    r10 = v6287;

    // 0x180adfdc5: adc r9, r14
    r9 = v6306;

    // 0x180adfdef: mov r14, qword ptr [rbp - 0x80]
    r14 = v2871;

    // 0x180adfdf3: imul r9, r14
    r9 = v6371;

    // 0x180adfdf7: mov r10, qword ptr [rbp - 0x18]
    r10 = v5156;

    // 0x180adfe27: mov r9, r10
    r9 = v6385;

    // 0x180adfe2a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4486;

    // 0x180adfe2e: imul rsi, r13
    rsi = v6472;

    // 0x180adfe70: mov r13, rdi
    r13 = v6120;

    // 0x180adfe77: add rcx, rdx
    rcx = v6524;

    // 0x180adfe7a: mov rax, qword ptr [rbp - 0x10]
    rax = v4482;

    // 0x180adfe8f: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5130;

    // 0x180adfeb4: mov r8, qword ptr [rbp - 0x78]
    r8 = v3195;

    // 0x180adfed8: mov r11, rbx
    r11 = v5813;

    // 0x180adfedb: mov rcx, rsi
    rcx = v6568;

    // 0x180adfede: mov rdi, rsi
    rdi = v6568;

    // 0x180adff22: imul rax, r14
    rax = v6724;

    // 0x180adff26: mov rbx, r14
    rbx = v6379;

    // 0x180adff5a: mov r13, r11
    r13 = v6648;

    // 0x180adff60: sub rcx, rdx
    rcx = v6788;

    // 0x180adff73: add rax, rdx
    rax = v6814;

    // 0x180adff7a: add rax, rsi
    rax = v6822;

    // 0x180adff7d: mov r12, qword ptr [rbp - 0x120]
    r12 = v3970;

    // 0x180adff84: mov r10, r12
    r10 = v6842;

    // 0x180adff87: sub r10, r9
    r10 = t142;

    // 0x180adff8e: add r10, r9
    r10 = v6470;

    // 0x180adff9b: mov r8, qword ptr [rbp - 0x70]
    r8 = v3643;

    // 0x180adff9f: mov r9, r8
    r9 = v6868;

    // 0x180adffa2: xor r9, rdx
    r9 = v6866;

    // 0x180adffa9: mov rcx, r9
    rcx = v6879;

    // 0x180adffb0: mov rsi, r9
    rsi = v6879;

    // 0x180adffc4: mov r14, r8
    r14 = v6868;

    // 0x180adffc7: xor r14, r11
    r14 = v6908;

    // 0x180adffce: mov rcx, r14
    rcx = v6919;

    // 0x180adffd5: mov rdi, r14
    rdi = v6919;

    // 0x180adfff7: mov r9, r8
    r9 = v6868;

    // 0x180adfffa: xor r9, rdx
    r9 = v6970;

    // 0x180ae0001: mov rcx, r9
    rcx = v6981;

    // 0x180ae0008: mov r11, r9
    r11 = v6981;

    // 0x180ae0026: mov r9, r8
    r9 = v6868;

    // 0x180ae0029: xor r9, rdx
    r9 = v7028;

    // 0x180ae0030: mov rcx, r9
    rcx = v7039;

    // 0x180ae0037: mov r14, r9
    r14 = v7039;

    // 0x180ae008d: mov r9, r8
    r9 = v6868;

    // 0x180ae0090: xor r9, rdx
    r9 = v7148;

    // 0x180ae0097: mov rcx, r9
    rcx = v7159;

    // 0x180ae009e: mov r15, r9
    r15 = v7159;

    // 0x180ae00cf: mov r15, r8
    r15 = v6868;

    // 0x180ae00d2: mov rsi, r8
    rsi = v6868;

    // 0x180ae00d5: xor rsi, rdx
    rsi = v7225;

    // 0x180ae00dc: mov rcx, rsi
    rcx = v7238;

    // 0x180ae00e3: mov r8, rsi
    r8 = v7238;

    // 0x180ae010c: mov rdx, r8
    rdx = v7298;

    // 0x180ae011a: mov r10, rdi
    r10 = v7280;

    // 0x180ae0121: mov r9, r13
    r9 = v6786;

    // 0x180ae0127: mov rsi, rbx
    rsi = v6736;

    // 0x180ae013a: sub rcx, r14
    rcx = v7359;

    // 0x180ae013d: imul rcx, rax
    rcx = v7361;

    // 0x180ae0141: add rcx, r14
    rcx = v7369;

    // 0x180ae016a: add rax, rcx
    rax = v7373;

    // 0x180ae016d: mov rdx, r15
    rdx = v7227;

    // 0x180ae017a: xor rdx, rsi
    rdx = v7438;

    // 0x180ae0181: mov rcx, rdx
    rcx = v7447;

    // 0x180ae0188: mov r15, rdx
    r15 = v7447;

    // 0x180ae01a0: mov r14, rax
    r14 = v7428;

    // 0x180ae01a6: mov rsi, r14
    rsi = v7496;

    // 0x180ae01b1: sub r15, rsi
    r15 = v7510;

    // 0x180ae01cd: sub r14, rdx
    r14 = v7496;

    // 0x180ae01da: xor r12, r15
    r12 = t143;

    // 0x180ae01dd: imul r12, r15
    r12 = t144;

    // 0x180ae01e1: mov rcx, r12
    rcx = v7559;

    // 0x180ae01e4: shr rcx, 0x3c
    rcx = t145;

    // 0x180ae01e8: mov r13, r12
    r13 = v7559;

    // 0x180ae01eb: shr r13, 0x20
    r13 = t146;

    // 0x180ae01ef: shr r13, cl
    r13 = t147;

    // 0x180ae01ff: xor r13, r12
    r13 = t148;

    // 0x180ae0202: imul r13, r15
    r13 = t149;

    // 0x180ae0206: xor r13, qword ptr [rbp - 0x148]
    r13 = t150;

    // 0x180ae020d: mov r14, r13
    r14 = v7609;

    // 0x180ae0210: sub r14, rax
    r14 = t151;

    // 0x180ae0213: sub r14, rsi
    r14 = v7618;

    // 0x180ae0216: sub r14, r11
    r14 = v7626;

    // 0x180ae0221: sub r14, rcx
    r14 = v7634;

    // 0x180ae022e: add rsi, r14
    rsi = t152;

    // 0x180ae0235: add rax, rdx
    rax = v7664;

    // 0x180ae0238: add rax, rcx
    rax = v7672;

    // 0x180ae0248: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4384;

    // 0x180ae0250: add rdx, rsi
    rdx = v7690;

    // 0x180ae0253: mov rdi, rdx
    rdi = v7704;

    // 0x180ae0265: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5091;

    // 0x180ae026c: mov rsi, qword ptr [rbp - 0x128]
    rsi = v5169;

    // 0x180ae0273: sub rdx, rsi
    rdx = t153;

    // 0x180ae027e: or r9, rcx
    r9 = v7750;

    // 0x180ae0281: mov rax, rdx
    rax = v7740;

    // 0x180ae0284: imul rax, r9
    rax = v7764;

    // 0x180ae0288: add rax, rsi
    rax = t154;

    // 0x180ae028b: mov rcx, rax
    rcx = v7770;

    // 0x180ae028e: mov rax, qword ptr [rbp - 0x28]
    rax = v2673;

    // 0x180ae02a3: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2807;

    // 0x180ae02cd: mov rsi, r11
    rsi = v7828;

    // 0x180ae02d0: sub rsi, r14
    rsi = v7832;

    // 0x180ae02d3: mov rdi, qword ptr [rbp - 0x138]
    rdi = v5104;

    // 0x180ae02da: add rsi, rdi
    rsi = t155;

    // 0x180ae02e7: lea r15, [rsi + r12]
    r15 = t156;

    // 0x180ae02eb: mov r8, qword ptr [rbp - 0x40]
    r8 = v7341;

    // 0x180ae02ef: imul r15, r8
    r15 = v7854;

    // 0x180ae0301: mov r10, rcx
    r10 = v7806;

    // 0x180ae0304: sub rax, r14
    rax = v7864;

    // 0x180ae0307: sub rax, r15
    rax = t157;

    // 0x180ae0314: imul rcx, rdi
    rcx = t158;

    // 0x180ae0318: sub r12, r15
    r12 = t159;

    // 0x180ae031b: add r11, r12
    r11 = t160;

    // 0x180ae031e: sub r11, r14
    r11 = v7900;

    // 0x180ae0321: add rcx, r11
    rcx = t161;

    // 0x180ae0328: sub rax, rcx
    rax = v7878;

    // 0x180ae0335: add rdx, rax
    rdx = t162;

    // 0x180ae0338: add r12, rsi
    r12 = t163;

    // 0x180ae0345: imul rax, rdi
    rax = t164;

    // 0x180ae0349: mov rdi, qword ptr [rbp - 0x118]
    rdi = v6684;

    // 0x180ae0350: add rdi, r11
    rdi = t165;

    // 0x180ae0353: add rax, r11
    rax = t166;

    // 0x180ae0364: add r14, rsi
    r14 = v7980;

    // 0x180ae0367: add r14, r15
    r14 = t167;

    // 0x180ae036a: sub r12, rcx
    r12 = v7946;

    // 0x180ae036d: sub rdi, rcx
    rdi = v7962;

    // 0x180ae0370: sub rax, rcx
    rax = v7970;

    // 0x180ae0373: add r14, rcx
    r14 = v7992;

    // 0x180ae0376: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4402;

    // 0x180ae037e: sub r12, rdx
    r12 = v8000;

    // 0x180ae0381: sub rdi, rdx
    rdi = v8008;

    // 0x180ae0384: sub rax, rdx
    rax = v8016;

    // 0x180ae0387: add r14, rdx
    r14 = v8024;

    // 0x180ae038a: mov r15, qword ptr [rbp - 0x90]
    r15 = v4078;

    // 0x180ae0395: sub rdi, r12
    rdi = v8046;

    // 0x180ae0398: sub rax, r12
    rax = v8054;

    // 0x180ae039b: add r14, r12
    r14 = v8062;

    // 0x180ae039e: mov r12, qword ptr [rbp - 0xe8]
    r12 = v4341;

    // 0x180ae03a9: sub rax, rdi
    rax = v8084;

    // 0x180ae03ac: add r14, rdi
    r14 = v8092;

    // 0x180ae03b9: add rcx, r14
    rcx = t168;

    // 0x180ae03bc: mov r14, qword ptr [rbp - 0x58]
    r14 = v4384;

    // 0x180ae03c4: add rcx, rax
    rcx = v8124;

    // 0x180ae03c7: mov rax, qword ptr [rbp - 0x28]
    rax = v2673;

    // 0x180ae03d9: mov r10, qword ptr [rbp - 0x68]
    r10 = v2824;

    // 0x180ae03f9: mov rax, rbx
    rax = v7417;

    // 0x180ae03fc: or rax, r8
    rax = v7856;

    // 0x180ae0409: mov rdi, qword ptr [rbp - 0x140]
    rdi = v5117;

    // 0x180ae0410: imul rcx, rdi
    rcx = t169;

    // 0x180ae0414: sub rdi, rdx
    rdi = v8206;

    // 0x180ae0421: add rdi, r8
    rdi = t170;

    // 0x180ae0424: imul rax, rdi
    rax = v8222;

    // 0x180ae0428: add rdx, rax
    rdx = v8230;

    // 0x180ae0435: sub r11, rdx
    r11 = t171;

    // 0x180ae043c: add rax, r11
    rax = v8230;

    // 0x180ae043f: sub rdi, rax
    rdi = t172;

    // 0x180ae0446: mov rax, qword ptr [rbp - 0x30]
    rax = v6570;

    // 0x180ae044a: sub rax, rdx
    rax = t173;

    // 0x180ae044d: sub rax, r11
    rax = v8278;

    // 0x180ae0450: sub rax, rdi
    rax = v8286;

    // 0x180ae0453: mov rsi, rax
    rsi = v8294;

    // 0x180ae0460: add rax, rsi
    rax = t174;

    // 0x180ae0467: sub rcx, rdx
    rcx = t175;

    // 0x180ae046a: sub rcx, r11
    rcx = v8318;

    // 0x180ae046d: sub rcx, rdi
    rcx = v8326;

    // 0x180ae0470: sub rcx, rax
    rcx = v8334;

    // 0x180ae0473: add rcx, r8
    rcx = t176;

    // 0x180ae0476: add r11, rdx
    r11 = v8234;

    // 0x180ae0479: add r11, rdi
    r11 = v8358;

    // 0x180ae047c: add r11, rax
    r11 = v8366;

    // 0x180ae0489: add rax, r11
    rax = t177;

    // 0x180ae0490: mov r11, r14
    r11 = v8132;

    // 0x180ae0493: add rax, rcx
    rax = v8384;

    // 0x180ae0496: mov r15, qword ptr [rbp - 0x28]
    r15 = v2673;

    // 0x180ae04ae: mov rdx, qword ptr [rbp - 0x150]
    rdx = v5143;

    // 0x180ae04b5: sub rdx, rax
    rdx = t178;

    // 0x180ae04c2: add rcx, rdx
    rcx = t179;

    // 0x180ae04c5: imul rcx, r9
    rcx = v8440;

    // 0x180ae04d6: add rdx, rcx
    rdx = t180;

    // 0x180ae04ea: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3643;

    // 0x180ae050e: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5396;

    // 0x180ae0515: add rsi, rdi
    rsi = v8501;

    // 0x180ae0518: add rcx, rdi
    rcx = v8501;

    // 0x180ae051b: add rax, rdi
    rax = v8501;

    // 0x180ae051e: add rdx, rdi
    rdx = v8501;

    // 0x180ae0521: mov rdi, rsi
    rdi = v8503;

    // 0x180ae0524: mov r14, qword ptr [rbp - 0x40]
    r14 = v7341;

    // 0x180ae0528: imul rdi, r14
    rdi = v8535;

    // 0x180ae053c: add rdi, rcx
    rdi = v8539;

    // 0x180ae053f: sub rsi, rcx
    rsi = v8555;

    // 0x180ae0542: sub rax, rcx
    rax = v8563;

    // 0x180ae0545: sub rdx, rcx
    rdx = v8571;

    // 0x180ae0548: mov r8, qword ptr [rbp - 0xa8]
    r8 = v6031;

    // 0x180ae0552: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5439;

    // 0x180ae055e: sub rsi, r8
    rsi = v8587;

    // 0x180ae0561: sub rax, r8
    rax = v8595;

    // 0x180ae0564: sub rdx, r8
    rdx = v8603;

    // 0x180ae0567: add rcx, r8
    rcx = v8631;

    // 0x180ae0572: sub rax, rsi
    rax = v8643;

    // 0x180ae0575: sub rdx, rsi
    rdx = v8651;

    // 0x180ae0578: add rcx, rsi
    rcx = v8667;

    // 0x180ae057f: sub rdx, rax
    rdx = v8679;

    // 0x180ae0582: add rcx, rax
    rcx = v8695;

    // 0x180ae0589: add rcx, rdx
    rcx = v8715;

    // 0x180ae0593: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5195;

    // 0x180ae05a1: mov rbx, qword ptr [rbp - 0x160]
    rbx = v5182;

    // 0x180ae05cb: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3514;

    // 0x180ae05da: mov rdx, rsi
    rdx = v8803;

    // 0x180ae05e1: imul rsi, r10
    rsi = v8762;

    // 0x180ae05e5: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3176;

    // 0x180ae05ef: mov r8, qword ptr [rbp - 0x68]
    r8 = v2824;

    // 0x180ae05f6: mov r11, qword ptr [rbp - 0xb0]
    r11 = v6228;

    // 0x180ae0600: mov rdi, rsi
    rdi = v8816;

    // 0x180ae0603: mov r12, qword ptr [rbp - 0xb8]
    r12 = v6249;

    // 0x180ae060a: sbb r12, rdx
    r12 = v8845;

    // 0x180ae0615: mov ecx, dword ptr [rbp - 0xec]
    rcx = t181;

    // 0x180ae061b: and cl, byte ptr [rbp - 2]
    rcx = t182;

    // 0x180ae061e: mov rax, qword ptr [rbp - 0x78]
    rax = v3195;

    // 0x180ae0622: and cl, al
    rcx = t183;

    // 0x180ae0624: mov esi, ecx
    rsi = t184;

    // 0x180ae062f: mov r8d, dword ptr [rbp - 0xf0]
    r8 = t185;

    // 0x180ae064b: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3851;

    // 0x180ae065a: sbb rbx, rdx
    rbx = v8770;

    // 0x180ae065d: sub r10, r11
    r10 = v8947;

    // 0x180ae0660: sbb rbx, r12
    rbx = v8955;

    // 0x180ae0676: add rdi, r11
    rdi = v8859;

    // 0x180ae067c: add rdi, r10
    rdi = v8983;

    // 0x180ae0690: mov rax, qword ptr [rbp - 0x168]
    rax = v4467;

    // 0x180ae06a8: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5078;

    // 0x180ae06c4: mov r9, qword ptr [rbp - 0x10]
    r9 = v7280;

    // 0x180ae06cc: mov r10, qword ptr [rbp - 0x98]
    r10 = v7417;

    // 0x180ae06e1: sub rdx, rcx
    rdx = v9112;

    // 0x180ae06e4: sub r13, rcx
    r13 = v7609;

    // 0x180ae06e7: add rcx, rsi
    rcx = v9072;

    // 0x180ae06ea: sub rsi, rax
    rsi = v9072;

    // 0x180ae06fa: imul rdi, r14
    rdi = v9148;

    // 0x180ae06fe: add rdi, rax
    rdi = v9156;

    // 0x180ae0712: add rax, rdi
    rax = v9160;

    // 0x180ae072f: mov r8, qword ptr [rbp - 0x170]
    r8 = v4417;

    // 0x180ae073a: add rdi, rsi
    rdi = v9202;

    // 0x180ae075c: add rsi, rax
    rsi = v9241;

    // 0x180ae0771: mov r8, r10
    r8 = v9106;

    // 0x180ae077e: add rdi, rax
    rdi = v9263;

    // 0x180ae0781: add rdi, rsi
    rdi = v9265;

    // 0x180ae078b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4402;

    // 0x180ae0793: sub r13, rdx
    r13 = v9122;

    // 0x180ae07a0: add rax, r13
    rax = t186;

    // 0x180ae07a3: add rcx, rdx
    rcx = v9130;

    // 0x180ae07b3: mov r10, qword ptr [rbp - 0x58]
    r10 = v4384;

    // 0x180ae07bb: add rdx, rax
    rdx = v9326;

    // 0x180ae07eb: add rdx, rcx
    rdx = v9371;

    // 0x180ae07ee: imul rdx, r14
    rdx = v9373;

    // 0x180ae0806: sub rcx, rsi
    rcx = v9385;

    // 0x180ae080d: sub rcx, rdi
    rcx = v9407;

    // 0x180ae0810: mov r9, rdi
    r9 = v9415;

    // 0x180ae0828: sub rcx, rdi
    rcx = v9419;

    // 0x180ae0840: sub rcx, r8
    rcx = v9443;

    // 0x180ae0847: add rax, qword ptr [rbp - 0x88]
    rax = v2807;

    // 0x180ae0851: add rax, rsi
    rax = v9485;

    // 0x180ae0854: add rax, r9
    rax = v9493;

    // 0x180ae0857: add rax, rdi
    rax = v9501;

    // 0x180ae085a: add rax, r8
    rax = v9509;

    // 0x180ae085d: add rax, rcx
    rax = v9517;

    // 0x180ae0874: mov r12, r15
    r12 = v8406;

    // 0x180ae087e: pop rbp
    rbp = v2057;

    // 0x1804e336b: mov rbp, rsp
    rbp = v9566;

    // 0x1804e3375: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2234;

    // 0x1804e337a: mov r14, qword ptr [r12 + 0x198]
    r14 = v9216;

    // 0x1804e33b9: mov rsi, rcx
    rsi = v9632;

    // 0x1804e33d6: mov r9, r8
    r9 = v9665;

    // 0x1804e341b: sub r10, r9
    r10 = v9737;

    // 0x1804e3443: sub r8, r9
    r8 = v9665;

    // 0x1804e3449: add rax, r9
    rax = v9794;

    // 0x1804e344c: mov r9, qword ptr [r12]
    r9 = v7712;

    // 0x1804e3454: sub r8, r11
    r8 = v9786;

    // 0x1804e3457: add rax, r11
    rax = v9802;

    // 0x1804e345e: mov r9, qword ptr [r12 + 8]
    r9 = v2059;

    // 0x1804e346b: mov r13, r15
    r13 = v9784;

    // 0x1804e346e: add rax, r8
    rax = v9831;

    // 0x1804e3471: mov r8, qword ptr [r12 + 0x38]
    r8 = v7778;

    // 0x1804e347a: mov r8, qword ptr [r12 + 0x78]
    r8 = v8138;

    // 0x1804e3486: mov r8, qword ptr [r12 + 0x80]
    r8 = v8398;

    // 0x1804e3495: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x1804e349d: mov r8, qword ptr [r12 + 0xc8]
    r8 = v8462;

    // 0x1804e34ac: mov r10, qword ptr [r12 + 0x120]
    r10 = v2058;

    // 0x1804e34b4: mov r8, qword ptr [r12 + 0x138]
    r8 = v2053;

    // 0x1804e34c0: mov r8, qword ptr [r12 + 0x170]
    r8 = v8719;

    // 0x1804e34f7: mov r9, r8
    r9 = v9965;

    // 0x1804e351e: mov rbx, r9
    rbx = v9989;

    // 0x1804e3535: mov rax, r8
    rax = v9993;

    // 0x1804e353c: sub r9, rax
    r9 = v10033;

    // 0x1804e3546: mov r8, rcx
    r8 = v10070;

    // 0x1804e3553: sub r8, rax
    r8 = v10091;

    // 0x1804e3556: sub r8, r9
    r8 = v10099;

    // 0x1804e3570: add rax, r11
    rax = v10125;

    // 0x1804e3573: add rax, r9
    rax = v10144;

    // 0x1804e35cc: mov r11, r13
    r11 = v9867;

    // 0x1804e35e8: mov r8, rcx
    r8 = v10070;

    // 0x1804e3602: imul rdi, r9
    rdi = v10308;

    // 0x1804e3631: mov r13, r14
    r13 = v9590;

    // 0x1804e3658: add rax, rdi
    rax = v10375;

    // 0x1804e367f: sub rcx, r8
    rcx = v10452;

    // 0x1804e3692: add rax, r8
    rax = v10478;

    // 0x1804e3699: add rax, rdi
    rax = v10486;

    // 0x1804e36b4: mov r9, r12
    r9 = v9961;

    // 0x1804e36b7: xor r9, rdi
    r9 = v10519;

    // 0x1804e36be: mov rcx, r9
    rcx = v10530;

    // 0x1804e36c5: mov r8, r9
    r8 = v10530;

    // 0x1804e36d9: mov rbx, r12
    rbx = v9961;

    // 0x1804e36dc: xor rbx, r11
    rbx = v10559;

    // 0x1804e36e3: mov rcx, rbx
    rcx = v10570;

    // 0x1804e36ea: mov rax, rbx
    rax = v10570;

    // 0x1804e371c: mov r9, r12
    r9 = v9961;

    // 0x1804e371f: xor r9, r8
    r9 = v10638;

    // 0x1804e3726: mov rcx, r9
    rcx = v10649;

    // 0x1804e372d: mov r11, r9
    r11 = v10649;

    // 0x1804e3758: mov r11, r12
    r11 = v9961;

    // 0x1804e375b: xor r11, r9
    r11 = v10705;

    // 0x1804e3762: mov rcx, r11
    rcx = v10716;

    // 0x1804e3769: mov rbx, r11
    rbx = v10716;

    // 0x1804e379c: mov r9, r12
    r9 = v9961;

    // 0x1804e379f: xor r9, r8
    r9 = v10788;

    // 0x1804e37a6: mov rcx, r9
    rcx = v10799;

    // 0x1804e37ad: mov r11, r9
    r11 = v10799;

    // 0x1804e37d8: mov r15, rax
    r15 = v10860;

    // 0x1804e37ec: mov r9, r10
    r9 = v9931;

    // 0x1804e37ef: xor r9, rax
    r9 = t187;

    // 0x1804e37f2: imul r9, rax
    r9 = t188;

    // 0x1804e37f6: mov rcx, r9
    rcx = v10891;

    // 0x1804e37f9: shr rcx, 0x3c
    rcx = t189;

    // 0x1804e37fd: mov r8, r9
    r8 = v10891;

    // 0x1804e3800: shr r8, 0x20
    r8 = t190;

    // 0x1804e3804: shr r8, cl
    r8 = t191;

    // 0x1804e3811: mov rbx, r10
    rbx = v9931;

    // 0x1804e3814: xor rbx, r11
    rbx = t192;

    // 0x1804e3817: imul rbx, r11
    rbx = t193;

    // 0x1804e381b: mov rcx, rbx
    rcx = v10931;

    // 0x1804e381e: shr rcx, 0x3c
    rcx = t194;

    // 0x1804e3822: mov r14, rbx
    r14 = v10931;

    // 0x1804e3825: shr r14, 0x20
    r14 = t195;

    // 0x1804e3829: shr r14, cl
    r14 = t196;

    // 0x1804e382c: xor r8, r9
    r8 = t197;

    // 0x1804e382f: imul r8, rax
    r8 = t198;

    // 0x1804e3833: xor r14, rbx
    r14 = t199;

    // 0x1804e3836: imul r14, r11
    r14 = t200;

    // 0x1804e3851: sub rax, rdi
    rax = v11006;

    // 0x1804e3858: xor r14, r8
    r14 = t201;

    // 0x1804e386b: sete r9b
    r9 = t202;

    // 0x1804e387c: mov r11, r10
    r11 = v9931;

    // 0x1804e387f: xor r11, rdx
    r11 = t203;

    // 0x1804e3882: imul r11, rdx
    r11 = t204;

    // 0x1804e3886: mov rcx, r11
    rcx = v11064;

    // 0x1804e3889: shr rcx, 0x3c
    rcx = t205;

    // 0x1804e388d: mov rbx, r11
    rbx = v11064;

    // 0x1804e3890: shr rbx, 0x20
    rbx = t206;

    // 0x1804e3894: shr rbx, cl
    rbx = t207;

    // 0x1804e3897: xor rbx, r11
    rbx = t208;

    // 0x1804e389a: imul rbx, rdx
    rbx = t209;

    // 0x1804e389e: xor rbx, r8
    rbx = t210;

    // 0x1804e38b0: sete dl
    rdx = t211;

    // 0x1804e38bd: mov rbx, r10
    rbx = v9931;

    // 0x1804e38c0: xor rbx, r11
    rbx = t212;

    // 0x1804e38c3: imul rbx, r11
    rbx = t213;

    // 0x1804e38c7: mov rcx, rbx
    rcx = v11141;

    // 0x1804e38ca: shr rcx, 0x3c
    rcx = t214;

    // 0x1804e38ce: mov r14, rbx
    r14 = v11141;

    // 0x1804e38d1: shr r14, 0x20
    r14 = t215;

    // 0x1804e38d5: shr r14, cl
    r14 = t216;

    // 0x1804e38d8: xor r14, rbx
    r14 = t217;

    // 0x1804e38db: imul r14, r11
    r14 = t218;

    // 0x1804e38df: xor r14, r8
    r14 = t219;

    // 0x1804e38f4: sete cl
    rcx = t220;

    // 0x1804e38f7: and ecx, edx
    rcx = t221;

    // 0x1804e38fc: mov r11, rcx
    r11 = v11210;

    // 0x1804e390d: xor r10, rdx
    r10 = t222;

    // 0x1804e3910: imul r10, rdx
    r10 = t223;

    // 0x1804e3914: mov rcx, r10
    rcx = v11239;

    // 0x1804e3917: shr rcx, 0x3c
    rcx = t224;

    // 0x1804e391b: mov r9, r10
    r9 = v11239;

    // 0x1804e391e: shr r9, 0x20
    r9 = t225;

    // 0x1804e3922: shr r9, cl
    r9 = t226;

    // 0x1804e3925: xor r9, r10
    r9 = t227;

    // 0x1804e3928: imul r9, rdx
    r9 = t228;

    // 0x1804e392c: xor r9, r8
    r9 = t229;

    // 0x1804e3936: add rax, rdi
    rax = v10982;

    // 0x1804e3939: mov rcx, r9
    rcx = v11279;

    // 0x1804e393c: sub rcx, rax
    rcx = v11305;

    // 0x1804e3949: add r9, rcx
    r9 = t230;

    // 0x1804e395a: mov rdi, r12
    rdi = v9961;

    // 0x1804e395d: xor rdi, rdx
    rdi = v11329;

    // 0x1804e3964: mov rcx, rdi
    rcx = v11340;

    // 0x1804e396b: mov r8, rdi
    r8 = v11340;

    // 0x1804e3975: add r9, rax
    r9 = v11297;

    // 0x1804e3989: mov rdx, r12
    rdx = v9961;

    // 0x1804e398c: xor rdx, rax
    rdx = v11388;

    // 0x1804e3993: mov rcx, rdx
    rcx = v11399;

    // 0x1804e399a: mov rdi, rdx
    rdi = v11399;

    // 0x1804e39bf: sub r15, r9
    r15 = v11459;

    // 0x1804e39ec: mov rdi, r12
    rdi = v9961;

    // 0x1804e39ef: xor rdi, rdx
    rdi = v11512;

    // 0x1804e39f6: mov rcx, rdi
    rcx = v11523;

    // 0x1804e39fd: mov r10, rdi
    r10 = v11523;

    // 0x1804e3a2f: mov rdi, r12
    rdi = v9961;

    // 0x1804e3a32: xor rdi, rsi
    rdi = v11596;

    // 0x1804e3a39: mov rcx, rdi
    rcx = v11607;

    // 0x1804e3a40: mov r10, rdi
    r10 = v11607;

    // 0x1804e3a47: shr r10, cl
    r10 = v11622;

    // 0x1804e3a72: mov rdi, r12
    rdi = v9961;

    // 0x1804e3a75: xor rdi, rsi
    rdi = v11673;

    // 0x1804e3a7c: mov rcx, rdi
    rcx = v11684;

    // 0x1804e3a83: mov r10, rdi
    r10 = v11684;

    // 0x1804e3a93: mov rbx, r11
    rbx = v11720;

    // 0x1804e3aab: mov rax, r10
    rax = v11751;

    // 0x1804e3aae: sub rax, r9
    rax = v11769;

    // 0x1804e3ab1: sub rax, r15
    rax = v11771;

    // 0x1804e3ace: mov rax, rsi
    rax = v11797;

    // 0x1804e3ad1: xor rax, r8
    rax = v11799;

    // 0x1804e3ad8: mov rcx, rax
    rcx = v11810;

    // 0x1804e3adf: mov rdx, rax
    rdx = v11810;

    // 0x1804e3af6: mov r11, rsi
    r11 = v11797;

    // 0x1804e3af9: xor r11, r10
    r11 = v11846;

    // 0x1804e3b00: mov rcx, r11
    rcx = v11857;

    // 0x1804e3b07: mov rax, r11
    rax = v11857;

    // 0x1804e3b29: mov r10, rsi
    r10 = v11797;

    // 0x1804e3b2c: xor r10, r8
    r10 = v11908;

    // 0x1804e3b33: mov rcx, r10
    rcx = v11919;

    // 0x1804e3b3a: mov r11, r10
    r11 = v11919;

    // 0x1804e3b6c: mov r11, qword ptr [rbp - 0x10]
    r11 = v9867;

    // 0x1804e3b7a: add r14, r9
    r14 = v11369;

    // 0x1804e3b87: sub rdx, r14
    rdx = v12009;

    // 0x1804e3b96: or r8, rcx
    r8 = v11950;

    // 0x1804e3ba9: mov r10, rsi
    r10 = v11797;

    // 0x1804e3bac: xor r10, r8
    r10 = v12052;

    // 0x1804e3bb3: mov rcx, r10
    rcx = v12063;

    // 0x1804e3bba: mov r11, r10
    r11 = v12063;

    // 0x1804e3beb: mov r11, r8
    r11 = v12126;

    // 0x1804e3bfc: xor rsi, r8
    rsi = v12146;

    // 0x1804e3c03: mov rcx, rsi
    rcx = v12155;

    // 0x1804e3c0a: mov r10, rsi
    r10 = v12155;

    // 0x1804e3c22: mov rax, r10
    rax = v12195;

    // 0x1804e3c25: sub rax, r9
    rax = v12213;

    // 0x1804e3c28: sub rax, r15
    rax = v12215;

    // 0x1804e3c2b: sub rax, rdi
    rax = v12223;

    // 0x1804e3c2e: sub rax, rdx
    rax = v12231;

    // 0x1804e3c3e: add r14, qword ptr [rbp - 0x70]
    r14 = v9810;

    // 0x1804e3c42: add r14, rdx
    r14 = v12257;

    // 0x1804e3c56: add r14, rcx
    r14 = v12279;

    // 0x1804e3c5d: mov r14, r12
    r14 = v9961;

    // 0x1804e3c60: mov rcx, r12
    rcx = v9961;

    // 0x1804e3c63: mov rsi, qword ptr [rbp - 8]
    rsi = v9850;

    // 0x1804e3c6e: lea r15d, [r12 + rsi]
    r15 = t231;

    // 0x1804e3c72: mov r9d, r15d
    r9 = t231;

    // 0x1804e3c75: sub r15d, ecx
    r15 = t231;

    // 0x1804e3c78: sub r15d, ecx
    r15 = t231;

    // 0x1804e3c7b: mov rdx, rsi
    rdx = v12310;

    // 0x1804e3c7e: shr rdx, 0x16
    rdx = t232;

    // 0x1804e3c82: mov rax, r12
    rax = v9961;

    // 0x1804e3c90: mov edi, esi
    rdi = t233;

    // 0x1804e3c92: and edi, ecx
    rdi = t234;

    // 0x1804e3c94: and r9d, ecx
    r9 = t235;

    // 0x1804e3c97: mov r13d, r15d
    r13 = t231;

    // 0x1804e3c9a: and r13d, ecx
    r13 = t236;

    // 0x1804e3c9d: add r15d, 0x268be2
    r15 = t237;

    // 0x1804e3ca4: and r15d, ecx
    r15 = t238;

    // 0x1804e3ca7: mov r12, rsi
    r12 = v12310;

    // 0x1804e3caa: shr r12, 0x17
    r12 = t239;

    // 0x1804e3cae: mov r11, r14
    r11 = v12306;

    // 0x1804e3cb5: lea r8d, [r11 + r12]
    r8 = t240;

    // 0x1804e3cb9: and r12d, ecx
    r12 = t241;

    // 0x1804e3cce: add r8d, ebx
    r8 = t240;

    // 0x1804e3cd1: mov edi, r8d
    rdi = t240;

    // 0x1804e3cd4: and edi, ecx
    rdi = t242;

    // 0x1804e3cd6: sub r8d, edx
    r8 = t240;

    // 0x1804e3cd9: sub r8d, r10d
    r8 = t240;

    // 0x1804e3cdc: mov r9d, r8d
    r9 = t240;

    // 0x1804e3cdf: and r9d, ecx
    r9 = t243;

    // 0x1804e3ce5: adc r8d, 0x75d577
    r8 = t244;

    // 0x1804e3cec: and ecx, r8d
    rcx = t245;

    // 0x1804e3cef: shl r8, 0x17
    r8 = t246;

    // 0x1804e3cf3: or r15, r8
    r15 = t247;

    // 0x1804e3cf6: mov rax, rsi
    rax = v12310;

    // 0x1804e3cf9: shr rsi, 0x2d
    rsi = t248;

    // 0x1804e3cfd: mov r8, r14
    r8 = v12306;

    // 0x1804e3d07: mov r8, rax
    r8 = v12570;

    // 0x1804e3d0a: shr r8, 0x2e
    r8 = t249;

    // 0x1804e3d0e: mov r13, r14
    r13 = v12306;

    // 0x1804e3d1a: seta al
    rax = t250;

    // 0x1804e3d31: or r12d, eax
    r12 = t251;

    // 0x1804e3d54: add r13d, r8d
    r13 = t252;

    // 0x1804e3d5a: adc r13d, r12d
    r13 = t253;

    // 0x1804e3d5d: sub r13d, edi
    r13 = t253;

    // 0x1804e3d6a: and rax, r15
    rax = t254;

    // 0x1804e3d6d: add r13d, 0x1e2ed
    r13 = t255;

    // 0x1804e3d74: shl r13, 0x2e
    r13 = t256;

    // 0x1804e3d78: or rax, r13
    rax = t257;

    // 0x1804e3d7b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v10373;

    // 0x1804e3d87: or rcx, qword ptr [rbp - 0x90]
    rcx = v9696;

    // 0x1804e3d8e: mov r12, qword ptr [rbp - 0x30]
    r12 = v11720;

    // 0x1804e3d92: or r12, qword ptr [rbp - 0x28]
    r12 = v12019;

    // 0x1804e3d96: mov r13, qword ptr [rbp - 0x48]
    r13 = v12126;

    // 0x1804e3d9a: or rcx, r13
    rcx = v12819;

    // 0x1804e3d9d: or rcx, r12
    rcx = v12837;

    // 0x1804e3da0: mov r15, qword ptr [rbp - 8]
    r15 = v9850;

    // 0x1804e3da4: mov rdx, r15
    rdx = v12851;

    // 0x1804e3da7: sub rdx, rax
    rdx = t258;

    // 0x1804e3daa: imul rdx, rcx
    rdx = v12855;

    // 0x1804e3dae: mov rdi, qword ptr [rbp - 0x78]
    rdi = v12312;

    // 0x1804e3db2: add rdi, rdi
    rdi = v12867;

    // 0x1804e3db5: lea rcx, [r14 + r15]
    rcx = v12851;

    // 0x1804e3db9: mov rsi, rcx
    rsi = v12877;

    // 0x1804e3dbc: sub rcx, rdi
    rcx = v12877;

    // 0x1804e3dbf: mov r8, r15
    r8 = v12851;

    // 0x1804e3dc2: mov rdi, r15
    rdi = v12851;

    // 0x1804e3dc5: shr r15, 0x25
    r15 = t259;

    // 0x1804e3dc9: mov r9, r14
    r9 = v12306;

    // 0x1804e3dd3: add rdx, rax
    rdx = t260;

    // 0x1804e3de0: and r8, r10
    r8 = t261;

    // 0x1804e3de3: and rsi, r10
    rsi = t262;

    // 0x1804e3de6: mov r11, rcx
    r11 = v12881;

    // 0x1804e3de9: and r11, r10
    r11 = t263;

    // 0x1804e3df6: add rcx, rbx
    rcx = t264;

    // 0x1804e3dfd: shr rdi, 0x26
    rdi = t265;

    // 0x1804e3e07: seta r14b
    r14 = t266;

    // 0x1804e3e0b: add edi, r9d
    rdi = t267;

    // 0x1804e3e0e: and rcx, r10
    rcx = t268;

    // 0x1804e3e14: adc edi, r14d
    rdi = t269;

    // 0x1804e3e1a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v12287;

    // 0x1804e3e1e: mov r9, qword ptr [rbp - 0x60]
    r9 = v9551;

    // 0x1804e3e29: sbb edi, r15d
    rdi = t270;

    // 0x1804e3e2c: add edi, 0x1e2edeb
    rdi = t271;

    // 0x1804e3e32: shl rdi, 0x26
    rdi = t272;

    // 0x1804e3e36: or rdi, rcx
    rdi = t273;

    // 0x1804e3e43: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9933;

    // 0x1804e3e47: imul r11, rdx
    r11 = t274;

    // 0x1804e3e4b: sub rdx, rdi
    rdx = t275;

    // 0x1804e3e4e: mov rcx, rdx
    rcx = v13097;

    // 0x1804e3e51: mov rsi, qword ptr [rbp - 0x38]
    rsi = v10988;

    // 0x1804e3e5d: add rdi, rcx
    rdi = v13082;

    // 0x1804e3e60: mov r8, qword ptr [rbp - 0x20]
    r8 = v9877;

    // 0x1804e3e64: sub r8, rdi
    r8 = t276;

    // 0x1804e3e67: mov rcx, r8
    rcx = v13134;

    // 0x1804e3e6a: mov r10, qword ptr [rbp - 0x58]
    r10 = v11210;

    // 0x1804e3e72: sub rax, rdi
    rax = t277;

    // 0x1804e3e75: sub rax, rcx
    rax = v13150;

    // 0x1804e3e78: sub r8, rcx
    r8 = v13134;

    // 0x1804e3e7b: add rcx, rdi
    rcx = v13124;

    // 0x1804e3e7e: mov r14, qword ptr [rbp - 0x50]
    r14 = v11469;

    // 0x1804e3e86: add rcx, rax
    rcx = v13174;

    // 0x1804e3e89: sub r8, rax
    r8 = v13166;

    // 0x1804e3e8c: mov r15, r13
    r15 = v12835;

    // 0x1804e3e8f: or r12, r13
    r12 = v12835;

    // 0x1804e3e9a: add r8, rcx
    r8 = v13188;

    // 0x1804e3eab: mov r13, qword ptr [rbp - 0x40]
    r13 = v10373;

    // 0x1804e3eb2: mov r9, qword ptr [rbp - 0x98]
    r9 = v10358;

    // 0x1804e3ecd: add r9, rax
    r9 = v13251;

    // 0x1804e3ed3: mov r12, qword ptr [rbp - 0xc8]
    r12 = v9890;

    // 0x1804e3eda: lea rcx, [r8 + r12]
    rcx = t278;

    // 0x1804e3ef2: mov rsi, r9
    rsi = v13282;

    // 0x1804e3ef5: sub rax, rcx
    rax = v13315;

    // 0x1804e3f09: mov rax, r14
    rax = v13182;

    // 0x1804e3f16: imul r10, r12
    r10 = t279;

    // 0x1804e3f1a: add r10, r8
    r10 = t280;

    // 0x1804e3f1d: sub r10, rcx
    r10 = v13355;

    // 0x1804e3f20: sub r10, r9
    r10 = v13363;

    // 0x1804e3f3c: sub rbx, rcx
    rbx = v13403;

    // 0x1804e3f3f: sub rbx, r9
    rbx = v13411;

    // 0x1804e3f42: sub rbx, r10
    rbx = v13419;

    // 0x1804e3f5c: imul rbx, r12
    rbx = t281;

    // 0x1804e3f60: add rbx, r8
    rbx = t282;

    // 0x1804e3f63: sub rbx, rcx
    rbx = v13451;

    // 0x1804e3f66: add rcx, rsi
    rcx = v13323;

    // 0x1804e3f69: sub rbx, r9
    rbx = v13459;

    // 0x1804e3f6c: add rcx, r9
    rcx = v13467;

    // 0x1804e3f6f: sub rbx, r10
    rbx = v13475;

    // 0x1804e3f72: add rcx, r10
    rcx = v13483;

    // 0x1804e3f7a: sub rbx, r14
    rbx = v13491;

    // 0x1804e3f7d: add rcx, r14
    rcx = v13499;

    // 0x1804e3f91: add r8, rbx
    r8 = v13529;

    // 0x1804e3f94: mov rsi, qword ptr [rbp - 0x60]
    rsi = v9551;

    // 0x1804e3f9c: mov r8, qword ptr [rbp - 0xe0]
    r8 = v9903;

    // 0x1804e3fa3: sub r8, qword ptr [rbp - 0xa0]
    r8 = t283;

    // 0x1804e3faa: sub r8, qword ptr [rbp - 0xb8]
    r8 = t284;

    // 0x1804e3fb1: mov r9, qword ptr [rbp - 0xd0]
    r9 = v9993;

    // 0x1804e3fb8: mov rbx, qword ptr [rbp - 0x38]
    rbx = v10988;

    // 0x1804e3fc0: sub r8, r9
    r8 = v13572;

    // 0x1804e3fcd: add r8, rcx
    r8 = t285;

    // 0x1804e3fd0: mov r10, qword ptr [rbp - 0xd8]
    r10 = v10033;

    // 0x1804e3fd7: sub r10, r9
    r10 = v13606;

    // 0x1804e3fda: add r9, qword ptr [rbp - 0xc0]
    r9 = v10125;

    // 0x1804e3fe1: mov r12, qword ptr [rbp - 0x58]
    r12 = v11210;

    // 0x1804e3fe5: mov rcx, r12
    rcx = v13624;

    // 0x1804e3fec: sub r10, rcx
    r10 = v13608;

    // 0x1804e3fef: sub r8, rcx
    r8 = v13598;

    // 0x1804e3ff2: add r9, rcx
    r9 = v13616;

    // 0x1804e3ff9: sub r8, r10
    r8 = v13640;

    // 0x1804e3ffc: add r9, r10
    r9 = v13648;

    // 0x1804e3fff: mov r15, qword ptr [rbp - 0x18]
    r15 = v13206;

    // 0x1804e4007: add r9, r8
    r9 = v13668;

    // 0x1804e401b: mov r14, r13
    r14 = v13249;

    // 0x1804e4042: add r9, rcx
    r9 = v13705;

    // 0x1804e4045: mov r8, qword ptr [rbp - 0xe8]
    r8 = v9918;

    // 0x1804e404c: sub r8, r9
    r8 = t286;

    // 0x1804e4059: add rcx, r8
    rcx = t287;

    // 0x1804e405c: mov r8, r12
    r8 = v13624;

    // 0x1804e4073: sub r10, r8
    r10 = v13786;

    // 0x1804e4083: sub rcx, r8
    rcx = v13763;

    // 0x1804e4086: add r8, r9
    r8 = v13743;

    // 0x1804e408d: sub rcx, rbx
    rcx = v13812;

    // 0x1804e4090: add r8, rbx
    r8 = v13820;

    // 0x1804e40a4: add r9, rcx
    r9 = v13850;

    // 0x1804e40ae: sub rdx, qword ptr [rbp - 8]
    rdx = v13097;

    // 0x1804e40b2: sub r11, rdi
    r11 = t288;

    // 0x1804e40b9: add rdi, r11
    rdi = v13124;

    // 0x1804e40bc: sub rdx, r11
    rdx = v13881;

    // 0x1804e40bf: mov rcx, r15
    rcx = v13676;

    // 0x1804e40c2: or rcx, rax
    rcx = v13347;

    // 0x1804e40c9: add rdx, rdi
    rdx = v13901;

    // 0x1804e40d3: mov rdx, rsi
    rdx = v13549;

    // 0x1804e40e0: mov r13, qword ptr [rbp - 0xb0]
    r13 = v10860;

    // 0x1804e40f5: add r15, rsi
    r15 = v13959;

    // 0x1804e40f8: mov r8, qword ptr [rbp - 0x38]
    r8 = v10988;

    // 0x1804e4100: sub rsi, r15
    rsi = v13955;

    // 0x1804e410d: add rdi, rsi
    rdi = v13983;

    // 0x1804e4114: or r12, r8
    r12 = v13969;

    // 0x1804e412e: mov rbx, qword ptr [rbp - 0x68]
    rbx = v9946;

    // 0x1804e4157: add r12, r8
    r12 = v14006;

    // 0x1804e417f: add r9, r10
    r9 = v14088;

    // 0x1804e4182: sub r9, r8
    r9 = v14096;

    // 0x1804e4185: mov r14, qword ptr [rbp - 0x30]
    r14 = v11720;

    // 0x1804e418d: mov rax, qword ptr [rbp - 0x20]
    rax = v13385;

    // 0x1804e4194: sub rax, r8
    rax = v14120;

    // 0x1804e4197: sub rax, r9
    rax = v14128;

    // 0x1804e41b5: add rax, r10
    rax = v14088;

    // 0x1804e41b8: sub rax, r8
    rax = v14160;

    // 0x1804e41bb: add r8, r12
    r8 = v14052;

    // 0x1804e41be: sub rax, r9
    rax = v14168;

    // 0x1804e41c1: add r8, r9
    r8 = v14176;

    // 0x1804e41c4: mov rbx, qword ptr [rbp - 0x28]
    rbx = v12019;

    // 0x1804e41cc: sub rax, r11
    rax = v14184;

    // 0x1804e41cf: add r8, r11
    r8 = v14192;

    // 0x1804e41df: mov r12, qword ptr [rbp - 0x48]
    r12 = v12126;

    // 0x1804e41e7: add rcx, rax
    rcx = v14224;

    // 0x1804e41f1: mov r10, qword ptr [rbp - 0xf0]
    r10 = v9588;

    // 0x1804e41f8: mov r9, qword ptr [rbp - 0x70]
    r9 = v9810;

    // 0x1804e4218: mov r11, r14
    r11 = v14112;

    // 0x1804e421b: sub rax, rcx
    rax = v14261;

    // 0x1804e422f: mov rax, qword ptr [rbp - 0x80]
    rax = v12195;

    // 0x1804e4236: sub rax, rcx
    rax = v14311;

    // 0x1804e4239: sub rax, r8
    rax = v14319;

    // 0x1804e423c: mov r14, rax
    r14 = v14327;

    // 0x1804e424c: add r8, rcx
    r8 = v14281;

    // 0x1804e4259: add rcx, r8
    rcx = v14355;

    // 0x1804e4260: add rcx, rax
    rcx = v14357;

    // 0x1804e4288: add rax, qword ptr [rbp - 0xa8]
    rax = t289;

    // 0x1804e42a4: sub rsi, rdi
    rsi = v13975;

    // 0x1804e42b1: add rcx, rsi
    rcx = v14444;

    // 0x1804e42b9: sub rsi, rcx
    rsi = v14436;

    // 0x1804e42c6: add r8, rsi
    r8 = v14466;

    // 0x1804e42cd: sub rsi, r8
    rsi = v14458;

    // 0x1804e42da: add r9, rsi
    r9 = v14488;

    // 0x1804e42e1: sub rsi, r9
    rsi = v14480;

    // 0x1804e42ee: add rsi, r11
    rsi = v14510;

    // 0x1804e42fc: add rax, r10
    rax = v14257;

    // 0x1804e42ff: add rax, r15
    rax = v14532;

    // 0x1804e4302: add rax, rdi
    rax = v14540;

    // 0x1804e4305: add rax, rcx
    rax = v14548;

    // 0x1804e4308: add rax, r8
    rax = v14556;

    // 0x1804e430b: add rax, r9
    rax = v14564;

    // 0x1804e430e: add rax, rsi
    rax = v14572;

    // 0x1804e4322: mov r12, rdx
    r12 = v13949;

    // 0x1804e432c: pop rbp
    rbp = v9561;

    // 0x180394916: mov rsp, r12
    rsp = v14606;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v12916;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13228;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13541;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13682;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13862;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v13930;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14238;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9057;

    // 0x1801a2ac8: mov rdi, qword ptr [rsp + 0x100]
    rdi = v9931;

    // 0x1801a2b02: mov rdx, rdi
    rdx = v14834;

    // 0x1801a2b05: imul rdx, rax
    rdx = t290;

    // 0x1801a2b09: mov rbp, rdx
    rbp = v14848;

    // 0x1801a2b0c: shr rbp, 0x20
    rbp = t291;

    // 0x1801a2b10: mov rcx, rdx
    rcx = v14848;

    // 0x1801a2b13: shr rcx, 0x3c
    rcx = t292;

    // 0x1801a2b17: shr rbp, cl
    rbp = t293;

    // 0x1801a2b1a: xor rbp, rdx
    rbp = t294;

    // 0x1801a2b1d: imul rbp, rax
    rbp = t295;

    // 0x1801a2b21: xor rbp, rdi
    rbp = t296;

    // 0x1801a2b34: imul r14, rbp
    r14 = t297;

    // 0x1801a2b3f: neg r14
    r14 = t298;

    // 0x1801a2b42: mov rcx, qword ptr [rax + r14]
    rcx = 0x0;

    // 0x1801a2b46: imul rbx, rbp
    rbx = t299;

    // 0x1801a2b51: neg rbx
    rbx = t300;

    // 0x1801a2b54: mov r12, qword ptr [rax + rbx]
    r12 = 0x0;

    // 0x1801a2b58: imul rsi, rbp
    rsi = t301;

    // 0x1801a2b6d: imul rdx, rbp
    rdx = t302;

    // 0x1801a2b7b: xor r8, rdi
    r8 = t303;

    // 0x1801a2b7e: xor r8, rdx
    r8 = t304;

    // 0x1801a2b89: neg rsi
    rsi = t305;

    // 0x1801a2b8c: mov rdx, qword ptr [rax + rsi]
    rdx = 0x0;

    // 0x1801a2b90: imul r10, rbp
    r10 = t306;

    // 0x1801a2ba0: sub rax, r10
    rax = t307;

    // 0x1801a2ba3: movabs r15, 0xe483610821bd85be
    r15 = 0xe483610821bd85be;

    // 0x1801a2bb2: call rax
    rsp = 0x7fff001fef18;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t308;
    *(uint8_t*)0x7fff001fee4e = t309;
    *(uint8_t*)0x7fff001fee4d = t310;
    *(uint8_t*)0x7fff001fee4c = t311;
    *(uint8_t*)0x7fff001fee4b = t312;
    *(uint8_t*)0x7fff001fee4a = t313;
    *(uint8_t*)0x7fff001fee49 = t314;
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
    *(uint8_t*)0x7fff001fee7f = t315;
    *(uint8_t*)0x7fff001fee7e = t316;
    *(uint8_t*)0x7fff001fee7d = t317;
    *(uint8_t*)0x7fff001fee7c = t318;
    *(uint8_t*)0x7fff001fee7b = t319;
    *(uint8_t*)0x7fff001fee7a = t320;
    *(uint8_t*)0x7fff001fee79 = t321;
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
    *(uint8_t*)0x7fff001fee27 = t322;
    *(uint8_t*)0x7fff001fee26 = t323;
    *(uint8_t*)0x7fff001fee25 = t324;
    *(uint8_t*)0x7fff001fee24 = t325;
    *(uint8_t*)0x7fff001fee23 = t326;
    *(uint8_t*)0x7fff001fee22 = t327;
    *(uint8_t*)0x7fff001fee21 = t328;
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
    *(uint8_t*)0x7fff001feebf = t329;
    *(uint8_t*)0x7fff001feebe = t330;
    *(uint8_t*)0x7fff001feebd = t331;
    *(uint8_t*)0x7fff001feebc = t332;
    *(uint8_t*)0x7fff001feebb = t333;
    *(uint8_t*)0x7fff001feeba = t334;
    *(uint8_t*)0x7fff001feeb9 = t335;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t336;
    *(uint8_t*)0x7fff001feec6 = t337;
    *(uint8_t*)0x7fff001feec5 = t338;
    *(uint8_t*)0x7fff001feec4 = t339;
    *(uint8_t*)0x7fff001feec3 = t340;
    *(uint8_t*)0x7fff001feec2 = t341;
    *(uint8_t*)0x7fff001feec1 = t342;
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
    *(uint8_t*)0x7fff001feee7 = t343;
    *(uint8_t*)0x7fff001feee6 = t344;
    *(uint8_t*)0x7fff001feee5 = t345;
    *(uint8_t*)0x7fff001feee4 = t346;
    *(uint8_t*)0x7fff001feee3 = t347;
    *(uint8_t*)0x7fff001feee2 = t348;
    *(uint8_t*)0x7fff001feee1 = t349;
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
    *(uint8_t*)0x7fff001feeff = t350;
    *(uint8_t*)0x7fff001feefe = t351;
    *(uint8_t*)0x7fff001feefd = t352;
    *(uint8_t*)0x7fff001feefc = t353;
    *(uint8_t*)0x7fff001feefb = t354;
    *(uint8_t*)0x7fff001feefa = t355;
    *(uint8_t*)0x7fff001feef9 = t356;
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
    *(uint8_t*)0x7fff001fef0f = t357;
    *(uint8_t*)0x7fff001fef0e = t358;
    *(uint8_t*)0x7fff001fef0d = t359;
    *(uint8_t*)0x7fff001fef0c = t360;
    *(uint8_t*)0x7fff001fef0b = t361;
    *(uint8_t*)0x7fff001fef0a = t362;
    *(uint8_t*)0x7fff001fef09 = t363;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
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
    *(uint8_t*)0x7fff001fef37 = t364;
    *(uint8_t*)0x7fff001fef36 = t365;
    *(uint8_t*)0x7fff001fef35 = t366;
    *(uint8_t*)0x7fff001fef34 = t367;
    *(uint8_t*)0x7fff001fef33 = t368;
    *(uint8_t*)0x7fff001fef32 = t369;
    *(uint8_t*)0x7fff001fef31 = t370;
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
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t371;
    *(uint8_t*)0x7fff001fef66 = t372;
    *(uint8_t*)0x7fff001fef65 = t373;
    *(uint8_t*)0x7fff001fef64 = t374;
    *(uint8_t*)0x7fff001fef63 = t375;
    *(uint8_t*)0x7fff001fef62 = t376;
    *(uint8_t*)0x7fff001fef61 = t377;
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
    *(uint8_t*)0x7fff001fef7f = t378;
    *(uint8_t*)0x7fff001fef7e = t379;
    *(uint8_t*)0x7fff001fef7d = t380;
    *(uint8_t*)0x7fff001fef7c = t381;
    *(uint8_t*)0x7fff001fef7b = t382;
    *(uint8_t*)0x7fff001fef7a = t383;
    *(uint8_t*)0x7fff001fef79 = t384;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t385;
    *(uint8_t*)0x7fff001fefbe = t386;
    *(uint8_t*)0x7fff001fefbd = t387;
    *(uint8_t*)0x7fff001fefbc = t388;
    *(uint8_t*)0x7fff001fefbb = t389;
    *(uint8_t*)0x7fff001fefba = t390;
    *(uint8_t*)0x7fff001fefb9 = t391;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ee64b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ce2eae: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ce2ebf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180adf2a9: push rbp
    *(uint8_t*)0x7fff001fee37 = t385;
    *(uint8_t*)0x7fff001fee36 = t386;
    *(uint8_t*)0x7fff001fee35 = t387;
    *(uint8_t*)0x7fff001fee34 = t388;
    *(uint8_t*)0x7fff001fee33 = t389;
    *(uint8_t*)0x7fff001fee32 = t390;
    *(uint8_t*)0x7fff001fee31 = t391;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180adf2b7: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x180adf2c5: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v2807;

    // 0x180adf2fc: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5199ee75f9a127cd;

    // 0x180adf30f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5199ee75f9a127ce;

    // 0x180adf316: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v2871;

    // 0x180adf33b: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v2916;

    // 0x180adf350: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t392;
    *(uint8_t*)0x7fff001fedee = t393;
    *(uint8_t*)0x7fff001feded = t394;
    *(uint8_t*)0x7fff001fedec = t395;
    *(uint8_t*)0x7fff001fedeb = t396;
    *(uint8_t*)0x7fff001fedea = t397;
    *(uint8_t*)0x7fff001fede9 = t398;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x180adf367: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t399;
    *(uint8_t*)0x7fff001fede6 = t400;
    *(uint8_t*)0x7fff001fede5 = t401;
    *(uint8_t*)0x7fff001fede4 = t402;
    *(uint8_t*)0x7fff001fede3 = t403;
    *(uint8_t*)0x7fff001fede2 = t404;
    *(uint8_t*)0x7fff001fede1 = t405;
    *(uint64_t*)0x7fff001fede0 = v2822;

    // 0x180adf39a: cmp rsi, rdi
    *(bytes<0>*)<sym> = t406;

    // 0x180adf39d: adc r15d, r10d
    *(bytes<0>*)<sym> = t407;

    // 0x180adf3a0: lea esi, [r14 + r15*2]
    *(bytes<0>*)<sym> = t408;

    // 0x180adf3a4: and esi, ebx
    *(bytes<0>*)<sym> = t409;

    // 0x180adf3a6: cmp rcx, r8
    *(bytes<0>*)<sym> = t410;

    // 0x180adf3a9: adc r15d, r11d
    *(bytes<0>*)<sym> = t411;

    // 0x180adf3af: cmp rcx, rax
    *(bytes<0>*)<sym> = t412;

    // 0x180adf3b2: sbb r15d, esi
    *(bytes<0>*)<sym> = t413;

    // 0x180adf3bc: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t414;
    *(uint8_t*)0x7fff001fedfe = t415;
    *(uint8_t*)0x7fff001fedfd = t416;
    *(uint8_t*)0x7fff001fedfc = t417;
    *(uint8_t*)0x7fff001fedfb = t418;
    *(uint8_t*)0x7fff001fedfa = t419;
    *(uint8_t*)0x7fff001fedf9 = t420;
    *(uint64_t*)0x7fff001fedf8 = v3139;

    // 0x180adf3cc: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf2baf699e4bc3b4e;

    // 0x180adf3e1: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb66d734db3fa29f4;

    // 0x180adf3e7: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3195;

    // 0x180adf49b: mov qword ptr [rbp - 0xd8], r11
    *(uint64_t*)0x7fff001fed58 = v3295;

    // 0x180adf4b9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfb1eec3c4a7a0903;

    // 0x180adf4bf: mov dword ptr [rbp - 0x60], edx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x180adf4c6: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3477;

    // 0x180adf4d8: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x64d3c8af8d854b6d;

    // 0x180adf4df: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3514;

    // 0x180adf4e9: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3527;

    // 0x180adf4fb: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xdc652c7f7e5933fa;

    // 0x180adf502: mov dword ptr [rbp - 0x5c], edi
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x180adf508: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3573;

    // 0x180adf56d: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v2824;

    // 0x180adf577: mov qword ptr [rbp - 0xe0], r15
    *(uint64_t*)0x7fff001fed50 = v3176;

    // 0x180adf591: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9cdf61757723c5b5;

    // 0x180adf5a9: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v3643;

    // 0x180adf5d2: mov qword ptr [rbp - 0xd0], r14
    *(uint64_t*)0x7fff001fed60 = v3734;

    // 0x180adf5e5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7ef052a66129d8f4;

    // 0x180adf5ef: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3851;

    // 0x180adf63b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x981d3bc74fb27f09;

    // 0x180adf645: mov dword ptr [rbp - 0xf4], r8d
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x180adf6bc: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4078;

    // 0x180adf6df: cmp r8, rcx
    *(bytes<0>*)<sym> = t421;

    // 0x180adf6e6: mov r14d, r10d
    *(bytes<0>*)<sym> = t422;

    // 0x180adf6e9: mov dword ptr [rbp - 0xf0], r10d
    *(uint32_t*)0x7fff001fed40 = t422;

    // 0x180adf6fa: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t423;
    *(uint8_t*)0x7fff001fed16 = t424;
    *(uint8_t*)0x7fff001fed15 = t425;
    *(uint8_t*)0x7fff001fed14 = t426;
    *(uint8_t*)0x7fff001fed13 = t427;
    *(uint8_t*)0x7fff001fed12 = t428;
    *(uint8_t*)0x7fff001fed11 = t429;
    *(uint64_t*)0x7fff001fed10 = v3970;

    // 0x180adf726: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t430;
    *(uint8_t*)0x7fff001fecee = t431;
    *(uint8_t*)0x7fff001feced = t432;
    *(uint8_t*)0x7fff001fecec = t433;
    *(uint8_t*)0x7fff001feceb = t434;
    *(uint8_t*)0x7fff001fecea = t435;
    *(uint8_t*)0x7fff001fece9 = t436;
    *(uint64_t*)0x7fff001fece8 = v4116;

    // 0x180adf737: cmp r11, rcx
    *(bytes<0>*)<sym> = t437;

    // 0x180adf73e: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee2e = t438;
    *(uint8_t*)0x7fff001fee2e = t438;

    // 0x180adf783: cmp r11, r8
    *(bytes<0>*)<sym> = t439;

    // 0x180adf78a: mov dword ptr [rbp - 0xec], r10d
    *(uint8_t*)0x7fff001fed44 = t440;
    *(uint32_t*)0x7fff001fed44 = t441;

    // 0x180adf795: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4341;

    // 0x180adf7b1: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4384;

    // 0x180adf7b9: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4402;

    // 0x180adf7c3: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4417;

    // 0x180adf7f7: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4467;

    // 0x180adf80f: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t442;
    *(uint8_t*)0x7fff001fee26 = t443;
    *(uint8_t*)0x7fff001fee25 = t444;
    *(uint8_t*)0x7fff001fee24 = t445;
    *(uint8_t*)0x7fff001fee23 = t446;
    *(uint8_t*)0x7fff001fee22 = t447;
    *(uint8_t*)0x7fff001fee21 = t448;
    *(uint64_t*)0x7fff001fee20 = v4482;

    // 0x180adf81e: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t449;
    *(uint8_t*)0x7fff001fedf6 = t450;
    *(uint8_t*)0x7fff001fedf5 = t451;
    *(uint8_t*)0x7fff001fedf4 = t452;
    *(uint8_t*)0x7fff001fedf3 = t453;
    *(uint8_t*)0x7fff001fedf2 = t454;
    *(uint8_t*)0x7fff001fedf1 = t455;
    *(uint64_t*)0x7fff001fedf0 = v4486;

    // 0x180adf830: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf2baf699e4bc3b4d;

    // 0x180adf873: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t456;
    *(uint8_t*)0x7fff001fed7e = t457;
    *(uint8_t*)0x7fff001fed7d = t458;
    *(uint8_t*)0x7fff001fed7c = t459;
    *(uint8_t*)0x7fff001fed7b = t460;
    *(uint8_t*)0x7fff001fed7a = t461;
    *(uint8_t*)0x7fff001fed79 = t462;
    *(uint64_t*)0x7fff001fed78 = v4591;

    // 0x180adf884: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xb66d734db3fa29f3;

    // 0x180adf89c: lea eax, [r11 + rdx]
    *(bytes<0>*)<sym> = t463;

    // 0x180adf8a6: lea r9d, [rax + r14]
    *(bytes<0>*)<sym> = t464;

    // 0x180adf8aa: and eax, r14d
    *(bytes<0>*)<sym> = t465;

    // 0x180adf8ad: add eax, eax
    *(bytes<0>*)<sym> = t466;

    // 0x180adf8b2: sub r9d, eax
    *(bytes<0>*)<sym> = t467;

    // 0x180adf8b9: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v4684;

    // 0x180adf8cd: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4701;

    // 0x180adf8da: mov esi, r14d
    *(bytes<0>*)<sym> = t468;

    // 0x180adf8dd: and esi, r8d
    *(bytes<0>*)<sym> = t469;

    // 0x180adf8e8: and ecx, r8d
    *(bytes<0>*)<sym> = t470;

    // 0x180adf8eb: and r15d, r8d
    *(bytes<0>*)<sym> = t471;

    // 0x180adf8ee: and r9d, r8d
    *(bytes<0>*)<sym> = t472;

    // 0x180adf8fc: mov edi, edx
    *(bytes<0>*)<sym> = t473;

    // 0x180adf8fe: and edi, r8d
    *(bytes<0>*)<sym> = t474;

    // 0x180adf901: mov dword ptr [rbp - 0x18], edi
    *(uint8_t*)0x7fff001fee1b = t475;
    *(uint8_t*)0x7fff001fee1a = t476;
    *(uint8_t*)0x7fff001fee19 = t477;
    *(uint32_t*)0x7fff001fee18 = v4786;

    // 0x180adf910: cmp ebx, ecx
    *(bytes<0>*)<sym> = t478;

    // 0x180adf918: cmp esi, r15d
    *(bytes<0>*)<sym> = t479;

    // 0x180adf91e: add r11d, edi
    *(bytes<0>*)<sym> = t480;

    // 0x180adf92b: shr ecx, 0x1c
    *(bytes<0>*)<sym> = t481;

    // 0x180adf92e: lea r10d, [rcx + rax*2]
    *(bytes<0>*)<sym> = t482;

    // 0x180adf932: and r10d, esi
    *(bytes<0>*)<sym> = t483;

    // 0x180adf935: add edx, ebx
    *(bytes<0>*)<sym> = t484;

    // 0x180adf937: add edx, eax
    *(bytes<0>*)<sym> = t485;

    // 0x180adf93c: and r13d, r8d
    *(bytes<0>*)<sym> = t486;

    // 0x180adf941: and esi, r8d
    *(bytes<0>*)<sym> = t487;

    // 0x180adf946: cmp r9d, r15d
    *(bytes<0>*)<sym> = t488;

    // 0x180adf94c: add r10d, ecx
    *(bytes<0>*)<sym> = t489;

    // 0x180adf94f: sub edx, r10d
    *(bytes<0>*)<sym> = t490;

    // 0x180adf955: and r15d, r8d
    *(bytes<0>*)<sym> = t491;

    // 0x180adf963: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t492;
    *(uint8_t*)0x7fff001fed96 = t493;
    *(uint8_t*)0x7fff001fed95 = t494;
    *(uint8_t*)0x7fff001fed94 = t495;
    *(uint8_t*)0x7fff001fed93 = t496;
    *(uint8_t*)0x7fff001fed92 = t497;
    *(uint8_t*)0x7fff001fed91 = t498;
    *(uint64_t*)0x7fff001fed90 = v4993;

    // 0x180adf97a: cmp r12d, esi
    *(bytes<0>*)<sym> = t499;

    // 0x180adf981: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = t487;

    // 0x180adf992: cmp dword ptr [rbp - 0x18], r13d
    *(bytes<0>*)<sym> = t500;

    // 0x180adf9a5: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v5078;

    // 0x180adf9ad: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t501;
    *(uint8_t*)0x7fff001fed06 = t502;
    *(uint8_t*)0x7fff001fed05 = t503;
    *(uint8_t*)0x7fff001fed04 = t504;
    *(uint8_t*)0x7fff001fed03 = t505;
    *(uint8_t*)0x7fff001fed02 = t506;
    *(uint8_t*)0x7fff001fed01 = t507;
    *(uint64_t*)0x7fff001fed00 = v5091;

    // 0x180adf9b8: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = t508;
    *(uint8_t*)0x7fff001fecfe = t509;
    *(uint8_t*)0x7fff001fecfd = t510;
    *(uint8_t*)0x7fff001fecfc = t511;
    *(uint8_t*)0x7fff001fecfb = t512;
    *(uint8_t*)0x7fff001fecfa = t513;
    *(uint8_t*)0x7fff001fecf9 = t514;
    *(uint64_t*)0x7fff001fecf8 = v5104;

    // 0x180adf9c6: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = t515;
    *(uint8_t*)0x7fff001fecf6 = t516;
    *(uint8_t*)0x7fff001fecf5 = t517;
    *(uint8_t*)0x7fff001fecf4 = t518;
    *(uint8_t*)0x7fff001fecf3 = t519;
    *(uint8_t*)0x7fff001fecf2 = t520;
    *(uint8_t*)0x7fff001fecf1 = t521;
    *(uint64_t*)0x7fff001fecf0 = v5117;

    // 0x180adf9d4: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v5130;

    // 0x180adf9e2: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = t522;
    *(uint8_t*)0x7fff001fece6 = t523;
    *(uint8_t*)0x7fff001fece5 = t524;
    *(uint8_t*)0x7fff001fece4 = t525;
    *(uint8_t*)0x7fff001fece3 = t526;
    *(uint8_t*)0x7fff001fece2 = t527;
    *(uint8_t*)0x7fff001fece1 = t528;
    *(uint64_t*)0x7fff001fece0 = v5143;

    // 0x180adf9f0: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v5156;

    // 0x180adf9fb: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t529;
    *(uint8_t*)0x7fff001fed0e = t530;
    *(uint8_t*)0x7fff001fed0d = t531;
    *(uint8_t*)0x7fff001fed0c = t532;
    *(uint8_t*)0x7fff001fed0b = t533;
    *(uint8_t*)0x7fff001fed0a = t534;
    *(uint8_t*)0x7fff001fed09 = t535;
    *(uint64_t*)0x7fff001fed08 = v5169;

    // 0x180adfa09: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5182;

    // 0x180adfa17: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5195;

    // 0x180adfa33: mov qword ptr [r13 + r11], r12
    *(uint8_t*)0x7fff001fed27 = t536;
    *(uint8_t*)0x7fff001fed26 = t537;
    *(uint8_t*)0x7fff001fed25 = t538;
    *(uint8_t*)0x7fff001fed24 = t539;
    *(uint8_t*)0x7fff001fed23 = t540;
    *(uint8_t*)0x7fff001fed22 = t541;
    *(uint8_t*)0x7fff001fed21 = t542;
    *(uint64_t*)0x7fff001fed20 = v5212;

    // 0x180adfa38: add eax, ebx
    *(bytes<0>*)<sym> = t543;

    // 0x180adfa3a: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t544;

    // 0x180adfa48: shr esi, 0x1c
    *(bytes<0>*)<sym> = t545;

    // 0x180adfa4b: lea edi, [r8 + r8]
    *(bytes<0>*)<sym> = t546;

    // 0x180adfa62: cmp r15d, r14d
    *(bytes<0>*)<sym> = t547;

    // 0x180adfa68: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = t548;

    // 0x180adfa95: movzx ecx, r8b
    *(bytes<0>*)<sym> = t549;
    *(bytes<0>*)<sym> = t550;

    // 0x180adfab1: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v5396;

    // 0x180adfad6: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5439;

    // 0x180adfaeb: mov qword ptr [rdx + rcx], rax
    *(uint64_t*)0x7fff001fed20 = v5458;

    // 0x180adfb76: mov dword ptr [rbp - 0x38], edx
    *(uint32_t*)0x7fff001fedf8 = 0x6e0c9627;

    // 0x180adfcae: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v6031;

    // 0x180adfd36: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v6166;

    // 0x180adfd5e: mov qword ptr [r15 + rcx], r9
    *(uint64_t*)0x7fff001fed20 = v6124;

    // 0x180adfd6f: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v6228;

    // 0x180adfd83: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v6249;

    // 0x180adfda5: mov qword ptr [rbp - 0xc0], r15
    *(uint64_t*)0x7fff001fed70 = v6287;

    // 0x180adfdb0: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v6306;

    // 0x180adfdbe: mov word ptr [rcx + rsi], dx
    *(uint16_t*)0x7fff001fed20 = 0x3eec;

    // 0x180adfe15: mov qword ptr [rax + rdx], r12
    *(uint64_t*)0x7fff001fed20 = v6122;

    // 0x180adfe21: movdqu xmmword ptr [r8 + r10], xmm1
    *(uint8_t*)0x7fff001fed2f = 0xff;
    *(uint8_t*)0x7fff001fed2e = 0xff;
    *(uint8_t*)0x7fff001fed2d = 0xff;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0xff;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint8_t*)0x7fff001fed28 = 0xff;
    *(uint128_t*)0x7fff001fed20 = 0xffffffffffffffffc99f2461f9e5a39e;

    // 0x180adfe7e: mov qword ptr [rsi + rax], rcx
    *(uint64_t*)0x7fff001fed20 = v6538;

    // 0x180adfe99: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6570;

    // 0x180adfec8: mov dword ptr [rcx + rdx], eax
    *(uint32_t*)0x7fff001fed20 = 0xfd3fb3fe;

    // 0x180adfefb: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0xfd;
    *(uint8_t*)0x7fff001fed1a = 0x3f;
    *(uint8_t*)0x7fff001fed19 = 0xb3;
    *(uint64_t*)0x7fff001fed18 = v6684;

    // 0x180ae0068: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v7104;

    // 0x180ae00be: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf0354e91d49e5bb6;

    // 0x180ae00f7: mov qword ptr [rcx + rax], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v6858;

    // 0x180ae010f: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v7298;

    // 0x180ae011d: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v7280;

    // 0x180ae012c: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v7341;

    // 0x180ae0256: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v7704;

    // 0x180ae0292: mov qword ptr [rax], rdi
    *(uint64_t*)0x7fff001fee40 = v7712;

    // 0x180ae0295: mov qword ptr [rax + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t551;
    *(uint8_t*)0x7fff001fee7e = t552;
    *(uint8_t*)0x7fff001fee7d = t553;
    *(uint8_t*)0x7fff001fee7c = t554;
    *(uint8_t*)0x7fff001fee7b = t555;
    *(uint8_t*)0x7fff001fee7a = t556;
    *(uint8_t*)0x7fff001fee79 = t557;
    *(uint64_t*)0x7fff001fee78 = v7778;

    // 0x180ae03cb: mov qword ptr [rax + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t558;
    *(uint8_t*)0x7fff001feebe = t559;
    *(uint8_t*)0x7fff001feebd = t560;
    *(uint8_t*)0x7fff001feebc = t561;
    *(uint8_t*)0x7fff001feebb = t562;
    *(uint8_t*)0x7fff001feeba = t563;
    *(uint8_t*)0x7fff001feeb9 = t564;
    *(uint64_t*)0x7fff001feeb8 = v8138;

    // 0x180ae03f2: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v7417;

    // 0x180ae049a: mov qword ptr [r15 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t565;
    *(uint8_t*)0x7fff001feec6 = t566;
    *(uint8_t*)0x7fff001feec5 = t567;
    *(uint8_t*)0x7fff001feec4 = t568;
    *(uint8_t*)0x7fff001feec3 = t569;
    *(uint8_t*)0x7fff001feec2 = t570;
    *(uint8_t*)0x7fff001feec1 = t571;
    *(uint64_t*)0x7fff001feec0 = v8398;

    // 0x180ae04d9: mov qword ptr [r15 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t572;
    *(uint8_t*)0x7fff001fef0e = t573;
    *(uint8_t*)0x7fff001fef0d = t574;
    *(uint8_t*)0x7fff001fef0c = t575;
    *(uint8_t*)0x7fff001fef0b = t576;
    *(uint8_t*)0x7fff001fef0a = t577;
    *(uint8_t*)0x7fff001fef09 = t578;
    *(uint64_t*)0x7fff001fef08 = v8462;

    // 0x180ae058c: mov qword ptr [r15 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v8719;

    // 0x180ae0615: mov ecx, dword ptr [rbp - 0xec]
    *(bytes<0>*)<sym> = t441;

    // 0x180ae0624: mov esi, ecx
    *(bytes<0>*)<sym> = t579;

    // 0x180ae062f: mov r8d, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = t422;

    // 0x180ae0682: mov qword ptr [r15 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v9027;

    // 0x180ae0689: mov qword ptr [r15 + 0x180], rdi
    *(uint64_t*)0x7fff001fefc0 = v9019;

    // 0x180ae0697: mov qword ptr [r15 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v9057;

    // 0x180ae073d: mov qword ptr [r15 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v9216;

    // 0x180ae0784: mov qword ptr [r15 + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v9273;

    // 0x180ae07be: mov qword ptr [r15 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v9340;

    // 0x1804e336a: push rbp
    *(uint8_t*)0x7fff001fee37 = t580;
    *(uint8_t*)0x7fff001fee36 = t581;
    *(uint8_t*)0x7fff001fee35 = t582;
    *(uint8_t*)0x7fff001fee34 = t583;
    *(uint8_t*)0x7fff001fee33 = t584;
    *(uint8_t*)0x7fff001fee32 = t585;
    *(uint8_t*)0x7fff001fee31 = t586;
    *(uint64_t*)0x7fff001fee30 = v9561;

    // 0x1804e3399: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd2f76b06a4709759;

    // 0x1804e33ac: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd2f76b06a470975a;

    // 0x1804e33bf: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v9588;

    // 0x1804e33ea: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xbd9072ddd38444f1;

    // 0x1804e33f1: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9696;

    // 0x1804e3404: cmp r14, r10
    *(bytes<0>*)<sym> = 0xbd9072ddd38444f2;

    // 0x1804e343c: cmp r14, r10
    *(bytes<0>*)<sym> = 0x6b80ecef0717ecb8;

    // 0x1804e3450: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0xe;
    *(uint8_t*)0x7fff001fedc6 = 0xaa;
    *(uint8_t*)0x7fff001fedc5 = 0x6f;
    *(uint8_t*)0x7fff001fedc4 = 0xec;
    *(uint8_t*)0x7fff001fedc3 = 0xfc;
    *(uint8_t*)0x7fff001fedc2 = 0x6f;
    *(uint8_t*)0x7fff001fedc1 = 0x69;
    *(uint64_t*)0x7fff001fedc0 = v9810;

    // 0x1804e345a: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v9551;

    // 0x1804e3463: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t587;
    *(uint8_t*)0x7fff001fee2e = t588;
    *(uint8_t*)0x7fff001fee2d = t589;
    *(uint8_t*)0x7fff001fee2c = t590;
    *(uint8_t*)0x7fff001fee2b = t591;
    *(uint8_t*)0x7fff001fee2a = t592;
    *(uint8_t*)0x7fff001fee29 = t593;
    *(uint64_t*)0x7fff001fee28 = v9850;

    // 0x1804e3476: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t594;
    *(uint8_t*)0x7fff001fee16 = t595;
    *(uint8_t*)0x7fff001fee15 = t596;
    *(uint8_t*)0x7fff001fee14 = t597;
    *(uint8_t*)0x7fff001fee13 = t598;
    *(uint8_t*)0x7fff001fee12 = t599;
    *(uint8_t*)0x7fff001fee11 = t600;
    *(uint64_t*)0x7fff001fee10 = v9877;

    // 0x1804e347f: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t601;
    *(uint8_t*)0x7fff001fed6e = t602;
    *(uint8_t*)0x7fff001fed6d = t603;
    *(uint8_t*)0x7fff001fed6c = t604;
    *(uint8_t*)0x7fff001fed6b = t605;
    *(uint8_t*)0x7fff001fed6a = t606;
    *(uint8_t*)0x7fff001fed69 = t607;
    *(uint64_t*)0x7fff001fed68 = v9890;

    // 0x1804e348e: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t608;
    *(uint8_t*)0x7fff001fed56 = t609;
    *(uint8_t*)0x7fff001fed55 = t610;
    *(uint8_t*)0x7fff001fed54 = t611;
    *(uint8_t*)0x7fff001fed53 = t612;
    *(uint8_t*)0x7fff001fed52 = t613;
    *(uint8_t*)0x7fff001fed51 = t614;
    *(uint64_t*)0x7fff001fed50 = v9903;

    // 0x1804e34a5: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t615;
    *(uint8_t*)0x7fff001fed4e = t616;
    *(uint8_t*)0x7fff001fed4d = t617;
    *(uint8_t*)0x7fff001fed4c = t618;
    *(uint8_t*)0x7fff001fed4b = t619;
    *(uint8_t*)0x7fff001fed4a = t620;
    *(uint8_t*)0x7fff001fed49 = t621;
    *(uint64_t*)0x7fff001fed48 = v9918;

    // 0x1804e34bc: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t622;
    *(uint8_t*)0x7fff001fee1e = t623;
    *(uint8_t*)0x7fff001fee1d = t624;
    *(uint8_t*)0x7fff001fee1c = t625;
    *(uint8_t*)0x7fff001fee1b = t626;
    *(uint8_t*)0x7fff001fee1a = t627;
    *(uint8_t*)0x7fff001fee19 = t628;
    *(uint64_t*)0x7fff001fee18 = v9933;

    // 0x1804e34c8: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9946;

    // 0x1804e3507: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0xef;
    *(uint8_t*)0x7fff001fed66 = 0x6e;
    *(uint8_t*)0x7fff001fed65 = 0xcd;
    *(uint8_t*)0x7fff001fed64 = 0x67;
    *(uint8_t*)0x7fff001fed63 = 0x1a;
    *(uint8_t*)0x7fff001fed62 = 0x37;
    *(uint8_t*)0x7fff001fed61 = 0x38;
    *(uint64_t*)0x7fff001fed60 = v9993;

    // 0x1804e352e: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x82;
    *(uint8_t*)0x7fff001fed5e = 0x62;
    *(uint8_t*)0x7fff001fed5d = 0xcd;
    *(uint8_t*)0x7fff001fed5c = 0x30;
    *(uint8_t*)0x7fff001fed5b = 0x3c;
    *(uint8_t*)0x7fff001fed5a = 0x55;
    *(uint8_t*)0x7fff001fed59 = 0xaf;
    *(uint64_t*)0x7fff001fed58 = v10033;

    // 0x1804e3549: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x9;
    *(uint8_t*)0x7fff001fed7e = 0x27;
    *(uint8_t*)0x7fff001fed7d = 0xc9;
    *(uint8_t*)0x7fff001fed7c = 0x18;
    *(uint8_t*)0x7fff001fed7b = 0xa8;
    *(uint8_t*)0x7fff001fed7a = 0xee;
    *(uint8_t*)0x7fff001fed79 = 0x73;
    *(uint64_t*)0x7fff001fed78 = v10029;

    // 0x1804e3569: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v10125;

    // 0x1804e35cf: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v9867;

    // 0x1804e35d7: mov dword ptr [r8 + rax], ebx
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint32_t*)0x7fff001ff030 = 0x0;

    // 0x1804e3606: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v9916;

    // 0x1804e3620: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10358;

    // 0x1804e36a6: mov qword ptr [rcx + rax], r10
    *(uint8_t*)0x7fff001ff027 = t629;
    *(uint8_t*)0x7fff001ff026 = t630;
    *(uint8_t*)0x7fff001ff025 = t631;
    *(uint8_t*)0x7fff001ff024 = t632;
    *(uint8_t*)0x7fff001ff023 = t633;
    *(uint8_t*)0x7fff001ff022 = t634;
    *(uint8_t*)0x7fff001ff021 = t635;
    *(uint64_t*)0x7fff001ff020 = v9931;

    // 0x1804e37cb: cmp r11, rax
    *(bytes<0>*)<sym> = 0x26e2d1771cfef03c;

    // 0x1804e37db: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10860;

    // 0x1804e3843: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10988;

    // 0x1804e3868: cmp r14, rcx
    *(bytes<0>*)<sym> = t636;

    // 0x1804e38ad: cmp rbx, rcx
    *(bytes<0>*)<sym> = t637;

    // 0x1804e38ec: cmp r14, rcx
    *(bytes<0>*)<sym> = t638;

    // 0x1804e38f7: and ecx, edx
    *(bytes<0>*)<sym> = t639;

    // 0x1804e38ff: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11210;

    // 0x1804e392f: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t640;
    *(uint8_t*)0x7fff001fed8e = t641;
    *(uint8_t*)0x7fff001fed8d = t642;
    *(uint8_t*)0x7fff001fed8c = t643;
    *(uint8_t*)0x7fff001fed8b = t644;
    *(uint8_t*)0x7fff001fed8a = t645;
    *(uint8_t*)0x7fff001fed89 = t646;
    *(uint64_t*)0x7fff001fed88 = v11279;

    // 0x1804e39ae: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x28;
    *(uint8_t*)0x7fff001fedf6 = 0xa7;
    *(uint8_t*)0x7fff001fedf5 = 0x84;
    *(uint8_t*)0x7fff001fedf4 = 0x20;
    *(uint8_t*)0x7fff001fedf3 = 0xd2;
    *(uint8_t*)0x7fff001fedf2 = 0xb5;
    *(uint8_t*)0x7fff001fedf1 = 0xb7;
    *(uint64_t*)0x7fff001fedf0 = v10373;

    // 0x1804e39c5: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11469;

    // 0x1804e39dc: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xea0eef15487a07d0;

    // 0x1804e3a1f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1ed5c5ead91e8e73;

    // 0x1804e3a61: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x186d40d33b20b214;

    // 0x1804e3a96: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11720;

    // 0x1804e3aa4: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x29;
    *(uint8_t*)0x7fff001fedae = 0x96;
    *(uint8_t*)0x7fff001fedad = 0xd8;
    *(uint8_t*)0x7fff001fedac = 0xd3;
    *(uint8_t*)0x7fff001fedab = 0xea;
    *(uint8_t*)0x7fff001fedaa = 0x8a;
    *(uint8_t*)0x7fff001feda9 = 0xb1;
    *(uint64_t*)0x7fff001feda8 = v11751;

    // 0x1804e3b8e: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12019;

    // 0x1804e3bd8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804e3bee: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12126;

    // 0x1804e3c1e: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0xb0;
    *(uint8_t*)0x7fff001fedb6 = 0x39;
    *(uint8_t*)0x7fff001fedb5 = 0xdc;
    *(uint8_t*)0x7fff001fedb4 = 0x96;
    *(uint8_t*)0x7fff001fedb3 = 0x45;
    *(uint8_t*)0x7fff001fedb2 = 0x5;
    *(uint8_t*)0x7fff001fedb1 = 0xd6;
    *(uint64_t*)0x7fff001fedb0 = v12195;

    // 0x1804e3c59: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x47;
    *(uint8_t*)0x7fff001fee26 = 0x29;
    *(uint8_t*)0x7fff001fee25 = 0x8b;
    *(uint8_t*)0x7fff001fee24 = 0x32;
    *(uint8_t*)0x7fff001fee23 = 0xe1;
    *(uint8_t*)0x7fff001fee22 = 0xb5;
    *(uint8_t*)0x7fff001fee21 = 0x33;
    *(uint64_t*)0x7fff001fee20 = v12287;

    // 0x1804e3c6a: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12312;

    // 0x1804e3c6e: lea r15d, [r12 + rsi]
    *(bytes<0>*)<sym> = t647;

    // 0x1804e3c90: mov edi, esi
    *(bytes<0>*)<sym> = t647;

    // 0x1804e3c92: and edi, ecx
    *(bytes<0>*)<sym> = t648;

    // 0x1804e3c94: and r9d, ecx
    *(bytes<0>*)<sym> = t649;

    // 0x1804e3c9a: and r13d, ecx
    *(bytes<0>*)<sym> = t649;

    // 0x1804e3c9d: add r15d, 0x268be2
    *(bytes<0>*)<sym> = t650;

    // 0x1804e3ca4: and r15d, ecx
    *(bytes<0>*)<sym> = t651;

    // 0x1804e3cb5: lea r8d, [r11 + r12]
    *(bytes<0>*)<sym> = t652;

    // 0x1804e3cb9: and r12d, ecx
    *(bytes<0>*)<sym> = t653;

    // 0x1804e3cbe: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804e3cc7: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804e3cd4: and edi, ecx
    *(bytes<0>*)<sym> = t654;

    // 0x1804e3cdf: and r9d, ecx
    *(bytes<0>*)<sym> = t654;

    // 0x1804e3ce2: cmp r15d, r13d
    *(bytes<0>*)<sym> = t655;

    // 0x1804e3ce5: adc r8d, 0x75d577
    *(bytes<0>*)<sym> = t656;

    // 0x1804e3cec: and ecx, r8d
    *(bytes<0>*)<sym> = t657;

    // 0x1804e3d17: cmp r12d, edi
    *(bytes<0>*)<sym> = t658;

    // 0x1804e3d23: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804e3d31: or r12d, eax
    *(bytes<0>*)<sym> = t659;

    // 0x1804e3d36: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804e3d43: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804e3d54: add r13d, r8d
    *(bytes<0>*)<sym> = t660;

    // 0x1804e3d57: cmp ecx, r9d
    *(bytes<0>*)<sym> = t661;

    // 0x1804e3d5a: adc r13d, r12d
    *(bytes<0>*)<sym> = t662;

    // 0x1804e3d6d: add r13d, 0x1e2ed
    *(bytes<0>*)<sym> = t663;

    // 0x1804e3e04: cmp r8, rsi
    *(bytes<0>*)<sym> = t664;

    // 0x1804e3e0b: add edi, r9d
    *(bytes<0>*)<sym> = t665;

    // 0x1804e3e11: cmp rcx, rbx
    *(bytes<0>*)<sym> = t666;

    // 0x1804e3e14: adc edi, r14d
    *(bytes<0>*)<sym> = t667;

    // 0x1804e3e17: cmp rsi, r11
    *(bytes<0>*)<sym> = t668;

    // 0x1804e3e22: mov qword ptr [r9], rsi
    *(uint8_t*)0x7fff001fee47 = 0x47;
    *(uint8_t*)0x7fff001fee46 = 0x29;
    *(uint8_t*)0x7fff001fee45 = 0x8b;
    *(uint8_t*)0x7fff001fee44 = 0x32;
    *(uint8_t*)0x7fff001fee43 = 0xe1;
    *(uint8_t*)0x7fff001fee42 = 0xb5;
    *(uint8_t*)0x7fff001fee41 = 0x33;
    *(uint64_t*)0x7fff001fee40 = v13031;

    // 0x1804e3e25: mov qword ptr [r9 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t669;
    *(uint8_t*)0x7fff001fee4e = t670;
    *(uint8_t*)0x7fff001fee4d = t671;
    *(uint8_t*)0x7fff001fee4c = t672;
    *(uint8_t*)0x7fff001fee4b = t673;
    *(uint8_t*)0x7fff001fee4a = t674;
    *(uint8_t*)0x7fff001fee49 = t675;
    *(uint64_t*)0x7fff001fee48 = v12916;

    // 0x1804e3e29: sbb edi, r15d
    *(bytes<0>*)<sym> = t676;

    // 0x1804e3e2c: add edi, 0x1e2edeb
    *(bytes<0>*)<sym> = t677;

    // 0x1804e3e59: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v13109;

    // 0x1804e3e92: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13206;

    // 0x1804e3e9d: mov qword ptr [r9 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t678;
    *(uint8_t*)0x7fff001fee7e = t679;
    *(uint8_t*)0x7fff001fee7d = t680;
    *(uint8_t*)0x7fff001fee7c = t681;
    *(uint8_t*)0x7fff001fee7b = t682;
    *(uint8_t*)0x7fff001fee7a = t683;
    *(uint8_t*)0x7fff001fee79 = t684;
    *(uint64_t*)0x7fff001fee78 = v13228;

    // 0x1804e3f35: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x67;
    *(uint8_t*)0x7fff001fee16 = 0xa1;
    *(uint8_t*)0x7fff001fee15 = 0x2b;
    *(uint8_t*)0x7fff001fee14 = 0x3c;
    *(uint8_t*)0x7fff001fee13 = 0x47;
    *(uint8_t*)0x7fff001fee12 = 0xa6;
    *(uint8_t*)0x7fff001fee11 = 0x99;
    *(uint64_t*)0x7fff001fee10 = v13385;

    // 0x1804e3f98: mov qword ptr [rsi + 0x78], r8
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v13541;

    // 0x1804e400a: mov qword ptr [rsi + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x7f;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x1f;
    *(uint8_t*)0x7fff001feec1 = 0xf0;
    *(uint64_t*)0x7fff001feec0 = v13682;

    // 0x1804e40a7: mov qword ptr [rsi + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v13862;

    // 0x1804e40cc: mov qword ptr [rsi + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t685;
    *(uint8_t*)0x7fff001fef7e = t686;
    *(uint8_t*)0x7fff001fef7d = t687;
    *(uint8_t*)0x7fff001fef7c = t688;
    *(uint8_t*)0x7fff001fef7b = t689;
    *(uint8_t*)0x7fff001fef7a = t690;
    *(uint8_t*)0x7fff001fef79 = t691;
    *(uint64_t*)0x7fff001fef78 = v13930;

    // 0x1804e41ea: mov qword ptr [rdx + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v14238;

    // 0x1804e4263: mov qword ptr [rdx + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v14369;

    // 0x1804e4274: mov qword ptr [rdx + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v14388;

    // 0x1804e428f: mov qword ptr [rdx + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t692;
    *(uint8_t*)0x7fff001fefee = t693;
    *(uint8_t*)0x7fff001fefed = t694;
    *(uint8_t*)0x7fff001fefec = t695;
    *(uint8_t*)0x7fff001fefeb = t696;
    *(uint8_t*)0x7fff001fefea = t697;
    *(uint8_t*)0x7fff001fefe9 = t698;
    *(uint64_t*)0x7fff001fefe8 = v14411;

    // 0x180394919: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x49;
    *(uint64_t*)0x7fff001fee38 = 0x18039491e;

    // 0x180394926: call 0x1801a2aac
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x49;
    *(uint64_t*)0x7fff001feff8 = 0x18039492b;

    // 0x1801a2aac: push r15
    *(uint8_t*)0x7fff001feff7 = t699;
    *(uint8_t*)0x7fff001feff6 = t700;
    *(uint8_t*)0x7fff001feff5 = t701;
    *(uint8_t*)0x7fff001feff4 = t702;
    *(uint8_t*)0x7fff001feff3 = t703;
    *(uint8_t*)0x7fff001feff2 = t704;
    *(uint8_t*)0x7fff001feff1 = t705;
    *(uint64_t*)0x7fff001feff0 = v14656;

    // 0x1801a2aae: push r14
    *(uint8_t*)0x7fff001fefef = t706;
    *(uint8_t*)0x7fff001fefee = t707;
    *(uint8_t*)0x7fff001fefed = t708;
    *(uint8_t*)0x7fff001fefec = t709;
    *(uint8_t*)0x7fff001fefeb = t710;
    *(uint8_t*)0x7fff001fefea = t711;
    *(uint8_t*)0x7fff001fefe9 = t712;
    *(uint64_t*)0x7fff001fefe8 = v14660;

    // 0x1801a2ab0: push r13
    *(uint8_t*)0x7fff001fefe7 = t713;
    *(uint8_t*)0x7fff001fefe6 = t714;
    *(uint8_t*)0x7fff001fefe5 = t715;
    *(uint8_t*)0x7fff001fefe4 = t716;
    *(uint8_t*)0x7fff001fefe3 = t717;
    *(uint8_t*)0x7fff001fefe2 = t718;
    *(uint8_t*)0x7fff001fefe1 = t719;
    *(uint64_t*)0x7fff001fefe0 = v14680;

    // 0x1801a2ab2: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v14670;

    // 0x1801a2ab4: push rsi
    *(uint8_t*)0x7fff001fefd7 = t720;
    *(uint8_t*)0x7fff001fefd6 = t721;
    *(uint8_t*)0x7fff001fefd5 = t722;
    *(uint8_t*)0x7fff001fefd4 = t723;
    *(uint8_t*)0x7fff001fefd3 = t724;
    *(uint8_t*)0x7fff001fefd2 = t725;
    *(uint8_t*)0x7fff001fefd1 = t726;
    *(uint64_t*)0x7fff001fefd0 = v14676;

    // 0x1801a2ab5: push rdi
    *(uint8_t*)0x7fff001fefcf = t727;
    *(uint8_t*)0x7fff001fefce = t728;
    *(uint8_t*)0x7fff001fefcd = t729;
    *(uint8_t*)0x7fff001fefcc = t730;
    *(uint8_t*)0x7fff001fefcb = t731;
    *(uint8_t*)0x7fff001fefca = t732;
    *(uint8_t*)0x7fff001fefc9 = t733;
    *(uint64_t*)0x7fff001fefc8 = v14634;

    // 0x1801a2ab6: push rbp
    *(uint8_t*)0x7fff001fefc7 = t734;
    *(uint8_t*)0x7fff001fefc6 = t735;
    *(uint8_t*)0x7fff001fefc5 = t736;
    *(uint8_t*)0x7fff001fefc4 = t737;
    *(uint8_t*)0x7fff001fefc3 = t738;
    *(uint8_t*)0x7fff001fefc2 = t739;
    *(uint8_t*)0x7fff001fefc1 = t740;
    *(uint64_t*)0x7fff001fefc0 = v14690;

    // 0x1801a2ab7: push rbx
    *(uint8_t*)0x7fff001fefbf = t741;
    *(uint8_t*)0x7fff001fefbe = t742;
    *(uint8_t*)0x7fff001fefbd = t743;
    *(uint8_t*)0x7fff001fefbc = t744;
    *(uint8_t*)0x7fff001fefbb = t745;
    *(uint8_t*)0x7fff001fefba = t746;
    *(uint8_t*)0x7fff001fefb9 = t747;
    *(uint64_t*)0x7fff001fefb8 = v14668;

    // 0x1801a2abf: mov qword ptr [rsp + 0x78], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x7f;
    *(uint8_t*)0x7fff001fef9c = 0xff;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x1f;
    *(uint8_t*)0x7fff001fef99 = 0xf0;
    *(uint64_t*)0x7fff001fef98 = v14650;

    // 0x1801a2ac4: mov dword ptr [rsp + 0x3c], ecx
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x40;
    *(uint32_t*)0x7fff001fef5c = 0x40;

    // 0x1801a2b29: mov qword ptr [rax], r9
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v14662;

    // 0x1801a2b31: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fef87 = t748;
    *(uint8_t*)0x7fff001fef86 = t749;
    *(uint8_t*)0x7fff001fef85 = t750;
    *(uint8_t*)0x7fff001fef84 = t751;
    *(uint8_t*)0x7fff001fef83 = t752;
    *(uint8_t*)0x7fff001fef82 = t753;
    *(uint8_t*)0x7fff001fef81 = t754;
    *(uint64_t*)0x7fff001fef80 = v14640;

    // 0x1801a2b81: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001fefb7 = t755;
    *(uint8_t*)0x7fff001fefb6 = t756;
    *(uint8_t*)0x7fff001fefb5 = t757;
    *(uint8_t*)0x7fff001fefb4 = t758;
    *(uint8_t*)0x7fff001fefb3 = t759;
    *(uint8_t*)0x7fff001fefb2 = t760;
    *(uint8_t*)0x7fff001fefb1 = t761;
    *(uint64_t*)0x7fff001fefb0 = v14953;

    // 0x1801a2b9b: mov qword ptr [rsp + 0x30], r10
    *(uint8_t*)0x7fff001fef57 = t762;
    *(uint8_t*)0x7fff001fef56 = t763;
    *(uint8_t*)0x7fff001fef55 = t764;
    *(uint8_t*)0x7fff001fef54 = t765;
    *(uint8_t*)0x7fff001fef53 = t766;
    *(uint8_t*)0x7fff001fef52 = t767;
    *(uint8_t*)0x7fff001fef51 = t768;
    *(uint64_t*)0x7fff001fef50 = v15002;

    // 0x1801a2bad: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef4f = t769;
    *(uint8_t*)0x7fff001fef4e = t770;
    *(uint8_t*)0x7fff001fef4d = t771;
    *(uint8_t*)0x7fff001fef4c = t772;
    *(uint8_t*)0x7fff001fef4b = t773;
    *(uint8_t*)0x7fff001fef4a = t774;
    *(uint8_t*)0x7fff001fef49 = t775;
    *(uint64_t*)0x7fff001fef48 = v14974;

    // 0x1801a2bb2: call rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x80;
    *(uint8_t*)0x7fff001fef1a = 0x1a;
    *(uint8_t*)0x7fff001fef19 = 0x2b;
    *(uint64_t*)0x7fff001fef18 = 0x1801a2bb4;

    // 0xb92d03ea3cd44b94: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t776;
    *(uint8_t*)0xb92d03ea3cd44b94 = t776;

    // 0xb92d03ea3cd44b96: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t777;
    *(uint8_t*)0xb92d03ea3cd44b94 = t777;

    // 0xb92d03ea3cd44b98: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t778;
    *(uint8_t*)0xb92d03ea3cd44b94 = t778;

    // 0xb92d03ea3cd44b9a: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t779;
    *(uint8_t*)0xb92d03ea3cd44b94 = t779;

    // 0xb92d03ea3cd44b9c: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t780;
    *(uint8_t*)0xb92d03ea3cd44b94 = t780;

    // 0xb92d03ea3cd44b9e: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t781;
    *(uint8_t*)0xb92d03ea3cd44b94 = t781;

    // 0xb92d03ea3cd44ba0: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t782;
    *(uint8_t*)0xb92d03ea3cd44b94 = t782;

    // 0xb92d03ea3cd44ba2: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t783;
    *(uint8_t*)0xb92d03ea3cd44b94 = t783;

    // 0xb92d03ea3cd44ba4: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t784;
    *(uint8_t*)0xb92d03ea3cd44b94 = t784;

    // 0xb92d03ea3cd44ba6: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t785;
    *(uint8_t*)0xb92d03ea3cd44b94 = t785;

    // 0xb92d03ea3cd44ba8: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t786;
    *(uint8_t*)0xb92d03ea3cd44b94 = t786;

    // 0xb92d03ea3cd44baa: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t787;
    *(uint8_t*)0xb92d03ea3cd44b94 = t787;

    // 0xb92d03ea3cd44bac: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t788;
    *(uint8_t*)0xb92d03ea3cd44b94 = t788;

    // 0xb92d03ea3cd44bae: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t789;
    *(uint8_t*)0xb92d03ea3cd44b94 = t789;

    // 0xb92d03ea3cd44bb0: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t790;
    *(uint8_t*)0xb92d03ea3cd44b94 = t790;

    // 0xb92d03ea3cd44bb2: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t791;
    *(uint8_t*)0xb92d03ea3cd44b94 = t791;

    // 0xb92d03ea3cd44bb4: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t792;
    *(uint8_t*)0xb92d03ea3cd44b94 = t792;

    // 0xb92d03ea3cd44bb6: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t793;
    *(uint8_t*)0xb92d03ea3cd44b94 = t793;

    // 0xb92d03ea3cd44bb8: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t794;
    *(uint8_t*)0xb92d03ea3cd44b94 = t794;

    // 0xb92d03ea3cd44bba: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t795;
    *(uint8_t*)0xb92d03ea3cd44b94 = t795;

    // 0xb92d03ea3cd44bbc: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t796;
    *(uint8_t*)0xb92d03ea3cd44b94 = t796;

    // 0xb92d03ea3cd44bbe: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t797;
    *(uint8_t*)0xb92d03ea3cd44b94 = t797;

    // 0xb92d03ea3cd44bc0: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t798;
    *(uint8_t*)0xb92d03ea3cd44b94 = t798;

    // 0xb92d03ea3cd44bc2: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t799;
    *(uint8_t*)0xb92d03ea3cd44b94 = t799;

    // 0xb92d03ea3cd44bc4: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t800;
    *(uint8_t*)0xb92d03ea3cd44b94 = t800;

    // 0xb92d03ea3cd44bc6: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t801;
    *(uint8_t*)0xb92d03ea3cd44b94 = t801;

    // 0xb92d03ea3cd44bc8: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t802;
    *(uint8_t*)0xb92d03ea3cd44b94 = t802;

    // 0xb92d03ea3cd44bca: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t803;
    *(uint8_t*)0xb92d03ea3cd44b94 = t803;

    // 0xb92d03ea3cd44bcc: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t804;
    *(uint8_t*)0xb92d03ea3cd44b94 = t804;

    // 0xb92d03ea3cd44bce: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t805;
    *(uint8_t*)0xb92d03ea3cd44b94 = t805;

    // 0xb92d03ea3cd44bd0: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t806;
    *(uint8_t*)0xb92d03ea3cd44b94 = t806;

    // 0xb92d03ea3cd44bd2: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t807;
    *(uint8_t*)0xb92d03ea3cd44b94 = t807;

    // 0xb92d03ea3cd44bd4: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t808;
    *(uint8_t*)0xb92d03ea3cd44b94 = t808;

    // 0xb92d03ea3cd44bd6: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t809;
    *(uint8_t*)0xb92d03ea3cd44b94 = t809;

    // 0xb92d03ea3cd44bd8: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t810;
    *(uint8_t*)0xb92d03ea3cd44b94 = t810;

    // 0xb92d03ea3cd44bda: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t811;
    *(uint8_t*)0xb92d03ea3cd44b94 = t811;

    // 0xb92d03ea3cd44bdc: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t812;
    *(uint8_t*)0xb92d03ea3cd44b94 = t812;

    // 0xb92d03ea3cd44bde: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t813;
    *(uint8_t*)0xb92d03ea3cd44b94 = t813;

    // 0xb92d03ea3cd44be0: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t814;
    *(uint8_t*)0xb92d03ea3cd44b94 = t814;

    // 0xb92d03ea3cd44be2: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t815;
    *(uint8_t*)0xb92d03ea3cd44b94 = t815;

    // 0xb92d03ea3cd44be4: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t816;
    *(uint8_t*)0xb92d03ea3cd44b94 = t816;
```
