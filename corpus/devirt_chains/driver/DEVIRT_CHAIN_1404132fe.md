# Devirtualized pseudocode — chain driver_1404132fe

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404132fe` |
| seed | `0xd6c1539f26456cde` |
| insns_emulated | `4000` |
| expected_insns | `1136` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x15e4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1064 |
| raw mem_writes | 6836 |
| stmts after lifting | 7900 |
| constant-only writes before fold | 6837 |
| constant-only writes after fold  | 6837 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 6266 |
| CSE duplicate RHS avoided | 30 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x15e6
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
   t97 = zext<?>(v5216)
   t98 = (v5194 ^ v5172)
   t99 = (v5235 * v5163)
  t100 = (v5242 ^ v4854)
  t101 = (v5264 - v4759)
  t102 = (v5266 - v5081)
  t103 = (v5286 ^ v5282)
  t104 = (v5288 * v5282)
  t105 = (v5299 >> 0x3c)
  t106 = (v5308 >> 0x20)
  t107 = (v5310 >> (zext<64>(extract<7:0>(v5301)) & 0x3f))
  t108 = (v5324 + v5274)
  t109 = (v5317 ^ v5295)
  t110 = (v5334 * v5282)
  t111 = (v5347 ^ v5345)
  t112 = (v5349 * v5345)
  t113 = (v5360 >> 0x3c)
  t114 = (v5369 >> 0x20)
  t115 = (v5371 >> (zext<64>(extract<7:0>(v5362)) & 0x3f))
  t116 = (v5378 ^ v5356)
  t117 = (v5385 * v5345)
  t118 = (v5341 ^ v5392)
  t119 = (v5405 ^ v5403)
  t120 = (v5407 * v5403)
  t121 = (v5418 >> 0x3c)
  t122 = (v5427 >> 0x20)
  t123 = (v5429 >> (zext<64>(extract<7:0>(v5420)) & 0x3f))
  t124 = (v5443 ^ v5396)
  t125 = (v5436 ^ v5414)
  t126 = (v5452 * v5403)
  t127 = (v5459 ^ v5392)
  t128 = (v5470 ^ v5463)
  t129 = (v5472 | v5445)
  t130 = (v5488 ^ v5486)
  t131 = (v5490 * v5486)
  t132 = (v5501 >> 0x3c)
  t133 = (v5510 >> 0x20)
  t134 = (v5512 >> (zext<64>(extract<7:0>(v5503)) & 0x3f))
  t135 = (v5519 ^ v5497)
  t136 = (v5526 * v5486)
  t137 = (v5533 ^ v5392)
  t138 = (v5544 ^ v5537)
  t139 = (v5326 * v5217)
  t140 = (v5081 + v5553)
  t141 = (v5568 + v4759)
  t142 = (v5578 - v5570)
  t143 = (v5546 | v5479)
  t144 = concat(0x0, ((v5617 == 1) ? 0x1 : 0x0))
  t145 = (v5623 ^ v5621)
  t146 = (v5625 * v5621)
  t147 = (v5636 >> 0x3c)
  t148 = (v5645 >> 0x20)
  t149 = (v5647 >> (zext<64>(extract<7:0>(v5638)) & 0x3f))
  t150 = (v5654 ^ v5632)
  t151 = (v5668 * v5621)
  t152 = (v5675 ^ v5392)
  t153 = (v5679 - v4759)
  t154 = (v5686 - v5081)
  t155 = (v5694 - v5553)
  t156 = (v5718 + v5710)
  t157 = (v5570 + v2792)
  t158 = (v5744 + v5736)
  t159 = zext<?>(v5794)
  t160 = zext<?>(v5797)
  t161 = zext<?>(v5805)
  t162 = zext<?>(v5814)
  t163 = zext<?>(v5819)
  t164 = zext<?>(v5827)
  t165 = zext<?>(v5836)
  t166 = zext<?>(v5839)
  t167 = zext<?>(v5848)
  t168 = (v5856 >> 0x1c)
  t169 = (v5865 >> 0x1b)
  t170 = zext<?>(v5874)
  t171 = concat(0x0, ((v5891 == 1) ? 0x1 : 0x0))
  t172 = concat(0x0, (((~(v5908) & ~(v5912)) == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v5916)
  t174 = zext<?>(v5927)
  t175 = zext<?>(v5932)
  t176 = zext<?>(v5941)
  t177 = (v5942 << 0x1c)
  t178 = (v5849 | v5952)
  t179 = zext<?>(v5968)
  t180 = zext<?>(v5976)
  t181 = (v5986 >> 0x38)
  t182 = (v5995 >> 0x37)
  t183 = concat(extract<63:8>(v5997), (extract<7:0>(v5997) & 0xfd))
  t184 = concat(0xb3098, ((v6013 == 1) ? 0x1 : 0x0))
  t185 = concat(extract<63:8>(v5917), ((v6026 == 1) ? 0x1 : 0x0))
  t186 = concat(0x0, (((v5891 == 1) ? 0x1 : 0x0) & ((v6026 == 1) ? 0x1 : 0x0)))
  t187 = concat(0x0, ((((v5891 == 1) ? 0x1 : 0x0) & ((v6026 == 1) ? 0x1 : 0x0)) | ((v6013 == 1) ? 0x1 : 0x0)))
  t188 = concat(extract<63:8>(v5969), (((~(v6046) & ~(v6050)) == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v6054)
  t190 = zext<?>(v6062)
  t191 = concat(extract<63:8>(v6063), ((v6076 == 1) ? 0x1 : 0x0))
  t192 = concat(0x0, ((((~(v5908) & ~(v5912)) == 1) ? 0x1 : 0x0) & ((v6076 == 1) ? 0x1 : 0x0)))
  t193 = concat(0x0, (((((~(v5908) & ~(v5912)) == 1) ? 0x1 : 0x0) & ((v6076 == 1) ? 0x1 : 0x0)) | (((~(v6046) & ~(v6050)) == 1) ? 0x1 : 0x0)))
  t194 = concat(0x0, ((((((~(v5908) & ~(v5912)) == 1) ? 0x1 : 0x0) & ((v6076 == 1) ? 0x1 : 0x0)) | (((~(v6046) & ~(v6050)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5997) & 0xfd)))
  t195 = concat(0x0, (((((v5891 == 1) ? 0x1 : 0x0) & ((v6026 == 1) ? 0x1 : 0x0)) | ((v6013 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5988)))
  t196 = concat(0x0, ((((((v5891 == 1) ? 0x1 : 0x0) & ((v6026 == 1) ? 0x1 : 0x0)) | ((v6013 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5988)) - ((((((~(v5908) & ~(v5912)) == 1) ? 0x1 : 0x0) & ((v6076 == 1) ? 0x1 : 0x0)) | (((~(v6046) & ~(v6050)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5997) & 0xfd))))
  t197 = concat(0x0, (((((((v5891 == 1) ? 0x1 : 0x0) & ((v6026 == 1) ? 0x1 : 0x0)) | ((v6013 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5988)) - ((((((~(v5908) & ~(v5912)) == 1) ? 0x1 : 0x0) & ((v6076 == 1) ? 0x1 : 0x0)) | (((~(v6046) & ~(v6050)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5997) & 0xfd))) + 0x7e))
  t198 = zext<?>(v6127)
  t199 = (v6128 << 0x38)
  t200 = (v5959 & v6137)
  t201 = (v6139 | v6130)
  t202 = zext<?>(v6155)
  t203 = zext<?>(v6158)
  t204 = zext<?>(v6166)
  t205 = zext<?>(v6169)
  t206 = zext<?>(v6177)
  t207 = zext<?>(v6186)
  t208 = zext<?>(v6189)
  t209 = zext<?>(v6197)
  t210 = zext<?>(v6206)
  t211 = zext<?>(v6215)
  t212 = zext<?>(v6224)
  t213 = (v6232 >> 0x1f)
  t214 = zext<?>(v6241)
  t215 = zext<?>(v6244)
  t216 = (v6254 >> 0x1e)
  t217 = zext<?>(v6263)
  t218 = concat(0x0, (((~(v6280) & ~(v6284)) == 1) ? 0x1 : 0x0))
  t219 = zext<?>(v6296)
  t220 = zext<?>(v6307)
  t221 = zext<?>(v6316)
  t222 = (v6317 << 0x1f)
  t223 = (v6225 | v6327)
  t224 = zext<?>(v6341)
  t225 = (v6351 >> 0x3e)
  t226 = (v6349 >> 0x3d)
  t227 = zext<?>(v6367)
  t228 = concat(extract<63:8>(v6342), (((~(v6377) & ~(v6381)) == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v6385)
  t230 = zext<?>(v6394)
  t231 = concat(extract<63:8>(v6395), ((v6408 == 1) ? 0x1 : 0x0))
  t232 = concat(0x0, ((((~(v6280) & ~(v6284)) == 1) ? 0x1 : 0x0) & ((v6408 == 1) ? 0x1 : 0x0)))
  t233 = concat(0x0, (((((~(v6280) & ~(v6284)) == 1) ? 0x1 : 0x0) & ((v6408 == 1) ? 0x1 : 0x0)) | (((~(v6377) & ~(v6381)) == 1) ? 0x1 : 0x0)))
  t234 = concat(0x0, ((((((~(v6280) & ~(v6284)) == 1) ? 0x1 : 0x0) & ((v6408 == 1) ? 0x1 : 0x0)) | (((~(v6377) & ~(v6381)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6360)))
  t235 = concat(extract<63:8>(v6353), (extract<7:0>(v6353) + zext<?>(v6436)))
  t236 = concat(extract<63:8>(v6353), ((extract<7:0>(v6353) + zext<?>(v6436)) - ((((((~(v6280) & ~(v6284)) == 1) ? 0x1 : 0x0) & ((v6408 == 1) ? 0x1 : 0x0)) | (((~(v6377) & ~(v6381)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6360))))
  t237 = concat(extract<63:8>(v6353), (((extract<7:0>(v6353) + zext<?>(v6436)) - ((((((~(v6280) & ~(v6284)) == 1) ? 0x1 : 0x0) & ((v6408 == 1) ? 0x1 : 0x0)) | (((~(v6377) & ~(v6381)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6360))) + 0x1))
  t238 = zext<?>(v6483)
  t239 = (v6484 << 0x3e)
  t240 = (v6334 & v6493)
  t241 = (v6495 | v6486)
  t242 = (v6502 - v6146)
  t243 = (v6517 + v6146)
  t244 = (v6529 - v6521)
  t245 = (v6545 - v6521)
  t246 = (v6555 + v6581)
  t247 = (v6571 - v6581)
  t248 = (v6593 * v6619)
  t249 = (v6637 + v6585)
  t250 = (v7712 | v6619)
  t251 = (v7742 - v7254)
  t252 = (v7752 * v7719)
  t253 = (v7764 + v7254)
  t254 = (v7854 | v7861)
  t255 = (v7879 * v7824)
  t256 = (v7902 + v7890)
  t257 = (v7931 - v7929)
  t258 = (v7964 - v7966)
  t259 = (v8065 + v8063)
  t260 = (v8069 & v8067)
  t261 = (v8078 >> 0x29)
  t262 = zext<?>(v8095)
  t263 = (v8096 << 0x29)
  t264 = (v8115 | v8071)
  t265 = (v8129 * v8122)
  t266 = zext<?>(v8198)
  t267 = (v8201 * v8199)
  t268 = (v8203 - v8207)
  t269 = (v8199 - v8207)
  t270 = (v8307 + v8299)
  t271 = (v8299 + v8065)
  t272 = (v8309 - v8272)
  t273 = (v8317 - v8272)
  t274 = (v8337 - v8333)
  t275 = (v8345 * v7719)
  t276 = (v7719 | v7734)
  t277 = (v8357 * v8325)
  t278 = (v8364 + v8378)
  t279 = (v8405 + v8353)
  t280 = (v8471 + v5246)
  t281 = (v8498 * v8502)
  t282 = (v8508 + v8504)
  t283 = (v8504 - v8518)
  t284 = (v8530 + v8522)
  t285 = (v8500 * v8544)
  t286 = (v8544 + v8550)
  t287 = (v8550 - v8566)
  t288 = (v8578 + v8570)
  t289 = (v8580 * v7861)
  t290 = (v8570 - v8588)
  t291 = (v8600 + v8592)
  t292 = (v8624 + v8622)
  t293 = (v8546 + v3042)
  t294 = (v8638 + v8518)
  t295 = (v8654 + v8566)
  t296 = (v8662 + v8588)
  t297 = (v8694 + v8686)
  t298 = (v8696 + v5771)
  t299 = extract<63:56>(v2048)
  t300 = extract<55:48>(v2048)
  t301 = extract<47:40>(v2048)
  t302 = extract<39:32>(v2048)
  t303 = extract<31:24>(v2048)
  t304 = extract<23:16>(v2048)
  t305 = extract<15:8>(v2048)
  t306 = extract<63:56>(v2050)
  t307 = extract<55:48>(v2050)
  t308 = extract<47:40>(v2050)
  t309 = extract<39:32>(v2050)
  t310 = extract<31:24>(v2050)
  t311 = extract<23:16>(v2050)
  t312 = extract<15:8>(v2050)
  t313 = extract<63:56>(v2054)
  t314 = extract<55:48>(v2054)
  t315 = extract<47:40>(v2054)
  t316 = extract<39:32>(v2054)
  t317 = extract<31:24>(v2054)
  t318 = extract<23:16>(v2054)
  t319 = extract<15:8>(v2054)
  t320 = extract<63:56>(v2058)
  t321 = extract<55:48>(v2058)
  t322 = extract<47:40>(v2058)
  t323 = extract<39:32>(v2058)
  t324 = extract<31:24>(v2058)
  t325 = extract<23:16>(v2058)
  t326 = extract<15:8>(v2058)
  t327 = extract<63:56>(v2056)
  t328 = extract<55:48>(v2056)
  t329 = extract<47:40>(v2056)
  t330 = extract<39:32>(v2056)
  t331 = extract<31:24>(v2056)
  t332 = extract<23:16>(v2056)
  t333 = extract<15:8>(v2056)
  t334 = extract<63:56>(v2051)
  t335 = extract<55:48>(v2051)
  t336 = extract<47:40>(v2051)
  t337 = extract<39:32>(v2051)
  t338 = extract<31:24>(v2051)
  t339 = extract<23:16>(v2051)
  t340 = extract<15:8>(v2051)
  t341 = extract<63:56>(v2053)
  t342 = extract<55:48>(v2053)
  t343 = extract<47:40>(v2053)
  t344 = extract<39:32>(v2053)
  t345 = extract<31:24>(v2053)
  t346 = extract<23:16>(v2053)
  t347 = extract<15:8>(v2053)
  t348 = extract<63:56>(v2055)
  t349 = extract<55:48>(v2055)
  t350 = extract<47:40>(v2055)
  t351 = extract<39:32>(v2055)
  t352 = extract<31:24>(v2055)
  t353 = extract<23:16>(v2055)
  t354 = extract<15:8>(v2055)
  t355 = extract<63:56>(v2057)
  t356 = extract<55:48>(v2057)
  t357 = extract<47:40>(v2057)
  t358 = extract<39:32>(v2057)
  t359 = extract<31:24>(v2057)
  t360 = extract<23:16>(v2057)
  t361 = extract<15:8>(v2057)
  t362 = extract<63:56>(v2403)
  t363 = extract<55:48>(v2403)
  t364 = extract<47:40>(v2403)
  t365 = extract<39:32>(v2403)
  t366 = extract<31:24>(v2403)
  t367 = extract<23:16>(v2403)
  t368 = extract<15:8>(v2403)
  t369 = extract<63:56>(v2059)
  t370 = extract<55:48>(v2059)
  t371 = extract<47:40>(v2059)
  t372 = extract<39:32>(v2059)
  t373 = extract<31:24>(v2059)
  t374 = extract<23:16>(v2059)
  t375 = extract<15:8>(v2059)
  t376 = extract<63:56>(v2049)
  t377 = extract<55:48>(v2049)
  t378 = extract<47:40>(v2049)
  t379 = extract<39:32>(v2049)
  t380 = extract<31:24>(v2049)
  t381 = extract<23:16>(v2049)
  t382 = extract<15:8>(v2049)
  t383 = extract<63:56>(v2805)
  t384 = extract<55:48>(v2805)
  t385 = extract<47:40>(v2805)
  t386 = extract<39:32>(v2805)
  t387 = extract<31:24>(v2805)
  t388 = extract<23:16>(v2805)
  t389 = extract<15:8>(v2805)
  t390 = extract<63:56>(v2977)
  t391 = extract<55:48>(v2977)
  t392 = extract<47:40>(v2977)
  t393 = extract<39:32>(v2977)
  t394 = extract<31:24>(v2977)
  t395 = extract<23:16>(v2977)
  t396 = extract<15:8>(v2977)
  t397 = extract<63:56>(v2990)
  t398 = extract<55:48>(v2990)
  t399 = extract<47:40>(v2990)
  t400 = extract<39:32>(v2990)
  t401 = extract<31:24>(v2990)
  t402 = extract<23:16>(v2990)
  t403 = extract<15:8>(v2990)
  t404 = extract<63:56>(v3016)
  t405 = extract<55:48>(v3016)
  t406 = extract<47:40>(v3016)
  t407 = extract<39:32>(v3016)
  t408 = extract<31:24>(v3016)
  t409 = extract<23:16>(v3016)
  t410 = extract<15:8>(v3016)
  t411 = extract<63:56>(v3029)
  t412 = extract<55:48>(v3029)
  t413 = extract<47:40>(v3029)
  t414 = extract<39:32>(v3029)
  t415 = extract<31:24>(v3029)
  t416 = extract<23:16>(v3029)
  t417 = extract<15:8>(v3029)
  t418 = extract<63:56>(v3044)
  t419 = extract<55:48>(v3044)
  t420 = extract<47:40>(v3044)
  t421 = extract<39:32>(v3044)
  t422 = extract<31:24>(v3044)
  t423 = extract<23:16>(v3044)
  t424 = extract<15:8>(v3044)
  t425 = extract<63:56>(v3072)
  t426 = extract<55:48>(v3072)
  t427 = extract<47:40>(v3072)
  t428 = extract<39:32>(v3072)
  t429 = extract<31:24>(v3072)
  t430 = extract<23:16>(v3072)
  t431 = extract<15:8>(v3072)
  t432 = extract<63:56>(v3085)
  t433 = extract<55:48>(v3085)
  t434 = extract<47:40>(v3085)
  t435 = extract<39:32>(v3085)
  t436 = extract<31:24>(v3085)
  t437 = extract<23:16>(v3085)
  t438 = extract<15:8>(v3085)
  t439 = extract<63:56>(v3098)
  t440 = extract<55:48>(v3098)
  t441 = extract<47:40>(v3098)
  t442 = extract<39:32>(v3098)
  t443 = extract<31:24>(v3098)
  t444 = extract<23:16>(v3098)
  t445 = extract<15:8>(v3098)
  t446 = extract<63:56>(v3111)
  t447 = extract<55:48>(v3111)
  t448 = extract<47:40>(v3111)
  t449 = extract<39:32>(v3111)
  t450 = extract<31:24>(v3111)
  t451 = extract<23:16>(v3111)
  t452 = extract<15:8>(v3111)
  t453 = extract<63:56>(v3070)
  t454 = extract<55:48>(v3070)
  t455 = extract<47:40>(v3070)
  t456 = extract<39:32>(v3070)
  t457 = extract<31:24>(v3070)
  t458 = extract<23:16>(v3070)
  t459 = extract<15:8>(v3070)
  t460 = (v4289 - v4296)
  t461 = (extract<31:0>(v4308) & extract<31:0>(v4236))
  t462 = extract<63:56>(v4311)
  t463 = extract<55:48>(v4311)
  t464 = extract<47:40>(v4311)
  t465 = extract<39:32>(v4311)
  t466 = extract<31:24>(v4310)
  t467 = extract<23:16>(v4310)
  t468 = extract<15:8>(v4310)
  t469 = extract<63:56>(v3958)
  t470 = extract<55:48>(v3958)
  t471 = extract<47:40>(v3958)
  t472 = extract<39:32>(v3958)
  t473 = extract<31:24>(v3958)
  t474 = extract<23:16>(v3958)
  t475 = extract<15:8>(v3958)
  t476 = extract<63:56>(v5131)
  t477 = extract<55:48>(v5131)
  t478 = extract<47:40>(v5131)
  t479 = extract<39:32>(v5131)
  t480 = extract<31:24>(v5131)
  t481 = extract<23:16>(v5131)
  t482 = extract<15:8>(v5131)
  t483 = extract<63:56>(v5146)
  t484 = extract<55:48>(v5146)
  t485 = extract<47:40>(v5146)
  t486 = extract<39:32>(v5146)
  t487 = extract<31:24>(v5146)
  t488 = extract<23:16>(v5146)
  t489 = extract<15:8>(v5146)
  t490 = extract<63:56>(v5201)
  t491 = extract<55:48>(v5201)
  t492 = extract<47:40>(v5201)
  t493 = extract<39:32>(v5201)
  t494 = extract<31:24>(v5201)
  t495 = extract<23:16>(v5201)
  t496 = extract<15:8>(v5201)
  t497 = (extract<31:0>(v5161) & 0x1)
  t498 = extract<63:56>(v5217)
  t499 = extract<55:48>(v5217)
  t500 = extract<47:40>(v5217)
  t501 = extract<39:32>(v5217)
  t502 = extract<31:24>(v5216)
  t503 = extract<23:16>(v5216)
  t504 = extract<15:8>(v5216)
  t505 = extract<63:56>(v5246)
  t506 = extract<55:48>(v5246)
  t507 = extract<47:40>(v5246)
  t508 = extract<39:32>(v5246)
  t509 = extract<31:24>(v5246)
  t510 = extract<23:16>(v5246)
  t511 = extract<15:8>(v5246)
  t512 = extract<63:56>(v5771)
  t513 = extract<55:48>(v5771)
  t514 = extract<47:40>(v5771)
  t515 = extract<39:32>(v5771)
  t516 = extract<31:24>(v5771)
  t517 = extract<23:16>(v5771)
  t518 = extract<15:8>(v5771)
  t519 = extract<31:0>(v5792)
  t520 = (v5794 & 0x3970967)
  t521 = (v5797 + v5797)
  t522 = extract<31:0>((v5792 + v5790))
  t523 = (v5814 & 0xfffffff)
  t524 = -(v5805)
  t525 = extract<31:0>((v5792 + v5828))
  t526 = (v5836 + 0x3970967)
  t527 = (v5839 & 0xfffffff)
  t528 = (extract<31:0>(v5867) & 0x661301a)
  t529 = (v5819 - 0x3970967)
  t530 = (v5848 - v5819)
  t531 = (extract<31:0>(v5858) + extract<31:0>(v5897))
  t532 = extract<31:0>((v5917 + v5925))
  t533 = (v5927 - v5874)
  t534 = (v5932 - extract<31:0>(v5914))
  t535 = (v5927 & 0xfffffff)
  t536 = (v5941 & 0xfffffff)
  t537 = (v5968 - 0xb30980d)
  t538 = (v5916 & 0xfffffff)
  t539 = (v5976 - v5968)
  t540 = (v5874 | extract<31:0>(v5914))
  t541 = -(v6054)
  t542 = (v6062 & 0xfffffff)
  t543 = (((((((v5891 == 1) ? 0x1 : 0x0) & ((v6026 == 1) ? 0x1 : 0x0)) | ((v6013 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5988)) - ((((((~(v5908) & ~(v5912)) == 1) ? 0x1 : 0x0) & ((v6076 == 1) ? 0x1 : 0x0)) | (((~(v6046) & ~(v6050)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5997) & 0xfd))) + 0x7e)
  t544 = zext<?>(v6126)
  t545 = (v6155 & 0x7fffffff)
  t546 = (v6166 & 0x13970967)
  t547 = (v6169 + v6169)
  t548 = extract<31:0>((0x53970967 + v5792))
  t549 = (v6186 & 0x7fffffff)
  t550 = -(v6177)
  t551 = (v6197 + extract<31:0>(v5792))
  t552 = (v6206 + 0x53970967)
  t553 = (v6215 & 0x7fffffff)
  t554 = extract<31:0>(v6234)
  t555 = (v6241 & 0x7fffffff)
  t556 = (extract<31:0>(v6256) & 0x7acc2603)
  t557 = (v6224 - v6189)
  t558 = (v6189 - v6158)
  t559 = ((extract<31:0>(v6234) + 0x7d661301) + zext<?>(v6290))
  t560 = (v6296 - v6263)
  t561 = (v6307 - extract<31:0>(v6286))
  t562 = (v6316 & 0x7fffffff)
  t563 = (v6296 & 0x7fffffff)
  t564 = (v6341 - v6367)
  t565 = (v6263 + extract<31:0>(v6286))
  t566 = -(v6385)
  t567 = (v6394 & 0x7fffffff)
  t568 = (v6367 - v6244)
  t569 = (((extract<7:0>(v6353) + zext<?>(v6436)) - ((((((~(v6280) & ~(v6284)) == 1) ? 0x1 : 0x0) & ((v6408 == 1) ? 0x1 : 0x0)) | (((~(v6377) & ~(v6381)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6360))) + 0x1)
  t570 = zext<?>(v6482)
  t571 = extract<63:56>(v6619)
  t572 = extract<55:48>(v6619)
  t573 = extract<47:40>(v6619)
  t574 = extract<39:32>(v6619)
  t575 = extract<63:56>(v7581)
  t576 = extract<55:48>(v7581)
  t577 = extract<47:40>(v7581)
  t578 = extract<39:32>(v7581)
  t579 = extract<31:24>(v7581)
  t580 = extract<23:16>(v7581)
  t581 = extract<15:8>(v7581)
  t582 = extract<63:56>(v6641)
  t583 = extract<55:48>(v6641)
  t584 = extract<47:40>(v6641)
  t585 = extract<39:32>(v6641)
  t586 = extract<31:24>(v6641)
  t587 = extract<23:16>(v6641)
  t588 = extract<15:8>(v6641)
  t589 = extract<63:56>(v7772)
  t590 = extract<55:48>(v7772)
  t591 = extract<47:40>(v7772)
  t592 = extract<39:32>(v7772)
  t593 = extract<31:24>(v7772)
  t594 = extract<23:16>(v7772)
  t595 = extract<15:8>(v7772)
  t596 = extract<63:56>(v7910)
  t597 = extract<55:48>(v7910)
  t598 = extract<47:40>(v7910)
  t599 = extract<39:32>(v7910)
  t600 = extract<31:24>(v7910)
  t601 = extract<23:16>(v7910)
  t602 = extract<15:8>(v7910)
  t603 = extract<63:56>(v7945)
  t604 = extract<55:48>(v7945)
  t605 = extract<47:40>(v7945)
  t606 = extract<39:32>(v7945)
  t607 = extract<31:24>(v7945)
  t608 = extract<23:16>(v7945)
  t609 = extract<15:8>(v7945)
  t610 = extract<63:56>(v7980)
  t611 = extract<55:48>(v7980)
  t612 = extract<47:40>(v7980)
  t613 = extract<39:32>(v7980)
  t614 = extract<31:24>(v7980)
  t615 = extract<23:16>(v7980)
  t616 = extract<15:8>(v7980)
  t617 = (v8071 - v8063)
  t618 = ((extract<31:0>(v8080) + 0xffffffff) + zext<?>(v8089))
  t619 = extract<31:0>(v7740)
  t620 = extract<63:56>(v8251)
  t621 = extract<55:48>(v8251)
  t622 = extract<47:40>(v8251)
  t623 = extract<39:32>(v8251)
  t624 = extract<31:24>(v8251)
  t625 = extract<23:16>(v8251)
  t626 = extract<15:8>(v8251)
  t627 = extract<63:56>(v8386)
  t628 = extract<55:48>(v8386)
  t629 = extract<47:40>(v8386)
  t630 = extract<39:32>(v8386)
  t631 = extract<31:24>(v8386)
  t632 = extract<23:16>(v8386)
  t633 = extract<15:8>(v8386)
  t634 = extract<63:56>(v8413)
  t635 = extract<55:48>(v8413)
  t636 = extract<47:40>(v8413)
  t637 = extract<39:32>(v8413)
  t638 = extract<31:24>(v8413)
  t639 = extract<23:16>(v8413)
  t640 = extract<15:8>(v8413)
  t641 = extract<63:56>(v8479)
  t642 = extract<55:48>(v8479)
  t643 = extract<47:40>(v8479)
  t644 = extract<39:32>(v8479)
  t645 = extract<31:24>(v8479)
  t646 = extract<23:16>(v8479)
  t647 = extract<15:8>(v8479)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14223e1c1: mov rax, qword ptr [r12]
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

    // 0x14277ae8b: imul r11, rsi
    r11 = v3642;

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

    // 0x14277af12: imul rbx, rsi
    rbx = v3851;

    // 0x14277af40: add rax, r10
    rax = v3933;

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

    // 0x14277b30a: imul rbx, rdx
    rbx = v5060;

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

    // 0x14277b386: and edx, r11d
    rdx = t97;

    // 0x14277b38d: xor rsi, r8
    rsi = t98;

    // 0x14277b390: imul rsi, rdi
    rsi = t99;

    // 0x14277b394: xor rsi, r13
    rsi = t100;

    // 0x14277b39b: mov rdi, rsi
    rdi = v5246;

    // 0x14277b39e: sub rdi, r15
    rdi = t101;

    // 0x14277b3a1: sub rdi, rbx
    rdi = t102;

    // 0x14277b3ae: mov r12, qword ptr [rbp - 0x70]
    r12 = v2977;

    // 0x14277b3b2: mov r10, r12
    r10 = v5284;

    // 0x14277b3b5: xor r10, r9
    r10 = t103;

    // 0x14277b3b8: imul r10, r9
    r10 = t104;

    // 0x14277b3bc: mov rcx, r10
    rcx = v5295;

    // 0x14277b3bf: shr rcx, 0x3c
    rcx = t105;

    // 0x14277b3c3: mov r8, r10
    r8 = v5295;

    // 0x14277b3c6: shr r8, 0x20
    r8 = t106;

    // 0x14277b3ca: shr r8, cl
    r8 = t107;

    // 0x14277b3d7: add rsi, rdi
    rsi = t108;

    // 0x14277b3da: xor r8, r10
    r8 = t109;

    // 0x14277b3dd: imul r8, r9
    r8 = t110;

    // 0x14277b3eb: mov r10, r12
    r10 = v5284;

    // 0x14277b3ee: xor r10, r9
    r10 = t111;

    // 0x14277b3f1: imul r10, r9
    r10 = t112;

    // 0x14277b3f5: mov rcx, r10
    rcx = v5356;

    // 0x14277b3f8: shr rcx, 0x3c
    rcx = t113;

    // 0x14277b3fc: mov rdi, r10
    rdi = v5356;

    // 0x14277b3ff: shr rdi, 0x20
    rdi = t114;

    // 0x14277b403: shr rdi, cl
    rdi = t115;

    // 0x14277b406: xor rdi, r10
    rdi = t116;

    // 0x14277b409: imul rdi, r9
    rdi = t117;

    // 0x14277b40d: xor r8, rdi
    r8 = t118;

    // 0x14277b41a: mov r10, r12
    r10 = v5284;

    // 0x14277b41d: xor r10, r9
    r10 = t119;

    // 0x14277b420: imul r10, r9
    r10 = t120;

    // 0x14277b424: mov rcx, r10
    rcx = v5414;

    // 0x14277b427: shr rcx, 0x3c
    rcx = t121;

    // 0x14277b42b: mov r11, r10
    r11 = v5414;

    // 0x14277b42e: shr r11, 0x20
    r11 = t122;

    // 0x14277b432: shr r11, cl
    r11 = t123;

    // 0x14277b43f: xor rcx, r8
    rcx = t124;

    // 0x14277b442: xor r11, r10
    r11 = t125;

    // 0x14277b445: imul r11, r9
    r11 = t126;

    // 0x14277b449: xor r11, rdi
    r11 = t127;

    // 0x14277b456: xor r10, r11
    r10 = t128;

    // 0x14277b459: or r10, rcx
    r10 = t129;

    // 0x14277b466: mov r9, r12
    r9 = v5284;

    // 0x14277b469: xor r9, r8
    r9 = t130;

    // 0x14277b46c: imul r9, r8
    r9 = t131;

    // 0x14277b470: mov rcx, r9
    rcx = v5497;

    // 0x14277b473: shr rcx, 0x3c
    rcx = t132;

    // 0x14277b477: mov r11, r9
    r11 = v5497;

    // 0x14277b47a: shr r11, 0x20
    r11 = t133;

    // 0x14277b47e: shr r11, cl
    r11 = t134;

    // 0x14277b481: xor r11, r9
    r11 = t135;

    // 0x14277b484: imul r11, r8
    r11 = t136;

    // 0x14277b488: xor r11, rdi
    r11 = t137;

    // 0x14277b495: xor rcx, r11
    rcx = t138;

    // 0x14277b498: imul rsi, rdx
    rsi = t139;

    // 0x14277b49f: mov rax, qword ptr [rbp - 0x38]
    rax = v3513;

    // 0x14277b4a6: lea r8, [rbx + rsi]
    r8 = t140;

    // 0x14277b4aa: add r8, r15
    r8 = t141;

    // 0x14277b4b7: sub r9, r8
    r9 = t142;

    // 0x14277b4c8: or rcx, r10
    rcx = t143;

    // 0x14277b4cb: sete dl
    rdx = t144;

    // 0x14277b4d8: mov r11, r12
    r11 = v5284;

    // 0x14277b4db: xor r11, r10
    r11 = t145;

    // 0x14277b4de: imul r11, r10
    r11 = t146;

    // 0x14277b4e2: mov rcx, r11
    rcx = v5632;

    // 0x14277b4e5: shr rcx, 0x3c
    rcx = t147;

    // 0x14277b4e9: mov r14, r11
    r14 = v5632;

    // 0x14277b4ec: shr r14, 0x20
    r14 = t148;

    // 0x14277b4f0: shr r14, cl
    r14 = t149;

    // 0x14277b4f5: xor r14, r11
    r14 = t150;

    // 0x14277b4f8: imul r14, r10
    r14 = t151;

    // 0x14277b4fc: xor r14, rdi
    r14 = t152;

    // 0x14277b4ff: sub r14, r15
    r14 = t153;

    // 0x14277b502: sub r14, rbx
    r14 = t154;

    // 0x14277b505: sub r14, rsi
    r14 = t155;

    // 0x14277b508: sub r14, r9
    r14 = v5702;

    // 0x14277b515: add rax, r14
    rax = t156;

    // 0x14277b518: add r8, qword ptr [rbp - 0x98]
    r8 = t157;

    // 0x14277b51f: add r8, r9
    r8 = v5728;

    // 0x14277b52c: add rcx, r8
    rcx = t158;

    // 0x14277b533: mov r14, rdx
    r14 = v5661;

    // 0x14277b53a: add rcx, rax
    rcx = v5746;

    // 0x14277b546: mov r15, qword ptr [rbp - 0x60]
    r15 = v3029;

    // 0x14277b54a: mov eax, r15d
    rax = t159;

    // 0x14277b54d: and eax, ecx
    rax = t160;

    // 0x14277b54f: add eax, eax
    rax = t161;

    // 0x14277b551: lea ebx, [r15 + rcx]
    rbx = t162;

    // 0x14277b55a: and ebx, esi
    rbx = t163;

    // 0x14277b55c: neg eax
    rax = t164;

    // 0x14277b55e: lea edx, [r15 + rax]
    rdx = t165;

    // 0x14277b562: add edx, 0x3970967
    rdx = t166;

    // 0x14277b568: and edx, esi
    rdx = t167;

    // 0x14277b56a: mov rdi, r15
    rdi = v5792;

    // 0x14277b56d: shr rdi, 0x1c
    rdi = t168;

    // 0x14277b571: mov rsi, r15
    rsi = v5792;

    // 0x14277b574: shr rsi, 0x1b
    rsi = t169;

    // 0x14277b578: and esi, 0x661301a
    rsi = t170;

    // 0x14277b582: setb al
    rax = t171;

    // 0x14277b589: seta cl
    rcx = t172;

    // 0x14277b58c: add edi, eax
    rdi = t173;

    // 0x14277b594: lea r8d, [rdi + r9]
    r8 = t174;

    // 0x14277b598: mov ebx, r8d
    rbx = t174;

    // 0x14277b59b: sub r8d, esi
    r8 = t175;

    // 0x14277b59e: sub r8d, ecx
    r8 = t176;

    // 0x14277b5a1: mov r10d, r8d
    r10 = t176;

    // 0x14277b5a4: shl r8, 0x1c
    r8 = t177;

    // 0x14277b5a8: or rdx, r8
    rdx = t178;

    // 0x14277b5b1: and ebx, r8d
    rbx = t179;

    // 0x14277b5b4: and r10d, r8d
    r10 = t180;

    // 0x14277b5bd: mov r8, r15
    r8 = v5792;

    // 0x14277b5c0: shr r8, 0x38
    r8 = t181;

    // 0x14277b5c4: mov r11, r15
    r11 = v5792;

    // 0x14277b5c7: shr r11, 0x37
    r11 = t182;

    // 0x14277b5cb: and r11b, 0xfd
    r11 = t183;

    // 0x14277b5d2: setb r9b
    r9 = t184;

    // 0x14277b5dc: sete dil
    rdi = t185;

    // 0x14277b5e0: and al, dil
    rax = t186;

    // 0x14277b5e3: or al, r9b
    rax = t187;

    // 0x14277b5e9: seta bl
    rbx = t188;

    // 0x14277b5ec: or esi, ecx
    rsi = t189;

    // 0x14277b5ee: neg esi
    rsi = t190;

    // 0x14277b5f6: sete sil
    rsi = t191;

    // 0x14277b5fa: and cl, sil
    rcx = t192;

    // 0x14277b5fd: or cl, bl
    rcx = t193;

    // 0x14277b5ff: add cl, r11b
    rcx = t194;

    // 0x14277b602: add al, r8b
    rax = t195;

    // 0x14277b605: sub al, cl
    rax = t196;

    // 0x14277b607: add al, 0x7e
    rax = t197;

    // 0x14277b609: movzx eax, al
    rax = t198;

    // 0x14277b60c: shl rax, 0x38
    rax = t199;

    // 0x14277b61a: and rdx, rcx
    rdx = t200;

    // 0x14277b61d: or rdx, rax
    rdx = t201;

    // 0x14277b625: mov ebx, r15d
    rbx = t202;

    // 0x14277b628: and ebx, edi
    rbx = t203;

    // 0x14277b62a: mov eax, r15d
    rax = t204;

    // 0x14277b62d: and eax, 0x13970967
    rax = t205;

    // 0x14277b632: add eax, eax
    rax = t206;

    // 0x14277b634: lea r9d, [r15 + 0x53970967]
    r9 = t207;

    // 0x14277b63b: and r9d, edi
    r9 = t208;

    // 0x14277b63e: neg eax
    rax = t209;

    // 0x14277b640: add eax, r15d
    rax = t210;

    // 0x14277b643: add eax, 0x53970967
    rax = t211;

    // 0x14277b648: and eax, edi
    rax = t212;

    // 0x14277b64a: mov rcx, r15
    rcx = v5792;

    // 0x14277b64d: shr rcx, 0x1f
    rcx = t213;

    // 0x14277b651: mov esi, ecx
    rsi = t214;

    // 0x14277b653: and esi, edi
    rsi = t215;

    // 0x14277b65b: mov r8, r15
    r8 = v5792;

    // 0x14277b65e: shr r8, 0x1e
    r8 = t216;

    // 0x14277b662: and r8d, 0x7acc2603
    r8 = t217;

    // 0x14277b66e: seta dil
    rdi = t218;

    // 0x14277b675: adc ecx, 0x7d661301
    rcx = t219;

    // 0x14277b67b: mov r9d, ecx
    r9 = t219;

    // 0x14277b67e: sub r9d, r8d
    r9 = t220;

    // 0x14277b681: sub r9d, edi
    r9 = t221;

    // 0x14277b684: mov ebx, r9d
    rbx = t221;

    // 0x14277b687: shl r9, 0x1f
    r9 = t222;

    // 0x14277b68b: or rax, r9
    rax = t223;

    // 0x14277b68e: and ebx, r11d
    rbx = t224;

    // 0x14277b691: mov r10, r15
    r10 = v5792;

    // 0x14277b694: mov r9, r15
    r9 = v5792;

    // 0x14277b697: shr r9, 0x3e
    r9 = t225;

    // 0x14277b69b: shr r10, 0x3d
    r10 = t226;

    // 0x14277b69f: and ecx, r11d
    rcx = t227;

    // 0x14277b6a4: seta bl
    rbx = t228;

    // 0x14277b6a7: add r8d, edi
    r8 = t229;

    // 0x14277b6aa: neg r8d
    r8 = t230;

    // 0x14277b6b4: sete r8b
    r8 = t231;

    // 0x14277b6b8: and dil, r8b
    rdi = t232;

    // 0x14277b6bb: or dil, bl
    rdi = t233;

    // 0x14277b6be: add dil, r10b
    rdi = t234;

    // 0x14277b6c3: adc r9b, 0
    r9 = t235;

    // 0x14277b6c7: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3415;

    // 0x14277b6cb: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3509;

    // 0x14277b6da: sub r9b, dil
    r9 = t236;

    // 0x14277b6dd: inc r9b
    r9 = t237;

    // 0x14277b6e0: movzx ecx, r9b
    rcx = t238;

    // 0x14277b6e4: shl rcx, 0x3e
    rcx = t239;

    // 0x14277b6f2: and rax, rsi
    rax = t240;

    // 0x14277b6f5: or rax, rcx
    rax = t241;

    // 0x14277b6f8: sub rax, rdx
    rax = t242;

    // 0x14277b6fb: imul rax, qword ptr [rbp - 0x78]
    rax = v6509;

    // 0x14277b700: add rax, rdx
    rax = t243;

    // 0x14277b703: mov r15, r12
    r15 = v5284;

    // 0x14277b706: sub r15, rax
    r15 = t244;

    // 0x14277b709: mov rcx, r15
    rcx = v6531;

    // 0x14277b711: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3072;

    // 0x14277b715: sub rdx, rax
    rdx = t245;

    // 0x14277b718: add rax, rcx
    rax = v6521;

    // 0x14277b71b: sub rdx, rcx
    rdx = v6547;

    // 0x14277b71e: sub r15, rcx
    r15 = v6531;

    // 0x14277b721: mov rcx, rdx
    rcx = v6563;

    // 0x14277b724: imul rcx, qword ptr [rbp - 0x68]
    rcx = v6579;

    // 0x14277b729: add rax, rcx
    rax = t246;

    // 0x14277b72c: sub r15, rcx
    r15 = t247;

    // 0x14277b72f: or r14, qword ptr [rbp - 0x20]
    r14 = v5588;

    // 0x14277b737: or r14, qword ptr [rbp - 0x18]
    r14 = v5217;

    // 0x14277b73f: imul r15, r14
    r15 = t248;

    // 0x14277b743: add r15, rax
    r15 = t249;

    // 0x14277b74b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3057;

    // 0x14277b74f: mov rcx, rdx
    rcx = v6651;

    // 0x14277b755: mov rdi, rdx
    rdi = v6651;

    // 0x14277b758: mov r12, rdx
    r12 = v6651;

    // 0x14277b769: mov r11, r9
    r11 = v6680;

    // 0x14277b77b: add r11, rax
    r11 = v6693;

    // 0x14277b785: mov rdx, r10
    rdx = v6716;

    // 0x14277b78c: add rdx, r11
    rdx = v6708;

    // 0x14277b792: mov r8, rdx
    r8 = v6729;

    // 0x14277b7bd: mov rsi, rdx
    rsi = v6729;

    // 0x14277b81a: mov rax, r12
    rax = v6664;

    // 0x14277b82d: mov rdi, r8
    rdi = v6746;

    // 0x14277b849: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3762;

    // 0x14277b850: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3937;

    // 0x14277b8c0: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3057;

    // 0x14277b8c4: mov rcx, rdi
    rcx = v7261;

    // 0x14277b8d5: mov rax, rcx
    rax = v7265;

    // 0x14277b8db: mov rsi, rax
    rsi = v7276;

    // 0x14277b904: add rax, rsi
    rax = v7281;

    // 0x14277b937: mov r9, rax
    r9 = v7319;

    // 0x14277b93e: mov r8, rax
    r8 = v7319;

    // 0x14277b97f: mov r11, rax
    r11 = v7319;

    // 0x14277b9a5: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x14277b9ac: mov r9, qword ptr [rbp - 8]
    r9 = v5771;

    // 0x14277b9fe: mov r9, qword ptr [rbp - 0x68]
    r9 = v5068;

    // 0x14277ba02: mov rax, r9
    rax = v7706;

    // 0x14277ba05: mov r8, qword ptr [rbp - 0x10]
    r8 = v4693;

    // 0x14277ba09: or rax, r8
    rax = v7708;

    // 0x14277ba0c: or rax, qword ptr [rbp - 0x48]
    rax = t250;

    // 0x14277ba13: mov r15, qword ptr [rbp - 0x78]
    r15 = v4526;

    // 0x14277ba1b: mov r10, qword ptr [rbp - 0xf0]
    r10 = v2990;

    // 0x14277ba22: mov rdx, r10
    rdx = v7740;

    // 0x14277ba25: sub rdx, r14
    rdx = t251;

    // 0x14277ba28: sub rdx, rcx
    rdx = v7744;

    // 0x14277ba2b: imul rdx, rax
    rdx = t252;

    // 0x14277ba2f: add rdx, rcx
    rdx = v7760;

    // 0x14277ba32: add rdx, r14
    rdx = t253;

    // 0x14277ba44: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3783;

    // 0x14277ba4e: mov r11, qword ptr [rbp - 0xe0]
    r11 = v2913;

    // 0x14277ba55: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3003;

    // 0x14277ba77: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3552;

    // 0x14277ba7e: or rdi, rdx
    rdi = v7838;

    // 0x14277ba81: or rdi, r9
    rdi = v7706;

    // 0x14277ba84: mov r13, qword ptr [rbp - 0x18]
    r13 = v5217;

    // 0x14277ba88: or rdi, r13
    rdi = t254;

    // 0x14277ba8b: mov r9, qword ptr [rbp - 0x58]
    r9 = v6601;

    // 0x14277ba8f: or rdi, r9
    rdi = v7863;

    // 0x14277ba92: or rdi, r8
    rdi = v7872;

    // 0x14277ba95: imul rdi, rsi
    rdi = t255;

    // 0x14277ba99: mov r8, rdi
    r8 = v7886;

    // 0x14277baac: add rdi, r8
    rdi = t256;

    // 0x14277bab4: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3016;

    // 0x14277babb: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3044;

    // 0x14277bac2: sub rdi, rsi
    rdi = t257;

    // 0x14277bac9: add rdi, rsi
    rdi = v7929;

    // 0x14277bad1: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2977;

    // 0x14277bad5: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3029;

    // 0x14277bad9: sub rsi, rdi
    rsi = t258;

    // 0x14277bae0: add rsi, rdi
    rsi = v7966;

    // 0x14277bb06: mov rsi, qword ptr [rbp - 0x118]
    rsi = v2851;

    // 0x14277bb0d: or rsi, rdx
    rsi = v8015;

    // 0x14277bb10: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5661;

    // 0x14277bb14: or rsi, rbx
    rsi = v8017;

    // 0x14277bb17: imul rsi, rdi
    rsi = v8007;

    // 0x14277bb1b: mov rdi, rsi
    rdi = v8033;

    // 0x14277bb46: mov r9, qword ptr [rbp - 0x110]
    r9 = v3111;

    // 0x14277bb4d: lea rdi, [r9 + rdx]
    rdi = t259;

    // 0x14277bb5b: and r8, rdi
    r8 = t260;

    // 0x14277bb5e: mov rdi, r9
    rdi = v8065;

    // 0x14277bb61: shr rdi, 0x29
    rdi = t261;

    // 0x14277bb68: adc edi, -1
    rdi = t262;

    // 0x14277bb73: shl rdi, 0x29
    rdi = t263;

    // 0x14277bb77: or rdi, r8
    rdi = t264;

    // 0x14277bb84: imul rdx, rdi
    rdx = t265;

    // 0x14277bb88: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3057;

    // 0x14277bb8c: sub rdx, rsi
    rdx = v8131;

    // 0x14277bb8f: mov r8, qword ptr [rbp - 0x20]
    r8 = v5588;

    // 0x14277bb97: sub rdi, rsi
    rdi = v8122;

    // 0x14277bb9a: add rsi, rdx
    rsi = v8147;

    // 0x14277bb9d: sub rdi, rdx
    rdi = v8151;

    // 0x14277bba4: add rdi, rsi
    rdi = v8159;

    // 0x14277bbaf: mov edx, r10d
    rdx = t266;

    // 0x14277bbbc: imul rsi, rdx
    rsi = t267;

    // 0x14277bbc0: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3085;

    // 0x14277bbc7: sub rsi, rdi
    rsi = t268;

    // 0x14277bbce: mov r10, r8
    r10 = v8145;

    // 0x14277bbd1: sub rdx, rdi
    rdx = t269;

    // 0x14277bbd4: add rdi, rsi
    rdi = v8207;

    // 0x14277bbd7: sub rdx, rsi
    rdx = v8223;

    // 0x14277bbde: add rdx, rdi
    rdx = v8231;

    // 0x14277bc13: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2805;

    // 0x14277bc1a: add rdi, rcx
    rdi = t270;

    // 0x14277bc1d: add rcx, r9
    rcx = t271;

    // 0x14277bc20: sub rdi, rdx
    rdi = t272;

    // 0x14277bc23: imul rsi, r15
    rsi = v8289;

    // 0x14277bc27: sub rcx, rdx
    rcx = t273;

    // 0x14277bc2a: sub rcx, rsi
    rcx = t274;

    // 0x14277bc2d: imul rcx, rax
    rcx = t275;

    // 0x14277bc31: or rax, r15
    rax = t276;

    // 0x14277bc34: imul rax, rdi
    rax = t277;

    // 0x14277bc48: add rax, rdi
    rax = t278;

    // 0x14277bc56: add rsi, rcx
    rsi = t279;

    // 0x14277bc6b: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2792;

    // 0x14277bc83: add rcx, rax
    rcx = v8448;

    // 0x14277bc9b: add rax, qword ptr [rbp - 0x50]
    rax = t280;

    // 0x14277bca7: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4311;

    // 0x14277bcae: mov rax, r9
    rax = v8498;

    // 0x14277bcbb: imul r9, rcx
    r9 = t281;

    // 0x14277bcc9: add rcx, r9
    rcx = t282;

    // 0x14277bccc: imul rcx, r15
    rcx = v8510;

    // 0x14277bcd0: sub r9, rcx
    r9 = t283;

    // 0x14277bcdd: add rdx, r9
    rdx = t284;

    // 0x14277bcef: imul rax, rsi
    rax = t285;

    // 0x14277bcf3: sub r9, rdx
    r9 = v8522;

    // 0x14277bcf6: add rsi, r9
    rsi = t286;

    // 0x14277bcf9: imul rsi, qword ptr [rbp - 0x68]
    rsi = v8558;

    // 0x14277bcfe: sub r9, rsi
    r9 = t287;

    // 0x14277bd0b: add rdi, r9
    rdi = t288;

    // 0x14277bd0e: imul rdi, r13
    rdi = t289;

    // 0x14277bd12: sub r9, rdi
    r9 = t290;

    // 0x14277bd1f: add r8, r9
    r8 = t291;

    // 0x14277bd26: sub r9, r8
    r9 = v8592;

    // 0x14277bd29: mov r10, r9
    r10 = v8614;

    // 0x14277bd36: add r9, r10
    r9 = t292;

    // 0x14277bd3d: add rax, qword ptr [rbp - 0x108]
    rax = t293;

    // 0x14277bd44: add rax, rcx
    rax = t294;

    // 0x14277bd47: add rax, rdx
    rax = v8646;

    // 0x14277bd4a: add rax, rsi
    rax = t295;

    // 0x14277bd4d: add rax, rdi
    rax = t296;

    // 0x14277bd50: add rax, r8
    rax = v8670;

    // 0x14277bd53: add rax, r9
    rax = v8678;

    // 0x14277bd60: add rcx, rax
    rcx = t297;

    // 0x14277bd63: add rcx, qword ptr [rbp - 8]
    rcx = t298;

    // 0x14277bd6e: pop rbp
    rbp = v2057;

    // 0x14043cb7d: mov rsp, r12
    rsp = v7579;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6641;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7772;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7910;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7945;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7980;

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
    rax = v8179;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8251;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8386;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8413;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043cb8d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t299;
    *(uint8_t*)0x7fff001fee4e = t300;
    *(uint8_t*)0x7fff001fee4d = t301;
    *(uint8_t*)0x7fff001fee4c = t302;
    *(uint8_t*)0x7fff001fee4b = t303;
    *(uint8_t*)0x7fff001fee4a = t304;
    *(uint8_t*)0x7fff001fee49 = t305;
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
    *(uint8_t*)0x7fff001fee77 = t306;
    *(uint8_t*)0x7fff001fee76 = t307;
    *(uint8_t*)0x7fff001fee75 = t308;
    *(uint8_t*)0x7fff001fee74 = t309;
    *(uint8_t*)0x7fff001fee73 = t310;
    *(uint8_t*)0x7fff001fee72 = t311;
    *(uint8_t*)0x7fff001fee71 = t312;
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
    *(uint8_t*)0x7fff001fee97 = t313;
    *(uint8_t*)0x7fff001fee96 = t314;
    *(uint8_t*)0x7fff001fee95 = t315;
    *(uint8_t*)0x7fff001fee94 = t316;
    *(uint8_t*)0x7fff001fee93 = t317;
    *(uint8_t*)0x7fff001fee92 = t318;
    *(uint8_t*)0x7fff001fee91 = t319;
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
    *(uint8_t*)0x7fff001feecf = t320;
    *(uint8_t*)0x7fff001feece = t321;
    *(uint8_t*)0x7fff001feecd = t322;
    *(uint8_t*)0x7fff001feecc = t323;
    *(uint8_t*)0x7fff001feecb = t324;
    *(uint8_t*)0x7fff001feeca = t325;
    *(uint8_t*)0x7fff001feec9 = t326;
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
    *(uint8_t*)0x7fff001fee27 = t327;
    *(uint8_t*)0x7fff001fee26 = t328;
    *(uint8_t*)0x7fff001fee25 = t329;
    *(uint8_t*)0x7fff001fee24 = t330;
    *(uint8_t*)0x7fff001fee23 = t331;
    *(uint8_t*)0x7fff001fee22 = t332;
    *(uint8_t*)0x7fff001fee21 = t333;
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
    *(uint8_t*)0x7fff001fef2f = t334;
    *(uint8_t*)0x7fff001fef2e = t335;
    *(uint8_t*)0x7fff001fef2d = t336;
    *(uint8_t*)0x7fff001fef2c = t337;
    *(uint8_t*)0x7fff001fef2b = t338;
    *(uint8_t*)0x7fff001fef2a = t339;
    *(uint8_t*)0x7fff001fef29 = t340;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t341;
    *(uint8_t*)0x7fff001fef3e = t342;
    *(uint8_t*)0x7fff001fef3d = t343;
    *(uint8_t*)0x7fff001fef3c = t344;
    *(uint8_t*)0x7fff001fef3b = t345;
    *(uint8_t*)0x7fff001fef3a = t346;
    *(uint8_t*)0x7fff001fef39 = t347;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t348;
    *(uint8_t*)0x7fff001fef46 = t349;
    *(uint8_t*)0x7fff001fef45 = t350;
    *(uint8_t*)0x7fff001fef44 = t351;
    *(uint8_t*)0x7fff001fef43 = t352;
    *(uint8_t*)0x7fff001fef42 = t353;
    *(uint8_t*)0x7fff001fef41 = t354;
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
    *(uint8_t*)0x7fff001fef67 = t355;
    *(uint8_t*)0x7fff001fef66 = t356;
    *(uint8_t*)0x7fff001fef65 = t357;
    *(uint8_t*)0x7fff001fef64 = t358;
    *(uint8_t*)0x7fff001fef63 = t359;
    *(uint8_t*)0x7fff001fef62 = t360;
    *(uint8_t*)0x7fff001fef61 = t361;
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
    *(uint8_t*)0x7fff001fef97 = t362;
    *(uint8_t*)0x7fff001fef96 = t363;
    *(uint8_t*)0x7fff001fef95 = t364;
    *(uint8_t*)0x7fff001fef94 = t365;
    *(uint8_t*)0x7fff001fef93 = t366;
    *(uint8_t*)0x7fff001fef92 = t367;
    *(uint8_t*)0x7fff001fef91 = t368;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t369;
    *(uint8_t*)0x7fff001fef9e = t370;
    *(uint8_t*)0x7fff001fef9d = t371;
    *(uint8_t*)0x7fff001fef9c = t372;
    *(uint8_t*)0x7fff001fef9b = t373;
    *(uint8_t*)0x7fff001fef9a = t374;
    *(uint8_t*)0x7fff001fef99 = t375;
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
    *(uint8_t*)0x7fff001fefb7 = t376;
    *(uint8_t*)0x7fff001fefb6 = t377;
    *(uint8_t*)0x7fff001fefb5 = t378;
    *(uint8_t*)0x7fff001fefb4 = t379;
    *(uint8_t*)0x7fff001fefb3 = t380;
    *(uint8_t*)0x7fff001fefb2 = t381;
    *(uint8_t*)0x7fff001fefb1 = t382;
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

    // 0x140413315: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14223e1d2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14223e1e3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14277ab28: push rbp
    *(uint8_t*)0x7fff001fee37 = t355;
    *(uint8_t*)0x7fff001fee36 = t356;
    *(uint8_t*)0x7fff001fee35 = t357;
    *(uint8_t*)0x7fff001fee34 = t358;
    *(uint8_t*)0x7fff001fee33 = t359;
    *(uint8_t*)0x7fff001fee32 = t360;
    *(uint8_t*)0x7fff001fee31 = t361;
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
    *(uint8_t*)0x7fff001feda7 = t383;
    *(uint8_t*)0x7fff001feda6 = t384;
    *(uint8_t*)0x7fff001feda5 = t385;
    *(uint8_t*)0x7fff001feda4 = t386;
    *(uint8_t*)0x7fff001feda3 = t387;
    *(uint8_t*)0x7fff001feda2 = t388;
    *(uint8_t*)0x7fff001feda1 = t389;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x14277ab71: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xee6289ac70a2f0cf;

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
    *(bytes<0>*)<sym> = 0xee6289ac70a2f0d0;

    // 0x14277ab9d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xddd0e0aef5f7a6;

    // 0x14277aba4: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2900;

    // 0x14277abba: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xddd0e0aef5f7a5;

    // 0x14277abf1: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t390;
    *(uint8_t*)0x7fff001fedc6 = t391;
    *(uint8_t*)0x7fff001fedc5 = t392;
    *(uint8_t*)0x7fff001fedc4 = t393;
    *(uint8_t*)0x7fff001fedc3 = t394;
    *(uint8_t*)0x7fff001fedc2 = t395;
    *(uint8_t*)0x7fff001fedc1 = t396;
    *(uint64_t*)0x7fff001fedc0 = v2977;

    // 0x14277abfa: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t397;
    *(uint8_t*)0x7fff001fed46 = t398;
    *(uint8_t*)0x7fff001fed45 = t399;
    *(uint8_t*)0x7fff001fed44 = t400;
    *(uint8_t*)0x7fff001fed43 = t401;
    *(uint8_t*)0x7fff001fed42 = t402;
    *(uint8_t*)0x7fff001fed41 = t403;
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
    *(uint8_t*)0x7fff001fed3f = t404;
    *(uint8_t*)0x7fff001fed3e = t405;
    *(uint8_t*)0x7fff001fed3d = t406;
    *(uint8_t*)0x7fff001fed3c = t407;
    *(uint8_t*)0x7fff001fed3b = t408;
    *(uint8_t*)0x7fff001fed3a = t409;
    *(uint8_t*)0x7fff001fed39 = t410;
    *(uint64_t*)0x7fff001fed38 = v3016;

    // 0x14277ac1e: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t411;
    *(uint8_t*)0x7fff001fedd6 = t412;
    *(uint8_t*)0x7fff001fedd5 = t413;
    *(uint8_t*)0x7fff001fedd4 = t414;
    *(uint8_t*)0x7fff001fedd3 = t415;
    *(uint8_t*)0x7fff001fedd2 = t416;
    *(uint8_t*)0x7fff001fedd1 = t417;
    *(uint64_t*)0x7fff001fedd0 = v3029;

    // 0x14277ac32: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t418;
    *(uint8_t*)0x7fff001fed36 = t419;
    *(uint8_t*)0x7fff001fed35 = t420;
    *(uint8_t*)0x7fff001fed34 = t421;
    *(uint8_t*)0x7fff001fed33 = t422;
    *(uint8_t*)0x7fff001fed32 = t423;
    *(uint8_t*)0x7fff001fed31 = t424;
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
    *(uint8_t*)0x7fff001feddf = t425;
    *(uint8_t*)0x7fff001fedde = t426;
    *(uint8_t*)0x7fff001feddd = t427;
    *(uint8_t*)0x7fff001feddc = t428;
    *(uint8_t*)0x7fff001feddb = t429;
    *(uint8_t*)0x7fff001fedda = t430;
    *(uint8_t*)0x7fff001fedd9 = t431;
    *(uint64_t*)0x7fff001fedd8 = v3072;

    // 0x14277ac61: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t432;
    *(uint8_t*)0x7fff001fedae = t433;
    *(uint8_t*)0x7fff001fedad = t434;
    *(uint8_t*)0x7fff001fedac = t435;
    *(uint8_t*)0x7fff001fedab = t436;
    *(uint8_t*)0x7fff001fedaa = t437;
    *(uint8_t*)0x7fff001feda9 = t438;
    *(uint64_t*)0x7fff001feda8 = v3085;

    // 0x14277ac70: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t439;
    *(uint8_t*)0x7fff001fee16 = t440;
    *(uint8_t*)0x7fff001fee15 = t441;
    *(uint8_t*)0x7fff001fee14 = t442;
    *(uint8_t*)0x7fff001fee13 = t443;
    *(uint8_t*)0x7fff001fee12 = t444;
    *(uint8_t*)0x7fff001fee11 = t445;
    *(uint64_t*)0x7fff001fee10 = v3098;

    // 0x14277ac7c: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t446;
    *(uint8_t*)0x7fff001fed26 = t447;
    *(uint8_t*)0x7fff001fed25 = t448;
    *(uint8_t*)0x7fff001fed24 = t449;
    *(uint8_t*)0x7fff001fed23 = t450;
    *(uint8_t*)0x7fff001fed22 = t451;
    *(uint8_t*)0x7fff001fed21 = t452;
    *(uint64_t*)0x7fff001fed20 = v3111;

    // 0x14277ac87: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3124;

    // 0x14277ac8f: mov qword ptr [rdi + r15], r11
    *(uint8_t*)0x7fff001fed97 = t425;
    *(uint8_t*)0x7fff001fed96 = t426;
    *(uint8_t*)0x7fff001fed95 = t427;
    *(uint8_t*)0x7fff001fed94 = t428;
    *(uint8_t*)0x7fff001fed93 = t429;
    *(uint8_t*)0x7fff001fed92 = t430;
    *(uint8_t*)0x7fff001fed91 = t431;
    *(uint64_t*)0x7fff001fed90 = v3072;

    // 0x14277acb4: mov qword ptr [r8 + r15], r10
    *(uint8_t*)0x7fff001fed97 = t404;
    *(uint8_t*)0x7fff001fed96 = t405;
    *(uint8_t*)0x7fff001fed95 = t406;
    *(uint8_t*)0x7fff001fed94 = t407;
    *(uint8_t*)0x7fff001fed93 = t408;
    *(uint8_t*)0x7fff001fed92 = t409;
    *(uint8_t*)0x7fff001fed91 = t410;
    *(uint64_t*)0x7fff001fed90 = v3016;

    // 0x14277acd9: mov qword ptr [r8 + r15], rsi
    *(uint8_t*)0x7fff001fed97 = t453;
    *(uint8_t*)0x7fff001fed96 = t454;
    *(uint8_t*)0x7fff001fed95 = t455;
    *(uint8_t*)0x7fff001fed94 = t456;
    *(uint8_t*)0x7fff001fed93 = t457;
    *(uint8_t*)0x7fff001fed92 = t458;
    *(uint8_t*)0x7fff001fed91 = t459;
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
    *(bytes<0>*)<sym> = 0x22f57aefb4d4a919;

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
    *(bytes<0>*)<sym> = 0x22f57aefb4d4a91a;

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
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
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
    *(bytes<0>*)<sym> = t460;

    // 0x14277b083: and ecx, r9d
    *(bytes<0>*)<sym> = t461;

    // 0x14277b089: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t462;
    *(uint8_t*)0x7fff001fed5e = t463;
    *(uint8_t*)0x7fff001fed5d = t464;
    *(uint8_t*)0x7fff001fed5c = t465;
    *(uint8_t*)0x7fff001fed5b = t466;
    *(uint8_t*)0x7fff001fed5a = t467;
    *(uint8_t*)0x7fff001fed59 = t468;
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
    *(uint8_t*)0x7fff001fed7f = 0xc6;
    *(uint8_t*)0x7fff001fed7e = 0x77;
    *(uint8_t*)0x7fff001fed7d = 0x6b;
    *(uint8_t*)0x7fff001fed7c = 0x3a;
    *(uint8_t*)0x7fff001fed7b = 0x5e;
    *(uint8_t*)0x7fff001fed7a = 0x83;
    *(uint8_t*)0x7fff001fed79 = 0x7d;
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
    *(uint8_t*)0x7fff001fed97 = t469;
    *(uint8_t*)0x7fff001fed96 = t470;
    *(uint8_t*)0x7fff001fed95 = t471;
    *(uint8_t*)0x7fff001fed94 = t472;
    *(uint8_t*)0x7fff001fed93 = t473;
    *(uint8_t*)0x7fff001fed92 = t474;
    *(uint8_t*)0x7fff001fed91 = t475;
    *(uint64_t*)0x7fff001fed90 = v3958;

    // 0x14277b33f: mov qword ptr [rsi + r12], rcx
    *(uint8_t*)0x7fff001fed97 = t476;
    *(uint8_t*)0x7fff001fed96 = t477;
    *(uint8_t*)0x7fff001fed95 = t478;
    *(uint8_t*)0x7fff001fed94 = t479;
    *(uint8_t*)0x7fff001fed93 = t480;
    *(uint8_t*)0x7fff001fed92 = t481;
    *(uint8_t*)0x7fff001fed91 = t482;
    *(uint64_t*)0x7fff001fed90 = v5131;

    // 0x14277b351: mov qword ptr [rsi + r12], rcx
    *(uint8_t*)0x7fff001fed97 = t483;
    *(uint8_t*)0x7fff001fed96 = t484;
    *(uint8_t*)0x7fff001fed95 = t485;
    *(uint8_t*)0x7fff001fed94 = t486;
    *(uint8_t*)0x7fff001fed93 = t487;
    *(uint8_t*)0x7fff001fed92 = t488;
    *(uint8_t*)0x7fff001fed91 = t489;
    *(uint64_t*)0x7fff001fed90 = v5146;

    // 0x14277b382: mov qword ptr [rcx + r12], rax
    *(uint8_t*)0x7fff001fed97 = t490;
    *(uint8_t*)0x7fff001fed96 = t491;
    *(uint8_t*)0x7fff001fed95 = t492;
    *(uint8_t*)0x7fff001fed94 = t493;
    *(uint8_t*)0x7fff001fed93 = t494;
    *(uint8_t*)0x7fff001fed92 = t495;
    *(uint8_t*)0x7fff001fed91 = t496;
    *(uint64_t*)0x7fff001fed90 = v5201;

    // 0x14277b386: and edx, r11d
    *(bytes<0>*)<sym> = t497;

    // 0x14277b389: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t498;
    *(uint8_t*)0x7fff001fee1e = t499;
    *(uint8_t*)0x7fff001fee1d = t500;
    *(uint8_t*)0x7fff001fee1c = t501;
    *(uint8_t*)0x7fff001fee1b = t502;
    *(uint8_t*)0x7fff001fee1a = t503;
    *(uint8_t*)0x7fff001fee19 = t504;
    *(uint64_t*)0x7fff001fee18 = v5217;

    // 0x14277b397: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t505;
    *(uint8_t*)0x7fff001fede6 = t506;
    *(uint8_t*)0x7fff001fede5 = t507;
    *(uint8_t*)0x7fff001fede4 = t508;
    *(uint8_t*)0x7fff001fede3 = t509;
    *(uint8_t*)0x7fff001fede2 = t510;
    *(uint8_t*)0x7fff001fede1 = t511;
    *(uint64_t*)0x7fff001fede0 = v5246;

    // 0x14277b4be: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5588;

    // 0x14277b536: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5661;

    // 0x14277b53d: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t512;
    *(uint8_t*)0x7fff001fee2e = t513;
    *(uint8_t*)0x7fff001fee2d = t514;
    *(uint8_t*)0x7fff001fee2c = t515;
    *(uint8_t*)0x7fff001fee2b = t516;
    *(uint8_t*)0x7fff001fee2a = t517;
    *(uint8_t*)0x7fff001fee29 = t518;
    *(uint64_t*)0x7fff001fee28 = v5771;

    // 0x14277b54a: mov eax, r15d
    *(bytes<0>*)<sym> = t519;

    // 0x14277b54d: and eax, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x14277b54f: add eax, eax
    *(bytes<0>*)<sym> = t521;

    // 0x14277b551: lea ebx, [r15 + rcx]
    *(bytes<0>*)<sym> = t522;

    // 0x14277b55a: and ebx, esi
    *(bytes<0>*)<sym> = t523;

    // 0x14277b55c: neg eax
    *(bytes<0>*)<sym> = t524;

    // 0x14277b55e: lea edx, [r15 + rax]
    *(bytes<0>*)<sym> = t525;

    // 0x14277b562: add edx, 0x3970967
    *(bytes<0>*)<sym> = t526;

    // 0x14277b568: and edx, esi
    *(bytes<0>*)<sym> = t527;

    // 0x14277b578: and esi, 0x661301a
    *(bytes<0>*)<sym> = t528;

    // 0x14277b580: cmp ebx, ecx
    *(bytes<0>*)<sym> = t529;

    // 0x14277b587: cmp edx, ebx
    *(bytes<0>*)<sym> = t530;

    // 0x14277b58c: add edi, eax
    *(bytes<0>*)<sym> = t531;

    // 0x14277b594: lea r8d, [rdi + r9]
    *(bytes<0>*)<sym> = t532;

    // 0x14277b59b: sub r8d, esi
    *(bytes<0>*)<sym> = t533;

    // 0x14277b59e: sub r8d, ecx
    *(bytes<0>*)<sym> = t534;

    // 0x14277b5b1: and ebx, r8d
    *(bytes<0>*)<sym> = t535;

    // 0x14277b5b4: and r10d, r8d
    *(bytes<0>*)<sym> = t536;

    // 0x14277b5cf: cmp ebx, r9d
    *(bytes<0>*)<sym> = t537;

    // 0x14277b5d6: test edi, 0xfffffff
    *(bytes<0>*)<sym> = t538;

    // 0x14277b5e6: cmp r10d, ebx
    *(bytes<0>*)<sym> = t539;

    // 0x14277b5ec: or esi, ecx
    *(bytes<0>*)<sym> = t540;

    // 0x14277b5ee: neg esi
    *(bytes<0>*)<sym> = t541;

    // 0x14277b5f0: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t542;

    // 0x14277b609: movzx eax, al
    *(bytes<0>*)<sym> = t543;
    *(bytes<0>*)<sym> = t544;

    // 0x14277b625: mov ebx, r15d
    *(bytes<0>*)<sym> = t519;

    // 0x14277b628: and ebx, edi
    *(bytes<0>*)<sym> = t545;

    // 0x14277b62a: mov eax, r15d
    *(bytes<0>*)<sym> = t519;

    // 0x14277b62d: and eax, 0x13970967
    *(bytes<0>*)<sym> = t546;

    // 0x14277b632: add eax, eax
    *(bytes<0>*)<sym> = t547;

    // 0x14277b634: lea r9d, [r15 + 0x53970967]
    *(bytes<0>*)<sym> = t548;

    // 0x14277b63b: and r9d, edi
    *(bytes<0>*)<sym> = t549;

    // 0x14277b63e: neg eax
    *(bytes<0>*)<sym> = t550;

    // 0x14277b640: add eax, r15d
    *(bytes<0>*)<sym> = t551;

    // 0x14277b643: add eax, 0x53970967
    *(bytes<0>*)<sym> = t552;

    // 0x14277b648: and eax, edi
    *(bytes<0>*)<sym> = t553;

    // 0x14277b651: mov esi, ecx
    *(bytes<0>*)<sym> = t554;

    // 0x14277b653: and esi, edi
    *(bytes<0>*)<sym> = t555;

    // 0x14277b662: and r8d, 0x7acc2603
    *(bytes<0>*)<sym> = t556;

    // 0x14277b66b: cmp eax, r9d
    *(bytes<0>*)<sym> = t557;

    // 0x14277b672: cmp r9d, ebx
    *(bytes<0>*)<sym> = t558;

    // 0x14277b675: adc ecx, 0x7d661301
    *(bytes<0>*)<sym> = t559;

    // 0x14277b67e: sub r9d, r8d
    *(bytes<0>*)<sym> = t560;

    // 0x14277b681: sub r9d, edi
    *(bytes<0>*)<sym> = t561;

    // 0x14277b68e: and ebx, r11d
    *(bytes<0>*)<sym> = t562;

    // 0x14277b69f: and ecx, r11d
    *(bytes<0>*)<sym> = t563;

    // 0x14277b6a2: cmp ebx, ecx
    *(bytes<0>*)<sym> = t564;

    // 0x14277b6a7: add r8d, edi
    *(bytes<0>*)<sym> = t565;

    // 0x14277b6aa: neg r8d
    *(bytes<0>*)<sym> = t566;

    // 0x14277b6ad: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t567;

    // 0x14277b6c1: cmp ecx, esi
    *(bytes<0>*)<sym> = t568;

    // 0x14277b6d6: mov qword ptr [rsi + r8], rcx
    *(uint8_t*)0x7fff001fed97 = 0xf5;
    *(uint8_t*)0x7fff001fed96 = 0x28;
    *(uint8_t*)0x7fff001fed95 = 0xb1;
    *(uint8_t*)0x7fff001fed94 = 0x39;
    *(uint8_t*)0x7fff001fed93 = 0xa5;
    *(uint8_t*)0x7fff001fed92 = 0xf2;
    *(uint8_t*)0x7fff001fed91 = 0x6d;
    *(uint64_t*)0x7fff001fed90 = v6450;

    // 0x14277b6e0: movzx ecx, r9b
    *(bytes<0>*)<sym> = t569;
    *(bytes<0>*)<sym> = t570;

    // 0x14277b733: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6601;

    // 0x14277b73b: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t571;
    *(uint8_t*)0x7fff001fedee = t572;
    *(uint8_t*)0x7fff001feded = t573;
    *(uint8_t*)0x7fff001fedec = t574;
    *(uint8_t*)0x7fff001fedeb = t502;
    *(uint8_t*)0x7fff001fedea = t503;
    *(uint8_t*)0x7fff001fede9 = t504;
    *(uint64_t*)0x7fff001fede8 = v6619;

    // 0x14277b777: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6693;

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
    *(bytes<0>*)<sym> = v6693;

    // 0x14277b857: mov qword ptr [r10 + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v7059;

    // 0x14277b860: cmp r11, r8
    *(bytes<0>*)<sym> = v6737;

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
    *(uint8_t*)0x7fff001fee47 = t575;
    *(uint8_t*)0x7fff001fee46 = t576;
    *(uint8_t*)0x7fff001fee45 = t577;
    *(uint8_t*)0x7fff001fee44 = t578;
    *(uint8_t*)0x7fff001fee43 = t579;
    *(uint8_t*)0x7fff001fee42 = t580;
    *(uint8_t*)0x7fff001fee41 = t581;
    *(uint64_t*)0x7fff001fee40 = v7581;

    // 0x14277b9b4: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t582;
    *(uint8_t*)0x7fff001fee4e = t583;
    *(uint8_t*)0x7fff001fee4d = t584;
    *(uint8_t*)0x7fff001fee4c = t585;
    *(uint8_t*)0x7fff001fee4b = t586;
    *(uint8_t*)0x7fff001fee4a = t587;
    *(uint8_t*)0x7fff001fee49 = t588;
    *(uint64_t*)0x7fff001fee48 = v6641;

    // 0x14277b9c9: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14277ba35: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t589;
    *(uint8_t*)0x7fff001fee76 = t590;
    *(uint8_t*)0x7fff001fee75 = t591;
    *(uint8_t*)0x7fff001fee74 = t592;
    *(uint8_t*)0x7fff001fee73 = t593;
    *(uint8_t*)0x7fff001fee72 = t594;
    *(uint8_t*)0x7fff001fee71 = t595;
    *(uint64_t*)0x7fff001fee70 = v7772;

    // 0x14277baaf: mov qword ptr [r12 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t596;
    *(uint8_t*)0x7fff001fee8e = t597;
    *(uint8_t*)0x7fff001fee8d = t598;
    *(uint8_t*)0x7fff001fee8c = t599;
    *(uint8_t*)0x7fff001fee8b = t600;
    *(uint8_t*)0x7fff001fee8a = t601;
    *(uint8_t*)0x7fff001fee89 = t602;
    *(uint64_t*)0x7fff001fee88 = v7910;

    // 0x14277bacc: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t603;
    *(uint8_t*)0x7fff001fee96 = t604;
    *(uint8_t*)0x7fff001fee95 = t605;
    *(uint8_t*)0x7fff001fee94 = t606;
    *(uint8_t*)0x7fff001fee93 = t607;
    *(uint8_t*)0x7fff001fee92 = t608;
    *(uint8_t*)0x7fff001fee91 = t609;
    *(uint64_t*)0x7fff001fee90 = v7945;

    // 0x14277bae3: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t610;
    *(uint8_t*)0x7fff001feece = t611;
    *(uint8_t*)0x7fff001feecd = t612;
    *(uint8_t*)0x7fff001feecc = t613;
    *(uint8_t*)0x7fff001feecb = t614;
    *(uint8_t*)0x7fff001feeca = t615;
    *(uint8_t*)0x7fff001feec9 = t616;
    *(uint64_t*)0x7fff001feec8 = v7980;

    // 0x14277bb65: cmp r8, rdx
    *(bytes<0>*)<sym> = t617;

    // 0x14277bb68: adc edi, -1
    *(bytes<0>*)<sym> = t618;

    // 0x14277bb6b: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8055;

    // 0x14277bba7: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8179;

    // 0x14277bbaf: mov edx, r10d
    *(bytes<0>*)<sym> = t619;

    // 0x14277bbe1: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t620;
    *(uint8_t*)0x7fff001fef66 = t621;
    *(uint8_t*)0x7fff001fef65 = t622;
    *(uint8_t*)0x7fff001fef64 = t623;
    *(uint8_t*)0x7fff001fef63 = t624;
    *(uint8_t*)0x7fff001fef62 = t625;
    *(uint8_t*)0x7fff001fef61 = t626;
    *(uint64_t*)0x7fff001fef60 = v8251;

    // 0x14277bc4b: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t627;
    *(uint8_t*)0x7fff001fef9e = t628;
    *(uint8_t*)0x7fff001fef9d = t629;
    *(uint8_t*)0x7fff001fef9c = t630;
    *(uint8_t*)0x7fff001fef9b = t631;
    *(uint8_t*)0x7fff001fef9a = t632;
    *(uint8_t*)0x7fff001fef99 = t633;
    *(uint64_t*)0x7fff001fef98 = v8386;

    // 0x14277bc59: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t634;
    *(uint8_t*)0x7fff001fefb6 = t635;
    *(uint8_t*)0x7fff001fefb5 = t636;
    *(uint8_t*)0x7fff001fefb4 = t637;
    *(uint8_t*)0x7fff001fefb3 = t638;
    *(uint8_t*)0x7fff001fefb2 = t639;
    *(uint8_t*)0x7fff001fefb1 = t640;
    *(uint64_t*)0x7fff001fefb0 = v8413;

    // 0x14277bc86: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xfe;
    *(uint8_t*)0x7fff001fefde = 0x5a;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x35;
    *(uint8_t*)0x7fff001fefdb = 0xdb;
    *(uint8_t*)0x7fff001fefda = 0xb7;
    *(uint8_t*)0x7fff001fefd9 = 0x56;
    *(uint64_t*)0x7fff001fefd8 = v8450;

    // 0x14277bc9f: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t641;
    *(uint8_t*)0x7fff001fefe6 = t642;
    *(uint8_t*)0x7fff001fefe5 = t643;
    *(uint8_t*)0x7fff001fefe4 = t644;
    *(uint8_t*)0x7fff001fefe3 = t645;
    *(uint8_t*)0x7fff001fefe2 = t646;
    *(uint8_t*)0x7fff001fefe1 = t647;
    *(uint64_t*)0x7fff001fefe0 = v8479;

    // 0x14043cb80: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xcb;
    *(uint64_t*)0x7fff001fee38 = 0x14043cb85;

    // 0x14043cb8d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xcb;
    *(uint64_t*)0x7fff001feff8 = 0x14043cb91;

    // 0x15e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
