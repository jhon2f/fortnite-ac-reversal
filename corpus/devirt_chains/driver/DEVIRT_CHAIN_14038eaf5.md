# Devirtualized pseudocode — chain driver_14038eaf5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038eaf5` |
| seed | `0xf844e4b5049753b4` |
| insns_emulated | `10000` |
| expected_insns | `1019` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x39b4ac95fc78d2aa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 965 |
| raw mem_writes | 18926 |
| stmts after lifting | 19891 |
| constant-only writes before fold | 19014 |
| constant-only writes after fold  | 19014 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 18449 |
| CSE duplicate RHS avoided | 25 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.48 |

## Final register state (meta.final_regs)

```
   rax = 0x39b4ac95fc788cfc
   rcx = 0x0
   rdx = 0x10
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x39b4ac95fc78d2ac
```

## CSE common sub-expressions

```
    t1 = (v2902 * v2792)
    t2 = (v2929 ^ v2927)
    t3 = (v2931 * v2927)
    t4 = (v2942 >> 0x3c)
    t5 = (v2951 >> 0x20)
    t6 = (v2953 >> (zext<64>(extract<7:0>(v2944)) & 0x3f))
    t7 = (v2960 ^ v2938)
    t8 = (v2967 * v2927)
    t9 = (v2982 ^ v2980)
   t10 = (v2984 * v2980)
   t11 = (v2995 >> 0x3c)
   t12 = (v3004 >> 0x20)
   t13 = (v3006 >> (zext<64>(extract<7:0>(v2997)) & 0x3f))
   t14 = (v3013 ^ v2991)
   t15 = (v3020 * v2980)
   t16 = (v3027 ^ v2978)
   t17 = (v3040 ^ v3031)
   t18 = (v3051 ^ v3049)
   t19 = (v3053 * v3049)
   t20 = (v3064 >> 0x3c)
   t21 = (v3073 >> 0x20)
   t22 = (v3075 >> (zext<64>(extract<7:0>(v3066)) & 0x3f))
   t23 = (v3082 ^ v3060)
   t24 = (v3089 * v3049)
   t25 = (v3096 ^ v3038)
   t26 = (v3118 ^ v3100)
   t27 = (v3120 | v3042)
   t28 = concat(0x0, ((v3139 == 1) ? 0x1 : 0x0))
   t29 = (v3145 ^ v3143)
   t30 = (v3147 * v3143)
   t31 = (v3158 >> 0x3c)
   t32 = (v3167 >> 0x20)
   t33 = (v3169 >> (zext<64>(extract<7:0>(v3160)) & 0x3f))
   t34 = (v3176 ^ v3154)
   t35 = (v3183 * v3143)
   t36 = (v3190 ^ v3038)
   t37 = concat(0x0, ((v3209 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3215)
   t39 = zext<?>(v3881)
   t40 = zext<?>(v3884)
   t41 = zext<?>(v3892)
   t42 = zext<?>(v3895)
   t43 = zext<?>(v3903)
   t44 = zext<?>(v3906)
   t45 = zext<?>(v3915)
   t46 = (v3932 >> 0x1e)
   t47 = zext<?>(v3941)
   t48 = zext<?>(v3944)
   t49 = concat(0x0, (((~(v3963) & ~(v3967)) == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v3971)
   t51 = zext<?>(v3980)
   t52 = zext<?>(v3985)
   t53 = concat(0x0, ((v4002 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v4010)
   t55 = (v4019 << 0x1e)
   t56 = (v3916 | v4021)
   t57 = (v4042 >> 0x3c)
   t58 = concat(0x0, extract<7:0>(v4044))
   t59 = concat(extract<63:8>(v3986), (((~(v4061) & ~(v4065)) == 1) ? 0x1 : 0x0))
   t60 = concat(extract<63:8>(v3972), ((v4074 == 1) ? 0x1 : 0x0))
   t61 = concat(0x0, ((((~(v3963) & ~(v3967)) == 1) ? 0x1 : 0x0) & ((v4074 == 1) ? 0x1 : 0x0)))
   t62 = concat(0x0, (((((~(v3963) & ~(v3967)) == 1) ? 0x1 : 0x0) & ((v4074 == 1) ? 0x1 : 0x0)) | (((~(v4061) & ~(v4065)) == 1) ? 0x1 : 0x0)))
   t63 = concat(extract<63:8>(v3972), ((v4097 == 1) ? 0x1 : 0x0))
   t64 = concat(0x0, (((v4002 == 1) ? 0x1 : 0x0) & ((v4097 == 1) ? 0x1 : 0x0)))
   t65 = concat(0x0, ((((v4002 == 1) ? 0x1 : 0x0) & ((v4097 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4044)))
   t66 = concat(0x0, (((((v4002 == 1) ? 0x1 : 0x0) & ((v4097 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4044)) + (((((~(v3963) & ~(v3967)) == 1) ? 0x1 : 0x0) & ((v4074 == 1) ? 0x1 : 0x0)) | (((~(v4061) & ~(v4065)) == 1) ? 0x1 : 0x0))))
   t67 = zext<?>(v4125)
   t68 = (v4126 << 0x3c)
   t69 = (v4028 & v4135)
   t70 = (v4137 - v4144)
   t71 = (v4146 + v4128)
   t72 = zext<?>(v4214)
   t73 = zext<?>(v4219)
   t74 = zext<?>(v4227)
   t75 = zext<?>(v4230)
   t76 = zext<?>(v4239)
   t77 = zext<?>(v4283)
   t78 = zext<?>(v4294)
   t79 = concat(0x0, ((v4311 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v4319)
   t81 = (v4328 << 0x1e)
   t82 = (v4240 | v4330)
   t83 = concat(extract<63:8>(v3945), 0x0)
   t84 = concat(extract<63:8>(v4295), 0x1)
   t85 = concat(extract<63:8>(v3945), ((v4397 == 1) ? 0x1 : 0x0))
   t86 = concat(0x0, (((v4311 == 1) ? 0x1 : 0x0) & ((v4397 == 1) ? 0x1 : 0x0)))
   t87 = concat(0x0, ((((v4311 == 1) ? 0x1 : 0x0) & ((v4397 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4044)))
   t88 = zext<?>(v4425)
   t89 = (v4426 << 0x3c)
   t90 = (v4337 & v4435)
   t91 = (v4437 - v4444)
   t92 = (v4446 + v4428)
   t93 = concat(extract<63:8>(v4320), 0x0)
   t94 = (v4911 * v4941)
   t95 = (v4949 + v4943)
   t96 = (v4957 - v4973)
   t97 = (v5040 * v4941)
   t98 = (v5056 + v5048)
   t99 = (v5217 * v5060)
  t100 = (v5229 + v5225)
  t101 = (v5237 - v5245)
  t102 = (v5257 + v5249)
  t103 = (v5646 * v3860)
  t104 = (v5654 ^ v5652)
  t105 = (v5656 * v5652)
  t106 = (v5667 >> 0x3c)
  t107 = (v5676 >> 0x20)
  t108 = (v5678 >> (zext<64>(extract<7:0>(v5669)) & 0x3f))
  t109 = (v5685 ^ v5663)
  t110 = (v5700 * v5652)
  t111 = (v5713 ^ v5711)
  t112 = (v5715 * v5711)
  t113 = (v5726 >> 0x3c)
  t114 = (v5735 >> 0x20)
  t115 = (v5737 >> (zext<64>(extract<7:0>(v5728)) & 0x3f))
  t116 = (v5744 ^ v5722)
  t117 = (v5751 * v5711)
  t118 = (v5758 ^ v5707)
  t119 = (v5769 + v5762)
  t120 = (v5781 ^ v5779)
  t121 = (v5783 * v5779)
  t122 = (v5794 >> 0x3c)
  t123 = (v5803 >> 0x20)
  t124 = (v5805 >> (zext<64>(extract<7:0>(v5796)) & 0x3f))
  t125 = (v5812 ^ v5790)
  t126 = (v5819 * v5779)
  t127 = (v5826 ^ v5707)
  t128 = (v5839 ^ v5837)
  t129 = (v5841 * v5837)
  t130 = (v5852 >> 0x3c)
  t131 = (v5861 >> 0x20)
  t132 = (v5863 >> (zext<64>(extract<7:0>(v5854)) & 0x3f))
  t133 = (v5877 ^ v5830)
  t134 = (v5870 ^ v5848)
  t135 = (v5886 * v5837)
  t136 = (v5893 ^ v5707)
  t137 = (v5904 ^ v5897)
  t138 = (v5906 | v5879)
  t139 = concat(0x0, ((v5925 == 1) ? 0x1 : 0x0))
  t140 = (v5648 ^ v5929)
  t141 = (v5931 * v5929)
  t142 = (v5942 >> 0x3c)
  t143 = (v5951 >> 0x20)
  t144 = (v5953 >> (zext<64>(extract<7:0>(v5944)) & 0x3f))
  t145 = (v5960 ^ v5938)
  t146 = (v5980 * v5929)
  t147 = (v5987 ^ v5707)
  t148 = concat(0x0, ((v6006 == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v6012)
  t150 = (v5771 * v6020)
  t151 = (v6055 - v6042)
  t152 = (v6065 + v6042)
  t153 = (v6166 - v6158)
  t154 = (v6176 + v6168)
  t155 = (v6192 - v6158)
  t156 = (v6212 ^ v6210)
  t157 = (v6214 * v6210)
  t158 = (v6225 >> 0x3c)
  t159 = (v6234 >> 0x20)
  t160 = (v6236 >> (zext<64>(extract<7:0>(v6227)) & 0x3f))
  t161 = (v6243 ^ v6221)
  t162 = (v6250 * v6210)
  t163 = (v6257 ^ v3038)
  t164 = (v6261 - v6158)
  t165 = (v6298 + v6290)
  t166 = (v6158 + v3756)
  t167 = (v6324 + v6338)
  t168 = zext<?>(v6367)
  t169 = (v6370 * v6368)
  t170 = (v6372 - v6388)
  t171 = (v6421 - v6388)
  t172 = (v6441 + v6439)
  t173 = (v6460 - v6388)
  t174 = (v6462 + v6453)
  t175 = (v6514 + v6506)
  t176 = (v6555 & 0xffffffffffffff00)
  t177 = (v6564 | v6557)
  t178 = (v6582 - v6566)
  t179 = (v6598 + v6590)
  t180 = (v6608 + v6566)
  t181 = (v6622 - v6612)
  t182 = (v6634 + v6626)
  t183 = (v6553 - v6648)
  t184 = (v6985 - v6668)
  t185 = (v7017 + v7010)
  t186 = (v7110 * v7114)
  t187 = (v7151 - v3847)
  t188 = (v7102 + v7116)
  t189 = (v7179 * v6013)
  t190 = (v7185 + v7181)
  t191 = (v7224 - v7074)
  t192 = (v7112 * v7240)
  t193 = (v7240 * v7248)
  t194 = (v7254 + v7116)
  t195 = (v7250 + v7256)
  t196 = (v7272 * v7153)
  t197 = (v7244 + v7279)
  t198 = (v7327 - v7074)
  t199 = (v7329 + v7320)
  t200 = (v7234 + v7074)
  t201 = (v7337 - v7234)
  t202 = (v7357 + v7355)
  t203 = (v7577 * v3795)
  t204 = (v7579 - v7583)
  t205 = (v7585 - v7163)
  t206 = (v7583 + v7607)
  t207 = -(v7607)
  t208 = (v7279 + v7175)
  t209 = (v7116 - v7175)
  t210 = (v7702 + v7677)
  t211 = (v7712 + v7677)
  t212 = (v7695 + v7677)
  t213 = (v7860 * v6013)
  t214 = (v7181 - v7866)
  t215 = (v7876 + v7868)
  t216 = (v7898 + v7890)
  t217 = (v7900 + 0x4ba1c)
  t218 = (v7928 + v7920)
  t219 = (v7862 + v3808)
  t220 = (v7942 + v7866)
  t221 = (v7982 + v7974)
  t222 = (v7984 + v6348)
  t223 = extract<63:56>(v2048)
  t224 = extract<55:48>(v2048)
  t225 = extract<47:40>(v2048)
  t226 = extract<39:32>(v2048)
  t227 = extract<31:24>(v2048)
  t228 = extract<23:16>(v2048)
  t229 = extract<15:8>(v2048)
  t230 = extract<63:56>(v2050)
  t231 = extract<55:48>(v2050)
  t232 = extract<47:40>(v2050)
  t233 = extract<39:32>(v2050)
  t234 = extract<31:24>(v2050)
  t235 = extract<23:16>(v2050)
  t236 = extract<15:8>(v2050)
  t237 = extract<63:56>(v2054)
  t238 = extract<55:48>(v2054)
  t239 = extract<47:40>(v2054)
  t240 = extract<39:32>(v2054)
  t241 = extract<31:24>(v2054)
  t242 = extract<23:16>(v2054)
  t243 = extract<15:8>(v2054)
  t244 = extract<63:56>(v2058)
  t245 = extract<55:48>(v2058)
  t246 = extract<47:40>(v2058)
  t247 = extract<39:32>(v2058)
  t248 = extract<31:24>(v2058)
  t249 = extract<23:16>(v2058)
  t250 = extract<15:8>(v2058)
  t251 = extract<63:56>(v2056)
  t252 = extract<55:48>(v2056)
  t253 = extract<47:40>(v2056)
  t254 = extract<39:32>(v2056)
  t255 = extract<31:24>(v2056)
  t256 = extract<23:16>(v2056)
  t257 = extract<15:8>(v2056)
  t258 = extract<63:56>(v2051)
  t259 = extract<55:48>(v2051)
  t260 = extract<47:40>(v2051)
  t261 = extract<39:32>(v2051)
  t262 = extract<31:24>(v2051)
  t263 = extract<23:16>(v2051)
  t264 = extract<15:8>(v2051)
  t265 = extract<63:56>(v2053)
  t266 = extract<55:48>(v2053)
  t267 = extract<47:40>(v2053)
  t268 = extract<39:32>(v2053)
  t269 = extract<31:24>(v2053)
  t270 = extract<23:16>(v2053)
  t271 = extract<15:8>(v2053)
  t272 = extract<63:56>(v2055)
  t273 = extract<55:48>(v2055)
  t274 = extract<47:40>(v2055)
  t275 = extract<39:32>(v2055)
  t276 = extract<31:24>(v2055)
  t277 = extract<23:16>(v2055)
  t278 = extract<15:8>(v2055)
  t279 = extract<63:56>(v2057)
  t280 = extract<55:48>(v2057)
  t281 = extract<47:40>(v2057)
  t282 = extract<39:32>(v2057)
  t283 = extract<31:24>(v2057)
  t284 = extract<23:16>(v2057)
  t285 = extract<15:8>(v2057)
  t286 = extract<63:56>(v2403)
  t287 = extract<55:48>(v2403)
  t288 = extract<47:40>(v2403)
  t289 = extract<39:32>(v2403)
  t290 = extract<31:24>(v2403)
  t291 = extract<23:16>(v2403)
  t292 = extract<15:8>(v2403)
  t293 = extract<63:56>(v2059)
  t294 = extract<55:48>(v2059)
  t295 = extract<47:40>(v2059)
  t296 = extract<39:32>(v2059)
  t297 = extract<31:24>(v2059)
  t298 = extract<23:16>(v2059)
  t299 = extract<15:8>(v2059)
  t300 = extract<63:56>(v2049)
  t301 = extract<55:48>(v2049)
  t302 = extract<47:40>(v2049)
  t303 = extract<39:32>(v2049)
  t304 = extract<31:24>(v2049)
  t305 = extract<23:16>(v2049)
  t306 = extract<15:8>(v2049)
  t307 = extract<63:56>(v2792)
  t308 = extract<55:48>(v2792)
  t309 = extract<47:40>(v2792)
  t310 = extract<39:32>(v2792)
  t311 = extract<31:24>(v2792)
  t312 = extract<23:16>(v2792)
  t313 = extract<15:8>(v2792)
  t314 = extract<63:56>(v3038)
  t315 = extract<55:48>(v3038)
  t316 = extract<47:40>(v3038)
  t317 = extract<39:32>(v3038)
  t318 = extract<31:24>(v3038)
  t319 = extract<23:16>(v3038)
  t320 = extract<15:8>(v3038)
  t321 = (v3194 - v3201)
  t322 = (extract<31:0>(v3213) & extract<31:0>(v3141))
  t323 = extract<63:56>(v3216)
  t324 = extract<55:48>(v3216)
  t325 = extract<47:40>(v3216)
  t326 = extract<39:32>(v3216)
  t327 = extract<31:24>(v3215)
  t328 = extract<23:16>(v3215)
  t329 = extract<15:8>(v3215)
  t330 = extract<63:56>(v3710)
  t331 = extract<55:48>(v3710)
  t332 = extract<47:40>(v3710)
  t333 = extract<39:32>(v3710)
  t334 = extract<31:24>(v3710)
  t335 = extract<23:16>(v3710)
  t336 = extract<15:8>(v3710)
  t337 = extract<63:56>(v3741)
  t338 = extract<55:48>(v3741)
  t339 = extract<47:40>(v3741)
  t340 = extract<39:32>(v3741)
  t341 = extract<31:24>(v3741)
  t342 = extract<23:16>(v3741)
  t343 = extract<15:8>(v3741)
  t344 = extract<63:56>(v3769)
  t345 = extract<55:48>(v3769)
  t346 = extract<47:40>(v3769)
  t347 = extract<39:32>(v3769)
  t348 = extract<31:24>(v3769)
  t349 = extract<23:16>(v3769)
  t350 = extract<15:8>(v3769)
  t351 = extract<63:56>(v3782)
  t352 = extract<55:48>(v3782)
  t353 = extract<47:40>(v3782)
  t354 = extract<39:32>(v3782)
  t355 = extract<31:24>(v3782)
  t356 = extract<23:16>(v3782)
  t357 = extract<15:8>(v3782)
  t358 = extract<63:56>(v3795)
  t359 = extract<55:48>(v3795)
  t360 = extract<47:40>(v3795)
  t361 = extract<39:32>(v3795)
  t362 = extract<31:24>(v3795)
  t363 = extract<23:16>(v3795)
  t364 = extract<15:8>(v3795)
  t365 = extract<63:56>(v3821)
  t366 = extract<55:48>(v3821)
  t367 = extract<47:40>(v3821)
  t368 = extract<39:32>(v3821)
  t369 = extract<31:24>(v3821)
  t370 = extract<23:16>(v3821)
  t371 = extract<15:8>(v3821)
  t372 = extract<63:56>(v3847)
  t373 = extract<55:48>(v3847)
  t374 = extract<47:40>(v3847)
  t375 = extract<39:32>(v3847)
  t376 = extract<31:24>(v3847)
  t377 = extract<23:16>(v3847)
  t378 = extract<15:8>(v3847)
  t379 = extract<63:56>(v3860)
  t380 = extract<55:48>(v3860)
  t381 = extract<47:40>(v3860)
  t382 = extract<39:32>(v3860)
  t383 = extract<31:24>(v3860)
  t384 = extract<23:16>(v3860)
  t385 = extract<15:8>(v3860)
  t386 = extract<31:0>(v3879)
  t387 = (v3881 & 0x3fffffff)
  t388 = extract<31:0>(v2904)
  t389 = (v3892 & 0x3fffffff)
  t390 = (v3903 + 0x58)
  t391 = (v3906 & 0x3fffffff)
  t392 = extract<31:0>(v3934)
  t393 = (v3941 & 0x3fffffff)
  t394 = (v3884 - v3895)
  t395 = extract<31:0>(v3969)
  t396 = extract<31:0>((v3972 + v3934))
  t397 = (v3980 & 0x3fffffff)
  t398 = (v3915 - 0x58)
  t399 = (v3980 + extract<31:0>(v4008))
  t400 = (v3944 - v3985)
  t401 = (v3971 & 0x3fffffff)
  t402 = (v4010 & 0x3fffffff)
  t403 = (((((v4002 == 1) ? 0x1 : 0x0) & ((v4097 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4044)) + (((((~(v3963) & ~(v3967)) == 1) ? 0x1 : 0x0) & ((v4074 == 1) ? 0x1 : 0x0)) | (((~(v4061) & ~(v4065)) == 1) ? 0x1 : 0x0)))
  t404 = zext<?>(v4124)
  t405 = extract<63:56>(v3879)
  t406 = extract<55:48>(v3879)
  t407 = extract<47:40>(v3879)
  t408 = extract<39:32>(v3879)
  t409 = extract<31:24>(v3879)
  t410 = extract<23:16>(v3879)
  t411 = extract<15:8>(v3879)
  t412 = (v4214 & 0x3fffffff)
  t413 = (v4227 + 0x58)
  t414 = (v4230 & 0x3fffffff)
  t415 = (v4283 & 0x3fffffff)
  t416 = (v4239 - 0x58)
  t417 = (v4283 + extract<31:0>(v4317))
  t418 = (v4319 & 0x3fffffff)
  t419 = ((((v4311 == 1) ? 0x1 : 0x0) & ((v4397 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4044))
  t420 = zext<?>(v4424)
  t421 = (v5991 - v5998)
  t422 = (extract<31:0>(v6010) & extract<31:0>(v5927))
  t423 = extract<63:56>(v6013)
  t424 = extract<55:48>(v6013)
  t425 = extract<47:40>(v6013)
  t426 = extract<39:32>(v6013)
  t427 = extract<31:24>(v6012)
  t428 = extract<23:16>(v6012)
  t429 = extract<15:8>(v6012)
  t430 = extract<63:56>(v6348)
  t431 = extract<55:48>(v6348)
  t432 = extract<47:40>(v6348)
  t433 = extract<39:32>(v6348)
  t434 = extract<31:24>(v6348)
  t435 = extract<23:16>(v6348)
  t436 = extract<15:8>(v6348)
  t437 = extract<31:0>(v3847)
  t438 = extract<63:56>(v6528)
  t439 = extract<55:48>(v6528)
  t440 = extract<47:40>(v6528)
  t441 = extract<39:32>(v6528)
  t442 = extract<63:56>(v7039)
  t443 = extract<55:48>(v7039)
  t444 = extract<47:40>(v7039)
  t445 = extract<39:32>(v7039)
  t446 = extract<31:24>(v7039)
  t447 = extract<23:16>(v7039)
  t448 = extract<15:8>(v7039)
  t449 = extract<63:56>(v7076)
  t450 = extract<55:48>(v7076)
  t451 = extract<47:40>(v7076)
  t452 = extract<39:32>(v7076)
  t453 = extract<31:24>(v7076)
  t454 = extract<23:16>(v7076)
  t455 = extract<15:8>(v7076)
  t456 = extract<63:56>(v7195)
  t457 = extract<55:48>(v7195)
  t458 = extract<47:40>(v7195)
  t459 = extract<39:32>(v7195)
  t460 = extract<31:24>(v7195)
  t461 = extract<23:16>(v7195)
  t462 = extract<15:8>(v7195)
  t463 = extract<63:56>(v7295)
  t464 = extract<55:48>(v7295)
  t465 = extract<47:40>(v7295)
  t466 = extract<39:32>(v7295)
  t467 = extract<31:24>(v7295)
  t468 = extract<23:16>(v7295)
  t469 = extract<15:8>(v7295)
  t470 = extract<63:56>(v7371)
  t471 = extract<55:48>(v7371)
  t472 = extract<47:40>(v7371)
  t473 = extract<39:32>(v7371)
  t474 = extract<31:24>(v7371)
  t475 = extract<23:16>(v7371)
  t476 = extract<15:8>(v7371)
  t477 = extract<63:56>(v7564)
  t478 = extract<55:48>(v7564)
  t479 = extract<47:40>(v7564)
  t480 = extract<39:32>(v7564)
  t481 = extract<31:24>(v7564)
  t482 = extract<23:16>(v7564)
  t483 = extract<15:8>(v7564)
  t484 = extract<63:56>(v7635)
  t485 = extract<55:48>(v7635)
  t486 = extract<47:40>(v7635)
  t487 = extract<39:32>(v7635)
  t488 = extract<31:24>(v7635)
  t489 = extract<23:16>(v7635)
  t490 = extract<15:8>(v7635)
  t491 = extract<63:56>(v7654)
  t492 = extract<55:48>(v7654)
  t493 = extract<47:40>(v7654)
  t494 = extract<39:32>(v7654)
  t495 = extract<31:24>(v7654)
  t496 = extract<23:16>(v7654)
  t497 = extract<15:8>(v7654)
  t498 = extract<63:56>(v7784)
  t499 = extract<55:48>(v7784)
  t500 = extract<47:40>(v7784)
  t501 = extract<39:32>(v7784)
  t502 = extract<31:24>(v7784)
  t503 = extract<23:16>(v7784)
  t504 = extract<15:8>(v7784)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141dd4345: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a859fd: mov rbp, rsp
    rbp = v2770;

    // 0x142a85a07: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x142a85a10: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x142a85a30: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x142a85a72: imul r11, rcx
    r11 = t1;

    // 0x142a85a94: mov rdx, r11
    rdx = v2904;

    // 0x142a85a97: xor rdx, rax
    rdx = t2;

    // 0x142a85a9a: imul rdx, rax
    rdx = t3;

    // 0x142a85a9e: mov rcx, rdx
    rcx = v2938;

    // 0x142a85aa1: shr rcx, 0x3c
    rcx = t4;

    // 0x142a85aa5: mov rsi, rdx
    rsi = v2938;

    // 0x142a85aa8: shr rsi, 0x20
    rsi = t5;

    // 0x142a85aac: shr rsi, cl
    rsi = t6;

    // 0x142a85aaf: xor rsi, rdx
    rsi = t7;

    // 0x142a85ab2: imul rsi, rax
    rsi = t8;

    // 0x142a85ab6: mov r8, rsi
    r8 = v2974;

    // 0x142a85ac3: mov rdx, r11
    rdx = v2904;

    // 0x142a85ac6: xor rdx, rax
    rdx = t9;

    // 0x142a85ac9: imul rdx, rax
    rdx = t10;

    // 0x142a85acd: mov rcx, rdx
    rcx = v2991;

    // 0x142a85ad0: shr rcx, 0x3c
    rcx = t11;

    // 0x142a85ad4: mov rsi, rdx
    rsi = v2991;

    // 0x142a85ad7: shr rsi, 0x20
    rsi = t12;

    // 0x142a85adb: shr rsi, cl
    rsi = t13;

    // 0x142a85ade: xor rsi, rdx
    rsi = t14;

    // 0x142a85ae1: imul rsi, rax
    rsi = t15;

    // 0x142a85ae5: xor rsi, r8
    rsi = t16;

    // 0x142a85ae8: mov r9, r8
    r9 = v2978;

    // 0x142a85af5: xor rdx, rsi
    rdx = t17;

    // 0x142a85b02: mov rsi, r11
    rsi = v2904;

    // 0x142a85b05: xor rsi, rax
    rsi = t18;

    // 0x142a85b08: imul rsi, rax
    rsi = t19;

    // 0x142a85b0c: mov rcx, rsi
    rcx = v3060;

    // 0x142a85b0f: shr rcx, 0x3c
    rcx = t20;

    // 0x142a85b13: mov r8, rsi
    r8 = v3060;

    // 0x142a85b16: shr r8, 0x20
    r8 = t21;

    // 0x142a85b1a: shr r8, cl
    r8 = t22;

    // 0x142a85b1d: xor r8, rsi
    r8 = t23;

    // 0x142a85b20: imul r8, rax
    r8 = t24;

    // 0x142a85b24: xor r8, r9
    r8 = t25;

    // 0x142a85b35: xor rcx, r8
    rcx = t26;

    // 0x142a85b3a: or rcx, rdx
    rcx = t27;

    // 0x142a85b3d: sete al
    rax = t28;

    // 0x142a85b4a: mov rsi, r11
    rsi = v2904;

    // 0x142a85b4d: xor rsi, rdx
    rsi = t29;

    // 0x142a85b50: imul rsi, rdx
    rsi = t30;

    // 0x142a85b54: mov rcx, rsi
    rcx = v3154;

    // 0x142a85b57: shr rcx, 0x3c
    rcx = t31;

    // 0x142a85b5b: mov r8, rsi
    r8 = v3154;

    // 0x142a85b5e: shr r8, 0x20
    r8 = t32;

    // 0x142a85b62: shr r8, cl
    r8 = t33;

    // 0x142a85b65: xor r8, rsi
    r8 = t34;

    // 0x142a85b68: imul r8, rdx
    r8 = t35;

    // 0x142a85b6c: xor r8, r9
    r8 = t36;

    // 0x142a85b82: sete r10b
    r10 = t37;

    // 0x142a85b86: and r10d, eax
    r10 = t38;

    // 0x142a85b9c: mov rsi, rax
    rsi = v3234;

    // 0x142a85b9f: mov r9, rax
    r9 = v3234;

    // 0x142a85ba9: mov rcx, rsi
    rcx = v3249;

    // 0x142a85bb0: mov rax, rsi
    rax = v3249;

    // 0x142a85bc7: mov r8, r9
    r8 = v3240;

    // 0x142a85bca: mov rbx, r9
    rbx = v3240;

    // 0x142a85bd4: mov rcx, r8
    rcx = v3298;

    // 0x142a85bdb: mov r9, r8
    r9 = v3298;

    // 0x142a85bf3: mov r8, r9
    r8 = v3338;

    // 0x142a85c18: mov rdx, rbx
    rdx = v3289;

    // 0x142a85c1b: mov r15, rbx
    r15 = v3289;

    // 0x142a85c29: mov rcx, rdx
    rcx = v3404;

    // 0x142a85c30: mov rsi, rdx
    rsi = v3404;

    // 0x142a85c41: mov rbx, r8
    rbx = v3349;

    // 0x142a85c73: mov rdx, r15
    rdx = v3384;

    // 0x142a85c7d: mov rcx, rdx
    rcx = v3504;

    // 0x142a85c84: mov rsi, rdx
    rsi = v3504;

    // 0x142a85cb1: or r8, rax
    r8 = v3491;

    // 0x142a85cb7: or r9, r13
    r9 = v3587;

    // 0x142a85cba: mov rcx, r14
    rcx = v2835;

    // 0x142a85cc3: mov r13, qword ptr [rbp - 0x28]
    r13 = v2805;

    // 0x142a85cd8: mov rdx, rcx
    rdx = v3625;

    // 0x142a85cdb: or rdx, rax
    rdx = v3643;

    // 0x142a85ce5: or r9, rdx
    r9 = v3594;

    // 0x142a85cf2: imul rax, r9
    rax = v3683;

    // 0x142a85d07: imul rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x142a85d21: imul rax, r9
    rax = v3725;

    // 0x142a85d32: imul rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x142a85d42: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142a85d4d: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142a85d59: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x142a85d65: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x142a85d74: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x142a85d83: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x142a85d92: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142a85d9e: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x142a85daa: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x142a85dc6: mov r15, r11
    r15 = v2904;

    // 0x142a85dc9: mov r8d, r15d
    r8 = t39;

    // 0x142a85dcc: and r8d, edx
    r8 = t40;

    // 0x142a85dcf: lea eax, [rsi + r11]
    rax = t41;

    // 0x142a85dd3: and eax, edx
    rax = t42;

    // 0x142a85dd5: lea ecx, [rsi + r11]
    rcx = t43;

    // 0x142a85dd9: add ecx, 0x58
    rcx = t44;

    // 0x142a85ddc: and ecx, edx
    rcx = t45;

    // 0x142a85dde: mov r9, rsi
    r9 = v3875;

    // 0x142a85de5: mov rdi, r11
    rdi = v2904;

    // 0x142a85de8: shr rdi, 0x1e
    rdi = t46;

    // 0x142a85dec: mov ebx, edi
    rbx = t47;

    // 0x142a85dee: and ebx, edx
    rbx = t48;

    // 0x142a85dfb: seta dl
    rdx = t49;

    // 0x142a85dfe: add r9d, edx
    r9 = t50;

    // 0x142a85e01: lea r11d, [r9 + rdi]
    r11 = t51;

    // 0x142a85e05: mov r14d, r11d
    r14 = t51;

    // 0x142a85e08: and r14d, r10d
    r14 = t52;

    // 0x142a85e10: setb al
    rax = t53;

    // 0x142a85e13: add r11d, eax
    r11 = t54;

    // 0x142a85e16: mov r10, r11
    r10 = v4011;

    // 0x142a85e19: shl r10, 0x1e
    r10 = t55;

    // 0x142a85e1d: or rcx, r10
    rcx = t56;

    // 0x142a85e24: mov r10, r15
    r10 = v3879;

    // 0x142a85e27: shr r10, 0x3c
    r10 = t57;

    // 0x142a85e2b: add sil, r10b
    rsi = t58;

    // 0x142a85e31: seta r14b
    r14 = t59;

    // 0x142a85e3c: sete r9b
    r9 = t60;

    // 0x142a85e40: and dl, r9b
    rdx = t61;

    // 0x142a85e43: or dl, r14b
    rdx = t62;

    // 0x142a85e4d: sete r9b
    r9 = t63;

    // 0x142a85e51: and al, r9b
    rax = t64;

    // 0x142a85e54: add al, sil
    rax = t65;

    // 0x142a85e57: add al, dl
    rax = t66;

    // 0x142a85e59: movzx eax, al
    rax = t67;

    // 0x142a85e5c: shl rax, 0x3c
    rax = t68;

    // 0x142a85e6a: and rcx, rdx
    rcx = t69;

    // 0x142a85e71: sub rcx, r9
    rcx = t70;

    // 0x142a85e74: add rcx, rax
    rcx = t71;

    // 0x142a85e95: mov r14, qword ptr [rbp - 8]
    r14 = v2835;

    // 0x142a85eb0: lea edx, [rcx + r15]
    rdx = t72;

    // 0x142a85eb9: and edx, eax
    rdx = t73;

    // 0x142a85ebb: lea esi, [rcx + r15]
    rsi = t74;

    // 0x142a85ebf: add esi, 0x58
    rsi = t75;

    // 0x142a85ec2: and esi, eax
    rsi = t76;

    // 0x142a85eca: mov r9, rcx
    r9 = v4201;

    // 0x142a85edc: add edi, r9d
    rdi = t77;

    // 0x142a85edf: mov r8d, edi
    r8 = t77;

    // 0x142a85ee2: and r8d, r11d
    r8 = t78;

    // 0x142a85eea: setb dl
    rdx = t79;

    // 0x142a85eed: add edi, edx
    rdi = t80;

    // 0x142a85eef: mov r11, rdi
    r11 = v4320;

    // 0x142a85ef2: shl r11, 0x1e
    r11 = t81;

    // 0x142a85ef6: or rsi, r11
    rsi = t82;

    // 0x142a85efd: add cl, r10b
    rcx = t58;

    // 0x142a85f03: seta bl
    rbx = t83;

    // 0x142a85f0d: sete r8b
    r8 = t84;

    // 0x142a85f1c: sete bl
    rbx = t85;

    // 0x142a85f1f: and dl, bl
    rdx = t86;

    // 0x142a85f21: add dl, cl
    rdx = t87;

    // 0x142a85f23: add dl, al
    rdx = t87;

    // 0x142a85f25: movzx eax, dl
    rax = t88;

    // 0x142a85f28: shl rax, 0x3c
    rax = t89;

    // 0x142a85f36: and rsi, rcx
    rsi = t90;

    // 0x142a85f3d: sub rsi, rcx
    rsi = t91;

    // 0x142a85f40: add rsi, rax
    rsi = t92;

    // 0x142a85fa0: seta dil
    rdi = t93;

    // 0x142a86029: mov r11, qword ptr [rbp - 0x28]
    r11 = v2805;

    // 0x142a86051: mov r9, qword ptr [rbp - 0x78]
    r9 = v2837;

    // 0x142a86055: mov r8, r9
    r8 = v4880;

    // 0x142a86085: mov rsi, rcx
    rsi = v4878;

    // 0x142a8608b: mov r10, r9
    r10 = v4880;

    // 0x142a8608e: mov r14, qword ptr [rbp - 0x18]
    r14 = v3216;

    // 0x142a86092: imul rdx, r14
    rdx = t94;

    // 0x142a8609d: add rax, rdx
    rax = t95;

    // 0x142a860a3: imul r9, rbx
    r9 = v4965;

    // 0x142a860a7: sub rax, r9
    rax = t96;

    // 0x142a860ad: mov r12, r10
    r12 = v4939;

    // 0x142a860b3: mov r10, qword ptr [rbp - 8]
    r10 = v2835;

    // 0x142a860bb: add rdi, rax
    rdi = v4995;

    // 0x142a860ec: imul rax, r14
    rax = t97;

    // 0x142a860f0: mov rdi, r14
    rdi = v4941;

    // 0x142a860f3: add rax, rcx
    rax = t98;

    // 0x142a8611b: mov r14, r10
    r14 = v5003;

    // 0x142a8614f: mov r13, r11
    r13 = v4844;

    // 0x142a8617f: imul rdx, rdi
    rdx = t99;

    // 0x142a86186: add rsi, rdx
    rsi = t100;

    // 0x142a86189: imul rax, rbx
    rax = v5190;

    // 0x142a8618d: sub rsi, rax
    rsi = t101;

    // 0x142a8619a: add rcx, rsi
    rcx = t102;

    // 0x142a861a7: add r10, rcx
    r10 = v5275;

    // 0x142a861aa: mov r8, qword ptr [rbp - 0x30]
    r8 = v3834;

    // 0x142a861ae: mov rsi, r8
    rsi = v5295;

    // 0x142a861bf: mov rax, rsi
    rax = v5299;

    // 0x142a861c5: mov rcx, rax
    rcx = v5310;

    // 0x142a861da: mov rdx, r8
    rdx = v5295;

    // 0x142a86203: add rax, rcx
    rax = v5315;

    // 0x142a8621a: add rcx, rax
    rcx = v5406;

    // 0x142a8621d: add rdi, rdi
    rdi = v5399;

    // 0x142a86220: mov r8, rcx
    r8 = v5408;

    // 0x142a86223: sub rcx, rdi
    rcx = v5408;

    // 0x142a86229: mov r11, rax
    r11 = v5381;

    // 0x142a86249: mov rdi, r8
    rdi = v5459;

    // 0x142a86275: mov rax, qword ptr [rbp - 0xa0]
    rax = v3808;

    // 0x142a86280: mov rax, r11
    rax = v5543;

    // 0x142a862a3: imul rdi, rbx
    rdi = v5577;

    // 0x142a862d5: imul rsi, qword ptr [rbp - 0x90]
    rsi = t103;

    // 0x142a862e7: mov r8, rsi
    r8 = v5648;

    // 0x142a862ea: xor r8, rdi
    r8 = t104;

    // 0x142a862ed: imul r8, rdi
    r8 = t105;

    // 0x142a862f1: mov rcx, r8
    rcx = v5663;

    // 0x142a862f4: shr rcx, 0x3c
    rcx = t106;

    // 0x142a862f8: mov r11, r8
    r11 = v5663;

    // 0x142a862fb: shr r11, 0x20
    r11 = t107;

    // 0x142a862ff: shr r11, cl
    r11 = t108;

    // 0x142a86302: add rdx, rax
    rdx = v5638;

    // 0x142a86305: xor r11, r8
    r11 = t109;

    // 0x142a86308: imul r11, rdi
    r11 = t110;

    // 0x142a86316: mov rdi, rsi
    rdi = v5648;

    // 0x142a86319: xor rdi, rax
    rdi = t111;

    // 0x142a8631c: imul rdi, rax
    rdi = t112;

    // 0x142a86320: mov rcx, rdi
    rcx = v5722;

    // 0x142a86323: shr rcx, 0x3c
    rcx = t113;

    // 0x142a86327: mov r8, rdi
    r8 = v5722;

    // 0x142a8632a: shr r8, 0x20
    r8 = t114;

    // 0x142a8632e: shr r8, cl
    r8 = t115;

    // 0x142a86331: xor r8, rdi
    r8 = t116;

    // 0x142a86334: imul r8, rax
    r8 = t117;

    // 0x142a86338: xor r8, r11
    r8 = t118;

    // 0x142a86345: add rax, r8
    rax = t119;

    // 0x142a86352: mov r14, rsi
    r14 = v5648;

    // 0x142a86355: xor r14, r8
    r14 = t120;

    // 0x142a86358: imul r14, r8
    r14 = t121;

    // 0x142a8635c: mov rcx, r14
    rcx = v5790;

    // 0x142a8635f: shr rcx, 0x3c
    rcx = t122;

    // 0x142a86363: mov rdi, r14
    rdi = v5790;

    // 0x142a86366: shr rdi, 0x20
    rdi = t123;

    // 0x142a8636a: shr rdi, cl
    rdi = t124;

    // 0x142a8636d: xor rdi, r14
    rdi = t125;

    // 0x142a86370: imul rdi, r8
    rdi = t126;

    // 0x142a86374: xor rdi, r11
    rdi = t127;

    // 0x142a86381: mov r14, rsi
    r14 = v5648;

    // 0x142a86384: xor r14, r8
    r14 = t128;

    // 0x142a86387: imul r14, r8
    r14 = t129;

    // 0x142a8638b: mov rcx, r14
    rcx = v5848;

    // 0x142a8638e: shr rcx, 0x3c
    rcx = t130;

    // 0x142a86392: mov r15, r14
    r15 = v5848;

    // 0x142a86395: shr r15, 0x20
    r15 = t131;

    // 0x142a86399: shr r15, cl
    r15 = t132;

    // 0x142a863a6: xor rcx, rdi
    rcx = t133;

    // 0x142a863a9: xor r15, r14
    r15 = t134;

    // 0x142a863ac: imul r15, r8
    r15 = t135;

    // 0x142a863b0: xor r15, r11
    r15 = t136;

    // 0x142a863bd: xor rdi, r15
    rdi = t137;

    // 0x142a863c3: or rdi, rcx
    rdi = t138;

    // 0x142a863c6: sete r8b
    r8 = t139;

    // 0x142a863d4: xor rsi, rdi
    rsi = t140;

    // 0x142a863d7: imul rsi, rdi
    rsi = t141;

    // 0x142a863db: mov rcx, rsi
    rcx = v5938;

    // 0x142a863de: shr rcx, 0x3c
    rcx = t142;

    // 0x142a863e2: mov r14, rsi
    r14 = v5938;

    // 0x142a863e5: shr r14, 0x20
    r14 = t143;

    // 0x142a863e9: shr r14, cl
    r14 = t144;

    // 0x142a863fa: xor r14, rsi
    r14 = t145;

    // 0x142a863fd: imul r14, rdi
    r14 = t146;

    // 0x142a86401: xor r14, r11
    r14 = t147;

    // 0x142a86416: sete cl
    rcx = t148;

    // 0x142a86419: and ecx, r8d
    rcx = t149;

    // 0x142a8641c: mov rdx, rcx
    rdx = v6013;

    // 0x142a86423: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3473;

    // 0x142a8642e: imul rax, rdx
    rax = t150;

    // 0x142a86442: sub r11, rax
    r11 = t151;

    // 0x142a86445: imul r11, r10
    r11 = v6057;

    // 0x142a8645a: mov r8, rcx
    r8 = v6080;

    // 0x142a86467: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3289;

    // 0x142a86472: mov rcx, rsi
    rcx = v6100;

    // 0x142a86479: mov rdi, rsi
    rdi = v6100;

    // 0x142a86495: add r11, rax
    r11 = t152;

    // 0x142a86498: mov rcx, rdi
    rcx = v6140;

    // 0x142a8649b: sub rcx, r11
    rcx = t153;

    // 0x142a864a8: add rax, rcx
    rax = t154;

    // 0x142a864af: mov rbx, r8
    rbx = v6087;

    // 0x142a864bc: sub rdx, r11
    rdx = t155;

    // 0x142a864bf: sub rdx, rax
    rdx = v6194;

    // 0x142a864cc: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3879;

    // 0x142a864d3: xor r8, rsi
    r8 = t156;

    // 0x142a864d6: imul r8, rsi
    r8 = t157;

    // 0x142a864da: mov rcx, r8
    rcx = v6221;

    // 0x142a864dd: shr rcx, 0x3c
    rcx = t158;

    // 0x142a864e1: mov rdi, r8
    rdi = v6221;

    // 0x142a864e4: shr rdi, 0x20
    rdi = t159;

    // 0x142a864e8: shr rdi, cl
    rdi = t160;

    // 0x142a864eb: xor rdi, r8
    rdi = t161;

    // 0x142a864ee: imul rdi, rsi
    rdi = t162;

    // 0x142a864f2: xor rdi, qword ptr [rbp - 0x48]
    rdi = t163;

    // 0x142a864f6: mov r8, qword ptr [rbp - 0x60]
    r8 = v3643;

    // 0x142a864fe: sub rdi, r11
    rdi = t164;

    // 0x142a86501: sub rdi, rax
    rdi = v6274;

    // 0x142a86504: sub rdi, rdx
    rdi = v6282;

    // 0x142a86511: add rcx, rdi
    rcx = t165;

    // 0x142a86514: add r11, qword ptr [rbp - 0x98]
    r11 = t166;

    // 0x142a8651b: add r11, rax
    r11 = v6308;

    // 0x142a8651e: add r11, rdx
    r11 = v6316;

    // 0x142a86521: mov r14, qword ptr [rbp - 0x70]
    r14 = v3625;

    // 0x142a86533: add r11, rax
    r11 = t167;

    // 0x142a86536: add r11, rcx
    r11 = v6340;

    // 0x142a8653d: mov ecx, dword ptr [rbp - 0x68]
    rcx = t168;

    // 0x142a8654a: imul rax, rcx
    rax = t169;

    // 0x142a8654e: sub rcx, r9
    rcx = v6368;

    // 0x142a86551: imul rcx, r10
    rcx = v6376;

    // 0x142a86555: add rcx, r9
    rcx = v6384;

    // 0x142a86558: sub rax, rcx
    rax = t170;

    // 0x142a8655f: mov r15, rbx
    r15 = v6190;

    // 0x142a86566: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2792;

    // 0x142a8656a: sub rdx, rcx
    rdx = t171;

    // 0x142a8656d: sub rdx, rax
    rdx = v6423;

    // 0x142a86570: mov rsi, rdx
    rsi = v6431;

    // 0x142a8657d: add rdx, rsi
    rdx = t172;

    // 0x142a8658d: mov rdi, r12
    rdi = v4993;

    // 0x142a86590: sub rdi, rcx
    rdi = t173;

    // 0x142a86593: add rdi, rsi
    rdi = t174;

    // 0x142a86596: add rcx, rax
    rcx = v6388;

    // 0x142a86599: sub rdi, rax
    rdi = v6470;

    // 0x142a865a0: add rcx, rdx
    rcx = v6478;

    // 0x142a865a3: sub rdi, rdx
    rdi = v6486;

    // 0x142a865b0: add rsi, rdi
    rsi = t175;

    // 0x142a865b7: add rsi, rcx
    rsi = v6498;

    // 0x142a865c1: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3769;

    // 0x142a865c8: mov rcx, rbx
    rcx = v6553;

    // 0x142a865cb: and rcx, 0xffffffffffffff00
    rcx = t176;

    // 0x142a865d5: or rax, rcx
    rax = t177;

    // 0x142a865e8: sub rcx, rax
    rcx = t178;

    // 0x142a865f5: add rdx, rcx
    rdx = t179;

    // 0x142a865f8: imul rdx, r10
    rdx = v6600;

    // 0x142a865fc: add rdx, rax
    rdx = t180;

    // 0x142a8660d: sub rax, rdx
    rax = t181;

    // 0x142a8661a: add rcx, rax
    rcx = t182;

    // 0x142a86621: add rcx, rdx
    rcx = v6612;

    // 0x142a86624: sub rbx, rcx
    rbx = t183;

    // 0x142a8662b: add rbx, rcx
    rbx = v6648;

    // 0x142a8665d: mov rdx, r9
    rdx = v5019;

    // 0x142a8666f: mov r15, r9
    r15 = v5019;

    // 0x142a866a9: mov r13, r9
    r13 = v5019;

    // 0x142a866d9: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2673;

    // 0x142a866e4: mov rsi, rdx
    rsi = v6949;

    // 0x142a86707: sub rcx, rbx
    rcx = t184;

    // 0x142a8670a: add rcx, rax
    rcx = t185;

    // 0x142a8670d: mov r8, qword ptr [rbp - 0x70]
    r8 = v3625;

    // 0x142a86715: add rcx, rbx
    rcx = v6668;

    // 0x142a86726: imul rax, qword ptr [rbp - 0x50]
    rax = v7058;

    // 0x142a86738: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3782;

    // 0x142a8673f: imul rcx, rdx
    rcx = v7074;

    // 0x142a86770: mov rax, qword ptr [rbp - 0x88]
    rax = v3795;

    // 0x142a86777: imul r14, rax
    r14 = t186;

    // 0x142a8678a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5543;

    // 0x142a8678e: add rsi, r15
    rsi = v7126;

    // 0x142a86791: imul rsi, r10
    rsi = v7128;

    // 0x142a86799: mov r12, rax
    r12 = v7114;

    // 0x142a8679c: mov rsi, rax
    rsi = v7114;

    // 0x142a8679f: sub r12, qword ptr [rbp - 0x68]
    r12 = t187;

    // 0x142a867a3: imul r12, r10
    r12 = v7155;

    // 0x142a867a7: add r13, r14
    r13 = t188;

    // 0x142a867aa: imul r13, r10
    r13 = v7167;

    // 0x142a867b8: imul rbx, qword ptr [rbp - 8]
    rbx = t189;

    // 0x142a867c7: add rax, rbx
    rax = t190;

    // 0x142a867ca: imul rax, r10
    rax = v7187;

    // 0x142a867d2: or r10, qword ptr [rbp - 0x60]
    r10 = v6048;

    // 0x142a867d6: or r10, qword ptr [rbp - 0x10]
    r10 = v7210;

    // 0x142a867da: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3821;

    // 0x142a867e1: sub rdi, rdx
    rdi = t191;

    // 0x142a867e4: imul rdi, r10
    rdi = v7226;

    // 0x142a867e8: mov r9, r10
    r9 = v7217;

    // 0x142a867eb: imul r9, rsi
    r9 = v7153;

    // 0x142a867ef: imul rcx, r9
    rcx = t192;

    // 0x142a867fd: imul r9, r10
    r9 = t193;

    // 0x142a86801: mov r11, qword ptr [rbp - 0x20]
    r11 = v5089;

    // 0x142a86805: add r11, r14
    r11 = t194;

    // 0x142a86808: add r9, r11
    r9 = t195;

    // 0x142a8680e: imul r10, rsi
    r10 = t196;

    // 0x142a86812: add rcx, r10
    rcx = t197;

    // 0x142a86819: add r9, rcx
    r9 = v7283;

    // 0x142a8681c: mov rax, qword ptr [rbp - 0x80]
    rax = v2673;

    // 0x142a86831: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2805;

    // 0x142a86838: mov r9, qword ptr [rbp - 0x78]
    r9 = v2837;

    // 0x142a8683c: sub r9, rdx
    r9 = t198;

    // 0x142a8683f: add r9, rcx
    r9 = t199;

    // 0x142a86842: lea rcx, [rdi + rdx]
    rcx = t200;

    // 0x142a86846: sub r9, rdi
    r9 = t201;

    // 0x142a86849: mov r11, r9
    r11 = v7347;

    // 0x142a86856: add r9, r11
    r9 = t202;

    // 0x142a8685d: add r9, rcx
    r9 = v7345;

    // 0x142a86867: mov r8, rax
    r8 = v7303;

    // 0x142a86888: mov rax, qword ptr [rbp - 0x58]
    rax = v7136;

    // 0x142a8688c: add r9, rax
    r9 = v7404;

    // 0x142a868a7: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4464;

    // 0x142a868c1: add rcx, r15
    rcx = v7414;

    // 0x142a868cb: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6190;

    // 0x142a868d3: add r9, r11
    r9 = v7406;

    // 0x142a868d6: sub rcx, r11
    rcx = v7471;

    // 0x142a868d9: sub r15, r11
    r15 = v7479;

    // 0x142a868dc: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3643;

    // 0x142a868e4: add r9, rcx
    r9 = v7493;

    // 0x142a868e7: sub r15, rcx
    r15 = v7509;

    // 0x142a868ea: mov rax, qword ptr [rbp - 0x70]
    rax = v3625;

    // 0x142a868f2: add r15, r9
    r15 = v7523;

    // 0x142a868fc: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3710;

    // 0x142a86914: imul rcx, qword ptr [rbp - 0x88]
    rcx = t203;

    // 0x142a8691c: mov r9, qword ptr [rbp - 0x68]
    r9 = v3847;

    // 0x142a86920: sub rcx, r9
    rcx = t204;

    // 0x142a86923: sub rcx, r12
    rcx = t205;

    // 0x142a8692a: mov r15, rdx
    r15 = v7487;

    // 0x142a8692d: add rcx, r12
    rcx = v7163;

    // 0x142a86930: add r9, rcx
    r9 = t206;

    // 0x142a86933: neg rcx
    rcx = t207;

    // 0x142a8693e: add rcx, r9
    rcx = v7615;

    // 0x142a86948: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3741;

    // 0x142a86956: mov r12, r8
    r12 = v7390;

    // 0x142a86959: add r10, r13
    r10 = t208;

    // 0x142a8695c: sub r14, r13
    r14 = t209;

    // 0x142a8697a: add rdx, r14
    rdx = t210;

    // 0x142a8697d: mov r9, qword ptr [rbp - 0x90]
    r9 = v3860;

    // 0x142a86984: add r9, r14
    r9 = t211;

    // 0x142a86987: add rcx, r14
    rcx = t212;

    // 0x142a8698e: add r10, rdx
    r10 = v7669;

    // 0x142a86991: sub r9, rdx
    r9 = v7714;

    // 0x142a86994: sub rcx, rdx
    rcx = v7722;

    // 0x142a8699b: add r10, r9
    r10 = v7734;

    // 0x142a8699e: sub rcx, r9
    rcx = v7750;

    // 0x142a869a5: mov r8, rax
    r8 = v7539;

    // 0x142a869a8: add rcx, r10
    rcx = v7762;

    // 0x142a869bd: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6140;

    // 0x142a869cb: mov rdi, rdx
    rdi = v7815;

    // 0x142a869df: mov rdi, rsi
    rdi = v7517;

    // 0x142a869e2: add rdx, rcx
    rdx = v7827;

    // 0x142a869f7: imul rcx, qword ptr [rbp - 8]
    rcx = t213;

    // 0x142a869fc: mov rax, qword ptr [rbp - 0x50]
    rax = v7195;

    // 0x142a86a00: sub rbx, rax
    rbx = t214;

    // 0x142a86a0d: add rdx, rbx
    rdx = t215;

    // 0x142a86a14: sub rbx, rdx
    rbx = v7868;

    // 0x142a86a21: add rsi, rbx
    rsi = t216;

    // 0x142a86a24: add rsi, 0x4ba1c
    rsi = t217;

    // 0x142a86a2f: sub rbx, rsi
    rbx = v7890;

    // 0x142a86a3c: add rdi, rbx
    rdi = t218;

    // 0x142a86a43: add rcx, qword ptr [rbp - 0xa0]
    rcx = t219;

    // 0x142a86a4a: add rcx, rax
    rcx = t220;

    // 0x142a86a4d: add rcx, rdx
    rcx = v7950;

    // 0x142a86a50: add rcx, rsi
    rcx = v7958;

    // 0x142a86a53: add rcx, rdi
    rcx = v7966;

    // 0x142a86a60: add rax, rcx
    rax = t221;

    // 0x142a86a63: add rax, qword ptr [rbp - 0x48]
    rax = t222;

    // 0x142a86a6e: pop rbp
    rbp = v2057;

    // 0x1403fbb29: mov rsp, r12
    rsp = v7667;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6528;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7039;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7076;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7295;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7371;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7545;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7564;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7635;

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
    rbx = v7654;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7784;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403fbb39: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t223;
    *(uint8_t*)0x7fff001fee4e = t224;
    *(uint8_t*)0x7fff001fee4d = t225;
    *(uint8_t*)0x7fff001fee4c = t226;
    *(uint8_t*)0x7fff001fee4b = t227;
    *(uint8_t*)0x7fff001fee4a = t228;
    *(uint8_t*)0x7fff001fee49 = t229;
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
    *(uint8_t*)0x7fff001fee77 = t230;
    *(uint8_t*)0x7fff001fee76 = t231;
    *(uint8_t*)0x7fff001fee75 = t232;
    *(uint8_t*)0x7fff001fee74 = t233;
    *(uint8_t*)0x7fff001fee73 = t234;
    *(uint8_t*)0x7fff001fee72 = t235;
    *(uint8_t*)0x7fff001fee71 = t236;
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
    *(uint8_t*)0x7fff001fee97 = t237;
    *(uint8_t*)0x7fff001fee96 = t238;
    *(uint8_t*)0x7fff001fee95 = t239;
    *(uint8_t*)0x7fff001fee94 = t240;
    *(uint8_t*)0x7fff001fee93 = t241;
    *(uint8_t*)0x7fff001fee92 = t242;
    *(uint8_t*)0x7fff001fee91 = t243;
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
    *(uint8_t*)0x7fff001feecf = t244;
    *(uint8_t*)0x7fff001feece = t245;
    *(uint8_t*)0x7fff001feecd = t246;
    *(uint8_t*)0x7fff001feecc = t247;
    *(uint8_t*)0x7fff001feecb = t248;
    *(uint8_t*)0x7fff001feeca = t249;
    *(uint8_t*)0x7fff001feec9 = t250;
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
    *(uint8_t*)0x7fff001fee27 = t251;
    *(uint8_t*)0x7fff001fee26 = t252;
    *(uint8_t*)0x7fff001fee25 = t253;
    *(uint8_t*)0x7fff001fee24 = t254;
    *(uint8_t*)0x7fff001fee23 = t255;
    *(uint8_t*)0x7fff001fee22 = t256;
    *(uint8_t*)0x7fff001fee21 = t257;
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
    *(uint8_t*)0x7fff001fef2f = t258;
    *(uint8_t*)0x7fff001fef2e = t259;
    *(uint8_t*)0x7fff001fef2d = t260;
    *(uint8_t*)0x7fff001fef2c = t261;
    *(uint8_t*)0x7fff001fef2b = t262;
    *(uint8_t*)0x7fff001fef2a = t263;
    *(uint8_t*)0x7fff001fef29 = t264;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t265;
    *(uint8_t*)0x7fff001fef3e = t266;
    *(uint8_t*)0x7fff001fef3d = t267;
    *(uint8_t*)0x7fff001fef3c = t268;
    *(uint8_t*)0x7fff001fef3b = t269;
    *(uint8_t*)0x7fff001fef3a = t270;
    *(uint8_t*)0x7fff001fef39 = t271;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t272;
    *(uint8_t*)0x7fff001fef46 = t273;
    *(uint8_t*)0x7fff001fef45 = t274;
    *(uint8_t*)0x7fff001fef44 = t275;
    *(uint8_t*)0x7fff001fef43 = t276;
    *(uint8_t*)0x7fff001fef42 = t277;
    *(uint8_t*)0x7fff001fef41 = t278;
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
    *(uint8_t*)0x7fff001fef67 = t279;
    *(uint8_t*)0x7fff001fef66 = t280;
    *(uint8_t*)0x7fff001fef65 = t281;
    *(uint8_t*)0x7fff001fef64 = t282;
    *(uint8_t*)0x7fff001fef63 = t283;
    *(uint8_t*)0x7fff001fef62 = t284;
    *(uint8_t*)0x7fff001fef61 = t285;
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
    *(uint8_t*)0x7fff001fef97 = t286;
    *(uint8_t*)0x7fff001fef96 = t287;
    *(uint8_t*)0x7fff001fef95 = t288;
    *(uint8_t*)0x7fff001fef94 = t289;
    *(uint8_t*)0x7fff001fef93 = t290;
    *(uint8_t*)0x7fff001fef92 = t291;
    *(uint8_t*)0x7fff001fef91 = t292;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t293;
    *(uint8_t*)0x7fff001fef9e = t294;
    *(uint8_t*)0x7fff001fef9d = t295;
    *(uint8_t*)0x7fff001fef9c = t296;
    *(uint8_t*)0x7fff001fef9b = t297;
    *(uint8_t*)0x7fff001fef9a = t298;
    *(uint8_t*)0x7fff001fef99 = t299;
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
    *(uint8_t*)0x7fff001fefb7 = t300;
    *(uint8_t*)0x7fff001fefb6 = t301;
    *(uint8_t*)0x7fff001fefb5 = t302;
    *(uint8_t*)0x7fff001fefb4 = t303;
    *(uint8_t*)0x7fff001fefb3 = t304;
    *(uint8_t*)0x7fff001fefb2 = t305;
    *(uint8_t*)0x7fff001fefb1 = t306;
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

    // 0x14038eb0c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141dd4356: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141dd4367: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142a859fc: push rbp
    *(uint8_t*)0x7fff001fee37 = t279;
    *(uint8_t*)0x7fff001fee36 = t280;
    *(uint8_t*)0x7fff001fee35 = t281;
    *(uint8_t*)0x7fff001fee34 = t282;
    *(uint8_t*)0x7fff001fee33 = t283;
    *(uint8_t*)0x7fff001fee32 = t284;
    *(uint8_t*)0x7fff001fee31 = t285;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a85a0c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t307;
    *(uint8_t*)0x7fff001fedde = t308;
    *(uint8_t*)0x7fff001feddd = t309;
    *(uint8_t*)0x7fff001feddc = t310;
    *(uint8_t*)0x7fff001feddb = t311;
    *(uint8_t*)0x7fff001fedda = t312;
    *(uint8_t*)0x7fff001fedd9 = t313;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x142a85a25: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xc069a78f825c8a7e;

    // 0x142a85a28: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x98;
    *(uint8_t*)0x7fff001fee0e = 0x9c;
    *(uint8_t*)0x7fff001fee0d = 0xff;
    *(uint8_t*)0x7fff001fee0c = 0xbf;
    *(uint8_t*)0x7fff001fee0b = 0xf2;
    *(uint8_t*)0x7fff001fee0a = 0xd0;
    *(uint8_t*)0x7fff001fee09 = 0x1f;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x142a85a38: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2837;

    // 0x142a85a43: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2852;

    // 0x142a85a83: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x8b1fc731c7a9171;

    // 0x142a85b27: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t314;
    *(uint8_t*)0x7fff001fedee = t315;
    *(uint8_t*)0x7fff001feded = t316;
    *(uint8_t*)0x7fff001fedec = t317;
    *(uint8_t*)0x7fff001fedeb = t318;
    *(uint8_t*)0x7fff001fedea = t319;
    *(uint8_t*)0x7fff001fede9 = t320;
    *(uint64_t*)0x7fff001fede8 = v3038;

    // 0x142a85b79: cmp r8, rcx
    *(bytes<0>*)<sym> = t321;

    // 0x142a85b86: and r10d, eax
    *(bytes<0>*)<sym> = t322;

    // 0x142a85b89: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t323;
    *(uint8_t*)0x7fff001fee1e = t324;
    *(uint8_t*)0x7fff001fee1d = t325;
    *(uint8_t*)0x7fff001fee1c = t326;
    *(uint8_t*)0x7fff001fee1b = t327;
    *(uint8_t*)0x7fff001fee1a = t328;
    *(uint8_t*)0x7fff001fee19 = t329;
    *(uint64_t*)0x7fff001fee18 = v3216;

    // 0x142a85c06: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3360;

    // 0x142a85c1e: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v3289;

    // 0x142a85c44: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x55;
    *(uint8_t*)0x7fff001fed76 = 0xf8;
    *(uint8_t*)0x7fff001fed75 = 0x54;
    *(uint8_t*)0x7fff001fed74 = 0xe5;
    *(uint8_t*)0x7fff001fed73 = 0x3;
    *(uint8_t*)0x7fff001fed72 = 0xfc;
    *(uint8_t*)0x7fff001fed71 = 0xb8;
    *(uint64_t*)0x7fff001fed70 = v3349;

    // 0x142a85c5e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xae;
    *(uint8_t*)0x7fff001fed7e = 0x7b;
    *(uint8_t*)0x7fff001fed7d = 0xfc;
    *(uint8_t*)0x7fff001fed7c = 0xde;
    *(uint8_t*)0x7fff001fed7b = 0xd0;
    *(uint8_t*)0x7fff001fed7a = 0x64;
    *(uint8_t*)0x7fff001fed79 = 0x99;
    *(uint64_t*)0x7fff001fed78 = v3473;

    // 0x142a85ca7: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xc6;
    *(uint8_t*)0x7fff001fed86 = 0xd7;
    *(uint8_t*)0x7fff001fed85 = 0x95;
    *(uint8_t*)0x7fff001fed84 = 0x20;
    *(uint8_t*)0x7fff001fed83 = 0x1a;
    *(uint8_t*)0x7fff001fed82 = 0xbf;
    *(uint8_t*)0x7fff001fed81 = 0xcf;
    *(uint64_t*)0x7fff001fed80 = v3560;

    // 0x142a85cbd: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v2835;

    // 0x142a85ccd: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3625;

    // 0x142a85cd4: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3643;

    // 0x142a85cde: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3658;

    // 0x142a85cf6: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3676;

    // 0x142a85d10: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t330;
    *(uint8_t*)0x7fff001fed46 = t331;
    *(uint8_t*)0x7fff001fed45 = t332;
    *(uint8_t*)0x7fff001fed44 = t333;
    *(uint8_t*)0x7fff001fed43 = t334;
    *(uint8_t*)0x7fff001fed42 = t335;
    *(uint8_t*)0x7fff001fed41 = t336;
    *(uint64_t*)0x7fff001fed40 = v3710;

    // 0x142a85d3b: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t337;
    *(uint8_t*)0x7fff001fed3e = t338;
    *(uint8_t*)0x7fff001fed3d = t339;
    *(uint8_t*)0x7fff001fed3c = t340;
    *(uint8_t*)0x7fff001fed3b = t341;
    *(uint8_t*)0x7fff001fed3a = t342;
    *(uint8_t*)0x7fff001fed39 = t343;
    *(uint64_t*)0x7fff001fed38 = v3741;

    // 0x142a85d46: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x29;
    *(uint8_t*)0x7fff001fed9e = 0x6c;
    *(uint8_t*)0x7fff001fed9d = 0xe1;
    *(uint8_t*)0x7fff001fed9c = 0xf2;
    *(uint8_t*)0x7fff001fed9b = 0xe2;
    *(uint8_t*)0x7fff001fed9a = 0x55;
    *(uint8_t*)0x7fff001fed99 = 0xc7;
    *(uint64_t*)0x7fff001fed98 = v3756;

    // 0x142a85d52: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t344;
    *(uint8_t*)0x7fff001fed6e = t345;
    *(uint8_t*)0x7fff001fed6d = t346;
    *(uint8_t*)0x7fff001fed6c = t347;
    *(uint8_t*)0x7fff001fed6b = t348;
    *(uint8_t*)0x7fff001fed6a = t349;
    *(uint8_t*)0x7fff001fed69 = t350;
    *(uint64_t*)0x7fff001fed68 = v3769;

    // 0x142a85d5e: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t351;
    *(uint8_t*)0x7fff001fed56 = t352;
    *(uint8_t*)0x7fff001fed55 = t353;
    *(uint8_t*)0x7fff001fed54 = t354;
    *(uint8_t*)0x7fff001fed53 = t355;
    *(uint8_t*)0x7fff001fed52 = t356;
    *(uint8_t*)0x7fff001fed51 = t357;
    *(uint64_t*)0x7fff001fed50 = v3782;

    // 0x142a85d6d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t358;
    *(uint8_t*)0x7fff001fedae = t359;
    *(uint8_t*)0x7fff001fedad = t360;
    *(uint8_t*)0x7fff001fedac = t361;
    *(uint8_t*)0x7fff001fedab = t362;
    *(uint8_t*)0x7fff001fedaa = t363;
    *(uint8_t*)0x7fff001feda9 = t364;
    *(uint64_t*)0x7fff001feda8 = v3795;

    // 0x142a85d7c: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3808;

    // 0x142a85d8b: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t365;
    *(uint8_t*)0x7fff001fed4e = t366;
    *(uint8_t*)0x7fff001fed4d = t367;
    *(uint8_t*)0x7fff001fed4c = t368;
    *(uint8_t*)0x7fff001fed4b = t369;
    *(uint8_t*)0x7fff001fed4a = t370;
    *(uint8_t*)0x7fff001fed49 = t371;
    *(uint64_t*)0x7fff001fed48 = v3821;

    // 0x142a85d9a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3834;

    // 0x142a85da6: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t372;
    *(uint8_t*)0x7fff001fedce = t373;
    *(uint8_t*)0x7fff001fedcd = t374;
    *(uint8_t*)0x7fff001fedcc = t375;
    *(uint8_t*)0x7fff001fedcb = t376;
    *(uint8_t*)0x7fff001fedca = t377;
    *(uint8_t*)0x7fff001fedc9 = t378;
    *(uint64_t*)0x7fff001fedc8 = v3847;

    // 0x142a85db2: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t379;
    *(uint8_t*)0x7fff001feda6 = t380;
    *(uint8_t*)0x7fff001feda5 = t381;
    *(uint8_t*)0x7fff001feda4 = t382;
    *(uint8_t*)0x7fff001feda3 = t383;
    *(uint8_t*)0x7fff001feda2 = t384;
    *(uint8_t*)0x7fff001feda1 = t385;
    *(uint64_t*)0x7fff001feda0 = v3860;

    // 0x142a85dc9: mov r8d, r15d
    *(bytes<0>*)<sym> = t386;

    // 0x142a85dcc: and r8d, edx
    *(bytes<0>*)<sym> = t387;

    // 0x142a85dcf: lea eax, [rsi + r11]
    *(bytes<0>*)<sym> = t388;

    // 0x142a85dd3: and eax, edx
    *(bytes<0>*)<sym> = t389;

    // 0x142a85dd5: lea ecx, [rsi + r11]
    *(bytes<0>*)<sym> = t388;

    // 0x142a85dd9: add ecx, 0x58
    *(bytes<0>*)<sym> = t390;

    // 0x142a85ddc: and ecx, edx
    *(bytes<0>*)<sym> = t391;

    // 0x142a85dec: mov ebx, edi
    *(bytes<0>*)<sym> = t392;

    // 0x142a85dee: and ebx, edx
    *(bytes<0>*)<sym> = t393;

    // 0x142a85df8: cmp r8d, eax
    *(bytes<0>*)<sym> = t394;

    // 0x142a85dfe: add r9d, edx
    *(bytes<0>*)<sym> = t395;

    // 0x142a85e01: lea r11d, [r9 + rdi]
    *(bytes<0>*)<sym> = t396;

    // 0x142a85e08: and r14d, r10d
    *(bytes<0>*)<sym> = t397;

    // 0x142a85e0d: cmp ecx, 0x58
    *(bytes<0>*)<sym> = t398;

    // 0x142a85e13: add r11d, eax
    *(bytes<0>*)<sym> = t399;

    // 0x142a85e2e: cmp ebx, r14d
    *(bytes<0>*)<sym> = t400;

    // 0x142a85e35: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t401;

    // 0x142a85e46: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = t402;

    // 0x142a85e59: movzx eax, al
    *(bytes<0>*)<sym> = t403;
    *(bytes<0>*)<sym> = t404;

    // 0x142a85ea9: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t405;
    *(uint8_t*)0x7fff001fed8e = t406;
    *(uint8_t*)0x7fff001fed8d = t407;
    *(uint8_t*)0x7fff001fed8c = t408;
    *(uint8_t*)0x7fff001fed8b = t409;
    *(uint8_t*)0x7fff001fed8a = t410;
    *(uint8_t*)0x7fff001fed89 = t411;
    *(uint64_t*)0x7fff001fed88 = v3879;

    // 0x142a85eb0: lea edx, [rcx + r15]
    *(bytes<0>*)<sym> = t386;

    // 0x142a85eb9: and edx, eax
    *(bytes<0>*)<sym> = t412;

    // 0x142a85ebb: lea esi, [rcx + r15]
    *(bytes<0>*)<sym> = t386;

    // 0x142a85ebf: add esi, 0x58
    *(bytes<0>*)<sym> = t413;

    // 0x142a85ec2: and esi, eax
    *(bytes<0>*)<sym> = t414;

    // 0x142a85ed3: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a85edc: add edi, r9d
    *(bytes<0>*)<sym> = t392;

    // 0x142a85ee2: and r8d, r11d
    *(bytes<0>*)<sym> = t415;

    // 0x142a85ee7: cmp esi, 0x58
    *(bytes<0>*)<sym> = t416;

    // 0x142a85eed: add edi, edx
    *(bytes<0>*)<sym> = t417;

    // 0x142a85f00: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a85f06: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a85f16: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t418;

    // 0x142a85f25: movzx eax, dl
    *(bytes<0>*)<sym> = t419;
    *(bytes<0>*)<sym> = t420;

    // 0x142a85f90: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4464;

    // 0x142a85f9e: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a85fa8: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a85fb2: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x142a85fdd: cmp cl, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a85fe6: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a85ff4: cmp al, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a85fff: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a8603c: cmp r11, rax
    *(bytes<0>*)<sym> = 0x8b1fc731c7a9172;

    // 0x142a86113: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x9d;
    *(uint8_t*)0x7fff001fee16 = 0xff;
    *(uint8_t*)0x7fff001fee15 = 0xf2;
    *(uint8_t*)0x7fff001fee14 = 0x8c;
    *(uint8_t*)0x7fff001fee13 = 0x55;
    *(uint8_t*)0x7fff001fee12 = 0x58;
    *(uint8_t*)0x7fff001fee11 = 0x15;
    *(uint64_t*)0x7fff001fee10 = v5089;

    // 0x142a8612a: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5131;

    // 0x142a86131: mov qword ptr [rax + r15], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5131;

    // 0x142a86250: cmp edi, 0x7f1e233f
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a8625d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a86271: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x39;
    *(uint8_t*)0x7fff001fee1e = 0xb4;
    *(uint8_t*)0x7fff001fee1d = 0xac;
    *(uint8_t*)0x7fff001fee1c = 0x95;
    *(uint8_t*)0x7fff001fee1b = 0xfc;
    *(uint8_t*)0x7fff001fee1a = 0x78;
    *(uint8_t*)0x7fff001fee19 = 0x8c;
    *(uint64_t*)0x7fff001fee18 = v5543;

    // 0x142a863f6: mov qword ptr [rcx + r10], rdx
    *(uint8_t*)0x7fff001ff00f = 0x39;
    *(uint8_t*)0x7fff001ff00e = 0xb4;
    *(uint8_t*)0x7fff001ff00d = 0xac;
    *(uint8_t*)0x7fff001ff00c = 0x95;
    *(uint8_t*)0x7fff001ff00b = 0xfc;
    *(uint8_t*)0x7fff001ff00a = 0x78;
    *(uint8_t*)0x7fff001ff009 = 0x8c;
    *(uint64_t*)0x7fff001ff008 = v5692;

    // 0x142a8640e: cmp r14, rcx
    *(bytes<0>*)<sym> = t421;

    // 0x142a86419: and ecx, r8d
    *(bytes<0>*)<sym> = t422;

    // 0x142a8641f: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t423;
    *(uint8_t*)0x7fff001fee2e = t424;
    *(uint8_t*)0x7fff001fee2d = t425;
    *(uint8_t*)0x7fff001fee2c = t426;
    *(uint8_t*)0x7fff001fee2b = t427;
    *(uint8_t*)0x7fff001fee2a = t428;
    *(uint8_t*)0x7fff001fee29 = t429;
    *(uint64_t*)0x7fff001fee28 = v6013;

    // 0x142a86491: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0xee;
    *(uint8_t*)0x7fff001fedf6 = 0xa3;
    *(uint8_t*)0x7fff001fedf5 = 0x7b;
    *(uint8_t*)0x7fff001fedf4 = 0x6a;
    *(uint8_t*)0x7fff001fedf3 = 0x86;
    *(uint8_t*)0x7fff001fedf2 = 0x45;
    *(uint8_t*)0x7fff001fedf1 = 0x1e;
    *(uint64_t*)0x7fff001fedf0 = v6140;

    // 0x142a86539: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t430;
    *(uint8_t*)0x7fff001fedee = t431;
    *(uint8_t*)0x7fff001feded = t432;
    *(uint8_t*)0x7fff001fedec = t433;
    *(uint8_t*)0x7fff001fedeb = t434;
    *(uint8_t*)0x7fff001fedea = t435;
    *(uint8_t*)0x7fff001fede9 = t436;
    *(uint64_t*)0x7fff001fede8 = v6348;

    // 0x142a8653d: mov ecx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t437;

    // 0x142a86562: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6190;

    // 0x142a86680: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a86687: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x262a816e;

    // 0x142a866be: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a866cc: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a866d7: cmp edx, edi
    *(bytes<0>*)<sym> = 0x2bd433ed;

    // 0x142a866dd: mov qword ptr [rdx], r11
    *(uint8_t*)0x7fff001fee47 = t430;
    *(uint8_t*)0x7fff001fee46 = t431;
    *(uint8_t*)0x7fff001fee45 = t432;
    *(uint8_t*)0x7fff001fee44 = t433;
    *(uint8_t*)0x7fff001fee43 = t434;
    *(uint8_t*)0x7fff001fee42 = t435;
    *(uint8_t*)0x7fff001fee41 = t436;
    *(uint64_t*)0x7fff001fee40 = v6348;

    // 0x142a866e0: mov qword ptr [rdx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t438;
    *(uint8_t*)0x7fff001fee4e = t439;
    *(uint8_t*)0x7fff001fee4d = t440;
    *(uint8_t*)0x7fff001fee4c = t441;
    *(uint8_t*)0x7fff001fee4b = t376;
    *(uint8_t*)0x7fff001fee4a = t377;
    *(uint8_t*)0x7fff001fee49 = t378;
    *(uint64_t*)0x7fff001fee48 = v6528;

    // 0x142a86718: mov qword ptr [rsi + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t442;
    *(uint8_t*)0x7fff001fee76 = t443;
    *(uint8_t*)0x7fff001fee75 = t444;
    *(uint8_t*)0x7fff001fee74 = t445;
    *(uint8_t*)0x7fff001fee73 = t446;
    *(uint8_t*)0x7fff001fee72 = t447;
    *(uint8_t*)0x7fff001fee71 = t448;
    *(uint64_t*)0x7fff001fee70 = v7039;

    // 0x142a86743: mov qword ptr [rsi + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t449;
    *(uint8_t*)0x7fff001fee96 = t450;
    *(uint8_t*)0x7fff001fee95 = t451;
    *(uint8_t*)0x7fff001fee94 = t452;
    *(uint8_t*)0x7fff001fee93 = t453;
    *(uint8_t*)0x7fff001fee92 = t454;
    *(uint8_t*)0x7fff001fee91 = t455;
    *(uint64_t*)0x7fff001fee90 = v7076;

    // 0x142a86795: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x39;
    *(uint8_t*)0x7fff001fedde = 0xb4;
    *(uint8_t*)0x7fff001feddd = 0xac;
    *(uint8_t*)0x7fff001feddc = 0x95;
    *(uint8_t*)0x7fff001feddb = 0xfc;
    *(uint8_t*)0x7fff001fedda = 0x78;
    *(uint8_t*)0x7fff001fedd9 = 0x8c;
    *(uint64_t*)0x7fff001fedd8 = v7136;

    // 0x142a867ce: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t456;
    *(uint8_t*)0x7fff001fede6 = t457;
    *(uint8_t*)0x7fff001fede5 = t458;
    *(uint8_t*)0x7fff001fede4 = t459;
    *(uint8_t*)0x7fff001fede3 = t460;
    *(uint8_t*)0x7fff001fede2 = t461;
    *(uint8_t*)0x7fff001fede1 = t462;
    *(uint64_t*)0x7fff001fede0 = v7195;

    // 0x142a86820: mov qword ptr [rax + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t463;
    *(uint8_t*)0x7fff001feece = t464;
    *(uint8_t*)0x7fff001feecd = t465;
    *(uint8_t*)0x7fff001feecc = t466;
    *(uint8_t*)0x7fff001feecb = t467;
    *(uint8_t*)0x7fff001feeca = t468;
    *(uint8_t*)0x7fff001feec9 = t469;
    *(uint64_t*)0x7fff001feec8 = v7295;

    // 0x142a86860: mov qword ptr [rax + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t470;
    *(uint8_t*)0x7fff001fef2e = t471;
    *(uint8_t*)0x7fff001fef2d = t472;
    *(uint8_t*)0x7fff001fef2c = t473;
    *(uint8_t*)0x7fff001fef2b = t474;
    *(uint8_t*)0x7fff001fef2a = t475;
    *(uint8_t*)0x7fff001fef29 = t476;
    *(uint64_t*)0x7fff001fef28 = v7371;

    // 0x142a868f5: mov qword ptr [r8 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = 0x39;
    *(uint8_t*)0x7fff001fef36 = 0xb4;
    *(uint8_t*)0x7fff001fef35 = 0xac;
    *(uint8_t*)0x7fff001fef34 = 0x95;
    *(uint8_t*)0x7fff001fef33 = 0xfc;
    *(uint8_t*)0x7fff001fef32 = 0x78;
    *(uint8_t*)0x7fff001fef31 = 0x8c;
    *(uint64_t*)0x7fff001fef30 = v7545;

    // 0x142a86903: mov qword ptr [r8 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t477;
    *(uint8_t*)0x7fff001fef3e = t478;
    *(uint8_t*)0x7fff001fef3d = t479;
    *(uint8_t*)0x7fff001fef3c = t480;
    *(uint8_t*)0x7fff001fef3b = t481;
    *(uint8_t*)0x7fff001fef3a = t482;
    *(uint8_t*)0x7fff001fef39 = t483;
    *(uint64_t*)0x7fff001fef38 = v7564;

    // 0x142a86941: mov qword ptr [r8 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t484;
    *(uint8_t*)0x7fff001fef46 = t485;
    *(uint8_t*)0x7fff001fef45 = t486;
    *(uint8_t*)0x7fff001fef44 = t487;
    *(uint8_t*)0x7fff001fef43 = t488;
    *(uint8_t*)0x7fff001fef42 = t489;
    *(uint8_t*)0x7fff001fef41 = t490;
    *(uint64_t*)0x7fff001fef40 = v7635;

    // 0x142a8694f: mov qword ptr [r8 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t491;
    *(uint8_t*)0x7fff001fef96 = t492;
    *(uint8_t*)0x7fff001fef95 = t493;
    *(uint8_t*)0x7fff001fef94 = t494;
    *(uint8_t*)0x7fff001fef93 = t495;
    *(uint8_t*)0x7fff001fef92 = t496;
    *(uint8_t*)0x7fff001fef91 = t497;
    *(uint64_t*)0x7fff001fef90 = v7654;

    // 0x142a869ab: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t498;
    *(uint8_t*)0x7fff001fefb6 = t499;
    *(uint8_t*)0x7fff001fefb5 = t500;
    *(uint8_t*)0x7fff001fefb4 = t501;
    *(uint8_t*)0x7fff001fefb3 = t502;
    *(uint8_t*)0x7fff001fefb2 = t503;
    *(uint8_t*)0x7fff001fefb1 = t504;
    *(uint64_t*)0x7fff001fefb0 = v7784;

    // 0x142a869e5: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xd6;
    *(uint8_t*)0x7fff001fefde = 0xc6;
    *(uint8_t*)0x7fff001fefdd = 0x57;
    *(uint8_t*)0x7fff001fefdc = 0x6f;
    *(uint8_t*)0x7fff001fefdb = 0x76;
    *(uint8_t*)0x7fff001fefda = 0xf2;
    *(uint8_t*)0x7fff001fefd9 = 0xad;
    *(uint64_t*)0x7fff001fefd8 = v7841;

    // 0x1403fbb2c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xbb;
    *(uint64_t*)0x7fff001fee38 = 0x1403fbb31;

    // 0x1403fbb39: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xbb;
    *(uint64_t*)0x7fff001feff8 = 0x1403fbb3d;

    // 0x39b4ac95fc78d2aa: add byte ptr [rax], al
    *(uint8_t*)0x39b4ac95fc788cfc = 0xa0;
```
