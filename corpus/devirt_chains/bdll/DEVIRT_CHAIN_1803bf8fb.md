# Devirtualized pseudocode — chain bdll_1803bf8fb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bf8fb` |
| seed | `0xfdcf499a6e3d0c3f` |
| insns_emulated | `4000` |
| expected_insns | `1359` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6fb2380cbd556a8b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1241 |
| raw mem_writes | 6805 |
| stmts after lifting | 2968 |
| constant-only writes before fold | 1535 |
| constant-only writes after fold  | 1535 |
| byte-stores coalesced | 154 |
| stmts killed by DCE | 784 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x6fb2380cbd555665
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x6fb2380cbd556a8d
```

## CSE common sub-expressions

```
    t1 = (v2945 - v2842)
    t2 = (v2947 - v2936)
    t3 = (v2963 + v2955)
    t4 = (v2936 + v2842)
    t5 = (v2977 + v2973)
    t6 = (v2993 & v2792)
    t7 = (v2995 + v2995)
    t8 = (v3010 + v2792)
    t9 = (v3012 - v3002)
   t10 = (v3041 >> 0x28)
   t11 = (v3061 >> 0x27)
   t12 = (v3020 & v3081)
   t13 = zext<?>(v3090)
   t14 = zext<?>(v3108)
   t15 = (v3022 & v3081)
   t16 = zext<?>(v3132)
   t17 = zext<?>(v3141)
   t18 = (v3142 << 0x28)
   t19 = (v3150 | v3117)
   t20 = (v3229 ^ v2053)
   t21 = (v3543 * v3571)
   t22 = (v3828 & v3824)
   t23 = (v3830 + v3830)
   t24 = (v3826 + v3824)
   t25 = (v3845 - v3837)
   t26 = (v3859 + v3593)
   t27 = (v3933 & v3935)
   t28 = (v3849 & v3935)
   t29 = zext<?>(v3964)
   t30 = zext<?>(v3967)
   t31 = (v3851 & v3935)
   t32 = concat(0x0, (((~(v3991) & ~(v3995)) == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v4153)
   t34 = zext<?>(v4171)
   t35 = zext<?>(v4180)
   t36 = zext<?>(v4189)
   t37 = (v4190 << 0x28)
   t38 = (v4198 | v3975)
   t39 = zext<?>(v4223)
   t40 = zext<?>(v4229)
   t41 = (v4234 ^ v4232)
   t42 = (v4236 * v4232)
   t43 = (v4247 >> 0x3c)
   t44 = (v4256 >> 0x20)
   t45 = (v4258 >> (zext<64>(extract<7:0>(v4249)) & 0x3f))
   t46 = (v4274 ^ v4272)
   t47 = (v4276 * v4272)
   t48 = (v4287 >> 0x3c)
   t49 = (v4296 >> 0x20)
   t50 = (v4298 >> (zext<64>(extract<7:0>(v4289)) & 0x3f))
   t51 = (v4265 ^ v4243)
   t52 = (v4312 * v4232)
   t53 = (v4305 ^ v4283)
   t54 = (v4323 * v4272)
   t55 = (v4330 ^ v4319)
   t56 = concat(0x0, ((v4398 == 1) ? 0x1 : 0x0))
   t57 = (v4422 ^ v4409)
   t58 = (v4424 * v4409)
   t59 = (v4435 >> 0x3c)
   t60 = (v4444 >> 0x20)
   t61 = (v4446 >> (zext<64>(extract<7:0>(v4437)) & 0x3f))
   t62 = (v4453 ^ v4431)
   t63 = (v4469 * v4409)
   t64 = (v4476 ^ v4319)
   t65 = concat(0x0, ((v4515 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v4519)
   t67 = (v4230 ^ v4529)
   t68 = (v4531 * v4529)
   t69 = (v4542 >> 0x3c)
   t70 = (v4551 >> 0x20)
   t71 = (v4553 >> (zext<64>(extract<7:0>(v4544)) & 0x3f))
   t72 = (v4560 ^ v4538)
   t73 = (v4582 * v4529)
   t74 = zext<?>(v4593)
   t75 = (v4589 ^ v4487)
   t76 = concat(0x0, ((v4623 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v4638)
   t78 = (v4646 * v4639)
   t79 = (v4654 - v4648)
   t80 = (v4648 + v4670)
   t81 = (v4672 + v4363)
   t82 = (v4680 + v4699)
   t83 = (v4841 * v4639)
   t84 = (v4871 + v4879)
   t85 = (v5003 - v5005)
   t86 = (v5019 - v5005)
   t87 = (v5087 * v4639)
   t88 = (v5093 - v5089)
   t89 = (v5109 + v5089)
   t90 = (v5117 + v5125)
   t91 = (v5178 * v4639)
   t92 = (v5192 - v5186)
   t93 = (v5186 + v5285)
   t94 = (v5764 ^ v5760)
   t95 = (v5766 * v5760)
   t96 = (v5777 >> 0x3c)
   t97 = (v5786 >> 0x20)
   t98 = (v5788 >> (zext<64>(extract<7:0>(v5779)) & 0x3f))
   t99 = (v5795 ^ v5773)
  t100 = (v5814 * v5760)
  t101 = (v5827 ^ v5825)
  t102 = (v5831 * v5825)
  t103 = (v5842 >> 0x3c)
  t104 = (v5851 >> 0x20)
  t105 = (v5853 >> (zext<64>(extract<7:0>(v5844)) & 0x3f))
  t106 = (v5860 ^ v5838)
  t107 = (v5867 * v5825)
  t108 = (v5874 ^ v5821)
  t109 = concat(0x0, ((v5935 == 0) ? 0x1 : 0x0))
  t110 = (v5945 ^ v5943)
  t111 = (v5949 * v5943)
  t112 = (v5960 >> 0x3c)
  t113 = (v5969 >> 0x20)
  t114 = (v5971 >> (zext<64>(extract<7:0>(v5962)) & 0x3f))
  t115 = (v5978 ^ v5956)
  t116 = (v6002 * v5943)
  t117 = (v6009 ^ v5821)
  t118 = concat(extract<63:8>(v5987), ((v6028 == 0) ? 0x1 : 0x0))
  t119 = (v5947 ^ v6036)
  t120 = (v6038 * v6036)
  t121 = (v6049 >> 0x3c)
  t122 = (v6058 >> 0x20)
  t123 = (v6060 >> (zext<64>(extract<7:0>(v6051)) & 0x3f))
  t124 = (v6067 ^ v6045)
  t125 = (v6074 * v6036)
  t126 = (v6081 ^ v5821)
  t127 = zext<?>(v6092)
  t128 = concat(extract<63:8>(v6093), (((v6028 == 0) ? 0x1 : 0x0) | ((v5935 == 0) ? 0x1 : 0x0)))
  t129 = concat(0xdaf9ef95111461, ((v6110 == 0) ? 0x1 : 0x0))
  t130 = concat(extract<63:8>(v6093), ((((v6028 == 0) ? 0x1 : 0x0) | ((v5935 == 0) ? 0x1 : 0x0)) | ((v6110 == 0) ? 0x1 : 0x0)))
  t131 = (v6143 ^ v6141)
  t132 = (v6145 * v6141)
  t133 = (v6156 >> 0x3c)
  t134 = (v6165 >> 0x20)
  t135 = (v6167 >> (zext<64>(extract<7:0>(v6158)) & 0x3f))
  t136 = zext<?>(v6182)
  t137 = (v6174 ^ v6152)
  t138 = (v6205 * v6141)
  t139 = (v6212 ^ v4319)
  t140 = (v6234 - v5901)
  t141 = (v6303 + v6255)
  t142 = (v6831 * v6833)
  t143 = (v6845 * v6833)
  t144 = (v6874 + v6899)
  t145 = (v6874 + v6891)
  t146 = (v6903 + v6882)
  t147 = (v6866 + v6952)
  t148 = (v6931 - v6952)
  t149 = (v6923 - v6952)
  t150 = (v7069 * v3164)
  t151 = (v7122 + v3388)
  t152 = (v7095 + v7140)
  t153 = (v7165 - v7140)
  t154 = (v7132 - v7140)
  t155 = (v6891 - v7271)
  t156 = (v7273 + v6882)
  t157 = (v7289 - v7271)
  t158 = (v7299 + v7271)
  t159 = (v7281 - v7299)
  t160 = (v7319 - v7303)
  t161 = -(v7337)
  t162 = (v7425 - v7317)
  t163 = concat(extract<63:8>(v7208), 0x1)
  t164 = concat(extract<63:8>(v7208), 0x0)
  t165 = (v7508 - v7317)
  t166 = (v7585 & v6899)
  t167 = (v7587 + v7587)
  t168 = (v7602 + v6899)
  t169 = (v7604 - v7594)
  t170 = (v7612 & v7622)
  t171 = zext<?>(v7633)
  t172 = zext<?>(v7651)
  t173 = (v7614 & v7622)
  t174 = zext<?>(v7675)
  t175 = zext<?>(v7701)
  t176 = (v7702 << 0x28)
  t177 = (v7710 | v7660)
  t178 = (v7726 * v7717)
  t179 = (v7717 * v7738)
  t180 = (v7754 + v7317)
  t181 = (v7818 + v7746)
  t182 = (v7870 - v7872)
  t183 = (v7886 - v7872)
  t184 = (v7976 - v7974)
  t185 = (v7990 * v7974)
  t186 = (v7862 - v7974)
  t187 = (v8168 + v7872)
  t188 = (v8200 + v8192)
  t189 = (v8224 - v8220)
  t190 = (v8240 + v8232)
  t191 = (v8202 - v8220)
  t192 = (v8274 + v8220)
  t193 = (v8298 + v8290)
  t194 = zext<?>(v8430)
  t195 = concat(extract<63:8>(v8431), (((v4623 == 1) ? 0x1 : 0x0) & v4406))
  t196 = zext<?>(v8440)
  t197 = concat(extract<63:8>(v8441), 0x0)
  t198 = concat(extract<63:8>(v8431), ((v6110 == 0) ? 0x1 : 0x0))
  t199 = concat(extract<63:8>(v8431), (((v6110 == 0) ? 0x1 : 0x0) | ((v5935 == 0) ? 0x1 : 0x0)))
  t200 = concat(extract<63:8>(v8431), ((((v6110 == 0) ? 0x1 : 0x0) | ((v5935 == 0) ? 0x1 : 0x0)) | ((v6028 == 0) ? 0x1 : 0x0)))
  t201 = zext<?>(v8476)
  t202 = (v8553 * v8555)
  t203 = (v8555 * v8561)
  t204 = (v8700 >> 0x1d)
  t205 = zext<?>(v8752)
  t206 = (v8764 << 0x1d)
  t207 = zext<?>(v8781)
  t208 = zext<?>(v8784)
  t209 = (v8785 | v8774)
  t210 = zext<?>(v8808)
  t211 = zext<?>(v8816)
  t212 = (v8824 >> 0x3a)
  t213 = concat(0x0, (extract<7:0>(v8826) + zext<?>(v8851)))
  t214 = zext<?>(v8882)
  t215 = (v8883 << 0x3a)
  t216 = zext<?>(v8892)
  t217 = zext<?>(v8900)
  t218 = (v8909 & v8911)
  t219 = (v8913 | v8885)
  t220 = (v8927 & v8920)
  t221 = (v8920 >> 0x27)
  t222 = zext<?>(v8943)
  t223 = (v8936 * v8948)
  t224 = extract<127:64>((zext<?>(v8936) * 0x96e5db8000000000))
  t225 = zext<?>(v8959)
  t226 = (v8970 * v8968)
  t227 = extract<127:64>((zext<?>(v8970) * 0x94496613192dcbb7))
  t228 = zext<?>(v8977)
  t229 = (v8972 + v8955)
  t230 = zext<?>(v8994)
  t231 = zext<?>(v9026)
  t232 = zext<?>(v9029)
  t233 = zext<?>(v9037)
  t234 = zext<?>(v9048)
  t235 = zext<?>(v9051)
  t236 = zext<?>(v9059)
  t237 = zext<?>(v9068)
  t238 = zext<?>(v9071)
  t239 = zext<?>(v9080)
  t240 = (v9088 >> 0x1d)
  t241 = (v9097 >> 0x1c)
  t242 = zext<?>(v9106)
  t243 = concat(0x0, ((v9123 == 1) ? 0x1 : 0x0))
  t244 = concat(0x0, (((~(v9140) & ~(v9144)) == 1) ? 0x1 : 0x0))
  t245 = zext<?>(v9148)
  t246 = zext<?>(v9159)
  t247 = zext<?>(v9170)
  t248 = zext<?>(v9178)
  t249 = zext<?>(v9187)
  t250 = zext<?>(v9198)
  t251 = (v9188 << 0x1d)
  t252 = (v9206 | v9081)
  t253 = zext<?>(v9220)
  t254 = (v9228 >> 0x3a)
  t255 = zext<?>(v9237)
  t256 = (v8986 >> 0x39)
  t257 = concat(extract<63:8>(v9245), (extract<7:0>(v9245) & 0x37))
  t258 = concat(0x1d91c0, ((v9263 == 1) ? 0x1 : 0x0))
  t259 = concat(extract<63:8>(v9149), ((v9276 == 1) ? 0x1 : 0x0))
  t260 = concat(0x0, (((v9123 == 1) ? 0x1 : 0x0) & ((v9276 == 1) ? 0x1 : 0x0)))
  t261 = concat(0x0, ((((v9123 == 1) ? 0x1 : 0x0) & ((v9276 == 1) ? 0x1 : 0x0)) | ((v9263 == 1) ? 0x1 : 0x0)))
  t262 = concat(extract<63:8>(v9171), (((~(v9296) & ~(v9300)) == 1) ? 0x1 : 0x0))
  t263 = zext<?>(v9456)
  t264 = zext<?>(v9465)
  t265 = concat(extract<63:8>(v9466), ((v9479 == 1) ? 0x1 : 0x0))
  t266 = concat(0x0, ((((~(v9140) & ~(v9144)) == 1) ? 0x1 : 0x0) & ((v9479 == 1) ? 0x1 : 0x0)))
  t267 = concat(0x0, (((((~(v9140) & ~(v9144)) == 1) ? 0x1 : 0x0) & ((v9479 == 1) ? 0x1 : 0x0)) | (((~(v9296) & ~(v9300)) == 1) ? 0x1 : 0x0)))
  t268 = concat(0x0, ((((((~(v9140) & ~(v9144)) == 1) ? 0x1 : 0x0) & ((v9479 == 1) ? 0x1 : 0x0)) | (((~(v9296) & ~(v9300)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v9245) & 0x37)))
  t269 = concat(0x0, (((((v9123 == 1) ? 0x1 : 0x0) & ((v9276 == 1) ? 0x1 : 0x0)) | ((v9263 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9237)))
  t270 = concat(0x0, ((((((v9123 == 1) ? 0x1 : 0x0) & ((v9276 == 1) ? 0x1 : 0x0)) | ((v9263 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9237)) - ((((((~(v9140) & ~(v9144)) == 1) ? 0x1 : 0x0) & ((v9479 == 1) ? 0x1 : 0x0)) | (((~(v9296) & ~(v9300)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v9245) & 0x37))))
  t271 = (v9213 & v9521)
  t272 = concat(0x0, (((((((v9123 == 1) ? 0x1 : 0x0) & ((v9276 == 1) ? 0x1 : 0x0)) | ((v9263 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9237)) - ((((((~(v9140) & ~(v9144)) == 1) ? 0x1 : 0x0) & ((v9479 == 1) ? 0x1 : 0x0)) | (((~(v9296) & ~(v9300)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v9245) & 0x37))) + 0x1b))
  t273 = zext<?>(v9549)
  t274 = (v9550 << 0x3a)
  t275 = (v9523 + v9532)
  t276 = (v9559 + v9552)
  t277 = (v9589 + v9575)
  t278 = (v9581 - v9575)
  t279 = (v9634 + v6216)
  t280 = extract<63:56>(v2059)
  t281 = extract<55:48>(v2059)
  t282 = extract<47:40>(v2059)
  t283 = extract<39:32>(v2059)
  t284 = extract<31:24>(v2059)
  t285 = extract<23:16>(v2059)
  t286 = extract<15:8>(v2059)
  t287 = extract<63:56>(v2050)
  t288 = extract<55:48>(v2050)
  t289 = extract<47:40>(v2050)
  t290 = extract<39:32>(v2050)
  t291 = extract<31:24>(v2050)
  t292 = extract<23:16>(v2050)
  t293 = extract<15:8>(v2050)
  t294 = extract<63:56>(v2056)
  t295 = extract<55:48>(v2056)
  t296 = extract<47:40>(v2056)
  t297 = extract<39:32>(v2056)
  t298 = extract<31:24>(v2056)
  t299 = extract<23:16>(v2056)
  t300 = extract<15:8>(v2056)
  t301 = extract<63:56>(v2048)
  t302 = extract<55:48>(v2048)
  t303 = extract<47:40>(v2048)
  t304 = extract<39:32>(v2048)
  t305 = extract<31:24>(v2048)
  t306 = extract<23:16>(v2048)
  t307 = extract<15:8>(v2048)
  t308 = extract<63:56>(v2049)
  t309 = extract<55:48>(v2049)
  t310 = extract<47:40>(v2049)
  t311 = extract<39:32>(v2049)
  t312 = extract<31:24>(v2049)
  t313 = extract<23:16>(v2049)
  t314 = extract<15:8>(v2049)
  t315 = extract<63:56>(v2055)
  t316 = extract<55:48>(v2055)
  t317 = extract<47:40>(v2055)
  t318 = extract<39:32>(v2055)
  t319 = extract<31:24>(v2055)
  t320 = extract<23:16>(v2055)
  t321 = extract<15:8>(v2055)
  t322 = extract<63:56>(v2054)
  t323 = extract<55:48>(v2054)
  t324 = extract<47:40>(v2054)
  t325 = extract<39:32>(v2054)
  t326 = extract<31:24>(v2054)
  t327 = extract<23:16>(v2054)
  t328 = extract<15:8>(v2054)
  t329 = extract<63:56>(v2051)
  t330 = extract<55:48>(v2051)
  t331 = extract<47:40>(v2051)
  t332 = extract<39:32>(v2051)
  t333 = extract<31:24>(v2051)
  t334 = extract<23:16>(v2051)
  t335 = extract<15:8>(v2051)
  t336 = extract<63:56>(v2247)
  t337 = extract<55:48>(v2247)
  t338 = extract<47:40>(v2247)
  t339 = extract<39:32>(v2247)
  t340 = extract<31:24>(v2247)
  t341 = extract<23:16>(v2247)
  t342 = extract<15:8>(v2247)
  t343 = extract<63:56>(v2058)
  t344 = extract<55:48>(v2058)
  t345 = extract<47:40>(v2058)
  t346 = extract<39:32>(v2058)
  t347 = extract<31:24>(v2058)
  t348 = extract<23:16>(v2058)
  t349 = extract<15:8>(v2058)
  t350 = extract<63:56>(v2053)
  t351 = extract<55:48>(v2053)
  t352 = extract<47:40>(v2053)
  t353 = extract<39:32>(v2053)
  t354 = extract<31:24>(v2053)
  t355 = extract<23:16>(v2053)
  t356 = extract<15:8>(v2053)
  t357 = extract<63:56>(v2057)
  t358 = extract<55:48>(v2057)
  t359 = extract<47:40>(v2057)
  t360 = extract<39:32>(v2057)
  t361 = extract<31:24>(v2057)
  t362 = extract<23:16>(v2057)
  t363 = extract<15:8>(v2057)
  t364 = extract<63:56>(v2842)
  t365 = extract<55:48>(v2842)
  t366 = extract<47:40>(v2842)
  t367 = extract<39:32>(v2842)
  t368 = extract<31:24>(v2842)
  t369 = extract<23:16>(v2842)
  t370 = extract<15:8>(v2842)
  t371 = extract<63:56>(v2792)
  t372 = extract<55:48>(v2792)
  t373 = extract<47:40>(v2792)
  t374 = extract<39:32>(v2792)
  t375 = extract<31:24>(v2792)
  t376 = extract<23:16>(v2792)
  t377 = extract<15:8>(v2792)
  t378 = extract<63:56>(v3043)
  t379 = extract<55:48>(v3043)
  t380 = extract<47:40>(v3043)
  t381 = extract<39:32>(v3043)
  t382 = extract<31:24>(v3043)
  t383 = extract<23:16>(v3043)
  t384 = extract<15:8>(v3043)
  t385 = extract<63:56>(v3063)
  t386 = extract<55:48>(v3063)
  t387 = extract<47:40>(v3063)
  t388 = extract<39:32>(v3063)
  t389 = extract<31:24>(v3063)
  t390 = extract<23:16>(v3063)
  t391 = extract<15:8>(v3063)
  t392 = (extract<31:0>(v3063) & 0x5a5c0d)
  t393 = (v3083 - v3098)
  t394 = (extract<31:0>(v3043) + zext<?>(v3102))
  t395 = (v3083 - v3117)
  t396 = (v3108 - (v3090 + zext<?>(v3126)))
  t397 = (v3132 + 0xffad2e06)
  t398 = extract<63:56>(v3388)
  t399 = extract<55:48>(v3388)
  t400 = extract<47:40>(v3388)
  t401 = extract<39:32>(v3388)
  t402 = extract<31:24>(v3388)
  t403 = extract<23:16>(v3388)
  t404 = extract<15:8>(v3388)
  t405 = extract<63:56>(v3164)
  t406 = extract<55:48>(v3164)
  t407 = extract<47:40>(v3164)
  t408 = extract<39:32>(v3164)
  t409 = extract<31:24>(v3164)
  t410 = extract<23:16>(v3164)
  t411 = extract<15:8>(v3164)
  t412 = extract<63:56>(v3585)
  t413 = extract<55:48>(v3585)
  t414 = extract<47:40>(v3585)
  t415 = extract<39:32>(v3585)
  t416 = extract<31:24>(v3585)
  t417 = extract<23:16>(v3585)
  t418 = extract<15:8>(v3585)
  t419 = extract<63:56>(v3861)
  t420 = extract<55:48>(v3861)
  t421 = extract<47:40>(v3861)
  t422 = extract<39:32>(v3861)
  t423 = extract<31:24>(v3861)
  t424 = extract<23:16>(v3861)
  t425 = extract<15:8>(v3861)
  t426 = extract<63:56>(v3937)
  t427 = extract<55:48>(v3937)
  t428 = extract<47:40>(v3937)
  t429 = extract<39:32>(v3937)
  t430 = extract<31:24>(v3937)
  t431 = extract<23:16>(v3937)
  t432 = extract<15:8>(v3937)
  t433 = extract<31:0>(v3962)
  t434 = (v3964 & 0x409f96)
  t435 = (v3975 - v3955)
  t436 = extract<63:56>(v4023)
  t437 = extract<55:48>(v4023)
  t438 = extract<47:40>(v4023)
  t439 = extract<39:32>(v4023)
  t440 = extract<31:24>(v4023)
  t441 = extract<23:16>(v4023)
  t442 = extract<15:8>(v4023)
  t443 = extract<63:56>(v4036)
  t444 = extract<55:48>(v4036)
  t445 = extract<47:40>(v4036)
  t446 = extract<39:32>(v4036)
  t447 = extract<31:24>(v4036)
  t448 = extract<23:16>(v4036)
  t449 = extract<15:8>(v4036)
  t450 = extract<63:56>(v4049)
  t451 = extract<55:48>(v4049)
  t452 = extract<47:40>(v4049)
  t453 = extract<39:32>(v4049)
  t454 = extract<31:24>(v4049)
  t455 = extract<23:16>(v4049)
  t456 = extract<15:8>(v4049)
  t457 = extract<63:56>(v4062)
  t458 = extract<55:48>(v4062)
  t459 = extract<47:40>(v4062)
  t460 = extract<39:32>(v4062)
  t461 = extract<31:24>(v4062)
  t462 = extract<23:16>(v4062)
  t463 = extract<15:8>(v4062)
  t464 = extract<63:56>(v4075)
  t465 = extract<55:48>(v4075)
  t466 = extract<47:40>(v4075)
  t467 = extract<39:32>(v4075)
  t468 = extract<31:24>(v4075)
  t469 = extract<23:16>(v4075)
  t470 = extract<15:8>(v4075)
  t471 = extract<63:56>(v4101)
  t472 = extract<55:48>(v4101)
  t473 = extract<47:40>(v4101)
  t474 = extract<39:32>(v4101)
  t475 = extract<31:24>(v4101)
  t476 = extract<23:16>(v4101)
  t477 = extract<15:8>(v4101)
  t478 = (extract<31:0>(v3997) | v3967)
  t479 = (v3955 - v3824)
  t480 = (extract<31:0>(v4169) + zext<?>(v4163))
  t481 = (v4171 - v4153)
  t482 = (v4180 + 0xffa04fcb)
  t483 = extract<63:56>(v4205)
  t484 = extract<55:48>(v4205)
  t485 = extract<47:40>(v4205)
  t486 = extract<39:32>(v4205)
  t487 = extract<31:24>(v4205)
  t488 = extract<23:16>(v4205)
  t489 = extract<15:8>(v4205)
  t490 = (extract<31:0>(v2842) * 0xcbf6d93)
  t491 = extract<7:0>(v4223)
  t492 = zext<?>(v4228)
  t493 = (v4376 - v4383)
  t494 = ((v4398 == 1) ? 0x1 : 0x0)
  t495 = extract<31:0>(v4400)
  t496 = extract<63:56>(v4230)
  t497 = extract<55:48>(v4230)
  t498 = extract<47:40>(v4230)
  t499 = extract<39:32>(v4230)
  t500 = extract<31:24>(v4229)
  t501 = extract<23:16>(v4229)
  t502 = extract<15:8>(v4229)
  t503 = extract<63:56>(v4319)
  t504 = extract<55:48>(v4319)
  t505 = extract<47:40>(v4319)
  t506 = extract<39:32>(v4319)
  t507 = extract<31:24>(v4319)
  t508 = extract<23:16>(v4319)
  t509 = extract<15:8>(v4319)
  t510 = (v4480 - v4500)
  t511 = extract<31:0>(v4517)
  t512 = ((v4515 == 1) ? 0x1 : 0x0)
  t513 = extract<63:56>(v4569)
  t514 = extract<55:48>(v4569)
  t515 = extract<47:40>(v4569)
  t516 = extract<39:32>(v4569)
  t517 = extract<31:24>(v4569)
  t518 = extract<23:16>(v4569)
  t519 = extract<15:8>(v4569)
  t520 = (v4519 & extract<31:0>(v4400))
  t521 = extract<31:24>(v4593)
  t522 = extract<23:16>(v4593)
  t523 = extract<15:8>(v4593)
  t524 = (v4608 - v4615)
  t525 = ((v4623 == 1) ? 0x1 : 0x0)
  t526 = extract<31:0>(v4627)
  t527 = (v4593 & extract<31:0>(v4627))
  t528 = extract<63:56>(v4703)
  t529 = extract<55:48>(v4703)
  t530 = extract<47:40>(v4703)
  t531 = extract<39:32>(v4703)
  t532 = extract<31:24>(v4703)
  t533 = extract<23:16>(v4703)
  t534 = extract<15:8>(v4703)
  t535 = extract<63:56>(v5049)
  t536 = extract<55:48>(v5049)
  t537 = extract<47:40>(v5049)
  t538 = extract<39:32>(v5049)
  t539 = extract<31:24>(v5049)
  t540 = extract<23:16>(v5049)
  t541 = extract<15:8>(v5049)
  t542 = extract<63:56>(v5129)
  t543 = extract<55:48>(v5129)
  t544 = extract<47:40>(v5129)
  t545 = extract<39:32>(v5129)
  t546 = extract<31:24>(v5129)
  t547 = extract<23:16>(v5129)
  t548 = extract<15:8>(v5129)
  t549 = extract<63:56>(v5208)
  t550 = extract<55:48>(v5208)
  t551 = extract<47:40>(v5208)
  t552 = extract<39:32>(v5208)
  t553 = extract<31:24>(v5208)
  t554 = extract<23:16>(v5208)
  t555 = extract<15:8>(v5208)
  t556 = extract<63:56>(v5464)
  t557 = extract<55:48>(v5464)
  t558 = extract<47:40>(v5464)
  t559 = extract<39:32>(v5464)
  t560 = extract<31:24>(v5464)
  t561 = extract<23:16>(v5464)
  t562 = extract<15:8>(v5464)
  t563 = (v5920 - v5927)
  t564 = ((v5935 == 0) ? 0x1 : 0x0)
  t565 = extract<63:56>(v5987)
  t566 = extract<55:48>(v5987)
  t567 = extract<47:40>(v5987)
  t568 = extract<39:32>(v5987)
  t569 = extract<31:24>(v5987)
  t570 = extract<23:16>(v5987)
  t571 = extract<15:8>(v5987)
  t572 = (v6013 - v6020)
  t573 = ((v6028 == 0) ? 0x1 : 0x0)
  t574 = extract<31:0>(v6030)
  t575 = (v6085 - v6102)
  t576 = ((v6110 == 0) ? 0x1 : 0x0)
  t577 = ((((v6028 == 0) ? 0x1 : 0x0) | ((v5935 == 0) ? 0x1 : 0x0)) | ((v6110 == 0) ? 0x1 : 0x0))
  t578 = zext<?>(v6181)
  t579 = extract<63:56>(v6216)
  t580 = extract<55:48>(v6216)
  t581 = extract<47:40>(v6216)
  t582 = extract<39:32>(v6216)
  t583 = extract<31:24>(v6216)
  t584 = extract<23:16>(v6216)
  t585 = extract<15:8>(v6216)
  t586 = extract<63:56>(v7048)
  t587 = extract<55:48>(v7048)
  t588 = extract<47:40>(v7048)
  t589 = extract<39:32>(v7048)
  t590 = extract<31:24>(v7048)
  t591 = extract<23:16>(v7048)
  t592 = extract<15:8>(v7048)
  t593 = extract<63:56>(v7252)
  t594 = extract<55:48>(v7252)
  t595 = extract<47:40>(v7252)
  t596 = extract<39:32>(v7252)
  t597 = extract<31:24>(v7252)
  t598 = extract<23:16>(v7252)
  t599 = extract<15:8>(v7252)
  t600 = extract<63:56>(v7566)
  t601 = extract<55:48>(v7566)
  t602 = extract<47:40>(v7566)
  t603 = extract<39:32>(v7566)
  t604 = extract<31:24>(v7566)
  t605 = extract<23:16>(v7566)
  t606 = extract<15:8>(v7566)
  t607 = (extract<31:0>(v7631) & 0xdd2db5)
  t608 = (v7624 - v3937)
  t609 = (extract<31:0>(v7649) + zext<?>(v7643))
  t610 = (v7624 - v7660)
  t611 = (v7651 - (v7633 + zext<?>(v7669)))
  t612 = extract<63:56>(v7686)
  t613 = extract<55:48>(v7686)
  t614 = extract<47:40>(v7686)
  t615 = extract<39:32>(v7686)
  t616 = extract<31:24>(v7686)
  t617 = extract<23:16>(v7686)
  t618 = extract<15:8>(v7686)
  t619 = (v7675 + 0xffee96da)
  t620 = extract<63:56>(v7822)
  t621 = extract<55:48>(v7822)
  t622 = extract<47:40>(v7822)
  t623 = extract<39:32>(v7822)
  t624 = extract<31:24>(v7822)
  t625 = extract<23:16>(v7822)
  t626 = extract<15:8>(v7822)
  t627 = extract<63:56>(v7955)
  t628 = extract<55:48>(v7955)
  t629 = extract<47:40>(v7955)
  t630 = extract<39:32>(v7955)
  t631 = extract<31:24>(v7955)
  t632 = extract<23:16>(v7955)
  t633 = extract<15:8>(v7955)
  t634 = extract<63:56>(v8308)
  t635 = extract<55:48>(v8308)
  t636 = extract<47:40>(v8308)
  t637 = extract<39:32>(v8308)
  t638 = extract<31:24>(v8308)
  t639 = extract<23:16>(v8308)
  t640 = extract<15:8>(v8308)
  t641 = ((((v6110 == 0) ? 0x1 : 0x0) | ((v5935 == 0) ? 0x1 : 0x0)) | ((v6028 == 0) ? 0x1 : 0x0))
  t642 = zext<?>(v8475)
  t643 = extract<63:56>(v8571)
  t644 = extract<55:48>(v8571)
  t645 = extract<47:40>(v8571)
  t646 = extract<39:32>(v8571)
  t647 = extract<31:24>(v8571)
  t648 = extract<23:16>(v8571)
  t649 = extract<15:8>(v8571)
  t650 = extract<63:56>(v8590)
  t651 = extract<55:48>(v8590)
  t652 = extract<47:40>(v8590)
  t653 = extract<39:32>(v8590)
  t654 = extract<31:24>(v8590)
  t655 = extract<23:16>(v8590)
  t656 = extract<15:8>(v8590)
  t657 = extract<31:0>(v8702)
  t658 = extract<31:0>(v8698)
  t659 = (v8781 & 0x1fffffff)
  t660 = (v8752 & 0x1fffffff)
  t661 = (extract<7:0>(v8826) + zext<?>(v8851))
  t662 = zext<?>(v8881)
  t663 = (extract<31:0>(v8698) << 0xe)
  t664 = (v8892 - extract<31:0>(v8792))
  t665 = (extract<31:0>(v8936) * 0x98c)
  t666 = (extract<95:64>((zext<?>(v8936) * 0x96e5db8000000000)) + v8943)
  t667 = (v8900 + extract<95:64>((zext<?>(v8970) * 0x94496613192dcbb7)))
  t668 = ((v8977 + v8959) + zext<?>(v8988))
  t669 = extract<31:0>(v8986)
  t670 = (v9026 & 0xd555665)
  t671 = (v9029 + v9029)
  t672 = extract<31:0>((v8986 + v9046))
  t673 = (v9048 & 0x1fffffff)
  t674 = -(v9037)
  t675 = extract<31:0>((v8986 + v9060))
  t676 = (v9068 + 0x1d555665)
  t677 = (v9071 & 0x1fffffff)
  t678 = (extract<31:0>(v9099) & 0x1b2380cb)
  t679 = (v9051 - 0x1d555665)
  t680 = (v9080 - v9051)
  t681 = (extract<31:0>(v9090) + extract<31:0>(v9129))
  t682 = (0x1d91c065 + v9148)
  t683 = (v9159 & 0x1fffffff)
  t684 = (v9159 - v9106)
  t685 = (v9178 - extract<31:0>(v9146))
  t686 = (v9187 & 0x1fffffff)
  t687 = (v8994 << 0x6)
  t688 = (extract<31:0>(v9230) | v9220)
  t689 = (v9170 - 0x1d91c065)
  t690 = (v9148 & 0x1fffffff)
  t691 = (v9198 - v9170)
  t692 = extract<63:56>(v9317)
  t693 = extract<55:48>(v9317)
  t694 = extract<47:40>(v9317)
  t695 = extract<39:32>(v9317)
  t696 = extract<31:24>(v9317)
  t697 = extract<23:16>(v9317)
  t698 = extract<15:8>(v9317)
  t699 = extract<63:56>(v9330)
  t700 = extract<55:48>(v9330)
  t701 = extract<47:40>(v9330)
  t702 = extract<39:32>(v9330)
  t703 = extract<31:24>(v9330)
  t704 = extract<23:16>(v9330)
  t705 = extract<15:8>(v9330)
  t706 = extract<63:56>(v7417)
  t707 = extract<55:48>(v7417)
  t708 = extract<47:40>(v7417)
  t709 = extract<39:32>(v7417)
  t710 = extract<31:24>(v7417)
  t711 = extract<23:16>(v7417)
  t712 = extract<15:8>(v7417)
  t713 = extract<63:56>(v9354)
  t714 = extract<55:48>(v9354)
  t715 = extract<47:40>(v9354)
  t716 = extract<39:32>(v9354)
  t717 = extract<31:24>(v9354)
  t718 = extract<23:16>(v9354)
  t719 = extract<15:8>(v9354)
  t720 = extract<63:56>(v9367)
  t721 = extract<55:48>(v9367)
  t722 = extract<47:40>(v9367)
  t723 = extract<39:32>(v9367)
  t724 = extract<31:24>(v9367)
  t725 = extract<23:16>(v9367)
  t726 = extract<15:8>(v9367)
  t727 = extract<63:56>(v9380)
  t728 = extract<55:48>(v9380)
  t729 = extract<47:40>(v9380)
  t730 = extract<39:32>(v9380)
  t731 = extract<31:24>(v9380)
  t732 = extract<23:16>(v9380)
  t733 = extract<15:8>(v9380)
  t734 = extract<63:56>(v8072)
  t735 = extract<55:48>(v8072)
  t736 = extract<47:40>(v8072)
  t737 = extract<39:32>(v8072)
  t738 = extract<31:24>(v8072)
  t739 = extract<23:16>(v8072)
  t740 = extract<15:8>(v8072)
  t741 = extract<63:56>(v9417)
  t742 = extract<55:48>(v9417)
  t743 = extract<47:40>(v9417)
  t744 = extract<39:32>(v9417)
  t745 = extract<31:24>(v9417)
  t746 = extract<23:16>(v9417)
  t747 = extract<15:8>(v9417)
  t748 = (v9106 + extract<31:0>(v9146))
  t749 = -(v9456)
  t750 = (v9465 & 0x1fffffff)
  t751 = (((((((v9123 == 1) ? 0x1 : 0x0) & ((v9276 == 1) ? 0x1 : 0x0)) | ((v9263 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9237)) - ((((((~(v9140) & ~(v9144)) == 1) ? 0x1 : 0x0) & ((v9479 == 1) ? 0x1 : 0x0)) | (((~(v9296) & ~(v9300)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v9245) & 0x37))) + 0x1b)
  t752 = zext<?>(v9548)
  t753 = extract<63:56>(v9611)
  t754 = extract<55:48>(v9611)
  t755 = extract<47:40>(v9611)
  t756 = extract<39:32>(v9611)
  t757 = extract<31:24>(v9611)
  t758 = extract<23:16>(v9611)
  t759 = extract<15:8>(v9611)
  t760 = extract<7:0>(v10002)
  t761 = (0x2 * extract<7:0>(v10002))
  t762 = (0x3 * extract<7:0>(v10002))
  t763 = (0x4 * extract<7:0>(v10002))
  t764 = (0x5 * extract<7:0>(v10002))
  t765 = (0x6 * extract<7:0>(v10002))
  t766 = (0x7 * extract<7:0>(v10002))
  t767 = (0x8 * extract<7:0>(v10002))
  t768 = (0x9 * extract<7:0>(v10002))
  t769 = (0xa * extract<7:0>(v10002))
  t770 = (0xb * extract<7:0>(v10002))
  t771 = (0xc * extract<7:0>(v10002))
  t772 = (0xd * extract<7:0>(v10002))
  t773 = (0xe * extract<7:0>(v10002))
  t774 = (0xf * extract<7:0>(v10002))
  t775 = (0x10 * extract<7:0>(v10002))
  t776 = (0x11 * extract<7:0>(v10002))
  t777 = (0x12 * extract<7:0>(v10002))
  t778 = (0x13 * extract<7:0>(v10002))
  t779 = (0x14 * extract<7:0>(v10002))
  t780 = (0x15 * extract<7:0>(v10002))
  t781 = (0x16 * extract<7:0>(v10002))
  t782 = (0x17 * extract<7:0>(v10002))
  t783 = (0x18 * extract<7:0>(v10002))
  t784 = (0x19 * extract<7:0>(v10002))
  t785 = (0x1a * extract<7:0>(v10002))
  t786 = (0x1b * extract<7:0>(v10002))
  t787 = (0x1c * extract<7:0>(v10002))
  t788 = (0x1d * extract<7:0>(v10002))
  t789 = (0x1e * extract<7:0>(v10002))
  t790 = (0x1f * extract<7:0>(v10002))
  t791 = (0x20 * extract<7:0>(v10002))
  t792 = (0x21 * extract<7:0>(v10002))
  t793 = (0x22 * extract<7:0>(v10002))
  t794 = (0x23 * extract<7:0>(v10002))
  t795 = (0x24 * extract<7:0>(v10002))
  t796 = (0x25 * extract<7:0>(v10002))
  t797 = (0x26 * extract<7:0>(v10002))
  t798 = (0x27 * extract<7:0>(v10002))
  t799 = (0x28 * extract<7:0>(v10002))
  t800 = (0x29 * extract<7:0>(v10002))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f25e36: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180459b74: mov rbp, rsp
    rbp = v2770;

    // 0x180459b7e: mov rdi, qword ptr [r12 + 8]
    rdi = v2059;

    // 0x180459b83: mov rbx, r12
    rbx = v2673;

    // 0x180459b86: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180459bb8: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180459c1b: mov rax, r15
    rax = v2943;

    // 0x180459c1e: sub rax, rdx
    rax = t1;

    // 0x180459c21: sub rax, rsi
    rax = t2;

    // 0x180459c2e: add rcx, rax
    rcx = t3;

    // 0x180459c31: imul rcx, r14
    rcx = v2965;

    // 0x180459c35: add rsi, rdx
    rsi = t4;

    // 0x180459c38: add rsi, rcx
    rsi = t5;

    // 0x180459c45: and rcx, rdi
    rcx = t6;

    // 0x180459c48: add rcx, rcx
    rcx = t7;

    // 0x180459c55: add rax, rdi
    rax = t8;

    // 0x180459c58: mov rdx, rax
    rdx = v3012;

    // 0x180459c5b: sub rax, rcx
    rax = t9;

    // 0x180459c65: mov r8, rdi
    r8 = v2792;

    // 0x180459c68: shr r8, 0x28
    r8 = t10;

    // 0x180459c70: mov rcx, rdi
    rcx = v2792;

    // 0x180459c73: shr rcx, 0x27
    rcx = t11;

    // 0x180459c88: and rdx, r9
    rdx = t12;

    // 0x180459c8b: and ecx, 0x5a5c0d
    rcx = t13;

    // 0x180459c9e: adc r8d, 0
    r8 = t14;

    // 0x180459ca2: and rax, r9
    rax = t15;

    // 0x180459ca8: sbb r8d, ecx
    r8 = t16;

    // 0x180459cab: add r8d, 0xffad2e06
    r8 = t17;

    // 0x180459cb2: shl r8, 0x28
    r8 = t18;

    // 0x180459cb6: or r8, rax
    r8 = t19;

    // 0x180459cb9: mov r12, r8
    r12 = v3157;

    // 0x180459cc9: mov rcx, qword ptr [rbx + 0x170]
    rcx = v2411;

    // 0x180459cda: mov r8, rcx
    r8 = v3175;

    // 0x180459cdd: mov r9, rcx
    r9 = v3175;

    // 0x180459ce0: xor r8, rdi
    r8 = v3177;

    // 0x180459ce7: mov rcx, r8
    rcx = v3190;

    // 0x180459cee: mov r10, r8
    r10 = v3190;

    // 0x180459d05: mov rdx, rcx
    rdx = v3221;

    // 0x180459d0f: mov r11, r10
    r11 = v3238;

    // 0x180459d1c: mov r8, r9
    r8 = v3181;

    // 0x180459d1f: mov rdi, r9
    rdi = v3181;

    // 0x180459d22: xor r8, rax
    r8 = v3244;

    // 0x180459d29: mov rcx, r8
    rcx = v3257;

    // 0x180459d30: mov r9, r8
    r9 = v3257;

    // 0x180459d45: mov rax, r9
    rax = v3293;

    // 0x180459d55: mov r9, rdi
    r9 = v3248;

    // 0x180459d5f: xor r9, r8
    r9 = v3317;

    // 0x180459d66: mov rcx, r9
    rcx = v3339;

    // 0x180459d6d: mov r10, r9
    r10 = v3339;

    // 0x180459d8b: xor rdx, qword ptr [rbx + 0x138]
    rdx = t20;

    // 0x180459dbc: mov r9, rdi
    r9 = v3248;

    // 0x180459dbf: xor r9, r8
    r9 = v3449;

    // 0x180459dc6: mov rcx, r9
    rcx = v3460;

    // 0x180459dcd: mov r10, r9
    r10 = v3460;

    // 0x180459df8: mov rdi, rcx
    rdi = v3521;

    // 0x180459dfb: mov rdx, rcx
    rdx = v3521;

    // 0x180459e02: mov rax, r12
    rax = v3164;

    // 0x180459e21: imul rax, rcx
    rax = t21;

    // 0x180459e2f: mov rcx, rdi
    rcx = v3556;

    // 0x180459e36: add rcx, rax
    rcx = v3573;

    // 0x180459e39: mov rdi, rcx
    rdi = v3585;

    // 0x180459e57: mov r10, qword ptr [rbx + 0xc0]
    r10 = v2398;

    // 0x180459e61: mov rax, r15
    rax = v3628;

    // 0x180459e64: mov r9, r15
    r9 = v3628;

    // 0x180459e77: imul r15, r14
    r15 = v3650;

    // 0x180459e8f: mov r12, r13
    r12 = v2796;

    // 0x180459e95: mov r8, r9
    r8 = v3638;

    // 0x180459e9f: mov rax, r9
    rax = v3638;

    // 0x180459eb2: imul rcx, r14
    rcx = v3725;

    // 0x180459ecd: mov rax, r8
    rax = v3700;

    // 0x180459ee0: imul rcx, r14
    rcx = v3785;

    // 0x180459ef8: mov r14, qword ptr [rbp - 0x90]
    r14 = v2792;

    // 0x180459eff: mov rax, r14
    rax = v3826;

    // 0x180459f02: and rax, r9
    rax = t22;

    // 0x180459f05: add rax, rax
    rax = t23;

    // 0x180459f08: lea rcx, [r14 + r9]
    rcx = t24;

    // 0x180459f0c: mov r10, r14
    r10 = v3826;

    // 0x180459f0f: mov r14, rcx
    r14 = v3845;

    // 0x180459f12: sub rcx, rax
    rcx = t25;

    // 0x180459f15: mov rax, qword ptr [rbx + 0x38]
    rax = v2050;

    // 0x180459f19: add rax, rdi
    rax = t26;

    // 0x180459f31: add rax, qword ptr [rbx + 0x50]
    rax = v2234;

    // 0x180459f54: mov rdi, r10
    rdi = v3847;

    // 0x180459f61: and rdi, rax
    rdi = t27;

    // 0x180459f6b: and r14, rax
    r14 = t28;

    // 0x180459f6e: mov r10, qword ptr [rbp - 0x88]
    r10 = v3063;

    // 0x180459f75: mov r13d, r10d
    r13 = t29;

    // 0x180459f78: and r13d, 0x409f96
    r13 = t30;

    // 0x180459f7f: and rcx, rax
    rcx = t31;

    // 0x180459f87: seta al
    rax = t32;

    // 0x180459f91: mov r10, qword ptr [rbx]
    r10 = v2710;

    // 0x180459f9b: mov rdi, qword ptr [rbx + 0x78]
    rdi = v2048;

    // 0x180459fa6: mov rdi, qword ptr [rbx + 0x80]
    rdi = v2049;

    // 0x180459fb4: mov rdi, qword ptr [rbx + 0xa0]
    rdi = v2055;

    // 0x180459fc2: mov rdi, qword ptr [rbx + 0xb8]
    rdi = v2054;

    // 0x180459fd0: mov rdi, qword ptr [rbx + 0xc8]
    rdi = v2051;

    // 0x180459fec: mov rdx, qword ptr [rbx + 0x120]
    rdx = v2058;

    // 0x18045a024: or eax, r13d
    rax = t33;

    // 0x18045a02a: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3043;

    // 0x18045a02e: adc esi, 0
    rsi = t34;

    // 0x18045a031: sub esi, eax
    rsi = t35;

    // 0x18045a033: add esi, 0xffa04fcb
    rsi = t36;

    // 0x18045a039: shl rsi, 0x28
    rsi = t37;

    // 0x18045a03d: or rsi, rcx
    rsi = t38;

    // 0x18045a044: imul eax, dword ptr [rbp - 0x38], 0xcbf6d93
    rax = t39;

    // 0x18045a04b: movzx r10d, al
    r10 = t40;

    // 0x18045a059: mov r14, r10
    r14 = v4230;

    // 0x18045a05c: xor r14, rsi
    r14 = t41;

    // 0x18045a05f: imul r14, rsi
    r14 = t42;

    // 0x18045a063: mov rcx, r14
    rcx = v4243;

    // 0x18045a066: shr rcx, 0x3c
    rcx = t43;

    // 0x18045a06a: mov rdx, r14
    rdx = v4243;

    // 0x18045a06d: shr rdx, 0x20
    rdx = t44;

    // 0x18045a071: shr rdx, cl
    rdx = t45;

    // 0x18045a07e: mov r13, r10
    r13 = v4230;

    // 0x18045a081: xor r13, rax
    r13 = t46;

    // 0x18045a084: imul r13, rax
    r13 = t47;

    // 0x18045a088: mov rcx, r13
    rcx = v4283;

    // 0x18045a08b: shr rcx, 0x3c
    rcx = t48;

    // 0x18045a08f: mov rbx, r13
    rbx = v4283;

    // 0x18045a092: shr rbx, 0x20
    rbx = t49;

    // 0x18045a096: shr rbx, cl
    rbx = t50;

    // 0x18045a099: xor rdx, r14
    rdx = t51;

    // 0x18045a09c: imul rdx, rsi
    rdx = t52;

    // 0x18045a0a0: xor rbx, r13
    rbx = t53;

    // 0x18045a0a3: imul rbx, rax
    rbx = t54;

    // 0x18045a0cc: mov r12, rax
    r12 = v4336;

    // 0x18045a0d6: xor rbx, rdx
    rbx = t55;

    // 0x18045a0e9: sete r9b
    r9 = t56;

    // 0x18045a102: mov rbx, r10
    rbx = v4230;

    // 0x18045a105: xor rbx, rdi
    rbx = t57;

    // 0x18045a108: imul rbx, rdi
    rbx = t58;

    // 0x18045a10c: mov rcx, rbx
    rcx = v4431;

    // 0x18045a10f: shr rcx, 0x3c
    rcx = t59;

    // 0x18045a113: mov r14, rbx
    r14 = v4431;

    // 0x18045a116: shr r14, 0x20
    r14 = t60;

    // 0x18045a11a: shr r14, cl
    r14 = t61;

    // 0x18045a12b: xor r14, rbx
    r14 = t62;

    // 0x18045a12e: imul r14, rdi
    r14 = t63;

    // 0x18045a132: xor r14, rdx
    r14 = t64;

    // 0x18045a135: mov rdi, rdx
    rdi = v4319;

    // 0x18045a14b: sete cl
    rcx = t65;

    // 0x18045a14e: mov r14d, ecx
    r14 = t66;

    // 0x18045a161: xor r10, r8
    r10 = t67;

    // 0x18045a164: imul r10, r8
    r10 = t68;

    // 0x18045a168: mov rcx, r10
    rcx = v4538;

    // 0x18045a16b: shr rcx, 0x3c
    rcx = t69;

    // 0x18045a16f: mov rbx, r10
    rbx = v4538;

    // 0x18045a172: shr rbx, 0x20
    rbx = t70;

    // 0x18045a176: shr rbx, cl
    rbx = t71;

    // 0x18045a183: mov r15, qword ptr [rbp - 0x90]
    r15 = v2792;

    // 0x18045a18e: xor rbx, r10
    rbx = t72;

    // 0x18045a191: imul rbx, r8
    rbx = t73;

    // 0x18045a195: and r14d, r9d
    r14 = t74;

    // 0x18045a19c: xor rbx, rdi
    rbx = t75;

    // 0x18045a1b1: sete al
    rax = t76;

    // 0x18045a1b7: mov ecx, r14d
    rcx = t74;

    // 0x18045a1ba: and ecx, eax
    rcx = t77;

    // 0x18045a1c0: imul rdx, rcx
    rdx = t78;

    // 0x18045a1c4: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3638;

    // 0x18045a1ce: sub rsi, rdx
    rsi = t79;

    // 0x18045a1d1: mov r11, qword ptr [rbp - 0x18]
    r11 = v3626;

    // 0x18045a1d5: add rdx, r11
    rdx = t80;

    // 0x18045a1d8: add rdx, r12
    rdx = t81;

    // 0x18045a1db: mov rax, qword ptr [rbp - 0x120]
    rax = v2872;

    // 0x18045a1e2: mov r9, qword ptr [rbp - 0x30]
    r9 = v2902;

    // 0x18045a1e6: or rax, r9
    rax = v4688;

    // 0x18045a1e9: imul rsi, rax
    rsi = v4662;

    // 0x18045a1ed: add rdx, rsi
    rdx = t82;

    // 0x18045a201: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2796;

    // 0x18045a240: mov rsi, r10
    rsi = v4652;

    // 0x18045a260: mov rbx, r13
    rbx = v4345;

    // 0x18045a273: imul rdi, qword ptr [rbp - 0x10]
    rdi = v4812;

    // 0x18045a28b: imul r14, rcx
    r14 = t83;

    // 0x18045a28f: add rdx, r14
    rdx = t84;

    // 0x18045a292: mov r15, qword ptr [rbp - 0x100]
    r15 = v2829;

    // 0x18045a2ad: sub rsi, rdx
    rsi = v4906;

    // 0x18045a2c0: add rdi, rdx
    rdi = v4932;

    // 0x18045a2c3: mov rsi, r9
    rsi = v4690;

    // 0x18045a2ca: add rdi, rbx
    rdi = v4940;

    // 0x18045a2f5: mov rdx, rdi
    rdx = v4984;

    // 0x18045a2f8: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3164;

    // 0x18045a2ff: sub rdx, rdi
    rdx = t85;

    // 0x18045a306: mov r9, qword ptr [rbp - 0x70]
    r9 = v3388;

    // 0x18045a30a: sub r9, rdi
    r9 = t86;

    // 0x18045a30d: sub r9, rdx
    r9 = v5021;

    // 0x18045a310: add rdx, rdi
    rdx = v5005;

    // 0x18045a317: add r9, rdx
    r9 = v5037;

    // 0x18045a33f: imul rsi, rcx
    rsi = t87;

    // 0x18045a346: sub rdx, rsi
    rdx = t88;

    // 0x18045a34c: add rdi, rsi
    rdi = t89;

    // 0x18045a34f: imul rdx, rax
    rdx = v5101;

    // 0x18045a353: add rdi, rdx
    rdi = t90;

    // 0x18045a381: imul r13, rcx
    r13 = t91;

    // 0x18045a385: mov rcx, r10
    rcx = v4652;

    // 0x18045a38b: sub rcx, r13
    rcx = t92;

    // 0x18045a38e: imul rcx, rax
    rcx = v5200;

    // 0x18045a3a6: mov rdi, rax
    rdi = v5225;

    // 0x18045a3b3: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3248;

    // 0x18045a3ba: mov rdx, r12
    rdx = v5237;

    // 0x18045a3bd: xor rdx, rax
    rdx = v5235;

    // 0x18045a3c4: mov rcx, rdx
    rcx = v5248;

    // 0x18045a3cb: mov rsi, rdx
    rsi = v5248;

    // 0x18045a3d8: mov r14, rdi
    r14 = v5277;

    // 0x18045a3f7: mov rbx, r12
    rbx = v5237;

    // 0x18045a3fa: xor rbx, r11
    rbx = v5316;

    // 0x18045a401: mov rcx, rbx
    rcx = v5327;

    // 0x18045a408: mov rax, rbx
    rax = v5327;

    // 0x18045a426: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3293;

    // 0x18045a444: mov r11, r12
    r11 = v5237;

    // 0x18045a447: xor r11, rdi
    r11 = v5395;

    // 0x18045a44e: mov rcx, r11
    rcx = v5406;

    // 0x18045a455: mov rbx, r11
    rbx = v5406;

    // 0x18045a476: mov r9, rcx
    r9 = v5455;

    // 0x18045a479: add r13, r14
    r13 = t93;

    // 0x18045a488: mov r10, r8
    r10 = v4724;

    // 0x18045a497: mov r8, qword ptr [rbp - 0x10]
    r8 = v2932;

    // 0x18045a4ac: sub rdi, rdx
    rdi = v5524;

    // 0x18045a4af: imul rdi, rcx
    rdi = v5526;

    // 0x18045a4ca: mov r11, r12
    r11 = v5237;

    // 0x18045a4cd: xor r11, rsi
    r11 = v5558;

    // 0x18045a4d4: mov rcx, r11
    rcx = v5569;

    // 0x18045a4db: mov r14, r11
    r14 = v5569;

    // 0x18045a4ec: mov rsi, r8
    rsi = v5504;

    // 0x18045a50e: mov r13, rcx
    r13 = v5652;

    // 0x18045a51f: mov rbx, r12
    rbx = v5237;

    // 0x18045a522: xor rbx, r11
    rbx = v5658;

    // 0x18045a529: mov rcx, rbx
    rcx = v5669;

    // 0x18045a530: mov r14, rbx
    r14 = v5669;

    // 0x18045a54e: add rdi, rdx
    rdi = v5534;

    // 0x18045a56b: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4101;

    // 0x18045a572: mov r11, r9
    r11 = v5762;

    // 0x18045a575: xor r11, rdx
    r11 = t94;

    // 0x18045a578: imul r11, rdx
    r11 = t95;

    // 0x18045a57c: mov rcx, r11
    rcx = v5773;

    // 0x18045a57f: shr rcx, 0x3c
    rcx = t96;

    // 0x18045a583: mov rax, r11
    rax = v5773;

    // 0x18045a586: shr rax, 0x20
    rax = t97;

    // 0x18045a58a: shr rax, cl
    rax = t98;

    // 0x18045a591: add rsi, rdi
    rsi = v5734;

    // 0x18045a594: xor rax, r11
    rax = t99;

    // 0x18045a597: imul rax, rdx
    rax = t100;

    // 0x18045a5a5: mov rdi, r9
    rdi = v5762;

    // 0x18045a5a8: mov r8, r9
    r8 = v5762;

    // 0x18045a5ab: xor rdi, rdx
    rdi = t101;

    // 0x18045a5ae: imul rdi, rdx
    rdi = t102;

    // 0x18045a5b2: mov rcx, rdi
    rcx = v5838;

    // 0x18045a5b5: shr rcx, 0x3c
    rcx = t103;

    // 0x18045a5b9: mov rbx, rdi
    rbx = v5838;

    // 0x18045a5bc: shr rbx, 0x20
    rbx = t104;

    // 0x18045a5c0: shr rbx, cl
    rbx = t105;

    // 0x18045a5c3: xor rbx, rdi
    rbx = t106;

    // 0x18045a5c6: imul rbx, rdx
    rbx = t107;

    // 0x18045a5ca: mov r9, r15
    r9 = v4891;

    // 0x18045a5d0: mov r15, r10
    r15 = v5487;

    // 0x18045a5e3: mov r10, rsi
    r10 = v5806;

    // 0x18045a5f1: xor rbx, rax
    rbx = t108;

    // 0x18045a601: setne r13b
    r13 = t109;

    // 0x18045a613: mov rdi, r8
    rdi = v5829;

    // 0x18045a616: mov rdx, r8
    rdx = v5829;

    // 0x18045a619: xor rdi, rsi
    rdi = t110;

    // 0x18045a61c: imul rdi, rsi
    rdi = t111;

    // 0x18045a620: mov rcx, rdi
    rcx = v5956;

    // 0x18045a623: shr rcx, 0x3c
    rcx = t112;

    // 0x18045a627: mov rbx, rdi
    rbx = v5956;

    // 0x18045a62a: shr rbx, 0x20
    rbx = t113;

    // 0x18045a62e: shr rbx, cl
    rbx = t114;

    // 0x18045a63b: mov r14, qword ptr [rbp - 0x40]
    r14 = v4205;

    // 0x18045a63f: mov r8, qword ptr [rbp - 0x28]
    r8 = v3805;

    // 0x18045a647: xor rbx, rdi
    rbx = t115;

    // 0x18045a64a: imul rbx, rsi
    rbx = t116;

    // 0x18045a64e: xor rbx, rax
    rbx = t117;

    // 0x18045a65e: setne r14b
    r14 = t118;

    // 0x18045a670: xor rdx, rsi
    rdx = t119;

    // 0x18045a673: imul rdx, rsi
    rdx = t120;

    // 0x18045a677: mov rcx, rdx
    rcx = v6045;

    // 0x18045a67a: shr rcx, 0x3c
    rcx = t121;

    // 0x18045a67e: mov rbx, rdx
    rbx = v6045;

    // 0x18045a681: shr rbx, 0x20
    rbx = t122;

    // 0x18045a685: shr rbx, cl
    rbx = t123;

    // 0x18045a688: xor rbx, rdx
    rbx = t124;

    // 0x18045a68b: imul rbx, rsi
    rbx = t125;

    // 0x18045a68f: xor rbx, rax
    rbx = t126;

    // 0x18045a692: mov eax, r14d
    rax = t127;

    // 0x18045a695: or al, r13b
    rax = t128;

    // 0x18045a6a5: setne cl
    rcx = t129;

    // 0x18045a6b4: or al, cl
    rax = t130;

    // 0x18045a6c0: mov r8, qword ptr [rbp - 0x68]
    r8 = v4230;

    // 0x18045a6c4: xor r8, rdi
    r8 = t131;

    // 0x18045a6c7: imul r8, rdi
    r8 = t132;

    // 0x18045a6cb: mov rcx, r8
    rcx = v6152;

    // 0x18045a6ce: shr rcx, 0x3c
    rcx = t133;

    // 0x18045a6d2: mov r9, r8
    r9 = v6152;

    // 0x18045a6d5: shr r9, 0x20
    r9 = t134;

    // 0x18045a6d9: shr r9, cl
    r9 = t135;

    // 0x18045a6dc: movzx eax, al
    rax = t136;

    // 0x18045a6e1: mov rsi, rax
    rsi = v6185;

    // 0x18045a6e8: xor r9, r8
    r9 = t137;

    // 0x18045a6eb: imul r9, rdi
    r9 = t138;

    // 0x18045a6ef: xor r9, qword ptr [rbp - 0x60]
    r9 = t139;

    // 0x18045a6fa: mov rax, r9
    rax = v6216;

    // 0x18045a704: sub rax, r10
    rax = t140;

    // 0x18045a707: sub rax, r11
    rax = v6247;

    // 0x18045a714: mov r9, r12
    r9 = v5237;

    // 0x18045a717: xor r9, rdx
    r9 = v6263;

    // 0x18045a71e: mov rcx, r9
    rcx = v6274;

    // 0x18045a725: mov r13, r9
    r13 = v6274;

    // 0x18045a739: add rdi, rax
    rdi = t141;

    // 0x18045a74d: mov rdx, r12
    rdx = v5237;

    // 0x18045a750: mov r8, r12
    r8 = v5237;

    // 0x18045a753: xor rdx, rax
    rdx = v6324;

    // 0x18045a75a: mov rcx, rdx
    rcx = v6337;

    // 0x18045a761: mov r9, rdx
    r9 = v6337;

    // 0x18045a776: mov r14, qword ptr [rbp - 0x30]
    r14 = v2902;

    // 0x18045a784: add rax, r10
    rax = v5901;

    // 0x18045a7b6: mov r12, r10
    r12 = v6453;

    // 0x18045a7ca: mov r10, r8
    r10 = v6328;

    // 0x18045a7cd: xor r10, r9
    r10 = v6468;

    // 0x18045a7d4: mov rcx, r10
    rcx = v6479;

    // 0x18045a7db: mov rbx, r10
    rbx = v6479;

    // 0x18045a821: mov r10, r8
    r10 = v6328;

    // 0x18045a824: xor r10, r9
    r10 = v6548;

    // 0x18045a82b: mov rcx, r10
    rcx = v6559;

    // 0x18045a832: mov rbx, r10
    rbx = v6559;

    // 0x18045a846: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4703;

    // 0x18045a888: mov rbx, r8
    rbx = v6328;

    // 0x18045a88b: xor rbx, r10
    rbx = v6671;

    // 0x18045a892: mov rcx, rbx
    rcx = v6682;

    // 0x18045a899: mov r14, rbx
    r14 = v6682;

    // 0x18045a8b4: sub r14, r11
    r14 = v6729;

    // 0x18045a8b7: sub r14, rdi
    r14 = v6737;

    // 0x18045a8ba: sub r14, rdx
    r14 = v6745;

    // 0x18045a8d1: add rax, rdx
    rax = v6771;

    // 0x18045a8ec: add rdx, rcx
    rdx = v6789;

    // 0x18045a904: mov r8, qword ptr [rbp - 0x40]
    r8 = v4205;

    // 0x18045a908: imul rax, r8
    rax = t142;

    // 0x18045a90c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3521;

    // 0x18045a926: mov r9, rdx
    r9 = v6841;

    // 0x18045a92d: add rsi, rax
    rsi = v6835;

    // 0x18045a930: imul rcx, r8
    rcx = t143;

    // 0x18045a93e: mov rax, qword ptr [rbp - 0xa8]
    rax = v2796;

    // 0x18045a956: mov r13, qword ptr [rbp - 0x90]
    r13 = v2792;

    // 0x18045a95d: lea rbx, [rcx + r13]
    rbx = t144;

    // 0x18045a961: add rcx, rdx
    rcx = t145;

    // 0x18045a964: add rcx, r14
    rcx = t146;

    // 0x18045a96b: add rbx, rdi
    rbx = v6901;

    // 0x18045a96e: add rcx, rdi
    rcx = v6911;

    // 0x18045a971: mov r9, qword ptr [rbp - 0x118]
    r9 = v5698;

    // 0x18045a978: or r9, qword ptr [rbp - 0x78]
    r9 = v5506;

    // 0x18045a97c: mov rdi, r9
    rdi = v6941;

    // 0x18045a97f: mov r10, r9
    r10 = v6941;

    // 0x18045a982: imul rdi, rbx
    rdi = v6923;

    // 0x18045a986: add rsi, rdi
    rsi = t147;

    // 0x18045a989: sub rcx, rdi
    rcx = t148;

    // 0x18045a98c: sub rbx, rdi
    rbx = t149;

    // 0x18045a98f: mov r9, qword ptr [rbp - 0x20]
    r9 = v5903;

    // 0x18045a997: add rsi, rcx
    rsi = v6956;

    // 0x18045a99a: sub rbx, rcx
    rbx = v6972;

    // 0x18045a99d: mov r12, qword ptr [rbp - 0x10]
    r12 = v6185;

    // 0x18045a9a1: mov rcx, r12
    rcx = v7002;

    // 0x18045a9a4: or rcx, r11
    rcx = v6799;

    // 0x18045a9ab: mov r15, qword ptr [rbp - 0x68]
    r15 = v6412;

    // 0x18045a9af: or rcx, r15
    rcx = v7024;

    // 0x18045a9bd: add rbx, rsi
    rbx = v6986;

    // 0x18045a9d4: imul rcx, qword ptr [rbp - 0xf8]
    rcx = t150;

    // 0x18045a9dc: mov rsi, rcx
    rsi = v7076;

    // 0x18045a9f4: add rcx, rsi
    rcx = v7080;

    // 0x18045aa11: mov rbx, qword ptr [rbp - 0x180]
    rbx = v3585;

    // 0x18045aa18: add rdi, rbx
    rdi = v7122;

    // 0x18045aa1b: add rbx, qword ptr [rbp - 0x70]
    rbx = t151;

    // 0x18045aa1f: imul rdi, r10
    rdi = v7124;

    // 0x18045aa23: mov rax, r10
    rax = v6950;

    // 0x18045aa2a: add rcx, rdi
    rcx = t152;

    // 0x18045aa2d: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3861;

    // 0x18045aa34: sub r8, rdi
    r8 = t153;

    // 0x18045aa37: sub rbx, rdi
    rbx = t154;

    // 0x18045aa3a: mov rsi, r12
    rsi = v7002;

    // 0x18045aa3d: or rsi, r9
    rsi = v6980;

    // 0x18045aa40: mov r10, r9
    r10 = v6980;

    // 0x18045aa43: mov rdi, r8
    rdi = v7167;

    // 0x18045aa4a: add rcx, rdi
    rcx = v7157;

    // 0x18045aa4d: sub rbx, rdi
    rbx = v7175;

    // 0x18045aa50: sub r8, rdi
    r8 = v7167;

    // 0x18045aa53: mov rdi, rbx
    rdi = v7208;

    // 0x18045aa5a: mov r9, r15
    r9 = v7024;

    // 0x18045aa5d: add rcx, rdi
    rcx = v7200;

    // 0x18045aa60: sub r8, rdi
    r8 = v7216;

    // 0x18045aa67: add r8, rcx
    r8 = v7232;

    // 0x18045aa71: mov rcx, qword ptr [rbp - 0x188]
    rcx = v4023;

    // 0x18045aa78: sub rdx, rcx
    rdx = t155;

    // 0x18045aa7b: add rdx, r14
    rdx = t156;

    // 0x18045aa7e: mov r15, qword ptr [rbp - 0x38]
    r15 = v2842;

    // 0x18045aa82: sub r15, rcx
    r15 = t157;

    // 0x18045aa85: imul r15, rax
    r15 = v7291;

    // 0x18045aa89: lea rax, [r15 + rcx]
    rax = t158;

    // 0x18045aa8d: sub rdx, r15
    rdx = t159;

    // 0x18045aa94: mov rcx, qword ptr [rbp - 0x190]
    rcx = v4049;

    // 0x18045aa9b: mov rdi, rcx
    rdi = v7317;

    // 0x18045aa9e: sub rdi, rax
    rdi = t160;

    // 0x18045aaa1: add rax, rdx
    rax = v7303;

    // 0x18045aaa4: add r15, rdx
    r15 = v7299;

    // 0x18045aaa7: sub rdi, rdx
    rdi = v7321;

    // 0x18045aaaa: neg r15
    r15 = t161;

    // 0x18045aaad: mov rdx, r15
    rdx = v7353;

    // 0x18045aab4: add rax, rdx
    rax = v7329;

    // 0x18045aab7: sub rdi, rdx
    rdi = v7345;

    // 0x18045aaba: sub r15, rdx
    r15 = v7353;

    // 0x18045aabd: mov r14, r9
    r14 = v7230;

    // 0x18045aac4: add rax, rdi
    rax = v7367;

    // 0x18045aac7: sub r15, rdi
    r15 = v7383;

    // 0x18045aace: add r15, rax
    r15 = v7397;

    // 0x18045aad1: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4036;

    // 0x18045aad8: sub r10, rcx
    r10 = t162;

    // 0x18045aaf1: mov rdx, qword ptr [rbp - 0x148]
    rdx = v5634;

    // 0x18045aaff: setne bl
    rbx = t163;

    // 0x18045ab02: or bl, dil
    rbx = t163;

    // 0x18045ab05: and bl, al
    rbx = t164;

    // 0x18045ab0a: or rdi, rsi
    rdi = v7185;

    // 0x18045ab0d: mov rax, rdi
    rax = v7493;

    // 0x18045ab10: mov rdx, r10
    rdx = v7427;

    // 0x18045ab17: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v4062;

    // 0x18045ab1e: sub r10, rcx
    r10 = t165;

    // 0x18045ab21: sub r10, rax
    r10 = v7510;

    // 0x18045ab24: sub rdx, rax
    rdx = v7502;

    // 0x18045ab27: add rax, rcx
    rax = v7317;

    // 0x18045ab2e: add rax, r10
    rax = v7534;

    // 0x18045ab31: sub rdx, r10
    rdx = v7526;

    // 0x18045ab38: add rdx, rax
    rdx = v7546;

    // 0x18045ab4c: and rax, r13
    rax = t166;

    // 0x18045ab4f: add rax, rax
    rax = t167;

    // 0x18045ab5c: add rsi, r13
    rsi = t168;

    // 0x18045ab5f: mov r10, rsi
    r10 = v7604;

    // 0x18045ab62: sub rsi, rax
    rsi = t169;

    // 0x18045ab6f: and r10, rbx
    r10 = t170;

    // 0x18045ab72: mov rax, qword ptr [rbp - 0x88]
    rax = v3063;

    // 0x18045ab79: and eax, 0xdd2db5
    rax = t171;

    // 0x18045ab85: mov r13, qword ptr [rbp - 0x80]
    r13 = v3043;

    // 0x18045ab89: adc r13d, 0
    r13 = t172;

    // 0x18045ab8d: and rsi, rbx
    rsi = t173;

    // 0x18045ab93: sbb r13d, eax
    r13 = t174;

    // 0x18045aba0: mov r10, qword ptr [rbp - 0x168]
    r10 = v5049;

    // 0x18045aba7: mov r8, qword ptr [rbp - 0x158]
    r8 = v4954;

    // 0x18045abb2: add r13d, 0xffee96da
    r13 = t175;

    // 0x18045abb9: shl r13, 0x28
    r13 = t176;

    // 0x18045abbd: or r13, rsi
    r13 = t177;

    // 0x18045abce: imul rsi, r13
    rsi = t178;

    // 0x18045abd2: mov r8, qword ptr [rbp - 0x48]
    r8 = v3521;

    // 0x18045abec: add rbx, rsi
    rbx = v7728;

    // 0x18045abef: imul r13, r10
    r13 = t179;

    // 0x18045abf3: add r13, rcx
    r13 = t180;

    // 0x18045abfa: add r8, r13
    r8 = v7758;

    // 0x18045abfd: mov r12, qword ptr [rbp - 0x20]
    r12 = v5903;

    // 0x18045ac01: mov rax, r12
    rax = v7778;

    // 0x18045ac04: mov rdx, r14
    rdx = v7391;

    // 0x18045ac07: or rax, r14
    rax = v7391;

    // 0x18045ac0a: or rax, qword ptr [rbp - 0x58]
    rax = v7006;

    // 0x18045ac15: mov r14, qword ptr [rbp - 0x60]
    r14 = v6950;

    // 0x18045ac19: or rax, r14
    rax = v7809;

    // 0x18045ac1c: imul rax, r8
    rax = v7770;

    // 0x18045ac20: add rax, rbx
    rax = t181;

    // 0x18045ac42: mov r8, qword ptr [rbp - 0x18]
    r8 = v3626;

    // 0x18045ac4c: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4075;

    // 0x18045ac53: mov r10, qword ptr [rbp - 0xf0]
    r10 = v4101;

    // 0x18045ac5a: sub rcx, r10
    rcx = t182;

    // 0x18045ac61: mov rsi, rax
    rsi = v7862;

    // 0x18045ac64: sub rsi, r10
    rsi = t183;

    // 0x18045ac67: sub rsi, rdi
    rsi = v7888;

    // 0x18045ac6a: sub rcx, rdi
    rcx = v7874;

    // 0x18045ac6d: add rdi, r10
    rdi = v7872;

    // 0x18045ac74: add rdi, rsi
    rdi = v7912;

    // 0x18045ac77: sub rcx, rsi
    rcx = v7904;

    // 0x18045ac85: add rcx, rdi
    rcx = v7924;

    // 0x18045ac8f: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2842;

    // 0x18045ac93: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4984;

    // 0x18045ac9a: sub rcx, rsi
    rcx = t184;

    // 0x18045acab: imul r13, rsi
    r13 = t185;

    // 0x18045acaf: sub r13, rcx
    r13 = v7992;

    // 0x18045acb7: sub rax, rsi
    rax = t186;

    // 0x18045acba: sub rax, rcx
    rax = v8008;

    // 0x18045acbd: sub rax, r13
    rax = v8016;

    // 0x18045acc0: add r13, rcx
    r13 = v7986;

    // 0x18045acc7: add r13, rax
    r13 = v8040;

    // 0x18045acca: add rsi, r13
    rsi = v7974;

    // 0x18045acd4: add r13, rsi
    r13 = v8052;

    // 0x18045acd7: mov rax, qword ptr [rbp - 0x170]
    rax = v5159;

    // 0x18045ace8: mov r11, qword ptr [rbp - 0x120]
    r11 = v2872;

    // 0x18045acef: or r9, r11
    r9 = v8098;

    // 0x18045acf2: or r9, rdx
    r9 = v8100;

    // 0x18045acf5: or r9, qword ptr [rbp - 0x58]
    r9 = v8107;

    // 0x18045acf9: imul r9, rax
    r9 = v8090;

    // 0x18045ad3d: add r8, r10
    r8 = t187;

    // 0x18045ad48: sub r8, rax
    r8 = v8172;

    // 0x18045ad55: add rsi, r8
    rsi = t188;

    // 0x18045ad5f: mov r8, rsi
    r8 = v8202;

    // 0x18045ad62: imul r8, r14
    r8 = v8218;

    // 0x18045ad66: sub rdi, rax
    rdi = v8210;

    // 0x18045ad69: sub rdi, r8
    rdi = t189;

    // 0x18045ad76: add r10, rdi
    r10 = t190;

    // 0x18045ad7d: sub rsi, r8
    rsi = t191;

    // 0x18045ad80: sub rsi, r10
    rsi = v8254;

    // 0x18045ad8b: add rax, rcx
    rax = v8156;

    // 0x18045ad8e: add rax, r8
    rax = t192;

    // 0x18045ad91: add rax, r10
    rax = v8282;

    // 0x18045ad9e: add rcx, rax
    rcx = t193;

    // 0x18045ada1: add rcx, rsi
    rcx = v8300;

    // 0x18045ada8: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v4127;

    // 0x18045adc0: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4114;

    // 0x18045adda: mov rdi, rsi
    rdi = v8359;

    // 0x18045addd: mov rsi, r11
    rsi = v8098;

    // 0x18045adf8: mov rsi, qword ptr [rbp - 0x140]
    rsi = v6453;

    // 0x18045ae07: or rsi, rcx
    rsi = v8416;

    // 0x18045ae0a: mov edx, dword ptr [rbp - 0x4c]
    rdx = t194;

    // 0x18045ae0d: and dl, byte ptr [rbp - 0xe0]
    rdx = t195;

    // 0x18045ae13: mov ecx, dword ptr [rbp - 0xe4]
    rcx = t196;

    // 0x18045ae19: and cl, byte ptr [rbp - 0x100]
    rcx = t197;

    // 0x18045ae1f: and cl, dl
    rcx = t197;

    // 0x18045ae21: mov dl, byte ptr [rbp - 3]
    rdx = t198;

    // 0x18045ae24: or dl, byte ptr [rbp - 4]
    rdx = t199;

    // 0x18045ae27: or dl, byte ptr [rbp - 5]
    rdx = t200;

    // 0x18045ae2e: movzx ecx, dl
    rcx = t201;

    // 0x18045ae34: or r14, rsi
    r14 = v8423;

    // 0x18045ae3b: imul r14, rax
    r14 = v8351;

    // 0x18045ae5e: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v5129;

    // 0x18045ae77: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4205;

    // 0x18045ae7b: imul rcx, rsi
    rcx = t202;

    // 0x18045ae8d: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6841;

    // 0x18045ae95: add r8, rcx
    r8 = v8557;

    // 0x18045ae9c: imul rsi, rdx
    rsi = t203;

    // 0x18045aeac: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3248;

    // 0x18045aeb3: mov rcx, rdx
    rcx = v8620;

    // 0x18045aedd: mov r11, qword ptr [rbp - 0x90]
    r11 = v2792;

    // 0x18045aee4: mov rsi, r11
    rsi = v8698;

    // 0x18045aee7: shr rsi, 0x1d
    rsi = t204;

    // 0x18045aefd: lea edi, [rcx + rsi]
    rdi = t205;

    // 0x18045af02: mov esi, edi
    rsi = t205;

    // 0x18045af04: sub edi, ecx
    rdi = t205;

    // 0x18045af06: mov ebx, edi
    rbx = t205;

    // 0x18045af08: shl rdi, 0x1d
    rdi = t206;

    // 0x18045af0c: mov ecx, r11d
    rcx = t207;

    // 0x18045af0f: and ecx, 0x1fffffff
    rcx = t208;

    // 0x18045af15: or rcx, rdi
    rcx = t209;

    // 0x18045af24: and esi, r12d
    rsi = t210;

    // 0x18045af27: and ebx, r12d
    rbx = t211;

    // 0x18045af2a: mov rdi, r11
    rdi = v8698;

    // 0x18045af2d: shr rdi, 0x3a
    rdi = t212;

    // 0x18045af3c: adc al, dil
    rax = t213;

    // 0x18045af41: sbb al, r8b
    rax = t213;

    // 0x18045af44: movzx edx, al
    rdx = t214;

    // 0x18045af47: shl rdx, 0x3a
    rdx = t215;

    // 0x18045af4b: shl r11d, 0xe
    r11 = t216;

    // 0x18045af4f: sub r11d, ecx
    r11 = t217;

    // 0x18045af52: mov rax, rcx
    rax = v8792;

    // 0x18045af5f: and rax, rcx
    rax = t218;

    // 0x18045af62: or rax, rdx
    rax = t219;

    // 0x18045af6f: and rcx, rax
    rcx = t220;

    // 0x18045af72: shr rax, 0x27
    rax = t221;

    // 0x18045af76: imul ebx, eax, 0x98c
    rbx = t222;

    // 0x18045af86: mul rdx
    rax = t223;
    rdx = t224;

    // 0x18045af89: mov rsi, rax
    rsi = v8950;

    // 0x18045af8c: mov rdi, rdx
    rdi = v8951;

    // 0x18045af8f: add edi, ebx
    rdi = t225;

    // 0x18045af9b: mov rax, rcx
    rax = v8929;

    // 0x18045af9e: mul rdx
    rax = t226;
    rdx = t227;

    // 0x18045afa1: add r11d, edx
    r11 = t228;

    // 0x18045afa4: add rax, rsi
    rax = t229;

    // 0x18045afa7: adc r11d, edi
    r11 = t230;

    // 0x18045afaa: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5208;

    // 0x18045afb1: mov rdx, qword ptr [rbp - 0x1d0]
    rdx = v5464;

    // 0x18045afbc: mov ecx, eax
    rcx = t231;

    // 0x18045afbe: and ecx, 0xd555665
    rcx = t232;

    // 0x18045afc4: add ecx, ecx
    rcx = t233;

    // 0x18045afcb: lea ebx, [rax + rdx]
    rbx = t234;

    // 0x18045afce: and ebx, r12d
    rbx = t235;

    // 0x18045afd1: neg ecx
    rcx = t236;

    // 0x18045afd3: lea r9d, [rax + rcx]
    r9 = t237;

    // 0x18045afd7: add r9d, 0x1d555665
    r9 = t238;

    // 0x18045afde: and r9d, r12d
    r9 = t239;

    // 0x18045afe1: mov r8, rax
    r8 = v8986;

    // 0x18045afe4: shr r8, 0x1d
    r8 = t240;

    // 0x18045afe8: mov rdi, rax
    rdi = v8986;

    // 0x18045afeb: shr rdi, 0x1c
    rdi = t241;

    // 0x18045afef: and edi, 0x1b2380cb
    rdi = t242;

    // 0x18045aff9: setb cl
    rcx = t243;

    // 0x18045b001: seta sil
    rsi = t244;

    // 0x18045b005: add r8d, ecx
    r8 = t245;

    // 0x18045b00d: add edx, r8d
    rdx = t246;

    // 0x18045b010: mov ebx, edx
    rbx = t246;

    // 0x18045b012: and ebx, r12d
    rbx = t247;

    // 0x18045b015: sub edx, edi
    rdx = t248;

    // 0x18045b017: sub edx, esi
    rdx = t249;

    // 0x18045b019: mov r10d, edx
    r10 = t249;

    // 0x18045b01c: and r10d, r12d
    r10 = t250;

    // 0x18045b01f: shl rdx, 0x1d
    rdx = t251;

    // 0x18045b023: or rdx, r9
    rdx = t252;

    // 0x18045b026: shl r11d, 6
    r11 = t253;

    // 0x18045b02a: mov r12, rax
    r12 = v8986;

    // 0x18045b02d: shr r12, 0x3a
    r12 = t254;

    // 0x18045b031: or r12d, r11d
    r12 = t255;

    // 0x18045b034: shr rax, 0x39
    rax = t256;

    // 0x18045b038: and al, 0x37
    rax = t257;

    // 0x18045b043: setb r9b
    r9 = t258;

    // 0x18045b04e: sete r8b
    r8 = t259;

    // 0x18045b052: and cl, r8b
    rcx = t260;

    // 0x18045b055: or cl, r9b
    rcx = t261;

    // 0x18045b05b: mov r10, qword ptr [rbp - 0x1f0]
    r10 = v2794;

    // 0x18045b062: mov r11, qword ptr [rbp - 0xa0]
    r11 = v6810;

    // 0x18045b06c: mov r8, qword ptr [rbp - 0x98]
    r8 = v7048;

    // 0x18045b077: mov r8, qword ptr [rbp - 0xb8]
    r8 = v7252;

    // 0x18045b086: mov r8, qword ptr [rbp - 0xc0]
    r8 = v7566;

    // 0x18045b094: mov r8, qword ptr [rbp - 0x80]
    r8 = v7822;

    // 0x18045b09f: mov r8, qword ptr [rbp - 0xc8]
    r8 = v7955;

    // 0x18045b0b4: mov r8, qword ptr [rbp - 0x38]
    r8 = v8125;

    // 0x18045b0bf: mov r8, qword ptr [rbp - 0x18]
    r8 = v8308;

    // 0x18045b0d1: mov r8, qword ptr [rbp - 0xd8]
    r8 = v8509;

    // 0x18045b0df: seta bl
    rbx = t262;

    // 0x18045b0e2: add edi, esi
    rdi = t263;

    // 0x18045b0e4: neg edi
    rdi = t264;

    // 0x18045b0ec: sete dil
    rdi = t265;

    // 0x18045b0f0: and sil, dil
    rsi = t266;

    // 0x18045b0f3: or sil, bl
    rsi = t267;

    // 0x18045b0f6: add sil, al
    rsi = t268;

    // 0x18045b0f9: add cl, r12b
    rcx = t269;

    // 0x18045b0fc: sub cl, sil
    rcx = t270;

    // 0x18045b109: and rdx, rax
    rdx = t271;

    // 0x18045b10c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8605;

    // 0x18045b110: add rsi, qword ptr [rbp - 0x40]
    rsi = v8590;

    // 0x18045b114: add cl, 0x1b
    rcx = t272;

    // 0x18045b117: movzx eax, cl
    rax = t273;

    // 0x18045b11a: shl rax, 0x3a
    rax = t274;

    // 0x18045b11e: add rdx, rsi
    rdx = t275;

    // 0x18045b121: add rdx, rax
    rdx = t276;

    // 0x18045b124: imul rdx, qword ptr [rbp - 0x60]
    rdx = v9567;

    // 0x18045b129: mov rax, rsi
    rax = v9532;

    // 0x18045b12c: add rax, qword ptr [rbp - 0xb0]
    rax = v9579;

    // 0x18045b133: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8571;

    // 0x18045b137: add rcx, rdx
    rcx = t277;

    // 0x18045b13a: sub rax, rdx
    rax = t278;

    // 0x18045b145: add rax, rcx
    rax = v9591;

    // 0x18045b159: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4010;

    // 0x18045b163: add rax, qword ptr [rbp - 0x1a0]
    rax = t279;

    // 0x18045b16a: mov r8, qword ptr [rbp - 0x10]
    r8 = v6185;

    // 0x18045b17c: add rcx, rax
    rcx = v9656;

    // 0x18045b1d5: add rax, rcx
    rax = v9730;

    // 0x18045b1d8: imul rax, qword ptr [rbp - 0x78]
    rax = v9732;

    // 0x18045b1f5: sub rcx, rdx
    rcx = v9744;

    // 0x18045b20a: sub rcx, rsi
    rcx = v9766;

    // 0x18045b21e: sub rcx, rdi
    rcx = v9788;

    // 0x18045b233: sub rcx, r8
    rcx = v9810;

    // 0x18045b252: add rax, rdx
    rax = v9854;

    // 0x18045b255: add rax, rsi
    rax = v9862;

    // 0x18045b258: add rax, rdi
    rax = v9870;

    // 0x18045b25b: add rax, r8
    rax = v9878;

    // 0x18045b25e: add rax, r9
    rax = v9886;

    // 0x18045b271: mov r12, r10
    r12 = v9302;

    // 0x18045b27b: pop rbp
    rbp = v2057;

    // 0x18040291e: mov rsp, r12
    rsp = v9920;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9317;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9330;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7417;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9354;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9367;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9380;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8072;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9404;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9417;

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
    rax = v9611;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18040292e: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t280;
    *(uint8_t*)0x7fff001fee4e = t281;
    *(uint8_t*)0x7fff001fee4d = t282;
    *(uint8_t*)0x7fff001fee4c = t283;
    *(uint8_t*)0x7fff001fee4b = t284;
    *(uint8_t*)0x7fff001fee4a = t285;
    *(uint8_t*)0x7fff001fee49 = t286;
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
    *(uint8_t*)0x7fff001fee7f = t287;
    *(uint8_t*)0x7fff001fee7e = t288;
    *(uint8_t*)0x7fff001fee7d = t289;
    *(uint8_t*)0x7fff001fee7c = t290;
    *(uint8_t*)0x7fff001fee7b = t291;
    *(uint8_t*)0x7fff001fee7a = t292;
    *(uint8_t*)0x7fff001fee79 = t293;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t294;
    *(uint8_t*)0x7fff001fee26 = t295;
    *(uint8_t*)0x7fff001fee25 = t296;
    *(uint8_t*)0x7fff001fee24 = t297;
    *(uint8_t*)0x7fff001fee23 = t298;
    *(uint8_t*)0x7fff001fee22 = t299;
    *(uint8_t*)0x7fff001fee21 = t300;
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
    *(uint8_t*)0x7fff001feebf = t301;
    *(uint8_t*)0x7fff001feebe = t302;
    *(uint8_t*)0x7fff001feebd = t303;
    *(uint8_t*)0x7fff001feebc = t304;
    *(uint8_t*)0x7fff001feebb = t305;
    *(uint8_t*)0x7fff001feeba = t306;
    *(uint8_t*)0x7fff001feeb9 = t307;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t308;
    *(uint8_t*)0x7fff001feec6 = t309;
    *(uint8_t*)0x7fff001feec5 = t310;
    *(uint8_t*)0x7fff001feec4 = t311;
    *(uint8_t*)0x7fff001feec3 = t312;
    *(uint8_t*)0x7fff001feec2 = t313;
    *(uint8_t*)0x7fff001feec1 = t314;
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
    *(uint8_t*)0x7fff001feee7 = t315;
    *(uint8_t*)0x7fff001feee6 = t316;
    *(uint8_t*)0x7fff001feee5 = t317;
    *(uint8_t*)0x7fff001feee4 = t318;
    *(uint8_t*)0x7fff001feee3 = t319;
    *(uint8_t*)0x7fff001feee2 = t320;
    *(uint8_t*)0x7fff001feee1 = t321;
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
    *(uint8_t*)0x7fff001feeff = t322;
    *(uint8_t*)0x7fff001feefe = t323;
    *(uint8_t*)0x7fff001feefd = t324;
    *(uint8_t*)0x7fff001feefc = t325;
    *(uint8_t*)0x7fff001feefb = t326;
    *(uint8_t*)0x7fff001feefa = t327;
    *(uint8_t*)0x7fff001feef9 = t328;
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
    *(uint8_t*)0x7fff001fef0f = t329;
    *(uint8_t*)0x7fff001fef0e = t330;
    *(uint8_t*)0x7fff001fef0d = t331;
    *(uint8_t*)0x7fff001fef0c = t332;
    *(uint8_t*)0x7fff001fef0b = t333;
    *(uint8_t*)0x7fff001fef0a = t334;
    *(uint8_t*)0x7fff001fef09 = t335;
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
    *(uint8_t*)0x7fff001fef37 = t336;
    *(uint8_t*)0x7fff001fef36 = t337;
    *(uint8_t*)0x7fff001fef35 = t338;
    *(uint8_t*)0x7fff001fef34 = t339;
    *(uint8_t*)0x7fff001fef33 = t340;
    *(uint8_t*)0x7fff001fef32 = t341;
    *(uint8_t*)0x7fff001fef31 = t342;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t343;
    *(uint8_t*)0x7fff001fef66 = t344;
    *(uint8_t*)0x7fff001fef65 = t345;
    *(uint8_t*)0x7fff001fef64 = t346;
    *(uint8_t*)0x7fff001fef63 = t347;
    *(uint8_t*)0x7fff001fef62 = t348;
    *(uint8_t*)0x7fff001fef61 = t349;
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
    *(uint8_t*)0x7fff001fef7f = t350;
    *(uint8_t*)0x7fff001fef7e = t351;
    *(uint8_t*)0x7fff001fef7d = t352;
    *(uint8_t*)0x7fff001fef7c = t353;
    *(uint8_t*)0x7fff001fef7b = t354;
    *(uint8_t*)0x7fff001fef7a = t355;
    *(uint8_t*)0x7fff001fef79 = t356;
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
    *(uint8_t*)0x7fff001fefbf = t357;
    *(uint8_t*)0x7fff001fefbe = t358;
    *(uint8_t*)0x7fff001fefbd = t359;
    *(uint8_t*)0x7fff001fefbc = t360;
    *(uint8_t*)0x7fff001fefbb = t361;
    *(uint8_t*)0x7fff001fefba = t362;
    *(uint8_t*)0x7fff001fefb9 = t363;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803bf912: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f25e47: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f25e58: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180459b73: push rbp
    *(uint8_t*)0x7fff001fee37 = t357;
    *(uint8_t*)0x7fff001fee36 = t358;
    *(uint8_t*)0x7fff001fee35 = t359;
    *(uint8_t*)0x7fff001fee34 = t360;
    *(uint8_t*)0x7fff001fee33 = t361;
    *(uint8_t*)0x7fff001fee32 = t362;
    *(uint8_t*)0x7fff001fee31 = t363;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180459b98: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe8f8cc16f118503;

    // 0x180459b9b: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x180459bab: cmp r13, rax
    *(bytes<0>*)<sym> = 0xefbd523d266549c0;

    // 0x180459bb1: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2829;

    // 0x180459bc0: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t364;
    *(uint8_t*)0x7fff001fedfe = t365;
    *(uint8_t*)0x7fff001fedfd = t366;
    *(uint8_t*)0x7fff001fedfc = t367;
    *(uint8_t*)0x7fff001fedfb = t368;
    *(uint8_t*)0x7fff001fedfa = t369;
    *(uint8_t*)0x7fff001fedf9 = t370;
    *(uint64_t*)0x7fff001fedf8 = v2842;

    // 0x180459bd0: cmp r13, rax
    *(bytes<0>*)<sym> = 0xefbd523d266549bf;

    // 0x180459bd6: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2872;

    // 0x180459be9: cmp r13, rax
    *(bytes<0>*)<sym> = 0xcf83202e118afbb4;

    // 0x180459bef: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2902;

    // 0x180459c00: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe8f8cc16f118504;

    // 0x180459c5e: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t371;
    *(uint8_t*)0x7fff001feda6 = t372;
    *(uint8_t*)0x7fff001feda5 = t373;
    *(uint8_t*)0x7fff001feda4 = t374;
    *(uint8_t*)0x7fff001feda3 = t375;
    *(uint8_t*)0x7fff001feda2 = t376;
    *(uint8_t*)0x7fff001feda1 = t377;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x180459c6c: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t378;
    *(uint8_t*)0x7fff001fedb6 = t379;
    *(uint8_t*)0x7fff001fedb5 = t380;
    *(uint8_t*)0x7fff001fedb4 = t381;
    *(uint8_t*)0x7fff001fedb3 = t382;
    *(uint8_t*)0x7fff001fedb2 = t383;
    *(uint8_t*)0x7fff001fedb1 = t384;
    *(uint64_t*)0x7fff001fedb0 = v3043;

    // 0x180459c77: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t385;
    *(uint8_t*)0x7fff001fedae = t386;
    *(uint8_t*)0x7fff001fedad = t387;
    *(uint8_t*)0x7fff001fedac = t388;
    *(uint8_t*)0x7fff001fedab = t389;
    *(uint8_t*)0x7fff001fedaa = t390;
    *(uint8_t*)0x7fff001feda9 = t391;
    *(uint64_t*)0x7fff001feda8 = v3063;

    // 0x180459c8b: and ecx, 0x5a5c0d
    *(bytes<0>*)<sym> = t392;

    // 0x180459c9b: cmp rdx, rdi
    *(bytes<0>*)<sym> = t393;

    // 0x180459c9e: adc r8d, 0
    *(bytes<0>*)<sym> = t394;

    // 0x180459ca5: cmp rdx, rax
    *(bytes<0>*)<sym> = t395;

    // 0x180459ca8: sbb r8d, ecx
    *(bytes<0>*)<sym> = t396;

    // 0x180459cab: add r8d, 0xffad2e06
    *(bytes<0>*)<sym> = t397;

    // 0x180459d41: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3293;

    // 0x180459d58: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3248;

    // 0x180459d92: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t398;
    *(uint8_t*)0x7fff001fedc6 = t399;
    *(uint8_t*)0x7fff001fedc5 = t400;
    *(uint8_t*)0x7fff001fedc4 = t401;
    *(uint8_t*)0x7fff001fedc3 = t402;
    *(uint8_t*)0x7fff001fedc2 = t403;
    *(uint8_t*)0x7fff001fedc1 = t404;
    *(uint64_t*)0x7fff001fedc0 = v3388;

    // 0x180459d96: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v3242;

    // 0x180459deb: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1f500b4fa4874569;

    // 0x180459dfe: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3521;

    // 0x180459e05: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = t405;
    *(uint8_t*)0x7fff001fed3e = t406;
    *(uint8_t*)0x7fff001fed3d = t407;
    *(uint8_t*)0x7fff001fed3c = t408;
    *(uint8_t*)0x7fff001fed3b = t409;
    *(uint8_t*)0x7fff001fed3a = t410;
    *(uint8_t*)0x7fff001fed39 = t411;
    *(uint64_t*)0x7fff001fed38 = v3164;

    // 0x180459e10: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3556;

    // 0x180459e3c: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t412;
    *(uint8_t*)0x7fff001fecb6 = t413;
    *(uint8_t*)0x7fff001fecb5 = t414;
    *(uint8_t*)0x7fff001fecb4 = t415;
    *(uint8_t*)0x7fff001fecb3 = t416;
    *(uint8_t*)0x7fff001fecb2 = t417;
    *(uint8_t*)0x7fff001fecb1 = t418;
    *(uint64_t*)0x7fff001fecb0 = v3585;

    // 0x180459e50: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x1e;
    *(uint8_t*)0x7fff001fec4e = 0xf2;
    *(uint8_t*)0x7fff001fec4d = 0xca;
    *(uint8_t*)0x7fff001fec4c = 0xf2;
    *(uint8_t*)0x7fff001fec4b = 0x47;
    *(uint8_t*)0x7fff001fec4a = 0xdc;
    *(uint8_t*)0x7fff001fec49 = 0xce;
    *(uint64_t*)0x7fff001fec48 = v3608;

    // 0x180459e7b: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3626;

    // 0x180459e98: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v3638;

    // 0x180459eb6: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2932;

    // 0x180459eea: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3805;

    // 0x180459f1c: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t419;
    *(uint8_t*)0x7fff001fed7e = t420;
    *(uint8_t*)0x7fff001fed7d = t421;
    *(uint8_t*)0x7fff001fed7c = t422;
    *(uint8_t*)0x7fff001fed7b = t423;
    *(uint8_t*)0x7fff001fed7a = t424;
    *(uint8_t*)0x7fff001fed79 = t425;
    *(uint64_t*)0x7fff001fed78 = v3861;

    // 0x180459f35: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x1;
    *(uint8_t*)0x7fff001fec3b = 0x7f;
    *(uint8_t*)0x7fff001fec3a = 0xff;
    *(uint8_t*)0x7fff001fec39 = 0xb6;
    *(uint64_t*)0x7fff001fec38 = v3886;

    // 0x180459f3f: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0xa8;
    *(uint8_t*)0x7fff001fed8e = 0x8c;
    *(uint8_t*)0x7fff001fed8d = 0x1a;
    *(uint8_t*)0x7fff001fed8c = 0x62;
    *(uint8_t*)0x7fff001fed8b = 0xdc;
    *(uint8_t*)0x7fff001fed8a = 0x67;
    *(uint8_t*)0x7fff001fed89 = 0xa7;
    *(uint64_t*)0x7fff001fed88 = v2796;

    // 0x180459f64: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = t426;
    *(uint8_t*)0x7fff001fec6e = t427;
    *(uint8_t*)0x7fff001fec6d = t428;
    *(uint8_t*)0x7fff001fec6c = t429;
    *(uint8_t*)0x7fff001fec6b = t430;
    *(uint8_t*)0x7fff001fec6a = t431;
    *(uint8_t*)0x7fff001fec69 = t432;
    *(uint64_t*)0x7fff001fec68 = v3937;

    // 0x180459f75: mov r13d, r10d
    *(bytes<0>*)<sym> = t433;

    // 0x180459f78: and r13d, 0x409f96
    *(bytes<0>*)<sym> = t434;

    // 0x180459f84: cmp rcx, r14
    *(bytes<0>*)<sym> = t435;

    // 0x180459f8a: mov qword ptr [rbp - 0x1f0], rbx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x7f;
    *(uint8_t*)0x7fff001fec44 = 0xff;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x1f;
    *(uint8_t*)0x7fff001fec41 = 0xee;
    *(uint64_t*)0x7fff001fec40 = v2794;

    // 0x180459f94: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x99;
    *(uint8_t*)0x7fff001fed0e = 0x11;
    *(uint8_t*)0x7fff001fed0d = 0x53;
    *(uint8_t*)0x7fff001fed0c = 0xc8;
    *(uint8_t*)0x7fff001fed0b = 0xc8;
    *(uint8_t*)0x7fff001fed0a = 0x66;
    *(uint8_t*)0x7fff001fed09 = 0x96;
    *(uint64_t*)0x7fff001fed08 = v4010;

    // 0x180459f9f: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = t436;
    *(uint8_t*)0x7fff001fecae = t437;
    *(uint8_t*)0x7fff001fecad = t438;
    *(uint8_t*)0x7fff001fecac = t439;
    *(uint8_t*)0x7fff001fecab = t440;
    *(uint8_t*)0x7fff001fecaa = t441;
    *(uint8_t*)0x7fff001feca9 = t442;
    *(uint64_t*)0x7fff001feca8 = v4023;

    // 0x180459fad: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t443;
    *(uint8_t*)0x7fff001fed76 = t444;
    *(uint8_t*)0x7fff001fed75 = t445;
    *(uint8_t*)0x7fff001fed74 = t446;
    *(uint8_t*)0x7fff001fed73 = t447;
    *(uint8_t*)0x7fff001fed72 = t448;
    *(uint8_t*)0x7fff001fed71 = t449;
    *(uint64_t*)0x7fff001fed70 = v4036;

    // 0x180459fbb: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = t450;
    *(uint8_t*)0x7fff001feca6 = t451;
    *(uint8_t*)0x7fff001feca5 = t452;
    *(uint8_t*)0x7fff001feca4 = t453;
    *(uint8_t*)0x7fff001feca3 = t454;
    *(uint8_t*)0x7fff001feca2 = t455;
    *(uint8_t*)0x7fff001feca1 = t456;
    *(uint64_t*)0x7fff001feca0 = v4049;

    // 0x180459fc9: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = t457;
    *(uint8_t*)0x7fff001fec8e = t458;
    *(uint8_t*)0x7fff001fec8d = t459;
    *(uint8_t*)0x7fff001fec8c = t460;
    *(uint8_t*)0x7fff001fec8b = t461;
    *(uint8_t*)0x7fff001fec8a = t462;
    *(uint8_t*)0x7fff001fec89 = t463;
    *(uint64_t*)0x7fff001fec88 = v4062;

    // 0x180459fd7: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t464;
    *(uint8_t*)0x7fff001fed6e = t465;
    *(uint8_t*)0x7fff001fed6d = t466;
    *(uint8_t*)0x7fff001fed6c = t467;
    *(uint8_t*)0x7fff001fed6b = t468;
    *(uint8_t*)0x7fff001fed6a = t469;
    *(uint8_t*)0x7fff001fed69 = t470;
    *(uint64_t*)0x7fff001fed68 = v4075;

    // 0x180459fe5: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x60;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x4;
    *(uint64_t*)0x7fff001fec58 = v4088;

    // 0x180459ff3: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t471;
    *(uint8_t*)0x7fff001fed46 = t472;
    *(uint8_t*)0x7fff001fed45 = t473;
    *(uint8_t*)0x7fff001fed44 = t474;
    *(uint8_t*)0x7fff001fed43 = t475;
    *(uint8_t*)0x7fff001fed42 = t476;
    *(uint8_t*)0x7fff001fed41 = t477;
    *(uint64_t*)0x7fff001fed40 = v4101;

    // 0x18045a001: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v4114;

    // 0x18045a00f: mov qword ptr [rbp - 0x1e0], r10
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v4127;

    // 0x18045a020: mov qword ptr [rbx + rsi], rdi
    *(uint64_t*)0x7fff001fec10 = v4088;

    // 0x18045a024: or eax, r13d
    *(bytes<0>*)<sym> = t478;

    // 0x18045a027: cmp r14, r9
    *(bytes<0>*)<sym> = t479;

    // 0x18045a02e: adc esi, 0
    *(bytes<0>*)<sym> = t480;

    // 0x18045a031: sub esi, eax
    *(bytes<0>*)<sym> = t481;

    // 0x18045a033: add esi, 0xffa04fcb
    *(bytes<0>*)<sym> = t482;

    // 0x18045a040: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t483;
    *(uint8_t*)0x7fff001fedf6 = t484;
    *(uint8_t*)0x7fff001fedf5 = t485;
    *(uint8_t*)0x7fff001fedf4 = t486;
    *(uint8_t*)0x7fff001fedf3 = t487;
    *(uint8_t*)0x7fff001fedf2 = t488;
    *(uint8_t*)0x7fff001fedf1 = t489;
    *(uint64_t*)0x7fff001fedf0 = v4205;

    // 0x18045a044: imul eax, dword ptr [rbp - 0x38], 0xcbf6d93
    *(bytes<0>*)<sym> = t490;

    // 0x18045a04b: movzx r10d, al
    *(bytes<0>*)<sym> = t491;
    *(bytes<0>*)<sym> = t492;

    // 0x18045a0cf: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x72;
    *(uint8_t*)0x7fff001fec7e = 0xe9;
    *(uint8_t*)0x7fff001fec7d = 0x2e;
    *(uint8_t*)0x7fff001fec7c = 0x10;
    *(uint8_t*)0x7fff001fec7b = 0x76;
    *(uint8_t*)0x7fff001fec7a = 0xf7;
    *(uint8_t*)0x7fff001fec79 = 0x16;
    *(uint64_t*)0x7fff001fec78 = v4336;

    // 0x18045a0e6: cmp rbx, rax
    *(bytes<0>*)<sym> = t493;

    // 0x18045a0ed: mov dword ptr [rbp - 0xe0], r9d
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = t494;
    *(uint32_t*)0x7fff001fed50 = t495;

    // 0x18045a0fe: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t496;
    *(uint8_t*)0x7fff001fedce = t497;
    *(uint8_t*)0x7fff001fedcd = t498;
    *(uint8_t*)0x7fff001fedcc = t499;
    *(uint8_t*)0x7fff001fedcb = t500;
    *(uint8_t*)0x7fff001fedca = t501;
    *(uint8_t*)0x7fff001fedc9 = t502;
    *(uint64_t*)0x7fff001fedc8 = v4230;

    // 0x18045a127: mov dword ptr [rcx + r15], r8d
    *(uint32_t*)0x7fff001fec10 = 0x92d9bd60;

    // 0x18045a138: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t503;
    *(uint8_t*)0x7fff001fedd6 = t504;
    *(uint8_t*)0x7fff001fedd5 = t505;
    *(uint8_t*)0x7fff001fedd4 = t506;
    *(uint8_t*)0x7fff001fedd3 = t507;
    *(uint8_t*)0x7fff001fedd2 = t508;
    *(uint8_t*)0x7fff001fedd1 = t509;
    *(uint64_t*)0x7fff001fedd0 = v4319;

    // 0x18045a148: cmp r14, rdx
    *(bytes<0>*)<sym> = t510;

    // 0x18045a14e: mov r14d, ecx
    *(bytes<0>*)<sym> = t511;

    // 0x18045a151: mov dword ptr [rbp - 0xe4], ecx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = t512;
    *(uint32_t*)0x7fff001fed4c = t511;

    // 0x18045a18a: mov qword ptr [rcx + r11], r15
    *(uint8_t*)0x7fff001fec17 = t513;
    *(uint8_t*)0x7fff001fec16 = t514;
    *(uint8_t*)0x7fff001fec15 = t515;
    *(uint8_t*)0x7fff001fec14 = t516;
    *(uint8_t*)0x7fff001fec13 = t517;
    *(uint8_t*)0x7fff001fec12 = t518;
    *(uint8_t*)0x7fff001fec11 = t519;
    *(uint64_t*)0x7fff001fec10 = v4569;

    // 0x18045a195: and r14d, r9d
    *(bytes<0>*)<sym> = t520;

    // 0x18045a198: mov dword ptr [rbp - 0x58], r14d
    *(uint8_t*)0x7fff001feddb = t521;
    *(uint8_t*)0x7fff001fedda = t522;
    *(uint8_t*)0x7fff001fedd9 = t523;
    *(uint32_t*)0x7fff001fedd8 = v4593;

    // 0x18045a1a9: cmp rbx, rax
    *(bytes<0>*)<sym> = t524;

    // 0x18045a1b4: mov dword ptr [rbp - 0x4c], eax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = t525;
    *(uint32_t*)0x7fff001fede4 = t526;

    // 0x18045a1ba: and ecx, eax
    *(bytes<0>*)<sym> = t527;

    // 0x18045a1f0: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t528;
    *(uint8_t*)0x7fff001fed96 = t529;
    *(uint8_t*)0x7fff001fed95 = t530;
    *(uint8_t*)0x7fff001fed94 = t531;
    *(uint8_t*)0x7fff001fed93 = t532;
    *(uint8_t*)0x7fff001fed92 = t533;
    *(uint8_t*)0x7fff001fed91 = t534;
    *(uint64_t*)0x7fff001fed90 = v4703;

    // 0x18045a20b: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x9e;
    *(uint8_t*)0x7fff001fec76 = 0x5c;
    *(uint8_t*)0x7fff001fec75 = 0xd;
    *(uint8_t*)0x7fff001fec74 = 0x98;
    *(uint8_t*)0x7fff001fec73 = 0x58;
    *(uint8_t*)0x7fff001fec72 = 0x9d;
    *(uint8_t*)0x7fff001fec71 = 0xe9;
    *(uint64_t*)0x7fff001fec70 = v4726;

    // 0x18045a221: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0xa1;
    *(uint8_t*)0x7fff001fed26 = 0x47;
    *(uint8_t*)0x7fff001fed25 = 0xd5;
    *(uint8_t*)0x7fff001fed24 = 0x93;
    *(uint8_t*)0x7fff001fed23 = 0x81;
    *(uint8_t*)0x7fff001fed22 = 0x69;
    *(uint8_t*)0x7fff001fed21 = 0x93;
    *(uint64_t*)0x7fff001fed20 = v4753;

    // 0x18045a22c: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0xff;
    *(uint8_t*)0x7fff001fed2e = 0xff;
    *(uint8_t*)0x7fff001fed2d = 0xff;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0xff;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint64_t*)0x7fff001fed28 = v4772;

    // 0x18045a2cd: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x6;
    *(uint8_t*)0x7fff001fecde = 0x71;
    *(uint8_t*)0x7fff001fecdd = 0x95;
    *(uint8_t*)0x7fff001fecdc = 0x8e;
    *(uint8_t*)0x7fff001fecdb = 0x9e;
    *(uint8_t*)0x7fff001fecda = 0x37;
    *(uint8_t*)0x7fff001fecd9 = 0xc2;
    *(uint64_t*)0x7fff001fecd8 = v4954;

    // 0x18045a2ee: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x63;
    *(uint8_t*)0x7fff001fecbe = 0x48;
    *(uint8_t*)0x7fff001fecbd = 0x12;
    *(uint8_t*)0x7fff001fecbc = 0x64;
    *(uint8_t*)0x7fff001fecbb = 0x71;
    *(uint8_t*)0x7fff001fecba = 0xa6;
    *(uint8_t*)0x7fff001fecb9 = 0xb7;
    *(uint64_t*)0x7fff001fecb8 = v4984;

    // 0x18045a31a: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = t535;
    *(uint8_t*)0x7fff001fecce = t536;
    *(uint8_t*)0x7fff001feccd = t537;
    *(uint8_t*)0x7fff001feccc = t538;
    *(uint8_t*)0x7fff001feccb = t539;
    *(uint8_t*)0x7fff001fecca = t540;
    *(uint8_t*)0x7fff001fecc9 = t541;
    *(uint64_t*)0x7fff001fecc8 = v5049;

    // 0x18045a356: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = t542;
    *(uint8_t*)0x7fff001fec86 = t543;
    *(uint8_t*)0x7fff001fec85 = t544;
    *(uint8_t*)0x7fff001fec84 = t545;
    *(uint8_t*)0x7fff001fec83 = t546;
    *(uint8_t*)0x7fff001fec82 = t547;
    *(uint8_t*)0x7fff001fec81 = t548;
    *(uint64_t*)0x7fff001fec80 = v5129;

    // 0x18045a377: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0xde;
    *(uint8_t*)0x7fff001fecc6 = 0xb7;
    *(uint8_t*)0x7fff001fecc5 = 0xea;
    *(uint8_t*)0x7fff001fecc4 = 0x6c;
    *(uint8_t*)0x7fff001fecc3 = 0x83;
    *(uint8_t*)0x7fff001fecc2 = 0x98;
    *(uint8_t*)0x7fff001fecc1 = 0x6c;
    *(uint64_t*)0x7fff001fecc0 = v5159;

    // 0x18045a392: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t549;
    *(uint8_t*)0x7fff001fed66 = t550;
    *(uint8_t*)0x7fff001fed65 = t551;
    *(uint8_t*)0x7fff001fed64 = t552;
    *(uint8_t*)0x7fff001fed63 = t553;
    *(uint8_t*)0x7fff001fed62 = t554;
    *(uint8_t*)0x7fff001fed61 = t555;
    *(uint64_t*)0x7fff001fed60 = v5208;

    // 0x18045a3db: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x21;
    *(uint8_t*)0x7fff001fecd6 = 0x48;
    *(uint8_t*)0x7fff001fecd5 = 0x95;
    *(uint8_t*)0x7fff001fecd4 = 0x92;
    *(uint8_t*)0x7fff001fecd3 = 0x7c;
    *(uint8_t*)0x7fff001fecd2 = 0x87;
    *(uint8_t*)0x7fff001fecd1 = 0x83;
    *(uint64_t*)0x7fff001fecd0 = v5277;

    // 0x18045a47c: mov qword ptr [rbp - 0x1d0], r13
    *(uint8_t*)0x7fff001fec67 = t556;
    *(uint8_t*)0x7fff001fec66 = t557;
    *(uint8_t*)0x7fff001fec65 = t558;
    *(uint8_t*)0x7fff001fec64 = t559;
    *(uint8_t*)0x7fff001fec63 = t560;
    *(uint8_t*)0x7fff001fec62 = t561;
    *(uint8_t*)0x7fff001fec61 = t562;
    *(uint64_t*)0x7fff001fec60 = v5464;

    // 0x18045a491: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x3e;

    // 0x18045a49e: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5506;

    // 0x18045a4b6: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x1f;
    *(uint8_t*)0x7fff001fece6 = 0xf6;
    *(uint8_t*)0x7fff001fece5 = 0xd7;
    *(uint8_t*)0x7fff001fece4 = 0xfe;
    *(uint8_t*)0x7fff001fece3 = 0x3c;
    *(uint8_t*)0x7fff001fece2 = 0x3a;
    *(uint8_t*)0x7fff001fece1 = 0xe9;
    *(uint64_t*)0x7fff001fece0 = v5538;

    // 0x18045a504: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x15;
    *(uint8_t*)0x7fff001fecee = 0xbd;
    *(uint8_t*)0x7fff001feced = 0x33;
    *(uint8_t*)0x7fff001fecec = 0x5a;
    *(uint8_t*)0x7fff001feceb = 0x7f;
    *(uint8_t*)0x7fff001fecea = 0xb7;
    *(uint8_t*)0x7fff001fece9 = 0x57;
    *(uint64_t*)0x7fff001fece8 = v5634;

    // 0x18045a53d: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5698;

    // 0x18045a5e9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5903;

    // 0x18045a5fe: cmp rbx, rcx
    *(bytes<0>*)<sym> = t563;

    // 0x18045a605: mov byte ptr [rbp - 4], r13b
    *(uint8_t*)0x7fff001fee2c = t564;
    *(uint8_t*)0x7fff001fee2c = t564;

    // 0x18045a643: mov qword ptr [rcx + r8], r14
    *(uint8_t*)0x7fff001fec17 = t565;
    *(uint8_t*)0x7fff001fec16 = t566;
    *(uint8_t*)0x7fff001fec15 = t567;
    *(uint8_t*)0x7fff001fec14 = t568;
    *(uint8_t*)0x7fff001fec13 = t569;
    *(uint8_t*)0x7fff001fec12 = t570;
    *(uint8_t*)0x7fff001fec11 = t571;
    *(uint64_t*)0x7fff001fec10 = v5987;

    // 0x18045a65b: cmp rbx, rcx
    *(bytes<0>*)<sym> = t572;

    // 0x18045a662: mov byte ptr [rbp - 5], r14b
    *(uint8_t*)0x7fff001fee2b = t573;
    *(uint8_t*)0x7fff001fee2b = t573;

    // 0x18045a692: mov eax, r14d
    *(bytes<0>*)<sym> = t574;

    // 0x18045a6a2: cmp rbx, rcx
    *(bytes<0>*)<sym> = t575;

    // 0x18045a6a8: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = t576;
    *(uint8_t*)0x7fff001fee2d = t576;

    // 0x18045a6dc: movzx eax, al
    *(bytes<0>*)<sym> = t577;
    *(bytes<0>*)<sym> = t578;

    // 0x18045a6e4: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6185;

    // 0x18045a6f3: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = t579;
    *(uint8_t*)0x7fff001fec96 = t580;
    *(uint8_t*)0x7fff001fec95 = t581;
    *(uint8_t*)0x7fff001fec94 = t582;
    *(uint8_t*)0x7fff001fec93 = t583;
    *(uint8_t*)0x7fff001fec92 = t584;
    *(uint8_t*)0x7fff001fec91 = t585;
    *(uint64_t*)0x7fff001fec90 = v6216;

    // 0x18045a6fd: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v5901;

    // 0x18045a797: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6412;

    // 0x18045a7af: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6abfb75012d118a2;

    // 0x18045a7b9: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6453;

    // 0x18045a7f9: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x36c60bceb8e99b8a;

    // 0x18045a813: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18045a871: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe071481a5c7055c;

    // 0x18045a878: mov dword ptr [rbp - 0xdc], esi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x18045a8ef: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0xa3;
    *(uint8_t*)0x7fff001fed96 = 0x7f;
    *(uint8_t*)0x7fff001fed95 = 0xb6;
    *(uint8_t*)0x7fff001fed94 = 0x54;
    *(uint8_t*)0x7fff001fed93 = 0xa7;
    *(uint8_t*)0x7fff001fed92 = 0x2a;
    *(uint8_t*)0x7fff001fed91 = 0xd2;
    *(uint64_t*)0x7fff001fed90 = v6810;

    // 0x18045a929: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v6841;

    // 0x18045a9a7: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7006;

    // 0x18045a9b2: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7026;

    // 0x18045a9c0: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t586;
    *(uint8_t*)0x7fff001fed9e = t587;
    *(uint8_t*)0x7fff001fed9d = t588;
    *(uint8_t*)0x7fff001fed9c = t589;
    *(uint8_t*)0x7fff001fed9b = t590;
    *(uint8_t*)0x7fff001fed9a = t591;
    *(uint8_t*)0x7fff001fed99 = t592;
    *(uint64_t*)0x7fff001fed98 = v7048;

    // 0x18045aa26: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6950;

    // 0x18045aa6a: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t593;
    *(uint8_t*)0x7fff001fed7e = t594;
    *(uint8_t*)0x7fff001fed7d = t595;
    *(uint8_t*)0x7fff001fed7c = t596;
    *(uint8_t*)0x7fff001fed7b = t597;
    *(uint8_t*)0x7fff001fed7a = t598;
    *(uint8_t*)0x7fff001fed79 = t599;
    *(uint64_t*)0x7fff001fed78 = v7252;

    // 0x18045aadf: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7435;

    // 0x18045ab3b: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t600;
    *(uint8_t*)0x7fff001fed76 = t601;
    *(uint8_t*)0x7fff001fed75 = t602;
    *(uint8_t*)0x7fff001fed74 = t603;
    *(uint8_t*)0x7fff001fed73 = t604;
    *(uint8_t*)0x7fff001fed72 = t605;
    *(uint8_t*)0x7fff001fed71 = t606;
    *(uint64_t*)0x7fff001fed70 = v7566;

    // 0x18045ab79: and eax, 0xdd2db5
    *(bytes<0>*)<sym> = t607;

    // 0x18045ab7e: cmp r10, qword ptr [rbp - 0x1c8]
    *(bytes<0>*)<sym> = t608;

    // 0x18045ab89: adc r13d, 0
    *(bytes<0>*)<sym> = t609;

    // 0x18045ab90: cmp r10, rsi
    *(bytes<0>*)<sym> = t610;

    // 0x18045ab93: sbb r13d, eax
    *(bytes<0>*)<sym> = t611;

    // 0x18045abae: mov qword ptr [rax + r8], r10
    *(uint8_t*)0x7fff001fec17 = t612;
    *(uint8_t*)0x7fff001fec16 = t613;
    *(uint8_t*)0x7fff001fec15 = t614;
    *(uint8_t*)0x7fff001fec14 = t615;
    *(uint8_t*)0x7fff001fec13 = t616;
    *(uint8_t*)0x7fff001fec12 = t617;
    *(uint8_t*)0x7fff001fec11 = t618;
    *(uint64_t*)0x7fff001fec10 = v7686;

    // 0x18045abb2: add r13d, 0xffee96da
    *(bytes<0>*)<sym> = t619;

    // 0x18045ac0e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7791;

    // 0x18045ac23: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t620;
    *(uint8_t*)0x7fff001fedb6 = t621;
    *(uint8_t*)0x7fff001fedb5 = t622;
    *(uint8_t*)0x7fff001fedb4 = t623;
    *(uint8_t*)0x7fff001fedb3 = t624;
    *(uint8_t*)0x7fff001fedb2 = t625;
    *(uint8_t*)0x7fff001fedb1 = t626;
    *(uint64_t*)0x7fff001fedb0 = v7822;

    // 0x18045ac7a: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6799;

    // 0x18045ac88: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t627;
    *(uint8_t*)0x7fff001fed6e = t628;
    *(uint8_t*)0x7fff001fed6d = t629;
    *(uint8_t*)0x7fff001fed6c = t630;
    *(uint8_t*)0x7fff001fed6b = t631;
    *(uint8_t*)0x7fff001fed6a = t632;
    *(uint8_t*)0x7fff001fed69 = t633;
    *(uint64_t*)0x7fff001fed68 = v7955;

    // 0x18045ad04: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x60;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x4;
    *(uint64_t*)0x7fff001fedf8 = v8125;

    // 0x18045ada4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t634;
    *(uint8_t*)0x7fff001fee1e = t635;
    *(uint8_t*)0x7fff001fee1d = t636;
    *(uint8_t*)0x7fff001fee1c = t637;
    *(uint8_t*)0x7fff001fee1b = t638;
    *(uint8_t*)0x7fff001fee1a = t639;
    *(uint8_t*)0x7fff001fee19 = t640;
    *(uint64_t*)0x7fff001fee18 = v8308;

    // 0x18045ae0a: mov edx, dword ptr [rbp - 0x4c]
    *(bytes<0>*)<sym> = t526;

    // 0x18045ae13: mov ecx, dword ptr [rbp - 0xe4]
    *(bytes<0>*)<sym> = t511;

    // 0x18045ae2e: movzx ecx, dl
    *(bytes<0>*)<sym> = t641;
    *(bytes<0>*)<sym> = t642;

    // 0x18045ae4d: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8509;

    // 0x18045ae98: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t643;
    *(uint8_t*)0x7fff001fee06 = t644;
    *(uint8_t*)0x7fff001fee05 = t645;
    *(uint8_t*)0x7fff001fee04 = t646;
    *(uint8_t*)0x7fff001fee03 = t647;
    *(uint8_t*)0x7fff001fee02 = t648;
    *(uint8_t*)0x7fff001fee01 = t649;
    *(uint64_t*)0x7fff001fee00 = v8571;

    // 0x18045aea0: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t650;
    *(uint8_t*)0x7fff001fedf6 = t651;
    *(uint8_t*)0x7fff001fedf5 = t652;
    *(uint8_t*)0x7fff001fedf4 = t653;
    *(uint8_t*)0x7fff001fedf3 = t654;
    *(uint8_t*)0x7fff001fedf2 = t655;
    *(uint8_t*)0x7fff001fedf1 = t656;
    *(uint64_t*)0x7fff001fedf0 = v8590;

    // 0x18045aea8: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8605;

    // 0x18045aeef: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18045aefd: lea edi, [rcx + rsi]
    *(bytes<0>*)<sym> = t657;

    // 0x18045af0c: mov ecx, r11d
    *(bytes<0>*)<sym> = t658;

    // 0x18045af0f: and ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t659;

    // 0x18045af24: and esi, r12d
    *(bytes<0>*)<sym> = t660;

    // 0x18045af27: and ebx, r12d
    *(bytes<0>*)<sym> = t660;

    // 0x18045af3a: cmp esi, edx
    *(bytes<0>*)<sym> = v8808;

    // 0x18045af3f: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18045af44: movzx edx, al
    *(bytes<0>*)<sym> = t661;
    *(bytes<0>*)<sym> = t662;

    // 0x18045af4b: shl r11d, 0xe
    *(bytes<0>*)<sym> = t663;

    // 0x18045af4f: sub r11d, ecx
    *(bytes<0>*)<sym> = t664;

    // 0x18045af76: imul ebx, eax, 0x98c
    *(bytes<0>*)<sym> = t665;

    // 0x18045af8f: add edi, ebx
    *(bytes<0>*)<sym> = t666;

    // 0x18045afa1: add r11d, edx
    *(bytes<0>*)<sym> = t667;

    // 0x18045afa7: adc r11d, edi
    *(bytes<0>*)<sym> = t668;

    // 0x18045afb8: movups xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x7fff001fec1f = 0xff;
    *(uint8_t*)0x7fff001fec1e = 0xff;
    *(uint8_t*)0x7fff001fec1d = 0xff;
    *(uint8_t*)0x7fff001fec1c = 0xff;
    *(uint8_t*)0x7fff001fec1b = 0xff;
    *(uint8_t*)0x7fff001fec1a = 0xff;
    *(uint8_t*)0x7fff001fec19 = 0xff;
    *(uint8_t*)0x7fff001fec18 = 0xff;
    *(uint8_t*)0x7fff001fec17 = 0xa1;
    *(uint8_t*)0x7fff001fec16 = 0x47;
    *(uint8_t*)0x7fff001fec15 = 0xd5;
    *(uint8_t*)0x7fff001fec14 = 0x93;
    *(uint8_t*)0x7fff001fec13 = 0x81;
    *(uint8_t*)0x7fff001fec12 = 0x69;
    *(uint8_t*)0x7fff001fec11 = 0x93;
    *(uint128_t*)0x7fff001fec10 = 0xffffffffffffffffa147d59381699326;

    // 0x18045afbc: mov ecx, eax
    *(bytes<0>*)<sym> = t669;

    // 0x18045afbe: and ecx, 0xd555665
    *(bytes<0>*)<sym> = t670;

    // 0x18045afc4: add ecx, ecx
    *(bytes<0>*)<sym> = t671;

    // 0x18045afcb: lea ebx, [rax + rdx]
    *(bytes<0>*)<sym> = t672;

    // 0x18045afce: and ebx, r12d
    *(bytes<0>*)<sym> = t673;

    // 0x18045afd1: neg ecx
    *(bytes<0>*)<sym> = t674;

    // 0x18045afd3: lea r9d, [rax + rcx]
    *(bytes<0>*)<sym> = t675;

    // 0x18045afd7: add r9d, 0x1d555665
    *(bytes<0>*)<sym> = t676;

    // 0x18045afde: and r9d, r12d
    *(bytes<0>*)<sym> = t677;

    // 0x18045afef: and edi, 0x1b2380cb
    *(bytes<0>*)<sym> = t678;

    // 0x18045aff7: cmp ebx, edx
    *(bytes<0>*)<sym> = t679;

    // 0x18045affe: cmp r9d, ebx
    *(bytes<0>*)<sym> = t680;

    // 0x18045b005: add r8d, ecx
    *(bytes<0>*)<sym> = t681;

    // 0x18045b00d: add edx, r8d
    *(bytes<0>*)<sym> = t682;

    // 0x18045b012: and ebx, r12d
    *(bytes<0>*)<sym> = t683;

    // 0x18045b015: sub edx, edi
    *(bytes<0>*)<sym> = t684;

    // 0x18045b017: sub edx, esi
    *(bytes<0>*)<sym> = t685;

    // 0x18045b01c: and r10d, r12d
    *(bytes<0>*)<sym> = t686;

    // 0x18045b026: shl r11d, 6
    *(bytes<0>*)<sym> = t687;

    // 0x18045b031: or r12d, r11d
    *(bytes<0>*)<sym> = t688;

    // 0x18045b040: cmp ebx, r9d
    *(bytes<0>*)<sym> = t689;

    // 0x18045b047: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = t690;

    // 0x18045b058: cmp r10d, ebx
    *(bytes<0>*)<sym> = t691;

    // 0x18045b069: mov qword ptr [r10], r11
    *(uint8_t*)0x7fff001fee47 = 0xa3;
    *(uint8_t*)0x7fff001fee46 = 0x7f;
    *(uint8_t*)0x7fff001fee45 = 0xb6;
    *(uint8_t*)0x7fff001fee44 = 0x54;
    *(uint8_t*)0x7fff001fee43 = 0xa7;
    *(uint8_t*)0x7fff001fee42 = 0x2a;
    *(uint8_t*)0x7fff001fee41 = 0xd2;
    *(uint64_t*)0x7fff001fee40 = v9304;

    // 0x18045b073: mov qword ptr [r10 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t692;
    *(uint8_t*)0x7fff001fee4e = t693;
    *(uint8_t*)0x7fff001fee4d = t694;
    *(uint8_t*)0x7fff001fee4c = t695;
    *(uint8_t*)0x7fff001fee4b = t696;
    *(uint8_t*)0x7fff001fee4a = t697;
    *(uint8_t*)0x7fff001fee49 = t698;
    *(uint64_t*)0x7fff001fee48 = v9317;

    // 0x18045b07e: mov qword ptr [r10 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t699;
    *(uint8_t*)0x7fff001fee7e = t700;
    *(uint8_t*)0x7fff001fee7d = t701;
    *(uint8_t*)0x7fff001fee7c = t702;
    *(uint8_t*)0x7fff001fee7b = t703;
    *(uint8_t*)0x7fff001fee7a = t704;
    *(uint8_t*)0x7fff001fee79 = t705;
    *(uint64_t*)0x7fff001fee78 = v9330;

    // 0x18045b082: mov qword ptr [r10 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t706;
    *(uint8_t*)0x7fff001feebe = t707;
    *(uint8_t*)0x7fff001feebd = t708;
    *(uint8_t*)0x7fff001feebc = t709;
    *(uint8_t*)0x7fff001feebb = t710;
    *(uint8_t*)0x7fff001feeba = t711;
    *(uint8_t*)0x7fff001feeb9 = t712;
    *(uint64_t*)0x7fff001feeb8 = v7417;

    // 0x18045b08d: mov qword ptr [r10 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t713;
    *(uint8_t*)0x7fff001feec6 = t714;
    *(uint8_t*)0x7fff001feec5 = t715;
    *(uint8_t*)0x7fff001feec4 = t716;
    *(uint8_t*)0x7fff001feec3 = t717;
    *(uint8_t*)0x7fff001feec2 = t718;
    *(uint8_t*)0x7fff001feec1 = t719;
    *(uint64_t*)0x7fff001feec0 = v9354;

    // 0x18045b098: mov qword ptr [r10 + 0xa0], r8
    *(uint8_t*)0x7fff001feee7 = t720;
    *(uint8_t*)0x7fff001feee6 = t721;
    *(uint8_t*)0x7fff001feee5 = t722;
    *(uint8_t*)0x7fff001feee4 = t723;
    *(uint8_t*)0x7fff001feee3 = t724;
    *(uint8_t*)0x7fff001feee2 = t725;
    *(uint8_t*)0x7fff001feee1 = t726;
    *(uint64_t*)0x7fff001feee0 = v9367;

    // 0x18045b0a6: mov qword ptr [r10 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t727;
    *(uint8_t*)0x7fff001fef0e = t728;
    *(uint8_t*)0x7fff001fef0d = t729;
    *(uint8_t*)0x7fff001fef0c = t730;
    *(uint8_t*)0x7fff001fef0b = t731;
    *(uint8_t*)0x7fff001fef0a = t732;
    *(uint8_t*)0x7fff001fef09 = t733;
    *(uint64_t*)0x7fff001fef08 = v9380;

    // 0x18045b0ad: mov qword ptr [r10 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t734;
    *(uint8_t*)0x7fff001fef36 = t735;
    *(uint8_t*)0x7fff001fef35 = t736;
    *(uint8_t*)0x7fff001fef34 = t737;
    *(uint8_t*)0x7fff001fef33 = t738;
    *(uint8_t*)0x7fff001fef32 = t739;
    *(uint8_t*)0x7fff001fef31 = t740;
    *(uint64_t*)0x7fff001fef30 = v8072;

    // 0x18045b0b8: mov qword ptr [r10 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v9404;

    // 0x18045b0c3: mov qword ptr [r10 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t741;
    *(uint8_t*)0x7fff001fef66 = t742;
    *(uint8_t*)0x7fff001fef65 = t743;
    *(uint8_t*)0x7fff001fef64 = t744;
    *(uint8_t*)0x7fff001fef63 = t745;
    *(uint8_t*)0x7fff001fef62 = t746;
    *(uint8_t*)0x7fff001fef61 = t747;
    *(uint64_t*)0x7fff001fef60 = v9417;

    // 0x18045b0ca: mov qword ptr [r10 + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8501;

    // 0x18045b0d8: mov qword ptr [r10 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v9441;

    // 0x18045b0e2: add edi, esi
    *(bytes<0>*)<sym> = t748;

    // 0x18045b0e4: neg edi
    *(bytes<0>*)<sym> = t749;

    // 0x18045b0e6: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = t750;

    // 0x18045b117: movzx eax, cl
    *(bytes<0>*)<sym> = t751;
    *(bytes<0>*)<sym> = t752;

    // 0x18045b148: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t753;
    *(uint8_t*)0x7fff001fefb6 = t754;
    *(uint8_t*)0x7fff001fefb5 = t755;
    *(uint8_t*)0x7fff001fefb4 = t756;
    *(uint8_t*)0x7fff001fefb3 = t757;
    *(uint8_t*)0x7fff001fefb2 = t758;
    *(uint8_t*)0x7fff001fefb1 = t759;
    *(uint64_t*)0x7fff001fefb0 = v9611;

    // 0x18045b17f: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xb2;
    *(uint8_t*)0x7fff001fefde = 0x11;
    *(uint8_t*)0x7fff001fefdd = 0xf1;
    *(uint8_t*)0x7fff001fefdc = 0x10;
    *(uint8_t*)0x7fff001fefdb = 0xdb;
    *(uint8_t*)0x7fff001fefda = 0xd;
    *(uint8_t*)0x7fff001fefd9 = 0x23;
    *(uint64_t*)0x7fff001fefd8 = v9658;

    // 0x18045b190: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x58;
    *(uint8_t*)0x7fff001fefe6 = 0xf3;
    *(uint8_t*)0x7fff001fefe5 = 0xd7;
    *(uint8_t*)0x7fff001fefe4 = 0x9d;
    *(uint8_t*)0x7fff001fefe3 = 0xed;
    *(uint8_t*)0x7fff001fefe2 = 0x26;
    *(uint8_t*)0x7fff001fefe1 = 0x76;
    *(uint64_t*)0x7fff001fefe0 = v9677;

    // 0x18045b1a1: mov qword ptr [r10 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x43;
    *(uint8_t*)0x7fff001fefee = 0xde;
    *(uint8_t*)0x7fff001fefed = 0xfa;
    *(uint8_t*)0x7fff001fefec = 0x2a;
    *(uint8_t*)0x7fff001fefeb = 0xfb;
    *(uint8_t*)0x7fff001fefea = 0x1e;
    *(uint8_t*)0x7fff001fefe9 = 0x8d;
    *(uint64_t*)0x7fff001fefe8 = v9690;

    // 0x18045b1b5: mov qword ptr [r10 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0x96;
    *(uint8_t*)0x7fff001feff6 = 0xc3;
    *(uint8_t*)0x7fff001feff5 = 0xcf;
    *(uint8_t*)0x7fff001feff4 = 0xcb;
    *(uint8_t*)0x7fff001feff3 = 0x48;
    *(uint8_t*)0x7fff001feff2 = 0x28;
    *(uint8_t*)0x7fff001feff1 = 0xea;
    *(uint64_t*)0x7fff001feff0 = v9705;

    // 0x180402921: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x29;
    *(uint64_t*)0x7fff001fee38 = 0x180402926;

    // 0x18040292e: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x29;
    *(uint64_t*)0x7fff001feff8 = 0x180402930;

    // 0x6fb2380cbd555665: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t760;
    *(uint8_t*)0x6fb2380cbd555665 = t760;

    // 0x6fb2380cbd555667: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t761;
    *(uint8_t*)0x6fb2380cbd555665 = t761;

    // 0x6fb2380cbd555669: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t762;
    *(uint8_t*)0x6fb2380cbd555665 = t762;

    // 0x6fb2380cbd55566b: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t763;
    *(uint8_t*)0x6fb2380cbd555665 = t763;

    // 0x6fb2380cbd55566d: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t764;
    *(uint8_t*)0x6fb2380cbd555665 = t764;

    // 0x6fb2380cbd55566f: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t765;
    *(uint8_t*)0x6fb2380cbd555665 = t765;

    // 0x6fb2380cbd555671: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t766;
    *(uint8_t*)0x6fb2380cbd555665 = t766;

    // 0x6fb2380cbd555673: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t767;
    *(uint8_t*)0x6fb2380cbd555665 = t767;

    // 0x6fb2380cbd555675: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t768;
    *(uint8_t*)0x6fb2380cbd555665 = t768;

    // 0x6fb2380cbd555677: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t769;
    *(uint8_t*)0x6fb2380cbd555665 = t769;

    // 0x6fb2380cbd555679: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t770;
    *(uint8_t*)0x6fb2380cbd555665 = t770;

    // 0x6fb2380cbd55567b: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t771;
    *(uint8_t*)0x6fb2380cbd555665 = t771;

    // 0x6fb2380cbd55567d: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t772;
    *(uint8_t*)0x6fb2380cbd555665 = t772;

    // 0x6fb2380cbd55567f: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t773;
    *(uint8_t*)0x6fb2380cbd555665 = t773;

    // 0x6fb2380cbd555681: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t774;
    *(uint8_t*)0x6fb2380cbd555665 = t774;

    // 0x6fb2380cbd555683: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t775;
    *(uint8_t*)0x6fb2380cbd555665 = t775;

    // 0x6fb2380cbd555685: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t776;
    *(uint8_t*)0x6fb2380cbd555665 = t776;

    // 0x6fb2380cbd555687: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t777;
    *(uint8_t*)0x6fb2380cbd555665 = t777;

    // 0x6fb2380cbd555689: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t778;
    *(uint8_t*)0x6fb2380cbd555665 = t778;

    // 0x6fb2380cbd55568b: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t779;
    *(uint8_t*)0x6fb2380cbd555665 = t779;

    // 0x6fb2380cbd55568d: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t780;
    *(uint8_t*)0x6fb2380cbd555665 = t780;

    // 0x6fb2380cbd55568f: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t781;
    *(uint8_t*)0x6fb2380cbd555665 = t781;

    // 0x6fb2380cbd555691: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t782;
    *(uint8_t*)0x6fb2380cbd555665 = t782;

    // 0x6fb2380cbd555693: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t783;
    *(uint8_t*)0x6fb2380cbd555665 = t783;

    // 0x6fb2380cbd555695: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t784;
    *(uint8_t*)0x6fb2380cbd555665 = t784;

    // 0x6fb2380cbd555697: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t785;
    *(uint8_t*)0x6fb2380cbd555665 = t785;

    // 0x6fb2380cbd555699: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t786;
    *(uint8_t*)0x6fb2380cbd555665 = t786;

    // 0x6fb2380cbd55569b: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t787;
    *(uint8_t*)0x6fb2380cbd555665 = t787;

    // 0x6fb2380cbd55569d: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t788;
    *(uint8_t*)0x6fb2380cbd555665 = t788;

    // 0x6fb2380cbd55569f: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t789;
    *(uint8_t*)0x6fb2380cbd555665 = t789;

    // 0x6fb2380cbd5556a1: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t790;
    *(uint8_t*)0x6fb2380cbd555665 = t790;

    // 0x6fb2380cbd5556a3: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t791;
    *(uint8_t*)0x6fb2380cbd555665 = t791;

    // 0x6fb2380cbd5556a5: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t792;
    *(uint8_t*)0x6fb2380cbd555665 = t792;

    // 0x6fb2380cbd5556a7: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t793;
    *(uint8_t*)0x6fb2380cbd555665 = t793;

    // 0x6fb2380cbd5556a9: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t794;
    *(uint8_t*)0x6fb2380cbd555665 = t794;

    // 0x6fb2380cbd5556ab: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t795;
    *(uint8_t*)0x6fb2380cbd555665 = t795;

    // 0x6fb2380cbd5556ad: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t796;
    *(uint8_t*)0x6fb2380cbd555665 = t796;

    // 0x6fb2380cbd5556af: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t797;
    *(uint8_t*)0x6fb2380cbd555665 = t797;

    // 0x6fb2380cbd5556b1: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t798;
    *(uint8_t*)0x6fb2380cbd555665 = t798;

    // 0x6fb2380cbd5556b3: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t799;
    *(uint8_t*)0x6fb2380cbd555665 = t799;

    // 0x6fb2380cbd5556b5: add byte ptr [rax], al
    *(uint8_t*)0x6fb2380cbd555665 = t800;
    *(uint8_t*)0x6fb2380cbd555665 = t800;
```
