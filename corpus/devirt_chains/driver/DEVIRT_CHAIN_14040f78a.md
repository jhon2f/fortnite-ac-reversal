# Devirtualized pseudocode — chain driver_14040f78a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040f78a` |
| seed | `0x7c821ca6e8ee64f5` |
| insns_emulated | `3348` |
| expected_insns | `788` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe5ed4c0f95735432` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 751 |
| raw mem_writes | 6001 |
| stmts after lifting | 1840 |
| constant-only writes before fold | 806 |
| constant-only writes after fold  | 806 |
| byte-stores coalesced | 95 |
| stmts killed by DCE | 342 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.37 |

## Final register state (meta.final_regs)

```
   rax = 0xe5ed4c0f957340ae
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe5ed4c0f95735434
```

## CSE common sub-expressions

```
    t1 = (v3544 ^ v3542)
    t2 = (v3546 * v3542)
    t3 = (v3557 >> 0x3c)
    t4 = (v3566 >> 0x20)
    t5 = (v3568 >> (zext<64>(extract<7:0>(v3559)) & 0x3f))
    t6 = (v3584 ^ v3582)
    t7 = (v3586 * v3582)
    t8 = (v3597 >> 0x3c)
    t9 = (v3606 >> 0x20)
   t10 = (v3608 >> (zext<64>(extract<7:0>(v3599)) & 0x3f))
   t11 = (v3575 ^ v3553)
   t12 = (v3622 * v3542)
   t13 = (v3615 ^ v3593)
   t14 = (v3633 * v3582)
   t15 = (v3640 ^ v3629)
   t16 = (v3651 + v3644)
   t17 = (v3663 ^ v3661)
   t18 = (v3665 * v3661)
   t19 = (v3676 >> 0x3c)
   t20 = (v3685 >> 0x20)
   t21 = (v3687 >> (zext<64>(extract<7:0>(v3678)) & 0x3f))
   t22 = (v3694 ^ v3672)
   t23 = (v3701 * v3661)
   t24 = (v3708 ^ v3629)
   t25 = (v3719 ^ v3712)
   t26 = (v3730 ^ v3728)
   t27 = (v3743 * v3728)
   t28 = (v3754 >> 0x3c)
   t29 = (v3763 >> 0x20)
   t30 = (v3765 >> (zext<64>(extract<7:0>(v3756)) & 0x3f))
   t31 = (v3772 ^ v3750)
   t32 = (v3779 * v3728)
   t33 = (v3786 ^ v3629)
   t34 = (v3797 ^ v3790)
   t35 = (v3799 | v3721)
   t36 = concat(0x0, ((v3818 == 1) ? 0x1 : 0x0))
   t37 = (v3824 ^ v3822)
   t38 = (v3826 * v3822)
   t39 = (v3837 >> 0x3c)
   t40 = (v3846 >> 0x20)
   t41 = (v3848 >> (zext<64>(extract<7:0>(v3839)) & 0x3f))
   t42 = (v3855 ^ v3833)
   t43 = (v3961 * v3822)
   t44 = (v3968 ^ v3629)
   t45 = concat(0x0, ((v3994 == 1) ? 0x1 : 0x0))
   t46 = (v4000 ^ v3998)
   t47 = (v4002 * v3998)
   t48 = (v4013 >> 0x3c)
   t49 = (v4022 >> 0x20)
   t50 = (v4024 >> (zext<64>(extract<7:0>(v4015)) & 0x3f))
   t51 = zext<?>(v4038)
   t52 = (v4039 * v3653)
   t53 = (v4031 ^ v4009)
   t54 = (v4050 * v3998)
   t55 = (v4063 ^ v4061)
   t56 = (v4065 * v4061)
   t57 = (v4076 >> 0x3c)
   t58 = (v4085 >> 0x20)
   t59 = (v4087 >> (zext<64>(extract<7:0>(v4078)) & 0x3f))
   t60 = (v4094 ^ v4072)
   t61 = (v4101 * v4061)
   t62 = (v4108 ^ v4057)
   t63 = (v4121 ^ v4119)
   t64 = (v4123 * v4119)
   t65 = (v4134 >> 0x3c)
   t66 = (v4143 >> 0x20)
   t67 = (v4145 >> (zext<64>(extract<7:0>(v4136)) & 0x3f))
   t68 = (v4159 ^ v4112)
   t69 = (v4152 ^ v4130)
   t70 = (v4168 * v4119)
   t71 = (v4175 ^ v4057)
   t72 = (v4186 ^ v4179)
   t73 = (v4188 | v4161)
   t74 = (v4204 ^ v4202)
   t75 = (v4206 * v4202)
   t76 = (v4217 >> 0x3c)
   t77 = (v4226 >> 0x20)
   t78 = (v4228 >> (zext<64>(extract<7:0>(v4219)) & 0x3f))
   t79 = (v4235 ^ v4213)
   t80 = (v4242 * v4202)
   t81 = (v4249 ^ v4057)
   t82 = (v4260 ^ v4253)
   t83 = (v4306 - v4046)
   t84 = (v4308 + 0xca95d)
   t85 = (v4262 | v4195)
   t86 = concat(0x0, ((v4340 == 1) ? 0x1 : 0x0))
   t87 = (v3892 ^ v4348)
   t88 = (v4350 * v4348)
   t89 = (v4361 >> 0x3c)
   t90 = (v4370 >> 0x20)
   t91 = (v4372 >> (zext<64>(extract<7:0>(v4363)) & 0x3f))
   t92 = zext<?>(v4388)
   t93 = (v4379 ^ v4357)
   t94 = (v4407 * v4348)
   t95 = (v4414 ^ v4057)
   t96 = (v4324 + v4046)
   t97 = (v4444 - v4436)
   t98 = (v4454 + v4446)
   t99 = (v4456 * v4389)
  t100 = (v4464 + v4436)
  t101 = (v4478 ^ v4476)
  t102 = (v4480 * v4476)
  t103 = (v4491 >> 0x3c)
  t104 = (v4500 >> 0x20)
  t105 = (v4502 >> (zext<64>(extract<7:0>(v4493)) & 0x3f))
  t106 = (v4509 ^ v4487)
  t107 = (v4525 ^ v4523)
  t108 = (v4527 * v4523)
  t109 = (v4538 >> 0x3c)
  t110 = (v4547 >> 0x20)
  t111 = (v4549 >> (zext<64>(extract<7:0>(v4540)) & 0x3f))
  t112 = (v4516 * v4476)
  t113 = (v4556 ^ v4534)
  t114 = (v4567 * v4523)
  t115 = (v4574 ^ v4563)
  t116 = (v4587 ^ v4585)
  t117 = (v4589 * v4585)
  t118 = (v4600 >> 0x3c)
  t119 = (v4609 >> 0x20)
  t120 = (v4611 >> (zext<64>(extract<7:0>(v4602)) & 0x3f))
  t121 = (v4625 ^ v4578)
  t122 = (v4618 ^ v4596)
  t123 = (v4647 * v4585)
  t124 = (v4654 ^ v4563)
  t125 = (v4665 ^ v4658)
  t126 = (v4689 ^ v4687)
  t127 = (v4702 * v4687)
  t128 = (v4713 >> 0x3c)
  t129 = (v4722 >> 0x20)
  t130 = (v4724 >> (zext<64>(extract<7:0>(v4715)) & 0x3f))
  t131 = (v4731 ^ v4709)
  t132 = (v4738 * v4687)
  t133 = (v4745 ^ v4563)
  t134 = (v4756 ^ v4749)
  t135 = (v4789 - v4468)
  t136 = (v4816 | v4634)
  t137 = (v4818 | v4765)
  t138 = concat(0x0, ((v4837 == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v4841)
  t140 = (v4864 ^ v4862)
  t141 = (v4866 * v4862)
  t142 = (v4877 >> 0x3c)
  t143 = (v4886 >> 0x20)
  t144 = (v4888 >> (zext<64>(extract<7:0>(v4879)) & 0x3f))
  t145 = (v4895 ^ v4873)
  t146 = (v4902 * v4862)
  t147 = (v4909 ^ v4563)
  t148 = (v4931 - v4468)
  t149 = (v4933 - v4812)
  t150 = (v4949 + v4941)
  t151 = (v4963 ^ v4959)
  t152 = (v4965 * v4959)
  t153 = (v4976 >> 0x3c)
  t154 = (v4985 >> 0x20)
  t155 = (v4987 >> (zext<64>(extract<7:0>(v4978)) & 0x3f))
  t156 = (v5003 ^ v5001)
  t157 = (v5005 * v5001)
  t158 = (v5016 >> 0x3c)
  t159 = (v5025 >> 0x20)
  t160 = (v5027 >> (zext<64>(extract<7:0>(v5018)) & 0x3f))
  t161 = (v4994 ^ v4972)
  t162 = (v5041 * v4959)
  t163 = (v5034 ^ v5012)
  t164 = (v5052 * v5001)
  t165 = (v5059 ^ v5048)
  t166 = (v5070 ^ v5063)
  t167 = (v5081 ^ v5079)
  t168 = (v5083 * v5079)
  t169 = (v5094 >> 0x3c)
  t170 = (v5103 >> 0x20)
  t171 = (v5105 >> (zext<64>(extract<7:0>(v5096)) & 0x3f))
  t172 = (v5112 ^ v5090)
  t173 = (v5119 * v5079)
  t174 = (v5126 ^ v5048)
  t175 = (v5137 ^ v5130)
  t176 = (v4951 * v4849)
  t177 = (v4812 + v5146)
  t178 = (v5161 + v4468)
  t179 = (v5171 - v5163)
  t180 = (v5139 | v5072)
  t181 = concat(extract<63:8>(v5072), ((v5203 == 1) ? 0x1 : 0x0))
  t182 = concat(extract<63:8>(v5072), (((v5203 == 1) ? 0x1 : 0x0) & 0x1))
  t183 = (v5216 ^ v5214)
  t184 = (v5218 * v5214)
  t185 = (v5229 >> 0x3c)
  t186 = (v5238 >> 0x20)
  t187 = (v5240 >> (zext<64>(extract<7:0>(v5231)) & 0x3f))
  t188 = (v5247 ^ v5225)
  t189 = (v5254 * v5214)
  t190 = (v5261 ^ v5048)
  t191 = concat(0x0, ((v5287 == 1) ? 0x1 : 0x0))
  t192 = (v5293 ^ v5291)
  t193 = (v5295 * v5291)
  t194 = (v5306 >> 0x3c)
  t195 = (v5315 >> 0x20)
  t196 = (v5317 >> (zext<64>(extract<7:0>(v5308)) & 0x3f))
  t197 = zext<?>(v5332)
  t198 = zext<?>(v5335)
  t199 = (v5324 ^ v5302)
  t200 = (v5343 * v5291)
  t201 = (v5350 ^ v5048)
  t202 = (v5354 - v4468)
  t203 = (v5361 - v4812)
  t204 = (v5369 - v5146)
  t205 = (v5377 - v5194)
  t206 = (v5393 + v5385)
  t207 = (v5163 + v3864)
  t208 = (v5403 + v5194)
  t209 = (v5419 + v5411)
  t210 = (v5395 * v5336)
  t211 = (v5421 + v5429)
  t212 = (v5452 | v4667)
  t213 = (v4961 - v5461)
  t214 = (v5471 | v5486)
  t215 = concat(extract<63:8>(v4812), 0x0)
  t216 = zext<?>(v5521)
  t217 = (v5454 | v4627)
  t218 = concat(extract<63:8>(v5529), ((v5534 == 0) ? 0x1 : 0x0))
  t219 = concat(extract<63:8>(v5529), (((v5534 == 0) ? 0x1 : 0x0) & 0x96))
  t220 = zext<?>(v5553)
  t221 = zext<?>(v5556)
  t222 = (v5557 | v5488)
  t223 = (v5564 * v5463)
  t224 = (v5571 + v5461)
  t225 = concat(extract<63:8>(v5529), ((v4340 == 0) ? 0x1 : 0x0))
  t226 = concat(extract<63:8>(v5529), (((v4340 == 0) ? 0x1 : 0x0) & 0x96))
  t227 = (v5610 - v5608)
  t228 = (v5473 | v5631)
  t229 = (v5624 | v5633)
  t230 = zext<?>(v5659)
  t231 = (v5662 | v5660)
  t232 = (v5677 * v5612)
  t233 = (v5684 + v5608)
  t234 = (v5631 | v5620)
  t235 = (v5660 | v5725)
  t236 = (v5743 * v5717)
  t237 = (v5707 - v5750)
  t238 = (v5754 + v3472)
  t239 = (v5762 * v5488)
  t240 = (v5750 + v5698)
  t241 = (v5782 + v5774)
  t242 = (v5784 + v5770)
  t243 = (v5811 - v5813)
  t244 = (v5823 | v4389)
  t245 = (v5825 | v5664)
  t246 = (v5832 * v5815)
  t247 = (v5839 + v5813)
  t248 = zext<?>(v5855)
  t249 = zext<?>(v5858)
  t250 = zext<?>(v5866)
  t251 = zext<?>(v5875)
  t252 = zext<?>(v5880)
  t253 = zext<?>(v5888)
  t254 = zext<?>(v5897)
  t255 = zext<?>(v5900)
  t256 = zext<?>(v5909)
  t257 = (v5917 >> 0x1b)
  t258 = (v5926 >> 0x1a)
  t259 = zext<?>(v5935)
  t260 = concat(0x0, ((v5952 == 1) ? 0x1 : 0x0))
  t261 = concat(0x0, (((~(v5969) & ~(v5973)) == 1) ? 0x1 : 0x0))
  t262 = zext<?>(v5977)
  t263 = zext<?>(v5988)
  t264 = zext<?>(v5999)
  t265 = zext<?>(v6007)
  t266 = zext<?>(v6016)
  t267 = zext<?>(v6025)
  t268 = (v6017 << 0x1b)
  t269 = (v5910 | v6033)
  t270 = (v6047 >> 0x36)
  t271 = (v5853 >> 0x35)
  t272 = zext<?>(v6063)
  t273 = concat(0x0, ((v6083 == 1) ? 0x1 : 0x0))
  t274 = zext<?>(v6087)
  t275 = concat(0x0, ((v6106 == 1) ? 0x1 : 0x0))
  t276 = zext<?>(v6114)
  t277 = zext<?>(v6129)
  t278 = concat(0x0, ((v6135 == 1) ? 0x1 : 0x0))
  t279 = zext<?>(v6139)
  t280 = concat(0x0, (((~(v6156) & ~(v6160)) == 1) ? 0x1 : 0x0))
  t281 = zext<?>(v6227)
  t282 = zext<?>(v6235)
  t283 = zext<?>(v6243)
  t284 = zext<?>(v6252)
  t285 = (v6261 & v6040)
  t286 = zext<?>(v6270)
  t287 = (v6271 << 0x36)
  t288 = (v6263 | v6279)
  t289 = (v6309 | v6316)
  t290 = (v6318 | v5633)
  t291 = (v6332 - v6286)
  t292 = (v6334 * v6325)
  t293 = (v6342 + v6286)
  t294 = (v6365 * v6286)
  t295 = (v6286 - v6371)
  t296 = (v6367 - v6371)
  t297 = (v6387 - v6383)
  t298 = (v6395 * v6316)
  t299 = (v6403 + v6383)
  t300 = (v6371 + v6407)
  t301 = -(v6407)
  t302 = (v6423 * v5651)
  t303 = (v6431 + v6415)
  t304 = (v6465 + v6463)
  t305 = (v6456 - v6467)
  t306 = (v6485 + v6475)
  t307 = (v6495 + v6483)
  t308 = (v6487 * v6505)
  t309 = (v6497 + v6507)
  t310 = (v6530 + v4913)
  t311 = (v6532 * v4842)
  t312 = (v6556 + v6540)
  t313 = (v6597 * v6316)
  t314 = (v6591 - v6605)
  t315 = (v6617 + v6609)
  t316 = (v6619 * v6505)
  t317 = (v6609 - v6627)
  t318 = (v6639 + v6631)
  t319 = (v6631 - v6649)
  t320 = (v6663 + v6661)
  t321 = (v6665 * v5336)
  t322 = (v6677 + v6605)
  t323 = (v6685 + v6627)
  t324 = (v6693 + v6649)
  t325 = (v6701 + v6673)
  t326 = (v6717 + v6709)
  t327 = (v6719 + v6164)
  t328 = extract<63:56>(v2048)
  t329 = extract<55:48>(v2048)
  t330 = extract<47:40>(v2048)
  t331 = extract<39:32>(v2048)
  t332 = extract<31:24>(v2048)
  t333 = extract<23:16>(v2048)
  t334 = extract<15:8>(v2048)
  t335 = extract<63:56>(v2050)
  t336 = extract<55:48>(v2050)
  t337 = extract<47:40>(v2050)
  t338 = extract<39:32>(v2050)
  t339 = extract<31:24>(v2050)
  t340 = extract<23:16>(v2050)
  t341 = extract<15:8>(v2050)
  t342 = extract<63:56>(v2054)
  t343 = extract<55:48>(v2054)
  t344 = extract<47:40>(v2054)
  t345 = extract<39:32>(v2054)
  t346 = extract<31:24>(v2054)
  t347 = extract<23:16>(v2054)
  t348 = extract<15:8>(v2054)
  t349 = extract<63:56>(v2058)
  t350 = extract<55:48>(v2058)
  t351 = extract<47:40>(v2058)
  t352 = extract<39:32>(v2058)
  t353 = extract<31:24>(v2058)
  t354 = extract<23:16>(v2058)
  t355 = extract<15:8>(v2058)
  t356 = extract<63:56>(v2056)
  t357 = extract<55:48>(v2056)
  t358 = extract<47:40>(v2056)
  t359 = extract<39:32>(v2056)
  t360 = extract<31:24>(v2056)
  t361 = extract<23:16>(v2056)
  t362 = extract<15:8>(v2056)
  t363 = extract<63:56>(v2051)
  t364 = extract<55:48>(v2051)
  t365 = extract<47:40>(v2051)
  t366 = extract<39:32>(v2051)
  t367 = extract<31:24>(v2051)
  t368 = extract<23:16>(v2051)
  t369 = extract<15:8>(v2051)
  t370 = extract<63:56>(v2053)
  t371 = extract<55:48>(v2053)
  t372 = extract<47:40>(v2053)
  t373 = extract<39:32>(v2053)
  t374 = extract<31:24>(v2053)
  t375 = extract<23:16>(v2053)
  t376 = extract<15:8>(v2053)
  t377 = extract<63:56>(v2055)
  t378 = extract<55:48>(v2055)
  t379 = extract<47:40>(v2055)
  t380 = extract<39:32>(v2055)
  t381 = extract<31:24>(v2055)
  t382 = extract<23:16>(v2055)
  t383 = extract<15:8>(v2055)
  t384 = extract<63:56>(v2057)
  t385 = extract<55:48>(v2057)
  t386 = extract<47:40>(v2057)
  t387 = extract<39:32>(v2057)
  t388 = extract<31:24>(v2057)
  t389 = extract<23:16>(v2057)
  t390 = extract<15:8>(v2057)
  t391 = extract<63:56>(v2403)
  t392 = extract<55:48>(v2403)
  t393 = extract<47:40>(v2403)
  t394 = extract<39:32>(v2403)
  t395 = extract<31:24>(v2403)
  t396 = extract<23:16>(v2403)
  t397 = extract<15:8>(v2403)
  t398 = extract<63:56>(v2059)
  t399 = extract<55:48>(v2059)
  t400 = extract<47:40>(v2059)
  t401 = extract<39:32>(v2059)
  t402 = extract<31:24>(v2059)
  t403 = extract<23:16>(v2059)
  t404 = extract<15:8>(v2059)
  t405 = extract<63:56>(v2049)
  t406 = extract<55:48>(v2049)
  t407 = extract<47:40>(v2049)
  t408 = extract<39:32>(v2049)
  t409 = extract<31:24>(v2049)
  t410 = extract<23:16>(v2049)
  t411 = extract<15:8>(v2049)
  t412 = extract<63:56>(v3540)
  t413 = extract<55:48>(v3540)
  t414 = extract<47:40>(v3540)
  t415 = extract<39:32>(v3540)
  t416 = extract<31:24>(v3540)
  t417 = extract<23:16>(v3540)
  t418 = extract<15:8>(v3540)
  t419 = extract<63:56>(v3879)
  t420 = extract<55:48>(v3879)
  t421 = extract<47:40>(v3879)
  t422 = extract<39:32>(v3879)
  t423 = extract<31:24>(v3879)
  t424 = extract<23:16>(v3879)
  t425 = extract<15:8>(v3879)
  t426 = extract<63:56>(v3894)
  t427 = extract<55:48>(v3894)
  t428 = extract<47:40>(v3894)
  t429 = extract<39:32>(v3894)
  t430 = extract<31:24>(v3894)
  t431 = extract<23:16>(v3894)
  t432 = extract<15:8>(v3894)
  t433 = extract<63:56>(v3909)
  t434 = extract<55:48>(v3909)
  t435 = extract<47:40>(v3909)
  t436 = extract<39:32>(v3909)
  t437 = extract<31:24>(v3909)
  t438 = extract<23:16>(v3909)
  t439 = extract<15:8>(v3909)
  t440 = extract<63:56>(v3922)
  t441 = extract<55:48>(v3922)
  t442 = extract<47:40>(v3922)
  t443 = extract<39:32>(v3922)
  t444 = extract<31:24>(v3922)
  t445 = extract<23:16>(v3922)
  t446 = extract<15:8>(v3922)
  t447 = (v3972 - v3979)
  t448 = (extract<31:0>(v3996) & extract<31:0>(v3820))
  t449 = (extract<31:0>(v4386) & 0x1)
  t450 = extract<63:56>(v4389)
  t451 = extract<55:48>(v4389)
  t452 = extract<47:40>(v4389)
  t453 = extract<39:32>(v4389)
  t454 = extract<31:24>(v4388)
  t455 = extract<23:16>(v4388)
  t456 = extract<15:8>(v4388)
  t457 = extract<63:56>(v4418)
  t458 = extract<55:48>(v4418)
  t459 = extract<47:40>(v4418)
  t460 = extract<39:32>(v4418)
  t461 = extract<31:24>(v4418)
  t462 = extract<23:16>(v4418)
  t463 = extract<15:8>(v4418)
  t464 = extract<63:56>(v4627)
  t465 = extract<55:48>(v4627)
  t466 = extract<47:40>(v4627)
  t467 = extract<39:32>(v4627)
  t468 = extract<31:24>(v4627)
  t469 = extract<23:16>(v4627)
  t470 = extract<15:8>(v4627)
  t471 = extract<63:56>(v4667)
  t472 = extract<55:48>(v4667)
  t473 = extract<47:40>(v4667)
  t474 = extract<39:32>(v4667)
  t475 = extract<31:24>(v4667)
  t476 = extract<23:16>(v4667)
  t477 = extract<15:8>(v4667)
  t478 = extract<63:56>(v3877)
  t479 = extract<55:48>(v3877)
  t480 = extract<47:40>(v3877)
  t481 = extract<39:32>(v3877)
  t482 = extract<31:24>(v3877)
  t483 = extract<23:16>(v3877)
  t484 = extract<15:8>(v3877)
  t485 = extract<63:56>(v4758)
  t486 = extract<55:48>(v4758)
  t487 = extract<47:40>(v4758)
  t488 = extract<39:32>(v4758)
  t489 = extract<31:24>(v4758)
  t490 = extract<23:16>(v4758)
  t491 = extract<15:8>(v4758)
  t492 = (0x1 & extract<31:0>(v4839))
  t493 = extract<63:56>(v4842)
  t494 = extract<55:48>(v4842)
  t495 = extract<47:40>(v4842)
  t496 = extract<39:32>(v4842)
  t497 = extract<31:24>(v4841)
  t498 = extract<23:16>(v4841)
  t499 = extract<15:8>(v4841)
  t500 = extract<63:56>(v4913)
  t501 = extract<55:48>(v4913)
  t502 = extract<47:40>(v4913)
  t503 = extract<39:32>(v4913)
  t504 = extract<31:24>(v4913)
  t505 = extract<23:16>(v4913)
  t506 = extract<15:8>(v4913)
  t507 = (v5265 - v5272)
  t508 = (((v5203 == 1) ? 0x1 : 0x0) & 0x1)
  t509 = zext<?>(v5331)
  t510 = (extract<31:0>(v5289) & v5332)
  t511 = extract<63:56>(v5433)
  t512 = extract<55:48>(v5433)
  t513 = extract<47:40>(v5433)
  t514 = extract<39:32>(v5433)
  t515 = extract<31:24>(v5433)
  t516 = extract<23:16>(v5433)
  t517 = extract<15:8>(v5433)
  t518 = extract<63:56>(v5336)
  t519 = extract<55:48>(v5336)
  t520 = extract<47:40>(v5336)
  t521 = extract<39:32>(v5336)
  t522 = extract<31:24>(v5335)
  t523 = extract<23:16>(v5335)
  t524 = extract<15:8>(v5335)
  t525 = (v4388 | 0x1)
  t526 = (((v5534 == 0) ? 0x1 : 0x0) & 0x96)
  t527 = zext<?>(v5552)
  t528 = (v5553 & v5521)
  t529 = extract<63:56>(v5633)
  t530 = extract<55:48>(v5633)
  t531 = extract<47:40>(v5633)
  t532 = extract<39:32>(v5633)
  t533 = extract<31:24>(v5633)
  t534 = extract<23:16>(v5633)
  t535 = extract<15:8>(v5633)
  t536 = (((v4340 == 0) ? 0x1 : 0x0) & 0x96)
  t537 = zext<?>(v5658)
  t538 = extract<63:56>(v5651)
  t539 = extract<55:48>(v5651)
  t540 = extract<47:40>(v5651)
  t541 = extract<39:32>(v5651)
  t542 = extract<31:24>(v5651)
  t543 = extract<23:16>(v5651)
  t544 = extract<15:8>(v5651)
  t545 = extract<63:56>(v5725)
  t546 = extract<55:48>(v5725)
  t547 = extract<47:40>(v5725)
  t548 = extract<39:32>(v5725)
  t549 = extract<31:24>(v5725)
  t550 = extract<23:16>(v5725)
  t551 = extract<15:8>(v5725)
  t552 = extract<63:56>(v5792)
  t553 = extract<55:48>(v5792)
  t554 = extract<47:40>(v5792)
  t555 = extract<39:32>(v5792)
  t556 = extract<31:24>(v5792)
  t557 = extract<23:16>(v5792)
  t558 = extract<15:8>(v5792)
  t559 = extract<31:0>(v5853)
  t560 = (v5855 & 0x11f8242)
  t561 = (v5858 + v5858)
  t562 = extract<31:0>((v5853 + v5851))
  t563 = (v5875 & 0x7ffffff)
  t564 = -(v5866)
  t565 = extract<31:0>((v5853 + v5889))
  t566 = (v5897 + 0x11f8242)
  t567 = (v5900 & 0x7ffffff)
  t568 = (extract<31:0>(v5928) & 0x1f2cc50)
  t569 = (v5880 - 0x11f8242)
  t570 = (v5909 - v5880)
  t571 = (extract<31:0>(v5919) + extract<31:0>(v5958))
  t572 = (0xf96628 + v5977)
  t573 = (v5988 & 0x7ffffff)
  t574 = (v5988 - v5935)
  t575 = (v6007 - extract<31:0>(v5975))
  t576 = (0x7ffffff & v6016)
  t577 = (extract<31:0>(v6056) & 0x16)
  t578 = (v5977 & 0x7ffffff)
  t579 = (extract<31:0>(v6085) & extract<31:0>(v5958))
  t580 = (v5999 - 0xf96628)
  t581 = (extract<31:0>(v6112) | v6087)
  t582 = (v5935 | extract<31:0>(v5975))
  t583 = (extract<31:0>(v6137) & extract<31:0>(v5975))
  t584 = (v6025 - v5999)
  t585 = extract<63:56>(v6164)
  t586 = extract<55:48>(v6164)
  t587 = extract<47:40>(v6164)
  t588 = extract<39:32>(v6164)
  t589 = extract<31:24>(v6164)
  t590 = extract<23:16>(v6164)
  t591 = extract<15:8>(v6164)
  t592 = extract<63:56>(v5575)
  t593 = extract<55:48>(v5575)
  t594 = extract<47:40>(v5575)
  t595 = extract<39:32>(v5575)
  t596 = extract<31:24>(v5575)
  t597 = extract<23:16>(v5575)
  t598 = extract<15:8>(v5575)
  t599 = extract<63:56>(v5688)
  t600 = extract<55:48>(v5688)
  t601 = extract<47:40>(v5688)
  t602 = extract<39:32>(v5688)
  t603 = extract<31:24>(v5688)
  t604 = extract<23:16>(v5688)
  t605 = extract<15:8>(v5688)
  t606 = extract<63:56>(v6199)
  t607 = extract<55:48>(v6199)
  t608 = extract<47:40>(v6199)
  t609 = extract<39:32>(v6199)
  t610 = extract<31:24>(v6199)
  t611 = extract<23:16>(v6199)
  t612 = extract<15:8>(v6199)
  t613 = extract<63:56>(v5843)
  t614 = extract<55:48>(v5843)
  t615 = extract<47:40>(v5843)
  t616 = extract<39:32>(v5843)
  t617 = extract<31:24>(v5843)
  t618 = extract<23:16>(v5843)
  t619 = extract<15:8>(v5843)
  t620 = (extract<31:0>(v6225) | v6139)
  t621 = (v6227 | v6063)
  t622 = (v6114 + extract<31:0>(v6049))
  t623 = (v6243 - v6235)
  t624 = (v6252 + 0x20b)
  t625 = extract<63:56>(v6346)
  t626 = extract<55:48>(v6346)
  t627 = extract<47:40>(v6346)
  t628 = extract<39:32>(v6346)
  t629 = extract<31:24>(v6346)
  t630 = extract<23:16>(v6346)
  t631 = extract<15:8>(v6346)
  t632 = extract<63:56>(v6435)
  t633 = extract<55:48>(v6435)
  t634 = extract<47:40>(v6435)
  t635 = extract<39:32>(v6435)
  t636 = extract<31:24>(v6435)
  t637 = extract<23:16>(v6435)
  t638 = extract<15:8>(v6435)
  t639 = extract<63:56>(v6511)
  t640 = extract<55:48>(v6511)
  t641 = extract<47:40>(v6511)
  t642 = extract<39:32>(v6511)
  t643 = extract<31:24>(v6511)
  t644 = extract<23:16>(v6511)
  t645 = extract<15:8>(v6511)
  t646 = extract<63:56>(v6564)
  t647 = extract<55:48>(v6564)
  t648 = extract<47:40>(v6564)
  t649 = extract<39:32>(v6564)
  t650 = extract<31:24>(v6564)
  t651 = extract<23:16>(v6564)
  t652 = extract<15:8>(v6564)
  t653 = extract<7:0>(v6793)
  t654 = (0x2 * extract<7:0>(v6793))
  t655 = (0x3 * extract<7:0>(v6793))
  t656 = (0x4 * extract<7:0>(v6793))
  t657 = (0x5 * extract<7:0>(v6793))
  t658 = (0x6 * extract<7:0>(v6793))
  t659 = (0x7 * extract<7:0>(v6793))
  t660 = (0x8 * extract<7:0>(v6793))
  t661 = (0x9 * extract<7:0>(v6793))
  t662 = (0xa * extract<7:0>(v6793))
  t663 = (0xb * extract<7:0>(v6793))
  t664 = (0xc * extract<7:0>(v6793))
  t665 = (0xd * extract<7:0>(v6793))
  t666 = (0xe * extract<7:0>(v6793))
  t667 = (0xf * extract<7:0>(v6793))
  t668 = (0x10 * extract<7:0>(v6793))
  t669 = (0x11 * extract<7:0>(v6793))
  t670 = (0x12 * extract<7:0>(v6793))
  t671 = (0x13 * extract<7:0>(v6793))
  t672 = (0x14 * extract<7:0>(v6793))
  t673 = (0x15 * extract<7:0>(v6793))
  t674 = (0x16 * extract<7:0>(v6793))
  t675 = (0x17 * extract<7:0>(v6793))
  t676 = (0x18 * extract<7:0>(v6793))
  t677 = (0x19 * extract<7:0>(v6793))
  t678 = (0x1a * extract<7:0>(v6793))
  t679 = (0x1b * extract<7:0>(v6793))
  t680 = (0x1c * extract<7:0>(v6793))
  t681 = (0x1d * extract<7:0>(v6793))
  t682 = (0x1e * extract<7:0>(v6793))
  t683 = (0x1f * extract<7:0>(v6793))
  t684 = (0x20 * extract<7:0>(v6793))
  t685 = (0x21 * extract<7:0>(v6793))
  t686 = (0x22 * extract<7:0>(v6793))
  t687 = (0x23 * extract<7:0>(v6793))
  t688 = (0x24 * extract<7:0>(v6793))
  t689 = (0x25 * extract<7:0>(v6793))
  t690 = (0x26 * extract<7:0>(v6793))
  t691 = (0x27 * extract<7:0>(v6793))
  t692 = (0x28 * extract<7:0>(v6793))
  t693 = (0x29 * extract<7:0>(v6793))
  t694 = (0x2a * extract<7:0>(v6793))
  t695 = (0x2b * extract<7:0>(v6793))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14142bd1e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14095df49: mov rbp, rsp
    rbp = v2783;

    // 0x14095df53: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14095df5b: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x14095df94: mov r8, rsi
    r8 = v2849;

    // 0x14095dfb0: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14095dff4: imul r8, rsi
    r8 = v2948;

    // 0x14095e004: mov r10, r9
    r10 = v2807;

    // 0x14095e012: mov r9, rdi
    r9 = v2990;

    // 0x14095e039: imul rdi, r9
    rdi = v3032;

    // 0x14095e04b: mov r15, rax
    r15 = v2890;

    // 0x14095e055: mov r12, rax
    r12 = v2890;

    // 0x14095e06a: mov rsi, r8
    rsi = v3117;

    // 0x14095e078: mov rcx, r14
    rcx = v3130;

    // 0x14095e086: add rcx, r10
    rcx = v3143;

    // 0x14095e089: mov r11, rcx
    r11 = v3147;

    // 0x14095e08c: add rcx, rsi
    rcx = v3123;

    // 0x14095e0a9: mov r13, rcx
    r13 = v3157;

    // 0x14095e0af: mov r9, rcx
    r9 = v3157;

    // 0x14095e0b2: add rcx, rdi
    rcx = v3181;

    // 0x14095e0b5: add r13, r13
    r13 = v3185;

    // 0x14095e0b8: mov rbx, rcx
    rbx = v3194;

    // 0x14095e0bb: sub rcx, r13
    rcx = v3194;

    // 0x14095e113: mov rax, rsi
    rax = v3174;

    // 0x14095e14d: mov r15, qword ptr [rbp - 0x70]
    r15 = v2673;

    // 0x14095e151: mov rsi, qword ptr [r15 + 0xc0]
    rsi = v2390;

    // 0x14095e175: mov rcx, rax
    rcx = v3472;

    // 0x14095e195: imul rsi, qword ptr [rbp - 0x18]
    rsi = v3510;

    // 0x14095e19d: mov rax, qword ptr [r15 + 0x88]
    rax = v2058;

    // 0x14095e1ae: mov rdi, rax
    rdi = v3540;

    // 0x14095e1b1: xor rdi, rsi
    rdi = t1;

    // 0x14095e1b4: imul rdi, rsi
    rdi = t2;

    // 0x14095e1b8: mov rcx, rdi
    rcx = v3553;

    // 0x14095e1bb: shr rcx, 0x3c
    rcx = t3;

    // 0x14095e1bf: mov r9, rdi
    r9 = v3553;

    // 0x14095e1c2: shr r9, 0x20
    r9 = t4;

    // 0x14095e1c6: shr r9, cl
    r9 = t5;

    // 0x14095e1d3: mov r11, rax
    r11 = v3540;

    // 0x14095e1d6: xor r11, r10
    r11 = t6;

    // 0x14095e1d9: imul r11, r10
    r11 = t7;

    // 0x14095e1dd: mov rcx, r11
    rcx = v3593;

    // 0x14095e1e0: shr rcx, 0x3c
    rcx = t8;

    // 0x14095e1e4: mov rbx, r11
    rbx = v3593;

    // 0x14095e1e7: shr rbx, 0x20
    rbx = t9;

    // 0x14095e1eb: shr rbx, cl
    rbx = t10;

    // 0x14095e1ee: xor r9, rdi
    r9 = t11;

    // 0x14095e1f1: imul r9, rsi
    r9 = t12;

    // 0x14095e1f5: xor rbx, r11
    rbx = t13;

    // 0x14095e1f8: imul rbx, r10
    rbx = t14;

    // 0x14095e1fc: xor rbx, r9
    rbx = t15;

    // 0x14095e209: add rdi, rbx
    rdi = t16;

    // 0x14095e216: mov r10, rax
    r10 = v3540;

    // 0x14095e219: xor r10, rsi
    r10 = t17;

    // 0x14095e21c: imul r10, rsi
    r10 = t18;

    // 0x14095e220: mov rcx, r10
    rcx = v3672;

    // 0x14095e223: shr rcx, 0x3c
    rcx = t19;

    // 0x14095e227: mov r11, r10
    r11 = v3672;

    // 0x14095e22a: shr r11, 0x20
    r11 = t20;

    // 0x14095e22e: shr r11, cl
    r11 = t21;

    // 0x14095e231: xor r11, r10
    r11 = t22;

    // 0x14095e234: imul r11, rsi
    r11 = t23;

    // 0x14095e238: xor r11, r9
    r11 = t24;

    // 0x14095e245: xor rsi, r11
    rsi = t25;

    // 0x14095e252: mov r11, rax
    r11 = v3540;

    // 0x14095e25c: xor r11, r10
    r11 = t26;

    // 0x14095e25f: imul r11, r10
    r11 = t27;

    // 0x14095e263: mov rcx, r11
    rcx = v3750;

    // 0x14095e266: shr rcx, 0x3c
    rcx = t28;

    // 0x14095e26a: mov rbx, r11
    rbx = v3750;

    // 0x14095e26d: shr rbx, 0x20
    rbx = t29;

    // 0x14095e271: shr rbx, cl
    rbx = t30;

    // 0x14095e274: xor rbx, r11
    rbx = t31;

    // 0x14095e277: imul rbx, r10
    rbx = t32;

    // 0x14095e27b: xor rbx, r9
    rbx = t33;

    // 0x14095e288: xor rcx, rbx
    rcx = t34;

    // 0x14095e28d: or rcx, rsi
    rcx = t35;

    // 0x14095e290: sete bl
    rbx = t36;

    // 0x14095e29d: mov r11, rax
    r11 = v3540;

    // 0x14095e2a0: xor r11, r10
    r11 = t37;

    // 0x14095e2a3: imul r11, r10
    r11 = t38;

    // 0x14095e2a7: mov rcx, r11
    rcx = v3833;

    // 0x14095e2aa: shr rcx, 0x3c
    rcx = t39;

    // 0x14095e2ae: mov r14, r11
    r14 = v3833;

    // 0x14095e2b1: shr r14, 0x20
    r14 = t40;

    // 0x14095e2b5: shr r14, cl
    r14 = t41;

    // 0x14095e2b8: mov rax, r15
    rax = v3442;

    // 0x14095e2bb: mov rcx, qword ptr [r15]
    rcx = v2710;

    // 0x14095e2c2: mov r15, qword ptr [r15 + 8]
    r15 = v2048;

    // 0x14095e2c6: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x14095e2ce: mov rsi, qword ptr [rax + 0x50]
    rsi = v2054;

    // 0x14095e2d2: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x14095e2e0: mov r12, qword ptr [rax + 0x150]
    r12 = v2403;

    // 0x14095e2e7: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x14095e2f2: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x14095e300: mov rax, qword ptr [rax + 0x198]
    rax = v2729;

    // 0x14095e31c: xor r14, r11
    r14 = t42;

    // 0x14095e31f: imul r14, r10
    r14 = t43;

    // 0x14095e323: xor r14, r9
    r14 = t44;

    // 0x14095e335: sete dl
    rdx = t45;

    // 0x14095e342: mov r10, rsi
    r10 = v3892;

    // 0x14095e345: xor r10, r9
    r10 = t46;

    // 0x14095e348: imul r10, r9
    r10 = t47;

    // 0x14095e34c: mov rcx, r10
    rcx = v4009;

    // 0x14095e34f: shr rcx, 0x3c
    rcx = t48;

    // 0x14095e353: mov r8, r10
    r8 = v4009;

    // 0x14095e356: shr r8, 0x20
    r8 = t49;

    // 0x14095e35a: shr r8, cl
    r8 = t50;

    // 0x14095e35d: and edx, ebx
    rdx = t51;

    // 0x14095e35f: imul rdx, rdi
    rdx = t52;

    // 0x14095e363: xor r8, r10
    r8 = t53;

    // 0x14095e366: imul r8, r9
    r8 = t54;

    // 0x14095e374: mov r10, rsi
    r10 = v3892;

    // 0x14095e377: xor r10, r9
    r10 = t55;

    // 0x14095e37a: imul r10, r9
    r10 = t56;

    // 0x14095e37e: mov rcx, r10
    rcx = v4072;

    // 0x14095e381: shr rcx, 0x3c
    rcx = t57;

    // 0x14095e385: mov rdi, r10
    rdi = v4072;

    // 0x14095e388: shr rdi, 0x20
    rdi = t58;

    // 0x14095e38c: shr rdi, cl
    rdi = t59;

    // 0x14095e38f: xor rdi, r10
    rdi = t60;

    // 0x14095e392: imul rdi, r9
    rdi = t61;

    // 0x14095e396: xor rdi, r8
    rdi = t62;

    // 0x14095e3a3: mov r10, rsi
    r10 = v3892;

    // 0x14095e3a6: xor r10, r9
    r10 = t63;

    // 0x14095e3a9: imul r10, r9
    r10 = t64;

    // 0x14095e3ad: mov rcx, r10
    rcx = v4130;

    // 0x14095e3b0: shr rcx, 0x3c
    rcx = t65;

    // 0x14095e3b4: mov r11, r10
    r11 = v4130;

    // 0x14095e3b7: shr r11, 0x20
    r11 = t66;

    // 0x14095e3bb: shr r11, cl
    r11 = t67;

    // 0x14095e3c8: xor rcx, rdi
    rcx = t68;

    // 0x14095e3cb: xor r11, r10
    r11 = t69;

    // 0x14095e3ce: imul r11, r9
    r11 = t70;

    // 0x14095e3d2: xor r11, r8
    r11 = t71;

    // 0x14095e3df: xor rdi, r11
    rdi = t72;

    // 0x14095e3e2: or rdi, rcx
    rdi = t73;

    // 0x14095e3ef: mov r10, rsi
    r10 = v3892;

    // 0x14095e3f2: xor r10, r9
    r10 = t74;

    // 0x14095e3f5: imul r10, r9
    r10 = t75;

    // 0x14095e3f9: mov rcx, r10
    rcx = v4213;

    // 0x14095e3fc: shr rcx, 0x3c
    rcx = t76;

    // 0x14095e400: mov r11, r10
    r11 = v4213;

    // 0x14095e403: shr r11, 0x20
    r11 = t77;

    // 0x14095e407: shr r11, cl
    r11 = t78;

    // 0x14095e40a: xor r11, r10
    r11 = t79;

    // 0x14095e40d: imul r11, r9
    r11 = t80;

    // 0x14095e411: xor r11, r8
    r11 = t81;

    // 0x14095e41e: xor rcx, r11
    rcx = t82;

    // 0x14095e421: mov r13, qword ptr [rbp - 0x20]
    r13 = v2807;

    // 0x14095e445: sub r9, rdx
    r9 = t83;

    // 0x14095e448: add r9, 0xca95d
    r9 = t84;

    // 0x14095e44f: imul r9, r10
    r9 = v4316;

    // 0x14095e455: or rcx, rdi
    rcx = t85;

    // 0x14095e458: sete al
    rax = t86;

    // 0x14095e469: xor rsi, rdi
    rsi = t87;

    // 0x14095e46c: imul rsi, rdi
    rsi = t88;

    // 0x14095e470: mov rcx, rsi
    rcx = v4357;

    // 0x14095e473: shr rcx, 0x3c
    rcx = t89;

    // 0x14095e477: mov r10, rsi
    r10 = v4357;

    // 0x14095e47a: shr r10, 0x20
    r10 = t90;

    // 0x14095e47e: shr r10, cl
    r10 = t91;

    // 0x14095e481: mov rcx, rax
    rcx = v4342;

    // 0x14095e484: and ecx, ebx
    rcx = t92;

    // 0x14095e48a: xor r10, rsi
    r10 = t93;

    // 0x14095e48d: imul r10, rdi
    r10 = t94;

    // 0x14095e491: xor r10, r8
    r10 = t95;

    // 0x14095e49b: add r9, rdx
    r9 = t96;

    // 0x14095e49e: mov rax, r10
    rax = v4418;

    // 0x14095e4a1: sub rax, r9
    rax = t97;

    // 0x14095e4ae: add rbx, rax
    rbx = t98;

    // 0x14095e4b1: imul rbx, rcx
    rbx = t99;

    // 0x14095e4b5: add rbx, r9
    rbx = t100;

    // 0x14095e4c2: mov rsi, r15
    rsi = v3877;

    // 0x14095e4c5: xor rsi, rdx
    rsi = t101;

    // 0x14095e4c8: imul rsi, rdx
    rsi = t102;

    // 0x14095e4cc: mov rcx, rsi
    rcx = v4487;

    // 0x14095e4cf: shr rcx, 0x3c
    rcx = t103;

    // 0x14095e4d3: mov rax, rsi
    rax = v4487;

    // 0x14095e4d6: shr rax, 0x20
    rax = t104;

    // 0x14095e4da: shr rax, cl
    rax = t105;

    // 0x14095e4dd: xor rax, rsi
    rax = t106;

    // 0x14095e4ea: mov r9, r15
    r9 = v3877;

    // 0x14095e4ed: xor r9, r8
    r9 = t107;

    // 0x14095e4f0: imul r9, r8
    r9 = t108;

    // 0x14095e4f4: mov rcx, r9
    rcx = v4534;

    // 0x14095e4f7: shr rcx, 0x3c
    rcx = t109;

    // 0x14095e4fb: mov rsi, r9
    rsi = v4534;

    // 0x14095e4fe: shr rsi, 0x20
    rsi = t110;

    // 0x14095e502: shr rsi, cl
    rsi = t111;

    // 0x14095e505: imul rax, rdx
    rax = t112;

    // 0x14095e509: xor rsi, r9
    rsi = t113;

    // 0x14095e50c: imul rsi, r8
    rsi = t114;

    // 0x14095e510: xor rsi, rax
    rsi = t115;

    // 0x14095e51d: mov r8, r15
    r8 = v3877;

    // 0x14095e520: xor r8, rdx
    r8 = t116;

    // 0x14095e523: imul r8, rdx
    r8 = t117;

    // 0x14095e527: mov rcx, r8
    rcx = v4596;

    // 0x14095e52a: shr rcx, 0x3c
    rcx = t118;

    // 0x14095e52e: mov r10, r8
    r10 = v4596;

    // 0x14095e531: shr r10, 0x20
    r10 = t119;

    // 0x14095e535: shr r10, cl
    r10 = t120;

    // 0x14095e542: xor rcx, rsi
    rcx = t121;

    // 0x14095e545: mov r14, rcx
    r14 = v4627;

    // 0x14095e54f: xor r10, r8
    r10 = t122;

    // 0x14095e552: imul r10, rdx
    r10 = t123;

    // 0x14095e556: xor r10, rax
    r10 = t124;

    // 0x14095e563: xor rcx, r10
    rcx = t125;

    // 0x14095e566: mov r9, rcx
    r9 = v4667;

    // 0x14095e57a: mov rsi, r15
    rsi = v3877;

    // 0x14095e584: xor rsi, rdx
    rsi = t126;

    // 0x14095e587: imul rsi, rdx
    rsi = t127;

    // 0x14095e58b: mov rcx, rsi
    rcx = v4709;

    // 0x14095e58e: shr rcx, 0x3c
    rcx = t128;

    // 0x14095e592: mov r10, rsi
    r10 = v4709;

    // 0x14095e595: shr r10, 0x20
    r10 = t129;

    // 0x14095e599: shr r10, cl
    r10 = t130;

    // 0x14095e59c: xor r10, rsi
    r10 = t131;

    // 0x14095e59f: imul r10, rdx
    r10 = t132;

    // 0x14095e5a3: xor r10, rax
    r10 = t133;

    // 0x14095e5b0: xor rcx, r10
    rcx = t134;

    // 0x14095e5b3: mov rsi, rcx
    rsi = v4758;

    // 0x14095e5c0: mov r10, qword ptr [rbp - 0x28]
    r10 = v2849;

    // 0x14095e5d1: sub rdi, rbx
    rdi = t135;

    // 0x14095e5db: imul rdi, rcx
    rdi = v4791;

    // 0x14095e5df: mov rcx, r9
    rcx = v4674;

    // 0x14095e5e2: or rcx, r14
    rcx = t136;

    // 0x14095e5e7: or rcx, rsi
    rcx = t137;

    // 0x14095e5ea: sete dl
    rdx = t138;

    // 0x14095e5ed: and r10d, edx
    r10 = t139;

    // 0x14095e5f0: mov r9, r10
    r9 = v4842;

    // 0x14095e601: mov r10, r15
    r10 = v3877;

    // 0x14095e604: xor r10, rdx
    r10 = t140;

    // 0x14095e607: imul r10, rdx
    r10 = t141;

    // 0x14095e60b: mov rcx, r10
    rcx = v4873;

    // 0x14095e60e: shr rcx, 0x3c
    rcx = t142;

    // 0x14095e612: mov r8, r10
    r8 = v4873;

    // 0x14095e615: shr r8, 0x20
    r8 = t143;

    // 0x14095e619: shr r8, cl
    r8 = t144;

    // 0x14095e61c: xor r8, r10
    r8 = t145;

    // 0x14095e61f: imul r8, rdx
    r8 = t146;

    // 0x14095e623: xor r8, rax
    r8 = t147;

    // 0x14095e62d: mov rax, r8
    rax = v4913;

    // 0x14095e630: sub rax, rbx
    rax = t148;

    // 0x14095e633: sub rax, rdi
    rax = t149;

    // 0x14095e640: add rsi, rax
    rsi = t150;

    // 0x14095e64d: mov r8, r12
    r8 = v3907;

    // 0x14095e650: mov r11, r12
    r11 = v3907;

    // 0x14095e653: xor r11, r10
    r11 = t151;

    // 0x14095e656: imul r11, r10
    r11 = t152;

    // 0x14095e65a: mov rcx, r11
    rcx = v4972;

    // 0x14095e65d: shr rcx, 0x3c
    rcx = t153;

    // 0x14095e661: mov rax, r11
    rax = v4972;

    // 0x14095e664: shr rax, 0x20
    rax = t154;

    // 0x14095e668: shr rax, cl
    rax = t155;

    // 0x14095e675: mov r15, r12
    r15 = v3907;

    // 0x14095e678: xor r15, r14
    r15 = t156;

    // 0x14095e67b: imul r15, r14
    r15 = t157;

    // 0x14095e67f: mov rcx, r15
    rcx = v5012;

    // 0x14095e682: shr rcx, 0x3c
    rcx = t158;

    // 0x14095e686: mov r12, r15
    r12 = v5012;

    // 0x14095e689: shr r12, 0x20
    r12 = t159;

    // 0x14095e68d: shr r12, cl
    r12 = t160;

    // 0x14095e690: xor rax, r11
    rax = t161;

    // 0x14095e693: imul rax, r10
    rax = t162;

    // 0x14095e697: xor r12, r15
    r12 = t163;

    // 0x14095e69a: imul r12, r14
    r12 = t164;

    // 0x14095e69e: xor r12, rax
    r12 = t165;

    // 0x14095e6ab: xor r10, r12
    r10 = t166;

    // 0x14095e6b8: mov r14, r8
    r14 = v4961;

    // 0x14095e6bb: xor r14, r11
    r14 = t167;

    // 0x14095e6be: imul r14, r11
    r14 = t168;

    // 0x14095e6c2: mov rcx, r14
    rcx = v5090;

    // 0x14095e6c5: shr rcx, 0x3c
    rcx = t169;

    // 0x14095e6c9: mov r15, r14
    r15 = v5090;

    // 0x14095e6cc: shr r15, 0x20
    r15 = t170;

    // 0x14095e6d0: shr r15, cl
    r15 = t171;

    // 0x14095e6d3: xor r15, r14
    r15 = t172;

    // 0x14095e6d6: imul r15, r11
    r15 = t173;

    // 0x14095e6da: xor r15, rax
    r15 = t174;

    // 0x14095e6e7: xor rcx, r15
    rcx = t175;

    // 0x14095e6ea: imul rsi, r9
    rsi = t176;

    // 0x14095e6f1: mov r12, qword ptr [rbp - 0x18]
    r12 = v2990;

    // 0x14095e6f8: lea r14, [rdi + rsi]
    r14 = t177;

    // 0x14095e6fc: add r14, rbx
    r14 = t178;

    // 0x14095e709: sub r15, r14
    r15 = t179;

    // 0x14095e714: imul r15, rdx
    r15 = v5173;

    // 0x14095e718: or rcx, r10
    rcx = t180;

    // 0x14095e71b: sete r10b
    r10 = t181;

    // 0x14095e71f: and r10b, r12b
    r10 = t182;

    // 0x14095e72c: mov r12, r8
    r12 = v4961;

    // 0x14095e72f: xor r12, r11
    r12 = t183;

    // 0x14095e732: imul r12, r11
    r12 = t184;

    // 0x14095e736: mov rcx, r12
    rcx = v5225;

    // 0x14095e739: shr rcx, 0x3c
    rcx = t185;

    // 0x14095e73d: mov r13, r12
    r13 = v5225;

    // 0x14095e740: shr r13, 0x20
    r13 = t186;

    // 0x14095e744: shr r13, cl
    r13 = t187;

    // 0x14095e747: xor r13, r12
    r13 = t188;

    // 0x14095e74a: imul r13, r11
    r13 = t189;

    // 0x14095e74e: xor r13, rax
    r13 = t190;

    // 0x14095e761: sete r11b
    r11 = t191;

    // 0x14095e76f: mov r12, r8
    r12 = v4961;

    // 0x14095e772: xor r12, rdx
    r12 = t192;

    // 0x14095e775: imul r12, rdx
    r12 = t193;

    // 0x14095e779: mov rcx, r12
    rcx = v5302;

    // 0x14095e77c: shr rcx, 0x3c
    rcx = t194;

    // 0x14095e780: mov r13, r12
    r13 = v5302;

    // 0x14095e783: shr r13, 0x20
    r13 = t195;

    // 0x14095e787: shr r13, cl
    r13 = t196;

    // 0x14095e78a: movzx ecx, r10b
    rcx = t197;

    // 0x14095e78e: and r11d, ecx
    r11 = t198;

    // 0x14095e791: xor r13, r12
    r13 = t199;

    // 0x14095e794: imul r13, rdx
    r13 = t200;

    // 0x14095e798: xor r13, rax
    r13 = t201;

    // 0x14095e79b: sub r13, rbx
    r13 = t202;

    // 0x14095e79e: sub r13, rdi
    r13 = t203;

    // 0x14095e7a1: sub r13, rsi
    r13 = t204;

    // 0x14095e7a4: sub r13, r15
    r13 = t205;

    // 0x14095e7b1: add rax, r13
    rax = t206;

    // 0x14095e7b4: add r14, qword ptr [rbp - 0x78]
    r14 = t207;

    // 0x14095e7b8: add r14, r15
    r14 = t208;

    // 0x14095e7c5: add rcx, r14
    rcx = t209;

    // 0x14095e7c8: imul rax, r11
    rax = t210;

    // 0x14095e7cc: add rcx, rax
    rcx = t211;

    // 0x14095e7d6: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4758;

    // 0x14095e7dd: or rbx, qword ptr [rbp - 0xa0]
    rbx = t212;

    // 0x14095e7e4: mov rax, qword ptr [rbp - 0x90]
    rax = v3877;

    // 0x14095e7eb: sub r8, rax
    r8 = t213;

    // 0x14095e7ee: mov r9, r11
    r9 = v5336;

    // 0x14095e7f1: mov r13, r11
    r13 = v5336;

    // 0x14095e7f8: mov r12, qword ptr [rbp - 0x50]
    r12 = v5181;

    // 0x14095e7fc: or r9, r12
    r9 = t214;

    // 0x14095e80c: mov dil, byte ptr [rbp - 0x48]
    rdi = t215;

    // 0x14095e813: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4389;

    // 0x14095e817: mov r10, qword ptr [rbp - 0x60]
    r10 = v4288;

    // 0x14095e81b: or esi, r10d
    rsi = t216;

    // 0x14095e81e: or rbx, qword ptr [rbp - 0xa8]
    rbx = t217;

    // 0x14095e825: setne bl
    rbx = t218;

    // 0x14095e828: or bl, dil
    rbx = t218;

    // 0x14095e82b: and bl, dl
    rbx = t219;

    // 0x14095e82d: movzx r15d, bl
    r15 = t220;

    // 0x14095e831: and r15d, esi
    r15 = t221;

    // 0x14095e834: or r15, r9
    r15 = t222;

    // 0x14095e837: imul r15, r8
    r15 = t223;

    // 0x14095e83b: add r15, rax
    r15 = t224;

    // 0x14095e83e: mov rax, qword ptr [rbp - 0x80]
    rax = v2904;

    // 0x14095e844: mov bl, byte ptr [rbp - 0x30]
    rbx = t225;

    // 0x14095e847: or bl, al
    rbx = t225;

    // 0x14095e849: and bl, cl
    rbx = t226;

    // 0x14095e84b: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3540;

    // 0x14095e852: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3879;

    // 0x14095e856: sub rsi, rdx
    rsi = t227;

    // 0x14095e859: mov r11, qword ptr [rbp - 0x58]
    r11 = v4799;

    // 0x14095e85d: mov rdi, r11
    rdi = v5620;

    // 0x14095e863: mov rax, qword ptr [rbp - 0x28]
    rax = v4842;

    // 0x14095e867: or r13, rax
    r13 = t228;

    // 0x14095e86e: or rdi, r13
    rdi = t229;

    // 0x14095e871: movzx ecx, bl
    rcx = t230;

    // 0x14095e874: mov r12, rdi
    r12 = v5651;

    // 0x14095e877: mov r8, rdi
    r8 = v5651;

    // 0x14095e87e: or r12, rcx
    r12 = t231;

    // 0x14095e881: imul r12, rsi
    r12 = t232;

    // 0x14095e885: add r12, rdx
    r12 = t233;

    // 0x14095e8a3: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2890;

    // 0x14095e8a7: add rdi, rsi
    rdi = v5707;

    // 0x14095e8aa: or rax, r11
    rax = t234;

    // 0x14095e8b1: or rcx, rax
    rcx = t235;

    // 0x14095e8b4: imul rcx, rdi
    rcx = t236;

    // 0x14095e8b8: sub rsi, rcx
    rsi = t237;

    // 0x14095e8bb: add rsi, qword ptr [rbp - 0xd8]
    rsi = t238;

    // 0x14095e8c2: imul rsi, r9
    rsi = t239;

    // 0x14095e8c6: add rcx, rdx
    rcx = t240;

    // 0x14095e8d3: add rax, rcx
    rax = t241;

    // 0x14095e8d6: add rax, rsi
    rax = t242;

    // 0x14095e8dd: mov rax, qword ptr [rbp - 0xc8]
    rax = v3894;

    // 0x14095e8e4: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3935;

    // 0x14095e8eb: sub rax, rcx
    rax = t243;

    // 0x14095e8ee: mov rsi, r10
    rsi = v5519;

    // 0x14095e8f1: or rsi, qword ptr [rbp - 0x10]
    rsi = t244;

    // 0x14095e8f5: or rsi, r8
    rsi = t245;

    // 0x14095e8f8: imul rsi, rax
    rsi = t246;

    // 0x14095e8fc: add rsi, rcx
    rsi = t247;

    // 0x14095e904: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3909;

    // 0x14095e908: mov eax, edx
    rax = t248;

    // 0x14095e90a: and eax, ecx
    rax = t249;

    // 0x14095e90c: add eax, eax
    rax = t250;

    // 0x14095e90e: lea ebx, [rdx + rcx]
    rbx = t251;

    // 0x14095e917: and ebx, r9d
    rbx = t252;

    // 0x14095e91a: neg eax
    rax = t253;

    // 0x14095e91c: lea r10d, [rdx + rax]
    r10 = t254;

    // 0x14095e920: add r10d, 0x11f8242
    r10 = t255;

    // 0x14095e927: and r10d, r9d
    r10 = t256;

    // 0x14095e92a: mov rax, rdx
    rax = v5853;

    // 0x14095e92d: shr rax, 0x1b
    rax = t257;

    // 0x14095e931: mov r13, rdx
    r13 = v5853;

    // 0x14095e934: shr r13, 0x1a
    r13 = t258;

    // 0x14095e938: and r13d, 0x1f2cc50
    r13 = t259;

    // 0x14095e944: setb r8b
    r8 = t260;

    // 0x14095e94d: seta dil
    rdi = t261;

    // 0x14095e951: add eax, r8d
    rax = t262;

    // 0x14095e959: add ecx, eax
    rcx = t263;

    // 0x14095e95b: mov ebx, ecx
    rbx = t263;

    // 0x14095e95d: and ebx, r9d
    rbx = t264;

    // 0x14095e960: sub ecx, r13d
    rcx = t265;

    // 0x14095e963: sub ecx, edi
    rcx = t266;

    // 0x14095e965: and r9d, ecx
    r9 = t267;

    // 0x14095e968: shl rcx, 0x1b
    rcx = t268;

    // 0x14095e96c: or r10, rcx
    r10 = t269;

    // 0x14095e96f: mov r11, rdx
    r11 = v5853;

    // 0x14095e972: shr r11, 0x36
    r11 = t270;

    // 0x14095e976: shr rdx, 0x35
    rdx = t271;

    // 0x14095e97a: and edx, 0x16
    rdx = t272;

    // 0x14095e984: sete cl
    rcx = t273;

    // 0x14095e987: and ecx, r8d
    rcx = t274;

    // 0x14095e995: setb al
    rax = t275;

    // 0x14095e998: or eax, ecx
    rax = t276;

    // 0x14095e99c: or r13d, edi
    r13 = t277;

    // 0x14095e99f: sete cl
    rcx = t278;

    // 0x14095e9a2: and ecx, edi
    rcx = t279;

    // 0x14095e9a9: mov r8, qword ptr [rbp - 0x70]
    r8 = v2673;

    // 0x14095e9ad: mov rbx, qword ptr [rbp - 0x88]
    rbx = v5433;

    // 0x14095e9bf: mov r9, qword ptr [rbp - 0x40]
    r9 = v5792;

    // 0x14095e9d1: mov r12, r8
    r12 = v6162;

    // 0x14095e9d4: seta dil
    rdi = t280;

    // 0x14095e9d8: or edi, ecx
    rdi = t281;

    // 0x14095e9da: or edi, edx
    rdi = t282;

    // 0x14095e9dc: add eax, r11d
    rax = t283;

    // 0x14095e9df: sub eax, edi
    rax = t284;

    // 0x14095e9eb: and rcx, r10
    rcx = t285;

    // 0x14095e9ee: add eax, 0x20b
    rax = t286;

    // 0x14095e9f3: shl rax, 0x36
    rax = t287;

    // 0x14095e9f7: or rcx, rax
    rcx = t288;

    // 0x14095e9fa: or r14, qword ptr [rbp - 0x80]
    r14 = v2904;

    // 0x14095e9fe: mov r10, qword ptr [rbp - 0x50]
    r10 = v5181;

    // 0x14095ea02: or r14, r10
    r14 = v6300;

    // 0x14095ea09: mov r9, qword ptr [rbp - 0x10]
    r9 = v4389;

    // 0x14095ea0d: or r14, r9
    r14 = t289;

    // 0x14095ea10: or r14, qword ptr [rbp - 0x38]
    r14 = t290;

    // 0x14095ea14: mov rax, qword ptr [rbp - 0x68]
    rax = v3909;

    // 0x14095ea18: sub rax, rcx
    rax = t291;

    // 0x14095ea1b: imul rax, r14
    rax = t292;

    // 0x14095ea1f: add rax, rcx
    rax = t293;

    // 0x14095ea33: imul rax, rcx
    rax = t294;

    // 0x14095ea37: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3922;

    // 0x14095ea3e: sub rcx, rdx
    rcx = t295;

    // 0x14095ea41: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4288;

    // 0x14095ea45: imul rcx, rsi
    rcx = v6373;

    // 0x14095ea49: sub rax, rdx
    rax = t296;

    // 0x14095ea4c: sub rax, rcx
    rax = t297;

    // 0x14095ea4f: imul rax, r9
    rax = t298;

    // 0x14095ea53: add rax, rcx
    rax = t299;

    // 0x14095ea56: add rdx, rax
    rdx = t300;

    // 0x14095ea59: neg rax
    rax = t301;

    // 0x14095ea5c: imul rax, qword ptr [rbp - 0x30]
    rax = t302;

    // 0x14095ea61: add rax, rdx
    rax = t303;

    // 0x14095ea79: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3864;

    // 0x14095ea7d: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4418;

    // 0x14095ea84: add rcx, rdx
    rcx = t304;

    // 0x14095ea87: sub rax, rcx
    rax = t305;

    // 0x14095ea8a: mov rdi, rcx
    rdi = v6467;

    // 0x14095ea97: add rcx, rax
    rcx = t306;

    // 0x14095eaa4: add rax, rdi
    rax = t307;

    // 0x14095eaa7: mov r11, qword ptr [rbp - 0x48]
    r11 = v5725;

    // 0x14095eaab: imul rcx, r11
    rcx = t308;

    // 0x14095eaaf: add rax, rcx
    rax = t309;

    // 0x14095eac3: add rax, qword ptr [rbp - 0xb0]
    rax = t310;

    // 0x14095eaca: imul rax, qword ptr [rbp - 0x28]
    rax = t311;

    // 0x14095eacf: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3444;

    // 0x14095eae6: add rcx, rax
    rcx = t312;

    // 0x14095eafb: imul rax, rsi
    rax = v6583;

    // 0x14095eb09: imul rdi, rsi
    rdi = v6589;

    // 0x14095eb1a: imul rcx, r9
    rcx = t313;

    // 0x14095eb1e: sub rdi, rcx
    rdi = t314;

    // 0x14095eb2b: add rdx, rdi
    rdx = t315;

    // 0x14095eb2e: imul rdx, r11
    rdx = t316;

    // 0x14095eb32: sub rdi, rdx
    rdi = t317;

    // 0x14095eb3f: add rsi, rdi
    rsi = t318;

    // 0x14095eb42: imul rsi, r10
    rsi = v6641;

    // 0x14095eb46: sub rdi, rsi
    rdi = t319;

    // 0x14095eb49: mov r9, rdi
    r9 = v6653;

    // 0x14095eb56: add rdi, r9
    rdi = t320;

    // 0x14095eb59: imul rdi, qword ptr [rbp - 0x18]
    rdi = t321;

    // 0x14095eb61: add rax, rcx
    rax = t322;

    // 0x14095eb64: add rax, rdx
    rax = t323;

    // 0x14095eb67: add rax, rsi
    rax = t324;

    // 0x14095eb6a: add rax, rdi
    rax = t325;

    // 0x14095eb77: add rcx, rax
    rcx = t326;

    // 0x14095eb7a: add rcx, rbx
    rcx = t327;

    // 0x14095eb84: pop rbp
    rbp = v2057;

    // 0x1403f818d: mov rsp, r12
    rsp = v6223;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5575;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5688;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6199;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5843;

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
    rdi = v6346;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6435;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f819d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t328;
    *(uint8_t*)0x7fff001fee4e = t329;
    *(uint8_t*)0x7fff001fee4d = t330;
    *(uint8_t*)0x7fff001fee4c = t331;
    *(uint8_t*)0x7fff001fee4b = t332;
    *(uint8_t*)0x7fff001fee4a = t333;
    *(uint8_t*)0x7fff001fee49 = t334;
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
    *(uint8_t*)0x7fff001fee77 = t335;
    *(uint8_t*)0x7fff001fee76 = t336;
    *(uint8_t*)0x7fff001fee75 = t337;
    *(uint8_t*)0x7fff001fee74 = t338;
    *(uint8_t*)0x7fff001fee73 = t339;
    *(uint8_t*)0x7fff001fee72 = t340;
    *(uint8_t*)0x7fff001fee71 = t341;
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
    *(uint8_t*)0x7fff001fee97 = t342;
    *(uint8_t*)0x7fff001fee96 = t343;
    *(uint8_t*)0x7fff001fee95 = t344;
    *(uint8_t*)0x7fff001fee94 = t345;
    *(uint8_t*)0x7fff001fee93 = t346;
    *(uint8_t*)0x7fff001fee92 = t347;
    *(uint8_t*)0x7fff001fee91 = t348;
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
    *(uint8_t*)0x7fff001feecf = t349;
    *(uint8_t*)0x7fff001feece = t350;
    *(uint8_t*)0x7fff001feecd = t351;
    *(uint8_t*)0x7fff001feecc = t352;
    *(uint8_t*)0x7fff001feecb = t353;
    *(uint8_t*)0x7fff001feeca = t354;
    *(uint8_t*)0x7fff001feec9 = t355;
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
    *(uint8_t*)0x7fff001fee27 = t356;
    *(uint8_t*)0x7fff001fee26 = t357;
    *(uint8_t*)0x7fff001fee25 = t358;
    *(uint8_t*)0x7fff001fee24 = t359;
    *(uint8_t*)0x7fff001fee23 = t360;
    *(uint8_t*)0x7fff001fee22 = t361;
    *(uint8_t*)0x7fff001fee21 = t362;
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
    *(uint8_t*)0x7fff001fef2f = t363;
    *(uint8_t*)0x7fff001fef2e = t364;
    *(uint8_t*)0x7fff001fef2d = t365;
    *(uint8_t*)0x7fff001fef2c = t366;
    *(uint8_t*)0x7fff001fef2b = t367;
    *(uint8_t*)0x7fff001fef2a = t368;
    *(uint8_t*)0x7fff001fef29 = t369;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t370;
    *(uint8_t*)0x7fff001fef3e = t371;
    *(uint8_t*)0x7fff001fef3d = t372;
    *(uint8_t*)0x7fff001fef3c = t373;
    *(uint8_t*)0x7fff001fef3b = t374;
    *(uint8_t*)0x7fff001fef3a = t375;
    *(uint8_t*)0x7fff001fef39 = t376;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t377;
    *(uint8_t*)0x7fff001fef46 = t378;
    *(uint8_t*)0x7fff001fef45 = t379;
    *(uint8_t*)0x7fff001fef44 = t380;
    *(uint8_t*)0x7fff001fef43 = t381;
    *(uint8_t*)0x7fff001fef42 = t382;
    *(uint8_t*)0x7fff001fef41 = t383;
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
    *(uint8_t*)0x7fff001fef67 = t384;
    *(uint8_t*)0x7fff001fef66 = t385;
    *(uint8_t*)0x7fff001fef65 = t386;
    *(uint8_t*)0x7fff001fef64 = t387;
    *(uint8_t*)0x7fff001fef63 = t388;
    *(uint8_t*)0x7fff001fef62 = t389;
    *(uint8_t*)0x7fff001fef61 = t390;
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
    *(uint8_t*)0x7fff001fef97 = t391;
    *(uint8_t*)0x7fff001fef96 = t392;
    *(uint8_t*)0x7fff001fef95 = t393;
    *(uint8_t*)0x7fff001fef94 = t394;
    *(uint8_t*)0x7fff001fef93 = t395;
    *(uint8_t*)0x7fff001fef92 = t396;
    *(uint8_t*)0x7fff001fef91 = t397;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t398;
    *(uint8_t*)0x7fff001fef9e = t399;
    *(uint8_t*)0x7fff001fef9d = t400;
    *(uint8_t*)0x7fff001fef9c = t401;
    *(uint8_t*)0x7fff001fef9b = t402;
    *(uint8_t*)0x7fff001fef9a = t403;
    *(uint8_t*)0x7fff001fef99 = t404;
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
    *(uint8_t*)0x7fff001fefb7 = t405;
    *(uint8_t*)0x7fff001fefb6 = t406;
    *(uint8_t*)0x7fff001fefb5 = t407;
    *(uint8_t*)0x7fff001fefb4 = t408;
    *(uint8_t*)0x7fff001fefb3 = t409;
    *(uint8_t*)0x7fff001fefb2 = t410;
    *(uint8_t*)0x7fff001fefb1 = t411;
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

    // 0x14040f7a1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14142bd2f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14142bd3d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14142bd52: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14095df48: push rbp
    *(uint8_t*)0x7fff001fee37 = t384;
    *(uint8_t*)0x7fff001fee36 = t385;
    *(uint8_t*)0x7fff001fee35 = t386;
    *(uint8_t*)0x7fff001fee34 = t387;
    *(uint8_t*)0x7fff001fee33 = t388;
    *(uint8_t*)0x7fff001fee32 = t389;
    *(uint8_t*)0x7fff001fee31 = t390;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14095df7a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x40e343fe7aefc789;

    // 0x14095df8d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x40e343fe7aefc78a;

    // 0x14095df97: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2849;

    // 0x14095dfa7: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x57a04f382f659a90;

    // 0x14095dfad: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x14095dfc2: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x57a04f382f659a8f;

    // 0x14095dfce: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2904;

    // 0x14095e007: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0xd5;
    *(uint8_t*)0x7fff001fee16 = 0x58;
    *(uint8_t*)0x7fff001fee15 = 0xf4;
    *(uint8_t*)0x7fff001fee14 = 0x52;
    *(uint8_t*)0x7fff001fee13 = 0x47;
    *(uint8_t*)0x7fff001fee12 = 0x17;
    *(uint8_t*)0x7fff001fee11 = 0x98;
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x14095e00b: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x2a537d78a590f9d2;

    // 0x14095e015: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2990;

    // 0x14095e051: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x14095e058: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2890;

    // 0x14095e0e2: cmp rcx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14095e11d: cmp r10, r11
    *(bytes<0>*)<sym> = v3143;

    // 0x14095e124: cmp rsi, r11
    *(bytes<0>*)<sym> = v3174;

    // 0x14095e145: cmp rbx, r9
    *(bytes<0>*)<sym> = v3229;

    // 0x14095e158: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3444;

    // 0x14095e16b: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xe5;
    *(uint8_t*)0x7fff001fed5e = 0xed;
    *(uint8_t*)0x7fff001fed5d = 0x4c;
    *(uint8_t*)0x7fff001fed5c = 0xf;
    *(uint8_t*)0x7fff001fed5b = 0x95;
    *(uint8_t*)0x7fff001fed5a = 0x73;
    *(uint8_t*)0x7fff001fed59 = 0x40;
    *(uint64_t*)0x7fff001fed58 = v3472;

    // 0x14095e255: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t412;
    *(uint8_t*)0x7fff001fed7e = t413;
    *(uint8_t*)0x7fff001fed7d = t414;
    *(uint8_t*)0x7fff001fed7c = t415;
    *(uint8_t*)0x7fff001fed7b = t416;
    *(uint8_t*)0x7fff001fed7a = t417;
    *(uint8_t*)0x7fff001fed79 = t418;
    *(uint64_t*)0x7fff001fed78 = v3540;

    // 0x14095e2be: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x9;
    *(uint8_t*)0x7fff001fedbe = 0x65;
    *(uint8_t*)0x7fff001fedbd = 0x6e;
    *(uint8_t*)0x7fff001fedbc = 0x21;
    *(uint8_t*)0x7fff001fedbb = 0x5;
    *(uint8_t*)0x7fff001fedba = 0xe3;
    *(uint8_t*)0x7fff001fedb9 = 0xf1;
    *(uint64_t*)0x7fff001fedb8 = v3864;

    // 0x14095e2ca: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t419;
    *(uint8_t*)0x7fff001fedfe = t420;
    *(uint8_t*)0x7fff001fedfd = t421;
    *(uint8_t*)0x7fff001fedfc = t422;
    *(uint8_t*)0x7fff001fedfb = t423;
    *(uint8_t*)0x7fff001fedfa = t424;
    *(uint8_t*)0x7fff001fedf9 = t425;
    *(uint64_t*)0x7fff001fedf8 = v3879;

    // 0x14095e2d9: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t426;
    *(uint8_t*)0x7fff001fed6e = t427;
    *(uint8_t*)0x7fff001fed6d = t428;
    *(uint8_t*)0x7fff001fed6c = t429;
    *(uint8_t*)0x7fff001fed6b = t430;
    *(uint8_t*)0x7fff001fed6a = t431;
    *(uint8_t*)0x7fff001fed69 = t432;
    *(uint64_t*)0x7fff001fed68 = v3894;

    // 0x14095e2ee: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t433;
    *(uint8_t*)0x7fff001fedce = t434;
    *(uint8_t*)0x7fff001fedcd = t435;
    *(uint8_t*)0x7fff001fedcc = t436;
    *(uint8_t*)0x7fff001fedcb = t437;
    *(uint8_t*)0x7fff001fedca = t438;
    *(uint8_t*)0x7fff001fedc9 = t439;
    *(uint64_t*)0x7fff001fedc8 = v3909;

    // 0x14095e2f9: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t440;
    *(uint8_t*)0x7fff001fed56 = t441;
    *(uint8_t*)0x7fff001fed55 = t442;
    *(uint8_t*)0x7fff001fed54 = t443;
    *(uint8_t*)0x7fff001fed53 = t444;
    *(uint8_t*)0x7fff001fed52 = t445;
    *(uint8_t*)0x7fff001fed51 = t446;
    *(uint64_t*)0x7fff001fed50 = v3922;

    // 0x14095e307: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x25;
    *(uint8_t*)0x7fff001fed76 = 0xa2;
    *(uint8_t*)0x7fff001fed75 = 0x4d;
    *(uint8_t*)0x7fff001fed74 = 0x1b;
    *(uint8_t*)0x7fff001fed73 = 0x42;
    *(uint8_t*)0x7fff001fed72 = 0x9f;
    *(uint8_t*)0x7fff001fed71 = 0xf5;
    *(uint64_t*)0x7fff001fed70 = v3935;

    // 0x14095e318: mov qword ptr [rcx + rdx], r8
    *(uint8_t*)0x7fff001ff00f = 0xe5;
    *(uint8_t*)0x7fff001ff00e = 0xed;
    *(uint8_t*)0x7fff001ff00d = 0x4c;
    *(uint8_t*)0x7fff001ff00c = 0xf;
    *(uint8_t*)0x7fff001ff00b = 0x95;
    *(uint8_t*)0x7fff001ff00a = 0x73;
    *(uint8_t*)0x7fff001ff009 = 0x40;
    *(uint64_t*)0x7fff001ff008 = v3532;

    // 0x14095e332: cmp r14, rcx
    *(bytes<0>*)<sym> = t447;

    // 0x14095e35d: and edx, ebx
    *(bytes<0>*)<sym> = t448;

    // 0x14095e42b: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x96;

    // 0x14095e437: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4288;

    // 0x14095e484: and ecx, ebx
    *(bytes<0>*)<sym> = t449;

    // 0x14095e486: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t450;
    *(uint8_t*)0x7fff001fee26 = t451;
    *(uint8_t*)0x7fff001fee25 = t452;
    *(uint8_t*)0x7fff001fee24 = t453;
    *(uint8_t*)0x7fff001fee23 = t454;
    *(uint8_t*)0x7fff001fee22 = t455;
    *(uint8_t*)0x7fff001fee21 = t456;
    *(uint64_t*)0x7fff001fee20 = v4389;

    // 0x14095e494: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t457;
    *(uint8_t*)0x7fff001fed66 = t458;
    *(uint8_t*)0x7fff001fed65 = t459;
    *(uint8_t*)0x7fff001fed64 = t460;
    *(uint8_t*)0x7fff001fed63 = t461;
    *(uint8_t*)0x7fff001fed62 = t462;
    *(uint8_t*)0x7fff001fed61 = t463;
    *(uint64_t*)0x7fff001fed60 = v4418;

    // 0x14095e548: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t464;
    *(uint8_t*)0x7fff001fed8e = t465;
    *(uint8_t*)0x7fff001fed8d = t466;
    *(uint8_t*)0x7fff001fed8c = t467;
    *(uint8_t*)0x7fff001fed8b = t468;
    *(uint8_t*)0x7fff001fed8a = t469;
    *(uint8_t*)0x7fff001fed89 = t470;
    *(uint64_t*)0x7fff001fed88 = v4627;

    // 0x14095e569: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t471;
    *(uint8_t*)0x7fff001fed96 = t472;
    *(uint8_t*)0x7fff001fed95 = t473;
    *(uint8_t*)0x7fff001fed94 = t474;
    *(uint8_t*)0x7fff001fed93 = t475;
    *(uint8_t*)0x7fff001fed92 = t476;
    *(uint8_t*)0x7fff001fed91 = t477;
    *(uint64_t*)0x7fff001fed90 = v4667;

    // 0x14095e57d: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t478;
    *(uint8_t*)0x7fff001feda6 = t479;
    *(uint8_t*)0x7fff001feda5 = t480;
    *(uint8_t*)0x7fff001feda4 = t481;
    *(uint8_t*)0x7fff001feda3 = t482;
    *(uint8_t*)0x7fff001feda2 = t483;
    *(uint8_t*)0x7fff001feda1 = t484;
    *(uint64_t*)0x7fff001feda0 = v3877;

    // 0x14095e5b6: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t485;
    *(uint8_t*)0x7fff001fed9e = t486;
    *(uint8_t*)0x7fff001fed9d = t487;
    *(uint8_t*)0x7fff001fed9c = t488;
    *(uint8_t*)0x7fff001fed9b = t489;
    *(uint8_t*)0x7fff001fed9a = t490;
    *(uint8_t*)0x7fff001fed99 = t491;
    *(uint64_t*)0x7fff001fed98 = v4758;

    // 0x14095e5d7: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4799;

    // 0x14095e5ed: and r10d, edx
    *(bytes<0>*)<sym> = t492;

    // 0x14095e5f3: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t493;
    *(uint8_t*)0x7fff001fee0e = t494;
    *(uint8_t*)0x7fff001fee0d = t495;
    *(uint8_t*)0x7fff001fee0c = t496;
    *(uint8_t*)0x7fff001fee0b = t497;
    *(uint8_t*)0x7fff001fee0a = t498;
    *(uint8_t*)0x7fff001fee09 = t499;
    *(uint64_t*)0x7fff001fee08 = v4842;

    // 0x14095e626: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t500;
    *(uint8_t*)0x7fff001fed86 = t501;
    *(uint8_t*)0x7fff001fed85 = t502;
    *(uint8_t*)0x7fff001fed84 = t503;
    *(uint8_t*)0x7fff001fed83 = t504;
    *(uint8_t*)0x7fff001fed82 = t505;
    *(uint8_t*)0x7fff001fed81 = t506;
    *(uint64_t*)0x7fff001fed80 = v4913;

    // 0x14095e710: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5181;

    // 0x14095e75e: cmp r13, rcx
    *(bytes<0>*)<sym> = t507;

    // 0x14095e78a: movzx ecx, r10b
    *(bytes<0>*)<sym> = t508;
    *(bytes<0>*)<sym> = t509;

    // 0x14095e78e: and r11d, ecx
    *(bytes<0>*)<sym> = t510;

    // 0x14095e7cf: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t511;
    *(uint8_t*)0x7fff001fedae = t512;
    *(uint8_t*)0x7fff001fedad = t513;
    *(uint8_t*)0x7fff001fedac = t514;
    *(uint8_t*)0x7fff001fedab = t515;
    *(uint8_t*)0x7fff001fedaa = t516;
    *(uint8_t*)0x7fff001feda9 = t517;
    *(uint64_t*)0x7fff001feda8 = v5433;

    // 0x14095e7f4: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t518;
    *(uint8_t*)0x7fff001fee1e = t519;
    *(uint8_t*)0x7fff001fee1d = t520;
    *(uint8_t*)0x7fff001fee1c = t521;
    *(uint8_t*)0x7fff001fee1b = t522;
    *(uint8_t*)0x7fff001fee1a = t523;
    *(uint8_t*)0x7fff001fee19 = t524;
    *(uint64_t*)0x7fff001fee18 = v5336;

    // 0x14095e81b: or esi, r10d
    *(bytes<0>*)<sym> = t525;

    // 0x14095e82d: movzx r15d, bl
    *(bytes<0>*)<sym> = t526;
    *(bytes<0>*)<sym> = t527;

    // 0x14095e831: and r15d, esi
    *(bytes<0>*)<sym> = t528;

    // 0x14095e86a: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t529;
    *(uint8_t*)0x7fff001fedfe = t530;
    *(uint8_t*)0x7fff001fedfd = t531;
    *(uint8_t*)0x7fff001fedfc = t532;
    *(uint8_t*)0x7fff001fedfb = t533;
    *(uint8_t*)0x7fff001fedfa = t534;
    *(uint8_t*)0x7fff001fedf9 = t535;
    *(uint64_t*)0x7fff001fedf8 = v5633;

    // 0x14095e871: movzx ecx, bl
    *(bytes<0>*)<sym> = t536;
    *(bytes<0>*)<sym> = t537;

    // 0x14095e87a: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t538;
    *(uint8_t*)0x7fff001fee06 = t539;
    *(uint8_t*)0x7fff001fee05 = t540;
    *(uint8_t*)0x7fff001fee04 = t541;
    *(uint8_t*)0x7fff001fee03 = t542;
    *(uint8_t*)0x7fff001fee02 = t543;
    *(uint8_t*)0x7fff001fee01 = t544;
    *(uint64_t*)0x7fff001fee00 = v5651;

    // 0x14095e8ad: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t545;
    *(uint8_t*)0x7fff001fedee = t546;
    *(uint8_t*)0x7fff001feded = t547;
    *(uint8_t*)0x7fff001fedec = t548;
    *(uint8_t*)0x7fff001fedeb = t549;
    *(uint8_t*)0x7fff001fedea = t550;
    *(uint8_t*)0x7fff001fede9 = t551;
    *(uint64_t*)0x7fff001fede8 = v5725;

    // 0x14095e8d9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t552;
    *(uint8_t*)0x7fff001fedf6 = t553;
    *(uint8_t*)0x7fff001fedf5 = t554;
    *(uint8_t*)0x7fff001fedf4 = t555;
    *(uint8_t*)0x7fff001fedf3 = t556;
    *(uint8_t*)0x7fff001fedf2 = t557;
    *(uint8_t*)0x7fff001fedf1 = t558;
    *(uint64_t*)0x7fff001fedf0 = v5792;

    // 0x14095e908: mov eax, edx
    *(bytes<0>*)<sym> = t559;

    // 0x14095e90a: and eax, ecx
    *(bytes<0>*)<sym> = t560;

    // 0x14095e90c: add eax, eax
    *(bytes<0>*)<sym> = t561;

    // 0x14095e90e: lea ebx, [rdx + rcx]
    *(bytes<0>*)<sym> = t562;

    // 0x14095e917: and ebx, r9d
    *(bytes<0>*)<sym> = t563;

    // 0x14095e91a: neg eax
    *(bytes<0>*)<sym> = t564;

    // 0x14095e91c: lea r10d, [rdx + rax]
    *(bytes<0>*)<sym> = t565;

    // 0x14095e920: add r10d, 0x11f8242
    *(bytes<0>*)<sym> = t566;

    // 0x14095e927: and r10d, r9d
    *(bytes<0>*)<sym> = t567;

    // 0x14095e938: and r13d, 0x1f2cc50
    *(bytes<0>*)<sym> = t568;

    // 0x14095e942: cmp ebx, ecx
    *(bytes<0>*)<sym> = t569;

    // 0x14095e94a: cmp r10d, ebx
    *(bytes<0>*)<sym> = t570;

    // 0x14095e951: add eax, r8d
    *(bytes<0>*)<sym> = t571;

    // 0x14095e959: add ecx, eax
    *(bytes<0>*)<sym> = t572;

    // 0x14095e95d: and ebx, r9d
    *(bytes<0>*)<sym> = t573;

    // 0x14095e960: sub ecx, r13d
    *(bytes<0>*)<sym> = t574;

    // 0x14095e963: sub ecx, edi
    *(bytes<0>*)<sym> = t575;

    // 0x14095e965: and r9d, ecx
    *(bytes<0>*)<sym> = t576;

    // 0x14095e97a: and edx, 0x16
    *(bytes<0>*)<sym> = t577;

    // 0x14095e97f: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = t578;

    // 0x14095e987: and ecx, r8d
    *(bytes<0>*)<sym> = t579;

    // 0x14095e992: cmp ebx, r8d
    *(bytes<0>*)<sym> = t580;

    // 0x14095e998: or eax, ecx
    *(bytes<0>*)<sym> = t581;

    // 0x14095e99c: or r13d, edi
    *(bytes<0>*)<sym> = t582;

    // 0x14095e9a2: and ecx, edi
    *(bytes<0>*)<sym> = t583;

    // 0x14095e9a6: cmp r9d, ebx
    *(bytes<0>*)<sym> = t584;

    // 0x14095e9b4: mov qword ptr [r8], rbx
    *(uint8_t*)0x7fff001fee47 = t585;
    *(uint8_t*)0x7fff001fee46 = t586;
    *(uint8_t*)0x7fff001fee45 = t587;
    *(uint8_t*)0x7fff001fee44 = t588;
    *(uint8_t*)0x7fff001fee43 = t589;
    *(uint8_t*)0x7fff001fee42 = t590;
    *(uint8_t*)0x7fff001fee41 = t591;
    *(uint64_t*)0x7fff001fee40 = v6164;

    // 0x14095e9b7: mov qword ptr [r8 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t592;
    *(uint8_t*)0x7fff001fee4e = t593;
    *(uint8_t*)0x7fff001fee4d = t594;
    *(uint8_t*)0x7fff001fee4c = t595;
    *(uint8_t*)0x7fff001fee4b = t596;
    *(uint8_t*)0x7fff001fee4a = t597;
    *(uint8_t*)0x7fff001fee49 = t598;
    *(uint64_t*)0x7fff001fee48 = v5575;

    // 0x14095e9bb: mov qword ptr [r8 + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t599;
    *(uint8_t*)0x7fff001fee76 = t600;
    *(uint8_t*)0x7fff001fee75 = t601;
    *(uint8_t*)0x7fff001fee74 = t602;
    *(uint8_t*)0x7fff001fee73 = t603;
    *(uint8_t*)0x7fff001fee72 = t604;
    *(uint8_t*)0x7fff001fee71 = t605;
    *(uint64_t*)0x7fff001fee70 = v5688;

    // 0x14095e9c3: mov qword ptr [r8 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t606;
    *(uint8_t*)0x7fff001fef36 = t607;
    *(uint8_t*)0x7fff001fef35 = t608;
    *(uint8_t*)0x7fff001fef34 = t609;
    *(uint8_t*)0x7fff001fef33 = t610;
    *(uint8_t*)0x7fff001fef32 = t611;
    *(uint8_t*)0x7fff001fef31 = t612;
    *(uint64_t*)0x7fff001fef30 = v6199;

    // 0x14095e9ca: mov qword ptr [r8 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t613;
    *(uint8_t*)0x7fff001fef46 = t614;
    *(uint8_t*)0x7fff001fef45 = t615;
    *(uint8_t*)0x7fff001fef44 = t616;
    *(uint8_t*)0x7fff001fef43 = t617;
    *(uint8_t*)0x7fff001fef42 = t618;
    *(uint8_t*)0x7fff001fef41 = t619;
    *(uint64_t*)0x7fff001fef40 = v5843;

    // 0x14095e9d8: or edi, ecx
    *(bytes<0>*)<sym> = t620;

    // 0x14095e9da: or edi, edx
    *(bytes<0>*)<sym> = t621;

    // 0x14095e9dc: add eax, r11d
    *(bytes<0>*)<sym> = t622;

    // 0x14095e9df: sub eax, edi
    *(bytes<0>*)<sym> = t623;

    // 0x14095e9ee: add eax, 0x20b
    *(bytes<0>*)<sym> = t624;

    // 0x14095ea22: mov qword ptr [r8 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t625;
    *(uint8_t*)0x7fff001fef9e = t626;
    *(uint8_t*)0x7fff001fef9d = t627;
    *(uint8_t*)0x7fff001fef9c = t628;
    *(uint8_t*)0x7fff001fef9b = t629;
    *(uint8_t*)0x7fff001fef9a = t630;
    *(uint8_t*)0x7fff001fef99 = t631;
    *(uint64_t*)0x7fff001fef98 = v6346;

    // 0x14095ea64: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t632;
    *(uint8_t*)0x7fff001fefb6 = t633;
    *(uint8_t*)0x7fff001fefb5 = t634;
    *(uint8_t*)0x7fff001fefb4 = t635;
    *(uint8_t*)0x7fff001fefb3 = t636;
    *(uint8_t*)0x7fff001fefb2 = t637;
    *(uint8_t*)0x7fff001fefb1 = t638;
    *(uint64_t*)0x7fff001fefb0 = v6435;

    // 0x14095eab2: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t639;
    *(uint8_t*)0x7fff001fefde = t640;
    *(uint8_t*)0x7fff001fefdd = t641;
    *(uint8_t*)0x7fff001fefdc = t642;
    *(uint8_t*)0x7fff001fefdb = t643;
    *(uint8_t*)0x7fff001fefda = t644;
    *(uint8_t*)0x7fff001fefd9 = t645;
    *(uint64_t*)0x7fff001fefd8 = v6511;

    // 0x14095eae9: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t646;
    *(uint8_t*)0x7fff001fefe6 = t647;
    *(uint8_t*)0x7fff001fefe5 = t648;
    *(uint8_t*)0x7fff001fefe4 = t649;
    *(uint8_t*)0x7fff001fefe3 = t650;
    *(uint8_t*)0x7fff001fefe2 = t651;
    *(uint8_t*)0x7fff001fefe1 = t652;
    *(uint64_t*)0x7fff001fefe0 = v6564;

    // 0x1403f8190: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x81;
    *(uint64_t*)0x7fff001fee38 = 0x1403f8195;

    // 0x1403f819d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x81;
    *(uint64_t*)0x7fff001feff8 = 0x1403f81a1;

    // 0xe5ed4c0f957340ae: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t653;
    *(uint8_t*)0xe5ed4c0f957340ae = t653;

    // 0xe5ed4c0f957340b0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t654;
    *(uint8_t*)0xe5ed4c0f957340ae = t654;

    // 0xe5ed4c0f957340b2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t655;
    *(uint8_t*)0xe5ed4c0f957340ae = t655;

    // 0xe5ed4c0f957340b4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t656;
    *(uint8_t*)0xe5ed4c0f957340ae = t656;

    // 0xe5ed4c0f957340b6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t657;
    *(uint8_t*)0xe5ed4c0f957340ae = t657;

    // 0xe5ed4c0f957340b8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t658;
    *(uint8_t*)0xe5ed4c0f957340ae = t658;

    // 0xe5ed4c0f957340ba: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t659;
    *(uint8_t*)0xe5ed4c0f957340ae = t659;

    // 0xe5ed4c0f957340bc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t660;
    *(uint8_t*)0xe5ed4c0f957340ae = t660;

    // 0xe5ed4c0f957340be: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t661;
    *(uint8_t*)0xe5ed4c0f957340ae = t661;

    // 0xe5ed4c0f957340c0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t662;
    *(uint8_t*)0xe5ed4c0f957340ae = t662;

    // 0xe5ed4c0f957340c2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t663;
    *(uint8_t*)0xe5ed4c0f957340ae = t663;

    // 0xe5ed4c0f957340c4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t664;
    *(uint8_t*)0xe5ed4c0f957340ae = t664;

    // 0xe5ed4c0f957340c6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t665;
    *(uint8_t*)0xe5ed4c0f957340ae = t665;

    // 0xe5ed4c0f957340c8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t666;
    *(uint8_t*)0xe5ed4c0f957340ae = t666;

    // 0xe5ed4c0f957340ca: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t667;
    *(uint8_t*)0xe5ed4c0f957340ae = t667;

    // 0xe5ed4c0f957340cc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t668;
    *(uint8_t*)0xe5ed4c0f957340ae = t668;

    // 0xe5ed4c0f957340ce: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t669;
    *(uint8_t*)0xe5ed4c0f957340ae = t669;

    // 0xe5ed4c0f957340d0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t670;
    *(uint8_t*)0xe5ed4c0f957340ae = t670;

    // 0xe5ed4c0f957340d2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t671;
    *(uint8_t*)0xe5ed4c0f957340ae = t671;

    // 0xe5ed4c0f957340d4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t672;
    *(uint8_t*)0xe5ed4c0f957340ae = t672;

    // 0xe5ed4c0f957340d6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t673;
    *(uint8_t*)0xe5ed4c0f957340ae = t673;

    // 0xe5ed4c0f957340d8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t674;
    *(uint8_t*)0xe5ed4c0f957340ae = t674;

    // 0xe5ed4c0f957340da: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t675;
    *(uint8_t*)0xe5ed4c0f957340ae = t675;

    // 0xe5ed4c0f957340dc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t676;
    *(uint8_t*)0xe5ed4c0f957340ae = t676;

    // 0xe5ed4c0f957340de: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t677;
    *(uint8_t*)0xe5ed4c0f957340ae = t677;

    // 0xe5ed4c0f957340e0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t678;
    *(uint8_t*)0xe5ed4c0f957340ae = t678;

    // 0xe5ed4c0f957340e2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t679;
    *(uint8_t*)0xe5ed4c0f957340ae = t679;

    // 0xe5ed4c0f957340e4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t680;
    *(uint8_t*)0xe5ed4c0f957340ae = t680;

    // 0xe5ed4c0f957340e6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t681;
    *(uint8_t*)0xe5ed4c0f957340ae = t681;

    // 0xe5ed4c0f957340e8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t682;
    *(uint8_t*)0xe5ed4c0f957340ae = t682;

    // 0xe5ed4c0f957340ea: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t683;
    *(uint8_t*)0xe5ed4c0f957340ae = t683;

    // 0xe5ed4c0f957340ec: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t684;
    *(uint8_t*)0xe5ed4c0f957340ae = t684;

    // 0xe5ed4c0f957340ee: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t685;
    *(uint8_t*)0xe5ed4c0f957340ae = t685;

    // 0xe5ed4c0f957340f0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t686;
    *(uint8_t*)0xe5ed4c0f957340ae = t686;

    // 0xe5ed4c0f957340f2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t687;
    *(uint8_t*)0xe5ed4c0f957340ae = t687;

    // 0xe5ed4c0f957340f4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t688;
    *(uint8_t*)0xe5ed4c0f957340ae = t688;

    // 0xe5ed4c0f957340f6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t689;
    *(uint8_t*)0xe5ed4c0f957340ae = t689;

    // 0xe5ed4c0f957340f8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t690;
    *(uint8_t*)0xe5ed4c0f957340ae = t690;

    // 0xe5ed4c0f957340fa: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t691;
    *(uint8_t*)0xe5ed4c0f957340ae = t691;

    // 0xe5ed4c0f957340fc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t692;
    *(uint8_t*)0xe5ed4c0f957340ae = t692;

    // 0xe5ed4c0f957340fe: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t693;
    *(uint8_t*)0xe5ed4c0f957340ae = t693;

    // 0xe5ed4c0f95734100: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t694;
    *(uint8_t*)0xe5ed4c0f957340ae = t694;

    // 0xe5ed4c0f95734102: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t695;
    *(uint8_t*)0xe5ed4c0f957340ae = t695;
```
