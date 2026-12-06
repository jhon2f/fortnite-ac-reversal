# Devirtualized pseudocode — chain driver_1403b6594

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b6594` |
| seed | `0x9a09da83733083dc` |
| insns_emulated | `4000` |
| expected_insns | `1052` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14187a9c4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3531 |
| raw mem_writes | 3432 |
| stmts after lifting | 6963 |
| constant-only writes before fold | 4400 |
| constant-only writes after fold  | 4400 |
| byte-stores coalesced | 360 |
| stmts killed by DCE | 3391 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x2e29c6ef
   rcx = 0x8a7d54cd
   rdx = 0x5c538dde
   r12 = 0x0
   r13 = 0x180543d87128ff98
   rsp = 0x7fff001feba8
   rip = 0x14187a9c8
```

## CSE common sub-expressions

```
    t1 = (v2974 * v2837)
    t2 = (v2982 ^ v2980)
    t3 = (v2986 * v2980)
    t4 = (v2997 >> 0x3c)
    t5 = (v3006 >> 0x20)
    t6 = (v3008 >> (zext<64>(extract<7:0>(v2999)) & 0x3f))
    t7 = (v3024 ^ v3022)
    t8 = (v3026 * v3022)
    t9 = (v3037 >> 0x3c)
   t10 = (v3046 >> 0x20)
   t11 = (v3048 >> (zext<64>(extract<7:0>(v3039)) & 0x3f))
   t12 = (v3015 ^ v2993)
   t13 = (v3062 * v2980)
   t14 = (v3055 ^ v3033)
   t15 = (v3073 * v3022)
   t16 = (v3069 ^ v3080)
   t17 = (v3091 ^ v3084)
   t18 = (v3102 ^ v3100)
   t19 = (v3104 * v3100)
   t20 = (v3115 >> 0x3c)
   t21 = (v3124 >> 0x20)
   t22 = (v3126 >> (zext<64>(extract<7:0>(v3117)) & 0x3f))
   t23 = (v3133 ^ v3111)
   t24 = (v3140 * v3100)
   t25 = (v3147 ^ v3080)
   t26 = (v3169 ^ v3151)
   t27 = (v3171 | v3093)
   t28 = concat(0x0, ((v3190 == 1) ? 0x1 : 0x0))
   t29 = (v3196 ^ v3194)
   t30 = (v3198 * v3194)
   t31 = (v3209 >> 0x3c)
   t32 = (v3218 >> 0x20)
   t33 = (v3220 >> (zext<64>(extract<7:0>(v3211)) & 0x3f))
   t34 = (v3227 ^ v3205)
   t35 = (v3234 * v3194)
   t36 = (v3241 ^ v3080)
   t37 = concat(0x0, ((v3260 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3266)
   t39 = (v3289 ^ v3287)
   t40 = (v3291 * v3287)
   t41 = (v3302 >> 0x3c)
   t42 = (v3311 >> 0x20)
   t43 = (v3313 >> (zext<64>(extract<7:0>(v3304)) & 0x3f))
   t44 = (v3320 ^ v3298)
   t45 = (v3340 ^ v3334)
   t46 = (v3342 * v3334)
   t47 = (v3353 >> 0x3c)
   t48 = (v3362 >> 0x20)
   t49 = (v3364 >> (zext<64>(extract<7:0>(v3355)) & 0x3f))
   t50 = (v3327 * v3287)
   t51 = (v3371 ^ v3349)
   t52 = (v3382 * v3334)
   t53 = (v3378 ^ v3389)
   t54 = (v3402 ^ v3400)
   t55 = (v3415 * v3400)
   t56 = (v3426 >> 0x3c)
   t57 = (v3435 >> 0x20)
   t58 = (v3437 >> (zext<64>(extract<7:0>(v3428)) & 0x3f))
   t59 = (v3451 ^ v3393)
   t60 = (v3444 ^ v3422)
   t61 = (v3471 * v3400)
   t62 = (v3478 ^ v3389)
   t63 = (v3500 ^ v3493)
   t64 = (v3524 ^ v3522)
   t65 = (v3526 * v3522)
   t66 = (v3537 >> 0x3c)
   t67 = (v3546 >> 0x20)
   t68 = (v3548 >> (zext<64>(extract<7:0>(v3539)) & 0x3f))
   t69 = (v3555 ^ v3533)
   t70 = (v3562 * v3522)
   t71 = (v3569 ^ v3389)
   t72 = (v3580 ^ v3573)
   t73 = concat(0x0, ((v3594 == 1) ? 0x1 : 0x0))
   t74 = (v3622 * v3609)
   t75 = (v3624 + v2053)
   t76 = (v3589 | v3509)
   t77 = (v3667 | v3453)
   t78 = concat(extract<63:8>(v3674), ((v3679 == 0) ? 0x1 : 0x0))
   t79 = concat(extract<63:8>(v3674), (((v3679 == 0) ? 0x1 : 0x0) | 0x1))
   t80 = zext<?>(v3691)
   t81 = (v3712 * v3705)
   t82 = (v3718 + v3714)
   t83 = (v4455 * v3267)
   t84 = (v4467 + v4463)
   t85 = (v4469 + v4491)
   t86 = (v4581 * v3806)
   t87 = (v4588 - v4541)
   t88 = (v4602 - v4600)
   t89 = (v4618 + v4610)
   t90 = (v5163 ^ v5159)
   t91 = (v5165 * v5159)
   t92 = (v5176 >> 0x3c)
   t93 = (v5185 >> 0x20)
   t94 = (v5187 >> (zext<64>(extract<7:0>(v5178)) & 0x3f))
   t95 = (v5194 ^ v5172)
   t96 = (v5209 * v5159)
   t97 = (v5222 ^ v5220)
   t98 = (v5226 * v5220)
   t99 = (v5237 >> 0x3c)
  t100 = (v5246 >> 0x20)
  t101 = (v5248 >> (zext<64>(extract<7:0>(v5239)) & 0x3f))
  t102 = (v5255 ^ v5233)
  t103 = (v5262 * v5220)
  t104 = (v5216 ^ v5269)
  t105 = (v5280 ^ v5273)
  t106 = (v5291 ^ v5289)
  t107 = (v5293 * v5289)
  t108 = (v5304 >> 0x3c)
  t109 = (v5313 >> 0x20)
  t110 = (v5315 >> (zext<64>(extract<7:0>(v5306)) & 0x3f))
  t111 = (v5322 ^ v5300)
  t112 = (v5329 * v5289)
  t113 = (v5336 ^ v5269)
  t114 = (v5347 ^ v5340)
  t115 = (v5349 | v5282)
  t116 = concat(0x0, ((v5397 == 1) ? 0x1 : 0x0))
  t117 = (v5403 ^ v5401)
  t118 = (v5407 * v5401)
  t119 = (v5418 >> 0x3c)
  t120 = (v5427 >> 0x20)
  t121 = (v5429 >> (zext<64>(extract<7:0>(v5420)) & 0x3f))
  t122 = (v5436 ^ v5414)
  t123 = (v5456 * v5401)
  t124 = (v5463 ^ v5269)
  t125 = concat(0x0, ((v5491 == 1) ? 0x1 : 0x0))
  t126 = (v5521 ^ v5519)
  t127 = (v5523 * v5519)
  t128 = (v5534 >> 0x3c)
  t129 = (v5543 >> 0x20)
  t130 = (v5545 >> (zext<64>(extract<7:0>(v5536)) & 0x3f))
  t131 = (v5552 ^ v5530)
  t132 = (v5559 * v5519)
  t133 = (v5566 ^ v5269)
  t134 = (v5588 - v5201)
  t135 = (v5606 + v5598)
  t136 = concat(extract<63:8>(v5476), ((v5686 == 1) ? 0x1 : 0x0))
  t137 = concat(extract<63:8>(v5476), 0x0)
  t138 = (v5701 ^ v5697)
  t139 = (v5703 * v5697)
  t140 = (v5714 >> 0x3c)
  t141 = (v5723 >> 0x20)
  t142 = (v5725 >> (zext<64>(extract<7:0>(v5716)) & 0x3f))
  t143 = (v5732 ^ v5710)
  t144 = (v5761 * v5697)
  t145 = (v5768 ^ v3389)
  t146 = (v5790 - v5201)
  t147 = (v5824 + v5816)
  t148 = (v5836 ^ v5834)
  t149 = (v5838 * v5834)
  t150 = (v5849 >> 0x3c)
  t151 = (v5858 >> 0x20)
  t152 = (v5860 >> (zext<64>(extract<7:0>(v5851)) & 0x3f))
  t153 = (v5867 ^ v5845)
  t154 = (v5874 * v5834)
  t155 = (v5881 ^ v3080)
  t156 = (v5903 - v5201)
  t157 = (v5949 + v5941)
  t158 = zext<?>(v6045)
  t159 = zext<?>(v6050)
  t160 = zext<?>(v6058)
  t161 = zext<?>(v6067)
  t162 = zext<?>(v6074)
  t163 = (v6083 >> 0x1d)
  t164 = (v6092 >> 0x1d)
  t165 = zext<?>(v6101)
  t166 = (v6035 ^ v6043)
  t167 = (v6116 - v6109)
  t168 = (v6109 + v6137)
  t169 = zext<?>(v6162)
  t170 = zext<?>(v6165)
  t171 = zext<?>(v6173)
  t172 = zext<?>(v6181)
  t173 = (v6189 >> 0x1e)
  t174 = (v6198 >> 0x1e)
  t175 = zext<?>(v6209)
  t176 = zext<?>(v6212)
  t177 = concat(0x0, (((~(v6229) & ~(v6233)) == 1) ? 0x1 : 0x0))
  t178 = concat(0x0, (((~(v6246) & ~(v6250)) == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v6254)
  t180 = zext<?>(v6265)
  t181 = zext<?>(v6273)
  t182 = zext<?>(v6282)
  t183 = zext<?>(v6291)
  t184 = (v6283 << 0x1e)
  t185 = (v6182 | v6299)
  t186 = (v6313 >> 0x3b)
  t187 = (v6322 >> 0x3b)
  t188 = zext<?>(v6331)
  t189 = (v6043 >> 0x3c)
  t190 = (v6200 >> 0x3c)
  t191 = concat(extract<63:8>(v6213), (((~(v6355) & ~(v6359)) == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v6363)
  t193 = concat(extract<63:8>(v6364), ((v6377 == 1) ? 0x1 : 0x0))
  t194 = concat(0x0, ((((~(v6229) & ~(v6233)) == 1) ? 0x1 : 0x0) & ((v6377 == 1) ? 0x1 : 0x0)))
  t195 = concat(0x0, (((((~(v6229) & ~(v6233)) == 1) ? 0x1 : 0x0) & ((v6377 == 1) ? 0x1 : 0x0)) | (((~(v6355) & ~(v6359)) == 1) ? 0x1 : 0x0)))
  t196 = concat(extract<63:8>(v6213), (((~(v6397) & ~(v6401)) == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v6405)
  t198 = zext<?>(v6414)
  t199 = concat(extract<63:8>(v6415), ((v6428 == 1) ? 0x1 : 0x0))
  t200 = concat(0x0, ((((~(v6246) & ~(v6250)) == 1) ? 0x1 : 0x0) & ((v6428 == 1) ? 0x1 : 0x0)))
  t201 = concat(0x0, (((((~(v6246) & ~(v6250)) == 1) ? 0x1 : 0x0) & ((v6428 == 1) ? 0x1 : 0x0)) | (((~(v6397) & ~(v6401)) == 1) ? 0x1 : 0x0)))
  t202 = concat(0x0, ((((((~(v6246) & ~(v6250)) == 1) ? 0x1 : 0x0) & ((v6428 == 1) ? 0x1 : 0x0)) | (((~(v6397) & ~(v6401)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6331)))
  t203 = concat(extract<63:8>(v6346), (extract<7:0>(v6346) + extract<7:0>(v6339)))
  t204 = concat(extract<63:8>(v6346), ((extract<7:0>(v6346) + extract<7:0>(v6339)) + (((((~(v6229) & ~(v6233)) == 1) ? 0x1 : 0x0) & ((v6377 == 1) ? 0x1 : 0x0)) | (((~(v6355) & ~(v6359)) == 1) ? 0x1 : 0x0))))
  t205 = concat(extract<63:8>(v6346), (((extract<7:0>(v6346) + extract<7:0>(v6339)) + (((((~(v6229) & ~(v6233)) == 1) ? 0x1 : 0x0) & ((v6377 == 1) ? 0x1 : 0x0)) | (((~(v6355) & ~(v6359)) == 1) ? 0x1 : 0x0))) - ((((((~(v6246) & ~(v6250)) == 1) ? 0x1 : 0x0) & ((v6428 == 1) ? 0x1 : 0x0)) | (((~(v6397) & ~(v6401)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6331))))
  t206 = (v6478 & v6306)
  t207 = zext<?>(v6488)
  t208 = (v6489 << 0x3c)
  t209 = (v6480 - v6498)
  t210 = (v6500 + v6491)
  t211 = (v6530 - v6522)
  t212 = (v6608 * v6610)
  t213 = (v6616 * v6610)
  t214 = (v6610 - v6601)
  t215 = (v6643 + v6601)
  t216 = (v6691 - v6683)
  t217 = (v6701 + v6693)
  t218 = (v6753 - v6655)
  t219 = (v6612 - v6655)
  t220 = zext<?>(v6929)
  t221 = (v6934 * v6930)
  t222 = (v6930 - v6498)
  t223 = (v6936 - v6498)
  t224 = (v7148 + v7140)
  t225 = (v7276 * v7274)
  t226 = (v7309 * v7305)
  t227 = (v7364 * v7366)
  t228 = (v7366 - v7346)
  t229 = (v7368 - v7346)
  t230 = (v7346 + v7380)
  t231 = (v7384 - v7380)
  t232 = (v7372 - v7380)
  t233 = (v7561 * v3609)
  t234 = concat(extract<63:8>(v7588), (v3690 & 0x41))
  t235 = zext<?>(v7598)
  t236 = (v7601 * v3628)
  t237 = (v7608 + v7568)
  t238 = (v7631 * v7633)
  t239 = (v7662 * v7664)
  t240 = (v7140 + v3338)
  t241 = (v7706 - v7714)
  t242 = (v7714 + v7120)
  t243 = (v7734 + v7732)
  t244 = (v7804 - v7802)
  t245 = (v7873 - v6683)
  t246 = (v7895 + v7893)
  t247 = (v7909 - v6683)
  t248 = (v7937 + v7935)
  t249 = (v8203 - v8199)
  t250 = (v8852 ^ v8199)
  t251 = -(v8876)
  t252 = (v8934 + v8915)
  t253 = (v11509 >> 0x2)
  t254 = zext<?>(v11518)
  t255 = zext<?>(v11580)
  t256 = zext<?>(v11632)
  t257 = zext<?>(v11722)
  t258 = zext<?>(v11730)
  t259 = zext<?>(v11740)
  t260 = zext<?>(v11752)
  t261 = zext<?>(v11760)
  t262 = zext<?>(v11773)
  t263 = zext<?>(v11782)
  t264 = zext<?>(v11790)
  t265 = concat(extract<63:16>(v11656), extract<15:0>(v11580))
  t266 = zext<?>(v11817)
  t267 = zext<?>(v11841)
  t268 = zext<?>(v11850)
  t269 = zext<?>(v11859)
  t270 = zext<?>(v11862)
  t271 = zext<?>(v11870)
  t272 = concat(extract<63:16>(v11863), (extract<15:0>(v11862) + zext<?>(v11880)))
  t273 = concat(extract<63:16>(v11656), (extract<15:0>(v11580) + zext<?>(v11896)))
  t274 = zext<?>(v11912)
  t275 = zext<?>(v11921)
  t276 = zext<?>(v11929)
  t277 = zext<?>(v11938)
  t278 = zext<?>(v13186)
  t279 = zext<?>(v13194)
  t280 = zext<?>(v13213)
  t281 = zext<?>(v13224)
  t282 = zext<?>(v13452)
  t283 = zext<?>(v13499)
  t284 = zext<?>(v13514)
  t285 = concat(extract<63:16>(v14523), (extract<15:0>(v11580) + zext<?>(v14537)))
  t286 = zext<?>(v14665)
  t287 = zext<?>(v14712)
  t288 = concat(extract<63:16>(v14666), (extract<15:0>(v11580) + zext<?>(v14537)))
  t289 = zext<?>(v14736)
  t290 = zext<?>(v14749)
  t291 = zext<?>(v14768)
  t292 = zext<?>(v14771)
  t293 = concat(extract<63:16>(v14772), (extract<15:0>(v14771) + zext<?>(v14783)))
  t294 = concat(extract<63:16>(v14737), ((extract<15:0>(v11580) + zext<?>(v14537)) + zext<?>(v14799)))
  t295 = zext<?>(v14813)
  t296 = zext<?>(v15240)
  t297 = zext<?>(v16150)
  t298 = (v16371 & v16373)
  t299 = (v16375 + v16375)
  t300 = (v16369 + v16373)
  t301 = (v16390 - v16382)
  t302 = (v16373 >> 0x29)
  t303 = (v16411 >> 0x29)
  t304 = zext<?>(v16420)
  t305 = (v16361 + v16472)
  t306 = (v16486 & v16484)
  t307 = (v16392 & v16484)
  t308 = (v16502 >> 0x2a)
  t309 = (v16402 >> 0x2a)
  t310 = zext<?>(v16526)
  t311 = (v16394 & v16484)
  t312 = zext<?>(v16550)
  t313 = (v16551 << 0x2a)
  t314 = (v16572 | v16535)
  t315 = (v16586 + v16579)
  t316 = (v16588 - v16472)
  t317 = (v16476 + v16616)
  t318 = -(v16616)
  t319 = (v16645 + v16620)
  t320 = (v16369 - v16579)
  t321 = (v16865 + v16579)
  t322 = -(v17465)
  t323 = (v17491 + v17499)
  t324 = (v17483 + v17505)
  t325 = (v17491 - v17505)
  t326 = (v17499 * v17529)
  t327 = (v17535 + v17517)
  t328 = (v17509 + v17555)
  t329 = (v17539 - v17555)
  t330 = (v17547 - v17555)
  t331 = (v17559 + v17583)
  t332 = (v17575 - v17583)
  t333 = (v18413 + v18394)
  t334 = zext<?>(v18456)
  t335 = zext<?>(v18459)
  t336 = zext<?>(v18467)
  t337 = zext<?>(v18470)
  t338 = (v18478 >> 0x1d)
  t339 = zext<?>(v18487)
  t340 = zext<?>(v18490)
  t341 = zext<?>(v18506)
  t342 = zext<?>(v18515)
  t343 = (v18507 << 0x1d)
  t344 = (v18471 | v18523)
  t345 = (v18452 >> 0x3a)
  t346 = concat(extract<63:8>(v18537), (extract<7:0>(v18537) + zext<?>(v18546)))
  t347 = (v18791 & v18530)
  t348 = zext<?>(v18801)
  t349 = (v18802 << 0x3a)
  t350 = (v18793 | v18804)
  t351 = (v18811 - v18818)
  t352 = (v21458 ^ v21454)
  t353 = (v21460 * v21454)
  t354 = (v21471 >> 0x3c)
  t355 = (v21480 >> 0x20)
  t356 = (v21482 >> (zext<64>(extract<7:0>(v21473)) & 0x3f))
  t357 = (v21489 ^ v21467)
  t358 = (v21519 * v21454)
  t359 = (v21532 ^ v21530)
  t360 = (v21534 * v21530)
  t361 = (v21545 >> 0x3c)
  t362 = (v21554 >> 0x20)
  t363 = (v21556 >> (zext<64>(extract<7:0>(v21547)) & 0x3f))
  t364 = (v21572 ^ v21570)
  t365 = (v21574 * v21570)
  t366 = (v21585 >> 0x3c)
  t367 = (v21594 >> 0x20)
  t368 = (v21596 >> (zext<64>(extract<7:0>(v21587)) & 0x3f))
  t369 = (v21563 ^ v21541)
  t370 = (v21610 * v21530)
  t371 = (v21603 ^ v21581)
  t372 = (v21621 * v21570)
  t373 = (v21617 ^ v21526)
  t374 = (v21650 + v21632)
  t375 = (v21628 ^ v21526)
  t376 = (v21667 ^ v21660)
  t377 = concat(0x0, ((v21681 == 0) ? 0x1 : 0x0))
  t378 = (v21698 ^ v21696)
  t379 = (v21700 * v21696)
  t380 = (v21711 >> 0x3c)
  t381 = (v21720 >> 0x20)
  t382 = (v21722 >> (zext<64>(extract<7:0>(v21713)) & 0x3f))
  t383 = (v21729 ^ v21707)
  t384 = (v21736 * v21696)
  t385 = (v21743 ^ v21526)
  t386 = (v21754 ^ v21747)
  t387 = concat(0x0, ((v21768 == 0) ? 0x1 : 0x0))
  t388 = (v21763 | v21676)
  t389 = concat(0x0, ((v21795 == 1) ? 0x1 : 0x0))
  t390 = (v21456 ^ v21799)
  t391 = (v21801 * v21799)
  t392 = (v21812 >> 0x3c)
  t393 = (v21821 >> 0x20)
  t394 = (v21823 >> (zext<64>(extract<7:0>(v21814)) & 0x3f))
  t395 = (v21830 ^ v21808)
  t396 = (v21837 * v21799)
  t397 = (v21844 ^ v21526)
  t398 = concat(0x0, ((v21870 == 0) ? 0x1 : 0x0))
  t399 = concat(0x0, ((v21870 == 1) ? 0x1 : 0x0))
  t400 = zext<?>(v21953)
  t401 = (v21652 * v21961)
  t402 = (v22211 - v22183)
  t403 = (v22221 + v22183)
  t404 = (v22440 - v22432)
  t405 = (v22450 + v22442)
  t406 = (v22674 - v22464)
  t407 = (v22880 - v22464)
  t408 = (v22944 + v22890)
  t409 = (v23041 - v23033)
  t410 = (v23333 - v22464)
  t411 = (v23367 + v23359)
  t412 = (v23033 + v18563)
  t413 = (v23393 + v23385)
  t414 = (v23446 * v23448)
  t415 = -(v23662)
  t416 = (v23700 * v23662)
  t417 = (v23702 - v23683)
  t418 = (v23662 + v23718)
  t419 = -(v23718)
  t420 = (v23765 * v23767)
  t421 = (v23796 | v21683)
  t422 = (v23805 | v23798)
  t423 = (v23687 | v23807)
  t424 = extract<63:56>(v2048)
  t425 = extract<55:48>(v2048)
  t426 = extract<47:40>(v2048)
  t427 = extract<39:32>(v2048)
  t428 = extract<31:24>(v2048)
  t429 = extract<23:16>(v2048)
  t430 = extract<15:8>(v2048)
  t431 = extract<63:56>(v2050)
  t432 = extract<55:48>(v2050)
  t433 = extract<47:40>(v2050)
  t434 = extract<39:32>(v2050)
  t435 = extract<31:24>(v2050)
  t436 = extract<23:16>(v2050)
  t437 = extract<15:8>(v2050)
  t438 = extract<63:56>(v2054)
  t439 = extract<55:48>(v2054)
  t440 = extract<47:40>(v2054)
  t441 = extract<39:32>(v2054)
  t442 = extract<31:24>(v2054)
  t443 = extract<23:16>(v2054)
  t444 = extract<15:8>(v2054)
  t445 = extract<63:56>(v2058)
  t446 = extract<55:48>(v2058)
  t447 = extract<47:40>(v2058)
  t448 = extract<39:32>(v2058)
  t449 = extract<31:24>(v2058)
  t450 = extract<23:16>(v2058)
  t451 = extract<15:8>(v2058)
  t452 = extract<63:56>(v2056)
  t453 = extract<55:48>(v2056)
  t454 = extract<47:40>(v2056)
  t455 = extract<39:32>(v2056)
  t456 = extract<31:24>(v2056)
  t457 = extract<23:16>(v2056)
  t458 = extract<15:8>(v2056)
  t459 = extract<63:56>(v2051)
  t460 = extract<55:48>(v2051)
  t461 = extract<47:40>(v2051)
  t462 = extract<39:32>(v2051)
  t463 = extract<31:24>(v2051)
  t464 = extract<23:16>(v2051)
  t465 = extract<15:8>(v2051)
  t466 = extract<63:56>(v2053)
  t467 = extract<55:48>(v2053)
  t468 = extract<47:40>(v2053)
  t469 = extract<39:32>(v2053)
  t470 = extract<31:24>(v2053)
  t471 = extract<23:16>(v2053)
  t472 = extract<15:8>(v2053)
  t473 = extract<63:56>(v2055)
  t474 = extract<55:48>(v2055)
  t475 = extract<47:40>(v2055)
  t476 = extract<39:32>(v2055)
  t477 = extract<31:24>(v2055)
  t478 = extract<23:16>(v2055)
  t479 = extract<15:8>(v2055)
  t480 = extract<63:56>(v2057)
  t481 = extract<55:48>(v2057)
  t482 = extract<47:40>(v2057)
  t483 = extract<39:32>(v2057)
  t484 = extract<31:24>(v2057)
  t485 = extract<23:16>(v2057)
  t486 = extract<15:8>(v2057)
  t487 = extract<63:56>(v2403)
  t488 = extract<55:48>(v2403)
  t489 = extract<47:40>(v2403)
  t490 = extract<39:32>(v2403)
  t491 = extract<31:24>(v2403)
  t492 = extract<23:16>(v2403)
  t493 = extract<15:8>(v2403)
  t494 = extract<63:56>(v2059)
  t495 = extract<55:48>(v2059)
  t496 = extract<47:40>(v2059)
  t497 = extract<39:32>(v2059)
  t498 = extract<31:24>(v2059)
  t499 = extract<23:16>(v2059)
  t500 = extract<15:8>(v2059)
  t501 = extract<63:56>(v2049)
  t502 = extract<55:48>(v2049)
  t503 = extract<47:40>(v2049)
  t504 = extract<39:32>(v2049)
  t505 = extract<31:24>(v2049)
  t506 = extract<23:16>(v2049)
  t507 = extract<15:8>(v2049)
  t508 = extract<63:56>(v2837)
  t509 = extract<55:48>(v2837)
  t510 = extract<47:40>(v2837)
  t511 = extract<39:32>(v2837)
  t512 = extract<31:24>(v2837)
  t513 = extract<23:16>(v2837)
  t514 = extract<15:8>(v2837)
  t515 = extract<63:56>(v3080)
  t516 = extract<55:48>(v3080)
  t517 = extract<47:40>(v3080)
  t518 = extract<39:32>(v3080)
  t519 = extract<31:24>(v3080)
  t520 = extract<23:16>(v3080)
  t521 = extract<15:8>(v3080)
  t522 = (v3245 - v3252)
  t523 = (extract<31:0>(v3264) & extract<31:0>(v3192))
  t524 = extract<63:56>(v3267)
  t525 = extract<55:48>(v3267)
  t526 = extract<47:40>(v3267)
  t527 = extract<39:32>(v3267)
  t528 = extract<31:24>(v3266)
  t529 = extract<23:16>(v3266)
  t530 = extract<15:8>(v3266)
  t531 = extract<63:56>(v3338)
  t532 = extract<55:48>(v3338)
  t533 = extract<47:40>(v3338)
  t534 = extract<39:32>(v3338)
  t535 = extract<31:24>(v3338)
  t536 = extract<23:16>(v3338)
  t537 = extract<15:8>(v3338)
  t538 = extract<63:56>(v3453)
  t539 = extract<55:48>(v3453)
  t540 = extract<47:40>(v3453)
  t541 = extract<39:32>(v3453)
  t542 = extract<31:24>(v3453)
  t543 = extract<23:16>(v3453)
  t544 = extract<15:8>(v3453)
  t545 = extract<63:56>(v3389)
  t546 = extract<55:48>(v3389)
  t547 = extract<47:40>(v3389)
  t548 = extract<39:32>(v3389)
  t549 = extract<31:24>(v3389)
  t550 = extract<23:16>(v3389)
  t551 = extract<15:8>(v3389)
  t552 = extract<63:56>(v3502)
  t553 = extract<55:48>(v3502)
  t554 = extract<47:40>(v3502)
  t555 = extract<39:32>(v3502)
  t556 = extract<31:24>(v3502)
  t557 = extract<23:16>(v3502)
  t558 = extract<15:8>(v3502)
  t559 = extract<63:56>(v3609)
  t560 = extract<55:48>(v3609)
  t561 = extract<47:40>(v3609)
  t562 = extract<39:32>(v3609)
  t563 = extract<31:24>(v3609)
  t564 = extract<23:16>(v3609)
  t565 = extract<15:8>(v3609)
  t566 = extract<63:56>(v3628)
  t567 = extract<55:48>(v3628)
  t568 = extract<47:40>(v3628)
  t569 = extract<39:32>(v3628)
  t570 = extract<31:24>(v3628)
  t571 = extract<23:16>(v3628)
  t572 = extract<15:8>(v3628)
  t573 = (((v3679 == 0) ? 0x1 : 0x0) | 0x1)
  t574 = zext<?>(v3690)
  t575 = extract<63:56>(v3692)
  t576 = extract<55:48>(v3692)
  t577 = extract<47:40>(v3692)
  t578 = extract<39:32>(v3692)
  t579 = extract<31:24>(v3691)
  t580 = extract<23:16>(v3691)
  t581 = extract<15:8>(v3691)
  t582 = extract<63:56>(v3767)
  t583 = extract<55:48>(v3767)
  t584 = extract<47:40>(v3767)
  t585 = extract<39:32>(v3767)
  t586 = extract<31:24>(v3767)
  t587 = extract<23:16>(v3767)
  t588 = extract<15:8>(v3767)
  t589 = extract<63:56>(v3780)
  t590 = extract<55:48>(v3780)
  t591 = extract<47:40>(v3780)
  t592 = extract<39:32>(v3780)
  t593 = extract<31:24>(v3780)
  t594 = extract<23:16>(v3780)
  t595 = extract<15:8>(v3780)
  t596 = extract<63:56>(v3806)
  t597 = extract<55:48>(v3806)
  t598 = extract<47:40>(v3806)
  t599 = extract<39:32>(v3806)
  t600 = extract<31:24>(v3806)
  t601 = extract<23:16>(v3806)
  t602 = extract<15:8>(v3806)
  t603 = extract<63:56>(v3832)
  t604 = extract<55:48>(v3832)
  t605 = extract<47:40>(v3832)
  t606 = extract<39:32>(v3832)
  t607 = extract<31:24>(v3832)
  t608 = extract<23:16>(v3832)
  t609 = extract<15:8>(v3832)
  t610 = extract<63:56>(v3847)
  t611 = extract<55:48>(v3847)
  t612 = extract<47:40>(v3847)
  t613 = extract<39:32>(v3847)
  t614 = extract<31:24>(v3847)
  t615 = extract<23:16>(v3847)
  t616 = extract<15:8>(v3847)
  t617 = extract<63:56>(v3860)
  t618 = extract<55:48>(v3860)
  t619 = extract<47:40>(v3860)
  t620 = extract<39:32>(v3860)
  t621 = extract<31:24>(v3860)
  t622 = extract<23:16>(v3860)
  t623 = extract<15:8>(v3860)
  t624 = extract<63:56>(v3873)
  t625 = extract<55:48>(v3873)
  t626 = extract<47:40>(v3873)
  t627 = extract<39:32>(v3873)
  t628 = extract<31:24>(v3873)
  t629 = extract<23:16>(v3873)
  t630 = extract<15:8>(v3873)
  t631 = extract<63:56>(v3886)
  t632 = extract<55:48>(v3886)
  t633 = extract<47:40>(v3886)
  t634 = extract<39:32>(v3886)
  t635 = extract<31:24>(v3886)
  t636 = extract<23:16>(v3886)
  t637 = extract<15:8>(v3886)
  t638 = (v5476 - v5483)
  t639 = extract<63:56>(v5570)
  t640 = extract<55:48>(v5570)
  t641 = extract<47:40>(v5570)
  t642 = extract<39:32>(v5570)
  t643 = extract<31:24>(v5570)
  t644 = extract<23:16>(v5570)
  t645 = extract<15:8>(v5570)
  t646 = extract<63:56>((v3502 | v5670))
  t647 = extract<55:48>((v3502 | v5670))
  t648 = extract<47:40>((v3502 | v5670))
  t649 = extract<39:32>((v3502 | v5670))
  t650 = extract<31:24>((v3502 | v5670))
  t651 = extract<23:16>((v3502 | v5670))
  t652 = extract<15:8>((v3502 | v5670))
  t653 = (v3502 | v5670)
  t654 = extract<63:56>(v5772)
  t655 = extract<55:48>(v5772)
  t656 = extract<47:40>(v5772)
  t657 = extract<39:32>(v5772)
  t658 = extract<31:24>(v5772)
  t659 = extract<23:16>(v5772)
  t660 = extract<15:8>(v5772)
  t661 = extract<63:56>(v5885)
  t662 = extract<55:48>(v5885)
  t663 = extract<47:40>(v5885)
  t664 = extract<39:32>(v5885)
  t665 = extract<31:24>(v5885)
  t666 = extract<23:16>(v5885)
  t667 = extract<15:8>(v5885)
  t668 = extract<31:0>(v6043)
  t669 = (v6045 & extract<31:0>(v6048))
  t670 = (v6050 + v6050)
  t671 = extract<31:0>((v6043 + v6048))
  t672 = (v6067 - v6058)
  t673 = (extract<31:0>(v6085) & extract<31:0>(v6094))
  t674 = extract<63:56>(v6118)
  t675 = extract<55:48>(v6118)
  t676 = extract<47:40>(v6118)
  t677 = extract<39:32>(v6118)
  t678 = extract<31:24>(v6118)
  t679 = extract<23:16>(v6118)
  t680 = extract<15:8>(v6118)
  t681 = extract<63:56>(v6141)
  t682 = extract<55:48>(v6141)
  t683 = extract<47:40>(v6141)
  t684 = extract<39:32>(v6141)
  t685 = extract<31:24>(v6141)
  t686 = extract<23:16>(v6141)
  t687 = extract<15:8>(v6141)
  t688 = extract<31:0>(v6070)
  t689 = (v6162 & 0x3fffffff)
  t690 = (v6067 & 0x3fffffff)
  t691 = (v6074 & 0x3fffffff)
  t692 = extract<31:0>((v6191 + v6202))
  t693 = (extract<31:0>(v6202) & 0x3fffffff)
  t694 = (v6165 - v6173)
  t695 = (v6181 - v6173)
  t696 = (v6209 + extract<31:0>(v6235))
  t697 = (v6254 & 0x3fffffff)
  t698 = (v6254 - v6101)
  t699 = (v6273 - extract<31:0>(v6252))
  t700 = (0x3fffffff & v6282)
  t701 = (extract<31:0>(v6315) & extract<31:0>(v6324))
  t702 = (v6212 - v6265)
  t703 = (extract<31:0>(v6191) + extract<31:0>(v6235))
  t704 = (v6363 & 0x3fffffff)
  t705 = (v6291 - v6265)
  t706 = (v6101 + extract<31:0>(v6252))
  t707 = -(v6405)
  t708 = (v6414 & 0x3fffffff)
  t709 = (((extract<7:0>(v6346) + extract<7:0>(v6339)) + (((((~(v6229) & ~(v6233)) == 1) ? 0x1 : 0x0) & ((v6377 == 1) ? 0x1 : 0x0)) | (((~(v6355) & ~(v6359)) == 1) ? 0x1 : 0x0))) - ((((((~(v6246) & ~(v6250)) == 1) ? 0x1 : 0x0) & ((v6428 == 1) ? 0x1 : 0x0)) | (((~(v6397) & ~(v6401)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6331)))
  t710 = zext<?>(v6487)
  t711 = extract<63:56>(v6618)
  t712 = extract<55:48>(v6618)
  t713 = extract<47:40>(v6618)
  t714 = extract<39:32>(v6618)
  t715 = extract<31:24>(v6618)
  t716 = extract<23:16>(v6618)
  t717 = extract<15:8>(v6618)
  t718 = extract<63:56>(v6753)
  t719 = extract<55:48>(v6753)
  t720 = extract<47:40>(v6753)
  t721 = extract<39:32>(v6753)
  t722 = extract<31:24>(v6753)
  t723 = extract<23:16>(v6753)
  t724 = extract<15:8>(v6753)
  t725 = extract<63:56>(v6655)
  t726 = extract<55:48>(v6655)
  t727 = extract<47:40>(v6655)
  t728 = extract<39:32>(v6655)
  t729 = extract<31:24>(v6655)
  t730 = extract<23:16>(v6655)
  t731 = extract<15:8>(v6655)
  t732 = (extract<31:0>(v3860) * 0x382674f5)
  t733 = extract<63:56>(v7070)
  t734 = extract<55:48>(v7070)
  t735 = extract<47:40>(v7070)
  t736 = extract<39:32>(v7070)
  t737 = extract<31:24>(v7070)
  t738 = extract<23:16>(v7070)
  t739 = extract<15:8>(v7070)
  t740 = extract<63:56>(v7158)
  t741 = extract<55:48>(v7158)
  t742 = extract<47:40>(v7158)
  t743 = extract<39:32>(v7158)
  t744 = extract<31:24>(v7158)
  t745 = extract<23:16>(v7158)
  t746 = extract<15:8>(v7158)
  t747 = extract<63:56>(v7217)
  t748 = extract<55:48>(v7217)
  t749 = extract<47:40>(v7217)
  t750 = extract<39:32>(v7217)
  t751 = extract<31:24>(v7217)
  t752 = extract<23:16>(v7217)
  t753 = extract<15:8>(v7217)
  t754 = extract<63:56>(v7286)
  t755 = extract<55:48>(v7286)
  t756 = extract<47:40>(v7286)
  t757 = extract<39:32>(v7286)
  t758 = extract<31:24>(v7286)
  t759 = extract<23:16>(v7286)
  t760 = extract<15:8>(v7286)
  t761 = extract<63:56>(v7319)
  t762 = extract<55:48>(v7319)
  t763 = extract<47:40>(v7319)
  t764 = extract<39:32>(v7319)
  t765 = extract<31:24>(v7319)
  t766 = extract<23:16>(v7319)
  t767 = extract<15:8>(v7319)
  t768 = extract<63:56>(v7442)
  t769 = extract<55:48>(v7442)
  t770 = extract<47:40>(v7442)
  t771 = extract<39:32>(v7442)
  t772 = extract<31:24>(v7442)
  t773 = extract<23:16>(v7442)
  t774 = extract<15:8>(v7442)
  t775 = (v3690 & 0x41)
  t776 = zext<?>(v7597)
  t777 = extract<63:56>(v7612)
  t778 = extract<55:48>(v7612)
  t779 = extract<47:40>(v7612)
  t780 = extract<39:32>(v7612)
  t781 = extract<31:24>(v7612)
  t782 = extract<23:16>(v7612)
  t783 = extract<15:8>(v7612)
  t784 = extract<63:56>(v7643)
  t785 = extract<55:48>(v7643)
  t786 = extract<47:40>(v7643)
  t787 = extract<39:32>(v7643)
  t788 = extract<31:24>(v7643)
  t789 = extract<23:16>(v7643)
  t790 = extract<15:8>(v7643)
  t791 = extract<63:56>(v7674)
  t792 = extract<55:48>(v7674)
  t793 = extract<47:40>(v7674)
  t794 = extract<39:32>(v7674)
  t795 = extract<31:24>(v7674)
  t796 = extract<23:16>(v7674)
  t797 = extract<15:8>(v7674)
  t798 = extract<63:56>(v7748)
  t799 = extract<55:48>(v7748)
  t800 = extract<47:40>(v7748)
  t801 = extract<39:32>(v7748)
  t802 = extract<31:24>(v7748)
  t803 = extract<23:16>(v7748)
  t804 = extract<15:8>(v7748)
  t805 = extract<63:56>(v7781)
  t806 = extract<55:48>(v7781)
  t807 = extract<47:40>(v7781)
  t808 = extract<39:32>(v7781)
  t809 = extract<31:24>(v7781)
  t810 = extract<23:16>(v7781)
  t811 = extract<15:8>(v7781)
  t812 = extract<63:56>(v7854)
  t813 = extract<55:48>(v7854)
  t814 = extract<47:40>(v7854)
  t815 = extract<39:32>(v7854)
  t816 = extract<31:24>(v7854)
  t817 = extract<23:16>(v7854)
  t818 = extract<15:8>(v7854)
  t819 = extract<63:56>(v8172)
  t820 = extract<55:48>(v8172)
  t821 = extract<47:40>(v8172)
  t822 = extract<39:32>(v8172)
  t823 = extract<31:24>(v8172)
  t824 = extract<23:16>(v8172)
  t825 = extract<15:8>(v8172)
  t826 = extract<63:56>(v8852)
  t827 = extract<55:48>(v8852)
  t828 = extract<47:40>(v8852)
  t829 = extract<39:32>(v8852)
  t830 = extract<31:24>(v8852)
  t831 = extract<23:16>(v8852)
  t832 = extract<15:8>(v8852)
  t833 = extract<63:56>(v8199)
  t834 = extract<55:48>(v8199)
  t835 = extract<47:40>(v8199)
  t836 = extract<39:32>(v8199)
  t837 = extract<31:24>(v8199)
  t838 = extract<23:16>(v8199)
  t839 = extract<15:8>(v8199)
  t840 = extract<63:56>(v8876)
  t841 = extract<55:48>(v8876)
  t842 = extract<47:40>(v8876)
  t843 = extract<39:32>(v8876)
  t844 = extract<31:24>(v8876)
  t845 = extract<23:16>(v8876)
  t846 = extract<15:8>(v8876)
  t847 = extract<63:56>(v8915)
  t848 = extract<55:48>(v8915)
  t849 = extract<47:40>(v8915)
  t850 = extract<39:32>(v8915)
  t851 = extract<31:24>(v8915)
  t852 = extract<23:16>(v8915)
  t853 = extract<15:8>(v8915)
  t854 = extract<63:56>(v8936)
  t855 = extract<55:48>(v8936)
  t856 = extract<47:40>(v8936)
  t857 = extract<39:32>(v8936)
  t858 = extract<31:24>(v8936)
  t859 = extract<23:16>(v8936)
  t860 = extract<15:8>(v8936)
  t861 = extract<63:56>(v9209)
  t862 = extract<55:48>(v9209)
  t863 = extract<47:40>(v9209)
  t864 = extract<39:32>(v9209)
  t865 = extract<31:24>(v9209)
  t866 = extract<23:16>(v9209)
  t867 = extract<15:8>(v9209)
  t868 = extract<63:56>(v9261)
  t869 = extract<55:48>(v9261)
  t870 = extract<47:40>(v9261)
  t871 = extract<39:32>(v9261)
  t872 = extract<31:24>(v9261)
  t873 = extract<23:16>(v9261)
  t874 = extract<15:8>(v9261)
  t875 = extract<63:56>(v9300)
  t876 = extract<55:48>(v9300)
  t877 = extract<47:40>(v9300)
  t878 = extract<39:32>(v9300)
  t879 = extract<31:24>(v9300)
  t880 = extract<23:16>(v9300)
  t881 = extract<15:8>(v9300)
  t882 = (extract<31:0>(v11511) * 0xd2eb1d57)
  t883 = (v11518 >> 0x11)
  t884 = extract<63:56>(v11581)
  t885 = extract<55:48>(v11581)
  t886 = extract<47:40>(v11581)
  t887 = extract<39:32>(v11581)
  t888 = extract<31:24>(v11580)
  t889 = extract<23:16>(v11580)
  t890 = extract<15:8>(v11580)
  t891 = extract<63:56>(v11544)
  t892 = extract<55:48>(v11544)
  t893 = extract<47:40>(v11544)
  t894 = extract<39:32>(v11544)
  t895 = extract<31:24>(v11518)
  t896 = extract<23:16>(v11518)
  t897 = extract<15:8>(v11518)
  t898 = (v11518 >> 0x10)
  t899 = extract<31:24>(v11632)
  t900 = extract<23:16>(v11632)
  t901 = extract<15:8>(v11632)
  t902 = (v11518 & 0x1ffff)
  t903 = (v11518 & 0x3a46)
  t904 = (v11752 + v11752)
  t905 = (v11518 + 0x13a46)
  t906 = (v11773 & 0x1ffff)
  t907 = -(v11760)
  t908 = (v11740 >> 0x10)
  t909 = (v11518 + v11790)
  t910 = (v11841 + 0x13a46)
  t911 = extract<31:0>((v11818 + (v11833 * 0x2)))
  t912 = (v11859 & 0xa79)
  t913 = (v11850 & 0x1ffff)
  t914 = (v11782 - v11870)
  t915 = (v11782 - 0x13a46)
  t916 = (extract<31:0>(v11904) - extract<31:0>(v11886))
  t917 = (v11912 << 0x11)
  t918 = (v11870 + v11921)
  t919 = (v11929 + 0x8a780000)
  t920 = extract<31:24>(v11938)
  t921 = extract<23:16>(v11938)
  t922 = extract<15:8>(v11938)
  t923 = (v11518 & 0x7fffcce6)
  t924 = (v13186 + v13186)
  t925 = (v11518 + 0x1cce6)
  t926 = (v13213 - v13194)
  t927 = extract<63:56>(v13225)
  t928 = extract<55:48>(v13225)
  t929 = extract<47:40>(v13225)
  t930 = extract<39:32>(v13225)
  t931 = extract<31:24>(v13224)
  t932 = extract<23:16>(v13224)
  t933 = extract<15:8>(v13224)
  t934 = extract<31:24>(v13452)
  t935 = extract<23:16>(v13452)
  t936 = extract<15:8>(v13452)
  t937 = extract<31:24>(v13499)
  t938 = extract<23:16>(v13499)
  t939 = extract<15:8>(v13499)
  t940 = (v13213 & 0x1ffff)
  t941 = extract<31:24>(v13514)
  t942 = extract<23:16>(v13514)
  t943 = extract<15:8>(v13514)
  t944 = extract<7:0>(v13514)
  t945 = extract<31:0>(v14543)
  t946 = (v13499 >> 0x10)
  t947 = extract<31:0>(v14728)
  t948 = (v13224 & 0x1ffff)
  t949 = extract<63:56>(v14750)
  t950 = extract<55:48>(v14750)
  t951 = extract<47:40>(v14750)
  t952 = extract<39:32>(v14750)
  t953 = extract<31:24>(v14749)
  t954 = extract<23:16>(v14749)
  t955 = extract<15:8>(v14749)
  t956 = extract<31:0>((v14713 + (v14737 * 0x2)))
  t957 = (v14768 & 0x6d2b)
  t958 = (v13514 - v14749)
  t959 = (v13514 - v13499)
  t960 = (extract<31:0>(v14805) - extract<31:0>(v14789))
  t961 = (v14813 << 0x11)
  t962 = extract<63:56>(v15241)
  t963 = extract<55:48>(v15241)
  t964 = extract<47:40>(v15241)
  t965 = extract<39:32>(v15241)
  t966 = extract<31:24>(v15240)
  t967 = extract<23:16>(v15240)
  t968 = extract<15:8>(v15240)
  t969 = extract<31:0>((0xffffffffed2a0000 + (v16148 + v16146)))
  t970 = extract<31:24>((0xffffffffed2a0000 + (v16148 + v16146)))
  t971 = extract<23:16>((0xffffffffed2a0000 + (v16148 + v16146)))
  t972 = extract<15:8>((0xffffffffed2a0000 + (v16148 + v16146)))
  t973 = (extract<31:0>(v16413) & extract<31:0>(v16404))
  t974 = (v16495 - v16488)
  t975 = ((extract<31:0>(v16511) + extract<31:0>(v16504)) + zext<?>(v16520))
  t976 = (v16495 - v16535)
  t977 = (v16526 - (v16420 + zext<?>(v16544)))
  t978 = extract<63:56>(v16651)
  t979 = extract<55:48>(v16651)
  t980 = extract<47:40>(v16651)
  t981 = extract<39:32>(v16651)
  t982 = extract<31:24>(v16651)
  t983 = extract<23:16>(v16651)
  t984 = extract<15:8>(v16651)
  t985 = extract<63:56>(v17049)
  t986 = extract<55:48>(v17049)
  t987 = extract<47:40>(v17049)
  t988 = extract<39:32>(v17049)
  t989 = extract<31:24>(v17049)
  t990 = extract<23:16>(v17049)
  t991 = extract<15:8>(v17049)
  t992 = extract<63:56>(v16756)
  t993 = extract<55:48>(v16756)
  t994 = extract<47:40>(v16756)
  t995 = extract<39:32>(v16756)
  t996 = extract<31:24>(v16756)
  t997 = extract<23:16>(v16756)
  t998 = extract<15:8>(v16756)
  t999 = extract<63:56>(v16869)
  t1000 = extract<55:48>(v16869)
  t1001 = extract<47:40>(v16869)
  t1002 = extract<39:32>(v16869)
  t1003 = extract<31:24>(v16869)
  t1004 = extract<23:16>(v16869)
  t1005 = extract<15:8>(v16869)
  t1006 = extract<63:56>(v17609)
  t1007 = extract<55:48>(v17609)
  t1008 = extract<47:40>(v17609)
  t1009 = extract<39:32>(v17609)
  t1010 = extract<31:24>(v17609)
  t1011 = extract<23:16>(v17609)
  t1012 = extract<15:8>(v17609)
  t1013 = extract<63:56>(v17937)
  t1014 = extract<55:48>(v17937)
  t1015 = extract<47:40>(v17937)
  t1016 = extract<39:32>(v17937)
  t1017 = extract<31:24>(v17937)
  t1018 = extract<23:16>(v17937)
  t1019 = extract<15:8>(v17937)
  t1020 = extract<63:56>(v18415)
  t1021 = extract<55:48>(v18415)
  t1022 = extract<47:40>(v18415)
  t1023 = extract<39:32>(v18415)
  t1024 = extract<31:24>(v18415)
  t1025 = extract<23:16>(v18415)
  t1026 = extract<15:8>(v18415)
  t1027 = extract<31:0>(v18452)
  t1028 = (v18456 & 0x1fffffff)
  t1029 = extract<31:0>((0x1c + v18452))
  t1030 = (v18467 & 0x1fffffff)
  t1031 = extract<31:0>(v18480)
  t1032 = (v18487 & 0x1fffffff)
  t1033 = (v18470 - v18459)
  t1034 = (extract<31:0>(v18480) + zext<?>(v18500))
  t1035 = (0x1fffffff & v18506)
  t1036 = (v18515 - v18490)
  t1037 = extract<63:56>(v18576)
  t1038 = extract<55:48>(v18576)
  t1039 = extract<47:40>(v18576)
  t1040 = extract<39:32>(v18576)
  t1041 = extract<31:24>(v18576)
  t1042 = extract<23:16>(v18576)
  t1043 = extract<15:8>(v18576)
  t1044 = extract<63:56>(v18602)
  t1045 = extract<55:48>(v18602)
  t1046 = extract<47:40>(v18602)
  t1047 = extract<39:32>(v18602)
  t1048 = extract<31:24>(v18602)
  t1049 = extract<23:16>(v18602)
  t1050 = extract<15:8>(v18602)
  t1051 = extract<63:56>(v18615)
  t1052 = extract<55:48>(v18615)
  t1053 = extract<47:40>(v18615)
  t1054 = extract<39:32>(v18615)
  t1055 = extract<31:24>(v18615)
  t1056 = extract<23:16>(v18615)
  t1057 = extract<15:8>(v18615)
  t1058 = extract<63:56>(v18641)
  t1059 = extract<55:48>(v18641)
  t1060 = extract<47:40>(v18641)
  t1061 = extract<39:32>(v18641)
  t1062 = extract<31:24>(v18641)
  t1063 = extract<23:16>(v18641)
  t1064 = extract<15:8>(v18641)
  t1065 = extract<63:56>(v18667)
  t1066 = extract<55:48>(v18667)
  t1067 = extract<47:40>(v18667)
  t1068 = extract<39:32>(v18667)
  t1069 = extract<31:24>(v18667)
  t1070 = extract<23:16>(v18667)
  t1071 = extract<15:8>(v18667)
  t1072 = extract<63:56>(v18680)
  t1073 = extract<55:48>(v18680)
  t1074 = extract<47:40>(v18680)
  t1075 = extract<39:32>(v18680)
  t1076 = extract<31:24>(v18680)
  t1077 = extract<23:16>(v18680)
  t1078 = extract<15:8>(v18680)
  t1079 = extract<63:56>(v18706)
  t1080 = extract<55:48>(v18706)
  t1081 = extract<47:40>(v18706)
  t1082 = extract<39:32>(v18706)
  t1083 = extract<31:24>(v18706)
  t1084 = extract<23:16>(v18706)
  t1085 = extract<15:8>(v18706)
  t1086 = extract<63:56>(v18719)
  t1087 = extract<55:48>(v18719)
  t1088 = extract<47:40>(v18719)
  t1089 = extract<39:32>(v18719)
  t1090 = extract<31:24>(v18719)
  t1091 = extract<23:16>(v18719)
  t1092 = extract<15:8>(v18719)
  t1093 = (extract<7:0>(v18537) + zext<?>(v18546))
  t1094 = zext<?>(v18800)
  t1095 = extract<63:56>(v18831)
  t1096 = extract<55:48>(v18831)
  t1097 = extract<47:40>(v18831)
  t1098 = extract<39:32>(v18831)
  t1099 = extract<31:24>(v18831)
  t1100 = extract<23:16>(v18831)
  t1101 = extract<15:8>(v18831)
  t1102 = extract<63:56>(v21632)
  t1103 = extract<55:48>(v21632)
  t1104 = extract<47:40>(v21632)
  t1105 = extract<39:32>(v21632)
  t1106 = extract<31:24>(v21632)
  t1107 = extract<23:16>(v21632)
  t1108 = extract<15:8>(v21632)
  t1109 = (v21848 - v21855)
  t1110 = (extract<31:0>(v21951) & extract<31:0>(v21797))
  t1111 = extract<63:56>(v21954)
  t1112 = extract<55:48>(v21954)
  t1113 = extract<47:40>(v21954)
  t1114 = extract<39:32>(v21954)
  t1115 = extract<31:24>(v21953)
  t1116 = extract<23:16>(v21953)
  t1117 = extract<15:8>(v21953)
  t1118 = extract<63:56>(v23418)
  t1119 = extract<55:48>(v23418)
  t1120 = extract<47:40>(v23418)
  t1121 = extract<39:32>(v23418)
  t1122 = extract<31:24>(v23418)
  t1123 = extract<23:16>(v23418)
  t1124 = extract<15:8>(v23418)
  t1125 = extract<63:56>(v23458)
  t1126 = extract<55:48>(v23458)
  t1127 = extract<47:40>(v23458)
  t1128 = extract<39:32>(v23458)
  t1129 = extract<31:24>(v23458)
  t1130 = extract<23:16>(v23458)
  t1131 = extract<15:8>(v23458)
  t1132 = extract<63:56>(v23746)
  t1133 = extract<55:48>(v23746)
  t1134 = extract<47:40>(v23746)
  t1135 = extract<39:32>(v23746)
  t1136 = extract<31:24>(v23746)
  t1137 = extract<23:16>(v23746)
  t1138 = extract<15:8>(v23746)
  t1139 = extract<63:56>(v23777)
  t1140 = extract<55:48>(v23777)
  t1141 = extract<47:40>(v23777)
  t1142 = extract<39:32>(v23777)
  t1143 = extract<31:24>(v23777)
  t1144 = extract<23:16>(v23777)
  t1145 = extract<15:8>(v23777)
  t1146 = extract<63:56>(v23807)
  t1147 = extract<55:48>(v23807)
  t1148 = extract<47:40>(v23807)
  t1149 = extract<39:32>(v23807)
  t1150 = extract<31:24>(v23807)
  t1151 = extract<23:16>(v23807)
  t1152 = extract<15:8>(v23807)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14127e72f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1423cd040: mov rbp, rsp
    rbp = v2770;

    // 0x1423cd04a: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1423cd052: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1423cd079: mov rax, rcx
    rax = v2822;

    // 0x1423cd080: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1423cd099: mov rcx, r14
    rcx = v2852;

    // 0x1423cd0b3: add rdx, rsi
    rdx = v2884;

    // 0x1423cd108: imul rcx, r8
    rcx = t1;

    // 0x1423cd116: mov r10, rcx
    r10 = v2976;

    // 0x1423cd119: mov r11, rcx
    r11 = v2976;

    // 0x1423cd11c: xor r10, rdi
    r10 = t2;

    // 0x1423cd11f: imul r10, rdi
    r10 = t3;

    // 0x1423cd123: mov rcx, r10
    rcx = v2993;

    // 0x1423cd126: shr rcx, 0x3c
    rcx = t4;

    // 0x1423cd12a: mov rsi, r10
    rsi = v2993;

    // 0x1423cd12d: shr rsi, 0x20
    rsi = t5;

    // 0x1423cd131: shr rsi, cl
    rsi = t6;

    // 0x1423cd13e: mov r15, r11
    r15 = v2984;

    // 0x1423cd141: xor r15, rbx
    r15 = t7;

    // 0x1423cd144: imul r15, rbx
    r15 = t8;

    // 0x1423cd148: mov rcx, r15
    rcx = v3033;

    // 0x1423cd14b: shr rcx, 0x3c
    rcx = t9;

    // 0x1423cd14f: mov r8, r15
    r8 = v3033;

    // 0x1423cd152: shr r8, 0x20
    r8 = t10;

    // 0x1423cd156: shr r8, cl
    r8 = t11;

    // 0x1423cd159: xor rsi, r10
    rsi = t12;

    // 0x1423cd15c: imul rsi, rdi
    rsi = t13;

    // 0x1423cd160: xor r8, r15
    r8 = t14;

    // 0x1423cd163: imul r8, rbx
    r8 = t15;

    // 0x1423cd167: xor rsi, r8
    rsi = t16;

    // 0x1423cd174: xor r10, rsi
    r10 = t17;

    // 0x1423cd181: mov rdi, r11
    rdi = v2984;

    // 0x1423cd184: xor rdi, rsi
    rdi = t18;

    // 0x1423cd187: imul rdi, rsi
    rdi = t19;

    // 0x1423cd18b: mov rcx, rdi
    rcx = v3111;

    // 0x1423cd18e: shr rcx, 0x3c
    rcx = t20;

    // 0x1423cd192: mov rbx, rdi
    rbx = v3111;

    // 0x1423cd195: shr rbx, 0x20
    rbx = t21;

    // 0x1423cd199: shr rbx, cl
    rbx = t22;

    // 0x1423cd19c: xor rbx, rdi
    rbx = t23;

    // 0x1423cd19f: imul rbx, rsi
    rbx = t24;

    // 0x1423cd1a3: xor rbx, r8
    rbx = t25;

    // 0x1423cd1b4: xor rcx, rbx
    rcx = t26;

    // 0x1423cd1b9: or rcx, r10
    rcx = t27;

    // 0x1423cd1bc: sete dil
    rdi = t28;

    // 0x1423cd1ca: mov r10, r11
    r10 = v2984;

    // 0x1423cd1cd: xor r10, rsi
    r10 = t29;

    // 0x1423cd1d0: imul r10, rsi
    r10 = t30;

    // 0x1423cd1d4: mov rcx, r10
    rcx = v3205;

    // 0x1423cd1d7: shr rcx, 0x3c
    rcx = t31;

    // 0x1423cd1db: mov rbx, r10
    rbx = v3205;

    // 0x1423cd1de: shr rbx, 0x20
    rbx = t32;

    // 0x1423cd1e2: shr rbx, cl
    rbx = t33;

    // 0x1423cd1e5: xor rbx, r10
    rbx = t34;

    // 0x1423cd1e8: imul rbx, rsi
    rbx = t35;

    // 0x1423cd1ec: xor rbx, r8
    rbx = t36;

    // 0x1423cd201: sete al
    rax = t37;

    // 0x1423cd204: and eax, edi
    rax = t38;

    // 0x1423cd206: mov r8, rax
    r8 = v3267;

    // 0x1423cd217: mov rdi, r11
    rdi = v2984;

    // 0x1423cd21a: xor rdi, rbx
    rdi = t39;

    // 0x1423cd21d: imul rdi, rbx
    rdi = t40;

    // 0x1423cd221: mov rcx, rdi
    rcx = v3298;

    // 0x1423cd224: shr rcx, 0x3c
    rcx = t41;

    // 0x1423cd228: mov r10, rdi
    r10 = v3298;

    // 0x1423cd22b: shr r10, 0x20
    r10 = t42;

    // 0x1423cd22f: shr r10, cl
    r10 = t43;

    // 0x1423cd232: xor r10, rdi
    r10 = t44;

    // 0x1423cd23f: mov rdi, r12
    rdi = v2673;

    // 0x1423cd242: mov rsi, r11
    rsi = v2984;

    // 0x1423cd245: mov r12, r11
    r12 = v2984;

    // 0x1423cd248: xor r12, r15
    r12 = t45;

    // 0x1423cd24b: imul r12, r15
    r12 = t46;

    // 0x1423cd24f: mov rcx, r12
    rcx = v3349;

    // 0x1423cd252: shr rcx, 0x3c
    rcx = t47;

    // 0x1423cd256: mov r11, r12
    r11 = v3349;

    // 0x1423cd259: shr r11, 0x20
    r11 = t48;

    // 0x1423cd25d: shr r11, cl
    r11 = t49;

    // 0x1423cd260: imul r10, rbx
    r10 = t50;

    // 0x1423cd264: xor r11, r12
    r11 = t51;

    // 0x1423cd267: imul r11, r15
    r11 = t52;

    // 0x1423cd26b: xor r10, r11
    r10 = t53;

    // 0x1423cd278: mov r15, rsi
    r15 = v3338;

    // 0x1423cd282: xor r15, rbx
    r15 = t54;

    // 0x1423cd285: imul r15, rbx
    r15 = t55;

    // 0x1423cd289: mov rcx, r15
    rcx = v3422;

    // 0x1423cd28c: shr rcx, 0x3c
    rcx = t56;

    // 0x1423cd290: mov r12, r15
    r12 = v3422;

    // 0x1423cd293: shr r12, 0x20
    r12 = t57;

    // 0x1423cd297: shr r12, cl
    r12 = t58;

    // 0x1423cd2a4: xor rax, r10
    rax = t59;

    // 0x1423cd2ab: xor r12, r15
    r12 = t60;

    // 0x1423cd2ae: imul r12, rbx
    r12 = t61;

    // 0x1423cd2b6: xor r12, r11
    r12 = t62;

    // 0x1423cd2c3: xor rcx, r12
    rcx = t63;

    // 0x1423cd2c6: mov r12, rcx
    r12 = v3502;

    // 0x1423cd2d7: mov rbx, rsi
    rbx = v3338;

    // 0x1423cd2da: xor rbx, r10
    rbx = t64;

    // 0x1423cd2dd: imul rbx, r10
    rbx = t65;

    // 0x1423cd2e1: mov rcx, rbx
    rcx = v3533;

    // 0x1423cd2e4: shr rcx, 0x3c
    rcx = t66;

    // 0x1423cd2e8: mov r15, rbx
    r15 = v3533;

    // 0x1423cd2eb: shr r15, 0x20
    r15 = t67;

    // 0x1423cd2ef: shr r15, cl
    r15 = t68;

    // 0x1423cd2f2: xor r15, rbx
    r15 = t69;

    // 0x1423cd2f5: imul r15, r10
    r15 = t70;

    // 0x1423cd2f9: xor r15, r11
    r15 = t71;

    // 0x1423cd308: xor rcx, r15
    rcx = t72;

    // 0x1423cd30b: sete sil
    rsi = t73;

    // 0x1423cd316: mov r10, qword ptr [rdi + 0x88]
    r10 = v2058;

    // 0x1423cd32e: imul rsi, r10
    rsi = t74;

    // 0x1423cd332: add rsi, qword ptr [rdi + 0xf8]
    rsi = t75;

    // 0x1423cd340: mov esi, r8d
    rsi = t38;

    // 0x1423cd34d: or rcx, r12
    rcx = t76;

    // 0x1423cd350: or rcx, rax
    rcx = t77;

    // 0x1423cd353: setne cl
    rcx = t78;

    // 0x1423cd356: or cl, byte ptr [rbp - 1]
    rcx = t79;

    // 0x1423cd359: movzx ecx, cl
    rcx = t80;

    // 0x1423cd363: or rcx, rsi
    rcx = v3692;

    // 0x1423cd370: imul r10, rcx
    r10 = t81;

    // 0x1423cd37e: add rcx, r10
    rcx = t82;

    // 0x1423cd397: mov rcx, qword ptr [rdi]
    rcx = v2710;

    // 0x1423cd3a1: mov rcx, qword ptr [rdi + 8]
    rcx = v2048;

    // 0x1423cd3a9: mov rcx, qword ptr [rdi + 0x30]
    rcx = v2050;

    // 0x1423cd3bc: mov rcx, qword ptr [rdi + 0x50]
    rcx = v2054;

    // 0x1423cd3c7: mov rax, qword ptr [rdi + 0xc0]
    rax = v2390;

    // 0x1423cd3d5: mov rcx, qword ptr [rdi + 0xe8]
    rcx = v2051;

    // 0x1423cd3e3: mov r11, qword ptr [rdi + 0xf0]
    r11 = v2406;

    // 0x1423cd3ea: mov rcx, qword ptr [rdi + 0x100]
    rcx = v2055;

    // 0x1423cd3f8: mov rcx, qword ptr [rdi + 0x120]
    rcx = v2057;

    // 0x1423cd406: mov rax, qword ptr [rdi + 0x158]
    rax = v2059;

    // 0x1423cd411: mov rcx, qword ptr [rdi + 0x170]
    rcx = v2049;

    // 0x1423cd434: mov r8, qword ptr [rbp - 0x88]
    r8 = v2794;

    // 0x1423cd43e: mov rdx, r14
    rdx = v2852;

    // 0x1423cd451: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2822;

    // 0x1423cd45c: add rcx, r9
    rcx = v3949;

    // 0x1423cd49d: mov r14, rsi
    r14 = v3943;

    // 0x1423cd4a7: add rbx, rcx
    rbx = v4035;

    // 0x1423cd4c1: mov r15, r9
    r15 = v4062;

    // 0x1423cd4d1: mov r13, r11
    r13 = v3845;

    // 0x1423cd4d4: xor r13, r12
    r13 = v4080;

    // 0x1423cd4db: mov rcx, r13
    rcx = v4091;

    // 0x1423cd4e2: mov rsi, r13
    rsi = v4091;

    // 0x1423cd50a: mov r12, r11
    r12 = v3845;

    // 0x1423cd50d: xor r12, r15
    r12 = v4141;

    // 0x1423cd514: mov rcx, r12
    rcx = v4152;

    // 0x1423cd51b: mov r13, r12
    r13 = v4152;

    // 0x1423cd539: mov rax, r11
    rax = v3845;

    // 0x1423cd53c: xor rax, r15
    rax = v4199;

    // 0x1423cd543: mov rcx, rax
    rcx = v4210;

    // 0x1423cd54a: mov r12, rax
    r12 = v4210;

    // 0x1423cd586: or rax, rcx
    rax = v4241;

    // 0x1423cd597: mov rax, r11
    rax = v3845;

    // 0x1423cd59a: xor rax, rdx
    rax = v4308;

    // 0x1423cd5a1: mov rcx, rax
    rcx = v4319;

    // 0x1423cd5a8: mov r13, rax
    r13 = v4319;

    // 0x1423cd5e2: imul rdi, rax
    rdi = v4122;

    // 0x1423cd5e6: mov r12, rax
    r12 = v4386;

    // 0x1423cd616: mov r10, r8
    r10 = v3914;

    // 0x1423cd629: imul rdx, qword ptr [rbp - 0x30]
    rdx = t83;

    // 0x1423cd638: add r8, rdx
    r8 = t84;

    // 0x1423cd63b: mov r9, r14
    r9 = v4022;

    // 0x1423cd645: sub rax, rcx
    rax = v4483;

    // 0x1423cd648: add r8, rax
    r8 = t85;

    // 0x1423cd64f: add rdi, rcx
    rdi = v4507;

    // 0x1423cd652: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2961;

    // 0x1423cd65a: add rdi, r8
    rdi = v4515;

    // 0x1423cd667: mov r14, r10
    r14 = v4443;

    // 0x1423cd69b: imul rax, qword ptr [rbp - 0xd0]
    rax = t86;

    // 0x1423cd6a3: sub rax, rcx
    rax = t87;

    // 0x1423cd6a6: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3819;

    // 0x1423cd6ad: sub rax, rdx
    rax = v4592;

    // 0x1423cd6b0: sub rax, r10
    rax = t88;

    // 0x1423cd6bd: add r9, rax
    r9 = t89;

    // 0x1423cd6c3: add rcx, rdx
    rcx = v4628;

    // 0x1423cd6d7: add r8, r9
    r8 = v4646;

    // 0x1423cd6e4: mov rax, r11
    rax = v3845;

    // 0x1423cd6e7: xor rax, r10
    rax = v4666;

    // 0x1423cd6ee: mov rcx, rax
    rcx = v4677;

    // 0x1423cd6f5: mov r9, rax
    r9 = v4677;

    // 0x1423cd70c: mov rdx, r11
    rdx = v3845;

    // 0x1423cd70f: xor rdx, rax
    rdx = v4713;

    // 0x1423cd716: mov rcx, rdx
    rcx = v4724;

    // 0x1423cd71d: mov rbx, rdx
    rbx = v4724;

    // 0x1423cd73c: mov rdx, r11
    rdx = v3845;

    // 0x1423cd73f: xor rdx, rax
    rdx = v4768;

    // 0x1423cd746: mov rcx, rdx
    rcx = v4779;

    // 0x1423cd74d: mov r10, rdx
    r10 = v4779;

    // 0x1423cd778: mov rdx, r11
    rdx = v3845;

    // 0x1423cd77b: xor rdx, rax
    rdx = v4835;

    // 0x1423cd782: mov rcx, rdx
    rcx = v4846;

    // 0x1423cd789: mov r10, rdx
    r10 = v4846;

    // 0x1423cd7d0: mov rdx, r11
    rdx = v3845;

    // 0x1423cd7da: xor rdx, rax
    rdx = v4946;

    // 0x1423cd7e1: mov rcx, rdx
    rcx = v4968;

    // 0x1423cd7e8: mov r15, rdx
    r15 = v4968;

    // 0x1423cd813: mov r9, rax
    r9 = v5029;

    // 0x1423cd824: mov rdx, r11
    rdx = v3845;

    // 0x1423cd827: xor rdx, rax
    rdx = v5049;

    // 0x1423cd82e: mov rcx, rdx
    rcx = v5060;

    // 0x1423cd835: mov r11, rdx
    r11 = v5060;

    // 0x1423cd851: mov rax, r11
    rax = v5100;

    // 0x1423cd854: sub rax, r10
    rax = v5122;

    // 0x1423cd864: mov r13, r12
    r13 = v4397;

    // 0x1423cd86e: imul r11, r12
    r11 = v5134;

    // 0x1423cd87c: mov r9, qword ptr [rbp - 0x38]
    r9 = v3873;

    // 0x1423cd880: mov rsi, r9
    rsi = v5161;

    // 0x1423cd883: xor rsi, rdx
    rsi = t90;

    // 0x1423cd886: imul rsi, rdx
    rsi = t91;

    // 0x1423cd88a: mov rcx, rsi
    rcx = v5172;

    // 0x1423cd88d: shr rcx, 0x3c
    rcx = t92;

    // 0x1423cd891: mov rax, rsi
    rax = v5172;

    // 0x1423cd894: shr rax, 0x20
    rax = t93;

    // 0x1423cd898: shr rax, cl
    rax = t94;

    // 0x1423cd89b: add r11, r10
    r11 = v5155;

    // 0x1423cd89e: xor rax, rsi
    rax = t95;

    // 0x1423cd8a1: imul rax, rdx
    rax = t96;

    // 0x1423cd8af: mov rsi, r9
    rsi = v5161;

    // 0x1423cd8b2: mov rbx, r9
    rbx = v5161;

    // 0x1423cd8b5: xor rsi, rdx
    rsi = t97;

    // 0x1423cd8b8: imul rsi, rdx
    rsi = t98;

    // 0x1423cd8bc: mov rcx, rsi
    rcx = v5233;

    // 0x1423cd8bf: shr rcx, 0x3c
    rcx = t99;

    // 0x1423cd8c3: mov r9, rsi
    r9 = v5233;

    // 0x1423cd8c6: shr r9, 0x20
    r9 = t100;

    // 0x1423cd8ca: shr r9, cl
    r9 = t101;

    // 0x1423cd8cd: xor r9, rsi
    r9 = t102;

    // 0x1423cd8d0: imul r9, rdx
    r9 = t103;

    // 0x1423cd8d4: xor rax, r9
    rax = t104;

    // 0x1423cd8e1: xor r10, rax
    r10 = t105;

    // 0x1423cd8ee: mov rdx, rbx
    rdx = v5224;

    // 0x1423cd8f1: xor rdx, rax
    rdx = t106;

    // 0x1423cd8f4: imul rdx, rax
    rdx = t107;

    // 0x1423cd8f8: mov rcx, rdx
    rcx = v5300;

    // 0x1423cd8fb: shr rcx, 0x3c
    rcx = t108;

    // 0x1423cd8ff: mov rsi, rdx
    rsi = v5300;

    // 0x1423cd902: shr rsi, 0x20
    rsi = t109;

    // 0x1423cd906: shr rsi, cl
    rsi = t110;

    // 0x1423cd909: xor rsi, rdx
    rsi = t111;

    // 0x1423cd90c: imul rsi, rax
    rsi = t112;

    // 0x1423cd910: xor rsi, r9
    rsi = t113;

    // 0x1423cd91d: xor rcx, rsi
    rcx = t114;

    // 0x1423cd923: mov r12, qword ptr [rbp - 0x18]
    r12 = v2822;

    // 0x1423cd942: or rcx, r10
    rcx = t115;

    // 0x1423cd945: sete dl
    rdx = t116;

    // 0x1423cd952: mov r10, rbx
    r10 = v5224;

    // 0x1423cd955: mov r15, rbx
    r15 = v5224;

    // 0x1423cd958: xor r10, rsi
    r10 = t117;

    // 0x1423cd95b: imul r10, rsi
    r10 = t118;

    // 0x1423cd95f: mov rcx, r10
    rcx = v5414;

    // 0x1423cd962: shr rcx, 0x3c
    rcx = t119;

    // 0x1423cd966: mov rbx, r10
    rbx = v5414;

    // 0x1423cd969: shr rbx, 0x20
    rbx = t120;

    // 0x1423cd96d: shr rbx, cl
    rbx = t121;

    // 0x1423cd97e: xor rbx, r10
    rbx = t122;

    // 0x1423cd981: imul rbx, rsi
    rbx = t123;

    // 0x1423cd985: mov rsi, r12
    rsi = v5358;

    // 0x1423cd98b: xor rbx, r9
    rbx = t124;

    // 0x1423cd9a0: sete dl
    rdx = t125;

    // 0x1423cd9a9: mov rdi, rdx
    rdi = v5499;

    // 0x1423cd9ba: mov rsi, r15
    rsi = v5405;

    // 0x1423cd9bd: xor rsi, rdx
    rsi = t126;

    // 0x1423cd9c0: imul rsi, rdx
    rsi = t127;

    // 0x1423cd9c4: mov rcx, rsi
    rcx = v5530;

    // 0x1423cd9c7: shr rcx, 0x3c
    rcx = t128;

    // 0x1423cd9cb: mov r8, rsi
    r8 = v5530;

    // 0x1423cd9ce: shr r8, 0x20
    r8 = t129;

    // 0x1423cd9d2: shr r8, cl
    r8 = t130;

    // 0x1423cd9d5: xor r8, rsi
    r8 = t131;

    // 0x1423cd9d8: imul r8, rdx
    r8 = t132;

    // 0x1423cd9dc: xor r8, r9
    r8 = t133;

    // 0x1423cd9e6: mov rcx, r8
    rcx = v5570;

    // 0x1423cd9e9: sub rcx, r11
    rcx = t134;

    // 0x1423cd9ec: sub rcx, rax
    rcx = v5590;

    // 0x1423cd9f9: add r9, rcx
    r9 = t135;

    // 0x1423cda0e: sub rsi, rdx
    rsi = v5622;

    // 0x1423cda17: mov r12, r14
    r12 = v4539;

    // 0x1423cda1a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2961;

    // 0x1423cda2c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3453;

    // 0x1423cda34: sete bl
    rbx = t136;

    // 0x1423cda37: and bl, dil
    rbx = t137;

    // 0x1423cda44: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3338;

    // 0x1423cda4b: mov r8, r14
    r8 = v5699;

    // 0x1423cda4e: xor r8, rdi
    r8 = t138;

    // 0x1423cda51: imul r8, rdi
    r8 = t139;

    // 0x1423cda55: mov rcx, r8
    rcx = v5710;

    // 0x1423cda58: shr rcx, 0x3c
    rcx = t140;

    // 0x1423cda5c: mov r10, r8
    r10 = v5710;

    // 0x1423cda5f: shr r10, 0x20
    r10 = t141;

    // 0x1423cda63: shr r10, cl
    r10 = t142;

    // 0x1423cda69: mov r15, qword ptr [rbp - 0x90]
    r15 = v3596;

    // 0x1423cda7a: xor r10, r8
    r10 = t143;

    // 0x1423cda7d: imul r10, rdi
    r10 = t144;

    // 0x1423cda81: xor r10, qword ptr [rbp - 0x60]
    r10 = t145;

    // 0x1423cda89: mov rcx, r10
    rcx = v5772;

    // 0x1423cda8c: sub rcx, r11
    rcx = t146;

    // 0x1423cda8f: sub rcx, rax
    rcx = v5792;

    // 0x1423cda92: sub rcx, r9
    rcx = v5800;

    // 0x1423cda95: sub rcx, rsi
    rcx = v5808;

    // 0x1423cdaa2: add rdi, rcx
    rdi = t147;

    // 0x1423cdaaf: mov r10, r14
    r10 = v5699;

    // 0x1423cdab2: xor r10, r8
    r10 = t148;

    // 0x1423cdab5: imul r10, r8
    r10 = t149;

    // 0x1423cdab9: mov rcx, r10
    rcx = v5845;

    // 0x1423cdabc: shr rcx, 0x3c
    rcx = t150;

    // 0x1423cdac0: mov rbx, r10
    rbx = v5845;

    // 0x1423cdac3: shr rbx, 0x20
    rbx = t151;

    // 0x1423cdac7: shr rbx, cl
    rbx = t152;

    // 0x1423cdaca: xor rbx, r10
    rbx = t153;

    // 0x1423cdacd: imul rbx, r8
    rbx = t154;

    // 0x1423cdad1: xor rbx, qword ptr [rbp - 0x70]
    rbx = t155;

    // 0x1423cdad9: mov rcx, rbx
    rcx = v5885;

    // 0x1423cdadc: sub rcx, r11
    rcx = t156;

    // 0x1423cdadf: sub rcx, rax
    rcx = v5905;

    // 0x1423cdae2: sub rcx, r9
    rcx = v5913;

    // 0x1423cdae9: sub rcx, rsi
    rcx = v5921;

    // 0x1423cdaec: sub rcx, rdi
    rcx = v5933;

    // 0x1423cdaf9: add rax, rcx
    rax = t157;

    // 0x1423cdb03: add r11, rdx
    r11 = v5959;

    // 0x1423cdb06: add r11, rsi
    r11 = v5967;

    // 0x1423cdb09: add r11, rdi
    r11 = v5975;

    // 0x1423cdb21: add r11, rax
    r11 = v5997;

    // 0x1423cdb42: mov r15, qword ptr [rbp - 0x98]
    r15 = v3860;

    // 0x1423cdb49: mov eax, r15d
    rax = t158;

    // 0x1423cdb4c: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3609;

    // 0x1423cdb53: and eax, edx
    rax = t159;

    // 0x1423cdb55: add eax, eax
    rax = t160;

    // 0x1423cdb57: lea ecx, [r15 + rdx]
    rcx = t161;

    // 0x1423cdb5b: mov rdi, rdx
    rdi = v6048;

    // 0x1423cdb5e: mov r11d, ecx
    r11 = t161;

    // 0x1423cdb61: sub ecx, eax
    rcx = t162;

    // 0x1423cdb63: mov rsi, r15
    rsi = v6043;

    // 0x1423cdb66: shr rsi, 0x1d
    rsi = t163;

    // 0x1423cdb6a: mov rax, rdx
    rax = v6048;

    // 0x1423cdb6d: shr rax, 0x1d
    rax = t164;

    // 0x1423cdb71: and esi, eax
    rsi = t165;

    // 0x1423cdb73: xor r8, r15
    r8 = t166;

    // 0x1423cdb76: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3767;

    // 0x1423cdb7a: sub rdx, r8
    rdx = t167;

    // 0x1423cdb81: imul rdx, r13
    rdx = v6118;

    // 0x1423cdb85: add r8, rdx
    r8 = t168;

    // 0x1423cdb95: mov eax, edi
    rax = t169;

    // 0x1423cdb97: and eax, r9d
    rax = t170;

    // 0x1423cdb9a: and r11d, r9d
    r11 = t171;

    // 0x1423cdb9d: and ecx, r9d
    rcx = t172;

    // 0x1423cdba0: mov r10, r15
    r10 = v6043;

    // 0x1423cdba3: shr r10, 0x1e
    r10 = t173;

    // 0x1423cdba7: mov r8, rdi
    r8 = v6070;

    // 0x1423cdbaa: mov r13, rdi
    r13 = v6070;

    // 0x1423cdbad: shr r8, 0x1e
    r8 = t174;

    // 0x1423cdbb1: lea r14d, [r10 + r8]
    r14 = t175;

    // 0x1423cdbb5: and r8d, r9d
    r8 = t176;

    // 0x1423cdbbd: seta dil
    rdi = t177;

    // 0x1423cdbc6: seta bl
    rbx = t178;

    // 0x1423cdbc9: add r14d, edi
    r14 = t179;

    // 0x1423cdbcc: mov r11d, r14d
    r11 = t179;

    // 0x1423cdbcf: and r11d, r9d
    r11 = t180;

    // 0x1423cdbd2: sub r14d, esi
    r14 = t181;

    // 0x1423cdbd5: sub r14d, ebx
    r14 = t182;

    // 0x1423cdbd8: and r9d, r14d
    r9 = t183;

    // 0x1423cdbdb: shl r14, 0x1e
    r14 = t184;

    // 0x1423cdbdf: or rcx, r14
    rcx = t185;

    // 0x1423cdbe2: mov r12, r15
    r12 = v6043;

    // 0x1423cdbe5: shr r12, 0x3b
    r12 = t186;

    // 0x1423cdbe9: mov rax, r13
    rax = v6200;

    // 0x1423cdbec: shr rax, 0x3b
    rax = t187;

    // 0x1423cdbf0: and r12d, eax
    r12 = t188;

    // 0x1423cdbf3: shr r15, 0x3c
    r15 = t189;

    // 0x1423cdbf7: shr r13, 0x3c
    r13 = t190;

    // 0x1423cdbfe: seta r8b
    r8 = t191;

    // 0x1423cdc02: add r10d, edi
    r10 = t192;

    // 0x1423cdc0c: sete r10b
    r10 = t193;

    // 0x1423cdc10: and dil, r10b
    rdi = t194;

    // 0x1423cdc13: or dil, r8b
    rdi = t195;

    // 0x1423cdc19: seta r8b
    r8 = t196;

    // 0x1423cdc1d: add esi, ebx
    rsi = t197;

    // 0x1423cdc1f: neg esi
    rsi = t198;

    // 0x1423cdc27: sete sil
    rsi = t199;

    // 0x1423cdc2b: and bl, sil
    rbx = t200;

    // 0x1423cdc2e: or bl, r8b
    rbx = t201;

    // 0x1423cdc31: add bl, r12b
    rbx = t202;

    // 0x1423cdc34: add r13b, r15b
    r13 = t203;

    // 0x1423cdc37: add r13b, dil
    r13 = t204;

    // 0x1423cdc3a: sub r13b, bl
    r13 = t205;

    // 0x1423cdc47: and r11, rcx
    r11 = t206;

    // 0x1423cdc4a: movzx eax, r13b
    rax = t207;

    // 0x1423cdc4e: shl rax, 0x3c
    rax = t208;

    // 0x1423cdc52: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v6141;

    // 0x1423cdc59: sub r11, rdi
    r11 = t209;

    // 0x1423cdc5c: add r11, rax
    r11 = t210;

    // 0x1423cdc5f: mov r12, qword ptr [rbp - 0xf8]
    r12 = v5360;

    // 0x1423cdc6a: add rdx, r11
    rdx = v6137;

    // 0x1423cdc6d: mov r8, qword ptr [rbp - 0x20]
    r8 = v6118;

    // 0x1423cdc71: sub r8, rdx
    r8 = t211;

    // 0x1423cdc8c: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2794;

    // 0x1423cdc99: mov rdx, rcx
    rdx = v6561;

    // 0x1423cdcc7: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3886;

    // 0x1423cdccb: imul rdx, rcx
    rdx = t212;

    // 0x1423cdcd9: imul rsi, rcx
    rsi = t213;

    // 0x1423cdce4: sub rcx, rax
    rcx = t214;

    // 0x1423cdce7: mov r9, qword ptr [rbp - 0x100]
    r9 = v4397;

    // 0x1423cdcee: imul rcx, r9
    rcx = v6633;

    // 0x1423cdcf2: add rcx, rax
    rcx = t215;

    // 0x1423cdcf5: mov r10, rcx
    r10 = v6647;

    // 0x1423cdcf8: mov rax, qword ptr [rbp - 0x68]
    rax = v4902;

    // 0x1423cdcfc: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5100;

    // 0x1423cdd10: imul r13, r9
    r13 = v6671;

    // 0x1423cdd17: mov rax, qword ptr [rbp - 0x108]
    rax = v5570;

    // 0x1423cdd1e: sub rax, r13
    rax = t216;

    // 0x1423cdd2b: add rcx, rax
    rcx = t217;

    // 0x1423cdd2e: mov rbx, rcx
    rbx = v6703;

    // 0x1423cdd4a: add rsi, r14
    rsi = v6719;

    // 0x1423cdd4d: imul rsi, r9
    rsi = v6721;

    // 0x1423cdd55: mov rcx, r12
    rcx = v6516;

    // 0x1423cdd58: or r9, r12
    r9 = v6641;

    // 0x1423cdd5b: mov rax, qword ptr [rbp - 0x38]
    rax = v3873;

    // 0x1423cdd6a: sub rax, r10
    rax = t218;

    // 0x1423cdd71: mov r12, rax
    r12 = v6785;

    // 0x1423cdd90: mov rax, qword ptr [rbp - 0x50]
    rax = v5499;

    // 0x1423cdd94: or r9, rax
    r9 = v6746;

    // 0x1423cdd97: sub rdx, r10
    rdx = t219;

    // 0x1423cdd9a: sub rdx, r12
    rdx = v6844;

    // 0x1423cddad: sub r14, rsi
    r14 = v6802;

    // 0x1423cddc5: mov rsi, r8
    rsi = v6532;

    // 0x1423cddcc: imul ecx, dword ptr [rbp - 0x98], 0x382674f5
    rcx = t220;

    // 0x1423cdde0: imul rdx, rcx
    rdx = t221;

    // 0x1423cdde4: sub rcx, rdi
    rcx = t222;

    // 0x1423cdde7: sub rcx, rax
    rcx = v6940;

    // 0x1423cddea: sub rcx, r11
    rcx = v6948;

    // 0x1423cdded: mov r8, qword ptr [rbp - 0x18]
    r8 = v5653;

    // 0x1423cddf5: sub rsi, rax
    rsi = v6923;

    // 0x1423cddf8: sub rsi, rcx
    rsi = v6970;

    // 0x1423cddfb: sub rdx, rdi
    rdx = t223;

    // 0x1423cddfe: sub rdx, rax
    rdx = v6986;

    // 0x1423cde01: sub rdx, r11
    rdx = v6994;

    // 0x1423cde04: add r11, rdi
    r11 = v6498;

    // 0x1423cde07: add r11, rax
    r11 = v7010;

    // 0x1423cde0a: sub rdx, rcx
    rdx = v7002;

    // 0x1423cde0d: add r11, rcx
    r11 = v7018;

    // 0x1423cde10: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5743;

    // 0x1423cde1b: sub rsi, rdx
    rsi = v6978;

    // 0x1423cde1e: add r11, rdx
    r11 = v7034;

    // 0x1423cde21: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3649;

    // 0x1423cde2c: add r11, rsi
    r11 = v7056;

    // 0x1423cde2f: mov r10, qword ptr [rbp - 0x110]
    r10 = v3336;

    // 0x1423cde36: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6005;

    // 0x1423cde41: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3845;

    // 0x1423cde48: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3780;

    // 0x1423cde4c: sub rdi, rdx
    rdi = v7106;

    // 0x1423cde59: mov r12, qword ptr [rbp - 0x88]
    r12 = v2794;

    // 0x1423cde74: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2837;

    // 0x1423cde7b: add r11, rsi
    r11 = t224;

    // 0x1423cde7e: imul r11, r9
    r11 = v7150;

    // 0x1423cde89: or r9, r8
    r9 = v6837;

    // 0x1423cde8c: mov r11, rcx
    r11 = v7042;

    // 0x1423cde8f: mov rbx, rcx
    rbx = v7042;

    // 0x1423cde92: or r11, r15
    r11 = v7064;

    // 0x1423cde95: mov rcx, r11
    rcx = v7184;

    // 0x1423cde98: or rcx, r9
    rcx = v7173;

    // 0x1423cde9f: mov rax, rdi
    rax = v7108;

    // 0x1423cdea2: imul rax, rcx
    rax = v7211;

    // 0x1423cdea6: add rax, rdx
    rax = v7213;

    // 0x1423cdead: or r11, r8
    r11 = v6964;

    // 0x1423cdeba: mov rax, qword ptr [rbp - 0x118]
    rax = v3793;

    // 0x1423cdec9: add rcx, rax
    rcx = v7245;

    // 0x1423cded0: mov rax, qword ptr [rbp - 0xd0]
    rax = v3806;

    // 0x1423cdee1: imul rcx, rax
    rcx = t225;

    // 0x1423cdee9: add rcx, rax
    rcx = v7274;

    // 0x1423cdefa: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3609;

    // 0x1423cdf01: mov rax, rcx
    rax = v7307;

    // 0x1423cdf04: imul rax, rdi
    rax = t226;

    // 0x1423cdf0c: add rax, rcx
    rax = v7307;

    // 0x1423cdf18: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6561;

    // 0x1423cdf30: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3832;

    // 0x1423cdf37: imul rax, rcx
    rax = t227;

    // 0x1423cdf3b: sub rcx, rdx
    rcx = t228;

    // 0x1423cdf3e: imul r9, rcx
    r9 = v7372;

    // 0x1423cdf42: sub rax, rdx
    rax = t229;

    // 0x1423cdf45: add rdx, r9
    rdx = t230;

    // 0x1423cdf48: sub rax, r9
    rax = t231;

    // 0x1423cdf4b: sub rcx, r9
    rcx = t232;

    // 0x1423cdf4e: mov r9, rbx
    r9 = v7182;

    // 0x1423cdf55: add rdx, rax
    rdx = v7392;

    // 0x1423cdf58: sub rcx, rax
    rcx = v7408;

    // 0x1423cdf5f: add rcx, rdx
    rcx = v7422;

    // 0x1423cdf76: mov r8, r12
    r8 = v7118;

    // 0x1423cdf79: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3845;

    // 0x1423cdf80: sub rax, rbx
    rax = v7463;

    // 0x1423cdf90: mov r12, qword ptr [rbp - 0x18]
    r12 = v5653;

    // 0x1423cdfa6: sub rdx, rax
    rdx = v7500;

    // 0x1423cdfad: add rax, rdx
    rax = v7510;

    // 0x1423cdfb0: add rdx, rcx
    rdx = v7494;

    // 0x1423cdfba: add rdx, rax
    rdx = v7514;

    // 0x1423cdfc7: imul rdi, qword ptr [rbp - 0xa0]
    rdi = t233;

    // 0x1423cdfd7: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3692;

    // 0x1423cdfde: and dl, al
    rdx = t234;

    // 0x1423cdfe0: movzx eax, dl
    rax = t235;

    // 0x1423cdfe3: or rax, r15
    rax = v7599;

    // 0x1423cdfe6: imul rax, qword ptr [rbp - 0x140]
    rax = t236;

    // 0x1423cdfee: add rax, rdi
    rax = t237;

    // 0x1423ce002: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3847;

    // 0x1423ce009: imul rax, rdi
    rax = t238;

    // 0x1423ce011: add rax, rdi
    rax = v7633;

    // 0x1423ce025: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3860;

    // 0x1423ce02c: imul rax, rdi
    rax = t239;

    // 0x1423ce034: add rax, rdi
    rax = v7664;

    // 0x1423ce03e: mov rax, qword ptr [rbp - 0x138]
    rax = v3739;

    // 0x1423ce04c: add rsi, qword ptr [rbp - 0xb0]
    rsi = t240;

    // 0x1423ce053: mov rax, qword ptr [rbp - 0xa8]
    rax = v7158;

    // 0x1423ce05a: sub rsi, rax
    rsi = t241;

    // 0x1423ce05d: add rax, qword ptr [rbp - 0x80]
    rax = t242;

    // 0x1423ce061: mov rdi, rax
    rdi = v7724;

    // 0x1423ce06e: add rax, rdi
    rax = t243;

    // 0x1423ce075: add rax, rsi
    rax = v7736;

    // 0x1423ce07f: mov rax, qword ptr [rbp - 0x68]
    rax = v6753;

    // 0x1423ce083: sub rax, rbx
    rax = v7767;

    // 0x1423ce086: imul rax, qword ptr [rbp - 0x50]
    rax = v7769;

    // 0x1423ce08b: add rax, rbx
    rax = v7777;

    // 0x1423ce095: mov rsi, r10
    rsi = v7078;

    // 0x1423ce098: mov rax, qword ptr [rbp - 0xf0]
    rax = v6655;

    // 0x1423ce09f: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v6618;

    // 0x1423ce0a6: sub rdi, rax
    rdi = t244;

    // 0x1423ce0a9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6785;

    // 0x1423ce0ad: add rax, rcx
    rax = v7802;

    // 0x1423ce0b0: sub rdi, rcx
    rdi = v7806;

    // 0x1423ce0b3: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6860;

    // 0x1423ce0b7: add rax, rcx
    rax = v7816;

    // 0x1423ce0ba: sub rdi, rcx
    rdi = v7824;

    // 0x1423ce0c1: add rdi, rax
    rdi = v7834;

    // 0x1423ce0cb: mov rax, qword ptr [rbp - 0x60]
    rax = v5772;

    // 0x1423ce0cf: sub rax, r13
    rax = t245;

    // 0x1423ce0d2: mov r8, qword ptr [rbp - 0x58]
    r8 = v6875;

    // 0x1423ce0d6: sub rax, r8
    rax = v7875;

    // 0x1423ce0d9: mov rcx, rax
    rcx = v7885;

    // 0x1423ce0e6: add rax, rcx
    rax = t246;

    // 0x1423ce0ed: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5885;

    // 0x1423ce0f1: sub rcx, r13
    rcx = t247;

    // 0x1423ce0f4: sub rcx, r8
    rcx = v7911;

    // 0x1423ce0f7: sub rcx, rax
    rcx = v7919;

    // 0x1423ce0fa: mov rdi, rcx
    rdi = v7927;

    // 0x1423ce107: add rcx, rdi
    rcx = t248;

    // 0x1423ce111: add r13, r8
    r13 = v7947;

    // 0x1423ce114: add r13, rax
    r13 = v7955;

    // 0x1423ce128: add rax, rcx
    rax = v7973;

    // 0x1423ce148: mov r10, qword ptr [rbp - 0x78]
    r10 = v6908;

    // 0x1423ce14c: sub r14, r10
    r14 = v6890;

    // 0x1423ce160: sub r14, rax
    r14 = v8020;

    // 0x1423ce174: sub r14, rcx
    r14 = v8042;

    // 0x1423ce177: mov r8, rcx
    r8 = v8060;

    // 0x1423ce18b: add rdi, qword ptr [rbp - 0xc0]
    rdi = v3819;

    // 0x1423ce196: add rdi, qword ptr [rbp - 0x28]
    rdi = v8096;

    // 0x1423ce19a: add rdi, r10
    rdi = v8104;

    // 0x1423ce19d: add rdi, rax
    rdi = v8112;

    // 0x1423ce1a0: add rdi, r8
    rdi = v8120;

    // 0x1423ce1a3: add rdi, rcx
    rdi = v8128;

    // 0x1423ce1b7: mov r12, rsi
    r12 = v7800;

    // 0x1423ce1c1: pop rbp
    rbp = v2057;

    // 0x142477966: mov rbp, rsp
    rbp = v8177;

    // 0x142477970: mov r14, qword ptr [r12 + 0x88]
    r14 = v7319;

    // 0x142477978: mov r11, qword ptr [r12 + 0xf0]
    r11 = v7542;

    // 0x142477987: sub rax, r14
    rax = t249;

    // 0x14247798a: mov rsi, qword ptr [r12 + 0x198]
    rsi = v7985;

    // 0x1424779c4: mov r13, rdx
    r13 = v8273;

    // 0x142477a0f: mov rdi, rcx
    rdi = v8332;

    // 0x142477a12: mov r9, rcx
    r9 = v8332;

    // 0x142477a15: xor rdi, rsi
    rdi = v8336;

    // 0x142477a1c: mov rcx, rdi
    rcx = v8349;

    // 0x142477a23: mov r8, rdi
    r8 = v8349;

    // 0x142477a34: mov r15, r8
    r15 = v8385;

    // 0x142477a41: mov rdi, r9
    rdi = v8340;

    // 0x142477a44: mov rbx, r9
    rbx = v8340;

    // 0x142477a47: xor rdi, r8
    rdi = v8391;

    // 0x142477a4e: mov rcx, rdi
    rcx = v8404;

    // 0x142477a55: mov rsi, rdi
    rsi = v8404;

    // 0x142477a6c: mov r10, rbx
    r10 = v8395;

    // 0x142477a76: xor r10, r9
    r10 = v8440;

    // 0x142477a7d: mov rcx, r10
    rcx = v8462;

    // 0x142477a84: mov rdi, r10
    rdi = v8462;

    // 0x142477aa3: mov r9, rbx
    r9 = v8395;

    // 0x142477aa6: xor r9, r8
    r9 = v8506;

    // 0x142477aad: mov rcx, r9
    rcx = v8517;

    // 0x142477ab4: mov r10, r9
    r10 = v8517;

    // 0x142477acf: imul rax, rcx
    rax = v8205;

    // 0x142477ad3: mov r13, rax
    r13 = v8577;

    // 0x142477b06: mov r9, rdx
    r9 = v8652;

    // 0x142477b4d: mov r15, r11
    r15 = v8201;

    // 0x142477b50: mov r8, r11
    r8 = v8201;

    // 0x142477b53: xor r8, rsi
    r8 = v8730;

    // 0x142477b5a: mov rcx, r8
    rcx = v8743;

    // 0x142477b61: mov rdi, r8
    rdi = v8743;

    // 0x142477b86: mov rsi, r11
    rsi = v8201;

    // 0x142477b89: xor rsi, rdx
    rsi = v8801;

    // 0x142477b90: mov rcx, rsi
    rcx = v8812;

    // 0x142477b97: mov rax, rsi
    rax = v8812;

    // 0x142477ba8: mov rdx, qword ptr [r12 + 0x120]
    rdx = v7674;

    // 0x142477bbe: xor rdx, r14
    rdx = t250;

    // 0x142477be1: sub rcx, rdx
    rcx = t251;

    // 0x142477beb: mov rdx, qword ptr [r12 + 8]
    rdx = v7070;

    // 0x142477bf0: add rdx, rcx
    rdx = t252;

    // 0x142477c04: mov r11, qword ptr [rbp - 0xc0]
    r11 = v8213;

    // 0x142477c40: mov r8, r15
    r8 = v8732;

    // 0x142477c43: xor r8, rdi
    r8 = v9009;

    // 0x142477c4a: mov rcx, r8
    rcx = v9020;

    // 0x142477c51: mov r9, r8
    r9 = v9020;

    // 0x142477c7f: mov r10, rdi
    r10 = v9095;

    // 0x142477c93: mov r8, r15
    r8 = v8732;

    // 0x142477c96: xor r8, rdi
    r8 = v9110;

    // 0x142477c9d: mov rcx, r8
    rcx = v9121;

    // 0x142477ca4: mov r9, r8
    r9 = v9121;

    // 0x142477ccf: mov rcx, qword ptr [r12]
    rcx = v7080;

    // 0x142477cda: mov rcx, qword ptr [r12 + 0x30]
    rcx = v7217;

    // 0x142477ce6: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142477cf5: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142477d04: mov rcx, qword ptr [r12 + 0x128]
    rcx = v7693;

    // 0x142477d13: mov rcx, qword ptr [r12 + 0x150]
    rcx = v7748;

    // 0x142477d40: mov rcx, qword ptr [r12 + 0x170]
    rcx = v7854;

    // 0x142477d70: imul rax, r10
    rax = v9344;

    // 0x142477d84: mov r9, qword ptr [rbp - 0x48]
    r9 = v8564;

    // 0x142477d88: imul rdx, r9
    rdx = v9360;

    // 0x142477dbe: imul rdx, r10
    rdx = v9424;

    // 0x142477dcb: imul rcx, r9
    rcx = v9438;

    // 0x142477e04: imul rdx, r10
    rdx = v9500;

    // 0x142477e11: imul rcx, r9
    rcx = v9514;

    // 0x142477e4a: imul rdx, r10
    rdx = v9576;

    // 0x142477e57: imul rcx, r9
    rcx = v9590;

    // 0x142477e8d: imul rdx, r10
    rdx = v9652;

    // 0x142477e9a: imul rcx, r9
    rcx = v9666;

    // 0x142477ed0: imul rdx, r10
    rdx = v9728;

    // 0x142477edd: imul rcx, r9
    rcx = v9742;

    // 0x142477f02: mov rsi, r11
    rsi = v8957;

    // 0x142477f12: mov rax, r12
    rax = v9342;

    // 0x142477f15: sub rax, r15
    rax = v9806;

    // 0x142477f18: imul rax, r10
    rax = v9808;

    // 0x142477f1c: mov rdx, rdi
    rdx = v9350;

    // 0x142477f1f: sub rdx, r15
    rdx = v9820;

    // 0x142477f25: add rax, r15
    rax = v9816;

    // 0x142477f28: imul rdx, r9
    rdx = v9830;

    // 0x142477f3a: mov rdx, r15
    rdx = v8732;

    // 0x142477f47: mov r14, r15
    r14 = v8732;

    // 0x142477f60: or r8, rax
    r8 = v9874;

    // 0x142477f66: imul r12, r10
    r12 = v9933;

    // 0x142477f70: imul rdi, r9
    rdi = v9953;

    // 0x142477f9f: or rcx, rax
    rcx = v10002;

    // 0x142477fa2: mov rbx, rcx
    rbx = v10045;

    // 0x142477fa5: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v9544;

    // 0x142477fae: mov rsi, qword ptr [rbp - 0x118]
    rsi = v9468;

    // 0x142478010: imul rsi, r10
    rsi = v10204;

    // 0x14247801b: mov r13, r10
    r13 = v9335;

    // 0x14247802f: imul rdx, r9
    rdx = v10250;

    // 0x1424780d4: or r12, rax
    r12 = v10504;

    // 0x142478108: add rcx, rdx
    rcx = v10570;

    // 0x14247810b: mov r14, qword ptr [rbp - 0x18]
    r14 = v9620;

    // 0x142478129: imul r8, r13
    r8 = v10626;

    // 0x14247813a: imul r13, r9
    r13 = v10648;

    // 0x142478145: mov rsi, r14
    rsi = v10593;

    // 0x14247814d: mov rdx, rcx
    rdx = v10585;

    // 0x14247818b: mov r9, rdx
    r9 = v10682;

    // 0x1424781b3: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9961;

    // 0x1424781ba: mov r13, qword ptr [rbp - 0x80]
    r13 = v10451;

    // 0x1424781cc: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v10052;

    // 0x1424781d3: mov rsi, qword ptr [rbp - 0x98]
    rsi = v10212;

    // 0x1424781de: mov rcx, qword ptr [rbp - 0x90]
    rcx = v10408;

    // 0x142478210: mov rax, qword ptr [rbp - 0xa8]
    rax = v10258;

    // 0x14247823d: mov r13, qword ptr [rbp - 0x108]
    r13 = v8732;

    // 0x142478259: mov rsi, qword ptr [rbp - 0x60]
    rsi = v9883;

    // 0x142478264: or rsi, rdx
    rsi = v11022;

    // 0x142478267: mov r8, qword ptr [rbp - 0x30]
    r8 = v9696;

    // 0x14247826e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v9392;

    // 0x14247827a: mov r15, r8
    r15 = v11061;

    // 0x14247827d: mov rax, rdi
    rax = v11065;

    // 0x14247828e: imul r9, qword ptr [rbp - 0x68]
    r9 = v11100;

    // 0x1424782a0: imul r10, qword ptr [rbp - 0x48]
    r10 = v11122;

    // 0x1424782e6: mov r8, r15
    r8 = v11084;

    // 0x1424782ef: mov r12, rdx
    r12 = v11226;

    // 0x14247834c: mov rax, qword ptr [rbp - 0xe0]
    rax = v10656;

    // 0x142478353: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10961;

    // 0x142478394: mov rsi, qword ptr [rbp - 0x60]
    rsi = v9883;

    // 0x14247839f: or rsi, rax
    rsi = v11451;

    // 0x1424783a2: mov rax, qword ptr [rbp - 0xc0]
    rax = v8213;

    // 0x1424783b7: mov r8, qword ptr [rbp - 0xf0]
    r8 = v8199;

    // 0x1424783be: shr r8, 2
    r8 = t253;

    // 0x1424783c2: imul r8d, ecx
    r8 = t254;

    // 0x1424783c6: mov rax, qword ptr [rbp - 0x58]
    rax = v9772;

    // 0x1424783d1: lea ecx, [rax + r8]
    rcx = t254;

    // 0x1424783d5: mov r9, r8
    r9 = v11519;

    // 0x1424783d8: mov r11, rax
    r11 = v11523;

    // 0x1424783db: mov r8d, ecx
    r8 = t254;

    // 0x1424783de: sub ecx, edi
    rcx = t254;

    // 0x1424783e3: mov r10, rax
    r10 = v11558;

    // 0x1424783ed: mov edx, r9d
    rdx = t254;

    // 0x1424783f0: shr edx, 0x11
    rdx = t255;

    // 0x1424783fa: mov rbx, r11
    rbx = v11546;

    // 0x142478403: mov eax, r9d
    rax = t254;

    // 0x142478406: mov r11, r9
    r11 = v11544;

    // 0x142478410: shr eax, 0x10
    rax = t256;

    // 0x14247841b: lea r9d, [r10 + rdx]
    r9 = t255;

    // 0x14247841f: sub r9d, edi
    r9 = t255;

    // 0x14247842c: mov rax, qword ptr [rbp - 0x68]
    rax = v9335;

    // 0x142478430: imul rdi, rax
    rdi = v11666;

    // 0x14247843b: mov r10, r14
    r10 = v11680;

    // 0x142478444: imul r10, qword ptr [rbp - 0x48]
    r10 = v11692;

    // 0x142478455: mov ebx, r11d
    rbx = t254;

    // 0x142478458: and ebx, r15d
    rbx = t257;

    // 0x14247845b: and r8d, r15d
    r8 = t258;

    // 0x14247845e: mov r11d, ecx
    r11 = t254;

    // 0x142478461: and r11d, r15d
    r11 = t259;

    // 0x142478469: mov r15d, ecx
    r15 = t254;

    // 0x14247846c: and r15d, 0x3a46
    r15 = t260;

    // 0x142478473: add r15d, r15d
    r15 = t261;

    // 0x142478476: mov r12d, ecx
    r12 = t254;

    // 0x14247847f: add r12d, r13d
    r12 = t262;

    // 0x142478482: and r12d, edx
    r12 = t263;

    // 0x142478485: neg r15d
    r15 = t264;

    // 0x14247848b: adc r9w, 0
    r9 = t265;

    // 0x142478490: mov ebx, r11d
    rbx = t259;

    // 0x142478493: shr ebx, 0x10
    rbx = t266;

    // 0x142478499: sbb r9w, 0
    r9 = t265;

    // 0x14247849e: add ecx, r15d
    rcx = t267;

    // 0x1424784a1: add ecx, 0x13a46
    rcx = t268;

    // 0x1424784a7: lea ebx, [rbx + r9*2]
    rbx = t269;

    // 0x1424784ab: and ebx, 0xa79
    rbx = t270;

    // 0x1424784b1: and ecx, edx
    rcx = t271;

    // 0x1424784b6: adc bx, 0
    rbx = t272;

    // 0x1424784c1: adc r9w, 0
    r9 = t273;

    // 0x1424784c6: sub r9d, ebx
    r9 = t274;

    // 0x1424784c9: shl r9d, 0x11
    r9 = t275;

    // 0x1424784cd: add ecx, r9d
    rcx = t276;

    // 0x1424784d0: add ecx, 0x8a780000
    rcx = t277;

    // 0x1424784e4: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8213;

    // 0x1424784ee: mov r11, qword ptr [rbp - 0xb0]
    r11 = v9222;

    // 0x1424784f5: mov rsi, r11
    rsi = v11965;

    // 0x1424784f8: mov rbx, r14
    rbx = v11680;

    // 0x14247850e: imul rcx, qword ptr [rbp - 0x100]
    rcx = v11989;

    // 0x142478523: mov rdi, qword ptr [rbp - 0x108]
    rdi = v8732;

    // 0x14247853f: mov r8, qword ptr [rbp - 0x60]
    r8 = v9883;

    // 0x14247854b: or r8, rdi
    r8 = v12022;

    // 0x142478555: mov rdi, r9
    rdi = v12061;

    // 0x14247856f: imul rdi, rax
    rdi = v12065;

    // 0x142478576: mov r8, r10
    r8 = v12097;

    // 0x142478590: mov r10, r9
    r10 = v12116;

    // 0x1424785b1: mov rbx, rax
    rbx = v12155;

    // 0x1424785b4: xor rbx, r11
    rbx = v12157;

    // 0x1424785bb: mov rcx, rbx
    rcx = v12168;

    // 0x1424785c2: mov r10, rbx
    r10 = v12168;

    // 0x1424785c9: shr r10, cl
    r10 = v12183;

    // 0x1424785d6: mov r12, rax
    r12 = v12155;

    // 0x1424785d9: xor r12, r15
    r12 = v12197;

    // 0x1424785e0: mov rcx, r12
    rcx = v12208;

    // 0x1424785e7: mov r13, r12
    r13 = v12208;

    // 0x142478602: mov r12, r13
    r12 = v12255;

    // 0x14247861c: mov r13, rax
    r13 = v12155;

    // 0x142478626: mov rbx, rax
    rbx = v12155;

    // 0x142478629: xor rbx, r10
    rbx = v12277;

    // 0x142478630: mov rcx, rbx
    rcx = v12301;

    // 0x142478637: mov r15, rbx
    r15 = v12301;

    // 0x14247864b: mov rax, r12
    rax = v12266;

    // 0x142478662: mov r12, qword ptr [rbp - 0x120]
    r12 = v8305;

    // 0x142478669: imul r8, r12
    r8 = v12105;

    // 0x14247866f: or rcx, r11
    rcx = v12270;

    // 0x14247867f: mov r11, r13
    r11 = v12279;

    // 0x142478682: xor r11, r10
    r11 = v12392;

    // 0x142478689: mov rcx, r11
    rcx = v12403;

    // 0x142478690: mov r15, r11
    r15 = v12403;

    // 0x1424786d2: imul r9, rax
    r9 = v12147;

    // 0x1424786dc: mov r9, qword ptr [rbp - 0x100]
    r9 = v8273;

    // 0x1424786e7: add r8, rcx
    r8 = v12520;

    // 0x14247870b: mov r10, qword ptr [rbp - 0x168]
    r10 = v9235;

    // 0x142478725: imul rdi, r12
    rdi = v12591;

    // 0x14247875c: imul r8, r9
    r8 = v12630;

    // 0x142478784: mov rax, qword ptr [rbp - 0xa8]
    rax = v12116;

    // 0x14247878f: imul rsi, qword ptr [rbp - 0x68]
    rsi = v12708;

    // 0x14247879b: mov rax, qword ptr [rbp - 0xb0]
    rax = v9222;

    // 0x1424787b8: imul rcx, qword ptr [rbp - 0x48]
    rcx = v12745;

    // 0x1424787c7: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9772;

    // 0x1424787ce: mov rsi, qword ptr [rbp - 0x18]
    rsi = v9620;

    // 0x1424787d8: mov rax, qword ptr [rbp - 0x118]
    rax = v9468;

    // 0x1424787ef: mov rax, qword ptr [rbp - 0x30]
    rax = v9696;

    // 0x14247880f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9392;

    // 0x142478823: mov rax, qword ptr [rbp - 0xf8]
    rax = v9544;

    // 0x142478875: mov rax, qword ptr [rbp - 0x88]
    rax = v10585;

    // 0x14247888b: mov rax, qword ptr [rbp - 0xd8]
    rax = v11544;

    // 0x142478892: lea edi, [rsi + rax]
    rdi = t254;

    // 0x142478895: sub edi, ebx
    rdi = t254;

    // 0x1424788a3: mov eax, edi
    rax = t254;

    // 0x1424788a5: sub eax, esi
    rax = t254;

    // 0x1424788a7: mov r10d, eax
    r10 = t254;

    // 0x1424788aa: and eax, 0x7fffcce6
    rax = t278;

    // 0x1424788af: add eax, eax
    rax = t279;

    // 0x1424788b3: lea edx, [rdi + rsi]
    rdx = t254;

    // 0x1424788b6: add edx, 0x1cce6
    rdx = t280;

    // 0x1424788bc: mov ebx, edx
    rbx = t280;

    // 0x1424788be: sub edx, eax
    rdx = t281;

    // 0x1424788d2: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v10123;

    // 0x1424788e1: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v11226;

    // 0x1424788e8: mov r11, qword ptr [rbp - 0x180]
    r11 = v11558;

    // 0x142478905: mov r8, r13
    r8 = v12835;

    // 0x142478912: mov rdx, qword ptr [rbp - 0x110]
    rdx = v12881;

    // 0x142478925: mov r13, qword ptr [rbp - 0x30]
    r13 = v12977;

    // 0x142478937: mov r13, qword ptr [rbp - 0x18]
    r13 = v13044;

    // 0x142478948: mov r13, qword ptr [rbp - 8]
    r13 = v13082;

    // 0x142478953: and edi, esi
    rdi = t282;

    // 0x142478969: and r10d, esi
    r10 = t283;

    // 0x142478973: and ebx, esi
    rbx = t284;

    // 0x142478991: mov rsi, r8
    rsi = v13332;

    // 0x1424789b5: mov rcx, rsi
    rcx = v13612;

    // 0x1424789bc: mov rsi, r11
    rsi = v13290;

    // 0x1424789ea: mov r12, qword ptr [rbp - 0x30]
    r12 = v13373;

    // 0x142478a41: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v11226;

    // 0x142478a4d: mov rdx, r12
    rdx = v13704;

    // 0x142478aa5: mov rsi, qword ptr [rbp - 8]
    rsi = v13434;

    // 0x142478ab2: mov rax, qword ptr [rbp - 0x98]
    rax = v11248;

    // 0x142478abe: mov rcx, qword ptr [rbp - 0x18]
    rcx = v13402;

    // 0x142478b25: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v13300;

    // 0x142478b65: mov r10, qword ptr [rbp - 8]
    r10 = v14223;

    // 0x142478b76: mov r14, qword ptr [rbp - 0x40]
    r14 = v11581;

    // 0x142478b7a: add r14d, dword ptr [rbp - 0xe8]
    r14 = t255;

    // 0x142478b81: add r14d, esi
    r14 = t255;

    // 0x142478b84: add r14d, r13d
    r14 = t255;

    // 0x142478b87: add r14d, dword ptr [rbp - 0x13c]
    r14 = t255;

    // 0x142478b8e: sub r14d, r11d
    r14 = t255;

    // 0x142478b98: add r14d, r10d
    r14 = t255;

    // 0x142478b9e: sub r14d, r15d
    r14 = t255;

    // 0x142478ba7: sub r14d, esi
    r14 = t255;

    // 0x142478bad: add r14d, r9d
    r14 = t255;

    // 0x142478bb4: sub r14d, r13d
    r14 = t255;

    // 0x142478bbb: sub r14d, r9d
    r14 = t255;

    // 0x142478bbe: add r14d, edx
    r14 = t255;

    // 0x142478bc1: sub r14d, r8d
    r14 = t255;

    // 0x142478bc4: sub r14d, r12d
    r14 = t255;

    // 0x142478bca: add r14d, edx
    r14 = t255;

    // 0x142478bcd: sub r14d, edi
    r14 = t255;

    // 0x142478bd4: sub r14d, r11d
    r14 = t255;

    // 0x142478bd7: mov rdi, qword ptr [rbp - 0x38]
    rdi = v13481;

    // 0x142478bdb: mov r15d, dword ptr [rbp - 0x140]
    r15 = t282;

    // 0x142478be5: adc r14w, 0
    r14 = t285;

    // 0x142478c16: sub r14d, ecx
    r14 = t286;

    // 0x142478c2c: mov esi, dword ptr [rbp - 0x110]
    rsi = t283;

    // 0x142478c32: mov edx, esi
    rdx = t283;

    // 0x142478c34: shr edx, 0x10
    rdx = t287;

    // 0x142478c3a: sbb r14w, cx
    r14 = t288;

    // 0x142478c3e: sub r14d, eax
    r14 = t289;

    // 0x142478c41: mov rcx, qword ptr [rbp - 0x58]
    rcx = v13225;

    // 0x142478c4a: and ecx, eax
    rcx = t290;

    // 0x142478c50: lea eax, [rdx + r14*2]
    rax = t291;

    // 0x142478c54: and eax, 0x6d2b
    rax = t292;

    // 0x142478c59: mov edx, dword ptr [rbp - 0x6c]
    rdx = t284;

    // 0x142478c5e: adc ax, 0
    rax = t293;

    // 0x142478c64: adc r14w, 0
    r14 = t294;

    // 0x142478c69: sub r14d, eax
    r14 = t295;

    // 0x142478c76: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v8213;

    // 0x142478c8d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v12116;

    // 0x142478c9e: mov r12, qword ptr [rbp - 0x68]
    r12 = v9335;

    // 0x142478ca2: imul rcx, r12
    rcx = v14845;

    // 0x142478ca9: imul rax, qword ptr [rbp - 0x48]
    rax = v14867;

    // 0x142478cb8: mov r9, rdx
    r9 = v14887;

    // 0x142478cc5: mov rsi, qword ptr [rbp - 0x170]
    rsi = v8395;

    // 0x142478ccc: xor rsi, rdx
    rsi = v14897;

    // 0x142478cd3: mov rcx, rsi
    rcx = v14908;

    // 0x142478cda: mov r8, rsi
    r8 = v14908;

    // 0x142478d07: mov rdx, qword ptr [rbp - 0x108]
    rdx = v8732;

    // 0x142478d0e: xor rdx, rax
    rdx = v14985;

    // 0x142478d15: mov rcx, rdx
    rcx = v14996;

    // 0x142478d1c: mov rsi, rdx
    rsi = v14996;

    // 0x142478d4d: mov r11, qword ptr [rbp - 0x120]
    r11 = v8305;

    // 0x142478d5a: mov r13, rdi
    r13 = v14824;

    // 0x142478d67: sub rax, rcx
    rax = v15081;

    // 0x142478d71: imul rax, rdx
    rax = v15083;

    // 0x142478d75: add rax, rcx
    rax = v15104;

    // 0x142478d78: mov rdx, rsi
    rdx = v15036;

    // 0x142478d88: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v9544;

    // 0x142478d8f: mov r10, rbx
    r10 = v15128;

    // 0x142478d92: xor r10, r8
    r10 = v15126;

    // 0x142478d99: mov rcx, r10
    rcx = v15139;

    // 0x142478da0: mov rsi, r10
    rsi = v15139;

    // 0x142478dc8: mov r8, rbx
    r8 = v15128;

    // 0x142478dcb: xor r8, rdx
    r8 = v15189;

    // 0x142478dd2: mov rcx, r8
    rcx = v15200;

    // 0x142478dd9: mov r10, r8
    r10 = v15200;

    // 0x142478dea: shl r14d, 0x11
    r14 = t296;

    // 0x142478e3a: mov r8, rbx
    r8 = v15128;

    // 0x142478e3d: xor r8, rdx
    r8 = v15340;

    // 0x142478e44: mov rcx, r8
    rcx = v15351;

    // 0x142478e4b: mov r10, r8
    r10 = v15351;

    // 0x142478e8d: mov r10, rbx
    r10 = v15128;

    // 0x142478e90: mov r12, rbx
    r12 = v15128;

    // 0x142478e93: xor r10, r8
    r10 = v15435;

    // 0x142478e9a: mov rcx, r10
    rcx = v15448;

    // 0x142478ea1: mov r11, r10
    r11 = v15448;

    // 0x142478ed2: mov r9, rcx
    r9 = v15518;

    // 0x142478edf: mov r10, r12
    r10 = v15439;

    // 0x142478ee2: xor r10, r8
    r10 = v15527;

    // 0x142478ee9: mov rcx, r10
    rcx = v15538;

    // 0x142478ef0: mov r11, r10
    r11 = v15538;

    // 0x142478f12: add rdi, rax
    rdi = v15108;

    // 0x142478f15: mov rax, r11
    rax = v15596;

    // 0x142478f2c: add rdx, rdi
    rdx = v15614;

    // 0x142478f39: mov r14, qword ptr [rbp - 0xe0]
    r14 = v12155;

    // 0x142478f40: mov rsi, r14
    rsi = v15656;

    // 0x142478f43: xor rsi, rax
    rsi = v15654;

    // 0x142478f4a: mov rcx, rsi
    rcx = v15667;

    // 0x142478f51: mov r8, rsi
    r8 = v15667;

    // 0x142478f69: mov rcx, r8
    rcx = v15707;

    // 0x142478f76: mov r8, qword ptr [rbp - 0x100]
    r8 = v8273;

    // 0x142478f97: imul rbx, rax
    rbx = v15740;

    // 0x142478f9b: mov rax, rcx
    rax = v15714;

    // 0x142478fae: mov r11, r14
    r11 = v15656;

    // 0x142478fb1: xor r11, r10
    r11 = v15783;

    // 0x142478fb8: mov rcx, r11
    rcx = v15794;

    // 0x142478fbf: mov rdi, r11
    rdi = v15794;

    // 0x142478fe7: mov r11, r14
    r11 = v15656;

    // 0x142478fea: xor r11, r10
    r11 = v15844;

    // 0x142478ff1: mov rcx, r11
    rcx = v15855;

    // 0x142478ff8: mov rax, r11
    rax = v15855;

    // 0x142479009: mov rcx, qword ptr [rbp - 0x60]
    rcx = v12464;

    // 0x142479014: mov r12, r8
    r12 = v15729;

    // 0x142479017: imul r13, rcx
    r13 = v15825;

    // 0x142479040: mov r10, r14
    r10 = v15656;

    // 0x142479043: xor r10, rdi
    r10 = v15954;

    // 0x14247904a: mov rcx, r10
    rcx = v15965;

    // 0x142479051: mov r11, r10
    r11 = v15965;

    // 0x142479085: mov r11, r14
    r11 = v15656;

    // 0x142479088: xor r11, rdi
    r11 = v16038;

    // 0x14247908f: mov rcx, r11
    rcx = v16049;

    // 0x142479096: mov r10, r11
    r10 = v16049;

    // 0x14247909d: shr r10, cl
    r10 = v16064;

    // 0x1424790aa: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v12534;

    // 0x1424790b1: mov r9, qword ptr [rbp - 0x198]
    r9 = v12668;

    // 0x1424790de: mov rcx, qword ptr [rbp - 0x58]
    rcx = v14750;

    // 0x1424790e2: mov rdi, qword ptr [rbp - 0x40]
    rdi = v15241;

    // 0x1424790e6: lea edi, [rdi + rcx - 0x12d60000]
    rdi = t297;

    // 0x142479104: xor r14, r10
    r14 = v16164;

    // 0x14247910b: mov rcx, r14
    rcx = v16173;

    // 0x142479112: mov rsi, r14
    rsi = v16173;

    // 0x142479126: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v12773;

    // 0x14247913f: mov rax, rsi
    rax = v16224;

    // 0x142479184: add rax, rcx
    rax = v16304;

    // 0x14247919d: add rsi, qword ptr [rbp - 0x1d8]
    rsi = v8876;

    // 0x1424791a4: mov r10, qword ptr [rbp - 0x1e0]
    r10 = v8852;

    // 0x1424791ab: mov rcx, r10
    rcx = v16369;

    // 0x1424791ae: mov rax, qword ptr [rbp - 0xf0]
    rax = v8199;

    // 0x1424791b5: and rcx, rax
    rcx = t298;

    // 0x1424791b8: add rcx, rcx
    rcx = t299;

    // 0x1424791bb: lea r11, [r10 + rax]
    r11 = t300;

    // 0x1424791bf: mov r8, r11
    r8 = v16390;

    // 0x1424791c2: sub r11, rcx
    r11 = t301;

    // 0x1424791c5: mov rdx, rax
    rdx = v16373;

    // 0x1424791c8: shr rax, 0x29
    rax = t302;

    // 0x1424791cc: mov rdi, r10
    rdi = v16369;

    // 0x1424791cf: shr rdi, 0x29
    rdi = t303;

    // 0x1424791d3: and edi, eax
    rdi = t304;

    // 0x1424791d5: mov rcx, qword ptr [rbp - 8]
    rcx = v15567;

    // 0x1424791d9: mov rbx, qword ptr [rbp - 0x68]
    rbx = v15283;

    // 0x1424791dd: or rcx, rbx
    rcx = v16430;

    // 0x1424791e7: mov r12, qword ptr [rbp - 0x48]
    r12 = v15091;

    // 0x1424791f2: mov r9, qword ptr [rbp - 0x128]
    r9 = v8936;

    // 0x1424791f9: imul rcx, r9
    rcx = v16470;

    // 0x1424791fd: add rsi, rcx
    rsi = t305;

    // 0x14247920a: mov r13, r10
    r13 = v16369;

    // 0x14247920d: and r13, r14
    r13 = t306;

    // 0x142479210: and r8, r14
    r8 = t307;

    // 0x142479213: mov rax, r10
    rax = v16369;

    // 0x142479216: shr rax, 0x2a
    rax = t308;

    // 0x14247921a: shr rdx, 0x2a
    rdx = t309;

    // 0x142479221: adc edx, eax
    rdx = t310;

    // 0x142479223: and r11, r14
    r11 = t311;

    // 0x142479229: sbb edx, edi
    rdx = t312;

    // 0x142479235: mov rdi, qword ptr [rbp - 0x28]
    rdi = v14937;

    // 0x142479244: shl rdx, 0x2a
    rdx = t313;

    // 0x142479248: or rdx, r11
    rdx = t314;

    // 0x14247924b: mov rdi, qword ptr [rbp - 0x1f0]
    rdi = v8915;

    // 0x142479252: add rdi, rdx
    rdi = t315;

    // 0x142479255: sub rdi, rcx
    rdi = t316;

    // 0x142479258: mov rax, r9
    rax = v16470;

    // 0x14247925e: mov r9, qword ptr [rbp - 0xb0]
    r9 = v15748;

    // 0x142479265: imul rdi, r9
    rdi = v16596;

    // 0x142479269: add rsi, rdi
    rsi = t317;

    // 0x14247926c: sub rax, rdi
    rax = t318;

    // 0x14247926f: mov rcx, qword ptr [rbp - 0x60]
    rcx = v15897;

    // 0x142479273: or rcx, qword ptr [rbp - 0xb8]
    rcx = v16636;

    // 0x14247927a: imul rax, rcx
    rax = v16628;

    // 0x14247927e: mov rdi, rcx
    rdi = v16638;

    // 0x142479281: add rax, rsi
    rax = t319;

    // 0x14247928b: mov rcx, qword ptr [rbp - 0x208]
    rcx = v8672;

    // 0x142479299: mov rax, qword ptr [rbp - 0x200]
    rax = v8701;

    // 0x1424792a3: or r9, r12
    r9 = v16614;

    // 0x1424792a9: mov r14, rdi
    r14 = v16649;

    // 0x1424792b3: or rax, r9
    rax = v16715;

    // 0x1424792b6: mov r11, qword ptr [rbp - 8]
    r11 = v15567;

    // 0x1424792ba: or rax, r11
    rax = v16722;

    // 0x1424792bd: mov rcx, rax
    rcx = v16731;

    // 0x1424792ca: imul rax, rcx
    rax = v16740;

    // 0x1424792db: imul r12, qword ptr [rbp - 0x1e8]
    r12 = v9209;

    // 0x1424792e3: mov rsi, qword ptr [rbp - 0x130]
    rsi = v8772;

    // 0x1424792ea: mov rax, rsi
    rax = v16760;

    // 0x1424792ed: mov r8, qword ptr [rbp - 0x108]
    r8 = v8732;

    // 0x142479306: add rcx, qword ptr [rbp - 0x170]
    rcx = v8395;

    // 0x142479329: add r8, rdi
    r8 = v16786;

    // 0x14247932f: or r9, r11
    r9 = v16804;

    // 0x142479336: add r9, rcx
    r9 = v16776;

    // 0x142479339: mov rax, qword ptr [rbp - 0xc0]
    rax = v8213;

    // 0x142479348: or rcx, qword ptr [rbp - 0x230]
    rcx = v8243;

    // 0x14247934f: sub r10, rdx
    r10 = t320;

    // 0x142479352: or rcx, r14
    rcx = v16702;

    // 0x142479355: imul rcx, r10
    rcx = v16850;

    // 0x142479359: add rcx, rdx
    rcx = t321;

    // 0x14247935c: mov rax, rsi
    rax = v16760;

    // 0x14247935f: mov rbx, qword ptr [rbp - 0x1f8]
    rbx = v9248;

    // 0x142479386: mov r11, qword ptr [rbp - 0xf8]
    r11 = v9544;

    // 0x14247938d: mov r10, qword ptr [rbp - 0x118]
    r10 = v9468;

    // 0x142479394: add r11, r10
    r11 = v16899;

    // 0x142479397: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v10060;

    // 0x14247939e: add rdx, rdx
    rdx = v16909;

    // 0x1424793a1: mov r8, r11
    r8 = v16901;

    // 0x1424793a4: sub r8, rdx
    r8 = v16919;

    // 0x1424793b9: mov r14, rsi
    r14 = v16946;

    // 0x1424793bc: sub r14, rdx
    r14 = v16948;

    // 0x1424793bf: add r15, rbx
    r15 = v16879;

    // 0x1424793c2: mov rdi, r13
    rdi = v16893;

    // 0x1424793c5: sub rdi, rbx
    rdi = v16966;

    // 0x1424793e1: mov r10, qword ptr [rbp - 0x1c0]
    r10 = v8162;

    // 0x1424793e8: mov r8, qword ptr [rbp - 0x18]
    r8 = v16336;

    // 0x1424793ef: mov r8, qword ptr [rbp - 0x128]
    r8 = v16651;

    // 0x14247941f: or r14, rax
    r14 = v17105;

    // 0x142479434: add rsi, rdi
    rsi = v17130;

    // 0x14247943b: imul rsi, qword ptr [rbp - 0x48]
    rsi = v17134;

    // 0x142479443: add rbx, r13
    rbx = v17150;

    // 0x142479446: imul rbx, qword ptr [rbp - 0xf0]
    rbx = v17158;

    // 0x14247944e: mov rax, qword ptr [rbp - 0x28]
    rax = v16649;

    // 0x142479452: mov r12, qword ptr [rbp - 0xb0]
    r12 = v15748;

    // 0x142479463: add rsi, r15
    rsi = v17146;

    // 0x142479469: add rsi, r13
    rsi = v17189;

    // 0x14247946c: mov rax, qword ptr [rbp - 0x100]
    rax = v8273;

    // 0x142479478: mov rcx, qword ptr [rbp - 0x120]
    rcx = v8305;

    // 0x142479494: mov rdi, qword ptr [rbp - 0x218]
    rdi = v9095;

    // 0x1424794c2: mov rbx, qword ptr [rbp - 0x60]
    rbx = v15897;

    // 0x1424794d4: imul rcx, rdi
    rcx = v17342;

    // 0x1424794d8: mov rax, rdi
    rax = v17335;

    // 0x1424794e5: mul rdx
    rax = v17350;

    // 0x1424794e8: add rdx, rcx
    rdx = v17344;

    // 0x14247950c: mov rdx, qword ptr [rbp - 0x220]
    rdx = v9287;

    // 0x142479517: mov rsi, qword ptr [rbp - 0x228]
    rsi = v9274;

    // 0x142479525: add rdx, rsi
    rdx = v17404;

    // 0x142479528: add rdx, rcx
    rdx = v17398;

    // 0x142479543: mov rcx, qword ptr [rbp - 0x130]
    rcx = v8772;

    // 0x14247955c: mov r8, qword ptr [rbp - 0x238]
    r8 = v9261;

    // 0x142479583: add rsi, r8
    rsi = v17465;

    // 0x142479586: sub rdi, r8
    rdi = t322;

    // 0x142479589: mov r9, qword ptr [rbp - 0x240]
    r9 = v9300;

    // 0x142479590: lea rcx, [rdi + r9]
    rcx = t323;

    // 0x142479594: mov r14, qword ptr [rbp - 0x40]
    r14 = v16452;

    // 0x142479598: imul rcx, r14
    rcx = v17501;

    // 0x14247959c: add rsi, rcx
    rsi = t324;

    // 0x14247959f: sub rdi, rcx
    rdi = t325;

    // 0x1424795a2: mov r11, qword ptr [rbp - 0xe0]
    r11 = v12155;

    // 0x1424795a9: lea rcx, [rdi + r11]
    rcx = v17517;

    // 0x1424795bb: imul r9, r8
    r9 = t326;

    // 0x1424795bf: add r11, rdi
    r11 = v17517;

    // 0x1424795c2: add r9, rdi
    r9 = t327;

    // 0x1424795c5: imul rcx, r12
    rcx = v17527;

    // 0x1424795c9: add rsi, rcx
    rsi = t328;

    // 0x1424795cc: sub r11, rcx
    r11 = t329;

    // 0x1424795cf: sub r9, rcx
    r9 = t330;

    // 0x1424795d2: imul r11, rbx
    r11 = v17567;

    // 0x1424795d6: add rsi, r11
    rsi = t331;

    // 0x1424795d9: sub r9, r11
    r9 = t332;

    // 0x1424795dc: mov r11, qword ptr [rbp - 0xb8]
    r11 = v16314;

    // 0x1424795e7: add r9, rsi
    r9 = v17587;

    // 0x1424795fb: mov rsi, qword ptr [rbp - 0x20]
    rsi = v14967;

    // 0x142479602: imul rcx, qword ptr [rbp - 0x48]
    rcx = v17632;

    // 0x14247960a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v15036;

    // 0x142479623: add rsi, rcx
    rsi = v17644;

    // 0x142479626: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v15596;

    // 0x142479642: add rcx, rsi
    rcx = v17676;

    // 0x142479645: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v15707;

    // 0x14247965c: imul rsi, rbx
    rsi = v17728;

    // 0x142479660: mov rdi, qword ptr [rbp - 0x58]
    rdi = v16224;

    // 0x14247966a: mov r8, rdi
    r8 = v17750;

    // 0x142479695: add rsi, rdi
    rsi = v17792;

    // 0x1424796a9: add rcx, rdx
    rcx = v17819;

    // 0x1424796ac: imul rcx, r14
    rcx = v17821;

    // 0x1424796c0: imul rsi, r12
    rsi = v17843;

    // 0x1424796d4: imul rdi, qword ptr [rbp - 0x28]
    rdi = v17865;

    // 0x1424796d9: add rax, qword ptr [rbp - 0x168]
    rax = v9235;

    // 0x1424796fa: mov r12, r10
    r12 = v17034;

    // 0x142479704: pop rbp
    rbp = v8172;

    // 0x1418796a0: mov rbp, rsp
    rbp = v17942;

    // 0x1418796a3: sub rsp, 0x288
    rsp = 0x7fff001feba8;

    // 0x1418796aa: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1418796b6: mov rbx, qword ptr [r12 + 0x198]
    rbx = v17800;

    // 0x141879704: mov r8, rsi
    r8 = v18005;

    // 0x141879715: mov rsi, rdx
    rsi = v18060;

    // 0x141879718: mov r15, rdx
    r15 = v18060;

    // 0x14187972b: imul rdx, rax
    rdx = v18076;

    // 0x141879743: mov rsi, r15
    rsi = v18064;

    // 0x141879756: imul r9, rax
    r9 = v18128;

    // 0x14187976a: mov rsi, r15
    rsi = v18064;

    // 0x14187977d: imul r10, rax
    r10 = v18169;

    // 0x141879791: mov rsi, r15
    rsi = v18064;

    // 0x1418797a4: imul r11, rax
    r11 = v18210;

    // 0x1418797b5: mov rax, rbx
    rax = v17977;

    // 0x1418797e0: mov rsi, rax
    rsi = v18232;

    // 0x1418797e7: mov rax, r14
    rax = v17964;

    // 0x1418797ed: mov r13, r15
    r13 = v18064;

    // 0x1418797f7: sub rcx, rbx
    rcx = v18319;

    // 0x14187984c: mov rax, qword ptr [r12 + 0x150]
    rax = v7748;

    // 0x141879854: add rax, rcx
    rax = t333;

    // 0x14187985e: add rbx, r13
    rbx = v18306;

    // 0x141879869: mov rax, r12
    rax = v17927;

    // 0x14187986c: mov r12, qword ptr [r12 + 0x30]
    r12 = v16756;

    // 0x141879876: mov esi, r12d
    rsi = t334;

    // 0x141879879: and esi, ecx
    rsi = t335;

    // 0x14187987b: lea r13d, [r12 + 0x1c]
    r13 = t336;

    // 0x141879880: and r13d, ecx
    r13 = t337;

    // 0x141879883: mov rdi, r12
    rdi = v18452;

    // 0x141879886: shr rdi, 0x1d
    rdi = t338;

    // 0x14187988a: mov r8d, edi
    r8 = t339;

    // 0x14187988d: and r8d, ecx
    r8 = t340;

    // 0x141879893: adc edi, 0
    rdi = t341;

    // 0x141879896: and ecx, edi
    rcx = t342;

    // 0x141879898: shl rdi, 0x1d
    rdi = t343;

    // 0x14187989c: or r13, rdi
    r13 = t344;

    // 0x14187989f: shr r12, 0x3a
    r12 = t345;

    // 0x1418798ad: mov rcx, qword ptr [rax]
    rcx = v17036;

    // 0x1418798b7: mov rcx, qword ptr [rax + 8]
    rcx = v17049;

    // 0x1418798bf: mov rcx, qword ptr [rax + 0x48]
    rcx = v7255;

    // 0x1418798ca: mov rcx, qword ptr [rax + 0x50]
    rcx = v7286;

    // 0x1418798d5: mov rcx, qword ptr [rax + 0x88]
    rcx = v7319;

    // 0x1418798e0: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x1418798ee: mov rcx, qword ptr [rax + 0xe8]
    rcx = v7442;

    // 0x1418798f9: mov rcx, qword ptr [rax + 0xf0]
    rcx = v16822;

    // 0x141879907: mov rcx, qword ptr [rax + 0xf8]
    rcx = v7612;

    // 0x141879915: mov rcx, qword ptr [rax + 0x120]
    rcx = v16869;

    // 0x141879923: mov rcx, qword ptr [rax + 0x128]
    rcx = v17209;

    // 0x141879931: mov rcx, qword ptr [rax + 0x158]
    rcx = v7781;

    // 0x14187993f: mov rcx, qword ptr [rax + 0x170]
    rcx = v17609;

    // 0x141879997: adc r12b, 0
    r12 = t346;

    // 0x1418799a5: and rdx, r13
    rdx = t347;

    // 0x1418799a8: movzx ecx, r12b
    rcx = t348;

    // 0x1418799ac: shl rcx, 0x3a
    rcx = t349;

    // 0x1418799b0: or rdx, rcx
    rdx = t350;

    // 0x1418799be: sub rdx, rsi
    rdx = t351;

    // 0x1418799c5: mov rcx, rdx
    rcx = v18831;

    // 0x1418799c8: sub rcx, r14
    rcx = v18850;

    // 0x1418799cb: lea rdx, [r14 + rsi]
    rdx = v18818;

    // 0x1418799e8: mov r13, qword ptr [rbp - 0x78]
    r13 = v18232;

    // 0x1418799ef: mov r11, qword ptr [rbp - 0x48]
    r11 = v17964;

    // 0x1418799f6: mov rdx, rsi
    rdx = v18892;

    // 0x1418799f9: mov r10, rsi
    r10 = v18892;

    // 0x141879a36: mov r14, qword ptr [rbp - 0x40]
    r14 = v18058;

    // 0x141879a3a: imul rsi, r14
    rsi = v18914;

    // 0x141879a4f: mov r8, r10
    r8 = v18902;

    // 0x141879a56: mov rdx, r10
    rdx = v18902;

    // 0x141879a69: imul rsi, r14
    rsi = v19010;

    // 0x141879a9c: mov rcx, r8
    rcx = v18985;

    // 0x141879aaf: imul rdx, r14
    rdx = v19085;

    // 0x141879abb: mov rsi, rdi
    rsi = v18749;

    // 0x141879ac2: mov r11, rax
    r11 = v18753;

    // 0x141879adb: mov rax, rsi
    rax = v19115;

    // 0x141879b7b: mov rbx, qword ptr [rbp - 8]
    rbx = v18902;

    // 0x141879b7f: mov rcx, rbx
    rcx = v19404;

    // 0x141879b92: imul rdx, qword ptr [rbp - 0x40]
    rdx = v19418;

    // 0x141879bad: mov rax, r9
    rax = v18932;

    // 0x141879bb9: mov rdx, qword ptr [rbp - 0x70]
    rdx = v18757;

    // 0x141879bc2: mov r9, rdx
    r9 = v19478;

    // 0x141879bcf: mov r11, rax
    r11 = v19472;

    // 0x141879c6b: imul rdx, qword ptr [rbp - 0x40]
    rdx = v19732;

    // 0x141879c77: mov r9, qword ptr [rbp - 0x88]
    r9 = v18770;

    // 0x141879c81: mov rax, qword ptr [rbp - 0x38]
    rax = v18734;

    // 0x141879c8b: mov rdi, rax
    rdi = v19764;

    // 0x141879d6a: mov rsi, qword ptr [rbp - 0x30]
    rsi = v18831;

    // 0x141879d6e: sub rsi, rcx
    rsi = v20106;

    // 0x141879d71: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v18866;

    // 0x141879da5: mov rsi, rdi
    rsi = v20116;

    // 0x141879dd2: mov rdx, rdi
    rdx = v20116;

    // 0x141879dd8: mov rcx, r9
    rcx = v19760;

    // 0x141879de2: mov rdi, r9
    rdi = v19760;

    // 0x141879e0f: mov r9, rdx
    r9 = v20264;

    // 0x141879e1d: mov rcx, rdi
    rcx = v20279;

    // 0x141879e95: mov rcx, qword ptr [rbp - 0x108]
    rcx = v20164;

    // 0x141879ed7: mov r9, qword ptr [rbp - 0x18]
    r9 = v18005;

    // 0x141879edf: mov rax, qword ptr [rbp - 0x40]
    rax = v20308;

    // 0x141879eea: mov rcx, qword ptr [rbp - 0x10]
    rcx = v18818;

    // 0x141879eee: mov rdx, qword ptr [rbp - 0x30]
    rdx = v20171;

    // 0x141879eff: mov r8, qword ptr [rbp - 0x78]
    r8 = v18232;

    // 0x141879f2f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v18298;

    // 0x141879f53: imul rdx, rax
    rdx = v20822;

    // 0x141879f67: mov r10, qword ptr [rbp - 0x80]
    r10 = v18024;

    // 0x141879f6f: add rcx, rdx
    rcx = v20847;

    // 0x141879fad: add rsi, rdi
    rsi = v20929;

    // 0x141879fd3: mov rax, qword ptr [rbp - 8]
    rax = v18902;

    // 0x141879fd7: mov rdx, rax
    rdx = v20983;

    // 0x141879fef: mov r13, r10
    r13 = v20869;

    // 0x141879ffa: mov r11, qword ptr [rbp - 0x48]
    r11 = v17964;

    // 0x14187a001: add rcx, rsi
    rcx = v21024;

    // 0x14187a00e: mov rsi, qword ptr [rbp - 0x148]
    rsi = v18394;

    // 0x14187a015: add rsi, qword ptr [rdx + rcx]
    rsi = v21042;

    // 0x14187a02d: mov rcx, rax
    rcx = v20983;

    // 0x14187a047: add rdi, rdx
    rdi = v21096;

    // 0x14187a057: mov rcx, rax
    rcx = v20983;

    // 0x14187a071: add r9, rdx
    r9 = v21145;

    // 0x14187a081: mov rcx, rax
    rcx = v20983;

    // 0x14187a09b: add rbx, rdx
    rbx = v21194;

    // 0x14187a0ab: mov rcx, rax
    rcx = v20983;

    // 0x14187a0c5: add r14, rdx
    r14 = v21243;

    // 0x14187a0d5: mov rcx, rax
    rcx = v20983;

    // 0x14187a0ef: add r15, rdx
    r15 = v21292;

    // 0x14187a0ff: mov rcx, rax
    rcx = v20983;

    // 0x14187a119: add r12, rdx
    r12 = v21341;

    // 0x14187a14a: imul rdx, qword ptr [rbp - 0x30]
    rdx = v21396;

    // 0x14187a14f: mov rcx, rax
    rcx = v20983;

    // 0x14187a16b: mov r12, r10
    r12 = v21444;

    // 0x14187a178: mov rax, qword ptr [rbp - 0x110]
    rax = v18602;

    // 0x14187a17f: mov r10, rax
    r10 = v21456;

    // 0x14187a182: xor r10, r8
    r10 = t352;

    // 0x14187a185: imul r10, r8
    r10 = t353;

    // 0x14187a189: mov rcx, r10
    rcx = v21467;

    // 0x14187a18c: shr rcx, 0x3c
    rcx = t354;

    // 0x14187a190: mov rdx, r10
    rdx = v21467;

    // 0x14187a193: shr rdx, 0x20
    rdx = t355;

    // 0x14187a197: shr rdx, cl
    rdx = t356;

    // 0x14187a19e: add r12, rsi
    r12 = v21452;

    // 0x14187a1a8: xor rdx, r10
    rdx = t357;

    // 0x14187a1ab: imul rdx, r8
    rdx = t358;

    // 0x14187a1b9: mov r8, rax
    r8 = v21456;

    // 0x14187a1bc: xor r8, rsi
    r8 = t359;

    // 0x14187a1bf: imul r8, rsi
    r8 = t360;

    // 0x14187a1c3: mov rcx, r8
    rcx = v21541;

    // 0x14187a1c6: shr rcx, 0x3c
    rcx = t361;

    // 0x14187a1ca: mov r13, r8
    r13 = v21541;

    // 0x14187a1cd: shr r13, 0x20
    r13 = t362;

    // 0x14187a1d1: shr r13, cl
    r13 = t363;

    // 0x14187a1de: mov r11, rax
    r11 = v21456;

    // 0x14187a1e1: xor r11, r10
    r11 = t364;

    // 0x14187a1e4: imul r11, r10
    r11 = t365;

    // 0x14187a1e8: mov rcx, r11
    rcx = v21581;

    // 0x14187a1eb: shr rcx, 0x3c
    rcx = t366;

    // 0x14187a1ef: mov r12, r11
    r12 = v21581;

    // 0x14187a1f2: shr r12, 0x20
    r12 = t367;

    // 0x14187a1f6: shr r12, cl
    r12 = t368;

    // 0x14187a1f9: xor r13, r8
    r13 = t369;

    // 0x14187a1fc: imul r13, rsi
    r13 = t370;

    // 0x14187a200: xor r12, r11
    r12 = t371;

    // 0x14187a203: imul r12, r10
    r12 = t372;

    // 0x14187a207: xor r13, rdx
    r13 = t373;

    // 0x14187a21b: add r11, r13
    r11 = t374;

    // 0x14187a21e: xor r12, rdx
    r12 = t375;

    // 0x14187a22d: xor r8, r12
    r8 = t376;

    // 0x14187a230: setne cl
    rcx = t377;

    // 0x14187a241: mov r10, rax
    r10 = v21456;

    // 0x14187a244: xor r10, rsi
    r10 = t378;

    // 0x14187a247: imul r10, rsi
    r10 = t379;

    // 0x14187a24b: mov rcx, r10
    rcx = v21707;

    // 0x14187a24e: shr rcx, 0x3c
    rcx = t380;

    // 0x14187a252: mov r12, r10
    r12 = v21707;

    // 0x14187a255: shr r12, 0x20
    r12 = t381;

    // 0x14187a259: shr r12, cl
    r12 = t382;

    // 0x14187a25c: xor r12, r10
    r12 = t383;

    // 0x14187a25f: imul r12, rsi
    r12 = t384;

    // 0x14187a263: xor r12, rdx
    r12 = t385;

    // 0x14187a272: xor rcx, r12
    rcx = t386;

    // 0x14187a275: setne sil
    rsi = t387;

    // 0x14187a282: or rcx, r8
    rcx = t388;

    // 0x14187a285: sete sil
    rsi = t389;

    // 0x14187a293: xor rax, r8
    rax = t390;

    // 0x14187a296: imul rax, r8
    rax = t391;

    // 0x14187a29a: mov rcx, rax
    rcx = v21808;

    // 0x14187a29d: shr rcx, 0x3c
    rcx = t392;

    // 0x14187a2a1: mov r12, rax
    r12 = v21808;

    // 0x14187a2a4: shr r12, 0x20
    r12 = t393;

    // 0x14187a2a8: shr r12, cl
    r12 = t394;

    // 0x14187a2ab: xor r12, rax
    r12 = t395;

    // 0x14187a2ae: imul r12, r8
    r12 = t396;

    // 0x14187a2b2: xor r12, rdx
    r12 = t397;

    // 0x14187a326: setne al
    rax = t398;

    // 0x14187a332: sete cl
    rcx = t399;

    // 0x14187a335: and ecx, esi
    rcx = t400;

    // 0x14187a337: mov r9, rcx
    r9 = v21954;

    // 0x14187a34b: mov rsi, r10
    rsi = v21934;

    // 0x14187a34e: xor rsi, rdx
    rsi = v21974;

    // 0x14187a355: mov rcx, rsi
    rcx = v21985;

    // 0x14187a35c: mov r14, rsi
    r14 = v21985;

    // 0x14187a373: mov r8, r10
    r8 = v21934;

    // 0x14187a376: xor r8, rdi
    r8 = v22021;

    // 0x14187a37d: mov rcx, r8
    rcx = v22032;

    // 0x14187a384: mov rsi, r8
    rsi = v22032;

    // 0x14187a3a6: mov rdi, r10
    rdi = v21934;

    // 0x14187a3a9: xor rdi, rdx
    rdi = v22083;

    // 0x14187a3b0: mov rcx, rdi
    rcx = v22094;

    // 0x14187a3b7: mov r8, rdi
    r8 = v22094;

    // 0x14187a3be: shr r8, cl
    r8 = v22109;

    // 0x14187a3ce: mov rsi, rax
    rsi = v22125;

    // 0x14187a3f6: imul r11, r9
    r11 = t401;

    // 0x14187a3fa: mov rbx, qword ptr [rbp - 0x78]
    rbx = v18232;

    // 0x14187a400: mov rax, qword ptr [rbp - 0x30]
    rax = v20788;

    // 0x14187a417: sub r15, r11
    r15 = t402;

    // 0x14187a41a: imul r15, rcx
    r15 = v22213;

    // 0x14187a41e: mov rcx, rsi
    rcx = v22132;

    // 0x14187a431: mov rdi, r10
    rdi = v21934;

    // 0x14187a43b: xor rdi, rsi
    rdi = v22236;

    // 0x14187a442: mov rcx, rdi
    rcx = v22258;

    // 0x14187a449: mov r8, rdi
    r8 = v22258;

    // 0x14187a478: mov rdi, rcx
    rdi = v22339;

    // 0x14187a485: mov rsi, r10
    rsi = v21934;

    // 0x14187a488: xor rsi, rdx
    rsi = v22343;

    // 0x14187a48f: mov rcx, rsi
    rcx = v22354;

    // 0x14187a496: mov r8, rsi
    r8 = v22354;

    // 0x14187a4ba: add r15, r11
    r15 = t403;

    // 0x14187a4bd: mov rax, r8
    rax = v22414;

    // 0x14187a4c0: sub rax, r15
    rax = t404;

    // 0x14187a4cd: add r10, rax
    r10 = t405;

    // 0x14187a4d4: add r10, r15
    r10 = v22432;

    // 0x14187a4e1: mov rsi, qword ptr [rbp - 0x70]
    rsi = v18757;

    // 0x14187a4e5: mov r8, rsi
    r8 = v22474;

    // 0x14187a4ef: mov rcx, r8
    rcx = v22485;

    // 0x14187a4f6: mov rax, r8
    rax = v22485;

    // 0x14187a50a: mov r15, rsi
    r15 = v22474;

    // 0x14187a514: mov rcx, r15
    rcx = v22525;

    // 0x14187a51b: mov r14, r15
    r14 = v22525;

    // 0x14187a54d: mov rdi, rsi
    rdi = v22474;

    // 0x14187a550: mov r8, rsi
    r8 = v22474;

    // 0x14187a55a: mov rcx, r8
    rcx = v22605;

    // 0x14187a561: mov r11, r8
    r11 = v22605;

    // 0x14187a568: shr r11, cl
    r11 = v22620;

    // 0x14187a582: mov r9, qword ptr [rbp - 0x80]
    r9 = v18024;

    // 0x14187a589: mov rsi, rbx
    rsi = v22187;

    // 0x14187a599: sub r11, r10
    r11 = t406;

    // 0x14187a5ba: mov r8, rdi
    r8 = v22594;

    // 0x14187a5c4: mov rcx, r8
    rcx = v22721;

    // 0x14187a5cb: mov r15, r8
    r15 = v22721;

    // 0x14187a5fc: mov r8, rcx
    r8 = v22791;

    // 0x14187a60d: mov rdx, rdi
    rdx = v22594;

    // 0x14187a617: mov rcx, rdx
    rcx = v22822;

    // 0x14187a61e: mov rdi, rdx
    rdi = v22822;

    // 0x14187a639: mov rdx, rdi
    rdx = v22862;

    // 0x14187a63c: sub rdx, r10
    rdx = t407;

    // 0x14187a63f: sub rdx, r11
    rdx = v22882;

    // 0x14187a65e: mov r12, r9
    r12 = v22900;

    // 0x14187a661: xor r12, r15
    r12 = v22904;

    // 0x14187a668: mov rcx, r12
    rcx = v22915;

    // 0x14187a66f: mov rax, r12
    rax = v22915;

    // 0x14187a683: add r14, rdx
    r14 = t408;

    // 0x14187a697: mov r15, r9
    r15 = v22900;

    // 0x14187a69a: xor r15, rdx
    r15 = v22965;

    // 0x14187a6a1: mov rcx, r15
    rcx = v22976;

    // 0x14187a6a8: mov r13, r15
    r13 = v22976;

    // 0x14187a6b5: imul r13, rdx
    r13 = 0x180543d87128ff98;

    // 0x14187a6b9: imul r14, r8
    r14 = 0x0;

    // 0x14187a6bf: mov rsi, qword ptr [rbp - 0x18]
    rsi = v18005;

    // 0x14187a6ca: add r15, r10
    r15 = v22464;

    // 0x14187a6d7: sub r12, r15
    r12 = t409;

    // 0x14187a6dd: imul r12, rbx
    r12 = 0x0;

    // 0x14187a709: mov rsi, r9
    rsi = v22900;

    // 0x14187a70c: xor rsi, rax
    rsi = v23101;

    // 0x14187a713: mov rcx, rsi
    rcx = v23112;

    // 0x14187a71a: mov r8, rsi
    r8 = v23112;

    // 0x14187a721: shr r8, cl
    r8 = v23127;

    // 0x14187a74a: mov rdi, r9
    rdi = v22900;

    // 0x14187a74d: xor rdi, rsi
    rdi = v23178;

    // 0x14187a754: mov rcx, rdi
    rcx = v23189;

    // 0x14187a75b: mov r8, rdi
    r8 = v23189;

    // 0x14187a788: mov rdx, rcx
    rdx = v23257;

    // 0x14187a795: xor r9, rax
    r9 = v23266;

    // 0x14187a79c: mov rcx, r9
    rcx = v23275;

    // 0x14187a7a3: mov rsi, r9
    rsi = v23275;

    // 0x14187a7be: mov rax, rsi
    rax = v23315;

    // 0x14187a7c1: sub rax, r10
    rax = t410;

    // 0x14187a7c4: sub rax, r11
    rax = v23335;

    // 0x14187a7c7: sub rax, r14
    rax = v23343;

    // 0x14187a7ca: sub rax, r12
    rax = v23351;

    // 0x14187a7d7: add rcx, rax
    rcx = t411;

    // 0x14187a7da: add r15, qword ptr [rbp - 0x150]
    r15 = t412;

    // 0x14187a7e1: add r15, r12
    r15 = v23377;

    // 0x14187a7ee: add rax, r15
    rax = t413;

    // 0x14187a7fc: add rax, rcx
    rax = v23395;

    // 0x14187a806: mov rax, rdx
    rax = v23264;

    // 0x14187a809: or rax, rbx
    rax = v23051;

    // 0x14187a816: mov rcx, qword ptr [rbp - 0x58]
    rcx = v18576;

    // 0x14187a81a: imul rdx, rcx
    rdx = t414;

    // 0x14187a822: add rdx, rcx
    rdx = v23448;

    // 0x14187a82c: mov r10, qword ptr [rbp - 0xb8]
    r10 = v22321;

    // 0x14187a83a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v18232;

    // 0x14187a840: mov rsi, qword ptr [rbp - 0x140]
    rsi = v18589;

    // 0x14187a847: mov r11, qword ptr [rbp - 0xf0]
    r11 = v21919;

    // 0x14187a84e: sub rsi, r11
    rsi = v23490;

    // 0x14187a851: mov rdi, qword ptr [rbp - 0x48]
    rdi = v22791;

    // 0x14187a855: or rdi, qword ptr [rbp - 0x188]
    rdi = v22684;

    // 0x14187a85c: mov rdx, rdi
    rdx = v23504;

    // 0x14187a85f: mov r8, rdi
    r8 = v23504;

    // 0x14187a869: or rdx, rax
    rdx = v23439;

    // 0x14187a86c: mov rdi, rdx
    rdi = v23526;

    // 0x14187a88e: mov r10, qword ptr [rbp - 0x28]
    r10 = v21349;

    // 0x14187a89c: and bl, cl
    rbx = 0x0;

    // 0x14187a8a2: or r9, rdi
    r9 = v23533;

    // 0x14187a8ac: mov rcx, rsi
    rcx = v23494;

    // 0x14187a8b3: add rcx, r11
    rcx = v23492;

    // 0x14187a8bd: mov rcx, qword ptr [rbp - 0x110]
    rcx = v18602;

    // 0x14187a8c4: sub rcx, rdx
    rcx = v23629;

    // 0x14187a8cb: add rcx, rdx
    rcx = v23566;

    // 0x14187a8d5: mov rcx, qword ptr [rbp - 0x60]
    rcx = v18615;

    // 0x14187a8d9: mov rsi, qword ptr [rbp - 0x100]
    rsi = v21904;

    // 0x14187a8e0: sub rsi, rcx
    rsi = t415;

    // 0x14187a8e3: mov rdx, qword ptr [rbp - 0x30]
    rdx = v22385;

    // 0x14187a8e7: or rdx, qword ptr [rbp - 0x190]
    rdx = v22193;

    // 0x14187a8ee: imul rsi, rdx
    rsi = v23666;

    // 0x14187a8f2: mov rdi, rdx
    rdi = v23676;

    // 0x14187a906: imul rdx, rcx
    rdx = t416;

    // 0x14187a90a: sub rdx, rsi
    rdx = t417;

    // 0x14187a911: add rdx, rsi
    rdx = v23683;

    // 0x14187a914: add rcx, rdx
    rcx = t418;

    // 0x14187a917: neg rdx
    rdx = t419;

    // 0x14187a91e: add rdx, rcx
    rdx = v23726;

    // 0x14187a932: mov rcx, qword ptr [rbp - 0x68]
    rcx = v18641;

    // 0x14187a936: imul rdx, rcx
    rdx = t420;

    // 0x14187a93e: add rdx, rcx
    rdx = v23767;

    // 0x14187a948: mov rax, qword ptr [rbp - 0xf8]
    rax = v21770;

    // 0x14187a94f: or rax, qword ptr [rbp - 8]
    rax = t421;

    // 0x14187a953: mov rsi, qword ptr [rbp - 0x40]
    rsi = v21936;

    // 0x14187a957: or rsi, rax
    rsi = t422;

    // 0x14187a96c: mov rdx, qword ptr [rbp - 0x118]
    rdx = v18654;

    // 0x14187a977: or rdi, rsi
    rdi = t423;

    // 0x14187a97e: movabs r8, 0x325c15f091e19177
    r8 = 0x325c15f091e19177;

    // 0x14187a990: add rdx, rcx
    rdx = v23831;

    // 0x14187a99a: imul rdi, rax
    rdi = 0x0;

    // 0x14187a9a5: mov rdx, qword ptr [rbp - 0x90]
    rdx = v18753;

    // 0x14187a9ae: mov rax, qword ptr [rbp - 0x38]
    rax = v18734;

    // 0x14187a9b4: mov rsi, rcx
    rsi = v23894;

    // 0x14187a9bb: add edx, eax
    rdx = 0x5c538dde;

    // 0x14187a9bd: mov r15, qword ptr [rbp - 0xd8]
    r15 = v19115;

    // 0x14187a9c4: lea ecx, [rdx + r15]
    rcx = 0x8a7d54cd;

    // 0x1403b659c: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x65;
    *(uint64_t*)0x7fff001fee38 = 0x1403b65a1;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t424;
    *(uint8_t*)0x7fff001fee4e = t425;
    *(uint8_t*)0x7fff001fee4d = t426;
    *(uint8_t*)0x7fff001fee4c = t427;
    *(uint8_t*)0x7fff001fee4b = t428;
    *(uint8_t*)0x7fff001fee4a = t429;
    *(uint8_t*)0x7fff001fee49 = t430;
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
    *(uint8_t*)0x7fff001fee77 = t431;
    *(uint8_t*)0x7fff001fee76 = t432;
    *(uint8_t*)0x7fff001fee75 = t433;
    *(uint8_t*)0x7fff001fee74 = t434;
    *(uint8_t*)0x7fff001fee73 = t435;
    *(uint8_t*)0x7fff001fee72 = t436;
    *(uint8_t*)0x7fff001fee71 = t437;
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
    *(uint8_t*)0x7fff001fee97 = t438;
    *(uint8_t*)0x7fff001fee96 = t439;
    *(uint8_t*)0x7fff001fee95 = t440;
    *(uint8_t*)0x7fff001fee94 = t441;
    *(uint8_t*)0x7fff001fee93 = t442;
    *(uint8_t*)0x7fff001fee92 = t443;
    *(uint8_t*)0x7fff001fee91 = t444;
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
    *(uint8_t*)0x7fff001feecf = t445;
    *(uint8_t*)0x7fff001feece = t446;
    *(uint8_t*)0x7fff001feecd = t447;
    *(uint8_t*)0x7fff001feecc = t448;
    *(uint8_t*)0x7fff001feecb = t449;
    *(uint8_t*)0x7fff001feeca = t450;
    *(uint8_t*)0x7fff001feec9 = t451;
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
    *(uint8_t*)0x7fff001fee27 = t452;
    *(uint8_t*)0x7fff001fee26 = t453;
    *(uint8_t*)0x7fff001fee25 = t454;
    *(uint8_t*)0x7fff001fee24 = t455;
    *(uint8_t*)0x7fff001fee23 = t456;
    *(uint8_t*)0x7fff001fee22 = t457;
    *(uint8_t*)0x7fff001fee21 = t458;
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
    *(uint8_t*)0x7fff001fef2f = t459;
    *(uint8_t*)0x7fff001fef2e = t460;
    *(uint8_t*)0x7fff001fef2d = t461;
    *(uint8_t*)0x7fff001fef2c = t462;
    *(uint8_t*)0x7fff001fef2b = t463;
    *(uint8_t*)0x7fff001fef2a = t464;
    *(uint8_t*)0x7fff001fef29 = t465;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t466;
    *(uint8_t*)0x7fff001fef3e = t467;
    *(uint8_t*)0x7fff001fef3d = t468;
    *(uint8_t*)0x7fff001fef3c = t469;
    *(uint8_t*)0x7fff001fef3b = t470;
    *(uint8_t*)0x7fff001fef3a = t471;
    *(uint8_t*)0x7fff001fef39 = t472;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t473;
    *(uint8_t*)0x7fff001fef46 = t474;
    *(uint8_t*)0x7fff001fef45 = t475;
    *(uint8_t*)0x7fff001fef44 = t476;
    *(uint8_t*)0x7fff001fef43 = t477;
    *(uint8_t*)0x7fff001fef42 = t478;
    *(uint8_t*)0x7fff001fef41 = t479;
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
    *(uint8_t*)0x7fff001fef67 = t480;
    *(uint8_t*)0x7fff001fef66 = t481;
    *(uint8_t*)0x7fff001fef65 = t482;
    *(uint8_t*)0x7fff001fef64 = t483;
    *(uint8_t*)0x7fff001fef63 = t484;
    *(uint8_t*)0x7fff001fef62 = t485;
    *(uint8_t*)0x7fff001fef61 = t486;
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
    *(uint8_t*)0x7fff001fef97 = t487;
    *(uint8_t*)0x7fff001fef96 = t488;
    *(uint8_t*)0x7fff001fef95 = t489;
    *(uint8_t*)0x7fff001fef94 = t490;
    *(uint8_t*)0x7fff001fef93 = t491;
    *(uint8_t*)0x7fff001fef92 = t492;
    *(uint8_t*)0x7fff001fef91 = t493;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t494;
    *(uint8_t*)0x7fff001fef9e = t495;
    *(uint8_t*)0x7fff001fef9d = t496;
    *(uint8_t*)0x7fff001fef9c = t497;
    *(uint8_t*)0x7fff001fef9b = t498;
    *(uint8_t*)0x7fff001fef9a = t499;
    *(uint8_t*)0x7fff001fef99 = t500;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t501;
    *(uint8_t*)0x7fff001fefb6 = t502;
    *(uint8_t*)0x7fff001fefb5 = t503;
    *(uint8_t*)0x7fff001fefb4 = t504;
    *(uint8_t*)0x7fff001fefb3 = t505;
    *(uint8_t*)0x7fff001fefb2 = t506;
    *(uint8_t*)0x7fff001fefb1 = t507;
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

    // 0x1403b65ab: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14127e740: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14127e751: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1423cd03f: push rbp
    *(uint8_t*)0x7fff001fee37 = t480;
    *(uint8_t*)0x7fff001fee36 = t481;
    *(uint8_t*)0x7fff001fee35 = t482;
    *(uint8_t*)0x7fff001fee34 = t483;
    *(uint8_t*)0x7fff001fee33 = t484;
    *(uint8_t*)0x7fff001fee32 = t485;
    *(uint8_t*)0x7fff001fee31 = t486;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1423cd073: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xed37f45f653e738e;

    // 0x1423cd07c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2822;

    // 0x1423cd088: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t508;
    *(uint8_t*)0x7fff001fed8e = t509;
    *(uint8_t*)0x7fff001fed8d = t510;
    *(uint8_t*)0x7fff001fed8c = t511;
    *(uint8_t*)0x7fff001fed8b = t512;
    *(uint8_t*)0x7fff001fed8a = t513;
    *(uint8_t*)0x7fff001fed89 = t514;
    *(uint64_t*)0x7fff001fed88 = v2837;

    // 0x1423cd0c0: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x1423cd0e1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb11935cf7caab961;

    // 0x1423cd0f4: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb11935cf7caab962;

    // 0x1423cd0fa: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2961;

    // 0x1423cd1a6: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t515;
    *(uint8_t*)0x7fff001fedc6 = t516;
    *(uint8_t*)0x7fff001fedc5 = t517;
    *(uint8_t*)0x7fff001fedc4 = t518;
    *(uint8_t*)0x7fff001fedc3 = t519;
    *(uint8_t*)0x7fff001fedc2 = t520;
    *(uint8_t*)0x7fff001fedc1 = t521;
    *(uint64_t*)0x7fff001fedc0 = v3080;

    // 0x1423cd1f9: cmp rbx, rcx
    *(bytes<0>*)<sym> = t522;

    // 0x1423cd204: and eax, edi
    *(bytes<0>*)<sym> = t523;

    // 0x1423cd209: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t524;
    *(uint8_t*)0x7fff001fee06 = t525;
    *(uint8_t*)0x7fff001fee05 = t526;
    *(uint8_t*)0x7fff001fee04 = t527;
    *(uint8_t*)0x7fff001fee03 = t528;
    *(uint8_t*)0x7fff001fee02 = t529;
    *(uint8_t*)0x7fff001fee01 = t530;
    *(uint64_t*)0x7fff001fee00 = v3267;

    // 0x1423cd27b: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t531;
    *(uint8_t*)0x7fff001fed86 = t532;
    *(uint8_t*)0x7fff001fed85 = t533;
    *(uint8_t*)0x7fff001fed84 = t534;
    *(uint8_t*)0x7fff001fed83 = t535;
    *(uint8_t*)0x7fff001fed82 = t536;
    *(uint8_t*)0x7fff001fed81 = t537;
    *(uint64_t*)0x7fff001fed80 = v3338;

    // 0x1423cd2a7: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t538;
    *(uint8_t*)0x7fff001fedf6 = t539;
    *(uint8_t*)0x7fff001fedf5 = t540;
    *(uint8_t*)0x7fff001fedf4 = t541;
    *(uint8_t*)0x7fff001fedf3 = t542;
    *(uint8_t*)0x7fff001fedf2 = t543;
    *(uint8_t*)0x7fff001fedf1 = t544;
    *(uint64_t*)0x7fff001fedf0 = v3453;

    // 0x1423cd2b2: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t545;
    *(uint8_t*)0x7fff001fedd6 = t546;
    *(uint8_t*)0x7fff001fedd5 = t547;
    *(uint8_t*)0x7fff001fedd4 = t548;
    *(uint8_t*)0x7fff001fedd3 = t549;
    *(uint8_t*)0x7fff001fedd2 = t550;
    *(uint8_t*)0x7fff001fedd1 = t551;
    *(uint64_t*)0x7fff001fedd0 = v3389;

    // 0x1423cd2c9: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t552;
    *(uint8_t*)0x7fff001fedee = t553;
    *(uint8_t*)0x7fff001feded = t554;
    *(uint8_t*)0x7fff001fedec = t555;
    *(uint8_t*)0x7fff001fedeb = t556;
    *(uint8_t*)0x7fff001fedea = t557;
    *(uint8_t*)0x7fff001fede9 = t558;
    *(uint64_t*)0x7fff001fede8 = v3502;

    // 0x1423cd30f: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v3596;

    // 0x1423cd31d: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t559;
    *(uint8_t*)0x7fff001fed96 = t560;
    *(uint8_t*)0x7fff001fed95 = t561;
    *(uint8_t*)0x7fff001fed94 = t562;
    *(uint8_t*)0x7fff001fed93 = t563;
    *(uint8_t*)0x7fff001fed92 = t564;
    *(uint8_t*)0x7fff001fed91 = t565;
    *(uint64_t*)0x7fff001fed90 = v3609;

    // 0x1423cd339: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t566;
    *(uint8_t*)0x7fff001fecf6 = t567;
    *(uint8_t*)0x7fff001fecf5 = t568;
    *(uint8_t*)0x7fff001fecf4 = t569;
    *(uint8_t*)0x7fff001fecf3 = t570;
    *(uint8_t*)0x7fff001fecf2 = t571;
    *(uint8_t*)0x7fff001fecf1 = t572;
    *(uint64_t*)0x7fff001fecf0 = v3628;

    // 0x1423cd346: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v3649;

    // 0x1423cd359: movzx ecx, cl
    *(bytes<0>*)<sym> = t573;
    *(bytes<0>*)<sym> = t574;

    // 0x1423cd35c: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t575;
    *(uint8_t*)0x7fff001fed06 = t576;
    *(uint8_t*)0x7fff001fed05 = t577;
    *(uint8_t*)0x7fff001fed04 = t578;
    *(uint8_t*)0x7fff001fed03 = t579;
    *(uint8_t*)0x7fff001fed02 = t580;
    *(uint8_t*)0x7fff001fed01 = t581;
    *(uint64_t*)0x7fff001fed00 = v3692;

    // 0x1423cd381: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v3336;

    // 0x1423cd390: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v3739;

    // 0x1423cd39a: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3754;

    // 0x1423cd3a5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t582;
    *(uint8_t*)0x7fff001fee16 = t583;
    *(uint8_t*)0x7fff001fee15 = t584;
    *(uint8_t*)0x7fff001fee14 = t585;
    *(uint8_t*)0x7fff001fee13 = t586;
    *(uint8_t*)0x7fff001fee12 = t587;
    *(uint8_t*)0x7fff001fee11 = t588;
    *(uint64_t*)0x7fff001fee10 = v3767;

    // 0x1423cd3ad: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t589;
    *(uint8_t*)0x7fff001fedb6 = t590;
    *(uint8_t*)0x7fff001fedb5 = t591;
    *(uint8_t*)0x7fff001fedb4 = t592;
    *(uint8_t*)0x7fff001fedb3 = t593;
    *(uint8_t*)0x7fff001fedb2 = t594;
    *(uint8_t*)0x7fff001fedb1 = t595;
    *(uint64_t*)0x7fff001fedb0 = v3780;

    // 0x1423cd3b5: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v3793;

    // 0x1423cd3c0: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t596;
    *(uint8_t*)0x7fff001fed66 = t597;
    *(uint8_t*)0x7fff001fed65 = t598;
    *(uint8_t*)0x7fff001fed64 = t599;
    *(uint8_t*)0x7fff001fed63 = t600;
    *(uint8_t*)0x7fff001fed62 = t601;
    *(uint8_t*)0x7fff001fed61 = t602;
    *(uint64_t*)0x7fff001fed60 = v3806;

    // 0x1423cd3ce: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3819;

    // 0x1423cd3dc: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t603;
    *(uint8_t*)0x7fff001fed16 = t604;
    *(uint8_t*)0x7fff001fed15 = t605;
    *(uint8_t*)0x7fff001fed14 = t606;
    *(uint8_t*)0x7fff001fed13 = t607;
    *(uint8_t*)0x7fff001fed12 = t608;
    *(uint8_t*)0x7fff001fed11 = t609;
    *(uint64_t*)0x7fff001fed10 = v3832;

    // 0x1423cd3f1: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t610;
    *(uint8_t*)0x7fff001fed0e = t611;
    *(uint8_t*)0x7fff001fed0d = t612;
    *(uint8_t*)0x7fff001fed0c = t613;
    *(uint8_t*)0x7fff001fed0b = t614;
    *(uint8_t*)0x7fff001fed0a = t615;
    *(uint8_t*)0x7fff001fed09 = t616;
    *(uint64_t*)0x7fff001fed08 = v3847;

    // 0x1423cd3ff: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t617;
    *(uint8_t*)0x7fff001fed9e = t618;
    *(uint8_t*)0x7fff001fed9d = t619;
    *(uint8_t*)0x7fff001fed9c = t620;
    *(uint8_t*)0x7fff001fed9b = t621;
    *(uint8_t*)0x7fff001fed9a = t622;
    *(uint8_t*)0x7fff001fed99 = t623;
    *(uint64_t*)0x7fff001fed98 = v3860;

    // 0x1423cd40d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t624;
    *(uint8_t*)0x7fff001fedfe = t625;
    *(uint8_t*)0x7fff001fedfd = t626;
    *(uint8_t*)0x7fff001fedfc = t627;
    *(uint8_t*)0x7fff001fedfb = t628;
    *(uint8_t*)0x7fff001fedfa = t629;
    *(uint8_t*)0x7fff001fedf9 = t630;
    *(uint64_t*)0x7fff001fedf8 = v3873;

    // 0x1423cd418: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t631;
    *(uint8_t*)0x7fff001fedbe = t632;
    *(uint8_t*)0x7fff001fedbd = t633;
    *(uint8_t*)0x7fff001fedbc = t634;
    *(uint8_t*)0x7fff001fedbb = t635;
    *(uint8_t*)0x7fff001fedba = t636;
    *(uint8_t*)0x7fff001fedb9 = t637;
    *(uint64_t*)0x7fff001fedb8 = v3886;

    // 0x1423cd426: mov qword ptr [rcx + rdx], r9
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint64_t*)0x7fff001ff0e0 = v2922;

    // 0x1423cd478: mov dword ptr [r9 + rcx], edx
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint8_t*)0x7fff001ff0e8 = 0x0;
    *(uint32_t*)0x7fff001ff0e8 = 0x0;

    // 0x1423cd4a0: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x1423cd5bc: mov byte ptr [rcx + rbx], r12b
    *(uint8_t*)0x7fff001ff0ec = 0x0;

    // 0x1423cd5d4: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423cd7ad: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v4902;

    // 0x1423cd7d3: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v3845;

    // 0x1423cd806: cmp r15, rax
    *(bytes<0>*)<sym> = 0xede9af21a117d01;

    // 0x1423cd816: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5029;

    // 0x1423cd849: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v5100;

    // 0x1423cd867: mov qword ptr [rbp - 0x100], r12
    *(uint64_t*)0x7fff001fed30 = v4397;

    // 0x1423cd92a: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v5360;

    // 0x1423cd97a: mov qword ptr [rcx + rdi], r8
    *(uint64_t*)0x7fff001fece8 = v4658;

    // 0x1423cd998: cmp rbx, rcx
    *(bytes<0>*)<sym> = t638;

    // 0x1423cd9ac: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v5499;

    // 0x1423cd9df: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t639;
    *(uint8_t*)0x7fff001fed2e = t640;
    *(uint8_t*)0x7fff001fed2d = t641;
    *(uint8_t*)0x7fff001fed2c = t642;
    *(uint8_t*)0x7fff001fed2b = t643;
    *(uint8_t*)0x7fff001fed2a = t644;
    *(uint8_t*)0x7fff001fed29 = t645;
    *(uint64_t*)0x7fff001fed28 = v5570;

    // 0x1423cda24: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5653;

    // 0x1423cda30: or qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t646;
    *(uint8_t*)0x7fff001fedee = t647;
    *(uint8_t*)0x7fff001feded = t648;
    *(uint8_t*)0x7fff001fedec = t649;
    *(uint8_t*)0x7fff001fedeb = t650;
    *(uint8_t*)0x7fff001fedea = t651;
    *(uint8_t*)0x7fff001fede9 = t652;
    *(uint64_t*)0x7fff001fede8 = t653;

    // 0x1423cda73: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v5743;

    // 0x1423cda85: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t654;
    *(uint8_t*)0x7fff001fedd6 = t655;
    *(uint8_t*)0x7fff001fedd5 = t656;
    *(uint8_t*)0x7fff001fedd4 = t657;
    *(uint8_t*)0x7fff001fedd3 = t658;
    *(uint8_t*)0x7fff001fedd2 = t659;
    *(uint8_t*)0x7fff001fedd1 = t660;
    *(uint64_t*)0x7fff001fedd0 = v5772;

    // 0x1423cdad5: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t661;
    *(uint8_t*)0x7fff001fedc6 = t662;
    *(uint8_t*)0x7fff001fedc5 = t663;
    *(uint8_t*)0x7fff001fedc4 = t664;
    *(uint8_t*)0x7fff001fedc3 = t665;
    *(uint8_t*)0x7fff001fedc2 = t666;
    *(uint8_t*)0x7fff001fedc1 = t667;
    *(uint64_t*)0x7fff001fedc0 = v5885;

    // 0x1423cdb24: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v6005;

    // 0x1423cdb49: mov eax, r15d
    *(bytes<0>*)<sym> = t668;

    // 0x1423cdb53: and eax, edx
    *(bytes<0>*)<sym> = t669;

    // 0x1423cdb55: add eax, eax
    *(bytes<0>*)<sym> = t670;

    // 0x1423cdb57: lea ecx, [r15 + rdx]
    *(bytes<0>*)<sym> = t671;

    // 0x1423cdb61: sub ecx, eax
    *(bytes<0>*)<sym> = t672;

    // 0x1423cdb71: and esi, eax
    *(bytes<0>*)<sym> = t673;

    // 0x1423cdb7d: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t674;
    *(uint8_t*)0x7fff001fee16 = t675;
    *(uint8_t*)0x7fff001fee15 = t676;
    *(uint8_t*)0x7fff001fee14 = t677;
    *(uint8_t*)0x7fff001fee13 = t678;
    *(uint8_t*)0x7fff001fee12 = t679;
    *(uint8_t*)0x7fff001fee11 = t680;
    *(uint64_t*)0x7fff001fee10 = v6118;

    // 0x1423cdb88: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t681;
    *(uint8_t*)0x7fff001fed4e = t682;
    *(uint8_t*)0x7fff001fed4d = t683;
    *(uint8_t*)0x7fff001fed4c = t684;
    *(uint8_t*)0x7fff001fed4b = t685;
    *(uint8_t*)0x7fff001fed4a = t686;
    *(uint8_t*)0x7fff001fed49 = t687;
    *(uint64_t*)0x7fff001fed48 = v6141;

    // 0x1423cdb95: mov eax, edi
    *(bytes<0>*)<sym> = t688;

    // 0x1423cdb97: and eax, r9d
    *(bytes<0>*)<sym> = t689;

    // 0x1423cdb9a: and r11d, r9d
    *(bytes<0>*)<sym> = t690;

    // 0x1423cdb9d: and ecx, r9d
    *(bytes<0>*)<sym> = t691;

    // 0x1423cdbb1: lea r14d, [r10 + r8]
    *(bytes<0>*)<sym> = t692;

    // 0x1423cdbb5: and r8d, r9d
    *(bytes<0>*)<sym> = t693;

    // 0x1423cdbba: cmp eax, r11d
    *(bytes<0>*)<sym> = t694;

    // 0x1423cdbc3: cmp ecx, r11d
    *(bytes<0>*)<sym> = t695;

    // 0x1423cdbc9: add r14d, edi
    *(bytes<0>*)<sym> = t696;

    // 0x1423cdbcf: and r11d, r9d
    *(bytes<0>*)<sym> = t697;

    // 0x1423cdbd2: sub r14d, esi
    *(bytes<0>*)<sym> = t698;

    // 0x1423cdbd5: sub r14d, ebx
    *(bytes<0>*)<sym> = t699;

    // 0x1423cdbd8: and r9d, r14d
    *(bytes<0>*)<sym> = t700;

    // 0x1423cdbf0: and r12d, eax
    *(bytes<0>*)<sym> = t701;

    // 0x1423cdbfb: cmp r8d, r11d
    *(bytes<0>*)<sym> = t702;

    // 0x1423cdc02: add r10d, edi
    *(bytes<0>*)<sym> = t703;

    // 0x1423cdc05: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t704;

    // 0x1423cdc16: cmp r9d, r11d
    *(bytes<0>*)<sym> = t705;

    // 0x1423cdc1d: add esi, ebx
    *(bytes<0>*)<sym> = t706;

    // 0x1423cdc1f: neg esi
    *(bytes<0>*)<sym> = t707;

    // 0x1423cdc21: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t708;

    // 0x1423cdc4a: movzx eax, r13b
    *(bytes<0>*)<sym> = t709;
    *(bytes<0>*)<sym> = t710;

    // 0x1423cdc9c: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6561;

    // 0x1423cdcdd: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t711;
    *(uint8_t*)0x7fff001fed56 = t712;
    *(uint8_t*)0x7fff001fed55 = t713;
    *(uint8_t*)0x7fff001fed54 = t714;
    *(uint8_t*)0x7fff001fed53 = t715;
    *(uint8_t*)0x7fff001fed52 = t716;
    *(uint8_t*)0x7fff001fed51 = t717;
    *(uint64_t*)0x7fff001fed50 = v6618;

    // 0x1423cdd51: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6729;

    // 0x1423cdd5f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t718;
    *(uint8_t*)0x7fff001fedce = t719;
    *(uint8_t*)0x7fff001fedcd = t720;
    *(uint8_t*)0x7fff001fedcc = t721;
    *(uint8_t*)0x7fff001fedcb = t722;
    *(uint8_t*)0x7fff001fedca = t723;
    *(uint8_t*)0x7fff001fedc9 = t724;
    *(uint64_t*)0x7fff001fedc8 = v6753;

    // 0x1423cdd63: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t725;
    *(uint8_t*)0x7fff001fed46 = t726;
    *(uint8_t*)0x7fff001fed45 = t727;
    *(uint8_t*)0x7fff001fed44 = t728;
    *(uint8_t*)0x7fff001fed43 = t729;
    *(uint8_t*)0x7fff001fed42 = t730;
    *(uint8_t*)0x7fff001fed41 = t731;
    *(uint64_t*)0x7fff001fed40 = v6655;

    // 0x1423cdd74: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6785;

    // 0x1423cdd8c: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v6820;

    // 0x1423cdda1: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v6860;

    // 0x1423cdda9: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v6875;

    // 0x1423cddc1: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v6908;

    // 0x1423cddcc: imul ecx, dword ptr [rbp - 0x98], 0x382674f5
    *(bytes<0>*)<sym> = t732;

    // 0x1423cde3a: mov qword ptr [r10], rdx
    *(uint64_t*)0x7fff001fee40 = v7080;

    // 0x1423cde3d: mov qword ptr [r10 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t733;
    *(uint8_t*)0x7fff001fee4e = t734;
    *(uint8_t*)0x7fff001fee4d = t735;
    *(uint8_t*)0x7fff001fee4c = t736;
    *(uint8_t*)0x7fff001fee4b = t737;
    *(uint8_t*)0x7fff001fee4a = t738;
    *(uint8_t*)0x7fff001fee49 = t739;
    *(uint64_t*)0x7fff001fee48 = v7070;

    // 0x1423cde63: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v7120;

    // 0x1423cde82: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t740;
    *(uint8_t*)0x7fff001fed8e = t741;
    *(uint8_t*)0x7fff001fed8d = t742;
    *(uint8_t*)0x7fff001fed8c = t743;
    *(uint8_t*)0x7fff001fed8b = t744;
    *(uint8_t*)0x7fff001fed8a = t745;
    *(uint8_t*)0x7fff001fed89 = t746;
    *(uint64_t*)0x7fff001fed88 = v7158;

    // 0x1423cde9b: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v7193;

    // 0x1423cdea9: mov qword ptr [r10 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t747;
    *(uint8_t*)0x7fff001fee76 = t748;
    *(uint8_t*)0x7fff001fee75 = t749;
    *(uint8_t*)0x7fff001fee74 = t750;
    *(uint8_t*)0x7fff001fee73 = t751;
    *(uint8_t*)0x7fff001fee72 = t752;
    *(uint8_t*)0x7fff001fee71 = t753;
    *(uint64_t*)0x7fff001fee70 = v7217;

    // 0x1423cdecc: mov qword ptr [r10 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7255;

    // 0x1423cdeec: mov qword ptr [r10 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t754;
    *(uint8_t*)0x7fff001fee96 = t755;
    *(uint8_t*)0x7fff001fee95 = t756;
    *(uint8_t*)0x7fff001fee94 = t757;
    *(uint8_t*)0x7fff001fee93 = t758;
    *(uint8_t*)0x7fff001fee92 = t759;
    *(uint8_t*)0x7fff001fee91 = t760;
    *(uint64_t*)0x7fff001fee90 = v7286;

    // 0x1423cdf1f: mov qword ptr [r10 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t761;
    *(uint8_t*)0x7fff001feece = t762;
    *(uint8_t*)0x7fff001feecd = t763;
    *(uint8_t*)0x7fff001feecc = t764;
    *(uint8_t*)0x7fff001feecb = t765;
    *(uint8_t*)0x7fff001feeca = t766;
    *(uint8_t*)0x7fff001feec9 = t767;
    *(uint64_t*)0x7fff001feec8 = v7319;

    // 0x1423cdf62: mov qword ptr [r10 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t768;
    *(uint8_t*)0x7fff001fef2e = t769;
    *(uint8_t*)0x7fff001fef2d = t770;
    *(uint8_t*)0x7fff001fef2c = t771;
    *(uint8_t*)0x7fff001fef2b = t772;
    *(uint8_t*)0x7fff001fef2a = t773;
    *(uint8_t*)0x7fff001fef29 = t774;
    *(uint64_t*)0x7fff001fef28 = v7442;

    // 0x1423cdfbd: mov qword ptr [r10 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v7542;

    // 0x1423cdfe0: movzx eax, dl
    *(bytes<0>*)<sym> = t775;
    *(bytes<0>*)<sym> = t776;

    // 0x1423cdff1: mov qword ptr [r10 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t777;
    *(uint8_t*)0x7fff001fef3e = t778;
    *(uint8_t*)0x7fff001fef3d = t779;
    *(uint8_t*)0x7fff001fef3c = t780;
    *(uint8_t*)0x7fff001fef3b = t781;
    *(uint8_t*)0x7fff001fef3a = t782;
    *(uint8_t*)0x7fff001fef39 = t783;
    *(uint64_t*)0x7fff001fef38 = v7612;

    // 0x1423ce014: mov qword ptr [r10 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t784;
    *(uint8_t*)0x7fff001fef46 = t785;
    *(uint8_t*)0x7fff001fef45 = t786;
    *(uint8_t*)0x7fff001fef44 = t787;
    *(uint8_t*)0x7fff001fef43 = t788;
    *(uint8_t*)0x7fff001fef42 = t789;
    *(uint8_t*)0x7fff001fef41 = t790;
    *(uint64_t*)0x7fff001fef40 = v7643;

    // 0x1423ce037: mov qword ptr [r10 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t791;
    *(uint8_t*)0x7fff001fef66 = t792;
    *(uint8_t*)0x7fff001fef65 = t793;
    *(uint8_t*)0x7fff001fef64 = t794;
    *(uint8_t*)0x7fff001fef63 = t795;
    *(uint8_t*)0x7fff001fef62 = t796;
    *(uint8_t*)0x7fff001fef61 = t797;
    *(uint64_t*)0x7fff001fef60 = v7674;

    // 0x1423ce045: mov qword ptr [r10 + 0x128], rax
    *(uint64_t*)0x7fff001fef68 = v7693;

    // 0x1423ce078: mov qword ptr [r10 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t798;
    *(uint8_t*)0x7fff001fef96 = t799;
    *(uint8_t*)0x7fff001fef95 = t800;
    *(uint8_t*)0x7fff001fef94 = t801;
    *(uint8_t*)0x7fff001fef93 = t802;
    *(uint8_t*)0x7fff001fef92 = t803;
    *(uint8_t*)0x7fff001fef91 = t804;
    *(uint64_t*)0x7fff001fef90 = v7748;

    // 0x1423ce08e: mov qword ptr [r10 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t805;
    *(uint8_t*)0x7fff001fef9e = t806;
    *(uint8_t*)0x7fff001fef9d = t807;
    *(uint8_t*)0x7fff001fef9c = t808;
    *(uint8_t*)0x7fff001fef9b = t809;
    *(uint8_t*)0x7fff001fef9a = t810;
    *(uint8_t*)0x7fff001fef99 = t811;
    *(uint64_t*)0x7fff001fef98 = v7781;

    // 0x1423ce0c4: mov qword ptr [r10 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t812;
    *(uint8_t*)0x7fff001fefb6 = t813;
    *(uint8_t*)0x7fff001fefb5 = t814;
    *(uint8_t*)0x7fff001fefb4 = t815;
    *(uint8_t*)0x7fff001fefb3 = t816;
    *(uint8_t*)0x7fff001fefb2 = t817;
    *(uint8_t*)0x7fff001fefb1 = t818;
    *(uint64_t*)0x7fff001fefb0 = v7854;

    // 0x1423ce12b: mov qword ptr [r10 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7985;

    // 0x142477965: push rbp
    *(uint8_t*)0x7fff001fee37 = t819;
    *(uint8_t*)0x7fff001fee36 = t820;
    *(uint8_t*)0x7fff001fee35 = t821;
    *(uint8_t*)0x7fff001fee34 = t822;
    *(uint8_t*)0x7fff001fee33 = t823;
    *(uint8_t*)0x7fff001fee32 = t824;
    *(uint8_t*)0x7fff001fee31 = t825;
    *(uint64_t*)0x7fff001fee30 = v8172;

    // 0x142477992: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v8213;

    // 0x1424779a5: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe0494154f143f89;

    // 0x1424779ab: mov qword ptr [rbp - 0x230], rdx
    *(uint64_t*)0x7fff001fec00 = v8243;

    // 0x1424779be: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe0494154f143f8a;

    // 0x1424779c7: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v8273;

    // 0x1424779da: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x5706ead40368c8f0;

    // 0x1424779e0: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8305;

    // 0x1424779f1: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x5706ead40368c8ef;

    // 0x142477a6f: mov qword ptr [rbp - 0x170], rbx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v8395;

    // 0x142477acb: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v8564;

    // 0x142477ad6: mov qword ptr [rbp - 0x1b8], r15
    *(uint8_t*)0x7fff001fec7f = 0x1f;
    *(uint8_t*)0x7fff001fec7e = 0x4c;
    *(uint8_t*)0x7fff001fec7d = 0x9;
    *(uint8_t*)0x7fff001fec7c = 0x85;
    *(uint8_t*)0x7fff001fec7b = 0x5d;
    *(uint8_t*)0x7fff001fec7a = 0xf;
    *(uint8_t*)0x7fff001fec79 = 0x3f;
    *(uint64_t*)0x7fff001fec78 = v8389;

    // 0x142477af5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4da0e019d956b55b;

    // 0x142477afc: mov qword ptr [rbp - 0x210], r8
    *(uint64_t*)0x7fff001fec20 = v8639;

    // 0x142477b1b: mov qword ptr [rbp - 0x208], rdx
    *(uint64_t*)0x7fff001fec28 = v8672;

    // 0x142477b34: mov qword ptr [rbp - 0x200], rdx
    *(uint64_t*)0x7fff001fec30 = v8701;

    // 0x142477b6e: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v8772;

    // 0x142477bb0: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = t826;
    *(uint8_t*)0x7fff001fec56 = t827;
    *(uint8_t*)0x7fff001fec55 = t828;
    *(uint8_t*)0x7fff001fec54 = t829;
    *(uint8_t*)0x7fff001fec53 = t830;
    *(uint8_t*)0x7fff001fec52 = t831;
    *(uint8_t*)0x7fff001fec51 = t832;
    *(uint64_t*)0x7fff001fec50 = v8852;

    // 0x142477bb7: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t833;
    *(uint8_t*)0x7fff001fed46 = t834;
    *(uint8_t*)0x7fff001fed45 = t835;
    *(uint8_t*)0x7fff001fed44 = t836;
    *(uint8_t*)0x7fff001fed43 = t837;
    *(uint8_t*)0x7fff001fed42 = t838;
    *(uint8_t*)0x7fff001fed41 = t839;
    *(uint64_t*)0x7fff001fed40 = v8199;

    // 0x142477bc1: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = t840;
    *(uint8_t*)0x7fff001fec5e = t841;
    *(uint8_t*)0x7fff001fec5d = t842;
    *(uint8_t*)0x7fff001fec5c = t843;
    *(uint8_t*)0x7fff001fec5b = t844;
    *(uint8_t*)0x7fff001fec5a = t845;
    *(uint8_t*)0x7fff001fec59 = t846;
    *(uint64_t*)0x7fff001fec58 = v8876;

    // 0x142477bcc: mov qword ptr [rbp - 0x1d0], r9
    *(uint64_t*)0x7fff001fec60 = v8894;

    // 0x142477be4: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = t847;
    *(uint8_t*)0x7fff001fec46 = t848;
    *(uint8_t*)0x7fff001fec45 = t849;
    *(uint8_t*)0x7fff001fec44 = t850;
    *(uint8_t*)0x7fff001fec43 = t851;
    *(uint8_t*)0x7fff001fec42 = t852;
    *(uint8_t*)0x7fff001fec41 = t853;
    *(uint64_t*)0x7fff001fec40 = v8915;

    // 0x142477bf3: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t854;
    *(uint8_t*)0x7fff001fed0e = t855;
    *(uint8_t*)0x7fff001fed0d = t856;
    *(uint8_t*)0x7fff001fed0c = t857;
    *(uint8_t*)0x7fff001fed0b = t858;
    *(uint8_t*)0x7fff001fed0a = t859;
    *(uint8_t*)0x7fff001fed09 = t860;
    *(uint64_t*)0x7fff001fed08 = v8936;

    // 0x142477c2a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142477c30: mov dword ptr [rbp - 0x15c], ebx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint32_t*)0x7fff001fecd4 = 0x1;

    // 0x142477c65: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x4f;
    *(uint8_t*)0x7fff001fec86 = 0x71;
    *(uint8_t*)0x7fff001fec85 = 0x70;
    *(uint8_t*)0x7fff001fec84 = 0x73;
    *(uint8_t*)0x7fff001fec83 = 0x37;
    *(uint8_t*)0x7fff001fec82 = 0x35;
    *(uint8_t*)0x7fff001fec81 = 0xf2;
    *(uint64_t*)0x7fff001fec80 = v8848;

    // 0x142477c78: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142477c82: mov qword ptr [rbp - 0x218], rdi
    *(uint64_t*)0x7fff001fec18 = v9095;

    // 0x142477cc5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142477cc8: mov qword ptr [rbp - 0x1c0], r12
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x7f;
    *(uint8_t*)0x7fff001fec74 = 0xff;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x1f;
    *(uint8_t*)0x7fff001fec71 = 0xee;
    *(uint64_t*)0x7fff001fec70 = v8162;

    // 0x142477cd3: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v9196;

    // 0x142477cdf: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = t861;
    *(uint8_t*)0x7fff001fec4e = t862;
    *(uint8_t*)0x7fff001fec4d = t863;
    *(uint8_t*)0x7fff001fec4c = t864;
    *(uint8_t*)0x7fff001fec4b = t865;
    *(uint8_t*)0x7fff001fec4a = t866;
    *(uint8_t*)0x7fff001fec49 = t867;
    *(uint64_t*)0x7fff001fec48 = v9209;

    // 0x142477cee: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v9222;

    // 0x142477cfd: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x3d;
    *(uint64_t*)0x7fff001fecc8 = v9235;

    // 0x142477d0c: mov qword ptr [rbp - 0x1f8], rcx
    *(uint64_t*)0x7fff001fec38 = v9248;

    // 0x142477d1b: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = t868;
    *(uint8_t*)0x7fff001febfe = t869;
    *(uint8_t*)0x7fff001febfd = t870;
    *(uint8_t*)0x7fff001febfc = t871;
    *(uint8_t*)0x7fff001febfb = t872;
    *(uint8_t*)0x7fff001febfa = t873;
    *(uint8_t*)0x7fff001febf9 = t874;
    *(uint64_t*)0x7fff001febf8 = v9261;

    // 0x142477d2a: mov qword ptr [rbp - 0x228], rcx
    *(uint64_t*)0x7fff001fec08 = v9274;

    // 0x142477d39: mov qword ptr [rbp - 0x220], rcx
    *(uint64_t*)0x7fff001fec10 = v9287;

    // 0x142477d48: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = t875;
    *(uint8_t*)0x7fff001febf6 = t876;
    *(uint8_t*)0x7fff001febf5 = t877;
    *(uint8_t*)0x7fff001febf4 = t878;
    *(uint8_t*)0x7fff001febf3 = t879;
    *(uint8_t*)0x7fff001febf2 = t880;
    *(uint8_t*)0x7fff001febf1 = t881;
    *(uint64_t*)0x7fff001febf0 = v9300;

    // 0x142477d4f: mov qword ptr [r13 + r14], r15
    *(uint64_t*)0x7fff001fed68 = v8732;

    // 0x142477d5c: mov dword ptr [rbp - 0x158], eax
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x1;
    *(uint32_t*)0x7fff001fecd8 = 0x1;

    // 0x142477d9c: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v9392;

    // 0x142477ddf: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v9468;

    // 0x142477e25: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v9544;

    // 0x142477e6b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v9620;

    // 0x142477eae: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v9696;

    // 0x142477ef1: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v9772;

    // 0x142477f2c: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fed68 = v9798;

    // 0x142477f4e: cmp rax, rdx
    *(bytes<0>*)<sym> = v9874;

    // 0x142477f51: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v9865;

    // 0x142477f74: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v9961;

    // 0x142477f8e: cmp rax, rdx
    *(bytes<0>*)<sym> = v10002;

    // 0x142477f94: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v9883;

    // 0x142477fb7: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v10060;

    // 0x142477fd9: mov qword ptr [rbp - 0xb8], r13
    *(uint64_t*)0x7fff001fed78 = v10123;

    // 0x142477fe5: mov dword ptr [rbp - 0x154], edx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint32_t*)0x7fff001fecdc = 0x0;

    // 0x142478006: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v10052;

    // 0x142478014: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v10212;

    // 0x14247801e: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v9335;

    // 0x142478033: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v10258;

    // 0x142478065: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142478075: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142478086: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v10408;

    // 0x14247808f: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142478094: cmp edi, edx
    *(bytes<0>*)<sym> = 0x8fa7;

    // 0x14247809a: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v10451;

    // 0x1424780ad: mov qword ptr [rbp - 0x108], r15
    *(uint64_t*)0x7fff001fed28 = v8732;

    // 0x1424780c5: cmp rax, qword ptr [rbp - 8]
    *(bytes<0>*)<sym> = v10504;

    // 0x14247813e: mov qword ptr [rbp - 0xe0], r13
    *(uint64_t*)0x7fff001fed50 = v10656;

    // 0x142478150: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v10585;

    // 0x142478159: mov dword ptr [rbp - 0x14c], eax
    *(uint32_t*)0x7fff001fece4 = 0x0;

    // 0x142478192: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v10787;

    // 0x1424781a2: mov dword ptr [rbp - 0x150], edx
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x1424781ac: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424781c2: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14247820a: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14247821a: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0xb739;

    // 0x142478221: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v10961;

    // 0x14247823a: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0xf97cb739;

    // 0x142478255: cmp rdx, 0x14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424782f2: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11226;

    // 0x1424782fe: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11248;

    // 0x14247830c: mov dword ptr [rbp - 0x144], r15d
    *(uint32_t*)0x7fff001fecec = 0x0;

    // 0x14247831f: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142478326: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142478345: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14247835d: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x8966;

    // 0x142478390: cmp rax, qword ptr [rbp - 8]
    *(bytes<0>*)<sym> = v11451;

    // 0x1424783c2: imul r8d, ecx
    *(bytes<0>*)<sym> = t882;

    // 0x1424783e6: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v11558;

    // 0x1424783f0: shr edx, 0x11
    *(bytes<0>*)<sym> = t883;

    // 0x1424783f3: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t884;
    *(uint8_t*)0x7fff001fedf6 = t885;
    *(uint8_t*)0x7fff001fedf5 = t886;
    *(uint8_t*)0x7fff001fedf4 = t887;
    *(uint8_t*)0x7fff001fedf3 = t888;
    *(uint8_t*)0x7fff001fedf2 = t889;
    *(uint8_t*)0x7fff001fedf1 = t890;
    *(uint64_t*)0x7fff001fedf0 = v11581;

    // 0x142478409: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t891;
    *(uint8_t*)0x7fff001fed5e = t892;
    *(uint8_t*)0x7fff001fed5d = t893;
    *(uint8_t*)0x7fff001fed5c = t894;
    *(uint8_t*)0x7fff001fed5b = t895;
    *(uint8_t*)0x7fff001fed5a = t896;
    *(uint8_t*)0x7fff001fed59 = t897;
    *(uint64_t*)0x7fff001fed58 = v11544;

    // 0x142478410: shr eax, 0x10
    *(bytes<0>*)<sym> = t898;

    // 0x142478413: mov dword ptr [rbp - 0x148], eax
    *(uint8_t*)0x7fff001feceb = t899;
    *(uint8_t*)0x7fff001fecea = t900;
    *(uint8_t*)0x7fff001fece9 = t901;
    *(uint32_t*)0x7fff001fece8 = v11632;

    // 0x142478458: and ebx, r15d
    *(bytes<0>*)<sym> = t902;

    // 0x14247845b: and r8d, r15d
    *(bytes<0>*)<sym> = t902;

    // 0x142478461: and r11d, r15d
    *(bytes<0>*)<sym> = t902;

    // 0x14247846c: and r15d, 0x3a46
    *(bytes<0>*)<sym> = t903;

    // 0x142478473: add r15d, r15d
    *(bytes<0>*)<sym> = t904;

    // 0x14247847f: add r12d, r13d
    *(bytes<0>*)<sym> = t905;

    // 0x142478482: and r12d, edx
    *(bytes<0>*)<sym> = t906;

    // 0x142478485: neg r15d
    *(bytes<0>*)<sym> = t907;

    // 0x142478488: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142478493: shr ebx, 0x10
    *(bytes<0>*)<sym> = t908;

    // 0x142478496: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14247849e: add ecx, r15d
    *(bytes<0>*)<sym> = t909;

    // 0x1424784a1: add ecx, 0x13a46
    *(bytes<0>*)<sym> = t910;

    // 0x1424784a7: lea ebx, [rbx + r9*2]
    *(bytes<0>*)<sym> = t911;

    // 0x1424784ab: and ebx, 0xa79
    *(bytes<0>*)<sym> = t912;

    // 0x1424784b1: and ecx, edx
    *(bytes<0>*)<sym> = t913;

    // 0x1424784b3: cmp r12d, ecx
    *(bytes<0>*)<sym> = t914;

    // 0x1424784ba: cmp r12d, r13d
    *(bytes<0>*)<sym> = t915;

    // 0x1424784c6: sub r9d, ebx
    *(bytes<0>*)<sym> = t916;

    // 0x1424784c9: shl r9d, 0x11
    *(bytes<0>*)<sym> = t917;

    // 0x1424784cd: add ecx, r9d
    *(bytes<0>*)<sym> = t918;

    // 0x1424784d0: add ecx, 0x8a780000
    *(bytes<0>*)<sym> = t919;

    // 0x1424784d6: mov dword ptr [r10 + rsi], ecx
    *(uint8_t*)0x7fff001fed6b = t920;
    *(uint8_t*)0x7fff001fed6a = t921;
    *(uint8_t*)0x7fff001fed69 = t922;
    *(uint32_t*)0x7fff001fed68 = v11938;

    // 0x14247853b: cmp rdi, qword ptr [rbp - 8]
    *(bytes<0>*)<sym> = v12022;

    // 0x142478589: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v12116;

    // 0x14247861f: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v12155;

    // 0x14247864e: mov qword ptr [rbp - 0x190], r12
    *(uint64_t*)0x7fff001feca0 = v12266;

    // 0x1424786ae: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424786bb: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v12464;

    // 0x1424786ea: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = 0x7f;
    *(uint8_t*)0x7fff001fec8e = 0xdc;
    *(uint8_t*)0x7fff001fec8d = 0x63;
    *(uint8_t*)0x7fff001fec8c = 0x1b;
    *(uint8_t*)0x7fff001fec8b = 0xdc;
    *(uint8_t*)0x7fff001fec8a = 0x30;
    *(uint8_t*)0x7fff001fec89 = 0x42;
    *(uint64_t*)0x7fff001fec88 = v12534;

    // 0x142478763: mov qword ptr [rbp - 0x198], rsi
    *(uint64_t*)0x7fff001fec98 = v12668;

    // 0x1424787a5: mov qword ptr [rbp - 0x188], rdi
    *(uint64_t*)0x7fff001feca8 = v12718;

    // 0x1424787c0: mov qword ptr [rbp - 0x1a0], r9
    *(uint64_t*)0x7fff001fec90 = v12773;

    // 0x142478806: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v12881;

    // 0x142478843: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v12977;

    // 0x142478860: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v13044;

    // 0x142478871: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v13082;

    // 0x1424788aa: and eax, 0x7fffcce6
    *(bytes<0>*)<sym> = t923;

    // 0x1424788af: add eax, eax
    *(bytes<0>*)<sym> = t924;

    // 0x1424788b6: add edx, 0x1cce6
    *(bytes<0>*)<sym> = t925;

    // 0x1424788be: sub edx, eax
    *(bytes<0>*)<sym> = t926;

    // 0x1424788c0: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t927;
    *(uint8_t*)0x7fff001fedde = t928;
    *(uint8_t*)0x7fff001feddd = t929;
    *(uint8_t*)0x7fff001feddc = t930;
    *(uint8_t*)0x7fff001feddb = t931;
    *(uint8_t*)0x7fff001fedda = t932;
    *(uint8_t*)0x7fff001fedd9 = t933;
    *(uint64_t*)0x7fff001fedd8 = v13225;

    // 0x1424788f4: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v13300;

    // 0x14247891e: mov dword ptr [rbp - 0x134], r15d
    *(uint32_t*)0x7fff001fecfc = 0x0;

    // 0x14247892c: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v13373;

    // 0x14247893e: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v13402;

    // 0x14247894f: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v13434;

    // 0x142478953: and edi, esi
    *(bytes<0>*)<sym> = t902;

    // 0x142478955: mov dword ptr [rbp - 0x140], edi
    *(uint8_t*)0x7fff001fecf3 = t934;
    *(uint8_t*)0x7fff001fecf2 = t935;
    *(uint8_t*)0x7fff001fecf1 = t936;
    *(uint32_t*)0x7fff001fecf0 = v13452;

    // 0x142478965: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v13481;

    // 0x142478969: and r10d, esi
    *(bytes<0>*)<sym> = t902;

    // 0x14247896c: mov dword ptr [rbp - 0x110], r10d
    *(uint8_t*)0x7fff001fed23 = t937;
    *(uint8_t*)0x7fff001fed22 = t938;
    *(uint8_t*)0x7fff001fed21 = t939;
    *(uint32_t*)0x7fff001fed20 = v13499;

    // 0x142478973: and ebx, esi
    *(bytes<0>*)<sym> = t940;

    // 0x142478975: mov dword ptr [rbp - 0x6c], ebx
    *(uint8_t*)0x7fff001fedc7 = t941;
    *(uint8_t*)0x7fff001fedc6 = t942;
    *(uint8_t*)0x7fff001fedc5 = t943;
    *(uint8_t*)0x7fff001fedc4 = t944;
    *(uint32_t*)0x7fff001fedc4 = v13514;

    // 0x14247897b: cmp dword ptr [rbp - 0x80], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142478984: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142478994: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424789a6: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424789d2: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424789de: cmp dword ptr [rbp - 0x70], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424789e5: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1424789ee: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424789f4: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x142478a0f: mov dword ptr [rbp - 0xd8], r8d
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x142478a1f: mov dword ptr [rbp - 0x4c], eax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x142478a2b: cmp dword ptr [rbp - 0x74], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142478a37: cmp dword ptr [rbp - 0x18], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142478a3e: mov dword ptr [rbp - 0x74], eax
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x142478a64: mov dword ptr [rbp - 0x80], r15d
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x142478a74: mov dword ptr [rbp - 0x138], ebx
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x142478a97: cmp dword ptr [rbp - 0x14c], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142478aa0: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x142478aa9: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142478aaf: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x142478ac8: mov dword ptr [rbp - 0x13c], edi
    *(uint32_t*)0x7fff001fecf4 = 0x0;

    // 0x142478b0d: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x142478b15: cmp dword ptr [rbp - 0x38], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142478b1b: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x142478b21: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v14223;

    // 0x142478b73: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x142478be2: cmp r15d, edi
    *(bytes<0>*)<sym> = v13452;

    // 0x142478c16: sub r14d, ecx
    *(bytes<0>*)<sym> = t945;

    // 0x142478c34: shr edx, 0x10
    *(bytes<0>*)<sym> = t946;

    // 0x142478c37: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142478c3e: sub r14d, eax
    *(bytes<0>*)<sym> = t947;

    // 0x142478c4a: and ecx, eax
    *(bytes<0>*)<sym> = t948;

    // 0x142478c4c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t949;
    *(uint8_t*)0x7fff001fedde = t950;
    *(uint8_t*)0x7fff001feddd = t951;
    *(uint8_t*)0x7fff001feddc = t952;
    *(uint8_t*)0x7fff001feddb = t953;
    *(uint8_t*)0x7fff001fedda = t954;
    *(uint8_t*)0x7fff001fedd9 = t955;
    *(uint64_t*)0x7fff001fedd8 = v14750;

    // 0x142478c50: lea eax, [rdx + r14*2]
    *(bytes<0>*)<sym> = t956;

    // 0x142478c54: and eax, 0x6d2b
    *(bytes<0>*)<sym> = t957;

    // 0x142478c5c: cmp edx, ecx
    *(bytes<0>*)<sym> = t958;

    // 0x142478c62: cmp edx, esi
    *(bytes<0>*)<sym> = t959;

    // 0x142478c69: sub r14d, eax
    *(bytes<0>*)<sym> = t960;

    // 0x142478ce7: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v14937;

    // 0x142478cf9: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x83;
    *(uint8_t*)0x7fff001fee16 = 0x30;
    *(uint8_t*)0x7fff001fee15 = 0x40;
    *(uint8_t*)0x7fff001fee14 = 0xbd;
    *(uint8_t*)0x7fff001fee13 = 0x18;
    *(uint8_t*)0x7fff001fee12 = 0x30;
    *(uint8_t*)0x7fff001fee11 = 0x59;
    *(uint64_t*)0x7fff001fee10 = v14967;

    // 0x142478d34: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v15036;

    // 0x142478d6d: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v15091;

    // 0x142478dea: shl r14d, 0x11
    *(bytes<0>*)<sym> = t961;

    // 0x142478dee: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t962;
    *(uint8_t*)0x7fff001fedf6 = t963;
    *(uint8_t*)0x7fff001fedf5 = t964;
    *(uint8_t*)0x7fff001fedf4 = t965;
    *(uint8_t*)0x7fff001fedf3 = t966;
    *(uint8_t*)0x7fff001fedf2 = t967;
    *(uint8_t*)0x7fff001fedf1 = t968;
    *(uint64_t*)0x7fff001fedf0 = v15241;

    // 0x142478e01: mov dword ptr [rbp - 0x90], ecx
    *(uint32_t*)0x7fff001feda0 = 0xcea7f732;

    // 0x142478e0a: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v15283;

    // 0x142478e21: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe0a2d48e8522b2d8;

    // 0x142478e2a: mov dword ptr [rbp - 0xa0], edx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x142478e72: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1bf90fd1e749ce4b;

    // 0x142478e7c: mov dword ptr [rbp - 0x98], r8d
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x142478ebf: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd3f5f56ad0fc38f1;

    // 0x142478eca: mov dword ptr [rbp - 0x38], ebx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x142478efd: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v15567;

    // 0x142478f0b: mov qword ptr [rbp - 0xe8], r11
    *(uint64_t*)0x7fff001fed48 = v15596;

    // 0x142478f6c: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x7e;
    *(uint8_t*)0x7fff001fed8e = 0x25;
    *(uint8_t*)0x7fff001fed8d = 0x3d;
    *(uint8_t*)0x7fff001fed8c = 0x8a;
    *(uint8_t*)0x7fff001fed8b = 0x4d;
    *(uint8_t*)0x7fff001fed8a = 0xd1;
    *(uint8_t*)0x7fff001fed89 = 0xf3;
    *(uint64_t*)0x7fff001fed88 = v15707;

    // 0x142478f90: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v15748;

    // 0x142479010: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v15897;

    // 0x14247902b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x662d2761c4b681b8;

    // 0x142479032: mov dword ptr [rbp - 0xc], r15d
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x142479071: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x27796a248f6bd919;

    // 0x142479078: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1424790b8: mov qword ptr [rcx + r8], r9
    *(uint64_t*)0x7fff001fed60 = v16082;

    // 0x1424790db: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6085e8cc04657e5c;

    // 0x1424790e6: lea edi, [rdi + rcx - 0x12d60000]
    *(bytes<0>*)<sym> = t969;

    // 0x1424790f4: mov dword ptr [rbp - 0x88], esi
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x14247912d: mov dword ptr [rcx + r8], edi
    *(uint8_t*)0x7fff001fed6b = t970;
    *(uint8_t*)0x7fff001fed6a = t971;
    *(uint8_t*)0x7fff001fed69 = t972;
    *(uint32_t*)0x7fff001fed68 = v16150;

    // 0x14247913b: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v16224;

    // 0x142479179: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v16314;

    // 0x142479187: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v16336;

    // 0x1424791d3: and edi, eax
    *(bytes<0>*)<sym> = t973;

    // 0x1424791e0: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v16432;

    // 0x1424791ee: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v16452;

    // 0x14247921e: cmp r8, r13
    *(bytes<0>*)<sym> = t974;

    // 0x142479221: adc edx, eax
    *(bytes<0>*)<sym> = t975;

    // 0x142479226: cmp r8, r11
    *(bytes<0>*)<sym> = t976;

    // 0x142479229: sbb edx, edi
    *(bytes<0>*)<sym> = t977;

    // 0x142479240: mov dword ptr [rax + rdi], r8d
    *(uint32_t*)0x7fff001fed68 = 0xcea7f732;

    // 0x142479284: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t978;
    *(uint8_t*)0x7fff001fed0e = t979;
    *(uint8_t*)0x7fff001fed0d = t980;
    *(uint8_t*)0x7fff001fed0c = t981;
    *(uint8_t*)0x7fff001fed0b = t982;
    *(uint8_t*)0x7fff001fed0a = t983;
    *(uint8_t*)0x7fff001fed09 = t984;
    *(uint64_t*)0x7fff001fed08 = v16651;

    // 0x1424792ac: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v16649;

    // 0x1424793ca: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xffffffffbe5f7059;

    // 0x1424793d2: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424793d8: cmp r11, r10
    *(bytes<0>*)<sym> = v16901;

    // 0x1424793de: cmp r11, r8
    *(bytes<0>*)<sym> = v16901;

    // 0x1424793ec: mov qword ptr [r10], r8
    *(uint8_t*)0x7fff001fee47 = 0x6b;
    *(uint8_t*)0x7fff001fee46 = 0x6;
    *(uint8_t*)0x7fff001fee45 = 0x9f;
    *(uint8_t*)0x7fff001fee44 = 0xd8;
    *(uint8_t*)0x7fff001fee43 = 0xf9;
    *(uint8_t*)0x7fff001fee42 = 0xf8;
    *(uint8_t*)0x7fff001fee41 = 0x2e;
    *(uint64_t*)0x7fff001fee40 = v17036;

    // 0x1424793f6: mov qword ptr [r10 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t985;
    *(uint8_t*)0x7fff001fee4e = t986;
    *(uint8_t*)0x7fff001fee4d = t987;
    *(uint8_t*)0x7fff001fee4c = t988;
    *(uint8_t*)0x7fff001fee4b = t989;
    *(uint8_t*)0x7fff001fee4a = t990;
    *(uint8_t*)0x7fff001fee49 = t991;
    *(uint64_t*)0x7fff001fee48 = v17049;

    // 0x1424793fa: mov qword ptr [r10 + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t992;
    *(uint8_t*)0x7fff001fee76 = t993;
    *(uint8_t*)0x7fff001fee75 = t994;
    *(uint8_t*)0x7fff001fee74 = t995;
    *(uint8_t*)0x7fff001fee73 = t996;
    *(uint8_t*)0x7fff001fee72 = t997;
    *(uint8_t*)0x7fff001fee71 = t998;
    *(uint64_t*)0x7fff001fee70 = v16756;

    // 0x1424793fe: mov qword ptr [r10 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v16822;

    // 0x142479405: mov qword ptr [r10 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t999;
    *(uint8_t*)0x7fff001fef66 = t1000;
    *(uint8_t*)0x7fff001fef65 = t1001;
    *(uint8_t*)0x7fff001fef64 = t1002;
    *(uint8_t*)0x7fff001fef63 = t1003;
    *(uint8_t*)0x7fff001fef62 = t1004;
    *(uint8_t*)0x7fff001fef61 = t1005;
    *(uint64_t*)0x7fff001fef60 = v16869;

    // 0x142479505: mov qword ptr [r10 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v17209;

    // 0x14247952b: mov qword ptr [r10 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v17421;

    // 0x142479532: mov qword ptr [r10 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v17408;

    // 0x1424795ea: mov qword ptr [r10 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t1006;
    *(uint8_t*)0x7fff001fefb6 = t1007;
    *(uint8_t*)0x7fff001fefb5 = t1008;
    *(uint8_t*)0x7fff001fefb4 = t1009;
    *(uint8_t*)0x7fff001fefb3 = t1010;
    *(uint8_t*)0x7fff001fefb2 = t1011;
    *(uint8_t*)0x7fff001fefb1 = t1012;
    *(uint64_t*)0x7fff001fefb0 = v17609;

    // 0x142479698: mov qword ptr [r10 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x82;
    *(uint8_t*)0x7fff001fefde = 0xab;
    *(uint8_t*)0x7fff001fefdd = 0xa9;
    *(uint8_t*)0x7fff001fefdc = 0x25;
    *(uint8_t*)0x7fff001fefdb = 0xf4;
    *(uint8_t*)0x7fff001fefda = 0x44;
    *(uint8_t*)0x7fff001fefd9 = 0x3e;
    *(uint64_t*)0x7fff001fefd8 = v17800;

    // 0x14187969f: push rbp
    *(uint8_t*)0x7fff001fee37 = t1013;
    *(uint8_t*)0x7fff001fee36 = t1014;
    *(uint8_t*)0x7fff001fee35 = t1015;
    *(uint8_t*)0x7fff001fee34 = t1016;
    *(uint8_t*)0x7fff001fee33 = t1017;
    *(uint8_t*)0x7fff001fee32 = t1018;
    *(uint8_t*)0x7fff001fee31 = t1019;
    *(uint64_t*)0x7fff001fee30 = v17937;

    // 0x1418796b2: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v17964;

    // 0x1418796d7: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xca681fbae88bff8e;

    // 0x1418796ea: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf6b1a64f2f7764ee;

    // 0x1418796fb: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf6b1a64f2f7764ed;

    // 0x141879707: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v18005;

    // 0x14187972f: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v18058;

    // 0x1418797cb: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v18024;

    // 0x1418797e3: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x82;
    *(uint8_t*)0x7fff001fedbe = 0xab;
    *(uint8_t*)0x7fff001fedbd = 0xa9;
    *(uint8_t*)0x7fff001fedbc = 0x25;
    *(uint8_t*)0x7fff001fedbb = 0xf4;
    *(uint8_t*)0x7fff001fedba = 0x44;
    *(uint8_t*)0x7fff001fedb9 = 0x3e;
    *(uint64_t*)0x7fff001fedb8 = v18232;

    // 0x1418797f0: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v18298;

    // 0x141879831: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = 0xf9;
    *(uint8_t*)0x7fff001febbe = 0x66;
    *(uint8_t*)0x7fff001febbd = 0x3f;
    *(uint8_t*)0x7fff001febbc = 0xa4;
    *(uint8_t*)0x7fff001febbb = 0xdb;
    *(uint8_t*)0x7fff001febba = 0xb5;
    *(uint8_t*)0x7fff001febb9 = 0xc6;
    *(uint64_t*)0x7fff001febb8 = v18374;

    // 0x141879845: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v18394;

    // 0x141879857: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = t1020;
    *(uint8_t*)0x7fff001febc6 = t1021;
    *(uint8_t*)0x7fff001febc5 = t1022;
    *(uint8_t*)0x7fff001febc4 = t1023;
    *(uint8_t*)0x7fff001febc3 = t1024;
    *(uint8_t*)0x7fff001febc2 = t1025;
    *(uint8_t*)0x7fff001febc1 = t1026;
    *(uint64_t*)0x7fff001febc0 = v18415;

    // 0x141879876: mov esi, r12d
    *(bytes<0>*)<sym> = t1027;

    // 0x141879879: and esi, ecx
    *(bytes<0>*)<sym> = t1028;

    // 0x14187987b: lea r13d, [r12 + 0x1c]
    *(bytes<0>*)<sym> = t1029;

    // 0x141879880: and r13d, ecx
    *(bytes<0>*)<sym> = t1030;

    // 0x14187988a: mov r8d, edi
    *(bytes<0>*)<sym> = t1031;

    // 0x14187988d: and r8d, ecx
    *(bytes<0>*)<sym> = t1032;

    // 0x141879890: cmp r13d, esi
    *(bytes<0>*)<sym> = t1033;

    // 0x141879893: adc edi, 0
    *(bytes<0>*)<sym> = t1034;

    // 0x141879896: and ecx, edi
    *(bytes<0>*)<sym> = t1035;

    // 0x1418798a3: cmp ecx, r8d
    *(bytes<0>*)<sym> = t1036;

    // 0x1418798a6: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x7f;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x1f;
    *(uint8_t*)0x7fff001fec99 = 0xee;
    *(uint64_t*)0x7fff001fec98 = v18450;

    // 0x1418798b0: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x6b;
    *(uint8_t*)0x7fff001fece6 = 0x6;
    *(uint8_t*)0x7fff001fece5 = 0x9f;
    *(uint8_t*)0x7fff001fece4 = 0xd8;
    *(uint8_t*)0x7fff001fece3 = 0xf9;
    *(uint8_t*)0x7fff001fece2 = 0xf8;
    *(uint8_t*)0x7fff001fece1 = 0x2e;
    *(uint64_t*)0x7fff001fece0 = v18563;

    // 0x1418798bb: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t1037;
    *(uint8_t*)0x7fff001fedde = t1038;
    *(uint8_t*)0x7fff001feddd = t1039;
    *(uint8_t*)0x7fff001feddc = t1040;
    *(uint8_t*)0x7fff001feddb = t1041;
    *(uint8_t*)0x7fff001fedda = t1042;
    *(uint8_t*)0x7fff001fedd9 = t1043;
    *(uint64_t*)0x7fff001fedd8 = v18576;

    // 0x1418798c3: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v18589;

    // 0x1418798ce: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t1044;
    *(uint8_t*)0x7fff001fed26 = t1045;
    *(uint8_t*)0x7fff001fed25 = t1046;
    *(uint8_t*)0x7fff001fed24 = t1047;
    *(uint8_t*)0x7fff001fed23 = t1048;
    *(uint8_t*)0x7fff001fed22 = t1049;
    *(uint8_t*)0x7fff001fed21 = t1050;
    *(uint64_t*)0x7fff001fed20 = v18602;

    // 0x1418798dc: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t1051;
    *(uint8_t*)0x7fff001fedd6 = t1052;
    *(uint8_t*)0x7fff001fedd5 = t1053;
    *(uint8_t*)0x7fff001fedd4 = t1054;
    *(uint8_t*)0x7fff001fedd3 = t1055;
    *(uint8_t*)0x7fff001fedd2 = t1056;
    *(uint8_t*)0x7fff001fedd1 = t1057;
    *(uint64_t*)0x7fff001fedd0 = v18615;

    // 0x1418798e7: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x1;
    *(uint8_t*)0x7fff001febab = 0x40;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x3d;
    *(uint64_t*)0x7fff001feba8 = v18628;

    // 0x1418798f5: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t1058;
    *(uint8_t*)0x7fff001fedce = t1059;
    *(uint8_t*)0x7fff001fedcd = t1060;
    *(uint8_t*)0x7fff001fedcc = t1061;
    *(uint8_t*)0x7fff001fedcb = t1062;
    *(uint8_t*)0x7fff001fedca = t1063;
    *(uint8_t*)0x7fff001fedc9 = t1064;
    *(uint64_t*)0x7fff001fedc8 = v18641;

    // 0x141879900: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v18654;

    // 0x14187990e: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = t1065;
    *(uint8_t*)0x7fff001febe6 = t1066;
    *(uint8_t*)0x7fff001febe5 = t1067;
    *(uint8_t*)0x7fff001febe4 = t1068;
    *(uint8_t*)0x7fff001febe3 = t1069;
    *(uint8_t*)0x7fff001febe2 = t1070;
    *(uint8_t*)0x7fff001febe1 = t1071;
    *(uint64_t*)0x7fff001febe0 = v18667;

    // 0x14187991c: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = t1072;
    *(uint8_t*)0x7fff001febde = t1073;
    *(uint8_t*)0x7fff001febdd = t1074;
    *(uint8_t*)0x7fff001febdc = t1075;
    *(uint8_t*)0x7fff001febdb = t1076;
    *(uint8_t*)0x7fff001febda = t1077;
    *(uint8_t*)0x7fff001febd9 = t1078;
    *(uint64_t*)0x7fff001febd8 = v18680;

    // 0x14187992a: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v18693;

    // 0x141879938: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = t1079;
    *(uint8_t*)0x7fff001febce = t1080;
    *(uint8_t*)0x7fff001febcd = t1081;
    *(uint8_t*)0x7fff001febcc = t1082;
    *(uint8_t*)0x7fff001febcb = t1083;
    *(uint8_t*)0x7fff001febca = t1084;
    *(uint8_t*)0x7fff001febc9 = t1085;
    *(uint64_t*)0x7fff001febc8 = v18706;

    // 0x141879946: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = t1086;
    *(uint8_t*)0x7fff001febb6 = t1087;
    *(uint8_t*)0x7fff001febb5 = t1088;
    *(uint8_t*)0x7fff001febb4 = t1089;
    *(uint8_t*)0x7fff001febb3 = t1090;
    *(uint8_t*)0x7fff001febb2 = t1091;
    *(uint8_t*)0x7fff001febb1 = t1092;
    *(uint64_t*)0x7fff001febb0 = v18719;

    // 0x14187995a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x2e;
    *(uint8_t*)0x7fff001fedfa = 0x29;
    *(uint8_t*)0x7fff001fedf9 = 0xc6;
    *(uint64_t*)0x7fff001fedf8 = v18734;

    // 0x141879988: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x2e;
    *(uint8_t*)0x7fff001fedc2 = 0x29;
    *(uint8_t*)0x7fff001fedc1 = 0xc6;
    *(uint64_t*)0x7fff001fedc0 = v18757;

    // 0x141879990: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x2e;
    *(uint8_t*)0x7fff001fedaa = 0x29;
    *(uint8_t*)0x7fff001feda9 = 0xc6;
    *(uint64_t*)0x7fff001feda8 = v18770;

    // 0x1418799a8: movzx ecx, r12b
    *(bytes<0>*)<sym> = t1093;
    *(bytes<0>*)<sym> = t1094;

    // 0x1418799ba: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v18818;

    // 0x1418799c1: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t1095;
    *(uint8_t*)0x7fff001fee06 = t1096;
    *(uint8_t*)0x7fff001fee05 = t1097;
    *(uint8_t*)0x7fff001fee04 = t1098;
    *(uint8_t*)0x7fff001fee03 = t1099;
    *(uint8_t*)0x7fff001fee02 = t1100;
    *(uint8_t*)0x7fff001fee01 = t1101;
    *(uint64_t*)0x7fff001fee00 = v18831;

    // 0x1418799d7: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x2e;
    *(uint8_t*)0x7fff001fed6a = 0x29;
    *(uint8_t*)0x7fff001fed69 = 0xc6;
    *(uint64_t*)0x7fff001fed68 = v18866;

    // 0x141879a3e: mov qword ptr [rsi + r9], rdx
    *(uint8_t*)0x7fff001fec97 = 0x56;
    *(uint8_t*)0x7fff001fec96 = 0xac;
    *(uint8_t*)0x7fff001fec95 = 0x2c;
    *(uint8_t*)0x7fff001fec94 = 0x6a;
    *(uint64_t*)0x7fff001fec90 = v18951;

    // 0x141879a52: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v18902;

    // 0x141879ac5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x2e;
    *(uint8_t*)0x7fff001feda2 = 0x29;
    *(uint8_t*)0x7fff001feda1 = 0xc6;
    *(uint64_t*)0x7fff001feda0 = v18753;

    // 0x141879ade: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x2e;
    *(uint8_t*)0x7fff001fed5a = 0x29;
    *(uint8_t*)0x7fff001fed59 = 0xc6;
    *(uint64_t*)0x7fff001fed58 = v19115;

    // 0x141879b18: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x18dde;

    // 0x141879b1f: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0xffffc6ef;

    // 0x141879b42: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141879b48: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x19a3d;

    // 0x141879bd2: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x8f;
    *(uint8_t*)0x7fff001fed62 = 0x26;
    *(uint8_t*)0x7fff001fed61 = 0xca;
    *(uint64_t*)0x7fff001fed60 = v19472;

    // 0x141879c12: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0xffff8480;

    // 0x141879c19: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0xffffc6ef;

    // 0x141879c3c: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x846;

    // 0x141879c43: cmp esi, edx
    *(bytes<0>*)<sym> = 0xffff0cbf;

    // 0x141879cde: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xffffc6ef;

    // 0x141879ce9: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x18dde;

    // 0x141879d0c: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141879d21: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141879d66: add qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x7f;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x1f;
    *(uint8_t*)0x7fff001fee21 = 0xec;
    *(uint64_t*)0x7fff001fee20 = v18818;

    // 0x141879da1: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v20171;

    // 0x141879dba: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x582;

    // 0x141879dbd: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v20164;

    // 0x141879dc8: cmp edx, eax
    *(bytes<0>*)<sym> = 0xffffc6ef;

    // 0x141879df7: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v20308;

    // 0x141879e2e: cmp r13w, si
    *(bytes<0>*)<sym> = 0x111;

    // 0x141879e39: cmp ax, si
    *(bytes<0>*)<sym> = 0xfa22;

    // 0x141879e5c: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v20489;

    // 0x141879e6a: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v20509;

    // 0x141879e77: cmp r8w, si
    *(bytes<0>*)<sym> = 0x2c7;

    // 0x141879e82: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x539;

    // 0x141879e91: cmp r15w, si
    *(bytes<0>*)<sym> = 0xfd8f;

    // 0x141879eaf: test r12d, 0x7ff
    *(bytes<0>*)<sym> = 0x58f;

    // 0x141879ef2: mov dword ptr [rdx + rcx], eax
    *(uint8_t*)0x7fff001fec93 = 0xb1;
    *(uint8_t*)0x7fff001fec92 = 0x2;
    *(uint8_t*)0x7fff001fec91 = 0xf4;
    *(uint32_t*)0x7fff001fec90 = 0xb102f42e;

    // 0x141879f03: cmp r8, rax
    *(bytes<0>*)<sym> = 0xff3539e5ad1e1c7;

    // 0x141879f18: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xff3539e5ad1e1c8;

    // 0x141879f1e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v20788;

    // 0x141879fc2: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff207 = 0x0;
    *(uint8_t*)0x7fff001ff206 = 0x0;
    *(uint8_t*)0x7fff001ff205 = 0x0;
    *(uint8_t*)0x7fff001ff204 = 0x0;
    *(uint8_t*)0x7fff001ff203 = 0x0;
    *(uint8_t*)0x7fff001ff202 = 0x0;
    *(uint8_t*)0x7fff001ff201 = 0x0;
    *(uint64_t*)0x7fff001ff200 = v20933;

    // 0x14187a019: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0xb0;
    *(uint8_t*)0x7fff001fecee = 0xc8;
    *(uint8_t*)0x7fff001feced = 0x30;
    *(uint8_t*)0x7fff001fecec = 0xd6;
    *(uint8_t*)0x7fff001feceb = 0x73;
    *(uint8_t*)0x7fff001fecea = 0xad;
    *(uint8_t*)0x7fff001fece9 = 0x1a;
    *(uint64_t*)0x7fff001fece8 = v21044;

    // 0x14187a11c: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v21349;

    // 0x14187a1a1: mov qword ptr [rbp - 0x218], r12
    *(uint8_t*)0x7fff001fec1f = 0x2c;
    *(uint8_t*)0x7fff001fec1e = 0x7c;
    *(uint8_t*)0x7fff001fec1d = 0xd3;
    *(uint8_t*)0x7fff001fec1c = 0x7d;
    *(uint8_t*)0x7fff001fec1b = 0xed;
    *(uint8_t*)0x7fff001fec1a = 0xce;
    *(uint8_t*)0x7fff001fec19 = 0x4f;
    *(uint64_t*)0x7fff001fec18 = v21500;

    // 0x14187a20a: mov qword ptr [rbp - 0x248], r13
    *(uint8_t*)0x7fff001febef = t1102;
    *(uint8_t*)0x7fff001febee = t1103;
    *(uint8_t*)0x7fff001febed = t1104;
    *(uint8_t*)0x7fff001febec = t1105;
    *(uint8_t*)0x7fff001febeb = t1106;
    *(uint8_t*)0x7fff001febea = t1107;
    *(uint8_t*)0x7fff001febe9 = t1108;
    *(uint64_t*)0x7fff001febe8 = v21632;

    // 0x14187a233: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v21683;

    // 0x14187a279: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v21770;

    // 0x14187a2c1: cmp r12, rcx
    *(bytes<0>*)<sym> = t1109;

    // 0x14187a2d2: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v21874;

    // 0x14187a2e7: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v21889;

    // 0x14187a2fc: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v21904;

    // 0x14187a311: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v21919;

    // 0x14187a329: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v21936;

    // 0x14187a335: and ecx, esi
    *(bytes<0>*)<sym> = t1110;

    // 0x14187a33a: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = t1111;
    *(uint8_t*)0x7fff001fec06 = t1112;
    *(uint8_t*)0x7fff001fec05 = t1113;
    *(uint8_t*)0x7fff001fec04 = t1114;
    *(uint8_t*)0x7fff001fec03 = t1115;
    *(uint8_t*)0x7fff001fec02 = t1116;
    *(uint8_t*)0x7fff001fec01 = t1117;
    *(uint64_t*)0x7fff001fec00 = v21954;

    // 0x14187a3d1: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xd4;
    *(uint8_t*)0x7fff001fed4e = 0xba;
    *(uint8_t*)0x7fff001fed4d = 0xd7;
    *(uint8_t*)0x7fff001fed4c = 0x5d;
    *(uint8_t*)0x7fff001fed4b = 0x21;
    *(uint8_t*)0x7fff001fed4a = 0x95;
    *(uint8_t*)0x7fff001fed49 = 0xc1;
    *(uint64_t*)0x7fff001fed48 = v22125;

    // 0x14187a3ef: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x1d;
    *(uint8_t*)0x7fff001fed76 = 0x72;
    *(uint8_t*)0x7fff001fed75 = 0x58;
    *(uint8_t*)0x7fff001fed74 = 0xd2;
    *(uint8_t*)0x7fff001fed73 = 0x36;
    *(uint8_t*)0x7fff001fed72 = 0xa0;
    *(uint8_t*)0x7fff001fed71 = 0xb4;
    *(uint64_t*)0x7fff001fed70 = v22165;

    // 0x14187a406: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v22193;

    // 0x14187a434: mov qword ptr [rbp - 0x208], r10
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v21934;

    // 0x14187a46e: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x4a;
    *(uint8_t*)0x7fff001fed7e = 0x65;
    *(uint8_t*)0x7fff001fed7d = 0x9c;
    *(uint8_t*)0x7fff001fed7c = 0xd4;
    *(uint8_t*)0x7fff001fed7b = 0x42;
    *(uint8_t*)0x7fff001fed7a = 0x3;
    *(uint8_t*)0x7fff001fed79 = 0xda;
    *(uint64_t*)0x7fff001fed78 = v22321;

    // 0x14187a4a5: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v22385;

    // 0x14187a4b3: mov qword ptr [rbp - 0x240], r8
    *(uint8_t*)0x7fff001febf7 = 0x16;
    *(uint8_t*)0x7fff001febf6 = 0xa5;
    *(uint8_t*)0x7fff001febf5 = 0x11;
    *(uint8_t*)0x7fff001febf4 = 0xf2;
    *(uint8_t*)0x7fff001febf3 = 0x50;
    *(uint8_t*)0x7fff001febf2 = 0xcc;
    *(uint8_t*)0x7fff001febf1 = 0x90;
    *(uint64_t*)0x7fff001febf0 = v22414;

    // 0x14187a59f: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v22684;

    // 0x14187a5ec: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf50a68ea2cac49f0;

    // 0x14187a5ff: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v22791;

    // 0x14187a632: mov qword ptr [rbp - 0x220], rdi
    *(uint8_t*)0x7fff001fec17 = 0x63;
    *(uint8_t*)0x7fff001fec16 = 0x46;
    *(uint8_t*)0x7fff001fec15 = 0xa6;
    *(uint8_t*)0x7fff001fec14 = 0xbe;
    *(uint8_t*)0x7fff001fec13 = 0x87;
    *(uint8_t*)0x7fff001fec12 = 0x3e;
    *(uint8_t*)0x7fff001fec11 = 0xb6;
    *(uint64_t*)0x7fff001fec10 = v22862;

    // 0x14187a6e1: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v23051;

    // 0x14187a6f7: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x5e9662536a0f9ee2;

    // 0x14187a73a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd4b78dc00fe93cf1;

    // 0x14187a779: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xeeb3328fcd71a73f;

    // 0x14187a7b7: mov qword ptr [rbp - 0x210], rsi
    *(uint8_t*)0x7fff001fec27 = 0xf;
    *(uint8_t*)0x7fff001fec26 = 0xb9;
    *(uint8_t*)0x7fff001fec25 = 0xa7;
    *(uint8_t*)0x7fff001fec24 = 0x1a;
    *(uint8_t*)0x7fff001fec23 = 0xc7;
    *(uint8_t*)0x7fff001fec22 = 0x6c;
    *(uint8_t*)0x7fff001fec21 = 0x6c;
    *(uint64_t*)0x7fff001fec20 = v23315;

    // 0x14187a7f1: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v23264;

    // 0x14187a7ff: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t1118;
    *(uint8_t*)0x7fff001fed2e = t1119;
    *(uint8_t*)0x7fff001fed2d = t1120;
    *(uint8_t*)0x7fff001fed2c = t1121;
    *(uint8_t*)0x7fff001fed2b = t1122;
    *(uint8_t*)0x7fff001fed2a = t1123;
    *(uint8_t*)0x7fff001fed29 = t1124;
    *(uint64_t*)0x7fff001fed28 = v23418;

    // 0x14187a825: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = t1125;
    *(uint8_t*)0x7fff001fec4e = t1126;
    *(uint8_t*)0x7fff001fec4d = t1127;
    *(uint8_t*)0x7fff001fec4c = t1128;
    *(uint8_t*)0x7fff001fec4b = t1129;
    *(uint8_t*)0x7fff001fec4a = t1130;
    *(uint8_t*)0x7fff001fec49 = t1131;
    *(uint64_t*)0x7fff001fec48 = v23458;

    // 0x14187a862: mov qword ptr [rbp - 0x1f8], rdi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v23504;

    // 0x14187a86f: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v23526;

    // 0x14187a8a5: mov qword ptr [rbp - 0x1f0], r9
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v23586;

    // 0x14187a8b6: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v23610;

    // 0x14187a8ce: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v23643;

    // 0x14187a8f5: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v23676;

    // 0x14187a921: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = t1132;
    *(uint8_t*)0x7fff001fec5e = t1133;
    *(uint8_t*)0x7fff001fec5d = t1134;
    *(uint8_t*)0x7fff001fec5c = t1135;
    *(uint8_t*)0x7fff001fec5b = t1136;
    *(uint8_t*)0x7fff001fec5a = t1137;
    *(uint8_t*)0x7fff001fec59 = t1138;
    *(uint64_t*)0x7fff001fec58 = v23746;

    // 0x14187a941: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = t1139;
    *(uint8_t*)0x7fff001fec66 = t1140;
    *(uint8_t*)0x7fff001fec65 = t1141;
    *(uint8_t*)0x7fff001fec64 = t1142;
    *(uint8_t*)0x7fff001fec63 = t1143;
    *(uint8_t*)0x7fff001fec62 = t1144;
    *(uint8_t*)0x7fff001fec61 = t1145;
    *(uint64_t*)0x7fff001fec60 = v23777;

    // 0x14187a95a: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t1146;
    *(uint8_t*)0x7fff001fedf6 = t1147;
    *(uint8_t*)0x7fff001fedf5 = t1148;
    *(uint8_t*)0x7fff001fedf4 = t1149;
    *(uint8_t*)0x7fff001fedf3 = t1150;
    *(uint8_t*)0x7fff001fedf2 = t1151;
    *(uint8_t*)0x7fff001fedf1 = t1152;
    *(uint64_t*)0x7fff001fedf0 = v23807;

    // 0x14187a993: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v23854;

    // 0x14187a99e: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v23873;

    // 0x14187a9b7: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x2e;
    *(uint8_t*)0x7fff001fee0a = 0x29;
    *(uint8_t*)0x7fff001fee09 = 0xc6;
    *(uint64_t*)0x7fff001fee08 = v23894;
```
