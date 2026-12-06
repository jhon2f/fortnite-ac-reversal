# Devirtualized pseudocode — chain driver_1403ade5b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ade5b` |
| seed | `0x7762d2b0f6bd2c7e` |
| insns_emulated | `3650` |
| expected_insns | `1128` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xacb141101a6bcc8e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1107 |
| raw mem_writes | 6107 |
| stmts after lifting | 2504 |
| constant-only writes before fold | 1414 |
| constant-only writes after fold  | 1414 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 735 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.71 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001ff0d0
   rdx = 0xb8bf5c6d055c350d
   r12 = 0x0
   r13 = 0x7fff001ff0d0
   rsp = 0x7fff001fef88
   rip = 0xacb141101a6bcc90
```

## CSE common sub-expressions

```
    t1 = (v3507 - v3520)
    t2 = (v3530 + v3522)
    t3 = (v3624 ^ v3622)
    t4 = (v3628 * v3622)
    t5 = (v3639 >> 0x3c)
    t6 = (v3648 >> 0x20)
    t7 = (v3650 >> (zext<64>(extract<7:0>(v3641)) & 0x3f))
    t8 = (v3657 ^ v3635)
    t9 = (v3673 ^ v3671)
   t10 = (v3675 * v3671)
   t11 = (v3686 >> 0x3c)
   t12 = (v3695 >> 0x20)
   t13 = (v3697 >> (zext<64>(extract<7:0>(v3688)) & 0x3f))
   t14 = (v3664 * v3622)
   t15 = (v3704 ^ v3682)
   t16 = (v3715 * v3671)
   t17 = (v3728 ^ v3726)
   t18 = (v3730 * v3726)
   t19 = (v3741 >> 0x3c)
   t20 = (v3750 >> 0x20)
   t21 = (v3752 >> (zext<64>(extract<7:0>(v3743)) & 0x3f))
   t22 = (v3759 ^ v3737)
   t23 = (v3766 * v3726)
   t24 = (v3722 ^ v3711)
   t25 = (v3825 + v3807)
   t26 = (v3773 ^ v3711)
   t27 = (v3842 ^ v3835)
   t28 = concat(0x0, ((v3856 == 0) ? 0x1 : 0x0))
   t29 = (v3626 ^ v3871)
   t30 = (v3886 * v3871)
   t31 = (v3897 >> 0x3c)
   t32 = (v3906 >> 0x20)
   t33 = (v3908 >> (zext<64>(extract<7:0>(v3899)) & 0x3f))
   t34 = (v3915 ^ v3893)
   t35 = (v3922 * v3871)
   t36 = (v3929 ^ v3711)
   t37 = (v3940 ^ v3933)
   t38 = concat(0x0, ((v3954 == 0) ? 0x1 : 0x0))
   t39 = (v3949 | v3851)
   t40 = concat(0x0, ((v3981 == 1) ? 0x1 : 0x0))
   t41 = (v3987 ^ v3985)
   t42 = (v3989 * v3985)
   t43 = (v4000 >> 0x3c)
   t44 = (v4009 >> 0x20)
   t45 = (v4011 >> (zext<64>(extract<7:0>(v4002)) & 0x3f))
   t46 = (v4018 ^ v3996)
   t47 = (v4025 * v3985)
   t48 = (v4032 ^ v3711)
   t49 = concat(0x0, ((v4058 == 0) ? 0x1 : 0x0))
   t50 = concat(0x0, ((v4058 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v4243)
   t52 = (v3827 * v4251)
   t53 = (v4477 - v4453)
   t54 = (v4487 + v4453)
   t55 = (v4696 - v4688)
   t56 = (v4706 + v4698)
   t57 = (v4867 - v4720)
   t58 = (v5134 - v4720)
   t59 = (v5192 + v5144)
   t60 = (v5323 - v5315)
   t61 = (v5616 - v4720)
   t62 = (v5650 + v5642)
   t63 = (v5315 + v4060)
   t64 = (v5676 + v5668)
   t65 = (v5785 * v5787)
   t66 = -(v5793)
   t67 = (v5789 + v5813)
   t68 = (v5777 - v5817)
   t69 = (v5793 + v5813)
   t70 = (v5843 - v5841)
   t71 = (v5885 - v5793)
   t72 = (v5887 + v5897)
   t73 = (v5904 - v5813)
   t74 = (v5956 + v5948)
   t75 = (v6011 - v6009)
   t76 = (v6021 * v6013)
   t77 = (v6076 - v6023)
   t78 = (v6023 + v6009)
   t79 = (v6023 + v6092)
   t80 = (v6013 - v6098)
   t81 = (v6096 + v6092)
   t82 = (v6502 - v6096)
   t83 = (v6525 - v6092)
   t84 = (v6533 + v6549)
   t85 = zext<?>(v6717)
   t86 = zext<?>(v6725)
   t87 = zext<?>(v6749)
   t88 = (v6782 >> 0x1e)
   t89 = zext<?>(v6793)
   t90 = zext<?>(v6796)
   t91 = concat(0x0, (((~(v6813) & ~(v6817)) == 1) ? 0x1 : 0x0))
   t92 = concat(0x0, (((~(v6830) & ~(v6834)) == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v6855)
   t94 = zext<?>(v6866)
   t95 = zext<?>(v6874)
   t96 = zext<?>(v6883)
   t97 = zext<?>(v6892)
   t98 = (v6884 << 0x1e)
   t99 = (v6784 >> 0x3c)
  t100 = concat(0x0, extract<7:0>(v6923))
  t101 = concat(0x0, (((~(v6941) & ~(v6945)) == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v6949)
  t103 = concat(extract<63:8>(v6950), ((v6963 == 1) ? 0x1 : 0x0))
  t104 = concat(0x0, ((((~(v6813) & ~(v6817)) == 1) ? 0x1 : 0x0) & ((v6963 == 1) ? 0x1 : 0x0)))
  t105 = concat(0x0, (((((~(v6813) & ~(v6817)) == 1) ? 0x1 : 0x0) & ((v6963 == 1) ? 0x1 : 0x0)) | (((~(v6941) & ~(v6945)) == 1) ? 0x1 : 0x0)))
  t106 = concat(0x7fff001ff0, (((~(v6983) & ~(v6987)) == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v7041)
  t108 = zext<?>(v7050)
  t109 = concat(extract<63:8>(v7051), ((v7064 == 1) ? 0x1 : 0x0))
  t110 = concat(0x0, (extract<7:0>(v6923) + (((((~(v6813) & ~(v6817)) == 1) ? 0x1 : 0x0) & ((v6963 == 1) ? 0x1 : 0x0)) | (((~(v6941) & ~(v6945)) == 1) ? 0x1 : 0x0))))
  t111 = concat(0x0, ((((~(v6830) & ~(v6834)) == 1) ? 0x1 : 0x0) & ((v7064 == 1) ? 0x1 : 0x0)))
  t112 = concat(0x0, (((((~(v6830) & ~(v6834)) == 1) ? 0x1 : 0x0) & ((v7064 == 1) ? 0x1 : 0x0)) | (((~(v6983) & ~(v6987)) == 1) ? 0x1 : 0x0)))
  t113 = concat(0x0, ((((((~(v6830) & ~(v6834)) == 1) ? 0x1 : 0x0) & ((v7064 == 1) ? 0x1 : 0x0)) | (((~(v6983) & ~(v6987)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6923)))
  t114 = concat(0x0, ((extract<7:0>(v6923) + (((((~(v6813) & ~(v6817)) == 1) ? 0x1 : 0x0) & ((v6963 == 1) ? 0x1 : 0x0)) | (((~(v6941) & ~(v6945)) == 1) ? 0x1 : 0x0))) - ((((((~(v6830) & ~(v6834)) == 1) ? 0x1 : 0x0) & ((v7064 == 1) ? 0x1 : 0x0)) | (((~(v6983) & ~(v6987)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6923))))
  t115 = (v7114 & v6907)
  t116 = zext<?>(v7124)
  t117 = (v7125 << 0x3c)
  t118 = (v7116 | v7127)
  t119 = (v7141 * v7143)
  t120 = (v7145 - v7134)
  t121 = (v7149 * v7157)
  t122 = (v7159 + v7134)
  t123 = -(v7163)
  t124 = (v7143 - v7163)
  t125 = (v7163 + v7183)
  t126 = (v7187 - v7183)
  t127 = (v7245 | v4226)
  t128 = (v7277 | v7181)
  t129 = (v7279 | v7247)
  t130 = (v7538 | v7529)
  t131 = (v7558 * v7512)
  t132 = (v7623 | v7275)
  t133 = (v7625 | v7529)
  t134 = (v7657 * v7655)
  t135 = (v7663 + v7659)
  t136 = (v7665 * v3507)
  t137 = (v7921 * v7536)
  t138 = (v7506 - v7929)
  t139 = (v7923 + v7947)
  t140 = (v7913 - v7951)
  t141 = (v7973 & v7975)
  t142 = (v7977 + v7977)
  t143 = (v7975 + v7992)
  t144 = (v7994 - v7984)
  t145 = (v7929 + v7947)
  t146 = (v7996 & v8016)
  t147 = (v8025 >> 0x27)
  t148 = (v7975 >> 0x26)
  t149 = zext<?>(v8041)
  t150 = zext<?>(v8057)
  t151 = (v7998 & v8016)
  t152 = zext<?>(v8081)
  t153 = (v8066 - v7929)
  t154 = zext<?>(v8098)
  t155 = (v8099 << 0x27)
  t156 = (v8090 + v8107)
  t157 = (v8114 - v7947)
  t158 = (v8163 - v8161)
  t159 = (v8173 + v8165)
  t160 = (v8197 - v8189)
  t161 = (v8213 - v8189)
  t162 = (v8233 + v8231)
  t163 = (v8249 - v8189)
  t164 = (v8277 + v8275)
  t165 = (v8189 + v4060)
  t166 = (v8315 + v8307)
  t167 = (v8344 * v7927)
  t168 = (v8350 * v7927)
  t169 = (v8356 + v8352)
  t170 = (v8352 - v8366)
  t171 = (v8370 + v8378)
  t172 = (v8394 + v8386)
  t173 = (v8416 + v8408)
  t174 = (v8438 + v8430)
  t175 = (v8452 + v8378)
  t176 = (v8346 + v2851)
  t177 = (v8472 + v8366)
  t178 = (v8528 + v8520)
  t179 = (v8530 + v5726)
  t180 = (v8604 << 0x2)
  t181 = (v8760 | v8574)
  t182 = (v8776 * v8774)
  t183 = (v8782 >> 0x20)
  t184 = (v8791 >> 0x3c)
  t185 = (v8784 >> (zext<64>(extract<7:0>(v8793)) & 0x3f))
  t186 = (v8800 ^ v8778)
  t187 = (v8807 * v8774)
  t188 = (v8814 ^ v8767)
  t189 = zext<?>(v8827)
  t190 = zext<?>(v8842)
  t191 = zext<?>(v8854)
  t192 = zext<?>(v8869)
  t193 = zext<?>(v8913)
  t194 = (v8929 * v8818)
  t195 = (v8767 ^ v8935)
  t196 = (v8937 ^ v8931)
  t197 = (v8951 * v8818)
  t198 = (v8957 - v8953)
  t199 = extract<63:56>(v2048)
  t200 = extract<55:48>(v2048)
  t201 = extract<47:40>(v2048)
  t202 = extract<39:32>(v2048)
  t203 = extract<31:24>(v2048)
  t204 = extract<23:16>(v2048)
  t205 = extract<15:8>(v2048)
  t206 = extract<63:56>(v2050)
  t207 = extract<55:48>(v2050)
  t208 = extract<47:40>(v2050)
  t209 = extract<39:32>(v2050)
  t210 = extract<31:24>(v2050)
  t211 = extract<23:16>(v2050)
  t212 = extract<15:8>(v2050)
  t213 = extract<63:56>(v2054)
  t214 = extract<55:48>(v2054)
  t215 = extract<47:40>(v2054)
  t216 = extract<39:32>(v2054)
  t217 = extract<31:24>(v2054)
  t218 = extract<23:16>(v2054)
  t219 = extract<15:8>(v2054)
  t220 = extract<63:56>(v2058)
  t221 = extract<55:48>(v2058)
  t222 = extract<47:40>(v2058)
  t223 = extract<39:32>(v2058)
  t224 = extract<31:24>(v2058)
  t225 = extract<23:16>(v2058)
  t226 = extract<15:8>(v2058)
  t227 = extract<63:56>(v2056)
  t228 = extract<55:48>(v2056)
  t229 = extract<47:40>(v2056)
  t230 = extract<39:32>(v2056)
  t231 = extract<31:24>(v2056)
  t232 = extract<23:16>(v2056)
  t233 = extract<15:8>(v2056)
  t234 = extract<63:56>(v2051)
  t235 = extract<55:48>(v2051)
  t236 = extract<47:40>(v2051)
  t237 = extract<39:32>(v2051)
  t238 = extract<31:24>(v2051)
  t239 = extract<23:16>(v2051)
  t240 = extract<15:8>(v2051)
  t241 = extract<63:56>(v2053)
  t242 = extract<55:48>(v2053)
  t243 = extract<47:40>(v2053)
  t244 = extract<39:32>(v2053)
  t245 = extract<31:24>(v2053)
  t246 = extract<23:16>(v2053)
  t247 = extract<15:8>(v2053)
  t248 = extract<63:56>(v2055)
  t249 = extract<55:48>(v2055)
  t250 = extract<47:40>(v2055)
  t251 = extract<39:32>(v2055)
  t252 = extract<31:24>(v2055)
  t253 = extract<23:16>(v2055)
  t254 = extract<15:8>(v2055)
  t255 = extract<63:56>(v2057)
  t256 = extract<55:48>(v2057)
  t257 = extract<47:40>(v2057)
  t258 = extract<39:32>(v2057)
  t259 = extract<31:24>(v2057)
  t260 = extract<23:16>(v2057)
  t261 = extract<15:8>(v2057)
  t262 = extract<63:56>(v2403)
  t263 = extract<55:48>(v2403)
  t264 = extract<47:40>(v2403)
  t265 = extract<39:32>(v2403)
  t266 = extract<31:24>(v2403)
  t267 = extract<23:16>(v2403)
  t268 = extract<15:8>(v2403)
  t269 = extract<63:56>(v2059)
  t270 = extract<55:48>(v2059)
  t271 = extract<47:40>(v2059)
  t272 = extract<39:32>(v2059)
  t273 = extract<31:24>(v2059)
  t274 = extract<23:16>(v2059)
  t275 = extract<15:8>(v2059)
  t276 = extract<63:56>(v2049)
  t277 = extract<55:48>(v2049)
  t278 = extract<47:40>(v2049)
  t279 = extract<39:32>(v2049)
  t280 = extract<31:24>(v2049)
  t281 = extract<23:16>(v2049)
  t282 = extract<15:8>(v2049)
  t283 = extract<63:56>(v3507)
  t284 = extract<55:48>(v3507)
  t285 = extract<47:40>(v3507)
  t286 = extract<39:32>(v3507)
  t287 = extract<31:24>(v3507)
  t288 = extract<23:16>(v3507)
  t289 = extract<15:8>(v3507)
  t290 = extract<63:56>(v3807)
  t291 = extract<55:48>(v3807)
  t292 = extract<47:40>(v3807)
  t293 = extract<39:32>(v3807)
  t294 = extract<31:24>(v3807)
  t295 = extract<23:16>(v3807)
  t296 = extract<15:8>(v3807)
  t297 = extract<63:56>(v3626)
  t298 = extract<55:48>(v3626)
  t299 = extract<47:40>(v3626)
  t300 = extract<39:32>(v3626)
  t301 = extract<31:24>(v3626)
  t302 = extract<23:16>(v3626)
  t303 = extract<15:8>(v3626)
  t304 = (v4036 - v4043)
  t305 = extract<63:56>(v4073)
  t306 = extract<55:48>(v4073)
  t307 = extract<47:40>(v4073)
  t308 = extract<39:32>(v4073)
  t309 = extract<31:24>(v4073)
  t310 = extract<23:16>(v4073)
  t311 = extract<15:8>(v4073)
  t312 = extract<63:56>(v4086)
  t313 = extract<55:48>(v4086)
  t314 = extract<47:40>(v4086)
  t315 = extract<39:32>(v4086)
  t316 = extract<31:24>(v4086)
  t317 = extract<23:16>(v4086)
  t318 = extract<15:8>(v4086)
  t319 = extract<63:56>(v4101)
  t320 = extract<55:48>(v4101)
  t321 = extract<47:40>(v4101)
  t322 = extract<39:32>(v4101)
  t323 = extract<31:24>(v4101)
  t324 = extract<23:16>(v4101)
  t325 = extract<15:8>(v4101)
  t326 = extract<63:56>(v4114)
  t327 = extract<55:48>(v4114)
  t328 = extract<47:40>(v4114)
  t329 = extract<39:32>(v4114)
  t330 = extract<31:24>(v4114)
  t331 = extract<23:16>(v4114)
  t332 = extract<15:8>(v4114)
  t333 = extract<63:56>(v4127)
  t334 = extract<55:48>(v4127)
  t335 = extract<47:40>(v4127)
  t336 = extract<39:32>(v4127)
  t337 = extract<31:24>(v4127)
  t338 = extract<23:16>(v4127)
  t339 = extract<15:8>(v4127)
  t340 = extract<63:56>(v4140)
  t341 = extract<55:48>(v4140)
  t342 = extract<47:40>(v4140)
  t343 = extract<39:32>(v4140)
  t344 = extract<31:24>(v4140)
  t345 = extract<23:16>(v4140)
  t346 = extract<15:8>(v4140)
  t347 = extract<63:56>(v4179)
  t348 = extract<55:48>(v4179)
  t349 = extract<47:40>(v4179)
  t350 = extract<39:32>(v4179)
  t351 = extract<31:24>(v4179)
  t352 = extract<23:16>(v4179)
  t353 = extract<15:8>(v4179)
  t354 = (extract<31:0>(v4241) & extract<31:0>(v3983))
  t355 = extract<63:56>(v4244)
  t356 = extract<55:48>(v4244)
  t357 = extract<47:40>(v4244)
  t358 = extract<39:32>(v4244)
  t359 = extract<31:24>(v4243)
  t360 = extract<23:16>(v4243)
  t361 = extract<15:8>(v4243)
  t362 = extract<63:56>(v5726)
  t363 = extract<55:48>(v5726)
  t364 = extract<47:40>(v5726)
  t365 = extract<39:32>(v5726)
  t366 = extract<31:24>(v5726)
  t367 = extract<23:16>(v5726)
  t368 = extract<15:8>(v5726)
  t369 = extract<63:56>(v5990)
  t370 = extract<55:48>(v5990)
  t371 = extract<47:40>(v5990)
  t372 = extract<39:32>(v5990)
  t373 = extract<31:24>(v5990)
  t374 = extract<23:16>(v5990)
  t375 = extract<15:8>(v5990)
  t376 = extract<31:0>(v6715)
  t377 = (v6725 & 0x3fffffff)
  t378 = extract<31:0>(v6786)
  t379 = -(v6749)
  t380 = (v6793 + extract<31:0>(v6819))
  t381 = (v6855 & 0x3fffffff)
  t382 = (v6855 - v6796)
  t383 = (v6874 - extract<31:0>(v6836))
  t384 = (0x3fffffff & v6883)
  t385 = -(v6866)
  t386 = (extract<31:0>(v6786) + extract<31:0>(v6819))
  t387 = (v6949 & 0x3fffffff)
  t388 = (v6892 - v6866)
  t389 = extract<63:56>(v6989)
  t390 = extract<55:48>(v6989)
  t391 = extract<47:40>(v6989)
  t392 = extract<39:32>(v6989)
  t393 = extract<31:24>(v6989)
  t394 = extract<23:16>(v6989)
  t395 = extract<15:8>(v6989)
  t396 = extract<63:56>(v7004)
  t397 = extract<55:48>(v7004)
  t398 = extract<47:40>(v7004)
  t399 = extract<39:32>(v7004)
  t400 = extract<31:24>(v7004)
  t401 = extract<23:16>(v7004)
  t402 = extract<15:8>(v7004)
  t403 = extract<63:56>(v6578)
  t404 = extract<55:48>(v6578)
  t405 = extract<47:40>(v6578)
  t406 = extract<39:32>(v6578)
  t407 = extract<31:24>(v6578)
  t408 = extract<23:16>(v6578)
  t409 = extract<15:8>(v6578)
  t410 = (v6796 + extract<31:0>(v6836))
  t411 = -(v7041)
  t412 = (v7050 & 0x3fffffff)
  t413 = ((extract<7:0>(v6923) + (((((~(v6813) & ~(v6817)) == 1) ? 0x1 : 0x0) & ((v6963 == 1) ? 0x1 : 0x0)) | (((~(v6941) & ~(v6945)) == 1) ? 0x1 : 0x0))) - ((((((~(v6830) & ~(v6834)) == 1) ? 0x1 : 0x0) & ((v7064 == 1) ? 0x1 : 0x0)) | (((~(v6983) & ~(v6987)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6923)))
  t414 = zext<?>(v7123)
  t415 = extract<63:56>(v7226)
  t416 = extract<55:48>(v7226)
  t417 = extract<47:40>(v7226)
  t418 = extract<39:32>(v7226)
  t419 = extract<31:24>(v7226)
  t420 = extract<23:16>(v7226)
  t421 = extract<15:8>(v7226)
  t422 = extract<63:56>(v7247)
  t423 = extract<55:48>(v7247)
  t424 = extract<47:40>(v7247)
  t425 = extract<39:32>(v7247)
  t426 = extract<31:24>(v7247)
  t427 = extract<23:16>(v7247)
  t428 = extract<15:8>(v7247)
  t429 = extract<63:56>(v7569)
  t430 = extract<55:48>(v7569)
  t431 = extract<47:40>(v7569)
  t432 = extract<39:32>(v7569)
  t433 = extract<31:24>(v7569)
  t434 = extract<23:16>(v7569)
  t435 = extract<15:8>(v7569)
  t436 = extract<63:56>(v7673)
  t437 = extract<55:48>(v7673)
  t438 = extract<47:40>(v7673)
  t439 = extract<39:32>(v7673)
  t440 = extract<31:24>(v7673)
  t441 = extract<23:16>(v7673)
  t442 = extract<15:8>(v7673)
  t443 = (extract<31:0>(v8034) & 0x149145b)
  t444 = (v8018 - v7992)
  t445 = (extract<31:0>(v8027) + zext<?>(v8051))
  t446 = (v8018 - v8066)
  t447 = (v8057 - (v8041 + zext<?>(v8075)))
  t448 = (v8081 + 0xa48a2d)
  t449 = extract<63:56>(v8142)
  t450 = extract<55:48>(v8142)
  t451 = extract<47:40>(v8142)
  t452 = extract<39:32>(v8142)
  t453 = extract<31:24>(v8142)
  t454 = extract<23:16>(v8142)
  t455 = extract<15:8>(v8142)
  t456 = extract<63:56>(v8325)
  t457 = extract<55:48>(v8325)
  t458 = extract<47:40>(v8325)
  t459 = extract<39:32>(v8325)
  t460 = extract<31:24>(v8325)
  t461 = extract<23:16>(v8325)
  t462 = extract<15:8>(v8325)
  t463 = extract<63:56>(v8610)
  t464 = extract<55:48>(v8610)
  t465 = extract<47:40>(v8610)
  t466 = extract<39:32>(v8610)
  t467 = extract<31:24>(v8610)
  t468 = extract<23:16>(v8610)
  t469 = extract<15:8>(v8610)
  t470 = extract<63:56>(v8586)
  t471 = extract<55:48>(v8586)
  t472 = extract<47:40>(v8586)
  t473 = extract<39:32>(v8586)
  t474 = extract<31:24>(v8586)
  t475 = extract<23:16>(v8586)
  t476 = extract<15:8>(v8586)
  t477 = extract<63:56>(v8594)
  t478 = extract<55:48>(v8594)
  t479 = extract<47:40>(v8594)
  t480 = extract<39:32>(v8594)
  t481 = extract<31:24>(v8594)
  t482 = extract<23:16>(v8594)
  t483 = extract<15:8>(v8594)
  t484 = extract<63:56>(v8626)
  t485 = extract<55:48>(v8626)
  t486 = extract<47:40>(v8626)
  t487 = extract<39:32>(v8626)
  t488 = extract<31:24>(v8626)
  t489 = extract<23:16>(v8626)
  t490 = extract<15:8>(v8626)
  t491 = extract<63:56>(v8624)
  t492 = extract<55:48>(v8624)
  t493 = extract<47:40>(v8624)
  t494 = extract<39:32>(v8624)
  t495 = extract<31:24>(v8624)
  t496 = extract<23:16>(v8624)
  t497 = extract<15:8>(v8624)
  t498 = (extract<31:0>(v8818) * 0x3f7e)
  t499 = extract<15:0>(v8827)
  t500 = zext<?>(v8841)
  t501 = (v8842 - 0x9f12)
  t502 = (extract<31:0>(v8818) * 0xffffeb8d)
  t503 = extract<15:0>(v8854)
  t504 = zext<?>(v8868)
  t505 = (v8869 - 0xe37d)
  t506 = zext<?>(v8912)
  t507 = (v8913 - 0xe37d)
  t508 = extract<7:0>(v8953)
  t509 = (0x2 * extract<7:0>(v8953))
  t510 = (0x3 * extract<7:0>(v8953))
  t511 = (0x4 * extract<7:0>(v8953))
  t512 = (0x5 * extract<7:0>(v8953))
  t513 = (0x6 * extract<7:0>(v8953))
  t514 = (0x7 * extract<7:0>(v8953))
  t515 = (0x8 * extract<7:0>(v8953))
  t516 = (0x9 * extract<7:0>(v8953))
  t517 = (0xa * extract<7:0>(v8953))
  t518 = (0xb * extract<7:0>(v8953))
  t519 = (0xc * extract<7:0>(v8953))
  t520 = (0xd * extract<7:0>(v8953))
  t521 = (0xe * extract<7:0>(v8953))
  t522 = (0xf * extract<7:0>(v8953))
  t523 = (0x10 * extract<7:0>(v8953))
  t524 = (0x11 * extract<7:0>(v8953))
  t525 = (0x12 * extract<7:0>(v8953))
  t526 = (0x13 * extract<7:0>(v8953))
  t527 = (0x14 * extract<7:0>(v8953))
  t528 = (0x15 * extract<7:0>(v8953))
  t529 = (0x16 * extract<7:0>(v8953))
  t530 = (0x17 * extract<7:0>(v8953))
  t531 = (0x18 * extract<7:0>(v8953))
  t532 = (0x19 * extract<7:0>(v8953))
  t533 = (0x1a * extract<7:0>(v8953))
  t534 = (0x1b * extract<7:0>(v8953))
  t535 = (0x1c * extract<7:0>(v8953))
  t536 = (0x1d * extract<7:0>(v8953))
  t537 = (0x1e * extract<7:0>(v8953))
  t538 = (0x1f * extract<7:0>(v8953))
  t539 = (0x20 * extract<7:0>(v8953))
  t540 = (0x21 * extract<7:0>(v8953))
  t541 = (0x22 * extract<7:0>(v8953))
  t542 = (0x23 * extract<7:0>(v8953))
  t543 = (0x24 * extract<7:0>(v8953))
  t544 = (0x25 * extract<7:0>(v8953))
  t545 = (0x26 * extract<7:0>(v8953))
  t546 = (0x27 * extract<7:0>(v8953))
  t547 = (0x28 * extract<7:0>(v8953))
  t548 = (0x29 * extract<7:0>(v8953))
  t549 = (0x2a * extract<7:0>(v8953))
  t550 = (0x2b * extract<7:0>(v8953))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412d7a07: mov rax, qword ptr [r12]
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

    // 0x1412adb58: add r14, r10
    r14 = v3057;

    // 0x1412adb88: imul rdi, r12
    rdi = v3113;

    // 0x1412adbb0: add r15, r8
    r15 = v3174;

    // 0x1412adbe9: mov rax, r8
    rax = v3216;

    // 0x1412adbef: imul rdi, rcx
    rdi = v3228;

    // 0x1412adbf3: mov r10, qword ptr [rbp - 0x20]
    r10 = v2857;

    // 0x1412adc2b: imul r9, r12
    r9 = v3310;

    // 0x1412adc6a: sub rcx, rdi
    rcx = v3381;

    // 0x1412adc7d: add r9, rdi
    r9 = v3407;

    // 0x1412adc88: add r9, r8
    r9 = v3415;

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

    // 0x1412add00: sub rdi, r9
    rdi = v3549;

    // 0x1412add10: add r9, rcx
    r9 = v3520;

    // 0x1412add24: add rcx, r8
    rcx = v3589;

    // 0x1412add2e: mov rax, qword ptr [rsi + 0x88]
    rax = v2058;

    // 0x1412add3f: mov r9, rax
    r9 = v3620;

    // 0x1412add42: mov r11, rax
    r11 = v3620;

    // 0x1412add45: xor r9, rdi
    r9 = t3;

    // 0x1412add48: imul r9, rdi
    r9 = t4;

    // 0x1412add4c: mov rcx, r9
    rcx = v3635;

    // 0x1412add4f: shr rcx, 0x3c
    rcx = t5;

    // 0x1412add53: mov r8, r9
    r8 = v3635;

    // 0x1412add56: shr r8, 0x20
    r8 = t6;

    // 0x1412add5a: shr r8, cl
    r8 = t7;

    // 0x1412add5d: xor r8, r9
    r8 = t8;

    // 0x1412add6a: mov r10, rax
    r10 = v3620;

    // 0x1412add6d: xor r10, r9
    r10 = t9;

    // 0x1412add70: imul r10, r9
    r10 = t10;

    // 0x1412add74: mov rcx, r10
    rcx = v3682;

    // 0x1412add77: shr rcx, 0x3c
    rcx = t11;

    // 0x1412add7b: mov rax, r10
    rax = v3682;

    // 0x1412add7e: shr rax, 0x20
    rax = t12;

    // 0x1412add82: shr rax, cl
    rax = t13;

    // 0x1412add85: imul r8, rdi
    r8 = t14;

    // 0x1412add89: xor rax, r10
    rax = t15;

    // 0x1412add8c: imul rax, r9
    rax = t16;

    // 0x1412add9a: mov r9, r11
    r9 = v3626;

    // 0x1412add9d: xor r9, rdi
    r9 = t17;

    // 0x1412adda0: imul r9, rdi
    r9 = t18;

    // 0x1412adda4: mov rcx, r9
    rcx = v3737;

    // 0x1412adda7: shr rcx, 0x3c
    rcx = t19;

    // 0x1412addab: mov r10, r9
    r10 = v3737;

    // 0x1412addae: shr r10, 0x20
    r10 = t20;

    // 0x1412addb2: shr r10, cl
    r10 = t21;

    // 0x1412addb5: xor r10, r9
    r10 = t22;

    // 0x1412addb8: imul r10, rdi
    r10 = t23;

    // 0x1412addbc: mov rcx, qword ptr [rsi + 0xf0]
    rcx = v2406;

    // 0x1412adddc: xor rax, r8
    rax = t24;

    // 0x1412addf0: add rdi, rax
    rdi = t25;

    // 0x1412addf3: xor r10, r8
    r10 = t26;

    // 0x1412ade02: xor r9, r10
    r9 = t27;

    // 0x1412ade05: setne al
    rax = t28;

    // 0x1412ade19: mov rax, r11
    rax = v3626;

    // 0x1412ade23: xor r11, r10
    r11 = t29;

    // 0x1412ade26: imul r11, r10
    r11 = t30;

    // 0x1412ade2a: mov rcx, r11
    rcx = v3893;

    // 0x1412ade2d: shr rcx, 0x3c
    rcx = t31;

    // 0x1412ade31: mov rbx, r11
    rbx = v3893;

    // 0x1412ade34: shr rbx, 0x20
    rbx = t32;

    // 0x1412ade38: shr rbx, cl
    rbx = t33;

    // 0x1412ade3b: xor rbx, r11
    rbx = t34;

    // 0x1412ade3e: imul rbx, r10
    rbx = t35;

    // 0x1412ade42: xor rbx, r8
    rbx = t36;

    // 0x1412ade52: xor rcx, rbx
    rcx = t37;

    // 0x1412ade55: setne r10b
    r10 = t38;

    // 0x1412ade5f: or rcx, r9
    rcx = t39;

    // 0x1412ade62: sete bl
    rbx = t40;

    // 0x1412ade6f: mov r10, rax
    r10 = v3873;

    // 0x1412ade72: xor r10, r9
    r10 = t41;

    // 0x1412ade75: imul r10, r9
    r10 = t42;

    // 0x1412ade79: mov rcx, r10
    rcx = v3996;

    // 0x1412ade7c: shr rcx, 0x3c
    rcx = t43;

    // 0x1412ade80: mov r11, r10
    r11 = v3996;

    // 0x1412ade83: shr r11, 0x20
    r11 = t44;

    // 0x1412ade87: shr r11, cl
    r11 = t45;

    // 0x1412ade8a: xor r11, r10
    r11 = t46;

    // 0x1412ade8d: imul r11, r9
    r11 = t47;

    // 0x1412ade91: xor r11, r8
    r11 = t48;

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
    r9 = t49;

    // 0x1412adf69: sete al
    rax = t50;

    // 0x1412adf6c: and eax, ebx
    rax = t51;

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
    rdi = t52;

    // 0x1412ae03a: sub r9, rdi
    r9 = t53;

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
    r9 = t54;

    // 0x1412ae0db: mov rax, r14
    rax = v4670;

    // 0x1412ae0de: sub rax, r9
    rax = t55;

    // 0x1412ae0eb: add r15, rax
    r15 = t56;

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
    r12 = t57;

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
    rdi = t58;

    // 0x1412ae25d: sub rdi, r12
    rdi = v5136;

    // 0x1412ae26a: mov r11, r8
    r11 = v4099;

    // 0x1412ae274: mov rcx, r11
    rcx = v5163;

    // 0x1412ae27b: mov r10, r11
    r10 = v5163;

    // 0x1412ae28f: add rdx, rdi
    rdx = t59;

    // 0x1412ae2a3: mov r11, r8
    r11 = v4099;

    // 0x1412ae2ad: mov rcx, r11
    rcx = v5224;

    // 0x1412ae2b4: mov r9, r11
    r9 = v5224;

    // 0x1412ae2e3: add rdi, r15
    rdi = v4720;

    // 0x1412ae2f0: sub rbx, rdi
    rbx = t60;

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
    rcx = t61;

    // 0x1412ae3f0: sub rcx, r12
    rcx = v5618;

    // 0x1412ae3f3: sub rcx, rdx
    rcx = v5626;

    // 0x1412ae3f6: sub rcx, rbx
    rcx = v5634;

    // 0x1412ae403: add rax, rcx
    rax = t62;

    // 0x1412ae406: add rdi, qword ptr [rbp - 0xc0]
    rdi = t63;

    // 0x1412ae40d: add rdi, rbx
    rdi = v5660;

    // 0x1412ae41a: add rdx, rdi
    rdx = t64;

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
    rax = t65;

    // 0x1412ae46f: add rdx, rax
    rdx = v5789;

    // 0x1412ae472: mov rcx, rsi
    rcx = v5764;

    // 0x1412ae475: sub rcx, rdx
    rcx = t66;

    // 0x1412ae478: mov r12, qword ptr [rbp - 0x60]
    r12 = v4459;

    // 0x1412ae47c: imul rcx, r12
    rcx = v5803;

    // 0x1412ae480: add rax, rcx
    rax = t67;

    // 0x1412ae483: sub rdi, rax
    rdi = t68;

    // 0x1412ae486: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4641;

    // 0x1412ae48e: mov r8, rdi
    r8 = v5825;

    // 0x1412ae491: lea rax, [rdx + rcx]
    rax = t69;

    // 0x1412ae49f: sub rdi, rax
    rdi = t70;

    // 0x1412ae4a2: sub rdi, rsi
    rdi = v5845;

    // 0x1412ae4ae: add rax, r9
    rax = v5841;

    // 0x1412ae4b1: sub r8, r9
    r8 = v5839;

    // 0x1412ae4b4: mov r11, qword ptr [rbp - 0x20]
    r11 = v2857;

    // 0x1412ae4b8: mov r9, r11
    r9 = v5883;

    // 0x1412ae4bb: sub r9, rdx
    r9 = t71;

    // 0x1412ae4cb: add r9, r13
    r9 = t72;

    // 0x1412ae4ce: sub r9, rcx
    r9 = t73;

    // 0x1412ae4d1: sub r9, rsi
    r9 = v5912;

    // 0x1412ae4d4: sub r9, rdi
    r9 = v5920;

    // 0x1412ae4dc: add rax, r8
    rax = v5867;

    // 0x1412ae4df: sub r9, r8
    r9 = v5928;

    // 0x1412ae4ec: add rsi, r9
    rsi = t74;

    // 0x1412ae4ef: mov rcx, rbx
    rcx = v5713;

    // 0x1412ae4f2: or rcx, qword ptr [rbp - 0x70]
    rcx = v5333;

    // 0x1412ae4fe: add rsi, rax
    rsi = v5940;

    // 0x1412ae508: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5375;

    // 0x1412ae50c: mov r15, qword ptr [rbp - 0x30]
    r15 = v4086;

    // 0x1412ae510: sub r15, rcx
    r15 = t75;

    // 0x1412ae513: mov rax, r10
    rax = v5787;

    // 0x1412ae516: imul rax, r15
    rax = t76;

    // 0x1412ae548: sub rbx, rax
    rbx = t77;

    // 0x1412ae54b: imul rbx, r12
    rbx = v6084;

    // 0x1412ae54f: lea r14, [rax + rcx]
    r14 = t78;

    // 0x1412ae553: add rax, rbx
    rax = t79;

    // 0x1412ae556: sub r15, rax
    r15 = t80;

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

    // 0x1412ae612: lea rdi, [r14 + rbx]
    rdi = t81;

    // 0x1412ae616: add rdi, r15
    rdi = v6363;

    // 0x1412ae639: mov rcx, rdx
    rcx = v6382;

    // 0x1412ae682: sub r11, r14
    r11 = t82;

    // 0x1412ae685: sub r11, rbx
    r11 = t83;

    // 0x1412ae692: add r11, rcx
    r11 = t84;

    // 0x1412ae695: sub r11, r15
    r11 = v6556;

    // 0x1412ae698: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5968;

    // 0x1412ae6a0: add r11, rdi
    r11 = v6365;

    // 0x1412ae6a3: mov rax, qword ptr [rbp - 0x80]
    rax = v5375;

    // 0x1412ae6ab: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6029;

    // 0x1412ae6d6: or rax, qword ptr [rbp - 0x28]
    rax = v6321;

    // 0x1412ae6e2: sub r13, rcx
    r13 = v6616;

    // 0x1412ae6f2: add rcx, qword ptr [rbp - 0xd0]
    rcx = v6057;

    // 0x1412ae6fd: add rcx, rax
    rcx = v6691;

    // 0x1412ae700: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4209;

    // 0x1412ae706: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3507;

    // 0x1412ae70d: or edx, edi
    rdx = t85;

    // 0x1412ae70f: lea eax, [rsi + rdi]
    rax = t86;

    // 0x1412ae712: mov r15d, eax
    r15 = t86;

    // 0x1412ae722: and r15d, r9d
    r15 = t87;

    // 0x1412ae728: mov rdx, rsi
    rdx = v6711;

    // 0x1412ae735: mov r10, rdi
    r10 = v6715;

    // 0x1412ae738: mov rsi, rdi
    rsi = v6715;

    // 0x1412ae73b: shr r10, 0x1e
    r10 = t88;

    // 0x1412ae73f: lea r8d, [rdx + r10]
    r8 = t89;

    // 0x1412ae743: or edx, r10d
    rdx = t90;

    // 0x1412ae74b: seta dil
    rdi = t91;

    // 0x1412ae754: seta bl
    rbx = t92;

    // 0x1412ae761: mov r12, qword ptr [rbp - 0x118]
    r12 = v3438;

    // 0x1412ae768: mov r13, qword ptr [rbp - 0x110]
    r13 = v3601;

    // 0x1412ae773: add r8d, edi
    r8 = t93;

    // 0x1412ae776: mov r13d, r8d
    r13 = t93;

    // 0x1412ae779: and r13d, r9d
    r13 = t94;

    // 0x1412ae77c: sub r8d, edx
    r8 = t95;

    // 0x1412ae77f: sub r8d, ebx
    r8 = t96;

    // 0x1412ae782: and r9d, r8d
    r9 = t97;

    // 0x1412ae785: shl r8, 0x1e
    r8 = t98;

    // 0x1412ae789: or rax, r8
    rax = v6900;

    // 0x1412ae78c: mov r8, qword ptr [rbp - 0x48]
    r8 = v4209;

    // 0x1412ae794: shr rsi, 0x3c
    rsi = t99;

    // 0x1412ae79b: or r15b, sil
    r15 = t100;

    // 0x1412ae7a1: seta r14b
    r14 = t101;

    // 0x1412ae7a5: add r10d, edi
    r10 = t102;

    // 0x1412ae7af: sete r10b
    r10 = t103;

    // 0x1412ae7b3: and dil, r10b
    rdi = t104;

    // 0x1412ae7b6: or dil, r14b
    rdi = t105;

    // 0x1412ae7bc: mov r9, qword ptr [rbp - 0x38]
    r9 = v5726;

    // 0x1412ae7c0: mov r13, qword ptr [rbp - 0x98]
    r13 = v2673;

    // 0x1412ae7cb: mov r9, qword ptr [rbp - 0xe0]
    r9 = v5990;

    // 0x1412ae7de: seta cl
    rcx = t106;

    // 0x1412ae7e1: add edx, ebx
    rdx = t107;

    // 0x1412ae7e3: neg edx
    rdx = t108;

    // 0x1412ae7eb: sete dl
    rdx = t109;

    // 0x1412ae7ee: add r8b, sil
    r8 = t100;

    // 0x1412ae7f1: add r8b, dil
    r8 = t110;

    // 0x1412ae7f4: and bl, dl
    rbx = t111;

    // 0x1412ae7f6: or bl, cl
    rbx = t112;

    // 0x1412ae7f8: add bl, r15b
    rbx = t113;

    // 0x1412ae7fb: sub r8b, bl
    r8 = t114;

    // 0x1412ae808: and rcx, rax
    rcx = t115;

    // 0x1412ae80b: movzx eax, r8b
    rax = t116;

    // 0x1412ae80f: shl rax, 0x3c
    rax = t117;

    // 0x1412ae813: or rcx, rax
    rcx = t118;

    // 0x1412ae820: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4101;

    // 0x1412ae827: imul rax, rdx
    rax = t119;

    // 0x1412ae82b: sub rax, rcx
    rax = t120;

    // 0x1412ae82e: mov r11, qword ptr [rbp - 0x90]
    r11 = v4244;

    // 0x1412ae835: imul rax, r11
    rax = t121;

    // 0x1412ae839: add rax, rcx
    rax = t122;

    // 0x1412ae83c: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4386;

    // 0x1412ae843: sub rcx, rax
    rcx = t123;

    // 0x1412ae846: mov r10, qword ptr [rbp - 0x60]
    r10 = v4459;

    // 0x1412ae84a: imul rcx, r10
    rcx = v7173;

    // 0x1412ae84e: sub rdx, rax
    rdx = t124;

    // 0x1412ae851: add rax, rcx
    rax = t125;

    // 0x1412ae854: sub rdx, rcx
    rdx = t126;

    // 0x1412ae857: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6341;

    // 0x1412ae85b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5968;

    // 0x1412ae85f: or rcx, rsi
    rcx = v7213;

    // 0x1412ae866: add rdx, rax
    rdx = v7195;

    // 0x1412ae870: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3956;

    // 0x1412ae874: or rdx, qword ptr [rbp - 0x108]
    rdx = t127;

    // 0x1412ae88d: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3777;

    // 0x1412ae898: mov r12, qword ptr [rbp - 0x120]
    r12 = v3858;

    // 0x1412ae89f: mov rax, r12
    rax = v7275;

    // 0x1412ae8a2: or rax, r10
    rax = t128;

    // 0x1412ae8a5: or rax, rdx
    rax = t129;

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

    // 0x1412ae8ff: add rcx, rdi
    rcx = v7369;

    // 0x1412ae902: sub rax, rdi
    rax = v7345;

    // 0x1412ae90f: mov r8, rbx
    r8 = v7269;

    // 0x1412ae91a: add rdi, rax
    rdi = v7381;

    // 0x1412ae91d: add r8, rax
    r8 = v7381;

    // 0x1412ae925: add rcx, rdi
    rcx = v7417;

    // 0x1412ae928: sub r8, rdi
    r8 = v7409;

    // 0x1412ae92b: mov rdx, rsi
    rdx = v7213;

    // 0x1412ae932: add r8, rcx
    r8 = v7421;

    // 0x1412ae93c: mov rax, qword ptr [rbp - 0x128]
    rax = v4114;

    // 0x1412ae943: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4209;

    // 0x1412ae947: sub rax, rdi
    rax = v7462;

    // 0x1412ae94a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6651;

    // 0x1412ae94e: or rsi, rdx
    rsi = v7437;

    // 0x1412ae955: add rax, rdi
    rax = v7464;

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
    rcx = v7367;

    // 0x1412ae97a: or rcx, r10
    rcx = v7181;

    // 0x1412ae97d: mov rbx, r11
    rbx = v7157;

    // 0x1412ae980: mov rdx, r11
    rdx = v7157;

    // 0x1412ae983: or rdx, rcx
    rdx = t130;

    // 0x1412ae986: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5702;

    // 0x1412ae98d: or rdx, r8
    rdx = v7540;

    // 0x1412ae990: mov r15, qword ptr [rbp - 0x28]
    r15 = v6321;

    // 0x1412ae994: or rdx, r15
    rdx = v7549;

    // 0x1412ae997: imul rdx, rax
    rdx = t131;

    // 0x1412ae99b: add rdx, rdi
    rdx = v7565;

    // 0x1412ae9a5: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4386;

    // 0x1412ae9ac: mov rax, qword ptr [rbp - 0x140]
    rax = v4140;

    // 0x1412ae9b3: sub rax, r11
    rax = v7590;

    // 0x1412ae9ba: add rax, r11
    rax = v7588;

    // 0x1412ae9c4: mov rax, qword ptr [rbp - 0x78]
    rax = v7247;

    // 0x1412ae9c8: or rax, r12
    rax = t132;

    // 0x1412ae9cb: or rax, rcx
    rax = t133;

    // 0x1412ae9ce: or rax, r8
    rax = v7632;

    // 0x1412ae9d1: mov r12, r8
    r12 = v7547;

    // 0x1412ae9d4: or rax, r15
    rax = v7639;

    // 0x1412ae9d7: mov rcx, rax
    rcx = v7648;

    // 0x1412ae9e4: imul rax, rcx
    rax = t134;

    // 0x1412ae9f2: add rcx, rax
    rcx = t135;

    // 0x1412ae9f5: imul rcx, qword ptr [rbp - 0xb8]
    rcx = t136;

    // 0x1412aea11: mov rax, qword ptr [rbp - 0x150]
    rax = v4166;

    // 0x1412aea25: mov r8, qword ptr [rbp - 0x158]
    r8 = v4153;

    // 0x1412aea4b: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3245;

    // 0x1412aea52: or r14, rax
    r14 = v7748;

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
    rax = t137;

    // 0x1412aeac7: mov r14, rbx
    r14 = v7536;

    // 0x1412aeaca: add r11, rax
    r11 = v7923;

    // 0x1412aeacd: sub r9, r11
    r9 = t138;

    // 0x1412aead0: mov r15, qword ptr [rbp - 0x60]
    r15 = v4459;

    // 0x1412aead4: imul r9, r15
    r9 = v7937;

    // 0x1412aead8: add rax, r9
    rax = t139;

    // 0x1412aeadb: sub rcx, rax
    rcx = t140;

    // 0x1412aeae3: mov r10, rcx
    r10 = v7967;

    // 0x1412aeaf0: mov r8, qword ptr [rbp - 0x168]
    r8 = v3626;

    // 0x1412aeaf7: and rcx, r8
    rcx = t141;

    // 0x1412aeafa: add rcx, rcx
    rcx = t142;

    // 0x1412aeb07: lea rax, [r8 + rbx]
    rax = t143;

    // 0x1412aeb0b: mov rsi, rax
    rsi = v7994;

    // 0x1412aeb0e: sub rax, rcx
    rax = t144;

    // 0x1412aeb11: lea rcx, [r11 + r9]
    rcx = t145;

    // 0x1412aeb15: add rcx, r10
    rcx = v8006;

    // 0x1412aeb22: and rsi, rdx
    rsi = t146;

    // 0x1412aeb25: mov rdi, r8
    rdi = v7975;

    // 0x1412aeb28: shr rdi, 0x27
    rdi = t147;

    // 0x1412aeb2c: shr r8, 0x26
    r8 = t148;

    // 0x1412aeb30: and r8d, 0x149145b
    r8 = t149;

    // 0x1412aeb3a: adc edi, 0
    rdi = t150;

    // 0x1412aeb3d: and rax, rdx
    rax = t151;

    // 0x1412aeb43: sbb edi, r8d
    rdi = t152;

    // 0x1412aeb46: sub rax, r11
    rax = t153;

    // 0x1412aeb49: add edi, 0xa48a2d
    rdi = t154;

    // 0x1412aeb4f: shl rdi, 0x27
    rdi = t155;

    // 0x1412aeb53: add rax, rdi
    rax = t156;

    // 0x1412aeb56: sub rax, r9
    rax = t157;

    // 0x1412aeb59: sub rax, r10
    rax = v8122;

    // 0x1412aeb61: add rax, rcx
    rax = v8008;

    // 0x1412aeb6b: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3807;

    // 0x1412aeb72: mov rdx, qword ptr [rbp - 0x148]
    rdx = v4670;

    // 0x1412aeb79: sub rdx, rcx
    rdx = t158;

    // 0x1412aeb86: add rax, rdx
    rax = t159;

    // 0x1412aeb89: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4641;

    // 0x1412aeb91: add rax, rcx
    rax = v8161;

    // 0x1412aeb9e: sub rcx, rax
    rcx = t160;

    // 0x1412aeba1: mov r9, qword ptr [rbp - 0x40]
    r9 = v4877;

    // 0x1412aeba9: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5116;

    // 0x1412aebb0: sub rdx, rax
    rdx = t161;

    // 0x1412aebb3: sub rdx, rcx
    rdx = v8215;

    // 0x1412aebb6: mov rsi, rdx
    rsi = v8223;

    // 0x1412aebc3: add rdx, rsi
    rdx = t162;

    // 0x1412aebc6: mov r10, qword ptr [rbp - 0x50]
    r10 = v5282;

    // 0x1412aebce: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5598;

    // 0x1412aebd5: sub rsi, rax
    rsi = t163;

    // 0x1412aebd8: sub rsi, rcx
    rsi = v8251;

    // 0x1412aebdb: sub rsi, rdx
    rsi = v8259;

    // 0x1412aebde: mov r8, rsi
    r8 = v8267;

    // 0x1412aebeb: add rsi, r8
    rsi = t164;

    // 0x1412aebee: add rax, qword ptr [rbp - 0xc0]
    rax = t165;

    // 0x1412aebf5: add rax, rcx
    rax = v8287;

    // 0x1412aebfc: add rax, rdx
    rax = v8295;

    // 0x1412aec09: add rcx, rax
    rcx = t166;

    // 0x1412aec0c: add rcx, rsi
    rcx = v8317;

    // 0x1412aec20: imul rax, r14
    rax = t167;

    // 0x1412aec2e: imul rcx, r14
    rcx = t168;

    // 0x1412aec3c: add rdx, rcx
    rdx = t169;

    // 0x1412aec3f: imul rdx, r15
    rdx = v8358;

    // 0x1412aec43: sub rcx, rdx
    rcx = t170;

    // 0x1412aec50: lea rsi, [rcx + r8]
    rsi = t171;

    // 0x1412aec58: sub rcx, rsi
    rcx = v8370;

    // 0x1412aec65: add rdi, rcx
    rdi = t172;

    // 0x1412aec6c: sub rcx, rdi
    rcx = v8386;

    // 0x1412aec79: add r9, rcx
    r9 = t173;

    // 0x1412aec80: sub rcx, r9
    rcx = v8408;

    // 0x1412aec8d: add r10, rcx
    r10 = t174;

    // 0x1412aec95: sub rcx, r10
    rcx = v8430;

    // 0x1412aec98: add rcx, r8
    rcx = t175;

    // 0x1412aec9f: add rax, qword ptr [rbp - 0x178]
    rax = t176;

    // 0x1412aeca6: add rax, rdx
    rax = t177;

    // 0x1412aeca9: add rax, rsi
    rax = v8480;

    // 0x1412aecac: add rax, rdi
    rax = v8488;

    // 0x1412aecaf: add rax, r9
    rax = v8496;

    // 0x1412aecb2: add rax, r10
    rax = v8504;

    // 0x1412aecb5: add rax, rcx
    rax = v8512;

    // 0x1412aecc2: add rcx, rax
    rcx = t178;

    // 0x1412aecc5: add rcx, qword ptr [rbp - 0x38]
    rcx = t179;

    // 0x1412aecc9: mov r12, r13
    r12 = v6991;

    // 0x1412aecd3: pop rbp
    rbp = v2057;

    // 0x14049276a: mov rsp, r12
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

    // 0x140146684: mov rsi, r8
    rsi = v8580;

    // 0x140146687: mov rdi, rdx
    rdi = v8630;

    // 0x14014668a: shl r9, 2
    r9 = t180;

    // 0x14014668e: or r9, rcx
    r9 = t181;

    // 0x14014669b: mov rdx, r9
    rdx = v8767;

    // 0x14014669e: imul rdx, rax
    rdx = t182;

    // 0x1401466a2: mov r15, rdx
    r15 = v8778;

    // 0x1401466a5: shr r15, 0x20
    r15 = t183;

    // 0x1401466a9: mov rcx, rdx
    rcx = v8778;

    // 0x1401466ac: shr rcx, 0x3c
    rcx = t184;

    // 0x1401466b0: shr r15, cl
    r15 = t185;

    // 0x1401466b3: xor r15, rdx
    r15 = t186;

    // 0x1401466b6: imul r15, rax
    r15 = t187;

    // 0x1401466ba: xor r15, r9
    r15 = t188;

    // 0x1401466bd: movzx ebx, word ptr [rdi + 0x3e]
    rbx = 0x0;

    // 0x1401466c1: imul ebp, r15d, 0x3f7e
    rbp = t189;

    // 0x1401466c8: mov eax, ebp
    rax = t189;

    // 0x1401466ca: xor eax, ebx
    rax = t189;

    // 0x1401466cc: movzx eax, ax
    rax = t190;

    // 0x14014673f: imul ebp, r15d, 0xffffeb8d
    rbp = t191;

    // 0x140146746: mov eax, ebp
    rax = t191;

    // 0x140146748: xor eax, ebx
    rax = t191;

    // 0x14014674a: movzx eax, ax
    rax = t192;

    // 0x140146779: mov r12, rax
    r12 = v8881;

    // 0x14014677c: mov ecx, ebp
    rcx = t191;

    // 0x14014677e: xor ecx, eax
    rcx = t191;

    // 0x140146780: movzx eax, cx
    rax = t193;

    // 0x140146783: mov r13, rsi
    r13 = v8756;

    // 0x140146791: lea r14, [rbx + r12]
    r14 = 0x0;

    // 0x14014679f: imul rax, r15
    rax = t194;

    // 0x1401467ad: xor r9, rcx
    r9 = t195;

    // 0x1401467b0: xor r9, rax
    r9 = t196;

    // 0x1401467bd: imul rax, r15
    rax = t197;

    // 0x1401467c8: sub r10, rax
    r10 = t198;

    // 0x1401467cb: mov rcx, rsi
    rcx = v8756;

    // 0x1401467ce: mov rdx, r9
    rdx = v8944;

    // 0x1401467d1: mov r8, r14
    r8 = v8927;

    // 0x1401467d4: call r10
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t199;
    *(uint8_t*)0x7fff001fee4e = t200;
    *(uint8_t*)0x7fff001fee4d = t201;
    *(uint8_t*)0x7fff001fee4c = t202;
    *(uint8_t*)0x7fff001fee4b = t203;
    *(uint8_t*)0x7fff001fee4a = t204;
    *(uint8_t*)0x7fff001fee49 = t205;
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
    *(uint8_t*)0x7fff001fee77 = t206;
    *(uint8_t*)0x7fff001fee76 = t207;
    *(uint8_t*)0x7fff001fee75 = t208;
    *(uint8_t*)0x7fff001fee74 = t209;
    *(uint8_t*)0x7fff001fee73 = t210;
    *(uint8_t*)0x7fff001fee72 = t211;
    *(uint8_t*)0x7fff001fee71 = t212;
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
    *(uint8_t*)0x7fff001fee97 = t213;
    *(uint8_t*)0x7fff001fee96 = t214;
    *(uint8_t*)0x7fff001fee95 = t215;
    *(uint8_t*)0x7fff001fee94 = t216;
    *(uint8_t*)0x7fff001fee93 = t217;
    *(uint8_t*)0x7fff001fee92 = t218;
    *(uint8_t*)0x7fff001fee91 = t219;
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
    *(uint8_t*)0x7fff001feecf = t220;
    *(uint8_t*)0x7fff001feece = t221;
    *(uint8_t*)0x7fff001feecd = t222;
    *(uint8_t*)0x7fff001feecc = t223;
    *(uint8_t*)0x7fff001feecb = t224;
    *(uint8_t*)0x7fff001feeca = t225;
    *(uint8_t*)0x7fff001feec9 = t226;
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
    *(uint8_t*)0x7fff001fee27 = t227;
    *(uint8_t*)0x7fff001fee26 = t228;
    *(uint8_t*)0x7fff001fee25 = t229;
    *(uint8_t*)0x7fff001fee24 = t230;
    *(uint8_t*)0x7fff001fee23 = t231;
    *(uint8_t*)0x7fff001fee22 = t232;
    *(uint8_t*)0x7fff001fee21 = t233;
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
    *(uint8_t*)0x7fff001fef2f = t234;
    *(uint8_t*)0x7fff001fef2e = t235;
    *(uint8_t*)0x7fff001fef2d = t236;
    *(uint8_t*)0x7fff001fef2c = t237;
    *(uint8_t*)0x7fff001fef2b = t238;
    *(uint8_t*)0x7fff001fef2a = t239;
    *(uint8_t*)0x7fff001fef29 = t240;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t241;
    *(uint8_t*)0x7fff001fef3e = t242;
    *(uint8_t*)0x7fff001fef3d = t243;
    *(uint8_t*)0x7fff001fef3c = t244;
    *(uint8_t*)0x7fff001fef3b = t245;
    *(uint8_t*)0x7fff001fef3a = t246;
    *(uint8_t*)0x7fff001fef39 = t247;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t248;
    *(uint8_t*)0x7fff001fef46 = t249;
    *(uint8_t*)0x7fff001fef45 = t250;
    *(uint8_t*)0x7fff001fef44 = t251;
    *(uint8_t*)0x7fff001fef43 = t252;
    *(uint8_t*)0x7fff001fef42 = t253;
    *(uint8_t*)0x7fff001fef41 = t254;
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
    *(uint8_t*)0x7fff001fef67 = t255;
    *(uint8_t*)0x7fff001fef66 = t256;
    *(uint8_t*)0x7fff001fef65 = t257;
    *(uint8_t*)0x7fff001fef64 = t258;
    *(uint8_t*)0x7fff001fef63 = t259;
    *(uint8_t*)0x7fff001fef62 = t260;
    *(uint8_t*)0x7fff001fef61 = t261;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t262;
    *(uint8_t*)0x7fff001fef96 = t263;
    *(uint8_t*)0x7fff001fef95 = t264;
    *(uint8_t*)0x7fff001fef94 = t265;
    *(uint8_t*)0x7fff001fef93 = t266;
    *(uint8_t*)0x7fff001fef92 = t267;
    *(uint8_t*)0x7fff001fef91 = t268;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t269;
    *(uint8_t*)0x7fff001fef9e = t270;
    *(uint8_t*)0x7fff001fef9d = t271;
    *(uint8_t*)0x7fff001fef9c = t272;
    *(uint8_t*)0x7fff001fef9b = t273;
    *(uint8_t*)0x7fff001fef9a = t274;
    *(uint8_t*)0x7fff001fef99 = t275;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t276;
    *(uint8_t*)0x7fff001fefb6 = t277;
    *(uint8_t*)0x7fff001fefb5 = t278;
    *(uint8_t*)0x7fff001fefb4 = t279;
    *(uint8_t*)0x7fff001fefb3 = t280;
    *(uint8_t*)0x7fff001fefb2 = t281;
    *(uint8_t*)0x7fff001fefb1 = t282;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403ade72: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412d7a18: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412d7a29: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1412ada45: push rbp
    *(uint8_t*)0x7fff001fee37 = t255;
    *(uint8_t*)0x7fff001fee36 = t256;
    *(uint8_t*)0x7fff001fee35 = t257;
    *(uint8_t*)0x7fff001fee34 = t258;
    *(uint8_t*)0x7fff001fee33 = t259;
    *(uint8_t*)0x7fff001fee32 = t260;
    *(uint8_t*)0x7fff001fee31 = t261;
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
    *(bytes<0>*)<sym> = 0xe10da02b71c9e17;

    // 0x1412ada95: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe10da02b71c9e18;

    // 0x1412adad0: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2857;

    // 0x1412adb15: cmp r13, r9
    *(bytes<0>*)<sym> = 0xe8bb835396ca00fb;

    // 0x1412adb1b: mov byte ptr [rbp - 9], al
    *(uint8_t*)0x7fff001fee27 = 0x1;

    // 0x1412adb2b: cmp r13, r9
    *(bytes<0>*)<sym> = 0xe8bb835396ca00fc;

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
    *(bytes<0>*)<sym> = 0xaaf02e3f5d5f0140;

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
    *(uint8_t*)0x7fff001fed7f = t283;
    *(uint8_t*)0x7fff001fed7e = t284;
    *(uint8_t*)0x7fff001fed7d = t285;
    *(uint8_t*)0x7fff001fed7c = t286;
    *(uint8_t*)0x7fff001fed7b = t287;
    *(uint8_t*)0x7fff001fed7a = t288;
    *(uint8_t*)0x7fff001fed79 = t289;
    *(uint64_t*)0x7fff001fed78 = v3507;

    // 0x1412add27: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x14;
    *(uint8_t*)0x7fff001fed21 = 0x66;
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
    *(uint8_t*)0x7fff001fecc7 = t290;
    *(uint8_t*)0x7fff001fecc6 = t291;
    *(uint8_t*)0x7fff001fecc5 = t292;
    *(uint8_t*)0x7fff001fecc4 = t293;
    *(uint8_t*)0x7fff001fecc3 = t294;
    *(uint8_t*)0x7fff001fecc2 = t295;
    *(uint8_t*)0x7fff001fecc1 = t296;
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
    *(uint8_t*)0x7fff001feccf = t297;
    *(uint8_t*)0x7fff001fecce = t298;
    *(uint8_t*)0x7fff001feccd = t299;
    *(uint8_t*)0x7fff001feccc = t300;
    *(uint8_t*)0x7fff001feccb = t301;
    *(uint8_t*)0x7fff001fecca = t302;
    *(uint8_t*)0x7fff001fecc9 = t303;
    *(uint64_t*)0x7fff001fecc8 = v3626;

    // 0x1412ade59: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v3956;

    // 0x1412adea1: cmp r11, rcx
    *(bytes<0>*)<sym> = t304;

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
    *(uint8_t*)0x7fff001fee1f = t305;
    *(uint8_t*)0x7fff001fee1e = t306;
    *(uint8_t*)0x7fff001fee1d = t307;
    *(uint8_t*)0x7fff001fee1c = t308;
    *(uint8_t*)0x7fff001fee1b = t309;
    *(uint8_t*)0x7fff001fee1a = t310;
    *(uint8_t*)0x7fff001fee19 = t311;
    *(uint64_t*)0x7fff001fee18 = v4073;

    // 0x1412adeba: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t312;
    *(uint8_t*)0x7fff001fee06 = t313;
    *(uint8_t*)0x7fff001fee05 = t314;
    *(uint8_t*)0x7fff001fee04 = t315;
    *(uint8_t*)0x7fff001fee03 = t316;
    *(uint8_t*)0x7fff001fee02 = t317;
    *(uint8_t*)0x7fff001fee01 = t318;
    *(uint64_t*)0x7fff001fee00 = v4086;

    // 0x1412adec9: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t319;
    *(uint8_t*)0x7fff001fed3e = t320;
    *(uint8_t*)0x7fff001fed3d = t321;
    *(uint8_t*)0x7fff001fed3c = t322;
    *(uint8_t*)0x7fff001fed3b = t323;
    *(uint8_t*)0x7fff001fed3a = t324;
    *(uint8_t*)0x7fff001fed39 = t325;
    *(uint64_t*)0x7fff001fed38 = v4101;

    // 0x1412aded7: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t326;
    *(uint8_t*)0x7fff001fed0e = t327;
    *(uint8_t*)0x7fff001fed0d = t328;
    *(uint8_t*)0x7fff001fed0c = t329;
    *(uint8_t*)0x7fff001fed0b = t330;
    *(uint8_t*)0x7fff001fed0a = t331;
    *(uint8_t*)0x7fff001fed09 = t332;
    *(uint64_t*)0x7fff001fed08 = v4114;

    // 0x1412adee5: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t333;
    *(uint8_t*)0x7fff001fecfe = t334;
    *(uint8_t*)0x7fff001fecfd = t335;
    *(uint8_t*)0x7fff001fecfc = t336;
    *(uint8_t*)0x7fff001fecfb = t337;
    *(uint8_t*)0x7fff001fecfa = t338;
    *(uint8_t*)0x7fff001fecf9 = t339;
    *(uint64_t*)0x7fff001fecf8 = v4127;

    // 0x1412adef3: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t340;
    *(uint8_t*)0x7fff001fecf6 = t341;
    *(uint8_t*)0x7fff001fecf5 = t342;
    *(uint8_t*)0x7fff001fecf4 = t343;
    *(uint8_t*)0x7fff001fecf3 = t344;
    *(uint8_t*)0x7fff001fecf2 = t345;
    *(uint8_t*)0x7fff001fecf1 = t346;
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
    *(uint8_t*)0x7fff001fecd7 = t347;
    *(uint8_t*)0x7fff001fecd6 = t348;
    *(uint8_t*)0x7fff001fecd5 = t349;
    *(uint8_t*)0x7fff001fecd4 = t350;
    *(uint8_t*)0x7fff001fecd3 = t351;
    *(uint8_t*)0x7fff001fecd2 = t352;
    *(uint8_t*)0x7fff001fecd1 = t353;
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
    *(bytes<0>*)<sym> = t354;

    // 0x1412adf71: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t355;
    *(uint8_t*)0x7fff001feda6 = t356;
    *(uint8_t*)0x7fff001feda5 = t357;
    *(uint8_t*)0x7fff001feda4 = t358;
    *(uint8_t*)0x7fff001feda3 = t359;
    *(uint8_t*)0x7fff001feda2 = t360;
    *(uint8_t*)0x7fff001feda1 = t361;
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
    *(uint8_t*)0x7fff001fee2e = 0x4e;

    // 0x1412ae164: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x44;
    *(uint8_t*)0x7fff001fedae = 0x7b;
    *(uint8_t*)0x7fff001fedad = 0xc5;
    *(uint8_t*)0x7fff001fedac = 0x1d;
    *(uint8_t*)0x7fff001fedab = 0x9d;
    *(uint8_t*)0x7fff001fedaa = 0x39;
    *(uint8_t*)0x7fff001feda9 = 0x74;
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
    *(uint8_t*)0x7fff001fedff = t362;
    *(uint8_t*)0x7fff001fedfe = t363;
    *(uint8_t*)0x7fff001fedfd = t364;
    *(uint8_t*)0x7fff001fedfc = t365;
    *(uint8_t*)0x7fff001fedfb = t366;
    *(uint8_t*)0x7fff001fedfa = t367;
    *(uint8_t*)0x7fff001fedf9 = t368;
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
    *(uint8_t*)0x7fff001fed57 = t369;
    *(uint8_t*)0x7fff001fed56 = t370;
    *(uint8_t*)0x7fff001fed55 = t371;
    *(uint8_t*)0x7fff001fed54 = t372;
    *(uint8_t*)0x7fff001fed53 = t373;
    *(uint8_t*)0x7fff001fed52 = t374;
    *(uint8_t*)0x7fff001fed51 = t375;
    *(uint64_t*)0x7fff001fed50 = v5990;

    // 0x1412ae527: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x76;
    *(uint8_t*)0x7fff001fed5d = 0x3e;
    *(uint8_t*)0x7fff001fed5c = 0x12;
    *(uint8_t*)0x7fff001fed5b = 0xb;
    *(uint8_t*)0x7fff001fed5a = 0xbc;
    *(uint8_t*)0x7fff001fed59 = 0xfb;
    *(uint64_t*)0x7fff001fed58 = v6029;

    // 0x1412ae53e: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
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
    *(bytes<0>*)<sym> = t376;

    // 0x1412ae70f: lea eax, [rsi + rdi]
    *(bytes<0>*)<sym> = t376;

    // 0x1412ae722: and r15d, r9d
    *(bytes<0>*)<sym> = t377;

    // 0x1412ae73f: lea r8d, [rdx + r10]
    *(bytes<0>*)<sym> = t378;

    // 0x1412ae743: or edx, r10d
    *(bytes<0>*)<sym> = t378;

    // 0x1412ae748: cmp ebx, r15d
    *(bytes<0>*)<sym> = t379;

    // 0x1412ae751: cmp eax, r15d
    *(bytes<0>*)<sym> = t379;

    // 0x1412ae76f: mov qword ptr [r15 + r12], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0x66;
    *(uint64_t*)0x7fff001ff008 = v6842;

    // 0x1412ae773: add r8d, edi
    *(bytes<0>*)<sym> = t380;

    // 0x1412ae779: and r13d, r9d
    *(bytes<0>*)<sym> = t381;

    // 0x1412ae77c: sub r8d, edx
    *(bytes<0>*)<sym> = t382;

    // 0x1412ae77f: sub r8d, ebx
    *(bytes<0>*)<sym> = t383;

    // 0x1412ae782: and r9d, r8d
    *(bytes<0>*)<sym> = t384;

    // 0x1412ae79e: cmp r14d, r13d
    *(bytes<0>*)<sym> = t385;

    // 0x1412ae7a5: add r10d, edi
    *(bytes<0>*)<sym> = t386;

    // 0x1412ae7a8: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t387;

    // 0x1412ae7b9: cmp r9d, r13d
    *(bytes<0>*)<sym> = t388;

    // 0x1412ae7c7: mov qword ptr [r13], r9
    *(uint8_t*)0x7fff001fee47 = t389;
    *(uint8_t*)0x7fff001fee46 = t390;
    *(uint8_t*)0x7fff001fee45 = t391;
    *(uint8_t*)0x7fff001fee44 = t392;
    *(uint8_t*)0x7fff001fee43 = t393;
    *(uint8_t*)0x7fff001fee42 = t394;
    *(uint8_t*)0x7fff001fee41 = t395;
    *(uint64_t*)0x7fff001fee40 = v6989;

    // 0x1412ae7d2: mov qword ptr [r13 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t396;
    *(uint8_t*)0x7fff001fee4e = t397;
    *(uint8_t*)0x7fff001fee4d = t398;
    *(uint8_t*)0x7fff001fee4c = t399;
    *(uint8_t*)0x7fff001fee4b = t400;
    *(uint8_t*)0x7fff001fee4a = t401;
    *(uint8_t*)0x7fff001fee49 = t402;
    *(uint64_t*)0x7fff001fee48 = v7004;

    // 0x1412ae7d6: mov qword ptr [r13 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t403;
    *(uint8_t*)0x7fff001fee76 = t404;
    *(uint8_t*)0x7fff001fee75 = t405;
    *(uint8_t*)0x7fff001fee74 = t406;
    *(uint8_t*)0x7fff001fee73 = t407;
    *(uint8_t*)0x7fff001fee72 = t408;
    *(uint8_t*)0x7fff001fee71 = t409;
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
    *(bytes<0>*)<sym> = t410;

    // 0x1412ae7e3: neg edx
    *(bytes<0>*)<sym> = t411;

    // 0x1412ae7e5: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t412;

    // 0x1412ae80b: movzx eax, r8b
    *(bytes<0>*)<sym> = t413;
    *(bytes<0>*)<sym> = t414;

    // 0x1412ae869: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t415;
    *(uint8_t*)0x7fff001fef2e = t416;
    *(uint8_t*)0x7fff001fef2d = t417;
    *(uint8_t*)0x7fff001fef2c = t418;
    *(uint8_t*)0x7fff001fef2b = t419;
    *(uint8_t*)0x7fff001fef2a = t420;
    *(uint8_t*)0x7fff001fef29 = t421;
    *(uint64_t*)0x7fff001fef28 = v7226;

    // 0x1412ae87b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t422;
    *(uint8_t*)0x7fff001fedbe = t423;
    *(uint8_t*)0x7fff001fedbd = t424;
    *(uint8_t*)0x7fff001fedbc = t425;
    *(uint8_t*)0x7fff001fedbb = t426;
    *(uint8_t*)0x7fff001fedba = t427;
    *(uint8_t*)0x7fff001fedb9 = t428;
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
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v7487;

    // 0x1412ae99e: mov qword ptr [r13 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t429;
    *(uint8_t*)0x7fff001fef46 = t430;
    *(uint8_t*)0x7fff001fef45 = t431;
    *(uint8_t*)0x7fff001fef44 = t432;
    *(uint8_t*)0x7fff001fef43 = t433;
    *(uint8_t*)0x7fff001fef42 = t434;
    *(uint8_t*)0x7fff001fef41 = t435;
    *(uint64_t*)0x7fff001fef40 = v7569;

    // 0x1412ae9bd: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v7604;

    // 0x1412ae9fd: mov qword ptr [r13 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t436;
    *(uint8_t*)0x7fff001fef9e = t437;
    *(uint8_t*)0x7fff001fef9d = t438;
    *(uint8_t*)0x7fff001fef9c = t439;
    *(uint8_t*)0x7fff001fef9b = t440;
    *(uint8_t*)0x7fff001fef9a = t441;
    *(uint8_t*)0x7fff001fef99 = t442;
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
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7881;

    // 0x1412aeb30: and r8d, 0x149145b
    *(bytes<0>*)<sym> = t443;

    // 0x1412aeb37: cmp rsi, rbx
    *(bytes<0>*)<sym> = t444;

    // 0x1412aeb3a: adc edi, 0
    *(bytes<0>*)<sym> = t445;

    // 0x1412aeb40: cmp rsi, rax
    *(bytes<0>*)<sym> = t446;

    // 0x1412aeb43: sbb edi, r8d
    *(bytes<0>*)<sym> = t447;

    // 0x1412aeb49: add edi, 0xa48a2d
    *(bytes<0>*)<sym> = t448;

    // 0x1412aeb64: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t449;
    *(uint8_t*)0x7fff001fefb6 = t450;
    *(uint8_t*)0x7fff001fefb5 = t451;
    *(uint8_t*)0x7fff001fefb4 = t452;
    *(uint8_t*)0x7fff001fefb3 = t453;
    *(uint8_t*)0x7fff001fefb2 = t454;
    *(uint8_t*)0x7fff001fefb1 = t455;
    *(uint64_t*)0x7fff001fefb0 = v8142;

    // 0x1412aec0f: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t456;
    *(uint8_t*)0x7fff001fefde = t457;
    *(uint8_t*)0x7fff001fefdd = t458;
    *(uint8_t*)0x7fff001fefdc = t459;
    *(uint8_t*)0x7fff001fefdb = t460;
    *(uint8_t*)0x7fff001fefda = t461;
    *(uint8_t*)0x7fff001fefd9 = t462;
    *(uint64_t*)0x7fff001fefd8 = v8325;

    // 0x14049276d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x27;
    *(uint64_t*)0x7fff001fee38 = 0x140492772;

    // 0x14049277a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x27;
    *(uint64_t*)0x7fff001feff8 = 0x14049277e;

    // 0x140146674: push r15
    *(uint8_t*)0x7fff001feff7 = t463;
    *(uint8_t*)0x7fff001feff6 = t464;
    *(uint8_t*)0x7fff001feff5 = t465;
    *(uint8_t*)0x7fff001feff4 = t466;
    *(uint8_t*)0x7fff001feff3 = t467;
    *(uint8_t*)0x7fff001feff2 = t468;
    *(uint8_t*)0x7fff001feff1 = t469;
    *(uint64_t*)0x7fff001feff0 = v8610;

    // 0x140146676: push r14
    *(uint8_t*)0x7fff001fefef = t470;
    *(uint8_t*)0x7fff001fefee = t471;
    *(uint8_t*)0x7fff001fefed = t472;
    *(uint8_t*)0x7fff001fefec = t473;
    *(uint8_t*)0x7fff001fefeb = t474;
    *(uint8_t*)0x7fff001fefea = t475;
    *(uint8_t*)0x7fff001fefe9 = t476;
    *(uint64_t*)0x7fff001fefe8 = v8586;

    // 0x140146678: push r13
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v8608;

    // 0x14014667a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x7f;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x1f;
    *(uint8_t*)0x7fff001fefd9 = 0xf0;
    *(uint64_t*)0x7fff001fefd8 = v8584;

    // 0x14014667c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t477;
    *(uint8_t*)0x7fff001fefd6 = t478;
    *(uint8_t*)0x7fff001fefd5 = t479;
    *(uint8_t*)0x7fff001fefd4 = t480;
    *(uint8_t*)0x7fff001fefd3 = t481;
    *(uint8_t*)0x7fff001fefd2 = t482;
    *(uint8_t*)0x7fff001fefd1 = t483;
    *(uint64_t*)0x7fff001fefd0 = v8594;

    // 0x14014667d: push rdi
    *(uint8_t*)0x7fff001fefcf = t484;
    *(uint8_t*)0x7fff001fefce = t485;
    *(uint8_t*)0x7fff001fefcd = t486;
    *(uint8_t*)0x7fff001fefcc = t487;
    *(uint8_t*)0x7fff001fefcb = t488;
    *(uint8_t*)0x7fff001fefca = t489;
    *(uint8_t*)0x7fff001fefc9 = t490;
    *(uint64_t*)0x7fff001fefc8 = v8626;

    // 0x14014667e: push rbp
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8616;

    // 0x14014667f: push rbx
    *(uint8_t*)0x7fff001fefbf = t491;
    *(uint8_t*)0x7fff001fefbe = t492;
    *(uint8_t*)0x7fff001fefbd = t493;
    *(uint8_t*)0x7fff001fefbc = t494;
    *(uint8_t*)0x7fff001fefbb = t495;
    *(uint8_t*)0x7fff001fefba = t496;
    *(uint8_t*)0x7fff001fefb9 = t497;
    *(uint64_t*)0x7fff001fefb8 = v8624;

    // 0x1401466c1: imul ebp, r15d, 0x3f7e
    *(bytes<0>*)<sym> = t498;

    // 0x1401466cc: movzx eax, ax
    *(bytes<0>*)<sym> = t499;
    *(bytes<0>*)<sym> = t500;

    // 0x1401466cf: cmp eax, 0x9f12
    *(bytes<0>*)<sym> = t501;

    // 0x14014673f: imul ebp, r15d, 0xffffeb8d
    *(bytes<0>*)<sym> = t502;

    // 0x14014674a: movzx eax, ax
    *(bytes<0>*)<sym> = t503;
    *(bytes<0>*)<sym> = t504;

    // 0x14014674d: cmp eax, 0xe37d
    *(bytes<0>*)<sym> = t505;

    // 0x140146760: cmp eax, 0xfffe
    *(bytes<0>*)<sym> = 0xffff0002;

    // 0x140146767: cmp eax, 0xffff
    *(bytes<0>*)<sym> = 0xffff0001;

    // 0x140146780: movzx eax, cx
    *(bytes<0>*)<sym> = t503;
    *(bytes<0>*)<sym> = t506;

    // 0x140146786: cmp eax, 0xe37d
    *(bytes<0>*)<sym> = t507;

    // 0x1401467d4: call r10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x14;
    *(uint8_t*)0x7fff001fef89 = 0x67;
    *(uint64_t*)0x7fff001fef88 = 0x1401467d7;

    // 0xacb141101a6bb9d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0xacb141101a6bb9d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0xacb141101a6bb9d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0xacb141101a6bb9da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0xacb141101a6bb9dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0xacb141101a6bb9de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0xacb141101a6bb9e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0xacb141101a6bb9e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0xacb141101a6bb9e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0xacb141101a6bb9e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0xacb141101a6bb9e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0xacb141101a6bb9ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0xacb141101a6bb9ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0xacb141101a6bb9ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0xacb141101a6bb9f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0xacb141101a6bb9f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0xacb141101a6bb9f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0xacb141101a6bb9f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0xacb141101a6bb9f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0xacb141101a6bb9fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0xacb141101a6bb9fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0xacb141101a6bb9fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0xacb141101a6bba00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0xacb141101a6bba02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0xacb141101a6bba04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0xacb141101a6bba06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0xacb141101a6bba08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0xacb141101a6bba0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0xacb141101a6bba0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0xacb141101a6bba0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0xacb141101a6bba10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0xacb141101a6bba12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0xacb141101a6bba14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0xacb141101a6bba16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0xacb141101a6bba18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0xacb141101a6bba1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0xacb141101a6bba1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0xacb141101a6bba1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0xacb141101a6bba20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0xacb141101a6bba22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0xacb141101a6bba24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0xacb141101a6bba26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0xacb141101a6bba28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;
```
