# Devirtualized pseudocode — chain driver_14045ab1b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045ab1b` |
| seed | `0x526c842e99e64f7e` |
| insns_emulated | `3717` |
| expected_insns | `1033` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5083e416917f9896` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1015 |
| raw mem_writes | 6312 |
| stmts after lifting | 2229 |
| constant-only writes before fold | 1133 |
| constant-only writes after fold  | 1133 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 607 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x5083e416917f8458
   rcx = 0x9f57b08cb2b853a0
   rdx = 0xc9d87022f00c6780
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x5083e416917f9898
```

## CSE common sub-expressions

```
    t1 = (v3272 - v3259)
    t2 = (v3282 + v3274)
    t3 = (v3274 + v2049)
    t4 = (v3498 ^ v3496)
    t5 = (v3500 * v3496)
    t6 = (v3511 >> 0x3c)
    t7 = (v3520 >> 0x2c)
    t8 = zext<?>(v3531)
    t9 = (v3524 >> (zext<64>(extract<7:0>(v3513)) & 0x3f))
   t10 = (v3534 ^ v3507)
   t11 = (v3541 * v3496)
   t12 = (v3554 ^ v3552)
   t13 = (v3556 * v3552)
   t14 = (v3567 >> 0x3c)
   t15 = (v3576 >> 0x2c)
   t16 = zext<?>(v3587)
   t17 = (v3580 >> (zext<64>(extract<7:0>(v3569)) & 0x3f))
   t18 = (v3590 ^ v3563)
   t19 = (v3597 * v3552)
   t20 = (v3604 ^ v3548)
   t21 = (v3615 ^ v3608)
   t22 = (v3626 ^ v3624)
   t23 = (v3628 * v3624)
   t24 = (v3639 >> 0x3c)
   t25 = (v3648 >> 0x2c)
   t26 = zext<?>(v3659)
   t27 = (v3652 >> (zext<64>(extract<7:0>(v3641)) & 0x3f))
   t28 = (v3662 ^ v3635)
   t29 = (v3669 * v3624)
   t30 = (v3676 ^ v3548)
   t31 = (v3687 ^ v3680)
   t32 = (v3689 | v3617)
   t33 = concat(0x0, ((v3712 == 1) ? 0x1 : 0x0))
   t34 = (v3718 ^ v3716)
   t35 = (v3720 * v3716)
   t36 = (v3731 >> 0x3c)
   t37 = (v3740 >> 0x2c)
   t38 = zext<?>(v3755)
   t39 = (v3748 >> (zext<64>(extract<7:0>(v3733)) & 0x3f))
   t40 = (v3758 ^ v3727)
   t41 = (v3765 * v3716)
   t42 = (v3772 ^ v3548)
   t43 = concat(0x0, ((v3791 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v3797)
   t45 = (v3494 ^ v3818)
   t46 = (v3820 * v3818)
   t47 = (v3831 >> 0x3c)
   t48 = (v3840 >> 0x2c)
   t49 = zext<?>(v3851)
   t50 = (v3844 >> (zext<64>(extract<7:0>(v3833)) & 0x3f))
   t51 = (v3854 ^ v3827)
   t52 = (v3861 * v3818)
   t53 = (v3868 ^ v3548)
   t54 = (v3900 + v3892)
   t55 = (v3902 * v3805)
   t56 = (v4179 - v3935)
   t57 = (v4398 - v3935)
   t58 = (v4400 - v4189)
   t59 = (v4422 ^ v4420)
   t60 = (v4424 * v4420)
   t61 = (v4435 >> 0x3c)
   t62 = (v4444 >> 0x1a)
   t63 = zext<?>(v4455)
   t64 = (v4448 >> (zext<64>(extract<7:0>(v4437)) & 0x3f))
   t65 = (v4465 + v4408)
   t66 = (v4458 ^ v4431)
   t67 = (v4477 * v4420)
   t68 = (v4490 ^ v4488)
   t69 = (v4492 * v4488)
   t70 = (v4503 >> 0x3c)
   t71 = (v4512 >> 0x1a)
   t72 = zext<?>(v4523)
   t73 = (v4516 >> (zext<64>(extract<7:0>(v4505)) & 0x3f))
   t74 = (v4526 ^ v4499)
   t75 = (v4533 * v4488)
   t76 = (v4540 ^ v4484)
   t77 = (v4551 ^ v4544)
   t78 = (v4562 ^ v4560)
   t79 = (v4564 * v4560)
   t80 = (v4575 >> 0x3c)
   t81 = (v4584 >> 0x1a)
   t82 = zext<?>(v4595)
   t83 = (v4588 >> (zext<64>(extract<7:0>(v4577)) & 0x3f))
   t84 = (v4598 ^ v4571)
   t85 = (v4605 * v4560)
   t86 = (v4612 ^ v4484)
   t87 = (v4623 ^ v4616)
   t88 = (v4625 | v4553)
   t89 = concat(extract<63:8>(v4553), ((v4641 == 1) ? 0x1 : 0x0))
   t90 = concat(extract<63:8>(v4553), (((v4641 == 1) ? 0x1 : 0x0) & 0x1))
   t91 = (v4656 ^ v4652)
   t92 = (v4658 * v4652)
   t93 = (v4669 >> 0x3c)
   t94 = (v4678 >> 0x1a)
   t95 = zext<?>(v4693)
   t96 = (v4686 >> (zext<64>(extract<7:0>(v4671)) & 0x3f))
   t97 = (v4696 ^ v4665)
   t98 = (v4703 * v4652)
   t99 = (v4710 ^ v4484)
  t100 = concat(0x0, ((v4729 == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v4736)
  t102 = zext<?>(v4739)
  t103 = (v4762 ^ v4760)
  t104 = (v4764 * v4760)
  t105 = (v4775 >> 0x3c)
  t106 = (v4784 >> 0x1a)
  t107 = zext<?>(v4795)
  t108 = (v4788 >> (zext<64>(extract<7:0>(v4777)) & 0x3f))
  t109 = (v4798 ^ v4771)
  t110 = (v4805 * v4760)
  t111 = (v4812 ^ v4484)
  t112 = (v4834 - v3935)
  t113 = (v4836 - v4193)
  t114 = (v4882 + v4874)
  t115 = (v4884 * v4747)
  t116 = (v4896 + v3935)
  t117 = (v4909 + v4892)
  t118 = (v4919 - v4911)
  t119 = (v4933 ^ v4929)
  t120 = (v4935 * v4929)
  t121 = (v4946 >> 0x3c)
  t122 = (v4974 >> 0x20)
  t123 = zext<?>(v4985)
  t124 = (v4978 >> (zext<64>(extract<7:0>(v4948)) & 0x3f))
  t125 = (v4988 ^ v4942)
  t126 = (v5004 ^ v5002)
  t127 = (v5006 * v5002)
  t128 = (v5017 >> 0x3c)
  t129 = (v5026 >> 0x20)
  t130 = zext<?>(v5037)
  t131 = (v5030 >> (zext<64>(extract<7:0>(v5019)) & 0x3f))
  t132 = (v4995 * v4929)
  t133 = (v5040 ^ v5013)
  t134 = (v5051 * v5002)
  t135 = (v5058 ^ v5047)
  t136 = (v4654 ^ v5069)
  t137 = (v5071 * v5069)
  t138 = (v5082 >> 0x3c)
  t139 = (v5091 >> 0x20)
  t140 = zext<?>(v5102)
  t141 = (v5095 >> (zext<64>(extract<7:0>(v5084)) & 0x3f))
  t142 = (v5112 ^ v5062)
  t143 = (v5105 ^ v5078)
  t144 = (v5121 * v5069)
  t145 = (v5128 ^ v5047)
  t146 = (v5139 ^ v5132)
  t147 = (v5141 | v5114)
  t148 = concat(extract<63:8>(v5176), ((v5181 == 1) ? 0x1 : 0x0))
  t149 = concat(extract<63:8>(v5176), (((v5181 == 1) ? 0x1 : 0x0) & 0x1))
  t150 = (v5194 ^ v5192)
  t151 = (v5207 * v5192)
  t152 = (v5218 >> 0x3c)
  t153 = (v5227 >> 0x20)
  t154 = zext<?>(v5238)
  t155 = (v5231 >> (zext<64>(extract<7:0>(v5220)) & 0x3f))
  t156 = (v5241 ^ v5214)
  t157 = (v5248 * v5192)
  t158 = (v5255 ^ v5047)
  t159 = concat(0x0, ((v5274 == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v5281)
  t161 = zext<?>(v5284)
  t162 = (v4931 ^ v5305)
  t163 = (v5307 * v5305)
  t164 = (v5318 >> 0x3c)
  t165 = (v5327 >> 0x20)
  t166 = zext<?>(v5338)
  t167 = (v5331 >> (zext<64>(extract<7:0>(v5320)) & 0x3f))
  t168 = (v5341 ^ v5314)
  t169 = (v5348 * v5305)
  t170 = (v5355 ^ v5047)
  t171 = (v5359 - v3935)
  t172 = (v5366 - v4193)
  t173 = (v5382 - v4892)
  t174 = (v5390 - v5172)
  t175 = (v5406 + v5398)
  t176 = (v3935 + v5418)
  t177 = (v5431 + v4896)
  t178 = (v5439 + v4892)
  t179 = (v5447 + v5172)
  t180 = (v5463 + v5455)
  t181 = (v5408 * v5292)
  t182 = (v5465 + v5473)
  t183 = (v5968 - v6112)
  t184 = (v6148 * v6141)
  t185 = (v6156 + v6112)
  t186 = zext<?>(v6183)
  t187 = zext<?>(v6186)
  t188 = zext<?>(v6194)
  t189 = zext<?>(v6205)
  t190 = zext<?>(v6208)
  t191 = zext<?>(v6216)
  t192 = zext<?>(v6225)
  t193 = zext<?>(v6234)
  t194 = zext<?>(v6243)
  t195 = (v6251 >> 0x1e)
  t196 = (v6260 >> 0x1d)
  t197 = zext<?>(v6269)
  t198 = concat(0x0, ((v6286 == 1) ? 0x1 : 0x0))
  t199 = concat(0x0, (((~(v6303) & ~(v6307)) == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v6311)
  t201 = zext<?>(v6322)
  t202 = zext<?>(v6327)
  t203 = zext<?>(v6335)
  t204 = zext<?>(v6344)
  t205 = zext<?>(v6353)
  t206 = (v6345 << 0x1e)
  t207 = (v6244 | v6361)
  t208 = (v6375 >> 0x3c)
  t209 = (v6181 >> 0x3b)
  t210 = concat(extract<63:8>(v6384), (extract<7:0>(v6384) & 0xa))
  t211 = concat(extract<63:8>(v6312), ((v6403 == 1) ? 0x1 : 0x0))
  t212 = concat(0x0, (((v6286 == 1) ? 0x1 : 0x0) & ((v6403 == 1) ? 0x1 : 0x0)))
  t213 = concat(0x1e731b, ((v6416 == 1) ? 0x1 : 0x0))
  t214 = concat(0x1e731b, (((v6416 == 1) ? 0x1 : 0x0) | (((v6286 == 1) ? 0x1 : 0x0) & ((v6403 == 1) ? 0x1 : 0x0))))
  t215 = concat(extract<63:8>(v6328), (((~(v6433) & ~(v6437)) == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v6441)
  t217 = zext<?>(v6450)
  t218 = concat(extract<63:8>(v6451), ((v6464 == 1) ? 0x1 : 0x0))
  t219 = concat(0x0, ((((~(v6303) & ~(v6307)) == 1) ? 0x1 : 0x0) & ((v6464 == 1) ? 0x1 : 0x0)))
  t220 = concat(0x0, (((((~(v6303) & ~(v6307)) == 1) ? 0x1 : 0x0) & ((v6464 == 1) ? 0x1 : 0x0)) | (((~(v6433) & ~(v6437)) == 1) ? 0x1 : 0x0)))
  t221 = concat(0x0, ((((((~(v6303) & ~(v6307)) == 1) ? 0x1 : 0x0) & ((v6464 == 1) ? 0x1 : 0x0)) | (((~(v6433) & ~(v6437)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6384) & 0xa)))
  t222 = concat(0x1e731b, ((((v6416 == 1) ? 0x1 : 0x0) | (((v6286 == 1) ? 0x1 : 0x0) & ((v6403 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6377)))
  t223 = concat(0x1e731b, (((((v6416 == 1) ? 0x1 : 0x0) | (((v6286 == 1) ? 0x1 : 0x0) & ((v6403 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6377)) - ((((((~(v6303) & ~(v6307)) == 1) ? 0x1 : 0x0) & ((v6464 == 1) ? 0x1 : 0x0)) | (((~(v6433) & ~(v6437)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6384) & 0xa))))
  t224 = (v6368 & v6103)
  t225 = concat(0x1e731b, ((((((v6416 == 1) ? 0x1 : 0x0) | (((v6286 == 1) ? 0x1 : 0x0) & ((v6403 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6377)) - ((((((~(v6303) & ~(v6307)) == 1) ? 0x1 : 0x0) & ((v6464 == 1) ? 0x1 : 0x0)) | (((~(v6433) & ~(v6437)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6384) & 0xa))) + 0x5))
  t226 = zext<?>(v6521)
  t227 = (v6522 << 0x3c)
  t228 = (v6505 | v6524)
  t229 = (v6538 - v6531)
  t230 = concat(extract<63:8>(v6328), 0x6c)
  t231 = zext<?>(v6578)
  t232 = (v6540 * v6160)
  t233 = (v6597 + v6531)
  t234 = zext<?>(v6646)
  t235 = concat(extract<63:8>(v6328), 0x5a)
  t236 = zext<?>(v6805)
  t237 = zext<?>(v6870)
  t238 = (v6953 + v6955)
  t239 = (v6955 - v6980)
  t240 = (v6945 + v6999)
  t241 = (v6775 | v7015)
  t242 = (v7007 * v7017)
  t243 = (v7028 | v7030)
  t244 = (v7032 * v6725)
  t245 = (v6704 - v7039)
  t246 = (v6926 + v7043)
  t247 = (v7043 + v6913)
  t248 = (v7081 + v7073)
  t249 = (v7107 * v7015)
  t250 = -(v7115)
  t251 = (v7138 + v7130)
  t252 = (v7130 - v7148)
  t253 = (v7099 + v7152)
  t254 = (v7180 + v7172)
  t255 = (v7182 * v7190)
  t256 = (v7172 - v7192)
  t257 = (v7204 + v7196)
  t258 = (v7196 - v7216)
  t259 = (v7228 + v7220)
  t260 = (v7230 * v7238)
  t261 = (v7238 | v7214)
  t262 = (v7083 * v7190)
  t263 = (v7255 - v7039)
  t264 = (v7263 - v7251)
  t265 = (v7271 * v7244)
  t266 = (v7039 + v6710)
  t267 = (v7291 + v7251)
  t268 = (v7307 + v7299)
  t269 = (v7309 + v7279)
  t270 = (v7349 - v7342)
  t271 = (v7351 * v7359)
  t272 = (v7365 + v7342)
  t273 = (v7361 + v7367)
  t274 = (v7394 - v7342)
  t275 = (v7396 * v7359)
  t276 = (v7404 + v7367)
  t277 = (v7429 + v7024)
  t278 = (v7431 + v7439)
  t279 = (v7445 - v7441)
  t280 = (v7466 + v7447)
  t281 = (v7486 - v7443)
  t282 = (v7488 - v7482)
  t283 = (v7506 + v7504)
  t284 = (v7522 - v7443)
  t285 = (v7524 + v4816)
  t286 = (v7532 - v7482)
  t287 = (v7556 + v7548)
  t288 = (v7558 * v4740)
  t289 = (v7024 + v6980)
  t290 = (v7570 + v7482)
  t291 = (v7594 + v7586)
  t292 = (v7596 + v7566)
  t293 = (v7625 + v3872)
  t294 = (v7627 * v3798)
  t295 = (v7648 - v7635)
  t296 = (v7666 - v7520)
  t297 = (v7682 + v7674)
  t298 = (v7635 + v7698)
  t299 = (v7706 + v7692)
  t300 = (v7714 + 0x420da)
  t301 = (v7658 + v7115)
  t302 = (v7752 + v7148)
  t303 = (v7768 + v7192)
  t304 = (v7776 + v7216)
  t305 = (v7784 + v7240)
  t306 = (v7800 + v7792)
  t307 = (v7802 + v5477)
  t308 = (v7988 * v7986)
  t309 = (v7994 >> 0x20)
  t310 = (v8003 >> 0x3c)
  t311 = (v7996 >> (zext<64>(extract<7:0>(v8005)) & 0x3f))
  t312 = (v8012 ^ v7990)
  t313 = (v8019 * v7986)
  t314 = (v8026 ^ v7852)
  t315 = (v8050 * v8030)
  t316 = (v8056 ^ v7852)
  t317 = (v8058 ^ v8052)
  t318 = (v8030 * v7984)
  t319 = (v8076 - v8072)
  t320 = extract<63:56>(v2048)
  t321 = extract<55:48>(v2048)
  t322 = extract<47:40>(v2048)
  t323 = extract<39:32>(v2048)
  t324 = extract<31:24>(v2048)
  t325 = extract<23:16>(v2048)
  t326 = extract<15:8>(v2048)
  t327 = extract<63:56>(v2050)
  t328 = extract<55:48>(v2050)
  t329 = extract<47:40>(v2050)
  t330 = extract<39:32>(v2050)
  t331 = extract<31:24>(v2050)
  t332 = extract<23:16>(v2050)
  t333 = extract<15:8>(v2050)
  t334 = extract<63:56>(v2054)
  t335 = extract<55:48>(v2054)
  t336 = extract<47:40>(v2054)
  t337 = extract<39:32>(v2054)
  t338 = extract<31:24>(v2054)
  t339 = extract<23:16>(v2054)
  t340 = extract<15:8>(v2054)
  t341 = extract<63:56>(v2058)
  t342 = extract<55:48>(v2058)
  t343 = extract<47:40>(v2058)
  t344 = extract<39:32>(v2058)
  t345 = extract<31:24>(v2058)
  t346 = extract<23:16>(v2058)
  t347 = extract<15:8>(v2058)
  t348 = extract<63:56>(v2056)
  t349 = extract<55:48>(v2056)
  t350 = extract<47:40>(v2056)
  t351 = extract<39:32>(v2056)
  t352 = extract<31:24>(v2056)
  t353 = extract<23:16>(v2056)
  t354 = extract<15:8>(v2056)
  t355 = extract<63:56>(v2051)
  t356 = extract<55:48>(v2051)
  t357 = extract<47:40>(v2051)
  t358 = extract<39:32>(v2051)
  t359 = extract<31:24>(v2051)
  t360 = extract<23:16>(v2051)
  t361 = extract<15:8>(v2051)
  t362 = extract<63:56>(v2053)
  t363 = extract<55:48>(v2053)
  t364 = extract<47:40>(v2053)
  t365 = extract<39:32>(v2053)
  t366 = extract<31:24>(v2053)
  t367 = extract<23:16>(v2053)
  t368 = extract<15:8>(v2053)
  t369 = extract<63:56>(v2055)
  t370 = extract<55:48>(v2055)
  t371 = extract<47:40>(v2055)
  t372 = extract<39:32>(v2055)
  t373 = extract<31:24>(v2055)
  t374 = extract<23:16>(v2055)
  t375 = extract<15:8>(v2055)
  t376 = extract<63:56>(v2057)
  t377 = extract<55:48>(v2057)
  t378 = extract<47:40>(v2057)
  t379 = extract<39:32>(v2057)
  t380 = extract<31:24>(v2057)
  t381 = extract<23:16>(v2057)
  t382 = extract<15:8>(v2057)
  t383 = extract<63:56>(v2403)
  t384 = extract<55:48>(v2403)
  t385 = extract<47:40>(v2403)
  t386 = extract<39:32>(v2403)
  t387 = extract<31:24>(v2403)
  t388 = extract<23:16>(v2403)
  t389 = extract<15:8>(v2403)
  t390 = extract<63:56>(v2059)
  t391 = extract<55:48>(v2059)
  t392 = extract<47:40>(v2059)
  t393 = extract<39:32>(v2059)
  t394 = extract<31:24>(v2059)
  t395 = extract<23:16>(v2059)
  t396 = extract<15:8>(v2059)
  t397 = extract<63:56>(v2049)
  t398 = extract<55:48>(v2049)
  t399 = extract<47:40>(v2049)
  t400 = extract<39:32>(v2049)
  t401 = extract<31:24>(v2049)
  t402 = extract<23:16>(v2049)
  t403 = extract<15:8>(v2049)
  t404 = extract<63:56>(v3259)
  t405 = extract<55:48>(v3259)
  t406 = extract<47:40>(v3259)
  t407 = extract<39:32>(v3259)
  t408 = extract<31:24>(v3259)
  t409 = extract<23:16>(v3259)
  t410 = extract<15:8>(v3259)
  t411 = extract<63:56>(v3284)
  t412 = extract<55:48>(v3284)
  t413 = extract<47:40>(v3284)
  t414 = extract<39:32>(v3284)
  t415 = extract<31:24>(v3284)
  t416 = extract<23:16>(v3284)
  t417 = extract<15:8>(v3284)
  t418 = extract<63:56>(v3303)
  t419 = extract<55:48>(v3303)
  t420 = extract<47:40>(v3303)
  t421 = extract<39:32>(v3303)
  t422 = extract<31:24>(v3303)
  t423 = extract<23:16>(v3303)
  t424 = extract<15:8>(v3303)
  t425 = extract<31:0>(v3513)
  t426 = extract<31:0>(v3569)
  t427 = extract<31:0>(v3641)
  t428 = extract<31:0>(v3733)
  t429 = (v3776 - v3783)
  t430 = (extract<31:0>(v3795) & extract<31:0>(v3714))
  t431 = extract<63:56>(v3798)
  t432 = extract<55:48>(v3798)
  t433 = extract<47:40>(v3798)
  t434 = extract<39:32>(v3798)
  t435 = extract<31:24>(v3797)
  t436 = extract<23:16>(v3797)
  t437 = extract<15:8>(v3797)
  t438 = extract<31:0>(v3833)
  t439 = extract<63:56>(v3872)
  t440 = extract<55:48>(v3872)
  t441 = extract<47:40>(v3872)
  t442 = extract<39:32>(v3872)
  t443 = extract<31:24>(v3872)
  t444 = extract<23:16>(v3872)
  t445 = extract<15:8>(v3872)
  t446 = extract<31:0>(v4437)
  t447 = extract<31:0>(v4505)
  t448 = extract<31:0>(v4577)
  t449 = extract<31:0>(v4671)
  t450 = (v4714 - v4721)
  t451 = (((v4641 == 1) ? 0x1 : 0x0) & 0x1)
  t452 = zext<?>(v4735)
  t453 = (extract<31:0>(v4733) & v4736)
  t454 = extract<63:56>(v4740)
  t455 = extract<55:48>(v4740)
  t456 = extract<47:40>(v4740)
  t457 = extract<39:32>(v4740)
  t458 = extract<31:24>(v4739)
  t459 = extract<23:16>(v4739)
  t460 = extract<15:8>(v4739)
  t461 = extract<31:0>(v4777)
  t462 = extract<63:56>(v4816)
  t463 = extract<55:48>(v4816)
  t464 = extract<47:40>(v4816)
  t465 = extract<39:32>(v4816)
  t466 = extract<31:24>(v4816)
  t467 = extract<23:16>(v4816)
  t468 = extract<15:8>(v4816)
  t469 = extract<63:56>(v4193)
  t470 = extract<55:48>(v4193)
  t471 = extract<47:40>(v4193)
  t472 = extract<39:32>(v4193)
  t473 = extract<31:24>(v4193)
  t474 = extract<23:16>(v4193)
  t475 = extract<15:8>(v4193)
  t476 = extract<63:56>(v4896)
  t477 = extract<55:48>(v4896)
  t478 = extract<47:40>(v4896)
  t479 = extract<39:32>(v4896)
  t480 = extract<31:24>(v4896)
  t481 = extract<23:16>(v4896)
  t482 = extract<15:8>(v4896)
  t483 = extract<31:0>(v4948)
  t484 = extract<31:0>(v5019)
  t485 = extract<31:0>(v5084)
  t486 = extract<63:56>(v4931)
  t487 = extract<55:48>(v4931)
  t488 = extract<47:40>(v4931)
  t489 = extract<39:32>(v4931)
  t490 = extract<31:24>(v4931)
  t491 = extract<23:16>(v4931)
  t492 = extract<15:8>(v4931)
  t493 = extract<31:0>(v5220)
  t494 = (v5259 - v5266)
  t495 = (((v5181 == 1) ? 0x1 : 0x0) & 0x1)
  t496 = zext<?>(v5280)
  t497 = (extract<31:0>(v5278) & v5281)
  t498 = extract<63:56>(v5285)
  t499 = extract<55:48>(v5285)
  t500 = extract<47:40>(v5285)
  t501 = extract<39:32>(v5285)
  t502 = extract<31:24>(v5284)
  t503 = extract<23:16>(v5284)
  t504 = extract<15:8>(v5284)
  t505 = extract<31:0>(v5320)
  t506 = extract<63:56>(v5477)
  t507 = extract<55:48>(v5477)
  t508 = extract<47:40>(v5477)
  t509 = extract<39:32>(v5477)
  t510 = extract<31:24>(v5477)
  t511 = extract<23:16>(v5477)
  t512 = extract<15:8>(v5477)
  t513 = extract<63:56>(v5970)
  t514 = extract<55:48>(v5970)
  t515 = extract<47:40>(v5970)
  t516 = extract<39:32>(v5970)
  t517 = extract<31:24>(v5970)
  t518 = extract<23:16>(v5970)
  t519 = extract<15:8>(v5970)
  t520 = extract<63:56>(v6141)
  t521 = extract<55:48>(v6141)
  t522 = extract<47:40>(v6141)
  t523 = extract<39:32>(v6141)
  t524 = extract<31:0>(v6181)
  t525 = (v6183 & 0x7aba178)
  t526 = (v6186 + v6186)
  t527 = extract<31:0>((v6181 + v6203))
  t528 = (v6205 & 0x3fffffff)
  t529 = -(v6194)
  t530 = (v6216 + extract<31:0>(v6181))
  t531 = (v6225 + 0x27aba178)
  t532 = (v6234 & 0x3fffffff)
  t533 = (extract<31:0>(v6262) & 0x3ce63617)
  t534 = (v6208 - 0x27aba178)
  t535 = (v6243 - v6208)
  t536 = (extract<31:0>(v6253) + extract<31:0>(v6292))
  t537 = extract<31:0>((v6312 + v6320))
  t538 = (v6322 & 0x3fffffff)
  t539 = (v6322 - v6269)
  t540 = (v6335 - extract<31:0>(v6309))
  t541 = (0x3fffffff & v6344)
  t542 = (v6311 & 0x3fffffff)
  t543 = (v6327 - 0x1e731b0b)
  t544 = (v6353 - v6327)
  t545 = (v6269 + extract<31:0>(v6309))
  t546 = -(v6441)
  t547 = (v6450 & 0x3fffffff)
  t548 = ((((((v6416 == 1) ? 0x1 : 0x0) | (((v6286 == 1) ? 0x1 : 0x0) & ((v6403 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6377)) - ((((((~(v6303) & ~(v6307)) == 1) ? 0x1 : 0x0) & ((v6464 == 1) ? 0x1 : 0x0)) | (((~(v6433) & ~(v6437)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6384) & 0xa))) + 0x5)
  t549 = zext<?>(v6520)
  t550 = extract<31:0>(v6576)
  t551 = extract<63:56>(v6751)
  t552 = extract<55:48>(v6751)
  t553 = extract<47:40>(v6751)
  t554 = extract<39:32>(v6751)
  t555 = extract<31:24>(v6751)
  t556 = extract<23:16>(v6751)
  t557 = extract<15:8>(v6751)
  t558 = extract<63:56>(v6173)
  t559 = extract<55:48>(v6173)
  t560 = extract<47:40>(v6173)
  t561 = extract<39:32>(v6173)
  t562 = extract<31:24>(v6173)
  t563 = extract<23:16>(v6173)
  t564 = extract<15:8>(v6173)
  t565 = extract<31:0>(v6803)
  t566 = extract<63:56>(v6601)
  t567 = extract<55:48>(v6601)
  t568 = extract<47:40>(v6601)
  t569 = extract<39:32>(v6601)
  t570 = extract<31:24>(v6601)
  t571 = extract<23:16>(v6601)
  t572 = extract<15:8>(v6601)
  t573 = extract<63:56>(v6957)
  t574 = extract<55:48>(v6957)
  t575 = extract<47:40>(v6957)
  t576 = extract<39:32>(v6957)
  t577 = extract<31:24>(v6957)
  t578 = extract<23:16>(v6957)
  t579 = extract<15:8>(v6957)
  t580 = extract<63:56>(v7115)
  t581 = extract<55:48>(v7115)
  t582 = extract<47:40>(v7115)
  t583 = extract<39:32>(v7115)
  t584 = extract<31:24>(v7115)
  t585 = extract<23:16>(v7115)
  t586 = extract<15:8>(v7115)
  t587 = extract<63:56>(v7317)
  t588 = extract<55:48>(v7317)
  t589 = extract<47:40>(v7317)
  t590 = extract<39:32>(v7317)
  t591 = extract<31:24>(v7317)
  t592 = extract<23:16>(v7317)
  t593 = extract<15:8>(v7317)
  t594 = extract<63:56>(v7375)
  t595 = extract<55:48>(v7375)
  t596 = extract<47:40>(v7375)
  t597 = extract<39:32>(v7375)
  t598 = extract<31:24>(v7375)
  t599 = extract<23:16>(v7375)
  t600 = extract<15:8>(v7375)
  t601 = extract<63:56>(v7408)
  t602 = extract<55:48>(v7408)
  t603 = extract<47:40>(v7408)
  t604 = extract<39:32>(v7408)
  t605 = extract<31:24>(v7408)
  t606 = extract<23:16>(v7408)
  t607 = extract<15:8>(v7408)
  t608 = extract<63:56>(v7604)
  t609 = extract<55:48>(v7604)
  t610 = extract<47:40>(v7604)
  t611 = extract<39:32>(v7604)
  t612 = extract<31:24>(v7604)
  t613 = extract<23:16>(v7604)
  t614 = extract<15:8>(v7604)
  t615 = extract<63:56>(v7722)
  t616 = extract<55:48>(v7722)
  t617 = extract<47:40>(v7722)
  t618 = extract<39:32>(v7722)
  t619 = extract<31:24>(v7722)
  t620 = extract<23:16>(v7722)
  t621 = extract<15:8>(v7722)
  t622 = extract<63:56>(v7858)
  t623 = extract<55:48>(v7858)
  t624 = extract<47:40>(v7858)
  t625 = extract<39:32>(v7858)
  t626 = extract<31:24>(v7858)
  t627 = extract<23:16>(v7858)
  t628 = extract<15:8>(v7858)
  t629 = extract<63:56>(v7866)
  t630 = extract<55:48>(v7866)
  t631 = extract<47:40>(v7866)
  t632 = extract<39:32>(v7866)
  t633 = extract<31:24>(v7866)
  t634 = extract<23:16>(v7866)
  t635 = extract<15:8>(v7866)
  t636 = extract<63:56>(v7898)
  t637 = extract<55:48>(v7898)
  t638 = extract<47:40>(v7898)
  t639 = extract<39:32>(v7898)
  t640 = extract<31:24>(v7898)
  t641 = extract<23:16>(v7898)
  t642 = extract<15:8>(v7898)
  t643 = extract<63:56>(v7896)
  t644 = extract<55:48>(v7896)
  t645 = extract<47:40>(v7896)
  t646 = extract<39:32>(v7896)
  t647 = extract<31:24>(v7896)
  t648 = extract<23:16>(v7896)
  t649 = extract<15:8>(v7896)
  t650 = extract<63:56>(v7982)
  t651 = extract<55:48>(v7982)
  t652 = extract<47:40>(v7982)
  t653 = extract<39:32>(v7982)
  t654 = extract<31:24>(v7982)
  t655 = extract<23:16>(v7982)
  t656 = extract<15:8>(v7982)
  t657 = extract<7:0>(v8078)
  t658 = (0x2 * extract<7:0>(v8078))
  t659 = (0x3 * extract<7:0>(v8078))
  t660 = (0x4 * extract<7:0>(v8078))
  t661 = (0x5 * extract<7:0>(v8078))
  t662 = (0x6 * extract<7:0>(v8078))
  t663 = (0x7 * extract<7:0>(v8078))
  t664 = (0x8 * extract<7:0>(v8078))
  t665 = (0x9 * extract<7:0>(v8078))
  t666 = (0xa * extract<7:0>(v8078))
  t667 = (0xb * extract<7:0>(v8078))
  t668 = (0xc * extract<7:0>(v8078))
  t669 = (0xd * extract<7:0>(v8078))
  t670 = (0xe * extract<7:0>(v8078))
  t671 = (0xf * extract<7:0>(v8078))
  t672 = (0x10 * extract<7:0>(v8078))
  t673 = (0x11 * extract<7:0>(v8078))
  t674 = (0x12 * extract<7:0>(v8078))
  t675 = (0x13 * extract<7:0>(v8078))
  t676 = (0x14 * extract<7:0>(v8078))
  t677 = (0x15 * extract<7:0>(v8078))
  t678 = (0x16 * extract<7:0>(v8078))
  t679 = (0x17 * extract<7:0>(v8078))
  t680 = (0x18 * extract<7:0>(v8078))
  t681 = (0x19 * extract<7:0>(v8078))
  t682 = (0x1a * extract<7:0>(v8078))
  t683 = (0x1b * extract<7:0>(v8078))
  t684 = (0x1c * extract<7:0>(v8078))
  t685 = (0x1d * extract<7:0>(v8078))
  t686 = (0x1e * extract<7:0>(v8078))
  t687 = (0x1f * extract<7:0>(v8078))
  t688 = (0x20 * extract<7:0>(v8078))
  t689 = (0x21 * extract<7:0>(v8078))
  t690 = (0x22 * extract<7:0>(v8078))
  t691 = (0x23 * extract<7:0>(v8078))
  t692 = (0x24 * extract<7:0>(v8078))
  t693 = (0x25 * extract<7:0>(v8078))
  t694 = (0x26 * extract<7:0>(v8078))
  t695 = (0x27 * extract<7:0>(v8078))
  t696 = (0x28 * extract<7:0>(v8078))
  t697 = (0x29 * extract<7:0>(v8078))
  t698 = (0x2a * extract<7:0>(v8078))
  t699 = (0x2b * extract<7:0>(v8078))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140016ffe: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a99c37: mov rbp, rsp
    rbp = v2783;

    // 0x141a99c41: mov r14, r12
    r14 = v2673;

    // 0x141a99c44: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141a99c53: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141a99c62: mov r15, qword ptr [r12 + 0x198]
    r15 = v2729;

    // 0x141a99c6a: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v2744;

    // 0x141a99c96: mov r12, rdi
    r12 = v2868;

    // 0x141a99cc4: mov r11, rax
    r11 = v2912;

    // 0x141a99cf9: mov rsi, r15
    rsi = v2833;

    // 0x141a99d03: mov rdx, rsi
    rdx = v2982;

    // 0x141a99d15: mov rdi, rsi
    rdi = v2982;

    // 0x141a99d2a: mov r10, rdi
    r10 = v3039;

    // 0x141a99d37: mov rdi, r15
    rdi = v2833;

    // 0x141a99d41: mov rdx, rdi
    rdx = v3056;

    // 0x141a99d48: mov rax, rdi
    rax = v3056;

    // 0x141a99d63: mov r9, r15
    r9 = v2833;

    // 0x141a99d6d: mov rdx, r9
    rdx = v3107;

    // 0x141a99d74: mov rdi, r9
    rdi = v3107;

    // 0x141a99d9a: mov r8, r15
    r8 = v2833;

    // 0x141a99da4: mov rdx, r8
    rdx = v3173;

    // 0x141a99dab: mov r9, r8
    r9 = v3173;

    // 0x141a99ddd: mov r8, rdx
    r8 = v3235;

    // 0x141a99de0: imul r11, r12
    r11 = v2920;

    // 0x141a99deb: mov rsi, qword ptr [r14 + 0x120]
    rsi = v2057;

    // 0x141a99e00: sub rdx, rsi
    rdx = t1;

    // 0x141a99e03: mov rsi, qword ptr [r14 + 0x100]
    rsi = v2055;

    // 0x141a99e0a: add rsi, rdx
    rsi = t2;

    // 0x141a99e14: add rdx, qword ptr [r14 + 0x170]
    rdx = t3;

    // 0x141a99e54: mov r9, r15
    r9 = v2833;

    // 0x141a99e5e: mov rdx, r9
    rdx = v3399;

    // 0x141a99e65: mov r10, r9
    r10 = v3399;

    // 0x141a99e98: mov rbx, rax
    rbx = v3474;

    // 0x141a99ea2: mov rax, qword ptr [r14 + 0x158]
    rax = v2059;

    // 0x141a99eb3: mov r9, rax
    r9 = v3494;

    // 0x141a99eb6: xor r9, r8
    r9 = t4;

    // 0x141a99eb9: imul r9, r8
    r9 = t5;

    // 0x141a99ebd: mov rdx, r9
    rdx = v3507;

    // 0x141a99ec0: shr rdx, 0x3c
    rdx = t6;

    // 0x141a99ec4: mov rdi, r9
    rdi = v3507;

    // 0x141a99eca: shr rdi, cl
    rdi = t7;

    // 0x141a99ecd: mov ecx, edx
    rcx = t8;

    // 0x141a99ecf: shr rdi, cl
    rdi = t9;

    // 0x141a99ed2: xor rdi, r9
    rdi = t10;

    // 0x141a99ed5: imul rdi, r8
    rdi = t11;

    // 0x141a99ee3: mov r9, rax
    r9 = v3494;

    // 0x141a99ee6: xor r9, r8
    r9 = t12;

    // 0x141a99ee9: imul r9, r8
    r9 = t13;

    // 0x141a99eed: mov rdx, r9
    rdx = v3563;

    // 0x141a99ef0: shr rdx, 0x3c
    rdx = t14;

    // 0x141a99ef4: mov r10, r9
    r10 = v3563;

    // 0x141a99efa: shr r10, cl
    r10 = t15;

    // 0x141a99efd: mov ecx, edx
    rcx = t16;

    // 0x141a99eff: shr r10, cl
    r10 = t17;

    // 0x141a99f02: xor r10, r9
    r10 = t18;

    // 0x141a99f05: imul r10, r8
    r10 = t19;

    // 0x141a99f09: xor r10, rdi
    r10 = t20;

    // 0x141a99f16: xor r8, r10
    r8 = t21;

    // 0x141a99f23: mov r10, rax
    r10 = v3494;

    // 0x141a99f26: xor r10, r9
    r10 = t22;

    // 0x141a99f29: imul r10, r9
    r10 = t23;

    // 0x141a99f2d: mov rdx, r10
    rdx = v3635;

    // 0x141a99f30: shr rdx, 0x3c
    rdx = t24;

    // 0x141a99f34: mov r11, r10
    r11 = v3635;

    // 0x141a99f3a: shr r11, cl
    r11 = t25;

    // 0x141a99f3d: mov ecx, edx
    rcx = t26;

    // 0x141a99f3f: shr r11, cl
    r11 = t27;

    // 0x141a99f42: xor r11, r10
    r11 = t28;

    // 0x141a99f45: imul r11, r9
    r11 = t29;

    // 0x141a99f49: xor r11, rdi
    r11 = t30;

    // 0x141a99f56: xor rcx, r11
    rcx = t31;

    // 0x141a99f5f: or rcx, r8
    rcx = t32;

    // 0x141a99f62: sete bl
    rbx = t33;

    // 0x141a99f6f: mov r9, rax
    r9 = v3494;

    // 0x141a99f72: xor r9, r8
    r9 = t34;

    // 0x141a99f75: imul r9, r8
    r9 = t35;

    // 0x141a99f79: mov rdx, r9
    rdx = v3727;

    // 0x141a99f7c: shr rdx, 0x3c
    rdx = t36;

    // 0x141a99f80: mov r10, r9
    r10 = v3727;

    // 0x141a99f8a: shr r10, cl
    r10 = t37;

    // 0x141a99f8d: mov ecx, edx
    rcx = t38;

    // 0x141a99f8f: shr r10, cl
    r10 = t39;

    // 0x141a99f92: xor r10, r9
    r10 = t40;

    // 0x141a99f95: imul r10, r8
    r10 = t41;

    // 0x141a99f99: xor r10, rdi
    r10 = t42;

    // 0x141a99fae: sete cl
    rcx = t43;

    // 0x141a99fb1: and ecx, ebx
    rcx = t44;

    // 0x141a99fb3: mov r9, rcx
    r9 = v3798;

    // 0x141a99fc4: xor rax, r8
    rax = t45;

    // 0x141a99fc7: imul rax, r8
    rax = t46;

    // 0x141a99fcb: mov rdx, rax
    rdx = v3827;

    // 0x141a99fce: shr rdx, 0x3c
    rdx = t47;

    // 0x141a99fd2: mov r10, rax
    r10 = v3827;

    // 0x141a99fd8: shr r10, cl
    r10 = t48;

    // 0x141a99fdb: mov ecx, edx
    rcx = t49;

    // 0x141a99fdd: shr r10, cl
    r10 = t50;

    // 0x141a99fe0: xor r10, rax
    r10 = t51;

    // 0x141a99fe3: imul r10, r8
    r10 = t52;

    // 0x141a99fe7: xor r10, rdi
    r10 = t53;

    // 0x141a99ff1: mov rax, r10
    rax = v3872;

    // 0x141a99ff4: sub rax, rsi
    rax = v3890;

    // 0x141a9a001: add r8, rax
    r8 = t54;

    // 0x141a9a004: imul r8, r9
    r8 = t55;

    // 0x141a9a015: mov r14, qword ptr [rbp - 0x28]
    r14 = v2835;

    // 0x141a9a020: add r8, rsi
    r8 = v3910;

    // 0x141a9a02d: mov rdi, r15
    rdi = v2833;

    // 0x141a9a037: mov rsi, rdi
    rsi = v3954;

    // 0x141a9a049: mov rax, rdi
    rax = v3954;

    // 0x141a9a064: mov r10, r15
    r10 = v2833;

    // 0x141a9a06e: mov rsi, r10
    rsi = v4022;

    // 0x141a9a075: mov rdi, r10
    rdi = v4022;

    // 0x141a9a09b: mov r9, r15
    r9 = v2833;

    // 0x141a9a09e: mov r11, r15
    r11 = v2833;

    // 0x141a9a0a8: mov rsi, r9
    rsi = v4090;

    // 0x141a9a0af: mov r10, r9
    r10 = v4090;

    // 0x141a9a0f5: sub rdi, r8
    rdi = t56;

    // 0x141a9a0f8: imul rdi, rsi
    rdi = v4181;

    // 0x141a9a0fc: mov r15, rdi
    r15 = v4189;

    // 0x141a9a10f: mov r10, r11
    r10 = v4081;

    // 0x141a9a112: mov r14, r11
    r14 = v4081;

    // 0x141a9a123: mov rsi, r10
    rsi = v4228;

    // 0x141a9a12a: mov r11, r10
    r11 = v4228;

    // 0x141a9a161: mov r10, r14
    r10 = v4208;

    // 0x141a9a16b: mov rsi, r10
    rsi = v4316;

    // 0x141a9a172: mov r11, r10
    r11 = v4316;

    // 0x141a9a19a: mov rdx, r11
    rdx = v4380;

    // 0x141a9a19d: sub rdx, r8
    rdx = t57;

    // 0x141a9a1a0: sub rdx, rdi
    rdx = t58;

    // 0x141a9a1a3: mov rax, qword ptr [rbp - 0x20]
    rax = v2805;

    // 0x141a9a1a7: mov rdi, qword ptr [rax + 0x88]
    rdi = v2058;

    // 0x141a9a1b8: mov r10, rdi
    r10 = v4418;

    // 0x141a9a1bb: xor r10, r9
    r10 = t59;

    // 0x141a9a1be: imul r10, r9
    r10 = t60;

    // 0x141a9a1c2: mov rsi, r10
    rsi = v4431;

    // 0x141a9a1c5: shr rsi, 0x3c
    rsi = t61;

    // 0x141a9a1c9: mov rax, r10
    rax = v4431;

    // 0x141a9a1cf: shr rax, cl
    rax = t62;

    // 0x141a9a1d2: mov ecx, esi
    rcx = t63;

    // 0x141a9a1d4: shr rax, cl
    rax = t64;

    // 0x141a9a1e1: add rcx, rdx
    rcx = t65;

    // 0x141a9a1e4: mov r11, rcx
    r11 = v4467;

    // 0x141a9a1e7: xor rax, r10
    rax = t66;

    // 0x141a9a1ea: imul rax, r9
    rax = t67;

    // 0x141a9a1f8: mov r9, rdi
    r9 = v4418;

    // 0x141a9a1fb: xor r9, rdx
    r9 = t68;

    // 0x141a9a1fe: imul r9, rdx
    r9 = t69;

    // 0x141a9a202: mov rsi, r9
    rsi = v4499;

    // 0x141a9a205: shr rsi, 0x3c
    rsi = t70;

    // 0x141a9a209: mov r10, r9
    r10 = v4499;

    // 0x141a9a20f: shr r10, cl
    r10 = t71;

    // 0x141a9a212: mov ecx, esi
    rcx = t72;

    // 0x141a9a214: shr r10, cl
    r10 = t73;

    // 0x141a9a217: xor r10, r9
    r10 = t74;

    // 0x141a9a21a: imul r10, rdx
    r10 = t75;

    // 0x141a9a21e: xor r10, rax
    r10 = t76;

    // 0x141a9a22b: xor rdx, r10
    rdx = t77;

    // 0x141a9a238: mov r10, rdi
    r10 = v4418;

    // 0x141a9a23b: xor r10, r9
    r10 = t78;

    // 0x141a9a23e: imul r10, r9
    r10 = t79;

    // 0x141a9a242: mov rsi, r10
    rsi = v4571;

    // 0x141a9a245: shr rsi, 0x3c
    rsi = t80;

    // 0x141a9a249: mov r14, r10
    r14 = v4571;

    // 0x141a9a24f: shr r14, cl
    r14 = t81;

    // 0x141a9a252: mov ecx, esi
    rcx = t82;

    // 0x141a9a254: shr r14, cl
    r14 = t83;

    // 0x141a9a257: xor r14, r10
    r14 = t84;

    // 0x141a9a25a: imul r14, r9
    r14 = t85;

    // 0x141a9a25e: xor r14, rax
    r14 = t86;

    // 0x141a9a26b: xor rcx, r14
    rcx = t87;

    // 0x141a9a272: or rcx, rdx
    rcx = t88;

    // 0x141a9a275: sete dl
    rdx = t89;

    // 0x141a9a278: and dl, r12b
    rdx = t90;

    // 0x141a9a285: mov r14, rdi
    r14 = v4418;

    // 0x141a9a288: mov r10, rdi
    r10 = v4418;

    // 0x141a9a28b: xor r10, r9
    r10 = t91;

    // 0x141a9a28e: imul r10, r9
    r10 = t92;

    // 0x141a9a292: mov rsi, r10
    rsi = v4665;

    // 0x141a9a295: shr rsi, 0x3c
    rsi = t93;

    // 0x141a9a299: mov rbx, r10
    rbx = v4665;

    // 0x141a9a2a3: shr rbx, cl
    rbx = t94;

    // 0x141a9a2a6: mov ecx, esi
    rcx = t95;

    // 0x141a9a2a8: shr rbx, cl
    rbx = t96;

    // 0x141a9a2ab: xor rbx, r10
    rbx = t97;

    // 0x141a9a2ae: imul rbx, r9
    rbx = t98;

    // 0x141a9a2b2: xor rbx, rax
    rbx = t99;

    // 0x141a9a2c7: sete sil
    rsi = t100;

    // 0x141a9a2cb: movzx ecx, dl
    rcx = t101;

    // 0x141a9a2ce: and esi, ecx
    rsi = t102;

    // 0x141a9a2d0: mov rbx, rsi
    rbx = v4740;

    // 0x141a9a2e1: mov r9, rdi
    r9 = v4418;

    // 0x141a9a2e4: xor r9, rdx
    r9 = t103;

    // 0x141a9a2e7: imul r9, rdx
    r9 = t104;

    // 0x141a9a2eb: mov rsi, r9
    rsi = v4771;

    // 0x141a9a2ee: shr rsi, 0x3c
    rsi = t105;

    // 0x141a9a2f2: mov rdi, r9
    rdi = v4771;

    // 0x141a9a2f8: shr rdi, cl
    rdi = t106;

    // 0x141a9a2fb: mov ecx, esi
    rcx = t107;

    // 0x141a9a2fd: shr rdi, cl
    rdi = t108;

    // 0x141a9a300: xor rdi, r9
    rdi = t109;

    // 0x141a9a303: imul rdi, rdx
    rdi = t110;

    // 0x141a9a307: xor rdi, rax
    rdi = t111;

    // 0x141a9a311: mov rax, rdi
    rax = v4816;

    // 0x141a9a314: sub rax, r8
    rax = t112;

    // 0x141a9a31b: sub rax, r15
    rax = t113;

    // 0x141a9a322: sub rax, r11
    rax = v4855;

    // 0x141a9a32f: add r10, rax
    r10 = t114;

    // 0x141a9a332: imul r10, rbx
    r10 = t115;

    // 0x141a9a336: lea rax, [r15 + r11]
    rax = v4193;

    // 0x141a9a33e: lea rcx, [rax + r8]
    rcx = t116;

    // 0x141a9a342: add rcx, r10
    rcx = t117;

    // 0x141a9a34f: sub rdi, rcx
    rdi = t118;

    // 0x141a9a35c: mov r11, r14
    r11 = v4654;

    // 0x141a9a35f: mov r9, r14
    r9 = v4654;

    // 0x141a9a362: xor r9, r12
    r9 = t119;

    // 0x141a9a365: imul r9, r12
    r9 = t120;

    // 0x141a9a369: mov rsi, r9
    rsi = v4942;

    // 0x141a9a36c: shr rsi, 0x3c
    rsi = t121;

    // 0x141a9a370: mov rax, qword ptr [rbp - 0x28]
    rax = v2835;

    // 0x141a9a37c: mov r15, r9
    r15 = v4942;

    // 0x141a9a381: shr r15, cl
    r15 = t122;

    // 0x141a9a384: mov ecx, esi
    rcx = t123;

    // 0x141a9a386: shr r15, cl
    r15 = t124;

    // 0x141a9a389: xor r15, r9
    r15 = t125;

    // 0x141a9a396: mov r13, r14
    r13 = v4654;

    // 0x141a9a399: xor r13, rdx
    r13 = t126;

    // 0x141a9a39c: imul r13, rdx
    r13 = t127;

    // 0x141a9a3a0: mov rsi, r13
    rsi = v5013;

    // 0x141a9a3a3: shr rsi, 0x3c
    rsi = t128;

    // 0x141a9a3a7: mov r9, r13
    r9 = v5013;

    // 0x141a9a3ac: shr r9, cl
    r9 = t129;

    // 0x141a9a3af: mov ecx, esi
    rcx = t130;

    // 0x141a9a3b1: shr r9, cl
    r9 = t131;

    // 0x141a9a3b4: imul r15, r12
    r15 = t132;

    // 0x141a9a3b8: xor r9, r13
    r9 = t133;

    // 0x141a9a3bb: imul r9, rdx
    r9 = t134;

    // 0x141a9a3bf: xor r9, r15
    r9 = t135;

    // 0x141a9a3cc: xor r14, rdx
    r14 = t136;

    // 0x141a9a3cf: imul r14, rdx
    r14 = t137;

    // 0x141a9a3d3: mov rsi, r14
    rsi = v5078;

    // 0x141a9a3d6: shr rsi, 0x3c
    rsi = t138;

    // 0x141a9a3da: mov r13, r14
    r13 = v5078;

    // 0x141a9a3df: shr r13, cl
    r13 = t139;

    // 0x141a9a3e2: mov ecx, esi
    rcx = t140;

    // 0x141a9a3e4: shr r13, cl
    r13 = t141;

    // 0x141a9a3f1: xor rcx, r9
    rcx = t142;

    // 0x141a9a3f4: xor r13, r14
    r13 = t143;

    // 0x141a9a3f7: imul r13, rdx
    r13 = t144;

    // 0x141a9a3fb: xor r13, r15
    r13 = t145;

    // 0x141a9a408: xor rdx, r13
    rdx = t146;

    // 0x141a9a40b: mov r9, qword ptr [rbp - 0x38]
    r9 = v2868;

    // 0x141a9a420: imul rdi, rax
    rdi = v4921;

    // 0x141a9a424: or rdx, rcx
    rdx = t147;

    // 0x141a9a427: sete dl
    rdx = t148;

    // 0x141a9a42a: and dl, r9b
    rdx = t149;

    // 0x141a9a437: mov r14, r11
    r14 = v4931;

    // 0x141a9a441: xor r14, r9
    r14 = t150;

    // 0x141a9a444: imul r14, r9
    r14 = t151;

    // 0x141a9a448: mov rsi, r14
    rsi = v5214;

    // 0x141a9a44b: shr rsi, 0x3c
    rsi = t152;

    // 0x141a9a44f: mov r13, r14
    r13 = v5214;

    // 0x141a9a454: shr r13, cl
    r13 = t153;

    // 0x141a9a457: mov ecx, esi
    rcx = t154;

    // 0x141a9a459: shr r13, cl
    r13 = t155;

    // 0x141a9a45c: xor r13, r14
    r13 = t156;

    // 0x141a9a45f: imul r13, r9
    r13 = t157;

    // 0x141a9a463: xor r13, r15
    r13 = t158;

    // 0x141a9a478: sete al
    rax = t159;

    // 0x141a9a47b: movzx ecx, dl
    rcx = t160;

    // 0x141a9a47e: and eax, ecx
    rax = t161;

    // 0x141a9a480: mov r13, rax
    r13 = v5285;

    // 0x141a9a491: xor r11, rdx
    r11 = t162;

    // 0x141a9a494: imul r11, rdx
    r11 = t163;

    // 0x141a9a498: mov rsi, r11
    rsi = v5314;

    // 0x141a9a49b: shr rsi, 0x3c
    rsi = t164;

    // 0x141a9a49f: mov r14, r11
    r14 = v5314;

    // 0x141a9a4a4: shr r14, cl
    r14 = t165;

    // 0x141a9a4a7: mov ecx, esi
    rcx = t166;

    // 0x141a9a4a9: shr r14, cl
    r14 = t167;

    // 0x141a9a4ac: xor r14, r11
    r14 = t168;

    // 0x141a9a4af: imul r14, rdx
    r14 = t169;

    // 0x141a9a4b3: xor r14, r15
    r14 = t170;

    // 0x141a9a4b6: sub r14, r8
    r14 = t171;

    // 0x141a9a4b9: sub r14, qword ptr [rbp - 0x18]
    r14 = t172;

    // 0x141a9a4bd: sub r14, qword ptr [rbp - 0x30]
    r14 = v5374;

    // 0x141a9a4c1: sub r14, r10
    r14 = t173;

    // 0x141a9a4c4: sub r14, rdi
    r14 = t174;

    // 0x141a9a4d1: add rcx, r14
    rcx = t175;

    // 0x141a9a4d4: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2805;

    // 0x141a9a4d8: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x141a9a4df: add r8, rax
    r8 = t176;

    // 0x141a9a4e2: add r8, qword ptr [rbp - 0x10]
    r8 = t177;

    // 0x141a9a4e6: add r8, r10
    r8 = t178;

    // 0x141a9a4e9: add r8, rdi
    r8 = t179;

    // 0x141a9a4f6: add rax, r8
    rax = t180;

    // 0x141a9a4f9: imul rcx, r13
    rcx = t181;

    // 0x141a9a4fd: add rax, rcx
    rax = t182;

    // 0x141a9a504: mov r8, qword ptr [rdx + 0xf0]
    r8 = v2406;

    // 0x141a9a514: mov r9, r8
    r9 = v5496;

    // 0x141a9a528: mov rax, rdi
    rax = v5534;

    // 0x141a9a536: mov rsi, r15
    rsi = v5547;

    // 0x141a9a548: add rsi, rcx
    rsi = v5560;

    // 0x141a9a54b: mov rcx, rsi
    rcx = v5575;

    // 0x141a9a54e: add rsi, rax
    rsi = v5540;

    // 0x141a9a590: mov r11, rsi
    r11 = v5585;

    // 0x141a9a607: mov rax, qword ptr [rbp - 0x10]
    rax = v5496;

    // 0x141a9a61e: mov rcx, r10
    rcx = v5613;

    // 0x141a9a627: mov r8, qword ptr [rbp - 0x90]
    r8 = v5595;

    // 0x141a9a640: mov r9, qword ptr [rbp - 0x20]
    r9 = v2805;

    // 0x141a9a644: mov r8, qword ptr [r9 + 8]
    r8 = v2048;

    // 0x141a9a648: mov r9, qword ptr [r9 + 0x30]
    r9 = v2050;

    // 0x141a9a657: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2952;

    // 0x141a9a65e: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3244;

    // 0x141a9a6ac: mov r12, qword ptr [rbp - 0x28]
    r12 = v2835;

    // 0x141a9a6be: or rax, qword ptr [rbp - 0x68]
    rax = v5285;

    // 0x141a9a6c2: sub r8, rdx
    r8 = t183;

    // 0x141a9a6c5: imul r8, rax
    r8 = t184;

    // 0x141a9a6c9: mov r15, rax
    r15 = v6141;

    // 0x141a9a6d0: add r8, rdx
    r8 = t185;

    // 0x141a9a6d3: mov r14, qword ptr [rbp - 0x98]
    r14 = v4931;

    // 0x141a9a6da: mov eax, r14d
    rax = t186;

    // 0x141a9a6dd: and eax, 0x7aba178
    rax = t187;

    // 0x141a9a6e2: add eax, eax
    rax = t188;

    // 0x141a9a6e9: lea edi, [r14 + rcx]
    rdi = t189;

    // 0x141a9a6ed: and edi, r13d
    rdi = t190;

    // 0x141a9a6f0: neg eax
    rax = t191;

    // 0x141a9a6f2: add eax, r14d
    rax = t192;

    // 0x141a9a6f5: add eax, 0x27aba178
    rax = t193;

    // 0x141a9a6fa: and eax, r13d
    rax = t194;

    // 0x141a9a6fd: mov r11, r14
    r11 = v6181;

    // 0x141a9a700: shr r11, 0x1e
    r11 = t195;

    // 0x141a9a704: mov rdx, r14
    rdx = v6181;

    // 0x141a9a707: shr rdx, 0x1d
    rdx = t196;

    // 0x141a9a70b: and edx, 0x3ce63617
    rdx = t197;

    // 0x141a9a716: setb r9b
    r9 = t198;

    // 0x141a9a71e: seta cl
    rcx = t199;

    // 0x141a9a721: add r11d, r9d
    r11 = t200;

    // 0x141a9a72a: lea edi, [r11 + r10]
    rdi = t201;

    // 0x141a9a72e: mov ebx, edi
    rbx = t201;

    // 0x141a9a730: and ebx, r13d
    rbx = t202;

    // 0x141a9a733: sub edi, edx
    rdi = t203;

    // 0x141a9a735: sub edi, ecx
    rdi = t204;

    // 0x141a9a737: and r13d, edi
    r13 = t205;

    // 0x141a9a73a: shl rdi, 0x1e
    rdi = t206;

    // 0x141a9a73e: or rax, rdi
    rax = t207;

    // 0x141a9a741: mov rdi, r14
    rdi = v6181;

    // 0x141a9a744: shr rdi, 0x3c
    rdi = t208;

    // 0x141a9a748: shr r14, 0x3b
    r14 = t209;

    // 0x141a9a74c: and r14b, 0xa
    r14 = t210;

    // 0x141a9a757: sete r11b
    r11 = t211;

    // 0x141a9a75b: and r9b, r11b
    r9 = t212;

    // 0x141a9a761: setb r10b
    r10 = t213;

    // 0x141a9a765: or r10b, r9b
    r10 = t214;

    // 0x141a9a76b: seta bl
    rbx = t215;

    // 0x141a9a76e: add edx, ecx
    rdx = t216;

    // 0x141a9a770: neg edx
    rdx = t217;

    // 0x141a9a778: sete dl
    rdx = t218;

    // 0x141a9a77b: and cl, dl
    rcx = t219;

    // 0x141a9a77d: or cl, bl
    rcx = t220;

    // 0x141a9a77f: or cl, r14b
    rcx = t221;

    // 0x141a9a782: add r10b, dil
    r10 = t222;

    // 0x141a9a785: sub r10b, cl
    r10 = t223;

    // 0x141a9a788: and rax, rsi
    rax = t224;

    // 0x141a9a78b: add r10b, 5
    r10 = t225;

    // 0x141a9a78f: movzx ecx, r10b
    rcx = t226;

    // 0x141a9a793: shl rcx, 0x3c
    rcx = t227;

    // 0x141a9a797: or rax, rcx
    rax = t228;

    // 0x141a9a79a: mov r13, qword ptr [rbp - 0x18]
    r13 = v5970;

    // 0x141a9a79e: sub r13, rax
    r13 = t229;

    // 0x141a9a7ab: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4081;

    // 0x141a9a7b2: mov r9, r10
    r9 = v6550;

    // 0x141a9a7bc: mov rsi, r9
    rsi = v6561;

    // 0x141a9a7c3: mov rdx, r9
    rdx = v6561;

    // 0x141a9a7c6: mov bl, byte ptr [rbp - 2]
    rbx = t230;

    // 0x141a9a7c9: mov ecx, ebx
    rcx = t231;

    // 0x141a9a7d3: imul r13, r15
    r13 = t232;

    // 0x141a9a7d7: add r13, rax
    r13 = t233;

    // 0x141a9a7eb: mov rdi, r10
    rdi = v6550;

    // 0x141a9a7f5: mov rsi, rdi
    rsi = v6631;

    // 0x141a9a7fc: mov r9, rdi
    r9 = v6631;

    // 0x141a9a7ff: mov ecx, ebx
    rcx = t234;

    // 0x141a9a82a: add rdi, qword ptr [rbp - 0x10]
    rdi = v6692;

    // 0x141a9a854: mov rax, qword ptr [rbp - 0x48]
    rax = v3452;

    // 0x141a9a85c: mov r11, qword ptr [rbp - 0x20]
    r11 = v2805;

    // 0x141a9a860: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5477;

    // 0x141a9a879: mov r9, r10
    r9 = v6550;

    // 0x141a9a883: mov rax, r9
    rax = v6788;

    // 0x141a9a88a: mov r8, r9
    r8 = v6788;

    // 0x141a9a88d: mov bl, byte ptr [rbp - 1]
    rbx = t235;

    // 0x141a9a890: mov ecx, ebx
    rcx = t236;

    // 0x141a9a8ab: mov rcx, r10
    rcx = v6550;

    // 0x141a9a8b5: mov rax, rcx
    rax = v6853;

    // 0x141a9a8bc: mov r10, rcx
    r10 = v6853;

    // 0x141a9a8bf: mov r11, rcx
    r11 = v6853;

    // 0x141a9a8c2: mov ecx, ebx
    rcx = t237;

    // 0x141a9a91c: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3259;

    // 0x141a9a920: add rcx, rsi
    rcx = t238;

    // 0x141a9a927: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3333;

    // 0x141a9a92e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5418;

    // 0x141a9a939: sub rsi, rcx
    rsi = t239;

    // 0x141a9a93c: add r9, rsi
    r9 = t240;

    // 0x141a9a93f: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3798;

    // 0x141a9a943: or r15, rdx
    r15 = t241;

    // 0x141a9a946: imul r9, r15
    r9 = t242;

    // 0x141a9a94a: mov r10, r15
    r10 = v7017;

    // 0x141a9a94d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4161;

    // 0x141a9a951: or r10, rsi
    r10 = t243;

    // 0x141a9a954: imul r10, rdi
    r10 = t244;

    // 0x141a9a958: sub r14, r10
    r14 = t245;

    // 0x141a9a95b: add r8, r14
    r8 = t246;

    // 0x141a9a95e: add r14, rax
    r14 = t247;

    // 0x141a9a961: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4351;

    // 0x141a9a969: sub r14, r8
    r14 = v7059;

    // 0x141a9a976: add r11, r14
    r11 = t248;

    // 0x141a9a983: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3474;

    // 0x141a9a9a6: add rbx, rax
    rbx = v7105;

    // 0x141a9a9a9: imul rbx, rdx
    rbx = t249;

    // 0x141a9a9b1: sub rax, rbx
    rax = t250;

    // 0x141a9a9be: add r13, rax
    r13 = t251;

    // 0x141a9a9c1: imul r13, rsi
    r13 = v7140;

    // 0x141a9a9c5: sub rax, r13
    rax = t252;

    // 0x141a9a9c8: add r15, rax
    r15 = t253;

    // 0x141a9a9cf: sub rax, r15
    rax = v7152;

    // 0x141a9a9dc: add rbx, rax
    rbx = t254;

    // 0x141a9a9df: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4740;

    // 0x141a9a9e3: imul rbx, rcx
    rbx = t255;

    // 0x141a9a9e7: sub rax, rbx
    rax = t256;

    // 0x141a9a9f4: add rsi, rax
    rsi = t257;

    // 0x141a9a9f7: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5159;

    // 0x141a9a9fe: imul rsi, rdx
    rsi = v7206;

    // 0x141a9aa02: sub rax, rsi
    rax = t258;

    // 0x141a9aa0f: add r12, rax
    r12 = t259;

    // 0x141a9aa12: mov rax, qword ptr [rbp - 0x68]
    rax = v5285;

    // 0x141a9aa16: imul r12, rax
    r12 = t260;

    // 0x141a9aa1a: or rax, rdx
    rax = t261;

    // 0x141a9aa1d: imul r11, rcx
    r11 = t262;

    // 0x141a9aa21: sub rdi, r8
    rdi = v6725;

    // 0x141a9aa24: sub rdi, r10
    rdi = t263;

    // 0x141a9aa27: sub rdi, r11
    rdi = t264;

    // 0x141a9aa2a: imul rdi, rax
    rdi = t265;

    // 0x141a9aa2e: add r10, qword ptr [rbp - 0x10]
    r10 = t266;

    // 0x141a9aa32: add r10, r8
    r10 = v7283;

    // 0x141a9aa35: add r10, r11
    r10 = t267;

    // 0x141a9aa42: add rax, r10
    rax = t268;

    // 0x141a9aa45: add rax, rdi
    rax = t269;

    // 0x141a9aa48: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2805;

    // 0x141a9aa5d: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2835;

    // 0x141a9aa64: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3284;

    // 0x141a9aa6b: sub r10, rax
    r10 = t270;

    // 0x141a9aa6e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6141;

    // 0x141a9aa72: imul r10, rcx
    r10 = t271;

    // 0x141a9aa76: mov r8, qword ptr [rbp - 0x48]
    r8 = v6957;

    // 0x141a9aa7a: add r8, rax
    r8 = t272;

    // 0x141a9aa7d: add r10, r8
    r10 = t273;

    // 0x141a9aa87: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3303;

    // 0x141a9aa8e: sub r10, rax
    r10 = t274;

    // 0x141a9aa91: imul r10, rcx
    r10 = t275;

    // 0x141a9aa95: add r10, r8
    r10 = t276;

    // 0x141a9aa9f: mov rcx, rdx
    rcx = v7325;

    // 0x141a9aaa2: mov r8, qword ptr [rbp - 0x88]
    r8 = v3333;

    // 0x141a9aaa9: add r8, r9
    r8 = t277;

    // 0x141a9aaac: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5418;

    // 0x141a9aab0: lea rax, [r8 + rdx]
    rax = t278;

    // 0x141a9aab4: mov r10, r8
    r10 = v7431;

    // 0x141a9aab7: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2807;

    // 0x141a9aabe: sub r8, rax
    r8 = t279;

    // 0x141a9aadb: add rdi, r8
    rdi = t280;

    // 0x141a9aade: imul rdi, qword ptr [rbp - 0x60]
    rdi = v7474;

    // 0x141a9aae3: mov rax, qword ptr [rbp - 0xc8]
    rax = v4380;

    // 0x141a9aaea: sub rax, r10
    rax = t281;

    // 0x141a9aaed: sub rax, rdi
    rax = t282;

    // 0x141a9aaf0: mov r8, rax
    r8 = v7496;

    // 0x141a9aafd: add rax, r8
    rax = t283;

    // 0x141a9ab05: mov r11, qword ptr [rbp - 0xf0]
    r11 = v2820;

    // 0x141a9ab0c: mov r8, r11
    r8 = v7520;

    // 0x141a9ab0f: sub r8, r10
    r8 = t284;

    // 0x141a9ab12: add r8, qword ptr [rbp - 0xb8]
    r8 = t285;

    // 0x141a9ab19: sub r8, rdi
    r8 = t286;

    // 0x141a9ab1c: sub r8, rax
    r8 = v7540;

    // 0x141a9ab29: add r10, r8
    r10 = t287;

    // 0x141a9ab2c: imul r10, qword ptr [rbp - 0x78]
    r10 = t288;

    // 0x141a9ab31: add r9, qword ptr [rbp - 0x50]
    r9 = t289;

    // 0x141a9ab35: add r9, rdi
    r9 = t290;

    // 0x141a9ab38: add r9, rax
    r9 = v7578;

    // 0x141a9ab45: add rax, r9
    rax = t291;

    // 0x141a9ab48: add rax, r10
    rax = t292;

    // 0x141a9ab4b: mov r9, rcx
    r9 = v7427;

    // 0x141a9ab5f: add rax, qword ptr [rbp - 0xd8]
    rax = t293;

    // 0x141a9ab66: imul rax, qword ptr [rbp - 0x80]
    rax = t294;

    // 0x141a9ab80: add r14, r11
    r14 = v7520;

    // 0x141a9ab83: sub rcx, rax
    rcx = t295;

    // 0x141a9ab86: sub rcx, r11
    rcx = t296;

    // 0x141a9ab93: add r8, rcx
    r8 = t297;

    // 0x141a9ab96: imul r8, qword ptr [rbp - 0x60]
    r8 = v7684;

    // 0x141a9aba8: add rax, rcx
    rax = t298;

    // 0x141a9abab: add rax, r8
    rax = t299;

    // 0x141a9abae: add rax, 0x420da
    rax = t300;

    // 0x141a9abc2: add r14, qword ptr [rbp - 0x58]
    r14 = t301;

    // 0x141a9abc6: add r14, r13
    r14 = t302;

    // 0x141a9abc9: add r14, r15
    r14 = v7760;

    // 0x141a9abcc: add r14, rbx
    r14 = t303;

    // 0x141a9abcf: add r14, rsi
    r14 = t304;

    // 0x141a9abd2: add r14, r12
    r14 = t305;

    // 0x141a9abdf: add rax, r14
    rax = t306;

    // 0x141a9abe2: add rax, qword ptr [rbp - 0x38]
    rax = t307;

    // 0x141a9abe6: mov r12, r9
    r12 = v7612;

    // 0x141a9abf0: pop rbp
    rbp = v2057;

    // 0x1403b56fa: mov rsp, r12
    rsp = v7818;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6173;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6601;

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
    rax = v7317;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7375;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v7408;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14005582b: mov rsi, rdx
    rsi = v7902;

    // 0x14005582e: mov rax, rcx
    rax = v7846;

    // 0x140055831: movabs rdx, 0xc9d87022f00c6780
    rdx = 0xc9d87022f00c6780;

    // 0x14005583b: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140055845: mov r10, r8
    r10 = v7852;

    // 0x140055848: imul r10, r9
    r10 = t308;

    // 0x14005584c: mov rbx, r10
    rbx = v7990;

    // 0x14005584f: shr rbx, 0x20
    rbx = t309;

    // 0x140055853: mov rcx, r10
    rcx = v7990;

    // 0x140055856: shr rcx, 0x3c
    rcx = t310;

    // 0x14005585a: shr rbx, cl
    rbx = t311;

    // 0x14005585d: xor rbx, r10
    rbx = t312;

    // 0x140055860: imul rbx, r9
    rbx = t313;

    // 0x140055864: xor rbx, r8
    rbx = t314;

    // 0x14005586a: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14005587d: imul rax, rbx
    rax = t315;

    // 0x14005588b: xor rdi, r8
    rdi = t316;

    // 0x14005588e: xor rdi, rax
    rdi = t317;

    // 0x140055891: imul rbx, rdx
    rbx = t318;

    // 0x14005589c: sub rax, rbx
    rax = t319;

    // 0x14005589f: mov rcx, rdi
    rcx = v8065;

    // 0x1400558a2: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t320;
    *(uint8_t*)0x7fff001fee4e = t321;
    *(uint8_t*)0x7fff001fee4d = t322;
    *(uint8_t*)0x7fff001fee4c = t323;
    *(uint8_t*)0x7fff001fee4b = t324;
    *(uint8_t*)0x7fff001fee4a = t325;
    *(uint8_t*)0x7fff001fee49 = t326;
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
    *(uint8_t*)0x7fff001fee77 = t327;
    *(uint8_t*)0x7fff001fee76 = t328;
    *(uint8_t*)0x7fff001fee75 = t329;
    *(uint8_t*)0x7fff001fee74 = t330;
    *(uint8_t*)0x7fff001fee73 = t331;
    *(uint8_t*)0x7fff001fee72 = t332;
    *(uint8_t*)0x7fff001fee71 = t333;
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
    *(uint8_t*)0x7fff001fee97 = t334;
    *(uint8_t*)0x7fff001fee96 = t335;
    *(uint8_t*)0x7fff001fee95 = t336;
    *(uint8_t*)0x7fff001fee94 = t337;
    *(uint8_t*)0x7fff001fee93 = t338;
    *(uint8_t*)0x7fff001fee92 = t339;
    *(uint8_t*)0x7fff001fee91 = t340;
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
    *(uint8_t*)0x7fff001feecf = t341;
    *(uint8_t*)0x7fff001feece = t342;
    *(uint8_t*)0x7fff001feecd = t343;
    *(uint8_t*)0x7fff001feecc = t344;
    *(uint8_t*)0x7fff001feecb = t345;
    *(uint8_t*)0x7fff001feeca = t346;
    *(uint8_t*)0x7fff001feec9 = t347;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t348;
    *(uint8_t*)0x7fff001fee26 = t349;
    *(uint8_t*)0x7fff001fee25 = t350;
    *(uint8_t*)0x7fff001fee24 = t351;
    *(uint8_t*)0x7fff001fee23 = t352;
    *(uint8_t*)0x7fff001fee22 = t353;
    *(uint8_t*)0x7fff001fee21 = t354;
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
    *(uint8_t*)0x7fff001fef2f = t355;
    *(uint8_t*)0x7fff001fef2e = t356;
    *(uint8_t*)0x7fff001fef2d = t357;
    *(uint8_t*)0x7fff001fef2c = t358;
    *(uint8_t*)0x7fff001fef2b = t359;
    *(uint8_t*)0x7fff001fef2a = t360;
    *(uint8_t*)0x7fff001fef29 = t361;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t362;
    *(uint8_t*)0x7fff001fef3e = t363;
    *(uint8_t*)0x7fff001fef3d = t364;
    *(uint8_t*)0x7fff001fef3c = t365;
    *(uint8_t*)0x7fff001fef3b = t366;
    *(uint8_t*)0x7fff001fef3a = t367;
    *(uint8_t*)0x7fff001fef39 = t368;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t369;
    *(uint8_t*)0x7fff001fef46 = t370;
    *(uint8_t*)0x7fff001fef45 = t371;
    *(uint8_t*)0x7fff001fef44 = t372;
    *(uint8_t*)0x7fff001fef43 = t373;
    *(uint8_t*)0x7fff001fef42 = t374;
    *(uint8_t*)0x7fff001fef41 = t375;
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
    *(uint8_t*)0x7fff001fef67 = t376;
    *(uint8_t*)0x7fff001fef66 = t377;
    *(uint8_t*)0x7fff001fef65 = t378;
    *(uint8_t*)0x7fff001fef64 = t379;
    *(uint8_t*)0x7fff001fef63 = t380;
    *(uint8_t*)0x7fff001fef62 = t381;
    *(uint8_t*)0x7fff001fef61 = t382;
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
    *(uint8_t*)0x7fff001fef97 = t383;
    *(uint8_t*)0x7fff001fef96 = t384;
    *(uint8_t*)0x7fff001fef95 = t385;
    *(uint8_t*)0x7fff001fef94 = t386;
    *(uint8_t*)0x7fff001fef93 = t387;
    *(uint8_t*)0x7fff001fef92 = t388;
    *(uint8_t*)0x7fff001fef91 = t389;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t390;
    *(uint8_t*)0x7fff001fef9e = t391;
    *(uint8_t*)0x7fff001fef9d = t392;
    *(uint8_t*)0x7fff001fef9c = t393;
    *(uint8_t*)0x7fff001fef9b = t394;
    *(uint8_t*)0x7fff001fef9a = t395;
    *(uint8_t*)0x7fff001fef99 = t396;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t397;
    *(uint8_t*)0x7fff001fefb6 = t398;
    *(uint8_t*)0x7fff001fefb5 = t399;
    *(uint8_t*)0x7fff001fefb4 = t400;
    *(uint8_t*)0x7fff001fefb3 = t401;
    *(uint8_t*)0x7fff001fefb2 = t402;
    *(uint8_t*)0x7fff001fefb1 = t403;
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

    // 0x14045ab32: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14001700f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14001701d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140017032: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141a99c36: push rbp
    *(uint8_t*)0x7fff001fee37 = t376;
    *(uint8_t*)0x7fff001fee36 = t377;
    *(uint8_t*)0x7fff001fee35 = t378;
    *(uint8_t*)0x7fff001fee34 = t379;
    *(uint8_t*)0x7fff001fee33 = t380;
    *(uint8_t*)0x7fff001fee32 = t381;
    *(uint8_t*)0x7fff001fee31 = t382;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a99c4c: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v2807;

    // 0x141a99c5b: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v2820;

    // 0x141a99c7c: cmp r8, rax
    *(bytes<0>*)<sym> = 0x334e10af5a7f8e77;

    // 0x141a99c8f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x334e10af5a7f8e78;

    // 0x141a99c99: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2868;

    // 0x141a99cd4: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0xe9;
    *(uint8_t*)0x7fff001fee0e = 0x46;
    *(uint8_t*)0x7fff001fee0d = 0xc8;
    *(uint8_t*)0x7fff001fee0c = 0xc7;
    *(uint8_t*)0x7fff001fee0b = 0x2c;
    *(uint8_t*)0x7fff001fee0a = 0xdf;
    *(uint8_t*)0x7fff001fee09 = 0x6e;
    *(uint64_t*)0x7fff001fee08 = v2835;

    // 0x141a99ce8: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x5;
    *(uint8_t*)0x7fff001fed71 = 0x58;
    *(uint64_t*)0x7fff001fed70 = v2952;

    // 0x141a99de4: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x2;
    *(uint64_t*)0x7fff001fed80 = v3244;

    // 0x141a99df2: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t404;
    *(uint8_t*)0x7fff001fedde = t405;
    *(uint8_t*)0x7fff001feddd = t406;
    *(uint8_t*)0x7fff001feddc = t407;
    *(uint8_t*)0x7fff001feddb = t408;
    *(uint8_t*)0x7fff001fedda = t409;
    *(uint8_t*)0x7fff001fedd9 = t410;
    *(uint64_t*)0x7fff001fedd8 = v3259;

    // 0x141a99e0d: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t411;
    *(uint8_t*)0x7fff001fed56 = t412;
    *(uint8_t*)0x7fff001fed55 = t413;
    *(uint8_t*)0x7fff001fed54 = t414;
    *(uint8_t*)0x7fff001fed53 = t415;
    *(uint8_t*)0x7fff001fed52 = t416;
    *(uint8_t*)0x7fff001fed51 = t417;
    *(uint64_t*)0x7fff001fed50 = v3284;

    // 0x141a99e1b: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xee;
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x141a99e1f: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t418;
    *(uint8_t*)0x7fff001fed4e = t419;
    *(uint8_t*)0x7fff001fed4d = t420;
    *(uint8_t*)0x7fff001fed4c = t421;
    *(uint8_t*)0x7fff001fed4b = t422;
    *(uint8_t*)0x7fff001fed4a = t423;
    *(uint8_t*)0x7fff001fed49 = t424;
    *(uint64_t*)0x7fff001fed48 = v3303;

    // 0x141a99e29: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0xe2;
    *(uint8_t*)0x7fff001fedae = 0xff;
    *(uint8_t*)0x7fff001fedad = 0xbc;
    *(uint8_t*)0x7fff001fedac = 0xc2;
    *(uint8_t*)0x7fff001fedab = 0x8e;
    *(uint8_t*)0x7fff001fedaa = 0x2f;
    *(uint8_t*)0x7fff001feda9 = 0x88;
    *(uint64_t*)0x7fff001feda8 = v3333;

    // 0x141a99e42: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3368;

    // 0x141a99e8a: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3452;

    // 0x141a99e9b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3474;

    // 0x141a99ecd: mov ecx, edx
    *(bytes<0>*)<sym> = t425;

    // 0x141a99efd: mov ecx, edx
    *(bytes<0>*)<sym> = t426;

    // 0x141a99f3d: mov ecx, edx
    *(bytes<0>*)<sym> = t427;

    // 0x141a99f83: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = 0x6c;

    // 0x141a99f8d: mov ecx, edx
    *(bytes<0>*)<sym> = t428;

    // 0x141a99fa6: cmp r10, rcx
    *(bytes<0>*)<sym> = t429;

    // 0x141a99fb1: and ecx, ebx
    *(bytes<0>*)<sym> = t430;

    // 0x141a99fb6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t431;
    *(uint8_t*)0x7fff001fedb6 = t432;
    *(uint8_t*)0x7fff001fedb5 = t433;
    *(uint8_t*)0x7fff001fedb4 = t434;
    *(uint8_t*)0x7fff001fedb3 = t435;
    *(uint8_t*)0x7fff001fedb2 = t436;
    *(uint8_t*)0x7fff001fedb1 = t437;
    *(uint64_t*)0x7fff001fedb0 = v3798;

    // 0x141a99fdb: mov ecx, edx
    *(bytes<0>*)<sym> = t438;

    // 0x141a99fea: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t439;
    *(uint8_t*)0x7fff001fed5e = t440;
    *(uint8_t*)0x7fff001fed5d = t441;
    *(uint8_t*)0x7fff001fed5c = t442;
    *(uint8_t*)0x7fff001fed5b = t443;
    *(uint8_t*)0x7fff001fed5a = t444;
    *(uint8_t*)0x7fff001fed59 = t445;
    *(uint64_t*)0x7fff001fed58 = v3872;

    // 0x141a9a019: cmp r14, rax
    *(bytes<0>*)<sym> = 0xaa13e4b0fcd59fa2;

    // 0x141a9a0e7: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4161;

    // 0x141a9a115: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0xa4;
    *(uint8_t*)0x7fff001fed96 = 0xa9;
    *(uint8_t*)0x7fff001fed95 = 0xa8;
    *(uint8_t*)0x7fff001fed94 = 0x79;
    *(uint8_t*)0x7fff001fed93 = 0x18;
    *(uint8_t*)0x7fff001fed92 = 0xe4;
    *(uint8_t*)0x7fff001fed91 = 0x6d;
    *(uint64_t*)0x7fff001fed90 = v4081;

    // 0x141a9a151: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xea0017512415c062;

    // 0x141a9a185: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4351;

    // 0x141a9a193: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x29;
    *(uint8_t*)0x7fff001fed6e = 0x62;
    *(uint8_t*)0x7fff001fed6d = 0x4c;
    *(uint8_t*)0x7fff001fed6c = 0xfc;
    *(uint8_t*)0x7fff001fed6b = 0x3b;
    *(uint8_t*)0x7fff001fed6a = 0x88;
    *(uint8_t*)0x7fff001fed69 = 0x5e;
    *(uint64_t*)0x7fff001fed68 = v4380;

    // 0x141a9a1d2: mov ecx, esi
    *(bytes<0>*)<sym> = t446;

    // 0x141a9a212: mov ecx, esi
    *(bytes<0>*)<sym> = t447;

    // 0x141a9a252: mov ecx, esi
    *(bytes<0>*)<sym> = t448;

    // 0x141a9a29c: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = 0x5a;

    // 0x141a9a2a6: mov ecx, esi
    *(bytes<0>*)<sym> = t449;

    // 0x141a9a2bf: cmp rbx, rcx
    *(bytes<0>*)<sym> = t450;

    // 0x141a9a2cb: movzx ecx, dl
    *(bytes<0>*)<sym> = t451;
    *(bytes<0>*)<sym> = t452;

    // 0x141a9a2ce: and esi, ecx
    *(bytes<0>*)<sym> = t453;

    // 0x141a9a2d3: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t454;
    *(uint8_t*)0x7fff001fedbe = t455;
    *(uint8_t*)0x7fff001fedbd = t456;
    *(uint8_t*)0x7fff001fedbc = t457;
    *(uint8_t*)0x7fff001fedbb = t458;
    *(uint8_t*)0x7fff001fedba = t459;
    *(uint8_t*)0x7fff001fedb9 = t460;
    *(uint64_t*)0x7fff001fedb8 = v4740;

    // 0x141a9a2fb: mov ecx, esi
    *(bytes<0>*)<sym> = t461;

    // 0x141a9a30a: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t462;
    *(uint8_t*)0x7fff001fed7e = t463;
    *(uint8_t*)0x7fff001fed7d = t464;
    *(uint8_t*)0x7fff001fed7c = t465;
    *(uint8_t*)0x7fff001fed7b = t466;
    *(uint8_t*)0x7fff001fed7a = t467;
    *(uint8_t*)0x7fff001fed79 = t468;
    *(uint64_t*)0x7fff001fed78 = v4816;

    // 0x141a9a317: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t469;
    *(uint8_t*)0x7fff001fee1e = t470;
    *(uint8_t*)0x7fff001fee1d = t471;
    *(uint8_t*)0x7fff001fee1c = t472;
    *(uint8_t*)0x7fff001fee1b = t473;
    *(uint8_t*)0x7fff001fee1a = t474;
    *(uint8_t*)0x7fff001fee19 = t475;
    *(uint64_t*)0x7fff001fee18 = v4193;

    // 0x141a9a31e: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v4632;

    // 0x141a9a33a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t476;
    *(uint8_t*)0x7fff001fee26 = t477;
    *(uint8_t*)0x7fff001fee25 = t478;
    *(uint8_t*)0x7fff001fee24 = t479;
    *(uint8_t*)0x7fff001fee23 = t480;
    *(uint8_t*)0x7fff001fee22 = t481;
    *(uint8_t*)0x7fff001fee21 = t482;
    *(uint64_t*)0x7fff001fee20 = v4896;

    // 0x141a9a384: mov ecx, esi
    *(bytes<0>*)<sym> = t483;

    // 0x141a9a3af: mov ecx, esi
    *(bytes<0>*)<sym> = t484;

    // 0x141a9a3e2: mov ecx, esi
    *(bytes<0>*)<sym> = t485;

    // 0x141a9a419: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5159;

    // 0x141a9a43a: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t486;
    *(uint8_t*)0x7fff001fed9e = t487;
    *(uint8_t*)0x7fff001fed9d = t488;
    *(uint8_t*)0x7fff001fed9c = t489;
    *(uint8_t*)0x7fff001fed9b = t490;
    *(uint8_t*)0x7fff001fed9a = t491;
    *(uint8_t*)0x7fff001fed99 = t492;
    *(uint64_t*)0x7fff001fed98 = v4931;

    // 0x141a9a457: mov ecx, esi
    *(bytes<0>*)<sym> = t493;

    // 0x141a9a470: cmp r13, rcx
    *(bytes<0>*)<sym> = t494;

    // 0x141a9a47b: movzx ecx, dl
    *(bytes<0>*)<sym> = t495;
    *(bytes<0>*)<sym> = t496;

    // 0x141a9a47e: and eax, ecx
    *(bytes<0>*)<sym> = t497;

    // 0x141a9a483: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t498;
    *(uint8_t*)0x7fff001fedce = t499;
    *(uint8_t*)0x7fff001fedcd = t500;
    *(uint8_t*)0x7fff001fedcc = t501;
    *(uint8_t*)0x7fff001fedcb = t502;
    *(uint8_t*)0x7fff001fedca = t503;
    *(uint8_t*)0x7fff001fedc9 = t504;
    *(uint64_t*)0x7fff001fedc8 = v5285;

    // 0x141a9a4a7: mov ecx, esi
    *(bytes<0>*)<sym> = t505;

    // 0x141a9a4db: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xe6;
    *(uint8_t*)0x7fff001fee06 = 0x95;
    *(uint8_t*)0x7fff001fee05 = 0xef;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x24;
    *(uint8_t*)0x7fff001fee02 = 0x32;
    *(uint8_t*)0x7fff001fee01 = 0x3a;
    *(uint64_t*)0x7fff001fee00 = v5418;

    // 0x141a9a500: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t506;
    *(uint8_t*)0x7fff001fedfe = t507;
    *(uint8_t*)0x7fff001fedfd = t508;
    *(uint8_t*)0x7fff001fedfc = t509;
    *(uint8_t*)0x7fff001fedfb = t510;
    *(uint8_t*)0x7fff001fedfa = t511;
    *(uint8_t*)0x7fff001fedf9 = t512;
    *(uint64_t*)0x7fff001fedf8 = v5477;

    // 0x141a9a50b: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5496;

    // 0x141a9a544: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5560;

    // 0x141a9a55e: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5595;

    // 0x141a9a5a3: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a9a5ac: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a9a5d4: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a9a5e5: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a9a62e: cmp qword ptr [rbp - 0x18], r8
    *(bytes<0>*)<sym> = v5560;

    // 0x141a9a639: cmp r8, r10
    *(bytes<0>*)<sym> = v5929;

    // 0x141a9a64c: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t513;
    *(uint8_t*)0x7fff001fee1e = t514;
    *(uint8_t*)0x7fff001fee1d = t515;
    *(uint8_t*)0x7fff001fee1c = t516;
    *(uint8_t*)0x7fff001fee1b = t517;
    *(uint8_t*)0x7fff001fee1a = t518;
    *(uint8_t*)0x7fff001fee19 = t519;
    *(uint64_t*)0x7fff001fee18 = v5970;

    // 0x141a9a665: mov qword ptr [r15 + r9], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x5;
    *(uint8_t*)0x7fff001ff009 = 0x58;
    *(uint64_t*)0x7fff001ff008 = v5985;

    // 0x141a9a66f: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a9a67a: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a9a6cc: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t520;
    *(uint8_t*)0x7fff001fedf6 = t521;
    *(uint8_t*)0x7fff001fedf5 = t522;
    *(uint8_t*)0x7fff001fedf4 = t523;
    *(uint8_t*)0x7fff001fedf3 = t502;
    *(uint8_t*)0x7fff001fedf2 = t503;
    *(uint8_t*)0x7fff001fedf1 = t504;
    *(uint64_t*)0x7fff001fedf0 = v6141;

    // 0x141a9a6da: mov eax, r14d
    *(bytes<0>*)<sym> = t524;

    // 0x141a9a6dd: and eax, 0x7aba178
    *(bytes<0>*)<sym> = t525;

    // 0x141a9a6e2: add eax, eax
    *(bytes<0>*)<sym> = t526;

    // 0x141a9a6e9: lea edi, [r14 + rcx]
    *(bytes<0>*)<sym> = t527;

    // 0x141a9a6ed: and edi, r13d
    *(bytes<0>*)<sym> = t528;

    // 0x141a9a6f0: neg eax
    *(bytes<0>*)<sym> = t529;

    // 0x141a9a6f2: add eax, r14d
    *(bytes<0>*)<sym> = t530;

    // 0x141a9a6f5: add eax, 0x27aba178
    *(bytes<0>*)<sym> = t531;

    // 0x141a9a6fa: and eax, r13d
    *(bytes<0>*)<sym> = t532;

    // 0x141a9a70b: and edx, 0x3ce63617
    *(bytes<0>*)<sym> = t533;

    // 0x141a9a714: cmp edi, ecx
    *(bytes<0>*)<sym> = t534;

    // 0x141a9a71c: cmp eax, edi
    *(bytes<0>*)<sym> = t535;

    // 0x141a9a721: add r11d, r9d
    *(bytes<0>*)<sym> = t536;

    // 0x141a9a72a: lea edi, [r11 + r10]
    *(bytes<0>*)<sym> = t537;

    // 0x141a9a730: and ebx, r13d
    *(bytes<0>*)<sym> = t538;

    // 0x141a9a733: sub edi, edx
    *(bytes<0>*)<sym> = t539;

    // 0x141a9a735: sub edi, ecx
    *(bytes<0>*)<sym> = t540;

    // 0x141a9a737: and r13d, edi
    *(bytes<0>*)<sym> = t541;

    // 0x141a9a750: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = t542;

    // 0x141a9a75e: cmp ebx, r10d
    *(bytes<0>*)<sym> = t543;

    // 0x141a9a768: cmp r13d, ebx
    *(bytes<0>*)<sym> = t544;

    // 0x141a9a76e: add edx, ecx
    *(bytes<0>*)<sym> = t545;

    // 0x141a9a770: neg edx
    *(bytes<0>*)<sym> = t546;

    // 0x141a9a772: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t547;

    // 0x141a9a78f: movzx ecx, r10b
    *(bytes<0>*)<sym> = t548;
    *(bytes<0>*)<sym> = t549;

    // 0x141a9a7c9: mov ecx, ebx
    *(bytes<0>*)<sym> = t550;

    // 0x141a9a7ff: mov ecx, ebx
    *(bytes<0>*)<sym> = t550;

    // 0x141a9a84a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x62;
    *(uint8_t*)0x7fff001fee26 = 0x98;
    *(uint8_t*)0x7fff001fee25 = 0x1f;
    *(uint8_t*)0x7fff001fee24 = 0xa2;
    *(uint8_t*)0x7fff001fee23 = 0xbd;
    *(uint8_t*)0x7fff001fee22 = 0xd3;
    *(uint8_t*)0x7fff001fee21 = 0x7e;
    *(uint64_t*)0x7fff001fee20 = v6710;

    // 0x141a9a864: mov qword ptr [r11], rcx
    *(uint8_t*)0x7fff001fee47 = t551;
    *(uint8_t*)0x7fff001fee46 = t552;
    *(uint8_t*)0x7fff001fee45 = t553;
    *(uint8_t*)0x7fff001fee44 = t554;
    *(uint8_t*)0x7fff001fee43 = t555;
    *(uint8_t*)0x7fff001fee42 = t556;
    *(uint8_t*)0x7fff001fee41 = t557;
    *(uint64_t*)0x7fff001fee40 = v6751;

    // 0x141a9a867: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t558;
    *(uint8_t*)0x7fff001fee4e = t559;
    *(uint8_t*)0x7fff001fee4d = t560;
    *(uint8_t*)0x7fff001fee4c = t561;
    *(uint8_t*)0x7fff001fee4b = t562;
    *(uint8_t*)0x7fff001fee4a = t563;
    *(uint8_t*)0x7fff001fee49 = t564;
    *(uint64_t*)0x7fff001fee48 = v6173;

    // 0x141a9a890: mov ecx, ebx
    *(bytes<0>*)<sym> = t565;

    // 0x141a9a89a: mov qword ptr [r11 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t566;
    *(uint8_t*)0x7fff001fee76 = t567;
    *(uint8_t*)0x7fff001fee75 = t568;
    *(uint8_t*)0x7fff001fee74 = t569;
    *(uint8_t*)0x7fff001fee73 = t570;
    *(uint8_t*)0x7fff001fee72 = t571;
    *(uint8_t*)0x7fff001fee71 = t572;
    *(uint64_t*)0x7fff001fee70 = v6601;

    // 0x141a9a8c2: mov ecx, ebx
    *(bytes<0>*)<sym> = t565;

    // 0x141a9a923: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t573;
    *(uint8_t*)0x7fff001fedee = t574;
    *(uint8_t*)0x7fff001feded = t575;
    *(uint8_t*)0x7fff001fedec = t576;
    *(uint8_t*)0x7fff001fedeb = t577;
    *(uint8_t*)0x7fff001fedea = t578;
    *(uint8_t*)0x7fff001fede9 = t579;
    *(uint64_t*)0x7fff001fede8 = v6957;

    // 0x141a9a935: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xc9;
    *(uint8_t*)0x7fff001fede6 = 0x95;
    *(uint8_t*)0x7fff001fede5 = 0xab;
    *(uint8_t*)0x7fff001fede4 = 0xc2;
    *(uint8_t*)0x7fff001fede3 = 0xb2;
    *(uint8_t*)0x7fff001fede2 = 0x61;
    *(uint8_t*)0x7fff001fede1 = 0xc2;
    *(uint64_t*)0x7fff001fede0 = v6980;

    // 0x141a9a9ad: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t580;
    *(uint8_t*)0x7fff001fedde = t581;
    *(uint8_t*)0x7fff001feddd = t582;
    *(uint8_t*)0x7fff001feddc = t583;
    *(uint8_t*)0x7fff001feddb = t584;
    *(uint8_t*)0x7fff001fedda = t585;
    *(uint8_t*)0x7fff001fedd9 = t586;
    *(uint64_t*)0x7fff001fedd8 = v7115;

    // 0x141a9aa4c: mov qword ptr [rdx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t587;
    *(uint8_t*)0x7fff001fef36 = t588;
    *(uint8_t*)0x7fff001fef35 = t589;
    *(uint8_t*)0x7fff001fef34 = t590;
    *(uint8_t*)0x7fff001fef33 = t591;
    *(uint8_t*)0x7fff001fef32 = t592;
    *(uint8_t*)0x7fff001fef31 = t593;
    *(uint64_t*)0x7fff001fef30 = v7317;

    // 0x141a9aa80: mov qword ptr [rdx + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t594;
    *(uint8_t*)0x7fff001fef46 = t595;
    *(uint8_t*)0x7fff001fef45 = t596;
    *(uint8_t*)0x7fff001fef44 = t597;
    *(uint8_t*)0x7fff001fef43 = t598;
    *(uint8_t*)0x7fff001fef42 = t599;
    *(uint8_t*)0x7fff001fef41 = t600;
    *(uint64_t*)0x7fff001fef40 = v7375;

    // 0x141a9aa98: mov qword ptr [rdx + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t601;
    *(uint8_t*)0x7fff001fefb6 = t602;
    *(uint8_t*)0x7fff001fefb5 = t603;
    *(uint8_t*)0x7fff001fefb4 = t604;
    *(uint8_t*)0x7fff001fefb3 = t605;
    *(uint8_t*)0x7fff001fefb2 = t606;
    *(uint8_t*)0x7fff001fefb1 = t607;
    *(uint64_t*)0x7fff001fefb0 = v7408;

    // 0x141a9ab4e: mov qword ptr [rcx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t608;
    *(uint8_t*)0x7fff001fefde = t609;
    *(uint8_t*)0x7fff001fefdd = t610;
    *(uint8_t*)0x7fff001fefdc = t611;
    *(uint8_t*)0x7fff001fefdb = t612;
    *(uint8_t*)0x7fff001fefda = t613;
    *(uint8_t*)0x7fff001fefd9 = t614;
    *(uint64_t*)0x7fff001fefd8 = v7604;

    // 0x141a9abb4: mov qword ptr [r9 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t615;
    *(uint8_t*)0x7fff001fefe6 = t616;
    *(uint8_t*)0x7fff001fefe5 = t617;
    *(uint8_t*)0x7fff001fefe4 = t618;
    *(uint8_t*)0x7fff001fefe3 = t619;
    *(uint8_t*)0x7fff001fefe2 = t620;
    *(uint8_t*)0x7fff001fefe1 = t621;
    *(uint64_t*)0x7fff001fefe0 = v7722;

    // 0x141a9abbb: mov qword ptr [r9 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7698;

    // 0x1403b56fd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x57;
    *(uint64_t*)0x7fff001fee38 = 0x1403b5702;

    // 0x1403b570a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x57;
    *(uint64_t*)0x7fff001feff8 = 0x1403b570e;

    // 0x140055822: push r14
    *(uint8_t*)0x7fff001feff7 = t622;
    *(uint8_t*)0x7fff001feff6 = t623;
    *(uint8_t*)0x7fff001feff5 = t624;
    *(uint8_t*)0x7fff001feff4 = t625;
    *(uint8_t*)0x7fff001feff3 = t626;
    *(uint8_t*)0x7fff001feff2 = t627;
    *(uint8_t*)0x7fff001feff1 = t628;
    *(uint64_t*)0x7fff001feff0 = v7858;

    // 0x140055824: push rsi
    *(uint8_t*)0x7fff001fefef = t629;
    *(uint8_t*)0x7fff001fefee = t630;
    *(uint8_t*)0x7fff001fefed = t631;
    *(uint8_t*)0x7fff001fefec = t632;
    *(uint8_t*)0x7fff001fefeb = t633;
    *(uint8_t*)0x7fff001fefea = t634;
    *(uint8_t*)0x7fff001fefe9 = t635;
    *(uint64_t*)0x7fff001fefe8 = v7866;

    // 0x140055825: push rdi
    *(uint8_t*)0x7fff001fefe7 = t636;
    *(uint8_t*)0x7fff001fefe6 = t637;
    *(uint8_t*)0x7fff001fefe5 = t638;
    *(uint8_t*)0x7fff001fefe4 = t639;
    *(uint8_t*)0x7fff001fefe3 = t640;
    *(uint8_t*)0x7fff001fefe2 = t641;
    *(uint8_t*)0x7fff001fefe1 = t642;
    *(uint64_t*)0x7fff001fefe0 = v7898;

    // 0x140055826: push rbx
    *(uint8_t*)0x7fff001fefdf = t643;
    *(uint8_t*)0x7fff001fefde = t644;
    *(uint8_t*)0x7fff001fefdd = t645;
    *(uint8_t*)0x7fff001fefdc = t646;
    *(uint8_t*)0x7fff001fefdb = t647;
    *(uint8_t*)0x7fff001fefda = t648;
    *(uint8_t*)0x7fff001fefd9 = t649;
    *(uint64_t*)0x7fff001fefd8 = v7896;

    // 0x140055867: mov qword ptr [rsi], rax
    *(uint8_t*)0x287 = t650;
    *(uint8_t*)0x286 = t651;
    *(uint8_t*)0x285 = t652;
    *(uint8_t*)0x284 = t653;
    *(uint8_t*)0x283 = t654;
    *(uint8_t*)0x282 = t655;
    *(uint8_t*)0x281 = t656;
    *(uint64_t*)0x280 = v7982;

    // 0x1400558a2: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x5;
    *(uint8_t*)0x7fff001fefa9 = 0x58;
    *(uint64_t*)0x7fff001fefa8 = 0x1400558a4;

    // 0x5083e416917f8458: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t657;
    *(uint8_t*)0x5083e416917f8458 = t657;

    // 0x5083e416917f845a: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t658;
    *(uint8_t*)0x5083e416917f8458 = t658;

    // 0x5083e416917f845c: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t659;
    *(uint8_t*)0x5083e416917f8458 = t659;

    // 0x5083e416917f845e: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t660;
    *(uint8_t*)0x5083e416917f8458 = t660;

    // 0x5083e416917f8460: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t661;
    *(uint8_t*)0x5083e416917f8458 = t661;

    // 0x5083e416917f8462: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t662;
    *(uint8_t*)0x5083e416917f8458 = t662;

    // 0x5083e416917f8464: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t663;
    *(uint8_t*)0x5083e416917f8458 = t663;

    // 0x5083e416917f8466: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t664;
    *(uint8_t*)0x5083e416917f8458 = t664;

    // 0x5083e416917f8468: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t665;
    *(uint8_t*)0x5083e416917f8458 = t665;

    // 0x5083e416917f846a: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t666;
    *(uint8_t*)0x5083e416917f8458 = t666;

    // 0x5083e416917f846c: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t667;
    *(uint8_t*)0x5083e416917f8458 = t667;

    // 0x5083e416917f846e: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t668;
    *(uint8_t*)0x5083e416917f8458 = t668;

    // 0x5083e416917f8470: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t669;
    *(uint8_t*)0x5083e416917f8458 = t669;

    // 0x5083e416917f8472: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t670;
    *(uint8_t*)0x5083e416917f8458 = t670;

    // 0x5083e416917f8474: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t671;
    *(uint8_t*)0x5083e416917f8458 = t671;

    // 0x5083e416917f8476: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t672;
    *(uint8_t*)0x5083e416917f8458 = t672;

    // 0x5083e416917f8478: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t673;
    *(uint8_t*)0x5083e416917f8458 = t673;

    // 0x5083e416917f847a: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t674;
    *(uint8_t*)0x5083e416917f8458 = t674;

    // 0x5083e416917f847c: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t675;
    *(uint8_t*)0x5083e416917f8458 = t675;

    // 0x5083e416917f847e: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t676;
    *(uint8_t*)0x5083e416917f8458 = t676;

    // 0x5083e416917f8480: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t677;
    *(uint8_t*)0x5083e416917f8458 = t677;

    // 0x5083e416917f8482: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t678;
    *(uint8_t*)0x5083e416917f8458 = t678;

    // 0x5083e416917f8484: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t679;
    *(uint8_t*)0x5083e416917f8458 = t679;

    // 0x5083e416917f8486: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t680;
    *(uint8_t*)0x5083e416917f8458 = t680;

    // 0x5083e416917f8488: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t681;
    *(uint8_t*)0x5083e416917f8458 = t681;

    // 0x5083e416917f848a: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t682;
    *(uint8_t*)0x5083e416917f8458 = t682;

    // 0x5083e416917f848c: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t683;
    *(uint8_t*)0x5083e416917f8458 = t683;

    // 0x5083e416917f848e: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t684;
    *(uint8_t*)0x5083e416917f8458 = t684;

    // 0x5083e416917f8490: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t685;
    *(uint8_t*)0x5083e416917f8458 = t685;

    // 0x5083e416917f8492: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t686;
    *(uint8_t*)0x5083e416917f8458 = t686;

    // 0x5083e416917f8494: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t687;
    *(uint8_t*)0x5083e416917f8458 = t687;

    // 0x5083e416917f8496: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t688;
    *(uint8_t*)0x5083e416917f8458 = t688;

    // 0x5083e416917f8498: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t689;
    *(uint8_t*)0x5083e416917f8458 = t689;

    // 0x5083e416917f849a: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t690;
    *(uint8_t*)0x5083e416917f8458 = t690;

    // 0x5083e416917f849c: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t691;
    *(uint8_t*)0x5083e416917f8458 = t691;

    // 0x5083e416917f849e: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t692;
    *(uint8_t*)0x5083e416917f8458 = t692;

    // 0x5083e416917f84a0: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t693;
    *(uint8_t*)0x5083e416917f8458 = t693;

    // 0x5083e416917f84a2: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t694;
    *(uint8_t*)0x5083e416917f8458 = t694;

    // 0x5083e416917f84a4: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t695;
    *(uint8_t*)0x5083e416917f8458 = t695;

    // 0x5083e416917f84a6: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t696;
    *(uint8_t*)0x5083e416917f8458 = t696;

    // 0x5083e416917f84a8: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t697;
    *(uint8_t*)0x5083e416917f8458 = t697;

    // 0x5083e416917f84aa: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t698;
    *(uint8_t*)0x5083e416917f8458 = t698;

    // 0x5083e416917f84ac: add byte ptr [rax], al
    *(uint8_t*)0x5083e416917f8458 = t699;
    *(uint8_t*)0x5083e416917f8458 = t699;
```
