# Devirtualized pseudocode — chain bdll_18039c2e6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039c2e6` |
| seed | `0x6cf71b674604c540` |
| insns_emulated | `3408` |
| expected_insns | `1379` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7606afc82b1d2203` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1327 |
| raw mem_writes | 5242 |
| stmts after lifting | 2777 |
| constant-only writes before fold | 1409 |
| constant-only writes after fold  | 1409 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 856 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.36 |

## Final register state (meta.final_regs)

```
   rax = 0x3ecaf5aa1302f4e8
   rcx = 0x953c2f6589d08c27
   rdx = 0x28
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x7606afc82b1d2205
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = (v2868 - v2820)
    t3 = (v2878 - v2826)
    t4 = (v2888 + v2880)
    t5 = (v2826 + v2820)
    t6 = (v2902 + v2898)
    t7 = (v3069 - v3062)
    t8 = (v3079 + v3071)
    t9 = concat(extract<63:8>(v2247), 0x1)
   t10 = (v3062 + v2820)
   t11 = (v3140 + v3125)
   t12 = (v2870 - v3167)
   t13 = (v3182 + v3174)
   t14 = (v3167 + v2820)
   t15 = (v3196 + v3192)
   t16 = (v3216 ^ v3212)
   t17 = (v3218 * v3212)
   t18 = (v3229 >> 0x3c)
   t19 = (v3238 >> 0x20)
   t20 = (v3240 >> (zext<64>(extract<7:0>(v3231)) & 0x3f))
   t21 = (v3247 ^ v3225)
   t22 = (v3265 ^ v3263)
   t23 = (v3267 * v3263)
   t24 = (v3278 >> 0x3c)
   t25 = (v3287 >> 0x20)
   t26 = (v3289 >> (zext<64>(extract<7:0>(v3280)) & 0x3f))
   t27 = (v3261 * v3212)
   t28 = (v3296 ^ v3274)
   t29 = (v3307 * v3263)
   t30 = (v3320 ^ v3318)
   t31 = (v3324 * v3318)
   t32 = (v3335 >> 0x3c)
   t33 = (v3344 >> 0x20)
   t34 = (v3346 >> (zext<64>(extract<7:0>(v3337)) & 0x3f))
   t35 = (v3353 ^ v3331)
   t36 = (v3360 * v3318)
   t37 = (v3367 ^ v3314)
   t38 = (v3378 ^ v3371)
   t39 = (v3389 ^ v3387)
   t40 = (v3402 * v3387)
   t41 = (v3413 >> 0x3c)
   t42 = (v3422 >> 0x20)
   t43 = (v3424 >> (zext<64>(extract<7:0>(v3415)) & 0x3f))
   t44 = (v3431 ^ v3409)
   t45 = (v3438 * v3387)
   t46 = (v3445 ^ v3314)
   t47 = (v3456 ^ v3449)
   t48 = (v3303 ^ v3314)
   t49 = (v3483 + v3465)
   t50 = (v3458 | v3380)
   t51 = concat(0x0, ((v3505 == 1) ? 0x1 : 0x0))
   t52 = (v3511 ^ v3509)
   t53 = (v3513 * v3509)
   t54 = (v3524 >> 0x3c)
   t55 = (v3533 >> 0x20)
   t56 = (v3535 >> (zext<64>(extract<7:0>(v3526)) & 0x3f))
   t57 = (v3542 ^ v3520)
   t58 = (v3549 * v3509)
   t59 = (v3556 ^ v3314)
   t60 = concat(0x0, ((v3582 == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v3634)
   t62 = (v3485 * v3642)
   t63 = (v3804 - v3800)
   t64 = concat(extract<63:8>(v3642), 0x0)
   t65 = (v3814 + v3800)
   t66 = (v4005 - v4012)
   t67 = (v4068 + v4020)
   t68 = (v4421 - v4413)
   t69 = (v4471 + v4423)
   t70 = (v4645 - v4643)
   t71 = (v4840 - v4413)
   t72 = (v4850 - v4668)
   t73 = (v4866 + v4858)
   t74 = (v4643 + v2792)
   t75 = (v4876 + v4668)
   t76 = (v4892 + v4884)
   t77 = zext<?>(v5255)
   t78 = zext<?>(v5258)
   t79 = zext<?>(v5268)
   t80 = zext<?>(v5271)
   t81 = zext<?>(v5279)
   t82 = zext<?>(v5288)
   t83 = zext<?>(v5297)
   t84 = zext<?>(v5305)
   t85 = zext<?>(v5314)
   t86 = zext<?>(v5317)
   t87 = zext<?>(v5326)
   t88 = (v5334 >> 0x1d)
   t89 = zext<?>(v5343)
   t90 = zext<?>(v5346)
   t91 = (v5356 >> 0x1c)
   t92 = zext<?>(v5365)
   t93 = concat(0x0, (((~(v5382) & ~(v5386)) == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v5398)
   t95 = zext<?>(v5409)
   t96 = zext<?>(v5418)
   t97 = (v5419 << 0x1d)
   t98 = (v5327 | v5429)
   t99 = zext<?>(v5443)
  t100 = zext<?>(v5451)
  t101 = (v5459 >> 0x3a)
  t102 = (v5253 >> 0x39)
  t103 = concat(extract<63:8>(v5468), (extract<7:0>(v5468) & 0x13))
  t104 = concat(extract<63:8>(v5429), (((~(v5484) & ~(v5488)) == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v5492)
  t106 = zext<?>(v5500)
  t107 = concat(extract<63:8>(v5444), ((v5514 == 1) ? 0x1 : 0x0))
  t108 = concat(0x0, ((((~(v5382) & ~(v5386)) == 1) ? 0x1 : 0x0) & ((v5514 == 1) ? 0x1 : 0x0)))
  t109 = concat(0x0, (((((~(v5382) & ~(v5386)) == 1) ? 0x1 : 0x0) & ((v5514 == 1) ? 0x1 : 0x0)) | (((~(v5484) & ~(v5488)) == 1) ? 0x1 : 0x0)))
  t110 = concat(0x0, ((((((~(v5382) & ~(v5386)) == 1) ? 0x1 : 0x0) & ((v5514 == 1) ? 0x1 : 0x0)) | (((~(v5484) & ~(v5488)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5468) & 0x13)))
  t111 = concat(extract<63:8>(v5461), (extract<7:0>(v5461) + zext<?>(v5542)))
  t112 = concat(extract<63:8>(v5461), ((extract<7:0>(v5461) + zext<?>(v5542)) - ((((((~(v5382) & ~(v5386)) == 1) ? 0x1 : 0x0) & ((v5514 == 1) ? 0x1 : 0x0)) | (((~(v5484) & ~(v5488)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5468) & 0x13))))
  t113 = (v5436 & v5588)
  t114 = concat(extract<63:8>(v5461), (((extract<7:0>(v5461) + zext<?>(v5542)) - ((((((~(v5382) & ~(v5386)) == 1) ? 0x1 : 0x0) & ((v5514 == 1) ? 0x1 : 0x0)) | (((~(v5484) & ~(v5488)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5468) & 0x13))) + 0x9))
  t115 = zext<?>(v5606)
  t116 = (v5607 << 0x3a)
  t117 = (v5590 | v5609)
  t118 = (v5623 - v5616)
  t119 = (v5633 + v5616)
  t120 = (v5667 - v5660)
  t121 = (v5677 + v5669)
  t122 = (v5693 + v5687)
  t123 = (v5720 + v3465)
  t124 = (v5722 * v5730)
  t125 = (v5730 | v5736)
  t126 = (v5738 | v5745)
  t127 = (v5772 * v5765)
  t128 = (v5778 + v5774)
  t129 = (v5780 * v3019)
  t130 = (v5807 - v5866)
  t131 = (v3586 - v5866)
  t132 = (v5880 - v5876)
  t133 = (v5866 + v5900)
  t134 = -(v5900)
  t135 = (v5924 + v5908)
  t136 = (v5947 * v5765)
  t137 = (v5953 + v5949)
  t138 = (v5955 * v2820)
  t139 = (v5978 * v5765)
  t140 = (v5984 + v5980)
  t141 = (v5732 + v6009)
  t142 = (v6019 - v6011)
  t143 = (v6029 + v6011)
  t144 = (v6031 + v6041)
  t145 = (v6195 + v4917)
  t146 = (v6297 - v6250)
  t147 = (v6309 - v6269)
  t148 = (v6319 + v6311)
  t149 = (v6361 - v6250)
  t150 = (v6363 + v6354)
  t151 = (v6371 - v6269)
  t152 = (v6395 + v6387)
  t153 = (v6409 + v6250)
  t154 = (v6301 - v6532)
  t155 = (v6547 + v6539)
  t156 = (v6532 + v6419)
  t157 = (v6248 - v6299)
  t158 = (v6590 + v6597)
  t159 = (v6613 + v6605)
  t160 = (v6627 + v6597)
  t161 = (v6642 + v6634)
  t162 = (v7085 ^ v7083)
  t163 = (v7087 * v7083)
  t164 = (v7098 >> 0x3c)
  t165 = (v7107 >> 0x20)
  t166 = (v7109 >> (zext<64>(extract<7:0>(v7100)) & 0x3f))
  t167 = (v7116 ^ v7094)
  t168 = (v7132 ^ v7130)
  t169 = (v7134 * v7130)
  t170 = (v7145 >> 0x3c)
  t171 = (v7154 >> 0x20)
  t172 = (v7156 >> (zext<64>(extract<7:0>(v7147)) & 0x3f))
  t173 = (v7123 * v7083)
  t174 = (v7163 ^ v7141)
  t175 = (v7174 * v7130)
  t176 = (v7181 ^ v7170)
  t177 = (v7194 ^ v7192)
  t178 = (v7196 * v7192)
  t179 = (v7207 >> 0x3c)
  t180 = (v7216 >> 0x20)
  t181 = (v7218 >> (zext<64>(extract<7:0>(v7209)) & 0x3f))
  t182 = (v7232 ^ v7185)
  t183 = (v7225 ^ v7203)
  t184 = (v7241 * v7192)
  t185 = (v7248 ^ v7170)
  t186 = (v7259 ^ v7252)
  t187 = (v7261 | v7234)
  t188 = (v7277 ^ v7275)
  t189 = (v7279 * v7275)
  t190 = (v7290 >> 0x3c)
  t191 = (v7299 >> 0x20)
  t192 = (v7301 >> (zext<64>(extract<7:0>(v7292)) & 0x3f))
  t193 = (v7308 ^ v7286)
  t194 = (v7315 * v7275)
  t195 = (v7322 ^ v7170)
  t196 = (v7333 ^ v7326)
  t197 = (v7335 | v7268)
  t198 = concat(0x0, ((v7385 == 1) ? 0x1 : 0x0))
  t199 = (v7413 ^ v7411)
  t200 = (v7415 * v7411)
  t201 = (v7426 >> 0x3c)
  t202 = (v7435 >> 0x20)
  t203 = (v7437 >> (zext<64>(extract<7:0>(v7428)) & 0x3f))
  t204 = (v7444 ^ v7422)
  t205 = (v7451 * v7411)
  t206 = (v7458 ^ v7170)
  t207 = (v7485 + v7477)
  t208 = concat(extract<63:8>(v7422), 0x0)
  t209 = (v8032 ^ v8030)
  t210 = (v8034 * v8030)
  t211 = (v8045 >> 0x3c)
  t212 = (v8054 >> 0x20)
  t213 = (v8056 >> (zext<64>(extract<7:0>(v8047)) & 0x3f))
  t214 = (v8063 ^ v8041)
  t215 = (v8080 * v8030)
  t216 = (v8093 ^ v8091)
  t217 = (v8095 * v8091)
  t218 = (v8106 >> 0x3c)
  t219 = (v8115 >> 0x20)
  t220 = (v8117 >> (zext<64>(extract<7:0>(v8108)) & 0x3f))
  t221 = (v8124 ^ v8102)
  t222 = (v8131 * v8091)
  t223 = (v8087 ^ v8138)
  t224 = (v8151 ^ v8149)
  t225 = (v8153 * v8149)
  t226 = (v8164 >> 0x3c)
  t227 = (v8173 >> 0x20)
  t228 = (v8175 >> (zext<64>(extract<7:0>(v8166)) & 0x3f))
  t229 = (v8189 ^ v8142)
  t230 = (v8182 ^ v8160)
  t231 = (v8198 * v8149)
  t232 = (v8205 ^ v8138)
  t233 = (v8216 ^ v8209)
  t234 = (v8218 | v8191)
  t235 = (v8234 ^ v8232)
  t236 = (v8236 * v8232)
  t237 = (v8247 >> 0x3c)
  t238 = (v8256 >> 0x20)
  t239 = (v8258 >> (zext<64>(extract<7:0>(v8249)) & 0x3f))
  t240 = (v8265 ^ v8243)
  t241 = (v8272 * v8232)
  t242 = (v8279 ^ v8138)
  t243 = (v8290 ^ v8283)
  t244 = (v8292 | v8225)
  t245 = concat(0x0, ((v8363 == 1) ? 0x1 : 0x0))
  t246 = (v8369 ^ v8367)
  t247 = (v8371 * v8367)
  t248 = (v8382 >> 0x3c)
  t249 = (v8391 >> 0x20)
  t250 = (v8393 >> (zext<64>(extract<7:0>(v8384)) & 0x3f))
  t251 = (v8400 ^ v8378)
  t252 = (v8498 * v8367)
  t253 = (v8505 ^ v8138)
  t254 = (v8561 + v8553)
  t255 = zext<?>(v8612)
  t256 = zext<?>(v8615)
  t257 = zext<?>(v8623)
  t258 = zext<?>(v8634)
  t259 = zext<?>(v8639)
  t260 = zext<?>(v8647)
  t261 = zext<?>(v8656)
  t262 = zext<?>(v8659)
  t263 = zext<?>(v8668)
  t264 = (v8676 >> 0x1d)
  t265 = (v8685 >> 0x1c)
  t266 = zext<?>(v8694)
  t267 = concat(0x0, ((v8711 == 1) ? 0x1 : 0x0))
  t268 = concat(0x0, (((~(v8728) & ~(v8732)) == 1) ? 0x1 : 0x0))
  t269 = zext<?>(v8736)
  t270 = zext<?>(v8747)
  t271 = zext<?>(v8752)
  t272 = zext<?>(v8760)
  t273 = zext<?>(v8769)
  t274 = zext<?>(v8778)
  t275 = (v8770 << 0x1d)
  t276 = (v8669 | v8786)
  t277 = (v8800 >> 0x3a)
  t278 = (v8809 >> 0x39)
  t279 = concat(extract<63:8>(v8811), (extract<7:0>(v8811) & 0x28))
  t280 = concat(0xb678e, ((v8827 == 1) ? 0x1 : 0x0))
  t281 = concat(extract<63:8>(v8737), ((v8840 == 1) ? 0x1 : 0x0))
  t282 = concat(0x0, (((v8711 == 1) ? 0x1 : 0x0) & ((v8840 == 1) ? 0x1 : 0x0)))
  t283 = concat(0x0, ((((v8711 == 1) ? 0x1 : 0x0) & ((v8840 == 1) ? 0x1 : 0x0)) | ((v8827 == 1) ? 0x1 : 0x0)))
  t284 = zext<?>(v8858)
  t285 = zext<?>(v8867)
  t286 = concat(extract<63:8>(v8737), ((v8881 == 1) ? 0x1 : 0x0))
  t287 = concat(0x0, ((((~(v8728) & ~(v8732)) == 1) ? 0x1 : 0x0) & ((v8881 == 1) ? 0x1 : 0x0)))
  t288 = concat(extract<63:8>(v8753), (((~(v8894) & ~(v8898)) == 1) ? 0x1 : 0x0))
  t289 = concat(extract<63:8>(v8779), 0x0)
  t290 = concat(extract<63:8>(v8753), ((((~(v8894) & ~(v8898)) == 1) ? 0x1 : 0x0) | ((((~(v8728) & ~(v8732)) == 1) ? 0x1 : 0x0) & ((v8881 == 1) ? 0x1 : 0x0))))
  t291 = concat(extract<63:8>(v8753), (((((~(v8894) & ~(v8898)) == 1) ? 0x1 : 0x0) | ((((~(v8728) & ~(v8732)) == 1) ? 0x1 : 0x0) & ((v8881 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v8811) & 0x28)))
  t292 = concat(0x0, (((((v8711 == 1) ? 0x1 : 0x0) & ((v8840 == 1) ? 0x1 : 0x0)) | ((v8827 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8802)))
  t293 = (v8934 & v8793)
  t294 = concat(0x0, ((((((v8711 == 1) ? 0x1 : 0x0) & ((v8840 == 1) ? 0x1 : 0x0)) | ((v8827 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8802)) - (((((~(v8894) & ~(v8898)) == 1) ? 0x1 : 0x0) | ((((~(v8728) & ~(v8732)) == 1) ? 0x1 : 0x0) & ((v8881 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v8811) & 0x28))))
  t295 = concat(0x0, (((((((v8711 == 1) ? 0x1 : 0x0) & ((v8840 == 1) ? 0x1 : 0x0)) | ((v8827 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8802)) - (((((~(v8894) & ~(v8898)) == 1) ? 0x1 : 0x0) | ((((~(v8728) & ~(v8732)) == 1) ? 0x1 : 0x0) & ((v8881 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v8811) & 0x28))) + 0x14))
  t296 = zext<?>(v8960)
  t297 = (v8961 << 0x3a)
  t298 = (v8936 | v8963)
  t299 = (v7081 - v8970)
  t300 = -(v8970)
  t301 = (v9108 - v8970)
  t302 = (v9147 - v9145)
  t303 = (v9145 - v9169)
  t304 = (0x4943e + (v9201 + v8604))
  t305 = concat(extract<63:8>(v9122), 0x1)
  t306 = (v9287 + v9169)
  t307 = (v9374 + v9376)
  t308 = (v9452 + v9376)
  t309 = (v9445 - v9454)
  t310 = (v9472 + v9462)
  t311 = (v9482 + v9470)
  t312 = (v9515 + v8509)
  t313 = (v9376 + v9529)
  t314 = (v9539 + v9531)
  t315 = (v9705 + v9203)
  t316 = (v9765 * v9887)
  t317 = (v9893 >> 0x20)
  t318 = (v9902 >> 0x3c)
  t319 = (v9895 >> (zext<64>(extract<7:0>(v9904)) & 0x3f))
  t320 = (v9911 ^ v9889)
  t321 = (v9918 * v9887)
  t322 = (v9925 ^ v9883)
  t323 = (0x28 + v9885)
  t324 = (v9938 * v9929)
  t325 = (v9944 ^ v9883)
  t326 = (v9946 ^ v9940)
  t327 = (v9960 * v9929)
  t328 = (v9966 - v9962)
  t329 = extract<63:56>(v2059)
  t330 = extract<55:48>(v2059)
  t331 = extract<47:40>(v2059)
  t332 = extract<39:32>(v2059)
  t333 = extract<31:24>(v2059)
  t334 = extract<23:16>(v2059)
  t335 = extract<15:8>(v2059)
  t336 = extract<63:56>(v2050)
  t337 = extract<55:48>(v2050)
  t338 = extract<47:40>(v2050)
  t339 = extract<39:32>(v2050)
  t340 = extract<31:24>(v2050)
  t341 = extract<23:16>(v2050)
  t342 = extract<15:8>(v2050)
  t343 = extract<63:56>(v2056)
  t344 = extract<55:48>(v2056)
  t345 = extract<47:40>(v2056)
  t346 = extract<39:32>(v2056)
  t347 = extract<31:24>(v2056)
  t348 = extract<23:16>(v2056)
  t349 = extract<15:8>(v2056)
  t350 = extract<63:56>(v2048)
  t351 = extract<55:48>(v2048)
  t352 = extract<47:40>(v2048)
  t353 = extract<39:32>(v2048)
  t354 = extract<31:24>(v2048)
  t355 = extract<23:16>(v2048)
  t356 = extract<15:8>(v2048)
  t357 = extract<63:56>(v2049)
  t358 = extract<55:48>(v2049)
  t359 = extract<47:40>(v2049)
  t360 = extract<39:32>(v2049)
  t361 = extract<31:24>(v2049)
  t362 = extract<23:16>(v2049)
  t363 = extract<15:8>(v2049)
  t364 = extract<63:56>(v2055)
  t365 = extract<55:48>(v2055)
  t366 = extract<47:40>(v2055)
  t367 = extract<39:32>(v2055)
  t368 = extract<31:24>(v2055)
  t369 = extract<23:16>(v2055)
  t370 = extract<15:8>(v2055)
  t371 = extract<63:56>(v2054)
  t372 = extract<55:48>(v2054)
  t373 = extract<47:40>(v2054)
  t374 = extract<39:32>(v2054)
  t375 = extract<31:24>(v2054)
  t376 = extract<23:16>(v2054)
  t377 = extract<15:8>(v2054)
  t378 = extract<63:56>(v2051)
  t379 = extract<55:48>(v2051)
  t380 = extract<47:40>(v2051)
  t381 = extract<39:32>(v2051)
  t382 = extract<31:24>(v2051)
  t383 = extract<23:16>(v2051)
  t384 = extract<15:8>(v2051)
  t385 = extract<63:56>(v2247)
  t386 = extract<55:48>(v2247)
  t387 = extract<47:40>(v2247)
  t388 = extract<39:32>(v2247)
  t389 = extract<31:24>(v2247)
  t390 = extract<23:16>(v2247)
  t391 = extract<15:8>(v2247)
  t392 = extract<63:56>(v2058)
  t393 = extract<55:48>(v2058)
  t394 = extract<47:40>(v2058)
  t395 = extract<39:32>(v2058)
  t396 = extract<31:24>(v2058)
  t397 = extract<23:16>(v2058)
  t398 = extract<15:8>(v2058)
  t399 = extract<63:56>(v2053)
  t400 = extract<55:48>(v2053)
  t401 = extract<47:40>(v2053)
  t402 = extract<39:32>(v2053)
  t403 = extract<31:24>(v2053)
  t404 = extract<23:16>(v2053)
  t405 = extract<15:8>(v2053)
  t406 = extract<63:56>(v2057)
  t407 = extract<55:48>(v2057)
  t408 = extract<47:40>(v2057)
  t409 = extract<39:32>(v2057)
  t410 = extract<31:24>(v2057)
  t411 = extract<23:16>(v2057)
  t412 = extract<15:8>(v2057)
  t413 = extract<63:56>(v2807)
  t414 = extract<55:48>(v2807)
  t415 = extract<47:40>(v2807)
  t416 = extract<39:32>(v2807)
  t417 = extract<31:24>(v2807)
  t418 = extract<23:16>(v2807)
  t419 = extract<15:8>(v2807)
  t420 = extract<63:56>(v2993)
  t421 = extract<55:48>(v2993)
  t422 = extract<47:40>(v2993)
  t423 = extract<39:32>(v2993)
  t424 = extract<31:24>(v2993)
  t425 = extract<23:16>(v2993)
  t426 = extract<15:8>(v2993)
  t427 = extract<63:56>(v3006)
  t428 = extract<55:48>(v3006)
  t429 = extract<47:40>(v3006)
  t430 = extract<39:32>(v3006)
  t431 = extract<31:24>(v3006)
  t432 = extract<23:16>(v3006)
  t433 = extract<15:8>(v3006)
  t434 = extract<63:56>(v3032)
  t435 = extract<55:48>(v3032)
  t436 = extract<47:40>(v3032)
  t437 = extract<39:32>(v3032)
  t438 = extract<31:24>(v3032)
  t439 = extract<23:16>(v3032)
  t440 = extract<15:8>(v3032)
  t441 = extract<63:56>(v2820)
  t442 = extract<55:48>(v2820)
  t443 = extract<47:40>(v2820)
  t444 = extract<39:32>(v2820)
  t445 = extract<31:24>(v2820)
  t446 = extract<23:16>(v2820)
  t447 = extract<15:8>(v2820)
  t448 = extract<63:56>(v3322)
  t449 = extract<55:48>(v3322)
  t450 = extract<47:40>(v3322)
  t451 = extract<39:32>(v3322)
  t452 = extract<31:24>(v3322)
  t453 = extract<23:16>(v3322)
  t454 = extract<15:8>(v3322)
  t455 = extract<63:56>(v3465)
  t456 = extract<55:48>(v3465)
  t457 = extract<47:40>(v3465)
  t458 = extract<39:32>(v3465)
  t459 = extract<31:24>(v3465)
  t460 = extract<23:16>(v3465)
  t461 = extract<15:8>(v3465)
  t462 = (v3560 - v3567)
  t463 = (extract<31:0>(v3590) & extract<31:0>(v3507))
  t464 = extract<63:56>(v3635)
  t465 = extract<55:48>(v3635)
  t466 = extract<47:40>(v3635)
  t467 = extract<39:32>(v3635)
  t468 = extract<31:24>(v3634)
  t469 = extract<23:16>(v3634)
  t470 = extract<15:8>(v3634)
  t471 = extract<63:56>(v4917)
  t472 = extract<55:48>(v4917)
  t473 = extract<47:40>(v4917)
  t474 = extract<39:32>(v4917)
  t475 = extract<31:24>(v4917)
  t476 = extract<23:16>(v4917)
  t477 = extract<15:8>(v4917)
  t478 = extract<31:0>(v5253)
  t479 = (v5255 & 0x1fffffff)
  t480 = (v5268 & 0x29d393d)
  t481 = (v5271 + v5271)
  t482 = (0x29d393d + extract<31:0>(v5253))
  t483 = (v5288 & 0x1fffffff)
  t484 = -(v5279)
  t485 = extract<31:0>((v5253 + v5306))
  t486 = (v5314 + 0x29d393d)
  t487 = (v5317 & 0x1fffffff)
  t488 = extract<31:0>(v5336)
  t489 = (v5343 & 0x1fffffff)
  t490 = (extract<31:0>(v5358) & 0x1ecc333a)
  t491 = (v5326 - v5297)
  t492 = (v5297 - v5258)
  t493 = ((extract<31:0>(v5336) + 0x1f66199d) + zext<?>(v5392))
  t494 = (v5398 - v5365)
  t495 = (v5409 - extract<31:0>(v5388))
  t496 = (v5418 & 0x1fffffff)
  t497 = (v5398 & 0x1fffffff)
  t498 = (v5443 - v5451)
  t499 = (v5365 | extract<31:0>(v5388))
  t500 = -(v5492)
  t501 = (v5500 & 0x1fffffff)
  t502 = (v5451 - v5346)
  t503 = extract<63:56>(v5548)
  t504 = extract<55:48>(v5548)
  t505 = extract<47:40>(v5548)
  t506 = extract<39:32>(v5548)
  t507 = extract<31:24>(v5548)
  t508 = extract<23:16>(v5548)
  t509 = extract<15:8>(v5548)
  t510 = extract<63:56>(v5245)
  t511 = extract<55:48>(v5245)
  t512 = extract<47:40>(v5245)
  t513 = extract<39:32>(v5245)
  t514 = extract<31:24>(v5245)
  t515 = extract<23:16>(v5245)
  t516 = extract<15:8>(v5245)
  t517 = (((extract<7:0>(v5461) + zext<?>(v5542)) - ((((((~(v5382) & ~(v5386)) == 1) ? 0x1 : 0x0) & ((v5514 == 1) ? 0x1 : 0x0)) | (((~(v5484) & ~(v5488)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5468) & 0x13))) + 0x9)
  t518 = zext<?>(v5605)
  t519 = extract<63:56>(v5637)
  t520 = extract<55:48>(v5637)
  t521 = extract<47:40>(v5637)
  t522 = extract<39:32>(v5637)
  t523 = extract<31:24>(v5637)
  t524 = extract<23:16>(v5637)
  t525 = extract<15:8>(v5637)
  t526 = extract<63:56>(v5701)
  t527 = extract<55:48>(v5701)
  t528 = extract<47:40>(v5701)
  t529 = extract<39:32>(v5701)
  t530 = extract<31:24>(v5701)
  t531 = extract<23:16>(v5701)
  t532 = extract<15:8>(v5701)
  t533 = extract<63:56>(v5814)
  t534 = extract<55:48>(v5814)
  t535 = extract<47:40>(v5814)
  t536 = extract<39:32>(v5814)
  t537 = extract<31:24>(v5814)
  t538 = extract<23:16>(v5814)
  t539 = extract<15:8>(v5814)
  t540 = extract<63:56>(v5928)
  t541 = extract<55:48>(v5928)
  t542 = extract<47:40>(v5928)
  t543 = extract<39:32>(v5928)
  t544 = extract<31:24>(v5928)
  t545 = extract<23:16>(v5928)
  t546 = extract<15:8>(v5928)
  t547 = extract<63:56>(v5963)
  t548 = extract<55:48>(v5963)
  t549 = extract<47:40>(v5963)
  t550 = extract<39:32>(v5963)
  t551 = extract<31:24>(v5963)
  t552 = extract<23:16>(v5963)
  t553 = extract<15:8>(v5963)
  t554 = extract<63:56>(v6045)
  t555 = extract<55:48>(v6045)
  t556 = extract<47:40>(v6045)
  t557 = extract<39:32>(v6045)
  t558 = extract<31:24>(v6045)
  t559 = extract<23:16>(v6045)
  t560 = extract<15:8>(v6045)
  t561 = extract<63:56>(v6221)
  t562 = extract<55:48>(v6221)
  t563 = extract<47:40>(v6221)
  t564 = extract<39:32>(v6221)
  t565 = extract<31:24>(v6221)
  t566 = extract<23:16>(v6221)
  t567 = extract<15:8>(v6221)
  t568 = extract<63:56>(v6250)
  t569 = extract<55:48>(v6250)
  t570 = extract<47:40>(v6250)
  t571 = extract<39:32>(v6250)
  t572 = extract<31:24>(v6250)
  t573 = extract<23:16>(v6250)
  t574 = extract<15:8>(v6250)
  t575 = extract<63:56>(v6440)
  t576 = extract<55:48>(v6440)
  t577 = extract<47:40>(v6440)
  t578 = extract<39:32>(v6440)
  t579 = extract<31:24>(v6440)
  t580 = extract<23:16>(v6440)
  t581 = extract<15:8>(v6440)
  t582 = extract<63:56>(v6569)
  t583 = extract<55:48>(v6569)
  t584 = extract<47:40>(v6569)
  t585 = extract<39:32>(v6569)
  t586 = extract<31:24>(v6569)
  t587 = extract<23:16>(v6569)
  t588 = extract<15:8>(v6569)
  t589 = extract<63:56>(v8409)
  t590 = extract<55:48>(v8409)
  t591 = extract<47:40>(v8409)
  t592 = extract<39:32>(v8409)
  t593 = extract<31:24>(v8409)
  t594 = extract<23:16>(v8409)
  t595 = extract<15:8>(v8409)
  t596 = extract<63:56>(v8435)
  t597 = extract<55:48>(v8435)
  t598 = extract<47:40>(v8435)
  t599 = extract<39:32>(v8435)
  t600 = extract<31:24>(v8435)
  t601 = extract<23:16>(v8435)
  t602 = extract<15:8>(v8435)
  t603 = extract<63:56>(v8448)
  t604 = extract<55:48>(v8448)
  t605 = extract<47:40>(v8448)
  t606 = extract<39:32>(v8448)
  t607 = extract<31:24>(v8448)
  t608 = extract<23:16>(v8448)
  t609 = extract<15:8>(v8448)
  t610 = extract<63:56>(v8461)
  t611 = extract<55:48>(v8461)
  t612 = extract<47:40>(v8461)
  t613 = extract<39:32>(v8461)
  t614 = extract<31:24>(v8461)
  t615 = extract<23:16>(v8461)
  t616 = extract<15:8>(v8461)
  t617 = extract<63:56>(v8509)
  t618 = extract<55:48>(v8509)
  t619 = extract<47:40>(v8509)
  t620 = extract<39:32>(v8509)
  t621 = extract<31:24>(v8509)
  t622 = extract<23:16>(v8509)
  t623 = extract<15:8>(v8509)
  t624 = extract<31:0>(v7081)
  t625 = (v8612 & 0x48b5739)
  t626 = (v8615 + v8615)
  t627 = extract<31:0>((v7081 + v8632))
  t628 = (v8634 & 0x1fffffff)
  t629 = -(v8623)
  t630 = extract<31:0>((v7081 + v8648))
  t631 = (v8656 + 0x148b5739)
  t632 = (v8659 & 0x1fffffff)
  t633 = (extract<31:0>(v8687) & 0x16cf1cdd)
  t634 = (v8639 - 0x148b5739)
  t635 = (v8668 - v8639)
  t636 = (extract<31:0>(v8678) + extract<31:0>(v8717))
  t637 = extract<31:0>((v8737 + v8745))
  t638 = (v8747 & 0x1fffffff)
  t639 = (v8747 - v8694)
  t640 = (v8760 - extract<31:0>(v8734))
  t641 = (0x1fffffff & v8769)
  t642 = (v8752 - 0xb678e6e)
  t643 = (v8736 & 0x1fffffff)
  t644 = (v8694 + extract<31:0>(v8734))
  t645 = -(v8858)
  t646 = (v8867 & 0x1fffffff)
  t647 = (v8778 - v8752)
  t648 = (((((((v8711 == 1) ? 0x1 : 0x0) & ((v8840 == 1) ? 0x1 : 0x0)) | ((v8827 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8802)) - (((((~(v8894) & ~(v8898)) == 1) ? 0x1 : 0x0) | ((((~(v8728) & ~(v8732)) == 1) ? 0x1 : 0x0) & ((v8881 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v8811) & 0x28))) + 0x14)
  t649 = zext<?>(v8959)
  t650 = extract<63:56>(v9203)
  t651 = extract<55:48>(v9203)
  t652 = extract<47:40>(v9203)
  t653 = extract<39:32>(v9203)
  t654 = extract<31:24>(v9203)
  t655 = extract<23:16>(v9203)
  t656 = extract<15:8>(v9203)
  t657 = extract<63:56>(v9070)
  t658 = extract<55:48>(v9070)
  t659 = extract<47:40>(v9070)
  t660 = extract<39:32>(v9070)
  t661 = extract<31:24>(v9070)
  t662 = extract<23:16>(v9070)
  t663 = extract<15:8>(v9070)
  t664 = extract<63:56>(v9161)
  t665 = extract<55:48>(v9161)
  t666 = extract<47:40>(v9161)
  t667 = extract<39:32>(v9161)
  t668 = extract<31:24>(v9161)
  t669 = extract<23:16>(v9161)
  t670 = extract<15:8>(v9161)
  t671 = extract<63:56>(v9122)
  t672 = extract<55:48>(v9122)
  t673 = extract<47:40>(v9122)
  t674 = extract<39:32>(v9122)
  t675 = extract<31:24>(v9122)
  t676 = extract<23:16>(v9122)
  t677 = extract<15:8>(v9122)
  t678 = extract<63:56>(v9291)
  t679 = extract<55:48>(v9291)
  t680 = extract<47:40>(v9291)
  t681 = extract<39:32>(v9291)
  t682 = extract<31:24>(v9291)
  t683 = extract<23:16>(v9291)
  t684 = extract<15:8>(v9291)
  t685 = extract<63:56>(v9496)
  t686 = extract<55:48>(v9496)
  t687 = extract<47:40>(v9496)
  t688 = extract<39:32>(v9496)
  t689 = extract<31:24>(v9496)
  t690 = extract<23:16>(v9496)
  t691 = extract<15:8>(v9496)
  t692 = extract<63:56>(v9549)
  t693 = extract<55:48>(v9549)
  t694 = extract<47:40>(v9549)
  t695 = extract<39:32>(v9549)
  t696 = extract<31:24>(v9549)
  t697 = extract<23:16>(v9549)
  t698 = extract<15:8>(v9549)
  t699 = extract<63:56>(v9775)
  t700 = extract<55:48>(v9775)
  t701 = extract<47:40>(v9775)
  t702 = extract<39:32>(v9775)
  t703 = extract<31:24>(v9775)
  t704 = extract<23:16>(v9775)
  t705 = extract<15:8>(v9775)
  t706 = extract<63:56>(v9791)
  t707 = extract<55:48>(v9791)
  t708 = extract<47:40>(v9791)
  t709 = extract<39:32>(v9791)
  t710 = extract<31:24>(v9791)
  t711 = extract<23:16>(v9791)
  t712 = extract<15:8>(v9791)
  t713 = extract<63:56>(v9749)
  t714 = extract<55:48>(v9749)
  t715 = extract<47:40>(v9749)
  t716 = extract<39:32>(v9749)
  t717 = extract<31:24>(v9749)
  t718 = extract<23:16>(v9749)
  t719 = extract<15:8>(v9749)
  t720 = extract<63:56>(v9783)
  t721 = extract<55:48>(v9783)
  t722 = extract<47:40>(v9783)
  t723 = extract<39:32>(v9783)
  t724 = extract<31:24>(v9783)
  t725 = extract<23:16>(v9783)
  t726 = extract<15:8>(v9783)
  t727 = extract<7:0>(v9962)
  t728 = (0x2 * extract<7:0>(v9962))
  t729 = (0x3 * extract<7:0>(v9962))
  t730 = (0x4 * extract<7:0>(v9962))
  t731 = (0x5 * extract<7:0>(v9962))
  t732 = (0x6 * extract<7:0>(v9962))
  t733 = (0x7 * extract<7:0>(v9962))
  t734 = (0x8 * extract<7:0>(v9962))
  t735 = (0x9 * extract<7:0>(v9962))
  t736 = (0xa * extract<7:0>(v9962))
  t737 = (0xb * extract<7:0>(v9962))
  t738 = (0xc * extract<7:0>(v9962))
  t739 = (0xd * extract<7:0>(v9962))
  t740 = (0xe * extract<7:0>(v9962))
  t741 = (0xf * extract<7:0>(v9962))
  t742 = (0x10 * extract<7:0>(v9962))
  t743 = (0x11 * extract<7:0>(v9962))
  t744 = (0x12 * extract<7:0>(v9962))
  t745 = (0x13 * extract<7:0>(v9962))
  t746 = (0x14 * extract<7:0>(v9962))
  t747 = (0x15 * extract<7:0>(v9962))
  t748 = (0x16 * extract<7:0>(v9962))
  t749 = (0x17 * extract<7:0>(v9962))
  t750 = (0x18 * extract<7:0>(v9962))
  t751 = (0x19 * extract<7:0>(v9962))
  t752 = (0x1a * extract<7:0>(v9962))
  t753 = (0x1b * extract<7:0>(v9962))
  t754 = (0x1c * extract<7:0>(v9962))
  t755 = (0x1d * extract<7:0>(v9962))
  t756 = (0x1e * extract<7:0>(v9962))
  t757 = (0x1f * extract<7:0>(v9962))
  t758 = (0x20 * extract<7:0>(v9962))
  t759 = (0x21 * extract<7:0>(v9962))
  t760 = (0x22 * extract<7:0>(v9962))
  t761 = (0x23 * extract<7:0>(v9962))
  t762 = (0x24 * extract<7:0>(v9962))
  t763 = (0x25 * extract<7:0>(v9962))
  t764 = (0x26 * extract<7:0>(v9962))
  t765 = (0x27 * extract<7:0>(v9962))
  t766 = (0x28 * extract<7:0>(v9962))
  t767 = (0x29 * extract<7:0>(v9962))
  t768 = (0x2a * extract<7:0>(v9962))
  t769 = (0x2b * extract<7:0>(v9962))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1816ca157: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1800de83a: mov rbp, rsp
    rbp = v2770;

    // 0x1800de844: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1800de84c: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x1800de851: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1800de85d: mov r8, qword ptr [r12 + 0x120]
    r8 = v2058;

    // 0x1800de865: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1800de887: setb bl
    rbx = t1;

    // 0x1800de8a6: sub rcx, r8
    rcx = t2;

    // 0x1800de8a9: mov rsi, rcx
    rsi = v2870;

    // 0x1800de8ac: sub rsi, rdx
    rsi = t3;

    // 0x1800de8b9: add rdi, rsi
    rdi = t4;

    // 0x1800de8bc: imul rdi, rax
    rdi = v2890;

    // 0x1800de8c0: add rdx, r8
    rdx = t5;

    // 0x1800de8c3: add rdx, rdi
    rdx = t6;

    // 0x1800de8f0: imul rsi, r15
    rsi = v2946;

    // 0x1800de90b: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x1800de917: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x1800de926: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1800de935: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x1800de944: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x1800de967: mov rsi, rcx
    rsi = v2870;

    // 0x1800de96a: sub rsi, rdx
    rsi = t7;

    // 0x1800de977: add rdi, rsi
    rdi = t8;

    // 0x1800de993: or bl, sil
    rbx = t9;

    // 0x1800de999: imul rdi, rsi
    rdi = v3081;

    // 0x1800de9a4: add rdx, r8
    rdx = t10;

    // 0x1800de9a7: add rdx, rdi
    rdx = t11;

    // 0x1800de9c5: sub rcx, rdx
    rcx = t12;

    // 0x1800de9d2: add rdi, rcx
    rdi = t13;

    // 0x1800de9d5: imul rdi, rsi
    rdi = v3184;

    // 0x1800de9d9: add rdx, r8
    rdx = t14;

    // 0x1800de9dc: add rdx, rdi
    rdx = t15;

    // 0x1800de9e9: mov r10, r11
    r10 = v2805;

    // 0x1800de9ec: mov rdi, r11
    rdi = v2805;

    // 0x1800de9ef: xor rdi, rsi
    rdi = t16;

    // 0x1800de9f2: imul rdi, rsi
    rdi = t17;

    // 0x1800de9f6: mov rcx, rdi
    rcx = v3225;

    // 0x1800de9f9: shr rcx, 0x3c
    rcx = t18;

    // 0x1800de9fd: mov r8, rdi
    r8 = v3225;

    // 0x1800dea00: shr r8, 0x20
    r8 = t19;

    // 0x1800dea04: shr r8, cl
    r8 = t20;

    // 0x1800dea07: xor r8, rdi
    r8 = t21;

    // 0x1800dea0a: mov r11, r8
    r11 = v3254;

    // 0x1800dea17: mov r9, r10
    r9 = v3214;

    // 0x1800dea1a: xor r9, r8
    r9 = t22;

    // 0x1800dea1d: imul r9, r8
    r9 = t23;

    // 0x1800dea21: mov rcx, r9
    rcx = v3274;

    // 0x1800dea24: shr rcx, 0x3c
    rcx = t24;

    // 0x1800dea28: mov rdi, r9
    rdi = v3274;

    // 0x1800dea2b: shr rdi, 0x20
    rdi = t25;

    // 0x1800dea2f: shr rdi, cl
    rdi = t26;

    // 0x1800dea32: imul r11, rsi
    r11 = t27;

    // 0x1800dea36: xor rdi, r9
    rdi = t28;

    // 0x1800dea39: imul rdi, r8
    rdi = t29;

    // 0x1800dea47: mov r8, r10
    r8 = v3214;

    // 0x1800dea4a: mov rbx, r10
    rbx = v3214;

    // 0x1800dea4d: xor r8, rsi
    r8 = t30;

    // 0x1800dea50: imul r8, rsi
    r8 = t31;

    // 0x1800dea54: mov rcx, r8
    rcx = v3331;

    // 0x1800dea57: shr rcx, 0x3c
    rcx = t32;

    // 0x1800dea5b: mov r10, r8
    r10 = v3331;

    // 0x1800dea5e: shr r10, 0x20
    r10 = t33;

    // 0x1800dea62: shr r10, cl
    r10 = t34;

    // 0x1800dea65: xor r10, r8
    r10 = t35;

    // 0x1800dea68: imul r10, rsi
    r10 = t36;

    // 0x1800dea6c: xor r10, rdi
    r10 = t37;

    // 0x1800dea79: xor r9, r10
    r9 = t38;

    // 0x1800dea86: mov r8, rbx
    r8 = v3322;

    // 0x1800dea8d: xor r8, rsi
    r8 = t39;

    // 0x1800dea90: imul r8, rsi
    r8 = t40;

    // 0x1800dea94: mov rcx, r8
    rcx = v3409;

    // 0x1800dea97: shr rcx, 0x3c
    rcx = t41;

    // 0x1800dea9b: mov r10, r8
    r10 = v3409;

    // 0x1800dea9e: shr r10, 0x20
    r10 = t42;

    // 0x1800deaa2: shr r10, cl
    r10 = t43;

    // 0x1800deaa5: xor r10, r8
    r10 = t44;

    // 0x1800deaa8: imul r10, rsi
    r10 = t45;

    // 0x1800deaac: xor r10, rdi
    r10 = t46;

    // 0x1800deab9: xor rcx, r10
    rcx = t47;

    // 0x1800deabc: xor r11, rdi
    r11 = t48;

    // 0x1800dead0: add rsi, r11
    rsi = t49;

    // 0x1800dead6: or rcx, r9
    rcx = t50;

    // 0x1800dead9: sete r8b
    r8 = t51;

    // 0x1800deae7: mov r10, rbx
    r10 = v3322;

    // 0x1800deaea: xor r10, r9
    r10 = t52;

    // 0x1800deaed: imul r10, r9
    r10 = t53;

    // 0x1800deaf1: mov rcx, r10
    rcx = v3520;

    // 0x1800deaf4: shr rcx, 0x3c
    rcx = t54;

    // 0x1800deaf8: mov r11, r10
    r11 = v3520;

    // 0x1800deafb: shr r11, 0x20
    r11 = t55;

    // 0x1800deaff: shr r11, cl
    r11 = t56;

    // 0x1800deb02: xor r11, r10
    r11 = t57;

    // 0x1800deb05: imul r11, r9
    r11 = t58;

    // 0x1800deb09: xor r11, rdi
    r11 = t59;

    // 0x1800deb29: sete dil
    rdi = t60;

    // 0x1800deb2d: mov r11, rdi
    r11 = v3588;

    // 0x1800deb3a: mov r10, r14
    r10 = v3045;

    // 0x1800deb3d: mov r9, r14
    r9 = v3045;

    // 0x1800deb40: xor r9, rdx
    r9 = v3592;

    // 0x1800deb47: mov rcx, r9
    rcx = v3605;

    // 0x1800deb4e: mov rdi, r9
    rdi = v3605;

    // 0x1800deb58: and r11d, r8d
    r11 = t61;

    // 0x1800deb5b: mov rbx, r11
    rbx = v3635;

    // 0x1800deb76: mov r9, r14
    r9 = v3045;

    // 0x1800deb79: xor r9, r8
    r9 = v3666;

    // 0x1800deb80: mov rcx, r9
    rcx = v3677;

    // 0x1800deb87: mov rdx, r9
    rdx = v3677;

    // 0x1800debb2: mov r8, r14
    r8 = v3045;

    // 0x1800debb5: xor r8, rdi
    r8 = v3733;

    // 0x1800debbc: mov rcx, r8
    rcx = v3744;

    // 0x1800debc3: mov r11, r8
    r11 = v3744;

    // 0x1800debe4: imul rsi, rbx
    rsi = t62;

    // 0x1800debf2: sub r8, rsi
    r8 = t63;

    // 0x1800debf5: imul r8, r15
    r8 = v3806;

    // 0x1800dec00: sete bl
    rbx = t64;

    // 0x1800dec0d: mov r9, r14
    r9 = v3045;

    // 0x1800dec10: xor r9, rdi
    r9 = v3838;

    // 0x1800dec17: mov rcx, r9
    rcx = v3849;

    // 0x1800dec1e: mov r11, r9
    r11 = v3849;

    // 0x1800dec2f: and bl, al
    rbx = t64;

    // 0x1800dec4a: mov r14, rcx
    r14 = v3930;

    // 0x1800dec57: mov r11, r10
    r11 = v3594;

    // 0x1800dec5a: xor r11, rdi
    r11 = v3934;

    // 0x1800dec61: mov rcx, r11
    rcx = v3945;

    // 0x1800dec68: mov r9, r11
    r9 = v3945;

    // 0x1800dec86: add r8, rsi
    r8 = t65;

    // 0x1800dec89: sub r9, r8
    r9 = t66;

    // 0x1800dec96: mov r11, r13
    r11 = v3586;

    // 0x1800deca0: mov rcx, r11
    rcx = v4039;

    // 0x1800deca7: mov rdx, r11
    rdx = v4039;

    // 0x1800decbb: add r12, r9
    r12 = t67;

    // 0x1800deccf: mov r9, r13
    r9 = v3586;

    // 0x1800decd9: mov rcx, r9
    rcx = v4100;

    // 0x1800dece0: mov r11, r9
    r11 = v4100;

    // 0x1800ded0b: mov r11, r13
    r11 = v3586;

    // 0x1800ded15: mov rcx, r11
    rcx = v4167;

    // 0x1800ded1c: mov rbx, r11
    rbx = v4167;

    // 0x1800ded23: shr rbx, cl
    rbx = v4182;

    // 0x1800ded52: mov r11, r13
    r11 = v3586;

    // 0x1800ded5c: mov rcx, r11
    rcx = v4247;

    // 0x1800ded63: mov rbx, r11
    rbx = v4247;

    // 0x1800ded8c: mov rbx, rcx
    rbx = v4318;

    // 0x1800ded99: mov r9, r13
    r9 = v3586;

    // 0x1800deda3: mov rcx, r9
    rcx = v4333;

    // 0x1800dedaa: mov r11, r9
    r11 = v4333;

    // 0x1800dedba: mov rdi, rbx
    rdi = v4364;

    // 0x1800dedcf: add r12, r8
    r12 = v4012;

    // 0x1800dedd2: mov rdx, r11
    rdx = v4395;

    // 0x1800dedd5: sub rdx, r12
    rdx = t68;

    // 0x1800dede2: mov r8, r10
    r8 = v3594;

    // 0x1800dede5: xor r8, rsi
    r8 = v4431;

    // 0x1800dedec: mov rcx, r8
    rcx = v4442;

    // 0x1800dedf3: mov rax, r8
    rax = v4442;

    // 0x1800dee07: add r11, rdx
    r11 = t69;

    // 0x1800dee1b: mov r8, r10
    r8 = v3594;

    // 0x1800dee1e: xor r8, rsi
    r8 = v4492;

    // 0x1800dee25: mov rcx, r8
    rcx = v4503;

    // 0x1800dee2c: mov rdx, r8
    rdx = v4503;

    // 0x1800dee4a: mov r8, r10
    r8 = v3594;

    // 0x1800dee4d: mov rsi, r10
    rsi = v3594;

    // 0x1800dee50: xor r8, rbx
    r8 = v4550;

    // 0x1800dee57: mov rcx, r8
    rcx = v4563;

    // 0x1800dee5e: mov r9, r8
    r9 = v4563;

    // 0x1800dee9a: lea r8, [r12 + r11]
    r8 = v4413;

    // 0x1800deea8: sub r14, r8
    r14 = t70;

    // 0x1800deeb2: imul r14, rdi
    r14 = v4647;

    // 0x1800deec6: mov r9, rsi
    r9 = v4554;

    // 0x1800deec9: mov rdi, rsi
    rdi = v4554;

    // 0x1800deed0: xor r9, r15
    r9 = v4681;

    // 0x1800deed7: mov rcx, r9
    rcx = v4705;

    // 0x1800deede: mov rbx, r9
    rbx = v4705;

    // 0x1800def10: mov r9, rsi
    r9 = v4775;

    // 0x1800def1d: xor rdi, rdx
    rdi = v4784;

    // 0x1800def24: mov rcx, rdi
    rcx = v4793;

    // 0x1800def2b: mov r10, rdi
    r10 = v4793;

    // 0x1800def3f: mov rax, r10
    rax = v4833;

    // 0x1800def42: sub rax, r12
    rax = t71;

    // 0x1800def45: sub rax, r11
    rax = v4842;

    // 0x1800def48: sub rax, r14
    rax = t72;

    // 0x1800def55: add rcx, rax
    rcx = t73;

    // 0x1800def58: add r8, qword ptr [rbp - 0x30]
    r8 = t74;

    // 0x1800def5c: add r8, r14
    r8 = t75;

    // 0x1800def69: add rax, r8
    rax = t76;

    // 0x1800def74: add rax, rcx
    rax = v4894;

    // 0x1800defae: mov r8, rsi
    r8 = v5025;

    // 0x1800defb5: or rax, r8
    rax = v5035;

    // 0x1800deff2: or rax, rcx
    rax = v5121;

    // 0x1800deff5: or r9, qword ptr [rbp - 0x28]
    r9 = v4655;

    // 0x1800deffd: mov rcx, r9
    rcx = v5144;

    // 0x1800df000: or rcx, qword ptr [rbp - 0x20]
    rcx = v5162;

    // 0x1800df004: mov rsi, rcx
    rsi = v5164;

    // 0x1800df00b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2822;

    // 0x1800df016: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3912;

    // 0x1800df029: or r9, rsi
    r9 = v5171;

    // 0x1800df02c: mov r14, qword ptr [rbp - 0x98]
    r14 = v2807;

    // 0x1800df033: sub r14, rax
    r14 = v5231;

    // 0x1800df036: imul r14, r9
    r14 = v5233;

    // 0x1800df03a: add r14, rax
    r14 = v5241;

    // 0x1800df03d: mov r8, qword ptr [rbp - 0x80]
    r8 = v3322;

    // 0x1800df041: mov esi, r8d
    rsi = t77;

    // 0x1800df044: and esi, edi
    rsi = t78;

    // 0x1800df04b: mov eax, r8d
    rax = t79;

    // 0x1800df04e: and eax, ecx
    rax = t80;

    // 0x1800df050: add eax, eax
    rax = t81;

    // 0x1800df052: add ecx, r8d
    rcx = t82;

    // 0x1800df055: and ecx, edi
    rcx = t83;

    // 0x1800df057: neg eax
    rax = t84;

    // 0x1800df059: lea edx, [r8 + rax]
    rdx = t85;

    // 0x1800df05d: add edx, 0x29d393d
    rdx = t86;

    // 0x1800df063: and edx, edi
    rdx = t87;

    // 0x1800df065: mov r15, r8
    r15 = v5253;

    // 0x1800df068: shr r15, 0x1d
    r15 = t88;

    // 0x1800df06c: mov ebx, r15d
    rbx = t89;

    // 0x1800df06f: and ebx, edi
    rbx = t90;

    // 0x1800df071: mov r11, qword ptr [rbp - 0x68]
    r11 = v2673;

    // 0x1800df075: mov r12, r8
    r12 = v5253;

    // 0x1800df078: shr r12, 0x1c
    r12 = t91;

    // 0x1800df07c: and r12d, 0x1ecc333a
    r12 = t92;

    // 0x1800df087: seta al
    rax = t93;

    // 0x1800df08c: adc r15d, 0x1f66199d
    r15 = t94;

    // 0x1800df093: mov ecx, r15d
    rcx = t94;

    // 0x1800df096: sub ecx, r12d
    rcx = t95;

    // 0x1800df099: sub ecx, eax
    rcx = t96;

    // 0x1800df09b: mov esi, ecx
    rsi = t96;

    // 0x1800df09d: shl rcx, 0x1d
    rcx = t97;

    // 0x1800df0a1: or rdx, rcx
    rdx = t98;

    // 0x1800df0a4: and esi, edi
    rsi = t99;

    // 0x1800df0a6: and r15d, edi
    r15 = t100;

    // 0x1800df0a9: mov rdi, r8
    rdi = v5253;

    // 0x1800df0ac: shr rdi, 0x3a
    rdi = t101;

    // 0x1800df0b0: shr r8, 0x39
    r8 = t102;

    // 0x1800df0b4: and r8b, 0x13
    r8 = t103;

    // 0x1800df0bb: seta cl
    rcx = t104;

    // 0x1800df0be: or r12d, eax
    r12 = t105;

    // 0x1800df0c1: neg r12d
    r12 = t106;

    // 0x1800df0cb: sete sil
    rsi = t107;

    // 0x1800df0cf: and al, sil
    rax = t108;

    // 0x1800df0d2: or al, cl
    rax = t109;

    // 0x1800df0d4: add al, r8b
    rax = t110;

    // 0x1800df0da: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4917;

    // 0x1800df0e1: adc dil, 0
    rdi = t111;

    // 0x1800df0e9: sub dil, al
    rdi = t112;

    // 0x1800df0f6: and rdx, rax
    rdx = t113;

    // 0x1800df0f9: add dil, 9
    rdi = t114;

    // 0x1800df0fd: movzx eax, dil
    rax = t115;

    // 0x1800df101: shl rax, 0x3a
    rax = t116;

    // 0x1800df105: or rdx, rax
    rdx = t117;

    // 0x1800df108: mov rax, qword ptr [rbp - 0xa8]
    rax = v2993;

    // 0x1800df10f: sub rax, rdx
    rax = t118;

    // 0x1800df112: imul rax, r9
    rax = v5625;

    // 0x1800df116: add rax, rdx
    rax = t119;

    // 0x1800df127: mov r12, qword ptr [rbp - 0x18]
    r12 = v2822;

    // 0x1800df12e: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3006;

    // 0x1800df135: sub rdx, rax
    rdx = t120;

    // 0x1800df142: add rcx, rdx
    rcx = t121;

    // 0x1800df145: imul rcx, r9
    rcx = v5679;

    // 0x1800df156: add rdx, rcx
    rdx = t122;

    // 0x1800df16a: add rax, qword ptr [rbp - 0xa0]
    rax = t123;

    // 0x1800df171: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3635;

    // 0x1800df178: imul rax, rdi
    rax = t124;

    // 0x1800df17c: mov r8, qword ptr [rbp - 0x88]
    r8 = v2939;

    // 0x1800df183: or rdi, r8
    rdi = t125;

    // 0x1800df186: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5144;

    // 0x1800df18a: or rdi, rbx
    rdi = t126;

    // 0x1800df18d: mov r14, qword ptr [rbp - 0x70]
    r14 = v3976;

    // 0x1800df191: or rdi, r14
    rdi = v5747;

    // 0x1800df194: mov r15, qword ptr [rbp - 0x20]
    r15 = v4364;

    // 0x1800df198: or rdi, r15
    rdi = v5756;

    // 0x1800df1a5: imul rcx, rdi
    rcx = t127;

    // 0x1800df1b3: add rsi, rcx
    rsi = t128;

    // 0x1800df1be: mov rdx, r13
    rdx = v3586;

    // 0x1800df1c7: imul rsi, qword ptr [rbp - 0xb8]
    rsi = t129;

    // 0x1800df1e7: imul r9, r8
    r9 = v5831;

    // 0x1800df1f8: mov rsi, r14
    rsi = v5754;

    // 0x1800df1ff: or rsi, r8
    rsi = v5736;

    // 0x1800df202: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3032;

    // 0x1800df209: sub rdx, r8
    rdx = t130;

    // 0x1800df20c: imul rsi, rdx
    rsi = v5868;

    // 0x1800df210: sub r13, r8
    r13 = t131;

    // 0x1800df213: sub r13, rsi
    r13 = t132;

    // 0x1800df21a: add r13, rsi
    r13 = v5876;

    // 0x1800df21d: add r8, r13
    r8 = t133;

    // 0x1800df220: neg r13
    r13 = t134;

    // 0x1800df223: imul r13, rbx
    r13 = v5916;

    // 0x1800df227: add r13, r8
    r13 = t135;

    // 0x1800df23b: imul rdx, rdi
    rdx = t136;

    // 0x1800df249: add rsi, rdx
    rsi = t137;

    // 0x1800df24c: imul rsi, qword ptr [rbp - 0xc0]
    rsi = t138;

    // 0x1800df265: imul rdx, rdi
    rdx = t139;

    // 0x1800df273: add rsi, rdx
    rsi = t140;

    // 0x1800df282: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2792;

    // 0x1800df286: add rax, rdi
    rax = t141;

    // 0x1800df293: sub rdx, rax
    rdx = t142;

    // 0x1800df2a0: add rsi, rax
    rsi = t143;

    // 0x1800df2a3: mov r8, qword ptr [rbp - 0x40]
    r8 = v5164;

    // 0x1800df2a7: imul rdx, r8
    rdx = v6021;

    // 0x1800df2ab: add rsi, rdx
    rsi = t144;

    // 0x1800df2bf: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4395;

    // 0x1800df2c6: imul rax, qword ptr [rbp - 0x28]
    rax = v6068;

    // 0x1800df2f6: add rax, rdx
    rax = v6128;

    // 0x1800df300: sub r9, rcx
    r9 = v5839;

    // 0x1800df310: imul rax, r8
    rax = v6165;

    // 0x1800df314: add rcx, qword ptr [rbp - 0xd0]
    rcx = v2974;

    // 0x1800df32b: add rax, qword ptr [rbp - 0x10]
    rax = t145;

    // 0x1800df32f: mov r12, r11
    r12 = v5354;

    // 0x1800df339: pop rbp
    rbp = v2057;

    // 0x18067b5dc: mov rbp, rsp
    rbp = v6226;

    // 0x18067b5e6: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v5814;

    // 0x18067b5ee: mov r11, qword ptr [r12 + 0x120]
    r11 = v5963;

    // 0x18067b5f6: mov r10, qword ptr [r12 + 0x170]
    r10 = v5994;

    // 0x18067b5fe: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v6136;

    // 0x18067b62d: mov rdx, rdi
    rdx = v6295;

    // 0x18067b630: mov r14, rdi
    r14 = v6295;

    // 0x18067b633: sub rdx, r11
    rdx = t146;

    // 0x18067b636: mov rdi, rdx
    rdi = v6301;

    // 0x18067b639: sub rdi, rbx
    rdi = t147;

    // 0x18067b646: add rsi, rdi
    rsi = t148;

    // 0x18067b66e: mov r8, rcx
    r8 = v6248;

    // 0x18067b671: sub r8, r11
    r8 = t149;

    // 0x18067b674: add r8, rdi
    r8 = t150;

    // 0x18067b677: sub r8, rbx
    r8 = t151;

    // 0x18067b67a: sub r8, rsi
    r8 = v6379;

    // 0x18067b687: add rdi, r8
    rdi = t152;

    // 0x18067b68e: mov r8, rbx
    r8 = v6269;

    // 0x18067b691: add r8, r11
    r8 = t153;

    // 0x18067b694: mov rbx, r11
    rbx = v6250;

    // 0x18067b69b: add r8, rsi
    r8 = v6411;

    // 0x18067b69e: add r8, rdi
    r8 = v6432;

    // 0x18067b6bf: mov r11, r9
    r11 = v6254;

    // 0x18067b6e3: add rdi, r8
    rdi = v6497;

    // 0x18067b6f7: sub rdx, rdi
    rdx = t154;

    // 0x18067b704: add rsi, rdx
    rsi = t155;

    // 0x18067b70b: add rdi, rbx
    rdi = t156;

    // 0x18067b70e: add rdi, rsi
    rdi = v6561;

    // 0x18067b725: sub rcx, r14
    rcx = t157;

    // 0x18067b728: add rdx, rcx
    rdx = t158;

    // 0x18067b735: add rsi, rdx
    rsi = t159;

    // 0x18067b738: mov r15, rsi
    r15 = v6615;

    // 0x18067b748: add rdx, rcx
    rdx = t160;

    // 0x18067b755: add rcx, rdx
    rcx = t161;

    // 0x18067b758: mov r14, rcx
    r14 = v6644;

    // 0x18067b765: mov rdi, r10
    rdi = v6252;

    // 0x18067b768: xor rdi, rsi
    rdi = v6654;

    // 0x18067b76f: mov rcx, rdi
    rcx = v6665;

    // 0x18067b776: mov rdx, rdi
    rdx = v6665;

    // 0x18067b77d: shr rdx, cl
    rdx = v6680;

    // 0x18067b78d: mov r8, r10
    r8 = v6252;

    // 0x18067b790: mov rbx, r10
    rbx = v6252;

    // 0x18067b793: xor r8, rdi
    r8 = v6701;

    // 0x18067b79a: mov rcx, r8
    rcx = v6714;

    // 0x18067b7a1: mov r9, r8
    r9 = v6714;

    // 0x18067b7b6: mov r10, r9
    r10 = v6754;

    // 0x18067b7c3: mov rdi, rbx
    rdi = v6705;

    // 0x18067b7c6: xor rdi, rsi
    rdi = v6760;

    // 0x18067b7cd: mov rcx, rdi
    rcx = v6771;

    // 0x18067b7d4: mov r8, rdi
    r8 = v6771;

    // 0x18067b7ff: mov r8, rbx
    r8 = v6705;

    // 0x18067b802: xor r8, rdi
    r8 = v6827;

    // 0x18067b809: mov rcx, r8
    rcx = v6838;

    // 0x18067b810: mov r9, r8
    r9 = v6838;

    // 0x18067b880: mov r9, rbx
    r9 = v6705;

    // 0x18067b883: xor r9, rsi
    r9 = v6989;

    // 0x18067b88a: mov rcx, r9
    rcx = v7000;

    // 0x18067b891: mov r10, r9
    r10 = v7000;

    // 0x18067b8bc: mov r15, rcx
    r15 = v7061;

    // 0x18067b8c3: mov r14, qword ptr [r12 + 8]
    r14 = v2059;

    // 0x18067b8d2: mov rsi, r14
    rsi = v7081;

    // 0x18067b8d5: xor rsi, rdx
    rsi = t162;

    // 0x18067b8d8: imul rsi, rdx
    rsi = t163;

    // 0x18067b8dc: mov rcx, rsi
    rcx = v7094;

    // 0x18067b8df: shr rcx, 0x3c
    rcx = t164;

    // 0x18067b8e3: mov rdi, rsi
    rdi = v7094;

    // 0x18067b8e6: shr rdi, 0x20
    rdi = t165;

    // 0x18067b8ea: shr rdi, cl
    rdi = t166;

    // 0x18067b8ed: xor rdi, rsi
    rdi = t167;

    // 0x18067b8fa: mov r10, r14
    r10 = v7081;

    // 0x18067b8fd: xor r10, r9
    r10 = t168;

    // 0x18067b900: imul r10, r9
    r10 = t169;

    // 0x18067b904: mov rcx, r10
    rcx = v7141;

    // 0x18067b907: shr rcx, 0x3c
    rcx = t170;

    // 0x18067b90b: mov rsi, r10
    rsi = v7141;

    // 0x18067b90e: shr rsi, 0x20
    rsi = t171;

    // 0x18067b912: shr rsi, cl
    rsi = t172;

    // 0x18067b915: imul rdi, rdx
    rdi = t173;

    // 0x18067b919: xor rsi, r10
    rsi = t174;

    // 0x18067b91c: imul rsi, r9
    rsi = t175;

    // 0x18067b920: xor rsi, rdi
    rsi = t176;

    // 0x18067b92d: mov r9, r14
    r9 = v7081;

    // 0x18067b930: xor r9, rdx
    r9 = t177;

    // 0x18067b933: imul r9, rdx
    r9 = t178;

    // 0x18067b937: mov rcx, r9
    rcx = v7203;

    // 0x18067b93a: shr rcx, 0x3c
    rcx = t179;

    // 0x18067b93e: mov r10, r9
    r10 = v7203;

    // 0x18067b941: shr r10, 0x20
    r10 = t180;

    // 0x18067b945: shr r10, cl
    r10 = t181;

    // 0x18067b952: xor rcx, rsi
    rcx = t182;

    // 0x18067b955: xor r10, r9
    r10 = t183;

    // 0x18067b958: imul r10, rdx
    r10 = t184;

    // 0x18067b95c: xor r10, rdi
    r10 = t185;

    // 0x18067b969: xor rdx, r10
    rdx = t186;

    // 0x18067b96c: or rdx, rcx
    rdx = t187;

    // 0x18067b979: mov r9, r14
    r9 = v7081;

    // 0x18067b97c: xor r9, rsi
    r9 = t188;

    // 0x18067b97f: imul r9, rsi
    r9 = t189;

    // 0x18067b983: mov rcx, r9
    rcx = v7286;

    // 0x18067b986: shr rcx, 0x3c
    rcx = t190;

    // 0x18067b98a: mov r10, r9
    r10 = v7286;

    // 0x18067b98d: shr r10, 0x20
    r10 = t191;

    // 0x18067b991: shr r10, cl
    r10 = t192;

    // 0x18067b994: xor r10, r9
    r10 = t193;

    // 0x18067b997: imul r10, rsi
    r10 = t194;

    // 0x18067b99b: xor r10, rdi
    r10 = t195;

    // 0x18067b9a8: xor rcx, r10
    rcx = t196;

    // 0x18067b9c2: sub r9, r8
    r9 = v7366;

    // 0x18067b9c9: or rcx, rdx
    rcx = t197;

    // 0x18067b9d1: sete cl
    rcx = t198;

    // 0x18067b9d6: mov r10, rcx
    r10 = v7391;

    // 0x18067b9e7: mov rdx, r14
    rdx = v7081;

    // 0x18067b9ea: xor rdx, rax
    rdx = t199;

    // 0x18067b9ed: imul rdx, rax
    rdx = t200;

    // 0x18067b9f1: mov rcx, rdx
    rcx = v7422;

    // 0x18067b9f4: shr rcx, 0x3c
    rcx = t201;

    // 0x18067b9f8: mov rsi, rdx
    rsi = v7422;

    // 0x18067b9fb: shr rsi, 0x20
    rsi = t202;

    // 0x18067b9ff: shr rsi, cl
    rsi = t203;

    // 0x18067ba02: xor rsi, rdx
    rsi = t204;

    // 0x18067ba05: imul rsi, rax
    rsi = t205;

    // 0x18067ba09: xor rsi, rdi
    rsi = t206;

    // 0x18067ba0c: add r9, r8
    r9 = v7342;

    // 0x18067ba0f: sub rsi, r9
    rsi = v7462;

    // 0x18067ba1c: add rax, rsi
    rax = t207;

    // 0x18067ba23: mov rcx, rax
    rcx = v7495;

    // 0x18067ba44: seta dl
    rdx = t208;

    // 0x18067ba47: add rcx, r9
    rcx = v7469;

    // 0x18067ba4a: mov r8, rcx
    r8 = v7527;

    // 0x18067ba57: mov rdi, rbx
    rdi = v6705;

    // 0x18067ba5a: xor rdi, rsi
    rdi = v7537;

    // 0x18067ba61: mov rcx, rdi
    rcx = v7548;

    // 0x18067ba68: mov rax, rdi
    rax = v7548;

    // 0x18067ba7f: mov r10, rbx
    r10 = v6705;

    // 0x18067ba82: mov r15, rbx
    r15 = v6705;

    // 0x18067ba85: xor r10, r9
    r10 = v7584;

    // 0x18067ba8c: mov rcx, r10
    rcx = v7597;

    // 0x18067ba93: mov rdi, r10
    rdi = v7597;

    // 0x18067bab5: mov r9, rbx
    r9 = v6705;

    // 0x18067bab8: xor r9, rsi
    r9 = v7648;

    // 0x18067babf: mov rcx, r9
    rcx = v7659;

    // 0x18067bac6: mov r10, r9
    r10 = v7659;

    // 0x18067badd: mov rdi, rcx
    rdi = v7690;

    // 0x18067bb08: mov r12, r11
    r12 = v6477;

    // 0x18067bb1e: sub r9, r8
    r9 = v7770;

    // 0x18067bb2c: mov r10, r9
    r10 = v7793;

    // 0x18067bb2f: mov rcx, rdi
    rcx = v7697;

    // 0x18067bb49: mov rdi, r15
    rdi = v7588;

    // 0x18067bb4c: xor rdi, rsi
    rdi = v7810;

    // 0x18067bb53: mov rcx, rdi
    rcx = v7832;

    // 0x18067bb5a: mov r9, rdi
    r9 = v7832;

    // 0x18067bb91: mov rbx, rdx
    rbx = v7912;

    // 0x18067bba2: mov rsi, r15
    rsi = v7588;

    // 0x18067bba5: xor rsi, rdx
    rsi = v7932;

    // 0x18067bbac: mov rcx, rsi
    rcx = v7943;

    // 0x18067bbb3: mov rdi, rsi
    rdi = v7943;

    // 0x18067bbc7: sub rdi, r8
    rdi = v7983;

    // 0x18067bbce: sub rdi, r10
    rdi = v7990;

    // 0x18067bbd1: mov rdx, r10
    rdx = v7797;

    // 0x18067bbe2: mov rsi, r14
    rsi = v7081;

    // 0x18067bbe5: xor rsi, rax
    rsi = t209;

    // 0x18067bbe8: imul rsi, rax
    rsi = t210;

    // 0x18067bbec: mov rcx, rsi
    rcx = v8041;

    // 0x18067bbef: shr rcx, 0x3c
    rcx = t211;

    // 0x18067bbf3: mov r9, rsi
    r9 = v8041;

    // 0x18067bbf6: shr r9, 0x20
    r9 = t212;

    // 0x18067bbfa: shr r9, cl
    r9 = t213;

    // 0x18067bc0a: xor r9, rsi
    r9 = t214;

    // 0x18067bc0d: imul r9, rax
    r9 = t215;

    // 0x18067bc1b: mov rdi, r14
    rdi = v7081;

    // 0x18067bc1e: xor rdi, rsi
    rdi = t216;

    // 0x18067bc21: imul rdi, rsi
    rdi = t217;

    // 0x18067bc25: mov rcx, rdi
    rcx = v8102;

    // 0x18067bc28: shr rcx, 0x3c
    rcx = t218;

    // 0x18067bc2c: mov rax, rdi
    rax = v8102;

    // 0x18067bc2f: shr rax, 0x20
    rax = t219;

    // 0x18067bc33: shr rax, cl
    rax = t220;

    // 0x18067bc36: xor rax, rdi
    rax = t221;

    // 0x18067bc39: imul rax, rsi
    rax = t222;

    // 0x18067bc3d: xor r9, rax
    r9 = t223;

    // 0x18067bc4a: mov rdi, r14
    rdi = v7081;

    // 0x18067bc4d: xor rdi, rsi
    rdi = t224;

    // 0x18067bc50: imul rdi, rsi
    rdi = t225;

    // 0x18067bc54: mov rcx, rdi
    rcx = v8160;

    // 0x18067bc57: shr rcx, 0x3c
    rcx = t226;

    // 0x18067bc5b: mov r10, rdi
    r10 = v8160;

    // 0x18067bc5e: shr r10, 0x20
    r10 = t227;

    // 0x18067bc62: shr r10, cl
    r10 = t228;

    // 0x18067bc6f: xor rcx, r9
    rcx = t229;

    // 0x18067bc72: xor r10, rdi
    r10 = t230;

    // 0x18067bc75: imul r10, rsi
    r10 = t231;

    // 0x18067bc79: xor r10, rax
    r10 = t232;

    // 0x18067bc86: xor rsi, r10
    rsi = t233;

    // 0x18067bc89: or rsi, rcx
    rsi = t234;

    // 0x18067bc96: mov r9, r14
    r9 = v7081;

    // 0x18067bc99: xor r9, rdi
    r9 = t235;

    // 0x18067bc9c: imul r9, rdi
    r9 = t236;

    // 0x18067bca0: mov rcx, r9
    rcx = v8243;

    // 0x18067bca3: shr rcx, 0x3c
    rcx = t237;

    // 0x18067bca7: mov r10, r9
    r10 = v8243;

    // 0x18067bcaa: shr r10, 0x20
    r10 = t238;

    // 0x18067bcae: shr r10, cl
    r10 = t239;

    // 0x18067bcb1: xor r10, r9
    r10 = t240;

    // 0x18067bcb4: imul r10, rdi
    r10 = t241;

    // 0x18067bcb8: xor r10, rax
    r10 = t242;

    // 0x18067bcc5: xor rcx, r10
    rcx = t243;

    // 0x18067bccc: mov r9, r13
    r9 = v6350;

    // 0x18067bcd9: add r15, r8
    r15 = v7535;

    // 0x18067bce6: sub r13, r15
    r13 = v8324;

    // 0x18067bcf7: or rcx, rsi
    rcx = t244;

    // 0x18067bcfa: sete r8b
    r8 = t245;

    // 0x18067bd08: mov r10, r14
    r10 = v7081;

    // 0x18067bd0b: xor r10, rsi
    r10 = t246;

    // 0x18067bd0e: imul r10, rsi
    r10 = t247;

    // 0x18067bd12: mov rcx, r10
    rcx = v8378;

    // 0x18067bd15: shr rcx, 0x3c
    rcx = t248;

    // 0x18067bd19: mov r12, r10
    r12 = v8378;

    // 0x18067bd1c: shr r12, 0x20
    r12 = t249;

    // 0x18067bd20: shr r12, cl
    r12 = t250;

    // 0x18067bd23: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6211;

    // 0x18067bd27: mov rdx, qword ptr [rcx]
    rdx = v5548;

    // 0x18067bd31: mov rdi, qword ptr [rcx + 0x50]
    rdi = v2234;

    // 0x18067bd3c: mov rdi, qword ptr [rcx + 0x78]
    rdi = v5637;

    // 0x18067bd44: mov rdi, qword ptr [rcx + 0x80]
    rdi = v5701;

    // 0x18067bd4f: mov rcx, qword ptr [rcx + 0x198]
    rcx = v6045;

    // 0x18067bd67: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6440;

    // 0x18067bd6b: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6511;

    // 0x18067bd76: xor r12, r10
    r12 = t251;

    // 0x18067bd79: imul r12, rsi
    r12 = t252;

    // 0x18067bd7d: xor r12, rax
    r12 = t253;

    // 0x18067bd84: mov rax, r12
    rax = v8509;

    // 0x18067bd87: sub rax, qword ptr [rbp - 0x60]
    rax = v8527;

    // 0x18067bd8b: sub rax, qword ptr [rbp - 0x68]
    rax = v8529;

    // 0x18067bd8f: sub rax, r11
    rax = v8537;

    // 0x18067bd92: sub rax, r13
    rax = v8545;

    // 0x18067bd9f: add rcx, rax
    rcx = t254;

    // 0x18067bda2: add r15, rdx
    r15 = v8409;

    // 0x18067bda5: add r15, r13
    r15 = v8571;

    // 0x18067bdac: mov r9, r8
    r9 = v8491;

    // 0x18067bdb3: add r15, rcx
    r15 = v8579;

    // 0x18067bdb6: mov eax, r14d
    rax = t255;

    // 0x18067bdb9: and eax, 0x48b5739
    rax = t256;

    // 0x18067bdbe: add eax, eax
    rax = t257;

    // 0x18067bdc6: lea ebx, [r14 + r10]
    rbx = t258;

    // 0x18067bdd0: and ebx, r8d
    rbx = t259;

    // 0x18067bdd3: neg eax
    rax = t260;

    // 0x18067bdd5: lea ecx, [r14 + rax]
    rcx = t261;

    // 0x18067bdd9: add ecx, 0x148b5739
    rcx = t262;

    // 0x18067bddf: and ecx, r8d
    rcx = t263;

    // 0x18067bde2: mov rsi, r14
    rsi = v7081;

    // 0x18067bde5: shr rsi, 0x1d
    rsi = t264;

    // 0x18067bde9: mov r11, r14
    r11 = v7081;

    // 0x18067bdec: shr r11, 0x1c
    r11 = t265;

    // 0x18067bdf0: and r11d, 0x16cf1cdd
    r11 = t266;

    // 0x18067bdfc: setb dl
    rdx = t267;

    // 0x18067be04: seta r13b
    r13 = t268;

    // 0x18067be08: add esi, edx
    rsi = t269;

    // 0x18067be0f: lea r10d, [rsi + rdi]
    r10 = t270;

    // 0x18067be13: mov eax, r10d
    rax = t270;

    // 0x18067be16: and eax, r8d
    rax = t271;

    // 0x18067be19: sub r10d, r11d
    r10 = t272;

    // 0x18067be1c: sub r10d, r13d
    r10 = t273;

    // 0x18067be1f: and r8d, r10d
    r8 = t274;

    // 0x18067be22: shl r10, 0x1d
    r10 = t275;

    // 0x18067be26: or rcx, r10
    rcx = t276;

    // 0x18067be29: mov r10, r14
    r10 = v7081;

    // 0x18067be2c: shr r10, 0x3a
    r10 = t277;

    // 0x18067be30: mov rbx, r14
    rbx = v7081;

    // 0x18067be33: shr rbx, 0x39
    rbx = t278;

    // 0x18067be37: and bl, 0x28
    rbx = t279;

    // 0x18067be3c: setb dil
    rdi = t280;

    // 0x18067be46: sete sil
    rsi = t281;

    // 0x18067be4a: and dl, sil
    rdx = t282;

    // 0x18067be4d: or dl, dil
    rdx = t283;

    // 0x18067be50: add r11d, r13d
    r11 = t284;

    // 0x18067be53: neg r11d
    r11 = t285;

    // 0x18067be5d: sete sil
    rsi = t286;

    // 0x18067be61: and r13b, sil
    r13 = t287;

    // 0x18067be67: seta al
    rax = t288;

    // 0x18067be74: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v6569;

    // 0x18067be7b: mov r8b, byte ptr [rbp - 2]
    r8 = t289;

    // 0x18067be83: or al, r13b
    rax = t290;

    // 0x18067be86: or al, bl
    rax = t291;

    // 0x18067be88: add dl, r10b
    rdx = t292;

    // 0x18067be95: and r8, rcx
    r8 = t293;

    // 0x18067be98: sub dl, al
    rdx = t294;

    // 0x18067be9a: add dl, 0x14
    rdx = t295;

    // 0x18067be9d: movzx eax, dl
    rax = t296;

    // 0x18067bea0: shl rax, 0x3a
    rax = t297;

    // 0x18067bea4: or r8, rax
    r8 = t298;

    // 0x18067bea7: mov rax, qword ptr [rbp - 0x50]
    rax = v7780;

    // 0x18067beab: or rax, qword ptr [rbp - 0x40]
    rax = v7348;

    // 0x18067beaf: mov rcx, rax
    rcx = v8979;

    // 0x18067beb2: mov r10, qword ptr [rbp - 0x48]
    r10 = v7061;

    // 0x18067beb6: or rcx, r10
    rcx = v8988;

    // 0x18067beb9: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7391;

    // 0x18067bebd: or rcx, rdx
    rcx = v8997;

    // 0x18067bec0: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7912;

    // 0x18067bec4: or rcx, rdi
    rcx = v9006;

    // 0x18067bec7: sub r14, r8
    r14 = t299;

    // 0x18067bed2: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6915;

    // 0x18067bed9: mov r11, qword ptr [rcx + rsi]
    r11 = v4554;

    // 0x18067bedd: mov r13, qword ptr [rbp - 0x70]
    r13 = v8334;

    // 0x18067bee1: or r13, r9
    r13 = v8591;

    // 0x18067bee4: sub r11, r8
    r11 = t300;

    // 0x18067bee7: sub r11, r14
    r11 = v9042;

    // 0x18067beea: add r14, r8
    r14 = v8970;

    // 0x18067bef1: add r11, r14
    r11 = v9058;

    // 0x18067bef4: or rax, rdx
    rax = v8997;

    // 0x18067bef7: or rax, r13
    rax = v9035;

    // 0x18067befa: mov rdx, r10
    rdx = v8988;

    // 0x18067befd: or rdx, rdi
    rdx = v9006;

    // 0x18067bf00: or rdx, rax
    rdx = v9085;

    // 0x18067bf03: mov rbx, qword ptr [rbp - 0x78]
    rbx = v8448;

    // 0x18067bf07: sub rbx, r8
    rbx = t301;

    // 0x18067bf0e: add rbx, r8
    rbx = v8970;

    // 0x18067bf11: mov r8, qword ptr [rbp - 0xa8]
    r8 = v7888;

    // 0x18067bf1f: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6477;

    // 0x18067bf2a: mov r12, qword ptr [rbp - 0x20]
    r12 = v6250;

    // 0x18067bf2e: mov r10, qword ptr [rbp - 0x80]
    r10 = v8435;

    // 0x18067bf32: sub r10, r12
    r10 = t302;

    // 0x18067bf39: add r10, r12
    r10 = v9145;

    // 0x18067bf3c: mov r9, qword ptr [rbp - 0x88]
    r9 = v8461;

    // 0x18067bf43: sub r12, r9
    r12 = t303;

    // 0x18067bf54: mov rax, qword ptr [rbp - 0xd0]
    rax = v6930;

    // 0x18067bf5f: mov r14, qword ptr [rax + r8]
    r14 = v4554;

    // 0x18067bf6d: lea rax, [r8 + r15 + 0x4943e]
    rax = t304;

    // 0x18067bf79: mov r15, qword ptr [rbp - 0x30]
    r15 = v6211;

    // 0x18067bf8f: setne bl
    rbx = t305;

    // 0x18067bf92: or bl, sil
    rbx = t305;

    // 0x18067bf95: and bl, cl
    rbx = t305;

    // 0x18067bf9a: or rcx, r13
    rcx = v9278;

    // 0x18067bf9d: imul rcx, r12
    rcx = v9171;

    // 0x18067bfa1: add rcx, r9
    rcx = t306;

    // 0x18067bfb8: mov r11, rdi
    r11 = v9139;

    // 0x18067bfbb: mov r9, qword ptr [rbp - 0xb0]
    r9 = v7588;

    // 0x18067bfe3: add rdx, rdi
    rdx = v9347;

    // 0x18067bff7: mov r9, qword ptr [rbp - 0x90]
    r9 = v8409;

    // 0x18067bffe: add rcx, r9
    rcx = t307;

    // 0x18067c001: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7348;

    // 0x18067c009: sub r14, rcx
    r14 = v9199;

    // 0x18067c016: add rdx, r14
    rdx = v9400;

    // 0x18067c023: add rsi, rcx
    rsi = v9410;

    // 0x18067c02a: add rsi, rdx
    rsi = v9412;

    // 0x18067c041: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v6945;

    // 0x18067c048: add rdx, r9
    rdx = t308;

    // 0x18067c04b: sub rcx, rdx
    rcx = t309;

    // 0x18067c04e: mov rsi, rdx
    rsi = v9454;

    // 0x18067c05b: add rdx, rcx
    rdx = t310;

    // 0x18067c068: add rcx, rsi
    rcx = t311;

    // 0x18067c06f: add rcx, rdx
    rcx = v9484;

    // 0x18067c083: add rcx, qword ptr [rbp - 0x18]
    rcx = t312;

    // 0x18067c08c: mov r11, qword ptr [rbp - 0xa0]
    r11 = v8422;

    // 0x18067c093: add r9, r11
    r9 = t313;

    // 0x18067c0a0: add rdx, r9
    rdx = t314;

    // 0x18067c0a3: add rdx, rcx
    rdx = v9541;

    // 0x18067c0ad: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7061;

    // 0x18067c0cd: add rdx, rcx
    rdx = v9580;

    // 0x18067c0d4: sub rcx, rdx
    rcx = v9576;

    // 0x18067c0d7: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7391;

    // 0x18067c0df: mov rax, qword ptr [rbp - 0x28]
    rax = v7912;

    // 0x18067c0e3: or rax, qword ptr [rbp - 0x50]
    rax = v7780;

    // 0x18067c0e7: sub rcx, rsi
    rcx = v9594;

    // 0x18067c0ea: mov r9, rsi
    r9 = v9604;

    // 0x18067c0f7: add rsi, rcx
    rsi = v9627;

    // 0x18067c0fe: sub rcx, rsi
    rcx = v9617;

    // 0x18067c10b: add rdi, rcx
    rdi = v9649;

    // 0x18067c112: add r8, r11
    r8 = v9529;

    // 0x18067c115: add r8, rdx
    r8 = v9663;

    // 0x18067c118: add r8, r9
    r8 = v9671;

    // 0x18067c11b: add r8, rsi
    r8 = v9679;

    // 0x18067c11e: add r8, rdi
    r8 = v9687;

    // 0x18067c12e: add rcx, qword ptr [rbp - 0x20]
    rcx = t315;

    // 0x18067c132: mov r12, r15
    r12 = v9216;

    // 0x18067c13c: pop rbp
    rbp = v6221;

    // 0x1803eb3b9: mov rsp, r12
    rsp = v9721;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9070;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5245;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9161;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9122;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5928;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9291;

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
    rax = v9355;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1800439dd: mov rsi, rdx
    rsi = v9765;

    // 0x1800439e0: mov rdi, rcx
    rdi = v9763;

    // 0x1800439ed: imul rdx, rax
    rdx = t316;

    // 0x1800439f1: mov r14, rdx
    r14 = v9889;

    // 0x1800439f4: shr r14, 0x20
    r14 = t317;

    // 0x1800439f8: mov rcx, rdx
    rcx = v9889;

    // 0x1800439fb: shr rcx, 0x3c
    rcx = t318;

    // 0x1800439ff: shr r14, cl
    r14 = t319;

    // 0x180043a02: xor r14, rdx
    r14 = t320;

    // 0x180043a05: imul r14, rax
    r14 = t321;

    // 0x180043a09: xor r14, rsi
    r14 = t322;

    // 0x180043a0c: lea rbx, [rdi + 0x28]
    rbx = t323;

    // 0x180043a1a: imul rax, r14
    rax = t324;

    // 0x180043a28: xor rcx, rsi
    rcx = t325;

    // 0x180043a2b: xor rcx, rax
    rcx = t326;

    // 0x180043a38: imul rax, r14
    rax = t327;

    // 0x180043a43: sub r8, rax
    r8 = t328;

    // 0x180043a46: mov rdx, rbx
    rdx = v9936;

    // 0x180043a49: call r8
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t329;
    *(uint8_t*)0x7fff001fee4e = t330;
    *(uint8_t*)0x7fff001fee4d = t331;
    *(uint8_t*)0x7fff001fee4c = t332;
    *(uint8_t*)0x7fff001fee4b = t333;
    *(uint8_t*)0x7fff001fee4a = t334;
    *(uint8_t*)0x7fff001fee49 = t335;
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
    *(uint8_t*)0x7fff001fee7f = t336;
    *(uint8_t*)0x7fff001fee7e = t337;
    *(uint8_t*)0x7fff001fee7d = t338;
    *(uint8_t*)0x7fff001fee7c = t339;
    *(uint8_t*)0x7fff001fee7b = t340;
    *(uint8_t*)0x7fff001fee7a = t341;
    *(uint8_t*)0x7fff001fee79 = t342;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t343;
    *(uint8_t*)0x7fff001fee26 = t344;
    *(uint8_t*)0x7fff001fee25 = t345;
    *(uint8_t*)0x7fff001fee24 = t346;
    *(uint8_t*)0x7fff001fee23 = t347;
    *(uint8_t*)0x7fff001fee22 = t348;
    *(uint8_t*)0x7fff001fee21 = t349;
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
    *(uint8_t*)0x7fff001feebf = t350;
    *(uint8_t*)0x7fff001feebe = t351;
    *(uint8_t*)0x7fff001feebd = t352;
    *(uint8_t*)0x7fff001feebc = t353;
    *(uint8_t*)0x7fff001feebb = t354;
    *(uint8_t*)0x7fff001feeba = t355;
    *(uint8_t*)0x7fff001feeb9 = t356;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t357;
    *(uint8_t*)0x7fff001feec6 = t358;
    *(uint8_t*)0x7fff001feec5 = t359;
    *(uint8_t*)0x7fff001feec4 = t360;
    *(uint8_t*)0x7fff001feec3 = t361;
    *(uint8_t*)0x7fff001feec2 = t362;
    *(uint8_t*)0x7fff001feec1 = t363;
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
    *(uint8_t*)0x7fff001feee7 = t364;
    *(uint8_t*)0x7fff001feee6 = t365;
    *(uint8_t*)0x7fff001feee5 = t366;
    *(uint8_t*)0x7fff001feee4 = t367;
    *(uint8_t*)0x7fff001feee3 = t368;
    *(uint8_t*)0x7fff001feee2 = t369;
    *(uint8_t*)0x7fff001feee1 = t370;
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
    *(uint8_t*)0x7fff001feeff = t371;
    *(uint8_t*)0x7fff001feefe = t372;
    *(uint8_t*)0x7fff001feefd = t373;
    *(uint8_t*)0x7fff001feefc = t374;
    *(uint8_t*)0x7fff001feefb = t375;
    *(uint8_t*)0x7fff001feefa = t376;
    *(uint8_t*)0x7fff001feef9 = t377;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t378;
    *(uint8_t*)0x7fff001fef0e = t379;
    *(uint8_t*)0x7fff001fef0d = t380;
    *(uint8_t*)0x7fff001fef0c = t381;
    *(uint8_t*)0x7fff001fef0b = t382;
    *(uint8_t*)0x7fff001fef0a = t383;
    *(uint8_t*)0x7fff001fef09 = t384;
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
    *(uint8_t*)0x7fff001fef37 = t385;
    *(uint8_t*)0x7fff001fef36 = t386;
    *(uint8_t*)0x7fff001fef35 = t387;
    *(uint8_t*)0x7fff001fef34 = t388;
    *(uint8_t*)0x7fff001fef33 = t389;
    *(uint8_t*)0x7fff001fef32 = t390;
    *(uint8_t*)0x7fff001fef31 = t391;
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
    *(uint8_t*)0x7fff001fef67 = t392;
    *(uint8_t*)0x7fff001fef66 = t393;
    *(uint8_t*)0x7fff001fef65 = t394;
    *(uint8_t*)0x7fff001fef64 = t395;
    *(uint8_t*)0x7fff001fef63 = t396;
    *(uint8_t*)0x7fff001fef62 = t397;
    *(uint8_t*)0x7fff001fef61 = t398;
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
    *(uint8_t*)0x7fff001fef7f = t399;
    *(uint8_t*)0x7fff001fef7e = t400;
    *(uint8_t*)0x7fff001fef7d = t401;
    *(uint8_t*)0x7fff001fef7c = t402;
    *(uint8_t*)0x7fff001fef7b = t403;
    *(uint8_t*)0x7fff001fef7a = t404;
    *(uint8_t*)0x7fff001fef79 = t405;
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
    *(uint8_t*)0x7fff001fefbf = t406;
    *(uint8_t*)0x7fff001fefbe = t407;
    *(uint8_t*)0x7fff001fefbd = t408;
    *(uint8_t*)0x7fff001fefbc = t409;
    *(uint8_t*)0x7fff001fefbb = t410;
    *(uint8_t*)0x7fff001fefba = t411;
    *(uint8_t*)0x7fff001fefb9 = t412;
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

    // 0x18039c2fd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1816ca168: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1816ca179: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1800de839: push rbp
    *(uint8_t*)0x7fff001fee37 = t406;
    *(uint8_t*)0x7fff001fee36 = t407;
    *(uint8_t*)0x7fff001fee35 = t408;
    *(uint8_t*)0x7fff001fee34 = t409;
    *(uint8_t*)0x7fff001fee33 = t410;
    *(uint8_t*)0x7fff001fee32 = t411;
    *(uint8_t*)0x7fff001fee31 = t412;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1800de848: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x1800de856: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t413;
    *(uint8_t*)0x7fff001fed9e = t414;
    *(uint8_t*)0x7fff001fed9d = t415;
    *(uint8_t*)0x7fff001fed9c = t416;
    *(uint8_t*)0x7fff001fed9b = t417;
    *(uint8_t*)0x7fff001fed9a = t418;
    *(uint8_t*)0x7fff001fed99 = t419;
    *(uint64_t*)0x7fff001fed98 = v2807;

    // 0x1800de884: cmp r10, rax
    *(bytes<0>*)<sym> = 0x27c70d8da3fc7207;

    // 0x1800de899: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x27c70d8da3fc7208;

    // 0x1800de8f4: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v2939;

    // 0x1800de8fb: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x1800de904: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v2974;

    // 0x1800de910: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t420;
    *(uint8_t*)0x7fff001fed8e = t421;
    *(uint8_t*)0x7fff001fed8d = t422;
    *(uint8_t*)0x7fff001fed8c = t423;
    *(uint8_t*)0x7fff001fed8b = t424;
    *(uint8_t*)0x7fff001fed8a = t425;
    *(uint8_t*)0x7fff001fed89 = t426;
    *(uint64_t*)0x7fff001fed88 = v2993;

    // 0x1800de91f: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t427;
    *(uint8_t*)0x7fff001fed86 = t428;
    *(uint8_t*)0x7fff001fed85 = t429;
    *(uint8_t*)0x7fff001fed84 = t430;
    *(uint8_t*)0x7fff001fed83 = t431;
    *(uint8_t*)0x7fff001fed82 = t432;
    *(uint8_t*)0x7fff001fed81 = t433;
    *(uint64_t*)0x7fff001fed80 = v3006;

    // 0x1800de92e: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3019;

    // 0x1800de93d: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t434;
    *(uint8_t*)0x7fff001fed6e = t435;
    *(uint8_t*)0x7fff001fed6d = t436;
    *(uint8_t*)0x7fff001fed6c = t437;
    *(uint8_t*)0x7fff001fed6b = t438;
    *(uint8_t*)0x7fff001fed6a = t439;
    *(uint8_t*)0x7fff001fed69 = t440;
    *(uint64_t*)0x7fff001fed68 = v3032;

    // 0x1800de956: mov qword ptr [rsi + rdx], rdi
    *(uint64_t*)0x7fff001fed58 = v2929;

    // 0x1800de984: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xf759c34f33552f4;

    // 0x1800de987: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2822;

    // 0x1800de99d: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t441;
    *(uint8_t*)0x7fff001fed76 = t442;
    *(uint8_t*)0x7fff001fed75 = t443;
    *(uint8_t*)0x7fff001fed74 = t444;
    *(uint8_t*)0x7fff001fed73 = t445;
    *(uint8_t*)0x7fff001fed72 = t446;
    *(uint8_t*)0x7fff001fed71 = t447;
    *(uint64_t*)0x7fff001fed70 = v2820;

    // 0x1800de9b4: mov dword ptr [rdi + rdx], r14d
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1800dea89: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t448;
    *(uint8_t*)0x7fff001fedb6 = t449;
    *(uint8_t*)0x7fff001fedb5 = t450;
    *(uint8_t*)0x7fff001fedb4 = t451;
    *(uint8_t*)0x7fff001fedb3 = t452;
    *(uint8_t*)0x7fff001fedb2 = t453;
    *(uint8_t*)0x7fff001fedb1 = t454;
    *(uint64_t*)0x7fff001fedb0 = v3322;

    // 0x1800deabf: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t455;
    *(uint8_t*)0x7fff001fed96 = t456;
    *(uint8_t*)0x7fff001fed95 = t457;
    *(uint8_t*)0x7fff001fed94 = t458;
    *(uint8_t*)0x7fff001fed93 = t459;
    *(uint8_t*)0x7fff001fed92 = t460;
    *(uint8_t*)0x7fff001fed91 = t461;
    *(uint64_t*)0x7fff001fed90 = v3465;

    // 0x1800deb18: cmp r11, rcx
    *(bytes<0>*)<sym> = t462;

    // 0x1800deb58: and r11d, r8d
    *(bytes<0>*)<sym> = t463;

    // 0x1800deb5e: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t464;
    *(uint8_t*)0x7fff001feda6 = t465;
    *(uint8_t*)0x7fff001feda5 = t466;
    *(uint8_t*)0x7fff001feda4 = t467;
    *(uint8_t*)0x7fff001feda3 = t468;
    *(uint8_t*)0x7fff001feda2 = t469;
    *(uint8_t*)0x7fff001feda1 = t470;
    *(uint64_t*)0x7fff001feda0 = v3635;

    // 0x1800debfc: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3818;

    // 0x1800dec43: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3912;

    // 0x1800dec78: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v3976;

    // 0x1800ded86: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x16845c710103c13a;

    // 0x1800dedbd: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v4364;

    // 0x1800dedcb: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v4395;

    // 0x1800deeae: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v4655;

    // 0x1800deecc: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4554;

    // 0x1800deeff: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x61790af2a56c519;

    // 0x1800def70: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4775;

    // 0x1800def77: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t471;
    *(uint8_t*)0x7fff001fee26 = t472;
    *(uint8_t*)0x7fff001fee25 = t473;
    *(uint8_t*)0x7fff001fee24 = t474;
    *(uint8_t*)0x7fff001fee23 = t475;
    *(uint8_t*)0x7fff001fee22 = t476;
    *(uint8_t*)0x7fff001fee21 = t477;
    *(uint64_t*)0x7fff001fee20 = v4917;

    // 0x1800def9e: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800defa5: cmp eax, esi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1800defcb: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800deff9: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v5144;

    // 0x1800df007: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5164;

    // 0x1800df041: mov esi, r8d
    *(bytes<0>*)<sym> = t478;

    // 0x1800df044: and esi, edi
    *(bytes<0>*)<sym> = t479;

    // 0x1800df04b: mov eax, r8d
    *(bytes<0>*)<sym> = t478;

    // 0x1800df04e: and eax, ecx
    *(bytes<0>*)<sym> = t480;

    // 0x1800df050: add eax, eax
    *(bytes<0>*)<sym> = t481;

    // 0x1800df052: add ecx, r8d
    *(bytes<0>*)<sym> = t482;

    // 0x1800df055: and ecx, edi
    *(bytes<0>*)<sym> = t483;

    // 0x1800df057: neg eax
    *(bytes<0>*)<sym> = t484;

    // 0x1800df059: lea edx, [r8 + rax]
    *(bytes<0>*)<sym> = t485;

    // 0x1800df05d: add edx, 0x29d393d
    *(bytes<0>*)<sym> = t486;

    // 0x1800df063: and edx, edi
    *(bytes<0>*)<sym> = t487;

    // 0x1800df06c: mov ebx, r15d
    *(bytes<0>*)<sym> = t488;

    // 0x1800df06f: and ebx, edi
    *(bytes<0>*)<sym> = t489;

    // 0x1800df07c: and r12d, 0x1ecc333a
    *(bytes<0>*)<sym> = t490;

    // 0x1800df085: cmp edx, ecx
    *(bytes<0>*)<sym> = t491;

    // 0x1800df08a: cmp ecx, esi
    *(bytes<0>*)<sym> = t492;

    // 0x1800df08c: adc r15d, 0x1f66199d
    *(bytes<0>*)<sym> = t493;

    // 0x1800df096: sub ecx, r12d
    *(bytes<0>*)<sym> = t494;

    // 0x1800df099: sub ecx, eax
    *(bytes<0>*)<sym> = t495;

    // 0x1800df0a4: and esi, edi
    *(bytes<0>*)<sym> = t496;

    // 0x1800df0a6: and r15d, edi
    *(bytes<0>*)<sym> = t497;

    // 0x1800df0b8: cmp esi, r15d
    *(bytes<0>*)<sym> = t498;

    // 0x1800df0be: or r12d, eax
    *(bytes<0>*)<sym> = t499;

    // 0x1800df0c1: neg r12d
    *(bytes<0>*)<sym> = t500;

    // 0x1800df0c4: test r12d, 0x1fffffff
    *(bytes<0>*)<sym> = t501;

    // 0x1800df0d7: cmp r15d, ebx
    *(bytes<0>*)<sym> = t502;

    // 0x1800df0de: mov qword ptr [r11], rcx
    *(uint8_t*)0x7fff001fee47 = t503;
    *(uint8_t*)0x7fff001fee46 = t504;
    *(uint8_t*)0x7fff001fee45 = t505;
    *(uint8_t*)0x7fff001fee44 = t506;
    *(uint8_t*)0x7fff001fee43 = t507;
    *(uint8_t*)0x7fff001fee42 = t508;
    *(uint8_t*)0x7fff001fee41 = t509;
    *(uint64_t*)0x7fff001fee40 = v5548;

    // 0x1800df0e5: mov qword ptr [r11 + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t510;
    *(uint8_t*)0x7fff001fee7e = t511;
    *(uint8_t*)0x7fff001fee7d = t512;
    *(uint8_t*)0x7fff001fee7c = t513;
    *(uint8_t*)0x7fff001fee7b = t514;
    *(uint8_t*)0x7fff001fee7a = t515;
    *(uint8_t*)0x7fff001fee79 = t516;
    *(uint64_t*)0x7fff001fee78 = v5245;

    // 0x1800df0fd: movzx eax, dil
    *(bytes<0>*)<sym> = t517;
    *(bytes<0>*)<sym> = t518;

    // 0x1800df119: mov qword ptr [r11 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t519;
    *(uint8_t*)0x7fff001feebe = t520;
    *(uint8_t*)0x7fff001feebd = t521;
    *(uint8_t*)0x7fff001feebc = t522;
    *(uint8_t*)0x7fff001feebb = t523;
    *(uint8_t*)0x7fff001feeba = t524;
    *(uint8_t*)0x7fff001feeb9 = t525;
    *(uint64_t*)0x7fff001feeb8 = v5637;

    // 0x1800df159: mov qword ptr [r11 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t526;
    *(uint8_t*)0x7fff001feec6 = t527;
    *(uint8_t*)0x7fff001feec5 = t528;
    *(uint8_t*)0x7fff001feec4 = t529;
    *(uint8_t*)0x7fff001feec3 = t530;
    *(uint8_t*)0x7fff001feec2 = t531;
    *(uint8_t*)0x7fff001feec1 = t532;
    *(uint64_t*)0x7fff001feec0 = v5701;

    // 0x1800df1cf: mov qword ptr [r11 + 0xc0], rsi
    *(uint8_t*)0x7fff001fef07 = t533;
    *(uint8_t*)0x7fff001fef06 = t534;
    *(uint8_t*)0x7fff001fef05 = t535;
    *(uint8_t*)0x7fff001fef04 = t536;
    *(uint8_t*)0x7fff001fef03 = t537;
    *(uint8_t*)0x7fff001fef02 = t538;
    *(uint8_t*)0x7fff001fef01 = t539;
    *(uint64_t*)0x7fff001fef00 = v5814;

    // 0x1800df22a: mov qword ptr [r11 + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = t540;
    *(uint8_t*)0x7fff001fef0e = t541;
    *(uint8_t*)0x7fff001fef0d = t542;
    *(uint8_t*)0x7fff001fef0c = t543;
    *(uint8_t*)0x7fff001fef0b = t544;
    *(uint8_t*)0x7fff001fef0a = t545;
    *(uint8_t*)0x7fff001fef09 = t546;
    *(uint64_t*)0x7fff001fef08 = v5928;

    // 0x1800df254: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t547;
    *(uint8_t*)0x7fff001fef66 = t548;
    *(uint8_t*)0x7fff001fef65 = t549;
    *(uint8_t*)0x7fff001fef64 = t550;
    *(uint8_t*)0x7fff001fef63 = t551;
    *(uint8_t*)0x7fff001fef62 = t552;
    *(uint8_t*)0x7fff001fef61 = t553;
    *(uint64_t*)0x7fff001fef60 = v5963;

    // 0x1800df27b: mov qword ptr [r11 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v5994;

    // 0x1800df2ae: mov qword ptr [r11 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t554;
    *(uint8_t*)0x7fff001fefde = t555;
    *(uint8_t*)0x7fff001fefdd = t556;
    *(uint8_t*)0x7fff001fefdc = t557;
    *(uint8_t*)0x7fff001fefdb = t558;
    *(uint8_t*)0x7fff001fefda = t559;
    *(uint8_t*)0x7fff001fefd9 = t560;
    *(uint64_t*)0x7fff001fefd8 = v6045;

    // 0x1800df2f9: mov qword ptr [r11 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6136;

    // 0x18067b5db: push rbp
    *(uint8_t*)0x7fff001fee37 = t561;
    *(uint8_t*)0x7fff001fee36 = t562;
    *(uint8_t*)0x7fff001fee35 = t563;
    *(uint8_t*)0x7fff001fee34 = t564;
    *(uint8_t*)0x7fff001fee33 = t565;
    *(uint8_t*)0x7fff001fee32 = t566;
    *(uint8_t*)0x7fff001fee31 = t567;
    *(uint64_t*)0x7fff001fee30 = v6221;

    // 0x18067b606: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v6211;

    // 0x18067b623: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xf2dfd2f5bf20d1fc;

    // 0x18067b65a: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x12c7acaf199c7416;

    // 0x18067b697: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t568;
    *(uint8_t*)0x7fff001fee16 = t569;
    *(uint8_t*)0x7fff001fee15 = t570;
    *(uint8_t*)0x7fff001fee14 = t571;
    *(uint8_t*)0x7fff001fee13 = t572;
    *(uint8_t*)0x7fff001fee12 = t573;
    *(uint8_t*)0x7fff001fee11 = t574;
    *(uint64_t*)0x7fff001fee10 = v6250;

    // 0x18067b6a1: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t575;
    *(uint8_t*)0x7fff001fee1e = t576;
    *(uint8_t*)0x7fff001fee1d = t577;
    *(uint8_t*)0x7fff001fee1c = t578;
    *(uint8_t*)0x7fff001fee1b = t579;
    *(uint8_t*)0x7fff001fee1a = t580;
    *(uint8_t*)0x7fff001fee19 = t581;
    *(uint64_t*)0x7fff001fee18 = v6440;

    // 0x18067b6e6: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6511;

    // 0x18067b711: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t582;
    *(uint8_t*)0x7fff001fed5e = t583;
    *(uint8_t*)0x7fff001fed5d = t584;
    *(uint8_t*)0x7fff001fed5c = t585;
    *(uint8_t*)0x7fff001fed5b = t586;
    *(uint8_t*)0x7fff001fed5a = t587;
    *(uint8_t*)0x7fff001fed59 = t588;
    *(uint64_t*)0x7fff001fed58 = v6569;

    // 0x18067b83c: mov byte ptr [rbp - 2], dil
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18067b844: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6915;

    // 0x18067b84f: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6930;

    // 0x18067b859: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x9;
    *(uint8_t*)0x7fff001fed56 = 0x73;
    *(uint8_t*)0x7fff001fed55 = 0x68;
    *(uint8_t*)0x7fff001fed54 = 0x30;
    *(uint8_t*)0x7fff001fed53 = 0x50;
    *(uint8_t*)0x7fff001fed52 = 0xb6;
    *(uint8_t*)0x7fff001fed51 = 0x8c;
    *(uint64_t*)0x7fff001fed50 = v6945;

    // 0x18067b8af: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xee370d8e797db1a0;

    // 0x18067b8bf: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7061;

    // 0x18067b9b4: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7348;

    // 0x18067b9d9: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7391;

    // 0x18067ba30: cmp r11, rax
    *(bytes<0>*)<sym> = 0x775b42bc22b1d137;

    // 0x18067ba33: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x18067ba41: cmp r11, rax
    *(bytes<0>*)<sym> = 0x775b42bc22b1d138;

    // 0x18067bae0: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xe5;
    *(uint8_t*)0x7fff001fed7e = 0x93;
    *(uint8_t*)0x7fff001fed7d = 0xa5;
    *(uint8_t*)0x7fff001fed7c = 0x77;
    *(uint8_t*)0x7fff001fed7b = 0xbc;
    *(uint8_t*)0x7fff001fed7a = 0x78;
    *(uint8_t*)0x7fff001fed79 = 0xcd;
    *(uint64_t*)0x7fff001fed78 = v7690;

    // 0x18067bafe: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x1b;
    *(uint8_t*)0x7fff001fed76 = 0x2b;
    *(uint8_t*)0x7fff001fed75 = 0xc;
    *(uint8_t*)0x7fff001fed74 = 0x33;
    *(uint8_t*)0x7fff001fed73 = 0xa7;
    *(uint8_t*)0x7fff001fed72 = 0x77;
    *(uint8_t*)0x7fff001fed71 = 0xa6;
    *(uint64_t*)0x7fff001fed70 = v7730;

    // 0x18067bb0b: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x6;
    *(uint8_t*)0x7fff001fed9e = 0x70;
    *(uint8_t*)0x7fff001fed9d = 0x7b;
    *(uint8_t*)0x7fff001fed9c = 0x8e;
    *(uint8_t*)0x7fff001fed9b = 0xa2;
    *(uint8_t*)0x7fff001fed9a = 0x58;
    *(uint8_t*)0x7fff001fed99 = 0xe4;
    *(uint64_t*)0x7fff001fed98 = v6477;

    // 0x18067bb24: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7780;

    // 0x18067bb42: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7588;

    // 0x18067bb7d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xbf;
    *(uint8_t*)0x7fff001fed8e = 0xad;
    *(uint8_t*)0x7fff001fed8d = 0x40;
    *(uint8_t*)0x7fff001fed8c = 0x2;
    *(uint8_t*)0x7fff001fed8b = 0x72;
    *(uint8_t*)0x7fff001fed8a = 0x17;
    *(uint8_t*)0x7fff001fed89 = 0x45;
    *(uint64_t*)0x7fff001fed88 = v7888;

    // 0x18067bb94: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7912;

    // 0x18067bbca: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7535;

    // 0x18067bbd4: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7797;

    // 0x18067bcec: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8334;

    // 0x18067bd2a: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t589;
    *(uint8_t*)0x7fff001feda6 = t590;
    *(uint8_t*)0x7fff001feda5 = t591;
    *(uint8_t*)0x7fff001feda4 = t592;
    *(uint8_t*)0x7fff001feda3 = t593;
    *(uint8_t*)0x7fff001feda2 = t594;
    *(uint8_t*)0x7fff001feda1 = t595;
    *(uint64_t*)0x7fff001feda0 = v8409;

    // 0x18067bd35: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x7f;
    *(uint8_t*)0x7fff001fed92 = 0xff;
    *(uint8_t*)0x7fff001fed91 = 0xb6;
    *(uint64_t*)0x7fff001fed90 = v8422;

    // 0x18067bd40: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t596;
    *(uint8_t*)0x7fff001fedb6 = t597;
    *(uint8_t*)0x7fff001fedb5 = t598;
    *(uint8_t*)0x7fff001fedb4 = t599;
    *(uint8_t*)0x7fff001fedb3 = t600;
    *(uint8_t*)0x7fff001fedb2 = t601;
    *(uint8_t*)0x7fff001fedb1 = t602;
    *(uint64_t*)0x7fff001fedb0 = v8435;

    // 0x18067bd4b: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t603;
    *(uint8_t*)0x7fff001fedbe = t604;
    *(uint8_t*)0x7fff001fedbd = t605;
    *(uint8_t*)0x7fff001fedbc = t606;
    *(uint8_t*)0x7fff001fedbb = t607;
    *(uint8_t*)0x7fff001fedba = t608;
    *(uint8_t*)0x7fff001fedb9 = t609;
    *(uint64_t*)0x7fff001fedb8 = v8448;

    // 0x18067bd56: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t610;
    *(uint8_t*)0x7fff001fedae = t611;
    *(uint8_t*)0x7fff001fedad = t612;
    *(uint8_t*)0x7fff001fedac = t613;
    *(uint8_t*)0x7fff001fedab = t614;
    *(uint8_t*)0x7fff001fedaa = t615;
    *(uint8_t*)0x7fff001feda9 = t616;
    *(uint64_t*)0x7fff001feda8 = v8461;

    // 0x18067bd6f: mov qword ptr [rcx + rdi], rbx
    *(uint8_t*)0x2bf = 0x0;
    *(uint8_t*)0x2be = 0x0;
    *(uint8_t*)0x2bd = 0x0;
    *(uint8_t*)0x2bc = 0x0;
    *(uint8_t*)0x2bb = 0x0;
    *(uint8_t*)0x2ba = 0x0;
    *(uint8_t*)0x2b9 = 0x0;
    *(uint64_t*)0x2b8 = v8478;

    // 0x18067bd80: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t617;
    *(uint8_t*)0x7fff001fee1e = t618;
    *(uint8_t*)0x7fff001fee1d = t619;
    *(uint8_t*)0x7fff001fee1c = t620;
    *(uint8_t*)0x7fff001fee1b = t621;
    *(uint8_t*)0x7fff001fee1a = t622;
    *(uint8_t*)0x7fff001fee19 = t623;
    *(uint64_t*)0x7fff001fee18 = v8509;

    // 0x18067bdaf: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8491;

    // 0x18067bdb6: mov eax, r14d
    *(bytes<0>*)<sym> = t624;

    // 0x18067bdb9: and eax, 0x48b5739
    *(bytes<0>*)<sym> = t625;

    // 0x18067bdbe: add eax, eax
    *(bytes<0>*)<sym> = t626;

    // 0x18067bdc6: lea ebx, [r14 + r10]
    *(bytes<0>*)<sym> = t627;

    // 0x18067bdd0: and ebx, r8d
    *(bytes<0>*)<sym> = t628;

    // 0x18067bdd3: neg eax
    *(bytes<0>*)<sym> = t629;

    // 0x18067bdd5: lea ecx, [r14 + rax]
    *(bytes<0>*)<sym> = t630;

    // 0x18067bdd9: add ecx, 0x148b5739
    *(bytes<0>*)<sym> = t631;

    // 0x18067bddf: and ecx, r8d
    *(bytes<0>*)<sym> = t632;

    // 0x18067bdf0: and r11d, 0x16cf1cdd
    *(bytes<0>*)<sym> = t633;

    // 0x18067bdf9: cmp ebx, r10d
    *(bytes<0>*)<sym> = t634;

    // 0x18067be02: cmp ecx, ebx
    *(bytes<0>*)<sym> = t635;

    // 0x18067be08: add esi, edx
    *(bytes<0>*)<sym> = t636;

    // 0x18067be0f: lea r10d, [rsi + rdi]
    *(bytes<0>*)<sym> = t637;

    // 0x18067be16: and eax, r8d
    *(bytes<0>*)<sym> = t638;

    // 0x18067be19: sub r10d, r11d
    *(bytes<0>*)<sym> = t639;

    // 0x18067be1c: sub r10d, r13d
    *(bytes<0>*)<sym> = t640;

    // 0x18067be1f: and r8d, r10d
    *(bytes<0>*)<sym> = t641;

    // 0x18067be3a: cmp eax, edi
    *(bytes<0>*)<sym> = t642;

    // 0x18067be40: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t643;

    // 0x18067be50: add r11d, r13d
    *(bytes<0>*)<sym> = t644;

    // 0x18067be53: neg r11d
    *(bytes<0>*)<sym> = t645;

    // 0x18067be56: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = t646;

    // 0x18067be64: cmp r8d, eax
    *(bytes<0>*)<sym> = t647;

    // 0x18067be7f: mov byte ptr [rsi + rdi], r8b
    *(uint8_t*)0x2c4 = 0x0;

    // 0x18067be9d: movzx eax, dl
    *(bytes<0>*)<sym> = t648;
    *(bytes<0>*)<sym> = t649;

    // 0x18067bf75: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t650;
    *(uint8_t*)0x7fff001fee16 = t651;
    *(uint8_t*)0x7fff001fee15 = t652;
    *(uint8_t*)0x7fff001fee14 = t653;
    *(uint8_t*)0x7fff001fee13 = t654;
    *(uint8_t*)0x7fff001fee12 = t655;
    *(uint8_t*)0x7fff001fee11 = t656;
    *(uint64_t*)0x7fff001fee10 = v9203;

    // 0x18067bf7d: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = t650;
    *(uint8_t*)0x7fff001fee46 = t651;
    *(uint8_t*)0x7fff001fee45 = t652;
    *(uint8_t*)0x7fff001fee44 = t653;
    *(uint8_t*)0x7fff001fee43 = t654;
    *(uint8_t*)0x7fff001fee42 = t655;
    *(uint8_t*)0x7fff001fee41 = t656;
    *(uint64_t*)0x7fff001fee40 = v9203;

    // 0x18067bf80: mov qword ptr [r15 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t657;
    *(uint8_t*)0x7fff001fee4e = t658;
    *(uint8_t*)0x7fff001fee4d = t659;
    *(uint8_t*)0x7fff001fee4c = t660;
    *(uint8_t*)0x7fff001fee4b = t661;
    *(uint8_t*)0x7fff001fee4a = t662;
    *(uint8_t*)0x7fff001fee49 = t663;
    *(uint64_t*)0x7fff001fee48 = v9070;

    // 0x18067bf84: mov qword ptr [r15 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t664;
    *(uint8_t*)0x7fff001feebe = t665;
    *(uint8_t*)0x7fff001feebd = t666;
    *(uint8_t*)0x7fff001feebc = t667;
    *(uint8_t*)0x7fff001feebb = t668;
    *(uint8_t*)0x7fff001feeba = t669;
    *(uint8_t*)0x7fff001feeb9 = t670;
    *(uint64_t*)0x7fff001feeb8 = v9161;

    // 0x18067bf88: mov qword ptr [r15 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t671;
    *(uint8_t*)0x7fff001feec6 = t672;
    *(uint8_t*)0x7fff001feec5 = t673;
    *(uint8_t*)0x7fff001feec4 = t674;
    *(uint8_t*)0x7fff001feec3 = t675;
    *(uint8_t*)0x7fff001feec2 = t676;
    *(uint8_t*)0x7fff001feec1 = t677;
    *(uint64_t*)0x7fff001feec0 = v9122;

    // 0x18067bfa4: mov qword ptr [r15 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t678;
    *(uint8_t*)0x7fff001fef66 = t679;
    *(uint8_t*)0x7fff001fef65 = t680;
    *(uint8_t*)0x7fff001fef64 = t681;
    *(uint8_t*)0x7fff001fef63 = t682;
    *(uint8_t*)0x7fff001fef62 = t683;
    *(uint8_t*)0x7fff001fef61 = t684;
    *(uint64_t*)0x7fff001fef60 = v9291;

    // 0x18067bfe6: mov qword ptr [r15 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x51;
    *(uint8_t*)0x7fff001fefb6 = 0x6c;
    *(uint8_t*)0x7fff001fefb5 = 0xf1;
    *(uint8_t*)0x7fff001fefb4 = 0xcd;
    *(uint8_t*)0x7fff001fefb3 = 0xd4;
    *(uint8_t*)0x7fff001fefb2 = 0x8b;
    *(uint8_t*)0x7fff001fefb1 = 0x57;
    *(uint64_t*)0x7fff001fefb0 = v9355;

    // 0x18067c02d: mov qword ptr [r15 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v9424;

    // 0x18067c072: mov qword ptr [r15 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t685;
    *(uint8_t*)0x7fff001fefe6 = t686;
    *(uint8_t*)0x7fff001fefe5 = t687;
    *(uint8_t*)0x7fff001fefe4 = t688;
    *(uint8_t*)0x7fff001fefe3 = t689;
    *(uint8_t*)0x7fff001fefe2 = t690;
    *(uint8_t*)0x7fff001fefe1 = t691;
    *(uint64_t*)0x7fff001fefe0 = v9496;

    // 0x18067c0a6: mov qword ptr [r15 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t692;
    *(uint8_t*)0x7fff001fefee = t693;
    *(uint8_t*)0x7fff001fefed = t694;
    *(uint8_t*)0x7fff001fefec = t695;
    *(uint8_t*)0x7fff001fefeb = t696;
    *(uint8_t*)0x7fff001fefea = t697;
    *(uint8_t*)0x7fff001fefe9 = t698;
    *(uint64_t*)0x7fff001fefe8 = v9549;

    // 0x1803eb3bc: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xb3;
    *(uint64_t*)0x7fff001fee38 = 0x1803eb3c1;

    // 0x1803eb3c9: call 0x1800439d4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xb3;
    *(uint64_t*)0x7fff001feff8 = 0x1803eb3ce;

    // 0x1800439d4: push r14
    *(uint8_t*)0x7fff001feff7 = t699;
    *(uint8_t*)0x7fff001feff6 = t700;
    *(uint8_t*)0x7fff001feff5 = t701;
    *(uint8_t*)0x7fff001feff4 = t702;
    *(uint8_t*)0x7fff001feff3 = t703;
    *(uint8_t*)0x7fff001feff2 = t704;
    *(uint8_t*)0x7fff001feff1 = t705;
    *(uint64_t*)0x7fff001feff0 = v9775;

    // 0x1800439d6: push rsi
    *(uint8_t*)0x7fff001fefef = t706;
    *(uint8_t*)0x7fff001fefee = t707;
    *(uint8_t*)0x7fff001fefed = t708;
    *(uint8_t*)0x7fff001fefec = t709;
    *(uint8_t*)0x7fff001fefeb = t710;
    *(uint8_t*)0x7fff001fefea = t711;
    *(uint8_t*)0x7fff001fefe9 = t712;
    *(uint64_t*)0x7fff001fefe8 = v9791;

    // 0x1800439d7: push rdi
    *(uint8_t*)0x7fff001fefe7 = t713;
    *(uint8_t*)0x7fff001fefe6 = t714;
    *(uint8_t*)0x7fff001fefe5 = t715;
    *(uint8_t*)0x7fff001fefe4 = t716;
    *(uint8_t*)0x7fff001fefe3 = t717;
    *(uint8_t*)0x7fff001fefe2 = t718;
    *(uint8_t*)0x7fff001fefe1 = t719;
    *(uint64_t*)0x7fff001fefe0 = v9749;

    // 0x1800439d8: push rbx
    *(uint8_t*)0x7fff001fefdf = t720;
    *(uint8_t*)0x7fff001fefde = t721;
    *(uint8_t*)0x7fff001fefdd = t722;
    *(uint8_t*)0x7fff001fefdc = t723;
    *(uint8_t*)0x7fff001fefdb = t724;
    *(uint8_t*)0x7fff001fefda = t725;
    *(uint8_t*)0x7fff001fefd9 = t726;
    *(uint64_t*)0x7fff001fefd8 = v9783;

    // 0x180043a49: call r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x4;
    *(uint8_t*)0x7fff001fefa9 = 0x3a;
    *(uint64_t*)0x7fff001fefa8 = 0x180043a4c;

    // 0x7606afc82b1d12df: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t727;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t727;

    // 0x7606afc82b1d12e1: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t728;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t728;

    // 0x7606afc82b1d12e3: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t729;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t729;

    // 0x7606afc82b1d12e5: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t730;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t730;

    // 0x7606afc82b1d12e7: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t731;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t731;

    // 0x7606afc82b1d12e9: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t732;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t732;

    // 0x7606afc82b1d12eb: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t733;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t733;

    // 0x7606afc82b1d12ed: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t734;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t734;

    // 0x7606afc82b1d12ef: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t735;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t735;

    // 0x7606afc82b1d12f1: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t736;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t736;

    // 0x7606afc82b1d12f3: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t737;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t737;

    // 0x7606afc82b1d12f5: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t738;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t738;

    // 0x7606afc82b1d12f7: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t739;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t739;

    // 0x7606afc82b1d12f9: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t740;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t740;

    // 0x7606afc82b1d12fb: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t741;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t741;

    // 0x7606afc82b1d12fd: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t742;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t742;

    // 0x7606afc82b1d12ff: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t743;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t743;

    // 0x7606afc82b1d1301: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t744;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t744;

    // 0x7606afc82b1d1303: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t745;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t745;

    // 0x7606afc82b1d1305: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t746;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t746;

    // 0x7606afc82b1d1307: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t747;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t747;

    // 0x7606afc82b1d1309: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t748;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t748;

    // 0x7606afc82b1d130b: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t749;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t749;

    // 0x7606afc82b1d130d: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t750;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t750;

    // 0x7606afc82b1d130f: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t751;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t751;

    // 0x7606afc82b1d1311: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t752;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t752;

    // 0x7606afc82b1d1313: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t753;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t753;

    // 0x7606afc82b1d1315: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t754;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t754;

    // 0x7606afc82b1d1317: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t755;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t755;

    // 0x7606afc82b1d1319: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t756;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t756;

    // 0x7606afc82b1d131b: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t757;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t757;

    // 0x7606afc82b1d131d: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t758;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t758;

    // 0x7606afc82b1d131f: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t759;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t759;

    // 0x7606afc82b1d1321: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t760;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t760;

    // 0x7606afc82b1d1323: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t761;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t761;

    // 0x7606afc82b1d1325: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t762;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t762;

    // 0x7606afc82b1d1327: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t763;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t763;

    // 0x7606afc82b1d1329: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t764;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t764;

    // 0x7606afc82b1d132b: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t765;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t765;

    // 0x7606afc82b1d132d: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t766;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t766;

    // 0x7606afc82b1d132f: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t767;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t767;

    // 0x7606afc82b1d1331: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t768;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t768;

    // 0x7606afc82b1d1333: add byte ptr [rax], al
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t769;
    *(uint8_t*)0x3ecaf5aa1302f4e8 = t769;
```
