# Devirtualized pseudocode — chain driver_14039536e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039536e` |
| seed | `0x1b0cef23810c0af6` |
| insns_emulated | `1642` |
| expected_insns | `1581` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140425287` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1447 |
| raw mem_writes | 1752 |
| stmts after lifting | 3199 |
| constant-only writes before fold | 1426 |
| constant-only writes after fold  | 1426 |
| byte-stores coalesced | 178 |
| stmts killed by DCE | 997 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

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
    t1 = (v3510 ^ v3508)
    t2 = (v3512 * v3508)
    t3 = (v3523 >> 0x3c)
    t4 = (v3532 >> 0x20)
    t5 = (v3534 >> (zext<64>(extract<7:0>(v3525)) & 0x3f))
    t6 = (v3550 ^ v3548)
    t7 = (v3552 * v3548)
    t8 = (v3563 >> 0x3c)
    t9 = (v3574 >> 0x20)
   t10 = (v3576 >> (zext<64>(extract<7:0>(v3565)) & 0x3f))
   t11 = (v3541 ^ v3519)
   t12 = (v3590 * v3508)
   t13 = (v3583 ^ v3559)
   t14 = (v3601 * v3548)
   t15 = (v3608 ^ v3597)
   t16 = (v3619 ^ v3612)
   t17 = (v3630 ^ v3628)
   t18 = (v3643 * v3628)
   t19 = (v3654 >> 0x3c)
   t20 = (v3663 >> 0x20)
   t21 = (v3665 >> (zext<64>(extract<7:0>(v3656)) & 0x3f))
   t22 = (v3672 ^ v3650)
   t23 = (v3679 * v3628)
   t24 = (v3686 ^ v3597)
   t25 = (v3708 ^ v3690)
   t26 = (v3710 | v3621)
   t27 = concat(0x0, ((v3743 == 1) ? 0x1 : 0x0))
   t28 = (v3506 ^ v3827)
   t29 = (v3829 * v3827)
   t30 = (v3840 >> 0x3c)
   t31 = (v3849 >> 0x20)
   t32 = (v3851 >> (zext<64>(extract<7:0>(v3842)) & 0x3f))
   t33 = (v3858 ^ v3836)
   t34 = (v3880 * v3827)
   t35 = (v3887 ^ v3597)
   t36 = concat(0x0, ((v3906 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3912)
   t38 = (v3920 * v3913)
   t39 = (v3228 - v3922)
   t40 = (v3928 + 0x50)
   t41 = (v4071 ^ v4069)
   t42 = (v4073 * v4069)
   t43 = (v4084 >> 0x3c)
   t44 = (v4093 >> 0x20)
   t45 = (v4095 >> (zext<64>(extract<7:0>(v4086)) & 0x3f))
   t46 = (v4102 ^ v4080)
   t47 = (v4118 ^ v4116)
   t48 = (v4120 * v4116)
   t49 = (v4131 >> 0x3c)
   t50 = (v4140 >> 0x20)
   t51 = (v4142 >> (zext<64>(extract<7:0>(v4133)) & 0x3f))
   t52 = (v4109 * v4069)
   t53 = (v4149 ^ v4127)
   t54 = (v4160 * v4116)
   t55 = (v4167 ^ v4156)
   t56 = (v4180 ^ v4178)
   t57 = (v4182 * v4178)
   t58 = (v4193 >> 0x3c)
   t59 = (v4202 >> 0x20)
   t60 = (v4204 >> (zext<64>(extract<7:0>(v4195)) & 0x3f))
   t61 = (v4218 ^ v4171)
   t62 = (v4211 ^ v4189)
   t63 = (v4227 * v4178)
   t64 = (v4234 ^ v4156)
   t65 = (v4245 ^ v4238)
   t66 = (v3936 + v2792)
   t67 = (v4247 | v4220)
   t68 = concat(0x0, ((v4289 == 1) ? 0x1 : 0x0))
   t69 = (v4295 ^ v4293)
   t70 = (v4297 * v4293)
   t71 = (v4308 >> 0x3c)
   t72 = (v4317 >> 0x20)
   t73 = (v4319 >> (zext<64>(extract<7:0>(v4310)) & 0x3f))
   t74 = (v4326 ^ v4304)
   t75 = (v4348 * v4293)
   t76 = (v4355 ^ v4156)
   t77 = concat(0x0, ((v4381 == 1) ? 0x1 : 0x0))
   t78 = (v3795 ^ v4387)
   t79 = (v4389 * v4387)
   t80 = (v4400 >> 0x3c)
   t81 = (v4409 >> 0x20)
   t82 = (v4411 >> (zext<64>(extract<7:0>(v4402)) & 0x3f))
   t83 = zext<?>(v4425)
   t84 = (v4418 ^ v4396)
   t85 = (v4444 * v4387)
   t86 = (v4451 ^ v4156)
   t87 = (v4470 + v4462)
   t88 = (v4472 * v4426)
   t89 = (v4490 ^ v4486)
   t90 = (v4492 * v4486)
   t91 = (v4503 >> 0x3c)
   t92 = (v4512 >> 0x20)
   t93 = (v4514 >> (zext<64>(extract<7:0>(v4505)) & 0x3f))
   t94 = (v4521 ^ v4499)
   t95 = (v4536 * v4486)
   t96 = (v4549 ^ v4547)
   t97 = (v4551 * v4547)
   t98 = (v4562 >> 0x3c)
   t99 = (v4571 >> 0x20)
  t100 = (v4573 >> (zext<64>(extract<7:0>(v4564)) & 0x3f))
  t101 = (v4580 ^ v4558)
  t102 = (v4587 * v4547)
  t103 = (v4543 ^ v4594)
  t104 = (v4605 ^ v4598)
  t105 = (v4629 ^ v4627)
  t106 = (v4631 * v4627)
  t107 = (v4642 >> 0x3c)
  t108 = (v4651 >> 0x20)
  t109 = (v4653 >> (zext<64>(extract<7:0>(v4644)) & 0x3f))
  t110 = (v4660 ^ v4638)
  t111 = (v4667 * v4627)
  t112 = (v4674 ^ v4594)
  t113 = (v4687 ^ v4685)
  t114 = (v4689 * v4685)
  t115 = (v4700 >> 0x3c)
  t116 = (v4709 >> 0x20)
  t117 = (v4711 >> (zext<64>(extract<7:0>(v4702)) & 0x3f))
  t118 = (v4725 ^ v4678)
  t119 = (v4718 ^ v4696)
  t120 = (v4745 * v4685)
  t121 = (v4752 ^ v4594)
  t122 = (v4763 ^ v4756)
  t123 = (v4822 - v4528)
  t124 = (v4836 | v4614)
  t125 = (v4838 | v4772)
  t126 = concat(0x0, ((v4857 == 1) ? 0x1 : 0x0))
  t127 = (v4865 ^ v4863)
  t128 = (v4867 * v4863)
  t129 = (v4878 >> 0x3c)
  t130 = (v4887 >> 0x20)
  t131 = (v4889 >> (zext<64>(extract<7:0>(v4880)) & 0x3f))
  t132 = (v4896 ^ v4874)
  t133 = (v4903 * v4863)
  t134 = (v4910 ^ v4594)
  t135 = (v4914 - v4528)
  t136 = (v4937 + v4929)
  t137 = (v4987 ^ v4985)
  t138 = (v4989 * v4985)
  t139 = (v5000 >> 0x3c)
  t140 = (v5009 >> 0x20)
  t141 = (v5011 >> (zext<64>(extract<7:0>(v5002)) & 0x3f))
  t142 = (v5018 ^ v4996)
  t143 = (v5025 * v4985)
  t144 = (v5032 ^ v3597)
  t145 = (v5036 - v4528)
  t146 = (v5051 + v5043)
  t147 = (v5102 - v5094)
  t148 = (v5116 ^ v5112)
  t149 = (v5118 * v5112)
  t150 = (v5129 >> 0x3c)
  t151 = (v5138 >> 0x20)
  t152 = (v5140 >> (zext<64>(extract<7:0>(v5131)) & 0x3f))
  t153 = (v5147 ^ v5125)
  t154 = (v5163 ^ v5161)
  t155 = (v5165 * v5161)
  t156 = (v5176 >> 0x3c)
  t157 = (v5185 >> 0x20)
  t158 = (v5187 >> (zext<64>(extract<7:0>(v5178)) & 0x3f))
  t159 = (v5154 * v5112)
  t160 = (v5194 ^ v5172)
  t161 = (v5205 * v5161)
  t162 = (v5201 ^ v5212)
  t163 = (v5225 ^ v5223)
  t164 = (v5227 * v5223)
  t165 = (v5238 >> 0x3c)
  t166 = (v5247 >> 0x20)
  t167 = (v5249 >> (zext<64>(extract<7:0>(v5240)) & 0x3f))
  t168 = (v5263 ^ v5216)
  t169 = (v5256 ^ v5234)
  t170 = (v5272 * v5223)
  t171 = (v5279 ^ v5212)
  t172 = (v5290 ^ v5283)
  t173 = (v5292 | v5265)
  t174 = (v5308 ^ v5306)
  t175 = (v5310 * v5306)
  t176 = (v5321 >> 0x3c)
  t177 = (v5330 >> 0x20)
  t178 = (v5332 >> (zext<64>(extract<7:0>(v5323)) & 0x3f))
  t179 = (v5339 ^ v5317)
  t180 = (v5346 * v5306)
  t181 = (v5353 ^ v5212)
  t182 = (v5364 ^ v5357)
  t183 = (v5366 | v5299)
  t184 = concat(0x0, ((v5413 == 1) ? 0x1 : 0x0))
  t185 = (v5419 ^ v5417)
  t186 = (v5421 * v5417)
  t187 = (v5432 >> 0x3c)
  t188 = (v5441 >> 0x20)
  t189 = (v5443 >> (zext<64>(extract<7:0>(v5434)) & 0x3f))
  t190 = (v5450 ^ v5428)
  t191 = (v5475 * v5417)
  t192 = (v5482 ^ v5212)
  t193 = (v5486 - v4528)
  t194 = (v5555 + v5547)
  t195 = (v4528 + v5565)
  t196 = (v5604 + v5596)
  t197 = zext<?>(v5639)
  t198 = zext<?>(v5642)
  t199 = (v5643 + v5643)
  t200 = (v5658 + v5637)
  t201 = (v5660 - v5650)
  t202 = (v5680 * v5678)
  t203 = (v5688 * v5686)
  t204 = (v5698 & v5696)
  t205 = (v5668 & v5696)
  t206 = (v5714 >> 0x21)
  t207 = (v5637 >> 0x20)
  t208 = zext<?>(v5730)
  t209 = (v5670 & v5696)
  t210 = concat(0x0, (((~(v5754) & ~(v5758)) == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v5762)
  t212 = zext<?>(v5778)
  t213 = zext<?>(v5787)
  t214 = zext<?>(v5796)
  t215 = (v5797 << 0x21)
  t216 = (v5738 + v5692)
  t217 = (v5812 + v5805)
  t218 = (v5830 ^ v5828)
  t219 = (v5832 * v5828)
  t220 = (v5843 >> 0x3c)
  t221 = (v5852 >> 0x20)
  t222 = (v5854 >> (zext<64>(extract<7:0>(v5845)) & 0x3f))
  t223 = (v5870 ^ v5868)
  t224 = (v5872 * v5868)
  t225 = (v5883 >> 0x3c)
  t226 = (v5892 >> 0x20)
  t227 = (v5894 >> (zext<64>(extract<7:0>(v5885)) & 0x3f))
  t228 = (v5861 ^ v5839)
  t229 = (v5908 * v5828)
  t230 = (v5901 ^ v5879)
  t231 = (v5919 * v5868)
  t232 = (v5926 ^ v5915)
  t233 = (v5937 ^ v5930)
  t234 = (v5946 + v5939)
  t235 = (v5978 & v5696)
  t236 = (v5948 + v5987)
  t237 = (v5989 & v5696)
  t238 = (v5948 >> 0x21)
  t239 = zext<?>(v6022)
  t240 = (v6023 << 0x21)
  t241 = (v6031 | v5991)
  t242 = (v5970 + v6038)
  t243 = (v6038 * v6047)
  t244 = (v6049 + v5970)
  t245 = (v6061 * v5690)
  t246 = concat(extract<63:8>(v5690), 0xfa)
  t247 = concat(extract<63:8>(v5690), 0xfb)
  t248 = (v6250 ^ v5930)
  t249 = (v6259 + v6252)
  t250 = (v6269 & v5696)
  t251 = (v6261 + v5987)
  t252 = (v6278 & v5696)
  t253 = (v6287 - v5987)
  t254 = (v6289 + 0x38)
  t255 = (v6261 >> 0x21)
  t256 = zext<?>(v6335)
  t257 = (v6336 << 0x21)
  t258 = (v6344 | v6280)
  t259 = (v6358 - v6351)
  t260 = (v6368 * v6360)
  t261 = (v6426 - v5987)
  t262 = (v6428 + 0x30)
  t263 = concat(extract<63:8>(v6305), 0x1)
  t264 = zext<?>(v6760)
  t265 = concat(extract<63:8>(v6770), (extract<7:0>((v6758 + v6468)) - 0x1))
  t266 = concat(0xfbfffb7f1dffff, (((~(v6782) & ~(v6786)) == 1) ? 0x1 : 0x0))
  t267 = concat(0xfbfffb7f1dffff, ((((~(v6782) & ~(v6786)) == 1) ? 0x1 : 0x0) - zext<?>(v6792)))
  t268 = concat(0xfbfffb7f1dffff, (((((~(v6782) & ~(v6786)) == 1) ? 0x1 : 0x0) - zext<?>(v6792)) << 0x5))
  t269 = concat(extract<63:8>(v6770), ((extract<7:0>((v6758 + v6468)) - 0x1) & 0x1f))
  t270 = concat(extract<63:8>(v6770), (((extract<7:0>((v6758 + v6468)) - 0x1) & 0x1f) | (((((~(v6782) & ~(v6786)) == 1) ? 0x1 : 0x0) - zext<?>(v6792)) << 0x5)))
  t271 = zext<?>(v6873)
  t272 = (v6883 | v4426)
  t273 = (v7028 * v6876)
  t274 = (v7034 * v6885)
  t275 = (v6876 * v7012)
  t276 = (v7046 + v7042)
  t277 = (v7030 - v7042)
  t278 = (v7058 + v7066)
  t279 = (v7074 ^ v5930)
  t280 = (v7058 + v7076)
  t281 = (v7093 + v7085)
  t282 = (v7076 * v7012)
  t283 = (v7107 + v7058)
  t284 = (v7135 + v7127)
  t285 = (v7219 - v7066)
  t286 = (v7229 + v7066)
  t287 = (v7243 - v4528)
  t288 = (v7268 - v7266)
  t289 = (v7284 + v7276)
  t290 = (v7302 + v7294)
  t291 = (v7324 + v5486)
  t292 = (v7368 | v4607)
  t293 = (v7370 | v4727)
  t294 = (0xffffffffffffffc8 + (v5987 + v7384))
  t295 = (0xffffffffffffffd0 + (v5987 + v7388))
  t296 = concat(extract<63:8>(v7316), ((v7382 == 0) ? 0x1 : 0x0))
  t297 = concat(extract<63:8>(v7316), (((v7382 == 0) ? 0x1 : 0x0) | 0x1))
  t298 = concat(extract<63:8>(v7316), ((((v7382 == 0) ? 0x1 : 0x0) | 0x1) & 0xfb))
  t299 = zext<?>(v7512)
  t300 = (v7524 * v7515)
  t301 = (v7536 * v7515)
  t302 = (v7542 + v7538)
  t303 = (v7532 + v7338)
  t304 = (v7572 + v7564)
  t305 = (v7574 + v7394)
  t306 = concat(0x0, (((~(v7718) & ~(v7722)) == 1) ? 0x1 : 0x0))
  t307 = (v7726 ^ v7714)
  t308 = (v7750 ^ v7748)
  t309 = (v7752 * v7748)
  t310 = (v7763 >> 0x3c)
  t311 = (v7772 >> 0x20)
  t312 = (v7774 >> (zext<64>(extract<7:0>(v7765)) & 0x3f))
  t313 = (v7788 + v7728)
  t314 = (v7781 ^ v7759)
  t315 = (v7809 * v7748)
  t316 = (v7822 ^ v7820)
  t317 = (v7824 * v7820)
  t318 = (v7835 >> 0x3c)
  t319 = (v7844 >> 0x20)
  t320 = (v7846 >> (zext<64>(extract<7:0>(v7837)) & 0x3f))
  t321 = (v7853 ^ v7831)
  t322 = (v7860 * v7820)
  t323 = (v7816 ^ v7867)
  t324 = (v7880 ^ v7878)
  t325 = (v7882 * v7878)
  t326 = (v7893 >> 0x3c)
  t327 = (v7902 >> 0x20)
  t328 = (v7904 >> (zext<64>(extract<7:0>(v7895)) & 0x3f))
  t329 = (v7918 + v7871)
  t330 = (v7911 ^ v7889)
  t331 = (v7928 * v7878)
  t332 = (v7935 ^ v7867)
  t333 = (v7948 ^ v7946)
  t334 = (v7950 * v7946)
  t335 = (v7961 >> 0x3c)
  t336 = (v7970 >> 0x20)
  t337 = (v7972 >> (zext<64>(extract<7:0>(v7963)) & 0x3f))
  t338 = (v7986 ^ v7939)
  t339 = (v7979 ^ v7957)
  t340 = (v7995 * v7946)
  t341 = (v8002 ^ v7867)
  t342 = (v8013 ^ v8006)
  t343 = (v8024 * v7724)
  t344 = (v8015 | v7988)
  t345 = concat(0x0, ((v8048 == 1) ? 0x1 : 0x0))
  t346 = (v7627 ^ v8052)
  t347 = (v8054 * v8052)
  t348 = (v8065 >> 0x3c)
  t349 = (v8074 >> 0x20)
  t350 = (v8076 >> (zext<64>(extract<7:0>(v8067)) & 0x3f))
  t351 = (v8083 ^ v8061)
  t352 = (v8090 * v8052)
  t353 = (v8097 ^ v7867)
  t354 = concat(0x0, ((v8123 == 1) ? 0x1 : 0x0))
  t355 = zext<?>(v8167)
  t356 = (v8168 * v7920)
  t357 = (v8324 + v8175)
  t358 = zext<?>(v8345)
  t359 = zext<?>(v8348)
  t360 = (v8469 * v8462)
  t361 = (v8475 + v8471)
  t362 = (v8477 * v6149)
  t363 = (v8489 * v8462)
  t364 = (v8495 + v8491)
  t365 = (v8497 * v7211)
  t366 = (v8524 - v8175)
  t367 = (v8526 * v8349)
  t368 = (v8587 - v8175)
  t369 = (v8594 - v8534)
  t370 = (v8610 + v8602)
  t371 = (v8534 + v8630)
  t372 = (v8640 + v8632)
  t373 = (v8626 * v8462)
  t374 = (v8680 + v7633)
  t375 = (v8714 ^ v7714)
  t376 = (v8723 + v8716)
  t377 = (v8746 + v8630)
  t378 = (v8773 * v8462)
  t379 = (v8775 + v8509)
  t380 = (v8787 + v8779)
  t381 = (v8789 + v8650)
  t382 = (v7392 + v8817)
  t383 = zext<?>(v8843)
  t384 = zext<?>(v8904)
  t385 = zext<?>(v8965)
  t386 = zext<?>(v9056)
  t387 = zext<?>(v9117)
  t388 = zext<?>(v9148)
  t389 = zext<?>(v9179)
  t390 = zext<?>(v9300)
  t391 = zext<?>(v9361)
  t392 = zext<?>(v9452)
  t393 = zext<?>(v9513)
  t394 = zext<?>(v9604)
  t395 = (v8823 + v8817)
  t396 = (v9627 & 0xfffffffffffffff0)
  t397 = (v9638 - 0x8)
  t398 = (v9657 + v9655)
  t399 = (v9678 + v9655)
  t400 = (v9659 + 0x140003dc3)
  t401 = (v9707 + v9699)
  t402 = (v9645 - 0x8)
  t403 = (v9719 - 0x28)
  t404 = (v9747 * v9741)
  t405 = (v9766 & v9764)
  t406 = (0x50 + v9749)
  t407 = (v9775 & v9764)
  t408 = (v9749 >> 0x24)
  t409 = zext<?>(v9799)
  t410 = (v9800 << 0x24)
  t411 = (v9808 | v9777)
  t412 = concat(0x0, (((~(v9835) & ~(v9839)) == 1) ? 0x1 : 0x0))
  t413 = (v9843 ^ v9831)
  t414 = (v9867 ^ v9865)
  t415 = (v9869 * v9865)
  t416 = (v9880 >> 0x3c)
  t417 = (v9889 >> 0x20)
  t418 = (v9891 >> (zext<64>(extract<7:0>(v9882)) & 0x3f))
  t419 = (v9905 + v9845)
  t420 = (v9898 ^ v9876)
  t421 = (v9926 * v9865)
  t422 = (v9939 ^ v9937)
  t423 = (v9941 * v9937)
  t424 = (v9952 >> 0x3c)
  t425 = (v9961 >> 0x20)
  t426 = (v9963 >> (zext<64>(extract<7:0>(v9954)) & 0x3f))
  t427 = (v9970 ^ v9948)
  t428 = (v9977 * v9937)
  t429 = (v9933 ^ v9984)
  t430 = (v9997 ^ v9995)
  t431 = (v9999 * v9995)
  t432 = (v10010 >> 0x3c)
  t433 = (v10019 >> 0x20)
  t434 = (v10021 >> (zext<64>(extract<7:0>(v10012)) & 0x3f))
  t435 = (v10035 + v9988)
  t436 = (v10028 ^ v10006)
  t437 = (v10045 * v9995)
  t438 = (v10052 ^ v9984)
  t439 = (v10065 ^ v10063)
  t440 = (v10067 * v10063)
  t441 = (v10078 >> 0x3c)
  t442 = (v10087 >> 0x20)
  t443 = (v10089 >> (zext<64>(extract<7:0>(v10080)) & 0x3f))
  t444 = (v10103 ^ v10056)
  t445 = (v10096 ^ v10074)
  t446 = (v10112 * v10063)
  t447 = (v10119 ^ v9984)
  t448 = (v10130 ^ v10123)
  t449 = (0xffffffffffffffd8 + v9731)
  t450 = (v10139 - v9815)
  t451 = (v10141 * v9841)
  t452 = (v10132 | v10105)
  t453 = concat(0x0, ((v10165 == 1) ? 0x1 : 0x0))
  t454 = (v9743 ^ v10169)
  t455 = (v10171 * v10169)
  t456 = (v10182 >> 0x3c)
  t457 = (v10191 >> 0x20)
  t458 = (v10193 >> (zext<64>(extract<7:0>(v10184)) & 0x3f))
  t459 = (v10200 ^ v10178)
  t460 = (v10207 * v10169)
  t461 = (v10214 ^ v9984)
  t462 = concat(0x0, ((v10240 == 1) ? 0x1 : 0x0))
  t463 = (v10246 ^ v10244)
  t464 = (v10248 * v10244)
  t465 = (v10259 >> 0x3c)
  t466 = (v10268 >> 0x20)
  t467 = (v10270 >> (zext<64>(extract<7:0>(v10261)) & 0x3f))
  t468 = zext<?>(v10284)
  t469 = (v10285 * v10037)
  t470 = (v10277 ^ v10255)
  t471 = (v10296 * v10244)
  t472 = (v10309 ^ v10307)
  t473 = (v10311 * v10307)
  t474 = (v10322 >> 0x3c)
  t475 = (v10331 >> 0x20)
  t476 = (v10333 >> (zext<64>(extract<7:0>(v10324)) & 0x3f))
  t477 = (v10340 ^ v10318)
  t478 = (v10347 * v10307)
  t479 = (v10354 ^ v10303)
  t480 = (v10367 ^ v10365)
  t481 = (v10369 * v10365)
  t482 = (v10380 >> 0x3c)
  t483 = (v10389 >> 0x20)
  t484 = (v10391 >> (zext<64>(extract<7:0>(v10382)) & 0x3f))
  t485 = (v10405 ^ v10358)
  t486 = (v10398 ^ v10376)
  t487 = (v10414 * v10365)
  t488 = (v10421 ^ v10303)
  t489 = (v10432 ^ v10425)
  t490 = (v10441 + v10292)
  t491 = zext<?>(v10462)
  t492 = zext<?>(v10465)
  t493 = (v10434 | v10407)
  t494 = concat(extract<63:8>(v10473), ((v10478 == 1) ? 0x1 : 0x0))
  t495 = (v10484 ^ v10482)
  t496 = (v10488 * v10482)
  t497 = (v10499 >> 0x3c)
  t498 = (v10508 >> 0x20)
  t499 = (v10510 >> (zext<64>(extract<7:0>(v10501)) & 0x3f))
  t500 = (v10517 ^ v10495)
  t501 = (v10524 * v10482)
  t502 = concat(0x0, ((((~(v9835) & ~(v9839)) == 1) ? 0x1 : 0x0) & ((v10478 == 1) ? 0x1 : 0x0)))
  t503 = (v10531 ^ v10303)
  t504 = concat(0x0, ((v10564 == 1) ? 0x1 : 0x0))
  t505 = zext<?>(v10569)
  t506 = zext<?>(v10572)
  t507 = (v10580 | v10466)
  t508 = (v10589 * v10582)
  t509 = (v10595 + v10591)
  t510 = (v10597 * v8485)
  t511 = (v10609 * v10582)
  t512 = (v10615 + v10611)
  t513 = (v10617 * v8505)
  t514 = (v10644 - v10292)
  t515 = (v10646 * v10466)
  t516 = (v9741 ^ v10658)
  t517 = (v10660 * v10658)
  t518 = (v10671 >> 0x3c)
  t519 = (v10680 >> 0x20)
  t520 = (v10682 >> (zext<64>(extract<7:0>(v10673)) & 0x3f))
  t521 = (v10689 ^ v10667)
  t522 = (v10696 * v10658)
  t523 = (v10703 ^ v10303)
  t524 = (v10707 - v10292)
  t525 = (v10714 - v10654)
  t526 = (v10730 + v10722)
  t527 = (v10732 * v10573)
  t528 = (v10744 * v10486)
  t529 = (v10654 + v10750)
  t530 = (v10760 + v10752)
  t531 = (v10762 + v10740)
  t532 = (v10746 * v10582)
  t533 = (v10800 + v9749)
  t534 = (v10834 ^ v9831)
  t535 = (v10843 + v10836)
  t536 = (v10866 + v10750)
  t537 = (v10893 * v10582)
  t538 = (v10895 + v10629)
  t539 = (v10907 + v10899)
  t540 = (v10909 + v10770)
  t541 = (v9733 + 0x28)
  t542 = (v10925 + 0x8)
  t543 = (v10937 - 0x8)
  t544 = (v10939 + 0x8)
  t545 = (0x1c0 + v11014)
  t546 = (v11015 + 0x8)
  t547 = extract<63:56>(v2048)
  t548 = extract<55:48>(v2048)
  t549 = extract<47:40>(v2048)
  t550 = extract<39:32>(v2048)
  t551 = extract<31:24>(v2048)
  t552 = extract<23:16>(v2048)
  t553 = extract<15:8>(v2048)
  t554 = extract<63:56>(v2050)
  t555 = extract<55:48>(v2050)
  t556 = extract<47:40>(v2050)
  t557 = extract<39:32>(v2050)
  t558 = extract<31:24>(v2050)
  t559 = extract<23:16>(v2050)
  t560 = extract<15:8>(v2050)
  t561 = extract<63:56>(v2054)
  t562 = extract<55:48>(v2054)
  t563 = extract<47:40>(v2054)
  t564 = extract<39:32>(v2054)
  t565 = extract<31:24>(v2054)
  t566 = extract<23:16>(v2054)
  t567 = extract<15:8>(v2054)
  t568 = extract<63:56>(v2058)
  t569 = extract<55:48>(v2058)
  t570 = extract<47:40>(v2058)
  t571 = extract<39:32>(v2058)
  t572 = extract<31:24>(v2058)
  t573 = extract<23:16>(v2058)
  t574 = extract<15:8>(v2058)
  t575 = extract<63:56>(v2056)
  t576 = extract<55:48>(v2056)
  t577 = extract<47:40>(v2056)
  t578 = extract<39:32>(v2056)
  t579 = extract<31:24>(v2056)
  t580 = extract<23:16>(v2056)
  t581 = extract<15:8>(v2056)
  t582 = extract<63:56>(v2051)
  t583 = extract<55:48>(v2051)
  t584 = extract<47:40>(v2051)
  t585 = extract<39:32>(v2051)
  t586 = extract<31:24>(v2051)
  t587 = extract<23:16>(v2051)
  t588 = extract<15:8>(v2051)
  t589 = extract<63:56>(v2053)
  t590 = extract<55:48>(v2053)
  t591 = extract<47:40>(v2053)
  t592 = extract<39:32>(v2053)
  t593 = extract<31:24>(v2053)
  t594 = extract<23:16>(v2053)
  t595 = extract<15:8>(v2053)
  t596 = extract<63:56>(v2055)
  t597 = extract<55:48>(v2055)
  t598 = extract<47:40>(v2055)
  t599 = extract<39:32>(v2055)
  t600 = extract<31:24>(v2055)
  t601 = extract<23:16>(v2055)
  t602 = extract<15:8>(v2055)
  t603 = extract<63:56>(v2057)
  t604 = extract<55:48>(v2057)
  t605 = extract<47:40>(v2057)
  t606 = extract<39:32>(v2057)
  t607 = extract<31:24>(v2057)
  t608 = extract<23:16>(v2057)
  t609 = extract<15:8>(v2057)
  t610 = extract<63:56>(v2403)
  t611 = extract<55:48>(v2403)
  t612 = extract<47:40>(v2403)
  t613 = extract<39:32>(v2403)
  t614 = extract<31:24>(v2403)
  t615 = extract<23:16>(v2403)
  t616 = extract<15:8>(v2403)
  t617 = extract<63:56>(v2059)
  t618 = extract<55:48>(v2059)
  t619 = extract<47:40>(v2059)
  t620 = extract<39:32>(v2059)
  t621 = extract<31:24>(v2059)
  t622 = extract<23:16>(v2059)
  t623 = extract<15:8>(v2059)
  t624 = extract<63:56>(v2049)
  t625 = extract<55:48>(v2049)
  t626 = extract<47:40>(v2049)
  t627 = extract<39:32>(v2049)
  t628 = extract<31:24>(v2049)
  t629 = extract<23:16>(v2049)
  t630 = extract<15:8>(v2049)
  t631 = extract<63:56>(v3506)
  t632 = extract<55:48>(v3506)
  t633 = extract<47:40>(v3506)
  t634 = extract<39:32>(v3506)
  t635 = extract<31:24>(v3506)
  t636 = extract<23:16>(v3506)
  t637 = extract<15:8>(v3506)
  t638 = extract<63:56>(v3597)
  t639 = extract<55:48>(v3597)
  t640 = extract<47:40>(v3597)
  t641 = extract<39:32>(v3597)
  t642 = extract<31:24>(v3597)
  t643 = extract<23:16>(v3597)
  t644 = extract<15:8>(v3597)
  t645 = extract<63:56>(v3769)
  t646 = extract<55:48>(v3769)
  t647 = extract<47:40>(v3769)
  t648 = extract<39:32>(v3769)
  t649 = extract<31:24>(v3769)
  t650 = extract<23:16>(v3769)
  t651 = extract<15:8>(v3769)
  t652 = extract<63:56>(v3782)
  t653 = extract<55:48>(v3782)
  t654 = extract<47:40>(v3782)
  t655 = extract<39:32>(v3782)
  t656 = extract<31:24>(v3782)
  t657 = extract<23:16>(v3782)
  t658 = extract<15:8>(v3782)
  t659 = extract<63:56>(v3797)
  t660 = extract<55:48>(v3797)
  t661 = extract<47:40>(v3797)
  t662 = extract<39:32>(v3797)
  t663 = extract<31:24>(v3797)
  t664 = extract<23:16>(v3797)
  t665 = extract<15:8>(v3797)
  t666 = (v3891 - v3898)
  t667 = (extract<31:0>(v3910) & extract<31:0>(v3825))
  t668 = extract<63:56>(v3946)
  t669 = extract<55:48>(v3946)
  t670 = extract<47:40>(v3946)
  t671 = extract<39:32>(v3946)
  t672 = extract<31:24>(v3946)
  t673 = extract<23:16>(v3946)
  t674 = extract<15:8>(v3946)
  t675 = extract<63:56>(v4254)
  t676 = extract<55:48>(v4254)
  t677 = extract<47:40>(v4254)
  t678 = extract<39:32>(v4254)
  t679 = extract<31:24>(v4254)
  t680 = extract<23:16>(v4254)
  t681 = extract<15:8>(v4254)
  t682 = (v4359 - v4366)
  t683 = (extract<31:0>(v4385) & extract<31:0>(v4291))
  t684 = extract<63:56>(v4426)
  t685 = extract<55:48>(v4426)
  t686 = extract<47:40>(v4426)
  t687 = extract<39:32>(v4426)
  t688 = extract<31:24>(v4425)
  t689 = extract<23:16>(v4425)
  t690 = extract<15:8>(v4425)
  t691 = extract<63:56>(v4607)
  t692 = extract<55:48>(v4607)
  t693 = extract<47:40>(v4607)
  t694 = extract<39:32>(v4607)
  t695 = extract<31:24>(v4607)
  t696 = extract<23:16>(v4607)
  t697 = extract<15:8>(v4607)
  t698 = extract<63:56>(v4727)
  t699 = extract<55:48>(v4727)
  t700 = extract<47:40>(v4727)
  t701 = extract<39:32>(v4727)
  t702 = extract<31:24>(v4727)
  t703 = extract<23:16>(v4727)
  t704 = extract<15:8>(v4727)
  t705 = extract<63:56>(v4765)
  t706 = extract<55:48>(v4765)
  t707 = extract<47:40>(v4765)
  t708 = extract<39:32>(v4765)
  t709 = extract<31:24>(v4765)
  t710 = extract<23:16>(v4765)
  t711 = extract<15:8>(v4765)
  t712 = extract<63:56>(v5053)
  t713 = extract<55:48>(v5053)
  t714 = extract<47:40>(v5053)
  t715 = extract<39:32>(v5053)
  t716 = extract<31:24>(v5053)
  t717 = extract<23:16>(v5053)
  t718 = extract<15:8>(v5053)
  t719 = extract<63:56>(v5486)
  t720 = extract<55:48>(v5486)
  t721 = extract<47:40>(v5486)
  t722 = extract<39:32>(v5486)
  t723 = extract<31:24>(v5486)
  t724 = extract<23:16>(v5486)
  t725 = extract<15:8>(v5486)
  t726 = extract<63:56>(v4528)
  t727 = extract<55:48>(v4528)
  t728 = extract<47:40>(v4528)
  t729 = extract<39:32>(v4528)
  t730 = extract<31:24>(v4528)
  t731 = extract<23:16>(v4528)
  t732 = extract<15:8>(v4528)
  t733 = extract<63:56>(v5567)
  t734 = extract<55:48>(v5567)
  t735 = extract<47:40>(v5567)
  t736 = extract<39:32>(v5567)
  t737 = extract<31:24>(v5567)
  t738 = extract<23:16>(v5567)
  t739 = extract<15:8>(v5567)
  t740 = extract<63:56>(v5618)
  t741 = extract<55:48>(v5618)
  t742 = extract<47:40>(v5618)
  t743 = extract<39:32>(v5618)
  t744 = extract<31:24>(v5618)
  t745 = extract<23:16>(v5618)
  t746 = extract<15:8>(v5618)
  t747 = extract<31:0>(v5637)
  t748 = (v5639 & 0xe0615efa)
  t749 = (extract<31:0>(v5723) & 0x79a7c71a)
  t750 = (v5738 - v5707)
  t751 = (extract<31:0>(v5760) | v5730)
  t752 = (v5707 - v5700)
  t753 = (extract<31:0>(v5716) + zext<?>(v5772))
  t754 = (v5778 - v5762)
  t755 = (v5787 + 0x7cd3e38d)
  t756 = (v5991 - v5980)
  t757 = ((extract<31:0>(v6007) + 0x3fff) + zext<?>(v6016))
  t758 = extract<63:56>(v6305)
  t759 = extract<55:48>(v6305)
  t760 = extract<47:40>(v6305)
  t761 = extract<39:32>(v6305)
  t762 = extract<31:24>(v6305)
  t763 = extract<23:16>(v6305)
  t764 = extract<15:8>(v6305)
  t765 = (v6280 - v6271)
  t766 = ((extract<31:0>(v6320) + 0x3fff) + zext<?>(v6329))
  t767 = extract<63:56>(v6444)
  t768 = extract<55:48>(v6444)
  t769 = extract<47:40>(v6444)
  t770 = extract<39:32>(v6444)
  t771 = extract<31:24>(v6444)
  t772 = extract<23:16>(v6444)
  t773 = extract<15:8>(v6444)
  t774 = extract<31:0>((v6758 + v6468))
  t775 = -(extract<7:0>((v6758 + v6468)))
  t776 = (extract<7:0>((v6758 + v6468)) - (extract<7:0>((v6758 + v6468)) - 0x1))
  t777 = (((extract<7:0>((v6758 + v6468)) - 0x1) & 0x1f) | (((((~(v6782) & ~(v6786)) == 1) ? 0x1 : 0x0) - zext<?>(v6792)) << 0x5))
  t778 = zext<?>(v6872)
  t779 = extract<63:56>(v7394)
  t780 = extract<55:48>(v7394)
  t781 = extract<47:40>(v7394)
  t782 = extract<39:32>(v7394)
  t783 = extract<31:24>(v7394)
  t784 = extract<23:16>(v7394)
  t785 = extract<15:8>(v7394)
  t786 = extract<63:56>(v6149)
  t787 = extract<55:48>(v6149)
  t788 = extract<47:40>(v6149)
  t789 = extract<39:32>(v6149)
  t790 = extract<31:24>(v6149)
  t791 = extract<23:16>(v6149)
  t792 = extract<15:8>(v6149)
  t793 = extract<63:56>(v7386)
  t794 = extract<55:48>(v7386)
  t795 = extract<47:40>(v7386)
  t796 = extract<39:32>(v7386)
  t797 = extract<31:24>(v7386)
  t798 = extract<23:16>(v7386)
  t799 = extract<15:8>(v7386)
  t800 = extract<63:56>(v7390)
  t801 = extract<55:48>(v7390)
  t802 = extract<47:40>(v7390)
  t803 = extract<39:32>(v7390)
  t804 = extract<31:24>(v7390)
  t805 = extract<23:16>(v7390)
  t806 = extract<15:8>(v7390)
  t807 = extract<63:56>(v7211)
  t808 = extract<55:48>(v7211)
  t809 = extract<47:40>(v7211)
  t810 = extract<39:32>(v7211)
  t811 = extract<31:24>(v7211)
  t812 = extract<23:16>(v7211)
  t813 = extract<15:8>(v7211)
  t814 = extract<63:56>(v7233)
  t815 = extract<55:48>(v7233)
  t816 = extract<47:40>(v7233)
  t817 = extract<39:32>(v7233)
  t818 = extract<31:24>(v7233)
  t819 = extract<23:16>(v7233)
  t820 = extract<15:8>(v7233)
  t821 = extract<63:56>(v7316)
  t822 = extract<55:48>(v7316)
  t823 = extract<47:40>(v7316)
  t824 = extract<39:32>(v7316)
  t825 = extract<31:24>(v7316)
  t826 = extract<23:16>(v7316)
  t827 = extract<15:8>(v7316)
  t828 = ((((v7382 == 0) ? 0x1 : 0x0) | 0x1) & 0xfb)
  t829 = zext<?>(v7511)
  t830 = extract<63:56>(v7598)
  t831 = extract<55:48>(v7598)
  t832 = extract<47:40>(v7598)
  t833 = extract<39:32>(v7598)
  t834 = extract<31:24>(v7598)
  t835 = extract<23:16>(v7598)
  t836 = extract<15:8>(v7598)
  t837 = (v7629 - v7705)
  t838 = extract<63:56>(v7714)
  t839 = extract<55:48>(v7714)
  t840 = extract<47:40>(v7714)
  t841 = extract<39:32>(v7714)
  t842 = extract<31:24>(v7714)
  t843 = extract<23:16>(v7714)
  t844 = extract<15:8>(v7714)
  t845 = extract<63:56>(v7790)
  t846 = extract<55:48>(v7790)
  t847 = extract<47:40>(v7790)
  t848 = extract<39:32>(v7790)
  t849 = extract<31:24>(v7790)
  t850 = extract<23:16>(v7790)
  t851 = extract<15:8>(v7790)
  t852 = (v8101 - v8108)
  t853 = (extract<31:0>(v8125) & extract<31:0>(v8050))
  t854 = extract<63:56>(v8326)
  t855 = extract<55:48>(v8326)
  t856 = extract<47:40>(v8326)
  t857 = extract<39:32>(v8326)
  t858 = extract<31:24>(v8326)
  t859 = extract<23:16>(v8326)
  t860 = extract<15:8>(v8326)
  t861 = extract<31:0>(v7735)
  t862 = (v8345 & extract<31:0>(v7724))
  t863 = extract<63:56>(v8511)
  t864 = extract<55:48>(v8511)
  t865 = extract<47:40>(v8511)
  t866 = extract<39:32>(v8511)
  t867 = extract<31:24>(v8511)
  t868 = extract<23:16>(v8511)
  t869 = extract<15:8>(v8511)
  t870 = extract<63:56>(v8650)
  t871 = extract<55:48>(v8650)
  t872 = extract<47:40>(v8650)
  t873 = extract<39:32>(v8650)
  t874 = extract<31:24>(v8650)
  t875 = extract<23:16>(v8650)
  t876 = extract<15:8>(v8650)
  t877 = extract<63:56>(v8485)
  t878 = extract<55:48>(v8485)
  t879 = extract<47:40>(v8485)
  t880 = extract<39:32>(v8485)
  t881 = extract<31:24>(v8485)
  t882 = extract<23:16>(v8485)
  t883 = extract<15:8>(v8485)
  t884 = extract<63:56>(v8684)
  t885 = extract<55:48>(v8684)
  t886 = extract<47:40>(v8684)
  t887 = extract<39:32>(v8684)
  t888 = extract<31:24>(v8684)
  t889 = extract<23:16>(v8684)
  t890 = extract<15:8>(v8684)
  t891 = extract<63:56>(v8505)
  t892 = extract<55:48>(v8505)
  t893 = extract<47:40>(v8505)
  t894 = extract<39:32>(v8505)
  t895 = extract<31:24>(v8505)
  t896 = extract<23:16>(v8505)
  t897 = extract<15:8>(v8505)
  t898 = extract<63:56>(v8725)
  t899 = extract<55:48>(v8725)
  t900 = extract<47:40>(v8725)
  t901 = extract<39:32>(v8725)
  t902 = extract<31:24>(v8725)
  t903 = extract<23:16>(v8725)
  t904 = extract<15:8>(v8725)
  t905 = extract<63:56>(v8754)
  t906 = extract<55:48>(v8754)
  t907 = extract<47:40>(v8754)
  t908 = extract<39:32>(v8754)
  t909 = extract<31:24>(v8754)
  t910 = extract<23:16>(v8754)
  t911 = extract<15:8>(v8754)
  t912 = concat(v8734, v8735, v8736, v8737, v8738, v8739, v8740, v8741, v2655, v2656, v2657, v2658, v2659, v2660, v2661, v2662)
  t913 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v7463, v7464, v7465, v7466, v7467, v7468, v7469, v7470)
  t914 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t915 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t916 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t917 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v8704, v8705, v8706, v8707, v8708, v8709, v8710, v8711)
  t918 = concat(v7441, v7442, v7443, v7444, v7445, v7446, v7447, v7448, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t919 = concat(v8693, v8694, v8695, v8696, v8697, v8698, v8699, v8700, v2285, v2286, v2287, v2288, v2289, v2290, v2291, v2292)
  t920 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t921 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t922 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v7419, v7420, v7421, v7422, v7423, v7424, v7425, v7426)
  t923 = concat(v8670, v8671, v8672, v8673, v8674, v8675, v8676, v8677, v8659, v8660, v8661, v8662, v8663, v8664, v8665, v8666)
  t924 = extract<63:56>(v9659)
  t925 = extract<55:48>(v9659)
  t926 = extract<47:40>(v9659)
  t927 = extract<39:32>(v9659)
  t928 = extract<31:24>(v9659)
  t929 = extract<23:16>(v9659)
  t930 = extract<15:8>(v9659)
  t931 = extract<63:56>(v9680)
  t932 = extract<55:48>(v9680)
  t933 = extract<47:40>(v9680)
  t934 = extract<39:32>(v9680)
  t935 = extract<31:24>(v9680)
  t936 = extract<23:16>(v9680)
  t937 = extract<15:8>(v9680)
  t938 = extract<63:56>(v8813)
  t939 = extract<55:48>(v8813)
  t940 = extract<47:40>(v8813)
  t941 = extract<39:32>(v8813)
  t942 = extract<31:24>(v8813)
  t943 = extract<23:16>(v8813)
  t944 = extract<15:8>(v8813)
  t945 = extract<63:56>(v9749)
  t946 = extract<55:48>(v9749)
  t947 = extract<47:40>(v9749)
  t948 = extract<39:32>(v9749)
  t949 = extract<31:24>(v9749)
  t950 = extract<23:16>(v9749)
  t951 = extract<15:8>(v9749)
  t952 = (v9777 - v9768)
  t953 = (extract<31:0>(v9784) + zext<?>(v9793))
  t954 = (v9745 - v9822)
  t955 = extract<63:56>(v9831)
  t956 = extract<55:48>(v9831)
  t957 = extract<47:40>(v9831)
  t958 = extract<39:32>(v9831)
  t959 = extract<31:24>(v9831)
  t960 = extract<23:16>(v9831)
  t961 = extract<15:8>(v9831)
  t962 = extract<63:56>(v9907)
  t963 = extract<55:48>(v9907)
  t964 = extract<47:40>(v9907)
  t965 = extract<39:32>(v9907)
  t966 = extract<31:24>(v9907)
  t967 = extract<23:16>(v9907)
  t968 = extract<15:8>(v9907)
  t969 = (v10218 - v10225)
  t970 = (extract<31:0>(v10242) & extract<31:0>(v10167))
  t971 = extract<63:56>(v10443)
  t972 = extract<55:48>(v10443)
  t973 = extract<47:40>(v10443)
  t974 = extract<39:32>(v10443)
  t975 = extract<31:24>(v10443)
  t976 = extract<23:16>(v10443)
  t977 = extract<15:8>(v10443)
  t978 = extract<31:0>(v9852)
  t979 = (v10462 & extract<31:0>(v9841))
  t980 = (v10542 - v10549)
  t981 = ((((~(v9835) & ~(v9839)) == 1) ? 0x1 : 0x0) & ((v10478 == 1) ? 0x1 : 0x0))
  t982 = zext<?>(v10568)
  t983 = (extract<31:0>(v10566) & v10569)
  t984 = extract<63:56>(v10631)
  t985 = extract<55:48>(v10631)
  t986 = extract<47:40>(v10631)
  t987 = extract<39:32>(v10631)
  t988 = extract<31:24>(v10631)
  t989 = extract<23:16>(v10631)
  t990 = extract<15:8>(v10631)
  t991 = extract<63:56>(v10770)
  t992 = extract<55:48>(v10770)
  t993 = extract<47:40>(v10770)
  t994 = extract<39:32>(v10770)
  t995 = extract<31:24>(v10770)
  t996 = extract<23:16>(v10770)
  t997 = extract<15:8>(v10770)
  t998 = extract<63:56>(v10605)
  t999 = extract<55:48>(v10605)
  t1000 = extract<47:40>(v10605)
  t1001 = extract<39:32>(v10605)
  t1002 = extract<31:24>(v10605)
  t1003 = extract<23:16>(v10605)
  t1004 = extract<15:8>(v10605)
  t1005 = extract<63:56>(v10804)
  t1006 = extract<55:48>(v10804)
  t1007 = extract<47:40>(v10804)
  t1008 = extract<39:32>(v10804)
  t1009 = extract<31:24>(v10804)
  t1010 = extract<23:16>(v10804)
  t1011 = extract<15:8>(v10804)
  t1012 = extract<63:56>(v10625)
  t1013 = extract<55:48>(v10625)
  t1014 = extract<47:40>(v10625)
  t1015 = extract<39:32>(v10625)
  t1016 = extract<31:24>(v10625)
  t1017 = extract<23:16>(v10625)
  t1018 = extract<15:8>(v10625)
  t1019 = extract<63:56>(v10845)
  t1020 = extract<55:48>(v10845)
  t1021 = extract<47:40>(v10845)
  t1022 = extract<39:32>(v10845)
  t1023 = extract<31:24>(v10845)
  t1024 = extract<23:16>(v10845)
  t1025 = extract<15:8>(v10845)
  t1026 = extract<63:56>(v10874)
  t1027 = extract<55:48>(v10874)
  t1028 = extract<47:40>(v10874)
  t1029 = extract<39:32>(v10874)
  t1030 = extract<31:24>(v10874)
  t1031 = extract<23:16>(v10874)
  t1032 = extract<15:8>(v10874)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414ee328: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ddd514: mov rbp, rsp
    rbp = v2770;

    // 0x141ddd51e: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x141ddd526: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141ddd535: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141ddd554: mov r15, rcx
    r15 = v2820;

    // 0x141ddd572: mov rdi, rax
    rdi = v2843;

    // 0x141ddd575: mov r10, rax
    r10 = v2843;

    // 0x141ddd578: xor rdi, rsi
    rdi = v2845;

    // 0x141ddd57f: mov rcx, rdi
    rcx = v2858;

    // 0x141ddd586: mov rax, rdi
    rax = v2858;

    // 0x141ddd5a4: mov r9, r10
    r9 = v2849;

    // 0x141ddd5a7: xor r9, rdi
    r9 = v2906;

    // 0x141ddd5ae: mov rcx, r9
    rcx = v2917;

    // 0x141ddd5b5: mov rsi, r9
    rsi = v2917;

    // 0x141ddd5e0: mov r9, r10
    r9 = v2849;

    // 0x141ddd5e3: mov r11, r10
    r11 = v2849;

    // 0x141ddd5ed: xor r9, rax
    r9 = v2973;

    // 0x141ddd5f4: mov rcx, r9
    rcx = v2997;

    // 0x141ddd5fb: mov r10, r9
    r10 = v2997;

    // 0x141ddd622: or rcx, rdi
    rcx = v2966;

    // 0x141ddd632: mov r9, r11
    r9 = v2977;

    // 0x141ddd635: xor r9, rdi
    r9 = v3080;

    // 0x141ddd63c: mov rcx, r9
    rcx = v3091;

    // 0x141ddd643: mov r10, r9
    r10 = v3091;

    // 0x141ddd679: imul rdi, rcx
    rdi = v3148;

    // 0x141ddd6a0: mov r15, r14
    r15 = v2807;

    // 0x141ddd6b2: mov r11, rcx
    r11 = v3224;

    // 0x141ddd6c1: mov r10, rbx
    r10 = v2792;

    // 0x141ddd6cf: add r8, rdx
    r8 = v3273;

    // 0x141ddd6df: mov rdi, r11
    rdi = v3228;

    // 0x141ddd706: mov r14, r9
    r14 = v3339;

    // 0x141ddd750: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x141ddd77b: imul rsi, r14
    rsi = v3464;

    // 0x141ddd786: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x141ddd795: mov r15, rsi
    r15 = v3506;

    // 0x141ddd798: xor r15, r10
    r15 = t1;

    // 0x141ddd79b: imul r15, r10
    r15 = t2;

    // 0x141ddd79f: mov rcx, r15
    rcx = v3519;

    // 0x141ddd7a2: shr rcx, 0x3c
    rcx = t3;

    // 0x141ddd7a6: mov rdx, r15
    rdx = v3519;

    // 0x141ddd7a9: shr rdx, 0x20
    rdx = t4;

    // 0x141ddd7ad: shr rdx, cl
    rdx = t5;

    // 0x141ddd7ba: mov rax, rsi
    rax = v3506;

    // 0x141ddd7bd: xor rax, r13
    rax = t6;

    // 0x141ddd7c0: imul rax, r13
    rax = t7;

    // 0x141ddd7c4: mov rcx, rax
    rcx = v3559;

    // 0x141ddd7c7: shr rcx, 0x3c
    rcx = t8;

    // 0x141ddd7cb: mov r9, r12
    r9 = v2673;

    // 0x141ddd7ce: mov r12, rax
    r12 = v3559;

    // 0x141ddd7d1: shr r12, 0x20
    r12 = t9;

    // 0x141ddd7d5: shr r12, cl
    r12 = t10;

    // 0x141ddd7d8: xor rdx, r15
    rdx = t11;

    // 0x141ddd7db: imul rdx, r10
    rdx = t12;

    // 0x141ddd7df: xor r12, rax
    r12 = t13;

    // 0x141ddd7e2: imul r12, r13
    r12 = t14;

    // 0x141ddd7e6: xor r12, rdx
    r12 = t15;

    // 0x141ddd7f3: xor r10, r12
    r10 = t16;

    // 0x141ddd800: mov r15, rsi
    r15 = v3506;

    // 0x141ddd807: xor r15, rax
    r15 = t17;

    // 0x141ddd80a: imul r15, rax
    r15 = t18;

    // 0x141ddd80e: mov rcx, r15
    rcx = v3650;

    // 0x141ddd811: shr rcx, 0x3c
    rcx = t19;

    // 0x141ddd815: mov r12, r15
    r12 = v3650;

    // 0x141ddd818: shr r12, 0x20
    r12 = t20;

    // 0x141ddd81c: shr r12, cl
    r12 = t21;

    // 0x141ddd81f: xor r12, r15
    r12 = t22;

    // 0x141ddd822: imul r12, rax
    r12 = t23;

    // 0x141ddd826: xor r12, rdx
    r12 = t24;

    // 0x141ddd837: xor rax, r12
    rax = t25;

    // 0x141ddd83a: imul rbx, r14
    rbx = v3314;

    // 0x141ddd83e: mov r12, qword ptr [rbp - 0x48]
    r12 = v2820;

    // 0x141ddd849: or rax, r10
    rax = t26;

    // 0x141ddd853: mov rax, qword ptr [r9]
    rax = v2710;

    // 0x141ddd85a: mov rax, qword ptr [r9 + 0x30]
    rax = v2050;

    // 0x141ddd862: mov rax, qword ptr [r9 + 0xe8]
    rax = v2051;

    // 0x141ddd86d: mov r10, qword ptr [r9 + 0x158]
    r10 = v2059;

    // 0x141ddd874: mov rax, qword ptr [r9 + 0x170]
    rax = v2049;

    // 0x141ddd894: sete r13b
    r13 = t27;

    // 0x141ddd8a2: xor rsi, rax
    rsi = t28;

    // 0x141ddd8a5: imul rsi, rax
    rsi = t29;

    // 0x141ddd8a9: mov rcx, rsi
    rcx = v3836;

    // 0x141ddd8ac: shr rcx, 0x3c
    rcx = t30;

    // 0x141ddd8b0: mov r15, rsi
    r15 = v3836;

    // 0x141ddd8b3: shr r15, 0x20
    r15 = t31;

    // 0x141ddd8b7: shr r15, cl
    r15 = t32;

    // 0x141ddd8ba: mov r9, qword ptr [rbp - 0x18]
    r9 = v3364;

    // 0x141ddd8be: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3405;

    // 0x141ddd8c6: xor r15, rsi
    r15 = t33;

    // 0x141ddd8c9: imul r15, rax
    r15 = t34;

    // 0x141ddd8cd: xor r15, rdx
    r15 = t35;

    // 0x141ddd8e2: sete al
    rax = t36;

    // 0x141ddd8e5: and eax, r13d
    rax = t37;

    // 0x141ddd8e8: mov rcx, r12
    rcx = v3723;

    // 0x141ddd8eb: imul rcx, rax
    rcx = t38;

    // 0x141ddd8ef: mov r12, rax
    r12 = v3913;

    // 0x141ddd8f2: sub r11, rcx
    r11 = t39;

    // 0x141ddd8f5: mov rdx, rcx
    rdx = v3922;

    // 0x141ddd8f8: add r11, 0x50
    r11 = t40;

    // 0x141ddd8fc: imul r11, r14
    r11 = v3938;

    // 0x141ddd911: mov r13, qword ptr [rbp - 0x70]
    r13 = v3209;

    // 0x141ddd922: mov r11, qword ptr [rbp - 0x98]
    r11 = v2849;

    // 0x141ddd929: xor r11, r8
    r11 = v3972;

    // 0x141ddd930: mov rcx, r11
    rcx = v3983;

    // 0x141ddd937: mov rbx, r11
    rbx = v3983;

    // 0x141ddd97e: mov rax, r10
    rax = v3795;

    // 0x141ddd981: xor rax, r11
    rax = t41;

    // 0x141ddd984: imul rax, r11
    rax = t42;

    // 0x141ddd988: mov rcx, rax
    rcx = v4080;

    // 0x141ddd98b: shr rcx, 0x3c
    rcx = t43;

    // 0x141ddd98f: mov r8, rax
    r8 = v4080;

    // 0x141ddd992: shr r8, 0x20
    r8 = t44;

    // 0x141ddd996: shr r8, cl
    r8 = t45;

    // 0x141ddd999: xor r8, rax
    r8 = t46;

    // 0x141ddd9a6: mov r14, r10
    r14 = v3795;

    // 0x141ddd9a9: xor r14, rax
    r14 = t47;

    // 0x141ddd9ac: imul r14, rax
    r14 = t48;

    // 0x141ddd9b0: mov rcx, r14
    rcx = v4127;

    // 0x141ddd9b3: shr rcx, 0x3c
    rcx = t49;

    // 0x141ddd9b7: mov rbx, r14
    rbx = v4127;

    // 0x141ddd9ba: shr rbx, 0x20
    rbx = t50;

    // 0x141ddd9be: shr rbx, cl
    rbx = t51;

    // 0x141ddd9c1: imul r8, r11
    r8 = t52;

    // 0x141ddd9c5: xor rbx, r14
    rbx = t53;

    // 0x141ddd9c8: imul rbx, rax
    rbx = t54;

    // 0x141ddd9cc: xor rbx, r8
    rbx = t55;

    // 0x141ddd9d9: mov r11, r10
    r11 = v3795;

    // 0x141ddd9dc: xor r11, rax
    r11 = t56;

    // 0x141ddd9df: imul r11, rax
    r11 = t57;

    // 0x141ddd9e3: mov rcx, r11
    rcx = v4189;

    // 0x141ddd9e6: shr rcx, 0x3c
    rcx = t58;

    // 0x141ddd9ea: mov r14, r11
    r14 = v4189;

    // 0x141ddd9ed: shr r14, 0x20
    r14 = t59;

    // 0x141ddd9f1: shr r14, cl
    r14 = t60;

    // 0x141ddd9fe: xor rcx, rbx
    rcx = t61;

    // 0x141ddda01: xor r14, r11
    r14 = t62;

    // 0x141ddda04: imul r14, rax
    r14 = t63;

    // 0x141ddda08: xor r14, r8
    r14 = t64;

    // 0x141ddda15: xor rax, r14
    rax = t65;

    // 0x141ddda18: add rdx, qword ptr [rbp - 0x80]
    rdx = t66;

    // 0x141ddda2a: or rax, rcx
    rax = t67;

    // 0x141ddda2d: sete bl
    rbx = t68;

    // 0x141ddda3a: mov r11, r10
    r11 = v3795;

    // 0x141ddda3d: xor r11, rax
    r11 = t69;

    // 0x141ddda40: imul r11, rax
    r11 = t70;

    // 0x141ddda44: mov rcx, r11
    rcx = v4304;

    // 0x141ddda47: shr rcx, 0x3c
    rcx = t71;

    // 0x141ddda4b: mov r14, r11
    r14 = v4304;

    // 0x141ddda4e: shr r14, 0x20
    r14 = t72;

    // 0x141ddda52: shr r14, cl
    r14 = t73;

    // 0x141ddda5f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3487;

    // 0x141ddda67: xor r14, r11
    r14 = t74;

    // 0x141ddda6a: imul r14, rax
    r14 = t75;

    // 0x141ddda6e: xor r14, r8
    r14 = t76;

    // 0x141ddda80: sete cl
    rcx = t77;

    // 0x141ddda83: mov rdx, rcx
    rdx = v4383;

    // 0x141ddda90: xor r10, rax
    r10 = t78;

    // 0x141ddda93: imul r10, rax
    r10 = t79;

    // 0x141ddda97: mov rcx, r10
    rcx = v4396;

    // 0x141ddda9a: shr rcx, 0x3c
    rcx = t80;

    // 0x141ddda9e: mov rdi, r10
    rdi = v4396;

    // 0x141dddaa1: shr rdi, 0x20
    rdi = t81;

    // 0x141dddaa5: shr rdi, cl
    rdi = t82;

    // 0x141dddaa8: and edx, ebx
    rdx = t83;

    // 0x141dddab1: xor rdi, r10
    rdi = t84;

    // 0x141dddab4: imul rdi, rax
    rdi = t85;

    // 0x141dddab8: xor rdi, r8
    rdi = t86;

    // 0x141dddabb: sub rdi, rsi
    rdi = v4455;

    // 0x141dddac8: add rax, rdi
    rax = t87;

    // 0x141dddacb: imul rax, rdx
    rax = t88;

    // 0x141dddacf: mov r15, rax
    r15 = v4480;

    // 0x141dddadc: mov r11, qword ptr [rbp - 0x60]
    r11 = v3506;

    // 0x141dddae0: mov rdi, r11
    rdi = v4488;

    // 0x141dddae3: xor rdi, rax
    rdi = t89;

    // 0x141dddae6: imul rdi, rax
    rdi = t90;

    // 0x141dddaea: mov rcx, rdi
    rcx = v4499;

    // 0x141dddaed: shr rcx, 0x3c
    rcx = t91;

    // 0x141dddaf1: mov r8, rdi
    r8 = v4499;

    // 0x141dddaf4: shr r8, 0x20
    r8 = t92;

    // 0x141dddaf8: shr r8, cl
    r8 = t93;

    // 0x141dddafb: add r15, rsi
    r15 = v4484;

    // 0x141dddafe: xor r8, rdi
    r8 = t94;

    // 0x141dddb01: imul r8, rax
    r8 = t95;

    // 0x141dddb0f: mov rsi, r11
    rsi = v4488;

    // 0x141dddb12: xor rsi, rax
    rsi = t96;

    // 0x141dddb15: imul rsi, rax
    rsi = t97;

    // 0x141dddb19: mov rcx, rsi
    rcx = v4558;

    // 0x141dddb1c: shr rcx, 0x3c
    rcx = t98;

    // 0x141dddb20: mov rdi, rsi
    rdi = v4558;

    // 0x141dddb23: shr rdi, 0x20
    rdi = t99;

    // 0x141dddb27: shr rdi, cl
    rdi = t100;

    // 0x141dddb2a: xor rdi, rsi
    rdi = t101;

    // 0x141dddb2d: imul rdi, rax
    rdi = t102;

    // 0x141dddb31: xor r8, rdi
    r8 = t103;

    // 0x141dddb3e: xor rax, r8
    rax = t104;

    // 0x141dddb41: mov rdx, rax
    rdx = v4607;

    // 0x141dddb55: mov r8, r11
    r8 = v4488;

    // 0x141dddb58: xor r8, rax
    r8 = t105;

    // 0x141dddb5b: imul r8, rax
    r8 = t106;

    // 0x141dddb5f: mov rcx, r8
    rcx = v4638;

    // 0x141dddb62: shr rcx, 0x3c
    rcx = t107;

    // 0x141dddb66: mov rsi, r8
    rsi = v4638;

    // 0x141dddb69: shr rsi, 0x20
    rsi = t108;

    // 0x141dddb6d: shr rsi, cl
    rsi = t109;

    // 0x141dddb70: xor rsi, r8
    rsi = t110;

    // 0x141dddb73: imul rsi, rax
    rsi = t111;

    // 0x141dddb77: xor rsi, rdi
    rsi = t112;

    // 0x141dddb84: mov r8, r11
    r8 = v4488;

    // 0x141dddb87: xor r8, rax
    r8 = t113;

    // 0x141dddb8a: imul r8, rax
    r8 = t114;

    // 0x141dddb8e: mov rcx, r8
    rcx = v4696;

    // 0x141dddb91: shr rcx, 0x3c
    rcx = t115;

    // 0x141dddb95: mov r9, r8
    r9 = v4696;

    // 0x141dddb98: shr r9, 0x20
    r9 = t116;

    // 0x141dddb9c: shr r9, cl
    r9 = t117;

    // 0x141dddba9: xor rcx, rsi
    rcx = t118;

    // 0x141dddbb0: xor r9, r8
    r9 = t119;

    // 0x141dddbb3: imul r9, rax
    r9 = t120;

    // 0x141dddbb7: xor r9, rdi
    r9 = t121;

    // 0x141dddbc4: xor rax, r9
    rax = t122;

    // 0x141dddbc7: mov r8, rax
    r8 = v4765;

    // 0x141dddbd1: mov rax, r13
    rax = v3963;

    // 0x141dddbdf: mov r10, qword ptr [rbp - 0x20]
    r10 = v3211;

    // 0x141dddbf4: sub rsi, r15
    rsi = t123;

    // 0x141dddbfb: mov rax, rcx
    rax = v4727;

    // 0x141dddbfe: or rax, rdx
    rax = t124;

    // 0x141dddc03: or rax, r8
    rax = t125;

    // 0x141dddc06: sete cl
    rcx = t126;

    // 0x141dddc09: mov rdx, rcx
    rdx = v4859;

    // 0x141dddc16: mov r8, r11
    r8 = v4488;

    // 0x141dddc19: xor r8, rax
    r8 = t127;

    // 0x141dddc1c: imul r8, rax
    r8 = t128;

    // 0x141dddc20: mov rcx, r8
    rcx = v4874;

    // 0x141dddc23: shr rcx, 0x3c
    rcx = t129;

    // 0x141dddc27: mov r9, r8
    r9 = v4874;

    // 0x141dddc2a: shr r9, 0x20
    r9 = t130;

    // 0x141dddc2e: shr r9, cl
    r9 = t131;

    // 0x141dddc31: xor r9, r8
    r9 = t132;

    // 0x141dddc34: imul r9, rax
    r9 = t133;

    // 0x141dddc38: xor r9, rdi
    r9 = t134;

    // 0x141dddc3b: sub r9, r15
    r9 = t135;

    // 0x141dddc3e: sub r9, rsi
    r9 = v4921;

    // 0x141dddc4b: add r8, r9
    r8 = t136;

    // 0x141dddc4e: mov rax, r10
    rax = v4802;

    // 0x141dddc68: mov rdi, r11
    rdi = v4488;

    // 0x141dddc6b: xor rdi, rax
    rdi = t137;

    // 0x141dddc6e: imul rdi, rax
    rdi = t138;

    // 0x141dddc72: mov rcx, rdi
    rcx = v4996;

    // 0x141dddc75: shr rcx, 0x3c
    rcx = t139;

    // 0x141dddc79: mov r9, rdi
    r9 = v4996;

    // 0x141dddc7c: shr r9, 0x20
    r9 = t140;

    // 0x141dddc80: shr r9, cl
    r9 = t141;

    // 0x141dddc83: xor r9, rdi
    r9 = t142;

    // 0x141dddc86: imul r9, rax
    r9 = t143;

    // 0x141dddc8a: xor r9, qword ptr [rbp - 0x38]
    r9 = t144;

    // 0x141dddc8e: sub r9, r15
    r9 = t145;

    // 0x141dddc9b: add rax, r9
    rax = t146;

    // 0x141dddcaa: mov r9, rax
    r9 = v5053;

    // 0x141dddcad: sub r9, rdx
    r9 = v5078;

    // 0x141dddcb4: lea rax, [rdx + r15]
    rax = v4528;

    // 0x141dddcb8: add rax, r9
    rax = v5092;

    // 0x141dddcc5: sub rbx, rax
    rbx = t147;

    // 0x141dddcd2: mov r12, r11
    r12 = v4488;

    // 0x141dddcd5: mov r10, r11
    r10 = v4488;

    // 0x141dddcd8: xor r10, rdi
    r10 = t148;

    // 0x141dddcdb: imul r10, rdi
    r10 = t149;

    // 0x141dddcdf: mov rcx, r10
    rcx = v5125;

    // 0x141dddce2: shr rcx, 0x3c
    rcx = t150;

    // 0x141dddce6: mov rax, r10
    rax = v5125;

    // 0x141dddce9: shr rax, 0x20
    rax = t151;

    // 0x141dddced: shr rax, cl
    rax = t152;

    // 0x141dddcf0: xor rax, r10
    rax = t153;

    // 0x141dddcfd: mov r14, r11
    r14 = v4488;

    // 0x141dddd00: xor r14, r10
    r14 = t154;

    // 0x141dddd03: imul r14, r10
    r14 = t155;

    // 0x141dddd07: mov rcx, r14
    rcx = v5172;

    // 0x141dddd0a: shr rcx, 0x3c
    rcx = t156;

    // 0x141dddd0e: mov r11, r14
    r11 = v5172;

    // 0x141dddd11: shr r11, 0x20
    r11 = t157;

    // 0x141dddd15: shr r11, cl
    r11 = t158;

    // 0x141dddd18: imul rax, rdi
    rax = t159;

    // 0x141dddd1c: xor r11, r14
    r11 = t160;

    // 0x141dddd1f: imul r11, r10
    r11 = t161;

    // 0x141dddd23: xor rax, r11
    rax = t162;

    // 0x141dddd30: mov r10, r12
    r10 = v5114;

    // 0x141dddd33: xor r10, rdi
    r10 = t163;

    // 0x141dddd36: imul r10, rdi
    r10 = t164;

    // 0x141dddd3a: mov rcx, r10
    rcx = v5234;

    // 0x141dddd3d: shr rcx, 0x3c
    rcx = t165;

    // 0x141dddd41: mov r14, r10
    r14 = v5234;

    // 0x141dddd44: shr r14, 0x20
    r14 = t166;

    // 0x141dddd48: shr r14, cl
    r14 = t167;

    // 0x141dddd55: xor rcx, rax
    rcx = t168;

    // 0x141dddd58: xor r14, r10
    r14 = t169;

    // 0x141dddd5b: imul r14, rdi
    r14 = t170;

    // 0x141dddd5f: xor r14, r11
    r14 = t171;

    // 0x141dddd6c: xor rdi, r14
    rdi = t172;

    // 0x141dddd6f: or rdi, rcx
    rdi = t173;

    // 0x141dddd7c: mov r10, r12
    r10 = v5114;

    // 0x141dddd7f: xor r10, rax
    r10 = t174;

    // 0x141dddd82: imul r10, rax
    r10 = t175;

    // 0x141dddd86: mov rcx, r10
    rcx = v5317;

    // 0x141dddd89: shr rcx, 0x3c
    rcx = t176;

    // 0x141dddd8d: mov r14, r10
    r14 = v5317;

    // 0x141dddd90: shr r14, 0x20
    r14 = t177;

    // 0x141dddd94: shr r14, cl
    r14 = t178;

    // 0x141dddd97: xor r14, r10
    r14 = t179;

    // 0x141dddd9a: imul r14, rax
    r14 = t180;

    // 0x141dddd9e: xor r14, r11
    r14 = t181;

    // 0x141ddddab: xor rcx, r14
    rcx = t182;

    // 0x141ddddb1: mov r13, qword ptr [rbp - 0x30]
    r13 = v3339;

    // 0x141ddddc9: or rcx, rdi
    rcx = t183;

    // 0x141ddddcc: sete r10b
    r10 = t184;

    // 0x141ddddda: mov rax, r12
    rax = v5114;

    // 0x141dddddd: xor rax, rdi
    rax = t185;

    // 0x141dddde0: imul rax, rdi
    rax = t186;

    // 0x141dddde4: mov rcx, rax
    rcx = v5428;

    // 0x141dddde7: shr rcx, 0x3c
    rcx = t187;

    // 0x141ddddeb: mov r14, rax
    r14 = v5428;

    // 0x141ddddee: shr r14, 0x20
    r14 = t188;

    // 0x141ddddf2: shr r14, cl
    r14 = t189;

    // 0x141ddddfc: xor r14, rax
    r14 = t190;

    // 0x141ddddff: imul r14, rdi
    r14 = t191;

    // 0x141ddde03: xor r14, r11
    r14 = t192;

    // 0x141ddde14: sub r14, r15
    r14 = t193;

    // 0x141ddde17: sub r14, rsi
    r14 = v5515;

    // 0x141ddde1a: sub r14, r8
    r14 = v5523;

    // 0x141ddde1d: sub r14, r9
    r14 = v5531;

    // 0x141ddde20: sub r14, rbx
    r14 = v5539;

    // 0x141ddde2d: add rsi, r14
    rsi = t194;

    // 0x141ddde30: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3756;

    // 0x141ddde34: lea rax, [r15 + rcx]
    rax = t195;

    // 0x141ddde3f: add rdx, rax
    rdx = v5567;

    // 0x141ddde42: add rdx, r9
    rdx = v5580;

    // 0x141ddde45: add rdx, rbx
    rdx = v5588;

    // 0x141ddde52: add rax, rdx
    rax = t196;

    // 0x141ddde59: add rax, rsi
    rax = v5606;

    // 0x141ddde63: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3797;

    // 0x141ddde67: mov edx, edi
    rdx = t197;

    // 0x141ddde69: and edx, 0xe0615efa
    rdx = t198;

    // 0x141ddde6f: add rdx, rdx
    rdx = t199;

    // 0x141ddde78: add r9, rdi
    r9 = t200;

    // 0x141ddde7b: mov rcx, r9
    rcx = v5660;

    // 0x141ddde7e: sub r9, rdx
    r9 = t201;

    // 0x141ddde8b: mov rbx, r12
    rbx = v5114;

    // 0x141ddde8e: imul rbx, rax
    rbx = t202;

    // 0x141ddde9c: mov r11, r12
    r11 = v5114;

    // 0x141ddde9f: mov rax, r12
    rax = v5114;

    // 0x141dddea2: imul r11, r15
    r11 = t203;

    // 0x141dddeb0: mov rsi, rdi
    rsi = v5637;

    // 0x141dddeb3: and rsi, r8
    rsi = t204;

    // 0x141dddeb6: and rcx, r8
    rcx = t205;

    // 0x141dddeb9: mov rdx, rdi
    rdx = v5637;

    // 0x141dddebc: shr rdx, 0x21
    rdx = t206;

    // 0x141dddec0: shr rdi, 0x20
    rdi = t207;

    // 0x141dddec4: and edi, 0x79a7c71a
    rdi = t208;

    // 0x141dddeca: and r9, r8
    r9 = t209;

    // 0x141ddded3: seta r10b
    r10 = t210;

    // 0x141ddded7: or r10d, edi
    r10 = t211;

    // 0x141dddedd: adc edx, 0
    rdx = t212;

    // 0x141dddee0: sub edx, r10d
    rdx = t213;

    // 0x141dddee3: add edx, 0x7cd3e38d
    rdx = t214;

    // 0x141dddee9: shl rdx, 0x21
    rdx = t215;

    // 0x141dddeed: add r9, r11
    r9 = t216;

    // 0x141dddef0: add r9, rdx
    r9 = t217;

    // 0x141dddefd: mov rdi, r12
    rdi = v5114;

    // 0x141dddf00: xor rdi, rdx
    rdi = t218;

    // 0x141dddf03: imul rdi, rdx
    rdi = t219;

    // 0x141dddf07: mov rcx, rdi
    rcx = v5839;

    // 0x141dddf0a: shr rcx, 0x3c
    rcx = t220;

    // 0x141dddf0e: mov rsi, rdi
    rsi = v5839;

    // 0x141dddf11: shr rsi, 0x20
    rsi = t221;

    // 0x141dddf15: shr rsi, cl
    rsi = t222;

    // 0x141dddf22: mov r10, rax
    r10 = v5690;

    // 0x141dddf25: xor r10, r12
    r10 = t223;

    // 0x141dddf28: imul r10, r12
    r10 = t224;

    // 0x141dddf2c: mov rcx, r10
    rcx = v5879;

    // 0x141dddf2f: shr rcx, 0x3c
    rcx = t225;

    // 0x141dddf33: mov r14, r10
    r14 = v5879;

    // 0x141dddf36: shr r14, 0x20
    r14 = t226;

    // 0x141dddf3a: shr r14, cl
    r14 = t227;

    // 0x141dddf3d: xor rsi, rdi
    rsi = t228;

    // 0x141dddf40: imul rsi, rdx
    rsi = t229;

    // 0x141dddf44: xor r14, r10
    r14 = t230;

    // 0x141dddf47: imul r14, r12
    r14 = t231;

    // 0x141dddf4b: xor r14, rsi
    r14 = t232;

    // 0x141dddf58: xor rcx, r14
    rcx = t233;

    // 0x141dddf65: add rdx, rcx
    rdx = t234;

    // 0x141dddf68: mov r10, qword ptr [rbp - 0x28]
    r10 = v4804;

    // 0x141dddf70: add rbx, r9
    rbx = v5682;

    // 0x141dddf73: sub r11, r9
    r11 = v5692;

    // 0x141dddf76: mov rsi, rdx
    rsi = v5948;

    // 0x141dddf79: and rsi, r8
    rsi = t235;

    // 0x141dddf7c: mov r13, qword ptr [rbp - 0x80]
    r13 = v2792;

    // 0x141dddf80: lea rdi, [rdx + r13]
    rdi = t236;

    // 0x141dddf84: and rdi, r8
    rdi = t237;

    // 0x141dddf87: mov rcx, r13
    rcx = v5987;

    // 0x141dddf8e: shr rdx, 0x21
    rdx = t238;

    // 0x141dddf95: adc edx, ecx
    rdx = t239;

    // 0x141dddf97: shl rdx, 0x21
    rdx = t240;

    // 0x141dddf9b: or rdx, rdi
    rdx = t241;

    // 0x141dddf9e: lea rsi, [r11 + rdx]
    rsi = t242;

    // 0x141dddfac: imul rdx, rdi
    rdx = t243;

    // 0x141dddfb0: add rdx, r11
    rdx = t244;

    // 0x141dddfb6: imul r15, rax
    r15 = t245;

    // 0x141dddfba: sub r15, r9
    r15 = v6068;

    // 0x141dddfbd: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4949;

    // 0x141dddfc5: add rbx, rsi
    rbx = v5962;

    // 0x141dddfc8: sub rdx, rsi
    rdx = v6053;

    // 0x141dddfcb: sub r15, rsi
    r15 = v6072;

    // 0x141dddfce: mov r12, qword ptr [rbp - 0x20]
    r12 = v4967;

    // 0x141dddfd6: add rbx, rdx
    rbx = v6086;

    // 0x141dddfd9: sub r15, rdx
    r15 = v6102;

    // 0x141dddfdc: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5457;

    // 0x141dddfe0: mov r9, rdx
    r9 = v6132;

    // 0x141dddfe3: mov r11, qword ptr [rbp - 0xa8]
    r11 = v5384;

    // 0x141dddfea: or r9, r11
    r9 = v6136;

    // 0x141dddff1: add r15, rbx
    r15 = v6116;

    // 0x141dddff4: mov al, byte ptr [rbp - 0x10]
    rax = t246;

    // 0x141dddff7: or al, byte ptr [rbp - 1]
    rax = t247;

    // 0x141dde007: or rax, r12
    rax = v6179;

    // 0x141dde00a: mov r11, rdi
    r11 = v6080;

    // 0x141dde00d: mov rbx, rdi
    rbx = v6080;

    // 0x141dde010: or rbx, rdx
    rbx = v6132;

    // 0x141dde013: or rbx, rax
    rbx = v6186;

    // 0x141dde028: or r11, r10
    r11 = v5956;

    // 0x141dde039: mov rax, r11
    rax = v6226;

    // 0x141dde040: add rax, rsi
    rax = v6215;

    // 0x141dde051: xor rdx, r14
    rdx = t248;

    // 0x141dde05e: add rsi, rdx
    rsi = t249;

    // 0x141dde061: mov rdx, rsi
    rdx = v6261;

    // 0x141dde064: and rdx, r8
    rdx = t250;

    // 0x141dde067: lea r10, [rsi + r13]
    r10 = t251;

    // 0x141dde06b: and r10, r8
    r10 = t252;

    // 0x141dde06e: mov r8, qword ptr [rbp - 0x50]
    r8 = v3769;

    // 0x141dde072: sub r8, r13
    r8 = t253;

    // 0x141dde075: add r8, 0x38
    r8 = t254;

    // 0x141dde079: imul r8, rbx
    r8 = v6297;

    // 0x141dde081: shr rsi, 0x21
    rsi = t255;

    // 0x141dde088: adc esi, ecx
    rsi = t256;

    // 0x141dde08a: shl rsi, 0x21
    rsi = t257;

    // 0x141dde08e: or rsi, r10
    rsi = t258;

    // 0x141dde091: mov rcx, r13
    rcx = v5987;

    // 0x141dde094: sub rcx, rsi
    rcx = t259;

    // 0x141dde09b: imul rdx, rcx
    rdx = t260;

    // 0x141dde0a3: add rdx, r11
    rdx = v6370;

    // 0x141dde0a6: add rdi, r11
    rdi = v6374;

    // 0x141dde0ad: add rax, rdx
    rax = v6238;

    // 0x141dde0b0: sub rdi, rdx
    rdi = v6386;

    // 0x141dde0b7: add rdi, rax
    rdi = v6398;

    // 0x141dde0ba: mov rax, qword ptr [rbp - 0x58]
    rax = v3782;

    // 0x141dde0be: sub rax, r13
    rax = t261;

    // 0x141dde0c1: add rax, 0x30
    rax = t262;

    // 0x141dde0c5: imul rax, rbx
    rax = v6436;

    // 0x141dde0cd: mov r11, qword ptr [rbp - 0x88]
    r11 = v3812;

    // 0x141dde0d7: setns r8b
    r8 = t263;

    // 0x141dde0e9: mov rsi, r11
    rsi = v6470;

    // 0x141dde0ec: xor rsi, rdx
    rsi = v6477;

    // 0x141dde0f3: mov rcx, rsi
    rcx = v6488;

    // 0x141dde0fa: mov rax, rsi
    rax = v6488;

    // 0x141dde101: shr rax, cl
    rax = v6503;

    // 0x141dde104: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3946;

    // 0x141dde10b: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4022;

    // 0x141dde112: mov r12, qword ptr [rbp - 0x48]
    r12 = v4254;

    // 0x141dde12c: mov r10, r11
    r10 = v6470;

    // 0x141dde12f: xor r10, rsi
    r10 = v6545;

    // 0x141dde136: mov rcx, r10
    rcx = v6556;

    // 0x141dde13d: mov rdx, r10
    rdx = v6556;

    // 0x141dde168: mov r10, r11
    r10 = v6470;

    // 0x141dde16b: xor r10, rax
    r10 = v6612;

    // 0x141dde172: mov rcx, r10
    rcx = v6623;

    // 0x141dde179: mov r12, r10
    r12 = v6623;

    // 0x141dde1a4: xor r11, r10
    r11 = v6679;

    // 0x141dde1ab: mov rcx, r11
    rcx = v6688;

    // 0x141dde1b2: mov r12, r11
    r12 = v6688;

    // 0x141dde1dc: lea edx, [rcx + r8]
    rdx = t264;

    // 0x141dde1e0: or r8b, cl
    r8 = t263;

    // 0x141dde1e3: mov eax, edx
    rax = t264;

    // 0x141dde1e5: sub al, r8b
    rax = t265;

    // 0x141dde1ea: seta cl
    rcx = t266;

    // 0x141dde1ef: sbb cl, 0
    rcx = t267;

    // 0x141dde1f2: mov r8, qword ptr [rbp - 0x88]
    r8 = v3812;

    // 0x141dde20d: shl cl, 5
    rcx = t268;

    // 0x141dde210: and al, 0x1f
    rax = t269;

    // 0x141dde212: or al, cl
    rax = t270;

    // 0x141dde218: mov rcx, r8
    rcx = v6863;

    // 0x141dde21b: movzx r8d, al
    r8 = t271;

    // 0x141dde21f: or r8, rcx
    r8 = v6874;

    // 0x141dde222: mov r11, qword ptr [rbp - 0x90]
    r11 = v3154;

    // 0x141dde229: or r11, qword ptr [rbp - 0xd0]
    r11 = t272;

    // 0x141dde23a: mov r10, qword ptr [rbp - 0x98]
    r10 = v2849;

    // 0x141dde241: mov rdx, r10
    rdx = v6894;

    // 0x141dde244: xor rdx, rax
    rdx = v6892;

    // 0x141dde24b: mov rcx, rdx
    rcx = v6905;

    // 0x141dde252: mov rsi, rdx
    rsi = v6905;

    // 0x141dde26d: mov rdx, r10
    rdx = v6894;

    // 0x141dde270: xor rdx, rax
    rdx = v6945;

    // 0x141dde277: mov rcx, rdx
    rcx = v6956;

    // 0x141dde27a: mov r10, rdx
    r10 = v6956;

    // 0x141dde2c4: imul rcx, r8
    rcx = t273;

    // 0x141dde2c8: add rdx, rcx
    rdx = v7030;

    // 0x141dde2cb: imul rdx, r11
    rdx = t274;

    // 0x141dde2cf: imul r8, rax
    r8 = t275;

    // 0x141dde2d3: add r8, rdx
    r8 = t276;

    // 0x141dde2d6: sub rcx, rdx
    rcx = t277;

    // 0x141dde2d9: mov r12, qword ptr [rbp - 0x60]
    r12 = v3506;

    // 0x141dde2dd: lea rdx, [rcx + r12]
    rdx = t278;

    // 0x141dde2f0: xor r10, r14
    r10 = t279;

    // 0x141dde2f3: lea r11, [rcx + r10]
    r11 = t280;

    // 0x141dde2f7: sub r11, rdx
    r11 = v7083;

    // 0x141dde304: add rsi, r11
    rsi = t281;

    // 0x141dde30c: imul r10, rax
    r10 = t282;

    // 0x141dde310: add r10, rcx
    r10 = t283;

    // 0x141dde313: sub r10, rdx
    r10 = v7111;

    // 0x141dde316: sub r10, rsi
    r10 = v7119;

    // 0x141dde323: add rax, r10
    rax = t284;

    // 0x141dde326: add rcx, qword ptr [rbp - 0x100]
    rcx = v7058;

    // 0x141dde32d: add r8, rdx
    r8 = v7050;

    // 0x141dde330: sub rcx, rdx
    rcx = v7145;

    // 0x141dde333: add r8, rsi
    r8 = v7153;

    // 0x141dde336: sub rcx, rsi
    rcx = v7161;

    // 0x141dde339: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4967;

    // 0x141dde341: add r8, rax
    r8 = v7169;

    // 0x141dde344: sub rcx, rax
    rcx = v7177;

    // 0x141dde34b: add rcx, r8
    rcx = v7191;

    // 0x141dde34e: mov r11, qword ptr [rbp - 0x68]
    r11 = v3797;

    // 0x141dde352: sub r11, r12
    r11 = t285;

    // 0x141dde355: imul r11, rbx
    r11 = v7221;

    // 0x141dde359: add r11, r12
    r11 = t286;

    // 0x141dde36a: sub rax, qword ptr [rbp - 0xb0]
    rax = t287;

    // 0x141dde371: mov r8, qword ptr [rbp - 0x38]
    r8 = v5053;

    // 0x141dde379: mov rbx, rdx
    rbx = v7185;

    // 0x141dde37c: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3756;

    // 0x141dde380: sub rax, r8
    rax = v7250;

    // 0x141dde383: sub rax, rsi
    rax = t288;

    // 0x141dde390: add rdx, rax
    rdx = t289;

    // 0x141dde393: add r8, qword ptr [rbp - 0xb8]
    r8 = v5567;

    // 0x141dde3a4: add rax, r8
    rax = t290;

    // 0x141dde3ab: add rax, rdx
    rax = v7304;

    // 0x141dde3b8: add rdx, qword ptr [rbp - 0xc8]
    rdx = t291;

    // 0x141dde3c4: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3433;

    // 0x141dde3ce: mov r8, rsi
    r8 = v7340;

    // 0x141dde3de: add rsi, rdx
    rsi = v7352;

    // 0x141dde3e1: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4765;

    // 0x141dde3e8: or rdx, qword ptr [rbp - 0xf0]
    rdx = t292;

    // 0x141dde3ef: or rdx, qword ptr [rbp - 0x40]
    rdx = t293;

    // 0x141dde3f3: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6305;

    // 0x141dde3f7: lea rdx, [r13 + rdx - 0x38]
    rdx = t294;

    // 0x141dde3fc: mov r8, qword ptr [rbp - 0x58]
    r8 = v6444;

    // 0x141dde400: lea r8, [r13 + r8 - 0x30]
    r8 = t295;

    // 0x141dde405: mov r12, qword ptr [rbp - 0xf8]
    r12 = v3572;

    // 0x141dde40c: mov r14, qword ptr [rbp - 0xc0]
    r14 = v5618;

    // 0x141dde451: setne al
    rax = t296;

    // 0x141dde454: or al, byte ptr [rbp - 1]
    rax = t297;

    // 0x141dde457: and al, byte ptr [rbp - 0x10]
    rax = t298;

    // 0x141dde45a: movzx eax, al
    rax = t299;

    // 0x141dde45d: or eax, ebx
    rax = t299;

    // 0x141dde470: imul rdx, rax
    rdx = t300;

    // 0x141dde47e: imul rcx, rax
    rcx = t301;

    // 0x141dde48c: add rax, rcx
    rax = t302;

    // 0x141dde493: add rdx, r10
    rdx = t303;

    // 0x141dde496: add rdx, rax
    rdx = v7556;

    // 0x141dde4a3: add rax, rdx
    rax = t304;

    // 0x141dde4a6: add rax, r14
    rax = t305;

    // 0x141dde4b0: pop rbp
    rbp = v2057;

    // 0x1425a3b1f: mov rbp, rsp
    rbp = v7603;

    // 0x1425a3b26: mov r9, qword ptr [r12 + 0xa8]
    r9 = v6418;

    // 0x1425a3b2e: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x1425a3b36: mov rsi, qword ptr [r12 + 0x198]
    rsi = v7316;

    // 0x1425a3b5a: mov rcx, rdi
    rcx = v7633;

    // 0x1425a3b84: mov rdx, rsi
    rdx = v7629;

    // 0x1425a3b8a: seta al
    rax = t306;

    // 0x1425a3b97: xor rsi, rdx
    rsi = t307;

    // 0x1425a3b9a: mov r15, rdx
    r15 = v7714;

    // 0x1425a3bab: mov r10, r11
    r10 = v7627;

    // 0x1425a3bae: xor r10, r8
    r10 = t308;

    // 0x1425a3bb1: imul r10, r8
    r10 = t309;

    // 0x1425a3bb5: mov rcx, r10
    rcx = v7759;

    // 0x1425a3bb8: shr rcx, 0x3c
    rcx = t310;

    // 0x1425a3bbc: mov rdx, r10
    rdx = v7759;

    // 0x1425a3bbf: shr rdx, 0x20
    rdx = t311;

    // 0x1425a3bc3: shr rdx, cl
    rdx = t312;

    // 0x1425a3bd0: add rcx, rsi
    rcx = t313;

    // 0x1425a3bd7: xor rdx, r10
    rdx = t314;

    // 0x1425a3bda: imul rdx, r8
    rdx = t315;

    // 0x1425a3be8: mov r8, r11
    r8 = v7627;

    // 0x1425a3beb: xor r8, rsi
    r8 = t316;

    // 0x1425a3bee: imul r8, rsi
    r8 = t317;

    // 0x1425a3bf2: mov rcx, r8
    rcx = v7831;

    // 0x1425a3bf5: shr rcx, 0x3c
    rcx = t318;

    // 0x1425a3bf9: mov rbx, r8
    rbx = v7831;

    // 0x1425a3bfc: shr rbx, 0x20
    rbx = t319;

    // 0x1425a3c00: shr rbx, cl
    rbx = t320;

    // 0x1425a3c03: xor rbx, r8
    rbx = t321;

    // 0x1425a3c06: imul rbx, rsi
    rbx = t322;

    // 0x1425a3c0a: xor rdx, rbx
    rdx = t323;

    // 0x1425a3c17: mov r10, r11
    r10 = v7627;

    // 0x1425a3c1a: xor r10, r8
    r10 = t324;

    // 0x1425a3c1d: imul r10, r8
    r10 = t325;

    // 0x1425a3c21: mov rcx, r10
    rcx = v7889;

    // 0x1425a3c24: shr rcx, 0x3c
    rcx = t326;

    // 0x1425a3c28: mov rsi, r10
    rsi = v7889;

    // 0x1425a3c2b: shr rsi, 0x20
    rsi = t327;

    // 0x1425a3c2f: shr rsi, cl
    rsi = t328;

    // 0x1425a3c3c: add r14, rdx
    r14 = t329;

    // 0x1425a3c3f: xor rsi, r10
    rsi = t330;

    // 0x1425a3c42: imul rsi, r8
    rsi = t331;

    // 0x1425a3c46: xor rsi, rbx
    rsi = t332;

    // 0x1425a3c53: mov r8, r11
    r8 = v7627;

    // 0x1425a3c56: xor r8, rdx
    r8 = t333;

    // 0x1425a3c59: imul r8, rdx
    r8 = t334;

    // 0x1425a3c5d: mov rcx, r8
    rcx = v7957;

    // 0x1425a3c60: shr rcx, 0x3c
    rcx = t335;

    // 0x1425a3c64: mov r10, r8
    r10 = v7957;

    // 0x1425a3c67: shr r10, 0x20
    r10 = t336;

    // 0x1425a3c6b: shr r10, cl
    r10 = t337;

    // 0x1425a3c78: xor rcx, rsi
    rcx = t338;

    // 0x1425a3c7b: xor r10, r8
    r10 = t339;

    // 0x1425a3c7e: imul r10, rdx
    r10 = t340;

    // 0x1425a3c82: xor r10, rbx
    r10 = t341;

    // 0x1425a3c8f: xor rsi, r10
    rsi = t342;

    // 0x1425a3c99: imul r10, rax
    r10 = t343;

    // 0x1425a3c9f: or rsi, rcx
    rsi = t344;

    // 0x1425a3ca2: sete dl
    rdx = t345;

    // 0x1425a3caf: xor r11, rsi
    r11 = t346;

    // 0x1425a3cb2: imul r11, rsi
    r11 = t347;

    // 0x1425a3cb6: mov rcx, r11
    rcx = v8061;

    // 0x1425a3cb9: shr rcx, 0x3c
    rcx = t348;

    // 0x1425a3cbd: mov r8, r11
    r8 = v8061;

    // 0x1425a3cc0: shr r8, 0x20
    r8 = t349;

    // 0x1425a3cc4: shr r8, cl
    r8 = t350;

    // 0x1425a3cc7: xor r8, r11
    r8 = t351;

    // 0x1425a3cca: imul r8, rsi
    r8 = t352;

    // 0x1425a3cce: xor r8, rbx
    r8 = t353;

    // 0x1425a3ce1: sete r11b
    r11 = t354;

    // 0x1425a3cef: mov r8, r9
    r8 = v7625;

    // 0x1425a3cf9: mov rcx, r8
    rcx = v8138;

    // 0x1425a3d00: mov rbx, r8
    rbx = v8138;

    // 0x1425a3d0a: and r11d, edx
    r11 = t355;

    // 0x1425a3d0d: imul r11, r14
    r11 = t356;

    // 0x1425a3d22: mov r8, r9
    r8 = v7625;

    // 0x1425a3d2c: mov rcx, r8
    rcx = v8201;

    // 0x1425a3d33: mov rdx, r8
    rdx = v8201;

    // 0x1425a3d51: mov r8, r9
    r8 = v7625;

    // 0x1425a3d5b: mov rcx, r8
    rcx = v8259;

    // 0x1425a3d62: mov r14, r8
    r14 = v8259;

    // 0x1425a3d90: mov rsi, qword ptr [r12]
    rsi = v7394;

    // 0x1425a3d94: add rsi, r11
    rsi = t357;

    // 0x1425a3d9b: mov esi, r15d
    rsi = t358;

    // 0x1425a3d9e: and esi, eax
    rsi = t359;

    // 0x1425a3db0: mov r15, r9
    r15 = v7625;

    // 0x1425a3db3: mov r14, r9
    r14 = v7625;

    // 0x1425a3dbd: mov rcx, r15
    rcx = v8378;

    // 0x1425a3dc4: mov r13, r15
    r13 = v8378;

    // 0x1425a3df4: mov rdx, r8
    rdx = v8453;

    // 0x1425a3df7: or rdx, rsi
    rdx = v8349;

    // 0x1425a3e04: imul rax, rdx
    rax = t360;

    // 0x1425a3e12: add r13, rax
    r13 = t361;

    // 0x1425a3e15: imul r13, qword ptr [r12 + 8]
    r13 = t362;

    // 0x1425a3e25: imul rcx, rdx
    rcx = t363;

    // 0x1425a3e33: add rax, rcx
    rax = t364;

    // 0x1425a3e36: imul rax, qword ptr [r12 + 0xf0]
    rax = t365;

    // 0x1425a3e3f: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x1425a3e47: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7790;

    // 0x1425a3e59: sub rdi, r11
    rdi = t366;

    // 0x1425a3e5c: imul rdi, rsi
    rdi = t367;

    // 0x1425a3e71: mov rcx, r9
    rcx = v8547;

    // 0x1425a3e78: mov r10, r9
    r10 = v8547;

    // 0x1425a3e8c: sub r10, r11
    r10 = t368;

    // 0x1425a3e8f: sub r10, rdi
    r10 = t369;

    // 0x1425a3e9c: add rsi, r10
    rsi = t370;

    // 0x1425a3eb1: mov r9, qword ptr [rbp - 8]
    r9 = v8326;

    // 0x1425a3eb5: add rdi, r9
    rdi = t371;

    // 0x1425a3ec2: add rcx, rdi
    rcx = t372;

    // 0x1425a3ec5: add rcx, rsi
    rcx = v8642;

    // 0x1425a3ed1: imul r8, rdx
    r8 = t373;

    // 0x1425a3ed5: add r8, qword ptr [rbp - 0x20]
    r8 = t374;

    // 0x1425a3ef3: xor rax, qword ptr [rbp - 0x10]
    rax = t375;

    // 0x1425a3f01: add rsi, rax
    rsi = t376;

    // 0x1425a3f19: add rax, r9
    rax = t377;

    // 0x1425a3f2e: imul rax, rdx
    rax = t378;

    // 0x1425a3f32: add rax, r15
    rax = t379;

    // 0x1425a3f3f: add rdx, rax
    rdx = t380;

    // 0x1425a3f42: add rdx, rcx
    rdx = t381;

    // 0x1425a3f49: pop rbp
    rbp = v7598;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v8725;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v8754;

    // 0x14038d534: mov rsp, r12
    rsp = v7392;

    // 0x14038d537: lea rdx, [r12 + rax]
    rdx = t382;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t383;
    zmm0 = t384;
    zmm0 = t385;
    zmm0 = t386;
    zmm0 = t387;
    zmm0 = t388;
    zmm0 = t389;
    zmm0 = t390;
    zmm0 = t391;
    zmm0 = t392;
    zmm0 = t393;
    zmm0 = t394;

    // 0x14038d54f: add rsp, rax
    rsp = t395;

    // 0x14038d56b: mov r12, rsp
    r12 = v9627;

    // 0x14038d56e: and rsp, 0xfffffffffffffff0
    rsp = t396;

    // 0x14038d572: sub rsp, 8
    rsp = t397;

    // 0x140f47f38: mov rax, qword ptr [r12]
    rax = v8650;

    // 0x140f47f46: add rcx, rax
    rcx = t398;

    // 0x140f47f57: add rdx, rax
    rdx = t399;

    // 0x140f47f62: add rcx, qword ptr [r12 + 0xc0]
    rcx = t400;

    // 0x140f47f74: add rax, rcx
    rax = t401;

    // 0x1425a3b1e: push rbp
    rsp = t402;

    // 0x1425a3b1f: mov rbp, rsp
    rbp = v9719;

    // 0x1425a3b22: sub rsp, 0x28
    rsp = t403;

    // 0x1425a3b26: mov r9, qword ptr [r12 + 0xa8]
    r9 = v8684;

    // 0x1425a3b2e: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x1425a3b36: mov rsi, qword ptr [r12 + 0x198]
    rsi = v9680;

    // 0x1425a3b48: imul rdi, r9
    rdi = t404;

    // 0x1425a3b5a: mov rcx, rdi
    rcx = v9749;

    // 0x1425a3b5d: and rcx, rax
    rcx = t405;

    // 0x1425a3b60: lea rdx, [rdi + 0x50]
    rdx = t406;

    // 0x1425a3b64: and rdx, rax
    rdx = t407;

    // 0x1425a3b67: shr rdi, 0x24
    rdi = t408;

    // 0x1425a3b6e: adc edi, 0
    rdi = t409;

    // 0x1425a3b71: shl rdi, 0x24
    rdi = t410;

    // 0x1425a3b75: or rdi, rdx
    rdi = t411;

    // 0x1425a3b84: mov rdx, rsi
    rdx = v9745;

    // 0x1425a3b8a: seta al
    rax = t412;

    // 0x1425a3b97: xor rsi, rdx
    rsi = t413;

    // 0x1425a3b9a: mov r15, rdx
    r15 = v9831;

    // 0x1425a3bab: mov r10, r11
    r10 = v9743;

    // 0x1425a3bae: xor r10, r8
    r10 = t414;

    // 0x1425a3bb1: imul r10, r8
    r10 = t415;

    // 0x1425a3bb5: mov rcx, r10
    rcx = v9876;

    // 0x1425a3bb8: shr rcx, 0x3c
    rcx = t416;

    // 0x1425a3bbc: mov rdx, r10
    rdx = v9876;

    // 0x1425a3bbf: shr rdx, 0x20
    rdx = t417;

    // 0x1425a3bc3: shr rdx, cl
    rdx = t418;

    // 0x1425a3bd0: add rcx, rsi
    rcx = t419;

    // 0x1425a3bd7: xor rdx, r10
    rdx = t420;

    // 0x1425a3bda: imul rdx, r8
    rdx = t421;

    // 0x1425a3be8: mov r8, r11
    r8 = v9743;

    // 0x1425a3beb: xor r8, rsi
    r8 = t422;

    // 0x1425a3bee: imul r8, rsi
    r8 = t423;

    // 0x1425a3bf2: mov rcx, r8
    rcx = v9948;

    // 0x1425a3bf5: shr rcx, 0x3c
    rcx = t424;

    // 0x1425a3bf9: mov rbx, r8
    rbx = v9948;

    // 0x1425a3bfc: shr rbx, 0x20
    rbx = t425;

    // 0x1425a3c00: shr rbx, cl
    rbx = t426;

    // 0x1425a3c03: xor rbx, r8
    rbx = t427;

    // 0x1425a3c06: imul rbx, rsi
    rbx = t428;

    // 0x1425a3c0a: xor rdx, rbx
    rdx = t429;

    // 0x1425a3c17: mov r10, r11
    r10 = v9743;

    // 0x1425a3c1a: xor r10, r8
    r10 = t430;

    // 0x1425a3c1d: imul r10, r8
    r10 = t431;

    // 0x1425a3c21: mov rcx, r10
    rcx = v10006;

    // 0x1425a3c24: shr rcx, 0x3c
    rcx = t432;

    // 0x1425a3c28: mov rsi, r10
    rsi = v10006;

    // 0x1425a3c2b: shr rsi, 0x20
    rsi = t433;

    // 0x1425a3c2f: shr rsi, cl
    rsi = t434;

    // 0x1425a3c3c: add r14, rdx
    r14 = t435;

    // 0x1425a3c3f: xor rsi, r10
    rsi = t436;

    // 0x1425a3c42: imul rsi, r8
    rsi = t437;

    // 0x1425a3c46: xor rsi, rbx
    rsi = t438;

    // 0x1425a3c53: mov r8, r11
    r8 = v9743;

    // 0x1425a3c56: xor r8, rdx
    r8 = t439;

    // 0x1425a3c59: imul r8, rdx
    r8 = t440;

    // 0x1425a3c5d: mov rcx, r8
    rcx = v10074;

    // 0x1425a3c60: shr rcx, 0x3c
    rcx = t441;

    // 0x1425a3c64: mov r10, r8
    r10 = v10074;

    // 0x1425a3c67: shr r10, 0x20
    r10 = t442;

    // 0x1425a3c6b: shr r10, cl
    r10 = t443;

    // 0x1425a3c78: xor rcx, rsi
    rcx = t444;

    // 0x1425a3c7b: xor r10, r8
    r10 = t445;

    // 0x1425a3c7e: imul r10, rdx
    r10 = t446;

    // 0x1425a3c82: xor r10, rbx
    r10 = t447;

    // 0x1425a3c8f: xor rsi, r10
    rsi = t448;

    // 0x1425a3c92: lea r10, [rbp - 0x28]
    r10 = t449;

    // 0x1425a3c96: sub r10, rdi
    r10 = t450;

    // 0x1425a3c99: imul r10, rax
    r10 = t451;

    // 0x1425a3c9f: or rsi, rcx
    rsi = t452;

    // 0x1425a3ca2: sete dl
    rdx = t453;

    // 0x1425a3caf: xor r11, rsi
    r11 = t454;

    // 0x1425a3cb2: imul r11, rsi
    r11 = t455;

    // 0x1425a3cb6: mov rcx, r11
    rcx = v10178;

    // 0x1425a3cb9: shr rcx, 0x3c
    rcx = t456;

    // 0x1425a3cbd: mov r8, r11
    r8 = v10178;

    // 0x1425a3cc0: shr r8, 0x20
    r8 = t457;

    // 0x1425a3cc4: shr r8, cl
    r8 = t458;

    // 0x1425a3cc7: xor r8, r11
    r8 = t459;

    // 0x1425a3cca: imul r8, rsi
    r8 = t460;

    // 0x1425a3cce: xor r8, rbx
    r8 = t461;

    // 0x1425a3ce1: sete r11b
    r11 = t462;

    // 0x1425a3cef: mov r8, r9
    r8 = v9741;

    // 0x1425a3cf2: xor r8, rsi
    r8 = t463;

    // 0x1425a3cf5: imul r8, rsi
    r8 = t464;

    // 0x1425a3cf9: mov rcx, r8
    rcx = v10255;

    // 0x1425a3cfc: shr rcx, 0x3c
    rcx = t465;

    // 0x1425a3d00: mov rbx, r8
    rbx = v10255;

    // 0x1425a3d03: shr rbx, 0x20
    rbx = t466;

    // 0x1425a3d07: shr rbx, cl
    rbx = t467;

    // 0x1425a3d0a: and r11d, edx
    r11 = t468;

    // 0x1425a3d0d: imul r11, r14
    r11 = t469;

    // 0x1425a3d11: xor rbx, r8
    rbx = t470;

    // 0x1425a3d14: imul rbx, rsi
    rbx = t471;

    // 0x1425a3d22: mov r8, r9
    r8 = v9741;

    // 0x1425a3d25: xor r8, rsi
    r8 = t472;

    // 0x1425a3d28: imul r8, rsi
    r8 = t473;

    // 0x1425a3d2c: mov rcx, r8
    rcx = v10318;

    // 0x1425a3d2f: shr rcx, 0x3c
    rcx = t474;

    // 0x1425a3d33: mov rdx, r8
    rdx = v10318;

    // 0x1425a3d36: shr rdx, 0x20
    rdx = t475;

    // 0x1425a3d3a: shr rdx, cl
    rdx = t476;

    // 0x1425a3d3d: xor rdx, r8
    rdx = t477;

    // 0x1425a3d40: imul rdx, rsi
    rdx = t478;

    // 0x1425a3d44: xor rdx, rbx
    rdx = t479;

    // 0x1425a3d51: mov r8, r9
    r8 = v9741;

    // 0x1425a3d54: xor r8, rsi
    r8 = t480;

    // 0x1425a3d57: imul r8, rsi
    r8 = t481;

    // 0x1425a3d5b: mov rcx, r8
    rcx = v10376;

    // 0x1425a3d5e: shr rcx, 0x3c
    rcx = t482;

    // 0x1425a3d62: mov r14, r8
    r14 = v10376;

    // 0x1425a3d65: shr r14, 0x20
    r14 = t483;

    // 0x1425a3d69: shr r14, cl
    r14 = t484;

    // 0x1425a3d76: xor rcx, rdx
    rcx = t485;

    // 0x1425a3d79: xor r14, r8
    r14 = t486;

    // 0x1425a3d7c: imul r14, rsi
    r14 = t487;

    // 0x1425a3d80: xor r14, rbx
    r14 = t488;

    // 0x1425a3d8d: xor rdx, r14
    rdx = t489;

    // 0x1425a3d90: mov rsi, qword ptr [r12]
    rsi = v9659;

    // 0x1425a3d94: add rsi, r11
    rsi = t490;

    // 0x1425a3d9b: mov esi, r15d
    rsi = t491;

    // 0x1425a3d9e: and esi, eax
    rsi = t492;

    // 0x1425a3da0: or rdx, rcx
    rdx = t493;

    // 0x1425a3da3: sete dl
    rdx = t494;

    // 0x1425a3db0: mov r15, r9
    r15 = v9741;

    // 0x1425a3db3: mov r14, r9
    r14 = v9741;

    // 0x1425a3db6: xor r15, r8
    r15 = t495;

    // 0x1425a3db9: imul r15, r8
    r15 = t496;

    // 0x1425a3dbd: mov rcx, r15
    rcx = v10495;

    // 0x1425a3dc0: shr rcx, 0x3c
    rcx = t497;

    // 0x1425a3dc4: mov r13, r15
    r13 = v10495;

    // 0x1425a3dc7: shr r13, 0x20
    r13 = t498;

    // 0x1425a3dcb: shr r13, cl
    r13 = t499;

    // 0x1425a3dce: xor r13, r15
    r13 = t500;

    // 0x1425a3dd1: imul r13, r8
    r13 = t501;

    // 0x1425a3dd5: and al, dl
    rax = t502;

    // 0x1425a3dd7: xor r13, rbx
    r13 = t503;

    // 0x1425a3dea: sete r8b
    r8 = t504;

    // 0x1425a3dee: movzx eax, al
    rax = t505;

    // 0x1425a3df1: and r8d, eax
    r8 = t506;

    // 0x1425a3df4: mov rdx, r8
    rdx = v10573;

    // 0x1425a3df7: or rdx, rsi
    rdx = t507;

    // 0x1425a3e04: imul rax, rdx
    rax = t508;

    // 0x1425a3e12: add r13, rax
    r13 = t509;

    // 0x1425a3e15: imul r13, qword ptr [r12 + 8]
    r13 = t510;

    // 0x1425a3e25: imul rcx, rdx
    rcx = t511;

    // 0x1425a3e33: add rax, rcx
    rax = t512;

    // 0x1425a3e36: imul rax, qword ptr [r12 + 0xf0]
    rax = t513;

    // 0x1425a3e47: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9907;

    // 0x1425a3e59: sub rdi, r11
    rdi = t514;

    // 0x1425a3e5c: imul rdi, rsi
    rdi = t515;

    // 0x1425a3e6a: xor r9, rsi
    r9 = t516;

    // 0x1425a3e6d: imul r9, rsi
    r9 = t517;

    // 0x1425a3e71: mov rcx, r9
    rcx = v10667;

    // 0x1425a3e74: shr rcx, 0x3c
    rcx = t518;

    // 0x1425a3e78: mov r10, r9
    r10 = v10667;

    // 0x1425a3e7b: shr r10, 0x20
    r10 = t519;

    // 0x1425a3e7f: shr r10, cl
    r10 = t520;

    // 0x1425a3e82: xor r10, r9
    r10 = t521;

    // 0x1425a3e85: imul r10, rsi
    r10 = t522;

    // 0x1425a3e89: xor r10, rbx
    r10 = t523;

    // 0x1425a3e8c: sub r10, r11
    r10 = t524;

    // 0x1425a3e8f: sub r10, rdi
    r10 = t525;

    // 0x1425a3e9c: add rsi, r10
    rsi = t526;

    // 0x1425a3e9f: imul rsi, r8
    rsi = t527;

    // 0x1425a3ead: imul r8, r14
    r8 = t528;

    // 0x1425a3eb1: mov r9, qword ptr [rbp - 8]
    r9 = v10443;

    // 0x1425a3eb5: add rdi, r9
    rdi = t529;

    // 0x1425a3ec2: add rcx, rdi
    rcx = t530;

    // 0x1425a3ec5: add rcx, rsi
    rcx = t531;

    // 0x1425a3ed1: imul r8, rdx
    r8 = t532;

    // 0x1425a3ed5: add r8, qword ptr [rbp - 0x20]
    r8 = t533;

    // 0x1425a3ef3: xor rax, qword ptr [rbp - 0x10]
    rax = t534;

    // 0x1425a3f01: add rsi, rax
    rsi = t535;

    // 0x1425a3f19: add rax, r9
    rax = t536;

    // 0x1425a3f2e: imul rax, rdx
    rax = t537;

    // 0x1425a3f32: add rax, r15
    rax = t538;

    // 0x1425a3f3f: add rdx, rax
    rdx = t539;

    // 0x1425a3f42: add rdx, rcx
    rdx = t540;

    // 0x1425a3f45: add rsp, 0x28
    rsp = t541;

    // 0x1425a3f49: pop rbp
    rbp = v8813;
    rsp = t542;

    // 0x140425277: mov rsp, r12
    rsp = v9636;

    // 0x14042527a: call 0x14038d18e
    rsp = t543;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10605;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7386;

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
    r9 = v7390;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10625;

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
    rdx = v7233;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d273: ret
    rsp = t544;

    // 0x14042527f: lea rsp, [rsp + 0x1c0]
    rsp = t545;

    // 0x140425287: ret
    rsp = t546;

    // 0x140395376: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x53;
    *(uint64_t*)0x7fff001fee38 = 0x14039537b;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t547;
    *(uint8_t*)0x7fff001fee4e = t548;
    *(uint8_t*)0x7fff001fee4d = t549;
    *(uint8_t*)0x7fff001fee4c = t550;
    *(uint8_t*)0x7fff001fee4b = t551;
    *(uint8_t*)0x7fff001fee4a = t552;
    *(uint8_t*)0x7fff001fee49 = t553;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t554;
    *(uint8_t*)0x7fff001fee76 = t555;
    *(uint8_t*)0x7fff001fee75 = t556;
    *(uint8_t*)0x7fff001fee74 = t557;
    *(uint8_t*)0x7fff001fee73 = t558;
    *(uint8_t*)0x7fff001fee72 = t559;
    *(uint8_t*)0x7fff001fee71 = t560;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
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
    *(uint8_t*)0x7fff001fee97 = t561;
    *(uint8_t*)0x7fff001fee96 = t562;
    *(uint8_t*)0x7fff001fee95 = t563;
    *(uint8_t*)0x7fff001fee94 = t564;
    *(uint8_t*)0x7fff001fee93 = t565;
    *(uint8_t*)0x7fff001fee92 = t566;
    *(uint8_t*)0x7fff001fee91 = t567;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t568;
    *(uint8_t*)0x7fff001feece = t569;
    *(uint8_t*)0x7fff001feecd = t570;
    *(uint8_t*)0x7fff001feecc = t571;
    *(uint8_t*)0x7fff001feecb = t572;
    *(uint8_t*)0x7fff001feeca = t573;
    *(uint8_t*)0x7fff001feec9 = t574;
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
    *(uint8_t*)0x7fff001fee27 = t575;
    *(uint8_t*)0x7fff001fee26 = t576;
    *(uint8_t*)0x7fff001fee25 = t577;
    *(uint8_t*)0x7fff001fee24 = t578;
    *(uint8_t*)0x7fff001fee23 = t579;
    *(uint8_t*)0x7fff001fee22 = t580;
    *(uint8_t*)0x7fff001fee21 = t581;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t582;
    *(uint8_t*)0x7fff001fef2e = t583;
    *(uint8_t*)0x7fff001fef2d = t584;
    *(uint8_t*)0x7fff001fef2c = t585;
    *(uint8_t*)0x7fff001fef2b = t586;
    *(uint8_t*)0x7fff001fef2a = t587;
    *(uint8_t*)0x7fff001fef29 = t588;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t589;
    *(uint8_t*)0x7fff001fef3e = t590;
    *(uint8_t*)0x7fff001fef3d = t591;
    *(uint8_t*)0x7fff001fef3c = t592;
    *(uint8_t*)0x7fff001fef3b = t593;
    *(uint8_t*)0x7fff001fef3a = t594;
    *(uint8_t*)0x7fff001fef39 = t595;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t596;
    *(uint8_t*)0x7fff001fef46 = t597;
    *(uint8_t*)0x7fff001fef45 = t598;
    *(uint8_t*)0x7fff001fef44 = t599;
    *(uint8_t*)0x7fff001fef43 = t600;
    *(uint8_t*)0x7fff001fef42 = t601;
    *(uint8_t*)0x7fff001fef41 = t602;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t603;
    *(uint8_t*)0x7fff001fef66 = t604;
    *(uint8_t*)0x7fff001fef65 = t605;
    *(uint8_t*)0x7fff001fef64 = t606;
    *(uint8_t*)0x7fff001fef63 = t607;
    *(uint8_t*)0x7fff001fef62 = t608;
    *(uint8_t*)0x7fff001fef61 = t609;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t610;
    *(uint8_t*)0x7fff001fef96 = t611;
    *(uint8_t*)0x7fff001fef95 = t612;
    *(uint8_t*)0x7fff001fef94 = t613;
    *(uint8_t*)0x7fff001fef93 = t614;
    *(uint8_t*)0x7fff001fef92 = t615;
    *(uint8_t*)0x7fff001fef91 = t616;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t617;
    *(uint8_t*)0x7fff001fef9e = t618;
    *(uint8_t*)0x7fff001fef9d = t619;
    *(uint8_t*)0x7fff001fef9c = t620;
    *(uint8_t*)0x7fff001fef9b = t621;
    *(uint8_t*)0x7fff001fef9a = t622;
    *(uint8_t*)0x7fff001fef99 = t623;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t624;
    *(uint8_t*)0x7fff001fefb6 = t625;
    *(uint8_t*)0x7fff001fefb5 = t626;
    *(uint8_t*)0x7fff001fefb4 = t627;
    *(uint8_t*)0x7fff001fefb3 = t628;
    *(uint8_t*)0x7fff001fefb2 = t629;
    *(uint8_t*)0x7fff001fefb1 = t630;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140395385: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414ee339: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414ee34a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ddd513: push rbp
    *(uint8_t*)0x7fff001fee37 = t603;
    *(uint8_t*)0x7fff001fee36 = t604;
    *(uint8_t*)0x7fff001fee35 = t605;
    *(uint8_t*)0x7fff001fee34 = t606;
    *(uint8_t*)0x7fff001fee33 = t607;
    *(uint8_t*)0x7fff001fee32 = t608;
    *(uint8_t*)0x7fff001fee31 = t609;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ddd52e: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2794;

    // 0x141ddd557: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2820;

    // 0x141ddd5e6: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2849;

    // 0x141ddd60f: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2953;

    // 0x141ddd661: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ddd672: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3154;

    // 0x141ddd687: cmp r14, rax
    *(bytes<0>*)<sym> = 0xd2f319a9446f4e45;

    // 0x141ddd69d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd2f319a9446f4e46;

    // 0x141ddd6a7: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3211;

    // 0x141ddd6c4: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x141ddd6ff: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x91c656e55a36a0be;

    // 0x141ddd709: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3339;

    // 0x141ddd71d: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3364;

    // 0x141ddd72b: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x7e;
    *(uint8_t*)0x7fff001fedc6 = 0x2c;
    *(uint8_t*)0x7fff001fedc5 = 0x83;
    *(uint8_t*)0x7fff001fedc4 = 0x47;
    *(uint8_t*)0x7fff001fedc3 = 0xaa;
    *(uint8_t*)0x7fff001fedc2 = 0xfb;
    *(uint8_t*)0x7fff001fedc1 = 0x42;
    *(uint64_t*)0x7fff001fedc0 = v3209;

    // 0x141ddd73f: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3405;

    // 0x141ddd758: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3433;

    // 0x141ddd782: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3487;

    // 0x141ddd803: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t631;
    *(uint8_t*)0x7fff001fedd6 = t632;
    *(uint8_t*)0x7fff001fedd5 = t633;
    *(uint8_t*)0x7fff001fedd4 = t634;
    *(uint8_t*)0x7fff001fedd3 = t635;
    *(uint8_t*)0x7fff001fedd2 = t636;
    *(uint8_t*)0x7fff001fedd1 = t637;
    *(uint64_t*)0x7fff001fedd0 = v3506;

    // 0x141ddd829: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t638;
    *(uint8_t*)0x7fff001fedfe = t639;
    *(uint8_t*)0x7fff001fedfd = t640;
    *(uint8_t*)0x7fff001fedfc = t641;
    *(uint8_t*)0x7fff001fedfb = t642;
    *(uint8_t*)0x7fff001fedfa = t643;
    *(uint8_t*)0x7fff001fedf9 = t644;
    *(uint64_t*)0x7fff001fedf8 = v3597;

    // 0x141ddd84c: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v3572;

    // 0x141ddd856: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x67;
    *(uint8_t*)0x7fff001fedbe = 0x96;
    *(uint8_t*)0x7fff001fedbd = 0x8;
    *(uint8_t*)0x7fff001fedbc = 0x13;
    *(uint8_t*)0x7fff001fedbb = 0x96;
    *(uint8_t*)0x7fff001fedba = 0x2b;
    *(uint8_t*)0x7fff001fedb9 = 0x56;
    *(uint64_t*)0x7fff001fedb8 = v3756;

    // 0x141ddd85e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t645;
    *(uint8_t*)0x7fff001fede6 = t646;
    *(uint8_t*)0x7fff001fede5 = t647;
    *(uint8_t*)0x7fff001fede4 = t648;
    *(uint8_t*)0x7fff001fede3 = t649;
    *(uint8_t*)0x7fff001fede2 = t650;
    *(uint8_t*)0x7fff001fede1 = t651;
    *(uint64_t*)0x7fff001fede0 = v3769;

    // 0x141ddd869: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t652;
    *(uint8_t*)0x7fff001fedde = t653;
    *(uint8_t*)0x7fff001feddd = t654;
    *(uint8_t*)0x7fff001feddc = t655;
    *(uint8_t*)0x7fff001feddb = t656;
    *(uint8_t*)0x7fff001fedda = t657;
    *(uint8_t*)0x7fff001fedd9 = t658;
    *(uint64_t*)0x7fff001fedd8 = v3782;

    // 0x141ddd87b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t659;
    *(uint8_t*)0x7fff001fedce = t660;
    *(uint8_t*)0x7fff001fedcd = t661;
    *(uint8_t*)0x7fff001fedcc = t662;
    *(uint8_t*)0x7fff001fedcb = t663;
    *(uint8_t*)0x7fff001fedca = t664;
    *(uint8_t*)0x7fff001fedc9 = t665;
    *(uint64_t*)0x7fff001fedc8 = v3797;

    // 0x141ddd88d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3812;

    // 0x141ddd8c2: mov qword ptr [rbx + r9], rcx
    *(uint64_t*)0x7fff001fed20 = v3867;

    // 0x141ddd8da: cmp r15, rax
    *(bytes<0>*)<sym> = t666;

    // 0x141ddd8e5: and eax, r13d
    *(bytes<0>*)<sym> = t667;

    // 0x141ddd900: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t668;
    *(uint8_t*)0x7fff001fed4e = t669;
    *(uint8_t*)0x7fff001fed4d = t670;
    *(uint8_t*)0x7fff001fed4c = t671;
    *(uint8_t*)0x7fff001fed4b = t672;
    *(uint8_t*)0x7fff001fed4a = t673;
    *(uint8_t*)0x7fff001fed49 = t674;
    *(uint64_t*)0x7fff001fed48 = v3946;

    // 0x141ddd955: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x6c;
    *(uint8_t*)0x7fff001fed5e = 0xab;
    *(uint8_t*)0x7fff001fed5d = 0xa7;
    *(uint8_t*)0x7fff001fed5c = 0x6a;
    *(uint8_t*)0x7fff001fed5b = 0xc1;
    *(uint8_t*)0x7fff001fed5a = 0xac;
    *(uint8_t*)0x7fff001fed59 = 0xf5;
    *(uint64_t*)0x7fff001fed58 = v4022;

    // 0x141ddda1c: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t675;
    *(uint8_t*)0x7fff001fedee = t676;
    *(uint8_t*)0x7fff001feded = t677;
    *(uint8_t*)0x7fff001fedec = t678;
    *(uint8_t*)0x7fff001fedeb = t679;
    *(uint8_t*)0x7fff001fedea = t680;
    *(uint8_t*)0x7fff001fede9 = t681;
    *(uint64_t*)0x7fff001fede8 = v4254;

    // 0x141ddda63: mov qword ptr [rcx + rdx], r9
    *(uint64_t*)0x7fff001fed20 = v3865;

    // 0x141ddda7d: cmp r14, rax
    *(bytes<0>*)<sym> = t682;

    // 0x141dddaa8: and edx, ebx
    *(bytes<0>*)<sym> = t683;

    // 0x141dddaaa: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t684;
    *(uint8_t*)0x7fff001fed66 = t685;
    *(uint8_t*)0x7fff001fed65 = t686;
    *(uint8_t*)0x7fff001fed64 = t687;
    *(uint8_t*)0x7fff001fed63 = t688;
    *(uint8_t*)0x7fff001fed62 = t689;
    *(uint8_t*)0x7fff001fed61 = t690;
    *(uint64_t*)0x7fff001fed60 = v4426;

    // 0x141dddb44: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t691;
    *(uint8_t*)0x7fff001fed46 = t692;
    *(uint8_t*)0x7fff001fed45 = t693;
    *(uint8_t*)0x7fff001fed44 = t694;
    *(uint8_t*)0x7fff001fed43 = t695;
    *(uint8_t*)0x7fff001fed42 = t696;
    *(uint8_t*)0x7fff001fed41 = t697;
    *(uint64_t*)0x7fff001fed40 = v4607;

    // 0x141dddbac: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t698;
    *(uint8_t*)0x7fff001fedf6 = t699;
    *(uint8_t*)0x7fff001fedf5 = t700;
    *(uint8_t*)0x7fff001fedf4 = t701;
    *(uint8_t*)0x7fff001fedf3 = t702;
    *(uint8_t*)0x7fff001fedf2 = t703;
    *(uint8_t*)0x7fff001fedf1 = t704;
    *(uint64_t*)0x7fff001fedf0 = v4727;

    // 0x141dddbca: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t705;
    *(uint8_t*)0x7fff001fed56 = t706;
    *(uint8_t*)0x7fff001fed55 = t707;
    *(uint8_t*)0x7fff001fed54 = t708;
    *(uint8_t*)0x7fff001fed53 = t709;
    *(uint8_t*)0x7fff001fed52 = t710;
    *(uint8_t*)0x7fff001fed51 = t711;
    *(uint64_t*)0x7fff001fed50 = v4765;

    // 0x141dddbe6: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4804;

    // 0x141dddc53: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4949;

    // 0x141dddc5a: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v4967;

    // 0x141dddc9e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t712;
    *(uint8_t*)0x7fff001fedfe = t713;
    *(uint8_t*)0x7fff001fedfd = t714;
    *(uint8_t*)0x7fff001fedfc = t715;
    *(uint8_t*)0x7fff001fedfb = t716;
    *(uint8_t*)0x7fff001fedfa = t717;
    *(uint8_t*)0x7fff001fedf9 = t718;
    *(uint64_t*)0x7fff001fedf8 = v5053;

    // 0x141ddddbb: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5384;

    // 0x141ddddf8: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5457;

    // 0x141ddde06: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t719;
    *(uint8_t*)0x7fff001fed6e = t720;
    *(uint8_t*)0x7fff001fed6d = t721;
    *(uint8_t*)0x7fff001fed6c = t722;
    *(uint8_t*)0x7fff001fed6b = t723;
    *(uint8_t*)0x7fff001fed6a = t724;
    *(uint8_t*)0x7fff001fed69 = t725;
    *(uint64_t*)0x7fff001fed68 = v5486;

    // 0x141ddde0d: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = t726;
    *(uint8_t*)0x7fff001fed86 = t727;
    *(uint8_t*)0x7fff001fed85 = t728;
    *(uint8_t*)0x7fff001fed84 = t729;
    *(uint8_t*)0x7fff001fed83 = t730;
    *(uint8_t*)0x7fff001fed82 = t731;
    *(uint8_t*)0x7fff001fed81 = t732;
    *(uint64_t*)0x7fff001fed80 = v4528;

    // 0x141ddde38: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t733;
    *(uint8_t*)0x7fff001fed7e = t734;
    *(uint8_t*)0x7fff001fed7d = t735;
    *(uint8_t*)0x7fff001fed7c = t736;
    *(uint8_t*)0x7fff001fed7b = t737;
    *(uint8_t*)0x7fff001fed7a = t738;
    *(uint8_t*)0x7fff001fed79 = t739;
    *(uint64_t*)0x7fff001fed78 = v5567;

    // 0x141ddde5c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t740;
    *(uint8_t*)0x7fff001fed76 = t741;
    *(uint8_t*)0x7fff001fed75 = t742;
    *(uint8_t*)0x7fff001fed74 = t743;
    *(uint8_t*)0x7fff001fed73 = t744;
    *(uint8_t*)0x7fff001fed72 = t745;
    *(uint8_t*)0x7fff001fed71 = t746;
    *(uint64_t*)0x7fff001fed70 = v5618;

    // 0x141ddde67: mov edx, edi
    *(bytes<0>*)<sym> = t747;

    // 0x141ddde69: and edx, 0xe0615efa
    *(bytes<0>*)<sym> = t748;

    // 0x141dddec4: and edi, 0x79a7c71a
    *(bytes<0>*)<sym> = t749;

    // 0x141ddded0: cmp r9, rcx
    *(bytes<0>*)<sym> = t750;

    // 0x141ddded7: or r10d, edi
    *(bytes<0>*)<sym> = t751;

    // 0x141dddeda: cmp rcx, rsi
    *(bytes<0>*)<sym> = t752;

    // 0x141dddedd: adc edx, 0
    *(bytes<0>*)<sym> = t753;

    // 0x141dddee0: sub edx, r10d
    *(bytes<0>*)<sym> = t754;

    // 0x141dddee3: add edx, 0x7cd3e38d
    *(bytes<0>*)<sym> = t755;

    // 0x141dddf92: cmp rdi, rsi
    *(bytes<0>*)<sym> = t756;

    // 0x141dddf95: adc edx, ecx
    *(bytes<0>*)<sym> = t757;

    // 0x141dde07d: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t758;
    *(uint8_t*)0x7fff001fede6 = t759;
    *(uint8_t*)0x7fff001fede5 = t760;
    *(uint8_t*)0x7fff001fede4 = t761;
    *(uint8_t*)0x7fff001fede3 = t762;
    *(uint8_t*)0x7fff001fede2 = t763;
    *(uint8_t*)0x7fff001fede1 = t764;
    *(uint64_t*)0x7fff001fede0 = v6305;

    // 0x141dde085: cmp r10, rdx
    *(bytes<0>*)<sym> = t765;

    // 0x141dde088: adc esi, ecx
    *(bytes<0>*)<sym> = t766;

    // 0x141dde0c9: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t767;
    *(uint8_t*)0x7fff001fedde = t768;
    *(uint8_t*)0x7fff001feddd = t769;
    *(uint8_t*)0x7fff001feddc = t770;
    *(uint8_t*)0x7fff001feddb = t771;
    *(uint8_t*)0x7fff001fedda = t772;
    *(uint8_t*)0x7fff001fedd9 = t773;
    *(uint64_t*)0x7fff001fedd8 = v6444;

    // 0x141dde0d4: test r11, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dde116: mov qword ptr [rcx + r12 - 0x50], r10
    *(uint8_t*)0x7fff001fed27 = 0x6c;
    *(uint8_t*)0x7fff001fed26 = 0xab;
    *(uint8_t*)0x7fff001fed25 = 0xa7;
    *(uint8_t*)0x7fff001fed24 = 0x6a;
    *(uint8_t*)0x7fff001fed23 = 0xc1;
    *(uint8_t*)0x7fff001fed22 = 0xac;
    *(uint8_t*)0x7fff001fed21 = 0xf5;
    *(uint64_t*)0x7fff001fed20 = v6519;

    // 0x141dde1dc: lea edx, [rcx + r8]
    *(bytes<0>*)<sym> = t774;

    // 0x141dde1e8: cmp cl, dl
    *(bytes<0>*)<sym> = t775;

    // 0x141dde1ed: cmp dl, al
    *(bytes<0>*)<sym> = t776;

    // 0x141dde21b: movzx r8d, al
    *(bytes<0>*)<sym> = t777;
    *(bytes<0>*)<sym> = t778;

    // 0x141dde413: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t779;
    *(uint8_t*)0x7fff001fee46 = t780;
    *(uint8_t*)0x7fff001fee45 = t781;
    *(uint8_t*)0x7fff001fee44 = t782;
    *(uint8_t*)0x7fff001fee43 = t783;
    *(uint8_t*)0x7fff001fee42 = t784;
    *(uint8_t*)0x7fff001fee41 = t785;
    *(uint64_t*)0x7fff001fee40 = v7394;

    // 0x141dde417: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t786;
    *(uint8_t*)0x7fff001fee4e = t787;
    *(uint8_t*)0x7fff001fee4d = t788;
    *(uint8_t*)0x7fff001fee4c = t789;
    *(uint8_t*)0x7fff001fee4b = t790;
    *(uint8_t*)0x7fff001fee4a = t791;
    *(uint8_t*)0x7fff001fee49 = t792;
    *(uint64_t*)0x7fff001fee48 = v6149;

    // 0x141dde41c: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t793;
    *(uint8_t*)0x7fff001fee76 = t794;
    *(uint8_t*)0x7fff001fee75 = t795;
    *(uint8_t*)0x7fff001fee74 = t796;
    *(uint8_t*)0x7fff001fee73 = t797;
    *(uint8_t*)0x7fff001fee72 = t798;
    *(uint8_t*)0x7fff001fee71 = t799;
    *(uint64_t*)0x7fff001fee70 = v7386;

    // 0x141dde421: mov qword ptr [r12 + 0xa8], rdi
    *(uint64_t*)0x7fff001feee8 = v6418;

    // 0x141dde429: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t800;
    *(uint8_t*)0x7fff001fef2e = t801;
    *(uint8_t*)0x7fff001fef2d = t802;
    *(uint8_t*)0x7fff001fef2c = t803;
    *(uint8_t*)0x7fff001fef2b = t804;
    *(uint8_t*)0x7fff001fef2a = t805;
    *(uint8_t*)0x7fff001fef29 = t806;
    *(uint64_t*)0x7fff001fef28 = v7390;

    // 0x141dde431: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t807;
    *(uint8_t*)0x7fff001fef36 = t808;
    *(uint8_t*)0x7fff001fef35 = t809;
    *(uint8_t*)0x7fff001fef34 = t810;
    *(uint8_t*)0x7fff001fef33 = t811;
    *(uint8_t*)0x7fff001fef32 = t812;
    *(uint8_t*)0x7fff001fef31 = t813;
    *(uint64_t*)0x7fff001fef30 = v7211;

    // 0x141dde439: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t814;
    *(uint8_t*)0x7fff001fefb6 = t815;
    *(uint8_t*)0x7fff001fefb5 = t816;
    *(uint8_t*)0x7fff001fefb4 = t817;
    *(uint8_t*)0x7fff001fefb3 = t818;
    *(uint8_t*)0x7fff001fefb2 = t819;
    *(uint8_t*)0x7fff001fefb1 = t820;
    *(uint64_t*)0x7fff001fefb0 = v7233;

    // 0x141dde441: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t821;
    *(uint8_t*)0x7fff001fefde = t822;
    *(uint8_t*)0x7fff001fefdd = t823;
    *(uint8_t*)0x7fff001fefdc = t824;
    *(uint8_t*)0x7fff001fefdb = t825;
    *(uint8_t*)0x7fff001fefda = t826;
    *(uint8_t*)0x7fff001fefd9 = t827;
    *(uint64_t*)0x7fff001fefd8 = v7316;

    // 0x141dde449: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v7360;

    // 0x141dde45a: movzx eax, al
    *(bytes<0>*)<sym> = t828;
    *(bytes<0>*)<sym> = t829;

    // 0x1425a3b1e: push rbp
    *(uint8_t*)0x7fff001fee37 = t830;
    *(uint8_t*)0x7fff001fee36 = t831;
    *(uint8_t*)0x7fff001fee35 = t832;
    *(uint8_t*)0x7fff001fee34 = t833;
    *(uint8_t*)0x7fff001fee33 = t834;
    *(uint8_t*)0x7fff001fee32 = t835;
    *(uint8_t*)0x7fff001fee31 = t836;
    *(uint64_t*)0x7fff001fee30 = v7598;

    // 0x1425a3b4c: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xf0;
    *(uint64_t*)0x7fff001fee10 = v7633;

    // 0x1425a3b6b: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x50;

    // 0x1425a3b87: cmp rsi, rcx
    *(bytes<0>*)<sym> = t837;

    // 0x1425a3b9d: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t838;
    *(uint8_t*)0x7fff001fee26 = t839;
    *(uint8_t*)0x7fff001fee25 = t840;
    *(uint8_t*)0x7fff001fee24 = t841;
    *(uint8_t*)0x7fff001fee23 = t842;
    *(uint8_t*)0x7fff001fee22 = t843;
    *(uint8_t*)0x7fff001fee21 = t844;
    *(uint64_t*)0x7fff001fee20 = v7714;

    // 0x1425a3bd3: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t845;
    *(uint8_t*)0x7fff001fee1e = t846;
    *(uint8_t*)0x7fff001fee1d = t847;
    *(uint8_t*)0x7fff001fee1c = t848;
    *(uint8_t*)0x7fff001fee1b = t849;
    *(uint8_t*)0x7fff001fee1a = t850;
    *(uint8_t*)0x7fff001fee19 = t851;
    *(uint64_t*)0x7fff001fee18 = v7790;

    // 0x1425a3cde: cmp r8, rcx
    *(bytes<0>*)<sym> = t852;

    // 0x1425a3d0a: and r11d, edx
    *(bytes<0>*)<sym> = t853;

    // 0x1425a3d97: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t854;
    *(uint8_t*)0x7fff001fee2e = t855;
    *(uint8_t*)0x7fff001fee2d = t856;
    *(uint8_t*)0x7fff001fee2c = t857;
    *(uint8_t*)0x7fff001fee2b = t858;
    *(uint8_t*)0x7fff001fee2a = t859;
    *(uint8_t*)0x7fff001fee29 = t860;
    *(uint64_t*)0x7fff001fee28 = v8326;

    // 0x1425a3d9b: mov esi, r15d
    *(bytes<0>*)<sym> = t861;

    // 0x1425a3d9e: and esi, eax
    *(bytes<0>*)<sym> = t862;

    // 0x1425a3de7: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x43aac460da97049;

    // 0x1425a3e4b: mov qword ptr [r10 + rdi], rcx
    *(uint8_t*)0x7fff001ff057 = t863;
    *(uint8_t*)0x7fff001ff056 = t864;
    *(uint8_t*)0x7fff001ff055 = t865;
    *(uint8_t*)0x7fff001ff054 = t866;
    *(uint8_t*)0x7fff001ff053 = t867;
    *(uint8_t*)0x7fff001ff052 = t868;
    *(uint8_t*)0x7fff001ff051 = t869;
    *(uint64_t*)0x7fff001ff050 = v8511;

    // 0x1425a3ec8: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t870;
    *(uint8_t*)0x7fff001fee46 = t871;
    *(uint8_t*)0x7fff001fee45 = t872;
    *(uint8_t*)0x7fff001fee44 = t873;
    *(uint8_t*)0x7fff001fee43 = t874;
    *(uint8_t*)0x7fff001fee42 = t875;
    *(uint8_t*)0x7fff001fee41 = t876;
    *(uint64_t*)0x7fff001fee40 = v8650;

    // 0x1425a3ecc: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t877;
    *(uint8_t*)0x7fff001fee4e = t878;
    *(uint8_t*)0x7fff001fee4d = t879;
    *(uint8_t*)0x7fff001fee4c = t880;
    *(uint8_t*)0x7fff001fee4b = t881;
    *(uint8_t*)0x7fff001fee4a = t882;
    *(uint8_t*)0x7fff001fee49 = t883;
    *(uint64_t*)0x7fff001fee48 = v8485;

    // 0x1425a3ed9: mov qword ptr [r12 + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = t884;
    *(uint8_t*)0x7fff001feeee = t885;
    *(uint8_t*)0x7fff001feeed = t886;
    *(uint8_t*)0x7fff001feeec = t887;
    *(uint8_t*)0x7fff001feeeb = t888;
    *(uint8_t*)0x7fff001feeea = t889;
    *(uint8_t*)0x7fff001feee9 = t890;
    *(uint64_t*)0x7fff001feee8 = v8684;

    // 0x1425a3ee1: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t891;
    *(uint8_t*)0x7fff001fef36 = t892;
    *(uint8_t*)0x7fff001fef35 = t893;
    *(uint8_t*)0x7fff001fef34 = t894;
    *(uint8_t*)0x7fff001fef33 = t895;
    *(uint8_t*)0x7fff001fef32 = t896;
    *(uint8_t*)0x7fff001fef31 = t897;
    *(uint64_t*)0x7fff001fef30 = v8505;

    // 0x1425a3f04: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t898;
    *(uint8_t*)0x7fff001fefde = t899;
    *(uint8_t*)0x7fff001fefdd = t900;
    *(uint8_t*)0x7fff001fefdc = t901;
    *(uint8_t*)0x7fff001fefdb = t902;
    *(uint8_t*)0x7fff001fefda = t903;
    *(uint8_t*)0x7fff001fefd9 = t904;
    *(uint64_t*)0x7fff001fefd8 = v8725;

    // 0x1425a3f1c: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t905;
    *(uint8_t*)0x7fff001fefe6 = t906;
    *(uint8_t*)0x7fff001fefe5 = t907;
    *(uint8_t*)0x7fff001fefe4 = t908;
    *(uint8_t*)0x7fff001fefe3 = t909;
    *(uint8_t*)0x7fff001fefe2 = t910;
    *(uint8_t*)0x7fff001fefe1 = t911;
    *(uint64_t*)0x7fff001fefe0 = v8754;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v8817;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t912;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v8734;
    *(uint8_t*)0x7fff001ff036 = v8735;
    *(uint8_t*)0x7fff001ff035 = v8736;
    *(uint8_t*)0x7fff001ff034 = v8737;
    *(uint8_t*)0x7fff001ff033 = v8738;
    *(uint8_t*)0x7fff001ff032 = v8739;
    *(uint8_t*)0x7fff001ff031 = v8740;
    *(uint8_t*)0x7fff001ff02f = v2655;
    *(uint8_t*)0x7fff001ff02e = v2656;
    *(uint8_t*)0x7fff001ff02d = v2657;
    *(uint8_t*)0x7fff001ff02c = v2658;
    *(uint8_t*)0x7fff001ff02b = v2659;
    *(uint8_t*)0x7fff001ff02a = v2660;
    *(uint8_t*)0x7fff001ff029 = v2661;
    *(uint128_t*)0x7fff001ff028 = v8843;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t913;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2644;
    *(uint8_t*)0x7fff001ff016 = v2645;
    *(uint8_t*)0x7fff001ff015 = v2646;
    *(uint8_t*)0x7fff001ff014 = v2647;
    *(uint8_t*)0x7fff001ff013 = v2648;
    *(uint8_t*)0x7fff001ff012 = v2649;
    *(uint8_t*)0x7fff001ff011 = v2650;
    *(uint8_t*)0x7fff001ff010 = v2651;
    *(uint8_t*)0x7fff001ff00f = v7463;
    *(uint8_t*)0x7fff001ff00e = v7464;
    *(uint8_t*)0x7fff001ff00d = v7465;
    *(uint8_t*)0x7fff001ff00c = v7466;
    *(uint8_t*)0x7fff001ff00b = v7467;
    *(uint8_t*)0x7fff001ff00a = v7468;
    *(uint8_t*)0x7fff001ff009 = v7469;
    *(uint128_t*)0x7fff001ff008 = v8904;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t914;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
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
    *(uint128_t*)0x7fff001fefe8 = v8965;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t915;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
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
    *(uint128_t*)0x7fff001fefb8 = v9056;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t916;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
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
    *(uint128_t*)0x7fff001fef98 = v9117;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t917;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2472;
    *(uint8_t*)0x7fff001fef96 = v2473;
    *(uint8_t*)0x7fff001fef95 = v2474;
    *(uint8_t*)0x7fff001fef94 = v2475;
    *(uint8_t*)0x7fff001fef93 = v2476;
    *(uint8_t*)0x7fff001fef92 = v2477;
    *(uint8_t*)0x7fff001fef91 = v2478;
    *(uint8_t*)0x7fff001fef8f = v8704;
    *(uint8_t*)0x7fff001fef8e = v8705;
    *(uint8_t*)0x7fff001fef8d = v8706;
    *(uint8_t*)0x7fff001fef8c = v8707;
    *(uint8_t*)0x7fff001fef8b = v8708;
    *(uint8_t*)0x7fff001fef8a = v8709;
    *(uint8_t*)0x7fff001fef89 = v8710;
    *(uint128_t*)0x7fff001fef88 = v9148;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t918;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v7441;
    *(uint8_t*)0x7fff001fef86 = v7442;
    *(uint8_t*)0x7fff001fef85 = v7443;
    *(uint8_t*)0x7fff001fef84 = v7444;
    *(uint8_t*)0x7fff001fef83 = v7445;
    *(uint8_t*)0x7fff001fef82 = v7446;
    *(uint8_t*)0x7fff001fef81 = v7447;
    *(uint8_t*)0x7fff001fef7f = v2431;
    *(uint8_t*)0x7fff001fef7e = v2432;
    *(uint8_t*)0x7fff001fef7d = v2433;
    *(uint8_t*)0x7fff001fef7c = v2434;
    *(uint8_t*)0x7fff001fef7b = v2435;
    *(uint8_t*)0x7fff001fef7a = v2436;
    *(uint8_t*)0x7fff001fef79 = v2437;
    *(uint128_t*)0x7fff001fef78 = v9179;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t919;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v8693;
    *(uint8_t*)0x7fff001fef46 = v8694;
    *(uint8_t*)0x7fff001fef45 = v8695;
    *(uint8_t*)0x7fff001fef44 = v8696;
    *(uint8_t*)0x7fff001fef43 = v8697;
    *(uint8_t*)0x7fff001fef42 = v8698;
    *(uint8_t*)0x7fff001fef41 = v8699;
    *(uint8_t*)0x7fff001fef3f = v2285;
    *(uint8_t*)0x7fff001fef3e = v2286;
    *(uint8_t*)0x7fff001fef3d = v2287;
    *(uint8_t*)0x7fff001fef3c = v2288;
    *(uint8_t*)0x7fff001fef3b = v2289;
    *(uint8_t*)0x7fff001fef3a = v2290;
    *(uint8_t*)0x7fff001fef39 = v2291;
    *(uint128_t*)0x7fff001fef38 = v9300;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t920;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v2233;
    *(uint8_t*)0x7fff001fef26 = v2234;
    *(uint8_t*)0x7fff001fef25 = v2235;
    *(uint8_t*)0x7fff001fef24 = v2236;
    *(uint8_t*)0x7fff001fef23 = v2237;
    *(uint8_t*)0x7fff001fef22 = v2238;
    *(uint8_t*)0x7fff001fef21 = v2239;
    *(uint8_t*)0x7fff001fef20 = v2240;
    *(uint8_t*)0x7fff001fef1f = v2214;
    *(uint8_t*)0x7fff001fef1e = v2215;
    *(uint8_t*)0x7fff001fef1d = v2216;
    *(uint8_t*)0x7fff001fef1c = v2217;
    *(uint8_t*)0x7fff001fef1b = v2218;
    *(uint8_t*)0x7fff001fef1a = v2219;
    *(uint8_t*)0x7fff001fef19 = v2220;
    *(uint128_t*)0x7fff001fef18 = v9361;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t921;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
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
    *(uint128_t*)0x7fff001feee8 = v9452;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t922;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2143;
    *(uint8_t*)0x7fff001feed6 = v2144;
    *(uint8_t*)0x7fff001feed5 = v2145;
    *(uint8_t*)0x7fff001feed4 = v2146;
    *(uint8_t*)0x7fff001feed3 = v2147;
    *(uint8_t*)0x7fff001feed2 = v2148;
    *(uint8_t*)0x7fff001feed1 = v2149;
    *(uint8_t*)0x7fff001feecf = v7419;
    *(uint8_t*)0x7fff001feece = v7420;
    *(uint8_t*)0x7fff001feecd = v7421;
    *(uint8_t*)0x7fff001feecc = v7422;
    *(uint8_t*)0x7fff001feecb = v7423;
    *(uint8_t*)0x7fff001feeca = v7424;
    *(uint8_t*)0x7fff001feec9 = v7425;
    *(uint128_t*)0x7fff001feec8 = v9513;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t923;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feea7 = v8670;
    *(uint8_t*)0x7fff001feea6 = v8671;
    *(uint8_t*)0x7fff001feea5 = v8672;
    *(uint8_t*)0x7fff001feea4 = v8673;
    *(uint8_t*)0x7fff001feea3 = v8674;
    *(uint8_t*)0x7fff001feea2 = v8675;
    *(uint8_t*)0x7fff001feea1 = v8676;
    *(uint8_t*)0x7fff001fee9f = v8659;
    *(uint8_t*)0x7fff001fee9e = v8660;
    *(uint8_t*)0x7fff001fee9d = v8661;
    *(uint8_t*)0x7fff001fee9c = v8662;
    *(uint8_t*)0x7fff001fee9b = v8663;
    *(uint8_t*)0x7fff001fee9a = v8664;
    *(uint8_t*)0x7fff001fee99 = v8665;
    *(uint128_t*)0x7fff001fee98 = v9604;

    // 0x140f47f49: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee9f = t924;
    *(uint8_t*)0x7fff001fee9e = t925;
    *(uint8_t*)0x7fff001fee9d = t926;
    *(uint8_t*)0x7fff001fee9c = t927;
    *(uint8_t*)0x7fff001fee9b = t928;
    *(uint8_t*)0x7fff001fee9a = t929;
    *(uint8_t*)0x7fff001fee99 = t930;
    *(uint64_t*)0x7fff001fee98 = v9659;

    // 0x140f47f5a: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff037 = t931;
    *(uint8_t*)0x7fff001ff036 = t932;
    *(uint8_t*)0x7fff001ff035 = t933;
    *(uint8_t*)0x7fff001ff034 = t934;
    *(uint8_t*)0x7fff001ff033 = t935;
    *(uint8_t*)0x7fff001ff032 = t936;
    *(uint8_t*)0x7fff001ff031 = t937;
    *(uint64_t*)0x7fff001ff030 = v9680;

    // 0x1425a3b1e: push rbp
    *(uint8_t*)0x7fff001fee87 = t938;
    *(uint8_t*)0x7fff001fee86 = t939;
    *(uint8_t*)0x7fff001fee85 = t940;
    *(uint8_t*)0x7fff001fee84 = t941;
    *(uint8_t*)0x7fff001fee83 = t942;
    *(uint8_t*)0x7fff001fee82 = t943;
    *(uint8_t*)0x7fff001fee81 = t944;
    *(uint64_t*)0x7fff001fee80 = v8813;

    // 0x1425a3b4c: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee67 = t945;
    *(uint8_t*)0x7fff001fee66 = t946;
    *(uint8_t*)0x7fff001fee65 = t947;
    *(uint8_t*)0x7fff001fee64 = t948;
    *(uint8_t*)0x7fff001fee63 = t949;
    *(uint8_t*)0x7fff001fee62 = t950;
    *(uint8_t*)0x7fff001fee61 = t951;
    *(uint64_t*)0x7fff001fee60 = v9749;

    // 0x1425a3b6b: cmp rdx, rcx
    *(bytes<0>*)<sym> = t952;

    // 0x1425a3b6e: adc edi, 0
    *(bytes<0>*)<sym> = t953;

    // 0x1425a3b87: cmp rsi, rcx
    *(bytes<0>*)<sym> = t954;

    // 0x1425a3b9d: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee77 = t955;
    *(uint8_t*)0x7fff001fee76 = t956;
    *(uint8_t*)0x7fff001fee75 = t957;
    *(uint8_t*)0x7fff001fee74 = t958;
    *(uint8_t*)0x7fff001fee73 = t959;
    *(uint8_t*)0x7fff001fee72 = t960;
    *(uint8_t*)0x7fff001fee71 = t961;
    *(uint64_t*)0x7fff001fee70 = v9831;

    // 0x1425a3bd3: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee6f = t962;
    *(uint8_t*)0x7fff001fee6e = t963;
    *(uint8_t*)0x7fff001fee6d = t964;
    *(uint8_t*)0x7fff001fee6c = t965;
    *(uint8_t*)0x7fff001fee6b = t966;
    *(uint8_t*)0x7fff001fee6a = t967;
    *(uint8_t*)0x7fff001fee69 = t968;
    *(uint64_t*)0x7fff001fee68 = v9907;

    // 0x1425a3cde: cmp r8, rcx
    *(bytes<0>*)<sym> = t969;

    // 0x1425a3d0a: and r11d, edx
    *(bytes<0>*)<sym> = t970;

    // 0x1425a3d97: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee7f = t971;
    *(uint8_t*)0x7fff001fee7e = t972;
    *(uint8_t*)0x7fff001fee7d = t973;
    *(uint8_t*)0x7fff001fee7c = t974;
    *(uint8_t*)0x7fff001fee7b = t975;
    *(uint8_t*)0x7fff001fee7a = t976;
    *(uint8_t*)0x7fff001fee79 = t977;
    *(uint64_t*)0x7fff001fee78 = v10443;

    // 0x1425a3d9b: mov esi, r15d
    *(bytes<0>*)<sym> = t978;

    // 0x1425a3d9e: and esi, eax
    *(bytes<0>*)<sym> = t979;

    // 0x1425a3de7: cmp r13, rcx
    *(bytes<0>*)<sym> = t980;

    // 0x1425a3dee: movzx eax, al
    *(bytes<0>*)<sym> = t981;
    *(bytes<0>*)<sym> = t982;

    // 0x1425a3df1: and r8d, eax
    *(bytes<0>*)<sym> = t983;

    // 0x1425a3e4b: mov qword ptr [r10 + rdi], rcx
    *(uint8_t*)0x7fff001fee5f = t984;
    *(uint8_t*)0x7fff001fee5e = t985;
    *(uint8_t*)0x7fff001fee5d = t986;
    *(uint8_t*)0x7fff001fee5c = t987;
    *(uint8_t*)0x7fff001fee5b = t988;
    *(uint8_t*)0x7fff001fee5a = t989;
    *(uint8_t*)0x7fff001fee59 = t990;
    *(uint64_t*)0x7fff001fee58 = v10631;

    // 0x1425a3ec8: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee9f = t991;
    *(uint8_t*)0x7fff001fee9e = t992;
    *(uint8_t*)0x7fff001fee9d = t993;
    *(uint8_t*)0x7fff001fee9c = t994;
    *(uint8_t*)0x7fff001fee9b = t995;
    *(uint8_t*)0x7fff001fee9a = t996;
    *(uint8_t*)0x7fff001fee99 = t997;
    *(uint64_t*)0x7fff001fee98 = v10770;

    // 0x1425a3ecc: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001feea7 = t998;
    *(uint8_t*)0x7fff001feea6 = t999;
    *(uint8_t*)0x7fff001feea5 = t1000;
    *(uint8_t*)0x7fff001feea4 = t1001;
    *(uint8_t*)0x7fff001feea3 = t1002;
    *(uint8_t*)0x7fff001feea2 = t1003;
    *(uint8_t*)0x7fff001feea1 = t1004;
    *(uint64_t*)0x7fff001feea0 = v10605;

    // 0x1425a3ed9: mov qword ptr [r12 + 0xa8], r8
    *(uint8_t*)0x7fff001fef47 = t1005;
    *(uint8_t*)0x7fff001fef46 = t1006;
    *(uint8_t*)0x7fff001fef45 = t1007;
    *(uint8_t*)0x7fff001fef44 = t1008;
    *(uint8_t*)0x7fff001fef43 = t1009;
    *(uint8_t*)0x7fff001fef42 = t1010;
    *(uint8_t*)0x7fff001fef41 = t1011;
    *(uint64_t*)0x7fff001fef40 = v10804;

    // 0x1425a3ee1: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef8f = t1012;
    *(uint8_t*)0x7fff001fef8e = t1013;
    *(uint8_t*)0x7fff001fef8d = t1014;
    *(uint8_t*)0x7fff001fef8c = t1015;
    *(uint8_t*)0x7fff001fef8b = t1016;
    *(uint8_t*)0x7fff001fef8a = t1017;
    *(uint8_t*)0x7fff001fef89 = t1018;
    *(uint64_t*)0x7fff001fef88 = v10625;

    // 0x1425a3f04: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001ff037 = t1019;
    *(uint8_t*)0x7fff001ff036 = t1020;
    *(uint8_t*)0x7fff001ff035 = t1021;
    *(uint8_t*)0x7fff001ff034 = t1022;
    *(uint8_t*)0x7fff001ff033 = t1023;
    *(uint8_t*)0x7fff001ff032 = t1024;
    *(uint8_t*)0x7fff001ff031 = t1025;
    *(uint64_t*)0x7fff001ff030 = v10845;

    // 0x1425a3f1c: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff03f = t1026;
    *(uint8_t*)0x7fff001ff03e = t1027;
    *(uint8_t*)0x7fff001ff03d = t1028;
    *(uint8_t*)0x7fff001ff03c = t1029;
    *(uint8_t*)0x7fff001ff03b = t1030;
    *(uint8_t*)0x7fff001ff03a = t1031;
    *(uint8_t*)0x7fff001ff039 = t1032;
    *(uint64_t*)0x7fff001ff038 = v10874;

    // 0x14042527a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x40;
    *(uint8_t*)0x7fff001fee92 = 0x42;
    *(uint8_t*)0x7fff001fee91 = 0x52;
    *(uint64_t*)0x7fff001fee90 = 0x14042527f;
```
