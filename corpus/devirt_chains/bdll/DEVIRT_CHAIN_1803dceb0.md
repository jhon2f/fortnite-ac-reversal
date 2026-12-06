# Devirtualized pseudocode — chain bdll_1803dceb0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803dceb0` |
| seed | `0xbac4492ac3a33142` |
| insns_emulated | `4000` |
| expected_insns | `6499` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1814d5cc8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3529 |
| raw mem_writes | 2549 |
| stmts after lifting | 6078 |
| constant-only writes before fold | 4746 |
| constant-only writes after fold  | 4746 |
| byte-stores coalesced | 306 |
| stmts killed by DCE | 3442 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fea70
   rip = 0x1814d5ccf
```

## CSE common sub-expressions

```
    t1 = (v2964 ^ v2962)
    t2 = (v2966 * v2962)
    t3 = (v2977 >> 0x3c)
    t4 = (v2986 >> 0x20)
    t5 = (v2988 >> (zext<64>(extract<7:0>(v2979)) & 0x3f))
    t6 = (v3004 ^ v3002)
    t7 = (v3006 * v3002)
    t8 = (v3017 >> 0x3c)
    t9 = (v3026 >> 0x20)
   t10 = (v3028 >> (zext<64>(extract<7:0>(v3019)) & 0x3f))
   t11 = (v2995 ^ v2973)
   t12 = (v3042 * v2962)
   t13 = (v3035 ^ v3013)
   t14 = (v3053 * v3002)
   t15 = (v3060 ^ v3049)
   t16 = concat(extract<63:8>(v3013), ((v3079 == 1) ? 0x1 : 0x0))
   t17 = (v3100 ^ v3087)
   t18 = (v3102 * v3087)
   t19 = (v3113 >> 0x3c)
   t20 = (v3122 >> 0x20)
   t21 = (v3124 >> (zext<64>(extract<7:0>(v3115)) & 0x3f))
   t22 = (v3131 ^ v3109)
   t23 = (v3138 * v3087)
   t24 = (v3145 ^ v3049)
   t25 = concat(0x0, ((v3182 == 1) ? 0x1 : 0x0))
   t26 = zext<?>(v3186)
   t27 = (v3198 ^ v3196)
   t28 = (v3200 * v3196)
   t29 = (v3211 >> 0x3c)
   t30 = (v3220 >> 0x20)
   t31 = (v3222 >> (zext<64>(extract<7:0>(v3213)) & 0x3f))
   t32 = (v3229 ^ v3207)
   t33 = (v3236 * v3196)
   t34 = concat(extract<63:8>(v3247), (((v3182 == 1) ? 0x1 : 0x0) & ((v3079 == 1) ? 0x1 : 0x0)))
   t35 = (v3243 ^ v3049)
   t36 = concat(0x0, ((v3271 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3285)
   t38 = zext<?>(v3288)
   t39 = (v3307 * v3289)
   t40 = (v3309 + v2234)
   t41 = concat(extract<63:8>(v2055), 0x1)
   t42 = (v4268 - v4270)
   t43 = (v4272 + v4250)
   t44 = (v4288 + v4280)
   t45 = (v20295 ^ v20293)
   t46 = (v20297 * v20293)
   t47 = (v20319 >> 0x3c)
   t48 = (v20304 >> 0x20)
   t49 = (v20328 >> (zext<64>(extract<7:0>(v20321)) & 0x3f))
   t50 = (v20335 ^ v20304)
   t51 = (v20616 * v20623)
   t52 = (v20625 ^ v3049)
   t53 = (v20688 + v20629)
   t54 = (v20690 * v3289)
   t55 = (v20713 - v20698)
   t56 = (v21139 ^ v21135)
   t57 = (v21141 * v21135)
   t58 = (v21152 >> 0x3c)
   t59 = (v21161 >> 0x20)
   t60 = (v21163 >> (zext<64>(extract<7:0>(v21154)) & 0x3f))
   t61 = (v21179 ^ v21177)
   t62 = (v21181 * v21177)
   t63 = (v21192 >> 0x3c)
   t64 = (v21201 >> 0x20)
   t65 = (v21203 >> (zext<64>(extract<7:0>(v21194)) & 0x3f))
   t66 = (v21219 ^ v21217)
   t67 = (v21221 * v21217)
   t68 = (v21232 >> 0x3c)
   t69 = (v21241 >> 0x20)
   t70 = (v21243 >> (zext<64>(extract<7:0>(v21234)) & 0x3f))
   t71 = (v21137 ^ v21257)
   t72 = (v21259 * v21257)
   t73 = (v21270 >> 0x3c)
   t74 = (v21279 >> 0x20)
   t75 = (v21281 >> (zext<64>(extract<7:0>(v21272)) & 0x3f))
   t76 = (v21356 + v21358)
   t77 = (v21349 - v21360)
   t78 = (v21376 + v21368)
   t79 = (v21423 - v21421)
   t80 = (v21448 - v21360)
   t81 = (v21170 ^ v21148)
   t82 = (v21474 * v21481)
   t83 = (v21210 ^ v21188)
   t84 = (v21487 * v21494)
   t85 = (v21496 ^ v21483)
   t86 = (v21507 ^ v21500)
   t87 = (v21250 ^ v21228)
   t88 = (v21516 * v21523)
   t89 = (v21525 ^ v21483)
   t90 = (v21536 ^ v21529)
   t91 = (v21538 | v21509)
   t92 = (v21288 ^ v21266)
   t93 = (v21552 * v21559)
   t94 = (v21561 ^ v21483)
   t95 = (v21572 ^ v21565)
   t96 = (v21632 + v21624)
   t97 = (v21574 | v21545)
   t98 = concat(0x0, ((v21669 == 1) ? 0x1 : 0x0))
   t99 = (v21707 >> 0x2c)
  t100 = (v21697 * v3434)
  t101 = (v21720 >> 0x2c)
  t102 = (v21729 >> 0x16)
  t103 = zext<?>(v21740)
  t104 = zext<?>(v21745)
  t105 = zext<?>(v21762)
  t106 = zext<?>(v21771)
  t107 = zext<?>(v21781)
  t108 = concat(0x0, (((~(v21798) & ~(v21802)) == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v21817)
  t110 = zext<?>(v21826)
  t111 = zext<?>(v21850)
  t112 = concat(0x0, (((~(v21867) & ~(v21871)) == 1) ? 0x1 : 0x0))
  t113 = concat(0x0, ((v21880 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v21886)
  t115 = zext<?>(v21894)
  t116 = zext<?>(v21906)
  t117 = (v21904 >> 0x16)
  t118 = zext<?>(v21922)
  t119 = concat(0x0, (((~(v21939) & ~(v21943)) == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v21947)
  t121 = zext<?>(v21956)
  t122 = zext<?>(v21959)
  t123 = concat(0x0, (((~(v21976) & ~(v21980)) == 1) ? 0x1 : 0x0))
  t124 = concat(0x0, ((v21996 == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v22000)
  t126 = zext<?>(v22008)
  t127 = zext<?>(v22016)
  t128 = zext<?>(v22036)
  t129 = zext<?>(v22045)
  t130 = (v21957 << 0x16)
  t131 = (v21923 | v22054)
  t132 = (v22046 << 0x2c)
  t133 = (v22061 & v22077)
  t134 = (v22079 | v22070)
  t135 = (v22095 ^ v22093)
  t136 = (v22097 * v22093)
  t137 = (v22108 >> 0x3c)
  t138 = (v22117 >> 0x20)
  t139 = (v22119 >> (zext<64>(extract<7:0>(v22110)) & 0x3f))
  t140 = (v22135 ^ v22133)
  t141 = (v22137 * v22133)
  t142 = (v22148 >> 0x3c)
  t143 = (v22157 >> 0x20)
  t144 = (v22159 >> (zext<64>(extract<7:0>(v22150)) & 0x3f))
  t145 = (v22175 ^ v22173)
  t146 = (v22177 * v22173)
  t147 = (v22188 >> 0x3c)
  t148 = (v22197 >> 0x20)
  t149 = (v22199 >> (zext<64>(extract<7:0>(v22190)) & 0x3f))
  t150 = (v22086 ^ v22213)
  t151 = (v22215 * v22213)
  t152 = (v22226 >> 0x3c)
  t153 = (v22235 >> 0x20)
  t154 = (v22237 >> (zext<64>(extract<7:0>(v22228)) & 0x3f))
  t155 = zext<?>(v22251)
  t156 = zext<?>(v22259)
  t157 = (v22267 >> 0x3f)
  t158 = zext<?>(v22280)
  t159 = zext<?>(v22288)
  t160 = concat(extract<63:8>(v22269), (extract<7:0>(v22269) ^ extract<7:0>(v22288)))
  t161 = concat(extract<63:8>(v22303), (extract<7:0>(v22288) ^ extract<7:0>(v22259)))
  t162 = concat(extract<63:8>(v22303), ((extract<7:0>(v22288) ^ extract<7:0>(v22259)) & (extract<7:0>(v22269) ^ extract<7:0>(v22288))))
  t163 = concat(extract<63:8>(v22303), (((extract<7:0>(v22288) ^ extract<7:0>(v22259)) & (extract<7:0>(v22269) ^ extract<7:0>(v22288))) ^ extract<7:0>(v22259)))
  t164 = (v22126 ^ v22104)
  t165 = (v22326 * v22333)
  t166 = (v22166 ^ v22144)
  t167 = (v22339 * v22346)
  t168 = (v22335 ^ v22348)
  t169 = (v22359 ^ v22352)
  t170 = (v22206 ^ v22184)
  t171 = (v22368 * v22375)
  t172 = (v22377 ^ v22348)
  t173 = (v22388 ^ v22381)
  t174 = (v22390 | v22361)
  t175 = (v22244 ^ v22222)
  t176 = (v22404 * v22213)
  t177 = (v22411 ^ v22348)
  t178 = (v22422 ^ v22415)
  t179 = (v22424 | v22397)
  t180 = concat(extract<63:8>(v22303), ~((((extract<7:0>(v22288) ^ extract<7:0>(v22259)) & (extract<7:0>(v22269) ^ extract<7:0>(v22288))) ^ extract<7:0>(v22259))))
  t181 = concat(extract<63:8>(v22415), ((v22436 == 0) ? 0x1 : 0x0))
  t182 = concat(extract<63:8>(v22415), (((v22436 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v22288) ^ extract<7:0>(v22259)) & (extract<7:0>(v22269) ^ extract<7:0>(v22288))) ^ extract<7:0>(v22259)))))
  t183 = concat(extract<63:8>(v22289), (extract<7:0>(v22288) ^ (((v22436 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v22288) ^ extract<7:0>(v22259)) & (extract<7:0>(v22269) ^ extract<7:0>(v22288))) ^ extract<7:0>(v22259))))))
  t184 = concat(extract<63:8>(v22289), ((extract<7:0>(v22288) ^ (((v22436 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v22288) ^ extract<7:0>(v22259)) & (extract<7:0>(v22269) ^ extract<7:0>(v22288))) ^ extract<7:0>(v22259))))) & (extract<7:0>(v22269) ^ extract<7:0>(v22288))))
  t185 = concat(extract<63:8>(v22289), (((extract<7:0>(v22288) ^ (((v22436 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v22288) ^ extract<7:0>(v22259)) & (extract<7:0>(v22269) ^ extract<7:0>(v22288))) ^ extract<7:0>(v22259))))) & (extract<7:0>(v22269) ^ extract<7:0>(v22288))) ^ (((v22436 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v22288) ^ extract<7:0>(v22259)) & (extract<7:0>(v22269) ^ extract<7:0>(v22288))) ^ extract<7:0>(v22259))))))
  t186 = (v22470 + v3343)
  t187 = (v22472 + v20741)
  t188 = zext<?>(v22525)
  t189 = zext<?>(v22544)
  t190 = (v22506 + v22559)
  t191 = concat(extract<63:8>(v22397), 0x1)
  t192 = -(v22673)
  t193 = (v22700 - v22673)
  t194 = (v22702 - v22685)
  t195 = zext<?>(v22765)
  t196 = concat(extract<63:8>(v22766), (((v3271 == 1) ? 0x1 : 0x0) & ((v3079 == 1) ? 0x1 : 0x0)))
  t197 = (v22782 * v22784)
  t198 = (v22895 - v22888)
  t199 = (v22905 + v22897)
  t200 = (v22969 * v22971)
  t201 = (v22971 - v22977)
  t202 = (v22973 - v22977)
  t203 = (v23038 * v22673)
  t204 = (v23044 + v22673)
  t205 = (v23044 + v22720)
  t206 = (v22675 - v23048)
  t207 = (v23040 - v23070)
  t208 = -(v23070)
  t209 = (v22720 + v23046)
  t210 = extract<63:56>(v2059)
  t211 = extract<55:48>(v2059)
  t212 = extract<47:40>(v2059)
  t213 = extract<39:32>(v2059)
  t214 = extract<31:24>(v2059)
  t215 = extract<23:16>(v2059)
  t216 = extract<15:8>(v2059)
  t217 = extract<63:56>(v2050)
  t218 = extract<55:48>(v2050)
  t219 = extract<47:40>(v2050)
  t220 = extract<39:32>(v2050)
  t221 = extract<31:24>(v2050)
  t222 = extract<23:16>(v2050)
  t223 = extract<15:8>(v2050)
  t224 = extract<63:56>(v2056)
  t225 = extract<55:48>(v2056)
  t226 = extract<47:40>(v2056)
  t227 = extract<39:32>(v2056)
  t228 = extract<31:24>(v2056)
  t229 = extract<23:16>(v2056)
  t230 = extract<15:8>(v2056)
  t231 = extract<63:56>(v2048)
  t232 = extract<55:48>(v2048)
  t233 = extract<47:40>(v2048)
  t234 = extract<39:32>(v2048)
  t235 = extract<31:24>(v2048)
  t236 = extract<23:16>(v2048)
  t237 = extract<15:8>(v2048)
  t238 = extract<63:56>(v2049)
  t239 = extract<55:48>(v2049)
  t240 = extract<47:40>(v2049)
  t241 = extract<39:32>(v2049)
  t242 = extract<31:24>(v2049)
  t243 = extract<23:16>(v2049)
  t244 = extract<15:8>(v2049)
  t245 = extract<63:56>(v2055)
  t246 = extract<55:48>(v2055)
  t247 = extract<47:40>(v2055)
  t248 = extract<39:32>(v2055)
  t249 = extract<31:24>(v2055)
  t250 = extract<23:16>(v2055)
  t251 = extract<15:8>(v2055)
  t252 = extract<63:56>(v2054)
  t253 = extract<55:48>(v2054)
  t254 = extract<47:40>(v2054)
  t255 = extract<39:32>(v2054)
  t256 = extract<31:24>(v2054)
  t257 = extract<23:16>(v2054)
  t258 = extract<15:8>(v2054)
  t259 = extract<63:56>(v2051)
  t260 = extract<55:48>(v2051)
  t261 = extract<47:40>(v2051)
  t262 = extract<39:32>(v2051)
  t263 = extract<31:24>(v2051)
  t264 = extract<23:16>(v2051)
  t265 = extract<15:8>(v2051)
  t266 = extract<63:56>(v2247)
  t267 = extract<55:48>(v2247)
  t268 = extract<47:40>(v2247)
  t269 = extract<39:32>(v2247)
  t270 = extract<31:24>(v2247)
  t271 = extract<23:16>(v2247)
  t272 = extract<15:8>(v2247)
  t273 = extract<63:56>(v2058)
  t274 = extract<55:48>(v2058)
  t275 = extract<47:40>(v2058)
  t276 = extract<39:32>(v2058)
  t277 = extract<31:24>(v2058)
  t278 = extract<23:16>(v2058)
  t279 = extract<15:8>(v2058)
  t280 = extract<63:56>(v2053)
  t281 = extract<55:48>(v2053)
  t282 = extract<47:40>(v2053)
  t283 = extract<39:32>(v2053)
  t284 = extract<31:24>(v2053)
  t285 = extract<23:16>(v2053)
  t286 = extract<15:8>(v2053)
  t287 = extract<63:56>(v2057)
  t288 = extract<55:48>(v2057)
  t289 = extract<47:40>(v2057)
  t290 = extract<39:32>(v2057)
  t291 = extract<31:24>(v2057)
  t292 = extract<23:16>(v2057)
  t293 = extract<15:8>(v2057)
  t294 = (v3064 - v3071)
  t295 = extract<63:56>(v2792)
  t296 = extract<55:48>(v2792)
  t297 = extract<47:40>(v2792)
  t298 = extract<39:32>(v2792)
  t299 = extract<31:24>(v2792)
  t300 = extract<23:16>(v2792)
  t301 = extract<15:8>(v2792)
  t302 = extract<63:56>(v3049)
  t303 = extract<55:48>(v3049)
  t304 = extract<47:40>(v3049)
  t305 = extract<39:32>(v3049)
  t306 = extract<31:24>(v3049)
  t307 = extract<23:16>(v3049)
  t308 = extract<15:8>(v3049)
  t309 = (v3160 - v3167)
  t310 = extract<31:0>(v3184)
  t311 = ((v3182 == 1) ? 0x1 : 0x0)
  t312 = (v3256 - v3263)
  t313 = ((v3271 == 1) ? 0x1 : 0x0)
  t314 = extract<31:0>(v3275)
  t315 = (((v3182 == 1) ? 0x1 : 0x0) & ((v3079 == 1) ? 0x1 : 0x0))
  t316 = zext<?>(v3284)
  t317 = (v3285 & extract<31:0>(v3275))
  t318 = extract<63:56>(v3289)
  t319 = extract<55:48>(v3289)
  t320 = extract<47:40>(v3289)
  t321 = extract<39:32>(v3289)
  t322 = extract<31:24>(v3288)
  t323 = extract<23:16>(v3288)
  t324 = extract<15:8>(v3288)
  t325 = extract<63:56>(v3324)
  t326 = extract<55:48>(v3324)
  t327 = extract<47:40>(v3324)
  t328 = extract<39:32>(v3324)
  t329 = extract<31:24>(v3324)
  t330 = extract<23:16>(v3324)
  t331 = extract<15:8>(v3324)
  t332 = extract<63:56>(v3356)
  t333 = extract<55:48>(v3356)
  t334 = extract<47:40>(v3356)
  t335 = extract<39:32>(v3356)
  t336 = extract<31:24>(v3356)
  t337 = extract<23:16>(v3356)
  t338 = extract<15:8>(v3356)
  t339 = extract<63:56>(v3369)
  t340 = extract<55:48>(v3369)
  t341 = extract<47:40>(v3369)
  t342 = extract<39:32>(v3369)
  t343 = extract<31:24>(v3369)
  t344 = extract<23:16>(v3369)
  t345 = extract<15:8>(v3369)
  t346 = extract<63:56>(v3408)
  t347 = extract<55:48>(v3408)
  t348 = extract<47:40>(v3408)
  t349 = extract<39:32>(v3408)
  t350 = extract<31:24>(v3408)
  t351 = extract<23:16>(v3408)
  t352 = extract<15:8>(v3408)
  t353 = extract<63:56>(v3421)
  t354 = extract<55:48>(v3421)
  t355 = extract<47:40>(v3421)
  t356 = extract<39:32>(v3421)
  t357 = extract<31:24>(v3421)
  t358 = extract<23:16>(v3421)
  t359 = extract<15:8>(v3421)
  t360 = extract<63:56>(v3434)
  t361 = extract<55:48>(v3434)
  t362 = extract<47:40>(v3434)
  t363 = extract<39:32>(v3434)
  t364 = extract<31:24>(v3434)
  t365 = extract<23:16>(v3434)
  t366 = extract<15:8>(v3434)
  t367 = extract<63:56>(v3447)
  t368 = extract<55:48>(v3447)
  t369 = extract<47:40>(v3447)
  t370 = extract<39:32>(v3447)
  t371 = extract<31:24>(v3447)
  t372 = extract<23:16>(v3447)
  t373 = extract<15:8>(v3447)
  t374 = extract<63:56>(v3460)
  t375 = extract<55:48>(v3460)
  t376 = extract<47:40>(v3460)
  t377 = extract<39:32>(v3460)
  t378 = extract<31:24>(v3460)
  t379 = extract<23:16>(v3460)
  t380 = extract<15:8>(v3460)
  t381 = extract<63:56>(v3473)
  t382 = extract<55:48>(v3473)
  t383 = extract<47:40>(v3473)
  t384 = extract<39:32>(v3473)
  t385 = extract<31:24>(v3473)
  t386 = extract<23:16>(v3473)
  t387 = extract<15:8>(v3473)
  t388 = extract<63:56>(v3525)
  t389 = extract<55:48>(v3525)
  t390 = extract<47:40>(v3525)
  t391 = extract<39:32>(v3525)
  t392 = extract<31:24>(v3525)
  t393 = extract<23:16>(v3525)
  t394 = extract<15:8>(v3525)
  t395 = extract<63:56>(v20304)
  t396 = extract<55:48>(v20304)
  t397 = extract<47:40>(v20304)
  t398 = extract<39:32>(v20304)
  t399 = extract<31:24>(v20304)
  t400 = extract<23:16>(v20304)
  t401 = extract<15:8>(v20304)
  t402 = extract<63:56>(v20629)
  t403 = extract<55:48>(v20629)
  t404 = extract<47:40>(v20629)
  t405 = extract<39:32>(v20629)
  t406 = extract<31:24>(v20629)
  t407 = extract<23:16>(v20629)
  t408 = extract<15:8>(v20629)
  t409 = extract<63:56>(v20698)
  t410 = extract<55:48>(v20698)
  t411 = extract<47:40>(v20698)
  t412 = extract<39:32>(v20698)
  t413 = extract<31:24>(v20698)
  t414 = extract<23:16>(v20698)
  t415 = extract<15:8>(v20698)
  t416 = extract<63:56>(v20741)
  t417 = extract<55:48>(v20741)
  t418 = extract<47:40>(v20741)
  t419 = extract<39:32>(v20741)
  t420 = extract<31:24>(v20741)
  t421 = extract<23:16>(v20741)
  t422 = extract<15:8>(v20741)
  t423 = extract<31:0>(v21677)
  t424 = extract<31:0>(v21731)
  t425 = (v21740 & 0x3fffff)
  t426 = extract<31:0>(v21705)
  t427 = (extract<31:0>(v21705) & 0x3fffff)
  t428 = (v21762 & 0x3fffff)
  t429 = (v21771 - v21781)
  t430 = extract<63:56>(v21782)
  t431 = extract<55:48>(v21782)
  t432 = extract<47:40>(v21782)
  t433 = extract<39:32>(v21782)
  t434 = extract<31:24>(v21781)
  t435 = extract<23:16>(v21781)
  t436 = extract<15:8>(v21781)
  t437 = extract<31:0>(v21815)
  t438 = (extract<31:0>(v21743) + v21817)
  t439 = extract<63:56>(v21827)
  t440 = extract<55:48>(v21827)
  t441 = extract<47:40>(v21827)
  t442 = extract<39:32>(v21827)
  t443 = extract<31:24>(v21826)
  t444 = extract<23:16>(v21826)
  t445 = extract<15:8>(v21826)
  t446 = (v21826 & 0x3fffff)
  t447 = (v21745 - v21850)
  t448 = (extract<31:0>(v21884) & extract<31:0>(v21815))
  t449 = (v21886 | extract<31:0>(v21873))
  t450 = (extract<31:0>(v21716) + v21762)
  t451 = (v21906 & 0x3fffff)
  t452 = (v21781 - v21922)
  t453 = (extract<31:0>(v21915) + extract<31:0>(v21945))
  t454 = extract<31:0>((v21948 + v21837))
  t455 = (0x3fffff & v21956)
  t456 = (v21850 - v21959)
  t457 = (v21947 & 0x3fffff)
  t458 = (extract<31:0>(v21998) & extract<31:0>(v21945))
  t459 = (v22000 | extract<31:0>(v21982))
  t460 = (v21894 + extract<31:0>(v21709))
  t461 = extract<63:56>(v22017)
  t462 = extract<55:48>(v22017)
  t463 = extract<47:40>(v22017)
  t464 = extract<39:32>(v22017)
  t465 = extract<31:24>(v22016)
  t466 = extract<23:16>(v22016)
  t467 = extract<15:8>(v22016)
  t468 = (extract<31:0>(v21722) + v22016)
  t469 = (v22036 + v22008)
  t470 = (v22045 >> 0x13)
  t471 = (v22251 & 0x1)
  t472 = (v22016 >> 0x13)
  t473 = (v22280 & 0x1)
  t474 = (((extract<7:0>(v22288) ^ (((v22436 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v22288) ^ extract<7:0>(v22259)) & (extract<7:0>(v22269) ^ extract<7:0>(v22288))) ^ extract<7:0>(v22259))))) & (extract<7:0>(v22269) ^ extract<7:0>(v22288))) ^ (((v22436 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v22288) ^ extract<7:0>(v22259)) & (extract<7:0>(v22269) ^ extract<7:0>(v22288))) ^ extract<7:0>(v22259)))))
  t475 = zext<?>(v22524)
  t476 = extract<31:24>(v22525)
  t477 = extract<23:16>(v22525)
  t478 = extract<15:8>(v22525)
  t479 = extract<63:56>(v22575)
  t480 = extract<55:48>(v22575)
  t481 = extract<47:40>(v22575)
  t482 = extract<39:32>(v22575)
  t483 = extract<31:24>(v22575)
  t484 = extract<23:16>(v22575)
  t485 = extract<15:8>(v22575)
  t486 = extract<63:56>(v22685)
  t487 = extract<55:48>(v22685)
  t488 = extract<47:40>(v22685)
  t489 = extract<39:32>(v22685)
  t490 = extract<31:24>(v22685)
  t491 = extract<23:16>(v22685)
  t492 = extract<15:8>(v22685)
  t493 = (((v3271 == 1) ? 0x1 : 0x0) & ((v3079 == 1) ? 0x1 : 0x0))
  t494 = extract<31:0>(v22768)
  t495 = extract<63:56>(v23019)
  t496 = extract<55:48>(v23019)
  t497 = extract<47:40>(v23019)
  t498 = extract<39:32>(v23019)
  t499 = extract<31:24>(v23019)
  t500 = extract<23:16>(v23019)
  t501 = extract<15:8>(v23019)
  t502 = extract<63:56>(v23136)
  t503 = extract<55:48>(v23136)
  t504 = extract<47:40>(v23136)
  t505 = extract<39:32>(v23136)
  t506 = extract<31:24>(v23136)
  t507 = extract<23:16>(v23136)
  t508 = extract<15:8>(v23136)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181329fac: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1814d2187: mov rbp, rsp
    rbp = v2770;

    // 0x1814d218a: sub rsp, 0x3c0
    rsp = 0x7fff001fea70;

    // 0x1814d2191: mov r11, qword ptr [r12 + 0xb8]
    r11 = v2054;

    // 0x1814d2199: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x1814d21a1: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1814d2234: add rax, rdx
    rax = v2946;

    // 0x1814d2241: mov rsi, r11
    rsi = v2792;

    // 0x1814d2244: xor rsi, rdx
    rsi = t1;

    // 0x1814d2247: imul rsi, rdx
    rsi = t2;

    // 0x1814d224b: mov rcx, rsi
    rcx = v2973;

    // 0x1814d224e: shr rcx, 0x3c
    rcx = t3;

    // 0x1814d2252: mov r10, rsi
    r10 = v2973;

    // 0x1814d2255: shr r10, 0x20
    r10 = t4;

    // 0x1814d2259: shr r10, cl
    r10 = t5;

    // 0x1814d2266: mov r8, r11
    r8 = v2792;

    // 0x1814d2269: xor r8, rdi
    r8 = t6;

    // 0x1814d226c: imul r8, rdi
    r8 = t7;

    // 0x1814d2270: mov rcx, r8
    rcx = v3013;

    // 0x1814d2273: shr rcx, 0x3c
    rcx = t8;

    // 0x1814d2277: mov r9, r8
    r9 = v3013;

    // 0x1814d227a: shr r9, 0x20
    r9 = t9;

    // 0x1814d227e: shr r9, cl
    r9 = t10;

    // 0x1814d2281: xor r10, rsi
    r10 = t11;

    // 0x1814d2284: imul r10, rdx
    r10 = t12;

    // 0x1814d2288: xor r9, r8
    r9 = t13;

    // 0x1814d228b: imul r9, rdi
    r9 = t14;

    // 0x1814d228f: xor r9, r10
    r9 = t15;

    // 0x1814d229f: sete r8b
    r8 = t16;

    // 0x1814d22bb: mov rsi, r11
    rsi = v2792;

    // 0x1814d22be: xor rsi, rdx
    rsi = t17;

    // 0x1814d22c1: imul rsi, rdx
    rsi = t18;

    // 0x1814d22c5: mov rcx, rsi
    rcx = v3109;

    // 0x1814d22c8: shr rcx, 0x3c
    rcx = t19;

    // 0x1814d22cc: mov rdi, rsi
    rdi = v3109;

    // 0x1814d22cf: shr rdi, 0x20
    rdi = t20;

    // 0x1814d22d3: shr rdi, cl
    rdi = t21;

    // 0x1814d22d6: xor rdi, rsi
    rdi = t22;

    // 0x1814d22d9: imul rdi, rdx
    rdi = t23;

    // 0x1814d22e4: xor rdi, r10
    rdi = t24;

    // 0x1814d22f6: sete dl
    rdx = t25;

    // 0x1814d22f9: mov ebx, edx
    rbx = t26;

    // 0x1814d230b: mov rsi, r11
    rsi = v2792;

    // 0x1814d230e: xor rsi, rdx
    rsi = t27;

    // 0x1814d2311: imul rsi, rdx
    rsi = t28;

    // 0x1814d2315: mov rcx, rsi
    rcx = v3207;

    // 0x1814d2318: shr rcx, 0x3c
    rcx = t29;

    // 0x1814d231c: mov rdi, rsi
    rdi = v3207;

    // 0x1814d231f: shr rdi, 0x20
    rdi = t30;

    // 0x1814d2323: shr rdi, cl
    rdi = t31;

    // 0x1814d2326: xor rdi, rsi
    rdi = t32;

    // 0x1814d2329: imul rdi, rdx
    rdi = t33;

    // 0x1814d232d: mov ecx, ebx
    rcx = t26;

    // 0x1814d232f: and cl, r8b
    rcx = t34;

    // 0x1814d2332: xor rdi, r10
    rdi = t35;

    // 0x1814d2347: sete sil
    rsi = t36;

    // 0x1814d2351: movzx edx, cl
    rdx = t37;

    // 0x1814d2354: and edx, esi
    rdx = t38;

    // 0x1814d2367: imul rcx, rdx
    rcx = t39;

    // 0x1814d2372: add rcx, qword ptr [r12 + 0x50]
    rcx = t40;

    // 0x1814d237e: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1814d2389: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1814d2395: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1814d23b9: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1814d23c5: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1814d23d4: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1814d23e0: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1814d23ef: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1814d23fe: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1814d2428: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1814d2434: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1814d2479: mov rsi, rax
    rsi = v3566;

    // 0x1814d247c: xor rsi, r9
    rsi = v3568;

    // 0x1814d2483: mov rcx, rsi
    rcx = v3579;

    // 0x1814d248a: mov rdx, rsi
    rdx = v3579;

    // 0x1814d24a1: mov r8, rax
    r8 = v3566;

    // 0x1814d24a4: xor r8, rdi
    r8 = v3615;

    // 0x1814d24ab: mov rcx, r8
    rcx = v3626;

    // 0x1814d24b2: mov rsi, r8
    rsi = v3626;

    // 0x1814d24d4: mov r8, rax
    r8 = v3566;

    // 0x1814d24d7: xor r8, rdi
    r8 = v3677;

    // 0x1814d24de: mov rcx, r8
    rcx = v3688;

    // 0x1814d24e5: mov r9, r8
    r9 = v3688;

    // 0x1814d2520: mov r8, rax
    r8 = v3566;

    // 0x1814d2523: xor r8, rsi
    r8 = v3760;

    // 0x1814d252a: mov rcx, r8
    rcx = v3771;

    // 0x1814d2531: mov r9, r8
    r9 = v3771;

    // 0x1814d2576: mov r12, r14
    r12 = v2794;

    // 0x1814d257f: setne r15b
    r15 = t41;

    // 0x1814d2583: mov rdi, rax
    rdi = v3566;

    // 0x1814d258a: mov r8, rax
    r8 = v3566;

    // 0x1814d2632: imul rsi, rax
    rsi = v3858;

    // 0x1814d2640: mov rdi, r12
    rdi = v3856;

    // 0x1814d2658: add rcx, rdx
    rcx = v4213;

    // 0x1814d2681: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3473;

    // 0x1814d268f: sub rcx, r10
    rcx = t42;

    // 0x1814d2692: add rcx, rax
    rcx = t43;

    // 0x1814d269f: add rax, rcx
    rax = t44;

    // 0x1814d26ac: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3512;

    // 0x1814d26b4: add rax, rcx
    rax = v4290;

    // 0x1814d26b7: mov r9, qword ptr [rbp - 0x238]
    r9 = v2824;

    // 0x1814d26d0: mov rax, qword ptr [rbp - 0x58]
    rax = v3499;

    // 0x1814d26da: mov r14, rax
    r14 = v4326;

    // 0x1814d26ea: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x1814d2732: add rsi, rdx
    rsi = v4430;

    // 0x1814d2745: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v3395;

    // 0x1814d2767: mov rcx, rax
    rcx = v4497;

    // 0x1814d2786: mov rax, r14
    rax = v4337;

    // 0x1814d281b: mov r9, rsi
    r9 = v4796;

    // 0x1814d2832: mov r11, r12
    r11 = v4706;

    // 0x1814d2873: mov r12, qword ptr [rbp - 0x28]
    r12 = v2796;

    // 0x1814d288c: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4497;

    // 0x1814d28e8: mov r13, r11
    r13 = v4832;

    // 0x1814d2980: mov r9, rax
    r9 = v5319;

    // 0x1814d2983: xor r9, r8
    r9 = v5326;

    // 0x1814d298a: mov rcx, r9
    rcx = v5337;

    // 0x1814d2991: mov rdi, r9
    rdi = v5337;

    // 0x1814d29a5: mov r11, rax
    r11 = v5319;

    // 0x1814d29a8: xor r11, r10
    r11 = v5366;

    // 0x1814d29af: mov rcx, r11
    rcx = v5377;

    // 0x1814d29b6: mov rsi, r11
    rsi = v5377;

    // 0x1814d29e8: mov r9, rax
    r9 = v5319;

    // 0x1814d29eb: xor r9, rdi
    r9 = v5444;

    // 0x1814d29f2: mov rcx, r9
    rcx = v5455;

    // 0x1814d29f9: mov r10, r9
    r10 = v5455;

    // 0x1814d2a27: xor rax, r8
    rax = v5518;

    // 0x1814d2a2e: mov rcx, rax
    rcx = v5527;

    // 0x1814d2a35: mov r9, rax
    r9 = v5527;

    // 0x1814d2a60: mov r9, qword ptr [rbp - 0x58]
    r9 = v3499;

    // 0x1814d2a8a: mov rdi, r15
    rdi = v4322;

    // 0x1814d2aed: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4903;

    // 0x1814d2b1e: mov r13, qword ptr [rbp - 0x40]
    r13 = v4497;

    // 0x1814d2b36: mov r12, r13
    r12 = v5919;

    // 0x1814d2b4a: mov r13, r9
    r13 = v5612;

    // 0x1814d2b74: mov r15, rdi
    r15 = v6001;

    // 0x1814d2bb4: mov r12, qword ptr [rbp - 0x10]
    r12 = v4322;

    // 0x1814d2bdb: mov r11, r8
    r11 = v6195;

    // 0x1814d2c28: mov r9, qword ptr [rbp - 0x40]
    r9 = v4497;

    // 0x1814d2d30: mov r15, rdx
    r15 = v6730;

    // 0x1814d2d33: xor r15, rcx
    r15 = v6737;

    // 0x1814d2d3a: mov rcx, r15
    rcx = v6748;

    // 0x1814d2d41: mov rbx, r15
    rbx = v6748;

    // 0x1814d2d55: mov r10, rdx
    r10 = v6730;

    // 0x1814d2d58: xor r10, rcx
    r10 = v6777;

    // 0x1814d2d5f: mov rcx, r10
    rcx = v6788;

    // 0x1814d2d66: mov rsi, r10
    rsi = v6788;

    // 0x1814d2d7a: mov r8, rdx
    r8 = v6730;

    // 0x1814d2d7d: xor r8, r13
    r8 = v6817;

    // 0x1814d2d84: mov rcx, r8
    rcx = v6828;

    // 0x1814d2d8b: mov rdi, r8
    rdi = v6828;

    // 0x1814d2da2: mov r11, qword ptr [rbp - 0x58]
    r11 = v3499;

    // 0x1814d2dcb: xor rdx, rax
    rdx = v6943;

    // 0x1814d2dd2: mov rcx, rdx
    rcx = v6952;

    // 0x1814d2dd9: mov r12, rdx
    r12 = v6952;

    // 0x1814d2e72: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5807;

    // 0x1814d2eb4: mov rdx, rsi
    rdx = v7240;

    // 0x1814d2eb7: xor rdx, rax
    rdx = v7247;

    // 0x1814d2ebe: mov rcx, rdx
    rcx = v7258;

    // 0x1814d2ec5: mov r9, rdx
    r9 = v7258;

    // 0x1814d2ed9: mov r10, rsi
    r10 = v7240;

    // 0x1814d2edc: xor r10, r13
    r10 = v7287;

    // 0x1814d2ee3: mov rcx, r10
    rcx = v7298;

    // 0x1814d2eea: mov r11, r10
    r11 = v7298;

    // 0x1814d2efe: mov r14, rsi
    r14 = v7240;

    // 0x1814d2f01: xor r14, rbx
    r14 = v7327;

    // 0x1814d2f08: mov rcx, r14
    rcx = v7338;

    // 0x1814d2f0f: mov r12, r14
    r12 = v7338;

    // 0x1814d2f16: shr r12, cl
    r12 = v7353;

    // 0x1814d2f23: xor rsi, rdi
    rsi = v7367;

    // 0x1814d2f2a: mov rcx, rsi
    rcx = v7376;

    // 0x1814d2f31: mov rax, rsi
    rax = v7376;

    // 0x1814d2fa2: mov rax, qword ptr [rbp - 0xb0]
    rax = v6271;

    // 0x1814d2fb0: mov rdx, rax
    rdx = v7533;

    // 0x1814d2fc5: mov rax, qword ptr [rbp - 0x108]
    rax = v4832;

    // 0x1814d2fd5: mov rsi, rax
    rsi = v7580;

    // 0x1814d3018: mov rsi, qword ptr [rbp - 0x268]
    rsi = v6076;

    // 0x1814d303c: mov rdi, qword ptr [rbp - 0x270]
    rdi = v4634;

    // 0x1814d30a3: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2796;

    // 0x1814d3114: mov r11, qword ptr [rbp - 0x58]
    r11 = v3499;

    // 0x1814d3118: mov r8, r11
    r8 = v8096;

    // 0x1814d311f: mov r9, qword ptr [rbp - 0x10]
    r9 = v4322;

    // 0x1814d3123: mov rax, r9
    rax = v8107;

    // 0x1814d313b: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4497;

    // 0x1814d313f: mov rdx, rdi
    rdx = v8146;

    // 0x1814d3153: mov rbx, r11
    rbx = v8096;

    // 0x1814d3167: mov rsi, rdi
    rsi = v8146;

    // 0x1814d316a: mov r14, rdi
    r14 = v8146;

    // 0x1814d3178: mov rdi, r9
    rdi = v8107;

    // 0x1814d31ea: mov rsi, r11
    rsi = v8096;

    // 0x1814d31f1: mov rdi, r14
    rdi = v8201;

    // 0x1814d31f4: mov rax, r14
    rax = v8201;

    // 0x1814d3202: mov r12, r9
    r12 = v8107;

    // 0x1814d320f: mov rax, r11
    rax = v8096;

    // 0x1814d3266: mov rdx, r12
    rdx = v8492;

    // 0x1814d3318: mov rdi, r15
    rdi = v8860;

    // 0x1814d331b: xor rdi, rax
    rdi = v8867;

    // 0x1814d3322: mov rcx, rdi
    rcx = v8878;

    // 0x1814d3329: mov r8, rdi
    r8 = v8878;

    // 0x1814d333d: mov r12, r15
    r12 = v8860;

    // 0x1814d3340: xor r12, r14
    r12 = v8907;

    // 0x1814d3347: mov rcx, r12
    rcx = v8918;

    // 0x1814d334e: mov r13, r12
    r13 = v8918;

    // 0x1814d3362: mov rdx, r15
    rdx = v8860;

    // 0x1814d3365: xor rdx, r10
    rdx = v8947;

    // 0x1814d336c: mov rcx, rdx
    rcx = v8958;

    // 0x1814d3373: mov rax, rdx
    rax = v8958;

    // 0x1814d3387: xor r15, r11
    r15 = v8987;

    // 0x1814d338e: mov rcx, r15
    rcx = v8996;

    // 0x1814d3395: mov rsi, r15
    rsi = v8996;

    // 0x1814d33aa: mov r9, qword ptr [rbp - 0xe8]
    r9 = v6895;

    // 0x1814d3440: mov rax, qword ptr [rbp - 0x48]
    rax = v8375;

    // 0x1814d346e: mov r11, qword ptr [rbp - 0x10]
    r11 = v4322;

    // 0x1814d3472: mov r8, r11
    r8 = v9326;

    // 0x1814d3479: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3499;

    // 0x1814d347d: mov rsi, rcx
    rsi = v9337;

    // 0x1814d3498: mov r15, rdi
    r15 = v9368;

    // 0x1814d34a2: mov r10, qword ptr [rbp - 0x40]
    r10 = v4497;

    // 0x1814d34a6: mov rsi, r10
    rsi = v9389;

    // 0x1814d34ba: mov rsi, rcx
    rsi = v9337;

    // 0x1814d34c6: mov rdi, r10
    rdi = v9389;

    // 0x1814d34c9: mov rdx, r10
    rdx = v9389;

    // 0x1814d34d7: mov rdi, r11
    rdi = v9326;

    // 0x1814d34da: mov r13, r11
    r13 = v9326;

    // 0x1814d3511: mov r15, r14
    r15 = v9551;

    // 0x1814d353c: mov rdx, r13
    rdx = v9469;

    // 0x1814d353f: mov r12, r13
    r12 = v9469;

    // 0x1814d359d: mov r11, qword ptr [rbp - 0x98]
    r11 = v3486;

    // 0x1814d35aa: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3499;

    // 0x1814d35b4: mov rsi, rdx
    rsi = v9616;

    // 0x1814d35bb: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4497;

    // 0x1814d35dc: mov rdi, rbx
    rdi = v9822;

    // 0x1814d35df: mov r9, rbx
    r9 = v9822;

    // 0x1814d362b: mov r14, qword ptr [rbp - 0x1c0]
    r14 = v9368;

    // 0x1814d3684: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3499;

    // 0x1814d368d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4322;

    // 0x1814d369f: mov rax, rdx
    rax = v10151;

    // 0x1814d36fc: mov r9, r8
    r9 = v10307;

    // 0x1814d36ff: xor r9, rax
    r9 = v10314;

    // 0x1814d3706: mov rcx, r9
    rcx = v10325;

    // 0x1814d370d: mov r14, r9
    r14 = v10325;

    // 0x1814d3721: mov rdi, r8
    rdi = v10307;

    // 0x1814d3724: xor rdi, r12
    rdi = v10354;

    // 0x1814d372b: mov rcx, rdi
    rcx = v10365;

    // 0x1814d3732: mov r13, rdi
    r13 = v10365;

    // 0x1814d3746: mov rsi, r8
    rsi = v10307;

    // 0x1814d3749: xor rsi, r11
    rsi = v10394;

    // 0x1814d3750: mov rcx, rsi
    rcx = v10405;

    // 0x1814d3757: mov rdx, rsi
    rdx = v10405;

    // 0x1814d376b: xor r8, r10
    r8 = v10434;

    // 0x1814d3772: mov rcx, r8
    rcx = v10443;

    // 0x1814d3779: mov rax, r8
    rax = v10443;

    // 0x1814d3780: shr rax, cl
    rax = v10458;

    // 0x1814d37e6: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10178;

    // 0x1814d382f: mov rsi, qword ptr [rbp - 0x218]
    rsi = v8223;

    // 0x1814d3850: mov rdx, qword ptr [rbp - 0x190]
    rdx = v8243;

    // 0x1814d388e: mov r14, qword ptr [rbp - 0xd8]
    r14 = v8333;

    // 0x1814d38e8: mov r9, r11
    r9 = v10944;

    // 0x1814d38eb: xor r9, rbx
    r9 = v10951;

    // 0x1814d38f2: mov rcx, r9
    rcx = v10962;

    // 0x1814d38f9: mov rdx, r9
    rdx = v10962;

    // 0x1814d390d: mov r8, r11
    r8 = v10944;

    // 0x1814d3910: xor r8, rax
    r8 = v10991;

    // 0x1814d3917: mov rcx, r8
    rcx = v11002;

    // 0x1814d391e: mov r12, r8
    r12 = v11002;

    // 0x1814d3932: mov rdi, r11
    rdi = v10944;

    // 0x1814d3935: xor rdi, rax
    rdi = v11031;

    // 0x1814d393c: mov rcx, rdi
    rcx = v11042;

    // 0x1814d3943: mov rsi, rdi
    rsi = v11042;

    // 0x1814d3957: xor r11, rax
    r11 = v11071;

    // 0x1814d395e: mov rcx, r11
    rcx = v11080;

    // 0x1814d3965: mov rax, r11
    rax = v11080;

    // 0x1814d39fc: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v9744;

    // 0x1814d3a3e: mov rax, qword ptr [rbp - 0x48]
    rax = v8375;

    // 0x1814d3a52: mov r15, qword ptr [rbp - 0x228]
    r15 = v10782;

    // 0x1814d3a7f: mov r10, qword ptr [rbp - 0x218]
    r10 = v10811;

    // 0x1814d3a8c: mov rdi, qword ptr [rbp - 0x350]
    rdi = v9551;

    // 0x1814d3ae1: mov rax, qword ptr [rbp - 0xe8]
    rax = v6895;

    // 0x1814d3af3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2796;

    // 0x1814d3b3f: mov rdx, qword ptr [rbp - 0x208]
    rdx = v9307;

    // 0x1814d3b58: mov rax, rdx
    rax = v11780;

    // 0x1814d3b70: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8333;

    // 0x1814d3b83: mov rdi, qword ptr [rbp - 0x48]
    rdi = v8375;

    // 0x1814d3bfe: mov r8, qword ptr [rbp - 0x40]
    r8 = v4497;

    // 0x1814d3c05: mov rax, qword ptr [rbp - 0x98]
    rax = v3486;

    // 0x1814d3c12: mov r10, r8
    r10 = v12037;

    // 0x1814d3c1f: mov r8, qword ptr [rbp - 0x1e0]
    r8 = v3395;

    // 0x1814d3c35: mov rdx, qword ptr [rbp - 0x230]
    rdx = v11109;

    // 0x1814d3c48: mov rdx, r10
    rdx = v12052;

    // 0x1814d3c94: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4514;

    // 0x1814d3cb6: mov rdi, r9
    rdi = v12249;

    // 0x1814d3ccf: mov r12, rdi
    r12 = v12324;

    // 0x1814d3ce6: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4668;

    // 0x1814d3d21: mov rsi, rdx
    rsi = v12461;

    // 0x1814d3d2b: mov r8, r10
    r8 = v12367;

    // 0x1814d3d76: mov r10, r8
    r10 = v12587;

    // 0x1814d3d79: mov rax, qword ptr [rbp - 0x40]
    rax = v4497;

    // 0x1814d3e5f: mov rsi, r10
    rsi = v12935;

    // 0x1814d3e62: xor rsi, rax
    rsi = v12942;

    // 0x1814d3e69: mov rcx, rsi
    rcx = v12953;

    // 0x1814d3e70: mov r11, rsi
    r11 = v12953;

    // 0x1814d3e84: mov r12, r10
    r12 = v12935;

    // 0x1814d3e87: xor r12, rax
    r12 = v12982;

    // 0x1814d3e8e: mov rcx, r12
    rcx = v12993;

    // 0x1814d3e95: mov r15, r12
    r15 = v12993;

    // 0x1814d3ea9: mov r14, r10
    r14 = v12935;

    // 0x1814d3eac: xor r14, r9
    r14 = v13022;

    // 0x1814d3eb3: mov rcx, r14
    rcx = v13033;

    // 0x1814d3eba: mov r13, r14
    r13 = v13033;

    // 0x1814d3ece: xor r10, rdi
    r10 = v13062;

    // 0x1814d3ed5: mov rcx, r10
    rcx = v13071;

    // 0x1814d3edc: mov rax, r10
    rax = v13071;

    // 0x1814d3ef9: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3486;

    // 0x1814d3fb7: mov rdi, qword ptr [rbp - 0x220]
    rdi = v12535;

    // 0x1814d3fbe: mov rax, qword ptr [rbp - 0x38]
    rax = v5807;

    // 0x1814d3fcf: mov r8, rbx
    r8 = v13143;

    // 0x1814d3fd8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5923;

    // 0x1814d4014: mov rdx, r8
    rdx = v13417;

    // 0x1814d4021: mov r15, qword ptr [rbp - 0x168]
    r15 = v5954;

    // 0x1814d4041: mov rcx, r10
    rcx = v13538;

    // 0x1814d4057: mov r13, rcx
    r13 = v13613;

    // 0x1814d4072: mov r14, qword ptr [rbp - 0x210]
    r14 = v6123;

    // 0x1814d40b8: mov r10, r14
    r10 = v13660;

    // 0x1814d40dd: mov r9, qword ptr [rbp - 0x100]
    r9 = v6338;

    // 0x1814d40fe: mov rax, qword ptr [rbp - 0x70]
    rax = v5923;

    // 0x1814d41dc: mov r10, r9
    r10 = v14204;

    // 0x1814d41df: xor r10, rax
    r10 = v14211;

    // 0x1814d41e6: mov rcx, r10
    rcx = v14222;

    // 0x1814d41ed: mov r13, r10
    r13 = v14222;

    // 0x1814d41f4: shr r13, cl
    r13 = v14237;

    // 0x1814d4201: mov r8, r9
    r8 = v14204;

    // 0x1814d4204: xor r8, rax
    r8 = v14251;

    // 0x1814d420b: mov rcx, r8
    rcx = v14262;

    // 0x1814d4212: mov rdx, r8
    rdx = v14262;

    // 0x1814d4226: mov rdi, r9
    rdi = v14204;

    // 0x1814d4229: xor rdi, rax
    rdi = v14291;

    // 0x1814d4230: mov rcx, rdi
    rcx = v14302;

    // 0x1814d4237: mov rsi, rdi
    rsi = v14302;

    // 0x1814d424b: xor r9, r14
    r9 = v14331;

    // 0x1814d4252: mov rcx, r9
    rcx = v14340;

    // 0x1814d4259: mov r12, r9
    r12 = v14340;

    // 0x1814d4269: mov r11, qword ptr [rbp - 0x40]
    r11 = v4497;

    // 0x1814d4364: mov rdx, r15
    rdx = v14685;

    // 0x1814d4367: xor rdx, rax
    rdx = v14692;

    // 0x1814d436e: mov rcx, rdx
    rcx = v14703;

    // 0x1814d4375: mov r11, rdx
    r11 = v14703;

    // 0x1814d4389: mov r14, r15
    r14 = v14685;

    // 0x1814d438c: xor r14, rbx
    r14 = v14732;

    // 0x1814d4393: mov rcx, r14
    rcx = v14743;

    // 0x1814d439a: mov r12, r14
    r12 = v14743;

    // 0x1814d43ae: mov r10, r15
    r10 = v14685;

    // 0x1814d43b1: xor r10, r9
    r10 = v14772;

    // 0x1814d43b8: mov rcx, r10
    rcx = v14783;

    // 0x1814d43bf: mov r13, r10
    r13 = v14783;

    // 0x1814d43d3: xor r15, rdi
    r15 = v14812;

    // 0x1814d43da: mov rcx, r15
    rcx = v14821;

    // 0x1814d43e1: mov rax, r15
    rax = v14821;

    // 0x1814d43e8: shr rax, cl
    rax = v14836;

    // 0x1814d4453: mov rax, qword ptr [rbp - 0x168]
    rax = v13781;

    // 0x1814d4461: mov rdx, rax
    rdx = v14978;

    // 0x1814d448a: mov rdi, qword ptr [rbp - 0x250]
    rdi = v12324;

    // 0x1814d44bb: mov rdi, qword ptr [rbp - 0x190]
    rdi = v12371;

    // 0x1814d44ee: mov rdi, qword ptr [rbp - 0x248]
    rdi = v13613;

    // 0x1814d4554: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2796;

    // 0x1814d459a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v13394;

    // 0x1814d45ab: mov rax, rcx
    rax = v15508;

    // 0x1814d45c5: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3486;

    // 0x1814d45cc: mov rax, rsi
    rax = v15543;

    // 0x1814d45d3: mov rcx, qword ptr [rbp - 0x200]
    rcx = v8150;

    // 0x1814d45e1: mov rdx, rcx
    rdx = v15560;

    // 0x1814d45e8: mov rdx, rsi
    rdx = v15543;

    // 0x1814d45eb: mov r10, rsi
    r10 = v15543;

    // 0x1814d45f2: mov r8, qword ptr [rbp - 0x260]
    r8 = v8420;

    // 0x1814d462a: mov rdx, r10
    rdx = v15581;

    // 0x1814d463f: mov r15, qword ptr [rbp - 0xf8]
    r15 = v8474;

    // 0x1814d471f: mov rsi, r11
    rsi = v16023;

    // 0x1814d4722: xor rsi, rax
    rsi = v16030;

    // 0x1814d4729: mov rcx, rsi
    rcx = v16041;

    // 0x1814d4730: mov r14, rsi
    r14 = v16041;

    // 0x1814d4737: shr r14, cl
    r14 = v16056;

    // 0x1814d4744: mov r13, r11
    r13 = v16023;

    // 0x1814d4747: xor r13, rax
    r13 = v16070;

    // 0x1814d474e: mov rcx, r13
    rcx = v16081;

    // 0x1814d4755: mov r15, r13
    r15 = v16081;

    // 0x1814d4769: mov rdi, r11
    rdi = v16023;

    // 0x1814d476c: xor rdi, r12
    rdi = v16110;

    // 0x1814d4773: mov rcx, rdi
    rcx = v16121;

    // 0x1814d477a: mov rdx, rdi
    rdx = v16121;

    // 0x1814d4791: xor r11, r10
    r11 = v16158;

    // 0x1814d4798: mov rcx, r11
    rcx = v16167;

    // 0x1814d479f: mov r9, r11
    r9 = v16167;

    // 0x1814d47b1: mov r8, qword ptr [rbp - 0x40]
    r8 = v14385;

    // 0x1814d485b: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v15899;

    // 0x1814d4891: mov r9, qword ptr [rbp - 0x160]
    r9 = v8203;

    // 0x1814d489e: mov r12, qword ptr [rbp - 0x98]
    r12 = v3486;

    // 0x1814d48a5: mov rax, r12
    rax = v16510;

    // 0x1814d4920: mov rdx, r9
    rdx = v16523;

    // 0x1814d4940: mov rax, qword ptr [rbp - 0xf8]
    rax = v15775;

    // 0x1814d4982: mov rdx, r12
    rdx = v16510;

    // 0x1814d4989: mov rax, qword ptr [rbp - 0x68]
    rax = v9393;

    // 0x1814d49a4: mov rsi, r12
    rsi = v16510;

    // 0x1814d49b1: mov r15, qword ptr [rbp - 0x188]
    r15 = v9449;

    // 0x1814d49f5: mov r13, r12
    r13 = v16510;

    // 0x1814d49fc: mov r10, qword ptr [rbp - 0x2a0]
    r10 = v9598;

    // 0x1814d4a21: mov r8, r15
    r8 = v17113;

    // 0x1814d4a46: mov r9, r10
    r9 = v17068;

    // 0x1814d4a6c: mov r8, qword ptr [rbp - 0x298]
    r8 = v9875;

    // 0x1814d4a84: mov rax, qword ptr [rbp - 0x68]
    rax = v9393;

    // 0x1814d4b18: mov rax, qword ptr [rbp - 0x40]
    rax = v14385;

    // 0x1814d4b70: mov r10, r9
    r10 = v17670;

    // 0x1814d4b73: xor r10, r12
    r10 = v17677;

    // 0x1814d4b7a: mov rcx, r10
    rcx = v17688;

    // 0x1814d4b81: mov r13, r10
    r13 = v17688;

    // 0x1814d4b95: mov r8, r9
    r8 = v17670;

    // 0x1814d4b98: xor r8, r15
    r8 = v17717;

    // 0x1814d4b9f: mov rcx, r8
    rcx = v17728;

    // 0x1814d4ba6: mov rdx, r8
    rdx = v17728;

    // 0x1814d4bba: mov rdi, r9
    rdi = v17670;

    // 0x1814d4bbd: xor rdi, r14
    rdi = v17757;

    // 0x1814d4bc4: mov rcx, rdi
    rcx = v17768;

    // 0x1814d4bcb: mov rsi, rdi
    rsi = v17768;

    // 0x1814d4bdf: xor r9, r11
    r9 = v17797;

    // 0x1814d4be6: mov rcx, r9
    rcx = v17806;

    // 0x1814d4bed: mov rax, r9
    rax = v17806;

    // 0x1814d4c50: mov rcx, qword ptr [rbp - 0x40]
    rcx = v17557;

    // 0x1814d4c5a: mov rsi, rcx
    rsi = v17952;

    // 0x1814d4c69: mov rdi, qword ptr [rbp - 0x188]
    rdi = v17226;

    // 0x1814d4c99: mov rbx, rax
    rbx = v18047;

    // 0x1814d4c9c: xor rbx, r11
    rbx = v18054;

    // 0x1814d4ca3: mov rcx, rbx
    rcx = v18065;

    // 0x1814d4caa: mov r14, rbx
    r14 = v18065;

    // 0x1814d4cbe: mov r8, rax
    r8 = v18047;

    // 0x1814d4cc1: xor r8, rdi
    r8 = v18094;

    // 0x1814d4cc8: mov rcx, r8
    rcx = v18105;

    // 0x1814d4ccf: mov rsi, r8
    rsi = v18105;

    // 0x1814d4ce3: mov r9, rax
    r9 = v18047;

    // 0x1814d4ce6: xor r9, r10
    r9 = v18134;

    // 0x1814d4ced: mov rcx, r9
    rcx = v18145;

    // 0x1814d4cf4: mov r15, r9
    r15 = v18145;

    // 0x1814d4d08: xor rax, r12
    rax = v18174;

    // 0x1814d4d0f: mov rcx, rax
    rcx = v18183;

    // 0x1814d4d16: mov r13, rax
    r13 = v18183;

    // 0x1814d4d7b: mov rax, qword ptr [rbp - 0x160]
    rax = v17191;

    // 0x1814d4d89: mov rsi, rax
    rsi = v18338;

    // 0x1814d4d9d: mov r8, qword ptr [rbp - 0xf8]
    r8 = v15775;

    // 0x1814d4db0: mov rdi, qword ptr [rbp - 0x40]
    rdi = v17557;

    // 0x1814d4db9: mov rax, r8
    rax = v18377;

    // 0x1814d4dc5: mov r8, rax
    r8 = v18413;

    // 0x1814d4df3: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v17023;

    // 0x1814d4e5f: mov rax, qword ptr [rbp - 0x98]
    rax = v3486;

    // 0x1814d4e77: mov r15, qword ptr [rbp - 0x28]
    r15 = v2796;

    // 0x1814d4ebd: mov rsi, qword ptr [rbp - 0x390]
    rsi = v16480;

    // 0x1814d4ed4: mov rax, rsi
    rax = v18863;

    // 0x1814d4ee6: mov rcx, qword ptr [rbp - 0x290]
    rcx = v15609;

    // 0x1814d4f26: mov rax, qword ptr [rbp - 0x218]
    rax = v10811;

    // 0x1814d4f82: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v15899;

    // 0x1814d4f9d: mov rcx, qword ptr [rbp - 0x200]
    rcx = v16219;

    // 0x1814d4fe0: mov rax, qword ptr [rbp - 0x1e0]
    rax = v3395;

    // 0x1814d501c: mov r10, qword ptr [rbp - 0x100]
    r10 = v16592;

    // 0x1814d502a: mov rcx, qword ptr [rbp - 0x48]
    rcx = v16767;

    // 0x1814d5059: mov rax, r10
    rax = v19310;

    // 0x1814d5062: mov rdi, rax
    rdi = v19392;

    // 0x1814d5071: mov r11, rdi
    r11 = v19417;

    // 0x1814d510f: mov r8, qword ptr [rbp - 0x1e0]
    r8 = v3395;

    // 0x1814d5116: mov rcx, r8
    rcx = v19649;

    // 0x1814d511f: mov rcx, r8
    rcx = v19649;

    // 0x1814d517c: mov rdi, qword ptr [rbp - 0x140]
    rdi = v4366;

    // 0x1814d5183: mov rsi, rdi
    rsi = v19794;

    // 0x1814d5186: xor rsi, rax
    rsi = v19792;

    // 0x1814d518d: mov rcx, rsi
    rcx = v19805;

    // 0x1814d5194: mov r14, rsi
    r14 = v19805;

    // 0x1814d51a8: mov r9, rdi
    r9 = v19794;

    // 0x1814d51ab: mov r12, rdi
    r12 = v19794;

    // 0x1814d51ae: xor r9, r8
    r9 = v19834;

    // 0x1814d51b5: mov rcx, r9
    rcx = v19847;

    // 0x1814d51bc: mov rdi, r9
    rdi = v19847;

    // 0x1814d51ee: mov r10, qword ptr [rbp - 0x1d0]
    r10 = v3856;

    // 0x1814d5216: mov r10, qword ptr [rbp - 0x150]
    r10 = v4403;

    // 0x1814d5235: mov rsi, r14
    rsi = v20003;

    // 0x1814d523f: mov r14, qword ptr [rbp - 0x148]
    r14 = v2854;

    // 0x1814d5246: imul r11, r14
    r11 = v19957;

    // 0x1814d5261: mov rax, rsi
    rax = v20007;

    // 0x1814d527b: mov rdi, r12
    rdi = v19838;

    // 0x1814d5287: xor rdi, rsi
    rdi = v20091;

    // 0x1814d528e: mov rcx, rdi
    rcx = v20108;

    // 0x1814d5295: mov r9, rdi
    r9 = v20108;

    // 0x1814d52a9: mov r8, rax
    r8 = v20079;

    // 0x1814d52d6: mov rdi, r12
    rdi = v19838;

    // 0x1814d52d9: xor rdi, rsi
    rdi = v20198;

    // 0x1814d52e0: mov rcx, rdi
    rcx = v20209;

    // 0x1814d52e7: mov r9, rdi
    r9 = v20209;

    // 0x1814d5322: mov r9, qword ptr [rbp - 0x158]
    r9 = v2792;

    // 0x1814d5329: xor r9, rcx
    r9 = t45;

    // 0x1814d532c: imul r9, rcx
    r9 = t46;

    // 0x1814d5337: mov rcx, r9
    rcx = v20304;

    // 0x1814d533a: shr rcx, 0x3c
    rcx = t47;

    // 0x1814d533e: shr r9, 0x20
    r9 = t48;

    // 0x1814d5342: shr r9, cl
    r9 = t49;

    // 0x1814d534f: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3512;

    // 0x1814d5353: mov r10, rbx
    r10 = v20344;

    // 0x1814d5356: xor r10, rax
    r10 = v20342;

    // 0x1814d535d: mov rcx, r10
    rcx = v20355;

    // 0x1814d5364: mov rdi, r10
    rdi = v20355;

    // 0x1814d5378: xor rbx, r12
    rbx = v20384;

    // 0x1814d537f: mov rcx, rbx
    rcx = v20393;

    // 0x1814d5386: mov rsi, rbx
    rsi = v20393;

    // 0x1814d5390: mov rax, r14
    rax = v20020;

    // 0x1814d5395: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2796;

    // 0x1814d53a3: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4159;

    // 0x1814d53b4: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4446;

    // 0x1814d53cd: mov rcx, qword ptr [rbp - 0x150]
    rcx = v19977;

    // 0x1814d53df: add rcx, qword ptr [rbp - 0x68]
    rcx = v20045;

    // 0x1814d53e3: mov r8, qword ptr [rbp - 0x238]
    r8 = v2824;

    // 0x1814d5403: mov rdx, qword ptr [rbp - 0x138]
    rdx = v2905;

    // 0x1814d5429: add rax, rcx
    rax = v20567;

    // 0x1814d5441: add r11, qword ptr [rbp - 0x170]
    r11 = v20026;

    // 0x1814d5448: xor r9, qword ptr [rbp - 0x158]
    r9 = t50;

    // 0x1814d5459: imul r9, rax
    r9 = t51;

    // 0x1814d545d: xor r9, qword ptr [rbp - 0x1b8]
    r9 = t52;

    // 0x1814d548e: mov r13, r8
    r13 = v20515;

    // 0x1814d549b: add rax, r9
    rax = t53;

    // 0x1814d549e: imul rax, qword ptr [rbp - 0x310]
    rax = t54;

    // 0x1814d54b7: sub rcx, rax
    rcx = t55;

    // 0x1814d54ba: or r14, r15
    r14 = v20457;

    // 0x1814d54c4: imul rcx, r14
    rcx = v20715;

    // 0x1814d54d2: mov r8, rsi
    r8 = v20667;

    // 0x1814d5500: mov r15, qword ptr [rbp - 0x60]
    r15 = v3512;

    // 0x1814d5504: mov rdx, r15
    rdx = v20805;

    // 0x1814d5507: xor rdx, rax
    rdx = v20803;

    // 0x1814d550e: mov rcx, rdx
    rcx = v20816;

    // 0x1814d5515: mov rsi, rdx
    rsi = v20816;

    // 0x1814d555b: mov rdx, r15
    rdx = v20805;

    // 0x1814d555e: xor rdx, rax
    rdx = v20912;

    // 0x1814d5565: mov rcx, rdx
    rcx = v20923;

    // 0x1814d556c: mov rsi, rdx
    rsi = v20923;

    // 0x1814d5573: shr rsi, cl
    rsi = v20938;

    // 0x1814d55ba: mov r9, r15
    r9 = v20805;

    // 0x1814d55bd: xor r9, rax
    r9 = v21035;

    // 0x1814d55cb: mov rcx, r9
    rcx = v21046;

    // 0x1814d55e3: mov r15, qword ptr [rbp - 0x140]
    r15 = v4366;

    // 0x1814d55ea: xor r15, rax
    r15 = v21084;

    // 0x1814d55f1: mov rcx, r15
    rcx = v21095;

    // 0x1814d55f8: mov rax, r15
    rax = v21095;

    // 0x1814d55ff: shr rax, cl
    rax = v21110;

    // 0x1814d5613: mov rbx, qword ptr [rbp - 0x240]
    rbx = v3356;

    // 0x1814d561a: mov r11, rbx
    r11 = v21137;

    // 0x1814d561d: xor r11, rax
    r11 = t56;

    // 0x1814d5620: imul r11, rax
    r11 = t57;

    // 0x1814d5624: mov rcx, r11
    rcx = v21148;

    // 0x1814d5627: shr rcx, 0x3c
    rcx = t58;

    // 0x1814d562b: mov r8, r11
    r8 = v21148;

    // 0x1814d562e: shr r8, 0x20
    r8 = t59;

    // 0x1814d5632: shr r8, cl
    r8 = t60;

    // 0x1814d563f: mov rdi, rbx
    rdi = v21137;

    // 0x1814d5642: xor rdi, rax
    rdi = t61;

    // 0x1814d5645: imul rdi, rax
    rdi = t62;

    // 0x1814d5649: mov rcx, rdi
    rcx = v21188;

    // 0x1814d564c: shr rcx, 0x3c
    rcx = t63;

    // 0x1814d5650: mov r10, rdi
    r10 = v21188;

    // 0x1814d5653: shr r10, 0x20
    r10 = t64;

    // 0x1814d5657: shr r10, cl
    r10 = t65;

    // 0x1814d5664: mov rsi, rbx
    rsi = v21137;

    // 0x1814d5667: xor rsi, rax
    rsi = t66;

    // 0x1814d566a: imul rsi, rax
    rsi = t67;

    // 0x1814d566e: mov rcx, rsi
    rcx = v21228;

    // 0x1814d5671: shr rcx, 0x3c
    rcx = t68;

    // 0x1814d5675: mov rdx, rsi
    rdx = v21228;

    // 0x1814d5678: shr rdx, 0x20
    rdx = t69;

    // 0x1814d567c: shr rdx, cl
    rdx = t70;

    // 0x1814d5689: xor rbx, rax
    rbx = t71;

    // 0x1814d568c: imul rbx, rax
    rbx = t72;

    // 0x1814d5690: mov rcx, rbx
    rcx = v21266;

    // 0x1814d5693: shr rcx, 0x3c
    rcx = t73;

    // 0x1814d5697: mov rax, rbx
    rax = v21266;

    // 0x1814d569a: shr rax, 0x20
    rax = t74;

    // 0x1814d569e: shr rax, cl
    rax = t75;

    // 0x1814d56a1: mov r14, r13
    r14 = v20686;

    // 0x1814d56be: mov r13, qword ptr [rbp - 0x68]
    r13 = v20521;

    // 0x1814d56c2: mov r12, qword ptr [rbp - 0x138]
    r12 = v20575;

    // 0x1814d56e9: mov rcx, qword ptr [rbp - 0x158]
    rcx = v20698;

    // 0x1814d56f0: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v20741;

    // 0x1814d56f7: add rcx, r12
    rcx = t76;

    // 0x1814d56fa: sub r9, rcx
    r9 = t77;

    // 0x1814d5707: add r12, r9
    r12 = t78;

    // 0x1814d570a: mov r9, qword ptr [rbp - 0x150]
    r9 = v20968;

    // 0x1814d5727: lea r9, [rcx + r12]
    r9 = v21360;

    // 0x1814d5735: sub r12, r9
    r12 = t79;

    // 0x1814d5738: mov r13, qword ptr [rbp - 0x1d8]
    r13 = v21117;

    // 0x1814d575e: sub r13, rcx
    r13 = t80;

    // 0x1814d5761: xor r8, r11
    r8 = t81;

    // 0x1814d576e: imul r8, rcx
    r8 = t82;

    // 0x1814d5772: xor r10, rdi
    r10 = t83;

    // 0x1814d577f: imul r10, rcx
    r10 = t84;

    // 0x1814d5783: xor r10, r8
    r10 = t85;

    // 0x1814d5790: xor rcx, r10
    rcx = t86;

    // 0x1814d5793: xor rdx, rsi
    rdx = t87;

    // 0x1814d57a0: imul rdx, rsi
    rdx = t88;

    // 0x1814d57a4: xor rdx, r8
    rdx = t89;

    // 0x1814d57b1: xor rsi, rdx
    rsi = t90;

    // 0x1814d57b4: or rsi, rcx
    rsi = t91;

    // 0x1814d57b7: xor rax, rbx
    rax = t92;

    // 0x1814d57c4: imul rax, rcx
    rax = t93;

    // 0x1814d57c8: xor rax, r8
    rax = t94;

    // 0x1814d57d5: xor rcx, rax
    rcx = t95;

    // 0x1814d57e7: mov rax, qword ptr [rbp - 0x90]
    rax = v20483;

    // 0x1814d57f8: sub r13, qword ptr [rbp - 0x120]
    r13 = v21466;

    // 0x1814d57ff: sub r13, r12
    r13 = v21616;

    // 0x1814d580c: add rdx, r13
    rdx = t96;

    // 0x1814d581c: or rcx, rsi
    rcx = t97;

    // 0x1814d5826: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v20671;

    // 0x1814d5830: sete al
    rax = t98;

    // 0x1814d5854: mov rax, qword ptr [rbp - 0x180]
    rax = v3473;

    // 0x1814d585b: mov rdx, rax
    rdx = v21705;

    // 0x1814d585e: shr rdx, 0x2c
    rdx = t99;

    // 0x1814d5862: imul r9, qword ptr [rbp - 0x78]
    r9 = t100;

    // 0x1814d5867: mov rcx, r9
    rcx = v21716;

    // 0x1814d586a: shr rcx, 0x2c
    rcx = t101;

    // 0x1814d586e: mov r8, rax
    r8 = v21705;

    // 0x1814d5871: shr r8, 0x16
    r8 = t102;

    // 0x1814d587a: mov ebx, r8d
    rbx = t103;

    // 0x1814d587d: mov r11, r8
    r11 = v21731;

    // 0x1814d5880: and ebx, edi
    rbx = t104;

    // 0x1814d5889: add esi, eax
    rsi = t105;

    // 0x1814d588b: and eax, edi
    rax = t106;

    // 0x1814d588d: mov r14d, esi
    r14 = t105;

    // 0x1814d5890: and r14d, edi
    r14 = t107;

    // 0x1814d58a0: seta r10b
    r10 = t108;

    // 0x1814d58a4: add r8d, r10d
    r8 = t109;

    // 0x1814d58a7: add r11d, r8d
    r11 = t110;

    // 0x1814d58aa: mov eax, r11d
    rax = t110;

    // 0x1814d58ad: mov r15, r11
    r15 = v21827;

    // 0x1814d58b7: and eax, edi
    rax = t111;

    // 0x1814d58be: seta r11b
    r11 = t112;

    // 0x1814d58cb: sete r8b
    r8 = t113;

    // 0x1814d58cf: and r8d, r10d
    r8 = t114;

    // 0x1814d58d2: or r8d, r11d
    r8 = t115;

    // 0x1814d58d5: mov r11, r8
    r11 = v21895;

    // 0x1814d58d8: mov r8, r9
    r8 = v21716;

    // 0x1814d58db: add r9d, esi
    r9 = t116;

    // 0x1814d58de: shr r8, 0x16
    r8 = t117;

    // 0x1814d58e2: and r9d, edi
    r9 = t118;

    // 0x1814d58ea: seta bl
    rbx = t119;

    // 0x1814d58ed: add r8d, ebx
    r8 = t120;

    // 0x1814d58f0: lea esi, [r8 + r15]
    rsi = t121;

    // 0x1814d58f4: and edi, esi
    rdi = t122;

    // 0x1814d58fb: seta r10b
    r10 = t123;

    // 0x1814d5908: sete al
    rax = t124;

    // 0x1814d590b: and eax, ebx
    rax = t125;

    // 0x1814d590d: or eax, r10d
    rax = t126;

    // 0x1814d5910: add r11d, edx
    r11 = t127;

    // 0x1814d591a: add ecx, r11d
    rcx = t128;

    // 0x1814d591d: add ecx, eax
    rcx = t129;

    // 0x1814d591f: shl rsi, 0x16
    rsi = t130;

    // 0x1814d5923: or r9, rsi
    r9 = t131;

    // 0x1814d5926: mov r14d, ecx
    r14 = t129;

    // 0x1814d5929: shl rcx, 0x2c
    rcx = t132;

    // 0x1814d5937: and r9, rax
    r9 = t133;

    // 0x1814d593a: or r9, rcx
    r9 = t134;

    // 0x1814d5947: mov rbx, r9
    rbx = v22086;

    // 0x1814d594a: xor rbx, rax
    rbx = t135;

    // 0x1814d594d: imul rbx, rax
    rbx = t136;

    // 0x1814d5951: mov rcx, rbx
    rcx = v22104;

    // 0x1814d5954: shr rcx, 0x3c
    rcx = t137;

    // 0x1814d5958: mov r15, rbx
    r15 = v22104;

    // 0x1814d595b: shr r15, 0x20
    r15 = t138;

    // 0x1814d595f: shr r15, cl
    r15 = t139;

    // 0x1814d596c: mov r11, r9
    r11 = v22086;

    // 0x1814d596f: xor r11, rax
    r11 = t140;

    // 0x1814d5972: imul r11, rax
    r11 = t141;

    // 0x1814d5976: mov rcx, r11
    rcx = v22144;

    // 0x1814d5979: shr rcx, 0x3c
    rcx = t142;

    // 0x1814d597d: mov r10, r11
    r10 = v22144;

    // 0x1814d5980: shr r10, 0x20
    r10 = t143;

    // 0x1814d5984: shr r10, cl
    r10 = t144;

    // 0x1814d5991: mov r8, r9
    r8 = v22086;

    // 0x1814d5994: xor r8, rax
    r8 = t145;

    // 0x1814d5997: imul r8, rax
    r8 = t146;

    // 0x1814d599b: mov rcx, r8
    rcx = v22184;

    // 0x1814d599e: shr rcx, 0x3c
    rcx = t147;

    // 0x1814d59a2: mov rdx, r8
    rdx = v22184;

    // 0x1814d59a5: shr rdx, 0x20
    rdx = t148;

    // 0x1814d59a9: shr rdx, cl
    rdx = t149;

    // 0x1814d59b6: xor r9, r12
    r9 = t150;

    // 0x1814d59b9: imul r9, r12
    r9 = t151;

    // 0x1814d59bd: mov rcx, r9
    rcx = v22222;

    // 0x1814d59c0: shr rcx, 0x3c
    rcx = t152;

    // 0x1814d59c4: mov rax, r9
    rax = v22222;

    // 0x1814d59c7: shr rax, 0x20
    rax = t153;

    // 0x1814d59cb: shr rax, cl
    rax = t154;

    // 0x1814d59ce: shr r14d, 0x13
    r14 = t155;

    // 0x1814d59d2: and r14d, 1
    r14 = t156;

    // 0x1814d59d6: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3434;

    // 0x1814d59da: shr rdi, 0x3f
    rdi = t157;

    // 0x1814d59de: mov rcx, qword ptr [rbp - 0x180]
    rcx = v22017;

    // 0x1814d59e5: mov esi, ecx
    rsi = t127;

    // 0x1814d59e7: shr esi, 0x13
    rsi = t158;

    // 0x1814d59ea: and esi, 1
    rsi = t159;

    // 0x1814d59ed: xor dil, sil
    rdi = t160;

    // 0x1814d59f0: mov ecx, esi
    rcx = t159;

    // 0x1814d59f2: xor cl, r14b
    rcx = t161;

    // 0x1814d59f5: and cl, dil
    rcx = t162;

    // 0x1814d59f8: xor cl, r14b
    rcx = t163;

    // 0x1814d59fb: xor r15, rbx
    r15 = t164;

    // 0x1814d5a08: imul r15, rbx
    r15 = t165;

    // 0x1814d5a0c: xor r10, r11
    r10 = t166;

    // 0x1814d5a19: imul r10, r11
    r10 = t167;

    // 0x1814d5a1d: xor r15, r10
    r15 = t168;

    // 0x1814d5a2a: xor r11, r15
    r11 = t169;

    // 0x1814d5a2d: xor rdx, r8
    rdx = t170;

    // 0x1814d5a3a: imul rdx, r8
    rdx = t171;

    // 0x1814d5a3e: xor rdx, r10
    rdx = t172;

    // 0x1814d5a4b: xor r8, rdx
    r8 = t173;

    // 0x1814d5a4e: or r8, r11
    r8 = t174;

    // 0x1814d5a51: xor rax, r9
    rax = t175;

    // 0x1814d5a54: imul rax, r12
    rax = t176;

    // 0x1814d5a58: xor rax, r10
    rax = t177;

    // 0x1814d5a65: xor rdx, rax
    rdx = t178;

    // 0x1814d5a68: or rdx, r8
    rdx = t179;

    // 0x1814d5a6b: not cl
    rcx = t180;

    // 0x1814d5a6d: setne al
    rax = t181;

    // 0x1814d5a70: and al, cl
    rax = t182;

    // 0x1814d5a72: xor sil, al
    rsi = t183;

    // 0x1814d5a75: and sil, dil
    rsi = t184;

    // 0x1814d5a78: xor sil, al
    rsi = t185;

    // 0x1814d5a7b: mov rax, qword ptr [rbp - 0x158]
    rax = v20698;

    // 0x1814d5a82: add rax, qword ptr [rbp - 0x360]
    rax = t186;

    // 0x1814d5a89: add rax, qword ptr [rbp - 0x1b8]
    rax = t187;

    // 0x1814d5a90: add rax, qword ptr [rbp - 0x120]
    rax = v22480;

    // 0x1814d5a97: add rax, qword ptr [rbp - 0x1e8]
    rax = v22488;

    // 0x1814d5a9e: mov rcx, qword ptr [rbp - 0x278]
    rcx = v21642;

    // 0x1814d5aa5: sub r13, rcx
    r13 = v21624;

    // 0x1814d5aa8: add rax, rcx
    rax = v22496;

    // 0x1814d5aab: mov rdx, rax
    rdx = v22514;

    // 0x1814d5aae: movzx ecx, sil
    rcx = t188;

    // 0x1814d5ab8: mov rax, qword ptr [rbp - 0x90]
    rax = v20483;

    // 0x1814d5ac1: or eax, dword ptr [rbp - 0x240]
    rax = t189;

    // 0x1814d5ad7: add r13, rcx
    r13 = t190;

    // 0x1814d5ade: mov r11, rax
    r11 = v22552;

    // 0x1814d5ae1: add rdx, r13
    rdx = v22522;

    // 0x1814d5aeb: mov rsi, qword ptr [rbp - 0x288]
    rsi = v20883;

    // 0x1814d5b03: mov r10, qword ptr [rbp - 0x28]
    r10 = v2796;

    // 0x1814d5b17: mov rdx, qword ptr [rbp - 0x230]
    rdx = v11109;

    // 0x1814d5b30: setne r8b
    r8 = t191;

    // 0x1814d5b34: or r8b, dl
    r8 = t191;

    // 0x1814d5b37: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4159;

    // 0x1814d5b45: mov r12, qword ptr [rbp - 0x128]
    r12 = v4235;

    // 0x1814d5b4c: mov r15, qword ptr [rbp - 0x2b8]
    r15 = v3447;

    // 0x1814d5b53: sub r12, r15
    r12 = t192;

    // 0x1814d5b56: mov rdx, qword ptr [rbp - 0x38]
    rdx = v20435;

    // 0x1814d5b5a: imul rdx, r12
    rdx = v22675;

    // 0x1814d5b62: mov r13, qword ptr [rbp - 0x1c8]
    r13 = v3460;

    // 0x1814d5b69: sub r13, r15
    r13 = t193;

    // 0x1814d5b6c: sub r13, rdx
    r13 = t194;

    // 0x1814d5b6f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v20457;

    // 0x1814d5b73: imul r13, rdx
    r13 = v22710;

    // 0x1814d5b8b: mov edx, dword ptr [rbp - 0xa0]
    rdx = t195;

    // 0x1814d5b91: and dl, byte ptr [rbp - 0x2e0]
    rdx = t196;

    // 0x1814d5ba7: mov r8, qword ptr [rbp - 0x2d0]
    r8 = v3369;

    // 0x1814d5bae: imul rsi, r8
    rsi = t197;

    // 0x1814d5bb2: lea r9, [rcx + r8]
    r9 = v22784;

    // 0x1814d5bb6: add rsi, rcx
    rsi = v22786;

    // 0x1814d5bb9: mov r8, rdi
    r8 = v22745;

    // 0x1814d5bbc: mov rbx, qword ptr [rbp - 0x1d0]
    rbx = v21306;

    // 0x1814d5bc3: or r8, rbx
    r8 = v22802;

    // 0x1814d5bca: sub rsi, r9
    rsi = v22792;

    // 0x1814d5bcd: add r9, rax
    r9 = v22607;

    // 0x1814d5bdd: mov rcx, r11
    rcx = v22573;

    // 0x1814d5be7: mov r14, qword ptr [rbp - 0x138]
    r14 = v21598;

    // 0x1814d5bee: or r11, r14
    r11 = v22854;

    // 0x1814d5bf1: imul rsi, r11
    rsi = 0x0;

    // 0x1814d5bf5: add rax, rsi
    rax = v22863;

    // 0x1814d5c0c: mov rax, qword ptr [rbp - 0x2d8]
    rax = v3408;

    // 0x1814d5c13: sub rax, r9
    rax = t198;

    // 0x1814d5c20: add r10, rax
    r10 = t199;

    // 0x1814d5c23: or r14, rbx
    r14 = v22802;

    // 0x1814d5c26: or rcx, r14
    rcx = v22915;

    // 0x1814d5c29: or rdi, rcx
    rdi = v22922;

    // 0x1814d5c3d: add rax, rdi
    rax = v22942;

    // 0x1814d5c51: mov rdi, qword ptr [rbp - 0x2e8]
    rdi = v3421;

    // 0x1814d5c58: imul rax, rdi
    rax = t200;

    // 0x1814d5c5c: mov r9, qword ptr [rbp - 0x78]
    r9 = v3434;

    // 0x1814d5c60: sub rdi, r9
    rdi = t201;

    // 0x1814d5c67: sub rax, r9
    rax = t202;

    // 0x1814d5c6a: sub rax, rdi
    rax = v22991;

    // 0x1814d5c71: add rax, rdi
    rax = v22987;

    // 0x1814d5c74: add rax, r9
    rax = v22977;

    // 0x1814d5c88: imul rdi, r15
    rdi = t203;

    // 0x1814d5c8c: mov r9, qword ptr [rbp - 0x38]
    r9 = v22685;

    // 0x1814d5c90: lea r8, [r9 + r15]
    r8 = t204;

    // 0x1814d5c94: add r9, r13
    r9 = t205;

    // 0x1814d5c97: sub r12, r9
    r12 = t206;

    // 0x1814d5c9a: mov r15, qword ptr [rbp - 0x150]
    r15 = v21388;

    // 0x1814d5ca1: imul r12, r15
    r12 = 0x0;

    // 0x1814d5ca5: add r9, r12
    r9 = v23048;

    // 0x1814d5ca8: sub rdi, r9
    rdi = t207;

    // 0x1814d5cab: neg r9
    r9 = t208;

    // 0x1814d5cae: imul r9, rbx
    r9 = 0x0;

    // 0x1814d5cb2: mov rax, rbx
    rax = v22802;

    // 0x1814d5cb5: sub rdi, r9
    rdi = v23078;

    // 0x1814d5cb8: imul rdi, r11
    rdi = 0x0;

    // 0x1814d5cbc: add r13, r8
    r13 = t209;

    // 0x1814d5cbf: add r13, r12
    r13 = v23112;

    // 0x1814d5cc2: add r13, r9
    r13 = v23120;

    // 0x1814d5cc5: add r13, rdi
    r13 = v23128;

    // 0x1803dceb8: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xce;
    *(uint64_t*)0x7fff001fee38 = 0x1803dcebd;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t210;
    *(uint8_t*)0x7fff001fee4e = t211;
    *(uint8_t*)0x7fff001fee4d = t212;
    *(uint8_t*)0x7fff001fee4c = t213;
    *(uint8_t*)0x7fff001fee4b = t214;
    *(uint8_t*)0x7fff001fee4a = t215;
    *(uint8_t*)0x7fff001fee49 = t216;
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
    *(uint8_t*)0x7fff001fee7f = t217;
    *(uint8_t*)0x7fff001fee7e = t218;
    *(uint8_t*)0x7fff001fee7d = t219;
    *(uint8_t*)0x7fff001fee7c = t220;
    *(uint8_t*)0x7fff001fee7b = t221;
    *(uint8_t*)0x7fff001fee7a = t222;
    *(uint8_t*)0x7fff001fee79 = t223;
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
    *(uint8_t*)0x7fff001fee27 = t224;
    *(uint8_t*)0x7fff001fee26 = t225;
    *(uint8_t*)0x7fff001fee25 = t226;
    *(uint8_t*)0x7fff001fee24 = t227;
    *(uint8_t*)0x7fff001fee23 = t228;
    *(uint8_t*)0x7fff001fee22 = t229;
    *(uint8_t*)0x7fff001fee21 = t230;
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
    *(uint8_t*)0x7fff001feebf = t231;
    *(uint8_t*)0x7fff001feebe = t232;
    *(uint8_t*)0x7fff001feebd = t233;
    *(uint8_t*)0x7fff001feebc = t234;
    *(uint8_t*)0x7fff001feebb = t235;
    *(uint8_t*)0x7fff001feeba = t236;
    *(uint8_t*)0x7fff001feeb9 = t237;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t238;
    *(uint8_t*)0x7fff001feec6 = t239;
    *(uint8_t*)0x7fff001feec5 = t240;
    *(uint8_t*)0x7fff001feec4 = t241;
    *(uint8_t*)0x7fff001feec3 = t242;
    *(uint8_t*)0x7fff001feec2 = t243;
    *(uint8_t*)0x7fff001feec1 = t244;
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
    *(uint8_t*)0x7fff001feee7 = t245;
    *(uint8_t*)0x7fff001feee6 = t246;
    *(uint8_t*)0x7fff001feee5 = t247;
    *(uint8_t*)0x7fff001feee4 = t248;
    *(uint8_t*)0x7fff001feee3 = t249;
    *(uint8_t*)0x7fff001feee2 = t250;
    *(uint8_t*)0x7fff001feee1 = t251;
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
    *(uint8_t*)0x7fff001feeff = t252;
    *(uint8_t*)0x7fff001feefe = t253;
    *(uint8_t*)0x7fff001feefd = t254;
    *(uint8_t*)0x7fff001feefc = t255;
    *(uint8_t*)0x7fff001feefb = t256;
    *(uint8_t*)0x7fff001feefa = t257;
    *(uint8_t*)0x7fff001feef9 = t258;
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
    *(uint8_t*)0x7fff001fef0f = t259;
    *(uint8_t*)0x7fff001fef0e = t260;
    *(uint8_t*)0x7fff001fef0d = t261;
    *(uint8_t*)0x7fff001fef0c = t262;
    *(uint8_t*)0x7fff001fef0b = t263;
    *(uint8_t*)0x7fff001fef0a = t264;
    *(uint8_t*)0x7fff001fef09 = t265;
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
    *(uint8_t*)0x7fff001fef37 = t266;
    *(uint8_t*)0x7fff001fef36 = t267;
    *(uint8_t*)0x7fff001fef35 = t268;
    *(uint8_t*)0x7fff001fef34 = t269;
    *(uint8_t*)0x7fff001fef33 = t270;
    *(uint8_t*)0x7fff001fef32 = t271;
    *(uint8_t*)0x7fff001fef31 = t272;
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
    *(uint8_t*)0x7fff001fef67 = t273;
    *(uint8_t*)0x7fff001fef66 = t274;
    *(uint8_t*)0x7fff001fef65 = t275;
    *(uint8_t*)0x7fff001fef64 = t276;
    *(uint8_t*)0x7fff001fef63 = t277;
    *(uint8_t*)0x7fff001fef62 = t278;
    *(uint8_t*)0x7fff001fef61 = t279;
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
    *(uint8_t*)0x7fff001fef7f = t280;
    *(uint8_t*)0x7fff001fef7e = t281;
    *(uint8_t*)0x7fff001fef7d = t282;
    *(uint8_t*)0x7fff001fef7c = t283;
    *(uint8_t*)0x7fff001fef7b = t284;
    *(uint8_t*)0x7fff001fef7a = t285;
    *(uint8_t*)0x7fff001fef79 = t286;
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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t287;
    *(uint8_t*)0x7fff001fefbe = t288;
    *(uint8_t*)0x7fff001fefbd = t289;
    *(uint8_t*)0x7fff001fefbc = t290;
    *(uint8_t*)0x7fff001fefbb = t291;
    *(uint8_t*)0x7fff001fefba = t292;
    *(uint8_t*)0x7fff001fefb9 = t293;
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

    // 0x1803dcec7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181329fbd: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x7b;
    *(uint8_t*)0x7fff001fee46 = 0x10;
    *(uint8_t*)0x7fff001fee45 = 0xd6;
    *(uint8_t*)0x7fff001fee44 = 0x4a;
    *(uint8_t*)0x7fff001fee43 = 0x15;
    *(uint8_t*)0x7fff001fee42 = 0xe;
    *(uint8_t*)0x7fff001fee41 = 0xc1;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181329fce: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xac;
    *(uint8_t*)0x7fff001fefde = 0x9b;
    *(uint8_t*)0x7fff001fefdd = 0xc2;
    *(uint8_t*)0x7fff001fefdc = 0x6f;
    *(uint8_t*)0x7fff001fefdb = 0xfb;
    *(uint8_t*)0x7fff001fefda = 0xbc;
    *(uint8_t*)0x7fff001fefd9 = 0x13;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1814d2186: push rbp
    *(uint8_t*)0x7fff001fee37 = t287;
    *(uint8_t*)0x7fff001fee36 = t288;
    *(uint8_t*)0x7fff001fee35 = t289;
    *(uint8_t*)0x7fff001fee34 = t290;
    *(uint8_t*)0x7fff001fee33 = t291;
    *(uint8_t*)0x7fff001fee32 = t292;
    *(uint8_t*)0x7fff001fee31 = t293;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1814d21c2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd8adc2cb58b6f970;

    // 0x1814d21c8: mov qword ptr [rbp - 0x238], rdx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v2824;

    // 0x1814d21dc: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x47472e104569bd9e;

    // 0x1814d21e3: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v2854;

    // 0x1814d21f4: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x47472e104569bd9d;

    // 0x1814d21fa: mov byte ptr [rbp - 0x2c8], cl
    *(uint8_t*)0x7fff001feb68 = 0x0;

    // 0x1814d2205: mov qword ptr [rbp - 0x1d8], rsi
    *(uint64_t*)0x7fff001fec58 = v2890;

    // 0x1814d2216: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v2905;

    // 0x1814d229c: cmp r9, rcx
    *(bytes<0>*)<sym> = t294;

    // 0x1814d22b4: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = t295;
    *(uint8_t*)0x7fff001fecde = t296;
    *(uint8_t*)0x7fff001fecdd = t297;
    *(uint8_t*)0x7fff001fecdc = t298;
    *(uint8_t*)0x7fff001fecdb = t299;
    *(uint8_t*)0x7fff001fecda = t300;
    *(uint8_t*)0x7fff001fecd9 = t301;
    *(uint64_t*)0x7fff001fecd8 = v2792;

    // 0x1814d22dd: mov qword ptr [rbp - 0x1b8], r10
    *(uint8_t*)0x7fff001fec7f = t302;
    *(uint8_t*)0x7fff001fec7e = t303;
    *(uint8_t*)0x7fff001fec7d = t304;
    *(uint8_t*)0x7fff001fec7c = t305;
    *(uint8_t*)0x7fff001fec7b = t306;
    *(uint8_t*)0x7fff001fec7a = t307;
    *(uint8_t*)0x7fff001fec79 = t308;
    *(uint64_t*)0x7fff001fec78 = v3049;

    // 0x1814d22f3: cmp rdi, rcx
    *(bytes<0>*)<sym> = t309;

    // 0x1814d22f9: mov ebx, edx
    *(bytes<0>*)<sym> = t310;

    // 0x1814d22fb: mov dword ptr [rbp - 0x300], edx
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint8_t*)0x7fff001feb30 = t311;
    *(uint32_t*)0x7fff001feb30 = t310;

    // 0x1814d233f: cmp rdi, rdx
    *(bytes<0>*)<sym> = t312;

    // 0x1814d234b: mov dword ptr [rbp - 0xa0], esi
    *(uint8_t*)0x7fff001fed90 = t313;
    *(uint32_t*)0x7fff001fed90 = t314;

    // 0x1814d2351: movzx edx, cl
    *(bytes<0>*)<sym> = t315;
    *(bytes<0>*)<sym> = t316;

    // 0x1814d2354: and edx, esi
    *(bytes<0>*)<sym> = t317;

    // 0x1814d2356: mov qword ptr [rbp - 0x310], rdx
    *(uint8_t*)0x7fff001feb27 = t318;
    *(uint8_t*)0x7fff001feb26 = t319;
    *(uint8_t*)0x7fff001feb25 = t320;
    *(uint8_t*)0x7fff001feb24 = t321;
    *(uint8_t*)0x7fff001feb23 = t322;
    *(uint8_t*)0x7fff001feb22 = t323;
    *(uint8_t*)0x7fff001feb21 = t324;
    *(uint64_t*)0x7fff001feb20 = v3289;

    // 0x1814d236b: mov qword ptr [rbp - 0x3b8], r12
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x7f;
    *(uint8_t*)0x7fff001fea7c = 0xff;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x1f;
    *(uint8_t*)0x7fff001fea79 = 0xee;
    *(uint64_t*)0x7fff001fea78 = v2673;

    // 0x1814d2377: mov qword ptr [rbp - 0x3c0], rcx
    *(uint8_t*)0x7fff001fea77 = t325;
    *(uint8_t*)0x7fff001fea76 = t326;
    *(uint8_t*)0x7fff001fea75 = t327;
    *(uint8_t*)0x7fff001fea74 = t328;
    *(uint8_t*)0x7fff001fea73 = t329;
    *(uint8_t*)0x7fff001fea72 = t330;
    *(uint8_t*)0x7fff001fea71 = t331;
    *(uint64_t*)0x7fff001fea70 = v3324;

    // 0x1814d2382: mov qword ptr [rbp - 0x360], rcx
    *(uint8_t*)0x7fff001fead7 = 0x7b;
    *(uint8_t*)0x7fff001fead6 = 0x10;
    *(uint8_t*)0x7fff001fead5 = 0xd6;
    *(uint8_t*)0x7fff001fead4 = 0x4a;
    *(uint8_t*)0x7fff001fead3 = 0x15;
    *(uint8_t*)0x7fff001fead2 = 0xe;
    *(uint8_t*)0x7fff001fead1 = 0xc1;
    *(uint64_t*)0x7fff001fead0 = v3343;

    // 0x1814d238e: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = t332;
    *(uint8_t*)0x7fff001febf6 = t333;
    *(uint8_t*)0x7fff001febf5 = t334;
    *(uint8_t*)0x7fff001febf4 = t335;
    *(uint8_t*)0x7fff001febf3 = t336;
    *(uint8_t*)0x7fff001febf2 = t337;
    *(uint8_t*)0x7fff001febf1 = t338;
    *(uint64_t*)0x7fff001febf0 = v3356;

    // 0x1814d239a: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = t339;
    *(uint8_t*)0x7fff001feb66 = t340;
    *(uint8_t*)0x7fff001feb65 = t341;
    *(uint8_t*)0x7fff001feb64 = t342;
    *(uint8_t*)0x7fff001feb63 = t343;
    *(uint8_t*)0x7fff001feb62 = t344;
    *(uint8_t*)0x7fff001feb61 = t345;
    *(uint64_t*)0x7fff001feb60 = v3369;

    // 0x1814d23a6: mov qword ptr [rbp - 0x358], rcx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v3382;

    // 0x1814d23b2: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3395;

    // 0x1814d23be: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = t346;
    *(uint8_t*)0x7fff001feb5e = t347;
    *(uint8_t*)0x7fff001feb5d = t348;
    *(uint8_t*)0x7fff001feb5c = t349;
    *(uint8_t*)0x7fff001feb5b = t350;
    *(uint8_t*)0x7fff001feb5a = t351;
    *(uint8_t*)0x7fff001feb59 = t352;
    *(uint64_t*)0x7fff001feb58 = v3408;

    // 0x1814d23cd: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = t353;
    *(uint8_t*)0x7fff001feb4e = t354;
    *(uint8_t*)0x7fff001feb4d = t355;
    *(uint8_t*)0x7fff001feb4c = t356;
    *(uint8_t*)0x7fff001feb4b = t357;
    *(uint8_t*)0x7fff001feb4a = t358;
    *(uint8_t*)0x7fff001feb49 = t359;
    *(uint64_t*)0x7fff001feb48 = v3421;

    // 0x1814d23dc: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t360;
    *(uint8_t*)0x7fff001fedbe = t361;
    *(uint8_t*)0x7fff001fedbd = t362;
    *(uint8_t*)0x7fff001fedbc = t363;
    *(uint8_t*)0x7fff001fedbb = t364;
    *(uint8_t*)0x7fff001fedba = t365;
    *(uint8_t*)0x7fff001fedb9 = t366;
    *(uint64_t*)0x7fff001fedb8 = v3434;

    // 0x1814d23e8: mov qword ptr [rbp - 0x2b8], rcx
    *(uint8_t*)0x7fff001feb7f = t367;
    *(uint8_t*)0x7fff001feb7e = t368;
    *(uint8_t*)0x7fff001feb7d = t369;
    *(uint8_t*)0x7fff001feb7c = t370;
    *(uint8_t*)0x7fff001feb7b = t371;
    *(uint8_t*)0x7fff001feb7a = t372;
    *(uint8_t*)0x7fff001feb79 = t373;
    *(uint64_t*)0x7fff001feb78 = v3447;

    // 0x1814d23f7: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t374;
    *(uint8_t*)0x7fff001fec6e = t375;
    *(uint8_t*)0x7fff001fec6d = t376;
    *(uint8_t*)0x7fff001fec6c = t377;
    *(uint8_t*)0x7fff001fec6b = t378;
    *(uint8_t*)0x7fff001fec6a = t379;
    *(uint8_t*)0x7fff001fec69 = t380;
    *(uint64_t*)0x7fff001fec68 = v3460;

    // 0x1814d2406: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t381;
    *(uint8_t*)0x7fff001fecb6 = t382;
    *(uint8_t*)0x7fff001fecb5 = t383;
    *(uint8_t*)0x7fff001fecb4 = t384;
    *(uint8_t*)0x7fff001fecb3 = t385;
    *(uint8_t*)0x7fff001fecb2 = t386;
    *(uint8_t*)0x7fff001fecb1 = t387;
    *(uint64_t*)0x7fff001fecb0 = v3473;

    // 0x1814d2415: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3486;

    // 0x1814d2424: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3499;

    // 0x1814d2430: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3512;

    // 0x1814d243c: mov qword ptr [rbp - 0x318], rcx
    *(uint8_t*)0x7fff001feb1f = t388;
    *(uint8_t*)0x7fff001feb1e = t389;
    *(uint8_t*)0x7fff001feb1d = t390;
    *(uint8_t*)0x7fff001feb1c = t391;
    *(uint8_t*)0x7fff001feb1b = t392;
    *(uint8_t*)0x7fff001feb1a = t393;
    *(uint8_t*)0x7fff001feb19 = t394;
    *(uint64_t*)0x7fff001feb18 = v3525;

    // 0x1814d244b: mov qword ptr [rbp - 0x2f8], rcx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v3538;

    // 0x1814d245a: mov qword ptr [rbp - 0x2f0], rcx
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v3551;

    // 0x1814d25b4: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d25c7: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x8;

    // 0x1814d25da: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d25ee: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d262b: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4159;

    // 0x1814d2643: mov qword ptr [rbp - 0x1d0], r12
    *(uint64_t*)0x7fff001fec60 = v3856;

    // 0x1814d2669: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4235;

    // 0x1814d267d: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0xac;
    *(uint8_t*)0x7fff001fee0e = 0x9b;
    *(uint8_t*)0x7fff001fee0d = 0xc2;
    *(uint8_t*)0x7fff001fee0c = 0x6f;
    *(uint8_t*)0x7fff001fee0b = 0xfb;
    *(uint8_t*)0x7fff001fee0a = 0xbc;
    *(uint8_t*)0x7fff001fee09 = 0x13;
    *(uint64_t*)0x7fff001fee08 = v2796;

    // 0x1814d26fd: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4366;

    // 0x1814d2711: mov qword ptr [rbp - 0x2b0], r11
    *(uint64_t*)0x7fff001feb80 = v4383;

    // 0x1814d2725: mov qword ptr [rbp - 0x150], rsi
    *(uint64_t*)0x7fff001fece0 = v4403;

    // 0x1814d2739: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v4446;

    // 0x1814d274e: mov dword ptr [rbp - 0x19c], esi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint32_t*)0x7fff001fec94 = 0x0;

    // 0x1814d276a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4497;

    // 0x1814d2771: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v4514;

    // 0x1814d2794: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d27a1: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d27be: mov qword ptr [rbp - 0x270], r13
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v4634;

    // 0x1814d27d2: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v4668;

    // 0x1814d27ea: cmp bl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d27f3: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d2801: cmp r14b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d280d: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d281e: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v4796;

    // 0x1814d283f: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1814d286c: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4903;

    // 0x1814d28ad: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d28c1: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d28cb: test dl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d28e1: cmp bl, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x1814d28eb: mov qword ptr [rbp - 0x108], r11
    *(uint64_t*)0x7fff001fed28 = v4832;

    // 0x1814d28f5: cmp bl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d2907: test bl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d2917: cmp bl, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d2920: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d292d: test dil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d293c: mov qword ptr [rbp - 0x2c0], rsi
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v5227;

    // 0x1814d2949: mov dword ptr [rbp - 0x1ac], eax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint32_t*)0x7fff001fec84 = 0x0;

    // 0x1814d295d: mov dword ptr [rbp - 0x1a8], ecx
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x1814d2a8d: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4322;

    // 0x1814d2aa0: mov dword ptr [rbp - 0xb8], r10d
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1814d2ab7: mov dword ptr [rbp - 0x7c], r8d
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x1814d2adc: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1814d2ae6: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v5807;

    // 0x1814d2b28: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5923;

    // 0x1814d2b3c: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v5954;

    // 0x1814d2b61: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d2b6d: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d2b8d: mov qword ptr [rbp - 0x268], r15
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v6076;

    // 0x1814d2bad: mov qword ptr [rbp - 0x210], rax
    *(uint64_t*)0x7fff001fec20 = v6123;

    // 0x1814d2bc3: cmp r10b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d2bcd: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d2bde: cmp dl, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d2bea: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d2c03: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v6271;

    // 0x1814d2c30: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v6338;

    // 0x1814d2c51: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d2c64: cmp sil, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d2c6e: test dil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d2c87: cmp sil, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d2c8d: mov byte ptr [rbp - 0x83], sil
    *(uint8_t*)0x7fff001fedad = 0x0;

    // 0x1814d2ca3: mov byte ptr [rbp - 0x84], dil
    *(uint8_t*)0x7fff001fedac = 0x0;

    // 0x1814d2caa: cmp dil, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d2cb6: test al, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d2ccd: cmp r10b, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x1814d2cd7: test dl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d2cdd: mov dword ptr [rbp - 0x340], esi
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint8_t*)0x7fff001feaf0 = 0x0;
    *(uint32_t*)0x7fff001feaf0 = 0x0;

    // 0x1814d2cf0: cmp dl, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d2cf6: mov dword ptr [rbp - 0x344], ecx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint32_t*)0x7fff001feaec = 0x0;

    // 0x1814d2d0d: mov dword ptr [rbp - 0x348], ecx
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint8_t*)0x7fff001feae8 = 0x0;
    *(uint32_t*)0x7fff001feae8 = 0x0;

    // 0x1814d2daa: mov qword ptr [rbp - 0xe8], r11
    *(uint64_t*)0x7fff001fed48 = v6895;

    // 0x1814d2e5b: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6913;

    // 0x1814d2e8b: mov byte ptr [rbp - 0x49], bl
    *(uint8_t*)0x7fff001fede7 = 0x0;

    // 0x1814d2fb3: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7533;

    // 0x1814d2fd8: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7580;

    // 0x1814d306f: cmp sil, 1
    *(bytes<0>*)<sym> = 0x3e;

    // 0x1814d3081: cmp r10b, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d3088: test al, 0x3f
    *(bytes<0>*)<sym> = 0x3f;

    // 0x1814d309d: mov dword ptr [rbp - 0xf0], eax
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed40 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1814d30ac: mov byte ptr [rbp - 0x85], sil
    *(uint8_t*)0x7fff001fedab = 0x89;

    // 0x1814d3146: mov qword ptr [rbp - 0x200], rdx
    *(uint64_t*)0x7fff001fec30 = v8150;

    // 0x1814d3171: mov qword ptr [rbp - 0x160], rsi
    *(uint64_t*)0x7fff001fecd0 = v8203;

    // 0x1814d317f: mov qword ptr [rbp - 0x218], rdi
    *(uint64_t*)0x7fff001fec18 = v8223;

    // 0x1814d318c: mov qword ptr [rbp - 0x190], rbx
    *(uint64_t*)0x7fff001feca0 = v8243;

    // 0x1814d3193: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d31a1: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d31c0: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8333;

    // 0x1814d31df: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v8375;

    // 0x1814d31fb: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v8420;

    // 0x1814d321f: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v8474;

    // 0x1814d3232: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d3239: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v8521;

    // 0x1814d324e: cmp dl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d3258: test r14b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d3272: cmp r12b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d327c: mov qword ptr [rbp - 0x248], rdx
    *(uint64_t*)0x7fff001febe8 = v8590;

    // 0x1814d328b: cmp al, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d3291: mov dword ptr [rbp - 0x338], edi
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint8_t*)0x7fff001feaf8 = 0x0;
    *(uint32_t*)0x7fff001feaf8 = 0x0;

    // 0x1814d32a0: test al, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d32b5: cmp r12b, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x1814d32c6: cmp dl, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d32cc: test cl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d32da: mov qword ptr [rbp - 0x3b0], rax
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v8790;

    // 0x1814d32f2: mov dword ptr [rbp - 0x33c], eax
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint32_t*)0x7fff001feaf4 = 0x0;

    // 0x1814d342a: mov qword ptr [rbp - 0x308], r9
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v9056;

    // 0x1814d344f: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1814d3467: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v9307;

    // 0x1814d3488: mov dword ptr [rbp - 0x114], edx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x1814d349b: mov qword ptr [rbp - 0x1c0], rdi
    *(uint64_t*)0x7fff001fec70 = v9368;

    // 0x1814d34ad: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v9393;

    // 0x1814d34d0: mov qword ptr [rbp - 0x188], rdi
    *(uint64_t*)0x7fff001feca8 = v9449;

    // 0x1814d34e8: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d34f4: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d3514: mov qword ptr [rbp - 0x350], r14
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v9551;

    // 0x1814d3535: mov qword ptr [rbp - 0x2a0], rdx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v9598;

    // 0x1814d354c: cmp bl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d3555: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d3563: cmp al, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d356f: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d358a: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v9744;

    // 0x1814d35e6: mov qword ptr [rbp - 0x298], rdi
    *(uint64_t*)0x7fff001feb98 = v9875;

    // 0x1814d35fd: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d360f: cmp r12b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d3619: test cl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d3641: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d3651: cmp dil, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x1814d365f: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d366b: test r13b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d367c: cmp sil, r8b
    *(bytes<0>*)<sym> = 0x3c;

    // 0x1814d3699: mov dword ptr [rbp - 0x334], esi
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint32_t*)0x7fff001feafc = 0x0;

    // 0x1814d36a4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10178;

    // 0x1814d36ba: mov qword ptr [rbp - 0x3a8], rax
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v10233;

    // 0x1814d36c5: mov dword ptr [rbp - 0x330], edx
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint8_t*)0x7fff001feb00 = 0x0;
    *(uint32_t*)0x7fff001feb00 = 0x0;

    // 0x1814d3806: mov byte ptr [rbp - 4], cl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1814d3823: cmp byte ptr [rbp - 0x228], bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d3839: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d3847: cmp byte ptr [rbp - 0x90], bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d3861: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d3871: mov qword ptr [rbp - 0x228], rdx
    *(uint64_t*)0x7fff001fec08 = v10782;

    // 0x1814d3884: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x56;
    *(uint8_t*)0x7fff001fec1a = 0xd4;
    *(uint8_t*)0x7fff001fec19 = 0x44;
    *(uint64_t*)0x7fff001fec18 = v10811;

    // 0x1814d38b8: mov qword ptr [rbp - 0x258], rsi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v10848;

    // 0x1814d3976: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v11109;

    // 0x1814d3a08: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11256;

    // 0x1814d3a5c: mov qword ptr [rbp - 0x228], r15
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v11372;

    // 0x1814d3abc: cmp al, 1
    *(bytes<0>*)<sym> = 0x3e;

    // 0x1814d3ac5: test r11b, 0x3f
    *(bytes<0>*)<sym> = 0x3f;

    // 0x1814d3ad4: cmp r12b, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d3aec: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v11602;

    // 0x1814d3afb: mov byte ptr [rbp - 0x82], bl
    *(uint8_t*)0x7fff001fedae = 0x89;

    // 0x1814d3c4f: mov qword ptr [rbp - 0x1f0], rdx
    *(uint64_t*)0x7fff001fec40 = v12133;

    // 0x1814d3c66: mov dword ptr [rbp - 0x130], r11d
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x1814d3ca2: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d3cb0: cmp r10b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d3cd2: mov qword ptr [rbp - 0x250], rdi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v12324;

    // 0x1814d3cf3: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d3cfd: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d3d0b: cmp r11b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d3d16: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d3d24: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v12461;

    // 0x1814d3d40: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1814d3d50: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v12535;

    // 0x1814d3d87: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d3d98: cmp r10b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d3da2: test dil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d3db3: mov qword ptr [rbp - 0x190], r15
    *(uint64_t*)0x7fff001feca0 = v12371;

    // 0x1814d3dc1: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d3dcf: cmp dil, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d3dd6: mov dword ptr [rbp - 0x328], r9d
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint8_t*)0x7fff001feb08 = 0x0;
    *(uint32_t*)0x7fff001feb08 = 0x0;

    // 0x1814d3de7: test al, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d3dfe: cmp r10b, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x1814d3e10: cmp cl, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d3e1a: test al, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d3e1f: mov qword ptr [rbp - 0x3a0], rax
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v12863;

    // 0x1814d3e39: mov dword ptr [rbp - 0x32c], eax
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint32_t*)0x7fff001feb04 = 0x0;

    // 0x1814d3f91: mov dword ptr [rbp - 0xd0], r8d
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1814d3fc9: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v13394;

    // 0x1814d402f: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d403b: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d405a: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v13613;

    // 0x1814d407e: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d4088: test r15b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d4096: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d40a3: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d40c1: mov qword ptr [rbp - 0x168], r15
    *(uint64_t*)0x7fff001fecc8 = v13781;

    // 0x1814d4108: cmp al, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d4118: cmp r10b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d4122: test bl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d4138: cmp r8b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d413e: mov byte ptr [rbp - 0x81], r8b
    *(uint8_t*)0x7fff001fedaf = 0x0;

    // 0x1814d4160: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1814d416e: cmp r9b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d4171: mov byte ptr [rbp - 0x80], r9b
    *(uint8_t*)0x7fff001fedb0 = 0x0;

    // 0x1814d417d: test cl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d418a: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0x3c;

    // 0x1814d4191: mov dword ptr [rbp - 0x320], eax
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint8_t*)0x7fff001feb10 = 0x0;
    *(uint32_t*)0x7fff001feb10 = 0x0;

    // 0x1814d419b: mov dword ptr [rbp - 0x31c], esi
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint32_t*)0x7fff001feb14 = 0x0;

    // 0x1814d41a4: mov dword ptr [rbp - 0x324], ecx
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint32_t*)0x7fff001feb0c = 0x0;

    // 0x1814d4274: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v14385;

    // 0x1814d4306: mov qword ptr [rbp - 0x210], r11
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v14403;

    // 0x1814d4328: mov byte ptr [rbp - 0x114], dl
    *(uint8_t*)0x7fff001fed1c = 0x0;

    // 0x1814d4464: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v14978;

    // 0x1814d44cd: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v15106;

    // 0x1814d451f: cmp al, 1
    *(bytes<0>*)<sym> = 0x3e;

    // 0x1814d4528: test r12b, 0x3f
    *(bytes<0>*)<sym> = 0x3f;

    // 0x1814d4537: cmp r10b, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d454e: mov dword ptr [rbp - 0xcc], eax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x1814d455c: mov byte ptr [rbp - 0x19], bl
    *(uint8_t*)0x7fff001fee17 = 0x89;

    // 0x1814d4607: mov qword ptr [rbp - 0x290], r9
    *(uint64_t*)0x7fff001feba0 = v15609;

    // 0x1814d463c: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d464a: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v15706;

    // 0x1814d465c: cmp bl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d4667: test bl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d467e: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d4688: mov qword ptr [rbp - 0xf8], r15
    *(uint64_t*)0x7fff001fed38 = v15775;

    // 0x1814d4698: cmp al, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x1814d46a8: cmp dil, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d46b0: test sil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d46bc: cmp dl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d46c3: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v15899;

    // 0x1814d46d3: test al, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d46e4: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v15955;

    // 0x1814d46f9: mov dword ptr [rbp - 0x1a4], eax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint32_t*)0x7fff001fec8c = 0x0;

    // 0x1814d4839: mov qword ptr [rbp - 0x200], r8
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v16219;

    // 0x1814d488a: mov qword ptr [rbp - 0x390], rdi
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v16480;

    // 0x1814d48ba: cmp byte ptr [rbp - 0x70], r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d48c6: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d48e4: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v16592;

    // 0x1814d4903: mov dword ptr [rbp - 0x70], edi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1814d4906: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d490e: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d491a: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d4927: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d4931: mov qword ptr [rbp - 0x388], rdx
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v16725;

    // 0x1814d493c: mov byte ptr [rbp - 0x7f], r10b
    *(uint8_t*)0x7fff001fedb1 = 0x0;

    // 0x1814d494e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v16767;

    // 0x1814d496f: mov qword ptr [rbp - 0x398], rdx
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v16804;

    // 0x1814d497f: mov byte ptr [rbp - 0x7d], al
    *(uint8_t*)0x7fff001fedb3 = 0x0;

    // 0x1814d49bf: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d49cc: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d49e5: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v17023;

    // 0x1814d49f2: mov byte ptr [rbp - 0x7e], al
    *(uint8_t*)0x7fff001fedb2 = 0x0;

    // 0x1814d4a09: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d4a13: test r15b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d4a24: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d4a31: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d4a4f: mov qword ptr [rbp - 0x160], r8
    *(uint64_t*)0x7fff001fecd0 = v17191;

    // 0x1814d4a61: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v17226;

    // 0x1814d4a8e: cmp al, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d4a9f: cmp r9b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d4aa9: test r13b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d4acb: cmp dil, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d4adb: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x1814d4ae9: cmp r9b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d4af4: test dl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d4b01: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x3c;

    // 0x1814d4b0c: mov dword ptr [rbp - 0x2a0], esi
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint32_t*)0x7fff001feb90 = 0x0;

    // 0x1814d4b20: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v17557;

    // 0x1814d4b30: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v17598;

    // 0x1814d4b3b: mov dword ptr [rbp - 0x1a0], eax
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x1814d4d8c: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v18338;

    // 0x1814d4dc8: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v18413;

    // 0x1814d4e46: cmp al, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x1814d4e51: cmp r12b, bl
    *(bytes<0>*)<sym> = 0x3c;

    // 0x1814d4e70: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v18681;

    // 0x1814d4f0e: cmp word ptr [rbp - 0x19c], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d4f1b: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1814d5004: cmp word ptr [rbp - 0x130], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d503f: mov dword ptr [rbp - 0x178], edi
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x1814d50b0: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v19424;

    // 0x1814d5126: cmp word ptr [rbp - 0x198], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d5138: test r14d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d5149: cmp r11w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d5151: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814d5227: mov qword ptr [rbp - 0x150], r10
    *(uint64_t*)0x7fff001fece0 = v19977;

    // 0x1814d524d: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v20026;

    // 0x1814d5257: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v20045;

    // 0x1814d526e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x92c8a46596e9a390;

    // 0x1814d5281: mov byte ptr [rbp - 0x19c], dl
    *(uint8_t*)0x7fff001fec94 = 0x0;

    // 0x1814d52ac: mov qword ptr [rbp - 0x1f8], rax
    *(uint64_t*)0x7fff001fec38 = v20079;

    // 0x1814d52bf: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x26b923fbf1a5aad1;

    // 0x1814d52c5: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v20185;

    // 0x1814d530f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x95936c32982f8b65;

    // 0x1814d5315: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fee00 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1814d5330: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t395;
    *(uint8_t*)0x7fff001fecde = t396;
    *(uint8_t*)0x7fff001fecdd = t397;
    *(uint8_t*)0x7fff001fecdc = t398;
    *(uint8_t*)0x7fff001fecdb = t399;
    *(uint8_t*)0x7fff001fecda = t400;
    *(uint8_t*)0x7fff001fecd9 = t401;
    *(uint64_t*)0x7fff001fecd8 = v20304;

    // 0x1814d539f: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v20435;

    // 0x1814d53b0: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v20457;

    // 0x1814d53c5: mov dword ptr [rcx + r8], eax
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint8_t*)0x7fff001feab0 = 0x0;
    *(uint32_t*)0x7fff001feab0 = 0x0;

    // 0x1814d53d8: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v20483;

    // 0x1814d53f2: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v20521;

    // 0x1814d542c: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v20575;

    // 0x1814d5464: mov qword ptr [rbp - 0x2b0], r9
    *(uint8_t*)0x7fff001feb87 = t402;
    *(uint8_t*)0x7fff001feb86 = t403;
    *(uint8_t*)0x7fff001feb85 = t404;
    *(uint8_t*)0x7fff001feb84 = t405;
    *(uint8_t*)0x7fff001feb83 = t406;
    *(uint8_t*)0x7fff001feb82 = t407;
    *(uint8_t*)0x7fff001feb81 = t408;
    *(uint64_t*)0x7fff001feb80 = v20629;

    // 0x1814d5487: mov qword ptr [rbp - 0x1f0], r11
    *(uint64_t*)0x7fff001fec40 = v20671;

    // 0x1814d54a6: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t409;
    *(uint8_t*)0x7fff001fecde = t410;
    *(uint8_t*)0x7fff001fecdd = t411;
    *(uint8_t*)0x7fff001fecdc = t412;
    *(uint8_t*)0x7fff001fecdb = t413;
    *(uint8_t*)0x7fff001fecda = t414;
    *(uint8_t*)0x7fff001fecd9 = t415;
    *(uint64_t*)0x7fff001fecd8 = v20698;

    // 0x1814d54bd: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v20723;

    // 0x1814d54c8: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t416;
    *(uint8_t*)0x7fff001fec7e = t417;
    *(uint8_t*)0x7fff001fec7d = t418;
    *(uint8_t*)0x7fff001fec7c = t419;
    *(uint8_t*)0x7fff001fec7b = t420;
    *(uint8_t*)0x7fff001fec7a = t421;
    *(uint8_t*)0x7fff001fec79 = t422;
    *(uint64_t*)0x7fff001fec78 = v20741;

    // 0x1814d54e4: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = 0x90;
    *(uint8_t*)0x7fff001feba6 = 0x54;
    *(uint8_t*)0x7fff001feba5 = 0x3;
    *(uint8_t*)0x7fff001feba4 = 0x89;
    *(uint8_t*)0x7fff001feba3 = 0x93;
    *(uint8_t*)0x7fff001feba2 = 0x79;
    *(uint8_t*)0x7fff001feba1 = 0xef;
    *(uint64_t*)0x7fff001feba0 = v20774;

    // 0x1814d54f0: mov dword ptr [rbp - 0x198], eax
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x1814d5529: mov qword ptr [rbp - 0x120], r8
    *(uint64_t*)0x7fff001fed10 = v20763;

    // 0x1814d553f: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = 0xf4;
    *(uint8_t*)0x7fff001febae = 0x3e;
    *(uint8_t*)0x7fff001febad = 0xe2;
    *(uint8_t*)0x7fff001febac = 0x9f;
    *(uint8_t*)0x7fff001febab = 0xc5;
    *(uint8_t*)0x7fff001febaa = 0x1;
    *(uint8_t*)0x7fff001feba9 = 0xca;
    *(uint64_t*)0x7fff001feba8 = v20883;

    // 0x1814d554b: mov dword ptr [rbp - 0x194], eax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint32_t*)0x7fff001fec9c = 0x0;

    // 0x1814d5583: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v20968;

    // 0x1814d55a3: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = 0x2b;
    *(uint8_t*)0x7fff001febb6 = 0x9d;
    *(uint8_t*)0x7fff001febb5 = 0xc9;
    *(uint8_t*)0x7fff001febb4 = 0xf5;
    *(uint8_t*)0x7fff001febb3 = 0x52;
    *(uint8_t*)0x7fff001febb2 = 0x72;
    *(uint8_t*)0x7fff001febb1 = 0x79;
    *(uint64_t*)0x7fff001febb0 = v21008;

    // 0x1814d55ad: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1814d55c4: mov qword ptr [rbp - 0x1e8], r9
    *(uint64_t*)0x7fff001fec48 = v21046;

    // 0x1814d5602: mov qword ptr [rbp - 0x1d8], rax
    *(uint64_t*)0x7fff001fec58 = v21117;

    // 0x1814d56ad: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v21306;

    // 0x1814d56c9: mov qword ptr [rcx + r12], r13
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v21321;

    // 0x1814d5715: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v21388;

    // 0x1814d5720: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v21406;

    // 0x1814d5757: mov qword ptr [rbp - 0x1d8], r13
    *(uint8_t*)0x7fff001fec5f = 0x4a;
    *(uint8_t*)0x7fff001fec5e = 0x34;
    *(uint8_t*)0x7fff001fec5d = 0xf6;
    *(uint8_t*)0x7fff001fec5c = 0x5d;
    *(uint8_t*)0x7fff001fec5b = 0x3b;
    *(uint8_t*)0x7fff001fec5a = 0x72;
    *(uint8_t*)0x7fff001fec59 = 0xa2;
    *(uint64_t*)0x7fff001fec58 = v21448;

    // 0x1814d57e0: mov qword ptr [rbp - 0x1e8], r12
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v21581;

    // 0x1814d57f1: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v21598;

    // 0x1814d5813: mov qword ptr [rbp - 0x278], rdx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v21642;

    // 0x1814d5833: mov dword ptr [rbp - 0x240], eax
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint32_t*)0x7fff001febf0 = t423;

    // 0x1814d587a: mov ebx, r8d
    *(bytes<0>*)<sym> = t424;

    // 0x1814d5880: and ebx, edi
    *(bytes<0>*)<sym> = t425;

    // 0x1814d5889: add esi, eax
    *(bytes<0>*)<sym> = t426;

    // 0x1814d588b: and eax, edi
    *(bytes<0>*)<sym> = t427;

    // 0x1814d5890: and r14d, edi
    *(bytes<0>*)<sym> = t428;

    // 0x1814d5896: cmp eax, r14d
    *(bytes<0>*)<sym> = t429;

    // 0x1814d5899: mov qword ptr [rbp - 0x1f8], r14
    *(uint8_t*)0x7fff001fec3f = t430;
    *(uint8_t*)0x7fff001fec3e = t431;
    *(uint8_t*)0x7fff001fec3d = t432;
    *(uint8_t*)0x7fff001fec3c = t433;
    *(uint8_t*)0x7fff001fec3b = t434;
    *(uint8_t*)0x7fff001fec3a = t435;
    *(uint8_t*)0x7fff001fec39 = t436;
    *(uint64_t*)0x7fff001fec38 = v21782;

    // 0x1814d58a4: add r8d, r10d
    *(bytes<0>*)<sym> = t437;

    // 0x1814d58a7: add r11d, r8d
    *(bytes<0>*)<sym> = t438;

    // 0x1814d58b0: mov qword ptr [rbp - 0x1f0], r11
    *(uint8_t*)0x7fff001fec47 = t439;
    *(uint8_t*)0x7fff001fec46 = t440;
    *(uint8_t*)0x7fff001fec45 = t441;
    *(uint8_t*)0x7fff001fec44 = t442;
    *(uint8_t*)0x7fff001fec43 = t443;
    *(uint8_t*)0x7fff001fec42 = t444;
    *(uint8_t*)0x7fff001fec41 = t445;
    *(uint64_t*)0x7fff001fec40 = v21827;

    // 0x1814d58b7: and eax, edi
    *(bytes<0>*)<sym> = t446;

    // 0x1814d58bc: cmp ebx, eax
    *(bytes<0>*)<sym> = t447;

    // 0x1814d58c2: test r8d, r8d
    *(bytes<0>*)<sym> = v21817;

    // 0x1814d58cf: and r8d, r10d
    *(bytes<0>*)<sym> = t448;

    // 0x1814d58d2: or r8d, r11d
    *(bytes<0>*)<sym> = t449;

    // 0x1814d58db: add r9d, esi
    *(bytes<0>*)<sym> = t450;

    // 0x1814d58e2: and r9d, edi
    *(bytes<0>*)<sym> = t451;

    // 0x1814d58e7: cmp r14d, r9d
    *(bytes<0>*)<sym> = t452;

    // 0x1814d58ed: add r8d, ebx
    *(bytes<0>*)<sym> = t453;

    // 0x1814d58f0: lea esi, [r8 + r15]
    *(bytes<0>*)<sym> = t454;

    // 0x1814d58f4: and edi, esi
    *(bytes<0>*)<sym> = t455;

    // 0x1814d58f9: cmp eax, edi
    *(bytes<0>*)<sym> = t456;

    // 0x1814d5901: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = t457;

    // 0x1814d590b: and eax, ebx
    *(bytes<0>*)<sym> = t458;

    // 0x1814d590d: or eax, r10d
    *(bytes<0>*)<sym> = t459;

    // 0x1814d5910: add r11d, edx
    *(bytes<0>*)<sym> = t460;

    // 0x1814d5913: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = t461;
    *(uint8_t*)0x7fff001fecb6 = t462;
    *(uint8_t*)0x7fff001fecb5 = t463;
    *(uint8_t*)0x7fff001fecb4 = t464;
    *(uint8_t*)0x7fff001fecb3 = t465;
    *(uint8_t*)0x7fff001fecb2 = t466;
    *(uint8_t*)0x7fff001fecb1 = t467;
    *(uint64_t*)0x7fff001fecb0 = v22017;

    // 0x1814d591a: add ecx, r11d
    *(bytes<0>*)<sym> = t468;

    // 0x1814d591d: add ecx, eax
    *(bytes<0>*)<sym> = t469;

    // 0x1814d59ce: shr r14d, 0x13
    *(bytes<0>*)<sym> = t470;

    // 0x1814d59d2: and r14d, 1
    *(bytes<0>*)<sym> = t471;

    // 0x1814d59e7: shr esi, 0x13
    *(bytes<0>*)<sym> = t472;

    // 0x1814d59ea: and esi, 1
    *(bytes<0>*)<sym> = t473;

    // 0x1814d5aae: movzx ecx, sil
    *(bytes<0>*)<sym> = t474;
    *(bytes<0>*)<sym> = t475;

    // 0x1814d5ab2: mov dword ptr [rbp - 0x1b8], ecx
    *(uint8_t*)0x7fff001fec7b = t476;
    *(uint8_t*)0x7fff001fec7a = t477;
    *(uint8_t*)0x7fff001fec79 = t478;
    *(uint32_t*)0x7fff001fec78 = v22525;

    // 0x1814d5ac1: or eax, dword ptr [rbp - 0x240]
    *(bytes<0>*)<sym> = t423;

    // 0x1814d5ae4: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t479;
    *(uint8_t*)0x7fff001fecde = t480;
    *(uint8_t*)0x7fff001fecdd = t481;
    *(uint8_t*)0x7fff001fecdc = t482;
    *(uint8_t*)0x7fff001fecdb = t483;
    *(uint8_t*)0x7fff001fecda = t484;
    *(uint8_t*)0x7fff001fecd9 = t485;
    *(uint64_t*)0x7fff001fecd8 = v22575;

    // 0x1814d5b5e: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t486;
    *(uint8_t*)0x7fff001fedfe = t487;
    *(uint8_t*)0x7fff001fedfd = t488;
    *(uint8_t*)0x7fff001fedfc = t489;
    *(uint8_t*)0x7fff001fedfb = t490;
    *(uint8_t*)0x7fff001fedfa = t491;
    *(uint8_t*)0x7fff001fedf9 = t492;
    *(uint64_t*)0x7fff001fedf8 = v22685;

    // 0x1814d5b87: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v22747;

    // 0x1814d5b8b: mov edx, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t314;

    // 0x1814d5b97: mov dword ptr [rbp - 0xa0], edx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = t493;
    *(uint32_t*)0x7fff001fed90 = t494;

    // 0x1814d5be0: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v22573;

    // 0x1814d5bf8: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v22867;

    // 0x1814d5c40: mov qword ptr [rbp - 0x2d8], rax
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0xca;
    *(uint8_t*)0x7fff001feb5a = 0x43;
    *(uint8_t*)0x7fff001feb59 = 0x3a;
    *(uint64_t*)0x7fff001feb58 = v22950;

    // 0x1814d5c77: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = t495;
    *(uint8_t*)0x7fff001feb4e = t496;
    *(uint8_t*)0x7fff001feb4d = t497;
    *(uint8_t*)0x7fff001feb4c = t498;
    *(uint8_t*)0x7fff001feb4b = t499;
    *(uint8_t*)0x7fff001feb4a = t500;
    *(uint8_t*)0x7fff001feb49 = t501;
    *(uint64_t*)0x7fff001feb48 = v23019;

    // 0x1814d5cc8: mov qword ptr [rbp - 0x2d0], r13
    *(uint8_t*)0x7fff001feb67 = t502;
    *(uint8_t*)0x7fff001feb66 = t503;
    *(uint8_t*)0x7fff001feb65 = t504;
    *(uint8_t*)0x7fff001feb64 = t505;
    *(uint8_t*)0x7fff001feb63 = t506;
    *(uint8_t*)0x7fff001feb62 = t507;
    *(uint8_t*)0x7fff001feb61 = t508;
    *(uint64_t*)0x7fff001feb60 = v23136;
```
