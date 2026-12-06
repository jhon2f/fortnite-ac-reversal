# Devirtualized pseudocode — chain driver_1403a54ab

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a54ab` |
| seed | `0x85c97de29665ef9a` |
| insns_emulated | `3054` |
| expected_insns | `949` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18dd1778b56bd158` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 922 |
| raw mem_writes | 5227 |
| stmts after lifting | 2209 |
| constant-only writes before fold | 993 |
| constant-only writes after fold  | 993 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 479 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.34 |

## Final register state (meta.final_regs)

```
   rax = 0x18dd1778b56bc1a0
   rcx = 0xfe6b4953396806e7
   rdx = 0xad81aa1bb7f0e80d
   r12 = 0x7fff001ff090
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x18dd1778b56bd15a
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2989)
    t2 = zext<?>(v2992)
    t3 = zext<?>(v3000)
    t4 = zext<?>(v3003)
    t5 = zext<?>(v3011)
    t6 = zext<?>(v3020)
    t7 = zext<?>(v3023)
    t8 = zext<?>(v3031)
    t9 = zext<?>(v3040)
   t10 = zext<?>(v3043)
   t11 = zext<?>(v3052)
   t12 = (v3060 >> 0x1b)
   t13 = zext<?>(v3069)
   t14 = zext<?>(v3072)
   t15 = (v3080 >> 0x1a)
   t16 = zext<?>(v3089)
   t17 = concat(0x0, (((~(v3106) & ~(v3110)) == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v3122)
   t19 = zext<?>(v3133)
   t20 = zext<?>(v3142)
   t21 = (v3143 << 0x1b)
   t22 = (v3053 | v3153)
   t23 = zext<?>(v3167)
   t24 = (v3175 >> 0x36)
   t25 = (v3184 >> 0x35)
   t26 = zext<?>(v3193)
   t27 = zext<?>(v3201)
   t28 = concat(0x0, (((~(v3218) & ~(v3222)) == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v3233)
   t30 = concat(0x0, ((v3240 == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v3244)
   t32 = zext<?>(v3252)
   t33 = zext<?>(v3260)
   t34 = concat(extract<63:16>(v3177), (extract<15:0>(v3177) + zext<?>(v3270)))
   t35 = zext<?>(v3284)
   t36 = zext<?>(v3293)
   t37 = (v3294 << 0x36)
   t38 = (v3160 & v3309)
   t39 = (v3311 | v3302)
   t40 = (v3485 ^ v3483)
   t41 = (v3487 * v3483)
   t42 = (v3498 >> 0x3c)
   t43 = (v3507 >> 0x20)
   t44 = (v3509 >> (zext<64>(extract<7:0>(v3500)) & 0x3f))
   t45 = (v3516 ^ v3494)
   t46 = (v3532 ^ v3530)
   t47 = (v3534 * v3530)
   t48 = (v3545 >> 0x3c)
   t49 = (v3554 >> 0x20)
   t50 = (v3556 >> (zext<64>(extract<7:0>(v3547)) & 0x3f))
   t51 = (v3523 * v3483)
   t52 = (v3563 ^ v3541)
   t53 = (v3574 * v3530)
   t54 = (v3587 ^ v3585)
   t55 = (v3589 * v3585)
   t56 = (v3600 >> 0x3c)
   t57 = (v3609 >> 0x20)
   t58 = (v3611 >> (zext<64>(extract<7:0>(v3602)) & 0x3f))
   t59 = (v3618 ^ v3596)
   t60 = (v3625 * v3585)
   t61 = (v3632 ^ v3570)
   t62 = (v3643 ^ v3636)
   t63 = (v3654 ^ v3652)
   t64 = (v3667 * v3652)
   t65 = (v3678 >> 0x3c)
   t66 = (v3687 >> 0x20)
   t67 = (v3689 >> (zext<64>(extract<7:0>(v3680)) & 0x3f))
   t68 = (v3696 ^ v3674)
   t69 = (v3703 * v3652)
   t70 = (v3710 ^ v3570)
   t71 = (v3721 ^ v3714)
   t72 = (v3581 ^ v3570)
   t73 = (v3763 + v3745)
   t74 = (v3723 | v3645)
   t75 = concat(0x0, ((v3785 == 1) ? 0x1 : 0x0))
   t76 = (v2792 ^ v3789)
   t77 = (v3791 * v3789)
   t78 = (v3802 >> 0x3c)
   t79 = (v3811 >> 0x20)
   t80 = (v3813 >> (zext<64>(extract<7:0>(v3804)) & 0x3f))
   t81 = (v3820 ^ v3798)
   t82 = (v3827 * v3789)
   t83 = (v3834 ^ v3570)
   t84 = concat(0x0, ((v3853 == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v3859)
   t86 = (v3765 * v3860)
   t87 = (v3905 ^ v3903)
   t88 = (v3907 * v3903)
   t89 = (v3918 >> 0x3c)
   t90 = (v3927 >> 0x20)
   t91 = (v3929 >> (zext<64>(extract<7:0>(v3920)) & 0x3f))
   t92 = (v3936 ^ v3914)
   t93 = (v4075 * v3903)
   t94 = (v4088 ^ v4086)
   t95 = (v4090 * v4086)
   t96 = (v4101 >> 0x3c)
   t97 = (v4110 >> 0x20)
   t98 = (v4112 >> (zext<64>(extract<7:0>(v4103)) & 0x3f))
   t99 = (v4119 ^ v4097)
  t100 = (v4126 * v4086)
  t101 = (v4082 ^ v4133)
  t102 = (v4146 ^ v4144)
  t103 = (v4148 * v4144)
  t104 = (v4159 >> 0x3c)
  t105 = (v4168 >> 0x20)
  t106 = (v4170 >> (zext<64>(extract<7:0>(v4161)) & 0x3f))
  t107 = (v4184 ^ v4137)
  t108 = (v4177 ^ v4155)
  t109 = (v4193 * v4144)
  t110 = (v4200 ^ v4133)
  t111 = (v4211 ^ v4204)
  t112 = (v4253 - v3878)
  t113 = (v4213 | v4186)
  t114 = concat(0x0, ((v4272 == 1) ? 0x1 : 0x0))
  t115 = (v4291 ^ v4276)
  t116 = (v4293 * v4276)
  t117 = (v4304 >> 0x3c)
  t118 = (v4313 >> 0x20)
  t119 = (v4315 >> (zext<64>(extract<7:0>(v4306)) & 0x3f))
  t120 = (v4322 ^ v4300)
  t121 = (v4344 * v4276)
  t122 = concat(0x0, (0x1 & ((v4272 == 1) ? 0x1 : 0x0)))
  t123 = (v4351 ^ v4133)
  t124 = concat(0x0, ((v4377 == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v4384)
  t126 = zext<?>(v4387)
  t127 = (v4410 ^ v4408)
  t128 = (v4412 * v4408)
  t129 = (v4423 >> 0x3c)
  t130 = (v4432 >> 0x20)
  t131 = (v4434 >> (zext<64>(extract<7:0>(v4425)) & 0x3f))
  t132 = (v4441 ^ v4419)
  t133 = (v4448 * v4408)
  t134 = (v4455 ^ v4133)
  t135 = (v4263 + v3878)
  t136 = (v4485 - v4477)
  t137 = (v4495 + v4487)
  t138 = (v4497 * v4395)
  t139 = (v4513 ^ v4509)
  t140 = (v4515 * v4509)
  t141 = (v4526 >> 0x3c)
  t142 = (v4535 >> 0x20)
  t143 = (v4537 >> (zext<64>(extract<7:0>(v4528)) & 0x3f))
  t144 = (v4505 + v4477)
  t145 = (v4544 ^ v4522)
  t146 = (v4559 * v4509)
  t147 = (v4572 ^ v4570)
  t148 = (v4574 * v4570)
  t149 = (v4585 >> 0x3c)
  t150 = (v4594 >> 0x20)
  t151 = (v4596 >> (zext<64>(extract<7:0>(v4587)) & 0x3f))
  t152 = (v4603 ^ v4581)
  t153 = (v4610 * v4570)
  t154 = (v4566 ^ v4617)
  t155 = (v4628 ^ v4621)
  t156 = (v4639 ^ v4637)
  t157 = (v4641 * v4637)
  t158 = (v4652 >> 0x3c)
  t159 = (v4661 >> 0x20)
  t160 = (v4663 >> (zext<64>(extract<7:0>(v4654)) & 0x3f))
  t161 = (v4670 ^ v4648)
  t162 = (v4677 * v4637)
  t163 = (v4684 ^ v4617)
  t164 = (v4697 ^ v4695)
  t165 = (v4701 * v4695)
  t166 = (v4712 >> 0x3c)
  t167 = (v4721 >> 0x20)
  t168 = (v4723 >> (zext<64>(extract<7:0>(v4714)) & 0x3f))
  t169 = (v4737 ^ v4688)
  t170 = (v4739 | v4630)
  t171 = (v4730 ^ v4708)
  t172 = (v4753 * v4695)
  t173 = (v4760 ^ v4617)
  t174 = (v4771 ^ v4764)
  t175 = (v4806 - v4551)
  t176 = (v4773 | v4746)
  t177 = concat(0x0, ((v4825 == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v4841)
  t179 = (v4864 ^ v4862)
  t180 = (v4866 * v4862)
  t181 = (v4877 >> 0x3c)
  t182 = (v4886 >> 0x20)
  t183 = (v4888 >> (zext<64>(extract<7:0>(v4879)) & 0x3f))
  t184 = (v4895 ^ v4873)
  t185 = (v4902 * v4862)
  t186 = (v4909 ^ v4617)
  t187 = (v4931 - v4551)
  t188 = (v4933 - v4816)
  t189 = (v4949 + v4941)
  t190 = (v4951 * v4849)
  t191 = (v4816 + v5144)
  t192 = (v5159 + v4551)
  t193 = (v5169 - v5161)
  t194 = (v5388 - v4551)
  t195 = (v5390 - v4816)
  t196 = (v5398 - v5144)
  t197 = (v5422 + v5414)
  t198 = (v5161 + v3943)
  t199 = (v5448 + v5440)
  t200 = (v5496 & v5481)
  t201 = (v5494 >> 0x1d)
  t202 = (v5543 & v5481)
  t203 = zext<?>(v5648)
  t204 = (v5688 >> 0x1a)
  t205 = zext<?>(v5711)
  t206 = zext<?>(v5716)
  t207 = zext<?>(v5724)
  t208 = zext<?>(v5732)
  t209 = (v5742 >> 0x1b)
  t210 = zext<?>(v5760)
  t211 = zext<?>(v5763)
  t212 = zext<?>(v5824)
  t213 = zext<?>(v5854)
  t214 = (v5842 << 0x1b)
  t215 = (v5862 | v5733)
  t216 = (v5887 >> 0x36)
  t217 = concat(0x0, (((~(v5916) & ~(v5920)) == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v5955)
  t219 = (v5980 >> 0x3a)
  t220 = (v5631 >> 0x35)
  t221 = zext<?>(v6200)
  t222 = zext<?>(v6217)
  t223 = (v6236 & v6234)
  t224 = (v6226 << 0x36)
  t225 = (v6238 | v6245)
  t226 = (v6270 * v6252)
  t227 = (v6252 - v6276)
  t228 = (v6272 - v6276)
  t229 = (v6292 - v6288)
  t230 = (v6300 * v6308)
  t231 = (v6310 + v6288)
  t232 = (v6322 * v6276)
  t233 = (v6328 * v6276)
  t234 = (v6276 + v6314)
  t235 = (v6324 - v6314)
  t236 = (v6330 - v6314)
  t237 = (v6443 - v6445)
  t238 = (v6447 + v6424)
  t239 = (v6469 - v6445)
  t240 = (v6473 - v6463)
  t241 = (v6489 + v6481)
  t242 = (v6491 * v6308)
  t243 = (v6499 + v6463)
  t244 = (v6511 * v6445)
  t245 = (v6515 - v6503)
  t246 = (v6513 + v6531)
  t247 = -(v6531)
  t248 = (v6624 * v6308)
  t249 = (v6632 + v6602)
  t250 = (v6644 * v6646)
  t251 = (v6646 - v6652)
  t252 = (v6648 - v6652)
  t253 = (v6668 - v6662)
  t254 = (v6676 * v6308)
  t255 = (v6684 + v6662)
  t256 = (v6696 * v6652)
  t257 = (v6688 + v6652)
  t258 = (v6698 - v6688)
  t259 = (v6743 + v3745)
  t260 = (v6745 * v6762)
  t261 = (v6768 - v6764)
  t262 = (v6784 + v6776)
  t263 = (v6794 | v4388)
  t264 = (v6786 * v6796)
  t265 = (v6803 + v6764)
  t266 = (v6815 - v6807)
  t267 = (v6825 + v6817)
  t268 = (v6827 * v6308)
  t269 = (v6837 + v6807)
  t270 = (v6849 - v6841)
  t271 = (v6863 - v6841)
  t272 = (v6881 + v6873)
  t273 = (v6893 * v6762)
  t274 = (v6899 + v6895)
  t275 = (v6901 * v6796)
  t276 = (v6895 - v6909)
  t277 = (v6921 + v6913)
  t278 = (v6913 - v6931)
  t279 = (v6943 + v6935)
  t280 = (v6945 * v6835)
  t281 = (v6935 - v6953)
  t282 = (v6965 + v6957)
  t283 = (v6987 + v6979)
  t284 = concat(extract<63:8>(v6979), 0x1)
  t285 = concat(extract<63:8>(v6979), 0xe3)
  t286 = -(v6735)
  t287 = (v6636 + v7062)
  t288 = -(v6636)
  t289 = (v7130 * v7132)
  t290 = (v7161 * v7163)
  t291 = (v7183 - v7179)
  t292 = (v7191 * v4842)
  t293 = (v7199 + v7179)
  t294 = -(v7203)
  t295 = concat(extract<63:8>(v7311), ((v4825 == 0) ? 0x1 : 0x0))
  t296 = concat(extract<63:8>(v7311), (((v4825 == 0) ? 0x1 : 0x0) & 0xe2))
  t297 = zext<?>(v7354)
  t298 = (v7366 - v7364)
  t299 = (v7357 * v7368)
  t300 = (v7376 + v7364)
  t301 = (v6841 + v7418)
  t302 = (v7436 + v7428)
  t303 = (v7467 + v4459)
  t304 = (v7469 * v4388)
  t305 = (v7493 + v7477)
  t306 = (v7520 * v3860)
  t307 = (v7522 + v7481)
  t308 = (v7526 + v6909)
  t309 = (v7534 + v6931)
  t310 = (v7542 + v6953)
  t311 = (v7574 + v7566)
  t312 = (v7576 + v5462)
  t313 = (v7760 * v7758)
  t314 = (v7766 >> 0x20)
  t315 = (v7775 >> 0x3c)
  t316 = (v7768 >> (zext<64>(extract<7:0>(v7777)) & 0x3f))
  t317 = (v7784 ^ v7762)
  t318 = (v7791 * v7758)
  t319 = (v7798 ^ v7674)
  t320 = (v7822 * v7802)
  t321 = (v7828 ^ v7674)
  t322 = (v7830 ^ v7824)
  t323 = (v7802 * v7756)
  t324 = (v7848 - v7844)
  t325 = extract<63:56>(v2048)
  t326 = extract<55:48>(v2048)
  t327 = extract<47:40>(v2048)
  t328 = extract<39:32>(v2048)
  t329 = extract<31:24>(v2048)
  t330 = extract<23:16>(v2048)
  t331 = extract<15:8>(v2048)
  t332 = extract<63:56>(v2050)
  t333 = extract<55:48>(v2050)
  t334 = extract<47:40>(v2050)
  t335 = extract<39:32>(v2050)
  t336 = extract<31:24>(v2050)
  t337 = extract<23:16>(v2050)
  t338 = extract<15:8>(v2050)
  t339 = extract<63:56>(v2054)
  t340 = extract<55:48>(v2054)
  t341 = extract<47:40>(v2054)
  t342 = extract<39:32>(v2054)
  t343 = extract<31:24>(v2054)
  t344 = extract<23:16>(v2054)
  t345 = extract<15:8>(v2054)
  t346 = extract<63:56>(v2058)
  t347 = extract<55:48>(v2058)
  t348 = extract<47:40>(v2058)
  t349 = extract<39:32>(v2058)
  t350 = extract<31:24>(v2058)
  t351 = extract<23:16>(v2058)
  t352 = extract<15:8>(v2058)
  t353 = extract<63:56>(v2056)
  t354 = extract<55:48>(v2056)
  t355 = extract<47:40>(v2056)
  t356 = extract<39:32>(v2056)
  t357 = extract<31:24>(v2056)
  t358 = extract<23:16>(v2056)
  t359 = extract<15:8>(v2056)
  t360 = extract<63:56>(v2051)
  t361 = extract<55:48>(v2051)
  t362 = extract<47:40>(v2051)
  t363 = extract<39:32>(v2051)
  t364 = extract<31:24>(v2051)
  t365 = extract<23:16>(v2051)
  t366 = extract<15:8>(v2051)
  t367 = extract<63:56>(v2053)
  t368 = extract<55:48>(v2053)
  t369 = extract<47:40>(v2053)
  t370 = extract<39:32>(v2053)
  t371 = extract<31:24>(v2053)
  t372 = extract<23:16>(v2053)
  t373 = extract<15:8>(v2053)
  t374 = extract<63:56>(v2055)
  t375 = extract<55:48>(v2055)
  t376 = extract<47:40>(v2055)
  t377 = extract<39:32>(v2055)
  t378 = extract<31:24>(v2055)
  t379 = extract<23:16>(v2055)
  t380 = extract<15:8>(v2055)
  t381 = extract<63:56>(v2057)
  t382 = extract<55:48>(v2057)
  t383 = extract<47:40>(v2057)
  t384 = extract<39:32>(v2057)
  t385 = extract<31:24>(v2057)
  t386 = extract<23:16>(v2057)
  t387 = extract<15:8>(v2057)
  t388 = extract<63:56>(v2403)
  t389 = extract<55:48>(v2403)
  t390 = extract<47:40>(v2403)
  t391 = extract<39:32>(v2403)
  t392 = extract<31:24>(v2403)
  t393 = extract<23:16>(v2403)
  t394 = extract<15:8>(v2403)
  t395 = extract<63:56>(v2059)
  t396 = extract<55:48>(v2059)
  t397 = extract<47:40>(v2059)
  t398 = extract<39:32>(v2059)
  t399 = extract<31:24>(v2059)
  t400 = extract<23:16>(v2059)
  t401 = extract<15:8>(v2059)
  t402 = extract<63:56>(v2049)
  t403 = extract<55:48>(v2049)
  t404 = extract<47:40>(v2049)
  t405 = extract<39:32>(v2049)
  t406 = extract<31:24>(v2049)
  t407 = extract<23:16>(v2049)
  t408 = extract<15:8>(v2049)
  t409 = extract<31:0>(v2792)
  t410 = (v2989 & 0x7ffffff)
  t411 = (v3000 & 0x3f0e80d)
  t412 = (v3003 + v3003)
  t413 = extract<31:0>((0x7f0e80d + v2792))
  t414 = (v3020 & 0x7ffffff)
  t415 = -(v3011)
  t416 = extract<31:0>((v3032 + v2792))
  t417 = (v3040 + 0x7f0e80d)
  t418 = (v3043 & 0x7ffffff)
  t419 = extract<31:0>(v3062)
  t420 = (v3069 & 0x7ffffff)
  t421 = (extract<31:0>(v3082) & 0x6a86ed)
  t422 = (v3052 - v3023)
  t423 = (v3023 - v2992)
  t424 = ((extract<31:0>(v3062) + 0x354376) + zext<?>(v3116))
  t425 = (v3122 - v3089)
  t426 = (v3133 - extract<31:0>(v3112))
  t427 = (v3142 & 0x7ffffff)
  t428 = (extract<31:0>(v3186) & 0x16c)
  t429 = (v3122 & 0x7ffffff)
  t430 = (v3167 - v3201)
  t431 = (v3089 + extract<31:0>(v3112))
  t432 = (extract<31:0>(v3242) & extract<31:0>(v3112))
  t433 = (v3244 | extract<31:0>(v3224))
  t434 = (v3252 | v3193)
  t435 = (v3201 - v3072)
  t436 = (extract<31:0>(v3276) - v3260)
  t437 = (v3284 + 0x2b6)
  t438 = extract<63:56>(v3318)
  t439 = extract<55:48>(v3318)
  t440 = extract<47:40>(v3318)
  t441 = extract<39:32>(v3318)
  t442 = extract<31:24>(v3318)
  t443 = extract<23:16>(v3318)
  t444 = extract<15:8>(v3318)
  t445 = extract<63:56>(v2792)
  t446 = extract<55:48>(v2792)
  t447 = extract<47:40>(v2792)
  t448 = extract<39:32>(v2792)
  t449 = extract<31:24>(v2792)
  t450 = extract<23:16>(v2792)
  t451 = extract<15:8>(v2792)
  t452 = extract<63:56>(v3745)
  t453 = extract<55:48>(v3745)
  t454 = extract<47:40>(v3745)
  t455 = extract<39:32>(v3745)
  t456 = extract<31:24>(v3745)
  t457 = extract<23:16>(v3745)
  t458 = extract<15:8>(v3745)
  t459 = (v3838 - v3845)
  t460 = (extract<31:0>(v3857) & extract<31:0>(v3787))
  t461 = extract<63:56>(v3860)
  t462 = extract<55:48>(v3860)
  t463 = extract<47:40>(v3860)
  t464 = extract<39:32>(v3860)
  t465 = extract<31:24>(v3859)
  t466 = extract<23:16>(v3859)
  t467 = extract<15:8>(v3859)
  t468 = extract<63:56>(v3956)
  t469 = extract<55:48>(v3956)
  t470 = extract<47:40>(v3956)
  t471 = extract<39:32>(v3956)
  t472 = extract<31:24>(v3956)
  t473 = extract<23:16>(v3956)
  t474 = extract<15:8>(v3956)
  t475 = extract<63:56>(v3969)
  t476 = extract<55:48>(v3969)
  t477 = extract<47:40>(v3969)
  t478 = extract<39:32>(v3969)
  t479 = extract<31:24>(v3969)
  t480 = extract<23:16>(v3969)
  t481 = extract<15:8>(v3969)
  t482 = extract<63:56>(v4008)
  t483 = extract<55:48>(v4008)
  t484 = extract<47:40>(v4008)
  t485 = extract<39:32>(v4008)
  t486 = extract<31:24>(v4008)
  t487 = extract<23:16>(v4008)
  t488 = extract<15:8>(v4008)
  t489 = extract<63:56>(v4021)
  t490 = extract<55:48>(v4021)
  t491 = extract<47:40>(v4021)
  t492 = extract<39:32>(v4021)
  t493 = extract<31:24>(v4021)
  t494 = extract<23:16>(v4021)
  t495 = extract<15:8>(v4021)
  t496 = extract<63:56>(v4034)
  t497 = extract<55:48>(v4034)
  t498 = extract<47:40>(v4034)
  t499 = extract<39:32>(v4034)
  t500 = extract<31:24>(v4034)
  t501 = extract<23:16>(v4034)
  t502 = extract<15:8>(v4034)
  t503 = extract<63:56>(v4047)
  t504 = extract<55:48>(v4047)
  t505 = extract<47:40>(v4047)
  t506 = extract<39:32>(v4047)
  t507 = extract<31:24>(v4047)
  t508 = extract<23:16>(v4047)
  t509 = extract<15:8>(v4047)
  t510 = extract<63:56>(v4062)
  t511 = extract<55:48>(v4062)
  t512 = extract<47:40>(v4062)
  t513 = extract<39:32>(v4062)
  t514 = extract<31:24>(v4062)
  t515 = extract<23:16>(v4062)
  t516 = extract<15:8>(v4062)
  t517 = extract<63:56>(v3901)
  t518 = extract<55:48>(v3901)
  t519 = extract<47:40>(v3901)
  t520 = extract<39:32>(v3901)
  t521 = extract<31:24>(v3901)
  t522 = extract<23:16>(v3901)
  t523 = extract<15:8>(v3901)
  t524 = (v4362 - v4369)
  t525 = (0x1 & ((v4272 == 1) ? 0x1 : 0x0))
  t526 = zext<?>(v4383)
  t527 = (extract<31:0>(v4381) & v4384)
  t528 = extract<63:56>(v4388)
  t529 = extract<55:48>(v4388)
  t530 = extract<47:40>(v4388)
  t531 = extract<39:32>(v4388)
  t532 = extract<31:24>(v4387)
  t533 = extract<23:16>(v4387)
  t534 = extract<15:8>(v4387)
  t535 = extract<63:56>(v4459)
  t536 = extract<55:48>(v4459)
  t537 = extract<47:40>(v4459)
  t538 = extract<39:32>(v4459)
  t539 = extract<31:24>(v4459)
  t540 = extract<23:16>(v4459)
  t541 = extract<15:8>(v4459)
  t542 = ((v4825 == 0) ? 0x1 : 0x0)
  t543 = (extract<31:0>(v4835) & 0x1)
  t544 = extract<63:56>(v4842)
  t545 = extract<55:48>(v4842)
  t546 = extract<47:40>(v4842)
  t547 = extract<39:32>(v4842)
  t548 = extract<31:24>(v4841)
  t549 = extract<23:16>(v4841)
  t550 = extract<15:8>(v4841)
  t551 = extract<63:56>(v4913)
  t552 = extract<55:48>(v4913)
  t553 = extract<47:40>(v4913)
  t554 = extract<39:32>(v4913)
  t555 = extract<31:24>(v4913)
  t556 = extract<23:16>(v4913)
  t557 = extract<15:8>(v4913)
  t558 = extract<63:56>(v5462)
  t559 = extract<55:48>(v5462)
  t560 = extract<47:40>(v5462)
  t561 = extract<39:32>(v5462)
  t562 = extract<31:24>(v5462)
  t563 = extract<23:16>(v5462)
  t564 = extract<15:8>(v5462)
  t565 = extract<63:56>(v5498)
  t566 = extract<55:48>(v5498)
  t567 = extract<47:40>(v5498)
  t568 = extract<39:32>(v5498)
  t569 = extract<31:24>(v5498)
  t570 = extract<23:16>(v5498)
  t571 = extract<15:8>(v5498)
  t572 = extract<31:0>(v5631)
  t573 = (v5711 & 0x7ffffff)
  t574 = (v5648 & 0x7ffffff)
  t575 = extract<31:0>(v5744)
  t576 = (extract<31:0>(v5744) & 0x7ffffff)
  t577 = (v5760 & 0x7ffffff)
  t578 = extract<63:56>(v5869)
  t579 = extract<55:48>(v5869)
  t580 = extract<47:40>(v5869)
  t581 = extract<39:32>(v5869)
  t582 = extract<31:24>(v5869)
  t583 = extract<23:16>(v5869)
  t584 = extract<15:8>(v5869)
  t585 = extract<63:56>(v5889)
  t586 = extract<55:48>(v5889)
  t587 = extract<47:40>(v5889)
  t588 = extract<39:32>(v5889)
  t589 = extract<31:24>(v5889)
  t590 = extract<23:16>(v5889)
  t591 = extract<15:8>(v5889)
  t592 = (v5763 - v5824)
  t593 = extract<31:0>(v5922)
  t594 = extract<31:0>(v5889)
  t595 = (v6200 + v5955)
  t596 = extract<63:56>(v6252)
  t597 = extract<55:48>(v6252)
  t598 = extract<47:40>(v6252)
  t599 = extract<39:32>(v6252)
  t600 = extract<31:24>(v6252)
  t601 = extract<23:16>(v6252)
  t602 = extract<15:8>(v6252)
  t603 = extract<63:56>(v6394)
  t604 = extract<55:48>(v6394)
  t605 = extract<47:40>(v6394)
  t606 = extract<39:32>(v6394)
  t607 = extract<31:24>(v6394)
  t608 = extract<23:16>(v6394)
  t609 = extract<15:8>(v6394)
  t610 = extract<63:56>(v6386)
  t611 = extract<55:48>(v6386)
  t612 = extract<47:40>(v6386)
  t613 = extract<39:32>(v6386)
  t614 = extract<31:24>(v6386)
  t615 = extract<23:16>(v6386)
  t616 = extract<15:8>(v6386)
  t617 = extract<63:56>(v6559)
  t618 = extract<55:48>(v6559)
  t619 = extract<47:40>(v6559)
  t620 = extract<39:32>(v6559)
  t621 = extract<31:24>(v6559)
  t622 = extract<23:16>(v6559)
  t623 = extract<15:8>(v6559)
  t624 = extract<63:56>(v6716)
  t625 = extract<55:48>(v6716)
  t626 = extract<47:40>(v6716)
  t627 = extract<39:32>(v6716)
  t628 = extract<31:24>(v6716)
  t629 = extract<23:16>(v6716)
  t630 = extract<15:8>(v6716)
  t631 = extract<63:56>(v7078)
  t632 = extract<55:48>(v7078)
  t633 = extract<47:40>(v7078)
  t634 = extract<39:32>(v7078)
  t635 = extract<31:24>(v7078)
  t636 = extract<23:16>(v7078)
  t637 = extract<15:8>(v7078)
  t638 = extract<63:56>(v7115)
  t639 = extract<55:48>(v7115)
  t640 = extract<47:40>(v7115)
  t641 = extract<39:32>(v7115)
  t642 = extract<31:24>(v7115)
  t643 = extract<23:16>(v7115)
  t644 = extract<15:8>(v7115)
  t645 = extract<63:56>(v7142)
  t646 = extract<55:48>(v7142)
  t647 = extract<47:40>(v7142)
  t648 = extract<39:32>(v7142)
  t649 = extract<31:24>(v7142)
  t650 = extract<23:16>(v7142)
  t651 = extract<15:8>(v7142)
  t652 = extract<63:56>(v7231)
  t653 = extract<55:48>(v7231)
  t654 = extract<47:40>(v7231)
  t655 = extract<39:32>(v7231)
  t656 = extract<31:24>(v7231)
  t657 = extract<23:16>(v7231)
  t658 = extract<15:8>(v7231)
  t659 = extract<63:56>(v7276)
  t660 = extract<55:48>(v7276)
  t661 = extract<47:40>(v7276)
  t662 = extract<39:32>(v7276)
  t663 = extract<31:24>(v7276)
  t664 = extract<23:16>(v7276)
  t665 = extract<15:8>(v7276)
  t666 = extract<63:56>(v7311)
  t667 = extract<55:48>(v7311)
  t668 = extract<47:40>(v7311)
  t669 = extract<39:32>(v7311)
  t670 = extract<31:24>(v7311)
  t671 = extract<23:16>(v7311)
  t672 = extract<15:8>(v7311)
  t673 = (((v4825 == 0) ? 0x1 : 0x0) & 0xe2)
  t674 = zext<?>(v7353)
  t675 = extract<63:56>(v7380)
  t676 = extract<55:48>(v7380)
  t677 = extract<47:40>(v7380)
  t678 = extract<39:32>(v7380)
  t679 = extract<31:24>(v7380)
  t680 = extract<23:16>(v7380)
  t681 = extract<15:8>(v7380)
  t682 = extract<63:56>(v7399)
  t683 = extract<55:48>(v7399)
  t684 = extract<47:40>(v7399)
  t685 = extract<39:32>(v7399)
  t686 = extract<31:24>(v7399)
  t687 = extract<23:16>(v7399)
  t688 = extract<15:8>(v7399)
  t689 = extract<63:56>(v7446)
  t690 = extract<55:48>(v7446)
  t691 = extract<47:40>(v7446)
  t692 = extract<39:32>(v7446)
  t693 = extract<31:24>(v7446)
  t694 = extract<23:16>(v7446)
  t695 = extract<15:8>(v7446)
  t696 = extract<63:56>(v7501)
  t697 = extract<55:48>(v7501)
  t698 = extract<47:40>(v7501)
  t699 = extract<39:32>(v7501)
  t700 = extract<31:24>(v7501)
  t701 = extract<23:16>(v7501)
  t702 = extract<15:8>(v7501)
  t703 = extract<63:56>(v7630)
  t704 = extract<55:48>(v7630)
  t705 = extract<47:40>(v7630)
  t706 = extract<39:32>(v7630)
  t707 = extract<31:24>(v7630)
  t708 = extract<23:16>(v7630)
  t709 = extract<15:8>(v7630)
  t710 = extract<63:56>(v7638)
  t711 = extract<55:48>(v7638)
  t712 = extract<47:40>(v7638)
  t713 = extract<39:32>(v7638)
  t714 = extract<31:24>(v7638)
  t715 = extract<23:16>(v7638)
  t716 = extract<15:8>(v7638)
  t717 = extract<63:56>(v7670)
  t718 = extract<55:48>(v7670)
  t719 = extract<47:40>(v7670)
  t720 = extract<39:32>(v7670)
  t721 = extract<31:24>(v7670)
  t722 = extract<23:16>(v7670)
  t723 = extract<15:8>(v7670)
  t724 = extract<63:56>(v7668)
  t725 = extract<55:48>(v7668)
  t726 = extract<47:40>(v7668)
  t727 = extract<39:32>(v7668)
  t728 = extract<31:24>(v7668)
  t729 = extract<23:16>(v7668)
  t730 = extract<15:8>(v7668)
  t731 = extract<63:56>(v7754)
  t732 = extract<55:48>(v7754)
  t733 = extract<47:40>(v7754)
  t734 = extract<39:32>(v7754)
  t735 = extract<31:24>(v7754)
  t736 = extract<23:16>(v7754)
  t737 = extract<15:8>(v7754)
  t738 = extract<7:0>(v7850)
  t739 = (0x2 * extract<7:0>(v7850))
  t740 = (0x3 * extract<7:0>(v7850))
  t741 = (0x4 * extract<7:0>(v7850))
  t742 = (0x5 * extract<7:0>(v7850))
  t743 = (0x6 * extract<7:0>(v7850))
  t744 = (0x7 * extract<7:0>(v7850))
  t745 = (0x8 * extract<7:0>(v7850))
  t746 = (0x9 * extract<7:0>(v7850))
  t747 = (0xa * extract<7:0>(v7850))
  t748 = (0xb * extract<7:0>(v7850))
  t749 = (0xc * extract<7:0>(v7850))
  t750 = (0xd * extract<7:0>(v7850))
  t751 = (0xe * extract<7:0>(v7850))
  t752 = (0xf * extract<7:0>(v7850))
  t753 = (0x10 * extract<7:0>(v7850))
  t754 = (0x11 * extract<7:0>(v7850))
  t755 = (0x12 * extract<7:0>(v7850))
  t756 = (0x13 * extract<7:0>(v7850))
  t757 = (0x14 * extract<7:0>(v7850))
  t758 = (0x15 * extract<7:0>(v7850))
  t759 = (0x16 * extract<7:0>(v7850))
  t760 = (0x17 * extract<7:0>(v7850))
  t761 = (0x18 * extract<7:0>(v7850))
  t762 = (0x19 * extract<7:0>(v7850))
  t763 = (0x1a * extract<7:0>(v7850))
  t764 = (0x1b * extract<7:0>(v7850))
  t765 = (0x1c * extract<7:0>(v7850))
  t766 = (0x1d * extract<7:0>(v7850))
  t767 = (0x1e * extract<7:0>(v7850))
  t768 = (0x1f * extract<7:0>(v7850))
  t769 = (0x20 * extract<7:0>(v7850))
  t770 = (0x21 * extract<7:0>(v7850))
  t771 = (0x22 * extract<7:0>(v7850))
  t772 = (0x23 * extract<7:0>(v7850))
  t773 = (0x24 * extract<7:0>(v7850))
  t774 = (0x25 * extract<7:0>(v7850))
  t775 = (0x26 * extract<7:0>(v7850))
  t776 = (0x27 * extract<7:0>(v7850))
  t777 = (0x28 * extract<7:0>(v7850))
  t778 = (0x29 * extract<7:0>(v7850))
  t779 = (0x2a * extract<7:0>(v7850))
  t780 = (0x2b * extract<7:0>(v7850))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f2a10: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f99427: mov rbp, rsp
    rbp = v2770;

    // 0x140f99431: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x140f99439: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x140f99493: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140f994bb: mov rcx, rsi
    rcx = v2897;

    // 0x140f994c5: mov rax, rdx
    rax = v2939;

    // 0x140f994df: add rdi, rsi
    rdi = v2971;

    // 0x140f994e8: mov r10d, r13d
    r10 = t1;

    // 0x140f994eb: and r10d, r15d
    r10 = t2;

    // 0x140f994ee: mov eax, r13d
    rax = t3;

    // 0x140f994f1: and eax, 0x3f0e80d
    rax = t4;

    // 0x140f994f6: add eax, eax
    rax = t5;

    // 0x140f994f8: lea r11d, [r13 + 0x7f0e80d]
    r11 = t6;

    // 0x140f994ff: and r11d, r15d
    r11 = t7;

    // 0x140f99502: neg eax
    rax = t8;

    // 0x140f99504: lea ecx, [rax + r13]
    rcx = t9;

    // 0x140f99508: add ecx, 0x7f0e80d
    rcx = t10;

    // 0x140f9950e: and ecx, r15d
    rcx = t11;

    // 0x140f99511: mov rax, r13
    rax = v2792;

    // 0x140f99514: shr rax, 0x1b
    rax = t12;

    // 0x140f99518: mov esi, eax
    rsi = t13;

    // 0x140f9951a: and esi, r15d
    rsi = t14;

    // 0x140f9951d: mov r9, r13
    r9 = v2792;

    // 0x140f99520: shr r9, 0x1a
    r9 = t15;

    // 0x140f99524: and r9d, 0x6a86ed
    r9 = t16;

    // 0x140f99530: seta bl
    rbx = t17;

    // 0x140f99536: adc eax, 0x354376
    rax = t18;

    // 0x140f9953b: mov r10d, eax
    r10 = t18;

    // 0x140f9953e: sub r10d, r9d
    r10 = t19;

    // 0x140f99541: sub r10d, ebx
    r10 = t20;

    // 0x140f99544: mov r11d, r10d
    r11 = t20;

    // 0x140f99547: shl r10, 0x1b
    r10 = t21;

    // 0x140f9954b: or rcx, r10
    rcx = t22;

    // 0x140f9954e: and r11d, r15d
    r11 = t23;

    // 0x140f99551: mov r10, r13
    r10 = v2792;

    // 0x140f99554: shr r10, 0x36
    r10 = t24;

    // 0x140f99558: mov r14, r13
    r14 = v2792;

    // 0x140f9955b: shr r14, 0x35
    r14 = t25;

    // 0x140f9955f: and r14d, 0x16c
    r14 = t26;

    // 0x140f99566: and eax, r15d
    rax = t27;

    // 0x140f9956f: seta r15b
    r15 = t28;

    // 0x140f99576: add r9d, ebx
    r9 = t29;

    // 0x140f99579: sete r11b
    r11 = t30;

    // 0x140f9957d: and r11d, ebx
    r11 = t31;

    // 0x140f99580: or r11d, r15d
    r11 = t32;

    // 0x140f99583: or r11d, r14d
    r11 = t33;

    // 0x140f99588: adc r10w, 0
    r10 = t34;

    // 0x140f9958d: sub r10d, r11d
    r10 = t35;

    // 0x140f99590: add r10d, 0x2b6
    r10 = t36;

    // 0x140f99597: shl r10, 0x36
    r10 = t37;

    // 0x140f995a5: and rcx, rax
    rcx = t38;

    // 0x140f995a8: or rcx, r10
    rcx = t39;

    // 0x140f995bc: mov r10, qword ptr [rbp - 0x18]
    r10 = v2794;

    // 0x140f995d7: mov rax, qword ptr [rbp - 0x30]
    rax = v2897;

    // 0x140f995de: add r12, rsi
    r12 = v3371;

    // 0x140f995ee: mov r15, qword ptr [rbp - 0x40]
    r15 = v2673;

    // 0x140f995f2: mov rdx, qword ptr [r15 + 0xc0]
    rdx = v2390;

    // 0x140f99621: mov rsi, r10
    rsi = v3338;

    // 0x140f99624: mov rdx, rax
    rdx = v3369;

    // 0x140f99641: mov r8, rax
    r8 = v3473;

    // 0x140f9964e: mov r11, r13
    r11 = v2792;

    // 0x140f99651: xor r11, r10
    r11 = t40;

    // 0x140f99654: imul r11, r10
    r11 = t41;

    // 0x140f99658: mov rcx, r11
    rcx = v3494;

    // 0x140f9965b: shr rcx, 0x3c
    rcx = t42;

    // 0x140f9965f: mov rdx, r11
    rdx = v3494;

    // 0x140f99662: shr rdx, 0x20
    rdx = t43;

    // 0x140f99666: shr rdx, cl
    rdx = t44;

    // 0x140f99669: xor rdx, r11
    rdx = t45;

    // 0x140f99676: mov rbx, r13
    rbx = v2792;

    // 0x140f99679: xor rbx, r11
    rbx = t46;

    // 0x140f9967c: imul rbx, r11
    rbx = t47;

    // 0x140f99680: mov rcx, rbx
    rcx = v3541;

    // 0x140f99683: shr rcx, 0x3c
    rcx = t48;

    // 0x140f99687: mov rax, rbx
    rax = v3541;

    // 0x140f9968a: shr rax, 0x20
    rax = t49;

    // 0x140f9968e: shr rax, cl
    rax = t50;

    // 0x140f99691: imul rdx, r10
    rdx = t51;

    // 0x140f99695: xor rax, rbx
    rax = t52;

    // 0x140f99698: imul rax, r11
    rax = t53;

    // 0x140f996a6: mov r11, r13
    r11 = v2792;

    // 0x140f996a9: xor r11, r10
    r11 = t54;

    // 0x140f996ac: imul r11, r10
    r11 = t55;

    // 0x140f996b0: mov rcx, r11
    rcx = v3596;

    // 0x140f996b3: shr rcx, 0x3c
    rcx = t56;

    // 0x140f996b7: mov rbx, r11
    rbx = v3596;

    // 0x140f996ba: shr rbx, 0x20
    rbx = t57;

    // 0x140f996be: shr rbx, cl
    rbx = t58;

    // 0x140f996c1: xor rbx, r11
    rbx = t59;

    // 0x140f996c4: imul rbx, r10
    rbx = t60;

    // 0x140f996c8: xor rbx, rdx
    rbx = t61;

    // 0x140f996d5: xor r10, rbx
    r10 = t62;

    // 0x140f996e2: mov rbx, r13
    rbx = v2792;

    // 0x140f996ec: xor rbx, r11
    rbx = t63;

    // 0x140f996ef: imul rbx, r11
    rbx = t64;

    // 0x140f996f3: mov rcx, rbx
    rcx = v3674;

    // 0x140f996f6: shr rcx, 0x3c
    rcx = t65;

    // 0x140f996fa: mov r14, rbx
    r14 = v3674;

    // 0x140f996fd: shr r14, 0x20
    r14 = t66;

    // 0x140f99701: shr r14, cl
    r14 = t67;

    // 0x140f99704: xor r14, rbx
    r14 = t68;

    // 0x140f99707: imul r14, r11
    r14 = t69;

    // 0x140f9970b: xor r14, rdx
    r14 = t70;

    // 0x140f99718: xor rcx, r14
    rcx = t71;

    // 0x140f99724: xor rax, rdx
    rax = t72;

    // 0x140f99738: add r9, rax
    r9 = t73;

    // 0x140f9973d: or rcx, r10
    rcx = t74;

    // 0x140f99740: sete bl
    rbx = t75;

    // 0x140f9974d: xor r13, r10
    r13 = t76;

    // 0x140f99750: imul r13, r10
    r13 = t77;

    // 0x140f99754: mov rcx, r13
    rcx = v3798;

    // 0x140f99757: shr rcx, 0x3c
    rcx = t78;

    // 0x140f9975b: mov r14, r13
    r14 = v3798;

    // 0x140f9975e: shr r14, 0x20
    r14 = t79;

    // 0x140f99762: shr r14, cl
    r14 = t80;

    // 0x140f99765: xor r14, r13
    r14 = t81;

    // 0x140f99768: imul r14, r10
    r14 = t82;

    // 0x140f9976c: xor r14, rdx
    r14 = t83;

    // 0x140f99781: sete al
    rax = t84;

    // 0x140f99784: and eax, ebx
    rax = t85;

    // 0x140f9978d: imul r9, rax
    r9 = t86;

    // 0x140f997a3: mov rax, qword ptr [r15 + 0xe8]
    rax = v2051;

    // 0x140f997b4: mov rbx, rax
    rbx = v3901;

    // 0x140f997b7: xor rbx, r11
    rbx = t87;

    // 0x140f997ba: imul rbx, r11
    rbx = t88;

    // 0x140f997be: mov rcx, rbx
    rcx = v3914;

    // 0x140f997c1: shr rcx, 0x3c
    rcx = t89;

    // 0x140f997c5: mov r10, rbx
    r10 = v3914;

    // 0x140f997c8: shr r10, 0x20
    r10 = t90;

    // 0x140f997cc: shr r10, cl
    r10 = t91;

    // 0x140f997cf: mov rcx, qword ptr [r15]
    rcx = v2710;

    // 0x140f997d6: mov rcx, qword ptr [r15 + 8]
    rcx = v2048;

    // 0x140f997e1: mov rcx, qword ptr [r15 + 0x30]
    rcx = v2050;

    // 0x140f997f4: mov rcx, qword ptr [r15 + 0xf0]
    rcx = v2406;

    // 0x140f997ff: mov rcx, qword ptr [r15 + 0x120]
    rcx = v2057;

    // 0x140f9980d: mov rcx, qword ptr [r15 + 0x150]
    rcx = v2403;

    // 0x140f99818: mov rcx, qword ptr [r15 + 0x158]
    rcx = v2059;

    // 0x140f99823: mov rcx, qword ptr [r15 + 0x170]
    rcx = v2049;

    // 0x140f9983b: mov r8, qword ptr [rbp - 0x90]
    r8 = v3318;

    // 0x140f99846: xor r10, rbx
    r10 = t92;

    // 0x140f99849: imul r10, r11
    r10 = t93;

    // 0x140f99857: mov rbx, rax
    rbx = v3901;

    // 0x140f9985a: xor rbx, r11
    rbx = t94;

    // 0x140f9985d: imul rbx, r11
    rbx = t95;

    // 0x140f99861: mov rcx, rbx
    rcx = v4097;

    // 0x140f99864: shr rcx, 0x3c
    rcx = t96;

    // 0x140f99868: mov rdi, rbx
    rdi = v4097;

    // 0x140f9986b: shr rdi, 0x20
    rdi = t97;

    // 0x140f9986f: shr rdi, cl
    rdi = t98;

    // 0x140f99872: xor rdi, rbx
    rdi = t99;

    // 0x140f99875: imul rdi, r11
    rdi = t100;

    // 0x140f99879: xor r10, rdi
    r10 = t101;

    // 0x140f99886: mov rbx, rax
    rbx = v3901;

    // 0x140f99889: xor rbx, r11
    rbx = t102;

    // 0x140f9988c: imul rbx, r11
    rbx = t103;

    // 0x140f99890: mov rcx, rbx
    rcx = v4155;

    // 0x140f99893: shr rcx, 0x3c
    rcx = t104;

    // 0x140f99897: mov r14, rbx
    r14 = v4155;

    // 0x140f9989a: shr r14, 0x20
    r14 = t105;

    // 0x140f9989e: shr r14, cl
    r14 = t106;

    // 0x140f998ab: xor rcx, r10
    rcx = t107;

    // 0x140f998ae: xor r14, rbx
    r14 = t108;

    // 0x140f998b1: imul r14, r11
    r14 = t109;

    // 0x140f998b5: xor r14, rdi
    r14 = t110;

    // 0x140f998c2: xor r11, r14
    r11 = t111;

    // 0x140f998e2: sub r10, r9
    r10 = t112;

    // 0x140f998e5: imul r10, rbx
    r10 = v4255;

    // 0x140f998e9: or r11, rcx
    r11 = t113;

    // 0x140f998ec: sete bl
    rbx = t114;

    // 0x140f998f9: mov r8, rax
    r8 = v3901;

    // 0x140f99903: mov r14, rax
    r14 = v3901;

    // 0x140f99906: xor r14, r11
    r14 = t115;

    // 0x140f99909: imul r14, r11
    r14 = t116;

    // 0x140f9990d: mov rcx, r14
    rcx = v4300;

    // 0x140f99910: shr rcx, 0x3c
    rcx = t117;

    // 0x140f99914: mov r15, r14
    r15 = v4300;

    // 0x140f99917: shr r15, 0x20
    r15 = t118;

    // 0x140f9991b: shr r15, cl
    r15 = t119;

    // 0x140f99928: mov rax, qword ptr [rbp - 0x38]
    rax = v3421;

    // 0x140f99930: xor r15, r14
    r15 = t120;

    // 0x140f99933: imul r15, r11
    r15 = t121;

    // 0x140f99937: and dl, bl
    rdx = t122;

    // 0x140f99939: xor r15, rdi
    r15 = t123;

    // 0x140f9994e: sete cl
    rcx = t124;

    // 0x140f99951: movzx eax, dl
    rax = t125;

    // 0x140f99954: and ecx, eax
    rcx = t126;

    // 0x140f99956: mov rsi, rcx
    rsi = v4388;

    // 0x140f99967: mov rdx, r8
    rdx = v4278;

    // 0x140f9996a: xor rdx, rax
    rdx = t127;

    // 0x140f9996d: imul rdx, rax
    rdx = t128;

    // 0x140f99971: mov rcx, rdx
    rcx = v4419;

    // 0x140f99974: shr rcx, 0x3c
    rcx = t129;

    // 0x140f99978: mov r8, rdx
    r8 = v4419;

    // 0x140f9997b: shr r8, 0x20
    r8 = t130;

    // 0x140f9997f: shr r8, cl
    r8 = t131;

    // 0x140f99982: xor r8, rdx
    r8 = t132;

    // 0x140f99985: imul r8, rax
    r8 = t133;

    // 0x140f99989: xor r8, rdi
    r8 = t134;

    // 0x140f99993: add r10, r9
    r10 = t135;

    // 0x140f99996: mov rax, r8
    rax = v4459;

    // 0x140f99999: sub rax, r10
    rax = t136;

    // 0x140f999a6: add rdx, rax
    rdx = t137;

    // 0x140f999a9: imul rdx, rsi
    rdx = t138;

    // 0x140f999b7: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2792;

    // 0x140f999be: mov rdi, rsi
    rdi = v4511;

    // 0x140f999c1: xor rdi, rax
    rdi = t139;

    // 0x140f999c4: imul rdi, rax
    rdi = t140;

    // 0x140f999c8: mov rcx, rdi
    rcx = v4522;

    // 0x140f999cb: shr rcx, 0x3c
    rcx = t141;

    // 0x140f999cf: mov r9, rdi
    r9 = v4522;

    // 0x140f999d2: shr r9, 0x20
    r9 = t142;

    // 0x140f999d6: shr r9, cl
    r9 = t143;

    // 0x140f999d9: add rdx, r10
    rdx = t144;

    // 0x140f999dc: xor r9, rdi
    r9 = t145;

    // 0x140f999df: imul r9, rax
    r9 = t146;

    // 0x140f999ed: mov r10, rsi
    r10 = v4511;

    // 0x140f999f0: xor r10, rdi
    r10 = t147;

    // 0x140f999f3: imul r10, rdi
    r10 = t148;

    // 0x140f999f7: mov rcx, r10
    rcx = v4581;

    // 0x140f999fa: shr rcx, 0x3c
    rcx = t149;

    // 0x140f999fe: mov rax, r10
    rax = v4581;

    // 0x140f99a01: shr rax, 0x20
    rax = t150;

    // 0x140f99a05: shr rax, cl
    rax = t151;

    // 0x140f99a08: xor rax, r10
    rax = t152;

    // 0x140f99a0b: imul rax, rdi
    rax = t153;

    // 0x140f99a0f: xor r9, rax
    r9 = t154;

    // 0x140f99a1c: xor rdi, r9
    rdi = t155;

    // 0x140f99a29: mov r11, rsi
    r11 = v4511;

    // 0x140f99a2c: xor r11, r10
    r11 = t156;

    // 0x140f99a2f: imul r11, r10
    r11 = t157;

    // 0x140f99a33: mov rcx, r11
    rcx = v4648;

    // 0x140f99a36: shr rcx, 0x3c
    rcx = t158;

    // 0x140f99a3a: mov r9, r11
    r9 = v4648;

    // 0x140f99a3d: shr r9, 0x20
    r9 = t159;

    // 0x140f99a41: shr r9, cl
    r9 = t160;

    // 0x140f99a44: xor r9, r11
    r9 = t161;

    // 0x140f99a47: imul r9, r10
    r9 = t162;

    // 0x140f99a4b: xor r9, rax
    r9 = t163;

    // 0x140f99a58: mov r11, rsi
    r11 = v4511;

    // 0x140f99a5b: mov r14, rsi
    r14 = v4511;

    // 0x140f99a5e: xor r11, r10
    r11 = t164;

    // 0x140f99a61: imul r11, r10
    r11 = t165;

    // 0x140f99a65: mov rcx, r11
    rcx = v4708;

    // 0x140f99a68: shr rcx, 0x3c
    rcx = t166;

    // 0x140f99a6c: mov rbx, r11
    rbx = v4708;

    // 0x140f99a6f: shr rbx, 0x20
    rbx = t167;

    // 0x140f99a73: shr rbx, cl
    rbx = t168;

    // 0x140f99a80: xor rcx, r9
    rcx = t169;

    // 0x140f99a83: or rcx, rdi
    rcx = t170;

    // 0x140f99a86: xor rbx, r11
    rbx = t171;

    // 0x140f99a89: imul rbx, r10
    rbx = t172;

    // 0x140f99a8d: xor rbx, rax
    rbx = t173;

    // 0x140f99a9a: xor r9, rbx
    r9 = t174;

    // 0x140f99a9d: mov r8, qword ptr [rbp - 0x18]
    r8 = v2794;

    // 0x140f99abb: sub rdi, rdx
    rdi = t175;

    // 0x140f99abe: imul rdi, rsi
    rdi = v4808;

    // 0x140f99ac2: or r9, rcx
    r9 = t176;

    // 0x140f99acc: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3730;

    // 0x140f99ad9: sete cl
    rcx = t177;

    // 0x140f99ae0: and ecx, ebx
    rcx = t178;

    // 0x140f99ae2: mov r15, rcx
    r15 = v4842;

    // 0x140f99af3: mov r9, r14
    r9 = v4699;

    // 0x140f99af6: xor r9, rsi
    r9 = t179;

    // 0x140f99af9: imul r9, rsi
    r9 = t180;

    // 0x140f99afd: mov rcx, r9
    rcx = v4873;

    // 0x140f99b00: shr rcx, 0x3c
    rcx = t181;

    // 0x140f99b04: mov r11, r9
    r11 = v4873;

    // 0x140f99b07: shr r11, 0x20
    r11 = t182;

    // 0x140f99b0b: shr r11, cl
    r11 = t183;

    // 0x140f99b0e: xor r11, r9
    r11 = t184;

    // 0x140f99b11: imul r11, rsi
    r11 = t185;

    // 0x140f99b15: xor r11, rax
    r11 = t186;

    // 0x140f99b1f: mov rcx, r11
    rcx = v4913;

    // 0x140f99b22: sub rcx, rdx
    rcx = t187;

    // 0x140f99b25: sub rcx, rdi
    rcx = t188;

    // 0x140f99b32: add rax, rcx
    rax = t189;

    // 0x140f99b3f: mov r14, r10
    r14 = v4831;

    // 0x140f99b42: xor r10, r9
    r10 = v4959;

    // 0x140f99b49: mov rcx, r10
    rcx = v4970;

    // 0x140f99b50: mov rsi, r10
    rsi = v4970;

    // 0x140f99b57: shr rsi, cl
    rsi = v4985;

    // 0x140f99b67: mov rbx, r14
    rbx = v4961;

    // 0x140f99b6a: xor rbx, r11
    rbx = v5006;

    // 0x140f99b71: mov rcx, rbx
    rcx = v5017;

    // 0x140f99b78: mov r10, rbx
    r10 = v5017;

    // 0x140f99b9a: mov r11, r14
    r11 = v4961;

    // 0x140f99b9d: xor r11, r9
    r11 = v5068;

    // 0x140f99ba4: mov rcx, r11
    rcx = v5079;

    // 0x140f99bab: mov rbx, r11
    rbx = v5079;

    // 0x140f99bd9: imul rax, r15
    rax = t190;

    // 0x140f99be0: mov r8, qword ptr [rbp - 0x10]
    r8 = v2858;

    // 0x140f99be7: lea r9, [rdi + rax]
    r9 = t191;

    // 0x140f99beb: add r9, rdx
    r9 = t192;

    // 0x140f99bf8: sub r10, r9
    r10 = t193;

    // 0x140f99c1c: mov r11, r14
    r11 = v4961;

    // 0x140f99c1f: mov r15, r14
    r15 = v4961;

    // 0x140f99c29: xor r11, r8
    r11 = v5212;

    // 0x140f99c30: mov rcx, r11
    rcx = v5236;

    // 0x140f99c37: mov r14, r11
    r14 = v5236;

    // 0x140f99c68: mov r14, r8
    r14 = v5299;

    // 0x140f99c79: mov r11, r15
    r11 = v5216;

    // 0x140f99c7c: xor r11, r8
    r11 = v5319;

    // 0x140f99c83: mov rcx, r11
    rcx = v5330;

    // 0x140f99c8a: mov rbx, r11
    rbx = v5330;

    // 0x140f99ca5: mov rcx, rbx
    rcx = v5370;

    // 0x140f99ca8: sub rcx, rdx
    rcx = t194;

    // 0x140f99cab: sub rcx, rdi
    rcx = t195;

    // 0x140f99cae: sub rcx, rax
    rcx = t196;

    // 0x140f99cb1: sub rcx, r10
    rcx = v5406;

    // 0x140f99cbe: add rax, rcx
    rax = t197;

    // 0x140f99cc1: add r9, qword ptr [rbp - 0x60]
    r9 = t198;

    // 0x140f99cc5: add r9, r10
    r9 = v5432;

    // 0x140f99cd2: add rcx, r9
    rcx = t199;

    // 0x140f99cd9: add rcx, rax
    rcx = v5450;

    // 0x140f99ce5: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3995;

    // 0x140f99ce9: mov rdx, rcx
    rdx = v5483;

    // 0x140f99cef: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4034;

    // 0x140f99cf3: mov rsi, rdi
    rsi = v5494;

    // 0x140f99cf6: and rsi, rax
    rsi = t200;

    // 0x140f99d07: mov r8, rcx
    r8 = v5523;

    // 0x140f99d11: shr rdi, 0x1d
    rdi = t201;

    // 0x140f99d15: and rdi, rax
    rdi = t202;

    // 0x140f99d18: mov rcx, rsi
    rcx = v5498;

    // 0x140f99d31: mov rax, rsi
    rax = v5585;

    // 0x140f99d38: add rax, rcx
    rax = v5570;

    // 0x140f99d3b: mov r14, rdi
    r14 = v5550;

    // 0x140f99d42: mov r11, r14
    r11 = v5608;

    // 0x140f99d49: add r11, rax
    r11 = v5598;

    // 0x140f99d4f: mov r12, qword ptr [rbp - 0x80]
    r12 = v4021;

    // 0x140f99d58: lea ecx, [r11 + r12]
    rcx = t203;

    // 0x140f99d5c: mov r10d, ecx
    r10 = t203;

    // 0x140f99d5f: sub ecx, edx
    rcx = t203;

    // 0x140f99d78: mov rax, r12
    rax = v5631;

    // 0x140f99d7b: shr rax, 0x1a
    rax = t204;

    // 0x140f99d86: mov r15d, r12d
    r15 = t205;

    // 0x140f99d8e: and r15d, eax
    r15 = t206;

    // 0x140f99d91: and r10d, eax
    r10 = t207;

    // 0x140f99d94: and ecx, eax
    rcx = t208;

    // 0x140f99d9b: mov rax, r12
    rax = v5631;

    // 0x140f99d9e: shr rax, 0x1b
    rax = t209;

    // 0x140f99da2: mov r8, r9
    r8 = v5681;

    // 0x140f99da9: lea ebx, [r8 + rax]
    rbx = t210;

    // 0x140f99dad: and eax, edx
    rax = t211;

    // 0x140f99dcb: add ebx, edx
    rbx = t210;

    // 0x140f99dcd: mov r10d, ebx
    r10 = t210;

    // 0x140f99dd0: and r10d, r13d
    r10 = t212;

    // 0x140f99dd3: mov r13d, r10d
    r13 = t212;

    // 0x140f99dd6: sub ebx, r11d
    rbx = t210;

    // 0x140f99dd9: sub ebx, r15d
    rbx = t210;

    // 0x140f99ddc: mov r10d, ebx
    r10 = t210;

    // 0x140f99de5: and r10d, r15d
    r10 = t213;

    // 0x140f99de8: shl rbx, 0x1b
    rbx = t214;

    // 0x140f99dec: or rbx, rcx
    rbx = t215;

    // 0x140f99df3: mov rcx, r12
    rcx = v5631;

    // 0x140f99df6: shr rcx, 0x36
    rcx = t216;

    // 0x140f99e06: seta cl
    rcx = t217;

    // 0x140f99e1a: or ebx, ecx
    rbx = t218;

    // 0x140f99e23: mov rax, qword ptr [rbp - 0x48]
    rax = v3995;

    // 0x140f99e32: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4034;

    // 0x140f99e36: shr rcx, 0x3a
    rcx = t219;

    // 0x140f99e52: mov rsi, r9
    rsi = v5681;

    // 0x140f99e5b: mov rax, qword ptr [rbp - 0xb8]
    rax = v5663;

    // 0x140f99e7f: shr r12, 0x35
    r12 = t220;

    // 0x140f99eae: add esi, dword ptr [rbp - 0xb0]
    rsi = t221;

    // 0x140f99eb4: add esi, eax
    rsi = t221;

    // 0x140f99eb6: add esi, ebx
    rsi = t222;

    // 0x140f99eb8: sub esi, edx
    rsi = t222;

    // 0x140f99ec4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5869;

    // 0x140f99ec8: and rcx, rax
    rcx = t223;

    // 0x140f99ecb: shl rsi, 0x36
    rsi = t224;

    // 0x140f99ecf: or rcx, rsi
    rcx = t225;

    // 0x140f99ee0: imul rax, rcx
    rax = t226;

    // 0x140f99ee4: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3956;

    // 0x140f99eeb: sub rcx, rsi
    rcx = t227;

    // 0x140f99eee: mov r14, qword ptr [rbp - 0x78]
    r14 = v4793;

    // 0x140f99ef2: imul rcx, r14
    rcx = v6278;

    // 0x140f99ef6: sub rax, rsi
    rax = t228;

    // 0x140f99ef9: sub rax, rcx
    rax = t229;

    // 0x140f99efc: mov r9, qword ptr [rbp - 0x20]
    r9 = v4842;

    // 0x140f99f00: imul rax, r9
    rax = t230;

    // 0x140f99f04: add rax, rcx
    rax = t231;

    // 0x140f99f11: imul rcx, rsi
    rcx = t232;

    // 0x140f99f1f: imul rdx, rsi
    rdx = t233;

    // 0x140f99f23: add rsi, rax
    rsi = t234;

    // 0x140f99f26: sub rcx, rax
    rcx = t235;

    // 0x140f99f29: sub rdx, rax
    rdx = t236;

    // 0x140f99f2c: mov r12, qword ptr [rbp - 0xd8]
    r12 = v5179;

    // 0x140f99f37: add rsi, rcx
    rsi = v6334;

    // 0x140f99f3a: sub rdx, rcx
    rdx = v6350;

    // 0x140f99f3d: mov r11, qword ptr [rbp - 0x70]
    r11 = v5299;

    // 0x140f99f45: add rdx, rsi
    rdx = v6364;

    // 0x140f99f48: mov rax, qword ptr [rbp - 0x28]
    rax = v5462;

    // 0x140f99f4c: mov r15, qword ptr [rbp - 0x40]
    r15 = v2673;

    // 0x140f99f61: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2794;

    // 0x140f99f72: mov r8, qword ptr [rbp - 0x30]
    r8 = v2897;

    // 0x140f99f79: mov rdx, rcx
    rdx = v6435;

    // 0x140f99f7c: mov r10, qword ptr [rbp - 0x100]
    r10 = v3969;

    // 0x140f99f83: sub rdx, r10
    rdx = t237;

    // 0x140f99f86: add rdx, rax
    rdx = t238;

    // 0x140f99f89: imul rdx, r14
    rdx = v6455;

    // 0x140f99f9b: sub rsi, r10
    rsi = t239;

    // 0x140f99f9e: sub rsi, rdx
    rsi = t240;

    // 0x140f99fab: add rdi, rsi
    rdi = t241;

    // 0x140f99fae: imul rdi, r9
    rdi = t242;

    // 0x140f99fb2: add rdi, rdx
    rdi = t243;

    // 0x140f99fbf: mov rsi, r10
    rsi = v6445;

    // 0x140f99fc2: imul rdx, r10
    rdx = t244;

    // 0x140f99fc6: sub rdx, rdi
    rdx = t245;

    // 0x140f99fcd: add rdx, rdi
    rdx = v6503;

    // 0x140f99fd0: add rsi, rdx
    rsi = t246;

    // 0x140f99fd3: neg rdx
    rdx = t247;

    // 0x140f99fda: add rdx, rsi
    rdx = v6539;

    // 0x140f99fe1: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3982;

    // 0x140f99ff9: imul rcx, r14
    rcx = v6588;

    // 0x140f9a010: imul rax, r9
    rax = t248;

    // 0x140f9a014: add rax, rcx
    rax = t249;

    // 0x140f9a021: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3318;

    // 0x140f9a028: imul rcx, rdx
    rcx = t250;

    // 0x140f9a02c: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4047;

    // 0x140f9a033: sub rdx, rsi
    rdx = t251;

    // 0x140f9a036: imul rdx, r14
    rdx = v6654;

    // 0x140f9a03a: mov r11, r14
    r11 = v6286;

    // 0x140f9a03d: sub rcx, rsi
    rcx = t252;

    // 0x140f9a040: sub rcx, rdx
    rcx = t253;

    // 0x140f9a043: imul rcx, r9
    rcx = t254;

    // 0x140f9a047: add rcx, rdx
    rcx = t255;

    // 0x140f9a054: imul r14, rsi
    r14 = t256;

    // 0x140f9a058: lea rdx, [rcx + rsi]
    rdx = t257;

    // 0x140f9a05c: sub r14, rcx
    r14 = t258;

    // 0x140f9a063: add rdx, r14
    rdx = v6702;

    // 0x140f9a06a: add r14, rcx
    r14 = v6688;

    // 0x140f9a077: add rcx, qword ptr [rbp - 0x128]
    rcx = t259;

    // 0x140f9a08b: mov r8, qword ptr [rbp - 0x98]
    r8 = v3860;

    // 0x140f9a092: imul rcx, r8
    rcx = t260;

    // 0x140f9a09a: sub rsi, rcx
    rsi = t261;

    // 0x140f9a0a7: add rdi, rsi
    rdi = t262;

    // 0x140f9a0aa: mov r10, qword ptr [rbp - 0x108]
    r10 = v4235;

    // 0x140f9a0b1: or r10, qword ptr [rbp - 0x38]
    r10 = t263;

    // 0x140f9a0b5: imul rdi, r10
    rdi = t264;

    // 0x140f9a0b9: add rdi, rcx
    rdi = t265;

    // 0x140f9a0bc: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4913;

    // 0x140f9a0c3: sub rcx, rdi
    rcx = t266;

    // 0x140f9a0d0: add rbx, rcx
    rbx = t267;

    // 0x140f9a0d3: mov rdx, r9
    rdx = v6308;

    // 0x140f9a0d6: imul rbx, r9
    rbx = t268;

    // 0x140f9a0da: add rbx, rdi
    rbx = t269;

    // 0x140f9a0e7: sub rsi, rbx
    rsi = t270;

    // 0x140f9a0ee: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5370;

    // 0x140f9a0f5: sub rcx, rbx
    rcx = t271;

    // 0x140f9a0f8: sub rcx, rsi
    rcx = v6865;

    // 0x140f9a105: add rdi, rcx
    rdi = t272;

    // 0x140f9a108: mov rcx, rdi
    rcx = v6883;

    // 0x140f9a115: imul r9, r8
    r9 = t273;

    // 0x140f9a123: add rdi, r9
    rdi = t274;

    // 0x140f9a126: imul rdi, r10
    rdi = t275;

    // 0x140f9a12a: sub r9, rdi
    r9 = t276;

    // 0x140f9a137: add r8, r9
    r8 = t277;

    // 0x140f9a13a: imul r8, r11
    r8 = v6923;

    // 0x140f9a13e: sub r9, r8
    r9 = t278;

    // 0x140f9a14b: add r10, r9
    r10 = t279;

    // 0x140f9a14e: imul r10, rdx
    r10 = t280;

    // 0x140f9a152: sub r9, r10
    r9 = t281;

    // 0x140f9a15f: add r11, r9
    r11 = t282;

    // 0x140f9a166: sub r9, r11
    r9 = v6957;

    // 0x140f9a173: add r15, r9
    r15 = t283;

    // 0x140f9a176: mov r9b, byte ptr [rbp - 3]
    r9 = t284;

    // 0x140f9a17a: or r9b, byte ptr [rbp - 1]
    r9 = t285;

    // 0x140f9a186: mov r9, qword ptr [rbp - 0x70]
    r9 = v5299;

    // 0x140f9a18a: or r13, r9
    r13 = v7008;

    // 0x140f9a18d: neg r14
    r14 = t286;

    // 0x140f9a1a0: or r9, r12
    r9 = v6358;

    // 0x140f9a1a3: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3982;

    // 0x140f9a1a7: lea r12, [rax + rcx]
    r12 = t287;

    // 0x140f9a1ab: neg rax
    rax = t288;

    // 0x140f9a1b2: add rax, r12
    rax = v7064;

    // 0x140f9a1b5: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2673;

    // 0x140f9a1c7: imul rax, r13
    rax = v7099;

    // 0x140f9a1d8: imul r12, qword ptr [rbp - 0x88]
    r12 = v2792;

    // 0x140f9a1f1: mov r12, qword ptr [rbp - 0x118]
    r12 = v3901;

    // 0x140f9a1f8: imul rax, r12
    rax = t289;

    // 0x140f9a200: add rax, r12
    rax = v7132;

    // 0x140f9a214: mov r12, qword ptr [rbp - 0x10]
    r12 = v6252;

    // 0x140f9a218: imul rax, r12
    rax = t290;

    // 0x140f9a21c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3995;

    // 0x140f9a220: sub r12, rcx
    r12 = v7163;

    // 0x140f9a223: imul r12, qword ptr [rbp - 0x78]
    r12 = v7171;

    // 0x140f9a228: sub rax, rcx
    rax = v7165;

    // 0x140f9a22b: sub rax, r12
    rax = t291;

    // 0x140f9a22e: imul rax, qword ptr [rbp - 0x20]
    rax = t292;

    // 0x140f9a233: add rax, r12
    rax = t293;

    // 0x140f9a236: add rcx, rax
    rcx = v7203;

    // 0x140f9a239: neg rax
    rax = t294;

    // 0x140f9a240: add rax, rcx
    rax = v7211;

    // 0x140f9a254: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4961;

    // 0x140f9a26d: add r12, qword ptr [rbp - 0x130]
    r12 = v4008;

    // 0x140f9a274: imul r12, r13
    r12 = v7264;

    // 0x140f9a278: add r12, rax
    r12 = v7272;

    // 0x140f9a28c: imul rax, r13
    rax = v7295;

    // 0x140f9a29d: imul r12, qword ptr [rbp - 0x80]
    r12 = v4021;

    // 0x140f9a2b1: mov r12b, byte ptr [rbp - 2]
    r12 = t295;

    // 0x140f9a2b5: or r12b, al
    r12 = t295;

    // 0x140f9a2b8: and r12b, cl
    r12 = t296;

    // 0x140f9a2bb: movzx eax, r12b
    rax = t297;

    // 0x140f9a2bf: or rax, r9
    rax = v7355;

    // 0x140f9a2c2: mov r9, qword ptr [rbp - 0x58]
    r9 = v3982;

    // 0x140f9a2c6: mov r12, qword ptr [rbp - 0x50]
    r12 = v4034;

    // 0x140f9a2ca: sub r12, r9
    r12 = t298;

    // 0x140f9a2cd: imul rax, r12
    rax = t299;

    // 0x140f9a2d1: add rax, r9
    rax = t300;

    // 0x140f9a2db: add r14, qword ptr [rbp - 0x30]
    r14 = v6716;

    // 0x140f9a2e6: mov r9, qword ptr [rbp - 0x60]
    r9 = v3943;

    // 0x140f9a2ea: add rbx, r9
    rbx = t301;

    // 0x140f9a2ed: add rbx, rsi
    rbx = v7420;

    // 0x140f9a2fa: add rax, rbx
    rax = t302;

    // 0x140f9a2fd: add rax, qword ptr [rbp - 0x18]
    rax = v7438;

    // 0x140f9a308: mov r12, rdx
    r12 = v7086;

    // 0x140f9a315: add rax, qword ptr [rbp - 0x120]
    rax = t303;

    // 0x140f9a31c: imul rax, qword ptr [rbp - 0x38]
    rax = t304;

    // 0x140f9a321: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3398;

    // 0x140f9a338: add rcx, rax
    rcx = t305;

    // 0x140f9a34d: imul rax, qword ptr [rbp - 0x98]
    rax = t306;

    // 0x140f9a355: add rax, rdx
    rax = t307;

    // 0x140f9a358: add rax, rdi
    rax = t308;

    // 0x140f9a35b: add rax, r8
    rax = t309;

    // 0x140f9a35e: add rax, r10
    rax = t310;

    // 0x140f9a361: add rax, r11
    rax = v7550;

    // 0x140f9a364: add rax, r15
    rax = v7558;

    // 0x140f9a371: add rcx, rax
    rcx = t311;

    // 0x140f9a374: add rcx, qword ptr [rbp - 0x28]
    rcx = t312;

    // 0x140f9a37f: pop rbp
    rbp = v2057;

    // 0x1403d5c38: mov rsp, r12
    rsp = v7465;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6386;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6559;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7078;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7115;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7142;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7231;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7276;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7311;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7380;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7399;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14008fa95: mov rsi, r8
    rsi = v7624;

    // 0x14008fa98: mov rax, rcx
    rax = v7618;

    // 0x14008fa9b: movabs r8, 0x34bbb8017659093c
    r8 = 0x34bbb8017659093c;

    // 0x14008faa5: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14008faaf: mov r10, rdx
    r10 = v7674;

    // 0x14008fab2: imul r10, r9
    r10 = t313;

    // 0x14008fab6: mov rbx, r10
    rbx = v7762;

    // 0x14008fab9: shr rbx, 0x20
    rbx = t314;

    // 0x14008fabd: mov rcx, r10
    rcx = v7762;

    // 0x14008fac0: shr rcx, 0x3c
    rcx = t315;

    // 0x14008fac4: shr rbx, cl
    rbx = t316;

    // 0x14008fac7: xor rbx, r10
    rbx = t317;

    // 0x14008faca: imul rbx, r9
    rbx = t318;

    // 0x14008face: xor rbx, rdx
    rbx = t319;

    // 0x14008fad4: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14008fae7: imul rax, rbx
    rax = t320;

    // 0x14008faf5: xor rdi, rdx
    rdi = t321;

    // 0x14008faf8: xor rdi, rax
    rdi = t322;

    // 0x14008fafb: imul rbx, r8
    rbx = t323;

    // 0x14008fb06: sub rax, rbx
    rax = t324;

    // 0x14008fb09: mov rcx, rdi
    rcx = v7837;

    // 0x14008fb0c: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t325;
    *(uint8_t*)0x7fff001fee4e = t326;
    *(uint8_t*)0x7fff001fee4d = t327;
    *(uint8_t*)0x7fff001fee4c = t328;
    *(uint8_t*)0x7fff001fee4b = t329;
    *(uint8_t*)0x7fff001fee4a = t330;
    *(uint8_t*)0x7fff001fee49 = t331;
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
    *(uint8_t*)0x7fff001fee77 = t332;
    *(uint8_t*)0x7fff001fee76 = t333;
    *(uint8_t*)0x7fff001fee75 = t334;
    *(uint8_t*)0x7fff001fee74 = t335;
    *(uint8_t*)0x7fff001fee73 = t336;
    *(uint8_t*)0x7fff001fee72 = t337;
    *(uint8_t*)0x7fff001fee71 = t338;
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
    *(uint8_t*)0x7fff001fee97 = t339;
    *(uint8_t*)0x7fff001fee96 = t340;
    *(uint8_t*)0x7fff001fee95 = t341;
    *(uint8_t*)0x7fff001fee94 = t342;
    *(uint8_t*)0x7fff001fee93 = t343;
    *(uint8_t*)0x7fff001fee92 = t344;
    *(uint8_t*)0x7fff001fee91 = t345;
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
    *(uint8_t*)0x7fff001feecf = t346;
    *(uint8_t*)0x7fff001feece = t347;
    *(uint8_t*)0x7fff001feecd = t348;
    *(uint8_t*)0x7fff001feecc = t349;
    *(uint8_t*)0x7fff001feecb = t350;
    *(uint8_t*)0x7fff001feeca = t351;
    *(uint8_t*)0x7fff001feec9 = t352;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t353;
    *(uint8_t*)0x7fff001fee26 = t354;
    *(uint8_t*)0x7fff001fee25 = t355;
    *(uint8_t*)0x7fff001fee24 = t356;
    *(uint8_t*)0x7fff001fee23 = t357;
    *(uint8_t*)0x7fff001fee22 = t358;
    *(uint8_t*)0x7fff001fee21 = t359;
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
    *(uint8_t*)0x7fff001fef2f = t360;
    *(uint8_t*)0x7fff001fef2e = t361;
    *(uint8_t*)0x7fff001fef2d = t362;
    *(uint8_t*)0x7fff001fef2c = t363;
    *(uint8_t*)0x7fff001fef2b = t364;
    *(uint8_t*)0x7fff001fef2a = t365;
    *(uint8_t*)0x7fff001fef29 = t366;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t367;
    *(uint8_t*)0x7fff001fef3e = t368;
    *(uint8_t*)0x7fff001fef3d = t369;
    *(uint8_t*)0x7fff001fef3c = t370;
    *(uint8_t*)0x7fff001fef3b = t371;
    *(uint8_t*)0x7fff001fef3a = t372;
    *(uint8_t*)0x7fff001fef39 = t373;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t374;
    *(uint8_t*)0x7fff001fef46 = t375;
    *(uint8_t*)0x7fff001fef45 = t376;
    *(uint8_t*)0x7fff001fef44 = t377;
    *(uint8_t*)0x7fff001fef43 = t378;
    *(uint8_t*)0x7fff001fef42 = t379;
    *(uint8_t*)0x7fff001fef41 = t380;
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
    *(uint8_t*)0x7fff001fef67 = t381;
    *(uint8_t*)0x7fff001fef66 = t382;
    *(uint8_t*)0x7fff001fef65 = t383;
    *(uint8_t*)0x7fff001fef64 = t384;
    *(uint8_t*)0x7fff001fef63 = t385;
    *(uint8_t*)0x7fff001fef62 = t386;
    *(uint8_t*)0x7fff001fef61 = t387;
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
    *(uint8_t*)0x7fff001fef97 = t388;
    *(uint8_t*)0x7fff001fef96 = t389;
    *(uint8_t*)0x7fff001fef95 = t390;
    *(uint8_t*)0x7fff001fef94 = t391;
    *(uint8_t*)0x7fff001fef93 = t392;
    *(uint8_t*)0x7fff001fef92 = t393;
    *(uint8_t*)0x7fff001fef91 = t394;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t395;
    *(uint8_t*)0x7fff001fef9e = t396;
    *(uint8_t*)0x7fff001fef9d = t397;
    *(uint8_t*)0x7fff001fef9c = t398;
    *(uint8_t*)0x7fff001fef9b = t399;
    *(uint8_t*)0x7fff001fef9a = t400;
    *(uint8_t*)0x7fff001fef99 = t401;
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
    *(uint8_t*)0x7fff001fefb7 = t402;
    *(uint8_t*)0x7fff001fefb6 = t403;
    *(uint8_t*)0x7fff001fefb5 = t404;
    *(uint8_t*)0x7fff001fefb4 = t405;
    *(uint8_t*)0x7fff001fefb3 = t406;
    *(uint8_t*)0x7fff001fefb2 = t407;
    *(uint8_t*)0x7fff001fefb1 = t408;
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

    // 0x1403a54c2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f2a21: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f2a32: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f99426: push rbp
    *(uint8_t*)0x7fff001fee37 = t381;
    *(uint8_t*)0x7fff001fee36 = t382;
    *(uint8_t*)0x7fff001fee35 = t383;
    *(uint8_t*)0x7fff001fee34 = t384;
    *(uint8_t*)0x7fff001fee33 = t385;
    *(uint8_t*)0x7fff001fee32 = t386;
    *(uint8_t*)0x7fff001fee31 = t387;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f99441: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x140f99445: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x140f99460: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfa27c27de3166355;

    // 0x140f99463: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x140f99473: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfa27c27de3166356;

    // 0x140f99479: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2858;

    // 0x140f99489: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x3c5e985cbbe51290;

    // 0x140f99490: mov dword ptr [rbp - 0x28], esi
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x140f994a5: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x3c5e985cbbe5128f;

    // 0x140f994ab: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140f994be: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2897;

    // 0x140f994e8: mov r10d, r13d
    *(bytes<0>*)<sym> = t409;

    // 0x140f994eb: and r10d, r15d
    *(bytes<0>*)<sym> = t410;

    // 0x140f994ee: mov eax, r13d
    *(bytes<0>*)<sym> = t409;

    // 0x140f994f1: and eax, 0x3f0e80d
    *(bytes<0>*)<sym> = t411;

    // 0x140f994f6: add eax, eax
    *(bytes<0>*)<sym> = t412;

    // 0x140f994f8: lea r11d, [r13 + 0x7f0e80d]
    *(bytes<0>*)<sym> = t413;

    // 0x140f994ff: and r11d, r15d
    *(bytes<0>*)<sym> = t414;

    // 0x140f99502: neg eax
    *(bytes<0>*)<sym> = t415;

    // 0x140f99504: lea ecx, [rax + r13]
    *(bytes<0>*)<sym> = t416;

    // 0x140f99508: add ecx, 0x7f0e80d
    *(bytes<0>*)<sym> = t417;

    // 0x140f9950e: and ecx, r15d
    *(bytes<0>*)<sym> = t418;

    // 0x140f99518: mov esi, eax
    *(bytes<0>*)<sym> = t419;

    // 0x140f9951a: and esi, r15d
    *(bytes<0>*)<sym> = t420;

    // 0x140f99524: and r9d, 0x6a86ed
    *(bytes<0>*)<sym> = t421;

    // 0x140f9952d: cmp ecx, r11d
    *(bytes<0>*)<sym> = t422;

    // 0x140f99533: cmp r11d, r10d
    *(bytes<0>*)<sym> = t423;

    // 0x140f99536: adc eax, 0x354376
    *(bytes<0>*)<sym> = t424;

    // 0x140f9953e: sub r10d, r9d
    *(bytes<0>*)<sym> = t425;

    // 0x140f99541: sub r10d, ebx
    *(bytes<0>*)<sym> = t426;

    // 0x140f9954e: and r11d, r15d
    *(bytes<0>*)<sym> = t427;

    // 0x140f9955f: and r14d, 0x16c
    *(bytes<0>*)<sym> = t428;

    // 0x140f99566: and eax, r15d
    *(bytes<0>*)<sym> = t429;

    // 0x140f9956c: cmp r11d, eax
    *(bytes<0>*)<sym> = t430;

    // 0x140f99576: add r9d, ebx
    *(bytes<0>*)<sym> = t431;

    // 0x140f9957d: and r11d, ebx
    *(bytes<0>*)<sym> = t432;

    // 0x140f99580: or r11d, r15d
    *(bytes<0>*)<sym> = t433;

    // 0x140f99583: or r11d, r14d
    *(bytes<0>*)<sym> = t434;

    // 0x140f99586: cmp eax, esi
    *(bytes<0>*)<sym> = t435;

    // 0x140f9958d: sub r10d, r11d
    *(bytes<0>*)<sym> = t436;

    // 0x140f99590: add r10d, 0x2b6
    *(bytes<0>*)<sym> = t437;

    // 0x140f995ab: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t438;
    *(uint8_t*)0x7fff001feda6 = t439;
    *(uint8_t*)0x7fff001feda5 = t440;
    *(uint8_t*)0x7fff001feda4 = t441;
    *(uint8_t*)0x7fff001feda3 = t442;
    *(uint8_t*)0x7fff001feda2 = t443;
    *(uint8_t*)0x7fff001feda1 = t444;
    *(uint64_t*)0x7fff001feda0 = v3318;

    // 0x140f995f9: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v3398;

    // 0x140f99610: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3421;

    // 0x140f996e5: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t445;
    *(uint8_t*)0x7fff001fedae = t446;
    *(uint8_t*)0x7fff001fedad = t447;
    *(uint8_t*)0x7fff001fedac = t448;
    *(uint8_t*)0x7fff001fedab = t449;
    *(uint8_t*)0x7fff001fedaa = t450;
    *(uint8_t*)0x7fff001feda9 = t451;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x140f99720: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3730;

    // 0x140f99727: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t452;
    *(uint8_t*)0x7fff001fed0e = t453;
    *(uint8_t*)0x7fff001fed0d = t454;
    *(uint8_t*)0x7fff001fed0c = t455;
    *(uint8_t*)0x7fff001fed0b = t456;
    *(uint8_t*)0x7fff001fed0a = t457;
    *(uint8_t*)0x7fff001fed09 = t458;
    *(uint64_t*)0x7fff001fed08 = v3745;

    // 0x140f99779: cmp r14, rcx
    *(bytes<0>*)<sym> = t459;

    // 0x140f99784: and eax, ebx
    *(bytes<0>*)<sym> = t460;

    // 0x140f99786: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t461;
    *(uint8_t*)0x7fff001fed9e = t462;
    *(uint8_t*)0x7fff001fed9d = t463;
    *(uint8_t*)0x7fff001fed9c = t464;
    *(uint8_t*)0x7fff001fed9b = t465;
    *(uint8_t*)0x7fff001fed9a = t466;
    *(uint8_t*)0x7fff001fed99 = t467;
    *(uint64_t*)0x7fff001fed98 = v3860;

    // 0x140f9979d: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x7bd87cb8851dc910;

    // 0x140f997d2: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x5a;
    *(uint8_t*)0x7fff001fedd6 = 0x29;
    *(uint8_t*)0x7fff001fedd5 = 0x63;
    *(uint8_t*)0x7fff001fedd4 = 0x10;
    *(uint8_t*)0x7fff001fedd3 = 0x45;
    *(uint8_t*)0x7fff001fedd2 = 0xf6;
    *(uint8_t*)0x7fff001fedd1 = 0x60;
    *(uint64_t*)0x7fff001fedd0 = v3943;

    // 0x140f997da: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t468;
    *(uint8_t*)0x7fff001fed3e = t469;
    *(uint8_t*)0x7fff001fed3d = t470;
    *(uint8_t*)0x7fff001fed3c = t471;
    *(uint8_t*)0x7fff001fed3b = t472;
    *(uint8_t*)0x7fff001fed3a = t473;
    *(uint8_t*)0x7fff001fed39 = t474;
    *(uint64_t*)0x7fff001fed38 = v3956;

    // 0x140f997e5: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t475;
    *(uint8_t*)0x7fff001fed36 = t476;
    *(uint8_t*)0x7fff001fed35 = t477;
    *(uint8_t*)0x7fff001fed34 = t478;
    *(uint8_t*)0x7fff001fed33 = t479;
    *(uint8_t*)0x7fff001fed32 = t480;
    *(uint8_t*)0x7fff001fed31 = t481;
    *(uint64_t*)0x7fff001fed30 = v3969;

    // 0x140f997f0: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v3982;

    // 0x140f997fb: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3995;

    // 0x140f99806: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t482;
    *(uint8_t*)0x7fff001fed06 = t483;
    *(uint8_t*)0x7fff001fed05 = t484;
    *(uint8_t*)0x7fff001fed04 = t485;
    *(uint8_t*)0x7fff001fed03 = t486;
    *(uint8_t*)0x7fff001fed02 = t487;
    *(uint8_t*)0x7fff001fed01 = t488;
    *(uint64_t*)0x7fff001fed00 = v4008;

    // 0x140f99814: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t489;
    *(uint8_t*)0x7fff001fedb6 = t490;
    *(uint8_t*)0x7fff001fedb5 = t491;
    *(uint8_t*)0x7fff001fedb4 = t492;
    *(uint8_t*)0x7fff001fedb3 = t493;
    *(uint8_t*)0x7fff001fedb2 = t494;
    *(uint8_t*)0x7fff001fedb1 = t495;
    *(uint64_t*)0x7fff001fedb0 = v4021;

    // 0x140f9981f: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t496;
    *(uint8_t*)0x7fff001fede6 = t497;
    *(uint8_t*)0x7fff001fede5 = t498;
    *(uint8_t*)0x7fff001fede4 = t499;
    *(uint8_t*)0x7fff001fede3 = t500;
    *(uint8_t*)0x7fff001fede2 = t501;
    *(uint8_t*)0x7fff001fede1 = t502;
    *(uint64_t*)0x7fff001fede0 = v4034;

    // 0x140f9982a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t503;
    *(uint8_t*)0x7fff001fed26 = t504;
    *(uint8_t*)0x7fff001fed25 = t505;
    *(uint8_t*)0x7fff001fed24 = t506;
    *(uint8_t*)0x7fff001fed23 = t507;
    *(uint8_t*)0x7fff001fed22 = t508;
    *(uint8_t*)0x7fff001fed21 = t509;
    *(uint64_t*)0x7fff001fed20 = v4047;

    // 0x140f99842: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001ff28f = t510;
    *(uint8_t*)0x7fff001ff28e = t511;
    *(uint8_t*)0x7fff001ff28d = t512;
    *(uint8_t*)0x7fff001ff28c = t513;
    *(uint8_t*)0x7fff001ff28b = t514;
    *(uint8_t*)0x7fff001ff28a = t515;
    *(uint8_t*)0x7fff001ff289 = t516;
    *(uint64_t*)0x7fff001ff288 = v4062;

    // 0x140f998ca: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xe2;

    // 0x140f998d1: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4235;

    // 0x140f998fc: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t517;
    *(uint8_t*)0x7fff001fed1e = t518;
    *(uint8_t*)0x7fff001fed1d = t519;
    *(uint8_t*)0x7fff001fed1c = t520;
    *(uint8_t*)0x7fff001fed1b = t521;
    *(uint8_t*)0x7fff001fed1a = t522;
    *(uint8_t*)0x7fff001fed19 = t523;
    *(uint64_t*)0x7fff001fed18 = v3901;

    // 0x140f9992c: mov qword ptr [rcx + r12], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xfa;
    *(uint64_t*)0x7fff001ff008 = v4331;

    // 0x140f99946: cmp r15, rax
    *(bytes<0>*)<sym> = t524;

    // 0x140f99951: movzx eax, dl
    *(bytes<0>*)<sym> = t525;
    *(bytes<0>*)<sym> = t526;

    // 0x140f99954: and ecx, eax
    *(bytes<0>*)<sym> = t527;

    // 0x140f99959: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t528;
    *(uint8_t*)0x7fff001fedfe = t529;
    *(uint8_t*)0x7fff001fedfd = t530;
    *(uint8_t*)0x7fff001fedfc = t531;
    *(uint8_t*)0x7fff001fedfb = t532;
    *(uint8_t*)0x7fff001fedfa = t533;
    *(uint8_t*)0x7fff001fedf9 = t534;
    *(uint64_t*)0x7fff001fedf8 = v4388;

    // 0x140f9998c: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t535;
    *(uint8_t*)0x7fff001fed16 = t536;
    *(uint8_t*)0x7fff001fed15 = t537;
    *(uint8_t*)0x7fff001fed14 = t538;
    *(uint8_t*)0x7fff001fed13 = t539;
    *(uint8_t*)0x7fff001fed12 = t540;
    *(uint8_t*)0x7fff001fed11 = t541;
    *(uint64_t*)0x7fff001fed10 = v4459;

    // 0x140f99aad: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4793;

    // 0x140f99adc: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t542;
    *(uint8_t*)0x7fff001fee2e = t542;

    // 0x140f99ae0: and ecx, ebx
    *(bytes<0>*)<sym> = t543;

    // 0x140f99ae5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t544;
    *(uint8_t*)0x7fff001fee16 = t545;
    *(uint8_t*)0x7fff001fee15 = t546;
    *(uint8_t*)0x7fff001fee14 = t547;
    *(uint8_t*)0x7fff001fee13 = t548;
    *(uint8_t*)0x7fff001fee12 = t549;
    *(uint8_t*)0x7fff001fee11 = t550;
    *(uint64_t*)0x7fff001fee10 = v4842;

    // 0x140f99b18: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t551;
    *(uint8_t*)0x7fff001fed46 = t552;
    *(uint8_t*)0x7fff001fed45 = t553;
    *(uint8_t*)0x7fff001fed44 = t554;
    *(uint8_t*)0x7fff001fed43 = t555;
    *(uint8_t*)0x7fff001fed42 = t556;
    *(uint8_t*)0x7fff001fed41 = t557;
    *(uint64_t*)0x7fff001fed40 = v4913;

    // 0x140f99bfe: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5179;

    // 0x140f99c22: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4961;

    // 0x140f99c55: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xeee70166cb3f21ca;

    // 0x140f99c6b: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5299;

    // 0x140f99c9e: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0xb2;
    *(uint8_t*)0x7fff001fed56 = 0x1;
    *(uint8_t*)0x7fff001fed55 = 0xf4;
    *(uint8_t*)0x7fff001fed54 = 0xef;
    *(uint8_t*)0x7fff001fed53 = 0x3;
    *(uint8_t*)0x7fff001fed52 = 0x87;
    *(uint8_t*)0x7fff001fed51 = 0x25;
    *(uint64_t*)0x7fff001fed50 = v5370;

    // 0x140f99cdc: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t558;
    *(uint8_t*)0x7fff001fee0e = t559;
    *(uint8_t*)0x7fff001fee0d = t560;
    *(uint8_t*)0x7fff001fee0c = t561;
    *(uint8_t*)0x7fff001fee0b = t562;
    *(uint8_t*)0x7fff001fee0a = t563;
    *(uint8_t*)0x7fff001fee09 = t564;
    *(uint64_t*)0x7fff001fee08 = v5462;

    // 0x140f99cf9: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t565;
    *(uint8_t*)0x7fff001fed76 = t566;
    *(uint8_t*)0x7fff001fed75 = t567;
    *(uint8_t*)0x7fff001fed74 = t568;
    *(uint8_t*)0x7fff001fed73 = t569;
    *(uint8_t*)0x7fff001fed72 = t570;
    *(uint8_t*)0x7fff001fed71 = t571;
    *(uint64_t*)0x7fff001fed70 = v5498;

    // 0x140f99d0a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5523;

    // 0x140f99d1b: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5487;

    // 0x140f99d26: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5570;

    // 0x140f99d58: lea ecx, [r11 + r12]
    *(bytes<0>*)<sym> = t572;

    // 0x140f99d6e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5663;

    // 0x140f99d86: mov r15d, r12d
    *(bytes<0>*)<sym> = t572;

    // 0x140f99d8e: and r15d, eax
    *(bytes<0>*)<sym> = t573;

    // 0x140f99d91: and r10d, eax
    *(bytes<0>*)<sym> = t574;

    // 0x140f99d94: and ecx, eax
    *(bytes<0>*)<sym> = t574;

    // 0x140f99da9: lea ebx, [r8 + rax]
    *(bytes<0>*)<sym> = t575;

    // 0x140f99dad: and eax, edx
    *(bytes<0>*)<sym> = t576;

    // 0x140f99db7: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f99dc0: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f99dc7: mov dword ptr [rbp - 0x64], r15d
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x140f99dd0: and r10d, r13d
    *(bytes<0>*)<sym> = t577;

    // 0x140f99de5: and r10d, r15d
    *(bytes<0>*)<sym> = t577;

    // 0x140f99def: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t578;
    *(uint8_t*)0x7fff001fee26 = t579;
    *(uint8_t*)0x7fff001fee25 = t580;
    *(uint8_t*)0x7fff001fee24 = t581;
    *(uint8_t*)0x7fff001fee23 = t582;
    *(uint8_t*)0x7fff001fee22 = t583;
    *(uint8_t*)0x7fff001fee21 = t584;
    *(uint64_t*)0x7fff001fee20 = v5869;

    // 0x140f99dfa: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t585;
    *(uint8_t*)0x7fff001fed86 = t586;
    *(uint8_t*)0x7fff001fed85 = t587;
    *(uint8_t*)0x7fff001fed84 = t588;
    *(uint8_t*)0x7fff001fed83 = t589;
    *(uint8_t*)0x7fff001fed82 = t590;
    *(uint8_t*)0x7fff001fed81 = t591;
    *(uint64_t*)0x7fff001fed80 = v5889;

    // 0x140f99e03: cmp eax, r13d
    *(bytes<0>*)<sym> = t592;

    // 0x140f99e0e: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f99e1a: or ebx, ecx
    *(bytes<0>*)<sym> = t593;

    // 0x140f99e62: cmp qword ptr [rbp - 0xd0], rax
    *(bytes<0>*)<sym> = v5570;

    // 0x140f99e6d: cmp r9, rax
    *(bytes<0>*)<sym> = v5681;

    // 0x140f99e8b: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f99e9d: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f99eae: add esi, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t594;

    // 0x140f99eb6: add esi, ebx
    *(bytes<0>*)<sym> = t595;

    // 0x140f99ed2: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t596;
    *(uint8_t*)0x7fff001fee26 = t597;
    *(uint8_t*)0x7fff001fee25 = t598;
    *(uint8_t*)0x7fff001fee24 = t599;
    *(uint8_t*)0x7fff001fee23 = t600;
    *(uint8_t*)0x7fff001fee22 = t601;
    *(uint8_t*)0x7fff001fee21 = t602;
    *(uint64_t*)0x7fff001fee20 = v6252;

    // 0x140f99f50: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = t603;
    *(uint8_t*)0x7fff001fee46 = t604;
    *(uint8_t*)0x7fff001fee45 = t605;
    *(uint8_t*)0x7fff001fee44 = t606;
    *(uint8_t*)0x7fff001fee43 = t607;
    *(uint8_t*)0x7fff001fee42 = t608;
    *(uint8_t*)0x7fff001fee41 = t609;
    *(uint64_t*)0x7fff001fee40 = v6394;

    // 0x140f99f53: mov qword ptr [r15 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t610;
    *(uint8_t*)0x7fff001fee4e = t611;
    *(uint8_t*)0x7fff001fee4d = t612;
    *(uint8_t*)0x7fff001fee4c = t613;
    *(uint8_t*)0x7fff001fee4b = t614;
    *(uint8_t*)0x7fff001fee4a = t615;
    *(uint8_t*)0x7fff001fee49 = t616;
    *(uint64_t*)0x7fff001fee48 = v6386;

    // 0x140f99fdd: mov qword ptr [r15 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t617;
    *(uint8_t*)0x7fff001fee76 = t618;
    *(uint8_t*)0x7fff001fee75 = t619;
    *(uint8_t*)0x7fff001fee74 = t620;
    *(uint8_t*)0x7fff001fee73 = t621;
    *(uint8_t*)0x7fff001fee72 = t622;
    *(uint8_t*)0x7fff001fee71 = t623;
    *(uint64_t*)0x7fff001fee70 = v6559;

    // 0x140f9a066: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t624;
    *(uint8_t*)0x7fff001fee06 = t625;
    *(uint8_t*)0x7fff001fee05 = t626;
    *(uint8_t*)0x7fff001fee04 = t627;
    *(uint8_t*)0x7fff001fee03 = t628;
    *(uint8_t*)0x7fff001fee02 = t629;
    *(uint8_t*)0x7fff001fee01 = t630;
    *(uint64_t*)0x7fff001fee00 = v6716;

    // 0x140f9a198: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7036;

    // 0x140f9a1b9: mov qword ptr [rdx + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t631;
    *(uint8_t*)0x7fff001fee8e = t632;
    *(uint8_t*)0x7fff001fee8d = t633;
    *(uint8_t*)0x7fff001fee8c = t634;
    *(uint8_t*)0x7fff001fee8b = t635;
    *(uint8_t*)0x7fff001fee8a = t636;
    *(uint8_t*)0x7fff001fee89 = t637;
    *(uint64_t*)0x7fff001fee88 = v7078;

    // 0x140f9a1e0: mov qword ptr [rdx + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t638;
    *(uint8_t*)0x7fff001feece = t639;
    *(uint8_t*)0x7fff001feecd = t640;
    *(uint8_t*)0x7fff001feecc = t641;
    *(uint8_t*)0x7fff001feecb = t642;
    *(uint8_t*)0x7fff001feeca = t643;
    *(uint8_t*)0x7fff001feec9 = t644;
    *(uint64_t*)0x7fff001feec8 = v7115;

    // 0x140f9a203: mov qword ptr [rdx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t645;
    *(uint8_t*)0x7fff001fef2e = t646;
    *(uint8_t*)0x7fff001fef2d = t647;
    *(uint8_t*)0x7fff001fef2c = t648;
    *(uint8_t*)0x7fff001fef2b = t649;
    *(uint8_t*)0x7fff001fef2a = t650;
    *(uint8_t*)0x7fff001fef29 = t651;
    *(uint64_t*)0x7fff001fef28 = v7142;

    // 0x140f9a243: mov qword ptr [rdx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t652;
    *(uint8_t*)0x7fff001fef36 = t653;
    *(uint8_t*)0x7fff001fef35 = t654;
    *(uint8_t*)0x7fff001fef34 = t655;
    *(uint8_t*)0x7fff001fef33 = t656;
    *(uint8_t*)0x7fff001fef32 = t657;
    *(uint8_t*)0x7fff001fef31 = t658;
    *(uint64_t*)0x7fff001fef30 = v7231;

    // 0x140f9a27b: mov qword ptr [rdx + 0x120], r12
    *(uint8_t*)0x7fff001fef67 = t659;
    *(uint8_t*)0x7fff001fef66 = t660;
    *(uint8_t*)0x7fff001fef65 = t661;
    *(uint8_t*)0x7fff001fef64 = t662;
    *(uint8_t*)0x7fff001fef63 = t663;
    *(uint8_t*)0x7fff001fef62 = t664;
    *(uint8_t*)0x7fff001fef61 = t665;
    *(uint64_t*)0x7fff001fef60 = v7276;

    // 0x140f9a2a2: mov qword ptr [rdx + 0x150], r12
    *(uint8_t*)0x7fff001fef97 = t666;
    *(uint8_t*)0x7fff001fef96 = t667;
    *(uint8_t*)0x7fff001fef95 = t668;
    *(uint8_t*)0x7fff001fef94 = t669;
    *(uint8_t*)0x7fff001fef93 = t670;
    *(uint8_t*)0x7fff001fef92 = t671;
    *(uint8_t*)0x7fff001fef91 = t672;
    *(uint64_t*)0x7fff001fef90 = v7311;

    // 0x140f9a2bb: movzx eax, r12b
    *(bytes<0>*)<sym> = t673;
    *(bytes<0>*)<sym> = t674;

    // 0x140f9a2d4: mov qword ptr [rdx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t675;
    *(uint8_t*)0x7fff001fef9e = t676;
    *(uint8_t*)0x7fff001fef9d = t677;
    *(uint8_t*)0x7fff001fef9c = t678;
    *(uint8_t*)0x7fff001fef9b = t679;
    *(uint8_t*)0x7fff001fef9a = t680;
    *(uint8_t*)0x7fff001fef99 = t681;
    *(uint64_t*)0x7fff001fef98 = v7380;

    // 0x140f9a2df: mov qword ptr [rdx + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t682;
    *(uint8_t*)0x7fff001fefb6 = t683;
    *(uint8_t*)0x7fff001fefb5 = t684;
    *(uint8_t*)0x7fff001fefb4 = t685;
    *(uint8_t*)0x7fff001fefb3 = t686;
    *(uint8_t*)0x7fff001fefb2 = t687;
    *(uint8_t*)0x7fff001fefb1 = t688;
    *(uint64_t*)0x7fff001fefb0 = v7399;

    // 0x140f9a301: mov qword ptr [rdx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t689;
    *(uint8_t*)0x7fff001fefde = t690;
    *(uint8_t*)0x7fff001fefdd = t691;
    *(uint8_t*)0x7fff001fefdc = t692;
    *(uint8_t*)0x7fff001fefdb = t693;
    *(uint8_t*)0x7fff001fefda = t694;
    *(uint8_t*)0x7fff001fefd9 = t695;
    *(uint64_t*)0x7fff001fefd8 = v7446;

    // 0x140f9a33b: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t696;
    *(uint8_t*)0x7fff001fefe6 = t697;
    *(uint8_t*)0x7fff001fefe5 = t698;
    *(uint8_t*)0x7fff001fefe4 = t699;
    *(uint8_t*)0x7fff001fefe3 = t700;
    *(uint8_t*)0x7fff001fefe2 = t701;
    *(uint8_t*)0x7fff001fefe1 = t702;
    *(uint64_t*)0x7fff001fefe0 = v7501;

    // 0x1403d5c3b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x5c;
    *(uint64_t*)0x7fff001fee38 = 0x1403d5c40;

    // 0x1403d5c48: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x5c;
    *(uint64_t*)0x7fff001feff8 = 0x1403d5c4c;

    // 0x14008fa8c: push r14
    *(uint8_t*)0x7fff001feff7 = t703;
    *(uint8_t*)0x7fff001feff6 = t704;
    *(uint8_t*)0x7fff001feff5 = t705;
    *(uint8_t*)0x7fff001feff4 = t706;
    *(uint8_t*)0x7fff001feff3 = t707;
    *(uint8_t*)0x7fff001feff2 = t708;
    *(uint8_t*)0x7fff001feff1 = t709;
    *(uint64_t*)0x7fff001feff0 = v7630;

    // 0x14008fa8e: push rsi
    *(uint8_t*)0x7fff001fefef = t710;
    *(uint8_t*)0x7fff001fefee = t711;
    *(uint8_t*)0x7fff001fefed = t712;
    *(uint8_t*)0x7fff001fefec = t713;
    *(uint8_t*)0x7fff001fefeb = t714;
    *(uint8_t*)0x7fff001fefea = t715;
    *(uint8_t*)0x7fff001fefe9 = t716;
    *(uint64_t*)0x7fff001fefe8 = v7638;

    // 0x14008fa8f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t717;
    *(uint8_t*)0x7fff001fefe6 = t718;
    *(uint8_t*)0x7fff001fefe5 = t719;
    *(uint8_t*)0x7fff001fefe4 = t720;
    *(uint8_t*)0x7fff001fefe3 = t721;
    *(uint8_t*)0x7fff001fefe2 = t722;
    *(uint8_t*)0x7fff001fefe1 = t723;
    *(uint64_t*)0x7fff001fefe0 = v7670;

    // 0x14008fa90: push rbx
    *(uint8_t*)0x7fff001fefdf = t724;
    *(uint8_t*)0x7fff001fefde = t725;
    *(uint8_t*)0x7fff001fefdd = t726;
    *(uint8_t*)0x7fff001fefdc = t727;
    *(uint8_t*)0x7fff001fefdb = t728;
    *(uint8_t*)0x7fff001fefda = t729;
    *(uint8_t*)0x7fff001fefd9 = t730;
    *(uint64_t*)0x7fff001fefd8 = v7668;

    // 0x14008fad1: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001ff097 = t731;
    *(uint8_t*)0x7fff001ff096 = t732;
    *(uint8_t*)0x7fff001ff095 = t733;
    *(uint8_t*)0x7fff001ff094 = t734;
    *(uint8_t*)0x7fff001ff093 = t735;
    *(uint8_t*)0x7fff001ff092 = t736;
    *(uint8_t*)0x7fff001ff091 = t737;
    *(uint64_t*)0x7fff001ff090 = v7754;

    // 0x14008fb0c: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x8;
    *(uint8_t*)0x7fff001fefa9 = 0xfb;
    *(uint64_t*)0x7fff001fefa8 = 0x14008fb0e;

    // 0x18dd1778b56bc1a0: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t738;
    *(uint8_t*)0x18dd1778b56bc1a0 = t738;

    // 0x18dd1778b56bc1a2: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t739;
    *(uint8_t*)0x18dd1778b56bc1a0 = t739;

    // 0x18dd1778b56bc1a4: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t740;
    *(uint8_t*)0x18dd1778b56bc1a0 = t740;

    // 0x18dd1778b56bc1a6: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t741;
    *(uint8_t*)0x18dd1778b56bc1a0 = t741;

    // 0x18dd1778b56bc1a8: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t742;
    *(uint8_t*)0x18dd1778b56bc1a0 = t742;

    // 0x18dd1778b56bc1aa: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t743;
    *(uint8_t*)0x18dd1778b56bc1a0 = t743;

    // 0x18dd1778b56bc1ac: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t744;
    *(uint8_t*)0x18dd1778b56bc1a0 = t744;

    // 0x18dd1778b56bc1ae: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t745;
    *(uint8_t*)0x18dd1778b56bc1a0 = t745;

    // 0x18dd1778b56bc1b0: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t746;
    *(uint8_t*)0x18dd1778b56bc1a0 = t746;

    // 0x18dd1778b56bc1b2: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t747;
    *(uint8_t*)0x18dd1778b56bc1a0 = t747;

    // 0x18dd1778b56bc1b4: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t748;
    *(uint8_t*)0x18dd1778b56bc1a0 = t748;

    // 0x18dd1778b56bc1b6: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t749;
    *(uint8_t*)0x18dd1778b56bc1a0 = t749;

    // 0x18dd1778b56bc1b8: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t750;
    *(uint8_t*)0x18dd1778b56bc1a0 = t750;

    // 0x18dd1778b56bc1ba: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t751;
    *(uint8_t*)0x18dd1778b56bc1a0 = t751;

    // 0x18dd1778b56bc1bc: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t752;
    *(uint8_t*)0x18dd1778b56bc1a0 = t752;

    // 0x18dd1778b56bc1be: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t753;
    *(uint8_t*)0x18dd1778b56bc1a0 = t753;

    // 0x18dd1778b56bc1c0: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t754;
    *(uint8_t*)0x18dd1778b56bc1a0 = t754;

    // 0x18dd1778b56bc1c2: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t755;
    *(uint8_t*)0x18dd1778b56bc1a0 = t755;

    // 0x18dd1778b56bc1c4: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t756;
    *(uint8_t*)0x18dd1778b56bc1a0 = t756;

    // 0x18dd1778b56bc1c6: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t757;
    *(uint8_t*)0x18dd1778b56bc1a0 = t757;

    // 0x18dd1778b56bc1c8: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t758;
    *(uint8_t*)0x18dd1778b56bc1a0 = t758;

    // 0x18dd1778b56bc1ca: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t759;
    *(uint8_t*)0x18dd1778b56bc1a0 = t759;

    // 0x18dd1778b56bc1cc: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t760;
    *(uint8_t*)0x18dd1778b56bc1a0 = t760;

    // 0x18dd1778b56bc1ce: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t761;
    *(uint8_t*)0x18dd1778b56bc1a0 = t761;

    // 0x18dd1778b56bc1d0: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t762;
    *(uint8_t*)0x18dd1778b56bc1a0 = t762;

    // 0x18dd1778b56bc1d2: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t763;
    *(uint8_t*)0x18dd1778b56bc1a0 = t763;

    // 0x18dd1778b56bc1d4: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t764;
    *(uint8_t*)0x18dd1778b56bc1a0 = t764;

    // 0x18dd1778b56bc1d6: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t765;
    *(uint8_t*)0x18dd1778b56bc1a0 = t765;

    // 0x18dd1778b56bc1d8: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t766;
    *(uint8_t*)0x18dd1778b56bc1a0 = t766;

    // 0x18dd1778b56bc1da: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t767;
    *(uint8_t*)0x18dd1778b56bc1a0 = t767;

    // 0x18dd1778b56bc1dc: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t768;
    *(uint8_t*)0x18dd1778b56bc1a0 = t768;

    // 0x18dd1778b56bc1de: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t769;
    *(uint8_t*)0x18dd1778b56bc1a0 = t769;

    // 0x18dd1778b56bc1e0: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t770;
    *(uint8_t*)0x18dd1778b56bc1a0 = t770;

    // 0x18dd1778b56bc1e2: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t771;
    *(uint8_t*)0x18dd1778b56bc1a0 = t771;

    // 0x18dd1778b56bc1e4: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t772;
    *(uint8_t*)0x18dd1778b56bc1a0 = t772;

    // 0x18dd1778b56bc1e6: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t773;
    *(uint8_t*)0x18dd1778b56bc1a0 = t773;

    // 0x18dd1778b56bc1e8: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t774;
    *(uint8_t*)0x18dd1778b56bc1a0 = t774;

    // 0x18dd1778b56bc1ea: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t775;
    *(uint8_t*)0x18dd1778b56bc1a0 = t775;

    // 0x18dd1778b56bc1ec: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t776;
    *(uint8_t*)0x18dd1778b56bc1a0 = t776;

    // 0x18dd1778b56bc1ee: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t777;
    *(uint8_t*)0x18dd1778b56bc1a0 = t777;

    // 0x18dd1778b56bc1f0: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t778;
    *(uint8_t*)0x18dd1778b56bc1a0 = t778;

    // 0x18dd1778b56bc1f2: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t779;
    *(uint8_t*)0x18dd1778b56bc1a0 = t779;

    // 0x18dd1778b56bc1f4: add byte ptr [rax], al
    *(uint8_t*)0x18dd1778b56bc1a0 = t780;
    *(uint8_t*)0x18dd1778b56bc1a0 = t780;
```
