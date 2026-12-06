# Devirtualized pseudocode — chain driver_140399baf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140399baf` |
| seed | `0xeca522ba497f5152` |
| insns_emulated | `1411` |
| expected_insns | `1350` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403f6bd2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1212 |
| raw mem_writes | 1825 |
| stmts after lifting | 3037 |
| constant-only writes before fold | 1486 |
| constant-only writes after fold  | 1486 |
| byte-stores coalesced | 186 |
| stmts killed by DCE | 1058 |
| CSE duplicate RHS avoided | 34 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff060
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3223 - v2997)
    t2 = (v3227 + v3216)
    t3 = (v3243 + v3235)
    t4 = (v3376 ^ v3374)
    t5 = (v3378 * v3374)
    t6 = (v3389 >> 0x3c)
    t7 = (v3398 >> 0x20)
    t8 = (v3400 >> (zext<64>(extract<7:0>(v3391)) & 0x3f))
    t9 = (v3407 ^ v3385)
   t10 = (v3456 * v3374)
   t11 = (v3469 ^ v3467)
   t12 = (v3471 * v3467)
   t13 = (v3482 >> 0x3c)
   t14 = (v3491 >> 0x20)
   t15 = (v3493 >> (zext<64>(extract<7:0>(v3484)) & 0x3f))
   t16 = (v3500 ^ v3478)
   t17 = (v3507 * v3467)
   t18 = (v3514 ^ v3463)
   t19 = (v3538 ^ v3525)
   t20 = (v3540 * v3525)
   t21 = (v3551 >> 0x3c)
   t22 = (v3560 >> 0x20)
   t23 = (v3562 >> (zext<64>(extract<7:0>(v3553)) & 0x3f))
   t24 = (v3576 + v3518)
   t25 = (v3569 ^ v3547)
   t26 = (v3586 * v3525)
   t27 = (v3593 ^ v3463)
   t28 = (v3606 ^ v3604)
   t29 = (v3608 * v3604)
   t30 = (v3619 >> 0x3c)
   t31 = (v3628 >> 0x20)
   t32 = (v3630 >> (zext<64>(extract<7:0>(v3621)) & 0x3f))
   t33 = (v3644 ^ v3597)
   t34 = (v3637 ^ v3615)
   t35 = (v3653 * v3604)
   t36 = (v3660 ^ v3463)
   t37 = (v3671 ^ v3664)
   t38 = (v3724 - v3722)
   t39 = (v3673 | v3646)
   t40 = concat(0x0, ((v3788 == 1) ? 0x1 : 0x0))
   t41 = (v3014 ^ v3792)
   t42 = (v3794 * v3792)
   t43 = (v3805 >> 0x3c)
   t44 = (v3814 >> 0x20)
   t45 = (v3816 >> (zext<64>(extract<7:0>(v3807)) & 0x3f))
   t46 = (v3823 ^ v3801)
   t47 = (v3830 * v3792)
   t48 = (v3837 ^ v3463)
   t49 = concat(0x0, ((v3856 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v3862)
   t51 = (v3874 ^ v3872)
   t52 = (v3876 * v3872)
   t53 = (v3887 >> 0x3c)
   t54 = (v3896 >> 0x20)
   t55 = (v3898 >> (zext<64>(extract<7:0>(v3889)) & 0x3f))
   t56 = (v3870 * v3578)
   t57 = (v3905 ^ v3883)
   t58 = (v3916 * v3872)
   t59 = (v3929 ^ v3927)
   t60 = (v3931 * v3927)
   t61 = (v3942 >> 0x3c)
   t62 = (v3951 >> 0x20)
   t63 = (v3953 >> (zext<64>(extract<7:0>(v3944)) & 0x3f))
   t64 = (v3960 ^ v3938)
   t65 = (v3967 * v3927)
   t66 = (v3978 ^ v3923)
   t67 = (v3989 ^ v3987)
   t68 = (v3991 * v3987)
   t69 = (v4002 >> 0x3c)
   t70 = (v4011 >> 0x20)
   t71 = (v4013 >> (zext<64>(extract<7:0>(v4004)) & 0x3f))
   t72 = (v4027 ^ v3980)
   t73 = (v4020 ^ v3998)
   t74 = (v4036 * v3987)
   t75 = (v4043 ^ v3974)
   t76 = (v4054 ^ v4047)
   t77 = (v4083 - v3912)
   t78 = (v4085 + 0xc558)
   t79 = (v4056 | v4029)
   t80 = concat(extract<63:8>(v4118), ((v4123 == 1) ? 0x1 : 0x0))
   t81 = (v4129 ^ v4127)
   t82 = (v4131 * v4127)
   t83 = (v4142 >> 0x3c)
   t84 = (v4151 >> 0x20)
   t85 = (v4153 >> (zext<64>(extract<7:0>(v4144)) & 0x3f))
   t86 = (v4160 ^ v4138)
   t87 = (v4182 * v4127)
   t88 = (v4189 ^ v3974)
   t89 = concat(0x0, ((v4215 == 1) ? 0x1 : 0x0))
   t90 = (v4245 ^ v4243)
   t91 = (v4247 * v4243)
   t92 = (v4258 >> 0x3c)
   t93 = (v4267 >> 0x20)
   t94 = (v4269 >> (zext<64>(extract<7:0>(v4260)) & 0x3f))
   t95 = (v4276 ^ v4254)
   t96 = (v4283 * v4243)
   t97 = (v4290 ^ v3974)
   t98 = (v4294 - v4301)
   t99 = (v4317 + v4309)
  t100 = (v4343 ^ v4341)
  t101 = (v4345 * v4341)
  t102 = (v4356 >> 0x3c)
  t103 = (v4365 >> 0x20)
  t104 = (v4367 >> (zext<64>(extract<7:0>(v4358)) & 0x3f))
  t105 = (v4374 ^ v4352)
  t106 = (v4381 * v4341)
  t107 = (v4388 ^ v3923)
  t108 = (v4401 ^ v4399)
  t109 = (v4403 * v4399)
  t110 = (v4414 >> 0x3c)
  t111 = (v4423 >> 0x20)
  t112 = (v4425 >> (zext<64>(extract<7:0>(v4416)) & 0x3f))
  t113 = (v4439 ^ v4392)
  t114 = (v4432 ^ v4410)
  t115 = (v4448 * v4399)
  t116 = (v4455 ^ v3923)
  t117 = (v4466 ^ v4459)
  t118 = (v4488 - v4339)
  t119 = (v4468 | v4441)
  t120 = concat(extract<63:8>(v4528), ((v4533 == 1) ? 0x1 : 0x0))
  t121 = concat(extract<63:8>(v4528), 0x0)
  t122 = (v4546 ^ v4544)
  t123 = (v4548 * v4544)
  t124 = (v4559 >> 0x3c)
  t125 = (v4568 >> 0x20)
  t126 = (v4570 >> (zext<64>(extract<7:0>(v4561)) & 0x3f))
  t127 = (v4577 ^ v4555)
  t128 = (v4584 * v4544)
  t129 = (v4591 ^ v3923)
  t130 = concat(0x0, ((v4610 == 1) ? 0x1 : 0x0))
  t131 = (v2995 ^ v4636)
  t132 = (v4638 * v4636)
  t133 = (v4649 >> 0x3c)
  t134 = (v4658 >> 0x20)
  t135 = (v4660 >> (zext<64>(extract<7:0>(v4651)) & 0x3f))
  t136 = (v4667 ^ v4645)
  t137 = (v4674 * v4636)
  t138 = (v4681 ^ v3923)
  t139 = (v4692 - v4339)
  t140 = (v4723 + v4702)
  t141 = (v4978 - v4970)
  t142 = (v5173 - v4968)
  t143 = (v5212 + v5204)
  t144 = (v4970 + v5222)
  t145 = (v5240 + v5232)
  t146 = (v5284 - v5277)
  t147 = (v5294 + v5286)
  t148 = (v5333 + v4685)
  t149 = (v5373 + v5365)
  t150 = (v5462 + v2997)
  t151 = (v5454 + v5499)
  t152 = (v5537 - v5488)
  t153 = (v5488 + v3082)
  t154 = (v5325 + v3912)
  t155 = (v5831 + v5254)
  t156 = zext<?>(v5947)
  t157 = zext<?>(v6008)
  t158 = zext<?>(v6099)
  t159 = zext<?>(v6160)
  t160 = zext<?>(v6191)
  t161 = zext<?>(v6222)
  t162 = zext<?>(v6403)
  t163 = zext<?>(v6494)
  t164 = zext<?>(v6555)
  t165 = zext<?>(v6646)
  t166 = (v6699 + v6697)
  t167 = (v6720 + v6697)
  t168 = (v6701 + 0x140003dc3)
  t169 = (v6749 + v6741)
  t170 = (v6813 ^ v6811)
  t171 = concat(0x0, (((~(v6833) & ~(v6837)) == 1) ? 0x1 : 0x0))
  t172 = concat(0x0, (((~(v6863) & ~(v6867)) == 1) ? 0x1 : 0x0))
  t173 = concat(0x0, ((v6893 == 1) ? 0x1 : 0x0))
  t174 = (v6926 - v6815)
  t175 = (v6936 + v6928)
  t176 = (v6899 | v6839)
  t177 = (v6938 * v6946)
  t178 = (v6815 + v6809)
  t179 = (v6957 + v6953)
  t180 = (v7031 ^ v6811)
  t181 = (v7040 - v7033)
  t182 = (v7052 + v7033)
  t183 = (v7079 ^ v6811)
  t184 = (v7088 + v7081)
  t185 = (v7042 + v6918)
  t186 = (v7109 * v6946)
  t187 = (v7132 ^ v6811)
  t188 = (v7134 + v6977)
  t189 = (v7160 - v7141)
  t190 = (v7170 + v7162)
  t191 = (v7172 * v6946)
  t192 = (v7180 + v7141)
  t193 = (v7192 ^ v6811)
  t194 = (v7201 - v6975)
  t195 = (v7205 + v7194)
  t196 = (v7221 + v7213)
  t197 = (v7231 ^ v6811)
  t198 = (v7240 ^ v6811)
  t199 = (v7242 + v6977)
  t200 = (v7260 - v7233)
  t201 = (v7276 + v7268)
  t202 = (v7286 + v7233)
  t203 = (v7278 * v7296)
  t204 = (v7288 + v7298)
  t205 = (v7321 ^ v6811)
  t206 = (v6918 - v7323)
  t207 = (v7338 + v7330)
  t208 = (v7340 * v7296)
  t209 = (v7354 ^ v7352)
  t210 = (v7356 * v7352)
  t211 = (v7367 >> 0x3c)
  t212 = (v7376 >> 0x20)
  t213 = (v7378 >> (zext<64>(extract<7:0>(v7369)) & 0x3f))
  t214 = (v7392 + v7203)
  t215 = (v7394 + v7348)
  t216 = (v7385 ^ v7363)
  t217 = (v7434 * v7352)
  t218 = (v7447 ^ v7445)
  t219 = (v7449 * v7445)
  t220 = (v7460 >> 0x3c)
  t221 = (v7469 >> 0x20)
  t222 = (v7471 >> (zext<64>(extract<7:0>(v7462)) & 0x3f))
  t223 = (v7478 ^ v7456)
  t224 = (v7485 * v7445)
  t225 = (v7492 ^ v7441)
  t226 = (v7516 ^ v7503)
  t227 = (v7518 * v7503)
  t228 = (v7529 >> 0x3c)
  t229 = (v7538 >> 0x20)
  t230 = (v7540 >> (zext<64>(extract<7:0>(v7531)) & 0x3f))
  t231 = (v7554 + v7496)
  t232 = (v7547 ^ v7525)
  t233 = (v7564 * v7503)
  t234 = (v7571 ^ v7441)
  t235 = (v7584 ^ v7582)
  t236 = (v7586 * v7582)
  t237 = (v7597 >> 0x3c)
  t238 = (v7606 >> 0x20)
  t239 = (v7608 >> (zext<64>(extract<7:0>(v7599)) & 0x3f))
  t240 = (v7622 ^ v7575)
  t241 = (v7615 ^ v7593)
  t242 = (v7631 * v7582)
  t243 = (v7638 ^ v7441)
  t244 = (v7649 ^ v7642)
  t245 = (v7658 - v7402)
  t246 = (v7223 * v7296)
  t247 = (v7702 - v7700)
  t248 = (v7704 - v7696)
  t249 = (v7696 + v7700)
  t250 = (v7712 * v6839)
  t251 = (v7651 | v7624)
  t252 = concat(0x0, ((v7766 == 1) ? 0x1 : 0x0))
  t253 = (v6992 ^ v7770)
  t254 = (v7772 * v7770)
  t255 = (v7783 >> 0x3c)
  t256 = (v7792 >> 0x20)
  t257 = (v7794 >> (zext<64>(extract<7:0>(v7785)) & 0x3f))
  t258 = (v7801 ^ v7779)
  t259 = (v7808 * v7770)
  t260 = (v7815 ^ v7441)
  t261 = concat(0x0, ((v7834 == 1) ? 0x1 : 0x0))
  t262 = zext<?>(v7840)
  t263 = (v7852 ^ v7850)
  t264 = (v7854 * v7850)
  t265 = (v7865 >> 0x3c)
  t266 = (v7874 >> 0x20)
  t267 = (v7876 >> (zext<64>(extract<7:0>(v7867)) & 0x3f))
  t268 = (v7848 * v7556)
  t269 = (v7883 ^ v7861)
  t270 = (v7894 * v7850)
  t271 = (v7907 ^ v7905)
  t272 = (v7909 * v7905)
  t273 = (v7920 >> 0x3c)
  t274 = (v7929 >> 0x20)
  t275 = (v7931 >> (zext<64>(extract<7:0>(v7922)) & 0x3f))
  t276 = (v7938 ^ v7916)
  t277 = (v7945 * v7905)
  t278 = (v7956 ^ v7901)
  t279 = (v7967 ^ v7965)
  t280 = (v7969 * v7965)
  t281 = (v7980 >> 0x3c)
  t282 = (v7989 >> 0x20)
  t283 = (v7991 >> (zext<64>(extract<7:0>(v7982)) & 0x3f))
  t284 = (v8005 ^ v7958)
  t285 = (v7998 ^ v7976)
  t286 = (v8014 * v7965)
  t287 = (v8021 ^ v7952)
  t288 = (v8032 ^ v8025)
  t289 = zext<?>(v8043)
  t290 = (v8062 - v7890)
  t291 = (v8064 + 0xc558)
  t292 = (v8085 * v8044)
  t293 = (v8034 | v8007)
  t294 = concat(extract<63:8>(v8097), ((v8102 == 1) ? 0x1 : 0x0))
  t295 = (v8108 ^ v8106)
  t296 = (v8110 * v8106)
  t297 = (v8121 >> 0x3c)
  t298 = (v8130 >> 0x20)
  t299 = (v8132 >> (zext<64>(extract<7:0>(v8123)) & 0x3f))
  t300 = (v8139 ^ v8117)
  t301 = (v8161 * v8106)
  t302 = concat(0x0, ((((~(v6863) & ~(v6867)) == 1) ? 0x1 : 0x0) & ((v8102 == 1) ? 0x1 : 0x0)))
  t303 = (v8168 ^ v7952)
  t304 = concat(0x0, ((v8194 == 1) ? 0x1 : 0x0))
  t305 = zext<?>(v8201)
  t306 = zext<?>(v8204)
  t307 = (v8227 ^ v8225)
  t308 = (v8229 * v8225)
  t309 = (v8240 >> 0x3c)
  t310 = (v8249 >> 0x20)
  t311 = (v8251 >> (zext<64>(extract<7:0>(v8242)) & 0x3f))
  t312 = (v8258 ^ v8236)
  t313 = (v8265 * v8225)
  t314 = (v8272 ^ v7952)
  t315 = (v8093 + v8072)
  t316 = (v8276 - v8283)
  t317 = (v8299 + v8291)
  t318 = (v8301 * v8212)
  t319 = (v8309 + v8283)
  t320 = (v8325 ^ v8323)
  t321 = (v8327 * v8323)
  t322 = (v8338 >> 0x3c)
  t323 = (v8347 >> 0x20)
  t324 = (v8349 >> (zext<64>(extract<7:0>(v8340)) & 0x3f))
  t325 = (v8356 ^ v8334)
  t326 = (v8363 * v8323)
  t327 = (v8370 ^ v7901)
  t328 = (v8383 ^ v8381)
  t329 = (v8385 * v8381)
  t330 = (v8396 >> 0x3c)
  t331 = (v8405 >> 0x20)
  t332 = (v8407 >> (zext<64>(extract<7:0>(v8398)) & 0x3f))
  t333 = (v8421 ^ v8374)
  t334 = (v8414 ^ v8392)
  t335 = (v8430 * v8381)
  t336 = (v8437 ^ v7901)
  t337 = (v8448 ^ v8441)
  t338 = zext<?>(v8459)
  t339 = concat(extract<63:8>(v8460), (extract<7:0>(v8457) & (((~(v6833) & ~(v6837)) == 1) ? 0x1 : 0x0)))
  t340 = (v8471 - v8321)
  t341 = zext<?>(v8493)
  t342 = (v8473 * v8494)
  t343 = (v8450 | v8423)
  t344 = concat(extract<63:8>(v8513), ((v8518 == 1) ? 0x1 : 0x0))
  t345 = concat(extract<63:8>(v8513), (((v8518 == 1) ? 0x1 : 0x0) & (((~(v6833) & ~(v6837)) == 1) ? 0x1 : 0x0)))
  t346 = (v8531 ^ v8529)
  t347 = (v8533 * v8529)
  t348 = (v8544 >> 0x3c)
  t349 = (v8553 >> 0x20)
  t350 = (v8555 >> (zext<64>(extract<7:0>(v8546)) & 0x3f))
  t351 = (v8562 ^ v8540)
  t352 = (v8569 * v8529)
  t353 = (v8576 ^ v7901)
  t354 = concat(0x0, ((v8595 == 1) ? 0x1 : 0x0))
  t355 = zext<?>(v8602)
  t356 = zext<?>(v8605)
  t357 = (v6973 ^ v8624)
  t358 = (v8626 * v8624)
  t359 = (v8637 >> 0x3c)
  t360 = (v8646 >> 0x20)
  t361 = (v8648 >> (zext<64>(extract<7:0>(v8639)) & 0x3f))
  t362 = (v8655 ^ v8633)
  t363 = (v8662 * v8624)
  t364 = (v8669 ^ v7901)
  t365 = (v8680 - v8321)
  t366 = (v8682 - v8511)
  t367 = (v8711 + v8690)
  t368 = (v8713 * v8606)
  t369 = zext<?>(v8943)
  t370 = concat(extract<63:8>(v8457), (((~(v8729) & ~(v8733)) == 1) ? 0x1 : 0x0))
  t371 = concat(extract<63:8>(v8944), (extract<7:0>(v8457) & (((~(v8729) & ~(v8733)) == 1) ? 0x1 : 0x0)))
  t372 = (v8698 + v8721)
  t373 = (v8955 + v8957)
  t374 = (v8967 - v8959)
  t375 = zext<?>(v8978)
  t376 = (v8969 * v8979)
  t377 = concat(extract<63:8>(v8785), 0x0)
  t378 = (v9164 - v8957)
  t379 = (v9171 - v8511)
  t380 = (v9179 - v8721)
  t381 = (v9187 - v8992)
  t382 = (v9203 + v9195)
  t383 = (v8959 + v9213)
  t384 = (v9215 + v8992)
  t385 = (v9231 + v9223)
  t386 = (v9264 ^ v9266)
  t387 = (v9275 - v9268)
  t388 = (v9285 + v9277)
  t389 = (v9295 ^ v9266)
  t390 = (v9304 + v6977)
  t391 = (v9314 + v9306)
  t392 = (v9306 - v9297)
  t393 = (v9332 + v9324)
  t394 = (v9324 + v8673)
  t395 = (v9334 * v9350)
  t396 = (v9342 - v9352)
  t397 = (v9364 + v9356)
  t398 = (v9366 * v9374)
  t399 = (v9374 | v9350)
  t400 = (v9387 ^ v9266)
  t401 = (v9396 ^ v9266)
  t402 = concat(extract<63:8>(v9266), ~(extract<7:0>(v9266)))
  t403 = zext<?>(v9408)
  t404 = zext<?>(v9411)
  t405 = (v9412 | v6899)
  t406 = (v9446 + v9268)
  t407 = (v9456 + v6975)
  t408 = (v9419 | v9466)
  t409 = (v9468 | v9380)
  t410 = (v9458 * v9475)
  t411 = (v9475 | v9428)
  t412 = (v9287 * v9486)
  t413 = (v9448 + v9493)
  t414 = (v9531 - v9482)
  t415 = (v9482 + v7060)
  t416 = (v9533 * v9428)
  t417 = (v9541 + v9549)
  t418 = (v9576 - v9389)
  t419 = (v9594 + v9592)
  t420 = (v9596 * v9486)
  t421 = (v9389 + v9572)
  t422 = (v9616 + v9608)
  t423 = (v9618 + v9604)
  t424 = (v9398 - v9645)
  t425 = (v9655 + v9647)
  t426 = (v9657 * v9380)
  t427 = (v9665 + v9645)
  t428 = (v9352 + v9297)
  t429 = (v9696 + v9688)
  t430 = (v9698 + v9376)
  t431 = (v9316 + v7890)
  t432 = (v9466 | v8044)
  t433 = (v9751 * v9744)
  t434 = (v9744 * v9757)
  t435 = (v9763 + v9759)
  t436 = (v9765 * v9380)
  t437 = (v9759 - v9773)
  t438 = (v9785 + v9777)
  t439 = (v9787 * v9428)
  t440 = (v9753 + v6977)
  t441 = (v9799 + v9773)
  t442 = (v9807 + v9795)
  t443 = (v9823 + v9815)
  t444 = (v9825 + v9245)
  t445 = extract<63:56>(v2048)
  t446 = extract<55:48>(v2048)
  t447 = extract<47:40>(v2048)
  t448 = extract<39:32>(v2048)
  t449 = extract<31:24>(v2048)
  t450 = extract<23:16>(v2048)
  t451 = extract<15:8>(v2048)
  t452 = extract<63:56>(v2050)
  t453 = extract<55:48>(v2050)
  t454 = extract<47:40>(v2050)
  t455 = extract<39:32>(v2050)
  t456 = extract<31:24>(v2050)
  t457 = extract<23:16>(v2050)
  t458 = extract<15:8>(v2050)
  t459 = extract<63:56>(v2054)
  t460 = extract<55:48>(v2054)
  t461 = extract<47:40>(v2054)
  t462 = extract<39:32>(v2054)
  t463 = extract<31:24>(v2054)
  t464 = extract<23:16>(v2054)
  t465 = extract<15:8>(v2054)
  t466 = extract<63:56>(v2058)
  t467 = extract<55:48>(v2058)
  t468 = extract<47:40>(v2058)
  t469 = extract<39:32>(v2058)
  t470 = extract<31:24>(v2058)
  t471 = extract<23:16>(v2058)
  t472 = extract<15:8>(v2058)
  t473 = extract<63:56>(v2056)
  t474 = extract<55:48>(v2056)
  t475 = extract<47:40>(v2056)
  t476 = extract<39:32>(v2056)
  t477 = extract<31:24>(v2056)
  t478 = extract<23:16>(v2056)
  t479 = extract<15:8>(v2056)
  t480 = extract<63:56>(v2051)
  t481 = extract<55:48>(v2051)
  t482 = extract<47:40>(v2051)
  t483 = extract<39:32>(v2051)
  t484 = extract<31:24>(v2051)
  t485 = extract<23:16>(v2051)
  t486 = extract<15:8>(v2051)
  t487 = extract<63:56>(v2053)
  t488 = extract<55:48>(v2053)
  t489 = extract<47:40>(v2053)
  t490 = extract<39:32>(v2053)
  t491 = extract<31:24>(v2053)
  t492 = extract<23:16>(v2053)
  t493 = extract<15:8>(v2053)
  t494 = extract<63:56>(v2055)
  t495 = extract<55:48>(v2055)
  t496 = extract<47:40>(v2055)
  t497 = extract<39:32>(v2055)
  t498 = extract<31:24>(v2055)
  t499 = extract<23:16>(v2055)
  t500 = extract<15:8>(v2055)
  t501 = extract<63:56>(v2057)
  t502 = extract<55:48>(v2057)
  t503 = extract<47:40>(v2057)
  t504 = extract<39:32>(v2057)
  t505 = extract<31:24>(v2057)
  t506 = extract<23:16>(v2057)
  t507 = extract<15:8>(v2057)
  t508 = extract<63:56>(v2403)
  t509 = extract<55:48>(v2403)
  t510 = extract<47:40>(v2403)
  t511 = extract<39:32>(v2403)
  t512 = extract<31:24>(v2403)
  t513 = extract<23:16>(v2403)
  t514 = extract<15:8>(v2403)
  t515 = extract<63:56>(v2059)
  t516 = extract<55:48>(v2059)
  t517 = extract<47:40>(v2059)
  t518 = extract<39:32>(v2059)
  t519 = extract<31:24>(v2059)
  t520 = extract<23:16>(v2059)
  t521 = extract<15:8>(v2059)
  t522 = extract<63:56>(v2049)
  t523 = extract<55:48>(v2049)
  t524 = extract<47:40>(v2049)
  t525 = extract<39:32>(v2049)
  t526 = extract<31:24>(v2049)
  t527 = extract<23:16>(v2049)
  t528 = extract<15:8>(v2049)
  t529 = extract<63:56>(v2818)
  t530 = extract<55:48>(v2818)
  t531 = extract<47:40>(v2818)
  t532 = extract<39:32>(v2818)
  t533 = extract<31:24>(v2818)
  t534 = extract<23:16>(v2818)
  t535 = extract<15:8>(v2818)
  t536 = extract<63:56>(v2997)
  t537 = extract<55:48>(v2997)
  t538 = extract<47:40>(v2997)
  t539 = extract<39:32>(v2997)
  t540 = extract<31:24>(v2997)
  t541 = extract<23:16>(v2997)
  t542 = extract<15:8>(v2997)
  t543 = extract<63:56>(v3742)
  t544 = extract<55:48>(v3742)
  t545 = extract<47:40>(v3742)
  t546 = extract<39:32>(v3742)
  t547 = extract<31:24>(v3742)
  t548 = extract<23:16>(v3742)
  t549 = extract<15:8>(v3742)
  t550 = (v3841 - v3848)
  t551 = (extract<31:0>(v3860) & extract<31:0>(v3790))
  t552 = extract<63:56>(v3912)
  t553 = extract<55:48>(v3912)
  t554 = extract<47:40>(v3912)
  t555 = extract<39:32>(v3912)
  t556 = extract<31:24>(v3912)
  t557 = extract<23:16>(v3912)
  t558 = extract<15:8>(v3912)
  t559 = (v4200 - v4207)
  t560 = extract<63:56>(v4339)
  t561 = extract<55:48>(v4339)
  t562 = extract<47:40>(v4339)
  t563 = extract<39:32>(v4339)
  t564 = extract<31:24>(v4339)
  t565 = extract<23:16>(v4339)
  t566 = extract<15:8>(v4339)
  t567 = (v4595 - v4602)
  t568 = extract<63:56>(v5254)
  t569 = extract<55:48>(v5254)
  t570 = extract<47:40>(v5254)
  t571 = extract<39:32>(v5254)
  t572 = extract<31:24>(v5254)
  t573 = extract<23:16>(v5254)
  t574 = extract<15:8>(v5254)
  t575 = extract<63:56>(v5513)
  t576 = extract<55:48>(v5513)
  t577 = extract<47:40>(v5513)
  t578 = extract<39:32>(v5513)
  t579 = extract<31:24>(v5513)
  t580 = extract<23:16>(v5513)
  t581 = extract<15:8>(v5513)
  t582 = extract<63:56>(v5503)
  t583 = extract<55:48>(v5503)
  t584 = extract<47:40>(v5503)
  t585 = extract<39:32>(v5503)
  t586 = extract<31:24>(v5503)
  t587 = extract<23:16>(v5503)
  t588 = extract<15:8>(v5503)
  t589 = extract<63:56>(v5559)
  t590 = extract<55:48>(v5559)
  t591 = extract<47:40>(v5559)
  t592 = extract<39:32>(v5559)
  t593 = extract<31:24>(v5559)
  t594 = extract<23:16>(v5559)
  t595 = extract<15:8>(v5559)
  t596 = extract<63:56>(v5731)
  t597 = extract<55:48>(v5731)
  t598 = extract<47:40>(v5731)
  t599 = extract<39:32>(v5731)
  t600 = extract<31:24>(v5731)
  t601 = extract<23:16>(v5731)
  t602 = extract<15:8>(v5731)
  t603 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t604 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t605 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t606 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t607 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5641, v5642, v5643, v5644, v5645, v5646, v5647, v5648)
  t608 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t609 = concat(v5568, v5569, v5570, v5571, v5572, v5573, v5574, v5575, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t610 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t611 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t612 = concat(v5527, v5528, v5529, v5530, v5531, v5532, v5533, v5534, v5516, v5517, v5518, v5519, v5520, v5521, v5522, v5523)
  t613 = extract<63:56>(v6701)
  t614 = extract<55:48>(v6701)
  t615 = extract<47:40>(v6701)
  t616 = extract<39:32>(v6701)
  t617 = extract<31:24>(v6701)
  t618 = extract<23:16>(v6701)
  t619 = extract<15:8>(v6701)
  t620 = extract<63:56>(v6722)
  t621 = extract<55:48>(v6722)
  t622 = extract<47:40>(v6722)
  t623 = extract<39:32>(v6722)
  t624 = extract<31:24>(v6722)
  t625 = extract<23:16>(v6722)
  t626 = extract<15:8>(v6722)
  t627 = extract<63:56>(v5857)
  t628 = extract<55:48>(v5857)
  t629 = extract<47:40>(v5857)
  t630 = extract<39:32>(v5857)
  t631 = extract<31:24>(v5857)
  t632 = extract<23:16>(v5857)
  t633 = extract<15:8>(v5857)
  t634 = extract<63:56>(v6783)
  t635 = extract<55:48>(v6783)
  t636 = extract<47:40>(v6783)
  t637 = extract<39:32>(v6783)
  t638 = extract<31:24>(v6783)
  t639 = extract<23:16>(v6783)
  t640 = extract<15:8>(v6783)
  t641 = extract<63:56>(v6796)
  t642 = extract<55:48>(v6796)
  t643 = extract<47:40>(v6796)
  t644 = extract<39:32>(v6796)
  t645 = extract<31:24>(v6796)
  t646 = extract<23:16>(v6796)
  t647 = extract<15:8>(v6796)
  t648 = (v6811 - v6822)
  t649 = (v6811 - v6852)
  t650 = (v6811 - v6882)
  t651 = extract<63:56>(v6975)
  t652 = extract<55:48>(v6975)
  t653 = extract<47:40>(v6975)
  t654 = extract<39:32>(v6975)
  t655 = extract<31:24>(v6975)
  t656 = extract<23:16>(v6975)
  t657 = extract<15:8>(v6975)
  t658 = extract<63:56>(v7060)
  t659 = extract<55:48>(v7060)
  t660 = extract<47:40>(v7060)
  t661 = extract<39:32>(v7060)
  t662 = extract<31:24>(v7060)
  t663 = extract<23:16>(v7060)
  t664 = extract<15:8>(v7060)
  t665 = extract<63:56>(v7042)
  t666 = extract<55:48>(v7042)
  t667 = extract<47:40>(v7042)
  t668 = extract<39:32>(v7042)
  t669 = extract<31:24>(v7042)
  t670 = extract<23:16>(v7042)
  t671 = extract<15:8>(v7042)
  t672 = extract<63:56>(v7090)
  t673 = extract<55:48>(v7090)
  t674 = extract<47:40>(v7090)
  t675 = extract<39:32>(v7090)
  t676 = extract<31:24>(v7090)
  t677 = extract<23:16>(v7090)
  t678 = extract<15:8>(v7090)
  t679 = extract<63:56>(v6811)
  t680 = extract<55:48>(v6811)
  t681 = extract<47:40>(v6811)
  t682 = extract<39:32>(v6811)
  t683 = extract<31:24>(v6811)
  t684 = extract<23:16>(v6811)
  t685 = extract<15:8>(v6811)
  t686 = extract<63:56>(v7302)
  t687 = extract<55:48>(v7302)
  t688 = extract<47:40>(v7302)
  t689 = extract<39:32>(v7302)
  t690 = extract<31:24>(v7302)
  t691 = extract<23:16>(v7302)
  t692 = extract<15:8>(v7302)
  t693 = extract<63:56>(v7415)
  t694 = extract<55:48>(v7415)
  t695 = extract<47:40>(v7415)
  t696 = extract<39:32>(v7415)
  t697 = extract<31:24>(v7415)
  t698 = extract<23:16>(v7415)
  t699 = extract<15:8>(v7415)
  t700 = extract<63:56>(v7660)
  t701 = extract<55:48>(v7660)
  t702 = extract<47:40>(v7660)
  t703 = extract<39:32>(v7660)
  t704 = extract<31:24>(v7660)
  t705 = extract<23:16>(v7660)
  t706 = extract<15:8>(v7660)
  t707 = extract<63:56>(v7720)
  t708 = extract<55:48>(v7720)
  t709 = extract<47:40>(v7720)
  t710 = extract<39:32>(v7720)
  t711 = extract<31:24>(v7720)
  t712 = extract<23:16>(v7720)
  t713 = extract<15:8>(v7720)
  t714 = extract<63:56>(v7739)
  t715 = extract<55:48>(v7739)
  t716 = extract<47:40>(v7739)
  t717 = extract<39:32>(v7739)
  t718 = extract<31:24>(v7739)
  t719 = extract<23:16>(v7739)
  t720 = extract<15:8>(v7739)
  t721 = (v7819 - v7826)
  t722 = (extract<31:0>(v7838) & extract<31:0>(v7768))
  t723 = (extract<31:0>(v8041) & extract<31:0>(v7296))
  t724 = extract<63:56>(v8044)
  t725 = extract<55:48>(v8044)
  t726 = extract<47:40>(v8044)
  t727 = extract<39:32>(v8044)
  t728 = extract<31:24>(v8043)
  t729 = extract<23:16>(v8043)
  t730 = extract<15:8>(v8043)
  t731 = extract<63:56>(v7890)
  t732 = extract<55:48>(v7890)
  t733 = extract<47:40>(v7890)
  t734 = extract<39:32>(v7890)
  t735 = extract<31:24>(v7890)
  t736 = extract<23:16>(v7890)
  t737 = extract<15:8>(v7890)
  t738 = extract<63:56>(v8148)
  t739 = extract<55:48>(v8148)
  t740 = extract<47:40>(v8148)
  t741 = extract<39:32>(v8148)
  t742 = extract<31:24>(v8148)
  t743 = extract<23:16>(v8148)
  t744 = extract<15:8>(v8148)
  t745 = (v8179 - v8186)
  t746 = ((((~(v6863) & ~(v6867)) == 1) ? 0x1 : 0x0) & ((v8102 == 1) ? 0x1 : 0x0))
  t747 = zext<?>(v8200)
  t748 = (extract<31:0>(v8198) & v8201)
  t749 = extract<63:56>(v8205)
  t750 = extract<55:48>(v8205)
  t751 = extract<47:40>(v8205)
  t752 = extract<39:32>(v8205)
  t753 = extract<31:24>(v8204)
  t754 = extract<23:16>(v8204)
  t755 = extract<15:8>(v8204)
  t756 = extract<31:0>(v8457)
  t757 = extract<63:56>(v8321)
  t758 = extract<55:48>(v8321)
  t759 = extract<47:40>(v8321)
  t760 = extract<39:32>(v8321)
  t761 = extract<31:24>(v8321)
  t762 = extract<23:16>(v8321)
  t763 = extract<15:8>(v8321)
  t764 = (extract<7:0>(v8457) & (((~(v6833) & ~(v6837)) == 1) ? 0x1 : 0x0))
  t765 = zext<?>(v8492)
  t766 = extract<63:56>(v8494)
  t767 = extract<55:48>(v8494)
  t768 = extract<47:40>(v8494)
  t769 = extract<39:32>(v8494)
  t770 = extract<31:24>(v8493)
  t771 = extract<23:16>(v8493)
  t772 = extract<15:8>(v8493)
  t773 = (v8580 - v8587)
  t774 = (((v8518 == 1) ? 0x1 : 0x0) & (((~(v6833) & ~(v6837)) == 1) ? 0x1 : 0x0))
  t775 = zext<?>(v8601)
  t776 = (extract<31:0>(v8599) & v8602)
  t777 = extract<63:56>(v8606)
  t778 = extract<55:48>(v8606)
  t779 = extract<47:40>(v8606)
  t780 = extract<39:32>(v8606)
  t781 = extract<31:24>(v8605)
  t782 = extract<23:16>(v8605)
  t783 = extract<15:8>(v8605)
  t784 = extract<63:56>(v8511)
  t785 = extract<55:48>(v8511)
  t786 = extract<47:40>(v8511)
  t787 = extract<39:32>(v8511)
  t788 = extract<31:24>(v8511)
  t789 = extract<23:16>(v8511)
  t790 = extract<15:8>(v8511)
  t791 = (v8457 - v8725)
  t792 = (((~(v8729) & ~(v8733)) == 1) ? 0x1 : 0x0)
  t793 = extract<63:56>(v8781)
  t794 = extract<55:48>(v8781)
  t795 = extract<47:40>(v8781)
  t796 = extract<39:32>(v8781)
  t797 = extract<31:24>(v8781)
  t798 = extract<23:16>(v8781)
  t799 = extract<15:8>(v8781)
  t800 = (extract<7:0>(v8457) & (((~(v8729) & ~(v8733)) == 1) ? 0x1 : 0x0))
  t801 = zext<?>(v8977)
  t802 = extract<63:56>(v8979)
  t803 = extract<55:48>(v8979)
  t804 = extract<47:40>(v8979)
  t805 = extract<39:32>(v8979)
  t806 = extract<31:24>(v8978)
  t807 = extract<23:16>(v8978)
  t808 = extract<15:8>(v8978)
  t809 = extract<63:56>(v9091)
  t810 = extract<55:48>(v9091)
  t811 = extract<47:40>(v9091)
  t812 = extract<39:32>(v9091)
  t813 = extract<31:24>(v9091)
  t814 = extract<23:16>(v9091)
  t815 = extract<15:8>(v9091)
  t816 = extract<63:56>(v9245)
  t817 = extract<55:48>(v9245)
  t818 = extract<47:40>(v9245)
  t819 = extract<39:32>(v9245)
  t820 = extract<31:24>(v9245)
  t821 = extract<23:16>(v9245)
  t822 = extract<15:8>(v9245)
  t823 = ~(extract<7:0>(v9266))
  t824 = zext<?>(v9407)
  t825 = (v9408 & 0x1)
  t826 = extract<63:56>(v9428)
  t827 = extract<55:48>(v9428)
  t828 = extract<47:40>(v9428)
  t829 = extract<39:32>(v9428)
  t830 = extract<63:56>(v9507)
  t831 = extract<55:48>(v9507)
  t832 = extract<47:40>(v9507)
  t833 = extract<39:32>(v9507)
  t834 = extract<31:24>(v9507)
  t835 = extract<23:16>(v9507)
  t836 = extract<15:8>(v9507)
  t837 = extract<63:56>(v9497)
  t838 = extract<55:48>(v9497)
  t839 = extract<47:40>(v9497)
  t840 = extract<39:32>(v9497)
  t841 = extract<31:24>(v9497)
  t842 = extract<23:16>(v9497)
  t843 = extract<15:8>(v9497)
  t844 = extract<63:56>(v9553)
  t845 = extract<55:48>(v9553)
  t846 = extract<47:40>(v9553)
  t847 = extract<39:32>(v9553)
  t848 = extract<31:24>(v9553)
  t849 = extract<23:16>(v9553)
  t850 = extract<15:8>(v9553)
  t851 = extract<63:56>(v9626)
  t852 = extract<55:48>(v9626)
  t853 = extract<47:40>(v9626)
  t854 = extract<39:32>(v9626)
  t855 = extract<31:24>(v9626)
  t856 = extract<23:16>(v9626)
  t857 = extract<15:8>(v9626)
  t858 = extract<63:56>(v9669)
  t859 = extract<55:48>(v9669)
  t860 = extract<47:40>(v9669)
  t861 = extract<39:32>(v9669)
  t862 = extract<31:24>(v9669)
  t863 = extract<23:16>(v9669)
  t864 = extract<15:8>(v9669)
  t865 = extract<63:56>(v9706)
  t866 = extract<55:48>(v9706)
  t867 = extract<47:40>(v9706)
  t868 = extract<39:32>(v9706)
  t869 = extract<31:24>(v9706)
  t870 = extract<23:16>(v9706)
  t871 = extract<15:8>(v9706)
  t872 = extract<63:56>(v9725)
  t873 = extract<55:48>(v9725)
  t874 = extract<47:40>(v9725)
  t875 = extract<39:32>(v9725)
  t876 = extract<31:24>(v9725)
  t877 = extract<23:16>(v9725)
  t878 = extract<15:8>(v9725)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14005c171: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14295c4b4: mov rbp, rsp
    rbp = v2783;

    // 0x14295c4be: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14295c4c9: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14295c4d5: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x14295c4dd: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x14295c541: mov rcx, rax
    rcx = v2934;

    // 0x14295c544: mov rbx, rax
    rbx = v2934;

    // 0x14295c54a: mov rax, rcx
    rax = v2940;

    // 0x14295c55d: or rdi, rsi
    rdi = v2921;

    // 0x14295c560: imul r8, rdi
    r8 = v2960;

    // 0x14295c56a: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x14295c56f: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x14295c577: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x14295c57f: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14295c58b: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x14295c593: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x14295c600: imul r9, rdi
    r9 = v3131;

    // 0x14295c61c: mov r10, rbx
    r10 = v2938;

    // 0x14295c62f: imul rbx, rdi
    rbx = v3194;

    // 0x14295c643: mov r9, r13
    r9 = v2831;

    // 0x14295c646: mov rax, r13
    rax = v2831;

    // 0x14295c649: sub r9, r15
    r9 = t1;

    // 0x14295c64c: add r9, rdi
    r9 = t2;

    // 0x14295c659: add r15, r9
    r15 = t3;

    // 0x14295c69a: mov r13, qword ptr [rbp - 0x20]
    r13 = v2891;

    // 0x14295c6a2: add rdx, r10
    rdx = v3320;

    // 0x14295c6d4: mov r11, rsi
    r11 = v3014;

    // 0x14295c6d7: xor r11, r10
    r11 = t4;

    // 0x14295c6da: imul r11, r10
    r11 = t5;

    // 0x14295c6de: mov rcx, r11
    rcx = v3385;

    // 0x14295c6e1: shr rcx, 0x3c
    rcx = t6;

    // 0x14295c6e5: mov rdi, r11
    rdi = v3385;

    // 0x14295c6e8: shr rdi, 0x20
    rdi = t7;

    // 0x14295c6ec: shr rdi, cl
    rdi = t8;

    // 0x14295c6ef: mov rcx, rdx
    rcx = v3345;

    // 0x14295c6f5: mov rdx, rax
    rdx = v3225;

    // 0x14295c6ff: add rcx, r9
    rcx = v3416;

    // 0x14295c706: xor rdi, r11
    rdi = t9;

    // 0x14295c709: imul rdi, r10
    rdi = t10;

    // 0x14295c717: mov r10, rsi
    r10 = v3014;

    // 0x14295c71a: xor r10, r9
    r10 = t11;

    // 0x14295c71d: imul r10, r9
    r10 = t12;

    // 0x14295c721: mov rcx, r10
    rcx = v3478;

    // 0x14295c724: shr rcx, 0x3c
    rcx = t13;

    // 0x14295c728: mov r11, r10
    r11 = v3478;

    // 0x14295c72b: shr r11, 0x20
    r11 = t14;

    // 0x14295c72f: shr r11, cl
    r11 = t15;

    // 0x14295c732: xor r11, r10
    r11 = t16;

    // 0x14295c735: imul r11, r9
    r11 = t17;

    // 0x14295c739: xor r11, rdi
    r11 = t18;

    // 0x14295c74d: mov r12, rsi
    r12 = v3014;

    // 0x14295c750: xor r12, r14
    r12 = t19;

    // 0x14295c753: imul r12, r14
    r12 = t20;

    // 0x14295c757: mov rcx, r12
    rcx = v3547;

    // 0x14295c75a: shr rcx, 0x3c
    rcx = t21;

    // 0x14295c75e: mov r10, r12
    r10 = v3547;

    // 0x14295c761: shr r10, 0x20
    r10 = t22;

    // 0x14295c765: shr r10, cl
    r10 = t23;

    // 0x14295c772: add r9, r11
    r9 = t24;

    // 0x14295c775: xor r10, r12
    r10 = t25;

    // 0x14295c778: imul r10, r14
    r10 = t26;

    // 0x14295c77c: xor r10, rdi
    r10 = t27;

    // 0x14295c789: mov r14, rsi
    r14 = v3014;

    // 0x14295c78c: xor r14, r11
    r14 = t28;

    // 0x14295c78f: imul r14, r11
    r14 = t29;

    // 0x14295c793: mov rcx, r14
    rcx = v3615;

    // 0x14295c796: shr rcx, 0x3c
    rcx = t30;

    // 0x14295c79a: mov r12, r14
    r12 = v3615;

    // 0x14295c79d: shr r12, 0x20
    r12 = t31;

    // 0x14295c7a1: shr r12, cl
    r12 = t32;

    // 0x14295c7ae: xor rcx, r10
    rcx = t33;

    // 0x14295c7b1: xor r12, r14
    r12 = t34;

    // 0x14295c7b4: imul r12, r11
    r12 = t35;

    // 0x14295c7b8: xor r12, rdi
    r12 = t36;

    // 0x14295c7c5: xor r11, r12
    r11 = t37;

    // 0x14295c7c8: mov rax, qword ptr [rbp - 0x38]
    rax = v3064;

    // 0x14295c7db: mov rax, qword ptr [rbp - 0x48]
    rax = v2997;

    // 0x14295c7e6: sub rdx, rax
    rdx = t38;

    // 0x14295c7e9: sub rdx, r15
    rdx = v3726;

    // 0x14295c7ec: add r15, rax
    r15 = v3722;

    // 0x14295c802: or r11, rcx
    r11 = t39;

    // 0x14295c805: sete r10b
    r10 = t40;

    // 0x14295c813: xor rsi, r11
    rsi = t41;

    // 0x14295c816: imul rsi, r11
    rsi = t42;

    // 0x14295c81a: mov rcx, rsi
    rcx = v3801;

    // 0x14295c81d: shr rcx, 0x3c
    rcx = t43;

    // 0x14295c821: mov r14, rsi
    r14 = v3801;

    // 0x14295c824: shr r14, 0x20
    r14 = t44;

    // 0x14295c828: shr r14, cl
    r14 = t45;

    // 0x14295c82b: xor r14, rsi
    r14 = t46;

    // 0x14295c82e: imul r14, r11
    r14 = t47;

    // 0x14295c832: xor r14, rdi
    r14 = t48;

    // 0x14295c847: sete al
    rax = t49;

    // 0x14295c84a: and eax, r10d
    rax = t50;

    // 0x14295c84d: mov rdx, rax
    rdx = v3863;

    // 0x14295c85a: mov r10, r8
    r10 = v2995;

    // 0x14295c85d: xor r10, rdi
    r10 = t51;

    // 0x14295c860: imul r10, rdi
    r10 = t52;

    // 0x14295c864: mov rcx, r10
    rcx = v3883;

    // 0x14295c867: shr rcx, 0x3c
    rcx = t53;

    // 0x14295c86b: mov rax, r10
    rax = v3883;

    // 0x14295c86e: shr rax, 0x20
    rax = t54;

    // 0x14295c872: shr rax, cl
    rax = t55;

    // 0x14295c875: imul rdx, r9
    rdx = t56;

    // 0x14295c879: xor rax, r10
    rax = t57;

    // 0x14295c87c: imul rax, rdi
    rax = t58;

    // 0x14295c88a: mov r10, r8
    r10 = v2995;

    // 0x14295c88d: xor r10, r9
    r10 = t59;

    // 0x14295c890: imul r10, r9
    r10 = t60;

    // 0x14295c894: mov rcx, r10
    rcx = v3938;

    // 0x14295c897: shr rcx, 0x3c
    rcx = t61;

    // 0x14295c89b: mov rdi, r10
    rdi = v3938;

    // 0x14295c89e: shr rdi, 0x20
    rdi = t62;

    // 0x14295c8a2: shr rdi, cl
    rdi = t63;

    // 0x14295c8a5: xor rdi, r10
    rdi = t64;

    // 0x14295c8a8: imul rdi, r9
    rdi = t65;

    // 0x14295c8ac: mov r9, rdi
    r9 = v3974;

    // 0x14295c8af: xor r9, rax
    r9 = t66;

    // 0x14295c8bc: mov r11, r8
    r11 = v2995;

    // 0x14295c8bf: xor r11, r10
    r11 = t67;

    // 0x14295c8c2: imul r11, r10
    r11 = t68;

    // 0x14295c8c6: mov rcx, r11
    rcx = v3998;

    // 0x14295c8c9: shr rcx, 0x3c
    rcx = t69;

    // 0x14295c8cd: mov r14, r11
    r14 = v3998;

    // 0x14295c8d0: shr r14, 0x20
    r14 = t70;

    // 0x14295c8d4: shr r14, cl
    r14 = t71;

    // 0x14295c8e1: xor rcx, r9
    rcx = t72;

    // 0x14295c8e4: xor r14, r11
    r14 = t73;

    // 0x14295c8e7: imul r14, r10
    r14 = t74;

    // 0x14295c8eb: xor r14, rdi
    r14 = t75;

    // 0x14295c8f8: xor r9, r14
    r9 = t76;

    // 0x14295c8fb: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2833;

    // 0x14295c913: sub r14, rdx
    r14 = t77;

    // 0x14295c916: mov r15, rdx
    r15 = v3912;

    // 0x14295c920: add r14, 0xc558
    r14 = t78;

    // 0x14295c92b: or r9, rcx
    r9 = t79;

    // 0x14295c92e: sete r9b
    r9 = t80;

    // 0x14295c93c: mov r11, r8
    r11 = v2995;

    // 0x14295c93f: xor r11, r10
    r11 = t81;

    // 0x14295c942: imul r11, r10
    r11 = t82;

    // 0x14295c946: mov rcx, r11
    rcx = v4138;

    // 0x14295c949: shr rcx, 0x3c
    rcx = t83;

    // 0x14295c94d: mov r12, r11
    r12 = v4138;

    // 0x14295c950: shr r12, 0x20
    r12 = t84;

    // 0x14295c954: shr r12, cl
    r12 = t85;

    // 0x14295c961: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3082;

    // 0x14295c969: xor r12, r11
    r12 = t86;

    // 0x14295c96c: imul r12, r10
    r12 = t87;

    // 0x14295c973: xor r12, rdi
    r12 = t88;

    // 0x14295c988: sete dl
    rdx = t89;

    // 0x14295c991: mov r9, rdx
    r9 = v4223;

    // 0x14295c9a2: mov rsi, r8
    rsi = v2995;

    // 0x14295c9a5: xor rsi, rdx
    rsi = t90;

    // 0x14295c9a8: imul rsi, rdx
    rsi = t91;

    // 0x14295c9ac: mov rcx, rsi
    rcx = v4254;

    // 0x14295c9af: shr rcx, 0x3c
    rcx = t92;

    // 0x14295c9b3: mov r10, rsi
    r10 = v4254;

    // 0x14295c9b6: shr r10, 0x20
    r10 = t93;

    // 0x14295c9ba: shr r10, cl
    r10 = t94;

    // 0x14295c9bd: xor r10, rsi
    r10 = t95;

    // 0x14295c9c0: imul r10, rdx
    r10 = t96;

    // 0x14295c9c4: xor r10, rdi
    r10 = t97;

    // 0x14295c9c7: add r14, r15
    r14 = v4093;

    // 0x14295c9ca: sub r10, r14
    r10 = t98;

    // 0x14295c9d7: add rcx, r10
    rcx = t99;

    // 0x14295c9de: add rcx, r14
    rcx = v4301;

    // 0x14295c9e1: mov r9, rcx
    r9 = v4331;

    // 0x14295c9ee: mov rdi, r8
    rdi = v2995;

    // 0x14295c9f1: xor rdi, rsi
    rdi = t100;

    // 0x14295c9f4: imul rdi, rsi
    rdi = t101;

    // 0x14295c9f8: mov rcx, rdi
    rcx = v4352;

    // 0x14295c9fb: shr rcx, 0x3c
    rcx = t102;

    // 0x14295c9ff: mov rdx, rdi
    rdx = v4352;

    // 0x14295ca02: shr rdx, 0x20
    rdx = t103;

    // 0x14295ca06: shr rdx, cl
    rdx = t104;

    // 0x14295ca09: xor rdx, rdi
    rdx = t105;

    // 0x14295ca0c: imul rdx, rsi
    rdx = t106;

    // 0x14295ca10: xor rdx, rax
    rdx = t107;

    // 0x14295ca1d: mov rdi, r8
    rdi = v2995;

    // 0x14295ca20: xor rdi, rsi
    rdi = t108;

    // 0x14295ca23: imul rdi, rsi
    rdi = t109;

    // 0x14295ca27: mov rcx, rdi
    rcx = v4410;

    // 0x14295ca2a: shr rcx, 0x3c
    rcx = t110;

    // 0x14295ca2e: mov r10, rdi
    r10 = v4410;

    // 0x14295ca31: shr r10, 0x20
    r10 = t111;

    // 0x14295ca35: shr r10, cl
    r10 = t112;

    // 0x14295ca42: xor rcx, rdx
    rcx = t113;

    // 0x14295ca45: xor r10, rdi
    r10 = t114;

    // 0x14295ca48: imul r10, rsi
    r10 = t115;

    // 0x14295ca4c: xor r10, rax
    r10 = t116;

    // 0x14295ca59: xor rdx, r10
    rdx = t117;

    // 0x14295ca5c: mov r15, qword ptr [rbp - 0x30]
    r15 = v2833;

    // 0x14295ca63: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2861;

    // 0x14295ca74: sub r10, r9
    r10 = t118;

    // 0x14295ca8a: mov r11, r10
    r11 = v4522;

    // 0x14295ca8d: or rdx, rcx
    rdx = t119;

    // 0x14295ca90: sete dl
    rdx = t120;

    // 0x14295ca93: and dl, dil
    rdx = t121;

    // 0x14295caa0: mov rdi, r8
    rdi = v2995;

    // 0x14295caa3: xor rdi, rsi
    rdi = t122;

    // 0x14295caa6: imul rdi, rsi
    rdi = t123;

    // 0x14295caaa: mov rcx, rdi
    rcx = v4555;

    // 0x14295caad: shr rcx, 0x3c
    rcx = t124;

    // 0x14295cab1: mov rbx, rdi
    rbx = v4555;

    // 0x14295cab4: shr rbx, 0x20
    rbx = t125;

    // 0x14295cab8: shr rbx, cl
    rbx = t126;

    // 0x14295cabb: xor rbx, rdi
    rbx = t127;

    // 0x14295cabe: imul rbx, rsi
    rbx = t128;

    // 0x14295cac2: xor rbx, rax
    rbx = t129;

    // 0x14295cad7: sete sil
    rsi = t130;

    // 0x14295caee: xor r8, rdx
    r8 = t131;

    // 0x14295caf1: imul r8, rdx
    r8 = t132;

    // 0x14295caf5: mov rcx, r8
    rcx = v4645;

    // 0x14295caf8: shr rcx, 0x3c
    rcx = t133;

    // 0x14295cafc: mov r10, r8
    r10 = v4645;

    // 0x14295caff: shr r10, 0x20
    r10 = t134;

    // 0x14295cb03: shr r10, cl
    r10 = t135;

    // 0x14295cb06: xor r10, r8
    r10 = t136;

    // 0x14295cb09: imul r10, rdx
    r10 = t137;

    // 0x14295cb0d: xor r10, rax
    r10 = t138;

    // 0x14295cb10: mov rax, r10
    rax = v4685;

    // 0x14295cb13: sub rax, r9
    rax = t139;

    // 0x14295cb16: sub rax, r11
    rax = v4694;

    // 0x14295cb19: mov r14, r11
    r14 = v4526;

    // 0x14295cb2a: add r9, rax
    r9 = t140;

    // 0x14295cb4c: mov r11, qword ptr [rbp - 0x40]
    r11 = v3001;

    // 0x14295cb50: mov rsi, r11
    rsi = v4753;

    // 0x14295cb53: xor rsi, rdx
    rsi = v4751;

    // 0x14295cb5a: mov rcx, rsi
    rcx = v4764;

    // 0x14295cb61: mov rax, rsi
    rax = v4764;

    // 0x14295cb6b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3324;

    // 0x14295cb6f: mov r8, qword ptr [rbp - 0x88]
    r8 = v3742;

    // 0x14295cb76: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3761;

    // 0x14295cb8f: mov rsi, r11
    rsi = v4753;

    // 0x14295cb92: xor rsi, rdx
    rsi = v4821;

    // 0x14295cb99: mov rcx, rsi
    rcx = v4832;

    // 0x14295cba0: mov r13, rsi
    r13 = v4832;

    // 0x14295cbcb: mov rdx, r11
    rdx = v4753;

    // 0x14295cbce: xor rdx, rax
    rdx = v4888;

    // 0x14295cbd5: mov rcx, rdx
    rcx = v4899;

    // 0x14295cbdc: mov r12, rdx
    r12 = v4899;

    // 0x14295cc0b: mov r14, qword ptr [rbp - 0x70]
    r14 = v4339;

    // 0x14295cc0f: add rsi, r14
    rsi = v4968;

    // 0x14295cc1c: sub rdi, rsi
    rdi = t141;

    // 0x14295cc3b: mov rdx, r11
    rdx = v4753;

    // 0x14295cc3e: xor rdx, r8
    rdx = v5014;

    // 0x14295cc45: mov rcx, rdx
    rcx = v5025;

    // 0x14295cc4c: mov rax, rdx
    rax = v5025;

    // 0x14295cc7d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3437;

    // 0x14295cc9d: xor r11, rax
    r11 = v5124;

    // 0x14295cca4: mov rcx, r11
    rcx = v5133;

    // 0x14295ccab: mov r8, r11
    r8 = v5133;

    // 0x14295ccb2: shr r8, cl
    r8 = v5148;

    // 0x14295ccbf: sub r8, r14
    r8 = t142;

    // 0x14295ccc2: sub r8, qword ptr [rbp - 0x68]
    r8 = v5180;

    // 0x14295ccc6: sub r8, r9
    r8 = v5188;

    // 0x14295ccc9: sub r8, rdi
    r8 = v5196;

    // 0x14295ccd6: add rax, r8
    rax = t143;

    // 0x14295ccd9: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2805;

    // 0x14295cce0: add rsi, r9
    rsi = t144;

    // 0x14295cce3: add rsi, rdi
    rsi = v5224;

    // 0x14295ccf0: add rcx, rsi
    rcx = t145;

    // 0x14295ccf7: add rcx, rax
    rcx = v5242;

    // 0x14295cd08: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2833;

    // 0x14295cd0f: mov rax, qword ptr [rbp - 0xc0]
    rax = v2818;

    // 0x14295cd16: sub rax, r11
    rax = t146;

    // 0x14295cd23: add rdx, rax
    rdx = t147;

    // 0x14295cd33: mov rdi, r9
    rdi = v5222;

    // 0x14295cd57: add rdi, r10
    rdi = t148;

    // 0x14295cd5a: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4509;

    // 0x14295cd65: sub rdi, r9
    rdi = v5351;

    // 0x14295cd72: add rsi, rdi
    rsi = t149;

    // 0x14295cd75: mov r14, qword ptr [rbp - 0x78]
    r14 = v4618;

    // 0x14295cd7d: or r14, rcx
    r14 = v5359;

    // 0x14295cda4: or r10, qword ptr [rbp - 0xc8]
    r10 = v2921;

    // 0x14295cdab: mov rax, qword ptr [rbp - 0x10]
    rax = v4988;

    // 0x14295cdaf: or rax, r15
    rax = v5117;

    // 0x14295cdc3: mov r11, qword ptr [rbp - 0x38]
    r11 = v3682;

    // 0x14295cdc7: add r11, qword ptr [rbp - 0x48]
    r11 = t150;

    // 0x14295cdcb: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4223;

    // 0x14295cdcf: or r10, rcx
    r10 = v5425;

    // 0x14295cdd2: or r10, r14
    r10 = v5474;

    // 0x14295cdd5: imul r11, r10
    r11 = v5464;

    // 0x14295cdd9: or r10, rax
    r10 = v5481;

    // 0x14295cddc: imul rdx, r10
    rdx = v5296;

    // 0x14295cde0: add rbx, rdx
    rbx = t151;

    // 0x14295cde3: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2673;

    // 0x14295cdea: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5254;

    // 0x14295cdf9: sub rdx, r11
    rdx = t152;

    // 0x14295cdfc: add r11, qword ptr [rbp - 0x58]
    r11 = t153;

    // 0x14295ce04: add r11, rdx
    r11 = v5547;

    // 0x14295ce0e: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3225;

    // 0x14295ce15: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3001;

    // 0x14295ce1f: mov rbx, rdx
    rbx = v5590;

    // 0x14295ce2f: imul rdx, r10
    rdx = v5602;

    // 0x14295ce4d: mov rax, qword ptr [rbp - 0x28]
    rax = v5100;

    // 0x14295ce51: sub r13, rax
    r13 = v5407;

    // 0x14295ce65: add rdx, rax
    rdx = v5651;

    // 0x14295ce6f: add r9, r12
    r9 = v5306;

    // 0x14295ce7f: add rdx, rsi
    rdx = v5704;

    // 0x14295ce89: add r8, qword ptr [rbp - 0x98]
    r8 = t154;

    // 0x14295ce97: or rcx, qword ptr [rbp - 0xa0]
    rcx = v4065;

    // 0x14295cec4: add rdx, rcx
    rdx = v5769;

    // 0x14295cecb: sub rcx, rdx
    rcx = v5765;

    // 0x14295ced8: add rsi, rcx
    rsi = v5791;

    // 0x14295cee0: add rax, qword ptr [rbp - 0x60]
    rax = v2999;

    // 0x14295cee4: add rax, rdx
    rax = v5805;

    // 0x14295cee7: add rax, rsi
    rax = v5813;

    // 0x14295cef7: add rdx, qword ptr [rbp - 0x18]
    rdx = t155;

    // 0x14295cefb: mov r12, r15
    r12 = v5511;

    // 0x14295cf05: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v5712;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v5731;

    // 0x14038d65a: mov rsp, r12
    rsp = v5847;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t156;
    zmm0 = t157;
    zmm0 = t158;
    zmm0 = t159;
    zmm0 = t160;
    zmm0 = t161;
    zmm0 = t162;
    zmm0 = t163;
    zmm0 = t164;
    zmm0 = t165;

    // 0x14038d691: mov r12, rsp
    r12 = v6669;

    // 0x1417d3615: mov rax, qword ptr [r12]
    rax = v5513;

    // 0x1417d3623: add rcx, rax
    rcx = t166;

    // 0x1417d3634: add rdx, rax
    rdx = t167;

    // 0x1417d363f: add rcx, qword ptr [r12 + 0xc0]
    rcx = t168;

    // 0x1417d3651: add rax, rcx
    rax = t169;

    // 0x14295c4b4: mov rbp, rsp
    rbp = v6761;

    // 0x14295c4be: mov rax, qword ptr [r12]
    rax = v6701;

    // 0x14295c4c9: mov rax, qword ptr [r12 + 8]
    rax = v5503;

    // 0x14295c4dd: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v6722;

    // 0x14295c4ef: xor rdx, r14
    rdx = t170;

    // 0x14295c501: seta sil
    rsi = t171;

    // 0x14295c518: seta dil
    rdi = t172;

    // 0x14295c52f: setb dil
    rdi = t173;

    // 0x14295c541: mov rcx, rax
    rcx = v6912;

    // 0x14295c544: mov rbx, rax
    rbx = v6912;

    // 0x14295c54a: mov rax, rcx
    rax = v6918;

    // 0x14295c54d: sub rax, rdx
    rax = t174;

    // 0x14295c55a: add r8, rax
    r8 = t175;

    // 0x14295c55d: or rdi, rsi
    rdi = t176;

    // 0x14295c560: imul r8, rdi
    r8 = t177;

    // 0x14295c564: add rdx, r13
    rdx = t178;

    // 0x14295c567: add rdx, r8
    rdx = t179;

    // 0x14295c56a: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x14295c56f: mov r15, qword ptr [r12 + 0x88]
    r15 = v5559;

    // 0x14295c58b: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x14295c5bb: xor rdx, r14
    rdx = t180;

    // 0x14295c5c8: sub r9, rdx
    r9 = t181;

    // 0x14295c5d8: add rax, rdx
    rax = t182;

    // 0x14295c5e9: xor rdx, r14
    rdx = t183;

    // 0x14295c5f6: add r10, rdx
    r10 = t184;

    // 0x14295c5fd: add r9, rcx
    r9 = t185;

    // 0x14295c600: imul r9, rdi
    r9 = t186;

    // 0x14295c612: xor r9, r14
    r9 = t187;

    // 0x14295c615: add r9, r11
    r9 = t188;

    // 0x14295c61c: mov r10, rbx
    r10 = v6916;

    // 0x14295c61f: sub r10, r9
    r10 = t189;

    // 0x14295c62c: add rbx, r10
    rbx = t190;

    // 0x14295c62f: imul rbx, rdi
    rbx = t191;

    // 0x14295c633: add rbx, r9
    rbx = t192;

    // 0x14295c640: xor rdi, r14
    rdi = t193;

    // 0x14295c643: mov r9, r13
    r9 = v6809;

    // 0x14295c646: mov rax, r13
    rax = v6809;

    // 0x14295c649: sub r9, r15
    r9 = t194;

    // 0x14295c64c: add r9, rdi
    r9 = t195;

    // 0x14295c659: add r15, r9
    r15 = t196;

    // 0x14295c666: xor rdi, r14
    rdi = t197;

    // 0x14295c673: xor r9, r14
    r9 = t198;

    // 0x14295c67a: add r9, r11
    r9 = t199;

    // 0x14295c67d: sub r9, rdi
    r9 = t200;

    // 0x14295c68a: add r10, r9
    r10 = t201;

    // 0x14295c697: add rdx, rdi
    rdx = t202;

    // 0x14295c69a: mov r13, qword ptr [rbp - 0x20]
    r13 = v6869;

    // 0x14295c69e: imul r10, r13
    r10 = t203;

    // 0x14295c6a2: add rdx, r10
    rdx = t204;

    // 0x14295c6b3: xor rdx, r14
    rdx = t205;

    // 0x14295c6b6: sub rcx, rdx
    rcx = t206;

    // 0x14295c6c3: add r9, rcx
    r9 = t207;

    // 0x14295c6c6: imul r9, r13
    r9 = t208;

    // 0x14295c6d4: mov r11, rsi
    r11 = v6992;

    // 0x14295c6d7: xor r11, r10
    r11 = t209;

    // 0x14295c6da: imul r11, r10
    r11 = t210;

    // 0x14295c6de: mov rcx, r11
    rcx = v7363;

    // 0x14295c6e1: shr rcx, 0x3c
    rcx = t211;

    // 0x14295c6e5: mov rdi, r11
    rdi = v7363;

    // 0x14295c6e8: shr rdi, 0x20
    rdi = t212;

    // 0x14295c6ec: shr rdi, cl
    rdi = t213;

    // 0x14295c6ef: mov rcx, rdx
    rcx = v7323;

    // 0x14295c6f2: add rcx, rax
    rcx = t214;

    // 0x14295c6f5: mov rdx, rax
    rdx = v7203;

    // 0x14295c6ff: add rcx, r9
    rcx = t215;

    // 0x14295c706: xor rdi, r11
    rdi = t216;

    // 0x14295c709: imul rdi, r10
    rdi = t217;

    // 0x14295c717: mov r10, rsi
    r10 = v6992;

    // 0x14295c71a: xor r10, r9
    r10 = t218;

    // 0x14295c71d: imul r10, r9
    r10 = t219;

    // 0x14295c721: mov rcx, r10
    rcx = v7456;

    // 0x14295c724: shr rcx, 0x3c
    rcx = t220;

    // 0x14295c728: mov r11, r10
    r11 = v7456;

    // 0x14295c72b: shr r11, 0x20
    r11 = t221;

    // 0x14295c72f: shr r11, cl
    r11 = t222;

    // 0x14295c732: xor r11, r10
    r11 = t223;

    // 0x14295c735: imul r11, r9
    r11 = t224;

    // 0x14295c739: xor r11, rdi
    r11 = t225;

    // 0x14295c74d: mov r12, rsi
    r12 = v6992;

    // 0x14295c750: xor r12, r14
    r12 = t226;

    // 0x14295c753: imul r12, r14
    r12 = t227;

    // 0x14295c757: mov rcx, r12
    rcx = v7525;

    // 0x14295c75a: shr rcx, 0x3c
    rcx = t228;

    // 0x14295c75e: mov r10, r12
    r10 = v7525;

    // 0x14295c761: shr r10, 0x20
    r10 = t229;

    // 0x14295c765: shr r10, cl
    r10 = t230;

    // 0x14295c772: add r9, r11
    r9 = t231;

    // 0x14295c775: xor r10, r12
    r10 = t232;

    // 0x14295c778: imul r10, r14
    r10 = t233;

    // 0x14295c77c: xor r10, rdi
    r10 = t234;

    // 0x14295c789: mov r14, rsi
    r14 = v6992;

    // 0x14295c78c: xor r14, r11
    r14 = t235;

    // 0x14295c78f: imul r14, r11
    r14 = t236;

    // 0x14295c793: mov rcx, r14
    rcx = v7593;

    // 0x14295c796: shr rcx, 0x3c
    rcx = t237;

    // 0x14295c79a: mov r12, r14
    r12 = v7593;

    // 0x14295c79d: shr r12, 0x20
    r12 = t238;

    // 0x14295c7a1: shr r12, cl
    r12 = t239;

    // 0x14295c7ae: xor rcx, r10
    rcx = t240;

    // 0x14295c7b1: xor r12, r14
    r12 = t241;

    // 0x14295c7b4: imul r12, r11
    r12 = t242;

    // 0x14295c7b8: xor r12, rdi
    r12 = t243;

    // 0x14295c7c5: xor r11, r12
    r11 = t244;

    // 0x14295c7c8: mov rax, qword ptr [rbp - 0x38]
    rax = v7042;

    // 0x14295c7cc: sub rax, rdx
    rax = t245;

    // 0x14295c7d7: imul r15, r13
    r15 = t246;

    // 0x14295c7db: mov rax, qword ptr [rbp - 0x48]
    rax = v6975;

    // 0x14295c7e6: sub rdx, rax
    rdx = t247;

    // 0x14295c7e9: sub rdx, r15
    rdx = t248;

    // 0x14295c7ec: add r15, rax
    r15 = t249;

    // 0x14295c7f6: imul rdx, qword ptr [rbp - 0x10]
    rdx = t250;

    // 0x14295c802: or r11, rcx
    r11 = t251;

    // 0x14295c805: sete r10b
    r10 = t252;

    // 0x14295c813: xor rsi, r11
    rsi = t253;

    // 0x14295c816: imul rsi, r11
    rsi = t254;

    // 0x14295c81a: mov rcx, rsi
    rcx = v7779;

    // 0x14295c81d: shr rcx, 0x3c
    rcx = t255;

    // 0x14295c821: mov r14, rsi
    r14 = v7779;

    // 0x14295c824: shr r14, 0x20
    r14 = t256;

    // 0x14295c828: shr r14, cl
    r14 = t257;

    // 0x14295c82b: xor r14, rsi
    r14 = t258;

    // 0x14295c82e: imul r14, r11
    r14 = t259;

    // 0x14295c832: xor r14, rdi
    r14 = t260;

    // 0x14295c847: sete al
    rax = t261;

    // 0x14295c84a: and eax, r10d
    rax = t262;

    // 0x14295c84d: mov rdx, rax
    rdx = v7841;

    // 0x14295c85a: mov r10, r8
    r10 = v6973;

    // 0x14295c85d: xor r10, rdi
    r10 = t263;

    // 0x14295c860: imul r10, rdi
    r10 = t264;

    // 0x14295c864: mov rcx, r10
    rcx = v7861;

    // 0x14295c867: shr rcx, 0x3c
    rcx = t265;

    // 0x14295c86b: mov rax, r10
    rax = v7861;

    // 0x14295c86e: shr rax, 0x20
    rax = t266;

    // 0x14295c872: shr rax, cl
    rax = t267;

    // 0x14295c875: imul rdx, r9
    rdx = t268;

    // 0x14295c879: xor rax, r10
    rax = t269;

    // 0x14295c87c: imul rax, rdi
    rax = t270;

    // 0x14295c88a: mov r10, r8
    r10 = v6973;

    // 0x14295c88d: xor r10, r9
    r10 = t271;

    // 0x14295c890: imul r10, r9
    r10 = t272;

    // 0x14295c894: mov rcx, r10
    rcx = v7916;

    // 0x14295c897: shr rcx, 0x3c
    rcx = t273;

    // 0x14295c89b: mov rdi, r10
    rdi = v7916;

    // 0x14295c89e: shr rdi, 0x20
    rdi = t274;

    // 0x14295c8a2: shr rdi, cl
    rdi = t275;

    // 0x14295c8a5: xor rdi, r10
    rdi = t276;

    // 0x14295c8a8: imul rdi, r9
    rdi = t277;

    // 0x14295c8ac: mov r9, rdi
    r9 = v7952;

    // 0x14295c8af: xor r9, rax
    r9 = t278;

    // 0x14295c8bc: mov r11, r8
    r11 = v6973;

    // 0x14295c8bf: xor r11, r10
    r11 = t279;

    // 0x14295c8c2: imul r11, r10
    r11 = t280;

    // 0x14295c8c6: mov rcx, r11
    rcx = v7976;

    // 0x14295c8c9: shr rcx, 0x3c
    rcx = t281;

    // 0x14295c8cd: mov r14, r11
    r14 = v7976;

    // 0x14295c8d0: shr r14, 0x20
    r14 = t282;

    // 0x14295c8d4: shr r14, cl
    r14 = t283;

    // 0x14295c8e1: xor rcx, r9
    rcx = t284;

    // 0x14295c8e4: xor r14, r11
    r14 = t285;

    // 0x14295c8e7: imul r14, r10
    r14 = t286;

    // 0x14295c8eb: xor r14, rdi
    r14 = t287;

    // 0x14295c8f8: xor r9, r14
    r9 = t288;

    // 0x14295c8fb: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6811;

    // 0x14295c8ff: and esi, r13d
    rsi = t289;

    // 0x14295c913: sub r14, rdx
    r14 = t290;

    // 0x14295c916: mov r15, rdx
    r15 = v7890;

    // 0x14295c920: add r14, 0xc558
    r14 = t291;

    // 0x14295c927: imul r14, rsi
    r14 = t292;

    // 0x14295c92b: or r9, rcx
    r9 = t293;

    // 0x14295c92e: sete r9b
    r9 = t294;

    // 0x14295c93c: mov r11, r8
    r11 = v6973;

    // 0x14295c93f: xor r11, r10
    r11 = t295;

    // 0x14295c942: imul r11, r10
    r11 = t296;

    // 0x14295c946: mov rcx, r11
    rcx = v8117;

    // 0x14295c949: shr rcx, 0x3c
    rcx = t297;

    // 0x14295c94d: mov r12, r11
    r12 = v8117;

    // 0x14295c950: shr r12, 0x20
    r12 = t298;

    // 0x14295c954: shr r12, cl
    r12 = t299;

    // 0x14295c961: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7060;

    // 0x14295c969: xor r12, r11
    r12 = t300;

    // 0x14295c96c: imul r12, r10
    r12 = t301;

    // 0x14295c970: and r13b, r9b
    r13 = t302;

    // 0x14295c973: xor r12, rdi
    r12 = t303;

    // 0x14295c988: sete dl
    rdx = t304;

    // 0x14295c98b: movzx ecx, r13b
    rcx = t305;

    // 0x14295c98f: and edx, ecx
    rdx = t306;

    // 0x14295c991: mov r9, rdx
    r9 = v8205;

    // 0x14295c9a2: mov rsi, r8
    rsi = v6973;

    // 0x14295c9a5: xor rsi, rdx
    rsi = t307;

    // 0x14295c9a8: imul rsi, rdx
    rsi = t308;

    // 0x14295c9ac: mov rcx, rsi
    rcx = v8236;

    // 0x14295c9af: shr rcx, 0x3c
    rcx = t309;

    // 0x14295c9b3: mov r10, rsi
    r10 = v8236;

    // 0x14295c9b6: shr r10, 0x20
    r10 = t310;

    // 0x14295c9ba: shr r10, cl
    r10 = t311;

    // 0x14295c9bd: xor r10, rsi
    r10 = t312;

    // 0x14295c9c0: imul r10, rdx
    r10 = t313;

    // 0x14295c9c4: xor r10, rdi
    r10 = t314;

    // 0x14295c9c7: add r14, r15
    r14 = t315;

    // 0x14295c9ca: sub r10, r14
    r10 = t316;

    // 0x14295c9d7: add rcx, r10
    rcx = t317;

    // 0x14295c9da: imul rcx, r9
    rcx = t318;

    // 0x14295c9de: add rcx, r14
    rcx = t319;

    // 0x14295c9e1: mov r9, rcx
    r9 = v8313;

    // 0x14295c9ee: mov rdi, r8
    rdi = v6973;

    // 0x14295c9f1: xor rdi, rsi
    rdi = t320;

    // 0x14295c9f4: imul rdi, rsi
    rdi = t321;

    // 0x14295c9f8: mov rcx, rdi
    rcx = v8334;

    // 0x14295c9fb: shr rcx, 0x3c
    rcx = t322;

    // 0x14295c9ff: mov rdx, rdi
    rdx = v8334;

    // 0x14295ca02: shr rdx, 0x20
    rdx = t323;

    // 0x14295ca06: shr rdx, cl
    rdx = t324;

    // 0x14295ca09: xor rdx, rdi
    rdx = t325;

    // 0x14295ca0c: imul rdx, rsi
    rdx = t326;

    // 0x14295ca10: xor rdx, rax
    rdx = t327;

    // 0x14295ca1d: mov rdi, r8
    rdi = v6973;

    // 0x14295ca20: xor rdi, rsi
    rdi = t328;

    // 0x14295ca23: imul rdi, rsi
    rdi = t329;

    // 0x14295ca27: mov rcx, rdi
    rcx = v8392;

    // 0x14295ca2a: shr rcx, 0x3c
    rcx = t330;

    // 0x14295ca2e: mov r10, rdi
    r10 = v8392;

    // 0x14295ca31: shr r10, 0x20
    r10 = t331;

    // 0x14295ca35: shr r10, cl
    r10 = t332;

    // 0x14295ca42: xor rcx, rdx
    rcx = t333;

    // 0x14295ca45: xor r10, rdi
    r10 = t334;

    // 0x14295ca48: imul r10, rsi
    r10 = t335;

    // 0x14295ca4c: xor r10, rax
    r10 = t336;

    // 0x14295ca59: xor rdx, r10
    rdx = t337;

    // 0x14295ca5c: mov r15, qword ptr [rbp - 0x30]
    r15 = v6811;

    // 0x14295ca60: mov esi, r15d
    rsi = t338;

    // 0x14295ca63: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6839;

    // 0x14295ca67: and sil, dil
    rsi = t339;

    // 0x14295ca74: sub r10, r9
    r10 = t340;

    // 0x14295ca7b: movzx esi, sil
    rsi = t341;

    // 0x14295ca86: imul r10, rsi
    r10 = t342;

    // 0x14295ca8a: mov r11, r10
    r11 = v8507;

    // 0x14295ca8d: or rdx, rcx
    rdx = t343;

    // 0x14295ca90: sete dl
    rdx = t344;

    // 0x14295ca93: and dl, dil
    rdx = t345;

    // 0x14295caa0: mov rdi, r8
    rdi = v6973;

    // 0x14295caa3: xor rdi, rsi
    rdi = t346;

    // 0x14295caa6: imul rdi, rsi
    rdi = t347;

    // 0x14295caaa: mov rcx, rdi
    rcx = v8540;

    // 0x14295caad: shr rcx, 0x3c
    rcx = t348;

    // 0x14295cab1: mov rbx, rdi
    rbx = v8540;

    // 0x14295cab4: shr rbx, 0x20
    rbx = t349;

    // 0x14295cab8: shr rbx, cl
    rbx = t350;

    // 0x14295cabb: xor rbx, rdi
    rbx = t351;

    // 0x14295cabe: imul rbx, rsi
    rbx = t352;

    // 0x14295cac2: xor rbx, rax
    rbx = t353;

    // 0x14295cad7: sete sil
    rsi = t354;

    // 0x14295cadb: movzx ecx, dl
    rcx = t355;

    // 0x14295cade: and esi, ecx
    rsi = t356;

    // 0x14295caee: xor r8, rdx
    r8 = t357;

    // 0x14295caf1: imul r8, rdx
    r8 = t358;

    // 0x14295caf5: mov rcx, r8
    rcx = v8633;

    // 0x14295caf8: shr rcx, 0x3c
    rcx = t359;

    // 0x14295cafc: mov r10, r8
    r10 = v8633;

    // 0x14295caff: shr r10, 0x20
    r10 = t360;

    // 0x14295cb03: shr r10, cl
    r10 = t361;

    // 0x14295cb06: xor r10, r8
    r10 = t362;

    // 0x14295cb09: imul r10, rdx
    r10 = t363;

    // 0x14295cb0d: xor r10, rax
    r10 = t364;

    // 0x14295cb10: mov rax, r10
    rax = v8673;

    // 0x14295cb13: sub rax, r9
    rax = t365;

    // 0x14295cb16: sub rax, r11
    rax = t366;

    // 0x14295cb19: mov r14, r11
    r14 = v8511;

    // 0x14295cb2a: add r9, rax
    r9 = t367;

    // 0x14295cb2d: imul r9, rsi
    r9 = t368;

    // 0x14295cb4c: mov r11, qword ptr [rbp - 0x40]
    r11 = v6979;

    // 0x14295cb50: mov rsi, r11
    rsi = v8741;

    // 0x14295cb53: xor rsi, rdx
    rsi = v8739;

    // 0x14295cb5a: mov rcx, rsi
    rcx = v8752;

    // 0x14295cb61: mov rax, rsi
    rax = v8752;

    // 0x14295cb6b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7302;

    // 0x14295cb6f: mov r8, qword ptr [rbp - 0x88]
    r8 = v7720;

    // 0x14295cb76: mov rbx, qword ptr [rbp - 0x80]
    rbx = v7739;

    // 0x14295cb8f: mov rsi, r11
    rsi = v8741;

    // 0x14295cb92: xor rsi, rdx
    rsi = v8809;

    // 0x14295cb99: mov rcx, rsi
    rcx = v8820;

    // 0x14295cba0: mov r13, rsi
    r13 = v8820;

    // 0x14295cbcb: mov rdx, r11
    rdx = v8741;

    // 0x14295cbce: xor rdx, rax
    rdx = v8876;

    // 0x14295cbd5: mov rcx, rdx
    rcx = v8887;

    // 0x14295cbdc: mov r12, rdx
    r12 = v8887;

    // 0x14295cbfd: mov r12d, r15d
    r12 = t369;

    // 0x14295cc00: mov r15b, byte ptr [rbp - 1]
    r15 = t370;

    // 0x14295cc04: and r12b, r15b
    r12 = t371;

    // 0x14295cc07: lea rsi, [r14 + r9]
    rsi = t372;

    // 0x14295cc0b: mov r14, qword ptr [rbp - 0x70]
    r14 = v8321;

    // 0x14295cc0f: add rsi, r14
    rsi = t373;

    // 0x14295cc1c: sub rdi, rsi
    rdi = t374;

    // 0x14295cc1f: movzx eax, r12b
    rax = t375;

    // 0x14295cc27: imul rdi, rax
    rdi = t376;

    // 0x14295cc2e: sete bl
    rbx = t377;

    // 0x14295cc3b: mov rdx, r11
    rdx = v8741;

    // 0x14295cc3e: xor rdx, r8
    rdx = v9005;

    // 0x14295cc45: mov rcx, rdx
    rcx = v9016;

    // 0x14295cc4c: mov rax, rdx
    rax = v9016;

    // 0x14295cc5d: and bl, r15b
    rbx = t377;

    // 0x14295cc7d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7415;

    // 0x14295cc81: mov rax, qword ptr [rax + rcx]
    rax = v8781;

    // 0x14295cc9d: xor r11, rax
    r11 = v9115;

    // 0x14295cca4: mov rcx, r11
    rcx = v9124;

    // 0x14295ccab: mov r8, r11
    r8 = v9124;

    // 0x14295ccb2: shr r8, cl
    r8 = v9139;

    // 0x14295ccbf: sub r8, r14
    r8 = t378;

    // 0x14295ccc2: sub r8, qword ptr [rbp - 0x68]
    r8 = t379;

    // 0x14295ccc6: sub r8, r9
    r8 = t380;

    // 0x14295ccc9: sub r8, rdi
    r8 = t381;

    // 0x14295ccd6: add rax, r8
    rax = t382;

    // 0x14295ccd9: mov r9, qword ptr [rbp - 0xb8]
    r9 = v6783;

    // 0x14295cce0: add rsi, r9
    rsi = t383;

    // 0x14295cce3: add rsi, rdi
    rsi = t384;

    // 0x14295ccf0: add rcx, rsi
    rcx = t385;

    // 0x14295ccf7: add rcx, rax
    rcx = v9233;

    // 0x14295cd08: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6811;

    // 0x14295cd0c: xor r11, rbx
    r11 = t386;

    // 0x14295cd0f: mov rax, qword ptr [rbp - 0xc0]
    rax = v6796;

    // 0x14295cd16: sub rax, r11
    rax = t387;

    // 0x14295cd23: add rdx, rax
    rdx = t388;

    // 0x14295cd30: xor r12, rbx
    r12 = t389;

    // 0x14295cd33: mov rdi, r9
    rdi = v9213;

    // 0x14295cd36: add rdi, qword ptr [rbp - 0x60]
    rdi = t390;

    // 0x14295cd44: add r8, rdi
    r8 = t391;

    // 0x14295cd47: sub rdi, r12
    rdi = t392;

    // 0x14295cd54: add r9, rdi
    r9 = t393;

    // 0x14295cd57: add rdi, r10
    rdi = t394;

    // 0x14295cd5a: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8494;

    // 0x14295cd61: imul r9, rcx
    r9 = t395;

    // 0x14295cd65: sub rdi, r9
    rdi = t396;

    // 0x14295cd72: add rsi, rdi
    rsi = t397;

    // 0x14295cd75: mov r14, qword ptr [rbp - 0x78]
    r14 = v8606;

    // 0x14295cd79: imul rsi, r14
    rsi = t398;

    // 0x14295cd7d: or r14, rcx
    r14 = t399;

    // 0x14295cd8a: xor rdi, rbx
    rdi = t400;

    // 0x14295cd97: xor r13, rbx
    r13 = t401;

    // 0x14295cd9a: not bl
    rbx = t402;

    // 0x14295cd9c: movzx r10d, bl
    r10 = t403;

    // 0x14295cda0: and r10d, 1
    r10 = t404;

    // 0x14295cda4: or r10, qword ptr [rbp - 0xc8]
    r10 = t405;

    // 0x14295cdab: mov rax, qword ptr [rbp - 0x10]
    rax = v8979;

    // 0x14295cdaf: or rax, r15
    rax = v9426;

    // 0x14295cdc0: add rbx, r11
    rbx = t406;

    // 0x14295cdc3: mov r11, qword ptr [rbp - 0x38]
    r11 = v7660;

    // 0x14295cdc7: add r11, qword ptr [rbp - 0x48]
    r11 = t407;

    // 0x14295cdcb: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8205;

    // 0x14295cdcf: or r10, rcx
    r10 = t408;

    // 0x14295cdd2: or r10, r14
    r10 = t409;

    // 0x14295cdd5: imul r11, r10
    r11 = t410;

    // 0x14295cdd9: or r10, rax
    r10 = t411;

    // 0x14295cddc: imul rdx, r10
    rdx = t412;

    // 0x14295cde0: add rbx, rdx
    rbx = t413;

    // 0x14295cde3: mov r15, qword ptr [rbp - 0xb0]
    r15 = v6678;

    // 0x14295cdea: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9245;

    // 0x14295cdf5: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7660;

    // 0x14295cdf9: sub rdx, r11
    rdx = t414;

    // 0x14295cdfc: add r11, qword ptr [rbp - 0x58]
    r11 = t415;

    // 0x14295ce00: imul rdx, rax
    rdx = t416;

    // 0x14295ce04: add r11, rdx
    r11 = t417;

    // 0x14295ce0e: mov r11, qword ptr [rbp - 0xa8]
    r11 = v7203;

    // 0x14295ce15: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6979;

    // 0x14295ce1c: sub rdx, rdi
    rdx = t418;

    // 0x14295ce1f: mov rbx, rdx
    rbx = v9584;

    // 0x14295ce2c: add rdx, rbx
    rdx = t419;

    // 0x14295ce2f: imul rdx, r10
    rdx = t420;

    // 0x14295ce33: add rdi, r11
    rdi = t421;

    // 0x14295ce40: add r10, rdi
    r10 = t422;

    // 0x14295ce43: add r10, rdx
    r10 = t423;

    // 0x14295ce4d: mov rax, qword ptr [rbp - 0x28]
    rax = v9091;

    // 0x14295ce51: sub r13, rax
    r13 = t424;

    // 0x14295ce5e: add rdx, r13
    rdx = t425;

    // 0x14295ce61: imul rdx, r14
    rdx = t426;

    // 0x14295ce65: add rdx, rax
    rdx = t427;

    // 0x14295ce6f: add r9, r12
    r9 = t428;

    // 0x14295ce7c: add rdx, r9
    rdx = t429;

    // 0x14295ce7f: add rdx, rsi
    rdx = t430;

    // 0x14295ce89: add r8, qword ptr [rbp - 0x98]
    r8 = t431;

    // 0x14295ce97: or rcx, qword ptr [rbp - 0xa0]
    rcx = t432;

    // 0x14295cea8: imul rax, rcx
    rax = t433;

    // 0x14295ceb6: imul rcx, rdx
    rcx = t434;

    // 0x14295cec4: add rdx, rcx
    rdx = t435;

    // 0x14295cec7: imul rdx, r14
    rdx = t436;

    // 0x14295cecb: sub rcx, rdx
    rcx = t437;

    // 0x14295ced8: add rsi, rcx
    rsi = t438;

    // 0x14295cedb: imul rsi, qword ptr [rbp - 0x10]
    rsi = t439;

    // 0x14295cee0: add rax, qword ptr [rbp - 0x60]
    rax = t440;

    // 0x14295cee4: add rax, rdx
    rax = t441;

    // 0x14295cee7: add rax, rsi
    rax = t442;

    // 0x14295cef4: add rdx, rax
    rdx = t443;

    // 0x14295cef7: add rdx, qword ptr [rbp - 0x18]
    rdx = t444;

    // 0x14295cefb: mov r12, r15
    r12 = v9505;

    // 0x14295cf05: pop rbp
    rbp = v5857;

    // 0x1403f6bc2: mov rsp, r12
    rsp = v9841;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9497;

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
    rsi = v9553;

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
    rax = v9626;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f6bd2: ret
    rsp = 0x7fff001ff060;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t445;
    *(uint8_t*)0x7fff001fee4e = t446;
    *(uint8_t*)0x7fff001fee4d = t447;
    *(uint8_t*)0x7fff001fee4c = t448;
    *(uint8_t*)0x7fff001fee4b = t449;
    *(uint8_t*)0x7fff001fee4a = t450;
    *(uint8_t*)0x7fff001fee49 = t451;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t452;
    *(uint8_t*)0x7fff001fee76 = t453;
    *(uint8_t*)0x7fff001fee75 = t454;
    *(uint8_t*)0x7fff001fee74 = t455;
    *(uint8_t*)0x7fff001fee73 = t456;
    *(uint8_t*)0x7fff001fee72 = t457;
    *(uint8_t*)0x7fff001fee71 = t458;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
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
    *(uint8_t*)0x7fff001fee97 = t459;
    *(uint8_t*)0x7fff001fee96 = t460;
    *(uint8_t*)0x7fff001fee95 = t461;
    *(uint8_t*)0x7fff001fee94 = t462;
    *(uint8_t*)0x7fff001fee93 = t463;
    *(uint8_t*)0x7fff001fee92 = t464;
    *(uint8_t*)0x7fff001fee91 = t465;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t466;
    *(uint8_t*)0x7fff001feece = t467;
    *(uint8_t*)0x7fff001feecd = t468;
    *(uint8_t*)0x7fff001feecc = t469;
    *(uint8_t*)0x7fff001feecb = t470;
    *(uint8_t*)0x7fff001feeca = t471;
    *(uint8_t*)0x7fff001feec9 = t472;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t473;
    *(uint8_t*)0x7fff001fee26 = t474;
    *(uint8_t*)0x7fff001fee25 = t475;
    *(uint8_t*)0x7fff001fee24 = t476;
    *(uint8_t*)0x7fff001fee23 = t477;
    *(uint8_t*)0x7fff001fee22 = t478;
    *(uint8_t*)0x7fff001fee21 = t479;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t480;
    *(uint8_t*)0x7fff001fef2e = t481;
    *(uint8_t*)0x7fff001fef2d = t482;
    *(uint8_t*)0x7fff001fef2c = t483;
    *(uint8_t*)0x7fff001fef2b = t484;
    *(uint8_t*)0x7fff001fef2a = t485;
    *(uint8_t*)0x7fff001fef29 = t486;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t487;
    *(uint8_t*)0x7fff001fef3e = t488;
    *(uint8_t*)0x7fff001fef3d = t489;
    *(uint8_t*)0x7fff001fef3c = t490;
    *(uint8_t*)0x7fff001fef3b = t491;
    *(uint8_t*)0x7fff001fef3a = t492;
    *(uint8_t*)0x7fff001fef39 = t493;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t494;
    *(uint8_t*)0x7fff001fef46 = t495;
    *(uint8_t*)0x7fff001fef45 = t496;
    *(uint8_t*)0x7fff001fef44 = t497;
    *(uint8_t*)0x7fff001fef43 = t498;
    *(uint8_t*)0x7fff001fef42 = t499;
    *(uint8_t*)0x7fff001fef41 = t500;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t501;
    *(uint8_t*)0x7fff001fef66 = t502;
    *(uint8_t*)0x7fff001fef65 = t503;
    *(uint8_t*)0x7fff001fef64 = t504;
    *(uint8_t*)0x7fff001fef63 = t505;
    *(uint8_t*)0x7fff001fef62 = t506;
    *(uint8_t*)0x7fff001fef61 = t507;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t508;
    *(uint8_t*)0x7fff001fef96 = t509;
    *(uint8_t*)0x7fff001fef95 = t510;
    *(uint8_t*)0x7fff001fef94 = t511;
    *(uint8_t*)0x7fff001fef93 = t512;
    *(uint8_t*)0x7fff001fef92 = t513;
    *(uint8_t*)0x7fff001fef91 = t514;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t515;
    *(uint8_t*)0x7fff001fef9e = t516;
    *(uint8_t*)0x7fff001fef9d = t517;
    *(uint8_t*)0x7fff001fef9c = t518;
    *(uint8_t*)0x7fff001fef9b = t519;
    *(uint8_t*)0x7fff001fef9a = t520;
    *(uint8_t*)0x7fff001fef99 = t521;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t522;
    *(uint8_t*)0x7fff001fefb6 = t523;
    *(uint8_t*)0x7fff001fefb5 = t524;
    *(uint8_t*)0x7fff001fefb4 = t525;
    *(uint8_t*)0x7fff001fefb3 = t526;
    *(uint8_t*)0x7fff001fefb2 = t527;
    *(uint8_t*)0x7fff001fefb1 = t528;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140399bc6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14005c182: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14005c190: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14005c1a5: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14295c4b3: push rbp
    *(uint8_t*)0x7fff001fee37 = t501;
    *(uint8_t*)0x7fff001fee36 = t502;
    *(uint8_t*)0x7fff001fee35 = t503;
    *(uint8_t*)0x7fff001fee34 = t504;
    *(uint8_t*)0x7fff001fee33 = t505;
    *(uint8_t*)0x7fff001fee32 = t506;
    *(uint8_t*)0x7fff001fee31 = t507;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14295c4c2: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x76;
    *(uint8_t*)0x7fff001fed7e = 0xda;
    *(uint8_t*)0x7fff001fed7d = 0x4a;
    *(uint8_t*)0x7fff001fed7c = 0xa6;
    *(uint8_t*)0x7fff001fed7b = 0xca;
    *(uint8_t*)0x7fff001fed7a = 0xe1;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x14295c4ce: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t529;
    *(uint8_t*)0x7fff001fed76 = t530;
    *(uint8_t*)0x7fff001fed75 = t531;
    *(uint8_t*)0x7fff001fed74 = t532;
    *(uint8_t*)0x7fff001fed73 = t533;
    *(uint8_t*)0x7fff001fed72 = t534;
    *(uint8_t*)0x7fff001fed71 = t535;
    *(uint64_t*)0x7fff001fed70 = v2818;

    // 0x14295c4fe: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa4fce9545363f81a;

    // 0x14295c505: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2861;

    // 0x14295c515: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe014c3be69ecc6de;

    // 0x14295c51c: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2891;

    // 0x14295c52c: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe014c3be69ecc6dd;

    // 0x14295c533: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2921;

    // 0x14295c587: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3001;

    // 0x14295c59b: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3016;

    // 0x14295c5a9: mov qword ptr [r9 + rdx], r15
    *(uint8_t*)0x7fff001fed67 = t536;
    *(uint8_t*)0x7fff001fed66 = t537;
    *(uint8_t*)0x7fff001fed65 = t538;
    *(uint8_t*)0x7fff001fed64 = t539;
    *(uint8_t*)0x7fff001fed63 = t540;
    *(uint8_t*)0x7fff001fed62 = t541;
    *(uint8_t*)0x7fff001fed61 = t542;
    *(uint64_t*)0x7fff001fed60 = v2997;

    // 0x14295c5ad: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t536;
    *(uint8_t*)0x7fff001fedee = t537;
    *(uint8_t*)0x7fff001feded = t538;
    *(uint8_t*)0x7fff001fedec = t539;
    *(uint8_t*)0x7fff001fedeb = t540;
    *(uint8_t*)0x7fff001fedea = t541;
    *(uint8_t*)0x7fff001fede9 = t542;
    *(uint64_t*)0x7fff001fede8 = v2997;

    // 0x14295c5db: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3082;

    // 0x14295c5f9: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3064;

    // 0x14295c604: mov qword ptr [r9 + rax], r10
    *(uint64_t*)0x7fff001fed60 = v3112;

    // 0x14295c618: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v2999;

    // 0x14295c676: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v2833;

    // 0x14295c6a5: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3324;

    // 0x14295c6f8: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v3225;

    // 0x14295c702: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3437;

    // 0x14295c746: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x14295c7cf: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3682;

    // 0x14295c7ef: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t543;
    *(uint8_t*)0x7fff001fedae = t544;
    *(uint8_t*)0x7fff001fedad = t545;
    *(uint8_t*)0x7fff001fedac = t546;
    *(uint8_t*)0x7fff001fedab = t547;
    *(uint8_t*)0x7fff001fedaa = t548;
    *(uint8_t*)0x7fff001feda9 = t549;
    *(uint64_t*)0x7fff001feda8 = v3742;

    // 0x14295c7fb: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3761;

    // 0x14295c83f: cmp r14, rax
    *(bytes<0>*)<sym> = t550;

    // 0x14295c84a: and eax, r10d
    *(bytes<0>*)<sym> = t551;

    // 0x14295c902: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4065;

    // 0x14295c919: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t552;
    *(uint8_t*)0x7fff001fed9e = t553;
    *(uint8_t*)0x7fff001fed9d = t554;
    *(uint8_t*)0x7fff001fed9c = t555;
    *(uint8_t*)0x7fff001fed9b = t556;
    *(uint8_t*)0x7fff001fed9a = t557;
    *(uint8_t*)0x7fff001fed99 = t558;
    *(uint64_t*)0x7fff001fed98 = v3912;

    // 0x14295c965: mov qword ptr [rcx + rbx], rsi
    *(uint8_t*)0x7fff001fed67 = 0x28;
    *(uint8_t*)0x7fff001fed66 = 0x37;
    *(uint8_t*)0x7fff001fed65 = 0xfa;
    *(uint8_t*)0x7fff001fed64 = 0x47;
    *(uint8_t*)0x7fff001fed63 = 0x9a;
    *(uint8_t*)0x7fff001fed62 = 0xb5;
    *(uint8_t*)0x7fff001fed61 = 0x17;
    *(uint64_t*)0x7fff001fed60 = v4169;

    // 0x14295c980: cmp r12, rcx
    *(bytes<0>*)<sym> = t559;

    // 0x14295c994: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4223;

    // 0x14295ca77: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t560;
    *(uint8_t*)0x7fff001fedc6 = t561;
    *(uint8_t*)0x7fff001fedc5 = t562;
    *(uint8_t*)0x7fff001fedc4 = t563;
    *(uint8_t*)0x7fff001fedc3 = t564;
    *(uint8_t*)0x7fff001fedc2 = t565;
    *(uint8_t*)0x7fff001fedc1 = t566;
    *(uint64_t*)0x7fff001fedc0 = v4339;

    // 0x14295ca7f: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4509;

    // 0x14295cacf: cmp rbx, rcx
    *(bytes<0>*)<sym> = t567;

    // 0x14295cae0: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4618;

    // 0x14295cb1c: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v4526;

    // 0x14295cb3b: cmp r15, rax
    *(bytes<0>*)<sym> = 0x64cdac657aab264a;

    // 0x14295cb7a: mov qword ptr [rbx + r8], rcx
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v4793;

    // 0x14295cc23: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4988;

    // 0x14295cc70: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xb5ce1f9886fa1b95;

    // 0x14295cc85: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5100;

    // 0x14295ccfa: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t568;
    *(uint8_t*)0x7fff001fee1e = t569;
    *(uint8_t*)0x7fff001fee1d = t570;
    *(uint8_t*)0x7fff001fee1c = t571;
    *(uint8_t*)0x7fff001fee1b = t572;
    *(uint8_t*)0x7fff001fee1a = t573;
    *(uint8_t*)0x7fff001fee19 = t574;
    *(uint64_t*)0x7fff001fee18 = v5254;

    // 0x14295cdb2: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5434;

    // 0x14295cdee: mov qword ptr [r15], rdx
    *(uint8_t*)0x7fff001fee47 = t575;
    *(uint8_t*)0x7fff001fee46 = t576;
    *(uint8_t*)0x7fff001fee45 = t577;
    *(uint8_t*)0x7fff001fee44 = t578;
    *(uint8_t*)0x7fff001fee43 = t579;
    *(uint8_t*)0x7fff001fee42 = t580;
    *(uint8_t*)0x7fff001fee41 = t581;
    *(uint64_t*)0x7fff001fee40 = v5513;

    // 0x14295cdf1: mov qword ptr [r15 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t582;
    *(uint8_t*)0x7fff001fee4e = t583;
    *(uint8_t*)0x7fff001fee4d = t584;
    *(uint8_t*)0x7fff001fee4c = t585;
    *(uint8_t*)0x7fff001fee4b = t586;
    *(uint8_t*)0x7fff001fee4a = t587;
    *(uint8_t*)0x7fff001fee49 = t588;
    *(uint64_t*)0x7fff001fee48 = v5503;

    // 0x14295ce07: mov qword ptr [r15 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t589;
    *(uint8_t*)0x7fff001feece = t590;
    *(uint8_t*)0x7fff001feecd = t591;
    *(uint8_t*)0x7fff001feecc = t592;
    *(uint8_t*)0x7fff001feecb = t593;
    *(uint8_t*)0x7fff001feeca = t594;
    *(uint8_t*)0x7fff001feec9 = t595;
    *(uint64_t*)0x7fff001feec8 = v5559;

    // 0x14295ce46: mov qword ptr [r15 + 0xf0], r10
    *(uint64_t*)0x7fff001fef30 = v5632;

    // 0x14295ce68: mov qword ptr [r15 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v5675;

    // 0x14295ce82: mov qword ptr [r15 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v5712;

    // 0x14295ce90: mov qword ptr [r15 + 0x1a8], r8
    *(uint8_t*)0x7fff001fefef = t596;
    *(uint8_t*)0x7fff001fefee = t597;
    *(uint8_t*)0x7fff001fefed = t598;
    *(uint8_t*)0x7fff001fefec = t599;
    *(uint8_t*)0x7fff001fefeb = t600;
    *(uint8_t*)0x7fff001fefea = t601;
    *(uint8_t*)0x7fff001fefe9 = t602;
    *(uint64_t*)0x7fff001fefe8 = v5731;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v5861;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t603;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2644;
    *(uint8_t*)0x7fff001ff016 = v2645;
    *(uint8_t*)0x7fff001ff015 = v2646;
    *(uint8_t*)0x7fff001ff014 = v2647;
    *(uint8_t*)0x7fff001ff013 = v2648;
    *(uint8_t*)0x7fff001ff012 = v2649;
    *(uint8_t*)0x7fff001ff011 = v2650;
    *(uint8_t*)0x7fff001ff010 = v2651;
    *(uint8_t*)0x7fff001ff00f = v2625;
    *(uint8_t*)0x7fff001ff00e = v2626;
    *(uint8_t*)0x7fff001ff00d = v2627;
    *(uint8_t*)0x7fff001ff00c = v2628;
    *(uint8_t*)0x7fff001ff00b = v2629;
    *(uint8_t*)0x7fff001ff00a = v2630;
    *(uint8_t*)0x7fff001ff009 = v2631;
    *(uint128_t*)0x7fff001ff008 = v5947;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t604;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2595;
    *(uint8_t*)0x7fff001feff6 = v2596;
    *(uint8_t*)0x7fff001feff5 = v2597;
    *(uint8_t*)0x7fff001feff4 = v2598;
    *(uint8_t*)0x7fff001feff3 = v2599;
    *(uint8_t*)0x7fff001feff2 = v2600;
    *(uint8_t*)0x7fff001feff1 = v2601;
    *(uint8_t*)0x7fff001feff0 = v2602;
    *(uint8_t*)0x7fff001fefef = v2584;
    *(uint8_t*)0x7fff001fefee = v2585;
    *(uint8_t*)0x7fff001fefed = v2586;
    *(uint8_t*)0x7fff001fefec = v2587;
    *(uint8_t*)0x7fff001fefeb = v2588;
    *(uint8_t*)0x7fff001fefea = v2589;
    *(uint8_t*)0x7fff001fefe9 = v2590;
    *(uint128_t*)0x7fff001fefe8 = v6008;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t605;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2535;
    *(uint8_t*)0x7fff001fefc6 = v2536;
    *(uint8_t*)0x7fff001fefc5 = v2537;
    *(uint8_t*)0x7fff001fefc4 = v2538;
    *(uint8_t*)0x7fff001fefc3 = v2539;
    *(uint8_t*)0x7fff001fefc2 = v2540;
    *(uint8_t*)0x7fff001fefc1 = v2541;
    *(uint8_t*)0x7fff001fefc0 = v2542;
    *(uint8_t*)0x7fff001fefbf = v2524;
    *(uint8_t*)0x7fff001fefbe = v2525;
    *(uint8_t*)0x7fff001fefbd = v2526;
    *(uint8_t*)0x7fff001fefbc = v2527;
    *(uint8_t*)0x7fff001fefbb = v2528;
    *(uint8_t*)0x7fff001fefba = v2529;
    *(uint8_t*)0x7fff001fefb9 = v2530;
    *(uint128_t*)0x7fff001fefb8 = v6099;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t606;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2494;
    *(uint8_t*)0x7fff001fefa6 = v2495;
    *(uint8_t*)0x7fff001fefa5 = v2496;
    *(uint8_t*)0x7fff001fefa4 = v2497;
    *(uint8_t*)0x7fff001fefa3 = v2498;
    *(uint8_t*)0x7fff001fefa2 = v2499;
    *(uint8_t*)0x7fff001fefa1 = v2500;
    *(uint8_t*)0x7fff001fef9f = v2483;
    *(uint8_t*)0x7fff001fef9e = v2484;
    *(uint8_t*)0x7fff001fef9d = v2485;
    *(uint8_t*)0x7fff001fef9c = v2486;
    *(uint8_t*)0x7fff001fef9b = v2487;
    *(uint8_t*)0x7fff001fef9a = v2488;
    *(uint8_t*)0x7fff001fef99 = v2489;
    *(uint128_t*)0x7fff001fef98 = v6160;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t607;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2472;
    *(uint8_t*)0x7fff001fef96 = v2473;
    *(uint8_t*)0x7fff001fef95 = v2474;
    *(uint8_t*)0x7fff001fef94 = v2475;
    *(uint8_t*)0x7fff001fef93 = v2476;
    *(uint8_t*)0x7fff001fef92 = v2477;
    *(uint8_t*)0x7fff001fef91 = v2478;
    *(uint8_t*)0x7fff001fef8f = v5641;
    *(uint8_t*)0x7fff001fef8e = v5642;
    *(uint8_t*)0x7fff001fef8d = v5643;
    *(uint8_t*)0x7fff001fef8c = v5644;
    *(uint8_t*)0x7fff001fef8b = v5645;
    *(uint8_t*)0x7fff001fef8a = v5646;
    *(uint8_t*)0x7fff001fef89 = v5647;
    *(uint128_t*)0x7fff001fef88 = v6191;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t608;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2450;
    *(uint8_t*)0x7fff001fef86 = v2451;
    *(uint8_t*)0x7fff001fef85 = v2452;
    *(uint8_t*)0x7fff001fef84 = v2453;
    *(uint8_t*)0x7fff001fef83 = v2454;
    *(uint8_t*)0x7fff001fef82 = v2455;
    *(uint8_t*)0x7fff001fef81 = v2456;
    *(uint8_t*)0x7fff001fef7f = v2431;
    *(uint8_t*)0x7fff001fef7e = v2432;
    *(uint8_t*)0x7fff001fef7d = v2433;
    *(uint8_t*)0x7fff001fef7c = v2434;
    *(uint8_t*)0x7fff001fef7b = v2435;
    *(uint8_t*)0x7fff001fef7a = v2436;
    *(uint8_t*)0x7fff001fef79 = v2437;
    *(uint128_t*)0x7fff001fef78 = v6222;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x3d;
    *(uint128_t*)0x7fff001fef58 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t609;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v5568;
    *(uint8_t*)0x7fff001fef26 = v5569;
    *(uint8_t*)0x7fff001fef25 = v5570;
    *(uint8_t*)0x7fff001fef24 = v5571;
    *(uint8_t*)0x7fff001fef23 = v5572;
    *(uint8_t*)0x7fff001fef22 = v5573;
    *(uint8_t*)0x7fff001fef21 = v5574;
    *(uint8_t*)0x7fff001fef1f = v2214;
    *(uint8_t*)0x7fff001fef1e = v2215;
    *(uint8_t*)0x7fff001fef1d = v2216;
    *(uint8_t*)0x7fff001fef1c = v2217;
    *(uint8_t*)0x7fff001fef1b = v2218;
    *(uint8_t*)0x7fff001fef1a = v2219;
    *(uint8_t*)0x7fff001fef19 = v2220;
    *(uint128_t*)0x7fff001fef18 = v6403;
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
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t610;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2184;
    *(uint8_t*)0x7fff001feef6 = v2185;
    *(uint8_t*)0x7fff001feef5 = v2186;
    *(uint8_t*)0x7fff001feef4 = v2187;
    *(uint8_t*)0x7fff001feef3 = v2188;
    *(uint8_t*)0x7fff001feef2 = v2189;
    *(uint8_t*)0x7fff001feef1 = v2190;
    *(uint8_t*)0x7fff001feeef = v2165;
    *(uint8_t*)0x7fff001feeee = v2166;
    *(uint8_t*)0x7fff001feeed = v2167;
    *(uint8_t*)0x7fff001feeec = v2168;
    *(uint8_t*)0x7fff001feeeb = v2169;
    *(uint8_t*)0x7fff001feeea = v2170;
    *(uint8_t*)0x7fff001feee9 = v2171;
    *(uint128_t*)0x7fff001feee8 = v6494;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x60;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x4;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t611;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2143;
    *(uint8_t*)0x7fff001feed6 = v2144;
    *(uint8_t*)0x7fff001feed5 = v2145;
    *(uint8_t*)0x7fff001feed4 = v2146;
    *(uint8_t*)0x7fff001feed3 = v2147;
    *(uint8_t*)0x7fff001feed2 = v2148;
    *(uint8_t*)0x7fff001feed1 = v2149;
    *(uint8_t*)0x7fff001feecf = v2124;
    *(uint8_t*)0x7fff001feece = v2125;
    *(uint8_t*)0x7fff001feecd = v2126;
    *(uint8_t*)0x7fff001feecc = v2127;
    *(uint8_t*)0x7fff001feecb = v2128;
    *(uint8_t*)0x7fff001feeca = v2129;
    *(uint8_t*)0x7fff001feec9 = v2130;
    *(uint128_t*)0x7fff001feec8 = v6555;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t612;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feea7 = v5527;
    *(uint8_t*)0x7fff001feea6 = v5528;
    *(uint8_t*)0x7fff001feea5 = v5529;
    *(uint8_t*)0x7fff001feea4 = v5530;
    *(uint8_t*)0x7fff001feea3 = v5531;
    *(uint8_t*)0x7fff001feea2 = v5532;
    *(uint8_t*)0x7fff001feea1 = v5533;
    *(uint8_t*)0x7fff001fee9f = v5516;
    *(uint8_t*)0x7fff001fee9e = v5517;
    *(uint8_t*)0x7fff001fee9d = v5518;
    *(uint8_t*)0x7fff001fee9c = v5519;
    *(uint8_t*)0x7fff001fee9b = v5520;
    *(uint8_t*)0x7fff001fee9a = v5521;
    *(uint8_t*)0x7fff001fee99 = v5522;
    *(uint128_t*)0x7fff001fee98 = v6646;

    // 0x1417d3626: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee9f = t613;
    *(uint8_t*)0x7fff001fee9e = t614;
    *(uint8_t*)0x7fff001fee9d = t615;
    *(uint8_t*)0x7fff001fee9c = t616;
    *(uint8_t*)0x7fff001fee9b = t617;
    *(uint8_t*)0x7fff001fee9a = t618;
    *(uint8_t*)0x7fff001fee99 = t619;
    *(uint64_t*)0x7fff001fee98 = v6701;

    // 0x1417d3637: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff03f = t620;
    *(uint8_t*)0x7fff001ff03e = t621;
    *(uint8_t*)0x7fff001ff03d = t622;
    *(uint8_t*)0x7fff001ff03c = t623;
    *(uint8_t*)0x7fff001ff03b = t624;
    *(uint8_t*)0x7fff001ff03a = t625;
    *(uint8_t*)0x7fff001ff039 = t626;
    *(uint64_t*)0x7fff001ff038 = v6722;

    // 0x14295c4b3: push rbp
    *(uint8_t*)0x7fff001fee87 = t627;
    *(uint8_t*)0x7fff001fee86 = t628;
    *(uint8_t*)0x7fff001fee85 = t629;
    *(uint8_t*)0x7fff001fee84 = t630;
    *(uint8_t*)0x7fff001fee83 = t631;
    *(uint8_t*)0x7fff001fee82 = t632;
    *(uint8_t*)0x7fff001fee81 = t633;
    *(uint64_t*)0x7fff001fee80 = v5857;

    // 0x14295c4c2: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fedcf = t634;
    *(uint8_t*)0x7fff001fedce = t635;
    *(uint8_t*)0x7fff001fedcd = t636;
    *(uint8_t*)0x7fff001fedcc = t637;
    *(uint8_t*)0x7fff001fedcb = t638;
    *(uint8_t*)0x7fff001fedca = t639;
    *(uint8_t*)0x7fff001fedc9 = t640;
    *(uint64_t*)0x7fff001fedc8 = v6783;

    // 0x14295c4ce: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fedc7 = t641;
    *(uint8_t*)0x7fff001fedc6 = t642;
    *(uint8_t*)0x7fff001fedc5 = t643;
    *(uint8_t*)0x7fff001fedc4 = t644;
    *(uint8_t*)0x7fff001fedc3 = t645;
    *(uint8_t*)0x7fff001fedc2 = t646;
    *(uint8_t*)0x7fff001fedc1 = t647;
    *(uint64_t*)0x7fff001fedc0 = v6796;

    // 0x14295c4fe: cmp r14, rax
    *(bytes<0>*)<sym> = t648;

    // 0x14295c505: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee70 = v6839;

    // 0x14295c515: cmp r14, rax
    *(bytes<0>*)<sym> = t649;

    // 0x14295c51c: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee60 = v6869;

    // 0x14295c52c: cmp r14, rax
    *(bytes<0>*)<sym> = t650;

    // 0x14295c533: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6899;

    // 0x14295c587: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v6979;

    // 0x14295c59b: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fee30 = v6994;

    // 0x14295c5a9: mov qword ptr [r9 + rdx], r15
    *(uint8_t*)0x7fff001fedb7 = t651;
    *(uint8_t*)0x7fff001fedb6 = t652;
    *(uint8_t*)0x7fff001fedb5 = t653;
    *(uint8_t*)0x7fff001fedb4 = t654;
    *(uint8_t*)0x7fff001fedb3 = t655;
    *(uint8_t*)0x7fff001fedb2 = t656;
    *(uint8_t*)0x7fff001fedb1 = t657;
    *(uint64_t*)0x7fff001fedb0 = v6975;

    // 0x14295c5ad: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fee3f = t651;
    *(uint8_t*)0x7fff001fee3e = t652;
    *(uint8_t*)0x7fff001fee3d = t653;
    *(uint8_t*)0x7fff001fee3c = t654;
    *(uint8_t*)0x7fff001fee3b = t655;
    *(uint8_t*)0x7fff001fee3a = t656;
    *(uint8_t*)0x7fff001fee39 = t657;
    *(uint64_t*)0x7fff001fee38 = v6975;

    // 0x14295c5db: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001fee2f = t658;
    *(uint8_t*)0x7fff001fee2e = t659;
    *(uint8_t*)0x7fff001fee2d = t660;
    *(uint8_t*)0x7fff001fee2c = t661;
    *(uint8_t*)0x7fff001fee2b = t662;
    *(uint8_t*)0x7fff001fee2a = t663;
    *(uint8_t*)0x7fff001fee29 = t664;
    *(uint64_t*)0x7fff001fee28 = v7060;

    // 0x14295c5f9: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fee4f = t665;
    *(uint8_t*)0x7fff001fee4e = t666;
    *(uint8_t*)0x7fff001fee4d = t667;
    *(uint8_t*)0x7fff001fee4c = t668;
    *(uint8_t*)0x7fff001fee4b = t669;
    *(uint8_t*)0x7fff001fee4a = t670;
    *(uint8_t*)0x7fff001fee49 = t671;
    *(uint64_t*)0x7fff001fee48 = v7042;

    // 0x14295c604: mov qword ptr [r9 + rax], r10
    *(uint8_t*)0x7fff001fedb7 = t672;
    *(uint8_t*)0x7fff001fedb6 = t673;
    *(uint8_t*)0x7fff001fedb5 = t674;
    *(uint8_t*)0x7fff001fedb4 = t675;
    *(uint8_t*)0x7fff001fedb3 = t676;
    *(uint8_t*)0x7fff001fedb2 = t677;
    *(uint8_t*)0x7fff001fedb1 = t678;
    *(uint64_t*)0x7fff001fedb0 = v7090;

    // 0x14295c618: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x1;
    *(uint8_t*)0x7fff001fee23 = 0x40;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x3d;
    *(uint64_t*)0x7fff001fee20 = v6977;

    // 0x14295c676: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee57 = t679;
    *(uint8_t*)0x7fff001fee56 = t680;
    *(uint8_t*)0x7fff001fee55 = t681;
    *(uint8_t*)0x7fff001fee54 = t682;
    *(uint8_t*)0x7fff001fee53 = t683;
    *(uint8_t*)0x7fff001fee52 = t684;
    *(uint8_t*)0x7fff001fee51 = t685;
    *(uint64_t*)0x7fff001fee50 = v6811;

    // 0x14295c6a5: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee5f = t686;
    *(uint8_t*)0x7fff001fee5e = t687;
    *(uint8_t*)0x7fff001fee5d = t688;
    *(uint8_t*)0x7fff001fee5c = t689;
    *(uint8_t*)0x7fff001fee5b = t690;
    *(uint8_t*)0x7fff001fee5a = t691;
    *(uint8_t*)0x7fff001fee59 = t692;
    *(uint64_t*)0x7fff001fee58 = v7302;

    // 0x14295c6f8: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v7203;

    // 0x14295c702: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee6f = t693;
    *(uint8_t*)0x7fff001fee6e = t694;
    *(uint8_t*)0x7fff001fee6d = t695;
    *(uint8_t*)0x7fff001fee6c = t696;
    *(uint8_t*)0x7fff001fee6b = t697;
    *(uint8_t*)0x7fff001fee6a = t698;
    *(uint8_t*)0x7fff001fee69 = t699;
    *(uint64_t*)0x7fff001fee68 = v7415;

    // 0x14295c746: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v6678;

    // 0x14295c7cf: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fee4f = t700;
    *(uint8_t*)0x7fff001fee4e = t701;
    *(uint8_t*)0x7fff001fee4d = t702;
    *(uint8_t*)0x7fff001fee4c = t703;
    *(uint8_t*)0x7fff001fee4b = t704;
    *(uint8_t*)0x7fff001fee4a = t705;
    *(uint8_t*)0x7fff001fee49 = t706;
    *(uint64_t*)0x7fff001fee48 = v7660;

    // 0x14295c7d3: add qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fee37 = t700;
    *(uint8_t*)0x7fff001fee36 = t701;
    *(uint8_t*)0x7fff001fee35 = t702;
    *(uint8_t*)0x7fff001fee34 = t703;
    *(uint8_t*)0x7fff001fee33 = t704;
    *(uint8_t*)0x7fff001fee32 = t705;
    *(uint8_t*)0x7fff001fee31 = t706;
    *(uint64_t*)0x7fff001fee30 = v7660;

    // 0x14295c7ef: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedff = t707;
    *(uint8_t*)0x7fff001fedfe = t708;
    *(uint8_t*)0x7fff001fedfd = t709;
    *(uint8_t*)0x7fff001fedfc = t710;
    *(uint8_t*)0x7fff001fedfb = t711;
    *(uint8_t*)0x7fff001fedfa = t712;
    *(uint8_t*)0x7fff001fedf9 = t713;
    *(uint64_t*)0x7fff001fedf8 = v7720;

    // 0x14295c7fb: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fee07 = t714;
    *(uint8_t*)0x7fff001fee06 = t715;
    *(uint8_t*)0x7fff001fee05 = t716;
    *(uint8_t*)0x7fff001fee04 = t717;
    *(uint8_t*)0x7fff001fee03 = t718;
    *(uint8_t*)0x7fff001fee02 = t719;
    *(uint8_t*)0x7fff001fee01 = t720;
    *(uint64_t*)0x7fff001fee00 = v7739;

    // 0x14295c83f: cmp r14, rax
    *(bytes<0>*)<sym> = t721;

    // 0x14295c84a: and eax, r10d
    *(bytes<0>*)<sym> = t722;

    // 0x14295c8ff: and esi, r13d
    *(bytes<0>*)<sym> = t723;

    // 0x14295c902: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fede7 = t724;
    *(uint8_t*)0x7fff001fede6 = t725;
    *(uint8_t*)0x7fff001fede5 = t726;
    *(uint8_t*)0x7fff001fede4 = t727;
    *(uint8_t*)0x7fff001fede3 = t728;
    *(uint8_t*)0x7fff001fede2 = t729;
    *(uint8_t*)0x7fff001fede1 = t730;
    *(uint64_t*)0x7fff001fede0 = v8044;

    // 0x14295c919: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fedef = t731;
    *(uint8_t*)0x7fff001fedee = t732;
    *(uint8_t*)0x7fff001feded = t733;
    *(uint8_t*)0x7fff001fedec = t734;
    *(uint8_t*)0x7fff001fedeb = t735;
    *(uint8_t*)0x7fff001fedea = t736;
    *(uint8_t*)0x7fff001fede9 = t737;
    *(uint64_t*)0x7fff001fede8 = v7890;

    // 0x14295c965: mov qword ptr [rcx + rbx], rsi
    *(uint8_t*)0x7fff001fedb7 = t738;
    *(uint8_t*)0x7fff001fedb6 = t739;
    *(uint8_t*)0x7fff001fedb5 = t740;
    *(uint8_t*)0x7fff001fedb4 = t741;
    *(uint8_t*)0x7fff001fedb3 = t742;
    *(uint8_t*)0x7fff001fedb2 = t743;
    *(uint8_t*)0x7fff001fedb1 = t744;
    *(uint64_t*)0x7fff001fedb0 = v8148;

    // 0x14295c980: cmp r12, rcx
    *(bytes<0>*)<sym> = t745;

    // 0x14295c98b: movzx ecx, r13b
    *(bytes<0>*)<sym> = t746;
    *(bytes<0>*)<sym> = t747;

    // 0x14295c98f: and edx, ecx
    *(bytes<0>*)<sym> = t748;

    // 0x14295c994: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee67 = t749;
    *(uint8_t*)0x7fff001fee66 = t750;
    *(uint8_t*)0x7fff001fee65 = t751;
    *(uint8_t*)0x7fff001fee64 = t752;
    *(uint8_t*)0x7fff001fee63 = t753;
    *(uint8_t*)0x7fff001fee62 = t754;
    *(uint8_t*)0x7fff001fee61 = t755;
    *(uint64_t*)0x7fff001fee60 = v8205;

    // 0x14295ca60: mov esi, r15d
    *(bytes<0>*)<sym> = t756;

    // 0x14295ca77: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fee17 = t757;
    *(uint8_t*)0x7fff001fee16 = t758;
    *(uint8_t*)0x7fff001fee15 = t759;
    *(uint8_t*)0x7fff001fee14 = t760;
    *(uint8_t*)0x7fff001fee13 = t761;
    *(uint8_t*)0x7fff001fee12 = t762;
    *(uint8_t*)0x7fff001fee11 = t763;
    *(uint64_t*)0x7fff001fee10 = v8321;

    // 0x14295ca7b: movzx esi, sil
    *(bytes<0>*)<sym> = t764;
    *(bytes<0>*)<sym> = t765;

    // 0x14295ca7f: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001fedf7 = t766;
    *(uint8_t*)0x7fff001fedf6 = t767;
    *(uint8_t*)0x7fff001fedf5 = t768;
    *(uint8_t*)0x7fff001fedf4 = t769;
    *(uint8_t*)0x7fff001fedf3 = t770;
    *(uint8_t*)0x7fff001fedf2 = t771;
    *(uint8_t*)0x7fff001fedf1 = t772;
    *(uint64_t*)0x7fff001fedf0 = v8494;

    // 0x14295cacf: cmp rbx, rcx
    *(bytes<0>*)<sym> = t773;

    // 0x14295cadb: movzx ecx, dl
    *(bytes<0>*)<sym> = t774;
    *(bytes<0>*)<sym> = t775;

    // 0x14295cade: and esi, ecx
    *(bytes<0>*)<sym> = t776;

    // 0x14295cae0: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fee0f = t777;
    *(uint8_t*)0x7fff001fee0e = t778;
    *(uint8_t*)0x7fff001fee0d = t779;
    *(uint8_t*)0x7fff001fee0c = t780;
    *(uint8_t*)0x7fff001fee0b = t781;
    *(uint8_t*)0x7fff001fee0a = t782;
    *(uint8_t*)0x7fff001fee09 = t783;
    *(uint64_t*)0x7fff001fee08 = v8606;

    // 0x14295cb1c: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fee1f = t784;
    *(uint8_t*)0x7fff001fee1e = t785;
    *(uint8_t*)0x7fff001fee1d = t786;
    *(uint8_t*)0x7fff001fee1c = t787;
    *(uint8_t*)0x7fff001fee1b = t788;
    *(uint8_t*)0x7fff001fee1a = t789;
    *(uint8_t*)0x7fff001fee19 = t790;
    *(uint64_t*)0x7fff001fee18 = v8511;

    // 0x14295cb3b: cmp r15, rax
    *(bytes<0>*)<sym> = t791;

    // 0x14295cb3e: seta byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee7f = t792;
    *(uint8_t*)0x7fff001fee7f = t792;

    // 0x14295cb7a: mov qword ptr [rbx + r8], rcx
    *(uint8_t*)0x7fff001fedb7 = t793;
    *(uint8_t*)0x7fff001fedb6 = t794;
    *(uint8_t*)0x7fff001fedb5 = t795;
    *(uint8_t*)0x7fff001fedb4 = t796;
    *(uint8_t*)0x7fff001fedb3 = t797;
    *(uint8_t*)0x7fff001fedb2 = t798;
    *(uint8_t*)0x7fff001fedb1 = t799;
    *(uint64_t*)0x7fff001fedb0 = v8781;

    // 0x14295cbfd: mov r12d, r15d
    *(bytes<0>*)<sym> = t756;

    // 0x14295cc1f: movzx eax, r12b
    *(bytes<0>*)<sym> = t800;
    *(bytes<0>*)<sym> = t801;

    // 0x14295cc23: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee77 = t802;
    *(uint8_t*)0x7fff001fee76 = t803;
    *(uint8_t*)0x7fff001fee75 = t804;
    *(uint8_t*)0x7fff001fee74 = t805;
    *(uint8_t*)0x7fff001fee73 = t806;
    *(uint8_t*)0x7fff001fee72 = t807;
    *(uint8_t*)0x7fff001fee71 = t808;
    *(uint64_t*)0x7fff001fee70 = v8979;

    // 0x14295cc70: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xb5ce1f9886fa1b95;

    // 0x14295cc85: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee5f = t809;
    *(uint8_t*)0x7fff001fee5e = t810;
    *(uint8_t*)0x7fff001fee5d = t811;
    *(uint8_t*)0x7fff001fee5c = t812;
    *(uint8_t*)0x7fff001fee5b = t813;
    *(uint8_t*)0x7fff001fee5a = t814;
    *(uint8_t*)0x7fff001fee59 = t815;
    *(uint64_t*)0x7fff001fee58 = v9091;

    // 0x14295ccfa: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee6f = t816;
    *(uint8_t*)0x7fff001fee6e = t817;
    *(uint8_t*)0x7fff001fee6d = t818;
    *(uint8_t*)0x7fff001fee6c = t819;
    *(uint8_t*)0x7fff001fee6b = t820;
    *(uint8_t*)0x7fff001fee6a = t821;
    *(uint8_t*)0x7fff001fee69 = t822;
    *(uint64_t*)0x7fff001fee68 = v9245;

    // 0x14295cd9c: movzx r10d, bl
    *(bytes<0>*)<sym> = t823;
    *(bytes<0>*)<sym> = t824;

    // 0x14295cda0: and r10d, 1
    *(bytes<0>*)<sym> = t825;

    // 0x14295cdb2: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee77 = t826;
    *(uint8_t*)0x7fff001fee76 = t827;
    *(uint8_t*)0x7fff001fee75 = t828;
    *(uint8_t*)0x7fff001fee74 = t829;
    *(uint8_t*)0x7fff001fee73 = t806;
    *(uint8_t*)0x7fff001fee72 = t807;
    *(uint8_t*)0x7fff001fee71 = t808;
    *(uint64_t*)0x7fff001fee70 = v9428;

    // 0x14295cdee: mov qword ptr [r15], rdx
    *(uint8_t*)0x7fff001fee9f = t830;
    *(uint8_t*)0x7fff001fee9e = t831;
    *(uint8_t*)0x7fff001fee9d = t832;
    *(uint8_t*)0x7fff001fee9c = t833;
    *(uint8_t*)0x7fff001fee9b = t834;
    *(uint8_t*)0x7fff001fee9a = t835;
    *(uint8_t*)0x7fff001fee99 = t836;
    *(uint64_t*)0x7fff001fee98 = v9507;

    // 0x14295cdf1: mov qword ptr [r15 + 8], rbx
    *(uint8_t*)0x7fff001feea7 = t837;
    *(uint8_t*)0x7fff001feea6 = t838;
    *(uint8_t*)0x7fff001feea5 = t839;
    *(uint8_t*)0x7fff001feea4 = t840;
    *(uint8_t*)0x7fff001feea3 = t841;
    *(uint8_t*)0x7fff001feea2 = t842;
    *(uint8_t*)0x7fff001feea1 = t843;
    *(uint64_t*)0x7fff001feea0 = v9497;

    // 0x14295ce07: mov qword ptr [r15 + 0x88], r11
    *(uint8_t*)0x7fff001fef27 = t844;
    *(uint8_t*)0x7fff001fef26 = t845;
    *(uint8_t*)0x7fff001fef25 = t846;
    *(uint8_t*)0x7fff001fef24 = t847;
    *(uint8_t*)0x7fff001fef23 = t848;
    *(uint8_t*)0x7fff001fef22 = t849;
    *(uint8_t*)0x7fff001fef21 = t850;
    *(uint64_t*)0x7fff001fef20 = v9553;

    // 0x14295ce46: mov qword ptr [r15 + 0xf0], r10
    *(uint8_t*)0x7fff001fef8f = t851;
    *(uint8_t*)0x7fff001fef8e = t852;
    *(uint8_t*)0x7fff001fef8d = t853;
    *(uint8_t*)0x7fff001fef8c = t854;
    *(uint8_t*)0x7fff001fef8b = t855;
    *(uint8_t*)0x7fff001fef8a = t856;
    *(uint8_t*)0x7fff001fef89 = t857;
    *(uint64_t*)0x7fff001fef88 = v9626;

    // 0x14295ce68: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001ff037 = t858;
    *(uint8_t*)0x7fff001ff036 = t859;
    *(uint8_t*)0x7fff001ff035 = t860;
    *(uint8_t*)0x7fff001ff034 = t861;
    *(uint8_t*)0x7fff001ff033 = t862;
    *(uint8_t*)0x7fff001ff032 = t863;
    *(uint8_t*)0x7fff001ff031 = t864;
    *(uint64_t*)0x7fff001ff030 = v9669;

    // 0x14295ce82: mov qword ptr [r15 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff03f = t865;
    *(uint8_t*)0x7fff001ff03e = t866;
    *(uint8_t*)0x7fff001ff03d = t867;
    *(uint8_t*)0x7fff001ff03c = t868;
    *(uint8_t*)0x7fff001ff03b = t869;
    *(uint8_t*)0x7fff001ff03a = t870;
    *(uint8_t*)0x7fff001ff039 = t871;
    *(uint64_t*)0x7fff001ff038 = v9706;

    // 0x14295ce90: mov qword ptr [r15 + 0x1a8], r8
    *(uint8_t*)0x7fff001ff047 = t872;
    *(uint8_t*)0x7fff001ff046 = t873;
    *(uint8_t*)0x7fff001ff045 = t874;
    *(uint8_t*)0x7fff001ff044 = t875;
    *(uint8_t*)0x7fff001ff043 = t876;
    *(uint8_t*)0x7fff001ff042 = t877;
    *(uint8_t*)0x7fff001ff041 = t878;
    *(uint64_t*)0x7fff001ff040 = v9725;

    // 0x1403f6bc5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x40;
    *(uint8_t*)0x7fff001fee92 = 0x3f;
    *(uint8_t*)0x7fff001fee91 = 0x6b;
    *(uint64_t*)0x7fff001fee90 = 0x1403f6bca;
```
