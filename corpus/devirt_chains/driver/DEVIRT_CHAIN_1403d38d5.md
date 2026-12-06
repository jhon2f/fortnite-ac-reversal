# Devirtualized pseudocode — chain driver_1403d38d5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d38d5` |
| seed | `0x52370a034aa5e1a2` |
| insns_emulated | `4000` |
| expected_insns | `891` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3f2f58633fec5c13` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 844 |
| raw mem_writes | 7184 |
| stmts after lifting | 8028 |
| constant-only writes before fold | 7218 |
| constant-only writes after fold  | 7218 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 6643 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0x3f2f58633fec4445
   rcx = 0x2
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x3f2f58633fec5c15
```

## CSE common sub-expressions

```
    t1 = (v3960 + v2055)
    t2 = (v3975 + v3967)
    t3 = (v4002 ^ v4000)
    t4 = (v4004 * v4000)
    t5 = (v4015 >> 0x3c)
    t6 = (v4024 >> 0x20)
    t7 = (v4026 >> (zext<64>(extract<7:0>(v4017)) & 0x3f))
    t8 = (v4033 ^ v4011)
    t9 = (v4051 ^ v4049)
   t10 = (v4053 * v4049)
   t11 = (v4064 >> 0x3c)
   t12 = (v4073 >> 0x20)
   t13 = (v4075 >> (zext<64>(extract<7:0>(v4066)) & 0x3f))
   t14 = (v4047 * v4000)
   t15 = (v4082 ^ v4060)
   t16 = (v4093 * v4049)
   t17 = (v4106 ^ v4104)
   t18 = (v4108 * v4104)
   t19 = (v4119 >> 0x3c)
   t20 = (v4128 >> 0x20)
   t21 = (v4130 >> (zext<64>(extract<7:0>(v4121)) & 0x3f))
   t22 = (v4137 ^ v4115)
   t23 = (v4144 * v4104)
   t24 = (v4151 ^ v4100)
   t25 = (v4162 ^ v4155)
   t26 = (v4173 ^ v4171)
   t27 = (v4175 * v4171)
   t28 = (v4186 >> 0x3c)
   t29 = (v4195 >> 0x20)
   t30 = (v4197 >> (zext<64>(extract<7:0>(v4188)) & 0x3f))
   t31 = (v4204 ^ v4182)
   t32 = (v4211 * v4171)
   t33 = (v4218 ^ v4100)
   t34 = (v4229 ^ v4222)
   t35 = (v4238 & v3985)
   t36 = (v4288 + v4280)
   t37 = (v4280 + v2059)
   t38 = (v4089 ^ v4100)
   t39 = (v4346 + v4328)
   t40 = (v4231 | v4164)
   t41 = concat(0x0, ((v4368 == 1) ? 0x1 : 0x0))
   t42 = (v3998 ^ v4372)
   t43 = (v4374 * v4372)
   t44 = (v4385 >> 0x3c)
   t45 = (v4394 >> 0x20)
   t46 = (v4396 >> (zext<64>(extract<7:0>(v4387)) & 0x3f))
   t47 = (v4403 ^ v4381)
   t48 = (v4410 * v4372)
   t49 = (v4417 ^ v4100)
   t50 = concat(0x0, ((v4436 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v4442)
   t52 = (v4348 * v4450)
   t53 = (v4763 - v4724)
   t54 = (v4872 - v4864)
   t55 = (v4882 + v4874)
   t56 = (v4974 - v4985)
   t57 = (v5001 + v4993)
   t58 = (v5054 - v5026)
   t59 = (v5121 - v5026)
   t60 = (v5497 - v5026)
   t61 = (v5523 + v5515)
   t62 = (v5026 + v5535)
   t63 = (v5572 + v5564)
   t64 = (v5625 - v5607)
   t65 = (v5638 + v5666)
   t66 = (v5659 * v5668)
   t67 = zext<?>(v5705)
   t68 = zext<?>(v5708)
   t69 = zext<?>(v5716)
   t70 = zext<?>(v5727)
   t71 = zext<?>(v5732)
   t72 = zext<?>(v5740)
   t73 = zext<?>(v5749)
   t74 = zext<?>(v5752)
   t75 = zext<?>(v5761)
   t76 = (v5769 >> 0x15)
   t77 = (v5778 >> 0x14)
   t78 = zext<?>(v5787)
   t79 = concat(0x0, ((v5804 == 1) ? 0x1 : 0x0))
   t80 = concat(0x0, (((~(v5821) & ~(v5825)) == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v5829)
   t82 = zext<?>(v5839)
   t83 = zext<?>(v5848)
   t84 = zext<?>(v5860)
   t85 = zext<?>(v5865)
   t86 = zext<?>(v5874)
   t87 = (v5875 << 0x15)
   t88 = (v5762 | v5885)
   t89 = zext<?>(v5901)
   t90 = zext<?>(v5909)
   t91 = (v5917 >> 0x2a)
   t92 = (v5926 >> 0x29)
   t93 = zext<?>(v5935)
   t94 = concat(0x0, ((v5952 == 1) ? 0x1 : 0x0))
   t95 = concat(0x0, ((v5972 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v5976)
   t97 = zext<?>(v5979)
   t98 = zext<?>(v5987)
   t99 = concat(0x0, (((~(v6004) & ~(v6008)) == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v6019)
  t101 = zext<?>(v6022)
  t102 = concat(0x0, ((v6029 == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v6033)
  t104 = (v6042 & v5892)
  t105 = zext<?>(v6051)
  t106 = zext<?>(v6054)
  t107 = zext<?>(v6062)
  t108 = zext<?>(v6072)
  t109 = zext<?>(v6079)
  t110 = zext<?>(v6087)
  t111 = zext<?>(v6096)
  t112 = zext<?>(v6105)
  t113 = (v6097 << 0x2a)
  t114 = (v6044 | v6113)
  t115 = (v6127 >> 0x3f)
  t116 = (v5703 >> 0x3e)
  t117 = zext<?>(v6143)
  t118 = concat(extract<63:8>(v6144), (extract<7:0>(v6143) ^ 0xaa))
  t119 = concat(extract<63:8>(v6129), ((v6160 == 1) ? 0x1 : 0x0))
  t120 = concat(0x0, (((v5972 == 1) ? 0x1 : 0x0) & v5855))
  t121 = concat(0x0, (((v5952 == 1) ? 0x1 : 0x0) | (((v5972 == 1) ? 0x1 : 0x0) & v5855)))
  t122 = concat(0x1793, ((v6187 == 1) ? 0x1 : 0x0))
  t123 = concat(0x1793, (((v6187 == 1) ? 0x1 : 0x0) & (((v5952 == 1) ? 0x1 : 0x0) | (((v5972 == 1) ? 0x1 : 0x0) & v5855))))
  t124 = concat(0x1793, ((((v6187 == 1) ? 0x1 : 0x0) & (((v5952 == 1) ? 0x1 : 0x0) | (((v5972 == 1) ? 0x1 : 0x0) & v5855))) | ((v6160 == 1) ? 0x1 : 0x0)))
  t125 = concat(0x1793, (((((v6187 == 1) ? 0x1 : 0x0) & (((v5952 == 1) ? 0x1 : 0x0) | (((v5972 == 1) ? 0x1 : 0x0) & v5855))) | ((v6160 == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v6143) ^ 0xaa)))
  t126 = concat(extract<63:8>(v6080), (((~(v6214) & ~(v6218)) == 1) ? 0x1 : 0x0))
  t127 = concat(0x0, (((v6029 == 1) ? 0x1 : 0x0) & v5836))
  t128 = concat(0x0, ((((~(v6004) & ~(v6008)) == 1) ? 0x1 : 0x0) | (((v6029 == 1) ? 0x1 : 0x0) & v5836)))
  t129 = zext<?>(v6283)
  t130 = zext<?>(v6292)
  t131 = concat(0x7fff001fee, ((v6306 == 1) ? 0x1 : 0x0))
  t132 = concat(0x7fff001fee, (((v6306 == 1) ? 0x1 : 0x0) & ((((~(v6004) & ~(v6008)) == 1) ? 0x1 : 0x0) | (((v6029 == 1) ? 0x1 : 0x0) & v5836))))
  t133 = concat(0x7fff001fee, ((((v6306 == 1) ? 0x1 : 0x0) & ((((~(v6004) & ~(v6008)) == 1) ? 0x1 : 0x0) | (((v6029 == 1) ? 0x1 : 0x0) & v5836))) | (((~(v6214) & ~(v6218)) == 1) ? 0x1 : 0x0)))
  t134 = concat(0x7fff001fee, (((((v6306 == 1) ? 0x1 : 0x0) & ((((~(v6004) & ~(v6008)) == 1) ? 0x1 : 0x0) | (((v6029 == 1) ? 0x1 : 0x0) & v5836))) | (((~(v6214) & ~(v6218)) == 1) ? 0x1 : 0x0)) ^ (((((v6187 == 1) ? 0x1 : 0x0) & (((v5952 == 1) ? 0x1 : 0x0) | (((v5972 == 1) ? 0x1 : 0x0) & v5855))) | ((v6160 == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v6143) ^ 0xaa))))
  t135 = concat(0x7fff001fee, ~((((((v6306 == 1) ? 0x1 : 0x0) & ((((~(v6004) & ~(v6008)) == 1) ? 0x1 : 0x0) | (((v6029 == 1) ? 0x1 : 0x0) & v5836))) | (((~(v6214) & ~(v6218)) == 1) ? 0x1 : 0x0)) ^ (((((v6187 == 1) ? 0x1 : 0x0) & (((v5952 == 1) ? 0x1 : 0x0) | (((v5972 == 1) ? 0x1 : 0x0) & v5855))) | ((v6160 == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v6143) ^ 0xaa)))))
  t136 = zext<?>(v6334)
  t137 = (v6335 << 0x3f)
  t138 = ((extract<0:0>((v6120 >> 0x3f)) == 0) ? v6120 : (v6120 & (v6120 - 0x8000000000000000)))
  t139 = (v5666 - v6347)
  t140 = (v6357 - v6359)
  t141 = (v6345 + v6361)
  t142 = (v6369 + v6337)
  t143 = (v6389 * v5625)
  t144 = (v6395 + v6361)
  t145 = (v6391 + v6361)
  t146 = (v6349 + v5638)
  t147 = (v6347 + v6359)
  t148 = (v6517 + v6509)
  t149 = (v6224 - v6569)
  t150 = (v6584 + v6576)
  t151 = (v6596 + v6658)
  t152 = (v6681 - v6683)
  t153 = (v6697 * v6683)
  t154 = (v6764 - v6766)
  t155 = (v6790 - v6782)
  t156 = (v6800 + v6792)
  t157 = (v6816 - v6782)
  t158 = (v6849 * v4443)
  t159 = (v6855 + v6851)
  t160 = (v6877 + v6869)
  t161 = (v6899 + v6891)
  t162 = (v6923 + v6915)
  t163 = (v6945 + v6937)
  t164 = (v7061 + v7051)
  t165 = (v7105 >> 0x1e)
  t166 = (v7084 + v7051)
  t167 = (v7133 - v7107)
  t168 = (v7143 + v7107)
  t169 = (v7168 - v6782)
  t170 = (v7198 + v7196)
  t171 = (v6782 + v5535)
  t172 = (v7232 + v7224)
  t173 = (v7267 * v4443)
  t174 = (v7281 + v7273)
  t175 = (v7269 + v3844)
  t176 = (v7351 + v7343)
  t177 = (v7353 + v5586)
  t178 = extract<63:56>(v2048)
  t179 = extract<55:48>(v2048)
  t180 = extract<47:40>(v2048)
  t181 = extract<39:32>(v2048)
  t182 = extract<31:24>(v2048)
  t183 = extract<23:16>(v2048)
  t184 = extract<15:8>(v2048)
  t185 = extract<63:56>(v2050)
  t186 = extract<55:48>(v2050)
  t187 = extract<47:40>(v2050)
  t188 = extract<39:32>(v2050)
  t189 = extract<31:24>(v2050)
  t190 = extract<23:16>(v2050)
  t191 = extract<15:8>(v2050)
  t192 = extract<63:56>(v2054)
  t193 = extract<55:48>(v2054)
  t194 = extract<47:40>(v2054)
  t195 = extract<39:32>(v2054)
  t196 = extract<31:24>(v2054)
  t197 = extract<23:16>(v2054)
  t198 = extract<15:8>(v2054)
  t199 = extract<63:56>(v2058)
  t200 = extract<55:48>(v2058)
  t201 = extract<47:40>(v2058)
  t202 = extract<39:32>(v2058)
  t203 = extract<31:24>(v2058)
  t204 = extract<23:16>(v2058)
  t205 = extract<15:8>(v2058)
  t206 = extract<63:56>(v2056)
  t207 = extract<55:48>(v2056)
  t208 = extract<47:40>(v2056)
  t209 = extract<39:32>(v2056)
  t210 = extract<31:24>(v2056)
  t211 = extract<23:16>(v2056)
  t212 = extract<15:8>(v2056)
  t213 = extract<63:56>(v2051)
  t214 = extract<55:48>(v2051)
  t215 = extract<47:40>(v2051)
  t216 = extract<39:32>(v2051)
  t217 = extract<31:24>(v2051)
  t218 = extract<23:16>(v2051)
  t219 = extract<15:8>(v2051)
  t220 = extract<63:56>(v2053)
  t221 = extract<55:48>(v2053)
  t222 = extract<47:40>(v2053)
  t223 = extract<39:32>(v2053)
  t224 = extract<31:24>(v2053)
  t225 = extract<23:16>(v2053)
  t226 = extract<15:8>(v2053)
  t227 = extract<63:56>(v2055)
  t228 = extract<55:48>(v2055)
  t229 = extract<47:40>(v2055)
  t230 = extract<39:32>(v2055)
  t231 = extract<31:24>(v2055)
  t232 = extract<23:16>(v2055)
  t233 = extract<15:8>(v2055)
  t234 = extract<63:56>(v2057)
  t235 = extract<55:48>(v2057)
  t236 = extract<47:40>(v2057)
  t237 = extract<39:32>(v2057)
  t238 = extract<31:24>(v2057)
  t239 = extract<23:16>(v2057)
  t240 = extract<15:8>(v2057)
  t241 = extract<63:56>(v2403)
  t242 = extract<55:48>(v2403)
  t243 = extract<47:40>(v2403)
  t244 = extract<39:32>(v2403)
  t245 = extract<31:24>(v2403)
  t246 = extract<23:16>(v2403)
  t247 = extract<15:8>(v2403)
  t248 = extract<63:56>(v2059)
  t249 = extract<55:48>(v2059)
  t250 = extract<47:40>(v2059)
  t251 = extract<39:32>(v2059)
  t252 = extract<31:24>(v2059)
  t253 = extract<23:16>(v2059)
  t254 = extract<15:8>(v2059)
  t255 = extract<63:56>(v2049)
  t256 = extract<55:48>(v2049)
  t257 = extract<47:40>(v2049)
  t258 = extract<39:32>(v2049)
  t259 = extract<31:24>(v2049)
  t260 = extract<23:16>(v2049)
  t261 = extract<15:8>(v2049)
  t262 = extract<63:56>(v3977)
  t263 = extract<55:48>(v3977)
  t264 = extract<47:40>(v3977)
  t265 = extract<39:32>(v3977)
  t266 = extract<31:24>(v3977)
  t267 = extract<23:16>(v3977)
  t268 = extract<15:8>(v3977)
  t269 = extract<63:56>(v4240)
  t270 = extract<55:48>(v4240)
  t271 = extract<47:40>(v4240)
  t272 = extract<39:32>(v4240)
  t273 = extract<31:24>(v4240)
  t274 = extract<23:16>(v4240)
  t275 = extract<15:8>(v4240)
  t276 = extract<63:56>(v4290)
  t277 = extract<55:48>(v4290)
  t278 = extract<47:40>(v4290)
  t279 = extract<39:32>(v4290)
  t280 = extract<31:24>(v4290)
  t281 = extract<23:16>(v4290)
  t282 = extract<15:8>(v4290)
  t283 = extract<63:56>(v4309)
  t284 = extract<55:48>(v4309)
  t285 = extract<47:40>(v4309)
  t286 = extract<39:32>(v4309)
  t287 = extract<31:24>(v4309)
  t288 = extract<23:16>(v4309)
  t289 = extract<15:8>(v4309)
  t290 = extract<63:56>(v4328)
  t291 = extract<55:48>(v4328)
  t292 = extract<47:40>(v4328)
  t293 = extract<39:32>(v4328)
  t294 = extract<31:24>(v4328)
  t295 = extract<23:16>(v4328)
  t296 = extract<15:8>(v4328)
  t297 = (v4421 - v4428)
  t298 = (extract<31:0>(v4440) & extract<31:0>(v4370))
  t299 = extract<63:56>(v4443)
  t300 = extract<55:48>(v4443)
  t301 = extract<47:40>(v4443)
  t302 = extract<39:32>(v4443)
  t303 = extract<31:24>(v4442)
  t304 = extract<23:16>(v4442)
  t305 = extract<15:8>(v4442)
  t306 = extract<63:56>(v5586)
  t307 = extract<55:48>(v5586)
  t308 = extract<47:40>(v5586)
  t309 = extract<39:32>(v5586)
  t310 = extract<31:24>(v5586)
  t311 = extract<23:16>(v5586)
  t312 = extract<15:8>(v5586)
  t313 = extract<63:56>(v5625)
  t314 = extract<55:48>(v5625)
  t315 = extract<47:40>(v5625)
  t316 = extract<39:32>(v5625)
  t317 = extract<31:24>(v5625)
  t318 = extract<23:16>(v5625)
  t319 = extract<15:8>(v5625)
  t320 = extract<63:56>(v5638)
  t321 = extract<55:48>(v5638)
  t322 = extract<47:40>(v5638)
  t323 = extract<39:32>(v5638)
  t324 = extract<31:24>(v5638)
  t325 = extract<23:16>(v5638)
  t326 = extract<15:8>(v5638)
  t327 = extract<63:56>(v5670)
  t328 = extract<55:48>(v5670)
  t329 = extract<47:40>(v5670)
  t330 = extract<39:32>(v5670)
  t331 = extract<31:24>(v5670)
  t332 = extract<23:16>(v5670)
  t333 = extract<15:8>(v5670)
  t334 = extract<31:0>(v5703)
  t335 = (v5705 & 0xac042)
  t336 = (v5708 + v5708)
  t337 = extract<31:0>((v5703 + v5725))
  t338 = (v5727 & 0x1fffff)
  t339 = -(v5716)
  t340 = extract<31:0>((v5703 + v5741))
  t341 = (v5749 + 0x1ac042)
  t342 = (v5752 & 0x1fffff)
  t343 = (extract<31:0>(v5780) & 0x509af)
  t344 = (v5732 - 0x1ac042)
  t345 = (v5761 - v5732)
  t346 = extract<31:0>(v5827)
  t347 = (extract<31:0>(v5771) + extract<31:0>(v5810))
  t348 = extract<31:0>(v5810)
  t349 = extract<31:0>((v5840 + v5858))
  t350 = (v5860 - v5787)
  t351 = (v5865 - v5829)
  t352 = (v5860 & 0x1fffff)
  t353 = (v5874 & 0x1fffff)
  t354 = (extract<31:0>(v5928) & 0xf2689)
  t355 = (v5901 - 0x1284d7)
  t356 = (v5839 & 0x1fffff)
  t357 = extract<31:0>(v5974)
  t358 = (v5976 & v5848)
  t359 = (v5979 | extract<31:0>(v5958))
  t360 = (v5909 - v5901)
  t361 = (v5787 + v6019)
  t362 = (v5987 + extract<31:0>(v5919))
  t363 = extract<31:0>(v6031)
  t364 = (v6051 & v6019)
  t365 = (v6054 | extract<31:0>(v6010))
  t366 = extract<31:0>((v6034 + v6070))
  t367 = (v6072 & 0x1fffff)
  t368 = (v6072 - v5935)
  t369 = (v6087 - v6062)
  t370 = (0x1fffff & v6096)
  t371 = (extract<31:0>(v6136) ^ extract<31:0>(v6129))
  t372 = (v6079 - 0x179344)
  t373 = (v6033 & 0x1fffff)
  t374 = (v6105 - v6079)
  t375 = extract<63:56>(v6226)
  t376 = extract<55:48>(v6226)
  t377 = extract<47:40>(v6226)
  t378 = extract<39:32>(v6226)
  t379 = extract<31:24>(v6226)
  t380 = extract<23:16>(v6226)
  t381 = extract<15:8>(v6226)
  t382 = extract<63:56>(v6239)
  t383 = extract<55:48>(v6239)
  t384 = extract<47:40>(v6239)
  t385 = extract<39:32>(v6239)
  t386 = extract<31:24>(v6239)
  t387 = extract<23:16>(v6239)
  t388 = extract<15:8>(v6239)
  t389 = (v6062 + v5935)
  t390 = -(v6283)
  t391 = (v6292 & 0x1fffff)
  t392 = ~((((((v6306 == 1) ? 0x1 : 0x0) & ((((~(v6004) & ~(v6008)) == 1) ? 0x1 : 0x0) | (((v6029 == 1) ? 0x1 : 0x0) & v5836))) | (((~(v6214) & ~(v6218)) == 1) ? 0x1 : 0x0)) ^ (((((v6187 == 1) ? 0x1 : 0x0) & (((v5952 == 1) ? 0x1 : 0x0) | (((v5972 == 1) ? 0x1 : 0x0) & v5855))) | ((v6160 == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v6143) ^ 0xaa))))
  t393 = zext<?>(v6333)
  t394 = extract<63:56>(v6541)
  t395 = extract<55:48>(v6541)
  t396 = extract<47:40>(v6541)
  t397 = extract<39:32>(v6541)
  t398 = extract<31:24>(v6541)
  t399 = extract<23:16>(v6541)
  t400 = extract<15:8>(v6541)
  t401 = extract<63:56>(v6533)
  t402 = extract<55:48>(v6533)
  t403 = extract<47:40>(v6533)
  t404 = extract<39:32>(v6533)
  t405 = extract<31:24>(v6533)
  t406 = extract<23:16>(v6533)
  t407 = extract<15:8>(v6533)
  t408 = extract<63:56>(v6662)
  t409 = extract<55:48>(v6662)
  t410 = extract<47:40>(v6662)
  t411 = extract<39:32>(v6662)
  t412 = extract<31:24>(v6662)
  t413 = extract<23:16>(v6662)
  t414 = extract<15:8>(v6662)
  t415 = extract<63:56>(v6745)
  t416 = extract<55:48>(v6745)
  t417 = extract<47:40>(v6745)
  t418 = extract<39:32>(v6745)
  t419 = extract<31:24>(v6745)
  t420 = extract<23:16>(v6745)
  t421 = extract<15:8>(v6745)
  t422 = extract<63:56>(v7065)
  t423 = extract<55:48>(v7065)
  t424 = extract<47:40>(v7065)
  t425 = extract<39:32>(v7065)
  t426 = extract<31:24>(v7065)
  t427 = extract<23:16>(v7065)
  t428 = extract<15:8>(v7065)
  t429 = extract<63:56>(v7114)
  t430 = extract<55:48>(v7114)
  t431 = extract<47:40>(v7114)
  t432 = extract<39:32>(v7114)
  t433 = extract<31:24>(v7114)
  t434 = extract<23:16>(v7114)
  t435 = extract<15:8>(v7114)
  t436 = extract<63:56>(v7147)
  t437 = extract<55:48>(v7147)
  t438 = extract<47:40>(v7147)
  t439 = extract<39:32>(v7147)
  t440 = extract<31:24>(v7147)
  t441 = extract<23:16>(v7147)
  t442 = extract<15:8>(v7147)
  t443 = extract<63:56>(v7248)
  t444 = extract<55:48>(v7248)
  t445 = extract<47:40>(v7248)
  t446 = extract<39:32>(v7248)
  t447 = extract<31:24>(v7248)
  t448 = extract<23:16>(v7248)
  t449 = extract<15:8>(v7248)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14000eda4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a89a31: mov rbp, rsp
    rbp = v2770;

    // 0x142a89a3b: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x142a89a43: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x142a89a4f: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x142a89a8e: mov rcx, rdi
    rcx = v2792;

    // 0x142a89ab0: mov r9, rdx
    r9 = v2887;

    // 0x142a89ab3: xor r9, rax
    r9 = v2889;

    // 0x142a89aba: mov rcx, r9
    rcx = v2900;

    // 0x142a89ac1: mov r13, r9
    r13 = v2900;

    // 0x142a89ad5: mov r11, rdx
    r11 = v2887;

    // 0x142a89ad8: xor r11, r10
    r11 = v2929;

    // 0x142a89adf: mov rcx, r11
    rcx = v2940;

    // 0x142a89ae6: mov r14, r11
    r14 = v2940;

    // 0x142a89b1c: mov r10, rdx
    r10 = v2887;

    // 0x142a89b1f: xor r10, rax
    r10 = v3007;

    // 0x142a89b26: mov rcx, r10
    rcx = v3029;

    // 0x142a89b2d: mov r11, r10
    r11 = v3029;

    // 0x142a89b67: xor rdx, r9
    rdx = v3120;

    // 0x142a89b6e: mov rcx, rdx
    rcx = v3129;

    // 0x142a89b75: mov r11, rdx
    r11 = v3129;

    // 0x142a89ba8: mov rcx, rsi
    rcx = v3065;

    // 0x142a89bbb: add rax, r8
    rax = v3224;

    // 0x142a89bef: mov r9, r8
    r9 = v3291;

    // 0x142a89c13: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2794;

    // 0x142a89c27: add rcx, r8
    rcx = v3359;

    // 0x142a89c2a: sub rcx, rax
    rcx = v3367;

    // 0x142a89c41: add rbx, rax
    rbx = v3393;

    // 0x142a89c44: add rbx, rsi
    rbx = v3405;

    // 0x142a89c57: mov rdi, rdx
    rdi = v3333;

    // 0x142a89c5a: mov r12, rdx
    r12 = v3333;

    // 0x142a89c60: mov r13, rdx
    r13 = v3333;

    // 0x142a89c71: mov r11, r9
    r11 = v3472;

    // 0x142a89c7f: add r11, rbx
    r11 = v3485;

    // 0x142a89c89: mov r8, r14
    r8 = v3497;

    // 0x142a89c90: add r8, r11
    r8 = v3489;

    // 0x142a89cad: mov rcx, r8
    rcx = v3510;

    // 0x142a89cb3: mov rsi, r8
    rsi = v3510;

    // 0x142a89cb6: add r8, rax
    r8 = v3534;

    // 0x142a89cb9: add rcx, rcx
    rcx = v3538;

    // 0x142a89cbc: mov r10, r8
    r10 = v3547;

    // 0x142a89cbf: sub r8, rcx
    r8 = v3547;

    // 0x142a89d0b: mov rdi, rdx
    rdi = v3527;

    // 0x142a89d69: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2673;

    // 0x142a89d6d: mov rax, qword ptr [rbx + 0xc0]
    rax = v2390;

    // 0x142a89d98: mov r14, qword ptr [rbp - 0x10]
    r14 = v2835;

    // 0x142a89da0: sub rdx, rcx
    rdx = v3893;

    // 0x142a89db0: mov r12, qword ptr [rbp - 8]
    r12 = v3291;

    // 0x142a89db8: add rsi, rdi
    rsi = v3816;

    // 0x142a89dbb: add rsi, rcx
    rsi = v3931;

    // 0x142a89dd2: add rax, qword ptr [rbx + 0x100]
    rax = t1;

    // 0x142a89de3: add rcx, rax
    rcx = t2;

    // 0x142a89de6: mov r10, rcx
    r10 = v3977;

    // 0x142a89df0: mov rdx, qword ptr [rbx + 0x50]
    rdx = v2054;

    // 0x142a89dfe: mov rsi, rdx
    rsi = v3998;

    // 0x142a89e01: xor rsi, rax
    rsi = t3;

    // 0x142a89e04: imul rsi, rax
    rsi = t4;

    // 0x142a89e08: mov rcx, rsi
    rcx = v4011;

    // 0x142a89e0b: shr rcx, 0x3c
    rcx = t5;

    // 0x142a89e0f: mov rdi, rsi
    rdi = v4011;

    // 0x142a89e12: shr rdi, 0x20
    rdi = t6;

    // 0x142a89e16: shr rdi, cl
    rdi = t7;

    // 0x142a89e19: xor rdi, rsi
    rdi = t8;

    // 0x142a89e1c: mov r11, rdi
    r11 = v4040;

    // 0x142a89e29: mov r8, rdx
    r8 = v3998;

    // 0x142a89e2c: xor r8, rdi
    r8 = t9;

    // 0x142a89e2f: imul r8, rdi
    r8 = t10;

    // 0x142a89e33: mov rcx, r8
    rcx = v4060;

    // 0x142a89e36: shr rcx, 0x3c
    rcx = t11;

    // 0x142a89e3a: mov rsi, r8
    rsi = v4060;

    // 0x142a89e3d: shr rsi, 0x20
    rsi = t12;

    // 0x142a89e41: shr rsi, cl
    rsi = t13;

    // 0x142a89e44: imul r11, rax
    r11 = t14;

    // 0x142a89e48: xor rsi, r8
    rsi = t15;

    // 0x142a89e4b: imul rsi, rdi
    rsi = t16;

    // 0x142a89e59: mov rdi, rdx
    rdi = v3998;

    // 0x142a89e5c: xor rdi, rax
    rdi = t17;

    // 0x142a89e5f: imul rdi, rax
    rdi = t18;

    // 0x142a89e63: mov rcx, rdi
    rcx = v4115;

    // 0x142a89e66: shr rcx, 0x3c
    rcx = t19;

    // 0x142a89e6a: mov r8, rdi
    r8 = v4115;

    // 0x142a89e6d: shr r8, 0x20
    r8 = t20;

    // 0x142a89e71: shr r8, cl
    r8 = t21;

    // 0x142a89e74: xor r8, rdi
    r8 = t22;

    // 0x142a89e77: imul r8, rax
    r8 = t23;

    // 0x142a89e7b: xor r8, rsi
    r8 = t24;

    // 0x142a89e88: xor rax, r8
    rax = t25;

    // 0x142a89e95: mov r8, rdx
    r8 = v3998;

    // 0x142a89e98: xor r8, rdi
    r8 = t26;

    // 0x142a89e9b: imul r8, rdi
    r8 = t27;

    // 0x142a89e9f: mov rcx, r8
    rcx = v4182;

    // 0x142a89ea2: shr rcx, 0x3c
    rcx = t28;

    // 0x142a89ea6: mov r9, r8
    r9 = v4182;

    // 0x142a89ea9: shr r9, 0x20
    r9 = t29;

    // 0x142a89ead: shr r9, cl
    r9 = t30;

    // 0x142a89eb0: xor r9, r8
    r9 = t31;

    // 0x142a89eb3: imul r9, rdi
    r9 = t32;

    // 0x142a89eb7: xor r9, rsi
    r9 = t33;

    // 0x142a89ec4: xor rcx, r9
    rcx = t34;

    // 0x142a89ec7: mov rdi, qword ptr [rbx + 0x120]
    rdi = v2057;

    // 0x142a89ece: and rdi, r10
    rdi = t35;

    // 0x142a89ef9: mov r8, qword ptr [rbx + 0xf8]
    r8 = v2053;

    // 0x142a89f00: add r8, rdi
    r8 = t36;

    // 0x142a89f0a: add rdi, qword ptr [rbx + 0x158]
    rdi = t37;

    // 0x142a89f18: xor r11, rsi
    r11 = t38;

    // 0x142a89f2c: add r8, r11
    r8 = t39;

    // 0x142a89f32: or rcx, rax
    rcx = t40;

    // 0x142a89f35: sete r9b
    r9 = t41;

    // 0x142a89f43: xor rdx, rax
    rdx = t42;

    // 0x142a89f46: imul rdx, rax
    rdx = t43;

    // 0x142a89f4a: mov rcx, rdx
    rcx = v4381;

    // 0x142a89f4d: shr rcx, 0x3c
    rcx = t44;

    // 0x142a89f51: mov rdi, rdx
    rdi = v4381;

    // 0x142a89f54: shr rdi, 0x20
    rdi = t45;

    // 0x142a89f58: shr rdi, cl
    rdi = t46;

    // 0x142a89f5b: xor rdi, rdx
    rdi = t47;

    // 0x142a89f5e: imul rdi, rax
    rdi = t48;

    // 0x142a89f62: xor rdi, rsi
    rdi = t49;

    // 0x142a89f77: sete al
    rax = t50;

    // 0x142a89f7a: and eax, r9d
    rax = t51;

    // 0x142a89f7d: mov r10, rax
    r10 = v4443;

    // 0x142a89f92: mov rdx, rbx
    rdx = v4463;

    // 0x142a89f9c: mov rcx, rdx
    rcx = v4476;

    // 0x142a89fa3: mov rax, rdx
    rax = v4476;

    // 0x142a89fba: mov r9, rbx
    r9 = v4463;

    // 0x142a89fc4: mov rcx, r9
    rcx = v4523;

    // 0x142a89fcb: mov rdx, r9
    rdx = v4523;

    // 0x142a89fed: mov rdi, rbx
    rdi = v4463;

    // 0x142a89ff7: mov rcx, rdi
    rcx = v4585;

    // 0x142a89ffe: mov r9, rdi
    r9 = v4585;

    // 0x142a8a039: mov rdi, rbx
    rdi = v4463;

    // 0x142a8a043: mov rcx, rdi
    rcx = v4668;

    // 0x142a8a04a: mov r9, rdi
    r9 = v4668;

    // 0x142a8a06b: imul r8, r10
    r8 = t52;

    // 0x142a8a07d: mov r10, r14
    r10 = v3901;

    // 0x142a8a091: sub rsi, r8
    rsi = t53;

    // 0x142a8a0a1: mov r9, rdi
    r9 = v4791;

    // 0x142a8a0ae: mov rdi, rbx
    rdi = v4463;

    // 0x142a8a0b8: mov rcx, rdi
    rcx = v4806;

    // 0x142a8a0bf: mov r11, rdi
    r11 = v4806;

    // 0x142a8a0da: add rsi, r8
    rsi = v4724;

    // 0x142a8a0dd: mov rax, r11
    rax = v4846;

    // 0x142a8a0e0: sub rax, rsi
    rax = t54;

    // 0x142a8a0ed: add rdx, rax
    rdx = t55;

    // 0x142a8a0fa: mov r8, qword ptr [rbp - 0x20]
    r8 = v2887;

    // 0x142a8a0fe: xor r8, rax
    r8 = v4892;

    // 0x142a8a105: mov rcx, r8
    rcx = v4903;

    // 0x142a8a10c: mov rdi, r8
    rdi = v4903;

    // 0x142a8a10f: mov r11, r8
    r11 = v4903;

    // 0x142a8a119: mov r8, r14
    r8 = v3901;

    // 0x142a8a123: mov r13, qword ptr [rbp - 0x48]
    r13 = v3190;

    // 0x142a8a139: add rdx, rsi
    rdx = v4864;

    // 0x142a8a13c: sub rdi, rdx
    rdi = t56;

    // 0x142a8a149: add rax, rdi
    rax = t57;

    // 0x142a8a154: add rax, rdx
    rax = v4985;

    // 0x142a8a16b: sub r14, rax
    r14 = t58;

    // 0x142a8a178: mov r8, rbx
    r8 = v4463;

    // 0x142a8a182: mov rcx, r8
    rcx = v5075;

    // 0x142a8a189: mov r9, r8
    r9 = v5075;

    // 0x142a8a1ab: sub rdi, rax
    rdi = t59;

    // 0x142a8a1ae: sub rdi, r14
    rdi = v5123;

    // 0x142a8a1c2: mov r10, rbx
    r10 = v4463;

    // 0x142a8a1c5: mov rdx, rbx
    rdx = v4463;

    // 0x142a8a1cf: mov rcx, r10
    rcx = v5163;

    // 0x142a8a1d6: mov rsi, r10
    rsi = v5163;

    // 0x142a8a201: mov r11, rbx
    r11 = v4463;

    // 0x142a8a20b: mov rcx, r11
    rcx = v5230;

    // 0x142a8a212: mov r9, r11
    r9 = v5230;

    // 0x142a8a230: mov r11, rbx
    r11 = v4463;

    // 0x142a8a241: mov rcx, r11
    rcx = v5299;

    // 0x142a8a248: mov rbx, r11
    rbx = v5299;

    // 0x142a8a24f: shr rbx, cl
    rbx = v5314;

    // 0x142a8a279: mov r9, r12
    r9 = v3925;

    // 0x142a8a29f: mov r11, rcx
    r11 = v5410;

    // 0x142a8a2b7: mov rcx, rdx
    rcx = v5439;

    // 0x142a8a2be: mov r10, rdx
    r10 = v5439;

    // 0x142a8a2d9: mov rcx, r10
    rcx = v5479;

    // 0x142a8a2dc: sub rcx, rax
    rcx = t60;

    // 0x142a8a2df: sub rcx, r14
    rcx = v5499;

    // 0x142a8a2e2: sub rcx, rdi
    rcx = v5507;

    // 0x142a8a2ef: add rsi, rcx
    rsi = t61;

    // 0x142a8a2f2: mov r8, qword ptr [rbp - 0x18]
    r8 = v2673;

    // 0x142a8a2f6: mov rcx, qword ptr [r8]
    rcx = v2710;

    // 0x142a8a300: add rax, rcx
    rax = t62;

    // 0x142a8a303: add rax, r14
    rax = v5548;

    // 0x142a8a306: add rax, rdi
    rax = v5556;

    // 0x142a8a313: add rcx, rax
    rcx = t63;

    // 0x142a8a31a: add rcx, rsi
    rcx = v5574;

    // 0x142a8a335: mov rdx, qword ptr [r8 + 8]
    rdx = v2048;

    // 0x142a8a340: sub rdx, rax
    rdx = t64;

    // 0x142a8a34a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4745;

    // 0x142a8a34e: or rsi, qword ptr [rbp - 0x40]
    rsi = v4443;

    // 0x142a8a35c: lea rax, [rdx + r12]
    rax = t65;

    // 0x142a8a360: imul rsi, rax
    rsi = t66;

    // 0x142a8a368: or r13, qword ptr [rbp - 0x20]
    r13 = v4936;

    // 0x142a8a373: mov rbx, qword ptr [r8 + 0x88]
    rbx = v2058;

    // 0x142a8a37a: mov eax, ebx
    rax = t67;

    // 0x142a8a37c: and eax, 0xac042
    rax = t68;

    // 0x142a8a381: add eax, eax
    rax = t69;

    // 0x142a8a388: lea esi, [rbx + rdx]
    rsi = t70;

    // 0x142a8a390: and esi, ecx
    rsi = t71;

    // 0x142a8a392: neg eax
    rax = t72;

    // 0x142a8a394: lea r10d, [rbx + rax]
    r10 = t73;

    // 0x142a8a398: add r10d, 0x1ac042
    r10 = t74;

    // 0x142a8a39f: and r10d, ecx
    r10 = t75;

    // 0x142a8a3a2: mov rcx, rbx
    rcx = v5703;

    // 0x142a8a3a5: shr rcx, 0x15
    rcx = t76;

    // 0x142a8a3a9: mov rax, rbx
    rax = v5703;

    // 0x142a8a3ac: shr rax, 0x14
    rax = t77;

    // 0x142a8a3b0: and eax, 0x509af
    rax = t78;

    // 0x142a8a3b9: setb dil
    rdi = t79;

    // 0x142a8a3c2: seta dl
    rdx = t80;

    // 0x142a8a3c5: mov r8d, edx
    r8 = t81;

    // 0x142a8a3cb: add ecx, edi
    rcx = t82;

    // 0x142a8a3cd: mov r14d, edi
    r14 = t83;

    // 0x142a8a3d8: lea edi, [rcx + rsi]
    rdi = t84;

    // 0x142a8a3db: mov edx, edi
    rdx = t84;

    // 0x142a8a3dd: sub edi, eax
    rdi = t85;

    // 0x142a8a3df: sub edi, r8d
    rdi = t86;

    // 0x142a8a3e2: mov r8d, edi
    r8 = t86;

    // 0x142a8a3e5: shl rdi, 0x15
    rdi = t87;

    // 0x142a8a3e9: or r10, rdi
    r10 = t88;

    // 0x142a8a3f1: and edx, edi
    rdx = t89;

    // 0x142a8a3f3: and r8d, edi
    r8 = t90;

    // 0x142a8a3f6: mov rdi, rbx
    rdi = v5703;

    // 0x142a8a3f9: shr rdi, 0x2a
    rdi = t91;

    // 0x142a8a3fd: mov r13, rbx
    r13 = v5703;

    // 0x142a8a400: shr r13, 0x29
    r13 = t92;

    // 0x142a8a404: and r13d, 0xf2689
    r13 = t93;

    // 0x142a8a410: setb r11b
    r11 = t94;

    // 0x142a8a41d: sete r9b
    r9 = t95;

    // 0x142a8a421: mov esi, r9d
    rsi = t96;

    // 0x142a8a424: and esi, r14d
    rsi = t97;

    // 0x142a8a427: or esi, r11d
    rsi = t98;

    // 0x142a8a430: seta r15b
    r15 = t99;

    // 0x142a8a437: mov ecx, dword ptr [rbp - 8]
    rcx = t100;

    // 0x142a8a43a: add eax, ecx
    rax = t101;

    // 0x142a8a43c: sete r14b
    r14 = t102;

    // 0x142a8a440: add esi, edi
    rsi = t103;

    // 0x142a8a44c: and rdx, r10
    rdx = t104;

    // 0x142a8a44f: mov r10d, r14d
    r10 = t105;

    // 0x142a8a452: and r10d, ecx
    r10 = t106;

    // 0x142a8a455: or r10d, r15d
    r10 = t107;

    // 0x142a8a45e: lea eax, [rsi + r8]
    rax = t108;

    // 0x142a8a462: mov edi, eax
    rdi = t108;

    // 0x142a8a469: and edi, ecx
    rdi = t109;

    // 0x142a8a46b: sub eax, r13d
    rax = t110;

    // 0x142a8a46e: sub eax, r10d
    rax = t111;

    // 0x142a8a471: and ecx, eax
    rcx = t112;

    // 0x142a8a473: shl rax, 0x2a
    rax = t113;

    // 0x142a8a477: or rdx, rax
    rdx = t114;

    // 0x142a8a47a: mov rax, rbx
    rax = v5703;

    // 0x142a8a47d: shr rax, 0x3f
    rax = t115;

    // 0x142a8a481: shr rbx, 0x3e
    rbx = t116;

    // 0x142a8a485: xor ebx, eax
    rbx = t117;

    // 0x142a8a487: xor bl, byte ptr [rbp - 0x30]
    rbx = t118;

    // 0x142a8a48d: setb al
    rax = t119;

    // 0x142a8a490: and r9b, byte ptr [rbp - 0x38]
    r9 = t120;

    // 0x142a8a494: or r11b, r9b
    r11 = t121;

    // 0x142a8a49d: sete r8b
    r8 = t122;

    // 0x142a8a4a1: and r8b, r11b
    r8 = t123;

    // 0x142a8a4a4: or r8b, al
    r8 = t124;

    // 0x142a8a4a7: xor r8b, bl
    r8 = t125;

    // 0x142a8a4ac: seta dil
    rdi = t126;

    // 0x142a8a4b0: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2673;

    // 0x142a8a4b4: mov rax, qword ptr [rsi + 0x30]
    rax = v2050;

    // 0x142a8a4b8: mov rcx, qword ptr [rsi + 0xe8]
    rcx = v2051;

    // 0x142a8a4c3: mov r9, qword ptr [rsi + 0x170]
    r9 = v2049;

    // 0x142a8a4d8: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3413;

    // 0x142a8a4df: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3939;

    // 0x142a8a4ea: and r14b, byte ptr [rbp - 8]
    r14 = t127;

    // 0x142a8a4ee: or r15b, r14b
    r15 = t128;

    // 0x142a8a4f1: add r10d, r13d
    r10 = t129;

    // 0x142a8a4f4: neg r10d
    r10 = t130;

    // 0x142a8a4fe: sete sil
    rsi = t131;

    // 0x142a8a502: and sil, r15b
    rsi = t132;

    // 0x142a8a505: or sil, dil
    rsi = t133;

    // 0x142a8a508: xor sil, r8b
    rsi = t134;

    // 0x142a8a50b: not sil
    rsi = t135;

    // 0x142a8a50e: movzx esi, sil
    rsi = t136;

    // 0x142a8a512: shl rsi, 0x3f
    rsi = t137;

    // 0x142a8a516: btr rdx, 0x3f
    rdx = t138;

    // 0x142a8a51b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5670;

    // 0x142a8a51f: sub r12, rcx
    r12 = t139;

    // 0x142a8a522: mov rdi, r12
    rdi = v6349;

    // 0x142a8a525: mov r9, qword ptr [rbp - 0x90]
    r9 = v5607;

    // 0x142a8a52c: sub rdi, r9
    rdi = t140;

    // 0x142a8a52f: add rdx, rdi
    rdx = t141;

    // 0x142a8a532: add rdx, rsi
    rdx = t142;

    // 0x142a8a547: imul rsi, qword ptr [rbp - 0x98]
    rsi = t143;

    // 0x142a8a54f: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4463;

    // 0x142a8a556: add r8, rdi
    r8 = t144;

    // 0x142a8a559: add rsi, rdi
    rsi = t145;

    // 0x142a8a55c: add r12, qword ptr [rbp - 0xa0]
    r12 = t146;

    // 0x142a8a563: add rcx, r9
    rcx = t147;

    // 0x142a8a566: mov rdi, r8
    rdi = v6397;

    // 0x142a8a569: sub rdi, rdx
    rdi = v6429;

    // 0x142a8a56c: sub rsi, rdx
    rsi = v6405;

    // 0x142a8a56f: sub r12, rdx
    r12 = v6413;

    // 0x142a8a572: add rcx, rdx
    rcx = v6421;

    // 0x142a8a575: mov r15, qword ptr [rbp - 0xb8]
    r15 = v5104;

    // 0x142a8a580: sub rsi, rdi
    rsi = v6439;

    // 0x142a8a583: sub r12, rdi
    r12 = v6447;

    // 0x142a8a586: add rcx, rdi
    rcx = v6455;

    // 0x142a8a589: mov rdx, rcx
    rdx = v6485;

    // 0x142a8a58c: mov r10, qword ptr [rbp - 0xb0]
    r10 = v5382;

    // 0x142a8a597: sub r12, rsi
    r12 = v6477;

    // 0x142a8a59a: add rdx, rsi
    rdx = v6493;

    // 0x142a8a5a7: add rcx, rdx
    rcx = t148;

    // 0x142a8a5aa: mov r9, qword ptr [rbp - 0x10]
    r9 = v5410;

    // 0x142a8a5b2: add rcx, r12
    rcx = v6519;

    // 0x142a8a5b5: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5586;

    // 0x142a8a5b9: mov r11, qword ptr [rbp - 0x18]
    r11 = v2673;

    // 0x142a8a5d2: sub rax, rcx
    rax = t149;

    // 0x142a8a5df: add rsi, rax
    rsi = t150;

    // 0x142a8a5f6: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3261;

    // 0x142a8a5fa: or rcx, r9
    rcx = v6613;

    // 0x142a8a601: or rax, r10
    rax = v6495;

    // 0x142a8a604: or rax, rcx
    rax = v6615;

    // 0x142a8a60b: imul rsi, rax
    rsi = v6586;

    // 0x142a8a60f: add rdi, rsi
    rdi = t151;

    // 0x142a8a616: mov rax, qword ptr [rbp - 0xe0]
    rax = v4240;

    // 0x142a8a61d: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6226;

    // 0x142a8a621: sub rax, rdx
    rax = t152;

    // 0x142a8a632: imul rcx, rdx
    rcx = t153;

    // 0x142a8a636: sub rcx, rax
    rcx = v6699;

    // 0x142a8a63d: mov rsi, r10
    rsi = v6495;

    // 0x142a8a640: add rcx, rax
    rcx = v6693;

    // 0x142a8a643: add rdx, rcx
    rdx = v6683;

    // 0x142a8a64d: add rcx, rdx
    rcx = v6725;

    // 0x142a8a661: mov rax, qword ptr [rbp - 0xe8]
    rax = v4328;

    // 0x142a8a668: sub rdx, rax
    rdx = t154;

    // 0x142a8a66b: mov r13, qword ptr [rbp - 0x60]
    r13 = v4745;

    // 0x142a8a673: add rdx, rax
    rdx = v6766;

    // 0x142a8a676: mov rax, qword ptr [rbp - 0xd0]
    rax = v4846;

    // 0x142a8a67d: sub rax, rdx
    rax = t155;

    // 0x142a8a68a: add rbx, rax
    rbx = t156;

    // 0x142a8a68d: mov r12, qword ptr [rbp - 0x20]
    r12 = v4936;

    // 0x142a8a69f: sub rax, rdx
    rax = t157;

    // 0x142a8a6a2: sub rax, rbx
    rax = v6818;

    // 0x142a8a6b7: imul r9, qword ptr [rbp - 0x40]
    r9 = t158;

    // 0x142a8a6c6: add r8, r9
    r8 = t159;

    // 0x142a8a6cd: sub r9, r8
    r9 = v6851;

    // 0x142a8a6da: add r10, r9
    r10 = t160;

    // 0x142a8a6e1: sub r9, r10
    r9 = v6869;

    // 0x142a8a6ee: add r11, r9
    r11 = t161;

    // 0x142a8a6f1: mov rax, qword ptr [rbp - 0x48]
    rax = v4956;

    // 0x142a8a6f9: sub r9, r11
    r9 = v6891;

    // 0x142a8a706: add r14, r9
    r14 = t162;

    // 0x142a8a70d: sub r9, r14
    r9 = v6915;

    // 0x142a8a71a: add rdi, r9
    rdi = t163;

    // 0x142a8a721: or rsi, r13
    rsi = v6776;

    // 0x142a8a724: or rsi, r15
    rsi = v6463;

    // 0x142a8a727: or rsi, qword ptr [rbp - 0x10]
    rsi = v5410;

    // 0x142a8a72b: or rsi, r12
    rsi = v6810;

    // 0x142a8a72e: or rsi, rax
    rsi = v6909;

    // 0x142a8a731: mov r12, qword ptr [rbp - 0x68]
    r12 = v2794;

    // 0x142a8a735: mov rax, qword ptr [rbp - 0x118]
    rax = v3816;

    // 0x142a8a743: add r12, rax
    r12 = v6996;

    // 0x142a8a746: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2673;

    // 0x142a8a751: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3337;

    // 0x142a8a771: mov rax, qword ptr [rbp - 0xf8]
    rax = v4290;

    // 0x142a8a778: imul rax, r12
    rax = v7059;

    // 0x142a8a77c: add rax, r13
    rax = t164;

    // 0x142a8a786: imul r12, qword ptr [rbp - 0x108]
    r12 = v4309;

    // 0x142a8a78e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2807;

    // 0x142a8a798: mov rax, qword ptr [rbp - 0x110]
    rax = v3977;

    // 0x142a8a79f: shr rax, cl
    rax = t165;

    // 0x142a8a7a2: add r12, r13
    r12 = t166;

    // 0x142a8a7ac: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6239;

    // 0x142a8a7b0: sub rcx, rax
    rcx = t167;

    // 0x142a8a7b3: imul rcx, qword ptr [rbp - 0x30]
    rcx = v7135;

    // 0x142a8a7b8: add rcx, rax
    rcx = t168;

    // 0x142a8a7c2: mov r12, rsi
    r12 = v7018;

    // 0x142a8a7c5: mov rax, qword ptr [rbp - 0xc8]
    rax = v5479;

    // 0x142a8a7cc: sub rax, rdx
    rax = t169;

    // 0x142a8a7cf: sub rax, rbx
    rax = v7170;

    // 0x142a8a7d2: mov rsi, qword ptr [rbp - 8]
    rsi = v6834;

    // 0x142a8a7d6: sub rax, rsi
    rax = v7178;

    // 0x142a8a7d9: mov rcx, rax
    rcx = v7188;

    // 0x142a8a7e6: add rax, rcx
    rax = t170;

    // 0x142a8a7e9: add rdx, qword ptr [rbp - 0xc0]
    rdx = t171;

    // 0x142a8a7f0: add rdx, rbx
    rdx = v7208;

    // 0x142a8a7f3: add rdx, rsi
    rdx = v7216;

    // 0x142a8a800: add rcx, rdx
    rcx = t172;

    // 0x142a8a803: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5410;

    // 0x142a8a80b: add rcx, rax
    rcx = v7234;

    // 0x142a8a820: imul rax, qword ptr [rbp - 0x40]
    rax = t173;

    // 0x142a8a825: sub r9, rdi
    r9 = v6937;

    // 0x142a8a832: add rcx, r9
    rcx = t174;

    // 0x142a8a839: add rax, qword ptr [rbp - 0x120]
    rax = t175;

    // 0x142a8a840: add rax, r8
    rax = v7295;

    // 0x142a8a843: add rax, r10
    rax = v7303;

    // 0x142a8a846: add rax, r11
    rax = v7311;

    // 0x142a8a849: add rax, r14
    rax = v7319;

    // 0x142a8a84c: add rax, rdi
    rax = v7327;

    // 0x142a8a84f: add rax, rcx
    rax = v7335;

    // 0x142a8a85c: add rcx, rax
    rcx = t176;

    // 0x142a8a85f: add rcx, qword ptr [rbp - 0x28]
    rcx = t177;

    // 0x142a8a86a: pop rbp
    rbp = v2057;

    // 0x1404544f8: mov rsp, r12
    rsp = v7166;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6533;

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
    r9 = v6745;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7010;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7065;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7114;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7147;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140454508: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t178;
    *(uint8_t*)0x7fff001fee4e = t179;
    *(uint8_t*)0x7fff001fee4d = t180;
    *(uint8_t*)0x7fff001fee4c = t181;
    *(uint8_t*)0x7fff001fee4b = t182;
    *(uint8_t*)0x7fff001fee4a = t183;
    *(uint8_t*)0x7fff001fee49 = t184;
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
    *(uint8_t*)0x7fff001fee77 = t185;
    *(uint8_t*)0x7fff001fee76 = t186;
    *(uint8_t*)0x7fff001fee75 = t187;
    *(uint8_t*)0x7fff001fee74 = t188;
    *(uint8_t*)0x7fff001fee73 = t189;
    *(uint8_t*)0x7fff001fee72 = t190;
    *(uint8_t*)0x7fff001fee71 = t191;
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
    *(uint8_t*)0x7fff001fee97 = t192;
    *(uint8_t*)0x7fff001fee96 = t193;
    *(uint8_t*)0x7fff001fee95 = t194;
    *(uint8_t*)0x7fff001fee94 = t195;
    *(uint8_t*)0x7fff001fee93 = t196;
    *(uint8_t*)0x7fff001fee92 = t197;
    *(uint8_t*)0x7fff001fee91 = t198;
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
    *(uint8_t*)0x7fff001feecf = t199;
    *(uint8_t*)0x7fff001feece = t200;
    *(uint8_t*)0x7fff001feecd = t201;
    *(uint8_t*)0x7fff001feecc = t202;
    *(uint8_t*)0x7fff001feecb = t203;
    *(uint8_t*)0x7fff001feeca = t204;
    *(uint8_t*)0x7fff001feec9 = t205;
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
    *(uint8_t*)0x7fff001fee27 = t206;
    *(uint8_t*)0x7fff001fee26 = t207;
    *(uint8_t*)0x7fff001fee25 = t208;
    *(uint8_t*)0x7fff001fee24 = t209;
    *(uint8_t*)0x7fff001fee23 = t210;
    *(uint8_t*)0x7fff001fee22 = t211;
    *(uint8_t*)0x7fff001fee21 = t212;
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
    *(uint8_t*)0x7fff001fef2f = t213;
    *(uint8_t*)0x7fff001fef2e = t214;
    *(uint8_t*)0x7fff001fef2d = t215;
    *(uint8_t*)0x7fff001fef2c = t216;
    *(uint8_t*)0x7fff001fef2b = t217;
    *(uint8_t*)0x7fff001fef2a = t218;
    *(uint8_t*)0x7fff001fef29 = t219;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t220;
    *(uint8_t*)0x7fff001fef3e = t221;
    *(uint8_t*)0x7fff001fef3d = t222;
    *(uint8_t*)0x7fff001fef3c = t223;
    *(uint8_t*)0x7fff001fef3b = t224;
    *(uint8_t*)0x7fff001fef3a = t225;
    *(uint8_t*)0x7fff001fef39 = t226;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t227;
    *(uint8_t*)0x7fff001fef46 = t228;
    *(uint8_t*)0x7fff001fef45 = t229;
    *(uint8_t*)0x7fff001fef44 = t230;
    *(uint8_t*)0x7fff001fef43 = t231;
    *(uint8_t*)0x7fff001fef42 = t232;
    *(uint8_t*)0x7fff001fef41 = t233;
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
    *(uint8_t*)0x7fff001fef67 = t234;
    *(uint8_t*)0x7fff001fef66 = t235;
    *(uint8_t*)0x7fff001fef65 = t236;
    *(uint8_t*)0x7fff001fef64 = t237;
    *(uint8_t*)0x7fff001fef63 = t238;
    *(uint8_t*)0x7fff001fef62 = t239;
    *(uint8_t*)0x7fff001fef61 = t240;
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
    *(uint8_t*)0x7fff001fef97 = t241;
    *(uint8_t*)0x7fff001fef96 = t242;
    *(uint8_t*)0x7fff001fef95 = t243;
    *(uint8_t*)0x7fff001fef94 = t244;
    *(uint8_t*)0x7fff001fef93 = t245;
    *(uint8_t*)0x7fff001fef92 = t246;
    *(uint8_t*)0x7fff001fef91 = t247;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t248;
    *(uint8_t*)0x7fff001fef9e = t249;
    *(uint8_t*)0x7fff001fef9d = t250;
    *(uint8_t*)0x7fff001fef9c = t251;
    *(uint8_t*)0x7fff001fef9b = t252;
    *(uint8_t*)0x7fff001fef9a = t253;
    *(uint8_t*)0x7fff001fef99 = t254;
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
    *(uint8_t*)0x7fff001fefb7 = t255;
    *(uint8_t*)0x7fff001fefb6 = t256;
    *(uint8_t*)0x7fff001fefb5 = t257;
    *(uint8_t*)0x7fff001fefb4 = t258;
    *(uint8_t*)0x7fff001fefb3 = t259;
    *(uint8_t*)0x7fff001fefb2 = t260;
    *(uint8_t*)0x7fff001fefb1 = t261;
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

    // 0x1403d38ec: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14000edb5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14000edc6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142a89a30: push rbp
    *(uint8_t*)0x7fff001fee37 = t234;
    *(uint8_t*)0x7fff001fee36 = t235;
    *(uint8_t*)0x7fff001fee35 = t236;
    *(uint8_t*)0x7fff001fee34 = t237;
    *(uint8_t*)0x7fff001fee33 = t238;
    *(uint8_t*)0x7fff001fee32 = t239;
    *(uint8_t*)0x7fff001fee31 = t240;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a89a4b: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x142a89a70: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfff74ff8bf36b8f0;

    // 0x142a89a76: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2835;

    // 0x142a89b18: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2887;

    // 0x142a89b41: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2976;

    // 0x142a89b93: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x60a95c22c7dfc37e;

    // 0x142a89ba0: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3190;

    // 0x142a89bd0: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf113d6214433e37d;

    // 0x142a89bd7: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3261;

    // 0x142a89be8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf113d6214433e37e;

    // 0x142a89bf2: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v3291;

    // 0x142a89c1c: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3337;

    // 0x142a89c47: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x30;
    *(uint8_t*)0x7fff001fed46 = 0xeb;
    *(uint8_t*)0x7fff001fed45 = 0x46;
    *(uint8_t*)0x7fff001fed44 = 0x20;
    *(uint8_t*)0x7fff001fed43 = 0xcb;
    *(uint8_t*)0x7fff001fed42 = 0xae;
    *(uint8_t*)0x7fff001fed41 = 0x2d;
    *(uint64_t*)0x7fff001fed40 = v3413;

    // 0x142a89c53: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0xee;
    *(uint64_t*)0x7fff001fee18 = v2673;

    // 0x142a89cd7: cmp r8, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a89d15: cmp rbx, r11
    *(bytes<0>*)<sym> = v3485;

    // 0x142a89d1c: cmp rdx, r11
    *(bytes<0>*)<sym> = v3527;

    // 0x142a89d3b: cmp r10, rsi
    *(bytes<0>*)<sym> = v3582;

    // 0x142a89d74: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v3844;

    // 0x142a89d7e: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x3f;
    *(uint8_t*)0x7fff001fed1e = 0x2f;
    *(uint8_t*)0x7fff001fed1d = 0x58;
    *(uint8_t*)0x7fff001fed1c = 0x63;
    *(uint8_t*)0x7fff001fed1b = 0x3f;
    *(uint8_t*)0x7fff001fed1a = 0xec;
    *(uint8_t*)0x7fff001fed19 = 0x44;
    *(uint64_t*)0x7fff001fed18 = v3816;

    // 0x142a89dbe: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x3f;
    *(uint8_t*)0x7fff001fed5e = 0x2f;
    *(uint8_t*)0x7fff001fed5d = 0x58;
    *(uint8_t*)0x7fff001fed5c = 0x63;
    *(uint8_t*)0x7fff001fed5b = 0x3f;
    *(uint8_t*)0x7fff001fed5a = 0xec;
    *(uint8_t*)0x7fff001fed59 = 0x44;
    *(uint64_t*)0x7fff001fed58 = v3939;

    // 0x142a89de9: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t262;
    *(uint8_t*)0x7fff001fed26 = t263;
    *(uint8_t*)0x7fff001fed25 = t264;
    *(uint8_t*)0x7fff001fed24 = t265;
    *(uint8_t*)0x7fff001fed23 = t266;
    *(uint8_t*)0x7fff001fed22 = t267;
    *(uint8_t*)0x7fff001fed21 = t268;
    *(uint64_t*)0x7fff001fed20 = v3977;

    // 0x142a89ed1: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t269;
    *(uint8_t*)0x7fff001fed56 = t270;
    *(uint8_t*)0x7fff001fed55 = t271;
    *(uint8_t*)0x7fff001fed54 = t272;
    *(uint8_t*)0x7fff001fed53 = t273;
    *(uint8_t*)0x7fff001fed52 = t274;
    *(uint8_t*)0x7fff001fed51 = t275;
    *(uint64_t*)0x7fff001fed50 = v4240;

    // 0x142a89ee5: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x5c;
    *(uint8_t*)0x7fff001fed36 = 0x31;
    *(uint8_t*)0x7fff001fed35 = 0x85;
    *(uint8_t*)0x7fff001fed34 = 0x7b;
    *(uint8_t*)0x7fff001fed33 = 0x6d;
    *(uint8_t*)0x7fff001fed32 = 0x34;
    *(uint8_t*)0x7fff001fed31 = 0xda;
    *(uint64_t*)0x7fff001fed30 = v4260;

    // 0x142a89f03: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t276;
    *(uint8_t*)0x7fff001fed3e = t277;
    *(uint8_t*)0x7fff001fed3d = t278;
    *(uint8_t*)0x7fff001fed3c = t279;
    *(uint8_t*)0x7fff001fed3b = t280;
    *(uint8_t*)0x7fff001fed3a = t281;
    *(uint8_t*)0x7fff001fed39 = t282;
    *(uint64_t*)0x7fff001fed38 = v4290;

    // 0x142a89f11: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t283;
    *(uint8_t*)0x7fff001fed2e = t284;
    *(uint8_t*)0x7fff001fed2d = t285;
    *(uint8_t*)0x7fff001fed2c = t286;
    *(uint8_t*)0x7fff001fed2b = t287;
    *(uint8_t*)0x7fff001fed2a = t288;
    *(uint8_t*)0x7fff001fed29 = t289;
    *(uint64_t*)0x7fff001fed28 = v4309;

    // 0x142a89f1b: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t290;
    *(uint8_t*)0x7fff001fed4e = t291;
    *(uint8_t*)0x7fff001fed4d = t292;
    *(uint8_t*)0x7fff001fed4c = t293;
    *(uint8_t*)0x7fff001fed4b = t294;
    *(uint8_t*)0x7fff001fed4a = t295;
    *(uint8_t*)0x7fff001fed49 = t296;
    *(uint64_t*)0x7fff001fed48 = v4328;

    // 0x142a89f6f: cmp rdi, rax
    *(bytes<0>*)<sym> = t297;

    // 0x142a89f7a: and eax, r9d
    *(bytes<0>*)<sym> = t298;

    // 0x142a89f80: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t299;
    *(uint8_t*)0x7fff001fedf6 = t300;
    *(uint8_t*)0x7fff001fedf5 = t301;
    *(uint8_t*)0x7fff001fedf4 = t302;
    *(uint8_t*)0x7fff001fedf3 = t303;
    *(uint8_t*)0x7fff001fedf2 = t304;
    *(uint8_t*)0x7fff001fedf1 = t305;
    *(uint64_t*)0x7fff001fedf0 = v4443;

    // 0x142a8a083: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4745;

    // 0x142a8a0d3: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0xc4;
    *(uint8_t*)0x7fff001fed66 = 0x39;
    *(uint8_t*)0x7fff001fed65 = 0xb0;
    *(uint8_t*)0x7fff001fed64 = 0xeb;
    *(uint8_t*)0x7fff001fed63 = 0xc4;
    *(uint8_t*)0x7fff001fed62 = 0x7c;
    *(uint8_t*)0x7fff001fed61 = 0x3b;
    *(uint64_t*)0x7fff001fed60 = v4846;

    // 0x142a8a11f: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4936;

    // 0x142a8a150: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4956;

    // 0x142a8a15a: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x54;
    *(uint8_t*)0x7fff001fedde = 0x61;
    *(uint8_t*)0x7fff001feddd = 0x96;
    *(uint8_t*)0x7fff001feddc = 0x44;
    *(uint8_t*)0x7fff001feddb = 0xb6;
    *(uint8_t*)0x7fff001fedda = 0x9b;
    *(uint8_t*)0x7fff001fedd9 = 0x4d;
    *(uint64_t*)0x7fff001fedd8 = v2807;

    // 0x142a8a196: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5104;

    // 0x142a8a233: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v4463;

    // 0x142a8a286: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5382;

    // 0x142a8a2a2: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5410;

    // 0x142a8a2d2: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0xf7;
    *(uint8_t*)0x7fff001fed6e = 0xf3;
    *(uint8_t*)0x7fff001fed6d = 0x1f;
    *(uint8_t*)0x7fff001fed6c = 0x6c;
    *(uint8_t*)0x7fff001fed6b = 0x93;
    *(uint8_t*)0x7fff001fed6a = 0x88;
    *(uint8_t*)0x7fff001fed69 = 0x71;
    *(uint64_t*)0x7fff001fed68 = v5479;

    // 0x142a8a2f9: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xf4;
    *(uint8_t*)0x7fff001fed76 = 0x8f;
    *(uint8_t*)0x7fff001fed75 = 0xbf;
    *(uint8_t*)0x7fff001fed74 = 0x68;
    *(uint8_t*)0x7fff001fed73 = 0x1a;
    *(uint8_t*)0x7fff001fed72 = 0xb8;
    *(uint8_t*)0x7fff001fed71 = 0x7d;
    *(uint64_t*)0x7fff001fed70 = v5535;

    // 0x142a8a31d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t306;
    *(uint8_t*)0x7fff001fee0e = t307;
    *(uint8_t*)0x7fff001fee0d = t308;
    *(uint8_t*)0x7fff001fee0c = t309;
    *(uint8_t*)0x7fff001fee0b = t310;
    *(uint8_t*)0x7fff001fee0a = t311;
    *(uint8_t*)0x7fff001fee09 = t312;
    *(uint64_t*)0x7fff001fee08 = v5586;

    // 0x142a8a32e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x3f;
    *(uint8_t*)0x7fff001feda6 = 0xa0;
    *(uint8_t*)0x7fff001feda5 = 0x14;
    *(uint8_t*)0x7fff001feda4 = 0x7c;
    *(uint8_t*)0x7fff001feda3 = 0x92;
    *(uint8_t*)0x7fff001feda2 = 0x11;
    *(uint8_t*)0x7fff001feda1 = 0x34;
    *(uint64_t*)0x7fff001feda0 = v5607;

    // 0x142a8a339: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t313;
    *(uint8_t*)0x7fff001fed9e = t314;
    *(uint8_t*)0x7fff001fed9d = t315;
    *(uint8_t*)0x7fff001fed9c = t316;
    *(uint8_t*)0x7fff001fed9b = t317;
    *(uint8_t*)0x7fff001fed9a = t318;
    *(uint8_t*)0x7fff001fed99 = t319;
    *(uint64_t*)0x7fff001fed98 = v5625;

    // 0x142a8a343: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t320;
    *(uint8_t*)0x7fff001fed96 = t321;
    *(uint8_t*)0x7fff001fed95 = t322;
    *(uint8_t*)0x7fff001fed94 = t323;
    *(uint8_t*)0x7fff001fed93 = t324;
    *(uint8_t*)0x7fff001fed92 = t325;
    *(uint8_t*)0x7fff001fed91 = t326;
    *(uint64_t*)0x7fff001fed90 = v5638;

    // 0x142a8a364: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t327;
    *(uint8_t*)0x7fff001fedb6 = t328;
    *(uint8_t*)0x7fff001fedb5 = t329;
    *(uint8_t*)0x7fff001fedb4 = t330;
    *(uint8_t*)0x7fff001fedb3 = t331;
    *(uint8_t*)0x7fff001fedb2 = t332;
    *(uint8_t*)0x7fff001fedb1 = t333;
    *(uint64_t*)0x7fff001fedb0 = v5670;

    // 0x142a8a36c: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5685;

    // 0x142a8a37a: mov eax, ebx
    *(bytes<0>*)<sym> = t334;

    // 0x142a8a37c: and eax, 0xac042
    *(bytes<0>*)<sym> = t335;

    // 0x142a8a381: add eax, eax
    *(bytes<0>*)<sym> = t336;

    // 0x142a8a388: lea esi, [rbx + rdx]
    *(bytes<0>*)<sym> = t337;

    // 0x142a8a390: and esi, ecx
    *(bytes<0>*)<sym> = t338;

    // 0x142a8a392: neg eax
    *(bytes<0>*)<sym> = t339;

    // 0x142a8a394: lea r10d, [rbx + rax]
    *(bytes<0>*)<sym> = t340;

    // 0x142a8a398: add r10d, 0x1ac042
    *(bytes<0>*)<sym> = t341;

    // 0x142a8a39f: and r10d, ecx
    *(bytes<0>*)<sym> = t342;

    // 0x142a8a3b0: and eax, 0x509af
    *(bytes<0>*)<sym> = t343;

    // 0x142a8a3b7: cmp esi, edx
    *(bytes<0>*)<sym> = t344;

    // 0x142a8a3bf: cmp r10d, esi
    *(bytes<0>*)<sym> = t345;

    // 0x142a8a3c5: mov r8d, edx
    *(bytes<0>*)<sym> = t346;

    // 0x142a8a3c8: mov dword ptr [rbp - 8], edx
    *(uint32_t*)0x7fff001fee28 = t346;

    // 0x142a8a3cb: add ecx, edi
    *(bytes<0>*)<sym> = t347;

    // 0x142a8a3cd: mov r14d, edi
    *(bytes<0>*)<sym> = t348;

    // 0x142a8a3d0: mov dword ptr [rbp - 0x38], edi
    *(uint32_t*)0x7fff001fedf8 = t348;

    // 0x142a8a3d8: lea edi, [rcx + rsi]
    *(bytes<0>*)<sym> = t349;

    // 0x142a8a3dd: sub edi, eax
    *(bytes<0>*)<sym> = t350;

    // 0x142a8a3df: sub edi, r8d
    *(bytes<0>*)<sym> = t351;

    // 0x142a8a3f1: and edx, edi
    *(bytes<0>*)<sym> = t352;

    // 0x142a8a3f3: and r8d, edi
    *(bytes<0>*)<sym> = t353;

    // 0x142a8a404: and r13d, 0xf2689
    *(bytes<0>*)<sym> = t354;

    // 0x142a8a40e: cmp edx, esi
    *(bytes<0>*)<sym> = t355;

    // 0x142a8a417: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t356;

    // 0x142a8a421: mov esi, r9d
    *(bytes<0>*)<sym> = t357;

    // 0x142a8a424: and esi, r14d
    *(bytes<0>*)<sym> = t358;

    // 0x142a8a427: or esi, r11d
    *(bytes<0>*)<sym> = t359;

    // 0x142a8a42d: cmp r8d, edx
    *(bytes<0>*)<sym> = t360;

    // 0x142a8a437: mov ecx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t346;

    // 0x142a8a43a: add eax, ecx
    *(bytes<0>*)<sym> = t361;

    // 0x142a8a440: add esi, edi
    *(bytes<0>*)<sym> = t362;

    // 0x142a8a44f: mov r10d, r14d
    *(bytes<0>*)<sym> = t363;

    // 0x142a8a452: and r10d, ecx
    *(bytes<0>*)<sym> = t364;

    // 0x142a8a455: or r10d, r15d
    *(bytes<0>*)<sym> = t365;

    // 0x142a8a45e: lea eax, [rsi + r8]
    *(bytes<0>*)<sym> = t366;

    // 0x142a8a469: and edi, ecx
    *(bytes<0>*)<sym> = t367;

    // 0x142a8a46b: sub eax, r13d
    *(bytes<0>*)<sym> = t368;

    // 0x142a8a46e: sub eax, r10d
    *(bytes<0>*)<sym> = t369;

    // 0x142a8a471: and ecx, eax
    *(bytes<0>*)<sym> = t370;

    // 0x142a8a485: xor ebx, eax
    *(bytes<0>*)<sym> = t371;

    // 0x142a8a48a: cmp edi, r8d
    *(bytes<0>*)<sym> = t372;

    // 0x142a8a497: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t373;

    // 0x142a8a4aa: cmp ecx, edi
    *(bytes<0>*)<sym> = t374;

    // 0x142a8a4bf: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t375;
    *(uint8_t*)0x7fff001fedbe = t376;
    *(uint8_t*)0x7fff001fedbd = t377;
    *(uint8_t*)0x7fff001fedbc = t378;
    *(uint8_t*)0x7fff001fedbb = t379;
    *(uint8_t*)0x7fff001fedba = t380;
    *(uint8_t*)0x7fff001fedb9 = t381;
    *(uint64_t*)0x7fff001fedb8 = v6226;

    // 0x142a8a4ca: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t382;
    *(uint8_t*)0x7fff001fedfe = t383;
    *(uint8_t*)0x7fff001fedfd = t384;
    *(uint8_t*)0x7fff001fedfc = t385;
    *(uint8_t*)0x7fff001fedfb = t386;
    *(uint8_t*)0x7fff001fedfa = t387;
    *(uint8_t*)0x7fff001fedf9 = t388;
    *(uint64_t*)0x7fff001fedf8 = v6239;

    // 0x142a8a4e6: mov qword ptr [r9 + r11], rbx
    *(uint8_t*)0x7fff001ff00f = 0x3f;
    *(uint8_t*)0x7fff001ff00e = 0x2f;
    *(uint8_t*)0x7fff001ff00d = 0x58;
    *(uint8_t*)0x7fff001ff00c = 0x63;
    *(uint8_t*)0x7fff001ff00b = 0x3f;
    *(uint8_t*)0x7fff001ff00a = 0xec;
    *(uint8_t*)0x7fff001ff009 = 0x44;
    *(uint64_t*)0x7fff001ff008 = v6256;

    // 0x142a8a4f1: add r10d, r13d
    *(bytes<0>*)<sym> = t389;

    // 0x142a8a4f4: neg r10d
    *(bytes<0>*)<sym> = t390;

    // 0x142a8a4f7: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = t391;

    // 0x142a8a50e: movzx esi, sil
    *(bytes<0>*)<sym> = t392;
    *(bytes<0>*)<sym> = t393;

    // 0x142a8a5bd: mov qword ptr [r11], rsi
    *(uint8_t*)0x7fff001fee47 = t394;
    *(uint8_t*)0x7fff001fee46 = t395;
    *(uint8_t*)0x7fff001fee45 = t396;
    *(uint8_t*)0x7fff001fee44 = t397;
    *(uint8_t*)0x7fff001fee43 = t398;
    *(uint8_t*)0x7fff001fee42 = t399;
    *(uint8_t*)0x7fff001fee41 = t400;
    *(uint64_t*)0x7fff001fee40 = v6541;

    // 0x142a8a5c0: mov qword ptr [r11 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t401;
    *(uint8_t*)0x7fff001fee4e = t402;
    *(uint8_t*)0x7fff001fee4d = t403;
    *(uint8_t*)0x7fff001fee4c = t404;
    *(uint8_t*)0x7fff001fee4b = t405;
    *(uint8_t*)0x7fff001fee4a = t406;
    *(uint8_t*)0x7fff001fee49 = t407;
    *(uint64_t*)0x7fff001fee48 = v6533;

    // 0x142a8a5fd: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6615;

    // 0x142a8a607: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6640;

    // 0x142a8a612: mov qword ptr [r11 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t408;
    *(uint8_t*)0x7fff001fee76 = t409;
    *(uint8_t*)0x7fff001fee75 = t410;
    *(uint8_t*)0x7fff001fee74 = t411;
    *(uint8_t*)0x7fff001fee73 = t412;
    *(uint8_t*)0x7fff001fee72 = t413;
    *(uint8_t*)0x7fff001fee71 = t414;
    *(uint64_t*)0x7fff001fee70 = v6662;

    // 0x142a8a650: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t415;
    *(uint8_t*)0x7fff001fef2e = t416;
    *(uint8_t*)0x7fff001fef2d = t417;
    *(uint8_t*)0x7fff001fef2c = t418;
    *(uint8_t*)0x7fff001fef2b = t419;
    *(uint8_t*)0x7fff001fef2a = t420;
    *(uint8_t*)0x7fff001fef29 = t421;
    *(uint64_t*)0x7fff001fef28 = v6745;

    // 0x142a8a6a9: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6834;

    // 0x142a8a74a: mov qword ptr [rsi + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = 0x3f;
    *(uint8_t*)0x7fff001fef36 = 0x2f;
    *(uint8_t*)0x7fff001fef35 = 0x58;
    *(uint8_t*)0x7fff001fef34 = 0x63;
    *(uint8_t*)0x7fff001fef33 = 0x3f;
    *(uint8_t*)0x7fff001fef32 = 0xec;
    *(uint8_t*)0x7fff001fef31 = 0x44;
    *(uint64_t*)0x7fff001fef30 = v7010;

    // 0x142a8a77f: mov qword ptr [rsi + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t422;
    *(uint8_t*)0x7fff001fef3e = t423;
    *(uint8_t*)0x7fff001fef3d = t424;
    *(uint8_t*)0x7fff001fef3c = t425;
    *(uint8_t*)0x7fff001fef3b = t426;
    *(uint8_t*)0x7fff001fef3a = t427;
    *(uint8_t*)0x7fff001fef39 = t428;
    *(uint64_t*)0x7fff001fef38 = v7065;

    // 0x142a8a7a5: mov qword ptr [rsi + 0x158], r12
    *(uint8_t*)0x7fff001fef9f = t429;
    *(uint8_t*)0x7fff001fef9e = t430;
    *(uint8_t*)0x7fff001fef9d = t431;
    *(uint8_t*)0x7fff001fef9c = t432;
    *(uint8_t*)0x7fff001fef9b = t433;
    *(uint8_t*)0x7fff001fef9a = t434;
    *(uint8_t*)0x7fff001fef99 = t435;
    *(uint64_t*)0x7fff001fef98 = v7114;

    // 0x142a8a7bb: mov qword ptr [rsi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t436;
    *(uint8_t*)0x7fff001fefb6 = t437;
    *(uint8_t*)0x7fff001fefb5 = t438;
    *(uint8_t*)0x7fff001fefb4 = t439;
    *(uint8_t*)0x7fff001fefb3 = t440;
    *(uint8_t*)0x7fff001fefb2 = t441;
    *(uint8_t*)0x7fff001fefb1 = t442;
    *(uint64_t*)0x7fff001fefb0 = v7147;

    // 0x142a8a80e: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t443;
    *(uint8_t*)0x7fff001fefde = t444;
    *(uint8_t*)0x7fff001fefdd = t445;
    *(uint8_t*)0x7fff001fefdc = t446;
    *(uint8_t*)0x7fff001fefdb = t447;
    *(uint8_t*)0x7fff001fefda = t448;
    *(uint8_t*)0x7fff001fefd9 = t449;
    *(uint64_t*)0x7fff001fefd8 = v7248;

    // 0x1404544fb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x45;
    *(uint64_t*)0x7fff001fee38 = 0x140454500;

    // 0x140454508: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x45;
    *(uint64_t*)0x7fff001feff8 = 0x14045450c;

    // 0x3f2f58633fec5c13: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = 0x88;
```
