# Devirtualized pseudocode — chain driver_1404526b9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404526b9` |
| seed | `0x3c95a2e5eaf32c7a` |
| insns_emulated | `4000` |
| expected_insns | `1057` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8d115` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 995 |
| raw mem_writes | 6954 |
| stmts after lifting | 7949 |
| constant-only writes before fold | 7036 |
| constant-only writes after fold  | 7036 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 6413 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8d117
```

## CSE common sub-expressions

```
    t1 = (v3707 ^ v3705)
    t2 = (v3709 * v3705)
    t3 = (v3720 >> 0x3c)
    t4 = (v3729 >> 0x20)
    t5 = (v3731 >> (zext<64>(extract<7:0>(v3722)) & 0x3f))
    t6 = (v3760 ^ v3745)
    t7 = (v3762 * v3745)
    t8 = (v3773 >> 0x3c)
    t9 = (v3782 >> 0x20)
   t10 = (v3784 >> (zext<64>(extract<7:0>(v3775)) & 0x3f))
   t11 = (v3738 ^ v3716)
   t12 = (v3798 * v3705)
   t13 = (v3791 ^ v3769)
   t14 = (v3809 * v3745)
   t15 = (v3805 ^ v3816)
   t16 = (v3827 ^ v3820)
   t17 = (v3838 ^ v3836)
   t18 = (v3840 * v3836)
   t19 = (v3851 >> 0x3c)
   t20 = (v3860 >> 0x20)
   t21 = (v3862 >> (zext<64>(extract<7:0>(v3853)) & 0x3f))
   t22 = (v3869 ^ v3847)
   t23 = (v3876 * v3836)
   t24 = (v3883 ^ v3816)
   t25 = (v3894 ^ v3887)
   t26 = (v3896 | v3829)
   t27 = (v3703 ^ v3910)
   t28 = (v3912 * v3910)
   t29 = (v3923 >> 0x3c)
   t30 = (v3932 >> 0x20)
   t31 = (v3934 >> (zext<64>(extract<7:0>(v3925)) & 0x3f))
   t32 = (v3941 ^ v3919)
   t33 = (v3948 * v3910)
   t34 = (v3955 ^ v3816)
   t35 = (v3966 ^ v3959)
   t36 = (v3968 | v3903)
   t37 = concat(0x0, ((v4027 == 1) ? 0x1 : 0x0))
   t38 = (v4035 ^ v4033)
   t39 = (v4037 * v4033)
   t40 = (v4048 >> 0x3c)
   t41 = (v4057 >> 0x20)
   t42 = (v4059 >> (zext<64>(extract<7:0>(v4050)) & 0x3f))
   t43 = (v4066 ^ v4044)
   t44 = (v4073 * v4033)
   t45 = (v4086 ^ v4084)
   t46 = (v4088 * v4084)
   t47 = (v4099 >> 0x3c)
   t48 = (v4108 >> 0x20)
   t49 = (v4110 >> (zext<64>(extract<7:0>(v4101)) & 0x3f))
   t50 = (v4117 ^ v4095)
   t51 = (v4124 * v4084)
   t52 = (v4131 ^ v4080)
   t53 = (v4144 ^ v4142)
   t54 = (v4157 * v4142)
   t55 = (v4168 >> 0x3c)
   t56 = (v4177 >> 0x20)
   t57 = (v4179 >> (zext<64>(extract<7:0>(v4170)) & 0x3f))
   t58 = (v4193 ^ v4135)
   t59 = (v4186 ^ v4164)
   t60 = (v4202 * v4142)
   t61 = (v4209 ^ v4080)
   t62 = (v4231 ^ v4213)
   t63 = zext<?>(v4242)
   t64 = (v4233 | v4195)
   t65 = concat(extract<63:8>(v4279), ((v4284 == 1) ? 0x1 : 0x0))
   t66 = (v4031 ^ v4288)
   t67 = (v4290 * v4288)
   t68 = (v4301 >> 0x3c)
   t69 = (v4310 >> 0x20)
   t70 = (v4312 >> (zext<64>(extract<7:0>(v4303)) & 0x3f))
   t71 = (v4319 ^ v4297)
   t72 = (v4326 * v4288)
   t73 = concat(extract<63:8>(v4279), 0x0)
   t74 = (v4333 ^ v4080)
   t75 = concat(0x0, ((v4359 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v4949)
   t77 = zext<?>(v4970)
   t78 = zext<?>(v4984)
   t79 = zext<?>(v4992)
   t80 = zext<?>(v5000)
   t81 = zext<?>(v5008)
   t82 = zext<?>(v5011)
   t83 = concat(0x0, extract<15:0>(v5011))
   t84 = zext<?>(v5065)
   t85 = zext<?>(v5074)
   t86 = zext<?>(v5082)
   t87 = (v5819 ^ v5815)
   t88 = (v5821 * v5815)
   t89 = (v5832 >> 0x3c)
   t90 = (v5841 >> 0x20)
   t91 = (v5843 >> (zext<64>(extract<7:0>(v5834)) & 0x3f))
   t92 = (v5859 ^ v5857)
   t93 = (v5861 * v5857)
   t94 = (v5872 >> 0x3c)
   t95 = (v5881 >> 0x20)
   t96 = (v5883 >> (zext<64>(extract<7:0>(v5874)) & 0x3f))
   t97 = (v5850 ^ v5828)
   t98 = (v5897 * v5815)
   t99 = (v5890 ^ v5868)
  t100 = (v5908 * v5857)
  t101 = (v5921 ^ v5919)
  t102 = (v5923 * v5919)
  t103 = (v5934 >> 0x3c)
  t104 = (v5943 >> 0x20)
  t105 = (v5945 >> (zext<64>(extract<7:0>(v5936)) & 0x3f))
  t106 = (v5952 ^ v5930)
  t107 = (v5959 * v5919)
  t108 = (v5966 ^ v5904)
  t109 = (v5979 ^ v5977)
  t110 = (v5981 * v5977)
  t111 = (v5992 >> 0x3c)
  t112 = (v6001 >> 0x20)
  t113 = (v6003 >> (zext<64>(extract<7:0>(v5994)) & 0x3f))
  t114 = (v6017 ^ v5970)
  t115 = (v6010 ^ v5988)
  t116 = (v6026 * v5977)
  t117 = (v6033 ^ v5904)
  t118 = (v6044 ^ v6037)
  t119 = (v5915 ^ v5904)
  t120 = (v6071 + v6053)
  t121 = (v6046 | v6019)
  t122 = concat(0x0, ((v6093 == 1) ? 0x1 : 0x0))
  t123 = (v6099 ^ v6097)
  t124 = (v6103 * v6097)
  t125 = (v6114 >> 0x3c)
  t126 = (v6123 >> 0x20)
  t127 = (v6125 >> (zext<64>(extract<7:0>(v6116)) & 0x3f))
  t128 = (v6132 ^ v6110)
  t129 = (v6148 * v6097)
  t130 = (v6155 ^ v5904)
  t131 = concat(0x0, ((v6181 == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v6225)
  t133 = (v6073 * v6226)
  t134 = (v6266 - v6251)
  t135 = (v6278 + v6251)
  t136 = (v6290 - v6282)
  t137 = (v6300 + v6292)
  t138 = (v6395 - v6316)
  t139 = (v6377 - v6316)
  t140 = (v6429 ^ v6427)
  t141 = (v6431 * v6427)
  t142 = (v6442 >> 0x3c)
  t143 = (v6451 >> 0x20)
  t144 = (v6453 >> (zext<64>(extract<7:0>(v6444)) & 0x3f))
  t145 = (v6467 + v6419)
  t146 = (v6460 ^ v6438)
  t147 = (v6477 * v6427)
  t148 = (v6484 ^ v4080)
  t149 = (v6488 - v6316)
  t150 = (v6535 - v6503)
  t151 = (v6559 + v6551)
  t152 = (v6503 + v4522)
  t153 = (v6585 + v6577)
  t154 = zext<?>(v6620)
  t155 = (v6623 - v6621)
  t156 = (v6633 * v6625)
  t157 = (v6621 + v6635)
  t158 = (v6647 - v6639)
  t159 = (v6635 + v6659)
  t160 = (v6625 - v6663)
  t161 = -(v6639)
  t162 = (v6639 + v6659)
  t163 = (v6681 - v6659)
  t164 = zext<?>(v6809)
  t165 = zext<?>(v6814)
  t166 = zext<?>(v6824)
  t167 = zext<?>(v6827)
  t168 = zext<?>(v6835)
  t169 = zext<?>(v6844)
  t170 = zext<?>(v6853)
  t171 = zext<?>(v6861)
  t172 = zext<?>(v6870)
  t173 = zext<?>(v6873)
  t174 = zext<?>(v6882)
  t175 = (v6890 >> 0x1f)
  t176 = zext<?>(v6899)
  t177 = zext<?>(v6902)
  t178 = (v6910 >> 0x1e)
  t179 = zext<?>(v6921)
  t180 = concat(0x0, (((~(v6938) & ~(v6942)) == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v6954)
  t182 = zext<?>(v6965)
  t183 = zext<?>(v6974)
  t184 = (v6975 << 0x1f)
  t185 = (v6883 | v6985)
  t186 = zext<?>(v6999)
  t187 = zext<?>(v7007)
  t188 = (v6912 >> 0x3e)
  t189 = concat(extract<63:8>(v6985), (((~(v7024) & ~(v7028)) == 1) ? 0x1 : 0x0))
  t190 = zext<?>(v7049)
  t191 = zext<?>(v7057)
  t192 = concat(0x183b1398c9c475, ((v7071 == 1) ? 0x1 : 0x0))
  t193 = concat(0x0, ((((~(v6938) & ~(v6942)) == 1) ? 0x1 : 0x0) & ((v7071 == 1) ? 0x1 : 0x0)))
  t194 = concat(0x0, (((((~(v6938) & ~(v6942)) == 1) ? 0x1 : 0x0) & ((v7071 == 1) ? 0x1 : 0x0)) | (((~(v7024) & ~(v7028)) == 1) ? 0x1 : 0x0)))
  t195 = concat(extract<63:8>(v7015), (extract<7:0>(v7015) + zext<?>(v7091)))
  t196 = concat(extract<63:8>(v7015), ((extract<7:0>(v7015) + zext<?>(v7091)) - (((((~(v6938) & ~(v6942)) == 1) ? 0x1 : 0x0) & ((v7071 == 1) ? 0x1 : 0x0)) | (((~(v7024) & ~(v7028)) == 1) ? 0x1 : 0x0))))
  t197 = (v6992 & v7139)
  t198 = concat(extract<63:8>(v7015), (((extract<7:0>(v7015) + zext<?>(v7091)) - (((((~(v6938) & ~(v6942)) == 1) ? 0x1 : 0x0) & ((v7071 == 1) ? 0x1 : 0x0)) | (((~(v7024) & ~(v7028)) == 1) ? 0x1 : 0x0))) + 0x2))
  t199 = zext<?>(v7157)
  t200 = (v7158 << 0x3e)
  t201 = (v7141 | v7160)
  t202 = (v7174 * v7176)
  t203 = (v7182 * v7178)
  t204 = (v7188 * v7178)
  t205 = (v7184 + v7167)
  t206 = (v7190 - v7167)
  t207 = (v7210 + v7202)
  t208 = (v7202 + v6649)
  t209 = (v7250 * v7176)
  t210 = (v7256 + v7252)
  t211 = (v7252 - v7268)
  t212 = (v7291 + v7283)
  t213 = (v7194 + v7325)
  t214 = (v7220 - v7325)
  t215 = (v7212 - v7325)
  t216 = (v7409 - v7402)
  t217 = (v7419 + v7411)
  t218 = (v7457 | v7176)
  t219 = (v7463 * v7421)
  t220 = (v7476 + v7470)
  t221 = (v7689 - v7683)
  t222 = (v7790 * v7176)
  t223 = (v7176 * v7796)
  t224 = (v7802 * v7798)
  t225 = (v7808 * v7798)
  t226 = (v7804 + v7796)
  t227 = (v7810 - v7796)
  t228 = (v7830 + v7822)
  t229 = (v7637 + v7822)
  t230 = (v7840 - v7848)
  t231 = (v7860 + v7852)
  t232 = (v7814 + v7848)
  t233 = (v7832 - v7848)
  t234 = (v8024 + v6053)
  t235 = (v8061 + v8053)
  t236 = (v8083 + v8075)
  t237 = (v8105 + v8097)
  t238 = (v7792 + v4565)
  t239 = (v8119 + v7268)
  t240 = (v8167 + v8159)
  t241 = (v8169 + v6601)
  t242 = extract<63:56>(v2048)
  t243 = extract<55:48>(v2048)
  t244 = extract<47:40>(v2048)
  t245 = extract<39:32>(v2048)
  t246 = extract<31:24>(v2048)
  t247 = extract<23:16>(v2048)
  t248 = extract<15:8>(v2048)
  t249 = extract<63:56>(v2050)
  t250 = extract<55:48>(v2050)
  t251 = extract<47:40>(v2050)
  t252 = extract<39:32>(v2050)
  t253 = extract<31:24>(v2050)
  t254 = extract<23:16>(v2050)
  t255 = extract<15:8>(v2050)
  t256 = extract<63:56>(v2054)
  t257 = extract<55:48>(v2054)
  t258 = extract<47:40>(v2054)
  t259 = extract<39:32>(v2054)
  t260 = extract<31:24>(v2054)
  t261 = extract<23:16>(v2054)
  t262 = extract<15:8>(v2054)
  t263 = extract<63:56>(v2058)
  t264 = extract<55:48>(v2058)
  t265 = extract<47:40>(v2058)
  t266 = extract<39:32>(v2058)
  t267 = extract<31:24>(v2058)
  t268 = extract<23:16>(v2058)
  t269 = extract<15:8>(v2058)
  t270 = extract<63:56>(v2056)
  t271 = extract<55:48>(v2056)
  t272 = extract<47:40>(v2056)
  t273 = extract<39:32>(v2056)
  t274 = extract<31:24>(v2056)
  t275 = extract<23:16>(v2056)
  t276 = extract<15:8>(v2056)
  t277 = extract<63:56>(v2051)
  t278 = extract<55:48>(v2051)
  t279 = extract<47:40>(v2051)
  t280 = extract<39:32>(v2051)
  t281 = extract<31:24>(v2051)
  t282 = extract<23:16>(v2051)
  t283 = extract<15:8>(v2051)
  t284 = extract<63:56>(v2053)
  t285 = extract<55:48>(v2053)
  t286 = extract<47:40>(v2053)
  t287 = extract<39:32>(v2053)
  t288 = extract<31:24>(v2053)
  t289 = extract<23:16>(v2053)
  t290 = extract<15:8>(v2053)
  t291 = extract<63:56>(v2055)
  t292 = extract<55:48>(v2055)
  t293 = extract<47:40>(v2055)
  t294 = extract<39:32>(v2055)
  t295 = extract<31:24>(v2055)
  t296 = extract<23:16>(v2055)
  t297 = extract<15:8>(v2055)
  t298 = extract<63:56>(v2057)
  t299 = extract<55:48>(v2057)
  t300 = extract<47:40>(v2057)
  t301 = extract<39:32>(v2057)
  t302 = extract<31:24>(v2057)
  t303 = extract<23:16>(v2057)
  t304 = extract<15:8>(v2057)
  t305 = extract<63:56>(v2403)
  t306 = extract<55:48>(v2403)
  t307 = extract<47:40>(v2403)
  t308 = extract<39:32>(v2403)
  t309 = extract<31:24>(v2403)
  t310 = extract<23:16>(v2403)
  t311 = extract<15:8>(v2403)
  t312 = extract<63:56>(v2059)
  t313 = extract<55:48>(v2059)
  t314 = extract<47:40>(v2059)
  t315 = extract<39:32>(v2059)
  t316 = extract<31:24>(v2059)
  t317 = extract<23:16>(v2059)
  t318 = extract<15:8>(v2059)
  t319 = extract<63:56>(v2049)
  t320 = extract<55:48>(v2049)
  t321 = extract<47:40>(v2049)
  t322 = extract<39:32>(v2049)
  t323 = extract<31:24>(v2049)
  t324 = extract<23:16>(v2049)
  t325 = extract<15:8>(v2049)
  t326 = extract<63:56>(v4031)
  t327 = extract<55:48>(v4031)
  t328 = extract<47:40>(v4031)
  t329 = extract<39:32>(v4031)
  t330 = extract<31:24>(v4031)
  t331 = extract<23:16>(v4031)
  t332 = extract<15:8>(v4031)
  t333 = extract<63:56>(v4080)
  t334 = extract<55:48>(v4080)
  t335 = extract<47:40>(v4080)
  t336 = extract<39:32>(v4080)
  t337 = extract<31:24>(v4080)
  t338 = extract<23:16>(v4080)
  t339 = extract<15:8>(v4080)
  t340 = (extract<31:0>(v4240) | 0x1)
  t341 = (v4344 - v4351)
  t342 = extract<63:56>(v4535)
  t343 = extract<55:48>(v4535)
  t344 = extract<47:40>(v4535)
  t345 = extract<39:32>(v4535)
  t346 = extract<31:24>(v4535)
  t347 = extract<23:16>(v4535)
  t348 = extract<15:8>(v4535)
  t349 = extract<63:56>(v4550)
  t350 = extract<55:48>(v4550)
  t351 = extract<47:40>(v4550)
  t352 = extract<39:32>(v4550)
  t353 = extract<31:24>(v4550)
  t354 = extract<23:16>(v4550)
  t355 = extract<15:8>(v4550)
  t356 = extract<63:56>(v4578)
  t357 = extract<55:48>(v4578)
  t358 = extract<47:40>(v4578)
  t359 = extract<39:32>(v4578)
  t360 = extract<31:24>(v4578)
  t361 = extract<23:16>(v4578)
  t362 = extract<15:8>(v4578)
  t363 = extract<63:56>(v4591)
  t364 = extract<55:48>(v4591)
  t365 = extract<47:40>(v4591)
  t366 = extract<39:32>(v4591)
  t367 = extract<31:24>(v4591)
  t368 = extract<23:16>(v4591)
  t369 = extract<15:8>(v4591)
  t370 = extract<63:56>(v4604)
  t371 = extract<55:48>(v4604)
  t372 = extract<47:40>(v4604)
  t373 = extract<39:32>(v4604)
  t374 = extract<31:24>(v4604)
  t375 = extract<23:16>(v4604)
  t376 = extract<15:8>(v4604)
  t377 = extract<31:0>(v4548)
  t378 = extract<63:56>(v4548)
  t379 = extract<55:48>(v4548)
  t380 = extract<47:40>(v4548)
  t381 = extract<39:32>(v4548)
  t382 = extract<31:24>(v4548)
  t383 = extract<23:16>(v4548)
  t384 = extract<15:8>(v4548)
  t385 = (v4970 & 0x7ffff)
  t386 = (v4949 & 0x7ffff)
  t387 = (v5008 >> 0x13)
  t388 = extract<31:0>(v5057)
  t389 = (v5065 << 0x13)
  t390 = (v5074 | v5000)
  t391 = extract<63:56>(v6053)
  t392 = extract<55:48>(v6053)
  t393 = extract<47:40>(v6053)
  t394 = extract<39:32>(v6053)
  t395 = extract<31:24>(v6053)
  t396 = extract<23:16>(v6053)
  t397 = extract<15:8>(v6053)
  t398 = extract<31:24>(v5082)
  t399 = extract<23:16>(v5082)
  t400 = extract<15:8>(v5082)
  t401 = extract<7:0>(v5082)
  t402 = (v6159 - v6166)
  t403 = (extract<31:0>(v6183) & extract<31:0>(v6095))
  t404 = extract<63:56>(v6226)
  t405 = extract<55:48>(v6226)
  t406 = extract<47:40>(v6226)
  t407 = extract<39:32>(v6226)
  t408 = extract<31:24>(v6225)
  t409 = extract<23:16>(v6225)
  t410 = extract<15:8>(v6225)
  t411 = extract<63:56>(v6601)
  t412 = extract<55:48>(v6601)
  t413 = extract<47:40>(v6601)
  t414 = extract<39:32>(v6601)
  t415 = extract<31:24>(v6601)
  t416 = extract<23:16>(v6601)
  t417 = extract<15:8>(v6601)
  t418 = extract<31:0>(v4578)
  t419 = extract<31:0>(v6807)
  t420 = (v6809 & 0x7fffffff)
  t421 = (v6824 & 0x15882193)
  t422 = (v6827 + v6827)
  t423 = (0x15882193 + extract<31:0>(v6807))
  t424 = (v6844 & 0x7fffffff)
  t425 = -(v6835)
  t426 = extract<31:0>((v6807 + v6862))
  t427 = (v6870 + 0x15882193)
  t428 = (v6873 & 0x7fffffff)
  t429 = extract<31:0>(v6892)
  t430 = (v6899 & 0x7fffffff)
  t431 = (extract<31:0>(v6914) & 0x2f286e98)
  t432 = (v6882 - v6853)
  t433 = (v6853 - v6814)
  t434 = ((extract<31:0>(v6892) + 0x1794374c) + zext<?>(v6948))
  t435 = (v6954 - v6921)
  t436 = (v6965 - extract<31:0>(v6944))
  t437 = (v6974 & 0x7fffffff)
  t438 = (v6954 & 0x7fffffff)
  t439 = (v6999 - v7007)
  t440 = (v6921 | extract<31:0>(v6944))
  t441 = -(v7049)
  t442 = (v7057 & 0x7fffffff)
  t443 = (v7007 - v6902)
  t444 = extract<63:56>(v7099)
  t445 = extract<55:48>(v7099)
  t446 = extract<47:40>(v7099)
  t447 = extract<39:32>(v7099)
  t448 = extract<31:24>(v7099)
  t449 = extract<23:16>(v7099)
  t450 = extract<15:8>(v7099)
  t451 = extract<63:56>(v6799)
  t452 = extract<55:48>(v6799)
  t453 = extract<47:40>(v6799)
  t454 = extract<39:32>(v6799)
  t455 = extract<31:24>(v6799)
  t456 = extract<23:16>(v6799)
  t457 = extract<15:8>(v6799)
  t458 = (((extract<7:0>(v7015) + zext<?>(v7091)) - (((((~(v6938) & ~(v6942)) == 1) ? 0x1 : 0x0) & ((v7071 == 1) ? 0x1 : 0x0)) | (((~(v7024) & ~(v7028)) == 1) ? 0x1 : 0x0))) + 0x2)
  t459 = zext<?>(v7156)
  t460 = extract<63:56>(v7268)
  t461 = extract<55:48>(v7268)
  t462 = extract<47:40>(v7268)
  t463 = extract<39:32>(v7268)
  t464 = extract<31:24>(v7268)
  t465 = extract<23:16>(v7268)
  t466 = extract<15:8>(v7268)
  t467 = extract<63:56>(v7379)
  t468 = extract<55:48>(v7379)
  t469 = extract<47:40>(v7379)
  t470 = extract<39:32>(v7379)
  t471 = extract<31:24>(v7379)
  t472 = extract<23:16>(v7379)
  t473 = extract<15:8>(v7379)
  t474 = extract<63:56>(v7484)
  t475 = extract<55:48>(v7484)
  t476 = extract<47:40>(v7484)
  t477 = extract<39:32>(v7484)
  t478 = extract<31:24>(v7484)
  t479 = extract<23:16>(v7484)
  t480 = extract<15:8>(v7484)
  t481 = extract<63:56>(v7719)
  t482 = extract<55:48>(v7719)
  t483 = extract<47:40>(v7719)
  t484 = extract<39:32>(v7719)
  t485 = extract<31:24>(v7719)
  t486 = extract<23:16>(v7719)
  t487 = extract<15:8>(v7719)
  t488 = extract<63:56>(v7912)
  t489 = extract<55:48>(v7912)
  t490 = extract<47:40>(v7912)
  t491 = extract<39:32>(v7912)
  t492 = extract<31:24>(v7912)
  t493 = extract<23:16>(v7912)
  t494 = extract<15:8>(v7912)
  t495 = extract<63:56>(v8032)
  t496 = extract<55:48>(v8032)
  t497 = extract<47:40>(v8032)
  t498 = extract<39:32>(v8032)
  t499 = extract<31:24>(v8032)
  t500 = extract<23:16>(v8032)
  t501 = extract<15:8>(v8032)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141aa30a8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1420b7829: mov rbp, rsp
    rbp = v2783;

    // 0x1420b7838: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x1420b784c: mov rcx, r14
    rcx = v2805;

    // 0x1420b7862: mov rdx, rcx
    rdx = v2857;

    // 0x1420b786c: mov rdx, r14
    rdx = v2805;

    // 0x1420b7898: or r15, rax
    r15 = v2936;

    // 0x1420b78b7: imul rax, rcx
    rax = v2971;

    // 0x1420b78bf: mov rdi, rcx
    rdi = v2967;

    // 0x1420b78d1: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1420b78ea: mov r8, rcx
    r8 = v3013;

    // 0x1420b78ed: mov rsi, rcx
    rsi = v3013;

    // 0x1420b78f0: xor r8, rax
    r8 = v3028;

    // 0x1420b78f7: mov rcx, r8
    rcx = v3041;

    // 0x1420b78fe: mov rdx, r8
    rdx = v3041;

    // 0x1420b7905: shr rdx, cl
    rdx = v3056;

    // 0x1420b7912: mov r10, rsi
    r10 = v3032;

    // 0x1420b7915: xor r10, r9
    r10 = v3070;

    // 0x1420b791c: mov rcx, r10
    rcx = v3081;

    // 0x1420b7923: mov r11, r10
    r11 = v3081;

    // 0x1420b7959: mov r9, rsi
    r9 = v3032;

    // 0x1420b795c: xor r9, r8
    r9 = v3148;

    // 0x1420b7963: mov rcx, r9
    rcx = v3170;

    // 0x1420b796a: mov r10, r9
    r10 = v3170;

    // 0x1420b7991: or rcx, rax
    rcx = v3141;

    // 0x1420b79a1: mov r8, rsi
    r8 = v3032;

    // 0x1420b79a4: xor r8, rax
    r8 = v3253;

    // 0x1420b79ab: mov rcx, r8
    rcx = v3264;

    // 0x1420b79b2: mov r9, r8
    r9 = v3264;

    // 0x1420b7a01: mov r9, r14
    r9 = v2805;

    // 0x1420b7a0b: mov rcx, r9
    rcx = v3384;

    // 0x1420b7a12: mov rax, r9
    rax = v3384;

    // 0x1420b7a26: mov r11, r14
    r11 = v2805;

    // 0x1420b7a30: mov rcx, r11
    rcx = v3424;

    // 0x1420b7a37: mov rbx, r11
    rbx = v3424;

    // 0x1420b7a70: mov r10, r14
    r10 = v2805;

    // 0x1420b7a7a: mov rcx, r10
    rcx = v3513;

    // 0x1420b7a81: mov r11, r10
    r11 = v3513;

    // 0x1420b7ab0: mov r11, r14
    r11 = v2805;

    // 0x1420b7aba: mov rcx, r11
    rcx = v3591;

    // 0x1420b7ac1: mov rbx, r11
    rbx = v3591;

    // 0x1420b7ae8: mov rdx, rdi
    rdx = v2994;

    // 0x1420b7afe: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x1420b7b10: mov rbx, r8
    rbx = v3703;

    // 0x1420b7b13: xor rbx, r11
    rbx = t1;

    // 0x1420b7b16: imul rbx, r11
    rbx = t2;

    // 0x1420b7b1a: mov rcx, rbx
    rcx = v3716;

    // 0x1420b7b1d: shr rcx, 0x3c
    rcx = t3;

    // 0x1420b7b21: mov r10, rbx
    r10 = v3716;

    // 0x1420b7b24: shr r10, 0x20
    r10 = t4;

    // 0x1420b7b28: shr r10, cl
    r10 = t5;

    // 0x1420b7b35: mov rsi, r12
    rsi = v2673;

    // 0x1420b7b3f: mov r12, r8
    r12 = v3703;

    // 0x1420b7b42: xor r12, r14
    r12 = t6;

    // 0x1420b7b45: imul r12, r14
    r12 = t7;

    // 0x1420b7b49: mov rcx, r12
    rcx = v3769;

    // 0x1420b7b4c: shr rcx, 0x3c
    rcx = t8;

    // 0x1420b7b50: mov r9, r12
    r9 = v3769;

    // 0x1420b7b53: shr r9, 0x20
    r9 = t9;

    // 0x1420b7b57: shr r9, cl
    r9 = t10;

    // 0x1420b7b5a: xor r10, rbx
    r10 = t11;

    // 0x1420b7b5d: imul r10, r11
    r10 = t12;

    // 0x1420b7b61: xor r9, r12
    r9 = t13;

    // 0x1420b7b64: imul r9, r14
    r9 = t14;

    // 0x1420b7b68: xor r10, r9
    r10 = t15;

    // 0x1420b7b75: xor r11, r10
    r11 = t16;

    // 0x1420b7b82: mov rbx, r8
    rbx = v3703;

    // 0x1420b7b85: xor rbx, r10
    rbx = t17;

    // 0x1420b7b88: imul rbx, r10
    rbx = t18;

    // 0x1420b7b8c: mov rcx, rbx
    rcx = v3847;

    // 0x1420b7b8f: shr rcx, 0x3c
    rcx = t19;

    // 0x1420b7b93: mov r14, rbx
    r14 = v3847;

    // 0x1420b7b96: shr r14, 0x20
    r14 = t20;

    // 0x1420b7b9a: shr r14, cl
    r14 = t21;

    // 0x1420b7b9d: xor r14, rbx
    r14 = t22;

    // 0x1420b7ba0: imul r14, r10
    r14 = t23;

    // 0x1420b7ba4: xor r14, r9
    r14 = t24;

    // 0x1420b7bb1: xor r10, r14
    r10 = t25;

    // 0x1420b7bb4: or r10, r11
    r10 = t26;

    // 0x1420b7bc1: xor r8, r11
    r8 = t27;

    // 0x1420b7bc4: imul r8, r11
    r8 = t28;

    // 0x1420b7bc8: mov rcx, r8
    rcx = v3919;

    // 0x1420b7bcb: shr rcx, 0x3c
    rcx = t29;

    // 0x1420b7bcf: mov rbx, r8
    rbx = v3919;

    // 0x1420b7bd2: shr rbx, 0x20
    rbx = t30;

    // 0x1420b7bd6: shr rbx, cl
    rbx = t31;

    // 0x1420b7bd9: xor rbx, r8
    rbx = t32;

    // 0x1420b7bdc: imul rbx, r11
    rbx = t33;

    // 0x1420b7be0: xor rbx, r9
    rbx = t34;

    // 0x1420b7bed: xor rcx, rbx
    rcx = t35;

    // 0x1420b7bf9: mov rax, qword ptr [rbp - 8]
    rax = v3015;

    // 0x1420b7c09: or rcx, r10
    rcx = t36;

    // 0x1420b7c0c: sete r14b
    r14 = t37;

    // 0x1420b7c10: mov rdx, qword ptr [rsi + 0x170]
    rdx = v2049;

    // 0x1420b7c21: mov r9, rdx
    r9 = v4031;

    // 0x1420b7c24: xor r9, r8
    r9 = t38;

    // 0x1420b7c27: imul r9, r8
    r9 = t39;

    // 0x1420b7c2b: mov rcx, r9
    rcx = v4044;

    // 0x1420b7c2e: shr rcx, 0x3c
    rcx = t40;

    // 0x1420b7c32: mov r12, r9
    r12 = v4044;

    // 0x1420b7c35: shr r12, 0x20
    r12 = t41;

    // 0x1420b7c39: shr r12, cl
    r12 = t42;

    // 0x1420b7c3c: xor r12, r9
    r12 = t43;

    // 0x1420b7c3f: imul r12, r8
    r12 = t44;

    // 0x1420b7c4d: mov r10, rdx
    r10 = v4031;

    // 0x1420b7c50: xor r10, r9
    r10 = t45;

    // 0x1420b7c53: imul r10, r9
    r10 = t46;

    // 0x1420b7c57: mov rcx, r10
    rcx = v4095;

    // 0x1420b7c5a: shr rcx, 0x3c
    rcx = t47;

    // 0x1420b7c5e: mov r8, r10
    r8 = v4095;

    // 0x1420b7c61: shr r8, 0x20
    r8 = t48;

    // 0x1420b7c65: shr r8, cl
    r8 = t49;

    // 0x1420b7c68: xor r8, r10
    r8 = t50;

    // 0x1420b7c6b: imul r8, r9
    r8 = t51;

    // 0x1420b7c6f: xor r8, r12
    r8 = t52;

    // 0x1420b7c7c: mov r10, rdx
    r10 = v4031;

    // 0x1420b7c86: xor r10, r9
    r10 = t53;

    // 0x1420b7c89: imul r10, r9
    r10 = t54;

    // 0x1420b7c8d: mov rcx, r10
    rcx = v4164;

    // 0x1420b7c90: shr rcx, 0x3c
    rcx = t55;

    // 0x1420b7c94: mov r11, r10
    r11 = v4164;

    // 0x1420b7c97: shr r11, 0x20
    r11 = t56;

    // 0x1420b7c9b: shr r11, cl
    r11 = t57;

    // 0x1420b7ca8: xor rcx, r8
    rcx = t58;

    // 0x1420b7cab: xor r11, r10
    r11 = t59;

    // 0x1420b7cae: imul r11, r9
    r11 = t60;

    // 0x1420b7cb2: xor r11, r12
    r11 = t61;

    // 0x1420b7cc6: xor r9, r11
    r9 = t62;

    // 0x1420b7cc9: mov rsi, r14
    rsi = v4029;

    // 0x1420b7ccc: or esi, dword ptr [rbp - 0x20]
    rsi = t63;

    // 0x1420b7cd8: mov rax, qword ptr [rbp - 0x18]
    rax = v3360;

    // 0x1420b7ce2: or r9, rcx
    r9 = t64;

    // 0x1420b7ce5: sete r9b
    r9 = t65;

    // 0x1420b7cf3: xor rdx, r10
    rdx = t66;

    // 0x1420b7cf6: imul rdx, r10
    rdx = t67;

    // 0x1420b7cfa: mov rcx, rdx
    rcx = v4297;

    // 0x1420b7cfd: shr rcx, 0x3c
    rcx = t68;

    // 0x1420b7d01: mov r14, rdx
    r14 = v4297;

    // 0x1420b7d04: shr r14, 0x20
    r14 = t69;

    // 0x1420b7d08: shr r14, cl
    r14 = t70;

    // 0x1420b7d0b: xor r14, rdx
    r14 = t71;

    // 0x1420b7d0e: imul r14, r10
    r14 = t72;

    // 0x1420b7d12: and r9b, al
    r9 = t73;

    // 0x1420b7d15: xor r14, r12
    r14 = t74;

    // 0x1420b7d2b: sete r10b
    r10 = t75;

    // 0x1420b7d4c: mov r8, rcx
    r8 = v4385;

    // 0x1420b7d4f: or r8, rax
    r8 = v4398;

    // 0x1420b7d59: or r8, qword ptr [rbp - 0x78]
    r8 = v3669;

    // 0x1420b7d5d: mov rcx, r10
    rcx = v4367;

    // 0x1420b7d60: or rcx, rdi
    rcx = v3975;

    // 0x1420b7d6a: or r8, rcx
    r8 = v4431;

    // 0x1420b7d6d: or r8, rsi
    r8 = v4458;

    // 0x1420b7d81: imul rcx, r8
    rcx = v4483;

    // 0x1420b7d92: mov r13, qword ptr [rbp - 0x98]
    r13 = v2673;

    // 0x1420b7db7: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x1420b7dbf: mov rax, qword ptr [r13 + 8]
    rax = v2048;

    // 0x1420b7dca: mov rdx, qword ptr [r13 + 0x30]
    rdx = v2050;

    // 0x1420b7dce: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x1420b7ddc: mov rcx, qword ptr [r13 + 0xa8]
    rcx = v2315;

    // 0x1420b7de3: mov rax, qword ptr [r13 + 0xc0]
    rax = v2390;

    // 0x1420b7df1: mov rax, qword ptr [r13 + 0xe8]
    rax = v2051;

    // 0x1420b7dff: mov rax, qword ptr [r13 + 0xf8]
    rax = v2053;

    // 0x1420b7e0a: mov rax, qword ptr [r13 + 0x100]
    rax = v2055;

    // 0x1420b7e26: mov rax, qword ptr [r13 + 0x198]
    rax = v2729;

    // 0x1420b7e34: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2979;

    // 0x1420b7e3f: mov rax, r9
    rax = v4518;

    // 0x1420b7e95: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2805;

    // 0x1420b7eb2: mov rax, qword ptr [rbp - 0x38]
    rax = v2822;

    // 0x1420b7eb8: mov r8, rax
    r8 = v4836;

    // 0x1420b7ee7: or r13, rsi
    r13 = v4895;

    // 0x1420b7ef1: mov rsi, r11
    rsi = v4909;

    // 0x1420b7ef7: mov rax, qword ptr [rbp - 0x28]
    rax = v2994;

    // 0x1420b7efb: imul rsi, rax
    rsi = v4913;

    // 0x1420b7f0c: lea esi, [r15 + rdx]
    rsi = t76;

    // 0x1420b7f10: mov r8d, esi
    r8 = t76;

    // 0x1420b7f13: sub esi, edi
    rsi = t76;

    // 0x1420b7f15: sub esi, edi
    rsi = t76;

    // 0x1420b7f17: mov r9d, edx
    r9 = t77;

    // 0x1420b7f21: and r9d, ebx
    r9 = t78;

    // 0x1420b7f24: and r8d, ebx
    r8 = t79;

    // 0x1420b7f27: and esi, ebx
    rsi = t80;

    // 0x1420b7f29: mov ebx, edx
    rbx = t81;

    // 0x1420b7f2b: shr ebx, 0x13
    rbx = t82;

    // 0x1420b7f3f: adc r15w, bx
    r15 = t83;

    // 0x1420b7f43: sub r15d, edi
    r15 = t84;

    // 0x1420b7f46: shl r15d, 0x13
    r15 = t85;

    // 0x1420b7f4a: or r15d, esi
    r15 = t86;

    // 0x1420b7f57: mov r10, qword ptr [rbp - 0x80]
    r10 = v2807;

    // 0x1420b7f7b: imul rdx, rax
    rdx = v5120;

    // 0x1420b7fb7: mov rax, qword ptr [rbp - 0x20]
    rax = v3325;

    // 0x1420b7fbb: imul rax, r9
    rax = v5175;

    // 0x1420b7fbf: mov r8, rdx
    r8 = v5128;

    // 0x1420b7fdd: mov rax, r11
    rax = v4909;

    // 0x1420b7fe6: sub rax, rsi
    rax = v5239;

    // 0x1420b7fe9: mov rdx, rax
    rdx = v5247;

    // 0x1420b8001: add r8, rsi
    r8 = v5271;

    // 0x1420b8004: add r8, rax
    r8 = v5279;

    // 0x1420b800b: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3032;

    // 0x1420b800f: mov rcx, rdi
    rcx = v5306;

    // 0x1420b8020: mov rax, rcx
    rax = v5310;

    // 0x1420b8026: mov rsi, rax
    rsi = v5321;

    // 0x1420b8053: mov r9, rdx
    r9 = v5351;

    // 0x1420b8056: mov rdx, rax
    rdx = v5350;

    // 0x1420b8059: add rdx, rsi
    rdx = v5326;

    // 0x1420b808b: mov rsi, rdx
    rsi = v5359;

    // 0x1420b8098: mov rdi, rdx
    rdi = v5359;

    // 0x1420b80cd: mov rcx, rdx
    rcx = v5359;

    // 0x1420b811c: mov rax, qword ptr [rbp - 0xb0]
    rax = v4565;

    // 0x1420b8126: mov rcx, rdx
    rcx = v5687;

    // 0x1420b8139: imul rdx, qword ptr [rbp - 0x28]
    rdx = v5727;

    // 0x1420b8174: add rax, rsi
    rax = v5788;

    // 0x1420b8188: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4550;

    // 0x1420b818f: mov rdi, r14
    rdi = v5817;

    // 0x1420b8192: xor rdi, rax
    rdi = t87;

    // 0x1420b8195: imul rdi, rax
    rdi = t88;

    // 0x1420b8199: mov rcx, rdi
    rcx = v5828;

    // 0x1420b819c: shr rcx, 0x3c
    rcx = t89;

    // 0x1420b81a0: mov rsi, rdi
    rsi = v5828;

    // 0x1420b81a3: shr rsi, 0x20
    rsi = t90;

    // 0x1420b81a7: shr rsi, cl
    rsi = t91;

    // 0x1420b81b4: mov r8, r14
    r8 = v5817;

    // 0x1420b81b7: xor r8, rdx
    r8 = t92;

    // 0x1420b81ba: imul r8, rdx
    r8 = t93;

    // 0x1420b81be: mov rcx, r8
    rcx = v5868;

    // 0x1420b81c1: shr rcx, 0x3c
    rcx = t94;

    // 0x1420b81c5: mov r9, r8
    r9 = v5868;

    // 0x1420b81c8: shr r9, 0x20
    r9 = t95;

    // 0x1420b81cc: shr r9, cl
    r9 = t96;

    // 0x1420b81cf: xor rsi, rdi
    rsi = t97;

    // 0x1420b81d2: imul rsi, rax
    rsi = t98;

    // 0x1420b81d6: xor r9, r8
    r9 = t99;

    // 0x1420b81d9: imul r9, rdx
    r9 = t100;

    // 0x1420b81e7: mov rdi, r14
    rdi = v5817;

    // 0x1420b81ea: xor rdi, rdx
    rdi = t101;

    // 0x1420b81ed: imul rdi, rdx
    rdi = t102;

    // 0x1420b81f1: mov rcx, rdi
    rcx = v5930;

    // 0x1420b81f4: shr rcx, 0x3c
    rcx = t103;

    // 0x1420b81f8: mov rax, rdi
    rax = v5930;

    // 0x1420b81fb: shr rax, 0x20
    rax = t104;

    // 0x1420b81ff: shr rax, cl
    rax = t105;

    // 0x1420b8202: xor rax, rdi
    rax = t106;

    // 0x1420b8205: imul rax, rdx
    rax = t107;

    // 0x1420b8209: xor rax, rsi
    rax = t108;

    // 0x1420b8216: mov rdi, r14
    rdi = v5817;

    // 0x1420b8219: xor rdi, rdx
    rdi = t109;

    // 0x1420b821c: imul rdi, rdx
    rdi = t110;

    // 0x1420b8220: mov rcx, rdi
    rcx = v5988;

    // 0x1420b8223: shr rcx, 0x3c
    rcx = t111;

    // 0x1420b8227: mov r8, rdi
    r8 = v5988;

    // 0x1420b822a: shr r8, 0x20
    r8 = t112;

    // 0x1420b822e: shr r8, cl
    r8 = t113;

    // 0x1420b823b: xor rcx, rax
    rcx = t114;

    // 0x1420b823e: xor r8, rdi
    r8 = t115;

    // 0x1420b8241: imul r8, rdx
    r8 = t116;

    // 0x1420b8245: xor r8, rsi
    r8 = t117;

    // 0x1420b8252: xor rdx, r8
    rdx = t118;

    // 0x1420b8255: xor r9, rsi
    r9 = t119;

    // 0x1420b8266: add rax, r9
    rax = t120;

    // 0x1420b826b: or rdx, rcx
    rdx = t121;

    // 0x1420b826e: sete dil
    rdi = t122;

    // 0x1420b827c: mov r8, r14
    r8 = v5817;

    // 0x1420b827f: mov r12, r14
    r12 = v5817;

    // 0x1420b8282: xor r8, rdx
    r8 = t123;

    // 0x1420b8285: imul r8, rdx
    r8 = t124;

    // 0x1420b8289: mov rcx, r8
    rcx = v6110;

    // 0x1420b828c: shr rcx, 0x3c
    rcx = t125;

    // 0x1420b8290: mov r9, r8
    r9 = v6110;

    // 0x1420b8293: shr r9, 0x20
    r9 = t126;

    // 0x1420b8297: shr r9, cl
    r9 = t127;

    // 0x1420b829a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4923;

    // 0x1420b82a2: xor r9, r8
    r9 = t128;

    // 0x1420b82a5: imul r9, rdx
    r9 = t129;

    // 0x1420b82a9: xor r9, rsi
    r9 = t130;

    // 0x1420b82bc: sete r14b
    r14 = t131;

    // 0x1420b82ca: mov r8, qword ptr [rbp - 0x88]
    r8 = v2805;

    // 0x1420b82d8: mov rcx, r8
    rcx = v6196;

    // 0x1420b82df: mov r15, r8
    r15 = v6196;

    // 0x1420b82e9: and r14d, edi
    r14 = t132;

    // 0x1420b82f7: imul rax, r14
    rax = t133;

    // 0x1420b8309: sub rcx, rax
    rcx = t134;

    // 0x1420b830c: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3669;

    // 0x1420b8310: imul rcx, rsi
    rcx = v6268;

    // 0x1420b8314: add rcx, rax
    rcx = t135;

    // 0x1420b8317: mov rax, r15
    rax = v6244;

    // 0x1420b831a: sub rax, rcx
    rax = t136;

    // 0x1420b8327: add rdi, rax
    rdi = t137;

    // 0x1420b832a: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3975;

    // 0x1420b8335: add rdi, rcx
    rdi = v6282;

    // 0x1420b8342: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3032;

    // 0x1420b8346: mov rdx, rbx
    rdx = v6326;

    // 0x1420b8349: xor rdx, rax
    rdx = v6324;

    // 0x1420b8350: mov rcx, rdx
    rcx = v6337;

    // 0x1420b8357: mov r8, rdx
    r8 = v6337;

    // 0x1420b837a: sub rax, rdi
    rax = t138;

    // 0x1420b837d: mov r11, qword ptr [rbp - 0x60]
    r11 = v4385;

    // 0x1420b8385: sub r8, rdi
    r8 = t139;

    // 0x1420b8388: sub r8, rax
    r8 = v6411;

    // 0x1420b8395: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4031;

    // 0x1420b839c: xor r10, rdx
    r10 = t140;

    // 0x1420b839f: imul r10, rdx
    r10 = t141;

    // 0x1420b83a3: mov rcx, r10
    rcx = v6438;

    // 0x1420b83a6: shr rcx, 0x3c
    rcx = t142;

    // 0x1420b83aa: mov r9, r10
    r9 = v6438;

    // 0x1420b83ad: shr r9, 0x20
    r9 = t143;

    // 0x1420b83b1: shr r9, cl
    r9 = t144;

    // 0x1420b83be: add rcx, r8
    rcx = t145;

    // 0x1420b83c1: xor r9, r10
    r9 = t146;

    // 0x1420b83c4: imul r9, rdx
    r9 = t147;

    // 0x1420b83c8: xor r9, qword ptr [rbp - 0xe8]
    r9 = t148;

    // 0x1420b83cf: mov r10, qword ptr [rbp - 0x90]
    r10 = v4250;

    // 0x1420b83de: add rdx, rdi
    rdx = v6316;

    // 0x1420b83e1: sub r9, rdi
    r9 = t149;

    // 0x1420b83e4: sub r9, rax
    r9 = v6511;

    // 0x1420b83e7: sub r9, rcx
    r9 = v6519;

    // 0x1420b83f4: sub rax, rdx
    rax = t150;

    // 0x1420b83f7: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4398;

    // 0x1420b8402: sub r9, rax
    r9 = v6527;

    // 0x1420b840f: add rcx, r9
    rcx = t151;

    // 0x1420b8412: add rdx, qword ptr [rbp - 0x68]
    rdx = t152;

    // 0x1420b8416: add rdx, rax
    rdx = v6569;

    // 0x1420b8423: add rax, rdx
    rax = t153;

    // 0x1420b8426: mov r8, qword ptr [rbp - 0x70]
    r8 = v4367;

    // 0x1420b842e: add rax, rcx
    rax = v6587;

    // 0x1420b8435: mov eax, dword ptr [rbp - 0xa0]
    rax = t154;

    // 0x1420b843b: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4535;

    // 0x1420b8442: sub r9, rax
    r9 = t155;

    // 0x1420b8445: mov rcx, r14
    rcx = v6226;

    // 0x1420b8448: imul rcx, r9
    rcx = t156;

    // 0x1420b844c: add rax, rcx
    rax = t157;

    // 0x1420b844f: mov rdx, r12
    rdx = v6101;

    // 0x1420b8452: mov r14, r12
    r14 = v6101;

    // 0x1420b8455: sub rdx, rax
    rdx = t158;

    // 0x1420b8458: imul rdx, rsi
    rdx = v6651;

    // 0x1420b845c: add rcx, rdx
    rcx = t159;

    // 0x1420b845f: sub r9, rcx
    r9 = t160;

    // 0x1420b8462: mov rcx, rbx
    rcx = v6326;

    // 0x1420b8465: sub rcx, rax
    rcx = t161;

    // 0x1420b8468: add rax, rdx
    rax = t162;

    // 0x1420b846b: sub rcx, rdx
    rcx = t163;

    // 0x1420b846e: or r8, rdi
    r8 = v6545;

    // 0x1420b8475: mov rdx, r13
    rdx = v6310;

    // 0x1420b847c: add rax, rdx
    rax = v6689;

    // 0x1420b847f: sub rcx, rdx
    rcx = v6697;

    // 0x1420b8482: sub r9, rdx
    r9 = v6671;

    // 0x1420b8489: add rax, rcx
    rax = v6729;

    // 0x1420b848c: mov rdi, r9
    rdi = v6745;

    // 0x1420b848f: sub rdi, rcx
    rdi = v6765;

    // 0x1420b8492: mov rcx, r8
    rcx = v6705;

    // 0x1420b8495: or rcx, r10
    rcx = v6495;

    // 0x1420b84a0: add rdi, rax
    rdi = v6757;

    // 0x1420b84a3: mov r9, qword ptr [rbp - 0x40]
    r9 = v4591;

    // 0x1420b84a7: mov edx, r9d
    rdx = t164;

    // 0x1420b84af: and edx, esi
    rdx = t165;

    // 0x1420b84b6: mov ecx, r9d
    rcx = t166;

    // 0x1420b84b9: and ecx, eax
    rcx = t167;

    // 0x1420b84bb: add ecx, ecx
    rcx = t168;

    // 0x1420b84bd: add eax, r9d
    rax = t169;

    // 0x1420b84c0: and eax, esi
    rax = t170;

    // 0x1420b84c2: neg ecx
    rcx = t171;

    // 0x1420b84c4: lea r11d, [r9 + rcx]
    r11 = t172;

    // 0x1420b84c8: add r11d, 0x15882193
    r11 = t173;

    // 0x1420b84cf: and r11d, esi
    r11 = t174;

    // 0x1420b84d2: mov rcx, r9
    rcx = v6807;

    // 0x1420b84d5: shr rcx, 0x1f
    rcx = t175;

    // 0x1420b84d9: mov r8d, ecx
    r8 = t176;

    // 0x1420b84dc: and r8d, esi
    r8 = t177;

    // 0x1420b84df: mov r10, r9
    r10 = v6807;

    // 0x1420b84e2: mov rbx, r9
    rbx = v6807;

    // 0x1420b84e5: shr r10, 0x1e
    r10 = t178;

    // 0x1420b84e9: and r10d, 0x2f286e98
    r10 = t179;

    // 0x1420b84f6: seta r9b
    r9 = t180;

    // 0x1420b84fc: adc ecx, 0x1794374c
    rcx = t181;

    // 0x1420b8502: mov eax, ecx
    rax = t181;

    // 0x1420b8504: sub eax, r10d
    rax = t182;

    // 0x1420b8507: sub eax, r9d
    rax = t183;

    // 0x1420b850a: mov edx, eax
    rdx = t183;

    // 0x1420b850c: shl rax, 0x1f
    rax = t184;

    // 0x1420b8510: or r11, rax
    r11 = t185;

    // 0x1420b8513: and edx, esi
    rdx = t186;

    // 0x1420b8515: and ecx, esi
    rcx = t187;

    // 0x1420b8517: shr rbx, 0x3e
    rbx = t188;

    // 0x1420b851d: seta al
    rax = t189;

    // 0x1420b852a: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5287;

    // 0x1420b852e: mov r12, qword ptr [rbp - 0xc8]
    r12 = v5796;

    // 0x1420b8539: or r10d, r9d
    r10 = t190;

    // 0x1420b853c: neg r10d
    r10 = t191;

    // 0x1420b8546: sete dl
    rdx = t192;

    // 0x1420b8549: and r9b, dl
    r9 = t193;

    // 0x1420b854c: or r9b, al
    r9 = t194;

    // 0x1420b8552: mov r10, qword ptr [rbp - 0x98]
    r10 = v2673;

    // 0x1420b8559: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6601;

    // 0x1420b8564: adc bl, 0
    rbx = t195;

    // 0x1420b8567: sub bl, r9b
    rbx = t196;

    // 0x1420b8574: and r11, rax
    r11 = t197;

    // 0x1420b8577: add bl, 2
    rbx = t198;

    // 0x1420b857a: movzx eax, bl
    rax = t199;

    // 0x1420b857d: shl rax, 0x3e
    rax = t200;

    // 0x1420b8581: or r11, rax
    r11 = t201;

    // 0x1420b8584: mov rax, r11
    rax = v7167;

    // 0x1420b8587: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6226;

    // 0x1420b858b: imul rax, rbx
    rax = t202;

    // 0x1420b8599: imul rdx, rax
    rdx = t203;

    // 0x1420b85a7: imul r8, rax
    r8 = t204;

    // 0x1420b85ab: add rdx, r11
    rdx = t205;

    // 0x1420b85ae: sub r8, r11
    r8 = t206;

    // 0x1420b85b1: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4548;

    // 0x1420b85b8: add rcx, r8
    rcx = t207;

    // 0x1420b85bb: add r8, r14
    r8 = t208;

    // 0x1420b85dd: imul r11, rbx
    r11 = t209;

    // 0x1420b85eb: add rax, r11
    rax = t210;

    // 0x1420b85ee: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3669;

    // 0x1420b85f2: imul rax, rdi
    rax = v7258;

    // 0x1420b85fa: sub r11, rax
    r11 = t211;

    // 0x1420b8607: add rax, r11
    rax = t212;

    // 0x1420b8612: or r13, rdi
    r13 = v7266;

    // 0x1420b8615: mov rax, rcx
    rax = v7212;

    // 0x1420b8618: imul rax, r13
    rax = v7323;

    // 0x1420b861c: add rdx, rax
    rdx = t213;

    // 0x1420b861f: sub r8, rax
    r8 = t214;

    // 0x1420b8622: sub rcx, rax
    rcx = t215;

    // 0x1420b8625: mov rax, rcx
    rax = v7345;

    // 0x1420b862d: add rdx, r8
    rdx = v7329;

    // 0x1420b8630: sub rax, r8
    rax = v7353;

    // 0x1420b8638: add rax, rdx
    rax = v7359;

    // 0x1420b8649: mov r15, qword ptr [rbp - 0x80]
    r15 = v2807;

    // 0x1420b8650: mov rax, qword ptr [rbp - 0xa0]
    rax = v4578;

    // 0x1420b8657: sub rax, rcx
    rax = t216;

    // 0x1420b8664: add r8, rax
    r8 = t217;

    // 0x1420b8667: mov r14, rbx
    r14 = v7176;

    // 0x1420b866a: mov rax, qword ptr [rbp - 0xa8]
    rax = v4617;

    // 0x1420b8691: add rsi, r12
    rsi = v7439;

    // 0x1420b8694: mov r12, qword ptr [rbp - 0x100]
    r12 = v4465;

    // 0x1420b869f: or r12, rbx
    r12 = t218;

    // 0x1420b86a2: imul r12, r8
    r12 = t219;

    // 0x1420b86b3: add r8, r12
    r8 = t220;

    // 0x1420b86bd: mov rcx, rbx
    rcx = v7176;

    // 0x1420b86c0: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3032;

    // 0x1420b86d6: add r8, qword ptr [rbp - 0xf8]
    r8 = v4649;

    // 0x1420b86f5: mov rax, rdx
    rax = v7505;

    // 0x1420b86fc: add rax, r12
    rax = v7527;

    // 0x1420b86ff: add rax, qword ptr [rbp - 0x20]
    rax = v5687;

    // 0x1420b8703: imul rax, rdi
    rax = v7547;

    // 0x1420b8707: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4440;

    // 0x1420b870e: or rdi, qword ptr [rbp - 0x120]
    rdi = v4413;

    // 0x1420b871c: add rcx, r12
    rcx = v7527;

    // 0x1420b871f: add r8, rax
    r8 = v7555;

    // 0x1420b8725: mov r12, qword ptr [rbp - 0x90]
    r12 = v4250;

    // 0x1420b872c: or rdi, r12
    rdi = v7603;

    // 0x1420b8733: add rcx, r8
    rcx = v7587;

    // 0x1420b8752: mov rcx, rdx
    rcx = v7505;

    // 0x1420b8755: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4604;

    // 0x1420b875c: sub rdx, rcx
    rdx = v7657;

    // 0x1420b8765: or rax, r12
    rax = v7669;

    // 0x1420b8768: imul rax, rdx
    rax = v7659;

    // 0x1420b876c: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4630;

    // 0x1420b8773: sub rdx, rcx
    rdx = v7687;

    // 0x1420b8776: add rcx, rax
    rcx = v7683;

    // 0x1420b8779: sub rdx, rax
    rdx = t221;

    // 0x1420b877c: mov r15, qword ptr [rbp - 0x70]
    r15 = v6705;

    // 0x1420b8784: add rdx, rcx
    rdx = v7697;

    // 0x1420b878e: mov rax, qword ptr [rbp - 0x128]
    rax = v4501;

    // 0x1420b87bc: add rcx, rax
    rcx = v7753;

    // 0x1420b87bf: add rsi, rcx
    rsi = v7763;

    // 0x1420b87d3: imul rdx, rbx
    rdx = t222;

    // 0x1420b87d7: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2805;

    // 0x1420b87de: imul rbx, rsi
    rbx = t223;

    // 0x1420b87ec: imul rax, rbx
    rax = t224;

    // 0x1420b87fa: imul rcx, rbx
    rcx = t225;

    // 0x1420b87fe: add rax, rsi
    rax = t226;

    // 0x1420b8801: sub rcx, rsi
    rcx = t227;

    // 0x1420b8804: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4031;

    // 0x1420b880b: add rsi, rcx
    rsi = t228;

    // 0x1420b880e: add r8, rcx
    r8 = t229;

    // 0x1420b8811: imul r13, rsi
    r13 = v7832;

    // 0x1420b8815: sub r8, r13
    r8 = t230;

    // 0x1420b8822: add rcx, r8
    rcx = t231;

    // 0x1420b8825: add rax, r13
    rax = t232;

    // 0x1420b8828: sub rsi, r13
    rsi = t233;

    // 0x1420b882b: mov r8, qword ptr [rbp - 0x60]
    r8 = v4385;

    // 0x1420b8833: add rax, rcx
    rax = v7870;

    // 0x1420b8836: sub rsi, rcx
    rsi = v7878;

    // 0x1420b883e: add rsi, rax
    rsi = v7892;

    // 0x1420b8848: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4522;

    // 0x1420b884c: mov rax, qword ptr [rbp - 0x58]
    rax = v6377;

    // 0x1420b8853: sub rax, r9
    rax = v7935;

    // 0x1420b8856: mov rcx, rax
    rcx = v7943;

    // 0x1420b8870: add rcx, r9
    rcx = v7963;

    // 0x1420b8877: add rcx, rax
    rcx = v7965;

    // 0x1420b88b0: add rax, qword ptr [rbp - 0x28]
    rax = t234;

    // 0x1420b88bb: mov r9, qword ptr [rbp - 0x40]
    r9 = v7301;

    // 0x1420b88bf: sub r11, r9
    r11 = v7283;

    // 0x1420b88cc: add rax, r11
    rax = t235;

    // 0x1420b88d3: sub r11, rax
    r11 = v8053;

    // 0x1420b88e0: add rcx, r11
    rcx = t236;

    // 0x1420b88e7: sub r11, rcx
    r11 = v8075;

    // 0x1420b88f4: add rsi, r11
    rsi = t237;

    // 0x1420b88fb: add rdx, qword ptr [rbp - 0xb0]
    rdx = t238;

    // 0x1420b8902: add rdx, qword ptr [rbp - 0x48]
    rdx = t239;

    // 0x1420b8906: add rdx, r9
    rdx = v8127;

    // 0x1420b8909: add rdx, rax
    rdx = v8135;

    // 0x1420b890c: add rdx, rcx
    rdx = v8143;

    // 0x1420b890f: add rdx, rsi
    rdx = v8151;

    // 0x1420b891c: add rax, rdx
    rax = t240;

    // 0x1420b891f: add rax, qword ptr [rbp - 0x18]
    rax = t241;

    // 0x1420b8923: mov r12, r10
    r12 = v7097;

    // 0x1420b892d: pop rbp
    rbp = v2057;

    // 0x14039f2f7: mov rsp, r12
    rsp = v8185;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6799;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7379;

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
    r9 = v7484;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7616;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7719;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7738;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7771;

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
    rdx = v7912;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039f307: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t242;
    *(uint8_t*)0x7fff001fee4e = t243;
    *(uint8_t*)0x7fff001fee4d = t244;
    *(uint8_t*)0x7fff001fee4c = t245;
    *(uint8_t*)0x7fff001fee4b = t246;
    *(uint8_t*)0x7fff001fee4a = t247;
    *(uint8_t*)0x7fff001fee49 = t248;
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
    *(uint8_t*)0x7fff001fee77 = t249;
    *(uint8_t*)0x7fff001fee76 = t250;
    *(uint8_t*)0x7fff001fee75 = t251;
    *(uint8_t*)0x7fff001fee74 = t252;
    *(uint8_t*)0x7fff001fee73 = t253;
    *(uint8_t*)0x7fff001fee72 = t254;
    *(uint8_t*)0x7fff001fee71 = t255;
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
    *(uint8_t*)0x7fff001fee97 = t256;
    *(uint8_t*)0x7fff001fee96 = t257;
    *(uint8_t*)0x7fff001fee95 = t258;
    *(uint8_t*)0x7fff001fee94 = t259;
    *(uint8_t*)0x7fff001fee93 = t260;
    *(uint8_t*)0x7fff001fee92 = t261;
    *(uint8_t*)0x7fff001fee91 = t262;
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
    *(uint8_t*)0x7fff001feecf = t263;
    *(uint8_t*)0x7fff001feece = t264;
    *(uint8_t*)0x7fff001feecd = t265;
    *(uint8_t*)0x7fff001feecc = t266;
    *(uint8_t*)0x7fff001feecb = t267;
    *(uint8_t*)0x7fff001feeca = t268;
    *(uint8_t*)0x7fff001feec9 = t269;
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
    *(uint8_t*)0x7fff001fee27 = t270;
    *(uint8_t*)0x7fff001fee26 = t271;
    *(uint8_t*)0x7fff001fee25 = t272;
    *(uint8_t*)0x7fff001fee24 = t273;
    *(uint8_t*)0x7fff001fee23 = t274;
    *(uint8_t*)0x7fff001fee22 = t275;
    *(uint8_t*)0x7fff001fee21 = t276;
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
    *(uint8_t*)0x7fff001fef2f = t277;
    *(uint8_t*)0x7fff001fef2e = t278;
    *(uint8_t*)0x7fff001fef2d = t279;
    *(uint8_t*)0x7fff001fef2c = t280;
    *(uint8_t*)0x7fff001fef2b = t281;
    *(uint8_t*)0x7fff001fef2a = t282;
    *(uint8_t*)0x7fff001fef29 = t283;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t284;
    *(uint8_t*)0x7fff001fef3e = t285;
    *(uint8_t*)0x7fff001fef3d = t286;
    *(uint8_t*)0x7fff001fef3c = t287;
    *(uint8_t*)0x7fff001fef3b = t288;
    *(uint8_t*)0x7fff001fef3a = t289;
    *(uint8_t*)0x7fff001fef39 = t290;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t291;
    *(uint8_t*)0x7fff001fef46 = t292;
    *(uint8_t*)0x7fff001fef45 = t293;
    *(uint8_t*)0x7fff001fef44 = t294;
    *(uint8_t*)0x7fff001fef43 = t295;
    *(uint8_t*)0x7fff001fef42 = t296;
    *(uint8_t*)0x7fff001fef41 = t297;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t298;
    *(uint8_t*)0x7fff001fef66 = t299;
    *(uint8_t*)0x7fff001fef65 = t300;
    *(uint8_t*)0x7fff001fef64 = t301;
    *(uint8_t*)0x7fff001fef63 = t302;
    *(uint8_t*)0x7fff001fef62 = t303;
    *(uint8_t*)0x7fff001fef61 = t304;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t305;
    *(uint8_t*)0x7fff001fef96 = t306;
    *(uint8_t*)0x7fff001fef95 = t307;
    *(uint8_t*)0x7fff001fef94 = t308;
    *(uint8_t*)0x7fff001fef93 = t309;
    *(uint8_t*)0x7fff001fef92 = t310;
    *(uint8_t*)0x7fff001fef91 = t311;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t312;
    *(uint8_t*)0x7fff001fef9e = t313;
    *(uint8_t*)0x7fff001fef9d = t314;
    *(uint8_t*)0x7fff001fef9c = t315;
    *(uint8_t*)0x7fff001fef9b = t316;
    *(uint8_t*)0x7fff001fef9a = t317;
    *(uint8_t*)0x7fff001fef99 = t318;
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
    *(uint8_t*)0x7fff001fefb7 = t319;
    *(uint8_t*)0x7fff001fefb6 = t320;
    *(uint8_t*)0x7fff001fefb5 = t321;
    *(uint8_t*)0x7fff001fefb4 = t322;
    *(uint8_t*)0x7fff001fefb3 = t323;
    *(uint8_t*)0x7fff001fefb2 = t324;
    *(uint8_t*)0x7fff001fefb1 = t325;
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

    // 0x1404526d0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141aa30b9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141aa30c7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141aa30dc: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1420b7828: push rbp
    *(uint8_t*)0x7fff001fee37 = t298;
    *(uint8_t*)0x7fff001fee36 = t299;
    *(uint8_t*)0x7fff001fee35 = t300;
    *(uint8_t*)0x7fff001fee34 = t301;
    *(uint8_t*)0x7fff001fee33 = t302;
    *(uint8_t*)0x7fff001fee32 = t303;
    *(uint8_t*)0x7fff001fee31 = t304;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1420b7853: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2822;

    // 0x1420b7859: cmp r15d, 0x1c
    *(bytes<0>*)<sym> = 0x400;

    // 0x1420b7873: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2883;

    // 0x1420b7877: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0xc000;

    // 0x1420b78a7: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4f4b87ec696739f0;

    // 0x1420b78bb: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2979;

    // 0x1420b78ce: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfb245f7703d54432;

    // 0x1420b78dc: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3015;

    // 0x1420b7955: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3032;

    // 0x1420b797b: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3117;

    // 0x1420b79d0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b79dd: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3325;

    // 0x1420b79ed: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa37071b507bcbb3e;

    // 0x1420b79f3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3360;

    // 0x1420b7a69: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x1420b7a95: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3460;

    // 0x1420b7aeb: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2994;

    // 0x1420b7af1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3669;

    // 0x1420b7b38: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x1420b7bf2: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3975;

    // 0x1420b7bff: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x90;
    *(uint8_t*)0x7fff001fedb6 = 0x7b;
    *(uint8_t*)0x7fff001fedb5 = 0x54;
    *(uint8_t*)0x7fff001fedb4 = 0x7a;
    *(uint8_t*)0x7fff001fedb3 = 0x44;
    *(uint8_t*)0x7fff001fedb2 = 0xcc;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2807;

    // 0x1420b7c7f: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t326;
    *(uint8_t*)0x7fff001fed7e = t327;
    *(uint8_t*)0x7fff001fed7d = t328;
    *(uint8_t*)0x7fff001fed7c = t329;
    *(uint8_t*)0x7fff001fed7b = t330;
    *(uint8_t*)0x7fff001fed7a = t331;
    *(uint8_t*)0x7fff001fed79 = t332;
    *(uint64_t*)0x7fff001fed78 = v4031;

    // 0x1420b7cb5: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = t333;
    *(uint8_t*)0x7fff001fed4e = t334;
    *(uint8_t*)0x7fff001fed4d = t335;
    *(uint8_t*)0x7fff001fed4c = t336;
    *(uint8_t*)0x7fff001fed4b = t337;
    *(uint8_t*)0x7fff001fed4a = t338;
    *(uint8_t*)0x7fff001fed49 = t339;
    *(uint64_t*)0x7fff001fed48 = v4080;

    // 0x1420b7ccc: or esi, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t340;

    // 0x1420b7cd1: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4250;

    // 0x1420b7d22: cmp r14, rcx
    *(bytes<0>*)<sym> = t341;

    // 0x1420b7d36: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v4367;

    // 0x1420b7d3d: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4385;

    // 0x1420b7d45: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4398;

    // 0x1420b7d52: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4413;

    // 0x1420b7d63: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4440;

    // 0x1420b7d70: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4465;

    // 0x1420b7da1: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4501;

    // 0x1420b7dbb: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x77;
    *(uint8_t*)0x7fff001fedce = 0xff;
    *(uint8_t*)0x7fff001fedcd = 0xda;
    *(uint8_t*)0x7fff001fedcc = 0x15;
    *(uint8_t*)0x7fff001fedcb = 0x41;
    *(uint8_t*)0x7fff001fedca = 0xf;
    *(uint8_t*)0x7fff001fedc9 = 0x11;
    *(uint64_t*)0x7fff001fedc8 = v4522;

    // 0x1420b7dc3: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t342;
    *(uint8_t*)0x7fff001fed5e = t343;
    *(uint8_t*)0x7fff001fed5d = t344;
    *(uint8_t*)0x7fff001fed5c = t345;
    *(uint8_t*)0x7fff001fed5b = t346;
    *(uint8_t*)0x7fff001fed5a = t347;
    *(uint8_t*)0x7fff001fed59 = t348;
    *(uint64_t*)0x7fff001fed58 = v4535;

    // 0x1420b7dd5: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t349;
    *(uint8_t*)0x7fff001fed76 = t350;
    *(uint8_t*)0x7fff001fed75 = t351;
    *(uint8_t*)0x7fff001fed74 = t352;
    *(uint8_t*)0x7fff001fed73 = t353;
    *(uint8_t*)0x7fff001fed72 = t354;
    *(uint8_t*)0x7fff001fed71 = t355;
    *(uint64_t*)0x7fff001fed70 = v4550;

    // 0x1420b7dea: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v4565;

    // 0x1420b7df8: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t356;
    *(uint8_t*)0x7fff001fed96 = t357;
    *(uint8_t*)0x7fff001fed95 = t358;
    *(uint8_t*)0x7fff001fed94 = t359;
    *(uint8_t*)0x7fff001fed93 = t360;
    *(uint8_t*)0x7fff001fed92 = t361;
    *(uint8_t*)0x7fff001fed91 = t362;
    *(uint64_t*)0x7fff001fed90 = v4578;

    // 0x1420b7e06: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t363;
    *(uint8_t*)0x7fff001fedf6 = t364;
    *(uint8_t*)0x7fff001fedf5 = t365;
    *(uint8_t*)0x7fff001fedf4 = t366;
    *(uint8_t*)0x7fff001fedf3 = t367;
    *(uint8_t*)0x7fff001fedf2 = t368;
    *(uint8_t*)0x7fff001fedf1 = t369;
    *(uint64_t*)0x7fff001fedf0 = v4591;

    // 0x1420b7e11: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t370;
    *(uint8_t*)0x7fff001fed2e = t371;
    *(uint8_t*)0x7fff001fed2d = t372;
    *(uint8_t*)0x7fff001fed2c = t373;
    *(uint8_t*)0x7fff001fed2b = t374;
    *(uint8_t*)0x7fff001fed2a = t375;
    *(uint8_t*)0x7fff001fed29 = t376;
    *(uint64_t*)0x7fff001fed28 = v4604;

    // 0x1420b7e1f: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4617;

    // 0x1420b7e2d: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x42;
    *(uint8_t*)0x7fff001fed26 = 0xac;
    *(uint8_t*)0x7fff001fed25 = 0xfb;
    *(uint8_t*)0x7fff001fed24 = 0x86;
    *(uint8_t*)0x7fff001fed23 = 0x29;
    *(uint8_t*)0x7fff001fed22 = 0x3c;
    *(uint8_t*)0x7fff001fed21 = 0xd6;
    *(uint64_t*)0x7fff001fed20 = v4630;

    // 0x1420b7e48: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4649;

    // 0x1420b7e78: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b7e80: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b7eaa: cmp r13d, 0x20
    *(bytes<0>*)<sym> = 0x400;

    // 0x1420b7ec2: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0xc000;

    // 0x1420b7eff: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4923;

    // 0x1420b7f0c: lea esi, [r15 + rdx]
    *(bytes<0>*)<sym> = t377;

    // 0x1420b7f17: mov r9d, edx
    *(bytes<0>*)<sym> = t377;

    // 0x1420b7f1a: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t378;
    *(uint8_t*)0x7fff001fed46 = t379;
    *(uint8_t*)0x7fff001fed45 = t380;
    *(uint8_t*)0x7fff001fed44 = t381;
    *(uint8_t*)0x7fff001fed43 = t382;
    *(uint8_t*)0x7fff001fed42 = t383;
    *(uint8_t*)0x7fff001fed41 = t384;
    *(uint64_t*)0x7fff001fed40 = v4548;

    // 0x1420b7f21: and r9d, ebx
    *(bytes<0>*)<sym> = t385;

    // 0x1420b7f24: and r8d, ebx
    *(bytes<0>*)<sym> = t386;

    // 0x1420b7f27: and esi, ebx
    *(bytes<0>*)<sym> = t386;

    // 0x1420b7f29: mov ebx, edx
    *(bytes<0>*)<sym> = t377;

    // 0x1420b7f2b: shr ebx, 0x13
    *(bytes<0>*)<sym> = t387;

    // 0x1420b7f35: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b7f3c: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b7f43: sub r15d, edi
    *(bytes<0>*)<sym> = t388;

    // 0x1420b7f46: shl r15d, 0x13
    *(bytes<0>*)<sym> = t389;

    // 0x1420b7f4a: or r15d, esi
    *(bytes<0>*)<sym> = t390;

    // 0x1420b7f89: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xfb245f7703d54431;

    // 0x1420b8007: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0xe7;
    *(uint8_t*)0x7fff001fedfe = 0xc5;
    *(uint8_t*)0x7fff001fedfd = 0x6c;
    *(uint8_t*)0x7fff001fedfc = 0x66;
    *(uint8_t*)0x7fff001fedfb = 0x36;
    *(uint8_t*)0x7fff001fedfa = 0x5b;
    *(uint8_t*)0x7fff001fedf9 = 0x7a;
    *(uint64_t*)0x7fff001fedf8 = v5287;

    // 0x1420b80a7: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b80ad: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x7c8ba93;

    // 0x1420b80e4: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b80f6: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x39f73d6;

    // 0x1420b8118: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0xb4;
    *(uint8_t*)0x7fff001fee16 = 0x73;
    *(uint8_t*)0x7fff001fee15 = 0xee;
    *(uint8_t*)0x7fff001fee14 = 0x7a;
    *(uint8_t*)0x7fff001fee13 = 0xc7;
    *(uint8_t*)0x7fff001fee12 = 0xc8;
    *(uint8_t*)0x7fff001fee11 = 0xba;
    *(uint64_t*)0x7fff001fee10 = v5687;

    // 0x1420b8177: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xb4;
    *(uint8_t*)0x7fff001fed6e = 0x73;
    *(uint8_t*)0x7fff001fed6d = 0xee;
    *(uint8_t*)0x7fff001fed6c = 0x7a;
    *(uint8_t*)0x7fff001fed6b = 0xc7;
    *(uint8_t*)0x7fff001fed6a = 0xc8;
    *(uint8_t*)0x7fff001fed69 = 0xba;
    *(uint64_t*)0x7fff001fed68 = v5796;

    // 0x1420b8258: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t391;
    *(uint8_t*)0x7fff001fee0e = t392;
    *(uint8_t*)0x7fff001fee0d = t393;
    *(uint8_t*)0x7fff001fee0c = t394;
    *(uint8_t*)0x7fff001fee0b = t395;
    *(uint8_t*)0x7fff001fee0a = t396;
    *(uint8_t*)0x7fff001fee09 = t397;
    *(uint64_t*)0x7fff001fee08 = v6053;

    // 0x1420b829e: mov dword ptr [rcx + r13], r15d
    *(uint8_t*)0x7fff001fed03 = t398;
    *(uint8_t*)0x7fff001fed02 = t399;
    *(uint8_t*)0x7fff001fed01 = t400;
    *(uint8_t*)0x7fff001fed00 = t401;
    *(uint32_t*)0x7fff001fed00 = v5082;

    // 0x1420b82b9: cmp r9, rcx
    *(bytes<0>*)<sym> = t402;

    // 0x1420b82e9: and r14d, edi
    *(bytes<0>*)<sym> = t403;

    // 0x1420b82fb: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t404;
    *(uint8_t*)0x7fff001fee26 = t405;
    *(uint8_t*)0x7fff001fee25 = t406;
    *(uint8_t*)0x7fff001fee24 = t407;
    *(uint8_t*)0x7fff001fee23 = t408;
    *(uint8_t*)0x7fff001fee22 = t409;
    *(uint8_t*)0x7fff001fee21 = t410;
    *(uint64_t*)0x7fff001fee20 = v6226;

    // 0x1420b836c: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0xf9;
    *(uint8_t*)0x7fff001fedde = 0x92;
    *(uint8_t*)0x7fff001feddd = 0x77;
    *(uint8_t*)0x7fff001feddc = 0x9e;
    *(uint8_t*)0x7fff001feddb = 0xe9;
    *(uint8_t*)0x7fff001fedda = 0x1a;
    *(uint8_t*)0x7fff001fedd9 = 0x91;
    *(uint64_t*)0x7fff001fedd8 = v6377;

    // 0x1420b8431: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t411;
    *(uint8_t*)0x7fff001fee1e = t412;
    *(uint8_t*)0x7fff001fee1d = t413;
    *(uint8_t*)0x7fff001fee1c = t414;
    *(uint8_t*)0x7fff001fee1b = t415;
    *(uint8_t*)0x7fff001fee1a = t416;
    *(uint8_t*)0x7fff001fee19 = t417;
    *(uint64_t*)0x7fff001fee18 = v6601;

    // 0x1420b8435: mov eax, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t418;

    // 0x1420b8471: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6705;

    // 0x1420b8498: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6777;

    // 0x1420b84a7: mov edx, r9d
    *(bytes<0>*)<sym> = t419;

    // 0x1420b84af: and edx, esi
    *(bytes<0>*)<sym> = t420;

    // 0x1420b84b6: mov ecx, r9d
    *(bytes<0>*)<sym> = t419;

    // 0x1420b84b9: and ecx, eax
    *(bytes<0>*)<sym> = t421;

    // 0x1420b84bb: add ecx, ecx
    *(bytes<0>*)<sym> = t422;

    // 0x1420b84bd: add eax, r9d
    *(bytes<0>*)<sym> = t423;

    // 0x1420b84c0: and eax, esi
    *(bytes<0>*)<sym> = t424;

    // 0x1420b84c2: neg ecx
    *(bytes<0>*)<sym> = t425;

    // 0x1420b84c4: lea r11d, [r9 + rcx]
    *(bytes<0>*)<sym> = t426;

    // 0x1420b84c8: add r11d, 0x15882193
    *(bytes<0>*)<sym> = t427;

    // 0x1420b84cf: and r11d, esi
    *(bytes<0>*)<sym> = t428;

    // 0x1420b84d9: mov r8d, ecx
    *(bytes<0>*)<sym> = t429;

    // 0x1420b84dc: and r8d, esi
    *(bytes<0>*)<sym> = t430;

    // 0x1420b84e9: and r10d, 0x2f286e98
    *(bytes<0>*)<sym> = t431;

    // 0x1420b84f3: cmp r11d, eax
    *(bytes<0>*)<sym> = t432;

    // 0x1420b84fa: cmp eax, edx
    *(bytes<0>*)<sym> = t433;

    // 0x1420b84fc: adc ecx, 0x1794374c
    *(bytes<0>*)<sym> = t434;

    // 0x1420b8504: sub eax, r10d
    *(bytes<0>*)<sym> = t435;

    // 0x1420b8507: sub eax, r9d
    *(bytes<0>*)<sym> = t436;

    // 0x1420b8513: and edx, esi
    *(bytes<0>*)<sym> = t437;

    // 0x1420b8515: and ecx, esi
    *(bytes<0>*)<sym> = t438;

    // 0x1420b851b: cmp edx, ecx
    *(bytes<0>*)<sym> = t439;

    // 0x1420b8535: mov qword ptr [rdx + rsi], r12
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v7036;

    // 0x1420b8539: or r10d, r9d
    *(bytes<0>*)<sym> = t440;

    // 0x1420b853c: neg r10d
    *(bytes<0>*)<sym> = t441;

    // 0x1420b853f: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = t442;

    // 0x1420b854f: cmp ecx, r8d
    *(bytes<0>*)<sym> = t443;

    // 0x1420b855d: mov qword ptr [r10], rcx
    *(uint8_t*)0x7fff001fee47 = t444;
    *(uint8_t*)0x7fff001fee46 = t445;
    *(uint8_t*)0x7fff001fee45 = t446;
    *(uint8_t*)0x7fff001fee44 = t447;
    *(uint8_t*)0x7fff001fee43 = t448;
    *(uint8_t*)0x7fff001fee42 = t449;
    *(uint8_t*)0x7fff001fee41 = t450;
    *(uint64_t*)0x7fff001fee40 = v7099;

    // 0x1420b8560: mov qword ptr [r10 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t451;
    *(uint8_t*)0x7fff001fee4e = t452;
    *(uint8_t*)0x7fff001fee4d = t453;
    *(uint8_t*)0x7fff001fee4c = t454;
    *(uint8_t*)0x7fff001fee4b = t455;
    *(uint8_t*)0x7fff001fee4a = t456;
    *(uint8_t*)0x7fff001fee49 = t457;
    *(uint64_t*)0x7fff001fee48 = v6799;

    // 0x1420b857a: movzx eax, bl
    *(bytes<0>*)<sym> = t458;
    *(bytes<0>*)<sym> = t459;

    // 0x1420b85f6: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t460;
    *(uint8_t*)0x7fff001fedee = t461;
    *(uint8_t*)0x7fff001feded = t462;
    *(uint8_t*)0x7fff001fedec = t463;
    *(uint8_t*)0x7fff001fedeb = t464;
    *(uint8_t*)0x7fff001fedea = t465;
    *(uint8_t*)0x7fff001fede9 = t466;
    *(uint64_t*)0x7fff001fede8 = v7268;

    // 0x1420b860e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7301;

    // 0x1420b863b: mov qword ptr [r10 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t467;
    *(uint8_t*)0x7fff001fee76 = t468;
    *(uint8_t*)0x7fff001fee75 = t469;
    *(uint8_t*)0x7fff001fee74 = t470;
    *(uint8_t*)0x7fff001fee73 = t471;
    *(uint8_t*)0x7fff001fee72 = t472;
    *(uint8_t*)0x7fff001fee71 = t473;
    *(uint64_t*)0x7fff001fee70 = v7379;

    // 0x1420b86b6: mov qword ptr [r10 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t474;
    *(uint8_t*)0x7fff001fef2e = t475;
    *(uint8_t*)0x7fff001fef2d = t476;
    *(uint8_t*)0x7fff001fef2c = t477;
    *(uint8_t*)0x7fff001fef2b = t478;
    *(uint8_t*)0x7fff001fef2a = t479;
    *(uint8_t*)0x7fff001fef29 = t480;
    *(uint64_t*)0x7fff001fef28 = v7484;

    // 0x1420b8736: mov qword ptr [r10 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0xb4;
    *(uint8_t*)0x7fff001fef36 = 0x73;
    *(uint8_t*)0x7fff001fef35 = 0xee;
    *(uint8_t*)0x7fff001fef34 = 0x7a;
    *(uint8_t*)0x7fff001fef33 = 0xc7;
    *(uint8_t*)0x7fff001fef32 = 0xc8;
    *(uint8_t*)0x7fff001fef31 = 0xba;
    *(uint64_t*)0x7fff001fef30 = v7616;

    // 0x1420b8787: mov qword ptr [r10 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t481;
    *(uint8_t*)0x7fff001fef46 = t482;
    *(uint8_t*)0x7fff001fef45 = t483;
    *(uint8_t*)0x7fff001fef44 = t484;
    *(uint8_t*)0x7fff001fef43 = t485;
    *(uint8_t*)0x7fff001fef42 = t486;
    *(uint8_t*)0x7fff001fef41 = t487;
    *(uint64_t*)0x7fff001fef40 = v7719;

    // 0x1420b8795: mov qword ptr [r10 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7738;

    // 0x1420b87c2: mov qword ptr [r10 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7771;

    // 0x1420b8841: mov qword ptr [r10 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t488;
    *(uint8_t*)0x7fff001fefb6 = t489;
    *(uint8_t*)0x7fff001fefb5 = t490;
    *(uint8_t*)0x7fff001fefb4 = t491;
    *(uint8_t*)0x7fff001fefb3 = t492;
    *(uint8_t*)0x7fff001fefb2 = t493;
    *(uint8_t*)0x7fff001fefb1 = t494;
    *(uint64_t*)0x7fff001fefb0 = v7912;

    // 0x1420b887a: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xeb;
    *(uint8_t*)0x7fff001fefde = 0x92;
    *(uint8_t*)0x7fff001fefdd = 0x11;
    *(uint8_t*)0x7fff001fefdc = 0x14;
    *(uint8_t*)0x7fff001fefdb = 0xa5;
    *(uint8_t*)0x7fff001fefda = 0x4e;
    *(uint8_t*)0x7fff001fefd9 = 0x45;
    *(uint64_t*)0x7fff001fefd8 = v7977;

    // 0x1420b888b: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x4d;
    *(uint8_t*)0x7fff001fefe6 = 0xcf;
    *(uint8_t*)0x7fff001fefe5 = 0x6c;
    *(uint8_t*)0x7fff001fefe4 = 0xfc;
    *(uint8_t*)0x7fff001fefe3 = 0x6d;
    *(uint8_t*)0x7fff001fefe2 = 0xcb;
    *(uint8_t*)0x7fff001fefe1 = 0xd8;
    *(uint64_t*)0x7fff001fefe0 = v7996;

    // 0x1420b889c: mov qword ptr [r10 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x5a;
    *(uint8_t*)0x7fff001fefee = 0x8c;
    *(uint8_t*)0x7fff001fefed = 0x1d;
    *(uint8_t*)0x7fff001fefec = 0x3e;
    *(uint8_t*)0x7fff001fefeb = 0x6f;
    *(uint8_t*)0x7fff001fefea = 0x15;
    *(uint8_t*)0x7fff001fefe9 = 0xc3;
    *(uint64_t*)0x7fff001fefe8 = v8009;

    // 0x1420b88b4: mov qword ptr [r10 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t495;
    *(uint8_t*)0x7fff001feff6 = t496;
    *(uint8_t*)0x7fff001feff5 = t497;
    *(uint8_t*)0x7fff001feff4 = t498;
    *(uint8_t*)0x7fff001feff3 = t499;
    *(uint8_t*)0x7fff001feff2 = t500;
    *(uint8_t*)0x7fff001feff1 = t501;
    *(uint64_t*)0x7fff001feff0 = v8032;

    // 0x14039f2fa: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xf2;
    *(uint64_t*)0x7fff001fee38 = 0x14039f2ff;

    // 0x14039f307: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xf3;
    *(uint64_t*)0x7fff001feff8 = 0x14039f30b;

    // 0xb473ee7ac7c8d115: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = 0xe6;
```
