# Devirtualized pseudocode — chain driver_1403ef7bb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ef7bb` |
| seed | `0xaea49b88d776d310` |
| insns_emulated | `4000` |
| expected_insns | `1148` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8d05f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1084 |
| raw mem_writes | 6781 |
| stmts after lifting | 7865 |
| constant-only writes before fold | 6880 |
| constant-only writes after fold  | 6880 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 6255 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8d061
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3223)
    t2 = zext<?>(v3226)
    t3 = zext<?>(v3236)
    t4 = concat(0x0, 0x0, 0x0, 0x0, v3245, v3246, v3247, v3311)
    t5 = zext<?>(v3475)
    t6 = zext<?>(v3478)
    t7 = zext<?>(v3486)
    t8 = zext<?>(v3489)
    t9 = zext<?>(v3498)
   t10 = zext<?>(v3501)
   t11 = zext<?>(v3510)
   t12 = (v3518 >> 0x1f)
   t13 = zext<?>(v3538)
   t14 = zext<?>(v3541)
   t15 = (v3549 >> 0x1f)
   t16 = concat(0x0, (((~(v3578) & ~(v3582)) == 1) ? 0x1 : 0x0))
   t17 = concat(0x0, ((v3598 == 0) ? 0x1 : 0x0))
   t18 = zext<?>(v3602)
   t19 = zext<?>(v3611)
   t20 = zext<?>(v3614)
   t21 = zext<?>(v3623)
   t22 = (v3624 << 0x1f)
   t23 = (v3511 | v3645)
   t24 = zext<?>(v3659)
   t25 = zext<?>(v3668)
   t26 = (v3473 >> 0x3e)
   t27 = (v3465 >> 0x3e)
   t28 = concat(extract<63:8>(v3542), (((~(v3692) & ~(v3696)) == 1) ? 0x1 : 0x0))
   t29 = concat(extract<63:8>(v3615), ((v3705 == 1) ? 0x1 : 0x0))
   t30 = concat(0x0, ((((~(v3578) & ~(v3582)) == 1) ? 0x1 : 0x0) & ((v3705 == 1) ? 0x1 : 0x0)))
   t31 = concat(0x0, (((((~(v3578) & ~(v3582)) == 1) ? 0x1 : 0x0) & ((v3705 == 1) ? 0x1 : 0x0)) | (((~(v3692) & ~(v3696)) == 1) ? 0x1 : 0x0)))
   t32 = concat(extract<63:8>(v3660), ((v3728 == 0) ? 0x1 : 0x0))
   t33 = concat(extract<63:8>(v3542), ((v3728 == 1) ? 0x1 : 0x0))
   t34 = concat(0x0, (((v3598 == 0) ? 0x1 : 0x0) & ((v3728 == 1) ? 0x1 : 0x0)))
   t35 = concat(0x0, ((((v3598 == 0) ? 0x1 : 0x0) & ((v3728 == 1) ? 0x1 : 0x0)) | ((v3728 == 0) ? 0x1 : 0x0)))
   t36 = concat(0x0, (((((v3598 == 0) ? 0x1 : 0x0) & ((v3728 == 1) ? 0x1 : 0x0)) | ((v3728 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3683)))
   t37 = concat(0x0, ((((((~(v3578) & ~(v3582)) == 1) ? 0x1 : 0x0) & ((v3705 == 1) ? 0x1 : 0x0)) | (((~(v3692) & ~(v3696)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3676)))
   t38 = concat(0x0, (((((((~(v3578) & ~(v3582)) == 1) ? 0x1 : 0x0) & ((v3705 == 1) ? 0x1 : 0x0)) | (((~(v3692) & ~(v3696)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3676)) - (((((v3598 == 0) ? 0x1 : 0x0) & ((v3728 == 1) ? 0x1 : 0x0)) | ((v3728 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3683))))
   t39 = zext<?>(v3773)
   t40 = (v3774 << 0x3e)
   t41 = (v3652 & v3783)
   t42 = (v3785 | v3776)
   t43 = (v3801 ^ v3799)
   t44 = (v3803 * v3799)
   t45 = (v3814 >> 0x3c)
   t46 = (v3823 >> 0x20)
   t47 = (v3825 >> (zext<64>(extract<7:0>(v3816)) & 0x3f))
   t48 = (v3832 ^ v3810)
   t49 = (v3848 ^ v3846)
   t50 = (v3850 * v3846)
   t51 = (v3861 >> 0x3c)
   t52 = (v3870 >> 0x20)
   t53 = (v3872 >> (zext<64>(extract<7:0>(v3863)) & 0x3f))
   t54 = (v3839 * v3799)
   t55 = (v3879 ^ v3857)
   t56 = (v3890 * v3846)
   t57 = (v3886 ^ v3897)
   t58 = (v3910 ^ v3908)
   t59 = (v3912 * v3908)
   t60 = (v3923 >> 0x3c)
   t61 = (v3932 >> 0x20)
   t62 = (v3934 >> (zext<64>(extract<7:0>(v3925)) & 0x3f))
   t63 = (v3948 ^ v3901)
   t64 = (v3941 ^ v3919)
   t65 = (v3957 * v3908)
   t66 = (v3964 ^ v3897)
   t67 = (v3975 ^ v3968)
   t68 = (v3977 | v3950)
   t69 = (v3792 ^ v3991)
   t70 = (v3993 * v3991)
   t71 = (v4004 >> 0x3c)
   t72 = (v4013 >> 0x20)
   t73 = (v4015 >> (zext<64>(extract<7:0>(v4006)) & 0x3f))
   t74 = (v4022 ^ v4000)
   t75 = (v4029 * v3991)
   t76 = (v4036 ^ v3897)
   t77 = (v4047 ^ v4040)
   t78 = (v4049 | v3984)
   t79 = concat(0x0, 0x0, 0x0, 0x0, v3245, v3246, v3247, v4064)
   t80 = (v5850 ^ v5846)
   t81 = (v5852 * v5846)
   t82 = (v5863 >> 0x3c)
   t83 = (v5872 >> 0x20)
   t84 = (v5874 >> (zext<64>(extract<7:0>(v5865)) & 0x3f))
   t85 = (v5890 ^ v5888)
   t86 = (v5892 * v5888)
   t87 = (v5903 >> 0x3c)
   t88 = (v5912 >> 0x20)
   t89 = (v5914 >> (zext<64>(extract<7:0>(v5905)) & 0x3f))
   t90 = (v5881 ^ v5859)
   t91 = (v5928 * v5846)
   t92 = (v5921 ^ v5899)
   t93 = (v5939 * v5888)
   t94 = (v5946 ^ v5935)
   t95 = (v5957 ^ v5950)
   t96 = (v5968 ^ v5966)
   t97 = (v5970 * v5966)
   t98 = (v5981 >> 0x3c)
   t99 = (v5990 >> 0x20)
  t100 = (v5992 >> (zext<64>(extract<7:0>(v5983)) & 0x3f))
  t101 = (v5999 ^ v5977)
  t102 = (v6006 * v5966)
  t103 = (v6013 ^ v5935)
  t104 = (v6024 ^ v6017)
  t105 = (v6026 | v5959)
  t106 = concat(extract<63:8>(v5959), ((v6076 == 1) ? 0x1 : 0x0))
  t107 = (v6082 ^ v6080)
  t108 = (v6084 * v6080)
  t109 = (v6095 >> 0x3c)
  t110 = (v6104 >> 0x20)
  t111 = (v6106 >> (zext<64>(extract<7:0>(v6097)) & 0x3f))
  t112 = concat(extract<63:8>(v5959), 0x0)
  t113 = (v6113 ^ v6091)
  t114 = (v6127 * v6080)
  t115 = (v6134 ^ v5935)
  t116 = concat(0x0, ((v6160 == 1) ? 0x1 : 0x0))
  t117 = (v6166 ^ v6164)
  t118 = (v6179 * v6164)
  t119 = (v6190 >> 0x3c)
  t120 = (v6199 >> 0x20)
  t121 = (v6201 >> (zext<64>(extract<7:0>(v6192)) & 0x3f))
  t122 = (v6208 ^ v6186)
  t123 = (v6224 * v6164)
  t124 = (v6231 ^ v5935)
  t125 = (v6253 - v5838)
  t126 = (v6271 + v6263)
  t127 = (v6449 - v6451)
  t128 = (v5848 - v6481)
  t129 = (v6528 >> 0x1e)
  t130 = (v6530 - v6481)
  t131 = (v6632 >> 0x1e)
  t132 = zext<?>(v6643)
  t133 = zext<?>(v6646)
  t134 = zext<?>(v6654)
  t135 = zext<?>(v6663)
  t136 = (v6664 << 0x1e)
  t137 = zext<?>(v6681)
  t138 = zext<?>(v6686)
  t139 = (v6687 | v6674)
  t140 = zext<?>(v6710)
  t141 = zext<?>(v6718)
  t142 = zext<?>(v6721)
  t143 = zext<?>(v6729)
  t144 = zext<?>(v6737)
  t145 = zext<?>(v6740)
  t146 = concat(0x0, (((~(v6757) & ~(v6761)) == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v6765)
  t148 = zext<?>(v6774)
  t149 = zext<?>(v6783)
  t150 = concat(0x3fffff, (((~(v6793) & ~(v6797)) == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v6801)
  t152 = concat(extract<63:8>(v6802), ((v6815 == 1) ? 0x1 : 0x0))
  t153 = concat(0x0, ((((~(v6757) & ~(v6761)) == 1) ? 0x1 : 0x0) & ((v6815 == 1) ? 0x1 : 0x0)))
  t154 = concat(0x0, (((((~(v6757) & ~(v6761)) == 1) ? 0x1 : 0x0) & ((v6815 == 1) ? 0x1 : 0x0)) | (((~(v6793) & ~(v6797)) == 1) ? 0x1 : 0x0)))
  t155 = concat(0x0, ((((((~(v6757) & ~(v6761)) == 1) ? 0x1 : 0x0) & ((v6815 == 1) ? 0x1 : 0x0)) | (((~(v6793) & ~(v6797)) == 1) ? 0x1 : 0x0)) - zext<?>(v6835)))
  t156 = (v6849 & v6694)
  t157 = concat(0x0, -(((((((~(v6757) & ~(v6761)) == 1) ? 0x1 : 0x0) & ((v6815 == 1) ? 0x1 : 0x0)) | (((~(v6793) & ~(v6797)) == 1) ? 0x1 : 0x0)) - zext<?>(v6835))))
  t158 = zext<?>(v6867)
  t159 = (v6868 << 0x3c)
  t160 = (v6851 | v6870)
  t161 = (v6911 - v6877)
  t162 = (v6927 - v6877)
  t163 = (v6877 + v6923)
  t164 = (v6929 - v6923)
  t165 = (v6913 - v6923)
  t166 = (v7026 - v7020)
  t167 = (v7010 - v7020)
  t168 = (v7112 >> 0x2f)
  t169 = (v7110 - v7114)
  t170 = zext<?>(v7181)
  t171 = zext<?>(v7186)
  t172 = zext<?>(v7194)
  t173 = zext<?>(v7199)
  t174 = (v7175 + v7114)
  t175 = (v7216 - v7114)
  t176 = zext<?>(v7241)
  t177 = zext<?>(v7246)
  t178 = zext<?>(v7254)
  t179 = zext<?>(v7262)
  t180 = (v7272 >> 0x1f)
  t181 = (v7281 >> 0x1f)
  t182 = zext<?>(v7290)
  t183 = zext<?>(v7293)
  t184 = zext<?>(v7301)
  t185 = zext<?>(v7304)
  t186 = concat(0x0, (((~(v7321) & ~(v7325)) == 1) ? 0x1 : 0x0))
  t187 = concat(0x0, (((~(v7338) & ~(v7342)) == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v7346)
  t189 = zext<?>(v7357)
  t190 = zext<?>(v7365)
  t191 = zext<?>(v7374)
  t192 = zext<?>(v7383)
  t193 = (v7375 << 0x1f)
  t194 = (v7263 | v7391)
  t195 = (v7184 >> 0x3e)
  t196 = (v7179 >> 0x3e)
  t197 = zext<?>(v7419)
  t198 = concat(extract<63:8>(v7420), (extract<7:0>(v7412) | extract<7:0>(v7405)))
  t199 = concat(extract<63:8>(v7294), (((~(v7431) & ~(v7435)) == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v7439)
  t201 = concat(extract<63:8>(v7440), ((v7453 == 1) ? 0x1 : 0x0))
  t202 = concat(0x0, ((((~(v7321) & ~(v7325)) == 1) ? 0x1 : 0x0) & ((v7453 == 1) ? 0x1 : 0x0)))
  t203 = concat(0x0, (((((~(v7321) & ~(v7325)) == 1) ? 0x1 : 0x0) & ((v7453 == 1) ? 0x1 : 0x0)) | (((~(v7431) & ~(v7435)) == 1) ? 0x1 : 0x0)))
  t204 = concat(0x7fff001fee, (((~(v7473) & ~(v7477)) == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v7548)
  t206 = zext<?>(v7557)
  t207 = concat(extract<63:8>(v7520), ((v7571 == 1) ? 0x1 : 0x0))
  t208 = concat(extract<63:8>(v7412), (extract<7:0>(v7412) + extract<7:0>(v7405)))
  t209 = concat(extract<63:8>(v7412), ((extract<7:0>(v7412) + extract<7:0>(v7405)) + (((((~(v7321) & ~(v7325)) == 1) ? 0x1 : 0x0) & ((v7453 == 1) ? 0x1 : 0x0)) | (((~(v7431) & ~(v7435)) == 1) ? 0x1 : 0x0))))
  t210 = concat(0x0, ((((~(v7338) & ~(v7342)) == 1) ? 0x1 : 0x0) & ((v7571 == 1) ? 0x1 : 0x0)))
  t211 = concat(0x0, (((((~(v7338) & ~(v7342)) == 1) ? 0x1 : 0x0) & ((v7571 == 1) ? 0x1 : 0x0)) | (((~(v7473) & ~(v7477)) == 1) ? 0x1 : 0x0)))
  t212 = concat(0x0, ((((((~(v7338) & ~(v7342)) == 1) ? 0x1 : 0x0) & ((v7571 == 1) ? 0x1 : 0x0)) | (((~(v7473) & ~(v7477)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7412) | extract<7:0>(v7405))))
  t213 = concat(extract<63:8>(v7412), (((extract<7:0>(v7412) + extract<7:0>(v7405)) + (((((~(v7321) & ~(v7325)) == 1) ? 0x1 : 0x0) & ((v7453 == 1) ? 0x1 : 0x0)) | (((~(v7431) & ~(v7435)) == 1) ? 0x1 : 0x0))) - ((((((~(v7338) & ~(v7342)) == 1) ? 0x1 : 0x0) & ((v7571 == 1) ? 0x1 : 0x0)) | (((~(v7473) & ~(v7477)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7412) | extract<7:0>(v7405)))))
  t214 = (v7398 & v7621)
  t215 = zext<?>(v7631)
  t216 = (v7632 << 0x3e)
  t217 = (v7623 - v7114)
  t218 = (v7641 - v7237)
  t219 = (v7649 + v7634)
  t220 = (v7114 + v7237)
  t221 = (v7840 + v3465)
  t222 = (v7987 - v7862)
  t223 = (v8114 - v8116)
  t224 = (v8112 + v8144)
  t225 = (v8190 - v8186)
  t226 = (v8206 + v8198)
  t227 = (v8144 + v5848)
  t228 = (v8216 - v8186)
  t229 = (v8169 - v8236)
  t230 = (v8256 + v8236)
  t231 = (v8298 + v6235)
  t232 = extract<63:56>(v2048)
  t233 = extract<55:48>(v2048)
  t234 = extract<47:40>(v2048)
  t235 = extract<39:32>(v2048)
  t236 = extract<31:24>(v2048)
  t237 = extract<23:16>(v2048)
  t238 = extract<15:8>(v2048)
  t239 = extract<63:56>(v2050)
  t240 = extract<55:48>(v2050)
  t241 = extract<47:40>(v2050)
  t242 = extract<39:32>(v2050)
  t243 = extract<31:24>(v2050)
  t244 = extract<23:16>(v2050)
  t245 = extract<15:8>(v2050)
  t246 = extract<63:56>(v2054)
  t247 = extract<55:48>(v2054)
  t248 = extract<47:40>(v2054)
  t249 = extract<39:32>(v2054)
  t250 = extract<31:24>(v2054)
  t251 = extract<23:16>(v2054)
  t252 = extract<15:8>(v2054)
  t253 = extract<63:56>(v2058)
  t254 = extract<55:48>(v2058)
  t255 = extract<47:40>(v2058)
  t256 = extract<39:32>(v2058)
  t257 = extract<31:24>(v2058)
  t258 = extract<23:16>(v2058)
  t259 = extract<15:8>(v2058)
  t260 = extract<63:56>(v2056)
  t261 = extract<55:48>(v2056)
  t262 = extract<47:40>(v2056)
  t263 = extract<39:32>(v2056)
  t264 = extract<31:24>(v2056)
  t265 = extract<23:16>(v2056)
  t266 = extract<15:8>(v2056)
  t267 = extract<63:56>(v2051)
  t268 = extract<55:48>(v2051)
  t269 = extract<47:40>(v2051)
  t270 = extract<39:32>(v2051)
  t271 = extract<31:24>(v2051)
  t272 = extract<23:16>(v2051)
  t273 = extract<15:8>(v2051)
  t274 = extract<63:56>(v2053)
  t275 = extract<55:48>(v2053)
  t276 = extract<47:40>(v2053)
  t277 = extract<39:32>(v2053)
  t278 = extract<31:24>(v2053)
  t279 = extract<23:16>(v2053)
  t280 = extract<15:8>(v2053)
  t281 = extract<63:56>(v2055)
  t282 = extract<55:48>(v2055)
  t283 = extract<47:40>(v2055)
  t284 = extract<39:32>(v2055)
  t285 = extract<31:24>(v2055)
  t286 = extract<23:16>(v2055)
  t287 = extract<15:8>(v2055)
  t288 = extract<63:56>(v2057)
  t289 = extract<55:48>(v2057)
  t290 = extract<47:40>(v2057)
  t291 = extract<39:32>(v2057)
  t292 = extract<31:24>(v2057)
  t293 = extract<23:16>(v2057)
  t294 = extract<15:8>(v2057)
  t295 = extract<63:56>(v2403)
  t296 = extract<55:48>(v2403)
  t297 = extract<47:40>(v2403)
  t298 = extract<39:32>(v2403)
  t299 = extract<31:24>(v2403)
  t300 = extract<23:16>(v2403)
  t301 = extract<15:8>(v2403)
  t302 = extract<63:56>(v2059)
  t303 = extract<55:48>(v2059)
  t304 = extract<47:40>(v2059)
  t305 = extract<39:32>(v2059)
  t306 = extract<31:24>(v2059)
  t307 = extract<23:16>(v2059)
  t308 = extract<15:8>(v2059)
  t309 = extract<63:56>(v2049)
  t310 = extract<55:48>(v2049)
  t311 = extract<47:40>(v2049)
  t312 = extract<39:32>(v2049)
  t313 = extract<31:24>(v2049)
  t314 = extract<23:16>(v2049)
  t315 = extract<15:8>(v2049)
  t316 = extract<63:56>(v2844)
  t317 = extract<55:48>(v2844)
  t318 = extract<47:40>(v2844)
  t319 = extract<39:32>(v2844)
  t320 = extract<31:24>(v2844)
  t321 = extract<23:16>(v2844)
  t322 = extract<15:8>(v2844)
  t323 = extract<63:56>(v2857)
  t324 = extract<55:48>(v2857)
  t325 = extract<47:40>(v2857)
  t326 = extract<39:32>(v2857)
  t327 = extract<31:24>(v2857)
  t328 = extract<23:16>(v2857)
  t329 = extract<15:8>(v2857)
  t330 = extract<63:56>(v3018)
  t331 = extract<55:48>(v3018)
  t332 = extract<47:40>(v3018)
  t333 = extract<39:32>(v3018)
  t334 = extract<31:24>(v3018)
  t335 = extract<23:16>(v3018)
  t336 = extract<15:8>(v3018)
  t337 = extract<63:56>(v3046)
  t338 = extract<55:48>(v3046)
  t339 = extract<47:40>(v3046)
  t340 = extract<39:32>(v3046)
  t341 = extract<31:24>(v3046)
  t342 = extract<23:16>(v3046)
  t343 = extract<15:8>(v3046)
  t344 = extract<63:56>(v3072)
  t345 = extract<55:48>(v3072)
  t346 = extract<47:40>(v3072)
  t347 = extract<39:32>(v3072)
  t348 = extract<31:24>(v3072)
  t349 = extract<23:16>(v3072)
  t350 = extract<15:8>(v3072)
  t351 = extract<63:56>(v3085)
  t352 = extract<55:48>(v3085)
  t353 = extract<47:40>(v3085)
  t354 = extract<39:32>(v3085)
  t355 = extract<31:24>(v3085)
  t356 = extract<23:16>(v3085)
  t357 = extract<15:8>(v3085)
  t358 = extract<31:0>(v2844)
  t359 = (v3223 & 0xffffff00)
  t360 = (v3226 | 0x8f)
  t361 = extract<31:24>(v3236)
  t362 = extract<23:16>(v3236)
  t363 = extract<15:8>(v3236)
  t364 = extract<7:0>(v3236)
  t365 = extract<31:0>(v3473)
  t366 = (v3475 & 0x7fffffff)
  t367 = (v3486 - extract<31:0>(v3465))
  t368 = extract<31:0>(v3465)
  t369 = -(v3498)
  t370 = (v3489 & 0x7fffffff)
  t371 = extract<63:56>(v3008)
  t372 = extract<55:48>(v3008)
  t373 = extract<47:40>(v3008)
  t374 = extract<39:32>(v3008)
  t375 = extract<31:24>(v3008)
  t376 = extract<23:16>(v3008)
  t377 = extract<15:8>(v3008)
  t378 = extract<31:0>(v3531)
  t379 = (v3538 & 0x7fffffff)
  t380 = (v3478 - v3510)
  t381 = (v3501 & 0x7fffffff)
  t382 = (extract<31:0>(v3562) + extract<31:0>(v3600))
  t383 = extract<31:0>(v3584)
  t384 = (v3611 - v3602)
  t385 = (extract<31:0>(v3531) + v3614)
  t386 = -(v3602)
  t387 = (v3623 & 0x7fffffff)
  t388 = (v3541 - v3668)
  t389 = (v3614 & 0x7fffffff)
  t390 = (v3659 & 0x7fffffff)
  t391 = (((((((~(v3578) & ~(v3582)) == 1) ? 0x1 : 0x0) & ((v3705 == 1) ? 0x1 : 0x0)) | (((~(v3692) & ~(v3696)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3676)) - (((((v3598 == 0) ? 0x1 : 0x0) & ((v3728 == 1) ? 0x1 : 0x0)) | ((v3728 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3683)))
  t392 = zext<?>(v3772)
  t393 = ((v4061 == 0) ? 0x1 : 0x0)
  t394 = (v6138 - v6145)
  t395 = extract<63:56>(v6235)
  t396 = extract<55:48>(v6235)
  t397 = extract<47:40>(v6235)
  t398 = extract<39:32>(v6235)
  t399 = extract<31:24>(v6235)
  t400 = extract<23:16>(v6235)
  t401 = extract<15:8>(v6235)
  t402 = extract<63:56>(v6611)
  t403 = extract<55:48>(v6611)
  t404 = extract<47:40>(v6611)
  t405 = extract<39:32>(v6611)
  t406 = extract<31:24>(v6611)
  t407 = extract<23:16>(v6611)
  t408 = extract<15:8>(v6611)
  t409 = extract<31:0>(v6634)
  t410 = (v6643 | 0x1fffffff)
  t411 = (0x1fffffff + extract<31:0>(v6634))
  t412 = (v6654 - v6646)
  t413 = extract<31:0>(v6630)
  t414 = (v6681 & 0x3fffffff)
  t415 = (extract<31:0>(v6630) & 0x3fffffff)
  t416 = (v6718 & 0x3fffffff)
  t417 = (v6663 & 0x3fffffff)
  t418 = extract<31:0>((0xffffffffffffffff + v6684))
  t419 = (v6737 & 0x3fffffff)
  t420 = (v6710 - v6740)
  t421 = (extract<31:0>(v6634) + extract<31:0>(v6763))
  t422 = (v6765 + 0x1fffffff)
  t423 = (v6774 & 0x3fffffff)
  t424 = (v6729 - v6783)
  t425 = (v6646 + extract<31:0>(v6763))
  t426 = (v6801 & 0x3fffffff)
  t427 = (v6783 - v6721)
  t428 = -(((((((~(v6757) & ~(v6761)) == 1) ? 0x1 : 0x0) & ((v6815 == 1) ? 0x1 : 0x0)) | (((~(v6793) & ~(v6797)) == 1) ? 0x1 : 0x0)) - zext<?>(v6835)))
  t429 = zext<?>(v6866)
  t430 = extract<63:56>(v6987)
  t431 = extract<55:48>(v6987)
  t432 = extract<47:40>(v6987)
  t433 = extract<39:32>(v6987)
  t434 = extract<31:24>(v6987)
  t435 = extract<23:16>(v6987)
  t436 = extract<15:8>(v6987)
  t437 = extract<63:56>(v7127)
  t438 = extract<55:48>(v7127)
  t439 = extract<47:40>(v7127)
  t440 = extract<39:32>(v7127)
  t441 = extract<31:24>(v7127)
  t442 = extract<23:16>(v7127)
  t443 = extract<15:8>(v7127)
  t444 = extract<31:0>(v7179)
  t445 = (v7181 | extract<31:0>(v7184))
  t446 = extract<31:0>((v7179 + v7184))
  t447 = (v7194 - v7186)
  t448 = extract<63:56>(v7218)
  t449 = extract<55:48>(v7218)
  t450 = extract<47:40>(v7218)
  t451 = extract<39:32>(v7218)
  t452 = extract<31:24>(v7218)
  t453 = extract<23:16>(v7218)
  t454 = extract<15:8>(v7218)
  t455 = (v7241 & 0x7fffffff)
  t456 = (v7194 & 0x7fffffff)
  t457 = (v7199 & 0x7fffffff)
  t458 = extract<31:0>(v7283)
  t459 = (v7290 & 0x7fffffff)
  t460 = extract<31:0>((v7283 + v7274))
  t461 = (extract<31:0>(v7283) | extract<31:0>(v7274))
  t462 = (v7246 - v7254)
  t463 = (v7262 - v7254)
  t464 = (v7301 + extract<31:0>(v7327))
  t465 = (v7346 & 0x7fffffff)
  t466 = (v7346 - v7304)
  t467 = (v7365 - extract<31:0>(v7344))
  t468 = (0x7fffffff & v7374)
  t469 = extract<31:0>(v7412)
  t470 = (v7293 - v7357)
  t471 = (extract<31:0>(v7274) + extract<31:0>(v7327))
  t472 = (v7439 & 0x7fffffff)
  t473 = (v7383 - v7357)
  t474 = extract<63:56>(v7494)
  t475 = extract<55:48>(v7494)
  t476 = extract<47:40>(v7494)
  t477 = extract<39:32>(v7494)
  t478 = extract<31:24>(v7494)
  t479 = extract<23:16>(v7494)
  t480 = extract<15:8>(v7494)
  t481 = extract<63:56>(v7507)
  t482 = extract<55:48>(v7507)
  t483 = extract<47:40>(v7507)
  t484 = extract<39:32>(v7507)
  t485 = extract<31:24>(v7507)
  t486 = extract<23:16>(v7507)
  t487 = extract<15:8>(v7507)
  t488 = extract<63:56>(v7520)
  t489 = extract<55:48>(v7520)
  t490 = extract<47:40>(v7520)
  t491 = extract<39:32>(v7520)
  t492 = extract<31:24>(v7520)
  t493 = extract<23:16>(v7520)
  t494 = extract<15:8>(v7520)
  t495 = extract<63:56>(v7208)
  t496 = extract<55:48>(v7208)
  t497 = extract<47:40>(v7208)
  t498 = extract<39:32>(v7208)
  t499 = extract<31:24>(v7208)
  t500 = extract<23:16>(v7208)
  t501 = extract<15:8>(v7208)
  t502 = (v7304 + extract<31:0>(v7344))
  t503 = -(v7548)
  t504 = (v7557 & 0x7fffffff)
  t505 = (((extract<7:0>(v7412) + extract<7:0>(v7405)) + (((((~(v7321) & ~(v7325)) == 1) ? 0x1 : 0x0) & ((v7453 == 1) ? 0x1 : 0x0)) | (((~(v7431) & ~(v7435)) == 1) ? 0x1 : 0x0))) - ((((((~(v7338) & ~(v7342)) == 1) ? 0x1 : 0x0) & ((v7571 == 1) ? 0x1 : 0x0)) | (((~(v7473) & ~(v7477)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7412) | extract<7:0>(v7405))))
  t506 = zext<?>(v7630)
  t507 = extract<63:56>(v7701)
  t508 = extract<55:48>(v7701)
  t509 = extract<47:40>(v7701)
  t510 = extract<39:32>(v7701)
  t511 = extract<31:24>(v7701)
  t512 = extract<23:16>(v7701)
  t513 = extract<15:8>(v7701)
  t514 = extract<63:56>(v8458)
  t515 = extract<55:48>(v8458)
  t516 = extract<47:40>(v8458)
  t517 = extract<39:32>(v8458)
  t518 = extract<31:24>(v8458)
  t519 = extract<23:16>(v8458)
  t520 = extract<15:8>(v8458)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426833ba: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1412dcb73: mov rbp, rsp
    rbp = v2809;

    // 0x1412dcb7d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1412dcb88: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x1412dcb91: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1412dcb9a: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v2770;

    // 0x1412dcc04: mov rcx, r15
    rcx = v2973;

    // 0x1412dcc17: mov rcx, rsi
    rcx = v2960;

    // 0x1412dcc1a: or rcx, r11
    rcx = v2995;

    // 0x1412dcc1d: imul rdx, rcx
    rdx = v2987;

    // 0x1412dcc21: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x1412dcc29: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1412dcc38: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1412dcc40: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1412dcc4c: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1412dcc58: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1412dcc67: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1412dcc76: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1412dcc85: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x1412dcc94: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2742;

    // 0x1412dcca3: mov rax, qword ptr [r12 + 0x1a8]
    rax = v2755;

    // 0x1412dccd0: mov rax, rsi
    rax = v3031;

    // 0x1412dccd3: mov r8, rsi
    r8 = v3031;

    // 0x1412dccfd: mov esi, edi
    rsi = t1;

    // 0x1412dccff: and esi, 0xffffff00
    rsi = t2;

    // 0x1412dcd08: or esi, ebx
    rsi = t3;

    // 0x1412dcd1b: mov r13, r14
    r13 = v2870;

    // 0x1412dcd22: mov r14, rax
    r14 = v3176;

    // 0x1412dcd39: mov rdx, rcx
    rdx = v3296;

    // 0x1412dcd4b: mov rax, rsi
    rax = v3314;

    // 0x1412dcd51: mov rdx, rax
    rdx = v3318;

    // 0x1412dcd58: mov r8, rax
    r8 = v3318;

    // 0x1412dcd79: add rdi, rcx
    rdi = v3296;

    // 0x1412dcd89: mov r8, rdx
    r8 = v3326;

    // 0x1412dcdb0: add r8, r9
    r8 = v3430;

    // 0x1412dcdbb: mov r13, qword ptr [r8 + r15]
    r13 = t4;

    // 0x1412dcdc8: mov rax, r10
    rax = v3008;

    // 0x1412dcdcb: mov ebx, eax
    rbx = t5;

    // 0x1412dcdcd: and ebx, edx
    rbx = t6;

    // 0x1412dcdcf: mov r8d, eax
    r8 = t7;

    // 0x1412dcdd2: sub r8d, r13d
    r8 = t8;

    // 0x1412dcdd5: mov r14d, r13d
    r14 = t9;

    // 0x1412dcdd8: neg r14d
    r14 = t10;

    // 0x1412dcddb: and r8d, edx
    r8 = t11;

    // 0x1412dcdde: mov r11, r10
    r11 = v3008;

    // 0x1412dcde5: shr r11, 0x1f
    r11 = t12;

    // 0x1412dcde9: mov r10d, r11d
    r10 = t13;

    // 0x1412dcdec: and r10d, edx
    r10 = t14;

    // 0x1412dcdef: mov r9, r13
    r9 = v3465;

    // 0x1412dcdf9: shr r9, 0x1f
    r9 = t15;

    // 0x1412dce02: seta cl
    rcx = t16;

    // 0x1412dce0e: setne bl
    rbx = t17;

    // 0x1412dce11: add r9d, ebx
    r9 = t18;

    // 0x1412dce14: mov r14d, ecx
    r14 = t19;

    // 0x1412dce17: sub r14d, r9d
    r14 = t20;

    // 0x1412dce1a: add r11d, r14d
    r11 = t21;

    // 0x1412dce21: mov r12d, r11d
    r12 = t21;

    // 0x1412dce24: shl r11, 0x1f
    r11 = t22;

    // 0x1412dce28: or r8, r11
    r8 = t23;

    // 0x1412dce2b: neg r9d
    r9 = t24;

    // 0x1412dce2e: and r12d, edx
    r12 = t25;

    // 0x1412dce31: shr rax, 0x3e
    rax = t26;

    // 0x1412dce35: shr r13, 0x3e
    r13 = t27;

    // 0x1412dce3c: seta r10b
    r10 = t28;

    // 0x1412dce47: sete r14b
    r14 = t29;

    // 0x1412dce4b: and cl, r14b
    rcx = t30;

    // 0x1412dce4e: or cl, r10b
    rcx = t31;

    // 0x1412dce58: setne r9b
    r9 = t32;

    // 0x1412dce5c: sete r10b
    r10 = t33;

    // 0x1412dce60: and bl, r10b
    rbx = t34;

    // 0x1412dce63: or bl, r9b
    rbx = t35;

    // 0x1412dce66: add bl, r13b
    rbx = t36;

    // 0x1412dce69: add cl, al
    rcx = t37;

    // 0x1412dce6b: sub cl, bl
    rcx = t38;

    // 0x1412dce6d: movzx ecx, cl
    rcx = t39;

    // 0x1412dce70: shl rcx, 0x3e
    rcx = t40;

    // 0x1412dce7e: and r8, rax
    r8 = t41;

    // 0x1412dce81: or r8, rcx
    r8 = t42;

    // 0x1412dce8e: mov r9, r8
    r9 = v3792;

    // 0x1412dce91: xor r9, r11
    r9 = t43;

    // 0x1412dce94: imul r9, r11
    r9 = t44;

    // 0x1412dce98: mov rcx, r9
    rcx = v3810;

    // 0x1412dce9b: shr rcx, 0x3c
    rcx = t45;

    // 0x1412dce9f: mov r10, r9
    r10 = v3810;

    // 0x1412dcea2: shr r10, 0x20
    r10 = t46;

    // 0x1412dcea6: shr r10, cl
    r10 = t47;

    // 0x1412dcea9: xor r10, r9
    r10 = t48;

    // 0x1412dceb6: mov r14, r8
    r14 = v3792;

    // 0x1412dceb9: xor r14, rbx
    r14 = t49;

    // 0x1412dcebc: imul r14, rbx
    r14 = t50;

    // 0x1412dcec0: mov rcx, r14
    rcx = v3857;

    // 0x1412dcec3: shr rcx, 0x3c
    rcx = t51;

    // 0x1412dcec7: mov r9, r14
    r9 = v3857;

    // 0x1412dceca: shr r9, 0x20
    r9 = t52;

    // 0x1412dcece: shr r9, cl
    r9 = t53;

    // 0x1412dced1: imul r10, r11
    r10 = t54;

    // 0x1412dced5: xor r9, r14
    r9 = t55;

    // 0x1412dced8: imul r9, rbx
    r9 = t56;

    // 0x1412dcedc: xor r10, r9
    r10 = t57;

    // 0x1412dcee9: mov rbx, r8
    rbx = v3792;

    // 0x1412dceec: xor rbx, r11
    rbx = t58;

    // 0x1412dceef: imul rbx, r11
    rbx = t59;

    // 0x1412dcef3: mov rcx, rbx
    rcx = v3919;

    // 0x1412dcef6: shr rcx, 0x3c
    rcx = t60;

    // 0x1412dcefa: mov r14, rbx
    r14 = v3919;

    // 0x1412dcefd: shr r14, 0x20
    r14 = t61;

    // 0x1412dcf01: shr r14, cl
    r14 = t62;

    // 0x1412dcf0e: xor rcx, r10
    rcx = t63;

    // 0x1412dcf11: xor r14, rbx
    r14 = t64;

    // 0x1412dcf14: imul r14, r11
    r14 = t65;

    // 0x1412dcf18: xor r14, r9
    r14 = t66;

    // 0x1412dcf25: xor r10, r14
    r10 = t67;

    // 0x1412dcf28: or r10, rcx
    r10 = t68;

    // 0x1412dcf35: xor r8, r11
    r8 = t69;

    // 0x1412dcf38: imul r8, r11
    r8 = t70;

    // 0x1412dcf3c: mov rcx, r8
    rcx = v4000;

    // 0x1412dcf3f: shr rcx, 0x3c
    rcx = t71;

    // 0x1412dcf43: mov rbx, r8
    rbx = v4000;

    // 0x1412dcf46: shr rbx, 0x20
    rbx = t72;

    // 0x1412dcf4a: shr rbx, cl
    rbx = t73;

    // 0x1412dcf4d: xor rbx, r8
    rbx = t74;

    // 0x1412dcf50: imul rbx, r11
    rbx = t75;

    // 0x1412dcf54: xor rbx, r9
    rbx = t76;

    // 0x1412dcf61: xor rcx, rbx
    rcx = t77;

    // 0x1412dcf64: or rcx, r10
    rcx = t78;

    // 0x1412dcf76: mov r12, qword ptr [rbp - 0x38]
    r12 = v2870;

    // 0x1412dcf7d: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3033;

    // 0x1412dcf84: mov rcx, rsi
    rcx = v4080;

    // 0x1412dcf9a: mov r14, r15
    r14 = v2973;

    // 0x1412dcfad: mov r15, qword ptr [rbp - 0x10]
    r15 = v3361;

    // 0x1412dcfb5: add rcx, r9
    rcx = v4128;

    // 0x1412dcfc5: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3176;

    // 0x1412dcffd: add r8, r10
    r8 = v4206;

    // 0x1412dd000: mov r9, qword ptr [rbp - 0x60]
    r9 = v2930;

    // 0x1412dd008: sub r8, r11
    r8 = v4218;

    // 0x1412dd018: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2898;

    // 0x1412dd020: add r11, r14
    r11 = v4116;

    // 0x1412dd06b: imul rsi, rax
    rsi = v4331;

    // 0x1412dd09c: mov r12, qword ptr [rbp - 0x18]
    r12 = v3318;

    // 0x1412dd0b7: add r8, r10
    r8 = v4407;

    // 0x1412dd0ba: mov rdx, r14
    rdx = v4116;

    // 0x1412dd0bd: mov rax, qword ptr [rcx + r14]
    rax = t79;

    // 0x1412dd0d2: mov r15, r9
    r15 = v4226;

    // 0x1412dd0d5: add rdx, rdi
    rdx = v4442;

    // 0x1412dd0dc: sub r8, rdi
    r8 = v4450;

    // 0x1412dd0f0: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3059;

    // 0x1412dd0f7: mov rax, rsi
    rax = v4505;

    // 0x1412dd10b: mov rcx, rax
    rcx = v4518;

    // 0x1412dd10e: mov r10, rdx
    r10 = v4519;

    // 0x1412dd12b: mov rsi, rax
    rsi = v4538;

    // 0x1412dd12e: add rsi, rcx
    rsi = v4523;

    // 0x1412dd165: mov rcx, rsi
    rcx = v4545;

    // 0x1412dd172: mov rax, rsi
    rax = v4545;

    // 0x1412dd19f: mov rdi, rsi
    rdi = v4545;

    // 0x1412dd1db: mov r10, qword ptr [r13 + r11]
    r10 = t79;

    // 0x1412dd1ff: mov rdx, rax
    rdx = v4903;

    // 0x1412dd20c: mov r13, qword ptr [rbp - 0x38]
    r13 = v2870;

    // 0x1412dd220: mov rax, qword ptr [rbp - 0x58]
    rax = v3033;

    // 0x1412dd227: mov rsi, rdx
    rsi = v4910;

    // 0x1412dd248: sub rdx, rcx
    rdx = v4973;

    // 0x1412dd258: add rcx, rsi
    rcx = v4943;

    // 0x1412dd25b: mov r12, qword ptr [rbp - 0x20]
    r12 = v2898;

    // 0x1412dd263: add rax, rcx
    rax = v5003;

    // 0x1412dd266: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4464;

    // 0x1412dd278: mov r8, qword ptr [rbp - 0x50]
    r8 = v3124;

    // 0x1412dd27c: mov rdx, r8
    rdx = v5040;

    // 0x1412dd286: mov rcx, rdx
    rcx = v5051;

    // 0x1412dd28d: mov rsi, rdx
    rsi = v5051;

    // 0x1412dd29a: mov r9, rsi
    r9 = v5080;

    // 0x1412dd2a7: mov rdi, r8
    rdi = v5040;

    // 0x1412dd2b1: mov rcx, rdi
    rcx = v5100;

    // 0x1412dd2b8: mov rdx, rdi
    rdx = v5100;

    // 0x1412dd2d7: mov rsi, r8
    rsi = v5040;

    // 0x1412dd2da: mov r11, r8
    r11 = v5040;

    // 0x1412dd2e4: mov rcx, rsi
    rcx = v5157;

    // 0x1412dd2eb: mov r8, rsi
    r8 = v5157;

    // 0x1412dd316: mov rsi, r11
    rsi = v5148;

    // 0x1412dd320: mov rcx, rsi
    rcx = v5224;

    // 0x1412dd327: mov r8, rsi
    r8 = v5224;

    // 0x1412dd372: mov r8, r11
    r8 = v5148;

    // 0x1412dd37c: mov rcx, r8
    rcx = v5335;

    // 0x1412dd383: mov r9, r8
    r9 = v5335;

    // 0x1412dd3ae: mov rbx, rcx
    rbx = v5396;

    // 0x1412dd3c2: mov r11, qword ptr [rbp - 0x30]
    r11 = v2900;

    // 0x1412dd3c6: mov rdi, r11
    rdi = v5418;

    // 0x1412dd3d0: mov rcx, rdi
    rcx = v5429;

    // 0x1412dd3d7: mov rdx, rdi
    rdx = v5429;

    // 0x1412dd3ee: mov r9, r11
    r9 = v5418;

    // 0x1412dd3f8: mov rcx, r9
    rcx = v5476;

    // 0x1412dd3ff: mov rdi, r9
    rdi = v5476;

    // 0x1412dd421: mov r8, r11
    r8 = v5418;

    // 0x1412dd42b: mov rcx, r8
    rcx = v5538;

    // 0x1412dd432: mov r9, r8
    r9 = v5538;

    // 0x1412dd46d: mov r8, r11
    r8 = v5418;

    // 0x1412dd477: mov rcx, r8
    rcx = v5621;

    // 0x1412dd47e: mov r9, r8
    r9 = v5621;

    // 0x1412dd4a3: mov r9, qword ptr [rbp - 0x48]
    r9 = v4299;

    // 0x1412dd4b7: sub rsi, rax
    rsi = v5692;

    // 0x1412dd4c2: imul rsi, r8
    rsi = v5694;

    // 0x1412dd4d4: mov rbx, rcx
    rbx = v5730;

    // 0x1412dd4e5: mov r9, r11
    r9 = v5418;

    // 0x1412dd4ef: mov rcx, r9
    rcx = v5761;

    // 0x1412dd4f6: mov r8, r9
    r8 = v5761;

    // 0x1412dd50a: add rsi, rax
    rsi = v5715;

    // 0x1412dd521: add rdi, rsi
    rdi = v5808;

    // 0x1412dd52e: mov rbx, r10
    rbx = v4861;

    // 0x1412dd531: mov rdx, r10
    rdx = v4861;

    // 0x1412dd534: xor rdx, rax
    rdx = t80;

    // 0x1412dd537: imul rdx, rax
    rdx = t81;

    // 0x1412dd53b: mov rcx, rdx
    rcx = v5859;

    // 0x1412dd53e: shr rcx, 0x3c
    rcx = t82;

    // 0x1412dd542: mov r8, rdx
    r8 = v5859;

    // 0x1412dd545: shr r8, 0x20
    r8 = t83;

    // 0x1412dd549: shr r8, cl
    r8 = t84;

    // 0x1412dd556: mov r9, r10
    r9 = v4861;

    // 0x1412dd559: xor r9, rsi
    r9 = t85;

    // 0x1412dd55c: imul r9, rsi
    r9 = t86;

    // 0x1412dd560: mov rcx, r9
    rcx = v5899;

    // 0x1412dd563: shr rcx, 0x3c
    rcx = t87;

    // 0x1412dd567: mov r10, r9
    r10 = v5899;

    // 0x1412dd56a: shr r10, 0x20
    r10 = t88;

    // 0x1412dd56e: shr r10, cl
    r10 = t89;

    // 0x1412dd571: xor r8, rdx
    r8 = t90;

    // 0x1412dd574: imul r8, rax
    r8 = t91;

    // 0x1412dd578: xor r10, r9
    r10 = t92;

    // 0x1412dd57b: imul r10, rsi
    r10 = t93;

    // 0x1412dd57f: xor r10, r8
    r10 = t94;

    // 0x1412dd58c: xor rax, r10
    rax = t95;

    // 0x1412dd599: mov rsi, rbx
    rsi = v5848;

    // 0x1412dd59c: xor rsi, rdx
    rsi = t96;

    // 0x1412dd59f: imul rsi, rdx
    rsi = t97;

    // 0x1412dd5a3: mov rcx, rsi
    rcx = v5977;

    // 0x1412dd5a6: shr rcx, 0x3c
    rcx = t98;

    // 0x1412dd5aa: mov r9, rsi
    r9 = v5977;

    // 0x1412dd5ad: shr r9, 0x20
    r9 = t99;

    // 0x1412dd5b1: shr r9, cl
    r9 = t100;

    // 0x1412dd5b4: xor r9, rsi
    r9 = t101;

    // 0x1412dd5b7: imul r9, rdx
    r9 = t102;

    // 0x1412dd5bb: xor r9, r8
    r9 = t103;

    // 0x1412dd5c8: xor rcx, r9
    rcx = t104;

    // 0x1412dd5cb: mov r11, r15
    r11 = v4462;

    // 0x1412dd5f0: or rcx, rax
    rcx = t105;

    // 0x1412dd5f3: sete al
    rax = t106;

    // 0x1412dd600: mov rsi, rbx
    rsi = v5848;

    // 0x1412dd603: xor rsi, rdx
    rsi = t107;

    // 0x1412dd606: imul rsi, rdx
    rsi = t108;

    // 0x1412dd60a: mov rcx, rsi
    rcx = v6091;

    // 0x1412dd60d: shr rcx, 0x3c
    rcx = t109;

    // 0x1412dd611: mov r10, rsi
    r10 = v6091;

    // 0x1412dd614: shr r10, 0x20
    r10 = t110;

    // 0x1412dd618: shr r10, cl
    r10 = t111;

    // 0x1412dd61b: and al, r11b
    rax = t112;

    // 0x1412dd61e: xor r10, rsi
    r10 = t113;

    // 0x1412dd621: imul r10, rdx
    r10 = t114;

    // 0x1412dd625: xor r10, r8
    r10 = t115;

    // 0x1412dd638: sete r15b
    r15 = t116;

    // 0x1412dd646: mov rsi, rbx
    rsi = v5848;

    // 0x1412dd650: xor rsi, rdx
    rsi = t117;

    // 0x1412dd653: imul rsi, rdx
    rsi = t118;

    // 0x1412dd657: mov rcx, rsi
    rcx = v6186;

    // 0x1412dd65a: shr rcx, 0x3c
    rcx = t119;

    // 0x1412dd65e: mov r11, rsi
    r11 = v6186;

    // 0x1412dd661: shr r11, 0x20
    r11 = t120;

    // 0x1412dd665: shr r11, cl
    r11 = t121;

    // 0x1412dd66e: xor r11, rsi
    r11 = t122;

    // 0x1412dd671: imul r11, rdx
    r11 = t123;

    // 0x1412dd675: xor r11, r8
    r11 = t124;

    // 0x1412dd67c: mov rcx, r11
    rcx = v6235;

    // 0x1412dd67f: sub rcx, rdi
    rcx = t125;

    // 0x1412dd682: sub rcx, r9
    rcx = v6255;

    // 0x1412dd68f: add rax, rcx
    rax = t126;

    // 0x1412dd695: mov rdx, r12
    rdx = v5011;

    // 0x1412dd69a: mov r8, qword ptr [rbp - 0x10]
    r8 = v3361;

    // 0x1412dd6a5: lea rdx, [rdi + r9]
    rdx = v5838;

    // 0x1412dd6a9: add rdx, rax
    rdx = v6305;

    // 0x1412dd6c1: add rdx, rsi
    rdx = v6307;

    // 0x1412dd6d8: add rdi, r9
    rdi = v6349;

    // 0x1412dd6db: add rdi, rax
    rdi = v6357;

    // 0x1412dd6de: add rdi, rsi
    rdi = v6365;

    // 0x1412dd6f6: mov r8, rdx
    r8 = v6391;

    // 0x1412dd6fd: add rax, rcx
    rax = v6383;

    // 0x1412dd712: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2844;

    // 0x1412dd716: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3008;

    // 0x1412dd71a: sub rdi, rcx
    rdi = t127;

    // 0x1412dd723: or rax, qword ptr [rbp - 0x18]
    rax = v5730;

    // 0x1412dd72b: lea rdx, [rax + rcx]
    rdx = v6451;

    // 0x1412dd72f: sub rbx, rdx
    rbx = t128;

    // 0x1412dd736: add rax, rbx
    rax = v6491;

    // 0x1412dd739: sub rdi, rax
    rdi = v6453;

    // 0x1412dd745: mov rax, qword ptr [rbp - 0x90]
    rax = v4429;

    // 0x1412dd74c: shr rax, cl
    rax = t129;

    // 0x1412dd74f: sub rax, rdx
    rax = t130;

    // 0x1412dd752: lea rcx, [rdx + rbx]
    rcx = v6481;

    // 0x1412dd756: sub rax, rbx
    rax = v6537;

    // 0x1412dd759: mov rdx, r15
    rdx = v6217;

    // 0x1412dd75c: mov rsi, rdi
    rsi = v6503;

    // 0x1412dd763: add rcx, rdx
    rcx = v6545;

    // 0x1412dd766: sub rax, rdx
    rax = v6547;

    // 0x1412dd769: sub rsi, rdx
    rsi = v6557;

    // 0x1412dd770: add rcx, rax
    rcx = v6563;

    // 0x1412dd773: sub rsi, rax
    rsi = v6579;

    // 0x1412dd77a: add rsi, rcx
    rsi = v6591;

    // 0x1412dd781: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3018;

    // 0x1412dd788: mov rdx, r8
    rdx = v6630;

    // 0x1412dd78b: shr rdx, 0x1e
    rdx = t131;

    // 0x1412dd794: mov ecx, edx
    rcx = t132;

    // 0x1412dd796: or ecx, esi
    rcx = t133;

    // 0x1412dd798: add esi, edx
    rsi = t134;

    // 0x1412dd79a: sub esi, ecx
    rsi = t135;

    // 0x1412dd79c: mov edi, esi
    rdi = t135;

    // 0x1412dd79e: shl rsi, 0x1e
    rsi = t136;

    // 0x1412dd7a2: mov eax, r8d
    rax = t137;

    // 0x1412dd7a5: mov r14, r8
    r14 = v6630;

    // 0x1412dd7a8: and eax, 0x3fffffff
    rax = t138;

    // 0x1412dd7ad: or rax, rsi
    rax = t139;

    // 0x1412dd7b9: and r8d, ebx
    r8 = t140;

    // 0x1412dd7bc: mov r9d, edx
    r9 = t141;

    // 0x1412dd7bf: and r9d, ebx
    r9 = t142;

    // 0x1412dd7c2: and edi, ebx
    rdi = t143;

    // 0x1412dd7c4: lea r10d, [r14 - 1]
    r10 = t144;

    // 0x1412dd7c8: and r10d, ebx
    r10 = t145;

    // 0x1412dd7d0: seta sil
    rsi = t146;

    // 0x1412dd7d4: add edx, esi
    rdx = t147;

    // 0x1412dd7d6: add edx, 0x1fffffff
    rdx = t148;

    // 0x1412dd7dc: and edx, ebx
    rdx = t149;

    // 0x1412dd7e0: seta bl
    rbx = t150;

    // 0x1412dd7e3: add ecx, esi
    rcx = t151;

    // 0x1412dd7eb: sete cl
    rcx = t152;

    // 0x1412dd7ee: and sil, cl
    rsi = t153;

    // 0x1412dd7f1: or sil, bl
    rsi = t154;

    // 0x1412dd7f7: sbb sil, 0
    rsi = t155;

    // 0x1412dd805: and rcx, rax
    rcx = t156;

    // 0x1412dd808: neg sil
    rsi = t157;

    // 0x1412dd80b: movzx eax, sil
    rax = t158;

    // 0x1412dd80f: shl rax, 0x3c
    rax = t159;

    // 0x1412dd813: or rcx, rax
    rcx = t160;

    // 0x1412dd816: or r11, qword ptr [rbp - 0xe8]
    r11 = v2960;

    // 0x1412dd81d: mov r13, r11
    r13 = v6884;

    // 0x1412dd824: or r13, r15
    r13 = v6891;

    // 0x1412dd827: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2857;

    // 0x1412dd82b: sub rsi, rcx
    rsi = t161;

    // 0x1412dd82e: mov rax, r13
    rax = v6904;

    // 0x1412dd831: imul rax, rsi
    rax = v6913;

    // 0x1412dd835: mov rdx, r14
    rdx = v6684;

    // 0x1412dd838: sub rdx, rcx
    rdx = t162;

    // 0x1412dd83b: add rcx, rax
    rcx = t163;

    // 0x1412dd83e: sub rdx, rax
    rdx = t164;

    // 0x1412dd841: sub rsi, rax
    rsi = t165;

    // 0x1412dd848: add rcx, rdx
    rcx = v6937;

    // 0x1412dd84b: sub rsi, rdx
    rsi = v6953;

    // 0x1412dd84e: mov r10, qword ptr [rbp - 0x10]
    r10 = v6391;

    // 0x1412dd856: add rsi, rcx
    rsi = v6965;

    // 0x1412dd85d: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3008;

    // 0x1412dd861: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3139;

    // 0x1412dd868: sub rdi, rdx
    rdi = v7006;

    // 0x1412dd86b: mov rax, r13
    rax = v6904;

    // 0x1412dd86e: imul rax, rdi
    rax = v7010;

    // 0x1412dd872: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3465;

    // 0x1412dd879: sub rcx, rdx
    rcx = v7024;

    // 0x1412dd87c: add rdx, rax
    rdx = v7020;

    // 0x1412dd87f: sub rcx, rax
    rcx = t166;

    // 0x1412dd882: sub rdi, rax
    rdi = t167;

    // 0x1412dd889: mov r9, r12
    r9 = v6325;

    // 0x1412dd890: add rdx, rcx
    rdx = v7034;

    // 0x1412dd893: sub rdi, rcx
    rdi = v7050;

    // 0x1412dd896: mov rax, qword ptr [rbp - 0x38]
    rax = v2870;

    // 0x1412dd8a2: mov rsi, r14
    rsi = v6684;

    // 0x1412dd8a5: mov r12, r14
    r12 = v6684;

    // 0x1412dd8a8: shr r12, cl
    r12 = t168;

    // 0x1412dd8ab: mov rax, rdi
    rax = v7083;

    // 0x1412dd8b2: add rax, rdx
    rax = v7075;

    // 0x1412dd8b9: sub rsi, r12
    rsi = t169;

    // 0x1412dd8bc: or r11, r9
    r11 = v6884;

    // 0x1412dd8bf: or r11, r10
    r11 = v7154;

    // 0x1412dd8c2: or r11, r15
    r11 = v7161;

    // 0x1412dd8c5: imul r11, rsi
    r11 = v7146;

    // 0x1412dd8c9: mov r14, qword ptr [rbp - 0x90]
    r14 = v4429;

    // 0x1412dd8d0: mov eax, r14d
    rax = t170;

    // 0x1412dd8d3: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3072;

    // 0x1412dd8da: or eax, r9d
    rax = t171;

    // 0x1412dd8dd: lea ecx, [r14 + r9]
    rcx = t172;

    // 0x1412dd8e1: mov edi, ecx
    rdi = t172;

    // 0x1412dd8e3: sub ecx, eax
    rcx = t173;

    // 0x1412dd8e5: add r11, r12
    r11 = t174;

    // 0x1412dd8e8: mov rax, qword ptr [rbp - 0x80]
    rax = v3046;

    // 0x1412dd8ec: sub rax, r12
    rax = t175;

    // 0x1412dd8f3: imul r13, rax
    r13 = v7218;

    // 0x1412dd8f7: mov eax, r14d
    rax = t176;

    // 0x1412dd8ff: and eax, edx
    rax = t177;

    // 0x1412dd901: and edi, edx
    rdi = t178;

    // 0x1412dd903: and ecx, edx
    rcx = t179;

    // 0x1412dd90b: mov rsi, r9
    rsi = v7184;

    // 0x1412dd90e: shr rsi, 0x1f
    rsi = t180;

    // 0x1412dd912: mov r10, r14
    r10 = v7179;

    // 0x1412dd915: shr r10, 0x1f
    r10 = t181;

    // 0x1412dd919: mov r15d, r10d
    r15 = t182;

    // 0x1412dd91c: and r15d, r8d
    r15 = t183;

    // 0x1412dd91f: lea ebx, [r10 + rsi]
    rbx = t184;

    // 0x1412dd923: or r10d, esi
    r10 = t185;

    // 0x1412dd92a: seta dl
    rdx = t186;

    // 0x1412dd931: seta al
    rax = t187;

    // 0x1412dd934: add ebx, edx
    rbx = t188;

    // 0x1412dd936: mov edi, ebx
    rdi = t188;

    // 0x1412dd938: and edi, r8d
    rdi = t189;

    // 0x1412dd93b: sub ebx, r10d
    rbx = t190;

    // 0x1412dd93e: sub ebx, eax
    rbx = t191;

    // 0x1412dd940: and r8d, ebx
    r8 = t192;

    // 0x1412dd943: shl rbx, 0x1f
    rbx = t193;

    // 0x1412dd947: or rcx, rbx
    rcx = t194;

    // 0x1412dd94a: shr r9, 0x3e
    r9 = t195;

    // 0x1412dd94e: shr r14, 0x3e
    r14 = t196;

    // 0x1412dd952: mov ebx, r14d
    rbx = t197;

    // 0x1412dd955: or bl, r9b
    rbx = t198;

    // 0x1412dd95b: seta r15b
    r15 = t199;

    // 0x1412dd95f: add esi, edx
    rsi = t200;

    // 0x1412dd967: sete sil
    rsi = t201;

    // 0x1412dd96b: and dl, sil
    rdx = t202;

    // 0x1412dd96e: or dl, r15b
    rdx = t203;

    // 0x1412dd974: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2673;

    // 0x1412dd978: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6410;

    // 0x1412dd97f: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6611;

    // 0x1412dd987: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6987;

    // 0x1412dd98f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7127;

    // 0x1412dd99e: mov r11, rsi
    r11 = v7479;

    // 0x1412dd9a1: seta sil
    rsi = t204;

    // 0x1412dd9a5: add r10d, eax
    r10 = t205;

    // 0x1412dd9a8: neg r10d
    r10 = t206;

    // 0x1412dd9b2: sete dil
    rdi = t207;

    // 0x1412dd9b6: add r14b, r9b
    r14 = t208;

    // 0x1412dd9b9: add r14b, dl
    r14 = t209;

    // 0x1412dd9bc: and al, dil
    rax = t210;

    // 0x1412dd9bf: or al, sil
    rax = t211;

    // 0x1412dd9c2: add al, bl
    rax = t212;

    // 0x1412dd9c4: sub r14b, al
    r14 = t213;

    // 0x1412dd9d1: and rcx, rax
    rcx = t214;

    // 0x1412dd9d4: movzx eax, r14b
    rax = t215;

    // 0x1412dd9d8: shl rax, 0x3e
    rax = t216;

    // 0x1412dd9dc: sub rcx, r12
    rcx = t217;

    // 0x1412dd9df: sub rcx, r13
    rcx = t218;

    // 0x1412dd9e2: add rcx, rax
    rcx = t219;

    // 0x1412dd9e5: lea rax, [r12 + r13]
    rax = t220;

    // 0x1412dd9e9: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7218;

    // 0x1412dd9f5: add rax, rcx
    rax = v7665;

    // 0x1412dd9f8: sub rdx, rcx
    rdx = v7669;

    // 0x1412dda00: add rdx, rax
    rdx = v7681;

    // 0x1412dda0a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3124;

    // 0x1412dda18: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3059;

    // 0x1412dda1f: mov rdx, rsi
    rdx = v7747;

    // 0x1412dda22: mov rax, qword ptr [rbp - 0x88]
    rax = v3098;

    // 0x1412dda46: add rdi, rax
    rdi = v7778;

    // 0x1412dda49: add rsi, rdi
    rsi = v7786;

    // 0x1412dda4c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5702;

    // 0x1412dda50: mov r11, rdx
    r11 = v7802;

    // 0x1412dda53: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5396;

    // 0x1412dda5a: or r11, rcx
    r11 = v7804;

    // 0x1412dda5d: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6217;

    // 0x1412dda61: or rbx, rcx
    rbx = v7806;

    // 0x1412dda84: sub rdi, rcx
    rdi = v7786;

    // 0x1412dda87: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4910;

    // 0x1412dda91: imul r8, rdx
    r8 = v7850;

    // 0x1412dda95: mov r12, r8
    r12 = v7858;

    // 0x1412dda98: sub rsi, rcx
    rsi = v7794;

    // 0x1412dda9e: mov rdx, rsi
    rdx = v7872;

    // 0x1412ddaa1: mov r14, rsi
    r14 = v7872;

    // 0x1412ddaa4: mov r13, qword ptr [rbp - 0x18]
    r13 = v5730;

    // 0x1412ddabd: sub rsi, rdx
    rsi = v7899;

    // 0x1412ddad0: mov r10, qword ptr [rbp - 0xb8]
    r10 = v6054;

    // 0x1412ddadb: sub r14, rdx
    r14 = v7882;

    // 0x1412ddade: sub r14, r8
    r14 = v7939;

    // 0x1412ddae1: add rdi, qword ptr [rbp - 0xa0]
    rdi = t221;

    // 0x1412ddae8: mov rax, qword ptr [rbp - 0x28]
    rax = v7761;

    // 0x1412ddaec: add rax, qword ptr [rbp - 0x88]
    rax = v3098;

    // 0x1412ddb01: add rsi, rcx
    rsi = v7975;

    // 0x1412ddb04: sub rdi, rdx
    rdi = v7955;

    // 0x1412ddb07: sub rdi, r12
    rdi = t222;

    // 0x1412ddb0d: add rsi, rdx
    rsi = v8003;

    // 0x1412ddb10: mov rax, qword ptr [rbp - 0x30]
    rax = v6217;

    // 0x1412ddb14: mov rdx, r14
    rdx = v7947;

    // 0x1412ddb1b: sub rdi, rax
    rdi = v7995;

    // 0x1412ddb1e: sub rdi, r8
    rdi = v8027;

    // 0x1412ddb21: add rsi, r8
    rsi = v8011;

    // 0x1412ddb24: sub rdx, rax
    rdx = v8021;

    // 0x1412ddb27: add rsi, rax
    rsi = v8043;

    // 0x1412ddb2f: sub rdx, rdi
    rdx = v8051;

    // 0x1412ddb32: add rsi, rdi
    rsi = v8059;

    // 0x1412ddb3a: add rsi, rdx
    rsi = v8079;

    // 0x1412ddb3d: mov rax, qword ptr [rbp - 0x70]
    rax = v2673;

    // 0x1412ddb48: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3085;

    // 0x1412ddb4f: mov rax, rdi
    rax = v8112;

    // 0x1412ddb52: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3111;

    // 0x1412ddb59: sub rax, rsi
    rax = t223;

    // 0x1412ddb6b: mov rcx, rsi
    rcx = v8116;

    // 0x1412ddb6e: mov r12, rsi
    r12 = v8116;

    // 0x1412ddb79: add rdx, rcx
    rdx = v8136;

    // 0x1412ddb91: add rdi, rdx
    rdi = t224;

    // 0x1412ddb94: or r11, r13
    r11 = v7808;

    // 0x1412ddb97: mov r14, r13
    r14 = v7884;

    // 0x1412ddb9a: imul r11, rdi
    r11 = v8169;

    // 0x1412ddba1: sub rcx, r11
    rcx = t225;

    // 0x1412ddbae: add rsi, rcx
    rsi = t226;

    // 0x1412ddbb1: add rdx, qword ptr [rbp - 0xc0]
    rdx = t227;

    // 0x1412ddbbc: sub rdx, r11
    rdx = t228;

    // 0x1412ddbbf: lea rcx, [r11 + rsi]
    rcx = v8186;

    // 0x1412ddbc3: sub rdx, rsi
    rdx = v8228;

    // 0x1412ddbc6: add rax, r12
    rax = v8134;

    // 0x1412ddbd7: sub rdi, rcx
    rdi = t229;

    // 0x1412ddbda: add rsi, rcx
    rsi = t230;

    // 0x1412ddbdd: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2831;

    // 0x1412ddbe4: mov rax, qword ptr [rbp - 0x58]
    rax = v3033;

    // 0x1412ddbfb: add r13, qword ptr [rbp - 0x60]
    r13 = t231;

    // 0x1412ddc09: add rcx, r15
    rcx = v8314;

    // 0x1412ddc0c: imul rcx, qword ptr [rbp - 0x40]
    rcx = v8316;

    // 0x1412ddc25: sub r15, rax
    r15 = v8328;

    // 0x1412ddc39: mov r14, qword ptr [rbp - 0x30]
    r14 = v6217;

    // 0x1412ddc41: sub r15, r12
    r15 = v8350;

    // 0x1412ddc59: sub rdx, r14
    rdx = v8238;

    // 0x1412ddc5c: sub rdi, r14
    rdi = v8260;

    // 0x1412ddc5f: add rsi, r14
    rsi = v8268;

    // 0x1412ddc62: mov r11, qword ptr [rbp - 0x20]
    r11 = v6325;

    // 0x1412ddc6a: mov r14, rdi
    r14 = v8412;

    // 0x1412ddc6d: sub r14, rdx
    r14 = v8434;

    // 0x1412ddc70: add rsi, rdx
    rsi = v8420;

    // 0x1412ddc73: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6391;

    // 0x1412ddc7b: add rsi, r14
    rsi = v8444;

    // 0x1412ddc7e: mov r14, qword ptr [rbp - 0x70]
    r14 = v2673;

    // 0x1412ddc89: mov rsi, r8
    rsi = v8276;

    // 0x1412ddc8c: mov r8, qword ptr [rbp - 0x88]
    r8 = v3098;

    // 0x1412ddcb1: sub rdx, rbx
    rdx = v8505;

    // 0x1412ddcb4: add rbx, rsi
    rbx = v8479;

    // 0x1412ddcb7: mov r8, rsi
    r8 = v8479;

    // 0x1412ddccb: add rsi, rdx
    rsi = v8527;

    // 0x1412ddcd5: add r13, qword ptr [rbp - 0xa8]
    r13 = v3111;

    // 0x1412ddcfe: sub r15, r10
    r15 = v8378;

    // 0x1412ddd12: sub r15, rdx
    r15 = v8606;

    // 0x1412ddd26: add r9, qword ptr [rbp - 0x58]
    r9 = v3033;

    // 0x1412ddd2d: add r9, rax
    r9 = v8658;

    // 0x1412ddd30: add r9, r12
    r9 = v8666;

    // 0x1412ddd33: add r9, r10
    r9 = v8674;

    // 0x1412ddd36: add r9, rdx
    r9 = v8682;

    // 0x1412ddd39: add r9, rsi
    r9 = v8690;

    // 0x1412ddd4d: mov r12, r14
    r12 = v8466;

    // 0x1412ddd57: pop rbp
    rbp = v2057;

    // 0x1403b15c6: mov rsp, r12
    rsp = v8724;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7494;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7507;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7520;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7208;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7701;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8091;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8458;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403b15d6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t232;
    *(uint8_t*)0x7fff001fee4e = t233;
    *(uint8_t*)0x7fff001fee4d = t234;
    *(uint8_t*)0x7fff001fee4c = t235;
    *(uint8_t*)0x7fff001fee4b = t236;
    *(uint8_t*)0x7fff001fee4a = t237;
    *(uint8_t*)0x7fff001fee49 = t238;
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
    *(uint8_t*)0x7fff001fee77 = t239;
    *(uint8_t*)0x7fff001fee76 = t240;
    *(uint8_t*)0x7fff001fee75 = t241;
    *(uint8_t*)0x7fff001fee74 = t242;
    *(uint8_t*)0x7fff001fee73 = t243;
    *(uint8_t*)0x7fff001fee72 = t244;
    *(uint8_t*)0x7fff001fee71 = t245;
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
    *(uint8_t*)0x7fff001fee97 = t246;
    *(uint8_t*)0x7fff001fee96 = t247;
    *(uint8_t*)0x7fff001fee95 = t248;
    *(uint8_t*)0x7fff001fee94 = t249;
    *(uint8_t*)0x7fff001fee93 = t250;
    *(uint8_t*)0x7fff001fee92 = t251;
    *(uint8_t*)0x7fff001fee91 = t252;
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
    *(uint8_t*)0x7fff001feecf = t253;
    *(uint8_t*)0x7fff001feece = t254;
    *(uint8_t*)0x7fff001feecd = t255;
    *(uint8_t*)0x7fff001feecc = t256;
    *(uint8_t*)0x7fff001feecb = t257;
    *(uint8_t*)0x7fff001feeca = t258;
    *(uint8_t*)0x7fff001feec9 = t259;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t260;
    *(uint8_t*)0x7fff001fee26 = t261;
    *(uint8_t*)0x7fff001fee25 = t262;
    *(uint8_t*)0x7fff001fee24 = t263;
    *(uint8_t*)0x7fff001fee23 = t264;
    *(uint8_t*)0x7fff001fee22 = t265;
    *(uint8_t*)0x7fff001fee21 = t266;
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
    *(uint8_t*)0x7fff001fef2f = t267;
    *(uint8_t*)0x7fff001fef2e = t268;
    *(uint8_t*)0x7fff001fef2d = t269;
    *(uint8_t*)0x7fff001fef2c = t270;
    *(uint8_t*)0x7fff001fef2b = t271;
    *(uint8_t*)0x7fff001fef2a = t272;
    *(uint8_t*)0x7fff001fef29 = t273;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t274;
    *(uint8_t*)0x7fff001fef3e = t275;
    *(uint8_t*)0x7fff001fef3d = t276;
    *(uint8_t*)0x7fff001fef3c = t277;
    *(uint8_t*)0x7fff001fef3b = t278;
    *(uint8_t*)0x7fff001fef3a = t279;
    *(uint8_t*)0x7fff001fef39 = t280;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t281;
    *(uint8_t*)0x7fff001fef46 = t282;
    *(uint8_t*)0x7fff001fef45 = t283;
    *(uint8_t*)0x7fff001fef44 = t284;
    *(uint8_t*)0x7fff001fef43 = t285;
    *(uint8_t*)0x7fff001fef42 = t286;
    *(uint8_t*)0x7fff001fef41 = t287;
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
    *(uint8_t*)0x7fff001fef67 = t288;
    *(uint8_t*)0x7fff001fef66 = t289;
    *(uint8_t*)0x7fff001fef65 = t290;
    *(uint8_t*)0x7fff001fef64 = t291;
    *(uint8_t*)0x7fff001fef63 = t292;
    *(uint8_t*)0x7fff001fef62 = t293;
    *(uint8_t*)0x7fff001fef61 = t294;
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
    *(uint8_t*)0x7fff001fef97 = t295;
    *(uint8_t*)0x7fff001fef96 = t296;
    *(uint8_t*)0x7fff001fef95 = t297;
    *(uint8_t*)0x7fff001fef94 = t298;
    *(uint8_t*)0x7fff001fef93 = t299;
    *(uint8_t*)0x7fff001fef92 = t300;
    *(uint8_t*)0x7fff001fef91 = t301;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t302;
    *(uint8_t*)0x7fff001fef9e = t303;
    *(uint8_t*)0x7fff001fef9d = t304;
    *(uint8_t*)0x7fff001fef9c = t305;
    *(uint8_t*)0x7fff001fef9b = t306;
    *(uint8_t*)0x7fff001fef9a = t307;
    *(uint8_t*)0x7fff001fef99 = t308;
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
    *(uint8_t*)0x7fff001fefb7 = t309;
    *(uint8_t*)0x7fff001fefb6 = t310;
    *(uint8_t*)0x7fff001fefb5 = t311;
    *(uint8_t*)0x7fff001fefb4 = t312;
    *(uint8_t*)0x7fff001fefb3 = t313;
    *(uint8_t*)0x7fff001fefb2 = t314;
    *(uint8_t*)0x7fff001fefb1 = t315;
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

    // 0x1403ef7d2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426833cb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426833d9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1426833eb: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1426833fd: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0xef;
    *(uint8_t*)0x7fff001fefee = 0xa4;
    *(uint8_t*)0x7fff001fefed = 0x26;
    *(uint8_t*)0x7fff001fefec = 0x51;
    *(uint8_t*)0x7fff001fefeb = 0xea;
    *(uint8_t*)0x7fff001fefea = 0xd4;
    *(uint8_t*)0x7fff001fefe9 = 0x2b;
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x142683412: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1412dcb72: push rbp
    *(uint8_t*)0x7fff001fee37 = t288;
    *(uint8_t*)0x7fff001fee36 = t289;
    *(uint8_t*)0x7fff001fee35 = t290;
    *(uint8_t*)0x7fff001fee34 = t291;
    *(uint8_t*)0x7fff001fee33 = t292;
    *(uint8_t*)0x7fff001fee32 = t293;
    *(uint8_t*)0x7fff001fee31 = t294;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1412dcb81: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x3d;
    *(uint8_t*)0x7fff001fed86 = 0xc3;
    *(uint8_t*)0x7fff001fed85 = 0xa0;
    *(uint8_t*)0x7fff001fed84 = 0x64;
    *(uint8_t*)0x7fff001fed83 = 0xdd;
    *(uint8_t*)0x7fff001fed82 = 0x25;
    *(uint8_t*)0x7fff001fed81 = 0x5a;
    *(uint64_t*)0x7fff001fed80 = v2831;

    // 0x1412dcb8d: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t316;
    *(uint8_t*)0x7fff001fedce = t317;
    *(uint8_t*)0x7fff001fedcd = t318;
    *(uint8_t*)0x7fff001fedcc = t319;
    *(uint8_t*)0x7fff001fedcb = t320;
    *(uint8_t*)0x7fff001fedca = t321;
    *(uint8_t*)0x7fff001fedc9 = t322;
    *(uint64_t*)0x7fff001fedc8 = v2844;

    // 0x1412dcb96: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t323;
    *(uint8_t*)0x7fff001fedbe = t324;
    *(uint8_t*)0x7fff001fedbd = t325;
    *(uint8_t*)0x7fff001fedbc = t326;
    *(uint8_t*)0x7fff001fedbb = t327;
    *(uint8_t*)0x7fff001fedba = t328;
    *(uint8_t*)0x7fff001fedb9 = t329;
    *(uint64_t*)0x7fff001fedb8 = v2857;

    // 0x1412dcbbc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe7c6d29db4432f9a;

    // 0x1412dcbc8: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2900;

    // 0x1412dcbd8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfb9ece0351569612;

    // 0x1412dcbdf: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2930;

    // 0x1412dcbef: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfb9ece0351569611;

    // 0x1412dcbf6: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2960;

    // 0x1412dcc31: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t330;
    *(uint8_t*)0x7fff001fed56 = t331;
    *(uint8_t*)0x7fff001fed55 = t332;
    *(uint8_t*)0x7fff001fed54 = t333;
    *(uint8_t*)0x7fff001fed53 = t334;
    *(uint8_t*)0x7fff001fed52 = t335;
    *(uint8_t*)0x7fff001fed51 = t336;
    *(uint64_t*)0x7fff001fed50 = v3018;

    // 0x1412dcc48: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v3033;

    // 0x1412dcc54: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t337;
    *(uint8_t*)0x7fff001fedb6 = t338;
    *(uint8_t*)0x7fff001fedb5 = t339;
    *(uint8_t*)0x7fff001fedb4 = t340;
    *(uint8_t*)0x7fff001fedb3 = t341;
    *(uint8_t*)0x7fff001fedb2 = t342;
    *(uint8_t*)0x7fff001fedb1 = t343;
    *(uint64_t*)0x7fff001fedb0 = v3046;

    // 0x1412dcc60: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3059;

    // 0x1412dcc6f: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t344;
    *(uint8_t*)0x7fff001fed3e = t345;
    *(uint8_t*)0x7fff001fed3d = t346;
    *(uint8_t*)0x7fff001fed3c = t347;
    *(uint8_t*)0x7fff001fed3b = t348;
    *(uint8_t*)0x7fff001fed3a = t349;
    *(uint8_t*)0x7fff001fed39 = t350;
    *(uint64_t*)0x7fff001fed38 = v3072;

    // 0x1412dcc7e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t351;
    *(uint8_t*)0x7fff001fed2e = t352;
    *(uint8_t*)0x7fff001fed2d = t353;
    *(uint8_t*)0x7fff001fed2c = t354;
    *(uint8_t*)0x7fff001fed2b = t355;
    *(uint8_t*)0x7fff001fed2a = t356;
    *(uint8_t*)0x7fff001fed29 = t357;
    *(uint64_t*)0x7fff001fed28 = v3085;

    // 0x1412dcc8d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x2f;
    *(uint8_t*)0x7fff001fedae = 0x29;
    *(uint8_t*)0x7fff001fedad = 0xe8;
    *(uint8_t*)0x7fff001fedac = 0xaa;
    *(uint8_t*)0x7fff001fedab = 0x1;
    *(uint8_t*)0x7fff001fedaa = 0xbe;
    *(uint8_t*)0x7fff001feda9 = 0x5f;
    *(uint64_t*)0x7fff001feda8 = v3098;

    // 0x1412dcc9c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xd9;
    *(uint8_t*)0x7fff001fed8e = 0x54;
    *(uint8_t*)0x7fff001fed8d = 0xa7;
    *(uint8_t*)0x7fff001fed8c = 0xf8;
    *(uint8_t*)0x7fff001fed8b = 0x4e;
    *(uint8_t*)0x7fff001fed8a = 0x47;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v3111;

    // 0x1412dccab: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3124;

    // 0x1412dccbc: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3139;

    // 0x1412dccd6: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v3031;

    // 0x1412dccfd: mov esi, edi
    *(bytes<0>*)<sym> = t358;

    // 0x1412dccff: and esi, 0xffffff00
    *(bytes<0>*)<sym> = t359;

    // 0x1412dcd08: or esi, ebx
    *(bytes<0>*)<sym> = t360;

    // 0x1412dcd0a: mov dword ptr [rdx + r15], esi
    *(uint8_t*)0x7fff001fed1b = t361;
    *(uint8_t*)0x7fff001fed1a = t362;
    *(uint8_t*)0x7fff001fed19 = t363;
    *(uint8_t*)0x7fff001fed18 = t364;
    *(uint32_t*)0x7fff001fed18 = v3236;

    // 0x1412dcd1e: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0xda;
    *(uint8_t*)0x7fff001fedfe = 0xfa;
    *(uint8_t*)0x7fff001fedfd = 0x2d;
    *(uint8_t*)0x7fff001fedfc = 0xc0;
    *(uint8_t*)0x7fff001fedfb = 0xf5;
    *(uint8_t*)0x7fff001fedfa = 0xc8;
    *(uint8_t*)0x7fff001fedf9 = 0x48;
    *(uint64_t*)0x7fff001fedf8 = v2870;

    // 0x1412dcd25: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3176;

    // 0x1412dcd54: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3318;

    // 0x1412dcd75: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3361;

    // 0x1412dcdb3: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2898;

    // 0x1412dcdcb: mov ebx, eax
    *(bytes<0>*)<sym> = t365;

    // 0x1412dcdcd: and ebx, edx
    *(bytes<0>*)<sym> = t366;

    // 0x1412dcdcf: mov r8d, eax
    *(bytes<0>*)<sym> = t365;

    // 0x1412dcdd2: sub r8d, r13d
    *(bytes<0>*)<sym> = t367;

    // 0x1412dcdd5: mov r14d, r13d
    *(bytes<0>*)<sym> = t368;

    // 0x1412dcdd8: neg r14d
    *(bytes<0>*)<sym> = t369;

    // 0x1412dcddb: and r8d, edx
    *(bytes<0>*)<sym> = t370;

    // 0x1412dcde1: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t371;
    *(uint8_t*)0x7fff001fee0e = t372;
    *(uint8_t*)0x7fff001fee0d = t373;
    *(uint8_t*)0x7fff001fee0c = t374;
    *(uint8_t*)0x7fff001fee0b = t375;
    *(uint8_t*)0x7fff001fee0a = t376;
    *(uint8_t*)0x7fff001fee09 = t377;
    *(uint64_t*)0x7fff001fee08 = v3008;

    // 0x1412dcde9: mov r10d, r11d
    *(bytes<0>*)<sym> = t378;

    // 0x1412dcdec: and r10d, edx
    *(bytes<0>*)<sym> = t379;

    // 0x1412dcdf2: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = v3245;
    *(uint8_t*)0x7fff001fed92 = v3246;
    *(uint8_t*)0x7fff001fed91 = v3247;
    *(uint64_t*)0x7fff001fed90 = v3465;

    // 0x1412dcdff: cmp ebx, r8d
    *(bytes<0>*)<sym> = t380;

    // 0x1412dce07: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = t381;

    // 0x1412dce11: add r9d, ebx
    *(bytes<0>*)<sym> = t382;

    // 0x1412dce14: mov r14d, ecx
    *(bytes<0>*)<sym> = t383;

    // 0x1412dce17: sub r14d, r9d
    *(bytes<0>*)<sym> = t384;

    // 0x1412dce1a: add r11d, r14d
    *(bytes<0>*)<sym> = t385;

    // 0x1412dce1d: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x1412dce2b: neg r9d
    *(bytes<0>*)<sym> = t386;

    // 0x1412dce2e: and r12d, edx
    *(bytes<0>*)<sym> = t387;

    // 0x1412dce39: cmp r10d, r12d
    *(bytes<0>*)<sym> = t388;

    // 0x1412dce40: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = t389;

    // 0x1412dce51: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t390;

    // 0x1412dce6d: movzx ecx, cl
    *(bytes<0>*)<sym> = t391;
    *(bytes<0>*)<sym> = t392;

    // 0x1412dcf67: setne byte ptr [rdi + r15]
    *(uint8_t*)0x7fff001fed18 = t393;
    *(uint8_t*)0x7fff001fed18 = t393;

    // 0x1412dd031: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x5c4e036afa6cf8a1;

    // 0x1412dd034: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1412dd044: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x5c4e036afa6cf8a2;

    // 0x1412dd04a: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4299;

    // 0x1412dd0c1: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = v3245;
    *(uint8_t*)0x7fff001feda2 = v3246;
    *(uint8_t*)0x7fff001feda1 = v3247;
    *(uint64_t*)0x7fff001feda0 = v4429;

    // 0x1412dd0d8: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4464;

    // 0x1412dd180: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412dd186: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x48ba93;

    // 0x1412dd1c1: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412dd1ce: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412dd1d8: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x5cf58f;

    // 0x1412dd22a: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xb4;
    *(uint8_t*)0x7fff001fed66 = 0x73;
    *(uint8_t*)0x7fff001fed65 = 0xee;
    *(uint8_t*)0x7fff001fed64 = 0x7a;
    *(uint8_t*)0x7fff001fed63 = 0xc7;
    *(uint8_t*)0x7fff001fed62 = 0xc8;
    *(uint8_t*)0x7fff001fed61 = 0xba;
    *(uint64_t*)0x7fff001fed60 = v4910;

    // 0x1412dd26a: mov qword ptr [r14 + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v5017;

    // 0x1412dd34b: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0xb2;
    *(uint8_t*)0x7fff001fed5e = 0x9d;
    *(uint8_t*)0x7fff001fed5d = 0x8e;
    *(uint8_t*)0x7fff001fed5c = 0x1c;
    *(uint8_t*)0x7fff001fed5b = 0xb4;
    *(uint8_t*)0x7fff001fed5a = 0xae;
    *(uint8_t*)0x7fff001fed59 = 0xd8;
    *(uint64_t*)0x7fff001fed58 = v5280;

    // 0x1412dd3a1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x39eab6a4ac226196;

    // 0x1412dd3b1: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5396;

    // 0x1412dd4be: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5702;

    // 0x1412dd4d7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5730;

    // 0x1412dd5e9: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6054;

    // 0x1412dd635: cmp r10, rcx
    *(bytes<0>*)<sym> = t394;

    // 0x1412dd649: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = v3245;
    *(uint8_t*)0x7fff001fed72 = v3246;
    *(uint8_t*)0x7fff001fed71 = v3247;
    *(uint64_t*)0x7fff001fed70 = v5848;

    // 0x1412dd678: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t395;
    *(uint8_t*)0x7fff001fedd6 = t396;
    *(uint8_t*)0x7fff001fedd5 = t397;
    *(uint8_t*)0x7fff001fedd4 = t398;
    *(uint8_t*)0x7fff001fedd3 = t399;
    *(uint8_t*)0x7fff001fedd2 = t400;
    *(uint8_t*)0x7fff001fedd1 = t401;
    *(uint64_t*)0x7fff001fedd0 = v6235;

    // 0x1412dd6f9: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6391;

    // 0x1412dd700: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x8f;
    *(uint8_t*)0x7fff001fedee = 0x6b;
    *(uint8_t*)0x7fff001feded = 0x31;
    *(uint8_t*)0x7fff001fedec = 0xc5;
    *(uint8_t*)0x7fff001fedeb = 0x5d;
    *(uint8_t*)0x7fff001fedea = 0xcb;
    *(uint8_t*)0x7fff001fede9 = 0xcb;
    *(uint64_t*)0x7fff001fede8 = v6410;

    // 0x1412dd77d: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t402;
    *(uint8_t*)0x7fff001fedce = t403;
    *(uint8_t*)0x7fff001fedcd = t404;
    *(uint8_t*)0x7fff001fedcc = t405;
    *(uint8_t*)0x7fff001fedcb = t406;
    *(uint8_t*)0x7fff001fedca = t407;
    *(uint8_t*)0x7fff001fedc9 = t408;
    *(uint64_t*)0x7fff001fedc8 = v6611;

    // 0x1412dd794: mov ecx, edx
    *(bytes<0>*)<sym> = t409;

    // 0x1412dd796: or ecx, esi
    *(bytes<0>*)<sym> = t410;

    // 0x1412dd798: add esi, edx
    *(bytes<0>*)<sym> = t411;

    // 0x1412dd79a: sub esi, ecx
    *(bytes<0>*)<sym> = t412;

    // 0x1412dd7a2: mov eax, r8d
    *(bytes<0>*)<sym> = t413;

    // 0x1412dd7a8: and eax, 0x3fffffff
    *(bytes<0>*)<sym> = t414;

    // 0x1412dd7b9: and r8d, ebx
    *(bytes<0>*)<sym> = t415;

    // 0x1412dd7bc: mov r9d, edx
    *(bytes<0>*)<sym> = t409;

    // 0x1412dd7bf: and r9d, ebx
    *(bytes<0>*)<sym> = t416;

    // 0x1412dd7c2: and edi, ebx
    *(bytes<0>*)<sym> = t417;

    // 0x1412dd7c4: lea r10d, [r14 - 1]
    *(bytes<0>*)<sym> = t418;

    // 0x1412dd7c8: and r10d, ebx
    *(bytes<0>*)<sym> = t419;

    // 0x1412dd7cd: cmp r8d, r10d
    *(bytes<0>*)<sym> = t420;

    // 0x1412dd7d4: add edx, esi
    *(bytes<0>*)<sym> = t421;

    // 0x1412dd7d6: add edx, 0x1fffffff
    *(bytes<0>*)<sym> = t422;

    // 0x1412dd7dc: and edx, ebx
    *(bytes<0>*)<sym> = t423;

    // 0x1412dd7de: cmp edi, edx
    *(bytes<0>*)<sym> = t424;

    // 0x1412dd7e3: add ecx, esi
    *(bytes<0>*)<sym> = t425;

    // 0x1412dd7e5: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t426;

    // 0x1412dd7f4: cmp edx, r9d
    *(bytes<0>*)<sym> = t427;

    // 0x1412dd80b: movzx eax, sil
    *(bytes<0>*)<sym> = t428;
    *(bytes<0>*)<sym> = t429;

    // 0x1412dd820: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6217;

    // 0x1412dd859: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t430;
    *(uint8_t*)0x7fff001fedbe = t431;
    *(uint8_t*)0x7fff001fedbd = t432;
    *(uint8_t*)0x7fff001fedbc = t433;
    *(uint8_t*)0x7fff001fedbb = t434;
    *(uint8_t*)0x7fff001fedba = t435;
    *(uint8_t*)0x7fff001fedb9 = t436;
    *(uint64_t*)0x7fff001fedb8 = v6987;

    // 0x1412dd88c: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6325;

    // 0x1412dd8b5: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t437;
    *(uint8_t*)0x7fff001fee0e = t438;
    *(uint8_t*)0x7fff001fee0d = t439;
    *(uint8_t*)0x7fff001fee0c = t440;
    *(uint8_t*)0x7fff001fee0b = t441;
    *(uint8_t*)0x7fff001fee0a = t442;
    *(uint8_t*)0x7fff001fee09 = t443;
    *(uint64_t*)0x7fff001fee08 = v7127;

    // 0x1412dd8d0: mov eax, r14d
    *(bytes<0>*)<sym> = t444;

    // 0x1412dd8da: or eax, r9d
    *(bytes<0>*)<sym> = t445;

    // 0x1412dd8dd: lea ecx, [r14 + r9]
    *(bytes<0>*)<sym> = t446;

    // 0x1412dd8e3: sub ecx, eax
    *(bytes<0>*)<sym> = t447;

    // 0x1412dd8ef: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t448;
    *(uint8_t*)0x7fff001fedb6 = t449;
    *(uint8_t*)0x7fff001fedb5 = t450;
    *(uint8_t*)0x7fff001fedb4 = t451;
    *(uint8_t*)0x7fff001fedb3 = t452;
    *(uint8_t*)0x7fff001fedb2 = t453;
    *(uint8_t*)0x7fff001fedb1 = t454;
    *(uint64_t*)0x7fff001fedb0 = v7218;

    // 0x1412dd8f7: mov eax, r14d
    *(bytes<0>*)<sym> = t444;

    // 0x1412dd8ff: and eax, edx
    *(bytes<0>*)<sym> = t455;

    // 0x1412dd901: and edi, edx
    *(bytes<0>*)<sym> = t456;

    // 0x1412dd903: and ecx, edx
    *(bytes<0>*)<sym> = t457;

    // 0x1412dd919: mov r15d, r10d
    *(bytes<0>*)<sym> = t458;

    // 0x1412dd91c: and r15d, r8d
    *(bytes<0>*)<sym> = t459;

    // 0x1412dd91f: lea ebx, [r10 + rsi]
    *(bytes<0>*)<sym> = t460;

    // 0x1412dd923: or r10d, esi
    *(bytes<0>*)<sym> = t461;

    // 0x1412dd928: cmp eax, edi
    *(bytes<0>*)<sym> = t462;

    // 0x1412dd92f: cmp ecx, edi
    *(bytes<0>*)<sym> = t463;

    // 0x1412dd934: add ebx, edx
    *(bytes<0>*)<sym> = t464;

    // 0x1412dd938: and edi, r8d
    *(bytes<0>*)<sym> = t465;

    // 0x1412dd93b: sub ebx, r10d
    *(bytes<0>*)<sym> = t466;

    // 0x1412dd93e: sub ebx, eax
    *(bytes<0>*)<sym> = t467;

    // 0x1412dd940: and r8d, ebx
    *(bytes<0>*)<sym> = t468;

    // 0x1412dd952: mov ebx, r14d
    *(bytes<0>*)<sym> = t469;

    // 0x1412dd958: cmp r15d, edi
    *(bytes<0>*)<sym> = t470;

    // 0x1412dd95f: add esi, edx
    *(bytes<0>*)<sym> = t471;

    // 0x1412dd961: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = t472;

    // 0x1412dd971: cmp r8d, edi
    *(bytes<0>*)<sym> = t473;

    // 0x1412dd97c: mov qword ptr [rsi], rdi
    *(uint8_t*)0x7fff001fee47 = 0x8f;
    *(uint8_t*)0x7fff001fee46 = 0x6b;
    *(uint8_t*)0x7fff001fee45 = 0x31;
    *(uint8_t*)0x7fff001fee44 = 0xc5;
    *(uint8_t*)0x7fff001fee43 = 0x5d;
    *(uint8_t*)0x7fff001fee42 = 0xcb;
    *(uint8_t*)0x7fff001fee41 = 0xcb;
    *(uint64_t*)0x7fff001fee40 = v7481;

    // 0x1412dd983: mov qword ptr [rsi + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t474;
    *(uint8_t*)0x7fff001fee4e = t475;
    *(uint8_t*)0x7fff001fee4d = t476;
    *(uint8_t*)0x7fff001fee4c = t477;
    *(uint8_t*)0x7fff001fee4b = t478;
    *(uint8_t*)0x7fff001fee4a = t479;
    *(uint8_t*)0x7fff001fee49 = t480;
    *(uint64_t*)0x7fff001fee48 = v7494;

    // 0x1412dd98b: mov qword ptr [rsi + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t481;
    *(uint8_t*)0x7fff001fee76 = t482;
    *(uint8_t*)0x7fff001fee75 = t483;
    *(uint8_t*)0x7fff001fee74 = t484;
    *(uint8_t*)0x7fff001fee73 = t485;
    *(uint8_t*)0x7fff001fee72 = t486;
    *(uint8_t*)0x7fff001fee71 = t487;
    *(uint64_t*)0x7fff001fee70 = v7507;

    // 0x1412dd993: mov qword ptr [rsi + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t488;
    *(uint8_t*)0x7fff001fee96 = t489;
    *(uint8_t*)0x7fff001fee95 = t490;
    *(uint8_t*)0x7fff001fee94 = t491;
    *(uint8_t*)0x7fff001fee93 = t492;
    *(uint8_t*)0x7fff001fee92 = t493;
    *(uint8_t*)0x7fff001fee91 = t494;
    *(uint64_t*)0x7fff001fee90 = v7520;

    // 0x1412dd997: mov qword ptr [rsi + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t495;
    *(uint8_t*)0x7fff001feece = t496;
    *(uint8_t*)0x7fff001feecd = t497;
    *(uint8_t*)0x7fff001feecc = t498;
    *(uint8_t*)0x7fff001feecb = t499;
    *(uint8_t*)0x7fff001feeca = t500;
    *(uint8_t*)0x7fff001feec9 = t501;
    *(uint64_t*)0x7fff001feec8 = v7208;

    // 0x1412dd9a5: add r10d, eax
    *(bytes<0>*)<sym> = t502;

    // 0x1412dd9a8: neg r10d
    *(bytes<0>*)<sym> = t503;

    // 0x1412dd9ab: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = t504;

    // 0x1412dd9d4: movzx eax, r14b
    *(bytes<0>*)<sym> = t505;
    *(bytes<0>*)<sym> = t506;

    // 0x1412dda03: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t507;
    *(uint8_t*)0x7fff001fef2e = t508;
    *(uint8_t*)0x7fff001fef2d = t509;
    *(uint8_t*)0x7fff001fef2c = t510;
    *(uint8_t*)0x7fff001fef2b = t511;
    *(uint8_t*)0x7fff001fef2a = t512;
    *(uint8_t*)0x7fff001fef29 = t513;
    *(uint64_t*)0x7fff001fef28 = v7701;

    // 0x1412dda14: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7729;

    // 0x1412dda30: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7761;

    // 0x1412ddb41: mov qword ptr [rax + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0xb4;
    *(uint8_t*)0x7fff001fef36 = 0x73;
    *(uint8_t*)0x7fff001fef35 = 0xee;
    *(uint8_t*)0x7fff001fef34 = 0x7a;
    *(uint8_t*)0x7fff001fef33 = 0xc7;
    *(uint8_t*)0x7fff001fef32 = 0xc8;
    *(uint8_t*)0x7fff001fef31 = 0xba;
    *(uint64_t*)0x7fff001fef30 = v8091;

    // 0x1412ddc82: mov qword ptr [r14 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t514;
    *(uint8_t*)0x7fff001fefb6 = t515;
    *(uint8_t*)0x7fff001fefb5 = t516;
    *(uint8_t*)0x7fff001fefb4 = t517;
    *(uint8_t*)0x7fff001fefb3 = t518;
    *(uint8_t*)0x7fff001fefb2 = t519;
    *(uint8_t*)0x7fff001fefb1 = t520;
    *(uint64_t*)0x7fff001fefb0 = v8458;

    // 0x1412ddcce: mov qword ptr [r14 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x7a;
    *(uint8_t*)0x7fff001fefde = 0xad;
    *(uint8_t*)0x7fff001fefdd = 0xd4;
    *(uint8_t*)0x7fff001fefdc = 0x19;
    *(uint8_t*)0x7fff001fefdb = 0xe4;
    *(uint8_t*)0x7fff001fefda = 0x3b;
    *(uint8_t*)0x7fff001fefd9 = 0x85;
    *(uint64_t*)0x7fff001fefd8 = v8539;

    // 0x1412ddcdc: mov qword ptr [r14 + 0x1a0], r13
    *(uint8_t*)0x7fff001fefe7 = 0xd9;
    *(uint8_t*)0x7fff001fefe6 = 0x54;
    *(uint8_t*)0x7fff001fefe5 = 0xa7;
    *(uint8_t*)0x7fff001fefe4 = 0xf8;
    *(uint8_t*)0x7fff001fefe3 = 0x4e;
    *(uint8_t*)0x7fff001fefe2 = 0x47;
    *(uint8_t*)0x7fff001fefe1 = 0xee;
    *(uint64_t*)0x7fff001fefe0 = v8558;

    // 0x1412ddcf7: mov qword ptr [r14 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0xe0;
    *(uint8_t*)0x7fff001feff6 = 0xd7;
    *(uint8_t*)0x7fff001feff5 = 0xf1;
    *(uint8_t*)0x7fff001feff4 = 0x79;
    *(uint8_t*)0x7fff001feff3 = 0xc;
    *(uint8_t*)0x7fff001feff2 = 0x64;
    *(uint8_t*)0x7fff001feff1 = 0x3c;
    *(uint64_t*)0x7fff001feff0 = v8587;

    // 0x1403b15c9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x15;
    *(uint64_t*)0x7fff001fee38 = 0x1403b15ce;

    // 0x1403b15d6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x15;
    *(uint64_t*)0x7fff001feff8 = 0x1403b15da;

    // 0xb473ee7ac7c8d05f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = 0xa5;
```
