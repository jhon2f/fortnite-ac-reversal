# Devirtualized pseudocode — chain driver_1403e325c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e325c` |
| seed | `0x32cb355fc65b95b2` |
| insns_emulated | `4000` |
| expected_insns | `1779` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd256a6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1676 |
| raw mem_writes | 5984 |
| stmts after lifting | 3496 |
| constant-only writes before fold | 1709 |
| constant-only writes after fold  | 1709 |
| byte-stores coalesced | 171 |
| stmts killed by DCE | 1146 |
| CSE duplicate RHS avoided | 89 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd256a8
```

## CSE common sub-expressions

```
    t1 = (v3924 ^ v3920)
    t2 = (v3926 * v3920)
    t3 = (v3937 >> 0x3c)
    t4 = (v3946 >> 0x20)
    t5 = (v3948 >> (zext<64>(extract<7:0>(v3939)) & 0x3f))
    t6 = (v3955 ^ v3933)
    t7 = (v3971 ^ v3969)
    t8 = (v3973 * v3969)
    t9 = (v3984 >> 0x3c)
   t10 = (v3993 >> 0x20)
   t11 = (v3995 >> (zext<64>(extract<7:0>(v3986)) & 0x3f))
   t12 = (v3962 * v3920)
   t13 = (v4002 ^ v3980)
   t14 = (v4013 * v3969)
   t15 = (v4020 ^ v4009)
   t16 = (v4033 ^ v4031)
   t17 = (v4035 * v4031)
   t18 = (v4046 >> 0x3c)
   t19 = (v4055 >> 0x20)
   t20 = (v4057 >> (zext<64>(extract<7:0>(v4048)) & 0x3f))
   t21 = (v4071 ^ v4024)
   t22 = (v4064 ^ v4042)
   t23 = (v4080 * v4031)
   t24 = (v4087 ^ v4009)
   t25 = (v4098 ^ v4091)
   t26 = (v4100 | v4073)
   t27 = concat(0x0, ((v4152 == 1) ? 0x1 : 0x0))
   t28 = (v4158 ^ v4156)
   t29 = (v4162 * v4156)
   t30 = (v4173 >> 0x3c)
   t31 = (v4182 >> 0x20)
   t32 = (v4184 >> (zext<64>(extract<7:0>(v4175)) & 0x3f))
   t33 = (v4191 ^ v4169)
   t34 = (v4205 * v4156)
   t35 = (v4212 ^ v4009)
   t36 = concat(0x0, ((v4238 == 1) ? 0x1 : 0x0))
   t37 = (v4268 ^ v4266)
   t38 = (v4270 * v4266)
   t39 = (v4281 >> 0x3c)
   t40 = (v4290 >> 0x20)
   t41 = (v4292 >> (zext<64>(extract<7:0>(v4283)) & 0x3f))
   t42 = (v4299 ^ v4277)
   t43 = (v4306 * v4266)
   t44 = (v4313 ^ v4009)
   t45 = (v4342 + v4334)
   t46 = (v4382 & v4384)
   t47 = (v4386 + v4386)
   t48 = (v4384 + v4401)
   t49 = (v4405 - v4393)
   t50 = (v4415 >> 0x29)
   t51 = (v4424 >> 0x28)
   t52 = zext<?>(v4433)
   t53 = zext<?>(v4441)
   t54 = (v4452 & v4450)
   t55 = (v4403 & v4450)
   t56 = zext<?>(v4476)
   t57 = (v4407 - 0x1)
   t58 = (v4485 & v4450)
   t59 = concat(0x0, ((v4512 == 0) ? 0x1 : 0x0))
   t60 = zext<?>(v4524)
   t61 = zext<?>(v4548)
   t62 = zext<?>(v4551)
   t63 = zext<?>(v4562)
   t64 = zext<?>(v4578)
   t65 = zext<?>(v4598)
   t66 = (v4599 << 0x29)
   t67 = (v4607 | v4454)
   t68 = (v4637 - v4384)
   t69 = (v4647 + v4384)
   t70 = (v4384 - v4614)
   t71 = (v4669 + v4614)
   t72 = (v4703 * v4705)
   t73 = (v4777 * v4779)
   t74 = (v4549 << 0x29)
   t75 = (v4819 | v4454)
   t76 = (v4826 >> 0x34)
   t77 = (v4857 - v4850)
   t78 = (v4867 + v4850)
   t79 = (v4890 + v4317)
   t80 = zext<?>(v5066)
   t81 = zext<?>(v5069)
   t82 = zext<?>(v5084)
   t83 = zext<?>(v5087)
   t84 = (v5095 >> 0x1e)
   t85 = zext<?>(v5117)
   t86 = zext<?>(v5120)
   t87 = zext<?>(v5145)
   t88 = zext<?>(v5148)
   t89 = zext<?>(v5159)
   t90 = (v5149 << 0x1e)
   t91 = (v5088 | v5167)
   t92 = (v5097 >> 0x3c)
   t93 = zext<?>(v5207)
   t94 = concat(extract<63:8>(v5208), (extract<7:0>(v5181) + zext<?>(v5201)))
   t95 = zext<?>(v5232)
   t96 = (v5233 << 0x3c)
   t97 = (v5174 & v5242)
   t98 = (v5244 | v5235)
   t99 = (v5318 - v5251)
  t100 = concat(0x0, v2490)
  t101 = zext<?>(v5949)
  t102 = zext<?>(v5954)
  t103 = zext<?>(v5970)
  t104 = (v5971 << 0x1e)
  t105 = (v5955 | v5981)
  t106 = zext<?>(v5995)
  t107 = concat(extract<63:8>(v6011), (extract<7:0>(v6011) + zext<?>(v6005)))
  t108 = zext<?>(v6022)
  t109 = (v6023 << 0x3c)
  t110 = (v5988 & v6032)
  t111 = (v6034 | v6025)
  t112 = (v6048 - v6041)
  t113 = zext<?>(v6068)
  t114 = zext<?>(v6076)
  t115 = zext<?>(v6081)
  t116 = zext<?>(v6090)
  t117 = zext<?>(v6099)
  t118 = zext<?>(v6104)
  t119 = zext<?>(v6112)
  t120 = zext<?>(v6120)
  t121 = zext<?>(v6128)
  t122 = zext<?>(v6133)
  t123 = zext<?>(v6150)
  t124 = zext<?>(v6153)
  t125 = zext<?>(v6163)
  t126 = concat(0x0, (((~(v6180) & ~(v6184)) == 1) ? 0x1 : 0x0))
  t127 = concat(0x0, (((~(v6197) & ~(v6201)) == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v6205)
  t129 = zext<?>(v6216)
  t130 = zext<?>(v6224)
  t131 = zext<?>(v6233)
  t132 = zext<?>(v6242)
  t133 = zext<?>(v6250)
  t134 = zext<?>(v6258)
  t135 = zext<?>(v6273)
  t136 = zext<?>(v6276)
  t137 = zext<?>(v6284)
  t138 = concat(extract<63:8>(v6154), (((~(v6294) & ~(v6298)) == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v6302)
  t140 = concat(extract<63:8>(v6303), ((v6316 == 1) ? 0x1 : 0x0))
  t141 = concat(0x0, ((((~(v6180) & ~(v6184)) == 1) ? 0x1 : 0x0) & ((v6316 == 1) ? 0x1 : 0x0)))
  t142 = concat(0x0, (((((~(v6180) & ~(v6184)) == 1) ? 0x1 : 0x0) & ((v6316 == 1) ? 0x1 : 0x0)) | (((~(v6294) & ~(v6298)) == 1) ? 0x1 : 0x0)))
  t143 = concat(extract<63:8>(v6217), (((~(v6336) & ~(v6340)) == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v6344)
  t145 = zext<?>(v6353)
  t146 = concat(extract<63:8>(v6354), ((v6367 == 1) ? 0x1 : 0x0))
  t147 = concat(0x0, ((((~(v6197) & ~(v6201)) == 1) ? 0x1 : 0x0) & ((v6367 == 1) ? 0x1 : 0x0)))
  t148 = concat(0x0, (((((~(v6197) & ~(v6201)) == 1) ? 0x1 : 0x0) & ((v6367 == 1) ? 0x1 : 0x0)) | (((~(v6336) & ~(v6340)) == 1) ? 0x1 : 0x0)))
  t149 = concat(0x0, ((((((~(v6197) & ~(v6201)) == 1) ? 0x1 : 0x0) & ((v6367 == 1) ? 0x1 : 0x0)) | (((~(v6336) & ~(v6340)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6284)))
  t150 = concat(extract<63:8>(v6277), (extract<7:0>(v6276) + 0x4d))
  t151 = concat(extract<63:8>(v6277), ((extract<7:0>(v6276) + 0x4d) + (((((~(v6180) & ~(v6184)) == 1) ? 0x1 : 0x0) & ((v6316 == 1) ? 0x1 : 0x0)) | (((~(v6294) & ~(v6298)) == 1) ? 0x1 : 0x0))))
  t152 = concat(extract<63:8>(v6277), (((extract<7:0>(v6276) + 0x4d) + (((((~(v6180) & ~(v6184)) == 1) ? 0x1 : 0x0) & ((v6316 == 1) ? 0x1 : 0x0)) | (((~(v6294) & ~(v6298)) == 1) ? 0x1 : 0x0))) - ((((((~(v6197) & ~(v6201)) == 1) ? 0x1 : 0x0) & ((v6367 == 1) ? 0x1 : 0x0)) | (((~(v6336) & ~(v6340)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6284))))
  t153 = zext<?>(v6419)
  t154 = zext<?>(v6428)
  t155 = zext<?>(v6431)
  t156 = zext<?>(v6439)
  t157 = (v7680 ^ v7676)
  t158 = (v7682 * v7676)
  t159 = (v7693 >> 0x3c)
  t160 = (v7702 >> 0x20)
  t161 = (v7704 >> (zext<64>(extract<7:0>(v7695)) & 0x3f))
  t162 = (v7711 ^ v7689)
  t163 = (v7741 * v7676)
  t164 = (v7754 ^ v7752)
  t165 = (v7756 * v7752)
  t166 = (v7767 >> 0x3c)
  t167 = (v7776 >> 0x20)
  t168 = (v7778 >> (zext<64>(extract<7:0>(v7769)) & 0x3f))
  t169 = (v7785 ^ v7763)
  t170 = (v7792 * v7752)
  t171 = (v7799 ^ v7748)
  t172 = (v7812 ^ v7810)
  t173 = (v7814 * v7810)
  t174 = (v7825 >> 0x3c)
  t175 = (v7834 >> 0x20)
  t176 = (v7836 >> (zext<64>(extract<7:0>(v7827)) & 0x3f))
  t177 = (v7850 + v7803)
  t178 = (v7843 ^ v7821)
  t179 = (v7860 * v7810)
  t180 = (v7867 ^ v7748)
  t181 = (v7880 ^ v7878)
  t182 = (v7882 * v7878)
  t183 = (v7893 >> 0x3c)
  t184 = (v7902 >> 0x20)
  t185 = (v7904 >> (zext<64>(extract<7:0>(v7895)) & 0x3f))
  t186 = (v7918 ^ v7871)
  t187 = (v7911 ^ v7889)
  t188 = (v7927 * v7878)
  t189 = (v7934 ^ v7748)
  t190 = (v7945 ^ v7938)
  t191 = (v7947 | v7920)
  t192 = concat(0x0, ((v8032 == 1) ? 0x1 : 0x0))
  t193 = (v8038 ^ v8036)
  t194 = (v8040 * v8036)
  t195 = (v8051 >> 0x3c)
  t196 = (v8060 >> 0x20)
  t197 = (v8062 >> (zext<64>(extract<7:0>(v8053)) & 0x3f))
  t198 = (v8069 ^ v8047)
  t199 = (v8076 * v8036)
  t200 = (v8083 ^ v7748)
  t201 = concat(0x0, ((v8109 == 1) ? 0x1 : 0x0))
  t202 = (v8121 ^ v8117)
  t203 = (v8123 * v8117)
  t204 = (v8134 >> 0x3c)
  t205 = (v8143 >> 0x20)
  t206 = (v8145 >> (zext<64>(extract<7:0>(v8136)) & 0x3f))
  t207 = concat(extract<63:8>(v8136), v2490)
  t208 = zext<?>(v8167)
  t209 = (v8152 ^ v8130)
  t210 = (v8186 * v8117)
  t211 = (v8199 ^ v8197)
  t212 = (v8201 * v8197)
  t213 = (v8212 >> 0x3c)
  t214 = (v8221 >> 0x20)
  t215 = (v8223 >> (zext<64>(extract<7:0>(v8214)) & 0x3f))
  t216 = (v8230 ^ v8208)
  t217 = (v8237 * v8197)
  t218 = (v8244 ^ v8193)
  t219 = (v8257 ^ v8255)
  t220 = (v8259 * v8255)
  t221 = (v8270 >> 0x3c)
  t222 = (v8279 >> 0x20)
  t223 = (v8281 >> (zext<64>(extract<7:0>(v8272)) & 0x3f))
  t224 = (v8295 ^ v8248)
  t225 = (v8288 ^ v8266)
  t226 = (v8304 * v8255)
  t227 = (v8311 ^ v8193)
  t228 = (v8322 ^ v8315)
  t229 = (v8324 | v8297)
  t230 = (v8340 ^ v8338)
  t231 = (v8342 * v8338)
  t232 = (v8353 >> 0x3c)
  t233 = (v8362 >> 0x20)
  t234 = (v8364 >> (zext<64>(extract<7:0>(v8355)) & 0x3f))
  t235 = (v8371 ^ v8349)
  t236 = (v8378 * v8338)
  t237 = (v8385 ^ v8193)
  t238 = (v8396 ^ v8389)
  t239 = (v7852 * v8168)
  t240 = (v8433 - v8405)
  t241 = (v8398 | v8331)
  t242 = concat(0x0, ((v8459 == 0) ? 0x1 : 0x0))
  t243 = zext<?>(v8522)
  t244 = zext<?>(v8530)
  t245 = (v8443 + v8405)
  t246 = (v8560 - v8567)
  t247 = (v8583 + v8575)
  t248 = (v8585 * v8531)
  t249 = (v8593 + v8567)
  t250 = (v8801 - v8597)
  t251 = (v9025 - v8597)
  t252 = (v9027 - v8828)
  t253 = (v9049 ^ v9045)
  t254 = (v9051 * v9045)
  t255 = (v9062 >> 0x3c)
  t256 = (v9071 >> 0x20)
  t257 = (v9073 >> (zext<64>(extract<7:0>(v9064)) & 0x3f))
  t258 = (v9087 + v9035)
  t259 = (v9080 ^ v9058)
  t260 = (v9097 * v9045)
  t261 = (v9110 ^ v9108)
  t262 = (v9112 * v9108)
  t263 = (v9123 >> 0x3c)
  t264 = (v9132 >> 0x20)
  t265 = (v9134 >> (zext<64>(extract<7:0>(v9125)) & 0x3f))
  t266 = (v9141 ^ v9119)
  t267 = (v9148 * v9108)
  t268 = (v9104 ^ v9155)
  t269 = (v9166 ^ v9159)
  t270 = (v9177 ^ v9175)
  t271 = (v9179 * v9175)
  t272 = (v9190 >> 0x3c)
  t273 = (v9199 >> 0x20)
  t274 = (v9201 >> (zext<64>(extract<7:0>(v9192)) & 0x3f))
  t275 = (v9208 ^ v9186)
  t276 = (v9215 * v9175)
  t277 = (v9222 ^ v9155)
  t278 = (v9235 ^ v9233)
  t279 = (v9237 * v9233)
  t280 = (v9248 >> 0x3c)
  t281 = (v9257 >> 0x20)
  t282 = (v9259 >> (zext<64>(extract<7:0>(v9250)) & 0x3f))
  t283 = (v9273 ^ v9226)
  t284 = (v9275 | v9168)
  t285 = (v9266 ^ v9244)
  t286 = (v9289 * v9233)
  t287 = (v9296 ^ v9155)
  t288 = (v9307 ^ v9300)
  t289 = (v9333 + v8597)
  t290 = (v9343 - v9335)
  t291 = (v9309 | v9282)
  t292 = concat(0x0, ((v9382 == 1) ? 0x1 : 0x0))
  t293 = (v9390 ^ v9388)
  t294 = (v9392 * v9388)
  t295 = (v9403 >> 0x3c)
  t296 = (v9412 >> 0x20)
  t297 = (v9414 >> (zext<64>(extract<7:0>(v9405)) & 0x3f))
  t298 = (v9421 ^ v9399)
  t299 = (v9452 * v9388)
  t300 = (v9459 ^ v9155)
  t301 = (v9481 - v8597)
  t302 = (v9483 - v9331)
  t303 = (v9515 + v9507)
  t304 = (v9335 + v5372)
  t305 = (v9541 + v9533)
  t306 = (v9587 * v9589)
  t307 = zext<?>(v9595)
  t308 = (v9589 - v9596)
  t309 = (v9606 | v8415)
  t310 = (v9608 * v9598)
  t311 = (v9596 + v9626)
  t312 = -(v9630)
  t313 = (v9642 * v8531)
  t314 = (v9626 + v9650)
  t315 = (v9598 - v9654)
  t316 = (v9694 - v9650)
  t317 = (v9591 - v9630)
  t318 = (v9710 - v9650)
  t319 = (v9650 + v9630)
  t320 = (v9718 - v9736)
  t321 = (v9662 - v9736)
  t322 = (v9726 + v9736)
  t323 = zext<?>(v9820)
  t324 = zext<?>(v9823)
  t325 = zext<?>(v9831)
  t326 = zext<?>(v9842)
  t327 = zext<?>(v9847)
  t328 = zext<?>(v9855)
  t329 = zext<?>(v9864)
  t330 = zext<?>(v9873)
  t331 = zext<?>(v9882)
  t332 = (v9892 >> 0x1e)
  t333 = (v9901 >> 0x1d)
  t334 = zext<?>(v9910)
  t335 = concat(0x0, ((v9927 == 1) ? 0x1 : 0x0))
  t336 = concat(0x0, (((~(v9944) & ~(v9948)) == 1) ? 0x1 : 0x0))
  t337 = zext<?>(v9952)
  t338 = zext<?>(v9963)
  t339 = zext<?>(v9968)
  t340 = zext<?>(v9976)
  t341 = zext<?>(v9985)
  t342 = zext<?>(v9994)
  t343 = (v9986 << 0x1e)
  t344 = (v9883 | v10002)
  t345 = (v10016 >> 0x3c)
  t346 = (v9818 >> 0x3b)
  t347 = concat(extract<63:8>(v10025), (extract<7:0>(v10025) & 0x4))
  t348 = concat(0x1f89ef, ((v10041 == 1) ? 0x1 : 0x0))
  t349 = concat(extract<63:8>(v9953), ((v10054 == 1) ? 0x1 : 0x0))
  t350 = concat(0x0, (((v9927 == 1) ? 0x1 : 0x0) & ((v10054 == 1) ? 0x1 : 0x0)))
  t351 = concat(0x0, ((((v9927 == 1) ? 0x1 : 0x0) & ((v10054 == 1) ? 0x1 : 0x0)) | ((v10041 == 1) ? 0x1 : 0x0)))
  t352 = concat(extract<63:8>(v9969), (((~(v10074) & ~(v10078)) == 1) ? 0x1 : 0x0))
  t353 = zext<?>(v10082)
  t354 = zext<?>(v10091)
  t355 = concat(extract<63:8>(v10092), ((v10105 == 1) ? 0x1 : 0x0))
  t356 = concat(0x0, ((((~(v9944) & ~(v9948)) == 1) ? 0x1 : 0x0) & ((v10105 == 1) ? 0x1 : 0x0)))
  t357 = concat(0x0, (((((~(v9944) & ~(v9948)) == 1) ? 0x1 : 0x0) & ((v10105 == 1) ? 0x1 : 0x0)) | (((~(v10074) & ~(v10078)) == 1) ? 0x1 : 0x0)))
  t358 = concat(0x0, ((((((~(v9944) & ~(v9948)) == 1) ? 0x1 : 0x0) & ((v10105 == 1) ? 0x1 : 0x0)) | (((~(v10074) & ~(v10078)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v10025) & 0x4)))
  t359 = concat(0x0, (((((v9927 == 1) ? 0x1 : 0x0) & ((v10054 == 1) ? 0x1 : 0x0)) | ((v10041 == 1) ? 0x1 : 0x0)) + extract<7:0>(v10018)))
  t360 = concat(0x0, ((((((v9927 == 1) ? 0x1 : 0x0) & ((v10054 == 1) ? 0x1 : 0x0)) | ((v10041 == 1) ? 0x1 : 0x0)) + extract<7:0>(v10018)) - ((((((~(v9944) & ~(v9948)) == 1) ? 0x1 : 0x0) & ((v10105 == 1) ? 0x1 : 0x0)) | (((~(v10074) & ~(v10078)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v10025) & 0x4))))
  t361 = (v10009 & v10146)
  t362 = concat(0x0, (((((((v9927 == 1) ? 0x1 : 0x0) & ((v10054 == 1) ? 0x1 : 0x0)) | ((v10041 == 1) ? 0x1 : 0x0)) + extract<7:0>(v10018)) - ((((((~(v9944) & ~(v9948)) == 1) ? 0x1 : 0x0) & ((v10105 == 1) ? 0x1 : 0x0)) | (((~(v10074) & ~(v10078)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v10025) & 0x4))) + 0xa))
  t363 = zext<?>(v10164)
  t364 = (v10165 << 0x3c)
  t365 = (v10148 | v10167)
  t366 = (v10181 - v10174)
  t367 = (v10191 * v10195)
  t368 = (v10203 - v10174)
  t369 = (v10174 + v10197)
  t370 = (v10205 - v10197)
  t371 = (v10193 - v10197)
  t372 = (v10239 | v9734)
  t373 = (v10221 * v10241)
  t374 = (v10213 + v10259)
  t375 = (v10271 - v10259)
  t376 = (v10337 - v10330)
  t377 = (v10347 + v10339)
  t378 = (v10384 | v10237)
  t379 = (v10398 * v10349)
  t380 = (v10411 + v10405)
  t381 = (v10458 - v10440)
  t382 = (v10479 | v10237)
  t383 = (v10460 + v10488)
  t384 = (v10481 * v10490)
  t385 = zext<?>(v10502)
  t386 = zext<?>(v10510)
  t387 = zext<?>(v10525)
  t388 = zext<?>(v10528)
  t389 = zext<?>(v10536)
  t390 = (v10551 >> 0x1f)
  t391 = zext<?>(v10560)
  t392 = zext<?>(v10563)
  t393 = zext<?>(v10580)
  t394 = zext<?>(v10583)
  t395 = concat(0x0, (((~(v10617) & ~(v10621)) == 1) ? 0x1 : 0x0))
  t396 = zext<?>(v10635)
  t397 = zext<?>(v10651)
  t398 = zext<?>(v10660)
  t399 = (v10652 << 0x1f)
  t400 = (v10500 >> 0x3e)
  t401 = concat(0x0, extract<7:0>(v10682))
  t402 = concat(extract<63:8>(v10564), 0x0)
  t403 = concat(extract<63:8>(v10661), (((~(v10748) & ~(v10752)) == 1) ? 0x1 : 0x0))
  t404 = zext<?>(v10808)
  t405 = zext<?>(v10817)
  t406 = concat(extract<63:8>(v10818), ((v10831 == 1) ? 0x1 : 0x0))
  t407 = concat(0x0, ((((~(v10617) & ~(v10621)) == 1) ? 0x1 : 0x0) & ((v10831 == 1) ? 0x1 : 0x0)))
  t408 = concat(0x0, (((((~(v10617) & ~(v10621)) == 1) ? 0x1 : 0x0) & ((v10831 == 1) ? 0x1 : 0x0)) | (((~(v10748) & ~(v10752)) == 1) ? 0x1 : 0x0)))
  t409 = concat(0x0, ((((((~(v10617) & ~(v10621)) == 1) ? 0x1 : 0x0) & ((v10831 == 1) ? 0x1 : 0x0)) | (((~(v10748) & ~(v10752)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10682)))
  t410 = concat(0x0, (extract<7:0>(v10682) - ((((((~(v10617) & ~(v10621)) == 1) ? 0x1 : 0x0) & ((v10831 == 1) ? 0x1 : 0x0)) | (((~(v10748) & ~(v10752)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10682))))
  t411 = (v10881 & v10675)
  t412 = zext<?>(v10891)
  t413 = (v10892 << 0x3e)
  t414 = (v10488 - v10492)
  t415 = (v10909 - v10911)
  t416 = (v10883 + v10913)
  t417 = (v10921 + v10894)
  t418 = (v10937 * v5476)
  t419 = (v10939 + v10913)
  t420 = (v10901 + v10460)
  t421 = (v10492 + v10911)
  t422 = (v10943 - v10969)
  t423 = (v10951 - v10969)
  t424 = (v10959 + v10969)
  t425 = (v11019 + v11011)
  t426 = (v11188 * v11166)
  t427 = (v11147 + v11190)
  t428 = (v11180 - v11190)
  t429 = (v11166 - v11190)
  t430 = (v11274 | v11278)
  t431 = (v11280 | v11267)
  t432 = (v11301 * v11294)
  t433 = (v11307 + v11303)
  t434 = (v11381 - v11530)
  t435 = (v11523 - v11530)
  t436 = (v11574 - v11540)
  t437 = (v11582 + v11567)
  t438 = (v11590 * v11278)
  t439 = (v11600 + v11540)
  t440 = (v11530 + v11604)
  t441 = -(v11604)
  t442 = (v11637 + v11612)
  t443 = (v11662 * v11294)
  t444 = (v11668 + v11664)
  t445 = (v11695 - v11693)
  t446 = (v11705 * v11697)
  t447 = -(v11693)
  t448 = (v11713 - v11707)
  t449 = (v11721 * v10241)
  t450 = (v11693 + v11707)
  t451 = (v11697 - v11707)
  t452 = (v11733 + v11729)
  t453 = (v11741 - v11729)
  t454 = (v11874 + v9463)
  t455 = (v11951 * v11598)
  t456 = (v11945 - v11959)
  t457 = (v11971 + v11963)
  t458 = (v11963 - v11981)
  t459 = (v11993 + v11985)
  t460 = (v12017 + v12015)
  t461 = (v12031 + v11959)
  t462 = (v12039 + v11981)
  t463 = (v12071 + v12063)
  t464 = (v12073 + v9568)
  t465 = (v12255 * v12253)
  t466 = (v12261 >> 0x20)
  t467 = (v12270 >> 0x3c)
  t468 = (v12263 >> (zext<64>(extract<7:0>(v12272)) & 0x3f))
  t469 = (v12279 ^ v12257)
  t470 = (v12288 * v12253)
  t471 = (v12295 ^ v12249)
  t472 = (v12251 << 0x30)
  t473 = (v12306 | v12145)
  t474 = (v12320 * v12299)
  t475 = -(v12322)
  t476 = (v12338 * v12299)
  t477 = (v12344 ^ v12249)
  t478 = (v12346 ^ v12340)
  t479 = (v12360 * v12299)
  t480 = (v12366 - v12362)
  t481 = extract<63:56>(v2048)
  t482 = extract<55:48>(v2048)
  t483 = extract<47:40>(v2048)
  t484 = extract<39:32>(v2048)
  t485 = extract<31:24>(v2048)
  t486 = extract<23:16>(v2048)
  t487 = extract<15:8>(v2048)
  t488 = extract<63:56>(v2050)
  t489 = extract<55:48>(v2050)
  t490 = extract<47:40>(v2050)
  t491 = extract<39:32>(v2050)
  t492 = extract<31:24>(v2050)
  t493 = extract<23:16>(v2050)
  t494 = extract<15:8>(v2050)
  t495 = extract<63:56>(v2054)
  t496 = extract<55:48>(v2054)
  t497 = extract<47:40>(v2054)
  t498 = extract<39:32>(v2054)
  t499 = extract<31:24>(v2054)
  t500 = extract<23:16>(v2054)
  t501 = extract<15:8>(v2054)
  t502 = extract<63:56>(v2058)
  t503 = extract<55:48>(v2058)
  t504 = extract<47:40>(v2058)
  t505 = extract<39:32>(v2058)
  t506 = extract<31:24>(v2058)
  t507 = extract<23:16>(v2058)
  t508 = extract<15:8>(v2058)
  t509 = extract<63:56>(v2056)
  t510 = extract<55:48>(v2056)
  t511 = extract<47:40>(v2056)
  t512 = extract<39:32>(v2056)
  t513 = extract<31:24>(v2056)
  t514 = extract<23:16>(v2056)
  t515 = extract<15:8>(v2056)
  t516 = extract<63:56>(v2051)
  t517 = extract<55:48>(v2051)
  t518 = extract<47:40>(v2051)
  t519 = extract<39:32>(v2051)
  t520 = extract<31:24>(v2051)
  t521 = extract<23:16>(v2051)
  t522 = extract<15:8>(v2051)
  t523 = extract<63:56>(v2053)
  t524 = extract<55:48>(v2053)
  t525 = extract<47:40>(v2053)
  t526 = extract<39:32>(v2053)
  t527 = extract<31:24>(v2053)
  t528 = extract<23:16>(v2053)
  t529 = extract<15:8>(v2053)
  t530 = extract<63:56>(v2055)
  t531 = extract<55:48>(v2055)
  t532 = extract<47:40>(v2055)
  t533 = extract<39:32>(v2055)
  t534 = extract<31:24>(v2055)
  t535 = extract<23:16>(v2055)
  t536 = extract<15:8>(v2055)
  t537 = extract<63:56>(v2057)
  t538 = extract<55:48>(v2057)
  t539 = extract<47:40>(v2057)
  t540 = extract<39:32>(v2057)
  t541 = extract<31:24>(v2057)
  t542 = extract<23:16>(v2057)
  t543 = extract<15:8>(v2057)
  t544 = extract<63:56>(v2403)
  t545 = extract<55:48>(v2403)
  t546 = extract<47:40>(v2403)
  t547 = extract<39:32>(v2403)
  t548 = extract<31:24>(v2403)
  t549 = extract<23:16>(v2403)
  t550 = extract<15:8>(v2403)
  t551 = extract<63:56>(v2059)
  t552 = extract<55:48>(v2059)
  t553 = extract<47:40>(v2059)
  t554 = extract<39:32>(v2059)
  t555 = extract<31:24>(v2059)
  t556 = extract<23:16>(v2059)
  t557 = extract<15:8>(v2059)
  t558 = extract<63:56>(v2049)
  t559 = extract<55:48>(v2049)
  t560 = extract<47:40>(v2049)
  t561 = extract<39:32>(v2049)
  t562 = extract<31:24>(v2049)
  t563 = extract<23:16>(v2049)
  t564 = extract<15:8>(v2049)
  t565 = extract<63:56>(v2807)
  t566 = extract<55:48>(v2807)
  t567 = extract<47:40>(v2807)
  t568 = extract<39:32>(v2807)
  t569 = extract<31:24>(v2807)
  t570 = extract<23:16>(v2807)
  t571 = extract<15:8>(v2807)
  t572 = extract<63:56>(v2822)
  t573 = extract<55:48>(v2822)
  t574 = extract<47:40>(v2822)
  t575 = extract<39:32>(v2822)
  t576 = extract<31:24>(v2822)
  t577 = extract<23:16>(v2822)
  t578 = extract<15:8>(v2822)
  t579 = extract<63:56>(v2952)
  t580 = extract<55:48>(v2952)
  t581 = extract<47:40>(v2952)
  t582 = extract<39:32>(v2952)
  t583 = extract<31:24>(v2952)
  t584 = extract<23:16>(v2952)
  t585 = extract<15:8>(v2952)
  t586 = extract<63:56>(v2967)
  t587 = extract<55:48>(v2967)
  t588 = extract<47:40>(v2967)
  t589 = extract<39:32>(v2967)
  t590 = extract<31:24>(v2967)
  t591 = extract<23:16>(v2967)
  t592 = extract<15:8>(v2967)
  t593 = extract<63:56>(v2980)
  t594 = extract<55:48>(v2980)
  t595 = extract<47:40>(v2980)
  t596 = extract<39:32>(v2980)
  t597 = extract<31:24>(v2980)
  t598 = extract<23:16>(v2980)
  t599 = extract<15:8>(v2980)
  t600 = extract<63:56>(v2995)
  t601 = extract<55:48>(v2995)
  t602 = extract<47:40>(v2995)
  t603 = extract<39:32>(v2995)
  t604 = extract<31:24>(v2995)
  t605 = extract<23:16>(v2995)
  t606 = extract<15:8>(v2995)
  t607 = extract<63:56>(v2965)
  t608 = extract<55:48>(v2965)
  t609 = extract<47:40>(v2965)
  t610 = extract<39:32>(v2965)
  t611 = extract<31:24>(v2965)
  t612 = extract<23:16>(v2965)
  t613 = extract<15:8>(v2965)
  t614 = extract<63:56>(v2920)
  t615 = extract<55:48>(v2920)
  t616 = extract<47:40>(v2920)
  t617 = extract<39:32>(v2920)
  t618 = extract<31:24>(v2920)
  t619 = extract<23:16>(v2920)
  t620 = extract<15:8>(v2920)
  t621 = extract<63:56>(v2993)
  t622 = extract<55:48>(v2993)
  t623 = extract<47:40>(v2993)
  t624 = extract<39:32>(v2993)
  t625 = extract<31:24>(v2993)
  t626 = extract<23:16>(v2993)
  t627 = extract<15:8>(v2993)
  t628 = extract<63:56>(v3260)
  t629 = extract<55:48>(v3260)
  t630 = extract<47:40>(v3260)
  t631 = extract<39:32>(v3260)
  t632 = extract<31:24>(v3260)
  t633 = extract<23:16>(v3260)
  t634 = extract<15:8>(v3260)
  t635 = (v4216 - v4223)
  t636 = (extract<31:0>(v4426) & 0x8b349)
  t637 = (extract<31:0>(v4417) - v4433)
  t638 = (v4461 - v4401)
  t639 = (v4441 + zext<?>(v4470))
  t640 = (v4492 - v4450)
  t641 = (v4461 - v4454)
  t642 = (v4476 - zext<?>(v4518))
  t643 = extract<31:0>((0x4459a4 + v4525))
  t644 = (v4524 + extract<31:0>(v4514))
  t645 = (v4548 | 0x1)
  t646 = (v4492 - v4454)
  t647 = (v4551 - (v4562 + zext<?>(v4572)))
  t648 = (v4578 + 0x4459a5)
  t649 = extract<63:56>(v4673)
  t650 = extract<55:48>(v4673)
  t651 = extract<47:40>(v4673)
  t652 = extract<39:32>(v4673)
  t653 = extract<31:24>(v4673)
  t654 = extract<23:16>(v4673)
  t655 = extract<15:8>(v4673)
  t656 = extract<63:56>(v4715)
  t657 = extract<55:48>(v4715)
  t658 = extract<47:40>(v4715)
  t659 = extract<39:32>(v4715)
  t660 = extract<31:24>(v4715)
  t661 = extract<23:16>(v4715)
  t662 = extract<15:8>(v4715)
  t663 = extract<63:56>(v4789)
  t664 = extract<55:48>(v4789)
  t665 = extract<47:40>(v4789)
  t666 = extract<39:32>(v4789)
  t667 = extract<31:24>(v4789)
  t668 = extract<23:16>(v4789)
  t669 = extract<15:8>(v4789)
  t670 = extract<63:56>(v4659)
  t671 = extract<55:48>(v4659)
  t672 = extract<47:40>(v4659)
  t673 = extract<39:32>(v4659)
  t674 = extract<31:24>(v4659)
  t675 = extract<23:16>(v4659)
  t676 = extract<15:8>(v4659)
  t677 = extract<63:56>(v4871)
  t678 = extract<55:48>(v4871)
  t679 = extract<47:40>(v4871)
  t680 = extract<39:32>(v4871)
  t681 = extract<31:24>(v4871)
  t682 = extract<23:16>(v4871)
  t683 = extract<15:8>(v4871)
  t684 = extract<63:56>(v5035)
  t685 = extract<55:48>(v5035)
  t686 = extract<47:40>(v5035)
  t687 = extract<39:32>(v5035)
  t688 = extract<31:24>(v5035)
  t689 = extract<23:16>(v5035)
  t690 = extract<15:8>(v5035)
  t691 = extract<31:0>(v5062)
  t692 = (v5066 & 0x3fffffff)
  t693 = extract<31:24>(v5069)
  t694 = extract<23:16>(v5069)
  t695 = extract<15:8>(v5069)
  t696 = extract<31:0>((0x1c + v5062))
  t697 = (v5084 & 0x3fffffff)
  t698 = extract<63:56>(v5062)
  t699 = extract<55:48>(v5062)
  t700 = extract<47:40>(v5062)
  t701 = extract<39:32>(v5062)
  t702 = extract<31:24>(v5062)
  t703 = extract<23:16>(v5062)
  t704 = extract<15:8>(v5062)
  t705 = extract<31:0>(v5110)
  t706 = (v5117 & 0x3fffffff)
  t707 = extract<31:24>(v5120)
  t708 = extract<23:16>(v5120)
  t709 = extract<15:8>(v5120)
  t710 = (v5087 - v5069)
  t711 = (v5145 + zext<?>(v5139))
  t712 = (v5148 & 0x3fffffff)
  t713 = extract<63:56>(v5181)
  t714 = extract<55:48>(v5181)
  t715 = extract<47:40>(v5181)
  t716 = extract<39:32>(v5181)
  t717 = extract<31:24>(v5181)
  t718 = extract<23:16>(v5181)
  t719 = extract<15:8>(v5181)
  t720 = (v5159 - v5120)
  t721 = extract<31:0>(v5181)
  t722 = (extract<7:0>(v5181) + zext<?>(v5201))
  t723 = zext<?>(v5231)
  t724 = extract<63:56>(v5328)
  t725 = extract<55:48>(v5328)
  t726 = extract<47:40>(v5328)
  t727 = extract<39:32>(v5328)
  t728 = extract<31:24>(v5328)
  t729 = extract<23:16>(v5328)
  t730 = extract<15:8>(v5328)
  t731 = extract<63:56>(v5385)
  t732 = extract<55:48>(v5385)
  t733 = extract<47:40>(v5385)
  t734 = extract<39:32>(v5385)
  t735 = extract<31:24>(v5385)
  t736 = extract<23:16>(v5385)
  t737 = extract<15:8>(v5385)
  t738 = extract<63:56>(v5398)
  t739 = extract<55:48>(v5398)
  t740 = extract<47:40>(v5398)
  t741 = extract<39:32>(v5398)
  t742 = extract<31:24>(v5398)
  t743 = extract<23:16>(v5398)
  t744 = extract<15:8>(v5398)
  t745 = extract<63:56>(v5424)
  t746 = extract<55:48>(v5424)
  t747 = extract<47:40>(v5424)
  t748 = extract<39:32>(v5424)
  t749 = extract<31:24>(v5424)
  t750 = extract<23:16>(v5424)
  t751 = extract<15:8>(v5424)
  t752 = extract<63:56>(v5437)
  t753 = extract<55:48>(v5437)
  t754 = extract<47:40>(v5437)
  t755 = extract<39:32>(v5437)
  t756 = extract<31:24>(v5437)
  t757 = extract<23:16>(v5437)
  t758 = extract<15:8>(v5437)
  t759 = extract<63:56>(v5476)
  t760 = extract<55:48>(v5476)
  t761 = extract<47:40>(v5476)
  t762 = extract<39:32>(v5476)
  t763 = extract<31:24>(v5476)
  t764 = extract<23:16>(v5476)
  t765 = extract<15:8>(v5476)
  t766 = extract<63:56>(v5502)
  t767 = extract<55:48>(v5502)
  t768 = extract<47:40>(v5502)
  t769 = extract<39:32>(v5502)
  t770 = extract<31:24>(v5502)
  t771 = extract<23:16>(v5502)
  t772 = extract<15:8>(v5502)
  t773 = extract<63:56>(v5528)
  t774 = extract<55:48>(v5528)
  t775 = extract<47:40>(v5528)
  t776 = extract<39:32>(v5528)
  t777 = extract<31:24>(v5528)
  t778 = extract<23:16>(v5528)
  t779 = extract<15:8>(v5528)
  t780 = extract<63:56>(v5541)
  t781 = extract<55:48>(v5541)
  t782 = extract<47:40>(v5541)
  t783 = extract<39:32>(v5541)
  t784 = extract<31:24>(v5541)
  t785 = extract<23:16>(v5541)
  t786 = extract<15:8>(v5541)
  t787 = extract<31:0>((0x20 + v5947))
  t788 = (v5949 & 0x3fffffff)
  t789 = (v5954 - v5069)
  t790 = (extract<31:0>(v5110) + zext<?>(v5964))
  t791 = (v5970 & 0x3fffffff)
  t792 = (v5995 - v5120)
  t793 = (extract<7:0>(v6011) + zext<?>(v6005))
  t794 = zext<?>(v6021)
  t795 = (0x4d62e859 & extract<31:0>(v6066))
  t796 = extract<31:0>((v6062 + v6066))
  t797 = (v6076 - v6068)
  t798 = (v6081 - v6068)
  t799 = extract<31:0>(v6066)
  t800 = (v6099 & 0xfff)
  t801 = (v6076 & 0xfff)
  t802 = (v6090 & 0xfff)
  t803 = (v6128 >> 0xc)
  t804 = extract<31:0>((v6143 + v6134))
  t805 = (v6133 & 0xfff)
  t806 = (v6068 >> 0xb)
  t807 = (extract<15:0>(v6104) - extract<15:0>(v6112))
  t808 = (extract<15:0>(v6120) - extract<15:0>(v6112))
  t809 = (v6150 + extract<31:0>(v6186))
  t810 = (v6205 & 0xfff)
  t811 = (v6205 - v6163)
  t812 = (v6224 - extract<31:0>(v6203))
  t813 = (0xfff & v6233)
  t814 = (v6233 << 0xc)
  t815 = (v6250 | v6120)
  t816 = extract<31:0>(v6131)
  t817 = (v6273 >> 0x18)
  t818 = (v6068 >> 0x17)
  t819 = (extract<15:0>(v6153) - extract<15:0>(v6216))
  t820 = (0x4d62e + extract<31:0>(v6186))
  t821 = (v6302 & 0xfff)
  t822 = (extract<15:0>(v6242) - extract<15:0>(v6216))
  t823 = (v6163 + extract<31:0>(v6203))
  t824 = -(v6344)
  t825 = (v6353 & 0xfff)
  t826 = (v6258 & 0xffffff)
  t827 = (((extract<7:0>(v6276) + 0x4d) + (((((~(v6180) & ~(v6184)) == 1) ? 0x1 : 0x0) & ((v6316 == 1) ? 0x1 : 0x0)) | (((~(v6294) & ~(v6298)) == 1) ? 0x1 : 0x0))) - ((((((~(v6197) & ~(v6201)) == 1) ? 0x1 : 0x0) & ((v6367 == 1) ? 0x1 : 0x0)) | (((~(v6336) & ~(v6340)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6284)))
  t828 = zext<?>(v6427)
  t829 = (v6428 << 0x18)
  t830 = (v6419 | v6431)
  t831 = extract<31:24>(v6439)
  t832 = extract<23:16>(v6439)
  t833 = extract<15:8>(v6439)
  t834 = extract<15:8>(v7271)
  t835 = extract<15:0>(v7271)
  t836 = (v8087 - v8094)
  t837 = (extract<31:0>(v8115) & extract<31:0>(v8034))
  t838 = extract<63:56>(v8168)
  t839 = extract<55:48>(v8168)
  t840 = extract<47:40>(v8168)
  t841 = extract<39:32>(v8168)
  t842 = extract<31:24>(v8167)
  t843 = extract<23:16>(v8167)
  t844 = extract<15:8>(v8167)
  t845 = (extract<31:0>(v8480) & 0x1)
  t846 = (v8522 & 0x1)
  t847 = extract<63:56>(v8531)
  t848 = extract<55:48>(v8531)
  t849 = extract<47:40>(v8531)
  t850 = extract<39:32>(v8531)
  t851 = extract<31:24>(v8530)
  t852 = extract<23:16>(v8530)
  t853 = extract<15:8>(v8530)
  t854 = extract<63:56>(v9463)
  t855 = extract<55:48>(v9463)
  t856 = extract<47:40>(v9463)
  t857 = extract<39:32>(v9463)
  t858 = extract<31:24>(v9463)
  t859 = extract<23:16>(v9463)
  t860 = extract<15:8>(v9463)
  t861 = extract<63:56>(v9568)
  t862 = extract<55:48>(v9568)
  t863 = extract<47:40>(v9568)
  t864 = extract<39:32>(v9568)
  t865 = extract<31:24>(v9568)
  t866 = extract<23:16>(v9568)
  t867 = extract<15:8>(v9568)
  t868 = extract<31:0>(v5476)
  t869 = extract<63:56>(v9608)
  t870 = extract<55:48>(v9608)
  t871 = extract<47:40>(v9608)
  t872 = extract<39:32>(v9608)
  t873 = extract<31:24>(v9608)
  t874 = extract<23:16>(v9608)
  t875 = extract<15:8>(v9608)
  t876 = extract<31:0>(v9818)
  t877 = (v9820 & 0x13b71987)
  t878 = (v9823 + v9823)
  t879 = extract<31:0>((v9818 + v9840))
  t880 = (v9842 & 0x3fffffff)
  t881 = -(v9831)
  t882 = (v9855 + extract<31:0>(v9818))
  t883 = (v9864 + 0x33b71987)
  t884 = (v9873 & 0x3fffffff)
  t885 = (extract<31:0>(v9903) & 0x3f13df67)
  t886 = (v9847 - 0x33b71987)
  t887 = (v9882 - v9847)
  t888 = (extract<31:0>(v9894) + extract<31:0>(v9933))
  t889 = extract<31:0>((v9953 + v9961))
  t890 = (v9963 & 0x3fffffff)
  t891 = (v9963 - v9910)
  t892 = (v9976 - extract<31:0>(v9950))
  t893 = (0x3fffffff & v9985)
  t894 = (v9968 - 0x1f89efb3)
  t895 = (v9952 & 0x3fffffff)
  t896 = (v9994 - v9968)
  t897 = (v9910 + extract<31:0>(v9950))
  t898 = -(v10082)
  t899 = (v10091 & 0x3fffffff)
  t900 = (((((((v9927 == 1) ? 0x1 : 0x0) & ((v10054 == 1) ? 0x1 : 0x0)) | ((v10041 == 1) ? 0x1 : 0x0)) + extract<7:0>(v10018)) - ((((((~(v9944) & ~(v9948)) == 1) ? 0x1 : 0x0) & ((v10105 == 1) ? 0x1 : 0x0)) | (((~(v10074) & ~(v10078)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v10025) & 0x4))) + 0xa)
  t901 = zext<?>(v10163)
  t902 = extract<63:56>(v10241)
  t903 = extract<55:48>(v10241)
  t904 = extract<47:40>(v10241)
  t905 = extract<39:32>(v10241)
  t906 = extract<31:24>(v10241)
  t907 = extract<23:16>(v10241)
  t908 = extract<15:8>(v10241)
  t909 = extract<63:56>(v10307)
  t910 = extract<55:48>(v10307)
  t911 = extract<47:40>(v10307)
  t912 = extract<39:32>(v10307)
  t913 = extract<31:24>(v10307)
  t914 = extract<23:16>(v10307)
  t915 = extract<15:8>(v10307)
  t916 = extract<63:56>(v10419)
  t917 = extract<55:48>(v10419)
  t918 = extract<47:40>(v10419)
  t919 = extract<39:32>(v10419)
  t920 = extract<31:24>(v10419)
  t921 = extract<23:16>(v10419)
  t922 = extract<15:8>(v10419)
  t923 = extract<63:56>(v10460)
  t924 = extract<55:48>(v10460)
  t925 = extract<47:40>(v10460)
  t926 = extract<39:32>(v10460)
  t927 = extract<31:24>(v10460)
  t928 = extract<23:16>(v10460)
  t929 = extract<15:8>(v10460)
  t930 = extract<31:0>(v10500)
  t931 = (v10525 & 0x7fffffff)
  t932 = (v10510 & 0x7fffffff)
  t933 = extract<31:0>(v10553)
  t934 = (v10560 & 0x7fffffff)
  t935 = -(v10536)
  t936 = (v10580 & 0x7fffffff)
  t937 = -(extract<31:0>(v10623))
  t938 = (0x7fffffff & v10651)
  t939 = (v10660 - v10635)
  t940 = extract<63:56>(v10756)
  t941 = extract<55:48>(v10756)
  t942 = extract<47:40>(v10756)
  t943 = extract<39:32>(v10756)
  t944 = extract<31:24>(v10756)
  t945 = extract<23:16>(v10756)
  t946 = extract<15:8>(v10756)
  t947 = extract<63:56>(v9810)
  t948 = extract<55:48>(v9810)
  t949 = extract<47:40>(v9810)
  t950 = extract<39:32>(v9810)
  t951 = extract<31:24>(v9810)
  t952 = extract<23:16>(v9810)
  t953 = extract<15:8>(v9810)
  t954 = extract<63:56>(v10780)
  t955 = extract<55:48>(v10780)
  t956 = extract<47:40>(v10780)
  t957 = extract<39:32>(v10780)
  t958 = extract<31:24>(v10780)
  t959 = extract<23:16>(v10780)
  t960 = extract<15:8>(v10780)
  t961 = extract<63:56>(v10793)
  t962 = extract<55:48>(v10793)
  t963 = extract<47:40>(v10793)
  t964 = extract<39:32>(v10793)
  t965 = extract<31:24>(v10793)
  t966 = extract<23:16>(v10793)
  t967 = extract<15:8>(v10793)
  t968 = (v10583 + extract<31:0>(v10623))
  t969 = -(v10808)
  t970 = (v10817 & 0x7fffffff)
  t971 = (extract<7:0>(v10682) - ((((((~(v10617) & ~(v10621)) == 1) ? 0x1 : 0x0) & ((v10831 == 1) ? 0x1 : 0x0)) | (((~(v10748) & ~(v10752)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10682)))
  t972 = zext<?>(v10890)
  t973 = extract<63:56>(v11035)
  t974 = extract<55:48>(v11035)
  t975 = extract<47:40>(v11035)
  t976 = extract<39:32>(v11035)
  t977 = extract<31:24>(v11035)
  t978 = extract<23:16>(v11035)
  t979 = extract<15:8>(v11035)
  t980 = extract<63:56>(v11246)
  t981 = extract<55:48>(v11246)
  t982 = extract<47:40>(v11246)
  t983 = extract<39:32>(v11246)
  t984 = extract<31:24>(v11246)
  t985 = extract<23:16>(v11246)
  t986 = extract<15:8>(v11246)
  t987 = extract<63:56>(v11641)
  t988 = extract<55:48>(v11641)
  t989 = extract<47:40>(v11641)
  t990 = extract<39:32>(v11641)
  t991 = extract<31:24>(v11641)
  t992 = extract<23:16>(v11641)
  t993 = extract<15:8>(v11641)
  t994 = extract<63:56>(v11769)
  t995 = extract<55:48>(v11769)
  t996 = extract<47:40>(v11769)
  t997 = extract<39:32>(v11769)
  t998 = extract<31:24>(v11769)
  t999 = extract<23:16>(v11769)
  t1000 = extract<15:8>(v11769)
  t1001 = extract<63:56>(v12127)
  t1002 = extract<55:48>(v12127)
  t1003 = extract<47:40>(v12127)
  t1004 = extract<39:32>(v12127)
  t1005 = extract<31:24>(v12127)
  t1006 = extract<23:16>(v12127)
  t1007 = extract<15:8>(v12127)
  t1008 = extract<63:56>(v12135)
  t1009 = extract<55:48>(v12135)
  t1010 = extract<47:40>(v12135)
  t1011 = extract<39:32>(v12135)
  t1012 = extract<31:24>(v12135)
  t1013 = extract<23:16>(v12135)
  t1014 = extract<15:8>(v12135)
  t1015 = extract<63:56>(v12167)
  t1016 = extract<55:48>(v12167)
  t1017 = extract<47:40>(v12167)
  t1018 = extract<39:32>(v12167)
  t1019 = extract<31:24>(v12167)
  t1020 = extract<23:16>(v12167)
  t1021 = extract<15:8>(v12167)
  t1022 = extract<63:56>(v12165)
  t1023 = extract<55:48>(v12165)
  t1024 = extract<47:40>(v12165)
  t1025 = extract<39:32>(v12165)
  t1026 = extract<31:24>(v12165)
  t1027 = extract<23:16>(v12165)
  t1028 = extract<15:8>(v12165)
  t1029 = extract<7:0>(v12313)
  t1030 = (0x2 * extract<7:0>(v12313))
  t1031 = (0x3 * extract<7:0>(v12313))
  t1032 = (0x4 * extract<7:0>(v12313))
  t1033 = (0x5 * extract<7:0>(v12313))
  t1034 = (0x6 * extract<7:0>(v12313))
  t1035 = (0x7 * extract<7:0>(v12313))
  t1036 = (0x8 * extract<7:0>(v12313))
  t1037 = (0x9 * extract<7:0>(v12313))
  t1038 = (0xa * extract<7:0>(v12313))
  t1039 = (0xb * extract<7:0>(v12313))
  t1040 = (0xc * extract<7:0>(v12313))
  t1041 = (0xd * extract<7:0>(v12313))
  t1042 = (0xe * extract<7:0>(v12313))
  t1043 = (0xf * extract<7:0>(v12313))
  t1044 = (0x10 * extract<7:0>(v12313))
  t1045 = (0x11 * extract<7:0>(v12313))
  t1046 = (0x12 * extract<7:0>(v12313))
  t1047 = (0x13 * extract<7:0>(v12313))
  t1048 = (0x14 * extract<7:0>(v12313))
  t1049 = (0x15 * extract<7:0>(v12313))
  t1050 = (0x16 * extract<7:0>(v12313))
  t1051 = (0x17 * extract<7:0>(v12313))
  t1052 = (0x18 * extract<7:0>(v12313))
  t1053 = (0x19 * extract<7:0>(v12313))
  t1054 = (0x1a * extract<7:0>(v12313))
  t1055 = (0x1b * extract<7:0>(v12313))
  t1056 = (0x1c * extract<7:0>(v12313))
  t1057 = (0x1d * extract<7:0>(v12313))
  t1058 = (0x1e * extract<7:0>(v12313))
  t1059 = (0x1f * extract<7:0>(v12313))
  t1060 = (0x20 * extract<7:0>(v12313))
  t1061 = (0x21 * extract<7:0>(v12313))
  t1062 = (0x22 * extract<7:0>(v12313))
  t1063 = (0x23 * extract<7:0>(v12313))
  t1064 = (0x24 * extract<7:0>(v12313))
  t1065 = (0x25 * extract<7:0>(v12313))
  t1066 = (0x26 * extract<7:0>(v12313))
  t1067 = (0x27 * extract<7:0>(v12313))
  t1068 = (0x28 * extract<7:0>(v12313))
  t1069 = (0x29 * extract<7:0>(v12313))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142645054: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14159ee5b: mov rbp, rsp
    rbp = v2770;

    // 0x14159ee65: mov r13, r12
    r13 = v2673;

    // 0x14159ee68: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14159ee70: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14159ee7e: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x14159ee87: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14159ee93: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x14159eee7: mov r11, qword ptr [r13 + 0x88]
    r11 = v2058;

    // 0x14159eef2: mov rax, qword ptr [r13 + 0xc0]
    rax = v2390;

    // 0x14159eefd: mov rax, qword ptr [r13 + 0xf0]
    rax = v2406;

    // 0x14159ef08: mov r9, qword ptr [r13 + 0xf8]
    r9 = v2053;

    // 0x14159ef13: mov r14, qword ptr [r13 + 0x100]
    r14 = v2055;

    // 0x14159ef1a: mov rax, qword ptr [r13 + 0x120]
    rax = v2057;

    // 0x14159ef25: mov rsi, qword ptr [r13 + 0x150]
    rsi = v2403;

    // 0x14159ef30: mov rdx, qword ptr [r13 + 0x158]
    rdx = v2059;

    // 0x14159ef37: mov rax, qword ptr [r13 + 0x170]
    rax = v2049;

    // 0x14159f020: mov rax, qword ptr [rbp - 0x10]
    rax = v2967;

    // 0x14159f04d: mov r8, rcx
    r8 = v2883;

    // 0x14159f09d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2926;

    // 0x14159f0a1: mov rdx, rcx
    rdx = v3381;

    // 0x14159f0fa: mov r8, rax
    r8 = v3479;

    // 0x14159f107: mov rax, r10
    rax = v2820;

    // 0x14159f111: mov rcx, rax
    rcx = v3500;

    // 0x14159f118: mov rsi, rax
    rsi = v3500;

    // 0x14159f13a: mov rdi, r10
    rdi = v2820;

    // 0x14159f144: mov rcx, rdi
    rcx = v3570;

    // 0x14159f14b: mov rdx, rdi
    rdx = v3570;

    // 0x14159f176: mov r8, r10
    r8 = v2820;

    // 0x14159f180: mov rcx, r8
    rcx = v3638;

    // 0x14159f187: mov rdx, r8
    rdx = v3638;

    // 0x14159f1a5: mov r9, r10
    r9 = v2820;

    // 0x14159f1af: mov rcx, r9
    rcx = v3696;

    // 0x14159f1b6: mov r8, r9
    r8 = v3696;

    // 0x14159f1e4: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3403;

    // 0x14159f222: mov rcx, r10
    rcx = v3839;

    // 0x14159f229: mov r8, r10
    r8 = v3839;

    // 0x14159f254: mov r11, rax
    r11 = v3900;

    // 0x14159f265: mov r10, qword ptr [rbp - 0x20]
    r10 = v2995;

    // 0x14159f269: mov rsi, r10
    rsi = v3922;

    // 0x14159f26c: xor rsi, rax
    rsi = t1;

    // 0x14159f26f: imul rsi, rax
    rsi = t2;

    // 0x14159f273: mov rcx, rsi
    rcx = v3933;

    // 0x14159f276: shr rcx, 0x3c
    rcx = t3;

    // 0x14159f27a: mov rdx, rsi
    rdx = v3933;

    // 0x14159f27d: shr rdx, 0x20
    rdx = t4;

    // 0x14159f281: shr rdx, cl
    rdx = t5;

    // 0x14159f284: xor rdx, rsi
    rdx = t6;

    // 0x14159f291: mov r9, r10
    r9 = v3922;

    // 0x14159f294: xor r9, r8
    r9 = t7;

    // 0x14159f297: imul r9, r8
    r9 = t8;

    // 0x14159f29b: mov rcx, r9
    rcx = v3980;

    // 0x14159f29e: shr rcx, 0x3c
    rcx = t9;

    // 0x14159f2a2: mov rsi, r9
    rsi = v3980;

    // 0x14159f2a5: shr rsi, 0x20
    rsi = t10;

    // 0x14159f2a9: shr rsi, cl
    rsi = t11;

    // 0x14159f2ac: imul rdx, rax
    rdx = t12;

    // 0x14159f2b0: xor rsi, r9
    rsi = t13;

    // 0x14159f2b3: imul rsi, r8
    rsi = t14;

    // 0x14159f2b7: xor rsi, rdx
    rsi = t15;

    // 0x14159f2c4: mov r8, r10
    r8 = v3922;

    // 0x14159f2c7: xor r8, rax
    r8 = t16;

    // 0x14159f2ca: imul r8, rax
    r8 = t17;

    // 0x14159f2ce: mov rcx, r8
    rcx = v4042;

    // 0x14159f2d1: shr rcx, 0x3c
    rcx = t18;

    // 0x14159f2d5: mov r9, r8
    r9 = v4042;

    // 0x14159f2d8: shr r9, 0x20
    r9 = t19;

    // 0x14159f2dc: shr r9, cl
    r9 = t20;

    // 0x14159f2e9: xor rcx, rsi
    rcx = t21;

    // 0x14159f2ec: xor r9, r8
    r9 = t22;

    // 0x14159f2ef: imul r9, rax
    r9 = t23;

    // 0x14159f2f3: xor r9, rdx
    r9 = t24;

    // 0x14159f300: xor rsi, r9
    rsi = t25;

    // 0x14159f317: sub rax, rbx
    rax = v4120;

    // 0x14159f326: or rsi, rcx
    rsi = t26;

    // 0x14159f329: sete r8b
    r8 = t27;

    // 0x14159f337: mov r9, r10
    r9 = v3922;

    // 0x14159f33a: mov r11, r10
    r11 = v3922;

    // 0x14159f33d: xor r9, rsi
    r9 = t28;

    // 0x14159f340: imul r9, rsi
    r9 = t29;

    // 0x14159f344: mov rcx, r9
    rcx = v4169;

    // 0x14159f347: shr rcx, 0x3c
    rcx = t30;

    // 0x14159f34b: mov r10, r9
    r10 = v4169;

    // 0x14159f34e: shr r10, 0x20
    r10 = t31;

    // 0x14159f352: shr r10, cl
    r10 = t32;

    // 0x14159f358: xor r10, r9
    r10 = t33;

    // 0x14159f35b: imul r10, rsi
    r10 = t34;

    // 0x14159f35f: xor r10, rdx
    r10 = t35;

    // 0x14159f378: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3763;

    // 0x14159f380: sete sil
    rsi = t36;

    // 0x14159f394: mov r10, r11
    r10 = v4160;

    // 0x14159f397: xor r10, r9
    r10 = t37;

    // 0x14159f39a: imul r10, r9
    r10 = t38;

    // 0x14159f39e: mov rcx, r10
    rcx = v4277;

    // 0x14159f3a1: shr rcx, 0x3c
    rcx = t39;

    // 0x14159f3a5: mov r8, r10
    r8 = v4277;

    // 0x14159f3a8: shr r8, 0x20
    r8 = t40;

    // 0x14159f3ac: shr r8, cl
    r8 = t41;

    // 0x14159f3af: xor r8, r10
    r8 = t42;

    // 0x14159f3b2: imul r8, r9
    r8 = t43;

    // 0x14159f3b6: xor r8, rdx
    r8 = t44;

    // 0x14159f3b9: add rax, rbx
    rax = v4107;

    // 0x14159f3bc: mov rcx, r8
    rcx = v4317;

    // 0x14159f3bf: sub rcx, rax
    rcx = v4332;

    // 0x14159f3cc: add rdx, rcx
    rdx = t45;

    // 0x14159f3cf: add rax, qword ptr [rbp - 0x30]
    rax = v2794;

    // 0x14159f3e4: add r15, rdx
    r15 = v4362;

    // 0x14159f3f1: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2807;

    // 0x14159f3f5: and rax, rdi
    rax = t46;

    // 0x14159f3f8: add rax, rax
    rax = t47;

    // 0x14159f405: lea r11, [rdi + r9]
    r11 = t48;

    // 0x14159f409: mov rdx, r11
    rdx = v4403;

    // 0x14159f40c: sub rdx, rax
    rdx = t49;

    // 0x14159f40f: mov rax, rdi
    rax = v4384;

    // 0x14159f412: shr rax, 0x29
    rax = t50;

    // 0x14159f416: mov rcx, rdi
    rcx = v4384;

    // 0x14159f419: shr rcx, 0x28
    rcx = t51;

    // 0x14159f41d: and ecx, 0x8b349
    rcx = t52;

    // 0x14159f423: sub eax, ecx
    rax = t53;

    // 0x14159f42f: mov rcx, rdx
    rcx = v4407;

    // 0x14159f432: and rcx, r10
    rcx = t54;

    // 0x14159f435: and r11, r10
    r11 = t55;

    // 0x14159f43b: adc eax, 0
    rax = t56;

    // 0x14159f43e: dec rdx
    rdx = t57;

    // 0x14159f441: and rdx, r10
    rdx = t58;

    // 0x14159f44a: setne r9b
    r9 = t59;

    // 0x14159f451: sbb eax, 0
    rax = t60;

    // 0x14159f454: mov r10, qword ptr [rbp - 0x58]
    r10 = v3529;

    // 0x14159f458: mov r11, qword ptr [rbp - 0x40]
    r11 = v3799;

    // 0x14159f460: lea r11d, [rax + 0x4459a4]
    r11 = t61;

    // 0x14159f467: add eax, r9d
    rax = t62;

    // 0x14159f46a: mov ebx, r11d
    rbx = t61;

    // 0x14159f46d: or ebx, 1
    rbx = t63;

    // 0x14159f473: sbb eax, ebx
    rax = t64;

    // 0x14159f47d: add eax, 0x4459a5
    rax = t65;

    // 0x14159f482: shl rax, 0x29
    rax = t66;

    // 0x14159f486: or rax, rcx
    rax = t67;

    // 0x14159f491: or r14, rsi
    r14 = v4623;

    // 0x14159f494: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2980;

    // 0x14159f498: sub rdx, rdi
    rdx = t68;

    // 0x14159f49b: imul rdx, r14
    rdx = v4639;

    // 0x14159f49f: add rdx, rdi
    rdx = t69;

    // 0x14159f4a2: mov r9, rdx
    r9 = v4651;

    // 0x14159f4a5: sub rdi, rax
    rdi = t70;

    // 0x14159f4a8: imul rdi, r14
    rdi = v4661;

    // 0x14159f4ac: add rdi, rax
    rdi = t71;

    // 0x14159f4c1: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2822;

    // 0x14159f4c5: imul rax, rdx
    rax = t72;

    // 0x14159f4cd: add rax, rdx
    rax = v4705;

    // 0x14159f4d4: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2939;

    // 0x14159f4e9: imul rax, r14
    rax = v4746;

    // 0x14159f502: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2952;

    // 0x14159f506: imul rax, rdx
    rax = t73;

    // 0x14159f50e: add rax, rdx
    rax = v4779;

    // 0x14159f51f: shl r11, 0x29
    r11 = t74;

    // 0x14159f523: or r11, rcx
    r11 = t75;

    // 0x14159f531: shr r11, cl
    r11 = t76;

    // 0x14159f534: mov rax, qword ptr [rbp - 0x20]
    rax = v2995;

    // 0x14159f538: sub rax, r11
    rax = t77;

    // 0x14159f53b: imul rax, r14
    rax = v4859;

    // 0x14159f53f: add rax, r11
    rax = t78;

    // 0x14159f553: add rax, r8
    rax = t79;

    // 0x14159f568: add rcx, rax
    rcx = v4902;

    // 0x14159f57c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3900;

    // 0x14159f59c: add rdx, rcx
    rdx = v4947;

    // 0x14159f5a4: sub rcx, rdx
    rcx = v4943;

    // 0x14159f5b1: add r8, rcx
    r8 = v4969;

    // 0x14159f5b8: add rax, qword ptr [rbp - 0x28]
    rax = v2926;

    // 0x14159f5bc: add rax, rdx
    rax = v4983;

    // 0x14159f5bf: add rax, r8
    rax = v4991;

    // 0x14159f5d2: mov r12, r13
    r12 = v2792;

    // 0x14159f5dc: pop rbp
    rbp = v2057;

    // 0x142b82ed2: mov rbp, rsp
    rbp = v5040;

    // 0x142b82edc: mov rax, qword ptr [r12 + 0xf8]
    rax = v4789;

    // 0x142b82ee9: mov ecx, eax
    rcx = t80;

    // 0x142b82eeb: and ecx, esi
    rcx = t81;

    // 0x142b82ef0: lea r9d, [rax + 0x1c]
    r9 = t82;

    // 0x142b82ef4: and r9d, esi
    r9 = t83;

    // 0x142b82ef7: mov r11, rax
    r11 = v5062;

    // 0x142b82efa: mov rdx, rax
    rdx = v5062;

    // 0x142b82f04: shr r11, 0x1e
    r11 = t84;

    // 0x142b82f08: mov eax, r11d
    rax = t85;

    // 0x142b82f0b: and eax, esi
    rax = t86;

    // 0x142b82f0d: mov edi, eax
    rdi = t86;

    // 0x142b82f15: mov eax, r11d
    rax = t87;

    // 0x142b82f18: adc eax, 0
    rax = t88;

    // 0x142b82f1b: mov ecx, eax
    rcx = t88;

    // 0x142b82f1d: and ecx, esi
    rcx = t89;

    // 0x142b82f1f: shl rax, 0x1e
    rax = t90;

    // 0x142b82f23: or r9, rax
    r9 = t91;

    // 0x142b82f26: shr rdx, 0x3c
    rdx = t92;

    // 0x142b82f30: mov eax, edx
    rax = t93;

    // 0x142b82f32: adc al, 0
    rax = t94;

    // 0x142b82f34: mov rdx, qword ptr [r12 + 0x198]
    rdx = v4914;

    // 0x142b82f40: movzx eax, al
    rax = t95;

    // 0x142b82f43: shl rax, 0x3c
    rax = t96;

    // 0x142b82f51: and r9, rcx
    r9 = t97;

    // 0x142b82f54: or r9, rax
    r9 = t98;

    // 0x142b82f87: sub rax, r9
    rax = t99;

    // 0x142b82f8a: imul rax, rcx
    rax = v5320;

    // 0x142b82f8e: mov rdx, rax
    rdx = v5328;

    // 0x142b82f95: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v4758;

    // 0x142b82fb2: mov rcx, rax
    rcx = v5360;

    // 0x142b82fb5: mov al, byte ptr [r12 + 0x100]
    rax = t100;

    // 0x142b82fc0: mov rax, qword ptr [r12]
    rax = v4374;

    // 0x142b82fcb: mov rax, qword ptr [r12 + 8]
    rax = v4673;

    // 0x142b82fd4: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142b82fe9: mov rax, qword ptr [r12 + 0x50]
    rax = v4715;

    // 0x142b82ff5: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x142b83001: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142b8300d: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x142b8301c: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x142b8303a: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x142b83058: mov rax, qword ptr [r12 + 0x150]
    rax = v4659;

    // 0x142b83067: mov rax, qword ptr [r12 + 0x170]
    rax = v4871;

    // 0x142b83083: mov r10, rcx
    r10 = v5364;

    // 0x142b830fd: mov rax, qword ptr [rbp - 0xe0]
    rax = v5364;

    // 0x142b8315c: mov rax, qword ptr [rbp - 0x30]
    rax = v5328;

    // 0x142b83164: mov rax, qword ptr [rbp - 0xf0]
    rax = v5062;

    // 0x142b8316b: lea r9d, [rax + 0x20]
    r9 = t101;

    // 0x142b83174: and r9d, ecx
    r9 = t102;

    // 0x142b8317b: adc r11d, 0
    r11 = t103;

    // 0x142b8317f: mov eax, r11d
    rax = t103;

    // 0x142b83182: shl r11, 0x1e
    r11 = t104;

    // 0x142b83186: or r9, r11
    r9 = t105;

    // 0x142b83189: and eax, ecx
    rax = t106;

    // 0x142b8318e: mov rax, qword ptr [rbp - 0x10]
    rax = v5181;

    // 0x142b83192: adc al, 0
    rax = t107;

    // 0x142b83194: movzx eax, al
    rax = t108;

    // 0x142b83197: shl rax, 0x3c
    rax = t109;

    // 0x142b831a5: and r9, rcx
    r9 = t110;

    // 0x142b831a8: or r9, rax
    r9 = t111;

    // 0x142b831af: sub rbx, r9
    rbx = t112;

    // 0x142b831b2: imul rbx, qword ptr [rbp - 8]
    rbx = v6050;

    // 0x142b831bd: mov r10, qword ptr [rbp - 0x78]
    r10 = v5398;

    // 0x142b831c1: and edi, r10d
    rdi = t113;

    // 0x142b831c4: lea esi, [rcx + r10]
    rsi = t114;

    // 0x142b831c8: mov edx, esi
    rdx = t114;

    // 0x142b831ca: sub esi, edi
    rsi = t115;

    // 0x142b831cc: sub esi, edi
    rsi = t116;

    // 0x142b831ce: mov r11d, r10d
    r11 = t117;

    // 0x142b831d6: and r11d, eax
    r11 = t118;

    // 0x142b831d9: and edx, eax
    rdx = t119;

    // 0x142b831db: and esi, eax
    rsi = t120;

    // 0x142b831dd: mov r12d, r10d
    r12 = t121;

    // 0x142b831e0: mov r13, r10
    r13 = v6066;

    // 0x142b831e3: shr r12d, 0xc
    r12 = t122;

    // 0x142b831ee: lea r8d, [r15 + r12]
    r8 = t123;

    // 0x142b831f2: and r12d, eax
    r12 = t124;

    // 0x142b831f5: mov r14d, edi
    r14 = t113;

    // 0x142b831f8: shr r14d, 0xb
    r14 = t125;

    // 0x142b83203: seta r10b
    r10 = t126;

    // 0x142b8320d: seta r11b
    r11 = t127;

    // 0x142b83211: add r8d, r10d
    r8 = t128;

    // 0x142b83214: mov edx, r8d
    rdx = t128;

    // 0x142b83217: and edx, eax
    rdx = t129;

    // 0x142b83219: sub r8d, r14d
    r8 = t130;

    // 0x142b8321c: sub r8d, r11d
    r8 = t131;

    // 0x142b8321f: and eax, r8d
    rax = t132;

    // 0x142b83222: shl r8d, 0xc
    r8 = t133;

    // 0x142b83226: or r8d, esi
    r8 = t134;

    // 0x142b8322c: mov esi, r13d
    rsi = t135;

    // 0x142b8322f: shr esi, 0x18
    rsi = t136;

    // 0x142b83232: shr edi, 0x17
    rdi = t137;

    // 0x142b83239: seta r12b
    r12 = t138;

    // 0x142b8323d: add r15d, r10d
    r15 = t139;

    // 0x142b83247: sete r15b
    r15 = t140;

    // 0x142b8324b: and r10b, r15b
    r10 = t141;

    // 0x142b8324e: or r10b, r12b
    r10 = t142;

    // 0x142b83254: seta dl
    rdx = t143;

    // 0x142b83257: add r14d, r11d
    r14 = t144;

    // 0x142b8325a: neg r14d
    r14 = t145;

    // 0x142b83264: sete r14b
    r14 = t146;

    // 0x142b83268: and r11b, r14b
    r11 = t147;

    // 0x142b8326b: or r11b, dl
    r11 = t148;

    // 0x142b8326e: add r11b, dil
    r11 = t149;

    // 0x142b83271: add sil, cl
    rsi = t150;

    // 0x142b83274: add sil, r10b
    rsi = t151;

    // 0x142b83277: sub sil, r11b
    rsi = t152;

    // 0x142b8327f: and r8d, eax
    r8 = t153;

    // 0x142b83282: movzx ecx, sil
    rcx = t154;

    // 0x142b83286: shl ecx, 0x18
    rcx = t155;

    // 0x142b83289: or r8d, ecx
    r8 = t156;

    // 0x142b8329a: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5345;

    // 0x142b832a1: mov rdx, r8
    rdx = v6456;

    // 0x142b832a4: xor rdx, rax
    rdx = v6454;

    // 0x142b832ab: mov rcx, rdx
    rcx = v6467;

    // 0x142b832b2: mov r10, rdx
    r10 = v6467;

    // 0x142b832c6: mov rdi, r8
    rdi = v6456;

    // 0x142b832c9: mov r9, r8
    r9 = v6456;

    // 0x142b832cc: xor rdi, rsi
    rdi = v6496;

    // 0x142b832d3: mov rcx, rdi
    rcx = v6509;

    // 0x142b832da: mov r8, rdi
    r8 = v6509;

    // 0x142b832f9: mov rax, r15
    rax = v6560;

    // 0x142b832fc: mov r12, qword ptr [rbp - 0xc8]
    r12 = v5411;

    // 0x142b83326: mov rdi, r9
    rdi = v6500;

    // 0x142b83329: xor rdi, rdx
    rdi = v6600;

    // 0x142b83330: mov rcx, rdi
    rcx = v6611;

    // 0x142b83337: mov r8, rdi
    r8 = v6611;

    // 0x142b8336d: mov rdi, r9
    rdi = v6500;

    // 0x142b83370: xor rdi, rsi
    rdi = v6695;

    // 0x142b83377: mov rcx, rdi
    rcx = v6706;

    // 0x142b8337e: mov r8, rdi
    r8 = v6706;

    // 0x142b833ac: imul rax, r11
    rax = v6566;

    // 0x142b833bc: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5218;

    // 0x142b833c6: mov rcx, rdx
    rcx = v6797;

    // 0x142b833d1: mov rdx, r14
    rdx = v6812;

    // 0x142b833dd: mov r10, qword ptr [rbp - 0x70]
    r10 = v5275;

    // 0x142b833e1: or r10, rcx
    r10 = v6799;

    // 0x142b833e4: imul rdx, r10
    rdx = v6824;

    // 0x142b83400: mov rdx, r12
    rdx = v6564;

    // 0x142b83415: mov rsi, r12
    rsi = v6564;

    // 0x142b83421: mov r9, rsi
    r9 = v6907;

    // 0x142b83435: mov rsi, r15
    rsi = v6560;

    // 0x142b8343b: imul rsi, r11
    rsi = v6961;

    // 0x142b8343f: mov rcx, r14
    rcx = v6812;

    // 0x142b8344f: imul rcx, r10
    rcx = v7002;

    // 0x142b8346d: mov rsi, r15
    rsi = v6560;

    // 0x142b83473: imul rsi, r11
    rsi = v7057;

    // 0x142b8347b: mov rdx, r14
    rdx = v6812;

    // 0x142b83484: imul rdx, r10
    rdx = v7090;

    // 0x142b83496: mov rdi, rbx
    rdi = v6787;

    // 0x142b8349c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5450;

    // 0x142b834b3: mov rsi, r15
    rsi = v6560;

    // 0x142b834b9: imul r12, r11
    r12 = v7144;

    // 0x142b834c0: mov rbx, qword ptr [rbp - 8]
    rbx = v5305;

    // 0x142b834c4: imul r12, rbx
    r12 = v7166;

    // 0x142b834d5: mov r10, qword ptr [rbp - 0xb0]
    r10 = v5463;

    // 0x142b834f2: mov r9, qword ptr [rbp - 0x10]
    r9 = v6797;

    // 0x142b834f6: imul r14, r9
    r14 = v7217;

    // 0x142b83509: mov r12, rdi
    r12 = v7115;

    // 0x142b83516: mov rax, qword ptr [rbp - 0xd0]
    rax = v5424;

    // 0x142b8351d: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6983;

    // 0x142b83549: imul rcx, r11
    rcx = v7299;

    // 0x142b83560: mov r8, rbx
    r8 = v7174;

    // 0x142b83563: imul rcx, rbx
    rcx = v7322;

    // 0x142b83577: mov rdi, r9
    rdi = v7225;

    // 0x142b8357a: imul rbx, r9
    rbx = v7363;

    // 0x142b835ab: imul rdx, r11
    rdx = v7404;

    // 0x142b835b9: mov rax, qword ptr [rbp - 0x28]
    rax = v5450;

    // 0x142b835c9: imul r15, r8
    r15 = v7453;

    // 0x142b835cd: mov r9, r8
    r9 = v7347;

    // 0x142b83601: imul r8, rdi
    r8 = v7488;

    // 0x142b8360b: mov r11, qword ptr [rbp - 0x18]
    r11 = v7258;

    // 0x142b83613: add r10, rcx
    r10 = v7542;

    // 0x142b83647: imul r8, r9
    r8 = v7603;

    // 0x142b8368c: mov r9, qword ptr [rbp - 0xc0]
    r9 = v5541;

    // 0x142b83693: mov r10, r9
    r10 = v7678;

    // 0x142b83696: xor r10, rdx
    r10 = t157;

    // 0x142b83699: imul r10, rdx
    r10 = t158;

    // 0x142b8369d: mov rcx, r10
    rcx = v7689;

    // 0x142b836a0: shr rcx, 0x3c
    rcx = t159;

    // 0x142b836a4: mov r8, r10
    r8 = v7689;

    // 0x142b836a7: shr r8, 0x20
    r8 = t160;

    // 0x142b836ab: shr r8, cl
    r8 = t161;

    // 0x142b836ae: imul rsi, rdi
    rsi = v7642;

    // 0x142b836bc: xor r8, r10
    r8 = t162;

    // 0x142b836bf: imul r8, rdx
    r8 = t163;

    // 0x142b836cd: mov rsi, r9
    rsi = v7678;

    // 0x142b836d0: xor rsi, rdx
    rsi = t164;

    // 0x142b836d3: imul rsi, rdx
    rsi = t165;

    // 0x142b836d7: mov rcx, rsi
    rcx = v7763;

    // 0x142b836da: shr rcx, 0x3c
    rcx = t166;

    // 0x142b836de: mov r15, rsi
    r15 = v7763;

    // 0x142b836e1: shr r15, 0x20
    r15 = t167;

    // 0x142b836e5: shr r15, cl
    r15 = t168;

    // 0x142b836e8: xor r15, rsi
    r15 = t169;

    // 0x142b836eb: imul r15, rdx
    r15 = t170;

    // 0x142b836ef: xor r15, r8
    r15 = t171;

    // 0x142b836fc: mov r12, r9
    r12 = v7678;

    // 0x142b836ff: xor r12, rdx
    r12 = t172;

    // 0x142b83702: imul r12, rdx
    r12 = t173;

    // 0x142b83706: mov rcx, r12
    rcx = v7821;

    // 0x142b83709: shr rcx, 0x3c
    rcx = t174;

    // 0x142b8370d: mov r10, r12
    r10 = v7821;

    // 0x142b83710: shr r10, 0x20
    r10 = t175;

    // 0x142b83714: shr r10, cl
    r10 = t176;

    // 0x142b83721: add rsi, r15
    rsi = t177;

    // 0x142b83724: xor r10, r12
    r10 = t178;

    // 0x142b83727: imul r10, rdx
    r10 = t179;

    // 0x142b8372b: xor r10, r8
    r10 = t180;

    // 0x142b83738: mov r15, r9
    r15 = v7678;

    // 0x142b8373b: xor r15, rdx
    r15 = t181;

    // 0x142b8373e: imul r15, rdx
    r15 = t182;

    // 0x142b83742: mov rcx, r15
    rcx = v7889;

    // 0x142b83745: shr rcx, 0x3c
    rcx = t183;

    // 0x142b83749: mov r12, r15
    r12 = v7889;

    // 0x142b8374c: shr r12, 0x20
    r12 = t184;

    // 0x142b83750: shr r12, cl
    r12 = t185;

    // 0x142b8375d: xor rcx, r10
    rcx = t186;

    // 0x142b83760: xor r12, r15
    r12 = t187;

    // 0x142b83763: imul r12, rdx
    r12 = t188;

    // 0x142b83767: xor r12, r8
    r12 = t189;

    // 0x142b83774: xor rdx, r12
    rdx = t190;

    // 0x142b837a0: or rdx, rcx
    rdx = t191;

    // 0x142b837a3: sete r10b
    r10 = t192;

    // 0x142b837b1: mov r15, r9
    r15 = v7678;

    // 0x142b837b4: xor r15, rdx
    r15 = t193;

    // 0x142b837b7: imul r15, rdx
    r15 = t194;

    // 0x142b837bb: mov rcx, r15
    rcx = v8047;

    // 0x142b837be: shr rcx, 0x3c
    rcx = t195;

    // 0x142b837c2: mov r12, r15
    r12 = v8047;

    // 0x142b837c5: shr r12, 0x20
    r12 = t196;

    // 0x142b837c9: shr r12, cl
    r12 = t197;

    // 0x142b837cc: xor r12, r15
    r12 = t198;

    // 0x142b837cf: imul r12, rdx
    r12 = t199;

    // 0x142b837d3: xor r12, r8
    r12 = t200;

    // 0x142b837e5: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7065;

    // 0x142b837ed: sete al
    rax = t201;

    // 0x142b837fa: mov r9, qword ptr [rbp - 0x68]
    r9 = v5437;

    // 0x142b837fe: mov r15, r9
    r15 = v8119;

    // 0x142b83801: xor r15, rdi
    r15 = t202;

    // 0x142b83804: imul r15, rdi
    r15 = t203;

    // 0x142b83808: mov rcx, r15
    rcx = v8130;

    // 0x142b8380b: shr rcx, 0x3c
    rcx = t204;

    // 0x142b8380f: mov rdx, r15
    rdx = v8130;

    // 0x142b83812: shr rdx, 0x20
    rdx = t205;

    // 0x142b83816: shr rdx, cl
    rdx = t206;

    // 0x142b83819: mov cl, byte ptr [rbp - 0x48]
    rcx = t207;

    // 0x142b8381c: mov r11, qword ptr [rbp - 0x30]
    r11 = v7098;

    // 0x142b83824: and eax, r10d
    rax = t208;

    // 0x142b8382b: xor rdx, r15
    rdx = t209;

    // 0x142b8382e: imul rdx, rdi
    rdx = t210;

    // 0x142b8383c: mov r10, r9
    r10 = v8119;

    // 0x142b8383f: xor r10, rdi
    r10 = t211;

    // 0x142b83842: imul r10, rdi
    r10 = t212;

    // 0x142b83846: mov rcx, r10
    rcx = v8208;

    // 0x142b83849: shr rcx, 0x3c
    rcx = t213;

    // 0x142b8384d: mov r8, r10
    r8 = v8208;

    // 0x142b83850: shr r8, 0x20
    r8 = t214;

    // 0x142b83854: shr r8, cl
    r8 = t215;

    // 0x142b83857: xor r8, r10
    r8 = t216;

    // 0x142b8385a: imul r8, rdi
    r8 = t217;

    // 0x142b8385e: xor r8, rdx
    r8 = t218;

    // 0x142b8386b: mov r10, r9
    r10 = v8119;

    // 0x142b8386e: xor r10, rdi
    r10 = t219;

    // 0x142b83871: imul r10, rdi
    r10 = t220;

    // 0x142b83875: mov rcx, r10
    rcx = v8266;

    // 0x142b83878: shr rcx, 0x3c
    rcx = t221;

    // 0x142b8387c: mov r11, r10
    r11 = v8266;

    // 0x142b8387f: shr r11, 0x20
    r11 = t222;

    // 0x142b83883: shr r11, cl
    r11 = t223;

    // 0x142b83890: xor rcx, r8
    rcx = t224;

    // 0x142b83893: xor r11, r10
    r11 = t225;

    // 0x142b83896: imul r11, rdi
    r11 = t226;

    // 0x142b8389a: xor r11, rdx
    r11 = t227;

    // 0x142b838a7: xor r8, r11
    r8 = t228;

    // 0x142b838aa: or r8, rcx
    r8 = t229;

    // 0x142b838b7: mov r10, r9
    r10 = v8119;

    // 0x142b838ba: xor r10, rdi
    r10 = t230;

    // 0x142b838bd: imul r10, rdi
    r10 = t231;

    // 0x142b838c1: mov rcx, r10
    rcx = v8349;

    // 0x142b838c4: shr rcx, 0x3c
    rcx = t232;

    // 0x142b838c8: mov r11, r10
    r11 = v8349;

    // 0x142b838cb: shr r11, 0x20
    r11 = t233;

    // 0x142b838cf: shr r11, cl
    r11 = t234;

    // 0x142b838d2: xor r11, r10
    r11 = t235;

    // 0x142b838d5: imul r11, rdi
    r11 = t236;

    // 0x142b838d9: xor r11, rdx
    r11 = t237;

    // 0x142b838e6: xor rcx, r11
    rcx = t238;

    // 0x142b838e9: imul rsi, rax
    rsi = t239;

    // 0x142b838ed: mov r15, qword ptr [rbp - 0x50]
    r15 = v5218;

    // 0x142b838f4: mov r11, qword ptr [rbp - 8]
    r11 = v5305;

    // 0x142b83909: sub rdx, rsi
    rdx = t240;

    // 0x142b8390c: imul rdx, rdi
    rdx = v8435;

    // 0x142b83913: or rcx, r8
    rcx = t241;

    // 0x142b83916: mov rax, qword ptr [rbp - 0x38]
    rax = v7956;

    // 0x142b83922: mov rax, qword ptr [rbp - 0x80]
    rax = v7989;

    // 0x142b8392a: setne r9b
    r9 = t242;

    // 0x142b83938: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v5345;

    // 0x142b8393f: xor rdi, rax
    rdi = v8482;

    // 0x142b83946: mov rcx, rdi
    rcx = v8493;

    // 0x142b8394d: mov r8, rdi
    r8 = v8493;

    // 0x142b83957: and r9d, dword ptr [rbp - 0x98]
    r9 = t243;

    // 0x142b8395e: and r9d, r11d
    r9 = t244;

    // 0x142b83970: add rdx, rsi
    rdx = t245;

    // 0x142b83973: sub r8, rdx
    r8 = t246;

    // 0x142b83980: add r14, r8
    r14 = t247;

    // 0x142b83983: imul r14, r9
    r14 = t248;

    // 0x142b83987: add r14, rdx
    r14 = t249;

    // 0x142b83994: mov rdx, r10
    rdx = v8478;

    // 0x142b83997: xor rdx, rsi
    rdx = v8605;

    // 0x142b8399e: mov rcx, rdx
    rcx = v8616;

    // 0x142b839a5: mov rax, rdx
    rax = v8616;

    // 0x142b839bc: mov r8, r10
    r8 = v8478;

    // 0x142b839bf: xor r8, rdi
    r8 = v8652;

    // 0x142b839c6: mov rcx, r8
    rcx = v8663;

    // 0x142b839cd: mov rdx, r8
    rdx = v8663;

    // 0x142b839ef: mov rdi, r10
    rdi = v8478;

    // 0x142b839f2: xor rdi, rsi
    rdi = v8714;

    // 0x142b839f9: mov rcx, rdi
    rcx = v8725;

    // 0x142b83a00: mov r8, rdi
    r8 = v8725;

    // 0x142b83a31: mov r8, qword ptr [rbp - 0x10]
    r8 = v6797;

    // 0x142b83a42: sub rdi, r14
    rdi = t250;

    // 0x142b83a4c: imul rdi, rax
    rdi = v8803;

    // 0x142b83a50: mov r11, rdi
    r11 = v8824;

    // 0x142b83a6b: mov r8, r10
    r8 = v8478;

    // 0x142b83a6e: xor r8, rdi
    r8 = v8846;

    // 0x142b83a75: mov rcx, r8
    rcx = v8868;

    // 0x142b83a7c: mov r9, r8
    r9 = v8868;

    // 0x142b83aa3: mov rax, rdi
    rax = v8932;

    // 0x142b83ab0: mov r8, r10
    r8 = v8478;

    // 0x142b83ab3: xor r8, rdi
    r8 = v8936;

    // 0x142b83aba: mov rcx, r8
    rcx = v8947;

    // 0x142b83ac1: mov r9, r8
    r9 = v8947;

    // 0x142b83ae6: mov rsi, r9
    rsi = v9007;

    // 0x142b83ae9: sub rsi, r14
    rsi = t251;

    // 0x142b83aec: sub rsi, r11
    rsi = t252;

    // 0x142b83aef: mov r12, r11
    r12 = v8828;

    // 0x142b83afc: mov r11, qword ptr [rbp - 0x40]
    r11 = v5385;

    // 0x142b83b00: mov r9, r11
    r9 = v9047;

    // 0x142b83b03: xor r9, r8
    r9 = t253;

    // 0x142b83b06: imul r9, r8
    r9 = t254;

    // 0x142b83b0a: mov rcx, r9
    rcx = v9058;

    // 0x142b83b0d: shr rcx, 0x3c
    rcx = t255;

    // 0x142b83b11: mov rdi, r9
    rdi = v9058;

    // 0x142b83b14: shr rdi, 0x20
    rdi = t256;

    // 0x142b83b18: shr rdi, cl
    rdi = t257;

    // 0x142b83b25: add rdx, rsi
    rdx = t258;

    // 0x142b83b28: xor rdi, r9
    rdi = t259;

    // 0x142b83b2b: imul rdi, r8
    rdi = t260;

    // 0x142b83b39: mov r8, r11
    r8 = v9047;

    // 0x142b83b3c: xor r8, rsi
    r8 = t261;

    // 0x142b83b3f: imul r8, rsi
    r8 = t262;

    // 0x142b83b43: mov rcx, r8
    rcx = v9119;

    // 0x142b83b46: shr rcx, 0x3c
    rcx = t263;

    // 0x142b83b4a: mov rbx, r8
    rbx = v9119;

    // 0x142b83b4d: shr rbx, 0x20
    rbx = t264;

    // 0x142b83b51: shr rbx, cl
    rbx = t265;

    // 0x142b83b54: xor rbx, r8
    rbx = t266;

    // 0x142b83b57: imul rbx, rsi
    rbx = t267;

    // 0x142b83b5b: xor rdi, rbx
    rdi = t268;

    // 0x142b83b68: xor rsi, rdi
    rsi = t269;

    // 0x142b83b75: mov r9, r11
    r9 = v9047;

    // 0x142b83b78: xor r9, r8
    r9 = t270;

    // 0x142b83b7b: imul r9, r8
    r9 = t271;

    // 0x142b83b7f: mov rcx, r9
    rcx = v9186;

    // 0x142b83b82: shr rcx, 0x3c
    rcx = t272;

    // 0x142b83b86: mov rdi, r9
    rdi = v9186;

    // 0x142b83b89: shr rdi, 0x20
    rdi = t273;

    // 0x142b83b8d: shr rdi, cl
    rdi = t274;

    // 0x142b83b90: xor rdi, r9
    rdi = t275;

    // 0x142b83b93: imul rdi, r8
    rdi = t276;

    // 0x142b83b97: xor rdi, rbx
    rdi = t277;

    // 0x142b83ba4: mov r9, r11
    r9 = v9047;

    // 0x142b83ba7: xor r9, r8
    r9 = t278;

    // 0x142b83baa: imul r9, r8
    r9 = t279;

    // 0x142b83bae: mov rcx, r9
    rcx = v9244;

    // 0x142b83bb1: shr rcx, 0x3c
    rcx = t280;

    // 0x142b83bb5: mov r10, r9
    r10 = v9244;

    // 0x142b83bb8: shr r10, 0x20
    r10 = t281;

    // 0x142b83bbc: shr r10, cl
    r10 = t282;

    // 0x142b83bc9: xor rcx, rdi
    rcx = t283;

    // 0x142b83bcc: or rcx, rsi
    rcx = t284;

    // 0x142b83bcf: xor r10, r9
    r10 = t285;

    // 0x142b83bd2: imul r10, r8
    r10 = t286;

    // 0x142b83bd6: xor r10, rbx
    r10 = t287;

    // 0x142b83be3: xor r8, r10
    r8 = t288;

    // 0x142b83bea: mov rax, qword ptr [rbp - 0x18]
    rax = v7258;

    // 0x142b83bf4: mov r10, r12
    r10 = v9043;

    // 0x142b83bf7: lea rsi, [r12 + rdx]
    rsi = v9043;

    // 0x142b83bfb: add rsi, r14
    rsi = t289;

    // 0x142b83c08: sub rdi, rsi
    rdi = t290;

    // 0x142b83c1a: or r8, rcx
    r8 = t291;

    // 0x142b83c1d: sete r9b
    r9 = t292;

    // 0x142b83c21: mov r15, r9
    r15 = v9384;

    // 0x142b83c2e: mov r9, r11
    r9 = v9047;

    // 0x142b83c31: xor r9, r8
    r9 = t293;

    // 0x142b83c34: imul r9, r8
    r9 = t294;

    // 0x142b83c38: mov rcx, r9
    rcx = v9399;

    // 0x142b83c3b: shr rcx, 0x3c
    rcx = t295;

    // 0x142b83c3f: mov r13, r9
    r13 = v9399;

    // 0x142b83c42: shr r13, 0x20
    r13 = t296;

    // 0x142b83c46: shr r13, cl
    r13 = t297;

    // 0x142b83c53: mov r12, qword ptr [rbp - 0x90]
    r12 = v7556;

    // 0x142b83c5a: mov r11, qword ptr [rbp - 0x88]
    r11 = v7722;

    // 0x142b83c68: xor r13, r9
    r13 = t298;

    // 0x142b83c6b: imul r13, r8
    r13 = t299;

    // 0x142b83c6f: xor r13, rbx
    r13 = t300;

    // 0x142b83c79: mov rcx, r13
    rcx = v9463;

    // 0x142b83c7c: sub rcx, r14
    rcx = t301;

    // 0x142b83c7f: sub rcx, r10
    rcx = t302;

    // 0x142b83c82: sub rcx, rdx
    rcx = v9491;

    // 0x142b83c85: sub rcx, rdi
    rcx = v9499;

    // 0x142b83c92: add rax, rcx
    rax = t303;

    // 0x142b83c95: add rsi, qword ptr [rbp - 0xe8]
    rsi = t304;

    // 0x142b83c9c: add rsi, rdi
    rsi = v9525;

    // 0x142b83ca9: add rcx, rsi
    rcx = t305;

    // 0x142b83cb0: mov r8, r15
    r8 = v9445;

    // 0x142b83cba: add rcx, rax
    rcx = v9543;

    // 0x142b83ccb: mov rax, qword ptr [rbp - 0x40]
    rax = v5385;

    // 0x142b83ccf: imul rdx, rax
    rdx = t306;

    // 0x142b83cd3: mov esi, dword ptr [rbp - 0xa8]
    rsi = t307;

    // 0x142b83cd9: sub rax, rsi
    rax = t308;

    // 0x142b83cdc: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8168;

    // 0x142b83ce0: or rcx, qword ptr [rbp - 0x30]
    rcx = t309;

    // 0x142b83ce8: imul rcx, rax
    rcx = t310;

    // 0x142b83cec: add rsi, rcx
    rsi = t311;

    // 0x142b83cef: mov rdi, qword ptr [rbp - 0x60]
    rdi = v8463;

    // 0x142b83cf3: mov r13, rdi
    r13 = v9638;

    // 0x142b83cf6: sub r13, rsi
    r13 = t312;

    // 0x142b83cf9: imul r13, qword ptr [rbp - 0x48]
    r13 = t313;

    // 0x142b83cfe: add rcx, r13
    rcx = t314;

    // 0x142b83d01: sub rax, rcx
    rax = t315;

    // 0x142b83d04: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5218;

    // 0x142b83d11: sub rdi, rsi
    rdi = t312;

    // 0x142b83d14: sub rdi, r13
    rdi = t316;

    // 0x142b83d17: sub rdx, rsi
    rdx = t317;

    // 0x142b83d1a: sub rdx, r13
    rdx = t318;

    // 0x142b83d1d: add r13, rsi
    r13 = t319;

    // 0x142b83d20: mov r14, qword ptr [rbp - 0x20]
    r14 = v8811;

    // 0x142b83d24: imul rdi, r14
    rdi = v9702;

    // 0x142b83d28: sub rdx, rdi
    rdx = t320;

    // 0x142b83d2b: sub rax, rdi
    rax = t321;

    // 0x142b83d2e: add r13, rdi
    r13 = t322;

    // 0x142b83d31: mov r15, qword ptr [rbp - 0x10]
    r15 = v8978;

    // 0x142b83d39: sub rax, rdx
    rax = v9748;

    // 0x142b83d3c: add r13, rdx
    r13 = v9756;

    // 0x142b83d3f: mov rcx, qword ptr [rbp - 8]
    rcx = v9353;

    // 0x142b83d43: or rcx, r8
    rcx = v9555;

    // 0x142b83d4e: add r13, rax
    r13 = v9778;

    // 0x142b83d51: mov r12, qword ptr [rbp - 0xa0]
    r12 = v5528;

    // 0x142b83d58: mov eax, r12d
    rax = t323;

    // 0x142b83d5b: and eax, 0x13b71987
    rax = t324;

    // 0x142b83d60: add eax, eax
    rax = t325;

    // 0x142b83d67: lea ebx, [r12 + rdx]
    rbx = t326;

    // 0x142b83d70: and ebx, ecx
    rbx = t327;

    // 0x142b83d72: neg eax
    rax = t328;

    // 0x142b83d74: add eax, r12d
    rax = t329;

    // 0x142b83d77: add eax, 0x33b71987
    rax = t330;

    // 0x142b83d7c: and eax, ecx
    rax = t331;

    // 0x142b83d84: mov rdi, r12
    rdi = v9818;

    // 0x142b83d87: shr rdi, 0x1e
    rdi = t332;

    // 0x142b83d8b: mov rsi, r12
    rsi = v9818;

    // 0x142b83d8e: shr rsi, 0x1d
    rsi = t333;

    // 0x142b83d92: and esi, 0x3f13df67
    rsi = t334;

    // 0x142b83d9c: setb cl
    rcx = t335;

    // 0x142b83da3: seta dl
    rdx = t336;

    // 0x142b83da6: add edi, ecx
    rdi = t337;

    // 0x142b83dae: lea r8d, [rdi + r9]
    r8 = t338;

    // 0x142b83db2: mov ebx, r8d
    rbx = t338;

    // 0x142b83db5: and ebx, r11d
    rbx = t339;

    // 0x142b83db8: sub r8d, esi
    r8 = t340;

    // 0x142b83dbb: sub r8d, edx
    r8 = t341;

    // 0x142b83dbe: and r11d, r8d
    r11 = t342;

    // 0x142b83dc1: shl r8, 0x1e
    r8 = t343;

    // 0x142b83dc5: or rax, r8
    rax = t344;

    // 0x142b83dc8: mov r8, r12
    r8 = v9818;

    // 0x142b83dcb: shr r8, 0x3c
    r8 = t345;

    // 0x142b83dcf: shr r12, 0x3b
    r12 = t346;

    // 0x142b83dd3: and r12b, 4
    r12 = t347;

    // 0x142b83dda: setb r9b
    r9 = t348;

    // 0x142b83de4: sete dil
    rdi = t349;

    // 0x142b83de8: and cl, dil
    rcx = t350;

    // 0x142b83deb: or cl, r9b
    rcx = t351;

    // 0x142b83df1: seta bl
    rbx = t352;

    // 0x142b83df4: add esi, edx
    rsi = t353;

    // 0x142b83df6: neg esi
    rsi = t354;

    // 0x142b83dfe: sete sil
    rsi = t355;

    // 0x142b83e02: and dl, sil
    rdx = t356;

    // 0x142b83e05: or dl, bl
    rdx = t357;

    // 0x142b83e07: or dl, r12b
    rdx = t358;

    // 0x142b83e0a: add cl, r8b
    rcx = t359;

    // 0x142b83e0d: sub cl, dl
    rcx = t360;

    // 0x142b83e19: and rax, rdx
    rax = t361;

    // 0x142b83e1c: add cl, 0xa
    rcx = t362;

    // 0x142b83e1f: movzx ecx, cl
    rcx = t363;

    // 0x142b83e22: shl rcx, 0x3c
    rcx = t364;

    // 0x142b83e26: or rax, rcx
    rax = t365;

    // 0x142b83e29: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5398;

    // 0x142b83e2d: sub rdx, rax
    rdx = t366;

    // 0x142b83e30: mov rcx, rdx
    rcx = v10183;

    // 0x142b83e33: mov rsi, rdx
    rsi = v10183;

    // 0x142b83e36: mov r10, qword ptr [rbp - 0x28]
    r10 = v9608;

    // 0x142b83e3a: imul rcx, r10
    rcx = t367;

    // 0x142b83e3e: mov r9, qword ptr [rbp - 0x68]
    r9 = v5437;

    // 0x142b83e42: mov rdx, r9
    rdx = v10201;

    // 0x142b83e45: sub rdx, rax
    rdx = t368;

    // 0x142b83e48: add rax, rcx
    rax = t369;

    // 0x142b83e4b: sub rdx, rcx
    rdx = t370;

    // 0x142b83e4e: sub rsi, rcx
    rsi = t371;

    // 0x142b83e51: mov r11, qword ptr [rbp - 0x48]
    r11 = v8531;

    // 0x142b83e55: mov rcx, r11
    rcx = v10237;

    // 0x142b83e58: or rcx, r14
    rcx = t372;

    // 0x142b83e5f: imul rdx, rcx
    rdx = t373;

    // 0x142b83e63: add rax, rdx
    rax = t374;

    // 0x142b83e66: mov rcx, rsi
    rcx = v10229;

    // 0x142b83e69: sub rcx, rdx
    rcx = t375;

    // 0x142b83e6c: mov rdx, r15
    rdx = v9764;

    // 0x142b83e6f: mov rbx, qword ptr [rbp - 8]
    rbx = v9788;

    // 0x142b83e73: or rdx, rbx
    rdx = v10283;

    // 0x142b83e81: add rcx, rax
    rcx = v10263;

    // 0x142b83e92: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5218;

    // 0x142b83e99: mov rdx, r9
    rdx = v10201;

    // 0x142b83e9c: sub rdx, rax
    rdx = t376;

    // 0x142b83ea9: add rcx, rdx
    rcx = t377;

    // 0x142b83eb6: or rdx, qword ptr [rbp - 0x70]
    rdx = v5275;

    // 0x142b83eba: or rdx, r14
    rdx = v9734;

    // 0x142b83ebd: or rdx, rbx
    rdx = v10377;

    // 0x142b83ec0: or rdx, r11
    rdx = t378;

    // 0x142b83ec3: or rdx, r15
    rdx = v10391;

    // 0x142b83ec6: imul rdx, rcx
    rdx = t379;

    // 0x142b83ed7: add rcx, rdx
    rcx = t380;

    // 0x142b83eef: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5476;

    // 0x142b83ef6: sub rdx, rax
    rdx = t381;

    // 0x142b83efd: mov rbx, r10
    rbx = v10195;

    // 0x142b83f00: or rbx, r11
    rbx = t382;

    // 0x142b83f0d: lea rax, [rdx + r9]
    rax = t383;

    // 0x142b83f11: imul rbx, rax
    rbx = t384;

    // 0x142b83f15: mov r14, qword ptr [rbp - 0x60]
    r14 = v8463;

    // 0x142b83f1c: mov r12, qword ptr [rbp - 0xd0]
    r12 = v5424;

    // 0x142b83f23: or eax, r12d
    rax = t385;

    // 0x142b83f26: lea r8d, [r14 + r12]
    r8 = t386;

    // 0x142b83f2a: mov edi, r8d
    rdi = t386;

    // 0x142b83f35: mov ecx, r12d
    rcx = t387;

    // 0x142b83f38: and ecx, esi
    rcx = t388;

    // 0x142b83f3a: and edi, esi
    rdi = t389;

    // 0x142b83f3f: mov rax, r12
    rax = v10500;

    // 0x142b83f42: shr rax, 0x1f
    rax = t390;

    // 0x142b83f46: mov r11d, eax
    r11 = t391;

    // 0x142b83f49: and r11d, esi
    r11 = t392;

    // 0x142b83f4c: mov r15, r14
    r15 = v10496;

    // 0x142b83f53: lea r10d, [r15 + rax]
    r10 = t393;

    // 0x142b83f57: or eax, r15d
    rax = t394;

    // 0x142b83f66: seta cl
    rcx = t395;

    // 0x142b83f69: add r10d, edx
    r10 = t393;

    // 0x142b83f6c: mov edi, r10d
    rdi = t393;

    // 0x142b83f6f: and edi, esi
    rdi = t396;

    // 0x142b83f74: sub r10d, ecx
    r10 = t397;

    // 0x142b83f77: and esi, r10d
    rsi = t398;

    // 0x142b83f7a: shl r10, 0x1f
    r10 = t399;

    // 0x142b83f7e: or r8, r10
    r8 = v10668;

    // 0x142b83f81: shr r12, 0x3e
    r12 = t400;

    // 0x142b83f8c: or r10b, r12b
    r10 = t401;

    // 0x142b83f92: seta r11b
    r11 = t402;

    // 0x142b83fac: mov r11, qword ptr [rbp - 0xd8]
    r11 = v5025;

    // 0x142b83fb3: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9568;

    // 0x142b83fbe: mov rdi, qword ptr [rbp - 0x78]
    rdi = v10307;

    // 0x142b83fc6: mov rdi, qword ptr [rbp - 0x80]
    rdi = v10419;

    // 0x142b83fd1: seta sil
    rsi = t403;

    // 0x142b83fd5: add eax, ecx
    rax = t404;

    // 0x142b83fd7: neg eax
    rax = t405;

    // 0x142b83fde: sete al
    rax = t406;

    // 0x142b83fe1: add r14b, r12b
    r14 = t401;

    // 0x142b83fe4: add r14b, dl
    r14 = t401;

    // 0x142b83fe7: and cl, al
    rcx = t407;

    // 0x142b83fe9: or cl, sil
    rcx = t408;

    // 0x142b83fec: add cl, r10b
    rcx = t409;

    // 0x142b83fef: sub r14b, cl
    r14 = t410;

    // 0x142b83ffc: and rax, r8
    rax = t411;

    // 0x142b83fff: movzx ecx, r14b
    rcx = t412;

    // 0x142b84003: shl rcx, 0x3e
    rcx = t413;

    // 0x142b84007: sub r9, rbx
    r9 = t414;

    // 0x142b8400a: mov rdx, r9
    rdx = v10901;

    // 0x142b8400d: mov rsi, qword ptr [rbp - 0x68]
    rsi = v10440;

    // 0x142b84011: sub rdx, rsi
    rdx = t415;

    // 0x142b84014: add rax, rdx
    rax = t416;

    // 0x142b84017: add rax, rcx
    rax = t417;

    // 0x142b84024: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t418;

    // 0x142b8402c: add rcx, rdx
    rcx = t419;

    // 0x142b8402f: add r9, qword ptr [rbp - 0x70]
    r9 = t420;

    // 0x142b84033: add rbx, rsi
    rbx = t421;

    // 0x142b84036: mov r8, qword ptr [rbp - 0x20]
    r8 = v8811;

    // 0x142b8403a: imul rax, r8
    rax = v10929;

    // 0x142b8403e: sub rcx, rax
    rcx = t422;

    // 0x142b84041: sub r9, rax
    r9 = t423;

    // 0x142b84044: add rbx, rax
    rbx = t424;

    // 0x142b84047: mov r14, qword ptr [rbp - 0x10]
    r14 = v8978;

    // 0x142b8404f: sub r9, rcx
    r9 = v10981;

    // 0x142b84052: add rbx, rcx
    rbx = v10989;

    // 0x142b8405f: add rax, rbx
    rax = t425;

    // 0x142b84062: mov r10, qword ptr [rbp - 8]
    r10 = v9788;

    // 0x142b8406a: add rax, r9
    rax = v11021;

    // 0x142b8406d: mov r9, r11
    r9 = v10754;

    // 0x142b84081: mov r11, qword ptr [rbp - 0xb8]
    r11 = v5345;

    // 0x142b84088: mov rcx, r11
    rcx = v11058;

    // 0x142b8408f: mov rdx, r11
    rdx = v11058;

    // 0x142b840a6: mov rdi, r11
    rdi = v11058;

    // 0x142b840b7: or rdi, rsi
    rdi = v11079;

    // 0x142b840c8: add rdx, rcx
    rdx = v11127;

    // 0x142b840cb: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8415;

    // 0x142b840cf: imul rdx, rbx
    rdx = v11131;

    // 0x142b840d3: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5364;

    // 0x142b840da: add rsi, rdx
    rsi = v11141;

    // 0x142b840f8: mov rdx, qword ptr [rbp - 0x40]
    rdx = v10241;

    // 0x142b840fc: imul rdx, rax
    rdx = t426;

    // 0x142b84100: add rsi, rdx
    rsi = t427;

    // 0x142b84103: sub rcx, rdx
    rcx = t428;

    // 0x142b84106: sub rax, rdx
    rax = t429;

    // 0x142b84109: mov rdi, r14
    rdi = v10997;

    // 0x142b84110: mov rdx, rsi
    rdx = v11194;

    // 0x142b84113: add rdx, rcx
    rdx = v11224;

    // 0x142b84116: sub rax, rcx
    rax = v11210;

    // 0x142b8411d: add rax, rdx
    rax = v11226;

    // 0x142b84127: mov rdx, r10
    rdx = v11029;

    // 0x142b8412a: or rdx, r8
    rdx = v10967;

    // 0x142b8412d: mov rax, rbx
    rax = v11139;

    // 0x142b84130: mov r14, rbx
    r14 = v11139;

    // 0x142b84133: mov rbx, qword ptr [rbp - 0x48]
    rbx = v8531;

    // 0x142b84137: or rax, rbx
    rax = t430;

    // 0x142b8413a: or rax, rdx
    rax = t431;

    // 0x142b8413d: or rax, rdi
    rax = v11287;

    // 0x142b8414a: imul rcx, rax
    rcx = t432;

    // 0x142b84158: add rsi, rcx
    rsi = t433;

    // 0x142b8416a: mov r13, qword ptr [rbp - 0xc8]
    r13 = v5411;

    // 0x142b84178: mov r15, qword ptr [rbp - 0x100]
    r15 = v6878;

    // 0x142b84182: mov r12, qword ptr [rbp - 0xf8]
    r12 = v6907;

    // 0x142b841ae: mov r9, r11
    r9 = v11058;

    // 0x142b841b1: xor r9, rdi
    r9 = v11385;

    // 0x142b841b8: mov rcx, r9
    rcx = v11396;

    // 0x142b841bf: mov r8, r9
    r8 = v11396;

    // 0x142b841d6: xor r11, r9
    r11 = v11432;

    // 0x142b841dd: mov rcx, r11
    rcx = v11441;

    // 0x142b841e4: mov r10, r11
    r10 = v11441;

    // 0x142b84216: mov rcx, r13
    rcx = v11332;

    // 0x142b84229: mov r8, qword ptr [rbp - 0x110]
    r8 = v5502;

    // 0x142b84230: sub rsi, r8
    rsi = t434;

    // 0x142b84233: imul rsi, r14
    rsi = v11532;

    // 0x142b84245: sub rcx, r8
    rcx = t435;

    // 0x142b84248: sub rcx, rsi
    rcx = t436;

    // 0x142b8424b: add rcx, rdi
    rcx = t437;

    // 0x142b8424e: mov r9, rbx
    r9 = v11278;

    // 0x142b84251: imul rcx, rbx
    rcx = t438;

    // 0x142b84255: add rcx, rsi
    rcx = t439;

    // 0x142b84258: add r8, rcx
    r8 = t440;

    // 0x142b8425b: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8978;

    // 0x142b8425f: or rdx, rbx
    rdx = v11267;

    // 0x142b84262: neg rcx
    rcx = t441;

    // 0x142b84265: imul rcx, rdx
    rcx = v11629;

    // 0x142b84269: add rcx, r8
    rcx = t442;

    // 0x142b8426c: mov r12, qword ptr [rbp - 0xd8]
    r12 = v5025;

    // 0x142b84285: imul rcx, rax
    rcx = t443;

    // 0x142b84293: add rax, rcx
    rax = t444;

    // 0x142b842a6: mov rax, qword ptr [rbp - 0xf0]
    rax = v5062;

    // 0x142b842ad: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5541;

    // 0x142b842b4: sub rcx, rax
    rcx = t445;

    // 0x142b842b7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9608;

    // 0x142b842bb: imul rdx, rcx
    rdx = t446;

    // 0x142b842bf: mov rsi, qword ptr [rbp - 0x38]
    rsi = v8478;

    // 0x142b842c3: sub rsi, rax
    rsi = t447;

    // 0x142b842c6: sub rsi, rdx
    rsi = t448;

    // 0x142b842c9: imul rsi, qword ptr [rbp - 0x40]
    rsi = t449;

    // 0x142b842ce: add rax, rdx
    rax = t450;

    // 0x142b842d1: sub rcx, rdx
    rcx = t451;

    // 0x142b842d4: add rax, rsi
    rax = t452;

    // 0x142b842d7: sub rcx, rsi
    rcx = t453;

    // 0x142b842e2: add rcx, rax
    rcx = v11749;

    // 0x142b84310: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5372;

    // 0x142b84317: add rax, rsi
    rax = v11811;

    // 0x142b84337: mov r10, qword ptr [rbp - 8]
    r10 = v9788;

    // 0x142b8433f: add rcx, rdx
    rcx = v11841;

    // 0x142b84354: add rax, qword ptr [rbp - 0x90]
    rax = t454;

    // 0x142b84363: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5463;

    // 0x142b8436a: mov rdx, rsi
    rdx = v11811;

    // 0x142b8437d: add rcx, rax
    rcx = v11902;

    // 0x142b84392: imul rax, r14
    rax = v11929;

    // 0x142b843a7: imul rdi, r14
    rdi = v11937;

    // 0x142b843b8: imul rcx, r9
    rcx = t455;

    // 0x142b843bc: sub rdi, rcx
    rdi = t456;

    // 0x142b843c9: add rdx, rdi
    rdx = t457;

    // 0x142b843cc: imul rdx, qword ptr [rbp - 0x20]
    rdx = v11973;

    // 0x142b843d1: sub rdi, rdx
    rdi = t458;

    // 0x142b843de: add rsi, rdi
    rsi = t459;

    // 0x142b843e5: sub rdi, rsi
    rdi = v11985;

    // 0x142b843e8: mov r9, rdi
    r9 = v12007;

    // 0x142b843f5: add rdi, r9
    rdi = t460;

    // 0x142b843ff: add rax, rcx
    rax = t461;

    // 0x142b84402: add rax, rdx
    rax = t462;

    // 0x142b84405: add rax, rsi
    rax = v12047;

    // 0x142b84408: add rax, rdi
    rax = v12055;

    // 0x142b84415: add rcx, rax
    rcx = t463;

    // 0x142b84418: add rcx, qword ptr [rbp - 0x18]
    rcx = t464;

    // 0x142b84423: pop rbp
    rbp = v5035;

    // 0x1403a96ae: mov rsp, r12
    rsp = v11649;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9810;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10780;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v4715;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10793;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11035;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11246;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v4789;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v11317;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11641;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v11678;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v4659;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11769;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12121;

    // 0x14014ff7b: mov rax, rcx
    rax = v12115;

    // 0x14014ff88: mov r10, rsi
    r10 = v12249;

    // 0x14014ff8b: imul r10, r8
    r10 = t465;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12257;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t466;

    // 0x14014ff96: mov rcx, r10
    rcx = v12257;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t467;

    // 0x14014ff9d: shr rbx, cl
    rbx = t468;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12171;

    // 0x14014ffa3: xor rbx, r10
    rbx = t469;

    // 0x14014ffa6: imul rbx, r8
    rbx = t470;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t471;

    // 0x14014ffad: shl rax, 0x30
    rax = t472;

    // 0x14014ffb1: or rax, r9
    rax = t473;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t474;

    // 0x14014ffc9: neg rcx
    rcx = t475;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t476;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t477;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t478;

    // 0x14014fff8: imul rdx, rbx
    rdx = t479;

    // 0x140150003: sub r9, rdx
    r9 = t480;

    // 0x140150006: mov rdx, rax
    rdx = v12313;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t481;
    *(uint8_t*)0x7fff001fee4e = t482;
    *(uint8_t*)0x7fff001fee4d = t483;
    *(uint8_t*)0x7fff001fee4c = t484;
    *(uint8_t*)0x7fff001fee4b = t485;
    *(uint8_t*)0x7fff001fee4a = t486;
    *(uint8_t*)0x7fff001fee49 = t487;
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
    *(uint8_t*)0x7fff001fee77 = t488;
    *(uint8_t*)0x7fff001fee76 = t489;
    *(uint8_t*)0x7fff001fee75 = t490;
    *(uint8_t*)0x7fff001fee74 = t491;
    *(uint8_t*)0x7fff001fee73 = t492;
    *(uint8_t*)0x7fff001fee72 = t493;
    *(uint8_t*)0x7fff001fee71 = t494;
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
    *(uint8_t*)0x7fff001fee97 = t495;
    *(uint8_t*)0x7fff001fee96 = t496;
    *(uint8_t*)0x7fff001fee95 = t497;
    *(uint8_t*)0x7fff001fee94 = t498;
    *(uint8_t*)0x7fff001fee93 = t499;
    *(uint8_t*)0x7fff001fee92 = t500;
    *(uint8_t*)0x7fff001fee91 = t501;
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
    *(uint8_t*)0x7fff001feecf = t502;
    *(uint8_t*)0x7fff001feece = t503;
    *(uint8_t*)0x7fff001feecd = t504;
    *(uint8_t*)0x7fff001feecc = t505;
    *(uint8_t*)0x7fff001feecb = t506;
    *(uint8_t*)0x7fff001feeca = t507;
    *(uint8_t*)0x7fff001feec9 = t508;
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
    *(uint8_t*)0x7fff001fee27 = t509;
    *(uint8_t*)0x7fff001fee26 = t510;
    *(uint8_t*)0x7fff001fee25 = t511;
    *(uint8_t*)0x7fff001fee24 = t512;
    *(uint8_t*)0x7fff001fee23 = t513;
    *(uint8_t*)0x7fff001fee22 = t514;
    *(uint8_t*)0x7fff001fee21 = t515;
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
    *(uint8_t*)0x7fff001fef2f = t516;
    *(uint8_t*)0x7fff001fef2e = t517;
    *(uint8_t*)0x7fff001fef2d = t518;
    *(uint8_t*)0x7fff001fef2c = t519;
    *(uint8_t*)0x7fff001fef2b = t520;
    *(uint8_t*)0x7fff001fef2a = t521;
    *(uint8_t*)0x7fff001fef29 = t522;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t523;
    *(uint8_t*)0x7fff001fef3e = t524;
    *(uint8_t*)0x7fff001fef3d = t525;
    *(uint8_t*)0x7fff001fef3c = t526;
    *(uint8_t*)0x7fff001fef3b = t527;
    *(uint8_t*)0x7fff001fef3a = t528;
    *(uint8_t*)0x7fff001fef39 = t529;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t530;
    *(uint8_t*)0x7fff001fef46 = t531;
    *(uint8_t*)0x7fff001fef45 = t532;
    *(uint8_t*)0x7fff001fef44 = t533;
    *(uint8_t*)0x7fff001fef43 = t534;
    *(uint8_t*)0x7fff001fef42 = t535;
    *(uint8_t*)0x7fff001fef41 = t536;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t537;
    *(uint8_t*)0x7fff001fef66 = t538;
    *(uint8_t*)0x7fff001fef65 = t539;
    *(uint8_t*)0x7fff001fef64 = t540;
    *(uint8_t*)0x7fff001fef63 = t541;
    *(uint8_t*)0x7fff001fef62 = t542;
    *(uint8_t*)0x7fff001fef61 = t543;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t544;
    *(uint8_t*)0x7fff001fef96 = t545;
    *(uint8_t*)0x7fff001fef95 = t546;
    *(uint8_t*)0x7fff001fef94 = t547;
    *(uint8_t*)0x7fff001fef93 = t548;
    *(uint8_t*)0x7fff001fef92 = t549;
    *(uint8_t*)0x7fff001fef91 = t550;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t551;
    *(uint8_t*)0x7fff001fef9e = t552;
    *(uint8_t*)0x7fff001fef9d = t553;
    *(uint8_t*)0x7fff001fef9c = t554;
    *(uint8_t*)0x7fff001fef9b = t555;
    *(uint8_t*)0x7fff001fef9a = t556;
    *(uint8_t*)0x7fff001fef99 = t557;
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
    *(uint8_t*)0x7fff001fefb7 = t558;
    *(uint8_t*)0x7fff001fefb6 = t559;
    *(uint8_t*)0x7fff001fefb5 = t560;
    *(uint8_t*)0x7fff001fefb4 = t561;
    *(uint8_t*)0x7fff001fefb3 = t562;
    *(uint8_t*)0x7fff001fefb2 = t563;
    *(uint8_t*)0x7fff001fefb1 = t564;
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

    // 0x1403e3273: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142645065: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142645076: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14159ee5a: push rbp
    *(uint8_t*)0x7fff001fee37 = t537;
    *(uint8_t*)0x7fff001fee36 = t538;
    *(uint8_t*)0x7fff001fee35 = t539;
    *(uint8_t*)0x7fff001fee34 = t540;
    *(uint8_t*)0x7fff001fee33 = t541;
    *(uint8_t*)0x7fff001fee32 = t542;
    *(uint8_t*)0x7fff001fee31 = t543;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14159ee6c: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x14159ee75: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t565;
    *(uint8_t*)0x7fff001fedce = t566;
    *(uint8_t*)0x7fff001fedcd = t567;
    *(uint8_t*)0x7fff001fedcc = t568;
    *(uint8_t*)0x7fff001fedcb = t569;
    *(uint8_t*)0x7fff001fedca = t570;
    *(uint8_t*)0x7fff001fedc9 = t571;
    *(uint64_t*)0x7fff001fedc8 = v2807;

    // 0x14159ee83: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t572;
    *(uint8_t*)0x7fff001fedbe = t573;
    *(uint8_t*)0x7fff001fedbd = t574;
    *(uint8_t*)0x7fff001fedbc = t575;
    *(uint8_t*)0x7fff001fedbb = t576;
    *(uint8_t*)0x7fff001fedba = t577;
    *(uint8_t*)0x7fff001fedb9 = t578;
    *(uint64_t*)0x7fff001fedb8 = v2822;

    // 0x14159ee8f: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2835;

    // 0x14159eea5: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc35efd39b1d7bd0b;

    // 0x14159eeb9: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc35efd39b1d7bd0c;

    // 0x14159eef9: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2926;

    // 0x14159ef04: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v2939;

    // 0x14159ef0f: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t579;
    *(uint8_t*)0x7fff001fedc6 = t580;
    *(uint8_t*)0x7fff001fedc5 = t581;
    *(uint8_t*)0x7fff001fedc4 = t582;
    *(uint8_t*)0x7fff001fedc3 = t583;
    *(uint8_t*)0x7fff001fedc2 = t584;
    *(uint8_t*)0x7fff001fedc1 = t585;
    *(uint64_t*)0x7fff001fedc0 = v2952;

    // 0x14159ef21: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t586;
    *(uint8_t*)0x7fff001fee26 = t587;
    *(uint8_t*)0x7fff001fee25 = t588;
    *(uint8_t*)0x7fff001fee24 = t589;
    *(uint8_t*)0x7fff001fee23 = t590;
    *(uint8_t*)0x7fff001fee22 = t591;
    *(uint8_t*)0x7fff001fee21 = t592;
    *(uint64_t*)0x7fff001fee20 = v2967;

    // 0x14159ef2c: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t593;
    *(uint8_t*)0x7fff001fedd6 = t594;
    *(uint8_t*)0x7fff001fedd5 = t595;
    *(uint8_t*)0x7fff001fedd4 = t596;
    *(uint8_t*)0x7fff001fedd3 = t597;
    *(uint8_t*)0x7fff001fedd2 = t598;
    *(uint8_t*)0x7fff001fedd1 = t599;
    *(uint64_t*)0x7fff001fedd0 = v2980;

    // 0x14159ef3e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t600;
    *(uint8_t*)0x7fff001fee16 = t601;
    *(uint8_t*)0x7fff001fee15 = t602;
    *(uint8_t*)0x7fff001fee14 = t603;
    *(uint8_t*)0x7fff001fee13 = t604;
    *(uint8_t*)0x7fff001fee12 = t605;
    *(uint8_t*)0x7fff001fee11 = t606;
    *(uint64_t*)0x7fff001fee10 = v2995;

    // 0x14159ef42: mov qword ptr [rbx + rcx], r14
    *(uint8_t*)0x7fff001fedaf = t607;
    *(uint8_t*)0x7fff001fedae = t608;
    *(uint8_t*)0x7fff001fedad = t609;
    *(uint8_t*)0x7fff001fedac = t610;
    *(uint8_t*)0x7fff001fedab = t611;
    *(uint8_t*)0x7fff001fedaa = t612;
    *(uint8_t*)0x7fff001feda9 = t613;
    *(uint64_t*)0x7fff001feda8 = v2965;

    // 0x14159ef67: mov qword ptr [r14 + rcx], r8
    *(uint8_t*)0x7fff001fedaf = t572;
    *(uint8_t*)0x7fff001fedae = t573;
    *(uint8_t*)0x7fff001fedad = t574;
    *(uint8_t*)0x7fff001fedac = t575;
    *(uint8_t*)0x7fff001fedab = t576;
    *(uint8_t*)0x7fff001fedaa = t577;
    *(uint8_t*)0x7fff001feda9 = t578;
    *(uint64_t*)0x7fff001feda8 = v2822;

    // 0x14159ef8c: mov qword ptr [r14 + rcx], r9
    *(uint8_t*)0x7fff001fedaf = t579;
    *(uint8_t*)0x7fff001fedae = t580;
    *(uint8_t*)0x7fff001fedad = t581;
    *(uint8_t*)0x7fff001fedac = t582;
    *(uint8_t*)0x7fff001fedab = t583;
    *(uint8_t*)0x7fff001fedaa = t584;
    *(uint8_t*)0x7fff001feda9 = t585;
    *(uint64_t*)0x7fff001feda8 = v2952;

    // 0x14159efb1: mov qword ptr [r14 + rcx], r10
    *(uint64_t*)0x7fff001feda8 = v2820;

    // 0x14159efd6: mov qword ptr [r14 + rcx], r11
    *(uint8_t*)0x7fff001fedaf = t614;
    *(uint8_t*)0x7fff001fedae = t615;
    *(uint8_t*)0x7fff001fedad = t616;
    *(uint8_t*)0x7fff001fedac = t617;
    *(uint8_t*)0x7fff001fedab = t618;
    *(uint8_t*)0x7fff001fedaa = t619;
    *(uint8_t*)0x7fff001feda9 = t620;
    *(uint64_t*)0x7fff001feda8 = v2920;

    // 0x14159effb: mov qword ptr [rbx + rcx], rdx
    *(uint8_t*)0x7fff001fedaf = t621;
    *(uint8_t*)0x7fff001fedae = t622;
    *(uint8_t*)0x7fff001fedad = t623;
    *(uint8_t*)0x7fff001fedac = t624;
    *(uint8_t*)0x7fff001fedab = t625;
    *(uint8_t*)0x7fff001fedaa = t626;
    *(uint8_t*)0x7fff001feda9 = t627;
    *(uint64_t*)0x7fff001feda8 = v2993;

    // 0x14159f024: mov qword ptr [r11 + rcx], rax
    *(uint8_t*)0x7fff001fedaf = t628;
    *(uint8_t*)0x7fff001fedae = t629;
    *(uint8_t*)0x7fff001fedad = t630;
    *(uint8_t*)0x7fff001fedac = t631;
    *(uint8_t*)0x7fff001fedab = t632;
    *(uint8_t*)0x7fff001fedaa = t633;
    *(uint8_t*)0x7fff001feda9 = t634;
    *(uint64_t*)0x7fff001feda8 = v3260;

    // 0x14159f049: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fedaf = t593;
    *(uint8_t*)0x7fff001fedae = t594;
    *(uint8_t*)0x7fff001fedad = t595;
    *(uint8_t*)0x7fff001fedac = t596;
    *(uint8_t*)0x7fff001fedab = t597;
    *(uint8_t*)0x7fff001fedaa = t598;
    *(uint8_t*)0x7fff001feda9 = t599;
    *(uint64_t*)0x7fff001feda8 = v2980;

    // 0x14159f08c: mov qword ptr [rax + r8], rdx
    *(uint64_t*)0x7fff001feda8 = v3328;

    // 0x14159f0b7: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3403;

    // 0x14159f0bf: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3422;

    // 0x14159f125: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x68;
    *(uint8_t*)0x7fff001fedde = 0x23;
    *(uint8_t*)0x7fff001feddd = 0xc4;
    *(uint8_t*)0x7fff001feddc = 0x16;
    *(uint64_t*)0x7fff001fedd8 = v3529;

    // 0x14159f1ec: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3763;

    // 0x14159f1fd: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3780;

    // 0x14159f205: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3799;

    // 0x14159f247: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc1e3cdd5f248c82e;

    // 0x14159f257: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3900;

    // 0x14159f31e: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4130;

    // 0x14159f36e: cmp r10, rcx
    *(bytes<0>*)<sym> = t635;

    // 0x14159f37c: mov qword ptr [rcx + r14], rdi
    *(uint64_t*)0x7fff001feda8 = v3780;

    // 0x14159f41d: and ecx, 0x8b349
    *(bytes<0>*)<sym> = t636;

    // 0x14159f423: sub eax, ecx
    *(bytes<0>*)<sym> = t637;

    // 0x14159f438: cmp r11, r9
    *(bytes<0>*)<sym> = t638;

    // 0x14159f43b: adc eax, 0
    *(bytes<0>*)<sym> = t639;

    // 0x14159f447: cmp rdx, r10
    *(bytes<0>*)<sym> = t640;

    // 0x14159f44e: cmp r11, rcx
    *(bytes<0>*)<sym> = t641;

    // 0x14159f451: sbb eax, 0
    *(bytes<0>*)<sym> = t642;

    // 0x14159f45c: mov qword ptr [r11 + r14], r10
    *(uint64_t*)0x7fff001feda8 = v4533;

    // 0x14159f460: lea r11d, [rax + 0x4459a4]
    *(bytes<0>*)<sym> = t643;

    // 0x14159f467: add eax, r9d
    *(bytes<0>*)<sym> = t644;

    // 0x14159f46d: or ebx, 1
    *(bytes<0>*)<sym> = t645;

    // 0x14159f470: cmp rdx, rcx
    *(bytes<0>*)<sym> = t646;

    // 0x14159f473: sbb eax, ebx
    *(bytes<0>*)<sym> = t647;

    // 0x14159f47d: add eax, 0x4459a5
    *(bytes<0>*)<sym> = t648;

    // 0x14159f4af: mov qword ptr [r13], r15
    *(uint64_t*)0x7fff001fee40 = v4374;

    // 0x14159f4b3: mov qword ptr [r13 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t649;
    *(uint8_t*)0x7fff001fee4e = t650;
    *(uint8_t*)0x7fff001fee4d = t651;
    *(uint8_t*)0x7fff001fee4c = t652;
    *(uint8_t*)0x7fff001fee4b = t653;
    *(uint8_t*)0x7fff001fee4a = t654;
    *(uint8_t*)0x7fff001fee49 = t655;
    *(uint64_t*)0x7fff001fee48 = v4673;

    // 0x14159f4d0: mov qword ptr [r13 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t656;
    *(uint8_t*)0x7fff001fee96 = t657;
    *(uint8_t*)0x7fff001fee95 = t658;
    *(uint8_t*)0x7fff001fee94 = t659;
    *(uint8_t*)0x7fff001fee93 = t660;
    *(uint8_t*)0x7fff001fee92 = t661;
    *(uint8_t*)0x7fff001fee91 = t662;
    *(uint64_t*)0x7fff001fee90 = v4715;

    // 0x14159f4f1: mov qword ptr [r13 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v4758;

    // 0x14159f511: mov qword ptr [r13 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t663;
    *(uint8_t*)0x7fff001fef3e = t664;
    *(uint8_t*)0x7fff001fef3d = t665;
    *(uint8_t*)0x7fff001fef3c = t666;
    *(uint8_t*)0x7fff001fef3b = t667;
    *(uint8_t*)0x7fff001fef3a = t668;
    *(uint8_t*)0x7fff001fef39 = t669;
    *(uint64_t*)0x7fff001fef38 = v4789;

    // 0x14159f518: mov qword ptr [r13 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t670;
    *(uint8_t*)0x7fff001fef96 = t671;
    *(uint8_t*)0x7fff001fef95 = t672;
    *(uint8_t*)0x7fff001fef94 = t673;
    *(uint8_t*)0x7fff001fef93 = t674;
    *(uint8_t*)0x7fff001fef92 = t675;
    *(uint8_t*)0x7fff001fef91 = t676;
    *(uint64_t*)0x7fff001fef90 = v4659;

    // 0x14159f542: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t677;
    *(uint8_t*)0x7fff001fefb6 = t678;
    *(uint8_t*)0x7fff001fefb5 = t679;
    *(uint8_t*)0x7fff001fefb4 = t680;
    *(uint8_t*)0x7fff001fefb3 = t681;
    *(uint8_t*)0x7fff001fefb2 = t682;
    *(uint8_t*)0x7fff001fefb1 = t683;
    *(uint64_t*)0x7fff001fefb0 = v4871;

    // 0x14159f56b: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v4914;

    // 0x142b82ed1: push rbp
    *(uint8_t*)0x7fff001fee37 = t684;
    *(uint8_t*)0x7fff001fee36 = t685;
    *(uint8_t*)0x7fff001fee35 = t686;
    *(uint8_t*)0x7fff001fee34 = t687;
    *(uint8_t*)0x7fff001fee33 = t688;
    *(uint8_t*)0x7fff001fee32 = t689;
    *(uint8_t*)0x7fff001fee31 = t690;
    *(uint64_t*)0x7fff001fee30 = v5035;

    // 0x142b82ee9: mov ecx, eax
    *(bytes<0>*)<sym> = t691;

    // 0x142b82eeb: and ecx, esi
    *(bytes<0>*)<sym> = t692;

    // 0x142b82eed: mov dword ptr [rbp - 0x20], ecx
    *(uint8_t*)0x7fff001fee13 = t693;
    *(uint8_t*)0x7fff001fee12 = t694;
    *(uint8_t*)0x7fff001fee11 = t695;
    *(uint32_t*)0x7fff001fee10 = v5069;

    // 0x142b82ef0: lea r9d, [rax + 0x1c]
    *(bytes<0>*)<sym> = t696;

    // 0x142b82ef4: and r9d, esi
    *(bytes<0>*)<sym> = t697;

    // 0x142b82efd: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t698;
    *(uint8_t*)0x7fff001fed46 = t699;
    *(uint8_t*)0x7fff001fed45 = t700;
    *(uint8_t*)0x7fff001fed44 = t701;
    *(uint8_t*)0x7fff001fed43 = t702;
    *(uint8_t*)0x7fff001fed42 = t703;
    *(uint8_t*)0x7fff001fed41 = t704;
    *(uint64_t*)0x7fff001fed40 = v5062;

    // 0x142b82f08: mov eax, r11d
    *(bytes<0>*)<sym> = t705;

    // 0x142b82f0b: and eax, esi
    *(bytes<0>*)<sym> = t706;

    // 0x142b82f0f: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = t707;
    *(uint8_t*)0x7fff001fee1a = t708;
    *(uint8_t*)0x7fff001fee19 = t709;
    *(uint32_t*)0x7fff001fee18 = v5120;

    // 0x142b82f12: cmp r9d, ecx
    *(bytes<0>*)<sym> = t710;

    // 0x142b82f15: mov eax, r11d
    *(bytes<0>*)<sym> = t705;

    // 0x142b82f18: adc eax, 0
    *(bytes<0>*)<sym> = t711;

    // 0x142b82f1d: and ecx, esi
    *(bytes<0>*)<sym> = t712;

    // 0x142b82f2a: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t713;
    *(uint8_t*)0x7fff001fee26 = t714;
    *(uint8_t*)0x7fff001fee25 = t715;
    *(uint8_t*)0x7fff001fee24 = t716;
    *(uint8_t*)0x7fff001fee23 = t717;
    *(uint8_t*)0x7fff001fee22 = t718;
    *(uint8_t*)0x7fff001fee21 = t719;
    *(uint64_t*)0x7fff001fee20 = v5181;

    // 0x142b82f2e: cmp ecx, edi
    *(bytes<0>*)<sym> = t720;

    // 0x142b82f30: mov eax, edx
    *(bytes<0>*)<sym> = t721;

    // 0x142b82f3c: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x8b;
    *(uint8_t*)0x7fff001fede6 = 0x63;
    *(uint8_t*)0x7fff001fede5 = 0xc4;
    *(uint8_t*)0x7fff001fede4 = 0xe6;
    *(uint8_t*)0x7fff001fede3 = 0x5b;
    *(uint8_t*)0x7fff001fede2 = 0xe4;
    *(uint8_t*)0x7fff001fede1 = 0x5;
    *(uint64_t*)0x7fff001fede0 = v5218;

    // 0x142b82f40: movzx eax, al
    *(bytes<0>*)<sym> = t722;
    *(bytes<0>*)<sym> = t723;

    // 0x142b82f63: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x1c3a4f0461a3232f;

    // 0x142b82f69: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v5275;

    // 0x142b82f79: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x1c3a4f0461a32330;

    // 0x142b82f7f: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5305;

    // 0x142b82f91: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t724;
    *(uint8_t*)0x7fff001fee06 = t725;
    *(uint8_t*)0x7fff001fee05 = t726;
    *(uint8_t*)0x7fff001fee04 = t727;
    *(uint8_t*)0x7fff001fee03 = t728;
    *(uint8_t*)0x7fff001fee02 = t729;
    *(uint8_t*)0x7fff001fee01 = t730;
    *(uint64_t*)0x7fff001fee00 = v5328;

    // 0x142b82f9d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5345;

    // 0x142b82fc4: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xb4;
    *(uint8_t*)0x7fff001fed4e = 0x2d;
    *(uint8_t*)0x7fff001fed4d = 0xda;
    *(uint8_t*)0x7fff001fed4c = 0x8b;
    *(uint8_t*)0x7fff001fed4b = 0x94;
    *(uint8_t*)0x7fff001fed4a = 0x91;
    *(uint8_t*)0x7fff001fed49 = 0x20;
    *(uint64_t*)0x7fff001fed48 = v5372;

    // 0x142b82fd0: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t731;
    *(uint8_t*)0x7fff001fedf6 = t732;
    *(uint8_t*)0x7fff001fedf5 = t733;
    *(uint8_t*)0x7fff001fedf4 = t734;
    *(uint8_t*)0x7fff001fedf3 = t735;
    *(uint8_t*)0x7fff001fedf2 = t736;
    *(uint8_t*)0x7fff001fedf1 = t737;
    *(uint64_t*)0x7fff001fedf0 = v5385;

    // 0x142b82fd9: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t738;
    *(uint8_t*)0x7fff001fedbe = t739;
    *(uint8_t*)0x7fff001fedbd = t740;
    *(uint8_t*)0x7fff001fedbc = t741;
    *(uint8_t*)0x7fff001fedbb = t742;
    *(uint8_t*)0x7fff001fedba = t743;
    *(uint8_t*)0x7fff001fedb9 = t744;
    *(uint64_t*)0x7fff001fedb8 = v5398;

    // 0x142b82fe2: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v5411;

    // 0x142b82fee: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t745;
    *(uint8_t*)0x7fff001fed66 = t746;
    *(uint8_t*)0x7fff001fed65 = t747;
    *(uint8_t*)0x7fff001fed64 = t748;
    *(uint8_t*)0x7fff001fed63 = t749;
    *(uint8_t*)0x7fff001fed62 = t750;
    *(uint8_t*)0x7fff001fed61 = t751;
    *(uint64_t*)0x7fff001fed60 = v5424;

    // 0x142b82ffd: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t752;
    *(uint8_t*)0x7fff001fedce = t753;
    *(uint8_t*)0x7fff001fedcd = t754;
    *(uint8_t*)0x7fff001fedcc = t755;
    *(uint8_t*)0x7fff001fedcb = t756;
    *(uint8_t*)0x7fff001fedca = t757;
    *(uint8_t*)0x7fff001fedc9 = t758;
    *(uint64_t*)0x7fff001fedc8 = v5437;

    // 0x142b83009: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5450;

    // 0x142b83015: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v5463;

    // 0x142b83024: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t759;
    *(uint8_t*)0x7fff001fed8e = t760;
    *(uint8_t*)0x7fff001fed8d = t761;
    *(uint8_t*)0x7fff001fed8c = t762;
    *(uint8_t*)0x7fff001fed8b = t763;
    *(uint8_t*)0x7fff001fed8a = t764;
    *(uint8_t*)0x7fff001fed89 = t765;
    *(uint64_t*)0x7fff001fed88 = v5476;

    // 0x142b83033: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5489;

    // 0x142b83042: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t766;
    *(uint8_t*)0x7fff001fed26 = t767;
    *(uint8_t*)0x7fff001fed25 = t768;
    *(uint8_t*)0x7fff001fed24 = t769;
    *(uint8_t*)0x7fff001fed23 = t770;
    *(uint8_t*)0x7fff001fed22 = t771;
    *(uint8_t*)0x7fff001fed21 = t772;
    *(uint64_t*)0x7fff001fed20 = v5502;

    // 0x142b83051: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5515;

    // 0x142b83060: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t773;
    *(uint8_t*)0x7fff001fed96 = t774;
    *(uint8_t*)0x7fff001fed95 = t775;
    *(uint8_t*)0x7fff001fed94 = t776;
    *(uint8_t*)0x7fff001fed93 = t777;
    *(uint8_t*)0x7fff001fed92 = t778;
    *(uint8_t*)0x7fff001fed91 = t779;
    *(uint64_t*)0x7fff001fed90 = v5528;

    // 0x142b8306f: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t780;
    *(uint8_t*)0x7fff001fed76 = t781;
    *(uint8_t*)0x7fff001fed75 = t782;
    *(uint8_t*)0x7fff001fed74 = t783;
    *(uint8_t*)0x7fff001fed73 = t784;
    *(uint8_t*)0x7fff001fed72 = t785;
    *(uint8_t*)0x7fff001fed71 = t786;
    *(uint64_t*)0x7fff001fed70 = v5541;

    // 0x142b83086: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5364;

    // 0x142b830c6: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b830cd: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v5025;

    // 0x142b830d7: cmp ax, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b8310b: cmp di, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b83115: test ecx, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b83124: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b83130: test r13d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b8316b: lea r9d, [rax + 0x20]
    *(bytes<0>*)<sym> = t787;

    // 0x142b83174: and r9d, ecx
    *(bytes<0>*)<sym> = t788;

    // 0x142b83177: cmp r9d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t789;

    // 0x142b8317b: adc r11d, 0
    *(bytes<0>*)<sym> = t790;

    // 0x142b83189: and eax, ecx
    *(bytes<0>*)<sym> = t791;

    // 0x142b8318b: cmp eax, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t792;

    // 0x142b83194: movzx eax, al
    *(bytes<0>*)<sym> = t793;
    *(bytes<0>*)<sym> = t794;

    // 0x142b831c1: and edi, r10d
    *(bytes<0>*)<sym> = t795;

    // 0x142b831c4: lea esi, [rcx + r10]
    *(bytes<0>*)<sym> = t796;

    // 0x142b831ca: sub esi, edi
    *(bytes<0>*)<sym> = t797;

    // 0x142b831cc: sub esi, edi
    *(bytes<0>*)<sym> = t798;

    // 0x142b831ce: mov r11d, r10d
    *(bytes<0>*)<sym> = t799;

    // 0x142b831d6: and r11d, eax
    *(bytes<0>*)<sym> = t800;

    // 0x142b831d9: and edx, eax
    *(bytes<0>*)<sym> = t801;

    // 0x142b831db: and esi, eax
    *(bytes<0>*)<sym> = t802;

    // 0x142b831dd: mov r12d, r10d
    *(bytes<0>*)<sym> = t799;

    // 0x142b831e3: shr r12d, 0xc
    *(bytes<0>*)<sym> = t803;

    // 0x142b831ee: lea r8d, [r15 + r12]
    *(bytes<0>*)<sym> = t804;

    // 0x142b831f2: and r12d, eax
    *(bytes<0>*)<sym> = t805;

    // 0x142b831f8: shr r14d, 0xb
    *(bytes<0>*)<sym> = t806;

    // 0x142b831ff: cmp r11w, dx
    *(bytes<0>*)<sym> = t807;

    // 0x142b8320a: cmp si, dx
    *(bytes<0>*)<sym> = t808;

    // 0x142b83211: add r8d, r10d
    *(bytes<0>*)<sym> = t809;

    // 0x142b83217: and edx, eax
    *(bytes<0>*)<sym> = t810;

    // 0x142b83219: sub r8d, r14d
    *(bytes<0>*)<sym> = t811;

    // 0x142b8321c: sub r8d, r11d
    *(bytes<0>*)<sym> = t812;

    // 0x142b8321f: and eax, r8d
    *(bytes<0>*)<sym> = t813;

    // 0x142b83222: shl r8d, 0xc
    *(bytes<0>*)<sym> = t814;

    // 0x142b83226: or r8d, esi
    *(bytes<0>*)<sym> = t815;

    // 0x142b8322c: mov esi, r13d
    *(bytes<0>*)<sym> = t816;

    // 0x142b8322f: shr esi, 0x18
    *(bytes<0>*)<sym> = t817;

    // 0x142b83232: shr edi, 0x17
    *(bytes<0>*)<sym> = t818;

    // 0x142b83235: cmp r12w, dx
    *(bytes<0>*)<sym> = t819;

    // 0x142b8323d: add r15d, r10d
    *(bytes<0>*)<sym> = t820;

    // 0x142b83240: test r15d, 0xfff
    *(bytes<0>*)<sym> = t821;

    // 0x142b83251: cmp ax, dx
    *(bytes<0>*)<sym> = t822;

    // 0x142b83257: add r14d, r11d
    *(bytes<0>*)<sym> = t823;

    // 0x142b8325a: neg r14d
    *(bytes<0>*)<sym> = t824;

    // 0x142b8325d: test r14d, 0xfff
    *(bytes<0>*)<sym> = t825;

    // 0x142b8327f: and r8d, eax
    *(bytes<0>*)<sym> = t826;

    // 0x142b83282: movzx ecx, sil
    *(bytes<0>*)<sym> = t827;
    *(bytes<0>*)<sym> = t828;

    // 0x142b83286: shl ecx, 0x18
    *(bytes<0>*)<sym> = t829;

    // 0x142b83289: or r8d, ecx
    *(bytes<0>*)<sym> = t830;

    // 0x142b8328c: mov dword ptr [rbx + r9], r8d
    *(uint8_t*)0x7fff001feddb = t831;
    *(uint8_t*)0x7fff001fedda = t832;
    *(uint8_t*)0x7fff001fedd9 = t833;
    *(uint32_t*)0x7fff001fedd8 = v6439;

    // 0x142b83315: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b8334b: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v6545;

    // 0x142b8335b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b8339c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b833c0: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xeef455b80eec50e;

    // 0x142b833c9: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6797;

    // 0x142b83406: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x4;
    *(uint64_t*)0x7fff001fed30 = v6878;

    // 0x142b8341c: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x1;

    // 0x142b83424: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6907;

    // 0x142b83448: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v6983;

    // 0x142b8345b: cmp rsi, 3
    *(bytes<0>*)<sym> = 0x400;

    // 0x142b83477: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v7065;

    // 0x142b83488: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v7098;

    // 0x142b8350c: cmp rdi, r8
    *(bytes<0>*)<sym> = 0xe98bc0af3df7ced0;

    // 0x142b83512: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7258;

    // 0x142b83521: mov word ptr [rcx + rdi], ax
    *(uint8_t*)0x7fff001fedd9 = t834;
    *(uint16_t*)0x7fff001fedd8 = t835;

    // 0x142b83542: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v6767;

    // 0x142b83616: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v7556;

    // 0x142b836b5: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v7722;

    // 0x142b8377f: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7956;

    // 0x142b83792: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v7989;

    // 0x142b837e2: cmp r12, rcx
    *(bytes<0>*)<sym> = t836;

    // 0x142b83824: and eax, r10d
    *(bytes<0>*)<sym> = t837;

    // 0x142b83827: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t838;
    *(uint8_t*)0x7fff001fee0e = t839;
    *(uint8_t*)0x7fff001fee0d = t840;
    *(uint8_t*)0x7fff001fee0c = t841;
    *(uint8_t*)0x7fff001fee0b = t842;
    *(uint8_t*)0x7fff001fee0a = t843;
    *(uint8_t*)0x7fff001fee09 = t844;
    *(uint64_t*)0x7fff001fee08 = v8168;

    // 0x142b838fb: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8415;

    // 0x142b8391e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8463;

    // 0x142b83957: and r9d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t845;

    // 0x142b8395e: and r9d, r11d
    *(bytes<0>*)<sym> = t846;

    // 0x142b83961: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t847;
    *(uint8_t*)0x7fff001fedee = t848;
    *(uint8_t*)0x7fff001feded = t849;
    *(uint8_t*)0x7fff001fedec = t850;
    *(uint8_t*)0x7fff001fedeb = t851;
    *(uint8_t*)0x7fff001fedea = t852;
    *(uint8_t*)0x7fff001fede9 = t853;
    *(uint64_t*)0x7fff001fede8 = v8531;

    // 0x142b83a48: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8811;

    // 0x142b83a67: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8478;

    // 0x142b83a9c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5937e119d0604ef6;

    // 0x142b83ad1: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8978;

    // 0x142b83adf: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x70;
    *(uint8_t*)0x7fff001fed9e = 0x5f;
    *(uint8_t*)0x7fff001fed9d = 0x38;
    *(uint8_t*)0x7fff001fed9c = 0x88;
    *(uint8_t*)0x7fff001fed9b = 0xee;
    *(uint8_t*)0x7fff001fed9a = 0x14;
    *(uint8_t*)0x7fff001fed99 = 0x75;
    *(uint64_t*)0x7fff001fed98 = v9007;

    // 0x142b83c0f: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v9353;

    // 0x142b83c61: mov qword ptr [rcx + r12], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9432;

    // 0x142b83c72: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t854;
    *(uint8_t*)0x7fff001feda6 = t855;
    *(uint8_t*)0x7fff001feda5 = t856;
    *(uint8_t*)0x7fff001feda4 = t857;
    *(uint8_t*)0x7fff001feda3 = t858;
    *(uint8_t*)0x7fff001feda2 = t859;
    *(uint8_t*)0x7fff001feda1 = t860;
    *(uint64_t*)0x7fff001feda0 = v9463;

    // 0x142b83cb3: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9445;

    // 0x142b83cbd: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t861;
    *(uint8_t*)0x7fff001fee1e = t862;
    *(uint8_t*)0x7fff001fee1d = t863;
    *(uint8_t*)0x7fff001fee1c = t864;
    *(uint8_t*)0x7fff001fee1b = t865;
    *(uint8_t*)0x7fff001fee1a = t866;
    *(uint8_t*)0x7fff001fee19 = t867;
    *(uint64_t*)0x7fff001fee18 = v9568;

    // 0x142b83cd3: mov esi, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t868;

    // 0x142b83ce4: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t869;
    *(uint8_t*)0x7fff001fee0e = t870;
    *(uint8_t*)0x7fff001fee0d = t871;
    *(uint8_t*)0x7fff001fee0c = t872;
    *(uint8_t*)0x7fff001fee0b = t873;
    *(uint8_t*)0x7fff001fee0a = t874;
    *(uint8_t*)0x7fff001fee09 = t875;
    *(uint64_t*)0x7fff001fee08 = v9608;

    // 0x142b83d46: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9788;

    // 0x142b83d58: mov eax, r12d
    *(bytes<0>*)<sym> = t876;

    // 0x142b83d5b: and eax, 0x13b71987
    *(bytes<0>*)<sym> = t877;

    // 0x142b83d60: add eax, eax
    *(bytes<0>*)<sym> = t878;

    // 0x142b83d67: lea ebx, [r12 + rdx]
    *(bytes<0>*)<sym> = t879;

    // 0x142b83d70: and ebx, ecx
    *(bytes<0>*)<sym> = t880;

    // 0x142b83d72: neg eax
    *(bytes<0>*)<sym> = t881;

    // 0x142b83d74: add eax, r12d
    *(bytes<0>*)<sym> = t882;

    // 0x142b83d77: add eax, 0x33b71987
    *(bytes<0>*)<sym> = t883;

    // 0x142b83d7c: and eax, ecx
    *(bytes<0>*)<sym> = t884;

    // 0x142b83d92: and esi, 0x3f13df67
    *(bytes<0>*)<sym> = t885;

    // 0x142b83d9a: cmp ebx, edx
    *(bytes<0>*)<sym> = t886;

    // 0x142b83da1: cmp eax, ebx
    *(bytes<0>*)<sym> = t887;

    // 0x142b83da6: add edi, ecx
    *(bytes<0>*)<sym> = t888;

    // 0x142b83dae: lea r8d, [rdi + r9]
    *(bytes<0>*)<sym> = t889;

    // 0x142b83db5: and ebx, r11d
    *(bytes<0>*)<sym> = t890;

    // 0x142b83db8: sub r8d, esi
    *(bytes<0>*)<sym> = t891;

    // 0x142b83dbb: sub r8d, edx
    *(bytes<0>*)<sym> = t892;

    // 0x142b83dbe: and r11d, r8d
    *(bytes<0>*)<sym> = t893;

    // 0x142b83dd7: cmp ebx, r9d
    *(bytes<0>*)<sym> = t894;

    // 0x142b83dde: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t895;

    // 0x142b83dee: cmp r11d, ebx
    *(bytes<0>*)<sym> = t896;

    // 0x142b83df4: add esi, edx
    *(bytes<0>*)<sym> = t897;

    // 0x142b83df6: neg esi
    *(bytes<0>*)<sym> = t898;

    // 0x142b83df8: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t899;

    // 0x142b83e1f: movzx ecx, cl
    *(bytes<0>*)<sym> = t900;
    *(bytes<0>*)<sym> = t901;

    // 0x142b83e5b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t902;
    *(uint8_t*)0x7fff001fedf6 = t903;
    *(uint8_t*)0x7fff001fedf5 = t904;
    *(uint8_t*)0x7fff001fedf4 = t905;
    *(uint8_t*)0x7fff001fedf3 = t906;
    *(uint8_t*)0x7fff001fedf2 = t907;
    *(uint8_t*)0x7fff001fedf1 = t908;
    *(uint64_t*)0x7fff001fedf0 = v10241;

    // 0x142b83e76: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10285;

    // 0x142b83e84: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t909;
    *(uint8_t*)0x7fff001fedbe = t910;
    *(uint8_t*)0x7fff001fedbd = t911;
    *(uint8_t*)0x7fff001fedbc = t912;
    *(uint8_t*)0x7fff001fedbb = t913;
    *(uint8_t*)0x7fff001fedba = t914;
    *(uint8_t*)0x7fff001fedb9 = t915;
    *(uint64_t*)0x7fff001fedb8 = v10307;

    // 0x142b83eda: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t916;
    *(uint8_t*)0x7fff001fedb6 = t917;
    *(uint8_t*)0x7fff001fedb5 = t918;
    *(uint8_t*)0x7fff001fedb4 = t919;
    *(uint8_t*)0x7fff001fedb3 = t920;
    *(uint8_t*)0x7fff001fedb2 = t921;
    *(uint8_t*)0x7fff001fedb1 = t922;
    *(uint64_t*)0x7fff001fedb0 = v10419;

    // 0x142b83eeb: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x54;
    *(uint8_t*)0x7fff001fedce = 0x94;
    *(uint8_t*)0x7fff001fedcd = 0xb9;
    *(uint8_t*)0x7fff001fedcc = 0xef;
    *(uint8_t*)0x7fff001fedcb = 0xfb;
    *(uint8_t*)0x7fff001fedca = 0x92;
    *(uint8_t*)0x7fff001fedc9 = 0x43;
    *(uint64_t*)0x7fff001fedc8 = v10440;

    // 0x142b83ef9: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t923;
    *(uint8_t*)0x7fff001fedc6 = t924;
    *(uint8_t*)0x7fff001fedc5 = t925;
    *(uint8_t*)0x7fff001fedc4 = t926;
    *(uint8_t*)0x7fff001fedc3 = t927;
    *(uint8_t*)0x7fff001fedc2 = t928;
    *(uint8_t*)0x7fff001fedc1 = t929;
    *(uint64_t*)0x7fff001fedc0 = v10460;

    // 0x142b83f23: or eax, r12d
    *(bytes<0>*)<sym> = t930;

    // 0x142b83f26: lea r8d, [r14 + r12]
    *(bytes<0>*)<sym> = t930;

    // 0x142b83f35: mov ecx, r12d
    *(bytes<0>*)<sym> = t930;

    // 0x142b83f38: and ecx, esi
    *(bytes<0>*)<sym> = t931;

    // 0x142b83f3a: and edi, esi
    *(bytes<0>*)<sym> = t932;

    // 0x142b83f46: mov r11d, eax
    *(bytes<0>*)<sym> = t933;

    // 0x142b83f49: and r11d, esi
    *(bytes<0>*)<sym> = t934;

    // 0x142b83f53: lea r10d, [r15 + rax]
    *(bytes<0>*)<sym> = t933;

    // 0x142b83f57: or eax, r15d
    *(bytes<0>*)<sym> = t933;

    // 0x142b83f5c: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b83f63: cmp r8d, edi
    *(bytes<0>*)<sym> = t935;

    // 0x142b83f6f: and edi, esi
    *(bytes<0>*)<sym> = t936;

    // 0x142b83f74: sub r10d, ecx
    *(bytes<0>*)<sym> = t937;

    // 0x142b83f77: and esi, r10d
    *(bytes<0>*)<sym> = t938;

    // 0x142b83f8f: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b83f99: test r15d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b83faa: cmp esi, edi
    *(bytes<0>*)<sym> = t939;

    // 0x142b83fb7: mov qword ptr [r11], rdi
    *(uint8_t*)0x7fff001fee47 = t940;
    *(uint8_t*)0x7fff001fee46 = t941;
    *(uint8_t*)0x7fff001fee45 = t942;
    *(uint8_t*)0x7fff001fee44 = t943;
    *(uint8_t*)0x7fff001fee43 = t944;
    *(uint8_t*)0x7fff001fee42 = t945;
    *(uint8_t*)0x7fff001fee41 = t946;
    *(uint64_t*)0x7fff001fee40 = v10756;

    // 0x142b83fba: mov qword ptr [r11 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t947;
    *(uint8_t*)0x7fff001fee4e = t948;
    *(uint8_t*)0x7fff001fee4d = t949;
    *(uint8_t*)0x7fff001fee4c = t950;
    *(uint8_t*)0x7fff001fee4b = t951;
    *(uint8_t*)0x7fff001fee4a = t952;
    *(uint8_t*)0x7fff001fee49 = t953;
    *(uint64_t*)0x7fff001fee48 = v9810;

    // 0x142b83fc2: mov qword ptr [r11 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t954;
    *(uint8_t*)0x7fff001fee76 = t955;
    *(uint8_t*)0x7fff001fee75 = t956;
    *(uint8_t*)0x7fff001fee74 = t957;
    *(uint8_t*)0x7fff001fee73 = t958;
    *(uint8_t*)0x7fff001fee72 = t959;
    *(uint8_t*)0x7fff001fee71 = t960;
    *(uint64_t*)0x7fff001fee70 = v10780;

    // 0x142b83fca: mov qword ptr [r11 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t961;
    *(uint8_t*)0x7fff001feece = t962;
    *(uint8_t*)0x7fff001feecd = t963;
    *(uint8_t*)0x7fff001feecc = t964;
    *(uint8_t*)0x7fff001feecb = t965;
    *(uint8_t*)0x7fff001feeca = t966;
    *(uint8_t*)0x7fff001feec9 = t967;
    *(uint64_t*)0x7fff001feec8 = v10793;

    // 0x142b83fd5: add eax, ecx
    *(bytes<0>*)<sym> = t968;

    // 0x142b83fd7: neg eax
    *(bytes<0>*)<sym> = t969;

    // 0x142b83fd9: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = t970;

    // 0x142b83fff: movzx ecx, r14b
    *(bytes<0>*)<sym> = t971;
    *(bytes<0>*)<sym> = t972;

    // 0x142b84070: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t973;
    *(uint8_t*)0x7fff001fef2e = t974;
    *(uint8_t*)0x7fff001fef2d = t975;
    *(uint8_t*)0x7fff001fef2c = t976;
    *(uint8_t*)0x7fff001fef2b = t977;
    *(uint8_t*)0x7fff001fef2a = t978;
    *(uint8_t*)0x7fff001fef29 = t979;
    *(uint64_t*)0x7fff001fef28 = v11035;

    // 0x142b840ad: cmp rsi, rdx
    *(bytes<0>*)<sym> = v11079;

    // 0x142b84120: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t980;
    *(uint8_t*)0x7fff001fef36 = t981;
    *(uint8_t*)0x7fff001fef35 = t982;
    *(uint8_t*)0x7fff001fef34 = t983;
    *(uint8_t*)0x7fff001fef33 = t984;
    *(uint8_t*)0x7fff001fef32 = t985;
    *(uint8_t*)0x7fff001fef31 = t986;
    *(uint64_t*)0x7fff001fef30 = v11246;

    // 0x142b84163: mov qword ptr [r9 + 0x108], rsi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v11317;

    // 0x142b8417f: cmp rcx, r15
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b8423b: cmp rcx, r15
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b84273: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t987;
    *(uint8_t*)0x7fff001fef66 = t988;
    *(uint8_t*)0x7fff001fef65 = t989;
    *(uint8_t*)0x7fff001fef64 = t990;
    *(uint8_t*)0x7fff001fef63 = t991;
    *(uint8_t*)0x7fff001fef62 = t992;
    *(uint8_t*)0x7fff001fef61 = t993;
    *(uint64_t*)0x7fff001fef60 = v11641;

    // 0x142b8429e: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v11678;

    // 0x142b842e5: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t994;
    *(uint8_t*)0x7fff001fefb6 = t995;
    *(uint8_t*)0x7fff001fefb5 = t996;
    *(uint8_t*)0x7fff001fefb4 = t997;
    *(uint8_t*)0x7fff001fefb3 = t998;
    *(uint8_t*)0x7fff001fefb2 = t999;
    *(uint8_t*)0x7fff001fefb1 = t1000;
    *(uint64_t*)0x7fff001fefb0 = v11769;

    // 0x142b84342: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v11855;

    // 0x142b84380: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v11910;

    // 0x1403a96b1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x96;
    *(uint64_t*)0x7fff001fee38 = 0x1403a96b6;

    // 0x1403a96be: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x96;
    *(uint64_t*)0x7fff001feff8 = 0x1403a96c2;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1001;
    *(uint8_t*)0x7fff001feff6 = t1002;
    *(uint8_t*)0x7fff001feff5 = t1003;
    *(uint8_t*)0x7fff001feff4 = t1004;
    *(uint8_t*)0x7fff001feff3 = t1005;
    *(uint8_t*)0x7fff001feff2 = t1006;
    *(uint8_t*)0x7fff001feff1 = t1007;
    *(uint64_t*)0x7fff001feff0 = v12127;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1008;
    *(uint8_t*)0x7fff001fefee = t1009;
    *(uint8_t*)0x7fff001fefed = t1010;
    *(uint8_t*)0x7fff001fefec = t1011;
    *(uint8_t*)0x7fff001fefeb = t1012;
    *(uint8_t*)0x7fff001fefea = t1013;
    *(uint8_t*)0x7fff001fefe9 = t1014;
    *(uint64_t*)0x7fff001fefe8 = v12135;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1015;
    *(uint8_t*)0x7fff001fefe6 = t1016;
    *(uint8_t*)0x7fff001fefe5 = t1017;
    *(uint8_t*)0x7fff001fefe4 = t1018;
    *(uint8_t*)0x7fff001fefe3 = t1019;
    *(uint8_t*)0x7fff001fefe2 = t1020;
    *(uint8_t*)0x7fff001fefe1 = t1021;
    *(uint64_t*)0x7fff001fefe0 = v12167;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1022;
    *(uint8_t*)0x7fff001fefde = t1023;
    *(uint8_t*)0x7fff001fefdd = t1024;
    *(uint8_t*)0x7fff001fefdc = t1025;
    *(uint8_t*)0x7fff001fefdb = t1026;
    *(uint8_t*)0x7fff001fefda = t1027;
    *(uint8_t*)0x7fff001fefd9 = t1028;
    *(uint64_t*)0x7fff001fefd8 = v12165;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1029;
    *(uint8_t*)0x0 = t1029;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1030;
    *(uint8_t*)0x0 = t1030;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1031;
    *(uint8_t*)0x0 = t1031;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1032;
    *(uint8_t*)0x0 = t1032;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1033;
    *(uint8_t*)0x0 = t1033;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1034;
    *(uint8_t*)0x0 = t1034;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1035;
    *(uint8_t*)0x0 = t1035;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1036;
    *(uint8_t*)0x0 = t1036;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1037;
    *(uint8_t*)0x0 = t1037;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1038;
    *(uint8_t*)0x0 = t1038;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1039;
    *(uint8_t*)0x0 = t1039;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1040;
    *(uint8_t*)0x0 = t1040;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1041;
    *(uint8_t*)0x0 = t1041;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1042;
    *(uint8_t*)0x0 = t1042;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1043;
    *(uint8_t*)0x0 = t1043;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1044;
    *(uint8_t*)0x0 = t1044;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1045;
    *(uint8_t*)0x0 = t1045;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1046;
    *(uint8_t*)0x0 = t1046;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1047;
    *(uint8_t*)0x0 = t1047;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1048;
    *(uint8_t*)0x0 = t1048;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1049;
    *(uint8_t*)0x0 = t1049;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1050;
    *(uint8_t*)0x0 = t1050;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1051;
    *(uint8_t*)0x0 = t1051;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1052;
    *(uint8_t*)0x0 = t1052;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1053;
    *(uint8_t*)0x0 = t1053;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1054;
    *(uint8_t*)0x0 = t1054;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1055;
    *(uint8_t*)0x0 = t1055;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1056;
    *(uint8_t*)0x0 = t1056;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1057;
    *(uint8_t*)0x0 = t1057;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1058;
    *(uint8_t*)0x0 = t1058;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1059;
    *(uint8_t*)0x0 = t1059;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1060;
    *(uint8_t*)0x0 = t1060;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1061;
    *(uint8_t*)0x0 = t1061;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1062;
    *(uint8_t*)0x0 = t1062;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1063;
    *(uint8_t*)0x0 = t1063;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1064;
    *(uint8_t*)0x0 = t1064;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1065;
    *(uint8_t*)0x0 = t1065;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1066;
    *(uint8_t*)0x0 = t1066;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1067;
    *(uint8_t*)0x0 = t1067;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1068;
    *(uint8_t*)0x0 = t1068;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1069;
    *(uint8_t*)0x0 = t1069;
```
