# Devirtualized pseudocode — chain driver_14047dc43

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047dc43` |
| seed | `0xdb94669416125b6e` |
| insns_emulated | `3948` |
| expected_insns | `1283` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x152abe79db8fd10` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1205 |
| raw mem_writes | 6520 |
| stmts after lifting | 2603 |
| constant-only writes before fold | 1257 |
| constant-only writes after fold  | 1257 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 711 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x152abe79db8e8ba
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x152abe79db8fd12
```

## CSE common sub-expressions

```
    t1 = (v3069 * v3205)
    t2 = (v3278 >> 0x36)
    t3 = zext<?>(v3287)
    t4 = (v3349 >> 0x1b)
    t5 = zext<?>(v3387)
    t6 = zext<?>(v3403)
    t7 = concat(0x0, (((~(v3422) & ~(v3426)) == 1) ? 0x1 : 0x0))
    t8 = zext<?>(v3430)
    t9 = zext<?>(v3443)
   t10 = concat(0x0, (((~(v3460) & ~(v3464)) == 1) ? 0x1 : 0x0))
   t11 = concat(0x0, ((v3480 == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v3484)
   t13 = zext<?>(v3492)
   t14 = (v3439 << 0x1b)
   t15 = (v3404 | v3500)
   t16 = zext<?>(v3514)
   t17 = (v3515 << 0x36)
   t18 = (v3507 & v3532)
   t19 = (v3534 | v3525)
   t20 = zext<?>(v3548)
   t21 = zext<?>(v3556)
   t22 = (v3205 >> 0x3f)
   t23 = zext<?>(v3591)
   t24 = concat(extract<63:8>(v3592), extract<7:0>(v3564))
   t25 = concat(0x0, extract<7:0>(v3556))
   t26 = (v3612 ^ v3610)
   t27 = (v3614 * v3610)
   t28 = (v3625 >> 0x3c)
   t29 = (v3634 >> 0x20)
   t30 = (v3636 >> (zext<64>(extract<7:0>(v3627)) & 0x3f))
   t31 = concat(0x0, (extract<7:0>(v3556) & extract<7:0>(v3564)))
   t32 = concat(0x0, ((extract<7:0>(v3556) & extract<7:0>(v3564)) ^ extract<7:0>(v3556)))
   t33 = (v3643 ^ v3621)
   t34 = (v3664 * v3610)
   t35 = (v3677 ^ v3675)
   t36 = (v3679 * v3675)
   t37 = (v3690 >> 0x3c)
   t38 = (v3699 >> 0x20)
   t39 = (v3701 >> (zext<64>(extract<7:0>(v3692)) & 0x3f))
   t40 = (v3708 ^ v3686)
   t41 = (v3715 * v3675)
   t42 = (v3722 ^ v3671)
   t43 = (v3735 ^ v3733)
   t44 = (v3737 * v3733)
   t45 = (v3748 >> 0x3c)
   t46 = (v3757 >> 0x20)
   t47 = (v3759 >> (zext<64>(extract<7:0>(v3750)) & 0x3f))
   t48 = (v3773 ^ v3726)
   t49 = (v3766 ^ v3744)
   t50 = (v3782 * v3733)
   t51 = (v3789 ^ v3671)
   t52 = (v3541 ^ v3800)
   t53 = (v3802 * v3800)
   t54 = (v3813 >> 0x3c)
   t55 = (v3822 >> 0x20)
   t56 = (v3824 >> (zext<64>(extract<7:0>(v3815)) & 0x3f))
   t57 = (v3838 ^ v3793)
   t58 = (v3840 | v3775)
   t59 = (v3831 ^ v3809)
   t60 = (v3854 * v3800)
   t61 = (v3861 ^ v3671)
   t62 = (v3872 ^ v3865)
   t63 = (v3874 | v3847)
   t64 = concat(0x0, ~(((extract<7:0>(v3556) & extract<7:0>(v3564)) ^ extract<7:0>(v3556))))
   t65 = concat(extract<63:8>(v3881), ((v3886 == 0) ? 0x1 : 0x0))
   t66 = concat(extract<63:8>(v3881), (((v3886 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3556) & extract<7:0>(v3564)) ^ extract<7:0>(v3556)))))
   t67 = concat(0x0, (((v3886 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3556) & extract<7:0>(v3564)) ^ extract<7:0>(v3556)))))
   t68 = concat(0x0, ((((v3886 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3556) & extract<7:0>(v3564)) ^ extract<7:0>(v3556)))) & extract<7:0>(v3564)))
   t69 = concat(0x0, (((((v3886 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3556) & extract<7:0>(v3564)) ^ extract<7:0>(v3556)))) & extract<7:0>(v3564)) ^ (((v3886 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3556) & extract<7:0>(v3564)) ^ extract<7:0>(v3556))))))
   t70 = zext<?>(v3921)
   t71 = (v3922 * v3224)
   t72 = (v3960 - v3935)
   t73 = (v3935 + v3051)
   t74 = (v3993 - v3995)
   t75 = zext<?>(v4143)
   t76 = zext<?>(v4164)
   t77 = concat(0x0, (((~(v4181) & ~(v4185)) == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v4191)
   t79 = zext<?>(v4212)
   t80 = concat(0x0, (((~(v4229) & ~(v4233)) == 1) ? 0x1 : 0x0))
   t81 = concat(0x0, ((v4249 == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v4253)
   t83 = zext<?>(v4261)
   t84 = zext<?>(v4269)
   t85 = (v4200 << 0x1b)
   t86 = (v4165 | v4286)
   t87 = (v4270 << 0x36)
   t88 = (v4293 & v4309)
   t89 = (v4311 | v4302)
   t90 = zext<?>(v4325)
   t91 = zext<?>(v4333)
   t92 = concat(0x0, extract<7:0>(v4333))
   t93 = concat(0x0, (extract<7:0>(v4333) & extract<7:0>(v4357)))
   t94 = (v4382 ^ v4380)
   t95 = (v4384 * v4380)
   t96 = (v4395 >> 0x3c)
   t97 = (v4404 >> 0x20)
   t98 = (v4406 >> (zext<64>(extract<7:0>(v4397)) & 0x3f))
   t99 = concat(0x0, ((extract<7:0>(v4333) & extract<7:0>(v4357)) ^ extract<7:0>(v4333)))
  t100 = (v4413 ^ v4391)
  t101 = (v4427 * v4380)
  t102 = (v4440 ^ v4438)
  t103 = (v4442 * v4438)
  t104 = (v4453 >> 0x3c)
  t105 = (v4462 >> 0x20)
  t106 = (v4464 >> (zext<64>(extract<7:0>(v4455)) & 0x3f))
  t107 = (v4471 ^ v4449)
  t108 = (v4478 * v4438)
  t109 = (v4485 ^ v4434)
  t110 = (v4496 ^ v4489)
  t111 = (v4507 ^ v4505)
  t112 = (v4509 * v4505)
  t113 = (v4520 >> 0x3c)
  t114 = (v4529 >> 0x20)
  t115 = (v4531 >> (zext<64>(extract<7:0>(v4522)) & 0x3f))
  t116 = (v4538 ^ v4516)
  t117 = (v4545 * v4505)
  t118 = (v4552 ^ v4434)
  t119 = (v4563 ^ v4556)
  t120 = (v4318 ^ v4572)
  t121 = (v4574 * v4572)
  t122 = (v4585 >> 0x3c)
  t123 = (v4594 >> 0x20)
  t124 = (v4596 >> (zext<64>(extract<7:0>(v4587)) & 0x3f))
  t125 = (v4565 | v4498)
  t126 = (v4603 ^ v4581)
  t127 = (v4617 * v4572)
  t128 = (v4624 ^ v4434)
  t129 = (v4635 ^ v4628)
  t130 = (v4637 | v4610)
  t131 = concat(0x0, ~(((extract<7:0>(v4333) & extract<7:0>(v4357)) ^ extract<7:0>(v4333))))
  t132 = concat(extract<63:8>(v4644), ((v4649 == 0) ? 0x1 : 0x0))
  t133 = concat(extract<63:8>(v4644), (((v4649 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4333) & extract<7:0>(v4357)) ^ extract<7:0>(v4333)))))
  t134 = concat(0x0, (((v4649 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4333) & extract<7:0>(v4357)) ^ extract<7:0>(v4333)))))
  t135 = concat(0x0, ((((v4649 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4333) & extract<7:0>(v4357)) ^ extract<7:0>(v4333)))) & extract<7:0>(v4357)))
  t136 = concat(0x0, (((((v4649 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4333) & extract<7:0>(v4357)) ^ extract<7:0>(v4333)))) & extract<7:0>(v4357)) ^ (((v4649 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4333) & extract<7:0>(v4357)) ^ extract<7:0>(v4333))))))
  t137 = zext<?>(v4683)
  t138 = concat(extract<63:8>(v4684), ~((((((v4649 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4333) & extract<7:0>(v4357)) ^ extract<7:0>(v4333)))) & extract<7:0>(v4357)) ^ (((v4649 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4333) & extract<7:0>(v4357)) ^ extract<7:0>(v4333)))))))
  t139 = zext<?>(v4689)
  t140 = zext<?>(v4692)
  t141 = (v4693 | v3922)
  t142 = (v4018 + v4718)
  t143 = (v4720 * v4711)
  t144 = (v4728 - v3995)
  t145 = (v4018 + v4730)
  t146 = (v4738 - v4722)
  t147 = (v3986 + v3995)
  t148 = (v4754 + v4722)
  t149 = (v4762 + v4772)
  t150 = (v4799 * v4711)
  t151 = (v4805 + v4801)
  t152 = (v3952 - v4801)
  t153 = (v4855 + v4718)
  t154 = (v4865 * v4711)
  t155 = (v4855 + v4730)
  t156 = (v4871 - v4867)
  t157 = (v4846 + v3995)
  t158 = (v4887 + v4867)
  t159 = (v4895 + v4903)
  t160 = (v4926 + v4718)
  t161 = (v4934 * v4711)
  t162 = (v4926 + v4730)
  t163 = (v4940 - v4936)
  t164 = (v4917 + v3995)
  t165 = (v4956 + v4936)
  t166 = (v4964 + v4972)
  t167 = (v4995 + v3995)
  t168 = (v4997 + v4988)
  t169 = (v5037 + v4863)
  t170 = (v5045 * v4711)
  t171 = (v5037 + v4730)
  t172 = (v5051 - v5047)
  t173 = (v5026 + v3995)
  t174 = (v5067 + v5047)
  t175 = (v5075 + v5083)
  t176 = (v5139 * v4711)
  t177 = (v5153 - v5141)
  t178 = (v5169 + v5141)
  t179 = (v5177 + v5185)
  t180 = (v5227 * v4711)
  t181 = (v5235 - v5243)
  t182 = (v5255 + v5243)
  t183 = (v5265 + v5273)
  t184 = (v5315 + v5307)
  t185 = (v5307 + v4730)
  t186 = (v5298 + v3995)
  t187 = (v5317 * v4711)
  t188 = (v5325 - v5341)
  t189 = (v5333 + v5341)
  t190 = (v5353 + v5361)
  t191 = (v5419 * v4711)
  t192 = (v5440 - v5427)
  t193 = (v5456 + v5448)
  t194 = (v5466 + v5427)
  t195 = (v5474 + v5482)
  t196 = zext<?>(v6299)
  t197 = (v6321 * v6300)
  t198 = -(v6530)
  t199 = (v6540 * v3922)
  t200 = (v6739 - v6375)
  t201 = (v6741 - v6542)
  t202 = (v6757 + v6749)
  t203 = (v6375 + v6771)
  t204 = (v6773 + v6775)
  t205 = (v6532 - v6775)
  t206 = (v6159 - v6375)
  t207 = (v6824 - v6542)
  t208 = (v6860 + v6852)
  t209 = (v6874 ^ v6870)
  t210 = (v6876 * v6870)
  t211 = (v6887 >> 0x3c)
  t212 = (v6896 >> 0x20)
  t213 = (v6898 >> (zext<64>(extract<7:0>(v6889)) & 0x3f))
  t214 = (v6914 ^ v6912)
  t215 = (v6916 * v6912)
  t216 = (v6927 >> 0x3c)
  t217 = (v6936 >> 0x20)
  t218 = (v6938 >> (zext<64>(extract<7:0>(v6929)) & 0x3f))
  t219 = (v6905 ^ v6883)
  t220 = (v6952 * v6870)
  t221 = (v6945 ^ v6923)
  t222 = (v6963 * v6912)
  t223 = (v6959 ^ v6970)
  t224 = (v6981 ^ v6974)
  t225 = (v6992 ^ v6990)
  t226 = (v6994 * v6990)
  t227 = (v7005 >> 0x3c)
  t228 = (v7014 >> 0x20)
  t229 = (v7016 >> (zext<64>(extract<7:0>(v7007)) & 0x3f))
  t230 = (v7023 ^ v7001)
  t231 = (v7030 * v6990)
  t232 = (v7037 ^ v6970)
  t233 = (v7048 ^ v7041)
  t234 = (v7059 ^ v7057)
  t235 = (v7061 * v7057)
  t236 = (v7072 >> 0x3c)
  t237 = (v7081 >> 0x20)
  t238 = (v7083 >> (zext<64>(extract<7:0>(v7074)) & 0x3f))
  t239 = (v7050 | v6983)
  t240 = (v7090 ^ v7068)
  t241 = (v7104 * v7057)
  t242 = (v7111 ^ v6970)
  t243 = (v7122 ^ v7115)
  t244 = (v7131 + v7163)
  t245 = (v7124 | v7097)
  t246 = concat(v6228, v6229, v6230, v6231, v6686, v6687, v6688, v6689)
  t247 = concat(0x0, ((v7180 == 1) ? 0x1 : 0x0))
  t248 = zext<?>(v7237)
  t249 = (v6872 ^ v7245)
  t250 = (v7247 * v7245)
  t251 = (v7258 >> 0x3c)
  t252 = (v7267 >> 0x20)
  t253 = (v7269 >> (zext<64>(extract<7:0>(v7260)) & 0x3f))
  t254 = (v7276 ^ v7254)
  t255 = (v7283 * v7245)
  t256 = (v7290 ^ v6970)
  t257 = (v7294 - v6375)
  t258 = (v7301 - v6542)
  t259 = (v7325 - v7163)
  t260 = (v7341 + v7333)
  t261 = (v7343 * v7238)
  t262 = (v7362 + v7167)
  t263 = (v7186 >> 0x36)
  t264 = (v7411 * v6300)
  t265 = (v7444 - v7423)
  t266 = (v7446 * v7437)
  t267 = (v7458 - v7423)
  t268 = (v7423 + v7454)
  t269 = (v7460 - v7454)
  t270 = (v7238 | v7145)
  t271 = (v7476 * v7484)
  t272 = (v7502 + v7468)
  t273 = (v7527 | v7431)
  t274 = (v7534 | v4693)
  t275 = (v7559 - v7561)
  t276 = (v7563 * v7541)
  t277 = (v7571 + v7561)
  t278 = (v8128 * v8136)
  t279 = (v8150 - v8142)
  t280 = (v8152 + v7709)
  t281 = (v8168 - v8142)
  t282 = (v8170 + v7709)
  t283 = (v7703 + v8142)
  t284 = (v8012 - v8142)
  t285 = -(v8142)
  t286 = (v8202 * v3922)
  t287 = (v8186 + v8210)
  t288 = (v8160 - v8210)
  t289 = (v8194 - v8210)
  t290 = (v8178 - v8210)
  t291 = (v8290 * v7484)
  t292 = (v8298 + v8282)
  t293 = (v8323 >> 0x1b)
  t294 = zext<?>(v8334)
  t295 = zext<?>(v8337)
  t296 = zext<?>(v8345)
  t297 = zext<?>(v8354)
  t298 = (v8355 << 0x1b)
  t299 = zext<?>(v8372)
  t300 = zext<?>(v8375)
  t301 = (v8376 | v8365)
  t302 = zext<?>(v8390)
  t303 = zext<?>(v8393)
  t304 = zext<?>(v8398)
  t305 = zext<?>(v8406)
  t306 = zext<?>(v8409)
  t307 = zext<?>(v8417)
  t308 = zext<?>(v8425)
  t309 = concat(0x0, (((~(v8444) & ~(v8448)) == 1) ? 0x1 : 0x0))
  t310 = zext<?>(v8452)
  t311 = zext<?>(v8455)
  t312 = zext<?>(v8464)
  t313 = zext<?>(v8472)
  t314 = concat(0x0, ((v8493 == 1) ? 0x1 : 0x0))
  t315 = zext<?>(v8497)
  t316 = concat(0x0, (((~(v8514) & ~(v8518)) == 1) ? 0x1 : 0x0))
  t317 = zext<?>(v8522)
  t318 = concat(extract<63:16>(v8523), (extract<15:0>(v8522) - zext<?>(v8532)))
  t319 = zext<?>(v8563)
  t320 = (v8564 << 0x36)
  t321 = (v8383 & v8108)
  t322 = (v8581 | v8572)
  t323 = (v8595 - v8588)
  t324 = (v8597 * v8605)
  t325 = (v8607 + v8588)
  t326 = (v8843 * v8136)
  t327 = (v8788 + v8855)
  t328 = (v8817 - v8855)
  t329 = (v8794 - v8855)
  t330 = -(v8855)
  t331 = (v8887 * v8895)
  t332 = (v8871 - v8897)
  t333 = (v8879 + v5777)
  t334 = (v8863 + v8897)
  t335 = (v8924 - v8897)
  t336 = (v8956 * v7484)
  t337 = (v8964 + v8948)
  t338 = (v8976 - v8978)
  t339 = (v8980 * v8605)
  t340 = (v8988 + v8978)
  t341 = (v9127 * v6300)
  t342 = -(v9135)
  t343 = (v9147 * v8895)
  t344 = concat(extract<63:8>(v9153), (v3920 | 0x1))
  t345 = zext<?>(v9163)
  t346 = (v9164 * v9013)
  t347 = (v9172 - v9166)
  t348 = (v9190 + v9188)
  t349 = (v9214 + v9204)
  t350 = (v9232 + v9230)
  t351 = -(v9204)
  t352 = (v9139 - v9149)
  t353 = (v9281 + v9273)
  t354 = (v9295 + v9303)
  t355 = (v9331 + v9323)
  t356 = (v9323 - v9341)
  t357 = (v9353 + v9345)
  t358 = (v9355 * v7238)
  t359 = (v9367 + v9135)
  t360 = (v9375 + v9149)
  t361 = (v9399 + v9341)
  t362 = (v9407 + v9363)
  t363 = (v9415 + v9030)
  t364 = (v9431 + v9423)
  t365 = extract<63:56>(v2048)
  t366 = extract<55:48>(v2048)
  t367 = extract<47:40>(v2048)
  t368 = extract<39:32>(v2048)
  t369 = extract<31:24>(v2048)
  t370 = extract<23:16>(v2048)
  t371 = extract<15:8>(v2048)
  t372 = extract<63:56>(v2050)
  t373 = extract<55:48>(v2050)
  t374 = extract<47:40>(v2050)
  t375 = extract<39:32>(v2050)
  t376 = extract<31:24>(v2050)
  t377 = extract<23:16>(v2050)
  t378 = extract<15:8>(v2050)
  t379 = extract<63:56>(v2054)
  t380 = extract<55:48>(v2054)
  t381 = extract<47:40>(v2054)
  t382 = extract<39:32>(v2054)
  t383 = extract<31:24>(v2054)
  t384 = extract<23:16>(v2054)
  t385 = extract<15:8>(v2054)
  t386 = extract<63:56>(v2058)
  t387 = extract<55:48>(v2058)
  t388 = extract<47:40>(v2058)
  t389 = extract<39:32>(v2058)
  t390 = extract<31:24>(v2058)
  t391 = extract<23:16>(v2058)
  t392 = extract<15:8>(v2058)
  t393 = extract<63:56>(v2056)
  t394 = extract<55:48>(v2056)
  t395 = extract<47:40>(v2056)
  t396 = extract<39:32>(v2056)
  t397 = extract<31:24>(v2056)
  t398 = extract<23:16>(v2056)
  t399 = extract<15:8>(v2056)
  t400 = extract<63:56>(v2051)
  t401 = extract<55:48>(v2051)
  t402 = extract<47:40>(v2051)
  t403 = extract<39:32>(v2051)
  t404 = extract<31:24>(v2051)
  t405 = extract<23:16>(v2051)
  t406 = extract<15:8>(v2051)
  t407 = extract<63:56>(v2053)
  t408 = extract<55:48>(v2053)
  t409 = extract<47:40>(v2053)
  t410 = extract<39:32>(v2053)
  t411 = extract<31:24>(v2053)
  t412 = extract<23:16>(v2053)
  t413 = extract<15:8>(v2053)
  t414 = extract<63:56>(v2055)
  t415 = extract<55:48>(v2055)
  t416 = extract<47:40>(v2055)
  t417 = extract<39:32>(v2055)
  t418 = extract<31:24>(v2055)
  t419 = extract<23:16>(v2055)
  t420 = extract<15:8>(v2055)
  t421 = extract<63:56>(v2057)
  t422 = extract<55:48>(v2057)
  t423 = extract<47:40>(v2057)
  t424 = extract<39:32>(v2057)
  t425 = extract<31:24>(v2057)
  t426 = extract<23:16>(v2057)
  t427 = extract<15:8>(v2057)
  t428 = extract<63:56>(v2403)
  t429 = extract<55:48>(v2403)
  t430 = extract<47:40>(v2403)
  t431 = extract<39:32>(v2403)
  t432 = extract<31:24>(v2403)
  t433 = extract<23:16>(v2403)
  t434 = extract<15:8>(v2403)
  t435 = extract<63:56>(v2059)
  t436 = extract<55:48>(v2059)
  t437 = extract<47:40>(v2059)
  t438 = extract<39:32>(v2059)
  t439 = extract<31:24>(v2059)
  t440 = extract<23:16>(v2059)
  t441 = extract<15:8>(v2059)
  t442 = extract<63:56>(v2049)
  t443 = extract<55:48>(v2049)
  t444 = extract<47:40>(v2049)
  t445 = extract<39:32>(v2049)
  t446 = extract<31:24>(v2049)
  t447 = extract<23:16>(v2049)
  t448 = extract<15:8>(v2049)
  t449 = extract<63:56>(v3101)
  t450 = extract<55:48>(v3101)
  t451 = extract<47:40>(v3101)
  t452 = extract<39:32>(v3101)
  t453 = extract<31:24>(v3101)
  t454 = extract<23:16>(v3101)
  t455 = extract<15:8>(v3101)
  t456 = extract<63:56>(v3114)
  t457 = extract<55:48>(v3114)
  t458 = extract<47:40>(v3114)
  t459 = extract<39:32>(v3114)
  t460 = extract<31:24>(v3114)
  t461 = extract<23:16>(v3114)
  t462 = extract<15:8>(v3114)
  t463 = extract<63:56>(v3127)
  t464 = extract<55:48>(v3127)
  t465 = extract<47:40>(v3127)
  t466 = extract<39:32>(v3127)
  t467 = extract<31:24>(v3127)
  t468 = extract<23:16>(v3127)
  t469 = extract<15:8>(v3127)
  t470 = extract<63:56>(v3166)
  t471 = extract<55:48>(v3166)
  t472 = extract<47:40>(v3166)
  t473 = extract<39:32>(v3166)
  t474 = extract<31:24>(v3166)
  t475 = extract<23:16>(v3166)
  t476 = extract<15:8>(v3166)
  t477 = extract<63:56>(v3192)
  t478 = extract<55:48>(v3192)
  t479 = extract<47:40>(v3192)
  t480 = extract<39:32>(v3192)
  t481 = extract<31:24>(v3192)
  t482 = extract<23:16>(v3192)
  t483 = extract<15:8>(v3192)
  t484 = extract<63:56>(v3207)
  t485 = extract<55:48>(v3207)
  t486 = extract<47:40>(v3207)
  t487 = extract<39:32>(v3207)
  t488 = extract<31:24>(v3207)
  t489 = extract<23:16>(v3207)
  t490 = extract<15:8>(v3207)
  t491 = extract<63:56>(v3205)
  t492 = extract<55:48>(v3205)
  t493 = extract<47:40>(v3205)
  t494 = extract<39:32>(v3205)
  t495 = extract<31:24>(v3205)
  t496 = extract<23:16>(v3205)
  t497 = extract<15:8>(v3205)
  t498 = extract<31:0>(v3280)
  t499 = extract<63:56>(v3288)
  t500 = extract<55:48>(v3288)
  t501 = extract<47:40>(v3288)
  t502 = extract<39:32>(v3288)
  t503 = extract<31:24>(v3280)
  t504 = extract<23:16>(v3280)
  t505 = extract<15:8>(v3280)
  t506 = extract<63:56>(v3263)
  t507 = extract<55:48>(v3263)
  t508 = extract<47:40>(v3263)
  t509 = extract<39:32>(v3263)
  t510 = extract<31:24>(v3263)
  t511 = extract<23:16>(v3263)
  t512 = extract<15:8>(v3263)
  t513 = extract<63:56>(v3351)
  t514 = extract<55:48>(v3351)
  t515 = extract<47:40>(v3351)
  t516 = extract<39:32>(v3351)
  t517 = extract<31:24>(v3351)
  t518 = extract<23:16>(v3351)
  t519 = extract<15:8>(v3351)
  t520 = extract<31:0>(v3263)
  t521 = (v3387 & 0x7ffffff)
  t522 = -(v3403)
  t523 = (extract<31:0>(v3358) + extract<31:0>(v3428))
  t524 = (v3430 & 0x7ffffff)
  t525 = -(v3443)
  t526 = (extract<31:0>(v3482) & extract<31:0>(v3428))
  t527 = (v3484 | extract<31:0>(v3466))
  t528 = (v3492 + v3287)
  t529 = (v3514 >> 0x9)
  t530 = (v3548 & 0x1)
  t531 = extract<63:56>(v3564)
  t532 = extract<55:48>(v3564)
  t533 = extract<47:40>(v3564)
  t534 = extract<39:32>(v3564)
  t535 = extract<31:24>(v3564)
  t536 = extract<23:16>(v3564)
  t537 = extract<15:8>(v3564)
  t538 = extract<31:0>(v3564)
  t539 = (((((v3886 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3556) & extract<7:0>(v3564)) ^ extract<7:0>(v3556)))) & extract<7:0>(v3564)) ^ (((v3886 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3556) & extract<7:0>(v3564)) ^ extract<7:0>(v3556)))))
  t540 = zext<?>(v3920)
  t541 = extract<63:56>(v3922)
  t542 = extract<55:48>(v3922)
  t543 = extract<47:40>(v3922)
  t544 = extract<39:32>(v3922)
  t545 = extract<31:24>(v3921)
  t546 = extract<23:16>(v3921)
  t547 = extract<15:8>(v3921)
  t548 = extract<63:56>(v3997)
  t549 = extract<55:48>(v3997)
  t550 = extract<47:40>(v3997)
  t551 = extract<39:32>(v3997)
  t552 = extract<31:24>(v3997)
  t553 = extract<23:16>(v3997)
  t554 = extract<15:8>(v3997)
  t555 = (v4143 & 0x7ffffff)
  t556 = -(v4164)
  t557 = (extract<31:0>(v4189) + extract<31:0>(v4187))
  t558 = (v4191 & 0x7ffffff)
  t559 = -(v4212)
  t560 = (extract<31:0>(v4251) & extract<31:0>(v4187))
  t561 = (v4253 | extract<31:0>(v4235))
  t562 = (v4261 + v3287)
  t563 = (v4269 >> 0x9)
  t564 = (v4325 & 0x1)
  t565 = extract<31:0>(v4676)
  t566 = ~((((((v4649 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4333) & extract<7:0>(v4357)) ^ extract<7:0>(v4333)))) & extract<7:0>(v4357)) ^ (((v4649 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4333) & extract<7:0>(v4357)) ^ extract<7:0>(v4333))))))
  t567 = zext<?>(v4688)
  t568 = (v4689 & 0x1)
  t569 = extract<63:56>(v4693)
  t570 = extract<55:48>(v4693)
  t571 = extract<47:40>(v4693)
  t572 = extract<39:32>(v4693)
  t573 = extract<31:24>(v4692)
  t574 = extract<23:16>(v4692)
  t575 = extract<15:8>(v4692)
  t576 = extract<63:56>(v5005)
  t577 = extract<55:48>(v5005)
  t578 = extract<47:40>(v5005)
  t579 = extract<39:32>(v5005)
  t580 = extract<31:24>(v5005)
  t581 = extract<23:16>(v5005)
  t582 = extract<15:8>(v5005)
  t583 = extract<63:56>(v5087)
  t584 = extract<55:48>(v5087)
  t585 = extract<47:40>(v5087)
  t586 = extract<39:32>(v5087)
  t587 = extract<31:24>(v5087)
  t588 = extract<23:16>(v5087)
  t589 = extract<15:8>(v5087)
  t590 = extract<63:56>(v5189)
  t591 = extract<55:48>(v5189)
  t592 = extract<47:40>(v5189)
  t593 = extract<39:32>(v5189)
  t594 = extract<31:24>(v5189)
  t595 = extract<23:16>(v5189)
  t596 = extract<15:8>(v5189)
  t597 = extract<63:56>(v5277)
  t598 = extract<55:48>(v5277)
  t599 = extract<47:40>(v5277)
  t600 = extract<39:32>(v5277)
  t601 = extract<31:24>(v5277)
  t602 = extract<23:16>(v5277)
  t603 = extract<15:8>(v5277)
  t604 = extract<63:56>(v5367)
  t605 = extract<55:48>(v5367)
  t606 = extract<47:40>(v5367)
  t607 = extract<39:32>(v5367)
  t608 = extract<31:24>(v5367)
  t609 = extract<23:16>(v5367)
  t610 = extract<15:8>(v5367)
  t611 = extract<63:56>(v5488)
  t612 = extract<55:48>(v5488)
  t613 = extract<47:40>(v5488)
  t614 = extract<39:32>(v5488)
  t615 = extract<31:24>(v5488)
  t616 = extract<23:16>(v5488)
  t617 = extract<15:8>(v5488)
  t618 = extract<63:56>(v6225)
  t619 = extract<55:48>(v6225)
  t620 = extract<47:40>(v6225)
  t621 = extract<39:32>(v6225)
  t622 = extract<31:24>(v6225)
  t623 = extract<23:16>(v6225)
  t624 = extract<15:8>(v6225)
  t625 = (((((v4649 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4333) & extract<7:0>(v4357)) ^ extract<7:0>(v4333)))) & extract<7:0>(v4357)) ^ (((v4649 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4333) & extract<7:0>(v4357)) ^ extract<7:0>(v4333)))))
  t626 = zext<?>(v6298)
  t627 = extract<63:56>(v6300)
  t628 = extract<55:48>(v6300)
  t629 = extract<47:40>(v6300)
  t630 = extract<39:32>(v6300)
  t631 = extract<31:24>(v6299)
  t632 = extract<23:16>(v6299)
  t633 = extract<15:8>(v6299)
  t634 = extract<63:56>(v6542)
  t635 = extract<55:48>(v6542)
  t636 = extract<47:40>(v6542)
  t637 = extract<39:32>(v6542)
  t638 = extract<31:24>(v6542)
  t639 = extract<23:16>(v6542)
  t640 = extract<15:8>(v6542)
  t641 = (extract<31:0>(v7235) & 0x1)
  t642 = extract<63:56>(v7238)
  t643 = extract<55:48>(v7238)
  t644 = extract<47:40>(v7238)
  t645 = extract<39:32>(v7238)
  t646 = extract<31:24>(v7237)
  t647 = extract<23:16>(v7237)
  t648 = extract<15:8>(v7237)
  t649 = extract<63:56>(v7366)
  t650 = extract<55:48>(v7366)
  t651 = extract<47:40>(v7366)
  t652 = extract<39:32>(v7366)
  t653 = extract<31:24>(v7366)
  t654 = extract<23:16>(v7366)
  t655 = extract<15:8>(v7366)
  t656 = extract<63:56>(v7484)
  t657 = extract<55:48>(v7484)
  t658 = extract<47:40>(v7484)
  t659 = extract<39:32>(v7484)
  t660 = extract<31:24>(v7484)
  t661 = extract<23:16>(v7484)
  t662 = extract<15:8>(v7484)
  t663 = extract<63:56>(v7506)
  t664 = extract<55:48>(v7506)
  t665 = extract<47:40>(v7506)
  t666 = extract<39:32>(v7506)
  t667 = extract<31:24>(v7506)
  t668 = extract<23:16>(v7506)
  t669 = extract<15:8>(v7506)
  t670 = extract<63:56>(v7541)
  t671 = extract<55:48>(v7541)
  t672 = extract<47:40>(v7541)
  t673 = extract<39:32>(v7541)
  t674 = extract<31:24>(v7541)
  t675 = extract<23:16>(v7541)
  t676 = extract<15:8>(v7541)
  t677 = extract<63:56>(v7575)
  t678 = extract<55:48>(v7575)
  t679 = extract<47:40>(v7575)
  t680 = extract<39:32>(v7575)
  t681 = extract<31:24>(v7575)
  t682 = extract<23:16>(v7575)
  t683 = extract<15:8>(v7575)
  t684 = extract<63:56>(v8302)
  t685 = extract<55:48>(v8302)
  t686 = extract<47:40>(v8302)
  t687 = extract<39:32>(v8302)
  t688 = extract<31:24>(v8302)
  t689 = extract<23:16>(v8302)
  t690 = extract<15:8>(v8302)
  t691 = extract<31:0>(v8325)
  t692 = (v8334 | 0x1fffff)
  t693 = (0x1fffff + extract<31:0>(v8325))
  t694 = (v8345 - v8337)
  t695 = extract<31:0>(v8321)
  t696 = (v8372 & 0x7ffffff)
  t697 = extract<31:0>((0xffffffffffffffff + v8321))
  t698 = (v8390 & 0x7ffffff)
  t699 = (v8406 & 0x7ffffff)
  t700 = (v8354 & 0x7ffffff)
  t701 = (v8393 & 0x7ffffff)
  t702 = (v8398 - v8425)
  t703 = extract<31:0>((v8325 + v8450))
  t704 = (v8452 + 0x1fffff)
  t705 = (v8455 & 0x7ffffff)
  t706 = (v8337 + extract<31:0>(v8450))
  t707 = (v8472 & 0x7ffffff)
  t708 = (extract<31:0>(v8495) & extract<31:0>(v8450))
  t709 = (v8417 - v8464)
  t710 = (extract<31:0>(v8520) | v8497)
  t711 = (v8464 - v8409)
  t712 = -(extract<31:0>(v8538))
  t713 = extract<63:56>(v8611)
  t714 = extract<55:48>(v8611)
  t715 = extract<47:40>(v8611)
  t716 = extract<39:32>(v8611)
  t717 = extract<31:24>(v8611)
  t718 = extract<23:16>(v8611)
  t719 = extract<15:8>(v8611)
  t720 = extract<63:56>(v9030)
  t721 = extract<55:48>(v9030)
  t722 = extract<47:40>(v9030)
  t723 = extract<39:32>(v9030)
  t724 = extract<31:24>(v9030)
  t725 = extract<23:16>(v9030)
  t726 = extract<15:8>(v9030)
  t727 = extract<63:56>(v9043)
  t728 = extract<55:48>(v9043)
  t729 = extract<47:40>(v9043)
  t730 = extract<39:32>(v9043)
  t731 = extract<31:24>(v9043)
  t732 = extract<23:16>(v9043)
  t733 = extract<15:8>(v9043)
  t734 = extract<63:56>(v9056)
  t735 = extract<55:48>(v9056)
  t736 = extract<47:40>(v9056)
  t737 = extract<39:32>(v9056)
  t738 = extract<31:24>(v9056)
  t739 = extract<23:16>(v9056)
  t740 = extract<15:8>(v9056)
  t741 = extract<63:56>(v9069)
  t742 = extract<55:48>(v9069)
  t743 = extract<47:40>(v9069)
  t744 = extract<39:32>(v9069)
  t745 = extract<31:24>(v9069)
  t746 = extract<23:16>(v9069)
  t747 = extract<15:8>(v9069)
  t748 = extract<63:56>(v9082)
  t749 = extract<55:48>(v9082)
  t750 = extract<47:40>(v9082)
  t751 = extract<39:32>(v9082)
  t752 = extract<31:24>(v9082)
  t753 = extract<23:16>(v9082)
  t754 = extract<15:8>(v9082)
  t755 = extract<63:56>(v8968)
  t756 = extract<55:48>(v8968)
  t757 = extract<47:40>(v8968)
  t758 = extract<39:32>(v8968)
  t759 = extract<31:24>(v8968)
  t760 = extract<23:16>(v8968)
  t761 = extract<15:8>(v8968)
  t762 = extract<63:56>(v8992)
  t763 = extract<55:48>(v8992)
  t764 = extract<47:40>(v8992)
  t765 = extract<39:32>(v8992)
  t766 = extract<31:24>(v8992)
  t767 = extract<23:16>(v8992)
  t768 = extract<15:8>(v8992)
  t769 = (v3920 | 0x1)
  t770 = zext<?>(v9162)
  t771 = extract<63:56>(v9254)
  t772 = extract<55:48>(v9254)
  t773 = extract<47:40>(v9254)
  t774 = extract<39:32>(v9254)
  t775 = extract<31:24>(v9254)
  t776 = extract<23:16>(v9254)
  t777 = extract<15:8>(v9254)
  t778 = extract<7:0>(v9499)
  t779 = (0x2 * extract<7:0>(v9499))
  t780 = (0x3 * extract<7:0>(v9499))
  t781 = (0x4 * extract<7:0>(v9499))
  t782 = (0x5 * extract<7:0>(v9499))
  t783 = (0x6 * extract<7:0>(v9499))
  t784 = (0x7 * extract<7:0>(v9499))
  t785 = (0x8 * extract<7:0>(v9499))
  t786 = (0x9 * extract<7:0>(v9499))
  t787 = (0xa * extract<7:0>(v9499))
  t788 = (0xb * extract<7:0>(v9499))
  t789 = (0xc * extract<7:0>(v9499))
  t790 = (0xd * extract<7:0>(v9499))
  t791 = (0xe * extract<7:0>(v9499))
  t792 = (0xf * extract<7:0>(v9499))
  t793 = (0x10 * extract<7:0>(v9499))
  t794 = (0x11 * extract<7:0>(v9499))
  t795 = (0x12 * extract<7:0>(v9499))
  t796 = (0x13 * extract<7:0>(v9499))
  t797 = (0x14 * extract<7:0>(v9499))
  t798 = (0x15 * extract<7:0>(v9499))
  t799 = (0x16 * extract<7:0>(v9499))
  t800 = (0x17 * extract<7:0>(v9499))
  t801 = (0x18 * extract<7:0>(v9499))
  t802 = (0x19 * extract<7:0>(v9499))
  t803 = (0x1a * extract<7:0>(v9499))
  t804 = (0x1b * extract<7:0>(v9499))
  t805 = (0x1c * extract<7:0>(v9499))
  t806 = (0x1d * extract<7:0>(v9499))
  t807 = (0x1e * extract<7:0>(v9499))
  t808 = (0x1f * extract<7:0>(v9499))
  t809 = (0x20 * extract<7:0>(v9499))
  t810 = (0x21 * extract<7:0>(v9499))
  t811 = (0x22 * extract<7:0>(v9499))
  t812 = (0x23 * extract<7:0>(v9499))
  t813 = (0x24 * extract<7:0>(v9499))
  t814 = (0x25 * extract<7:0>(v9499))
  t815 = (0x26 * extract<7:0>(v9499))
  t816 = (0x27 * extract<7:0>(v9499))
  t817 = (0x28 * extract<7:0>(v9499))
  t818 = (0x29 * extract<7:0>(v9499))
  t819 = (0x2a * extract<7:0>(v9499))
  t820 = (0x2b * extract<7:0>(v9499))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401be7ae: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a40f49: mov rbp, rsp
    rbp = v2770;

    // 0x142a40f5f: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x142a40fa8: imul rax, rsi
    rax = v2821;

    // 0x142a40fc5: mov rdi, rdx
    rdi = v2809;

    // 0x142a40fc8: mov rsi, rdx
    rsi = v2809;

    // 0x142a40ffc: mov rcx, rsi
    rcx = v2905;

    // 0x142a4104f: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142a4105a: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x142a41066: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142a41072: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142a41081: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142a4108d: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142a4109c: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142a410ab: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142a410b7: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142a410c3: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x142a410cb: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142a410ec: mov rax, rcx
    rax = v3220;

    // 0x142a410f7: imul r8, r11
    r8 = t1;

    // 0x142a41102: mov rdx, r8
    rdx = v3263;

    // 0x142a41105: shr rdx, 0x36
    rdx = t2;

    // 0x142a41109: add edx, eax
    rdx = t3;

    // 0x142a4110b: mov r12, rdx
    r12 = v3288;

    // 0x142a41112: mov r10, rcx
    r10 = v3220;

    // 0x142a41130: mov rdx, r8
    rdx = v3263;

    // 0x142a41133: shr rdx, 0x1b
    rdx = t4;

    // 0x142a41137: mov rdi, rdx
    rdi = v3351;

    // 0x142a41148: lea esi, [r8 + rcx]
    rsi = t5;

    // 0x142a4114c: mov r14, rcx
    r14 = v3220;

    // 0x142a41153: and esi, ebx
    rsi = t6;

    // 0x142a4115f: seta dl
    rdx = t7;

    // 0x142a41162: add edi, edx
    rdi = t8;

    // 0x142a41164: lea eax, [rdi + r10]
    rax = t8;

    // 0x142a41168: mov ecx, eax
    rcx = t8;

    // 0x142a4116a: and ecx, r8d
    rcx = t9;

    // 0x142a41173: seta r8b
    r8 = t10;

    // 0x142a4117f: sete cl
    rcx = t11;

    // 0x142a41182: and ecx, edx
    rcx = t12;

    // 0x142a41184: or ecx, r8d
    rcx = t13;

    // 0x142a41187: shl rax, 0x1b
    rax = t14;

    // 0x142a4118b: or rsi, rax
    rsi = t15;

    // 0x142a4118e: add ecx, r12d
    rcx = t16;

    // 0x142a41191: mov r9d, ecx
    r9 = t16;

    // 0x142a41194: shl rcx, 0x36
    rcx = t17;

    // 0x142a411a2: and rsi, rax
    rsi = t18;

    // 0x142a411a5: or rsi, rcx
    rsi = t19;

    // 0x142a411a8: shr r9d, 9
    r9 = t20;

    // 0x142a411ac: and r9d, 1
    r9 = t21;

    // 0x142a411b0: shr r11, 0x3f
    r11 = t22;

    // 0x142a411b8: mov rdi, r14
    rdi = v3390;

    // 0x142a411bf: mov r12d, r11d
    r12 = t23;

    // 0x142a411c2: xor r12b, dil
    r12 = t24;

    // 0x142a411c7: xor bl, r9b
    rbx = t25;

    // 0x142a411d4: mov r11, rsi
    r11 = v3541;

    // 0x142a411d7: xor r11, rax
    r11 = t26;

    // 0x142a411da: imul r11, rax
    r11 = t27;

    // 0x142a411de: mov rcx, r11
    rcx = v3621;

    // 0x142a411e1: shr rcx, 0x3c
    rcx = t28;

    // 0x142a411e5: mov r14, r11
    r14 = v3621;

    // 0x142a411e8: shr r14, 0x20
    r14 = t29;

    // 0x142a411ec: shr r14, cl
    r14 = t30;

    // 0x142a411ef: and bl, r12b
    rbx = t31;

    // 0x142a411f2: xor bl, r9b
    rbx = t32;

    // 0x142a411f5: xor r14, r11
    r14 = t33;

    // 0x142a411f8: imul r14, rax
    r14 = t34;

    // 0x142a41206: mov r11, rsi
    r11 = v3541;

    // 0x142a41209: xor r11, r9
    r11 = t35;

    // 0x142a4120c: imul r11, r9
    r11 = t36;

    // 0x142a41210: mov rcx, r11
    rcx = v3686;

    // 0x142a41213: shr rcx, 0x3c
    rcx = t37;

    // 0x142a41217: mov rax, r11
    rax = v3686;

    // 0x142a4121a: shr rax, 0x20
    rax = t38;

    // 0x142a4121e: shr rax, cl
    rax = t39;

    // 0x142a41221: xor rax, r11
    rax = t40;

    // 0x142a41224: imul rax, r9
    rax = t41;

    // 0x142a41228: xor rax, r14
    rax = t42;

    // 0x142a41235: mov rdx, rsi
    rdx = v3541;

    // 0x142a41238: xor rdx, r11
    rdx = t43;

    // 0x142a4123b: imul rdx, r11
    rdx = t44;

    // 0x142a4123f: mov rcx, rdx
    rcx = v3744;

    // 0x142a41242: shr rcx, 0x3c
    rcx = t45;

    // 0x142a41246: mov r9, rdx
    r9 = v3744;

    // 0x142a41249: shr r9, 0x20
    r9 = t46;

    // 0x142a4124d: shr r9, cl
    r9 = t47;

    // 0x142a4125a: xor r8, rax
    r8 = t48;

    // 0x142a4125d: xor r9, rdx
    r9 = t49;

    // 0x142a41260: imul r9, r11
    r9 = t50;

    // 0x142a41264: xor r9, r14
    r9 = t51;

    // 0x142a41271: xor rsi, rax
    rsi = t52;

    // 0x142a41274: imul rsi, rax
    rsi = t53;

    // 0x142a41278: mov rcx, rsi
    rcx = v3809;

    // 0x142a4127b: shr rcx, 0x3c
    rcx = t54;

    // 0x142a4127f: mov rdx, rsi
    rdx = v3809;

    // 0x142a41282: shr rdx, 0x20
    rdx = t55;

    // 0x142a41286: shr rdx, cl
    rdx = t56;

    // 0x142a41293: xor rcx, r9
    rcx = t57;

    // 0x142a41296: or rcx, r8
    rcx = t58;

    // 0x142a41299: xor rdx, rsi
    rdx = t59;

    // 0x142a4129c: imul rdx, rax
    rdx = t60;

    // 0x142a412a0: xor rdx, r14
    rdx = t61;

    // 0x142a412ad: xor rax, rdx
    rax = t62;

    // 0x142a412b0: or rax, rcx
    rax = t63;

    // 0x142a412b3: not bl
    rbx = t64;

    // 0x142a412b5: setne al
    rax = t65;

    // 0x142a412b8: and al, bl
    rax = t66;

    // 0x142a412ba: xor dil, al
    rdi = t67;

    // 0x142a412bd: and dil, r12b
    rdi = t68;

    // 0x142a412c0: xor dil, al
    rdi = t69;

    // 0x142a412c3: movzx eax, dil
    rax = t70;

    // 0x142a412cb: imul rax, r13
    rax = t71;

    // 0x142a412e0: mov rcx, r9
    rcx = v3952;

    // 0x142a412e3: sub rcx, rax
    rcx = t72;

    // 0x142a412e6: add rax, r15
    rax = t73;

    // 0x142a412e9: imul rcx, qword ptr [rbp - 0x38]
    rcx = v3962;

    // 0x142a41306: mov r14, qword ptr [rbp - 0x78]
    r14 = v3192;

    // 0x142a4130a: sub rcx, r14
    rcx = t74;

    // 0x142a41360: add eax, dword ptr [rbp - 0x90]
    rax = t75;

    // 0x142a41366: mov r11, qword ptr [rbp - 0x68]
    r11 = v3288;

    // 0x142a4136a: add r11d, r13d
    r11 = t3;

    // 0x142a41373: and eax, r8d
    rax = t76;

    // 0x142a4137a: seta bl
    rbx = t77;

    // 0x142a4137d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3351;

    // 0x142a41384: add ecx, ebx
    rcx = t78;

    // 0x142a41386: add r10d, ecx
    r10 = t78;

    // 0x142a41389: mov r15, rcx
    r15 = v4192;

    // 0x142a4138c: mov ecx, r10d
    rcx = t78;

    // 0x142a4138f: and ecx, r8d
    rcx = t79;

    // 0x142a41397: seta r8b
    r8 = t80;

    // 0x142a413a4: sete cl
    rcx = t81;

    // 0x142a413a7: and ecx, ebx
    rcx = t82;

    // 0x142a413a9: or ecx, r8d
    rcx = t83;

    // 0x142a413ac: add ecx, r11d
    rcx = t84;

    // 0x142a413b3: shl r10, 0x1b
    r10 = t85;

    // 0x142a413b7: or rax, r10
    rax = t86;

    // 0x142a413ba: mov edx, ecx
    rdx = t84;

    // 0x142a413bc: shl rcx, 0x36
    rcx = t87;

    // 0x142a413ca: and rax, r8
    rax = t88;

    // 0x142a413cd: or rax, rcx
    rax = t89;

    // 0x142a413d0: shr edx, 9
    rdx = t90;

    // 0x142a413d3: and edx, 1
    rdx = t91;

    // 0x142a413de: mov r11, qword ptr [rbp - 0x80]
    r11 = v3564;

    // 0x142a413e2: xor r11b, r13b
    r11 = v4355;

    // 0x142a413e8: xor bl, dl
    rbx = t92;

    // 0x142a413ea: and bl, r11b
    rbx = t93;

    // 0x142a413f7: mov r15, rax
    r15 = v4318;

    // 0x142a413fa: xor r15, r8
    r15 = t94;

    // 0x142a413fd: imul r15, r8
    r15 = t95;

    // 0x142a41401: mov rcx, r15
    rcx = v4391;

    // 0x142a41404: shr rcx, 0x3c
    rcx = t96;

    // 0x142a41408: mov r10, r15
    r10 = v4391;

    // 0x142a4140b: shr r10, 0x20
    r10 = t97;

    // 0x142a4140f: shr r10, cl
    r10 = t98;

    // 0x142a41412: xor bl, dl
    rbx = t99;

    // 0x142a41414: xor r10, r15
    r10 = t100;

    // 0x142a41417: imul r10, r8
    r10 = t101;

    // 0x142a41425: mov r8, rax
    r8 = v4318;

    // 0x142a41428: xor r8, rdx
    r8 = t102;

    // 0x142a4142b: imul r8, rdx
    r8 = t103;

    // 0x142a4142f: mov rcx, r8
    rcx = v4449;

    // 0x142a41432: shr rcx, 0x3c
    rcx = t104;

    // 0x142a41436: mov r12, r8
    r12 = v4449;

    // 0x142a41439: shr r12, 0x20
    r12 = t105;

    // 0x142a4143d: shr r12, cl
    r12 = t106;

    // 0x142a41440: xor r12, r8
    r12 = t107;

    // 0x142a41443: imul r12, rdx
    r12 = t108;

    // 0x142a41447: xor r12, r10
    r12 = t109;

    // 0x142a41454: xor r15, r12
    r15 = t110;

    // 0x142a41461: mov r8, rax
    r8 = v4318;

    // 0x142a41464: xor r8, rdx
    r8 = t111;

    // 0x142a41467: imul r8, rdx
    r8 = t112;

    // 0x142a4146b: mov rcx, r8
    rcx = v4516;

    // 0x142a4146e: shr rcx, 0x3c
    rcx = t113;

    // 0x142a41472: mov r12, r8
    r12 = v4516;

    // 0x142a41475: shr r12, 0x20
    r12 = t114;

    // 0x142a41479: shr r12, cl
    r12 = t115;

    // 0x142a4147c: xor r12, r8
    r12 = t116;

    // 0x142a4147f: imul r12, rdx
    r12 = t117;

    // 0x142a41483: xor r12, r10
    r12 = t118;

    // 0x142a41490: xor rdx, r12
    rdx = t119;

    // 0x142a4149d: xor rax, r8
    rax = t120;

    // 0x142a414a0: imul rax, r8
    rax = t121;

    // 0x142a414a4: mov rcx, rax
    rcx = v4581;

    // 0x142a414a7: shr rcx, 0x3c
    rcx = t122;

    // 0x142a414ab: mov r12, rax
    r12 = v4581;

    // 0x142a414ae: shr r12, 0x20
    r12 = t123;

    // 0x142a414b2: shr r12, cl
    r12 = t124;

    // 0x142a414b5: or rdx, r15
    rdx = t125;

    // 0x142a414b8: xor r12, rax
    r12 = t126;

    // 0x142a414bb: imul r12, r8
    r12 = t127;

    // 0x142a414bf: xor r12, r10
    r12 = t128;

    // 0x142a414cc: xor rax, r12
    rax = t129;

    // 0x142a414cf: or rax, rdx
    rax = t130;

    // 0x142a414d2: not bl
    rbx = t131;

    // 0x142a414d4: setne al
    rax = t132;

    // 0x142a414d7: and al, bl
    rax = t133;

    // 0x142a414d9: xor r13b, al
    r13 = t134;

    // 0x142a414dc: and r13b, r11b
    r13 = t135;

    // 0x142a414df: xor r13b, al
    r13 = t136;

    // 0x142a414e2: mov eax, r13d
    rax = t137;

    // 0x142a414e5: not al
    rax = t138;

    // 0x142a414e7: movzx ecx, al
    rcx = t139;

    // 0x142a414ea: and ecx, 1
    rcx = t140;

    // 0x142a414f1: or rcx, qword ptr [rbp - 0x28]
    rcx = t141;

    // 0x142a414f5: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3997;

    // 0x142a414f9: lea rdx, [rsi + rbx]
    rdx = t142;

    // 0x142a414fd: imul rdx, rcx
    rdx = t143;

    // 0x142a41508: mov r11, r10
    r11 = v4726;

    // 0x142a4150b: sub r11, r14
    r11 = t144;

    // 0x142a4150e: add rsi, r11
    rsi = t145;

    // 0x142a41511: sub rsi, rdx
    rsi = t146;

    // 0x142a41514: add rdi, r14
    rdi = t147;

    // 0x142a41517: add rdi, rdx
    rdi = t148;

    // 0x142a4151a: mov r8, qword ptr [rbp - 0x38]
    r8 = v2857;

    // 0x142a4151e: imul rsi, r8
    rsi = v4746;

    // 0x142a41522: add rdi, rsi
    rdi = t149;

    // 0x142a4152f: mov rsi, qword ptr [rbp - 8]
    rsi = v3220;

    // 0x142a41537: mov rax, qword ptr [rbp - 0x10]
    rax = v3224;

    // 0x142a4153b: imul rax, rcx
    rax = t150;

    // 0x142a4153f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3051;

    // 0x142a41546: add rdx, rax
    rdx = t151;

    // 0x142a41549: sub r9, rax
    r9 = t152;

    // 0x142a4154c: imul r9, r8
    r9 = v4815;

    // 0x142a41550: mov rdi, r8
    rdi = v4770;

    // 0x142a41565: mov rax, qword ptr [rbp - 0x50]
    rax = v2805;

    // 0x142a41579: mov r8, rbx
    r8 = v4718;

    // 0x142a4157c: lea rsi, [rdx + rbx]
    rsi = t153;

    // 0x142a41580: imul rsi, rcx
    rsi = t154;

    // 0x142a41584: add rdx, r11
    rdx = t155;

    // 0x142a41587: sub rdx, rsi
    rdx = t156;

    // 0x142a4158a: add r15, r14
    r15 = t157;

    // 0x142a4158d: add r15, rsi
    r15 = t158;

    // 0x142a41590: imul rdx, rdi
    rdx = v4879;

    // 0x142a41594: add r15, rdx
    r15 = t159;

    // 0x142a415b1: lea rsi, [rdx + rbx]
    rsi = t160;

    // 0x142a415b5: imul rsi, rcx
    rsi = t161;

    // 0x142a415b9: add rdx, r11
    rdx = t162;

    // 0x142a415bc: sub rdx, rsi
    rdx = t163;

    // 0x142a415bf: add r12, r14
    r12 = t164;

    // 0x142a415c2: add r12, rsi
    r12 = t165;

    // 0x142a415c5: imul rdx, rdi
    rdx = v4948;

    // 0x142a415c9: add r12, rdx
    r12 = t166;

    // 0x142a415d6: mov rsi, rax
    rsi = v4844;

    // 0x142a415e6: add rax, r14
    rax = t167;

    // 0x142a415e9: add rax, rdx
    rax = t168;

    // 0x142a415fd: mov rbx, rsi
    rbx = v4986;

    // 0x142a4160d: lea rsi, [rdx + r8]
    rsi = t169;

    // 0x142a41611: imul rsi, rcx
    rsi = t170;

    // 0x142a41615: add rdx, r11
    rdx = t171;

    // 0x142a41618: sub rdx, rsi
    rdx = t172;

    // 0x142a4161b: add rax, r14
    rax = t173;

    // 0x142a4161e: add rax, rsi
    rax = t174;

    // 0x142a41621: imul rdx, rdi
    rdx = v5059;

    // 0x142a41625: add rax, rdx
    rax = t175;

    // 0x142a41640: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3153;

    // 0x142a41657: mov rax, r8
    rax = v5108;

    // 0x142a4165e: imul r8, rcx
    r8 = t176;

    // 0x142a41668: sub rsi, r8
    rsi = t177;

    // 0x142a4166e: add rax, r8
    rax = t178;

    // 0x142a41671: imul rsi, rdi
    rsi = v5161;

    // 0x142a41675: add rax, rsi
    rax = t179;

    // 0x142a4169c: imul rdx, rcx
    rdx = t180;

    // 0x142a416a0: sub rsi, rdx
    rsi = t181;

    // 0x142a416a6: mov r10, r9
    r10 = v5117;

    // 0x142a416a9: add rax, rdx
    rax = t182;

    // 0x142a416ac: imul rsi, rdi
    rsi = v5247;

    // 0x142a416b0: add rax, rsi
    rax = t183;

    // 0x142a416d1: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3997;

    // 0x142a416d5: add rsi, rdx
    rsi = t184;

    // 0x142a416d8: add rdx, r11
    rdx = t185;

    // 0x142a416db: add rax, r14
    rax = t186;

    // 0x142a416de: imul rsi, rcx
    rsi = t187;

    // 0x142a416e2: sub rdx, rsi
    rdx = t188;

    // 0x142a416e5: add rax, rsi
    rax = t189;

    // 0x142a416e8: imul rdx, rdi
    rdx = v5345;

    // 0x142a416ec: mov r8, rdi
    r8 = v4827;

    // 0x142a416ef: add rax, rdx
    rax = t190;

    // 0x142a41706: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3140;

    // 0x142a41717: mov rdx, rax
    rdx = v5407;

    // 0x142a41727: imul rax, rcx
    rax = t191;

    // 0x142a4173b: sub rcx, rax
    rcx = t192;

    // 0x142a41748: add rdx, rcx
    rdx = t193;

    // 0x142a4174e: add rsi, rax
    rsi = t194;

    // 0x142a41751: imul rdx, r8
    rdx = v5458;

    // 0x142a41755: mov r11, r8
    r11 = v5365;

    // 0x142a41758: add rsi, rdx
    rsi = t195;

    // 0x142a41762: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3179;

    // 0x142a41766: mov rsi, rdi
    rsi = v5507;

    // 0x142a41777: mov rax, rsi
    rax = v5511;

    // 0x142a4177d: mov rcx, rax
    rcx = v5522;

    // 0x142a417ca: add rax, rcx
    rax = v5527;

    // 0x142a417dd: add r8, r8
    r8 = v5618;

    // 0x142a417ea: add rcx, rax
    rcx = v5633;

    // 0x142a417ed: mov r9, rcx
    r9 = v5635;

    // 0x142a417f0: sub rcx, r8
    rcx = v5635;

    // 0x142a417f9: mov rbx, rax
    rbx = v5600;

    // 0x142a4183a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4829;

    // 0x142a41859: mov rax, rbx
    rax = v5777;

    // 0x142a41879: imul rcx, r11
    rcx = v5815;

    // 0x142a4189c: mov rax, rcx
    rax = v5858;

    // 0x142a4189f: mov r9, rcx
    r9 = v5858;

    // 0x142a418a2: xor rax, rdx
    rax = v5862;

    // 0x142a418a9: mov rcx, rax
    rcx = v5875;

    // 0x142a418b0: mov rsi, rax
    rsi = v5875;

    // 0x142a418bd: mov r8, rsi
    r8 = v5904;

    // 0x142a418ca: mov rdi, r9
    rdi = v5866;

    // 0x142a418cd: xor rdi, rsi
    rdi = v5913;

    // 0x142a418d4: mov rcx, rdi
    rcx = v5924;

    // 0x142a418db: mov rax, rdi
    rax = v5924;

    // 0x142a418fa: mov rsi, r9
    rsi = v5866;

    // 0x142a418fd: mov r10, r9
    r10 = v5866;

    // 0x142a41900: xor rsi, rdx
    rsi = v5968;

    // 0x142a41907: mov rcx, rsi
    rcx = v5981;

    // 0x142a4190e: mov rdi, rsi
    rdi = v5981;

    // 0x142a41915: shr rdi, cl
    rdi = v5996;

    // 0x142a4192f: mov r9, rcx
    r9 = v6030;

    // 0x142a41940: mov rsi, r10
    rsi = v5972;

    // 0x142a41947: xor rsi, rdx
    rsi = v6050;

    // 0x142a4194e: mov rcx, rsi
    rcx = v6072;

    // 0x142a41955: mov rdi, rsi
    rdi = v6072;

    // 0x142a419a3: mov rdi, r10
    rdi = v5972;

    // 0x142a419a6: xor rdi, rsi
    rdi = v6183;

    // 0x142a419ad: mov rcx, rdi
    rcx = v6194;

    // 0x142a419b4: mov r9, rdi
    r9 = v6194;

    // 0x142a419c8: mov r8, qword ptr [rbp - 0x30]
    r8 = v5005;

    // 0x142a419f9: movzx ecx, r13b
    rcx = t196;

    // 0x142a41a01: mov rdx, rax
    rdx = v6280;

    // 0x142a41a12: sub r15, rdx
    r15 = v6319;

    // 0x142a41a15: imul r15, rcx
    r15 = t197;

    // 0x142a41a23: mov r8, qword ptr [rbp - 8]
    r8 = v3220;

    // 0x142a41a27: mov rdi, r8
    rdi = v6335;

    // 0x142a41a2a: xor rdi, rsi
    rdi = v6333;

    // 0x142a41a31: mov rcx, rdi
    rcx = v6346;

    // 0x142a41a38: mov rax, rdi
    rax = v6346;

    // 0x142a41a42: add r15, rdx
    r15 = v6329;

    // 0x142a41a56: mov rdi, r8
    rdi = v6335;

    // 0x142a41a59: mov r9, r8
    r9 = v6335;

    // 0x142a41a5c: xor rdi, rsi
    rdi = v6394;

    // 0x142a41a63: mov rcx, rdi
    rcx = v6407;

    // 0x142a41a6a: mov rdx, rdi
    rdx = v6407;

    // 0x142a41a95: mov rdi, r8
    rdi = v6335;

    // 0x142a41a98: xor rdi, rax
    rdi = v6463;

    // 0x142a41a9f: mov rcx, rdi
    rcx = v6474;

    // 0x142a41aa6: mov r10, rdi
    r10 = v6474;

    // 0x142a41ac7: mov rax, r15
    rax = v6375;

    // 0x142a41aca: neg rax
    rax = t198;

    // 0x142a41acd: mov r8, rax
    r8 = v6532;

    // 0x142a41ad0: imul r8, qword ptr [rbp - 0x28]
    r8 = t199;

    // 0x142a41ae9: mov rdi, r9
    rdi = v6398;

    // 0x142a41aec: xor rdi, rsi
    rdi = v6562;

    // 0x142a41af3: mov rcx, rdi
    rcx = v6573;

    // 0x142a41afa: mov r11, rdi
    r11 = v6573;

    // 0x142a41b21: mov r12, rsi
    r12 = v6637;

    // 0x142a41b2e: mov rdi, r9
    rdi = v6398;

    // 0x142a41b31: xor rdi, rsi
    rdi = v6641;

    // 0x142a41b38: mov rcx, rdi
    rcx = v6652;

    // 0x142a41b3f: mov r10, rdi
    r10 = v6652;

    // 0x142a41b53: mov r11, qword ptr [rbp - 0x10]
    r11 = v5087;

    // 0x142a41b73: mov rcx, r10
    rcx = v6721;

    // 0x142a41b76: sub rcx, r15
    rcx = t200;

    // 0x142a41b79: sub rcx, r8
    rcx = t201;

    // 0x142a41b86: add r13, rcx
    r13 = t202;

    // 0x142a41b8d: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3088;

    // 0x142a41b94: lea r14, [r15 + rcx]
    r14 = t203;

    // 0x142a41b98: lea rcx, [r8 + r13]
    rcx = v6542;

    // 0x142a41ba3: add r14, rcx
    r14 = t204;

    // 0x142a41ba6: sub rax, rcx
    rax = t205;

    // 0x142a41ba9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6280;

    // 0x142a41bb7: sub rbx, r15
    rbx = t206;

    // 0x142a41bba: sub rbx, r8
    rbx = t207;

    // 0x142a41bbd: sub rbx, r13
    rbx = v6832;

    // 0x142a41bc4: sub rax, rbx
    rax = v6796;

    // 0x142a41bd1: add r8, rax
    r8 = t208;

    // 0x142a41bde: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3127;

    // 0x142a41be5: mov rax, r10
    rax = v6872;

    // 0x142a41be8: xor rax, r12
    rax = t209;

    // 0x142a41beb: imul rax, r12
    rax = t210;

    // 0x142a41bef: mov rcx, rax
    rcx = v6883;

    // 0x142a41bf2: shr rcx, 0x3c
    rcx = t211;

    // 0x142a41bf6: mov rdx, rax
    rdx = v6883;

    // 0x142a41bf9: shr rdx, 0x20
    rdx = t212;

    // 0x142a41bfd: shr rdx, cl
    rdx = t213;

    // 0x142a41c0a: mov rsi, r10
    rsi = v6872;

    // 0x142a41c0d: xor rsi, r11
    rsi = t214;

    // 0x142a41c10: imul rsi, r11
    rsi = t215;

    // 0x142a41c14: mov rcx, rsi
    rcx = v6923;

    // 0x142a41c17: shr rcx, 0x3c
    rcx = t216;

    // 0x142a41c1b: mov rdi, rsi
    rdi = v6923;

    // 0x142a41c1e: shr rdi, 0x20
    rdi = t217;

    // 0x142a41c22: shr rdi, cl
    rdi = t218;

    // 0x142a41c25: xor rdx, rax
    rdx = t219;

    // 0x142a41c28: imul rdx, r12
    rdx = t220;

    // 0x142a41c2c: xor rdi, rsi
    rdi = t221;

    // 0x142a41c2f: imul rdi, r11
    rdi = t222;

    // 0x142a41c33: xor rdx, rdi
    rdx = t223;

    // 0x142a41c40: xor r12, rdx
    r12 = t224;

    // 0x142a41c4d: mov rdx, r10
    rdx = v6872;

    // 0x142a41c50: xor rdx, rax
    rdx = t225;

    // 0x142a41c53: imul rdx, rax
    rdx = t226;

    // 0x142a41c57: mov rcx, rdx
    rcx = v7001;

    // 0x142a41c5a: shr rcx, 0x3c
    rcx = t227;

    // 0x142a41c5e: mov rsi, rdx
    rsi = v7001;

    // 0x142a41c61: shr rsi, 0x20
    rsi = t228;

    // 0x142a41c65: shr rsi, cl
    rsi = t229;

    // 0x142a41c68: xor rsi, rdx
    rsi = t230;

    // 0x142a41c6b: imul rsi, rax
    rsi = t231;

    // 0x142a41c6f: xor rsi, rdi
    rsi = t232;

    // 0x142a41c7c: xor rdx, rsi
    rdx = t233;

    // 0x142a41c89: mov rsi, r10
    rsi = v6872;

    // 0x142a41c8c: xor rsi, rax
    rsi = t234;

    // 0x142a41c8f: imul rsi, rax
    rsi = t235;

    // 0x142a41c93: mov rcx, rsi
    rcx = v7068;

    // 0x142a41c96: shr rcx, 0x3c
    rcx = t236;

    // 0x142a41c9a: mov r11, rsi
    r11 = v7068;

    // 0x142a41c9d: shr r11, 0x20
    r11 = t237;

    // 0x142a41ca1: shr r11, cl
    r11 = t238;

    // 0x142a41ca4: or rdx, r12
    rdx = t239;

    // 0x142a41ca7: xor r11, rsi
    r11 = t240;

    // 0x142a41caa: imul r11, rax
    r11 = t241;

    // 0x142a41cae: xor r11, rdi
    r11 = t242;

    // 0x142a41cbb: xor rax, r11
    rax = t243;

    // 0x142a41cbe: add r14, rbx
    r14 = v6788;

    // 0x142a41cc1: mov r12, qword ptr [rbp - 0x50]
    r12 = v2805;

    // 0x142a41cc8: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2857;

    // 0x142a41cd2: imul r8, rcx
    r8 = v6862;

    // 0x142a41cd6: add r14, r8
    r14 = t244;

    // 0x142a41cd9: or rax, rdx
    rax = t245;

    // 0x142a41ce6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5189;

    // 0x142a41cea: mov r9, qword ptr [rax + rcx]
    r9 = t246;

    // 0x142a41cff: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5277;

    // 0x142a41d03: mov rax, qword ptr [rax + rcx]
    rax = t246;

    // 0x142a41d15: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5367;

    // 0x142a41d1c: mov rax, qword ptr [rax + rcx]
    rax = t246;

    // 0x142a41d29: sete al
    rax = t247;

    // 0x142a41d2c: and eax, esi
    rax = t248;

    // 0x142a41d38: xor r10, rdx
    r10 = t249;

    // 0x142a41d3b: imul r10, rdx
    r10 = t250;

    // 0x142a41d3f: mov rcx, r10
    rcx = v7254;

    // 0x142a41d42: shr rcx, 0x3c
    rcx = t251;

    // 0x142a41d46: mov rsi, r10
    rsi = v7254;

    // 0x142a41d49: shr rsi, 0x20
    rsi = t252;

    // 0x142a41d4d: shr rsi, cl
    rsi = t253;

    // 0x142a41d50: xor rsi, r10
    rsi = t254;

    // 0x142a41d53: imul rsi, rdx
    rsi = t255;

    // 0x142a41d57: xor rsi, rdi
    rsi = t256;

    // 0x142a41d5a: sub rsi, r15
    rsi = t257;

    // 0x142a41d5d: sub rsi, qword ptr [rbp - 0x100]
    rsi = t258;

    // 0x142a41d64: sub rsi, r13
    rsi = v7309;

    // 0x142a41d67: sub rsi, rbx
    rsi = v7317;

    // 0x142a41d6a: sub rsi, r8
    rsi = t259;

    // 0x142a41d77: add rcx, rsi
    rcx = t260;

    // 0x142a41d7e: imul rcx, rax
    rcx = t261;

    // 0x142a41d82: add rcx, r14
    rcx = t262;

    // 0x142a41d95: shr r9, cl
    r9 = t263;

    // 0x142a41d98: mov rcx, qword ptr [rbp - 8]
    rcx = v3220;

    // 0x142a41d9c: sub r9, rcx
    r9 = v7402;

    // 0x142a41d9f: imul r9, qword ptr [rbp - 0x40]
    r9 = t264;

    // 0x142a41da4: add r9, rcx
    r9 = v7419;

    // 0x142a41da7: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3922;

    // 0x142a41dab: mov rcx, rdi
    rcx = v7431;

    // 0x142a41dae: mov r8, qword ptr [rbp - 0x10]
    r8 = v6692;

    // 0x142a41db2: or rcx, r8
    rcx = v7433;

    // 0x142a41db5: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3101;

    // 0x142a41dbc: sub rdx, r9
    rdx = t265;

    // 0x142a41dbf: imul rdx, rcx
    rdx = t266;

    // 0x142a41dc3: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3205;

    // 0x142a41dca: sub rcx, r9
    rcx = t267;

    // 0x142a41dcd: add r9, rdx
    r9 = t268;

    // 0x142a41dd0: sub rcx, rdx
    rcx = t269;

    // 0x142a41dd3: or rax, qword ptr [rbp - 0x48]
    rax = t270;

    // 0x142a41ddb: imul rcx, rax
    rcx = t271;

    // 0x142a41ddf: add rcx, r9
    rcx = t272;

    // 0x142a41de9: mov rcx, rax
    rcx = v7484;

    // 0x142a41dec: or rcx, r8
    rcx = v7525;

    // 0x142a41def: or rcx, rdi
    rcx = t273;

    // 0x142a41df2: or rcx, qword ptr [rbp - 0x70]
    rcx = t274;

    // 0x142a41dfd: mov rax, qword ptr [rbp - 0xb8]
    rax = v3114;

    // 0x142a41e04: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7220;

    // 0x142a41e08: sub rax, rdx
    rax = t275;

    // 0x142a41e0b: imul rax, rcx
    rax = t276;

    // 0x142a41e0f: add rax, rdx
    rax = t277;

    // 0x142a41e19: mov r13, qword ptr [rbp - 0xe8]
    r13 = v2905;

    // 0x142a41e33: mov r11, qword ptr [rbp - 0x130]
    r11 = v2907;

    // 0x142a41e5b: mov r14, qword ptr [rbp - 0x128]
    r14 = v2999;

    // 0x142a41ea6: mov r9, qword ptr [rbp - 0x18]
    r9 = v5972;

    // 0x142a41eaa: mov r8, r9
    r8 = v7715;

    // 0x142a41ead: xor r8, rdi
    r8 = v7713;

    // 0x142a41eb4: mov rcx, r8
    rcx = v7726;

    // 0x142a41ebb: mov rax, r8
    rax = v7726;

    // 0x142a41ed2: xor r9, r8
    r9 = v7762;

    // 0x142a41ed9: mov rcx, r9
    rcx = v7771;

    // 0x142a41ee0: mov rbx, r9
    rbx = v7771;

    // 0x142a41f19: mov r9, rcx
    r9 = v7833;

    // 0x142a41f46: mov rdx, r14
    rdx = v7664;

    // 0x142a41f89: mov r8, rcx
    r8 = v8012;

    // 0x142a41f91: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v2905;

    // 0x142a41fc3: mov r11, r9
    r11 = v7990;

    // 0x142a41fc9: mov rdi, r10
    rdi = v7709;

    // 0x142a41fcc: sub rdi, r8
    rdi = v8118;

    // 0x142a41fd2: mov r14, qword ptr [rbp - 0x40]
    r14 = v6300;

    // 0x142a41fd6: imul rdi, r14
    rdi = t278;

    // 0x142a41fda: add rdi, r8
    rdi = v8138;

    // 0x142a41fdd: mov rax, rbx
    rax = v8026;

    // 0x142a41fe0: sub rax, rdi
    rax = t279;

    // 0x142a41fe3: add rax, r10
    rax = t280;

    // 0x142a41fe6: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2792;

    // 0x142a41fed: sub rdx, rdi
    rdx = t281;

    // 0x142a41ff0: add rdx, r10
    rdx = t282;

    // 0x142a41ff3: add rsi, rdi
    rsi = t283;

    // 0x142a41ff6: sub rcx, rdi
    rcx = t284;

    // 0x142a41ff9: neg rdi
    rdi = t285;

    // 0x142a41ffc: imul rdi, qword ptr [rbp - 0x28]
    rdi = t286;

    // 0x142a42001: add rsi, rdi
    rsi = t287;

    // 0x142a42004: sub rax, rdi
    rax = t288;

    // 0x142a42007: sub rcx, rdi
    rcx = t289;

    // 0x142a4200a: sub rdx, rdi
    rdx = t290;

    // 0x142a4200d: mov r13, qword ptr [rbp - 0x10]
    r13 = v6692;

    // 0x142a42015: add rsi, rax
    rsi = v8214;

    // 0x142a42018: sub rcx, rax
    rcx = v8230;

    // 0x142a4201b: sub rdx, rax
    rdx = v8238;

    // 0x142a4201e: mov r15, qword ptr [rbp - 0x110]
    r15 = v6806;

    // 0x142a42029: add rsi, rcx
    rsi = v8252;

    // 0x142a4202c: sub rdx, rcx
    rdx = v8268;

    // 0x142a4202f: imul rdx, qword ptr [rbp - 8]
    rdx = t291;

    // 0x142a42034: add rdx, rsi
    rdx = t292;

    // 0x142a4203e: mov rdx, qword ptr [rbp - 0x108]
    rdx = v7186;

    // 0x142a42045: mov rdi, rdx
    rdi = v8321;

    // 0x142a42048: shr rdi, 0x1b
    rdi = t293;

    // 0x142a42051: mov r8d, edi
    r8 = t294;

    // 0x142a42054: or r8d, eax
    r8 = t295;

    // 0x142a42057: add eax, edi
    rax = t296;

    // 0x142a42059: sub eax, r8d
    rax = t297;

    // 0x142a4205c: mov esi, eax
    rsi = t297;

    // 0x142a4205e: shl rax, 0x1b
    rax = t298;

    // 0x142a42062: mov ecx, edx
    rcx = t299;

    // 0x142a42064: and ecx, 0x7ffffff
    rcx = t300;

    // 0x142a4206a: or rcx, rax
    rcx = t301;

    // 0x142a4206d: mov eax, edx
    rax = t302;

    // 0x142a4206f: lea ebx, [rdx - 1]
    rbx = t303;

    // 0x142a42078: and eax, r10d
    rax = t304;

    // 0x142a4207b: mov r9d, edi
    r9 = t305;

    // 0x142a4207e: and r9d, r10d
    r9 = t306;

    // 0x142a42081: and esi, r10d
    rsi = t307;

    // 0x142a42084: and ebx, r10d
    rbx = t308;

    // 0x142a42092: seta r10b
    r10 = t309;

    // 0x142a42096: lea eax, [rdi + r10]
    rax = t310;

    // 0x142a4209a: add eax, 0x1fffff
    rax = t311;

    // 0x142a4209f: and eax, r12d
    rax = t312;

    // 0x142a420a2: add r8d, r10d
    r8 = t313;

    // 0x142a420ae: sete dil
    rdi = t314;

    // 0x142a420b2: and edi, r10d
    rdi = t315;

    // 0x142a420ba: seta r8b
    r8 = t316;

    // 0x142a420be: or r8d, edi
    r8 = t317;

    // 0x142a420c4: sbb r8w, 0
    r8 = t318;

    // 0x142a420d3: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5488;

    // 0x142a420da: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5837;

    // 0x142a420e2: neg r8d
    r8 = t319;

    // 0x142a420e5: shl r8, 0x36
    r8 = t320;

    // 0x142a420e9: mov r10, r11
    r10 = v8108;

    // 0x142a420ec: and rcx, r11
    rcx = t321;

    // 0x142a420ef: or rcx, r8
    rcx = t322;

    // 0x142a420f2: mov rax, qword ptr [rbp - 0xc8]
    rax = v3166;

    // 0x142a420f9: sub rax, rcx
    rax = t323;

    // 0x142a420fc: mov r11, qword ptr [rbp - 0xa8]
    r11 = v7541;

    // 0x142a42103: imul rax, r11
    rax = t324;

    // 0x142a42107: add rax, rcx
    rax = t325;

    // 0x142a42111: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5972;

    // 0x142a42120: mov rcx, rdx
    rcx = v8630;

    // 0x142a42142: mov rax, rdx
    rax = v8630;

    // 0x142a42199: add rdx, rcx
    rdx = v8794;

    // 0x142a4219c: mov rax, rdx
    rax = v8817;

    // 0x142a4219f: mov r10, qword ptr [rbp - 0x20]
    r10 = v6280;

    // 0x142a421a7: mov r8, rcx
    r8 = v8794;

    // 0x142a421aa: sub r8, rax
    r8 = v8833;

    // 0x142a421b0: imul rdi, r14
    rdi = t326;

    // 0x142a421b4: add rdi, rax
    rdi = v8851;

    // 0x142a421b7: add rsi, rdi
    rsi = t327;

    // 0x142a421ba: sub rdx, rdi
    rdx = t328;

    // 0x142a421bd: sub rcx, rdi
    rcx = t329;

    // 0x142a421c0: neg rdi
    rdi = t330;

    // 0x142a421c3: mov r9, qword ptr [rbp - 0x28]
    r9 = v3922;

    // 0x142a421c7: imul rdi, r9
    rdi = t331;

    // 0x142a421cb: mov rax, r15
    rax = v8276;

    // 0x142a421ce: or rax, r13
    rax = v8246;

    // 0x142a421d1: mov r14, r13
    r14 = v8246;

    // 0x142a421d4: sub rdx, rdi
    rdx = t332;

    // 0x142a421db: add rcx, qword ptr [rbp - 0x98]
    rcx = t333;

    // 0x142a421e2: add rsi, rdi
    rsi = t334;

    // 0x142a421e5: sub rcx, rdi
    rcx = t335;

    // 0x142a421e8: add rsi, rdx
    rsi = v8932;

    // 0x142a421eb: sub rcx, rdx
    rcx = v8940;

    // 0x142a421ee: imul rcx, qword ptr [rbp - 8]
    rcx = t336;

    // 0x142a421f3: add rcx, rsi
    rcx = t337;

    // 0x142a421f6: mov rax, qword ptr [rbp - 0x138]
    rax = v3207;

    // 0x142a421fd: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7203;

    // 0x142a42201: sub rax, rdx
    rax = t338;

    // 0x142a42204: imul rax, r11
    rax = t339;

    // 0x142a42208: add rax, rdx
    rax = t340;

    // 0x142a4220b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6258;

    // 0x142a4221d: mov r8, qword ptr [rbp - 0x80]
    r8 = v6139;

    // 0x142a4222b: mov r12, qword ptr [rbp - 0x140]
    r12 = v2673;

    // 0x142a42232: mov r13, qword ptr [rbp - 0xa0]
    r13 = v7366;

    // 0x142a4223d: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7506;

    // 0x142a42249: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v7575;

    // 0x142a42255: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v8302;

    // 0x142a42261: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v8611;

    // 0x142a4229b: add rcx, rsi
    rcx = v9125;

    // 0x142a4229e: imul rcx, qword ptr [rbp - 0x40]
    rcx = t341;

    // 0x142a422a3: sub rsi, rcx
    rsi = t342;

    // 0x142a422a6: mov rdi, rsi
    rdi = v9139;

    // 0x142a422a9: imul rdi, r9
    rdi = t343;

    // 0x142a422ad: mov eax, r9d
    rax = t70;

    // 0x142a422b0: or al, bl
    rax = t344;

    // 0x142a422b2: movzx eax, al
    rax = t345;

    // 0x142a422b5: imul rax, rdx
    rax = t346;

    // 0x142a422b9: mov rdx, qword ptr [rbp - 0x120]
    rdx = v6721;

    // 0x142a422c3: sub rdx, rax
    rdx = t347;

    // 0x142a422c6: mov r9, rdx
    r9 = v9180;

    // 0x142a422d3: add rdx, r9
    rdx = t348;

    // 0x142a422da: add rdx, rax
    rdx = v9166;

    // 0x142a422dd: mov rax, r8
    rax = v9011;

    // 0x142a422e7: add rax, rdx
    rax = t349;

    // 0x142a422ea: mov r8, rax
    r8 = v9222;

    // 0x142a422f7: add rax, r8
    rax = t350;

    // 0x142a422fa: neg rdx
    rdx = t351;

    // 0x142a42301: add rax, rdx
    rax = v9234;

    // 0x142a4230c: sub rsi, rdi
    rsi = t352;

    // 0x142a42319: add r8, rsi
    r8 = t353;

    // 0x142a4232a: mov rdx, r10
    rdx = v8827;

    // 0x142a42331: sub rsi, r8
    rsi = v9273;

    // 0x142a42334: add r9, rsi
    r9 = t354;

    // 0x142a4233b: sub rsi, r9
    rsi = v9303;

    // 0x142a42348: add rax, rsi
    rax = t355;

    // 0x142a4234b: imul rax, qword ptr [rbp - 0x48]
    rax = v9333;

    // 0x142a42350: sub rsi, rax
    rsi = t356;

    // 0x142a4235d: add r10, rsi
    r10 = t357;

    // 0x142a42360: imul r10, qword ptr [rbp - 0x38]
    r10 = t358;

    // 0x142a42365: add rdx, qword ptr [rbp - 0xe0]
    rdx = v3153;

    // 0x142a4236c: add rdx, rcx
    rdx = t359;

    // 0x142a4236f: add rdx, rdi
    rdx = t360;

    // 0x142a42372: add rdx, r8
    rdx = v9383;

    // 0x142a42375: add rdx, r9
    rdx = v9391;

    // 0x142a42378: add rdx, rax
    rdx = t361;

    // 0x142a4237b: add rdx, r10
    rdx = t362;

    // 0x142a4237e: add rdx, r13
    rdx = t363;

    // 0x142a4238b: add rax, rdx
    rax = t364;

    // 0x142a42395: pop rbp
    rbp = v2057;

    // 0x14048ae64: mov rsp, r12
    rsp = v9028;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9043;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9056;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9069;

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
    r9 = v9082;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8968;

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
    rdx = v8992;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048ae74: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t365;
    *(uint8_t*)0x7fff001fee4e = t366;
    *(uint8_t*)0x7fff001fee4d = t367;
    *(uint8_t*)0x7fff001fee4c = t368;
    *(uint8_t*)0x7fff001fee4b = t369;
    *(uint8_t*)0x7fff001fee4a = t370;
    *(uint8_t*)0x7fff001fee49 = t371;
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
    *(uint8_t*)0x7fff001fee77 = t372;
    *(uint8_t*)0x7fff001fee76 = t373;
    *(uint8_t*)0x7fff001fee75 = t374;
    *(uint8_t*)0x7fff001fee74 = t375;
    *(uint8_t*)0x7fff001fee73 = t376;
    *(uint8_t*)0x7fff001fee72 = t377;
    *(uint8_t*)0x7fff001fee71 = t378;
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
    *(uint8_t*)0x7fff001fee97 = t379;
    *(uint8_t*)0x7fff001fee96 = t380;
    *(uint8_t*)0x7fff001fee95 = t381;
    *(uint8_t*)0x7fff001fee94 = t382;
    *(uint8_t*)0x7fff001fee93 = t383;
    *(uint8_t*)0x7fff001fee92 = t384;
    *(uint8_t*)0x7fff001fee91 = t385;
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
    *(uint8_t*)0x7fff001feecf = t386;
    *(uint8_t*)0x7fff001feece = t387;
    *(uint8_t*)0x7fff001feecd = t388;
    *(uint8_t*)0x7fff001feecc = t389;
    *(uint8_t*)0x7fff001feecb = t390;
    *(uint8_t*)0x7fff001feeca = t391;
    *(uint8_t*)0x7fff001feec9 = t392;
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
    *(uint8_t*)0x7fff001fee27 = t393;
    *(uint8_t*)0x7fff001fee26 = t394;
    *(uint8_t*)0x7fff001fee25 = t395;
    *(uint8_t*)0x7fff001fee24 = t396;
    *(uint8_t*)0x7fff001fee23 = t397;
    *(uint8_t*)0x7fff001fee22 = t398;
    *(uint8_t*)0x7fff001fee21 = t399;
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
    *(uint8_t*)0x7fff001fef2f = t400;
    *(uint8_t*)0x7fff001fef2e = t401;
    *(uint8_t*)0x7fff001fef2d = t402;
    *(uint8_t*)0x7fff001fef2c = t403;
    *(uint8_t*)0x7fff001fef2b = t404;
    *(uint8_t*)0x7fff001fef2a = t405;
    *(uint8_t*)0x7fff001fef29 = t406;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t407;
    *(uint8_t*)0x7fff001fef3e = t408;
    *(uint8_t*)0x7fff001fef3d = t409;
    *(uint8_t*)0x7fff001fef3c = t410;
    *(uint8_t*)0x7fff001fef3b = t411;
    *(uint8_t*)0x7fff001fef3a = t412;
    *(uint8_t*)0x7fff001fef39 = t413;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t414;
    *(uint8_t*)0x7fff001fef46 = t415;
    *(uint8_t*)0x7fff001fef45 = t416;
    *(uint8_t*)0x7fff001fef44 = t417;
    *(uint8_t*)0x7fff001fef43 = t418;
    *(uint8_t*)0x7fff001fef42 = t419;
    *(uint8_t*)0x7fff001fef41 = t420;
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
    *(uint8_t*)0x7fff001fef67 = t421;
    *(uint8_t*)0x7fff001fef66 = t422;
    *(uint8_t*)0x7fff001fef65 = t423;
    *(uint8_t*)0x7fff001fef64 = t424;
    *(uint8_t*)0x7fff001fef63 = t425;
    *(uint8_t*)0x7fff001fef62 = t426;
    *(uint8_t*)0x7fff001fef61 = t427;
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
    *(uint8_t*)0x7fff001fef97 = t428;
    *(uint8_t*)0x7fff001fef96 = t429;
    *(uint8_t*)0x7fff001fef95 = t430;
    *(uint8_t*)0x7fff001fef94 = t431;
    *(uint8_t*)0x7fff001fef93 = t432;
    *(uint8_t*)0x7fff001fef92 = t433;
    *(uint8_t*)0x7fff001fef91 = t434;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t435;
    *(uint8_t*)0x7fff001fef9e = t436;
    *(uint8_t*)0x7fff001fef9d = t437;
    *(uint8_t*)0x7fff001fef9c = t438;
    *(uint8_t*)0x7fff001fef9b = t439;
    *(uint8_t*)0x7fff001fef9a = t440;
    *(uint8_t*)0x7fff001fef99 = t441;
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
    *(uint8_t*)0x7fff001fefb7 = t442;
    *(uint8_t*)0x7fff001fefb6 = t443;
    *(uint8_t*)0x7fff001fefb5 = t444;
    *(uint8_t*)0x7fff001fefb4 = t445;
    *(uint8_t*)0x7fff001fefb3 = t446;
    *(uint8_t*)0x7fff001fefb2 = t447;
    *(uint8_t*)0x7fff001fefb1 = t448;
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

    // 0x14047dc5a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401be7bf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401be7d0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142a40f48: push rbp
    *(uint8_t*)0x7fff001fee37 = t421;
    *(uint8_t*)0x7fff001fee36 = t422;
    *(uint8_t*)0x7fff001fee35 = t423;
    *(uint8_t*)0x7fff001fee34 = t424;
    *(uint8_t*)0x7fff001fee33 = t425;
    *(uint8_t*)0x7fff001fee32 = t426;
    *(uint8_t*)0x7fff001fee31 = t427;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a40f58: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x142a40f99: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2605f3c2c2ba462;

    // 0x142a40f9c: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0xc7;
    *(uint8_t*)0x7fff001fede6 = 0x67;
    *(uint8_t*)0x7fff001fede5 = 0x25;
    *(uint8_t*)0x7fff001fede4 = 0xc1;
    *(uint8_t*)0x7fff001fede3 = 0xd;
    *(uint8_t*)0x7fff001fede2 = 0x33;
    *(uint8_t*)0x7fff001fede1 = 0x90;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x142a40fa4: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2857;

    // 0x142a40fb8: mov dword ptr [rbp - 0xd8], esi
    *(uint8_t*)0x7fff001fed5b = 0x2;
    *(uint8_t*)0x7fff001fed5a = 0x17;
    *(uint8_t*)0x7fff001fed59 = 0xb4;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x217b400;

    // 0x142a40fcf: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1f;
    *(uint8_t*)0x7fff001fed03 = 0x11;
    *(uint8_t*)0x7fff001fed02 = 0xd2;
    *(uint8_t*)0x7fff001fed01 = 0x1e;
    *(uint64_t*)0x7fff001fed00 = v2907;

    // 0x142a40fdc: mov dword ptr [rbp - 0xd4], edx
    *(uint8_t*)0x7fff001fed5f = 0x1;
    *(uint8_t*)0x7fff001fed5e = 0xd2;
    *(uint8_t*)0x7fff001fed5d = 0x1e;
    *(uint8_t*)0x7fff001fed5c = 0x6a;
    *(uint32_t*)0x7fff001fed5c = 0x1d21e6a;

    // 0x142a40fe8: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x8;

    // 0x142a40fff: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0xf8;
    *(uint8_t*)0x7fff001fed4e = 0x8e;
    *(uint8_t*)0x7fff001fed4d = 0x90;
    *(uint8_t*)0x7fff001fed4c = 0xf3;
    *(uint8_t*)0x7fff001fed4b = 0x52;
    *(uint8_t*)0x7fff001fed4a = 0x17;
    *(uint8_t*)0x7fff001fed49 = 0xb4;
    *(uint64_t*)0x7fff001fed48 = v2905;

    // 0x142a4100a: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3;
    *(uint64_t*)0x7fff001fed08 = v2999;

    // 0x142a41011: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a41048: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x142a41053: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x8;
    *(uint8_t*)0x7fff001fed46 = 0x33;
    *(uint8_t*)0x7fff001fed45 = 0x51;
    *(uint8_t*)0x7fff001fed44 = 0xfd;
    *(uint8_t*)0x7fff001fed43 = 0x77;
    *(uint8_t*)0x7fff001fed42 = 0x3d;
    *(uint8_t*)0x7fff001fed41 = 0x5f;
    *(uint64_t*)0x7fff001fed40 = v3088;

    // 0x142a4105f: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t449;
    *(uint8_t*)0x7fff001fed8e = t450;
    *(uint8_t*)0x7fff001fed8d = t451;
    *(uint8_t*)0x7fff001fed8c = t452;
    *(uint8_t*)0x7fff001fed8b = t453;
    *(uint8_t*)0x7fff001fed8a = t454;
    *(uint8_t*)0x7fff001fed89 = t455;
    *(uint64_t*)0x7fff001fed88 = v3101;

    // 0x142a4106b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t456;
    *(uint8_t*)0x7fff001fed7e = t457;
    *(uint8_t*)0x7fff001fed7d = t458;
    *(uint8_t*)0x7fff001fed7c = t459;
    *(uint8_t*)0x7fff001fed7b = t460;
    *(uint8_t*)0x7fff001fed7a = t461;
    *(uint8_t*)0x7fff001fed79 = t462;
    *(uint64_t*)0x7fff001fed78 = v3114;

    // 0x142a4107a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t463;
    *(uint8_t*)0x7fff001fed96 = t464;
    *(uint8_t*)0x7fff001fed95 = t465;
    *(uint8_t*)0x7fff001fed94 = t466;
    *(uint8_t*)0x7fff001fed93 = t467;
    *(uint8_t*)0x7fff001fed92 = t468;
    *(uint8_t*)0x7fff001fed91 = t469;
    *(uint64_t*)0x7fff001fed90 = v3127;

    // 0x142a41089: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3140;

    // 0x142a41095: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3153;

    // 0x142a410a4: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t470;
    *(uint8_t*)0x7fff001fed6e = t471;
    *(uint8_t*)0x7fff001fed6d = t472;
    *(uint8_t*)0x7fff001fed6c = t473;
    *(uint8_t*)0x7fff001fed6b = t474;
    *(uint8_t*)0x7fff001fed6a = t475;
    *(uint8_t*)0x7fff001fed69 = t476;
    *(uint64_t*)0x7fff001fed68 = v3166;

    // 0x142a410b3: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3179;

    // 0x142a410bf: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t477;
    *(uint8_t*)0x7fff001fedbe = t478;
    *(uint8_t*)0x7fff001fedbd = t479;
    *(uint8_t*)0x7fff001fedbc = t480;
    *(uint8_t*)0x7fff001fedbb = t481;
    *(uint8_t*)0x7fff001fedba = t482;
    *(uint8_t*)0x7fff001fedb9 = t483;
    *(uint64_t*)0x7fff001fedb8 = v3192;

    // 0x142a410d3: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t484;
    *(uint8_t*)0x7fff001fecfe = t485;
    *(uint8_t*)0x7fff001fecfd = t486;
    *(uint8_t*)0x7fff001fecfc = t487;
    *(uint8_t*)0x7fff001fecfb = t488;
    *(uint8_t*)0x7fff001fecfa = t489;
    *(uint8_t*)0x7fff001fecf9 = t490;
    *(uint64_t*)0x7fff001fecf8 = v3207;

    // 0x142a410e8: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3224;

    // 0x142a410f3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3245;

    // 0x142a410fb: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t491;
    *(uint8_t*)0x7fff001fed86 = t492;
    *(uint8_t*)0x7fff001fed85 = t493;
    *(uint8_t*)0x7fff001fed84 = t494;
    *(uint8_t*)0x7fff001fed83 = t495;
    *(uint8_t*)0x7fff001fed82 = t496;
    *(uint8_t*)0x7fff001fed81 = t497;
    *(uint64_t*)0x7fff001fed80 = v3205;

    // 0x142a41109: add edx, eax
    *(bytes<0>*)<sym> = t498;

    // 0x142a4110e: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t499;
    *(uint8_t*)0x7fff001fedce = t500;
    *(uint8_t*)0x7fff001fedcd = t501;
    *(uint8_t*)0x7fff001fedcc = t502;
    *(uint8_t*)0x7fff001fedcb = t503;
    *(uint8_t*)0x7fff001fedca = t504;
    *(uint8_t*)0x7fff001fedc9 = t505;
    *(uint64_t*)0x7fff001fedc8 = v3288;

    // 0x142a41126: mov dword ptr [rbp - 0x30], edx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x142a41129: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t506;
    *(uint8_t*)0x7fff001feda6 = t507;
    *(uint8_t*)0x7fff001feda5 = t508;
    *(uint8_t*)0x7fff001feda4 = t509;
    *(uint8_t*)0x7fff001feda3 = t510;
    *(uint8_t*)0x7fff001feda2 = t511;
    *(uint8_t*)0x7fff001feda1 = t512;
    *(uint64_t*)0x7fff001feda0 = v3263;

    // 0x142a4113a: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t513;
    *(uint8_t*)0x7fff001fedae = t514;
    *(uint8_t*)0x7fff001fedad = t515;
    *(uint8_t*)0x7fff001fedac = t516;
    *(uint8_t*)0x7fff001fedab = t517;
    *(uint8_t*)0x7fff001fedaa = t518;
    *(uint8_t*)0x7fff001feda9 = t519;
    *(uint64_t*)0x7fff001feda8 = v3351;

    // 0x142a41145: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x142a41148: lea esi, [r8 + rcx]
    *(bytes<0>*)<sym> = t520;

    // 0x142a4114f: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3220;

    // 0x142a41153: and esi, ebx
    *(bytes<0>*)<sym> = t521;

    // 0x142a4115d: cmp eax, esi
    *(bytes<0>*)<sym> = t522;

    // 0x142a41162: add edi, edx
    *(bytes<0>*)<sym> = t523;

    // 0x142a4116a: and ecx, r8d
    *(bytes<0>*)<sym> = t524;

    // 0x142a41170: cmp r9d, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x142a41179: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = t524;

    // 0x142a41182: and ecx, edx
    *(bytes<0>*)<sym> = t526;

    // 0x142a41184: or ecx, r8d
    *(bytes<0>*)<sym> = t527;

    // 0x142a4118e: add ecx, r12d
    *(bytes<0>*)<sym> = t528;

    // 0x142a411a8: shr r9d, 9
    *(bytes<0>*)<sym> = t529;

    // 0x142a411ac: and r9d, 1
    *(bytes<0>*)<sym> = t530;

    // 0x142a411b4: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t531;
    *(uint8_t*)0x7fff001fedb6 = t532;
    *(uint8_t*)0x7fff001fedb5 = t533;
    *(uint8_t*)0x7fff001fedb4 = t534;
    *(uint8_t*)0x7fff001fedb3 = t535;
    *(uint8_t*)0x7fff001fedb2 = t536;
    *(uint8_t*)0x7fff001fedb1 = t537;
    *(uint64_t*)0x7fff001fedb0 = v3564;

    // 0x142a411bf: mov r12d, r11d
    *(bytes<0>*)<sym> = t538;

    // 0x142a412c3: movzx eax, dil
    *(bytes<0>*)<sym> = t539;
    *(bytes<0>*)<sym> = t540;

    // 0x142a412c7: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t541;
    *(uint8_t*)0x7fff001fee0e = t542;
    *(uint8_t*)0x7fff001fee0d = t543;
    *(uint8_t*)0x7fff001fee0c = t544;
    *(uint8_t*)0x7fff001fee0b = t545;
    *(uint8_t*)0x7fff001fee0a = t546;
    *(uint8_t*)0x7fff001fee09 = t547;
    *(uint64_t*)0x7fff001fee08 = v3922;

    // 0x142a412d6: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v3051;

    // 0x142a4130d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t548;
    *(uint8_t*)0x7fff001fee16 = t549;
    *(uint8_t*)0x7fff001fee15 = t550;
    *(uint8_t*)0x7fff001fee14 = t551;
    *(uint8_t*)0x7fff001fee13 = t552;
    *(uint8_t*)0x7fff001fee12 = t553;
    *(uint8_t*)0x7fff001fee11 = t554;
    *(uint64_t*)0x7fff001fee10 = v3997;

    // 0x142a41334: cmp dword ptr [rbp - 0x70], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4134a: cmp dword ptr [rbp - 0x30], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a41354: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a41360: add eax, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t520;

    // 0x142a41373: and eax, r8d
    *(bytes<0>*)<sym> = t555;

    // 0x142a41378: cmp ecx, eax
    *(bytes<0>*)<sym> = t556;

    // 0x142a41384: add ecx, ebx
    *(bytes<0>*)<sym> = t557;

    // 0x142a4138f: and ecx, r8d
    *(bytes<0>*)<sym> = t558;

    // 0x142a41395: cmp edx, ecx
    *(bytes<0>*)<sym> = t559;

    // 0x142a4139d: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = t558;

    // 0x142a413a7: and ecx, ebx
    *(bytes<0>*)<sym> = t560;

    // 0x142a413a9: or ecx, r8d
    *(bytes<0>*)<sym> = t561;

    // 0x142a413ac: add ecx, r11d
    *(bytes<0>*)<sym> = t562;

    // 0x142a413d0: shr edx, 9
    *(bytes<0>*)<sym> = t563;

    // 0x142a413d3: and edx, 1
    *(bytes<0>*)<sym> = t564;

    // 0x142a414e2: mov eax, r13d
    *(bytes<0>*)<sym> = t565;

    // 0x142a414e7: movzx ecx, al
    *(bytes<0>*)<sym> = t566;
    *(bytes<0>*)<sym> = t567;

    // 0x142a414ea: and ecx, 1
    *(bytes<0>*)<sym> = t568;

    // 0x142a414ed: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t569;
    *(uint8_t*)0x7fff001fedc6 = t570;
    *(uint8_t*)0x7fff001fedc5 = t571;
    *(uint8_t*)0x7fff001fedc4 = t572;
    *(uint8_t*)0x7fff001fedc3 = t573;
    *(uint8_t*)0x7fff001fedc2 = t574;
    *(uint8_t*)0x7fff001fedc1 = t575;
    *(uint64_t*)0x7fff001fedc0 = v4693;

    // 0x142a41533: mov qword ptr [rdx + rdi], rsi
    *(uint64_t*)0x7fff001fed38 = v4786;

    // 0x142a41557: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4829;

    // 0x142a415ec: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t576;
    *(uint8_t*)0x7fff001fee06 = t577;
    *(uint8_t*)0x7fff001fee05 = t578;
    *(uint8_t*)0x7fff001fee04 = t579;
    *(uint8_t*)0x7fff001fee03 = t580;
    *(uint8_t*)0x7fff001fee02 = t581;
    *(uint8_t*)0x7fff001fee01 = t582;
    *(uint64_t*)0x7fff001fee00 = v5005;

    // 0x142a41628: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t583;
    *(uint8_t*)0x7fff001fee26 = t584;
    *(uint8_t*)0x7fff001fee25 = t585;
    *(uint8_t*)0x7fff001fee24 = t586;
    *(uint8_t*)0x7fff001fee23 = t587;
    *(uint8_t*)0x7fff001fee22 = t588;
    *(uint8_t*)0x7fff001fee21 = t589;
    *(uint64_t*)0x7fff001fee20 = v5087;

    // 0x142a41678: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t590;
    *(uint8_t*)0x7fff001fedd6 = t591;
    *(uint8_t*)0x7fff001fedd5 = t592;
    *(uint8_t*)0x7fff001fedd4 = t593;
    *(uint8_t*)0x7fff001fedd3 = t594;
    *(uint8_t*)0x7fff001fedd2 = t595;
    *(uint8_t*)0x7fff001fedd1 = t596;
    *(uint64_t*)0x7fff001fedd0 = v5189;

    // 0x142a416b3: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t597;
    *(uint8_t*)0x7fff001fedde = t598;
    *(uint8_t*)0x7fff001feddd = t599;
    *(uint8_t*)0x7fff001feddc = t600;
    *(uint8_t*)0x7fff001feddb = t601;
    *(uint8_t*)0x7fff001fedda = t602;
    *(uint8_t*)0x7fff001fedd9 = t603;
    *(uint64_t*)0x7fff001fedd8 = v5277;

    // 0x142a416f2: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t604;
    *(uint8_t*)0x7fff001fed1e = t605;
    *(uint8_t*)0x7fff001fed1d = t606;
    *(uint8_t*)0x7fff001fed1c = t607;
    *(uint8_t*)0x7fff001fed1b = t608;
    *(uint8_t*)0x7fff001fed1a = t609;
    *(uint8_t*)0x7fff001fed19 = t610;
    *(uint64_t*)0x7fff001fed18 = v5367;

    // 0x142a4175b: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t611;
    *(uint8_t*)0x7fff001feda6 = t612;
    *(uint8_t*)0x7fff001feda5 = t613;
    *(uint8_t*)0x7fff001feda4 = t614;
    *(uint8_t*)0x7fff001feda3 = t615;
    *(uint8_t*)0x7fff001feda2 = t616;
    *(uint8_t*)0x7fff001feda1 = t617;
    *(uint64_t*)0x7fff001feda0 = v5488;

    // 0x142a41822: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4182b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4183e: mov qword ptr [rax + r15], rsi
    *(uint64_t*)0x7fff001fed38 = v5749;

    // 0x142a4184f: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x1;
    *(uint8_t*)0x7fff001fed9e = 0x52;
    *(uint8_t*)0x7fff001fed9d = 0xab;
    *(uint8_t*)0x7fff001fed9c = 0xe7;
    *(uint8_t*)0x7fff001fed9b = 0x9d;
    *(uint8_t*)0x7fff001fed9a = 0xb8;
    *(uint8_t*)0x7fff001fed99 = 0xe8;
    *(uint64_t*)0x7fff001fed98 = v5777;

    // 0x142a41880: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x1;
    *(uint8_t*)0x7fff001fedce = 0x52;
    *(uint8_t*)0x7fff001fedcd = 0xab;
    *(uint8_t*)0x7fff001fedcc = 0xe7;
    *(uint8_t*)0x7fff001fedcb = 0x9d;
    *(uint8_t*)0x7fff001fedca = 0xb8;
    *(uint8_t*)0x7fff001fedc9 = 0xe8;
    *(uint64_t*)0x7fff001fedc8 = v5837;

    // 0x142a41932: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x89;
    *(uint8_t*)0x7fff001fedbe = 0xc7;
    *(uint8_t*)0x7fff001fedbd = 0x7a;
    *(uint8_t*)0x7fff001fedbc = 0x1a;
    *(uint8_t*)0x7fff001fedbb = 0x22;
    *(uint8_t*)0x7fff001fedba = 0x4d;
    *(uint8_t*)0x7fff001fedb9 = 0x2c;
    *(uint64_t*)0x7fff001fedb8 = v6030;

    // 0x142a41943: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5972;

    // 0x142a41976: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x24;
    *(uint8_t*)0x7fff001fedae = 0xf7;
    *(uint8_t*)0x7fff001fedad = 0x1f;
    *(uint8_t*)0x7fff001fedac = 0x17;
    *(uint8_t*)0x7fff001fedab = 0xf1;
    *(uint8_t*)0x7fff001fedaa = 0x65;
    *(uint8_t*)0x7fff001feda9 = 0x6d;
    *(uint64_t*)0x7fff001feda8 = v6121;

    // 0x142a41980: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x58;
    *(uint8_t*)0x7fff001fedb6 = 0x5;
    *(uint8_t*)0x7fff001fedb5 = 0xea;
    *(uint8_t*)0x7fff001fedb4 = 0x93;
    *(uint8_t*)0x7fff001fedb3 = 0xc7;
    *(uint8_t*)0x7fff001fedb2 = 0xdb;
    *(uint8_t*)0x7fff001fedb1 = 0xab;
    *(uint64_t*)0x7fff001fedb0 = v6139;

    // 0x142a419cc: mov qword ptr [rcx + r12], r8
    *(uint8_t*)0x7fff001fed3f = t618;
    *(uint8_t*)0x7fff001fed3e = t619;
    *(uint8_t*)0x7fff001fed3d = t620;
    *(uint8_t*)0x7fff001fed3c = t621;
    *(uint8_t*)0x7fff001fed3b = t622;
    *(uint8_t*)0x7fff001fed3a = t623;
    *(uint8_t*)0x7fff001fed39 = t624;
    *(uint64_t*)0x7fff001fed38 = v6225;

    // 0x142a419e7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xde;
    *(uint8_t*)0x7fff001fee06 = 0x4;
    *(uint8_t*)0x7fff001fee05 = 0xda;
    *(uint8_t*)0x7fff001fee04 = 0x57;
    *(uint8_t*)0x7fff001fee03 = 0xf;
    *(uint8_t*)0x7fff001fee02 = 0xb2;
    *(uint8_t*)0x7fff001fee01 = 0x2b;
    *(uint64_t*)0x7fff001fee00 = v6258;

    // 0x142a419f5: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6280;

    // 0x142a419f9: movzx ecx, r13b
    *(bytes<0>*)<sym> = t625;
    *(bytes<0>*)<sym> = t626;

    // 0x142a419fd: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t627;
    *(uint8_t*)0x7fff001fedf6 = t628;
    *(uint8_t*)0x7fff001fedf5 = t629;
    *(uint8_t*)0x7fff001fedf4 = t630;
    *(uint8_t*)0x7fff001fedf3 = t631;
    *(uint8_t*)0x7fff001fedf2 = t632;
    *(uint8_t*)0x7fff001fedf1 = t633;
    *(uint64_t*)0x7fff001fedf0 = v6300;

    // 0x142a41b1a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf633978e2f6807b;

    // 0x142a41b57: mov dword ptr [rcx + r11], r14d
    *(uint8_t*)0x7fff001fed3b = 0x44;
    *(uint8_t*)0x7fff001fed3a = 0x29;
    *(uint8_t*)0x7fff001fed39 = 0xdb;
    *(uint32_t*)0x7fff001fed38 = 0x4429dbb2;

    // 0x142a41b5e: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6692;

    // 0x142a41b6c: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x69;
    *(uint8_t*)0x7fff001fed16 = 0xa6;
    *(uint8_t*)0x7fff001fed15 = 0xf0;
    *(uint8_t*)0x7fff001fed14 = 0x91;
    *(uint8_t*)0x7fff001fed13 = 0xca;
    *(uint8_t*)0x7fff001fed12 = 0x3f;
    *(uint8_t*)0x7fff001fed11 = 0x89;
    *(uint64_t*)0x7fff001fed10 = v6721;

    // 0x142a41b9c: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t634;
    *(uint8_t*)0x7fff001fed36 = t635;
    *(uint8_t*)0x7fff001fed35 = t636;
    *(uint8_t*)0x7fff001fed34 = t637;
    *(uint8_t*)0x7fff001fed33 = t638;
    *(uint8_t*)0x7fff001fed32 = t639;
    *(uint8_t*)0x7fff001fed31 = t640;
    *(uint64_t*)0x7fff001fed30 = v6542;

    // 0x142a41bb0: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6806;

    // 0x142a41cce: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7145;

    // 0x142a41cee: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = v6228;
    *(uint8_t*)0x7fff001fed2e = v6229;
    *(uint8_t*)0x7fff001fed2d = v6230;
    *(uint8_t*)0x7fff001fed2c = v6231;
    *(uint8_t*)0x7fff001fed2b = v6686;
    *(uint8_t*)0x7fff001fed2a = v6687;
    *(uint8_t*)0x7fff001fed29 = v6688;
    *(uint64_t*)0x7fff001fed28 = v7186;

    // 0x142a41d07: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = v6228;
    *(uint8_t*)0x7fff001fedd6 = v6229;
    *(uint8_t*)0x7fff001fedd5 = v6230;
    *(uint8_t*)0x7fff001fedd4 = v6231;
    *(uint8_t*)0x7fff001fedd3 = v6686;
    *(uint8_t*)0x7fff001fedd2 = v6687;
    *(uint8_t*)0x7fff001fedd1 = v6688;
    *(uint64_t*)0x7fff001fedd0 = v7203;

    // 0x142a41d20: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = v6228;
    *(uint8_t*)0x7fff001fedde = v6229;
    *(uint8_t*)0x7fff001feddd = v6230;
    *(uint8_t*)0x7fff001feddc = v6231;
    *(uint8_t*)0x7fff001feddb = v6686;
    *(uint8_t*)0x7fff001fedda = v6687;
    *(uint8_t*)0x7fff001fedd9 = v6688;
    *(uint64_t*)0x7fff001fedd8 = v7220;

    // 0x142a41d2c: and eax, esi
    *(bytes<0>*)<sym> = t641;

    // 0x142a41d7a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t642;
    *(uint8_t*)0x7fff001fedfe = t643;
    *(uint8_t*)0x7fff001fedfd = t644;
    *(uint8_t*)0x7fff001fedfc = t645;
    *(uint8_t*)0x7fff001fedfb = t646;
    *(uint8_t*)0x7fff001fedfa = t647;
    *(uint8_t*)0x7fff001fedf9 = t648;
    *(uint64_t*)0x7fff001fedf8 = v7238;

    // 0x142a41d85: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t649;
    *(uint8_t*)0x7fff001fed96 = t650;
    *(uint8_t*)0x7fff001fed95 = t651;
    *(uint8_t*)0x7fff001fed94 = t652;
    *(uint8_t*)0x7fff001fed93 = t653;
    *(uint8_t*)0x7fff001fed92 = t654;
    *(uint8_t*)0x7fff001fed91 = t655;
    *(uint64_t*)0x7fff001fed90 = v7366;

    // 0x142a41dd7: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t656;
    *(uint8_t*)0x7fff001fee2e = t657;
    *(uint8_t*)0x7fff001fee2d = t658;
    *(uint8_t*)0x7fff001fee2c = t659;
    *(uint8_t*)0x7fff001fee2b = t660;
    *(uint8_t*)0x7fff001fee2a = t661;
    *(uint8_t*)0x7fff001fee29 = t662;
    *(uint64_t*)0x7fff001fee28 = v7484;

    // 0x142a41de2: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t663;
    *(uint8_t*)0x7fff001fed86 = t664;
    *(uint8_t*)0x7fff001fed85 = t665;
    *(uint8_t*)0x7fff001fed84 = t666;
    *(uint8_t*)0x7fff001fed83 = t667;
    *(uint8_t*)0x7fff001fed82 = t668;
    *(uint8_t*)0x7fff001fed81 = t669;
    *(uint64_t*)0x7fff001fed80 = v7506;

    // 0x142a41df6: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t670;
    *(uint8_t*)0x7fff001fed8e = t671;
    *(uint8_t*)0x7fff001fed8d = t672;
    *(uint8_t*)0x7fff001fed8c = t673;
    *(uint8_t*)0x7fff001fed8b = t674;
    *(uint8_t*)0x7fff001fed8a = t675;
    *(uint8_t*)0x7fff001fed89 = t676;
    *(uint64_t*)0x7fff001fed88 = v7541;

    // 0x142a41e12: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t677;
    *(uint8_t*)0x7fff001fed7e = t678;
    *(uint8_t*)0x7fff001fed7d = t679;
    *(uint8_t*)0x7fff001fed7c = t680;
    *(uint8_t*)0x7fff001fed7b = t681;
    *(uint8_t*)0x7fff001fed7a = t682;
    *(uint8_t*)0x7fff001fed79 = t683;
    *(uint64_t*)0x7fff001fed78 = v7575;

    // 0x142a41e31: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x20;

    // 0x142a41e58: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a41f23: cmp edx, edi
    *(bytes<0>*)<sym> = 0x801584;

    // 0x142a41f4b: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0xe8df6e;

    // 0x142a41f53: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x7172092;

    // 0x142a41f9e: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x10;

    // 0x142a41fb2: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a42037: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t684;
    *(uint8_t*)0x7fff001fed76 = t685;
    *(uint8_t*)0x7fff001fed75 = t686;
    *(uint8_t*)0x7fff001fed74 = t687;
    *(uint8_t*)0x7fff001fed73 = t688;
    *(uint8_t*)0x7fff001fed72 = t689;
    *(uint8_t*)0x7fff001fed71 = t690;
    *(uint64_t*)0x7fff001fed70 = v8302;

    // 0x142a42051: mov r8d, edi
    *(bytes<0>*)<sym> = t691;

    // 0x142a42054: or r8d, eax
    *(bytes<0>*)<sym> = t692;

    // 0x142a42057: add eax, edi
    *(bytes<0>*)<sym> = t693;

    // 0x142a42059: sub eax, r8d
    *(bytes<0>*)<sym> = t694;

    // 0x142a42062: mov ecx, edx
    *(bytes<0>*)<sym> = t695;

    // 0x142a42064: and ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t696;

    // 0x142a4206d: mov eax, edx
    *(bytes<0>*)<sym> = t695;

    // 0x142a4206f: lea ebx, [rdx - 1]
    *(bytes<0>*)<sym> = t697;

    // 0x142a42078: and eax, r10d
    *(bytes<0>*)<sym> = t698;

    // 0x142a4207b: mov r9d, edi
    *(bytes<0>*)<sym> = t691;

    // 0x142a4207e: and r9d, r10d
    *(bytes<0>*)<sym> = t699;

    // 0x142a42081: and esi, r10d
    *(bytes<0>*)<sym> = t700;

    // 0x142a42084: and ebx, r10d
    *(bytes<0>*)<sym> = t701;

    // 0x142a42090: cmp eax, ebx
    *(bytes<0>*)<sym> = t702;

    // 0x142a42096: lea eax, [rdi + r10]
    *(bytes<0>*)<sym> = t703;

    // 0x142a4209a: add eax, 0x1fffff
    *(bytes<0>*)<sym> = t704;

    // 0x142a4209f: and eax, r12d
    *(bytes<0>*)<sym> = t705;

    // 0x142a420a2: add r8d, r10d
    *(bytes<0>*)<sym> = t706;

    // 0x142a420a7: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = t707;

    // 0x142a420b2: and edi, r10d
    *(bytes<0>*)<sym> = t708;

    // 0x142a420b8: cmp esi, eax
    *(bytes<0>*)<sym> = t709;

    // 0x142a420be: or r8d, edi
    *(bytes<0>*)<sym> = t710;

    // 0x142a420c1: cmp eax, r9d
    *(bytes<0>*)<sym> = t711;

    // 0x142a420de: mov qword ptr [rax + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x1;
    *(uint8_t*)0x7fff001ff00e = 0x52;
    *(uint8_t*)0x7fff001ff00d = 0xab;
    *(uint8_t*)0x7fff001ff00c = 0xe7;
    *(uint8_t*)0x7fff001ff00b = 0x9d;
    *(uint8_t*)0x7fff001ff00a = 0xb8;
    *(uint8_t*)0x7fff001ff009 = 0xe8;
    *(uint64_t*)0x7fff001ff008 = v8550;

    // 0x142a420e2: neg r8d
    *(bytes<0>*)<sym> = t712;

    // 0x142a4210a: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t713;
    *(uint8_t*)0x7fff001fed6e = t714;
    *(uint8_t*)0x7fff001fed6d = t715;
    *(uint8_t*)0x7fff001fed6c = t716;
    *(uint8_t*)0x7fff001fed6b = t717;
    *(uint8_t*)0x7fff001fed6a = t718;
    *(uint8_t*)0x7fff001fed69 = t719;
    *(uint64_t*)0x7fff001fed68 = v8611;

    // 0x142a4212e: cmp eax, edi
    *(bytes<0>*)<sym> = 0xf8000001;

    // 0x142a42149: cmp esi, r12d
    *(bytes<0>*)<sym> = 0xf8000001;

    // 0x142a42239: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t720;
    *(uint8_t*)0x7fff001fee46 = t721;
    *(uint8_t*)0x7fff001fee45 = t722;
    *(uint8_t*)0x7fff001fee44 = t723;
    *(uint8_t*)0x7fff001fee43 = t724;
    *(uint8_t*)0x7fff001fee42 = t725;
    *(uint8_t*)0x7fff001fee41 = t726;
    *(uint64_t*)0x7fff001fee40 = v9030;

    // 0x142a42244: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t727;
    *(uint8_t*)0x7fff001fee4e = t728;
    *(uint8_t*)0x7fff001fee4d = t729;
    *(uint8_t*)0x7fff001fee4c = t730;
    *(uint8_t*)0x7fff001fee4b = t731;
    *(uint8_t*)0x7fff001fee4a = t732;
    *(uint8_t*)0x7fff001fee49 = t733;
    *(uint64_t*)0x7fff001fee48 = v9043;

    // 0x142a42250: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t734;
    *(uint8_t*)0x7fff001fee76 = t735;
    *(uint8_t*)0x7fff001fee75 = t736;
    *(uint8_t*)0x7fff001fee74 = t737;
    *(uint8_t*)0x7fff001fee73 = t738;
    *(uint8_t*)0x7fff001fee72 = t739;
    *(uint8_t*)0x7fff001fee71 = t740;
    *(uint64_t*)0x7fff001fee70 = v9056;

    // 0x142a4225c: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t741;
    *(uint8_t*)0x7fff001fee8e = t742;
    *(uint8_t*)0x7fff001fee8d = t743;
    *(uint8_t*)0x7fff001fee8c = t744;
    *(uint8_t*)0x7fff001fee8b = t745;
    *(uint8_t*)0x7fff001fee8a = t746;
    *(uint8_t*)0x7fff001fee89 = t747;
    *(uint64_t*)0x7fff001fee88 = v9069;

    // 0x142a42268: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t748;
    *(uint8_t*)0x7fff001fef2e = t749;
    *(uint8_t*)0x7fff001fef2d = t750;
    *(uint8_t*)0x7fff001fef2c = t751;
    *(uint8_t*)0x7fff001fef2b = t752;
    *(uint8_t*)0x7fff001fef2a = t753;
    *(uint8_t*)0x7fff001fef29 = t754;
    *(uint64_t*)0x7fff001fef28 = v9082;

    // 0x142a42270: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t755;
    *(uint8_t*)0x7fff001fef36 = t756;
    *(uint8_t*)0x7fff001fef35 = t757;
    *(uint8_t*)0x7fff001fef34 = t758;
    *(uint8_t*)0x7fff001fef33 = t759;
    *(uint8_t*)0x7fff001fef32 = t760;
    *(uint8_t*)0x7fff001fef31 = t761;
    *(uint64_t*)0x7fff001fef30 = v8968;

    // 0x142a42278: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t762;
    *(uint8_t*)0x7fff001fefb6 = t763;
    *(uint8_t*)0x7fff001fefb5 = t764;
    *(uint8_t*)0x7fff001fefb4 = t765;
    *(uint8_t*)0x7fff001fefb3 = t766;
    *(uint8_t*)0x7fff001fefb2 = t767;
    *(uint8_t*)0x7fff001fefb1 = t768;
    *(uint64_t*)0x7fff001fefb0 = v8992;

    // 0x142a422b2: movzx eax, al
    *(bytes<0>*)<sym> = t769;
    *(bytes<0>*)<sym> = t770;

    // 0x142a42304: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t771;
    *(uint8_t*)0x7fff001fefde = t772;
    *(uint8_t*)0x7fff001fefdd = t773;
    *(uint8_t*)0x7fff001fefdc = t774;
    *(uint8_t*)0x7fff001fefdb = t775;
    *(uint8_t*)0x7fff001fefda = t776;
    *(uint8_t*)0x7fff001fefd9 = t777;
    *(uint64_t*)0x7fff001fefd8 = v9254;

    // 0x14048ae67: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xae;
    *(uint64_t*)0x7fff001fee38 = 0x14048ae6c;

    // 0x14048ae74: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xae;
    *(uint64_t*)0x7fff001feff8 = 0x14048ae78;

    // 0x152abe79db8e8ba: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t778;
    *(uint8_t*)0x152abe79db8e8ba = t778;

    // 0x152abe79db8e8bc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t779;
    *(uint8_t*)0x152abe79db8e8ba = t779;

    // 0x152abe79db8e8be: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t780;
    *(uint8_t*)0x152abe79db8e8ba = t780;

    // 0x152abe79db8e8c0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t781;
    *(uint8_t*)0x152abe79db8e8ba = t781;

    // 0x152abe79db8e8c2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t782;
    *(uint8_t*)0x152abe79db8e8ba = t782;

    // 0x152abe79db8e8c4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t783;
    *(uint8_t*)0x152abe79db8e8ba = t783;

    // 0x152abe79db8e8c6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t784;
    *(uint8_t*)0x152abe79db8e8ba = t784;

    // 0x152abe79db8e8c8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t785;
    *(uint8_t*)0x152abe79db8e8ba = t785;

    // 0x152abe79db8e8ca: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t786;
    *(uint8_t*)0x152abe79db8e8ba = t786;

    // 0x152abe79db8e8cc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t787;
    *(uint8_t*)0x152abe79db8e8ba = t787;

    // 0x152abe79db8e8ce: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t788;
    *(uint8_t*)0x152abe79db8e8ba = t788;

    // 0x152abe79db8e8d0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t789;
    *(uint8_t*)0x152abe79db8e8ba = t789;

    // 0x152abe79db8e8d2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t790;
    *(uint8_t*)0x152abe79db8e8ba = t790;

    // 0x152abe79db8e8d4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t791;
    *(uint8_t*)0x152abe79db8e8ba = t791;

    // 0x152abe79db8e8d6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t792;
    *(uint8_t*)0x152abe79db8e8ba = t792;

    // 0x152abe79db8e8d8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t793;
    *(uint8_t*)0x152abe79db8e8ba = t793;

    // 0x152abe79db8e8da: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t794;
    *(uint8_t*)0x152abe79db8e8ba = t794;

    // 0x152abe79db8e8dc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t795;
    *(uint8_t*)0x152abe79db8e8ba = t795;

    // 0x152abe79db8e8de: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t796;
    *(uint8_t*)0x152abe79db8e8ba = t796;

    // 0x152abe79db8e8e0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t797;
    *(uint8_t*)0x152abe79db8e8ba = t797;

    // 0x152abe79db8e8e2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t798;
    *(uint8_t*)0x152abe79db8e8ba = t798;

    // 0x152abe79db8e8e4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t799;
    *(uint8_t*)0x152abe79db8e8ba = t799;

    // 0x152abe79db8e8e6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t800;
    *(uint8_t*)0x152abe79db8e8ba = t800;

    // 0x152abe79db8e8e8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t801;
    *(uint8_t*)0x152abe79db8e8ba = t801;

    // 0x152abe79db8e8ea: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t802;
    *(uint8_t*)0x152abe79db8e8ba = t802;

    // 0x152abe79db8e8ec: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t803;
    *(uint8_t*)0x152abe79db8e8ba = t803;

    // 0x152abe79db8e8ee: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t804;
    *(uint8_t*)0x152abe79db8e8ba = t804;

    // 0x152abe79db8e8f0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t805;
    *(uint8_t*)0x152abe79db8e8ba = t805;

    // 0x152abe79db8e8f2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t806;
    *(uint8_t*)0x152abe79db8e8ba = t806;

    // 0x152abe79db8e8f4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t807;
    *(uint8_t*)0x152abe79db8e8ba = t807;

    // 0x152abe79db8e8f6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t808;
    *(uint8_t*)0x152abe79db8e8ba = t808;

    // 0x152abe79db8e8f8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t809;
    *(uint8_t*)0x152abe79db8e8ba = t809;

    // 0x152abe79db8e8fa: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t810;
    *(uint8_t*)0x152abe79db8e8ba = t810;

    // 0x152abe79db8e8fc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t811;
    *(uint8_t*)0x152abe79db8e8ba = t811;

    // 0x152abe79db8e8fe: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t812;
    *(uint8_t*)0x152abe79db8e8ba = t812;

    // 0x152abe79db8e900: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t813;
    *(uint8_t*)0x152abe79db8e8ba = t813;

    // 0x152abe79db8e902: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t814;
    *(uint8_t*)0x152abe79db8e8ba = t814;

    // 0x152abe79db8e904: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t815;
    *(uint8_t*)0x152abe79db8e8ba = t815;

    // 0x152abe79db8e906: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t816;
    *(uint8_t*)0x152abe79db8e8ba = t816;

    // 0x152abe79db8e908: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t817;
    *(uint8_t*)0x152abe79db8e8ba = t817;

    // 0x152abe79db8e90a: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t818;
    *(uint8_t*)0x152abe79db8e8ba = t818;

    // 0x152abe79db8e90c: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t819;
    *(uint8_t*)0x152abe79db8e8ba = t819;

    // 0x152abe79db8e90e: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t820;
    *(uint8_t*)0x152abe79db8e8ba = t820;
```
