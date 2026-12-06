# Devirtualized pseudocode — chain driver_140479ae7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140479ae7` |
| seed | `0xdd0412dbbf5b859f` |
| insns_emulated | `3835` |
| expected_insns | `1136` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x274a9e43c5bb8796` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1094 |
| raw mem_writes | 6497 |
| stmts after lifting | 2463 |
| constant-only writes before fold | 1308 |
| constant-only writes after fold  | 1308 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 695 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.35 |

## Final register state (meta.final_regs)

```
   rax = 0x274a9e43c5bb733a
   rcx = 0x9e4d15767068a547
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x7fff001ff060
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x274a9e43c5bb8798
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2805)
    t2 = (v3960 ^ v3956)
    t3 = (v3962 * v3956)
    t4 = (v3973 >> 0x3c)
    t5 = (v3982 >> 0x20)
    t6 = (v3984 >> (zext<64>(extract<7:0>(v3975)) & 0x3f))
    t7 = (v4000 ^ v3998)
    t8 = (v4002 * v3998)
    t9 = (v4013 >> 0x3c)
   t10 = (v4033 >> 0x20)
   t11 = (v4035 >> (zext<64>(extract<7:0>(v4015)) & 0x3f))
   t12 = (v3991 ^ v3969)
   t13 = (v4049 * v3956)
   t14 = (v4042 ^ v4009)
   t15 = (v4060 * v3998)
   t16 = (v4067 ^ v4056)
   t17 = (v4078 + v4071)
   t18 = (v4090 ^ v4088)
   t19 = (v4092 * v4088)
   t20 = (v4103 >> 0x3c)
   t21 = (v4112 >> 0x20)
   t22 = (v4114 >> (zext<64>(extract<7:0>(v4105)) & 0x3f))
   t23 = (v4121 ^ v4099)
   t24 = (v4128 * v4088)
   t25 = (v4135 ^ v4056)
   t26 = (v4146 ^ v4139)
   t27 = (v4157 ^ v4155)
   t28 = (v4159 * v4155)
   t29 = (v4170 >> 0x3c)
   t30 = (v4179 >> 0x20)
   t31 = (v4181 >> (zext<64>(extract<7:0>(v4172)) & 0x3f))
   t32 = (v4188 ^ v4166)
   t33 = (v4195 * v4155)
   t34 = (v4202 ^ v4056)
   t35 = (v4213 ^ v4206)
   t36 = (v4215 | v4148)
   t37 = concat(0x0, ((v4234 == 1) ? 0x1 : 0x0))
   t38 = (v4240 ^ v4238)
   t39 = (v4242 * v4238)
   t40 = (v4253 >> 0x3c)
   t41 = (v4262 >> 0x20)
   t42 = (v4264 >> (zext<64>(extract<7:0>(v4255)) & 0x3f))
   t43 = (v4271 ^ v4249)
   t44 = (v4278 * v4238)
   t45 = (v4285 ^ v4056)
   t46 = concat(0x0, ((v4304 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4310)
   t48 = (v4080 * v4318)
   t49 = (v4544 - v4520)
   t50 = (v4554 + v4520)
   t51 = (v4722 - v4729)
   t52 = (v4745 + v4737)
   t53 = (v4769 ^ v4767)
   t54 = (v4771 * v4767)
   t55 = (v4782 >> 0x3c)
   t56 = (v4791 >> 0x20)
   t57 = (v4793 >> (zext<64>(extract<7:0>(v4784)) & 0x3f))
   t58 = (v4800 ^ v4778)
   t59 = (v4816 ^ v4814)
   t60 = (v4818 * v4814)
   t61 = (v4829 >> 0x3c)
   t62 = (v4838 >> 0x20)
   t63 = (v4840 >> (zext<64>(extract<7:0>(v4831)) & 0x3f))
   t64 = (v4807 * v4767)
   t65 = (v4847 ^ v4825)
   t66 = (v4858 * v4814)
   t67 = (v4865 ^ v4854)
   t68 = (v4878 ^ v4876)
   t69 = (v4880 * v4876)
   t70 = (v4891 >> 0x3c)
   t71 = (v4900 >> 0x20)
   t72 = (v4902 >> (zext<64>(extract<7:0>(v4893)) & 0x3f))
   t73 = (v4916 ^ v4869)
   t74 = (v4909 ^ v4887)
   t75 = (v4925 * v4876)
   t76 = (v4932 ^ v4854)
   t77 = (v4943 ^ v4936)
   t78 = (v4945 | v4918)
   t79 = (v4961 ^ v4959)
   t80 = (v4963 * v4959)
   t81 = (v4974 >> 0x3c)
   t82 = (v4983 >> 0x20)
   t83 = (v4985 >> (zext<64>(extract<7:0>(v4976)) & 0x3f))
   t84 = (v4992 ^ v4970)
   t85 = (v4999 * v4959)
   t86 = (v5006 ^ v4854)
   t87 = (v5017 ^ v5010)
   t88 = (v5050 - v4759)
   t89 = (v5052 + 0x29893)
   t90 = (v5019 | v4952)
   t91 = concat(0x0, ((v5097 == 1) ? 0x1 : 0x0))
   t92 = (v5116 ^ v5163)
   t93 = (v5165 * v5163)
   t94 = (v5176 >> 0x3c)
   t95 = (v5185 >> 0x20)
   t96 = (v5187 >> (zext<64>(extract<7:0>(v5178)) & 0x3f))
   t97 = (v5194 ^ v5172)
   t98 = (v5234 * v5163)
   t99 = (v5241 ^ v4854)
  t100 = (v5263 - v4759)
  t101 = (v5285 ^ v5281)
  t102 = (v5287 * v5281)
  t103 = (v5298 >> 0x3c)
  t104 = (v5307 >> 0x20)
  t105 = (v5309 >> (zext<64>(extract<7:0>(v5300)) & 0x3f))
  t106 = (v5323 + v5273)
  t107 = (v5316 ^ v5294)
  t108 = (v5333 * v5281)
  t109 = (v5346 ^ v5344)
  t110 = (v5348 * v5344)
  t111 = (v5359 >> 0x3c)
  t112 = (v5368 >> 0x20)
  t113 = (v5370 >> (zext<64>(extract<7:0>(v5361)) & 0x3f))
  t114 = (v5377 ^ v5355)
  t115 = (v5384 * v5344)
  t116 = (v5340 ^ v5391)
  t117 = (v5404 ^ v5402)
  t118 = (v5406 * v5402)
  t119 = (v5417 >> 0x3c)
  t120 = (v5426 >> 0x20)
  t121 = (v5428 >> (zext<64>(extract<7:0>(v5419)) & 0x3f))
  t122 = (v5442 ^ v5395)
  t123 = (v5435 ^ v5413)
  t124 = (v5451 * v5402)
  t125 = (v5458 ^ v5391)
  t126 = (v5469 ^ v5462)
  t127 = (v5471 | v5444)
  t128 = (v5487 ^ v5485)
  t129 = (v5489 * v5485)
  t130 = (v5500 >> 0x3c)
  t131 = (v5509 >> 0x20)
  t132 = (v5511 >> (zext<64>(extract<7:0>(v5502)) & 0x3f))
  t133 = (v5518 ^ v5496)
  t134 = (v5525 * v5485)
  t135 = (v5532 ^ v5391)
  t136 = (v5543 ^ v5536)
  t137 = (v5577 - v5569)
  t138 = (v5545 | v5478)
  t139 = concat(0x0, ((v5616 == 1) ? 0x1 : 0x0))
  t140 = (v5622 ^ v5620)
  t141 = (v5624 * v5620)
  t142 = (v5635 >> 0x3c)
  t143 = (v5644 >> 0x20)
  t144 = (v5646 >> (zext<64>(extract<7:0>(v5637)) & 0x3f))
  t145 = (v5653 ^ v5631)
  t146 = (v5667 * v5620)
  t147 = (v5674 ^ v5391)
  t148 = (v5678 - v4759)
  t149 = (v5717 + v5709)
  t150 = (v5569 + v2792)
  t151 = (v5743 + v5735)
  t152 = zext<?>(v5793)
  t153 = zext<?>(v5796)
  t154 = zext<?>(v5804)
  t155 = zext<?>(v5813)
  t156 = zext<?>(v5818)
  t157 = zext<?>(v5826)
  t158 = zext<?>(v5835)
  t159 = zext<?>(v5838)
  t160 = zext<?>(v5847)
  t161 = (v5855 >> 0x1c)
  t162 = (v5864 >> 0x1b)
  t163 = zext<?>(v5873)
  t164 = concat(0x0, ((v5890 == 1) ? 0x1 : 0x0))
  t165 = concat(0x0, (((~(v5907) & ~(v5911)) == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v5915)
  t167 = zext<?>(v5926)
  t168 = zext<?>(v5931)
  t169 = zext<?>(v5940)
  t170 = (v5941 << 0x1c)
  t171 = (v5848 | v5951)
  t172 = zext<?>(v5967)
  t173 = zext<?>(v5975)
  t174 = (v5985 >> 0x38)
  t175 = (v5994 >> 0x37)
  t176 = concat(extract<63:8>(v5996), (extract<7:0>(v5996) & 0xfd))
  t177 = concat(0xb3098, ((v6012 == 1) ? 0x1 : 0x0))
  t178 = concat(extract<63:8>(v5916), ((v6025 == 1) ? 0x1 : 0x0))
  t179 = concat(0x0, (((v5890 == 1) ? 0x1 : 0x0) & ((v6025 == 1) ? 0x1 : 0x0)))
  t180 = concat(0x0, ((((v5890 == 1) ? 0x1 : 0x0) & ((v6025 == 1) ? 0x1 : 0x0)) | ((v6012 == 1) ? 0x1 : 0x0)))
  t181 = concat(extract<63:8>(v5968), (((~(v6045) & ~(v6049)) == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v6053)
  t183 = zext<?>(v6061)
  t184 = concat(extract<63:8>(v6062), ((v6075 == 1) ? 0x1 : 0x0))
  t185 = concat(0x0, ((((~(v5907) & ~(v5911)) == 1) ? 0x1 : 0x0) & ((v6075 == 1) ? 0x1 : 0x0)))
  t186 = concat(0x0, (((((~(v5907) & ~(v5911)) == 1) ? 0x1 : 0x0) & ((v6075 == 1) ? 0x1 : 0x0)) | (((~(v6045) & ~(v6049)) == 1) ? 0x1 : 0x0)))
  t187 = concat(0x0, ((((((~(v5907) & ~(v5911)) == 1) ? 0x1 : 0x0) & ((v6075 == 1) ? 0x1 : 0x0)) | (((~(v6045) & ~(v6049)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5996) & 0xfd)))
  t188 = concat(0x0, (((((v5890 == 1) ? 0x1 : 0x0) & ((v6025 == 1) ? 0x1 : 0x0)) | ((v6012 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5987)))
  t189 = concat(0x0, ((((((v5890 == 1) ? 0x1 : 0x0) & ((v6025 == 1) ? 0x1 : 0x0)) | ((v6012 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5987)) - ((((((~(v5907) & ~(v5911)) == 1) ? 0x1 : 0x0) & ((v6075 == 1) ? 0x1 : 0x0)) | (((~(v6045) & ~(v6049)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5996) & 0xfd))))
  t190 = concat(0x0, (((((((v5890 == 1) ? 0x1 : 0x0) & ((v6025 == 1) ? 0x1 : 0x0)) | ((v6012 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5987)) - ((((((~(v5907) & ~(v5911)) == 1) ? 0x1 : 0x0) & ((v6075 == 1) ? 0x1 : 0x0)) | (((~(v6045) & ~(v6049)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5996) & 0xfd))) + 0x7e))
  t191 = zext<?>(v6126)
  t192 = (v6127 << 0x38)
  t193 = (v5958 & v6136)
  t194 = (v6138 | v6129)
  t195 = zext<?>(v6154)
  t196 = zext<?>(v6157)
  t197 = zext<?>(v6165)
  t198 = zext<?>(v6168)
  t199 = zext<?>(v6176)
  t200 = zext<?>(v6185)
  t201 = zext<?>(v6188)
  t202 = zext<?>(v6196)
  t203 = zext<?>(v6205)
  t204 = zext<?>(v6214)
  t205 = zext<?>(v6223)
  t206 = (v6231 >> 0x1f)
  t207 = zext<?>(v6240)
  t208 = zext<?>(v6243)
  t209 = (v6253 >> 0x1e)
  t210 = zext<?>(v6262)
  t211 = concat(0x0, (((~(v6279) & ~(v6283)) == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v6295)
  t213 = zext<?>(v6306)
  t214 = zext<?>(v6315)
  t215 = (v6316 << 0x1f)
  t216 = (v6224 | v6326)
  t217 = zext<?>(v6340)
  t218 = (v6350 >> 0x3e)
  t219 = (v6348 >> 0x3d)
  t220 = zext<?>(v6366)
  t221 = concat(extract<63:8>(v6341), (((~(v6376) & ~(v6380)) == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v6384)
  t223 = zext<?>(v6393)
  t224 = concat(extract<63:8>(v6394), ((v6407 == 1) ? 0x1 : 0x0))
  t225 = concat(0x0, ((((~(v6279) & ~(v6283)) == 1) ? 0x1 : 0x0) & ((v6407 == 1) ? 0x1 : 0x0)))
  t226 = concat(0x0, (((((~(v6279) & ~(v6283)) == 1) ? 0x1 : 0x0) & ((v6407 == 1) ? 0x1 : 0x0)) | (((~(v6376) & ~(v6380)) == 1) ? 0x1 : 0x0)))
  t227 = concat(0x0, ((((((~(v6279) & ~(v6283)) == 1) ? 0x1 : 0x0) & ((v6407 == 1) ? 0x1 : 0x0)) | (((~(v6376) & ~(v6380)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6359)))
  t228 = concat(extract<63:8>(v6352), (extract<7:0>(v6352) + zext<?>(v6435)))
  t229 = concat(extract<63:8>(v6352), ((extract<7:0>(v6352) + zext<?>(v6435)) - ((((((~(v6279) & ~(v6283)) == 1) ? 0x1 : 0x0) & ((v6407 == 1) ? 0x1 : 0x0)) | (((~(v6376) & ~(v6380)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6359))))
  t230 = concat(extract<63:8>(v6352), (((extract<7:0>(v6352) + zext<?>(v6435)) - ((((((~(v6279) & ~(v6283)) == 1) ? 0x1 : 0x0) & ((v6407 == 1) ? 0x1 : 0x0)) | (((~(v6376) & ~(v6380)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6359))) + 0x1))
  t231 = zext<?>(v6482)
  t232 = (v6483 << 0x3e)
  t233 = (v6333 & v6492)
  t234 = (v6494 | v6485)
  t235 = (v6501 - v6145)
  t236 = (v6516 + v6145)
  t237 = (v6528 - v6520)
  t238 = (v6544 - v6520)
  t239 = (v7741 - v7253)
  t240 = (v7930 - v7928)
  t241 = (v7963 - v7965)
  t242 = (v8064 + v8062)
  t243 = (v8068 & v8066)
  t244 = (v8077 >> 0x29)
  t245 = zext<?>(v8094)
  t246 = (v8095 << 0x29)
  t247 = (v8114 | v8070)
  t248 = (v8128 * v8121)
  t249 = zext<?>(v8197)
  t250 = (v8200 * v8198)
  t251 = (v8202 - v8206)
  t252 = (v8198 - v8206)
  t253 = (v8306 + v8298)
  t254 = (v8298 + v8064)
  t255 = (v8308 - v8271)
  t256 = (v8316 - v8271)
  t257 = (v8336 - v8332)
  t258 = (v8363 + v8377)
  t259 = (v8470 + v5245)
  t260 = (v8497 * v8501)
  t261 = (v8507 + v8503)
  t262 = (v8503 - v8517)
  t263 = (v8529 + v8521)
  t264 = (v8499 * v8543)
  t265 = (v8543 + v8549)
  t266 = (v8577 + v8569)
  t267 = (v8599 + v8591)
  t268 = (v8623 + v8621)
  t269 = (v8545 + v3042)
  t270 = (v8637 + v8517)
  t271 = (v8693 + v8685)
  t272 = (v8695 + v5770)
  t273 = (v8879 * v8877)
  t274 = (v8885 >> 0x20)
  t275 = (v8894 >> 0x3c)
  t276 = (v8887 >> (zext<64>(extract<7:0>(v8896)) & 0x3f))
  t277 = (v8903 ^ v8881)
  t278 = (v8910 * v8877)
  t279 = (v8917 ^ v8873)
  t280 = (v8941 * v8921)
  t281 = (v8947 ^ v8873)
  t282 = (v8949 ^ v8943)
  t283 = (v8921 * v8875)
  t284 = (v8967 - v8963)
  t285 = extract<63:56>(v2048)
  t286 = extract<55:48>(v2048)
  t287 = extract<47:40>(v2048)
  t288 = extract<39:32>(v2048)
  t289 = extract<31:24>(v2048)
  t290 = extract<23:16>(v2048)
  t291 = extract<15:8>(v2048)
  t292 = extract<63:56>(v2050)
  t293 = extract<55:48>(v2050)
  t294 = extract<47:40>(v2050)
  t295 = extract<39:32>(v2050)
  t296 = extract<31:24>(v2050)
  t297 = extract<23:16>(v2050)
  t298 = extract<15:8>(v2050)
  t299 = extract<63:56>(v2054)
  t300 = extract<55:48>(v2054)
  t301 = extract<47:40>(v2054)
  t302 = extract<39:32>(v2054)
  t303 = extract<31:24>(v2054)
  t304 = extract<23:16>(v2054)
  t305 = extract<15:8>(v2054)
  t306 = extract<63:56>(v2058)
  t307 = extract<55:48>(v2058)
  t308 = extract<47:40>(v2058)
  t309 = extract<39:32>(v2058)
  t310 = extract<31:24>(v2058)
  t311 = extract<23:16>(v2058)
  t312 = extract<15:8>(v2058)
  t313 = extract<63:56>(v2056)
  t314 = extract<55:48>(v2056)
  t315 = extract<47:40>(v2056)
  t316 = extract<39:32>(v2056)
  t317 = extract<31:24>(v2056)
  t318 = extract<23:16>(v2056)
  t319 = extract<15:8>(v2056)
  t320 = extract<63:56>(v2051)
  t321 = extract<55:48>(v2051)
  t322 = extract<47:40>(v2051)
  t323 = extract<39:32>(v2051)
  t324 = extract<31:24>(v2051)
  t325 = extract<23:16>(v2051)
  t326 = extract<15:8>(v2051)
  t327 = extract<63:56>(v2053)
  t328 = extract<55:48>(v2053)
  t329 = extract<47:40>(v2053)
  t330 = extract<39:32>(v2053)
  t331 = extract<31:24>(v2053)
  t332 = extract<23:16>(v2053)
  t333 = extract<15:8>(v2053)
  t334 = extract<63:56>(v2055)
  t335 = extract<55:48>(v2055)
  t336 = extract<47:40>(v2055)
  t337 = extract<39:32>(v2055)
  t338 = extract<31:24>(v2055)
  t339 = extract<23:16>(v2055)
  t340 = extract<15:8>(v2055)
  t341 = extract<63:56>(v2057)
  t342 = extract<55:48>(v2057)
  t343 = extract<47:40>(v2057)
  t344 = extract<39:32>(v2057)
  t345 = extract<31:24>(v2057)
  t346 = extract<23:16>(v2057)
  t347 = extract<15:8>(v2057)
  t348 = extract<63:56>(v2403)
  t349 = extract<55:48>(v2403)
  t350 = extract<47:40>(v2403)
  t351 = extract<39:32>(v2403)
  t352 = extract<31:24>(v2403)
  t353 = extract<23:16>(v2403)
  t354 = extract<15:8>(v2403)
  t355 = extract<63:56>(v2059)
  t356 = extract<55:48>(v2059)
  t357 = extract<47:40>(v2059)
  t358 = extract<39:32>(v2059)
  t359 = extract<31:24>(v2059)
  t360 = extract<23:16>(v2059)
  t361 = extract<15:8>(v2059)
  t362 = extract<63:56>(v2049)
  t363 = extract<55:48>(v2049)
  t364 = extract<47:40>(v2049)
  t365 = extract<39:32>(v2049)
  t366 = extract<31:24>(v2049)
  t367 = extract<23:16>(v2049)
  t368 = extract<15:8>(v2049)
  t369 = extract<63:56>(v2805)
  t370 = extract<55:48>(v2805)
  t371 = extract<47:40>(v2805)
  t372 = extract<39:32>(v2805)
  t373 = extract<31:24>(v2805)
  t374 = extract<23:16>(v2805)
  t375 = extract<15:8>(v2805)
  t376 = extract<63:56>(v2977)
  t377 = extract<55:48>(v2977)
  t378 = extract<47:40>(v2977)
  t379 = extract<39:32>(v2977)
  t380 = extract<31:24>(v2977)
  t381 = extract<23:16>(v2977)
  t382 = extract<15:8>(v2977)
  t383 = extract<63:56>(v2990)
  t384 = extract<55:48>(v2990)
  t385 = extract<47:40>(v2990)
  t386 = extract<39:32>(v2990)
  t387 = extract<31:24>(v2990)
  t388 = extract<23:16>(v2990)
  t389 = extract<15:8>(v2990)
  t390 = extract<63:56>(v3016)
  t391 = extract<55:48>(v3016)
  t392 = extract<47:40>(v3016)
  t393 = extract<39:32>(v3016)
  t394 = extract<31:24>(v3016)
  t395 = extract<23:16>(v3016)
  t396 = extract<15:8>(v3016)
  t397 = extract<63:56>(v3029)
  t398 = extract<55:48>(v3029)
  t399 = extract<47:40>(v3029)
  t400 = extract<39:32>(v3029)
  t401 = extract<31:24>(v3029)
  t402 = extract<23:16>(v3029)
  t403 = extract<15:8>(v3029)
  t404 = extract<63:56>(v3044)
  t405 = extract<55:48>(v3044)
  t406 = extract<47:40>(v3044)
  t407 = extract<39:32>(v3044)
  t408 = extract<31:24>(v3044)
  t409 = extract<23:16>(v3044)
  t410 = extract<15:8>(v3044)
  t411 = extract<63:56>(v3072)
  t412 = extract<55:48>(v3072)
  t413 = extract<47:40>(v3072)
  t414 = extract<39:32>(v3072)
  t415 = extract<31:24>(v3072)
  t416 = extract<23:16>(v3072)
  t417 = extract<15:8>(v3072)
  t418 = extract<63:56>(v3085)
  t419 = extract<55:48>(v3085)
  t420 = extract<47:40>(v3085)
  t421 = extract<39:32>(v3085)
  t422 = extract<31:24>(v3085)
  t423 = extract<23:16>(v3085)
  t424 = extract<15:8>(v3085)
  t425 = extract<63:56>(v3098)
  t426 = extract<55:48>(v3098)
  t427 = extract<47:40>(v3098)
  t428 = extract<39:32>(v3098)
  t429 = extract<31:24>(v3098)
  t430 = extract<23:16>(v3098)
  t431 = extract<15:8>(v3098)
  t432 = extract<63:56>(v3111)
  t433 = extract<55:48>(v3111)
  t434 = extract<47:40>(v3111)
  t435 = extract<39:32>(v3111)
  t436 = extract<31:24>(v3111)
  t437 = extract<23:16>(v3111)
  t438 = extract<15:8>(v3111)
  t439 = extract<63:56>(v3070)
  t440 = extract<55:48>(v3070)
  t441 = extract<47:40>(v3070)
  t442 = extract<39:32>(v3070)
  t443 = extract<31:24>(v3070)
  t444 = extract<23:16>(v3070)
  t445 = extract<15:8>(v3070)
  t446 = (v4289 - v4296)
  t447 = (extract<31:0>(v4308) & extract<31:0>(v4236))
  t448 = extract<63:56>(v4311)
  t449 = extract<55:48>(v4311)
  t450 = extract<47:40>(v4311)
  t451 = extract<39:32>(v4311)
  t452 = extract<31:24>(v4310)
  t453 = extract<23:16>(v4310)
  t454 = extract<15:8>(v4310)
  t455 = extract<63:56>(v3958)
  t456 = extract<55:48>(v3958)
  t457 = extract<47:40>(v3958)
  t458 = extract<39:32>(v3958)
  t459 = extract<31:24>(v3958)
  t460 = extract<23:16>(v3958)
  t461 = extract<15:8>(v3958)
  t462 = extract<63:56>(v5131)
  t463 = extract<55:48>(v5131)
  t464 = extract<47:40>(v5131)
  t465 = extract<39:32>(v5131)
  t466 = extract<31:24>(v5131)
  t467 = extract<23:16>(v5131)
  t468 = extract<15:8>(v5131)
  t469 = extract<63:56>(v5146)
  t470 = extract<55:48>(v5146)
  t471 = extract<47:40>(v5146)
  t472 = extract<39:32>(v5146)
  t473 = extract<31:24>(v5146)
  t474 = extract<23:16>(v5146)
  t475 = extract<15:8>(v5146)
  t476 = extract<63:56>(v5201)
  t477 = extract<55:48>(v5201)
  t478 = extract<47:40>(v5201)
  t479 = extract<39:32>(v5201)
  t480 = extract<31:24>(v5201)
  t481 = extract<23:16>(v5201)
  t482 = extract<15:8>(v5201)
  t483 = extract<63:56>(v5245)
  t484 = extract<55:48>(v5245)
  t485 = extract<47:40>(v5245)
  t486 = extract<39:32>(v5245)
  t487 = extract<31:24>(v5245)
  t488 = extract<23:16>(v5245)
  t489 = extract<15:8>(v5245)
  t490 = extract<63:56>(v5770)
  t491 = extract<55:48>(v5770)
  t492 = extract<47:40>(v5770)
  t493 = extract<39:32>(v5770)
  t494 = extract<31:24>(v5770)
  t495 = extract<23:16>(v5770)
  t496 = extract<15:8>(v5770)
  t497 = extract<31:0>(v5791)
  t498 = (v5793 & 0x3970967)
  t499 = (v5796 + v5796)
  t500 = extract<31:0>((v5791 + v5789))
  t501 = (v5813 & 0xfffffff)
  t502 = -(v5804)
  t503 = extract<31:0>((v5791 + v5827))
  t504 = (v5835 + 0x3970967)
  t505 = (v5838 & 0xfffffff)
  t506 = (extract<31:0>(v5866) & 0x661301a)
  t507 = (v5818 - 0x3970967)
  t508 = (v5847 - v5818)
  t509 = (extract<31:0>(v5857) + extract<31:0>(v5896))
  t510 = extract<31:0>((v5916 + v5924))
  t511 = (v5926 - v5873)
  t512 = (v5931 - extract<31:0>(v5913))
  t513 = (v5926 & 0xfffffff)
  t514 = (v5940 & 0xfffffff)
  t515 = (v5967 - 0xb30980d)
  t516 = (v5915 & 0xfffffff)
  t517 = (v5975 - v5967)
  t518 = (v5873 | extract<31:0>(v5913))
  t519 = -(v6053)
  t520 = (v6061 & 0xfffffff)
  t521 = (((((((v5890 == 1) ? 0x1 : 0x0) & ((v6025 == 1) ? 0x1 : 0x0)) | ((v6012 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5987)) - ((((((~(v5907) & ~(v5911)) == 1) ? 0x1 : 0x0) & ((v6075 == 1) ? 0x1 : 0x0)) | (((~(v6045) & ~(v6049)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5996) & 0xfd))) + 0x7e)
  t522 = zext<?>(v6125)
  t523 = (v6154 & 0x7fffffff)
  t524 = (v6165 & 0x13970967)
  t525 = (v6168 + v6168)
  t526 = extract<31:0>((0x53970967 + v5791))
  t527 = (v6185 & 0x7fffffff)
  t528 = -(v6176)
  t529 = (v6196 + extract<31:0>(v5791))
  t530 = (v6205 + 0x53970967)
  t531 = (v6214 & 0x7fffffff)
  t532 = extract<31:0>(v6233)
  t533 = (v6240 & 0x7fffffff)
  t534 = (extract<31:0>(v6255) & 0x7acc2603)
  t535 = (v6223 - v6188)
  t536 = (v6188 - v6157)
  t537 = ((extract<31:0>(v6233) + 0x7d661301) + zext<?>(v6289))
  t538 = (v6295 - v6262)
  t539 = (v6306 - extract<31:0>(v6285))
  t540 = (v6315 & 0x7fffffff)
  t541 = (v6295 & 0x7fffffff)
  t542 = (v6340 - v6366)
  t543 = (v6262 + extract<31:0>(v6285))
  t544 = -(v6384)
  t545 = (v6393 & 0x7fffffff)
  t546 = (v6366 - v6243)
  t547 = (((extract<7:0>(v6352) + zext<?>(v6435)) - ((((((~(v6279) & ~(v6283)) == 1) ? 0x1 : 0x0) & ((v6407 == 1) ? 0x1 : 0x0)) | (((~(v6376) & ~(v6380)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6359))) + 0x1)
  t548 = zext<?>(v6481)
  t549 = extract<63:56>(v7580)
  t550 = extract<55:48>(v7580)
  t551 = extract<47:40>(v7580)
  t552 = extract<39:32>(v7580)
  t553 = extract<31:24>(v7580)
  t554 = extract<23:16>(v7580)
  t555 = extract<15:8>(v7580)
  t556 = extract<63:56>(v6640)
  t557 = extract<55:48>(v6640)
  t558 = extract<47:40>(v6640)
  t559 = extract<39:32>(v6640)
  t560 = extract<31:24>(v6640)
  t561 = extract<23:16>(v6640)
  t562 = extract<15:8>(v6640)
  t563 = extract<63:56>(v7944)
  t564 = extract<55:48>(v7944)
  t565 = extract<47:40>(v7944)
  t566 = extract<39:32>(v7944)
  t567 = extract<31:24>(v7944)
  t568 = extract<23:16>(v7944)
  t569 = extract<15:8>(v7944)
  t570 = extract<63:56>(v7979)
  t571 = extract<55:48>(v7979)
  t572 = extract<47:40>(v7979)
  t573 = extract<39:32>(v7979)
  t574 = extract<31:24>(v7979)
  t575 = extract<23:16>(v7979)
  t576 = extract<15:8>(v7979)
  t577 = (v8070 - v8062)
  t578 = ((extract<31:0>(v8079) + 0xffffffff) + zext<?>(v8088))
  t579 = extract<31:0>(v7739)
  t580 = extract<63:56>(v8250)
  t581 = extract<55:48>(v8250)
  t582 = extract<47:40>(v8250)
  t583 = extract<39:32>(v8250)
  t584 = extract<31:24>(v8250)
  t585 = extract<23:16>(v8250)
  t586 = extract<15:8>(v8250)
  t587 = extract<63:56>(v8385)
  t588 = extract<55:48>(v8385)
  t589 = extract<47:40>(v8385)
  t590 = extract<39:32>(v8385)
  t591 = extract<31:24>(v8385)
  t592 = extract<23:16>(v8385)
  t593 = extract<15:8>(v8385)
  t594 = extract<63:56>(v8478)
  t595 = extract<55:48>(v8478)
  t596 = extract<47:40>(v8478)
  t597 = extract<39:32>(v8478)
  t598 = extract<31:24>(v8478)
  t599 = extract<23:16>(v8478)
  t600 = extract<15:8>(v8478)
  t601 = extract<63:56>(v8749)
  t602 = extract<55:48>(v8749)
  t603 = extract<47:40>(v8749)
  t604 = extract<39:32>(v8749)
  t605 = extract<31:24>(v8749)
  t606 = extract<23:16>(v8749)
  t607 = extract<15:8>(v8749)
  t608 = extract<63:56>(v8757)
  t609 = extract<55:48>(v8757)
  t610 = extract<47:40>(v8757)
  t611 = extract<39:32>(v8757)
  t612 = extract<31:24>(v8757)
  t613 = extract<23:16>(v8757)
  t614 = extract<15:8>(v8757)
  t615 = extract<63:56>(v8789)
  t616 = extract<55:48>(v8789)
  t617 = extract<47:40>(v8789)
  t618 = extract<39:32>(v8789)
  t619 = extract<31:24>(v8789)
  t620 = extract<23:16>(v8789)
  t621 = extract<15:8>(v8789)
  t622 = extract<63:56>(v8787)
  t623 = extract<55:48>(v8787)
  t624 = extract<47:40>(v8787)
  t625 = extract<39:32>(v8787)
  t626 = extract<31:24>(v8787)
  t627 = extract<23:16>(v8787)
  t628 = extract<15:8>(v8787)
  t629 = extract<7:0>(v8969)
  t630 = (0x2 * extract<7:0>(v8969))
  t631 = (0x3 * extract<7:0>(v8969))
  t632 = (0x4 * extract<7:0>(v8969))
  t633 = (0x5 * extract<7:0>(v8969))
  t634 = (0x6 * extract<7:0>(v8969))
  t635 = (0x7 * extract<7:0>(v8969))
  t636 = (0x8 * extract<7:0>(v8969))
  t637 = (0x9 * extract<7:0>(v8969))
  t638 = (0xa * extract<7:0>(v8969))
  t639 = (0xb * extract<7:0>(v8969))
  t640 = (0xc * extract<7:0>(v8969))
  t641 = (0xd * extract<7:0>(v8969))
  t642 = (0xe * extract<7:0>(v8969))
  t643 = (0xf * extract<7:0>(v8969))
  t644 = (0x10 * extract<7:0>(v8969))
  t645 = (0x11 * extract<7:0>(v8969))
  t646 = (0x12 * extract<7:0>(v8969))
  t647 = (0x13 * extract<7:0>(v8969))
  t648 = (0x14 * extract<7:0>(v8969))
  t649 = (0x15 * extract<7:0>(v8969))
  t650 = (0x16 * extract<7:0>(v8969))
  t651 = (0x17 * extract<7:0>(v8969))
  t652 = (0x18 * extract<7:0>(v8969))
  t653 = (0x19 * extract<7:0>(v8969))
  t654 = (0x1a * extract<7:0>(v8969))
  t655 = (0x1b * extract<7:0>(v8969))
  t656 = (0x1c * extract<7:0>(v8969))
  t657 = (0x1d * extract<7:0>(v8969))
  t658 = (0x1e * extract<7:0>(v8969))
  t659 = (0x1f * extract<7:0>(v8969))
  t660 = (0x20 * extract<7:0>(v8969))
  t661 = (0x21 * extract<7:0>(v8969))
  t662 = (0x22 * extract<7:0>(v8969))
  t663 = (0x23 * extract<7:0>(v8969))
  t664 = (0x24 * extract<7:0>(v8969))
  t665 = (0x25 * extract<7:0>(v8969))
  t666 = (0x26 * extract<7:0>(v8969))
  t667 = (0x27 * extract<7:0>(v8969))
  t668 = (0x28 * extract<7:0>(v8969))
  t669 = (0x29 * extract<7:0>(v8969))
  t670 = (0x2a * extract<7:0>(v8969))
  t671 = (0x2b * extract<7:0>(v8969))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141c332b4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14277ab29: mov rbp, rsp
    rbp = v2770;

    // 0x14277ab33: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14277ab3e: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x14277ab46: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x14277ab55: mov rax, rsi
    rax = v2809;

    // 0x14277ab58: mov r15, rsi
    r15 = v2809;

    // 0x14277ab5b: sub rax, r8
    rax = t1;

    // 0x14277aba8: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x14277abc5: imul rcx, rax
    rcx = v2815;

    // 0x14277abd6: mov rax, r13
    rax = v2913;

    // 0x14277abec: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x14277abf5: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x14277ac0a: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x14277ac16: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x14277ac22: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x14277ac2a: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14277ac39: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14277ac45: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x14277ac4d: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x14277ac59: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x14277ac68: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x14277ac74: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x14277ad17: mov r11, r8
    r11 = v3282;

    // 0x14277ad37: mov r15, r8
    r15 = v3311;

    // 0x14277ad57: mov r8, rcx
    r8 = v3340;

    // 0x14277ade4: mov r15, rbx
    r15 = v2881;

    // 0x14277ae43: imul rax, rdi
    rax = v3603;

    // 0x14277ae7b: mov rbx, r14
    rbx = v3042;

    // 0x14277ae87: mov rsi, qword ptr [rbp - 8]
    rsi = v2900;

    // 0x14277ae8f: sub rbx, r11
    rbx = v3688;

    // 0x14277aea9: add rax, r11
    rax = v3720;

    // 0x14277aeb4: add rax, r9
    rax = v3739;

    // 0x14277aec8: mov r8, rdx
    r8 = v2807;

    // 0x14277aeeb: imul r11, rdi
    r11 = v3811;

    // 0x14277aef2: mov rax, qword ptr [rbp - 0x10]
    rax = v3124;

    // 0x14277af09: mov rcx, r13
    rcx = v2913;

    // 0x14277af19: sub rcx, rbx
    rcx = v3881;

    // 0x14277af2c: add r9, rbx
    r9 = v3907;

    // 0x14277af40: add rax, r10
    rax = v3925;

    // 0x14277af54: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3029;

    // 0x14277af58: mov r11, rsi
    r11 = v3958;

    // 0x14277af5b: xor r11, r9
    r11 = t2;

    // 0x14277af5e: imul r11, r9
    r11 = t3;

    // 0x14277af62: mov rcx, r11
    rcx = v3969;

    // 0x14277af65: shr rcx, 0x3c
    rcx = t4;

    // 0x14277af69: mov r10, r11
    r10 = v3969;

    // 0x14277af6c: shr r10, 0x20
    r10 = t5;

    // 0x14277af70: shr r10, cl
    r10 = t6;

    // 0x14277af7d: mov r14, rsi
    r14 = v3958;

    // 0x14277af80: xor r14, rbx
    r14 = t7;

    // 0x14277af83: imul r14, rbx
    r14 = t8;

    // 0x14277af87: mov rcx, r14
    rcx = v4009;

    // 0x14277af8a: shr rcx, 0x3c
    rcx = t9;

    // 0x14277af95: mov r12, r14
    r12 = v4009;

    // 0x14277af98: shr r12, 0x20
    r12 = t10;

    // 0x14277af9c: shr r12, cl
    r12 = t11;

    // 0x14277af9f: xor r10, r11
    r10 = t12;

    // 0x14277afa2: imul r10, r9
    r10 = t13;

    // 0x14277afa6: xor r12, r14
    r12 = t14;

    // 0x14277afa9: imul r12, rbx
    r12 = t15;

    // 0x14277afad: xor r12, r10
    r12 = t16;

    // 0x14277afba: add rbx, r12
    rbx = t17;

    // 0x14277afc7: mov r11, rsi
    r11 = v3958;

    // 0x14277afca: xor r11, r9
    r11 = t18;

    // 0x14277afcd: imul r11, r9
    r11 = t19;

    // 0x14277afd1: mov rcx, r11
    rcx = v4099;

    // 0x14277afd4: shr rcx, 0x3c
    rcx = t20;

    // 0x14277afd8: mov r14, r11
    r14 = v4099;

    // 0x14277afdb: shr r14, 0x20
    r14 = t21;

    // 0x14277afdf: shr r14, cl
    r14 = t22;

    // 0x14277afe2: xor r14, r11
    r14 = t23;

    // 0x14277afe5: imul r14, r9
    r14 = t24;

    // 0x14277afe9: xor r14, r10
    r14 = t25;

    // 0x14277aff6: xor r11, r14
    r11 = t26;

    // 0x14277b003: mov r14, rsi
    r14 = v3958;

    // 0x14277b006: xor r14, r9
    r14 = t27;

    // 0x14277b009: imul r14, r9
    r14 = t28;

    // 0x14277b00d: mov rcx, r14
    rcx = v4166;

    // 0x14277b010: shr rcx, 0x3c
    rcx = t29;

    // 0x14277b014: mov r12, r14
    r12 = v4166;

    // 0x14277b017: shr r12, 0x20
    r12 = t30;

    // 0x14277b01b: shr r12, cl
    r12 = t31;

    // 0x14277b01e: xor r12, r14
    r12 = t32;

    // 0x14277b021: imul r12, r9
    r12 = t33;

    // 0x14277b025: xor r12, r10
    r12 = t34;

    // 0x14277b032: xor rcx, r12
    rcx = t35;

    // 0x14277b038: or rcx, r11
    rcx = t36;

    // 0x14277b03b: sete r9b
    r9 = t37;

    // 0x14277b049: mov r14, rsi
    r14 = v3958;

    // 0x14277b04c: xor r14, r11
    r14 = t38;

    // 0x14277b04f: imul r14, r11
    r14 = t39;

    // 0x14277b053: mov rcx, r14
    rcx = v4249;

    // 0x14277b056: shr rcx, 0x3c
    rcx = t40;

    // 0x14277b05a: mov r12, r14
    r12 = v4249;

    // 0x14277b05d: shr r12, 0x20
    r12 = t41;

    // 0x14277b061: shr r12, cl
    r12 = t42;

    // 0x14277b064: xor r12, r14
    r12 = t43;

    // 0x14277b067: imul r12, r11
    r12 = t44;

    // 0x14277b06b: xor r12, r10
    r12 = t45;

    // 0x14277b080: sete cl
    rcx = t46;

    // 0x14277b083: and ecx, r9d
    rcx = t47;

    // 0x14277b086: mov rdx, rcx
    rdx = v4311;

    // 0x14277b09a: mov r12, qword ptr [rbp - 0x28]
    r12 = v3057;

    // 0x14277b09e: mov r10, r12
    r10 = v4333;

    // 0x14277b0a1: xor r10, r9
    r10 = v4331;

    // 0x14277b0a8: mov rcx, r10
    rcx = v4344;

    // 0x14277b0af: mov r13, r10
    r13 = v4344;

    // 0x14277b0b6: shr r13, cl
    r13 = v4359;

    // 0x14277b0c3: mov r14, r12
    r14 = v4333;

    // 0x14277b0c6: mov r15, r12
    r15 = v4333;

    // 0x14277b0c9: xor r14, r11
    r14 = v4373;

    // 0x14277b0d0: mov rcx, r14
    rcx = v4386;

    // 0x14277b0d7: mov r12, r14
    r12 = v4386;

    // 0x14277b109: mov r11, r15
    r11 = v4377;

    // 0x14277b10c: xor r11, r9
    r11 = v4453;

    // 0x14277b113: mov rcx, r11
    rcx = v4464;

    // 0x14277b11a: mov r14, r11
    r14 = v4464;

    // 0x14277b13b: imul rbx, rdx
    rbx = t48;

    // 0x14277b152: sub r9, rbx
    r9 = t49;

    // 0x14277b155: imul r9, rax
    r9 = v4546;

    // 0x14277b16a: mov r14, r15
    r14 = v4377;

    // 0x14277b16d: xor r14, r11
    r14 = v4567;

    // 0x14277b174: mov rcx, r14
    rcx = v4578;

    // 0x14277b17b: mov r12, r14
    r12 = v4578;

    // 0x14277b1ae: mov r11, r15
    r11 = v4377;

    // 0x14277b1b1: xor r11, r10
    r11 = v4651;

    // 0x14277b1b8: mov rcx, r11
    rcx = v4662;

    // 0x14277b1bf: mov r14, r11
    r14 = v4662;

    // 0x14277b1dd: add r9, rbx
    r9 = t50;

    // 0x14277b1e0: sub r14, r9
    r14 = t51;

    // 0x14277b1ed: add r15, r14
    r15 = t52;

    // 0x14277b1f4: add r15, r9
    r15 = v4729;

    // 0x14277b201: mov r10, rsi
    r10 = v3958;

    // 0x14277b204: xor r10, r9
    r10 = t53;

    // 0x14277b207: imul r10, r9
    r10 = t54;

    // 0x14277b20b: mov rcx, r10
    rcx = v4778;

    // 0x14277b20e: shr rcx, 0x3c
    rcx = t55;

    // 0x14277b212: mov r13, r10
    r13 = v4778;

    // 0x14277b215: shr r13, 0x20
    r13 = t56;

    // 0x14277b219: shr r13, cl
    r13 = t57;

    // 0x14277b21c: xor r13, r10
    r13 = t58;

    // 0x14277b229: mov rbx, rsi
    rbx = v3958;

    // 0x14277b22c: xor rbx, r11
    rbx = t59;

    // 0x14277b22f: imul rbx, r11
    rbx = t60;

    // 0x14277b233: mov rcx, rbx
    rcx = v4825;

    // 0x14277b236: shr rcx, 0x3c
    rcx = t61;

    // 0x14277b23a: mov r10, rbx
    r10 = v4825;

    // 0x14277b23d: shr r10, 0x20
    r10 = t62;

    // 0x14277b241: shr r10, cl
    r10 = t63;

    // 0x14277b244: imul r13, r9
    r13 = t64;

    // 0x14277b248: xor r10, rbx
    r10 = t65;

    // 0x14277b24b: imul r10, r11
    r10 = t66;

    // 0x14277b24f: xor r10, r13
    r10 = t67;

    // 0x14277b25c: mov r11, rsi
    r11 = v3958;

    // 0x14277b25f: xor r11, r9
    r11 = t68;

    // 0x14277b262: imul r11, r9
    r11 = t69;

    // 0x14277b266: mov rcx, r11
    rcx = v4887;

    // 0x14277b269: shr rcx, 0x3c
    rcx = t70;

    // 0x14277b26d: mov rbx, r11
    rbx = v4887;

    // 0x14277b270: shr rbx, 0x20
    rbx = t71;

    // 0x14277b274: shr rbx, cl
    rbx = t72;

    // 0x14277b281: xor rcx, r10
    rcx = t73;

    // 0x14277b284: xor rbx, r11
    rbx = t74;

    // 0x14277b287: imul rbx, r9
    rbx = t75;

    // 0x14277b28b: xor rbx, r13
    rbx = t76;

    // 0x14277b298: xor r9, rbx
    r9 = t77;

    // 0x14277b29b: or r9, rcx
    r9 = t78;

    // 0x14277b2a8: mov r11, rsi
    r11 = v3958;

    // 0x14277b2ab: xor r11, r10
    r11 = t79;

    // 0x14277b2ae: imul r11, r10
    r11 = t80;

    // 0x14277b2b2: mov rcx, r11
    rcx = v4970;

    // 0x14277b2b5: shr rcx, 0x3c
    rcx = t81;

    // 0x14277b2b9: mov rbx, r11
    rbx = v4970;

    // 0x14277b2bc: shr rbx, 0x20
    rbx = t82;

    // 0x14277b2c0: shr rbx, cl
    rbx = t83;

    // 0x14277b2c3: xor rbx, r11
    rbx = t84;

    // 0x14277b2c6: imul rbx, r10
    rbx = t85;

    // 0x14277b2ca: xor rbx, r13
    rbx = t86;

    // 0x14277b2d7: xor rcx, rbx
    rcx = t87;

    // 0x14277b2da: mov r11, qword ptr [rbp - 8]
    r11 = v2900;

    // 0x14277b2e1: mov r14, r8
    r14 = v3783;

    // 0x14277b2f8: sub rbx, r15
    rbx = t88;

    // 0x14277b2fb: add rbx, 0x29893
    rbx = t89;

    // 0x14277b310: or rcx, r9
    rcx = t90;

    // 0x14277b313: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3003;

    // 0x14277b31e: mov rax, qword ptr [rbp - 0x50]
    rax = v3434;

    // 0x14277b326: mov r8, rsi
    r8 = v3958;

    // 0x14277b329: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3449;

    // 0x14277b331: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2805;

    // 0x14277b338: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3464;

    // 0x14277b343: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3085;

    // 0x14277b34a: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3479;

    // 0x14277b355: sete dl
    rdx = t91;

    // 0x14277b362: xor r8, rdi
    r8 = t92;

    // 0x14277b365: imul r8, rdi
    r8 = t93;

    // 0x14277b369: mov rcx, r8
    rcx = v5172;

    // 0x14277b36c: shr rcx, 0x3c
    rcx = t94;

    // 0x14277b370: mov rsi, r8
    rsi = v5172;

    // 0x14277b373: shr rsi, 0x20
    rsi = t95;

    // 0x14277b377: shr rsi, cl
    rsi = t96;

    // 0x14277b37a: mov rax, qword ptr [rbp - 0x20]
    rax = v3098;

    // 0x14277b37e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3494;

    // 0x14277b38d: xor rsi, r8
    rsi = t97;

    // 0x14277b390: imul rsi, rdi
    rsi = t98;

    // 0x14277b394: xor rsi, r13
    rsi = t99;

    // 0x14277b39b: mov rdi, rsi
    rdi = v5245;

    // 0x14277b39e: sub rdi, r15
    rdi = t100;

    // 0x14277b3a1: sub rdi, rbx
    rdi = v5265;

    // 0x14277b3ae: mov r12, qword ptr [rbp - 0x70]
    r12 = v2977;

    // 0x14277b3b2: mov r10, r12
    r10 = v5283;

    // 0x14277b3b5: xor r10, r9
    r10 = t101;

    // 0x14277b3b8: imul r10, r9
    r10 = t102;

    // 0x14277b3bc: mov rcx, r10
    rcx = v5294;

    // 0x14277b3bf: shr rcx, 0x3c
    rcx = t103;

    // 0x14277b3c3: mov r8, r10
    r8 = v5294;

    // 0x14277b3c6: shr r8, 0x20
    r8 = t104;

    // 0x14277b3ca: shr r8, cl
    r8 = t105;

    // 0x14277b3d7: add rsi, rdi
    rsi = t106;

    // 0x14277b3da: xor r8, r10
    r8 = t107;

    // 0x14277b3dd: imul r8, r9
    r8 = t108;

    // 0x14277b3eb: mov r10, r12
    r10 = v5283;

    // 0x14277b3ee: xor r10, r9
    r10 = t109;

    // 0x14277b3f1: imul r10, r9
    r10 = t110;

    // 0x14277b3f5: mov rcx, r10
    rcx = v5355;

    // 0x14277b3f8: shr rcx, 0x3c
    rcx = t111;

    // 0x14277b3fc: mov rdi, r10
    rdi = v5355;

    // 0x14277b3ff: shr rdi, 0x20
    rdi = t112;

    // 0x14277b403: shr rdi, cl
    rdi = t113;

    // 0x14277b406: xor rdi, r10
    rdi = t114;

    // 0x14277b409: imul rdi, r9
    rdi = t115;

    // 0x14277b40d: xor r8, rdi
    r8 = t116;

    // 0x14277b41a: mov r10, r12
    r10 = v5283;

    // 0x14277b41d: xor r10, r9
    r10 = t117;

    // 0x14277b420: imul r10, r9
    r10 = t118;

    // 0x14277b424: mov rcx, r10
    rcx = v5413;

    // 0x14277b427: shr rcx, 0x3c
    rcx = t119;

    // 0x14277b42b: mov r11, r10
    r11 = v5413;

    // 0x14277b42e: shr r11, 0x20
    r11 = t120;

    // 0x14277b432: shr r11, cl
    r11 = t121;

    // 0x14277b43f: xor rcx, r8
    rcx = t122;

    // 0x14277b442: xor r11, r10
    r11 = t123;

    // 0x14277b445: imul r11, r9
    r11 = t124;

    // 0x14277b449: xor r11, rdi
    r11 = t125;

    // 0x14277b456: xor r10, r11
    r10 = t126;

    // 0x14277b459: or r10, rcx
    r10 = t127;

    // 0x14277b466: mov r9, r12
    r9 = v5283;

    // 0x14277b469: xor r9, r8
    r9 = t128;

    // 0x14277b46c: imul r9, r8
    r9 = t129;

    // 0x14277b470: mov rcx, r9
    rcx = v5496;

    // 0x14277b473: shr rcx, 0x3c
    rcx = t130;

    // 0x14277b477: mov r11, r9
    r11 = v5496;

    // 0x14277b47a: shr r11, 0x20
    r11 = t131;

    // 0x14277b47e: shr r11, cl
    r11 = t132;

    // 0x14277b481: xor r11, r9
    r11 = t133;

    // 0x14277b484: imul r11, r8
    r11 = t134;

    // 0x14277b488: xor r11, rdi
    r11 = t135;

    // 0x14277b495: xor rcx, r11
    rcx = t136;

    // 0x14277b49f: mov rax, qword ptr [rbp - 0x38]
    rax = v3513;

    // 0x14277b4aa: add r8, r15
    r8 = v4759;

    // 0x14277b4b7: sub r9, r8
    r9 = t137;

    // 0x14277b4c8: or rcx, r10
    rcx = t138;

    // 0x14277b4cb: sete dl
    rdx = t139;

    // 0x14277b4d8: mov r11, r12
    r11 = v5283;

    // 0x14277b4db: xor r11, r10
    r11 = t140;

    // 0x14277b4de: imul r11, r10
    r11 = t141;

    // 0x14277b4e2: mov rcx, r11
    rcx = v5631;

    // 0x14277b4e5: shr rcx, 0x3c
    rcx = t142;

    // 0x14277b4e9: mov r14, r11
    r14 = v5631;

    // 0x14277b4ec: shr r14, 0x20
    r14 = t143;

    // 0x14277b4f0: shr r14, cl
    r14 = t144;

    // 0x14277b4f5: xor r14, r11
    r14 = t145;

    // 0x14277b4f8: imul r14, r10
    r14 = t146;

    // 0x14277b4fc: xor r14, rdi
    r14 = t147;

    // 0x14277b4ff: sub r14, r15
    r14 = t148;

    // 0x14277b502: sub r14, rbx
    r14 = v5685;

    // 0x14277b505: sub r14, rsi
    r14 = v5693;

    // 0x14277b508: sub r14, r9
    r14 = v5701;

    // 0x14277b515: add rax, r14
    rax = t149;

    // 0x14277b518: add r8, qword ptr [rbp - 0x98]
    r8 = t150;

    // 0x14277b51f: add r8, r9
    r8 = v5727;

    // 0x14277b52c: add rcx, r8
    rcx = t151;

    // 0x14277b533: mov r14, rdx
    r14 = v5660;

    // 0x14277b53a: add rcx, rax
    rcx = v5745;

    // 0x14277b546: mov r15, qword ptr [rbp - 0x60]
    r15 = v3029;

    // 0x14277b54a: mov eax, r15d
    rax = t152;

    // 0x14277b54d: and eax, ecx
    rax = t153;

    // 0x14277b54f: add eax, eax
    rax = t154;

    // 0x14277b551: lea ebx, [r15 + rcx]
    rbx = t155;

    // 0x14277b55a: and ebx, esi
    rbx = t156;

    // 0x14277b55c: neg eax
    rax = t157;

    // 0x14277b55e: lea edx, [r15 + rax]
    rdx = t158;

    // 0x14277b562: add edx, 0x3970967
    rdx = t159;

    // 0x14277b568: and edx, esi
    rdx = t160;

    // 0x14277b56a: mov rdi, r15
    rdi = v5791;

    // 0x14277b56d: shr rdi, 0x1c
    rdi = t161;

    // 0x14277b571: mov rsi, r15
    rsi = v5791;

    // 0x14277b574: shr rsi, 0x1b
    rsi = t162;

    // 0x14277b578: and esi, 0x661301a
    rsi = t163;

    // 0x14277b582: setb al
    rax = t164;

    // 0x14277b589: seta cl
    rcx = t165;

    // 0x14277b58c: add edi, eax
    rdi = t166;

    // 0x14277b594: lea r8d, [rdi + r9]
    r8 = t167;

    // 0x14277b598: mov ebx, r8d
    rbx = t167;

    // 0x14277b59b: sub r8d, esi
    r8 = t168;

    // 0x14277b59e: sub r8d, ecx
    r8 = t169;

    // 0x14277b5a1: mov r10d, r8d
    r10 = t169;

    // 0x14277b5a4: shl r8, 0x1c
    r8 = t170;

    // 0x14277b5a8: or rdx, r8
    rdx = t171;

    // 0x14277b5b1: and ebx, r8d
    rbx = t172;

    // 0x14277b5b4: and r10d, r8d
    r10 = t173;

    // 0x14277b5bd: mov r8, r15
    r8 = v5791;

    // 0x14277b5c0: shr r8, 0x38
    r8 = t174;

    // 0x14277b5c4: mov r11, r15
    r11 = v5791;

    // 0x14277b5c7: shr r11, 0x37
    r11 = t175;

    // 0x14277b5cb: and r11b, 0xfd
    r11 = t176;

    // 0x14277b5d2: setb r9b
    r9 = t177;

    // 0x14277b5dc: sete dil
    rdi = t178;

    // 0x14277b5e0: and al, dil
    rax = t179;

    // 0x14277b5e3: or al, r9b
    rax = t180;

    // 0x14277b5e9: seta bl
    rbx = t181;

    // 0x14277b5ec: or esi, ecx
    rsi = t182;

    // 0x14277b5ee: neg esi
    rsi = t183;

    // 0x14277b5f6: sete sil
    rsi = t184;

    // 0x14277b5fa: and cl, sil
    rcx = t185;

    // 0x14277b5fd: or cl, bl
    rcx = t186;

    // 0x14277b5ff: add cl, r11b
    rcx = t187;

    // 0x14277b602: add al, r8b
    rax = t188;

    // 0x14277b605: sub al, cl
    rax = t189;

    // 0x14277b607: add al, 0x7e
    rax = t190;

    // 0x14277b609: movzx eax, al
    rax = t191;

    // 0x14277b60c: shl rax, 0x38
    rax = t192;

    // 0x14277b61a: and rdx, rcx
    rdx = t193;

    // 0x14277b61d: or rdx, rax
    rdx = t194;

    // 0x14277b625: mov ebx, r15d
    rbx = t195;

    // 0x14277b628: and ebx, edi
    rbx = t196;

    // 0x14277b62a: mov eax, r15d
    rax = t197;

    // 0x14277b62d: and eax, 0x13970967
    rax = t198;

    // 0x14277b632: add eax, eax
    rax = t199;

    // 0x14277b634: lea r9d, [r15 + 0x53970967]
    r9 = t200;

    // 0x14277b63b: and r9d, edi
    r9 = t201;

    // 0x14277b63e: neg eax
    rax = t202;

    // 0x14277b640: add eax, r15d
    rax = t203;

    // 0x14277b643: add eax, 0x53970967
    rax = t204;

    // 0x14277b648: and eax, edi
    rax = t205;

    // 0x14277b64a: mov rcx, r15
    rcx = v5791;

    // 0x14277b64d: shr rcx, 0x1f
    rcx = t206;

    // 0x14277b651: mov esi, ecx
    rsi = t207;

    // 0x14277b653: and esi, edi
    rsi = t208;

    // 0x14277b65b: mov r8, r15
    r8 = v5791;

    // 0x14277b65e: shr r8, 0x1e
    r8 = t209;

    // 0x14277b662: and r8d, 0x7acc2603
    r8 = t210;

    // 0x14277b66e: seta dil
    rdi = t211;

    // 0x14277b675: adc ecx, 0x7d661301
    rcx = t212;

    // 0x14277b67b: mov r9d, ecx
    r9 = t212;

    // 0x14277b67e: sub r9d, r8d
    r9 = t213;

    // 0x14277b681: sub r9d, edi
    r9 = t214;

    // 0x14277b684: mov ebx, r9d
    rbx = t214;

    // 0x14277b687: shl r9, 0x1f
    r9 = t215;

    // 0x14277b68b: or rax, r9
    rax = t216;

    // 0x14277b68e: and ebx, r11d
    rbx = t217;

    // 0x14277b691: mov r10, r15
    r10 = v5791;

    // 0x14277b694: mov r9, r15
    r9 = v5791;

    // 0x14277b697: shr r9, 0x3e
    r9 = t218;

    // 0x14277b69b: shr r10, 0x3d
    r10 = t219;

    // 0x14277b69f: and ecx, r11d
    rcx = t220;

    // 0x14277b6a4: seta bl
    rbx = t221;

    // 0x14277b6a7: add r8d, edi
    r8 = t222;

    // 0x14277b6aa: neg r8d
    r8 = t223;

    // 0x14277b6b4: sete r8b
    r8 = t224;

    // 0x14277b6b8: and dil, r8b
    rdi = t225;

    // 0x14277b6bb: or dil, bl
    rdi = t226;

    // 0x14277b6be: add dil, r10b
    rdi = t227;

    // 0x14277b6c3: adc r9b, 0
    r9 = t228;

    // 0x14277b6c7: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3415;

    // 0x14277b6cb: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3509;

    // 0x14277b6da: sub r9b, dil
    r9 = t229;

    // 0x14277b6dd: inc r9b
    r9 = t230;

    // 0x14277b6e0: movzx ecx, r9b
    rcx = t231;

    // 0x14277b6e4: shl rcx, 0x3e
    rcx = t232;

    // 0x14277b6f2: and rax, rsi
    rax = t233;

    // 0x14277b6f5: or rax, rcx
    rax = t234;

    // 0x14277b6f8: sub rax, rdx
    rax = t235;

    // 0x14277b6fb: imul rax, qword ptr [rbp - 0x78]
    rax = v6508;

    // 0x14277b700: add rax, rdx
    rax = t236;

    // 0x14277b703: mov r15, r12
    r15 = v5283;

    // 0x14277b706: sub r15, rax
    r15 = t237;

    // 0x14277b709: mov rcx, r15
    rcx = v6530;

    // 0x14277b711: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3072;

    // 0x14277b715: sub rdx, rax
    rdx = t238;

    // 0x14277b718: add rax, rcx
    rax = v6520;

    // 0x14277b71b: sub rdx, rcx
    rdx = v6546;

    // 0x14277b71e: sub r15, rcx
    r15 = v6530;

    // 0x14277b721: mov rcx, rdx
    rcx = v6562;

    // 0x14277b729: add rax, rcx
    rax = v6554;

    // 0x14277b72c: sub r15, rcx
    r15 = v6570;

    // 0x14277b72f: or r14, qword ptr [rbp - 0x20]
    r14 = v5587;

    // 0x14277b737: or r14, qword ptr [rbp - 0x18]
    r14 = v5216;

    // 0x14277b743: add r15, rax
    r15 = v6584;

    // 0x14277b74b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3057;

    // 0x14277b74f: mov rcx, rdx
    rcx = v6650;

    // 0x14277b755: mov rdi, rdx
    rdi = v6650;

    // 0x14277b758: mov r12, rdx
    r12 = v6650;

    // 0x14277b769: mov r11, r9
    r11 = v6679;

    // 0x14277b77b: add r11, rax
    r11 = v6692;

    // 0x14277b785: mov rdx, r10
    rdx = v6715;

    // 0x14277b78c: add rdx, r11
    rdx = v6707;

    // 0x14277b792: mov r8, rdx
    r8 = v6728;

    // 0x14277b7bd: mov rsi, rdx
    rsi = v6728;

    // 0x14277b81a: mov rax, r12
    rax = v6663;

    // 0x14277b82d: mov rdi, r8
    rdi = v6745;

    // 0x14277b849: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3762;

    // 0x14277b850: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3937;

    // 0x14277b8c0: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3057;

    // 0x14277b8c4: mov rcx, rdi
    rcx = v7260;

    // 0x14277b8d5: mov rax, rcx
    rax = v7264;

    // 0x14277b8db: mov rsi, rax
    rsi = v7275;

    // 0x14277b904: add rax, rsi
    rax = v7280;

    // 0x14277b937: mov r9, rax
    r9 = v7318;

    // 0x14277b93e: mov r8, rax
    r8 = v7318;

    // 0x14277b97f: mov r11, rax
    r11 = v7318;

    // 0x14277b9a5: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x14277b9ac: mov r9, qword ptr [rbp - 8]
    r9 = v5770;

    // 0x14277b9fe: mov r9, qword ptr [rbp - 0x68]
    r9 = v5068;

    // 0x14277ba02: mov rax, r9
    rax = v7705;

    // 0x14277ba05: mov r8, qword ptr [rbp - 0x10]
    r8 = v4693;

    // 0x14277ba09: or rax, r8
    rax = v7709;

    // 0x14277ba0c: or rax, qword ptr [rbp - 0x48]
    rax = v6618;

    // 0x14277ba13: mov r15, qword ptr [rbp - 0x78]
    r15 = v4526;

    // 0x14277ba1b: mov r10, qword ptr [rbp - 0xf0]
    r10 = v2990;

    // 0x14277ba22: mov rdx, r10
    rdx = v7739;

    // 0x14277ba25: sub rdx, r14
    rdx = t239;

    // 0x14277ba28: sub rdx, rcx
    rdx = v7743;

    // 0x14277ba2f: add rdx, rcx
    rdx = v7735;

    // 0x14277ba32: add rdx, r14
    rdx = v7253;

    // 0x14277ba44: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3783;

    // 0x14277ba4e: mov r11, qword ptr [rbp - 0xe0]
    r11 = v2913;

    // 0x14277ba55: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3003;

    // 0x14277ba77: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3552;

    // 0x14277ba7e: or rdi, rdx
    rdi = v7837;

    // 0x14277ba81: or rdi, r9
    rdi = v7705;

    // 0x14277ba84: mov r13, qword ptr [rbp - 0x18]
    r13 = v5216;

    // 0x14277ba88: or rdi, r13
    rdi = v7860;

    // 0x14277ba8b: mov r9, qword ptr [rbp - 0x58]
    r9 = v6600;

    // 0x14277ba8f: or rdi, r9
    rdi = v7869;

    // 0x14277ba92: or rdi, r8
    rdi = v7709;

    // 0x14277ba99: mov r8, rdi
    r8 = v7885;

    // 0x14277baac: add rdi, r8
    rdi = v7901;

    // 0x14277bab4: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3016;

    // 0x14277babb: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3044;

    // 0x14277bac2: sub rdi, rsi
    rdi = t240;

    // 0x14277bac9: add rdi, rsi
    rdi = v7928;

    // 0x14277bad1: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2977;

    // 0x14277bad5: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3029;

    // 0x14277bad9: sub rsi, rdi
    rsi = t241;

    // 0x14277bae0: add rsi, rdi
    rsi = v7965;

    // 0x14277bb06: mov rsi, qword ptr [rbp - 0x118]
    rsi = v2851;

    // 0x14277bb0d: or rsi, rdx
    rsi = v8014;

    // 0x14277bb10: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5660;

    // 0x14277bb14: or rsi, rbx
    rsi = v8016;

    // 0x14277bb17: imul rsi, rdi
    rsi = v8006;

    // 0x14277bb1b: mov rdi, rsi
    rdi = v8032;

    // 0x14277bb46: mov r9, qword ptr [rbp - 0x110]
    r9 = v3111;

    // 0x14277bb4d: lea rdi, [r9 + rdx]
    rdi = t242;

    // 0x14277bb5b: and r8, rdi
    r8 = t243;

    // 0x14277bb5e: mov rdi, r9
    rdi = v8064;

    // 0x14277bb61: shr rdi, 0x29
    rdi = t244;

    // 0x14277bb68: adc edi, -1
    rdi = t245;

    // 0x14277bb73: shl rdi, 0x29
    rdi = t246;

    // 0x14277bb77: or rdi, r8
    rdi = t247;

    // 0x14277bb84: imul rdx, rdi
    rdx = t248;

    // 0x14277bb88: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3057;

    // 0x14277bb8c: sub rdx, rsi
    rdx = v8130;

    // 0x14277bb8f: mov r8, qword ptr [rbp - 0x20]
    r8 = v5587;

    // 0x14277bb97: sub rdi, rsi
    rdi = v8121;

    // 0x14277bb9a: add rsi, rdx
    rsi = v8146;

    // 0x14277bb9d: sub rdi, rdx
    rdi = v8150;

    // 0x14277bba4: add rdi, rsi
    rdi = v8158;

    // 0x14277bbaf: mov edx, r10d
    rdx = t249;

    // 0x14277bbbc: imul rsi, rdx
    rsi = t250;

    // 0x14277bbc0: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3085;

    // 0x14277bbc7: sub rsi, rdi
    rsi = t251;

    // 0x14277bbce: mov r10, r8
    r10 = v8144;

    // 0x14277bbd1: sub rdx, rdi
    rdx = t252;

    // 0x14277bbd4: add rdi, rsi
    rdi = v8206;

    // 0x14277bbd7: sub rdx, rsi
    rdx = v8222;

    // 0x14277bbde: add rdx, rdi
    rdx = v8230;

    // 0x14277bc13: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2805;

    // 0x14277bc1a: add rdi, rcx
    rdi = t253;

    // 0x14277bc1d: add rcx, r9
    rcx = t254;

    // 0x14277bc20: sub rdi, rdx
    rdi = t255;

    // 0x14277bc23: imul rsi, r15
    rsi = v8288;

    // 0x14277bc27: sub rcx, rdx
    rcx = t256;

    // 0x14277bc2a: sub rcx, rsi
    rcx = t257;

    // 0x14277bc31: or rax, r15
    rax = v7733;

    // 0x14277bc34: imul rax, rdi
    rax = v8324;

    // 0x14277bc48: add rax, rdi
    rax = t258;

    // 0x14277bc56: add rsi, rcx
    rsi = v8404;

    // 0x14277bc6b: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2792;

    // 0x14277bc83: add rcx, rax
    rcx = v8447;

    // 0x14277bc9b: add rax, qword ptr [rbp - 0x50]
    rax = t259;

    // 0x14277bca7: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4311;

    // 0x14277bcae: mov rax, r9
    rax = v8497;

    // 0x14277bcbb: imul r9, rcx
    r9 = t260;

    // 0x14277bcc9: add rcx, r9
    rcx = t261;

    // 0x14277bccc: imul rcx, r15
    rcx = v8509;

    // 0x14277bcd0: sub r9, rcx
    r9 = t262;

    // 0x14277bcdd: add rdx, r9
    rdx = t263;

    // 0x14277bcef: imul rax, rsi
    rax = t264;

    // 0x14277bcf3: sub r9, rdx
    r9 = v8521;

    // 0x14277bcf6: add rsi, r9
    rsi = t265;

    // 0x14277bcfe: sub r9, rsi
    r9 = v8549;

    // 0x14277bd0b: add rdi, r9
    rdi = t266;

    // 0x14277bd12: sub r9, rdi
    r9 = v8569;

    // 0x14277bd1f: add r8, r9
    r8 = t267;

    // 0x14277bd26: sub r9, r8
    r9 = v8591;

    // 0x14277bd29: mov r10, r9
    r10 = v8613;

    // 0x14277bd36: add r9, r10
    r9 = t268;

    // 0x14277bd3d: add rax, qword ptr [rbp - 0x108]
    rax = t269;

    // 0x14277bd44: add rax, rcx
    rax = t270;

    // 0x14277bd47: add rax, rdx
    rax = v8645;

    // 0x14277bd4a: add rax, rsi
    rax = v8653;

    // 0x14277bd4d: add rax, rdi
    rax = v8661;

    // 0x14277bd50: add rax, r8
    rax = v8669;

    // 0x14277bd53: add rax, r9
    rax = v8677;

    // 0x14277bd60: add rcx, rax
    rcx = t271;

    // 0x14277bd63: add rcx, qword ptr [rbp - 8]
    rcx = t272;

    // 0x14277bd6e: pop rbp
    rbp = v2057;

    // 0x1404262dd: mov rsp, r12
    rsp = v7578;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6640;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7771;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7909;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7944;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7979;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8178;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8250;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8385;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8412;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v8793;

    // 0x14001603c: mov rax, rcx
    rax = v8737;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v8737;

    // 0x140016056: imul r10, r9
    r10 = t273;

    // 0x14001605a: mov rbx, r10
    rbx = v8881;

    // 0x14001605d: shr rbx, 0x20
    rbx = t274;

    // 0x140016061: mov rcx, r10
    rcx = v8881;

    // 0x140016064: shr rcx, 0x3c
    rcx = t275;

    // 0x140016068: shr rbx, cl
    rbx = t276;

    // 0x14001606b: xor rbx, r10
    rbx = t277;

    // 0x14001606e: imul rbx, r9
    rbx = t278;

    // 0x140016072: xor rbx, rax
    rbx = t279;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t280;

    // 0x140016099: xor rdi, rax
    rdi = t281;

    // 0x14001609c: xor rdi, rcx
    rdi = t282;

    // 0x14001609f: imul rbx, rdx
    rbx = t283;

    // 0x1400160aa: sub rax, rbx
    rax = t284;

    // 0x1400160ad: mov rcx, rdi
    rcx = v8956;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t285;
    *(uint8_t*)0x7fff001fee4e = t286;
    *(uint8_t*)0x7fff001fee4d = t287;
    *(uint8_t*)0x7fff001fee4c = t288;
    *(uint8_t*)0x7fff001fee4b = t289;
    *(uint8_t*)0x7fff001fee4a = t290;
    *(uint8_t*)0x7fff001fee49 = t291;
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
    *(uint8_t*)0x7fff001fee77 = t292;
    *(uint8_t*)0x7fff001fee76 = t293;
    *(uint8_t*)0x7fff001fee75 = t294;
    *(uint8_t*)0x7fff001fee74 = t295;
    *(uint8_t*)0x7fff001fee73 = t296;
    *(uint8_t*)0x7fff001fee72 = t297;
    *(uint8_t*)0x7fff001fee71 = t298;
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
    *(uint8_t*)0x7fff001fee97 = t299;
    *(uint8_t*)0x7fff001fee96 = t300;
    *(uint8_t*)0x7fff001fee95 = t301;
    *(uint8_t*)0x7fff001fee94 = t302;
    *(uint8_t*)0x7fff001fee93 = t303;
    *(uint8_t*)0x7fff001fee92 = t304;
    *(uint8_t*)0x7fff001fee91 = t305;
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
    *(uint8_t*)0x7fff001feecf = t306;
    *(uint8_t*)0x7fff001feece = t307;
    *(uint8_t*)0x7fff001feecd = t308;
    *(uint8_t*)0x7fff001feecc = t309;
    *(uint8_t*)0x7fff001feecb = t310;
    *(uint8_t*)0x7fff001feeca = t311;
    *(uint8_t*)0x7fff001feec9 = t312;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t313;
    *(uint8_t*)0x7fff001fee26 = t314;
    *(uint8_t*)0x7fff001fee25 = t315;
    *(uint8_t*)0x7fff001fee24 = t316;
    *(uint8_t*)0x7fff001fee23 = t317;
    *(uint8_t*)0x7fff001fee22 = t318;
    *(uint8_t*)0x7fff001fee21 = t319;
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
    *(uint8_t*)0x7fff001fef2f = t320;
    *(uint8_t*)0x7fff001fef2e = t321;
    *(uint8_t*)0x7fff001fef2d = t322;
    *(uint8_t*)0x7fff001fef2c = t323;
    *(uint8_t*)0x7fff001fef2b = t324;
    *(uint8_t*)0x7fff001fef2a = t325;
    *(uint8_t*)0x7fff001fef29 = t326;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t327;
    *(uint8_t*)0x7fff001fef3e = t328;
    *(uint8_t*)0x7fff001fef3d = t329;
    *(uint8_t*)0x7fff001fef3c = t330;
    *(uint8_t*)0x7fff001fef3b = t331;
    *(uint8_t*)0x7fff001fef3a = t332;
    *(uint8_t*)0x7fff001fef39 = t333;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t334;
    *(uint8_t*)0x7fff001fef46 = t335;
    *(uint8_t*)0x7fff001fef45 = t336;
    *(uint8_t*)0x7fff001fef44 = t337;
    *(uint8_t*)0x7fff001fef43 = t338;
    *(uint8_t*)0x7fff001fef42 = t339;
    *(uint8_t*)0x7fff001fef41 = t340;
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
    *(uint8_t*)0x7fff001fef67 = t341;
    *(uint8_t*)0x7fff001fef66 = t342;
    *(uint8_t*)0x7fff001fef65 = t343;
    *(uint8_t*)0x7fff001fef64 = t344;
    *(uint8_t*)0x7fff001fef63 = t345;
    *(uint8_t*)0x7fff001fef62 = t346;
    *(uint8_t*)0x7fff001fef61 = t347;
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
    *(uint8_t*)0x7fff001fef97 = t348;
    *(uint8_t*)0x7fff001fef96 = t349;
    *(uint8_t*)0x7fff001fef95 = t350;
    *(uint8_t*)0x7fff001fef94 = t351;
    *(uint8_t*)0x7fff001fef93 = t352;
    *(uint8_t*)0x7fff001fef92 = t353;
    *(uint8_t*)0x7fff001fef91 = t354;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t355;
    *(uint8_t*)0x7fff001fef9e = t356;
    *(uint8_t*)0x7fff001fef9d = t357;
    *(uint8_t*)0x7fff001fef9c = t358;
    *(uint8_t*)0x7fff001fef9b = t359;
    *(uint8_t*)0x7fff001fef9a = t360;
    *(uint8_t*)0x7fff001fef99 = t361;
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
    *(uint8_t*)0x7fff001fefb7 = t362;
    *(uint8_t*)0x7fff001fefb6 = t363;
    *(uint8_t*)0x7fff001fefb5 = t364;
    *(uint8_t*)0x7fff001fefb4 = t365;
    *(uint8_t*)0x7fff001fefb3 = t366;
    *(uint8_t*)0x7fff001fefb2 = t367;
    *(uint8_t*)0x7fff001fefb1 = t368;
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

    // 0x140479afe: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141c332c5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141c332d6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14277ab28: push rbp
    *(uint8_t*)0x7fff001fee37 = t341;
    *(uint8_t*)0x7fff001fee36 = t342;
    *(uint8_t*)0x7fff001fee35 = t343;
    *(uint8_t*)0x7fff001fee34 = t344;
    *(uint8_t*)0x7fff001fee33 = t345;
    *(uint8_t*)0x7fff001fee32 = t346;
    *(uint8_t*)0x7fff001fee31 = t347;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14277ab37: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xb7;
    *(uint8_t*)0x7fff001fed9e = 0xef;
    *(uint8_t*)0x7fff001fed9d = 0x2d;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x92;
    *(uint8_t*)0x7fff001fed9a = 0x70;
    *(uint8_t*)0x7fff001fed99 = 0x3c;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x14277ab5e: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t369;
    *(uint8_t*)0x7fff001feda6 = t370;
    *(uint8_t*)0x7fff001feda5 = t371;
    *(uint8_t*)0x7fff001feda4 = t372;
    *(uint8_t*)0x7fff001feda3 = t373;
    *(uint8_t*)0x7fff001feda2 = t374;
    *(uint8_t*)0x7fff001feda1 = t375;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x14277ab71: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xd959b983fc04be9d;

    // 0x14277ab78: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2851;

    // 0x14277ab8b: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xd959b983fc04be9e;

    // 0x14277ab9d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xebd500b83a57c574;

    // 0x14277aba4: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2900;

    // 0x14277abba: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xebd500b83a57c573;

    // 0x14277abf1: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t376;
    *(uint8_t*)0x7fff001fedc6 = t377;
    *(uint8_t*)0x7fff001fedc5 = t378;
    *(uint8_t*)0x7fff001fedc4 = t379;
    *(uint8_t*)0x7fff001fedc3 = t380;
    *(uint8_t*)0x7fff001fedc2 = t381;
    *(uint8_t*)0x7fff001fedc1 = t382;
    *(uint64_t*)0x7fff001fedc0 = v2977;

    // 0x14277abfa: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t383;
    *(uint8_t*)0x7fff001fed46 = t384;
    *(uint8_t*)0x7fff001fed45 = t385;
    *(uint8_t*)0x7fff001fed44 = t386;
    *(uint8_t*)0x7fff001fed43 = t387;
    *(uint8_t*)0x7fff001fed42 = t388;
    *(uint8_t*)0x7fff001fed41 = t389;
    *(uint64_t*)0x7fff001fed40 = v2990;

    // 0x14277ac06: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x4;
    *(uint64_t*)0x7fff001fedb0 = v3003;

    // 0x14277ac0f: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t390;
    *(uint8_t*)0x7fff001fed3e = t391;
    *(uint8_t*)0x7fff001fed3d = t392;
    *(uint8_t*)0x7fff001fed3c = t393;
    *(uint8_t*)0x7fff001fed3b = t394;
    *(uint8_t*)0x7fff001fed3a = t395;
    *(uint8_t*)0x7fff001fed39 = t396;
    *(uint64_t*)0x7fff001fed38 = v3016;

    // 0x14277ac1e: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t397;
    *(uint8_t*)0x7fff001fedd6 = t398;
    *(uint8_t*)0x7fff001fedd5 = t399;
    *(uint8_t*)0x7fff001fedd4 = t400;
    *(uint8_t*)0x7fff001fedd3 = t401;
    *(uint8_t*)0x7fff001fedd2 = t402;
    *(uint8_t*)0x7fff001fedd1 = t403;
    *(uint64_t*)0x7fff001fedd0 = v3029;

    // 0x14277ac32: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t404;
    *(uint8_t*)0x7fff001fed36 = t405;
    *(uint8_t*)0x7fff001fed35 = t406;
    *(uint8_t*)0x7fff001fed34 = t407;
    *(uint8_t*)0x7fff001fed33 = t408;
    *(uint8_t*)0x7fff001fed32 = t409;
    *(uint8_t*)0x7fff001fed31 = t410;
    *(uint64_t*)0x7fff001fed30 = v3044;

    // 0x14277ac41: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3057;

    // 0x14277ac55: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t411;
    *(uint8_t*)0x7fff001fedde = t412;
    *(uint8_t*)0x7fff001feddd = t413;
    *(uint8_t*)0x7fff001feddc = t414;
    *(uint8_t*)0x7fff001feddb = t415;
    *(uint8_t*)0x7fff001fedda = t416;
    *(uint8_t*)0x7fff001fedd9 = t417;
    *(uint64_t*)0x7fff001fedd8 = v3072;

    // 0x14277ac61: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t418;
    *(uint8_t*)0x7fff001fedae = t419;
    *(uint8_t*)0x7fff001fedad = t420;
    *(uint8_t*)0x7fff001fedac = t421;
    *(uint8_t*)0x7fff001fedab = t422;
    *(uint8_t*)0x7fff001fedaa = t423;
    *(uint8_t*)0x7fff001feda9 = t424;
    *(uint64_t*)0x7fff001feda8 = v3085;

    // 0x14277ac70: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t425;
    *(uint8_t*)0x7fff001fee16 = t426;
    *(uint8_t*)0x7fff001fee15 = t427;
    *(uint8_t*)0x7fff001fee14 = t428;
    *(uint8_t*)0x7fff001fee13 = t429;
    *(uint8_t*)0x7fff001fee12 = t430;
    *(uint8_t*)0x7fff001fee11 = t431;
    *(uint64_t*)0x7fff001fee10 = v3098;

    // 0x14277ac7c: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t432;
    *(uint8_t*)0x7fff001fed26 = t433;
    *(uint8_t*)0x7fff001fed25 = t434;
    *(uint8_t*)0x7fff001fed24 = t435;
    *(uint8_t*)0x7fff001fed23 = t436;
    *(uint8_t*)0x7fff001fed22 = t437;
    *(uint8_t*)0x7fff001fed21 = t438;
    *(uint64_t*)0x7fff001fed20 = v3111;

    // 0x14277ac87: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3124;

    // 0x14277ac8f: mov qword ptr [rdi + r15], r11
    *(uint8_t*)0x7fff001fed97 = t411;
    *(uint8_t*)0x7fff001fed96 = t412;
    *(uint8_t*)0x7fff001fed95 = t413;
    *(uint8_t*)0x7fff001fed94 = t414;
    *(uint8_t*)0x7fff001fed93 = t415;
    *(uint8_t*)0x7fff001fed92 = t416;
    *(uint8_t*)0x7fff001fed91 = t417;
    *(uint64_t*)0x7fff001fed90 = v3072;

    // 0x14277acb4: mov qword ptr [r8 + r15], r10
    *(uint8_t*)0x7fff001fed97 = t390;
    *(uint8_t*)0x7fff001fed96 = t391;
    *(uint8_t*)0x7fff001fed95 = t392;
    *(uint8_t*)0x7fff001fed94 = t393;
    *(uint8_t*)0x7fff001fed93 = t394;
    *(uint8_t*)0x7fff001fed92 = t395;
    *(uint8_t*)0x7fff001fed91 = t396;
    *(uint64_t*)0x7fff001fed90 = v3016;

    // 0x14277acd9: mov qword ptr [r8 + r15], rsi
    *(uint8_t*)0x7fff001fed97 = t439;
    *(uint8_t*)0x7fff001fed96 = t440;
    *(uint8_t*)0x7fff001fed95 = t441;
    *(uint8_t*)0x7fff001fed94 = t442;
    *(uint8_t*)0x7fff001fed93 = t443;
    *(uint8_t*)0x7fff001fed92 = t444;
    *(uint8_t*)0x7fff001fed91 = t445;
    *(uint64_t*)0x7fff001fed90 = v3070;

    // 0x14277adae: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3415;

    // 0x14277adb6: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3434;

    // 0x14277adbe: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3449;

    // 0x14277adc6: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3464;

    // 0x14277add1: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3479;

    // 0x14277addc: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3494;

    // 0x14277ade7: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3509;

    // 0x14277ae05: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xdecaac7403676e7;

    // 0x14277ae0c: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3552;

    // 0x14277ae1f: cmp rdx, r11
    *(bytes<0>*)<sym> = 0xdecaac7403676e8;

    // 0x14277ae74: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v3042;

    // 0x14277aea2: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v2913;

    // 0x14277aeb0: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v3513;

    // 0x14277aeb7: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xcd;
    *(uint8_t*)0x7fff001fed6e = 0xa7;
    *(uint8_t*)0x7fff001fed6d = 0x5a;
    *(uint8_t*)0x7fff001fed6c = 0x66;
    *(uint8_t*)0x7fff001fed6b = 0xe0;
    *(uint8_t*)0x7fff001fed6a = 0xda;
    *(uint8_t*)0x7fff001fed69 = 0x38;
    *(uint64_t*)0x7fff001fed68 = v3762;

    // 0x14277af43: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x1;
    *(uint8_t*)0x7fff001fed71 = 0x60;
    *(uint64_t*)0x7fff001fed70 = v3937;

    // 0x14277af8e: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x14277b078: cmp r12, rcx
    *(bytes<0>*)<sym> = t446;

    // 0x14277b083: and ecx, r9d
    *(bytes<0>*)<sym> = t447;

    // 0x14277b089: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t448;
    *(uint8_t*)0x7fff001fed5e = t449;
    *(uint8_t*)0x7fff001fed5d = t450;
    *(uint8_t*)0x7fff001fed5c = t451;
    *(uint8_t*)0x7fff001fed5b = t452;
    *(uint8_t*)0x7fff001fed5a = t453;
    *(uint8_t*)0x7fff001fed59 = t454;
    *(uint64_t*)0x7fff001fed58 = v4311;

    // 0x14277b144: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4526;

    // 0x14277b19e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x49a83ae4220101bc;

    // 0x14277b1cf: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4693;

    // 0x14277b2e4: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0xb1;
    *(uint8_t*)0x7fff001fed7e = 0x6e;
    *(uint8_t*)0x7fff001fed7d = 0x9b;
    *(uint8_t*)0x7fff001fed7c = 0x11;
    *(uint8_t*)0x7fff001fed7b = 0xe9;
    *(uint8_t*)0x7fff001fed7a = 0xe5;
    *(uint8_t*)0x7fff001fed79 = 0x4a;
    *(uint64_t*)0x7fff001fed78 = v3783;

    // 0x14277b306: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5068;

    // 0x14277b322: mov qword ptr [rax + r12], rcx
    *(uint64_t*)0x7fff001fed90 = v5099;

    // 0x14277b32d: mov qword ptr [rcx + r12], rsi
    *(uint8_t*)0x7fff001fed97 = t455;
    *(uint8_t*)0x7fff001fed96 = t456;
    *(uint8_t*)0x7fff001fed95 = t457;
    *(uint8_t*)0x7fff001fed94 = t458;
    *(uint8_t*)0x7fff001fed93 = t459;
    *(uint8_t*)0x7fff001fed92 = t460;
    *(uint8_t*)0x7fff001fed91 = t461;
    *(uint64_t*)0x7fff001fed90 = v3958;

    // 0x14277b33f: mov qword ptr [rsi + r12], rcx
    *(uint8_t*)0x7fff001fed97 = t462;
    *(uint8_t*)0x7fff001fed96 = t463;
    *(uint8_t*)0x7fff001fed95 = t464;
    *(uint8_t*)0x7fff001fed94 = t465;
    *(uint8_t*)0x7fff001fed93 = t466;
    *(uint8_t*)0x7fff001fed92 = t467;
    *(uint8_t*)0x7fff001fed91 = t468;
    *(uint64_t*)0x7fff001fed90 = v5131;

    // 0x14277b351: mov qword ptr [rsi + r12], rcx
    *(uint8_t*)0x7fff001fed97 = t469;
    *(uint8_t*)0x7fff001fed96 = t470;
    *(uint8_t*)0x7fff001fed95 = t471;
    *(uint8_t*)0x7fff001fed94 = t472;
    *(uint8_t*)0x7fff001fed93 = t473;
    *(uint8_t*)0x7fff001fed92 = t474;
    *(uint8_t*)0x7fff001fed91 = t475;
    *(uint64_t*)0x7fff001fed90 = v5146;

    // 0x14277b382: mov qword ptr [rcx + r12], rax
    *(uint8_t*)0x7fff001fed97 = t476;
    *(uint8_t*)0x7fff001fed96 = t477;
    *(uint8_t*)0x7fff001fed95 = t478;
    *(uint8_t*)0x7fff001fed94 = t479;
    *(uint8_t*)0x7fff001fed93 = t480;
    *(uint8_t*)0x7fff001fed92 = t481;
    *(uint8_t*)0x7fff001fed91 = t482;
    *(uint64_t*)0x7fff001fed90 = v5201;

    // 0x14277b389: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5216;

    // 0x14277b397: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t483;
    *(uint8_t*)0x7fff001fede6 = t484;
    *(uint8_t*)0x7fff001fede5 = t485;
    *(uint8_t*)0x7fff001fede4 = t486;
    *(uint8_t*)0x7fff001fede3 = t487;
    *(uint8_t*)0x7fff001fede2 = t488;
    *(uint8_t*)0x7fff001fede1 = t489;
    *(uint64_t*)0x7fff001fede0 = v5245;

    // 0x14277b4be: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5587;

    // 0x14277b536: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5660;

    // 0x14277b53d: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t490;
    *(uint8_t*)0x7fff001fee2e = t491;
    *(uint8_t*)0x7fff001fee2d = t492;
    *(uint8_t*)0x7fff001fee2c = t493;
    *(uint8_t*)0x7fff001fee2b = t494;
    *(uint8_t*)0x7fff001fee2a = t495;
    *(uint8_t*)0x7fff001fee29 = t496;
    *(uint64_t*)0x7fff001fee28 = v5770;

    // 0x14277b54a: mov eax, r15d
    *(bytes<0>*)<sym> = t497;

    // 0x14277b54d: and eax, ecx
    *(bytes<0>*)<sym> = t498;

    // 0x14277b54f: add eax, eax
    *(bytes<0>*)<sym> = t499;

    // 0x14277b551: lea ebx, [r15 + rcx]
    *(bytes<0>*)<sym> = t500;

    // 0x14277b55a: and ebx, esi
    *(bytes<0>*)<sym> = t501;

    // 0x14277b55c: neg eax
    *(bytes<0>*)<sym> = t502;

    // 0x14277b55e: lea edx, [r15 + rax]
    *(bytes<0>*)<sym> = t503;

    // 0x14277b562: add edx, 0x3970967
    *(bytes<0>*)<sym> = t504;

    // 0x14277b568: and edx, esi
    *(bytes<0>*)<sym> = t505;

    // 0x14277b578: and esi, 0x661301a
    *(bytes<0>*)<sym> = t506;

    // 0x14277b580: cmp ebx, ecx
    *(bytes<0>*)<sym> = t507;

    // 0x14277b587: cmp edx, ebx
    *(bytes<0>*)<sym> = t508;

    // 0x14277b58c: add edi, eax
    *(bytes<0>*)<sym> = t509;

    // 0x14277b594: lea r8d, [rdi + r9]
    *(bytes<0>*)<sym> = t510;

    // 0x14277b59b: sub r8d, esi
    *(bytes<0>*)<sym> = t511;

    // 0x14277b59e: sub r8d, ecx
    *(bytes<0>*)<sym> = t512;

    // 0x14277b5b1: and ebx, r8d
    *(bytes<0>*)<sym> = t513;

    // 0x14277b5b4: and r10d, r8d
    *(bytes<0>*)<sym> = t514;

    // 0x14277b5cf: cmp ebx, r9d
    *(bytes<0>*)<sym> = t515;

    // 0x14277b5d6: test edi, 0xfffffff
    *(bytes<0>*)<sym> = t516;

    // 0x14277b5e6: cmp r10d, ebx
    *(bytes<0>*)<sym> = t517;

    // 0x14277b5ec: or esi, ecx
    *(bytes<0>*)<sym> = t518;

    // 0x14277b5ee: neg esi
    *(bytes<0>*)<sym> = t519;

    // 0x14277b5f0: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t520;

    // 0x14277b609: movzx eax, al
    *(bytes<0>*)<sym> = t521;
    *(bytes<0>*)<sym> = t522;

    // 0x14277b625: mov ebx, r15d
    *(bytes<0>*)<sym> = t497;

    // 0x14277b628: and ebx, edi
    *(bytes<0>*)<sym> = t523;

    // 0x14277b62a: mov eax, r15d
    *(bytes<0>*)<sym> = t497;

    // 0x14277b62d: and eax, 0x13970967
    *(bytes<0>*)<sym> = t524;

    // 0x14277b632: add eax, eax
    *(bytes<0>*)<sym> = t525;

    // 0x14277b634: lea r9d, [r15 + 0x53970967]
    *(bytes<0>*)<sym> = t526;

    // 0x14277b63b: and r9d, edi
    *(bytes<0>*)<sym> = t527;

    // 0x14277b63e: neg eax
    *(bytes<0>*)<sym> = t528;

    // 0x14277b640: add eax, r15d
    *(bytes<0>*)<sym> = t529;

    // 0x14277b643: add eax, 0x53970967
    *(bytes<0>*)<sym> = t530;

    // 0x14277b648: and eax, edi
    *(bytes<0>*)<sym> = t531;

    // 0x14277b651: mov esi, ecx
    *(bytes<0>*)<sym> = t532;

    // 0x14277b653: and esi, edi
    *(bytes<0>*)<sym> = t533;

    // 0x14277b662: and r8d, 0x7acc2603
    *(bytes<0>*)<sym> = t534;

    // 0x14277b66b: cmp eax, r9d
    *(bytes<0>*)<sym> = t535;

    // 0x14277b672: cmp r9d, ebx
    *(bytes<0>*)<sym> = t536;

    // 0x14277b675: adc ecx, 0x7d661301
    *(bytes<0>*)<sym> = t537;

    // 0x14277b67e: sub r9d, r8d
    *(bytes<0>*)<sym> = t538;

    // 0x14277b681: sub r9d, edi
    *(bytes<0>*)<sym> = t539;

    // 0x14277b68e: and ebx, r11d
    *(bytes<0>*)<sym> = t540;

    // 0x14277b69f: and ecx, r11d
    *(bytes<0>*)<sym> = t541;

    // 0x14277b6a2: cmp ebx, ecx
    *(bytes<0>*)<sym> = t542;

    // 0x14277b6a7: add r8d, edi
    *(bytes<0>*)<sym> = t543;

    // 0x14277b6aa: neg r8d
    *(bytes<0>*)<sym> = t544;

    // 0x14277b6ad: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t545;

    // 0x14277b6c1: cmp ecx, esi
    *(bytes<0>*)<sym> = t546;

    // 0x14277b6d6: mov qword ptr [rsi + r8], rcx
    *(uint8_t*)0x7fff001fed97 = 0xac;
    *(uint8_t*)0x7fff001fed96 = 0x1f;
    *(uint8_t*)0x7fff001fed95 = 0x61;
    *(uint8_t*)0x7fff001fed94 = 0x20;
    *(uint8_t*)0x7fff001fed93 = 0xfb;
    *(uint8_t*)0x7fff001fed92 = 0x14;
    *(uint8_t*)0x7fff001fed91 = 0x56;
    *(uint64_t*)0x7fff001fed90 = v6449;

    // 0x14277b6e0: movzx ecx, r9b
    *(bytes<0>*)<sym> = t547;
    *(bytes<0>*)<sym> = t548;

    // 0x14277b733: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6600;

    // 0x14277b73b: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6618;

    // 0x14277b777: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6692;

    // 0x14277b7c9: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x14277b7d8: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14277b7de: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x2efe44c;

    // 0x14277b837: cmp qword ptr [rbp - 0x30], r11
    *(bytes<0>*)<sym> = v6692;

    // 0x14277b857: mov qword ptr [r10 + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v7058;

    // 0x14277b860: cmp r11, r8
    *(bytes<0>*)<sym> = v6736;

    // 0x14277b87e: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14277b887: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14277b89a: cmp esi, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x6144b5f;

    // 0x14277b94e: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14277b956: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14277b98a: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14277b991: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14277b9a2: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14277b9b0: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t549;
    *(uint8_t*)0x7fff001fee46 = t550;
    *(uint8_t*)0x7fff001fee45 = t551;
    *(uint8_t*)0x7fff001fee44 = t552;
    *(uint8_t*)0x7fff001fee43 = t553;
    *(uint8_t*)0x7fff001fee42 = t554;
    *(uint8_t*)0x7fff001fee41 = t555;
    *(uint64_t*)0x7fff001fee40 = v7580;

    // 0x14277b9b4: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t556;
    *(uint8_t*)0x7fff001fee4e = t557;
    *(uint8_t*)0x7fff001fee4d = t558;
    *(uint8_t*)0x7fff001fee4c = t559;
    *(uint8_t*)0x7fff001fee4b = t560;
    *(uint8_t*)0x7fff001fee4a = t561;
    *(uint8_t*)0x7fff001fee49 = t562;
    *(uint64_t*)0x7fff001fee48 = v6640;

    // 0x14277b9c9: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14277ba35: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0x71;
    *(uint8_t*)0x7fff001fee76 = 0x61;
    *(uint8_t*)0x7fff001fee75 = 0x44;
    *(uint8_t*)0x7fff001fee74 = 0xb5;
    *(uint8_t*)0x7fff001fee73 = 0xf2;
    *(uint8_t*)0x7fff001fee72 = 0xef;
    *(uint8_t*)0x7fff001fee71 = 0xe4;
    *(uint64_t*)0x7fff001fee70 = v7771;

    // 0x14277baaf: mov qword ptr [r12 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x7f;
    *(uint8_t*)0x7fff001fee8c = 0xff;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x1f;
    *(uint8_t*)0x7fff001fee89 = 0xf0;
    *(uint64_t*)0x7fff001fee88 = v7909;

    // 0x14277bacc: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t563;
    *(uint8_t*)0x7fff001fee96 = t564;
    *(uint8_t*)0x7fff001fee95 = t565;
    *(uint8_t*)0x7fff001fee94 = t566;
    *(uint8_t*)0x7fff001fee93 = t567;
    *(uint8_t*)0x7fff001fee92 = t568;
    *(uint8_t*)0x7fff001fee91 = t569;
    *(uint64_t*)0x7fff001fee90 = v7944;

    // 0x14277bae3: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t570;
    *(uint8_t*)0x7fff001feece = t571;
    *(uint8_t*)0x7fff001feecd = t572;
    *(uint8_t*)0x7fff001feecc = t573;
    *(uint8_t*)0x7fff001feecb = t574;
    *(uint8_t*)0x7fff001feeca = t575;
    *(uint8_t*)0x7fff001feec9 = t576;
    *(uint64_t*)0x7fff001feec8 = v7979;

    // 0x14277bb65: cmp r8, rdx
    *(bytes<0>*)<sym> = t577;

    // 0x14277bb68: adc edi, -1
    *(bytes<0>*)<sym> = t578;

    // 0x14277bb6b: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8054;

    // 0x14277bba7: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8178;

    // 0x14277bbaf: mov edx, r10d
    *(bytes<0>*)<sym> = t579;

    // 0x14277bbe1: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t580;
    *(uint8_t*)0x7fff001fef66 = t581;
    *(uint8_t*)0x7fff001fef65 = t582;
    *(uint8_t*)0x7fff001fef64 = t583;
    *(uint8_t*)0x7fff001fef63 = t584;
    *(uint8_t*)0x7fff001fef62 = t585;
    *(uint8_t*)0x7fff001fef61 = t586;
    *(uint64_t*)0x7fff001fef60 = v8250;

    // 0x14277bc4b: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t587;
    *(uint8_t*)0x7fff001fef9e = t588;
    *(uint8_t*)0x7fff001fef9d = t589;
    *(uint8_t*)0x7fff001fef9c = t590;
    *(uint8_t*)0x7fff001fef9b = t591;
    *(uint8_t*)0x7fff001fef9a = t592;
    *(uint8_t*)0x7fff001fef99 = t593;
    *(uint64_t*)0x7fff001fef98 = v8385;

    // 0x14277bc59: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint64_t*)0x7fff001fefb0 = v8412;

    // 0x14277bc86: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8449;

    // 0x14277bc9f: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t594;
    *(uint8_t*)0x7fff001fefe6 = t595;
    *(uint8_t*)0x7fff001fefe5 = t596;
    *(uint8_t*)0x7fff001fefe4 = t597;
    *(uint8_t*)0x7fff001fefe3 = t598;
    *(uint8_t*)0x7fff001fefe2 = t599;
    *(uint8_t*)0x7fff001fefe1 = t600;
    *(uint64_t*)0x7fff001fefe0 = v8478;

    // 0x1404262e0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x62;
    *(uint64_t*)0x7fff001fee38 = 0x1404262e5;

    // 0x1404262ed: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x62;
    *(uint64_t*)0x7fff001feff8 = 0x1404262f1;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t601;
    *(uint8_t*)0x7fff001feff6 = t602;
    *(uint8_t*)0x7fff001feff5 = t603;
    *(uint8_t*)0x7fff001feff4 = t604;
    *(uint8_t*)0x7fff001feff3 = t605;
    *(uint8_t*)0x7fff001feff2 = t606;
    *(uint8_t*)0x7fff001feff1 = t607;
    *(uint64_t*)0x7fff001feff0 = v8749;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t608;
    *(uint8_t*)0x7fff001fefee = t609;
    *(uint8_t*)0x7fff001fefed = t610;
    *(uint8_t*)0x7fff001fefec = t611;
    *(uint8_t*)0x7fff001fefeb = t612;
    *(uint8_t*)0x7fff001fefea = t613;
    *(uint8_t*)0x7fff001fefe9 = t614;
    *(uint64_t*)0x7fff001fefe8 = v8757;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t615;
    *(uint8_t*)0x7fff001fefe6 = t616;
    *(uint8_t*)0x7fff001fefe5 = t617;
    *(uint8_t*)0x7fff001fefe4 = t618;
    *(uint8_t*)0x7fff001fefe3 = t619;
    *(uint8_t*)0x7fff001fefe2 = t620;
    *(uint8_t*)0x7fff001fefe1 = t621;
    *(uint64_t*)0x7fff001fefe0 = v8789;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t622;
    *(uint8_t*)0x7fff001fefde = t623;
    *(uint8_t*)0x7fff001fefdd = t624;
    *(uint8_t*)0x7fff001fefdc = t625;
    *(uint8_t*)0x7fff001fefdb = t626;
    *(uint8_t*)0x7fff001fefda = t627;
    *(uint8_t*)0x7fff001fefd9 = t628;
    *(uint64_t*)0x7fff001fefd8 = v8787;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff067 = 0x71;
    *(uint8_t*)0x7fff001ff066 = 0x61;
    *(uint8_t*)0x7fff001ff065 = 0x44;
    *(uint8_t*)0x7fff001ff064 = 0xb5;
    *(uint8_t*)0x7fff001ff063 = 0xf2;
    *(uint8_t*)0x7fff001ff062 = 0xef;
    *(uint8_t*)0x7fff001ff061 = 0xe4;
    *(uint64_t*)0x7fff001ff060 = v8743;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0x274a9e43c5bb733a: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t629;
    *(uint8_t*)0x274a9e43c5bb733a = t629;

    // 0x274a9e43c5bb733c: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t630;
    *(uint8_t*)0x274a9e43c5bb733a = t630;

    // 0x274a9e43c5bb733e: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t631;
    *(uint8_t*)0x274a9e43c5bb733a = t631;

    // 0x274a9e43c5bb7340: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t632;
    *(uint8_t*)0x274a9e43c5bb733a = t632;

    // 0x274a9e43c5bb7342: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t633;
    *(uint8_t*)0x274a9e43c5bb733a = t633;

    // 0x274a9e43c5bb7344: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t634;
    *(uint8_t*)0x274a9e43c5bb733a = t634;

    // 0x274a9e43c5bb7346: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t635;
    *(uint8_t*)0x274a9e43c5bb733a = t635;

    // 0x274a9e43c5bb7348: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t636;
    *(uint8_t*)0x274a9e43c5bb733a = t636;

    // 0x274a9e43c5bb734a: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t637;
    *(uint8_t*)0x274a9e43c5bb733a = t637;

    // 0x274a9e43c5bb734c: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t638;
    *(uint8_t*)0x274a9e43c5bb733a = t638;

    // 0x274a9e43c5bb734e: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t639;
    *(uint8_t*)0x274a9e43c5bb733a = t639;

    // 0x274a9e43c5bb7350: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t640;
    *(uint8_t*)0x274a9e43c5bb733a = t640;

    // 0x274a9e43c5bb7352: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t641;
    *(uint8_t*)0x274a9e43c5bb733a = t641;

    // 0x274a9e43c5bb7354: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t642;
    *(uint8_t*)0x274a9e43c5bb733a = t642;

    // 0x274a9e43c5bb7356: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t643;
    *(uint8_t*)0x274a9e43c5bb733a = t643;

    // 0x274a9e43c5bb7358: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t644;
    *(uint8_t*)0x274a9e43c5bb733a = t644;

    // 0x274a9e43c5bb735a: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t645;
    *(uint8_t*)0x274a9e43c5bb733a = t645;

    // 0x274a9e43c5bb735c: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t646;
    *(uint8_t*)0x274a9e43c5bb733a = t646;

    // 0x274a9e43c5bb735e: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t647;
    *(uint8_t*)0x274a9e43c5bb733a = t647;

    // 0x274a9e43c5bb7360: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t648;
    *(uint8_t*)0x274a9e43c5bb733a = t648;

    // 0x274a9e43c5bb7362: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t649;
    *(uint8_t*)0x274a9e43c5bb733a = t649;

    // 0x274a9e43c5bb7364: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t650;
    *(uint8_t*)0x274a9e43c5bb733a = t650;

    // 0x274a9e43c5bb7366: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t651;
    *(uint8_t*)0x274a9e43c5bb733a = t651;

    // 0x274a9e43c5bb7368: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t652;
    *(uint8_t*)0x274a9e43c5bb733a = t652;

    // 0x274a9e43c5bb736a: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t653;
    *(uint8_t*)0x274a9e43c5bb733a = t653;

    // 0x274a9e43c5bb736c: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t654;
    *(uint8_t*)0x274a9e43c5bb733a = t654;

    // 0x274a9e43c5bb736e: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t655;
    *(uint8_t*)0x274a9e43c5bb733a = t655;

    // 0x274a9e43c5bb7370: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t656;
    *(uint8_t*)0x274a9e43c5bb733a = t656;

    // 0x274a9e43c5bb7372: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t657;
    *(uint8_t*)0x274a9e43c5bb733a = t657;

    // 0x274a9e43c5bb7374: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t658;
    *(uint8_t*)0x274a9e43c5bb733a = t658;

    // 0x274a9e43c5bb7376: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t659;
    *(uint8_t*)0x274a9e43c5bb733a = t659;

    // 0x274a9e43c5bb7378: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t660;
    *(uint8_t*)0x274a9e43c5bb733a = t660;

    // 0x274a9e43c5bb737a: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t661;
    *(uint8_t*)0x274a9e43c5bb733a = t661;

    // 0x274a9e43c5bb737c: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t662;
    *(uint8_t*)0x274a9e43c5bb733a = t662;

    // 0x274a9e43c5bb737e: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t663;
    *(uint8_t*)0x274a9e43c5bb733a = t663;

    // 0x274a9e43c5bb7380: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t664;
    *(uint8_t*)0x274a9e43c5bb733a = t664;

    // 0x274a9e43c5bb7382: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t665;
    *(uint8_t*)0x274a9e43c5bb733a = t665;

    // 0x274a9e43c5bb7384: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t666;
    *(uint8_t*)0x274a9e43c5bb733a = t666;

    // 0x274a9e43c5bb7386: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t667;
    *(uint8_t*)0x274a9e43c5bb733a = t667;

    // 0x274a9e43c5bb7388: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t668;
    *(uint8_t*)0x274a9e43c5bb733a = t668;

    // 0x274a9e43c5bb738a: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t669;
    *(uint8_t*)0x274a9e43c5bb733a = t669;

    // 0x274a9e43c5bb738c: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t670;
    *(uint8_t*)0x274a9e43c5bb733a = t670;

    // 0x274a9e43c5bb738e: add byte ptr [rax], al
    *(uint8_t*)0x274a9e43c5bb733a = t671;
    *(uint8_t*)0x274a9e43c5bb733a = t671;
```
