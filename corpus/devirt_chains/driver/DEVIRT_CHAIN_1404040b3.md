# Devirtualized pseudocode — chain driver_1404040b3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404040b3` |
| seed | `0x78123553430e8fa0` |
| insns_emulated | `3514` |
| expected_insns | `881` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8cea9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 849 |
| raw mem_writes | 6107 |
| stmts after lifting | 1898 |
| constant-only writes before fold | 959 |
| constant-only writes after fold  | 959 |
| byte-stores coalesced | 91 |
| stmts killed by DCE | 461 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.30 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8ceab
```

## CSE common sub-expressions

```
    t1 = (v3441 ^ v3439)
    t2 = (v3443 * v3439)
    t3 = (v3454 >> 0x3c)
    t4 = (v3463 >> 0x20)
    t5 = (v3465 >> (zext<64>(extract<7:0>(v3456)) & 0x3f))
    t6 = (v3472 ^ v3450)
    t7 = (v3490 ^ v3488)
    t8 = (v3492 * v3488)
    t9 = (v3503 >> 0x3c)
   t10 = (v3512 >> 0x20)
   t11 = (v3514 >> (zext<64>(extract<7:0>(v3505)) & 0x3f))
   t12 = (v3486 * v3439)
   t13 = (v3521 ^ v3499)
   t14 = (v3532 * v3488)
   t15 = (v3545 ^ v3543)
   t16 = (v3547 * v3543)
   t17 = (v3558 >> 0x3c)
   t18 = (v3567 >> 0x20)
   t19 = (v3569 >> (zext<64>(extract<7:0>(v3560)) & 0x3f))
   t20 = (v3576 ^ v3554)
   t21 = (v3583 * v3543)
   t22 = (v3590 ^ v3539)
   t23 = (v3601 ^ v3594)
   t24 = (v3612 ^ v3610)
   t25 = (v3614 * v3610)
   t26 = (v3625 >> 0x3c)
   t27 = (v3634 >> 0x20)
   t28 = (v3636 >> (zext<64>(extract<7:0>(v3627)) & 0x3f))
   t29 = (v3643 ^ v3621)
   t30 = (v3650 * v3610)
   t31 = (v3657 ^ v3539)
   t32 = (v3668 ^ v3661)
   t33 = (v3712 + v2049)
   t34 = (v3528 ^ v3539)
   t35 = (v3789 + v3771)
   t36 = (v3670 | v3603)
   t37 = concat(0x0, ((v3811 == 1) ? 0x1 : 0x0))
   t38 = (v3817 ^ v3815)
   t39 = (v3819 * v3815)
   t40 = (v3830 >> 0x3c)
   t41 = (v3839 >> 0x20)
   t42 = (v3841 >> (zext<64>(extract<7:0>(v3832)) & 0x3f))
   t43 = (v3848 ^ v3826)
   t44 = (v3855 * v3815)
   t45 = (v3862 ^ v3539)
   t46 = concat(0x0, ((v3881 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3887)
   t48 = (v3910 ^ v3908)
   t49 = (v3912 * v3908)
   t50 = (v3923 >> 0x3c)
   t51 = (v3932 >> 0x20)
   t52 = (v3934 >> (zext<64>(extract<7:0>(v3925)) & 0x3f))
   t53 = (v3941 ^ v3919)
   t54 = (v3957 ^ v3955)
   t55 = (v3959 * v3955)
   t56 = (v3970 >> 0x3c)
   t57 = (v3979 >> 0x20)
   t58 = (v3981 >> (zext<64>(extract<7:0>(v3972)) & 0x3f))
   t59 = (v3948 * v3908)
   t60 = (v3988 ^ v3966)
   t61 = (v3999 * v3955)
   t62 = (v3995 ^ v4006)
   t63 = (v4019 ^ v4017)
   t64 = (v4021 * v4017)
   t65 = (v4032 >> 0x3c)
   t66 = (v4041 >> 0x20)
   t67 = (v4043 >> (zext<64>(extract<7:0>(v4034)) & 0x3f))
   t68 = (v4057 ^ v4010)
   t69 = (v4050 ^ v4028)
   t70 = (v4066 * v4017)
   t71 = (v4073 ^ v4006)
   t72 = (v4084 ^ v4077)
   t73 = (v3791 * v3888)
   t74 = (v4117 - v4093)
   t75 = (v4086 | v4059)
   t76 = concat(0x0, ((v4136 == 1) ? 0x1 : 0x0))
   t77 = (v4142 ^ v4140)
   t78 = (v4144 * v4140)
   t79 = (v4155 >> 0x3c)
   t80 = (v4164 >> 0x20)
   t81 = (v4166 >> (zext<64>(extract<7:0>(v4157)) & 0x3f))
   t82 = (v4173 ^ v4151)
   t83 = (v4180 * v4140)
   t84 = concat(0x0, (0x1 & ((v4136 == 1) ? 0x1 : 0x0)))
   t85 = (v4187 ^ v4006)
   t86 = concat(0x0, ((v4213 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v4220)
   t88 = zext<?>(v4223)
   t89 = (v3906 ^ v4242)
   t90 = (v4244 * v4242)
   t91 = (v4255 >> 0x3c)
   t92 = (v4264 >> 0x20)
   t93 = (v4266 >> (zext<64>(extract<7:0>(v4257)) & 0x3f))
   t94 = (v4273 ^ v4251)
   t95 = (v4280 * v4242)
   t96 = (v4287 ^ v4006)
   t97 = (v4127 + v4093)
   t98 = (v4317 - v4309)
   t99 = (v4327 + v4319)
  t100 = (v4339 ^ v4337)
  t101 = (v4341 * v4337)
  t102 = (v4352 >> 0x3c)
  t103 = (v4361 >> 0x20)
  t104 = (v4363 >> (zext<64>(extract<7:0>(v4354)) & 0x3f))
  t105 = (v4329 * v4224)
  t106 = (v4377 + v4309)
  t107 = (v4370 ^ v4348)
  t108 = (v4389 * v4337)
  t109 = (v4402 ^ v4400)
  t110 = (v4404 * v4400)
  t111 = (v4415 >> 0x3c)
  t112 = (v4424 >> 0x20)
  t113 = (v4426 >> (zext<64>(extract<7:0>(v4417)) & 0x3f))
  t114 = (v4433 ^ v4411)
  t115 = (v4440 * v4400)
  t116 = (v4396 ^ v4447)
  t117 = (v4460 ^ v4458)
  t118 = (v4462 * v4458)
  t119 = (v4473 >> 0x3c)
  t120 = (v4482 >> 0x20)
  t121 = (v4484 >> (zext<64>(extract<7:0>(v4475)) & 0x3f))
  t122 = (v4498 ^ v4451)
  t123 = (v4491 ^ v4469)
  t124 = (v4507 * v4458)
  t125 = (v4514 ^ v4447)
  t126 = (v4525 ^ v4518)
  t127 = (v4545 - v4381)
  t128 = (v4527 | v4500)
  t129 = concat(extract<63:8>(v4572), ((v4577 == 1) ? 0x1 : 0x0))
  t130 = concat(extract<63:8>(v4572), (((v4577 == 1) ? 0x1 : 0x0) & 0x1))
  t131 = (v4590 ^ v4588)
  t132 = (v4592 * v4588)
  t133 = (v4603 >> 0x3c)
  t134 = (v4612 >> 0x20)
  t135 = (v4614 >> (zext<64>(extract<7:0>(v4605)) & 0x3f))
  t136 = (v4621 ^ v4599)
  t137 = (v4628 * v4588)
  t138 = (v4635 ^ v4447)
  t139 = concat(0x0, ((v4654 == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v4661)
  t141 = zext<?>(v4664)
  t142 = (v4687 ^ v4685)
  t143 = (v4689 * v4685)
  t144 = (v4700 >> 0x3c)
  t145 = (v4709 >> 0x20)
  t146 = (v4711 >> (zext<64>(extract<7:0>(v4702)) & 0x3f))
  t147 = (v4718 ^ v4696)
  t148 = (v4725 * v4685)
  t149 = (v4732 ^ v4447)
  t150 = (v4754 - v4381)
  t151 = (v4756 - v4568)
  t152 = (v4772 + v4764)
  t153 = (v4784 ^ v4782)
  t154 = (v4786 * v4782)
  t155 = (v4797 >> 0x3c)
  t156 = (v4806 >> 0x20)
  t157 = (v4808 >> (zext<64>(extract<7:0>(v4799)) & 0x3f))
  t158 = (v4824 ^ v4822)
  t159 = (v4826 * v4822)
  t160 = (v4837 >> 0x3c)
  t161 = (v4846 >> 0x20)
  t162 = (v4848 >> (zext<64>(extract<7:0>(v4839)) & 0x3f))
  t163 = (v4815 ^ v4793)
  t164 = (v4862 * v4782)
  t165 = (v4855 ^ v4833)
  t166 = (v4873 * v4822)
  t167 = (v4880 ^ v4869)
  t168 = (v4891 ^ v4884)
  t169 = (v4902 ^ v4900)
  t170 = (v4904 * v4900)
  t171 = (v4915 >> 0x3c)
  t172 = (v4924 >> 0x20)
  t173 = (v4926 >> (zext<64>(extract<7:0>(v4917)) & 0x3f))
  t174 = (v4933 ^ v4911)
  t175 = (v4940 * v4900)
  t176 = (v4947 ^ v4869)
  t177 = (v4958 ^ v4951)
  t178 = (v4774 * v4672)
  t179 = (v4568 + v4967)
  t180 = (v4980 + v4381)
  t181 = (v4990 - v4982)
  t182 = (v4960 | v4893)
  t183 = concat(0x0, ((v5022 == 1) ? 0x1 : 0x0))
  t184 = concat(0x0, (((v5022 == 1) ? 0x1 : 0x0) & 0x1))
  t185 = (v5035 ^ v5033)
  t186 = (v5037 * v5033)
  t187 = (v5048 >> 0x3c)
  t188 = (v5057 >> 0x20)
  t189 = (v5059 >> (zext<64>(extract<7:0>(v5050)) & 0x3f))
  t190 = (v5066 ^ v5044)
  t191 = (v5073 * v5033)
  t192 = (v5080 ^ v4869)
  t193 = concat(0x0, ((v5099 == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v5106)
  t195 = zext<?>(v5109)
  t196 = (v3437 ^ v5119)
  t197 = (v5121 * v5119)
  t198 = (v5132 >> 0x3c)
  t199 = (v5141 >> 0x20)
  t200 = (v5143 >> (zext<64>(extract<7:0>(v5134)) & 0x3f))
  t201 = (v5150 ^ v5128)
  t202 = (v5157 * v5119)
  t203 = (v5164 ^ v4869)
  t204 = (v5186 - v4381)
  t205 = (v5188 - v4568)
  t206 = (v5196 - v4967)
  t207 = (v5204 - v5013)
  t208 = (v5220 + v5212)
  t209 = (v4982 + v5232)
  t210 = (v5245 + v5013)
  t211 = (v5261 + v5253)
  t212 = (v5222 * v5117)
  t213 = (v5263 + v5271)
  t214 = (v5327 ^ v5354)
  t215 = (v5363 - v5356)
  t216 = (v5373 * v3888)
  t217 = (v5356 + v5375)
  t218 = (v5346 ^ v5354)
  t219 = (v5387 - v5379)
  t220 = (v5375 + v5402)
  t221 = (v5365 - v5406)
  t222 = (v5354 - v5379)
  t223 = (v5379 + v5402)
  t224 = (v5422 - v5402)
  t225 = (v5440 | v4555)
  t226 = (v5442 | v4224)
  t227 = (v5460 * v5414)
  t228 = (v5430 + v5467)
  t229 = (v5432 - v5467)
  t230 = (v5414 - v5467)
  t231 = (v5471 + v5495)
  t232 = (v5487 - v5495)
  t233 = (v5507 * v5117)
  t234 = (v5515 + v5499)
  t235 = (v5860 - v5957)
  t236 = (v6158 * v3888)
  t237 = (v6164 | v4099)
  t238 = (v6160 + v5957)
  t239 = (v6377 - v6160)
  t240 = (v6150 - v6160)
  t241 = (v6387 * v6166)
  t242 = (v6385 + v6403)
  t243 = (v6395 - v6403)
  t244 = (v6427 + v4291)
  t245 = (v6435 * v6443)
  t246 = (v6425 - v6445)
  t247 = (v6478 + v6470)
  t248 = (v6494 | v6501)
  t249 = (v6503 | v4665)
  t250 = (v6415 * v6510)
  t251 = (v6517 + v6407)
  t252 = (v6166 * v6563)
  t253 = (v6596 - v6592)
  t254 = (v6598 * v6510)
  t255 = (v6592 + v6573)
  t256 = (v6610 + v6606)
  t257 = zext<?>(v6654)
  t258 = zext<?>(v6662)
  t259 = zext<?>(v6670)
  t260 = (v6682 * v6671)
  t261 = (v6686 + v6680)
  t262 = (v6711 * v3888)
  t263 = (v6717 + v6713)
  t264 = (v6713 - v6727)
  t265 = (v6739 + v6731)
  t266 = (v6741 * v6443)
  t267 = (v6731 - v6749)
  t268 = (v6761 + v6753)
  t269 = (v6763 * v6652)
  t270 = (v6858 * v6866)
  t271 = (v6868 + v6850)
  t272 = (v6891 * v6893)
  t273 = (v6893 * v6899)
  t274 = (v6563 - v6901)
  t275 = (v6510 | v4224)
  t276 = (v6899 - v6901)
  t277 = (v6924 - v6913)
  t278 = (v6932 * v6917)
  t279 = (v6901 + v6573)
  t280 = (v6944 + v6913)
  t281 = (v6952 + v6940)
  t282 = (v6979 + v6470)
  t283 = (v6981 - v6490)
  t284 = (v6999 + v6997)
  t285 = (v7001 * v4665)
  t286 = (v6470 + v5168)
  t287 = (v7013 - v6490)
  t288 = (v7021 - v7009)
  t289 = (v7037 + v7029)
  t290 = (v6490 + v6445)
  t291 = (v7047 + v7009)
  t292 = (v7063 + v7055)
  t293 = (v7039 * v6866)
  t294 = (v7065 + v7073)
  t295 = (v7098 + v3771)
  t296 = (v6753 - v7121)
  t297 = (v7131 + v7123)
  t298 = (v7123 - v7141)
  t299 = (v7145 + v7153)
  t300 = (v7155 * v7077)
  t301 = (v6895 + v3355)
  t302 = (v7167 + v6727)
  t303 = (v7175 + v6749)
  t304 = (v7183 + v7121)
  t305 = (v7191 + v7141)
  t306 = (v7199 + v7163)
  t307 = (v7215 + v7207)
  t308 = (v7217 + v5286)
  t309 = extract<63:56>(v2048)
  t310 = extract<55:48>(v2048)
  t311 = extract<47:40>(v2048)
  t312 = extract<39:32>(v2048)
  t313 = extract<31:24>(v2048)
  t314 = extract<23:16>(v2048)
  t315 = extract<15:8>(v2048)
  t316 = extract<63:56>(v2050)
  t317 = extract<55:48>(v2050)
  t318 = extract<47:40>(v2050)
  t319 = extract<39:32>(v2050)
  t320 = extract<31:24>(v2050)
  t321 = extract<23:16>(v2050)
  t322 = extract<15:8>(v2050)
  t323 = extract<63:56>(v2054)
  t324 = extract<55:48>(v2054)
  t325 = extract<47:40>(v2054)
  t326 = extract<39:32>(v2054)
  t327 = extract<31:24>(v2054)
  t328 = extract<23:16>(v2054)
  t329 = extract<15:8>(v2054)
  t330 = extract<63:56>(v2058)
  t331 = extract<55:48>(v2058)
  t332 = extract<47:40>(v2058)
  t333 = extract<39:32>(v2058)
  t334 = extract<31:24>(v2058)
  t335 = extract<23:16>(v2058)
  t336 = extract<15:8>(v2058)
  t337 = extract<63:56>(v2056)
  t338 = extract<55:48>(v2056)
  t339 = extract<47:40>(v2056)
  t340 = extract<39:32>(v2056)
  t341 = extract<31:24>(v2056)
  t342 = extract<23:16>(v2056)
  t343 = extract<15:8>(v2056)
  t344 = extract<63:56>(v2051)
  t345 = extract<55:48>(v2051)
  t346 = extract<47:40>(v2051)
  t347 = extract<39:32>(v2051)
  t348 = extract<31:24>(v2051)
  t349 = extract<23:16>(v2051)
  t350 = extract<15:8>(v2051)
  t351 = extract<63:56>(v2053)
  t352 = extract<55:48>(v2053)
  t353 = extract<47:40>(v2053)
  t354 = extract<39:32>(v2053)
  t355 = extract<31:24>(v2053)
  t356 = extract<23:16>(v2053)
  t357 = extract<15:8>(v2053)
  t358 = extract<63:56>(v2055)
  t359 = extract<55:48>(v2055)
  t360 = extract<47:40>(v2055)
  t361 = extract<39:32>(v2055)
  t362 = extract<31:24>(v2055)
  t363 = extract<23:16>(v2055)
  t364 = extract<15:8>(v2055)
  t365 = extract<63:56>(v2057)
  t366 = extract<55:48>(v2057)
  t367 = extract<47:40>(v2057)
  t368 = extract<39:32>(v2057)
  t369 = extract<31:24>(v2057)
  t370 = extract<23:16>(v2057)
  t371 = extract<15:8>(v2057)
  t372 = extract<63:56>(v2403)
  t373 = extract<55:48>(v2403)
  t374 = extract<47:40>(v2403)
  t375 = extract<39:32>(v2403)
  t376 = extract<31:24>(v2403)
  t377 = extract<23:16>(v2403)
  t378 = extract<15:8>(v2403)
  t379 = extract<63:56>(v2059)
  t380 = extract<55:48>(v2059)
  t381 = extract<47:40>(v2059)
  t382 = extract<39:32>(v2059)
  t383 = extract<31:24>(v2059)
  t384 = extract<23:16>(v2059)
  t385 = extract<15:8>(v2059)
  t386 = extract<63:56>(v2049)
  t387 = extract<55:48>(v2049)
  t388 = extract<47:40>(v2049)
  t389 = extract<39:32>(v2049)
  t390 = extract<31:24>(v2049)
  t391 = extract<23:16>(v2049)
  t392 = extract<15:8>(v2049)
  t393 = extract<63:56>(v3741)
  t394 = extract<55:48>(v3741)
  t395 = extract<47:40>(v3741)
  t396 = extract<39:32>(v3741)
  t397 = extract<31:24>(v3741)
  t398 = extract<23:16>(v3741)
  t399 = extract<15:8>(v3741)
  t400 = extract<63:56>(v3771)
  t401 = extract<55:48>(v3771)
  t402 = extract<47:40>(v3771)
  t403 = extract<39:32>(v3771)
  t404 = extract<31:24>(v3771)
  t405 = extract<23:16>(v3771)
  t406 = extract<15:8>(v3771)
  t407 = (v3866 - v3873)
  t408 = (extract<31:0>(v3885) & extract<31:0>(v3813))
  t409 = extract<63:56>(v3888)
  t410 = extract<55:48>(v3888)
  t411 = extract<47:40>(v3888)
  t412 = extract<39:32>(v3888)
  t413 = extract<31:24>(v3887)
  t414 = extract<23:16>(v3887)
  t415 = extract<15:8>(v3887)
  t416 = (v4198 - v4205)
  t417 = (0x1 & ((v4136 == 1) ? 0x1 : 0x0))
  t418 = zext<?>(v4219)
  t419 = (extract<31:0>(v4217) & v4220)
  t420 = extract<63:56>(v4224)
  t421 = extract<55:48>(v4224)
  t422 = extract<47:40>(v4224)
  t423 = extract<39:32>(v4224)
  t424 = extract<31:24>(v4223)
  t425 = extract<23:16>(v4223)
  t426 = extract<15:8>(v4223)
  t427 = extract<63:56>(v4291)
  t428 = extract<55:48>(v4291)
  t429 = extract<47:40>(v4291)
  t430 = extract<39:32>(v4291)
  t431 = extract<31:24>(v4291)
  t432 = extract<23:16>(v4291)
  t433 = extract<15:8>(v4291)
  t434 = (v4639 - v4646)
  t435 = (((v4577 == 1) ? 0x1 : 0x0) & 0x1)
  t436 = zext<?>(v4660)
  t437 = (extract<31:0>(v4658) & v4661)
  t438 = extract<63:56>(v4665)
  t439 = extract<55:48>(v4665)
  t440 = extract<47:40>(v4665)
  t441 = extract<39:32>(v4665)
  t442 = extract<31:24>(v4664)
  t443 = extract<23:16>(v4664)
  t444 = extract<15:8>(v4664)
  t445 = extract<63:56>(v4736)
  t446 = extract<55:48>(v4736)
  t447 = extract<47:40>(v4736)
  t448 = extract<39:32>(v4736)
  t449 = extract<31:24>(v4736)
  t450 = extract<23:16>(v4736)
  t451 = extract<15:8>(v4736)
  t452 = (v5084 - v5091)
  t453 = (((v5022 == 1) ? 0x1 : 0x0) & 0x1)
  t454 = zext<?>(v5105)
  t455 = (extract<31:0>(v5103) & v5106)
  t456 = extract<63:56>(v5168)
  t457 = extract<55:48>(v5168)
  t458 = extract<47:40>(v5168)
  t459 = extract<39:32>(v5168)
  t460 = extract<31:24>(v5168)
  t461 = extract<23:16>(v5168)
  t462 = extract<15:8>(v5168)
  t463 = extract<63:56>(v5117)
  t464 = extract<55:48>(v5117)
  t465 = extract<47:40>(v5117)
  t466 = extract<39:32>(v5117)
  t467 = extract<31:24>(v5109)
  t468 = extract<23:16>(v5109)
  t469 = extract<15:8>(v5109)
  t470 = extract<63:56>(v5286)
  t471 = extract<55:48>(v5286)
  t472 = extract<47:40>(v5286)
  t473 = extract<39:32>(v5286)
  t474 = extract<31:24>(v5286)
  t475 = extract<23:16>(v5286)
  t476 = extract<15:8>(v5286)
  t477 = extract<63:56>(v5442)
  t478 = extract<55:48>(v5442)
  t479 = extract<47:40>(v5442)
  t480 = extract<39:32>(v5442)
  t481 = extract<31:24>(v5442)
  t482 = extract<23:16>(v5442)
  t483 = extract<15:8>(v5442)
  t484 = extract<63:56>(v6331)
  t485 = extract<55:48>(v6331)
  t486 = extract<47:40>(v6331)
  t487 = extract<39:32>(v6331)
  t488 = extract<31:24>(v6331)
  t489 = extract<23:16>(v6331)
  t490 = extract<15:8>(v6331)
  t491 = extract<63:56>(v5534)
  t492 = extract<55:48>(v5534)
  t493 = extract<47:40>(v5534)
  t494 = extract<39:32>(v5534)
  t495 = extract<31:24>(v5534)
  t496 = extract<23:16>(v5534)
  t497 = extract<15:8>(v5534)
  t498 = extract<63:56>(v6521)
  t499 = extract<55:48>(v6521)
  t500 = extract<47:40>(v6521)
  t501 = extract<39:32>(v6521)
  t502 = extract<31:24>(v6521)
  t503 = extract<23:16>(v6521)
  t504 = extract<15:8>(v6521)
  t505 = extract<63:56>(v6618)
  t506 = extract<55:48>(v6618)
  t507 = extract<47:40>(v6618)
  t508 = extract<39:32>(v6618)
  t509 = extract<31:24>(v6618)
  t510 = extract<23:16>(v6618)
  t511 = extract<15:8>(v6618)
  t512 = (0x5e & extract<31:0>(v6652))
  t513 = (v6654 & 0x1)
  t514 = (v6662 | v5109)
  t515 = extract<63:56>(v6690)
  t516 = extract<55:48>(v6690)
  t517 = extract<47:40>(v6690)
  t518 = extract<39:32>(v6690)
  t519 = extract<31:24>(v6690)
  t520 = extract<23:16>(v6690)
  t521 = extract<15:8>(v6690)
  t522 = extract<63:56>(v6773)
  t523 = extract<55:48>(v6773)
  t524 = extract<47:40>(v6773)
  t525 = extract<39:32>(v6773)
  t526 = extract<31:24>(v6773)
  t527 = extract<23:16>(v6773)
  t528 = extract<15:8>(v6773)
  t529 = extract<63:56>(v6872)
  t530 = extract<55:48>(v6872)
  t531 = extract<47:40>(v6872)
  t532 = extract<39:32>(v6872)
  t533 = extract<31:24>(v6872)
  t534 = extract<23:16>(v6872)
  t535 = extract<15:8>(v6872)
  t536 = extract<63:56>(v6960)
  t537 = extract<55:48>(v6960)
  t538 = extract<47:40>(v6960)
  t539 = extract<39:32>(v6960)
  t540 = extract<31:24>(v6960)
  t541 = extract<23:16>(v6960)
  t542 = extract<15:8>(v6960)
  t543 = extract<63:56>(v7079)
  t544 = extract<55:48>(v7079)
  t545 = extract<47:40>(v7079)
  t546 = extract<39:32>(v7079)
  t547 = extract<31:24>(v7079)
  t548 = extract<23:16>(v7079)
  t549 = extract<15:8>(v7079)
  t550 = extract<63:56>(v7100)
  t551 = extract<55:48>(v7100)
  t552 = extract<47:40>(v7100)
  t553 = extract<39:32>(v7100)
  t554 = extract<31:24>(v7100)
  t555 = extract<23:16>(v7100)
  t556 = extract<15:8>(v7100)
  t557 = extract<7:0>(v7291)
  t558 = (0x2 * extract<7:0>(v7291))
  t559 = (0x3 * extract<7:0>(v7291))
  t560 = (0x4 * extract<7:0>(v7291))
  t561 = (0x5 * extract<7:0>(v7291))
  t562 = (0x6 * extract<7:0>(v7291))
  t563 = (0x7 * extract<7:0>(v7291))
  t564 = (0x8 * extract<7:0>(v7291))
  t565 = (0x9 * extract<7:0>(v7291))
  t566 = (0xa * extract<7:0>(v7291))
  t567 = (0xb * extract<7:0>(v7291))
  t568 = (0xc * extract<7:0>(v7291))
  t569 = (0xd * extract<7:0>(v7291))
  t570 = (0xe * extract<7:0>(v7291))
  t571 = (0xf * extract<7:0>(v7291))
  t572 = (0x10 * extract<7:0>(v7291))
  t573 = (0x11 * extract<7:0>(v7291))
  t574 = (0x12 * extract<7:0>(v7291))
  t575 = (0x13 * extract<7:0>(v7291))
  t576 = (0x14 * extract<7:0>(v7291))
  t577 = (0x15 * extract<7:0>(v7291))
  t578 = (0x16 * extract<7:0>(v7291))
  t579 = (0x17 * extract<7:0>(v7291))
  t580 = (0x18 * extract<7:0>(v7291))
  t581 = (0x19 * extract<7:0>(v7291))
  t582 = (0x1a * extract<7:0>(v7291))
  t583 = (0x1b * extract<7:0>(v7291))
  t584 = (0x1c * extract<7:0>(v7291))
  t585 = (0x1d * extract<7:0>(v7291))
  t586 = (0x1e * extract<7:0>(v7291))
  t587 = (0x1f * extract<7:0>(v7291))
  t588 = (0x20 * extract<7:0>(v7291))
  t589 = (0x21 * extract<7:0>(v7291))
  t590 = (0x22 * extract<7:0>(v7291))
  t591 = (0x23 * extract<7:0>(v7291))
  t592 = (0x24 * extract<7:0>(v7291))
  t593 = (0x25 * extract<7:0>(v7291))
  t594 = (0x26 * extract<7:0>(v7291))
  t595 = (0x27 * extract<7:0>(v7291))
  t596 = (0x28 * extract<7:0>(v7291))
  t597 = (0x29 * extract<7:0>(v7291))
  t598 = (0x2a * extract<7:0>(v7291))
  t599 = (0x2b * extract<7:0>(v7291))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1422ef127: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140984100: mov rbp, rsp
    rbp = v2770;

    // 0x14098410a: mov r15, r12
    r15 = v2673;

    // 0x14098410d: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140984136: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14098415b: imul r11, r9
    r11 = v2845;

    // 0x140984176: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x14098419b: imul rax, rsi
    rax = v2917;

    // 0x1409841e4: imul rdx, r12
    rdx = v2989;

    // 0x1409841eb: mov rbx, rdi
    rbx = v2824;

    // 0x140984229: mov r11, r10
    r11 = v2887;

    // 0x140984245: mov rax, r10
    rax = v3098;

    // 0x14098424b: mov rcx, rax
    rcx = v3120;

    // 0x140984259: imul r8, r9
    r8 = v3077;

    // 0x14098427e: add rax, rcx
    rax = v3125;

    // 0x14098428e: add rcx, rax
    rcx = v3191;

    // 0x14098429e: add r11, r11
    r11 = v3203;

    // 0x1409842a1: mov r10, rcx
    r10 = v3193;

    // 0x1409842a4: sub rcx, r11
    rcx = v3193;

    // 0x1409842a7: mov r11, rax
    r11 = v3175;

    // 0x1409842be: mov r11, rax
    r11 = v3175;

    // 0x1409842f2: mov rax, qword ptr [r15 + 0xc0]
    rax = v2390;

    // 0x140984306: mov rax, rdx
    rax = v3337;

    // 0x140984326: imul rcx, r12
    rcx = v3396;

    // 0x140984334: mov r8, qword ptr [r15 + 0x50]
    r8 = v2054;

    // 0x140984342: mov rax, r8
    rax = v3437;

    // 0x140984345: xor rax, rdx
    rax = t1;

    // 0x140984348: imul rax, rdx
    rax = t2;

    // 0x14098434c: mov rcx, rax
    rcx = v3450;

    // 0x14098434f: shr rcx, 0x3c
    rcx = t3;

    // 0x140984353: mov rdi, rax
    rdi = v3450;

    // 0x140984356: shr rdi, 0x20
    rdi = t4;

    // 0x14098435a: shr rdi, cl
    rdi = t5;

    // 0x14098435d: xor rdi, rax
    rdi = t6;

    // 0x140984360: mov r14, rdi
    r14 = v3479;

    // 0x14098436d: mov r10, r8
    r10 = v3437;

    // 0x140984370: xor r10, rdi
    r10 = t7;

    // 0x140984373: imul r10, rdi
    r10 = t8;

    // 0x140984377: mov rcx, r10
    rcx = v3499;

    // 0x14098437a: shr rcx, 0x3c
    rcx = t9;

    // 0x14098437e: mov rax, r10
    rax = v3499;

    // 0x140984381: shr rax, 0x20
    rax = t10;

    // 0x140984385: shr rax, cl
    rax = t11;

    // 0x140984388: imul r14, rdx
    r14 = t12;

    // 0x14098438c: xor rax, r10
    rax = t13;

    // 0x14098438f: imul rax, rdi
    rax = t14;

    // 0x14098439d: mov rdi, r8
    rdi = v3437;

    // 0x1409843a0: xor rdi, rdx
    rdi = t15;

    // 0x1409843a3: imul rdi, rdx
    rdi = t16;

    // 0x1409843a7: mov rcx, rdi
    rcx = v3554;

    // 0x1409843aa: shr rcx, 0x3c
    rcx = t17;

    // 0x1409843ae: mov r10, rdi
    r10 = v3554;

    // 0x1409843b1: shr r10, 0x20
    r10 = t18;

    // 0x1409843b5: shr r10, cl
    r10 = t19;

    // 0x1409843b8: xor r10, rdi
    r10 = t20;

    // 0x1409843bb: imul r10, rdx
    r10 = t21;

    // 0x1409843bf: xor r10, rax
    r10 = t22;

    // 0x1409843cc: xor rdi, r10
    rdi = t23;

    // 0x1409843d9: mov r10, r8
    r10 = v3437;

    // 0x1409843dc: xor r10, rdx
    r10 = t24;

    // 0x1409843df: imul r10, rdx
    r10 = t25;

    // 0x1409843e3: mov rcx, r10
    rcx = v3621;

    // 0x1409843e6: shr rcx, 0x3c
    rcx = t26;

    // 0x1409843ea: mov r11, r10
    r11 = v3621;

    // 0x1409843ed: shr r11, 0x20
    r11 = t27;

    // 0x1409843f1: shr r11, cl
    r11 = t28;

    // 0x1409843f4: xor r11, r10
    r11 = t29;

    // 0x1409843f7: imul r11, rdx
    r11 = t30;

    // 0x1409843fb: xor r11, rax
    r11 = t31;

    // 0x140984408: xor rcx, r11
    rcx = t32;

    // 0x140984445: add rdx, qword ptr [r15 + 0x170]
    rdx = t33;

    // 0x140984457: xor r14, rax
    r14 = t34;

    // 0x14098446b: add rdx, r14
    rdx = t35;

    // 0x140984470: or rcx, rdi
    rcx = t36;

    // 0x140984473: sete bl
    rbx = t37;

    // 0x140984480: mov r10, r8
    r10 = v3437;

    // 0x140984483: xor r10, rdi
    r10 = t38;

    // 0x140984486: imul r10, rdi
    r10 = t39;

    // 0x14098448a: mov rcx, r10
    rcx = v3826;

    // 0x14098448d: shr rcx, 0x3c
    rcx = t40;

    // 0x140984491: mov r11, r10
    r11 = v3826;

    // 0x140984494: shr r11, 0x20
    r11 = t41;

    // 0x140984498: shr r11, cl
    r11 = t42;

    // 0x14098449b: xor r11, r10
    r11 = t43;

    // 0x14098449e: imul r11, rdi
    r11 = t44;

    // 0x1409844a2: xor r11, rax
    r11 = t45;

    // 0x1409844b7: sete sil
    rsi = t46;

    // 0x1409844bb: and esi, ebx
    rsi = t47;

    // 0x1409844c1: mov rdi, qword ptr [r15 + 0x158]
    rdi = v2059;

    // 0x1409844d2: mov rax, rdi
    rax = v3906;

    // 0x1409844d5: xor rax, r11
    rax = t48;

    // 0x1409844d8: imul rax, r11
    rax = t49;

    // 0x1409844dc: mov rcx, rax
    rcx = v3919;

    // 0x1409844df: shr rcx, 0x3c
    rcx = t50;

    // 0x1409844e3: mov r10, rax
    r10 = v3919;

    // 0x1409844e6: shr r10, 0x20
    r10 = t51;

    // 0x1409844ea: shr r10, cl
    r10 = t52;

    // 0x1409844ed: xor r10, rax
    r10 = t53;

    // 0x1409844fa: mov r14, rdi
    r14 = v3906;

    // 0x1409844fd: xor r14, rbx
    r14 = t54;

    // 0x140984500: imul r14, rbx
    r14 = t55;

    // 0x140984504: mov rcx, r14
    rcx = v3966;

    // 0x140984507: shr rcx, 0x3c
    rcx = t56;

    // 0x14098450b: mov rax, r14
    rax = v3966;

    // 0x14098450e: shr rax, 0x20
    rax = t57;

    // 0x140984512: shr rax, cl
    rax = t58;

    // 0x140984515: imul r10, r11
    r10 = t59;

    // 0x140984519: xor rax, r14
    rax = t60;

    // 0x14098451c: imul rax, rbx
    rax = t61;

    // 0x140984520: xor r10, rax
    r10 = t62;

    // 0x14098452d: mov rbx, rdi
    rbx = v3906;

    // 0x140984530: xor rbx, r11
    rbx = t63;

    // 0x140984533: imul rbx, r11
    rbx = t64;

    // 0x140984537: mov rcx, rbx
    rcx = v4028;

    // 0x14098453a: shr rcx, 0x3c
    rcx = t65;

    // 0x14098453e: mov r14, rbx
    r14 = v4028;

    // 0x140984541: shr r14, 0x20
    r14 = t66;

    // 0x140984545: shr r14, cl
    r14 = t67;

    // 0x140984552: xor rcx, r10
    rcx = t68;

    // 0x140984555: xor r14, rbx
    r14 = t69;

    // 0x140984558: imul r14, r11
    r14 = t70;

    // 0x14098455c: xor r14, rax
    r14 = t71;

    // 0x140984569: xor r10, r14
    r10 = t72;

    // 0x14098456c: imul rdx, rsi
    rdx = t73;

    // 0x140984584: sub r11, rdx
    r11 = t74;

    // 0x140984587: imul r11, rbx
    r11 = v4119;

    // 0x14098458b: or r10, rcx
    r10 = t75;

    // 0x14098458e: sete bl
    rbx = t76;

    // 0x14098459b: mov r14, rdi
    r14 = v3906;

    // 0x14098459e: xor r14, r10
    r14 = t77;

    // 0x1409845a1: imul r14, r10
    r14 = t78;

    // 0x1409845a5: mov rcx, r14
    rcx = v4151;

    // 0x1409845a8: shr rcx, 0x3c
    rcx = t79;

    // 0x1409845ac: mov r15, r14
    r15 = v4151;

    // 0x1409845af: shr r15, 0x20
    r15 = t80;

    // 0x1409845b3: shr r15, cl
    r15 = t81;

    // 0x1409845b6: xor r15, r14
    r15 = t82;

    // 0x1409845b9: imul r15, r10
    r15 = t83;

    // 0x1409845bd: and r9b, bl
    r9 = t84;

    // 0x1409845c0: xor r15, rax
    r15 = t85;

    // 0x1409845d6: sete r10b
    r10 = t86;

    // 0x1409845da: movzx ecx, r9b
    rcx = t87;

    // 0x1409845de: and r10d, ecx
    r10 = t88;

    // 0x1409845ef: xor rdi, r9
    rdi = t89;

    // 0x1409845f2: imul rdi, r9
    rdi = t90;

    // 0x1409845f6: mov rcx, rdi
    rcx = v4251;

    // 0x1409845f9: shr rcx, 0x3c
    rcx = t91;

    // 0x1409845fd: mov rbx, rdi
    rbx = v4251;

    // 0x140984600: shr rbx, 0x20
    rbx = t92;

    // 0x140984604: shr rbx, cl
    rbx = t93;

    // 0x140984607: xor rbx, rdi
    rbx = t94;

    // 0x14098460a: imul rbx, r9
    rbx = t95;

    // 0x14098460e: xor rbx, rax
    rbx = t96;

    // 0x140984618: add r11, rdx
    r11 = t97;

    // 0x14098461b: mov rax, rbx
    rax = v4291;

    // 0x14098461e: sub rax, r11
    rax = t98;

    // 0x14098462b: add rdi, rax
    rdi = t99;

    // 0x140984638: mov r9, r8
    r9 = v3437;

    // 0x14098463b: xor r9, rax
    r9 = t100;

    // 0x14098463e: imul r9, rax
    r9 = t101;

    // 0x140984642: mov rcx, r9
    rcx = v4348;

    // 0x140984645: shr rcx, 0x3c
    rcx = t102;

    // 0x140984649: mov rdx, r9
    rdx = v4348;

    // 0x14098464c: shr rdx, 0x20
    rdx = t103;

    // 0x140984650: shr rdx, cl
    rdx = t104;

    // 0x140984653: imul rdi, r10
    rdi = t105;

    // 0x140984657: add rdi, r11
    rdi = t106;

    // 0x14098465a: xor rdx, r9
    rdx = t107;

    // 0x14098465d: imul rdx, rax
    rdx = t108;

    // 0x14098466b: mov r10, r8
    r10 = v3437;

    // 0x14098466e: xor r10, r9
    r10 = t109;

    // 0x140984671: imul r10, r9
    r10 = t110;

    // 0x140984675: mov rcx, r10
    rcx = v4411;

    // 0x140984678: shr rcx, 0x3c
    rcx = t111;

    // 0x14098467c: mov rax, r10
    rax = v4411;

    // 0x14098467f: shr rax, 0x20
    rax = t112;

    // 0x140984683: shr rax, cl
    rax = t113;

    // 0x140984686: xor rax, r10
    rax = t114;

    // 0x140984689: imul rax, r9
    rax = t115;

    // 0x14098468d: xor rdx, rax
    rdx = t116;

    // 0x14098469a: mov r10, r8
    r10 = v3437;

    // 0x14098469d: xor r10, r9
    r10 = t117;

    // 0x1409846a0: imul r10, r9
    r10 = t118;

    // 0x1409846a4: mov rcx, r10
    rcx = v4469;

    // 0x1409846a7: shr rcx, 0x3c
    rcx = t119;

    // 0x1409846ab: mov r11, r10
    r11 = v4469;

    // 0x1409846ae: shr r11, 0x20
    r11 = t120;

    // 0x1409846b2: shr r11, cl
    r11 = t121;

    // 0x1409846bf: xor rcx, rdx
    rcx = t122;

    // 0x1409846c2: xor r11, r10
    r11 = t123;

    // 0x1409846c5: imul r11, r9
    r11 = t124;

    // 0x1409846c9: xor r11, rax
    r11 = t125;

    // 0x1409846d6: xor rdx, r11
    rdx = t126;

    // 0x1409846dc: mov rsi, qword ptr [rbp - 8]
    rsi = v2874;

    // 0x1409846ed: sub r9, rdi
    r9 = t127;

    // 0x1409846f8: imul r9, r10
    r9 = v4547;

    // 0x1409846fc: or rdx, rcx
    rdx = t128;

    // 0x1409846ff: sete dl
    rdx = t129;

    // 0x140984702: and dl, sil
    rdx = t130;

    // 0x14098470f: mov r10, r8
    r10 = v3437;

    // 0x140984712: xor r10, rsi
    r10 = t131;

    // 0x140984715: imul r10, rsi
    r10 = t132;

    // 0x140984719: mov rcx, r10
    rcx = v4599;

    // 0x14098471c: shr rcx, 0x3c
    rcx = t133;

    // 0x140984720: mov r11, r10
    r11 = v4599;

    // 0x140984723: shr r11, 0x20
    r11 = t134;

    // 0x140984727: shr r11, cl
    r11 = t135;

    // 0x14098472a: xor r11, r10
    r11 = t136;

    // 0x14098472d: imul r11, rsi
    r11 = t137;

    // 0x140984731: xor r11, rax
    r11 = t138;

    // 0x140984746: sete sil
    rsi = t139;

    // 0x14098474a: movzx ecx, dl
    rcx = t140;

    // 0x14098474d: and esi, ecx
    rsi = t141;

    // 0x14098474f: mov r15, rsi
    r15 = v4665;

    // 0x140984760: mov rsi, r8
    rsi = v3437;

    // 0x140984763: xor rsi, rdx
    rsi = t142;

    // 0x140984766: imul rsi, rdx
    rsi = t143;

    // 0x14098476a: mov rcx, rsi
    rcx = v4696;

    // 0x14098476d: shr rcx, 0x3c
    rcx = t144;

    // 0x140984771: mov r10, rsi
    r10 = v4696;

    // 0x140984774: shr r10, 0x20
    r10 = t145;

    // 0x140984778: shr r10, cl
    r10 = t146;

    // 0x14098477b: xor r10, rsi
    r10 = t147;

    // 0x14098477e: imul r10, rdx
    r10 = t148;

    // 0x140984782: xor r10, rax
    r10 = t149;

    // 0x14098478c: mov rax, r10
    rax = v4736;

    // 0x14098478f: sub rax, rdi
    rax = t150;

    // 0x140984792: sub rax, r9
    rax = t151;

    // 0x14098479f: add rsi, rax
    rsi = t152;

    // 0x1409847ac: mov r10, r8
    r10 = v3437;

    // 0x1409847af: xor r10, rdx
    r10 = t153;

    // 0x1409847b2: imul r10, rdx
    r10 = t154;

    // 0x1409847b6: mov rcx, r10
    rcx = v4793;

    // 0x1409847b9: shr rcx, 0x3c
    rcx = t155;

    // 0x1409847bd: mov rax, r10
    rax = v4793;

    // 0x1409847c0: shr rax, 0x20
    rax = t156;

    // 0x1409847c4: shr rax, cl
    rax = t157;

    // 0x1409847d1: mov rbx, r8
    rbx = v3437;

    // 0x1409847d4: xor rbx, r11
    rbx = t158;

    // 0x1409847d7: imul rbx, r11
    rbx = t159;

    // 0x1409847db: mov rcx, rbx
    rcx = v4833;

    // 0x1409847de: shr rcx, 0x3c
    rcx = t160;

    // 0x1409847e2: mov r14, rbx
    r14 = v4833;

    // 0x1409847e5: shr r14, 0x20
    r14 = t161;

    // 0x1409847e9: shr r14, cl
    r14 = t162;

    // 0x1409847ec: xor rax, r10
    rax = t163;

    // 0x1409847ef: imul rax, rdx
    rax = t164;

    // 0x1409847f3: xor r14, rbx
    r14 = t165;

    // 0x1409847f6: imul r14, r11
    r14 = t166;

    // 0x1409847fa: xor r14, rax
    r14 = t167;

    // 0x140984807: xor r11, r14
    r11 = t168;

    // 0x140984814: mov r10, r8
    r10 = v3437;

    // 0x140984817: xor r10, rdx
    r10 = t169;

    // 0x14098481a: imul r10, rdx
    r10 = t170;

    // 0x14098481e: mov rcx, r10
    rcx = v4911;

    // 0x140984821: shr rcx, 0x3c
    rcx = t171;

    // 0x140984825: mov rbx, r10
    rbx = v4911;

    // 0x140984828: shr rbx, 0x20
    rbx = t172;

    // 0x14098482c: shr rbx, cl
    rbx = t173;

    // 0x14098482f: xor rbx, r10
    rbx = t174;

    // 0x140984832: imul rbx, rdx
    rbx = t175;

    // 0x140984836: xor rbx, rax
    rbx = t176;

    // 0x140984843: xor rcx, rbx
    rcx = t177;

    // 0x140984846: imul rsi, r15
    rsi = t178;

    // 0x140984850: lea rdx, [r9 + rsi]
    rdx = t179;

    // 0x140984854: add rdx, rdi
    rdx = t180;

    // 0x140984861: sub r10, rdx
    r10 = t181;

    // 0x14098486b: imul r10, rbx
    r10 = v4992;

    // 0x14098486f: or rcx, r11
    rcx = t182;

    // 0x140984872: sete bl
    rbx = t183;

    // 0x140984875: and bl, r12b
    rbx = t184;

    // 0x140984882: mov r14, r8
    r14 = v3437;

    // 0x140984885: xor r14, r11
    r14 = t185;

    // 0x140984888: imul r14, r11
    r14 = t186;

    // 0x14098488c: mov rcx, r14
    rcx = v5044;

    // 0x14098488f: shr rcx, 0x3c
    rcx = t187;

    // 0x140984893: mov r12, r14
    r12 = v5044;

    // 0x140984896: shr r12, 0x20
    r12 = t188;

    // 0x14098489a: shr r12, cl
    r12 = t189;

    // 0x14098489d: xor r12, r14
    r12 = t190;

    // 0x1409848a0: imul r12, r11
    r12 = t191;

    // 0x1409848a4: xor r12, rax
    r12 = t192;

    // 0x1409848ba: sete r11b
    r11 = t193;

    // 0x1409848be: movzx ecx, bl
    rcx = t194;

    // 0x1409848c1: and r11d, ecx
    r11 = t195;

    // 0x1409848c4: mov r14, r11
    r14 = v5110;

    // 0x1409848d1: xor r8, r11
    r8 = t196;

    // 0x1409848d4: imul r8, r11
    r8 = t197;

    // 0x1409848d8: mov rcx, r8
    rcx = v5128;

    // 0x1409848db: shr rcx, 0x3c
    rcx = t198;

    // 0x1409848df: mov rbx, r8
    rbx = v5128;

    // 0x1409848e2: shr rbx, 0x20
    rbx = t199;

    // 0x1409848e6: shr rbx, cl
    rbx = t200;

    // 0x1409848e9: xor rbx, r8
    rbx = t201;

    // 0x1409848ec: imul rbx, r11
    rbx = t202;

    // 0x1409848f0: xor rbx, rax
    rbx = t203;

    // 0x1409848f7: mov rax, rbx
    rax = v5168;

    // 0x1409848fa: sub rax, rdi
    rax = t204;

    // 0x1409848fd: sub rax, r9
    rax = t205;

    // 0x140984900: sub rax, rsi
    rax = t206;

    // 0x140984903: sub rax, r10
    rax = t207;

    // 0x140984910: add rcx, rax
    rcx = t208;

    // 0x140984913: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2792;

    // 0x140984917: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x14098491e: add rdx, rax
    rdx = t209;

    // 0x140984921: add rdx, r10
    rdx = t210;

    // 0x14098492e: add rax, rdx
    rax = t211;

    // 0x140984931: imul rcx, r14
    rcx = t212;

    // 0x140984939: add rax, rcx
    rax = t213;

    // 0x140984978: mov rax, qword ptr [rsi + 0x150]
    rax = v2403;

    // 0x14098497f: xor rdx, rax
    rdx = t214;

    // 0x140984982: mov r15, qword ptr [rsi + 8]
    r15 = v2048;

    // 0x140984986: sub r15, rdx
    r15 = t215;

    // 0x140984989: mov rsi, r15
    rsi = v5365;

    // 0x14098498c: imul rsi, qword ptr [rbp - 0x28]
    rsi = t216;

    // 0x140984991: add rdx, rsi
    rdx = t217;

    // 0x140984994: xor rcx, rax
    rcx = t218;

    // 0x140984997: sub rcx, rdx
    rcx = t219;

    // 0x14098499a: imul rcx, qword ptr [rbp - 0x20]
    rcx = v5394;

    // 0x14098499f: add rsi, rcx
    rsi = t220;

    // 0x1409849a2: sub r15, rsi
    r15 = t221;

    // 0x1409849a5: sub rax, rdx
    rax = t222;

    // 0x1409849a8: lea rdi, [rdx + rcx]
    rdi = t223;

    // 0x1409849ac: sub rax, rcx
    rax = t224;

    // 0x1409849af: mov rcx, qword ptr [rbp - 8]
    rcx = v4665;

    // 0x1409849b3: or rcx, qword ptr [rbp - 0x10]
    rcx = t225;

    // 0x1409849bb: or rcx, qword ptr [rbp - 0x18]
    rcx = t226;

    // 0x1409849bf: imul rcx, r15
    rcx = t227;

    // 0x1409849c3: add rdi, rcx
    rdi = t228;

    // 0x1409849c6: sub rax, rcx
    rax = t229;

    // 0x1409849c9: sub r15, rcx
    r15 = t230;

    // 0x1409849cc: imul rax, qword ptr [rbp - 0x48]
    rax = v5479;

    // 0x1409849d1: add rdi, rax
    rdi = t231;

    // 0x1409849d4: sub r15, rax
    r15 = t232;

    // 0x1409849d7: imul r15, r14
    r15 = t233;

    // 0x1409849e5: mov r8, qword ptr [rbp - 0x88]
    r8 = v3098;

    // 0x1409849ec: mov rax, r8
    rax = v5521;

    // 0x1409849f2: mov rsi, rax
    rsi = v5525;

    // 0x1409849f5: mov r9, rdx
    r9 = v5526;

    // 0x1409849f8: add r15, rdi
    r15 = t234;

    // 0x140984a09: mov rax, qword ptr [rbp - 0x90]
    rax = v3150;

    // 0x140984a13: mov rdi, rax
    rdi = v5550;

    // 0x140984a16: mov rax, rdx
    rax = v5551;

    // 0x140984a1c: add rdi, rsi
    rdi = v5530;

    // 0x140984a4c: mov r10, rdi
    r10 = v5567;

    // 0x140984a53: mov rdx, rdi
    rdx = v5567;

    // 0x140984a9a: mov rax, rdi
    rax = v5567;

    // 0x140984ad4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2792;

    // 0x140984ad8: mov r12, qword ptr [rcx + 0x30]
    r12 = v2050;

    // 0x140984ae6: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3030;

    // 0x140984aea: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3418;

    // 0x140984b29: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2887;

    // 0x140984b2d: mov rdi, rcx
    rdi = v5966;

    // 0x140984b33: mov r10, rcx
    r10 = v5966;

    // 0x140984b4b: mov r11, rdi
    r11 = v5997;

    // 0x140984b52: add r11, rdx
    r11 = v5993;

    // 0x140984b5c: mov r13, rax
    r13 = v6018;

    // 0x140984b63: add r13, r11
    r13 = v6010;

    // 0x140984b73: add rbx, rbx
    rbx = v6041;

    // 0x140984b80: add r8, r13
    r8 = v6056;

    // 0x140984b83: mov r9, r8
    r9 = v6058;

    // 0x140984b86: sub r8, rbx
    r8 = v6058;

    // 0x140984ba2: mov r10, rcx
    r10 = v5966;

    // 0x140984bb8: sub r12, rsi
    r12 = t235;

    // 0x140984bbb: mov r10, r12
    r10 = v6150;

    // 0x140984bbe: imul r10, qword ptr [rbp - 0x28]
    r10 = t236;

    // 0x140984bc3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4224;

    // 0x140984bc7: or rcx, qword ptr [rbp - 0x20]
    rcx = t237;

    // 0x140984bcb: mov rbx, r11
    rbx = v6010;

    // 0x140984bde: mov r14, r13
    r14 = v6031;

    // 0x140984bf1: mov r13, r11
    r13 = v6184;

    // 0x140984c34: mov rax, qword ptr [rbp - 0x40]
    rax = v2792;

    // 0x140984c38: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5286;

    // 0x140984c54: lea rdx, [r10 + rsi]
    rdx = t238;

    // 0x140984c58: sub r13, r10
    r13 = t239;

    // 0x140984c5b: sub r12, r10
    r12 = t240;

    // 0x140984c5e: imul r13, rcx
    r13 = t241;

    // 0x140984c62: add rdx, r13
    rdx = t242;

    // 0x140984c65: sub r12, r13
    r12 = t243;

    // 0x140984c72: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5232;

    // 0x140984c79: add r13, qword ptr [rbp - 0xa0]
    r13 = t244;

    // 0x140984c80: mov r9, qword ptr [rbp - 0x18]
    r9 = v4224;

    // 0x140984c84: imul r13, r9
    r13 = t245;

    // 0x140984c99: sub rbx, r13
    rbx = t246;

    // 0x140984ca6: add r8, rbx
    r8 = t247;

    // 0x140984ca9: mov r14, qword ptr [rbp - 0x10]
    r14 = v4555;

    // 0x140984cad: imul r8, r14
    r8 = v6480;

    // 0x140984cb5: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5117;

    // 0x140984cb9: or r14, rsi
    r14 = t248;

    // 0x140984cbc: or r14, qword ptr [rbp - 8]
    r14 = t249;

    // 0x140984cc0: imul r12, r14
    r12 = t250;

    // 0x140984cc4: add r12, rdx
    r12 = t251;

    // 0x140984cc7: mov r10, rax
    r10 = v6329;

    // 0x140984cd8: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2794;

    // 0x140984d08: imul rcx, rdi
    rcx = t252;

    // 0x140984d0c: mov rax, qword ptr [rbp - 0xb8]
    rax = v3722;

    // 0x140984d13: sub rax, rcx
    rax = t253;

    // 0x140984d16: imul rax, r14
    rax = t254;

    // 0x140984d1a: add rcx, r15
    rcx = t255;

    // 0x140984d1d: add rcx, rax
    rcx = t256;

    // 0x140984d24: mov r15, r10
    r15 = v6529;

    // 0x140984d31: mov r10, qword ptr [rbp - 0x70]
    r10 = v5442;

    // 0x140984d35: and eax, r10d
    rax = t257;

    // 0x140984d38: and eax, 1
    rax = t258;

    // 0x140984d3b: or eax, esi
    rax = t259;

    // 0x140984d47: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2824;

    // 0x140984d52: imul rcx, rax
    rcx = t260;

    // 0x140984d56: add rcx, rdx
    rcx = t261;

    // 0x140984d60: mov rdx, r15
    rdx = v6637;

    // 0x140984d6d: imul rcx, qword ptr [rbp - 0x28]
    rcx = t262;

    // 0x140984d7c: add r11, rcx
    r11 = t263;

    // 0x140984d7f: imul r11, qword ptr [rbp - 0x20]
    r11 = v6719;

    // 0x140984d84: sub rcx, r11
    rcx = t264;

    // 0x140984d91: add rsi, rcx
    rsi = t265;

    // 0x140984d94: imul rsi, r9
    rsi = t266;

    // 0x140984d98: sub rcx, rsi
    rcx = t267;

    // 0x140984da5: add rax, rcx
    rax = t268;

    // 0x140984da8: mov r9, r10
    r9 = v6652;

    // 0x140984dab: imul rax, r10
    rax = t269;

    // 0x140984db3: mov rax, qword ptr [rbp - 0x60]
    rax = v2887;

    // 0x140984dc9: mov r12, r15
    r12 = v6796;

    // 0x140984dcc: sub r12, rax
    r12 = v6800;

    // 0x140984dcf: add r12, qword ptr [rbp - 0xe0]
    r12 = v3337;

    // 0x140984de4: add r9, rax
    r9 = v6788;

    // 0x140984deb: add rax, r15
    rax = v6796;

    // 0x140984dee: mov r15, qword ptr [rbp - 0x48]
    r15 = v5000;

    // 0x140984df2: imul r12, r15
    r12 = v6810;

    // 0x140984df6: add r9, r12
    r9 = v6846;

    // 0x140984dfc: mov r12, qword ptr [rbp - 0x50]
    r12 = v5117;

    // 0x140984e00: imul rax, r12
    rax = t270;

    // 0x140984e04: add rax, r9
    rax = t271;

    // 0x140984e18: mov r9, qword ptr [rbp - 0x28]
    r9 = v3888;

    // 0x140984e1c: imul rax, r9
    rax = t272;

    // 0x140984e20: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3741;

    // 0x140984e27: imul r9, r10
    r9 = t273;

    // 0x140984e2b: sub rdi, r9
    rdi = t274;

    // 0x140984e2e: imul rdi, qword ptr [rbp - 0x20]
    rdi = v6905;

    // 0x140984e33: or r14, qword ptr [rbp - 0x18]
    r14 = t275;

    // 0x140984e37: sub r10, r9
    r10 = t276;

    // 0x140984e3a: sub r10, rdi
    r10 = t277;

    // 0x140984e3d: imul r10, r14
    r10 = t278;

    // 0x140984e41: add r9, qword ptr [rbp - 0x10]
    r9 = t279;

    // 0x140984e45: add r9, rdi
    r9 = t280;

    // 0x140984e48: add r9, r10
    r9 = t281;

    // 0x140984e52: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4736;

    // 0x140984e59: add rdi, rbx
    rdi = t282;

    // 0x140984e5c: sub rdi, r8
    rdi = t283;

    // 0x140984e5f: mov r9, rdi
    r9 = v6989;

    // 0x140984e6c: add rdi, r9
    rdi = t284;

    // 0x140984e6f: imul rdi, qword ptr [rbp - 8]
    rdi = t285;

    // 0x140984e74: add rbx, qword ptr [rbp - 0x80]
    rbx = t286;

    // 0x140984e78: sub rbx, r8
    rbx = t287;

    // 0x140984e7b: sub rbx, rdi
    rbx = t288;

    // 0x140984e88: add r9, rbx
    r9 = t289;

    // 0x140984e8b: add r8, r13
    r8 = t290;

    // 0x140984e8e: add r8, rdi
    r8 = t291;

    // 0x140984e9b: add rdi, r8
    rdi = t292;

    // 0x140984e9e: imul r9, r12
    r9 = t293;

    // 0x140984ea2: mov r8, r12
    r8 = v6866;

    // 0x140984ea5: add rdi, r9
    rdi = t294;

    // 0x140984eaf: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6451;

    // 0x140984eb3: add rdi, qword ptr [rbp - 0xd8]
    rdi = t295;

    // 0x140984ec1: mov r12, rdx
    r12 = v6709;

    // 0x140984ec4: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6773;

    // 0x140984ec8: sub rcx, rdx
    rcx = t296;

    // 0x140984ed5: add rdi, rcx
    rdi = t297;

    // 0x140984ed8: imul rdi, r15
    rdi = v7133;

    // 0x140984edc: sub rcx, rdi
    rcx = t298;

    // 0x140984ee9: add rcx, r9
    rcx = t299;

    // 0x140984eec: imul rcx, r8
    rcx = t300;

    // 0x140984ef0: add rax, qword ptr [rbp - 0xe8]
    rax = t301;

    // 0x140984ef7: add rax, r11
    rax = t302;

    // 0x140984efa: add rax, rsi
    rax = t303;

    // 0x140984efd: add rax, rdx
    rax = t304;

    // 0x140984f00: add rax, rdi
    rax = t305;

    // 0x140984f03: add rax, rcx
    rax = t306;

    // 0x140984f10: add rcx, rax
    rcx = t307;

    // 0x140984f13: add rcx, qword ptr [rbp - 0x58]
    rcx = t308;

    // 0x140984f1e: pop rbp
    rbp = v2057;

    // 0x14043c224: mov rsp, r12
    rsp = v7119;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5534;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6521;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6618;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6872;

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
    rdx = v6960;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043c234: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t309;
    *(uint8_t*)0x7fff001fee4e = t310;
    *(uint8_t*)0x7fff001fee4d = t311;
    *(uint8_t*)0x7fff001fee4c = t312;
    *(uint8_t*)0x7fff001fee4b = t313;
    *(uint8_t*)0x7fff001fee4a = t314;
    *(uint8_t*)0x7fff001fee49 = t315;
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
    *(uint8_t*)0x7fff001fee77 = t316;
    *(uint8_t*)0x7fff001fee76 = t317;
    *(uint8_t*)0x7fff001fee75 = t318;
    *(uint8_t*)0x7fff001fee74 = t319;
    *(uint8_t*)0x7fff001fee73 = t320;
    *(uint8_t*)0x7fff001fee72 = t321;
    *(uint8_t*)0x7fff001fee71 = t322;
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
    *(uint8_t*)0x7fff001fee97 = t323;
    *(uint8_t*)0x7fff001fee96 = t324;
    *(uint8_t*)0x7fff001fee95 = t325;
    *(uint8_t*)0x7fff001fee94 = t326;
    *(uint8_t*)0x7fff001fee93 = t327;
    *(uint8_t*)0x7fff001fee92 = t328;
    *(uint8_t*)0x7fff001fee91 = t329;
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
    *(uint8_t*)0x7fff001feecf = t330;
    *(uint8_t*)0x7fff001feece = t331;
    *(uint8_t*)0x7fff001feecd = t332;
    *(uint8_t*)0x7fff001feecc = t333;
    *(uint8_t*)0x7fff001feecb = t334;
    *(uint8_t*)0x7fff001feeca = t335;
    *(uint8_t*)0x7fff001feec9 = t336;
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
    *(uint8_t*)0x7fff001fee27 = t337;
    *(uint8_t*)0x7fff001fee26 = t338;
    *(uint8_t*)0x7fff001fee25 = t339;
    *(uint8_t*)0x7fff001fee24 = t340;
    *(uint8_t*)0x7fff001fee23 = t341;
    *(uint8_t*)0x7fff001fee22 = t342;
    *(uint8_t*)0x7fff001fee21 = t343;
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
    *(uint8_t*)0x7fff001fef2f = t344;
    *(uint8_t*)0x7fff001fef2e = t345;
    *(uint8_t*)0x7fff001fef2d = t346;
    *(uint8_t*)0x7fff001fef2c = t347;
    *(uint8_t*)0x7fff001fef2b = t348;
    *(uint8_t*)0x7fff001fef2a = t349;
    *(uint8_t*)0x7fff001fef29 = t350;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t351;
    *(uint8_t*)0x7fff001fef3e = t352;
    *(uint8_t*)0x7fff001fef3d = t353;
    *(uint8_t*)0x7fff001fef3c = t354;
    *(uint8_t*)0x7fff001fef3b = t355;
    *(uint8_t*)0x7fff001fef3a = t356;
    *(uint8_t*)0x7fff001fef39 = t357;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t358;
    *(uint8_t*)0x7fff001fef46 = t359;
    *(uint8_t*)0x7fff001fef45 = t360;
    *(uint8_t*)0x7fff001fef44 = t361;
    *(uint8_t*)0x7fff001fef43 = t362;
    *(uint8_t*)0x7fff001fef42 = t363;
    *(uint8_t*)0x7fff001fef41 = t364;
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
    *(uint8_t*)0x7fff001fef67 = t365;
    *(uint8_t*)0x7fff001fef66 = t366;
    *(uint8_t*)0x7fff001fef65 = t367;
    *(uint8_t*)0x7fff001fef64 = t368;
    *(uint8_t*)0x7fff001fef63 = t369;
    *(uint8_t*)0x7fff001fef62 = t370;
    *(uint8_t*)0x7fff001fef61 = t371;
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
    *(uint8_t*)0x7fff001fef97 = t372;
    *(uint8_t*)0x7fff001fef96 = t373;
    *(uint8_t*)0x7fff001fef95 = t374;
    *(uint8_t*)0x7fff001fef94 = t375;
    *(uint8_t*)0x7fff001fef93 = t376;
    *(uint8_t*)0x7fff001fef92 = t377;
    *(uint8_t*)0x7fff001fef91 = t378;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t379;
    *(uint8_t*)0x7fff001fef9e = t380;
    *(uint8_t*)0x7fff001fef9d = t381;
    *(uint8_t*)0x7fff001fef9c = t382;
    *(uint8_t*)0x7fff001fef9b = t383;
    *(uint8_t*)0x7fff001fef9a = t384;
    *(uint8_t*)0x7fff001fef99 = t385;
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
    *(uint8_t*)0x7fff001fefb7 = t386;
    *(uint8_t*)0x7fff001fefb6 = t387;
    *(uint8_t*)0x7fff001fefb5 = t388;
    *(uint8_t*)0x7fff001fefb4 = t389;
    *(uint8_t*)0x7fff001fefb3 = t390;
    *(uint8_t*)0x7fff001fefb2 = t391;
    *(uint8_t*)0x7fff001fefb1 = t392;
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

    // 0x1404040ca: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1422ef138: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1422ef149: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1409840ff: push rbp
    *(uint8_t*)0x7fff001fee37 = t365;
    *(uint8_t*)0x7fff001fee36 = t366;
    *(uint8_t*)0x7fff001fee35 = t367;
    *(uint8_t*)0x7fff001fee34 = t368;
    *(uint8_t*)0x7fff001fee33 = t369;
    *(uint8_t*)0x7fff001fee32 = t370;
    *(uint8_t*)0x7fff001fee31 = t371;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14098412f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x951e09c81f1361dc;

    // 0x14098416b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x3c44d5327c3d45bc;

    // 0x140984172: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2874;

    // 0x1409841a9: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x35fae3abad05f91;

    // 0x1409841bd: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x35fae3abad05f92;

    // 0x1409841ee: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v2824;

    // 0x1409841fb: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3030;

    // 0x14098422c: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2887;

    // 0x140984234: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3098;

    // 0x14098426a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3150;

    // 0x1409842d0: cmp r10, r11
    *(bytes<0>*)<sym> = v3262;

    // 0x1409842d9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409842eb: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0xb4;
    *(uint8_t*)0x7fff001fed56 = 0x73;
    *(uint8_t*)0x7fff001fed55 = 0xee;
    *(uint8_t*)0x7fff001fed54 = 0x7a;
    *(uint8_t*)0x7fff001fed53 = 0xc7;
    *(uint8_t*)0x7fff001fed52 = 0xc8;
    *(uint8_t*)0x7fff001fed51 = 0xba;
    *(uint64_t*)0x7fff001fed50 = v3337;

    // 0x1409842f9: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3355;

    // 0x14098432d: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xb4;
    *(uint8_t*)0x7fff001fed8e = 0x73;
    *(uint8_t*)0x7fff001fed8d = 0xee;
    *(uint8_t*)0x7fff001fed8c = 0x7a;
    *(uint8_t*)0x7fff001fed8b = 0xc7;
    *(uint8_t*)0x7fff001fed8a = 0xc8;
    *(uint8_t*)0x7fff001fed89 = 0xba;
    *(uint64_t*)0x7fff001fed88 = v3418;

    // 0x140984418: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0xe9;
    *(uint8_t*)0x7fff001fed86 = 0x8;
    *(uint8_t*)0x7fff001fed85 = 0x3c;
    *(uint8_t*)0x7fff001fed84 = 0x7f;
    *(uint8_t*)0x7fff001fed83 = 0xdf;
    *(uint8_t*)0x7fff001fed82 = 0x47;
    *(uint8_t*)0x7fff001fed81 = 0xf8;
    *(uint64_t*)0x7fff001fed80 = v3679;

    // 0x140984423: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0xe9;
    *(uint8_t*)0x7fff001fed76 = 0x8;
    *(uint8_t*)0x7fff001fed75 = 0xbc;
    *(uint8_t*)0x7fff001fed74 = 0x7e;
    *(uint8_t*)0x7fff001fed73 = 0xdf;
    *(uint8_t*)0x7fff001fed72 = 0x67;
    *(uint8_t*)0x7fff001fed71 = 0xe8;
    *(uint64_t*)0x7fff001fed70 = v3697;

    // 0x14098443e: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x61;
    *(uint8_t*)0x7fff001fed7e = 0x9;
    *(uint8_t*)0x7fff001fed7d = 0x94;
    *(uint8_t*)0x7fff001fed7c = 0x9;
    *(uint8_t*)0x7fff001fed7b = 0xc6;
    *(uint8_t*)0x7fff001fed7a = 0x8c;
    *(uint8_t*)0x7fff001fed79 = 0x9e;
    *(uint64_t*)0x7fff001fed78 = v3722;

    // 0x14098444c: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x140984450: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t393;
    *(uint8_t*)0x7fff001fed66 = t394;
    *(uint8_t*)0x7fff001fed65 = t395;
    *(uint8_t*)0x7fff001fed64 = t396;
    *(uint8_t*)0x7fff001fed63 = t397;
    *(uint8_t*)0x7fff001fed62 = t398;
    *(uint8_t*)0x7fff001fed61 = t399;
    *(uint64_t*)0x7fff001fed60 = v3741;

    // 0x14098445a: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = t400;
    *(uint8_t*)0x7fff001fed5e = t401;
    *(uint8_t*)0x7fff001fed5d = t402;
    *(uint8_t*)0x7fff001fed5c = t403;
    *(uint8_t*)0x7fff001fed5b = t404;
    *(uint8_t*)0x7fff001fed5a = t405;
    *(uint8_t*)0x7fff001fed59 = t406;
    *(uint64_t*)0x7fff001fed58 = v3771;

    // 0x1409844af: cmp r11, rax
    *(bytes<0>*)<sym> = t407;

    // 0x1409844bb: and esi, ebx
    *(bytes<0>*)<sym> = t408;

    // 0x1409844bd: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t409;
    *(uint8_t*)0x7fff001fee0e = t410;
    *(uint8_t*)0x7fff001fee0d = t411;
    *(uint8_t*)0x7fff001fee0c = t412;
    *(uint8_t*)0x7fff001fee0b = t413;
    *(uint8_t*)0x7fff001fee0a = t414;
    *(uint8_t*)0x7fff001fee09 = t415;
    *(uint64_t*)0x7fff001fee08 = v3888;

    // 0x140984576: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4099;

    // 0x1409845cd: cmp r15, rcx
    *(bytes<0>*)<sym> = t416;

    // 0x1409845da: movzx ecx, r9b
    *(bytes<0>*)<sym> = t417;
    *(bytes<0>*)<sym> = t418;

    // 0x1409845de: and r10d, ecx
    *(bytes<0>*)<sym> = t419;

    // 0x1409845e1: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t420;
    *(uint8_t*)0x7fff001fee1e = t421;
    *(uint8_t*)0x7fff001fee1d = t422;
    *(uint8_t*)0x7fff001fee1c = t423;
    *(uint8_t*)0x7fff001fee1b = t424;
    *(uint8_t*)0x7fff001fee1a = t425;
    *(uint8_t*)0x7fff001fee19 = t426;
    *(uint64_t*)0x7fff001fee18 = v4224;

    // 0x140984611: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t427;
    *(uint8_t*)0x7fff001fed96 = t428;
    *(uint8_t*)0x7fff001fed95 = t429;
    *(uint8_t*)0x7fff001fed94 = t430;
    *(uint8_t*)0x7fff001fed93 = t431;
    *(uint8_t*)0x7fff001fed92 = t432;
    *(uint8_t*)0x7fff001fed91 = t433;
    *(uint64_t*)0x7fff001fed90 = v4291;

    // 0x1409846f4: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v4555;

    // 0x14098473e: cmp r11, rcx
    *(bytes<0>*)<sym> = t434;

    // 0x14098474a: movzx ecx, dl
    *(bytes<0>*)<sym> = t435;
    *(bytes<0>*)<sym> = t436;

    // 0x14098474d: and esi, ecx
    *(bytes<0>*)<sym> = t437;

    // 0x140984752: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t438;
    *(uint8_t*)0x7fff001fee2e = t439;
    *(uint8_t*)0x7fff001fee2d = t440;
    *(uint8_t*)0x7fff001fee2c = t441;
    *(uint8_t*)0x7fff001fee2b = t442;
    *(uint8_t*)0x7fff001fee2a = t443;
    *(uint8_t*)0x7fff001fee29 = t444;
    *(uint64_t*)0x7fff001fee28 = v4665;

    // 0x140984785: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t445;
    *(uint8_t*)0x7fff001fed9e = t446;
    *(uint8_t*)0x7fff001fed9d = t447;
    *(uint8_t*)0x7fff001fed9c = t448;
    *(uint8_t*)0x7fff001fed9b = t449;
    *(uint8_t*)0x7fff001fed9a = t450;
    *(uint8_t*)0x7fff001fed99 = t451;
    *(uint64_t*)0x7fff001fed98 = v4736;

    // 0x140984867: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5000;

    // 0x1409848b1: cmp r12, rcx
    *(bytes<0>*)<sym> = t452;

    // 0x1409848be: movzx ecx, bl
    *(bytes<0>*)<sym> = t453;
    *(bytes<0>*)<sym> = t454;

    // 0x1409848c1: and r11d, ecx
    *(bytes<0>*)<sym> = t455;

    // 0x1409848f3: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t456;
    *(uint8_t*)0x7fff001fedb6 = t457;
    *(uint8_t*)0x7fff001fedb5 = t458;
    *(uint8_t*)0x7fff001fedb4 = t459;
    *(uint8_t*)0x7fff001fedb3 = t460;
    *(uint8_t*)0x7fff001fedb2 = t461;
    *(uint8_t*)0x7fff001fedb1 = t462;
    *(uint64_t*)0x7fff001fedb0 = v5168;

    // 0x14098491a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x2f;
    *(uint8_t*)0x7fff001fedce = 0x17;
    *(uint8_t*)0x7fff001fedcd = 0x66;
    *(uint8_t*)0x7fff001fedcc = 0x2f;
    *(uint8_t*)0x7fff001fedcb = 0x46;
    *(uint8_t*)0x7fff001fedca = 0x27;
    *(uint8_t*)0x7fff001fedc9 = 0x6d;
    *(uint64_t*)0x7fff001fedc8 = v5232;

    // 0x140984935: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t463;
    *(uint8_t*)0x7fff001fede6 = t464;
    *(uint8_t*)0x7fff001fede5 = t465;
    *(uint8_t*)0x7fff001fede4 = t466;
    *(uint8_t*)0x7fff001fede3 = t467;
    *(uint8_t*)0x7fff001fede2 = t468;
    *(uint8_t*)0x7fff001fede1 = t469;
    *(uint64_t*)0x7fff001fede0 = v5117;

    // 0x14098493c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t470;
    *(uint8_t*)0x7fff001fedde = t471;
    *(uint8_t*)0x7fff001feddd = t472;
    *(uint8_t*)0x7fff001feddc = t473;
    *(uint8_t*)0x7fff001feddb = t474;
    *(uint8_t*)0x7fff001fedda = t475;
    *(uint8_t*)0x7fff001fedd9 = t476;
    *(uint64_t*)0x7fff001fedd8 = v5286;

    // 0x14098494a: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0xe0;
    *(uint8_t*)0x7fff001fedbe = 0xf3;
    *(uint8_t*)0x7fff001fedbd = 0x48;
    *(uint8_t*)0x7fff001fedbc = 0x55;
    *(uint8_t*)0x7fff001fedbb = 0xa3;
    *(uint8_t*)0x7fff001fedba = 0x46;
    *(uint8_t*)0x7fff001fedb9 = 0xb8;
    *(uint64_t*)0x7fff001fedb8 = v2794;

    // 0x1409849b7: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t477;
    *(uint8_t*)0x7fff001fedc6 = t478;
    *(uint8_t*)0x7fff001fedc5 = t479;
    *(uint8_t*)0x7fff001fedc4 = t480;
    *(uint8_t*)0x7fff001fedc3 = t481;
    *(uint8_t*)0x7fff001fedc2 = t482;
    *(uint8_t*)0x7fff001fedc1 = t483;
    *(uint64_t*)0x7fff001fedc0 = v5442;

    // 0x140984a63: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140984a6d: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140984ab4: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140984abc: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140984ace: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140984af1: mov qword ptr [rsi + rcx], r11
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v5866;

    // 0x140984bfa: cmp rdx, rbx
    *(bytes<0>*)<sym> = v5993;

    // 0x140984c00: cmp r11, rbx
    *(bytes<0>*)<sym> = v6184;

    // 0x140984c1b: cmp r9, r14
    *(bytes<0>*)<sym> = v6202;

    // 0x140984c2e: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140984c3c: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = t484;
    *(uint8_t*)0x7fff001fee46 = t485;
    *(uint8_t*)0x7fff001fee45 = t486;
    *(uint8_t*)0x7fff001fee44 = t487;
    *(uint8_t*)0x7fff001fee43 = t488;
    *(uint8_t*)0x7fff001fee42 = t489;
    *(uint8_t*)0x7fff001fee41 = t490;
    *(uint64_t*)0x7fff001fee40 = v6331;

    // 0x140984c3f: mov qword ptr [rax + 8], r15
    *(uint8_t*)0x7fff001fee4f = t491;
    *(uint8_t*)0x7fff001fee4e = t492;
    *(uint8_t*)0x7fff001fee4d = t493;
    *(uint8_t*)0x7fff001fee4c = t494;
    *(uint8_t*)0x7fff001fee4b = t495;
    *(uint8_t*)0x7fff001fee4a = t496;
    *(uint8_t*)0x7fff001fee49 = t497;
    *(uint64_t*)0x7fff001fee48 = v5534;

    // 0x140984c95: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x68;
    *(uint8_t*)0x7fff001fee06 = 0x47;
    *(uint8_t*)0x7fff001fee05 = 0x15;
    *(uint8_t*)0x7fff001fee04 = 0x52;
    *(uint8_t*)0x7fff001fee03 = 0x53;
    *(uint8_t*)0x7fff001fee02 = 0x29;
    *(uint8_t*)0x7fff001fee01 = 0xaf;
    *(uint64_t*)0x7fff001fee00 = v6451;

    // 0x140984cca: mov qword ptr [rax + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t498;
    *(uint8_t*)0x7fff001fee76 = t499;
    *(uint8_t*)0x7fff001fee75 = t500;
    *(uint8_t*)0x7fff001fee74 = t501;
    *(uint8_t*)0x7fff001fee73 = t502;
    *(uint8_t*)0x7fff001fee72 = t503;
    *(uint8_t*)0x7fff001fee71 = t504;
    *(uint64_t*)0x7fff001fee70 = v6521;

    // 0x140984d04: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x9e;
    *(uint8_t*)0x7fff001fee26 = 0xf6;
    *(uint8_t*)0x7fff001fee25 = 0xcb;
    *(uint8_t*)0x7fff001fee24 = 0xf6;
    *(uint8_t*)0x7fff001fee23 = 0x39;
    *(uint8_t*)0x7fff001fee22 = 0x73;
    *(uint8_t*)0x7fff001fee21 = 0x65;
    *(uint64_t*)0x7fff001fee20 = v6573;

    // 0x140984d20: mov qword ptr [r10 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t505;
    *(uint8_t*)0x7fff001fee8e = t506;
    *(uint8_t*)0x7fff001fee8d = t507;
    *(uint8_t*)0x7fff001fee8c = t508;
    *(uint8_t*)0x7fff001fee8b = t509;
    *(uint8_t*)0x7fff001fee8a = t510;
    *(uint8_t*)0x7fff001fee89 = t511;
    *(uint64_t*)0x7fff001fee88 = v6618;

    // 0x140984d35: and eax, r10d
    *(bytes<0>*)<sym> = t512;

    // 0x140984d38: and eax, 1
    *(bytes<0>*)<sym> = t513;

    // 0x140984d3b: or eax, esi
    *(bytes<0>*)<sym> = t514;

    // 0x140984d59: mov qword ptr [r15 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t515;
    *(uint8_t*)0x7fff001feeee = t516;
    *(uint8_t*)0x7fff001feeed = t517;
    *(uint8_t*)0x7fff001feeec = t518;
    *(uint8_t*)0x7fff001feeeb = t519;
    *(uint8_t*)0x7fff001feeea = t520;
    *(uint8_t*)0x7fff001feee9 = t521;
    *(uint64_t*)0x7fff001feee8 = v6690;

    // 0x140984daf: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t522;
    *(uint8_t*)0x7fff001fedfe = t523;
    *(uint8_t*)0x7fff001fedfd = t524;
    *(uint8_t*)0x7fff001fedfc = t525;
    *(uint8_t*)0x7fff001fedfb = t526;
    *(uint8_t*)0x7fff001fedfa = t527;
    *(uint8_t*)0x7fff001fedf9 = t528;
    *(uint64_t*)0x7fff001fedf8 = v6773;

    // 0x140984e07: mov qword ptr [rdx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t529;
    *(uint8_t*)0x7fff001fef36 = t530;
    *(uint8_t*)0x7fff001fef35 = t531;
    *(uint8_t*)0x7fff001fef34 = t532;
    *(uint8_t*)0x7fff001fef33 = t533;
    *(uint8_t*)0x7fff001fef32 = t534;
    *(uint8_t*)0x7fff001fef31 = t535;
    *(uint64_t*)0x7fff001fef30 = v6872;

    // 0x140984e4b: mov qword ptr [rdx + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t536;
    *(uint8_t*)0x7fff001fefb6 = t537;
    *(uint8_t*)0x7fff001fefb5 = t538;
    *(uint8_t*)0x7fff001fefb4 = t539;
    *(uint8_t*)0x7fff001fefb3 = t540;
    *(uint8_t*)0x7fff001fefb2 = t541;
    *(uint8_t*)0x7fff001fefb1 = t542;
    *(uint64_t*)0x7fff001fefb0 = v6960;

    // 0x140984ea8: mov qword ptr [rdx + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t543;
    *(uint8_t*)0x7fff001fefde = t544;
    *(uint8_t*)0x7fff001fefdd = t545;
    *(uint8_t*)0x7fff001fefdc = t546;
    *(uint8_t*)0x7fff001fefdb = t547;
    *(uint8_t*)0x7fff001fefda = t548;
    *(uint8_t*)0x7fff001fefd9 = t549;
    *(uint64_t*)0x7fff001fefd8 = v7079;

    // 0x140984eba: mov qword ptr [rdx + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = t550;
    *(uint8_t*)0x7fff001fefe6 = t551;
    *(uint8_t*)0x7fff001fefe5 = t552;
    *(uint8_t*)0x7fff001fefe4 = t553;
    *(uint8_t*)0x7fff001fefe3 = t554;
    *(uint8_t*)0x7fff001fefe2 = t555;
    *(uint8_t*)0x7fff001fefe1 = t556;
    *(uint64_t*)0x7fff001fefe0 = v7100;

    // 0x14043c227: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xc2;
    *(uint64_t*)0x7fff001fee38 = 0x14043c22c;

    // 0x14043c234: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xc2;
    *(uint64_t*)0x7fff001feff8 = 0x14043c238;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t557;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t557;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t558;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t558;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t559;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t559;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t560;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t560;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t561;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t561;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t562;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t562;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t563;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t563;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t564;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t564;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t565;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t565;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t566;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t566;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t567;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t567;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t568;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t568;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t569;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t569;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t570;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t570;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t571;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t571;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t572;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t572;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t573;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t573;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t574;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t574;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t575;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t575;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t576;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t576;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t577;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t577;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t578;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t578;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t579;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t579;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t580;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t580;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t581;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t581;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t582;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t582;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t583;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t583;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t584;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t584;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t585;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t585;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t586;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t586;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t587;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t587;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t588;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t588;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t589;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t589;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t590;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t590;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t591;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t591;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t592;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t592;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t593;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t593;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t594;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t594;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t595;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t595;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t596;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t596;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t597;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t597;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t598;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t598;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t599;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t599;
```
