# Devirtualized pseudocode — chain driver_1403a7f90

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a7f90` |
| seed | `0x1788fc2edcdaaef8` |
| insns_emulated | `10000` |
| expected_insns | `1911` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8b96a9f39767fd72` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1831 |
| raw mem_writes | 17709 |
| stmts after lifting | 19540 |
| constant-only writes before fold | 17786 |
| constant-only writes after fold  | 17786 |
| byte-stores coalesced | 157 |
| stmts killed by DCE | 16957 |
| CSE duplicate RHS avoided | 29 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.30 |

## Final register state (meta.final_regs)

```
   rax = 0x8b96a9f39767bf04
   rcx = 0xf750c0d24888071d
   rdx = 0x74073a26c08abb9d
   r12 = 0xb79a5c4e8d530472
   r13 = 0xb120c104082f92ec
   rsp = 0x7fff001fef98
   rip = 0x8b96a9f39767fd74
```

## CSE common sub-expressions

```
    t1 = (v3139 + v2053)
    t2 = (v3154 - v3146)
    t3 = (v3166 + v3156)
    t4 = (v3274 * v3259)
    t5 = zext<?>(v3296)
    t6 = (v3301 ^ v3299)
    t7 = (v3303 * v3299)
    t8 = (v3314 >> 0x3c)
    t9 = (v3340 >> 0x28)
   t10 = zext<?>(v3351)
   t11 = (v3344 >> (zext<64>(extract<7:0>(v3316)) & 0x3f))
   t12 = (v3384 ^ v3382)
   t13 = (v3386 * v3382)
   t14 = (v3397 >> 0x3c)
   t15 = (v3406 >> 0x28)
   t16 = zext<?>(v3417)
   t17 = (v3410 >> (zext<64>(extract<7:0>(v3399)) & 0x3f))
   t18 = (v3354 ^ v3310)
   t19 = (v3427 * v3299)
   t20 = (v3420 ^ v3393)
   t21 = (v3438 * v3382)
   t22 = (v3434 ^ v3445)
   t23 = (v3456 ^ v3449)
   t24 = concat(0x0, ((v3470 == 1) ? 0x1 : 0x0))
   t25 = (v3483 ^ v3481)
   t26 = (v3485 * v3481)
   t27 = (v3496 >> 0x3c)
   t28 = (v3505 >> 0x28)
   t29 = zext<?>(v3516)
   t30 = (v3509 >> (zext<64>(extract<7:0>(v3498)) & 0x3f))
   t31 = (v3519 ^ v3492)
   t32 = (v3526 * v3481)
   t33 = (v3533 ^ v3445)
   t34 = (v3555 ^ v3537)
   t35 = concat(0x0, ((v3569 == 1) ? 0x1 : 0x0))
   t36 = (v3564 | v3465)
   t37 = concat(0x547672a9a8da8e, ((v3589 == 0) ? 0x1 : 0x0))
   t38 = (v3599 ^ v3597)
   t39 = (v3601 * v3597)
   t40 = (v3612 >> 0x3c)
   t41 = (v3621 >> 0x28)
   t42 = zext<?>(v3632)
   t43 = (v3625 >> (zext<64>(extract<7:0>(v3614)) & 0x3f))
   t44 = (v3635 ^ v3608)
   t45 = (v3806 * v3597)
   t46 = (v3813 ^ v3445)
   t47 = concat(0x0, ((v3839 == 1) ? 0x1 : 0x0))
   t48 = concat(0x610cb3d05fd1e6, ((v3839 == 0) ? 0x1 : 0x0))
   t49 = (v3854 ^ v3852)
   t50 = (v3856 * v3852)
   t51 = (v3867 >> 0x3c)
   t52 = (v3876 >> 0x28)
   t53 = zext<?>(v3887)
   t54 = (v3880 >> (zext<64>(extract<7:0>(v3869)) & 0x3f))
   t55 = (v3890 ^ v3863)
   t56 = (v3906 ^ v3904)
   t57 = (v3908 * v3904)
   t58 = (v3919 >> 0x3c)
   t59 = (v3928 >> 0x28)
   t60 = zext<?>(v3939)
   t61 = (v3932 >> (zext<64>(extract<7:0>(v3921)) & 0x3f))
   t62 = (v3897 * v3852)
   t63 = (v3942 ^ v3915)
   t64 = (v3953 * v3904)
   t65 = concat(0x610cb3d05fd1e6, (((v3839 == 0) ? 0x1 : 0x0) | ((v3589 == 0) ? 0x1 : 0x0)))
   t66 = (v3949 ^ v3960)
   t67 = concat(0x0, ((v3993 == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v3997)
   t69 = (v4009 ^ v4007)
   t70 = (v4011 * v4007)
   t71 = (v4022 >> 0x3c)
   t72 = (v4031 >> 0x28)
   t73 = zext<?>(v4042)
   t74 = (v4035 >> (zext<64>(extract<7:0>(v4024)) & 0x3f))
   t75 = (v4045 ^ v4018)
   t76 = (v4067 * v4007)
   t77 = (v4074 ^ v3960)
   t78 = concat(0x0, ((v4113 == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v4117)
   t80 = (v4129 ^ v4127)
   t81 = (v4131 * v4127)
   t82 = (v4142 >> 0x3c)
   t83 = (v4151 >> 0x28)
   t84 = zext<?>(v4162)
   t85 = (v4155 >> (zext<64>(extract<7:0>(v4144)) & 0x3f))
   t86 = (v4165 ^ v4138)
   t87 = (v4172 * v4127)
   t88 = zext<?>(v4183)
   t89 = (v4179 ^ v4085)
   t90 = concat(0x0, ((v4213 == 1) ? 0x1 : 0x0))
   t91 = (v4230 + v3281)
   t92 = zext<?>(v4240)
   t93 = zext<?>(v4243)
   t94 = zext<?>(v4254)
   t95 = zext<?>(v4264)
   t96 = zext<?>(v4273)
   t97 = zext<?>(v4281)
   t98 = zext<?>(v4301)
   t99 = (v4282 | v4302)
  t100 = zext<?>(v4335)
  t101 = zext<?>(v4338)
  t102 = concat(extract<63:16>(v4339), (extract<15:0>(v4338) - (0xffff + zext<?>(v4348))))
  t103 = concat(extract<63:16>(v4339), ((extract<15:0>(v4338) - (0xffff + zext<?>(v4348))) - zext<?>(v4364)))
  t104 = zext<?>(v4378)
  t105 = zext<?>(v4387)
  t106 = zext<?>(v4395)
  t107 = (v4403 >> 0x1f)
  t108 = zext<?>(v4412)
  t109 = concat(extract<63:8>(v4420), (extract<7:0>(v4412) & extract<7:0>(v4395)))
  t110 = concat(extract<63:8>(v4420), ((extract<7:0>(v4412) & extract<7:0>(v4395)) ^ extract<7:0>(v4395)))
  t111 = zext<?>(v4436)
  t112 = (v4441 ^ v4439)
  t113 = (v4445 * v4439)
  t114 = (v4456 >> 0x3c)
  t115 = (v4465 >> 0x28)
  t116 = zext<?>(v4476)
  t117 = (v4469 >> (zext<64>(extract<7:0>(v4458)) & 0x3f))
  t118 = (v4479 ^ v4452)
  t119 = (v4486 * v4439)
  t120 = (v4499 ^ v4497)
  t121 = (v4501 * v4497)
  t122 = (v4512 >> 0x3c)
  t123 = (v4521 >> 0x28)
  t124 = zext<?>(v4532)
  t125 = (v4525 >> (zext<64>(extract<7:0>(v4514)) & 0x3f))
  t126 = (v4535 ^ v4508)
  t127 = (v4542 * v4497)
  t128 = (v4493 ^ v4549)
  t129 = (v4560 ^ v4553)
  t130 = (v4571 ^ v4569)
  t131 = (v4584 * v4569)
  t132 = (v4595 >> 0x3c)
  t133 = (v4604 >> 0x28)
  t134 = zext<?>(v4615)
  t135 = (v4608 >> (zext<64>(extract<7:0>(v4597)) & 0x3f))
  t136 = (v4618 ^ v4591)
  t137 = (v4625 * v4569)
  t138 = (v4632 ^ v4549)
  t139 = (v4643 ^ v4636)
  t140 = (v4654 ^ v4652)
  t141 = (v4656 * v4652)
  t142 = (v4667 >> 0x3c)
  t143 = (v4676 >> 0x28)
  t144 = zext<?>(v4687)
  t145 = (v4680 >> (zext<64>(extract<7:0>(v4669)) & 0x3f))
  t146 = (v4645 | v4562)
  t147 = (v4690 ^ v4663)
  t148 = (v4704 * v4652)
  t149 = (v4711 ^ v4549)
  t150 = (v4722 ^ v4715)
  t151 = (v4724 | v4697)
  t152 = concat(extract<63:8>(v4420), ~(((extract<7:0>(v4412) & extract<7:0>(v4395)) ^ extract<7:0>(v4395))))
  t153 = concat(extract<63:8>(v4731), ((v4736 == 0) ? 0x1 : 0x0))
  t154 = concat(extract<63:8>(v4731), (((v4736 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4412) & extract<7:0>(v4395)) ^ extract<7:0>(v4395)))))
  t155 = concat(extract<63:8>(v4413), (extract<7:0>(v4412) & (((v4736 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4412) & extract<7:0>(v4395)) ^ extract<7:0>(v4395))))))
  t156 = concat(extract<63:8>(v4413), ((extract<7:0>(v4412) & (((v4736 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4412) & extract<7:0>(v4395)) ^ extract<7:0>(v4395))))) ^ (((v4736 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4412) & extract<7:0>(v4395)) ^ extract<7:0>(v4395))))))
  t157 = zext<?>(v4764)
  t158 = (v4778 | v4765)
  t159 = (v4780 * v3363)
  t160 = (v4815 + v4787)
  t161 = (v4874 ^ v4870)
  t162 = (v4876 * v4870)
  t163 = (v4887 >> 0x3c)
  t164 = (v4896 >> 0x28)
  t165 = zext<?>(v4907)
  t166 = (v4900 >> (zext<64>(extract<7:0>(v4889)) & 0x3f))
  t167 = (v4910 ^ v4883)
  t168 = (v4926 ^ v4924)
  t169 = (v4928 * v4924)
  t170 = (v4939 >> 0x3c)
  t171 = (v4948 >> 0x28)
  t172 = zext<?>(v4959)
  t173 = (v4952 >> (zext<64>(extract<7:0>(v4941)) & 0x3f))
  t174 = (v4917 * v4870)
  t175 = (v4962 ^ v4935)
  t176 = (v4973 * v4924)
  t177 = (v4980 ^ v4969)
  t178 = (v4993 ^ v4991)
  t179 = (v4995 * v4991)
  t180 = (v5006 >> 0x3c)
  t181 = (v5015 >> 0x28)
  t182 = zext<?>(v5026)
  t183 = (v5019 >> (zext<64>(extract<7:0>(v5008)) & 0x3f))
  t184 = (v5036 ^ v4984)
  t185 = (v5029 ^ v5002)
  t186 = (v5045 * v4991)
  t187 = (v5052 ^ v4969)
  t188 = (v5063 ^ v5056)
  t189 = (v5065 | v5038)
  t190 = concat(0x0, ((v5108 == 1) ? 0x1 : 0x0))
  t191 = (v5114 ^ v5112)
  t192 = (v5116 * v5112)
  t193 = (v5127 >> 0x3c)
  t194 = (v5136 >> 0x28)
  t195 = zext<?>(v5147)
  t196 = (v5140 >> (zext<64>(extract<7:0>(v5129)) & 0x3f))
  t197 = (v5150 ^ v5123)
  t198 = (v5157 * v5112)
  t199 = (v5164 ^ v4969)
  t200 = concat(0x0, ((v5190 == 1) ? 0x1 : 0x0))
  t201 = (v5213 ^ v5211)
  t202 = (v5215 * v5211)
  t203 = (v5226 >> 0x3c)
  t204 = (v5235 >> 0x28)
  t205 = zext<?>(v5246)
  t206 = (v5239 >> (zext<64>(extract<7:0>(v5228)) & 0x3f))
  t207 = zext<?>(v5265)
  t208 = (v5249 ^ v5222)
  t209 = (v5273 * v5211)
  t210 = (v5286 ^ v5284)
  t211 = (v5288 * v5284)
  t212 = (v5299 >> 0x3c)
  t213 = (v5308 >> 0x28)
  t214 = zext<?>(v5319)
  t215 = (v5312 >> (zext<64>(extract<7:0>(v5301)) & 0x3f))
  t216 = (v5322 ^ v5295)
  t217 = (v5329 * v5284)
  t218 = (v5336 ^ v5280)
  t219 = (v5347 ^ v5340)
  t220 = (v5358 ^ v5356)
  t221 = (v5371 * v5356)
  t222 = (v5382 >> 0x3c)
  t223 = (v5391 >> 0x28)
  t224 = zext<?>(v5402)
  t225 = (v5395 >> (zext<64>(extract<7:0>(v5384)) & 0x3f))
  t226 = (v5405 ^ v5378)
  t227 = (v5412 * v5356)
  t228 = (v5419 ^ v5280)
  t229 = (v5430 ^ v5423)
  t230 = (v4862 * v5266)
  t231 = (v5432 | v5349)
  t232 = concat(0x0, ((v5455 == 1) ? 0x1 : 0x0))
  t233 = (v4872 ^ v5459)
  t234 = (v5461 * v5459)
  t235 = (v5472 >> 0x3c)
  t236 = (v5481 >> 0x28)
  t237 = zext<?>(v5492)
  t238 = (v5485 >> (zext<64>(extract<7:0>(v5474)) & 0x3f))
  t239 = (v5495 ^ v5468)
  t240 = (v5502 * v5459)
  t241 = (v5509 ^ v5280)
  t242 = concat(0x0, ((v5528 == 1) ? 0x1 : 0x0))
  t243 = zext<?>(v5538)
  t244 = (v5568 - v5439)
  t245 = (v5584 + v5576)
  t246 = (v5586 * v5546)
  t247 = (v5594 + v5439)
  t248 = -(v5867)
  t249 = (v6278 | v6262)
  t250 = (v6285 * v5869)
  t251 = (v6300 + v5598)
  t252 = (v6316 + v6308)
  t253 = (v6318 + v6292)
  t254 = zext<?>(v6886)
  t255 = zext<?>(v6898)
  t256 = zext<?>(v6901)
  t257 = (v6918 ^ v6916)
  t258 = (v6920 * v6916)
  t259 = (v6931 >> 0x3c)
  t260 = (v6940 >> 0x28)
  t261 = zext<?>(v6951)
  t262 = (v6944 >> (zext<64>(extract<7:0>(v6933)) & 0x3f))
  t263 = (v6954 ^ v6927)
  t264 = (v6961 * v6916)
  t265 = (v6968 ^ v3445)
  t266 = zext<?>(v7055)
  t267 = (v7071 + v7063)
  t268 = (v7115 << 0x20)
  t269 = (v7136 ^ v7134)
  t270 = (v7138 * v7134)
  t271 = (v7149 >> 0x3c)
  t272 = (v7158 >> 0x28)
  t273 = zext<?>(v7171)
  t274 = (v7164 >> (zext<64>(extract<7:0>(v7151)) & 0x3f))
  t275 = (v7181 + v7107)
  t276 = (v7193 ^ v7191)
  t277 = (v7195 * v7191)
  t278 = (v7206 >> 0x3c)
  t279 = (v7215 >> 0x28)
  t280 = zext<?>(v7226)
  t281 = (v7219 >> (zext<64>(extract<7:0>(v7208)) & 0x3f))
  t282 = (v7174 ^ v7145)
  t283 = (v7236 * v7243)
  t284 = (v7229 ^ v7202)
  t285 = (v7249 * v7191)
  t286 = (v7245 ^ v7256)
  t287 = (v7315 ^ v7308)
  t288 = concat(0x0, ((v7329 == 1) ? 0x1 : 0x0))
  t289 = (v7346 ^ v7344)
  t290 = (v7348 * v7344)
  t291 = (v7359 >> 0x3c)
  t292 = (v7368 >> 0x28)
  t293 = zext<?>(v7381)
  t294 = (v7374 >> (zext<64>(extract<7:0>(v7361)) & 0x3f))
  t295 = (v7384 ^ v7355)
  t296 = (v7391 * v7344)
  t297 = (v7398 ^ v7256)
  t298 = (v7409 ^ v7402)
  t299 = concat(0x0, ((v7423 == 1) ? 0x1 : 0x0))
  t300 = (v7440 ^ v7438)
  t301 = (v7442 * v7438)
  t302 = (v7453 >> 0x3c)
  t303 = (v7462 >> 0x28)
  t304 = zext<?>(v7473)
  t305 = (v7466 >> (zext<64>(extract<7:0>(v7455)) & 0x3f))
  t306 = (v7476 ^ v7449)
  t307 = (v7483 * v7438)
  t308 = (v7490 ^ v7256)
  t309 = (v7501 ^ v7494)
  t310 = concat(0x0, ((v7515 == 1) ? 0x1 : 0x0))
  t311 = (v7532 ^ v7530)
  t312 = (v7534 * v7530)
  t313 = (v7545 >> 0x3c)
  t314 = (v7554 >> 0x28)
  t315 = zext<?>(v7565)
  t316 = (v7558 >> (zext<64>(extract<7:0>(v7547)) & 0x3f))
  t317 = zext<?>(v7575)
  t318 = (v7568 ^ v7541)
  t319 = (v7583 * v7530)
  t320 = (v7590 ^ v7256)
  t321 = (v7636 + v7628)
  t322 = (v7679 ^ v7677)
  t323 = (v7681 * v7677)
  t324 = (v7692 >> 0x3c)
  t325 = (v7701 >> 0x28)
  t326 = zext<?>(v7712)
  t327 = (v7705 >> (zext<64>(extract<7:0>(v7694)) & 0x3f))
  t328 = (v7715 ^ v7688)
  t329 = (v7731 ^ v7729)
  t330 = (v7733 * v7729)
  t331 = (v7744 >> 0x3c)
  t332 = (v7753 >> 0x28)
  t333 = zext<?>(v7764)
  t334 = (v7757 >> (zext<64>(extract<7:0>(v7746)) & 0x3f))
  t335 = (v7722 * v7677)
  t336 = (v7767 ^ v7740)
  t337 = (v7778 * v7729)
  t338 = (v7774 ^ v7785)
  t339 = (v7811 ^ v7804)
  t340 = concat(0x0, ((v7825 == 1) ? 0x1 : 0x0))
  t341 = (v7855 ^ v7853)
  t342 = (v7857 * v7853)
  t343 = (v7868 >> 0x3c)
  t344 = (v7877 >> 0x28)
  t345 = zext<?>(v7888)
  t346 = (v7881 >> (zext<64>(extract<7:0>(v7870)) & 0x3f))
  t347 = (v7891 ^ v7864)
  t348 = (v7898 * v7853)
  t349 = zext<?>(v7909)
  t350 = (v7905 ^ v7785)
  t351 = (v7926 ^ v7919)
  t352 = concat(0x0, ((v7940 == 1) ? 0x1 : 0x0))
  t353 = zext<?>(v7955)
  t354 = (v7967 ^ v7965)
  t355 = (v7969 * v7965)
  t356 = (v7980 >> 0x3c)
  t357 = (v7989 >> 0x28)
  t358 = zext<?>(v8000)
  t359 = (v7993 >> (zext<64>(extract<7:0>(v7982)) & 0x3f))
  t360 = (v8003 ^ v7976)
  t361 = (v8010 * v7965)
  t362 = (v8017 ^ v7785)
  t363 = (v8028 ^ v8021)
  t364 = concat(0x0, ((v8035 == 1) ? 0x1 : 0x0))
  t365 = zext<?>(v8061)
  t366 = (v7126 ^ v8089)
  t367 = (v8091 * v8089)
  t368 = (v8102 >> 0x3c)
  t369 = (v8111 >> 0x28)
  t370 = zext<?>(v8122)
  t371 = (v8115 >> (zext<64>(extract<7:0>(v8104)) & 0x3f))
  t372 = (v8125 ^ v8098)
  t373 = (v8132 * v8089)
  t374 = (v8139 ^ v7785)
  t375 = (v7117 | v8161)
  t376 = (v8172 ^ v8170)
  t377 = (v8174 * v8170)
  t378 = (v8185 >> 0x3c)
  t379 = (v8194 >> 0x28)
  t380 = zext<?>(v8205)
  t381 = (v8198 >> (zext<64>(extract<7:0>(v8187)) & 0x3f))
  t382 = (v8208 ^ v8181)
  t383 = (v8215 * v8170)
  t384 = (v8228 ^ v8226)
  t385 = (v8230 * v8226)
  t386 = (v8241 >> 0x3c)
  t387 = (v8250 >> 0x28)
  t388 = zext<?>(v8261)
  t389 = (v8254 >> (zext<64>(extract<7:0>(v8243)) & 0x3f))
  t390 = (v8264 ^ v8237)
  t391 = (v8271 * v8226)
  t392 = (v8298 + v8143)
  t393 = (v8222 ^ v8278)
  t394 = concat(0x0, ((v8353 == 1) ? 0x1 : 0x0))
  t395 = zext<?>(v8357)
  t396 = (v8369 ^ v8367)
  t397 = (v8371 * v8367)
  t398 = (v8382 >> 0x3c)
  t399 = (v8391 >> 0x28)
  t400 = zext<?>(v8402)
  t401 = (v8395 >> (zext<64>(extract<7:0>(v8384)) & 0x3f))
  t402 = (v8405 ^ v8378)
  t403 = (v8412 * v8367)
  t404 = (v8419 ^ v8278)
  t405 = concat(0x0, ((v8454 == 1) ? 0x1 : 0x0))
  t406 = (v8467 ^ v8465)
  t407 = (v8469 * v8465)
  t408 = (v8480 >> 0x3c)
  t409 = (v8489 >> 0x28)
  t410 = zext<?>(v8500)
  t411 = (v8493 >> (zext<64>(extract<7:0>(v8482)) & 0x3f))
  t412 = (v8503 ^ v8476)
  t413 = (v8510 * v8465)
  t414 = (v8517 ^ v8278)
  t415 = concat(0x0, ((v8543 == 1) ? 0x1 : 0x0))
  t416 = (v8163 ^ v8560)
  t417 = (v8562 * v8560)
  t418 = (v8573 >> 0x3c)
  t419 = (v8582 >> 0x28)
  t420 = zext<?>(v8593)
  t421 = (v8586 >> (zext<64>(extract<7:0>(v8575)) & 0x3f))
  t422 = zext<?>(v8603)
  t423 = zext<?>(v8606)
  t424 = (v8596 ^ v8569)
  t425 = (v8634 * v8560)
  t426 = (v8641 ^ v8278)
  t427 = (v8667 ^ v8665)
  t428 = (v8669 * v8665)
  t429 = (v8680 >> 0x3c)
  t430 = (v8689 >> 0x28)
  t431 = zext<?>(v8702)
  t432 = (v8695 >> (zext<64>(extract<7:0>(v8682)) & 0x3f))
  t433 = (v8705 ^ v8676)
  t434 = (v8725 ^ v8721)
  t435 = (v8727 * v8721)
  t436 = (v8738 >> 0x3c)
  t437 = (v8747 >> 0x28)
  t438 = zext<?>(v8758)
  t439 = (v8751 >> (zext<64>(extract<7:0>(v8740)) & 0x3f))
  t440 = (v8719 * v8665)
  t441 = (v8768 ^ v3960)
  t442 = (v8761 ^ v8734)
  t443 = (v8790 * v8721)
  t444 = (v8803 ^ v8801)
  t445 = (v8805 * v8801)
  t446 = (v8816 >> 0x3c)
  t447 = (v8825 >> 0x28)
  t448 = zext<?>(v8836)
  t449 = (v8829 >> (zext<64>(extract<7:0>(v8818)) & 0x3f))
  t450 = (v8839 ^ v8812)
  t451 = (v8846 * v8801)
  t452 = (v8865 + v8652)
  t453 = (v8917 + v8772)
  t454 = (v8853 ^ v8797)
  t455 = concat(0x0, ((v8961 == 1) ? 0x1 : 0x0))
  t456 = (v8974 ^ v8972)
  t457 = (v8976 * v8972)
  t458 = (v8987 >> 0x3c)
  t459 = (v8996 >> 0x28)
  t460 = zext<?>(v9007)
  t461 = (v9000 >> (zext<64>(extract<7:0>(v8989)) & 0x3f))
  t462 = (v9010 ^ v8983)
  t463 = (v9017 * v8972)
  t464 = (v9024 ^ v8797)
  t465 = concat(0x0, ((v9050 == 1) ? 0x1 : 0x0))
  t466 = (v9069 ^ v9067)
  t467 = (v9071 * v9067)
  t468 = (v9082 >> 0x3c)
  t469 = (v9091 >> 0x28)
  t470 = zext<?>(v9102)
  t471 = (v9095 >> (zext<64>(extract<7:0>(v9084)) & 0x3f))
  t472 = (v9105 ^ v9078)
  t473 = (v9112 * v9067)
  t474 = zext<?>(v9123)
  t475 = concat(extract<63:8>(v9124), (((v8961 == 1) ? 0x1 : 0x0) & ((v9050 == 1) ? 0x1 : 0x0)))
  t476 = concat(extract<63:8>(v9124), 0x0)
  t477 = (v9119 ^ v8797)
  t478 = concat(0x0, ((v9164 == 1) ? 0x1 : 0x0))
  t479 = zext<?>(v9168)
  t480 = (v8723 ^ v9178)
  t481 = (v9180 * v9178)
  t482 = (v9191 >> 0x3c)
  t483 = (v9200 >> 0x28)
  t484 = zext<?>(v9211)
  t485 = (v9204 >> (zext<64>(extract<7:0>(v9193)) & 0x3f))
  t486 = (v9214 ^ v9187)
  t487 = (v9227 * v9178)
  t488 = (v9234 ^ v8797)
  t489 = (v9245 + v9238)
  t490 = concat(extract<63:8>(v9391), 0x0)
  t491 = (v9449 - v9442)
  t492 = (v9459 + v9451)
  t493 = (v9643 - v9636)
  t494 = (v9653 + v9645)
  t495 = (v9766 ^ v9762)
  t496 = (v9768 * v9762)
  t497 = (v9779 >> 0x3c)
  t498 = (v9788 >> 0x28)
  t499 = zext<?>(v9801)
  t500 = (v9794 >> (zext<64>(extract<7:0>(v9781)) & 0x3f))
  t501 = (v9823 ^ v9821)
  t502 = (v9825 * v9821)
  t503 = (v9836 >> 0x3c)
  t504 = (v9845 >> 0x28)
  t505 = zext<?>(v9856)
  t506 = (v9849 >> (zext<64>(extract<7:0>(v9838)) & 0x3f))
  t507 = (v9804 ^ v9775)
  t508 = (v9866 * v9762)
  t509 = (v9859 ^ v9832)
  t510 = (v9877 * v9821)
  t511 = (v9884 ^ v9873)
  t512 = (v9895 ^ v9888)
  t513 = (v9904 + v9897)
  t514 = (v9906 & 0xffffffffffffff00)
  t515 = (v9950 | v9943)
  t516 = (v9952 * v9959)
  t517 = (v10129 | v9943)
  t518 = (v10131 * v9959)
  t519 = (v10320 * v10327)
  t520 = (v10353 ^ v10349)
  t521 = (v10355 * v10349)
  t522 = (v10366 >> 0x3c)
  t523 = (v10375 >> 0x28)
  t524 = zext<?>(v10386)
  t525 = (v10379 >> (zext<64>(extract<7:0>(v10368)) & 0x3f))
  t526 = (v10389 ^ v10362)
  t527 = (v10396 * v10349)
  t528 = (v10351 ^ v10407)
  t529 = (v10409 * v10407)
  t530 = (v10420 >> 0x3c)
  t531 = (v10429 >> 0x28)
  t532 = zext<?>(v10440)
  t533 = (v10433 >> (zext<64>(extract<7:0>(v10422)) & 0x3f))
  t534 = (v10443 ^ v10416)
  t535 = (v10450 * v10407)
  t536 = (v10457 ^ v10403)
  t537 = (v10468 ^ v10461)
  t538 = (v10470 * v10327)
  t539 = (v10529 + v10521)
  t540 = (v10637 | v7820)
  t541 = (v10639 | v8030)
  t542 = concat(extract<63:8>(v10646), ((v10651 == 0) ? 0x1 : 0x0))
  t543 = (v10655 | v7324)
  t544 = concat(extract<63:8>(v10646), (((v10651 == 0) ? 0x1 : 0x0) | 0x1))
  t545 = (v10657 | v7510)
  t546 = concat(0x0, ((v10678 == 0) ? 0x1 : 0x0))
  t547 = concat(extract<63:8>(v10743), (v4300 | 0x1))
  t548 = concat(extract<63:8>(v10743), ((v4300 | 0x1) & 0x91))
  t549 = zext<?>(v10760)
  t550 = zext<?>(v10771)
  t551 = zext<?>(v10774)
  t552 = concat(0x0, (((v10678 == 0) ? 0x1 : 0x0) | 0x1))
  t553 = zext<?>(v10790)
  t554 = zext<?>(v10793)
  t555 = (v10819 * v10817)
  t556 = (v10825 + v10821)
  t557 = (v10827 * v3707)
  t558 = zext<?>(v10892)
  t559 = zext<?>(v10902)
  t560 = zext<?>(v10943)
  t561 = zext<?>(v10953)
  t562 = zext<?>(v10972)
  t563 = zext<?>(v10980)
  t564 = zext<?>(v11006)
  t565 = zext<?>(v11014)
  t566 = zext<?>(v11040)
  t567 = zext<?>(v11048)
  t568 = (v11161 * v11163)
  t569 = (v11163 * v11169)
  t570 = (v11459 * v11457)
  t571 = (v11627 - v11620)
  t572 = (v11684 - v11676)
  t573 = (v11694 + v11686)
  t574 = (v11718 + v11716)
  t575 = (v11744 - v11736)
  t576 = (v11754 + v11746)
  t577 = (v11768 + v8143)
  t578 = (v11770 + v11786)
  t579 = (v11806 + v8645)
  t580 = (v11808 + v11816)
  t581 = (v11836 + v8772)
  t582 = (v11838 + v11846)
  t583 = extract<63:56>(v2048)
  t584 = extract<55:48>(v2048)
  t585 = extract<47:40>(v2048)
  t586 = extract<39:32>(v2048)
  t587 = extract<31:24>(v2048)
  t588 = extract<23:16>(v2048)
  t589 = extract<15:8>(v2048)
  t590 = extract<63:56>(v2050)
  t591 = extract<55:48>(v2050)
  t592 = extract<47:40>(v2050)
  t593 = extract<39:32>(v2050)
  t594 = extract<31:24>(v2050)
  t595 = extract<23:16>(v2050)
  t596 = extract<15:8>(v2050)
  t597 = extract<63:56>(v2054)
  t598 = extract<55:48>(v2054)
  t599 = extract<47:40>(v2054)
  t600 = extract<39:32>(v2054)
  t601 = extract<31:24>(v2054)
  t602 = extract<23:16>(v2054)
  t603 = extract<15:8>(v2054)
  t604 = extract<63:56>(v2058)
  t605 = extract<55:48>(v2058)
  t606 = extract<47:40>(v2058)
  t607 = extract<39:32>(v2058)
  t608 = extract<31:24>(v2058)
  t609 = extract<23:16>(v2058)
  t610 = extract<15:8>(v2058)
  t611 = extract<63:56>(v2056)
  t612 = extract<55:48>(v2056)
  t613 = extract<47:40>(v2056)
  t614 = extract<39:32>(v2056)
  t615 = extract<31:24>(v2056)
  t616 = extract<23:16>(v2056)
  t617 = extract<15:8>(v2056)
  t618 = extract<63:56>(v2051)
  t619 = extract<55:48>(v2051)
  t620 = extract<47:40>(v2051)
  t621 = extract<39:32>(v2051)
  t622 = extract<31:24>(v2051)
  t623 = extract<23:16>(v2051)
  t624 = extract<15:8>(v2051)
  t625 = extract<63:56>(v2053)
  t626 = extract<55:48>(v2053)
  t627 = extract<47:40>(v2053)
  t628 = extract<39:32>(v2053)
  t629 = extract<31:24>(v2053)
  t630 = extract<23:16>(v2053)
  t631 = extract<15:8>(v2053)
  t632 = extract<63:56>(v2055)
  t633 = extract<55:48>(v2055)
  t634 = extract<47:40>(v2055)
  t635 = extract<39:32>(v2055)
  t636 = extract<31:24>(v2055)
  t637 = extract<23:16>(v2055)
  t638 = extract<15:8>(v2055)
  t639 = extract<63:56>(v2057)
  t640 = extract<55:48>(v2057)
  t641 = extract<47:40>(v2057)
  t642 = extract<39:32>(v2057)
  t643 = extract<31:24>(v2057)
  t644 = extract<23:16>(v2057)
  t645 = extract<15:8>(v2057)
  t646 = extract<63:56>(v2403)
  t647 = extract<55:48>(v2403)
  t648 = extract<47:40>(v2403)
  t649 = extract<39:32>(v2403)
  t650 = extract<31:24>(v2403)
  t651 = extract<23:16>(v2403)
  t652 = extract<15:8>(v2403)
  t653 = extract<63:56>(v2059)
  t654 = extract<55:48>(v2059)
  t655 = extract<47:40>(v2059)
  t656 = extract<39:32>(v2059)
  t657 = extract<31:24>(v2059)
  t658 = extract<23:16>(v2059)
  t659 = extract<15:8>(v2059)
  t660 = extract<63:56>(v2049)
  t661 = extract<55:48>(v2049)
  t662 = extract<47:40>(v2049)
  t663 = extract<39:32>(v2049)
  t664 = extract<31:24>(v2049)
  t665 = extract<23:16>(v2049)
  t666 = extract<15:8>(v2049)
  t667 = extract<63:56>(v3180)
  t668 = extract<55:48>(v3180)
  t669 = extract<47:40>(v3180)
  t670 = extract<39:32>(v3180)
  t671 = extract<31:24>(v3180)
  t672 = extract<23:16>(v3180)
  t673 = extract<15:8>(v3180)
  t674 = extract<63:56>(v3259)
  t675 = extract<55:48>(v3259)
  t676 = extract<47:40>(v3259)
  t677 = extract<39:32>(v3259)
  t678 = extract<31:24>(v3259)
  t679 = extract<23:16>(v3259)
  t680 = extract<15:8>(v3259)
  t681 = extract<63:56>(v3281)
  t682 = extract<55:48>(v3281)
  t683 = extract<47:40>(v3281)
  t684 = extract<39:32>(v3281)
  t685 = extract<31:24>(v3281)
  t686 = extract<23:16>(v3281)
  t687 = extract<15:8>(v3281)
  t688 = extract<31:0>(v3281)
  t689 = extract<31:0>(v3316)
  t690 = extract<31:0>(v3399)
  t691 = ((v3470 == 1) ? 0x1 : 0x0)
  t692 = extract<31:0>(v3472)
  t693 = extract<31:0>(v3498)
  t694 = extract<63:56>(v3445)
  t695 = extract<55:48>(v3445)
  t696 = extract<47:40>(v3445)
  t697 = extract<39:32>(v3445)
  t698 = extract<31:24>(v3445)
  t699 = extract<23:16>(v3445)
  t700 = extract<15:8>(v3445)
  t701 = extract<31:0>(v3614)
  t702 = extract<63:56>(v3668)
  t703 = extract<55:48>(v3668)
  t704 = extract<47:40>(v3668)
  t705 = extract<39:32>(v3668)
  t706 = extract<31:24>(v3668)
  t707 = extract<23:16>(v3668)
  t708 = extract<15:8>(v3668)
  t709 = extract<63:56>(v3681)
  t710 = extract<55:48>(v3681)
  t711 = extract<47:40>(v3681)
  t712 = extract<39:32>(v3681)
  t713 = extract<31:24>(v3681)
  t714 = extract<23:16>(v3681)
  t715 = extract<15:8>(v3681)
  t716 = extract<63:56>(v3707)
  t717 = extract<55:48>(v3707)
  t718 = extract<47:40>(v3707)
  t719 = extract<39:32>(v3707)
  t720 = extract<31:24>(v3707)
  t721 = extract<23:16>(v3707)
  t722 = extract<15:8>(v3707)
  t723 = extract<63:56>(v3772)
  t724 = extract<55:48>(v3772)
  t725 = extract<47:40>(v3772)
  t726 = extract<39:32>(v3772)
  t727 = extract<31:24>(v3772)
  t728 = extract<23:16>(v3772)
  t729 = extract<15:8>(v3772)
  t730 = (v3817 - v3824)
  t731 = ((v3839 == 1) ? 0x1 : 0x0)
  t732 = extract<31:0>(v3841)
  t733 = extract<31:0>(v3869)
  t734 = extract<31:0>(v3921)
  t735 = (v3971 - v3978)
  t736 = extract<31:0>(v3995)
  t737 = ((v3993 == 1) ? 0x1 : 0x0)
  t738 = extract<31:0>(v4024)
  t739 = extract<63:56>(v3960)
  t740 = extract<55:48>(v3960)
  t741 = extract<47:40>(v3960)
  t742 = extract<39:32>(v3960)
  t743 = extract<31:24>(v3960)
  t744 = extract<23:16>(v3960)
  t745 = extract<15:8>(v3960)
  t746 = (v4078 - v4098)
  t747 = extract<31:0>(v4115)
  t748 = ((v4113 == 1) ? 0x1 : 0x0)
  t749 = extract<31:0>(v4144)
  t750 = (v4117 & v3997)
  t751 = (v4191 - v4198)
  t752 = extract<31:0>(v4232)
  t753 = -(v4240)
  t754 = (v4243 & 0xfffff)
  t755 = (0x3 - extract<31:0>(v4232))
  t756 = (v4264 & 0xfffff)
  t757 = (v4183 & extract<31:0>(v4217))
  t758 = extract<63:56>(v4282)
  t759 = extract<55:48>(v4282)
  t760 = extract<47:40>(v4282)
  t761 = extract<39:32>(v4282)
  t762 = extract<31:24>(v4281)
  t763 = extract<23:16>(v4281)
  t764 = extract<15:8>(v4281)
  t765 = (((v3839 == 0) ? 0x1 : 0x0) | ((v3589 == 0) ? 0x1 : 0x0))
  t766 = zext<?>(v4300)
  t767 = extract<63:56>(v4302)
  t768 = extract<55:48>(v4302)
  t769 = extract<47:40>(v4302)
  t770 = extract<39:32>(v4302)
  t771 = extract<31:24>(v4301)
  t772 = extract<23:16>(v4301)
  t773 = extract<15:8>(v4301)
  t774 = extract<63:56>(v4315)
  t775 = extract<55:48>(v4315)
  t776 = extract<47:40>(v4315)
  t777 = extract<39:32>(v4315)
  t778 = extract<31:24>(v4315)
  t779 = extract<23:16>(v4315)
  t780 = extract<15:8>(v4315)
  t781 = (v4335 >> 0x14)
  t782 = (v4254 - 0x1)
  t783 = (v4273 - v4254)
  t784 = -(extract<31:0>(v4370))
  t785 = (v4378 >> 0xb)
  t786 = (v4387 & 0x1)
  t787 = (extract<31:0>(v4405) & 0x3)
  t788 = extract<31:0>(v4458)
  t789 = extract<31:0>(v4514)
  t790 = extract<63:56>(v4443)
  t791 = extract<55:48>(v4443)
  t792 = extract<47:40>(v4443)
  t793 = extract<39:32>(v4443)
  t794 = extract<31:24>(v4232)
  t795 = extract<23:16>(v4232)
  t796 = extract<15:8>(v4232)
  t797 = extract<31:0>(v4597)
  t798 = extract<31:0>(v4669)
  t799 = ((extract<7:0>(v4412) & (((v4736 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4412) & extract<7:0>(v4395)) ^ extract<7:0>(v4395))))) ^ (((v4736 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4412) & extract<7:0>(v4395)) ^ extract<7:0>(v4395)))))
  t800 = zext<?>(v4763)
  t801 = extract<63:56>(v4765)
  t802 = extract<55:48>(v4765)
  t803 = extract<47:40>(v4765)
  t804 = extract<39:32>(v4765)
  t805 = extract<31:24>(v4764)
  t806 = extract<23:16>(v4764)
  t807 = extract<15:8>(v4764)
  t808 = extract<31:0>(v4889)
  t809 = extract<31:0>(v4941)
  t810 = extract<31:0>(v5008)
  t811 = extract<31:0>(v5129)
  t812 = (v5168 - v5175)
  t813 = extract<31:0>(v5228)
  t814 = (extract<31:0>(v5209) & extract<31:0>(v5110))
  t815 = extract<31:0>(v5301)
  t816 = extract<63:56>(v4872)
  t817 = extract<55:48>(v4872)
  t818 = extract<47:40>(v4872)
  t819 = extract<39:32>(v4872)
  t820 = extract<31:0>(v5384)
  t821 = extract<31:0>(v5474)
  t822 = (v5513 - v5520)
  t823 = (extract<31:0>(v5536) & extract<31:0>(v5457))
  t824 = extract<63:56>(v5539)
  t825 = extract<55:48>(v5539)
  t826 = extract<47:40>(v5539)
  t827 = extract<39:32>(v5539)
  t828 = extract<31:24>(v5538)
  t829 = extract<23:16>(v5538)
  t830 = extract<15:8>(v5538)
  t831 = extract<31:0>(v6896)
  t832 = (v6898 & extract<31:0>(v3841))
  t833 = extract<31:0>(v6933)
  t834 = extract<63:56>(v6972)
  t835 = extract<55:48>(v6972)
  t836 = extract<47:40>(v6972)
  t837 = extract<39:32>(v6972)
  t838 = extract<31:24>(v6972)
  t839 = extract<23:16>(v6972)
  t840 = extract<15:8>(v6972)
  t841 = (v5538 | v5265)
  t842 = extract<31:0>(v7151)
  t843 = extract<31:0>(v7208)
  t844 = extract<63:56>(v7324)
  t845 = extract<55:48>(v7324)
  t846 = extract<47:40>(v7324)
  t847 = extract<39:32>(v7324)
  t848 = extract<31:24>(v7324)
  t849 = extract<23:16>(v7324)
  t850 = extract<15:8>(v7324)
  t851 = extract<31:0>(v7361)
  t852 = extract<63:56>(v7418)
  t853 = extract<55:48>(v7418)
  t854 = extract<47:40>(v7418)
  t855 = extract<39:32>(v7418)
  t856 = extract<31:24>(v7418)
  t857 = extract<23:16>(v7418)
  t858 = extract<15:8>(v7418)
  t859 = extract<31:0>(v7455)
  t860 = extract<63:56>(v7510)
  t861 = extract<55:48>(v7510)
  t862 = extract<47:40>(v7510)
  t863 = extract<39:32>(v7510)
  t864 = extract<31:24>(v7510)
  t865 = extract<23:16>(v7510)
  t866 = extract<15:8>(v7510)
  t867 = extract<31:0>(v7547)
  t868 = (extract<31:0>(v7528) & extract<31:0>(v7436))
  t869 = extract<63:56>(v7594)
  t870 = extract<55:48>(v7594)
  t871 = extract<47:40>(v7594)
  t872 = extract<39:32>(v7594)
  t873 = extract<31:24>(v7594)
  t874 = extract<23:16>(v7594)
  t875 = extract<15:8>(v7594)
  t876 = extract<31:0>(v7694)
  t877 = extract<31:0>(v7746)
  t878 = extract<63:56>(v7820)
  t879 = extract<55:48>(v7820)
  t880 = extract<47:40>(v7820)
  t881 = extract<39:32>(v7820)
  t882 = extract<31:24>(v7820)
  t883 = extract<23:16>(v7820)
  t884 = extract<15:8>(v7820)
  t885 = extract<31:0>(v7870)
  t886 = extract<31:0>(v7840)
  t887 = extract<63:56>(v7935)
  t888 = extract<55:48>(v7935)
  t889 = extract<47:40>(v7935)
  t890 = extract<39:32>(v7935)
  t891 = extract<31:24>(v7935)
  t892 = extract<23:16>(v7935)
  t893 = extract<15:8>(v7935)
  t894 = extract<31:0>(v7953)
  t895 = ((v7940 == 1) ? 0x1 : 0x0)
  t896 = extract<31:0>(v7982)
  t897 = extract<63:56>(v8030)
  t898 = extract<55:48>(v8030)
  t899 = extract<47:40>(v8030)
  t900 = extract<39:32>(v8030)
  t901 = extract<31:24>(v8030)
  t902 = extract<23:16>(v8030)
  t903 = extract<15:8>(v8030)
  t904 = ((v8035 == 1) ? 0x1 : 0x0)
  t905 = extract<31:0>(v8050)
  t906 = (v7955 & extract<31:0>(v8050))
  t907 = extract<31:0>(v8104)
  t908 = extract<63:56>(v8143)
  t909 = extract<55:48>(v8143)
  t910 = extract<47:40>(v8143)
  t911 = extract<39:32>(v8143)
  t912 = extract<31:24>(v8143)
  t913 = extract<23:16>(v8143)
  t914 = extract<15:8>(v8143)
  t915 = extract<31:0>(v8187)
  t916 = extract<31:0>(v8243)
  t917 = (v8331 - v8338)
  t918 = extract<31:0>(v8355)
  t919 = ((v8353 == 1) ? 0x1 : 0x0)
  t920 = extract<31:0>(v8384)
  t921 = (v8432 - v8439)
  t922 = ((v8454 == 1) ? 0x1 : 0x0)
  t923 = extract<31:0>(v8456)
  t924 = extract<31:0>(v8482)
  t925 = (v8521 - v8528)
  t926 = extract<31:0>(v8575)
  t927 = (v8603 & extract<31:0>(v8547))
  t928 = extract<63:56>(v8645)
  t929 = extract<55:48>(v8645)
  t930 = extract<47:40>(v8645)
  t931 = extract<39:32>(v8645)
  t932 = extract<31:24>(v8645)
  t933 = extract<23:16>(v8645)
  t934 = extract<15:8>(v8645)
  t935 = extract<31:0>(v8682)
  t936 = extract<31:0>(v8740)
  t937 = extract<63:56>(v8772)
  t938 = extract<55:48>(v8772)
  t939 = extract<47:40>(v8772)
  t940 = extract<39:32>(v8772)
  t941 = extract<31:24>(v8772)
  t942 = extract<23:16>(v8772)
  t943 = extract<15:8>(v8772)
  t944 = extract<31:0>(v8818)
  t945 = (v8939 - v8946)
  t946 = ((v8961 == 1) ? 0x1 : 0x0)
  t947 = extract<31:0>(v8963)
  t948 = extract<31:0>(v8989)
  t949 = (v9028 - v9035)
  t950 = extract<31:0>(v9084)
  t951 = (v9142 - v9149)
  t952 = extract<31:0>(v9166)
  t953 = ((v9164 == 1) ? 0x1 : 0x0)
  t954 = extract<31:0>(v9193)
  t955 = extract<31:0>(v9781)
  t956 = extract<31:0>(v9838)
  t957 = extract<31:0>(v10368)
  t958 = extract<31:0>(v10422)
  t959 = ((v4300 | 0x1) & 0x91)
  t960 = zext<?>(v10759)
  t961 = (((v10651 == 0) ? 0x1 : 0x0) | 0x1)
  t962 = zext<?>(v10770)
  t963 = (v10771 & v10760)
  t964 = (((v10678 == 0) ? 0x1 : 0x0) | 0x1)
  t965 = zext<?>(v10789)
  t966 = (v10790 & v10774)
  t967 = extract<63:56>(v10835)
  t968 = extract<55:48>(v10835)
  t969 = extract<47:40>(v10835)
  t970 = extract<39:32>(v10835)
  t971 = extract<31:24>(v10835)
  t972 = extract<23:16>(v10835)
  t973 = extract<15:8>(v10835)
  t974 = (extract<31:0>(v10890) & extract<31:0>(v9166))
  t975 = (extract<31:0>(v10941) & extract<31:0>(v8050))
  t976 = (extract<31:0>(v10970) & extract<31:0>(v3995))
  t977 = (extract<31:0>(v11004) & extract<31:0>(v3472))
  t978 = (extract<31:0>(v11038) & extract<31:0>(v8355))
  t979 = extract<63:56>(v11469)
  t980 = extract<55:48>(v11469)
  t981 = extract<47:40>(v11469)
  t982 = extract<39:32>(v11469)
  t983 = extract<31:24>(v11469)
  t984 = extract<23:16>(v11469)
  t985 = extract<15:8>(v11469)
  t986 = extract<63:56>(v12243)
  t987 = extract<55:48>(v12243)
  t988 = extract<47:40>(v12243)
  t989 = extract<39:32>(v12243)
  t990 = extract<31:24>(v12243)
  t991 = extract<23:16>(v12243)
  t992 = extract<15:8>(v12243)
  t993 = extract<63:56>(v12219)
  t994 = extract<55:48>(v12219)
  t995 = extract<47:40>(v12219)
  t996 = extract<39:32>(v12219)
  t997 = extract<31:24>(v12219)
  t998 = extract<23:16>(v12219)
  t999 = extract<15:8>(v12219)
  t1000 = extract<63:56>(v12241)
  t1001 = extract<55:48>(v12241)
  t1002 = extract<47:40>(v12241)
  t1003 = extract<39:32>(v12241)
  t1004 = extract<31:24>(v12241)
  t1005 = extract<23:16>(v12241)
  t1006 = extract<15:8>(v12241)
  t1007 = extract<63:56>(v12227)
  t1008 = extract<55:48>(v12227)
  t1009 = extract<47:40>(v12227)
  t1010 = extract<39:32>(v12227)
  t1011 = extract<31:24>(v12227)
  t1012 = extract<23:16>(v12227)
  t1013 = extract<15:8>(v12227)
  t1014 = extract<63:56>(v12259)
  t1015 = extract<55:48>(v12259)
  t1016 = extract<47:40>(v12259)
  t1017 = extract<39:32>(v12259)
  t1018 = extract<31:24>(v12259)
  t1019 = extract<23:16>(v12259)
  t1020 = extract<15:8>(v12259)
  t1021 = extract<63:56>(v12257)
  t1022 = extract<55:48>(v12257)
  t1023 = extract<47:40>(v12257)
  t1024 = extract<39:32>(v12257)
  t1025 = extract<31:24>(v12257)
  t1026 = extract<23:16>(v12257)
  t1027 = extract<15:8>(v12257)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a66517: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c83821: mov rbp, rsp
    rbp = v2770;

    // 0x140c8382b: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140c83833: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x140c8386b: mov rbx, rcx
    rbx = v2836;

    // 0x140c83875: mov rcx, rax
    rcx = v2840;

    // 0x140c83878: mov r14, rax
    r14 = v2840;

    // 0x140c8387e: mov rax, rcx
    rax = v2846;

    // 0x140c83881: mov r9, rcx
    r9 = v2846;

    // 0x140c8389b: add r10, rcx
    r10 = v2880;

    // 0x140c838e5: mov rax, r9
    rax = v2856;

    // 0x140c838ff: add r8, rcx
    r8 = v3007;

    // 0x140c8392d: mov rax, r9
    rax = v2856;

    // 0x140c83948: mov r9, rdi
    r9 = v2792;

    // 0x140c83952: add rdx, rcx
    rdx = v3110;

    // 0x140c83966: add rax, qword ptr [r12 + 0xf8]
    rax = t1;

    // 0x140c8396e: mov rcx, r14
    rcx = v2844;

    // 0x140c83971: sub rcx, rax
    rcx = t2;

    // 0x140c83974: mov rdx, r12
    rdx = v2673;

    // 0x140c83981: add rdi, rcx
    rdi = t3;

    // 0x140c83988: add rdi, rax
    rdi = v3146;

    // 0x140c839b5: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140c839d1: imul rcx, rax
    rcx = t4;

    // 0x140c839d9: mov r12d, ecx
    r12 = t5;

    // 0x140c839e6: mov r14, r12
    r14 = v3297;

    // 0x140c839e9: xor r14, r15
    r14 = t6;

    // 0x140c839ec: imul r14, r15
    r14 = t7;

    // 0x140c839f0: mov rax, r14
    rax = v3310;

    // 0x140c839f3: shr rax, 0x3c
    rax = t8;

    // 0x140c83a02: mov rbx, r14
    rbx = v3310;

    // 0x140c83a08: shr rbx, cl
    rbx = t9;

    // 0x140c83a0b: mov ecx, eax
    rcx = t10;

    // 0x140c83a0d: shr rbx, cl
    rbx = t11;

    // 0x140c83a2e: mov rax, r12
    rax = v3297;

    // 0x140c83a31: xor rax, rsi
    rax = t12;

    // 0x140c83a34: imul rax, rsi
    rax = t13;

    // 0x140c83a38: mov r9, rax
    r9 = v3393;

    // 0x140c83a3b: shr r9, 0x3c
    r9 = t14;

    // 0x140c83a3f: mov rdi, rax
    rdi = v3393;

    // 0x140c83a45: shr rdi, cl
    rdi = t15;

    // 0x140c83a48: mov ecx, r9d
    rcx = t16;

    // 0x140c83a4b: shr rdi, cl
    rdi = t17;

    // 0x140c83a4e: xor rbx, r14
    rbx = t18;

    // 0x140c83a51: imul rbx, r15
    rbx = t19;

    // 0x140c83a55: xor rdi, rax
    rdi = t20;

    // 0x140c83a58: imul rdi, rsi
    rdi = t21;

    // 0x140c83a5c: xor rbx, rdi
    rbx = t22;

    // 0x140c83a6b: xor r14, rbx
    r14 = t23;

    // 0x140c83a6e: sete al
    rax = t24;

    // 0x140c83a81: mov r9, r12
    r9 = v3297;

    // 0x140c83a84: xor r9, rsi
    r9 = t25;

    // 0x140c83a87: imul r9, rsi
    r9 = t26;

    // 0x140c83a8b: mov rax, r9
    rax = v3492;

    // 0x140c83a8e: shr rax, 0x3c
    rax = t27;

    // 0x140c83a92: mov rbx, r9
    rbx = v3492;

    // 0x140c83a98: shr rbx, cl
    rbx = t28;

    // 0x140c83a9b: mov ecx, eax
    rcx = t29;

    // 0x140c83a9d: shr rbx, cl
    rbx = t30;

    // 0x140c83aa0: xor rbx, r9
    rbx = t31;

    // 0x140c83aa3: imul rbx, rsi
    rbx = t32;

    // 0x140c83aa7: xor rbx, rdi
    rbx = t33;

    // 0x140c83aba: xor rax, rbx
    rax = t34;

    // 0x140c83abd: sete cl
    rcx = t35;

    // 0x140c83ac7: or rax, r14
    rax = t36;

    // 0x140c83ad7: setne r15b
    r15 = t37;

    // 0x140c83ae5: mov rsi, r12
    rsi = v3297;

    // 0x140c83ae8: xor rsi, rbx
    rsi = t38;

    // 0x140c83aeb: imul rsi, rbx
    rsi = t39;

    // 0x140c83aef: mov rax, rsi
    rax = v3608;

    // 0x140c83af2: shr rax, 0x3c
    rax = t40;

    // 0x140c83af6: mov r9, rsi
    r9 = v3608;

    // 0x140c83afc: shr r9, cl
    r9 = t41;

    // 0x140c83aff: mov ecx, eax
    rcx = t42;

    // 0x140c83b01: shr r9, cl
    r9 = t43;

    // 0x140c83b0f: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x140c83b19: mov rax, qword ptr [rdx + 8]
    rax = v2048;

    // 0x140c83b24: mov rax, qword ptr [rdx + 0x30]
    rax = v2050;

    // 0x140c83b3a: mov rax, qword ptr [rdx + 0x50]
    rax = v2054;

    // 0x140c83b45: mov rax, qword ptr [rdx + 0xc0]
    rax = v2390;

    // 0x140c83b6f: mov rax, qword ptr [rdx + 0xf0]
    rax = v2406;

    // 0x140c83b7d: mov rax, qword ptr [rdx + 0x170]
    rax = v2049;

    // 0x140c83b9b: xor r9, rsi
    r9 = t44;

    // 0x140c83b9e: imul r9, rbx
    r9 = t45;

    // 0x140c83ba2: xor r9, rdi
    r9 = t46;

    // 0x140c83bb4: sete cl
    rcx = t47;

    // 0x140c83bbd: setne r10b
    r10 = t48;

    // 0x140c83bcb: mov rsi, r12
    rsi = v3297;

    // 0x140c83bce: xor rsi, r14
    rsi = t49;

    // 0x140c83bd1: imul rsi, r14
    rsi = t50;

    // 0x140c83bd5: mov rax, rsi
    rax = v3863;

    // 0x140c83bd8: shr rax, 0x3c
    rax = t51;

    // 0x140c83bdc: mov rbx, rsi
    rbx = v3863;

    // 0x140c83be2: shr rbx, cl
    rbx = t52;

    // 0x140c83be5: mov ecx, eax
    rcx = t53;

    // 0x140c83be7: shr rbx, cl
    rbx = t54;

    // 0x140c83bea: xor rbx, rsi
    rbx = t55;

    // 0x140c83bf7: mov r9, r12
    r9 = v3297;

    // 0x140c83bfa: xor r9, rsi
    r9 = t56;

    // 0x140c83bfd: imul r9, rsi
    r9 = t57;

    // 0x140c83c01: mov rax, r9
    rax = v3915;

    // 0x140c83c04: shr rax, 0x3c
    rax = t58;

    // 0x140c83c08: mov rdx, r9
    rdx = v3915;

    // 0x140c83c0e: shr rdx, cl
    rdx = t59;

    // 0x140c83c11: mov ecx, eax
    rcx = t60;

    // 0x140c83c13: shr rdx, cl
    rdx = t61;

    // 0x140c83c16: imul rbx, r14
    rbx = t62;

    // 0x140c83c1a: xor rdx, r9
    rdx = t63;

    // 0x140c83c1d: imul rdx, rsi
    rdx = t64;

    // 0x140c83c21: or r10b, r15b
    r10 = t65;

    // 0x140c83c24: xor rbx, rdx
    rbx = t66;

    // 0x140c83c36: sete cl
    rcx = t67;

    // 0x140c83c39: mov r11d, ecx
    r11 = t68;

    // 0x140c83c4c: mov r9, r12
    r9 = v3297;

    // 0x140c83c4f: xor r9, rsi
    r9 = t69;

    // 0x140c83c52: imul r9, rsi
    r9 = t70;

    // 0x140c83c56: mov rax, r9
    rax = v4018;

    // 0x140c83c59: shr rax, 0x3c
    rax = t71;

    // 0x140c83c5d: mov rbx, r9
    rbx = v4018;

    // 0x140c83c63: shr rbx, cl
    rbx = t72;

    // 0x140c83c66: mov ecx, eax
    rcx = t73;

    // 0x140c83c68: shr rbx, cl
    rbx = t74;

    // 0x140c83c75: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3034;

    // 0x140c83c7d: xor rbx, r9
    rbx = t75;

    // 0x140c83c80: imul rbx, rsi
    rbx = t76;

    // 0x140c83c84: xor rbx, rdx
    rbx = t77;

    // 0x140c83c87: mov r14, rdx
    r14 = v3960;

    // 0x140c83ca0: sete cl
    rcx = t78;

    // 0x140c83ca3: mov edx, ecx
    rdx = t79;

    // 0x140c83cb5: mov r8, r12
    r8 = v3297;

    // 0x140c83cb8: xor r8, rsi
    r8 = t80;

    // 0x140c83cbb: imul r8, rsi
    r8 = t81;

    // 0x140c83cbf: mov rax, r8
    rax = v4138;

    // 0x140c83cc2: shr rax, 0x3c
    rax = t82;

    // 0x140c83cc6: mov r9, r8
    r9 = v4138;

    // 0x140c83ccc: shr r9, cl
    r9 = t83;

    // 0x140c83ccf: mov ecx, eax
    rcx = t84;

    // 0x140c83cd1: shr r9, cl
    r9 = t85;

    // 0x140c83cd4: xor r9, r8
    r9 = t86;

    // 0x140c83cd7: imul r9, rsi
    r9 = t87;

    // 0x140c83cdb: and edx, r11d
    rdx = t88;

    // 0x140c83cde: xor r9, r14
    r9 = t89;

    // 0x140c83cf0: sete cl
    rcx = t90;

    // 0x140c83cf3: mov r8, rcx
    r8 = v4215;

    // 0x140c83d07: add rax, qword ptr [rbp - 0x38]
    rax = t91;

    // 0x140c83d0b: mov ecx, eax
    rcx = t92;

    // 0x140c83d0d: neg ecx
    rcx = t93;

    // 0x140c83d14: and ecx, esi
    rcx = t94;

    // 0x140c83d1b: sub ebx, eax
    rbx = t95;

    // 0x140c83d1d: and ebx, esi
    rbx = t96;

    // 0x140c83d1f: and edx, r8d
    rdx = t97;

    // 0x140c83d26: movzx esi, r10b
    rsi = t98;

    // 0x140c83d31: or rdx, rsi
    rdx = t99;

    // 0x140c83d34: mov rdi, rdx
    rdi = v4315;

    // 0x140c83d3b: mov esi, eax
    rsi = t100;

    // 0x140c83d3d: shr esi, 0x14
    rsi = t101;

    // 0x140c83d43: sbb si, -1
    rsi = t102;

    // 0x140c83d49: sbb si, 0
    rsi = t103;

    // 0x140c83d4d: neg esi
    rsi = t104;

    // 0x140c83d4f: shr esi, 0xb
    rsi = t105;

    // 0x140c83d52: and esi, 1
    rsi = t106;

    // 0x140c83d55: mov r8, rax
    r8 = v4232;

    // 0x140c83d58: shr r8, 0x1f
    r8 = t107;

    // 0x140c83d5c: and r8d, 3
    r8 = t108;

    // 0x140c83d60: mov r10d, r8d
    r10 = t108;

    // 0x140c83d63: and r10b, sil
    r10 = t109;

    // 0x140c83d66: xor r10b, sil
    r10 = t110;

    // 0x140c83d69: mov eax, eax
    rax = t111;

    // 0x140c83d75: mov r9, rax
    r9 = v4437;

    // 0x140c83d78: mov rdx, rax
    rdx = v4437;

    // 0x140c83d7b: xor r9, rsi
    r9 = t112;

    // 0x140c83d7e: imul r9, rsi
    r9 = t113;

    // 0x140c83d82: mov rax, r9
    rax = v4452;

    // 0x140c83d85: shr rax, 0x3c
    rax = t114;

    // 0x140c83d89: mov rbx, r9
    rbx = v4452;

    // 0x140c83d8f: shr rbx, cl
    rbx = t115;

    // 0x140c83d92: mov ecx, eax
    rcx = t116;

    // 0x140c83d94: shr rbx, cl
    rbx = t117;

    // 0x140c83d97: xor rbx, r9
    rbx = t118;

    // 0x140c83d9a: imul rbx, rsi
    rbx = t119;

    // 0x140c83da8: mov r9, rdx
    r9 = v4443;

    // 0x140c83dab: xor r9, rsi
    r9 = t120;

    // 0x140c83dae: imul r9, rsi
    r9 = t121;

    // 0x140c83db2: mov rax, r9
    rax = v4508;

    // 0x140c83db5: shr rax, 0x3c
    rax = t122;

    // 0x140c83db9: mov r15, r9
    r15 = v4508;

    // 0x140c83dbf: shr r15, cl
    r15 = t123;

    // 0x140c83dc2: mov ecx, eax
    rcx = t124;

    // 0x140c83dc4: shr r15, cl
    r15 = t125;

    // 0x140c83dc7: xor r15, r9
    r15 = t126;

    // 0x140c83dca: imul r15, rsi
    r15 = t127;

    // 0x140c83dce: xor rbx, r15
    rbx = t128;

    // 0x140c83ddb: xor r11, rbx
    r11 = t129;

    // 0x140c83de8: mov r9, rdx
    r9 = v4443;

    // 0x140c83df2: xor r9, rsi
    r9 = t130;

    // 0x140c83df5: imul r9, rsi
    r9 = t131;

    // 0x140c83df9: mov rax, r9
    rax = v4591;

    // 0x140c83dfc: shr rax, 0x3c
    rax = t132;

    // 0x140c83e00: mov r14, r9
    r14 = v4591;

    // 0x140c83e06: shr r14, cl
    r14 = t133;

    // 0x140c83e09: mov ecx, eax
    rcx = t134;

    // 0x140c83e0b: shr r14, cl
    r14 = t135;

    // 0x140c83e0e: xor r14, r9
    r14 = t136;

    // 0x140c83e11: imul r14, rsi
    r14 = t137;

    // 0x140c83e15: xor r14, r15
    r14 = t138;

    // 0x140c83e22: xor rbx, r14
    rbx = t139;

    // 0x140c83e2f: mov r9, rdx
    r9 = v4443;

    // 0x140c83e32: xor r9, rsi
    r9 = t140;

    // 0x140c83e35: imul r9, rsi
    r9 = t141;

    // 0x140c83e39: mov rax, r9
    rax = v4663;

    // 0x140c83e3c: shr rax, 0x3c
    rax = t142;

    // 0x140c83e40: mov r14, r9
    r14 = v4663;

    // 0x140c83e46: shr r14, cl
    r14 = t143;

    // 0x140c83e49: mov ecx, eax
    rcx = t144;

    // 0x140c83e4b: shr r14, cl
    r14 = t145;

    // 0x140c83e4e: or rbx, r11
    rbx = t146;

    // 0x140c83e51: xor r14, r9
    r14 = t147;

    // 0x140c83e54: imul r14, rsi
    r14 = t148;

    // 0x140c83e58: xor r14, r15
    r14 = t149;

    // 0x140c83e65: xor rax, r14
    rax = t150;

    // 0x140c83e68: or rax, rbx
    rax = t151;

    // 0x140c83e6b: not r10b
    r10 = t152;

    // 0x140c83e6e: setne al
    rax = t153;

    // 0x140c83e71: and al, r10b
    rax = t154;

    // 0x140c83e74: and r8b, al
    r8 = t155;

    // 0x140c83e77: xor r8b, al
    r8 = t156;

    // 0x140c83e7a: movzx ecx, r8b
    rcx = t157;

    // 0x140c83e85: mov rax, rdi
    rax = v4322;

    // 0x140c83e88: or rax, rcx
    rax = t158;

    // 0x140c83e8b: imul rax, qword ptr [rbp - 0xa0]
    rax = t159;

    // 0x140c83e93: mov r10, qword ptr [rbp - 0x30]
    r10 = v2792;

    // 0x140c83e97: mov rcx, r10
    rcx = v4791;

    // 0x140c83eb5: add r9, rax
    r9 = t160;

    // 0x140c83ecc: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2794;

    // 0x140c83eed: mov rdi, r12
    rdi = v3297;

    // 0x140c83ef0: mov rbx, r12
    rbx = v3297;

    // 0x140c83ef3: xor rbx, r11
    rbx = t161;

    // 0x140c83ef6: imul rbx, r11
    rbx = t162;

    // 0x140c83efa: mov rsi, rbx
    rsi = v4883;

    // 0x140c83efd: shr rsi, 0x3c
    rsi = t163;

    // 0x140c83f01: mov rax, rbx
    rax = v4883;

    // 0x140c83f07: shr rax, cl
    rax = t164;

    // 0x140c83f0a: mov ecx, esi
    rcx = t165;

    // 0x140c83f0c: shr rax, cl
    rax = t166;

    // 0x140c83f0f: xor rax, rbx
    rax = t167;

    // 0x140c83f1c: mov r15, r12
    r15 = v3297;

    // 0x140c83f1f: xor r15, r14
    r15 = t168;

    // 0x140c83f22: imul r15, r14
    r15 = t169;

    // 0x140c83f26: mov rsi, r15
    rsi = v4935;

    // 0x140c83f29: shr rsi, 0x3c
    rsi = t170;

    // 0x140c83f2d: mov rbx, r15
    rbx = v4935;

    // 0x140c83f33: shr rbx, cl
    rbx = t171;

    // 0x140c83f36: mov ecx, esi
    rcx = t172;

    // 0x140c83f38: shr rbx, cl
    rbx = t173;

    // 0x140c83f3b: imul rax, r11
    rax = t174;

    // 0x140c83f3f: xor rbx, r15
    rbx = t175;

    // 0x140c83f42: imul rbx, r14
    rbx = t176;

    // 0x140c83f46: xor rbx, rax
    rbx = t177;

    // 0x140c83f53: mov r14, r12
    r14 = v3297;

    // 0x140c83f56: xor r14, r11
    r14 = t178;

    // 0x140c83f59: imul r14, r11
    r14 = t179;

    // 0x140c83f5d: mov rsi, r14
    rsi = v5002;

    // 0x140c83f60: shr rsi, 0x3c
    rsi = t180;

    // 0x140c83f64: mov r15, r14
    r15 = v5002;

    // 0x140c83f6a: shr r15, cl
    r15 = t181;

    // 0x140c83f6d: mov ecx, esi
    rcx = t182;

    // 0x140c83f6f: shr r15, cl
    r15 = t183;

    // 0x140c83f7c: xor rcx, rbx
    rcx = t184;

    // 0x140c83f7f: xor r15, r14
    r15 = t185;

    // 0x140c83f82: imul r15, r11
    r15 = t186;

    // 0x140c83f86: xor r15, rax
    r15 = t187;

    // 0x140c83f93: xor rsi, r15
    rsi = t188;

    // 0x140c83faf: or rsi, rcx
    rsi = t189;

    // 0x140c83fb2: sete r11b
    r11 = t190;

    // 0x140c83fc0: mov r14, r12
    r14 = v3297;

    // 0x140c83fc3: xor r14, rbx
    r14 = t191;

    // 0x140c83fc6: imul r14, rbx
    r14 = t192;

    // 0x140c83fca: mov rsi, r14
    rsi = v5123;

    // 0x140c83fcd: shr rsi, 0x3c
    rsi = t193;

    // 0x140c83fd1: mov r15, r14
    r15 = v5123;

    // 0x140c83fd7: shr r15, cl
    r15 = t194;

    // 0x140c83fda: mov ecx, esi
    rcx = t195;

    // 0x140c83fdc: shr r15, cl
    r15 = t196;

    // 0x140c83fdf: xor r15, r14
    r15 = t197;

    // 0x140c83fe2: imul r15, rbx
    r15 = t198;

    // 0x140c83fe6: xor r15, rax
    r15 = t199;

    // 0x140c84002: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3118;

    // 0x140c84012: sete al
    rax = t200;

    // 0x140c8401f: mov r14, rdi
    r14 = v4872;

    // 0x140c84022: xor r14, rbx
    r14 = t201;

    // 0x140c84025: imul r14, rbx
    r14 = t202;

    // 0x140c84029: mov rsi, r14
    rsi = v5222;

    // 0x140c8402c: shr rsi, 0x3c
    rsi = t203;

    // 0x140c84030: mov r15, r14
    r15 = v5222;

    // 0x140c84036: shr r15, cl
    r15 = t204;

    // 0x140c84039: mov ecx, esi
    rcx = t205;

    // 0x140c8403b: shr r15, cl
    r15 = t206;

    // 0x140c84048: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3180;

    // 0x140c84051: and eax, r11d
    rax = t207;

    // 0x140c84054: xor r15, r14
    r15 = t208;

    // 0x140c84057: imul r15, rbx
    r15 = t209;

    // 0x140c84065: mov rbx, rdi
    rbx = v4872;

    // 0x140c84068: xor rbx, r11
    rbx = t210;

    // 0x140c8406b: imul rbx, r11
    rbx = t211;

    // 0x140c8406f: mov rsi, rbx
    rsi = v5295;

    // 0x140c84072: shr rsi, 0x3c
    rsi = t212;

    // 0x140c84076: mov r14, rbx
    r14 = v5295;

    // 0x140c8407c: shr r14, cl
    r14 = t213;

    // 0x140c8407f: mov ecx, esi
    rcx = t214;

    // 0x140c84081: shr r14, cl
    r14 = t215;

    // 0x140c84084: xor r14, rbx
    r14 = t216;

    // 0x140c84087: imul r14, r11
    r14 = t217;

    // 0x140c8408b: xor r14, r15
    r14 = t218;

    // 0x140c84098: xor r11, r14
    r11 = t219;

    // 0x140c840a5: mov r14, rdi
    r14 = v4872;

    // 0x140c840af: xor r14, rbx
    r14 = t220;

    // 0x140c840b2: imul r14, rbx
    r14 = t221;

    // 0x140c840b6: mov rsi, r14
    rsi = v5378;

    // 0x140c840b9: shr rsi, 0x3c
    rsi = t222;

    // 0x140c840bd: mov r12, r14
    r12 = v5378;

    // 0x140c840c3: shr r12, cl
    r12 = t223;

    // 0x140c840c6: mov ecx, esi
    rcx = t224;

    // 0x140c840c8: shr r12, cl
    r12 = t225;

    // 0x140c840cb: xor r12, r14
    r12 = t226;

    // 0x140c840ce: imul r12, rbx
    r12 = t227;

    // 0x140c840d2: xor r12, r15
    r12 = t228;

    // 0x140c840df: xor rcx, r12
    rcx = t229;

    // 0x140c840e2: imul r8, rax
    r8 = t230;

    // 0x140c840e8: or rcx, r11
    rcx = t231;

    // 0x140c840eb: sete bl
    rbx = t232;

    // 0x140c840f8: xor rdi, r11
    rdi = t233;

    // 0x140c840fb: imul rdi, r11
    rdi = t234;

    // 0x140c840ff: mov rsi, rdi
    rsi = v5468;

    // 0x140c84102: shr rsi, 0x3c
    rsi = t235;

    // 0x140c84106: mov r12, rdi
    r12 = v5468;

    // 0x140c8410c: shr r12, cl
    r12 = t236;

    // 0x140c8410f: mov ecx, esi
    rcx = t237;

    // 0x140c84111: shr r12, cl
    r12 = t238;

    // 0x140c84114: xor r12, rdi
    r12 = t239;

    // 0x140c84117: imul r12, r11
    r12 = t240;

    // 0x140c8411b: xor r12, r15
    r12 = t241;

    // 0x140c8413b: sete cl
    rcx = t242;

    // 0x140c8413e: and ecx, ebx
    rcx = t243;

    // 0x140c84140: mov rdx, rcx
    rdx = v5539;

    // 0x140c84158: sub rcx, r8
    rcx = t244;

    // 0x140c84165: add r10, rcx
    r10 = t245;

    // 0x140c84168: imul r10, rdx
    r10 = t246;

    // 0x140c8416c: add r10, r8
    r10 = t247;

    // 0x140c84179: mov r9, r12
    r9 = v5532;

    // 0x140c8417c: xor r9, r8
    r9 = v5606;

    // 0x140c84183: mov rsi, r9
    rsi = v5617;

    // 0x140c8418a: mov r11, r9
    r11 = v5617;

    // 0x140c841ac: mov rbx, r12
    rbx = v5532;

    // 0x140c841af: xor rbx, r9
    rbx = v5663;

    // 0x140c841b6: mov rsi, rbx
    rsi = v5674;

    // 0x140c841bd: mov r8, rbx
    r8 = v5674;

    // 0x140c841ec: mov rbx, r12
    rbx = v5532;

    // 0x140c841ef: xor rbx, r11
    rbx = v5734;

    // 0x140c841f6: mov rsi, rbx
    rsi = v5745;

    // 0x140c841fd: mov r14, rbx
    r14 = v5745;

    // 0x140c8422c: mov r14, r12
    r14 = v5532;

    // 0x140c8422f: xor r14, rbx
    r14 = v5805;

    // 0x140c84236: mov rsi, r14
    rsi = v5816;

    // 0x140c8423d: mov r15, r14
    r15 = v5816;

    // 0x140c84255: mov r8, r10
    r8 = v5598;

    // 0x140c84258: neg r8
    r8 = t248;

    // 0x140c8428e: mov rbx, r12
    rbx = v5532;

    // 0x140c84291: xor rbx, r9
    rbx = v5928;

    // 0x140c84298: mov rsi, rbx
    rsi = v5939;

    // 0x140c8429f: mov r11, rbx
    r11 = v5939;

    // 0x140c842be: mov rbx, r12
    rbx = v5532;

    // 0x140c842c1: xor rbx, r9
    rbx = v5983;

    // 0x140c842c8: mov rsi, rbx
    rsi = v5994;

    // 0x140c842cf: mov r15, rbx
    r15 = v5994;

    // 0x140c842da: shr r15, cl
    r15 = v6011;

    // 0x140c8430a: mov r13, r12
    r13 = v5532;

    // 0x140c84311: mov rbx, r12
    rbx = v5532;

    // 0x140c84314: xor rbx, r11
    rbx = v6070;

    // 0x140c8431b: mov rsi, rbx
    rsi = v6094;

    // 0x140c84322: mov r14, rbx
    r14 = v6094;

    // 0x140c8435c: mov rbx, r13
    rbx = v6072;

    // 0x140c8435f: xor rbx, r11
    rbx = v6165;

    // 0x140c84366: mov rsi, rbx
    rsi = v6176;

    // 0x140c8436d: mov r14, rbx
    r14 = v6176;

    // 0x140c843a1: or r9, qword ptr [rbp - 0x60]
    r9 = v4315;

    // 0x140c843aa: or rcx, qword ptr [rbp - 0xd0]
    rcx = v4765;

    // 0x140c843b1: or rcx, r9
    rcx = t249;

    // 0x140c843b4: imul rcx, r8
    rcx = t250;

    // 0x140c843b8: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3232;

    // 0x140c843bc: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5078;

    // 0x140c843c3: add rdx, r10
    rdx = t251;

    // 0x140c843d0: add rsi, rdx
    rsi = t252;

    // 0x140c843d3: add rsi, rcx
    rsi = t253;

    // 0x140c843d6: mov r13, qword ptr [rbp - 0x40]
    r13 = v2838;

    // 0x140c843de: mov rcx, rdi
    rcx = v6298;

    // 0x140c843e1: mov r9, qword ptr [rbp - 0x30]
    r9 = v2792;

    // 0x140c843e8: add rcx, rsi
    rcx = v6344;

    // 0x140c843f9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2794;

    // 0x140c84400: mov r8, qword ptr [rbp - 0x70]
    r8 = v2856;

    // 0x140c8441b: add rdi, rcx
    rdi = v6402;

    // 0x140c84432: mov rdi, rsi
    rdi = v6373;

    // 0x140c8445a: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3694;

    // 0x140c84461: mov r8, rdx
    r8 = v6475;

    // 0x140c8446b: mov rsi, r8
    rsi = v6486;

    // 0x140c8447a: mov r9, r8
    r9 = v6486;

    // 0x140c8448a: mov r12, r9
    r12 = v6536;

    // 0x140c84497: mov r10, rdx
    r10 = v6475;

    // 0x140c844a1: mov rsi, r10
    rsi = v6556;

    // 0x140c844a8: mov r8, r10
    r8 = v6556;

    // 0x140c844c3: mov r15, rdx
    r15 = v6475;

    // 0x140c844cd: mov rsi, r15
    rsi = v6604;

    // 0x140c844d4: mov r11, r15
    r11 = v6604;

    // 0x140c844fc: mov r10, rdx
    r10 = v6475;

    // 0x140c84506: mov rsi, r10
    rsi = v6677;

    // 0x140c8450d: mov r14, r10
    r14 = v6677;

    // 0x140c84569: mov r14, rdx
    r14 = v6475;

    // 0x140c84573: mov rsi, r14
    rsi = v6801;

    // 0x140c8457a: mov r15, r14
    r15 = v6801;

    // 0x140c845a9: mov rbx, rcx
    rbx = v6866;

    // 0x140c845b0: mov ecx, dword ptr [rbp - 0x88]
    rcx = t254;

    // 0x140c845b9: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3571;

    // 0x140c845c0: mov r12d, edx
    r12 = t255;

    // 0x140c845c3: and r12d, dword ptr [rbp - 0x84]
    r12 = t256;

    // 0x140c845d7: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4872;

    // 0x140c845de: xor r10, r8
    r10 = t257;

    // 0x140c845e1: imul r10, r8
    r10 = t258;

    // 0x140c845e5: mov rsi, r10
    rsi = v6927;

    // 0x140c845e8: shr rsi, 0x3c
    rsi = t259;

    // 0x140c845ec: mov r11, r10
    r11 = v6927;

    // 0x140c845f2: shr r11, cl
    r11 = t260;

    // 0x140c845f5: mov ecx, esi
    rcx = t261;

    // 0x140c845f7: shr r11, cl
    r11 = t262;

    // 0x140c845fa: xor r11, r10
    r11 = t263;

    // 0x140c845fd: imul r11, r8
    r11 = t264;

    // 0x140c84601: xor r11, qword ptr [rbp - 0x78]
    r11 = t265;

    // 0x140c84605: mov rdi, r11
    rdi = v6972;

    // 0x140c84613: mov r15, qword ptr [rbp - 0x18]
    r15 = v2794;

    // 0x140c8462b: sub rdx, r9
    rdx = v7018;

    // 0x140c84632: add rdx, r9
    rdx = v6992;

    // 0x140c84635: mov rcx, rdx
    rcx = v7032;

    // 0x140c8463c: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5539;

    // 0x140c84640: or edx, eax
    rdx = t266;

    // 0x140c84642: sub rdi, rcx
    rdi = v6979;

    // 0x140c8464f: add rax, rdi
    rax = t267;

    // 0x140c84661: sub rdi, rax
    rdi = v7063;

    // 0x140c84664: mov r13, qword ptr [rbp - 0x38]
    r13 = v3281;

    // 0x140c84668: shl r13, 0x20
    r13 = t268;

    // 0x140c8466c: mov rax, qword ptr [rbp - 0x80]
    rax = v5532;

    // 0x140c84670: add rax, r13
    rax = v7117;

    // 0x140c8467d: mov r11, rax
    r11 = v7126;

    // 0x140c84680: xor r11, rcx
    r11 = t269;

    // 0x140c84683: imul r11, rcx
    r11 = t270;

    // 0x140c84687: mov rsi, r11
    rsi = v7145;

    // 0x140c8468a: shr rsi, 0x3c
    rsi = t271;

    // 0x140c8468e: mov r8, r11
    r8 = v7145;

    // 0x140c84698: shr r8, cl
    r8 = t272;

    // 0x140c8469b: mov ecx, esi
    rcx = t273;

    // 0x140c8469d: shr r8, cl
    r8 = t274;

    // 0x140c846aa: add rbx, rdi
    rbx = t275;

    // 0x140c846b7: mov r14, rax
    r14 = v7126;

    // 0x140c846ba: xor r14, r10
    r14 = t276;

    // 0x140c846bd: imul r14, r10
    r14 = t277;

    // 0x140c846c1: mov rsi, r14
    rsi = v7202;

    // 0x140c846c4: shr rsi, 0x3c
    rsi = t278;

    // 0x140c846c8: mov rdi, r14
    rdi = v7202;

    // 0x140c846ce: shr rdi, cl
    rdi = t279;

    // 0x140c846d1: mov ecx, esi
    rcx = t280;

    // 0x140c846d3: shr rdi, cl
    rdi = t281;

    // 0x140c846d6: xor r8, r11
    r8 = t282;

    // 0x140c846e3: imul r8, rcx
    r8 = t283;

    // 0x140c846e7: xor rdi, r14
    rdi = t284;

    // 0x140c846ea: imul rdi, r10
    rdi = t285;

    // 0x140c84702: mov rdx, rbx
    rdx = v7291;

    // 0x140c8470c: xor r8, rdi
    r8 = t286;

    // 0x140c8471c: xor rcx, r8
    rcx = t287;

    // 0x140c84726: sete r14b
    r14 = t288;

    // 0x140c84734: mov r9, rax
    r9 = v7126;

    // 0x140c84737: xor r9, r8
    r9 = t289;

    // 0x140c8473a: imul r9, r8
    r9 = t290;

    // 0x140c8473e: mov rsi, r9
    rsi = v7355;

    // 0x140c84741: shr rsi, 0x3c
    rsi = t291;

    // 0x140c84745: mov r11, r9
    r11 = v7355;

    // 0x140c8474f: shr r11, cl
    r11 = t292;

    // 0x140c84752: mov ecx, esi
    rcx = t293;

    // 0x140c84754: shr r11, cl
    r11 = t294;

    // 0x140c84757: xor r11, r9
    r11 = t295;

    // 0x140c8475a: imul r11, r8
    r11 = t296;

    // 0x140c8475e: xor r11, rdi
    r11 = t297;

    // 0x140c8476d: xor rcx, r11
    rcx = t298;

    // 0x140c84777: sete bl
    rbx = t299;

    // 0x140c84784: mov r9, rax
    r9 = v7126;

    // 0x140c84787: xor r9, r8
    r9 = t300;

    // 0x140c8478a: imul r9, r8
    r9 = t301;

    // 0x140c8478e: mov rsi, r9
    rsi = v7449;

    // 0x140c84791: shr rsi, 0x3c
    rsi = t302;

    // 0x140c84795: mov r11, r9
    r11 = v7449;

    // 0x140c8479b: shr r11, cl
    r11 = t303;

    // 0x140c8479e: mov ecx, esi
    rcx = t304;

    // 0x140c847a0: shr r11, cl
    r11 = t305;

    // 0x140c847a3: xor r11, r9
    r11 = t306;

    // 0x140c847a6: imul r11, r8
    r11 = t307;

    // 0x140c847aa: xor r11, rdi
    r11 = t308;

    // 0x140c847ba: xor rcx, r11
    rcx = t309;

    // 0x140c847c4: sete r8b
    r8 = t310;

    // 0x140c847d2: mov r11, rax
    r11 = v7126;

    // 0x140c847d5: xor r11, r9
    r11 = t311;

    // 0x140c847d8: imul r11, r9
    r11 = t312;

    // 0x140c847dc: mov rsi, r11
    rsi = v7541;

    // 0x140c847df: shr rsi, 0x3c
    rsi = t313;

    // 0x140c847e3: mov r15, r11
    r15 = v7541;

    // 0x140c847e9: shr r15, cl
    r15 = t314;

    // 0x140c847ec: mov ecx, esi
    rcx = t315;

    // 0x140c847ee: shr r15, cl
    r15 = t316;

    // 0x140c847f1: and r8d, ebx
    r8 = t317;

    // 0x140c847f4: xor r15, r11
    r15 = t318;

    // 0x140c847f7: imul r15, r9
    r15 = t319;

    // 0x140c847fb: xor r15, rdi
    r15 = t320;

    // 0x140c84805: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7081;

    // 0x140c84809: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7032;

    // 0x140c84811: add r12, rdx
    r12 = v7295;

    // 0x140c84814: mov rcx, r15
    rcx = v7594;

    // 0x140c84817: sub rcx, r12
    rcx = v7626;

    // 0x140c84824: add rdx, rcx
    rdx = t321;

    // 0x140c84827: mov r15, rdx
    r15 = v7638;

    // 0x140c8482a: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2838;

    // 0x140c84834: mov rdx, r14
    rdx = v7657;

    // 0x140c84845: mov rdi, rax
    rdi = v7126;

    // 0x140c84848: xor rdi, r9
    rdi = t322;

    // 0x140c8484b: imul rdi, r9
    rdi = t323;

    // 0x140c8484f: mov rsi, rdi
    rsi = v7688;

    // 0x140c84852: shr rsi, 0x3c
    rsi = t324;

    // 0x140c84856: mov r8, rdi
    r8 = v7688;

    // 0x140c8485c: shr r8, cl
    r8 = t325;

    // 0x140c8485f: mov ecx, esi
    rcx = t326;

    // 0x140c84861: shr r8, cl
    r8 = t327;

    // 0x140c84864: xor r8, rdi
    r8 = t328;

    // 0x140c84871: mov r14, rax
    r14 = v7126;

    // 0x140c84874: xor r14, r11
    r14 = t329;

    // 0x140c84877: imul r14, r11
    r14 = t330;

    // 0x140c8487b: mov rsi, r14
    rsi = v7740;

    // 0x140c8487e: shr rsi, 0x3c
    rsi = t331;

    // 0x140c84882: mov rdi, r14
    rdi = v7740;

    // 0x140c84888: shr rdi, cl
    rdi = t332;

    // 0x140c8488b: mov ecx, esi
    rcx = t333;

    // 0x140c8488d: shr rdi, cl
    rdi = t334;

    // 0x140c84890: imul r8, r9
    r8 = t335;

    // 0x140c84894: xor rdi, r14
    rdi = t336;

    // 0x140c84897: imul rdi, r11
    rdi = t337;

    // 0x140c848a3: xor r8, rdi
    r8 = t338;

    // 0x140c848b2: xor rdx, r8
    rdx = t339;

    // 0x140c848bc: sete cl
    rcx = t340;

    // 0x140c848bf: mov r14, rcx
    r14 = v7838;

    // 0x140c848d3: mov r9, rax
    r9 = v7126;

    // 0x140c848d6: xor r9, r8
    r9 = t341;

    // 0x140c848d9: imul r9, r8
    r9 = t342;

    // 0x140c848dd: mov rsi, r9
    rsi = v7864;

    // 0x140c848e0: shr rsi, 0x3c
    rsi = t343;

    // 0x140c848e4: mov r11, r9
    r11 = v7864;

    // 0x140c848ea: shr r11, cl
    r11 = t344;

    // 0x140c848ed: mov ecx, esi
    rcx = t345;

    // 0x140c848ef: shr r11, cl
    r11 = t346;

    // 0x140c848f2: xor r11, r9
    r11 = t347;

    // 0x140c848f5: imul r11, r8
    r11 = t348;

    // 0x140c848f9: mov r8d, r14d
    r8 = t349;

    // 0x140c848ff: xor r11, rdi
    r11 = t350;

    // 0x140c8490e: xor rsi, r11
    rsi = t351;

    // 0x140c84918: sete cl
    rcx = t352;

    // 0x140c8491b: mov r15d, ecx
    r15 = t353;

    // 0x140c8492e: mov r11, rax
    r11 = v7126;

    // 0x140c84931: xor r11, r9
    r11 = t354;

    // 0x140c84934: imul r11, r9
    r11 = t355;

    // 0x140c84938: mov rsi, r11
    rsi = v7976;

    // 0x140c8493b: shr rsi, 0x3c
    rsi = t356;

    // 0x140c8493f: mov r14, r11
    r14 = v7976;

    // 0x140c84945: shr r14, cl
    r14 = t357;

    // 0x140c84948: mov ecx, esi
    rcx = t358;

    // 0x140c8494a: shr r14, cl
    r14 = t359;

    // 0x140c8494d: xor r14, r11
    r14 = t360;

    // 0x140c84950: imul r14, r9
    r14 = t361;

    // 0x140c84954: xor r14, rdi
    r14 = t362;

    // 0x140c84961: xor rcx, r14
    rcx = t363;

    // 0x140c84970: sete sil
    rsi = t364;

    // 0x140c8497a: mov ecx, r15d
    rcx = t353;

    // 0x140c8497d: and ecx, esi
    rcx = t365;

    // 0x140c84982: mov r11, rcx
    r11 = v8069;

    // 0x140c84993: xor rax, r8
    rax = t366;

    // 0x140c84996: imul rax, r8
    rax = t367;

    // 0x140c8499a: mov rsi, rax
    rsi = v8098;

    // 0x140c8499d: shr rsi, 0x3c
    rsi = t368;

    // 0x140c849a1: mov r14, rax
    r14 = v8098;

    // 0x140c849a7: shr r14, cl
    r14 = t369;

    // 0x140c849aa: mov ecx, esi
    rcx = t370;

    // 0x140c849ac: shr r14, cl
    r14 = t371;

    // 0x140c849af: xor r14, rax
    r14 = t372;

    // 0x140c849b2: imul r14, r8
    r14 = t373;

    // 0x140c849b6: xor r14, rdi
    r14 = t374;

    // 0x140c849c0: mov r15, qword ptr [rbp - 0xa8]
    r15 = v4872;

    // 0x140c849c7: or r13, r15
    r13 = t375;

    // 0x140c849d4: mov r8, r13
    r8 = v8163;

    // 0x140c849d7: xor r8, rax
    r8 = t376;

    // 0x140c849da: imul r8, rax
    r8 = t377;

    // 0x140c849de: mov rsi, r8
    rsi = v8181;

    // 0x140c849e1: shr rsi, 0x3c
    rsi = t378;

    // 0x140c849e5: mov rdi, r8
    rdi = v8181;

    // 0x140c849eb: shr rdi, cl
    rdi = t379;

    // 0x140c849ee: mov ecx, esi
    rcx = t380;

    // 0x140c849f0: shr rdi, cl
    rdi = t381;

    // 0x140c849f3: xor rdi, r8
    rdi = t382;

    // 0x140c849f6: imul rdi, rax
    rdi = t383;

    // 0x140c84a04: mov r9, r13
    r9 = v8163;

    // 0x140c84a07: xor r9, r8
    r9 = t384;

    // 0x140c84a0a: imul r9, r8
    r9 = t385;

    // 0x140c84a0e: mov rsi, r9
    rsi = v8237;

    // 0x140c84a11: shr rsi, 0x3c
    rsi = t386;

    // 0x140c84a15: mov rax, r9
    rax = v8237;

    // 0x140c84a1b: shr rax, cl
    rax = t387;

    // 0x140c84a1e: mov ecx, esi
    rcx = t388;

    // 0x140c84a20: shr rax, cl
    rax = t389;

    // 0x140c84a23: xor rax, r9
    rax = t390;

    // 0x140c84a26: imul rax, r8
    rax = t391;

    // 0x140c84a2d: sub r12, qword ptr [rbp - 0x48]
    r12 = v8282;

    // 0x140c84a3b: add rcx, r14
    rcx = t392;

    // 0x140c84a3e: add rcx, r12
    rcx = v8300;

    // 0x140c84a4c: xor rdi, rax
    rdi = t393;

    // 0x140c84a5e: sete sil
    rsi = t394;

    // 0x140c84a62: mov r8d, esi
    r8 = t395;

    // 0x140c84a75: mov r9, r13
    r9 = v8163;

    // 0x140c84a78: xor r9, rdi
    r9 = t396;

    // 0x140c84a7b: imul r9, rdi
    r9 = t397;

    // 0x140c84a7f: mov rsi, r9
    rsi = v8378;

    // 0x140c84a82: shr rsi, 0x3c
    rsi = t398;

    // 0x140c84a86: mov r11, r9
    r11 = v8378;

    // 0x140c84a8c: shr r11, cl
    r11 = t399;

    // 0x140c84a8f: mov ecx, esi
    rcx = t400;

    // 0x140c84a91: shr r11, cl
    r11 = t401;

    // 0x140c84a94: xor r11, r9
    r11 = t402;

    // 0x140c84a97: imul r11, rdi
    r11 = t403;

    // 0x140c84a9b: mov edi, r8d
    rdi = t395;

    // 0x140c84aa1: xor r11, rax
    r11 = t404;

    // 0x140c84ab3: sete dl
    rdx = t405;

    // 0x140c84ac6: mov r11, r13
    r11 = v8163;

    // 0x140c84ac9: xor r11, r9
    r11 = t406;

    // 0x140c84acc: imul r11, r9
    r11 = t407;

    // 0x140c84ad0: mov rsi, r11
    rsi = v8476;

    // 0x140c84ad3: shr rsi, 0x3c
    rsi = t408;

    // 0x140c84ad7: mov r14, r11
    r14 = v8476;

    // 0x140c84add: shr r14, cl
    r14 = t409;

    // 0x140c84ae0: mov ecx, esi
    rcx = t410;

    // 0x140c84ae2: shr r14, cl
    r14 = t411;

    // 0x140c84ae5: xor r14, r11
    r14 = t412;

    // 0x140c84ae8: imul r14, r9
    r14 = t413;

    // 0x140c84aec: xor r14, rax
    r14 = t414;

    // 0x140c84afe: sete sil
    rsi = t415;

    // 0x140c84b02: mov r11, rsi
    r11 = v8545;

    // 0x140c84b16: xor r13, r9
    r13 = t416;

    // 0x140c84b19: imul r13, r9
    r13 = t417;

    // 0x140c84b1d: mov rsi, r13
    rsi = v8569;

    // 0x140c84b20: shr rsi, 0x3c
    rsi = t418;

    // 0x140c84b24: mov r8, r13
    r8 = v8569;

    // 0x140c84b2a: shr r8, cl
    r8 = t419;

    // 0x140c84b2d: mov ecx, esi
    rcx = t420;

    // 0x140c84b2f: shr r8, cl
    r8 = t421;

    // 0x140c84b32: mov ecx, edx
    rcx = t422;

    // 0x140c84b34: and ecx, r11d
    rcx = t423;

    // 0x140c84b39: mov r11, rcx
    r11 = v8614;

    // 0x140c84b40: xor r8, r13
    r8 = t424;

    // 0x140c84b43: imul r8, r9
    r8 = t425;

    // 0x140c84b47: xor r8, rax
    r8 = t426;

    // 0x140c84b4a: mov r14, r8
    r14 = v8645;

    // 0x140c84b5e: mov rdi, r15
    rdi = v8161;

    // 0x140c84b61: xor rdi, rax
    rdi = t427;

    // 0x140c84b64: imul rdi, rax
    rdi = t428;

    // 0x140c84b68: mov rsi, rdi
    rsi = v8676;

    // 0x140c84b6b: shr rsi, 0x3c
    rsi = t429;

    // 0x140c84b6f: mov r8, rdi
    r8 = v8676;

    // 0x140c84b78: shr r8, cl
    r8 = t430;

    // 0x140c84b7b: mov ecx, esi
    rcx = t431;

    // 0x140c84b7d: shr r8, cl
    r8 = t432;

    // 0x140c84b80: xor r8, rdi
    r8 = t433;

    // 0x140c84b83: mov r15, r8
    r15 = v8712;

    // 0x140c84b90: mov r13, qword ptr [rbp - 0x38]
    r13 = v3281;

    // 0x140c84b94: mov r10, r13
    r10 = v8723;

    // 0x140c84b97: xor r10, r9
    r10 = t434;

    // 0x140c84b9a: imul r10, r9
    r10 = t435;

    // 0x140c84b9e: mov rsi, r10
    rsi = v8734;

    // 0x140c84ba1: shr rsi, 0x3c
    rsi = t436;

    // 0x140c84ba5: mov rdi, r10
    rdi = v8734;

    // 0x140c84baa: shr rdi, cl
    rdi = t437;

    // 0x140c84bad: mov ecx, esi
    rcx = t438;

    // 0x140c84baf: shr rdi, cl
    rdi = t439;

    // 0x140c84bb2: imul r15, rax
    r15 = t440;

    // 0x140c84bb6: xor r15, qword ptr [rbp - 0x98]
    r15 = t441;

    // 0x140c84bc4: xor rdi, r10
    rdi = t442;

    // 0x140c84bc7: imul rdi, r9
    rdi = t443;

    // 0x140c84bd5: mov r9, r13
    r9 = v8723;

    // 0x140c84bd8: xor r9, rax
    r9 = t444;

    // 0x140c84bdb: imul r9, rax
    r9 = t445;

    // 0x140c84bdf: mov rsi, r9
    rsi = v8812;

    // 0x140c84be2: shr rsi, 0x3c
    rsi = t446;

    // 0x140c84be6: mov r10, r9
    r10 = v8812;

    // 0x140c84beb: shr r10, cl
    r10 = t447;

    // 0x140c84bee: mov ecx, esi
    rcx = t448;

    // 0x140c84bf0: shr r10, cl
    r10 = t449;

    // 0x140c84bf3: xor r10, r9
    r10 = t450;

    // 0x140c84bf6: imul r10, rax
    r10 = t451;

    // 0x140c84bfa: sub r12, qword ptr [rbp - 0x90]
    r12 = v8290;

    // 0x140c84c0b: add rax, r14
    rax = t452;

    // 0x140c84c0e: add rax, r12
    rax = v8867;

    // 0x140c84c15: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4282;

    // 0x140c84c19: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2838;

    // 0x140c84c23: sub r12, rax
    r12 = v8857;

    // 0x140c84c30: add r9, r15
    r9 = t453;

    // 0x140c84c33: add r9, r12
    r9 = v8919;

    // 0x140c84c3a: xor r10, rdi
    r10 = t454;

    // 0x140c84c4d: sete r8b
    r8 = t455;

    // 0x140c84c62: mov r11, r13
    r11 = v8723;

    // 0x140c84c65: xor r11, r10
    r11 = t456;

    // 0x140c84c68: imul r11, r10
    r11 = t457;

    // 0x140c84c6c: mov rsi, r11
    rsi = v8983;

    // 0x140c84c6f: shr rsi, 0x3c
    rsi = t458;

    // 0x140c84c73: mov r14, r11
    r14 = v8983;

    // 0x140c84c78: shr r14, cl
    r14 = t459;

    // 0x140c84c7b: mov ecx, esi
    rcx = t460;

    // 0x140c84c7d: shr r14, cl
    r14 = t461;

    // 0x140c84c80: xor r14, r11
    r14 = t462;

    // 0x140c84c83: imul r14, r10
    r14 = t463;

    // 0x140c84c87: xor r14, rdi
    r14 = t464;

    // 0x140c84c99: sete sil
    rsi = t465;

    // 0x140c84c9d: mov r11, rsi
    r11 = v9052;

    // 0x140c84cb1: mov r15, r13
    r15 = v8723;

    // 0x140c84cb4: xor r15, r10
    r15 = t466;

    // 0x140c84cb7: imul r15, r10
    r15 = t467;

    // 0x140c84cbb: mov rsi, r15
    rsi = v9078;

    // 0x140c84cbe: shr rsi, 0x3c
    rsi = t468;

    // 0x140c84cc2: mov r14, r15
    r14 = v9078;

    // 0x140c84cc7: shr r14, cl
    r14 = t469;

    // 0x140c84cca: mov ecx, esi
    rcx = t470;

    // 0x140c84ccc: shr r14, cl
    r14 = t471;

    // 0x140c84ccf: xor r14, r15
    r14 = t472;

    // 0x140c84cd2: imul r14, r10
    r14 = t473;

    // 0x140c84cd6: mov r15d, r8d
    r15 = t474;

    // 0x140c84cd9: and r15b, r11b
    r15 = t475;

    // 0x140c84cdc: and r15b, dl
    r15 = t476;

    // 0x140c84cdf: mov r8, rdx
    r8 = v8889;

    // 0x140c84ce2: xor r14, rdi
    r14 = t477;

    // 0x140c84cf4: sete dl
    rdx = t478;

    // 0x140c84cf7: mov r14d, edx
    r14 = t479;

    // 0x140c84d0a: xor r13, rdx
    r13 = t480;

    // 0x140c84d0d: imul r13, rdx
    r13 = t481;

    // 0x140c84d11: mov rsi, r13
    rsi = v9187;

    // 0x140c84d14: shr rsi, 0x3c
    rsi = t482;

    // 0x140c84d18: mov r10, r13
    r10 = v9187;

    // 0x140c84d1d: shr r10, cl
    r10 = t483;

    // 0x140c84d20: mov ecx, esi
    rcx = t484;

    // 0x140c84d22: shr r10, cl
    r10 = t485;

    // 0x140c84d2f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6352;

    // 0x140c84d37: xor r10, r13
    r10 = t486;

    // 0x140c84d3a: imul r10, rdx
    r10 = t487;

    // 0x140c84d3e: xor r10, rdi
    r10 = t488;

    // 0x140c84d4b: add rcx, r10
    rcx = t489;

    // 0x140c84d55: sub r12, r9
    r12 = v8909;

    // 0x140c84d58: add rcx, r12
    rcx = v9247;

    // 0x140c84d5f: mov rdi, rdx
    rdi = v9257;

    // 0x140c84d66: sub r12, rcx
    r12 = v9264;

    // 0x140c84d73: add rsi, r12
    rsi = v9305;

    // 0x140c84d76: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7032;

    // 0x140c84d7a: add rdx, qword ptr [rbp - 0x118]
    rdx = v3655;

    // 0x140c84d81: add rdx, qword ptr [rbp - 0x58]
    rdx = v9317;

    // 0x140c84d85: add rdx, qword ptr [rbp - 0xb8]
    rdx = v9325;

    // 0x140c84d8c: add rdx, qword ptr [rbp - 0x48]
    rdx = v9333;

    // 0x140c84d90: add rdx, qword ptr [rbp - 0x90]
    rdx = v9341;

    // 0x140c84d97: add rdx, rax
    rdx = v9349;

    // 0x140c84d9a: add rdx, r9
    rdx = v9357;

    // 0x140c84d9d: add rdx, rcx
    rdx = v9365;

    // 0x140c84dad: mov rax, qword ptr [rbp - 0xd0]
    rax = v4765;

    // 0x140c84db4: and al, r8b
    rax = t490;

    // 0x140c84dbe: mov r9, rax
    r9 = v9400;

    // 0x140c84dc5: add rcx, rsi
    rcx = v9383;

    // 0x140c84dd6: mov r14, qword ptr [rbp - 0x18]
    r14 = v2794;

    // 0x140c84ddd: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3668;

    // 0x140c84de4: sub rdx, rcx
    rdx = t491;

    // 0x140c84df1: add rax, rdx
    rax = t492;

    // 0x140c84e01: mov r10, rdx
    r10 = v9471;

    // 0x140c84e04: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8614;

    // 0x140c84e08: or rcx, qword ptr [rbp - 0x28]
    rcx = v8891;

    // 0x140c84e10: mov rdx, rcx
    rdx = v9483;

    // 0x140c84e13: or rdx, rdi
    rdx = v9284;

    // 0x140c84e1d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7000;

    // 0x140c84e21: or rcx, qword ptr [rbp - 0xa0]
    rcx = v6909;

    // 0x140c84e2c: or rcx, qword ptr [rbp - 0x20]
    rcx = v7273;

    // 0x140c84e30: or rcx, rdx
    rcx = v9503;

    // 0x140c84e33: or rcx, r9
    rcx = v9406;

    // 0x140c84e36: or rcx, qword ptr [rbp - 0x68]
    rcx = v8069;

    // 0x140c84e3a: mov r13, qword ptr [rbp - 0x60]
    r13 = v7657;

    // 0x140c84e3e: or rcx, r13
    rcx = v9569;

    // 0x140c84e48: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6866;

    // 0x140c84e4c: or rcx, rsi
    rcx = v9589;

    // 0x140c84e53: mov rdi, rcx
    rdi = v9591;

    // 0x140c84e5d: add r10, rax
    r10 = v9479;

    // 0x140c84e74: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3681;

    // 0x140c84e7b: sub rdx, rax
    rdx = t493;

    // 0x140c84e88: add rcx, rdx
    rcx = t494;

    // 0x140c84e9c: add rdx, rcx
    rdx = v9665;

    // 0x140c84ea6: mov rax, qword ptr [rbp - 0xb0]
    rax = v3694;

    // 0x140c84eb4: sub rax, rbx
    rax = v9696;

    // 0x140c84eda: sub r9, r15
    r9 = v9745;

    // 0x140c84ee7: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4872;

    // 0x140c84eee: mov rdi, r10
    rdi = v9764;

    // 0x140c84ef1: xor rdi, rax
    rdi = t495;

    // 0x140c84ef4: imul rdi, rax
    rdi = t496;

    // 0x140c84ef8: mov rsi, rdi
    rsi = v9775;

    // 0x140c84efb: shr rsi, 0x3c
    rsi = t497;

    // 0x140c84eff: mov r8, rdi
    r8 = v9775;

    // 0x140c84f07: shr r8, cl
    r8 = t498;

    // 0x140c84f0a: mov ecx, esi
    rcx = t499;

    // 0x140c84f0c: shr r8, cl
    r8 = t500;

    // 0x140c84f26: mov rsi, r10
    rsi = v9764;

    // 0x140c84f29: xor rsi, rdx
    rsi = t501;

    // 0x140c84f2c: imul rsi, rdx
    rsi = t502;

    // 0x140c84f30: mov r10, rsi
    r10 = v9832;

    // 0x140c84f33: shr r10, 0x3c
    r10 = t503;

    // 0x140c84f37: mov r9, rsi
    r9 = v9832;

    // 0x140c84f3c: shr r9, cl
    r9 = t504;

    // 0x140c84f3f: mov ecx, r10d
    rcx = t505;

    // 0x140c84f42: shr r9, cl
    r9 = t506;

    // 0x140c84f45: xor r8, rdi
    r8 = t507;

    // 0x140c84f48: imul r8, rax
    r8 = t508;

    // 0x140c84f4c: xor r9, rsi
    r9 = t509;

    // 0x140c84f4f: imul r9, rdx
    r9 = t510;

    // 0x140c84f53: xor r9, r8
    r9 = t511;

    // 0x140c84f60: xor rax, r9
    rax = t512;

    // 0x140c84f6d: add r11, rax
    r11 = t513;

    // 0x140c84f70: mov rdi, r15
    rdi = v9752;

    // 0x140c84f83: and r11, 0xffffffffffffff00
    r11 = t514;

    // 0x140c84f8e: or rcx, r11
    rcx = t515;

    // 0x140c84f9b: imul rcx, r14
    rcx = t516;

    // 0x140c84f9f: mov r8, rdi
    r8 = v9916;

    // 0x140c84fa2: sub r8, r12
    r8 = v9965;

    // 0x140c84fa5: add r8, rcx
    r8 = v9961;

    // 0x140c84fac: add r8, r12
    r8 = v9924;

    // 0x140c84fb9: mov rax, qword ptr [rbp - 0x80]
    rax = v5532;

    // 0x140c84fbd: mov rdx, rax
    rdx = v9997;

    // 0x140c84fc0: xor rdx, r12
    rdx = v9995;

    // 0x140c84fc7: mov rsi, rdx
    rsi = v10008;

    // 0x140c84fce: mov r9, rdx
    r9 = v10008;

    // 0x140c84fec: mov rdx, rax
    rdx = v9997;

    // 0x140c84fef: xor rdx, r9
    rdx = v10052;

    // 0x140c84ff6: mov rsi, rdx
    rsi = v10063;

    // 0x140c84ffd: mov r10, rdx
    r10 = v10063;

    // 0x140c85020: or r12, r11
    r12 = t517;

    // 0x140c85023: imul r12, r14
    r12 = t518;

    // 0x140c8505e: add r15, r8
    r15 = v9987;

    // 0x140c85061: sub rdi, r8
    rdi = v9916;

    // 0x140c85064: add r12, rdi
    r12 = v10138;

    // 0x140c8506c: add r15, r12
    r15 = v10242;

    // 0x140c8507e: mov rax, qword ptr [rbp - 0x1a0]
    rax = v6414;

    // 0x140c85085: mov r10, qword ptr [rbp - 0x198]
    r10 = v6454;

    // 0x140c850a4: or rcx, r11
    rcx = v9943;

    // 0x140c850b1: imul rcx, r11
    rcx = t519;

    // 0x140c850b5: sub rdi, r12
    rdi = v10226;

    // 0x140c850b8: add rdi, rcx
    rdi = v10329;

    // 0x140c850c5: mov rax, qword ptr [rbp - 0xa8]
    rax = v4872;

    // 0x140c850cc: mov r10, rax
    r10 = v10351;

    // 0x140c850cf: xor r10, rdx
    r10 = t520;

    // 0x140c850d2: imul r10, rdx
    r10 = t521;

    // 0x140c850d6: mov rsi, r10
    rsi = v10362;

    // 0x140c850d9: shr rsi, 0x3c
    rsi = t522;

    // 0x140c850dd: mov r9, r10
    r9 = v10362;

    // 0x140c850e2: shr r9, cl
    r9 = t523;

    // 0x140c850e5: mov ecx, esi
    rcx = t524;

    // 0x140c850e7: shr r9, cl
    r9 = t525;

    // 0x140c850ea: xor r9, r10
    r9 = t526;

    // 0x140c850ed: imul r9, rdx
    r9 = t527;

    // 0x140c850fb: xor rax, rdx
    rax = t528;

    // 0x140c850fe: imul rax, rdx
    rax = t529;

    // 0x140c85102: mov rsi, rax
    rsi = v10416;

    // 0x140c85105: shr rsi, 0x3c
    rsi = t530;

    // 0x140c85109: mov r10, rax
    r10 = v10416;

    // 0x140c8510e: shr r10, cl
    r10 = t531;

    // 0x140c85111: mov ecx, esi
    rcx = t532;

    // 0x140c85113: shr r10, cl
    r10 = t533;

    // 0x140c85116: xor r10, rax
    r10 = t534;

    // 0x140c85119: imul r10, rdx
    r10 = t535;

    // 0x140c8511d: xor r10, r9
    r10 = t536;

    // 0x140c8512a: xor rcx, r10
    rcx = t537;

    // 0x140c8512d: imul rcx, r11
    rcx = t538;

    // 0x140c85131: mov rax, qword ptr [rbp - 0x98]
    rax = v9225;

    // 0x140c85138: sub rcx, r8
    rcx = v10477;

    // 0x140c8513b: sub rcx, rax
    rcx = v10483;

    // 0x140c85143: mov rsi, qword ptr [rbp - 0x128]
    rsi = v9728;

    // 0x140c8514a: sub rcx, rsi
    rcx = v10491;

    // 0x140c8514d: sub rcx, r12
    rcx = v10505;

    // 0x140c85150: sub rcx, rdi
    rcx = v10513;

    // 0x140c8515d: add rdx, rcx
    rdx = t539;

    // 0x140c85160: mov rax, qword ptr [rbp - 0xb0]
    rax = v9709;

    // 0x140c85167: sub rax, r8
    rax = v10539;

    // 0x140c8516a: sub rax, rsi
    rax = v10541;

    // 0x140c8516d: sub rax, r12
    rax = v10549;

    // 0x140c85170: add r15, rdi
    r15 = v10499;

    // 0x140c85173: sub rax, rdi
    rax = v10557;

    // 0x140c8517b: add r15, rdx
    r15 = v10581;

    // 0x140c8517e: sub rax, rdx
    rax = v10573;

    // 0x140c85181: mov r9, qword ptr [rbp - 0x48]
    r9 = v9400;

    // 0x140c85185: mov rcx, r9
    rcx = v10601;

    // 0x140c85188: or rcx, qword ptr [rbp - 0x10]
    rcx = v9257;

    // 0x140c85194: add rax, r15
    rax = v10585;

    // 0x140c85197: mov rdx, rax
    rdx = v10627;

    // 0x140c8519a: mov rax, qword ptr [rbp - 0x150]
    rax = v7935;

    // 0x140c851a1: or rax, qword ptr [rbp - 0x158]
    rax = t540;

    // 0x140c851a8: or rax, qword ptr [rbp - 0x148]
    rax = t541;

    // 0x140c851af: setne al
    rax = t542;

    // 0x140c851b2: mov rcx, qword ptr [rbp - 0x180]
    rcx = v7418;

    // 0x140c851b9: or rcx, qword ptr [rbp - 0x188]
    rcx = t543;

    // 0x140c851c4: or al, dil
    rax = t544;

    // 0x140c851c7: or rcx, qword ptr [rbp - 0x178]
    rcx = t545;

    // 0x140c851ce: mov r13, qword ptr [rbp - 0x1e0]
    r13 = v3164;

    // 0x140c851d5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9419;

    // 0x140c851dd: mov rcx, qword ptr [rbp - 0x130]
    rcx = v9615;

    // 0x140c851e8: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v9677;

    // 0x140c851f7: setne dl
    rdx = t546;

    // 0x140c85200: mov r8, qword ptr [rbp - 0x1c8]
    r8 = v4302;

    // 0x140c85207: or r8b, dil
    r8 = t547;

    // 0x140c8520a: and r8b, cl
    r8 = t548;

    // 0x140c8520d: movzx esi, r8b
    rsi = t549;

    // 0x140c85211: or esi, dword ptr [rbp - 0x20]
    rsi = t549;

    // 0x140c85214: movzx eax, al
    rax = t550;

    // 0x140c85217: and eax, esi
    rax = t551;

    // 0x140c85219: or dl, dil
    rdx = t552;

    // 0x140c8521c: movzx edx, dl
    rdx = t553;

    // 0x140c8521f: and edx, eax
    rdx = t554;

    // 0x140c85221: mov rax, qword ptr [rbp - 0xb8]
    rax = v9503;

    // 0x140c85228: or rax, r9
    rax = v10601;

    // 0x140c8522b: or rax, rdx
    rax = v10794;

    // 0x140c8522e: mov rcx, rax
    rcx = v10810;

    // 0x140c8523b: imul rax, rcx
    rax = t555;

    // 0x140c85249: add rdx, rax
    rdx = t556;

    // 0x140c8524c: imul rdx, qword ptr [rbp - 0x1f0]
    rdx = t557;

    // 0x140c85258: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v3746;

    // 0x140c85270: mov rdi, qword ptr [rbp - 0x1f8]
    rdi = v3733;

    // 0x140c8528a: mov rcx, qword ptr [rbp - 0x138]
    rcx = v9052;

    // 0x140c85291: and ecx, dword ptr [rbp - 0xd4]
    rcx = t558;

    // 0x140c85297: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2838;

    // 0x140c8529b: mov eax, dword ptr [rbp - 0xd8]
    rax = t559;

    // 0x140c852a5: mov r11, qword ptr [rbp - 0x70]
    r11 = v6866;

    // 0x140c852a9: mov rax, r11
    rax = v10919;

    // 0x140c852ac: mov r14, qword ptr [rbp - 0x30]
    r14 = v7000;

    // 0x140c852b0: or rax, r14
    rax = v10923;

    // 0x140c852b3: or rcx, rax
    rcx = v10925;

    // 0x140c852b6: mov r9, rcx
    r9 = v10932;

    // 0x140c852b9: mov rcx, qword ptr [rbp - 0x170]
    rcx = v7838;

    // 0x140c852c0: and ecx, dword ptr [rbp - 0xe4]
    rcx = t560;

    // 0x140c852c6: mov rax, rsi
    rax = v10900;

    // 0x140c852c9: mov esi, dword ptr [rbp - 0xe8]
    rsi = t561;

    // 0x140c852d3: mov r8, qword ptr [rbp - 0x1d8]
    r8 = v4215;

    // 0x140c852da: and r8d, dword ptr [rbp - 0xf8]
    r8 = t562;

    // 0x140c852e1: mov esi, dword ptr [rbp - 0xfc]
    rsi = t563;

    // 0x140c852ec: or r8, r9
    r8 = v10939;

    // 0x140c852ef: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3571;

    // 0x140c852f6: and esi, dword ptr [rbp - 0x88]
    rsi = t564;

    // 0x140c852fc: mov ebx, dword ptr [rbp - 0x84]
    rbx = t565;

    // 0x140c85306: or rsi, r8
    rsi = v10997;

    // 0x140c85309: mov r8, qword ptr [rbp - 0x140]
    r8 = v8545;

    // 0x140c85310: and r8d, dword ptr [rbp - 0xe0]
    r8 = t566;

    // 0x140c85317: mov ebx, dword ptr [rbp - 0xdc]
    rbx = t567;

    // 0x140c85322: or r8, rsi
    r8 = v11031;

    // 0x140c85325: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4765;

    // 0x140c8532e: or rsi, r8
    rsi = v11065;

    // 0x140c85331: or rsi, rcx
    rsi = v10963;

    // 0x140c85334: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7657;

    // 0x140c85338: or rsi, rcx
    rsi = v11095;

    // 0x140c8533f: mov rax, rsi
    rax = v11097;

    // 0x140c85345: add rdx, rdi
    rdx = v11104;

    // 0x140c85348: add rax, qword ptr [rbp - 0x110]
    rax = v2925;

    // 0x140c8536e: mov rdx, qword ptr [rbp - 0x1d0]
    rdx = v4443;

    // 0x140c85375: imul rsi, rdx
    rsi = t568;

    // 0x140c85383: imul rdx, rax
    rdx = t569;

    // 0x140c85387: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5532;

    // 0x140c8538f: mov r9, qword ptr [rbp - 0x208]
    r9 = v3759;

    // 0x140c85396: mov r10, qword ptr [rbp - 0x1c0]
    r10 = v5196;

    // 0x140c8539d: sub r9, r10
    r9 = v11181;

    // 0x140c853a0: mov rax, r11
    rax = v10919;

    // 0x140c853a7: add r10, rax
    r10 = v11195;

    // 0x140c853aa: sub rdx, r10
    rdx = v11171;

    // 0x140c853b1: add rax, rdx
    rax = v11215;

    // 0x140c853b4: sub r9, rax
    r9 = v11185;

    // 0x140c853b7: mov r11, rdi
    r11 = v11177;

    // 0x140c853ba: sub r11, r10
    r11 = v11235;

    // 0x140c853bd: sub r11, rdx
    r11 = v11237;

    // 0x140c853c0: mov rax, r11
    rax = v11245;

    // 0x140c853c3: mov r15, qword ptr [rbp - 0xa0]
    r15 = v6909;

    // 0x140c853ce: mov r14, qword ptr [rbp - 0x98]
    r14 = v9225;

    // 0x140c853d5: mov rdi, r14
    rdi = v11261;

    // 0x140c853d8: sub rdi, r10
    rdi = v11263;

    // 0x140c853db: sub rdi, rdx
    rdi = v11265;

    // 0x140c853de: sub rdi, rax
    rdi = v11273;

    // 0x140c853e1: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7273;

    // 0x140c853e9: sub rsi, r10
    rsi = v11165;

    // 0x140c853ec: sub rsi, rdx
    rsi = v11295;

    // 0x140c853ef: sub rsi, rax
    rsi = v11303;

    // 0x140c853f2: sub r9, rax
    r9 = v11227;

    // 0x140c853f9: sub rsi, rdi
    rsi = v11311;

    // 0x140c853fc: sub r9, rdi
    r9 = v11319;

    // 0x140c853ff: mov rax, rcx
    rax = v11095;

    // 0x140c85402: mov r12, qword ptr [rbp - 0x68]
    r12 = v8069;

    // 0x140c85406: or rax, r12
    rax = v11347;

    // 0x140c85409: mov rdi, r11
    rdi = v11245;

    // 0x140c8540c: sub rdi, r8
    rdi = v11356;

    // 0x140c85413: sub rsi, rdi
    rsi = v11329;

    // 0x140c85416: mov r11, rdi
    r11 = v11366;

    // 0x140c8541e: mov rdi, r9
    rdi = v11337;

    // 0x140c85421: sub rdi, r11
    rdi = v11384;

    // 0x140c85424: sub rdi, rsi
    rdi = v11386;

    // 0x140c8542c: add rdx, r10
    rdx = v11199;

    // 0x140c8542f: add rdx, r8
    rdx = v11327;

    // 0x140c85432: add rdx, r11
    rdx = v11378;

    // 0x140c85435: add rdx, rsi
    rdx = v11380;

    // 0x140c85438: add rdx, rdi
    rdx = v11402;

    // 0x140c85442: mov rcx, qword ptr [rbp - 0x220]
    rcx = v3259;

    // 0x140c85453: imul rdx, rcx
    rdx = t570;

    // 0x140c8545f: add rdx, rcx
    rdx = v11457;

    // 0x140c85472: add rdx, rdx
    rdx = v11490;

    // 0x140c8547f: add rcx, r14
    rcx = v11505;

    // 0x140c85482: mov rsi, rcx
    rsi = v11507;

    // 0x140c85485: sub rcx, rdx
    rcx = v11507;

    // 0x140c85495: mov rdx, r14
    rdx = v11261;

    // 0x140c854a7: mov r8, rsi
    r8 = v11527;

    // 0x140c854ce: mov rcx, qword ptr [rbp - 0x218]
    rcx = v3772;

    // 0x140c854d5: sub rcx, rdx
    rcx = t571;

    // 0x140c854e0: add rcx, rdx
    rcx = v11620;

    // 0x140c854f4: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v6746;

    // 0x140c85503: add rcx, rdx
    rcx = v11662;

    // 0x140c85506: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v6972;

    // 0x140c8550d: sub rsi, rcx
    rsi = t572;

    // 0x140c8551a: add rdx, rsi
    rdx = t573;

    // 0x140c85521: sub rsi, rdx
    rsi = v11686;

    // 0x140c85524: mov rdi, rsi
    rdi = v11708;

    // 0x140c85531: add rsi, rdi
    rsi = t574;

    // 0x140c85538: mov r15, rbx
    r15 = v11289;

    // 0x140c8553b: lea r8, [rcx + rdx]
    r8 = v11676;

    // 0x140c8553f: add r8, rsi
    r8 = v11734;

    // 0x140c85542: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v7594;

    // 0x140c85549: sub r9, r8
    r9 = t575;

    // 0x140c85556: add rdi, r9
    rdi = t576;

    // 0x140c85568: add r9, qword ptr [rbp - 0x190]
    r9 = t577;

    // 0x140c85572: sub r8, rdi
    r8 = v11778;

    // 0x140c85575: add r9, r8
    r9 = t578;

    // 0x140c85586: add r10, qword ptr [rbp - 0x160]
    r10 = t579;

    // 0x140c8558d: sub r8, r9
    r8 = v11786;

    // 0x140c85590: add r10, r8
    r10 = t580;

    // 0x140c855a2: add r11, qword ptr [rbp - 0x168]
    r11 = t581;

    // 0x140c855a9: sub r8, r10
    r8 = v11816;

    // 0x140c855ac: add r11, r8
    r11 = t582;

    // 0x140c855b4: sub r8, r11
    r8 = v11846;

    // 0x140c855cb: add rcx, rdx
    rcx = v11884;

    // 0x140c855ce: add rcx, rsi
    rcx = v11892;

    // 0x140c855d1: add rcx, rdi
    rcx = v11900;

    // 0x140c855d4: add rcx, r9
    rcx = v11908;

    // 0x140c855d7: add rcx, r10
    rcx = v11916;

    // 0x140c855da: mov r14, qword ptr [rbp - 0x48]
    r14 = v9400;

    // 0x140c855e2: add rcx, r11
    rcx = v11924;

    // 0x140c855f2: add rdx, rbx
    rdx = v11948;

    // 0x140c85606: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6866;

    // 0x140c85626: lea rsi, [rdi + rdx]
    rsi = v11989;

    // 0x140c8562f: sub rdi, rsi
    rdi = v11985;

    // 0x140c8563c: add r8, rdi
    r8 = v12005;

    // 0x140c85643: sub rdi, r8
    rdi = v11997;

    // 0x140c85646: add rdx, rdi
    rdx = v11989;

    // 0x140c8564d: sub rdi, rdx
    rdi = v12019;

    // 0x140c8565a: add rax, rdi
    rax = v12047;

    // 0x140c85662: sub rdi, rax
    rdi = v12039;

    // 0x140c8566f: add r9, rdi
    r9 = v12069;

    // 0x140c85677: sub rdi, r9
    rdi = v12061;

    // 0x140c85684: add r10, rdi
    r10 = v12091;

    // 0x140c8568b: add rcx, qword ptr [rbp - 0x120]
    rcx = v3720;

    // 0x140c85692: add rcx, rsi
    rcx = v12105;

    // 0x140c85695: add rcx, r8
    rcx = v12113;

    // 0x140c85698: add rcx, rdx
    rcx = v12121;

    // 0x140c8569b: add rcx, rax
    rcx = v12129;

    // 0x140c8569e: add rcx, r9
    rcx = v12137;

    // 0x140c856a1: add rcx, r10
    rcx = v12145;

    // 0x140c856b5: mov r12, r13
    r12 = v10680;

    // 0x140c856bf: pop rbp
    rbp = v2057;

    // 0x140444695: mov rsp, r12
    rsp = v12179;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10695;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10708;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10635;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10835;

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
    rax = v11438;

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
    rbx = v11469;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11641;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14015fc02: mov rbx, r8
    rbx = v12213;

    // 0x14015fc05: mov rsi, rdx
    rsi = v12263;

    // 0x14015fc08: mov rdi, rcx
    rdi = v12207;

    // 0x14015fc19: mov r12, rdx
    r12 = v12385;

    // 0x14015fc20: mov rcx, rdx
    rcx = v12385;

    // 0x14015fc3b: xor r12, rsi
    r12 = 0xb79a5c4e8d530472;

    // 0x14015fc59: xor r15, rax
    r15 = 0xf750c0d24888071d;

    // 0x14015fc74: xor rdx, rax
    rdx = 0x74073a26c08abb9d;

    // 0x14015fc77: imul r13, r12
    r13 = 0xb120c104082f92ec;

    // 0x14015fc82: sub rax, r13
    rax = 0x8b96a9f39767bf04;

    // 0x14015fc85: mov rcx, r15
    rcx = v12449;

    // 0x14015fc88: call rax
    rsp = 0x7fff001fef98;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t583;
    *(uint8_t*)0x7fff001fee4e = t584;
    *(uint8_t*)0x7fff001fee4d = t585;
    *(uint8_t*)0x7fff001fee4c = t586;
    *(uint8_t*)0x7fff001fee4b = t587;
    *(uint8_t*)0x7fff001fee4a = t588;
    *(uint8_t*)0x7fff001fee49 = t589;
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
    *(uint8_t*)0x7fff001fee77 = t590;
    *(uint8_t*)0x7fff001fee76 = t591;
    *(uint8_t*)0x7fff001fee75 = t592;
    *(uint8_t*)0x7fff001fee74 = t593;
    *(uint8_t*)0x7fff001fee73 = t594;
    *(uint8_t*)0x7fff001fee72 = t595;
    *(uint8_t*)0x7fff001fee71 = t596;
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
    *(uint8_t*)0x7fff001fee97 = t597;
    *(uint8_t*)0x7fff001fee96 = t598;
    *(uint8_t*)0x7fff001fee95 = t599;
    *(uint8_t*)0x7fff001fee94 = t600;
    *(uint8_t*)0x7fff001fee93 = t601;
    *(uint8_t*)0x7fff001fee92 = t602;
    *(uint8_t*)0x7fff001fee91 = t603;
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
    *(uint8_t*)0x7fff001feecf = t604;
    *(uint8_t*)0x7fff001feece = t605;
    *(uint8_t*)0x7fff001feecd = t606;
    *(uint8_t*)0x7fff001feecc = t607;
    *(uint8_t*)0x7fff001feecb = t608;
    *(uint8_t*)0x7fff001feeca = t609;
    *(uint8_t*)0x7fff001feec9 = t610;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t611;
    *(uint8_t*)0x7fff001fee26 = t612;
    *(uint8_t*)0x7fff001fee25 = t613;
    *(uint8_t*)0x7fff001fee24 = t614;
    *(uint8_t*)0x7fff001fee23 = t615;
    *(uint8_t*)0x7fff001fee22 = t616;
    *(uint8_t*)0x7fff001fee21 = t617;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t618;
    *(uint8_t*)0x7fff001fef2e = t619;
    *(uint8_t*)0x7fff001fef2d = t620;
    *(uint8_t*)0x7fff001fef2c = t621;
    *(uint8_t*)0x7fff001fef2b = t622;
    *(uint8_t*)0x7fff001fef2a = t623;
    *(uint8_t*)0x7fff001fef29 = t624;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t625;
    *(uint8_t*)0x7fff001fef3e = t626;
    *(uint8_t*)0x7fff001fef3d = t627;
    *(uint8_t*)0x7fff001fef3c = t628;
    *(uint8_t*)0x7fff001fef3b = t629;
    *(uint8_t*)0x7fff001fef3a = t630;
    *(uint8_t*)0x7fff001fef39 = t631;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t632;
    *(uint8_t*)0x7fff001fef46 = t633;
    *(uint8_t*)0x7fff001fef45 = t634;
    *(uint8_t*)0x7fff001fef44 = t635;
    *(uint8_t*)0x7fff001fef43 = t636;
    *(uint8_t*)0x7fff001fef42 = t637;
    *(uint8_t*)0x7fff001fef41 = t638;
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
    *(uint8_t*)0x7fff001fef67 = t639;
    *(uint8_t*)0x7fff001fef66 = t640;
    *(uint8_t*)0x7fff001fef65 = t641;
    *(uint8_t*)0x7fff001fef64 = t642;
    *(uint8_t*)0x7fff001fef63 = t643;
    *(uint8_t*)0x7fff001fef62 = t644;
    *(uint8_t*)0x7fff001fef61 = t645;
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
    *(uint8_t*)0x7fff001fef97 = t646;
    *(uint8_t*)0x7fff001fef96 = t647;
    *(uint8_t*)0x7fff001fef95 = t648;
    *(uint8_t*)0x7fff001fef94 = t649;
    *(uint8_t*)0x7fff001fef93 = t650;
    *(uint8_t*)0x7fff001fef92 = t651;
    *(uint8_t*)0x7fff001fef91 = t652;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t653;
    *(uint8_t*)0x7fff001fef9e = t654;
    *(uint8_t*)0x7fff001fef9d = t655;
    *(uint8_t*)0x7fff001fef9c = t656;
    *(uint8_t*)0x7fff001fef9b = t657;
    *(uint8_t*)0x7fff001fef9a = t658;
    *(uint8_t*)0x7fff001fef99 = t659;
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
    *(uint8_t*)0x7fff001fefb7 = t660;
    *(uint8_t*)0x7fff001fefb6 = t661;
    *(uint8_t*)0x7fff001fefb5 = t662;
    *(uint8_t*)0x7fff001fefb4 = t663;
    *(uint8_t*)0x7fff001fefb3 = t664;
    *(uint8_t*)0x7fff001fefb2 = t665;
    *(uint8_t*)0x7fff001fefb1 = t666;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403a7fa7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a66528: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a66539: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c83820: push rbp
    *(uint8_t*)0x7fff001fee37 = t639;
    *(uint8_t*)0x7fff001fee36 = t640;
    *(uint8_t*)0x7fff001fee35 = t641;
    *(uint8_t*)0x7fff001fee34 = t642;
    *(uint8_t*)0x7fff001fee33 = t643;
    *(uint8_t*)0x7fff001fee32 = t644;
    *(uint8_t*)0x7fff001fee31 = t645;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c83852: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xd862ff0cf33ccd79;

    // 0x140c83855: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x140c83865: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xd862ff0cf33ccd7a;

    // 0x140c838ab: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x51;
    *(uint8_t*)0x7fff001fec26 = 0xe8;
    *(uint8_t*)0x7fff001fec25 = 0xce;
    *(uint8_t*)0x7fff001fec24 = 0x28;
    *(uint8_t*)0x7fff001fec23 = 0xb9;
    *(uint8_t*)0x7fff001fec22 = 0x5a;
    *(uint8_t*)0x7fff001fec21 = 0xe8;
    *(uint64_t*)0x7fff001fec20 = v2898;

    // 0x140c838c2: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2925;

    // 0x140c838cd: mov qword ptr [rbp - 0x200], r11
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v2944;

    // 0x140c838e1: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v2856;

    // 0x140c8391c: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3034;

    // 0x140c83940: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2838;

    // 0x140c8394b: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x140c83955: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3118;

    // 0x140c8398b: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t667;
    *(uint8_t*)0x7fff001fee16 = t668;
    *(uint8_t*)0x7fff001fee15 = t669;
    *(uint8_t*)0x7fff001fee14 = t670;
    *(uint8_t*)0x7fff001fee13 = t671;
    *(uint8_t*)0x7fff001fee12 = t672;
    *(uint8_t*)0x7fff001fee11 = t673;
    *(uint64_t*)0x7fff001fee10 = v3180;

    // 0x140c8399c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3201;

    // 0x140c839a0: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x140c839ae: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3232;

    // 0x140c839bd: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = t674;
    *(uint8_t*)0x7fff001fec16 = t675;
    *(uint8_t*)0x7fff001fec15 = t676;
    *(uint8_t*)0x7fff001fec14 = t677;
    *(uint8_t*)0x7fff001fec13 = t678;
    *(uint8_t*)0x7fff001fec12 = t679;
    *(uint8_t*)0x7fff001fec11 = t680;
    *(uint64_t*)0x7fff001fec10 = v3259;

    // 0x140c839d5: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t681;
    *(uint8_t*)0x7fff001fedfe = t682;
    *(uint8_t*)0x7fff001fedfd = t683;
    *(uint8_t*)0x7fff001fedfc = t684;
    *(uint8_t*)0x7fff001fedfb = t685;
    *(uint8_t*)0x7fff001fedfa = t686;
    *(uint8_t*)0x7fff001fedf9 = t687;
    *(uint64_t*)0x7fff001fedf8 = v3281;

    // 0x140c839d9: mov r12d, ecx
    *(bytes<0>*)<sym> = t688;

    // 0x140c83a0b: mov ecx, eax
    *(bytes<0>*)<sym> = t689;

    // 0x140c83a1d: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3363;

    // 0x140c83a48: mov ecx, r9d
    *(bytes<0>*)<sym> = t690;

    // 0x140c83a71: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = t691;
    *(uint32_t*)0x7fff001feda8 = t692;

    // 0x140c83a9b: mov ecx, eax
    *(bytes<0>*)<sym> = t693;

    // 0x140c83aaa: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t694;
    *(uint8_t*)0x7fff001fedbe = t695;
    *(uint8_t*)0x7fff001fedbd = t696;
    *(uint8_t*)0x7fff001fedbc = t697;
    *(uint8_t*)0x7fff001fedbb = t698;
    *(uint8_t*)0x7fff001fedba = t699;
    *(uint8_t*)0x7fff001fedb9 = t700;
    *(uint64_t*)0x7fff001fedb8 = v3445;

    // 0x140c83ac0: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3571;

    // 0x140c83aff: mov ecx, eax
    *(bytes<0>*)<sym> = t701;

    // 0x140c83b08: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x7f;
    *(uint8_t*)0x7fff001fec54 = 0xff;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x1f;
    *(uint8_t*)0x7fff001fec51 = 0xee;
    *(uint64_t*)0x7fff001fec50 = v3164;

    // 0x140c83b12: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xfc;
    *(uint8_t*)0x7fff001fed1e = 0x5b;
    *(uint8_t*)0x7fff001fed1d = 0xe0;
    *(uint8_t*)0x7fff001fed1c = 0x86;
    *(uint8_t*)0x7fff001fed1b = 0x41;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x92;
    *(uint64_t*)0x7fff001fed18 = v3655;

    // 0x140c83b1d: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t702;
    *(uint8_t*)0x7fff001fed76 = t703;
    *(uint8_t*)0x7fff001fed75 = t704;
    *(uint8_t*)0x7fff001fed74 = t705;
    *(uint8_t*)0x7fff001fed73 = t706;
    *(uint8_t*)0x7fff001fed72 = t707;
    *(uint8_t*)0x7fff001fed71 = t708;
    *(uint64_t*)0x7fff001fed70 = v3668;

    // 0x140c83b28: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t709;
    *(uint8_t*)0x7fff001fed6e = t710;
    *(uint8_t*)0x7fff001fed6d = t711;
    *(uint8_t*)0x7fff001fed6c = t712;
    *(uint8_t*)0x7fff001fed6b = t713;
    *(uint8_t*)0x7fff001fed6a = t714;
    *(uint8_t*)0x7fff001fed69 = t715;
    *(uint64_t*)0x7fff001fed68 = v3681;

    // 0x140c83b33: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3694;

    // 0x140c83b3e: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = t716;
    *(uint8_t*)0x7fff001fec46 = t717;
    *(uint8_t*)0x7fff001fec45 = t718;
    *(uint8_t*)0x7fff001fec44 = t719;
    *(uint8_t*)0x7fff001fec43 = t720;
    *(uint8_t*)0x7fff001fec42 = t721;
    *(uint8_t*)0x7fff001fec41 = t722;
    *(uint64_t*)0x7fff001fec40 = v3707;

    // 0x140c83b4c: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v3720;

    // 0x140c83b5a: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3733;

    // 0x140c83b68: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3746;

    // 0x140c83b76: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v3759;

    // 0x140c83b84: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = t723;
    *(uint8_t*)0x7fff001fec1e = t724;
    *(uint8_t*)0x7fff001fec1d = t725;
    *(uint8_t*)0x7fff001fec1c = t726;
    *(uint8_t*)0x7fff001fec1b = t727;
    *(uint8_t*)0x7fff001fec1a = t728;
    *(uint8_t*)0x7fff001fec19 = t729;
    *(uint64_t*)0x7fff001fec18 = v3772;

    // 0x140c83b95: movdqu xmmword ptr [rax + r10], xmm0
    *(uint8_t*)0x7fff001ff71f = 0x0;
    *(uint8_t*)0x7fff001ff71e = 0x0;
    *(uint8_t*)0x7fff001ff71d = 0x0;
    *(uint8_t*)0x7fff001ff71c = 0x0;
    *(uint8_t*)0x7fff001ff71b = 0x0;
    *(uint8_t*)0x7fff001ff71a = 0x0;
    *(uint8_t*)0x7fff001ff719 = 0x0;
    *(uint8_t*)0x7fff001ff718 = 0x0;
    *(uint8_t*)0x7fff001ff717 = 0x0;
    *(uint8_t*)0x7fff001ff716 = 0x0;
    *(uint8_t*)0x7fff001ff715 = 0x0;
    *(uint8_t*)0x7fff001ff714 = 0x0;
    *(uint8_t*)0x7fff001ff713 = 0x0;
    *(uint8_t*)0x7fff001ff712 = 0x0;
    *(uint8_t*)0x7fff001ff711 = 0x0;
    *(uint128_t*)0x7fff001ff710 = 0x0;

    // 0x140c83bb1: cmp r9, rax
    *(bytes<0>*)<sym> = t730;

    // 0x140c83bb7: mov dword ptr [rbp - 0x84], ecx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = t731;
    *(uint32_t*)0x7fff001fedac = t732;

    // 0x140c83be5: mov ecx, eax
    *(bytes<0>*)<sym> = t733;

    // 0x140c83c11: mov ecx, eax
    *(bytes<0>*)<sym> = t734;

    // 0x140c83c33: cmp rbx, rax
    *(bytes<0>*)<sym> = t735;

    // 0x140c83c39: mov r11d, ecx
    *(bytes<0>*)<sym> = t736;

    // 0x140c83c3c: mov dword ptr [rbp - 0xf8], ecx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = t737;
    *(uint32_t*)0x7fff001fed38 = t736;

    // 0x140c83c66: mov ecx, eax
    *(bytes<0>*)<sym> = t738;

    // 0x140c83c79: mov qword ptr [rax + r8], rcx
    *(uint8_t*)0x7fff001ff727 = 0x0;
    *(uint8_t*)0x7fff001ff726 = 0x0;
    *(uint8_t*)0x7fff001ff725 = 0x0;
    *(uint8_t*)0x7fff001ff724 = 0x0;
    *(uint8_t*)0x7fff001ff723 = 0x0;
    *(uint8_t*)0x7fff001ff722 = 0x0;
    *(uint8_t*)0x7fff001ff721 = 0x0;
    *(uint64_t*)0x7fff001ff720 = v4054;

    // 0x140c83c8a: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t739;
    *(uint8_t*)0x7fff001fed9e = t740;
    *(uint8_t*)0x7fff001fed9d = t741;
    *(uint8_t*)0x7fff001fed9c = t742;
    *(uint8_t*)0x7fff001fed9b = t743;
    *(uint8_t*)0x7fff001fed9a = t744;
    *(uint8_t*)0x7fff001fed99 = t745;
    *(uint64_t*)0x7fff001fed98 = v3960;

    // 0x140c83c9d: cmp rbx, rax
    *(bytes<0>*)<sym> = t746;

    // 0x140c83ca3: mov edx, ecx
    *(bytes<0>*)<sym> = t747;

    // 0x140c83ca5: mov dword ptr [rbp - 0xfc], ecx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = t748;
    *(uint32_t*)0x7fff001fed34 = t747;

    // 0x140c83ccf: mov ecx, eax
    *(bytes<0>*)<sym> = t749;

    // 0x140c83cdb: and edx, r11d
    *(bytes<0>*)<sym> = t750;

    // 0x140c83ced: cmp r9, rax
    *(bytes<0>*)<sym> = t751;

    // 0x140c83cf6: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v4215;

    // 0x140c83d0b: mov ecx, eax
    *(bytes<0>*)<sym> = t752;

    // 0x140c83d0d: neg ecx
    *(bytes<0>*)<sym> = t753;

    // 0x140c83d14: and ecx, esi
    *(bytes<0>*)<sym> = t754;

    // 0x140c83d1b: sub ebx, eax
    *(bytes<0>*)<sym> = t755;

    // 0x140c83d1d: and ebx, esi
    *(bytes<0>*)<sym> = t756;

    // 0x140c83d1f: and edx, r8d
    *(bytes<0>*)<sym> = t757;

    // 0x140c83d22: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t758;
    *(uint8_t*)0x7fff001fee0e = t759;
    *(uint8_t*)0x7fff001fee0d = t760;
    *(uint8_t*)0x7fff001fee0c = t761;
    *(uint8_t*)0x7fff001fee0b = t762;
    *(uint8_t*)0x7fff001fee0a = t763;
    *(uint8_t*)0x7fff001fee09 = t764;
    *(uint64_t*)0x7fff001fee08 = v4282;

    // 0x140c83d26: movzx esi, r10b
    *(bytes<0>*)<sym> = t765;
    *(bytes<0>*)<sym> = t766;

    // 0x140c83d2a: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = t767;
    *(uint8_t*)0x7fff001fec6e = t768;
    *(uint8_t*)0x7fff001fec6d = t769;
    *(uint8_t*)0x7fff001fec6c = t770;
    *(uint8_t*)0x7fff001fec6b = t771;
    *(uint8_t*)0x7fff001fec6a = t772;
    *(uint8_t*)0x7fff001fec69 = t773;
    *(uint64_t*)0x7fff001fec68 = v4302;

    // 0x140c83d37: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t774;
    *(uint8_t*)0x7fff001fedd6 = t775;
    *(uint8_t*)0x7fff001fedd5 = t776;
    *(uint8_t*)0x7fff001fedd4 = t777;
    *(uint8_t*)0x7fff001fedd3 = t778;
    *(uint8_t*)0x7fff001fedd2 = t779;
    *(uint8_t*)0x7fff001fedd1 = t780;
    *(uint64_t*)0x7fff001fedd0 = v4315;

    // 0x140c83d3b: mov esi, eax
    *(bytes<0>*)<sym> = t752;

    // 0x140c83d3d: shr esi, 0x14
    *(bytes<0>*)<sym> = t781;

    // 0x140c83d40: cmp ecx, 1
    *(bytes<0>*)<sym> = t782;

    // 0x140c83d47: cmp ebx, ecx
    *(bytes<0>*)<sym> = t783;

    // 0x140c83d4d: neg esi
    *(bytes<0>*)<sym> = t784;

    // 0x140c83d4f: shr esi, 0xb
    *(bytes<0>*)<sym> = t785;

    // 0x140c83d52: and esi, 1
    *(bytes<0>*)<sym> = t786;

    // 0x140c83d5c: and r8d, 3
    *(bytes<0>*)<sym> = t787;

    // 0x140c83d69: mov eax, eax
    *(bytes<0>*)<sym> = t752;

    // 0x140c83d92: mov ecx, eax
    *(bytes<0>*)<sym> = t788;

    // 0x140c83dc2: mov ecx, eax
    *(bytes<0>*)<sym> = t789;

    // 0x140c83deb: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = t790;
    *(uint8_t*)0x7fff001fec66 = t791;
    *(uint8_t*)0x7fff001fec65 = t792;
    *(uint8_t*)0x7fff001fec64 = t793;
    *(uint8_t*)0x7fff001fec63 = t794;
    *(uint8_t*)0x7fff001fec62 = t795;
    *(uint8_t*)0x7fff001fec61 = t796;
    *(uint64_t*)0x7fff001fec60 = v4443;

    // 0x140c83e09: mov ecx, eax
    *(bytes<0>*)<sym> = t797;

    // 0x140c83e49: mov ecx, eax
    *(bytes<0>*)<sym> = t798;

    // 0x140c83e7a: movzx ecx, r8b
    *(bytes<0>*)<sym> = t799;
    *(bytes<0>*)<sym> = t800;

    // 0x140c83e7e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t801;
    *(uint8_t*)0x7fff001fed66 = t802;
    *(uint8_t*)0x7fff001fed65 = t803;
    *(uint8_t*)0x7fff001fed64 = t804;
    *(uint8_t*)0x7fff001fed63 = t805;
    *(uint8_t*)0x7fff001fed62 = t806;
    *(uint8_t*)0x7fff001fed61 = t807;
    *(uint64_t*)0x7fff001fed60 = v4765;

    // 0x140c83f0a: mov ecx, esi
    *(bytes<0>*)<sym> = t808;

    // 0x140c83f36: mov ecx, esi
    *(bytes<0>*)<sym> = t809;

    // 0x140c83f6d: mov ecx, esi
    *(bytes<0>*)<sym> = t810;

    // 0x140c83fa8: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v5078;

    // 0x140c83fda: mov ecx, esi
    *(bytes<0>*)<sym> = t811;

    // 0x140c83ff5: cmp r15, rcx
    *(bytes<0>*)<sym> = t812;

    // 0x140c8400b: mov qword ptr [rbp - 0x1c0], r12
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v5196;

    // 0x140c84039: mov ecx, esi
    *(bytes<0>*)<sym> = t813;

    // 0x140c8404c: mov word ptr [rcx + rsi], r12w
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint16_t*)0x39 = 0x0;

    // 0x140c84051: and eax, r11d
    *(bytes<0>*)<sym> = t814;

    // 0x140c8407f: mov ecx, esi
    *(bytes<0>*)<sym> = t815;

    // 0x140c840a8: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t816;
    *(uint8_t*)0x7fff001fed8e = t817;
    *(uint8_t*)0x7fff001fed8d = t818;
    *(uint8_t*)0x7fff001fed8c = t819;
    *(uint8_t*)0x7fff001fed8b = t685;
    *(uint8_t*)0x7fff001fed8a = t686;
    *(uint8_t*)0x7fff001fed89 = t687;
    *(uint64_t*)0x7fff001fed88 = v4872;

    // 0x140c840c6: mov ecx, esi
    *(bytes<0>*)<sym> = t820;

    // 0x140c8410f: mov ecx, esi
    *(bytes<0>*)<sym> = t821;

    // 0x140c84128: cmp r12, rcx
    *(bytes<0>*)<sym> = t822;

    // 0x140c8413e: and ecx, ebx
    *(bytes<0>*)<sym> = t823;

    // 0x140c84143: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t824;
    *(uint8_t*)0x7fff001fee16 = t825;
    *(uint8_t*)0x7fff001fee15 = t826;
    *(uint8_t*)0x7fff001fee14 = t827;
    *(uint8_t*)0x7fff001fee13 = t828;
    *(uint8_t*)0x7fff001fee12 = t829;
    *(uint8_t*)0x7fff001fee11 = t830;
    *(uint64_t*)0x7fff001fee10 = v5539;

    // 0x140c84267: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x45822b0ca468acb3;

    // 0x140c8426d: mov dword ptr [rbp - 0xf4], edx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x140c8427e: mov dword ptr [rbp - 0xf0], ecx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed40 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x140c842f7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa76d016d59c1c804;

    // 0x140c842fd: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140c8430d: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5532;

    // 0x140c84327: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0x28;

    // 0x140c84347: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x48e5904a2457d306;

    // 0x140c8434e: mov byte ptr [rbp - 4], r12b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140c84395: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x861e7a5b4eaf6a93;

    // 0x140c8439b: mov dword ptr [rbp - 0xec], edx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x140c843eb: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6352;

    // 0x140c8441e: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0xc;
    *(uint8_t*)0x7fff001fec96 = 0x1d;
    *(uint8_t*)0x7fff001fec95 = 0x80;
    *(uint8_t*)0x7fff001fec94 = 0xeb;
    *(uint8_t*)0x7fff001fec93 = 0x2f;
    *(uint8_t*)0x7fff001fec92 = 0x10;
    *(uint8_t*)0x7fff001fec91 = 0x2c;
    *(uint64_t*)0x7fff001fec90 = v6414;

    // 0x140c84449: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x40;
    *(uint8_t*)0x7fff001fec9a = 0x15;
    *(uint8_t*)0x7fff001fec99 = 0xfb;
    *(uint64_t*)0x7fff001fec98 = v6454;

    // 0x140c84541: mov qword ptr [rbp - 0x1b8], r12
    *(uint8_t*)0x7fff001fec7f = 0x46;
    *(uint8_t*)0x7fff001fec7e = 0x7c;
    *(uint8_t*)0x7fff001fec7d = 0x27;
    *(uint8_t*)0x7fff001fec7c = 0xc8;
    *(uint8_t*)0x7fff001fec7b = 0x99;
    *(uint8_t*)0x7fff001fec7a = 0xd9;
    *(uint8_t*)0x7fff001fec79 = 0x4d;
    *(uint64_t*)0x7fff001fec78 = v6746;

    // 0x140c8459b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x17f787d282526169;

    // 0x140c845ac: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6866;

    // 0x140c845b0: mov ecx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t692;

    // 0x140c845c0: mov r12d, edx
    *(bytes<0>*)<sym> = t831;

    // 0x140c845c3: and r12d, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = t832;

    // 0x140c845f5: mov ecx, esi
    *(bytes<0>*)<sym> = t833;

    // 0x140c84608: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = t834;
    *(uint8_t*)0x7fff001fec86 = t835;
    *(uint8_t*)0x7fff001fec85 = t836;
    *(uint8_t*)0x7fff001fec84 = t837;
    *(uint8_t*)0x7fff001fec83 = t838;
    *(uint8_t*)0x7fff001fec82 = t839;
    *(uint8_t*)0x7fff001fec81 = t840;
    *(uint64_t*)0x7fff001fec80 = v6972;

    // 0x140c8461d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7000;

    // 0x140c84638: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v7032;

    // 0x140c84640: or edx, eax
    *(bytes<0>*)<sym> = t841;

    // 0x140c84656: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v7081;

    // 0x140c8465a: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6909;

    // 0x140c8469b: mov ecx, esi
    *(bytes<0>*)<sym> = t842;

    // 0x140c846d1: mov ecx, esi
    *(bytes<0>*)<sym> = t843;

    // 0x140c846f4: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x90;

    // 0x140c846fa: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7273;

    // 0x140c84705: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v7291;

    // 0x140c8471f: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t844;
    *(uint8_t*)0x7fff001fecae = t845;
    *(uint8_t*)0x7fff001fecad = t846;
    *(uint8_t*)0x7fff001fecac = t847;
    *(uint8_t*)0x7fff001fecab = t848;
    *(uint8_t*)0x7fff001fecaa = t849;
    *(uint8_t*)0x7fff001feca9 = t850;
    *(uint64_t*)0x7fff001feca8 = v7324;

    // 0x140c84752: mov ecx, esi
    *(bytes<0>*)<sym> = t851;

    // 0x140c84770: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t852;
    *(uint8_t*)0x7fff001fecb6 = t853;
    *(uint8_t*)0x7fff001fecb5 = t854;
    *(uint8_t*)0x7fff001fecb4 = t855;
    *(uint8_t*)0x7fff001fecb3 = t856;
    *(uint8_t*)0x7fff001fecb2 = t857;
    *(uint8_t*)0x7fff001fecb1 = t858;
    *(uint64_t*)0x7fff001fecb0 = v7418;

    // 0x140c8479e: mov ecx, esi
    *(bytes<0>*)<sym> = t859;

    // 0x140c847bd: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t860;
    *(uint8_t*)0x7fff001fecbe = t861;
    *(uint8_t*)0x7fff001fecbd = t862;
    *(uint8_t*)0x7fff001fecbc = t863;
    *(uint8_t*)0x7fff001fecbb = t864;
    *(uint8_t*)0x7fff001fecba = t865;
    *(uint8_t*)0x7fff001fecb9 = t866;
    *(uint64_t*)0x7fff001fecb8 = v7510;

    // 0x140c847ec: mov ecx, esi
    *(bytes<0>*)<sym> = t867;

    // 0x140c847f1: and r8d, ebx
    *(bytes<0>*)<sym> = t868;

    // 0x140c847fe: mov qword ptr [rbp - 0x1a8], r15
    *(uint8_t*)0x7fff001fec8f = t869;
    *(uint8_t*)0x7fff001fec8e = t870;
    *(uint8_t*)0x7fff001fec8d = t871;
    *(uint8_t*)0x7fff001fec8c = t872;
    *(uint8_t*)0x7fff001fec8b = t873;
    *(uint8_t*)0x7fff001fec8a = t874;
    *(uint8_t*)0x7fff001fec89 = t875;
    *(uint64_t*)0x7fff001fec88 = v7594;

    // 0x140c84837: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7657;

    // 0x140c8485f: mov ecx, esi
    *(bytes<0>*)<sym> = t876;

    // 0x140c8488b: mov ecx, esi
    *(bytes<0>*)<sym> = t877;

    // 0x140c8489f: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v7789;

    // 0x140c848b5: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t878;
    *(uint8_t*)0x7fff001fecde = t879;
    *(uint8_t*)0x7fff001fecdd = t880;
    *(uint8_t*)0x7fff001fecdc = t881;
    *(uint8_t*)0x7fff001fecdb = t882;
    *(uint8_t*)0x7fff001fecda = t883;
    *(uint8_t*)0x7fff001fecd9 = t884;
    *(uint64_t*)0x7fff001fecd8 = v7820;

    // 0x140c848c2: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v7838;

    // 0x140c848ed: mov ecx, esi
    *(bytes<0>*)<sym> = t885;

    // 0x140c848f9: mov r8d, r14d
    *(bytes<0>*)<sym> = t886;

    // 0x140c84911: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t887;
    *(uint8_t*)0x7fff001fece6 = t888;
    *(uint8_t*)0x7fff001fece5 = t889;
    *(uint8_t*)0x7fff001fece4 = t890;
    *(uint8_t*)0x7fff001fece3 = t891;
    *(uint8_t*)0x7fff001fece2 = t892;
    *(uint8_t*)0x7fff001fece1 = t893;
    *(uint64_t*)0x7fff001fece0 = v7935;

    // 0x140c8491b: mov r15d, ecx
    *(bytes<0>*)<sym> = t894;

    // 0x140c8491e: mov dword ptr [rbp - 0xe8], ecx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = t895;
    *(uint32_t*)0x7fff001fed48 = t894;

    // 0x140c84948: mov ecx, esi
    *(bytes<0>*)<sym> = t896;

    // 0x140c84964: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t897;
    *(uint8_t*)0x7fff001fecee = t898;
    *(uint8_t*)0x7fff001feced = t899;
    *(uint8_t*)0x7fff001fecec = t900;
    *(uint8_t*)0x7fff001feceb = t901;
    *(uint8_t*)0x7fff001fecea = t902;
    *(uint8_t*)0x7fff001fece9 = t903;
    *(uint64_t*)0x7fff001fece8 = v8030;

    // 0x140c84974: mov dword ptr [rbp - 0xe4], esi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = t904;
    *(uint32_t*)0x7fff001fed4c = t905;

    // 0x140c8497d: and ecx, esi
    *(bytes<0>*)<sym> = t906;

    // 0x140c84985: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8069;

    // 0x140c849aa: mov ecx, esi
    *(bytes<0>*)<sym> = t907;

    // 0x140c849b9: mov qword ptr [rbp - 0x190], r14
    *(uint8_t*)0x7fff001feca7 = t908;
    *(uint8_t*)0x7fff001feca6 = t909;
    *(uint8_t*)0x7fff001feca5 = t910;
    *(uint8_t*)0x7fff001feca4 = t911;
    *(uint8_t*)0x7fff001feca3 = t912;
    *(uint8_t*)0x7fff001feca2 = t913;
    *(uint8_t*)0x7fff001feca1 = t914;
    *(uint64_t*)0x7fff001feca0 = v8143;

    // 0x140c849ee: mov ecx, esi
    *(bytes<0>*)<sym> = t915;

    // 0x140c84a1e: mov ecx, esi
    *(bytes<0>*)<sym> = t916;

    // 0x140c84a45: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v8316;

    // 0x140c84a5b: cmp rdi, rcx
    *(bytes<0>*)<sym> = t917;

    // 0x140c84a62: mov r8d, esi
    *(bytes<0>*)<sym> = t918;

    // 0x140c84a65: mov dword ptr [rbp - 0xe0], esi
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = t919;
    *(uint32_t*)0x7fff001fed50 = t918;

    // 0x140c84a8f: mov ecx, esi
    *(bytes<0>*)<sym> = t920;

    // 0x140c84ab0: cmp r11, rcx
    *(bytes<0>*)<sym> = t921;

    // 0x140c84ab6: mov dword ptr [rbp - 0xdc], edx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = t922;
    *(uint32_t*)0x7fff001fed54 = t923;

    // 0x140c84ae0: mov ecx, esi
    *(bytes<0>*)<sym> = t924;

    // 0x140c84afb: cmp r14, rcx
    *(bytes<0>*)<sym> = t925;

    // 0x140c84b05: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v8545;

    // 0x140c84b2d: mov ecx, esi
    *(bytes<0>*)<sym> = t926;

    // 0x140c84b32: mov ecx, edx
    *(bytes<0>*)<sym> = t923;

    // 0x140c84b34: and ecx, r11d
    *(bytes<0>*)<sym> = t927;

    // 0x140c84b3c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8614;

    // 0x140c84b4d: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t928;
    *(uint8_t*)0x7fff001fecd6 = t929;
    *(uint8_t*)0x7fff001fecd5 = t930;
    *(uint8_t*)0x7fff001fecd4 = t931;
    *(uint8_t*)0x7fff001fecd3 = t932;
    *(uint8_t*)0x7fff001fecd2 = t933;
    *(uint8_t*)0x7fff001fecd1 = t934;
    *(uint64_t*)0x7fff001fecd0 = v8645;

    // 0x140c84b7b: mov ecx, esi
    *(bytes<0>*)<sym> = t935;

    // 0x140c84bad: mov ecx, esi
    *(bytes<0>*)<sym> = t936;

    // 0x140c84bbd: mov qword ptr [rbp - 0x168], r15
    *(uint8_t*)0x7fff001feccf = t937;
    *(uint8_t*)0x7fff001fecce = t938;
    *(uint8_t*)0x7fff001feccd = t939;
    *(uint8_t*)0x7fff001feccc = t940;
    *(uint8_t*)0x7fff001feccb = t941;
    *(uint8_t*)0x7fff001fecca = t942;
    *(uint8_t*)0x7fff001fecc9 = t943;
    *(uint64_t*)0x7fff001fecc8 = v8772;

    // 0x140c84bee: mov ecx, esi
    *(bytes<0>*)<sym> = t944;

    // 0x140c84c1f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8891;

    // 0x140c84c4a: cmp r10, rcx
    *(bytes<0>*)<sym> = t945;

    // 0x140c84c51: mov dword ptr [rbp - 0xd8], r8d
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = t946;
    *(uint32_t*)0x7fff001fed58 = t947;

    // 0x140c84c7b: mov ecx, esi
    *(bytes<0>*)<sym> = t948;

    // 0x140c84c96: cmp r14, rcx
    *(bytes<0>*)<sym> = t949;

    // 0x140c84ca0: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v9052;

    // 0x140c84cca: mov ecx, esi
    *(bytes<0>*)<sym> = t950;

    // 0x140c84cd6: mov r15d, r8d
    *(bytes<0>*)<sym> = t947;

    // 0x140c84cf1: cmp r14, rcx
    *(bytes<0>*)<sym> = t951;

    // 0x140c84cf7: mov r14d, edx
    *(bytes<0>*)<sym> = t952;

    // 0x140c84cfa: mov dword ptr [rbp - 0xd4], edx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = t953;
    *(uint32_t*)0x7fff001fed5c = t952;

    // 0x140c84d20: mov ecx, esi
    *(bytes<0>*)<sym> = t954;

    // 0x140c84d62: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9257;

    // 0x140c84dc1: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9400;

    // 0x140c84dc8: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xda;
    *(uint8_t*)0x7fff001fedfe = 0x9b;
    *(uint8_t*)0x7fff001fedfd = 0xe8;
    *(uint8_t*)0x7fff001fedfc = 0xaa;
    *(uint8_t*)0x7fff001fedfb = 0xa;
    *(uint8_t*)0x7fff001fedfa = 0x80;
    *(uint8_t*)0x7fff001fedf9 = 0x92;
    *(uint64_t*)0x7fff001fedf8 = v9419;

    // 0x140c84e0c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9483;

    // 0x140c84e16: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9503;

    // 0x140c84e28: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9523;

    // 0x140c84e41: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9571;

    // 0x140c84e56: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9591;

    // 0x140c84e60: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x10;
    *(uint64_t*)0x7fff001fed00 = v9615;

    // 0x140c84e9f: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9677;

    // 0x140c84ead: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9225;

    // 0x140c84eb7: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v9709;

    // 0x140c84ec2: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v9728;

    // 0x140c84f0a: mov ecx, esi
    *(bytes<0>*)<sym> = t955;

    // 0x140c84f3f: mov ecx, r10d
    *(bytes<0>*)<sym> = t956;

    // 0x140c8506f: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c8508c: mov qword ptr [r9 + rax], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x15;
    *(uint8_t*)0x7fff001ff009 = 0xfb;
    *(uint64_t*)0x7fff001ff008 = v10268;

    // 0x140c85090: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c850e5: mov ecx, esi
    *(bytes<0>*)<sym> = t957;

    // 0x140c85111: mov ecx, esi
    *(bytes<0>*)<sym> = t958;

    // 0x140c8518c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10605;

    // 0x140c851d9: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = 0xda;
    *(uint8_t*)0x7fff001fee46 = 0x9b;
    *(uint8_t*)0x7fff001fee45 = 0xe8;
    *(uint8_t*)0x7fff001fee44 = 0xaa;
    *(uint8_t*)0x7fff001fee43 = 0xa;
    *(uint8_t*)0x7fff001fee42 = 0x80;
    *(uint8_t*)0x7fff001fee41 = 0x92;
    *(uint64_t*)0x7fff001fee40 = v10682;

    // 0x140c851e4: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x10;
    *(uint64_t*)0x7fff001fee48 = v10695;

    // 0x140c851ef: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v10708;

    // 0x140c851f3: mov qword ptr [r13 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v10635;

    // 0x140c8520d: movzx esi, r8b
    *(bytes<0>*)<sym> = t959;
    *(bytes<0>*)<sym> = t960;

    // 0x140c85214: movzx eax, al
    *(bytes<0>*)<sym> = t961;
    *(bytes<0>*)<sym> = t962;

    // 0x140c85217: and eax, esi
    *(bytes<0>*)<sym> = t963;

    // 0x140c8521c: movzx edx, dl
    *(bytes<0>*)<sym> = t964;
    *(bytes<0>*)<sym> = t965;

    // 0x140c8521f: and edx, eax
    *(bytes<0>*)<sym> = t966;

    // 0x140c85254: mov qword ptr [r13 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t967;
    *(uint8_t*)0x7fff001fee96 = t968;
    *(uint8_t*)0x7fff001fee95 = t969;
    *(uint8_t*)0x7fff001fee94 = t970;
    *(uint8_t*)0x7fff001fee93 = t971;
    *(uint8_t*)0x7fff001fee92 = t972;
    *(uint8_t*)0x7fff001fee91 = t973;
    *(uint64_t*)0x7fff001fee90 = v10835;

    // 0x140c85291: and ecx, dword ptr [rbp - 0xd4]
    *(bytes<0>*)<sym> = t974;

    // 0x140c8529b: mov eax, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t947;

    // 0x140c852c0: and ecx, dword ptr [rbp - 0xe4]
    *(bytes<0>*)<sym> = t975;

    // 0x140c852c9: mov esi, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t894;

    // 0x140c852da: and r8d, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = t976;

    // 0x140c852e1: mov esi, dword ptr [rbp - 0xfc]
    *(bytes<0>*)<sym> = t747;

    // 0x140c852f6: and esi, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t977;

    // 0x140c852fc: mov ebx, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = t732;

    // 0x140c85310: and r8d, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t978;

    // 0x140c85317: mov ebx, dword ptr [rbp - 0xdc]
    *(bytes<0>*)<sym> = t923;

    // 0x140c85356: mov qword ptr [r13 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v11131;

    // 0x140c8535d: mov qword ptr [r13 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v11123;

    // 0x140c8543b: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11438;

    // 0x140c85462: mov qword ptr [r13 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t979;
    *(uint8_t*)0x7fff001fef96 = t980;
    *(uint8_t*)0x7fff001fef95 = t981;
    *(uint8_t*)0x7fff001fef94 = t982;
    *(uint8_t*)0x7fff001fef93 = t983;
    *(uint8_t*)0x7fff001fef92 = t984;
    *(uint8_t*)0x7fff001fef91 = t985;
    *(uint64_t*)0x7fff001fef90 = v11469;

    // 0x140c854ae: cmp r8d, 0x7fc19313
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c854bb: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c854e3: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x25;
    *(uint8_t*)0x7fff001fefb6 = 0xe8;
    *(uint8_t*)0x7fff001fefb5 = 0x85;
    *(uint8_t*)0x7fff001fefb4 = 0x3f;
    *(uint8_t*)0x7fff001fefb3 = 0xff;
    *(uint8_t*)0x7fff001fefb2 = 0x6;
    *(uint8_t*)0x7fff001fefb1 = 0x4c;
    *(uint64_t*)0x7fff001fefb0 = v11641;

    // 0x140c855f5: mov qword ptr [r13 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v11956;

    // 0x140444698: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x46;
    *(uint64_t*)0x7fff001fee38 = 0x14044469d;

    // 0x1404446a5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x46;
    *(uint64_t*)0x7fff001feff8 = 0x1404446a9;

    // 0x14015fbf3: push r15
    *(uint8_t*)0x7fff001feff7 = t986;
    *(uint8_t*)0x7fff001feff6 = t987;
    *(uint8_t*)0x7fff001feff5 = t988;
    *(uint8_t*)0x7fff001feff4 = t989;
    *(uint8_t*)0x7fff001feff3 = t990;
    *(uint8_t*)0x7fff001feff2 = t991;
    *(uint8_t*)0x7fff001feff1 = t992;
    *(uint64_t*)0x7fff001feff0 = v12243;

    // 0x14015fbf5: push r14
    *(uint8_t*)0x7fff001fefef = t993;
    *(uint8_t*)0x7fff001fefee = t994;
    *(uint8_t*)0x7fff001fefed = t995;
    *(uint8_t*)0x7fff001fefec = t996;
    *(uint8_t*)0x7fff001fefeb = t997;
    *(uint8_t*)0x7fff001fefea = t998;
    *(uint8_t*)0x7fff001fefe9 = t999;
    *(uint64_t*)0x7fff001fefe8 = v12219;

    // 0x14015fbf7: push r13
    *(uint8_t*)0x7fff001fefe7 = t1000;
    *(uint8_t*)0x7fff001fefe6 = t1001;
    *(uint8_t*)0x7fff001fefe5 = t1002;
    *(uint8_t*)0x7fff001fefe4 = t1003;
    *(uint8_t*)0x7fff001fefe3 = t1004;
    *(uint8_t*)0x7fff001fefe2 = t1005;
    *(uint8_t*)0x7fff001fefe1 = t1006;
    *(uint64_t*)0x7fff001fefe0 = v12241;

    // 0x14015fbf9: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v12217;

    // 0x14015fbfb: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1007;
    *(uint8_t*)0x7fff001fefd6 = t1008;
    *(uint8_t*)0x7fff001fefd5 = t1009;
    *(uint8_t*)0x7fff001fefd4 = t1010;
    *(uint8_t*)0x7fff001fefd3 = t1011;
    *(uint8_t*)0x7fff001fefd2 = t1012;
    *(uint8_t*)0x7fff001fefd1 = t1013;
    *(uint64_t*)0x7fff001fefd0 = v12227;

    // 0x14015fbfc: push rdi
    *(uint8_t*)0x7fff001fefcf = t1014;
    *(uint8_t*)0x7fff001fefce = t1015;
    *(uint8_t*)0x7fff001fefcd = t1016;
    *(uint8_t*)0x7fff001fefcc = t1017;
    *(uint8_t*)0x7fff001fefcb = t1018;
    *(uint8_t*)0x7fff001fefca = t1019;
    *(uint8_t*)0x7fff001fefc9 = t1020;
    *(uint64_t*)0x7fff001fefc8 = v12259;

    // 0x14015fbfd: push rbx
    *(uint8_t*)0x7fff001fefc7 = t1021;
    *(uint8_t*)0x7fff001fefc6 = t1022;
    *(uint8_t*)0x7fff001fefc5 = t1023;
    *(uint8_t*)0x7fff001fefc4 = t1024;
    *(uint8_t*)0x7fff001fefc3 = t1025;
    *(uint8_t*)0x7fff001fefc2 = t1026;
    *(uint8_t*)0x7fff001fefc1 = t1027;
    *(uint64_t*)0x7fff001fefc0 = v12257;

    // 0x14015fc88: call rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x15;
    *(uint8_t*)0x7fff001fef99 = 0xfc;
    *(uint64_t*)0x7fff001fef98 = 0x14015fc8a;

    // 0x8b96a9f39767fd72: add byte ptr [rax], al
    *(uint8_t*)0x8b96a9f39767bf04 = 0xe0;
```
