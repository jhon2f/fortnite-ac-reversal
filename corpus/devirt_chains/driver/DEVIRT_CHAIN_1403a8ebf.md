# Devirtualized pseudocode — chain driver_1403a8ebf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a8ebf` |
| seed | `0x64472448a9f1ed92` |
| insns_emulated | `3673` |
| expected_insns | `1128` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x90460cb12896cd87` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1083 |
| raw mem_writes | 6179 |
| stmts after lifting | 2440 |
| constant-only writes before fold | 1335 |
| constant-only writes after fold  | 1335 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 682 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x90460cb12896ba5d
   rcx = 0xeae625f85a037608
   rdx = 0x524516c6350c1014
   r12 = 0x7fff001ff090
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x90460cb12896cd89
```

## CSE common sub-expressions

```
    t1 = (v3507 - v3520)
    t2 = (v3530 + v3522)
    t3 = (v3549 - v3557)
    t4 = (v3569 + v3561)
    t5 = (v3557 + v3520)
    t6 = (v3587 + v3579)
    t7 = (v3589 + v3597)
    t8 = (v3624 ^ v3622)
    t9 = (v3628 * v3622)
   t10 = (v3639 >> 0x3c)
   t11 = (v3648 >> 0x20)
   t12 = (v3650 >> (zext<64>(extract<7:0>(v3641)) & 0x3f))
   t13 = (v3657 ^ v3635)
   t14 = (v3673 ^ v3671)
   t15 = (v3675 * v3671)
   t16 = (v3686 >> 0x3c)
   t17 = (v3695 >> 0x20)
   t18 = (v3697 >> (zext<64>(extract<7:0>(v3688)) & 0x3f))
   t19 = (v3664 * v3622)
   t20 = (v3704 ^ v3682)
   t21 = (v3715 * v3671)
   t22 = (v3728 ^ v3726)
   t23 = (v3730 * v3726)
   t24 = (v3741 >> 0x3c)
   t25 = (v3750 >> 0x20)
   t26 = (v3752 >> (zext<64>(extract<7:0>(v3743)) & 0x3f))
   t27 = (v3759 ^ v3737)
   t28 = (v3766 * v3726)
   t29 = (v3722 ^ v3711)
   t30 = (v3825 + v3807)
   t31 = (v3773 ^ v3711)
   t32 = (v3842 ^ v3835)
   t33 = concat(0x0, ((v3856 == 0) ? 0x1 : 0x0))
   t34 = (v3626 ^ v3871)
   t35 = (v3886 * v3871)
   t36 = (v3897 >> 0x3c)
   t37 = (v3906 >> 0x20)
   t38 = (v3908 >> (zext<64>(extract<7:0>(v3899)) & 0x3f))
   t39 = (v3915 ^ v3893)
   t40 = (v3922 * v3871)
   t41 = (v3929 ^ v3711)
   t42 = (v3940 ^ v3933)
   t43 = concat(0x0, ((v3954 == 0) ? 0x1 : 0x0))
   t44 = (v3949 | v3851)
   t45 = concat(0x0, ((v3981 == 1) ? 0x1 : 0x0))
   t46 = (v3987 ^ v3985)
   t47 = (v3989 * v3985)
   t48 = (v4000 >> 0x3c)
   t49 = (v4009 >> 0x20)
   t50 = (v4011 >> (zext<64>(extract<7:0>(v4002)) & 0x3f))
   t51 = (v4018 ^ v3996)
   t52 = (v4025 * v3985)
   t53 = (v4032 ^ v3711)
   t54 = concat(0x0, ((v4058 == 0) ? 0x1 : 0x0))
   t55 = concat(0x0, ((v4058 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v4243)
   t57 = (v3827 * v4251)
   t58 = (v4477 - v4453)
   t59 = (v4487 + v4453)
   t60 = (v4696 - v4688)
   t61 = (v4706 + v4698)
   t62 = (v4867 - v4720)
   t63 = (v5134 - v4720)
   t64 = (v5136 - v4890)
   t65 = (v5192 + v5144)
   t66 = (v5313 + v4720)
   t67 = (v5323 - v5315)
   t68 = (v5616 - v4720)
   t69 = (v5618 - v4890)
   t70 = (v5634 - v5346)
   t71 = (v5650 + v5642)
   t72 = (v5315 + v4060)
   t73 = (v5660 + v5346)
   t74 = (v5676 + v5668)
   t75 = (v5785 * v5787)
   t76 = -(v5793)
   t77 = (v5789 + v5813)
   t78 = (v5777 - v5817)
   t79 = (v5793 + v5813)
   t80 = (v5843 - v5841)
   t81 = (v5841 + v5865)
   t82 = (v5839 - v5865)
   t83 = (v5885 - v5793)
   t84 = (v5887 + v5897)
   t85 = (v5904 - v5813)
   t86 = (v5920 - v5861)
   t87 = (v5956 + v5948)
   t88 = (v5986 + v5940)
   t89 = (v6011 - v6009)
   t90 = (v6021 * v6013)
   t91 = (v6076 - v6023)
   t92 = (v6023 + v6009)
   t93 = (v6023 + v6092)
   t94 = (v6013 - v6098)
   t95 = (v6096 + v6092)
   t96 = (v6363 + v6359)
   t97 = (v6502 - v6096)
   t98 = (v6525 - v6092)
   t99 = (v6533 + v6549)
  t100 = (v6556 - v6359)
  t101 = (v6574 + v6365)
  t102 = zext<?>(v6717)
  t103 = zext<?>(v6725)
  t104 = zext<?>(v6749)
  t105 = (v6782 >> 0x1e)
  t106 = zext<?>(v6793)
  t107 = zext<?>(v6796)
  t108 = concat(0x0, (((~(v6813) & ~(v6817)) == 1) ? 0x1 : 0x0))
  t109 = concat(0x0, (((~(v6830) & ~(v6834)) == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v6855)
  t111 = zext<?>(v6866)
  t112 = zext<?>(v6874)
  t113 = zext<?>(v6883)
  t114 = zext<?>(v6892)
  t115 = (v6884 << 0x1e)
  t116 = (v6784 >> 0x3c)
  t117 = concat(0x0, extract<7:0>(v6923))
  t118 = concat(0x0, (((~(v6941) & ~(v6945)) == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v6949)
  t120 = concat(extract<63:8>(v6950), ((v6963 == 1) ? 0x1 : 0x0))
  t121 = concat(0x0, ((((~(v6813) & ~(v6817)) == 1) ? 0x1 : 0x0) & ((v6963 == 1) ? 0x1 : 0x0)))
  t122 = concat(0x0, (((((~(v6813) & ~(v6817)) == 1) ? 0x1 : 0x0) & ((v6963 == 1) ? 0x1 : 0x0)) | (((~(v6941) & ~(v6945)) == 1) ? 0x1 : 0x0)))
  t123 = concat(0x7fff001ff0, (((~(v6983) & ~(v6987)) == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v7041)
  t125 = zext<?>(v7050)
  t126 = concat(extract<63:8>(v7051), ((v7064 == 1) ? 0x1 : 0x0))
  t127 = concat(0x0, (extract<7:0>(v6923) + (((((~(v6813) & ~(v6817)) == 1) ? 0x1 : 0x0) & ((v6963 == 1) ? 0x1 : 0x0)) | (((~(v6941) & ~(v6945)) == 1) ? 0x1 : 0x0))))
  t128 = concat(0x0, ((((~(v6830) & ~(v6834)) == 1) ? 0x1 : 0x0) & ((v7064 == 1) ? 0x1 : 0x0)))
  t129 = concat(0x0, (((((~(v6830) & ~(v6834)) == 1) ? 0x1 : 0x0) & ((v7064 == 1) ? 0x1 : 0x0)) | (((~(v6983) & ~(v6987)) == 1) ? 0x1 : 0x0)))
  t130 = concat(0x0, ((((((~(v6830) & ~(v6834)) == 1) ? 0x1 : 0x0) & ((v7064 == 1) ? 0x1 : 0x0)) | (((~(v6983) & ~(v6987)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6923)))
  t131 = concat(0x0, ((extract<7:0>(v6923) + (((((~(v6813) & ~(v6817)) == 1) ? 0x1 : 0x0) & ((v6963 == 1) ? 0x1 : 0x0)) | (((~(v6941) & ~(v6945)) == 1) ? 0x1 : 0x0))) - ((((((~(v6830) & ~(v6834)) == 1) ? 0x1 : 0x0) & ((v7064 == 1) ? 0x1 : 0x0)) | (((~(v6983) & ~(v6987)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6923))))
  t132 = (v7114 & v6907)
  t133 = zext<?>(v7124)
  t134 = (v7125 << 0x3c)
  t135 = (v7116 | v7127)
  t136 = (v7141 * v7143)
  t137 = (v7145 - v7134)
  t138 = (v7149 * v7157)
  t139 = (v7159 + v7134)
  t140 = -(v7163)
  t141 = (v7143 - v7163)
  t142 = (v7163 + v7183)
  t143 = (v7187 - v7183)
  t144 = (v7222 + v7195)
  t145 = (v7245 | v4226)
  t146 = (v7277 | v7181)
  t147 = (v7279 | v7247)
  t148 = (v7538 | v7529)
  t149 = (v7558 * v7512)
  t150 = (v7623 | v7275)
  t151 = (v7625 | v7529)
  t152 = (v7657 * v7655)
  t153 = (v7663 + v7659)
  t154 = (v7665 * v3507)
  t155 = (v7921 * v7536)
  t156 = (v7506 - v7929)
  t157 = (v7923 + v7947)
  t158 = (v7913 - v7951)
  t159 = (v7973 & v7975)
  t160 = (v7977 + v7977)
  t161 = (v7975 + v7992)
  t162 = (v7994 - v7984)
  t163 = (v7929 + v7947)
  t164 = (v8006 + v7971)
  t165 = (v7996 & v8016)
  t166 = (v8025 >> 0x27)
  t167 = (v7975 >> 0x26)
  t168 = zext<?>(v8041)
  t169 = zext<?>(v8057)
  t170 = (v7998 & v8016)
  t171 = zext<?>(v8081)
  t172 = (v8066 - v7929)
  t173 = zext<?>(v8098)
  t174 = (v8099 << 0x27)
  t175 = (v8090 + v8107)
  t176 = (v8114 - v7947)
  t177 = (v8122 - v7971)
  t178 = (v8138 + v8008)
  t179 = (v8163 - v8161)
  t180 = (v8173 + v8165)
  t181 = (v8197 - v8189)
  t182 = (v8213 - v8189)
  t183 = (v8215 - v8209)
  t184 = (v8233 + v8231)
  t185 = (v8249 - v8189)
  t186 = (v8251 - v8209)
  t187 = (v8277 + v8275)
  t188 = (v8189 + v4060)
  t189 = (v8287 + v8209)
  t190 = (v8315 + v8307)
  t191 = (v8344 * v7927)
  t192 = (v8350 * v7927)
  t193 = (v8356 + v8352)
  t194 = (v8352 - v8366)
  t195 = (v8370 + v8378)
  t196 = (v8394 + v8386)
  t197 = (v8386 - v8404)
  t198 = (v8416 + v8408)
  t199 = (v8438 + v8430)
  t200 = (v8430 - v8448)
  t201 = (v8452 + v8378)
  t202 = (v8346 + v2851)
  t203 = (v8472 + v8366)
  t204 = (v8488 + v8404)
  t205 = (v8504 + v8448)
  t206 = (v8528 + v8520)
  t207 = (v8530 + v5726)
  t208 = (v8714 * v8712)
  t209 = (v8720 >> 0x20)
  t210 = (v8729 >> 0x3c)
  t211 = (v8722 >> (zext<64>(extract<7:0>(v8731)) & 0x3f))
  t212 = (v8738 ^ v8716)
  t213 = (v8745 * v8712)
  t214 = (v8752 ^ v8630)
  t215 = (v8776 * v8756)
  t216 = (v8782 ^ v8630)
  t217 = (v8784 ^ v8778)
  t218 = (v8756 * v8710)
  t219 = (v8802 - v8798)
  t220 = extract<63:56>(v2048)
  t221 = extract<55:48>(v2048)
  t222 = extract<47:40>(v2048)
  t223 = extract<39:32>(v2048)
  t224 = extract<31:24>(v2048)
  t225 = extract<23:16>(v2048)
  t226 = extract<15:8>(v2048)
  t227 = extract<63:56>(v2050)
  t228 = extract<55:48>(v2050)
  t229 = extract<47:40>(v2050)
  t230 = extract<39:32>(v2050)
  t231 = extract<31:24>(v2050)
  t232 = extract<23:16>(v2050)
  t233 = extract<15:8>(v2050)
  t234 = extract<63:56>(v2054)
  t235 = extract<55:48>(v2054)
  t236 = extract<47:40>(v2054)
  t237 = extract<39:32>(v2054)
  t238 = extract<31:24>(v2054)
  t239 = extract<23:16>(v2054)
  t240 = extract<15:8>(v2054)
  t241 = extract<63:56>(v2058)
  t242 = extract<55:48>(v2058)
  t243 = extract<47:40>(v2058)
  t244 = extract<39:32>(v2058)
  t245 = extract<31:24>(v2058)
  t246 = extract<23:16>(v2058)
  t247 = extract<15:8>(v2058)
  t248 = extract<63:56>(v2056)
  t249 = extract<55:48>(v2056)
  t250 = extract<47:40>(v2056)
  t251 = extract<39:32>(v2056)
  t252 = extract<31:24>(v2056)
  t253 = extract<23:16>(v2056)
  t254 = extract<15:8>(v2056)
  t255 = extract<63:56>(v2051)
  t256 = extract<55:48>(v2051)
  t257 = extract<47:40>(v2051)
  t258 = extract<39:32>(v2051)
  t259 = extract<31:24>(v2051)
  t260 = extract<23:16>(v2051)
  t261 = extract<15:8>(v2051)
  t262 = extract<63:56>(v2053)
  t263 = extract<55:48>(v2053)
  t264 = extract<47:40>(v2053)
  t265 = extract<39:32>(v2053)
  t266 = extract<31:24>(v2053)
  t267 = extract<23:16>(v2053)
  t268 = extract<15:8>(v2053)
  t269 = extract<63:56>(v2055)
  t270 = extract<55:48>(v2055)
  t271 = extract<47:40>(v2055)
  t272 = extract<39:32>(v2055)
  t273 = extract<31:24>(v2055)
  t274 = extract<23:16>(v2055)
  t275 = extract<15:8>(v2055)
  t276 = extract<63:56>(v2057)
  t277 = extract<55:48>(v2057)
  t278 = extract<47:40>(v2057)
  t279 = extract<39:32>(v2057)
  t280 = extract<31:24>(v2057)
  t281 = extract<23:16>(v2057)
  t282 = extract<15:8>(v2057)
  t283 = extract<63:56>(v2403)
  t284 = extract<55:48>(v2403)
  t285 = extract<47:40>(v2403)
  t286 = extract<39:32>(v2403)
  t287 = extract<31:24>(v2403)
  t288 = extract<23:16>(v2403)
  t289 = extract<15:8>(v2403)
  t290 = extract<63:56>(v2059)
  t291 = extract<55:48>(v2059)
  t292 = extract<47:40>(v2059)
  t293 = extract<39:32>(v2059)
  t294 = extract<31:24>(v2059)
  t295 = extract<23:16>(v2059)
  t296 = extract<15:8>(v2059)
  t297 = extract<63:56>(v2049)
  t298 = extract<55:48>(v2049)
  t299 = extract<47:40>(v2049)
  t300 = extract<39:32>(v2049)
  t301 = extract<31:24>(v2049)
  t302 = extract<23:16>(v2049)
  t303 = extract<15:8>(v2049)
  t304 = extract<63:56>(v3507)
  t305 = extract<55:48>(v3507)
  t306 = extract<47:40>(v3507)
  t307 = extract<39:32>(v3507)
  t308 = extract<31:24>(v3507)
  t309 = extract<23:16>(v3507)
  t310 = extract<15:8>(v3507)
  t311 = extract<63:56>(v3601)
  t312 = extract<55:48>(v3601)
  t313 = extract<47:40>(v3601)
  t314 = extract<39:32>(v3601)
  t315 = extract<31:24>(v3601)
  t316 = extract<23:16>(v3601)
  t317 = extract<15:8>(v3601)
  t318 = extract<63:56>(v3807)
  t319 = extract<55:48>(v3807)
  t320 = extract<47:40>(v3807)
  t321 = extract<39:32>(v3807)
  t322 = extract<31:24>(v3807)
  t323 = extract<23:16>(v3807)
  t324 = extract<15:8>(v3807)
  t325 = extract<63:56>(v3626)
  t326 = extract<55:48>(v3626)
  t327 = extract<47:40>(v3626)
  t328 = extract<39:32>(v3626)
  t329 = extract<31:24>(v3626)
  t330 = extract<23:16>(v3626)
  t331 = extract<15:8>(v3626)
  t332 = (v4036 - v4043)
  t333 = extract<63:56>(v4073)
  t334 = extract<55:48>(v4073)
  t335 = extract<47:40>(v4073)
  t336 = extract<39:32>(v4073)
  t337 = extract<31:24>(v4073)
  t338 = extract<23:16>(v4073)
  t339 = extract<15:8>(v4073)
  t340 = extract<63:56>(v4086)
  t341 = extract<55:48>(v4086)
  t342 = extract<47:40>(v4086)
  t343 = extract<39:32>(v4086)
  t344 = extract<31:24>(v4086)
  t345 = extract<23:16>(v4086)
  t346 = extract<15:8>(v4086)
  t347 = extract<63:56>(v4101)
  t348 = extract<55:48>(v4101)
  t349 = extract<47:40>(v4101)
  t350 = extract<39:32>(v4101)
  t351 = extract<31:24>(v4101)
  t352 = extract<23:16>(v4101)
  t353 = extract<15:8>(v4101)
  t354 = extract<63:56>(v4114)
  t355 = extract<55:48>(v4114)
  t356 = extract<47:40>(v4114)
  t357 = extract<39:32>(v4114)
  t358 = extract<31:24>(v4114)
  t359 = extract<23:16>(v4114)
  t360 = extract<15:8>(v4114)
  t361 = extract<63:56>(v4127)
  t362 = extract<55:48>(v4127)
  t363 = extract<47:40>(v4127)
  t364 = extract<39:32>(v4127)
  t365 = extract<31:24>(v4127)
  t366 = extract<23:16>(v4127)
  t367 = extract<15:8>(v4127)
  t368 = extract<63:56>(v4140)
  t369 = extract<55:48>(v4140)
  t370 = extract<47:40>(v4140)
  t371 = extract<39:32>(v4140)
  t372 = extract<31:24>(v4140)
  t373 = extract<23:16>(v4140)
  t374 = extract<15:8>(v4140)
  t375 = extract<63:56>(v4179)
  t376 = extract<55:48>(v4179)
  t377 = extract<47:40>(v4179)
  t378 = extract<39:32>(v4179)
  t379 = extract<31:24>(v4179)
  t380 = extract<23:16>(v4179)
  t381 = extract<15:8>(v4179)
  t382 = (extract<31:0>(v4241) & extract<31:0>(v3983))
  t383 = extract<63:56>(v4244)
  t384 = extract<55:48>(v4244)
  t385 = extract<47:40>(v4244)
  t386 = extract<39:32>(v4244)
  t387 = extract<31:24>(v4243)
  t388 = extract<23:16>(v4243)
  t389 = extract<15:8>(v4243)
  t390 = extract<63:56>(v5726)
  t391 = extract<55:48>(v5726)
  t392 = extract<47:40>(v5726)
  t393 = extract<39:32>(v5726)
  t394 = extract<31:24>(v5726)
  t395 = extract<23:16>(v5726)
  t396 = extract<15:8>(v5726)
  t397 = extract<63:56>(v5990)
  t398 = extract<55:48>(v5990)
  t399 = extract<47:40>(v5990)
  t400 = extract<39:32>(v5990)
  t401 = extract<31:24>(v5990)
  t402 = extract<23:16>(v5990)
  t403 = extract<15:8>(v5990)
  t404 = extract<31:0>(v6715)
  t405 = (v6725 & 0x3fffffff)
  t406 = extract<31:0>(v6786)
  t407 = -(v6749)
  t408 = extract<63:56>(v6842)
  t409 = extract<55:48>(v6842)
  t410 = extract<47:40>(v6842)
  t411 = extract<39:32>(v6842)
  t412 = extract<31:24>(v6842)
  t413 = extract<23:16>(v6842)
  t414 = extract<15:8>(v6842)
  t415 = (v6793 + extract<31:0>(v6819))
  t416 = (v6855 & 0x3fffffff)
  t417 = (v6855 - v6796)
  t418 = (v6874 - extract<31:0>(v6836))
  t419 = (0x3fffffff & v6883)
  t420 = -(v6866)
  t421 = (extract<31:0>(v6786) + extract<31:0>(v6819))
  t422 = (v6949 & 0x3fffffff)
  t423 = (v6892 - v6866)
  t424 = extract<63:56>(v6989)
  t425 = extract<55:48>(v6989)
  t426 = extract<47:40>(v6989)
  t427 = extract<39:32>(v6989)
  t428 = extract<31:24>(v6989)
  t429 = extract<23:16>(v6989)
  t430 = extract<15:8>(v6989)
  t431 = extract<63:56>(v7004)
  t432 = extract<55:48>(v7004)
  t433 = extract<47:40>(v7004)
  t434 = extract<39:32>(v7004)
  t435 = extract<31:24>(v7004)
  t436 = extract<23:16>(v7004)
  t437 = extract<15:8>(v7004)
  t438 = extract<63:56>(v6578)
  t439 = extract<55:48>(v6578)
  t440 = extract<47:40>(v6578)
  t441 = extract<39:32>(v6578)
  t442 = extract<31:24>(v6578)
  t443 = extract<23:16>(v6578)
  t444 = extract<15:8>(v6578)
  t445 = (v6796 + extract<31:0>(v6836))
  t446 = -(v7041)
  t447 = (v7050 & 0x3fffffff)
  t448 = ((extract<7:0>(v6923) + (((((~(v6813) & ~(v6817)) == 1) ? 0x1 : 0x0) & ((v6963 == 1) ? 0x1 : 0x0)) | (((~(v6941) & ~(v6945)) == 1) ? 0x1 : 0x0))) - ((((((~(v6830) & ~(v6834)) == 1) ? 0x1 : 0x0) & ((v7064 == 1) ? 0x1 : 0x0)) | (((~(v6983) & ~(v6987)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6923)))
  t449 = zext<?>(v7123)
  t450 = extract<63:56>(v7226)
  t451 = extract<55:48>(v7226)
  t452 = extract<47:40>(v7226)
  t453 = extract<39:32>(v7226)
  t454 = extract<31:24>(v7226)
  t455 = extract<23:16>(v7226)
  t456 = extract<15:8>(v7226)
  t457 = extract<63:56>(v7247)
  t458 = extract<55:48>(v7247)
  t459 = extract<47:40>(v7247)
  t460 = extract<39:32>(v7247)
  t461 = extract<31:24>(v7247)
  t462 = extract<23:16>(v7247)
  t463 = extract<15:8>(v7247)
  t464 = extract<63:56>(v7487)
  t465 = extract<55:48>(v7487)
  t466 = extract<47:40>(v7487)
  t467 = extract<39:32>(v7487)
  t468 = extract<31:24>(v7487)
  t469 = extract<23:16>(v7487)
  t470 = extract<15:8>(v7487)
  t471 = extract<63:56>(v7569)
  t472 = extract<55:48>(v7569)
  t473 = extract<47:40>(v7569)
  t474 = extract<39:32>(v7569)
  t475 = extract<31:24>(v7569)
  t476 = extract<23:16>(v7569)
  t477 = extract<15:8>(v7569)
  t478 = extract<63:56>(v7604)
  t479 = extract<55:48>(v7604)
  t480 = extract<47:40>(v7604)
  t481 = extract<39:32>(v7604)
  t482 = extract<31:24>(v7604)
  t483 = extract<23:16>(v7604)
  t484 = extract<15:8>(v7604)
  t485 = extract<63:56>(v7673)
  t486 = extract<55:48>(v7673)
  t487 = extract<47:40>(v7673)
  t488 = extract<39:32>(v7673)
  t489 = extract<31:24>(v7673)
  t490 = extract<23:16>(v7673)
  t491 = extract<15:8>(v7673)
  t492 = (extract<31:0>(v8034) & 0x149145b)
  t493 = (v8018 - v7992)
  t494 = (extract<31:0>(v8027) + zext<?>(v8051))
  t495 = (v8018 - v8066)
  t496 = (v8057 - (v8041 + zext<?>(v8075)))
  t497 = (v8081 + 0xa48a2d)
  t498 = extract<63:56>(v8142)
  t499 = extract<55:48>(v8142)
  t500 = extract<47:40>(v8142)
  t501 = extract<39:32>(v8142)
  t502 = extract<31:24>(v8142)
  t503 = extract<23:16>(v8142)
  t504 = extract<15:8>(v8142)
  t505 = extract<63:56>(v8325)
  t506 = extract<55:48>(v8325)
  t507 = extract<47:40>(v8325)
  t508 = extract<39:32>(v8325)
  t509 = extract<31:24>(v8325)
  t510 = extract<23:16>(v8325)
  t511 = extract<15:8>(v8325)
  t512 = extract<63:56>(v8586)
  t513 = extract<55:48>(v8586)
  t514 = extract<47:40>(v8586)
  t515 = extract<39:32>(v8586)
  t516 = extract<31:24>(v8586)
  t517 = extract<23:16>(v8586)
  t518 = extract<15:8>(v8586)
  t519 = extract<63:56>(v8594)
  t520 = extract<55:48>(v8594)
  t521 = extract<47:40>(v8594)
  t522 = extract<39:32>(v8594)
  t523 = extract<31:24>(v8594)
  t524 = extract<23:16>(v8594)
  t525 = extract<15:8>(v8594)
  t526 = extract<63:56>(v8626)
  t527 = extract<55:48>(v8626)
  t528 = extract<47:40>(v8626)
  t529 = extract<39:32>(v8626)
  t530 = extract<31:24>(v8626)
  t531 = extract<23:16>(v8626)
  t532 = extract<15:8>(v8626)
  t533 = extract<63:56>(v8624)
  t534 = extract<55:48>(v8624)
  t535 = extract<47:40>(v8624)
  t536 = extract<39:32>(v8624)
  t537 = extract<31:24>(v8624)
  t538 = extract<23:16>(v8624)
  t539 = extract<15:8>(v8624)
  t540 = extract<63:56>(v8580)
  t541 = extract<55:48>(v8580)
  t542 = extract<47:40>(v8580)
  t543 = extract<39:32>(v8580)
  t544 = extract<31:24>(v8580)
  t545 = extract<23:16>(v8580)
  t546 = extract<15:8>(v8580)
  t547 = extract<7:0>(v8804)
  t548 = (0x2 * extract<7:0>(v8804))
  t549 = (0x3 * extract<7:0>(v8804))
  t550 = (0x4 * extract<7:0>(v8804))
  t551 = (0x5 * extract<7:0>(v8804))
  t552 = (0x6 * extract<7:0>(v8804))
  t553 = (0x7 * extract<7:0>(v8804))
  t554 = (0x8 * extract<7:0>(v8804))
  t555 = (0x9 * extract<7:0>(v8804))
  t556 = (0xa * extract<7:0>(v8804))
  t557 = (0xb * extract<7:0>(v8804))
  t558 = (0xc * extract<7:0>(v8804))
  t559 = (0xd * extract<7:0>(v8804))
  t560 = (0xe * extract<7:0>(v8804))
  t561 = (0xf * extract<7:0>(v8804))
  t562 = (0x10 * extract<7:0>(v8804))
  t563 = (0x11 * extract<7:0>(v8804))
  t564 = (0x12 * extract<7:0>(v8804))
  t565 = (0x13 * extract<7:0>(v8804))
  t566 = (0x14 * extract<7:0>(v8804))
  t567 = (0x15 * extract<7:0>(v8804))
  t568 = (0x16 * extract<7:0>(v8804))
  t569 = (0x17 * extract<7:0>(v8804))
  t570 = (0x18 * extract<7:0>(v8804))
  t571 = (0x19 * extract<7:0>(v8804))
  t572 = (0x1a * extract<7:0>(v8804))
  t573 = (0x1b * extract<7:0>(v8804))
  t574 = (0x1c * extract<7:0>(v8804))
  t575 = (0x1d * extract<7:0>(v8804))
  t576 = (0x1e * extract<7:0>(v8804))
  t577 = (0x1f * extract<7:0>(v8804))
  t578 = (0x20 * extract<7:0>(v8804))
  t579 = (0x21 * extract<7:0>(v8804))
  t580 = (0x22 * extract<7:0>(v8804))
  t581 = (0x23 * extract<7:0>(v8804))
  t582 = (0x24 * extract<7:0>(v8804))
  t583 = (0x25 * extract<7:0>(v8804))
  t584 = (0x26 * extract<7:0>(v8804))
  t585 = (0x27 * extract<7:0>(v8804))
  t586 = (0x28 * extract<7:0>(v8804))
  t587 = (0x29 * extract<7:0>(v8804))
  t588 = (0x2a * extract<7:0>(v8804))
  t589 = (0x2b * extract<7:0>(v8804))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400eac02: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1412ada46: mov rbp, rsp
    rbp = v2770;

    // 0x1412ada50: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1412ada58: mov r8, r12
    r8 = v2673;

    // 0x1412ada62: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1412ada9c: mov r11, qword ptr [r8 + 0xc0]
    r11 = v2390;

    // 0x1412adaaa: mov rcx, rsi
    rcx = v2853;

    // 0x1412adaad: mov rax, rdi
    rax = v2792;

    // 0x1412adab3: mov rdi, rcx
    rdi = v2859;

    // 0x1412adac6: imul r8, r12
    r8 = v2879;

    // 0x1412adacd: mov rdi, rax
    rdi = v2857;

    // 0x1412adb07: imul r8, r12
    r8 = v2964;

    // 0x1412adb32: mov rbx, r10
    rbx = v3009;

    // 0x1412adb38: mov r9, rsi
    r9 = v3013;

    // 0x1412adb54: imul r10, rbx
    r10 = v3041;

    // 0x1412adb88: imul rdi, r12
    rdi = v3113;

    // 0x1412adb9f: imul r8, rbx
    r8 = v3143;

    // 0x1412adbe9: mov rax, r8
    rax = v3216;

    // 0x1412adbef: imul rdi, rcx
    rdi = v3228;

    // 0x1412adbf3: mov r10, qword ptr [rbp - 0x20]
    r10 = v2857;

    // 0x1412adc2b: imul r9, r12
    r9 = v3310;

    // 0x1412adc56: imul rdi, rbx
    rdi = v3349;

    // 0x1412adc80: imul r8, rax
    r8 = v3399;

    // 0x1412adcbc: imul r8, r12
    r8 = v3485;

    // 0x1412adcc3: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2673;

    // 0x1412adcca: mov rdi, qword ptr [rsi + 0x158]
    rdi = v2059;

    // 0x1412adcdc: sub rdi, rcx
    rdi = t1;

    // 0x1412adce9: add r9, rdi
    r9 = t2;

    // 0x1412adcfc: imul r9, rbx
    r9 = v3532;

    // 0x1412add00: sub rdi, r9
    rdi = t3;

    // 0x1412add0d: add r8, rdi
    r8 = t4;

    // 0x1412add10: add r9, rcx
    r9 = t5;

    // 0x1412add1d: add rcx, r9
    rcx = t6;

    // 0x1412add20: imul r8, rax
    r8 = v3571;

    // 0x1412add24: add rcx, r8
    rcx = t7;

    // 0x1412add2e: mov rax, qword ptr [rsi + 0x88]
    rax = v2058;

    // 0x1412add3f: mov r9, rax
    r9 = v3620;

    // 0x1412add42: mov r11, rax
    r11 = v3620;

    // 0x1412add45: xor r9, rdi
    r9 = t8;

    // 0x1412add48: imul r9, rdi
    r9 = t9;

    // 0x1412add4c: mov rcx, r9
    rcx = v3635;

    // 0x1412add4f: shr rcx, 0x3c
    rcx = t10;

    // 0x1412add53: mov r8, r9
    r8 = v3635;

    // 0x1412add56: shr r8, 0x20
    r8 = t11;

    // 0x1412add5a: shr r8, cl
    r8 = t12;

    // 0x1412add5d: xor r8, r9
    r8 = t13;

    // 0x1412add6a: mov r10, rax
    r10 = v3620;

    // 0x1412add6d: xor r10, r9
    r10 = t14;

    // 0x1412add70: imul r10, r9
    r10 = t15;

    // 0x1412add74: mov rcx, r10
    rcx = v3682;

    // 0x1412add77: shr rcx, 0x3c
    rcx = t16;

    // 0x1412add7b: mov rax, r10
    rax = v3682;

    // 0x1412add7e: shr rax, 0x20
    rax = t17;

    // 0x1412add82: shr rax, cl
    rax = t18;

    // 0x1412add85: imul r8, rdi
    r8 = t19;

    // 0x1412add89: xor rax, r10
    rax = t20;

    // 0x1412add8c: imul rax, r9
    rax = t21;

    // 0x1412add9a: mov r9, r11
    r9 = v3626;

    // 0x1412add9d: xor r9, rdi
    r9 = t22;

    // 0x1412adda0: imul r9, rdi
    r9 = t23;

    // 0x1412adda4: mov rcx, r9
    rcx = v3737;

    // 0x1412adda7: shr rcx, 0x3c
    rcx = t24;

    // 0x1412addab: mov r10, r9
    r10 = v3737;

    // 0x1412addae: shr r10, 0x20
    r10 = t25;

    // 0x1412addb2: shr r10, cl
    r10 = t26;

    // 0x1412addb5: xor r10, r9
    r10 = t27;

    // 0x1412addb8: imul r10, rdi
    r10 = t28;

    // 0x1412addbc: mov rcx, qword ptr [rsi + 0xf0]
    rcx = v2406;

    // 0x1412adddc: xor rax, r8
    rax = t29;

    // 0x1412addf0: add rdi, rax
    rdi = t30;

    // 0x1412addf3: xor r10, r8
    r10 = t31;

    // 0x1412ade02: xor r9, r10
    r9 = t32;

    // 0x1412ade05: setne al
    rax = t33;

    // 0x1412ade19: mov rax, r11
    rax = v3626;

    // 0x1412ade23: xor r11, r10
    r11 = t34;

    // 0x1412ade26: imul r11, r10
    r11 = t35;

    // 0x1412ade2a: mov rcx, r11
    rcx = v3893;

    // 0x1412ade2d: shr rcx, 0x3c
    rcx = t36;

    // 0x1412ade31: mov rbx, r11
    rbx = v3893;

    // 0x1412ade34: shr rbx, 0x20
    rbx = t37;

    // 0x1412ade38: shr rbx, cl
    rbx = t38;

    // 0x1412ade3b: xor rbx, r11
    rbx = t39;

    // 0x1412ade3e: imul rbx, r10
    rbx = t40;

    // 0x1412ade42: xor rbx, r8
    rbx = t41;

    // 0x1412ade52: xor rcx, rbx
    rcx = t42;

    // 0x1412ade55: setne r10b
    r10 = t43;

    // 0x1412ade5f: or rcx, r9
    rcx = t44;

    // 0x1412ade62: sete bl
    rbx = t45;

    // 0x1412ade6f: mov r10, rax
    r10 = v3873;

    // 0x1412ade72: xor r10, r9
    r10 = t46;

    // 0x1412ade75: imul r10, r9
    r10 = t47;

    // 0x1412ade79: mov rcx, r10
    rcx = v3996;

    // 0x1412ade7c: shr rcx, 0x3c
    rcx = t48;

    // 0x1412ade80: mov r11, r10
    r11 = v3996;

    // 0x1412ade83: shr r11, 0x20
    r11 = t49;

    // 0x1412ade87: shr r11, cl
    r11 = t50;

    // 0x1412ade8a: xor r11, r10
    r11 = t51;

    // 0x1412ade8d: imul r11, r9
    r11 = t52;

    // 0x1412ade91: xor r11, r8
    r11 = t53;

    // 0x1412adea4: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x1412adeae: mov rax, qword ptr [rsi + 8]
    rax = v2048;

    // 0x1412adeb6: mov rax, qword ptr [rsi + 0x30]
    rax = v2050;

    // 0x1412adec2: mov rax, qword ptr [rsi + 0xe8]
    rax = v2051;

    // 0x1412aded0: mov rax, qword ptr [rsi + 0xf8]
    rax = v2053;

    // 0x1412adede: mov rax, qword ptr [rsi + 0x100]
    rax = v2055;

    // 0x1412adeec: mov rax, qword ptr [rsi + 0x120]
    rax = v2057;

    // 0x1412adf16: mov rax, qword ptr [rsi + 0x170]
    rax = v2049;

    // 0x1412adf59: setne r9b
    r9 = t54;

    // 0x1412adf69: sete al
    rax = t55;

    // 0x1412adf6c: and eax, ebx
    rax = t56;

    // 0x1412adf6e: mov rsi, rax
    rsi = v4244;

    // 0x1412adf82: mov rax, rcx
    rax = v4224;

    // 0x1412adf85: mov r11, rcx
    r11 = v4224;

    // 0x1412adf88: xor r11, r10
    r11 = v4264;

    // 0x1412adf8f: mov rcx, r11
    rcx = v4277;

    // 0x1412adf96: mov r9, r11
    r9 = v4277;

    // 0x1412adfaa: mov r14, rax
    r14 = v4266;

    // 0x1412adfad: xor r14, rbx
    r14 = v4306;

    // 0x1412adfb4: mov rcx, r14
    rcx = v4317;

    // 0x1412adfbb: mov rdx, r14
    rdx = v4317;

    // 0x1412adfed: mov r14, rax
    r14 = v4266;

    // 0x1412adff0: mov r11, rax
    r11 = v4266;

    // 0x1412adff3: xor r11, r9
    r11 = v4384;

    // 0x1412adffa: mov rcx, r11
    rcx = v4397;

    // 0x1412ae001: mov rbx, r11
    rbx = v4397;

    // 0x1412ae022: imul rdi, rsi
    rdi = t57;

    // 0x1412ae03a: sub r9, rdi
    r9 = t58;

    // 0x1412ae03d: imul r9, rax
    r9 = v4479;

    // 0x1412ae051: mov r11, r14
    r11 = v4386;

    // 0x1412ae054: mov r15, r14
    r15 = v4386;

    // 0x1412ae05e: xor r11, r10
    r11 = v4500;

    // 0x1412ae065: mov rcx, r11
    rcx = v4524;

    // 0x1412ae06c: mov r14, r11
    r14 = v4524;

    // 0x1412ae095: mov rbx, rax
    rbx = v4595;

    // 0x1412ae0a2: mov r11, r15
    r11 = v4504;

    // 0x1412ae0a5: xor r11, r10
    r11 = v4599;

    // 0x1412ae0ac: mov rcx, r11
    rcx = v4610;

    // 0x1412ae0b3: mov r14, r11
    r14 = v4610;

    // 0x1412ae0d8: add r9, rdi
    r9 = t59;

    // 0x1412ae0db: mov rax, r14
    rax = v4670;

    // 0x1412ae0de: sub rax, r9
    rax = t60;

    // 0x1412ae0eb: add r15, rax
    r15 = t61;

    // 0x1412ae0f2: add r15, r9
    r15 = v4688;

    // 0x1412ae0ff: mov rdi, r8
    rdi = v4099;

    // 0x1412ae109: mov rcx, rdi
    rcx = v4739;

    // 0x1412ae110: mov rdx, rdi
    rdx = v4739;

    // 0x1412ae124: mov r10, r8
    r10 = v4099;

    // 0x1412ae12e: mov rcx, r10
    rcx = v4779;

    // 0x1412ae135: mov r11, r10
    r11 = v4779;

    // 0x1412ae155: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3011;

    // 0x1412ae161: mov rsi, r13
    rsi = v2807;

    // 0x1412ae175: sub r12, r15
    r12 = t62;

    // 0x1412ae17f: imul r12, rcx
    r12 = v4869;

    // 0x1412ae1a5: mov r9, r8
    r9 = v4099;

    // 0x1412ae1af: mov rcx, r9
    rcx = v4928;

    // 0x1412ae1b6: mov r10, r9
    r10 = v4928;

    // 0x1412ae1e7: mov r9, r8
    r9 = v4099;

    // 0x1412ae1f1: mov rcx, r9
    rcx = v5002;

    // 0x1412ae1f8: mov r10, r9
    r10 = v5002;

    // 0x1412ae22b: mov r9, r8
    r9 = v4099;

    // 0x1412ae235: mov rcx, r9
    rcx = v5076;

    // 0x1412ae23c: mov r10, r9
    r10 = v5076;

    // 0x1412ae257: mov rdi, r10
    rdi = v5116;

    // 0x1412ae25a: sub rdi, r15
    rdi = t63;

    // 0x1412ae25d: sub rdi, r12
    rdi = t64;

    // 0x1412ae26a: mov r11, r8
    r11 = v4099;

    // 0x1412ae274: mov rcx, r11
    rcx = v5163;

    // 0x1412ae27b: mov r10, r11
    r10 = v5163;

    // 0x1412ae28f: add rdx, rdi
    rdx = t65;

    // 0x1412ae2a3: mov r11, r8
    r11 = v4099;

    // 0x1412ae2ad: mov rcx, r11
    rcx = v5224;

    // 0x1412ae2b4: mov r9, r11
    r9 = v5224;

    // 0x1412ae2df: lea rdi, [r12 + rdx]
    rdi = v4890;

    // 0x1412ae2e3: add rdi, r15
    rdi = t66;

    // 0x1412ae2f0: sub rbx, rdi
    rbx = t67;

    // 0x1412ae2fa: imul rbx, rcx
    rbx = v5325;

    // 0x1412ae31c: mov r11, r8
    r11 = v4099;

    // 0x1412ae31f: mov rax, r8
    rax = v4099;

    // 0x1412ae329: mov rcx, r11
    rcx = v5384;

    // 0x1412ae330: mov r14, r11
    r14 = v5384;

    // 0x1412ae363: mov r11, rax
    r11 = v5375;

    // 0x1412ae371: mov rcx, r11
    rcx = v5469;

    // 0x1412ae378: mov r14, r11
    r14 = v5469;

    // 0x1412ae38c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3792;

    // 0x1412ae390: mov r13, qword ptr [rbp - 0x28]
    r13 = v3263;

    // 0x1412ae3c8: mov rcx, rax
    rcx = v5558;

    // 0x1412ae3cf: mov r11, rax
    r11 = v5558;

    // 0x1412ae3ea: mov rcx, r11
    rcx = v5598;

    // 0x1412ae3ed: sub rcx, r15
    rcx = t68;

    // 0x1412ae3f0: sub rcx, r12
    rcx = t69;

    // 0x1412ae3f3: sub rcx, rdx
    rcx = v5626;

    // 0x1412ae3f6: sub rcx, rbx
    rcx = t70;

    // 0x1412ae403: add rax, rcx
    rax = t71;

    // 0x1412ae406: add rdi, qword ptr [rbp - 0xc0]
    rdi = t72;

    // 0x1412ae40d: add rdi, rbx
    rdi = t73;

    // 0x1412ae41a: add rdx, rdi
    rdx = t74;

    // 0x1412ae42f: mov rbx, rcx
    rbx = v5702;

    // 0x1412ae439: add rdx, rax
    rdx = v5678;

    // 0x1412ae440: mov r14, qword ptr [rbp - 0x88]
    r14 = v2807;

    // 0x1412ae450: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4209;

    // 0x1412ae454: mov rdx, rsi
    rdx = v5764;

    // 0x1412ae45a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4073;

    // 0x1412ae45e: sub rdi, rdx
    rdi = v5775;

    // 0x1412ae461: mov rax, rdi
    rax = v5777;

    // 0x1412ae464: mov r10, qword ptr [rbp - 0x90]
    r10 = v4244;

    // 0x1412ae46b: imul rax, r10
    rax = t75;

    // 0x1412ae46f: add rdx, rax
    rdx = v5789;

    // 0x1412ae472: mov rcx, rsi
    rcx = v5764;

    // 0x1412ae475: sub rcx, rdx
    rcx = t76;

    // 0x1412ae478: mov r12, qword ptr [rbp - 0x60]
    r12 = v4459;

    // 0x1412ae47c: imul rcx, r12
    rcx = v5803;

    // 0x1412ae480: add rax, rcx
    rax = t77;

    // 0x1412ae483: sub rdi, rax
    rdi = t78;

    // 0x1412ae486: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4641;

    // 0x1412ae48e: mov r8, rdi
    r8 = v5825;

    // 0x1412ae491: lea rax, [rdx + rcx]
    rax = t79;

    // 0x1412ae49f: sub rdi, rax
    rdi = t80;

    // 0x1412ae4a2: sub rdi, rsi
    rdi = v5845;

    // 0x1412ae4a5: imul rdi, qword ptr [rbp - 0x40]
    rdi = v5853;

    // 0x1412ae4aa: lea r9, [rsi + rdi]
    r9 = v5861;

    // 0x1412ae4ae: add rax, r9
    rax = t81;

    // 0x1412ae4b1: sub r8, r9
    r8 = t82;

    // 0x1412ae4b4: mov r11, qword ptr [rbp - 0x20]
    r11 = v2857;

    // 0x1412ae4b8: mov r9, r11
    r9 = v5883;

    // 0x1412ae4bb: sub r9, rdx
    r9 = t83;

    // 0x1412ae4cb: add r9, r13
    r9 = t84;

    // 0x1412ae4ce: sub r9, rcx
    r9 = t85;

    // 0x1412ae4d1: sub r9, rsi
    r9 = v5912;

    // 0x1412ae4d4: sub r9, rdi
    r9 = t86;

    // 0x1412ae4dc: add rax, r8
    rax = v5867;

    // 0x1412ae4df: sub r9, r8
    r9 = v5928;

    // 0x1412ae4ec: add rsi, r9
    rsi = t87;

    // 0x1412ae4ef: mov rcx, rbx
    rcx = v5713;

    // 0x1412ae4f2: or rcx, qword ptr [rbp - 0x70]
    rcx = v5333;

    // 0x1412ae4fa: imul rsi, rcx
    rsi = v5958;

    // 0x1412ae4fe: add rsi, rax
    rsi = t88;

    // 0x1412ae508: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5375;

    // 0x1412ae50c: mov r15, qword ptr [rbp - 0x30]
    r15 = v4086;

    // 0x1412ae510: sub r15, rcx
    r15 = t89;

    // 0x1412ae513: mov rax, r10
    rax = v5787;

    // 0x1412ae516: imul rax, r15
    rax = t90;

    // 0x1412ae548: sub rbx, rax
    rbx = t91;

    // 0x1412ae54b: imul rbx, r12
    rbx = v6084;

    // 0x1412ae54f: lea r14, [rax + rcx]
    r14 = t92;

    // 0x1412ae553: add rax, rbx
    rax = t93;

    // 0x1412ae556: sub r15, rax
    r15 = t94;

    // 0x1412ae55e: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3777;

    // 0x1412ae565: mov rcx, rsi
    rcx = v6116;

    // 0x1412ae56b: mov rdx, rsi
    rdx = v6116;

    // 0x1412ae56e: mov r12, rsi
    r12 = v6116;

    // 0x1412ae57f: mov r8, r9
    r8 = v6145;

    // 0x1412ae594: add r8, rax
    r8 = v6158;

    // 0x1412ae59e: mov rsi, rdi
    rsi = v6181;

    // 0x1412ae5a5: add rsi, r8
    rsi = v6173;

    // 0x1412ae5b5: add rax, rax
    rax = v6204;

    // 0x1412ae5c2: add r11, rsi
    r11 = v6219;

    // 0x1412ae5c5: mov r10, r11
    r10 = v6221;

    // 0x1412ae5c8: sub r11, rax
    r11 = v6221;

    // 0x1412ae5e5: mov rax, r12
    rax = v6129;

    // 0x1412ae5f7: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4641;

    // 0x1412ae5fb: or rcx, qword ptr [rbp - 0x50]
    rcx = v5282;

    // 0x1412ae603: mov r12, qword ptr [rbp - 0x40]
    r12 = v4877;

    // 0x1412ae607: or rcx, r12
    rcx = v6339;

    // 0x1412ae60e: imul r15, rcx
    r15 = v6106;

    // 0x1412ae612: lea rdi, [r14 + rbx]
    rdi = t95;

    // 0x1412ae616: add rdi, r15
    rdi = t96;

    // 0x1412ae639: mov rcx, rdx
    rcx = v6382;

    // 0x1412ae682: sub r11, r14
    r11 = t97;

    // 0x1412ae685: sub r11, rbx
    r11 = t98;

    // 0x1412ae692: add r11, rcx
    r11 = t99;

    // 0x1412ae695: sub r11, r15
    r11 = t100;

    // 0x1412ae698: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5968;

    // 0x1412ae69c: imul r11, rsi
    r11 = v6564;

    // 0x1412ae6a0: add r11, rdi
    r11 = t101;

    // 0x1412ae6a3: mov rax, qword ptr [rbp - 0x80]
    rax = v5375;

    // 0x1412ae6ab: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6029;

    // 0x1412ae6d6: or rax, qword ptr [rbp - 0x28]
    rax = v6644;

    // 0x1412ae6de: imul rcx, rax
    rcx = v6608;

    // 0x1412ae6f9: imul rax, rsi
    rax = v6683;

    // 0x1412ae700: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4209;

    // 0x1412ae706: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3507;

    // 0x1412ae70d: or edx, edi
    rdx = t102;

    // 0x1412ae70f: lea eax, [rsi + rdi]
    rax = t103;

    // 0x1412ae712: mov r15d, eax
    r15 = t103;

    // 0x1412ae722: and r15d, r9d
    r15 = t104;

    // 0x1412ae728: mov rdx, rsi
    rdx = v6711;

    // 0x1412ae735: mov r10, rdi
    r10 = v6715;

    // 0x1412ae738: mov rsi, rdi
    rsi = v6715;

    // 0x1412ae73b: shr r10, 0x1e
    r10 = t105;

    // 0x1412ae73f: lea r8d, [rdx + r10]
    r8 = t106;

    // 0x1412ae743: or edx, r10d
    rdx = t107;

    // 0x1412ae74b: seta dil
    rdi = t108;

    // 0x1412ae754: seta bl
    rbx = t109;

    // 0x1412ae761: mov r12, qword ptr [rbp - 0x118]
    r12 = v3438;

    // 0x1412ae768: mov r13, qword ptr [rbp - 0x110]
    r13 = v3601;

    // 0x1412ae773: add r8d, edi
    r8 = t110;

    // 0x1412ae776: mov r13d, r8d
    r13 = t110;

    // 0x1412ae779: and r13d, r9d
    r13 = t111;

    // 0x1412ae77c: sub r8d, edx
    r8 = t112;

    // 0x1412ae77f: sub r8d, ebx
    r8 = t113;

    // 0x1412ae782: and r9d, r8d
    r9 = t114;

    // 0x1412ae785: shl r8, 0x1e
    r8 = t115;

    // 0x1412ae789: or rax, r8
    rax = v6900;

    // 0x1412ae78c: mov r8, qword ptr [rbp - 0x48]
    r8 = v4209;

    // 0x1412ae794: shr rsi, 0x3c
    rsi = t116;

    // 0x1412ae79b: or r15b, sil
    r15 = t117;

    // 0x1412ae7a1: seta r14b
    r14 = t118;

    // 0x1412ae7a5: add r10d, edi
    r10 = t119;

    // 0x1412ae7af: sete r10b
    r10 = t120;

    // 0x1412ae7b3: and dil, r10b
    rdi = t121;

    // 0x1412ae7b6: or dil, r14b
    rdi = t122;

    // 0x1412ae7bc: mov r9, qword ptr [rbp - 0x38]
    r9 = v5726;

    // 0x1412ae7c0: mov r13, qword ptr [rbp - 0x98]
    r13 = v2673;

    // 0x1412ae7cb: mov r9, qword ptr [rbp - 0xe0]
    r9 = v5990;

    // 0x1412ae7de: seta cl
    rcx = t123;

    // 0x1412ae7e1: add edx, ebx
    rdx = t124;

    // 0x1412ae7e3: neg edx
    rdx = t125;

    // 0x1412ae7eb: sete dl
    rdx = t126;

    // 0x1412ae7ee: add r8b, sil
    r8 = t117;

    // 0x1412ae7f1: add r8b, dil
    r8 = t127;

    // 0x1412ae7f4: and bl, dl
    rbx = t128;

    // 0x1412ae7f6: or bl, cl
    rbx = t129;

    // 0x1412ae7f8: add bl, r15b
    rbx = t130;

    // 0x1412ae7fb: sub r8b, bl
    r8 = t131;

    // 0x1412ae808: and rcx, rax
    rcx = t132;

    // 0x1412ae80b: movzx eax, r8b
    rax = t133;

    // 0x1412ae80f: shl rax, 0x3c
    rax = t134;

    // 0x1412ae813: or rcx, rax
    rcx = t135;

    // 0x1412ae820: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4101;

    // 0x1412ae827: imul rax, rdx
    rax = t136;

    // 0x1412ae82b: sub rax, rcx
    rax = t137;

    // 0x1412ae82e: mov r11, qword ptr [rbp - 0x90]
    r11 = v4244;

    // 0x1412ae835: imul rax, r11
    rax = t138;

    // 0x1412ae839: add rax, rcx
    rax = t139;

    // 0x1412ae83c: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4386;

    // 0x1412ae843: sub rcx, rax
    rcx = t140;

    // 0x1412ae846: mov r10, qword ptr [rbp - 0x60]
    r10 = v4459;

    // 0x1412ae84a: imul rcx, r10
    rcx = v7173;

    // 0x1412ae84e: sub rdx, rax
    rdx = t141;

    // 0x1412ae851: add rax, rcx
    rax = t142;

    // 0x1412ae854: sub rdx, rcx
    rdx = t143;

    // 0x1412ae857: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6341;

    // 0x1412ae85b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5968;

    // 0x1412ae862: imul rdx, rcx
    rdx = v7203;

    // 0x1412ae866: add rdx, rax
    rdx = t144;

    // 0x1412ae870: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3956;

    // 0x1412ae874: or rdx, qword ptr [rbp - 0x108]
    rdx = t145;

    // 0x1412ae88d: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3777;

    // 0x1412ae898: mov r12, qword ptr [rbp - 0x120]
    r12 = v3858;

    // 0x1412ae89f: mov rax, r12
    rax = v7275;

    // 0x1412ae8a2: or rax, r10
    rax = t146;

    // 0x1412ae8a5: or rax, rdx
    rax = t147;

    // 0x1412ae8a8: or rax, qword ptr [rbp - 0x58]
    rax = v7286;

    // 0x1412ae8ba: mov rcx, rax
    rcx = v7300;

    // 0x1412ae8c1: add rcx, r8
    rcx = v7271;

    // 0x1412ae8ce: mov r14, qword ptr [rbp - 0x88]
    r14 = v2807;

    // 0x1412ae8e0: add r9, r8
    r9 = v7324;

    // 0x1412ae8f4: add rdi, rax
    rdi = v7351;

    // 0x1412ae8f7: mov r15, qword ptr [rbp - 0x40]
    r15 = v4877;

    // 0x1412ae8fb: imul rdi, r15
    rdi = v7359;

    // 0x1412ae8ff: add rcx, rdi
    rcx = v7369;

    // 0x1412ae90f: mov r8, rbx
    r8 = v7269;

    // 0x1412ae91a: add rdi, rax
    rdi = v7381;

    // 0x1412ae91d: add r8, rax
    r8 = v7381;

    // 0x1412ae925: add rcx, rdi
    rcx = v7373;

    // 0x1412ae928: sub r8, rdi
    r8 = v7409;

    // 0x1412ae92b: mov rdx, rsi
    rdx = v7213;

    // 0x1412ae92e: imul r8, rsi
    r8 = v7429;

    // 0x1412ae93c: mov rax, qword ptr [rbp - 0x128]
    rax = v4114;

    // 0x1412ae943: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4209;

    // 0x1412ae947: sub rax, rdi
    rax = v7462;

    // 0x1412ae94a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6651;

    // 0x1412ae951: imul rax, rsi
    rax = v7466;

    // 0x1412ae955: add rax, rdi
    rax = v7483;

    // 0x1412ae95f: mov r9, qword ptr [rbp - 0x138]
    r9 = v4127;

    // 0x1412ae966: mov rax, r9
    rax = v7506;

    // 0x1412ae969: mov rdi, qword ptr [rbp - 0x130]
    rdi = v4194;

    // 0x1412ae970: sub rax, rdi
    rax = v7508;

    // 0x1412ae973: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5333;

    // 0x1412ae977: or rcx, r15
    rcx = v7520;

    // 0x1412ae97d: mov rbx, r11
    rbx = v7157;

    // 0x1412ae980: mov rdx, r11
    rdx = v7157;

    // 0x1412ae983: or rdx, rcx
    rdx = t148;

    // 0x1412ae986: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5702;

    // 0x1412ae98d: or rdx, r8
    rdx = v7540;

    // 0x1412ae990: mov r15, qword ptr [rbp - 0x28]
    r15 = v6321;

    // 0x1412ae994: or rdx, r15
    rdx = v7549;

    // 0x1412ae997: imul rdx, rax
    rdx = t149;

    // 0x1412ae99b: add rdx, rdi
    rdx = v7565;

    // 0x1412ae9a5: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4386;

    // 0x1412ae9ac: mov rax, qword ptr [rbp - 0x140]
    rax = v4140;

    // 0x1412ae9b3: sub rax, r11
    rax = v7590;

    // 0x1412ae9b6: imul rax, rsi
    rax = v7592;

    // 0x1412ae9ba: add rax, r11
    rax = v7600;

    // 0x1412ae9c4: mov rax, qword ptr [rbp - 0x78]
    rax = v7247;

    // 0x1412ae9c8: or rax, r12
    rax = t150;

    // 0x1412ae9cb: or rax, rcx
    rax = t151;

    // 0x1412ae9ce: or rax, r8
    rax = v7632;

    // 0x1412ae9d1: mov r12, r8
    r12 = v7547;

    // 0x1412ae9d4: or rax, r15
    rax = v7639;

    // 0x1412ae9d7: mov rcx, rax
    rcx = v7648;

    // 0x1412ae9e4: imul rax, rcx
    rax = t152;

    // 0x1412ae9f2: add rcx, rax
    rcx = t153;

    // 0x1412ae9f5: imul rcx, qword ptr [rbp - 0xb8]
    rcx = t154;

    // 0x1412aea11: mov rax, qword ptr [rbp - 0x150]
    rax = v4166;

    // 0x1412aea25: mov r8, qword ptr [rbp - 0x158]
    r8 = v4153;

    // 0x1412aea4b: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3245;

    // 0x1412aea52: or r14, rax
    r14 = v7757;

    // 0x1412aea63: or rax, r14
    rax = v7764;

    // 0x1412aea78: or rcx, rax
    rcx = v7796;

    // 0x1412aea7b: mov rax, rcx
    rax = v7828;

    // 0x1412aea7e: mul rdx
    rax = v7721;

    // 0x1412aea85: or rdx, r8
    rdx = v7842;

    // 0x1412aea8b: adc rdx, rdi
    rdx = v7707;

    // 0x1412aeab6: mov rcx, qword ptr [rbp - 0x160]
    rcx = v4179;

    // 0x1412aeabd: sub rcx, r11
    rcx = v7911;

    // 0x1412aeac0: mov rax, rcx
    rax = v7913;

    // 0x1412aeac3: imul rax, rbx
    rax = t155;

    // 0x1412aeac7: mov r14, rbx
    r14 = v7536;

    // 0x1412aeaca: add r11, rax
    r11 = v7923;

    // 0x1412aeacd: sub r9, r11
    r9 = t156;

    // 0x1412aead0: mov r15, qword ptr [rbp - 0x60]
    r15 = v4459;

    // 0x1412aead4: imul r9, r15
    r9 = v7937;

    // 0x1412aead8: add rax, r9
    rax = t157;

    // 0x1412aeadb: sub rcx, rax
    rcx = t158;

    // 0x1412aeade: imul rcx, qword ptr [rbp - 0x30]
    rcx = v7959;

    // 0x1412aeae3: mov r10, rcx
    r10 = v7967;

    // 0x1412aeaf0: mov r8, qword ptr [rbp - 0x168]
    r8 = v3626;

    // 0x1412aeaf7: and rcx, r8
    rcx = t159;

    // 0x1412aeafa: add rcx, rcx
    rcx = t160;

    // 0x1412aeb07: lea rax, [r8 + rbx]
    rax = t161;

    // 0x1412aeb0b: mov rsi, rax
    rsi = v7994;

    // 0x1412aeb0e: sub rax, rcx
    rax = t162;

    // 0x1412aeb11: lea rcx, [r11 + r9]
    rcx = t163;

    // 0x1412aeb15: add rcx, r10
    rcx = t164;

    // 0x1412aeb22: and rsi, rdx
    rsi = t165;

    // 0x1412aeb25: mov rdi, r8
    rdi = v7975;

    // 0x1412aeb28: shr rdi, 0x27
    rdi = t166;

    // 0x1412aeb2c: shr r8, 0x26
    r8 = t167;

    // 0x1412aeb30: and r8d, 0x149145b
    r8 = t168;

    // 0x1412aeb3a: adc edi, 0
    rdi = t169;

    // 0x1412aeb3d: and rax, rdx
    rax = t170;

    // 0x1412aeb43: sbb edi, r8d
    rdi = t171;

    // 0x1412aeb46: sub rax, r11
    rax = t172;

    // 0x1412aeb49: add edi, 0xa48a2d
    rdi = t173;

    // 0x1412aeb4f: shl rdi, 0x27
    rdi = t174;

    // 0x1412aeb53: add rax, rdi
    rax = t175;

    // 0x1412aeb56: sub rax, r9
    rax = t176;

    // 0x1412aeb59: sub rax, r10
    rax = t177;

    // 0x1412aeb5c: imul rax, qword ptr [rbp - 0x18]
    rax = v8130;

    // 0x1412aeb61: add rax, rcx
    rax = t178;

    // 0x1412aeb6b: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3807;

    // 0x1412aeb72: mov rdx, qword ptr [rbp - 0x148]
    rdx = v4670;

    // 0x1412aeb79: sub rdx, rcx
    rdx = t179;

    // 0x1412aeb86: add rax, rdx
    rax = t180;

    // 0x1412aeb89: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4641;

    // 0x1412aeb91: add rax, rcx
    rax = v8161;

    // 0x1412aeb9e: sub rcx, rax
    rcx = t181;

    // 0x1412aeba1: mov r9, qword ptr [rbp - 0x40]
    r9 = v4877;

    // 0x1412aeba5: imul rcx, r9
    rcx = v8199;

    // 0x1412aeba9: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5116;

    // 0x1412aebb0: sub rdx, rax
    rdx = t182;

    // 0x1412aebb3: sub rdx, rcx
    rdx = t183;

    // 0x1412aebb6: mov rsi, rdx
    rsi = v8223;

    // 0x1412aebc3: add rdx, rsi
    rdx = t184;

    // 0x1412aebc6: mov r10, qword ptr [rbp - 0x50]
    r10 = v5282;

    // 0x1412aebce: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5598;

    // 0x1412aebd5: sub rsi, rax
    rsi = t185;

    // 0x1412aebd8: sub rsi, rcx
    rsi = t186;

    // 0x1412aebdb: sub rsi, rdx
    rsi = v8259;

    // 0x1412aebde: mov r8, rsi
    r8 = v8267;

    // 0x1412aebeb: add rsi, r8
    rsi = t187;

    // 0x1412aebee: add rax, qword ptr [rbp - 0xc0]
    rax = t188;

    // 0x1412aebf5: add rax, rcx
    rax = t189;

    // 0x1412aebfc: add rax, rdx
    rax = v8295;

    // 0x1412aec09: add rcx, rax
    rcx = t190;

    // 0x1412aec0c: add rcx, rsi
    rcx = v8317;

    // 0x1412aec20: imul rax, r14
    rax = t191;

    // 0x1412aec2e: imul rcx, r14
    rcx = t192;

    // 0x1412aec3c: add rdx, rcx
    rdx = t193;

    // 0x1412aec3f: imul rdx, r15
    rdx = v8358;

    // 0x1412aec43: sub rcx, rdx
    rcx = t194;

    // 0x1412aec50: lea rsi, [rcx + r8]
    rsi = t195;

    // 0x1412aec58: sub rcx, rsi
    rcx = v8370;

    // 0x1412aec65: add rdi, rcx
    rdi = t196;

    // 0x1412aec68: imul rdi, r9
    rdi = v8396;

    // 0x1412aec6c: sub rcx, rdi
    rcx = t197;

    // 0x1412aec79: add r9, rcx
    r9 = t198;

    // 0x1412aec80: sub rcx, r9
    rcx = v8408;

    // 0x1412aec8d: add r10, rcx
    r10 = t199;

    // 0x1412aec90: imul r10, qword ptr [rbp - 0x70]
    r10 = v8440;

    // 0x1412aec95: sub rcx, r10
    rcx = t200;

    // 0x1412aec98: add rcx, r8
    rcx = t201;

    // 0x1412aec9f: add rax, qword ptr [rbp - 0x178]
    rax = t202;

    // 0x1412aeca6: add rax, rdx
    rax = t203;

    // 0x1412aeca9: add rax, rsi
    rax = v8480;

    // 0x1412aecac: add rax, rdi
    rax = t204;

    // 0x1412aecaf: add rax, r9
    rax = v8496;

    // 0x1412aecb2: add rax, r10
    rax = t205;

    // 0x1412aecb5: add rax, rcx
    rax = v8512;

    // 0x1412aecc2: add rcx, rax
    rcx = t206;

    // 0x1412aecc5: add rcx, qword ptr [rbp - 0x38]
    rcx = t207;

    // 0x1412aecc9: mov r12, r13
    r12 = v6991;

    // 0x1412aecd3: pop rbp
    rbp = v2057;

    // 0x14040374d: mov rsp, r12
    rsp = v8546;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7004;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6578;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6703;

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
    r9 = v7226;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7443;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7487;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7569;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7604;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7673;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8142;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140025f99: mov rsi, rcx
    rsi = v8574;

    // 0x140025fa6: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140025fb0: mov r10, rdx
    r10 = v8630;

    // 0x140025fb3: imul r10, r9
    r10 = t208;

    // 0x140025fb7: mov rbx, r10
    rbx = v8716;

    // 0x140025fba: shr rbx, 0x20
    rbx = t209;

    // 0x140025fbe: mov rcx, r10
    rcx = v8716;

    // 0x140025fc1: shr rcx, 0x3c
    rcx = t210;

    // 0x140025fc5: shr rbx, cl
    rbx = t211;

    // 0x140025fc8: xor rbx, r10
    rbx = t212;

    // 0x140025fcb: imul rbx, r9
    rbx = t213;

    // 0x140025fcf: xor rbx, rdx
    rbx = t214;

    // 0x140025fd5: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x140025fe8: imul rcx, rbx
    rcx = t215;

    // 0x140025ff6: xor rdi, rdx
    rdi = t216;

    // 0x140025ff9: xor rdi, rcx
    rdi = t217;

    // 0x140025ffc: imul rbx, rax
    rbx = t218;

    // 0x140026007: sub rax, rbx
    rax = t219;

    // 0x14002600a: mov rcx, rdi
    rcx = v8791;

    // 0x14002600d: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t220;
    *(uint8_t*)0x7fff001fee4e = t221;
    *(uint8_t*)0x7fff001fee4d = t222;
    *(uint8_t*)0x7fff001fee4c = t223;
    *(uint8_t*)0x7fff001fee4b = t224;
    *(uint8_t*)0x7fff001fee4a = t225;
    *(uint8_t*)0x7fff001fee49 = t226;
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
    *(uint8_t*)0x7fff001fee77 = t227;
    *(uint8_t*)0x7fff001fee76 = t228;
    *(uint8_t*)0x7fff001fee75 = t229;
    *(uint8_t*)0x7fff001fee74 = t230;
    *(uint8_t*)0x7fff001fee73 = t231;
    *(uint8_t*)0x7fff001fee72 = t232;
    *(uint8_t*)0x7fff001fee71 = t233;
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
    *(uint8_t*)0x7fff001fee97 = t234;
    *(uint8_t*)0x7fff001fee96 = t235;
    *(uint8_t*)0x7fff001fee95 = t236;
    *(uint8_t*)0x7fff001fee94 = t237;
    *(uint8_t*)0x7fff001fee93 = t238;
    *(uint8_t*)0x7fff001fee92 = t239;
    *(uint8_t*)0x7fff001fee91 = t240;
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
    *(uint8_t*)0x7fff001feecf = t241;
    *(uint8_t*)0x7fff001feece = t242;
    *(uint8_t*)0x7fff001feecd = t243;
    *(uint8_t*)0x7fff001feecc = t244;
    *(uint8_t*)0x7fff001feecb = t245;
    *(uint8_t*)0x7fff001feeca = t246;
    *(uint8_t*)0x7fff001feec9 = t247;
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
    *(uint8_t*)0x7fff001fee27 = t248;
    *(uint8_t*)0x7fff001fee26 = t249;
    *(uint8_t*)0x7fff001fee25 = t250;
    *(uint8_t*)0x7fff001fee24 = t251;
    *(uint8_t*)0x7fff001fee23 = t252;
    *(uint8_t*)0x7fff001fee22 = t253;
    *(uint8_t*)0x7fff001fee21 = t254;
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
    *(uint8_t*)0x7fff001fef2f = t255;
    *(uint8_t*)0x7fff001fef2e = t256;
    *(uint8_t*)0x7fff001fef2d = t257;
    *(uint8_t*)0x7fff001fef2c = t258;
    *(uint8_t*)0x7fff001fef2b = t259;
    *(uint8_t*)0x7fff001fef2a = t260;
    *(uint8_t*)0x7fff001fef29 = t261;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t262;
    *(uint8_t*)0x7fff001fef3e = t263;
    *(uint8_t*)0x7fff001fef3d = t264;
    *(uint8_t*)0x7fff001fef3c = t265;
    *(uint8_t*)0x7fff001fef3b = t266;
    *(uint8_t*)0x7fff001fef3a = t267;
    *(uint8_t*)0x7fff001fef39 = t268;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t269;
    *(uint8_t*)0x7fff001fef46 = t270;
    *(uint8_t*)0x7fff001fef45 = t271;
    *(uint8_t*)0x7fff001fef44 = t272;
    *(uint8_t*)0x7fff001fef43 = t273;
    *(uint8_t*)0x7fff001fef42 = t274;
    *(uint8_t*)0x7fff001fef41 = t275;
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
    *(uint8_t*)0x7fff001fef67 = t276;
    *(uint8_t*)0x7fff001fef66 = t277;
    *(uint8_t*)0x7fff001fef65 = t278;
    *(uint8_t*)0x7fff001fef64 = t279;
    *(uint8_t*)0x7fff001fef63 = t280;
    *(uint8_t*)0x7fff001fef62 = t281;
    *(uint8_t*)0x7fff001fef61 = t282;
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
    *(uint8_t*)0x7fff001fef97 = t283;
    *(uint8_t*)0x7fff001fef96 = t284;
    *(uint8_t*)0x7fff001fef95 = t285;
    *(uint8_t*)0x7fff001fef94 = t286;
    *(uint8_t*)0x7fff001fef93 = t287;
    *(uint8_t*)0x7fff001fef92 = t288;
    *(uint8_t*)0x7fff001fef91 = t289;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t290;
    *(uint8_t*)0x7fff001fef9e = t291;
    *(uint8_t*)0x7fff001fef9d = t292;
    *(uint8_t*)0x7fff001fef9c = t293;
    *(uint8_t*)0x7fff001fef9b = t294;
    *(uint8_t*)0x7fff001fef9a = t295;
    *(uint8_t*)0x7fff001fef99 = t296;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t297;
    *(uint8_t*)0x7fff001fefb6 = t298;
    *(uint8_t*)0x7fff001fefb5 = t299;
    *(uint8_t*)0x7fff001fefb4 = t300;
    *(uint8_t*)0x7fff001fefb3 = t301;
    *(uint8_t*)0x7fff001fefb2 = t302;
    *(uint8_t*)0x7fff001fefb1 = t303;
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

    // 0x1403a8ed6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400eac13: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400eac24: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1412ada45: push rbp
    *(uint8_t*)0x7fff001fee37 = t276;
    *(uint8_t*)0x7fff001fee36 = t277;
    *(uint8_t*)0x7fff001fee35 = t278;
    *(uint8_t*)0x7fff001fee34 = t279;
    *(uint8_t*)0x7fff001fee33 = t280;
    *(uint8_t*)0x7fff001fee32 = t281;
    *(uint8_t*)0x7fff001fee31 = t282;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1412ada5b: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x1412ada81: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa1d7c9d0374ab7d1;

    // 0x1412ada95: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa1d7c9d0374ab7d2;

    // 0x1412adad0: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2857;

    // 0x1412adb15: cmp r13, r9
    *(bytes<0>*)<sym> = 0x7c82732116f81ab5;

    // 0x1412adb1b: mov byte ptr [rbp - 9], al
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x1412adb2b: cmp r13, r9
    *(bytes<0>*)<sym> = 0x7c82732116f81ab6;

    // 0x1412adba6: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x40;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x3d;
    *(uint64_t*)0x7fff001fecb8 = v2851;

    // 0x1412adbcd: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x3eb71e0cdd8d1afa;

    // 0x1412adbfd: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3263;

    // 0x1412adc4f: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3011;

    // 0x1412adc84: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3245;

    // 0x1412adc8b: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x69;
    *(uint8_t*)0x7fff001fed1e = 0xbb;
    *(uint8_t*)0x7fff001fed1d = 0x58;
    *(uint8_t*)0x7fff001fed1c = 0x31;
    *(uint8_t*)0x7fff001fed1b = 0x69;
    *(uint8_t*)0x7fff001fed1a = 0xac;
    *(uint8_t*)0x7fff001fed19 = 0xdc;
    *(uint64_t*)0x7fff001fed18 = v3438;

    // 0x1412adcd1: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t304;
    *(uint8_t*)0x7fff001fed7e = t305;
    *(uint8_t*)0x7fff001fed7d = t306;
    *(uint8_t*)0x7fff001fed7c = t307;
    *(uint8_t*)0x7fff001fed7b = t308;
    *(uint8_t*)0x7fff001fed7a = t309;
    *(uint8_t*)0x7fff001fed79 = t310;
    *(uint64_t*)0x7fff001fed78 = v3507;

    // 0x1412add27: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t311;
    *(uint8_t*)0x7fff001fed26 = t312;
    *(uint8_t*)0x7fff001fed25 = t313;
    *(uint8_t*)0x7fff001fed24 = t314;
    *(uint8_t*)0x7fff001fed23 = t315;
    *(uint8_t*)0x7fff001fed22 = t316;
    *(uint8_t*)0x7fff001fed21 = t317;
    *(uint64_t*)0x7fff001fed20 = v3601;

    // 0x1412addc3: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3777;

    // 0x1412addd8: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3792;

    // 0x1412adddf: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t318;
    *(uint8_t*)0x7fff001fecc6 = t319;
    *(uint8_t*)0x7fff001fecc5 = t320;
    *(uint8_t*)0x7fff001fecc4 = t321;
    *(uint8_t*)0x7fff001fecc3 = t322;
    *(uint8_t*)0x7fff001fecc2 = t323;
    *(uint8_t*)0x7fff001fecc1 = t324;
    *(uint64_t*)0x7fff001fecc0 = v3807;

    // 0x1412ade08: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3858;

    // 0x1412ade1c: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = t325;
    *(uint8_t*)0x7fff001fecce = t326;
    *(uint8_t*)0x7fff001feccd = t327;
    *(uint8_t*)0x7fff001feccc = t328;
    *(uint8_t*)0x7fff001feccb = t329;
    *(uint8_t*)0x7fff001fecca = t330;
    *(uint8_t*)0x7fff001fecc9 = t331;
    *(uint64_t*)0x7fff001fecc8 = v3626;

    // 0x1412ade59: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v3956;

    // 0x1412adea1: cmp r11, rcx
    *(bytes<0>*)<sym> = t332;

    // 0x1412adea7: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x6e;
    *(uint8_t*)0x7fff001fed76 = 0xd1;
    *(uint8_t*)0x7fff001fed75 = 0xb3;
    *(uint8_t*)0x7fff001fed74 = 0x2b;
    *(uint8_t*)0x7fff001fed73 = 0xae;
    *(uint8_t*)0x7fff001fed72 = 0x33;
    *(uint8_t*)0x7fff001fed71 = 0x23;
    *(uint64_t*)0x7fff001fed70 = v4060;

    // 0x1412adeb2: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t333;
    *(uint8_t*)0x7fff001fee1e = t334;
    *(uint8_t*)0x7fff001fee1d = t335;
    *(uint8_t*)0x7fff001fee1c = t336;
    *(uint8_t*)0x7fff001fee1b = t337;
    *(uint8_t*)0x7fff001fee1a = t338;
    *(uint8_t*)0x7fff001fee19 = t339;
    *(uint64_t*)0x7fff001fee18 = v4073;

    // 0x1412adeba: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t340;
    *(uint8_t*)0x7fff001fee06 = t341;
    *(uint8_t*)0x7fff001fee05 = t342;
    *(uint8_t*)0x7fff001fee04 = t343;
    *(uint8_t*)0x7fff001fee03 = t344;
    *(uint8_t*)0x7fff001fee02 = t345;
    *(uint8_t*)0x7fff001fee01 = t346;
    *(uint64_t*)0x7fff001fee00 = v4086;

    // 0x1412adec9: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t347;
    *(uint8_t*)0x7fff001fed3e = t348;
    *(uint8_t*)0x7fff001fed3d = t349;
    *(uint8_t*)0x7fff001fed3c = t350;
    *(uint8_t*)0x7fff001fed3b = t351;
    *(uint8_t*)0x7fff001fed3a = t352;
    *(uint8_t*)0x7fff001fed39 = t353;
    *(uint64_t*)0x7fff001fed38 = v4101;

    // 0x1412aded7: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t354;
    *(uint8_t*)0x7fff001fed0e = t355;
    *(uint8_t*)0x7fff001fed0d = t356;
    *(uint8_t*)0x7fff001fed0c = t357;
    *(uint8_t*)0x7fff001fed0b = t358;
    *(uint8_t*)0x7fff001fed0a = t359;
    *(uint8_t*)0x7fff001fed09 = t360;
    *(uint64_t*)0x7fff001fed08 = v4114;

    // 0x1412adee5: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t361;
    *(uint8_t*)0x7fff001fecfe = t362;
    *(uint8_t*)0x7fff001fecfd = t363;
    *(uint8_t*)0x7fff001fecfc = t364;
    *(uint8_t*)0x7fff001fecfb = t365;
    *(uint8_t*)0x7fff001fecfa = t366;
    *(uint8_t*)0x7fff001fecf9 = t367;
    *(uint64_t*)0x7fff001fecf8 = v4127;

    // 0x1412adef3: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t368;
    *(uint8_t*)0x7fff001fecf6 = t369;
    *(uint8_t*)0x7fff001fecf5 = t370;
    *(uint8_t*)0x7fff001fecf4 = t371;
    *(uint8_t*)0x7fff001fecf3 = t372;
    *(uint8_t*)0x7fff001fecf2 = t373;
    *(uint8_t*)0x7fff001fecf1 = t374;
    *(uint64_t*)0x7fff001fecf0 = v4140;

    // 0x1412adf01: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4153;

    // 0x1412adf0f: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4166;

    // 0x1412adf1d: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t375;
    *(uint8_t*)0x7fff001fecd6 = t376;
    *(uint8_t*)0x7fff001fecd5 = t377;
    *(uint8_t*)0x7fff001fecd4 = t378;
    *(uint8_t*)0x7fff001fecd3 = t379;
    *(uint8_t*)0x7fff001fecd2 = t380;
    *(uint8_t*)0x7fff001fecd1 = t381;
    *(uint64_t*)0x7fff001fecd0 = v4179;

    // 0x1412adf32: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4194;

    // 0x1412adf47: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4209;

    // 0x1412adf5d: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4226;

    // 0x1412adf6c: and eax, ebx
    *(bytes<0>*)<sym> = t382;

    // 0x1412adf71: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t383;
    *(uint8_t*)0x7fff001feda6 = t384;
    *(uint8_t*)0x7fff001feda5 = t385;
    *(uint8_t*)0x7fff001feda4 = t386;
    *(uint8_t*)0x7fff001feda3 = t387;
    *(uint8_t*)0x7fff001feda2 = t388;
    *(uint8_t*)0x7fff001feda1 = t389;
    *(uint64_t*)0x7fff001feda0 = v4244;

    // 0x1412ae02c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4459;

    // 0x1412ae057: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4386;

    // 0x1412ae08f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x70727c538c158114;

    // 0x1412ae0c3: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4641;

    // 0x1412ae0d1: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = 0x40;
    *(uint8_t*)0x7fff001fecee = 0xe0;
    *(uint8_t*)0x7fff001feced = 0x84;
    *(uint8_t*)0x7fff001fecec = 0xb0;
    *(uint8_t*)0x7fff001feceb = 0x5a;
    *(uint8_t*)0x7fff001fecea = 0xd9;
    *(uint8_t*)0x7fff001fece9 = 0xa1;
    *(uint64_t*)0x7fff001fece8 = v4670;

    // 0x1412ae152: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x8;

    // 0x1412ae164: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0xd8;
    *(uint8_t*)0x7fff001fedae = 0x42;
    *(uint8_t*)0x7fff001fedad = 0xb4;
    *(uint8_t*)0x7fff001fedac = 0xeb;
    *(uint8_t*)0x7fff001fedab = 0x1d;
    *(uint8_t*)0x7fff001fedaa = 0x67;
    *(uint8_t*)0x7fff001feda9 = 0x8e;
    *(uint64_t*)0x7fff001feda8 = v2807;

    // 0x1412ae17b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4877;

    // 0x1412ae190: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8d41ae1d90bf2197;

    // 0x1412ae197: mov byte ptr [rbp - 6], r14b
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x1412ae1d4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd16912eff4880a43;

    // 0x1412ae1da: mov byte ptr [rbp - 7], al
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x1412ae216: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x479e76cf43adb5d8;

    // 0x1412ae21d: mov byte ptr [rbp - 5], r13b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1412ae250: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0xe6;
    *(uint8_t*)0x7fff001fed36 = 0x20;
    *(uint8_t*)0x7fff001fed35 = 0x84;
    *(uint8_t*)0x7fff001fed34 = 0xc3;
    *(uint8_t*)0x7fff001fed33 = 0xe3;
    *(uint8_t*)0x7fff001fed32 = 0xbc;
    *(uint8_t*)0x7fff001fed31 = 0x77;
    *(uint64_t*)0x7fff001fed30 = v5116;

    // 0x1412ae2d2: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5282;

    // 0x1412ae2f6: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5333;

    // 0x1412ae30b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9e2d2321e56e90a8;

    // 0x1412ae30e: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1412ae34e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x32f59a121dd06843;

    // 0x1412ae355: mov byte ptr [rbp - 4], r8b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1412ae366: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x4;
    *(uint64_t*)0x7fff001fedb0 = v5375;

    // 0x1412ae394: mov qword ptr [rcx + r13], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v5500;

    // 0x1412ae3ac: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x580072f291bdf39b;

    // 0x1412ae3b3: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1412ae3e3: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0xc0;
    *(uint8_t*)0x7fff001fed46 = 0xf4;
    *(uint8_t*)0x7fff001fed45 = 0x50;
    *(uint8_t*)0x7fff001fed44 = 0xcc;
    *(uint8_t*)0x7fff001fed43 = 0x4a;
    *(uint8_t*)0x7fff001fed42 = 0x8f;
    *(uint8_t*)0x7fff001fed41 = 0xfe;
    *(uint64_t*)0x7fff001fed40 = v5598;

    // 0x1412ae432: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5702;

    // 0x1412ae43c: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t390;
    *(uint8_t*)0x7fff001fedfe = t391;
    *(uint8_t*)0x7fff001fedfd = t392;
    *(uint8_t*)0x7fff001fedfc = t393;
    *(uint8_t*)0x7fff001fedfb = t394;
    *(uint8_t*)0x7fff001fedfa = t395;
    *(uint8_t*)0x7fff001fedf9 = t396;
    *(uint64_t*)0x7fff001fedf8 = v5726;

    // 0x1412ae4f6: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5968;

    // 0x1412ae501: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t397;
    *(uint8_t*)0x7fff001fed56 = t398;
    *(uint8_t*)0x7fff001fed55 = t399;
    *(uint8_t*)0x7fff001fed54 = t400;
    *(uint8_t*)0x7fff001fed53 = t401;
    *(uint8_t*)0x7fff001fed52 = t402;
    *(uint8_t*)0x7fff001fed51 = t403;
    *(uint64_t*)0x7fff001fed50 = v5990;

    // 0x1412ae527: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x9c;
    *(uint8_t*)0x7fff001fed5e = 0x4f;
    *(uint8_t*)0x7fff001fed5d = 0x4f;
    *(uint8_t*)0x7fff001fed5c = 0xe4;
    *(uint8_t*)0x7fff001fed5b = 0x8b;
    *(uint8_t*)0x7fff001fed5a = 0xe2;
    *(uint8_t*)0x7fff001fed59 = 0x1;
    *(uint64_t*)0x7fff001fed58 = v6029;

    // 0x1412ae53e: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x9b;
    *(uint8_t*)0x7fff001fed66 = 0xd9;
    *(uint8_t*)0x7fff001fed65 = 0x91;
    *(uint8_t*)0x7fff001fed64 = 0xd1;
    *(uint8_t*)0x7fff001fed63 = 0x80;
    *(uint8_t*)0x7fff001fed62 = 0x44;
    *(uint8_t*)0x7fff001fed61 = 0xf7;
    *(uint64_t*)0x7fff001fed60 = v6057;

    // 0x1412ae58d: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6158;

    // 0x1412ae5ff: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6321;

    // 0x1412ae60a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6341;

    // 0x1412ae643: cmp qword ptr [rbp - 0xc8], r8
    *(bytes<0>*)<sym> = v6158;

    // 0x1412ae64e: cmp rdx, r8
    *(bytes<0>*)<sym> = v6382;

    // 0x1412ae66b: cmp r10, rsi
    *(bytes<0>*)<sym> = v6398;

    // 0x1412ae67d: cmp r10, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412ae6da: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6651;

    // 0x1412ae70d: or edx, edi
    *(bytes<0>*)<sym> = t404;

    // 0x1412ae70f: lea eax, [rsi + rdi]
    *(bytes<0>*)<sym> = t404;

    // 0x1412ae722: and r15d, r9d
    *(bytes<0>*)<sym> = t405;

    // 0x1412ae73f: lea r8d, [rdx + r10]
    *(bytes<0>*)<sym> = t406;

    // 0x1412ae743: or edx, r10d
    *(bytes<0>*)<sym> = t406;

    // 0x1412ae748: cmp ebx, r15d
    *(bytes<0>*)<sym> = t407;

    // 0x1412ae751: cmp eax, r15d
    *(bytes<0>*)<sym> = t407;

    // 0x1412ae76f: mov qword ptr [r15 + r12], r13
    *(uint8_t*)0x7fff001ff00f = t408;
    *(uint8_t*)0x7fff001ff00e = t409;
    *(uint8_t*)0x7fff001ff00d = t410;
    *(uint8_t*)0x7fff001ff00c = t411;
    *(uint8_t*)0x7fff001ff00b = t412;
    *(uint8_t*)0x7fff001ff00a = t413;
    *(uint8_t*)0x7fff001ff009 = t414;
    *(uint64_t*)0x7fff001ff008 = v6842;

    // 0x1412ae773: add r8d, edi
    *(bytes<0>*)<sym> = t415;

    // 0x1412ae779: and r13d, r9d
    *(bytes<0>*)<sym> = t416;

    // 0x1412ae77c: sub r8d, edx
    *(bytes<0>*)<sym> = t417;

    // 0x1412ae77f: sub r8d, ebx
    *(bytes<0>*)<sym> = t418;

    // 0x1412ae782: and r9d, r8d
    *(bytes<0>*)<sym> = t419;

    // 0x1412ae79e: cmp r14d, r13d
    *(bytes<0>*)<sym> = t420;

    // 0x1412ae7a5: add r10d, edi
    *(bytes<0>*)<sym> = t421;

    // 0x1412ae7a8: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t422;

    // 0x1412ae7b9: cmp r9d, r13d
    *(bytes<0>*)<sym> = t423;

    // 0x1412ae7c7: mov qword ptr [r13], r9
    *(uint8_t*)0x7fff001fee47 = t424;
    *(uint8_t*)0x7fff001fee46 = t425;
    *(uint8_t*)0x7fff001fee45 = t426;
    *(uint8_t*)0x7fff001fee44 = t427;
    *(uint8_t*)0x7fff001fee43 = t428;
    *(uint8_t*)0x7fff001fee42 = t429;
    *(uint8_t*)0x7fff001fee41 = t430;
    *(uint64_t*)0x7fff001fee40 = v6989;

    // 0x1412ae7d2: mov qword ptr [r13 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t431;
    *(uint8_t*)0x7fff001fee4e = t432;
    *(uint8_t*)0x7fff001fee4d = t433;
    *(uint8_t*)0x7fff001fee4c = t434;
    *(uint8_t*)0x7fff001fee4b = t435;
    *(uint8_t*)0x7fff001fee4a = t436;
    *(uint8_t*)0x7fff001fee49 = t437;
    *(uint64_t*)0x7fff001fee48 = v7004;

    // 0x1412ae7d6: mov qword ptr [r13 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t438;
    *(uint8_t*)0x7fff001fee76 = t439;
    *(uint8_t*)0x7fff001fee75 = t440;
    *(uint8_t*)0x7fff001fee74 = t441;
    *(uint8_t*)0x7fff001fee73 = t442;
    *(uint8_t*)0x7fff001fee72 = t443;
    *(uint8_t*)0x7fff001fee71 = t444;
    *(uint64_t*)0x7fff001fee70 = v6578;

    // 0x1412ae7da: mov qword ptr [r13 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x7f;
    *(uint8_t*)0x7fff001fee8c = 0xff;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x1f;
    *(uint8_t*)0x7fff001fee89 = 0xf0;
    *(uint64_t*)0x7fff001fee88 = v6703;

    // 0x1412ae7e1: add edx, ebx
    *(bytes<0>*)<sym> = t445;

    // 0x1412ae7e3: neg edx
    *(bytes<0>*)<sym> = t446;

    // 0x1412ae7e5: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t447;

    // 0x1412ae80b: movzx eax, r8b
    *(bytes<0>*)<sym> = t448;
    *(bytes<0>*)<sym> = t449;

    // 0x1412ae869: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t450;
    *(uint8_t*)0x7fff001fef2e = t451;
    *(uint8_t*)0x7fff001fef2d = t452;
    *(uint8_t*)0x7fff001fef2c = t453;
    *(uint8_t*)0x7fff001fef2b = t454;
    *(uint8_t*)0x7fff001fef2a = t455;
    *(uint8_t*)0x7fff001fef29 = t456;
    *(uint64_t*)0x7fff001fef28 = v7226;

    // 0x1412ae87b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t457;
    *(uint8_t*)0x7fff001fedbe = t458;
    *(uint8_t*)0x7fff001fedbd = t459;
    *(uint8_t*)0x7fff001fedbc = t460;
    *(uint8_t*)0x7fff001fedbb = t461;
    *(uint8_t*)0x7fff001fedba = t462;
    *(uint8_t*)0x7fff001fedb9 = t463;
    *(uint64_t*)0x7fff001fedb8 = v7247;

    // 0x1412ae935: mov qword ptr [r13 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7443;

    // 0x1412ae958: mov qword ptr [r13 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t464;
    *(uint8_t*)0x7fff001fef3e = t465;
    *(uint8_t*)0x7fff001fef3d = t466;
    *(uint8_t*)0x7fff001fef3c = t467;
    *(uint8_t*)0x7fff001fef3b = t468;
    *(uint8_t*)0x7fff001fef3a = t469;
    *(uint8_t*)0x7fff001fef39 = t470;
    *(uint64_t*)0x7fff001fef38 = v7487;

    // 0x1412ae99e: mov qword ptr [r13 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t471;
    *(uint8_t*)0x7fff001fef46 = t472;
    *(uint8_t*)0x7fff001fef45 = t473;
    *(uint8_t*)0x7fff001fef44 = t474;
    *(uint8_t*)0x7fff001fef43 = t475;
    *(uint8_t*)0x7fff001fef42 = t476;
    *(uint8_t*)0x7fff001fef41 = t477;
    *(uint64_t*)0x7fff001fef40 = v7569;

    // 0x1412ae9bd: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t478;
    *(uint8_t*)0x7fff001fef66 = t479;
    *(uint8_t*)0x7fff001fef65 = t480;
    *(uint8_t*)0x7fff001fef64 = t481;
    *(uint8_t*)0x7fff001fef63 = t482;
    *(uint8_t*)0x7fff001fef62 = t483;
    *(uint8_t*)0x7fff001fef61 = t484;
    *(uint64_t*)0x7fff001fef60 = v7604;

    // 0x1412ae9fd: mov qword ptr [r13 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t485;
    *(uint8_t*)0x7fff001fef9e = t486;
    *(uint8_t*)0x7fff001fef9d = t487;
    *(uint8_t*)0x7fff001fef9c = t488;
    *(uint8_t*)0x7fff001fef9b = t489;
    *(uint8_t*)0x7fff001fef9a = t490;
    *(uint8_t*)0x7fff001fef99 = t491;
    *(uint64_t*)0x7fff001fef98 = v7673;

    // 0x1412aeaa8: mov qword ptr [r13 + 0x160], rcx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7871;

    // 0x1412aeaaf: mov qword ptr [r13 + 0x168], rax
    *(uint64_t*)0x7fff001fefa8 = v7881;

    // 0x1412aeb30: and r8d, 0x149145b
    *(bytes<0>*)<sym> = t492;

    // 0x1412aeb37: cmp rsi, rbx
    *(bytes<0>*)<sym> = t493;

    // 0x1412aeb3a: adc edi, 0
    *(bytes<0>*)<sym> = t494;

    // 0x1412aeb40: cmp rsi, rax
    *(bytes<0>*)<sym> = t495;

    // 0x1412aeb43: sbb edi, r8d
    *(bytes<0>*)<sym> = t496;

    // 0x1412aeb49: add edi, 0xa48a2d
    *(bytes<0>*)<sym> = t497;

    // 0x1412aeb64: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t498;
    *(uint8_t*)0x7fff001fefb6 = t499;
    *(uint8_t*)0x7fff001fefb5 = t500;
    *(uint8_t*)0x7fff001fefb4 = t501;
    *(uint8_t*)0x7fff001fefb3 = t502;
    *(uint8_t*)0x7fff001fefb2 = t503;
    *(uint8_t*)0x7fff001fefb1 = t504;
    *(uint64_t*)0x7fff001fefb0 = v8142;

    // 0x1412aec0f: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t505;
    *(uint8_t*)0x7fff001fefde = t506;
    *(uint8_t*)0x7fff001fefdd = t507;
    *(uint8_t*)0x7fff001fefdc = t508;
    *(uint8_t*)0x7fff001fefdb = t509;
    *(uint8_t*)0x7fff001fefda = t510;
    *(uint8_t*)0x7fff001fefd9 = t511;
    *(uint64_t*)0x7fff001fefd8 = v8325;

    // 0x140403750: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x37;
    *(uint64_t*)0x7fff001fee38 = 0x140403755;

    // 0x14040375d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x37;
    *(uint64_t*)0x7fff001feff8 = 0x140403761;

    // 0x140025f90: push r14
    *(uint8_t*)0x7fff001feff7 = t512;
    *(uint8_t*)0x7fff001feff6 = t513;
    *(uint8_t*)0x7fff001feff5 = t514;
    *(uint8_t*)0x7fff001feff4 = t515;
    *(uint8_t*)0x7fff001feff3 = t516;
    *(uint8_t*)0x7fff001feff2 = t517;
    *(uint8_t*)0x7fff001feff1 = t518;
    *(uint64_t*)0x7fff001feff0 = v8586;

    // 0x140025f92: push rsi
    *(uint8_t*)0x7fff001fefef = t519;
    *(uint8_t*)0x7fff001fefee = t520;
    *(uint8_t*)0x7fff001fefed = t521;
    *(uint8_t*)0x7fff001fefec = t522;
    *(uint8_t*)0x7fff001fefeb = t523;
    *(uint8_t*)0x7fff001fefea = t524;
    *(uint8_t*)0x7fff001fefe9 = t525;
    *(uint64_t*)0x7fff001fefe8 = v8594;

    // 0x140025f93: push rdi
    *(uint8_t*)0x7fff001fefe7 = t526;
    *(uint8_t*)0x7fff001fefe6 = t527;
    *(uint8_t*)0x7fff001fefe5 = t528;
    *(uint8_t*)0x7fff001fefe4 = t529;
    *(uint8_t*)0x7fff001fefe3 = t530;
    *(uint8_t*)0x7fff001fefe2 = t531;
    *(uint8_t*)0x7fff001fefe1 = t532;
    *(uint64_t*)0x7fff001fefe0 = v8626;

    // 0x140025f94: push rbx
    *(uint8_t*)0x7fff001fefdf = t533;
    *(uint8_t*)0x7fff001fefde = t534;
    *(uint8_t*)0x7fff001fefdd = t535;
    *(uint8_t*)0x7fff001fefdc = t536;
    *(uint8_t*)0x7fff001fefdb = t537;
    *(uint8_t*)0x7fff001fefda = t538;
    *(uint8_t*)0x7fff001fefd9 = t539;
    *(uint64_t*)0x7fff001fefd8 = v8624;

    // 0x140025fd2: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff097 = t540;
    *(uint8_t*)0x7fff001ff096 = t541;
    *(uint8_t*)0x7fff001ff095 = t542;
    *(uint8_t*)0x7fff001ff094 = t543;
    *(uint8_t*)0x7fff001ff093 = t544;
    *(uint8_t*)0x7fff001ff092 = t545;
    *(uint8_t*)0x7fff001ff091 = t546;
    *(uint64_t*)0x7fff001ff090 = v8580;

    // 0x14002600d: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x14002600f;

    // 0x90460cb12896ba5d: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t547;
    *(uint8_t*)0x90460cb12896ba5d = t547;

    // 0x90460cb12896ba5f: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t548;
    *(uint8_t*)0x90460cb12896ba5d = t548;

    // 0x90460cb12896ba61: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t549;
    *(uint8_t*)0x90460cb12896ba5d = t549;

    // 0x90460cb12896ba63: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t550;
    *(uint8_t*)0x90460cb12896ba5d = t550;

    // 0x90460cb12896ba65: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t551;
    *(uint8_t*)0x90460cb12896ba5d = t551;

    // 0x90460cb12896ba67: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t552;
    *(uint8_t*)0x90460cb12896ba5d = t552;

    // 0x90460cb12896ba69: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t553;
    *(uint8_t*)0x90460cb12896ba5d = t553;

    // 0x90460cb12896ba6b: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t554;
    *(uint8_t*)0x90460cb12896ba5d = t554;

    // 0x90460cb12896ba6d: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t555;
    *(uint8_t*)0x90460cb12896ba5d = t555;

    // 0x90460cb12896ba6f: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t556;
    *(uint8_t*)0x90460cb12896ba5d = t556;

    // 0x90460cb12896ba71: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t557;
    *(uint8_t*)0x90460cb12896ba5d = t557;

    // 0x90460cb12896ba73: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t558;
    *(uint8_t*)0x90460cb12896ba5d = t558;

    // 0x90460cb12896ba75: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t559;
    *(uint8_t*)0x90460cb12896ba5d = t559;

    // 0x90460cb12896ba77: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t560;
    *(uint8_t*)0x90460cb12896ba5d = t560;

    // 0x90460cb12896ba79: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t561;
    *(uint8_t*)0x90460cb12896ba5d = t561;

    // 0x90460cb12896ba7b: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t562;
    *(uint8_t*)0x90460cb12896ba5d = t562;

    // 0x90460cb12896ba7d: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t563;
    *(uint8_t*)0x90460cb12896ba5d = t563;

    // 0x90460cb12896ba7f: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t564;
    *(uint8_t*)0x90460cb12896ba5d = t564;

    // 0x90460cb12896ba81: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t565;
    *(uint8_t*)0x90460cb12896ba5d = t565;

    // 0x90460cb12896ba83: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t566;
    *(uint8_t*)0x90460cb12896ba5d = t566;

    // 0x90460cb12896ba85: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t567;
    *(uint8_t*)0x90460cb12896ba5d = t567;

    // 0x90460cb12896ba87: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t568;
    *(uint8_t*)0x90460cb12896ba5d = t568;

    // 0x90460cb12896ba89: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t569;
    *(uint8_t*)0x90460cb12896ba5d = t569;

    // 0x90460cb12896ba8b: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t570;
    *(uint8_t*)0x90460cb12896ba5d = t570;

    // 0x90460cb12896ba8d: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t571;
    *(uint8_t*)0x90460cb12896ba5d = t571;

    // 0x90460cb12896ba8f: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t572;
    *(uint8_t*)0x90460cb12896ba5d = t572;

    // 0x90460cb12896ba91: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t573;
    *(uint8_t*)0x90460cb12896ba5d = t573;

    // 0x90460cb12896ba93: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t574;
    *(uint8_t*)0x90460cb12896ba5d = t574;

    // 0x90460cb12896ba95: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t575;
    *(uint8_t*)0x90460cb12896ba5d = t575;

    // 0x90460cb12896ba97: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t576;
    *(uint8_t*)0x90460cb12896ba5d = t576;

    // 0x90460cb12896ba99: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t577;
    *(uint8_t*)0x90460cb12896ba5d = t577;

    // 0x90460cb12896ba9b: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t578;
    *(uint8_t*)0x90460cb12896ba5d = t578;

    // 0x90460cb12896ba9d: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t579;
    *(uint8_t*)0x90460cb12896ba5d = t579;

    // 0x90460cb12896ba9f: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t580;
    *(uint8_t*)0x90460cb12896ba5d = t580;

    // 0x90460cb12896baa1: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t581;
    *(uint8_t*)0x90460cb12896ba5d = t581;

    // 0x90460cb12896baa3: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t582;
    *(uint8_t*)0x90460cb12896ba5d = t582;

    // 0x90460cb12896baa5: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t583;
    *(uint8_t*)0x90460cb12896ba5d = t583;

    // 0x90460cb12896baa7: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t584;
    *(uint8_t*)0x90460cb12896ba5d = t584;

    // 0x90460cb12896baa9: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t585;
    *(uint8_t*)0x90460cb12896ba5d = t585;

    // 0x90460cb12896baab: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t586;
    *(uint8_t*)0x90460cb12896ba5d = t586;

    // 0x90460cb12896baad: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t587;
    *(uint8_t*)0x90460cb12896ba5d = t587;

    // 0x90460cb12896baaf: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t588;
    *(uint8_t*)0x90460cb12896ba5d = t588;

    // 0x90460cb12896bab1: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t589;
    *(uint8_t*)0x90460cb12896ba5d = t589;
```
