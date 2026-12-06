# Devirtualized pseudocode — chain driver_1403b74e0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b74e0` |
| seed | `0xd9cca201b0ed8cb` |
| insns_emulated | `3872` |
| expected_insns | `1517` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd257b2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1454 |
| raw mem_writes | 6030 |
| stmts after lifting | 3052 |
| constant-only writes before fold | 1727 |
| constant-only writes after fold  | 1727 |
| byte-stores coalesced | 148 |
| stmts killed by DCE | 1021 |
| CSE duplicate RHS avoided | 101 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.88 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd257b4
```

## CSE common sub-expressions

```
    t1 = (v3794 - v3790)
    t2 = (v3796 - v2861)
    t3 = (v3804 - v3704)
    t4 = (v3812 + v3778)
    t5 = (v4870 - v4872)
    t6 = (v4874 >> 0x3f)
    t7 = (v4909 + v4872)
    t8 = (v4911 + v4891)
    t9 = (v4921 >> 0x3f)
   t10 = zext<?>(v4936)
   t11 = concat(extract<63:8>(v4937), (extract<7:0>(v4882) & extract<7:0>(v4929)))
   t12 = concat(extract<63:8>(v4937), ((extract<7:0>(v4882) & extract<7:0>(v4929)) ^ extract<7:0>(v4882)))
   t13 = (v4955 ^ v4953)
   t14 = (v4957 * v4953)
   t15 = (v4968 >> 0x3c)
   t16 = (v4977 >> 0x20)
   t17 = (v4979 >> (zext<64>(extract<7:0>(v4970)) & 0x3f))
   t18 = (v4986 ^ v4964)
   t19 = (v4872 ^ v5000)
   t20 = (v5002 * v5000)
   t21 = (v5013 >> 0x3c)
   t22 = (v5022 >> 0x20)
   t23 = (v5024 >> (zext<64>(extract<7:0>(v5015)) & 0x3f))
   t24 = (v4993 * v4953)
   t25 = (v5031 ^ v5009)
   t26 = (v5042 * v5000)
   t27 = (v5049 ^ v5038)
   t28 = (v5062 ^ v5060)
   t29 = (v5066 * v5060)
   t30 = (v5077 >> 0x3c)
   t31 = (v5086 >> 0x20)
   t32 = (v5088 >> (zext<64>(extract<7:0>(v5079)) & 0x3f))
   t33 = (v5102 ^ v5053)
   t34 = (v5095 ^ v5073)
   t35 = (v5111 * v5060)
   t36 = (v5118 ^ v5038)
   t37 = (v5129 ^ v5122)
   t38 = (v5131 | v5104)
   t39 = (v5147 ^ v5145)
   t40 = (v5149 * v5145)
   t41 = (v5160 >> 0x3c)
   t42 = (v5169 >> 0x20)
   t43 = (v5171 >> (zext<64>(extract<7:0>(v5162)) & 0x3f))
   t44 = (v5178 ^ v5156)
   t45 = (v5185 * v5145)
   t46 = (v5192 ^ v5038)
   t47 = (v5203 ^ v5196)
   t48 = concat(extract<63:8>(v4937), (((extract<7:0>(v4882) & extract<7:0>(v4929)) ^ extract<7:0>(v4882)) ^ 0x1))
   t49 = (v5205 | v5138)
   t50 = concat(0x0, ((v5248 == 0) ? 0x1 : 0x0))
   t51 = concat(0x0, (((v5248 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v4882) & extract<7:0>(v4929)) ^ extract<7:0>(v4882)) ^ 0x1)))
   t52 = concat(extract<63:8>(v4929), (extract<7:0>(v4929) & (((v5248 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v4882) & extract<7:0>(v4929)) ^ extract<7:0>(v4882)) ^ 0x1))))
   t53 = concat(extract<63:8>(v4929), ((extract<7:0>(v4929) & (((v5248 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v4882) & extract<7:0>(v4929)) ^ extract<7:0>(v4882)) ^ 0x1))) ^ (((v5248 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v4882) & extract<7:0>(v4929)) ^ extract<7:0>(v4882)) ^ 0x1))))
   t54 = zext<?>(v5332)
   t55 = (v4862 * v5333)
   t56 = (v5302 + v5335)
   t57 = (v5449 * v5333)
   t58 = (v5519 + v5538)
   t59 = (v5670 * v5333)
   t60 = (v5700 + v5708)
   t61 = (v7624 - v7626)
   t62 = -(v7692)
   t63 = (v7644 - v7749)
   t64 = (v7692 + v7708)
   t65 = (v7765 - v7708)
   t66 = (v7797 - v7708)
   t67 = (v7944 - v7926)
   t68 = (v7946 + v7954)
   t69 = (v7970 - v7962)
   t70 = (v7972 + v7954)
   t71 = zext<?>(v7998)
   t72 = zext<?>(v8001)
   t73 = zext<?>(v8009)
   t74 = zext<?>(v8012)
   t75 = zext<?>(v8020)
   t76 = zext<?>(v8029)
   t77 = zext<?>(v8032)
   t78 = zext<?>(v8040)
   t79 = zext<?>(v8049)
   t80 = zext<?>(v8052)
   t81 = zext<?>(v8061)
   t82 = (v8069 >> 0x16)
   t83 = zext<?>(v8078)
   t84 = zext<?>(v8081)
   t85 = (v8089 >> 0x15)
   t86 = zext<?>(v8098)
   t87 = concat(0x0, (((~(v8115) & ~(v8119)) == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v8131)
   t89 = zext<?>(v8142)
   t90 = zext<?>(v8151)
   t91 = (v8152 << 0x16)
   t92 = (v8062 | v8162)
   t93 = zext<?>(v8176)
   t94 = (v8184 >> 0x2c)
   t95 = (v7996 >> 0x2b)
   t96 = zext<?>(v8200)
   t97 = zext<?>(v8208)
   t98 = zext<?>(v8223)
   t99 = concat(0x0, ((v8230 == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v8234)
  t101 = concat(0x0, (((~(v8251) & ~(v8255)) == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v8259)
  t103 = zext<?>(v8267)
  t104 = zext<?>(v8283)
  t105 = zext<?>(v8292)
  t106 = zext<?>(v8301)
  t107 = (v8302 << 0x2c)
  t108 = (v8169 & v8317)
  t109 = (v8319 | v8310)
  t110 = (v8350 + v8326)
  t111 = (v8377 - v7990)
  t112 = (v7980 - v7990)
  t113 = (v7946 - v8393)
  t114 = (v8393 + v8441)
  t115 = (v8423 + v8344)
  t116 = concat(extract<63:8>(v8268), 0x0)
  t117 = (v8676 - v8678)
  t118 = (v8695 + v8678)
  t119 = (v8731 - v8348)
  t120 = zext<?>(v8758)
  t121 = zext<?>(v8766)
  t122 = (v8781 - v8783)
  t123 = (v8793 + v8783)
  t124 = (v8816 + v8733)
  t125 = zext<?>(v8841)
  t126 = zext<?>(v8846)
  t127 = zext<?>(v8854)
  t128 = (v8880 >> 0x1c)
  t129 = zext<?>(v8889)
  t130 = zext<?>(v8892)
  t131 = zext<?>(v8900)
  t132 = zext<?>(v8903)
  t133 = concat(0x0, (((~(v8920) & ~(v8924)) == 1) ? 0x1 : 0x0))
  t134 = concat(0x0, (((~(v8937) & ~(v8941)) == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v8945)
  t136 = zext<?>(v8956)
  t137 = zext<?>(v8964)
  t138 = zext<?>(v8973)
  t139 = zext<?>(v8982)
  t140 = (v8974 << 0x1c)
  t141 = (v9004 >> 0x38)
  t142 = concat(0x0, extract<7:0>(v9006))
  t143 = concat(extract<63:8>(v8893), (((~(v9033) & ~(v9037)) == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v9041)
  t145 = concat(extract<63:8>(v9042), ((v9055 == 1) ? 0x1 : 0x0))
  t146 = concat(0x0, ((((~(v8920) & ~(v8924)) == 1) ? 0x1 : 0x0) & ((v9055 == 1) ? 0x1 : 0x0)))
  t147 = concat(0x0, (((((~(v8920) & ~(v8924)) == 1) ? 0x1 : 0x0) & ((v9055 == 1) ? 0x1 : 0x0)) | (((~(v9033) & ~(v9037)) == 1) ? 0x1 : 0x0)))
  t148 = concat(extract<63:8>(v8957), (((~(v9075) & ~(v9079)) == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v9083)
  t150 = zext<?>(v9092)
  t151 = concat(extract<63:8>(v9093), ((v9106 == 1) ? 0x1 : 0x0))
  t152 = concat(0x0, (extract<7:0>(v9006) + (((((~(v8920) & ~(v8924)) == 1) ? 0x1 : 0x0) & ((v9055 == 1) ? 0x1 : 0x0)) | (((~(v9033) & ~(v9037)) == 1) ? 0x1 : 0x0))))
  t153 = concat(0x0, ((((~(v8937) & ~(v8941)) == 1) ? 0x1 : 0x0) & ((v9106 == 1) ? 0x1 : 0x0)))
  t154 = concat(0x0, (((((~(v8937) & ~(v8941)) == 1) ? 0x1 : 0x0) & ((v9106 == 1) ? 0x1 : 0x0)) | (((~(v9075) & ~(v9079)) == 1) ? 0x1 : 0x0)))
  t155 = concat(0x0, ((((((~(v8937) & ~(v8941)) == 1) ? 0x1 : 0x0) & ((v9106 == 1) ? 0x1 : 0x0)) | (((~(v9075) & ~(v9079)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9006)))
  t156 = concat(0x0, ((extract<7:0>(v9006) + (((((~(v8920) & ~(v8924)) == 1) ? 0x1 : 0x0) & ((v9055 == 1) ? 0x1 : 0x0)) | (((~(v9033) & ~(v9037)) == 1) ? 0x1 : 0x0))) - ((((((~(v8937) & ~(v8941)) == 1) ? 0x1 : 0x0) & ((v9106 == 1) ? 0x1 : 0x0)) | (((~(v9075) & ~(v9079)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9006))))
  t157 = (v8997 & v9156)
  t158 = zext<?>(v9166)
  t159 = (v9167 << 0x38)
  t160 = (v9158 + v8350)
  t161 = (v9184 + v9169)
  t162 = (v9563 - v9200)
  t163 = (v9591 - v9583)
  t164 = (v9601 + v9609)
  t165 = (v9632 & v9648)
  t166 = (v9621 >> 0x28)
  t167 = zext<?>(v9682)
  t168 = zext<?>(v9698)
  t169 = zext<?>(v9722)
  t170 = (v9723 << 0x28)
  t171 = (v9746 + v9754)
  t172 = (v9769 - v9200)
  t173 = (v8441 + v9583)
  t174 = (v9918 * v9920)
  t175 = (v9920 - v9900)
  t176 = (v9926 + v9934)
  t177 = (v10043 - v9878)
  t178 = (v10045 + v4891)
  t179 = (v10087 - v10017)
  t180 = (v10119 + v10111)
  t181 = (v10129 * v10041)
  t182 = (v10131 - v9878)
  t183 = (v10143 - v10017)
  t184 = (v10189 + v10181)
  t185 = -(v10260)
  t186 = (v10278 - v10274)
  t187 = (v10260 + v10294)
  t188 = -(v10294)
  t189 = (v10343 * v10345)
  t190 = (v10374 - v10376)
  t191 = (v10388 + v10376)
  t192 = (v10422 - v10415)
  t193 = (v10432 + v10424)
  t194 = (v10448 + v10442)
  t195 = (v9926 + v10506)
  t196 = (v9922 + v10506)
  t197 = (v10530 - v10484)
  t198 = (v11019 * v11017)
  t199 = (v11025 >> 0x20)
  t200 = (v11034 >> 0x3c)
  t201 = (v11027 >> (zext<64>(extract<7:0>(v11036)) & 0x3f))
  t202 = (v11043 ^ v11021)
  t203 = (v11052 * v11017)
  t204 = (v11059 ^ v11013)
  t205 = (v11015 << 0x30)
  t206 = (v11070 | v10909)
  t207 = (v11084 * v11063)
  t208 = -(v11086)
  t209 = (v11102 * v11063)
  t210 = (v11108 ^ v11013)
  t211 = (v11110 ^ v11104)
  t212 = (v11124 * v11063)
  t213 = (v11130 - v11126)
  t214 = extract<63:56>(v2048)
  t215 = extract<55:48>(v2048)
  t216 = extract<47:40>(v2048)
  t217 = extract<39:32>(v2048)
  t218 = extract<31:24>(v2048)
  t219 = extract<23:16>(v2048)
  t220 = extract<15:8>(v2048)
  t221 = extract<63:56>(v2050)
  t222 = extract<55:48>(v2050)
  t223 = extract<47:40>(v2050)
  t224 = extract<39:32>(v2050)
  t225 = extract<31:24>(v2050)
  t226 = extract<23:16>(v2050)
  t227 = extract<15:8>(v2050)
  t228 = extract<63:56>(v2054)
  t229 = extract<55:48>(v2054)
  t230 = extract<47:40>(v2054)
  t231 = extract<39:32>(v2054)
  t232 = extract<31:24>(v2054)
  t233 = extract<23:16>(v2054)
  t234 = extract<15:8>(v2054)
  t235 = extract<63:56>(v2058)
  t236 = extract<55:48>(v2058)
  t237 = extract<47:40>(v2058)
  t238 = extract<39:32>(v2058)
  t239 = extract<31:24>(v2058)
  t240 = extract<23:16>(v2058)
  t241 = extract<15:8>(v2058)
  t242 = extract<63:56>(v2056)
  t243 = extract<55:48>(v2056)
  t244 = extract<47:40>(v2056)
  t245 = extract<39:32>(v2056)
  t246 = extract<31:24>(v2056)
  t247 = extract<23:16>(v2056)
  t248 = extract<15:8>(v2056)
  t249 = extract<63:56>(v2051)
  t250 = extract<55:48>(v2051)
  t251 = extract<47:40>(v2051)
  t252 = extract<39:32>(v2051)
  t253 = extract<31:24>(v2051)
  t254 = extract<23:16>(v2051)
  t255 = extract<15:8>(v2051)
  t256 = extract<63:56>(v2053)
  t257 = extract<55:48>(v2053)
  t258 = extract<47:40>(v2053)
  t259 = extract<39:32>(v2053)
  t260 = extract<31:24>(v2053)
  t261 = extract<23:16>(v2053)
  t262 = extract<15:8>(v2053)
  t263 = extract<63:56>(v2055)
  t264 = extract<55:48>(v2055)
  t265 = extract<47:40>(v2055)
  t266 = extract<39:32>(v2055)
  t267 = extract<31:24>(v2055)
  t268 = extract<23:16>(v2055)
  t269 = extract<15:8>(v2055)
  t270 = extract<63:56>(v2057)
  t271 = extract<55:48>(v2057)
  t272 = extract<47:40>(v2057)
  t273 = extract<39:32>(v2057)
  t274 = extract<31:24>(v2057)
  t275 = extract<23:16>(v2057)
  t276 = extract<15:8>(v2057)
  t277 = extract<63:56>(v2403)
  t278 = extract<55:48>(v2403)
  t279 = extract<47:40>(v2403)
  t280 = extract<39:32>(v2403)
  t281 = extract<31:24>(v2403)
  t282 = extract<23:16>(v2403)
  t283 = extract<15:8>(v2403)
  t284 = extract<63:56>(v2059)
  t285 = extract<55:48>(v2059)
  t286 = extract<47:40>(v2059)
  t287 = extract<39:32>(v2059)
  t288 = extract<31:24>(v2059)
  t289 = extract<23:16>(v2059)
  t290 = extract<15:8>(v2059)
  t291 = extract<63:56>(v2049)
  t292 = extract<55:48>(v2049)
  t293 = extract<47:40>(v2049)
  t294 = extract<39:32>(v2049)
  t295 = extract<31:24>(v2049)
  t296 = extract<23:16>(v2049)
  t297 = extract<15:8>(v2049)
  t298 = extract<63:56>(v2805)
  t299 = extract<55:48>(v2805)
  t300 = extract<47:40>(v2805)
  t301 = extract<39:32>(v2805)
  t302 = extract<31:24>(v2805)
  t303 = extract<23:16>(v2805)
  t304 = extract<15:8>(v2805)
  t305 = extract<63:56>(v2982)
  t306 = extract<55:48>(v2982)
  t307 = extract<47:40>(v2982)
  t308 = extract<39:32>(v2982)
  t309 = extract<31:24>(v2982)
  t310 = extract<23:16>(v2982)
  t311 = extract<15:8>(v2982)
  t312 = extract<63:56>(v3008)
  t313 = extract<55:48>(v3008)
  t314 = extract<47:40>(v3008)
  t315 = extract<39:32>(v3008)
  t316 = extract<31:24>(v3008)
  t317 = extract<23:16>(v3008)
  t318 = extract<15:8>(v3008)
  t319 = extract<63:56>(v3021)
  t320 = extract<55:48>(v3021)
  t321 = extract<47:40>(v3021)
  t322 = extract<39:32>(v3021)
  t323 = extract<31:24>(v3021)
  t324 = extract<23:16>(v3021)
  t325 = extract<15:8>(v3021)
  t326 = extract<63:56>(v3047)
  t327 = extract<55:48>(v3047)
  t328 = extract<47:40>(v3047)
  t329 = extract<39:32>(v3047)
  t330 = extract<31:24>(v3047)
  t331 = extract<23:16>(v3047)
  t332 = extract<15:8>(v3047)
  t333 = extract<63:56>(v3073)
  t334 = extract<55:48>(v3073)
  t335 = extract<47:40>(v3073)
  t336 = extract<39:32>(v3073)
  t337 = extract<31:24>(v3073)
  t338 = extract<23:16>(v3073)
  t339 = extract<15:8>(v3073)
  t340 = extract<63:56>(v3086)
  t341 = extract<55:48>(v3086)
  t342 = extract<47:40>(v3086)
  t343 = extract<39:32>(v3086)
  t344 = extract<31:24>(v3086)
  t345 = extract<23:16>(v3086)
  t346 = extract<15:8>(v3086)
  t347 = extract<63:56>(v3099)
  t348 = extract<55:48>(v3099)
  t349 = extract<47:40>(v3099)
  t350 = extract<39:32>(v3099)
  t351 = extract<31:24>(v3099)
  t352 = extract<23:16>(v3099)
  t353 = extract<15:8>(v3099)
  t354 = extract<63:56>(v3112)
  t355 = extract<55:48>(v3112)
  t356 = extract<47:40>(v3112)
  t357 = extract<39:32>(v3112)
  t358 = extract<31:24>(v3112)
  t359 = extract<23:16>(v3112)
  t360 = extract<15:8>(v3112)
  t361 = extract<63:56>(v3125)
  t362 = extract<55:48>(v3125)
  t363 = extract<47:40>(v3125)
  t364 = extract<39:32>(v3125)
  t365 = extract<31:24>(v3125)
  t366 = extract<23:16>(v3125)
  t367 = extract<15:8>(v3125)
  t368 = extract<31:0>(v4882)
  t369 = ((extract<7:0>(v4929) & (((v5248 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v4882) & extract<7:0>(v4929)) ^ extract<7:0>(v4882)) ^ 0x1))) ^ (((v5248 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v4882) & extract<7:0>(v4929)) ^ extract<7:0>(v4882)) ^ 0x1)))
  t370 = zext<?>(v5331)
  t371 = extract<63:56>(v5333)
  t372 = extract<55:48>(v5333)
  t373 = extract<47:40>(v5333)
  t374 = extract<39:32>(v5333)
  t375 = extract<31:24>(v5332)
  t376 = extract<23:16>(v5332)
  t377 = extract<15:8>(v5332)
  t378 = extract<63:56>(v7628)
  t379 = extract<55:48>(v7628)
  t380 = extract<47:40>(v7628)
  t381 = extract<39:32>(v7628)
  t382 = extract<31:24>(v7628)
  t383 = extract<23:16>(v7628)
  t384 = extract<15:8>(v7628)
  t385 = extract<63:56>(v7905)
  t386 = extract<55:48>(v7905)
  t387 = extract<47:40>(v7905)
  t388 = extract<39:32>(v7905)
  t389 = extract<31:24>(v7905)
  t390 = extract<23:16>(v7905)
  t391 = extract<15:8>(v7905)
  t392 = extract<31:0>(v7996)
  t393 = (v7998 & 0x3fffff)
  t394 = (v8009 & 0x1f1604)
  t395 = (v8012 + v8012)
  t396 = extract<31:0>((0x3f1604 + v7996))
  t397 = (v8029 & 0x3fffff)
  t398 = -(v8020)
  t399 = extract<31:0>((v7996 + v8041))
  t400 = (v8049 + 0x3f1604)
  t401 = (v8052 & 0x3fffff)
  t402 = extract<31:0>(v8071)
  t403 = (v8078 & 0x3fffff)
  t404 = (extract<31:0>(v8091) & 0xde5db)
  t405 = (v8061 - v8032)
  t406 = (v8032 - v8001)
  t407 = ((extract<31:0>(v8071) + 0x6f2ed) + zext<?>(v8125))
  t408 = (v8131 - v8098)
  t409 = (v8142 - extract<31:0>(v8121))
  t410 = (v8151 & 0x3fffff)
  t411 = (extract<31:0>(v8193) & 0x92860)
  t412 = (v8131 & 0x3fffff)
  t413 = (v8098 + extract<31:0>(v8121))
  t414 = (extract<31:0>(v8232) & extract<31:0>(v8121))
  t415 = (v8176 - v8208)
  t416 = (extract<31:0>(v8257) | v8234)
  t417 = (v8259 | v8200)
  t418 = (v8208 - v8081)
  t419 = (extract<31:0>(v8186) + zext<?>(v8277))
  t420 = (v8283 - v8267)
  t421 = (v8292 + 0x49430)
  t422 = extract<63:56>(v8326)
  t423 = extract<55:48>(v8326)
  t424 = extract<47:40>(v8326)
  t425 = extract<39:32>(v8326)
  t426 = extract<31:24>(v8326)
  t427 = extract<23:16>(v8326)
  t428 = extract<15:8>(v8326)
  t429 = extract<63:56>(v8533)
  t430 = extract<55:48>(v8533)
  t431 = extract<47:40>(v8533)
  t432 = extract<39:32>(v8533)
  t433 = extract<31:24>(v8533)
  t434 = extract<23:16>(v8533)
  t435 = extract<15:8>(v8533)
  t436 = extract<63:56>(v8712)
  t437 = extract<55:48>(v8712)
  t438 = extract<47:40>(v8712)
  t439 = extract<39:32>(v8712)
  t440 = extract<31:24>(v8712)
  t441 = extract<23:16>(v8712)
  t442 = extract<15:8>(v8712)
  t443 = extract<63:56>(v8733)
  t444 = extract<55:48>(v8733)
  t445 = extract<47:40>(v8733)
  t446 = extract<39:32>(v8733)
  t447 = extract<31:24>(v8733)
  t448 = extract<23:16>(v8733)
  t449 = extract<15:8>(v8733)
  t450 = extract<31:0>(v8756)
  t451 = extract<63:56>(v8797)
  t452 = extract<55:48>(v8797)
  t453 = extract<47:40>(v8797)
  t454 = extract<39:32>(v8797)
  t455 = extract<31:24>(v8797)
  t456 = extract<23:16>(v8797)
  t457 = extract<15:8>(v8797)
  t458 = extract<31:0>(v8769)
  t459 = (v8841 & 0xfffffff)
  t460 = (v8766 & 0xfffffff)
  t461 = extract<31:0>(v8882)
  t462 = (v8889 & 0xfffffff)
  t463 = (v8846 - v8854)
  t464 = -(v8854)
  t465 = (v8900 + extract<31:0>(v8926))
  t466 = (v8945 & 0xfffffff)
  t467 = (v8945 - v8903)
  t468 = (v8964 - extract<31:0>(v8943))
  t469 = (0xfffffff & v8973)
  t470 = (v8892 - v8956)
  t471 = extract<31:0>(v8926)
  t472 = (v9041 & 0xfffffff)
  t473 = (v8982 - v8956)
  t474 = (v8903 + extract<31:0>(v8943))
  t475 = -(v9083)
  t476 = (v9092 & 0xfffffff)
  t477 = ((extract<7:0>(v9006) + (((((~(v8920) & ~(v8924)) == 1) ? 0x1 : 0x0) & ((v9055 == 1) ? 0x1 : 0x0)) | (((~(v9033) & ~(v9037)) == 1) ? 0x1 : 0x0))) - ((((((~(v8937) & ~(v8941)) == 1) ? 0x1 : 0x0) & ((v9106 == 1) ? 0x1 : 0x0)) | (((~(v9075) & ~(v9079)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9006)))
  t478 = zext<?>(v9165)
  t479 = extract<63:56>(v9434)
  t480 = extract<55:48>(v9434)
  t481 = extract<47:40>(v9434)
  t482 = extract<39:32>(v9434)
  t483 = extract<31:24>(v9434)
  t484 = extract<23:16>(v9434)
  t485 = extract<15:8>(v9434)
  t486 = extract<63:56>(v9447)
  t487 = extract<55:48>(v9447)
  t488 = extract<47:40>(v9447)
  t489 = extract<39:32>(v9447)
  t490 = extract<31:24>(v9447)
  t491 = extract<23:16>(v9447)
  t492 = extract<15:8>(v9447)
  t493 = extract<63:56>(v9471)
  t494 = extract<55:48>(v9471)
  t495 = extract<47:40>(v9471)
  t496 = extract<39:32>(v9471)
  t497 = extract<31:24>(v9471)
  t498 = extract<23:16>(v9471)
  t499 = extract<15:8>(v9471)
  t500 = extract<31:0>(v9673)
  t501 = (extract<31:0>(v9673) + zext<?>(v9692))
  t502 = (v9698 - (v9682 + zext<?>(v9716)))
  t503 = extract<63:56>(v9733)
  t504 = extract<55:48>(v9733)
  t505 = extract<47:40>(v9733)
  t506 = extract<39:32>(v9733)
  t507 = extract<31:24>(v9733)
  t508 = extract<23:16>(v9733)
  t509 = extract<15:8>(v9733)
  t510 = extract<63:56>(v9857)
  t511 = extract<55:48>(v9857)
  t512 = extract<47:40>(v9857)
  t513 = extract<39:32>(v9857)
  t514 = extract<31:24>(v9857)
  t515 = extract<23:16>(v9857)
  t516 = extract<15:8>(v9857)
  t517 = extract<63:56>(v10322)
  t518 = extract<55:48>(v10322)
  t519 = extract<47:40>(v10322)
  t520 = extract<39:32>(v10322)
  t521 = extract<31:24>(v10322)
  t522 = extract<23:16>(v10322)
  t523 = extract<15:8>(v10322)
  t524 = extract<63:56>(v10355)
  t525 = extract<55:48>(v10355)
  t526 = extract<47:40>(v10355)
  t527 = extract<39:32>(v10355)
  t528 = extract<31:24>(v10355)
  t529 = extract<23:16>(v10355)
  t530 = extract<15:8>(v10355)
  t531 = extract<63:56>(v10392)
  t532 = extract<55:48>(v10392)
  t533 = extract<47:40>(v10392)
  t534 = extract<39:32>(v10392)
  t535 = extract<31:24>(v10392)
  t536 = extract<23:16>(v10392)
  t537 = extract<15:8>(v10392)
  t538 = extract<63:56>(v10456)
  t539 = extract<55:48>(v10456)
  t540 = extract<47:40>(v10456)
  t541 = extract<39:32>(v10456)
  t542 = extract<31:24>(v10456)
  t543 = extract<23:16>(v10456)
  t544 = extract<15:8>(v10456)
  t545 = extract<63:56>(v10891)
  t546 = extract<55:48>(v10891)
  t547 = extract<47:40>(v10891)
  t548 = extract<39:32>(v10891)
  t549 = extract<31:24>(v10891)
  t550 = extract<23:16>(v10891)
  t551 = extract<15:8>(v10891)
  t552 = extract<63:56>(v10899)
  t553 = extract<55:48>(v10899)
  t554 = extract<47:40>(v10899)
  t555 = extract<39:32>(v10899)
  t556 = extract<31:24>(v10899)
  t557 = extract<23:16>(v10899)
  t558 = extract<15:8>(v10899)
  t559 = extract<63:56>(v10931)
  t560 = extract<55:48>(v10931)
  t561 = extract<47:40>(v10931)
  t562 = extract<39:32>(v10931)
  t563 = extract<31:24>(v10931)
  t564 = extract<23:16>(v10931)
  t565 = extract<15:8>(v10931)
  t566 = extract<63:56>(v10929)
  t567 = extract<55:48>(v10929)
  t568 = extract<47:40>(v10929)
  t569 = extract<39:32>(v10929)
  t570 = extract<31:24>(v10929)
  t571 = extract<23:16>(v10929)
  t572 = extract<15:8>(v10929)
  t573 = extract<7:0>(v11077)
  t574 = (0x2 * extract<7:0>(v11077))
  t575 = (0x3 * extract<7:0>(v11077))
  t576 = (0x4 * extract<7:0>(v11077))
  t577 = (0x5 * extract<7:0>(v11077))
  t578 = (0x6 * extract<7:0>(v11077))
  t579 = (0x7 * extract<7:0>(v11077))
  t580 = (0x8 * extract<7:0>(v11077))
  t581 = (0x9 * extract<7:0>(v11077))
  t582 = (0xa * extract<7:0>(v11077))
  t583 = (0xb * extract<7:0>(v11077))
  t584 = (0xc * extract<7:0>(v11077))
  t585 = (0xd * extract<7:0>(v11077))
  t586 = (0xe * extract<7:0>(v11077))
  t587 = (0xf * extract<7:0>(v11077))
  t588 = (0x10 * extract<7:0>(v11077))
  t589 = (0x11 * extract<7:0>(v11077))
  t590 = (0x12 * extract<7:0>(v11077))
  t591 = (0x13 * extract<7:0>(v11077))
  t592 = (0x14 * extract<7:0>(v11077))
  t593 = (0x15 * extract<7:0>(v11077))
  t594 = (0x16 * extract<7:0>(v11077))
  t595 = (0x17 * extract<7:0>(v11077))
  t596 = (0x18 * extract<7:0>(v11077))
  t597 = (0x19 * extract<7:0>(v11077))
  t598 = (0x1a * extract<7:0>(v11077))
  t599 = (0x1b * extract<7:0>(v11077))
  t600 = (0x1c * extract<7:0>(v11077))
  t601 = (0x1d * extract<7:0>(v11077))
  t602 = (0x1e * extract<7:0>(v11077))
  t603 = (0x1f * extract<7:0>(v11077))
  t604 = (0x20 * extract<7:0>(v11077))
  t605 = (0x21 * extract<7:0>(v11077))
  t606 = (0x22 * extract<7:0>(v11077))
  t607 = (0x23 * extract<7:0>(v11077))
  t608 = (0x24 * extract<7:0>(v11077))
  t609 = (0x25 * extract<7:0>(v11077))
  t610 = (0x26 * extract<7:0>(v11077))
  t611 = (0x27 * extract<7:0>(v11077))
  t612 = (0x28 * extract<7:0>(v11077))
  t613 = (0x29 * extract<7:0>(v11077))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142440b49: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416ad5a3: mov rbp, rsp
    rbp = v2770;

    // 0x1416ad5ad: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1416ad5b8: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1416ad5c4: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1416ad5eb: mov rdi, rdx
    rdi = v2846;

    // 0x1416ad5f2: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x1416ad622: mov rsi, rdx
    rsi = v2910;

    // 0x1416ad636: mov rcx, r8
    rcx = v2927;

    // 0x1416ad649: or rsi, rdi
    rsi = v2912;

    // 0x1416ad64c: imul rdx, rsi
    rdx = v2947;

    // 0x1416ad656: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1416ad668: mov r13, qword ptr [r12 + 0x50]
    r13 = v2054;

    // 0x1416ad674: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x1416ad683: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1416ad692: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1416ad69e: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1416ad6aa: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x1416ad6b9: mov r14, qword ptr [r12 + 0x120]
    r14 = v2057;

    // 0x1416ad6c8: mov r15, qword ptr [r12 + 0x150]
    r15 = v2403;

    // 0x1416ad6d7: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x1416ad6e6: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1416ad710: mov rcx, r8
    rcx = v2927;

    // 0x1416ad723: imul rdx, rsi
    rdx = v3172;

    // 0x1416ad748: mov r13, r8
    r13 = v2927;

    // 0x1416ad74f: mov rcx, r8
    rcx = v2927;

    // 0x1416ad762: imul rdx, rsi
    rdx = v3247;

    // 0x1416ad787: mov rcx, r8
    rcx = v2927;

    // 0x1416ad79a: imul rdx, rsi
    rdx = v3309;

    // 0x1416ad7bf: mov rcx, r8
    rcx = v2927;

    // 0x1416ad7d2: imul rdx, rsi
    rdx = v3371;

    // 0x1416ad7f7: mov rcx, r8
    rcx = v2927;

    // 0x1416ad80a: imul rdx, rsi
    rdx = v3433;

    // 0x1416ad82f: mov rcx, r8
    rcx = v2927;

    // 0x1416ad842: imul rdx, rsi
    rdx = v3495;

    // 0x1416ad867: mov rcx, r8
    rcx = v2927;

    // 0x1416ad86d: mov r10, rax
    r10 = v3538;

    // 0x1416ad8b2: mov r8, qword ptr [rbp - 0x98]
    r8 = v3034;

    // 0x1416ad8cc: imul rax, rsi
    rax = v3570;

    // 0x1416ad8d0: imul rdi, rsi
    rdi = v3628;

    // 0x1416ad8ee: mov r8, rdx
    r8 = v3681;

    // 0x1416ad922: mov rdi, r9
    rdi = v2818;

    // 0x1416ad931: mov rax, r13
    rax = v3222;

    // 0x1416ad944: mov rdx, rax
    rdx = v3780;

    // 0x1416ad947: imul rdx, rsi
    rdx = v3788;

    // 0x1416ad94b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2982;

    // 0x1416ad94f: sub rsi, rdx
    rsi = t1;

    // 0x1416ad952: sub rsi, r11
    rsi = t2;

    // 0x1416ad955: sub rsi, r10
    rsi = t3;

    // 0x1416ad958: add rsi, rcx
    rsi = t4;

    // 0x1416ad968: mov r9, qword ptr [rbp - 0x18]
    r9 = v2880;

    // 0x1416ad970: sub rax, rsi
    rax = v3828;

    // 0x1416ad973: add r10, rsi
    r10 = v3855;

    // 0x1416ad97b: add r10, rax
    r10 = v3877;

    // 0x1416ad9c6: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3060;

    // 0x1416ad9ca: mov rdx, rdi
    rdx = v3970;

    // 0x1416ad9e5: mov rax, r12
    rax = v4006;

    // 0x1416ad9f3: mov r14, r8
    r14 = v4019;

    // 0x1416ada05: add r14, rcx
    r14 = v4032;

    // 0x1416ada08: mov rcx, r14
    rcx = v4047;

    // 0x1416ada0b: add r14, rax
    r14 = v4012;

    // 0x1416ada26: add rbx, rax
    rbx = v4071;

    // 0x1416ada6b: mov rax, r15
    rax = v4118;

    // 0x1416adab4: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3060;

    // 0x1416adae4: mov rdx, r15
    rdx = v4118;

    // 0x1416adaed: mov r8, qword ptr [rbp - 0x70]
    r8 = v4100;

    // 0x1416adb0e: mov r12, qword ptr [rbp - 0x28]
    r12 = v3652;

    // 0x1416adb12: mov r13, qword ptr [rbp - 0x80]
    r13 = v3681;

    // 0x1416adb94: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3742;

    // 0x1416adb9e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2927;

    // 0x1416adbbf: mov rdx, rsi
    rdx = v4684;

    // 0x1416adbd8: add r9, rax
    r9 = v4717;

    // 0x1416adbe8: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3034;

    // 0x1416adbef: mov r14, rdx
    r14 = v4742;

    // 0x1416adc05: imul rcx, qword ptr [rbp - 0x50]
    rcx = v4764;

    // 0x1416adc5e: mov rax, qword ptr [rbp - 0x90]
    rax = v3073;

    // 0x1416adc65: sub rcx, rax
    rcx = t5;

    // 0x1416adc68: shr rcx, 0x3f
    rcx = t6;

    // 0x1416adc8a: add rdx, rax
    rdx = t7;

    // 0x1416adc8d: mov rdi, rax
    rdi = v4872;

    // 0x1416adc90: add rdx, rsi
    rdx = t8;

    // 0x1416adc93: shr rdx, 0x3f
    rdx = t9;

    // 0x1416adc97: mov ebx, ecx
    rbx = t10;

    // 0x1416adc99: and bl, dl
    rbx = t11;

    // 0x1416adc9b: xor bl, cl
    rbx = t12;

    // 0x1416adca7: mov r11, rax
    r11 = v4872;

    // 0x1416adcaa: xor r11, r10
    r11 = t13;

    // 0x1416adcad: imul r11, r10
    r11 = t14;

    // 0x1416adcb1: mov rcx, r11
    rcx = v4964;

    // 0x1416adcb4: shr rcx, 0x3c
    rcx = t15;

    // 0x1416adcb8: mov rsi, r11
    rsi = v4964;

    // 0x1416adcbb: shr rsi, 0x20
    rsi = t16;

    // 0x1416adcbf: shr rsi, cl
    rsi = t17;

    // 0x1416adcc2: xor rsi, r11
    rsi = t18;

    // 0x1416adccf: xor rax, r8
    rax = t19;

    // 0x1416adcd2: imul rax, r8
    rax = t20;

    // 0x1416adcd6: mov rcx, rax
    rcx = v5009;

    // 0x1416adcd9: shr rcx, 0x3c
    rcx = t21;

    // 0x1416adcdd: mov r11, rax
    r11 = v5009;

    // 0x1416adce0: shr r11, 0x20
    r11 = t22;

    // 0x1416adce4: shr r11, cl
    r11 = t23;

    // 0x1416adce7: imul rsi, r10
    rsi = t24;

    // 0x1416adceb: xor r11, rax
    r11 = t25;

    // 0x1416adcee: imul r11, r8
    r11 = t26;

    // 0x1416adcf2: xor r11, rsi
    r11 = t27;

    // 0x1416adcff: mov r10, rdi
    r10 = v4919;

    // 0x1416add02: mov r8, rdi
    r8 = v4919;

    // 0x1416add05: xor r10, rax
    r10 = t28;

    // 0x1416add08: imul r10, rax
    r10 = t29;

    // 0x1416add0c: mov rcx, r10
    rcx = v5073;

    // 0x1416add0f: shr rcx, 0x3c
    rcx = t30;

    // 0x1416add13: mov rdi, r10
    rdi = v5073;

    // 0x1416add16: shr rdi, 0x20
    rdi = t31;

    // 0x1416add1a: shr rdi, cl
    rdi = t32;

    // 0x1416add27: xor rcx, r11
    rcx = t33;

    // 0x1416add2a: xor rdi, r10
    rdi = t34;

    // 0x1416add2d: imul rdi, rax
    rdi = t35;

    // 0x1416add31: xor rdi, rsi
    rdi = t36;

    // 0x1416add3e: xor r10, rdi
    r10 = t37;

    // 0x1416add41: or r10, rcx
    r10 = t38;

    // 0x1416add4e: mov rdi, r8
    rdi = v5064;

    // 0x1416add51: xor rdi, rax
    rdi = t39;

    // 0x1416add54: imul rdi, rax
    rdi = t40;

    // 0x1416add58: mov rcx, rdi
    rcx = v5156;

    // 0x1416add5b: shr rcx, 0x3c
    rcx = t41;

    // 0x1416add5f: mov r11, rdi
    r11 = v5156;

    // 0x1416add62: shr r11, 0x20
    r11 = t42;

    // 0x1416add66: shr r11, cl
    r11 = t43;

    // 0x1416add69: xor r11, rdi
    r11 = t44;

    // 0x1416add6c: imul r11, rax
    r11 = t45;

    // 0x1416add70: xor r11, rsi
    r11 = t46;

    // 0x1416add7d: xor rax, r11
    rax = t47;

    // 0x1416add83: mov r11, qword ptr [rbp - 0x18]
    r11 = v2880;

    // 0x1416add8b: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4776;

    // 0x1416add8f: add rsi, r15
    rsi = v5226;

    // 0x1416add92: xor bl, 1
    rbx = t48;

    // 0x1416add95: or rax, r10
    rax = t49;

    // 0x1416add98: mov rax, qword ptr [rbp - 0x80]
    rax = v4626;

    // 0x1416add9c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4698;

    // 0x1416addc0: setne al
    rax = t50;

    // 0x1416addc6: sub r12, r15
    r12 = v5284;

    // 0x1416addd6: and al, bl
    rax = t51;

    // 0x1416addd8: and dl, al
    rdx = t52;

    // 0x1416addda: xor dl, al
    rdx = t53;

    // 0x1416adddc: movzx r9d, dl
    r9 = t54;

    // 0x1416adde0: imul r13, r9
    r13 = t55;

    // 0x1416adde4: add rcx, r13
    rcx = t56;

    // 0x1416adde7: mov r14, qword ptr [rbp - 0x10]
    r14 = v2846;

    // 0x1416addfa: mov r15, qword ptr [rbp - 0x98]
    r15 = v3034;

    // 0x1416ade01: mov rcx, r15
    rcx = v5366;

    // 0x1416ade04: mov r10, qword ptr [rbp - 0x68]
    r10 = v2995;

    // 0x1416ade15: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3742;

    // 0x1416ade56: mov r8, qword ptr [rbp - 0x30]
    r8 = v4833;

    // 0x1416ade6a: mov r8, qword ptr [rbp - 0x50]
    r8 = v3744;

    // 0x1416ade6e: imul rax, r8
    rax = v5401;

    // 0x1416ade7e: mov r12, r11
    r12 = v5220;

    // 0x1416ade85: add rax, rsi
    rax = v5487;

    // 0x1416ade88: sub rdx, rsi
    rdx = v5479;

    // 0x1416ade9c: imul rdi, r9
    rdi = t57;

    // 0x1416adea0: add rcx, rdi
    rcx = t58;

    // 0x1416adea7: mov r10, r14
    r10 = v5347;

    // 0x1416aded8: imul rdx, r8
    rdx = v5586;

    // 0x1416adedc: mov r14, r8
    r14 = v5457;

    // 0x1416adef2: mov r8, rdx
    r8 = v5600;

    // 0x1416adf0f: mov r13, qword ptr [rbp - 0x20]
    r13 = v2861;

    // 0x1416adf20: mov rsi, rdx
    rsi = v5658;

    // 0x1416adf37: sub rcx, rax
    rcx = v5682;

    // 0x1416adf47: imul rdx, r9
    rdx = t59;

    // 0x1416adf4b: add rsi, rdx
    rsi = t60;

    // 0x1416adf51: add r8, rax
    r8 = v5720;

    // 0x1416adf58: add r8, rsi
    r8 = v5728;

    // 0x1416adf96: sub r15, rdi
    r15 = v5366;

    // 0x1416adf9c: imul rax, r14
    rax = v5805;

    // 0x1416adfb6: add rax, rdi
    rax = v5813;

    // 0x1416adfbd: add rax, rdx
    rax = v5850;

    // 0x1416adfc0: sub rsi, rdx
    rsi = v5842;

    // 0x1416adfd4: add rdx, rax
    rdx = v5862;

    // 0x1416adfe8: mov rsi, rdi
    rsi = v5556;

    // 0x1416adfeb: mov r10, rdi
    r10 = v5556;

    // 0x1416adfee: xor rsi, rax
    rsi = v5911;

    // 0x1416adff5: mov rcx, rsi
    rcx = v5924;

    // 0x1416adffc: mov rdx, rsi
    rdx = v5924;

    // 0x1416ae010: mov r8, r10
    r8 = v5915;

    // 0x1416ae013: xor r8, rdi
    r8 = v5953;

    // 0x1416ae01a: mov rcx, r8
    rcx = v5964;

    // 0x1416ae021: mov r9, r8
    r9 = v5964;

    // 0x1416ae053: mov rdi, r10
    rdi = v5915;

    // 0x1416ae056: xor rdi, rsi
    rdi = v6032;

    // 0x1416ae05d: mov rcx, rdi
    rcx = v6043;

    // 0x1416ae064: mov r8, rdi
    r8 = v6043;

    // 0x1416ae08f: mov r8, r10
    r8 = v5915;

    // 0x1416ae092: xor r8, rsi
    r8 = v6099;

    // 0x1416ae099: mov rcx, r8
    rcx = v6110;

    // 0x1416ae0a0: mov r9, r8
    r9 = v6110;

    // 0x1416ae0d4: mov r8, r10
    r8 = v5915;

    // 0x1416ae0d7: xor r8, rdi
    r8 = v6182;

    // 0x1416ae0de: mov rcx, r8
    rcx = v6193;

    // 0x1416ae0e5: mov r9, r8
    r9 = v6193;

    // 0x1416ae10b: mov r9, rdx
    r9 = v6257;

    // 0x1416ae118: mov r8, r10
    r8 = v5915;

    // 0x1416ae11b: xor r8, rdx
    r8 = v6261;

    // 0x1416ae122: mov rcx, r8
    rcx = v6272;

    // 0x1416ae129: mov rdi, r8
    rdi = v6272;

    // 0x1416ae136: mov r11, r9
    r11 = v6301;

    // 0x1416ae14e: mov r8, r10
    r8 = v5915;

    // 0x1416ae151: xor r8, rsi
    r8 = v6332;

    // 0x1416ae158: mov rcx, r8
    rcx = v6343;

    // 0x1416ae15f: mov rdx, r8
    rdx = v6343;

    // 0x1416ae166: shr rdx, cl
    rdx = v6358;

    // 0x1416ae17d: mov r8, r10
    r8 = v5915;

    // 0x1416ae180: xor r8, rsi
    r8 = v6390;

    // 0x1416ae187: mov rcx, r8
    rcx = v6401;

    // 0x1416ae18e: mov r9, r8
    r9 = v6401;

    // 0x1416ae1bc: mov r8, rsi
    r8 = v6459;

    // 0x1416ae1c3: mov rsi, rbx
    rsi = v5382;

    // 0x1416ae1ce: mov r13, rsi
    r13 = v6472;

    // 0x1416ae1e2: sub rsi, rax
    rsi = v6507;

    // 0x1416ae1e5: imul rsi, rdi
    rsi = v6509;

    // 0x1416ae200: mov r8, r10
    r8 = v5915;

    // 0x1416ae203: mov r11, r10
    r11 = v5915;

    // 0x1416ae20d: xor r8, rdi
    r8 = v6541;

    // 0x1416ae214: mov rcx, r8
    rcx = v6565;

    // 0x1416ae21b: mov r9, r8
    r9 = v6565;

    // 0x1416ae24b: mov r10, rcx
    r10 = v6646;

    // 0x1416ae258: mov r8, r11
    r8 = v6545;

    // 0x1416ae25b: xor r8, rdi
    r8 = v6650;

    // 0x1416ae262: mov rcx, r8
    rcx = v6661;

    // 0x1416ae269: mov r9, r8
    r9 = v6661;

    // 0x1416ae288: add rsi, rax
    rsi = v6517;

    // 0x1416ae29f: add rax, rsi
    rax = v6728;

    // 0x1416ae2ac: mov r15, qword ptr [rbp - 0xd8]
    r15 = v5353;

    // 0x1416ae2b3: mov rdx, r15
    rdx = v6768;

    // 0x1416ae2b6: xor rdx, rdi
    rdx = v6766;

    // 0x1416ae2bd: mov rcx, rdx
    rcx = v6779;

    // 0x1416ae2c4: mov rsi, rdx
    rsi = v6779;

    // 0x1416ae2db: mov r9, r15
    r9 = v6768;

    // 0x1416ae2de: xor r9, r8
    r9 = v6815;

    // 0x1416ae2e5: mov rcx, r9
    rcx = v6826;

    // 0x1416ae2ec: mov rdx, r9
    rdx = v6826;

    // 0x1416ae30e: mov r8, r15
    r8 = v6768;

    // 0x1416ae311: xor r8, rdi
    r8 = v6877;

    // 0x1416ae318: mov rcx, r8
    rcx = v6888;

    // 0x1416ae31f: mov r9, r8
    r9 = v6888;

    // 0x1416ae350: mov r8, r12
    r8 = v5495;

    // 0x1416ae381: mov r8, r15
    r8 = v6768;

    // 0x1416ae384: xor r8, rdi
    r8 = v7007;

    // 0x1416ae38b: mov rcx, r8
    rcx = v7018;

    // 0x1416ae392: mov r9, r8
    r9 = v7018;

    // 0x1416ae3c3: mov r8, r15
    r8 = v6768;

    // 0x1416ae3c6: xor r8, rdi
    r8 = v7084;

    // 0x1416ae3cd: mov rcx, r8
    rcx = v7095;

    // 0x1416ae3d4: mov r9, r8
    r9 = v7095;

    // 0x1416ae3e3: mov r12, rsi
    r12 = v7126;

    // 0x1416ae3f3: sub r9, r14
    r9 = v7153;

    // 0x1416ae40d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3060;

    // 0x1416ae411: mov r9, rsi
    r9 = v7181;

    // 0x1416ae414: xor r9, r8
    r9 = v7179;

    // 0x1416ae41b: mov rcx, r9
    rcx = v7192;

    // 0x1416ae422: mov rdi, r9
    rdi = v7192;

    // 0x1416ae436: mov r11, rsi
    r11 = v7181;

    // 0x1416ae439: xor r11, r10
    r11 = v7221;

    // 0x1416ae440: mov rcx, r11
    rcx = v7232;

    // 0x1416ae447: mov rbx, r11
    rbx = v7232;

    // 0x1416ae479: mov r10, rsi
    r10 = v7181;

    // 0x1416ae47c: xor r10, r9
    r10 = v7299;

    // 0x1416ae483: mov rcx, r10
    rcx = v7310;

    // 0x1416ae48a: mov r11, r10
    r11 = v7310;

    // 0x1416ae4b5: xor rsi, r10
    rsi = v7366;

    // 0x1416ae4bc: mov rcx, rsi
    rcx = v7375;

    // 0x1416ae4c3: mov rbx, rsi
    rbx = v7375;

    // 0x1416ae4f2: mov r10, qword ptr [rbp - 0x10]
    r10 = v2846;

    // 0x1416ae4f9: lea rdi, [rax + r14]
    rdi = v6758;

    // 0x1416ae4fd: add rdi, rdx
    rdi = v7464;

    // 0x1416ae528: mov r9, rcx
    r9 = v7519;

    // 0x1416ae52b: add rdi, r8
    rdi = v7466;

    // 0x1416ae542: add rax, r14
    rax = v7546;

    // 0x1416ae545: add rax, rdx
    rax = v7554;

    // 0x1416ae548: add rax, r8
    rax = v7562;

    // 0x1416ae55c: mov r10, r9
    r10 = v7526;

    // 0x1416ae563: add rdx, rcx
    rdx = v7580;

    // 0x1416ae56a: mov rax, qword ptr [rbp - 0xa0]
    rax = v2805;

    // 0x1416ae571: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3073;

    // 0x1416ae578: sub rax, rdx
    rax = t61;

    // 0x1416ae57b: mov r8, qword ptr [rbp - 0x30]
    r8 = v6301;

    // 0x1416ae57f: mov rdi, r8
    rdi = v7636;

    // 0x1416ae586: mov r9, rax
    r9 = v7628;

    // 0x1416ae590: mov r14, qword ptr [rbp - 0x70]
    r14 = v6692;

    // 0x1416ae594: or r14, qword ptr [rbp - 0x48]
    r14 = v6489;

    // 0x1416ae5a1: mov rax, r15
    rax = v6768;

    // 0x1416ae5a7: add rdx, rdi
    rdx = v7626;

    // 0x1416ae5aa: sub rax, rdx
    rax = t62;

    // 0x1416ae5ad: imul rax, r14
    rax = v7700;

    // 0x1416ae5be: mov rsi, r15
    rsi = v6768;

    // 0x1416ae5c4: add rdi, rax
    rdi = v7708;

    // 0x1416ae5c7: sub r9, rdi
    r9 = t63;

    // 0x1416ae5ca: sub rsi, rdx
    rsi = t62;

    // 0x1416ae5d9: sub r15, rdx
    r15 = t62;

    // 0x1416ae5dc: lea rcx, [rdx + rax]
    rcx = t64;

    // 0x1416ae5e0: sub rsi, rax
    rsi = t65;

    // 0x1416ae5e3: sub r15, rax
    r15 = t66;

    // 0x1416ae5eb: add rcx, rsi
    rcx = v7805;

    // 0x1416ae5ee: sub r9, rsi
    r9 = v7757;

    // 0x1416ae5f1: sub r15, rsi
    r15 = v7815;

    // 0x1416ae5f4: mov rax, r9
    rax = v7835;

    // 0x1416ae5fb: add rcx, rax
    rcx = v7827;

    // 0x1416ae5fe: sub r15, rax
    r15 = v7843;

    // 0x1416ae601: sub r9, rax
    r9 = v7835;

    // 0x1416ae608: add rcx, r15
    rcx = v7857;

    // 0x1416ae60b: sub r9, r15
    r9 = v7873;

    // 0x1416ae612: add r9, rcx
    r9 = v7885;

    // 0x1416ae630: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2982;

    // 0x1416ae634: sub rdx, rcx
    rdx = t67;

    // 0x1416ae641: lea rsi, [rdx + rax]
    rsi = t68;

    // 0x1416ae649: add rcx, rsi
    rcx = v7926;

    // 0x1416ae64c: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3099;

    // 0x1416ae653: sub r8, rcx
    r8 = t69;

    // 0x1416ae656: add r8, rax
    r8 = t70;

    // 0x1416ae659: mov r11, r14
    r11 = v7659;

    // 0x1416ae65c: imul r11, r8
    r11 = v7980;

    // 0x1416ae666: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3125;

    // 0x1416ae66d: mov edi, r12d
    rdi = t71;

    // 0x1416ae670: and edi, r13d
    rdi = t72;

    // 0x1416ae673: mov ecx, r12d
    rcx = t73;

    // 0x1416ae676: and ecx, 0x1f1604
    rcx = t74;

    // 0x1416ae67c: add ecx, ecx
    rcx = t75;

    // 0x1416ae67e: lea r10d, [r12 + 0x3f1604]
    r10 = t76;

    // 0x1416ae686: and r10d, r13d
    r10 = t77;

    // 0x1416ae689: neg ecx
    rcx = t78;

    // 0x1416ae68b: lea eax, [r12 + rcx]
    rax = t79;

    // 0x1416ae68f: add eax, 0x3f1604
    rax = t80;

    // 0x1416ae694: and eax, r13d
    rax = t81;

    // 0x1416ae697: mov rcx, r12
    rcx = v7996;

    // 0x1416ae69a: shr rcx, 0x16
    rcx = t82;

    // 0x1416ae69e: mov r9d, ecx
    r9 = t83;

    // 0x1416ae6a1: and r9d, r13d
    r9 = t84;

    // 0x1416ae6a4: mov rbx, r12
    rbx = v7996;

    // 0x1416ae6a7: shr rbx, 0x15
    rbx = t85;

    // 0x1416ae6ab: and ebx, 0xde5db
    rbx = t86;

    // 0x1416ae6b7: seta r14b
    r14 = t87;

    // 0x1416ae6be: adc ecx, 0x6f2ed
    rcx = t88;

    // 0x1416ae6c4: mov edi, ecx
    rdi = t88;

    // 0x1416ae6c6: sub edi, ebx
    rdi = t89;

    // 0x1416ae6c8: sub edi, r14d
    rdi = t90;

    // 0x1416ae6cb: mov r15d, edi
    r15 = t90;

    // 0x1416ae6ce: shl rdi, 0x16
    rdi = t91;

    // 0x1416ae6d2: or rax, rdi
    rax = t92;

    // 0x1416ae6d5: and r15d, r13d
    r15 = t93;

    // 0x1416ae6d8: mov r10, r12
    r10 = v7996;

    // 0x1416ae6db: shr r10, 0x2c
    r10 = t94;

    // 0x1416ae6df: shr r12, 0x2b
    r12 = t95;

    // 0x1416ae6e3: and r12d, 0x92860
    r12 = t96;

    // 0x1416ae6ea: and ecx, r13d
    rcx = t97;

    // 0x1416ae6f0: add ebx, r14d
    rbx = t98;

    // 0x1416ae6f3: sete r13b
    r13 = t99;

    // 0x1416ae6f7: and r13d, r14d
    r13 = t100;

    // 0x1416ae6ff: seta bl
    rbx = t101;

    // 0x1416ae702: or ebx, r13d
    rbx = t102;

    // 0x1416ae705: or ebx, r12d
    rbx = t103;

    // 0x1416ae70b: adc r10d, 0
    r10 = t104;

    // 0x1416ae70f: sub r10d, ebx
    r10 = t105;

    // 0x1416ae712: add r10d, 0x49430
    r10 = t106;

    // 0x1416ae719: shl r10, 0x2c
    r10 = t107;

    // 0x1416ae727: and rax, rcx
    rax = t108;

    // 0x1416ae72a: or rax, r10
    rax = t109;

    // 0x1416ae73e: mov rcx, rdi
    rcx = v8344;

    // 0x1416ae741: mov r14, qword ptr [rbp - 0xf8]
    r14 = v7926;

    // 0x1416ae752: add rcx, rax
    rcx = t110;

    // 0x1416ae755: sub rcx, rsi
    rcx = v8369;

    // 0x1416ae758: sub rcx, r11
    rcx = t111;

    // 0x1416ae75b: add rsi, r11
    rsi = v7990;

    // 0x1416ae75e: sub r8, r11
    r8 = t112;

    // 0x1416ae761: mov r11, qword ptr [rbp - 0x20]
    r11 = v6974;

    // 0x1416ae769: sub rdx, rsi
    rdx = t113;

    // 0x1416ae76c: sub rdx, rcx
    rdx = v8415;

    // 0x1416ae76f: sub r8, rcx
    r8 = v8401;

    // 0x1416ae77f: add rsi, r13
    rsi = t114;

    // 0x1416ae782: add rsi, rcx
    rsi = v8449;

    // 0x1416ae785: add rdx, rdi
    rdx = t115;

    // 0x1416ae788: mov rcx, rdx
    rcx = v8465;

    // 0x1416ae78b: mov r12, qword ptr [rbp - 0x18]
    r12 = v7133;

    // 0x1416ae793: sub r8, rcx
    r8 = v8431;

    // 0x1416ae796: sub rdx, rcx
    rdx = v8465;

    // 0x1416ae799: add rsi, rcx
    rsi = v8457;

    // 0x1416ae79c: mov r9, qword ptr [rbp - 0x28]
    r9 = v7484;

    // 0x1416ae7a4: sub rdx, r8
    rdx = v8489;

    // 0x1416ae7a7: add rsi, r8
    rsi = v8497;

    // 0x1416ae7aa: mov r15, qword ptr [rbp - 0x10]
    r15 = v7526;

    // 0x1416ae7b2: add rsi, rdx
    rsi = v8519;

    // 0x1416ae7bc: mov rdi, qword ptr [rbp - 0x128]
    rdi = v5269;

    // 0x1416ae7c3: mov r8, qword ptr [rbp - 0x68]
    r8 = v2995;

    // 0x1416ae7c7: sub r8, rdi
    r8 = v8554;

    // 0x1416ae7d3: mov bl, byte ptr [rbp - 0x78]
    rbx = t116;

    // 0x1416ae7d8: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6628;

    // 0x1416ae7ed: or rax, qword ptr [rbp - 0x150]
    rax = v2910;

    // 0x1416ae7f4: or r15, r9
    r15 = v8505;

    // 0x1416ae7f7: or rax, r15
    rax = v8609;

    // 0x1416ae7fa: or r15, r12
    r15 = v8475;

    // 0x1416ae801: or r15, r11
    r15 = v8409;

    // 0x1416ae807: or r15, rcx
    r15 = v8655;

    // 0x1416ae80e: add r15, rdi
    r15 = v8552;

    // 0x1416ae811: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3008;

    // 0x1416ae818: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2982;

    // 0x1416ae81c: sub rcx, rdx
    rcx = t117;

    // 0x1416ae81f: or rax, r12
    rax = v8623;

    // 0x1416ae822: imul rcx, rax
    rcx = v8680;

    // 0x1416ae826: mov r8, rax
    r8 = v8688;

    // 0x1416ae82d: add rcx, rdx
    rcx = t118;

    // 0x1416ae837: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3047;

    // 0x1416ae83b: sub rsi, r14
    rsi = t119;

    // 0x1416ae842: mov r12, qword ptr [rbp - 0xd8]
    r12 = v5353;

    // 0x1416ae84c: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3112;

    // 0x1416ae853: or eax, ecx
    rax = t120;

    // 0x1416ae855: lea edi, [r12 + rcx]
    rdi = t121;

    // 0x1416ae859: mov r9, rcx
    r9 = v8756;

    // 0x1416ae85c: mov edx, edi
    rdx = t121;

    // 0x1416ae860: mov rax, qword ptr [rbp - 0xc8]
    rax = v3021;

    // 0x1416ae867: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3125;

    // 0x1416ae86e: sub rax, rcx
    rax = t122;

    // 0x1416ae871: imul rax, r8
    rax = v8785;

    // 0x1416ae875: add rax, rcx
    rax = t123;

    // 0x1416ae889: add rax, rsi
    rax = t124;

    // 0x1416ae895: mov ecx, r9d
    rcx = t125;

    // 0x1416ae89d: and ecx, eax
    rcx = t126;

    // 0x1416ae89f: and edx, eax
    rdx = t127;

    // 0x1416ae8a9: mov rbx, r12
    rbx = v8752;

    // 0x1416ae8b0: mov rax, r9
    rax = v8769;

    // 0x1416ae8b3: shr rax, 0x1c
    rax = t128;

    // 0x1416ae8b7: mov r11d, eax
    r11 = t129;

    // 0x1416ae8ba: and r11d, r8d
    r11 = t130;

    // 0x1416ae8bd: lea esi, [rbx + rax]
    rsi = t131;

    // 0x1416ae8c0: or eax, ebx
    rax = t132;

    // 0x1416ae8c7: seta r10b
    r10 = t133;

    // 0x1416ae8cf: seta cl
    rcx = t134;

    // 0x1416ae8d2: add esi, r10d
    rsi = t135;

    // 0x1416ae8d5: mov edx, esi
    rdx = t135;

    // 0x1416ae8d7: and edx, r8d
    rdx = t136;

    // 0x1416ae8da: sub esi, eax
    rsi = t137;

    // 0x1416ae8dc: sub esi, ecx
    rsi = t138;

    // 0x1416ae8de: and r8d, esi
    r8 = t139;

    // 0x1416ae8e1: shl rsi, 0x1c
    rsi = t140;

    // 0x1416ae8e5: or rdi, rsi
    rdi = v8990;

    // 0x1416ae8e8: mov rsi, r9
    rsi = v8769;

    // 0x1416ae8eb: shr rsi, 0x38
    rsi = t141;

    // 0x1416ae8ef: mov r14, r12
    r14 = v8752;

    // 0x1416ae8f9: or r9b, sil
    r9 = t142;

    // 0x1416ae8ff: seta r11b
    r11 = t143;

    // 0x1416ae903: add ebx, r10d
    rbx = t144;

    // 0x1416ae90c: sete bl
    rbx = t145;

    // 0x1416ae90f: and r10b, bl
    r10 = t146;

    // 0x1416ae912: or r10b, r11b
    r10 = t147;

    // 0x1416ae918: seta dl
    rdx = t148;

    // 0x1416ae91b: add eax, ecx
    rax = t149;

    // 0x1416ae91d: neg eax
    rax = t150;

    // 0x1416ae924: sete al
    rax = t151;

    // 0x1416ae927: add r14b, sil
    r14 = t142;

    // 0x1416ae92a: add r14b, r10b
    r14 = t152;

    // 0x1416ae92d: and cl, al
    rcx = t153;

    // 0x1416ae92f: or cl, dl
    rcx = t154;

    // 0x1416ae931: add cl, r9b
    rcx = t155;

    // 0x1416ae934: sub r14b, cl
    r14 = t156;

    // 0x1416ae941: and rdi, rax
    rdi = t157;

    // 0x1416ae944: movzx eax, r14b
    rax = t158;

    // 0x1416ae948: shl rax, 0x38
    rax = t159;

    // 0x1416ae94c: add rdi, qword ptr [rbp - 0xd0]
    rdi = t160;

    // 0x1416ae953: sub rdi, qword ptr [rbp - 0x38]
    rdi = v9176;

    // 0x1416ae957: add rdi, rax
    rdi = t161;

    // 0x1416ae95a: imul rdi, qword ptr [rbp - 0x50]
    rdi = v9192;

    // 0x1416ae969: mov rcx, r12
    rcx = v8752;

    // 0x1416ae975: mov r14, r12
    r14 = v8752;

    // 0x1416ae99a: mov rsi, qword ptr [rbp - 0x138]
    rsi = v5740;

    // 0x1416ae9a1: mov r8, qword ptr [rbp - 0x130]
    r8 = v5892;

    // 0x1416ae9c2: or r12, rdx
    r12 = v9302;

    // 0x1416ae9c8: mov rdx, r14
    rdx = v9226;

    // 0x1416ae9fd: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2673;

    // 0x1416aea04: mov r8, qword ptr [rbp - 0x40]
    r8 = v7605;

    // 0x1416aea0b: mov r8, qword ptr [rbp - 0x108]
    r8 = v7905;

    // 0x1416aea16: mov r8, qword ptr [rbp - 0x100]
    r8 = v8533;

    // 0x1416aea25: mov r8, qword ptr [rbp - 0xb8]
    r8 = v8712;

    // 0x1416aea54: mov r15, qword ptr [rbp - 0xd0]
    r15 = v8350;

    // 0x1416aea5b: add r12, r15
    r12 = v9543;

    // 0x1416aea5e: add r12, rcx
    r12 = v9545;

    // 0x1416aea61: mov rax, qword ptr [rbp - 0x38]
    rax = v8826;

    // 0x1416aea65: sub r12, rax
    r12 = v9553;

    // 0x1416aea68: sub r12, rdi
    r12 = t162;

    // 0x1416aea70: add rax, rdi
    rax = v9200;

    // 0x1416aea73: mov r11, qword ptr [rbp - 0x60]
    r11 = v8733;

    // 0x1416aea77: sub r11, rax
    r11 = t163;

    // 0x1416aea7a: sub r11, r12
    r11 = v9593;

    // 0x1416aea87: add r11, rcx
    r11 = t164;

    // 0x1416aea8a: mov rcx, r14
    rcx = v9226;

    // 0x1416aea8d: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3112;

    // 0x1416aea94: or rcx, r10
    rcx = v9621;

    // 0x1416aea97: lea rdx, [r14 + r10]
    rdx = v9621;

    // 0x1416aea9b: mov rsi, rdx
    rsi = v9630;

    // 0x1416aeaa1: mov rcx, r11
    rcx = v9611;

    // 0x1416aeab3: mov r9, r14
    r9 = v9226;

    // 0x1416aeab9: and rsi, r8
    rsi = t165;

    // 0x1416aeac0: shr r10, 0x28
    r10 = t166;

    // 0x1416aeac7: or ebx, r10d
    rbx = t167;

    // 0x1416aeacd: adc r14d, r10d
    r14 = t168;

    // 0x1416aead6: sbb r14d, ebx
    r14 = t169;

    // 0x1416aead9: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2673;

    // 0x1416aeae0: mov r8, qword ptr [rbp - 0xc8]
    r8 = v8797;

    // 0x1416aeaee: add rdx, r15
    rdx = v9543;

    // 0x1416aeaf1: shl r14, 0x28
    r14 = t170;

    // 0x1416aeaf5: add rdx, r14
    rdx = t171;

    // 0x1416aeaf8: sub rdx, qword ptr [rbp - 0x38]
    rdx = v9761;

    // 0x1416aeafc: sub rdx, rdi
    rdx = t172;

    // 0x1416aeaff: add r13, rax
    r13 = t173;

    // 0x1416aeb02: sub rdx, r12
    rdx = v9777;

    // 0x1416aeb05: add r13, r12
    r13 = v9785;

    // 0x1416aeb08: sub rdx, rcx
    rdx = v9793;

    // 0x1416aeb0b: sub r11, rcx
    r11 = v9611;

    // 0x1416aeb0e: add r13, rcx
    r13 = v9801;

    // 0x1416aeb16: sub r11, rdx
    r11 = v9817;

    // 0x1416aeb19: add r13, rdx
    r13 = v9825;

    // 0x1416aeb21: add r13, r11
    r13 = v9845;

    // 0x1416aeb2b: mov r12, qword ptr [rbp - 0x58]
    r12 = v3060;

    // 0x1416aeb2f: mov r13, qword ptr [rbp - 0x160]
    r13 = v3937;

    // 0x1416aeb65: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3125;

    // 0x1416aeb6c: imul rsi, r9
    rsi = t174;

    // 0x1416aeb70: sub r9, rcx
    r9 = t175;

    // 0x1416aeb7d: lea rcx, [r9 + r14]
    rcx = t176;

    // 0x1416aeb81: mov r8, qword ptr [rbp - 0x30]
    r8 = v6301;

    // 0x1416aebad: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4626;

    // 0x1416aebb4: sub rdx, r8
    rdx = v9973;

    // 0x1416aebba: mov r10, qword ptr [rbp - 0x170]
    r10 = v3910;

    // 0x1416aebc1: add r10, r8
    r10 = v9997;

    // 0x1416aebc4: mov rax, qword ptr [rbp - 0x178]
    rax = v3538;

    // 0x1416aebce: imul rdx, qword ptr [rbp - 0x50]
    rdx = v9989;

    // 0x1416aebd6: mov r10, rax
    r10 = v10021;

    // 0x1416aebe6: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3073;

    // 0x1416aebed: mov r10, rcx
    r10 = v10041;

    // 0x1416aebf0: sub r10, r13
    r10 = t177;

    // 0x1416aebf3: add r10, qword ptr [rbp - 0x158]
    r10 = t178;

    // 0x1416aebff: lea rbx, [r8 + rdx]
    rbx = v10017;

    // 0x1416aec06: sub r12, rax
    r12 = v10067;

    // 0x1416aec0e: sub r10, r8
    r10 = v10053;

    // 0x1416aec11: sub r10, rdx
    r10 = t179;

    // 0x1416aec14: sub r10, rax
    r10 = v10095;

    // 0x1416aec17: sub r10, r12
    r10 = v10103;

    // 0x1416aec24: add r15, r10
    r15 = t180;

    // 0x1416aec31: imul r10, rcx
    r10 = t181;

    // 0x1416aec35: sub r10, r13
    r10 = t182;

    // 0x1416aec38: sub r10, r8
    r10 = v10135;

    // 0x1416aec3b: sub r10, rdx
    r10 = t183;

    // 0x1416aec3e: mov r13, qword ptr [rbp - 0x28]
    r13 = v7484;

    // 0x1416aec46: sub r10, rax
    r10 = v10151;

    // 0x1416aec49: sub r10, r12
    r10 = v10165;

    // 0x1416aec4c: sub r10, r15
    r10 = v10173;

    // 0x1416aec59: add r8, r10
    r8 = t184;

    // 0x1416aec5c: mov r10, qword ptr [rbp - 0x168]
    r10 = v4071;

    // 0x1416aec66: add r10, rax
    r10 = v10201;

    // 0x1416aec69: add r10, r12
    r10 = v10209;

    // 0x1416aec6c: add r10, r15
    r10 = v10217;

    // 0x1416aec6f: mov r15, qword ptr [rbp - 0x10]
    r15 = v7526;

    // 0x1416aec77: add r10, r8
    r10 = v10225;

    // 0x1416aec7a: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2673;

    // 0x1416aec88: mov r8, qword ptr [rbp - 0x90]
    r8 = v3073;

    // 0x1416aec8f: mov rdx, qword ptr [rbp - 0x148]
    rdx = v5254;

    // 0x1416aec96: sub rdx, r8
    rdx = t185;

    // 0x1416aec99: mov r12, qword ptr [rbp - 0x50]
    r12 = v7659;

    // 0x1416aec9d: imul rdx, r12
    rdx = v10264;

    // 0x1416aeca1: mov rax, qword ptr [rbp - 0xa0]
    rax = v7628;

    // 0x1416aeca8: sub rax, rdx
    rax = t186;

    // 0x1416aecab: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6974;

    // 0x1416aecb3: add rax, rdx
    rax = v10274;

    // 0x1416aecb6: add r8, rax
    r8 = t187;

    // 0x1416aecb9: neg rax
    rax = t188;

    // 0x1416aecc1: add rax, r8
    rax = v10302;

    // 0x1416aecc4: mov r10, rcx
    r10 = v10247;

    // 0x1416aecd8: mov r8, qword ptr [rbp - 0x180]
    r8 = v3086;

    // 0x1416aecdf: imul rax, r8
    rax = t189;

    // 0x1416aece7: add rax, r8
    rax = v10345;

    // 0x1416aecf1: mov rax, qword ptr [rbp - 0xe0]
    rax = v3099;

    // 0x1416aecf8: mov rcx, qword ptr [rbp - 0x120]
    rcx = v8326;

    // 0x1416aecff: sub rax, rcx
    rax = t190;

    // 0x1416aed02: mov rdx, qword ptr [rbp - 0x68]
    rdx = v8688;

    // 0x1416aed06: imul rax, rdx
    rax = v10378;

    // 0x1416aed0a: add rax, rcx
    rax = t191;

    // 0x1416aed14: mov r15, r10
    r15 = v10330;

    // 0x1416aed28: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3112;

    // 0x1416aed2f: sub rcx, rax
    rcx = t192;

    // 0x1416aed3c: add r8, rcx
    r8 = t193;

    // 0x1416aed3f: imul r8, rdx
    r8 = v10434;

    // 0x1416aed50: add r10, r8
    r10 = t194;

    // 0x1416aed5a: or r12, rbx
    r12 = v10272;

    // 0x1416aed5d: mov r10, rbx
    r10 = v10288;

    // 0x1416aed60: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9900;

    // 0x1416aed64: mov rbx, qword ptr [rbp - 0x60]
    rbx = v9940;

    // 0x1416aed68: lea rax, [rcx + rbx]
    rax = v10484;

    // 0x1416aed6c: mov rdx, qword ptr [rbp - 0x140]
    rdx = v5915;

    // 0x1416aed7a: imul r8, r12
    r8 = v10500;

    // 0x1416aed81: add r9, r14
    r9 = t195;

    // 0x1416aed87: add rsi, r14
    rsi = t196;

    // 0x1416aed8a: sub rsi, rcx
    rsi = t197;

    // 0x1416aed8d: sub r9, rbx
    r9 = v10514;

    // 0x1416aed90: sub rsi, rbx
    rsi = v10538;

    // 0x1416aed96: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7133;

    // 0x1416aed9e: sub rdx, r9
    rdx = v10522;

    // 0x1416aeda1: sub rsi, r9
    rsi = v10554;

    // 0x1416aeda4: add r8, r9
    r8 = v10562;

    // 0x1416aedab: sub rsi, rdx
    rsi = v10584;

    // 0x1416aedae: add r8, rdx
    r8 = v10592;

    // 0x1416aedbe: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7526;

    // 0x1416aedc6: add rax, rsi
    rax = v10632;

    // 0x1416aedf2: add rax, rdi
    rax = v10676;

    // 0x1416aedf5: imul rax, qword ptr [rbp - 0x48]
    rax = v10678;

    // 0x1416aee0f: or rcx, r10
    rcx = v10482;

    // 0x1416aee12: sub rdi, rdx
    rdi = v10690;

    // 0x1416aee26: sub rdi, rsi
    rdi = v10719;

    // 0x1416aee3a: sub rdi, r8
    rdi = v10741;

    // 0x1416aee4e: add r11, qword ptr [rbp - 0x98]
    r11 = v3034;

    // 0x1416aee58: add r11, rdx
    r11 = v10793;

    // 0x1416aee5b: add r11, rsi
    r11 = v10801;

    // 0x1416aee5e: add r11, r8
    r11 = v10809;

    // 0x1416aee61: add r11, r9
    r11 = v10817;

    // 0x1416aee75: mov r12, r15
    r12 = v10411;

    // 0x1416aee7f: pop rbp
    rbp = v2057;

    // 0x140452bbb: mov rsp, r12
    rsp = v10851;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9434;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9447;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8668;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9471;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9733;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9857;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10239;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10322;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10355;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10392;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10456;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10636;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10885;

    // 0x14014ff7b: mov rax, rcx
    rax = v10879;

    // 0x14014ff88: mov r10, rsi
    r10 = v11013;

    // 0x14014ff8b: imul r10, r8
    r10 = t198;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11021;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t199;

    // 0x14014ff96: mov rcx, r10
    rcx = v11021;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t200;

    // 0x14014ff9d: shr rbx, cl
    rbx = t201;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10935;

    // 0x14014ffa3: xor rbx, r10
    rbx = t202;

    // 0x14014ffa6: imul rbx, r8
    rbx = t203;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t204;

    // 0x14014ffad: shl rax, 0x30
    rax = t205;

    // 0x14014ffb1: or rax, r9
    rax = t206;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t207;

    // 0x14014ffc9: neg rcx
    rcx = t208;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t209;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t210;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t211;

    // 0x14014fff8: imul rdx, rbx
    rdx = t212;

    // 0x140150003: sub r9, rdx
    r9 = t213;

    // 0x140150006: mov rdx, rax
    rdx = v11077;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t214;
    *(uint8_t*)0x7fff001fee4e = t215;
    *(uint8_t*)0x7fff001fee4d = t216;
    *(uint8_t*)0x7fff001fee4c = t217;
    *(uint8_t*)0x7fff001fee4b = t218;
    *(uint8_t*)0x7fff001fee4a = t219;
    *(uint8_t*)0x7fff001fee49 = t220;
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
    *(uint8_t*)0x7fff001fee77 = t221;
    *(uint8_t*)0x7fff001fee76 = t222;
    *(uint8_t*)0x7fff001fee75 = t223;
    *(uint8_t*)0x7fff001fee74 = t224;
    *(uint8_t*)0x7fff001fee73 = t225;
    *(uint8_t*)0x7fff001fee72 = t226;
    *(uint8_t*)0x7fff001fee71 = t227;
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
    *(uint8_t*)0x7fff001fee97 = t228;
    *(uint8_t*)0x7fff001fee96 = t229;
    *(uint8_t*)0x7fff001fee95 = t230;
    *(uint8_t*)0x7fff001fee94 = t231;
    *(uint8_t*)0x7fff001fee93 = t232;
    *(uint8_t*)0x7fff001fee92 = t233;
    *(uint8_t*)0x7fff001fee91 = t234;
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
    *(uint8_t*)0x7fff001feecf = t235;
    *(uint8_t*)0x7fff001feece = t236;
    *(uint8_t*)0x7fff001feecd = t237;
    *(uint8_t*)0x7fff001feecc = t238;
    *(uint8_t*)0x7fff001feecb = t239;
    *(uint8_t*)0x7fff001feeca = t240;
    *(uint8_t*)0x7fff001feec9 = t241;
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
    *(uint8_t*)0x7fff001fee27 = t242;
    *(uint8_t*)0x7fff001fee26 = t243;
    *(uint8_t*)0x7fff001fee25 = t244;
    *(uint8_t*)0x7fff001fee24 = t245;
    *(uint8_t*)0x7fff001fee23 = t246;
    *(uint8_t*)0x7fff001fee22 = t247;
    *(uint8_t*)0x7fff001fee21 = t248;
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
    *(uint8_t*)0x7fff001fef2f = t249;
    *(uint8_t*)0x7fff001fef2e = t250;
    *(uint8_t*)0x7fff001fef2d = t251;
    *(uint8_t*)0x7fff001fef2c = t252;
    *(uint8_t*)0x7fff001fef2b = t253;
    *(uint8_t*)0x7fff001fef2a = t254;
    *(uint8_t*)0x7fff001fef29 = t255;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t256;
    *(uint8_t*)0x7fff001fef3e = t257;
    *(uint8_t*)0x7fff001fef3d = t258;
    *(uint8_t*)0x7fff001fef3c = t259;
    *(uint8_t*)0x7fff001fef3b = t260;
    *(uint8_t*)0x7fff001fef3a = t261;
    *(uint8_t*)0x7fff001fef39 = t262;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t263;
    *(uint8_t*)0x7fff001fef46 = t264;
    *(uint8_t*)0x7fff001fef45 = t265;
    *(uint8_t*)0x7fff001fef44 = t266;
    *(uint8_t*)0x7fff001fef43 = t267;
    *(uint8_t*)0x7fff001fef42 = t268;
    *(uint8_t*)0x7fff001fef41 = t269;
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
    *(uint8_t*)0x7fff001fef67 = t270;
    *(uint8_t*)0x7fff001fef66 = t271;
    *(uint8_t*)0x7fff001fef65 = t272;
    *(uint8_t*)0x7fff001fef64 = t273;
    *(uint8_t*)0x7fff001fef63 = t274;
    *(uint8_t*)0x7fff001fef62 = t275;
    *(uint8_t*)0x7fff001fef61 = t276;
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
    *(uint8_t*)0x7fff001fef97 = t277;
    *(uint8_t*)0x7fff001fef96 = t278;
    *(uint8_t*)0x7fff001fef95 = t279;
    *(uint8_t*)0x7fff001fef94 = t280;
    *(uint8_t*)0x7fff001fef93 = t281;
    *(uint8_t*)0x7fff001fef92 = t282;
    *(uint8_t*)0x7fff001fef91 = t283;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t284;
    *(uint8_t*)0x7fff001fef9e = t285;
    *(uint8_t*)0x7fff001fef9d = t286;
    *(uint8_t*)0x7fff001fef9c = t287;
    *(uint8_t*)0x7fff001fef9b = t288;
    *(uint8_t*)0x7fff001fef9a = t289;
    *(uint8_t*)0x7fff001fef99 = t290;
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
    *(uint8_t*)0x7fff001fefb7 = t291;
    *(uint8_t*)0x7fff001fefb6 = t292;
    *(uint8_t*)0x7fff001fefb5 = t293;
    *(uint8_t*)0x7fff001fefb4 = t294;
    *(uint8_t*)0x7fff001fefb3 = t295;
    *(uint8_t*)0x7fff001fefb2 = t296;
    *(uint8_t*)0x7fff001fefb1 = t297;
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

    // 0x1403b74f7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142440b5a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142440b6b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1416ad5a2: push rbp
    *(uint8_t*)0x7fff001fee37 = t270;
    *(uint8_t*)0x7fff001fee36 = t271;
    *(uint8_t*)0x7fff001fee35 = t272;
    *(uint8_t*)0x7fff001fee34 = t273;
    *(uint8_t*)0x7fff001fee33 = t274;
    *(uint8_t*)0x7fff001fee32 = t275;
    *(uint8_t*)0x7fff001fee31 = t276;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416ad5b1: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x1;
    *(uint8_t*)0x7fff001fed4e = 0x5d;
    *(uint8_t*)0x7fff001fed4d = 0x76;
    *(uint8_t*)0x7fff001fed4c = 0x6c;
    *(uint8_t*)0x7fff001fed4b = 0x18;
    *(uint8_t*)0x7fff001fed4a = 0xb8;
    *(uint8_t*)0x7fff001fed49 = 0xe2;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x1416ad5bd: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t298;
    *(uint8_t*)0x7fff001fed96 = t299;
    *(uint8_t*)0x7fff001fed95 = t300;
    *(uint8_t*)0x7fff001fed94 = t301;
    *(uint8_t*)0x7fff001fed93 = t302;
    *(uint8_t*)0x7fff001fed92 = t303;
    *(uint8_t*)0x7fff001fed91 = t304;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x1416ad5e5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9c8bf226ca219f4a;

    // 0x1416ad5ee: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2846;

    // 0x1416ad606: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd5518ca8852f93ba;

    // 0x1416ad60c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2880;

    // 0x1416ad61c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd5518ca8852f93b9;

    // 0x1416ad625: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2910;

    // 0x1416ad65b: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t305;
    *(uint8_t*)0x7fff001fedfe = t306;
    *(uint8_t*)0x7fff001fedfd = t307;
    *(uint8_t*)0x7fff001fedfc = t308;
    *(uint8_t*)0x7fff001fedfb = t309;
    *(uint8_t*)0x7fff001fedfa = t310;
    *(uint8_t*)0x7fff001fedf9 = t311;
    *(uint64_t*)0x7fff001fedf8 = v2982;

    // 0x1416ad664: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v2995;

    // 0x1416ad66d: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t312;
    *(uint8_t*)0x7fff001fed7e = t313;
    *(uint8_t*)0x7fff001fed7d = t314;
    *(uint8_t*)0x7fff001fed7c = t315;
    *(uint8_t*)0x7fff001fed7b = t316;
    *(uint8_t*)0x7fff001fed7a = t317;
    *(uint8_t*)0x7fff001fed79 = t318;
    *(uint64_t*)0x7fff001fed78 = v3008;

    // 0x1416ad67c: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t319;
    *(uint8_t*)0x7fff001fed6e = t320;
    *(uint8_t*)0x7fff001fed6d = t321;
    *(uint8_t*)0x7fff001fed6c = t322;
    *(uint8_t*)0x7fff001fed6b = t323;
    *(uint8_t*)0x7fff001fed6a = t324;
    *(uint8_t*)0x7fff001fed69 = t325;
    *(uint64_t*)0x7fff001fed68 = v3021;

    // 0x1416ad68b: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3034;

    // 0x1416ad69a: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t326;
    *(uint8_t*)0x7fff001fedd6 = t327;
    *(uint8_t*)0x7fff001fedd5 = t328;
    *(uint8_t*)0x7fff001fedd4 = t329;
    *(uint8_t*)0x7fff001fedd3 = t330;
    *(uint8_t*)0x7fff001fedd2 = t331;
    *(uint8_t*)0x7fff001fedd1 = t332;
    *(uint64_t*)0x7fff001fedd0 = v3047;

    // 0x1416ad6a6: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3060;

    // 0x1416ad6b2: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t333;
    *(uint8_t*)0x7fff001feda6 = t334;
    *(uint8_t*)0x7fff001feda5 = t335;
    *(uint8_t*)0x7fff001feda4 = t336;
    *(uint8_t*)0x7fff001feda3 = t337;
    *(uint8_t*)0x7fff001feda2 = t338;
    *(uint8_t*)0x7fff001feda1 = t339;
    *(uint64_t*)0x7fff001feda0 = v3073;

    // 0x1416ad6c1: mov qword ptr [rbp - 0x180], r14
    *(uint8_t*)0x7fff001fecb7 = t340;
    *(uint8_t*)0x7fff001fecb6 = t341;
    *(uint8_t*)0x7fff001fecb5 = t342;
    *(uint8_t*)0x7fff001fecb4 = t343;
    *(uint8_t*)0x7fff001fecb3 = t344;
    *(uint8_t*)0x7fff001fecb2 = t345;
    *(uint8_t*)0x7fff001fecb1 = t346;
    *(uint64_t*)0x7fff001fecb0 = v3086;

    // 0x1416ad6d0: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t347;
    *(uint8_t*)0x7fff001fed56 = t348;
    *(uint8_t*)0x7fff001fed55 = t349;
    *(uint8_t*)0x7fff001fed54 = t350;
    *(uint8_t*)0x7fff001fed53 = t351;
    *(uint8_t*)0x7fff001fed52 = t352;
    *(uint8_t*)0x7fff001fed51 = t353;
    *(uint64_t*)0x7fff001fed50 = v3099;

    // 0x1416ad6df: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t354;
    *(uint8_t*)0x7fff001fed86 = t355;
    *(uint8_t*)0x7fff001fed85 = t356;
    *(uint8_t*)0x7fff001fed84 = t357;
    *(uint8_t*)0x7fff001fed83 = t358;
    *(uint8_t*)0x7fff001fed82 = t359;
    *(uint8_t*)0x7fff001fed81 = t360;
    *(uint64_t*)0x7fff001fed80 = v3112;

    // 0x1416ad6ee: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t361;
    *(uint8_t*)0x7fff001fed8e = t362;
    *(uint8_t*)0x7fff001fed8d = t363;
    *(uint8_t*)0x7fff001fed8c = t364;
    *(uint8_t*)0x7fff001fed8b = t365;
    *(uint8_t*)0x7fff001fed8a = t366;
    *(uint8_t*)0x7fff001fed89 = t367;
    *(uint64_t*)0x7fff001fed88 = v3125;

    // 0x1416ad6ff: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed47 = t333;
    *(uint8_t*)0x7fff001fed46 = t334;
    *(uint8_t*)0x7fff001fed45 = t335;
    *(uint8_t*)0x7fff001fed44 = t336;
    *(uint8_t*)0x7fff001fed43 = t337;
    *(uint8_t*)0x7fff001fed42 = t338;
    *(uint8_t*)0x7fff001fed41 = t339;
    *(uint64_t*)0x7fff001fed40 = v3073;

    // 0x1416ad737: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001fed47 = t312;
    *(uint8_t*)0x7fff001fed46 = t313;
    *(uint8_t*)0x7fff001fed45 = t314;
    *(uint8_t*)0x7fff001fed44 = t315;
    *(uint8_t*)0x7fff001fed43 = t316;
    *(uint8_t*)0x7fff001fed42 = t317;
    *(uint8_t*)0x7fff001fed41 = t318;
    *(uint64_t*)0x7fff001fed40 = v3008;

    // 0x1416ad74b: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2927;

    // 0x1416ad776: mov qword ptr [rcx + rax], rdi
    *(uint64_t*)0x7fff001fed40 = v2995;

    // 0x1416ad7ae: mov qword ptr [rcx + rax], r10
    *(uint8_t*)0x7fff001fed47 = t319;
    *(uint8_t*)0x7fff001fed46 = t320;
    *(uint8_t*)0x7fff001fed45 = t321;
    *(uint8_t*)0x7fff001fed44 = t322;
    *(uint8_t*)0x7fff001fed43 = t323;
    *(uint8_t*)0x7fff001fed42 = t324;
    *(uint8_t*)0x7fff001fed41 = t325;
    *(uint64_t*)0x7fff001fed40 = v3021;

    // 0x1416ad7e6: mov qword ptr [rcx + rax], rbx
    *(uint8_t*)0x7fff001fed47 = t354;
    *(uint8_t*)0x7fff001fed46 = t355;
    *(uint8_t*)0x7fff001fed45 = t356;
    *(uint8_t*)0x7fff001fed44 = t357;
    *(uint8_t*)0x7fff001fed43 = t358;
    *(uint8_t*)0x7fff001fed42 = t359;
    *(uint8_t*)0x7fff001fed41 = t360;
    *(uint64_t*)0x7fff001fed40 = v3112;

    // 0x1416ad81e: mov qword ptr [rcx + rax], r14
    *(uint8_t*)0x7fff001fed47 = t340;
    *(uint8_t*)0x7fff001fed46 = t341;
    *(uint8_t*)0x7fff001fed45 = t342;
    *(uint8_t*)0x7fff001fed44 = t343;
    *(uint8_t*)0x7fff001fed43 = t344;
    *(uint8_t*)0x7fff001fed42 = t345;
    *(uint8_t*)0x7fff001fed41 = t346;
    *(uint64_t*)0x7fff001fed40 = v3086;

    // 0x1416ad856: mov qword ptr [rcx + rax], r15
    *(uint8_t*)0x7fff001fed47 = t347;
    *(uint8_t*)0x7fff001fed46 = t348;
    *(uint8_t*)0x7fff001fed45 = t349;
    *(uint8_t*)0x7fff001fed44 = t350;
    *(uint8_t*)0x7fff001fed43 = t351;
    *(uint8_t*)0x7fff001fed42 = t352;
    *(uint8_t*)0x7fff001fed41 = t353;
    *(uint64_t*)0x7fff001fed40 = v3099;

    // 0x1416ad870: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0xd9;
    *(uint8_t*)0x7fff001fecbe = 0x42;
    *(uint8_t*)0x7fff001fecbd = 0xb4;
    *(uint8_t*)0x7fff001fecbc = 0xc9;
    *(uint8_t*)0x7fff001fecbb = 0x8a;
    *(uint8_t*)0x7fff001fecba = 0xae;
    *(uint8_t*)0x7fff001fecb9 = 0x45;
    *(uint64_t*)0x7fff001fecb8 = v3538;

    // 0x1416ad8da: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3652;

    // 0x1416ad8f1: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3681;

    // 0x1416ad90c: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x7004f22b72b922f;

    // 0x1416ad91f: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x7004f22b72b9230;

    // 0x1416ad929: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3744;

    // 0x1416ad92d: mov qword ptr [rax + r8], rcx
    *(uint64_t*)0x7fff001fed40 = v3589;

    // 0x1416ad961: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2861;

    // 0x1416ad988: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x87;
    *(uint8_t*)0x7fff001fedae = 0xaf;
    *(uint8_t*)0x7fff001fedad = 0xc7;
    *(uint8_t*)0x7fff001fedac = 0x45;
    *(uint8_t*)0x7fff001fedab = 0x3a;
    *(uint8_t*)0x7fff001fedaa = 0xef;
    *(uint8_t*)0x7fff001feda9 = 0xd2;
    *(uint64_t*)0x7fff001feda8 = v3742;

    // 0x1416ad992: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x65;
    *(uint8_t*)0x7fff001fecc6 = 0xa1;
    *(uint8_t*)0x7fff001fecc5 = 0xa8;
    *(uint8_t*)0x7fff001fecc4 = 0x39;
    *(uint8_t*)0x7fff001fecc3 = 0x7c;
    *(uint8_t*)0x7fff001fecc2 = 0x47;
    *(uint8_t*)0x7fff001fecc1 = 0x41;
    *(uint64_t*)0x7fff001fecc0 = v3910;

    // 0x1416ad9ad: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x65;
    *(uint8_t*)0x7fff001fecd6 = 0xa2;
    *(uint8_t*)0x7fff001fecd5 = 0x28;
    *(uint8_t*)0x7fff001fecd4 = 0x38;
    *(uint8_t*)0x7fff001fecd3 = 0x7c;
    *(uint8_t*)0x7fff001fecd2 = 0x67;
    *(uint8_t*)0x7fff001fecd1 = 0x31;
    *(uint64_t*)0x7fff001fecd0 = v3937;

    // 0x1416ad9d7: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x1416ada01: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4032;

    // 0x1416ada1f: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0xe2;
    *(uint8_t*)0x7fff001fecce = 0x2e;
    *(uint8_t*)0x7fff001feccd = 0x73;
    *(uint8_t*)0x7fff001feccc = 0x4b;
    *(uint8_t*)0x7fff001feccb = 0x83;
    *(uint8_t*)0x7fff001fecca = 0x89;
    *(uint8_t*)0x7fff001fecc9 = 0xe3;
    *(uint64_t*)0x7fff001fecc8 = v4071;

    // 0x1416ada36: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4100;

    // 0x1416ada7d: mov dword ptr [rbp - 0x48], esi
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1416ada8d: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416ada94: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0xa765797;

    // 0x1416adaf1: cmp qword ptr [rbp - 0x40], r8
    *(bytes<0>*)<sym> = v4032;

    // 0x1416adafd: cmp r8, r15
    *(bytes<0>*)<sym> = v4407;

    // 0x1416adb16: mov qword ptr [r8 + r12], r13
    *(uint64_t*)0x7fff001fed40 = v4448;

    // 0x1416adb38: test r14d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416adb46: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416adb57: mov qword ptr [r8 + r10], rbx
    *(uint8_t*)0x7fff001fed47 = 0xe2;
    *(uint8_t*)0x7fff001fed46 = 0x2e;
    *(uint8_t*)0x7fff001fed45 = 0x73;
    *(uint8_t*)0x7fff001fed44 = 0x4b;
    *(uint8_t*)0x7fff001fed43 = 0x83;
    *(uint8_t*)0x7fff001fed42 = 0x89;
    *(uint8_t*)0x7fff001fed41 = 0xe3;
    *(uint64_t*)0x7fff001fed40 = v4090;

    // 0x1416adb63: cmp eax, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0xb235ed1;

    // 0x1416adb86: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0xad;
    *(uint8_t*)0x7fff001fedb6 = 0xb2;
    *(uint8_t*)0x7fff001fedb5 = 0x35;
    *(uint8_t*)0x7fff001fedb4 = 0xed;
    *(uint8_t*)0x7fff001fedb3 = 0x1a;
    *(uint8_t*)0x7fff001fedb2 = 0x76;
    *(uint8_t*)0x7fff001fedb1 = 0x57;
    *(uint64_t*)0x7fff001fedb0 = v4626;

    // 0x1416adbcc: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4698;

    // 0x1416adc0d: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4776;

    // 0x1416adc45: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4833;

    // 0x1416adc79: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0xdf;
    *(uint8_t*)0x7fff001fecde = 0xb2;
    *(uint8_t*)0x7fff001fecdd = 0xdd;
    *(uint8_t*)0x7fff001fecdc = 0xd7;
    *(uint8_t*)0x7fff001fecdb = 0xa4;
    *(uint8_t*)0x7fff001fecda = 0x69;
    *(uint8_t*)0x7fff001fecd9 = 0xbd;
    *(uint64_t*)0x7fff001fecd8 = v4891;

    // 0x1416adc97: mov ebx, ecx
    *(bytes<0>*)<sym> = t368;

    // 0x1416adda4: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5254;

    // 0x1416addb9: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5269;

    // 0x1416adddc: movzx r9d, dl
    *(bytes<0>*)<sym> = t369;
    *(bytes<0>*)<sym> = t370;

    // 0x1416addf3: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5353;

    // 0x1416ade98: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t371;
    *(uint8_t*)0x7fff001fedf6 = t372;
    *(uint8_t*)0x7fff001fedf5 = t373;
    *(uint8_t*)0x7fff001fedf4 = t374;
    *(uint8_t*)0x7fff001fedf3 = t375;
    *(uint8_t*)0x7fff001fedf2 = t376;
    *(uint8_t*)0x7fff001fedf1 = t377;
    *(uint64_t*)0x7fff001fedf0 = v5333;

    // 0x1416adf5b: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x7b;
    *(uint8_t*)0x7fff001fecfe = 0xa6;
    *(uint8_t*)0x7fff001fecfd = 0xd9;
    *(uint8_t*)0x7fff001fecfc = 0xca;
    *(uint8_t*)0x7fff001fecfb = 0xa1;
    *(uint8_t*)0x7fff001fecfa = 0xa6;
    *(uint8_t*)0x7fff001fecf9 = 0x10;
    *(uint64_t*)0x7fff001fecf8 = v5740;

    // 0x1416adfd7: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x14;
    *(uint8_t*)0x7fff001fed01 = 0xff;
    *(uint64_t*)0x7fff001fed00 = v5892;

    // 0x1416ae105: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd886cbd2c6edff01;

    // 0x1416ae139: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6301;

    // 0x1416ae1c9: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xba;

    // 0x1416ae1d4: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6489;

    // 0x1416ae1ec: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0xff;
    *(uint8_t*)0x7fff001fed1e = 0xff;
    *(uint8_t*)0x7fff001fed1d = 0xdd;
    *(uint8_t*)0x7fff001fed1c = 0xcf;
    *(uint8_t*)0x7fff001fed1b = 0xff;
    *(uint8_t*)0x7fff001fed1a = 0x5f;
    *(uint8_t*)0x7fff001fed19 = 0x7e;
    *(uint64_t*)0x7fff001fed18 = v6521;

    // 0x1416ae206: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5915;

    // 0x1416ae241: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0xef;
    *(uint8_t*)0x7fff001fed26 = 0xaf;
    *(uint8_t*)0x7fff001fed25 = 0x2a;
    *(uint8_t*)0x7fff001fed24 = 0x24;
    *(uint8_t*)0x7fff001fed23 = 0xdc;
    *(uint8_t*)0x7fff001fed22 = 0xf;
    *(uint8_t*)0x7fff001fed21 = 0x6c;
    *(uint64_t*)0x7fff001fed20 = v6628;

    // 0x1416ae27a: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6692;

    // 0x1416ae366: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6974;

    // 0x1416ae3b2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc91fe1c8a7bd0296;

    // 0x1416ae4eb: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7133;

    // 0x1416ae515: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7484;

    // 0x1416ae55f: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7526;

    // 0x1416ae566: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x35;
    *(uint8_t*)0x7fff001fedf6 = 0x13;
    *(uint8_t*)0x7fff001fedf5 = 0x3f;
    *(uint8_t*)0x7fff001fedf4 = 0xf4;
    *(uint8_t*)0x7fff001fedf3 = 0x5c;
    *(uint8_t*)0x7fff001fedf2 = 0x1;
    *(uint8_t*)0x7fff001fedf1 = 0x68;
    *(uint64_t*)0x7fff001fedf0 = v7605;

    // 0x1416ae589: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t378;
    *(uint8_t*)0x7fff001fed96 = t379;
    *(uint8_t*)0x7fff001fed95 = t380;
    *(uint8_t*)0x7fff001fed94 = t381;
    *(uint8_t*)0x7fff001fed93 = t382;
    *(uint8_t*)0x7fff001fed92 = t383;
    *(uint8_t*)0x7fff001fed91 = t384;
    *(uint64_t*)0x7fff001fed90 = v7628;

    // 0x1416ae5b1: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7659;

    // 0x1416ae615: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t385;
    *(uint8_t*)0x7fff001fed2e = t386;
    *(uint8_t*)0x7fff001fed2d = t387;
    *(uint8_t*)0x7fff001fed2c = t388;
    *(uint8_t*)0x7fff001fed2b = t389;
    *(uint8_t*)0x7fff001fed2a = t390;
    *(uint8_t*)0x7fff001fed29 = t391;
    *(uint64_t*)0x7fff001fed28 = v7905;

    // 0x1416ae629: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x4f;
    *(uint8_t*)0x7fff001fed3e = 0xef;
    *(uint8_t*)0x7fff001fed3d = 0x12;
    *(uint8_t*)0x7fff001fed3c = 0x4;
    *(uint8_t*)0x7fff001fed3b = 0xe8;
    *(uint8_t*)0x7fff001fed3a = 0x80;
    *(uint8_t*)0x7fff001fed39 = 0x9c;
    *(uint64_t*)0x7fff001fed38 = v7926;

    // 0x1416ae66d: mov edi, r12d
    *(bytes<0>*)<sym> = t392;

    // 0x1416ae670: and edi, r13d
    *(bytes<0>*)<sym> = t393;

    // 0x1416ae673: mov ecx, r12d
    *(bytes<0>*)<sym> = t392;

    // 0x1416ae676: and ecx, 0x1f1604
    *(bytes<0>*)<sym> = t394;

    // 0x1416ae67c: add ecx, ecx
    *(bytes<0>*)<sym> = t395;

    // 0x1416ae67e: lea r10d, [r12 + 0x3f1604]
    *(bytes<0>*)<sym> = t396;

    // 0x1416ae686: and r10d, r13d
    *(bytes<0>*)<sym> = t397;

    // 0x1416ae689: neg ecx
    *(bytes<0>*)<sym> = t398;

    // 0x1416ae68b: lea eax, [r12 + rcx]
    *(bytes<0>*)<sym> = t399;

    // 0x1416ae68f: add eax, 0x3f1604
    *(bytes<0>*)<sym> = t400;

    // 0x1416ae694: and eax, r13d
    *(bytes<0>*)<sym> = t401;

    // 0x1416ae69e: mov r9d, ecx
    *(bytes<0>*)<sym> = t402;

    // 0x1416ae6a1: and r9d, r13d
    *(bytes<0>*)<sym> = t403;

    // 0x1416ae6ab: and ebx, 0xde5db
    *(bytes<0>*)<sym> = t404;

    // 0x1416ae6b4: cmp eax, r10d
    *(bytes<0>*)<sym> = t405;

    // 0x1416ae6bb: cmp r10d, edi
    *(bytes<0>*)<sym> = t406;

    // 0x1416ae6be: adc ecx, 0x6f2ed
    *(bytes<0>*)<sym> = t407;

    // 0x1416ae6c6: sub edi, ebx
    *(bytes<0>*)<sym> = t408;

    // 0x1416ae6c8: sub edi, r14d
    *(bytes<0>*)<sym> = t409;

    // 0x1416ae6d5: and r15d, r13d
    *(bytes<0>*)<sym> = t410;

    // 0x1416ae6e3: and r12d, 0x92860
    *(bytes<0>*)<sym> = t411;

    // 0x1416ae6ea: and ecx, r13d
    *(bytes<0>*)<sym> = t412;

    // 0x1416ae6f0: add ebx, r14d
    *(bytes<0>*)<sym> = t413;

    // 0x1416ae6f7: and r13d, r14d
    *(bytes<0>*)<sym> = t414;

    // 0x1416ae6fc: cmp r15d, ecx
    *(bytes<0>*)<sym> = t415;

    // 0x1416ae702: or ebx, r13d
    *(bytes<0>*)<sym> = t416;

    // 0x1416ae705: or ebx, r12d
    *(bytes<0>*)<sym> = t417;

    // 0x1416ae708: cmp ecx, r9d
    *(bytes<0>*)<sym> = t418;

    // 0x1416ae70b: adc r10d, 0
    *(bytes<0>*)<sym> = t419;

    // 0x1416ae70f: sub r10d, ebx
    *(bytes<0>*)<sym> = t420;

    // 0x1416ae712: add r10d, 0x49430
    *(bytes<0>*)<sym> = t421;

    // 0x1416ae72d: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t422;
    *(uint8_t*)0x7fff001fed16 = t423;
    *(uint8_t*)0x7fff001fed15 = t424;
    *(uint8_t*)0x7fff001fed14 = t425;
    *(uint8_t*)0x7fff001fed13 = t426;
    *(uint8_t*)0x7fff001fed12 = t427;
    *(uint8_t*)0x7fff001fed11 = t428;
    *(uint64_t*)0x7fff001fed10 = v8326;

    // 0x1416ae74b: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x59;
    *(uint8_t*)0x7fff001fed66 = 0x4d;
    *(uint8_t*)0x7fff001fed65 = 0xfc;
    *(uint8_t*)0x7fff001fed64 = 0xcc;
    *(uint8_t*)0x7fff001fed63 = 0x83;
    *(uint8_t*)0x7fff001fed62 = 0x99;
    *(uint8_t*)0x7fff001fed61 = 0xf3;
    *(uint64_t*)0x7fff001fed60 = v8350;

    // 0x1416ae7b5: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t429;
    *(uint8_t*)0x7fff001fed36 = t430;
    *(uint8_t*)0x7fff001fed35 = t431;
    *(uint8_t*)0x7fff001fed34 = t432;
    *(uint8_t*)0x7fff001fed33 = t433;
    *(uint8_t*)0x7fff001fed32 = t434;
    *(uint8_t*)0x7fff001fed31 = t435;
    *(uint64_t*)0x7fff001fed30 = v8533;

    // 0x1416ae7fd: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8630;

    // 0x1416ae829: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8688;

    // 0x1416ae830: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t436;
    *(uint8_t*)0x7fff001fed7e = t437;
    *(uint8_t*)0x7fff001fed7d = t438;
    *(uint8_t*)0x7fff001fed7c = t439;
    *(uint8_t*)0x7fff001fed7b = t440;
    *(uint8_t*)0x7fff001fed7a = t441;
    *(uint8_t*)0x7fff001fed79 = t442;
    *(uint64_t*)0x7fff001fed78 = v8712;

    // 0x1416ae83e: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t443;
    *(uint8_t*)0x7fff001fedd6 = t444;
    *(uint8_t*)0x7fff001fedd5 = t445;
    *(uint8_t*)0x7fff001fedd4 = t446;
    *(uint8_t*)0x7fff001fedd3 = t447;
    *(uint8_t*)0x7fff001fedd2 = t448;
    *(uint8_t*)0x7fff001fedd1 = t449;
    *(uint64_t*)0x7fff001fedd0 = v8733;

    // 0x1416ae853: or eax, ecx
    *(bytes<0>*)<sym> = t450;

    // 0x1416ae855: lea edi, [r12 + rcx]
    *(bytes<0>*)<sym> = t450;

    // 0x1416ae878: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t451;
    *(uint8_t*)0x7fff001fed6e = t452;
    *(uint8_t*)0x7fff001fed6d = t453;
    *(uint8_t*)0x7fff001fed6c = t454;
    *(uint8_t*)0x7fff001fed6b = t455;
    *(uint8_t*)0x7fff001fed6a = t456;
    *(uint8_t*)0x7fff001fed69 = t457;
    *(uint64_t*)0x7fff001fed68 = v8797;

    // 0x1416ae891: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8826;

    // 0x1416ae895: mov ecx, r9d
    *(bytes<0>*)<sym> = t458;

    // 0x1416ae89d: and ecx, eax
    *(bytes<0>*)<sym> = t459;

    // 0x1416ae89f: and edx, eax
    *(bytes<0>*)<sym> = t460;

    // 0x1416ae8b7: mov r11d, eax
    *(bytes<0>*)<sym> = t461;

    // 0x1416ae8ba: and r11d, r8d
    *(bytes<0>*)<sym> = t462;

    // 0x1416ae8bd: lea esi, [rbx + rax]
    *(bytes<0>*)<sym> = t461;

    // 0x1416ae8c0: or eax, ebx
    *(bytes<0>*)<sym> = t461;

    // 0x1416ae8c5: cmp ecx, edx
    *(bytes<0>*)<sym> = t463;

    // 0x1416ae8cd: cmp edi, edx
    *(bytes<0>*)<sym> = t464;

    // 0x1416ae8d2: add esi, r10d
    *(bytes<0>*)<sym> = t465;

    // 0x1416ae8d7: and edx, r8d
    *(bytes<0>*)<sym> = t466;

    // 0x1416ae8da: sub esi, eax
    *(bytes<0>*)<sym> = t467;

    // 0x1416ae8dc: sub esi, ecx
    *(bytes<0>*)<sym> = t468;

    // 0x1416ae8de: and r8d, esi
    *(bytes<0>*)<sym> = t469;

    // 0x1416ae8fc: cmp r11d, edx
    *(bytes<0>*)<sym> = t470;

    // 0x1416ae903: add ebx, r10d
    *(bytes<0>*)<sym> = t471;

    // 0x1416ae906: test ebx, 0xfffffff
    *(bytes<0>*)<sym> = t472;

    // 0x1416ae915: cmp r8d, edx
    *(bytes<0>*)<sym> = t473;

    // 0x1416ae91b: add eax, ecx
    *(bytes<0>*)<sym> = t474;

    // 0x1416ae91d: neg eax
    *(bytes<0>*)<sym> = t475;

    // 0x1416ae91f: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t476;

    // 0x1416ae944: movzx eax, r14b
    *(bytes<0>*)<sym> = t477;
    *(bytes<0>*)<sym> = t478;

    // 0x1416ae97d: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416ae98b: cmp edx, esi
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x1416ae9a8: mov qword ptr [rdx + rsi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9275;

    // 0x1416ae9d7: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416ae9f1: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416ae9fa: cmp esi, r8d
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x1416aea08: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001fee47 = 0x35;
    *(uint8_t*)0x7fff001fee46 = 0x13;
    *(uint8_t*)0x7fff001fee45 = 0x3f;
    *(uint8_t*)0x7fff001fee44 = 0xf4;
    *(uint8_t*)0x7fff001fee43 = 0x5c;
    *(uint8_t*)0x7fff001fee42 = 0x1;
    *(uint8_t*)0x7fff001fee41 = 0x68;
    *(uint64_t*)0x7fff001fee40 = v9421;

    // 0x1416aea12: mov qword ptr [rsi + 8], r8
    *(uint8_t*)0x7fff001fee4f = t479;
    *(uint8_t*)0x7fff001fee4e = t480;
    *(uint8_t*)0x7fff001fee4d = t481;
    *(uint8_t*)0x7fff001fee4c = t482;
    *(uint8_t*)0x7fff001fee4b = t483;
    *(uint8_t*)0x7fff001fee4a = t484;
    *(uint8_t*)0x7fff001fee49 = t485;
    *(uint64_t*)0x7fff001fee48 = v9434;

    // 0x1416aea1d: mov qword ptr [rsi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t486;
    *(uint8_t*)0x7fff001fee76 = t487;
    *(uint8_t*)0x7fff001fee75 = t488;
    *(uint8_t*)0x7fff001fee74 = t489;
    *(uint8_t*)0x7fff001fee73 = t490;
    *(uint8_t*)0x7fff001fee72 = t491;
    *(uint8_t*)0x7fff001fee71 = t492;
    *(uint64_t*)0x7fff001fee70 = v9447;

    // 0x1416aea21: mov qword ptr [rsi + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v8668;

    // 0x1416aea2c: mov qword ptr [rsi + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t493;
    *(uint8_t*)0x7fff001fee96 = t494;
    *(uint8_t*)0x7fff001fee95 = t495;
    *(uint8_t*)0x7fff001fee94 = t496;
    *(uint8_t*)0x7fff001fee93 = t497;
    *(uint8_t*)0x7fff001fee92 = t498;
    *(uint8_t*)0x7fff001fee91 = t499;
    *(uint64_t*)0x7fff001fee90 = v9471;

    // 0x1416aeac7: or ebx, r10d
    *(bytes<0>*)<sym> = t500;

    // 0x1416aeaca: cmp rsi, r9
    *(bytes<0>*)<sym> = v9659;

    // 0x1416aeacd: adc r14d, r10d
    *(bytes<0>*)<sym> = t501;

    // 0x1416aead3: cmp rsi, rdx
    *(bytes<0>*)<sym> = v9659;

    // 0x1416aead6: sbb r14d, ebx
    *(bytes<0>*)<sym> = t502;

    // 0x1416aeae7: mov qword ptr [rsi + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t503;
    *(uint8_t*)0x7fff001feece = t504;
    *(uint8_t*)0x7fff001feecd = t505;
    *(uint8_t*)0x7fff001feecc = t506;
    *(uint8_t*)0x7fff001feecb = t507;
    *(uint8_t*)0x7fff001feeca = t508;
    *(uint8_t*)0x7fff001feec9 = t509;
    *(uint64_t*)0x7fff001feec8 = v9733;

    // 0x1416aeb24: mov qword ptr [rsi + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t510;
    *(uint8_t*)0x7fff001fef2e = t511;
    *(uint8_t*)0x7fff001fef2d = t512;
    *(uint8_t*)0x7fff001fef2c = t513;
    *(uint8_t*)0x7fff001fef2b = t514;
    *(uint8_t*)0x7fff001fef2a = t515;
    *(uint8_t*)0x7fff001fef29 = t516;
    *(uint64_t*)0x7fff001fef28 = v9857;

    // 0x1416aeb57: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xc9;
    *(uint8_t*)0x7fff001fedde = 0x8;
    *(uint8_t*)0x7fff001feddd = 0xff;
    *(uint8_t*)0x7fff001feddc = 0x65;
    *(uint8_t*)0x7fff001feddb = 0x90;
    *(uint8_t*)0x7fff001fedda = 0xd1;
    *(uint8_t*)0x7fff001fedd9 = 0x92;
    *(uint64_t*)0x7fff001fedd8 = v9900;

    // 0x1416aeb89: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9940;

    // 0x1416aec81: mov qword ptr [rcx + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0xad;
    *(uint8_t*)0x7fff001fef36 = 0xb2;
    *(uint8_t*)0x7fff001fef35 = 0x35;
    *(uint8_t*)0x7fff001fef34 = 0xed;
    *(uint8_t*)0x7fff001fef33 = 0x1a;
    *(uint8_t*)0x7fff001fef32 = 0x76;
    *(uint8_t*)0x7fff001fef31 = 0x57;
    *(uint64_t*)0x7fff001fef30 = v10239;

    // 0x1416aecc7: mov qword ptr [rcx + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t517;
    *(uint8_t*)0x7fff001fef46 = t518;
    *(uint8_t*)0x7fff001fef45 = t519;
    *(uint8_t*)0x7fff001fef44 = t520;
    *(uint8_t*)0x7fff001fef43 = t521;
    *(uint8_t*)0x7fff001fef42 = t522;
    *(uint8_t*)0x7fff001fef41 = t523;
    *(uint64_t*)0x7fff001fef40 = v10322;

    // 0x1416aecea: mov qword ptr [rcx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t524;
    *(uint8_t*)0x7fff001fef66 = t525;
    *(uint8_t*)0x7fff001fef65 = t526;
    *(uint8_t*)0x7fff001fef64 = t527;
    *(uint8_t*)0x7fff001fef63 = t528;
    *(uint8_t*)0x7fff001fef62 = t529;
    *(uint8_t*)0x7fff001fef61 = t530;
    *(uint64_t*)0x7fff001fef60 = v10355;

    // 0x1416aed0d: mov qword ptr [r10 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t531;
    *(uint8_t*)0x7fff001fef96 = t532;
    *(uint8_t*)0x7fff001fef95 = t533;
    *(uint8_t*)0x7fff001fef94 = t534;
    *(uint8_t*)0x7fff001fef93 = t535;
    *(uint8_t*)0x7fff001fef92 = t536;
    *(uint8_t*)0x7fff001fef91 = t537;
    *(uint64_t*)0x7fff001fef90 = v10392;

    // 0x1416aed53: mov qword ptr [r15 + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t538;
    *(uint8_t*)0x7fff001fef9e = t539;
    *(uint8_t*)0x7fff001fef9d = t540;
    *(uint8_t*)0x7fff001fef9c = t541;
    *(uint8_t*)0x7fff001fef9b = t542;
    *(uint8_t*)0x7fff001fef9a = t543;
    *(uint8_t*)0x7fff001fef99 = t544;
    *(uint64_t*)0x7fff001fef98 = v10456;

    // 0x1416aedc9: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10636;

    // 0x1416aede1: mov qword ptr [r15 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10657;

    // 0x140452bbe: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x2b;
    *(uint64_t*)0x7fff001fee38 = 0x140452bc3;

    // 0x140452bcb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x2b;
    *(uint64_t*)0x7fff001feff8 = 0x140452bcf;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t545;
    *(uint8_t*)0x7fff001feff6 = t546;
    *(uint8_t*)0x7fff001feff5 = t547;
    *(uint8_t*)0x7fff001feff4 = t548;
    *(uint8_t*)0x7fff001feff3 = t549;
    *(uint8_t*)0x7fff001feff2 = t550;
    *(uint8_t*)0x7fff001feff1 = t551;
    *(uint64_t*)0x7fff001feff0 = v10891;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t552;
    *(uint8_t*)0x7fff001fefee = t553;
    *(uint8_t*)0x7fff001fefed = t554;
    *(uint8_t*)0x7fff001fefec = t555;
    *(uint8_t*)0x7fff001fefeb = t556;
    *(uint8_t*)0x7fff001fefea = t557;
    *(uint8_t*)0x7fff001fefe9 = t558;
    *(uint64_t*)0x7fff001fefe8 = v10899;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t559;
    *(uint8_t*)0x7fff001fefe6 = t560;
    *(uint8_t*)0x7fff001fefe5 = t561;
    *(uint8_t*)0x7fff001fefe4 = t562;
    *(uint8_t*)0x7fff001fefe3 = t563;
    *(uint8_t*)0x7fff001fefe2 = t564;
    *(uint8_t*)0x7fff001fefe1 = t565;
    *(uint64_t*)0x7fff001fefe0 = v10931;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t566;
    *(uint8_t*)0x7fff001fefde = t567;
    *(uint8_t*)0x7fff001fefdd = t568;
    *(uint8_t*)0x7fff001fefdc = t569;
    *(uint8_t*)0x7fff001fefdb = t570;
    *(uint8_t*)0x7fff001fefda = t571;
    *(uint8_t*)0x7fff001fefd9 = t572;
    *(uint64_t*)0x7fff001fefd8 = v10929;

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
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;
```
