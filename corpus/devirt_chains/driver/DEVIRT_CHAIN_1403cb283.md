# Devirtualized pseudocode — chain driver_1403cb283

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cb283` |
| seed | `0x3d54794e9f9556bc` |
| insns_emulated | `3515` |
| expected_insns | `985` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe0447986722d3629` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 968 |
| raw mem_writes | 5985 |
| stmts after lifting | 2161 |
| constant-only writes before fold | 1012 |
| constant-only writes after fold  | 1012 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 511 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.69 |

## Final register state (meta.final_regs)

```
   rax = 0xe0447986722d231d
   rcx = 0x44e19303c8569f98
   rdx = 0x9a9f6bc1e891a698
   r12 = 0x7fff001ff040
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xe0447986722d362b
```

## CSE common sub-expressions

```
    t1 = (v3632 ^ v3630)
    t2 = (v3634 * v3630)
    t3 = (v3645 >> 0x3c)
    t4 = (v3654 >> 0x20)
    t5 = (v3656 >> (zext<64>(extract<7:0>(v3647)) & 0x3f))
    t6 = (v3663 ^ v3641)
    t7 = (v3679 ^ v3677)
    t8 = (v3681 * v3677)
    t9 = (v3692 >> 0x3c)
   t10 = (v3701 >> 0x20)
   t11 = (v3703 >> (zext<64>(extract<7:0>(v3694)) & 0x3f))
   t12 = (v3670 * v3630)
   t13 = (v3710 ^ v3688)
   t14 = (v3721 * v3677)
   t15 = (v3717 ^ v3728)
   t16 = (v3741 ^ v3739)
   t17 = (v3745 * v3739)
   t18 = (v3756 >> 0x3c)
   t19 = (v3765 >> 0x20)
   t20 = (v3767 >> (zext<64>(extract<7:0>(v3758)) & 0x3f))
   t21 = (v3781 ^ v3732)
   t22 = (v3774 ^ v3752)
   t23 = (v3801 * v3739)
   t24 = (v3808 ^ v3728)
   t25 = (v3819 ^ v3812)
   t26 = (v3843 ^ v3841)
   t27 = (v3856 * v3841)
   t28 = (v3867 >> 0x3c)
   t29 = (v3876 >> 0x20)
   t30 = (v3878 >> (zext<64>(extract<7:0>(v3869)) & 0x3f))
   t31 = (v3885 ^ v3863)
   t32 = (v3892 * v3841)
   t33 = (v3899 ^ v3728)
   t34 = (v3910 ^ v3903)
   t35 = (v3972 | v3783)
   t36 = (v3974 | v3919)
   t37 = concat(0x0, ((v3993 == 1) ? 0x1 : 0x0))
   t38 = (v4001 ^ v3999)
   t39 = (v4003 * v3999)
   t40 = (v4014 >> 0x3c)
   t41 = (v4023 >> 0x20)
   t42 = (v4025 >> (zext<64>(extract<7:0>(v4016)) & 0x3f))
   t43 = zext<?>(v4039)
   t44 = (v4032 ^ v4010)
   t45 = (v4058 * v3999)
   t46 = (v4065 ^ v3728)
   t47 = (v4069 - v4076)
   t48 = (v4092 + v4084)
   t49 = (v4094 * v4040)
   t50 = (v4102 + v4076)
   t51 = (v4120 ^ v4118)
   t52 = (v4124 * v4118)
   t53 = (v4135 >> 0x3c)
   t54 = (v4144 >> 0x20)
   t55 = (v4146 >> (zext<64>(extract<7:0>(v4137)) & 0x3f))
   t56 = (v4162 ^ v4160)
   t57 = (v4166 * v4160)
   t58 = (v4177 >> 0x3c)
   t59 = (v4186 >> 0x20)
   t60 = (v4188 >> (zext<64>(extract<7:0>(v4179)) & 0x3f))
   t61 = (v4153 ^ v4131)
   t62 = (v4202 * v4118)
   t63 = (v4195 ^ v4173)
   t64 = (v4213 * v4160)
   t65 = (v4220 ^ v4209)
   t66 = (v4231 ^ v4224)
   t67 = (v4244 ^ v4240)
   t68 = (v4246 * v4240)
   t69 = (v4257 >> 0x3c)
   t70 = (v4266 >> 0x20)
   t71 = (v4268 >> (zext<64>(extract<7:0>(v4259)) & 0x3f))
   t72 = (v4275 ^ v4253)
   t73 = (v4282 * v4240)
   t74 = (v4289 ^ v4209)
   t75 = (v4300 ^ v4293)
   t76 = (v4318 - v4106)
   t77 = (v4302 | v4233)
   t78 = concat(extract<63:8>(v4233), ((v4350 == 1) ? 0x1 : 0x0))
   t79 = (v4356 ^ v4354)
   t80 = (v4369 * v4354)
   t81 = (v4380 >> 0x3c)
   t82 = (v4389 >> 0x20)
   t83 = (v4391 >> (zext<64>(extract<7:0>(v4382)) & 0x3f))
   t84 = concat(extract<63:8>(v4233), (((v4350 == 1) ? 0x1 : 0x0) & 0x1))
   t85 = (v4398 ^ v4376)
   t86 = (v4516 * v4354)
   t87 = (v4523 ^ v4209)
   t88 = concat(0x0, ((v4542 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v4549)
   t90 = zext<?>(v4552)
   t91 = (v4242 ^ v4573)
   t92 = (v4575 * v4573)
   t93 = (v4586 >> 0x3c)
   t94 = (v4595 >> 0x20)
   t95 = (v4597 >> (zext<64>(extract<7:0>(v4588)) & 0x3f))
   t96 = (v4604 ^ v4582)
   t97 = (v4611 * v4573)
   t98 = (v4618 ^ v4209)
   t99 = (v4640 - v4106)
  t100 = (v4642 - v4341)
  t101 = (v4658 + v4650)
  t102 = (v4660 * v4560)
  t103 = (v4855 + v4341)
  t104 = (v4896 + v4106)
  t105 = (v4906 - v4898)
  t106 = (v5115 - v4106)
  t107 = (v5117 - v4341)
  t108 = (v5125 - v4855)
  t109 = (v5149 + v5141)
  t110 = (v4898 + v4405)
  t111 = zext<?>(v5200)
  t112 = zext<?>(v5203)
  t113 = zext<?>(v5211)
  t114 = zext<?>(v5222)
  t115 = zext<?>(v5227)
  t116 = zext<?>(v5235)
  t117 = zext<?>(v5244)
  t118 = zext<?>(v5247)
  t119 = zext<?>(v5256)
  t120 = (v5264 >> 0x1d)
  t121 = (v5273 >> 0x1c)
  t122 = zext<?>(v5282)
  t123 = concat(0x0, ((v5299 == 1) ? 0x1 : 0x0))
  t124 = concat(0x0, (((~(v5316) & ~(v5320)) == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v5324)
  t126 = zext<?>(v5329)
  t127 = zext<?>(v5334)
  t128 = zext<?>(v5342)
  t129 = zext<?>(v5351)
  t130 = zext<?>(v5360)
  t131 = (v5352 << 0x1d)
  t132 = (v5257 | v5368)
  t133 = (v5382 >> 0x3a)
  t134 = (v5391 >> 0x39)
  t135 = concat(extract<63:8>(v5393), (extract<7:0>(v5393) & 0x1f))
  t136 = concat(0x144cd5, ((v5409 == 1) ? 0x1 : 0x0))
  t137 = concat(extract<63:8>(v5325), ((v5422 == 1) ? 0x1 : 0x0))
  t138 = concat(0x0, (((v5299 == 1) ? 0x1 : 0x0) & ((v5422 == 1) ? 0x1 : 0x0)))
  t139 = concat(0x0, ((((v5299 == 1) ? 0x1 : 0x0) & ((v5422 == 1) ? 0x1 : 0x0)) | ((v5409 == 1) ? 0x1 : 0x0)))
  t140 = zext<?>(v5440)
  t141 = zext<?>(v5449)
  t142 = concat(extract<63:8>(v5450), ((v5463 == 1) ? 0x1 : 0x0))
  t143 = concat(0x0, ((((~(v5316) & ~(v5320)) == 1) ? 0x1 : 0x0) & ((v5463 == 1) ? 0x1 : 0x0)))
  t144 = concat(extract<63:8>(v5450), (((~(v5476) & ~(v5480)) == 1) ? 0x1 : 0x0))
  t145 = concat(extract<63:8>(v5450), ((((~(v5476) & ~(v5480)) == 1) ? 0x1 : 0x0) | ((((~(v5316) & ~(v5320)) == 1) ? 0x1 : 0x0) & ((v5463 == 1) ? 0x1 : 0x0))))
  t146 = concat(extract<63:8>(v5450), (((((~(v5476) & ~(v5480)) == 1) ? 0x1 : 0x0) | ((((~(v5316) & ~(v5320)) == 1) ? 0x1 : 0x0) & ((v5463 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5393) & 0x1f)))
  t147 = concat(0x0, (((((v5299 == 1) ? 0x1 : 0x0) & ((v5422 == 1) ? 0x1 : 0x0)) | ((v5409 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5384)))
  t148 = (v5507 & v5375)
  t149 = concat(0x0, ((((((v5299 == 1) ? 0x1 : 0x0) & ((v5422 == 1) ? 0x1 : 0x0)) | ((v5409 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5384)) - (((((~(v5476) & ~(v5480)) == 1) ? 0x1 : 0x0) | ((((~(v5316) & ~(v5320)) == 1) ? 0x1 : 0x0) & ((v5463 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5393) & 0x1f))))
  t150 = concat(0x0, (((((((v5299 == 1) ? 0x1 : 0x0) & ((v5422 == 1) ? 0x1 : 0x0)) | ((v5409 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5384)) - (((((~(v5476) & ~(v5480)) == 1) ? 0x1 : 0x0) | ((((~(v5316) & ~(v5320)) == 1) ? 0x1 : 0x0) & ((v5463 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5393) & 0x1f))) + 0xf))
  t151 = zext<?>(v5533)
  t152 = (v5534 << 0x3a)
  t153 = (v5509 | v5536)
  t154 = (v5550 | v3955)
  t155 = (v5570 & v5198)
  t156 = (v5572 + v5572)
  t157 = (v5198 + v5587)
  t158 = (v5589 - v5579)
  t159 = (v5601 - v5543)
  t160 = (v5591 & v5627)
  t161 = (v5636 >> 0x25)
  t162 = (v5645 >> 0x24)
  t163 = zext<?>(v5654)
  t164 = zext<?>(v5657)
  t165 = zext<?>(v5673)
  t166 = (v5593 & v5627)
  t167 = zext<?>(v5697)
  t168 = zext<?>(v5706)
  t169 = (v5707 << 0x25)
  t170 = (v5682 - v5619)
  t171 = (v5722 + v5715)
  t172 = (v5730 * v5552)
  t173 = (v5613 - v5742)
  t174 = (v5780 - v5619)
  t175 = (v5793 - v5738)
  t176 = (v5801 + v5809)
  t177 = (v5619 + v5738)
  t178 = (v5823 + v5819)
  t179 = (v5833 - v5819)
  t180 = (v5835 * v4553)
  t181 = (v5825 + v5854)
  t182 = zext<?>(v5866)
  t183 = zext<?>(v5869)
  t184 = zext<?>(v5877)
  t185 = zext<?>(v5888)
  t186 = zext<?>(v5893)
  t187 = zext<?>(v5901)
  t188 = zext<?>(v5910)
  t189 = zext<?>(v5913)
  t190 = zext<?>(v5922)
  t191 = (v5930 >> 0x1e)
  t192 = zext<?>(v5939)
  t193 = concat(0x0, ((v5956 == 1) ? 0x1 : 0x0))
  t194 = concat(0x0, (((~(v5973) & ~(v5977)) == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v5981)
  t196 = zext<?>(v5992)
  t197 = zext<?>(v5997)
  t198 = zext<?>(v6005)
  t199 = zext<?>(v6014)
  t200 = zext<?>(v6023)
  t201 = (v6015 << 0x1e)
  t202 = (v5923 | v6031)
  t203 = (v6045 >> 0x3c)
  t204 = concat(extract<63:8>(v5982), ((v6059 == 1) ? 0x1 : 0x0))
  t205 = concat(0x0, (((v5956 == 1) ? 0x1 : 0x0) & ((v6059 == 1) ? 0x1 : 0x0)))
  t206 = concat(0xc8796, ((v6074 == 1) ? 0x1 : 0x0))
  t207 = concat(0xc8796, (((v6074 == 1) ? 0x1 : 0x0) | (((v5956 == 1) ? 0x1 : 0x0) & ((v6059 == 1) ? 0x1 : 0x0))))
  t208 = concat(0xc8796, ((((v6074 == 1) ? 0x1 : 0x0) | (((v5956 == 1) ? 0x1 : 0x0) & ((v6059 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6047)))
  t209 = concat(extract<63:8>(v5998), (((~(v6099) & ~(v6103)) == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v6107)
  t211 = zext<?>(v6116)
  t212 = concat(0x0, ((v6130 == 1) ? 0x1 : 0x0))
  t213 = concat(0x0, ((((~(v5973) & ~(v5977)) == 1) ? 0x1 : 0x0) & ((v6130 == 1) ? 0x1 : 0x0)))
  t214 = concat(0x0, (((((~(v5973) & ~(v5977)) == 1) ? 0x1 : 0x0) & ((v6130 == 1) ? 0x1 : 0x0)) | (((~(v6099) & ~(v6103)) == 1) ? 0x1 : 0x0)))
  t215 = concat(0xc8796, (((((v6074 == 1) ? 0x1 : 0x0) | (((v5956 == 1) ? 0x1 : 0x0) & ((v6059 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6047)) - (((((~(v5973) & ~(v5977)) == 1) ? 0x1 : 0x0) & ((v6130 == 1) ? 0x1 : 0x0)) | (((~(v6099) & ~(v6103)) == 1) ? 0x1 : 0x0))))
  t216 = (v6156 & v6038)
  t217 = (v6158 - v5619)
  t218 = zext<?>(v6174)
  t219 = (v6175 << 0x3c)
  t220 = (v6165 + v6177)
  t221 = (v6184 - v5738)
  t222 = (v6192 - v5819)
  t223 = (v6200 - v5854)
  t224 = (v6216 - v5854)
  t225 = (v6472 - v6510)
  t226 = (v6512 + v6503)
  t227 = (v6530 & v6528)
  t228 = (v6532 + v6532)
  t229 = (v5198 + v6528)
  t230 = (v6547 - v6539)
  t231 = (v6520 * v6559)
  t232 = (v6549 & v6565)
  t233 = (v5198 >> 0x23)
  t234 = zext<?>(v6581)
  t235 = (v6551 & v6565)
  t236 = concat(0x0, (((~(v6605) & ~(v6609)) == 1) ? 0x1 : 0x0))
  t237 = zext<?>(v6613)
  t238 = zext<?>(v6629)
  t239 = zext<?>(v6638)
  t240 = zext<?>(v6647)
  t241 = (v6648 << 0x24)
  t242 = (v6589 - v6510)
  t243 = (v6665 + v6656)
  t244 = (v6673 - v6561)
  t245 = (v6691 + v6561)
  t246 = (v6663 + v6695)
  t247 = -(v6695)
  t248 = (v6733 * v6726)
  t249 = (v6741 + v6711)
  t250 = (v6808 * v6775)
  t251 = (v6823 + v6815)
  t252 = (v6862 | v6851)
  t253 = (v6869 | v6724)
  t254 = (v6876 * v6843)
  t255 = (v6906 - v6753)
  t256 = (v6908 - v6899)
  t257 = (v6924 + v6916)
  t258 = (v6934 | v3821)
  t259 = (v6936 | v3783)
  t260 = (0x49aff + (v6959 + v6961))
  t261 = concat(extract<63:8>(v6745), ((v6957 == 0) ? 0x1 : 0x0))
  t262 = concat(extract<63:8>(v6745), (((v6957 == 0) ? 0x1 : 0x0) & 0x3c))
  t263 = zext<?>(v7052)
  t264 = (v7053 | v6883)
  t265 = (v7055 | v6851)
  t266 = (v7062 * v6926)
  t267 = (v7069 + v7083)
  t268 = (v7172 - v7174)
  t269 = (v7083 - v7190)
  t270 = (v7198 * v5552)
  t271 = (v7287 - v7190)
  t272 = (v7391 - v7206)
  t273 = (v7399 + v7384)
  t274 = (v7176 - v7415)
  t275 = (v7431 - v7190)
  t276 = (v7206 + v7190)
  t277 = (v7433 - v7206)
  t278 = (v7441 + v7453)
  t279 = (v7423 - v7453)
  t280 = (v7443 - v7453)
  t281 = (v7481 * v7483)
  t282 = (v7457 + v7485)
  t283 = (v7473 - v7485)
  t284 = (v7465 - v7485)
  t285 = (v7564 - v7562)
  t286 = (v7574 + v7566)
  t287 = (v7576 * v7483)
  t288 = (v7590 + v7584)
  t289 = (v7606 - v7598)
  t290 = (v7618 + v7616)
  t291 = (v7694 * v5552)
  t292 = -(v7702)
  t293 = (v7714 + v7706)
  t294 = (v7706 - v7724)
  t295 = (v6959 + v7728)
  t296 = (v7736 * v7483)
  t297 = (v7728 - v7744)
  t298 = (v7756 + v7748)
  t299 = (v7778 + v7770)
  t300 = (v7792 + v7702)
  t301 = (v7800 + v7724)
  t302 = (v7808 + v7744)
  t303 = (v7840 + v7832)
  t304 = (v7842 + v6963)
  t305 = (v8026 * v8024)
  t306 = (v8032 >> 0x20)
  t307 = (v8041 >> 0x3c)
  t308 = (v8034 >> (zext<64>(extract<7:0>(v8043)) & 0x3f))
  t309 = (v8050 ^ v8028)
  t310 = (v8057 * v8024)
  t311 = (v8064 ^ v7892)
  t312 = (v8088 * v8068)
  t313 = (v8094 ^ v7892)
  t314 = (v8096 ^ v8090)
  t315 = (v8068 * v8022)
  t316 = (v8114 - v8110)
  t317 = extract<63:56>(v2048)
  t318 = extract<55:48>(v2048)
  t319 = extract<47:40>(v2048)
  t320 = extract<39:32>(v2048)
  t321 = extract<31:24>(v2048)
  t322 = extract<23:16>(v2048)
  t323 = extract<15:8>(v2048)
  t324 = extract<63:56>(v2050)
  t325 = extract<55:48>(v2050)
  t326 = extract<47:40>(v2050)
  t327 = extract<39:32>(v2050)
  t328 = extract<31:24>(v2050)
  t329 = extract<23:16>(v2050)
  t330 = extract<15:8>(v2050)
  t331 = extract<63:56>(v2054)
  t332 = extract<55:48>(v2054)
  t333 = extract<47:40>(v2054)
  t334 = extract<39:32>(v2054)
  t335 = extract<31:24>(v2054)
  t336 = extract<23:16>(v2054)
  t337 = extract<15:8>(v2054)
  t338 = extract<63:56>(v2058)
  t339 = extract<55:48>(v2058)
  t340 = extract<47:40>(v2058)
  t341 = extract<39:32>(v2058)
  t342 = extract<31:24>(v2058)
  t343 = extract<23:16>(v2058)
  t344 = extract<15:8>(v2058)
  t345 = extract<63:56>(v2056)
  t346 = extract<55:48>(v2056)
  t347 = extract<47:40>(v2056)
  t348 = extract<39:32>(v2056)
  t349 = extract<31:24>(v2056)
  t350 = extract<23:16>(v2056)
  t351 = extract<15:8>(v2056)
  t352 = extract<63:56>(v2051)
  t353 = extract<55:48>(v2051)
  t354 = extract<47:40>(v2051)
  t355 = extract<39:32>(v2051)
  t356 = extract<31:24>(v2051)
  t357 = extract<23:16>(v2051)
  t358 = extract<15:8>(v2051)
  t359 = extract<63:56>(v2053)
  t360 = extract<55:48>(v2053)
  t361 = extract<47:40>(v2053)
  t362 = extract<39:32>(v2053)
  t363 = extract<31:24>(v2053)
  t364 = extract<23:16>(v2053)
  t365 = extract<15:8>(v2053)
  t366 = extract<63:56>(v2055)
  t367 = extract<55:48>(v2055)
  t368 = extract<47:40>(v2055)
  t369 = extract<39:32>(v2055)
  t370 = extract<31:24>(v2055)
  t371 = extract<23:16>(v2055)
  t372 = extract<15:8>(v2055)
  t373 = extract<63:56>(v2057)
  t374 = extract<55:48>(v2057)
  t375 = extract<47:40>(v2057)
  t376 = extract<39:32>(v2057)
  t377 = extract<31:24>(v2057)
  t378 = extract<23:16>(v2057)
  t379 = extract<15:8>(v2057)
  t380 = extract<63:56>(v2403)
  t381 = extract<55:48>(v2403)
  t382 = extract<47:40>(v2403)
  t383 = extract<39:32>(v2403)
  t384 = extract<31:24>(v2403)
  t385 = extract<23:16>(v2403)
  t386 = extract<15:8>(v2403)
  t387 = extract<63:56>(v2059)
  t388 = extract<55:48>(v2059)
  t389 = extract<47:40>(v2059)
  t390 = extract<39:32>(v2059)
  t391 = extract<31:24>(v2059)
  t392 = extract<23:16>(v2059)
  t393 = extract<15:8>(v2059)
  t394 = extract<63:56>(v2049)
  t395 = extract<55:48>(v2049)
  t396 = extract<47:40>(v2049)
  t397 = extract<39:32>(v2049)
  t398 = extract<31:24>(v2049)
  t399 = extract<23:16>(v2049)
  t400 = extract<15:8>(v2049)
  t401 = extract<63:56>(v3783)
  t402 = extract<55:48>(v3783)
  t403 = extract<47:40>(v3783)
  t404 = extract<39:32>(v3783)
  t405 = extract<31:24>(v3783)
  t406 = extract<23:16>(v3783)
  t407 = extract<15:8>(v3783)
  t408 = extract<63:56>(v3821)
  t409 = extract<55:48>(v3821)
  t410 = extract<47:40>(v3821)
  t411 = extract<39:32>(v3821)
  t412 = extract<31:24>(v3821)
  t413 = extract<23:16>(v3821)
  t414 = extract<15:8>(v3821)
  t415 = extract<63:56>(v3743)
  t416 = extract<55:48>(v3743)
  t417 = extract<47:40>(v3743)
  t418 = extract<39:32>(v3743)
  t419 = extract<31:24>(v3743)
  t420 = extract<23:16>(v3743)
  t421 = extract<15:8>(v3743)
  t422 = extract<63:56>(v3912)
  t423 = extract<55:48>(v3912)
  t424 = extract<47:40>(v3912)
  t425 = extract<39:32>(v3912)
  t426 = extract<31:24>(v3912)
  t427 = extract<23:16>(v3912)
  t428 = extract<15:8>(v3912)
  t429 = (extract<31:0>(v3997) & 0x1)
  t430 = extract<63:56>(v4040)
  t431 = extract<55:48>(v4040)
  t432 = extract<47:40>(v4040)
  t433 = extract<39:32>(v4040)
  t434 = extract<31:24>(v4039)
  t435 = extract<23:16>(v4039)
  t436 = extract<15:8>(v4039)
  t437 = extract<63:56>(v4242)
  t438 = extract<55:48>(v4242)
  t439 = extract<47:40>(v4242)
  t440 = extract<39:32>(v4242)
  t441 = extract<31:24>(v4242)
  t442 = extract<23:16>(v4242)
  t443 = extract<15:8>(v4242)
  t444 = extract<63:56>(v4418)
  t445 = extract<55:48>(v4418)
  t446 = extract<47:40>(v4418)
  t447 = extract<39:32>(v4418)
  t448 = extract<31:24>(v4418)
  t449 = extract<23:16>(v4418)
  t450 = extract<15:8>(v4418)
  t451 = extract<63:56>(v4431)
  t452 = extract<55:48>(v4431)
  t453 = extract<47:40>(v4431)
  t454 = extract<39:32>(v4431)
  t455 = extract<31:24>(v4431)
  t456 = extract<23:16>(v4431)
  t457 = extract<15:8>(v4431)
  t458 = extract<63:56>(v4457)
  t459 = extract<55:48>(v4457)
  t460 = extract<47:40>(v4457)
  t461 = extract<39:32>(v4457)
  t462 = extract<31:24>(v4457)
  t463 = extract<23:16>(v4457)
  t464 = extract<15:8>(v4457)
  t465 = extract<63:56>(v4470)
  t466 = extract<55:48>(v4470)
  t467 = extract<47:40>(v4470)
  t468 = extract<39:32>(v4470)
  t469 = extract<31:24>(v4470)
  t470 = extract<23:16>(v4470)
  t471 = extract<15:8>(v4470)
  t472 = extract<63:56>(v4483)
  t473 = extract<55:48>(v4483)
  t474 = extract<47:40>(v4483)
  t475 = extract<39:32>(v4483)
  t476 = extract<31:24>(v4483)
  t477 = extract<23:16>(v4483)
  t478 = extract<15:8>(v4483)
  t479 = (v4527 - v4534)
  t480 = (((v4350 == 1) ? 0x1 : 0x0) & 0x1)
  t481 = zext<?>(v4548)
  t482 = (extract<31:0>(v4546) & v4549)
  t483 = extract<63:56>(v4553)
  t484 = extract<55:48>(v4553)
  t485 = extract<47:40>(v4553)
  t486 = extract<39:32>(v4553)
  t487 = extract<31:24>(v4552)
  t488 = extract<23:16>(v4552)
  t489 = extract<15:8>(v4552)
  t490 = extract<63:56>(v4622)
  t491 = extract<55:48>(v4622)
  t492 = extract<47:40>(v4622)
  t493 = extract<39:32>(v4622)
  t494 = extract<31:24>(v4622)
  t495 = extract<23:16>(v4622)
  t496 = extract<15:8>(v4622)
  t497 = extract<63:56>(v5179)
  t498 = extract<55:48>(v5179)
  t499 = extract<47:40>(v5179)
  t500 = extract<39:32>(v5179)
  t501 = extract<31:24>(v5179)
  t502 = extract<23:16>(v5179)
  t503 = extract<15:8>(v5179)
  t504 = extract<31:0>(v5198)
  t505 = (v5200 & 0x420d797)
  t506 = (v5203 + v5203)
  t507 = extract<31:0>((v5198 + v5220))
  t508 = (v5222 & 0x1fffffff)
  t509 = -(v5211)
  t510 = extract<31:0>((v5198 + v5236))
  t511 = (v5244 + 0x1420d797)
  t512 = (v5247 & 0x1fffffff)
  t513 = (extract<31:0>(v5275) & 0x899ab0f)
  t514 = (v5227 - 0x1420d797)
  t515 = (v5256 - v5227)
  t516 = extract<31:0>((v5305 + v5266))
  t517 = extract<31:0>((v5325 + v5327))
  t518 = (v5329 & 0x1fffffff)
  t519 = (v5329 - v5282)
  t520 = (v5342 - extract<31:0>(v5322))
  t521 = (0x1fffffff & v5351)
  t522 = (v5334 - 0x144cd587)
  t523 = (v5324 & 0x1fffffff)
  t524 = (v5282 + extract<31:0>(v5322))
  t525 = -(v5440)
  t526 = (v5449 & 0x1fffffff)
  t527 = (v5360 - v5334)
  t528 = (((((((v5299 == 1) ? 0x1 : 0x0) & ((v5422 == 1) ? 0x1 : 0x0)) | ((v5409 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5384)) - (((((~(v5476) & ~(v5480)) == 1) ? 0x1 : 0x0) | ((((~(v5316) & ~(v5320)) == 1) ? 0x1 : 0x0) & ((v5463 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5393) & 0x1f))) + 0xf)
  t529 = zext<?>(v5532)
  t530 = extract<63:56>(v5552)
  t531 = extract<55:48>(v5552)
  t532 = extract<47:40>(v5552)
  t533 = extract<39:32>(v5552)
  t534 = extract<31:24>(v5552)
  t535 = extract<23:16>(v5552)
  t536 = extract<15:8>(v5552)
  t537 = extract<31:0>(v5647)
  t538 = (v5654 & 0x3325ee3)
  t539 = (v5629 - v5587)
  t540 = (extract<31:0>(v5638) + zext<?>(v5667))
  t541 = (v5629 - v5682)
  t542 = (v5673 - (v5657 + zext<?>(v5691)))
  t543 = (v5697 + 0x5992f71)
  t544 = extract<63:56>(v5835)
  t545 = extract<55:48>(v5835)
  t546 = extract<47:40>(v5835)
  t547 = extract<39:32>(v5835)
  t548 = extract<31:24>(v5835)
  t549 = extract<23:16>(v5835)
  t550 = extract<15:8>(v5835)
  t551 = (v5866 & 0xce1d6ae)
  t552 = (v5869 + v5869)
  t553 = extract<31:0>((v5198 + v5886))
  t554 = (v5888 & 0x3fffffff)
  t555 = -(v5877)
  t556 = extract<31:0>((v5198 + v5902))
  t557 = (v5910 + 0x2ce1d6ae)
  t558 = (v5913 & 0x3fffffff)
  t559 = (extract<31:0>(v5266) & 0x190f2d3f)
  t560 = (v5893 - 0x2ce1d6ae)
  t561 = (v5922 - v5893)
  t562 = (extract<31:0>(v5932) + extract<31:0>(v5962))
  t563 = extract<31:0>((v5982 + v5990))
  t564 = (v5992 & 0x3fffffff)
  t565 = (v5992 - v5939)
  t566 = (v6005 - extract<31:0>(v5979))
  t567 = (0x3fffffff & v6014)
  t568 = (v5981 & 0x3fffffff)
  t569 = (v5997 - 0xc87969f)
  t570 = (v6023 - v5997)
  t571 = (v5939 + extract<31:0>(v5979))
  t572 = -(v6107)
  t573 = (v6116 & 0x3fffffff)
  t574 = (((((v6074 == 1) ? 0x1 : 0x0) | (((v5956 == 1) ? 0x1 : 0x0) & ((v6059 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6047)) - (((((~(v5973) & ~(v5977)) == 1) ? 0x1 : 0x0) & ((v6130 == 1) ? 0x1 : 0x0)) | (((~(v6099) & ~(v6103)) == 1) ? 0x1 : 0x0)))
  t575 = zext<?>(v6173)
  t576 = extract<63:56>(v6254)
  t577 = extract<55:48>(v6254)
  t578 = extract<47:40>(v6254)
  t579 = extract<39:32>(v6254)
  t580 = extract<31:24>(v6254)
  t581 = extract<23:16>(v6254)
  t582 = extract<15:8>(v6254)
  t583 = (extract<31:0>(v6574) & 0x539dff2)
  t584 = (v6589 - v6567)
  t585 = (extract<31:0>(v6611) | v6581)
  t586 = (v6567 - v6528)
  t587 = (extract<31:0>(v5647) + zext<?>(v6623))
  t588 = (v6629 - v6613)
  t589 = (v6638 + 0x29ceff9)
  t590 = extract<63:56>(v6963)
  t591 = extract<55:48>(v6963)
  t592 = extract<47:40>(v6963)
  t593 = extract<39:32>(v6963)
  t594 = extract<31:24>(v6963)
  t595 = extract<23:16>(v6963)
  t596 = extract<15:8>(v6963)
  t597 = extract<63:56>(v6989)
  t598 = extract<55:48>(v6989)
  t599 = extract<47:40>(v6989)
  t600 = extract<39:32>(v6989)
  t601 = extract<31:24>(v6989)
  t602 = extract<23:16>(v6989)
  t603 = extract<15:8>(v6989)
  t604 = extract<63:56>(v6745)
  t605 = extract<55:48>(v6745)
  t606 = extract<47:40>(v6745)
  t607 = extract<39:32>(v6745)
  t608 = extract<31:24>(v6745)
  t609 = extract<23:16>(v6745)
  t610 = extract<15:8>(v6745)
  t611 = extract<63:56>(v6831)
  t612 = extract<55:48>(v6831)
  t613 = extract<47:40>(v6831)
  t614 = extract<39:32>(v6831)
  t615 = extract<31:24>(v6831)
  t616 = extract<23:16>(v6831)
  t617 = extract<15:8>(v6831)
  t618 = extract<63:56>(v6889)
  t619 = extract<55:48>(v6889)
  t620 = extract<47:40>(v6889)
  t621 = extract<39:32>(v6889)
  t622 = extract<31:24>(v6889)
  t623 = extract<23:16>(v6889)
  t624 = extract<15:8>(v6889)
  t625 = (((v6957 == 0) ? 0x1 : 0x0) & 0x3c)
  t626 = zext<?>(v7051)
  t627 = extract<63:56>(v7164)
  t628 = extract<55:48>(v7164)
  t629 = extract<47:40>(v7164)
  t630 = extract<39:32>(v7164)
  t631 = extract<31:24>(v7164)
  t632 = extract<23:16>(v7164)
  t633 = extract<15:8>(v7164)
  t634 = extract<63:56>(v7543)
  t635 = extract<55:48>(v7543)
  t636 = extract<47:40>(v7543)
  t637 = extract<39:32>(v7543)
  t638 = extract<31:24>(v7543)
  t639 = extract<23:16>(v7543)
  t640 = extract<15:8>(v7543)
  t641 = extract<63:56>(v7632)
  t642 = extract<55:48>(v7632)
  t643 = extract<47:40>(v7632)
  t644 = extract<39:32>(v7632)
  t645 = extract<31:24>(v7632)
  t646 = extract<23:16>(v7632)
  t647 = extract<15:8>(v7632)
  t648 = extract<63:56>(v7898)
  t649 = extract<55:48>(v7898)
  t650 = extract<47:40>(v7898)
  t651 = extract<39:32>(v7898)
  t652 = extract<31:24>(v7898)
  t653 = extract<23:16>(v7898)
  t654 = extract<15:8>(v7898)
  t655 = extract<63:56>(v7906)
  t656 = extract<55:48>(v7906)
  t657 = extract<47:40>(v7906)
  t658 = extract<39:32>(v7906)
  t659 = extract<31:24>(v7906)
  t660 = extract<23:16>(v7906)
  t661 = extract<15:8>(v7906)
  t662 = extract<63:56>(v7938)
  t663 = extract<55:48>(v7938)
  t664 = extract<47:40>(v7938)
  t665 = extract<39:32>(v7938)
  t666 = extract<31:24>(v7938)
  t667 = extract<23:16>(v7938)
  t668 = extract<15:8>(v7938)
  t669 = extract<63:56>(v7936)
  t670 = extract<55:48>(v7936)
  t671 = extract<47:40>(v7936)
  t672 = extract<39:32>(v7936)
  t673 = extract<31:24>(v7936)
  t674 = extract<23:16>(v7936)
  t675 = extract<15:8>(v7936)
  t676 = extract<63:56>(v7942)
  t677 = extract<55:48>(v7942)
  t678 = extract<47:40>(v7942)
  t679 = extract<39:32>(v7942)
  t680 = extract<31:24>(v7942)
  t681 = extract<23:16>(v7942)
  t682 = extract<15:8>(v7942)
  t683 = extract<7:0>(v8116)
  t684 = (0x2 * extract<7:0>(v8116))
  t685 = (0x3 * extract<7:0>(v8116))
  t686 = (0x4 * extract<7:0>(v8116))
  t687 = (0x5 * extract<7:0>(v8116))
  t688 = (0x6 * extract<7:0>(v8116))
  t689 = (0x7 * extract<7:0>(v8116))
  t690 = (0x8 * extract<7:0>(v8116))
  t691 = (0x9 * extract<7:0>(v8116))
  t692 = (0xa * extract<7:0>(v8116))
  t693 = (0xb * extract<7:0>(v8116))
  t694 = (0xc * extract<7:0>(v8116))
  t695 = (0xd * extract<7:0>(v8116))
  t696 = (0xe * extract<7:0>(v8116))
  t697 = (0xf * extract<7:0>(v8116))
  t698 = (0x10 * extract<7:0>(v8116))
  t699 = (0x11 * extract<7:0>(v8116))
  t700 = (0x12 * extract<7:0>(v8116))
  t701 = (0x13 * extract<7:0>(v8116))
  t702 = (0x14 * extract<7:0>(v8116))
  t703 = (0x15 * extract<7:0>(v8116))
  t704 = (0x16 * extract<7:0>(v8116))
  t705 = (0x17 * extract<7:0>(v8116))
  t706 = (0x18 * extract<7:0>(v8116))
  t707 = (0x19 * extract<7:0>(v8116))
  t708 = (0x1a * extract<7:0>(v8116))
  t709 = (0x1b * extract<7:0>(v8116))
  t710 = (0x1c * extract<7:0>(v8116))
  t711 = (0x1d * extract<7:0>(v8116))
  t712 = (0x1e * extract<7:0>(v8116))
  t713 = (0x1f * extract<7:0>(v8116))
  t714 = (0x20 * extract<7:0>(v8116))
  t715 = (0x21 * extract<7:0>(v8116))
  t716 = (0x22 * extract<7:0>(v8116))
  t717 = (0x23 * extract<7:0>(v8116))
  t718 = (0x24 * extract<7:0>(v8116))
  t719 = (0x25 * extract<7:0>(v8116))
  t720 = (0x26 * extract<7:0>(v8116))
  t721 = (0x27 * extract<7:0>(v8116))
  t722 = (0x28 * extract<7:0>(v8116))
  t723 = (0x29 * extract<7:0>(v8116))
  t724 = (0x2a * extract<7:0>(v8116))
  t725 = (0x2b * extract<7:0>(v8116))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401ab916: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c266b1: mov rax, r12
    rax = v2673;

    // 0x141c266b4: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141c266c1: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x141c266d1: mov r12, qword ptr [r12 + 0xf0]
    r12 = v2406;

    // 0x141c266d9: mov rdx, qword ptr [rax + 0x198]
    rdx = v2731;

    // 0x141c266e0: mov rbp, rax
    rbp = v2790;

    // 0x141c26738: imul rsi, r9
    rsi = v2896;

    // 0x141c26787: imul rax, rdi
    rax = v2984;

    // 0x141c2679f: mov rbx, r8
    rbx = v3013;

    // 0x141c267d1: add rsi, r8
    rsi = v3075;

    // 0x141c267fe: imul rax, r9
    rax = v3119;

    // 0x141c26822: imul rcx, rdi
    rcx = v3158;

    // 0x141c2685d: add r11, r10
    r11 = v3227;

    // 0x141c2686a: mov r10, r12
    r10 = v2818;

    // 0x141c2686d: xor r10, rax
    r10 = v3243;

    // 0x141c26874: mov rcx, r10
    rcx = v3254;

    // 0x141c2687b: mov r8, r10
    r8 = v3254;

    // 0x141c2688f: mov r14, r12
    r14 = v2818;

    // 0x141c26892: xor r14, rbx
    r14 = v3283;

    // 0x141c26899: mov rcx, r14
    rcx = v3294;

    // 0x141c268a0: mov r15, r14
    r15 = v3294;

    // 0x141c268c2: mov r10, r12
    r10 = v2818;

    // 0x141c268c5: xor r10, rax
    r10 = v3345;

    // 0x141c268cc: mov rcx, r10
    rcx = v3356;

    // 0x141c268d3: mov rbx, r10
    rbx = v3356;

    // 0x141c268da: shr rbx, cl
    rbx = v3371;

    // 0x141c268f1: mov r10, r12
    r10 = v2818;

    // 0x141c268f4: mov r13, r12
    r13 = v2818;

    // 0x141c268fc: xor r10, rax
    r10 = v3403;

    // 0x141c26903: mov rcx, r10
    rcx = v3427;

    // 0x141c2690a: mov r14, r10
    r14 = v3427;

    // 0x141c26962: mov r14, r13
    r14 = v3407;

    // 0x141c26965: xor r14, r10
    r14 = v3536;

    // 0x141c2696c: mov rcx, r14
    rcx = v3547;

    // 0x141c26973: mov r15, r14
    r15 = v3547;

    // 0x141c2699e: mov r13, rcx
    r13 = v3608;

    // 0x141c269a6: mov rax, qword ptr [rbp + 0x88]
    rax = v2058;

    // 0x141c269b7: mov r10, rax
    r10 = v3628;

    // 0x141c269ba: xor r10, rbx
    r10 = t1;

    // 0x141c269bd: imul r10, rbx
    r10 = t2;

    // 0x141c269c1: mov rcx, r10
    rcx = v3641;

    // 0x141c269c4: shr rcx, 0x3c
    rcx = t3;

    // 0x141c269c8: mov r8, r10
    r8 = v3641;

    // 0x141c269cb: shr r8, 0x20
    r8 = t4;

    // 0x141c269cf: shr r8, cl
    r8 = t5;

    // 0x141c269d2: xor r8, r10
    r8 = t6;

    // 0x141c269df: mov r15, rax
    r15 = v3628;

    // 0x141c269e2: xor r15, r14
    r15 = t7;

    // 0x141c269e5: imul r15, r14
    r15 = t8;

    // 0x141c269e9: mov rcx, r15
    rcx = v3688;

    // 0x141c269ec: shr rcx, 0x3c
    rcx = t9;

    // 0x141c269f0: mov r10, r15
    r10 = v3688;

    // 0x141c269f3: shr r10, 0x20
    r10 = t10;

    // 0x141c269f7: shr r10, cl
    r10 = t11;

    // 0x141c269fa: imul r8, rbx
    r8 = t12;

    // 0x141c269fe: xor r10, r15
    r10 = t13;

    // 0x141c26a01: imul r10, r14
    r10 = t14;

    // 0x141c26a05: xor r8, r10
    r8 = t15;

    // 0x141c26a12: mov r14, rax
    r14 = v3628;

    // 0x141c26a15: mov rbp, rax
    rbp = v3628;

    // 0x141c26a18: xor r14, rbx
    r14 = t16;

    // 0x141c26a1b: imul r14, rbx
    r14 = t17;

    // 0x141c26a1f: mov rcx, r14
    rcx = v3752;

    // 0x141c26a22: shr rcx, 0x3c
    rcx = t18;

    // 0x141c26a26: mov r15, r14
    r15 = v3752;

    // 0x141c26a29: shr r15, 0x20
    r15 = t19;

    // 0x141c26a2d: shr r15, cl
    r15 = t20;

    // 0x141c26a3a: xor rax, r8
    rax = t21;

    // 0x141c26a45: xor r15, r14
    r15 = t22;

    // 0x141c26a48: imul r15, rbx
    r15 = t23;

    // 0x141c26a4c: xor r15, r10
    r15 = t24;

    // 0x141c26a59: xor rcx, r15
    rcx = t25;

    // 0x141c26a5c: mov r15, rcx
    r15 = v3821;

    // 0x141c26a71: mov rbx, rbp
    rbx = v3743;

    // 0x141c26a7c: xor rbx, r8
    rbx = t26;

    // 0x141c26a7f: imul rbx, r8
    rbx = t27;

    // 0x141c26a83: mov rcx, rbx
    rcx = v3863;

    // 0x141c26a86: shr rcx, 0x3c
    rcx = t28;

    // 0x141c26a8a: mov r14, rbx
    r14 = v3863;

    // 0x141c26a8d: shr r14, 0x20
    r14 = t29;

    // 0x141c26a91: shr r14, cl
    r14 = t30;

    // 0x141c26a94: xor r14, rbx
    r14 = t31;

    // 0x141c26a97: imul r14, r8
    r14 = t32;

    // 0x141c26a9b: xor r14, r10
    r14 = t33;

    // 0x141c26aa8: xor rcx, r14
    rcx = t34;

    // 0x141c26aab: mov r14, rcx
    r14 = v3912;

    // 0x141c26ac9: sub r8, r12
    r8 = v3945;

    // 0x141c26ad4: imul r8, rcx
    r8 = v3947;

    // 0x141c26ad8: mov rcx, r15
    rcx = v3828;

    // 0x141c26adb: or rcx, rax
    rcx = t35;

    // 0x141c26ae0: or rcx, r14
    rcx = t36;

    // 0x141c26ae3: sete bl
    rbx = t37;

    // 0x141c26ae6: mov r13, rbx
    r13 = v3995;

    // 0x141c26af3: mov r14, rbp
    r14 = v3743;

    // 0x141c26af6: xor r14, rbx
    r14 = t38;

    // 0x141c26af9: imul r14, rbx
    r14 = t39;

    // 0x141c26afd: mov rcx, r14
    rcx = v4010;

    // 0x141c26b00: shr rcx, 0x3c
    rcx = t40;

    // 0x141c26b04: mov r15, r14
    r15 = v4010;

    // 0x141c26b07: shr r15, 0x20
    r15 = t41;

    // 0x141c26b0b: shr r15, cl
    r15 = t42;

    // 0x141c26b0e: and r13d, r9d
    r13 = t43;

    // 0x141c26b16: xor r15, r14
    r15 = t44;

    // 0x141c26b19: imul r15, rbx
    r15 = t45;

    // 0x141c26b1d: xor r15, r10
    r15 = t46;

    // 0x141c26b20: add r8, r12
    r8 = v3968;

    // 0x141c26b23: sub r15, r8
    r15 = t47;

    // 0x141c26b30: add rbp, r15
    rbp = t48;

    // 0x141c26b33: imul rbp, r13
    rbp = t49;

    // 0x141c26b37: add rbp, r8
    rbp = t50;

    // 0x141c26b3a: mov r12, qword ptr [rsp + 0x50]
    r12 = v2790;

    // 0x141c26b3f: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141c26b51: mov r9, rcx
    r9 = v4116;

    // 0x141c26b54: mov r15, rcx
    r15 = v4116;

    // 0x141c26b57: xor r9, r8
    r9 = t51;

    // 0x141c26b5a: imul r9, r8
    r9 = t52;

    // 0x141c26b5e: mov rcx, r9
    rcx = v4131;

    // 0x141c26b61: shr rcx, 0x3c
    rcx = t53;

    // 0x141c26b65: mov rbx, r9
    rbx = v4131;

    // 0x141c26b68: shr rbx, 0x20
    rbx = t54;

    // 0x141c26b6c: shr rbx, cl
    rbx = t55;

    // 0x141c26b79: mov r14, r15
    r14 = v4122;

    // 0x141c26b7c: mov r13, r15
    r13 = v4122;

    // 0x141c26b7f: xor r14, r10
    r14 = t56;

    // 0x141c26b82: imul r14, r10
    r14 = t57;

    // 0x141c26b86: mov rcx, r14
    rcx = v4173;

    // 0x141c26b89: shr rcx, 0x3c
    rcx = t58;

    // 0x141c26b8d: mov r15, r14
    r15 = v4173;

    // 0x141c26b90: shr r15, 0x20
    r15 = t59;

    // 0x141c26b94: shr r15, cl
    r15 = t60;

    // 0x141c26b97: xor rbx, r9
    rbx = t61;

    // 0x141c26b9a: imul rbx, r8
    rbx = t62;

    // 0x141c26b9e: xor r15, r14
    r15 = t63;

    // 0x141c26ba1: imul r15, r10
    r15 = t64;

    // 0x141c26ba5: xor r15, rbx
    r15 = t65;

    // 0x141c26bb2: xor r8, r15
    r8 = t66;

    // 0x141c26bbf: mov r15, r13
    r15 = v4164;

    // 0x141c26bc2: mov r10, r13
    r10 = v4164;

    // 0x141c26bc5: xor r10, r9
    r10 = t67;

    // 0x141c26bc8: imul r10, r9
    r10 = t68;

    // 0x141c26bcc: mov rcx, r10
    rcx = v4253;

    // 0x141c26bcf: shr rcx, 0x3c
    rcx = t69;

    // 0x141c26bd3: mov r14, r10
    r14 = v4253;

    // 0x141c26bd6: shr r14, 0x20
    r14 = t70;

    // 0x141c26bda: shr r14, cl
    r14 = t71;

    // 0x141c26bdd: xor r14, r10
    r14 = t72;

    // 0x141c26be0: imul r14, r9
    r14 = t73;

    // 0x141c26be4: xor r14, rbx
    r14 = t74;

    // 0x141c26bf1: xor rcx, r14
    rcx = t75;

    // 0x141c26c04: sub r13, rbp
    r13 = t76;

    // 0x141c26c10: imul r13, r9
    r13 = v4320;

    // 0x141c26c14: or rcx, r8
    rcx = t77;

    // 0x141c26c17: sete r8b
    r8 = t78;

    // 0x141c26c25: mov r10, r15
    r10 = v4242;

    // 0x141c26c2d: xor r10, r9
    r10 = t79;

    // 0x141c26c30: imul r10, r9
    r10 = t80;

    // 0x141c26c34: mov rcx, r10
    rcx = v4376;

    // 0x141c26c37: shr rcx, 0x3c
    rcx = t81;

    // 0x141c26c3b: mov r14, r10
    r14 = v4376;

    // 0x141c26c3e: shr r14, 0x20
    r14 = t82;

    // 0x141c26c42: shr r14, cl
    r14 = t83;

    // 0x141c26c45: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141c26c4e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141c26c58: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141c26c72: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141c26c82: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141c26c92: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141c26cb0: and r8b, dil
    r8 = t84;

    // 0x141c26cb3: xor r14, r10
    r14 = t85;

    // 0x141c26cb6: imul r14, r9
    r14 = t86;

    // 0x141c26cba: xor r14, rbx
    r14 = t87;

    // 0x141c26ccf: sete sil
    rsi = t88;

    // 0x141c26cd3: movzx ecx, r8b
    rcx = t89;

    // 0x141c26cd7: and esi, ecx
    rsi = t90;

    // 0x141c26cd9: mov r14, rsi
    r14 = v4553;

    // 0x141c26ceb: xor r15, rsi
    r15 = t91;

    // 0x141c26cee: imul r15, rsi
    r15 = t92;

    // 0x141c26cf2: mov rcx, r15
    rcx = v4582;

    // 0x141c26cf5: shr rcx, 0x3c
    rcx = t93;

    // 0x141c26cf9: mov r8, r15
    r8 = v4582;

    // 0x141c26cfc: shr r8, 0x20
    r8 = t94;

    // 0x141c26d00: shr r8, cl
    r8 = t95;

    // 0x141c26d03: xor r8, r15
    r8 = t96;

    // 0x141c26d06: imul r8, rsi
    r8 = t97;

    // 0x141c26d0a: xor r8, rbx
    r8 = t98;

    // 0x141c26d15: mov rcx, r8
    rcx = v4622;

    // 0x141c26d18: sub rcx, rbp
    rcx = t99;

    // 0x141c26d1b: sub rcx, r13
    rcx = t100;

    // 0x141c26d28: add rsi, rcx
    rsi = t101;

    // 0x141c26d35: mov rax, qword ptr [rsp + 0x40]
    rax = v2818;

    // 0x141c26d3a: mov rdi, rax
    rdi = v4670;

    // 0x141c26d3d: xor rdi, r9
    rdi = v4668;

    // 0x141c26d44: mov rcx, rdi
    rcx = v4681;

    // 0x141c26d4b: mov r8, rdi
    r8 = v4681;

    // 0x141c26d62: mov r11, rax
    r11 = v4670;

    // 0x141c26d65: xor r11, r10
    r11 = v4717;

    // 0x141c26d6c: mov rcx, r11
    rcx = v4728;

    // 0x141c26d73: mov rdi, r11
    rdi = v4728;

    // 0x141c26d95: mov r10, rax
    r10 = v4670;

    // 0x141c26d98: xor r10, r9
    r10 = v4779;

    // 0x141c26d9f: mov rcx, r10
    rcx = v4790;

    // 0x141c26da6: mov r11, r10
    r11 = v4790;

    // 0x141c26dd4: imul rsi, r14
    rsi = t102;

    // 0x141c26dd8: mov r12, rdx
    r12 = v2820;

    // 0x141c26df0: mov r15, qword ptr [rsp + 0x18]
    r15 = v3015;

    // 0x141c26df8: lea r14, [rsi + r13]
    r14 = t103;

    // 0x141c26dfc: add r14, rbp
    r14 = t104;

    // 0x141c26e09: sub r9, r14
    r9 = t105;

    // 0x141c26e28: mov r10, rax
    r10 = v4670;

    // 0x141c26e2b: xor r10, r8
    r10 = v4942;

    // 0x141c26e32: mov rcx, r10
    rcx = v4953;

    // 0x141c26e39: mov r11, r10
    r11 = v4953;

    // 0x141c26e62: mov r11, rdx
    r11 = v5024;

    // 0x141c26e6f: xor rax, rdx
    rax = v5028;

    // 0x141c26e76: mov rcx, rax
    rcx = v5037;

    // 0x141c26e7d: mov r10, rax
    r10 = v5037;

    // 0x141c26ea4: mov rcx, r10
    rcx = v5097;

    // 0x141c26ea7: sub rcx, rbp
    rcx = t106;

    // 0x141c26eaa: sub rcx, r13
    rcx = t107;

    // 0x141c26ead: sub rcx, rsi
    rcx = t108;

    // 0x141c26eb0: sub rcx, r9
    rcx = v5133;

    // 0x141c26ebd: add rax, rcx
    rax = t109;

    // 0x141c26ec0: add r14, qword ptr [rsp + 0x68]
    r14 = t110;

    // 0x141c26ec5: add r14, r9
    r14 = v5159;

    // 0x141c26ecc: add r14, rax
    r14 = v5167;

    // 0x141c26ed7: mov r14, qword ptr [rsp + 0x88]
    r14 = v3743;

    // 0x141c26edf: mov eax, r14d
    rax = t111;

    // 0x141c26ee2: and eax, 0x420d797
    rax = t112;

    // 0x141c26ee7: add eax, eax
    rax = t113;

    // 0x141c26eee: lea ebx, [r14 + rdi]
    rbx = t114;

    // 0x141c26ef7: and ebx, ecx
    rbx = t115;

    // 0x141c26ef9: neg eax
    rax = t116;

    // 0x141c26efb: lea edx, [r14 + rax]
    rdx = t117;

    // 0x141c26eff: add edx, 0x1420d797
    rdx = t118;

    // 0x141c26f05: and edx, ecx
    rdx = t119;

    // 0x141c26f07: mov r15, r14
    r15 = v5198;

    // 0x141c26f0a: shr r15, 0x1d
    r15 = t120;

    // 0x141c26f0e: mov rax, r14
    rax = v5198;

    // 0x141c26f11: shr rax, 0x1c
    rax = t121;

    // 0x141c26f15: and eax, 0x899ab0f
    rax = t122;

    // 0x141c26f1e: setb sil
    rsi = t123;

    // 0x141c26f26: seta dil
    rdi = t124;

    // 0x141c26f2a: lea r9d, [rsi + r15]
    r9 = t125;

    // 0x141c26f34: lea r8d, [r9 + r10]
    r8 = t126;

    // 0x141c26f38: mov ebx, r8d
    rbx = t126;

    // 0x141c26f3b: and ebx, ecx
    rbx = t127;

    // 0x141c26f3d: sub r8d, eax
    r8 = t128;

    // 0x141c26f40: sub r8d, edi
    r8 = t129;

    // 0x141c26f43: and ecx, r8d
    rcx = t130;

    // 0x141c26f46: shl r8, 0x1d
    r8 = t131;

    // 0x141c26f4a: or rdx, r8
    rdx = t132;

    // 0x141c26f4d: mov r8, r14
    r8 = v5198;

    // 0x141c26f50: shr r8, 0x3a
    r8 = t133;

    // 0x141c26f54: mov r11, r14
    r11 = v5198;

    // 0x141c26f57: shr r11, 0x39
    r11 = t134;

    // 0x141c26f5b: and r11b, 0x1f
    r11 = t135;

    // 0x141c26f62: setb r10b
    r10 = t136;

    // 0x141c26f6d: sete r9b
    r9 = t137;

    // 0x141c26f71: and sil, r9b
    rsi = t138;

    // 0x141c26f74: or sil, r10b
    rsi = t139;

    // 0x141c26f77: add eax, edi
    rax = t140;

    // 0x141c26f79: neg eax
    rax = t141;

    // 0x141c26f80: sete al
    rax = t142;

    // 0x141c26f83: and dil, al
    rdi = t143;

    // 0x141c26f88: seta al
    rax = t144;

    // 0x141c26f8b: or al, dil
    rax = t145;

    // 0x141c26f8e: add al, r11b
    rax = t146;

    // 0x141c26f91: add sil, r8b
    rsi = t147;

    // 0x141c26f9e: and r9, rdx
    r9 = t148;

    // 0x141c26fa1: sub sil, al
    rsi = t149;

    // 0x141c26fa4: add sil, 0xf
    rsi = t150;

    // 0x141c26fa8: movzx eax, sil
    rax = t151;

    // 0x141c26fac: shl rax, 0x3a
    rax = t152;

    // 0x141c26fb0: or r9, rax
    r9 = t153;

    // 0x141c26fb3: mov rdx, qword ptr [rsp + 0x10]
    rdx = v4040;

    // 0x141c26fb8: or rdx, qword ptr [rsp + 0x20]
    rdx = t154;

    // 0x141c26fcc: and rax, r14
    rax = t155;

    // 0x141c26fcf: add rax, rax
    rax = t156;

    // 0x141c26fdc: lea r8, [r14 + rcx]
    r8 = t157;

    // 0x141c26fe0: mov rsi, r8
    rsi = v5589;

    // 0x141c26fe3: sub r8, rax
    r8 = t158;

    // 0x141c26fe6: mov rbp, qword ptr [rsp + 8]
    rbp = v4418;

    // 0x141c26feb: sub rbp, r9
    rbp = t159;

    // 0x141c26fee: mov rax, rbp
    rax = v5603;

    // 0x141c26ff1: mov r13, rbp
    r13 = v5603;

    // 0x141c26ffa: add r9, rax
    r9 = v5543;

    // 0x141c27007: and rsi, r10
    rsi = t160;

    // 0x141c2700a: mov rdi, r14
    rdi = v5198;

    // 0x141c2700d: shr rdi, 0x25
    rdi = t161;

    // 0x141c27011: mov rbp, r14
    rbp = v5198;

    // 0x141c27014: shr rbp, 0x24
    rbp = t162;

    // 0x141c27018: mov ebx, ebp
    rbx = t163;

    // 0x141c2701a: and ebx, 0x3325ee3
    rbx = t164;

    // 0x141c27023: adc edi, 0
    rdi = t165;

    // 0x141c27026: and r8, r10
    r8 = t166;

    // 0x141c2702c: sbb edi, ebx
    rdi = t167;

    // 0x141c2702e: add edi, 0x5992f71
    rdi = t168;

    // 0x141c27034: shl rdi, 0x25
    rdi = t169;

    // 0x141c27038: sub r8, r9
    r8 = t170;

    // 0x141c2703b: add r8, rdi
    r8 = t171;

    // 0x141c2703e: imul r8, rdx
    r8 = t172;

    // 0x141c27042: add rax, r8
    rax = v5738;

    // 0x141c27045: sub r13, rax
    r13 = t173;

    // 0x141c2705a: mov rax, qword ptr [rsp + 0x70]
    rax = v2792;

    // 0x141c27068: sub r11, r9
    r11 = t174;

    // 0x141c2706b: sub r11, r8
    r11 = t175;

    // 0x141c27078: add r11, rax
    r11 = t176;

    // 0x141c2707b: imul r11, qword ptr [rsp + 0x38]
    r11 = v5811;

    // 0x141c27081: lea r10, [r9 + r8]
    r10 = t177;

    // 0x141c27085: add r10, r11
    r10 = t178;

    // 0x141c27088: mov rbx, r13
    rbx = v5750;

    // 0x141c2708b: sub rbx, r11
    rbx = t179;

    // 0x141c27093: imul rbx, qword ptr [rsp + 0x30]
    rbx = t180;

    // 0x141c27099: add r10, rbx
    r10 = t181;

    // 0x141c2709c: mov eax, r14d
    rax = t182;

    // 0x141c2709f: and eax, 0xce1d6ae
    rax = t183;

    // 0x141c270a4: add eax, eax
    rax = t184;

    // 0x141c270ac: lea ecx, [r14 + r13]
    rcx = t185;

    // 0x141c270b5: and ecx, esi
    rcx = t186;

    // 0x141c270b7: neg eax
    rax = t187;

    // 0x141c270b9: lea edi, [r14 + rax]
    rdi = t188;

    // 0x141c270bd: add edi, 0x2ce1d6ae
    rdi = t189;

    // 0x141c270c3: and edi, esi
    rdi = t190;

    // 0x141c270c5: mov r12, r14
    r12 = v5198;

    // 0x141c270c8: shr r12, 0x1e
    r12 = t191;

    // 0x141c270cc: and r15d, 0x190f2d3f
    r15 = t192;

    // 0x141c270d8: setb dl
    rdx = t193;

    // 0x141c270df: seta al
    rax = t194;

    // 0x141c270e2: add r12d, edx
    r12 = t195;

    // 0x141c270ea: lea r13d, [r12 + rcx]
    r13 = t196;

    // 0x141c270ee: mov ecx, r13d
    rcx = t196;

    // 0x141c270f1: and ecx, esi
    rcx = t197;

    // 0x141c270f3: sub r13d, r15d
    r13 = t198;

    // 0x141c270f6: sub r13d, eax
    r13 = t199;

    // 0x141c270f9: and esi, r13d
    rsi = t200;

    // 0x141c270fc: shl r13, 0x1e
    r13 = t201;

    // 0x141c27100: or rdi, r13
    rdi = t202;

    // 0x141c27103: mov r13, r14
    r13 = v5198;

    // 0x141c27106: shr r13, 0x3c
    r13 = t203;

    // 0x141c27111: sete r12b
    r12 = t204;

    // 0x141c27115: and dl, r12b
    rdx = t205;

    // 0x141c27121: setb r12b
    r12 = t206;

    // 0x141c27125: or r12b, dl
    r12 = t207;

    // 0x141c27128: add r12b, r13b
    r12 = t208;

    // 0x141c2712d: seta cl
    rcx = t209;

    // 0x141c27130: add r15d, eax
    r15 = t210;

    // 0x141c27133: neg r15d
    r15 = t211;

    // 0x141c2713d: sete dl
    rdx = t212;

    // 0x141c27140: and al, dl
    rax = t213;

    // 0x141c27142: or al, cl
    rax = t214;

    // 0x141c27144: sub r12b, al
    r12 = t215;

    // 0x141c27151: and rax, rdi
    rax = t216;

    // 0x141c27154: sub rax, r9
    rax = t217;

    // 0x141c27157: movzx ecx, r12b
    rcx = t218;

    // 0x141c2715b: shl rcx, 0x3c
    rcx = t219;

    // 0x141c2715f: add rax, rcx
    rax = t220;

    // 0x141c27162: sub rax, r8
    rax = t221;

    // 0x141c27165: sub rax, r11
    rax = t222;

    // 0x141c27168: sub rax, rbx
    rax = t223;

    // 0x141c2716b: mov rcx, qword ptr [rsp + 8]
    rcx = v5835;

    // 0x141c27170: sub rcx, rbx
    rcx = t224;

    // 0x141c27173: mov r8, qword ptr [rsp + 0x48]
    r8 = v4916;

    // 0x141c2717c: add r10, rax
    r10 = v5858;

    // 0x141c2717f: sub rcx, rax
    rcx = v6218;

    // 0x141c27182: mov r9, qword ptr [rsp + 0x18]
    r9 = v5068;

    // 0x141c2718b: add rcx, r10
    rcx = v6232;

    // 0x141c27193: mov r13, qword ptr [rsp + 0x40]
    r13 = v2818;

    // 0x141c27198: mov rsi, r13
    rsi = v6273;

    // 0x141c271a9: mov rax, rsi
    rax = v6277;

    // 0x141c271af: mov rcx, rax
    rcx = v6288;

    // 0x141c271df: add rax, rcx
    rax = v6293;

    // 0x141c271ee: add rcx, rax
    rcx = v6364;

    // 0x141c271fe: add rsi, rsi
    rsi = v6376;

    // 0x141c27201: mov rdi, rcx
    rdi = v6366;

    // 0x141c27204: sub rcx, rsi
    rcx = v6366;

    // 0x141c2720a: mov rsi, rax
    rsi = v6348;

    // 0x141c27213: mov rdx, rax
    rdx = v6348;

    // 0x141c27247: mov r11, qword ptr [rsp + 0x98]
    r11 = v4431;

    // 0x141c2724f: sub rcx, r11
    rcx = t225;

    // 0x141c27252: add rcx, rsi
    rcx = t226;

    // 0x141c2725f: mov rsi, r14
    rsi = v5198;

    // 0x141c27262: and rsi, rdx
    rsi = t227;

    // 0x141c27265: add rsi, rsi
    rsi = t228;

    // 0x141c27268: lea rax, [r14 + rdx]
    rax = t229;

    // 0x141c2726c: mov rdi, rax
    rdi = v6547;

    // 0x141c2726f: sub rax, rsi
    rax = t230;

    // 0x141c27272: mov rbx, qword ptr [rsp + 0x10]
    rbx = v5552;

    // 0x141c27277: imul rcx, rbx
    rcx = t231;

    // 0x141c27285: and rdi, rsi
    rdi = t232;

    // 0x141c27288: shr r14, 0x23
    r14 = t233;

    // 0x141c2728c: and r14d, 0x539dff2
    r14 = t234;

    // 0x141c27293: and rax, rsi
    rax = t235;

    // 0x141c2729b: seta sil
    rsi = t236;

    // 0x141c2729f: or esi, r14d
    rsi = t237;

    // 0x141c272a5: adc ebp, 0
    rbp = t238;

    // 0x141c272a8: sub ebp, esi
    rbp = t239;

    // 0x141c272aa: add ebp, 0x29ceff9
    rbp = t240;

    // 0x141c272b0: shl rbp, 0x24
    rbp = t241;

    // 0x141c272b4: mov rdx, r11
    rdx = v6510;

    // 0x141c272b7: sub rax, r11
    rax = t242;

    // 0x141c272ba: add rax, rbp
    rax = t243;

    // 0x141c272bd: sub rax, rcx
    rax = t244;

    // 0x141c272c0: mov r11, qword ptr [rsp + 0x38]
    r11 = v4328;

    // 0x141c272c5: imul rax, r11
    rax = v6681;

    // 0x141c272c9: add rax, rcx
    rax = t245;

    // 0x141c272cc: add rdx, rax
    rdx = t246;

    // 0x141c272cf: mov rsi, rdx
    rsi = v6703;

    // 0x141c272d2: mov r10, r9
    r10 = v6248;

    // 0x141c272d5: or r10, r8
    r10 = v6226;

    // 0x141c272d8: mov rdx, r10
    rdx = v6715;

    // 0x141c272db: mov rcx, qword ptr [rsp + 0x30]
    rcx = v4553;

    // 0x141c272e0: or rdx, rcx
    rdx = v6724;

    // 0x141c272e3: neg rax
    rax = t247;

    // 0x141c272e6: imul rax, rdx
    rax = t248;

    // 0x141c272ea: add rax, rsi
    rax = t249;

    // 0x141c272ed: mov r14, qword ptr [rsp + 0x70]
    r14 = v2792;

    // 0x141c272f2: mov rdx, qword ptr [rsp + 0xa0]
    rdx = v4444;

    // 0x141c27319: or rdi, qword ptr [rsp + 0x28]
    rdi = v2925;

    // 0x141c2731e: or rdi, rcx
    rdi = v6724;

    // 0x141c27321: or rdi, r10
    rdi = v6801;

    // 0x141c27324: imul rdi, rsi
    rdi = t250;

    // 0x141c27328: mov rbp, qword ptr [rsp + 0x20]
    rbp = v5780;

    // 0x141c2733a: add rbp, rdi
    rbp = t251;

    // 0x141c27340: mov r8, qword ptr [rsp + 0xa8]
    r8 = v4457;

    // 0x141c27348: sub r8, rsi
    r8 = v6841;

    // 0x141c2734b: or r10, r11
    r10 = v6689;

    // 0x141c2734e: mov rdi, rbx
    rdi = v6559;

    // 0x141c27351: mov r15, qword ptr [rsp + 0x60]
    r15 = v3608;

    // 0x141c27356: or rdi, r15
    rdi = v6858;

    // 0x141c27359: or rdi, r10
    rdi = t252;

    // 0x141c2735c: or rdi, rcx
    rdi = t253;

    // 0x141c2735f: mov rbx, rcx
    rbx = v6724;

    // 0x141c27362: imul rdi, r8
    rdi = t254;

    // 0x141c27366: add rdi, rsi
    rdi = v6885;

    // 0x141c2737b: mov r8, qword ptr [rsp + 0x58]
    r8 = v4242;

    // 0x141c27380: sub r8, r14
    r8 = t255;

    // 0x141c27383: sub r8, rsi
    r8 = t256;

    // 0x141c27390: add r9, r8
    r9 = t257;

    // 0x141c27393: mov r8, qword ptr [rsp + 0xc8]
    r8 = v3912;

    // 0x141c2739b: or r8, qword ptr [rsp + 0xd0]
    r8 = t258;

    // 0x141c273ab: or r8, qword ptr [rsp + 0xd8]
    r8 = t259;

    // 0x141c273bd: mov r8, qword ptr [rsp + 0x90]
    r8 = v5179;

    // 0x141c273c5: lea rcx, [r12 + r8 + 0x49aff]
    rcx = t260;

    // 0x141c273d2: mov r8, qword ptr [rsp + 0x50]
    r8 = v2790;

    // 0x141c273da: mov rcx, qword ptr [rsp + 8]
    rcx = v6254;

    // 0x141c273f2: setne al
    rax = t261;

    // 0x141c273f5: or al, r11b
    rax = t261;

    // 0x141c273f8: and al, dl
    rax = t262;

    // 0x141c273fa: movzx r11d, al
    r11 = t263;

    // 0x141c273fe: or r11, rbx
    r11 = t264;

    // 0x141c27401: or r11, r10
    r11 = t265;

    // 0x141c27404: imul r11, r9
    r11 = t266;

    // 0x141c2743c: mov rax, r13
    rax = v7117;

    // 0x141c27442: mov rdi, rax
    rdi = v7128;

    // 0x141c27459: mov rax, rcx
    rax = v7093;

    // 0x141c27461: add r11, r9
    r11 = t267;

    // 0x141c27464: mov r13, qword ptr [rsp + 0xb8]
    r13 = v4483;

    // 0x141c2746c: mov rbp, qword ptr [rsp + 0xc0]
    rbp = v4470;

    // 0x141c27474: sub r13, rbp
    r13 = t268;

    // 0x141c27477: mov rsi, r15
    rsi = v6860;

    // 0x141c2747e: add rbp, rsi
    rbp = v7174;

    // 0x141c27481: sub r9, rbp
    r9 = t269;

    // 0x141c27484: imul r9, qword ptr [rsp + 0x10]
    r9 = t270;

    // 0x141c2748a: add rax, rdi
    rax = v7133;

    // 0x141c2749a: lea rcx, [rax + rdi]
    rcx = v7226;

    // 0x141c274a1: add rdi, rdi
    rdi = v7230;

    // 0x141c274a4: mov r10, rcx
    r10 = v7228;

    // 0x141c274a7: sub rcx, rdi
    rcx = v7228;

    // 0x141c274ad: mov rdi, rax
    rdi = v7210;

    // 0x141c274cf: mov rdx, r10
    rdx = v7280;

    // 0x141c274fd: sub rcx, rbp
    rcx = t271;

    // 0x141c27500: sub rcx, r9
    rcx = t272;

    // 0x141c27503: add rcx, rdi
    rcx = t273;

    // 0x141c27506: add rsi, r9
    rsi = v7206;

    // 0x141c27509: sub r13, rsi
    r13 = t274;

    // 0x141c2750c: mov rdx, qword ptr [rsp + 0x58]
    rdx = v4242;

    // 0x141c27511: sub rdx, rbp
    rdx = t275;

    // 0x141c27514: lea rax, [r9 + rbp]
    rax = t276;

    // 0x141c27518: sub rdx, r9
    rdx = t277;

    // 0x141c2751b: mov r11, qword ptr [rsp + 0x38]
    r11 = v4328;

    // 0x141c27520: imul rcx, r11
    rcx = v7407;

    // 0x141c27524: add rax, rcx
    rax = t278;

    // 0x141c27527: sub r13, rcx
    r13 = t279;

    // 0x141c2752a: sub rdx, rcx
    rdx = t280;

    // 0x141c2752d: mov rcx, r13
    rcx = v7465;

    // 0x141c27530: mov rdi, qword ptr [rsp + 0x30]
    rdi = v4553;

    // 0x141c27535: imul rcx, rdi
    rcx = t281;

    // 0x141c27539: add rax, rcx
    rax = t282;

    // 0x141c2753c: sub rdx, rcx
    rdx = t283;

    // 0x141c2753f: sub r13, rcx
    r13 = t284;

    // 0x141c27542: mov r9, qword ptr [rsp + 0x48]
    r9 = v4916;

    // 0x141c2754b: add rax, rdx
    rax = v7489;

    // 0x141c2754e: mov rcx, r13
    rcx = v7505;

    // 0x141c27551: sub rcx, rdx
    rcx = v7527;

    // 0x141c27554: mov r10, qword ptr [rsp + 0x18]
    r10 = v5068;

    // 0x141c2755d: add rcx, rax
    rcx = v7519;

    // 0x141c27567: mov rcx, qword ptr [rsp + 0xe8]
    rcx = v3492;

    // 0x141c2756f: mov rdx, qword ptr [rsp + 0xe0]
    rdx = v4622;

    // 0x141c27577: sub rdx, rcx
    rdx = t285;

    // 0x141c27584: add rax, rdx
    rax = t286;

    // 0x141c27587: imul rax, rdi
    rax = t287;

    // 0x141c2758b: mov rsi, qword ptr [rsp + 0x68]
    rsi = v4405;

    // 0x141c27593: add rcx, rax
    rcx = t288;

    // 0x141c275a0: sub rax, rcx
    rax = t289;

    // 0x141c275a3: mov rdx, rcx
    rdx = v7598;

    // 0x141c275b0: add rcx, rdx
    rcx = t290;

    // 0x141c275b7: add rcx, rax
    rcx = v7620;

    // 0x141c27603: add rcx, rdx
    rcx = v7692;

    // 0x141c27606: imul rcx, qword ptr [rsp + 0x10]
    rcx = t291;

    // 0x141c2760c: sub rdx, rcx
    rdx = t292;

    // 0x141c27619: add rsi, rdx
    rsi = t293;

    // 0x141c2761c: imul rsi, r11
    rsi = v7716;

    // 0x141c27620: sub rdx, rsi
    rdx = t294;

    // 0x141c27623: add r12, rdx
    r12 = t295;

    // 0x141c27626: imul r12, rdi
    r12 = t296;

    // 0x141c2762a: sub rdx, r12
    rdx = t297;

    // 0x141c27637: add rdi, rdx
    rdi = t298;

    // 0x141c2763e: sub rdx, rdi
    rdx = v7748;

    // 0x141c2764b: add r9, rdx
    r9 = t299;

    // 0x141c27652: add rax, qword ptr [rsp + 0xf0]
    rax = v2805;

    // 0x141c2765a: add rax, rcx
    rax = t300;

    // 0x141c2765d: add rax, rsi
    rax = t301;

    // 0x141c27660: add rax, r12
    rax = t302;

    // 0x141c27663: add rax, rdi
    rax = v7816;

    // 0x141c27666: add rax, r9
    rax = v7824;

    // 0x141c27673: add rcx, rax
    rcx = t303;

    // 0x141c27676: add rcx, qword ptr [rsp + 0x28]
    rcx = t304;

    // 0x141c2767b: mov r12, r8
    r12 = v6976;

    // 0x141c27685: pop rbp
    rbp = v2057;

    // 0x1403aea90: mov rsp, r12
    rsp = v7858;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6989;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6745;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6831;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6889;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7164;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7543;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401de679: mov rsi, rcx
    rsi = v7886;

    // 0x1401de686: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x1401de690: mov r10, r8
    r10 = v7892;

    // 0x1401de693: imul r10, r9
    r10 = t305;

    // 0x1401de697: mov rbx, r10
    rbx = v8028;

    // 0x1401de69a: shr rbx, 0x20
    rbx = t306;

    // 0x1401de69e: mov rcx, r10
    rcx = v8028;

    // 0x1401de6a1: shr rcx, 0x3c
    rcx = t307;

    // 0x1401de6a5: shr rbx, cl
    rbx = t308;

    // 0x1401de6a8: xor rbx, r10
    rbx = t309;

    // 0x1401de6ab: imul rbx, r9
    rbx = t310;

    // 0x1401de6af: xor rbx, r8
    rbx = t311;

    // 0x1401de6b5: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x1401de6c8: imul rcx, rbx
    rcx = t312;

    // 0x1401de6d6: xor rdi, r8
    rdi = t313;

    // 0x1401de6d9: xor rdi, rcx
    rdi = t314;

    // 0x1401de6dc: imul rbx, rax
    rbx = t315;

    // 0x1401de6e7: sub rax, rbx
    rax = t316;

    // 0x1401de6ea: mov rcx, rdi
    rcx = v8103;

    // 0x1401de6ed: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t317;
    *(uint8_t*)0x7fff001fee4e = t318;
    *(uint8_t*)0x7fff001fee4d = t319;
    *(uint8_t*)0x7fff001fee4c = t320;
    *(uint8_t*)0x7fff001fee4b = t321;
    *(uint8_t*)0x7fff001fee4a = t322;
    *(uint8_t*)0x7fff001fee49 = t323;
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
    *(uint8_t*)0x7fff001fee77 = t324;
    *(uint8_t*)0x7fff001fee76 = t325;
    *(uint8_t*)0x7fff001fee75 = t326;
    *(uint8_t*)0x7fff001fee74 = t327;
    *(uint8_t*)0x7fff001fee73 = t328;
    *(uint8_t*)0x7fff001fee72 = t329;
    *(uint8_t*)0x7fff001fee71 = t330;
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
    *(uint8_t*)0x7fff001fee97 = t331;
    *(uint8_t*)0x7fff001fee96 = t332;
    *(uint8_t*)0x7fff001fee95 = t333;
    *(uint8_t*)0x7fff001fee94 = t334;
    *(uint8_t*)0x7fff001fee93 = t335;
    *(uint8_t*)0x7fff001fee92 = t336;
    *(uint8_t*)0x7fff001fee91 = t337;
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
    *(uint8_t*)0x7fff001feecf = t338;
    *(uint8_t*)0x7fff001feece = t339;
    *(uint8_t*)0x7fff001feecd = t340;
    *(uint8_t*)0x7fff001feecc = t341;
    *(uint8_t*)0x7fff001feecb = t342;
    *(uint8_t*)0x7fff001feeca = t343;
    *(uint8_t*)0x7fff001feec9 = t344;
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
    *(uint8_t*)0x7fff001fee27 = t345;
    *(uint8_t*)0x7fff001fee26 = t346;
    *(uint8_t*)0x7fff001fee25 = t347;
    *(uint8_t*)0x7fff001fee24 = t348;
    *(uint8_t*)0x7fff001fee23 = t349;
    *(uint8_t*)0x7fff001fee22 = t350;
    *(uint8_t*)0x7fff001fee21 = t351;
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
    *(uint8_t*)0x7fff001fef2f = t352;
    *(uint8_t*)0x7fff001fef2e = t353;
    *(uint8_t*)0x7fff001fef2d = t354;
    *(uint8_t*)0x7fff001fef2c = t355;
    *(uint8_t*)0x7fff001fef2b = t356;
    *(uint8_t*)0x7fff001fef2a = t357;
    *(uint8_t*)0x7fff001fef29 = t358;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t359;
    *(uint8_t*)0x7fff001fef3e = t360;
    *(uint8_t*)0x7fff001fef3d = t361;
    *(uint8_t*)0x7fff001fef3c = t362;
    *(uint8_t*)0x7fff001fef3b = t363;
    *(uint8_t*)0x7fff001fef3a = t364;
    *(uint8_t*)0x7fff001fef39 = t365;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t366;
    *(uint8_t*)0x7fff001fef46 = t367;
    *(uint8_t*)0x7fff001fef45 = t368;
    *(uint8_t*)0x7fff001fef44 = t369;
    *(uint8_t*)0x7fff001fef43 = t370;
    *(uint8_t*)0x7fff001fef42 = t371;
    *(uint8_t*)0x7fff001fef41 = t372;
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
    *(uint8_t*)0x7fff001fef67 = t373;
    *(uint8_t*)0x7fff001fef66 = t374;
    *(uint8_t*)0x7fff001fef65 = t375;
    *(uint8_t*)0x7fff001fef64 = t376;
    *(uint8_t*)0x7fff001fef63 = t377;
    *(uint8_t*)0x7fff001fef62 = t378;
    *(uint8_t*)0x7fff001fef61 = t379;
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
    *(uint8_t*)0x7fff001fef97 = t380;
    *(uint8_t*)0x7fff001fef96 = t381;
    *(uint8_t*)0x7fff001fef95 = t382;
    *(uint8_t*)0x7fff001fef94 = t383;
    *(uint8_t*)0x7fff001fef93 = t384;
    *(uint8_t*)0x7fff001fef92 = t385;
    *(uint8_t*)0x7fff001fef91 = t386;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t387;
    *(uint8_t*)0x7fff001fef9e = t388;
    *(uint8_t*)0x7fff001fef9d = t389;
    *(uint8_t*)0x7fff001fef9c = t390;
    *(uint8_t*)0x7fff001fef9b = t391;
    *(uint8_t*)0x7fff001fef9a = t392;
    *(uint8_t*)0x7fff001fef99 = t393;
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
    *(uint8_t*)0x7fff001fefb7 = t394;
    *(uint8_t*)0x7fff001fefb6 = t395;
    *(uint8_t*)0x7fff001fefb5 = t396;
    *(uint8_t*)0x7fff001fefb4 = t397;
    *(uint8_t*)0x7fff001fefb3 = t398;
    *(uint8_t*)0x7fff001fefb2 = t399;
    *(uint8_t*)0x7fff001fefb1 = t400;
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

    // 0x1403cb29a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401ab927: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401ab938: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c266a9: push rbp
    *(uint8_t*)0x7fff001fee37 = t373;
    *(uint8_t*)0x7fff001fee36 = t374;
    *(uint8_t*)0x7fff001fee35 = t375;
    *(uint8_t*)0x7fff001fee34 = t376;
    *(uint8_t*)0x7fff001fee33 = t377;
    *(uint8_t*)0x7fff001fee32 = t378;
    *(uint8_t*)0x7fff001fee31 = t379;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c266bc: mov qword ptr [rsp + 0x70], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x141c266c9: mov qword ptr [rsp + 0xf0], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x3d;
    *(uint64_t*)0x7fff001fee28 = v2805;

    // 0x141c266e3: mov qword ptr [rsp + 0x50], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2790;

    // 0x141c266ff: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x866d34aa3dcab469;

    // 0x141c26702: setb byte ptr [rsp + 7]
    *(uint8_t*)0x7fff001fed3f = 0x0;

    // 0x141c26714: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x866d34aa3dcab46a;

    // 0x141c26748: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x1fa7a04e96eef23;

    // 0x141c2674f: mov qword ptr [rsp + 0x28], rdi
    *(uint64_t*)0x7fff001fed60 = v2925;

    // 0x141c26760: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x1fa7a04e96eef24;

    // 0x141c26798: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xfefed6d5e0c1104e;

    // 0x141c267c6: mov qword ptr [rsp + 0x18], rbx
    *(uint64_t*)0x7fff001fed50 = v3015;

    // 0x141c268f7: mov qword ptr [rsp + 0x40], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2818;

    // 0x141c2693b: mov qword ptr [rsp + 0xe8], r15
    *(uint8_t*)0x7fff001fee27 = 0x8b;
    *(uint8_t*)0x7fff001fee26 = 0x1c;
    *(uint8_t*)0x7fff001fee25 = 0xa0;
    *(uint8_t*)0x7fff001fee24 = 0x9d;
    *(uint8_t*)0x7fff001fee23 = 0x38;
    *(uint8_t*)0x7fff001fee22 = 0xde;
    *(uint8_t*)0x7fff001fee21 = 0x4;
    *(uint64_t*)0x7fff001fee20 = v3492;

    // 0x141c26991: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2714da083f555cf8;

    // 0x141c269a1: mov qword ptr [rsp + 0x60], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3608;

    // 0x141c26a3d: mov qword ptr [rsp + 0xd8], rax
    *(uint8_t*)0x7fff001fee17 = t401;
    *(uint8_t*)0x7fff001fee16 = t402;
    *(uint8_t*)0x7fff001fee15 = t403;
    *(uint8_t*)0x7fff001fee14 = t404;
    *(uint8_t*)0x7fff001fee13 = t405;
    *(uint8_t*)0x7fff001fee12 = t406;
    *(uint8_t*)0x7fff001fee11 = t407;
    *(uint64_t*)0x7fff001fee10 = v3783;

    // 0x141c26a5f: mov qword ptr [rsp + 0xd0], rcx
    *(uint8_t*)0x7fff001fee0f = t408;
    *(uint8_t*)0x7fff001fee0e = t409;
    *(uint8_t*)0x7fff001fee0d = t410;
    *(uint8_t*)0x7fff001fee0c = t411;
    *(uint8_t*)0x7fff001fee0b = t412;
    *(uint8_t*)0x7fff001fee0a = t413;
    *(uint8_t*)0x7fff001fee09 = t414;
    *(uint64_t*)0x7fff001fee08 = v3821;

    // 0x141c26a74: mov qword ptr [rsp + 0x88], rbp
    *(uint8_t*)0x7fff001fedc7 = t415;
    *(uint8_t*)0x7fff001fedc6 = t416;
    *(uint8_t*)0x7fff001fedc5 = t417;
    *(uint8_t*)0x7fff001fedc4 = t418;
    *(uint8_t*)0x7fff001fedc3 = t419;
    *(uint8_t*)0x7fff001fedc2 = t420;
    *(uint8_t*)0x7fff001fedc1 = t421;
    *(uint64_t*)0x7fff001fedc0 = v3743;

    // 0x141c26aae: mov qword ptr [rsp + 0xc8], rcx
    *(uint8_t*)0x7fff001fee07 = t422;
    *(uint8_t*)0x7fff001fee06 = t423;
    *(uint8_t*)0x7fff001fee05 = t424;
    *(uint8_t*)0x7fff001fee04 = t425;
    *(uint8_t*)0x7fff001fee03 = t426;
    *(uint8_t*)0x7fff001fee02 = t427;
    *(uint8_t*)0x7fff001fee01 = t428;
    *(uint64_t*)0x7fff001fee00 = v3912;

    // 0x141c26acf: mov qword ptr [rsp + 0x20], rcx
    *(uint64_t*)0x7fff001fed58 = v3955;

    // 0x141c26b0e: and r13d, r9d
    *(bytes<0>*)<sym> = t429;

    // 0x141c26b11: mov qword ptr [rsp + 0x10], r13
    *(uint8_t*)0x7fff001fed4f = t430;
    *(uint8_t*)0x7fff001fed4e = t431;
    *(uint8_t*)0x7fff001fed4d = t432;
    *(uint8_t*)0x7fff001fed4c = t433;
    *(uint8_t*)0x7fff001fed4b = t434;
    *(uint8_t*)0x7fff001fed4a = t435;
    *(uint8_t*)0x7fff001fed49 = t436;
    *(uint64_t*)0x7fff001fed48 = v4040;

    // 0x141c26c0b: mov qword ptr [rsp + 0x38], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4328;

    // 0x141c26c28: mov qword ptr [rsp + 0x58], r15
    *(uint8_t*)0x7fff001fed97 = t437;
    *(uint8_t*)0x7fff001fed96 = t438;
    *(uint8_t*)0x7fff001fed95 = t439;
    *(uint8_t*)0x7fff001fed94 = t440;
    *(uint8_t*)0x7fff001fed93 = t441;
    *(uint8_t*)0x7fff001fed92 = t442;
    *(uint8_t*)0x7fff001fed91 = t443;
    *(uint64_t*)0x7fff001fed90 = v4242;

    // 0x141c26c49: mov qword ptr [rsp + 0x68], rcx
    *(uint8_t*)0x7fff001feda7 = 0x7f;
    *(uint8_t*)0x7fff001feda6 = 0x10;
    *(uint8_t*)0x7fff001feda5 = 0xa6;
    *(uint8_t*)0x7fff001feda4 = 0xb6;
    *(uint8_t*)0x7fff001feda3 = 0xe4;
    *(uint8_t*)0x7fff001feda2 = 0x27;
    *(uint8_t*)0x7fff001feda1 = 0x2f;
    *(uint64_t*)0x7fff001feda0 = v4405;

    // 0x141c26c53: mov qword ptr [rsp + 8], rax
    *(uint8_t*)0x7fff001fed47 = t444;
    *(uint8_t*)0x7fff001fed46 = t445;
    *(uint8_t*)0x7fff001fed45 = t446;
    *(uint8_t*)0x7fff001fed44 = t447;
    *(uint8_t*)0x7fff001fed43 = t448;
    *(uint8_t*)0x7fff001fed42 = t449;
    *(uint8_t*)0x7fff001fed41 = t450;
    *(uint64_t*)0x7fff001fed40 = v4418;

    // 0x141c26c5d: mov qword ptr [rsp + 0x98], rcx
    *(uint8_t*)0x7fff001fedd7 = t451;
    *(uint8_t*)0x7fff001fedd6 = t452;
    *(uint8_t*)0x7fff001fedd5 = t453;
    *(uint8_t*)0x7fff001fedd4 = t454;
    *(uint8_t*)0x7fff001fedd3 = t455;
    *(uint8_t*)0x7fff001fedd2 = t456;
    *(uint8_t*)0x7fff001fedd1 = t457;
    *(uint64_t*)0x7fff001fedd0 = v4431;

    // 0x141c26c6a: mov qword ptr [rsp + 0xa0], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v4444;

    // 0x141c26c7a: mov qword ptr [rsp + 0xa8], rcx
    *(uint8_t*)0x7fff001fede7 = t458;
    *(uint8_t*)0x7fff001fede6 = t459;
    *(uint8_t*)0x7fff001fede5 = t460;
    *(uint8_t*)0x7fff001fede4 = t461;
    *(uint8_t*)0x7fff001fede3 = t462;
    *(uint8_t*)0x7fff001fede2 = t463;
    *(uint8_t*)0x7fff001fede1 = t464;
    *(uint64_t*)0x7fff001fede0 = v4457;

    // 0x141c26c8a: mov qword ptr [rsp + 0xc0], rcx
    *(uint8_t*)0x7fff001fedff = t465;
    *(uint8_t*)0x7fff001fedfe = t466;
    *(uint8_t*)0x7fff001fedfd = t467;
    *(uint8_t*)0x7fff001fedfc = t468;
    *(uint8_t*)0x7fff001fedfb = t469;
    *(uint8_t*)0x7fff001fedfa = t470;
    *(uint8_t*)0x7fff001fedf9 = t471;
    *(uint64_t*)0x7fff001fedf8 = v4470;

    // 0x141c26c9a: mov qword ptr [rsp + 0xb8], rcx
    *(uint8_t*)0x7fff001fedf7 = t472;
    *(uint8_t*)0x7fff001fedf6 = t473;
    *(uint8_t*)0x7fff001fedf5 = t474;
    *(uint8_t*)0x7fff001fedf4 = t475;
    *(uint8_t*)0x7fff001fedf3 = t476;
    *(uint8_t*)0x7fff001fedf2 = t477;
    *(uint8_t*)0x7fff001fedf1 = t478;
    *(uint64_t*)0x7fff001fedf0 = v4483;

    // 0x141c26cac: mov qword ptr [rcx + rsi], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1d;
    *(uint8_t*)0x7fff001ff009 = 0xe6;
    *(uint64_t*)0x7fff001ff008 = v3235;

    // 0x141c26cc7: cmp r14, rcx
    *(bytes<0>*)<sym> = t479;

    // 0x141c26cd3: movzx ecx, r8b
    *(bytes<0>*)<sym> = t480;
    *(bytes<0>*)<sym> = t481;

    // 0x141c26cd7: and esi, ecx
    *(bytes<0>*)<sym> = t482;

    // 0x141c26cdc: mov qword ptr [rsp + 0x30], rsi
    *(uint8_t*)0x7fff001fed6f = t483;
    *(uint8_t*)0x7fff001fed6e = t484;
    *(uint8_t*)0x7fff001fed6d = t485;
    *(uint8_t*)0x7fff001fed6c = t486;
    *(uint8_t*)0x7fff001fed6b = t487;
    *(uint8_t*)0x7fff001fed6a = t488;
    *(uint8_t*)0x7fff001fed69 = t489;
    *(uint64_t*)0x7fff001fed68 = v4553;

    // 0x141c26d0d: mov qword ptr [rsp + 0xe0], r8
    *(uint8_t*)0x7fff001fee1f = t490;
    *(uint8_t*)0x7fff001fee1e = t491;
    *(uint8_t*)0x7fff001fee1d = t492;
    *(uint8_t*)0x7fff001fee1c = t493;
    *(uint8_t*)0x7fff001fee1b = t494;
    *(uint8_t*)0x7fff001fee1a = t495;
    *(uint8_t*)0x7fff001fee19 = t496;
    *(uint64_t*)0x7fff001fee18 = v4622;

    // 0x141c26de1: mov byte ptr [rsp + 6], bl
    *(uint8_t*)0x7fff001fed3e = 0x3c;

    // 0x141c26de8: mov qword ptr [rsp + 0x80], rdx
    *(uint8_t*)0x7fff001fedbf = 0xca;
    *(uint8_t*)0x7fff001fedbe = 0x89;
    *(uint8_t*)0x7fff001fedbd = 0xdc;
    *(uint8_t*)0x7fff001fedbc = 0xe9;
    *(uint8_t*)0x7fff001fedbb = 0xf;
    *(uint8_t*)0x7fff001fedba = 0x9e;
    *(uint8_t*)0x7fff001fedb9 = 0x9e;
    *(uint64_t*)0x7fff001fedb8 = v2820;

    // 0x141c26e0f: mov qword ptr [rsp + 0x48], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4916;

    // 0x141c26e5c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd90e86308f6939b3;

    // 0x141c26e8d: mov qword ptr [rsp + 0x18], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5068;

    // 0x141c26e9c: mov qword ptr [rsp + 0xb0], r10
    *(uint8_t*)0x7fff001fedef = 0xad;
    *(uint8_t*)0x7fff001fedee = 0x19;
    *(uint8_t*)0x7fff001feded = 0xaa;
    *(uint8_t*)0x7fff001fedec = 0xc6;
    *(uint8_t*)0x7fff001fedeb = 0x65;
    *(uint8_t*)0x7fff001fedea = 0x6f;
    *(uint8_t*)0x7fff001fede9 = 0xf;
    *(uint64_t*)0x7fff001fede8 = v5097;

    // 0x141c26ecf: mov qword ptr [rsp + 0x90], r14
    *(uint8_t*)0x7fff001fedcf = t497;
    *(uint8_t*)0x7fff001fedce = t498;
    *(uint8_t*)0x7fff001fedcd = t499;
    *(uint8_t*)0x7fff001fedcc = t500;
    *(uint8_t*)0x7fff001fedcb = t501;
    *(uint8_t*)0x7fff001fedca = t502;
    *(uint8_t*)0x7fff001fedc9 = t503;
    *(uint64_t*)0x7fff001fedc8 = v5179;

    // 0x141c26edf: mov eax, r14d
    *(bytes<0>*)<sym> = t504;

    // 0x141c26ee2: and eax, 0x420d797
    *(bytes<0>*)<sym> = t505;

    // 0x141c26ee7: add eax, eax
    *(bytes<0>*)<sym> = t506;

    // 0x141c26eee: lea ebx, [r14 + rdi]
    *(bytes<0>*)<sym> = t507;

    // 0x141c26ef7: and ebx, ecx
    *(bytes<0>*)<sym> = t508;

    // 0x141c26ef9: neg eax
    *(bytes<0>*)<sym> = t509;

    // 0x141c26efb: lea edx, [r14 + rax]
    *(bytes<0>*)<sym> = t510;

    // 0x141c26eff: add edx, 0x1420d797
    *(bytes<0>*)<sym> = t511;

    // 0x141c26f05: and edx, ecx
    *(bytes<0>*)<sym> = t512;

    // 0x141c26f15: and eax, 0x899ab0f
    *(bytes<0>*)<sym> = t513;

    // 0x141c26f1c: cmp ebx, edi
    *(bytes<0>*)<sym> = t514;

    // 0x141c26f24: cmp edx, ebx
    *(bytes<0>*)<sym> = t515;

    // 0x141c26f2a: lea r9d, [rsi + r15]
    *(bytes<0>*)<sym> = t516;

    // 0x141c26f34: lea r8d, [r9 + r10]
    *(bytes<0>*)<sym> = t517;

    // 0x141c26f3b: and ebx, ecx
    *(bytes<0>*)<sym> = t518;

    // 0x141c26f3d: sub r8d, eax
    *(bytes<0>*)<sym> = t519;

    // 0x141c26f40: sub r8d, edi
    *(bytes<0>*)<sym> = t520;

    // 0x141c26f43: and ecx, r8d
    *(bytes<0>*)<sym> = t521;

    // 0x141c26f5f: cmp ebx, r10d
    *(bytes<0>*)<sym> = t522;

    // 0x141c26f66: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = t523;

    // 0x141c26f77: add eax, edi
    *(bytes<0>*)<sym> = t524;

    // 0x141c26f79: neg eax
    *(bytes<0>*)<sym> = t525;

    // 0x141c26f7b: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t526;

    // 0x141c26f86: cmp ecx, ebx
    *(bytes<0>*)<sym> = t527;

    // 0x141c26fa8: movzx eax, sil
    *(bytes<0>*)<sym> = t528;
    *(bytes<0>*)<sym> = t529;

    // 0x141c26fbd: mov qword ptr [rsp + 0x10], rdx
    *(uint8_t*)0x7fff001fed4f = t530;
    *(uint8_t*)0x7fff001fed4e = t531;
    *(uint8_t*)0x7fff001fed4d = t532;
    *(uint8_t*)0x7fff001fed4c = t533;
    *(uint8_t*)0x7fff001fed4b = t534;
    *(uint8_t*)0x7fff001fed4a = t535;
    *(uint8_t*)0x7fff001fed49 = t536;
    *(uint64_t*)0x7fff001fed48 = v5552;

    // 0x141c27018: mov ebx, ebp
    *(bytes<0>*)<sym> = t537;

    // 0x141c2701a: and ebx, 0x3325ee3
    *(bytes<0>*)<sym> = t538;

    // 0x141c27020: cmp rsi, rcx
    *(bytes<0>*)<sym> = t539;

    // 0x141c27023: adc edi, 0
    *(bytes<0>*)<sym> = t540;

    // 0x141c27029: cmp rsi, r8
    *(bytes<0>*)<sym> = t541;

    // 0x141c2702c: sbb edi, ebx
    *(bytes<0>*)<sym> = t542;

    // 0x141c2702e: add edi, 0x5992f71
    *(bytes<0>*)<sym> = t543;

    // 0x141c27055: mov qword ptr [rsp + 0x78], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x91;
    *(uint8_t*)0x7fff001fedb6 = 0x3a;
    *(uint8_t*)0x7fff001fedb5 = 0xd6;
    *(uint8_t*)0x7fff001fedb4 = 0xc0;
    *(uint8_t*)0x7fff001fedb3 = 0x94;
    *(uint8_t*)0x7fff001fedb2 = 0xe8;
    *(uint8_t*)0x7fff001fedb1 = 0xb4;
    *(uint64_t*)0x7fff001fedb0 = v5760;

    // 0x141c27063: mov qword ptr [rsp + 0x20], r11
    *(uint8_t*)0x7fff001fed5f = 0x91;
    *(uint8_t*)0x7fff001fed5e = 0x3b;
    *(uint8_t*)0x7fff001fed5d = 0x56;
    *(uint8_t*)0x7fff001fed5c = 0xbf;
    *(uint8_t*)0x7fff001fed5b = 0x95;
    *(uint8_t*)0x7fff001fed5a = 0x8;
    *(uint8_t*)0x7fff001fed59 = 0xa4;
    *(uint64_t*)0x7fff001fed58 = v5780;

    // 0x141c2708e: mov qword ptr [rsp + 8], rbx
    *(uint8_t*)0x7fff001fed47 = t544;
    *(uint8_t*)0x7fff001fed46 = t545;
    *(uint8_t*)0x7fff001fed45 = t546;
    *(uint8_t*)0x7fff001fed44 = t547;
    *(uint8_t*)0x7fff001fed43 = t548;
    *(uint8_t*)0x7fff001fed42 = t549;
    *(uint8_t*)0x7fff001fed41 = t550;
    *(uint64_t*)0x7fff001fed40 = v5835;

    // 0x141c2709c: mov eax, r14d
    *(bytes<0>*)<sym> = t504;

    // 0x141c2709f: and eax, 0xce1d6ae
    *(bytes<0>*)<sym> = t551;

    // 0x141c270a4: add eax, eax
    *(bytes<0>*)<sym> = t552;

    // 0x141c270ac: lea ecx, [r14 + r13]
    *(bytes<0>*)<sym> = t553;

    // 0x141c270b5: and ecx, esi
    *(bytes<0>*)<sym> = t554;

    // 0x141c270b7: neg eax
    *(bytes<0>*)<sym> = t555;

    // 0x141c270b9: lea edi, [r14 + rax]
    *(bytes<0>*)<sym> = t556;

    // 0x141c270bd: add edi, 0x2ce1d6ae
    *(bytes<0>*)<sym> = t557;

    // 0x141c270c3: and edi, esi
    *(bytes<0>*)<sym> = t558;

    // 0x141c270cc: and r15d, 0x190f2d3f
    *(bytes<0>*)<sym> = t559;

    // 0x141c270d5: cmp ecx, r13d
    *(bytes<0>*)<sym> = t560;

    // 0x141c270dd: cmp edi, ecx
    *(bytes<0>*)<sym> = t561;

    // 0x141c270e2: add r12d, edx
    *(bytes<0>*)<sym> = t562;

    // 0x141c270ea: lea r13d, [r12 + rcx]
    *(bytes<0>*)<sym> = t563;

    // 0x141c270f1: and ecx, esi
    *(bytes<0>*)<sym> = t564;

    // 0x141c270f3: sub r13d, r15d
    *(bytes<0>*)<sym> = t565;

    // 0x141c270f6: sub r13d, eax
    *(bytes<0>*)<sym> = t566;

    // 0x141c270f9: and esi, r13d
    *(bytes<0>*)<sym> = t567;

    // 0x141c2710a: test r12d, 0x3fffffff
    *(bytes<0>*)<sym> = t568;

    // 0x141c2711e: cmp ecx, r12d
    *(bytes<0>*)<sym> = t569;

    // 0x141c2712b: cmp esi, ecx
    *(bytes<0>*)<sym> = t570;

    // 0x141c27130: add r15d, eax
    *(bytes<0>*)<sym> = t571;

    // 0x141c27133: neg r15d
    *(bytes<0>*)<sym> = t572;

    // 0x141c27136: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = t573;

    // 0x141c27157: movzx ecx, r12b
    *(bytes<0>*)<sym> = t574;
    *(bytes<0>*)<sym> = t575;

    // 0x141c2718e: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fed47 = t576;
    *(uint8_t*)0x7fff001fed46 = t577;
    *(uint8_t*)0x7fff001fed45 = t578;
    *(uint8_t*)0x7fff001fed44 = t579;
    *(uint8_t*)0x7fff001fed43 = t580;
    *(uint8_t*)0x7fff001fed42 = t581;
    *(uint8_t*)0x7fff001fed41 = t582;
    *(uint64_t*)0x7fff001fed40 = v6254;

    // 0x141c2722f: cmp rdi, rdx
    *(bytes<0>*)<sym> = v6435;

    // 0x141c27238: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c2728c: and r14d, 0x539dff2
    *(bytes<0>*)<sym> = t583;

    // 0x141c27298: cmp rax, rdi
    *(bytes<0>*)<sym> = t584;

    // 0x141c2729f: or esi, r14d
    *(bytes<0>*)<sym> = t585;

    // 0x141c272a2: cmp rdi, rdx
    *(bytes<0>*)<sym> = t586;

    // 0x141c272a5: adc ebp, 0
    *(bytes<0>*)<sym> = t587;

    // 0x141c272a8: sub ebp, esi
    *(bytes<0>*)<sym> = t588;

    // 0x141c272aa: add ebp, 0x29ceff9
    *(bytes<0>*)<sym> = t589;

    // 0x141c273cd: mov qword ptr [rsp + 0x28], rcx
    *(uint8_t*)0x7fff001fed67 = t590;
    *(uint8_t*)0x7fff001fed66 = t591;
    *(uint8_t*)0x7fff001fed65 = t592;
    *(uint8_t*)0x7fff001fed64 = t593;
    *(uint8_t*)0x7fff001fed63 = t594;
    *(uint8_t*)0x7fff001fed62 = t595;
    *(uint8_t*)0x7fff001fed61 = t596;
    *(uint64_t*)0x7fff001fed60 = v6963;

    // 0x141c273d7: mov qword ptr [r8], rcx
    *(uint8_t*)0x7fff001fee47 = t590;
    *(uint8_t*)0x7fff001fee46 = t591;
    *(uint8_t*)0x7fff001fee45 = t592;
    *(uint8_t*)0x7fff001fee44 = t593;
    *(uint8_t*)0x7fff001fee43 = t594;
    *(uint8_t*)0x7fff001fee42 = t595;
    *(uint8_t*)0x7fff001fee41 = t596;
    *(uint64_t*)0x7fff001fee40 = v6963;

    // 0x141c273df: mov qword ptr [r8 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t597;
    *(uint8_t*)0x7fff001fee4e = t598;
    *(uint8_t*)0x7fff001fee4d = t599;
    *(uint8_t*)0x7fff001fee4c = t600;
    *(uint8_t*)0x7fff001fee4b = t601;
    *(uint8_t*)0x7fff001fee4a = t602;
    *(uint8_t*)0x7fff001fee49 = t603;
    *(uint64_t*)0x7fff001fee48 = v6989;

    // 0x141c273e3: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t604;
    *(uint8_t*)0x7fff001fee76 = t605;
    *(uint8_t*)0x7fff001fee75 = t606;
    *(uint8_t*)0x7fff001fee74 = t607;
    *(uint8_t*)0x7fff001fee73 = t608;
    *(uint8_t*)0x7fff001fee72 = t609;
    *(uint8_t*)0x7fff001fee71 = t610;
    *(uint64_t*)0x7fff001fee70 = v6745;

    // 0x141c273e7: mov qword ptr [r8 + 0x48], rbp
    *(uint8_t*)0x7fff001fee8f = t611;
    *(uint8_t*)0x7fff001fee8e = t612;
    *(uint8_t*)0x7fff001fee8d = t613;
    *(uint8_t*)0x7fff001fee8c = t614;
    *(uint8_t*)0x7fff001fee8b = t615;
    *(uint8_t*)0x7fff001fee8a = t616;
    *(uint8_t*)0x7fff001fee89 = t617;
    *(uint64_t*)0x7fff001fee88 = v6831;

    // 0x141c273eb: mov qword ptr [r8 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t618;
    *(uint8_t*)0x7fff001fef3e = t619;
    *(uint8_t*)0x7fff001fef3d = t620;
    *(uint8_t*)0x7fff001fef3c = t621;
    *(uint8_t*)0x7fff001fef3b = t622;
    *(uint8_t*)0x7fff001fef3a = t623;
    *(uint8_t*)0x7fff001fef39 = t624;
    *(uint64_t*)0x7fff001fef38 = v6889;

    // 0x141c273fa: movzx r11d, al
    *(bytes<0>*)<sym> = t625;
    *(bytes<0>*)<sym> = t626;

    // 0x141c274d8: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c274e0: cmp rdx, 0x3d1234d3
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c274ea: mov qword ptr [r8 + 0x158], r11
    *(uint8_t*)0x7fff001fef9f = t627;
    *(uint8_t*)0x7fff001fef9e = t628;
    *(uint8_t*)0x7fff001fef9d = t629;
    *(uint8_t*)0x7fff001fef9c = t630;
    *(uint8_t*)0x7fff001fef9b = t631;
    *(uint8_t*)0x7fff001fef9a = t632;
    *(uint8_t*)0x7fff001fef99 = t633;
    *(uint64_t*)0x7fff001fef98 = v7164;

    // 0x141c27560: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t634;
    *(uint8_t*)0x7fff001fefb6 = t635;
    *(uint8_t*)0x7fff001fefb5 = t636;
    *(uint8_t*)0x7fff001fefb4 = t637;
    *(uint8_t*)0x7fff001fefb3 = t638;
    *(uint8_t*)0x7fff001fefb2 = t639;
    *(uint8_t*)0x7fff001fefb1 = t640;
    *(uint64_t*)0x7fff001fefb0 = v7543;

    // 0x141c275ba: mov qword ptr [r8 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t641;
    *(uint8_t*)0x7fff001fefde = t642;
    *(uint8_t*)0x7fff001fefdd = t643;
    *(uint8_t*)0x7fff001fefdc = t644;
    *(uint8_t*)0x7fff001fefdb = t645;
    *(uint8_t*)0x7fff001fefda = t646;
    *(uint8_t*)0x7fff001fefd9 = t647;
    *(uint64_t*)0x7fff001fefd8 = v7632;

    // 0x141c275d6: mov qword ptr [r8 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7661;

    // 0x1403aea93: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xea;
    *(uint64_t*)0x7fff001fee38 = 0x1403aea98;

    // 0x1403aeaa0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xea;
    *(uint64_t*)0x7fff001feff8 = 0x1403aeaa4;

    // 0x1401de670: push r14
    *(uint8_t*)0x7fff001feff7 = t648;
    *(uint8_t*)0x7fff001feff6 = t649;
    *(uint8_t*)0x7fff001feff5 = t650;
    *(uint8_t*)0x7fff001feff4 = t651;
    *(uint8_t*)0x7fff001feff3 = t652;
    *(uint8_t*)0x7fff001feff2 = t653;
    *(uint8_t*)0x7fff001feff1 = t654;
    *(uint64_t*)0x7fff001feff0 = v7898;

    // 0x1401de672: push rsi
    *(uint8_t*)0x7fff001fefef = t655;
    *(uint8_t*)0x7fff001fefee = t656;
    *(uint8_t*)0x7fff001fefed = t657;
    *(uint8_t*)0x7fff001fefec = t658;
    *(uint8_t*)0x7fff001fefeb = t659;
    *(uint8_t*)0x7fff001fefea = t660;
    *(uint8_t*)0x7fff001fefe9 = t661;
    *(uint64_t*)0x7fff001fefe8 = v7906;

    // 0x1401de673: push rdi
    *(uint8_t*)0x7fff001fefe7 = t662;
    *(uint8_t*)0x7fff001fefe6 = t663;
    *(uint8_t*)0x7fff001fefe5 = t664;
    *(uint8_t*)0x7fff001fefe4 = t665;
    *(uint8_t*)0x7fff001fefe3 = t666;
    *(uint8_t*)0x7fff001fefe2 = t667;
    *(uint8_t*)0x7fff001fefe1 = t668;
    *(uint64_t*)0x7fff001fefe0 = v7938;

    // 0x1401de674: push rbx
    *(uint8_t*)0x7fff001fefdf = t669;
    *(uint8_t*)0x7fff001fefde = t670;
    *(uint8_t*)0x7fff001fefdd = t671;
    *(uint8_t*)0x7fff001fefdc = t672;
    *(uint8_t*)0x7fff001fefdb = t673;
    *(uint8_t*)0x7fff001fefda = t674;
    *(uint8_t*)0x7fff001fefd9 = t675;
    *(uint64_t*)0x7fff001fefd8 = v7936;

    // 0x1401de6b2: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001ff047 = t676;
    *(uint8_t*)0x7fff001ff046 = t677;
    *(uint8_t*)0x7fff001ff045 = t678;
    *(uint8_t*)0x7fff001ff044 = t679;
    *(uint8_t*)0x7fff001ff043 = t680;
    *(uint8_t*)0x7fff001ff042 = t681;
    *(uint8_t*)0x7fff001ff041 = t682;
    *(uint64_t*)0x7fff001ff040 = v7942;

    // 0x1401de6ed: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1d;
    *(uint8_t*)0x7fff001fefa9 = 0xe6;
    *(uint64_t*)0x7fff001fefa8 = 0x1401de6ef;

    // 0xe0447986722d231d: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t683;
    *(uint8_t*)0xe0447986722d231d = t683;

    // 0xe0447986722d231f: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t684;
    *(uint8_t*)0xe0447986722d231d = t684;

    // 0xe0447986722d2321: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t685;
    *(uint8_t*)0xe0447986722d231d = t685;

    // 0xe0447986722d2323: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t686;
    *(uint8_t*)0xe0447986722d231d = t686;

    // 0xe0447986722d2325: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t687;
    *(uint8_t*)0xe0447986722d231d = t687;

    // 0xe0447986722d2327: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t688;
    *(uint8_t*)0xe0447986722d231d = t688;

    // 0xe0447986722d2329: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t689;
    *(uint8_t*)0xe0447986722d231d = t689;

    // 0xe0447986722d232b: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t690;
    *(uint8_t*)0xe0447986722d231d = t690;

    // 0xe0447986722d232d: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t691;
    *(uint8_t*)0xe0447986722d231d = t691;

    // 0xe0447986722d232f: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t692;
    *(uint8_t*)0xe0447986722d231d = t692;

    // 0xe0447986722d2331: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t693;
    *(uint8_t*)0xe0447986722d231d = t693;

    // 0xe0447986722d2333: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t694;
    *(uint8_t*)0xe0447986722d231d = t694;

    // 0xe0447986722d2335: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t695;
    *(uint8_t*)0xe0447986722d231d = t695;

    // 0xe0447986722d2337: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t696;
    *(uint8_t*)0xe0447986722d231d = t696;

    // 0xe0447986722d2339: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t697;
    *(uint8_t*)0xe0447986722d231d = t697;

    // 0xe0447986722d233b: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t698;
    *(uint8_t*)0xe0447986722d231d = t698;

    // 0xe0447986722d233d: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t699;
    *(uint8_t*)0xe0447986722d231d = t699;

    // 0xe0447986722d233f: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t700;
    *(uint8_t*)0xe0447986722d231d = t700;

    // 0xe0447986722d2341: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t701;
    *(uint8_t*)0xe0447986722d231d = t701;

    // 0xe0447986722d2343: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t702;
    *(uint8_t*)0xe0447986722d231d = t702;

    // 0xe0447986722d2345: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t703;
    *(uint8_t*)0xe0447986722d231d = t703;

    // 0xe0447986722d2347: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t704;
    *(uint8_t*)0xe0447986722d231d = t704;

    // 0xe0447986722d2349: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t705;
    *(uint8_t*)0xe0447986722d231d = t705;

    // 0xe0447986722d234b: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t706;
    *(uint8_t*)0xe0447986722d231d = t706;

    // 0xe0447986722d234d: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t707;
    *(uint8_t*)0xe0447986722d231d = t707;

    // 0xe0447986722d234f: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t708;
    *(uint8_t*)0xe0447986722d231d = t708;

    // 0xe0447986722d2351: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t709;
    *(uint8_t*)0xe0447986722d231d = t709;

    // 0xe0447986722d2353: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t710;
    *(uint8_t*)0xe0447986722d231d = t710;

    // 0xe0447986722d2355: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t711;
    *(uint8_t*)0xe0447986722d231d = t711;

    // 0xe0447986722d2357: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t712;
    *(uint8_t*)0xe0447986722d231d = t712;

    // 0xe0447986722d2359: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t713;
    *(uint8_t*)0xe0447986722d231d = t713;

    // 0xe0447986722d235b: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t714;
    *(uint8_t*)0xe0447986722d231d = t714;

    // 0xe0447986722d235d: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t715;
    *(uint8_t*)0xe0447986722d231d = t715;

    // 0xe0447986722d235f: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t716;
    *(uint8_t*)0xe0447986722d231d = t716;

    // 0xe0447986722d2361: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t717;
    *(uint8_t*)0xe0447986722d231d = t717;

    // 0xe0447986722d2363: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t718;
    *(uint8_t*)0xe0447986722d231d = t718;

    // 0xe0447986722d2365: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t719;
    *(uint8_t*)0xe0447986722d231d = t719;

    // 0xe0447986722d2367: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t720;
    *(uint8_t*)0xe0447986722d231d = t720;

    // 0xe0447986722d2369: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t721;
    *(uint8_t*)0xe0447986722d231d = t721;

    // 0xe0447986722d236b: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t722;
    *(uint8_t*)0xe0447986722d231d = t722;

    // 0xe0447986722d236d: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t723;
    *(uint8_t*)0xe0447986722d231d = t723;

    // 0xe0447986722d236f: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t724;
    *(uint8_t*)0xe0447986722d231d = t724;

    // 0xe0447986722d2371: add byte ptr [rax], al
    *(uint8_t*)0xe0447986722d231d = t725;
    *(uint8_t*)0xe0447986722d231d = t725;
```
