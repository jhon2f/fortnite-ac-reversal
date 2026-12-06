# Devirtualized pseudocode — chain bdll_1803f0f82

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f0f82` |
| seed | `0x536e9d5109c045f1` |
| insns_emulated | `4000` |
| expected_insns | `2967` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x910e2cf873b0d8dc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2601 |
| raw mem_writes | 4987 |
| stmts after lifting | 5830 |
| constant-only writes before fold | 3371 |
| constant-only writes after fold  | 3371 |
| byte-stores coalesced | 310 |
| stmts killed by DCE | 2276 |
| CSE duplicate RHS avoided | 194 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.39 |

## Final register state (meta.final_regs)

```
   rax = 0x910e2cf873b0d1ae
   rcx = 0x0
   rdx = 0x7fff001fefc6
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0x910e2cf873b0d8de
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = (v3407 - v2805)
    t3 = zext<?>(v3436)
    t4 = zext<?>(v3439)
    t5 = zext<?>(v3454)
    t6 = zext<?>(v3457)
    t7 = (v3465 >> 0x1b)
    t8 = zext<?>(v3474)
    t9 = zext<?>(v3479)
   t10 = concat(0x0, ((v3505 == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v3513)
   t12 = (v3535 << 0x1b)
   t13 = (v3458 | v3537)
   t14 = (v3551 >> 0x36)
   t15 = concat(0x0, ((v3583 == 1) ? 0x1 : 0x0))
   t16 = zext<?>(v3587)
   t17 = zext<?>(v3595)
   t18 = (v3596 << 0x36)
   t19 = (v3544 & v3622)
   t20 = (v3624 | v3615)
   t21 = (v3649 - v3631)
   t22 = zext<?>(v3709)
   t23 = zext<?>(v3712)
   t24 = zext<?>(v3728)
   t25 = zext<?>(v3731)
   t26 = (v3732 << 0x1b)
   t27 = (v3713 | v3742)
   t28 = zext<?>(v3756)
   t29 = zext<?>(v3772)
   t30 = concat(extract<63:16>(v3773), (extract<15:0>(v3564) + zext<?>(v3766)))
   t31 = zext<?>(v3784)
   t32 = (v3785 << 0x36)
   t33 = (v3749 & v3622)
   t34 = (v3794 | v3787)
   t35 = (v3872 - v3801)
   t36 = zext<?>(v4558)
   t37 = zext<?>(v4563)
   t38 = zext<?>(v4583)
   t39 = (v4584 << 0x1b)
   t40 = (v4579 | v4594)
   t41 = zext<?>(v4608)
   t42 = concat(extract<63:16>(v4630), (extract<15:0>(v4630) + zext<?>(v4618)))
   t43 = zext<?>(v4641)
   t44 = (v4642 << 0x36)
   t45 = (v4601 & v4651)
   t46 = (v4653 | v4644)
   t47 = zext<?>(v4680)
   t48 = zext<?>(v4683)
   t49 = zext<?>(v4693)
   t50 = zext<?>(v4701)
   t51 = zext<?>(v4728)
   t52 = zext<?>(v4736)
   t53 = zext<?>(v4739)
   t54 = zext<?>(v4747)
   t55 = zext<?>(v4762)
   t56 = zext<?>(v4778)
   t57 = zext<?>(v4786)
   t58 = zext<?>(v4798)
   t59 = zext<?>(v4809)
   t60 = (v4860 - v4660)
   t61 = zext<?>(v4898)
   t62 = zext<?>(v4915)
   t63 = zext<?>(v4925)
   t64 = zext<?>(v4935)
   t65 = zext<?>(v4943)
   t66 = zext<?>(v4952)
   t67 = zext<?>(v4961)
   t68 = zext<?>(v4970)
   t69 = zext<?>(v4979)
   t70 = zext<?>(v4982)
   t71 = zext<?>(v4990)
   t72 = zext<?>(v4998)
   t73 = zext<?>(v5048)
   t74 = concat(0x0, (((~(v5089) & ~(v5093)) == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v5114)
   t76 = zext<?>(v5125)
   t77 = zext<?>(v5160)
   t78 = concat(extract<63:16>(v5183), (extract<15:0>(v5114) + zext<?>(v5177)))
   t79 = zext<?>(v5193)
   t80 = zext<?>(v5201)
   t81 = zext<?>(v5204)
   t82 = concat(0x0, (((~(v5221) & ~(v5225)) == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v5229)
   t84 = zext<?>(v5240)
   t85 = zext<?>(v5249)
   t86 = zext<?>(v5260)
   t87 = zext<?>(v5268)
   t88 = zext<?>(v5285)
   t89 = zext<?>(v5300)
   t90 = concat(0x0, (((~(v5333) & ~(v5337)) == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v5341)
   t92 = concat(0x0, ((v5355 == 1) ? 0x1 : 0x0))
   t93 = concat(0x0, ((((~(v5089) & ~(v5093)) == 1) ? 0x1 : 0x0) & ((v5355 == 1) ? 0x1 : 0x0)))
   t94 = concat(0x0, (((((~(v5089) & ~(v5093)) == 1) ? 0x1 : 0x0) & ((v5355 == 1) ? 0x1 : 0x0)) | (((~(v5333) & ~(v5337)) == 1) ? 0x1 : 0x0)))
   t95 = zext<?>(v5377)
   t96 = zext<?>(v5387)
   t97 = zext<?>(v5397)
   t98 = (v5405 >> 0x1c)
   t99 = zext<?>(v5414)
  t100 = zext<?>(v5433)
  t101 = zext<?>(v5438)
  t102 = concat(0x0, (((~(v5454) & ~(v5458)) == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v5464)
  t104 = zext<?>(v5467)
  t105 = zext<?>(v5470)
  t106 = zext<?>(v5479)
  t107 = zext<?>(v5488)
  t108 = zext<?>(v5505)
  t109 = zext<?>(v5527)
  t110 = zext<?>(v5535)
  t111 = concat(extract<63:8>(v5528), (extract<7:0>(v5527) | extract<7:0>((v5506 * 0x8))))
  t112 = concat(extract<63:8>(v5528), 0x0)
  t113 = zext<?>(v5563)
  t114 = concat(extract<63:8>(v5378), (extract<7:0>(v5377) | extract<7:0>((v5514 * 0x4))))
  t115 = concat(extract<63:8>(v5378), ((extract<7:0>(v5377) | extract<7:0>((v5514 * 0x4))) + (((((~(v5089) & ~(v5093)) == 1) ? 0x1 : 0x0) & ((v5355 == 1) ? 0x1 : 0x0)) | (((~(v5333) & ~(v5337)) == 1) ? 0x1 : 0x0))))
  t116 = zext<?>(v5658)
  t117 = zext<?>(v5666)
  t118 = concat(extract<63:8>(v5659), (extract<7:0>(v5658) | extract<7:0>((v5648 + v5648))))
  t119 = concat(extract<63:8>(v5659), ((extract<7:0>(v5658) | extract<7:0>((v5648 + v5648))) & 0x8e))
  t120 = concat(0xa7c2ad7362c70e, (((~(v5704) & ~(v5708)) == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v5712)
  t122 = zext<?>(v5721)
  t123 = concat(extract<63:8>(v5450), ((v5735 == 1) ? 0x1 : 0x0))
  t124 = concat(0x0, ((((~(v5221) & ~(v5225)) == 1) ? 0x1 : 0x0) & ((v5735 == 1) ? 0x1 : 0x0)))
  t125 = concat(0x0, (((((~(v5221) & ~(v5225)) == 1) ? 0x1 : 0x0) & ((v5735 == 1) ? 0x1 : 0x0)) | (((~(v5704) & ~(v5708)) == 1) ? 0x1 : 0x0)))
  t126 = concat(0x0, ((((((~(v5221) & ~(v5225)) == 1) ? 0x1 : 0x0) & ((v5735 == 1) ? 0x1 : 0x0)) | (((~(v5704) & ~(v5708)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v5658) | extract<7:0>((v5648 + v5648))) & 0x8e)))
  t127 = concat(extract<63:8>(v5378), (((extract<7:0>(v5377) | extract<7:0>((v5514 * 0x4))) + (((((~(v5089) & ~(v5093)) == 1) ? 0x1 : 0x0) & ((v5355 == 1) ? 0x1 : 0x0)) | (((~(v5333) & ~(v5337)) == 1) ? 0x1 : 0x0))) + zext<?>(v5763)))
  t128 = concat(extract<63:8>(v5378), ((((extract<7:0>(v5377) | extract<7:0>((v5514 * 0x4))) + (((((~(v5089) & ~(v5093)) == 1) ? 0x1 : 0x0) & ((v5355 == 1) ? 0x1 : 0x0)) | (((~(v5333) & ~(v5337)) == 1) ? 0x1 : 0x0))) + zext<?>(v5763)) - ((((((~(v5221) & ~(v5225)) == 1) ? 0x1 : 0x0) & ((v5735 == 1) ? 0x1 : 0x0)) | (((~(v5704) & ~(v5708)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v5658) | extract<7:0>((v5648 + v5648))) & 0x8e))))
  t129 = concat(extract<63:8>(v5378), (((((extract<7:0>(v5377) | extract<7:0>((v5514 * 0x4))) + (((((~(v5089) & ~(v5093)) == 1) ? 0x1 : 0x0) & ((v5355 == 1) ? 0x1 : 0x0)) | (((~(v5333) & ~(v5337)) == 1) ? 0x1 : 0x0))) + zext<?>(v5763)) - ((((((~(v5221) & ~(v5225)) == 1) ? 0x1 : 0x0) & ((v5735 == 1) ? 0x1 : 0x0)) | (((~(v5704) & ~(v5708)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v5658) | extract<7:0>((v5648 + v5648))) & 0x8e))) + 0x90))
  t130 = zext<?>(v5806)
  t131 = zext<?>(v5809)
  t132 = zext<?>(v5821)
  t133 = zext<?>(v5829)
  t134 = zext<?>(v5846)
  t135 = zext<?>(v5851)
  t136 = concat(0x0, ((v5868 == 1) ? 0x1 : 0x0))
  t137 = zext<?>(v5880)
  t138 = (v5889 << 0x1b)
  t139 = (v5874 | v5891)
  t140 = concat(0x0, ((v5917 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v5921)
  t142 = zext<?>(v5929)
  t143 = (v5930 << 0x36)
  t144 = (v5898 & v5945)
  t145 = (v5947 | v5938)
  t146 = (v6016 - v5961)
  t147 = zext<?>(v6661)
  t148 = zext<?>(v6666)
  t149 = concat(0x0, ((v6683 == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v6695)
  t151 = (v6704 << 0x1b)
  t152 = (v6689 | v6706)
  t153 = concat(0x0, ((v6732 == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v6736)
  t155 = zext<?>(v6744)
  t156 = (v6745 << 0x36)
  t157 = (v6713 & v6760)
  t158 = (v6762 | v6753)
  t159 = (v6941 - v6769)
  t160 = zext<?>(v7877)
  t161 = zext<?>(v7882)
  t162 = concat(0x0, ((v7899 == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v7909)
  t164 = (v7918 << 0x1b)
  t165 = (v7883 | v7920)
  t166 = concat(0x0, ((v7946 == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v7950)
  t168 = zext<?>(v7958)
  t169 = (v7959 << 0x36)
  t170 = (v7927 & v7974)
  t171 = (v7976 | v7967)
  t172 = (v8001 - v7983)
  t173 = (v8062 ^ v8058)
  t174 = (v8064 * v8058)
  t175 = (v8075 >> 0x3c)
  t176 = (v8084 >> 0x20)
  t177 = (v8086 >> (zext<64>(extract<7:0>(v8077)) & 0x3f))
  t178 = (v8102 ^ v8100)
  t179 = (v8106 * v8100)
  t180 = (v8117 >> 0x3c)
  t181 = (v8126 >> 0x20)
  t182 = (v8128 >> (zext<64>(extract<7:0>(v8119)) & 0x3f))
  t183 = (v8093 ^ v8071)
  t184 = (v8142 * v8058)
  t185 = (v8135 ^ v8113)
  t186 = (v8153 * v8100)
  t187 = (v8160 ^ v8149)
  t188 = (v8171 + v8164)
  t189 = (v8183 ^ v8181)
  t190 = (v8185 * v8181)
  t191 = (v8196 >> 0x3c)
  t192 = (v8205 >> 0x20)
  t193 = (v8207 >> (zext<64>(extract<7:0>(v8198)) & 0x3f))
  t194 = (v8214 ^ v8192)
  t195 = (v8221 * v8181)
  t196 = (v8228 ^ v8149)
  t197 = (v8239 ^ v8232)
  t198 = (v8250 ^ v8248)
  t199 = (v8252 * v8248)
  t200 = (v8263 >> 0x3c)
  t201 = (v8272 >> 0x20)
  t202 = (v8274 >> (zext<64>(extract<7:0>(v8265)) & 0x3f))
  t203 = (v8281 ^ v8259)
  t204 = (v8288 * v8248)
  t205 = (v8295 ^ v8149)
  t206 = (v8306 ^ v8299)
  t207 = (v8308 | v8241)
  t208 = concat(0x0, ((v8327 == 1) ? 0x1 : 0x0))
  t209 = (v8333 ^ v8331)
  t210 = (v8335 * v8331)
  t211 = (v8346 >> 0x3c)
  t212 = (v8355 >> 0x20)
  t213 = (v8357 >> (zext<64>(extract<7:0>(v8348)) & 0x3f))
  t214 = (v8364 ^ v8342)
  t215 = (v8371 * v8331)
  t216 = (v8378 ^ v8149)
  t217 = concat(0x0, ((v8404 == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v8408)
  t219 = (v8409 * v8173)
  t220 = (v8597 - v8416)
  t221 = (v8607 + v8416)
  t222 = -(v8416)
  t223 = (v8599 + 0x67aed)
  t224 = (v8628 - v8655)
  t225 = (v9301 + v9291)
  t226 = (v9366 + v9358)
  t227 = (v9358 + v9798)
  t228 = (v9837 + v9829)
  t229 = (v9878 ^ v9874)
  t230 = (v9880 * v9874)
  t231 = (v9891 >> 0x3c)
  t232 = (v9900 >> 0x20)
  t233 = (v9902 >> (zext<64>(extract<7:0>(v9893)) & 0x3f))
  t234 = (v9916 + v9866)
  t235 = (v9909 ^ v9887)
  t236 = (v9926 * v9874)
  t237 = (v9939 ^ v9937)
  t238 = (v9941 * v9937)
  t239 = (v9952 >> 0x3c)
  t240 = (v9961 >> 0x20)
  t241 = (v9963 >> (zext<64>(extract<7:0>(v9954)) & 0x3f))
  t242 = (v9970 ^ v9948)
  t243 = (v9977 * v9937)
  t244 = (v9984 ^ v9933)
  t245 = (v9997 ^ v9995)
  t246 = (v9999 * v9995)
  t247 = (v10010 >> 0x3c)
  t248 = (v10019 >> 0x20)
  t249 = (v10021 >> (zext<64>(extract<7:0>(v10012)) & 0x3f))
  t250 = (v10035 ^ v9988)
  t251 = (v10028 ^ v10006)
  t252 = (v10044 * v9995)
  t253 = (v10051 ^ v9933)
  t254 = (v10062 ^ v10055)
  t255 = (v10064 | v10037)
  t256 = concat(0x0, ((v10104 == 1) ? 0x1 : 0x0))
  t257 = (v10110 ^ v10108)
  t258 = (v10112 * v10108)
  t259 = (v10123 >> 0x3c)
  t260 = (v10132 >> 0x20)
  t261 = (v10134 >> (zext<64>(extract<7:0>(v10125)) & 0x3f))
  t262 = (v10141 ^ v10119)
  t263 = (v10148 * v10108)
  t264 = (v10155 ^ v9933)
  t265 = concat(0x0, ((v10188 == 1) ? 0x1 : 0x0))
  t266 = (v10194 ^ v10192)
  t267 = (v10196 * v10192)
  t268 = (v10207 >> 0x3c)
  t269 = (v10216 >> 0x20)
  t270 = (v10218 >> (zext<64>(extract<7:0>(v10209)) & 0x3f))
  t271 = (v10225 ^ v10203)
  t272 = (v10241 * v10192)
  t273 = (v10248 ^ v9933)
  t274 = (v10252 + v9358)
  t275 = (v10291 + v10283)
  t276 = (v8655 + v8609)
  t277 = (v10333 + v10325)
  t278 = (v9876 - v10377)
  t279 = (v10417 * v10377)
  t280 = (v10419 - v10400)
  t281 = (v10377 + v10435)
  t282 = -(v10435)
  t283 = (v10547 - v10545)
  t284 = (v10725 * v10727)
  t285 = (v10727 - v10733)
  t286 = (v10733 + v10743)
  t287 = (v10729 - v10747)
  t288 = (v10771 - v10767)
  t289 = (v10721 - v10767)
  t290 = (v10809 + v10801)
  t291 = -(v10847)
  t292 = (v10927 * v10929)
  t293 = zext<?>(v10935)
  t294 = zext<?>(v10940)
  t295 = zext<?>(v10948)
  t296 = zext<?>(v10956)
  t297 = zext<?>(v10959)
  t298 = zext<?>(v10967)
  t299 = (v10970 >> 0x1a)
  t300 = zext<?>(v10979)
  t301 = zext<?>(v10982)
  t302 = zext<?>(v10990)
  t303 = zext<?>(v10998)
  t304 = zext<?>(v11001)
  t305 = zext<?>(v11009)
  t306 = zext<?>(v11017)
  t307 = zext<?>(v11020)
  t308 = zext<?>(v11028)
  t309 = zext<?>(v11031)
  t310 = zext<?>(v11047)
  t311 = (v11048 << 0x1a)
  t312 = (v10968 | v11058)
  t313 = zext<?>(v11074)
  t314 = (v10931 >> 0x34)
  t315 = zext<?>(v11089)
  t316 = zext<?>(v11097)
  t317 = concat(0x0, (((~(v11114) & ~(v11118)) == 1) ? 0x1 : 0x0))
  t318 = zext<?>(v11130)
  t319 = zext<?>(v11133)
  t320 = (v11142 & v11065)
  t321 = (v11134 << 0x34)
  t322 = (v11144 | v11151)
  t323 = (v11165 * v11158)
  t324 = (v11358 - v10929)
  t325 = (v11380 + v11370)
  t326 = (v12257 + v3031)
  t327 = (v12269 + v12183)
  t328 = (v12301 - v12294)
  t329 = (v12311 + v12303)
  t330 = (v12350 + v12344)
  t331 = zext<?>(v12577)
  t332 = zext<?>(v12585)
  t333 = zext<?>(v12902)
  t334 = zext<?>(v12910)
  t335 = zext<?>(v12929)
  t336 = zext<?>(v12940)
  t337 = zext<?>(v13108)
  t338 = zext<?>(v13230)
  t339 = zext<?>(v13259)
  t340 = zext<?>(v13278)
  t341 = zext<?>(v13297)
  t342 = zext<?>(v13312)
  t343 = zext<?>(v13771)
  t344 = zext<?>(v13779)
  t345 = zext<?>(v14234)
  t346 = concat(0x0, (((~(v14468) & ~(v14472)) == 1) ? 0x1 : 0x0))
  t347 = zext<?>(v14788)
  t348 = zext<?>(v14819)
  t349 = zext<?>(v14874)
  t350 = zext<?>(v14975)
  t351 = zext<?>(v14995)
  t352 = zext<?>(v15005)
  t353 = zext<?>(v15037)
  t354 = zext<?>(v15066)
  t355 = concat(0x0, (((~(v15086) & ~(v15090)) == 1) ? 0x1 : 0x0))
  t356 = zext<?>(v15101)
  t357 = zext<?>(v15109)
  t358 = zext<?>(v15112)
  t359 = zext<?>(v15129)
  t360 = zext<?>(v15138)
  t361 = (v15139 << 0x1b)
  t362 = (v15082 | v15149)
  t363 = zext<?>(v15176)
  t364 = zext<?>(v15191)
  t365 = concat(0x0, (((~(v15829) & ~(v15833)) == 1) ? 0x1 : 0x0))
  t366 = zext<?>(v15872)
  t367 = concat(0x0, (((~(v15945) & ~(v15949)) == 1) ? 0x1 : 0x0))
  t368 = zext<?>(v15953)
  t369 = zext<?>(v15956)
  t370 = concat(0x0, ((v15977 == 1) ? 0x1 : 0x0))
  t371 = zext<?>(v15981)
  t372 = zext<?>(v15989)
  t373 = zext<?>(v16121)
  t374 = concat(0x0, ((v16135 == 1) ? 0x1 : 0x0))
  t375 = zext<?>(v16139)
  t376 = concat(0x0, (((~(v16158) & ~(v16162)) == 1) ? 0x1 : 0x0))
  t377 = zext<?>(v16166)
  t378 = concat(extract<63:16>(v16209), ((extract<15:0>(v15835) + extract<15:0>(v15989)) + zext<?>(v16219)))
  t379 = zext<?>(v16233)
  t380 = (v16234 << 0x36)
  t381 = (v16251 & v16249)
  t382 = (v16253 | v16242)
  t383 = (v16267 * v16260)
  t384 = zext<?>(v16370)
  t385 = zext<?>(v16384)
  t386 = zext<?>(v16391)
  t387 = zext<?>(v16403)
  t388 = zext<?>(v16410)
  t389 = zext<?>(v16418)
  t390 = zext<?>(v16429)
  t391 = zext<?>(v16440)
  t392 = zext<?>(v16454)
  t393 = zext<?>(v16459)
  t394 = zext<?>(v16468)
  t395 = zext<?>(v16473)
  t396 = zext<?>(v16482)
  t397 = zext<?>(v16490)
  t398 = zext<?>(v16499)
  t399 = zext<?>(v16507)
  t400 = zext<?>(v16576)
  t401 = zext<?>(v16586)
  t402 = concat(0x0, (((~(v16603) & ~(v16607)) == 1) ? 0x1 : 0x0))
  t403 = zext<?>(v16619)
  t404 = zext<?>(v16637)
  t405 = zext<?>(v16645)
  t406 = zext<?>(v16737)
  t407 = zext<?>(v16740)
  t408 = zext<?>(v16909)
  t409 = zext<?>(v16925)
  t410 = zext<?>(v16936)
  t411 = zext<?>(v16947)
  t412 = zext<?>(v17096)
  t413 = zext<?>(v17113)
  t414 = zext<?>(v17128)
  t415 = zext<?>(v17149)
  t416 = zext<?>(v17197)
  t417 = zext<?>(v17205)
  t418 = concat(0x0, (((~(v17243) & ~(v17247)) == 1) ? 0x1 : 0x0))
  t419 = concat(0x0, (((~(v17319) & ~(v17323)) == 1) ? 0x1 : 0x0))
  t420 = concat(0x0, (((~(v17343) & ~(v17347)) == 1) ? 0x1 : 0x0))
  t421 = zext<?>(v17351)
  t422 = zext<?>(v17402)
  t423 = zext<?>(v17420)
  t424 = zext<?>(v17504)
  t425 = zext<?>(v17514)
  t426 = zext<?>(v17552)
  t427 = zext<?>(v17570)
  t428 = zext<?>(v17579)
  t429 = zext<?>(v17590)
  t430 = zext<?>(v17644)
  t431 = zext<?>(v17653)
  t432 = zext<?>(v17680)
  t433 = zext<?>(v17688)
  t434 = zext<?>(v17699)
  t435 = zext<?>(v17708)
  t436 = zext<?>(v17720)
  t437 = zext<?>(v17730)
  t438 = zext<?>(v17768)
  t439 = (v17760 << 0x1b)
  t440 = (v17612 | v17783)
  t441 = concat(0x0, (((~(v17896) & ~(v17900)) == 1) ? 0x1 : 0x0))
  t442 = zext<?>(v17919)
  t443 = concat(0x0, ((v17940 == 1) ? 0x1 : 0x0))
  t444 = zext<?>(v17944)
  t445 = zext<?>(v17952)
  t446 = concat(0x0, (((~(v18045) & ~(v18049)) == 1) ? 0x1 : 0x0))
  t447 = zext<?>(v18070)
  t448 = zext<?>(v18073)
  t449 = concat(0x0, ((v18094 == 1) ? 0x1 : 0x0))
  t450 = zext<?>(v18098)
  t451 = zext<?>(v18106)
  t452 = concat(0x0, (((~(v18123) & ~(v18127)) == 1) ? 0x1 : 0x0))
  t453 = concat(0x0, ((v18143 == 1) ? 0x1 : 0x0))
  t454 = zext<?>(v18147)
  t455 = zext<?>(v18155)
  t456 = zext<?>(v18449)
  t457 = zext<?>(v18458)
  t458 = (v18469 & v18467)
  t459 = (v18459 << 0x36)
  t460 = (v18471 | v18478)
  t461 = (v18492 * v18485)
  t462 = (v18761 - v18759)
  t463 = (v18763 - v18582)
  t464 = (v18779 + v18771)
  t465 = (v18789 + v18759)
  t466 = (v18799 + v18791)
  t467 = (v19024 + v18180)
  t468 = (v19228 * v19226)
  t469 = (v19234 >> 0x20)
  t470 = (v19243 >> 0x3c)
  t471 = (v19236 >> (zext<64>(extract<7:0>(v19245)) & 0x3f))
  t472 = (v19252 ^ v19230)
  t473 = (v19261 * v19226)
  t474 = (v19268 ^ v19072)
  t475 = (v19281 * v19272)
  t476 = (v19287 ^ v19283)
  t477 = zext<?>(v19296)
  t478 = concat(extract<63:8>(v19297), (extract<7:0>(v19296) ^ 0xa5))
  t479 = (v19344 * v19272)
  t480 = (v19350 ^ v19072)
  t481 = (v19352 ^ v19346)
  t482 = (v19366 * v19272)
  t483 = (v19372 ^ v19368)
  t484 = (v19333 * v19272)
  t485 = (v19385 - v19381)
  t486 = extract<63:56>(v2059)
  t487 = extract<55:48>(v2059)
  t488 = extract<47:40>(v2059)
  t489 = extract<39:32>(v2059)
  t490 = extract<31:24>(v2059)
  t491 = extract<23:16>(v2059)
  t492 = extract<15:8>(v2059)
  t493 = extract<63:56>(v2050)
  t494 = extract<55:48>(v2050)
  t495 = extract<47:40>(v2050)
  t496 = extract<39:32>(v2050)
  t497 = extract<31:24>(v2050)
  t498 = extract<23:16>(v2050)
  t499 = extract<15:8>(v2050)
  t500 = extract<63:56>(v2056)
  t501 = extract<55:48>(v2056)
  t502 = extract<47:40>(v2056)
  t503 = extract<39:32>(v2056)
  t504 = extract<31:24>(v2056)
  t505 = extract<23:16>(v2056)
  t506 = extract<15:8>(v2056)
  t507 = extract<63:56>(v2048)
  t508 = extract<55:48>(v2048)
  t509 = extract<47:40>(v2048)
  t510 = extract<39:32>(v2048)
  t511 = extract<31:24>(v2048)
  t512 = extract<23:16>(v2048)
  t513 = extract<15:8>(v2048)
  t514 = extract<63:56>(v2049)
  t515 = extract<55:48>(v2049)
  t516 = extract<47:40>(v2049)
  t517 = extract<39:32>(v2049)
  t518 = extract<31:24>(v2049)
  t519 = extract<23:16>(v2049)
  t520 = extract<15:8>(v2049)
  t521 = extract<63:56>(v2055)
  t522 = extract<55:48>(v2055)
  t523 = extract<47:40>(v2055)
  t524 = extract<39:32>(v2055)
  t525 = extract<31:24>(v2055)
  t526 = extract<23:16>(v2055)
  t527 = extract<15:8>(v2055)
  t528 = extract<63:56>(v2054)
  t529 = extract<55:48>(v2054)
  t530 = extract<47:40>(v2054)
  t531 = extract<39:32>(v2054)
  t532 = extract<31:24>(v2054)
  t533 = extract<23:16>(v2054)
  t534 = extract<15:8>(v2054)
  t535 = extract<63:56>(v2051)
  t536 = extract<55:48>(v2051)
  t537 = extract<47:40>(v2051)
  t538 = extract<39:32>(v2051)
  t539 = extract<31:24>(v2051)
  t540 = extract<23:16>(v2051)
  t541 = extract<15:8>(v2051)
  t542 = extract<63:56>(v2247)
  t543 = extract<55:48>(v2247)
  t544 = extract<47:40>(v2247)
  t545 = extract<39:32>(v2247)
  t546 = extract<31:24>(v2247)
  t547 = extract<23:16>(v2247)
  t548 = extract<15:8>(v2247)
  t549 = extract<63:56>(v2058)
  t550 = extract<55:48>(v2058)
  t551 = extract<47:40>(v2058)
  t552 = extract<39:32>(v2058)
  t553 = extract<31:24>(v2058)
  t554 = extract<23:16>(v2058)
  t555 = extract<15:8>(v2058)
  t556 = extract<63:56>(v2053)
  t557 = extract<55:48>(v2053)
  t558 = extract<47:40>(v2053)
  t559 = extract<39:32>(v2053)
  t560 = extract<31:24>(v2053)
  t561 = extract<23:16>(v2053)
  t562 = extract<15:8>(v2053)
  t563 = extract<63:56>(v2057)
  t564 = extract<55:48>(v2057)
  t565 = extract<47:40>(v2057)
  t566 = extract<39:32>(v2057)
  t567 = extract<31:24>(v2057)
  t568 = extract<23:16>(v2057)
  t569 = extract<15:8>(v2057)
  t570 = extract<63:56>(v2807)
  t571 = extract<55:48>(v2807)
  t572 = extract<47:40>(v2807)
  t573 = extract<39:32>(v2807)
  t574 = extract<31:24>(v2807)
  t575 = extract<23:16>(v2807)
  t576 = extract<15:8>(v2807)
  t577 = extract<63:56>(v2833)
  t578 = extract<55:48>(v2833)
  t579 = extract<47:40>(v2833)
  t580 = extract<39:32>(v2833)
  t581 = extract<31:24>(v2833)
  t582 = extract<23:16>(v2833)
  t583 = extract<15:8>(v2833)
  t584 = extract<63:56>(v2966)
  t585 = extract<55:48>(v2966)
  t586 = extract<47:40>(v2966)
  t587 = extract<39:32>(v2966)
  t588 = extract<31:24>(v2966)
  t589 = extract<23:16>(v2966)
  t590 = extract<15:8>(v2966)
  t591 = extract<63:56>(v2992)
  t592 = extract<55:48>(v2992)
  t593 = extract<47:40>(v2992)
  t594 = extract<39:32>(v2992)
  t595 = extract<31:24>(v2992)
  t596 = extract<23:16>(v2992)
  t597 = extract<15:8>(v2992)
  t598 = extract<63:56>(v3005)
  t599 = extract<55:48>(v3005)
  t600 = extract<47:40>(v3005)
  t601 = extract<39:32>(v3005)
  t602 = extract<31:24>(v3005)
  t603 = extract<23:16>(v3005)
  t604 = extract<15:8>(v3005)
  t605 = extract<63:56>(v3018)
  t606 = extract<55:48>(v3018)
  t607 = extract<47:40>(v3018)
  t608 = extract<39:32>(v3018)
  t609 = extract<31:24>(v3018)
  t610 = extract<23:16>(v3018)
  t611 = extract<15:8>(v3018)
  t612 = extract<63:56>(v3031)
  t613 = extract<55:48>(v3031)
  t614 = extract<47:40>(v3031)
  t615 = extract<39:32>(v3031)
  t616 = extract<31:24>(v3031)
  t617 = extract<23:16>(v3031)
  t618 = extract<15:8>(v3031)
  t619 = extract<63:56>(v3044)
  t620 = extract<55:48>(v3044)
  t621 = extract<47:40>(v3044)
  t622 = extract<39:32>(v3044)
  t623 = extract<31:24>(v3044)
  t624 = extract<23:16>(v3044)
  t625 = extract<15:8>(v3044)
  t626 = extract<63:56>(v3417)
  t627 = extract<55:48>(v3417)
  t628 = extract<47:40>(v3417)
  t629 = extract<39:32>(v3417)
  t630 = extract<31:24>(v3417)
  t631 = extract<23:16>(v3417)
  t632 = extract<15:8>(v3417)
  t633 = extract<31:0>(v2805)
  t634 = (v3436 & 0x7ffffff)
  t635 = extract<31:24>(v3439)
  t636 = extract<23:16>(v3439)
  t637 = extract<15:8>(v3439)
  t638 = extract<7:0>(v3439)
  t639 = extract<31:0>((0x8 + v2805))
  t640 = (v3454 & 0x7ffffff)
  t641 = extract<31:0>(v3467)
  t642 = (v3474 & 0x7ffffff)
  t643 = extract<31:24>(v3479)
  t644 = extract<23:16>(v3479)
  t645 = extract<15:8>(v3479)
  t646 = (v3457 - 0x8)
  t647 = (extract<31:0>(v3467) + extract<31:0>(v3511))
  t648 = extract<63:56>(v3477)
  t649 = extract<55:48>(v3477)
  t650 = extract<47:40>(v3477)
  t651 = extract<39:32>(v3477)
  t652 = extract<31:24>(v3477)
  t653 = extract<23:16>(v3477)
  t654 = extract<15:8>(v3477)
  t655 = extract<63:56>(v2805)
  t656 = extract<55:48>(v2805)
  t657 = extract<47:40>(v2805)
  t658 = extract<39:32>(v2805)
  t659 = extract<31:24>(v2805)
  t660 = extract<23:16>(v2805)
  t661 = extract<15:8>(v2805)
  t662 = (v3513 & 0x7ffffff)
  t663 = (extract<31:0>(v3585) & extract<31:0>(v3511))
  t664 = (v3587 + extract<31:0>(v3564))
  t665 = extract<63:56>(v3564)
  t666 = extract<55:48>(v3564)
  t667 = extract<47:40>(v3564)
  t668 = extract<39:32>(v3564)
  t669 = extract<31:24>(v3564)
  t670 = extract<23:16>(v3564)
  t671 = extract<15:8>(v3564)
  t672 = extract<63:56>(v3631)
  t673 = extract<55:48>(v3631)
  t674 = extract<47:40>(v3631)
  t675 = extract<39:32>(v3631)
  t676 = extract<31:24>(v3631)
  t677 = extract<23:16>(v3631)
  t678 = extract<15:8>(v3631)
  t679 = extract<63:56>(v3670)
  t680 = extract<55:48>(v3670)
  t681 = extract<47:40>(v3670)
  t682 = extract<39:32>(v3670)
  t683 = extract<31:24>(v3670)
  t684 = extract<23:16>(v3670)
  t685 = extract<15:8>(v3670)
  t686 = extract<31:0>((0xc + v2805))
  t687 = (v3709 & 0x7ffffff)
  t688 = (v3712 - v3439)
  t689 = extract<31:0>(v3522)
  t690 = (v3728 + zext<?>(v3722))
  t691 = (v3731 & 0x7ffffff)
  t692 = (v3756 - v3479)
  t693 = extract<31:0>(v3564)
  t694 = (extract<15:0>(v3564) + zext<?>(v3766))
  t695 = zext<?>(v3783)
  t696 = extract<63:56>(v3801)
  t697 = extract<55:48>(v3801)
  t698 = extract<47:40>(v3801)
  t699 = extract<39:32>(v3801)
  t700 = extract<31:24>(v3801)
  t701 = extract<23:16>(v3801)
  t702 = extract<15:8>(v3801)
  t703 = extract<63:56>(v3882)
  t704 = extract<55:48>(v3882)
  t705 = extract<47:40>(v3882)
  t706 = extract<39:32>(v3882)
  t707 = extract<31:24>(v3882)
  t708 = extract<23:16>(v3882)
  t709 = extract<15:8>(v3882)
  t710 = extract<31:0>((0x10 + v4556))
  t711 = (v4558 & 0x7ffffff)
  t712 = (v4563 - v3439)
  t713 = (extract<31:0>(v4581) + zext<?>(v4573))
  t714 = (v4583 & 0x7ffffff)
  t715 = (v4608 - v3479)
  t716 = (extract<15:0>(v4630) + zext<?>(v4618))
  t717 = zext<?>(v4640)
  t718 = extract<63:56>(v4660)
  t719 = extract<55:48>(v4660)
  t720 = extract<47:40>(v4660)
  t721 = extract<39:32>(v4660)
  t722 = extract<31:24>(v4660)
  t723 = extract<23:16>(v4660)
  t724 = extract<15:8>(v4660)
  t725 = extract<31:0>(v4678)
  t726 = (v4680 >> 0x2)
  t727 = (v4683 & 0x1fff)
  t728 = (v4693 * 0x133b)
  t729 = extract<31:24>(v4701)
  t730 = extract<23:16>(v4701)
  t731 = extract<15:8>(v4701)
  t732 = extract<63:56>(v4694)
  t733 = extract<55:48>(v4694)
  t734 = extract<47:40>(v4694)
  t735 = extract<39:32>(v4694)
  t736 = extract<31:24>(v4693)
  t737 = extract<23:16>(v4693)
  t738 = extract<15:8>(v4693)
  t739 = (v4701 << 0xd)
  t740 = (v4736 >> 0xf)
  t741 = (v4739 & 0x1fff)
  t742 = extract<31:24>(v4747)
  t743 = extract<23:16>(v4747)
  t744 = extract<15:8>(v4747)
  t745 = extract<7:0>(v4747)
  t746 = (v4747 * 0x12c7)
  t747 = extract<63:56>(v4763)
  t748 = extract<55:48>(v4763)
  t749 = extract<47:40>(v4763)
  t750 = extract<39:32>(v4763)
  t751 = extract<31:24>(v4762)
  t752 = extract<23:16>(v4762)
  t753 = extract<15:8>(v4762)
  t754 = (v4762 << 0xd)
  t755 = (v4693 * 0x12c7)
  t756 = extract<31:24>(v4786)
  t757 = extract<23:16>(v4786)
  t758 = extract<15:8>(v4786)
  t759 = extract<7:0>(v4786)
  t760 = (v4778 + v4786)
  t761 = (v4798 + v4728)
  t762 = extract<63:56>(v4810)
  t763 = extract<55:48>(v4810)
  t764 = extract<47:40>(v4810)
  t765 = extract<39:32>(v4810)
  t766 = extract<31:24>(v4809)
  t767 = extract<23:16>(v4809)
  t768 = extract<15:8>(v4809)
  t769 = extract<63:56>(v4870)
  t770 = extract<55:48>(v4870)
  t771 = extract<47:40>(v4870)
  t772 = extract<39:32>(v4870)
  t773 = extract<31:24>(v4870)
  t774 = extract<23:16>(v4870)
  t775 = extract<15:8>(v4870)
  t776 = (v4798 & 0x3ffffff)
  t777 = extract<31:24>(v4898)
  t778 = extract<23:16>(v4898)
  t779 = extract<15:8>(v4898)
  t780 = (v4809 & 0x3ffffff)
  t781 = (v4809 & 0xfff)
  t782 = (v4809 & 0x80)
  t783 = (v4935 + v4935)
  t784 = -(v4943)
  t785 = (v4952 + v4809)
  t786 = (v4961 + 0x880)
  t787 = extract<31:0>((0x880 + v4852))
  t788 = (v4979 & 0xfff)
  t789 = (v4970 & 0xfff)
  t790 = extract<31:24>(v4915)
  t791 = extract<23:16>(v4915)
  t792 = extract<15:8>(v4915)
  t793 = (v4915 >> 0xc)
  t794 = -(extract<15:0>(v4925))
  t795 = (v5048 + extract<31:0>(v5095))
  t796 = (v5114 & 0xfff)
  t797 = extract<31:24>(v5125)
  t798 = extract<23:16>(v5125)
  t799 = extract<15:8>(v5125)
  t800 = extract<31:24>(v5160)
  t801 = extract<23:16>(v5160)
  t802 = extract<15:8>(v5160)
  t803 = (extract<15:0>(v4990) - extract<15:0>(v4982))
  t804 = (v4982 >> 0xb)
  t805 = extract<31:0>((v5194 + (v5150 * 0x2)))
  t806 = (v5201 & 0xe4b)
  t807 = (extract<15:0>(v4998) - extract<15:0>(v4990))
  t808 = (extract<31:0>(v5185) + 0x725)
  t809 = (v5229 - extract<31:0>(v5227))
  t810 = (v5240 - v5204)
  t811 = (v5249 << 0xc)
  t812 = (v5260 | v4998)
  t813 = extract<31:24>(v5268)
  t814 = extract<23:16>(v5268)
  t815 = extract<15:8>(v5268)
  t816 = extract<7:0>(v5268)
  t817 = (v5229 & 0xfff)
  t818 = extract<31:24>(v5285)
  t819 = extract<23:16>(v5285)
  t820 = extract<15:8>(v5285)
  t821 = (v5249 & 0xfff)
  t822 = extract<31:24>(v5300)
  t823 = extract<23:16>(v5300)
  t824 = extract<15:8>(v5300)
  t825 = -(extract<15:0>(v5125))
  t826 = (v5341 & 0xfff)
  t827 = (v4915 >> 0x18)
  t828 = (v4701 >> 0xd)
  t829 = (v4762 >> 0xd)
  t830 = (extract<31:0>(v5407) & 0x3f)
  t831 = extract<63:56>(v5415)
  t832 = extract<55:48>(v5415)
  t833 = extract<47:40>(v5415)
  t834 = extract<39:32>(v5415)
  t835 = extract<31:24>(v5414)
  t836 = extract<23:16>(v5414)
  t837 = extract<15:8>(v5414)
  t838 = (v4747 * 0x133b)
  t839 = (v5414 * 0x12c7)
  t840 = (v4786 - v4898)
  t841 = extract<31:0>((v5462 + (v5462 * 0x2)))
  t842 = extract<31:0>((v5434 + (v5465 * 0x4)))
  t843 = (v5438 + v5467)
  t844 = (v5397 + v5387)
  t845 = (v5479 + v5470)
  t846 = (v4915 - v4898)
  t847 = ((v5488 + extract<31:0>(v5460)) + zext<?>(v5499))
  t848 = extract<63:56>(v5506)
  t849 = extract<55:48>(v5506)
  t850 = extract<47:40>(v5506)
  t851 = extract<39:32>(v5506)
  t852 = extract<31:24>(v5505)
  t853 = extract<23:16>(v5505)
  t854 = extract<15:8>(v5505)
  t855 = (v4915 >> 0x17)
  t856 = extract<31:0>((v5506 * 0x8))
  t857 = extract<31:0>((v5514 * 0x4))
  t858 = (v5160 >> 0xb)
  t859 = extract<31:0>((v5648 + v5648))
  t860 = (extract<15:0>(v5300) - extract<15:0>(v5285))
  t861 = (v5204 + extract<31:0>(v5227))
  t862 = -(v5712)
  t863 = (v5721 & 0xfff)
  t864 = (extract<15:0>(v5285) - extract<15:0>(v5160))
  t865 = (((((extract<7:0>(v5377) | extract<7:0>((v5514 * 0x4))) + (((((~(v5089) & ~(v5093)) == 1) ? 0x1 : 0x0) & ((v5355 == 1) ? 0x1 : 0x0)) | (((~(v5333) & ~(v5337)) == 1) ? 0x1 : 0x0))) + zext<?>(v5763)) - ((((((~(v5221) & ~(v5225)) == 1) ? 0x1 : 0x0) & ((v5735 == 1) ? 0x1 : 0x0)) | (((~(v5704) & ~(v5708)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v5658) | extract<7:0>((v5648 + v5648))) & 0x8e))) + 0x90)
  t866 = zext<?>(v5805)
  t867 = (v5806 << 0x18)
  t868 = (v5268 & 0xffffff)
  t869 = (v5821 | v5809)
  t870 = extract<31:24>(v5829)
  t871 = extract<23:16>(v5829)
  t872 = extract<15:8>(v5829)
  t873 = extract<7:0>(v5829)
  t874 = extract<31:0>((0x14 + v5844))
  t875 = (v5846 & 0x7ffffff)
  t876 = (v5851 - 0x14)
  t877 = (extract<31:0>(v5878) + extract<31:0>(v5876))
  t878 = (v5880 & 0x7ffffff)
  t879 = (extract<31:0>(v5919) & extract<31:0>(v5876))
  t880 = (v5921 + extract<31:0>(v3564))
  t881 = extract<63:56>(v5954)
  t882 = extract<55:48>(v5954)
  t883 = extract<47:40>(v5954)
  t884 = extract<39:32>(v5954)
  t885 = extract<31:24>(v5954)
  t886 = extract<23:16>(v5954)
  t887 = extract<15:8>(v5954)
  t888 = extract<63:56>(v6026)
  t889 = extract<55:48>(v6026)
  t890 = extract<47:40>(v6026)
  t891 = extract<39:32>(v6026)
  t892 = extract<31:24>(v6026)
  t893 = extract<23:16>(v6026)
  t894 = extract<15:8>(v6026)
  t895 = extract<31:0>((0x18 + v6659))
  t896 = (v6661 & 0x7ffffff)
  t897 = (v6666 - 0x18)
  t898 = (extract<31:0>(v6693) + extract<31:0>(v6691))
  t899 = (v6695 & 0x7ffffff)
  t900 = (extract<31:0>(v6734) & extract<31:0>(v6691))
  t901 = (v6736 + extract<31:0>(v3564))
  t902 = extract<63:56>(v6769)
  t903 = extract<55:48>(v6769)
  t904 = extract<47:40>(v6769)
  t905 = extract<39:32>(v6769)
  t906 = extract<31:24>(v6769)
  t907 = extract<23:16>(v6769)
  t908 = extract<15:8>(v6769)
  t909 = extract<63:56>(v6951)
  t910 = extract<55:48>(v6951)
  t911 = extract<47:40>(v6951)
  t912 = extract<39:32>(v6951)
  t913 = extract<31:24>(v6951)
  t914 = extract<23:16>(v6951)
  t915 = extract<15:8>(v6951)
  t916 = extract<31:0>((0x1c + v7875))
  t917 = (v7877 & 0x7ffffff)
  t918 = (v7882 - 0x1c)
  t919 = (extract<31:0>(v7907) + extract<31:0>(v7905))
  t920 = (v7909 & 0x7ffffff)
  t921 = (extract<31:0>(v7948) & extract<31:0>(v7905))
  t922 = (v7950 + extract<31:0>(v3564))
  t923 = extract<63:56>(v7983)
  t924 = extract<55:48>(v7983)
  t925 = extract<47:40>(v7983)
  t926 = extract<39:32>(v7983)
  t927 = extract<31:24>(v7983)
  t928 = extract<23:16>(v7983)
  t929 = extract<15:8>(v7983)
  t930 = extract<63:56>(v8011)
  t931 = extract<55:48>(v8011)
  t932 = extract<47:40>(v8011)
  t933 = extract<39:32>(v8011)
  t934 = extract<31:24>(v8011)
  t935 = extract<23:16>(v8011)
  t936 = extract<15:8>(v8011)
  t937 = (v8382 - v8389)
  t938 = (extract<31:0>(v8406) & extract<31:0>(v8329))
  t939 = extract<63:56>(v8609)
  t940 = extract<55:48>(v8609)
  t941 = extract<47:40>(v8609)
  t942 = extract<39:32>(v8609)
  t943 = extract<31:24>(v8609)
  t944 = extract<23:16>(v8609)
  t945 = extract<15:8>(v8609)
  t946 = extract<63:56>(v8628)
  t947 = extract<55:48>(v8628)
  t948 = extract<47:40>(v8628)
  t949 = extract<39:32>(v8628)
  t950 = extract<31:24>(v8628)
  t951 = extract<23:16>(v8628)
  t952 = extract<15:8>(v8628)
  t953 = (v10166 - v10173)
  t954 = extract<63:56>(v10358)
  t955 = extract<55:48>(v10358)
  t956 = extract<47:40>(v10358)
  t957 = extract<39:32>(v10358)
  t958 = extract<31:24>(v10358)
  t959 = extract<23:16>(v10358)
  t960 = extract<15:8>(v10358)
  t961 = extract<63:56>(v10481)
  t962 = extract<55:48>(v10481)
  t963 = extract<47:40>(v10481)
  t964 = extract<39:32>(v10481)
  t965 = extract<31:24>(v10481)
  t966 = extract<23:16>(v10481)
  t967 = extract<15:8>(v10481)
  t968 = extract<63:56>(v10869)
  t969 = extract<55:48>(v10869)
  t970 = extract<47:40>(v10869)
  t971 = extract<39:32>(v10869)
  t972 = extract<31:24>(v10869)
  t973 = extract<23:16>(v10869)
  t974 = extract<15:8>(v10869)
  t975 = extract<63:56>(v10906)
  t976 = extract<55:48>(v10906)
  t977 = extract<47:40>(v10906)
  t978 = extract<39:32>(v10906)
  t979 = extract<31:24>(v10906)
  t980 = extract<23:16>(v10906)
  t981 = extract<15:8>(v10906)
  t982 = extract<31:0>(v10931)
  t983 = (v10935 & 0x1fff)
  t984 = (v10940 << 0x3)
  t985 = (v10956 & 0x7fe000)
  t986 = extract<31:0>((v10949 + (v10960 * 0x8)))
  t987 = extract<31:0>(v10972)
  t988 = (v10979 & 0x1fff)
  t989 = (v10982 << 0x3)
  t990 = (v10998 >> 0x17)
  t991 = (v11001 & 0x7)
  t992 = (v11017 & 0x7fe000)
  t993 = extract<31:0>((v10991 + (v11021 * 0x8)))
  t994 = (v11009 | v11028)
  t995 = (v10967 - v10948)
  t996 = (v11031 + zext<?>(v11041))
  t997 = (v11047 & 0x3ffffff)
  t998 = (extract<31:0>(v10972) >> 0x17)
  t999 = (v11089 & 0x7)
  t1000 = (v10990 - v11028)
  t1001 = (v11074 - v11028)
  t1002 = extract<31:0>((v11098 + (v11082 * 0x8)))
  t1003 = ((extract<31:0>(v11120) + v11130) + zext<?>(v11124))
  t1004 = extract<63:56>(v11305)
  t1005 = extract<55:48>(v11305)
  t1006 = extract<47:40>(v11305)
  t1007 = extract<39:32>(v11305)
  t1008 = extract<31:24>(v11305)
  t1009 = extract<23:16>(v11305)
  t1010 = extract<15:8>(v11305)
  t1011 = extract<63:56>(v11420)
  t1012 = extract<55:48>(v11420)
  t1013 = extract<47:40>(v11420)
  t1014 = extract<39:32>(v11420)
  t1015 = extract<31:24>(v11420)
  t1016 = extract<23:16>(v11420)
  t1017 = extract<15:8>(v11420)
  t1018 = extract<63:56>(v12273)
  t1019 = extract<55:48>(v12273)
  t1020 = extract<47:40>(v12273)
  t1021 = extract<39:32>(v12273)
  t1022 = extract<31:24>(v12273)
  t1023 = extract<23:16>(v12273)
  t1024 = extract<15:8>(v12273)
  t1025 = extract<63:56>(v12358)
  t1026 = extract<55:48>(v12358)
  t1027 = extract<47:40>(v12358)
  t1028 = extract<39:32>(v12358)
  t1029 = extract<31:24>(v12358)
  t1030 = extract<23:16>(v12358)
  t1031 = extract<15:8>(v12358)
  t1032 = (v5505 << 0x1a)
  t1033 = (v12577 + v4915)
  t1034 = extract<63:56>(v12586)
  t1035 = extract<55:48>(v12586)
  t1036 = extract<47:40>(v12586)
  t1037 = extract<39:32>(v12586)
  t1038 = extract<31:24>(v12585)
  t1039 = extract<23:16>(v12585)
  t1040 = extract<15:8>(v12585)
  t1041 = extract<63:56>(v12862)
  t1042 = extract<55:48>(v12862)
  t1043 = extract<47:40>(v12862)
  t1044 = extract<39:32>(v12862)
  t1045 = (v12585 & 0xfb7a15)
  t1046 = (v12902 + v12902)
  t1047 = (v12585 + 0x4fb7a15)
  t1048 = (v12929 - v12910)
  t1049 = (v12585 & 0x7ffffff)
  t1050 = extract<63:56>(v13109)
  t1051 = extract<55:48>(v13109)
  t1052 = extract<47:40>(v13109)
  t1053 = extract<39:32>(v13109)
  t1054 = extract<31:24>(v13108)
  t1055 = extract<23:16>(v13108)
  t1056 = extract<15:8>(v13108)
  t1057 = extract<31:24>(v13230)
  t1058 = extract<23:16>(v13230)
  t1059 = extract<15:8>(v13230)
  t1060 = extract<31:24>((v12585 & 0x7ffffff))
  t1061 = extract<23:16>((v12585 & 0x7ffffff))
  t1062 = extract<15:8>((v12585 & 0x7ffffff))
  t1063 = extract<63:56>(v13260)
  t1064 = extract<55:48>(v13260)
  t1065 = extract<47:40>(v13260)
  t1066 = extract<39:32>(v13260)
  t1067 = extract<31:24>(v13259)
  t1068 = extract<23:16>(v13259)
  t1069 = extract<15:8>(v13259)
  t1070 = extract<63:56>(v13279)
  t1071 = extract<55:48>(v13279)
  t1072 = extract<47:40>(v13279)
  t1073 = extract<39:32>(v13279)
  t1074 = extract<31:24>(v13278)
  t1075 = extract<23:16>(v13278)
  t1076 = extract<15:8>(v13278)
  t1077 = (v12929 & 0x7ffffff)
  t1078 = extract<31:24>(v13297)
  t1079 = extract<23:16>(v13297)
  t1080 = extract<15:8>(v13297)
  t1081 = extract<7:0>(v13297)
  t1082 = (v12940 & 0x7ffffff)
  t1083 = extract<63:56>(v13313)
  t1084 = extract<55:48>(v13313)
  t1085 = extract<47:40>(v13313)
  t1086 = extract<39:32>(v13313)
  t1087 = extract<31:24>(v13312)
  t1088 = extract<23:16>(v13312)
  t1089 = extract<15:8>(v13312)
  t1090 = (v5505 >> 0x1)
  t1091 = (v13771 & 0x1f)
  t1092 = extract<63:56>(v13780)
  t1093 = extract<55:48>(v13780)
  t1094 = extract<47:40>(v13780)
  t1095 = extract<39:32>(v13780)
  t1096 = extract<31:24>(v13779)
  t1097 = extract<23:16>(v13779)
  t1098 = extract<15:8>(v13779)
  t1099 = -(v13230)
  t1100 = extract<31:0>(v14474)
  t1101 = (v13779 + extract<31:0>(v14474))
  t1102 = (v14788 & 0x7ffffff)
  t1103 = extract<31:24>(v14819)
  t1104 = extract<23:16>(v14819)
  t1105 = extract<15:8>(v14819)
  t1106 = extract<7:0>(v14819)
  t1107 = (v13259 >> 0x1a)
  t1108 = extract<31:0>((v14875 + (v14967 * 0x2)))
  t1109 = (v13779 & 0x7ffffff)
  t1110 = extract<31:24>(v15005)
  t1111 = extract<23:16>(v15005)
  t1112 = extract<15:8>(v15005)
  t1113 = extract<7:0>(v15005)
  t1114 = extract<31:24>(v15037)
  t1115 = extract<23:16>(v15037)
  t1116 = extract<15:8>(v15037)
  t1117 = extract<7:0>(v15037)
  t1118 = (v13297 - v13278)
  t1119 = ((v14788 + 0xd) + zext<?>(v15058))
  t1120 = (v13312 - v13297)
  t1121 = (((~(v15086) & ~(v15090)) == 1) ? 0x1 : 0x0)
  t1122 = extract<31:0>(v15092)
  t1123 = (v13278 >> 0x1a)
  t1124 = extract<31:0>((v15102 + (v15027 * 0x2)))
  t1125 = (v15109 & 0x1b)
  t1126 = extract<31:24>(v15112)
  t1127 = extract<23:16>(v15112)
  t1128 = extract<15:8>(v15112)
  t1129 = extract<7:0>(v15112)
  t1130 = (v15066 - extract<31:0>(v15092))
  t1131 = (v15129 - v15112)
  t1132 = extract<63:56>(v15156)
  t1133 = extract<55:48>(v15156)
  t1134 = extract<47:40>(v15156)
  t1135 = extract<39:32>(v15156)
  t1136 = extract<31:24>(v15156)
  t1137 = extract<23:16>(v15156)
  t1138 = extract<15:8>(v15156)
  t1139 = (v15066 & 0x7ffffff)
  t1140 = extract<31:24>(v15176)
  t1141 = extract<23:16>(v15176)
  t1142 = extract<15:8>(v15176)
  t1143 = extract<7:0>(v15176)
  t1144 = (v15138 & 0x7ffffff)
  t1145 = extract<31:24>(v15191)
  t1146 = extract<23:16>(v15191)
  t1147 = extract<15:8>(v15191)
  t1148 = extract<7:0>(v15191)
  t1149 = (v13779 - v14995)
  t1150 = extract<31:0>(v15835)
  t1151 = -(v14819)
  t1152 = (v13779 + v15953)
  t1153 = (v15956 & 0x7ffffff)
  t1154 = (extract<31:0>(v15979) & v15953)
  t1155 = (v15981 | extract<31:0>(v15951))
  t1156 = extract<31:24>((v15112 + v16121))
  t1157 = extract<23:16>((v15112 + v16121))
  t1158 = extract<15:8>((v15112 + v16121))
  t1159 = extract<7:0>((v15112 + v16121))
  t1160 = (v15112 + v16121)
  t1161 = (extract<31:0>(v16137) & v16121)
  t1162 = (v15191 - v15176)
  t1163 = (extract<31:0>(v16164) | v16139)
  t1164 = (v15176 - v15037)
  t1165 = (extract<31:0>(v16225) - v16166)
  t1166 = (0x12c7 * v4693)
  t1167 = (0x133b * v4693)
  t1168 = (v16384 << 0xd)
  t1169 = (0x12c7 * v4747)
  t1170 = (v16403 << 0xd)
  t1171 = (v16410 + v16370)
  t1172 = (v16418 + v16391)
  t1173 = (v4693 * 0xc)
  t1174 = (v16454 + v16440)
  t1175 = (v16459 + v16468)
  t1176 = (v16403 >> 0xd)
  t1177 = (v16482 + v16473)
  t1178 = (v16384 >> 0xd)
  t1179 = (v16499 + v16490)
  t1180 = (v16418 & 0x3ffffff)
  t1181 = (v16429 & 0x3ffffff)
  t1182 = (v16370 - v16576)
  t1183 = (v16586 - v16576)
  t1184 = ((extract<31:0>(v16609) + v16507) + zext<?>(v16613))
  t1185 = extract<31:24>(v16619)
  t1186 = extract<23:16>(v16619)
  t1187 = extract<15:8>(v16619)
  t1188 = (v16619 << 0x1a)
  t1189 = (v16637 | v16586)
  t1190 = extract<31:0>((v16321 + v16646))
  t1191 = (v16645 & 0x7ffffff)
  t1192 = (0x6cfb7a15 & v16429)
  t1193 = (v16909 + v16909)
  t1194 = (v16737 - v16925)
  t1195 = (v16737 & 0x7ffffff)
  t1196 = (v16936 & 0x7ffffff)
  t1197 = extract<31:24>(v17113)
  t1198 = extract<23:16>(v17113)
  t1199 = extract<15:8>(v17113)
  t1200 = (v16947 & 0x7ffffff)
  t1201 = extract<63:56>(v17129)
  t1202 = extract<55:48>(v17129)
  t1203 = extract<47:40>(v17129)
  t1204 = extract<39:32>(v17129)
  t1205 = extract<31:24>(v17128)
  t1206 = extract<23:16>(v17128)
  t1207 = extract<15:8>(v17128)
  t1208 = extract<63:56>(v17150)
  t1209 = extract<55:48>(v17150)
  t1210 = extract<47:40>(v17150)
  t1211 = extract<39:32>(v17150)
  t1212 = extract<31:24>(v17149)
  t1213 = extract<23:16>(v17149)
  t1214 = extract<15:8>(v17149)
  t1215 = (v16619 >> 0x1)
  t1216 = (v17197 & 0x1f)
  t1217 = (v16740 - v17096)
  t1218 = -(v17113)
  t1219 = extract<31:0>(v17325)
  t1220 = (v17128 - v17096)
  t1221 = extract<31:0>(v17349)
  t1222 = (0x1b & v16619)
  t1223 = (0xd + v17205)
  t1224 = (v17402 & 0x3f)
  t1225 = (v17420 + extract<31:0>(v17512))
  t1226 = (v17514 + extract<31:0>(v17325))
  t1227 = (((~(v17343) & ~(v17347)) == 1) ? 0x1 : 0x0)
  t1228 = (v17552 - v17351)
  t1229 = (v17570 - v17504)
  t1230 = (v17579 & 0x7ffffff)
  t1231 = extract<31:24>(v17590)
  t1232 = extract<23:16>(v17590)
  t1233 = extract<15:8>(v17590)
  t1234 = (v17644 + extract<31:0>(v17512))
  t1235 = (v17128 >> 0x1a)
  t1236 = (v17504 + v17351)
  t1237 = (v17653 - v17688)
  t1238 = extract<31:0>((v17681 + (v17700 * 0x2)))
  t1239 = (v17653 & 0x7ffffff)
  t1240 = (v17699 & 0x7ffffff)
  t1241 = extract<31:24>(v17730)
  t1242 = extract<23:16>(v17730)
  t1243 = extract<15:8>(v17730)
  t1244 = (0x7ffffff & v17579)
  t1245 = extract<31:24>(v17768)
  t1246 = extract<23:16>(v17768)
  t1247 = extract<15:8>(v17768)
  t1248 = extract<63:56>(v17790)
  t1249 = extract<55:48>(v17790)
  t1250 = extract<47:40>(v17790)
  t1251 = extract<39:32>(v17790)
  t1252 = extract<31:24>(v17790)
  t1253 = extract<23:16>(v17790)
  t1254 = extract<15:8>(v17790)
  t1255 = (v17205 - v17720)
  t1256 = (0xd + extract<31:0>(v17917))
  t1257 = (v17919 & 0x7ffffff)
  t1258 = (extract<31:0>(v17942) & extract<31:0>(v17917))
  t1259 = (v17944 | extract<31:0>(v17902))
  t1260 = -(v17590)
  t1261 = (v17699 + v18070)
  t1262 = (v18073 & 0x7ffffff)
  t1263 = (extract<31:0>(v18096) & v18070)
  t1264 = (v18098 | extract<31:0>(v18051))
  t1265 = (v17730 - v17720)
  t1266 = (extract<31:0>(v18145) & v17351)
  t1267 = (v18147 | extract<31:0>(v18129))
  t1268 = extract<63:56>(v18180)
  t1269 = extract<55:48>(v18180)
  t1270 = extract<47:40>(v18180)
  t1271 = extract<39:32>(v18180)
  t1272 = extract<31:24>(v18180)
  t1273 = extract<23:16>(v18180)
  t1274 = extract<15:8>(v18180)
  t1275 = extract<63:56>(v18193)
  t1276 = extract<55:48>(v18193)
  t1277 = extract<47:40>(v18193)
  t1278 = extract<39:32>(v18193)
  t1279 = extract<31:24>(v18193)
  t1280 = extract<23:16>(v18193)
  t1281 = extract<15:8>(v18193)
  t1282 = extract<63:56>(v18206)
  t1283 = extract<55:48>(v18206)
  t1284 = extract<47:40>(v18206)
  t1285 = extract<39:32>(v18206)
  t1286 = extract<31:24>(v18206)
  t1287 = extract<23:16>(v18206)
  t1288 = extract<15:8>(v18206)
  t1289 = extract<63:56>(v18219)
  t1290 = extract<55:48>(v18219)
  t1291 = extract<47:40>(v18219)
  t1292 = extract<39:32>(v18219)
  t1293 = extract<31:24>(v18219)
  t1294 = extract<23:16>(v18219)
  t1295 = extract<15:8>(v18219)
  t1296 = extract<63:56>(v18245)
  t1297 = extract<55:48>(v18245)
  t1298 = extract<47:40>(v18245)
  t1299 = extract<39:32>(v18245)
  t1300 = extract<31:24>(v18245)
  t1301 = extract<23:16>(v18245)
  t1302 = extract<15:8>(v18245)
  t1303 = extract<63:56>(v18258)
  t1304 = extract<55:48>(v18258)
  t1305 = extract<47:40>(v18258)
  t1306 = extract<39:32>(v18258)
  t1307 = extract<31:24>(v18258)
  t1308 = extract<23:16>(v18258)
  t1309 = extract<15:8>(v18258)
  t1310 = extract<63:56>(v18271)
  t1311 = extract<55:48>(v18271)
  t1312 = extract<47:40>(v18271)
  t1313 = extract<39:32>(v18271)
  t1314 = extract<31:24>(v18271)
  t1315 = extract<23:16>(v18271)
  t1316 = extract<15:8>(v18271)
  t1317 = extract<63:56>(v18286)
  t1318 = extract<55:48>(v18286)
  t1319 = extract<47:40>(v18286)
  t1320 = extract<39:32>(v18286)
  t1321 = extract<31:24>(v18286)
  t1322 = extract<23:16>(v18286)
  t1323 = extract<15:8>(v18286)
  t1324 = (v17952 + v18106)
  t1325 = (v18449 - v18155)
  t1326 = extract<63:56>(v18813)
  t1327 = extract<55:48>(v18813)
  t1328 = extract<47:40>(v18813)
  t1329 = extract<39:32>(v18813)
  t1330 = extract<31:24>(v18813)
  t1331 = extract<23:16>(v18813)
  t1332 = extract<15:8>(v18813)
  t1333 = extract<63:56>(v19088)
  t1334 = extract<55:48>(v19088)
  t1335 = extract<47:40>(v19088)
  t1336 = extract<39:32>(v19088)
  t1337 = extract<31:24>(v19088)
  t1338 = extract<23:16>(v19088)
  t1339 = extract<15:8>(v19088)
  t1340 = extract<63:56>(v19092)
  t1341 = extract<55:48>(v19092)
  t1342 = extract<47:40>(v19092)
  t1343 = extract<39:32>(v19092)
  t1344 = extract<31:24>(v19092)
  t1345 = extract<23:16>(v19092)
  t1346 = extract<15:8>(v19092)
  t1347 = extract<63:56>(v19108)
  t1348 = extract<55:48>(v19108)
  t1349 = extract<47:40>(v19108)
  t1350 = extract<39:32>(v19108)
  t1351 = extract<31:24>(v19108)
  t1352 = extract<23:16>(v19108)
  t1353 = extract<15:8>(v19108)
  t1354 = extract<63:56>(v19066)
  t1355 = extract<55:48>(v19066)
  t1356 = extract<47:40>(v19066)
  t1357 = extract<39:32>(v19066)
  t1358 = extract<31:24>(v19066)
  t1359 = extract<23:16>(v19066)
  t1360 = extract<15:8>(v19066)
  t1361 = extract<63:56>(v19122)
  t1362 = extract<55:48>(v19122)
  t1363 = extract<47:40>(v19122)
  t1364 = extract<39:32>(v19122)
  t1365 = extract<31:24>(v19122)
  t1366 = extract<23:16>(v19122)
  t1367 = extract<15:8>(v19122)
  t1368 = extract<63:56>(v19100)
  t1369 = extract<55:48>(v19100)
  t1370 = extract<47:40>(v19100)
  t1371 = extract<39:32>(v19100)
  t1372 = extract<31:24>(v19100)
  t1373 = extract<23:16>(v19100)
  t1374 = extract<15:8>(v19100)
  t1375 = (extract<31:0>(v19272) * 0x3c)
  t1376 = extract<63:56>(v19374)
  t1377 = extract<55:48>(v19374)
  t1378 = extract<47:40>(v19374)
  t1379 = extract<39:32>(v19374)
  t1380 = extract<31:24>(v19374)
  t1381 = extract<23:16>(v19374)
  t1382 = extract<15:8>(v19374)
  t1383 = extract<7:0>(v19387)
  t1384 = (0x2 * extract<7:0>(v19387))
  t1385 = (0x3 * extract<7:0>(v19387))
  t1386 = (0x4 * extract<7:0>(v19387))
  t1387 = (0x5 * extract<7:0>(v19387))
  t1388 = (0x6 * extract<7:0>(v19387))
  t1389 = (0x7 * extract<7:0>(v19387))
  t1390 = (0x8 * extract<7:0>(v19387))
  t1391 = (0x9 * extract<7:0>(v19387))
  t1392 = (0xa * extract<7:0>(v19387))
  t1393 = (0xb * extract<7:0>(v19387))
  t1394 = (0xc * extract<7:0>(v19387))
  t1395 = (0xd * extract<7:0>(v19387))
  t1396 = (0xe * extract<7:0>(v19387))
  t1397 = (0xf * extract<7:0>(v19387))
  t1398 = (0x10 * extract<7:0>(v19387))
  t1399 = (0x11 * extract<7:0>(v19387))
  t1400 = (0x12 * extract<7:0>(v19387))
  t1401 = (0x13 * extract<7:0>(v19387))
  t1402 = (0x14 * extract<7:0>(v19387))
  t1403 = (0x15 * extract<7:0>(v19387))
  t1404 = (0x16 * extract<7:0>(v19387))
  t1405 = (0x17 * extract<7:0>(v19387))
  t1406 = (0x18 * extract<7:0>(v19387))
  t1407 = (0x19 * extract<7:0>(v19387))
  t1408 = (0x1a * extract<7:0>(v19387))
  t1409 = (0x1b * extract<7:0>(v19387))
  t1410 = (0x1c * extract<7:0>(v19387))
  t1411 = (0x1d * extract<7:0>(v19387))
  t1412 = (0x1e * extract<7:0>(v19387))
  t1413 = (0x1f * extract<7:0>(v19387))
  t1414 = (0x20 * extract<7:0>(v19387))
  t1415 = (0x21 * extract<7:0>(v19387))
  t1416 = (0x22 * extract<7:0>(v19387))
  t1417 = (0x23 * extract<7:0>(v19387))
  t1418 = (0x24 * extract<7:0>(v19387))
  t1419 = (0x25 * extract<7:0>(v19387))
  t1420 = (0x26 * extract<7:0>(v19387))
  t1421 = (0x27 * extract<7:0>(v19387))
  t1422 = (0x28 * extract<7:0>(v19387))
  t1423 = (0x29 * extract<7:0>(v19387))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18143c465: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1807ea6be: mov rbp, rsp
    rbp = v2770;

    // 0x1807ea6c8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1807ea6d3: mov r8, qword ptr [r12 + 8]
    r8 = v2059;

    // 0x1807ea6d8: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1807ea6e4: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1807ea6f0: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1807ea6f9: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1807ea715: mov rdx, rax
    rdx = v2857;

    // 0x1807ea718: mov r10, rax
    r10 = v2857;

    // 0x1807ea738: seta bl
    rbx = t1;

    // 0x1807ea776: imul rax, rdx
    rax = v2873;

    // 0x1807ea77a: mov r11, rdx
    r11 = v2950;

    // 0x1807ea780: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1807ea79e: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1807ea7ad: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1807ea7b9: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1807ea7c8: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1807ea7d7: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1807ea7e3: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1807ea81c: mov rcx, r10
    rcx = v2861;

    // 0x1807ea82f: imul rdx, r11
    rdx = v3119;

    // 0x1807ea854: mov rcx, r10
    rcx = v2861;

    // 0x1807ea867: imul rdx, r11
    rdx = v3175;

    // 0x1807ea87f: mov rcx, r10
    rcx = v2861;

    // 0x1807ea892: imul rdx, r11
    rdx = v3227;

    // 0x1807ea8aa: mov rcx, r10
    rcx = v2861;

    // 0x1807ea8bd: imul rdx, r11
    rdx = v3279;

    // 0x1807ea8d8: mov rcx, r10
    rcx = v2861;

    // 0x1807ea8eb: imul rbx, r11
    rbx = v3331;

    // 0x1807ea8ef: mov rdx, r11
    rdx = v2956;

    // 0x1807ea909: mov r11, rdi
    r11 = v2846;

    // 0x1807ea927: mov rax, r10
    rax = v2861;

    // 0x1807ea92a: sub rax, r8
    rax = t2;

    // 0x1807ea92d: imul rax, rdx
    rax = v3409;

    // 0x1807ea931: mov rbx, rdx
    rbx = v3343;

    // 0x1807ea940: mov r9d, r8d
    r9 = t3;

    // 0x1807ea943: and r9d, eax
    r9 = t4;

    // 0x1807ea94a: lea edi, [r8 + 8]
    rdi = t5;

    // 0x1807ea94e: and edi, eax
    rdi = t6;

    // 0x1807ea950: mov rcx, r8
    rcx = v2805;

    // 0x1807ea953: shr rcx, 0x1b
    rcx = t7;

    // 0x1807ea957: mov r10d, ecx
    r10 = t8;

    // 0x1807ea95a: mov rdx, rcx
    rdx = v3467;

    // 0x1807ea95d: and r10d, eax
    r10 = t9;

    // 0x1807ea96f: setb al
    rax = t10;

    // 0x1807ea972: add ecx, eax
    rcx = t11;

    // 0x1807ea974: mov r13, rdx
    r13 = v3477;

    // 0x1807ea97b: mov rdx, rcx
    rdx = v3514;

    // 0x1807ea97e: shl rdx, 0x1b
    rdx = t12;

    // 0x1807ea982: or rdi, rdx
    rdi = t13;

    // 0x1807ea985: mov rsi, r8
    rsi = v2805;

    // 0x1807ea98f: shr rsi, 0x36
    rsi = t14;

    // 0x1807ea99b: sete dl
    rdx = t15;

    // 0x1807ea99e: and edx, eax
    rdx = t16;

    // 0x1807ea9a0: add edx, esi
    rdx = t17;

    // 0x1807ea9a6: shl rdx, 0x36
    rdx = t18;

    // 0x1807ea9b4: and rdi, r14
    rdi = t19;

    // 0x1807ea9b7: or rdi, rdx
    rdi = t20;

    // 0x1807ea9c8: sub rax, rdi
    rax = t21;

    // 0x1807ea9cf: imul rax, rbx
    rax = v3651;

    // 0x1807ea9ed: lea edx, [r8 + 0xc]
    rdx = t22;

    // 0x1807ea9f1: and edx, r15d
    rdx = t23;

    // 0x1807ea9f7: mov eax, r13d
    rax = t24;

    // 0x1807ea9fa: adc eax, 0
    rax = t25;

    // 0x1807ea9fd: mov ecx, eax
    rcx = t25;

    // 0x1807ea9ff: shl rax, 0x1b
    rax = t26;

    // 0x1807eaa03: or rdx, rax
    rdx = t27;

    // 0x1807eaa06: and ecx, r15d
    rcx = t28;

    // 0x1807eaa0c: mov eax, esi
    rax = t29;

    // 0x1807eaa0e: adc ax, 0
    rax = t30;

    // 0x1807eaa12: movzx eax, ax
    rax = t31;

    // 0x1807eaa15: shl rax, 0x36
    rax = t32;

    // 0x1807eaa19: and rdx, r14
    rdx = t33;

    // 0x1807eaa1c: or rdx, rax
    rdx = t34;

    // 0x1807eaa26: mov rax, qword ptr [rbp - 0x48]
    rax = v3141;

    // 0x1807eaa2d: mov r9, qword ptr [rbp - 0x18]
    r9 = v3085;

    // 0x1807eaa38: mov rsi, rax
    rsi = v3819;

    // 0x1807eaa58: sub rax, rdx
    rax = t35;

    // 0x1807eaa5b: imul rax, rbx
    rax = v3874;

    // 0x1807eaa6e: mov rcx, r9
    rcx = v3823;

    // 0x1807eab3b: mov rax, qword ptr [rbp - 0x48]
    rax = v3141;

    // 0x1807eab46: mov rax, qword ptr [rbp - 0x18]
    rax = v3085;

    // 0x1807eac02: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2805;

    // 0x1807eac09: lea eax, [rdi + 0x10]
    rax = t36;

    // 0x1807eac11: and eax, esi
    rax = t37;

    // 0x1807eac16: mov rdx, rax
    rdx = v4564;

    // 0x1807eac19: mov rax, qword ptr [rbp - 0x10]
    rax = v3477;

    // 0x1807eac1d: adc eax, 0
    rax = t38;

    // 0x1807eac20: mov ecx, eax
    rcx = t38;

    // 0x1807eac22: shl rax, 0x1b
    rax = t39;

    // 0x1807eac26: or rdx, rax
    rdx = t40;

    // 0x1807eac29: and ecx, esi
    rcx = t41;

    // 0x1807eac38: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3187;

    // 0x1807eac40: mov rax, qword ptr [rbp - 0x28]
    rax = v3564;

    // 0x1807eac44: adc ax, 0
    rax = t42;

    // 0x1807eac48: movzx eax, ax
    rax = t43;

    // 0x1807eac4b: shl rax, 0x36
    rax = t44;

    // 0x1807eac59: and rdx, rcx
    rdx = t45;

    // 0x1807eac5c: or rdx, rax
    rdx = t46;

    // 0x1807eac66: mov rcx, rdi
    rcx = v4556;

    // 0x1807eac69: mov eax, ecx
    rax = t47;

    // 0x1807eac6b: shr eax, 2
    rax = t48;

    // 0x1807eac73: and eax, ebx
    rax = t49;

    // 0x1807eac75: imul esi, eax, 0x133b
    rsi = t50;

    // 0x1807eac7e: mov rdi, rax
    rdi = v4694;

    // 0x1807eac88: mov eax, esi
    rax = t50;

    // 0x1807eac8a: shl eax, 0xd
    rax = t51;

    // 0x1807eac8d: mov esi, ecx
    rsi = t52;

    // 0x1807eac8f: shr esi, 0xf
    rsi = t53;

    // 0x1807eac92: and esi, ebx
    rsi = t54;

    // 0x1807eac9a: imul ecx, esi, 0x12c7
    rcx = t55;

    // 0x1807eaca4: shl ecx, 0xd
    rcx = t56;

    // 0x1807eaca7: imul esi, edi, 0x12c7
    rsi = t57;

    // 0x1807eacb0: add ecx, esi
    rcx = t58;

    // 0x1807eacb2: mov esi, ecx
    rsi = t58;

    // 0x1807eacb4: add ecx, eax
    rcx = t59;

    // 0x1807eacbd: lea r10d, [r8 + rcx]
    r10 = t59;

    // 0x1807eacc1: mov rdi, rcx
    rdi = v4810;

    // 0x1807eaccb: mov r14d, r10d
    r14 = t59;

    // 0x1807eacce: sub r10d, eax
    r10 = t59;

    // 0x1807eacd8: sub rax, rdx
    rax = t60;

    // 0x1807eacdb: imul rax, qword ptr [rbp - 8]
    rax = v4862;

    // 0x1807eacf8: and esi, eax
    rsi = t61;

    // 0x1807ead00: mov edx, edi
    rdx = t59;

    // 0x1807ead02: and edx, eax
    rdx = t62;

    // 0x1807ead04: mov esi, edx
    rsi = t62;

    // 0x1807ead06: and r14d, r9d
    r14 = t63;

    // 0x1807ead09: mov eax, r10d
    rax = t59;

    // 0x1807ead0c: and eax, 0x80
    rax = t64;

    // 0x1807ead11: add eax, eax
    rax = t65;

    // 0x1807ead13: neg eax
    rax = t66;

    // 0x1807ead15: add eax, r10d
    rax = t67;

    // 0x1807ead18: add eax, 0x880
    rax = t68;

    // 0x1807ead1d: lea ebx, [r10 + 0x880]
    rbx = t69;

    // 0x1807ead24: and r10d, r9d
    r10 = t70;

    // 0x1807ead27: and ebx, r9d
    rbx = t71;

    // 0x1807ead2a: and eax, r9d
    rax = t72;

    // 0x1807ead2d: mov rdx, r8
    rdx = v4628;

    // 0x1807ead4a: mov r8d, esi
    r8 = t62;

    // 0x1807ead4d: shr r8d, 0xc
    r8 = t73;

    // 0x1807ead51: add r11d, r8d
    r11 = t73;

    // 0x1807ead65: seta r9b
    r9 = t74;

    // 0x1807ead74: add r11d, r9d
    r11 = t75;

    // 0x1807ead77: mov ecx, r11d
    rcx = t75;

    // 0x1807ead7a: and ecx, r12d
    rcx = t76;

    // 0x1807ead7d: mov esi, ecx
    rsi = t76;

    // 0x1807ead85: sub r11d, r13d
    r11 = t75;

    // 0x1807ead88: sub r11d, r15d
    r11 = t75;

    // 0x1807ead8b: mov ecx, r11d
    rcx = t75;

    // 0x1807ead8e: and ecx, r12d
    rcx = t77;

    // 0x1807ead9b: mov ecx, r11d
    rcx = t75;

    // 0x1807ead9e: adc cx, 0
    rcx = t78;

    // 0x1807eada2: shr r10d, 0xb
    r10 = t79;

    // 0x1807eada6: lea r14d, [r10 + r11*2]
    r14 = t80;

    // 0x1807eadaa: and r14d, 0xe4b
    r14 = t81;

    // 0x1807eadb7: seta r12b
    r12 = t82;

    // 0x1807eadbb: add ecx, 0x725
    rcx = t83;

    // 0x1807eadc1: mov edx, ecx
    rdx = t83;

    // 0x1807eadc3: sub ecx, r12d
    rcx = t84;

    // 0x1807eadc6: sub ecx, r14d
    rcx = t85;

    // 0x1807eadc9: mov ebx, ecx
    rbx = t85;

    // 0x1807eadcb: shl ecx, 0xc
    rcx = t86;

    // 0x1807eadce: or ecx, eax
    rcx = t87;

    // 0x1807eadd8: and edx, eax
    rdx = t88;

    // 0x1807eaddd: and ebx, eax
    rbx = t89;

    // 0x1807eade5: mov rax, qword ptr [rbp - 0x60]
    rax = v4628;

    // 0x1807eadf5: seta al
    rax = t90;

    // 0x1807eadf8: add r8d, r9d
    r8 = t91;

    // 0x1807eae02: sete dil
    rdi = t92;

    // 0x1807eae06: and r9b, dil
    r9 = t93;

    // 0x1807eae09: or r9b, al
    r9 = t94;

    // 0x1807eae0c: mov r10d, dword ptr [rbp - 0x58]
    r10 = t62;

    // 0x1807eae10: mov eax, r10d
    rax = t62;

    // 0x1807eae13: shr eax, 0x18
    rax = t95;

    // 0x1807eae16: mov esi, dword ptr [rbp - 0x78]
    rsi = t50;

    // 0x1807eae19: shr esi, 0xd
    rsi = t96;

    // 0x1807eae1c: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4763;

    // 0x1807eae20: shr edx, 0xd
    rdx = t97;

    // 0x1807eae23: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2805;

    // 0x1807eae2a: shr rcx, 0x1c
    rcx = t98;

    // 0x1807eae2e: and ecx, 0x3f
    rcx = t99;

    // 0x1807eae38: imul edi, dword ptr [rbp - 0xb0], 0x133b
    rdi = t100;

    // 0x1807eae42: imul r8d, ecx, 0x12c7
    r8 = t101;

    // 0x1807eae4b: mov ebx, dword ptr [rbp - 0xa8]
    rbx = t61;

    // 0x1807eae54: seta cl
    rcx = t102;

    // 0x1807eae57: mov r11, qword ptr [rbp - 0x1c8]
    r11 = v4694;

    // 0x1807eae5e: lea r11d, [r11 + r11*2]
    r11 = t103;

    // 0x1807eae62: lea edi, [rdi + r11*4]
    rdi = t104;

    // 0x1807eae66: add r8d, edi
    r8 = t105;

    // 0x1807eae69: add edx, esi
    rdx = t106;

    // 0x1807eae6b: add edx, r8d
    rdx = t107;

    // 0x1807eae71: adc edx, ecx
    rdx = t108;

    // 0x1807eae73: mov r8, rdx
    r8 = v5506;

    // 0x1807eae7a: shr r10d, 0x17
    r10 = t109;

    // 0x1807eae7e: lea edi, [rdx*8]
    rdi = t110;

    // 0x1807eae85: or r10b, dil
    r10 = t111;

    // 0x1807eae88: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4628;

    // 0x1807eae91: and r10b, dil
    r10 = t112;

    // 0x1807eae94: lea edi, [r8*4]
    rdi = t113;

    // 0x1807eae9c: or al, dil
    rax = t114;

    // 0x1807eae9f: add al, byte ptr [rbp - 0xac]
    rax = t114;

    // 0x1807eaea5: sub al, r10b
    rax = t114;

    // 0x1807eaea8: add al, r9b
    rax = t115;

    // 0x1807eaeab: mov esi, dword ptr [rbp - 0xe8]
    rsi = t77;

    // 0x1807eaed1: sub al, r15b
    rax = t115;

    // 0x1807eaed4: mov ecx, esi
    rcx = t77;

    // 0x1807eaed6: shr ecx, 0xb
    rcx = t116;

    // 0x1807eaed9: lea edx, [rax + rax]
    rdx = t117;

    // 0x1807eaedc: or cl, dl
    rcx = t118;

    // 0x1807eaede: mov rdx, qword ptr [rbp - 0x178]
    rdx = v2846;

    // 0x1807eaeeb: and cl, dl
    rcx = t119;

    // 0x1807eaeed: mov edi, dword ptr [rbp - 0x70]
    rdi = t88;

    // 0x1807eaef7: seta dl
    rdx = t120;

    // 0x1807eaefa: add r14d, r12d
    r14 = t121;

    // 0x1807eaefd: neg r14d
    r14 = t122;

    // 0x1807eaf07: sete bl
    rbx = t123;

    // 0x1807eaf0a: and r12b, bl
    r12 = t124;

    // 0x1807eaf0d: or r12b, dl
    r12 = t125;

    // 0x1807eaf10: add r12b, cl
    r12 = t126;

    // 0x1807eaf20: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3239;

    // 0x1807eaf32: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3291;

    // 0x1807eaf3d: adc al, 0
    rax = t127;

    // 0x1807eaf3f: sub al, r12b
    rax = t128;

    // 0x1807eaf42: add al, 0x90
    rax = t129;

    // 0x1807eaf44: movzx eax, al
    rax = t130;

    // 0x1807eaf47: shl eax, 0x18
    rax = t131;

    // 0x1807eaf4a: mov ecx, dword ptr [rbp - 0x20]
    rcx = t87;

    // 0x1807eaf52: and ecx, edx
    rcx = t132;

    // 0x1807eaf54: or ecx, eax
    rcx = t133;

    // 0x1807eaf59: mov rax, qword ptr [rbp - 0x98]
    rax = v2805;

    // 0x1807eaf60: lea ecx, [rax + 0x14]
    rcx = t134;

    // 0x1807eaf68: and ecx, eax
    rcx = t135;

    // 0x1807eaf6f: mov rsi, rcx
    rsi = v5852;

    // 0x1807eaf72: setb al
    rax = t136;

    // 0x1807eaf75: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3477;

    // 0x1807eaf79: add ecx, eax
    rcx = t137;

    // 0x1807eaf7b: mov rdx, rcx
    rdx = v5881;

    // 0x1807eaf7e: shl rdx, 0x1b
    rdx = t138;

    // 0x1807eaf82: or rsi, rdx
    rsi = t139;

    // 0x1807eaf8d: sete dl
    rdx = t140;

    // 0x1807eaf90: and edx, eax
    rdx = t141;

    // 0x1807eaf92: add edx, dword ptr [rbp - 0x28]
    rdx = t142;

    // 0x1807eaf95: shl rdx, 0x36
    rdx = t143;

    // 0x1807eafa3: and rsi, rax
    rsi = t144;

    // 0x1807eafa6: or rsi, rdx
    rsi = t145;

    // 0x1807eafa9: mov rdi, rsi
    rdi = v5954;

    // 0x1807eafb3: mov rax, r9
    rax = v5779;

    // 0x1807eafd0: sub rax, rdi
    rax = t146;

    // 0x1807eafd3: imul rax, qword ptr [rbp - 8]
    rax = v6018;

    // 0x1807eafe2: mov r14, r8
    r14 = v5773;

    // 0x1807eb0a1: mov r15, qword ptr [rbp - 0x40]
    r15 = v5779;

    // 0x1807eb0a9: mov r13, qword ptr [rbp - 0x70]
    r13 = v5773;

    // 0x1807eb13e: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3345;

    // 0x1807eb168: mov rax, qword ptr [rbp - 0x98]
    rax = v2805;

    // 0x1807eb16f: lea ecx, [rax + 0x18]
    rcx = t147;

    // 0x1807eb177: and ecx, eax
    rcx = t148;

    // 0x1807eb17e: mov rsi, rcx
    rsi = v6667;

    // 0x1807eb181: setb al
    rax = t149;

    // 0x1807eb184: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3477;

    // 0x1807eb188: add ecx, eax
    rcx = t150;

    // 0x1807eb18a: mov rdx, rcx
    rdx = v6696;

    // 0x1807eb18d: shl rdx, 0x1b
    rdx = t151;

    // 0x1807eb191: or rsi, rdx
    rsi = t152;

    // 0x1807eb19c: sete dl
    rdx = t153;

    // 0x1807eb19f: and edx, eax
    rdx = t154;

    // 0x1807eb1a1: add edx, dword ptr [rbp - 0x28]
    rdx = t155;

    // 0x1807eb1a4: shl rdx, 0x36
    rdx = t156;

    // 0x1807eb1b2: and rsi, rax
    rsi = t157;

    // 0x1807eb1b5: or rsi, rdx
    rsi = t158;

    // 0x1807eb1bf: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3070;

    // 0x1807eb22d: sub rcx, rsi
    rcx = t159;

    // 0x1807eb230: imul rcx, qword ptr [rbp - 8]
    rcx = v6943;

    // 0x1807eb28c: mov rax, rdi
    rax = v6607;

    // 0x1807eb34d: mov rax, qword ptr [rbp - 0x158]
    rax = v6800;

    // 0x1807eb366: mov rax, qword ptr [rbp - 0xf8]
    rax = v3070;

    // 0x1807eb39a: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6607;

    // 0x1807eb3ca: mov r8, rax
    r8 = v7521;

    // 0x1807eb3dc: mov rax, qword ptr [rbp - 0xd8]
    rax = v7099;

    // 0x1807eb3f0: mov r9, r8
    r9 = v7529;

    // 0x1807eb4bd: mov rax, qword ptr [rbp - 0x98]
    rax = v2805;

    // 0x1807eb4c4: lea edx, [rax + 0x1c]
    rdx = t160;

    // 0x1807eb4cc: and edx, eax
    rdx = t161;

    // 0x1807eb4d3: setb al
    rax = t162;

    // 0x1807eb4d6: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3477;

    // 0x1807eb4da: add esi, eax
    rsi = t163;

    // 0x1807eb4dc: mov rcx, rsi
    rcx = v7910;

    // 0x1807eb4df: shl rcx, 0x1b
    rcx = t164;

    // 0x1807eb4e3: or rdx, rcx
    rdx = t165;

    // 0x1807eb4ee: sete cl
    rcx = t166;

    // 0x1807eb4f1: and ecx, eax
    rcx = t167;

    // 0x1807eb4f3: add ecx, dword ptr [rbp - 0x28]
    rcx = t168;

    // 0x1807eb4f6: shl rcx, 0x36
    rcx = t169;

    // 0x1807eb504: and rdx, rax
    rdx = t170;

    // 0x1807eb507: or rdx, rcx
    rdx = t171;

    // 0x1807eb518: sub rax, rdx
    rax = t172;

    // 0x1807eb51b: imul rax, qword ptr [rbp - 8]
    rax = v8003;

    // 0x1807eb531: mov r13, qword ptr [rbp - 0x178]
    r13 = v2846;

    // 0x1807eb559: mov r9, qword ptr [rbp - 0x30]
    r9 = v2833;

    // 0x1807eb55d: mov rsi, r9
    rsi = v8060;

    // 0x1807eb560: xor rsi, rdx
    rsi = t173;

    // 0x1807eb563: imul rsi, rdx
    rsi = t174;

    // 0x1807eb567: mov rcx, rsi
    rcx = v8071;

    // 0x1807eb56a: shr rcx, 0x3c
    rcx = t175;

    // 0x1807eb56e: mov rax, rsi
    rax = v8071;

    // 0x1807eb571: shr rax, 0x20
    rax = t176;

    // 0x1807eb575: shr rax, cl
    rax = t177;

    // 0x1807eb582: mov r8, r9
    r8 = v8060;

    // 0x1807eb585: mov r10, r9
    r10 = v8060;

    // 0x1807eb588: xor r8, rdi
    r8 = t178;

    // 0x1807eb58b: imul r8, rdi
    r8 = t179;

    // 0x1807eb58f: mov rcx, r8
    rcx = v8113;

    // 0x1807eb592: shr rcx, 0x3c
    rcx = t180;

    // 0x1807eb596: mov r9, r8
    r9 = v8113;

    // 0x1807eb599: shr r9, 0x20
    r9 = t181;

    // 0x1807eb59d: shr r9, cl
    r9 = t182;

    // 0x1807eb5a0: xor rax, rsi
    rax = t183;

    // 0x1807eb5a3: imul rax, rdx
    rax = t184;

    // 0x1807eb5a7: xor r9, r8
    r9 = t185;

    // 0x1807eb5aa: imul r9, rdi
    r9 = t186;

    // 0x1807eb5ae: xor r9, rax
    r9 = t187;

    // 0x1807eb5bb: add rdx, r9
    rdx = t188;

    // 0x1807eb5c8: mov rdi, r10
    rdi = v8104;

    // 0x1807eb5cb: xor rdi, rsi
    rdi = t189;

    // 0x1807eb5ce: imul rdi, rsi
    rdi = t190;

    // 0x1807eb5d2: mov rcx, rdi
    rcx = v8192;

    // 0x1807eb5d5: shr rcx, 0x3c
    rcx = t191;

    // 0x1807eb5d9: mov r8, rdi
    r8 = v8192;

    // 0x1807eb5dc: shr r8, 0x20
    r8 = t192;

    // 0x1807eb5e0: shr r8, cl
    r8 = t193;

    // 0x1807eb5e3: xor r8, rdi
    r8 = t194;

    // 0x1807eb5e6: imul r8, rsi
    r8 = t195;

    // 0x1807eb5ea: xor r8, rax
    r8 = t196;

    // 0x1807eb5f7: xor rdi, r8
    rdi = t197;

    // 0x1807eb604: mov r8, r10
    r8 = v8104;

    // 0x1807eb607: xor r8, rsi
    r8 = t198;

    // 0x1807eb60a: imul r8, rsi
    r8 = t199;

    // 0x1807eb60e: mov rcx, r8
    rcx = v8259;

    // 0x1807eb611: shr rcx, 0x3c
    rcx = t200;

    // 0x1807eb615: mov r9, r8
    r9 = v8259;

    // 0x1807eb618: shr r9, 0x20
    r9 = t201;

    // 0x1807eb61c: shr r9, cl
    r9 = t202;

    // 0x1807eb61f: xor r9, r8
    r9 = t203;

    // 0x1807eb622: imul r9, rsi
    r9 = t204;

    // 0x1807eb626: xor r9, rax
    r9 = t205;

    // 0x1807eb633: xor rcx, r9
    rcx = t206;

    // 0x1807eb638: or rcx, rdi
    rcx = t207;

    // 0x1807eb63b: sete sil
    rsi = t208;

    // 0x1807eb649: mov r8, r10
    r8 = v8104;

    // 0x1807eb64c: xor r8, rdi
    r8 = t209;

    // 0x1807eb64f: imul r8, rdi
    r8 = t210;

    // 0x1807eb653: mov rcx, r8
    rcx = v8342;

    // 0x1807eb656: shr rcx, 0x3c
    rcx = t211;

    // 0x1807eb65a: mov r9, r8
    r9 = v8342;

    // 0x1807eb65d: shr r9, 0x20
    r9 = t212;

    // 0x1807eb661: shr r9, cl
    r9 = t213;

    // 0x1807eb664: xor r9, r8
    r9 = t214;

    // 0x1807eb667: imul r9, rdi
    r9 = t215;

    // 0x1807eb66b: xor r9, rax
    r9 = t216;

    // 0x1807eb67e: sete r14b
    r14 = t217;

    // 0x1807eb682: and r14d, esi
    r14 = t218;

    // 0x1807eb685: imul r14, rdx
    r14 = t219;

    // 0x1807eb6be: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3057;

    // 0x1807eb6c2: mov r8, rdx
    r8 = v8471;

    // 0x1807eb6c5: xor r8, rdi
    r8 = v8469;

    // 0x1807eb6cc: mov rcx, r8
    rcx = v8482;

    // 0x1807eb6d3: mov rsi, r8
    rsi = v8482;

    // 0x1807eb6e7: mov r10, rdx
    r10 = v8471;

    // 0x1807eb6ea: mov rbx, rdx
    rbx = v8471;

    // 0x1807eb6ed: xor r10, r9
    r10 = v8511;

    // 0x1807eb6f4: mov rcx, r10
    rcx = v8524;

    // 0x1807eb6fb: mov rdx, r10
    rdx = v8524;

    // 0x1807eb72c: sub r15, r14
    r15 = t220;

    // 0x1807eb72f: mov rcx, qword ptr [rbp - 0x248]
    rcx = v2792;

    // 0x1807eb736: add rcx, r14
    rcx = t221;

    // 0x1807eb740: neg r14
    r14 = t222;

    // 0x1807eb74a: add r15, 0x67aed
    r15 = t223;

    // 0x1807eb751: imul r15, rdi
    r15 = v8647;

    // 0x1807eb778: mov r11, rbx
    r11 = v8515;

    // 0x1807eb77b: mov r8, rbx
    r8 = v8515;

    // 0x1807eb77e: xor r8, rsi
    r8 = v8695;

    // 0x1807eb785: mov rcx, r8
    rcx = v8708;

    // 0x1807eb78c: mov r9, r8
    r9 = v8708;

    // 0x1807eb7c7: mov rdi, r11
    rdi = v8697;

    // 0x1807eb7ca: xor rdi, rsi
    rdi = v8793;

    // 0x1807eb7d1: mov rcx, rdi
    rcx = v8804;

    // 0x1807eb7d8: mov r8, rdi
    r8 = v8804;

    // 0x1807eb80b: mov r8, rsi
    r8 = v8895;

    // 0x1807eb818: mov rdi, r11
    rdi = v8697;

    // 0x1807eb81b: xor rdi, rsi
    rdi = v8899;

    // 0x1807eb822: mov rcx, rdi
    rcx = v8910;

    // 0x1807eb829: mov r9, rdi
    r9 = v8910;

    // 0x1807eb839: mov rbx, r8
    rbx = v8941;

    // 0x1807eb84d: mov r11, r9
    r11 = v8972;

    // 0x1807eb877: mov rsi, r12
    rsi = v8996;

    // 0x1807eb87a: xor rsi, rax
    rsi = v9000;

    // 0x1807eb881: mov rcx, rsi
    rcx = v9011;

    // 0x1807eb888: mov rdx, rsi
    rdx = v9011;

    // 0x1807eb89c: mov r8, r12
    r8 = v8996;

    // 0x1807eb89f: xor r8, rdi
    r8 = v9040;

    // 0x1807eb8a6: mov rcx, r8
    rcx = v9051;

    // 0x1807eb8ad: mov r9, r8
    r9 = v9051;

    // 0x1807eb8b4: shr r9, cl
    r9 = v9066;

    // 0x1807eb8d5: mov r8, rax
    r8 = v9111;

    // 0x1807eb8e9: mov rsi, r12
    rsi = v8996;

    // 0x1807eb8ec: xor rsi, rax
    rsi = v9131;

    // 0x1807eb8f3: mov rcx, rsi
    rcx = v9142;

    // 0x1807eb8fa: mov rdi, rsi
    rdi = v9142;

    // 0x1807eb91b: mov r9, rax
    r9 = v9191;

    // 0x1807eb92f: mov rsi, r12
    rsi = v8996;

    // 0x1807eb932: xor rsi, rax
    rsi = v9211;

    // 0x1807eb939: mov rcx, rsi
    rcx = v9222;

    // 0x1807eb940: mov rdi, rsi
    rdi = v9222;

    // 0x1807eb961: mov rsi, rax
    rsi = v9271;

    // 0x1807eb96b: sub r14, r15
    r14 = t224;

    // 0x1807eb97b: add rdi, r14
    rdi = t225;

    // 0x1807eb989: mov rax, r13
    rax = v8028;

    // 0x1807eb999: mov rbx, qword ptr [rbp - 0x170]
    rbx = v2914;

    // 0x1807eb9a2: sub r14, rdi
    r14 = v9291;

    // 0x1807eb9af: add rdi, r14
    rdi = t226;

    // 0x1807eb9c0: mov r10, rdi
    r10 = v9389;

    // 0x1807eb9c3: mov rcx, r9
    rcx = v9198;

    // 0x1807eb9c6: or rcx, r8
    rcx = v9118;

    // 0x1807eb9c9: or rcx, rsi
    rcx = v9278;

    // 0x1807eb9da: mov rax, qword ptr [rbp - 0x60]
    rax = v4628;

    // 0x1807eb9de: mov r9, rax
    r9 = v9415;

    // 0x1807eb9e1: xor r9, rsi
    r9 = v9413;

    // 0x1807eb9e8: mov rcx, r9
    rcx = v9426;

    // 0x1807eb9ef: mov r8, r9
    r8 = v9426;

    // 0x1807eba0a: mov r13, rax
    r13 = v9415;

    // 0x1807eba0d: xor r13, r9
    r13 = v9466;

    // 0x1807eba14: mov rcx, r13
    rcx = v9477;

    // 0x1807eba1b: mov rsi, r13
    rsi = v9477;

    // 0x1807eba3c: mov rdi, rcx
    rdi = v9526;

    // 0x1807eba50: mov r13, rax
    r13 = v9415;

    // 0x1807eba53: xor r13, r9
    r13 = v9546;

    // 0x1807eba5a: mov rcx, r13
    rcx = v9557;

    // 0x1807eba61: mov r8, r13
    r8 = v9557;

    // 0x1807eba7f: xor rax, r9
    rax = v9604;

    // 0x1807eba86: mov rcx, rax
    rcx = v9613;

    // 0x1807eba8d: mov r13, rax
    r13 = v9613;

    // 0x1807ebac9: mov rax, rcx
    rax = v9644;

    // 0x1807ebae2: mov r8, r12
    r8 = v8996;

    // 0x1807ebae5: xor r8, rsi
    r8 = v9725;

    // 0x1807ebaec: mov rcx, r8
    rcx = v9736;

    // 0x1807ebaf3: mov rdi, r8
    rdi = v9736;

    // 0x1807ebb00: mov rcx, rbx
    rcx = v9349;

    // 0x1807ebb1d: lea rax, [r14 + rdi]
    rax = t227;

    // 0x1807ebb28: sub rax, r10
    rax = v9816;

    // 0x1807ebb35: add r8, rax
    r8 = t228;

    // 0x1807ebb47: mov r9, r14
    r9 = v9358;

    // 0x1807ebb4a: sub r9, rax
    r9 = v9864;

    // 0x1807ebb57: mov r10, qword ptr [rbp - 0x38]
    r10 = v3005;

    // 0x1807ebb5b: mov r13, r10
    r13 = v9876;

    // 0x1807ebb5e: xor r13, r11
    r13 = t229;

    // 0x1807ebb61: imul r13, r11
    r13 = t230;

    // 0x1807ebb65: mov rcx, r13
    rcx = v9887;

    // 0x1807ebb68: shr rcx, 0x3c
    rcx = t231;

    // 0x1807ebb6c: mov rdx, r13
    rdx = v9887;

    // 0x1807ebb6f: shr rdx, 0x20
    rdx = t232;

    // 0x1807ebb73: shr rdx, cl
    rdx = t233;

    // 0x1807ebb80: add rdi, r9
    rdi = t234;

    // 0x1807ebb83: xor rdx, r13
    rdx = t235;

    // 0x1807ebb86: imul rdx, r11
    rdx = t236;

    // 0x1807ebb94: mov r13, r10
    r13 = v9876;

    // 0x1807ebb97: xor r13, r11
    r13 = t237;

    // 0x1807ebb9a: imul r13, r11
    r13 = t238;

    // 0x1807ebb9e: mov rcx, r13
    rcx = v9948;

    // 0x1807ebba1: shr rcx, 0x3c
    rcx = t239;

    // 0x1807ebba5: mov r9, r13
    r9 = v9948;

    // 0x1807ebba8: shr r9, 0x20
    r9 = t240;

    // 0x1807ebbac: shr r9, cl
    r9 = t241;

    // 0x1807ebbaf: xor r9, r13
    r9 = t242;

    // 0x1807ebbb2: imul r9, r11
    r9 = t243;

    // 0x1807ebbb6: xor r9, rdx
    r9 = t244;

    // 0x1807ebbc3: mov rax, r10
    rax = v9876;

    // 0x1807ebbc6: xor rax, r11
    rax = t245;

    // 0x1807ebbc9: imul rax, r11
    rax = t246;

    // 0x1807ebbcd: mov rcx, rax
    rcx = v10006;

    // 0x1807ebbd0: shr rcx, 0x3c
    rcx = t247;

    // 0x1807ebbd4: mov r13, rax
    r13 = v10006;

    // 0x1807ebbd7: shr r13, 0x20
    r13 = t248;

    // 0x1807ebbdb: shr r13, cl
    r13 = t249;

    // 0x1807ebbe8: xor rcx, r9
    rcx = t250;

    // 0x1807ebbeb: xor r13, rax
    r13 = t251;

    // 0x1807ebbee: imul r13, r11
    r13 = t252;

    // 0x1807ebbf2: xor r13, rdx
    r13 = t253;

    // 0x1807ebbff: xor rax, r13
    rax = t254;

    // 0x1807ebc1e: or rax, rcx
    rax = t255;

    // 0x1807ebc21: sete r9b
    r9 = t256;

    // 0x1807ebc2f: mov r11, r10
    r11 = v9876;

    // 0x1807ebc32: xor r11, rax
    r11 = t257;

    // 0x1807ebc35: imul r11, rax
    r11 = t258;

    // 0x1807ebc39: mov rcx, r11
    rcx = v10119;

    // 0x1807ebc3c: shr rcx, 0x3c
    rcx = t259;

    // 0x1807ebc40: mov r13, r11
    r13 = v10119;

    // 0x1807ebc43: shr r13, 0x20
    r13 = t260;

    // 0x1807ebc47: shr r13, cl
    r13 = t261;

    // 0x1807ebc4a: xor r13, r11
    r13 = t262;

    // 0x1807ebc4d: imul r13, rax
    r13 = t263;

    // 0x1807ebc54: xor r13, rdx
    r13 = t264;

    // 0x1807ebc66: sete sil
    rsi = t265;

    // 0x1807ebc74: mov r11, r10
    r11 = v9876;

    // 0x1807ebc77: xor r11, rax
    r11 = t266;

    // 0x1807ebc7a: imul r11, rax
    r11 = t267;

    // 0x1807ebc7e: mov rcx, r11
    rcx = v10203;

    // 0x1807ebc81: shr rcx, 0x3c
    rcx = t268;

    // 0x1807ebc85: mov r13, r11
    r13 = v10203;

    // 0x1807ebc88: shr r13, 0x20
    r13 = t269;

    // 0x1807ebc8c: shr r13, cl
    r13 = t270;

    // 0x1807ebc95: xor r13, r11
    r13 = t271;

    // 0x1807ebc98: imul r13, rax
    r13 = t272;

    // 0x1807ebc9c: xor r13, rdx
    r13 = t273;

    // 0x1807ebc9f: add r13, r14
    r13 = t274;

    // 0x1807ebca2: sub r13, qword ptr [rbp - 0x1e0]
    r13 = v10259;

    // 0x1807ebca9: sub r13, r8
    r13 = v10267;

    // 0x1807ebcac: sub r13, rdi
    r13 = v10275;

    // 0x1807ebcb9: add rax, r13
    rax = t275;

    // 0x1807ebcbc: add r15, qword ptr [rbp - 0x1c0]
    r15 = t276;

    // 0x1807ebcc3: add r15, qword ptr [rbp - 0x110]
    r15 = v10301;

    // 0x1807ebcca: add r15, qword ptr [rbp - 0x180]
    r15 = v10309;

    // 0x1807ebcd1: add r15, rdi
    r15 = v10317;

    // 0x1807ebcde: add rcx, r15
    rcx = t277;

    // 0x1807ebcec: add rcx, rax
    rcx = v10335;

    // 0x1807ebcf6: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v2807;

    // 0x1807ebcfd: sub r10, rdx
    r10 = t278;

    // 0x1807ebd00: mov r15, qword ptr [rbp - 0xe8]
    r15 = v8941;

    // 0x1807ebd07: mov rcx, r15
    rcx = v10387;

    // 0x1807ebd0a: mov r11, qword ptr [rbp - 0x1b8]
    r11 = v8584;

    // 0x1807ebd11: or rcx, r11
    rcx = v10391;

    // 0x1807ebd14: imul rcx, r10
    rcx = v10379;

    // 0x1807ebd18: mov r13, qword ptr [rbp - 0x170]
    r13 = v9769;

    // 0x1807ebd1f: mov rax, r13
    rax = v10404;

    // 0x1807ebd22: mov r8, qword ptr [rbp - 0xe0]
    r8 = v9376;

    // 0x1807ebd29: or rax, r8
    rax = v10408;

    // 0x1807ebd36: imul rdi, rdx
    rdi = t279;

    // 0x1807ebd3a: sub rdi, rcx
    rdi = t280;

    // 0x1807ebd41: add rdi, rcx
    rdi = v10400;

    // 0x1807ebd44: add rdx, rdi
    rdx = t281;

    // 0x1807ebd47: or rsi, qword ptr [rbp - 0x78]
    rsi = v10082;

    // 0x1807ebd4b: neg rdi
    rdi = t282;

    // 0x1807ebd59: add rdi, rdx
    rdi = v10443;

    // 0x1807ebd63: mov rax, qword ptr [rbp - 0x10]
    rax = v8771;

    // 0x1807ebd6a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8682;

    // 0x1807ebd6e: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8437;

    // 0x1807ebd87: mov r10, qword ptr [rbp - 0x80]
    r10 = v3044;

    // 0x1807ebd8b: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2833;

    // 0x1807ebd8f: sub rbx, r10
    rbx = t283;

    // 0x1807ebd92: or rsi, r8
    rsi = v10408;

    // 0x1807ebd9c: mov rax, r8
    rax = v10408;

    // 0x1807ebda2: or rcx, rsi
    rcx = v10557;

    // 0x1807ebda5: or rcx, r13
    rcx = v10404;

    // 0x1807ebda8: mov r8, rcx
    r8 = v10586;

    // 0x1807ebdb5: mov rdi, r12
    rdi = v8996;

    // 0x1807ebdb8: xor rdi, rdx
    rdi = v10595;

    // 0x1807ebdbf: mov rcx, rdi
    rcx = v10606;

    // 0x1807ebdc6: mov rsi, rdi
    rsi = v10606;

    // 0x1807ebdd4: mov rbx, r8
    rbx = v10635;

    // 0x1807ebde1: xor r12, r8
    r12 = v10641;

    // 0x1807ebde8: mov rcx, r12
    rcx = v10650;

    // 0x1807ebdef: mov r14, r12
    r14 = v10650;

    // 0x1807ebe17: mov r12, r14
    r12 = v10701;

    // 0x1807ebe32: mov rcx, qword ptr [rbp - 0x138]
    rcx = v2992;

    // 0x1807ebe39: imul r14, rcx
    r14 = t284;

    // 0x1807ebe3d: mov rdi, qword ptr [rbp - 0x140]
    rdi = v2966;

    // 0x1807ebe44: sub rcx, rdi
    rcx = t285;

    // 0x1807ebe47: imul rcx, r11
    rcx = v10735;

    // 0x1807ebe4b: add rdi, rcx
    rdi = t286;

    // 0x1807ebe4e: sub r14, rdi
    r14 = t287;

    // 0x1807ebe55: lea rsi, [rdi + r14]
    rsi = v10747;

    // 0x1807ebe59: mov r8, rdi
    r8 = v10747;

    // 0x1807ebe66: sub rdi, rsi
    rdi = t288;

    // 0x1807ebe69: sub rdx, rsi
    rdx = t289;

    // 0x1807ebe70: add r14, rdi
    r14 = v10789;

    // 0x1807ebe73: sub rdx, rdi
    rdx = v10781;

    // 0x1807ebe80: add rsi, rdx
    rsi = t290;

    // 0x1807ebe83: add r8, r14
    r8 = v10769;

    // 0x1807ebe86: add r14, rcx
    r14 = v10743;

    // 0x1807ebe8d: add r8, rsi
    r8 = v10819;

    // 0x1807ebe90: add r14, rsi
    r14 = v10827;

    // 0x1807ebe93: neg r14
    r14 = t291;

    // 0x1807ebe96: mov r15, qword ptr [rbp - 0x1b0]
    r15 = v10451;

    // 0x1807ebea1: add r14, r8
    r14 = v10839;

    // 0x1807ebeb3: add rbx, r10
    rbx = v10545;

    // 0x1807ebecb: mov r14, qword ptr [rbp - 0x150]
    r14 = v3018;

    // 0x1807ebed2: imul rdx, r14
    rdx = t292;

    // 0x1807ebed6: mov r9d, edx
    r9 = t293;

    // 0x1807ebede: and r9d, ebx
    r9 = t294;

    // 0x1807ebee1: shl r9d, 3
    r9 = t295;

    // 0x1807ebee5: mov esi, edx
    rsi = t296;

    // 0x1807ebee7: and esi, 0x7fe000
    rsi = t297;

    // 0x1807ebeed: lea esi, [r9 + rsi*8]
    rsi = t298;

    // 0x1807ebef1: mov rdi, rdx
    rdi = v10931;

    // 0x1807ebef4: shr rdi, 0x1a
    rdi = t299;

    // 0x1807ebef8: mov r8d, edi
    r8 = t300;

    // 0x1807ebefb: and r8d, ebx
    r8 = t301;

    // 0x1807ebefe: shl r8d, 3
    r8 = t302;

    // 0x1807ebf02: mov r10d, edx
    r10 = t303;

    // 0x1807ebf05: shr r10d, 0x17
    r10 = t304;

    // 0x1807ebf09: and r10d, 7
    r10 = t305;

    // 0x1807ebf0d: mov r11d, edi
    r11 = t306;

    // 0x1807ebf10: and r11d, 0x7fe000
    r11 = t307;

    // 0x1807ebf17: lea ebx, [r8 + r11*8]
    rbx = t308;

    // 0x1807ebf1b: or r10d, ebx
    r10 = t309;

    // 0x1807ebf21: adc r10d, 0
    r10 = t310;

    // 0x1807ebf25: mov r9d, r10d
    r9 = t310;

    // 0x1807ebf28: shl r10, 0x1a
    r10 = t311;

    // 0x1807ebf2c: or rsi, r10
    rsi = t312;

    // 0x1807ebf35: and r9d, r10d
    r9 = t313;

    // 0x1807ebf38: shr rdx, 0x34
    rdx = t314;

    // 0x1807ebf3c: shr edi, 0x17
    rdi = t315;

    // 0x1807ebf3f: and edi, 7
    rdi = t316;

    // 0x1807ebf48: seta r10b
    r10 = t317;

    // 0x1807ebf4f: lea edx, [rdi + rdx*8]
    rdx = t318;

    // 0x1807ebf52: adc r10d, edx
    r10 = t319;

    // 0x1807ebf5f: and rdx, rsi
    rdx = t320;

    // 0x1807ebf62: shl r10, 0x34
    r10 = t321;

    // 0x1807ebf66: or rdx, r10
    rdx = t322;

    // 0x1807ebf73: imul rsi, rdx
    rsi = t323;

    // 0x1807ebf77: mov r8, qword ptr [rbp - 0x88]
    r8 = v2979;

    // 0x1807ebf7e: sub rsi, r8
    rsi = v11167;

    // 0x1807ebf81: mov rdx, rax
    rdx = v10575;

    // 0x1807ebf96: sub rdi, rsi
    rdi = v11189;

    // 0x1807ebf9d: add rdi, rsi
    rdi = v11183;

    // 0x1807ebfa0: add r8, rdi
    r8 = v11205;

    // 0x1807ebfaa: add rdi, r8
    rdi = v11213;

    // 0x1807ebfb4: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8771;

    // 0x1807ebfb8: or rsi, qword ptr [rbp - 0xd8]
    rsi = v11252;

    // 0x1807ebfc3: or rsi, qword ptr [rbp - 0x28]
    rsi = v11261;

    // 0x1807ebfc7: or rsi, qword ptr [rbp - 0x118]
    rsi = v11268;

    // 0x1807ebfce: or rsi, r13
    rsi = v11275;

    // 0x1807ebfdb: imul rax, rsi
    rax = v11289;

    // 0x1807ebfec: imul rsi, qword ptr [rbp - 0x38]
    rsi = v3005;

    // 0x1807ebff8: mov rax, rdx
    rax = v11181;

    // 0x1807ec033: add rcx, r14
    rcx = v10929;

    // 0x1807ec036: sub rdx, r14
    rdx = t324;

    // 0x1807ec043: add rax, rdi
    rax = v11378;

    // 0x1807ec046: add rax, rdx
    rax = t325;

    // 0x1807ec04d: add rcx, rax
    rcx = v11362;

    // 0x1807ec050: sub rdi, rax
    rdi = v11332;

    // 0x1807ec057: add rdi, rcx
    rdi = v11400;

    // 0x1807ec07b: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3853;

    // 0x1807ec093: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3085;

    // 0x1807ec0c1: mov r12, rdx
    r12 = v11489;

    // 0x1807ec0ce: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3141;

    // 0x1807ec0d9: mov rbx, r10
    rbx = v11576;

    // 0x1807ec12a: mov rdx, r11
    rdx = v11450;

    // 0x1807ec139: mov rdx, r11
    rdx = v11450;

    // 0x1807ec19d: mov r13, r11
    r13 = v11450;

    // 0x1807ec21c: or r8, r12
    r8 = v12149;

    // 0x1807ec21f: mov rdi, qword ptr [rbp - 0x188]
    rdi = v9682;

    // 0x1807ec22d: mov rax, qword ptr [rbp - 0x78]
    rax = v10082;

    // 0x1807ec248: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v10234;

    // 0x1807ec24f: mov rdx, r9
    rdx = v12189;

    // 0x1807ec252: or rdx, rax
    rdx = v12187;

    // 0x1807ec262: mov r10, qword ptr [rbp - 0xb8]
    r10 = v9271;

    // 0x1807ec269: or r10, qword ptr [rbp - 0xc0]
    r10 = v9111;

    // 0x1807ec272: or r10, qword ptr [rbp - 0xc8]
    r10 = v9191;

    // 0x1807ec27f: or rdi, rdx
    rdi = v12193;

    // 0x1807ec290: add rdx, qword ptr [rbp - 0x1a0]
    rdx = t326;

    // 0x1807ec297: imul rdx, rdi
    rdx = v12261;

    // 0x1807ec29b: add rdx, rcx
    rdx = t327;

    // 0x1807ec2b6: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3044;

    // 0x1807ec2ba: sub rsi, rcx
    rsi = t328;

    // 0x1807ec2c7: add rdx, rsi
    rdx = t329;

    // 0x1807ec2ca: mov rsi, qword ptr [rbp - 0x30]
    rsi = v10888;

    // 0x1807ec2ce: or rsi, r9
    rsi = v12189;

    // 0x1807ec2d1: or rsi, rax
    rsi = v12187;

    // 0x1807ec2d4: or rsi, qword ptr [rbp - 0x170]
    rsi = v12330;

    // 0x1807ec2db: imul rsi, rdx
    rsi = v12313;

    // 0x1807ec2ec: add rax, rsi
    rax = t330;

    // 0x1807ec2f6: mov rax, qword ptr [rbp - 0xe8]
    rax = v8941;

    // 0x1807ec2fd: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3057;

    // 0x1807ec328: add rdx, rcx
    rdx = v12379;

    // 0x1807ec332: sub rsi, rcx
    rsi = v12393;

    // 0x1807ec33c: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3141;

    // 0x1807ec340: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6607;

    // 0x1807ec34a: mov r8, qword ptr [rbp - 0x40]
    r8 = v5779;

    // 0x1807ec352: mov r14, qword ptr [rbp - 0x70]
    r14 = v5773;

    // 0x1807ec356: mov r9, qword ptr [rbp - 0x18]
    r9 = v3085;

    // 0x1807ec398: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5506;

    // 0x1807ec39c: shl edx, 0x1a
    rdx = t331;

    // 0x1807ec39f: add edx, dword ptr [rbp - 0x58]
    rdx = t332;

    // 0x1807ec3a2: mov r11, rdx
    r11 = v12586;

    // 0x1807ec3a9: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7529;

    // 0x1807ec3d8: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4628;

    // 0x1807ec3f8: lea r8d, [rax + r11]
    r8 = t332;

    // 0x1807ec408: mov r15, rdx
    r15 = v12683;

    // 0x1807ec412: mov rdx, rax
    rdx = v12774;

    // 0x1807ec425: mov rax, qword ptr [rbp - 0x190]
    rax = v4810;

    // 0x1807ec430: sub r8d, esi
    r8 = t332;

    // 0x1807ec435: add ecx, r8d
    rcx = t332;

    // 0x1807ec438: sub ecx, eax
    rcx = t332;

    // 0x1807ec441: sub r8d, eax
    r8 = t332;

    // 0x1807ec444: mov eax, r8d
    rax = t332;

    // 0x1807ec455: mov esi, ecx
    rsi = t332;

    // 0x1807ec457: sub esi, r8d
    rsi = t332;

    // 0x1807ec45a: mov r13d, esi
    r13 = t332;

    // 0x1807ec45d: and esi, 0xfb7a15
    rsi = t333;

    // 0x1807ec463: add esi, esi
    rsi = t334;

    // 0x1807ec468: lea r9d, [rcx + r8]
    r9 = t332;

    // 0x1807ec46c: add r9d, 0x4fb7a15
    r9 = t335;

    // 0x1807ec473: mov r11d, r9d
    r11 = t335;

    // 0x1807ec476: sub r9d, esi
    r9 = t336;

    // 0x1807ec479: mov rsi, r14
    rsi = v12456;

    // 0x1807ec488: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5779;

    // 0x1807ec4a2: mov r14, qword ptr [rbp - 0x90]
    r14 = v6607;

    // 0x1807ec4cb: mov r8, qword ptr [rbp - 0x80]
    r8 = v12494;

    // 0x1807ec4e6: mov r12, qword ptr [rbp - 0x38]
    r12 = v12586;

    // 0x1807ec4ea: and r12d, eax
    r12 = t337;

    // 0x1807ec500: mov rdx, qword ptr [rbp - 0x68]
    rdx = v12663;

    // 0x1807ec510: mov rdx, qword ptr [rbp - 8]
    rdx = v12737;

    // 0x1807ec51d: mov rdx, qword ptr [rbp - 0x198]
    rdx = v12774;

    // 0x1807ec52c: and ecx, eax
    rcx = t338;

    // 0x1807ec53a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12862;

    // 0x1807ec53e: and ecx, eax
    rcx = t339;

    // 0x1807ec544: and r13d, eax
    r13 = t340;

    // 0x1807ec54e: and r11d, eax
    r11 = t341;

    // 0x1807ec558: and r9d, eax
    r9 = t342;

    // 0x1807ec577: mov r13, rdx
    r13 = v13351;

    // 0x1807ec583: mov r9, rdx
    r9 = v13377;

    // 0x1807ec5a0: mov rdi, rcx
    rdi = v13421;

    // 0x1807ec5af: mov r15, r8
    r15 = v13072;

    // 0x1807ec5c5: mov rbx, r13
    rbx = v13358;

    // 0x1807ec5c8: mov rax, qword ptr [rbp - 0x48]
    rax = v12999;

    // 0x1807ec5ee: mov r12, qword ptr [rbp - 0x40]
    r12 = v5779;

    // 0x1807ec5fa: mov rdx, qword ptr [rbp - 0x28]
    rdx = v11576;

    // 0x1807ec609: mov rdi, r9
    rdi = v13379;

    // 0x1807ec647: mov r14, qword ptr [rbp - 0x1d8]
    r14 = v13088;

    // 0x1807ec66f: mov rax, qword ptr [rbp - 0xa8]
    rax = v7529;

    // 0x1807ec682: mov rax, qword ptr [rbp - 0x50]
    rax = v5506;

    // 0x1807ec686: shr eax, 1
    rax = t343;

    // 0x1807ec688: and eax, 0x1f
    rax = t344;

    // 0x1807ec6ac: mov r12, qword ptr [rbp - 0x68]
    r12 = v13152;

    // 0x1807ec6bd: mov rax, qword ptr [rbp - 0x120]
    rax = v12973;

    // 0x1807ec6c6: mov r8, rdi
    r8 = v13586;

    // 0x1807ec6d3: mov rdi, qword ptr [rbp - 0x180]
    rdi = v13421;

    // 0x1807ec6df: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5773;

    // 0x1807ec740: mov r9, r12
    r9 = v13835;

    // 0x1807ec74a: mov r10, qword ptr [rbp - 0x90]
    r10 = v13388;

    // 0x1807ec756: mov r15, rdi
    r15 = v13882;

    // 0x1807ec759: mov r8, qword ptr [rbp - 0x188]
    r8 = v13453;

    // 0x1807ec76d: mov rsi, qword ptr [rbp - 0x148]
    rsi = v13644;

    // 0x1807ec776: mov rax, qword ptr [rbp - 0x88]
    rax = v13693;

    // 0x1807ec781: mov r14, rdx
    r14 = v14122;

    // 0x1807ec784: mov r12, r11
    r12 = v13845;

    // 0x1807ec7c4: mov ebx, dword ptr [rbp - 0xd0]
    rbx = t345;

    // 0x1807ec7e6: mov r11, qword ptr [rbp - 0x48]
    r11 = v13490;

    // 0x1807ec7ed: mov r14, qword ptr [rbp - 0x60]
    r14 = v4628;

    // 0x1807ec7f5: mov rdi, qword ptr [rbp - 8]
    rdi = v13184;

    // 0x1807ec80b: mov r8, qword ptr [rbp - 0x18]
    r8 = v13815;

    // 0x1807ec818: mov r13, rcx
    r13 = v13935;

    // 0x1807ec81e: mov r10, qword ptr [rbp - 0x70]
    r10 = v14019;

    // 0x1807ec822: mov r15, qword ptr [rbp - 0x68]
    r15 = v14177;

    // 0x1807ec83e: mov rdi, rax
    rdi = v14405;

    // 0x1807ec86b: seta al
    rax = t346;

    // 0x1807ec87f: mov rax, qword ptr [rbp - 0x138]
    rax = v13517;

    // 0x1807ec886: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v13716;

    // 0x1807ec8a1: mov rax, qword ptr [rbp - 0x40]
    rax = v13991;

    // 0x1807ec8a5: mov rbx, r8
    rbx = v14341;

    // 0x1807ec8b5: mov r8, r10
    r8 = v14371;

    // 0x1807ec8b8: mov r10, r15
    r10 = v14373;

    // 0x1807ec8be: mov r15, r9
    r15 = v14271;

    // 0x1807ec8dc: mov r11, qword ptr [rbp - 0x50]
    r11 = v5506;

    // 0x1807ec8ff: mov rcx, qword ptr [rbp - 0x130]
    rcx = v13751;

    // 0x1807ec906: mov r12, qword ptr [rbp - 0x118]
    r12 = v13780;

    // 0x1807ec90d: lea r9d, [rcx + r12]
    r9 = t344;

    // 0x1807ec911: add r9d, ebx
    r9 = t344;

    // 0x1807ec914: add r9d, r14d
    r9 = t344;

    // 0x1807ec917: mov rdx, qword ptr [rbp - 0x58]
    rdx = v13845;

    // 0x1807ec91b: sub r9d, edx
    r9 = t344;

    // 0x1807ec925: sub r9d, r13d
    r9 = t344;

    // 0x1807ec928: add r9d, eax
    r9 = t344;

    // 0x1807ec92b: mov rdi, r8
    rdi = v14567;

    // 0x1807ec92e: sub r9d, edi
    r9 = t344;

    // 0x1807ec937: add r9d, esi
    r9 = t344;

    // 0x1807ec93a: sub r9d, r10d
    r9 = t344;

    // 0x1807ec93d: sub r9d, r15d
    r9 = t344;

    // 0x1807ec944: mov r14, qword ptr [rbp - 8]
    r14 = v14405;

    // 0x1807ec948: sub r9d, r14d
    r9 = t344;

    // 0x1807ec94b: add r9d, dword ptr [rbp - 0x30]
    r9 = t347;

    // 0x1807ec955: sub r9d, ecx
    r9 = t347;

    // 0x1807ec958: sub r9d, r11d
    r9 = t347;

    // 0x1807ec95b: mov eax, r9d
    rax = t347;

    // 0x1807ec963: and eax, ebx
    rax = t348;

    // 0x1807ec96d: mov r8d, dword ptr [rbp - 0xb8]
    r8 = t338;

    // 0x1807ec984: mov rax, qword ptr [rbp - 0x18]
    rax = v13815;

    // 0x1807ec988: lea r8d, [r12 + rax]
    r8 = t344;

    // 0x1807ec98c: add r8d, dword ptr [rbp - 0xfc]
    r8 = t344;

    // 0x1807ec993: mov rax, qword ptr [rbp - 0x10]
    rax = v13260;

    // 0x1807ec997: shr eax, 0x1a
    rax = t349;

    // 0x1807ec99a: sub r8d, edx
    r8 = t344;

    // 0x1807ec99d: sub r8d, r13d
    r8 = t344;

    // 0x1807ec9a0: add r8d, dword ptr [rbp - 0x40]
    r8 = t344;

    // 0x1807ec9a4: sub r8d, edi
    r8 = t344;

    // 0x1807ec9a7: add r8d, esi
    r8 = t344;

    // 0x1807ec9aa: sub r8d, r10d
    r8 = t344;

    // 0x1807ec9ad: sub r8d, r15d
    r8 = t344;

    // 0x1807ec9b0: sub r8d, r14d
    r8 = t344;

    // 0x1807ec9ba: mov r15d, r8d
    r15 = t344;

    // 0x1807ec9bd: sub r15d, r11d
    r15 = t344;

    // 0x1807ec9c0: lea r12d, [rax + r15*2]
    r12 = t350;

    // 0x1807ec9cb: sub r9d, ebx
    r9 = t347;

    // 0x1807ec9d3: and r8d, eax
    r8 = t351;

    // 0x1807ec9d6: mov ecx, r15d
    rcx = t344;

    // 0x1807ec9d9: and ecx, eax
    rcx = t352;

    // 0x1807ec9e5: sub r9d, r12d
    r9 = t347;

    // 0x1807ec9e8: mov ecx, r9d
    rcx = t347;

    // 0x1807ec9eb: and ecx, eax
    rcx = t353;

    // 0x1807ec9f3: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v13279;

    // 0x1807ec9fa: mov edx, dword ptr [rbp - 0x104]
    rdx = t341;

    // 0x1807eca02: mov r13d, r9d
    r13 = t347;

    // 0x1807eca05: adc r13d, 0xd
    r13 = t354;

    // 0x1807eca0b: mov rax, qword ptr [rbp - 0x80]
    rax = v13313;

    // 0x1807eca11: seta sil
    rsi = t355;

    // 0x1807eca1b: shr ecx, 0x1a
    rcx = t356;

    // 0x1807eca1e: lea edx, [rcx + r9*2]
    rdx = t357;

    // 0x1807eca22: and edx, 0x1b
    rdx = t358;

    // 0x1807eca2b: mov ecx, r13d
    rcx = t354;

    // 0x1807eca2e: sub r13d, esi
    r13 = t359;

    // 0x1807eca31: sub r13d, edx
    r13 = t360;

    // 0x1807eca34: mov edx, r13d
    rdx = t360;

    // 0x1807eca37: shl r13, 0x1b
    r13 = t361;

    // 0x1807eca3b: or rax, r13
    rax = t362;

    // 0x1807eca48: and ecx, r13d
    rcx = t363;

    // 0x1807eca51: and edx, r13d
    rdx = t364;

    // 0x1807eca8e: mov rax, qword ptr [rbp - 0x120]
    rax = v12973;

    // 0x1807eca95: mov rcx, qword ptr [rbp - 0x180]
    rcx = v13421;

    // 0x1807ecaba: mov r13, rdi
    r13 = v15314;

    // 0x1807ecb66: mov rcx, qword ptr [rbp - 0x18]
    rcx = v13815;

    // 0x1807ecb6a: mov rsi, qword ptr [rbp - 0x28]
    rsi = v14156;

    // 0x1807ecbbb: mov rcx, qword ptr [rbp - 0x40]
    rcx = v13991;

    // 0x1807ecbbf: mov r11, qword ptr [rbp - 0x48]
    r11 = v14384;

    // 0x1807ecc11: mov r11, r9
    r11 = v15810;

    // 0x1807ecc1d: seta bl
    rbx = t365;

    // 0x1807ecc26: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v14592;

    // 0x1807ecc3d: or edi, ebx
    rdi = t366;

    // 0x1807ecc68: mov r14d, dword ptr [rbp - 0x200]
    r14 = t348;

    // 0x1807ecc76: seta bl
    rbx = t367;

    // 0x1807ecc79: mov eax, dword ptr [rbp - 0x30]
    rax = t368;

    // 0x1807ecc7c: add r15d, eax
    r15 = t369;

    // 0x1807ecc88: sete sil
    rsi = t370;

    // 0x1807ecc8c: and esi, eax
    rsi = t371;

    // 0x1807ecc8e: or esi, ebx
    rsi = t372;

    // 0x1807ecc9c: mov rcx, qword ptr [rbp - 0x330]
    rcx = v3388;

    // 0x1807ecca3: mov r8, qword ptr [rbp - 0x328]
    r8 = v3417;

    // 0x1807eccaa: mov r10, qword ptr [rbp - 0x98]
    r10 = v2805;

    // 0x1807eccc8: mov r8d, dword ptr [rbp - 0xfc]
    r8 = t353;

    // 0x1807ecce9: mov ebx, dword ptr [rbp - 0x104]
    rbx = t373;

    // 0x1807eccf5: sete al
    rax = t374;

    // 0x1807eccf8: and eax, ebx
    rax = t375;

    // 0x1807eccfc: mov r10d, dword ptr [rbp - 0x1f4]
    r10 = t363;

    // 0x1807ecd0a: seta bl
    rbx = t376;

    // 0x1807ecd0d: or ebx, eax
    rbx = t377;

    // 0x1807ecd11: add edx, ebx
    rdx = t377;

    // 0x1807ecd1a: add edi, r11d
    rdi = t366;

    // 0x1807ecd20: adc di, si
    rdi = t378;

    // 0x1807ecd23: sub edi, edx
    rdi = t379;

    // 0x1807ecd25: shl rdi, 0x36
    rdi = t380;

    // 0x1807ecd33: mov rcx, qword ptr [rbp - 0x80]
    rcx = v15156;

    // 0x1807ecd37: and rcx, rax
    rcx = t381;

    // 0x1807ecd3a: or rcx, rdi
    rcx = t382;

    // 0x1807ecd47: imul r11, rcx
    r11 = t383;

    // 0x1807ecd55: mov rcx, qword ptr [rbp - 0x270]
    rcx = v10717;

    // 0x1807ecdb3: mov r15, qword ptr [rbp - 0x1c8]
    r15 = v4694;

    // 0x1807ecdba: imul edi, r15d
    rdi = t384;

    // 0x1807ecdc3: imul eax, r15d
    rax = t385;

    // 0x1807ecdc7: mov r9d, eax
    r9 = t385;

    // 0x1807ecdca: shl r9d, 0xd
    r9 = t386;

    // 0x1807ecdd1: mov r12d, dword ptr [rbp - 0xb0]
    r12 = t54;

    // 0x1807ecdd8: imul r8d, r12d
    r8 = t387;

    // 0x1807ecddc: mov ecx, r8d
    rcx = t387;

    // 0x1807ecddf: shl ecx, 0xd
    rcx = t388;

    // 0x1807ecde2: add ecx, edi
    rcx = t389;

    // 0x1807ecde4: mov ebx, ecx
    rbx = t389;

    // 0x1807ecde6: add ecx, r9d
    rcx = t390;

    // 0x1807ecde9: mov r13, qword ptr [rbp - 0x300]
    r13 = v5415;

    // 0x1807ecdf0: imul r13d, r14d
    r13 = t391;

    // 0x1807ecdf8: mov r9, r15
    r9 = v16368;

    // 0x1807ecdfb: imul r9d, esi
    r9 = t392;

    // 0x1807ecdff: add r9d, r13d
    r9 = t393;

    // 0x1807ece02: imul r12d, edx
    r12 = t394;

    // 0x1807ece06: add r9d, r12d
    r9 = t395;

    // 0x1807ece09: shr r8d, 0xd
    r8 = t396;

    // 0x1807ece0d: add r8d, r9d
    r8 = t397;

    // 0x1807ece10: shr eax, 0xd
    rax = t398;

    // 0x1807ece13: add eax, r8d
    rax = t399;

    // 0x1807ece16: add r11, qword ptr [rbp - 0x1a0]
    r11 = v16269;

    // 0x1807ece49: and ebx, r8d
    rbx = t400;

    // 0x1807ece4c: mov r9d, ecx
    r9 = t390;

    // 0x1807ece4f: and r9d, r8d
    r9 = t401;

    // 0x1807ece57: seta r15b
    r15 = t402;

    // 0x1807ece5e: adc r15d, eax
    r15 = t403;

    // 0x1807ece61: mov r8d, r15d
    r8 = t403;

    // 0x1807ece6b: shl r8d, 0x1a
    r8 = t404;

    // 0x1807ece6f: or r8d, r9d
    r8 = t405;

    // 0x1807ece80: mov r9, qword ptr [rbp - 0x158]
    r9 = v6800;

    // 0x1807eceb6: lea esi, [r10 + r8]
    rsi = t406;

    // 0x1807eceba: and r8d, r11d
    r8 = t407;

    // 0x1807ecee1: mov rax, qword ptr [rbp - 0x350]
    rax = v3631;

    // 0x1807ecee8: mov rbx, qword ptr [rbp - 0x348]
    rbx = v3670;

    // 0x1807ecf00: mov rax, qword ptr [rbp - 0x340]
    rax = v3801;

    // 0x1807ecf07: mov rdi, qword ptr [rbp - 0x338]
    rdi = v3882;

    // 0x1807ecf2b: mov rax, qword ptr [rbp - 0x198]
    rax = v12774;

    // 0x1807ecf32: mov rdi, qword ptr [rbp - 0x50]
    rdi = v16286;

    // 0x1807ecf40: and r10d, ecx
    r10 = t408;

    // 0x1807ecf43: sub esi, eax
    rsi = t406;

    // 0x1807ecf45: add r10d, r10d
    r10 = t409;

    // 0x1807ecf48: lea r9d, [rsi + r12]
    r9 = t406;

    // 0x1807ecf4c: sub r9d, r10d
    r9 = t410;

    // 0x1807ecf4f: mov eax, esi
    rax = t406;

    // 0x1807ecf51: sub esi, r10d
    rsi = t411;

    // 0x1807ecf54: mov ecx, esi
    rcx = t411;

    // 0x1807ecf5a: mov r10d, r9d
    r10 = t410;

    // 0x1807ecf5d: sub r9d, esi
    r9 = t410;

    // 0x1807ecf60: mov rsi, r9
    rsi = v16975;

    // 0x1807ecf63: mov rdx, rdi
    rdx = v16882;

    // 0x1807ecf71: mov r11, qword ptr [rbp - 0x138]
    r11 = v13517;

    // 0x1807ecfb3: and eax, edx
    rax = t412;

    // 0x1807ecfb8: mov r9d, r10d
    r9 = t410;

    // 0x1807ecfbb: and r9d, edx
    r9 = t413;

    // 0x1807ecfc2: and ecx, edx
    rcx = t414;

    // 0x1807ecfc4: mov r10, rcx
    r10 = v17129;

    // 0x1807ecfcb: and esi, edx
    rsi = t415;

    // 0x1807ecfdf: mov r14d, r15d
    r14 = t403;

    // 0x1807ecfe2: shr r14d, 1
    r14 = t416;

    // 0x1807ecfe5: and r14d, 0x1f
    r14 = t417;

    // 0x1807ed001: seta cl
    rcx = t418;

    // 0x1807ed013: mov rbx, rdx
    rbx = v17277;

    // 0x1807ed016: mov rdx, qword ptr [rbp - 0x320]
    rdx = v4660;

    // 0x1807ed01d: mov r8, qword ptr [rbp - 0x318]
    r8 = v4870;

    // 0x1807ed024: mov r15d, dword ptr [rbp - 0x20]
    r15 = t133;

    // 0x1807ed02c: mov rdx, rdi
    rdx = v16882;

    // 0x1807ed03e: seta cl
    rcx = t419;

    // 0x1807ed049: seta dil
    rdi = t420;

    // 0x1807ed04d: mov r10d, edi
    r10 = t421;

    // 0x1807ed064: mov r15, rbx
    r15 = v17279;

    // 0x1807ed074: and r9d, dword ptr [rbp - 0x130]
    r9 = t422;

    // 0x1807ed07b: mov r8, qword ptr [rbp - 0x48]
    r8 = v17177;

    // 0x1807ed07f: add r8d, r14d
    r8 = t417;

    // 0x1807ed082: add r11d, r8d
    r11 = t423;

    // 0x1807ed085: add r11d, esi
    r11 = t423;

    // 0x1807ed088: sub r11d, dword ptr [rbp - 0x38]
    r11 = t423;

    // 0x1807ed08c: sub r11d, dword ptr [rbp - 8]
    r11 = t423;

    // 0x1807ed0af: and r9d, 0x3f
    r9 = t424;

    // 0x1807ed0b3: mov rax, qword ptr [rbp - 0xf8]
    rax = v17249;

    // 0x1807ed0ba: add r11d, eax
    r11 = t425;

    // 0x1807ed0bd: sub r11d, r15d
    r11 = t425;

    // 0x1807ed0c0: mov rsi, r15
    rsi = v17386;

    // 0x1807ed0c7: sub r11d, edx
    r11 = t425;

    // 0x1807ed0ca: add r11d, ecx
    r11 = t426;

    // 0x1807ed0cd: mov ecx, r10d
    rcx = t421;

    // 0x1807ed0d4: sub r11d, r10d
    r11 = t427;

    // 0x1807ed0d7: sub r11d, r9d
    r11 = t428;

    // 0x1807ed0da: mov ebx, r11d
    rbx = t428;

    // 0x1807ed0dd: and ebx, r8d
    rbx = t429;

    // 0x1807ed0e9: mov rbx, qword ptr [rbp - 0x98]
    rbx = v17150;

    // 0x1807ed0fb: mov r10, qword ptr [rbp - 0x310]
    r10 = v5954;

    // 0x1807ed102: mov r15, qword ptr [rbp - 0x308]
    r15 = v6026;

    // 0x1807ed114: add r12d, r14d
    r12 = t430;

    // 0x1807ed117: add r12d, eax
    r12 = t431;

    // 0x1807ed11a: sub r12d, esi
    r12 = t431;

    // 0x1807ed11d: sub r12d, edx
    r12 = t431;

    // 0x1807ed120: mov rax, qword ptr [rbp - 0x18]
    rax = v17129;

    // 0x1807ed124: shr eax, 0x1a
    rax = t432;

    // 0x1807ed127: add r9d, ecx
    r9 = t433;

    // 0x1807ed12a: mov edx, r12d
    rdx = t431;

    // 0x1807ed12d: sub edx, r9d
    rdx = t434;

    // 0x1807ed130: lea r10d, [rax + rdx*2]
    r10 = t435;

    // 0x1807ed140: and r12d, eax
    r12 = t436;

    // 0x1807ed143: mov ecx, edx
    rcx = t434;

    // 0x1807ed145: and ecx, eax
    rcx = t437;

    // 0x1807ed151: sub r11d, r10d
    r11 = t428;

    // 0x1807ed154: and eax, r11d
    rax = t438;

    // 0x1807ed15d: shl r11, 0x1b
    r11 = t439;

    // 0x1807ed161: or rbx, r11
    rbx = t440;

    // 0x1807ed16b: mov rcx, qword ptr [rbp - 0x50]
    rcx = v16286;

    // 0x1807ed173: mov rax, qword ptr [rbp - 0x168]
    rax = v16987;

    // 0x1807ed193: mov rax, qword ptr [rbp - 0x90]
    rax = v14647;

    // 0x1807ed1b0: seta r11b
    r11 = t441;

    // 0x1807ed1b4: mov rsi, qword ptr [rbp - 0x2f8]
    rsi = v6769;

    // 0x1807ed1bb: mov r13, qword ptr [rbp - 0x2f0]
    r13 = v6951;

    // 0x1807ed1cb: mov r14, qword ptr [rbp - 0xf8]
    r14 = v17249;

    // 0x1807ed1d2: add edi, r14d
    rdi = t442;

    // 0x1807ed1dd: sete sil
    rsi = t443;

    // 0x1807ed1e1: and esi, r14d
    rsi = t444;

    // 0x1807ed1e4: or esi, r11d
    rsi = t445;

    // 0x1807ed1ea: mov rdi, qword ptr [rbp - 0x30]
    rdi = v16190;

    // 0x1807ed1f2: mov rax, qword ptr [rbp - 0x50]
    rax = v16286;

    // 0x1807ed21d: mov ebx, dword ptr [rbp - 0x88]
    rbx = t429;

    // 0x1807ed226: seta r14b
    r14 = t446;

    // 0x1807ed22a: mov r8, qword ptr [rbp - 0x2e8]
    r8 = v7983;

    // 0x1807ed231: mov r13, qword ptr [rbp - 0x2e0]
    r13 = v8011;

    // 0x1807ed238: mov r15, qword ptr [rbp - 0x2d8]
    r15 = v8039;

    // 0x1807ed244: mov edi, dword ptr [rbp - 0x40]
    rdi = t447;

    // 0x1807ed247: add edx, edi
    rdx = t448;

    // 0x1807ed252: sete r8b
    r8 = t449;

    // 0x1807ed256: and r8d, edi
    r8 = t450;

    // 0x1807ed259: or r8d, r14d
    r8 = t451;

    // 0x1807ed263: seta r14b
    r14 = t452;

    // 0x1807ed26c: sete dl
    rdx = t453;

    // 0x1807ed26f: and edx, dword ptr [rbp - 0x20]
    rdx = t454;

    // 0x1807ed272: or edx, r14d
    rdx = t455;

    // 0x1807ed27d: mov r12, qword ptr [rbp - 0x358]
    r12 = v2673;

    // 0x1807ed284: mov r15, qword ptr [rbp - 0x1e0]
    r15 = v10358;

    // 0x1807ed28f: mov r14, qword ptr [rbp - 0x2b8]
    r14 = v10481;

    // 0x1807ed29b: mov r14, qword ptr [rbp - 0x2a8]
    r14 = v10906;

    // 0x1807ed2a7: mov r14, qword ptr [rbp - 0x2b0]
    r14 = v10869;

    // 0x1807ed2b6: mov r14, qword ptr [rbp - 0x2a0]
    r14 = v11233;

    // 0x1807ed2c5: mov r14, qword ptr [rbp - 0x298]
    r14 = v11305;

    // 0x1807ed2d4: mov r14, qword ptr [rbp - 0x290]
    r14 = v11420;

    // 0x1807ed2e3: mov r14, qword ptr [rbp - 0x280]
    r14 = v12273;

    // 0x1807ed2f6: mov r14, qword ptr [rbp - 0x278]
    r14 = v12358;

    // 0x1807ed319: add eax, edx
    rax = t455;

    // 0x1807ed31b: add eax, r14d
    rax = t455;

    // 0x1807ed357: add ecx, esi
    rcx = t445;

    // 0x1807ed359: add ecx, r8d
    rcx = t456;

    // 0x1807ed35c: sub ecx, eax
    rcx = t457;

    // 0x1807ed368: mov rdx, qword ptr [rbp - 0x98]
    rdx = v17790;

    // 0x1807ed36f: and rdx, rax
    rdx = t458;

    // 0x1807ed372: shl rcx, 0x36
    rcx = t459;

    // 0x1807ed376: or rdx, rcx
    rdx = t460;

    // 0x1807ed383: imul rax, rdx
    rax = t461;

    // 0x1807ed387: add rax, qword ptr [rbp - 0x1a0]
    rax = v18494;

    // 0x1807ed38e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v16524;

    // 0x1807ed392: sub rax, rdx
    rax = v18498;

    // 0x1807ed395: mov rcx, qword ptr [rbp - 0x288]
    rcx = v12393;

    // 0x1807ed39c: sub rcx, rdx
    rcx = v18516;

    // 0x1807ed39f: mov rbx, qword ptr [rbp - 0x170]
    rbx = v9769;

    // 0x1807ed3aa: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v16524;

    // 0x1807ed3b1: add rdx, rax
    rdx = v18528;

    // 0x1807ed3b4: sub rcx, rax
    rcx = v18518;

    // 0x1807ed3bf: add rcx, rdx
    rcx = v18534;

    // 0x1807ed3db: mov r8, qword ptr [rbp - 0x248]
    r8 = v2792;

    // 0x1807ed3e2: mov rcx, r8
    rcx = v18582;

    // 0x1807ed3fc: mov r10, qword ptr [rbp - 0xe8]
    r10 = v8941;

    // 0x1807ed407: add rax, rdx
    rax = v18575;

    // 0x1807ed40a: sub rcx, rdx
    rcx = v18586;

    // 0x1807ed42b: mov r14, qword ptr [rbp - 0xe0]
    r14 = v9376;

    // 0x1807ed436: sub rcx, rsi
    rcx = v18626;

    // 0x1807ed440: sub rcx, rdx
    rcx = v18660;

    // 0x1807ed450: add rsi, rax
    rsi = v18618;

    // 0x1807ed453: add rsi, rdx
    rsi = v18698;

    // 0x1807ed463: mov r11, qword ptr [rbp - 0x78]
    r11 = v10082;

    // 0x1807ed46b: add rax, rdi
    rax = v18716;

    // 0x1807ed483: mov r9, qword ptr [rbp - 0x360]
    r9 = v2820;

    // 0x1807ed48a: mov rdx, qword ptr [rbp - 0x2d0]
    rdx = v8628;

    // 0x1807ed491: sub rdx, r9
    rdx = t462;

    // 0x1807ed494: sub rdx, r8
    rdx = t463;

    // 0x1807ed4a1: add rcx, rdx
    rcx = t464;

    // 0x1807ed4a4: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v8609;

    // 0x1807ed4ab: add rsi, r9
    rsi = t465;

    // 0x1807ed4b8: add rdx, rsi
    rdx = t466;

    // 0x1807ed4bf: add rdx, rcx
    rdx = v18801;

    // 0x1807ed4ee: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v8584;

    // 0x1807ed4f5: imul rax, r8
    rax = v18856;

    // 0x1807ed503: imul r8, rcx
    r8 = v18864;

    // 0x1807ed518: sub r8, rcx
    r8 = v18866;

    // 0x1807ed52c: sub r8, rdx
    r8 = v18884;

    // 0x1807ed540: sub r8, rsi
    r8 = v18906;

    // 0x1807ed554: sub r8, rdi
    r8 = v18928;

    // 0x1807ed557: mov r10, r8
    r10 = v18950;

    // 0x1807ed572: add rax, rcx
    rax = v18974;

    // 0x1807ed575: add rax, rdx
    rax = v18982;

    // 0x1807ed578: add rax, rsi
    rax = v18990;

    // 0x1807ed57b: add rax, rdi
    rax = v18998;

    // 0x1807ed57e: add rax, r8
    rax = v19006;

    // 0x1807ed58e: add rcx, r15
    rcx = t467;

    // 0x1807ed598: pop rbp
    rbp = v2057;

    // 0x1803f8075: mov rsp, r12
    rsp = v18178;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v18193;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v18206;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v18219;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v18232;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v18245;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v18258;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v18271;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v18286;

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
    rax = v18554;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180032a7c: mov rsi, rcx
    rsi = v19080;

    // 0x180032a89: mov r9, r8
    r9 = v19072;

    // 0x180032a8c: imul r9, rax
    r9 = t468;

    // 0x180032a90: mov r14, r9
    r14 = v19230;

    // 0x180032a93: shr r14, 0x20
    r14 = t469;

    // 0x180032a97: mov rcx, r9
    rcx = v19230;

    // 0x180032a9a: shr rcx, 0x3c
    rcx = t470;

    // 0x180032a9e: shr r14, cl
    r14 = t471;

    // 0x180032aa1: mov rdi, rdx
    rdi = v19082;

    // 0x180032aa4: xor r14, r9
    r14 = t472;

    // 0x180032aa7: imul r14, rax
    r14 = t473;

    // 0x180032aab: xor r14, r8
    r14 = t474;

    // 0x180032abc: imul rcx, r14
    rcx = t475;

    // 0x180032aca: xor rdx, rcx
    rdx = t476;

    // 0x180032acd: imul ecx, r14d, 0x3c
    rcx = t477;

    // 0x180032ad1: xor cl, 0xa5
    rcx = t478;

    // 0x180032adf: cmove ebp, r9d
    rbp = 0x0;

    // 0x180032aed: lea rdx, [rsp + 0x36]
    rdx = 0x7fff001fefc6;

    // 0x180032af5: mov rcx, qword ptr [rsi + 8]
    rcx = 0x0;

    // 0x180032b03: imul rax, r14
    rax = t479;

    // 0x180032b11: xor rbx, r8
    rbx = t480;

    // 0x180032b14: xor rbx, rax
    rbx = t481;

    // 0x180032b21: imul rax, r14
    rax = t482;

    // 0x180032b2f: xor r8, rax
    r8 = t483;

    // 0x180032b32: imul r15, r14
    r15 = t484;

    // 0x180032b3d: sub rax, r15
    rax = t485;

    // 0x180032b45: mov r8, rsi
    r8 = v19224;

    // 0x180032b48: mov r9, rbx
    r9 = v19359;

    // 0x180032b4b: call rax
    rsp = 0x7fff001fef88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t486;
    *(uint8_t*)0x7fff001fee4e = t487;
    *(uint8_t*)0x7fff001fee4d = t488;
    *(uint8_t*)0x7fff001fee4c = t489;
    *(uint8_t*)0x7fff001fee4b = t490;
    *(uint8_t*)0x7fff001fee4a = t491;
    *(uint8_t*)0x7fff001fee49 = t492;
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
    *(uint8_t*)0x7fff001fee7f = t493;
    *(uint8_t*)0x7fff001fee7e = t494;
    *(uint8_t*)0x7fff001fee7d = t495;
    *(uint8_t*)0x7fff001fee7c = t496;
    *(uint8_t*)0x7fff001fee7b = t497;
    *(uint8_t*)0x7fff001fee7a = t498;
    *(uint8_t*)0x7fff001fee79 = t499;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t500;
    *(uint8_t*)0x7fff001fee26 = t501;
    *(uint8_t*)0x7fff001fee25 = t502;
    *(uint8_t*)0x7fff001fee24 = t503;
    *(uint8_t*)0x7fff001fee23 = t504;
    *(uint8_t*)0x7fff001fee22 = t505;
    *(uint8_t*)0x7fff001fee21 = t506;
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
    *(uint8_t*)0x7fff001feebf = t507;
    *(uint8_t*)0x7fff001feebe = t508;
    *(uint8_t*)0x7fff001feebd = t509;
    *(uint8_t*)0x7fff001feebc = t510;
    *(uint8_t*)0x7fff001feebb = t511;
    *(uint8_t*)0x7fff001feeba = t512;
    *(uint8_t*)0x7fff001feeb9 = t513;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t514;
    *(uint8_t*)0x7fff001feec6 = t515;
    *(uint8_t*)0x7fff001feec5 = t516;
    *(uint8_t*)0x7fff001feec4 = t517;
    *(uint8_t*)0x7fff001feec3 = t518;
    *(uint8_t*)0x7fff001feec2 = t519;
    *(uint8_t*)0x7fff001feec1 = t520;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t521;
    *(uint8_t*)0x7fff001feee6 = t522;
    *(uint8_t*)0x7fff001feee5 = t523;
    *(uint8_t*)0x7fff001feee4 = t524;
    *(uint8_t*)0x7fff001feee3 = t525;
    *(uint8_t*)0x7fff001feee2 = t526;
    *(uint8_t*)0x7fff001feee1 = t527;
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
    *(uint8_t*)0x7fff001feeff = t528;
    *(uint8_t*)0x7fff001feefe = t529;
    *(uint8_t*)0x7fff001feefd = t530;
    *(uint8_t*)0x7fff001feefc = t531;
    *(uint8_t*)0x7fff001feefb = t532;
    *(uint8_t*)0x7fff001feefa = t533;
    *(uint8_t*)0x7fff001feef9 = t534;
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
    *(uint8_t*)0x7fff001fef0f = t535;
    *(uint8_t*)0x7fff001fef0e = t536;
    *(uint8_t*)0x7fff001fef0d = t537;
    *(uint8_t*)0x7fff001fef0c = t538;
    *(uint8_t*)0x7fff001fef0b = t539;
    *(uint8_t*)0x7fff001fef0a = t540;
    *(uint8_t*)0x7fff001fef09 = t541;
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
    *(uint8_t*)0x7fff001fef37 = t542;
    *(uint8_t*)0x7fff001fef36 = t543;
    *(uint8_t*)0x7fff001fef35 = t544;
    *(uint8_t*)0x7fff001fef34 = t545;
    *(uint8_t*)0x7fff001fef33 = t546;
    *(uint8_t*)0x7fff001fef32 = t547;
    *(uint8_t*)0x7fff001fef31 = t548;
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
    *(uint8_t*)0x7fff001fef67 = t549;
    *(uint8_t*)0x7fff001fef66 = t550;
    *(uint8_t*)0x7fff001fef65 = t551;
    *(uint8_t*)0x7fff001fef64 = t552;
    *(uint8_t*)0x7fff001fef63 = t553;
    *(uint8_t*)0x7fff001fef62 = t554;
    *(uint8_t*)0x7fff001fef61 = t555;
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
    *(uint8_t*)0x7fff001fef7f = t556;
    *(uint8_t*)0x7fff001fef7e = t557;
    *(uint8_t*)0x7fff001fef7d = t558;
    *(uint8_t*)0x7fff001fef7c = t559;
    *(uint8_t*)0x7fff001fef7b = t560;
    *(uint8_t*)0x7fff001fef7a = t561;
    *(uint8_t*)0x7fff001fef79 = t562;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t563;
    *(uint8_t*)0x7fff001fefbe = t564;
    *(uint8_t*)0x7fff001fefbd = t565;
    *(uint8_t*)0x7fff001fefbc = t566;
    *(uint8_t*)0x7fff001fefbb = t567;
    *(uint8_t*)0x7fff001fefba = t568;
    *(uint8_t*)0x7fff001fefb9 = t569;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f0f99: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18143c476: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18143c487: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1807ea6bd: push rbp
    *(uint8_t*)0x7fff001fee37 = t563;
    *(uint8_t*)0x7fff001fee36 = t564;
    *(uint8_t*)0x7fff001fee35 = t565;
    *(uint8_t*)0x7fff001fee34 = t566;
    *(uint8_t*)0x7fff001fee33 = t567;
    *(uint8_t*)0x7fff001fee32 = t568;
    *(uint8_t*)0x7fff001fee31 = t569;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807ea6cc: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x3f;
    *(uint8_t*)0x7fff001febee = 0x42;
    *(uint8_t*)0x7fff001febed = 0x18;
    *(uint8_t*)0x7fff001febec = 0x19;
    *(uint8_t*)0x7fff001febeb = 0x98;
    *(uint8_t*)0x7fff001febea = 0xbb;
    *(uint8_t*)0x7fff001febe9 = 0x31;
    *(uint64_t*)0x7fff001febe8 = v2792;

    // 0x1807ea6dd: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t570;
    *(uint8_t*)0x7fff001fec86 = t571;
    *(uint8_t*)0x7fff001fec85 = t572;
    *(uint8_t*)0x7fff001fec84 = t573;
    *(uint8_t*)0x7fff001fec83 = t574;
    *(uint8_t*)0x7fff001fec82 = t575;
    *(uint8_t*)0x7fff001fec81 = t576;
    *(uint64_t*)0x7fff001fec80 = v2807;

    // 0x1807ea6e9: mov qword ptr [rbp - 0x360], rax
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x1;
    *(uint8_t*)0x7fff001fead3 = 0x7f;
    *(uint8_t*)0x7fff001fead2 = 0xff;
    *(uint8_t*)0x7fff001fead1 = 0xb6;
    *(uint64_t*)0x7fff001fead0 = v2820;

    // 0x1807ea6f5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t577;
    *(uint8_t*)0x7fff001fee06 = t578;
    *(uint8_t*)0x7fff001fee05 = t579;
    *(uint8_t*)0x7fff001fee04 = t580;
    *(uint8_t*)0x7fff001fee03 = t581;
    *(uint8_t*)0x7fff001fee02 = t582;
    *(uint8_t*)0x7fff001fee01 = t583;
    *(uint64_t*)0x7fff001fee00 = v2833;

    // 0x1807ea735: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xcdd16f914cce1dd2;

    // 0x1807ea74d: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xf7db91ce3073d048;

    // 0x1807ea754: mov qword ptr [rbp - 0x170], rsi
    *(uint64_t*)0x7fff001fecc0 = v2914;

    // 0x1807ea765: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xf7db91ce3073d047;

    // 0x1807ea788: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t584;
    *(uint8_t*)0x7fff001fecf6 = t585;
    *(uint8_t*)0x7fff001fecf5 = t586;
    *(uint8_t*)0x7fff001fecf4 = t587;
    *(uint8_t*)0x7fff001fecf3 = t588;
    *(uint8_t*)0x7fff001fecf2 = t589;
    *(uint8_t*)0x7fff001fecf1 = t590;
    *(uint64_t*)0x7fff001fecf0 = v2966;

    // 0x1807ea797: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v2979;

    // 0x1807ea7a6: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t591;
    *(uint8_t*)0x7fff001fecfe = t592;
    *(uint8_t*)0x7fff001fecfd = t593;
    *(uint8_t*)0x7fff001fecfc = t594;
    *(uint8_t*)0x7fff001fecfb = t595;
    *(uint8_t*)0x7fff001fecfa = t596;
    *(uint8_t*)0x7fff001fecf9 = t597;
    *(uint64_t*)0x7fff001fecf8 = v2992;

    // 0x1807ea7b5: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t598;
    *(uint8_t*)0x7fff001fedfe = t599;
    *(uint8_t*)0x7fff001fedfd = t600;
    *(uint8_t*)0x7fff001fedfc = t601;
    *(uint8_t*)0x7fff001fedfb = t602;
    *(uint8_t*)0x7fff001fedfa = t603;
    *(uint8_t*)0x7fff001fedf9 = t604;
    *(uint64_t*)0x7fff001fedf8 = v3005;

    // 0x1807ea7c1: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t605;
    *(uint8_t*)0x7fff001fece6 = t606;
    *(uint8_t*)0x7fff001fece5 = t607;
    *(uint8_t*)0x7fff001fece4 = t608;
    *(uint8_t*)0x7fff001fece3 = t609;
    *(uint8_t*)0x7fff001fece2 = t610;
    *(uint8_t*)0x7fff001fece1 = t611;
    *(uint64_t*)0x7fff001fece0 = v3018;

    // 0x1807ea7d0: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t612;
    *(uint8_t*)0x7fff001fec96 = t613;
    *(uint8_t*)0x7fff001fec95 = t614;
    *(uint8_t*)0x7fff001fec94 = t615;
    *(uint8_t*)0x7fff001fec93 = t616;
    *(uint8_t*)0x7fff001fec92 = t617;
    *(uint8_t*)0x7fff001fec91 = t618;
    *(uint64_t*)0x7fff001fec90 = v3031;

    // 0x1807ea7df: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t619;
    *(uint8_t*)0x7fff001fedb6 = t620;
    *(uint8_t*)0x7fff001fedb5 = t621;
    *(uint8_t*)0x7fff001fedb4 = t622;
    *(uint8_t*)0x7fff001fedb3 = t623;
    *(uint8_t*)0x7fff001fedb2 = t624;
    *(uint8_t*)0x7fff001fedb1 = t625;
    *(uint64_t*)0x7fff001fedb0 = v3044;

    // 0x1807ea7eb: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3057;

    // 0x1807ea7f7: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v3070;

    // 0x1807ea80b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3085;

    // 0x1807ea843: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3141;

    // 0x1807ea86e: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3187;

    // 0x1807ea899: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3239;

    // 0x1807ea8c4: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x52;
    *(uint8_t*)0x7fff001fed46 = 0x26;
    *(uint8_t*)0x7fff001fed45 = 0xd;
    *(uint8_t*)0x7fff001fed44 = 0xcb;
    *(uint64_t*)0x7fff001fed40 = v3291;

    // 0x1807ea8f5: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v3345;

    // 0x1807ea90c: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0xa7;
    *(uint8_t*)0x7fff001fecbe = 0xc2;
    *(uint8_t*)0x7fff001fecbd = 0xad;
    *(uint8_t*)0x7fff001fecbc = 0x73;
    *(uint8_t*)0x7fff001fecbb = 0x62;
    *(uint8_t*)0x7fff001fecba = 0xc7;
    *(uint8_t*)0x7fff001fecb9 = 0xe;
    *(uint64_t*)0x7fff001fecb8 = v2846;

    // 0x1807ea920: mov qword ptr [rbp - 0x330], rcx
    *(uint8_t*)0x7fff001feb07 = 0x9b;
    *(uint8_t*)0x7fff001feb06 = 0x41;
    *(uint8_t*)0x7fff001feb05 = 0x9b;
    *(uint8_t*)0x7fff001feb04 = 0xdc;
    *(uint8_t*)0x7fff001feb03 = 0x10;
    *(uint8_t*)0x7fff001feb02 = 0xca;
    *(uint8_t*)0x7fff001feb01 = 0x33;
    *(uint64_t*)0x7fff001feb00 = v3388;

    // 0x1807ea934: mov qword ptr [rbp - 0x328], rax
    *(uint8_t*)0x7fff001feb0f = t626;
    *(uint8_t*)0x7fff001feb0e = t627;
    *(uint8_t*)0x7fff001feb0d = t628;
    *(uint8_t*)0x7fff001feb0c = t629;
    *(uint8_t*)0x7fff001feb0b = t630;
    *(uint8_t*)0x7fff001feb0a = t631;
    *(uint8_t*)0x7fff001feb09 = t632;
    *(uint64_t*)0x7fff001feb08 = v3417;

    // 0x1807ea940: mov r9d, r8d
    *(bytes<0>*)<sym> = t633;

    // 0x1807ea943: and r9d, eax
    *(bytes<0>*)<sym> = t634;

    // 0x1807ea946: mov dword ptr [rbp - 0x20], r9d
    *(uint8_t*)0x7fff001fee13 = t635;
    *(uint8_t*)0x7fff001fee12 = t636;
    *(uint8_t*)0x7fff001fee11 = t637;
    *(uint8_t*)0x7fff001fee10 = t638;
    *(uint32_t*)0x7fff001fee10 = v3439;

    // 0x1807ea94a: lea edi, [r8 + 8]
    *(bytes<0>*)<sym> = t639;

    // 0x1807ea94e: and edi, eax
    *(bytes<0>*)<sym> = t640;

    // 0x1807ea957: mov r10d, ecx
    *(bytes<0>*)<sym> = t641;

    // 0x1807ea95d: and r10d, eax
    *(bytes<0>*)<sym> = t642;

    // 0x1807ea960: mov dword ptr [rbp - 0x60], r10d
    *(uint8_t*)0x7fff001fedd3 = t643;
    *(uint8_t*)0x7fff001fedd2 = t644;
    *(uint8_t*)0x7fff001fedd1 = t645;
    *(uint32_t*)0x7fff001fedd0 = v3479;

    // 0x1807ea96c: cmp edi, 8
    *(bytes<0>*)<sym> = t646;

    // 0x1807ea972: add ecx, eax
    *(bytes<0>*)<sym> = t647;

    // 0x1807ea977: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t648;
    *(uint8_t*)0x7fff001fee26 = t649;
    *(uint8_t*)0x7fff001fee25 = t650;
    *(uint8_t*)0x7fff001fee24 = t651;
    *(uint8_t*)0x7fff001fee23 = t652;
    *(uint8_t*)0x7fff001fee22 = t653;
    *(uint8_t*)0x7fff001fee21 = t654;
    *(uint64_t*)0x7fff001fee20 = v3477;

    // 0x1807ea988: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t655;
    *(uint8_t*)0x7fff001fed9e = t656;
    *(uint8_t*)0x7fff001fed9d = t657;
    *(uint8_t*)0x7fff001fed9c = t658;
    *(uint8_t*)0x7fff001fed9b = t659;
    *(uint8_t*)0x7fff001fed9a = t660;
    *(uint8_t*)0x7fff001fed99 = t661;
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x1807ea995: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t662;

    // 0x1807ea99e: and edx, eax
    *(bytes<0>*)<sym> = t663;

    // 0x1807ea9a0: add edx, esi
    *(bytes<0>*)<sym> = t664;

    // 0x1807ea9a2: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t665;
    *(uint8_t*)0x7fff001fee0e = t666;
    *(uint8_t*)0x7fff001fee0d = t667;
    *(uint8_t*)0x7fff001fee0c = t668;
    *(uint8_t*)0x7fff001fee0b = t669;
    *(uint8_t*)0x7fff001fee0a = t670;
    *(uint8_t*)0x7fff001fee09 = t671;
    *(uint64_t*)0x7fff001fee08 = v3564;

    // 0x1807ea9ba: mov qword ptr [rbp - 0x350], rdi
    *(uint8_t*)0x7fff001feae7 = t672;
    *(uint8_t*)0x7fff001feae6 = t673;
    *(uint8_t*)0x7fff001feae5 = t674;
    *(uint8_t*)0x7fff001feae4 = t675;
    *(uint8_t*)0x7fff001feae3 = t676;
    *(uint8_t*)0x7fff001feae2 = t677;
    *(uint8_t*)0x7fff001feae1 = t678;
    *(uint64_t*)0x7fff001feae0 = v3631;

    // 0x1807ea9cb: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v3421;

    // 0x1807ea9d3: mov qword ptr [rbp - 0x348], rax
    *(uint8_t*)0x7fff001feaef = t679;
    *(uint8_t*)0x7fff001feaee = t680;
    *(uint8_t*)0x7fff001feaed = t681;
    *(uint8_t*)0x7fff001feaec = t682;
    *(uint8_t*)0x7fff001feaeb = t683;
    *(uint8_t*)0x7fff001feaea = t684;
    *(uint8_t*)0x7fff001feae9 = t685;
    *(uint64_t*)0x7fff001feae8 = v3670;

    // 0x1807ea9e7: mov dword ptr [rbp - 0x23c], eax
    *(uint8_t*)0x7fff001febf7 = 0x21;
    *(uint8_t*)0x7fff001febf6 = 0x8b;
    *(uint8_t*)0x7fff001febf5 = 0xfb;
    *(uint8_t*)0x7fff001febf4 = 0xe8;
    *(uint32_t*)0x7fff001febf4 = 0x218bfbe8;

    // 0x1807ea9ed: lea edx, [r8 + 0xc]
    *(bytes<0>*)<sym> = t686;

    // 0x1807ea9f1: and edx, r15d
    *(bytes<0>*)<sym> = t687;

    // 0x1807ea9f4: cmp edx, r9d
    *(bytes<0>*)<sym> = t688;

    // 0x1807ea9f7: mov eax, r13d
    *(bytes<0>*)<sym> = t689;

    // 0x1807ea9fa: adc eax, 0
    *(bytes<0>*)<sym> = t690;

    // 0x1807eaa06: and ecx, r15d
    *(bytes<0>*)<sym> = t691;

    // 0x1807eaa09: cmp ecx, r10d
    *(bytes<0>*)<sym> = t692;

    // 0x1807eaa0c: mov eax, esi
    *(bytes<0>*)<sym> = t693;

    // 0x1807eaa12: movzx eax, ax
    *(bytes<0>*)<sym> = t694;
    *(bytes<0>*)<sym> = t695;

    // 0x1807eaa1f: mov qword ptr [rbp - 0x340], rdx
    *(uint8_t*)0x7fff001feaf7 = t696;
    *(uint8_t*)0x7fff001feaf6 = t697;
    *(uint8_t*)0x7fff001feaf5 = t698;
    *(uint8_t*)0x7fff001feaf4 = t699;
    *(uint8_t*)0x7fff001feaf3 = t700;
    *(uint8_t*)0x7fff001feaf2 = t701;
    *(uint8_t*)0x7fff001feaf1 = t702;
    *(uint64_t*)0x7fff001feaf0 = v3801;

    // 0x1807eaa3b: mov dword ptr [rbp - 0x148], edi
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x1807eaa4a: mov qword ptr [rbp - 0x130], r15
    *(uint64_t*)0x7fff001fed00 = v3853;

    // 0x1807eaa5f: mov qword ptr [rbp - 0x338], rax
    *(uint8_t*)0x7fff001feaff = t703;
    *(uint8_t*)0x7fff001feafe = t704;
    *(uint8_t*)0x7fff001feafd = t705;
    *(uint8_t*)0x7fff001feafc = t706;
    *(uint8_t*)0x7fff001feafb = t707;
    *(uint8_t*)0x7fff001feafa = t708;
    *(uint8_t*)0x7fff001feaf9 = t709;
    *(uint64_t*)0x7fff001feaf8 = v3882;

    // 0x1807eaaa7: mov qword ptr [rbp - 0x358], r12
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x7f;
    *(uint8_t*)0x7fff001feadc = 0xff;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x1f;
    *(uint8_t*)0x7fff001fead9 = 0xee;
    *(uint64_t*)0x7fff001fead8 = v2673;

    // 0x1807eaaca: cmp r14w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eaae4: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eaaed: cmp r10w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eab02: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v4138;

    // 0x1807eab10: cmp ax, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eab63: cmp r12w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eab6e: test r9d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eab81: test dword ptr [rbp - 0x78], 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eab93: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eab9c: cmp word ptr [rbp - 0x1c], r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eaba9: test esi, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eabc2: cmp r14w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eabcd: test ecx, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eabfc: mov dword ptr [rbp - 0x168], ecx
    *(uint32_t*)0x7fff001fecc8 = 0x5e5382b9;

    // 0x1807eac09: lea eax, [rdi + 0x10]
    *(bytes<0>*)<sym> = t710;

    // 0x1807eac11: and eax, esi
    *(bytes<0>*)<sym> = t711;

    // 0x1807eac13: cmp eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t712;

    // 0x1807eac1d: adc eax, 0
    *(bytes<0>*)<sym> = t713;

    // 0x1807eac29: and ecx, esi
    *(bytes<0>*)<sym> = t714;

    // 0x1807eac2b: cmp ecx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t715;

    // 0x1807eac48: movzx eax, ax
    *(bytes<0>*)<sym> = t716;
    *(bytes<0>*)<sym> = t717;

    // 0x1807eac5f: mov qword ptr [rbp - 0x320], rdx
    *(uint8_t*)0x7fff001feb17 = t718;
    *(uint8_t*)0x7fff001feb16 = t719;
    *(uint8_t*)0x7fff001feb15 = t720;
    *(uint8_t*)0x7fff001feb14 = t721;
    *(uint8_t*)0x7fff001feb13 = t722;
    *(uint8_t*)0x7fff001feb12 = t723;
    *(uint8_t*)0x7fff001feb11 = t724;
    *(uint64_t*)0x7fff001feb10 = v4660;

    // 0x1807eac69: mov eax, ecx
    *(bytes<0>*)<sym> = t725;

    // 0x1807eac6b: shr eax, 2
    *(bytes<0>*)<sym> = t726;

    // 0x1807eac73: and eax, ebx
    *(bytes<0>*)<sym> = t727;

    // 0x1807eac75: imul esi, eax, 0x133b
    *(bytes<0>*)<sym> = t728;

    // 0x1807eac7b: mov dword ptr [rbp - 0x78], esi
    *(uint8_t*)0x7fff001fedbb = t729;
    *(uint8_t*)0x7fff001fedba = t730;
    *(uint8_t*)0x7fff001fedb9 = t731;
    *(uint32_t*)0x7fff001fedb8 = v4701;

    // 0x1807eac81: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = t732;
    *(uint8_t*)0x7fff001fec6e = t733;
    *(uint8_t*)0x7fff001fec6d = t734;
    *(uint8_t*)0x7fff001fec6c = t735;
    *(uint8_t*)0x7fff001fec6b = t736;
    *(uint8_t*)0x7fff001fec6a = t737;
    *(uint8_t*)0x7fff001fec69 = t738;
    *(uint64_t*)0x7fff001fec68 = v4694;

    // 0x1807eac8a: shl eax, 0xd
    *(bytes<0>*)<sym> = t739;

    // 0x1807eac8d: mov esi, ecx
    *(bytes<0>*)<sym> = t725;

    // 0x1807eac8f: shr esi, 0xf
    *(bytes<0>*)<sym> = t740;

    // 0x1807eac92: and esi, ebx
    *(bytes<0>*)<sym> = t741;

    // 0x1807eac94: mov dword ptr [rbp - 0xb0], esi
    *(uint8_t*)0x7fff001fed83 = t742;
    *(uint8_t*)0x7fff001fed82 = t743;
    *(uint8_t*)0x7fff001fed81 = t744;
    *(uint8_t*)0x7fff001fed80 = t745;
    *(uint32_t*)0x7fff001fed80 = v4747;

    // 0x1807eac9a: imul ecx, esi, 0x12c7
    *(bytes<0>*)<sym> = t746;

    // 0x1807eaca0: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t747;
    *(uint8_t*)0x7fff001fede6 = t748;
    *(uint8_t*)0x7fff001fede5 = t749;
    *(uint8_t*)0x7fff001fede4 = t750;
    *(uint8_t*)0x7fff001fede3 = t751;
    *(uint8_t*)0x7fff001fede2 = t752;
    *(uint8_t*)0x7fff001fede1 = t753;
    *(uint64_t*)0x7fff001fede0 = v4763;

    // 0x1807eaca4: shl ecx, 0xd
    *(bytes<0>*)<sym> = t754;

    // 0x1807eaca7: imul esi, edi, 0x12c7
    *(bytes<0>*)<sym> = t755;

    // 0x1807eacad: mov dword ptr [rbp - 0x1c], esi
    *(uint8_t*)0x7fff001fee17 = t756;
    *(uint8_t*)0x7fff001fee16 = t757;
    *(uint8_t*)0x7fff001fee15 = t758;
    *(uint8_t*)0x7fff001fee14 = t759;
    *(uint32_t*)0x7fff001fee14 = v4786;

    // 0x1807eacb0: add ecx, esi
    *(bytes<0>*)<sym> = t760;

    // 0x1807eacb4: add ecx, eax
    *(bytes<0>*)<sym> = t761;

    // 0x1807eacc4: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t762;
    *(uint8_t*)0x7fff001feca6 = t763;
    *(uint8_t*)0x7fff001feca5 = t764;
    *(uint8_t*)0x7fff001feca4 = t765;
    *(uint8_t*)0x7fff001feca3 = t766;
    *(uint8_t*)0x7fff001feca2 = t767;
    *(uint8_t*)0x7fff001feca1 = t768;
    *(uint64_t*)0x7fff001feca0 = v4810;

    // 0x1807eace0: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb1f = t769;
    *(uint8_t*)0x7fff001feb1e = t770;
    *(uint8_t*)0x7fff001feb1d = t771;
    *(uint8_t*)0x7fff001feb1c = t772;
    *(uint8_t*)0x7fff001feb1b = t773;
    *(uint8_t*)0x7fff001feb1a = t774;
    *(uint8_t*)0x7fff001feb19 = t775;
    *(uint64_t*)0x7fff001feb18 = v4870;

    // 0x1807eacf8: and esi, eax
    *(bytes<0>*)<sym> = t776;

    // 0x1807eacfa: mov dword ptr [rbp - 0xa8], esi
    *(uint8_t*)0x7fff001fed8b = t777;
    *(uint8_t*)0x7fff001fed8a = t778;
    *(uint8_t*)0x7fff001fed89 = t779;
    *(uint32_t*)0x7fff001fed88 = v4898;

    // 0x1807ead02: and edx, eax
    *(bytes<0>*)<sym> = t780;

    // 0x1807ead06: and r14d, r9d
    *(bytes<0>*)<sym> = t781;

    // 0x1807ead0c: and eax, 0x80
    *(bytes<0>*)<sym> = t782;

    // 0x1807ead11: add eax, eax
    *(bytes<0>*)<sym> = t783;

    // 0x1807ead13: neg eax
    *(bytes<0>*)<sym> = t784;

    // 0x1807ead15: add eax, r10d
    *(bytes<0>*)<sym> = t785;

    // 0x1807ead18: add eax, 0x880
    *(bytes<0>*)<sym> = t786;

    // 0x1807ead1d: lea ebx, [r10 + 0x880]
    *(bytes<0>*)<sym> = t787;

    // 0x1807ead24: and r10d, r9d
    *(bytes<0>*)<sym> = t781;

    // 0x1807ead27: and ebx, r9d
    *(bytes<0>*)<sym> = t788;

    // 0x1807ead2a: and eax, r9d
    *(bytes<0>*)<sym> = t789;

    // 0x1807ead30: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4628;

    // 0x1807ead47: mov dword ptr [rbp - 0x58], esi
    *(uint8_t*)0x7fff001feddb = t790;
    *(uint8_t*)0x7fff001fedda = t791;
    *(uint8_t*)0x7fff001fedd9 = t792;
    *(uint32_t*)0x7fff001fedd8 = v4915;

    // 0x1807ead4d: shr r8d, 0xc
    *(bytes<0>*)<sym> = t793;

    // 0x1807ead61: cmp cx, r14w
    *(bytes<0>*)<sym> = t794;

    // 0x1807ead6c: cmp r10w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ead74: add r11d, r9d
    *(bytes<0>*)<sym> = t795;

    // 0x1807ead7a: and ecx, r12d
    *(bytes<0>*)<sym> = t796;

    // 0x1807ead7f: mov dword ptr [rbp - 0x158], ecx
    *(uint8_t*)0x7fff001fecdb = t797;
    *(uint8_t*)0x7fff001fecda = t798;
    *(uint8_t*)0x7fff001fecd9 = t799;
    *(uint32_t*)0x7fff001fecd8 = v5125;

    // 0x1807ead8e: and ecx, r12d
    *(bytes<0>*)<sym> = t796;

    // 0x1807ead91: mov dword ptr [rbp - 0xe8], ecx
    *(uint8_t*)0x7fff001fed4b = t800;
    *(uint8_t*)0x7fff001fed4a = t801;
    *(uint8_t*)0x7fff001fed49 = t802;
    *(uint32_t*)0x7fff001fed48 = v5160;

    // 0x1807ead97: cmp bx, r10w
    *(bytes<0>*)<sym> = t803;

    // 0x1807eada2: shr r10d, 0xb
    *(bytes<0>*)<sym> = t804;

    // 0x1807eada6: lea r14d, [r10 + r11*2]
    *(bytes<0>*)<sym> = t805;

    // 0x1807eadaa: and r14d, 0xe4b
    *(bytes<0>*)<sym> = t806;

    // 0x1807eadb4: cmp ax, bx
    *(bytes<0>*)<sym> = t807;

    // 0x1807eadbb: add ecx, 0x725
    *(bytes<0>*)<sym> = t808;

    // 0x1807eadc3: sub ecx, r12d
    *(bytes<0>*)<sym> = t809;

    // 0x1807eadc6: sub ecx, r14d
    *(bytes<0>*)<sym> = t810;

    // 0x1807eadcb: shl ecx, 0xc
    *(bytes<0>*)<sym> = t811;

    // 0x1807eadce: or ecx, eax
    *(bytes<0>*)<sym> = t812;

    // 0x1807eadd0: mov dword ptr [rbp - 0x20], ecx
    *(uint8_t*)0x7fff001fee13 = t813;
    *(uint8_t*)0x7fff001fee12 = t814;
    *(uint8_t*)0x7fff001fee11 = t815;
    *(uint8_t*)0x7fff001fee10 = t816;
    *(uint32_t*)0x7fff001fee10 = v5268;

    // 0x1807eadd8: and edx, eax
    *(bytes<0>*)<sym> = t817;

    // 0x1807eadda: mov dword ptr [rbp - 0x70], edx
    *(uint8_t*)0x7fff001fedc3 = t818;
    *(uint8_t*)0x7fff001fedc2 = t819;
    *(uint8_t*)0x7fff001fedc1 = t820;
    *(uint32_t*)0x7fff001fedc0 = v5285;

    // 0x1807eaddd: and ebx, eax
    *(bytes<0>*)<sym> = t821;

    // 0x1807eaddf: mov dword ptr [rbp - 0xe0], ebx
    *(uint8_t*)0x7fff001fed53 = t822;
    *(uint8_t*)0x7fff001fed52 = t823;
    *(uint8_t*)0x7fff001fed51 = t824;
    *(uint32_t*)0x7fff001fed50 = v5300;

    // 0x1807eadf2: cmp di, si
    *(bytes<0>*)<sym> = t825;

    // 0x1807eadf8: add r8d, r9d
    *(bytes<0>*)<sym> = t795;

    // 0x1807eadfb: test r8d, 0xfff
    *(bytes<0>*)<sym> = t826;

    // 0x1807eae13: shr eax, 0x18
    *(bytes<0>*)<sym> = t827;

    // 0x1807eae19: shr esi, 0xd
    *(bytes<0>*)<sym> = t828;

    // 0x1807eae20: shr edx, 0xd
    *(bytes<0>*)<sym> = t829;

    // 0x1807eae2e: and ecx, 0x3f
    *(bytes<0>*)<sym> = t830;

    // 0x1807eae31: mov qword ptr [rbp - 0x300], rcx
    *(uint8_t*)0x7fff001feb37 = t831;
    *(uint8_t*)0x7fff001feb36 = t832;
    *(uint8_t*)0x7fff001feb35 = t833;
    *(uint8_t*)0x7fff001feb34 = t834;
    *(uint8_t*)0x7fff001feb33 = t835;
    *(uint8_t*)0x7fff001feb32 = t836;
    *(uint8_t*)0x7fff001feb31 = t837;
    *(uint64_t*)0x7fff001feb30 = v5415;

    // 0x1807eae38: imul edi, dword ptr [rbp - 0xb0], 0x133b
    *(bytes<0>*)<sym> = t838;

    // 0x1807eae42: imul r8d, ecx, 0x12c7
    *(bytes<0>*)<sym> = t839;

    // 0x1807eae51: cmp dword ptr [rbp - 0x1c], ebx
    *(bytes<0>*)<sym> = t840;

    // 0x1807eae5e: lea r11d, [r11 + r11*2]
    *(bytes<0>*)<sym> = t841;

    // 0x1807eae62: lea edi, [rdi + r11*4]
    *(bytes<0>*)<sym> = t842;

    // 0x1807eae66: add r8d, edi
    *(bytes<0>*)<sym> = t843;

    // 0x1807eae69: add edx, esi
    *(bytes<0>*)<sym> = t844;

    // 0x1807eae6b: add edx, r8d
    *(bytes<0>*)<sym> = t845;

    // 0x1807eae6e: cmp r10d, ebx
    *(bytes<0>*)<sym> = t846;

    // 0x1807eae71: adc edx, ecx
    *(bytes<0>*)<sym> = t847;

    // 0x1807eae76: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t848;
    *(uint8_t*)0x7fff001fede6 = t849;
    *(uint8_t*)0x7fff001fede5 = t850;
    *(uint8_t*)0x7fff001fede4 = t851;
    *(uint8_t*)0x7fff001fede3 = t852;
    *(uint8_t*)0x7fff001fede2 = t853;
    *(uint8_t*)0x7fff001fede1 = t854;
    *(uint64_t*)0x7fff001fede0 = v5506;

    // 0x1807eae7a: shr r10d, 0x17
    *(bytes<0>*)<sym> = t855;

    // 0x1807eae7e: lea edi, [rdx*8]
    *(bytes<0>*)<sym> = t856;

    // 0x1807eae94: lea edi, [r8*4]
    *(bytes<0>*)<sym> = t857;

    // 0x1807eaeb1: cmp si, word ptr [rbp - 0x158]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eaec1: test r13d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eaed6: shr ecx, 0xb
    *(bytes<0>*)<sym> = t858;

    // 0x1807eaed9: lea edx, [rax + rax]
    *(bytes<0>*)<sym> = t859;

    // 0x1807eaef0: cmp word ptr [rbp - 0xe0], di
    *(bytes<0>*)<sym> = t860;

    // 0x1807eaefa: add r14d, r12d
    *(bytes<0>*)<sym> = t861;

    // 0x1807eaefd: neg r14d
    *(bytes<0>*)<sym> = t862;

    // 0x1807eaf00: test r14d, 0xfff
    *(bytes<0>*)<sym> = t863;

    // 0x1807eaf13: cmp di, si
    *(bytes<0>*)<sym> = t864;

    // 0x1807eaf44: movzx eax, al
    *(bytes<0>*)<sym> = t865;
    *(bytes<0>*)<sym> = t866;

    // 0x1807eaf47: shl eax, 0x18
    *(bytes<0>*)<sym> = t867;

    // 0x1807eaf52: and ecx, edx
    *(bytes<0>*)<sym> = t868;

    // 0x1807eaf54: or ecx, eax
    *(bytes<0>*)<sym> = t869;

    // 0x1807eaf56: mov dword ptr [rbp - 0x20], ecx
    *(uint8_t*)0x7fff001fee13 = t870;
    *(uint8_t*)0x7fff001fee12 = t871;
    *(uint8_t*)0x7fff001fee11 = t872;
    *(uint8_t*)0x7fff001fee10 = t873;
    *(uint32_t*)0x7fff001fee10 = v5829;

    // 0x1807eaf60: lea ecx, [rax + 0x14]
    *(bytes<0>*)<sym> = t874;

    // 0x1807eaf68: and ecx, eax
    *(bytes<0>*)<sym> = t875;

    // 0x1807eaf6c: cmp ecx, 0x14
    *(bytes<0>*)<sym> = t876;

    // 0x1807eaf79: add ecx, eax
    *(bytes<0>*)<sym> = t877;

    // 0x1807eaf87: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t878;

    // 0x1807eaf90: and edx, eax
    *(bytes<0>*)<sym> = t879;

    // 0x1807eaf92: add edx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t880;

    // 0x1807eafac: mov qword ptr [rbp - 0x310], rsi
    *(uint8_t*)0x7fff001feb27 = t881;
    *(uint8_t*)0x7fff001feb26 = t882;
    *(uint8_t*)0x7fff001feb25 = t883;
    *(uint8_t*)0x7fff001feb24 = t884;
    *(uint8_t*)0x7fff001feb23 = t885;
    *(uint8_t*)0x7fff001feb22 = t886;
    *(uint8_t*)0x7fff001feb21 = t887;
    *(uint64_t*)0x7fff001feb20 = v5954;

    // 0x1807eafbf: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v5779;

    // 0x1807eafd8: mov qword ptr [rbp - 0x308], rax
    *(uint8_t*)0x7fff001feb2f = t888;
    *(uint8_t*)0x7fff001feb2e = t889;
    *(uint8_t*)0x7fff001feb2d = t890;
    *(uint8_t*)0x7fff001feb2c = t891;
    *(uint8_t*)0x7fff001feb2b = t892;
    *(uint8_t*)0x7fff001feb2a = t893;
    *(uint8_t*)0x7fff001feb29 = t894;
    *(uint64_t*)0x7fff001feb28 = v6026;

    // 0x1807eafe5: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v5773;

    // 0x1807eb038: cmp di, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eb040: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eb05c: cmp r11w, si
    *(bytes<0>*)<sym> = 0xf06;

    // 0x1807eb078: cmp r15w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eb0c5: cmp r14w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eb0cf: test r9d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eb0e2: cmp dx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eb0ed: test ebx, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eb10d: cmp r12w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eb11a: test r10d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eb12e: cmp r11w, dx
    *(bytes<0>*)<sym> = 0xfa3;

    // 0x1807eb16f: lea ecx, [rax + 0x18]
    *(bytes<0>*)<sym> = t895;

    // 0x1807eb177: and ecx, eax
    *(bytes<0>*)<sym> = t896;

    // 0x1807eb17b: cmp ecx, 0x18
    *(bytes<0>*)<sym> = t897;

    // 0x1807eb188: add ecx, eax
    *(bytes<0>*)<sym> = t898;

    // 0x1807eb196: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t899;

    // 0x1807eb19f: and edx, eax
    *(bytes<0>*)<sym> = t900;

    // 0x1807eb1a1: add edx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t901;

    // 0x1807eb1b8: mov qword ptr [rbp - 0x2f8], rsi
    *(uint8_t*)0x7fff001feb3f = t902;
    *(uint8_t*)0x7fff001feb3e = t903;
    *(uint8_t*)0x7fff001feb3d = t904;
    *(uint8_t*)0x7fff001feb3c = t905;
    *(uint8_t*)0x7fff001feb3b = t906;
    *(uint8_t*)0x7fff001feb3a = t907;
    *(uint8_t*)0x7fff001feb39 = t908;
    *(uint64_t*)0x7fff001feb38 = v6769;

    // 0x1807eb1d2: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v6800;

    // 0x1807eb1ec: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1807eb1f8: mov dword ptr [rbp - 0xac], eax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x1807eb21a: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v6893;

    // 0x1807eb235: mov qword ptr [rbp - 0x2f0], rcx
    *(uint8_t*)0x7fff001feb47 = t909;
    *(uint8_t*)0x7fff001feb46 = t910;
    *(uint8_t*)0x7fff001feb45 = t911;
    *(uint8_t*)0x7fff001feb44 = t912;
    *(uint8_t*)0x7fff001feb43 = t913;
    *(uint8_t*)0x7fff001feb42 = t914;
    *(uint8_t*)0x7fff001feb41 = t915;
    *(uint64_t*)0x7fff001feb40 = v6951;

    // 0x1807eb24e: mov dword ptr [rbp - 0xe0], ebx
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1807eb28f: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v6607;

    // 0x1807eb2a2: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v7099;

    // 0x1807eb2bc: cmp r14w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eb2c5: cmp r13w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eb2ce: mov dword ptr [rbp - 0xe8], eax
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1807eb2f1: mov dword ptr [rbp - 0x1c0], ecx
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x1807eb2fa: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eb305: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v7260;

    // 0x1807eb317: cmp si, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eb33f: mov dword ptr [rbp - 0x1b8], ecx
    *(uint32_t*)0x7fff001fec78 = 0x562;

    // 0x1807eb374: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v7403;

    // 0x1807eb3b8: cmp dword ptr [rbp - 0x78], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eb3bf: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eb3d4: cmp r9w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eb3e5: test eax, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eb3f3: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7529;

    // 0x1807eb428: test dword ptr [rbp - 0xc0], 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eb443: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eb44b: cmp word ptr [rbp - 0x1c0], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eb462: test r11d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eb47c: cmp word ptr [rbp - 0x1b8], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eb48b: test edi, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eb4ba: mov dword ptr [rbp - 0x1c], ecx
    *(uint8_t*)0x7fff001fee17 = 0x62;
    *(uint8_t*)0x7fff001fee16 = 0x56;
    *(uint8_t*)0x7fff001fee15 = 0x25;
    *(uint8_t*)0x7fff001fee14 = 0xcd;
    *(uint32_t*)0x7fff001fee14 = 0x625625cd;

    // 0x1807eb4c4: lea edx, [rax + 0x1c]
    *(bytes<0>*)<sym> = t916;

    // 0x1807eb4cc: and edx, eax
    *(bytes<0>*)<sym> = t917;

    // 0x1807eb4d0: cmp edx, 0x1c
    *(bytes<0>*)<sym> = t918;

    // 0x1807eb4da: add esi, eax
    *(bytes<0>*)<sym> = t919;

    // 0x1807eb4e8: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = t920;

    // 0x1807eb4f1: and ecx, eax
    *(bytes<0>*)<sym> = t921;

    // 0x1807eb4f3: add ecx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t922;

    // 0x1807eb50a: mov qword ptr [rbp - 0x2e8], rdx
    *(uint8_t*)0x7fff001feb4f = t923;
    *(uint8_t*)0x7fff001feb4e = t924;
    *(uint8_t*)0x7fff001feb4d = t925;
    *(uint8_t*)0x7fff001feb4c = t926;
    *(uint8_t*)0x7fff001feb4b = t927;
    *(uint8_t*)0x7fff001feb4a = t928;
    *(uint8_t*)0x7fff001feb49 = t929;
    *(uint64_t*)0x7fff001feb48 = v7983;

    // 0x1807eb520: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = t930;
    *(uint8_t*)0x7fff001feb56 = t931;
    *(uint8_t*)0x7fff001feb55 = t932;
    *(uint8_t*)0x7fff001feb54 = t933;
    *(uint8_t*)0x7fff001feb53 = t934;
    *(uint8_t*)0x7fff001feb52 = t935;
    *(uint8_t*)0x7fff001feb51 = t936;
    *(uint64_t*)0x7fff001feb50 = v8011;

    // 0x1807eb548: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = 0x6e;
    *(uint8_t*)0x7fff001feb5e = 0xb9;
    *(uint8_t*)0x7fff001feb5d = 0x1;
    *(uint8_t*)0x7fff001feb5c = 0xc3;
    *(uint8_t*)0x7fff001feb5b = 0xcf;
    *(uint8_t*)0x7fff001feb5a = 0x63;
    *(uint8_t*)0x7fff001feb59 = 0xe;
    *(uint64_t*)0x7fff001feb58 = v8039;

    // 0x1807eb67b: cmp r9, rax
    *(bytes<0>*)<sym> = t937;

    // 0x1807eb682: and r14d, esi
    *(bytes<0>*)<sym> = t938;

    // 0x1807eb695: cmp r13, rax
    *(bytes<0>*)<sym> = 0x24628fb970e6a0bf;

    // 0x1807eb69b: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v8437;

    // 0x1807eb6ae: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x24628fb970e6a0c0;

    // 0x1807eb71b: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v8584;

    // 0x1807eb739: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t939;
    *(uint8_t*)0x7fff001fec76 = t940;
    *(uint8_t*)0x7fff001fec75 = t941;
    *(uint8_t*)0x7fff001fec74 = t942;
    *(uint8_t*)0x7fff001fec73 = t943;
    *(uint8_t*)0x7fff001fec72 = t944;
    *(uint8_t*)0x7fff001fec71 = t945;
    *(uint64_t*)0x7fff001fec70 = v8609;

    // 0x1807eb743: mov qword ptr [rbp - 0x2d0], r14
    *(uint8_t*)0x7fff001feb67 = t946;
    *(uint8_t*)0x7fff001feb66 = t947;
    *(uint8_t*)0x7fff001feb65 = t948;
    *(uint8_t*)0x7fff001feb64 = t949;
    *(uint8_t*)0x7fff001feb63 = t950;
    *(uint8_t*)0x7fff001feb62 = t951;
    *(uint8_t*)0x7fff001feb61 = t952;
    *(uint64_t*)0x7fff001feb60 = v8628;

    // 0x1807eb76a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8682;

    // 0x1807eb7b3: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v8771;

    // 0x1807eb7fc: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xee6a3e6bce446b4;

    // 0x1807eb803: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v8882;

    // 0x1807eb83c: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8941;

    // 0x1807eb850: mov qword ptr [rbp - 0x2c8], r9
    *(uint8_t*)0x7fff001feb6f = 0xd;
    *(uint8_t*)0x7fff001feb6e = 0x11;
    *(uint8_t*)0x7fff001feb6d = 0x9e;
    *(uint8_t*)0x7fff001feb6c = 0x7b;
    *(uint8_t*)0x7fff001feb6b = 0x85;
    *(uint8_t*)0x7fff001feb6a = 0xcb;
    *(uint8_t*)0x7fff001feb69 = 0xab;
    *(uint64_t*)0x7fff001feb68 = v8972;

    // 0x1807eb8d8: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v9111;

    // 0x1807eb91e: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v9191;

    // 0x1807eb964: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9271;

    // 0x1807eb982: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9317;

    // 0x1807eb9b5: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9376;

    // 0x1807eba3f: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xe7;
    *(uint8_t*)0x7fff001fed96 = 0xcc;
    *(uint8_t*)0x7fff001fed95 = 0xd6;
    *(uint8_t*)0x7fff001fed94 = 0xdd;
    *(uint64_t*)0x7fff001fed90 = v9526;

    // 0x1807ebaa4: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x65;
    *(uint8_t*)0x7fff001fed66 = 0x1;
    *(uint8_t*)0x7fff001fed65 = 0x96;
    *(uint8_t*)0x7fff001fed64 = 0x71;
    *(uint64_t*)0x7fff001fed60 = v9644;

    // 0x1807ebac2: mov qword ptr [rbp - 0x188], rsi
    *(uint64_t*)0x7fff001feca8 = v9682;

    // 0x1807ebb05: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v9769;

    // 0x1807ebb16: mov qword ptr [rbp - 0x2c0], rdi
    *(uint8_t*)0x7fff001feb77 = 0x9d;
    *(uint8_t*)0x7fff001feb76 = 0x9d;
    *(uint8_t*)0x7fff001feb75 = 0xc5;
    *(uint8_t*)0x7fff001feb74 = 0x9f;
    *(uint8_t*)0x7fff001feb73 = 0xed;
    *(uint8_t*)0x7fff001feb72 = 0x90;
    *(uint8_t*)0x7fff001feb71 = 0xd9;
    *(uint64_t*)0x7fff001feb70 = v9798;

    // 0x1807ebb21: mov qword ptr [rbp - 0x1e0], r10
    *(uint64_t*)0x7fff001fec50 = v9393;

    // 0x1807ebb40: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v9851;

    // 0x1807ebc16: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10082;

    // 0x1807ebc63: cmp r13, rax
    *(bytes<0>*)<sym> = t953;

    // 0x1807ebce1: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v10234;

    // 0x1807ebcef: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = t954;
    *(uint8_t*)0x7fff001fec56 = t955;
    *(uint8_t*)0x7fff001fec55 = t956;
    *(uint8_t*)0x7fff001fec54 = t957;
    *(uint8_t*)0x7fff001fec53 = t958;
    *(uint8_t*)0x7fff001fec52 = t959;
    *(uint8_t*)0x7fff001fec51 = t960;
    *(uint64_t*)0x7fff001fec50 = v10358;

    // 0x1807ebd52: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v10451;

    // 0x1807ebd5c: mov qword ptr [rbp - 0x2b8], rdi
    *(uint8_t*)0x7fff001feb7f = t961;
    *(uint8_t*)0x7fff001feb7e = t962;
    *(uint8_t*)0x7fff001feb7d = t963;
    *(uint8_t*)0x7fff001feb7c = t964;
    *(uint8_t*)0x7fff001feb7b = t965;
    *(uint8_t*)0x7fff001feb7a = t966;
    *(uint8_t*)0x7fff001feb79 = t967;
    *(uint64_t*)0x7fff001feb78 = v10481;

    // 0x1807ebd95: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v10557;

    // 0x1807ebea4: mov qword ptr [rbp - 0x2b0], r14
    *(uint8_t*)0x7fff001feb87 = t968;
    *(uint8_t*)0x7fff001feb86 = t969;
    *(uint8_t*)0x7fff001feb85 = t970;
    *(uint8_t*)0x7fff001feb84 = t971;
    *(uint8_t*)0x7fff001feb83 = t972;
    *(uint8_t*)0x7fff001feb82 = t973;
    *(uint8_t*)0x7fff001feb81 = t974;
    *(uint64_t*)0x7fff001feb80 = v10869;

    // 0x1807ebeaf: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v10888;

    // 0x1807ebeb6: mov qword ptr [rbp - 0x2a8], rbx
    *(uint8_t*)0x7fff001feb8f = t975;
    *(uint8_t*)0x7fff001feb8e = t976;
    *(uint8_t*)0x7fff001feb8d = t977;
    *(uint8_t*)0x7fff001feb8c = t978;
    *(uint8_t*)0x7fff001feb8b = t979;
    *(uint8_t*)0x7fff001feb8a = t980;
    *(uint8_t*)0x7fff001feb89 = t981;
    *(uint64_t*)0x7fff001feb88 = v10906;

    // 0x1807ebed6: mov r9d, edx
    *(bytes<0>*)<sym> = t982;

    // 0x1807ebede: and r9d, ebx
    *(bytes<0>*)<sym> = t983;

    // 0x1807ebee1: shl r9d, 3
    *(bytes<0>*)<sym> = t984;

    // 0x1807ebee5: mov esi, edx
    *(bytes<0>*)<sym> = t982;

    // 0x1807ebee7: and esi, 0x7fe000
    *(bytes<0>*)<sym> = t985;

    // 0x1807ebeed: lea esi, [r9 + rsi*8]
    *(bytes<0>*)<sym> = t986;

    // 0x1807ebef8: mov r8d, edi
    *(bytes<0>*)<sym> = t987;

    // 0x1807ebefb: and r8d, ebx
    *(bytes<0>*)<sym> = t988;

    // 0x1807ebefe: shl r8d, 3
    *(bytes<0>*)<sym> = t989;

    // 0x1807ebf02: mov r10d, edx
    *(bytes<0>*)<sym> = t982;

    // 0x1807ebf05: shr r10d, 0x17
    *(bytes<0>*)<sym> = t990;

    // 0x1807ebf09: and r10d, 7
    *(bytes<0>*)<sym> = t991;

    // 0x1807ebf0d: mov r11d, edi
    *(bytes<0>*)<sym> = t987;

    // 0x1807ebf10: and r11d, 0x7fe000
    *(bytes<0>*)<sym> = t992;

    // 0x1807ebf17: lea ebx, [r8 + r11*8]
    *(bytes<0>*)<sym> = t993;

    // 0x1807ebf1b: or r10d, ebx
    *(bytes<0>*)<sym> = t994;

    // 0x1807ebf1e: cmp esi, r9d
    *(bytes<0>*)<sym> = t995;

    // 0x1807ebf21: adc r10d, 0
    *(bytes<0>*)<sym> = t996;

    // 0x1807ebf35: and r9d, r10d
    *(bytes<0>*)<sym> = t997;

    // 0x1807ebf3c: shr edi, 0x17
    *(bytes<0>*)<sym> = t998;

    // 0x1807ebf3f: and edi, 7
    *(bytes<0>*)<sym> = t999;

    // 0x1807ebf45: cmp r8d, ebx
    *(bytes<0>*)<sym> = t1000;

    // 0x1807ebf4c: cmp r9d, ebx
    *(bytes<0>*)<sym> = t1001;

    // 0x1807ebf4f: lea edx, [rdi + rdx*8]
    *(bytes<0>*)<sym> = t1002;

    // 0x1807ebf52: adc r10d, edx
    *(bytes<0>*)<sym> = t1003;

    // 0x1807ebfad: mov qword ptr [rbp - 0x2a0], rdi
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v11233;

    // 0x1807ebff1: mov qword ptr [rbp - 0x298], rsi
    *(uint8_t*)0x7fff001feb9f = t1004;
    *(uint8_t*)0x7fff001feb9e = t1005;
    *(uint8_t*)0x7fff001feb9d = t1006;
    *(uint8_t*)0x7fff001feb9c = t1007;
    *(uint8_t*)0x7fff001feb9b = t1008;
    *(uint8_t*)0x7fff001feb9a = t1009;
    *(uint8_t*)0x7fff001feb99 = t1010;
    *(uint64_t*)0x7fff001feb98 = v11305;

    // 0x1807ec01b: mov qword ptr [rbp - 0x270], r12
    *(uint8_t*)0x7fff001febc7 = 0xc0;
    *(uint8_t*)0x7fff001febc6 = 0xc3;
    *(uint8_t*)0x7fff001febc5 = 0x45;
    *(uint8_t*)0x7fff001febc4 = 0x6a;
    *(uint8_t*)0x7fff001febc3 = 0x96;
    *(uint8_t*)0x7fff001febc2 = 0xc8;
    *(uint8_t*)0x7fff001febc1 = 0x1c;
    *(uint64_t*)0x7fff001febc0 = v10717;

    // 0x1807ec05a: mov qword ptr [rbp - 0x290], rdi
    *(uint8_t*)0x7fff001feba7 = t1011;
    *(uint8_t*)0x7fff001feba6 = t1012;
    *(uint8_t*)0x7fff001feba5 = t1013;
    *(uint8_t*)0x7fff001feba4 = t1014;
    *(uint8_t*)0x7fff001feba3 = t1015;
    *(uint8_t*)0x7fff001feba2 = t1016;
    *(uint8_t*)0x7fff001feba1 = t1017;
    *(uint64_t*)0x7fff001feba0 = v11420;

    // 0x1807ec0c7: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v11554;

    // 0x1807ec0dc: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v11576;

    // 0x1807ec0e3: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ec109: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ec10e: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1807ec117: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v11684;

    // 0x1807ec14d: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ec156: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ec180: cmp dword ptr [rbp - 0x150], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ec1a6: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ec1ae: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ec1d0: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ec1e3: cmp dword ptr [rbp - 8], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ec1f1: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ec29e: mov qword ptr [rbp - 0x280], rdx
    *(uint8_t*)0x7fff001febb7 = t1018;
    *(uint8_t*)0x7fff001febb6 = t1019;
    *(uint8_t*)0x7fff001febb5 = t1020;
    *(uint8_t*)0x7fff001febb4 = t1021;
    *(uint8_t*)0x7fff001febb3 = t1022;
    *(uint8_t*)0x7fff001febb2 = t1023;
    *(uint8_t*)0x7fff001febb1 = t1024;
    *(uint64_t*)0x7fff001febb0 = v12273;

    // 0x1807ec2ef: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = t1025;
    *(uint8_t*)0x7fff001febbe = t1026;
    *(uint8_t*)0x7fff001febbd = t1027;
    *(uint8_t*)0x7fff001febbc = t1028;
    *(uint8_t*)0x7fff001febbb = t1029;
    *(uint8_t*)0x7fff001febba = t1030;
    *(uint8_t*)0x7fff001febb9 = t1031;
    *(uint64_t*)0x7fff001febb8 = v12358;

    // 0x1807ec321: mov qword ptr [rbp - 0x288], rsi
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v12393;

    // 0x1807ec32b: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v12408;

    // 0x1807ec335: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v12427;

    // 0x1807ec370: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v12494;

    // 0x1807ec38e: mov dword ptr [rbp - 0x138], r8d
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x1807ec39c: shl edx, 0x1a
    *(bytes<0>*)<sym> = t1032;

    // 0x1807ec39f: add edx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t1033;

    // 0x1807ec3a5: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t1034;
    *(uint8_t*)0x7fff001fedfe = t1035;
    *(uint8_t*)0x7fff001fedfd = t1036;
    *(uint8_t*)0x7fff001fedfc = t1037;
    *(uint8_t*)0x7fff001fedfb = t1038;
    *(uint8_t*)0x7fff001fedfa = t1039;
    *(uint8_t*)0x7fff001fedf9 = t1040;
    *(uint64_t*)0x7fff001fedf8 = v12586;

    // 0x1807ec3c8: mov dword ptr [rbp - 0x234], r8d
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint32_t*)0x7fff001febfc = 0x0;

    // 0x1807ec3d1: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v12663;

    // 0x1807ec3df: mov dword ptr [rbp - 0x238], eax
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint8_t*)0x7fff001febf8 = 0x0;
    *(uint32_t*)0x7fff001febf8 = 0x0;

    // 0x1807ec402: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v12737;

    // 0x1807ec415: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v12774;

    // 0x1807ec41f: mov dword ptr [rbp - 0x230], esi
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint8_t*)0x7fff001fec00 = 0x0;
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x1807ec43a: mov dword ptr [rbp - 0xd0], r8d
    *(uint8_t*)0x7fff001fed63 = t1038;
    *(uint8_t*)0x7fff001fed62 = t1039;
    *(uint8_t*)0x7fff001fed61 = t1040;
    *(uint32_t*)0x7fff001fed60 = v12585;

    // 0x1807ec447: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t1041;
    *(uint8_t*)0x7fff001fee26 = t1042;
    *(uint8_t*)0x7fff001fee25 = t1043;
    *(uint8_t*)0x7fff001fee24 = t1044;
    *(uint8_t*)0x7fff001fee23 = t1038;
    *(uint8_t*)0x7fff001fee22 = t1039;
    *(uint8_t*)0x7fff001fee21 = t1040;
    *(uint64_t*)0x7fff001fee20 = v12862;

    // 0x1807ec45d: and esi, 0xfb7a15
    *(bytes<0>*)<sym> = t1045;

    // 0x1807ec463: add esi, esi
    *(bytes<0>*)<sym> = t1046;

    // 0x1807ec46c: add r9d, 0x4fb7a15
    *(bytes<0>*)<sym> = t1047;

    // 0x1807ec476: sub r9d, esi
    *(bytes<0>*)<sym> = t1048;

    // 0x1807ec481: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint64_t*)0x7fff001fed08 = v12953;

    // 0x1807ec48f: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v12973;

    // 0x1807ec49e: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v12999;

    // 0x1807ec4df: mov qword ptr [rbp - 0x1d8], r12
    *(uint64_t*)0x7fff001fec58 = v13088;

    // 0x1807ec4ea: and r12d, eax
    *(bytes<0>*)<sym> = t1049;

    // 0x1807ec4ed: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t1050;
    *(uint8_t*)0x7fff001fedfe = t1051;
    *(uint8_t*)0x7fff001fedfd = t1052;
    *(uint8_t*)0x7fff001fedfc = t1053;
    *(uint8_t*)0x7fff001fedfb = t1054;
    *(uint8_t*)0x7fff001fedfa = t1055;
    *(uint8_t*)0x7fff001fedf9 = t1056;
    *(uint64_t*)0x7fff001fedf8 = v13109;

    // 0x1807ec4f3: mov dword ptr [rbp - 0x1d0], edx
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x1807ec506: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v13152;

    // 0x1807ec516: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v13184;

    // 0x1807ec526: mov dword ptr [rbp - 0x140], edx
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x1807ec52c: and ecx, eax
    *(bytes<0>*)<sym> = t1049;

    // 0x1807ec52e: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fed7b = t1057;
    *(uint8_t*)0x7fff001fed7a = t1058;
    *(uint8_t*)0x7fff001fed79 = t1059;
    *(uint32_t*)0x7fff001fed78 = v13230;

    // 0x1807ec534: and dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = t1060;
    *(uint8_t*)0x7fff001fed62 = t1061;
    *(uint8_t*)0x7fff001fed61 = t1062;
    *(uint32_t*)0x7fff001fed60 = t1049;

    // 0x1807ec53e: and ecx, eax
    *(bytes<0>*)<sym> = t1049;

    // 0x1807ec540: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t1063;
    *(uint8_t*)0x7fff001fee26 = t1064;
    *(uint8_t*)0x7fff001fee25 = t1065;
    *(uint8_t*)0x7fff001fee24 = t1066;
    *(uint8_t*)0x7fff001fee23 = t1067;
    *(uint8_t*)0x7fff001fee22 = t1068;
    *(uint8_t*)0x7fff001fee21 = t1069;
    *(uint64_t*)0x7fff001fee20 = v13260;

    // 0x1807ec544: and r13d, eax
    *(bytes<0>*)<sym> = t1049;

    // 0x1807ec547: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t1070;
    *(uint8_t*)0x7fff001fed76 = t1071;
    *(uint8_t*)0x7fff001fed75 = t1072;
    *(uint8_t*)0x7fff001fed74 = t1073;
    *(uint8_t*)0x7fff001fed73 = t1074;
    *(uint8_t*)0x7fff001fed72 = t1075;
    *(uint8_t*)0x7fff001fed71 = t1076;
    *(uint64_t*)0x7fff001fed70 = v13279;

    // 0x1807ec54e: and r11d, eax
    *(bytes<0>*)<sym> = t1077;

    // 0x1807ec551: mov dword ptr [rbp - 0x104], r11d
    *(uint8_t*)0x7fff001fed2f = t1078;
    *(uint8_t*)0x7fff001fed2e = t1079;
    *(uint8_t*)0x7fff001fed2d = t1080;
    *(uint8_t*)0x7fff001fed2c = t1081;
    *(uint32_t*)0x7fff001fed2c = v13297;

    // 0x1807ec558: and r9d, eax
    *(bytes<0>*)<sym> = t1082;

    // 0x1807ec55b: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t1083;
    *(uint8_t*)0x7fff001fedb6 = t1084;
    *(uint8_t*)0x7fff001fedb5 = t1085;
    *(uint8_t*)0x7fff001fedb4 = t1086;
    *(uint8_t*)0x7fff001fedb3 = t1087;
    *(uint8_t*)0x7fff001fedb2 = t1088;
    *(uint8_t*)0x7fff001fedb1 = t1089;
    *(uint64_t*)0x7fff001fedb0 = v13313;

    // 0x1807ec56b: mov dword ptr [rbp - 0x22c], eax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint32_t*)0x7fff001fec04 = 0x0;

    // 0x1807ec57e: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ec591: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v13388;

    // 0x1807ec59a: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ec5a3: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v13421;

    // 0x1807ec5ac: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ec5b5: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v13453;

    // 0x1807ec5d1: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v13490;

    // 0x1807ec5d9: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v13517;

    // 0x1807ec5e3: cmp dword ptr [rbp - 0x18], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ec602: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v13573;

    // 0x1807ec60e: mov dword ptr [rbp - 0x224], eax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint32_t*)0x7fff001fec0c = 0x0;

    // 0x1807ec614: mov qword ptr [rbp - 0x258], rbx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v13478;

    // 0x1807ec620: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v13616;

    // 0x1807ec627: mov dword ptr [rbp - 0x218], r8d
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint8_t*)0x7fff001fec18 = 0x0;
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x1807ec635: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v13644;

    // 0x1807ec63f: mov dword ptr [rbp - 0x228], ecx
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint8_t*)0x7fff001fec08 = 0x0;
    *(uint32_t*)0x7fff001fec08 = 0x0;

    // 0x1807ec64e: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ec654: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v13693;

    // 0x1807ec662: mov dword ptr [rbp - 0x21c], ecx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint32_t*)0x7fff001fec14 = 0x0;

    // 0x1807ec668: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v13716;

    // 0x1807ec67b: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v13751;

    // 0x1807ec686: shr eax, 1
    *(bytes<0>*)<sym> = t1090;

    // 0x1807ec688: and eax, 0x1f
    *(bytes<0>*)<sym> = t1091;

    // 0x1807ec68b: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t1092;
    *(uint8_t*)0x7fff001fed1e = t1093;
    *(uint8_t*)0x7fff001fed1d = t1094;
    *(uint8_t*)0x7fff001fed1c = t1095;
    *(uint8_t*)0x7fff001fed1b = t1096;
    *(uint8_t*)0x7fff001fed1a = t1097;
    *(uint8_t*)0x7fff001fed19 = t1098;
    *(uint64_t*)0x7fff001fed18 = v13780;

    // 0x1807ec69b: cmp dword ptr [rbp - 0x108], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ec6a5: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v13815;

    // 0x1807ec6b0: cmp r12d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ec6c9: mov qword ptr [rbp - 0x250], rdi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v13586;

    // 0x1807ec6ed: mov dword ptr [rbp - 0x220], ebx
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint8_t*)0x7fff001fec10 = 0x0;
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x1807ec705: mov dword ptr [rbp - 0x208], ebx
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint8_t*)0x7fff001fec28 = 0x0;
    *(uint32_t*)0x7fff001fec28 = 0x0;

    // 0x1807ec711: mov dword ptr [rbp - 0x214], esi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint32_t*)0x7fff001fec1c = 0x0;

    // 0x1807ec71c: cmp dword ptr [rbp - 0x100], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ec726: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v13991;

    // 0x1807ec72c: cmp dword ptr [rbp - 8], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ec734: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v14019;

    // 0x1807ec763: mov dword ptr [rbp - 0x190], r13d
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x1807ec787: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v13845;

    // 0x1807ec798: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v14156;

    // 0x1807ec7a6: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v14177;

    // 0x1807ec7b1: mov dword ptr [rbp - 0x204], edi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint32_t*)0x7fff001fec2c = 0x0;

    // 0x1807ec7bc: mov dword ptr [rbp - 0x100], edx
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x1807ec7c4: mov ebx, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t1049;

    // 0x1807ec7ca: cmp dword ptr [rbp - 0x38], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ec7d0: mov dword ptr [rbp - 0x110], edx
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x1807ec7df: cmp edx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ec82a: mov dword ptr [rbp - 0x210], eax
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint8_t*)0x7fff001fec20 = 0x0;
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x1807ec833: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v14384;

    // 0x1807ec841: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v14405;

    // 0x1807ec84c: mov dword ptr [rbp - 0x1e8], ecx
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x1807ec857: mov dword ptr [rbp - 0x20c], eax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint32_t*)0x7fff001fec24 = 0x0;

    // 0x1807ec865: cmp ecx, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t1099;

    // 0x1807ec86e: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = t1100;

    // 0x1807ec873: cmp dword ptr [rbp - 0x10], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ec879: mov dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1807ec8cc: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v14592;

    // 0x1807ec8d6: mov dword ptr [rbp - 0x108], ecx
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x1807ec8ea: mov dword ptr [rbp - 0x1e4], esi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint32_t*)0x7fff001fec4c = 0x0;

    // 0x1807ec8f4: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v14647;

    // 0x1807ec91e: mov qword ptr [rbp - 0x1d8], r13
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v14367;

    // 0x1807ec940: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v14579;

    // 0x1807ec94b: add r9d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t1101;

    // 0x1807ec963: and eax, ebx
    *(bytes<0>*)<sym> = t1102;

    // 0x1807ec965: mov dword ptr [rbp - 0x200], eax
    *(uint8_t*)0x7fff001fec33 = t1103;
    *(uint8_t*)0x7fff001fec32 = t1104;
    *(uint8_t*)0x7fff001fec31 = t1105;
    *(uint8_t*)0x7fff001fec30 = t1106;
    *(uint32_t*)0x7fff001fec30 = v14819;

    // 0x1807ec974: cmp dword ptr [rbp - 0xc0], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ec97e: mov dword ptr [rbp - 0x1fc], ebx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint32_t*)0x7fff001fec34 = 0x0;

    // 0x1807ec997: shr eax, 0x1a
    *(bytes<0>*)<sym> = t1107;

    // 0x1807ec9b6: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v14946;

    // 0x1807ec9c0: lea r12d, [rax + r15*2]
    *(bytes<0>*)<sym> = t1108;

    // 0x1807ec9d3: and r8d, eax
    *(bytes<0>*)<sym> = t1109;

    // 0x1807ec9d9: and ecx, eax
    *(bytes<0>*)<sym> = t1109;

    // 0x1807ec9db: mov dword ptr [rbp - 0x1ec], ecx
    *(uint8_t*)0x7fff001fec47 = t1110;
    *(uint8_t*)0x7fff001fec46 = t1111;
    *(uint8_t*)0x7fff001fec45 = t1112;
    *(uint8_t*)0x7fff001fec44 = t1113;
    *(uint32_t*)0x7fff001fec44 = v15005;

    // 0x1807ec9eb: and ecx, eax
    *(bytes<0>*)<sym> = t1102;

    // 0x1807ec9ed: mov dword ptr [rbp - 0xfc], ecx
    *(uint8_t*)0x7fff001fed37 = t1114;
    *(uint8_t*)0x7fff001fed36 = t1115;
    *(uint8_t*)0x7fff001fed35 = t1116;
    *(uint8_t*)0x7fff001fed34 = t1117;
    *(uint32_t*)0x7fff001fed34 = v15037;

    // 0x1807eca00: cmp edx, ecx
    *(bytes<0>*)<sym> = t1118;

    // 0x1807eca05: adc r13d, 0xd
    *(bytes<0>*)<sym> = t1119;

    // 0x1807eca0f: cmp eax, edx
    *(bytes<0>*)<sym> = t1120;

    // 0x1807eca15: mov dword ptr [rbp - 0x104], esi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = t1121;
    *(uint32_t*)0x7fff001fed2c = t1122;

    // 0x1807eca1b: shr ecx, 0x1a
    *(bytes<0>*)<sym> = t1123;

    // 0x1807eca1e: lea edx, [rcx + r9*2]
    *(bytes<0>*)<sym> = t1124;

    // 0x1807eca22: and edx, 0x1b
    *(bytes<0>*)<sym> = t1125;

    // 0x1807eca25: mov dword ptr [rbp - 0x1f8], edx
    *(uint8_t*)0x7fff001fec3b = t1126;
    *(uint8_t*)0x7fff001fec3a = t1127;
    *(uint8_t*)0x7fff001fec39 = t1128;
    *(uint8_t*)0x7fff001fec38 = t1129;
    *(uint32_t*)0x7fff001fec38 = v15112;

    // 0x1807eca2e: sub r13d, esi
    *(bytes<0>*)<sym> = t1130;

    // 0x1807eca31: sub r13d, edx
    *(bytes<0>*)<sym> = t1131;

    // 0x1807eca3e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t1132;
    *(uint8_t*)0x7fff001fedb6 = t1133;
    *(uint8_t*)0x7fff001fedb5 = t1134;
    *(uint8_t*)0x7fff001fedb4 = t1135;
    *(uint8_t*)0x7fff001fedb3 = t1136;
    *(uint8_t*)0x7fff001fedb2 = t1137;
    *(uint8_t*)0x7fff001fedb1 = t1138;
    *(uint64_t*)0x7fff001fedb0 = v15156;

    // 0x1807eca48: and ecx, r13d
    *(bytes<0>*)<sym> = t1139;

    // 0x1807eca4b: mov dword ptr [rbp - 0x1f4], ecx
    *(uint8_t*)0x7fff001fec3f = t1140;
    *(uint8_t*)0x7fff001fec3e = t1141;
    *(uint8_t*)0x7fff001fec3d = t1142;
    *(uint8_t*)0x7fff001fec3c = t1143;
    *(uint32_t*)0x7fff001fec3c = v15176;

    // 0x1807eca51: and edx, r13d
    *(bytes<0>*)<sym> = t1144;

    // 0x1807eca54: mov dword ptr [rbp - 0x1f0], edx
    *(uint8_t*)0x7fff001fec43 = t1145;
    *(uint8_t*)0x7fff001fec42 = t1146;
    *(uint8_t*)0x7fff001fec41 = t1147;
    *(uint8_t*)0x7fff001fec40 = t1148;
    *(uint32_t*)0x7fff001fec40 = v15191;

    // 0x1807eca64: cmp dword ptr [rbp - 0x258], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eca71: cmp dword ptr [rbp - 0x260], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eca84: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v15249;

    // 0x1807ecaad: cmp dword ptr [rbp - 0x228], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ecabd: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v15314;

    // 0x1807ecac3: cmp dword ptr [rbp - 0x268], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ecad0: cmp dword ptr [rbp - 0x218], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ecae2: mov dword ptr [rbp - 0xa8], eax
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1807ecaf1: cmp dword ptr [rbp - 0x214], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ecafe: cmp dword ptr [rbp - 0x21c], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ecb13: mov dword ptr [rbp - 0x120], r14d
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x1807ecb22: cmp dword ptr [rbp - 0x128], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ecb3a: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ecb4e: mov dword ptr [rbp - 0x128], eax
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x1807ecb5c: cmp dword ptr [rbp - 0x150], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ecb72: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ecb81: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1807ecb86: cmp dword ptr [rbp - 0x100], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ecb92: cmp dword ptr [rbp - 0xa0], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ecba1: mov dword ptr [rbp - 0x150], edx
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x1807ecbb0: cmp dword ptr [rbp - 0x22c], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ecbc8: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ecbd6: mov dword ptr [rbp - 0xc8], eax
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1807ecbde: cmp dword ptr [rbp - 0x20c], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ecbea: cmp dword ptr [rbp - 0x210], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ecbf9: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1807ecc16: cmp dword ptr [rbp - 0x118], r8d
    *(bytes<0>*)<sym> = t1149;

    // 0x1807ecc31: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ecc3d: or edi, ebx
    *(bytes<0>*)<sym> = t1150;

    // 0x1807ecc41: cmp dword ptr [rbp - 0x90], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ecc60: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1807ecc6f: cmp dword ptr [rbp - 0x130], r14d
    *(bytes<0>*)<sym> = t1151;

    // 0x1807ecc79: mov eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t1100;

    // 0x1807ecc7c: add r15d, eax
    *(bytes<0>*)<sym> = t1152;

    // 0x1807ecc81: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = t1153;

    // 0x1807ecc8c: and esi, eax
    *(bytes<0>*)<sym> = t1154;

    // 0x1807ecc8e: or esi, ebx
    *(bytes<0>*)<sym> = t1155;

    // 0x1807ecc92: cmp dword ptr [rbp - 0x1ec], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807eccb1: mov qword ptr [r8 + r10], rcx
    *(uint64_t*)0x7fff001fecd0 = v16014;

    // 0x1807eccb7: cmp dword ptr [rbp - 0x50], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ecccf: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ecce9: mov ebx, dword ptr [rbp - 0x104]
    *(bytes<0>*)<sym> = t1122;

    // 0x1807eccef: add dword ptr [rbp - 0x1f8], ebx
    *(uint8_t*)0x7fff001fec3b = t1156;
    *(uint8_t*)0x7fff001fec3a = t1157;
    *(uint8_t*)0x7fff001fec39 = t1158;
    *(uint8_t*)0x7fff001fec38 = t1159;
    *(uint32_t*)0x7fff001fec38 = t1160;

    // 0x1807eccf8: and eax, ebx
    *(bytes<0>*)<sym> = t1161;

    // 0x1807ecd03: cmp dword ptr [rbp - 0x1f0], r10d
    *(bytes<0>*)<sym> = t1162;

    // 0x1807ecd0d: or ebx, eax
    *(bytes<0>*)<sym> = t1163;

    // 0x1807ecd16: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v16190;

    // 0x1807ecd1d: cmp r10d, r8d
    *(bytes<0>*)<sym> = t1164;

    // 0x1807ecd23: sub edi, edx
    *(bytes<0>*)<sym> = t1165;

    // 0x1807ecd6c: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x6c;
    *(uint8_t*)0x7fff001fede2 = 0xfb;
    *(uint8_t*)0x7fff001fede1 = 0x7a;
    *(uint64_t*)0x7fff001fede0 = v16286;

    // 0x1807ecdba: imul edi, r15d
    *(bytes<0>*)<sym> = t1166;

    // 0x1807ecdc3: imul eax, r15d
    *(bytes<0>*)<sym> = t1167;

    // 0x1807ecdca: shl r9d, 0xd
    *(bytes<0>*)<sym> = t1168;

    // 0x1807ecdd8: imul r8d, r12d
    *(bytes<0>*)<sym> = t1169;

    // 0x1807ecddf: shl ecx, 0xd
    *(bytes<0>*)<sym> = t1170;

    // 0x1807ecde2: add ecx, edi
    *(bytes<0>*)<sym> = t1171;

    // 0x1807ecde6: add ecx, r9d
    *(bytes<0>*)<sym> = t1172;

    // 0x1807ecdf0: imul r13d, r14d
    *(bytes<0>*)<sym> = t839;

    // 0x1807ecdfb: imul r9d, esi
    *(bytes<0>*)<sym> = t1173;

    // 0x1807ecdff: add r9d, r13d
    *(bytes<0>*)<sym> = t1174;

    // 0x1807ece02: imul r12d, edx
    *(bytes<0>*)<sym> = t838;

    // 0x1807ece06: add r9d, r12d
    *(bytes<0>*)<sym> = t1175;

    // 0x1807ece09: shr r8d, 0xd
    *(bytes<0>*)<sym> = t1176;

    // 0x1807ece0d: add r8d, r9d
    *(bytes<0>*)<sym> = t1177;

    // 0x1807ece10: shr eax, 0xd
    *(bytes<0>*)<sym> = t1178;

    // 0x1807ece13: add eax, r8d
    *(bytes<0>*)<sym> = t1179;

    // 0x1807ece25: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v16524;

    // 0x1807ece29: add qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v16524;

    // 0x1807ece3c: mov dword ptr [rbp - 0xb0], r8d
    *(uint8_t*)0x7fff001fed83 = 0x4;
    *(uint8_t*)0x7fff001fed82 = 0xfb;
    *(uint8_t*)0x7fff001fed81 = 0x7a;
    *(uint8_t*)0x7fff001fed80 = 0x15;
    *(uint32_t*)0x7fff001fed80 = 0x4fb7a15;

    // 0x1807ece49: and ebx, r8d
    *(bytes<0>*)<sym> = t1180;

    // 0x1807ece4f: and r9d, r8d
    *(bytes<0>*)<sym> = t1181;

    // 0x1807ece55: cmp edi, ebx
    *(bytes<0>*)<sym> = t1182;

    // 0x1807ece5b: cmp r9d, ebx
    *(bytes<0>*)<sym> = t1183;

    // 0x1807ece5e: adc r15d, eax
    *(bytes<0>*)<sym> = t1184;

    // 0x1807ece64: mov dword ptr [rbp - 0x130], r15d
    *(uint8_t*)0x7fff001fed03 = t1185;
    *(uint8_t*)0x7fff001fed02 = t1186;
    *(uint8_t*)0x7fff001fed01 = t1187;
    *(uint32_t*)0x7fff001fed00 = v16619;

    // 0x1807ece6b: shl r8d, 0x1a
    *(bytes<0>*)<sym> = t1188;

    // 0x1807ece6f: or r8d, r9d
    *(bytes<0>*)<sym> = t1189;

    // 0x1807eceb6: lea esi, [r10 + r8]
    *(bytes<0>*)<sym> = t1190;

    // 0x1807eceba: and r8d, r11d
    *(bytes<0>*)<sym> = t1191;

    // 0x1807eceda: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ecefa: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ecf1d: mov dword ptr [rbp - 0x1c8], r11d
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x1807ecf40: and r10d, ecx
    *(bytes<0>*)<sym> = t1192;

    // 0x1807ecf45: add r10d, r10d
    *(bytes<0>*)<sym> = t1193;

    // 0x1807ecf4c: sub r9d, r10d
    *(bytes<0>*)<sym> = t1194;

    // 0x1807ecf51: sub esi, r10d
    *(bytes<0>*)<sym> = t1194;

    // 0x1807ecf6a: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v16987;

    // 0x1807ecfb3: and eax, edx
    *(bytes<0>*)<sym> = t1195;

    // 0x1807ecfbb: and r9d, edx
    *(bytes<0>*)<sym> = t1196;

    // 0x1807ecfbe: mov dword ptr [rbp - 0x58], r9d
    *(uint8_t*)0x7fff001feddb = t1197;
    *(uint8_t*)0x7fff001fedda = t1198;
    *(uint8_t*)0x7fff001fedd9 = t1199;
    *(uint32_t*)0x7fff001fedd8 = v17113;

    // 0x1807ecfc2: and ecx, edx
    *(bytes<0>*)<sym> = t1200;

    // 0x1807ecfc7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t1201;
    *(uint8_t*)0x7fff001fee1e = t1202;
    *(uint8_t*)0x7fff001fee1d = t1203;
    *(uint8_t*)0x7fff001fee1c = t1204;
    *(uint8_t*)0x7fff001fee1b = t1205;
    *(uint8_t*)0x7fff001fee1a = t1206;
    *(uint8_t*)0x7fff001fee19 = t1207;
    *(uint64_t*)0x7fff001fee18 = v17129;

    // 0x1807ecfcb: and esi, edx
    *(bytes<0>*)<sym> = t1196;

    // 0x1807ecfcd: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t1208;
    *(uint8_t*)0x7fff001fed9e = t1209;
    *(uint8_t*)0x7fff001fed9d = t1210;
    *(uint8_t*)0x7fff001fed9c = t1211;
    *(uint8_t*)0x7fff001fed9b = t1212;
    *(uint8_t*)0x7fff001fed9a = t1213;
    *(uint8_t*)0x7fff001fed99 = t1214;
    *(uint64_t*)0x7fff001fed98 = v17150;

    // 0x1807ecfdb: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v17177;

    // 0x1807ecfe2: shr r14d, 1
    *(bytes<0>*)<sym> = t1215;

    // 0x1807ecfe5: and r14d, 0x1f
    *(bytes<0>*)<sym> = t1216;

    // 0x1807ecff1: cmp dword ptr [rbp - 0x140], ebx
    *(bytes<0>*)<sym> = 0xfb0485eb;

    // 0x1807ecffe: cmp r8d, eax
    *(bytes<0>*)<sym> = t1217;

    // 0x1807ed004: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v17249;

    // 0x1807ed00d: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ed028: mov dword ptr [r8 + rdx], r15d
    *(uint8_t*)0x7fff001fecd3 = t870;
    *(uint8_t*)0x7fff001fecd2 = t871;
    *(uint8_t*)0x7fff001fecd1 = t872;
    *(uint32_t*)0x7fff001fecd0 = v5829;

    // 0x1807ed03b: cmp r12d, r9d
    *(bytes<0>*)<sym> = t1218;

    // 0x1807ed041: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = t1219;

    // 0x1807ed046: cmp r10d, eax
    *(bytes<0>*)<sym> = t1220;

    // 0x1807ed04d: mov r10d, edi
    *(bytes<0>*)<sym> = t1221;

    // 0x1807ed05e: mov dword ptr [rbp - 0x158], esi
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x1807ed074: and r9d, dword ptr [rbp - 0x130]
    *(bytes<0>*)<sym> = t1222;

    // 0x1807ed082: add r11d, r8d
    *(bytes<0>*)<sym> = t1223;

    // 0x1807ed09a: mov dword ptr [rbp - 0x38], esi
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0xd;

    // 0x1807ed09f: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1807ed0ac: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0xd;

    // 0x1807ed0af: and r9d, 0x3f
    *(bytes<0>*)<sym> = t1224;

    // 0x1807ed0ba: add r11d, eax
    *(bytes<0>*)<sym> = t1225;

    // 0x1807ed0c3: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v17386;

    // 0x1807ed0ca: add r11d, ecx
    *(bytes<0>*)<sym> = t1226;

    // 0x1807ed0d0: mov dword ptr [rbp - 0x20], r10d
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint8_t*)0x7fff001fee10 = t1227;
    *(uint32_t*)0x7fff001fee10 = v17351;

    // 0x1807ed0d4: sub r11d, r10d
    *(bytes<0>*)<sym> = t1228;

    // 0x1807ed0d7: sub r11d, r9d
    *(bytes<0>*)<sym> = t1229;

    // 0x1807ed0dd: and ebx, r8d
    *(bytes<0>*)<sym> = t1230;

    // 0x1807ed0e0: mov dword ptr [rbp - 0x88], ebx
    *(uint8_t*)0x7fff001fedab = t1231;
    *(uint8_t*)0x7fff001fedaa = t1232;
    *(uint8_t*)0x7fff001feda9 = t1233;
    *(uint32_t*)0x7fff001feda8 = v17590;

    // 0x1807ed0f0: cmp ebx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ed0f7: mov dword ptr [rbp - 0x60], r8d
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1807ed114: add r12d, r14d
    *(bytes<0>*)<sym> = t1223;

    // 0x1807ed117: add r12d, eax
    *(bytes<0>*)<sym> = t1234;

    // 0x1807ed124: shr eax, 0x1a
    *(bytes<0>*)<sym> = t1235;

    // 0x1807ed127: add r9d, ecx
    *(bytes<0>*)<sym> = t1236;

    // 0x1807ed12d: sub edx, r9d
    *(bytes<0>*)<sym> = t1237;

    // 0x1807ed130: lea r10d, [rax + rdx*2]
    *(bytes<0>*)<sym> = t1238;

    // 0x1807ed140: and r12d, eax
    *(bytes<0>*)<sym> = t1239;

    // 0x1807ed145: and ecx, eax
    *(bytes<0>*)<sym> = t1240;

    // 0x1807ed147: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = t1241;
    *(uint8_t*)0x7fff001fedda = t1242;
    *(uint8_t*)0x7fff001fedd9 = t1243;
    *(uint32_t*)0x7fff001fedd8 = v17730;

    // 0x1807ed154: and eax, r11d
    *(bytes<0>*)<sym> = t1244;

    // 0x1807ed157: mov dword ptr [rbp - 0xf0], eax
    *(uint8_t*)0x7fff001fed43 = t1245;
    *(uint8_t*)0x7fff001fed42 = t1246;
    *(uint8_t*)0x7fff001fed41 = t1247;
    *(uint32_t*)0x7fff001fed40 = v17768;

    // 0x1807ed164: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t1248;
    *(uint8_t*)0x7fff001fed9e = t1249;
    *(uint8_t*)0x7fff001fed9d = t1250;
    *(uint8_t*)0x7fff001fed9c = t1251;
    *(uint8_t*)0x7fff001fed9b = t1252;
    *(uint8_t*)0x7fff001fed9a = t1253;
    *(uint8_t*)0x7fff001fed99 = t1254;
    *(uint64_t*)0x7fff001fed98 = v17790;

    // 0x1807ed185: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = 0xd;

    // 0x1807ed19e: cmp eax, r8d
    *(bytes<0>*)<sym> = 0xfffffff3;

    // 0x1807ed1a7: mov dword ptr [rbp - 0x18], ebx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1807ed1ad: cmp r14d, r12d
    *(bytes<0>*)<sym> = t1255;

    // 0x1807ed1c6: mov dword ptr [r13 + rsi], r15d
    *(uint32_t*)0x7fff001fecd0 = 0x625625cd;

    // 0x1807ed1d2: add edi, r14d
    *(bytes<0>*)<sym> = t1256;

    // 0x1807ed1d7: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = t1257;

    // 0x1807ed1e1: and esi, r14d
    *(bytes<0>*)<sym> = t1258;

    // 0x1807ed1e4: or esi, r11d
    *(bytes<0>*)<sym> = t1259;

    // 0x1807ed200: cmp dword ptr [rbp - 0x70], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ed20a: test dword ptr [rbp - 8], 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ed223: cmp dword ptr [rbp - 0x48], ebx
    *(bytes<0>*)<sym> = t1260;

    // 0x1807ed23f: mov qword ptr [r13 + r8], r15
    *(uint8_t*)0x7fff001fecd7 = 0x6e;
    *(uint8_t*)0x7fff001fecd6 = 0xb9;
    *(uint8_t*)0x7fff001fecd5 = 0x1;
    *(uint8_t*)0x7fff001fecd4 = 0xc3;
    *(uint8_t*)0x7fff001fecd3 = 0xcf;
    *(uint8_t*)0x7fff001fecd2 = 0x63;
    *(uint8_t*)0x7fff001fecd1 = 0xe;
    *(uint64_t*)0x7fff001fecd0 = v18057;

    // 0x1807ed244: mov edi, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t1219;

    // 0x1807ed247: add edx, edi
    *(bytes<0>*)<sym> = t1261;

    // 0x1807ed24c: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = t1262;

    // 0x1807ed256: and r8d, edi
    *(bytes<0>*)<sym> = t1263;

    // 0x1807ed259: or r8d, r14d
    *(bytes<0>*)<sym> = t1264;

    // 0x1807ed25f: cmp dword ptr [rbp - 0x58], r12d
    *(bytes<0>*)<sym> = t1265;

    // 0x1807ed269: test r9d, r9d
    *(bytes<0>*)<sym> = v17688;

    // 0x1807ed26f: and edx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t1266;

    // 0x1807ed272: or edx, r14d
    *(bytes<0>*)<sym> = t1267;

    // 0x1807ed277: cmp dword ptr [rbp - 0xf0], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ed28b: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t1268;
    *(uint8_t*)0x7fff001fee46 = t1269;
    *(uint8_t*)0x7fff001fee45 = t1270;
    *(uint8_t*)0x7fff001fee44 = t1271;
    *(uint8_t*)0x7fff001fee43 = t1272;
    *(uint8_t*)0x7fff001fee42 = t1273;
    *(uint8_t*)0x7fff001fee41 = t1274;
    *(uint64_t*)0x7fff001fee40 = v18180;

    // 0x1807ed296: mov qword ptr [r12 + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t1275;
    *(uint8_t*)0x7fff001fee7e = t1276;
    *(uint8_t*)0x7fff001fee7d = t1277;
    *(uint8_t*)0x7fff001fee7c = t1278;
    *(uint8_t*)0x7fff001fee7b = t1279;
    *(uint8_t*)0x7fff001fee7a = t1280;
    *(uint8_t*)0x7fff001fee79 = t1281;
    *(uint64_t*)0x7fff001fee78 = v18193;

    // 0x1807ed2a2: mov qword ptr [r12 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t1282;
    *(uint8_t*)0x7fff001feebe = t1283;
    *(uint8_t*)0x7fff001feebd = t1284;
    *(uint8_t*)0x7fff001feebc = t1285;
    *(uint8_t*)0x7fff001feebb = t1286;
    *(uint8_t*)0x7fff001feeba = t1287;
    *(uint8_t*)0x7fff001feeb9 = t1288;
    *(uint64_t*)0x7fff001feeb8 = v18206;

    // 0x1807ed2ae: mov qword ptr [r12 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t1289;
    *(uint8_t*)0x7fff001feec6 = t1290;
    *(uint8_t*)0x7fff001feec5 = t1291;
    *(uint8_t*)0x7fff001feec4 = t1292;
    *(uint8_t*)0x7fff001feec3 = t1293;
    *(uint8_t*)0x7fff001feec2 = t1294;
    *(uint8_t*)0x7fff001feec1 = t1295;
    *(uint64_t*)0x7fff001feec0 = v18219;

    // 0x1807ed2bd: mov qword ptr [r12 + 0x88], r14
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v18232;

    // 0x1807ed2cc: mov qword ptr [r12 + 0xb8], r14
    *(uint8_t*)0x7fff001feeff = t1296;
    *(uint8_t*)0x7fff001feefe = t1297;
    *(uint8_t*)0x7fff001feefd = t1298;
    *(uint8_t*)0x7fff001feefc = t1299;
    *(uint8_t*)0x7fff001feefb = t1300;
    *(uint8_t*)0x7fff001feefa = t1301;
    *(uint8_t*)0x7fff001feef9 = t1302;
    *(uint64_t*)0x7fff001feef8 = v18245;

    // 0x1807ed2db: mov qword ptr [r12 + 0xc8], r14
    *(uint8_t*)0x7fff001fef0f = t1303;
    *(uint8_t*)0x7fff001fef0e = t1304;
    *(uint8_t*)0x7fff001fef0d = t1305;
    *(uint8_t*)0x7fff001fef0c = t1306;
    *(uint8_t*)0x7fff001fef0b = t1307;
    *(uint8_t*)0x7fff001fef0a = t1308;
    *(uint8_t*)0x7fff001fef09 = t1309;
    *(uint64_t*)0x7fff001fef08 = v18258;

    // 0x1807ed2ea: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t1310;
    *(uint8_t*)0x7fff001fef36 = t1311;
    *(uint8_t*)0x7fff001fef35 = t1312;
    *(uint8_t*)0x7fff001fef34 = t1313;
    *(uint8_t*)0x7fff001fef33 = t1314;
    *(uint8_t*)0x7fff001fef32 = t1315;
    *(uint8_t*)0x7fff001fef31 = t1316;
    *(uint64_t*)0x7fff001fef30 = v18271;

    // 0x1807ed2fd: mov qword ptr [r12 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t1317;
    *(uint8_t*)0x7fff001fef66 = t1318;
    *(uint8_t*)0x7fff001fef65 = t1319;
    *(uint8_t*)0x7fff001fef64 = t1320;
    *(uint8_t*)0x7fff001fef63 = t1321;
    *(uint8_t*)0x7fff001fef62 = t1322;
    *(uint8_t*)0x7fff001fef61 = t1323;
    *(uint64_t*)0x7fff001fef60 = v18286;

    // 0x1807ed308: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ed359: add ecx, r8d
    *(bytes<0>*)<sym> = t1324;

    // 0x1807ed35c: sub ecx, eax
    *(bytes<0>*)<sym> = t1325;

    // 0x1807ed3c2: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v18554;

    // 0x1807ed46e: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v18730;

    // 0x1807ed4c2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t1326;
    *(uint8_t*)0x7fff001fefe6 = t1327;
    *(uint8_t*)0x7fff001fefe5 = t1328;
    *(uint8_t*)0x7fff001fefe4 = t1329;
    *(uint8_t*)0x7fff001fefe3 = t1330;
    *(uint8_t*)0x7fff001fefe2 = t1331;
    *(uint8_t*)0x7fff001fefe1 = t1332;
    *(uint64_t*)0x7fff001fefe0 = v18813;

    // 0x1807ed4d4: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v18832;

    // 0x1807ed4dc: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v18751;

    // 0x1803f8078: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x80;
    *(uint64_t*)0x7fff001fee38 = 0x1803f807d;

    // 0x1803f8085: call 0x180032a70
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x80;
    *(uint64_t*)0x7fff001feff8 = 0x1803f808a;

    // 0x180032a70: push r15
    *(uint8_t*)0x7fff001feff7 = t1333;
    *(uint8_t*)0x7fff001feff6 = t1334;
    *(uint8_t*)0x7fff001feff5 = t1335;
    *(uint8_t*)0x7fff001feff4 = t1336;
    *(uint8_t*)0x7fff001feff3 = t1337;
    *(uint8_t*)0x7fff001feff2 = t1338;
    *(uint8_t*)0x7fff001feff1 = t1339;
    *(uint64_t*)0x7fff001feff0 = v19088;

    // 0x180032a72: push r14
    *(uint8_t*)0x7fff001fefef = t1340;
    *(uint8_t*)0x7fff001fefee = t1341;
    *(uint8_t*)0x7fff001fefed = t1342;
    *(uint8_t*)0x7fff001fefec = t1343;
    *(uint8_t*)0x7fff001fefeb = t1344;
    *(uint8_t*)0x7fff001fefea = t1345;
    *(uint8_t*)0x7fff001fefe9 = t1346;
    *(uint64_t*)0x7fff001fefe8 = v19092;

    // 0x180032a74: push rsi
    *(uint8_t*)0x7fff001fefe7 = t1347;
    *(uint8_t*)0x7fff001fefe6 = t1348;
    *(uint8_t*)0x7fff001fefe5 = t1349;
    *(uint8_t*)0x7fff001fefe4 = t1350;
    *(uint8_t*)0x7fff001fefe3 = t1351;
    *(uint8_t*)0x7fff001fefe2 = t1352;
    *(uint8_t*)0x7fff001fefe1 = t1353;
    *(uint64_t*)0x7fff001fefe0 = v19108;

    // 0x180032a75: push rdi
    *(uint8_t*)0x7fff001fefdf = t1354;
    *(uint8_t*)0x7fff001fefde = t1355;
    *(uint8_t*)0x7fff001fefdd = t1356;
    *(uint8_t*)0x7fff001fefdc = t1357;
    *(uint8_t*)0x7fff001fefdb = t1358;
    *(uint8_t*)0x7fff001fefda = t1359;
    *(uint8_t*)0x7fff001fefd9 = t1360;
    *(uint64_t*)0x7fff001fefd8 = v19066;

    // 0x180032a76: push rbp
    *(uint8_t*)0x7fff001fefd7 = t1361;
    *(uint8_t*)0x7fff001fefd6 = t1362;
    *(uint8_t*)0x7fff001fefd5 = t1363;
    *(uint8_t*)0x7fff001fefd4 = t1364;
    *(uint8_t*)0x7fff001fefd3 = t1365;
    *(uint8_t*)0x7fff001fefd2 = t1366;
    *(uint8_t*)0x7fff001fefd1 = t1367;
    *(uint64_t*)0x7fff001fefd0 = v19122;

    // 0x180032a77: push rbx
    *(uint8_t*)0x7fff001fefcf = t1368;
    *(uint8_t*)0x7fff001fefce = t1369;
    *(uint8_t*)0x7fff001fefcd = t1370;
    *(uint8_t*)0x7fff001fefcc = t1371;
    *(uint8_t*)0x7fff001fefcb = t1372;
    *(uint8_t*)0x7fff001fefca = t1373;
    *(uint8_t*)0x7fff001fefc9 = t1374;
    *(uint64_t*)0x7fff001fefc8 = v19100;

    // 0x180032acd: imul ecx, r14d, 0x3c
    *(bytes<0>*)<sym> = t1375;

    // 0x180032adc: test rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032af2: mov word ptr [rdx], bp
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint16_t*)0x7fff001fefc6 = 0x0;

    // 0x180032b40: mov qword ptr [rsp + 0x20], r8
    *(uint8_t*)0x7fff001fefb7 = t1376;
    *(uint8_t*)0x7fff001fefb6 = t1377;
    *(uint8_t*)0x7fff001fefb5 = t1378;
    *(uint8_t*)0x7fff001fefb4 = t1379;
    *(uint8_t*)0x7fff001fefb3 = t1380;
    *(uint8_t*)0x7fff001fefb2 = t1381;
    *(uint8_t*)0x7fff001fefb1 = t1382;
    *(uint64_t*)0x7fff001fefb0 = v19374;

    // 0x180032b4b: call rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0x3;
    *(uint8_t*)0x7fff001fef89 = 0x2b;
    *(uint64_t*)0x7fff001fef88 = 0x180032b4d;

    // 0x910e2cf873b0d1ae: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1383;
    *(uint8_t*)0x910e2cf873b0d1ae = t1383;

    // 0x910e2cf873b0d1b0: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1384;
    *(uint8_t*)0x910e2cf873b0d1ae = t1384;

    // 0x910e2cf873b0d1b2: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1385;
    *(uint8_t*)0x910e2cf873b0d1ae = t1385;

    // 0x910e2cf873b0d1b4: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1386;
    *(uint8_t*)0x910e2cf873b0d1ae = t1386;

    // 0x910e2cf873b0d1b6: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1387;
    *(uint8_t*)0x910e2cf873b0d1ae = t1387;

    // 0x910e2cf873b0d1b8: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1388;
    *(uint8_t*)0x910e2cf873b0d1ae = t1388;

    // 0x910e2cf873b0d1ba: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1389;
    *(uint8_t*)0x910e2cf873b0d1ae = t1389;

    // 0x910e2cf873b0d1bc: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1390;
    *(uint8_t*)0x910e2cf873b0d1ae = t1390;

    // 0x910e2cf873b0d1be: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1391;
    *(uint8_t*)0x910e2cf873b0d1ae = t1391;

    // 0x910e2cf873b0d1c0: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1392;
    *(uint8_t*)0x910e2cf873b0d1ae = t1392;

    // 0x910e2cf873b0d1c2: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1393;
    *(uint8_t*)0x910e2cf873b0d1ae = t1393;

    // 0x910e2cf873b0d1c4: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1394;
    *(uint8_t*)0x910e2cf873b0d1ae = t1394;

    // 0x910e2cf873b0d1c6: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1395;
    *(uint8_t*)0x910e2cf873b0d1ae = t1395;

    // 0x910e2cf873b0d1c8: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1396;
    *(uint8_t*)0x910e2cf873b0d1ae = t1396;

    // 0x910e2cf873b0d1ca: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1397;
    *(uint8_t*)0x910e2cf873b0d1ae = t1397;

    // 0x910e2cf873b0d1cc: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1398;
    *(uint8_t*)0x910e2cf873b0d1ae = t1398;

    // 0x910e2cf873b0d1ce: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1399;
    *(uint8_t*)0x910e2cf873b0d1ae = t1399;

    // 0x910e2cf873b0d1d0: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1400;
    *(uint8_t*)0x910e2cf873b0d1ae = t1400;

    // 0x910e2cf873b0d1d2: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1401;
    *(uint8_t*)0x910e2cf873b0d1ae = t1401;

    // 0x910e2cf873b0d1d4: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1402;
    *(uint8_t*)0x910e2cf873b0d1ae = t1402;

    // 0x910e2cf873b0d1d6: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1403;
    *(uint8_t*)0x910e2cf873b0d1ae = t1403;

    // 0x910e2cf873b0d1d8: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1404;
    *(uint8_t*)0x910e2cf873b0d1ae = t1404;

    // 0x910e2cf873b0d1da: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1405;
    *(uint8_t*)0x910e2cf873b0d1ae = t1405;

    // 0x910e2cf873b0d1dc: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1406;
    *(uint8_t*)0x910e2cf873b0d1ae = t1406;

    // 0x910e2cf873b0d1de: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1407;
    *(uint8_t*)0x910e2cf873b0d1ae = t1407;

    // 0x910e2cf873b0d1e0: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1408;
    *(uint8_t*)0x910e2cf873b0d1ae = t1408;

    // 0x910e2cf873b0d1e2: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1409;
    *(uint8_t*)0x910e2cf873b0d1ae = t1409;

    // 0x910e2cf873b0d1e4: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1410;
    *(uint8_t*)0x910e2cf873b0d1ae = t1410;

    // 0x910e2cf873b0d1e6: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1411;
    *(uint8_t*)0x910e2cf873b0d1ae = t1411;

    // 0x910e2cf873b0d1e8: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1412;
    *(uint8_t*)0x910e2cf873b0d1ae = t1412;

    // 0x910e2cf873b0d1ea: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1413;
    *(uint8_t*)0x910e2cf873b0d1ae = t1413;

    // 0x910e2cf873b0d1ec: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1414;
    *(uint8_t*)0x910e2cf873b0d1ae = t1414;

    // 0x910e2cf873b0d1ee: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1415;
    *(uint8_t*)0x910e2cf873b0d1ae = t1415;

    // 0x910e2cf873b0d1f0: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1416;
    *(uint8_t*)0x910e2cf873b0d1ae = t1416;

    // 0x910e2cf873b0d1f2: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1417;
    *(uint8_t*)0x910e2cf873b0d1ae = t1417;

    // 0x910e2cf873b0d1f4: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1418;
    *(uint8_t*)0x910e2cf873b0d1ae = t1418;

    // 0x910e2cf873b0d1f6: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1419;
    *(uint8_t*)0x910e2cf873b0d1ae = t1419;

    // 0x910e2cf873b0d1f8: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1420;
    *(uint8_t*)0x910e2cf873b0d1ae = t1420;

    // 0x910e2cf873b0d1fa: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1421;
    *(uint8_t*)0x910e2cf873b0d1ae = t1421;

    // 0x910e2cf873b0d1fc: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1422;
    *(uint8_t*)0x910e2cf873b0d1ae = t1422;

    // 0x910e2cf873b0d1fe: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t1423;
    *(uint8_t*)0x910e2cf873b0d1ae = t1423;
```
