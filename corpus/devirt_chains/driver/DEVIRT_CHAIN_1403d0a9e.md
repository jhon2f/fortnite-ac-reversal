# Devirtualized pseudocode — chain driver_1403d0a9e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d0a9e` |
| seed | `0x42c1952ec8a5f9b3` |
| insns_emulated | `3683` |
| expected_insns | `1140` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xcdc2228cdd300d8c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1087 |
| raw mem_writes | 6312 |
| stmts after lifting | 2575 |
| constant-only writes before fold | 1330 |
| constant-only writes after fold  | 1330 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 762 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.65 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xba7583c8601ed650
   rdx = 0xcdc2228cdd2ffa60
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xcdc2228cdd300d8e
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2055), 0x0)
    t2 = (v2883 - v2831)
    t3 = (v2893 - v2837)
    t4 = (v2903 + v2895)
    t5 = (v2837 + v2831)
    t6 = (v2943 + v2926)
    t7 = (v3067 - v3060)
    t8 = (v3077 + v3069)
    t9 = (v3177 - v3104)
   t10 = (v3193 + v3185)
   t11 = (v3060 + v2831)
   t12 = (v3203 + v3104)
   t13 = (v3211 + v3219)
   t14 = concat(extract<63:8>(v2055), 0x1)
   t15 = (v3389 - v3382)
   t16 = (v3399 + v3391)
   t17 = (v3382 + v2831)
   t18 = (v3413 + v3409)
   t19 = (v3459 - v3452)
   t20 = (v3469 + v3461)
   t21 = (v3452 + v2831)
   t22 = (v3483 + v3479)
   t23 = (v3534 - v3527)
   t24 = (v3544 + v3536)
   t25 = (v3527 + v2831)
   t26 = (v3558 + v3554)
   t27 = (v3604 - v3597)
   t28 = (v3614 + v3606)
   t29 = (v3597 + v2831)
   t30 = (v3628 + v3624)
   t31 = (v3674 - v3667)
   t32 = (v3684 + v3676)
   t33 = (v3667 + v2831)
   t34 = (v3698 + v3694)
   t35 = (v3744 - v3737)
   t36 = (v3754 + v3746)
   t37 = (v3737 + v2831)
   t38 = (v3768 + v3764)
   t39 = (v3814 - v3807)
   t40 = (v3824 + v3816)
   t41 = (v3807 + v2831)
   t42 = (v3838 + v3834)
   t43 = (v3884 - v3877)
   t44 = (v3894 + v3886)
   t45 = (v3877 + v2831)
   t46 = (v3908 + v3904)
   t47 = (v3954 - v3947)
   t48 = (v3964 + v3956)
   t49 = (v3947 + v2831)
   t50 = (v3978 + v3974)
   t51 = (v4012 - v4005)
   t52 = (v4022 + v4014)
   t53 = (v4005 + v2831)
   t54 = (v4036 + v4032)
   t55 = (v4082 - v4075)
   t56 = (v4092 + v4084)
   t57 = (v4075 + v2831)
   t58 = (v4106 + v4102)
   t59 = (v4152 - v4145)
   t60 = (v4162 + v4154)
   t61 = (v4145 + v2831)
   t62 = (v4176 + v4172)
   t63 = (v4222 - v4215)
   t64 = (v4232 + v4224)
   t65 = (v4215 + v2831)
   t66 = (v4246 + v4242)
   t67 = (v4292 - v4285)
   t68 = (v4302 + v4294)
   t69 = (v4285 + v2831)
   t70 = (v4316 + v4312)
   t71 = (v4362 - v3096)
   t72 = (v4354 + v4366)
   t73 = (v4388 - v4384)
   t74 = (v4404 + v4396)
   t75 = (v3089 + v4384)
   t76 = (v4416 - v4423)
   t77 = (v4431 - v4439)
   t78 = (v4451 + v4443)
   t79 = (v4384 + v3096)
   t80 = (v4461 + v4439)
   t81 = (v4469 + v4479)
   t82 = (v4645 - v4638)
   t83 = (v4655 + v4647)
   t84 = (v4638 + v4364)
   t85 = (v4689 + v4674)
   t86 = (v2885 - v4718)
   t87 = (v4733 + v4725)
   t88 = (v4718 + v4364)
   t89 = (v4747 + v4743)
   t90 = (v4778 ^ v4774)
   t91 = (v4780 * v4774)
   t92 = (v4791 >> 0x3c)
   t93 = (v4817 >> 0x10)
   t94 = zext<?>(v4828)
   t95 = (v4821 >> (zext<64>(extract<7:0>(v4793)) & 0x3f))
   t96 = (v4831 ^ v4787)
   t97 = (v4858 ^ v4845)
   t98 = (v4860 * v4845)
   t99 = (v4871 >> 0x3c)
  t100 = (v4880 >> 0x10)
  t101 = zext<?>(v4891)
  t102 = (v4884 >> (zext<64>(extract<7:0>(v4873)) & 0x3f))
  t103 = (v4838 * v4774)
  t104 = (v4907 ^ v4905)
  t105 = (v4909 * v4905)
  t106 = (v4920 >> 0x3c)
  t107 = (v4929 >> 0x10)
  t108 = zext<?>(v4940)
  t109 = (v4933 >> (zext<64>(extract<7:0>(v4922)) & 0x3f))
  t110 = (v4894 ^ v4867)
  t111 = (v4950 * v4845)
  t112 = (v4943 ^ v4916)
  t113 = (v4961 * v4905)
  t114 = (v4968 ^ v4957)
  t115 = (v4981 ^ v4979)
  t116 = (v4983 * v4979)
  t117 = (v4994 >> 0x3c)
  t118 = (v5003 >> 0x10)
  t119 = zext<?>(v5014)
  t120 = (v5007 >> (zext<64>(extract<7:0>(v4996)) & 0x3f))
  t121 = (v5024 ^ v4972)
  t122 = (v5017 ^ v4990)
  t123 = (v5033 * v4979)
  t124 = (v5040 ^ v4957)
  t125 = (v5051 ^ v5044)
  t126 = (v4901 ^ v4957)
  t127 = (v5078 + v5060)
  t128 = (v5053 | v5026)
  t129 = concat(0x0, ((v5100 == 1) ? 0x1 : 0x0))
  t130 = (v5106 ^ v5104)
  t131 = (v5108 * v5104)
  t132 = (v5119 >> 0x3c)
  t133 = (v5128 >> 0x10)
  t134 = zext<?>(v5141)
  t135 = (v5134 >> (zext<64>(extract<7:0>(v5121)) & 0x3f))
  t136 = (v5144 ^ v5130)
  t137 = (v5151 * v5104)
  t138 = (v5158 ^ v4957)
  t139 = concat(0x0, ((v5184 == 1) ? 0x1 : 0x0))
  t140 = (v5192 ^ v5188)
  t141 = (v5194 * v5188)
  t142 = (v5205 >> 0x3c)
  t143 = (v5231 >> 0x28)
  t144 = zext<?>(v5242)
  t145 = (v5235 >> (zext<64>(extract<7:0>(v5207)) & 0x3f))
  t146 = zext<?>(v5252)
  t147 = (v5273 ^ v5271)
  t148 = (v5275 * v5271)
  t149 = (v5286 >> 0x3c)
  t150 = (v5295 >> 0x28)
  t151 = zext<?>(v5306)
  t152 = (v5299 >> (zext<64>(extract<7:0>(v5288)) & 0x3f))
  t153 = (v5245 ^ v5201)
  t154 = (v5316 * v5188)
  t155 = (v5309 ^ v5282)
  t156 = (v5327 * v5271)
  t157 = (v5080 * v5253)
  t158 = (v5388 - v5338)
  t159 = (v5323 ^ v5334)
  t160 = concat(0x0, ((v5424 == 1) ? 0x1 : 0x0))
  t161 = (v5443 ^ v5441)
  t162 = (v5447 * v5441)
  t163 = (v5458 >> 0x3c)
  t164 = (v5467 >> 0x28)
  t165 = zext<?>(v5478)
  t166 = (v5471 >> (zext<64>(extract<7:0>(v5460)) & 0x3f))
  t167 = (v5481 ^ v5454)
  t168 = (v5511 * v5441)
  t169 = (v5518 ^ v5334)
  t170 = concat(0x0, ((v5544 == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v5548)
  t172 = (v5560 ^ v5558)
  t173 = (v5562 * v5558)
  t174 = (v5573 >> 0x3c)
  t175 = (v5582 >> 0x28)
  t176 = zext<?>(v5593)
  t177 = (v5586 >> (zext<64>(extract<7:0>(v5575)) & 0x3f))
  t178 = (v5596 ^ v5569)
  t179 = (v5618 * v5558)
  t180 = zext<?>(v5629)
  t181 = concat(extract<63:8>(v5630), (((v5424 == 1) ? 0x1 : 0x0) & ((v5544 == 1) ? 0x1 : 0x0)))
  t182 = concat(extract<63:8>(v5630), ((((v5424 == 1) ? 0x1 : 0x0) & ((v5544 == 1) ? 0x1 : 0x0)) & 0x1))
  t183 = (v5625 ^ v5334)
  t184 = concat(extract<63:8>(v5569), v5508)
  t185 = concat(extract<63:8>(v5549), v5508)
  t186 = concat(0x0, ((v5668 == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v5684)
  t188 = (v5696 ^ v5694)
  t189 = (v5698 * v5694)
  t190 = (v5709 >> 0x3c)
  t191 = (v5718 >> 0x28)
  t192 = zext<?>(v5729)
  t193 = (v5722 >> (zext<64>(extract<7:0>(v5711)) & 0x3f))
  t194 = (v5732 ^ v5705)
  t195 = (v5739 * v5694)
  t196 = (v5746 ^ v5334)
  t197 = (v5398 + v5338)
  t198 = (v5776 - v5768)
  t199 = (v5786 + v5778)
  t200 = zext<?>(v5797)
  t201 = zext<?>(v5800)
  t202 = (v5788 * v5801)
  t203 = (v5825 ^ v5823)
  t204 = (v5827 * v5823)
  t205 = (v5838 >> 0x3c)
  t206 = (v5866 >> 0x6)
  t207 = zext<?>(v5877)
  t208 = (v5870 >> (zext<64>(extract<7:0>(v5840)) & 0x3f))
  t209 = (v5819 + v5768)
  t210 = (v5897 ^ v5895)
  t211 = (v5899 * v5895)
  t212 = (v5910 >> 0x3c)
  t213 = (v5919 >> 0x6)
  t214 = zext<?>(v5930)
  t215 = (v5923 >> (zext<64>(extract<7:0>(v5912)) & 0x3f))
  t216 = (v5880 ^ v5834)
  t217 = (v5940 * v5823)
  t218 = (v5933 ^ v5906)
  t219 = (v5951 * v5895)
  t220 = concat(extract<63:8>(v5569), 0x1)
  t221 = concat(extract<63:8>(v5549), 0x1)
  t222 = (v5998 - v5887)
  t223 = (v5958 ^ v5947)
  t224 = concat(0xd8ad4b5b2aae27, ((v6053 == 1) ? 0x1 : 0x0))
  t225 = (v6063 ^ v6061)
  t226 = (v6065 * v6061)
  t227 = (v6076 >> 0x3c)
  t228 = (v6085 >> 0x6)
  t229 = zext<?>(v6096)
  t230 = (v6089 >> (zext<64>(extract<7:0>(v6078)) & 0x3f))
  t231 = (v6099 ^ v6072)
  t232 = (v6106 * v6061)
  t233 = (v6113 ^ v5947)
  t234 = concat(extract<63:8>(v6038), ((v6132 == 1) ? 0x1 : 0x0))
  t235 = (v6142 ^ v6140)
  t236 = (v6144 * v6140)
  t237 = (v6155 >> 0x3c)
  t238 = (v6164 >> 0x6)
  t239 = zext<?>(v6175)
  t240 = (v6168 >> (zext<64>(extract<7:0>(v6157)) & 0x3f))
  t241 = (v6178 ^ v6151)
  t242 = (v6185 * v6140)
  t243 = (v6192 ^ v5947)
  t244 = zext<?>(v6203)
  t245 = concat(extract<63:8>(v6204), (((v6132 == 1) ? 0x1 : 0x0) & ((v6053 == 1) ? 0x1 : 0x0)))
  t246 = concat(0xa08ab84c57e39a, ((v6221 == 1) ? 0x1 : 0x0))
  t247 = concat(extract<63:8>(v6204), ((((v6132 == 1) ? 0x1 : 0x0) & ((v6053 == 1) ? 0x1 : 0x0)) & ((v6221 == 1) ? 0x1 : 0x0)))
  t248 = concat(extract<63:8>(v6204), (((((v6132 == 1) ? 0x1 : 0x0) & ((v6053 == 1) ? 0x1 : 0x0)) & ((v6221 == 1) ? 0x1 : 0x0)) | 0x1))
  t249 = (v5887 + v6025)
  t250 = (v6245 - v6243)
  t251 = zext<?>(v6256)
  t252 = zext<?>(v6266)
  t253 = (v6247 * v6267)
  t254 = (v6243 + v6285)
  t255 = (v6373 - v6300)
  t256 = (v6744 - v5887)
  t257 = (v6751 - v6759)
  t258 = (v6761 - v6769)
  t259 = (v6771 - v6473)
  t260 = (v6787 + v6779)
  t261 = (v5887 + v2792)
  t262 = (v6797 + v6759)
  t263 = (v6805 + v6769)
  t264 = (v6813 + v6473)
  t265 = (v6829 + v6821)
  t266 = (v6889 | v6896)
  t267 = (v6898 * v6879)
  t268 = (v6928 - v6920)
  t269 = (v6930 * v6938)
  t270 = -(v6920)
  t271 = (v6920 + v6940)
  t272 = (v6946 - v6940)
  t273 = (v6940 + v6916)
  t274 = (v6978 - v6970)
  t275 = (v6954 + v6988)
  t276 = (v6980 - v6988)
  t277 = (v7233 | v6896)
  t278 = (v7240 | v6938)
  t279 = (v7313 * v4364)
  t280 = (v7337 + v7329)
  t281 = (v7358 | v6938)
  t282 = (v7372 | v6938)
  t283 = (v7381 * v5253)
  t284 = (v7387 + v7383)
  t285 = (v7383 - v7399)
  t286 = (v7422 + v7414)
  t287 = (v7424 * v7432)
  t288 = (v7414 - v7434)
  t289 = (v7457 + v7449)
  t290 = (v7449 - v7469)
  t291 = (v7492 + v7484)
  t292 = (v7494 * v6938)
  t293 = (v7506 | v7467)
  t294 = -(v7538)
  t295 = (v7566 * v7550)
  t296 = (v7558 - v7568)
  t297 = (v7572 * v7508)
  t298 = (v7584 * v7365)
  t299 = (v7590 + v7586)
  t300 = (v7484 - v7502)
  t301 = (v7608 + v7600)
  t302 = (v7600 - v7620)
  t303 = (v7632 + v7624)
  t304 = (v7592 * v7644)
  t305 = (v7662 * v7654)
  t306 = (v7668 - v7664)
  t307 = (v7654 - v7664)
  t308 = (v7688 - v7684)
  t309 = (v7542 + v7568)
  t310 = (v7550 - v7568)
  t311 = (v7732 + v7580)
  t312 = (v7740 - v7580)
  t313 = (v7764 + v7748)
  t314 = (v7800 + v7684)
  t315 = (v7833 + v5060)
  t316 = concat(extract<63:8>(v7802), 0x63)
  t317 = concat(extract<63:8>(v7802), (0x63 - extract<7:0>(v7841)))
  t318 = concat(extract<63:16>(v7802), zext<16>((0x63 - extract<7:0>(v7841))))
  t319 = zext<?>(v7883)
  t320 = concat(0x0, (0x1 & ((v5424 == 1) ? 0x1 : 0x0)))
  t321 = zext<?>(v7895)
  t322 = zext<?>(v7898)
  t323 = zext<?>(v7906)
  t324 = concat(extract<63:8>(v7896), (((v5668 == 1) ? 0x1 : 0x0) & ((v5544 == 1) ? 0x1 : 0x0)))
  t325 = concat(0x0, ((0x1 & ((v5424 == 1) ? 0x1 : 0x0)) & (((v5668 == 1) ? 0x1 : 0x0) & ((v5544 == 1) ? 0x1 : 0x0))))
  t326 = concat(extract<63:8>(v7884), ((0x63 - extract<7:0>(v7841)) + extract<7:0>(v7841)))
  t327 = concat(extract<63:8>(v7896), 0x9c)
  t328 = concat(extract<63:8>(v7896), (0x9c - ((0x63 - extract<7:0>(v7841)) + extract<7:0>(v7841))))
  t329 = concat(0x5fa08, (0x3b - ((0x63 - extract<7:0>(v7841)) + extract<7:0>(v7841))))
  t330 = concat(0xb36562, (0x51 - ((0x63 - extract<7:0>(v7841)) + extract<7:0>(v7841))))
  t331 = zext<?>(v7982)
  t332 = concat(extract<63:16>(v7896), (zext<16>((0x9c - ((0x63 - extract<7:0>(v7841)) + extract<7:0>(v7841)))) * zext<?>(v7981)))
  t333 = zext<?>(v7989)
  t334 = concat(0x5fa08, ((0x3b - ((0x63 - extract<7:0>(v7841)) + extract<7:0>(v7841))) - extract<7:0>((zext<16>((0x9c - ((0x63 - extract<7:0>(v7841)) + extract<7:0>(v7841)))) * zext<?>(v7981)))))
  t335 = concat(0xb36562, ((0x51 - ((0x63 - extract<7:0>(v7841)) + extract<7:0>(v7841))) - extract<7:0>((zext<16>((0x9c - ((0x63 - extract<7:0>(v7841)) + extract<7:0>(v7841)))) * zext<?>(v7981)))))
  t336 = zext<?>(v8017)
  t337 = concat(extract<63:16>(v8018), zext<16>(((0x3b - ((0x63 - extract<7:0>(v7841)) + extract<7:0>(v7841))) - extract<7:0>((zext<16>((0x9c - ((0x63 - extract<7:0>(v7841)) + extract<7:0>(v7841)))) * zext<?>(v7981))))))
  t338 = zext<?>(v8024)
  t339 = concat(extract<63:8>(v8027), (v6255 & 0x1))
  t340 = concat(0xb36562, (((0x51 - ((0x63 - extract<7:0>(v7841)) + extract<7:0>(v7841))) - extract<7:0>((zext<16>((0x9c - ((0x63 - extract<7:0>(v7841)) + extract<7:0>(v7841)))) * zext<?>(v7981)))) - ((0x3b - ((0x63 - extract<7:0>(v7841)) + extract<7:0>(v7841))) - extract<7:0>((zext<16>((0x9c - ((0x63 - extract<7:0>(v7841)) + extract<7:0>(v7841)))) * zext<?>(v7981))))))
  t341 = concat(extract<63:16>(v8027), (zext<?>((v6255 & 0x1)) * zext<16>((((0x51 - ((0x63 - extract<7:0>(v7841)) + extract<7:0>(v7841))) - extract<7:0>((zext<16>((0x9c - ((0x63 - extract<7:0>(v7841)) + extract<7:0>(v7841)))) * zext<?>(v7981)))) - ((0x3b - ((0x63 - extract<7:0>(v7841)) + extract<7:0>(v7841))) - extract<7:0>((zext<16>((0x9c - ((0x63 - extract<7:0>(v7841)) + extract<7:0>(v7841)))) * zext<?>(v7981))))))))
  t342 = concat(extract<63:8>(v7990), (extract<7:0>((v7923 + v7985)) + ((0x3b - ((0x63 - extract<7:0>(v7841)) + extract<7:0>(v7841))) - extract<7:0>((zext<16>((0x9c - ((0x63 - extract<7:0>(v7841)) + extract<7:0>(v7841)))) * zext<?>(v7981))))))
  t343 = concat(extract<63:8>(v8046), (extract<7:0>((zext<?>((v6255 & 0x1)) * zext<16>((((0x51 - ((0x63 - extract<7:0>(v7841)) + extract<7:0>(v7841))) - extract<7:0>((zext<16>((0x9c - ((0x63 - extract<7:0>(v7841)) + extract<7:0>(v7841)))) * zext<?>(v7981)))) - ((0x3b - ((0x63 - extract<7:0>(v7841)) + extract<7:0>(v7841))) - extract<7:0>((zext<16>((0x9c - ((0x63 - extract<7:0>(v7841)) + extract<7:0>(v7841)))) * zext<?>(v7981)))))))) + (extract<7:0>((v7923 + v7985)) + ((0x3b - ((0x63 - extract<7:0>(v7841)) + extract<7:0>(v7841))) - extract<7:0>((zext<16>((0x9c - ((0x63 - extract<7:0>(v7841)) + extract<7:0>(v7841)))) * zext<?>(v7981)))))))
  t344 = (v7841 >> 0x8)
  t345 = (v8073 - v8066)
  t346 = (v8083 + v8066)
  t347 = zext<?>(v8095)
  t348 = zext<?>(v8103)
  t349 = (v8111 - v8087)
  t350 = (v8113 * v8104)
  t351 = (v8125 - v8087)
  t352 = (v8132 - v8121)
  t353 = concat(extract<63:8>(v8025), ((v6221 == 1) ? 0x1 : 0x0))
  t354 = concat(extract<63:8>(v8025), (((v6221 == 1) ? 0x1 : 0x0) & ((v6132 == 1) ? 0x1 : 0x0)))
  t355 = concat(extract<63:8>(v8025), ((((v6221 == 1) ? 0x1 : 0x0) & ((v6132 == 1) ? 0x1 : 0x0)) & ((v6053 == 1) ? 0x1 : 0x0)))
  t356 = concat(extract<63:8>(v8025), (((((v6221 == 1) ? 0x1 : 0x0) & ((v6132 == 1) ? 0x1 : 0x0)) & ((v6053 == 1) ? 0x1 : 0x0)) | 0x1))
  t357 = zext<?>(v8176)
  t358 = zext<?>(v8179)
  t359 = (v8187 - v8087)
  t360 = (v8087 + v8121)
  t361 = (v8194 - v8121)
  t362 = (v8202 + v8148)
  t363 = (v8210 - v8148)
  t364 = (v8226 * v8180)
  t365 = (v8234 + v8218)
  t366 = (v8252 >> 0x30)
  t367 = (v8238 >> 0x20)
  t368 = zext<?>(v8284)
  t369 = concat(extract<63:8>(v8285), (extract<7:0>(v8284) + 0xe8))
  t370 = (v8301 * v8104)
  t371 = (v8307 + v8303)
  t372 = (v8317 >> 0x30)
  t373 = (v8309 >> 0x20)
  t374 = (v8353 + v5750)
  t375 = zext<?>(v8379)
  t376 = concat(extract<63:16>(v8382), (zext<?>(v7981) * zext<16>(extract<7:0>((0xa + v8361)))))
  t377 = concat(extract<63:8>(v8384), (extract<7:0>((zext<?>(v7981) * zext<16>(extract<7:0>((0xa + v8361))))) + 0xf6))
  t378 = (v8361 >> 0x8)
  t379 = (v8400 - v8371)
  t380 = (v8407 * v8104)
  t381 = (v8415 + v8371)
  t382 = (v8427 >> 0x30)
  t383 = (v8419 >> 0x20)
  t384 = (v8470 * v5253)
  t385 = (v8472 + v3366)
  t386 = (v8476 + v7399)
  t387 = (v8484 + v7434)
  t388 = (v8492 + v7469)
  t389 = (v8500 + v7502)
  t390 = (v8508 + v7620)
  t391 = (v8532 + v8524)
  t392 = (v8534 + v6854)
  t393 = (v8692 * v8690)
  t394 = (v8698 >> 0x20)
  t395 = (v8707 >> 0x3c)
  t396 = (v8700 >> (zext<64>(extract<7:0>(v8709)) & 0x3f))
  t397 = (v8716 ^ v8694)
  t398 = (v8723 * v8690)
  t399 = (v8730 ^ v8688)
  t400 = concat(extract<63:8>(v8628), 0x0)
  t401 = (v8745 * v8734)
  t402 = (v8751 ^ v8688)
  t403 = (v8753 ^ v8747)
  t404 = (v8767 * v8734)
  t405 = (v8773 - v8769)
  t406 = extract<63:56>(v2048)
  t407 = extract<55:48>(v2048)
  t408 = extract<47:40>(v2048)
  t409 = extract<39:32>(v2048)
  t410 = extract<31:24>(v2048)
  t411 = extract<23:16>(v2048)
  t412 = extract<15:8>(v2048)
  t413 = extract<63:56>(v2050)
  t414 = extract<55:48>(v2050)
  t415 = extract<47:40>(v2050)
  t416 = extract<39:32>(v2050)
  t417 = extract<31:24>(v2050)
  t418 = extract<23:16>(v2050)
  t419 = extract<15:8>(v2050)
  t420 = extract<63:56>(v2054)
  t421 = extract<55:48>(v2054)
  t422 = extract<47:40>(v2054)
  t423 = extract<39:32>(v2054)
  t424 = extract<31:24>(v2054)
  t425 = extract<23:16>(v2054)
  t426 = extract<15:8>(v2054)
  t427 = extract<63:56>(v2058)
  t428 = extract<55:48>(v2058)
  t429 = extract<47:40>(v2058)
  t430 = extract<39:32>(v2058)
  t431 = extract<31:24>(v2058)
  t432 = extract<23:16>(v2058)
  t433 = extract<15:8>(v2058)
  t434 = extract<63:56>(v2056)
  t435 = extract<55:48>(v2056)
  t436 = extract<47:40>(v2056)
  t437 = extract<39:32>(v2056)
  t438 = extract<31:24>(v2056)
  t439 = extract<23:16>(v2056)
  t440 = extract<15:8>(v2056)
  t441 = extract<63:56>(v2051)
  t442 = extract<55:48>(v2051)
  t443 = extract<47:40>(v2051)
  t444 = extract<39:32>(v2051)
  t445 = extract<31:24>(v2051)
  t446 = extract<23:16>(v2051)
  t447 = extract<15:8>(v2051)
  t448 = extract<63:56>(v2053)
  t449 = extract<55:48>(v2053)
  t450 = extract<47:40>(v2053)
  t451 = extract<39:32>(v2053)
  t452 = extract<31:24>(v2053)
  t453 = extract<23:16>(v2053)
  t454 = extract<15:8>(v2053)
  t455 = extract<63:56>(v2055)
  t456 = extract<55:48>(v2055)
  t457 = extract<47:40>(v2055)
  t458 = extract<39:32>(v2055)
  t459 = extract<31:24>(v2055)
  t460 = extract<23:16>(v2055)
  t461 = extract<15:8>(v2055)
  t462 = extract<63:56>(v2057)
  t463 = extract<55:48>(v2057)
  t464 = extract<47:40>(v2057)
  t465 = extract<39:32>(v2057)
  t466 = extract<31:24>(v2057)
  t467 = extract<23:16>(v2057)
  t468 = extract<15:8>(v2057)
  t469 = extract<63:56>(v2403)
  t470 = extract<55:48>(v2403)
  t471 = extract<47:40>(v2403)
  t472 = extract<39:32>(v2403)
  t473 = extract<31:24>(v2403)
  t474 = extract<23:16>(v2403)
  t475 = extract<15:8>(v2403)
  t476 = extract<63:56>(v2059)
  t477 = extract<55:48>(v2059)
  t478 = extract<47:40>(v2059)
  t479 = extract<39:32>(v2059)
  t480 = extract<31:24>(v2059)
  t481 = extract<23:16>(v2059)
  t482 = extract<15:8>(v2059)
  t483 = extract<63:56>(v2049)
  t484 = extract<55:48>(v2049)
  t485 = extract<47:40>(v2049)
  t486 = extract<39:32>(v2049)
  t487 = extract<31:24>(v2049)
  t488 = extract<23:16>(v2049)
  t489 = extract<15:8>(v2049)
  t490 = extract<63:56>(v2805)
  t491 = extract<55:48>(v2805)
  t492 = extract<47:40>(v2805)
  t493 = extract<39:32>(v2805)
  t494 = extract<31:24>(v2805)
  t495 = extract<23:16>(v2805)
  t496 = extract<15:8>(v2805)
  t497 = extract<63:56>(v2913)
  t498 = extract<55:48>(v2913)
  t499 = extract<47:40>(v2913)
  t500 = extract<39:32>(v2913)
  t501 = extract<31:24>(v2913)
  t502 = extract<23:16>(v2913)
  t503 = extract<15:8>(v2913)
  t504 = extract<63:56>(v2959)
  t505 = extract<55:48>(v2959)
  t506 = extract<47:40>(v2959)
  t507 = extract<39:32>(v2959)
  t508 = extract<31:24>(v2959)
  t509 = extract<23:16>(v2959)
  t510 = extract<15:8>(v2959)
  t511 = extract<63:56>(v3015)
  t512 = extract<55:48>(v3015)
  t513 = extract<47:40>(v3015)
  t514 = extract<39:32>(v3015)
  t515 = extract<31:24>(v3015)
  t516 = extract<23:16>(v3015)
  t517 = extract<15:8>(v3015)
  t518 = extract<63:56>(v3028)
  t519 = extract<55:48>(v3028)
  t520 = extract<47:40>(v3028)
  t521 = extract<39:32>(v3028)
  t522 = extract<31:24>(v3028)
  t523 = extract<23:16>(v3028)
  t524 = extract<15:8>(v3028)
  t525 = extract<63:56>(v4324)
  t526 = extract<55:48>(v4324)
  t527 = extract<47:40>(v4324)
  t528 = extract<39:32>(v4324)
  t529 = extract<31:24>(v4324)
  t530 = extract<23:16>(v4324)
  t531 = extract<15:8>(v4324)
  t532 = extract<63:56>(v4364)
  t533 = extract<55:48>(v4364)
  t534 = extract<47:40>(v4364)
  t535 = extract<39:32>(v4364)
  t536 = extract<31:24>(v4364)
  t537 = extract<23:16>(v4364)
  t538 = extract<15:8>(v4364)
  t539 = extract<63:56>(v4697)
  t540 = extract<55:48>(v4697)
  t541 = extract<47:40>(v4697)
  t542 = extract<39:32>(v4697)
  t543 = extract<31:24>(v4697)
  t544 = extract<23:16>(v4697)
  t545 = extract<15:8>(v4697)
  t546 = extract<63:56>(v4755)
  t547 = extract<55:48>(v4755)
  t548 = extract<47:40>(v4755)
  t549 = extract<39:32>(v4755)
  t550 = extract<31:24>(v4755)
  t551 = extract<23:16>(v4755)
  t552 = extract<15:8>(v4755)
  t553 = extract<31:0>(v4793)
  t554 = extract<31:0>(v4873)
  t555 = extract<31:0>(v4922)
  t556 = extract<31:0>(v4996)
  t557 = extract<63:56>(v5060)
  t558 = extract<55:48>(v5060)
  t559 = extract<47:40>(v5060)
  t560 = extract<39:32>(v5060)
  t561 = extract<31:24>(v5060)
  t562 = extract<23:16>(v5060)
  t563 = extract<15:8>(v5060)
  t564 = extract<31:0>(v5121)
  t565 = (v5162 - v5169)
  t566 = extract<31:0>(v5207)
  t567 = (extract<31:0>(v5186) & extract<31:0>(v5102))
  t568 = extract<63:56>(v5253)
  t569 = extract<55:48>(v5253)
  t570 = extract<47:40>(v5253)
  t571 = extract<39:32>(v5253)
  t572 = extract<31:24>(v5252)
  t573 = extract<23:16>(v5252)
  t574 = extract<15:8>(v5252)
  t575 = extract<31:0>(v5288)
  t576 = (v5402 - v5409)
  t577 = extract<31:0>(v5460)
  t578 = (v5522 - v5529)
  t579 = extract<31:0>(v5546)
  t580 = ((v5544 == 1) ? 0x1 : 0x0)
  t581 = extract<31:0>(v5575)
  t582 = extract<31:0>(v5428)
  t583 = (v5646 - v5653)
  t584 = extract<31:0>(v5682)
  t585 = ((v5668 == 1) ? 0x1 : 0x0)
  t586 = extract<31:0>(v5711)
  t587 = extract<63:56>(v5750)
  t588 = extract<55:48>(v5750)
  t589 = extract<47:40>(v5750)
  t590 = extract<39:32>(v5750)
  t591 = extract<31:24>(v5750)
  t592 = extract<23:16>(v5750)
  t593 = extract<15:8>(v5750)
  t594 = ((((v5424 == 1) ? 0x1 : 0x0) & ((v5544 == 1) ? 0x1 : 0x0)) & 0x1)
  t595 = zext<?>(v5796)
  t596 = (v5797 & v5684)
  t597 = extract<63:56>(v5801)
  t598 = extract<55:48>(v5801)
  t599 = extract<47:40>(v5801)
  t600 = extract<39:32>(v5801)
  t601 = extract<31:24>(v5800)
  t602 = extract<23:16>(v5800)
  t603 = extract<15:8>(v5800)
  t604 = extract<31:0>(v5840)
  t605 = extract<31:0>(v5912)
  t606 = extract<63:56>(v6021)
  t607 = extract<55:48>(v6021)
  t608 = extract<47:40>(v6021)
  t609 = extract<39:32>(v6021)
  t610 = extract<31:24>(v6021)
  t611 = extract<23:16>(v6021)
  t612 = extract<15:8>(v6021)
  t613 = (v6038 - v6045)
  t614 = ((v6053 == 1) ? 0x1 : 0x0)
  t615 = extract<31:0>(v6078)
  t616 = (v6117 - v6124)
  t617 = ((v6132 == 1) ? 0x1 : 0x0)
  t618 = extract<31:0>(v6157)
  t619 = extract<31:0>(v6134)
  t620 = (v6196 - v6213)
  t621 = ((v6221 == 1) ? 0x1 : 0x0)
  t622 = (((((v6132 == 1) ? 0x1 : 0x0) & ((v6053 == 1) ? 0x1 : 0x0)) & ((v6221 == 1) ? 0x1 : 0x0)) | 0x1)
  t623 = zext<?>(v6255)
  t624 = extract<31:24>(v6256)
  t625 = extract<23:16>(v6256)
  t626 = extract<15:8>(v6256)
  t627 = (v6256 & 0x1)
  t628 = extract<63:56>(v6267)
  t629 = extract<55:48>(v6267)
  t630 = extract<47:40>(v6267)
  t631 = extract<39:32>(v6267)
  t632 = extract<31:24>(v6266)
  t633 = extract<23:16>(v6266)
  t634 = extract<15:8>(v6266)
  t635 = extract<63:56>(v6285)
  t636 = extract<55:48>(v6285)
  t637 = extract<47:40>(v6285)
  t638 = extract<39:32>(v6285)
  t639 = extract<31:24>(v6285)
  t640 = extract<23:16>(v6285)
  t641 = extract<15:8>(v6285)
  t642 = extract<63:56>(v6854)
  t643 = extract<55:48>(v6854)
  t644 = extract<47:40>(v6854)
  t645 = extract<39:32>(v6854)
  t646 = extract<31:24>(v6854)
  t647 = extract<23:16>(v6854)
  t648 = extract<15:8>(v6854)
  t649 = extract<63:56>(v6898)
  t650 = extract<55:48>(v6898)
  t651 = extract<47:40>(v6898)
  t652 = extract<39:32>(v6898)
  t653 = extract<31:24>(v6898)
  t654 = extract<23:16>(v6898)
  t655 = extract<15:8>(v6898)
  t656 = extract<63:56>(v6862)
  t657 = extract<55:48>(v6862)
  t658 = extract<47:40>(v6862)
  t659 = extract<39:32>(v6862)
  t660 = extract<31:24>(v6862)
  t661 = extract<23:16>(v6862)
  t662 = extract<15:8>(v6862)
  t663 = extract<63:56>(v7025)
  t664 = extract<55:48>(v7025)
  t665 = extract<47:40>(v7025)
  t666 = extract<39:32>(v7025)
  t667 = extract<31:24>(v7025)
  t668 = extract<23:16>(v7025)
  t669 = extract<15:8>(v7025)
  t670 = extract<63:56>(v7399)
  t671 = extract<55:48>(v7399)
  t672 = extract<47:40>(v7399)
  t673 = extract<39:32>(v7399)
  t674 = extract<31:24>(v7399)
  t675 = extract<23:16>(v7399)
  t676 = extract<15:8>(v7399)
  t677 = extract<63:56>(v7434)
  t678 = extract<55:48>(v7434)
  t679 = extract<47:40>(v7434)
  t680 = extract<39:32>(v7434)
  t681 = extract<31:24>(v7434)
  t682 = extract<23:16>(v7434)
  t683 = extract<15:8>(v7434)
  t684 = extract<63:56>(v7469)
  t685 = extract<55:48>(v7469)
  t686 = extract<47:40>(v7469)
  t687 = extract<39:32>(v7469)
  t688 = extract<31:24>(v7469)
  t689 = extract<23:16>(v7469)
  t690 = extract<15:8>(v7469)
  t691 = extract<63:56>(v7768)
  t692 = extract<55:48>(v7768)
  t693 = extract<47:40>(v7768)
  t694 = extract<39:32>(v7768)
  t695 = extract<31:24>(v7768)
  t696 = extract<23:16>(v7768)
  t697 = extract<15:8>(v7768)
  t698 = extract<63:56>(v7646)
  t699 = extract<55:48>(v7646)
  t700 = extract<47:40>(v7646)
  t701 = extract<39:32>(v7646)
  t702 = extract<31:24>(v7646)
  t703 = extract<23:16>(v7646)
  t704 = extract<15:8>(v7646)
  t705 = extract<63:56>(v7810)
  t706 = extract<55:48>(v7810)
  t707 = extract<47:40>(v7810)
  t708 = extract<39:32>(v7810)
  t709 = extract<31:24>(v7810)
  t710 = extract<23:16>(v7810)
  t711 = extract<15:8>(v7810)
  t712 = extract<31:0>(v7879)
  t713 = (extract<31:0>(v7886) & v7895)
  t714 = ((0x1 & ((v5424 == 1) ? 0x1 : 0x0)) & (((v5668 == 1) ? 0x1 : 0x0) & ((v5544 == 1) ? 0x1 : 0x0)))
  t715 = zext<?>(v7981)
  t716 = extract<31:0>((v7923 + v7985))
  t717 = extract<31:0>(v7992)
  t718 = extract<31:0>(v8020)
  t719 = (v7906 & 0x1)
  t720 = (v7898 & v8095)
  t721 = (((((v6221 == 1) ? 0x1 : 0x0) & ((v6132 == 1) ? 0x1 : 0x0)) & ((v6053 == 1) ? 0x1 : 0x0)) | 0x1)
  t722 = zext<?>(v8175)
  t723 = (v8176 & 0x1)
  t724 = extract<7:0>(v8254)
  t725 = extract<31:24>(v8238)
  t726 = extract<23:16>(v8238)
  t727 = extract<15:8>(v8238)
  t728 = extract<7:0>(v8238)
  t729 = extract<31:0>(v8238)
  t730 = extract<15:8>(v8272)
  t731 = extract<7:0>(v8272)
  t732 = extract<15:0>(v8272)
  t733 = (v7982 * 0xffffff9a)
  t734 = (extract<7:0>(v8284) + 0xe8)
  t735 = extract<7:0>(v8319)
  t736 = extract<31:24>(v8309)
  t737 = extract<23:16>(v8309)
  t738 = extract<15:8>(v8309)
  t739 = extract<7:0>(v8309)
  t740 = extract<31:0>(v8309)
  t741 = extract<15:8>(v8337)
  t742 = extract<7:0>(v8337)
  t743 = extract<15:0>(v8337)
  t744 = extract<31:0>((0xa + v8361))
  t745 = extract<7:0>(v8429)
  t746 = extract<31:24>(v8419)
  t747 = extract<23:16>(v8419)
  t748 = extract<15:8>(v8419)
  t749 = extract<7:0>(v8419)
  t750 = extract<31:0>(v8419)
  t751 = extract<15:8>(v8447)
  t752 = extract<7:0>(v8447)
  t753 = extract<15:0>(v8447)
  t754 = extract<63:56>(v8628)
  t755 = extract<55:48>(v8628)
  t756 = extract<47:40>(v8628)
  t757 = extract<39:32>(v8628)
  t758 = extract<31:24>(v8628)
  t759 = extract<23:16>(v8628)
  t760 = extract<15:8>(v8628)
  t761 = extract<7:0>(v8769)
  t762 = (0x2 * extract<7:0>(v8769))
  t763 = (0x3 * extract<7:0>(v8769))
  t764 = (0x4 * extract<7:0>(v8769))
  t765 = (0x5 * extract<7:0>(v8769))
  t766 = (0x6 * extract<7:0>(v8769))
  t767 = (0x7 * extract<7:0>(v8769))
  t768 = (0x8 * extract<7:0>(v8769))
  t769 = (0x9 * extract<7:0>(v8769))
  t770 = (0xa * extract<7:0>(v8769))
  t771 = (0xb * extract<7:0>(v8769))
  t772 = (0xc * extract<7:0>(v8769))
  t773 = (0xd * extract<7:0>(v8769))
  t774 = (0xe * extract<7:0>(v8769))
  t775 = (0xf * extract<7:0>(v8769))
  t776 = (0x10 * extract<7:0>(v8769))
  t777 = (0x11 * extract<7:0>(v8769))
  t778 = (0x12 * extract<7:0>(v8769))
  t779 = (0x13 * extract<7:0>(v8769))
  t780 = (0x14 * extract<7:0>(v8769))
  t781 = (0x15 * extract<7:0>(v8769))
  t782 = (0x16 * extract<7:0>(v8769))
  t783 = (0x17 * extract<7:0>(v8769))
  t784 = (0x18 * extract<7:0>(v8769))
  t785 = (0x19 * extract<7:0>(v8769))
  t786 = (0x1a * extract<7:0>(v8769))
  t787 = (0x1b * extract<7:0>(v8769))
  t788 = (0x1c * extract<7:0>(v8769))
  t789 = (0x1d * extract<7:0>(v8769))
  t790 = (0x1e * extract<7:0>(v8769))
  t791 = (0x1f * extract<7:0>(v8769))
  t792 = (0x20 * extract<7:0>(v8769))
  t793 = (0x21 * extract<7:0>(v8769))
  t794 = (0x22 * extract<7:0>(v8769))
  t795 = (0x23 * extract<7:0>(v8769))
  t796 = (0x24 * extract<7:0>(v8769))
  t797 = (0x25 * extract<7:0>(v8769))
  t798 = (0x26 * extract<7:0>(v8769))
  t799 = (0x27 * extract<7:0>(v8769))
  t800 = (0x28 * extract<7:0>(v8769))
  t801 = (0x29 * extract<7:0>(v8769))
  t802 = (0x2a * extract<7:0>(v8769))
  t803 = (0x2b * extract<7:0>(v8769))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14239450c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14225d164: mov rbp, rsp
    rbp = v2770;

    // 0x14225d16e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14225d179: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14225d18b: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2057;

    // 0x14225d193: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14225d1b5: setb r15b
    r15 = t1;

    // 0x14225d1cf: mov r8, rdx
    r8 = v2877;

    // 0x14225d1d9: mov r9, rcx
    r9 = v2881;

    // 0x14225d1dc: sub r9, rbx
    r9 = t2;

    // 0x14225d1df: mov rdx, r9
    rdx = v2885;

    // 0x14225d1e2: sub rdx, rsi
    rdx = t3;

    // 0x14225d1ef: add rdi, rdx
    rdi = t4;

    // 0x14225d1f2: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14225d1fb: imul rdi, r8
    rdi = v2905;

    // 0x14225d1ff: mov rax, r8
    rax = v2879;

    // 0x14225d206: add rsi, rbx
    rsi = t5;

    // 0x14225d209: add rsi, rdi
    rsi = t6;

    // 0x14225d20c: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x14225d221: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x14225d244: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14225d253: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x14225d262: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14225d271: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x14225d29b: mov r8, r9
    r8 = v2885;

    // 0x14225d29e: sub r8, rsi
    r8 = t7;

    // 0x14225d2ab: add rdi, r8
    rdi = t8;

    // 0x14225d2be: imul rdi, rax
    rdi = v3079;

    // 0x14225d303: sub r8, rdi
    r8 = t9;

    // 0x14225d310: add r10, r8
    r10 = t10;

    // 0x14225d313: add rsi, rbx
    rsi = t11;

    // 0x14225d316: add rsi, rdi
    rsi = t12;

    // 0x14225d319: imul r10, rax
    r10 = v3195;

    // 0x14225d31d: add rsi, r10
    rsi = t13;

    // 0x14225d342: mov rsi, rcx
    rsi = v2881;

    // 0x14225d384: or r15b, r10b
    r15 = t14;

    // 0x14225d387: mov rax, r10
    rax = v3330;

    // 0x14225d395: imul r8, rsi
    r8 = v3275;

    // 0x14225d39c: mov r15, r11
    r15 = v2974;

    // 0x14225d3bf: mov r8, r9
    r8 = v2885;

    // 0x14225d3c2: sub r8, rdi
    r8 = t15;

    // 0x14225d3cf: add r10, r8
    r10 = t16;

    // 0x14225d3d2: imul r10, rsi
    r10 = v3401;

    // 0x14225d3d6: add rdi, rbx
    rdi = t17;

    // 0x14225d3d9: add rdi, r10
    rdi = t18;

    // 0x14225d3f9: mov rdi, r9
    rdi = v2885;

    // 0x14225d3fc: sub rdi, r8
    rdi = t19;

    // 0x14225d409: add r10, rdi
    r10 = t20;

    // 0x14225d40c: imul r10, rsi
    r10 = v3471;

    // 0x14225d410: add r8, rbx
    r8 = t21;

    // 0x14225d413: add r8, r10
    r8 = t22;

    // 0x14225d440: mov r10, r9
    r10 = v2885;

    // 0x14225d443: sub r10, r8
    r10 = t23;

    // 0x14225d450: add r11, r10
    r11 = t24;

    // 0x14225d453: imul r11, rsi
    r11 = v3546;

    // 0x14225d457: add r8, rbx
    r8 = t25;

    // 0x14225d45a: add r8, r11
    r8 = t26;

    // 0x14225d479: mov r10, r9
    r10 = v2885;

    // 0x14225d47c: sub r10, r8
    r10 = t27;

    // 0x14225d489: add r11, r10
    r11 = t28;

    // 0x14225d48c: imul r11, rsi
    r11 = v3616;

    // 0x14225d490: add r8, rbx
    r8 = t29;

    // 0x14225d493: add r8, r11
    r8 = t30;

    // 0x14225d4b2: mov r10, r9
    r10 = v2885;

    // 0x14225d4b5: sub r10, r8
    r10 = t31;

    // 0x14225d4c2: add r11, r10
    r11 = t32;

    // 0x14225d4c5: imul r11, rsi
    r11 = v3686;

    // 0x14225d4c9: add r8, rbx
    r8 = t33;

    // 0x14225d4cc: add r8, r11
    r8 = t34;

    // 0x14225d4eb: mov r10, r9
    r10 = v2885;

    // 0x14225d4ee: sub r10, r8
    r10 = t35;

    // 0x14225d4fb: add r11, r10
    r11 = t36;

    // 0x14225d4fe: imul r11, rsi
    r11 = v3756;

    // 0x14225d502: add r8, rbx
    r8 = t37;

    // 0x14225d505: add r8, r11
    r8 = t38;

    // 0x14225d524: mov r10, r9
    r10 = v2885;

    // 0x14225d527: sub r10, r8
    r10 = t39;

    // 0x14225d534: add r11, r10
    r11 = t40;

    // 0x14225d537: imul r11, rsi
    r11 = v3826;

    // 0x14225d53b: add r8, rbx
    r8 = t41;

    // 0x14225d53e: add r8, r11
    r8 = t42;

    // 0x14225d55d: mov r10, r9
    r10 = v2885;

    // 0x14225d560: sub r10, r8
    r10 = t43;

    // 0x14225d56d: add r11, r10
    r11 = t44;

    // 0x14225d570: imul r11, rsi
    r11 = v3896;

    // 0x14225d574: add r8, rbx
    r8 = t45;

    // 0x14225d577: add r8, r11
    r8 = t46;

    // 0x14225d597: mov r10, r9
    r10 = v2885;

    // 0x14225d59a: sub r10, r8
    r10 = t47;

    // 0x14225d5a7: add r11, r10
    r11 = t48;

    // 0x14225d5aa: imul r11, rsi
    r11 = v3966;

    // 0x14225d5ae: add r8, rbx
    r8 = t49;

    // 0x14225d5b1: add r8, r11
    r8 = t50;

    // 0x14225d5cf: mov r8, r9
    r8 = v2885;

    // 0x14225d5d2: sub r8, rdi
    r8 = t51;

    // 0x14225d5df: add r10, r8
    r10 = t52;

    // 0x14225d5e2: imul r10, rsi
    r10 = v4024;

    // 0x14225d5e6: add rdi, rbx
    rdi = t53;

    // 0x14225d5e9: add rdi, r10
    rdi = t54;

    // 0x14225d608: mov r8, r9
    r8 = v2885;

    // 0x14225d60b: sub r8, rdi
    r8 = t55;

    // 0x14225d618: add r10, r8
    r10 = t56;

    // 0x14225d61b: imul r10, rsi
    r10 = v4094;

    // 0x14225d61f: add rdi, rbx
    rdi = t57;

    // 0x14225d622: add rdi, r10
    rdi = t58;

    // 0x14225d641: mov r8, r9
    r8 = v2885;

    // 0x14225d644: sub r8, rdi
    r8 = t59;

    // 0x14225d651: add r10, r8
    r10 = t60;

    // 0x14225d654: imul r10, rsi
    r10 = v4164;

    // 0x14225d658: add rdi, rbx
    rdi = t61;

    // 0x14225d65b: add rdi, r10
    rdi = t62;

    // 0x14225d67a: mov r8, r9
    r8 = v2885;

    // 0x14225d67d: sub r8, rdi
    r8 = t63;

    // 0x14225d68a: add r10, r8
    r10 = t64;

    // 0x14225d68d: imul r10, rsi
    r10 = v4234;

    // 0x14225d691: add rdi, rbx
    rdi = t65;

    // 0x14225d694: add rdi, r10
    rdi = t66;

    // 0x14225d6b3: mov rdi, r9
    rdi = v2885;

    // 0x14225d6b6: sub rdi, r10
    rdi = t67;

    // 0x14225d6c3: add r8, rdi
    r8 = t68;

    // 0x14225d6c6: imul r8, rsi
    r8 = v4304;

    // 0x14225d6ca: add r10, rbx
    r10 = t69;

    // 0x14225d6cd: add r10, r8
    r10 = t70;

    // 0x14225d6ee: mov rsi, rbx
    rsi = v2831;

    // 0x14225d6f1: mov r8, rbx
    r8 = v2831;

    // 0x14225d6f4: sub rsi, r13
    rsi = t71;

    // 0x14225d6f7: add r11, rsi
    r11 = t72;

    // 0x14225d6fa: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2879;

    // 0x14225d6fe: imul r11, rbx
    r11 = v4374;

    // 0x14225d705: sub rcx, r11
    rcx = t73;

    // 0x14225d712: add rsi, rcx
    rsi = t74;

    // 0x14225d722: add rdx, r11
    rdx = t75;

    // 0x14225d725: sub rcx, rdx
    rcx = t76;

    // 0x14225d728: imul rsi, rax
    rsi = v4406;

    // 0x14225d72c: sub rcx, rsi
    rcx = t77;

    // 0x14225d739: add rdi, rcx
    rdi = t78;

    // 0x14225d73c: add r11, r13
    r11 = t79;

    // 0x14225d73f: add r11, rsi
    r11 = t80;

    // 0x14225d742: mov rax, qword ptr [rbp - 0x20]
    rax = v3155;

    // 0x14225d746: imul rdi, rax
    rdi = v4453;

    // 0x14225d74a: add r11, rdi
    r11 = t81;

    // 0x14225d781: imul rsi, rbx
    rsi = v4538;

    // 0x14225d7b8: mov rsi, rax
    rsi = v4477;

    // 0x14225d7bb: imul rdi, rax
    rdi = v4577;

    // 0x14225d7d3: mov rcx, r9
    rcx = v2885;

    // 0x14225d7d6: sub rcx, rax
    rcx = t82;

    // 0x14225d7e3: add rdx, rcx
    rdx = t83;

    // 0x14225d7e6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3300;

    // 0x14225d7ea: or rcx, rsi
    rcx = v4611;

    // 0x14225d7ed: imul rdx, rcx
    rdx = v4657;

    // 0x14225d7f8: add rax, r8
    rax = t84;

    // 0x14225d7fb: add rax, rdx
    rax = t85;

    // 0x14225d80f: sub r9, rax
    r9 = t86;

    // 0x14225d81c: add rdx, r9
    rdx = t87;

    // 0x14225d81f: imul rdx, rcx
    rdx = v4735;

    // 0x14225d823: add rax, r8
    rax = t88;

    // 0x14225d826: add rax, rdx
    rax = t89;

    // 0x14225d837: mov r15, qword ptr [rbp - 0x18]
    r15 = v2913;

    // 0x14225d83b: mov rdi, r15
    rdi = v4776;

    // 0x14225d83e: xor rdi, r8
    rdi = t90;

    // 0x14225d841: imul rdi, r8
    rdi = t91;

    // 0x14225d845: mov rdx, rdi
    rdx = v4787;

    // 0x14225d848: shr rdx, 0x3c
    rdx = t92;

    // 0x14225d853: mov rbx, rdi
    rbx = v4787;

    // 0x14225d858: shr rbx, cl
    rbx = t93;

    // 0x14225d85b: mov ecx, edx
    rcx = t94;

    // 0x14225d85d: shr rbx, cl
    rbx = t95;

    // 0x14225d860: xor rbx, rdi
    rbx = t96;

    // 0x14225d871: mov r12, r15
    r12 = v4776;

    // 0x14225d874: xor r12, rsi
    r12 = t97;

    // 0x14225d877: imul r12, rsi
    r12 = t98;

    // 0x14225d87b: mov rdx, r12
    rdx = v4867;

    // 0x14225d87e: shr rdx, 0x3c
    rdx = t99;

    // 0x14225d882: mov r9, r12
    r9 = v4867;

    // 0x14225d887: shr r9, cl
    r9 = t100;

    // 0x14225d88a: mov ecx, edx
    rcx = t101;

    // 0x14225d88c: shr r9, cl
    r9 = t102;

    // 0x14225d88f: imul rbx, r8
    rbx = t103;

    // 0x14225d89d: mov rdx, r15
    rdx = v4776;

    // 0x14225d8a0: xor rdx, r10
    rdx = t104;

    // 0x14225d8a3: imul rdx, r10
    rdx = t105;

    // 0x14225d8a7: mov rdi, rdx
    rdi = v4916;

    // 0x14225d8aa: shr rdi, 0x3c
    rdi = t106;

    // 0x14225d8ae: mov r8, rdx
    r8 = v4916;

    // 0x14225d8b3: shr r8, cl
    r8 = t107;

    // 0x14225d8b6: mov ecx, edi
    rcx = t108;

    // 0x14225d8b8: shr r8, cl
    r8 = t109;

    // 0x14225d8bb: xor r9, r12
    r9 = t110;

    // 0x14225d8be: imul r9, rsi
    r9 = t111;

    // 0x14225d8c2: xor r8, rdx
    r8 = t112;

    // 0x14225d8c5: imul r8, r10
    r8 = t113;

    // 0x14225d8c9: xor r8, r9
    r8 = t114;

    // 0x14225d8d6: mov rdi, r15
    rdi = v4776;

    // 0x14225d8d9: xor rdi, rsi
    rdi = t115;

    // 0x14225d8dc: imul rdi, rsi
    rdi = t116;

    // 0x14225d8e0: mov rdx, rdi
    rdx = v4990;

    // 0x14225d8e3: shr rdx, 0x3c
    rdx = t117;

    // 0x14225d8e7: mov r10, rdi
    r10 = v4990;

    // 0x14225d8ec: shr r10, cl
    r10 = t118;

    // 0x14225d8ef: mov ecx, edx
    rcx = t119;

    // 0x14225d8f1: shr r10, cl
    r10 = t120;

    // 0x14225d8fe: xor rcx, r8
    rcx = t121;

    // 0x14225d901: xor r10, rdi
    r10 = t122;

    // 0x14225d904: imul r10, rsi
    r10 = t123;

    // 0x14225d908: xor r10, r9
    r10 = t124;

    // 0x14225d915: xor rdx, r10
    rdx = t125;

    // 0x14225d918: xor rbx, r9
    rbx = t126;

    // 0x14225d92c: add rdi, rbx
    rdi = t127;

    // 0x14225d932: or rdx, rcx
    rdx = t128;

    // 0x14225d935: sete r8b
    r8 = t129;

    // 0x14225d943: mov rcx, r15
    rcx = v4776;

    // 0x14225d946: xor rcx, rsi
    rcx = t130;

    // 0x14225d949: imul rcx, rsi
    rcx = t131;

    // 0x14225d94d: mov rdx, rcx
    rdx = v5115;

    // 0x14225d950: shr rdx, 0x3c
    rdx = t132;

    // 0x14225d954: mov r10, rcx
    r10 = v5115;

    // 0x14225d957: mov rbx, rcx
    rbx = v5115;

    // 0x14225d95c: shr r10, cl
    r10 = t133;

    // 0x14225d95f: mov ecx, edx
    rcx = t134;

    // 0x14225d961: shr r10, cl
    r10 = t135;

    // 0x14225d964: xor r10, rbx
    r10 = t136;

    // 0x14225d967: imul r10, rsi
    r10 = t137;

    // 0x14225d96b: xor r10, r9
    r10 = t138;

    // 0x14225d97d: sete sil
    rsi = t139;

    // 0x14225d98b: mov r15, qword ptr [rbp - 0x38]
    r15 = v2959;

    // 0x14225d98f: mov rdx, r15
    rdx = v5190;

    // 0x14225d992: xor rdx, r13
    rdx = t140;

    // 0x14225d995: imul rdx, r13
    rdx = t141;

    // 0x14225d999: mov rbx, rdx
    rbx = v5201;

    // 0x14225d99c: shr rbx, 0x3c
    rbx = t142;

    // 0x14225d9a7: mov r12, rdx
    r12 = v5201;

    // 0x14225d9ac: shr r12, cl
    r12 = t143;

    // 0x14225d9af: mov ecx, ebx
    rcx = t144;

    // 0x14225d9b1: shr r12, cl
    r12 = t145;

    // 0x14225d9b4: and esi, r8d
    rsi = t146;

    // 0x14225d9c8: mov r10, r15
    r10 = v5190;

    // 0x14225d9cb: xor r10, r9
    r10 = t147;

    // 0x14225d9ce: imul r10, r9
    r10 = t148;

    // 0x14225d9d2: mov r8, r10
    r8 = v5282;

    // 0x14225d9d5: shr r8, 0x3c
    r8 = t149;

    // 0x14225d9d9: mov rbx, r10
    rbx = v5282;

    // 0x14225d9de: shr rbx, cl
    rbx = t150;

    // 0x14225d9e1: mov ecx, r8d
    rcx = t151;

    // 0x14225d9e4: shr rbx, cl
    rbx = t152;

    // 0x14225d9e7: xor r12, rdx
    r12 = t153;

    // 0x14225d9ea: imul r12, r13
    r12 = t154;

    // 0x14225d9ee: xor rbx, r10
    rbx = t155;

    // 0x14225d9f1: imul rbx, r9
    rbx = t156;

    // 0x14225d9f5: imul rdi, rsi
    rdi = t157;

    // 0x14225da09: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2879;

    // 0x14225da1d: sub r9, rdi
    r9 = t158;

    // 0x14225da20: imul r9, rcx
    r9 = v5390;

    // 0x14225da24: xor r12, rbx
    r12 = t159;

    // 0x14225da36: sete dl
    rdx = t160;

    // 0x14225da39: mov r12, rdx
    r12 = v5426;

    // 0x14225da4d: mov r8, r15
    r8 = v5190;

    // 0x14225da50: mov r13, r15
    r13 = v5190;

    // 0x14225da53: xor r8, r14
    r8 = t161;

    // 0x14225da56: imul r8, r14
    r8 = t162;

    // 0x14225da5a: mov rdx, r8
    rdx = v5454;

    // 0x14225da5d: shr rdx, 0x3c
    rdx = t163;

    // 0x14225da61: mov r10, r8
    r10 = v5454;

    // 0x14225da66: shr r10, cl
    r10 = t164;

    // 0x14225da69: mov ecx, edx
    rcx = t165;

    // 0x14225da6b: shr r10, cl
    r10 = t166;

    // 0x14225da78: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4324;

    // 0x14225da80: xor r10, r8
    r10 = t167;

    // 0x14225da83: imul r10, r14
    r10 = t168;

    // 0x14225da87: xor r10, rbx
    r10 = t169;

    // 0x14225da99: sete dl
    rdx = t170;

    // 0x14225da9c: mov r15d, edx
    r15 = t171;

    // 0x14225daaf: mov r8, r13
    r8 = v5445;

    // 0x14225dab2: xor r8, r14
    r8 = t172;

    // 0x14225dab5: imul r8, r14
    r8 = t173;

    // 0x14225dab9: mov rdx, r8
    rdx = v5569;

    // 0x14225dabc: shr rdx, 0x3c
    rdx = t174;

    // 0x14225dac0: mov r10, r8
    r10 = v5569;

    // 0x14225dac5: shr r10, cl
    r10 = t175;

    // 0x14225dac8: mov ecx, edx
    rcx = t176;

    // 0x14225daca: shr r10, cl
    r10 = t177;

    // 0x14225dad7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4617;

    // 0x14225dadf: xor r10, r8
    r10 = t178;

    // 0x14225dae2: imul r10, r14
    r10 = t179;

    // 0x14225dae6: mov r14d, r12d
    r14 = t180;

    // 0x14225dae9: and r14b, r15b
    r14 = t181;

    // 0x14225daec: and r14b, sil
    r14 = t182;

    // 0x14225daef: xor r10, rbx
    r10 = t183;

    // 0x14225db0b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4697;

    // 0x14225db0f: mov r8b, byte ptr [rcx + rsi]
    r8 = t184;

    // 0x14225db1d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4755;

    // 0x14225db21: mov r15b, byte ptr [rcx + rsi]
    r15 = t185;

    // 0x14225db25: sete dl
    rdx = t186;

    // 0x14225db28: mov r12d, edx
    r12 = t187;

    // 0x14225db3b: mov r10, r13
    r10 = v5445;

    // 0x14225db3e: xor r10, rsi
    r10 = t188;

    // 0x14225db41: imul r10, rsi
    r10 = t189;

    // 0x14225db45: mov rdx, r10
    rdx = v5705;

    // 0x14225db48: shr rdx, 0x3c
    rdx = t190;

    // 0x14225db4c: mov r11, r10
    r11 = v5705;

    // 0x14225db51: shr r11, cl
    r11 = t191;

    // 0x14225db54: mov ecx, edx
    rcx = t192;

    // 0x14225db56: shr r11, cl
    r11 = t193;

    // 0x14225db59: xor r11, r10
    r11 = t194;

    // 0x14225db5c: imul r11, rsi
    r11 = t195;

    // 0x14225db60: xor r11, rbx
    r11 = t196;

    // 0x14225db67: add r9, rdi
    r9 = t197;

    // 0x14225db6a: mov rax, r11
    rax = v5750;

    // 0x14225db6d: sub rax, r9
    rax = t198;

    // 0x14225db7a: add r11, rax
    r11 = t199;

    // 0x14225db7d: movzx eax, r14b
    rax = t200;

    // 0x14225db81: and eax, r12d
    rax = t201;

    // 0x14225db88: imul r11, rax
    r11 = t202;

    // 0x14225db96: mov rbx, r13
    rbx = v5445;

    // 0x14225db99: xor rbx, rsi
    rbx = t203;

    // 0x14225db9c: imul rbx, rsi
    rbx = t204;

    // 0x14225dba0: mov rdx, rbx
    rdx = v5834;

    // 0x14225dba3: shr rdx, 0x3c
    rdx = t205;

    // 0x14225dba7: mov r12, qword ptr [rbp - 0x48]
    r12 = v2833;

    // 0x14225dbb2: mov rdi, rbx
    rdi = v5834;

    // 0x14225dbb7: shr rdi, cl
    rdi = t206;

    // 0x14225dbba: mov ecx, edx
    rcx = t207;

    // 0x14225dbbc: shr rdi, cl
    rdi = t208;

    // 0x14225dbbf: add r11, r9
    r11 = t209;

    // 0x14225dbcc: mov r10, r13
    r10 = v5445;

    // 0x14225dbcf: xor r10, r9
    r10 = t210;

    // 0x14225dbd2: imul r10, r9
    r10 = t211;

    // 0x14225dbd6: mov rdx, r10
    rdx = v5906;

    // 0x14225dbd9: shr rdx, 0x3c
    rdx = t212;

    // 0x14225dbdd: mov r14, r10
    r14 = v5906;

    // 0x14225dbe2: shr r14, cl
    r14 = t213;

    // 0x14225dbe5: mov ecx, edx
    rcx = t214;

    // 0x14225dbe7: shr r14, cl
    r14 = t215;

    // 0x14225dbea: xor rdi, rbx
    rdi = t216;

    // 0x14225dbed: imul rdi, rsi
    rdi = t217;

    // 0x14225dbf1: xor r14, r10
    r14 = t218;

    // 0x14225dbf4: imul r14, r9
    r14 = t219;

    // 0x14225dbf8: xor r8b, 1
    r8 = t220;

    // 0x14225dbfc: xor r15b, 1
    r15 = t221;

    // 0x14225dc00: and r15b, r8b
    r15 = t221;

    // 0x14225dc0a: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3330;

    // 0x14225dc1d: sub rdx, r11
    rdx = t222;

    // 0x14225dc27: imul rdx, rcx
    rdx = v6000;

    // 0x14225dc2b: mov r12, rdx
    r12 = v6021;

    // 0x14225dc32: xor r14, rdi
    r14 = t223;

    // 0x14225dc42: sete sil
    rsi = t224;

    // 0x14225dc54: mov r9, r13
    r9 = v5445;

    // 0x14225dc57: xor r9, r8
    r9 = t225;

    // 0x14225dc5a: imul r9, r8
    r9 = t226;

    // 0x14225dc5e: mov rdx, r9
    rdx = v6072;

    // 0x14225dc61: shr rdx, 0x3c
    rdx = t227;

    // 0x14225dc65: mov r10, r9
    r10 = v6072;

    // 0x14225dc6a: shr r10, cl
    r10 = t228;

    // 0x14225dc6d: mov ecx, edx
    rcx = t229;

    // 0x14225dc6f: shr r10, cl
    r10 = t230;

    // 0x14225dc72: xor r10, r9
    r10 = t231;

    // 0x14225dc75: imul r10, r8
    r10 = t232;

    // 0x14225dc79: xor r10, rdi
    r10 = t233;

    // 0x14225dc89: sete r14b
    r14 = t234;

    // 0x14225dc9b: mov r9, r13
    r9 = v5445;

    // 0x14225dc9e: xor r9, r8
    r9 = t235;

    // 0x14225dca1: imul r9, r8
    r9 = t236;

    // 0x14225dca5: mov rdx, r9
    rdx = v6151;

    // 0x14225dca8: shr rdx, 0x3c
    rdx = t237;

    // 0x14225dcac: mov r10, r9
    r10 = v6151;

    // 0x14225dcb1: shr r10, cl
    r10 = t238;

    // 0x14225dcb4: mov ecx, edx
    rcx = t239;

    // 0x14225dcb6: shr r10, cl
    r10 = t240;

    // 0x14225dcb9: xor r10, r9
    r10 = t241;

    // 0x14225dcbc: imul r10, r8
    r10 = t242;

    // 0x14225dcc0: xor r10, rdi
    r10 = t243;

    // 0x14225dcc3: mov eax, r14d
    rax = t244;

    // 0x14225dcc6: and al, sil
    rax = t245;

    // 0x14225dcd6: sete cl
    rcx = t246;

    // 0x14225dcdc: and al, cl
    rax = t247;

    // 0x14225dcde: or al, r15b
    rax = t248;

    // 0x14225dce1: lea rdi, [r11 + r12]
    rdi = t249;

    // 0x14225dcef: sub rcx, rdi
    rcx = t250;

    // 0x14225dcf2: movzx eax, al
    rax = t251;

    // 0x14225dcfb: and eax, ebx
    rax = t252;

    // 0x14225dd04: imul rcx, rax
    rcx = t253;

    // 0x14225dd0f: add rdi, rcx
    rdi = t254;

    // 0x14225dd1c: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2818;

    // 0x14225dd20: mov r12, rsi
    r12 = v6310;

    // 0x14225dd2a: mov rdx, r12
    rdx = v6321;

    // 0x14225dd31: mov r15, qword ptr [rbp - 0x48]
    r15 = v2833;

    // 0x14225dd3c: mov r9, r12
    r9 = v6321;

    // 0x14225dd53: sub r8, rdi
    r8 = t255;

    // 0x14225dd60: mov r10, rsi
    r10 = v6310;

    // 0x14225dd6a: mov rdx, r10
    rdx = v6394;

    // 0x14225dd71: mov r14, r10
    r14 = v6394;

    // 0x14225dd8c: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3155;

    // 0x14225dd9c: imul r8, rcx
    r8 = v6375;

    // 0x14225ddb5: mov r13, rdx
    r13 = v6501;

    // 0x14225ddc9: mov r10, rsi
    r10 = v6310;

    // 0x14225ddd3: mov rdx, r10
    rdx = v6527;

    // 0x14225ddda: mov r15, r10
    r15 = v6527;

    // 0x14225de0e: mov r10, rsi
    r10 = v6310;

    // 0x14225de18: mov rdx, r10
    rdx = v6605;

    // 0x14225de1f: mov r12, r10
    r12 = v6605;

    // 0x14225de64: mov rdx, rsi
    rdx = v6700;

    // 0x14225de6b: mov r12, rsi
    r12 = v6700;

    // 0x14225de82: sub r12, r11
    r12 = t256;

    // 0x14225de85: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6021;

    // 0x14225de89: sub r12, rcx
    r12 = t257;

    // 0x14225de8c: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6285;

    // 0x14225de93: sub r12, rdx
    r12 = t258;

    // 0x14225de96: sub r12, r8
    r12 = t259;

    // 0x14225dea3: add rax, r12
    rax = t260;

    // 0x14225dea6: add r11, qword ptr [rbp - 0x90]
    r11 = t261;

    // 0x14225dead: add r11, rcx
    r11 = t262;

    // 0x14225deb0: add r11, rdx
    r11 = t263;

    // 0x14225deb3: add r11, r8
    r11 = t264;

    // 0x14225dec0: add rcx, r11
    rcx = t265;

    // 0x14225dece: mov r11, rdx
    r11 = v6841;

    // 0x14225ded1: add rcx, rax
    rcx = v6831;

    // 0x14225ded4: mov r10, rcx
    r10 = v6854;

    // 0x14225dedb: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2805;

    // 0x14225dedf: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3045;

    // 0x14225dee6: sub rsi, r8
    rsi = v6875;

    // 0x14225dee9: mov rax, qword ptr [rbp - 0x10]
    rax = v6008;

    // 0x14225def1: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5801;

    // 0x14225def5: or rax, rdi
    rax = t266;

    // 0x14225defc: imul rax, rsi
    rax = t267;

    // 0x14225df00: add r8, rax
    r8 = v6916;

    // 0x14225df0d: sub rcx, r8
    rcx = t268;

    // 0x14225df10: mov r13, qword ptr [rbp - 0xc8]
    r13 = v6267;

    // 0x14225df17: imul rcx, r13
    rcx = t269;

    // 0x14225df1b: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3233;

    // 0x14225df22: sub rdx, r8
    rdx = t270;

    // 0x14225df25: add r8, rcx
    r8 = t271;

    // 0x14225df28: sub rdx, rcx
    rdx = t272;

    // 0x14225df2b: add rcx, rax
    rcx = t273;

    // 0x14225df2e: mov rax, rsi
    rax = v6879;

    // 0x14225df31: sub rax, rcx
    rax = t274;

    // 0x14225df34: imul rdx, qword ptr [rbp - 0x28]
    rdx = v6962;

    // 0x14225df39: add r8, rdx
    r8 = t275;

    // 0x14225df3c: sub rax, rdx
    rax = t276;

    // 0x14225df3f: mov rdx, r11
    rdx = v6852;

    // 0x14225df4a: add rax, r8
    rax = v6992;

    // 0x14225df4d: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2673;

    // 0x14225df58: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3002;

    // 0x14225df62: mov r8, qword ptr [rbp - 0x38]
    r8 = v2959;

    // 0x14225df66: sub r8, rcx
    r8 = v7061;

    // 0x14225df74: or r10, rdx
    r10 = v7008;

    // 0x14225df77: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3125;

    // 0x14225df7e: or rdx, r10
    rdx = v7082;

    // 0x14225df85: add rdx, rcx
    rdx = v7059;

    // 0x14225df92: mov r12, qword ptr [rbp - 0x100]
    r12 = v2989;

    // 0x14225df99: sub r12, r8
    r12 = v7114;

    // 0x14225dfa1: mov r15, qword ptr [rbp - 0x78]
    r15 = v2976;

    // 0x14225dfa5: sbb r15, r14
    r15 = v7126;

    // 0x14225dfb3: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3155;

    // 0x14225dfbe: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v6501;

    // 0x14225dfca: mov r9, qword ptr [rbp - 0x48]
    r9 = v2833;

    // 0x14225dfd7: or rcx, rdx
    rcx = v7183;

    // 0x14225dfea: or rcx, rsi
    rcx = v7226;

    // 0x14225dfed: or rcx, rdi
    rcx = t277;

    // 0x14225dff0: or rcx, r13
    rcx = t278;

    // 0x14225dff3: mov rax, rcx
    rax = v7247;

    // 0x14225dff9: mov rdi, r15
    rdi = v7128;

    // 0x14225e000: add rdx, rdi
    rdx = v7263;

    // 0x14225e003: add rax, r8
    rax = v7112;

    // 0x14225e021: imul rax, qword ptr [rbp - 0xd0]
    rax = t279;

    // 0x14225e033: mov rcx, r11
    rcx = v7057;

    // 0x14225e036: mov r8, r11
    r8 = v7057;

    // 0x14225e03d: add rax, rcx
    rax = v7315;

    // 0x14225e04a: add rcx, rax
    rcx = t280;

    // 0x14225e04d: mov r9, qword ptr [rbp - 0x40]
    r9 = v3300;

    // 0x14225e051: mov r11, qword ptr [rbp - 0x28]
    r11 = v6460;

    // 0x14225e055: or r9, r11
    r9 = v7349;

    // 0x14225e058: or r9, r10
    r9 = v7351;

    // 0x14225e05b: or r9, r13
    r9 = t281;

    // 0x14225e05e: mov rbx, qword ptr [rbp - 0x70]
    rbx = v6898;

    // 0x14225e062: or rbx, r13
    rbx = t282;

    // 0x14225e06f: imul rdx, qword ptr [rbp - 0xa8]
    rdx = t283;

    // 0x14225e081: add rsi, rdx
    rsi = t284;

    // 0x14225e084: mov r10, qword ptr [rbp - 0x18]
    r10 = v5370;

    // 0x14225e088: imul rsi, r10
    rsi = v7389;

    // 0x14225e090: sub rdx, rsi
    rdx = t285;

    // 0x14225e09d: add rsi, rdx
    rsi = t286;

    // 0x14225e0a0: mov r14, qword ptr [rbp - 0x30]
    r14 = v5801;

    // 0x14225e0a4: imul rsi, r14
    rsi = t287;

    // 0x14225e0ac: sub rdx, rsi
    rdx = t288;

    // 0x14225e0b9: add r15, rdx
    r15 = t289;

    // 0x14225e0bc: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6008;

    // 0x14225e0c0: imul r15, rsi
    r15 = v7459;

    // 0x14225e0c8: sub rdx, r15
    rdx = t290;

    // 0x14225e0d5: add r12, rdx
    r12 = t291;

    // 0x14225e0d8: imul r12, r13
    r12 = t292;

    // 0x14225e0dc: mov rax, r13
    rax = v6938;

    // 0x14225e0df: or rax, rsi
    rax = t293;

    // 0x14225e105: imul rcx, r10
    rcx = v7339;

    // 0x14225e109: add rsi, rcx
    rsi = v7538;

    // 0x14225e10c: sub rdi, rcx
    rdi = t294;

    // 0x14225e10f: sub r13, rcx
    r13 = t294;

    // 0x14225e112: mov rcx, r14
    rcx = v7432;

    // 0x14225e115: imul rcx, rdi
    rcx = t295;

    // 0x14225e119: sub r13, rcx
    r13 = t296;

    // 0x14225e11c: imul r13, rax
    r13 = t297;

    // 0x14225e12a: imul r8, r9
    r8 = t298;

    // 0x14225e138: add rax, r8
    rax = t299;

    // 0x14225e13b: sub rdx, r12
    rdx = t300;

    // 0x14225e148: add r15, rdx
    r15 = t301;

    // 0x14225e14b: mov r10, r11
    r10 = v7349;

    // 0x14225e14e: imul r15, r11
    r15 = v7610;

    // 0x14225e152: sub rdx, r15
    rdx = t302;

    // 0x14225e15f: add r8, rdx
    r8 = t303;

    // 0x14225e162: mov r14, r8
    r14 = v7634;

    // 0x14225e165: mov r8, qword ptr [rbp - 0x110]
    r8 = v3015;

    // 0x14225e16c: imul rax, r8
    rax = t304;

    // 0x14225e170: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3028;

    // 0x14225e177: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3233;

    // 0x14225e17e: sub rdx, r9
    rdx = v7650;

    // 0x14225e181: mov r11, rbx
    r11 = v7374;

    // 0x14225e184: imul r11, rdx
    r11 = t305;

    // 0x14225e188: sub r8, r9
    r8 = v7644;

    // 0x14225e18b: sub r8, r11
    r8 = t306;

    // 0x14225e18e: imul r8, r10
    r8 = v7676;

    // 0x14225e192: sub rdx, r11
    rdx = t307;

    // 0x14225e195: sub rdx, r8
    rdx = t308;

    // 0x14225e198: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6852;

    // 0x14225e1a8: or rbx, r10
    rbx = v7618;

    // 0x14225e1ab: add rsi, rcx
    rsi = t309;

    // 0x14225e1ae: sub rdi, rcx
    rdi = t310;

    // 0x14225e1b1: add rsi, r13
    rsi = t311;

    // 0x14225e1b4: sub rdi, r13
    rdi = t312;

    // 0x14225e1b7: imul rdi, rbx
    rdi = v7756;

    // 0x14225e1bb: add rdi, rsi
    rdi = t313;

    // 0x14225e1be: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2673;

    // 0x14225e1d0: lea rax, [r11 + r9]
    rax = v7664;

    // 0x14225e1d4: add rax, r8
    rax = t314;

    // 0x14225e1d7: add rdx, rax
    rdx = v7802;

    // 0x14225e1eb: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2792;

    // 0x14225e1f5: add r13, qword ptr [rbp - 0xe0]
    r13 = t315;

    // 0x14225e1fc: mov r8, qword ptr [rbp - 0x48]
    r8 = v2833;

    // 0x14225e207: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2879;

    // 0x14225e20e: mov al, 0x63
    rax = t316;

    // 0x14225e210: sub al, r13b
    rax = t317;

    // 0x14225e213: mul cl
    rax = t318;

    // 0x14225e215: mov edx, eax
    rdx = t319;

    // 0x14225e217: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5426;

    // 0x14225e21e: and sil, r9b
    rsi = t320;

    // 0x14225e221: mov eax, dword ptr [rbp - 0x98]
    rax = t321;

    // 0x14225e227: and r9d, eax
    r9 = t322;

    // 0x14225e22a: mov r10d, dword ptr [rbp - 0x9c]
    r10 = t323;

    // 0x14225e231: and al, r10b
    rax = t324;

    // 0x14225e234: and sil, al
    rsi = t325;

    // 0x14225e237: add dl, r13b
    rdx = t326;

    // 0x14225e23a: mov al, 0x9c
    rax = t327;

    // 0x14225e23c: sub al, dl
    rax = t328;

    // 0x14225e24d: sub bl, dl
    rbx = t329;

    // 0x14225e25f: sub dil, dl
    rdi = t330;

    // 0x14225e262: movzx r14d, sil
    r14 = t331;

    // 0x14225e266: mul r14b
    rax = t332;

    // 0x14225e269: lea esi, [rdx + rax]
    rsi = t333;

    // 0x14225e26c: sub bl, al
    rbx = t334;

    // 0x14225e26e: sub dil, al
    rdi = t335;

    // 0x14225e271: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3330;

    // 0x14225e27b: mov eax, ebx
    rax = t336;

    // 0x14225e27d: mul r8b
    rax = t337;

    // 0x14225e280: mov ebx, eax
    rbx = t338;

    // 0x14225e282: mov eax, dword ptr [rbp - 0x94]
    rax = t251;

    // 0x14225e288: and al, dl
    rax = t339;

    // 0x14225e28a: mov r8, rdx
    r8 = v8008;

    // 0x14225e28d: sub dil, bl
    rdi = t340;

    // 0x14225e290: mul dil
    rax = t341;

    // 0x14225e293: add sil, bl
    rsi = t342;

    // 0x14225e296: add al, sil
    rax = t343;

    // 0x14225e299: shr r13, 8
    r13 = t344;

    // 0x14225e2a7: sub rdx, r13
    rdx = t345;

    // 0x14225e2aa: imul rdx, qword ptr [rbp - 0x18]
    rdx = v8075;

    // 0x14225e2af: add rdx, r13
    rdx = t346;

    // 0x14225e2b2: and r10d, dword ptr [rbp - 0x50]
    r10 = t347;

    // 0x14225e2b6: and r9d, r10d
    r9 = t348;

    // 0x14225e2c3: sub rdi, rdx
    rdi = t349;

    // 0x14225e2c6: imul rdi, r9
    rdi = t350;

    // 0x14225e2ce: sub rcx, rdx
    rcx = t351;

    // 0x14225e2d1: sub rcx, rdi
    rcx = t352;

    // 0x14225e2d4: imul rcx, qword ptr [rbp - 0x20]
    rcx = v8140;

    // 0x14225e2d9: mov bl, byte ptr [rbp - 3]
    rbx = t353;

    // 0x14225e2dc: and bl, byte ptr [rbp - 5]
    rbx = t354;

    // 0x14225e2df: and bl, byte ptr [rbp - 6]
    rbx = t355;

    // 0x14225e2e2: or bl, byte ptr [rbp - 4]
    rbx = t356;

    // 0x14225e2e5: movzx ebx, bl
    rbx = t357;

    // 0x14225e2e8: and ebx, r8d
    rbx = t358;

    // 0x14225e2ef: sub r11, rdx
    r11 = t359;

    // 0x14225e2f2: add rdx, rdi
    rdx = t360;

    // 0x14225e2f5: sub r11, rdi
    r11 = t361;

    // 0x14225e2f8: add rdx, rcx
    rdx = t362;

    // 0x14225e2fb: sub r11, rcx
    r11 = t363;

    // 0x14225e2fe: imul r11, rbx
    r11 = t364;

    // 0x14225e302: add r11, rdx
    r11 = t365;

    // 0x14225e305: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2673;

    // 0x14225e30f: mov rax, r11
    rax = v8238;

    // 0x14225e312: shr rax, 0x30
    rax = t366;

    // 0x14225e323: shr r11, 0x20
    r11 = t367;

    // 0x14225e32f: imul eax, r14d, -0x66
    rax = t368;

    // 0x14225e333: add al, 0xe8
    rax = t369;

    // 0x14225e345: imul rax, r9
    rax = t370;

    // 0x14225e353: add rcx, rax
    rcx = t371;

    // 0x14225e356: mov rax, rcx
    rax = v8309;

    // 0x14225e359: shr rax, 0x30
    rax = t372;

    // 0x14225e369: shr rcx, 0x20
    rcx = t373;

    // 0x14225e37e: mov rax, qword ptr [rbp - 0x90]
    rax = v2792;

    // 0x14225e388: add rcx, qword ptr [rbp - 0x60]
    rcx = t374;

    // 0x14225e399: lea edi, [rcx + 0xa]
    rdi = t375;

    // 0x14225e39c: mov eax, r14d
    rax = t331;

    // 0x14225e39f: mul dil
    rax = t376;

    // 0x14225e3a2: add al, 0xf6
    rax = t377;

    // 0x14225e3aa: shr rcx, 8
    rcx = t378;

    // 0x14225e3ae: sub rcx, rdx
    rcx = t379;

    // 0x14225e3b1: imul rcx, r9
    rcx = t380;

    // 0x14225e3b5: add rcx, rdx
    rcx = t381;

    // 0x14225e3b8: mov rax, rcx
    rax = v8419;

    // 0x14225e3bb: shr rax, 0x30
    rax = t382;

    // 0x14225e3cb: shr rcx, 0x20
    rcx = t383;

    // 0x14225e3ea: imul rax, qword ptr [rbp - 0xa8]
    rax = t384;

    // 0x14225e3f2: add rax, qword ptr [rbp - 0x108]
    rax = t385;

    // 0x14225e3f9: add rax, qword ptr [rbp - 0x40]
    rax = t386;

    // 0x14225e3fd: add rax, qword ptr [rbp - 0x38]
    rax = t387;

    // 0x14225e401: add rax, qword ptr [rbp - 0x78]
    rax = t388;

    // 0x14225e405: add rax, r12
    rax = t389;

    // 0x14225e408: add rax, r15
    rax = t390;

    // 0x14225e40b: add rax, qword ptr [rbp - 0x10]
    rax = v8516;

    // 0x14225e419: add rcx, rax
    rcx = t391;

    // 0x14225e41c: add rcx, qword ptr [rbp - 0x68]
    rcx = t392;

    // 0x14225e420: mov r12, rsi
    r12 = v8246;

    // 0x14225e42a: pop rbp
    rbp = v2057;

    // 0x1403cacd0: mov rsp, r12
    rsp = v8550;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7025;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v7102;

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
    rax = v7768;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7646;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7810;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400558f4: mov rax, rcx
    rax = v8578;

    // 0x1400558f7: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140055901: mov r9, rcx
    r9 = v8578;

    // 0x140055904: imul r9, r8
    r9 = t393;

    // 0x140055908: mov r10, r9
    r10 = v8694;

    // 0x14005590b: shr r10, 0x20
    r10 = t394;

    // 0x14005590f: mov rcx, r9
    rcx = v8694;

    // 0x140055912: shr rcx, 0x3c
    rcx = t395;

    // 0x140055916: shr r10, cl
    r10 = t396;

    // 0x140055919: xor r10, r9
    r10 = t397;

    // 0x14005591c: imul r10, r8
    r10 = t398;

    // 0x140055920: xor r10, rax
    r10 = t399;

    // 0x140055923: mov bl, byte ptr [rdx + 8]
    rbx = t400;

    // 0x140055926: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140055939: imul rdx, r10
    rdx = t401;

    // 0x140055947: xor rcx, rax
    rcx = t402;

    // 0x14005594a: xor rcx, rdx
    rcx = t403;

    // 0x140055957: imul rax, r10
    rax = t404;

    // 0x140055962: sub rdx, rax
    rdx = t405;

    // 0x140055965: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t406;
    *(uint8_t*)0x7fff001fee4e = t407;
    *(uint8_t*)0x7fff001fee4d = t408;
    *(uint8_t*)0x7fff001fee4c = t409;
    *(uint8_t*)0x7fff001fee4b = t410;
    *(uint8_t*)0x7fff001fee4a = t411;
    *(uint8_t*)0x7fff001fee49 = t412;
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
    *(uint8_t*)0x7fff001fee77 = t413;
    *(uint8_t*)0x7fff001fee76 = t414;
    *(uint8_t*)0x7fff001fee75 = t415;
    *(uint8_t*)0x7fff001fee74 = t416;
    *(uint8_t*)0x7fff001fee73 = t417;
    *(uint8_t*)0x7fff001fee72 = t418;
    *(uint8_t*)0x7fff001fee71 = t419;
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
    *(uint8_t*)0x7fff001fee97 = t420;
    *(uint8_t*)0x7fff001fee96 = t421;
    *(uint8_t*)0x7fff001fee95 = t422;
    *(uint8_t*)0x7fff001fee94 = t423;
    *(uint8_t*)0x7fff001fee93 = t424;
    *(uint8_t*)0x7fff001fee92 = t425;
    *(uint8_t*)0x7fff001fee91 = t426;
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
    *(uint8_t*)0x7fff001feecf = t427;
    *(uint8_t*)0x7fff001feece = t428;
    *(uint8_t*)0x7fff001feecd = t429;
    *(uint8_t*)0x7fff001feecc = t430;
    *(uint8_t*)0x7fff001feecb = t431;
    *(uint8_t*)0x7fff001feeca = t432;
    *(uint8_t*)0x7fff001feec9 = t433;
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
    *(uint8_t*)0x7fff001fee27 = t434;
    *(uint8_t*)0x7fff001fee26 = t435;
    *(uint8_t*)0x7fff001fee25 = t436;
    *(uint8_t*)0x7fff001fee24 = t437;
    *(uint8_t*)0x7fff001fee23 = t438;
    *(uint8_t*)0x7fff001fee22 = t439;
    *(uint8_t*)0x7fff001fee21 = t440;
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
    *(uint8_t*)0x7fff001fef2f = t441;
    *(uint8_t*)0x7fff001fef2e = t442;
    *(uint8_t*)0x7fff001fef2d = t443;
    *(uint8_t*)0x7fff001fef2c = t444;
    *(uint8_t*)0x7fff001fef2b = t445;
    *(uint8_t*)0x7fff001fef2a = t446;
    *(uint8_t*)0x7fff001fef29 = t447;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t448;
    *(uint8_t*)0x7fff001fef3e = t449;
    *(uint8_t*)0x7fff001fef3d = t450;
    *(uint8_t*)0x7fff001fef3c = t451;
    *(uint8_t*)0x7fff001fef3b = t452;
    *(uint8_t*)0x7fff001fef3a = t453;
    *(uint8_t*)0x7fff001fef39 = t454;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t455;
    *(uint8_t*)0x7fff001fef46 = t456;
    *(uint8_t*)0x7fff001fef45 = t457;
    *(uint8_t*)0x7fff001fef44 = t458;
    *(uint8_t*)0x7fff001fef43 = t459;
    *(uint8_t*)0x7fff001fef42 = t460;
    *(uint8_t*)0x7fff001fef41 = t461;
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
    *(uint8_t*)0x7fff001fef67 = t462;
    *(uint8_t*)0x7fff001fef66 = t463;
    *(uint8_t*)0x7fff001fef65 = t464;
    *(uint8_t*)0x7fff001fef64 = t465;
    *(uint8_t*)0x7fff001fef63 = t466;
    *(uint8_t*)0x7fff001fef62 = t467;
    *(uint8_t*)0x7fff001fef61 = t468;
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
    *(uint8_t*)0x7fff001fef97 = t469;
    *(uint8_t*)0x7fff001fef96 = t470;
    *(uint8_t*)0x7fff001fef95 = t471;
    *(uint8_t*)0x7fff001fef94 = t472;
    *(uint8_t*)0x7fff001fef93 = t473;
    *(uint8_t*)0x7fff001fef92 = t474;
    *(uint8_t*)0x7fff001fef91 = t475;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t476;
    *(uint8_t*)0x7fff001fef9e = t477;
    *(uint8_t*)0x7fff001fef9d = t478;
    *(uint8_t*)0x7fff001fef9c = t479;
    *(uint8_t*)0x7fff001fef9b = t480;
    *(uint8_t*)0x7fff001fef9a = t481;
    *(uint8_t*)0x7fff001fef99 = t482;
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
    *(uint8_t*)0x7fff001fefb7 = t483;
    *(uint8_t*)0x7fff001fefb6 = t484;
    *(uint8_t*)0x7fff001fefb5 = t485;
    *(uint8_t*)0x7fff001fefb4 = t486;
    *(uint8_t*)0x7fff001fefb3 = t487;
    *(uint8_t*)0x7fff001fefb2 = t488;
    *(uint8_t*)0x7fff001fefb1 = t489;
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

    // 0x1403d0ab5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14239451d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14239452e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14225d163: push rbp
    *(uint8_t*)0x7fff001fee37 = t462;
    *(uint8_t*)0x7fff001fee36 = t463;
    *(uint8_t*)0x7fff001fee35 = t464;
    *(uint8_t*)0x7fff001fee34 = t465;
    *(uint8_t*)0x7fff001fee33 = t466;
    *(uint8_t*)0x7fff001fee32 = t467;
    *(uint8_t*)0x7fff001fee31 = t468;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14225d172: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x4b;
    *(uint8_t*)0x7fff001feda6 = 0x36;
    *(uint8_t*)0x7fff001feda5 = 0xdf;
    *(uint8_t*)0x7fff001feda4 = 0x5c;
    *(uint8_t*)0x7fff001feda3 = 0x1f;
    *(uint8_t*)0x7fff001feda2 = 0xcb;
    *(uint8_t*)0x7fff001feda1 = 0xff;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x14225d17e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t490;
    *(uint8_t*)0x7fff001fedc6 = t491;
    *(uint8_t*)0x7fff001fedc5 = t492;
    *(uint8_t*)0x7fff001fedc4 = t493;
    *(uint8_t*)0x7fff001fedc3 = t494;
    *(uint8_t*)0x7fff001fedc2 = t495;
    *(uint8_t*)0x7fff001fedc1 = t496;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x14225d187: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x14225d1b2: cmp r14, rax
    *(bytes<0>*)<sym> = 0x66c3313b6860d1a9;

    // 0x14225d1b9: mov byte ptr [rbp - 7], r15b
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x14225d1c9: cmp r14, rax
    *(bytes<0>*)<sym> = 0x66c3313b6860d1aa;

    // 0x14225d1f7: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t497;
    *(uint8_t*)0x7fff001fee1e = t498;
    *(uint8_t*)0x7fff001fee1d = t499;
    *(uint8_t*)0x7fff001fee1c = t500;
    *(uint8_t*)0x7fff001fee1b = t501;
    *(uint8_t*)0x7fff001fee1a = t502;
    *(uint8_t*)0x7fff001fee19 = t503;
    *(uint64_t*)0x7fff001fee18 = v2913;

    // 0x14225d202: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2879;

    // 0x14225d214: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t504;
    *(uint8_t*)0x7fff001fedfe = t505;
    *(uint8_t*)0x7fff001fedfd = t506;
    *(uint8_t*)0x7fff001fedfc = t507;
    *(uint8_t*)0x7fff001fedfb = t508;
    *(uint8_t*)0x7fff001fedfa = t509;
    *(uint8_t*)0x7fff001fedf9 = t510;
    *(uint64_t*)0x7fff001fedf8 = v2959;

    // 0x14225d231: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v2976;

    // 0x14225d23d: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2989;

    // 0x14225d24c: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3002;

    // 0x14225d25b: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t511;
    *(uint8_t*)0x7fff001fed26 = t512;
    *(uint8_t*)0x7fff001fed25 = t513;
    *(uint8_t*)0x7fff001fed24 = t514;
    *(uint8_t*)0x7fff001fed23 = t515;
    *(uint8_t*)0x7fff001fed22 = t516;
    *(uint8_t*)0x7fff001fed21 = t517;
    *(uint64_t*)0x7fff001fed20 = v3015;

    // 0x14225d26a: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t518;
    *(uint8_t*)0x7fff001fed1e = t519;
    *(uint8_t*)0x7fff001fed1d = t520;
    *(uint8_t*)0x7fff001fed1c = t521;
    *(uint8_t*)0x7fff001fed1b = t522;
    *(uint8_t*)0x7fff001fed1a = t523;
    *(uint8_t*)0x7fff001fed19 = t524;
    *(uint64_t*)0x7fff001fed18 = v3028;

    // 0x14225d287: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3045;

    // 0x14225d2cf: cmp r14, r8
    *(bytes<0>*)<sym> = 0x174c76f0768498a1;

    // 0x14225d2d6: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3125;

    // 0x14225d2e9: cmp r14, r8
    *(bytes<0>*)<sym> = 0x174c76f0768498a2;

    // 0x14225d2ef: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3155;

    // 0x14225d32e: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3233;

    // 0x14225d365: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x4dd0129322d16145;

    // 0x14225d36c: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3300;

    // 0x14225d37d: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x4dd0129322d16146;

    // 0x14225d38a: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3330;

    // 0x14225d5be: mov dword ptr [r10 + r8], edi
    *(uint32_t*)0x7fff001fed00 = 0x31c64a58;

    // 0x14225d6d0: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t525;
    *(uint8_t*)0x7fff001fee26 = t526;
    *(uint8_t*)0x7fff001fee25 = t527;
    *(uint8_t*)0x7fff001fee24 = t528;
    *(uint8_t*)0x7fff001fee23 = t529;
    *(uint8_t*)0x7fff001fee22 = t530;
    *(uint8_t*)0x7fff001fee21 = t531;
    *(uint64_t*)0x7fff001fee20 = v4324;

    // 0x14225d767: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v3366;

    // 0x14225d7c2: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4617;

    // 0x14225d7f1: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t532;
    *(uint8_t*)0x7fff001fed66 = t533;
    *(uint8_t*)0x7fff001fed65 = t534;
    *(uint8_t*)0x7fff001fed64 = t535;
    *(uint8_t*)0x7fff001fed63 = t536;
    *(uint8_t*)0x7fff001fed62 = t537;
    *(uint8_t*)0x7fff001fed61 = t538;
    *(uint64_t*)0x7fff001fed60 = v4364;

    // 0x14225d7fe: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t539;
    *(uint8_t*)0x7fff001fee0e = t540;
    *(uint8_t*)0x7fff001fee0d = t541;
    *(uint8_t*)0x7fff001fee0c = t542;
    *(uint8_t*)0x7fff001fee0b = t543;
    *(uint8_t*)0x7fff001fee0a = t544;
    *(uint8_t*)0x7fff001fee09 = t545;
    *(uint64_t*)0x7fff001fee08 = v4697;

    // 0x14225d829: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t546;
    *(uint8_t*)0x7fff001fedd6 = t547;
    *(uint8_t*)0x7fff001fedd5 = t548;
    *(uint8_t*)0x7fff001fedd4 = t549;
    *(uint8_t*)0x7fff001fedd3 = t550;
    *(uint8_t*)0x7fff001fedd2 = t551;
    *(uint8_t*)0x7fff001fedd1 = t552;
    *(uint64_t*)0x7fff001fedd0 = v4755;

    // 0x14225d85b: mov ecx, edx
    *(bytes<0>*)<sym> = t553;

    // 0x14225d86d: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x14225d88a: mov ecx, edx
    *(bytes<0>*)<sym> = t554;

    // 0x14225d8b6: mov ecx, edi
    *(bytes<0>*)<sym> = t555;

    // 0x14225d8ef: mov ecx, edx
    *(bytes<0>*)<sym> = t556;

    // 0x14225d91b: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t557;
    *(uint8_t*)0x7fff001fed56 = t558;
    *(uint8_t*)0x7fff001fed55 = t559;
    *(uint8_t*)0x7fff001fed54 = t560;
    *(uint8_t*)0x7fff001fed53 = t561;
    *(uint8_t*)0x7fff001fed52 = t562;
    *(uint8_t*)0x7fff001fed51 = t563;
    *(uint64_t*)0x7fff001fed50 = v5060;

    // 0x14225d95f: mov ecx, edx
    *(bytes<0>*)<sym> = t564;

    // 0x14225d97a: cmp r10, rax
    *(bytes<0>*)<sym> = t565;

    // 0x14225d9af: mov ecx, ebx
    *(bytes<0>*)<sym> = t566;

    // 0x14225d9b4: and esi, r8d
    *(bytes<0>*)<sym> = t567;

    // 0x14225d9b7: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t568;
    *(uint8_t*)0x7fff001fed8e = t569;
    *(uint8_t*)0x7fff001fed8d = t570;
    *(uint8_t*)0x7fff001fed8c = t571;
    *(uint8_t*)0x7fff001fed8b = t572;
    *(uint8_t*)0x7fff001fed8a = t573;
    *(uint8_t*)0x7fff001fed89 = t574;
    *(uint64_t*)0x7fff001fed88 = v5253;

    // 0x14225d9e1: mov ecx, r8d
    *(bytes<0>*)<sym> = t575;

    // 0x14225d9f9: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0xd9;
    *(uint8_t*)0x7fff001fedee = 0x31;
    *(uint8_t*)0x7fff001feded = 0x2;
    *(uint8_t*)0x7fff001fedec = 0x9c;
    *(uint8_t*)0x7fff001fedeb = 0x2c;
    *(uint8_t*)0x7fff001fedea = 0x4c;
    *(uint8_t*)0x7fff001fede9 = 0x6b;
    *(uint64_t*)0x7fff001fede8 = v2833;

    // 0x14225da03: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x98;

    // 0x14225da0f: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5370;

    // 0x14225da33: cmp r12, rcx
    *(bytes<0>*)<sym> = t576;

    // 0x14225da3c: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5426;

    // 0x14225da69: mov ecx, edx
    *(bytes<0>*)<sym> = t577;

    // 0x14225da7c: movups xmmword ptr [rcx + rdx], xmm1
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed08 = 0x0;
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint128_t*)0x7fff001fed00 = 0x0;

    // 0x14225da96: cmp r10, rcx
    *(bytes<0>*)<sym> = t578;

    // 0x14225da9c: mov r15d, edx
    *(bytes<0>*)<sym> = t579;

    // 0x14225da9f: mov dword ptr [rbp - 0x9c], edx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = t580;
    *(uint32_t*)0x7fff001fed94 = t579;

    // 0x14225dac8: mov ecx, edx
    *(bytes<0>*)<sym> = t581;

    // 0x14225dadb: mov qword ptr [rcx + r11], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x5;
    *(uint8_t*)0x7fff001ff009 = 0x58;
    *(uint64_t*)0x7fff001ff008 = v5605;

    // 0x14225dae6: mov r14d, r12d
    *(bytes<0>*)<sym> = t582;

    // 0x14225dafe: cmp r10, rcx
    *(bytes<0>*)<sym> = t583;

    // 0x14225db28: mov r12d, edx
    *(bytes<0>*)<sym> = t584;

    // 0x14225db2b: mov dword ptr [rbp - 0x98], edx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = t585;
    *(uint32_t*)0x7fff001fed98 = t584;

    // 0x14225db54: mov ecx, edx
    *(bytes<0>*)<sym> = t586;

    // 0x14225db63: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t587;
    *(uint8_t*)0x7fff001fedd6 = t588;
    *(uint8_t*)0x7fff001fedd5 = t589;
    *(uint8_t*)0x7fff001fedd4 = t590;
    *(uint8_t*)0x7fff001fedd3 = t591;
    *(uint8_t*)0x7fff001fedd2 = t592;
    *(uint8_t*)0x7fff001fedd1 = t593;
    *(uint64_t*)0x7fff001fedd0 = v5750;

    // 0x14225db7d: movzx eax, r14b
    *(bytes<0>*)<sym> = t594;
    *(bytes<0>*)<sym> = t595;

    // 0x14225db81: and eax, r12d
    *(bytes<0>*)<sym> = t596;

    // 0x14225db84: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t597;
    *(uint8_t*)0x7fff001fee06 = t598;
    *(uint8_t*)0x7fff001fee05 = t599;
    *(uint8_t*)0x7fff001fee04 = t600;
    *(uint8_t*)0x7fff001fee03 = t601;
    *(uint8_t*)0x7fff001fee02 = t602;
    *(uint8_t*)0x7fff001fee01 = t603;
    *(uint64_t*)0x7fff001fee00 = v5801;

    // 0x14225dbba: mov ecx, edx
    *(bytes<0>*)<sym> = t604;

    // 0x14225dbe5: mov ecx, edx
    *(bytes<0>*)<sym> = t605;

    // 0x14225dc03: mov byte ptr [rbp - 4], r15b
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x14225dc23: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6008;

    // 0x14225dc2e: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t606;
    *(uint8_t*)0x7fff001fedde = t607;
    *(uint8_t*)0x7fff001feddd = t608;
    *(uint8_t*)0x7fff001feddc = t609;
    *(uint8_t*)0x7fff001feddb = t610;
    *(uint8_t*)0x7fff001fedda = t611;
    *(uint8_t*)0x7fff001fedd9 = t612;
    *(uint64_t*)0x7fff001fedd8 = v6021;

    // 0x14225dc3f: cmp r14, rcx
    *(bytes<0>*)<sym> = t613;

    // 0x14225dc46: mov byte ptr [rbp - 6], sil
    *(uint8_t*)0x7fff001fee2a = t614;
    *(uint8_t*)0x7fff001fee2a = t614;

    // 0x14225dc6d: mov ecx, edx
    *(bytes<0>*)<sym> = t615;

    // 0x14225dc86: cmp r10, rcx
    *(bytes<0>*)<sym> = t616;

    // 0x14225dc8d: mov byte ptr [rbp - 5], r14b
    *(uint8_t*)0x7fff001fee2b = t617;
    *(uint8_t*)0x7fff001fee2b = t617;

    // 0x14225dcb4: mov ecx, edx
    *(bytes<0>*)<sym> = t618;

    // 0x14225dcc3: mov eax, r14d
    *(bytes<0>*)<sym> = t619;

    // 0x14225dcd3: cmp r10, rcx
    *(bytes<0>*)<sym> = t620;

    // 0x14225dcd9: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = t621;
    *(uint8_t*)0x7fff001fee2d = t621;

    // 0x14225dcf2: movzx eax, al
    *(bytes<0>*)<sym> = t622;
    *(bytes<0>*)<sym> = t623;

    // 0x14225dcf5: mov dword ptr [rbp - 0x94], eax
    *(uint8_t*)0x7fff001fed9f = t624;
    *(uint8_t*)0x7fff001fed9e = t625;
    *(uint8_t*)0x7fff001fed9d = t626;
    *(uint8_t*)0x7fff001fed9c = v6255;
    *(uint32_t*)0x7fff001fed9c = v6256;

    // 0x14225dcfb: and eax, ebx
    *(bytes<0>*)<sym> = t627;

    // 0x14225dcfd: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t628;
    *(uint8_t*)0x7fff001fed6e = t629;
    *(uint8_t*)0x7fff001fed6d = t630;
    *(uint8_t*)0x7fff001fed6c = t631;
    *(uint8_t*)0x7fff001fed6b = t632;
    *(uint8_t*)0x7fff001fed6a = t633;
    *(uint8_t*)0x7fff001fed69 = t634;
    *(uint64_t*)0x7fff001fed68 = v6267;

    // 0x14225dd08: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t635;
    *(uint8_t*)0x7fff001fed7e = t636;
    *(uint8_t*)0x7fff001fed7d = t637;
    *(uint8_t*)0x7fff001fed7c = t638;
    *(uint8_t*)0x7fff001fed7b = t639;
    *(uint8_t*)0x7fff001fed7a = t640;
    *(uint8_t*)0x7fff001fed79 = t641;
    *(uint64_t*)0x7fff001fed78 = v6285;

    // 0x14225dd98: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6460;

    // 0x14225ddaf: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb00ed5ecb2c13389;

    // 0x14225ddb8: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6501;

    // 0x14225ddfb: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x13d2a921dd43510e;

    // 0x14225de01: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14225de4c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x491001c7da265c85;

    // 0x14225ded7: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t642;
    *(uint8_t*)0x7fff001fedce = t643;
    *(uint8_t*)0x7fff001fedcd = t644;
    *(uint8_t*)0x7fff001fedcc = t645;
    *(uint8_t*)0x7fff001fedcb = t646;
    *(uint8_t*)0x7fff001fedca = t647;
    *(uint8_t*)0x7fff001fedc9 = t648;
    *(uint64_t*)0x7fff001fedc8 = v6854;

    // 0x14225def8: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t649;
    *(uint8_t*)0x7fff001fedc6 = t650;
    *(uint8_t*)0x7fff001fedc5 = t651;
    *(uint8_t*)0x7fff001fedc4 = t652;
    *(uint8_t*)0x7fff001fedc3 = t653;
    *(uint8_t*)0x7fff001fedc2 = t654;
    *(uint8_t*)0x7fff001fedc1 = t655;
    *(uint64_t*)0x7fff001fedc0 = v6898;

    // 0x14225df42: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6852;

    // 0x14225df51: mov qword ptr [rbx], r10
    *(uint8_t*)0x7fff001fee47 = t656;
    *(uint8_t*)0x7fff001fee46 = t657;
    *(uint8_t*)0x7fff001fee45 = t658;
    *(uint8_t*)0x7fff001fee44 = t659;
    *(uint8_t*)0x7fff001fee43 = t660;
    *(uint8_t*)0x7fff001fee42 = t661;
    *(uint8_t*)0x7fff001fee41 = t662;
    *(uint64_t*)0x7fff001fee40 = v6862;

    // 0x14225df54: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t663;
    *(uint8_t*)0x7fff001fee4e = t664;
    *(uint8_t*)0x7fff001fee4d = t665;
    *(uint8_t*)0x7fff001fee4c = t666;
    *(uint8_t*)0x7fff001fee4b = t667;
    *(uint8_t*)0x7fff001fee4a = t668;
    *(uint8_t*)0x7fff001fee49 = t669;
    *(uint64_t*)0x7fff001fee48 = v7025;

    // 0x14225dfa8: mov qword ptr [rbx + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7102;

    // 0x14225dfe3: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7208;

    // 0x14225e009: mov qword ptr [rbx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v7275;

    // 0x14225e010: mov qword ptr [rbx + 0xd0], rdx
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v7283;

    // 0x14225e08c: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t670;
    *(uint8_t*)0x7fff001fedf6 = t671;
    *(uint8_t*)0x7fff001fedf5 = t672;
    *(uint8_t*)0x7fff001fedf4 = t673;
    *(uint8_t*)0x7fff001fedf3 = t674;
    *(uint8_t*)0x7fff001fedf2 = t675;
    *(uint8_t*)0x7fff001fedf1 = t676;
    *(uint64_t*)0x7fff001fedf0 = v7399;

    // 0x14225e0a8: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t677;
    *(uint8_t*)0x7fff001fedfe = t678;
    *(uint8_t*)0x7fff001fedfd = t679;
    *(uint8_t*)0x7fff001fedfc = t680;
    *(uint8_t*)0x7fff001fedfb = t681;
    *(uint8_t*)0x7fff001fedfa = t682;
    *(uint8_t*)0x7fff001fedf9 = t683;
    *(uint64_t*)0x7fff001fedf8 = v7434;

    // 0x14225e0c4: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = t684;
    *(uint8_t*)0x7fff001fedbe = t685;
    *(uint8_t*)0x7fff001fedbd = t686;
    *(uint8_t*)0x7fff001fedbc = t687;
    *(uint8_t*)0x7fff001fedbb = t688;
    *(uint8_t*)0x7fff001fedba = t689;
    *(uint8_t*)0x7fff001fedb9 = t690;
    *(uint64_t*)0x7fff001fedb8 = v7469;

    // 0x14225e1a4: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7710;

    // 0x14225e1c2: mov qword ptr [rcx + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t691;
    *(uint8_t*)0x7fff001fef36 = t692;
    *(uint8_t*)0x7fff001fef35 = t693;
    *(uint8_t*)0x7fff001fef34 = t694;
    *(uint8_t*)0x7fff001fef33 = t695;
    *(uint8_t*)0x7fff001fef32 = t696;
    *(uint8_t*)0x7fff001fef31 = t697;
    *(uint64_t*)0x7fff001fef30 = v7768;

    // 0x14225e1c9: mov qword ptr [rcx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t698;
    *(uint8_t*)0x7fff001fef96 = t699;
    *(uint8_t*)0x7fff001fef95 = t700;
    *(uint8_t*)0x7fff001fef94 = t701;
    *(uint8_t*)0x7fff001fef93 = t702;
    *(uint8_t*)0x7fff001fef92 = t703;
    *(uint8_t*)0x7fff001fef91 = t704;
    *(uint64_t*)0x7fff001fef90 = v7646;

    // 0x14225e1da: mov qword ptr [rcx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t705;
    *(uint8_t*)0x7fff001fefb6 = t706;
    *(uint8_t*)0x7fff001fefb5 = t707;
    *(uint8_t*)0x7fff001fefb4 = t708;
    *(uint8_t*)0x7fff001fefb3 = t709;
    *(uint8_t*)0x7fff001fefb2 = t710;
    *(uint8_t*)0x7fff001fefb1 = t711;
    *(uint64_t*)0x7fff001fefb0 = v7810;

    // 0x14225e215: mov edx, eax
    *(bytes<0>*)<sym> = t712;

    // 0x14225e221: mov eax, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t584;

    // 0x14225e227: and r9d, eax
    *(bytes<0>*)<sym> = t713;

    // 0x14225e22a: mov r10d, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t579;

    // 0x14225e262: movzx r14d, sil
    *(bytes<0>*)<sym> = t714;
    *(bytes<0>*)<sym> = t715;

    // 0x14225e269: lea esi, [rdx + rax]
    *(bytes<0>*)<sym> = t716;

    // 0x14225e27b: mov eax, ebx
    *(bytes<0>*)<sym> = t717;

    // 0x14225e280: mov ebx, eax
    *(bytes<0>*)<sym> = t718;

    // 0x14225e2b2: and r10d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t719;

    // 0x14225e2b6: and r9d, r10d
    *(bytes<0>*)<sym> = t720;

    // 0x14225e2e5: movzx ebx, bl
    *(bytes<0>*)<sym> = t721;
    *(bytes<0>*)<sym> = t722;

    // 0x14225e2e8: and ebx, r8d
    *(bytes<0>*)<sym> = t723;

    // 0x14225e316: mov byte ptr [rsi + 0x19f], al
    *(uint8_t*)0x7fff001fefdf = t724;
    *(uint8_t*)0x7fff001fefdf = t724;

    // 0x14225e31c: mov dword ptr [rsi + 0x199], r11d
    *(uint8_t*)0x7fff001fefdc = t725;
    *(uint8_t*)0x7fff001fefdb = t726;
    *(uint8_t*)0x7fff001fefda = t727;
    *(uint8_t*)0x7fff001fefd9 = t728;
    *(uint32_t*)0x7fff001fefd9 = t729;

    // 0x14225e327: mov word ptr [rsi + 0x19d], r11w
    *(uint8_t*)0x7fff001fefde = t730;
    *(uint8_t*)0x7fff001fefdd = t731;
    *(uint16_t*)0x7fff001fefdd = t732;

    // 0x14225e32f: imul eax, r14d, -0x66
    *(bytes<0>*)<sym> = t733;

    // 0x14225e335: mov byte ptr [rsi + 0x1a0], al
    *(uint8_t*)0x7fff001fefe0 = t734;
    *(uint8_t*)0x7fff001fefe0 = t734;

    // 0x14225e35d: mov byte ptr [rsi + 0x1a7], al
    *(uint8_t*)0x7fff001fefe7 = t735;
    *(uint8_t*)0x7fff001fefe7 = t735;

    // 0x14225e363: mov dword ptr [rsi + 0x1a1], ecx
    *(uint8_t*)0x7fff001fefe4 = t736;
    *(uint8_t*)0x7fff001fefe3 = t737;
    *(uint8_t*)0x7fff001fefe2 = t738;
    *(uint8_t*)0x7fff001fefe1 = t739;
    *(uint32_t*)0x7fff001fefe1 = t740;

    // 0x14225e36d: mov word ptr [rsi + 0x1a5], cx
    *(uint8_t*)0x7fff001fefe6 = t741;
    *(uint8_t*)0x7fff001fefe5 = t742;
    *(uint16_t*)0x7fff001fefe5 = t743;

    // 0x14225e399: lea edi, [rcx + 0xa]
    *(bytes<0>*)<sym> = t744;

    // 0x14225e3bf: mov byte ptr [rsi + 0x1af], al
    *(uint8_t*)0x7fff001fefef = t745;
    *(uint8_t*)0x7fff001fefef = t745;

    // 0x14225e3c5: mov dword ptr [rsi + 0x1a9], ecx
    *(uint8_t*)0x7fff001fefec = t746;
    *(uint8_t*)0x7fff001fefeb = t747;
    *(uint8_t*)0x7fff001fefea = t748;
    *(uint8_t*)0x7fff001fefe9 = t749;
    *(uint32_t*)0x7fff001fefe9 = t750;

    // 0x14225e3cf: mov word ptr [rsi + 0x1ad], cx
    *(uint8_t*)0x7fff001fefee = t751;
    *(uint8_t*)0x7fff001fefed = t752;
    *(uint16_t*)0x7fff001fefed = t753;

    // 0x1403cacd3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xac;
    *(uint64_t*)0x7fff001fee38 = 0x1403cacd8;

    // 0x1403cace0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xac;
    *(uint64_t*)0x7fff001feff8 = 0x1403cace4;

    // 0x1400558ee: push rsi
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v8598;

    // 0x1400558ef: push rbx
    *(uint8_t*)0x7fff001fefef = t754;
    *(uint8_t*)0x7fff001fefee = t755;
    *(uint8_t*)0x7fff001fefed = t756;
    *(uint8_t*)0x7fff001fefec = t757;
    *(uint8_t*)0x7fff001fefeb = t758;
    *(uint8_t*)0x7fff001fefea = t759;
    *(uint8_t*)0x7fff001fefe9 = t760;
    *(uint64_t*)0x7fff001fefe8 = v8628;

    // 0x140055965: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x5;
    *(uint8_t*)0x7fff001fefb9 = 0x59;
    *(uint64_t*)0x7fff001fefb8 = 0x140055967;

    // 0xcdc2228cdd2ffa60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0xcdc2228cdd2ffa62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0xcdc2228cdd2ffa64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0xcdc2228cdd2ffa66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0xcdc2228cdd2ffa68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0xcdc2228cdd2ffa6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0xcdc2228cdd2ffa6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0xcdc2228cdd2ffa6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0xcdc2228cdd2ffa70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0xcdc2228cdd2ffa72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0xcdc2228cdd2ffa74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0xcdc2228cdd2ffa76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0xcdc2228cdd2ffa78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0xcdc2228cdd2ffa7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0xcdc2228cdd2ffa7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0xcdc2228cdd2ffa7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0xcdc2228cdd2ffa80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0xcdc2228cdd2ffa82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0xcdc2228cdd2ffa84: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0xcdc2228cdd2ffa86: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0xcdc2228cdd2ffa88: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0xcdc2228cdd2ffa8a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0xcdc2228cdd2ffa8c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0xcdc2228cdd2ffa8e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0xcdc2228cdd2ffa90: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0xcdc2228cdd2ffa92: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0xcdc2228cdd2ffa94: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0xcdc2228cdd2ffa96: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0xcdc2228cdd2ffa98: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0xcdc2228cdd2ffa9a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0xcdc2228cdd2ffa9c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0xcdc2228cdd2ffa9e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0xcdc2228cdd2ffaa0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0xcdc2228cdd2ffaa2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0xcdc2228cdd2ffaa4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0xcdc2228cdd2ffaa6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0xcdc2228cdd2ffaa8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0xcdc2228cdd2ffaaa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0xcdc2228cdd2ffaac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0xcdc2228cdd2ffaae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0xcdc2228cdd2ffab0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0xcdc2228cdd2ffab2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0xcdc2228cdd2ffab4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;
```
