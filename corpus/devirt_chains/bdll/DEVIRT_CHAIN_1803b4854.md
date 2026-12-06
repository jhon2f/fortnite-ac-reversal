# Devirtualized pseudocode — chain bdll_1803b4854

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b4854` |
| seed | `0x3cf89af88b57ca88` |
| insns_emulated | `3655` |
| expected_insns | `1139` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd5a2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1109 |
| raw mem_writes | 6184 |
| stmts after lifting | 2569 |
| constant-only writes before fold | 1272 |
| constant-only writes after fold  | 1272 |
| byte-stores coalesced | 214 |
| stmts killed by DCE | 583 |
| CSE duplicate RHS avoided | 20 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.30 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x1
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd5a4
```

## CSE common sub-expressions

```
    t1 = (v2835 & v2833)
    t2 = (0x10 + v2831)
    t3 = (v2844 & v2833)
    t4 = (v2853 >> 0x2a)
    t5 = zext<?>(v2872)
    t6 = zext<?>(v2875)
    t7 = (v2876 << 0x2a)
    t8 = (v2884 | v2846)
    t9 = (v2999 - v2891)
   t10 = (v3015 + v2057)
   t11 = (0x20 + v2855)
   t12 = (v3266 & v2833)
   t13 = zext<?>(v3283)
   t14 = (v3284 << 0x2a)
   t15 = (v3292 | v3268)
   t16 = (v3306 - v3299)
   t17 = (v3493 - v3119)
   t18 = (v2997 - v2855)
   t19 = (v3987 ^ v3983)
   t20 = (v3989 * v3983)
   t21 = (v4000 >> 0x3c)
   t22 = (v4009 >> 0x20)
   t23 = (v4011 >> (zext<64>(extract<7:0>(v4002)) & 0x3f))
   t24 = (v4027 ^ v4025)
   t25 = (v4029 * v4025)
   t26 = (v4040 >> 0x3c)
   t27 = (v4049 >> 0x20)
   t28 = (v4051 >> (zext<64>(extract<7:0>(v4042)) & 0x3f))
   t29 = (v4018 ^ v3996)
   t30 = (v4065 * v3983)
   t31 = (v4058 ^ v4036)
   t32 = (v4076 * v4025)
   t33 = (v4083 ^ v4072)
   t34 = (v4094 ^ v4087)
   t35 = (v4105 ^ v4103)
   t36 = (v4107 * v4103)
   t37 = (v4118 >> 0x3c)
   t38 = (v4127 >> 0x20)
   t39 = (v4129 >> (zext<64>(extract<7:0>(v4120)) & 0x3f))
   t40 = (v4136 ^ v4114)
   t41 = (v4143 * v4103)
   t42 = (v4150 ^ v4072)
   t43 = (v4161 ^ v4154)
   t44 = (v4163 | v4096)
   t45 = concat(0x0, ((v4186 == 1) ? 0x1 : 0x0))
   t46 = (v4192 ^ v4190)
   t47 = (v4196 * v4190)
   t48 = (v4207 >> 0x3c)
   t49 = (v4216 >> 0x20)
   t50 = (v4218 >> (zext<64>(extract<7:0>(v4209)) & 0x3f))
   t51 = (v4225 ^ v4203)
   t52 = (v4232 * v4190)
   t53 = (v4239 ^ v4072)
   t54 = concat(0x0, ((v4265 == 1) ? 0x1 : 0x0))
   t55 = (v4286 ^ v4284)
   t56 = (v4288 * v4284)
   t57 = (v4299 >> 0x3c)
   t58 = (v4308 >> 0x20)
   t59 = (v4310 >> (zext<64>(extract<7:0>(v4301)) & 0x3f))
   t60 = zext<?>(v4335)
   t61 = (v4317 ^ v4295)
   t62 = (v4354 * v4284)
   t63 = (v4361 ^ v4072)
   t64 = (v4393 + v4385)
   t65 = (v4395 * v4336)
   t66 = (v4547 - v4407)
   t67 = concat(extract<63:8>(v4365), 0x0)
   t68 = (v4912 - v4407)
   t69 = (v4914 - v4557)
   t70 = (v4930 + v4922)
   t71 = (v4964 * v5018)
   t72 = (v5024 & v5009)
   t73 = (v5020 >> 0x2a)
   t74 = zext<?>(v5057)
   t75 = (v5058 << 0x2a)
   t76 = (v5066 | v5026)
   t77 = (v5082 ^ v5080)
   t78 = (v5084 * v5080)
   t79 = (v5095 >> 0x3c)
   t80 = (v5104 >> 0x20)
   t81 = (v5106 >> (zext<64>(extract<7:0>(v5097)) & 0x3f))
   t82 = (v5122 ^ v5120)
   t83 = (v5124 * v5120)
   t84 = (v5135 >> 0x3c)
   t85 = (v5144 >> 0x20)
   t86 = (v5146 >> (zext<64>(extract<7:0>(v5137)) & 0x3f))
   t87 = (v5113 ^ v5091)
   t88 = (v5160 * v5080)
   t89 = (v5153 ^ v5131)
   t90 = (v5171 * v5120)
   t91 = (v5178 ^ v5167)
   t92 = (v5189 ^ v5182)
   t93 = (v5204 ^ v5202)
   t94 = (v5206 * v5202)
   t95 = (v5217 >> 0x3c)
   t96 = (v5226 >> 0x20)
   t97 = (v5228 >> (zext<64>(extract<7:0>(v5219)) & 0x3f))
   t98 = (v5235 ^ v5213)
   t99 = (v5242 * v5202)
  t100 = (v5249 ^ v5167)
  t101 = (v5260 ^ v5253)
  t102 = (v5262 | v5191)
  t103 = concat(extract<63:8>(v5191), ((v5278 == 1) ? 0x1 : 0x0))
  t104 = (v5284 ^ v5282)
  t105 = (v5286 * v5282)
  t106 = (v5297 >> 0x3c)
  t107 = (v5306 >> 0x20)
  t108 = (v5308 >> (zext<64>(extract<7:0>(v5299)) & 0x3f))
  t109 = (v5315 ^ v5293)
  t110 = (v5322 * v5282)
  t111 = concat(extract<63:8>(v5191), (((v5278 == 1) ? 0x1 : 0x0) & 0x1))
  t112 = (v5329 ^ v5167)
  t113 = concat(0x0, ((v5355 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v5366)
  t115 = zext<?>(v5369)
  t116 = (v5392 ^ v5390)
  t117 = (v5394 * v5390)
  t118 = (v5405 >> 0x3c)
  t119 = (v5414 >> 0x20)
  t120 = (v5416 >> (zext<64>(extract<7:0>(v5407)) & 0x3f))
  t121 = (v5423 ^ v5401)
  t122 = (v5430 * v5390)
  t123 = (v5437 ^ v5167)
  t124 = (v5448 + v4407)
  t125 = (v5441 - v5450)
  t126 = (v5474 + v5466)
  t127 = (v5476 * v5377)
  t128 = (v5486 + v5505)
  t129 = (v5542 - v5529)
  t130 = zext<?>(v5586)
  t131 = zext<?>(v5595)
  t132 = zext<?>(v5598)
  t133 = zext<?>(v5609)
  t134 = zext<?>(v5617)
  t135 = (v5634 >> 0x15)
  t136 = concat(0x0, ((v5655 == 0) ? 0x1 : 0x0))
  t137 = concat(0x0, (((~(v5668) & ~(v5672)) == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v5676)
  t139 = zext<?>(v5687)
  t140 = zext<?>(v5696)
  t141 = (v5697 << 0x15)
  t142 = (v5618 | v5707)
  t143 = zext<?>(v5721)
  t144 = zext<?>(v5730)
  t145 = zext<?>(v5738)
  t146 = (v5746 >> 0x2a)
  t147 = concat(0x0, (((~(v5764) & ~(v5768)) == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v5772)
  t149 = concat(0x0, ((v5793 == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v5797)
  t151 = zext<?>(v5800)
  t152 = zext<?>(v5808)
  t153 = concat(0x0, ((v5835 == 0) ? 0x1 : 0x0))
  t154 = concat(0x0, ((v5835 == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v5841)
  t156 = zext<?>(v5844)
  t157 = zext<?>(v5852)
  t158 = zext<?>(v5860)
  t159 = zext<?>(v5873)
  t160 = zext<?>(v5882)
  t161 = zext<?>(v5891)
  t162 = zext<?>(v5899)
  t163 = zext<?>(v5908)
  t164 = (v5900 << 0x2a)
  t165 = (v5714 & v5923)
  t166 = (v5925 | v5916)
  t167 = (v5948 >> 0x3f)
  t168 = zext<?>(v5957)
  t169 = concat(0x0, (((v5793 == 1) ? 0x1 : 0x0) & (((~(v5668) & ~(v5672)) == 1) ? 0x1 : 0x0)))
  t170 = concat(0x0, ((((~(v5764) & ~(v5768)) == 1) ? 0x1 : 0x0) | (((v5793 == 1) ? 0x1 : 0x0) & (((~(v5668) & ~(v5672)) == 1) ? 0x1 : 0x0))))
  t171 = concat(0x0, ((v5992 == 1) ? 0x1 : 0x0))
  t172 = concat(0x0, (((v5992 == 1) ? 0x1 : 0x0) & ((((~(v5764) & ~(v5768)) == 1) ? 0x1 : 0x0) | (((v5793 == 1) ? 0x1 : 0x0) & (((~(v5668) & ~(v5672)) == 1) ? 0x1 : 0x0)))))
  t173 = concat(extract<63:8>(v5979), (((~(v6005) & ~(v6009)) == 1) ? 0x1 : 0x0))
  t174 = concat(0x0, (((v5835 == 1) ? 0x1 : 0x0) & ((v5655 == 0) ? 0x1 : 0x0)))
  t175 = concat(0x0, (((v5835 == 0) ? 0x1 : 0x0) | (((v5835 == 1) ? 0x1 : 0x0) & ((v5655 == 0) ? 0x1 : 0x0))))
  t176 = concat(extract<63:8>(v5979), ((((~(v6005) & ~(v6009)) == 1) ? 0x1 : 0x0) | (((v5992 == 1) ? 0x1 : 0x0) & ((((~(v5764) & ~(v5768)) == 1) ? 0x1 : 0x0) | (((v5793 == 1) ? 0x1 : 0x0) & (((~(v5668) & ~(v5672)) == 1) ? 0x1 : 0x0))))))
  t177 = concat(0x0, ((v6039 == 0) ? 0x1 : 0x0))
  t178 = concat(0x0, ((v6039 == 1) ? 0x1 : 0x0))
  t179 = concat(0x0, (((v6039 == 1) ? 0x1 : 0x0) & (((v5835 == 0) ? 0x1 : 0x0) | (((v5835 == 1) ? 0x1 : 0x0) & ((v5655 == 0) ? 0x1 : 0x0)))))
  t180 = concat(0x0, ((((v6039 == 1) ? 0x1 : 0x0) & (((v5835 == 0) ? 0x1 : 0x0) | (((v5835 == 1) ? 0x1 : 0x0) & ((v5655 == 0) ? 0x1 : 0x0)))) | ((v6039 == 0) ? 0x1 : 0x0)))
  t181 = concat(0x0, (((((v6039 == 1) ? 0x1 : 0x0) & (((v5835 == 0) ? 0x1 : 0x0) | (((v5835 == 1) ? 0x1 : 0x0) & ((v5655 == 0) ? 0x1 : 0x0)))) | ((v6039 == 0) ? 0x1 : 0x0)) ^ extract<7:0>(v5950)))
  t182 = concat(0x0, ((((((v6039 == 1) ? 0x1 : 0x0) & (((v5835 == 0) ? 0x1 : 0x0) | (((v5835 == 1) ? 0x1 : 0x0) & ((v5655 == 0) ? 0x1 : 0x0)))) | ((v6039 == 0) ? 0x1 : 0x0)) ^ extract<7:0>(v5950)) ^ ((((~(v6005) & ~(v6009)) == 1) ? 0x1 : 0x0) | (((v5992 == 1) ? 0x1 : 0x0) & ((((~(v5764) & ~(v5768)) == 1) ? 0x1 : 0x0) | (((v5793 == 1) ? 0x1 : 0x0) & (((~(v5668) & ~(v5672)) == 1) ? 0x1 : 0x0)))))))
  t183 = zext<?>(v6074)
  t184 = (v6075 << 0x3f)
  t185 = ((extract<0:0>((v5932 >> 0x3f)) == 0) ? v5932 : (v5932 & (v5932 - 0x8000000000000000)))
  t186 = (v6085 | v6077)
  t187 = (v6096 ^ v6094)
  t188 = (v6098 * v6094)
  t189 = (v6109 >> 0x3c)
  t190 = (v6118 >> 0x20)
  t191 = (v6120 >> (zext<64>(extract<7:0>(v6111)) & 0x3f))
  t192 = (v6136 ^ v6134)
  t193 = (v6138 * v6134)
  t194 = (v6149 >> 0x3c)
  t195 = (v6158 >> 0x20)
  t196 = (v6160 >> (zext<64>(extract<7:0>(v6151)) & 0x3f))
  t197 = (v6127 ^ v6105)
  t198 = (v6174 * v6094)
  t199 = (v6167 ^ v6145)
  t200 = (v6185 * v6134)
  t201 = (v6192 ^ v6181)
  t202 = concat(0x0, ((v6211 == 1) ? 0x1 : 0x0))
  t203 = (v6221 ^ v6219)
  t204 = (v6223 * v6219)
  t205 = (v6234 >> 0x3c)
  t206 = (v6243 >> 0x20)
  t207 = (v6245 >> (zext<64>(extract<7:0>(v6236)) & 0x3f))
  t208 = (v6252 ^ v6230)
  t209 = (v6259 * v6219)
  t210 = (v6266 ^ v6181)
  t211 = concat(0x0, ((v6292 == 1) ? 0x1 : 0x0))
  t212 = (v6311 ^ v6309)
  t213 = (v6313 * v6309)
  t214 = (v6324 >> 0x3c)
  t215 = (v6333 >> 0x20)
  t216 = (v6335 >> (zext<64>(extract<7:0>(v6326)) & 0x3f))
  t217 = (v6342 ^ v6320)
  t218 = (v6349 * v6309)
  t219 = zext<?>(v6360)
  t220 = concat(extract<63:8>(v6361), (((v6211 == 1) ? 0x1 : 0x0) & ((v6292 == 1) ? 0x1 : 0x0)))
  t221 = concat(extract<63:8>(v6361), 0x0)
  t222 = (v6356 ^ v6181)
  t223 = concat(0x0, ((v6399 == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v6403)
  t225 = (v6087 ^ v6413)
  t226 = (v6415 * v6413)
  t227 = (v6426 >> 0x3c)
  t228 = (v6435 >> 0x20)
  t229 = (v6437 >> (zext<64>(extract<7:0>(v6428)) & 0x3f))
  t230 = (v6444 ^ v6422)
  t231 = (v6451 * v6413)
  t232 = (v6458 ^ v6181)
  t233 = (v6469 - v5486)
  t234 = (v6471 - v5505)
  t235 = (v6497 + v6489)
  t236 = (v6507 + v3041)
  t237 = (v6527 + v6525)
  t238 = concat(extract<63:8>(v6563), ((v5196 == 0) ? 0x1 : 0x0))
  t239 = concat(extract<63:8>(v6563), (((v5196 == 0) ? 0x1 : 0x0) | ((v5355 == 0) ? 0x1 : 0x0)))
  t240 = concat(0x0, ((v5267 == 0) ? 0x1 : 0x0))
  t241 = concat(0x0, (((v5267 == 0) ? 0x1 : 0x0) | (((v5196 == 0) ? 0x1 : 0x0) | ((v5355 == 0) ? 0x1 : 0x0))))
  t242 = zext<?>(v6654)
  t243 = (v6728 * v6730)
  t244 = (v6730 - v6736)
  t245 = (v6746 | v6748)
  t246 = (v6764 | v6771)
  t247 = (v6773 * v6738)
  t248 = (v6732 - v6736)
  t249 = (v6784 - v6780)
  t250 = (v6780 + v6736)
  t251 = (v6831 - v6833)
  t252 = (v6849 * v6833)
  t253 = (v6851 - v6845)
  t254 = (v6875 * v6833)
  t255 = (v6833 + v6867)
  t256 = (v6835 - v6867)
  t257 = (v6877 - v6867)
  t258 = (v6905 * v6771)
  t259 = (v6881 + v6907)
  t260 = (v6897 - v6907)
  t261 = (v6959 - v6952)
  t262 = (v6969 + v6961)
  t263 = (v6981 ^ v6979)
  t264 = (v6983 * v6979)
  t265 = (v6994 >> 0x3c)
  t266 = (v7003 >> 0x20)
  t267 = (v7005 >> (zext<64>(extract<7:0>(v6996)) & 0x3f))
  t268 = (v7012 ^ v6990)
  t269 = (v5073 ^ v7026)
  t270 = (v7028 * v7026)
  t271 = (v7039 >> 0x3c)
  t272 = (v7048 >> 0x20)
  t273 = (v7050 >> (zext<64>(extract<7:0>(v7041)) & 0x3f))
  t274 = (v7019 * v6979)
  t275 = (v7057 ^ v7035)
  t276 = (v7068 * v7026)
  t277 = (v7075 ^ v7064)
  t278 = (v7092 ^ v7079)
  t279 = (v7094 - v7101)
  t280 = (v7117 + v7109)
  t281 = (v7119 * v6771)
  t282 = (v7127 - v7135)
  t283 = (v7135 + v7101)
  t284 = (v7155 + v7147)
  t285 = (v7188 * v7190)
  t286 = (v7208 * v7198)
  t287 = (v7219 - v7215)
  t288 = (v7198 - v7215)
  t289 = (v7314 | v6771)
  t290 = (v7337 * v7335)
  t291 = (v7343 + v7339)
  t292 = (v7345 * v3132)
  t293 = (v7390 ^ v7079)
  t294 = (v7399 + v7392)
  t295 = (v7409 & v7411)
  t296 = (v7401 + v7420)
  t297 = (v7422 & v7411)
  t298 = (v7456 >> 0x2a)
  t299 = (v7401 >> 0x2a)
  t300 = zext<?>(v7480)
  t301 = (v7497 - v7420)
  t302 = (v7499 + v7424)
  t303 = (v7481 << 0x2a)
  t304 = (v7507 + v7515)
  t305 = (v7522 * v6771)
  t306 = (v7489 - v7530)
  t307 = (v7435 + v7420)
  t308 = (v7554 + v7530)
  t309 = (v7570 + v7562)
  t310 = concat(0x0, (((v5267 == 0) ? 0x1 : 0x0) | ((v5355 == 0) ? 0x1 : 0x0)))
  t311 = concat(0x0, ((v5196 == 0) ? 0x1 : 0x0))
  t312 = concat(0x0, (((v5196 == 0) ? 0x1 : 0x0) | (((v5267 == 0) ? 0x1 : 0x0) | ((v5355 == 0) ? 0x1 : 0x0))))
  t313 = zext<?>(v7687)
  t314 = zext<?>(v7713)
  t315 = concat(extract<63:8>(v7714), (((v6399 == 1) ? 0x1 : 0x0) & ((v6211 == 1) ? 0x1 : 0x0)))
  t316 = (v7899 - v7901)
  t317 = (v7917 - v7901)
  t318 = (v7935 + v7927)
  t319 = (v7947 - v7901)
  t320 = (v7937 * v7973)
  t321 = (v7957 + v7975)
  t322 = (v7965 - v7975)
  t323 = (v7995 - v7979)
  t324 = (v8019 + v8011)
  t325 = (v8049 - v8041)
  t326 = (v8059 + v8041)
  t327 = (v8118 * v7973)
  t328 = (v8126 + v8104)
  t329 = (v8138 - v8130)
  t330 = (v6462 - v8130)
  t331 = (v8130 + v7945)
  t332 = (v8214 * v7973)
  t333 = (v8222 + v8230)
  t334 = (v8242 - v8234)
  t335 = (v8264 - v8256)
  t336 = (v8274 + v8256)
  t337 = (v8307 + v8140)
  t338 = (v8329 + v8321)
  t339 = (v8347 + v8339)
  t340 = (v8166 + v4365)
  t341 = (v8413 * v7973)
  t342 = -(v8421)
  t343 = (v8433 + v8425)
  t344 = (v8425 - v8443)
  t345 = (v8455 + v8447)
  t346 = (v8477 + v8469)
  t347 = (v8479 * v5370)
  t348 = (v8469 - v8487)
  t349 = (v8499 + v8491)
  t350 = (v8521 + v8513)
  t351 = (v8535 + v8421)
  t352 = (v8543 + v8443)
  t353 = (v8559 + v8487)
  t354 = (v8583 + v6563)
  t355 = (v8599 + v8591)
  t356 = (v8801 * v8799)
  t357 = (v8807 >> 0x20)
  t358 = (v8816 >> 0x3c)
  t359 = (v8809 >> (zext<64>(extract<7:0>(v8818)) & 0x3f))
  t360 = (v8825 ^ v8803)
  t361 = (v8832 * v8799)
  t362 = (v8839 ^ v8797)
  t363 = (v8850 * v8843)
  t364 = -(v8852)
  t365 = (v8868 * v8843)
  t366 = -(v8870)
  t367 = (v8886 * v8843)
  t368 = -(v8888)
  t369 = (v8904 * v8843)
  t370 = -(v8906)
  t371 = (v8922 * v8843)
  t372 = (v8928 ^ v8797)
  t373 = (v8930 ^ v8924)
  t374 = (v8944 * v8843)
  t375 = (v8950 - v8946)
  t376 = extract<63:56>(v2059)
  t377 = extract<55:48>(v2059)
  t378 = extract<47:40>(v2059)
  t379 = extract<39:32>(v2059)
  t380 = extract<31:24>(v2059)
  t381 = extract<23:16>(v2059)
  t382 = extract<15:8>(v2059)
  t383 = extract<63:56>(v2050)
  t384 = extract<55:48>(v2050)
  t385 = extract<47:40>(v2050)
  t386 = extract<39:32>(v2050)
  t387 = extract<31:24>(v2050)
  t388 = extract<23:16>(v2050)
  t389 = extract<15:8>(v2050)
  t390 = extract<63:56>(v2056)
  t391 = extract<55:48>(v2056)
  t392 = extract<47:40>(v2056)
  t393 = extract<39:32>(v2056)
  t394 = extract<31:24>(v2056)
  t395 = extract<23:16>(v2056)
  t396 = extract<15:8>(v2056)
  t397 = extract<63:56>(v2048)
  t398 = extract<55:48>(v2048)
  t399 = extract<47:40>(v2048)
  t400 = extract<39:32>(v2048)
  t401 = extract<31:24>(v2048)
  t402 = extract<23:16>(v2048)
  t403 = extract<15:8>(v2048)
  t404 = extract<63:56>(v2049)
  t405 = extract<55:48>(v2049)
  t406 = extract<47:40>(v2049)
  t407 = extract<39:32>(v2049)
  t408 = extract<31:24>(v2049)
  t409 = extract<23:16>(v2049)
  t410 = extract<15:8>(v2049)
  t411 = extract<63:56>(v2055)
  t412 = extract<55:48>(v2055)
  t413 = extract<47:40>(v2055)
  t414 = extract<39:32>(v2055)
  t415 = extract<31:24>(v2055)
  t416 = extract<23:16>(v2055)
  t417 = extract<15:8>(v2055)
  t418 = extract<63:56>(v2054)
  t419 = extract<55:48>(v2054)
  t420 = extract<47:40>(v2054)
  t421 = extract<39:32>(v2054)
  t422 = extract<31:24>(v2054)
  t423 = extract<23:16>(v2054)
  t424 = extract<15:8>(v2054)
  t425 = extract<63:56>(v2051)
  t426 = extract<55:48>(v2051)
  t427 = extract<47:40>(v2051)
  t428 = extract<39:32>(v2051)
  t429 = extract<31:24>(v2051)
  t430 = extract<23:16>(v2051)
  t431 = extract<15:8>(v2051)
  t432 = extract<63:56>(v2247)
  t433 = extract<55:48>(v2247)
  t434 = extract<47:40>(v2247)
  t435 = extract<39:32>(v2247)
  t436 = extract<31:24>(v2247)
  t437 = extract<23:16>(v2247)
  t438 = extract<15:8>(v2247)
  t439 = extract<63:56>(v2058)
  t440 = extract<55:48>(v2058)
  t441 = extract<47:40>(v2058)
  t442 = extract<39:32>(v2058)
  t443 = extract<31:24>(v2058)
  t444 = extract<23:16>(v2058)
  t445 = extract<15:8>(v2058)
  t446 = extract<63:56>(v2053)
  t447 = extract<55:48>(v2053)
  t448 = extract<47:40>(v2053)
  t449 = extract<39:32>(v2053)
  t450 = extract<31:24>(v2053)
  t451 = extract<23:16>(v2053)
  t452 = extract<15:8>(v2053)
  t453 = extract<63:56>(v2057)
  t454 = extract<55:48>(v2057)
  t455 = extract<47:40>(v2057)
  t456 = extract<39:32>(v2057)
  t457 = extract<31:24>(v2057)
  t458 = extract<23:16>(v2057)
  t459 = extract<15:8>(v2057)
  t460 = (v2846 - v2837)
  t461 = extract<31:0>(v2857)
  t462 = (v2872 + zext<?>(v2866))
  t463 = extract<63:56>(v3022)
  t464 = extract<55:48>(v3022)
  t465 = extract<47:40>(v3022)
  t466 = extract<39:32>(v3022)
  t467 = extract<31:24>(v3022)
  t468 = extract<23:16>(v3022)
  t469 = extract<15:8>(v3022)
  t470 = extract<63:56>(v3054)
  t471 = extract<55:48>(v3054)
  t472 = extract<47:40>(v3054)
  t473 = extract<39:32>(v3054)
  t474 = extract<31:24>(v3054)
  t475 = extract<23:16>(v3054)
  t476 = extract<15:8>(v3054)
  t477 = extract<63:56>(v3080)
  t478 = extract<55:48>(v3080)
  t479 = extract<47:40>(v3080)
  t480 = extract<39:32>(v3080)
  t481 = extract<31:24>(v3080)
  t482 = extract<23:16>(v3080)
  t483 = extract<15:8>(v3080)
  t484 = extract<63:56>(v3093)
  t485 = extract<55:48>(v3093)
  t486 = extract<47:40>(v3093)
  t487 = extract<39:32>(v3093)
  t488 = extract<31:24>(v3093)
  t489 = extract<23:16>(v3093)
  t490 = extract<15:8>(v3093)
  t491 = extract<63:56>(v3106)
  t492 = extract<55:48>(v3106)
  t493 = extract<47:40>(v3106)
  t494 = extract<39:32>(v3106)
  t495 = extract<31:24>(v3106)
  t496 = extract<23:16>(v3106)
  t497 = extract<15:8>(v3106)
  t498 = extract<63:56>(v3119)
  t499 = extract<55:48>(v3119)
  t500 = extract<47:40>(v3119)
  t501 = extract<39:32>(v3119)
  t502 = extract<31:24>(v3119)
  t503 = extract<23:16>(v3119)
  t504 = extract<15:8>(v3119)
  t505 = extract<63:56>(v3132)
  t506 = extract<55:48>(v3132)
  t507 = extract<47:40>(v3132)
  t508 = extract<39:32>(v3132)
  t509 = extract<31:24>(v3132)
  t510 = extract<23:16>(v3132)
  t511 = extract<15:8>(v3132)
  t512 = extract<63:56>(v3145)
  t513 = extract<55:48>(v3145)
  t514 = extract<47:40>(v3145)
  t515 = extract<39:32>(v3145)
  t516 = extract<31:24>(v3145)
  t517 = extract<23:16>(v3145)
  t518 = extract<15:8>(v3145)
  t519 = extract<63:56>(v3158)
  t520 = extract<55:48>(v3158)
  t521 = extract<47:40>(v3158)
  t522 = extract<39:32>(v3158)
  t523 = extract<31:24>(v3158)
  t524 = extract<23:16>(v3158)
  t525 = extract<15:8>(v3158)
  t526 = extract<63:56>(v2855)
  t527 = extract<55:48>(v2855)
  t528 = extract<47:40>(v2855)
  t529 = extract<39:32>(v2855)
  t530 = extract<31:24>(v2855)
  t531 = extract<23:16>(v2855)
  t532 = extract<15:8>(v2855)
  t533 = (v3268 - v2837)
  t534 = (extract<31:0>(v2857) + zext<?>(v3277))
  t535 = (v4243 - v4250)
  t536 = extract<63:56>(v4267)
  t537 = extract<55:48>(v4267)
  t538 = extract<47:40>(v4267)
  t539 = extract<39:32>(v4267)
  t540 = extract<31:24>(v4267)
  t541 = extract<23:16>(v4267)
  t542 = extract<15:8>(v4267)
  t543 = (extract<31:0>(v4282) & extract<31:0>(v4188))
  t544 = extract<63:56>(v4336)
  t545 = extract<55:48>(v4336)
  t546 = extract<47:40>(v4336)
  t547 = extract<39:32>(v4336)
  t548 = extract<31:24>(v4335)
  t549 = extract<23:16>(v4335)
  t550 = extract<15:8>(v4335)
  t551 = extract<63:56>(v4365)
  t552 = extract<55:48>(v4365)
  t553 = extract<47:40>(v4365)
  t554 = extract<39:32>(v4365)
  t555 = extract<31:24>(v4365)
  t556 = extract<23:16>(v4365)
  t557 = extract<15:8>(v4365)
  t558 = extract<63:56>(v4557)
  t559 = extract<55:48>(v4557)
  t560 = extract<47:40>(v4557)
  t561 = extract<39:32>(v4557)
  t562 = extract<31:24>(v4557)
  t563 = extract<23:16>(v4557)
  t564 = extract<15:8>(v4557)
  t565 = (extract<31:0>(v5042) + zext<?>(v5051))
  t566 = ((v5196 == 0) ? 0x1 : 0x0)
  t567 = ((v5267 == 0) ? 0x1 : 0x0)
  t568 = (v5340 - v5347)
  t569 = ((v5355 == 0) ? 0x1 : 0x0)
  t570 = (((v5278 == 1) ? 0x1 : 0x0) & 0x1)
  t571 = zext<?>(v5365)
  t572 = (extract<31:0>(v5359) & v5366)
  t573 = extract<63:56>(v5370)
  t574 = extract<55:48>(v5370)
  t575 = extract<47:40>(v5370)
  t576 = extract<39:32>(v5370)
  t577 = extract<31:24>(v5369)
  t578 = extract<23:16>(v5369)
  t579 = extract<15:8>(v5369)
  t580 = extract<63:56>(v5486)
  t581 = extract<55:48>(v5486)
  t582 = extract<47:40>(v5486)
  t583 = extract<39:32>(v5486)
  t584 = extract<31:24>(v5486)
  t585 = extract<23:16>(v5486)
  t586 = extract<15:8>(v5486)
  t587 = extract<63:56>(v5505)
  t588 = extract<55:48>(v5505)
  t589 = extract<47:40>(v5505)
  t590 = extract<39:32>(v5505)
  t591 = extract<31:24>(v5505)
  t592 = extract<23:16>(v5505)
  t593 = extract<15:8>(v5505)
  t594 = extract<63:56>(v5529)
  t595 = extract<55:48>(v5529)
  t596 = extract<47:40>(v5529)
  t597 = extract<39:32>(v5529)
  t598 = extract<31:24>(v5529)
  t599 = extract<23:16>(v5529)
  t600 = extract<15:8>(v5529)
  t601 = -(extract<31:0>(v5584))
  t602 = extract<31:0>(v5584)
  t603 = -(v5595)
  t604 = (v5598 & 0x1fffff)
  t605 = (v5586 & 0x1fffff)
  t606 = (v5609 - v5617)
  t607 = (extract<31:0>(v5636) + extract<31:0>(v5657))
  t608 = -(v5676)
  t609 = (v5687 + extract<31:0>(v5674))
  t610 = (v5721 & 0x1fffff)
  t611 = (v5696 & 0x1fffff)
  t612 = (v5730 - v5738)
  t613 = extract<31:0>(v5674)
  t614 = (v5772 & 0x1fffff)
  t615 = extract<31:0>(v5795)
  t616 = (v5797 & extract<31:0>(v5674))
  t617 = (v5800 | extract<31:0>(v5770))
  t618 = extract<31:0>(v5839)
  t619 = (v5841 & extract<31:0>(v5657))
  t620 = (v5844 | extract<31:0>(v5837))
  t621 = (v5852 + extract<31:0>(v5748))
  t622 = -(v5860)
  t623 = (v5882 & 0x1fffff)
  t624 = (v5873 + v5808)
  t625 = (0x1fffff & v5899)
  t626 = extract<31:0>(v5950)
  t627 = (v5808 & 0x1fffff)
  t628 = (v5891 - v5908)
  t629 = ((((((v6039 == 1) ? 0x1 : 0x0) & (((v5835 == 0) ? 0x1 : 0x0) | (((v5835 == 1) ? 0x1 : 0x0) & ((v5655 == 0) ? 0x1 : 0x0)))) | ((v6039 == 0) ? 0x1 : 0x0)) ^ extract<7:0>(v5950)) ^ ((((~(v6005) & ~(v6009)) == 1) ? 0x1 : 0x0) | (((v5992 == 1) ? 0x1 : 0x0) & ((((~(v5764) & ~(v5768)) == 1) ? 0x1 : 0x0) | (((v5793 == 1) ? 0x1 : 0x0) & (((~(v5668) & ~(v5672)) == 1) ? 0x1 : 0x0))))))
  t630 = zext<?>(v6073)
  t631 = (v6196 - v6203)
  t632 = ((v6211 == 1) ? 0x1 : 0x0)
  t633 = (v6270 - v6277)
  t634 = extract<31:0>(v6213)
  t635 = (v6377 - v6384)
  t636 = extract<31:0>(v6401)
  t637 = ((v6399 == 1) ? 0x1 : 0x0)
  t638 = extract<63:56>(v6563)
  t639 = extract<55:48>(v6563)
  t640 = extract<47:40>(v6563)
  t641 = extract<39:32>(v6563)
  t642 = extract<31:24>(v6563)
  t643 = extract<23:16>(v6563)
  t644 = extract<15:8>(v6563)
  t645 = (((v5267 == 0) ? 0x1 : 0x0) | (((v5196 == 0) ? 0x1 : 0x0) | ((v5355 == 0) ? 0x1 : 0x0)))
  t646 = zext<?>(v6653)
  t647 = extract<63:56>(v6571)
  t648 = extract<55:48>(v6571)
  t649 = extract<47:40>(v6571)
  t650 = extract<39:32>(v6571)
  t651 = extract<31:24>(v6571)
  t652 = extract<23:16>(v6571)
  t653 = extract<15:8>(v6571)
  t654 = extract<63:56>(v6812)
  t655 = extract<55:48>(v6812)
  t656 = extract<47:40>(v6812)
  t657 = extract<39:32>(v6812)
  t658 = extract<31:24>(v6812)
  t659 = extract<23:16>(v6812)
  t660 = extract<15:8>(v6812)
  t661 = extract<63:56>(v6931)
  t662 = extract<55:48>(v6931)
  t663 = extract<47:40>(v6931)
  t664 = extract<39:32>(v6931)
  t665 = extract<31:24>(v6931)
  t666 = extract<23:16>(v6931)
  t667 = extract<15:8>(v6931)
  t668 = extract<63:56>(v7169)
  t669 = extract<55:48>(v7169)
  t670 = extract<47:40>(v7169)
  t671 = extract<39:32>(v7169)
  t672 = extract<31:24>(v7169)
  t673 = extract<23:16>(v7169)
  t674 = extract<15:8>(v7169)
  t675 = extract<63:56>(v7275)
  t676 = extract<55:48>(v7275)
  t677 = extract<47:40>(v7275)
  t678 = extract<39:32>(v7275)
  t679 = extract<31:24>(v7275)
  t680 = extract<23:16>(v7275)
  t681 = extract<15:8>(v7275)
  t682 = extract<63:56>(v7353)
  t683 = extract<55:48>(v7353)
  t684 = extract<47:40>(v7353)
  t685 = extract<39:32>(v7353)
  t686 = extract<31:24>(v7353)
  t687 = extract<23:16>(v7353)
  t688 = extract<15:8>(v7353)
  t689 = (v7424 - v7413)
  t690 = ((extract<31:0>(v7465) + extract<31:0>(v7458)) + zext<?>(v7474))
  t691 = (((v5196 == 0) ? 0x1 : 0x0) | (((v5267 == 0) ? 0x1 : 0x0) | ((v5355 == 0) ? 0x1 : 0x0)))
  t692 = zext<?>(v7686)
  t693 = extract<63:56>(v7580)
  t694 = extract<55:48>(v7580)
  t695 = extract<47:40>(v7580)
  t696 = extract<39:32>(v7580)
  t697 = extract<31:24>(v7580)
  t698 = extract<23:16>(v7580)
  t699 = extract<15:8>(v7580)
  t700 = extract<63:56>(v8075)
  t701 = extract<55:48>(v8075)
  t702 = extract<47:40>(v8075)
  t703 = extract<39:32>(v8075)
  t704 = extract<31:24>(v8075)
  t705 = extract<23:16>(v8075)
  t706 = extract<15:8>(v8075)
  t707 = extract<63:56>(v8288)
  t708 = extract<55:48>(v8288)
  t709 = extract<47:40>(v8288)
  t710 = extract<39:32>(v8288)
  t711 = extract<31:24>(v8288)
  t712 = extract<23:16>(v8288)
  t713 = extract<15:8>(v8288)
  t714 = extract<63:56>(v8361)
  t715 = extract<55:48>(v8361)
  t716 = extract<47:40>(v8361)
  t717 = extract<39:32>(v8361)
  t718 = extract<31:24>(v8361)
  t719 = extract<23:16>(v8361)
  t720 = extract<15:8>(v8361)
  t721 = extract<63:56>(v8380)
  t722 = extract<55:48>(v8380)
  t723 = extract<47:40>(v8380)
  t724 = extract<39:32>(v8380)
  t725 = extract<31:24>(v8380)
  t726 = extract<23:16>(v8380)
  t727 = extract<15:8>(v8380)
  t728 = extract<63:56>(v8659)
  t729 = extract<55:48>(v8659)
  t730 = extract<47:40>(v8659)
  t731 = extract<39:32>(v8659)
  t732 = extract<31:24>(v8659)
  t733 = extract<23:16>(v8659)
  t734 = extract<15:8>(v8659)
  t735 = extract<63:56>(v8663)
  t736 = extract<55:48>(v8663)
  t737 = extract<47:40>(v8663)
  t738 = extract<39:32>(v8663)
  t739 = extract<31:24>(v8663)
  t740 = extract<23:16>(v8663)
  t741 = extract<15:8>(v8663)
  t742 = extract<63:56>(v8671)
  t743 = extract<55:48>(v8671)
  t744 = extract<47:40>(v8671)
  t745 = extract<39:32>(v8671)
  t746 = extract<31:24>(v8671)
  t747 = extract<23:16>(v8671)
  t748 = extract<15:8>(v8671)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d108b8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180acd86d: mov rbp, rsp
    rbp = v2809;

    // 0x180acd877: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180acd886: mov rsi, rcx
    rsi = v2831;

    // 0x180acd889: and rsi, r11
    rsi = t1;

    // 0x180acd88c: lea rax, [rcx + 0x10]
    rax = t2;

    // 0x180acd890: and rax, r11
    rax = t3;

    // 0x180acd893: mov rdx, rcx
    rdx = v2831;

    // 0x180acd896: mov r15, rcx
    r15 = v2831;

    // 0x180acd899: shr rdx, 0x2a
    rdx = t4;

    // 0x180acd8a0: mov edi, edx
    rdi = t5;

    // 0x180acd8a2: adc edi, 0
    rdi = t6;

    // 0x180acd8a5: shl rdi, 0x2a
    rdi = t7;

    // 0x180acd8a9: or rdi, rax
    rdi = t8;

    // 0x180acd8ac: mov r10, qword ptr [r12 + 0x1b0]
    r10 = v2770;

    // 0x180acd90a: mov r8, rbx
    r8 = v2997;

    // 0x180acd90d: sub r8, rdi
    r8 = t9;

    // 0x180acd921: add r9, qword ptr [r12 + 0x178]
    r9 = t10;

    // 0x180acd930: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x180acd93b: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180acd947: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x180acd953: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180acd95f: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180acd96e: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180acd97d: mov r10, qword ptr [r12 + 0xb8]
    r10 = v2054;

    // 0x180acd98c: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180acd998: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180acd9a7: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180acd9d4: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180acd9fa: mov r9, qword ptr [r12 + 0x198]
    r9 = v2729;

    // 0x180acda09: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2742;

    // 0x180acda18: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v2755;

    // 0x180acda2d: lea rdi, [r15 + 0x20]
    rdi = t11;

    // 0x180acda31: and rdi, r11
    rdi = t12;

    // 0x180acda37: adc edx, 0
    rdx = t13;

    // 0x180acda3a: shl rdx, 0x2a
    rdx = t14;

    // 0x180acda3e: or rdx, rdi
    rdx = t15;

    // 0x180acda41: mov rsi, rbx
    rsi = v2997;

    // 0x180acda44: sub rsi, rdx
    rsi = t16;

    // 0x180acda50: mov rdx, rax
    rdx = v3197;

    // 0x180acda5d: mov rdi, rax
    rdi = v3197;

    // 0x180acda70: or rdx, rsi
    rdx = v3333;

    // 0x180acda73: mov rsi, rbx
    rsi = v2997;

    // 0x180acda93: mov r13, rdi
    r13 = v3342;

    // 0x180acdaa1: or rsi, rdx
    rsi = v3427;

    // 0x180acdaa4: mov rdi, rbx
    rdi = v2997;

    // 0x180acdaae: mov r8, rbx
    r8 = v2997;

    // 0x180acdab1: sub r8, r10
    r8 = t17;

    // 0x180acdad0: or r13, r9
    r13 = v3509;

    // 0x180acdad3: mov rsi, rbx
    rsi = v2997;

    // 0x180acdadd: sub rbx, r15
    rbx = t18;

    // 0x180acdaf2: mov r9, r14
    r9 = v3251;

    // 0x180acdafc: mov rcx, r9
    rcx = v3613;

    // 0x180acdb03: mov r15, r9
    r15 = v3613;

    // 0x180acdb17: mov rbx, r14
    rbx = v3251;

    // 0x180acdb21: mov rcx, rbx
    rcx = v3653;

    // 0x180acdb28: mov r10, rbx
    r10 = v3653;

    // 0x180acdb4a: mov r11, r14
    r11 = v3251;

    // 0x180acdb54: mov rcx, r11
    rcx = v3715;

    // 0x180acdb5b: mov rdi, r11
    rdi = v3715;

    // 0x180acdb79: mov r11, r14
    r11 = v3251;

    // 0x180acdb8a: mov rcx, r11
    rcx = v3784;

    // 0x180acdb91: mov rbx, r11
    rbx = v3784;

    // 0x180acdbe9: mov rbx, r14
    rbx = v3251;

    // 0x180acdbf3: mov rcx, rbx
    rcx = v3904;

    // 0x180acdbfa: mov r14, rbx
    r14 = v3904;

    // 0x180acdc36: mov rax, qword ptr [rbp - 0x98]
    rax = v3158;

    // 0x180acdc3d: mov r11, rax
    r11 = v3985;

    // 0x180acdc40: xor r11, rdi
    r11 = t19;

    // 0x180acdc43: imul r11, rdi
    r11 = t20;

    // 0x180acdc47: mov rcx, r11
    rcx = v3996;

    // 0x180acdc4a: shr rcx, 0x3c
    rcx = t21;

    // 0x180acdc4e: mov r10, r11
    r10 = v3996;

    // 0x180acdc51: shr r10, 0x20
    r10 = t22;

    // 0x180acdc55: shr r10, cl
    r10 = t23;

    // 0x180acdc62: mov r14, rax
    r14 = v3985;

    // 0x180acdc65: xor r14, rbx
    r14 = t24;

    // 0x180acdc68: imul r14, rbx
    r14 = t25;

    // 0x180acdc6c: mov rcx, r14
    rcx = v4036;

    // 0x180acdc6f: shr rcx, 0x3c
    rcx = t26;

    // 0x180acdc73: mov r15, r14
    r15 = v4036;

    // 0x180acdc76: shr r15, 0x20
    r15 = t27;

    // 0x180acdc7a: shr r15, cl
    r15 = t28;

    // 0x180acdc7d: xor r10, r11
    r10 = t29;

    // 0x180acdc80: imul r10, rdi
    r10 = t30;

    // 0x180acdc84: xor r15, r14
    r15 = t31;

    // 0x180acdc87: imul r15, rbx
    r15 = t32;

    // 0x180acdc8b: xor r15, r10
    r15 = t33;

    // 0x180acdc98: xor r11, r15
    r11 = t34;

    // 0x180acdca5: mov rbx, rax
    rbx = v3985;

    // 0x180acdca8: xor rbx, rdi
    rbx = t35;

    // 0x180acdcab: imul rbx, rdi
    rbx = t36;

    // 0x180acdcaf: mov rcx, rbx
    rcx = v4114;

    // 0x180acdcb2: shr rcx, 0x3c
    rcx = t37;

    // 0x180acdcb6: mov r14, rbx
    r14 = v4114;

    // 0x180acdcb9: shr r14, 0x20
    r14 = t38;

    // 0x180acdcbd: shr r14, cl
    r14 = t39;

    // 0x180acdcc0: xor r14, rbx
    r14 = t40;

    // 0x180acdcc3: imul r14, rdi
    r14 = t41;

    // 0x180acdcc7: xor r14, r10
    r14 = t42;

    // 0x180acdcd4: xor rcx, r14
    rcx = t43;

    // 0x180acdcdd: or rcx, r11
    rcx = t44;

    // 0x180acdce0: sete dil
    rdi = t45;

    // 0x180acdcee: mov rbx, rax
    rbx = v3985;

    // 0x180acdcf1: mov rdx, rax
    rdx = v3985;

    // 0x180acdcf4: xor rbx, r11
    rbx = t46;

    // 0x180acdcf7: imul rbx, r11
    rbx = t47;

    // 0x180acdcfb: mov rcx, rbx
    rcx = v4203;

    // 0x180acdcfe: shr rcx, 0x3c
    rcx = t48;

    // 0x180acdd02: mov r14, rbx
    r14 = v4203;

    // 0x180acdd05: shr r14, 0x20
    r14 = t49;

    // 0x180acdd09: shr r14, cl
    r14 = t50;

    // 0x180acdd0c: xor r14, rbx
    r14 = t51;

    // 0x180acdd0f: imul r14, r11
    r14 = t52;

    // 0x180acdd13: xor r14, r10
    r14 = t53;

    // 0x180acdd25: mov r14, qword ptr [rbp - 0x88]
    r14 = v3119;

    // 0x180acdd2c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3197;

    // 0x180acdd34: sete al
    rax = t54;

    // 0x180acdd41: mov r11, rdx
    r11 = v4194;

    // 0x180acdd44: xor r11, r8
    r11 = t55;

    // 0x180acdd47: imul r11, r8
    r11 = t56;

    // 0x180acdd4b: mov rcx, r11
    rcx = v4295;

    // 0x180acdd4e: shr rcx, 0x3c
    rcx = t57;

    // 0x180acdd52: mov rbx, r11
    rbx = v4295;

    // 0x180acdd55: shr rbx, 0x20
    rbx = t58;

    // 0x180acdd59: shr rbx, cl
    rbx = t59;

    // 0x180acdd60: and eax, edi
    rax = t60;

    // 0x180acdd69: xor rbx, r11
    rbx = t61;

    // 0x180acdd6c: imul rbx, r8
    rbx = t62;

    // 0x180acdd70: xor rbx, r10
    rbx = t63;

    // 0x180acdd7a: mov rcx, rbx
    rcx = v4365;

    // 0x180acdd7d: sub rcx, r9
    rcx = v4383;

    // 0x180acdd8a: add rdx, rcx
    rdx = t64;

    // 0x180acdd8d: imul rdx, rax
    rdx = t65;

    // 0x180acdd91: add rdx, r9
    rdx = v4403;

    // 0x180acdd94: mov rax, qword ptr [rbp - 0x90]
    rax = v2855;

    // 0x180acdd9b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3587;

    // 0x180acdd9f: mov r13, qword ptr [rcx + rax]
    r13 = v4269;

    // 0x180acddad: mov rdi, r13
    rdi = v4419;

    // 0x180acddb0: xor rdi, rsi
    rdi = v4421;

    // 0x180acddb7: mov rcx, rdi
    rcx = v4432;

    // 0x180acddbe: mov rax, rdi
    rax = v4432;

    // 0x180acddd2: mov r9, r13
    r9 = v4419;

    // 0x180acddd5: xor r9, r8
    r9 = v4461;

    // 0x180acdddc: mov rcx, r9
    rcx = v4472;

    // 0x180acdde3: mov r10, r9
    r10 = v4472;

    // 0x180acddfb: mov r11, qword ptr [rbp - 0x48]
    r11 = v2898;

    // 0x180acde17: sub r14, rdx
    r14 = t66;

    // 0x180acde1a: imul r14, rcx
    r14 = v4549;

    // 0x180acde3f: sete bl
    rbx = t67;

    // 0x180acde4f: mov rdi, r13
    rdi = v4419;

    // 0x180acde52: xor rdi, rsi
    rdi = v4615;

    // 0x180acde59: mov rcx, rdi
    rcx = v4626;

    // 0x180acde60: mov r8, rdi
    r8 = v4626;

    // 0x180acdea4: mov rdi, r13
    rdi = v4419;

    // 0x180acdea7: xor rdi, rsi
    rdi = v4721;

    // 0x180acdeae: mov rcx, rdi
    rcx = v4732;

    // 0x180acdeb5: mov r8, rdi
    r8 = v4732;

    // 0x180acdec6: and bl, r15b
    rbx = t67;

    // 0x180acdec9: and bl, r9b
    rbx = t67;

    // 0x180acdf02: mov rdi, r13
    rdi = v4419;

    // 0x180acdf05: xor rdi, rsi
    rdi = v4843;

    // 0x180acdf0c: mov rcx, rdi
    rcx = v4854;

    // 0x180acdf13: mov r8, rdi
    r8 = v4854;

    // 0x180acdf2e: mov rax, r8
    rax = v4894;

    // 0x180acdf31: sub rax, rdx
    rax = t68;

    // 0x180acdf34: sub rax, r14
    rax = t69;

    // 0x180acdf41: add rsi, rax
    rsi = t70;

    // 0x180acdf51: mov r14, r11
    r14 = v4523;

    // 0x180acdf7d: mov rax, r13
    rax = v4419;

    // 0x180acdf8d: mov r11, qword ptr [rbp - 0x50]
    r11 = v3132;

    // 0x180acdf91: imul r12, r11
    r12 = t71;

    // 0x180acdf95: lea rcx, [r12 + r13]
    rcx = v5020;

    // 0x180acdf99: and rcx, rdi
    rcx = t72;

    // 0x180acdf9c: mov rdi, r13
    rdi = v4419;

    // 0x180acdfa3: shr r12, 0x2a
    r12 = t73;

    // 0x180acdfaa: adc r12d, edi
    r12 = t74;

    // 0x180acdfad: shl r12, 0x2a
    r12 = t75;

    // 0x180acdfb1: or r12, rcx
    r12 = t76;

    // 0x180acdfbe: mov rdi, r12
    rdi = v5073;

    // 0x180acdfc1: xor rdi, rax
    rdi = t77;

    // 0x180acdfc4: imul rdi, rax
    rdi = t78;

    // 0x180acdfc8: mov rcx, rdi
    rcx = v5091;

    // 0x180acdfcb: shr rcx, 0x3c
    rcx = t79;

    // 0x180acdfcf: mov r8, rdi
    r8 = v5091;

    // 0x180acdfd2: shr r8, 0x20
    r8 = t80;

    // 0x180acdfd6: shr r8, cl
    r8 = t81;

    // 0x180acdfe3: mov r10, r12
    r10 = v5073;

    // 0x180acdfe6: xor r10, r9
    r10 = t82;

    // 0x180acdfe9: imul r10, r9
    r10 = t83;

    // 0x180acdfed: mov rcx, r10
    rcx = v5131;

    // 0x180acdff0: shr rcx, 0x3c
    rcx = t84;

    // 0x180acdff4: mov rbx, r10
    rbx = v5131;

    // 0x180acdff7: shr rbx, 0x20
    rbx = t85;

    // 0x180acdffb: shr rbx, cl
    rbx = t86;

    // 0x180acdffe: xor r8, rdi
    r8 = t87;

    // 0x180ace001: imul r8, rax
    r8 = t88;

    // 0x180ace005: xor rbx, r10
    rbx = t89;

    // 0x180ace008: imul rbx, r9
    rbx = t90;

    // 0x180ace00c: xor rbx, r8
    rbx = t91;

    // 0x180ace019: xor rax, rbx
    rax = t92;

    // 0x180ace02a: mov r9, r12
    r9 = v5073;

    // 0x180ace02d: xor r9, rdi
    r9 = t93;

    // 0x180ace030: imul r9, rdi
    r9 = t94;

    // 0x180ace034: mov rcx, r9
    rcx = v5213;

    // 0x180ace037: shr rcx, 0x3c
    rcx = t95;

    // 0x180ace03b: mov r10, r9
    r10 = v5213;

    // 0x180ace03e: shr r10, 0x20
    r10 = t96;

    // 0x180ace042: shr r10, cl
    r10 = t97;

    // 0x180ace045: xor r10, r9
    r10 = t98;

    // 0x180ace048: imul r10, rdi
    r10 = t99;

    // 0x180ace04c: xor r10, r8
    r10 = t100;

    // 0x180ace059: xor rcx, r10
    rcx = t101;

    // 0x180ace060: or rcx, rax
    rcx = t102;

    // 0x180ace063: sete al
    rax = t103;

    // 0x180ace070: mov r9, r12
    r9 = v5073;

    // 0x180ace073: xor r9, rdi
    r9 = t104;

    // 0x180ace076: imul r9, rdi
    r9 = t105;

    // 0x180ace07a: mov rcx, r9
    rcx = v5293;

    // 0x180ace07d: shr rcx, 0x3c
    rcx = t106;

    // 0x180ace081: mov r10, r9
    r10 = v5293;

    // 0x180ace084: shr r10, 0x20
    r10 = t107;

    // 0x180ace088: shr r10, cl
    r10 = t108;

    // 0x180ace08b: xor r10, r9
    r10 = t109;

    // 0x180ace08e: imul r10, rdi
    r10 = t110;

    // 0x180ace092: and al, r15b
    rax = t111;

    // 0x180ace095: xor r10, r8
    r10 = t112;

    // 0x180ace0aa: sete cl
    rcx = t113;

    // 0x180ace0b1: movzx eax, al
    rax = t114;

    // 0x180ace0b4: and ecx, eax
    rcx = t115;

    // 0x180ace0b6: mov r10, rcx
    r10 = v5370;

    // 0x180ace0c7: mov rdi, r12
    rdi = v5073;

    // 0x180ace0ca: xor rdi, rax
    rdi = t116;

    // 0x180ace0cd: imul rdi, rax
    rdi = t117;

    // 0x180ace0d1: mov rcx, rdi
    rcx = v5401;

    // 0x180ace0d4: shr rcx, 0x3c
    rcx = t118;

    // 0x180ace0d8: mov r9, rdi
    r9 = v5401;

    // 0x180ace0db: shr r9, 0x20
    r9 = t119;

    // 0x180ace0df: shr r9, cl
    r9 = t120;

    // 0x180ace0e2: xor r9, rdi
    r9 = t121;

    // 0x180ace0e5: imul r9, rax
    r9 = t122;

    // 0x180ace0e9: xor r9, r8
    r9 = t123;

    // 0x180ace0ec: mov rax, qword ptr [rbp - 0x18]
    rax = v4557;

    // 0x180ace0f0: add rax, rdx
    rax = t124;

    // 0x180ace0f3: sub r9, rax
    r9 = t125;

    // 0x180ace0f6: sub r9, rsi
    r9 = v5458;

    // 0x180ace103: add rdx, r9
    rdx = t126;

    // 0x180ace106: mov rcx, rax
    rcx = v5450;

    // 0x180ace109: add rcx, rsi
    rcx = v5484;

    // 0x180ace110: imul rdx, r10
    rdx = t127;

    // 0x180ace121: lea rsi, [rcx + rdx]
    rsi = t128;

    // 0x180ace133: sub rcx, rsi
    rcx = t129;

    // 0x180ace148: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3197;

    // 0x180ace14e: mov rax, r11
    rax = v5018;

    // 0x180ace151: sub esi, eax
    rsi = t130;

    // 0x180ace153: mov ecx, eax
    rcx = t131;

    // 0x180ace155: neg ecx
    rcx = t132;

    // 0x180ace15d: and ecx, r9d
    rcx = t133;

    // 0x180ace160: and esi, r9d
    rsi = t134;

    // 0x180ace163: mov rax, rdx
    rax = v5580;

    // 0x180ace16a: mov r13, r11
    r13 = v5018;

    // 0x180ace16d: shr r13, 0x15
    r13 = t135;

    // 0x180ace176: setne r14b
    r14 = t136;

    // 0x180ace17f: seta r10b
    r10 = t137;

    // 0x180ace183: add r13d, r14d
    r13 = t138;

    // 0x180ace188: sub ecx, r13d
    rcx = t139;

    // 0x180ace18b: add ecx, r10d
    rcx = t140;

    // 0x180ace18e: mov edx, ecx
    rdx = t140;

    // 0x180ace190: shl rcx, 0x15
    rcx = t141;

    // 0x180ace194: or rsi, rcx
    rsi = t142;

    // 0x180ace197: neg r13d
    r13 = t143;

    // 0x180ace19a: and r13d, r9d
    r13 = t144;

    // 0x180ace19d: and edx, r9d
    rdx = t145;

    // 0x180ace1a0: mov rcx, r11
    rcx = v5018;

    // 0x180ace1a3: shr rcx, 0x2a
    rcx = t146;

    // 0x180ace1ad: seta r8b
    r8 = t147;

    // 0x180ace1b1: add eax, r10d
    rax = t148;

    // 0x180ace1bb: sete dil
    rdi = t149;

    // 0x180ace1bf: mov edx, edi
    rdx = t150;

    // 0x180ace1c1: and edx, r10d
    rdx = t151;

    // 0x180ace1c4: or edx, r8d
    rdx = t152;

    // 0x180ace1cf: setne r15b
    r15 = t153;

    // 0x180ace1d3: sete bl
    rbx = t154;

    // 0x180ace1d6: mov r13d, ebx
    r13 = t155;

    // 0x180ace1d9: and r13d, r14d
    r13 = t156;

    // 0x180ace1dc: or r13d, r15d
    r13 = t157;

    // 0x180ace1df: add r13d, ecx
    r13 = t158;

    // 0x180ace1e2: mov r11, qword ptr [rbp - 0x40]
    r11 = v3342;

    // 0x180ace1e9: sub ecx, r13d
    rcx = t159;

    // 0x180ace1ec: neg r13d
    r13 = t160;

    // 0x180ace1ef: and r13d, r9d
    r13 = t161;

    // 0x180ace1f2: add ecx, edx
    rcx = t162;

    // 0x180ace1f4: and r9d, ecx
    r9 = t163;

    // 0x180ace1f7: shl rcx, 0x2a
    rcx = t164;

    // 0x180ace205: and rsi, rax
    rsi = t165;

    // 0x180ace208: or rsi, rcx
    rsi = t166;

    // 0x180ace20b: mov rax, qword ptr [rbp - 0x30]
    rax = v3197;

    // 0x180ace213: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3132;

    // 0x180ace217: shr rcx, 0x3f
    rcx = t167;

    // 0x180ace21b: xor ecx, eax
    rcx = t168;

    // 0x180ace21d: and dil, r10b
    rdi = t169;

    // 0x180ace220: or r8b, dil
    r8 = t170;

    // 0x180ace223: add edx, r11d
    rdx = t152;

    // 0x180ace22c: sete al
    rax = t171;

    // 0x180ace22f: and al, r8b
    rax = t172;

    // 0x180ace235: seta dl
    rdx = t173;

    // 0x180ace238: and bl, r14b
    rbx = t174;

    // 0x180ace23b: or r15b, bl
    r15 = t175;

    // 0x180ace23e: or dl, al
    rdx = t176;

    // 0x180ace243: setne al
    rax = t177;

    // 0x180ace246: sete bl
    rbx = t178;

    // 0x180ace249: and bl, r15b
    rbx = t179;

    // 0x180ace24c: or bl, al
    rbx = t180;

    // 0x180ace24e: xor bl, cl
    rbx = t181;

    // 0x180ace250: xor bl, dl
    rbx = t182;

    // 0x180ace252: movzx eax, bl
    rax = t183;

    // 0x180ace255: shl rax, 0x3f
    rax = t184;

    // 0x180ace259: btr rsi, 0x3f
    rsi = t185;

    // 0x180ace25e: or rsi, rax
    rsi = t186;

    // 0x180ace26b: mov rdi, rsi
    rdi = v6087;

    // 0x180ace26e: xor rdi, rdx
    rdi = t187;

    // 0x180ace271: imul rdi, rdx
    rdi = t188;

    // 0x180ace275: mov rcx, rdi
    rcx = v6105;

    // 0x180ace278: shr rcx, 0x3c
    rcx = t189;

    // 0x180ace27c: mov rax, rdi
    rax = v6105;

    // 0x180ace27f: shr rax, 0x20
    rax = t190;

    // 0x180ace283: shr rax, cl
    rax = t191;

    // 0x180ace290: mov r9, rsi
    r9 = v6087;

    // 0x180ace293: xor r9, r8
    r9 = t192;

    // 0x180ace296: imul r9, r8
    r9 = t193;

    // 0x180ace29a: mov rcx, r9
    rcx = v6145;

    // 0x180ace29d: shr rcx, 0x3c
    rcx = t194;

    // 0x180ace2a1: mov r10, r9
    r10 = v6145;

    // 0x180ace2a4: shr r10, 0x20
    r10 = t195;

    // 0x180ace2a8: shr r10, cl
    r10 = t196;

    // 0x180ace2ab: xor rax, rdi
    rax = t197;

    // 0x180ace2ae: imul rax, rdx
    rax = t198;

    // 0x180ace2b2: xor r10, r9
    r10 = t199;

    // 0x180ace2b5: imul r10, r8
    r10 = t200;

    // 0x180ace2b9: xor r10, rax
    r10 = t201;

    // 0x180ace2c9: sete bl
    rbx = t202;

    // 0x180ace2d9: mov rdi, rsi
    rdi = v6087;

    // 0x180ace2dc: xor rdi, rdx
    rdi = t203;

    // 0x180ace2df: imul rdi, rdx
    rdi = t204;

    // 0x180ace2e3: mov rcx, rdi
    rcx = v6230;

    // 0x180ace2e6: shr rcx, 0x3c
    rcx = t205;

    // 0x180ace2ea: mov r9, rdi
    r9 = v6230;

    // 0x180ace2ed: shr r9, 0x20
    r9 = t206;

    // 0x180ace2f1: shr r9, cl
    r9 = t207;

    // 0x180ace2f4: xor r9, rdi
    r9 = t208;

    // 0x180ace2f7: imul r9, rdx
    r9 = t209;

    // 0x180ace2fb: xor r9, rax
    r9 = t210;

    // 0x180ace30d: sete dl
    rdx = t211;

    // 0x180ace310: mov r8, rdx
    r8 = v6294;

    // 0x180ace324: mov rdi, rsi
    rdi = v6087;

    // 0x180ace327: xor rdi, rdx
    rdi = t212;

    // 0x180ace32a: imul rdi, rdx
    rdi = t213;

    // 0x180ace32e: mov rcx, rdi
    rcx = v6320;

    // 0x180ace331: shr rcx, 0x3c
    rcx = t214;

    // 0x180ace335: mov r9, rdi
    r9 = v6320;

    // 0x180ace338: shr r9, 0x20
    r9 = t215;

    // 0x180ace33c: shr r9, cl
    r9 = t216;

    // 0x180ace33f: xor r9, rdi
    r9 = t217;

    // 0x180ace342: imul r9, rdx
    r9 = t218;

    // 0x180ace346: mov edx, ebx
    rdx = t219;

    // 0x180ace348: and dl, r8b
    rdx = t220;

    // 0x180ace34b: and dl, byte ptr [rbp - 0xc]
    rdx = t221;

    // 0x180ace34e: xor r9, rax
    r9 = t222;

    // 0x180ace360: sete dil
    rdi = t223;

    // 0x180ace364: mov ebx, edi
    rbx = t224;

    // 0x180ace373: xor rsi, rdi
    rsi = t225;

    // 0x180ace376: imul rsi, rdi
    rsi = t226;

    // 0x180ace37a: mov rcx, rsi
    rcx = v6422;

    // 0x180ace37d: shr rcx, 0x3c
    rcx = t227;

    // 0x180ace381: mov r13, rsi
    r13 = v6422;

    // 0x180ace384: shr r13, 0x20
    r13 = t228;

    // 0x180ace388: shr r13, cl
    r13 = t229;

    // 0x180ace38b: xor r13, rsi
    r13 = t230;

    // 0x180ace38e: imul r13, rdi
    r13 = t231;

    // 0x180ace392: xor r13, rax
    r13 = t232;

    // 0x180ace395: mov rax, r13
    rax = v6462;

    // 0x180ace398: sub rax, qword ptr [rbp - 0x18]
    rax = t233;

    // 0x180ace39c: sub rax, qword ptr [rbp - 0xc8]
    rax = t234;

    // 0x180ace3a3: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5565;

    // 0x180ace3aa: sub rax, rsi
    rax = v6479;

    // 0x180ace3b7: add rcx, rax
    rcx = t235;

    // 0x180ace3ba: mov rax, qword ptr [rbp - 0x38]
    rax = v5529;

    // 0x180ace3be: add rax, qword ptr [rbp - 0xb8]
    rax = t236;

    // 0x180ace3c5: add rax, rsi
    rax = v6509;

    // 0x180ace3c8: mov rsi, rax
    rsi = v6517;

    // 0x180ace3d5: add rax, rsi
    rax = t237;

    // 0x180ace3e1: mov r9, rdx
    r9 = v6539;

    // 0x180ace3e8: add rax, rcx
    rax = v6529;

    // 0x180ace3eb: mov rsi, rax
    rsi = v6563;

    // 0x180ace3f2: mov al, byte ptr [rbp - 3]
    rax = t238;

    // 0x180ace3f5: or al, byte ptr [rbp - 1]
    rax = t239;

    // 0x180ace3f8: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2975;

    // 0x180ace3fe: or cl, byte ptr [rbp - 2]
    rcx = t240;

    // 0x180ace401: or cl, al
    rcx = t241;

    // 0x180ace403: mov r11, qword ptr [rbp - 0x48]
    r11 = v2898;

    // 0x180ace41a: mov r14, qword ptr [rbp - 0x78]
    r14 = v4974;

    // 0x180ace41e: or r8, r14
    r8 = v6644;

    // 0x180ace421: movzx eax, cl
    rax = t242;

    // 0x180ace42a: mov rax, qword ptr [rbp - 0x90]
    rax = v2855;

    // 0x180ace431: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4419;

    // 0x180ace438: sub rax, rcx
    rax = v6666;

    // 0x180ace43b: or r9, qword ptr [rbp - 0x20]
    r9 = v5552;

    // 0x180ace43f: or r10, r9
    r10 = v6678;

    // 0x180ace446: add rax, rcx
    rax = v6668;

    // 0x180ace449: mov r15, qword ptr [rbp - 0xe0]
    r15 = v2673;

    // 0x180ace461: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3054;

    // 0x180ace468: imul rax, rcx
    rax = t243;

    // 0x180ace46c: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3225;

    // 0x180ace473: sub rcx, rsi
    rcx = t244;

    // 0x180ace476: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4336;

    // 0x180ace47d: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4529;

    // 0x180ace481: or rdx, rbx
    rdx = t245;

    // 0x180ace484: or rdx, qword ptr [rbp - 0xb0]
    rdx = v6750;

    // 0x180ace48b: or rdx, r14
    rdx = v6757;

    // 0x180ace48e: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5370;

    // 0x180ace492: or rdx, rdi
    rdx = t246;

    // 0x180ace495: imul rdx, rcx
    rdx = t247;

    // 0x180ace499: sub rax, rsi
    rax = t248;

    // 0x180ace49c: sub rax, rdx
    rax = t249;

    // 0x180ace49f: add rdx, rsi
    rdx = t250;

    // 0x180ace4a6: add rax, rdx
    rax = v6800;

    // 0x180ace4ad: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3106;

    // 0x180ace4b4: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3080;

    // 0x180ace4bb: sub rsi, rdx
    rsi = t251;

    // 0x180ace4be: mov rax, rbx
    rax = v6748;

    // 0x180ace4c1: imul rax, rsi
    rax = v6835;

    // 0x180ace4cf: imul rcx, rdx
    rcx = t252;

    // 0x180ace4d3: sub rcx, rax
    rcx = t253;

    // 0x180ace4da: add rcx, rax
    rcx = v6845;

    // 0x180ace4e7: imul rax, rdx
    rax = t254;

    // 0x180ace4eb: add rdx, rcx
    rdx = t255;

    // 0x180ace4ee: sub rsi, rcx
    rsi = t256;

    // 0x180ace4f1: sub rax, rcx
    rax = t257;

    // 0x180ace4f4: mov rcx, rsi
    rcx = v6889;

    // 0x180ace4f7: imul rcx, rdi
    rcx = t258;

    // 0x180ace4fb: add rdx, rcx
    rdx = t259;

    // 0x180ace4fe: sub rax, rcx
    rax = t260;

    // 0x180ace505: add rax, rdx
    rax = v6911;

    // 0x180ace519: mov rax, qword ptr [rbp - 0x120]
    rax = v3093;

    // 0x180ace520: sub rax, rdx
    rax = t261;

    // 0x180ace52d: add r14, rax
    r14 = t262;

    // 0x180ace53a: mov r11, r12
    r11 = v5073;

    // 0x180ace53d: xor r11, rsi
    r11 = t263;

    // 0x180ace540: imul r11, rsi
    r11 = t264;

    // 0x180ace544: mov rcx, r11
    rcx = v6990;

    // 0x180ace547: shr rcx, 0x3c
    rcx = t265;

    // 0x180ace54b: mov rax, r11
    rax = v6990;

    // 0x180ace54e: shr rax, 0x20
    rax = t266;

    // 0x180ace552: shr rax, cl
    rax = t267;

    // 0x180ace555: xor rax, r11
    rax = t268;

    // 0x180ace562: xor r12, r11
    r12 = t269;

    // 0x180ace565: imul r12, r11
    r12 = t270;

    // 0x180ace569: mov rcx, r12
    rcx = v7035;

    // 0x180ace56c: shr rcx, 0x3c
    rcx = t271;

    // 0x180ace570: mov rbx, r12
    rbx = v7035;

    // 0x180ace573: shr rbx, 0x20
    rbx = t272;

    // 0x180ace577: shr rbx, cl
    rbx = t273;

    // 0x180ace57a: imul rax, rsi
    rax = t274;

    // 0x180ace57e: xor rbx, r12
    rbx = t275;

    // 0x180ace581: imul rbx, r11
    rbx = t276;

    // 0x180ace585: xor rbx, rax
    rbx = t277;

    // 0x180ace588: mov rax, r8
    rax = v6646;

    // 0x180ace599: xor rcx, rbx
    rcx = t278;

    // 0x180ace59c: add rdx, rax
    rdx = v6952;

    // 0x180ace59f: sub rcx, rdx
    rcx = t279;

    // 0x180ace5ac: add rsi, rcx
    rsi = t280;

    // 0x180ace5af: sub r14, rax
    r14 = v6971;

    // 0x180ace5b2: imul rsi, rdi
    rsi = t281;

    // 0x180ace5b6: sub r14, rsi
    r14 = t282;

    // 0x180ace5b9: add rsi, rdx
    rsi = t283;

    // 0x180ace5c6: add rax, rsi
    rax = t284;

    // 0x180ace5cd: add rax, r14
    rax = v7157;

    // 0x180ace5e1: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3119;

    // 0x180ace5e8: imul rax, rcx
    rax = t285;

    // 0x180ace5ec: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3197;

    // 0x180ace5f0: sub rcx, rsi
    rcx = v7190;

    // 0x180ace5f3: mov rdx, rdi
    rdx = v6771;

    // 0x180ace5f6: or rdx, r8
    rdx = v7206;

    // 0x180ace5f9: imul rdx, rcx
    rdx = t286;

    // 0x180ace5fd: sub rax, rsi
    rax = v7192;

    // 0x180ace600: sub rax, rdx
    rax = t287;

    // 0x180ace603: sub rcx, rdx
    rcx = t288;

    // 0x180ace606: add rdx, rsi
    rdx = v7215;

    // 0x180ace60e: add rdx, rax
    rdx = v7243;

    // 0x180ace611: sub rcx, rax
    rcx = v7235;

    // 0x180ace619: add rcx, rdx
    rcx = v7255;

    // 0x180ace623: mov rax, qword ptr [rbp - 0xe8]
    rax = v4819;

    // 0x180ace62a: or rax, qword ptr [rbp - 0x58]
    rax = v7294;

    // 0x180ace62e: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4697;

    // 0x180ace638: mov rax, qword ptr [rbp - 0xf8]
    rax = v4596;

    // 0x180ace642: or rax, rdi
    rax = t289;

    // 0x180ace645: or rax, r9
    rax = v7321;

    // 0x180ace648: mov rcx, rax
    rcx = v7328;

    // 0x180ace655: imul rax, rcx
    rax = t290;

    // 0x180ace663: add rcx, rax
    rcx = t291;

    // 0x180ace666: imul rcx, qword ptr [rbp - 0x50]
    rcx = t292;

    // 0x180ace672: mov r12, qword ptr [rbp - 0x130]
    r12 = v3145;

    // 0x180ace679: sub r12, rsi
    r12 = v7368;

    // 0x180ace680: add r12, rsi
    r12 = v7196;

    // 0x180ace68d: xor rax, rbx
    rax = t293;

    // 0x180ace69a: add rcx, rax
    rcx = t294;

    // 0x180ace69d: mov rdx, rcx
    rdx = v7401;

    // 0x180ace6aa: and rdx, rax
    rdx = t295;

    // 0x180ace6ad: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3158;

    // 0x180ace6b4: lea rsi, [rcx + rbx]
    rsi = t296;

    // 0x180ace6b8: and rsi, rax
    rsi = t297;

    // 0x180ace6c5: mov r14, qword ptr [rbp - 0x48]
    r14 = v2898;

    // 0x180ace6dd: mov r11, rbx
    r11 = v7420;

    // 0x180ace6e0: shr r11, 0x2a
    r11 = t298;

    // 0x180ace6e4: shr rcx, 0x2a
    rcx = t299;

    // 0x180ace6eb: adc ecx, r11d
    rcx = t300;

    // 0x180ace6ee: sub rax, r8
    rax = v7444;

    // 0x180ace6f1: mov rdx, rax
    rdx = v7489;

    // 0x180ace6f4: sub rdx, rbx
    rdx = t301;

    // 0x180ace6f7: add rdx, rsi
    rdx = t302;

    // 0x180ace6fa: shl rcx, 0x2a
    rcx = t303;

    // 0x180ace6fe: add rdx, rcx
    rdx = t304;

    // 0x180ace701: imul rdx, rdi
    rdx = t305;

    // 0x180ace705: sub rax, rdx
    rax = t306;

    // 0x180ace70c: add r10, rbx
    r10 = t307;

    // 0x180ace70f: add r10, r8
    r10 = v7546;

    // 0x180ace712: add r10, rdx
    r10 = t308;

    // 0x180ace71f: add rcx, r10
    rcx = t309;

    // 0x180ace722: add rcx, rax
    rcx = v7572;

    // 0x180ace72f: mov r10, qword ptr [rbp - 0x140]
    r10 = v3184;

    // 0x180ace736: sub r10, rdi
    r10 = v7592;

    // 0x180ace73e: mov r11, qword ptr [rbp - 0x148]
    r11 = v3171;

    // 0x180ace745: sbb r11, r9
    r11 = v7604;

    // 0x180ace760: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6626;

    // 0x180ace766: mov dl, byte ptr [rbp - 2]
    rdx = t240;

    // 0x180ace769: or dl, byte ptr [rbp - 1]
    rdx = t310;

    // 0x180ace76c: mov rax, qword ptr [rbp - 0x58]
    rax = v2975;

    // 0x180ace770: or al, byte ptr [rbp - 3]
    rax = t311;

    // 0x180ace773: or al, dl
    rax = t312;

    // 0x180ace775: movzx eax, al
    rax = t313;

    // 0x180ace783: mov esi, dword ptr [rbp - 0x5c]
    rsi = t314;

    // 0x180ace786: and sil, byte ptr [rbp - 4]
    rsi = t315;

    // 0x180ace790: mov r8, qword ptr [rbp - 0xd0]
    r8 = v6294;

    // 0x180ace79d: mov rsi, r11
    rsi = v7606;

    // 0x180ace7a4: mov rax, r8
    rax = v7741;

    // 0x180ace7aa: or rdx, rsi
    rdx = v7750;

    // 0x180ace7ad: add rax, rdi
    rax = v7590;

    // 0x180ace7cb: mov r9, qword ptr [rbp - 0x158]
    r9 = v3212;

    // 0x180ace7d2: sub r9, rcx
    r9 = v7810;

    // 0x180ace7da: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3199;

    // 0x180ace7e1: sbb rdi, rsi
    rdi = v7822;

    // 0x180ace7eb: mov rax, r8
    rax = v7741;

    // 0x180ace7f5: or rdx, rdi
    rdx = v7850;

    // 0x180ace7f8: add rax, rcx
    rax = v7808;

    // 0x180ace816: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3022;

    // 0x180ace81d: sub rax, rsi
    rax = t316;

    // 0x180ace820: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3965;

    // 0x180ace82b: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3225;

    // 0x180ace832: sub rdx, rsi
    rdx = t317;

    // 0x180ace835: sub rdx, rax
    rdx = v7919;

    // 0x180ace842: add rcx, rdx
    rcx = t318;

    // 0x180ace845: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3041;

    // 0x180ace84c: mov rdx, rdi
    rdx = v7945;

    // 0x180ace84f: sub rdx, rsi
    rdx = t319;

    // 0x180ace852: add rsi, rax
    rsi = v7901;

    // 0x180ace855: sub rdx, rax
    rdx = v7949;

    // 0x180ace858: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4336;

    // 0x180ace85f: imul rcx, r10
    rcx = t320;

    // 0x180ace863: add rsi, rcx
    rsi = t321;

    // 0x180ace866: sub rdx, rcx
    rdx = t322;

    // 0x180ace873: sub rax, rsi
    rax = t323;

    // 0x180ace876: mov r14, qword ptr [rbp - 0x78]
    r14 = v4974;

    // 0x180ace87e: sub rdx, rax
    rdx = v7987;

    // 0x180ace88b: add rcx, rdx
    rcx = t324;

    // 0x180ace88e: add rax, rsi
    rax = v7979;

    // 0x180ace896: add rax, rcx
    rax = v8029;

    // 0x180ace8a3: sub rcx, rax
    rcx = t325;

    // 0x180ace8b0: add rdx, rax
    rdx = t326;

    // 0x180ace8b3: mov r12, qword ptr [rbp - 0x18]
    r12 = v6539;

    // 0x180ace8bb: add rdx, rcx
    rdx = v8061;

    // 0x180ace8c5: mov rax, qword ptr [rbp - 0x138]
    rax = v3251;

    // 0x180ace8cf: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3849;

    // 0x180ace8d9: mov rcx, rax
    rcx = v8106;

    // 0x180ace8e9: imul rax, r10
    rax = t327;

    // 0x180ace8ed: add rax, rsi
    rax = t328;

    // 0x180ace8f0: mov rbx, qword ptr [rbp - 0x100]
    rbx = v4894;

    // 0x180ace8f7: sub rbx, rax
    rbx = t329;

    // 0x180ace8fa: sub r13, rax
    r13 = t330;

    // 0x180ace8fd: add rax, rdi
    rax = t331;

    // 0x180ace90d: mov r11, qword ptr [rbp - 0x178]
    r11 = v3067;

    // 0x180ace929: mov rdi, qword ptr [rbp - 0x170]
    rdi = v3238;

    // 0x180ace933: sub rdi, rsi
    rdi = v8194;

    // 0x180ace936: mov r8, rdi
    r8 = v8202;

    // 0x180ace946: add rsi, rdx
    rsi = v8176;

    // 0x180ace949: imul rdi, r10
    rdi = t332;

    // 0x180ace94d: add rsi, rdi
    rsi = t333;

    // 0x180ace95a: sub rdx, rsi
    rdx = t334;

    // 0x180ace961: add rdx, rsi
    rdx = v8234;

    // 0x180ace96e: sub rsi, rdx
    rsi = t335;

    // 0x180ace97b: add rdi, rdx
    rdi = t336;

    // 0x180ace982: add rdi, rsi
    rdi = v8276;

    // 0x180ace996: add rdx, rbx
    rdx = t337;

    // 0x180ace99d: sub r13, rdx
    r13 = v8148;

    // 0x180ace9aa: add rsi, r13
    rsi = t338;

    // 0x180ace9ad: add rax, rdx
    rax = v8156;

    // 0x180ace9ba: add rdx, rax
    rdx = t339;

    // 0x180ace9c1: add rdx, rsi
    rdx = v8349;

    // 0x180ace9cb: add rcx, qword ptr [rbp - 0x128]
    rcx = t340;

    // 0x180ace9ff: add rcx, rdx
    rcx = v8411;

    // 0x180acea02: imul rcx, r10
    rcx = t341;

    // 0x180acea06: sub rdx, rcx
    rdx = t342;

    // 0x180acea13: add rdi, rdx
    rdi = t343;

    // 0x180acea16: imul rdi, qword ptr [rbp - 0x80]
    rdi = v8435;

    // 0x180acea1b: sub rdx, rdi
    rdx = t344;

    // 0x180acea28: add r8, rdx
    r8 = t345;

    // 0x180acea2f: sub rdx, r8
    rdx = v8447;

    // 0x180acea3c: add rsi, rdx
    rsi = t346;

    // 0x180acea3f: imul rsi, qword ptr [rbp - 0x70]
    rsi = t347;

    // 0x180acea44: sub rdx, rsi
    rdx = t348;

    // 0x180acea51: add r9, rdx
    r9 = t349;

    // 0x180acea59: sub rdx, r9
    rdx = v8491;

    // 0x180acea66: add r10, rdx
    r10 = t350;

    // 0x180acea6d: add rax, r11
    rax = v8174;

    // 0x180acea70: add rax, rcx
    rax = t351;

    // 0x180acea73: add rax, rdi
    rax = t352;

    // 0x180acea76: add rax, r8
    rax = v8551;

    // 0x180acea79: add rax, rsi
    rax = t353;

    // 0x180acea7c: add rax, r9
    rax = v8567;

    // 0x180acea7f: add rax, r10
    rax = v8575;

    // 0x180acea82: add rax, qword ptr [rbp - 0x40]
    rax = t354;

    // 0x180acea90: add rcx, rax
    rcx = t355;

    // 0x180acea93: mov r12, r15
    r12 = v6704;

    // 0x180acea9d: pop rbp
    rbp = v2057;

    // 0x1803b59d8: mov rsp, r12
    rsp = v8609;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6696;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6812;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6931;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7169;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7275;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7353;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7382;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7580;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v8653;

    // 0x180185aa0: mov rbx, rcx
    rbx = v8651;

    // 0x180185aad: mov rdx, rcx
    rdx = v8651;

    // 0x180185ab0: imul rdx, rax
    rdx = t356;

    // 0x180185ab4: mov r15, rdx
    r15 = v8803;

    // 0x180185ab7: shr r15, 0x20
    r15 = t357;

    // 0x180185abb: mov rcx, rdx
    rcx = v8803;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t358;

    // 0x180185ac2: shr r15, cl
    r15 = t359;

    // 0x180185ac5: xor r15, rdx
    r15 = t360;

    // 0x180185ac8: imul r15, rax
    r15 = t361;

    // 0x180185acc: xor r15, rbx
    r15 = t362;

    // 0x180185ad9: imul rax, r15
    rax = t363;

    // 0x180185ae4: neg rax
    rax = t364;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t365;

    // 0x180185b00: neg rax
    rax = t366;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t367;

    // 0x180185b1c: neg rax
    rax = t368;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t369;

    // 0x180185b38: neg rax
    rax = t370;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t371;

    // 0x180185b57: xor r8, rbx
    r8 = t372;

    // 0x180185b5a: xor r8, rax
    r8 = t373;

    // 0x180185b67: imul rax, r15
    rax = t374;

    // 0x180185b72: sub r9, rax
    r9 = t375;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t376;
    *(uint8_t*)0x7fff001fee4e = t377;
    *(uint8_t*)0x7fff001fee4d = t378;
    *(uint8_t*)0x7fff001fee4c = t379;
    *(uint8_t*)0x7fff001fee4b = t380;
    *(uint8_t*)0x7fff001fee4a = t381;
    *(uint8_t*)0x7fff001fee49 = t382;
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
    *(uint8_t*)0x7fff001fee7f = t383;
    *(uint8_t*)0x7fff001fee7e = t384;
    *(uint8_t*)0x7fff001fee7d = t385;
    *(uint8_t*)0x7fff001fee7c = t386;
    *(uint8_t*)0x7fff001fee7b = t387;
    *(uint8_t*)0x7fff001fee7a = t388;
    *(uint8_t*)0x7fff001fee79 = t389;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t390;
    *(uint8_t*)0x7fff001fee26 = t391;
    *(uint8_t*)0x7fff001fee25 = t392;
    *(uint8_t*)0x7fff001fee24 = t393;
    *(uint8_t*)0x7fff001fee23 = t394;
    *(uint8_t*)0x7fff001fee22 = t395;
    *(uint8_t*)0x7fff001fee21 = t396;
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
    *(uint8_t*)0x7fff001feebf = t397;
    *(uint8_t*)0x7fff001feebe = t398;
    *(uint8_t*)0x7fff001feebd = t399;
    *(uint8_t*)0x7fff001feebc = t400;
    *(uint8_t*)0x7fff001feebb = t401;
    *(uint8_t*)0x7fff001feeba = t402;
    *(uint8_t*)0x7fff001feeb9 = t403;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t404;
    *(uint8_t*)0x7fff001feec6 = t405;
    *(uint8_t*)0x7fff001feec5 = t406;
    *(uint8_t*)0x7fff001feec4 = t407;
    *(uint8_t*)0x7fff001feec3 = t408;
    *(uint8_t*)0x7fff001feec2 = t409;
    *(uint8_t*)0x7fff001feec1 = t410;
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
    *(uint8_t*)0x7fff001feee7 = t411;
    *(uint8_t*)0x7fff001feee6 = t412;
    *(uint8_t*)0x7fff001feee5 = t413;
    *(uint8_t*)0x7fff001feee4 = t414;
    *(uint8_t*)0x7fff001feee3 = t415;
    *(uint8_t*)0x7fff001feee2 = t416;
    *(uint8_t*)0x7fff001feee1 = t417;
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
    *(uint8_t*)0x7fff001feeff = t418;
    *(uint8_t*)0x7fff001feefe = t419;
    *(uint8_t*)0x7fff001feefd = t420;
    *(uint8_t*)0x7fff001feefc = t421;
    *(uint8_t*)0x7fff001feefb = t422;
    *(uint8_t*)0x7fff001feefa = t423;
    *(uint8_t*)0x7fff001feef9 = t424;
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
    *(uint8_t*)0x7fff001fef0f = t425;
    *(uint8_t*)0x7fff001fef0e = t426;
    *(uint8_t*)0x7fff001fef0d = t427;
    *(uint8_t*)0x7fff001fef0c = t428;
    *(uint8_t*)0x7fff001fef0b = t429;
    *(uint8_t*)0x7fff001fef0a = t430;
    *(uint8_t*)0x7fff001fef09 = t431;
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
    *(uint8_t*)0x7fff001fef37 = t432;
    *(uint8_t*)0x7fff001fef36 = t433;
    *(uint8_t*)0x7fff001fef35 = t434;
    *(uint8_t*)0x7fff001fef34 = t435;
    *(uint8_t*)0x7fff001fef33 = t436;
    *(uint8_t*)0x7fff001fef32 = t437;
    *(uint8_t*)0x7fff001fef31 = t438;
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
    *(uint8_t*)0x7fff001fef67 = t439;
    *(uint8_t*)0x7fff001fef66 = t440;
    *(uint8_t*)0x7fff001fef65 = t441;
    *(uint8_t*)0x7fff001fef64 = t442;
    *(uint8_t*)0x7fff001fef63 = t443;
    *(uint8_t*)0x7fff001fef62 = t444;
    *(uint8_t*)0x7fff001fef61 = t445;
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
    *(uint8_t*)0x7fff001fef7f = t446;
    *(uint8_t*)0x7fff001fef7e = t447;
    *(uint8_t*)0x7fff001fef7d = t448;
    *(uint8_t*)0x7fff001fef7c = t449;
    *(uint8_t*)0x7fff001fef7b = t450;
    *(uint8_t*)0x7fff001fef7a = t451;
    *(uint8_t*)0x7fff001fef79 = t452;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t453;
    *(uint8_t*)0x7fff001fefbe = t454;
    *(uint8_t*)0x7fff001fefbd = t455;
    *(uint8_t*)0x7fff001fefbc = t456;
    *(uint8_t*)0x7fff001fefbb = t457;
    *(uint8_t*)0x7fff001fefba = t458;
    *(uint8_t*)0x7fff001fefb9 = t459;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b486b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d108c9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d108d7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180d108e9: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x180d108fb: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x180d10910: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x180acd86c: push rbp
    *(uint8_t*)0x7fff001fee37 = t453;
    *(uint8_t*)0x7fff001fee36 = t454;
    *(uint8_t*)0x7fff001fee35 = t455;
    *(uint8_t*)0x7fff001fee34 = t456;
    *(uint8_t*)0x7fff001fee33 = t457;
    *(uint8_t*)0x7fff001fee32 = t458;
    *(uint8_t*)0x7fff001fee31 = t459;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180acd89d: cmp rax, rsi
    *(bytes<0>*)<sym> = t460;

    // 0x180acd8a0: mov edi, edx
    *(bytes<0>*)<sym> = t461;

    // 0x180acd8a2: adc edi, 0
    *(bytes<0>*)<sym> = t462;

    // 0x180acd8c0: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf659b5544fb1fa74;

    // 0x180acd8c6: mov dword ptr [rbp - 0xc], ebx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x180acd8d6: cmp r10, rax
    *(bytes<0>*)<sym> = 0x49df5638b07313b8;

    // 0x180acd8dd: mov dword ptr [rbp - 0x24], r8d
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint32_t*)0x7fff001fee0c = 0x1;

    // 0x180acd8eb: cmp r10, rax
    *(bytes<0>*)<sym> = 0x49df5638b07313b7;

    // 0x180acd8ee: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0xcf;
    *(uint8_t*)0x7fff001fedee = 0xb3;
    *(uint8_t*)0x7fff001feded = 0xa1;
    *(uint8_t*)0x7fff001fedec = 0x25;
    *(uint8_t*)0x7fff001fedeb = 0xb5;
    *(uint8_t*)0x7fff001fedea = 0x7;
    *(uint8_t*)0x7fff001fede9 = 0x60;
    *(uint64_t*)0x7fff001fede8 = v2898;

    // 0x180acd8fa: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2975;

    // 0x180acd929: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = t463;
    *(uint8_t*)0x7fff001fecce = t464;
    *(uint8_t*)0x7fff001feccd = t465;
    *(uint8_t*)0x7fff001feccc = t466;
    *(uint8_t*)0x7fff001feccb = t467;
    *(uint8_t*)0x7fff001fecca = t468;
    *(uint8_t*)0x7fff001fecc9 = t469;
    *(uint64_t*)0x7fff001fecc8 = v3022;

    // 0x180acd934: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x89;
    *(uint8_t*)0x7fff001fed7e = 0x93;
    *(uint8_t*)0x7fff001fed7d = 0x46;
    *(uint8_t*)0x7fff001fed7c = 0xc9;
    *(uint8_t*)0x7fff001fed7b = 0x4e;
    *(uint8_t*)0x7fff001fed7a = 0x22;
    *(uint8_t*)0x7fff001fed79 = 0x7a;
    *(uint64_t*)0x7fff001fed78 = v3041;

    // 0x180acd940: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t470;
    *(uint8_t*)0x7fff001fed2e = t471;
    *(uint8_t*)0x7fff001fed2d = t472;
    *(uint8_t*)0x7fff001fed2c = t473;
    *(uint8_t*)0x7fff001fed2b = t474;
    *(uint8_t*)0x7fff001fed2a = t475;
    *(uint8_t*)0x7fff001fed29 = t476;
    *(uint64_t*)0x7fff001fed28 = v3054;

    // 0x180acd94c: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x7f;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xb6;
    *(uint64_t*)0x7fff001fecb8 = v3067;

    // 0x180acd958: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t477;
    *(uint8_t*)0x7fff001fed1e = t478;
    *(uint8_t*)0x7fff001fed1d = t479;
    *(uint8_t*)0x7fff001fed1c = t480;
    *(uint8_t*)0x7fff001fed1b = t481;
    *(uint8_t*)0x7fff001fed1a = t482;
    *(uint8_t*)0x7fff001fed19 = t483;
    *(uint64_t*)0x7fff001fed18 = v3080;

    // 0x180acd967: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t484;
    *(uint8_t*)0x7fff001fed16 = t485;
    *(uint8_t*)0x7fff001fed15 = t486;
    *(uint8_t*)0x7fff001fed14 = t487;
    *(uint8_t*)0x7fff001fed13 = t488;
    *(uint8_t*)0x7fff001fed12 = t489;
    *(uint8_t*)0x7fff001fed11 = t490;
    *(uint64_t*)0x7fff001fed10 = v3093;

    // 0x180acd976: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t491;
    *(uint8_t*)0x7fff001fed26 = t492;
    *(uint8_t*)0x7fff001fed25 = t493;
    *(uint8_t*)0x7fff001fed24 = t494;
    *(uint8_t*)0x7fff001fed23 = t495;
    *(uint8_t*)0x7fff001fed22 = t496;
    *(uint8_t*)0x7fff001fed21 = t497;
    *(uint64_t*)0x7fff001fed20 = v3106;

    // 0x180acd985: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t498;
    *(uint8_t*)0x7fff001fedae = t499;
    *(uint8_t*)0x7fff001fedad = t500;
    *(uint8_t*)0x7fff001fedac = t501;
    *(uint8_t*)0x7fff001fedab = t502;
    *(uint8_t*)0x7fff001fedaa = t503;
    *(uint8_t*)0x7fff001feda9 = t504;
    *(uint64_t*)0x7fff001feda8 = v3119;

    // 0x180acd994: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t505;
    *(uint8_t*)0x7fff001fede6 = t506;
    *(uint8_t*)0x7fff001fede5 = t507;
    *(uint8_t*)0x7fff001fede4 = t508;
    *(uint8_t*)0x7fff001fede3 = t509;
    *(uint8_t*)0x7fff001fede2 = t510;
    *(uint8_t*)0x7fff001fede1 = t511;
    *(uint64_t*)0x7fff001fede0 = v3132;

    // 0x180acd9a0: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t512;
    *(uint8_t*)0x7fff001fed06 = t513;
    *(uint8_t*)0x7fff001fed05 = t514;
    *(uint8_t*)0x7fff001fed04 = t515;
    *(uint8_t*)0x7fff001fed03 = t516;
    *(uint8_t*)0x7fff001fed02 = t517;
    *(uint8_t*)0x7fff001fed01 = t518;
    *(uint64_t*)0x7fff001fed00 = v3145;

    // 0x180acd9af: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t519;
    *(uint8_t*)0x7fff001fed9e = t520;
    *(uint8_t*)0x7fff001fed9d = t521;
    *(uint8_t*)0x7fff001fed9c = t522;
    *(uint8_t*)0x7fff001fed9b = t523;
    *(uint8_t*)0x7fff001fed9a = t524;
    *(uint8_t*)0x7fff001fed99 = t525;
    *(uint64_t*)0x7fff001fed98 = v3158;

    // 0x180acd9be: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3171;

    // 0x180acd9cd: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3184;

    // 0x180acd9e4: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3199;

    // 0x180acd9f3: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3212;

    // 0x180acda02: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0xbb;
    *(uint8_t*)0x7fff001fed96 = 0x39;
    *(uint8_t*)0x7fff001fed95 = 0xc9;
    *(uint8_t*)0x7fff001fed94 = 0x64;
    *(uint8_t*)0x7fff001fed93 = 0x99;
    *(uint8_t*)0x7fff001fed92 = 0x3b;
    *(uint8_t*)0x7fff001fed91 = 0xe5;
    *(uint64_t*)0x7fff001fed90 = v3225;

    // 0x180acda11: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0xc7;
    *(uint8_t*)0x7fff001fecc6 = 0xe2;
    *(uint8_t*)0x7fff001fecc5 = 0x89;
    *(uint8_t*)0x7fff001fecc4 = 0xb8;
    *(uint8_t*)0x7fff001fecc3 = 0x71;
    *(uint8_t*)0x7fff001fecc2 = 0xe2;
    *(uint8_t*)0x7fff001fecc1 = 0xea;
    *(uint64_t*)0x7fff001fecc0 = v3238;

    // 0x180acda26: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t526;
    *(uint8_t*)0x7fff001feda6 = t527;
    *(uint8_t*)0x7fff001feda5 = t528;
    *(uint8_t*)0x7fff001feda4 = t529;
    *(uint8_t*)0x7fff001feda3 = t530;
    *(uint8_t*)0x7fff001feda2 = t531;
    *(uint8_t*)0x7fff001feda1 = t532;
    *(uint64_t*)0x7fff001feda0 = v2855;

    // 0x180acda34: cmp rdi, rsi
    *(bytes<0>*)<sym> = t533;

    // 0x180acda37: adc edx, 0
    *(bytes<0>*)<sym> = t534;

    // 0x180acda64: cmp rsi, rdx
    *(bytes<0>*)<sym> = v3333;

    // 0x180acda7d: movdqu xmmword ptr [rsi + rdx], xmm0
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint8_t*)0x18 = 0x0;
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint128_t*)0x10 = 0x0;

    // 0x180acda86: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3197;

    // 0x180acda8d: cmp rdx, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180acda96: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3342;

    // 0x180acdabf: cmp r9, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180acdac7: movdqu xmmword ptr [rdi + rsi], xmm1
    *(uint8_t*)0x2f = 0x0;
    *(uint8_t*)0x2e = 0x0;
    *(uint8_t*)0x2d = 0x0;
    *(uint8_t*)0x2c = 0x0;
    *(uint8_t*)0x2b = 0x0;
    *(uint8_t*)0x2a = 0x0;
    *(uint8_t*)0x29 = 0x0;
    *(uint8_t*)0x28 = 0x0;
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint128_t*)0x20 = 0x0;

    // 0x180acdae4: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v3587;

    // 0x180acdb7c: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0xf4;
    *(uint8_t*)0x7fff001fecfe = 0xb3;
    *(uint8_t*)0x7fff001fecfd = 0x6;
    *(uint8_t*)0x7fff001fecfc = 0x9e;
    *(uint8_t*)0x7fff001fecfb = 0x13;
    *(uint8_t*)0x7fff001fecfa = 0xc8;
    *(uint8_t*)0x7fff001fecf9 = 0x32;
    *(uint64_t*)0x7fff001fecf8 = v3251;

    // 0x180acdbc2: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = 0x7d;
    *(uint8_t*)0x7fff001fece6 = 0x9;
    *(uint8_t*)0x7fff001fece5 = 0xdb;
    *(uint8_t*)0x7fff001fece4 = 0xf8;
    *(uint8_t*)0x7fff001fece3 = 0xb9;
    *(uint8_t*)0x7fff001fece2 = 0xc6;
    *(uint8_t*)0x7fff001fece1 = 0x71;
    *(uint64_t*)0x7fff001fece0 = v3849;

    // 0x180acdc18: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7f8ff9cdcea8e29f;

    // 0x180acdc25: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3965;

    // 0x180acdd22: cmp r14, rcx
    *(bytes<0>*)<sym> = t535;

    // 0x180acdd30: mov qword ptr [r8 + r14], rcx
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v4269;

    // 0x180acdd5c: mov qword ptr [rsi + r13], r14
    *(uint8_t*)0xf = t536;
    *(uint8_t*)0xe = t537;
    *(uint8_t*)0xd = t538;
    *(uint8_t*)0xc = t539;
    *(uint8_t*)0xb = t540;
    *(uint8_t*)0xa = t541;
    *(uint8_t*)0x9 = t542;
    *(uint64_t*)0x8 = v4267;

    // 0x180acdd60: and eax, edi
    *(bytes<0>*)<sym> = t543;

    // 0x180acdd62: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t544;
    *(uint8_t*)0x7fff001fed8e = t545;
    *(uint8_t*)0x7fff001fed8d = t546;
    *(uint8_t*)0x7fff001fed8c = t547;
    *(uint8_t*)0x7fff001fed8b = t548;
    *(uint8_t*)0x7fff001fed8a = t549;
    *(uint8_t*)0x7fff001fed89 = t550;
    *(uint64_t*)0x7fff001fed88 = v4336;

    // 0x180acdd73: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = t551;
    *(uint8_t*)0x7fff001fed0e = t552;
    *(uint8_t*)0x7fff001fed0d = t553;
    *(uint8_t*)0x7fff001fed0c = t554;
    *(uint8_t*)0x7fff001fed0b = t555;
    *(uint8_t*)0x7fff001fed0a = t556;
    *(uint8_t*)0x7fff001fed09 = t557;
    *(uint64_t*)0x7fff001fed08 = v4365;

    // 0x180acde09: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4529;

    // 0x180acde1e: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t558;
    *(uint8_t*)0x7fff001fee1e = t559;
    *(uint8_t*)0x7fff001fee1d = t560;
    *(uint8_t*)0x7fff001fee1c = t561;
    *(uint8_t*)0x7fff001fee1b = t562;
    *(uint8_t*)0x7fff001fee1a = t563;
    *(uint8_t*)0x7fff001fee19 = t564;
    *(uint64_t*)0x7fff001fee18 = v4557;

    // 0x180acde31: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xaf1e8c2804779eba;

    // 0x180acde38: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4596;

    // 0x180acde42: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x180acde82: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7aaed42b2e64cf69;

    // 0x180acde89: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4697;

    // 0x180acde97: mov dword ptr [rbp - 0x64], esi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x180acdee0: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xdedc2569c9fc40bf;

    // 0x180acdee7: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4819;

    // 0x180acdef5: mov dword ptr [rbp - 0x60], esi
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x180acdf27: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0xc3;
    *(uint8_t*)0x7fff001fed36 = 0x92;
    *(uint8_t*)0x7fff001fed35 = 0x43;
    *(uint8_t*)0x7fff001fed34 = 0x72;
    *(uint8_t*)0x7fff001fed33 = 0x24;
    *(uint8_t*)0x7fff001fed32 = 0xe2;
    *(uint8_t*)0x7fff001fed31 = 0xc4;
    *(uint64_t*)0x7fff001fed30 = v4894;

    // 0x180acdf54: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x180acdf6e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4974;

    // 0x180acdf76: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4419;

    // 0x180acdfa7: cmp rcx, rax
    *(bytes<0>*)<sym> = v5026;

    // 0x180acdfaa: adc r12d, edi
    *(bytes<0>*)<sym> = t565;

    // 0x180ace01c: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t566;
    *(uint8_t*)0x7fff001fee2d = t566;

    // 0x180ace05c: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t567;
    *(uint8_t*)0x7fff001fee2e = t567;

    // 0x180ace0a2: cmp r10, rcx
    *(bytes<0>*)<sym> = t568;

    // 0x180ace0ad: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t569;
    *(uint8_t*)0x7fff001fee2f = t569;

    // 0x180ace0b1: movzx eax, al
    *(bytes<0>*)<sym> = t570;
    *(bytes<0>*)<sym> = t571;

    // 0x180ace0b4: and ecx, eax
    *(bytes<0>*)<sym> = t572;

    // 0x180ace0b9: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t573;
    *(uint8_t*)0x7fff001fedc6 = t574;
    *(uint8_t*)0x7fff001fedc5 = t575;
    *(uint8_t*)0x7fff001fedc4 = t576;
    *(uint8_t*)0x7fff001fedc3 = t577;
    *(uint8_t*)0x7fff001fedc2 = t578;
    *(uint8_t*)0x7fff001fedc1 = t579;
    *(uint64_t*)0x7fff001fedc0 = v5370;

    // 0x180ace10c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t580;
    *(uint8_t*)0x7fff001fee1e = t581;
    *(uint8_t*)0x7fff001fee1d = t582;
    *(uint8_t*)0x7fff001fee1c = t583;
    *(uint8_t*)0x7fff001fee1b = t584;
    *(uint8_t*)0x7fff001fee1a = t585;
    *(uint8_t*)0x7fff001fee19 = t586;
    *(uint64_t*)0x7fff001fee18 = v5486;

    // 0x180ace114: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t587;
    *(uint8_t*)0x7fff001fed6e = t588;
    *(uint8_t*)0x7fff001fed6d = t589;
    *(uint8_t*)0x7fff001fed6c = t590;
    *(uint8_t*)0x7fff001fed6b = t591;
    *(uint8_t*)0x7fff001fed6a = t592;
    *(uint8_t*)0x7fff001fed69 = t593;
    *(uint64_t*)0x7fff001fed68 = v5505;

    // 0x180ace125: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t594;
    *(uint8_t*)0x7fff001fedfe = t595;
    *(uint8_t*)0x7fff001fedfd = t596;
    *(uint8_t*)0x7fff001fedfc = t597;
    *(uint8_t*)0x7fff001fedfb = t598;
    *(uint8_t*)0x7fff001fedfa = t599;
    *(uint8_t*)0x7fff001fedf9 = t600;
    *(uint64_t*)0x7fff001fedf8 = v5529;

    // 0x180ace139: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5552;

    // 0x180ace141: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5565;

    // 0x180ace151: sub esi, eax
    *(bytes<0>*)<sym> = t601;

    // 0x180ace153: mov ecx, eax
    *(bytes<0>*)<sym> = t602;

    // 0x180ace155: neg ecx
    *(bytes<0>*)<sym> = t603;

    // 0x180ace15d: and ecx, r9d
    *(bytes<0>*)<sym> = t604;

    // 0x180ace160: and esi, r9d
    *(bytes<0>*)<sym> = t605;

    // 0x180ace174: test ecx, ecx
    *(bytes<0>*)<sym> = v5609;

    // 0x180ace17d: cmp ecx, esi
    *(bytes<0>*)<sym> = t606;

    // 0x180ace183: add r13d, r14d
    *(bytes<0>*)<sym> = t607;

    // 0x180ace188: sub ecx, r13d
    *(bytes<0>*)<sym> = t608;

    // 0x180ace18b: add ecx, r10d
    *(bytes<0>*)<sym> = t609;

    // 0x180ace197: neg r13d
    *(bytes<0>*)<sym> = t608;

    // 0x180ace19a: and r13d, r9d
    *(bytes<0>*)<sym> = t610;

    // 0x180ace19d: and edx, r9d
    *(bytes<0>*)<sym> = t611;

    // 0x180ace1aa: cmp r13d, edx
    *(bytes<0>*)<sym> = t612;

    // 0x180ace1b1: add eax, r10d
    *(bytes<0>*)<sym> = t613;

    // 0x180ace1b6: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t614;

    // 0x180ace1bf: mov edx, edi
    *(bytes<0>*)<sym> = t615;

    // 0x180ace1c1: and edx, r10d
    *(bytes<0>*)<sym> = t616;

    // 0x180ace1c4: or edx, r8d
    *(bytes<0>*)<sym> = t617;

    // 0x180ace1cc: test r13d, r13d
    *(bytes<0>*)<sym> = v5730;

    // 0x180ace1d6: mov r13d, ebx
    *(bytes<0>*)<sym> = t618;

    // 0x180ace1d9: and r13d, r14d
    *(bytes<0>*)<sym> = t619;

    // 0x180ace1dc: or r13d, r15d
    *(bytes<0>*)<sym> = t620;

    // 0x180ace1df: add r13d, ecx
    *(bytes<0>*)<sym> = t621;

    // 0x180ace1e9: sub ecx, r13d
    *(bytes<0>*)<sym> = t622;

    // 0x180ace1ec: neg r13d
    *(bytes<0>*)<sym> = t622;

    // 0x180ace1ef: and r13d, r9d
    *(bytes<0>*)<sym> = t623;

    // 0x180ace1f2: add ecx, edx
    *(bytes<0>*)<sym> = t624;

    // 0x180ace1f4: and r9d, ecx
    *(bytes<0>*)<sym> = t625;

    // 0x180ace21b: xor ecx, eax
    *(bytes<0>*)<sym> = t626;

    // 0x180ace226: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t627;

    // 0x180ace232: cmp r13d, r9d
    *(bytes<0>*)<sym> = t628;

    // 0x180ace240: test r13d, r13d
    *(bytes<0>*)<sym> = v5891;

    // 0x180ace252: movzx eax, bl
    *(bytes<0>*)<sym> = t629;
    *(bytes<0>*)<sym> = t630;

    // 0x180ace2c6: cmp r10, rcx
    *(bytes<0>*)<sym> = t631;

    // 0x180ace2cc: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = t632;
    *(uint8_t*)0x7fff001fee2c = t632;

    // 0x180ace30a: cmp r9, rcx
    *(bytes<0>*)<sym> = t633;

    // 0x180ace313: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6294;

    // 0x180ace346: mov edx, ebx
    *(bytes<0>*)<sym> = t634;

    // 0x180ace35d: cmp r9, rcx
    *(bytes<0>*)<sym> = t635;

    // 0x180ace364: mov ebx, edi
    *(bytes<0>*)<sym> = t636;

    // 0x180ace366: mov dword ptr [rbp - 0x5c], edi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = t637;
    *(uint32_t*)0x7fff001fedd4 = t636;

    // 0x180ace3e4: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6539;

    // 0x180ace3ee: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t638;
    *(uint8_t*)0x7fff001fedf6 = t639;
    *(uint8_t*)0x7fff001fedf5 = t640;
    *(uint8_t*)0x7fff001fedf4 = t641;
    *(uint8_t*)0x7fff001fedf3 = t642;
    *(uint8_t*)0x7fff001fedf2 = t643;
    *(uint8_t*)0x7fff001fedf1 = t644;
    *(uint64_t*)0x7fff001fedf0 = v6563;

    // 0x180ace416: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6626;

    // 0x180ace421: movzx eax, cl
    *(bytes<0>*)<sym> = t645;
    *(bytes<0>*)<sym> = t646;

    // 0x180ace450: mov qword ptr [r15], rsi
    *(uint8_t*)0x7fff001fee47 = t647;
    *(uint8_t*)0x7fff001fee46 = t648;
    *(uint8_t*)0x7fff001fee45 = t649;
    *(uint8_t*)0x7fff001fee44 = t650;
    *(uint8_t*)0x7fff001fee43 = t651;
    *(uint8_t*)0x7fff001fee42 = t652;
    *(uint8_t*)0x7fff001fee41 = t653;
    *(uint64_t*)0x7fff001fee40 = v6571;

    // 0x180ace453: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6696;

    // 0x180ace4a9: mov qword ptr [r15 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t654;
    *(uint8_t*)0x7fff001fee7e = t655;
    *(uint8_t*)0x7fff001fee7d = t656;
    *(uint8_t*)0x7fff001fee7c = t657;
    *(uint8_t*)0x7fff001fee7b = t658;
    *(uint8_t*)0x7fff001fee7a = t659;
    *(uint8_t*)0x7fff001fee79 = t660;
    *(uint64_t*)0x7fff001fee78 = v6812;

    // 0x180ace508: mov qword ptr [r15 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t661;
    *(uint8_t*)0x7fff001feebe = t662;
    *(uint8_t*)0x7fff001feebd = t663;
    *(uint8_t*)0x7fff001feebc = t664;
    *(uint8_t*)0x7fff001feebb = t665;
    *(uint8_t*)0x7fff001feeba = t666;
    *(uint8_t*)0x7fff001feeb9 = t667;
    *(uint64_t*)0x7fff001feeb8 = v6931;

    // 0x180ace5d0: mov qword ptr [r15 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t668;
    *(uint8_t*)0x7fff001feec6 = t669;
    *(uint8_t*)0x7fff001feec5 = t670;
    *(uint8_t*)0x7fff001feec4 = t671;
    *(uint8_t*)0x7fff001feec3 = t672;
    *(uint8_t*)0x7fff001feec2 = t673;
    *(uint8_t*)0x7fff001feec1 = t674;
    *(uint64_t*)0x7fff001feec0 = v7169;

    // 0x180ace61c: mov qword ptr [r15 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t675;
    *(uint8_t*)0x7fff001feefe = t676;
    *(uint8_t*)0x7fff001feefd = t677;
    *(uint8_t*)0x7fff001feefc = t678;
    *(uint8_t*)0x7fff001feefb = t679;
    *(uint8_t*)0x7fff001feefa = t680;
    *(uint8_t*)0x7fff001feef9 = t681;
    *(uint64_t*)0x7fff001feef8 = v7275;

    // 0x180ace66b: mov qword ptr [r15 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t682;
    *(uint8_t*)0x7fff001fef36 = t683;
    *(uint8_t*)0x7fff001fef35 = t684;
    *(uint8_t*)0x7fff001fef34 = t685;
    *(uint8_t*)0x7fff001fef33 = t686;
    *(uint8_t*)0x7fff001fef32 = t687;
    *(uint8_t*)0x7fff001fef31 = t688;
    *(uint64_t*)0x7fff001fef30 = v7353;

    // 0x180ace6e8: cmp rsi, rdx
    *(bytes<0>*)<sym> = t689;

    // 0x180ace6eb: adc ecx, r11d
    *(bytes<0>*)<sym> = t690;

    // 0x180ace748: mov qword ptr [r15 + 0x120], r12
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v7382;

    // 0x180ace775: movzx eax, al
    *(bytes<0>*)<sym> = t691;
    *(bytes<0>*)<sym> = t692;

    // 0x180ace783: mov esi, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = t636;

    // 0x180ace7b3: mov qword ptr [r15 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t693;
    *(uint8_t*)0x7fff001fef7e = t694;
    *(uint8_t*)0x7fff001fef7d = t695;
    *(uint8_t*)0x7fff001fef7c = t696;
    *(uint8_t*)0x7fff001fef7b = t697;
    *(uint8_t*)0x7fff001fef7a = t698;
    *(uint8_t*)0x7fff001fef79 = t699;
    *(uint64_t*)0x7fff001fef78 = v7580;

    // 0x180ace7ba: mov qword ptr [r15 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v7768;

    // 0x180ace7e4: mov qword ptr [r15 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v7776;

    // 0x180ace7fe: mov qword ptr [r15 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7861;

    // 0x180ace805: mov qword ptr [r15 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v7869;

    // 0x180ace8be: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t700;
    *(uint8_t*)0x7fff001fefde = t701;
    *(uint8_t*)0x7fff001fefdd = t702;
    *(uint8_t*)0x7fff001fefdc = t703;
    *(uint8_t*)0x7fff001fefdb = t704;
    *(uint8_t*)0x7fff001fefda = t705;
    *(uint8_t*)0x7fff001fefd9 = t706;
    *(uint64_t*)0x7fff001fefd8 = v8075;

    // 0x180ace985: mov qword ptr [r15 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = t707;
    *(uint8_t*)0x7fff001fefe6 = t708;
    *(uint8_t*)0x7fff001fefe5 = t709;
    *(uint8_t*)0x7fff001fefe4 = t710;
    *(uint8_t*)0x7fff001fefe3 = t711;
    *(uint8_t*)0x7fff001fefe2 = t712;
    *(uint8_t*)0x7fff001fefe1 = t713;
    *(uint64_t*)0x7fff001fefe0 = v8288;

    // 0x180ace9c4: mov qword ptr [r15 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t714;
    *(uint8_t*)0x7fff001fefee = t715;
    *(uint8_t*)0x7fff001fefed = t716;
    *(uint8_t*)0x7fff001fefec = t717;
    *(uint8_t*)0x7fff001fefeb = t718;
    *(uint8_t*)0x7fff001fefea = t719;
    *(uint8_t*)0x7fff001fefe9 = t720;
    *(uint64_t*)0x7fff001fefe8 = v8361;

    // 0x180ace9d2: mov qword ptr [r15 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t721;
    *(uint8_t*)0x7fff001feff6 = t722;
    *(uint8_t*)0x7fff001feff5 = t723;
    *(uint8_t*)0x7fff001feff4 = t724;
    *(uint8_t*)0x7fff001feff3 = t725;
    *(uint8_t*)0x7fff001feff2 = t726;
    *(uint8_t*)0x7fff001feff1 = t727;
    *(uint64_t*)0x7fff001feff0 = v8380;

    // 0x1803b59db: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x59;
    *(uint64_t*)0x7fff001fee38 = 0x1803b59e0;

    // 0x1803b59e8: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x59;
    *(uint64_t*)0x7fff001feff8 = 0x1803b59ed;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t728;
    *(uint8_t*)0x7fff001feff6 = t729;
    *(uint8_t*)0x7fff001feff5 = t730;
    *(uint8_t*)0x7fff001feff4 = t731;
    *(uint8_t*)0x7fff001feff3 = t732;
    *(uint8_t*)0x7fff001feff2 = t733;
    *(uint8_t*)0x7fff001feff1 = t734;
    *(uint64_t*)0x7fff001feff0 = v8659;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t735;
    *(uint8_t*)0x7fff001fefee = t736;
    *(uint8_t*)0x7fff001fefed = t737;
    *(uint8_t*)0x7fff001fefec = t738;
    *(uint8_t*)0x7fff001fefeb = t739;
    *(uint8_t*)0x7fff001fefea = t740;
    *(uint8_t*)0x7fff001fefe9 = t741;
    *(uint64_t*)0x7fff001fefe8 = v8663;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v8673;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v8679;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v8637;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t742;
    *(uint8_t*)0x7fff001fefce = t743;
    *(uint8_t*)0x7fff001fefcd = t744;
    *(uint8_t*)0x7fff001fefcc = t745;
    *(uint8_t*)0x7fff001fefcb = t746;
    *(uint8_t*)0x7fff001fefca = t747;
    *(uint8_t*)0x7fff001fefc9 = t748;
    *(uint64_t*)0x7fff001fefc8 = v8671;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;
```
