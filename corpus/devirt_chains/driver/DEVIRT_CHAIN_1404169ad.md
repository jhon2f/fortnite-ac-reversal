# Devirtualized pseudocode — chain driver_1404169ad

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404169ad` |
| seed | `0x251774d14ae52afe` |
| insns_emulated | `3625` |
| expected_insns | `968` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x600000001846` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 913 |
| raw mem_writes | 6269 |
| stmts after lifting | 2075 |
| constant-only writes before fold | 1022 |
| constant-only writes after fold  | 1022 |
| byte-stores coalesced | 98 |
| stmts killed by DCE | 500 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x600000001848
```

## CSE common sub-expressions

```
    t1 = (v3841 ^ v3839)
    t2 = (v3845 * v3839)
    t3 = (v3856 >> 0x3c)
    t4 = (v3865 >> 0x20)
    t5 = (v3867 >> (zext<64>(extract<7:0>(v3858)) & 0x3f))
    t6 = (v3874 ^ v3852)
    t7 = (v3890 ^ v3888)
    t8 = (v3894 * v3888)
    t9 = (v3905 >> 0x3c)
   t10 = (v3914 >> 0x20)
   t11 = (v3916 >> (zext<64>(extract<7:0>(v3907)) & 0x3f))
   t12 = (v3881 * v3839)
   t13 = (v3923 ^ v3901)
   t14 = (v3934 * v3888)
   t15 = (v3930 ^ v3941)
   t16 = (v3954 ^ v3952)
   t17 = (v3958 * v3952)
   t18 = (v3969 >> 0x3c)
   t19 = (v3978 >> 0x20)
   t20 = (v3980 >> (zext<64>(extract<7:0>(v3971)) & 0x3f))
   t21 = (v3994 + v3945)
   t22 = (v3987 ^ v3965)
   t23 = (v4004 * v3952)
   t24 = (v4011 ^ v3941)
   t25 = concat(0x0, ((v4030 == 1) ? 0x1 : 0x0))
   t26 = (v4040 ^ v4038)
   t27 = (v4053 * v4038)
   t28 = (v4064 >> 0x3c)
   t29 = (v4073 >> 0x20)
   t30 = (v4075 >> (zext<64>(extract<7:0>(v4066)) & 0x3f))
   t31 = (v4082 ^ v4060)
   t32 = (v4089 * v4038)
   t33 = (v4096 ^ v3941)
   t34 = concat(0x0, ((v4122 == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v4126)
   t36 = (v4138 ^ v4136)
   t37 = (v4140 * v4136)
   t38 = (v4151 >> 0x3c)
   t39 = (v4160 >> 0x20)
   t40 = (v4162 >> (zext<64>(extract<7:0>(v4153)) & 0x3f))
   t41 = (v4169 ^ v4147)
   t42 = (v4176 * v4136)
   t43 = (v4183 ^ v3941)
   t44 = concat(extract<63:8>(v4194), (((v4122 == 1) ? 0x1 : 0x0) & ((v4030 == 1) ? 0x1 : 0x0)))
   t45 = concat(0x0, ((v4218 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4222)
   t47 = zext<?>(v4337)
   t48 = zext<?>(v4340)
   t49 = (v3996 * v4341)
   t50 = (v4385 - v4359)
   t51 = (v4395 + v4359)
   t52 = (v4799 - v4806)
   t53 = (v4824 ^ v4822)
   t54 = (v4826 * v4822)
   t55 = (v4837 >> 0x3c)
   t56 = (v4846 >> 0x20)
   t57 = (v4848 >> (zext<64>(extract<7:0>(v4839)) & 0x3f))
   t58 = (v4862 + v4814)
   t59 = (v4855 ^ v4833)
   t60 = (v4872 * v4822)
   t61 = (v4885 ^ v4883)
   t62 = (v4887 * v4883)
   t63 = (v4898 >> 0x3c)
   t64 = (v4907 >> 0x20)
   t65 = (v4909 >> (zext<64>(extract<7:0>(v4900)) & 0x3f))
   t66 = (v4916 ^ v4894)
   t67 = (v4923 * v4883)
   t68 = (v4879 ^ v4930)
   t69 = (v4943 ^ v4941)
   t70 = (v4956 * v4941)
   t71 = (v4967 >> 0x3c)
   t72 = (v4976 >> 0x20)
   t73 = (v4978 >> (zext<64>(extract<7:0>(v4969)) & 0x3f))
   t74 = (v4992 ^ v4934)
   t75 = (v4985 ^ v4963)
   t76 = (v5001 * v4941)
   t77 = (v5008 ^ v4930)
   t78 = (v5019 ^ v5012)
   t79 = (v5021 | v4994)
   t80 = (v4591 ^ v5048)
   t81 = (v5050 * v5048)
   t82 = (v5061 >> 0x3c)
   t83 = (v5070 >> 0x20)
   t84 = (v5072 >> (zext<64>(extract<7:0>(v5063)) & 0x3f))
   t85 = (v5079 ^ v5057)
   t86 = (v5086 * v5048)
   t87 = (v5093 ^ v4930)
   t88 = (v5128 ^ v5097)
   t89 = concat(0x0, ((v5142 == 1) ? 0x1 : 0x0))
   t90 = (v5137 | v5035)
   t91 = concat(0x0, ((v5162 == 0) ? 0x1 : 0x0))
   t92 = zext<?>(v5182)
   t93 = (v5201 - v5168)
   t94 = (v5203 * v5183)
   t95 = (v5168 + v5211)
   t96 = (v5228 - v5226)
   t97 = (v5240 >> 0x38)
   t98 = zext<?>(v5258)
   t99 = zext<?>(v5290)
  t100 = concat(0x0, (((~(v5309) & ~(v5313)) == 1) ? 0x1 : 0x0))
  t101 = (v5317 >> 0x1c)
  t102 = zext<?>(v5328)
  t103 = concat(extract<63:8>(v5261), ((v5342 == 1) ? 0x1 : 0x0))
  t104 = concat(0x0, ((((~(v5309) & ~(v5313)) == 1) ? 0x1 : 0x0) & ((v5342 == 1) ? 0x1 : 0x0)))
  t105 = zext<?>(v5396)
  t106 = concat(extract<63:8>(v5397), (((~(v5429) & ~(v5433)) == 1) ? 0x1 : 0x0))
  t107 = concat(extract<63:8>(v5397), ((((~(v5429) & ~(v5433)) == 1) ? 0x1 : 0x0) | ((((~(v5309) & ~(v5313)) == 1) ? 0x1 : 0x0) & ((v5342 == 1) ? 0x1 : 0x0))))
  t108 = concat(extract<63:8>(v5397), (((((~(v5429) & ~(v5433)) == 1) ? 0x1 : 0x0) | ((((~(v5309) & ~(v5313)) == 1) ? 0x1 : 0x0) & ((v5342 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5242)))
  t109 = (v5386 << 0x1c)
  t110 = (v5291 | v5493)
  t111 = (v5500 & v5507)
  t112 = zext<?>(v5517)
  t113 = (v5518 << 0x38)
  t114 = (v5509 | v5520)
  t115 = (v5541 >> 0x3f)
  t116 = (v5552 ^ v5550)
  t117 = (v5554 * v5550)
  t118 = (v5565 >> 0x3c)
  t119 = (v5574 >> 0x20)
  t120 = (v5576 >> (zext<64>(extract<7:0>(v5567)) & 0x3f))
  t121 = zext<?>(v5590)
  t122 = (v5583 ^ v5561)
  t123 = (v5600 * v5550)
  t124 = (v5613 ^ v5611)
  t125 = (v5615 * v5611)
  t126 = (v5626 >> 0x3c)
  t127 = (v5635 >> 0x20)
  t128 = (v5637 >> (zext<64>(extract<7:0>(v5628)) & 0x3f))
  t129 = (v5644 ^ v5622)
  t130 = (v5651 * v5611)
  t131 = (v5607 ^ v5658)
  t132 = (v5669 ^ v5662)
  t133 = (v5680 ^ v5678)
  t134 = (v5682 * v5678)
  t135 = (v5693 >> 0x3c)
  t136 = (v5702 >> 0x20)
  t137 = (v5704 >> (zext<64>(extract<7:0>(v5695)) & 0x3f))
  t138 = (v5711 ^ v5689)
  t139 = (v5718 * v5678)
  t140 = (v5725 ^ v5658)
  t141 = (v5736 ^ v5729)
  t142 = (v5527 ^ v5745)
  t143 = (v5747 * v5745)
  t144 = (v5758 >> 0x3c)
  t145 = (v5767 >> 0x20)
  t146 = (v5769 >> (zext<64>(extract<7:0>(v5760)) & 0x3f))
  t147 = (v5738 | v5671)
  t148 = (v5776 ^ v5754)
  t149 = (v5790 * v5745)
  t150 = (v5797 ^ v5658)
  t151 = (v5808 ^ v5801)
  t152 = concat(extract<63:8>(v5397), ((((((~(v5429) & ~(v5433)) == 1) ? 0x1 : 0x0) | ((((~(v5309) & ~(v5313)) == 1) ? 0x1 : 0x0) & ((v5342 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5242)) >> 0x7))
  t153 = zext<?>(v5824)
  t154 = concat(extract<63:8>(v5825), (extract<7:0>(v5543) ^ ((((((~(v5429) & ~(v5433)) == 1) ? 0x1 : 0x0) | ((((~(v5309) & ~(v5313)) == 1) ? 0x1 : 0x0) & ((v5342 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5242)) >> 0x7)))
  t155 = concat(extract<63:8>(v5825), ((extract<7:0>(v5543) ^ ((((((~(v5429) & ~(v5433)) == 1) ? 0x1 : 0x0) | ((((~(v5309) & ~(v5313)) == 1) ? 0x1 : 0x0) & ((v5342 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5242)) >> 0x7)) & extract<7:0>(v5543)))
  t156 = concat(extract<63:8>(v5825), (((extract<7:0>(v5543) ^ ((((((~(v5429) & ~(v5433)) == 1) ? 0x1 : 0x0) | ((((~(v5309) & ~(v5313)) == 1) ? 0x1 : 0x0) & ((v5342 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5242)) >> 0x7)) & extract<7:0>(v5543)) ^ ((((((~(v5429) & ~(v5433)) == 1) ? 0x1 : 0x0) | ((((~(v5309) & ~(v5313)) == 1) ? 0x1 : 0x0) & ((v5342 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5242)) >> 0x7)))
  t157 = (v5810 | v5783)
  t158 = concat(extract<63:8>(v5825), ~((((extract<7:0>(v5543) ^ ((((((~(v5429) & ~(v5433)) == 1) ? 0x1 : 0x0) | ((((~(v5309) & ~(v5313)) == 1) ? 0x1 : 0x0) & ((v5342 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5242)) >> 0x7)) & extract<7:0>(v5543)) ^ ((((((~(v5429) & ~(v5433)) == 1) ? 0x1 : 0x0) | ((((~(v5309) & ~(v5313)) == 1) ? 0x1 : 0x0) & ((v5342 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5242)) >> 0x7))))
  t159 = concat(extract<63:8>(v5783), ((v5853 == 0) ? 0x1 : 0x0))
  t160 = concat(extract<63:8>(v5783), (((v5853 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5543) ^ ((((((~(v5429) & ~(v5433)) == 1) ? 0x1 : 0x0) | ((((~(v5309) & ~(v5313)) == 1) ? 0x1 : 0x0) & ((v5342 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5242)) >> 0x7)) & extract<7:0>(v5543)) ^ ((((((~(v5429) & ~(v5433)) == 1) ? 0x1 : 0x0) | ((((~(v5309) & ~(v5313)) == 1) ? 0x1 : 0x0) & ((v5342 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5242)) >> 0x7)))))
  t161 = concat(extract<63:8>(v5543), (extract<7:0>(v5543) ^ (((v5853 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5543) ^ ((((((~(v5429) & ~(v5433)) == 1) ? 0x1 : 0x0) | ((((~(v5309) & ~(v5313)) == 1) ? 0x1 : 0x0) & ((v5342 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5242)) >> 0x7)) & extract<7:0>(v5543)) ^ ((((((~(v5429) & ~(v5433)) == 1) ? 0x1 : 0x0) | ((((~(v5309) & ~(v5313)) == 1) ? 0x1 : 0x0) & ((v5342 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5242)) >> 0x7))))))
  t162 = concat(extract<63:8>(v5543), ((extract<7:0>(v5543) ^ (((v5853 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5543) ^ ((((((~(v5429) & ~(v5433)) == 1) ? 0x1 : 0x0) | ((((~(v5309) & ~(v5313)) == 1) ? 0x1 : 0x0) & ((v5342 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5242)) >> 0x7)) & extract<7:0>(v5543)) ^ ((((((~(v5429) & ~(v5433)) == 1) ? 0x1 : 0x0) | ((((~(v5309) & ~(v5313)) == 1) ? 0x1 : 0x0) & ((v5342 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5242)) >> 0x7))))) & extract<7:0>(v5543)))
  t163 = zext<?>(v5888)
  t164 = zext<?>(v5891)
  t165 = (v5230 * v5892)
  t166 = (v5226 + v5910)
  t167 = (v5926 ^ v5922)
  t168 = (v5928 * v5922)
  t169 = (v5939 >> 0x3c)
  t170 = (v5948 >> 0x20)
  t171 = (v5950 >> (zext<64>(extract<7:0>(v5941)) & 0x3f))
  t172 = (v5964 - v5914)
  t173 = (v5957 ^ v5935)
  t174 = (v5974 * v5922)
  t175 = (v5987 ^ v5985)
  t176 = (v5991 * v5985)
  t177 = (v6002 >> 0x3c)
  t178 = (v6011 >> 0x20)
  t179 = (v6013 >> (zext<64>(extract<7:0>(v6004)) & 0x3f))
  t180 = (v6020 ^ v5998)
  t181 = (v6027 * v5985)
  t182 = (v5981 ^ v6034)
  t183 = (v6045 ^ v6038)
  t184 = (v5924 ^ v6054)
  t185 = (v6056 * v6054)
  t186 = (v6067 >> 0x3c)
  t187 = (v6076 >> 0x20)
  t188 = (v6078 >> (zext<64>(extract<7:0>(v6069)) & 0x3f))
  t189 = (v6085 ^ v6063)
  t190 = (v6092 * v6054)
  t191 = (v6099 ^ v6034)
  t192 = (v6112 ^ v6110)
  t193 = (v6116 * v6110)
  t194 = (v6127 >> 0x3c)
  t195 = (v6136 >> 0x20)
  t196 = (v6138 >> (zext<64>(extract<7:0>(v6129)) & 0x3f))
  t197 = (v6152 ^ v6103)
  t198 = (v6154 | v6047)
  t199 = (v6145 ^ v6123)
  t200 = (v6168 * v6110)
  t201 = (v6175 ^ v6034)
  t202 = (v6186 ^ v6179)
  t203 = (v6188 | v6161)
  t204 = concat(0x0, ((v6235 == 1) ? 0x1 : 0x0))
  t205 = (v6241 ^ v6239)
  t206 = (v6243 * v6239)
  t207 = (v6254 >> 0x3c)
  t208 = (v6263 >> 0x20)
  t209 = (v6265 >> (zext<64>(extract<7:0>(v6256)) & 0x3f))
  t210 = (v6272 ^ v6250)
  t211 = (v6279 * v6239)
  t212 = (v6286 ^ v6034)
  t213 = (v6308 - v5168)
  t214 = (v6310 - v6318)
  t215 = (v6320 - v5910)
  t216 = (v6328 - v6219)
  t217 = (v6344 + v6336)
  t218 = (v5168 + v4552)
  t219 = (v6354 + v6318)
  t220 = (v6362 + v5910)
  t221 = (v6370 + v6219)
  t222 = (v6386 + v6378)
  t223 = zext<?>(v6396)
  t224 = (v6346 * v6397)
  t225 = (v6388 + v6404)
  t226 = (v6449 - v6451)
  t227 = (v6483 | v6490)
  t228 = (v6499 * v6453)
  t229 = (v6507 - v6451)
  t230 = (v6514 - v6501)
  t231 = (v6530 + v6522)
  t232 = (v6501 + v6451)
  t233 = (v6453 - v6501)
  t234 = (v6540 + v6561)
  t235 = (v6573 - v6561)
  t236 = (v6575 * v6408)
  t237 = (v6585 + v6565)
  t238 = (v6632 * v6649)
  t239 = concat(0x0, ((v6694 == 1) ? 0x1 : 0x0))
  t240 = zext<?>(v6700)
  t241 = (v6583 | v6217)
  t242 = (v6708 | v6726)
  t243 = (v6733 | v6490)
  t244 = (v6760 * v6742)
  t245 = (v6766 + v6762)
  t246 = (v6768 * v4591)
  t247 = zext<?>(v6789)
  t248 = concat(extract<63:8>(v6790), (((v4218 == 1) ? 0x1 : 0x0) & ((v4030 == 1) ? 0x1 : 0x0)))
  t249 = zext<?>(v6800)
  t250 = zext<?>(v6803)
  t251 = zext<?>(v6806)
  t252 = zext<?>(v6852)
  t253 = zext<?>(v6860)
  t254 = zext<?>(v6875)
  t255 = zext<?>(v6883)
  t256 = (v6891 * v6884)
  t257 = (v6897 * v6899)
  t258 = extract<127:64>((zext<?>(v6897) * 0xea8982e37cb91288))
  t259 = (v6902 + v6893)
  t260 = (v6901 + v6914)
  t261 = ((v6924 + v6906) + zext<?>(v6918))
  t262 = (v7002 - v7000)
  t263 = (v7004 * v6649)
  t264 = (v7012 + v7000)
  t265 = (v7039 * v7041)
  t266 = (v7047 * v7041)
  t267 = (v7041 | v6843)
  t268 = (v7053 | v6465)
  t269 = (v7121 * v7141)
  t270 = -(v7143)
  t271 = (v7155 * v6726)
  t272 = (v7163 + v7147)
  t273 = (v7186 * v6742)
  t274 = (v7192 + v7188)
  t275 = (v7194 * v7024)
  t276 = (v6492 * v7219)
  t277 = (v7233 - v7227)
  t278 = (v7219 - v7227)
  t279 = (v7241 + v7261)
  t280 = (v7251 - v7261)
  t281 = (v7273 * v7281)
  t282 = (v7283 + v7265)
  t283 = (v7306 * v7308)
  t284 = (v7314 + v7310)
  t285 = (v7310 + v6290)
  t286 = (v7316 * v7141)
  t287 = (v7324 - v7332)
  t288 = (v7344 + v7336)
  t289 = (v7354 * v7308)
  t290 = (v7356 + v4552)
  t291 = (v7360 + v7332)
  t292 = (v7376 + v7368)
  t293 = (v7346 * v7281)
  t294 = (v7378 + v7386)
  t295 = (v7409 + v7049)
  t296 = (v7049 - v7419)
  t297 = (v7431 + v7423)
  t298 = (v7453 + v7445)
  t299 = (v7455 * v7308)
  t300 = (v7445 - v7463)
  t301 = (v7475 + v7467)
  t302 = (v7477 * v7141)
  t303 = (v7467 - v7485)
  t304 = (v7497 + v7489)
  t305 = (v7489 - v7507)
  t306 = (v7519 + v7511)
  t307 = (v7521 * v7281)
  t308 = (v7043 + v3067)
  t309 = (v7533 + v7419)
  t310 = (v7549 + v7463)
  t311 = (v7557 + v7485)
  t312 = (v7565 + v7507)
  t313 = (v7573 + v7529)
  t314 = (v7581 + v6410)
  t315 = (v7597 + v7589)
  t316 = extract<63:56>(v2048)
  t317 = extract<55:48>(v2048)
  t318 = extract<47:40>(v2048)
  t319 = extract<39:32>(v2048)
  t320 = extract<31:24>(v2048)
  t321 = extract<23:16>(v2048)
  t322 = extract<15:8>(v2048)
  t323 = extract<63:56>(v2050)
  t324 = extract<55:48>(v2050)
  t325 = extract<47:40>(v2050)
  t326 = extract<39:32>(v2050)
  t327 = extract<31:24>(v2050)
  t328 = extract<23:16>(v2050)
  t329 = extract<15:8>(v2050)
  t330 = extract<63:56>(v2054)
  t331 = extract<55:48>(v2054)
  t332 = extract<47:40>(v2054)
  t333 = extract<39:32>(v2054)
  t334 = extract<31:24>(v2054)
  t335 = extract<23:16>(v2054)
  t336 = extract<15:8>(v2054)
  t337 = extract<63:56>(v2058)
  t338 = extract<55:48>(v2058)
  t339 = extract<47:40>(v2058)
  t340 = extract<39:32>(v2058)
  t341 = extract<31:24>(v2058)
  t342 = extract<23:16>(v2058)
  t343 = extract<15:8>(v2058)
  t344 = extract<63:56>(v2056)
  t345 = extract<55:48>(v2056)
  t346 = extract<47:40>(v2056)
  t347 = extract<39:32>(v2056)
  t348 = extract<31:24>(v2056)
  t349 = extract<23:16>(v2056)
  t350 = extract<15:8>(v2056)
  t351 = extract<63:56>(v2051)
  t352 = extract<55:48>(v2051)
  t353 = extract<47:40>(v2051)
  t354 = extract<39:32>(v2051)
  t355 = extract<31:24>(v2051)
  t356 = extract<23:16>(v2051)
  t357 = extract<15:8>(v2051)
  t358 = extract<63:56>(v2053)
  t359 = extract<55:48>(v2053)
  t360 = extract<47:40>(v2053)
  t361 = extract<39:32>(v2053)
  t362 = extract<31:24>(v2053)
  t363 = extract<23:16>(v2053)
  t364 = extract<15:8>(v2053)
  t365 = extract<63:56>(v2055)
  t366 = extract<55:48>(v2055)
  t367 = extract<47:40>(v2055)
  t368 = extract<39:32>(v2055)
  t369 = extract<31:24>(v2055)
  t370 = extract<23:16>(v2055)
  t371 = extract<15:8>(v2055)
  t372 = extract<63:56>(v2057)
  t373 = extract<55:48>(v2057)
  t374 = extract<47:40>(v2057)
  t375 = extract<39:32>(v2057)
  t376 = extract<31:24>(v2057)
  t377 = extract<23:16>(v2057)
  t378 = extract<15:8>(v2057)
  t379 = extract<63:56>(v2403)
  t380 = extract<55:48>(v2403)
  t381 = extract<47:40>(v2403)
  t382 = extract<39:32>(v2403)
  t383 = extract<31:24>(v2403)
  t384 = extract<23:16>(v2403)
  t385 = extract<15:8>(v2403)
  t386 = extract<63:56>(v2059)
  t387 = extract<55:48>(v2059)
  t388 = extract<47:40>(v2059)
  t389 = extract<39:32>(v2059)
  t390 = extract<31:24>(v2059)
  t391 = extract<23:16>(v2059)
  t392 = extract<15:8>(v2059)
  t393 = extract<63:56>(v2049)
  t394 = extract<55:48>(v2049)
  t395 = extract<47:40>(v2049)
  t396 = extract<39:32>(v2049)
  t397 = extract<31:24>(v2049)
  t398 = extract<23:16>(v2049)
  t399 = extract<15:8>(v2049)
  t400 = (v4015 - v4022)
  t401 = ((v4030 == 1) ? 0x1 : 0x0)
  t402 = extract<63:56>(v3956)
  t403 = extract<55:48>(v3956)
  t404 = extract<47:40>(v3956)
  t405 = extract<39:32>(v3956)
  t406 = extract<31:24>(v3956)
  t407 = extract<23:16>(v3956)
  t408 = extract<15:8>(v3956)
  t409 = (v4100 - v4107)
  t410 = extract<31:0>(v4124)
  t411 = ((v4122 == 1) ? 0x1 : 0x0)
  t412 = (v4187 - v4203)
  t413 = extract<31:0>(v4220)
  t414 = ((v4218 == 1) ? 0x1 : 0x0)
  t415 = (((v4122 == 1) ? 0x1 : 0x0) & ((v4030 == 1) ? 0x1 : 0x0))
  t416 = zext<?>(v4336)
  t417 = (v4337 & v4222)
  t418 = extract<63:56>(v4341)
  t419 = extract<55:48>(v4341)
  t420 = extract<47:40>(v4341)
  t421 = extract<39:32>(v4341)
  t422 = extract<31:24>(v4340)
  t423 = extract<23:16>(v4340)
  t424 = extract<15:8>(v4340)
  t425 = extract<63:56>(v4565)
  t426 = extract<55:48>(v4565)
  t427 = extract<47:40>(v4565)
  t428 = extract<39:32>(v4565)
  t429 = extract<31:24>(v4565)
  t430 = extract<23:16>(v4565)
  t431 = extract<15:8>(v4565)
  t432 = extract<63:56>(v4578)
  t433 = extract<55:48>(v4578)
  t434 = extract<47:40>(v4578)
  t435 = extract<39:32>(v4578)
  t436 = extract<31:24>(v4578)
  t437 = extract<23:16>(v4578)
  t438 = extract<15:8>(v4578)
  t439 = extract<63:56>(v4619)
  t440 = extract<55:48>(v4619)
  t441 = extract<47:40>(v4619)
  t442 = extract<39:32>(v4619)
  t443 = extract<31:24>(v4619)
  t444 = extract<23:16>(v4619)
  t445 = extract<15:8>(v4619)
  t446 = extract<63:56>(v4632)
  t447 = extract<55:48>(v4632)
  t448 = extract<47:40>(v4632)
  t449 = extract<39:32>(v4632)
  t450 = extract<31:24>(v4632)
  t451 = extract<23:16>(v4632)
  t452 = extract<15:8>(v4632)
  t453 = extract<63:56>(v4645)
  t454 = extract<55:48>(v4645)
  t455 = extract<47:40>(v4645)
  t456 = extract<39:32>(v4645)
  t457 = extract<31:24>(v4645)
  t458 = extract<23:16>(v4645)
  t459 = extract<15:8>(v4645)
  t460 = extract<63:56>(v4658)
  t461 = extract<55:48>(v4658)
  t462 = extract<47:40>(v4658)
  t463 = extract<39:32>(v4658)
  t464 = extract<31:24>(v4658)
  t465 = extract<23:16>(v4658)
  t466 = extract<15:8>(v4658)
  t467 = extract<63:56>(v4591)
  t468 = extract<55:48>(v4591)
  t469 = extract<47:40>(v4591)
  t470 = extract<39:32>(v4591)
  t471 = extract<31:24>(v4591)
  t472 = extract<23:16>(v4591)
  t473 = extract<15:8>(v4591)
  t474 = extract<63:56>(v5028)
  t475 = extract<55:48>(v5028)
  t476 = extract<47:40>(v5028)
  t477 = extract<39:32>(v5028)
  t478 = extract<31:24>(v5028)
  t479 = extract<23:16>(v5028)
  t480 = extract<15:8>(v5028)
  t481 = (extract<31:0>(v5166) & 0x1)
  t482 = extract<63:56>(v5183)
  t483 = extract<55:48>(v5183)
  t484 = extract<47:40>(v5183)
  t485 = extract<39:32>(v5183)
  t486 = extract<31:24>(v5182)
  t487 = extract<23:16>(v5182)
  t488 = extract<15:8>(v5182)
  t489 = extract<63:56>(v5211)
  t490 = extract<55:48>(v5211)
  t491 = extract<47:40>(v5211)
  t492 = extract<39:32>(v5211)
  t493 = extract<31:24>(v5211)
  t494 = extract<23:16>(v5211)
  t495 = extract<15:8>(v5211)
  t496 = extract<31:0>(v5238)
  t497 = (v5258 & 0xfffffff)
  t498 = -(v5290)
  t499 = (extract<31:0>(v5321) + extract<31:0>(v5315))
  t500 = (v5328 & 0xfffffff)
  t501 = -(v5396)
  t502 = (((((~(v5429) & ~(v5433)) == 1) ? 0x1 : 0x0) | ((((~(v5309) & ~(v5313)) == 1) ? 0x1 : 0x0) & ((v5342 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5242))
  t503 = zext<?>(v5516)
  t504 = extract<31:0>(v5543)
  t505 = (((extract<7:0>(v5543) ^ (((v5853 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5543) ^ ((((((~(v5429) & ~(v5433)) == 1) ? 0x1 : 0x0) | ((((~(v5309) & ~(v5313)) == 1) ? 0x1 : 0x0) & ((v5342 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5242)) >> 0x7)) & extract<7:0>(v5543)) ^ ((((((~(v5429) & ~(v5433)) == 1) ? 0x1 : 0x0) | ((((~(v5309) & ~(v5313)) == 1) ? 0x1 : 0x0) & ((v5342 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5242)) >> 0x7))))) & extract<7:0>(v5543)) ^ (((v5853 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5543) ^ ((((((~(v5429) & ~(v5433)) == 1) ? 0x1 : 0x0) | ((((~(v5309) & ~(v5313)) == 1) ? 0x1 : 0x0) & ((v5342 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5242)) >> 0x7)) & extract<7:0>(v5543)) ^ ((((((~(v5429) & ~(v5433)) == 1) ? 0x1 : 0x0) | ((((~(v5309) & ~(v5313)) == 1) ? 0x1 : 0x0) & ((v5342 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5242)) >> 0x7)))))
  t506 = zext<?>(v5887)
  t507 = (v5888 & 0x1)
  t508 = extract<63:56>(v5892)
  t509 = extract<55:48>(v5892)
  t510 = extract<47:40>(v5892)
  t511 = extract<39:32>(v5892)
  t512 = extract<31:24>(v5891)
  t513 = extract<23:16>(v5891)
  t514 = extract<15:8>(v5891)
  t515 = extract<63:56>(v6290)
  t516 = extract<55:48>(v6290)
  t517 = extract<47:40>(v6290)
  t518 = extract<39:32>(v6290)
  t519 = extract<31:24>(v6290)
  t520 = extract<23:16>(v6290)
  t521 = extract<15:8>(v6290)
  t522 = (extract<31:0>(v6237) & 0x1)
  t523 = extract<63:56>(v6410)
  t524 = extract<55:48>(v6410)
  t525 = extract<47:40>(v6410)
  t526 = extract<39:32>(v6410)
  t527 = extract<31:24>(v6410)
  t528 = extract<23:16>(v6410)
  t529 = extract<15:8>(v6410)
  t530 = extract<63:56>(v6465)
  t531 = extract<55:48>(v6465)
  t532 = extract<47:40>(v6465)
  t533 = extract<39:32>(v6465)
  t534 = extract<63:56>(v6418)
  t535 = extract<55:48>(v6418)
  t536 = extract<47:40>(v6418)
  t537 = extract<39:32>(v6418)
  t538 = extract<31:24>(v6418)
  t539 = extract<23:16>(v6418)
  t540 = extract<15:8>(v6418)
  t541 = extract<63:56>(v6589)
  t542 = extract<55:48>(v6589)
  t543 = extract<47:40>(v6589)
  t544 = extract<39:32>(v6589)
  t545 = extract<31:24>(v6589)
  t546 = extract<23:16>(v6589)
  t547 = extract<15:8>(v6589)
  t548 = extract<63:56>(v6662)
  t549 = extract<55:48>(v6662)
  t550 = extract<47:40>(v6662)
  t551 = extract<39:32>(v6662)
  t552 = extract<31:24>(v6662)
  t553 = extract<23:16>(v6662)
  t554 = extract<15:8>(v6662)
  t555 = (extract<31:0>(v6698) & extract<31:0>(v6696))
  t556 = extract<63:56>(v6583)
  t557 = extract<55:48>(v6583)
  t558 = extract<47:40>(v6583)
  t559 = extract<39:32>(v6583)
  t560 = extract<31:24>(v6396)
  t561 = extract<23:16>(v6396)
  t562 = extract<15:8>(v6396)
  t563 = extract<63:56>(v6742)
  t564 = extract<55:48>(v6742)
  t565 = extract<47:40>(v6742)
  t566 = extract<39:32>(v6742)
  t567 = extract<31:24>(v6742)
  t568 = extract<23:16>(v6742)
  t569 = extract<15:8>(v6742)
  t570 = (((v4218 == 1) ? 0x1 : 0x0) & ((v4030 == 1) ? 0x1 : 0x0))
  t571 = zext<?>(v6799)
  t572 = (v6803 & v6800)
  t573 = (0x1 | v6806)
  t574 = (v6852 | v5182)
  t575 = (v6396 | v6860)
  t576 = (v6875 | v5891)
  t577 = extract<63:56>(v6776)
  t578 = extract<55:48>(v6776)
  t579 = extract<47:40>(v6776)
  t580 = extract<39:32>(v6776)
  t581 = extract<31:24>(v6776)
  t582 = extract<23:16>(v6776)
  t583 = extract<15:8>(v6776)
  t584 = extract<63:56>(v7016)
  t585 = extract<55:48>(v7016)
  t586 = extract<47:40>(v7016)
  t587 = extract<39:32>(v7016)
  t588 = extract<31:24>(v7016)
  t589 = extract<23:16>(v7016)
  t590 = extract<15:8>(v7016)
  t591 = extract<63:56>(v7167)
  t592 = extract<55:48>(v7167)
  t593 = extract<47:40>(v7167)
  t594 = extract<39:32>(v7167)
  t595 = extract<31:24>(v7167)
  t596 = extract<23:16>(v7167)
  t597 = extract<15:8>(v7167)
  t598 = extract<63:56>(v7202)
  t599 = extract<55:48>(v7202)
  t600 = extract<47:40>(v7202)
  t601 = extract<39:32>(v7202)
  t602 = extract<31:24>(v7202)
  t603 = extract<23:16>(v7202)
  t604 = extract<15:8>(v7202)
  t605 = extract<63:56>(v7287)
  t606 = extract<55:48>(v7287)
  t607 = extract<47:40>(v7287)
  t608 = extract<39:32>(v7287)
  t609 = extract<31:24>(v7287)
  t610 = extract<23:16>(v7287)
  t611 = extract<15:8>(v7287)
  t612 = extract<63:56>(v7390)
  t613 = extract<55:48>(v7390)
  t614 = extract<47:40>(v7390)
  t615 = extract<39:32>(v7390)
  t616 = extract<31:24>(v7390)
  t617 = extract<23:16>(v7390)
  t618 = extract<15:8>(v7390)
  t619 = extract<7:0>(v7667)
  t620 = (0x2 * extract<7:0>(v7667))
  t621 = (0x3 * extract<7:0>(v7667))
  t622 = (0x4 * extract<7:0>(v7667))
  t623 = (0x5 * extract<7:0>(v7667))
  t624 = (0x6 * extract<7:0>(v7667))
  t625 = (0x7 * extract<7:0>(v7667))
  t626 = (0x8 * extract<7:0>(v7667))
  t627 = (0x9 * extract<7:0>(v7667))
  t628 = (0xa * extract<7:0>(v7667))
  t629 = (0xb * extract<7:0>(v7667))
  t630 = (0xc * extract<7:0>(v7667))
  t631 = (0xd * extract<7:0>(v7667))
  t632 = (0xe * extract<7:0>(v7667))
  t633 = (0xf * extract<7:0>(v7667))
  t634 = (0x10 * extract<7:0>(v7667))
  t635 = (0x11 * extract<7:0>(v7667))
  t636 = (0x12 * extract<7:0>(v7667))
  t637 = (0x13 * extract<7:0>(v7667))
  t638 = (0x14 * extract<7:0>(v7667))
  t639 = (0x15 * extract<7:0>(v7667))
  t640 = (0x16 * extract<7:0>(v7667))
  t641 = (0x17 * extract<7:0>(v7667))
  t642 = (0x18 * extract<7:0>(v7667))
  t643 = (0x19 * extract<7:0>(v7667))
  t644 = (0x1a * extract<7:0>(v7667))
  t645 = (0x1b * extract<7:0>(v7667))
  t646 = (0x1c * extract<7:0>(v7667))
  t647 = (0x1d * extract<7:0>(v7667))
  t648 = (0x1e * extract<7:0>(v7667))
  t649 = (0x1f * extract<7:0>(v7667))
  t650 = (0x20 * extract<7:0>(v7667))
  t651 = (0x21 * extract<7:0>(v7667))
  t652 = (0x22 * extract<7:0>(v7667))
  t653 = (0x23 * extract<7:0>(v7667))
  t654 = (0x24 * extract<7:0>(v7667))
  t655 = (0x25 * extract<7:0>(v7667))
  t656 = (0x26 * extract<7:0>(v7667))
  t657 = (0x27 * extract<7:0>(v7667))
  t658 = (0x28 * extract<7:0>(v7667))
  t659 = (0x29 * extract<7:0>(v7667))
  t660 = (0x2a * extract<7:0>(v7667))
  t661 = (0x2b * extract<7:0>(v7667))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400e7081: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14101abd8: mov rbp, rsp
    rbp = v2770;

    // 0x14101abe2: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14101ac3c: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14101ac7d: imul rcx, rdx
    rcx = v2943;

    // 0x14101ac8b: mov rdi, rsi
    rdi = v2792;

    // 0x14101acb5: mov r8, rdi
    r8 = v2957;

    // 0x14101ace1: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14101acf0: imul rdi, rsi
    rdi = v3030;

    // 0x14101ad2c: imul rdx, rsi
    rdx = v3141;

    // 0x14101ad37: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14101ad44: mov r11, rax
    r11 = v3182;

    // 0x14101ad4a: mov r15, rax
    r15 = v3182;

    // 0x14101ad5f: mov rcx, r10
    rcx = v3222;

    // 0x14101ad6d: mov rdx, r9
    rdx = v3235;

    // 0x14101ad7b: add rdx, r13
    rdx = v3248;

    // 0x14101ad7e: mov r14, rdx
    r14 = v3252;

    // 0x14101ad81: add rdx, rcx
    rdx = v3228;

    // 0x14101adcd: mov r8, rcx
    r8 = v3279;

    // 0x14101add4: mov rbx, rax
    rbx = v3182;

    // 0x14101aecd: mov rax, qword ptr [rbp - 0x98]
    rax = v2820;

    // 0x14101aed4: or rax, qword ptr [rbp - 0x48]
    rax = v2988;

    // 0x14101aee2: imul rcx, rax
    rcx = v3812;

    // 0x14101aeea: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x14101aeee: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14101aefd: mov rax, rcx
    rax = v3837;

    // 0x14101af00: mov rdx, rcx
    rdx = v3837;

    // 0x14101af03: xor rax, rdi
    rax = t1;

    // 0x14101af06: imul rax, rdi
    rax = t2;

    // 0x14101af0a: mov rcx, rax
    rcx = v3852;

    // 0x14101af0d: shr rcx, 0x3c
    rcx = t3;

    // 0x14101af11: mov r8, rax
    r8 = v3852;

    // 0x14101af14: shr r8, 0x20
    r8 = t4;

    // 0x14101af18: shr r8, cl
    r8 = t5;

    // 0x14101af1b: xor r8, rax
    r8 = t6;

    // 0x14101af28: mov rsi, rdx
    rsi = v3843;

    // 0x14101af2b: mov r9, rdx
    r9 = v3843;

    // 0x14101af2e: xor rsi, rax
    rsi = t7;

    // 0x14101af31: imul rsi, rax
    rsi = t8;

    // 0x14101af35: mov rcx, rsi
    rcx = v3901;

    // 0x14101af38: shr rcx, 0x3c
    rcx = t9;

    // 0x14101af3c: mov rdx, rsi
    rdx = v3901;

    // 0x14101af3f: shr rdx, 0x20
    rdx = t10;

    // 0x14101af43: shr rdx, cl
    rdx = t11;

    // 0x14101af46: imul r8, rdi
    r8 = t12;

    // 0x14101af4a: xor rdx, rsi
    rdx = t13;

    // 0x14101af4d: imul rdx, rax
    rdx = t14;

    // 0x14101af51: xor r8, rdx
    r8 = t15;

    // 0x14101af5e: mov rsi, r9
    rsi = v3892;

    // 0x14101af61: mov r10, r9
    r10 = v3892;

    // 0x14101af64: xor rsi, rax
    rsi = t16;

    // 0x14101af67: imul rsi, rax
    rsi = t17;

    // 0x14101af6b: mov rcx, rsi
    rcx = v3965;

    // 0x14101af6e: shr rcx, 0x3c
    rcx = t18;

    // 0x14101af72: mov r9, rsi
    r9 = v3965;

    // 0x14101af75: shr r9, 0x20
    r9 = t19;

    // 0x14101af79: shr r9, cl
    r9 = t20;

    // 0x14101af86: add rdi, r8
    rdi = t21;

    // 0x14101af89: xor r9, rsi
    r9 = t22;

    // 0x14101af8c: imul r9, rax
    r9 = t23;

    // 0x14101af90: xor r9, rdx
    r9 = t24;

    // 0x14101afa0: sete bl
    rbx = t25;

    // 0x14101afb0: mov rsi, r10
    rsi = v3956;

    // 0x14101afb7: xor rsi, rax
    rsi = t26;

    // 0x14101afba: imul rsi, rax
    rsi = t27;

    // 0x14101afbe: mov rcx, rsi
    rcx = v4060;

    // 0x14101afc1: shr rcx, 0x3c
    rcx = t28;

    // 0x14101afc5: mov r8, rsi
    r8 = v4060;

    // 0x14101afc8: shr r8, 0x20
    r8 = t29;

    // 0x14101afcc: shr r8, cl
    r8 = t30;

    // 0x14101afcf: xor r8, rsi
    r8 = t31;

    // 0x14101afd2: imul r8, rax
    r8 = t32;

    // 0x14101afd6: xor r8, rdx
    r8 = t33;

    // 0x14101afe8: sete cl
    rcx = t34;

    // 0x14101afeb: mov r9d, ecx
    r9 = t35;

    // 0x14101affb: mov rsi, r10
    rsi = v3956;

    // 0x14101affe: xor rsi, rax
    rsi = t36;

    // 0x14101b001: imul rsi, rax
    rsi = t37;

    // 0x14101b005: mov rcx, rsi
    rcx = v4147;

    // 0x14101b008: shr rcx, 0x3c
    rcx = t38;

    // 0x14101b00c: mov r8, rsi
    r8 = v4147;

    // 0x14101b00f: shr r8, 0x20
    r8 = t39;

    // 0x14101b013: shr r8, cl
    r8 = t40;

    // 0x14101b016: xor r8, rsi
    r8 = t41;

    // 0x14101b019: imul r8, rax
    r8 = t42;

    // 0x14101b01d: xor r8, rdx
    r8 = t43;

    // 0x14101b020: mov edx, r9d
    rdx = t35;

    // 0x14101b023: and dl, bl
    rdx = t44;

    // 0x14101b034: sete cl
    rcx = t45;

    // 0x14101b037: mov ebx, ecx
    rbx = t46;

    // 0x14101b046: mov r14, qword ptr [rbp - 0x70]
    r14 = v3182;

    // 0x14101b04a: mov rax, r14
    rax = v4234;

    // 0x14101b04d: xor rax, r8
    rax = v4232;

    // 0x14101b054: mov rcx, rax
    rcx = v4245;

    // 0x14101b05b: mov r10, rax
    r10 = v4245;

    // 0x14101b072: mov rsi, r14
    rsi = v4234;

    // 0x14101b075: xor rsi, rax
    rsi = v4281;

    // 0x14101b07c: mov rcx, rsi
    rcx = v4292;

    // 0x14101b083: mov r9, rsi
    r9 = v4292;

    // 0x14101b098: movzx eax, dl
    rax = t47;

    // 0x14101b09b: and eax, ebx
    rax = t48;

    // 0x14101b0a4: imul rdi, rax
    rdi = t49;

    // 0x14101b0a8: mov rax, qword ptr [rbp - 0x90]
    rax = v2957;

    // 0x14101b0c7: sub r8, rdi
    r8 = t50;

    // 0x14101b0ca: imul r8, rax
    r8 = v4387;

    // 0x14101b0e3: mov r15, rcx
    r15 = v4423;

    // 0x14101b0f7: mov rdx, r14
    rdx = v4234;

    // 0x14101b0fa: xor rdx, rax
    rdx = v4438;

    // 0x14101b101: mov rcx, rdx
    rcx = v4449;

    // 0x14101b108: mov rsi, rdx
    rsi = v4449;

    // 0x14101b13b: mov rsi, r14
    rsi = v4234;

    // 0x14101b13e: xor rsi, rax
    rsi = v4512;

    // 0x14101b145: mov rcx, rsi
    rcx = v4523;

    // 0x14101b14c: mov rdx, rsi
    rdx = v4523;

    // 0x14101b156: mov r10, qword ptr [r12]
    r10 = v2710;

    // 0x14101b161: mov r10, qword ptr [r12 + 8]
    r10 = v2048;

    // 0x14101b16d: mov r10, qword ptr [r12 + 0x30]
    r10 = v2050;

    // 0x14101b179: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x14101b19f: mov rbx, qword ptr [r12 + 0xe8]
    rbx = v2051;

    // 0x14101b1ae: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v2053;

    // 0x14101b1bd: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2057;

    // 0x14101b1c9: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2049;

    // 0x14101b1e2: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3095;

    // 0x14101b1e6: mov r12, qword ptr [rbp - 0x30]
    r12 = v3163;

    // 0x14101b223: xor r14, rdx
    r14 = v4750;

    // 0x14101b22a: mov rcx, r14
    rcx = v4759;

    // 0x14101b231: mov rax, r14
    rax = v4759;

    // 0x14101b245: add r8, rdi
    r8 = t51;

    // 0x14101b248: sub rax, r8
    rax = t52;

    // 0x14101b255: mov rdi, r10
    rdi = v4591;

    // 0x14101b258: xor rdi, rdx
    rdi = t53;

    // 0x14101b25b: imul rdi, rdx
    rdi = t54;

    // 0x14101b25f: mov rcx, rdi
    rcx = v4833;

    // 0x14101b262: shr rcx, 0x3c
    rcx = t55;

    // 0x14101b266: mov rsi, rdi
    rsi = v4833;

    // 0x14101b269: shr rsi, 0x20
    rsi = t56;

    // 0x14101b26d: shr rsi, cl
    rsi = t57;

    // 0x14101b27a: add r9, rax
    r9 = t58;

    // 0x14101b27d: xor rsi, rdi
    rsi = t59;

    // 0x14101b280: imul rsi, rdx
    rsi = t60;

    // 0x14101b28e: mov rdi, r10
    rdi = v4591;

    // 0x14101b291: xor rdi, rdx
    rdi = t61;

    // 0x14101b294: imul rdi, rdx
    rdi = t62;

    // 0x14101b298: mov rcx, rdi
    rcx = v4894;

    // 0x14101b29b: shr rcx, 0x3c
    rcx = t63;

    // 0x14101b29f: mov rax, rdi
    rax = v4894;

    // 0x14101b2a2: shr rax, 0x20
    rax = t64;

    // 0x14101b2a6: shr rax, cl
    rax = t65;

    // 0x14101b2a9: xor rax, rdi
    rax = t66;

    // 0x14101b2ac: imul rax, rdx
    rax = t67;

    // 0x14101b2b0: xor rsi, rax
    rsi = t68;

    // 0x14101b2bd: mov rdi, r10
    rdi = v4591;

    // 0x14101b2c7: xor rdi, rdx
    rdi = t69;

    // 0x14101b2ca: imul rdi, rdx
    rdi = t70;

    // 0x14101b2ce: mov rcx, rdi
    rcx = v4963;

    // 0x14101b2d1: shr rcx, 0x3c
    rcx = t71;

    // 0x14101b2d5: mov r11, rdi
    r11 = v4963;

    // 0x14101b2d8: shr r11, 0x20
    r11 = t72;

    // 0x14101b2dc: shr r11, cl
    r11 = t73;

    // 0x14101b2e9: xor rcx, rsi
    rcx = t74;

    // 0x14101b2ec: xor r11, rdi
    r11 = t75;

    // 0x14101b2ef: imul r11, rdx
    r11 = t76;

    // 0x14101b2f3: xor r11, rax
    r11 = t77;

    // 0x14101b300: xor rdx, r11
    rdx = t78;

    // 0x14101b303: or rdx, rcx
    rdx = t79;

    // 0x14101b306: mov r11, rdx
    r11 = v5028;

    // 0x14101b31a: xor r10, rdx
    r10 = t80;

    // 0x14101b31d: imul r10, rdx
    r10 = t81;

    // 0x14101b321: mov rcx, r10
    rcx = v5057;

    // 0x14101b324: shr rcx, 0x3c
    rcx = t82;

    // 0x14101b328: mov rdi, r10
    rdi = v5057;

    // 0x14101b32b: shr rdi, 0x20
    rdi = t83;

    // 0x14101b32f: shr rdi, cl
    rdi = t84;

    // 0x14101b332: xor rdi, r10
    rdi = t85;

    // 0x14101b335: imul rdi, rdx
    rdi = t86;

    // 0x14101b339: xor rdi, rax
    rdi = t87;

    // 0x14101b356: xor rax, rdi
    rax = t88;

    // 0x14101b359: sete cl
    rcx = t89;

    // 0x14101b360: or rax, r11
    rax = t90;

    // 0x14101b368: setne al
    rax = t91;

    // 0x14101b36b: add r9, r8
    r9 = v4806;

    // 0x14101b36e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3783;

    // 0x14101b372: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3820;

    // 0x14101b37a: and eax, dword ptr [rbp - 0x10]
    rax = t92;

    // 0x14101b38b: sub rcx, r9
    rcx = t93;

    // 0x14101b38e: imul rcx, rax
    rcx = t94;

    // 0x14101b396: lea rbx, [r9 + rcx]
    rbx = t95;

    // 0x14101b3a4: sub r13, rbx
    r13 = t96;

    // 0x14101b3a7: mov rax, qword ptr [rbp - 0x60]
    rax = v4645;

    // 0x14101b3ab: mov rcx, rax
    rcx = v5238;

    // 0x14101b3ae: shr rcx, 0x38
    rcx = t97;

    // 0x14101b3b2: mov r14, r15
    r14 = v5180;

    // 0x14101b3b9: mov r8d, eax
    r8 = t98;

    // 0x14101b3bc: mov rsi, rax
    rsi = v5238;

    // 0x14101b3bf: sub r8d, r15d
    r8 = t98;

    // 0x14101b3d0: and r8d, eax
    r8 = t99;

    // 0x14101b3dd: seta dl
    rdx = t100;

    // 0x14101b3e0: mov rax, rsi
    rax = v5261;

    // 0x14101b3e3: mov r10, rsi
    r10 = v5261;

    // 0x14101b3e6: shr rax, 0x1c
    rax = t101;

    // 0x14101b3ea: add eax, edx
    rax = t102;

    // 0x14101b3f1: sete sil
    rsi = t103;

    // 0x14101b3f5: and dl, sil
    rdx = t104;

    // 0x14101b3f8: mov r12, r15
    r12 = v5180;

    // 0x14101b408: sub eax, r12d
    rax = t102;

    // 0x14101b40b: sub eax, esi
    rax = t102;

    // 0x14101b40d: mov r11d, eax
    r11 = t102;

    // 0x14101b410: and r11d, edi
    r11 = t105;

    // 0x14101b41f: seta r11b
    r11 = t106;

    // 0x14101b423: or r11b, dl
    r11 = t107;

    // 0x14101b439: add r11b, cl
    r11 = t108;

    // 0x14101b43c: sub r11b, sil
    r11 = t108;

    // 0x14101b43f: shl rax, 0x1c
    rax = t109;

    // 0x14101b443: or r8, rax
    r8 = t110;

    // 0x14101b450: and r8, rax
    r8 = t111;

    // 0x14101b453: movzx eax, r11b
    rax = t112;

    // 0x14101b457: shl rax, 0x38
    rax = t113;

    // 0x14101b45b: or r8, rax
    r8 = t114;

    // 0x14101b462: mov r14, r10
    r14 = v5319;

    // 0x14101b465: shr r14, 0x3f
    r14 = t115;

    // 0x14101b473: mov r12, r8
    r12 = v5527;

    // 0x14101b476: xor r12, rdx
    r12 = t116;

    // 0x14101b479: imul r12, rdx
    r12 = t117;

    // 0x14101b47d: mov rcx, r12
    rcx = v5561;

    // 0x14101b480: shr rcx, 0x3c
    rcx = t118;

    // 0x14101b484: mov rax, r12
    rax = v5561;

    // 0x14101b487: shr rax, 0x20
    rax = t119;

    // 0x14101b48b: shr rax, cl
    rax = t120;

    // 0x14101b48e: mov esi, r14d
    rsi = t121;

    // 0x14101b491: xor esi, r15d
    rsi = t121;

    // 0x14101b494: xor rax, r12
    rax = t122;

    // 0x14101b497: imul rax, rdx
    rax = t123;

    // 0x14101b4a5: mov r12, r8
    r12 = v5527;

    // 0x14101b4a8: xor r12, rdx
    r12 = t124;

    // 0x14101b4ab: imul r12, rdx
    r12 = t125;

    // 0x14101b4af: mov rcx, r12
    rcx = v5622;

    // 0x14101b4b2: shr rcx, 0x3c
    rcx = t126;

    // 0x14101b4b6: mov r15, r12
    r15 = v5622;

    // 0x14101b4b9: shr r15, 0x20
    r15 = t127;

    // 0x14101b4bd: shr r15, cl
    r15 = t128;

    // 0x14101b4c0: xor r15, r12
    r15 = t129;

    // 0x14101b4c3: imul r15, rdx
    r15 = t130;

    // 0x14101b4c7: xor rax, r15
    rax = t131;

    // 0x14101b4d4: xor rdx, rax
    rdx = t132;

    // 0x14101b4e1: mov rdi, r8
    rdi = v5527;

    // 0x14101b4e4: xor rdi, rax
    rdi = t133;

    // 0x14101b4e7: imul rdi, rax
    rdi = t134;

    // 0x14101b4eb: mov rcx, rdi
    rcx = v5689;

    // 0x14101b4ee: shr rcx, 0x3c
    rcx = t135;

    // 0x14101b4f2: mov r12, rdi
    r12 = v5689;

    // 0x14101b4f5: shr r12, 0x20
    r12 = t136;

    // 0x14101b4f9: shr r12, cl
    r12 = t137;

    // 0x14101b4fc: xor r12, rdi
    r12 = t138;

    // 0x14101b4ff: imul r12, rax
    r12 = t139;

    // 0x14101b503: xor r12, r15
    r12 = t140;

    // 0x14101b510: xor rax, r12
    rax = t141;

    // 0x14101b51d: xor r8, rdi
    r8 = t142;

    // 0x14101b520: imul r8, rdi
    r8 = t143;

    // 0x14101b524: mov rcx, r8
    rcx = v5754;

    // 0x14101b527: shr rcx, 0x3c
    rcx = t144;

    // 0x14101b52b: mov r12, r8
    r12 = v5754;

    // 0x14101b52e: shr r12, 0x20
    r12 = t145;

    // 0x14101b532: shr r12, cl
    r12 = t146;

    // 0x14101b535: or rax, rdx
    rax = t147;

    // 0x14101b538: xor r12, r8
    r12 = t148;

    // 0x14101b53b: imul r12, rdi
    r12 = t149;

    // 0x14101b53f: xor r12, r15
    r12 = t150;

    // 0x14101b54c: xor rcx, r12
    rcx = t151;

    // 0x14101b54f: shr r11b, 7
    r11 = t152;

    // 0x14101b553: mov edx, r14d
    rdx = t153;

    // 0x14101b556: xor dl, r11b
    rdx = t154;

    // 0x14101b559: and dl, sil
    rdx = t155;

    // 0x14101b55c: xor dl, r11b
    rdx = t156;

    // 0x14101b55f: or rcx, rax
    rcx = t157;

    // 0x14101b562: not dl
    rdx = t158;

    // 0x14101b564: setne al
    rax = t159;

    // 0x14101b567: and al, dl
    rax = t160;

    // 0x14101b569: xor r14b, al
    r14 = t161;

    // 0x14101b56c: and r14b, sil
    r14 = t162;

    // 0x14101b572: movzx eax, r14b
    rax = t163;

    // 0x14101b576: and eax, dword ptr [rbp - 0x10]
    rax = t164;

    // 0x14101b57d: imul r13, rax
    r13 = t165;

    // 0x14101b581: add rbx, r13
    rbx = t166;

    // 0x14101b58e: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3956;

    // 0x14101b592: mov rsi, rdi
    rsi = v5924;

    // 0x14101b595: xor rsi, rax
    rsi = t167;

    // 0x14101b598: imul rsi, rax
    rsi = t168;

    // 0x14101b59c: mov rcx, rsi
    rcx = v5935;

    // 0x14101b59f: shr rcx, 0x3c
    rcx = t169;

    // 0x14101b5a3: mov rdx, rsi
    rdx = v5935;

    // 0x14101b5a6: shr rdx, 0x20
    rdx = t170;

    // 0x14101b5aa: shr rdx, cl
    rdx = t171;

    // 0x14101b5b7: sub r15, rbx
    r15 = t172;

    // 0x14101b5ba: xor rdx, rsi
    rdx = t173;

    // 0x14101b5bd: imul rdx, rax
    rdx = t174;

    // 0x14101b5cb: mov rsi, rdi
    rsi = v5924;

    // 0x14101b5ce: mov r8, rdi
    r8 = v5924;

    // 0x14101b5d1: xor rsi, rax
    rsi = t175;

    // 0x14101b5d4: imul rsi, rax
    rsi = t176;

    // 0x14101b5d8: mov rcx, rsi
    rcx = v5998;

    // 0x14101b5db: shr rcx, 0x3c
    rcx = t177;

    // 0x14101b5df: mov r14, rsi
    r14 = v5998;

    // 0x14101b5e2: shr r14, 0x20
    r14 = t178;

    // 0x14101b5e6: shr r14, cl
    r14 = t179;

    // 0x14101b5e9: xor r14, rsi
    r14 = t180;

    // 0x14101b5ec: imul r14, rax
    r14 = t181;

    // 0x14101b5f0: xor rdx, r14
    rdx = t182;

    // 0x14101b5fd: xor rax, rdx
    rax = t183;

    // 0x14101b60a: xor rdi, rsi
    rdi = t184;

    // 0x14101b60d: imul rdi, rsi
    rdi = t185;

    // 0x14101b611: mov rcx, rdi
    rcx = v6063;

    // 0x14101b614: shr rcx, 0x3c
    rcx = t186;

    // 0x14101b618: mov rdx, rdi
    rdx = v6063;

    // 0x14101b61b: shr rdx, 0x20
    rdx = t187;

    // 0x14101b61f: shr rdx, cl
    rdx = t188;

    // 0x14101b622: xor rdx, rdi
    rdx = t189;

    // 0x14101b625: imul rdx, rsi
    rdx = t190;

    // 0x14101b629: xor rdx, r14
    rdx = t191;

    // 0x14101b636: mov rdi, r8
    rdi = v5989;

    // 0x14101b639: mov r10, r8
    r10 = v5989;

    // 0x14101b63c: xor rdi, rsi
    rdi = t192;

    // 0x14101b63f: imul rdi, rsi
    rdi = t193;

    // 0x14101b643: mov rcx, rdi
    rcx = v6123;

    // 0x14101b646: shr rcx, 0x3c
    rcx = t194;

    // 0x14101b64a: mov r8, rdi
    r8 = v6123;

    // 0x14101b64d: shr r8, 0x20
    r8 = t195;

    // 0x14101b651: shr r8, cl
    r8 = t196;

    // 0x14101b65e: xor rcx, rdx
    rcx = t197;

    // 0x14101b661: or rcx, rax
    rcx = t198;

    // 0x14101b664: xor r8, rdi
    r8 = t199;

    // 0x14101b667: imul r8, rsi
    r8 = t200;

    // 0x14101b66b: xor r8, r14
    r8 = t201;

    // 0x14101b678: xor rdx, r8
    rdx = t202;

    // 0x14101b67b: mov r12, qword ptr [rbp - 0x90]
    r12 = v2957;

    // 0x14101b687: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2988;

    // 0x14101b694: imul r15, r11
    r15 = v5966;

    // 0x14101b69a: or rdx, rcx
    rdx = t203;

    // 0x14101b69d: sete sil
    rsi = t204;

    // 0x14101b6ab: mov r8, r10
    r8 = v6114;

    // 0x14101b6ae: xor r8, rdx
    r8 = t205;

    // 0x14101b6b1: imul r8, rdx
    r8 = t206;

    // 0x14101b6b5: mov rcx, r8
    rcx = v6250;

    // 0x14101b6b8: shr rcx, 0x3c
    rcx = t207;

    // 0x14101b6bc: mov rdi, r8
    rdi = v6250;

    // 0x14101b6bf: shr rdi, 0x20
    rdi = t208;

    // 0x14101b6c3: shr rdi, cl
    rdi = t209;

    // 0x14101b6c6: xor rdi, r8
    rdi = t210;

    // 0x14101b6c9: imul rdi, rdx
    rdi = t211;

    // 0x14101b6cd: xor rdi, r14
    rdi = t212;

    // 0x14101b6d7: mov rcx, rdi
    rcx = v6290;

    // 0x14101b6da: sub rcx, r9
    rcx = t213;

    // 0x14101b6dd: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5211;

    // 0x14101b6e1: sub rcx, rdi
    rcx = t214;

    // 0x14101b6e4: sub rcx, r13
    rcx = t215;

    // 0x14101b6e7: sub rcx, r15
    rcx = t216;

    // 0x14101b6f4: add rdx, rcx
    rdx = t217;

    // 0x14101b6f7: add r9, qword ptr [rbp - 0x88]
    r9 = t218;

    // 0x14101b6fe: add r9, rdi
    r9 = t219;

    // 0x14101b701: add r9, r13
    r9 = t220;

    // 0x14101b704: add r9, r15
    r9 = t221;

    // 0x14101b711: add rcx, r9
    rcx = t222;

    // 0x14101b714: and esi, ebx
    rsi = t223;

    // 0x14101b716: imul rdx, rsi
    rdx = t224;

    // 0x14101b71a: mov r13, rsi
    r13 = v6397;

    // 0x14101b71d: add rcx, rdx
    rcx = t225;

    // 0x14101b720: mov rsi, rcx
    rsi = v6410;

    // 0x14101b731: or r8, qword ptr [rbp - 0x40]
    r8 = v2901;

    // 0x14101b735: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4565;

    // 0x14101b73c: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4632;

    // 0x14101b743: sub rdi, r10
    rdi = t226;

    // 0x14101b746: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5106;

    // 0x14101b74a: mov r14, qword ptr [rbp - 0x28]
    r14 = v5183;

    // 0x14101b74e: or rcx, r14
    rcx = v6463;

    // 0x14101b755: or r8, rcx
    r8 = v6465;

    // 0x14101b758: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5892;

    // 0x14101b75c: or r8, rbx
    r8 = t227;

    // 0x14101b75f: mov rcx, r8
    rcx = v6492;

    // 0x14101b762: imul rcx, rdi
    rcx = t228;

    // 0x14101b773: sub rdx, r10
    rdx = t229;

    // 0x14101b776: sub rdx, rcx
    rdx = t230;

    // 0x14101b783: add r9, rdx
    r9 = t231;

    // 0x14101b786: lea rdx, [rcx + r10]
    rdx = t232;

    // 0x14101b78a: sub rdi, rcx
    rdi = t233;

    // 0x14101b794: imul r9, r11
    r9 = v6532;

    // 0x14101b798: add rdx, r9
    rdx = t234;

    // 0x14101b79b: mov rcx, rdi
    rcx = v6542;

    // 0x14101b79e: sub rcx, r9
    rcx = t235;

    // 0x14101b7a1: mov r9, r13
    r9 = v6408;

    // 0x14101b7a4: imul rcx, r13
    rcx = t236;

    // 0x14101b7a8: add rcx, rdx
    rcx = t237;

    // 0x14101b7ab: mov r15, qword ptr [rbp - 0x78]
    r15 = v2673;

    // 0x14101b7b9: mov r13, qword ptr [rbp - 0x70]
    r13 = v3182;

    // 0x14101b7bd: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4578;

    // 0x14101b7c4: sub rdx, r13
    rdx = v6630;

    // 0x14101b7cd: or rsi, r9
    rsi = v6583;

    // 0x14101b7d0: mov rdi, r9
    rdi = v6583;

    // 0x14101b7d3: imul rdx, rsi
    rdx = t238;

    // 0x14101b7d7: add rdx, r13
    rdx = v6658;

    // 0x14101b7e8: sete al
    rax = t239;

    // 0x14101b7eb: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5144;

    // 0x14101b7ef: and edx, eax
    rdx = t240;

    // 0x14101b7f1: or rdx, qword ptr [rbp - 0x98]
    rdx = v6701;

    // 0x14101b7ff: or r9, r11
    r9 = t241;

    // 0x14101b802: or rdx, r9
    rdx = t242;

    // 0x14101b805: mov rcx, rbx
    rcx = v6490;

    // 0x14101b808: or rdx, rbx
    rdx = t243;

    // 0x14101b819: imul rax, rdx
    rax = t244;

    // 0x14101b827: add r10, rax
    r10 = t245;

    // 0x14101b82a: imul r10, qword ptr [rbp - 0xc0]
    r10 = t246;

    // 0x14101b832: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2988;

    // 0x14101b839: mov eax, dword ptr [rbp - 0x50]
    rax = t247;

    // 0x14101b83c: and al, byte ptr [rbp - 2]
    rax = t248;

    // 0x14101b83f: movzx eax, al
    rax = t249;

    // 0x14101b842: mov ebx, dword ptr [rbp - 0x54]
    rbx = t250;

    // 0x14101b845: and ebx, eax
    rbx = t251;

    // 0x14101b853: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4423;

    // 0x14101b85d: mov rax, rdx
    rax = v6782;

    // 0x14101b860: mov r12, qword ptr [rbp - 0x100]
    r12 = v4367;

    // 0x14101b86a: or eax, ebx
    rax = t252;

    // 0x14101b86c: or eax, r14d
    rax = t253;

    // 0x14101b86f: or r11d, edi
    r11 = t223;

    // 0x14101b872: or r11d, eax
    r11 = t254;

    // 0x14101b875: or r11d, ecx
    r11 = t255;

    // 0x14101b882: imul rbx, r11
    rbx = t256;

    // 0x14101b886: mov rax, r11
    rax = v6884;

    // 0x14101b893: mul rdx
    rax = t257;
    rdx = t258;

    // 0x14101b896: add rdx, rbx
    rdx = t259;

    // 0x14101b8a3: add rax, rbx
    rax = t260;

    // 0x14101b8b0: adc rbx, rdx
    rbx = t261;

    // 0x14101b8ba: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4606;

    // 0x14101b8c5: mov r10, qword ptr [rbp - 0xf0]
    r10 = v4593;

    // 0x14101b8d3: add rdx, r10
    rdx = v6953;

    // 0x14101b8d6: add rdx, rbx
    rdx = v6947;

    // 0x14101b8e7: mov rax, qword ptr [rbp - 0x60]
    rax = v4645;

    // 0x14101b8eb: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4619;

    // 0x14101b8f2: sub rdx, rax
    rdx = t262;

    // 0x14101b8f5: imul rdx, rsi
    rdx = t263;

    // 0x14101b8f9: add rdx, rax
    rdx = t264;

    // 0x14101b8fc: mov rsi, rax
    rsi = v7000;

    // 0x14101b906: mov rdi, r15
    rdi = v6597;

    // 0x14101b913: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4341;

    // 0x14101b91a: imul rax, rdx
    rax = t265;

    // 0x14101b928: imul rcx, rdx
    rcx = t266;

    // 0x14101b92c: or rdx, r12
    rdx = t267;

    // 0x14101b92f: mov r11, r12
    r11 = v6843;

    // 0x14101b932: or rdx, qword ptr [rbp - 0x40]
    rdx = t268;

    // 0x14101b956: mov r12, rdx
    r12 = v7077;

    // 0x14101b95d: add r12, rbx
    r12 = v7073;

    // 0x14101b97b: add rbx, rdx
    rbx = v7097;

    // 0x14101b97e: add r10, rbx
    r10 = v7103;

    // 0x14101b985: add r14, rdx
    r14 = v7097;

    // 0x14101b988: mov r15, qword ptr [rbp - 0x10]
    r15 = v5892;

    // 0x14101b98c: imul r10, r15
    r10 = t269;

    // 0x14101b990: add r12, r10
    r12 = v7143;

    // 0x14101b993: sub r14, r10
    r14 = t270;

    // 0x14101b996: imul r14, r9
    r14 = t271;

    // 0x14101b99a: add r14, r12
    r14 = t272;

    // 0x14101b9ae: imul rdx, qword ptr [rbp - 0x18]
    rdx = t273;

    // 0x14101b9bd: add r9, rdx
    r9 = t274;

    // 0x14101b9c0: imul r9, rsi
    r9 = t275;

    // 0x14101b9cb: mov r10, qword ptr [rbp - 0x108]
    r10 = v4658;

    // 0x14101b9d2: sub r10, r13
    r10 = v7217;

    // 0x14101b9d5: imul r8, r10
    r8 = t276;

    // 0x14101b9d9: mov r9, qword ptr [rbp - 0x68]
    r9 = v3956;

    // 0x14101b9dd: sub r9, r13
    r9 = v7231;

    // 0x14101b9e0: lea rdx, [r8 + r13]
    rdx = v7227;

    // 0x14101b9e4: sub r9, r8
    r9 = t277;

    // 0x14101b9e7: sub r10, r8
    r10 = t278;

    // 0x14101b9ea: mov r14, qword ptr [rbp - 0xa8]
    r14 = v6217;

    // 0x14101b9f1: imul r9, r14
    r9 = v7243;

    // 0x14101b9f5: add rdx, r9
    rdx = t279;

    // 0x14101b9f8: sub r10, r9
    r10 = t280;

    // 0x14101b9fb: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v6583;

    // 0x14101ba02: imul r10, rbx
    r10 = t281;

    // 0x14101ba06: add r10, rdx
    r10 = t282;

    // 0x14101ba1a: mov r9, qword ptr [rbp - 0x28]
    r9 = v5183;

    // 0x14101ba1e: imul rdx, r9
    rdx = t283;

    // 0x14101ba2c: add r8, rdx
    r8 = t284;

    // 0x14101ba2f: add rdx, qword ptr [rbp - 0xb0]
    rdx = t285;

    // 0x14101ba36: imul r8, r15
    r8 = t286;

    // 0x14101ba3a: sub rdx, r8
    rdx = t287;

    // 0x14101ba47: add rsi, rdx
    rsi = t288;

    // 0x14101ba54: imul rdx, r9
    rdx = t289;

    // 0x14101ba58: add rdx, qword ptr [rbp - 0x88]
    rdx = t290;

    // 0x14101ba5f: add rdx, r8
    rdx = t291;

    // 0x14101ba6c: add r8, rdx
    r8 = t292;

    // 0x14101ba6f: imul rsi, rbx
    rsi = t293;

    // 0x14101ba73: add r8, rsi
    r8 = t294;

    // 0x14101ba87: add rdx, rcx
    rdx = t295;

    // 0x14101ba8a: imul rdx, r11
    rdx = v7411;

    // 0x14101ba8e: sub rcx, rdx
    rcx = t296;

    // 0x14101ba9b: add rsi, rcx
    rsi = t297;

    // 0x14101baa3: sub rcx, rsi
    rcx = v7423;

    // 0x14101bab0: add r8, rcx
    r8 = t298;

    // 0x14101bab3: imul r8, r9
    r8 = t299;

    // 0x14101bab7: sub rcx, r8
    rcx = t300;

    // 0x14101bac4: add r9, rcx
    r9 = t301;

    // 0x14101bac7: imul r9, r15
    r9 = t302;

    // 0x14101bacb: sub rcx, r9
    rcx = t303;

    // 0x14101bad8: add r10, rcx
    r10 = t304;

    // 0x14101badb: imul r10, r14
    r10 = v7499;

    // 0x14101badf: sub rcx, r10
    rcx = t305;

    // 0x14101baec: add r11, rcx
    r11 = t306;

    // 0x14101baef: imul r11, rbx
    r11 = t307;

    // 0x14101baf3: add rax, qword ptr [rbp - 0x118]
    rax = t308;

    // 0x14101bafa: add rax, rdx
    rax = t309;

    // 0x14101bafd: add rax, rsi
    rax = v7541;

    // 0x14101bb00: add rax, r8
    rax = t310;

    // 0x14101bb03: add rax, r9
    rax = t311;

    // 0x14101bb06: add rax, r10
    rax = t312;

    // 0x14101bb09: add rax, r11
    rax = t313;

    // 0x14101bb0c: add rax, qword ptr [rbp - 0x38]
    rax = t314;

    // 0x14101bb1a: add rcx, rax
    rcx = t315;

    // 0x14101bb1d: mov r12, rdi
    r12 = v7037;

    // 0x14101bb27: pop rbp
    rbp = v2057;

    // 0x1403bcfeb: mov rsp, r12
    rsp = v7607;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6589;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6662;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6776;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7016;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7167;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7202;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7287;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403bcffb: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t316;
    *(uint8_t*)0x7fff001fee4e = t317;
    *(uint8_t*)0x7fff001fee4d = t318;
    *(uint8_t*)0x7fff001fee4c = t319;
    *(uint8_t*)0x7fff001fee4b = t320;
    *(uint8_t*)0x7fff001fee4a = t321;
    *(uint8_t*)0x7fff001fee49 = t322;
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
    *(uint8_t*)0x7fff001fee77 = t323;
    *(uint8_t*)0x7fff001fee76 = t324;
    *(uint8_t*)0x7fff001fee75 = t325;
    *(uint8_t*)0x7fff001fee74 = t326;
    *(uint8_t*)0x7fff001fee73 = t327;
    *(uint8_t*)0x7fff001fee72 = t328;
    *(uint8_t*)0x7fff001fee71 = t329;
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
    *(uint8_t*)0x7fff001fee97 = t330;
    *(uint8_t*)0x7fff001fee96 = t331;
    *(uint8_t*)0x7fff001fee95 = t332;
    *(uint8_t*)0x7fff001fee94 = t333;
    *(uint8_t*)0x7fff001fee93 = t334;
    *(uint8_t*)0x7fff001fee92 = t335;
    *(uint8_t*)0x7fff001fee91 = t336;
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
    *(uint8_t*)0x7fff001feecf = t337;
    *(uint8_t*)0x7fff001feece = t338;
    *(uint8_t*)0x7fff001feecd = t339;
    *(uint8_t*)0x7fff001feecc = t340;
    *(uint8_t*)0x7fff001feecb = t341;
    *(uint8_t*)0x7fff001feeca = t342;
    *(uint8_t*)0x7fff001feec9 = t343;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t344;
    *(uint8_t*)0x7fff001fee26 = t345;
    *(uint8_t*)0x7fff001fee25 = t346;
    *(uint8_t*)0x7fff001fee24 = t347;
    *(uint8_t*)0x7fff001fee23 = t348;
    *(uint8_t*)0x7fff001fee22 = t349;
    *(uint8_t*)0x7fff001fee21 = t350;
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
    *(uint8_t*)0x7fff001fef2f = t351;
    *(uint8_t*)0x7fff001fef2e = t352;
    *(uint8_t*)0x7fff001fef2d = t353;
    *(uint8_t*)0x7fff001fef2c = t354;
    *(uint8_t*)0x7fff001fef2b = t355;
    *(uint8_t*)0x7fff001fef2a = t356;
    *(uint8_t*)0x7fff001fef29 = t357;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t358;
    *(uint8_t*)0x7fff001fef3e = t359;
    *(uint8_t*)0x7fff001fef3d = t360;
    *(uint8_t*)0x7fff001fef3c = t361;
    *(uint8_t*)0x7fff001fef3b = t362;
    *(uint8_t*)0x7fff001fef3a = t363;
    *(uint8_t*)0x7fff001fef39 = t364;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t365;
    *(uint8_t*)0x7fff001fef46 = t366;
    *(uint8_t*)0x7fff001fef45 = t367;
    *(uint8_t*)0x7fff001fef44 = t368;
    *(uint8_t*)0x7fff001fef43 = t369;
    *(uint8_t*)0x7fff001fef42 = t370;
    *(uint8_t*)0x7fff001fef41 = t371;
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
    *(uint8_t*)0x7fff001fef67 = t372;
    *(uint8_t*)0x7fff001fef66 = t373;
    *(uint8_t*)0x7fff001fef65 = t374;
    *(uint8_t*)0x7fff001fef64 = t375;
    *(uint8_t*)0x7fff001fef63 = t376;
    *(uint8_t*)0x7fff001fef62 = t377;
    *(uint8_t*)0x7fff001fef61 = t378;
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
    *(uint8_t*)0x7fff001fef97 = t379;
    *(uint8_t*)0x7fff001fef96 = t380;
    *(uint8_t*)0x7fff001fef95 = t381;
    *(uint8_t*)0x7fff001fef94 = t382;
    *(uint8_t*)0x7fff001fef93 = t383;
    *(uint8_t*)0x7fff001fef92 = t384;
    *(uint8_t*)0x7fff001fef91 = t385;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t386;
    *(uint8_t*)0x7fff001fef9e = t387;
    *(uint8_t*)0x7fff001fef9d = t388;
    *(uint8_t*)0x7fff001fef9c = t389;
    *(uint8_t*)0x7fff001fef9b = t390;
    *(uint8_t*)0x7fff001fef9a = t391;
    *(uint8_t*)0x7fff001fef99 = t392;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t393;
    *(uint8_t*)0x7fff001fefb6 = t394;
    *(uint8_t*)0x7fff001fefb5 = t395;
    *(uint8_t*)0x7fff001fefb4 = t396;
    *(uint8_t*)0x7fff001fefb3 = t397;
    *(uint8_t*)0x7fff001fefb2 = t398;
    *(uint8_t*)0x7fff001fefb1 = t399;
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

    // 0x1404169c4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400e7092: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400e70a3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14101abd7: push rbp
    *(uint8_t*)0x7fff001fee37 = t372;
    *(uint8_t*)0x7fff001fee36 = t373;
    *(uint8_t*)0x7fff001fee35 = t374;
    *(uint8_t*)0x7fff001fee34 = t375;
    *(uint8_t*)0x7fff001fee33 = t376;
    *(uint8_t*)0x7fff001fee32 = t377;
    *(uint8_t*)0x7fff001fee31 = t378;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14101ac03: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x2844a18d16729d9b;

    // 0x14101ac09: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2820;

    // 0x14101ac1c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x2844a18d16729d9c;

    // 0x14101ac24: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x14101ac33: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x34a130d1cf8f8010;

    // 0x14101ac39: mov dword ptr [rbp - 0x1c], ecx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint32_t*)0x7fff001fee14 = 0x1;

    // 0x14101ac4e: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x34a130d1cf8f800f;

    // 0x14101ac59: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2901;

    // 0x14101ac8e: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x5803b1b88ea2889;

    // 0x14101ac91: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14101aca1: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x5803b1b88ea288a;

    // 0x14101acb8: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0xf7;
    *(uint8_t*)0x7fff001feda6 = 0x25;
    *(uint8_t*)0x7fff001feda5 = 0x81;
    *(uint8_t*)0x7fff001feda4 = 0x47;
    *(uint8_t*)0x7fff001feda3 = 0x49;
    *(uint8_t*)0x7fff001feda2 = 0xea;
    *(uint8_t*)0x7fff001feda1 = 0xe;
    *(uint64_t*)0x7fff001feda0 = v2957;

    // 0x14101acdd: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x14101ace9: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v3067;

    // 0x14101acf4: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2988;

    // 0x14101acfb: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3095;

    // 0x14101ad33: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3163;

    // 0x14101ad4d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3182;

    // 0x14101adbf: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14101adc6: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14101adf5: cmp r13, r14
    *(bytes<0>*)<sym> = v3248;

    // 0x14101ae1e: cmp rcx, r14
    *(bytes<0>*)<sym> = v3279;

    // 0x14101ae79: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14101ae80: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14101ae91: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14101ae97: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14101aec9: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x6;
    *(uint8_t*)0x7fff001fedb6 = 0xbb;
    *(uint8_t*)0x7fff001fedb5 = 0x3;
    *(uint8_t*)0x7fff001fedb4 = 0x43;
    *(uint8_t*)0x7fff001fedb3 = 0xeb;
    *(uint8_t*)0x7fff001fedb2 = 0xfc;
    *(uint8_t*)0x7fff001fedb1 = 0xf;
    *(uint64_t*)0x7fff001fedb0 = v3783;

    // 0x14101aee6: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3820;

    // 0x14101af9d: cmp r9, rax
    *(bytes<0>*)<sym> = t400;

    // 0x14101afa3: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t401;
    *(uint8_t*)0x7fff001fee2e = t401;

    // 0x14101afb3: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t402;
    *(uint8_t*)0x7fff001fedce = t403;
    *(uint8_t*)0x7fff001fedcd = t404;
    *(uint8_t*)0x7fff001fedcc = t405;
    *(uint8_t*)0x7fff001fedcb = t406;
    *(uint8_t*)0x7fff001fedca = t407;
    *(uint8_t*)0x7fff001fedc9 = t408;
    *(uint64_t*)0x7fff001fedc8 = v3956;

    // 0x14101afe5: cmp r8, rax
    *(bytes<0>*)<sym> = t409;

    // 0x14101afeb: mov r9d, ecx
    *(bytes<0>*)<sym> = t410;

    // 0x14101afee: mov dword ptr [rbp - 0x54], ecx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = t411;
    *(uint32_t*)0x7fff001feddc = t410;

    // 0x14101b031: cmp r8, rax
    *(bytes<0>*)<sym> = t412;

    // 0x14101b037: mov ebx, ecx
    *(bytes<0>*)<sym> = t413;

    // 0x14101b039: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = t414;
    *(uint32_t*)0x7fff001fede0 = t413;

    // 0x14101b098: movzx eax, dl
    *(bytes<0>*)<sym> = t415;
    *(bytes<0>*)<sym> = t416;

    // 0x14101b09b: and eax, ebx
    *(bytes<0>*)<sym> = t417;

    // 0x14101b09d: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t418;
    *(uint8_t*)0x7fff001fed26 = t419;
    *(uint8_t*)0x7fff001fed25 = t420;
    *(uint8_t*)0x7fff001fed24 = t421;
    *(uint8_t*)0x7fff001fed23 = t422;
    *(uint8_t*)0x7fff001fed22 = t423;
    *(uint8_t*)0x7fff001fed21 = t424;
    *(uint64_t*)0x7fff001fed20 = v4341;

    // 0x14101b0b6: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4367;

    // 0x14101b0dd: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4b8f20b21449555d;

    // 0x14101b0e6: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4423;

    // 0x14101b126: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x564816e54474d216;

    // 0x14101b12d: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14101b15a: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0xb5;
    *(uint8_t*)0x7fff001fedae = 0xf1;
    *(uint8_t*)0x7fff001fedad = 0xad;
    *(uint8_t*)0x7fff001fedac = 0x57;
    *(uint8_t*)0x7fff001fedab = 0xde;
    *(uint8_t*)0x7fff001fedaa = 0x19;
    *(uint8_t*)0x7fff001feda9 = 0x8d;
    *(uint64_t*)0x7fff001feda8 = v4552;

    // 0x14101b166: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t425;
    *(uint8_t*)0x7fff001fed66 = t426;
    *(uint8_t*)0x7fff001fed65 = t427;
    *(uint8_t*)0x7fff001fed64 = t428;
    *(uint8_t*)0x7fff001fed63 = t429;
    *(uint8_t*)0x7fff001fed62 = t430;
    *(uint8_t*)0x7fff001fed61 = t431;
    *(uint64_t*)0x7fff001fed60 = v4565;

    // 0x14101b172: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t432;
    *(uint8_t*)0x7fff001fed5e = t433;
    *(uint8_t*)0x7fff001fed5d = t434;
    *(uint8_t*)0x7fff001fed5c = t435;
    *(uint8_t*)0x7fff001fed5b = t436;
    *(uint8_t*)0x7fff001fed5a = t437;
    *(uint8_t*)0x7fff001fed59 = t438;
    *(uint64_t*)0x7fff001fed58 = v4578;

    // 0x14101b189: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4593;

    // 0x14101b198: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4606;

    // 0x14101b1a7: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t439;
    *(uint8_t*)0x7fff001fed3e = t440;
    *(uint8_t*)0x7fff001fed3d = t441;
    *(uint8_t*)0x7fff001fed3c = t442;
    *(uint8_t*)0x7fff001fed3b = t443;
    *(uint8_t*)0x7fff001fed3a = t444;
    *(uint8_t*)0x7fff001fed39 = t445;
    *(uint64_t*)0x7fff001fed38 = v4619;

    // 0x14101b1b6: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t446;
    *(uint8_t*)0x7fff001fed6e = t447;
    *(uint8_t*)0x7fff001fed6d = t448;
    *(uint8_t*)0x7fff001fed6c = t449;
    *(uint8_t*)0x7fff001fed6b = t450;
    *(uint8_t*)0x7fff001fed6a = t451;
    *(uint8_t*)0x7fff001fed69 = t452;
    *(uint64_t*)0x7fff001fed68 = v4632;

    // 0x14101b1c5: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t453;
    *(uint8_t*)0x7fff001fedd6 = t454;
    *(uint8_t*)0x7fff001fedd5 = t455;
    *(uint8_t*)0x7fff001fedd4 = t456;
    *(uint8_t*)0x7fff001fedd3 = t457;
    *(uint8_t*)0x7fff001fedd2 = t458;
    *(uint8_t*)0x7fff001fedd1 = t459;
    *(uint64_t*)0x7fff001fedd0 = v4645;

    // 0x14101b1d1: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t460;
    *(uint8_t*)0x7fff001fed2e = t461;
    *(uint8_t*)0x7fff001fed2d = t462;
    *(uint8_t*)0x7fff001fed2c = t463;
    *(uint8_t*)0x7fff001fed2b = t464;
    *(uint8_t*)0x7fff001fed2a = t465;
    *(uint8_t*)0x7fff001fed29 = t466;
    *(uint64_t*)0x7fff001fed28 = v4658;

    // 0x14101b1ea: mov qword ptr [rcx + rbx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x60;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x4;
    *(uint64_t*)0x7fff001ff008 = v4675;

    // 0x14101b20d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xb79884fe538f0a;

    // 0x14101b216: mov dword ptr [rbp - 0x4c], ecx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x14101b2c0: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t467;
    *(uint8_t*)0x7fff001fed76 = t468;
    *(uint8_t*)0x7fff001fed75 = t469;
    *(uint8_t*)0x7fff001fed74 = t470;
    *(uint8_t*)0x7fff001fed73 = t471;
    *(uint8_t*)0x7fff001fed72 = t472;
    *(uint8_t*)0x7fff001fed71 = t473;
    *(uint64_t*)0x7fff001fed70 = v4591;

    // 0x14101b309: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t474;
    *(uint8_t*)0x7fff001fed7e = t475;
    *(uint8_t*)0x7fff001fed7d = t476;
    *(uint8_t*)0x7fff001fed7c = t477;
    *(uint8_t*)0x7fff001fed7b = t478;
    *(uint8_t*)0x7fff001fed7a = t479;
    *(uint8_t*)0x7fff001fed79 = t480;
    *(uint64_t*)0x7fff001fed78 = v5028;

    // 0x14101b342: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5106;

    // 0x14101b35c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5144;

    // 0x14101b37a: and eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t481;

    // 0x14101b37d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t482;
    *(uint8_t*)0x7fff001fee0e = t483;
    *(uint8_t*)0x7fff001fee0d = t484;
    *(uint8_t*)0x7fff001fee0c = t485;
    *(uint8_t*)0x7fff001fee0b = t486;
    *(uint8_t*)0x7fff001fee0a = t487;
    *(uint8_t*)0x7fff001fee09 = t488;
    *(uint64_t*)0x7fff001fee08 = v5183;

    // 0x14101b392: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t489;
    *(uint8_t*)0x7fff001fedfe = t490;
    *(uint8_t*)0x7fff001fedfd = t491;
    *(uint8_t*)0x7fff001fedfc = t492;
    *(uint8_t*)0x7fff001fedfb = t493;
    *(uint8_t*)0x7fff001fedfa = t494;
    *(uint8_t*)0x7fff001fedf9 = t495;
    *(uint64_t*)0x7fff001fedf8 = v5211;

    // 0x14101b3b9: mov r8d, eax
    *(bytes<0>*)<sym> = t496;

    // 0x14101b3d0: and r8d, eax
    *(bytes<0>*)<sym> = t497;

    // 0x14101b3da: cmp r11d, r8d
    *(bytes<0>*)<sym> = t498;

    // 0x14101b3ea: add eax, edx
    *(bytes<0>*)<sym> = t499;

    // 0x14101b3ec: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t500;

    // 0x14101b401: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14101b410: and r11d, edi
    *(bytes<0>*)<sym> = t500;

    // 0x14101b41c: cmp r12d, r11d
    *(bytes<0>*)<sym> = t501;

    // 0x14101b426: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14101b453: movzx eax, r11b
    *(bytes<0>*)<sym> = t502;
    *(bytes<0>*)<sym> = t503;

    // 0x14101b48e: mov esi, r14d
    *(bytes<0>*)<sym> = t504;

    // 0x14101b553: mov edx, r14d
    *(bytes<0>*)<sym> = t504;

    // 0x14101b572: movzx eax, r14b
    *(bytes<0>*)<sym> = t505;
    *(bytes<0>*)<sym> = t506;

    // 0x14101b576: and eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t507;

    // 0x14101b579: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t508;
    *(uint8_t*)0x7fff001fee26 = t509;
    *(uint8_t*)0x7fff001fee25 = t510;
    *(uint8_t*)0x7fff001fee24 = t511;
    *(uint8_t*)0x7fff001fee23 = t512;
    *(uint8_t*)0x7fff001fee22 = t513;
    *(uint8_t*)0x7fff001fee21 = t514;
    *(uint64_t*)0x7fff001fee20 = v5892;

    // 0x14101b6d0: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t515;
    *(uint8_t*)0x7fff001fed86 = t516;
    *(uint8_t*)0x7fff001fed85 = t517;
    *(uint8_t*)0x7fff001fed84 = t518;
    *(uint8_t*)0x7fff001fed83 = t519;
    *(uint8_t*)0x7fff001fed82 = t520;
    *(uint8_t*)0x7fff001fed81 = t521;
    *(uint64_t*)0x7fff001fed80 = v6290;

    // 0x14101b714: and esi, ebx
    *(bytes<0>*)<sym> = t522;

    // 0x14101b723: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t523;
    *(uint8_t*)0x7fff001fedfe = t524;
    *(uint8_t*)0x7fff001fedfd = t525;
    *(uint8_t*)0x7fff001fedfc = t526;
    *(uint8_t*)0x7fff001fedfb = t527;
    *(uint8_t*)0x7fff001fedfa = t528;
    *(uint8_t*)0x7fff001fedf9 = t529;
    *(uint64_t*)0x7fff001fedf8 = v6410;

    // 0x14101b751: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t530;
    *(uint8_t*)0x7fff001fedf6 = t531;
    *(uint8_t*)0x7fff001fedf5 = t532;
    *(uint8_t*)0x7fff001fedf4 = t533;
    *(uint8_t*)0x7fff001fedf3 = t486;
    *(uint8_t*)0x7fff001fedf2 = t487;
    *(uint8_t*)0x7fff001fedf1 = t488;
    *(uint64_t*)0x7fff001fedf0 = v6465;

    // 0x14101b78d: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6217;

    // 0x14101b7af: mov qword ptr [r15], rsi
    *(uint8_t*)0x7fff001fee47 = t534;
    *(uint8_t*)0x7fff001fee46 = t535;
    *(uint8_t*)0x7fff001fee45 = t536;
    *(uint8_t*)0x7fff001fee44 = t537;
    *(uint8_t*)0x7fff001fee43 = t538;
    *(uint8_t*)0x7fff001fee42 = t539;
    *(uint8_t*)0x7fff001fee41 = t540;
    *(uint64_t*)0x7fff001fee40 = v6418;

    // 0x14101b7b2: mov qword ptr [r15 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t541;
    *(uint8_t*)0x7fff001fee4e = t542;
    *(uint8_t*)0x7fff001fee4d = t543;
    *(uint8_t*)0x7fff001fee4c = t544;
    *(uint8_t*)0x7fff001fee4b = t545;
    *(uint8_t*)0x7fff001fee4a = t546;
    *(uint8_t*)0x7fff001fee49 = t547;
    *(uint64_t*)0x7fff001fee48 = v6589;

    // 0x14101b7da: mov qword ptr [r15 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t548;
    *(uint8_t*)0x7fff001fee76 = t549;
    *(uint8_t*)0x7fff001fee75 = t550;
    *(uint8_t*)0x7fff001fee74 = t551;
    *(uint8_t*)0x7fff001fee73 = t552;
    *(uint8_t*)0x7fff001fee72 = t553;
    *(uint8_t*)0x7fff001fee71 = t554;
    *(uint64_t*)0x7fff001fee70 = v6662;

    // 0x14101b7e0: cmp qword ptr [rbp - 0xb8], 0
    *(bytes<0>*)<sym> = v5028;

    // 0x14101b7ef: and edx, eax
    *(bytes<0>*)<sym> = t555;

    // 0x14101b7f8: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t556;
    *(uint8_t*)0x7fff001fed96 = t557;
    *(uint8_t*)0x7fff001fed95 = t558;
    *(uint8_t*)0x7fff001fed94 = t559;
    *(uint8_t*)0x7fff001fed93 = t560;
    *(uint8_t*)0x7fff001fed92 = t561;
    *(uint8_t*)0x7fff001fed91 = t562;
    *(uint64_t*)0x7fff001fed90 = v6583;

    // 0x14101b80b: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t563;
    *(uint8_t*)0x7fff001fee1e = t564;
    *(uint8_t*)0x7fff001fee1d = t565;
    *(uint8_t*)0x7fff001fee1c = t566;
    *(uint8_t*)0x7fff001fee1b = t567;
    *(uint8_t*)0x7fff001fee1a = t568;
    *(uint8_t*)0x7fff001fee19 = t569;
    *(uint64_t*)0x7fff001fee18 = v6742;

    // 0x14101b839: mov eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t413;

    // 0x14101b83f: movzx eax, al
    *(bytes<0>*)<sym> = t570;
    *(bytes<0>*)<sym> = t571;

    // 0x14101b842: mov ebx, dword ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = t410;

    // 0x14101b845: and ebx, eax
    *(bytes<0>*)<sym> = t572;

    // 0x14101b86a: or eax, ebx
    *(bytes<0>*)<sym> = t573;

    // 0x14101b86c: or eax, r14d
    *(bytes<0>*)<sym> = t574;

    // 0x14101b872: or r11d, eax
    *(bytes<0>*)<sym> = t575;

    // 0x14101b875: or r11d, ecx
    *(bytes<0>*)<sym> = t576;

    // 0x14101b8b3: mov qword ptr [r15 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t577;
    *(uint8_t*)0x7fff001feece = t578;
    *(uint8_t*)0x7fff001feecd = t579;
    *(uint8_t*)0x7fff001feecc = t580;
    *(uint8_t*)0x7fff001feecb = t581;
    *(uint8_t*)0x7fff001feeca = t582;
    *(uint8_t*)0x7fff001feec9 = t583;
    *(uint64_t*)0x7fff001feec8 = v6776;

    // 0x14101b8d9: mov qword ptr [r15 + 0xb0], rax
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v6957;

    // 0x14101b8e0: mov qword ptr [r15 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v6970;

    // 0x14101b8ff: mov qword ptr [r15 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t584;
    *(uint8_t*)0x7fff001fef2e = t585;
    *(uint8_t*)0x7fff001fef2d = t586;
    *(uint8_t*)0x7fff001fef2c = t587;
    *(uint8_t*)0x7fff001fef2b = t588;
    *(uint8_t*)0x7fff001fef2a = t589;
    *(uint8_t*)0x7fff001fef29 = t590;
    *(uint64_t*)0x7fff001fef28 = v7016;

    // 0x14101b99d: mov qword ptr [rdi + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t591;
    *(uint8_t*)0x7fff001fef36 = t592;
    *(uint8_t*)0x7fff001fef35 = t593;
    *(uint8_t*)0x7fff001fef34 = t594;
    *(uint8_t*)0x7fff001fef33 = t595;
    *(uint8_t*)0x7fff001fef32 = t596;
    *(uint8_t*)0x7fff001fef31 = t597;
    *(uint64_t*)0x7fff001fef30 = v7167;

    // 0x14101b9c4: mov qword ptr [rdi + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t598;
    *(uint8_t*)0x7fff001fef66 = t599;
    *(uint8_t*)0x7fff001fef65 = t600;
    *(uint8_t*)0x7fff001fef64 = t601;
    *(uint8_t*)0x7fff001fef63 = t602;
    *(uint8_t*)0x7fff001fef62 = t603;
    *(uint8_t*)0x7fff001fef61 = t604;
    *(uint64_t*)0x7fff001fef60 = v7202;

    // 0x14101ba09: mov qword ptr [rdi + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t605;
    *(uint8_t*)0x7fff001fefb6 = t606;
    *(uint8_t*)0x7fff001fefb5 = t607;
    *(uint8_t*)0x7fff001fefb4 = t608;
    *(uint8_t*)0x7fff001fefb3 = t609;
    *(uint8_t*)0x7fff001fefb2 = t610;
    *(uint8_t*)0x7fff001fefb1 = t611;
    *(uint64_t*)0x7fff001fefb0 = v7287;

    // 0x14101ba76: mov qword ptr [rdi + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t612;
    *(uint8_t*)0x7fff001fefde = t613;
    *(uint8_t*)0x7fff001fefdd = t614;
    *(uint8_t*)0x7fff001fefdc = t615;
    *(uint8_t*)0x7fff001fefdb = t616;
    *(uint8_t*)0x7fff001fefda = t617;
    *(uint8_t*)0x7fff001fefd9 = t618;
    *(uint64_t*)0x7fff001fefd8 = v7390;

    // 0x1403bcfee: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xcf;
    *(uint64_t*)0x7fff001fee38 = 0x1403bcff3;

    // 0x1403bcffb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xcf;
    *(uint64_t*)0x7fff001feff8 = 0x1403bcfff;

    // 0x600000000400: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x600000000402: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x600000000404: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x600000000406: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x600000000408: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x60000000040a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x60000000040c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x60000000040e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x600000000410: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x600000000412: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x600000000414: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x600000000416: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x600000000418: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x60000000041a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x60000000041c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x60000000041e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x600000000420: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x600000000422: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x600000000424: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x600000000426: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x600000000428: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x60000000042a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x60000000042c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x60000000042e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x600000000430: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x600000000432: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x600000000434: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x600000000436: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x600000000438: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x60000000043a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x60000000043c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x60000000043e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x600000000440: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x600000000442: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x600000000444: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x600000000446: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x600000000448: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x60000000044a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x60000000044c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x60000000044e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x600000000450: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x600000000452: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x600000000454: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;
```
