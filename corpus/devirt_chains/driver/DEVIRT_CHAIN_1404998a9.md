# Devirtualized pseudocode — chain driver_1404998a9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404998a9` |
| seed | `0x5fb523a6f846e5ab` |
| insns_emulated | `3895` |
| expected_insns | `1022` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7c1d2b8ab2708722` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1004 |
| raw mem_writes | 6772 |
| stmts after lifting | 2312 |
| constant-only writes before fold | 1264 |
| constant-only writes after fold  | 1264 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 698 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.25 |

## Final register state (meta.final_regs)

```
   rax = 0x7c1d2b8ab2707176
   rcx = 0x1a6435304b3e4fd
   rdx = 0x98d149b9e8f0c72c
   r12 = 0x863acc4747d6746
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0x7c1d2b8ab2708724
```

## CSE common sub-expressions

```
    t1 = (v2917 - v2794)
    t2 = (v2919 - v2910)
    t3 = (v2935 + v2927)
    t4 = (v2910 + v2794)
    t5 = (v2949 + v2945)
    t6 = (v3144 - v2794)
    t7 = (v3160 + v3152)
    t8 = (v3202 - v3170)
    t9 = (v3218 + v3210)
   t10 = (v2978 + v2794)
   t11 = (v3228 + v3012)
   t12 = (v3236 + v3170)
   t13 = (v3244 + v3252)
   t14 = (v3966 ^ v3964)
   t15 = (v3968 * v3964)
   t16 = (v3979 >> 0x3c)
   t17 = (v3988 >> 0x20)
   t18 = (v3990 >> (zext<64>(extract<7:0>(v3981)) & 0x3f))
   t19 = (v4006 ^ v4004)
   t20 = (v4008 * v4004)
   t21 = (v4019 >> 0x3c)
   t22 = (v4028 >> 0x20)
   t23 = (v4030 >> (zext<64>(extract<7:0>(v4021)) & 0x3f))
   t24 = (v3997 ^ v3975)
   t25 = (v4044 * v3964)
   t26 = (v4037 ^ v4015)
   t27 = (v4055 * v4004)
   t28 = (v4062 ^ v4051)
   t29 = (v4073 ^ v4066)
   t30 = (v4097 ^ v4095)
   t31 = (v4099 * v4095)
   t32 = (v4110 >> 0x3c)
   t33 = (v4119 >> 0x20)
   t34 = (v4121 >> (zext<64>(extract<7:0>(v4112)) & 0x3f))
   t35 = (v4128 ^ v4106)
   t36 = (v4135 * v4095)
   t37 = (v4142 ^ v4051)
   t38 = (v4153 ^ v4146)
   t39 = (v4177 ^ v4175)
   t40 = (v4190 * v4175)
   t41 = (v4201 >> 0x3c)
   t42 = (v4210 >> 0x20)
   t43 = (v4212 >> (zext<64>(extract<7:0>(v4203)) & 0x3f))
   t44 = (v4219 ^ v4197)
   t45 = (v4226 * v4175)
   t46 = (v4233 ^ v4051)
   t47 = (v4244 ^ v4237)
   t48 = (v4304 | v4082)
   t49 = (v4306 | v4246)
   t50 = concat(0x0, ((v4325 == 1) ? 0x1 : 0x0))
   t51 = (v3962 ^ v4331)
   t52 = (v4333 * v4331)
   t53 = (v4344 >> 0x3c)
   t54 = (v4353 >> 0x20)
   t55 = (v4355 >> (zext<64>(extract<7:0>(v4346)) & 0x3f))
   t56 = zext<?>(v4369)
   t57 = (v4362 ^ v4340)
   t58 = (v4388 * v4331)
   t59 = (v4395 ^ v4051)
   t60 = (v4399 - v4406)
   t61 = (v4422 + v4414)
   t62 = (v4424 * v4370)
   t63 = (v4432 + v4406)
   t64 = (v4581 - v4436)
   t65 = (v5060 - v4436)
   t66 = (v5062 - v4604)
   t67 = (v5078 + v5070)
   t68 = (v5290 + v4436)
   t69 = (v5300 - v5292)
   t70 = (v5493 - v4436)
   t71 = (v5495 - v4604)
   t72 = (v5511 - v5323)
   t73 = (v5527 + v5519)
   t74 = (v5292 + v4834)
   t75 = (v5537 + v5323)
   t76 = (v5553 + v5545)
   t77 = (v5752 | v5754)
   t78 = (v4847 - v5745)
   t79 = (v5782 * v5756)
   t80 = (v5745 + v5784)
   t81 = (v5796 - v5788)
   t82 = (v5784 + v5806)
   t83 = (v5774 - v5810)
   t84 = (v5788 + v5806)
   t85 = (v6000 - v5788)
   t86 = (v6002 - v5806)
   t87 = (v6026 + v5892)
   t88 = (v6080 - v6078)
   t89 = concat(extract<63:8>(v5806), 0x74)
   t90 = -(v6078)
   t91 = (v6177 + v6169)
   t92 = (v6265 | v4155)
   t93 = (v6287 | v6294)
   t94 = (v6296 | v5900)
   t95 = concat(extract<63:8>(v6303), 0x0)
   t96 = (v6267 | v4075)
   t97 = concat(extract<63:8>(v6365), ((v6370 == 0) ? 0x1 : 0x0))
   t98 = (v6374 * v6078)
   t99 = concat(extract<63:8>(v6365), (((v6370 == 0) ? 0x1 : 0x0) & 0x74))
  t100 = concat(0x0, (0x1 | (((v6370 == 0) ? 0x1 : 0x0) & 0x74)))
  t101 = zext<?>(v6404)
  t102 = (v6405 * v6348)
  t103 = (v6411 - v6407)
  t104 = (v6348 - v6407)
  t105 = (v6474 + v6447)
  t106 = (v6278 | v6294)
  t107 = (v6486 * v6493)
  t108 = (v6501 * v6495)
  t109 = (v6495 * v6507)
  t110 = (v6513 * v6493)
  t111 = (v6519 * v6493)
  t112 = (v6493 * v6499)
  t113 = (v6521 + v6509)
  t114 = (v6525 + v6509)
  t115 = (v6503 + v6515)
  t116 = (v6567 + v5993)
  t117 = (v6583 + v6559)
  t118 = zext<?>(v6864)
  t119 = (v6871 ^ v6869)
  t120 = (v6873 * v6869)
  t121 = (v6884 >> 0x3c)
  t122 = (v6893 >> 0x20)
  t123 = (v6895 >> (zext<64>(extract<7:0>(v6886)) & 0x3f))
  t124 = (v6902 ^ v6880)
  t125 = (v6926 * v6869)
  t126 = (v6939 ^ v6937)
  t127 = (v6941 * v6937)
  t128 = (v6952 >> 0x3c)
  t129 = (v6961 >> 0x20)
  t130 = (v6963 >> (zext<64>(extract<7:0>(v6954)) & 0x3f))
  t131 = (v6970 ^ v6948)
  t132 = (v6977 * v6937)
  t133 = (v6933 ^ v6984)
  t134 = (v6995 ^ v6988)
  t135 = (v7006 ^ v7004)
  t136 = (v7008 * v7004)
  t137 = (v7019 >> 0x3c)
  t138 = (v7028 >> 0x20)
  t139 = (v7030 >> (zext<64>(extract<7:0>(v7021)) & 0x3f))
  t140 = (v7037 ^ v7015)
  t141 = (v7044 * v7004)
  t142 = (v7051 ^ v6984)
  t143 = (v7062 ^ v7055)
  t144 = (v6865 ^ v7071)
  t145 = (v7073 * v7071)
  t146 = (v7084 >> 0x3c)
  t147 = (v7093 >> 0x20)
  t148 = (v7095 >> (zext<64>(extract<7:0>(v7086)) & 0x3f))
  t149 = (v7064 | v6997)
  t150 = (v7102 ^ v7080)
  t151 = (v7116 * v7071)
  t152 = (v7123 ^ v6984)
  t153 = (v7134 ^ v7127)
  t154 = (v7136 | v7109)
  t155 = concat(0x0, ((v7161 == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v7273)
  t157 = concat(0xe62b58, (0x1 & ((v7161 == 1) ? 0x1 : 0x0)))
  t158 = concat(extract<63:8>(v7274), (extract<7:0>((v7263 + v7254)) - (0x1 & ((v7161 == 1) ? 0x1 : 0x0))))
  t159 = concat(extract<63:8>(v7283), (extract<7:0>((v7263 + v7254)) & 0x1f))
  t160 = concat(extract<63:8>(v7274), ((extract<7:0>((v7263 + v7254)) - (0x1 & ((v7161 == 1) ? 0x1 : 0x0))) & 0x1f))
  t161 = concat(0x0, (((~(v7333) & ~(v7337)) == 1) ? 0x1 : 0x0))
  t162 = concat(0xe62b58, zext<?>(v7343))
  t163 = concat(0xe62b58, (zext<?>(v7343) - (((~(v7333) & ~(v7337)) == 1) ? 0x1 : 0x0)))
  t164 = concat(0xe62b58, ((zext<?>(v7343) - (((~(v7333) & ~(v7337)) == 1) ? 0x1 : 0x0)) << 0x5))
  t165 = concat(0xe62b58, (((zext<?>(v7343) - (((~(v7333) & ~(v7337)) == 1) ? 0x1 : 0x0)) << 0x5) | ((extract<7:0>((v7263 + v7254)) - (0x1 & ((v7161 == 1) ? 0x1 : 0x0))) & 0x1f)))
  t166 = (v7389 & 0xffffffffffffff00)
  t167 = zext<?>(v7399)
  t168 = (v7400 | v7391)
  t169 = (v7409 - v7402)
  t170 = (v7411 * v6303)
  t171 = (v7419 + v7402)
  t172 = zext<?>(v7444)
  t173 = zext<?>(v7462)
  t174 = (v7470 * v7454)
  t175 = -(v7477)
  t176 = (v7497 + v7477)
  t177 = (v7760 * v4370)
  t178 = (v7750 - v7768)
  t179 = (v7780 + v7772)
  t180 = (v7772 - v7790)
  t181 = (v7802 + v7794)
  t182 = (v7824 + v7816)
  t183 = (v7816 - v7834)
  t184 = (v7846 + v7838)
  t185 = (v7868 + v7768)
  t186 = (v7876 + v7790)
  t187 = (v7892 + v7834)
  t188 = (v7916 + v7908)
  t189 = (v7918 + v7165)
  t190 = zext<?>(v8132)
  t191 = zext<?>(v8135)
  t192 = (v8142 * v8140)
  t193 = (v8148 >> 0x20)
  t194 = (v8157 >> 0x3c)
  t195 = (v8150 >> (zext<64>(extract<7:0>(v8159)) & 0x3f))
  t196 = (v8166 ^ v8144)
  t197 = (v8175 * v8140)
  t198 = (v8182 ^ v8138)
  t199 = (v8193 * v8186)
  t200 = (v8199 ^ v8138)
  t201 = (v8201 ^ v8195)
  t202 = (v8215 * v8186)
  t203 = (v8221 ^ v8217)
  t204 = (v8173 * v8186)
  t205 = (v8234 - v8230)
  t206 = extract<63:56>(v2048)
  t207 = extract<55:48>(v2048)
  t208 = extract<47:40>(v2048)
  t209 = extract<39:32>(v2048)
  t210 = extract<31:24>(v2048)
  t211 = extract<23:16>(v2048)
  t212 = extract<15:8>(v2048)
  t213 = extract<63:56>(v2050)
  t214 = extract<55:48>(v2050)
  t215 = extract<47:40>(v2050)
  t216 = extract<39:32>(v2050)
  t217 = extract<31:24>(v2050)
  t218 = extract<23:16>(v2050)
  t219 = extract<15:8>(v2050)
  t220 = extract<63:56>(v2054)
  t221 = extract<55:48>(v2054)
  t222 = extract<47:40>(v2054)
  t223 = extract<39:32>(v2054)
  t224 = extract<31:24>(v2054)
  t225 = extract<23:16>(v2054)
  t226 = extract<15:8>(v2054)
  t227 = extract<63:56>(v2058)
  t228 = extract<55:48>(v2058)
  t229 = extract<47:40>(v2058)
  t230 = extract<39:32>(v2058)
  t231 = extract<31:24>(v2058)
  t232 = extract<23:16>(v2058)
  t233 = extract<15:8>(v2058)
  t234 = extract<63:56>(v2056)
  t235 = extract<55:48>(v2056)
  t236 = extract<47:40>(v2056)
  t237 = extract<39:32>(v2056)
  t238 = extract<31:24>(v2056)
  t239 = extract<23:16>(v2056)
  t240 = extract<15:8>(v2056)
  t241 = extract<63:56>(v2051)
  t242 = extract<55:48>(v2051)
  t243 = extract<47:40>(v2051)
  t244 = extract<39:32>(v2051)
  t245 = extract<31:24>(v2051)
  t246 = extract<23:16>(v2051)
  t247 = extract<15:8>(v2051)
  t248 = extract<63:56>(v2053)
  t249 = extract<55:48>(v2053)
  t250 = extract<47:40>(v2053)
  t251 = extract<39:32>(v2053)
  t252 = extract<31:24>(v2053)
  t253 = extract<23:16>(v2053)
  t254 = extract<15:8>(v2053)
  t255 = extract<63:56>(v2055)
  t256 = extract<55:48>(v2055)
  t257 = extract<47:40>(v2055)
  t258 = extract<39:32>(v2055)
  t259 = extract<31:24>(v2055)
  t260 = extract<23:16>(v2055)
  t261 = extract<15:8>(v2055)
  t262 = extract<63:56>(v2057)
  t263 = extract<55:48>(v2057)
  t264 = extract<47:40>(v2057)
  t265 = extract<39:32>(v2057)
  t266 = extract<31:24>(v2057)
  t267 = extract<23:16>(v2057)
  t268 = extract<15:8>(v2057)
  t269 = extract<63:56>(v2403)
  t270 = extract<55:48>(v2403)
  t271 = extract<47:40>(v2403)
  t272 = extract<39:32>(v2403)
  t273 = extract<31:24>(v2403)
  t274 = extract<23:16>(v2403)
  t275 = extract<15:8>(v2403)
  t276 = extract<63:56>(v2059)
  t277 = extract<55:48>(v2059)
  t278 = extract<47:40>(v2059)
  t279 = extract<39:32>(v2059)
  t280 = extract<31:24>(v2059)
  t281 = extract<23:16>(v2059)
  t282 = extract<15:8>(v2059)
  t283 = extract<63:56>(v2049)
  t284 = extract<55:48>(v2049)
  t285 = extract<47:40>(v2049)
  t286 = extract<39:32>(v2049)
  t287 = extract<31:24>(v2049)
  t288 = extract<23:16>(v2049)
  t289 = extract<15:8>(v2049)
  t290 = extract<63:56>(v2957)
  t291 = extract<55:48>(v2957)
  t292 = extract<47:40>(v2957)
  t293 = extract<39:32>(v2957)
  t294 = extract<31:24>(v2957)
  t295 = extract<23:16>(v2957)
  t296 = extract<15:8>(v2957)
  t297 = extract<63:56>(v3256)
  t298 = extract<55:48>(v3256)
  t299 = extract<47:40>(v3256)
  t300 = extract<39:32>(v3256)
  t301 = extract<31:24>(v3256)
  t302 = extract<23:16>(v3256)
  t303 = extract<15:8>(v3256)
  t304 = extract<63:56>(v4075)
  t305 = extract<55:48>(v4075)
  t306 = extract<47:40>(v4075)
  t307 = extract<39:32>(v4075)
  t308 = extract<31:24>(v4075)
  t309 = extract<23:16>(v4075)
  t310 = extract<15:8>(v4075)
  t311 = extract<63:56>(v4155)
  t312 = extract<55:48>(v4155)
  t313 = extract<47:40>(v4155)
  t314 = extract<39:32>(v4155)
  t315 = extract<31:24>(v4155)
  t316 = extract<23:16>(v4155)
  t317 = extract<15:8>(v4155)
  t318 = extract<63:56>(v3962)
  t319 = extract<55:48>(v3962)
  t320 = extract<47:40>(v3962)
  t321 = extract<39:32>(v3962)
  t322 = extract<31:24>(v3962)
  t323 = extract<23:16>(v3962)
  t324 = extract<15:8>(v3962)
  t325 = extract<63:56>(v4246)
  t326 = extract<55:48>(v4246)
  t327 = extract<47:40>(v4246)
  t328 = extract<39:32>(v4246)
  t329 = extract<31:24>(v4246)
  t330 = extract<23:16>(v4246)
  t331 = extract<15:8>(v4246)
  t332 = (extract<31:0>(v4329) & 0x1)
  t333 = extract<63:56>(v4370)
  t334 = extract<55:48>(v4370)
  t335 = extract<47:40>(v4370)
  t336 = extract<39:32>(v4370)
  t337 = extract<31:24>(v4369)
  t338 = extract<23:16>(v4369)
  t339 = extract<15:8>(v4369)
  t340 = extract<63:56>(v4849)
  t341 = extract<55:48>(v4849)
  t342 = extract<47:40>(v4849)
  t343 = extract<39:32>(v4849)
  t344 = extract<31:24>(v4849)
  t345 = extract<23:16>(v4849)
  t346 = extract<15:8>(v4849)
  t347 = extract<63:56>(v4862)
  t348 = extract<55:48>(v4862)
  t349 = extract<47:40>(v4862)
  t350 = extract<39:32>(v4862)
  t351 = extract<31:24>(v4862)
  t352 = extract<23:16>(v4862)
  t353 = extract<15:8>(v4862)
  t354 = extract<63:56>(v4888)
  t355 = extract<55:48>(v4888)
  t356 = extract<47:40>(v4888)
  t357 = extract<39:32>(v4888)
  t358 = extract<31:24>(v4888)
  t359 = extract<23:16>(v4888)
  t360 = extract<15:8>(v4888)
  t361 = extract<63:56>(v4901)
  t362 = extract<55:48>(v4901)
  t363 = extract<47:40>(v4901)
  t364 = extract<39:32>(v4901)
  t365 = extract<31:24>(v4901)
  t366 = extract<23:16>(v4901)
  t367 = extract<15:8>(v4901)
  t368 = extract<63:56>(v4914)
  t369 = extract<55:48>(v4914)
  t370 = extract<47:40>(v4914)
  t371 = extract<39:32>(v4914)
  t372 = extract<31:24>(v4914)
  t373 = extract<23:16>(v4914)
  t374 = extract<15:8>(v4914)
  t375 = extract<63:56>(v4927)
  t376 = extract<55:48>(v4927)
  t377 = extract<47:40>(v4927)
  t378 = extract<39:32>(v4927)
  t379 = extract<31:24>(v4927)
  t380 = extract<23:16>(v4927)
  t381 = extract<15:8>(v4927)
  t382 = extract<63:56>(v5578)
  t383 = extract<55:48>(v5578)
  t384 = extract<47:40>(v5578)
  t385 = extract<39:32>(v5578)
  t386 = extract<31:24>(v5578)
  t387 = extract<23:16>(v5578)
  t388 = extract<15:8>(v5578)
  t389 = extract<63:56>(v5756)
  t390 = extract<55:48>(v5756)
  t391 = extract<47:40>(v5756)
  t392 = extract<39:32>(v5756)
  t393 = extract<31:24>(v5756)
  t394 = extract<23:16>(v5756)
  t395 = extract<15:8>(v5756)
  t396 = extract<63:56>(v6030)
  t397 = extract<55:48>(v6030)
  t398 = extract<47:40>(v6030)
  t399 = extract<39:32>(v6030)
  t400 = extract<31:24>(v6030)
  t401 = extract<23:16>(v6030)
  t402 = extract<15:8>(v6030)
  t403 = extract<63:56>(v6181)
  t404 = extract<55:48>(v6181)
  t405 = extract<47:40>(v6181)
  t406 = extract<39:32>(v6181)
  t407 = extract<31:24>(v6181)
  t408 = extract<23:16>(v6181)
  t409 = extract<15:8>(v6181)
  t410 = extract<63:56>(v6223)
  t411 = extract<55:48>(v6223)
  t412 = extract<47:40>(v6223)
  t413 = extract<39:32>(v6223)
  t414 = extract<31:24>(v6223)
  t415 = extract<23:16>(v6223)
  t416 = extract<15:8>(v6223)
  t417 = extract<63:56>(v6303)
  t418 = extract<55:48>(v6303)
  t419 = extract<47:40>(v6303)
  t420 = extract<39:32>(v6303)
  t421 = extract<31:24>(v6303)
  t422 = extract<23:16>(v6303)
  t423 = extract<15:8>(v6303)
  t424 = (0x1 | (((v6370 == 0) ? 0x1 : 0x0) & 0x74))
  t425 = zext<?>(v6403)
  t426 = extract<7:0>(v6515)
  t427 = zext<?>(v6863)
  t428 = extract<63:56>(v7165)
  t429 = extract<55:48>(v7165)
  t430 = extract<47:40>(v7165)
  t431 = extract<39:32>(v7165)
  t432 = extract<31:24>(v7165)
  t433 = extract<23:16>(v7165)
  t434 = extract<15:8>(v7165)
  t435 = extract<63:56>(v7178)
  t436 = extract<55:48>(v7178)
  t437 = extract<47:40>(v7178)
  t438 = extract<39:32>(v7178)
  t439 = extract<31:24>(v7178)
  t440 = extract<23:16>(v7178)
  t441 = extract<15:8>(v7178)
  t442 = extract<63:56>(v7191)
  t443 = extract<55:48>(v7191)
  t444 = extract<47:40>(v7191)
  t445 = extract<39:32>(v7191)
  t446 = extract<31:24>(v7191)
  t447 = extract<23:16>(v7191)
  t448 = extract<15:8>(v7191)
  t449 = extract<63:56>(v7204)
  t450 = extract<55:48>(v7204)
  t451 = extract<47:40>(v7204)
  t452 = extract<39:32>(v7204)
  t453 = extract<31:24>(v7204)
  t454 = extract<23:16>(v7204)
  t455 = extract<15:8>(v7204)
  t456 = extract<63:56>(v6478)
  t457 = extract<55:48>(v6478)
  t458 = extract<47:40>(v6478)
  t459 = extract<39:32>(v6478)
  t460 = extract<31:24>(v6478)
  t461 = extract<23:16>(v6478)
  t462 = extract<15:8>(v6478)
  t463 = extract<63:56>(v6595)
  t464 = extract<55:48>(v6595)
  t465 = extract<47:40>(v6595)
  t466 = extract<39:32>(v6595)
  t467 = extract<31:24>(v6595)
  t468 = extract<23:16>(v6595)
  t469 = extract<15:8>(v6595)
  t470 = extract<31:0>((v7263 + v7254))
  t471 = (((extract<7:0>((v7263 + v7254)) - (0x1 & ((v7161 == 1) ? 0x1 : 0x0))) & 0x1f) - (extract<7:0>((v7263 + v7254)) & 0x1f))
  t472 = ((extract<7:0>((v7263 + v7254)) & 0x1f) - 0x1)
  t473 = (((zext<?>(v7343) - (((~(v7333) & ~(v7337)) == 1) ? 0x1 : 0x0)) << 0x5) | ((extract<7:0>((v7263 + v7254)) - (0x1 & ((v7161 == 1) ? 0x1 : 0x0))) & 0x1f))
  t474 = zext<?>(v7398)
  t475 = extract<63:56>(v7423)
  t476 = extract<55:48>(v7423)
  t477 = extract<47:40>(v7423)
  t478 = extract<39:32>(v7423)
  t479 = extract<31:24>(v7423)
  t480 = extract<23:16>(v7423)
  t481 = extract<15:8>(v7423)
  t482 = (extract<31:0>(v7442) & 0x74)
  t483 = (v7444 & 0x1)
  t484 = extract<63:56>(v7509)
  t485 = extract<55:48>(v7509)
  t486 = extract<47:40>(v7509)
  t487 = extract<39:32>(v7509)
  t488 = extract<31:24>(v7509)
  t489 = extract<23:16>(v7509)
  t490 = extract<15:8>(v7509)
  t491 = extract<63:56>(v7998)
  t492 = extract<55:48>(v7998)
  t493 = extract<47:40>(v7998)
  t494 = extract<39:32>(v7998)
  t495 = extract<31:24>(v7998)
  t496 = extract<23:16>(v7998)
  t497 = extract<15:8>(v7998)
  t498 = extract<63:56>(v7974)
  t499 = extract<55:48>(v7974)
  t500 = extract<47:40>(v7974)
  t501 = extract<39:32>(v7974)
  t502 = extract<31:24>(v7974)
  t503 = extract<23:16>(v7974)
  t504 = extract<15:8>(v7974)
  t505 = extract<63:56>(v7982)
  t506 = extract<55:48>(v7982)
  t507 = extract<47:40>(v7982)
  t508 = extract<39:32>(v7982)
  t509 = extract<31:24>(v7982)
  t510 = extract<23:16>(v7982)
  t511 = extract<15:8>(v7982)
  t512 = extract<63:56>(v8014)
  t513 = extract<55:48>(v8014)
  t514 = extract<47:40>(v8014)
  t515 = extract<39:32>(v8014)
  t516 = extract<31:24>(v8014)
  t517 = extract<23:16>(v8014)
  t518 = extract<15:8>(v8014)
  t519 = extract<63:56>(v8004)
  t520 = extract<55:48>(v8004)
  t521 = extract<47:40>(v8004)
  t522 = extract<39:32>(v8004)
  t523 = extract<31:24>(v8004)
  t524 = extract<23:16>(v8004)
  t525 = extract<15:8>(v8004)
  t526 = extract<63:56>(v8012)
  t527 = extract<55:48>(v8012)
  t528 = extract<47:40>(v8012)
  t529 = extract<39:32>(v8012)
  t530 = extract<31:24>(v8012)
  t531 = extract<23:16>(v8012)
  t532 = extract<15:8>(v8012)
  t533 = extract<31:0>(v8018)
  t534 = extract<31:0>(v7968)
  t535 = extract<7:0>(v8236)
  t536 = (0x2 * extract<7:0>(v8236))
  t537 = (0x3 * extract<7:0>(v8236))
  t538 = (0x4 * extract<7:0>(v8236))
  t539 = (0x5 * extract<7:0>(v8236))
  t540 = (0x6 * extract<7:0>(v8236))
  t541 = (0x7 * extract<7:0>(v8236))
  t542 = (0x8 * extract<7:0>(v8236))
  t543 = (0x9 * extract<7:0>(v8236))
  t544 = (0xa * extract<7:0>(v8236))
  t545 = (0xb * extract<7:0>(v8236))
  t546 = (0xc * extract<7:0>(v8236))
  t547 = (0xd * extract<7:0>(v8236))
  t548 = (0xe * extract<7:0>(v8236))
  t549 = (0xf * extract<7:0>(v8236))
  t550 = (0x10 * extract<7:0>(v8236))
  t551 = (0x11 * extract<7:0>(v8236))
  t552 = (0x12 * extract<7:0>(v8236))
  t553 = (0x13 * extract<7:0>(v8236))
  t554 = (0x14 * extract<7:0>(v8236))
  t555 = (0x15 * extract<7:0>(v8236))
  t556 = (0x16 * extract<7:0>(v8236))
  t557 = (0x17 * extract<7:0>(v8236))
  t558 = (0x18 * extract<7:0>(v8236))
  t559 = (0x19 * extract<7:0>(v8236))
  t560 = (0x1a * extract<7:0>(v8236))
  t561 = (0x1b * extract<7:0>(v8236))
  t562 = (0x1c * extract<7:0>(v8236))
  t563 = (0x1d * extract<7:0>(v8236))
  t564 = (0x1e * extract<7:0>(v8236))
  t565 = (0x1f * extract<7:0>(v8236))
  t566 = (0x20 * extract<7:0>(v8236))
  t567 = (0x21 * extract<7:0>(v8236))
  t568 = (0x22 * extract<7:0>(v8236))
  t569 = (0x23 * extract<7:0>(v8236))
  t570 = (0x24 * extract<7:0>(v8236))
  t571 = (0x25 * extract<7:0>(v8236))
  t572 = (0x26 * extract<7:0>(v8236))
  t573 = (0x27 * extract<7:0>(v8236))
  t574 = (0x28 * extract<7:0>(v8236))
  t575 = (0x29 * extract<7:0>(v8236))
  t576 = (0x2a * extract<7:0>(v8236))
  t577 = (0x2b * extract<7:0>(v8236))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f83c58: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141dd59c3: mov rbp, rsp
    rbp = v2770;

    // 0x141dd59cd: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x141dd59d5: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141dd59dd: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141dd5a15: mov r8, rdx
    r8 = v2838;

    // 0x141dd5a29: mov rdi, rcx
    rdi = v2861;

    // 0x141dd5a3c: mov rdi, r8
    rdi = v2840;

    // 0x141dd5a3f: imul rdx, r8
    rdx = v2875;

    // 0x141dd5a57: mov rsi, rcx
    rsi = v2861;

    // 0x141dd5a5a: sub rsi, rax
    rsi = t1;

    // 0x141dd5a5d: sub rsi, rdx
    rsi = t2;

    // 0x141dd5a6a: add r8, rsi
    r8 = t3;

    // 0x141dd5a6d: imul r8, rdi
    r8 = v2937;

    // 0x141dd5a71: add rdx, rax
    rdx = t4;

    // 0x141dd5a74: add rdx, r8
    rdx = t5;

    // 0x141dd5aa5: imul rsi, rdi
    rsi = v3004;

    // 0x141dd5aa9: mov r13, rdi
    r13 = v2883;

    // 0x141dd5ada: mov rdi, rdx
    rdi = v3076;

    // 0x141dd5aec: mov r11, r14
    r11 = v3080;

    // 0x141dd5afc: mov r8, r14
    r8 = v3080;

    // 0x141dd5b18: sub rbx, rax
    rbx = t6;

    // 0x141dd5b25: add r8, rbx
    r8 = t7;

    // 0x141dd5b28: imul r8, rdx
    r8 = v3162;

    // 0x141dd5b4e: sub rbx, r8
    rbx = t8;

    // 0x141dd5b5b: add r11, rbx
    r11 = t9;

    // 0x141dd5b5e: add r9, rax
    r9 = t10;

    // 0x141dd5b61: add r9, rsi
    r9 = t11;

    // 0x141dd5b64: add r9, r8
    r9 = t12;

    // 0x141dd5b67: imul r11, rdx
    r11 = v3220;

    // 0x141dd5b6b: add r9, r11
    r9 = t13;

    // 0x141dd5b7f: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141dd5b9a: imul r11, r13
    r11 = v3304;

    // 0x141dd5bc2: imul rsi, rdi
    rsi = v3343;

    // 0x141dd5bec: imul r8, rdx
    r8 = v3393;

    // 0x141dd5c28: imul rsi, rdi
    rsi = v3479;

    // 0x141dd5c5f: imul r8, rdx
    r8 = v3518;

    // 0x141dd5c77: mov rsi, r14
    rsi = v3080;

    // 0x141dd5c81: mov rcx, rsi
    rcx = v3586;

    // 0x141dd5c88: mov r8, rsi
    r8 = v3586;

    // 0x141dd5c95: mov r15, r8
    r15 = v3615;

    // 0x141dd5ca2: mov r11, r14
    r11 = v3080;

    // 0x141dd5cac: mov rcx, r11
    rcx = v3635;

    // 0x141dd5cb3: mov rsi, r11
    rsi = v3635;

    // 0x141dd5cd2: mov r8, r14
    r8 = v3080;

    // 0x141dd5cdc: mov rcx, r8
    rcx = v3690;

    // 0x141dd5ce3: mov r11, r8
    r11 = v3690;

    // 0x141dd5d0e: mov r11, r14
    r11 = v3080;

    // 0x141dd5d18: mov rcx, r11
    rcx = v3757;

    // 0x141dd5d1f: mov rbx, r11
    rbx = v3757;

    // 0x141dd5d69: mov r11, r14
    r11 = v3080;

    // 0x141dd5d73: mov rcx, r11
    rcx = v3868;

    // 0x141dd5d7a: mov rax, r12
    rax = v2673;

    // 0x141dd5d84: mov r12, r11
    r12 = v3868;

    // 0x141dd5daf: mov r15, rcx
    r15 = v3942;

    // 0x141dd5db9: mov rdi, qword ptr [rax + 0x88]
    rdi = v2058;

    // 0x141dd5dca: mov r11, rdi
    r11 = v3962;

    // 0x141dd5dcd: xor r11, r8
    r11 = t14;

    // 0x141dd5dd0: imul r11, r8
    r11 = t15;

    // 0x141dd5dd4: mov rcx, r11
    rcx = v3975;

    // 0x141dd5dd7: shr rcx, 0x3c
    rcx = t16;

    // 0x141dd5ddb: mov rsi, r11
    rsi = v3975;

    // 0x141dd5dde: shr rsi, 0x20
    rsi = t17;

    // 0x141dd5de2: shr rsi, cl
    rsi = t18;

    // 0x141dd5def: mov r12, rdi
    r12 = v3962;

    // 0x141dd5df2: xor r12, rbx
    r12 = t19;

    // 0x141dd5df5: imul r12, rbx
    r12 = t20;

    // 0x141dd5df9: mov rcx, r12
    rcx = v4015;

    // 0x141dd5dfc: shr rcx, 0x3c
    rcx = t21;

    // 0x141dd5e00: mov r13, r12
    r13 = v4015;

    // 0x141dd5e03: shr r13, 0x20
    r13 = t22;

    // 0x141dd5e07: shr r13, cl
    r13 = t23;

    // 0x141dd5e0a: xor rsi, r11
    rsi = t24;

    // 0x141dd5e0d: imul rsi, r8
    rsi = t25;

    // 0x141dd5e11: xor r13, r12
    r13 = t26;

    // 0x141dd5e14: imul r13, rbx
    r13 = t27;

    // 0x141dd5e18: xor r13, rsi
    r13 = t28;

    // 0x141dd5e25: xor rcx, r13
    rcx = t29;

    // 0x141dd5e28: mov r12, rcx
    r12 = v4075;

    // 0x141dd5e3c: mov r11, rdi
    r11 = v3962;

    // 0x141dd5e3f: xor r11, r8
    r11 = t30;

    // 0x141dd5e42: imul r11, r8
    r11 = t31;

    // 0x141dd5e46: mov rcx, r11
    rcx = v4106;

    // 0x141dd5e49: shr rcx, 0x3c
    rcx = t32;

    // 0x141dd5e4d: mov rbx, r11
    rbx = v4106;

    // 0x141dd5e50: shr rbx, 0x20
    rbx = t33;

    // 0x141dd5e54: shr rbx, cl
    rbx = t34;

    // 0x141dd5e57: xor rbx, r11
    rbx = t35;

    // 0x141dd5e5a: imul rbx, r8
    rbx = t36;

    // 0x141dd5e5e: xor rbx, rsi
    rbx = t37;

    // 0x141dd5e6b: xor rcx, rbx
    rcx = t38;

    // 0x141dd5e6e: mov r13, rcx
    r13 = v4155;

    // 0x141dd5e7f: mov r11, rdi
    r11 = v3962;

    // 0x141dd5e86: xor r11, r8
    r11 = t39;

    // 0x141dd5e89: imul r11, r8
    r11 = t40;

    // 0x141dd5e8d: mov rcx, r11
    rcx = v4197;

    // 0x141dd5e90: shr rcx, 0x3c
    rcx = t41;

    // 0x141dd5e94: mov rbx, r11
    rbx = v4197;

    // 0x141dd5e97: shr rbx, 0x20
    rbx = t42;

    // 0x141dd5e9b: shr rbx, cl
    rbx = t43;

    // 0x141dd5e9e: xor rbx, r11
    rbx = t44;

    // 0x141dd5ea1: imul rbx, r8
    rbx = t45;

    // 0x141dd5ea5: xor rbx, rsi
    rbx = t46;

    // 0x141dd5eb2: xor rax, rbx
    rax = t47;

    // 0x141dd5ec3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2883;

    // 0x141dd5ed7: sub r8, r9
    r8 = v4290;

    // 0x141dd5eda: imul r8, rcx
    r8 = v4292;

    // 0x141dd5ede: mov rcx, r13
    rcx = v4162;

    // 0x141dd5ee1: or rcx, r12
    rcx = t48;

    // 0x141dd5ee7: or rcx, rax
    rcx = t49;

    // 0x141dd5eea: sete r11b
    r11 = t50;

    // 0x141dd5eee: mov r15, r11
    r15 = v4327;

    // 0x141dd5efb: xor rdi, r11
    rdi = t51;

    // 0x141dd5efe: imul rdi, r11
    rdi = t52;

    // 0x141dd5f02: mov rcx, rdi
    rcx = v4340;

    // 0x141dd5f05: shr rcx, 0x3c
    rcx = t53;

    // 0x141dd5f09: mov r12, rdi
    r12 = v4340;

    // 0x141dd5f0c: shr r12, 0x20
    r12 = t54;

    // 0x141dd5f10: shr r12, cl
    r12 = t55;

    // 0x141dd5f13: and r15d, edx
    r15 = t56;

    // 0x141dd5f1a: xor r12, rdi
    r12 = t57;

    // 0x141dd5f1d: imul r12, r11
    r12 = t58;

    // 0x141dd5f21: xor r12, rsi
    r12 = t59;

    // 0x141dd5f24: add r8, r9
    r8 = v4300;

    // 0x141dd5f27: sub r12, r8
    r12 = t60;

    // 0x141dd5f34: add rsi, r12
    rsi = t61;

    // 0x141dd5f37: imul rsi, r15
    rsi = t62;

    // 0x141dd5f3b: add rsi, r8
    rsi = t63;

    // 0x141dd5f48: mov rdx, r14
    rdx = v3080;

    // 0x141dd5f52: mov rcx, rdx
    rcx = v4455;

    // 0x141dd5f59: mov r11, rdx
    r11 = v4455;

    // 0x141dd5f70: mov rbx, r14
    rbx = v3080;

    // 0x141dd5f7a: mov rcx, rbx
    rcx = v4502;

    // 0x141dd5f81: mov r8, rbx
    r8 = v4502;

    // 0x141dd5fa2: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3078;

    // 0x141dd5fb5: sub r15, rsi
    r15 = t64;

    // 0x141dd5fbf: imul r15, rax
    r15 = v4583;

    // 0x141dd5fe6: mov rbx, r14
    rbx = v3080;

    // 0x141dd5ff0: mov rcx, rbx
    rcx = v4655;

    // 0x141dd5ff7: mov r12, rbx
    r12 = v4655;

    // 0x141dd602b: mov r12, r14
    r12 = v3080;

    // 0x141dd6035: mov rcx, r12
    rcx = v4742;

    // 0x141dd603c: mov r13, r12
    r13 = v4742;

    // 0x141dd6070: mov rax, qword ptr [rbp - 0x88]
    rax = v2673;

    // 0x141dd6077: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x141dd6081: mov r11, qword ptr [rax + 8]
    r11 = v2048;

    // 0x141dd6085: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x141dd6090: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x141dd6098: mov rcx, qword ptr [rax + 0xf0]
    rcx = v2406;

    // 0x141dd60a6: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x141dd60b4: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x141dd60c2: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x141dd60d0: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x141dd60e8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2889;

    // 0x141dd6101: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2957;

    // 0x141dd6113: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3256;

    // 0x141dd6125: mov r12, rax
    r12 = v4973;

    // 0x141dd6140: mov rcx, r14
    rcx = v5002;

    // 0x141dd6147: mov rdx, r14
    rdx = v5002;

    // 0x141dd615f: mov rax, rdx
    rax = v5042;

    // 0x141dd6162: sub rax, rsi
    rax = t65;

    // 0x141dd6165: sub rax, r15
    rax = t66;

    // 0x141dd6172: add r9, rax
    r9 = t67;

    // 0x141dd617f: mov r8, r13
    r8 = v4967;

    // 0x141dd6182: xor r8, r10
    r8 = v5088;

    // 0x141dd6189: mov rcx, r8
    rcx = v5099;

    // 0x141dd6190: mov rax, r8
    rax = v5099;

    // 0x141dd61a7: mov r14, r13
    r14 = v4967;

    // 0x141dd61aa: xor r14, rbx
    r14 = v5135;

    // 0x141dd61b1: mov rcx, r14
    rcx = v5146;

    // 0x141dd61b8: mov r8, r14
    r8 = v5146;

    // 0x141dd61bf: shr r8, cl
    r8 = v5161;

    // 0x141dd61da: mov rbx, r13
    rbx = v4967;

    // 0x141dd61dd: xor rbx, r10
    rbx = v5197;

    // 0x141dd61e4: mov rcx, rbx
    rcx = v5208;

    // 0x141dd61eb: mov r14, rbx
    r14 = v5208;

    // 0x141dd61f2: shr r14, cl
    r14 = v5223;

    // 0x141dd621d: mov rax, qword ptr [rbp - 0x18]
    rax = v2796;

    // 0x141dd6224: mov r12, qword ptr [rbp - 0x60]
    r12 = v3191;

    // 0x141dd622b: lea r10, [r15 + r9]
    r10 = v4604;

    // 0x141dd622f: add r10, rsi
    r10 = t68;

    // 0x141dd623c: sub rdx, r10
    rdx = t69;

    // 0x141dd6247: imul rdx, rax
    rdx = v5302;

    // 0x141dd625e: mov rax, r13
    rax = v4967;

    // 0x141dd6261: xor rax, r14
    rax = v5343;

    // 0x141dd6268: mov rcx, rax
    rcx = v5354;

    // 0x141dd626f: mov r12, rax
    r12 = v5354;

    // 0x141dd62aa: mov rbx, r13
    rbx = v4967;

    // 0x141dd62ad: xor rbx, rax
    rbx = v5424;

    // 0x141dd62b4: mov rcx, rbx
    rcx = v5435;

    // 0x141dd62bb: mov r12, rbx
    r12 = v5435;

    // 0x141dd62d3: mov rax, r12
    rax = v5475;

    // 0x141dd62d6: sub rax, rsi
    rax = t70;

    // 0x141dd62d9: sub rax, r15
    rax = t71;

    // 0x141dd62dc: sub rax, r9
    rax = v5503;

    // 0x141dd62df: sub rax, rdx
    rax = t72;

    // 0x141dd62ec: add rcx, rax
    rcx = t73;

    // 0x141dd62ef: add r10, qword ptr [rbp - 0x90]
    r10 = t74;

    // 0x141dd62f6: add r10, rdx
    r10 = t75;

    // 0x141dd6303: add rax, r10
    rax = t76;

    // 0x141dd630e: add rax, rcx
    rax = v5555;

    // 0x141dd6322: mov rax, rdi
    rax = v4961;

    // 0x141dd6328: add rax, rax
    rax = v5601;

    // 0x141dd632b: add rdx, rdi
    rdx = v5597;

    // 0x141dd632e: mov rsi, rdx
    rsi = v5616;

    // 0x141dd6331: sub rdx, rax
    rdx = v5616;

    // 0x141dd633e: mov r8, rdi
    r8 = v4961;

    // 0x141dd6347: mov rax, rdi
    rax = v4961;

    // 0x141dd6379: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4370;

    // 0x141dd637d: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4272;

    // 0x141dd6381: or rsi, rdx
    rsi = t77;

    // 0x141dd6388: sub r11, rax
    r11 = t78;

    // 0x141dd638b: mov rdx, r11
    rdx = v5774;

    // 0x141dd638e: imul rdx, rsi
    rdx = t79;

    // 0x141dd6392: add rax, rdx
    rax = t80;

    // 0x141dd6395: mov r10, qword ptr [rbp - 0x28]
    r10 = v4862;

    // 0x141dd6399: sub r10, rax
    r10 = t81;

    // 0x141dd639c: imul r10, qword ptr [rbp - 0x80]
    r10 = v5798;

    // 0x141dd63a1: add rdx, r10
    rdx = t82;

    // 0x141dd63a4: sub r11, rdx
    r11 = t83;

    // 0x141dd63b1: mov r8, r13
    r8 = v4967;

    // 0x141dd63b7: add r8, r8
    r8 = v5830;

    // 0x141dd63ba: lea rdx, [rsi + r13]
    rdx = v5826;

    // 0x141dd63be: mov r9, r13
    r9 = v4967;

    // 0x141dd63c8: mov rdi, rdx
    rdi = v5845;

    // 0x141dd63cb: sub rdx, r8
    rdx = v5845;

    // 0x141dd63d4: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4973;

    // 0x141dd63df: lea r8, [rax + r10]
    r8 = t84;

    // 0x141dd63e3: add r8, r11
    r8 = v5890;

    // 0x141dd63e6: or r14, qword ptr [rbp - 0x20]
    r14 = v5310;

    // 0x141dd63ea: mov rcx, r9
    rcx = v5847;

    // 0x141dd641c: mov rdx, rcx
    rdx = v5993;

    // 0x141dd641f: sub rdx, rax
    rdx = t85;

    // 0x141dd6422: sub rdx, r10
    rdx = t86;

    // 0x141dd6425: sub rdx, r11
    rdx = v6010;

    // 0x141dd6428: imul rdx, r14
    rdx = v6018;

    // 0x141dd642c: add rdx, r8
    rdx = t87;

    // 0x141dd6433: mov rax, qword ptr [rbp - 0xb8]
    rax = v4805;

    // 0x141dd643e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4718;

    // 0x141dd6445: mov rax, qword ptr [rbp - 0x70]
    rax = v3046;

    // 0x141dd6449: or rdx, rax
    rdx = v6060;

    // 0x141dd644c: mov rsi, rdx
    rsi = v6069;

    // 0x141dd644f: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4888;

    // 0x141dd6456: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4849;

    // 0x141dd645d: sub rdx, r11
    rdx = t88;

    // 0x141dd6460: mov r10b, byte ptr [rbp - 1]
    r10 = t89;

    // 0x141dd6471: mov rbx, r13
    rbx = v5884;

    // 0x141dd6474: or rax, r13
    rax = v5884;

    // 0x141dd6496: mov rdx, r12
    rdx = v6143;

    // 0x141dd6499: sub rdx, r11
    rdx = t90;

    // 0x141dd649c: sub rdx, rax
    rdx = v6153;

    // 0x141dd649f: add rax, r11
    rax = v6078;

    // 0x141dd64a2: imul rdx, r14
    rdx = v6161;

    // 0x141dd64a6: add rdx, rax
    rdx = t91;

    // 0x141dd64ba: imul rax, rsi
    rax = v6207;

    // 0x141dd64cb: imul rsi, qword ptr [rbp - 0x50]
    rsi = v3962;

    // 0x141dd64de: mov rax, qword ptr [rbp - 0xc8]
    rax = v4875;

    // 0x141dd64e9: mov r9, rsi
    r9 = v6242;

    // 0x141dd64fe: mov rax, qword ptr [rbp - 0xe8]
    rax = v4246;

    // 0x141dd6505: or rax, qword ptr [rbp - 0x58]
    rax = t92;

    // 0x141dd6509: mov r8, qword ptr [rbp - 0x80]
    r8 = v4591;

    // 0x141dd650d: mov r15, r8
    r15 = v6274;

    // 0x141dd6514: mov rsi, r15
    rsi = v6278;

    // 0x141dd6517: or rsi, r13
    rsi = v6285;

    // 0x141dd651a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4370;

    // 0x141dd651e: or rsi, rdi
    rsi = t93;

    // 0x141dd6521: or rsi, r14
    rsi = t94;

    // 0x141dd652c: add rdx, r9
    rdx = v6246;

    // 0x141dd6533: mov r9, r11
    r9 = v6078;

    // 0x141dd6536: mov r13, qword ptr [rbp - 0x98]
    r13 = v4967;

    // 0x141dd653d: sub r9, r13
    r9 = v6344;

    // 0x141dd6540: mov sil, byte ptr [rbp - 2]
    rsi = t95;

    // 0x141dd6544: or r10b, sil
    r10 = t89;

    // 0x141dd6547: or rax, qword ptr [rbp - 0xf0]
    rax = t96;

    // 0x141dd654e: setne al
    rax = t97;

    // 0x141dd655b: imul rdx, r11
    rdx = t98;

    // 0x141dd655f: or al, sil
    rax = t97;

    // 0x141dd6562: and al, r10b
    rax = t99;

    // 0x141dd6568: or sil, al
    rsi = t100;

    // 0x141dd656b: movzx eax, sil
    rax = t101;

    // 0x141dd656f: imul rax, r9
    rax = t102;

    // 0x141dd6573: sub rdx, r13
    rdx = v6376;

    // 0x141dd6576: sub rdx, rax
    rdx = t103;

    // 0x141dd6579: sub r9, rax
    r9 = t104;

    // 0x141dd657c: add rax, r13
    rax = v6407;

    // 0x141dd6583: add rax, rdx
    rax = v6435;

    // 0x141dd6586: sub r9, rdx
    r9 = v6427;

    // 0x141dd6590: imul r9, r14
    r9 = v6455;

    // 0x141dd6594: add r9, rax
    r9 = t105;

    // 0x141dd6597: or r15, rdi
    r15 = t106;

    // 0x141dd659a: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4901;

    // 0x141dd65a1: imul r15, rdi
    r15 = t107;

    // 0x141dd65b3: imul rdx, r15
    rdx = t108;

    // 0x141dd65c1: imul r15, rax
    r15 = t109;

    // 0x141dd65c9: imul r8, rdi
    r8 = t110;

    // 0x141dd65d7: imul r10, rdi
    r10 = t111;

    // 0x141dd65db: imul rdi, rsi
    rdi = t112;

    // 0x141dd65df: add r10, r15
    r10 = t113;

    // 0x141dd65e2: add rdi, r15
    rdi = t114;

    // 0x141dd65e5: add rdx, r8
    rdx = t115;

    // 0x141dd65ec: mov r11, rbx
    r11 = v6119;

    // 0x141dd65ef: add rdx, r10
    rdx = v6545;

    // 0x141dd65f2: sub rdi, r10
    rdi = v6537;

    // 0x141dd65f5: add rdi, rcx
    rdi = t116;

    // 0x141dd65f8: imul rdi, r14
    rdi = v6575;

    // 0x141dd65fc: add rdi, rdx
    rdi = t117;

    // 0x141dd65ff: mov rbx, rdi
    rbx = v6587;

    // 0x141dd660c: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4944;

    // 0x141dd6613: mov rsi, rdi
    rsi = v6599;

    // 0x141dd6616: xor rsi, rdx
    rsi = v6597;

    // 0x141dd661d: mov rcx, rsi
    rcx = v6610;

    // 0x141dd6624: mov r15, rsi
    r15 = v6610;

    // 0x141dd663b: mov rax, rdi
    rax = v6599;

    // 0x141dd663e: xor rax, r10
    rax = v6646;

    // 0x141dd6645: mov rcx, rax
    rcx = v6657;

    // 0x141dd664c: mov rsi, rax
    rsi = v6657;

    // 0x141dd6653: shr rsi, cl
    rsi = v6672;

    // 0x141dd666e: mov rdx, rdi
    rdx = v6599;

    // 0x141dd6671: xor rdx, rax
    rdx = v6708;

    // 0x141dd6678: mov rcx, rdx
    rcx = v6719;

    // 0x141dd667f: mov r10, rdx
    r10 = v6719;

    // 0x141dd66ad: or rax, rcx
    rax = v6750;

    // 0x141dd66ba: xor rdi, rdx
    rdi = v6791;

    // 0x141dd66c1: mov rcx, rdi
    rcx = v6800;

    // 0x141dd66c8: mov rsi, rdi
    rsi = v6800;

    // 0x141dd66e9: or rcx, rax
    rcx = v6784;

    // 0x141dd66ec: movzx edi, r8b
    rdi = t118;

    // 0x141dd66fe: mov rsi, rdi
    rsi = v6865;

    // 0x141dd6701: xor rsi, rdx
    rsi = t119;

    // 0x141dd6704: imul rsi, rdx
    rsi = t120;

    // 0x141dd6708: mov rcx, rsi
    rcx = v6880;

    // 0x141dd670b: shr rcx, 0x3c
    rcx = t121;

    // 0x141dd670f: mov rax, rsi
    rax = v6880;

    // 0x141dd6712: shr rax, 0x20
    rax = t122;

    // 0x141dd6716: shr rax, cl
    rax = t123;

    // 0x141dd6723: mov r8, qword ptr [rbp - 0x118]
    r8 = v3432;

    // 0x141dd672a: mov r15, qword ptr [rbp - 0x110]
    r15 = v3556;

    // 0x141dd6735: xor rax, rsi
    rax = t124;

    // 0x141dd6738: imul rax, rdx
    rax = t125;

    // 0x141dd6746: mov r8, rdi
    r8 = v6865;

    // 0x141dd6749: xor r8, rsi
    r8 = t126;

    // 0x141dd674c: imul r8, rsi
    r8 = t127;

    // 0x141dd6750: mov rcx, r8
    rcx = v6948;

    // 0x141dd6753: shr rcx, 0x3c
    rcx = t128;

    // 0x141dd6757: mov rdx, r8
    rdx = v6948;

    // 0x141dd675a: shr rdx, 0x20
    rdx = t129;

    // 0x141dd675e: shr rdx, cl
    rdx = t130;

    // 0x141dd6761: xor rdx, r8
    rdx = t131;

    // 0x141dd6764: imul rdx, rsi
    rdx = t132;

    // 0x141dd6768: xor rax, rdx
    rax = t133;

    // 0x141dd6775: xor rsi, rax
    rsi = t134;

    // 0x141dd6782: mov r15, rdi
    r15 = v6865;

    // 0x141dd6785: xor r15, rax
    r15 = t135;

    // 0x141dd6788: imul r15, rax
    r15 = t136;

    // 0x141dd678c: mov rcx, r15
    rcx = v7015;

    // 0x141dd678f: shr rcx, 0x3c
    rcx = t137;

    // 0x141dd6793: mov r8, r15
    r8 = v7015;

    // 0x141dd6796: shr r8, 0x20
    r8 = t138;

    // 0x141dd679a: shr r8, cl
    r8 = t139;

    // 0x141dd679d: xor r8, r15
    r8 = t140;

    // 0x141dd67a0: imul r8, rax
    r8 = t141;

    // 0x141dd67a4: xor r8, rdx
    r8 = t142;

    // 0x141dd67b1: xor rax, r8
    rax = t143;

    // 0x141dd67be: xor rdi, r8
    rdi = t144;

    // 0x141dd67c1: imul rdi, r8
    rdi = t145;

    // 0x141dd67c5: mov rcx, rdi
    rcx = v7080;

    // 0x141dd67c8: shr rcx, 0x3c
    rcx = t146;

    // 0x141dd67cc: mov r15, rdi
    r15 = v7080;

    // 0x141dd67cf: shr r15, 0x20
    r15 = t147;

    // 0x141dd67d3: shr r15, cl
    r15 = t148;

    // 0x141dd67d6: or rax, rsi
    rax = t149;

    // 0x141dd67d9: xor r15, rdi
    r15 = t150;

    // 0x141dd67dc: imul r15, r8
    r15 = t151;

    // 0x141dd67e0: xor r15, rdx
    r15 = t152;

    // 0x141dd67ed: xor rsi, r15
    rsi = t153;

    // 0x141dd67f0: mov r8, qword ptr [rbp - 0x30]
    r8 = v6242;

    // 0x141dd67fd: or rsi, rax
    rsi = t154;

    // 0x141dd6800: mov r14, qword ptr [rbp - 0x88]
    r14 = v2673;

    // 0x141dd6807: mov r15, qword ptr [rbp - 0xd8]
    r15 = v5578;

    // 0x141dd6811: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6030;

    // 0x141dd6819: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6181;

    // 0x141dd6821: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6223;

    // 0x141dd682c: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6325;

    // 0x141dd6848: sete sil
    rsi = t155;

    // 0x141dd6853: lea edi, [rdx + rsi]
    rdi = t156;

    // 0x141dd6856: and dl, sil
    rdx = t157;

    // 0x141dd6859: mov ebx, edi
    rbx = t156;

    // 0x141dd685b: sub dil, dl
    rdi = t158;

    // 0x141dd6860: and bl, 0x1f
    rbx = t159;

    // 0x141dd686d: and dil, 0x1f
    rdi = t160;

    // 0x141dd6874: seta sil
    rsi = t161;

    // 0x141dd687a: adc dl, r8b
    rdx = t162;

    // 0x141dd687f: sbb dl, sil
    rdx = t163;

    // 0x141dd6882: shl dl, 5
    rdx = t164;

    // 0x141dd6885: or dl, dil
    rdx = t165;

    // 0x141dd6888: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4914;

    // 0x141dd688f: mov rax, rsi
    rax = v7387;

    // 0x141dd6892: and rax, 0xffffffffffffff00
    rax = t166;

    // 0x141dd6898: movzx ecx, dl
    rcx = t167;

    // 0x141dd689b: or rcx, rax
    rcx = t168;

    // 0x141dd689e: mov rax, rsi
    rax = v7387;

    // 0x141dd68a1: sub rax, rcx
    rax = t169;

    // 0x141dd68a4: imul rax, qword ptr [rbp - 0x18]
    rax = t170;

    // 0x141dd68a9: add rax, rcx
    rax = t171;

    // 0x141dd68b3: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5756;

    // 0x141dd68b7: and ecx, dword ptr [rbp - 0x70]
    rcx = t172;

    // 0x141dd68ba: mov rax, qword ptr [rbp - 0x100]
    rax = v4927;

    // 0x141dd68c1: sub rax, r13
    rax = v7452;

    // 0x141dd68c4: and ecx, 1
    rcx = t173;

    // 0x141dd68c7: or ecx, r11d
    rcx = t173;

    // 0x141dd68ca: imul rcx, rax
    rcx = t174;

    // 0x141dd68ce: sub r12, r13
    r12 = v6143;

    // 0x141dd68d1: sub r12, rcx
    r12 = t175;

    // 0x141dd68d4: imul r12, qword ptr [rbp - 0xa8]
    r12 = v7489;

    // 0x141dd68dc: add r12, rcx
    r12 = t176;

    // 0x141dd68df: add r12, r13
    r12 = v7501;

    // 0x141dd68f3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4272;

    // 0x141dd68f7: imul rax, rsi
    rax = v7528;

    // 0x141dd68fb: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4834;

    // 0x141dd691a: mov r9, r11
    r9 = v6557;

    // 0x141dd691d: sub rax, rcx
    rax = v7538;

    // 0x141dd693b: imul rax, rsi
    rax = v7596;

    // 0x141dd693f: add rcx, rax
    rcx = v7598;

    // 0x141dd694f: mov r11, qword ptr [rbp - 0x48]
    r11 = v5417;

    // 0x141dd6957: add rax, rdx
    rax = v7612;

    // 0x141dd696e: imul rax, rsi
    rax = v7647;

    // 0x141dd69bc: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3942;

    // 0x141dd69df: add rcx, rdx
    rcx = v7736;

    // 0x141dd69e2: imul rcx, rsi
    rcx = v7738;

    // 0x141dd69f6: imul rsi, qword ptr [rbp - 0x10]
    rsi = t177;

    // 0x141dd69fb: sub rdx, rsi
    rdx = t178;

    // 0x141dd6a08: add rdi, rdx
    rdi = t179;

    // 0x141dd6a0b: imul rdi, qword ptr [rbp - 0x80]
    rdi = v7782;

    // 0x141dd6a10: sub rdx, rdi
    rdx = t180;

    // 0x141dd6a1d: add r8, rdx
    r8 = t181;

    // 0x141dd6a24: sub rdx, r8
    rdx = v7794;

    // 0x141dd6a31: add r9, rdx
    r9 = t182;

    // 0x141dd6a34: imul r9, qword ptr [rbp - 0x20]
    r9 = v7826;

    // 0x141dd6a39: sub rdx, r9
    rdx = t183;

    // 0x141dd6a46: add r10, rdx
    r10 = t184;

    // 0x141dd6a4d: add rax, qword ptr [rbp - 0x128]
    rax = v2792;

    // 0x141dd6a57: add rax, rsi
    rax = t185;

    // 0x141dd6a5a: add rax, rdi
    rax = t186;

    // 0x141dd6a5d: add rax, r8
    rax = v7884;

    // 0x141dd6a60: add rax, r9
    rax = t187;

    // 0x141dd6a63: add rax, r10
    rax = v7900;

    // 0x141dd6a70: add rcx, rax
    rcx = t188;

    // 0x141dd6a73: add rcx, r15
    rcx = t189;

    // 0x141dd6a76: mov r12, r14
    r12 = v7163;

    // 0x141dd6a80: pop rbp
    rbp = v2057;

    // 0x14043b86d: mov rsp, r12
    rsp = v7934;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7178;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7191;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7204;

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
    rax = v7217;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6478;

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
    rbx = v6595;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7423;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7509;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14023c55f: mov ebp, edx
    rbp = t190;

    // 0x14023c561: mov ebx, r8d
    rbx = t191;

    // 0x14023c564: mov rsi, rcx
    rsi = v7962;

    // 0x14023c571: mov rdx, rcx
    rdx = v7962;

    // 0x14023c574: imul rdx, rax
    rdx = t192;

    // 0x14023c578: mov r15, rdx
    r15 = v8144;

    // 0x14023c57b: shr r15, 0x20
    r15 = t193;

    // 0x14023c57f: mov rcx, rdx
    rcx = v8144;

    // 0x14023c582: shr rcx, 0x3c
    rcx = t194;

    // 0x14023c586: shr r15, cl
    r15 = t195;

    // 0x14023c593: xor r15, rdx
    r15 = t196;

    // 0x14023c596: imul r15, rax
    r15 = t197;

    // 0x14023c59a: xor r15, rsi
    r15 = t198;

    // 0x14023c5a7: imul rax, r15
    rax = t199;

    // 0x14023c5b5: xor r14, rsi
    r14 = t200;

    // 0x14023c5b8: xor r14, rax
    r14 = t201;

    // 0x14023c5c5: imul rax, r15
    rax = t202;

    // 0x14023c5d3: xor rdx, rax
    rdx = t203;

    // 0x14023c5d6: imul r12, r15
    r12 = t204;

    // 0x14023c5e1: sub rax, r12
    rax = t205;

    // 0x14023c5e4: mov rcx, r14
    rcx = v8208;

    // 0x14023c5e7: call rax
    rsp = 0x7fff001fef98;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t206;
    *(uint8_t*)0x7fff001fee4e = t207;
    *(uint8_t*)0x7fff001fee4d = t208;
    *(uint8_t*)0x7fff001fee4c = t209;
    *(uint8_t*)0x7fff001fee4b = t210;
    *(uint8_t*)0x7fff001fee4a = t211;
    *(uint8_t*)0x7fff001fee49 = t212;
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
    *(uint8_t*)0x7fff001fee77 = t213;
    *(uint8_t*)0x7fff001fee76 = t214;
    *(uint8_t*)0x7fff001fee75 = t215;
    *(uint8_t*)0x7fff001fee74 = t216;
    *(uint8_t*)0x7fff001fee73 = t217;
    *(uint8_t*)0x7fff001fee72 = t218;
    *(uint8_t*)0x7fff001fee71 = t219;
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
    *(uint8_t*)0x7fff001fee97 = t220;
    *(uint8_t*)0x7fff001fee96 = t221;
    *(uint8_t*)0x7fff001fee95 = t222;
    *(uint8_t*)0x7fff001fee94 = t223;
    *(uint8_t*)0x7fff001fee93 = t224;
    *(uint8_t*)0x7fff001fee92 = t225;
    *(uint8_t*)0x7fff001fee91 = t226;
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
    *(uint8_t*)0x7fff001feecf = t227;
    *(uint8_t*)0x7fff001feece = t228;
    *(uint8_t*)0x7fff001feecd = t229;
    *(uint8_t*)0x7fff001feecc = t230;
    *(uint8_t*)0x7fff001feecb = t231;
    *(uint8_t*)0x7fff001feeca = t232;
    *(uint8_t*)0x7fff001feec9 = t233;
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
    *(uint8_t*)0x7fff001fee27 = t234;
    *(uint8_t*)0x7fff001fee26 = t235;
    *(uint8_t*)0x7fff001fee25 = t236;
    *(uint8_t*)0x7fff001fee24 = t237;
    *(uint8_t*)0x7fff001fee23 = t238;
    *(uint8_t*)0x7fff001fee22 = t239;
    *(uint8_t*)0x7fff001fee21 = t240;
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
    *(uint8_t*)0x7fff001fef2f = t241;
    *(uint8_t*)0x7fff001fef2e = t242;
    *(uint8_t*)0x7fff001fef2d = t243;
    *(uint8_t*)0x7fff001fef2c = t244;
    *(uint8_t*)0x7fff001fef2b = t245;
    *(uint8_t*)0x7fff001fef2a = t246;
    *(uint8_t*)0x7fff001fef29 = t247;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t248;
    *(uint8_t*)0x7fff001fef3e = t249;
    *(uint8_t*)0x7fff001fef3d = t250;
    *(uint8_t*)0x7fff001fef3c = t251;
    *(uint8_t*)0x7fff001fef3b = t252;
    *(uint8_t*)0x7fff001fef3a = t253;
    *(uint8_t*)0x7fff001fef39 = t254;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t255;
    *(uint8_t*)0x7fff001fef46 = t256;
    *(uint8_t*)0x7fff001fef45 = t257;
    *(uint8_t*)0x7fff001fef44 = t258;
    *(uint8_t*)0x7fff001fef43 = t259;
    *(uint8_t*)0x7fff001fef42 = t260;
    *(uint8_t*)0x7fff001fef41 = t261;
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
    *(uint8_t*)0x7fff001fef67 = t262;
    *(uint8_t*)0x7fff001fef66 = t263;
    *(uint8_t*)0x7fff001fef65 = t264;
    *(uint8_t*)0x7fff001fef64 = t265;
    *(uint8_t*)0x7fff001fef63 = t266;
    *(uint8_t*)0x7fff001fef62 = t267;
    *(uint8_t*)0x7fff001fef61 = t268;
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
    *(uint8_t*)0x7fff001fef97 = t269;
    *(uint8_t*)0x7fff001fef96 = t270;
    *(uint8_t*)0x7fff001fef95 = t271;
    *(uint8_t*)0x7fff001fef94 = t272;
    *(uint8_t*)0x7fff001fef93 = t273;
    *(uint8_t*)0x7fff001fef92 = t274;
    *(uint8_t*)0x7fff001fef91 = t275;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t276;
    *(uint8_t*)0x7fff001fef9e = t277;
    *(uint8_t*)0x7fff001fef9d = t278;
    *(uint8_t*)0x7fff001fef9c = t279;
    *(uint8_t*)0x7fff001fef9b = t280;
    *(uint8_t*)0x7fff001fef9a = t281;
    *(uint8_t*)0x7fff001fef99 = t282;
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
    *(uint8_t*)0x7fff001fefb7 = t283;
    *(uint8_t*)0x7fff001fefb6 = t284;
    *(uint8_t*)0x7fff001fefb5 = t285;
    *(uint8_t*)0x7fff001fefb4 = t286;
    *(uint8_t*)0x7fff001fefb3 = t287;
    *(uint8_t*)0x7fff001fefb2 = t288;
    *(uint8_t*)0x7fff001fefb1 = t289;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404998c0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f83c69: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f83c7a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141dd59c2: push rbp
    *(uint8_t*)0x7fff001fee37 = t262;
    *(uint8_t*)0x7fff001fee36 = t263;
    *(uint8_t*)0x7fff001fee35 = t264;
    *(uint8_t*)0x7fff001fee34 = t265;
    *(uint8_t*)0x7fff001fee33 = t266;
    *(uint8_t*)0x7fff001fee32 = t267;
    *(uint8_t*)0x7fff001fee31 = t268;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141dd59fc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbd4b4cba795b6a3d;

    // 0x141dd59ff: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141dd5a0f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbd4b4cba795b6a3e;

    // 0x141dd5a1b: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x141dd5a46: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2889;

    // 0x141dd5a77: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t290;
    *(uint8_t*)0x7fff001fedce = t291;
    *(uint8_t*)0x7fff001fedcd = t292;
    *(uint8_t*)0x7fff001fedcc = t293;
    *(uint8_t*)0x7fff001fedcb = t294;
    *(uint8_t*)0x7fff001fedca = t295;
    *(uint8_t*)0x7fff001fedc9 = t296;
    *(uint64_t*)0x7fff001fedc8 = v2957;

    // 0x141dd5aac: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2883;

    // 0x141dd5abd: cmp r10, r8
    *(bytes<0>*)<sym> = 0x29ec6f346995dd3b;

    // 0x141dd5ac4: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v3046;

    // 0x141dd5ad4: cmp r10, r8
    *(bytes<0>*)<sym> = 0x29ec6f346995dd3c;

    // 0x141dd5b03: cmp rbx, r11
    *(bytes<0>*)<sym> = 0x598;

    // 0x141dd5b38: cmp r10, rbx
    *(bytes<0>*)<sym> = 0x6343984bf4fdd9a;

    // 0x141dd5b6e: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t297;
    *(uint8_t*)0x7fff001fedee = t298;
    *(uint8_t*)0x7fff001feded = t299;
    *(uint8_t*)0x7fff001fedec = t300;
    *(uint8_t*)0x7fff001fedeb = t301;
    *(uint8_t*)0x7fff001fedea = t302;
    *(uint8_t*)0x7fff001fede9 = t303;
    *(uint64_t*)0x7fff001fede8 = v3256;

    // 0x141dd5bbe: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3078;

    // 0x141dd5bf0: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3191;

    // 0x141dd5bf7: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0xe0;
    *(uint8_t*)0x7fff001fed1e = 0x59;
    *(uint8_t*)0x7fff001fed1d = 0xf4;
    *(uint8_t*)0x7fff001fed1c = 0xda;
    *(uint8_t*)0x7fff001fed1b = 0x92;
    *(uint8_t*)0x7fff001fed1a = 0xe7;
    *(uint8_t*)0x7fff001fed19 = 0x26;
    *(uint64_t*)0x7fff001fed18 = v3432;

    // 0x141dd5c66: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x23;
    *(uint8_t*)0x7fff001fed21 = 0xc5;
    *(uint64_t*)0x7fff001fed20 = v3556;

    // 0x141dd5d43: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0xb7;
    *(uint8_t*)0x7fff001fed16 = 0x5a;
    *(uint8_t*)0x7fff001fed15 = 0x68;
    *(uint8_t*)0x7fff001fed14 = 0x9a;
    *(uint8_t*)0x7fff001fed13 = 0xc3;
    *(uint8_t*)0x7fff001fed12 = 0xcd;
    *(uint8_t*)0x7fff001fed11 = 0xa8;
    *(uint64_t*)0x7fff001fed10 = v3813;

    // 0x141dd5d7d: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x141dd5da2: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xcc758da181d00287;

    // 0x141dd5db2: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3942;

    // 0x141dd5e2b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t304;
    *(uint8_t*)0x7fff001fed46 = t305;
    *(uint8_t*)0x7fff001fed45 = t306;
    *(uint8_t*)0x7fff001fed44 = t307;
    *(uint8_t*)0x7fff001fed43 = t308;
    *(uint8_t*)0x7fff001fed42 = t309;
    *(uint8_t*)0x7fff001fed41 = t310;
    *(uint64_t*)0x7fff001fed40 = v4075;

    // 0x141dd5e71: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t311;
    *(uint8_t*)0x7fff001fedde = t312;
    *(uint8_t*)0x7fff001feddd = t313;
    *(uint8_t*)0x7fff001feddc = t314;
    *(uint8_t*)0x7fff001feddb = t315;
    *(uint8_t*)0x7fff001fedda = t316;
    *(uint8_t*)0x7fff001fedd9 = t317;
    *(uint64_t*)0x7fff001fedd8 = v4155;

    // 0x141dd5e82: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t318;
    *(uint8_t*)0x7fff001fede6 = t319;
    *(uint8_t*)0x7fff001fede5 = t320;
    *(uint8_t*)0x7fff001fede4 = t321;
    *(uint8_t*)0x7fff001fede3 = t322;
    *(uint8_t*)0x7fff001fede2 = t323;
    *(uint8_t*)0x7fff001fede1 = t324;
    *(uint64_t*)0x7fff001fede0 = v3962;

    // 0x141dd5eb5: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t325;
    *(uint8_t*)0x7fff001fed4e = t326;
    *(uint8_t*)0x7fff001fed4d = t327;
    *(uint8_t*)0x7fff001fed4c = t328;
    *(uint8_t*)0x7fff001fed4b = t329;
    *(uint8_t*)0x7fff001fed4a = t330;
    *(uint8_t*)0x7fff001fed49 = t331;
    *(uint64_t*)0x7fff001fed48 = v4246;

    // 0x141dd5ec9: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4272;

    // 0x141dd5f13: and r15d, edx
    *(bytes<0>*)<sym> = t332;

    // 0x141dd5f16: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t333;
    *(uint8_t*)0x7fff001fee26 = t334;
    *(uint8_t*)0x7fff001fee25 = t335;
    *(uint8_t*)0x7fff001fee24 = t336;
    *(uint8_t*)0x7fff001fee23 = t337;
    *(uint8_t*)0x7fff001fee22 = t338;
    *(uint8_t*)0x7fff001fee21 = t339;
    *(uint64_t*)0x7fff001fee20 = v4370;

    // 0x141dd5f96: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2796;

    // 0x141dd5f9f: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x74;

    // 0x141dd5fbb: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4591;

    // 0x141dd5fd8: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4631;

    // 0x141dd601d: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4718;

    // 0x141dd6063: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4805;

    // 0x141dd607a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x97;
    *(uint8_t*)0x7fff001feda6 = 0xd5;
    *(uint8_t*)0x7fff001feda5 = 0xff;
    *(uint8_t*)0x7fff001feda4 = 0x5;
    *(uint8_t*)0x7fff001feda3 = 0x19;
    *(uint8_t*)0x7fff001feda2 = 0xbe;
    *(uint8_t*)0x7fff001feda1 = 0xe1;
    *(uint64_t*)0x7fff001feda0 = v4834;

    // 0x141dd6089: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t340;
    *(uint8_t*)0x7fff001fed76 = t341;
    *(uint8_t*)0x7fff001fed75 = t342;
    *(uint8_t*)0x7fff001fed74 = t343;
    *(uint8_t*)0x7fff001fed73 = t344;
    *(uint8_t*)0x7fff001fed72 = t345;
    *(uint8_t*)0x7fff001fed71 = t346;
    *(uint64_t*)0x7fff001fed70 = v4849;

    // 0x141dd6094: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t347;
    *(uint8_t*)0x7fff001fee0e = t348;
    *(uint8_t*)0x7fff001fee0d = t349;
    *(uint8_t*)0x7fff001fee0c = t350;
    *(uint8_t*)0x7fff001fee0b = t351;
    *(uint8_t*)0x7fff001fee0a = t352;
    *(uint8_t*)0x7fff001fee09 = t353;
    *(uint64_t*)0x7fff001fee08 = v4862;

    // 0x141dd609f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4875;

    // 0x141dd60ad: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t354;
    *(uint8_t*)0x7fff001fed86 = t355;
    *(uint8_t*)0x7fff001fed85 = t356;
    *(uint8_t*)0x7fff001fed84 = t357;
    *(uint8_t*)0x7fff001fed83 = t358;
    *(uint8_t*)0x7fff001fed82 = t359;
    *(uint8_t*)0x7fff001fed81 = t360;
    *(uint64_t*)0x7fff001fed80 = v4888;

    // 0x141dd60bb: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t361;
    *(uint8_t*)0x7fff001fed66 = t362;
    *(uint8_t*)0x7fff001fed65 = t363;
    *(uint8_t*)0x7fff001fed64 = t364;
    *(uint8_t*)0x7fff001fed63 = t365;
    *(uint8_t*)0x7fff001fed62 = t366;
    *(uint8_t*)0x7fff001fed61 = t367;
    *(uint64_t*)0x7fff001fed60 = v4901;

    // 0x141dd60c9: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t368;
    *(uint8_t*)0x7fff001fed3e = t369;
    *(uint8_t*)0x7fff001fed3d = t370;
    *(uint8_t*)0x7fff001fed3c = t371;
    *(uint8_t*)0x7fff001fed3b = t372;
    *(uint8_t*)0x7fff001fed3a = t373;
    *(uint8_t*)0x7fff001fed39 = t374;
    *(uint64_t*)0x7fff001fed38 = v4914;

    // 0x141dd60d7: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t375;
    *(uint8_t*)0x7fff001fed36 = t376;
    *(uint8_t*)0x7fff001fed35 = t377;
    *(uint8_t*)0x7fff001fed34 = t378;
    *(uint8_t*)0x7fff001fed33 = t379;
    *(uint8_t*)0x7fff001fed32 = t380;
    *(uint8_t*)0x7fff001fed31 = t381;
    *(uint64_t*)0x7fff001fed30 = v4927;

    // 0x141dd60f0: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4944;

    // 0x141dd6128: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4973;

    // 0x141dd615b: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0xb7;
    *(uint8_t*)0x7fff001fedce = 0x22;
    *(uint8_t*)0x7fff001fedcd = 0xfc;
    *(uint8_t*)0x7fff001fedcc = 0x86;
    *(uint8_t*)0x7fff001fedcb = 0xb8;
    *(uint8_t*)0x7fff001fedca = 0xaa;
    *(uint8_t*)0x7fff001fedc9 = 0xe8;
    *(uint64_t*)0x7fff001fedc8 = v5042;

    // 0x141dd6243: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5310;

    // 0x141dd628d: cmp r12, rax
    *(bytes<0>*)<sym> = 0xaae457324b71792;

    // 0x141dd62cf: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0xe0;
    *(uint8_t*)0x7fff001fedd6 = 0xce;
    *(uint8_t*)0x7fff001fedd5 = 0x6a;
    *(uint8_t*)0x7fff001fedd4 = 0xaa;
    *(uint8_t*)0x7fff001fedd3 = 0xf6;
    *(uint8_t*)0x7fff001fedd2 = 0x53;
    *(uint8_t*)0x7fff001fedd1 = 0xe6;
    *(uint64_t*)0x7fff001fedd0 = v5475;

    // 0x141dd630a: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5417;

    // 0x141dd6311: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t382;
    *(uint8_t*)0x7fff001fed5e = t383;
    *(uint8_t*)0x7fff001fed5d = t384;
    *(uint8_t*)0x7fff001fed5c = t385;
    *(uint8_t*)0x7fff001fed5b = t386;
    *(uint8_t*)0x7fff001fed5a = t387;
    *(uint8_t*)0x7fff001fed59 = t388;
    *(uint64_t*)0x7fff001fed58 = v5578;

    // 0x141dd635d: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dd6365: cmp rsi, r8
    *(bytes<0>*)<sym> = v5645;

    // 0x141dd6384: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t389;
    *(uint8_t*)0x7fff001fedf6 = t390;
    *(uint8_t*)0x7fff001fedf5 = t391;
    *(uint8_t*)0x7fff001fedf4 = t392;
    *(uint8_t*)0x7fff001fedf3 = t393;
    *(uint8_t*)0x7fff001fedf2 = t394;
    *(uint8_t*)0x7fff001fedf1 = t395;
    *(uint64_t*)0x7fff001fedf0 = v5756;

    // 0x141dd63c1: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4967;

    // 0x141dd63fe: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dd6407: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dd642f: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t396;
    *(uint8_t*)0x7fff001fee0e = t397;
    *(uint8_t*)0x7fff001fee0d = t398;
    *(uint8_t*)0x7fff001fee0c = t399;
    *(uint8_t*)0x7fff001fee0b = t400;
    *(uint8_t*)0x7fff001fee0a = t401;
    *(uint8_t*)0x7fff001fee09 = t402;
    *(uint64_t*)0x7fff001fee08 = v6030;

    // 0x141dd646a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6099;

    // 0x141dd64a9: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t403;
    *(uint8_t*)0x7fff001fedfe = t404;
    *(uint8_t*)0x7fff001fedfd = t405;
    *(uint8_t*)0x7fff001fedfc = t406;
    *(uint8_t*)0x7fff001fedfb = t407;
    *(uint8_t*)0x7fff001fedfa = t408;
    *(uint8_t*)0x7fff001fedf9 = t409;
    *(uint64_t*)0x7fff001fedf8 = v6181;

    // 0x141dd64d0: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t410;
    *(uint8_t*)0x7fff001fede6 = t411;
    *(uint8_t*)0x7fff001fede5 = t412;
    *(uint8_t*)0x7fff001fede4 = t413;
    *(uint8_t*)0x7fff001fede3 = t414;
    *(uint8_t*)0x7fff001fede2 = t415;
    *(uint8_t*)0x7fff001fede1 = t416;
    *(uint64_t*)0x7fff001fede0 = v6223;

    // 0x141dd64ec: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6242;

    // 0x141dd6524: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t417;
    *(uint8_t*)0x7fff001fee1e = t418;
    *(uint8_t*)0x7fff001fee1d = t419;
    *(uint8_t*)0x7fff001fee1c = t420;
    *(uint8_t*)0x7fff001fee1b = t421;
    *(uint8_t*)0x7fff001fee1a = t422;
    *(uint8_t*)0x7fff001fee19 = t423;
    *(uint64_t*)0x7fff001fee18 = v6303;

    // 0x141dd652f: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6325;

    // 0x141dd656b: movzx eax, sil
    *(bytes<0>*)<sym> = t424;
    *(bytes<0>*)<sym> = t425;

    // 0x141dd6589: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5900;

    // 0x141dd66ec: movzx edi, r8b
    *(bytes<0>*)<sym> = t426;
    *(bytes<0>*)<sym> = t427;

    // 0x141dd6731: mov qword ptr [rcx + r8], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x23;
    *(uint8_t*)0x7fff001ff009 = 0xc5;
    *(uint64_t*)0x7fff001ff008 = v6913;

    // 0x141dd680e: mov qword ptr [r14], r15
    *(uint8_t*)0x7fff001fee47 = t428;
    *(uint8_t*)0x7fff001fee46 = t429;
    *(uint8_t*)0x7fff001fee45 = t430;
    *(uint8_t*)0x7fff001fee44 = t431;
    *(uint8_t*)0x7fff001fee43 = t432;
    *(uint8_t*)0x7fff001fee42 = t433;
    *(uint8_t*)0x7fff001fee41 = t434;
    *(uint64_t*)0x7fff001fee40 = v7165;

    // 0x141dd6815: mov qword ptr [r14 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t435;
    *(uint8_t*)0x7fff001fee4e = t436;
    *(uint8_t*)0x7fff001fee4d = t437;
    *(uint8_t*)0x7fff001fee4c = t438;
    *(uint8_t*)0x7fff001fee4b = t439;
    *(uint8_t*)0x7fff001fee4a = t440;
    *(uint8_t*)0x7fff001fee49 = t441;
    *(uint64_t*)0x7fff001fee48 = v7178;

    // 0x141dd681d: mov qword ptr [r14 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t442;
    *(uint8_t*)0x7fff001fee76 = t443;
    *(uint8_t*)0x7fff001fee75 = t444;
    *(uint8_t*)0x7fff001fee74 = t445;
    *(uint8_t*)0x7fff001fee73 = t446;
    *(uint8_t*)0x7fff001fee72 = t447;
    *(uint8_t*)0x7fff001fee71 = t448;
    *(uint64_t*)0x7fff001fee70 = v7191;

    // 0x141dd6825: mov qword ptr [r14 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t449;
    *(uint8_t*)0x7fff001feece = t450;
    *(uint8_t*)0x7fff001feecd = t451;
    *(uint8_t*)0x7fff001feecc = t452;
    *(uint8_t*)0x7fff001feecb = t453;
    *(uint8_t*)0x7fff001feeca = t454;
    *(uint8_t*)0x7fff001feec9 = t455;
    *(uint64_t*)0x7fff001feec8 = v7204;

    // 0x141dd6830: mov qword ptr [r14 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7217;

    // 0x141dd6837: mov qword ptr [r14 + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t456;
    *(uint8_t*)0x7fff001fef46 = t457;
    *(uint8_t*)0x7fff001fef45 = t458;
    *(uint8_t*)0x7fff001fef44 = t459;
    *(uint8_t*)0x7fff001fef43 = t460;
    *(uint8_t*)0x7fff001fef42 = t461;
    *(uint8_t*)0x7fff001fef41 = t462;
    *(uint64_t*)0x7fff001fef40 = v6478;

    // 0x141dd683e: mov qword ptr [r14 + 0x150], rbx
    *(uint8_t*)0x7fff001fef97 = t463;
    *(uint8_t*)0x7fff001fef96 = t464;
    *(uint8_t*)0x7fff001fef95 = t465;
    *(uint8_t*)0x7fff001fef94 = t466;
    *(uint8_t*)0x7fff001fef93 = t467;
    *(uint8_t*)0x7fff001fef92 = t468;
    *(uint8_t*)0x7fff001fef91 = t469;
    *(uint64_t*)0x7fff001fef90 = v6595;

    // 0x141dd6853: lea edi, [rdx + rsi]
    *(bytes<0>*)<sym> = t470;

    // 0x141dd6867: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dd6871: cmp dil, bl
    *(bytes<0>*)<sym> = t471;

    // 0x141dd6878: cmp bl, al
    *(bytes<0>*)<sym> = t472;

    // 0x141dd687d: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dd6898: movzx ecx, dl
    *(bytes<0>*)<sym> = t473;
    *(bytes<0>*)<sym> = t474;

    // 0x141dd68ac: mov qword ptr [r14 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t475;
    *(uint8_t*)0x7fff001fef9e = t476;
    *(uint8_t*)0x7fff001fef9d = t477;
    *(uint8_t*)0x7fff001fef9c = t478;
    *(uint8_t*)0x7fff001fef9b = t479;
    *(uint8_t*)0x7fff001fef9a = t480;
    *(uint8_t*)0x7fff001fef99 = t481;
    *(uint64_t*)0x7fff001fef98 = v7423;

    // 0x141dd68b7: and ecx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t482;

    // 0x141dd68c4: and ecx, 1
    *(bytes<0>*)<sym> = t483;

    // 0x141dd68e2: mov qword ptr [r14 + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t484;
    *(uint8_t*)0x7fff001fefb6 = t485;
    *(uint8_t*)0x7fff001fefb5 = t486;
    *(uint8_t*)0x7fff001fefb4 = t487;
    *(uint8_t*)0x7fff001fefb3 = t488;
    *(uint8_t*)0x7fff001fefb2 = t489;
    *(uint8_t*)0x7fff001fefb1 = t490;
    *(uint64_t*)0x7fff001fefb0 = v7509;

    // 0x141dd695a: mov qword ptr [r14 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7626;

    // 0x141dd697f: mov qword ptr [r14 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7661;

    // 0x141dd6990: mov qword ptr [r14 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7680;

    // 0x141dd69ab: mov qword ptr [r14 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v7703;

    // 0x14043b870: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xb8;
    *(uint64_t*)0x7fff001fee38 = 0x14043b875;

    // 0x14043b87d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xb8;
    *(uint64_t*)0x7fff001feff8 = 0x14043b881;

    // 0x14023c551: push r15
    *(uint8_t*)0x7fff001feff7 = t491;
    *(uint8_t*)0x7fff001feff6 = t492;
    *(uint8_t*)0x7fff001feff5 = t493;
    *(uint8_t*)0x7fff001feff4 = t494;
    *(uint8_t*)0x7fff001feff3 = t495;
    *(uint8_t*)0x7fff001feff2 = t496;
    *(uint8_t*)0x7fff001feff1 = t497;
    *(uint64_t*)0x7fff001feff0 = v7998;

    // 0x14023c553: push r14
    *(uint8_t*)0x7fff001fefef = t498;
    *(uint8_t*)0x7fff001fefee = t499;
    *(uint8_t*)0x7fff001fefed = t500;
    *(uint8_t*)0x7fff001fefec = t501;
    *(uint8_t*)0x7fff001fefeb = t502;
    *(uint8_t*)0x7fff001fefea = t503;
    *(uint8_t*)0x7fff001fefe9 = t504;
    *(uint64_t*)0x7fff001fefe8 = v7974;

    // 0x14023c555: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v7972;

    // 0x14023c557: push rsi
    *(uint8_t*)0x7fff001fefdf = t505;
    *(uint8_t*)0x7fff001fefde = t506;
    *(uint8_t*)0x7fff001fefdd = t507;
    *(uint8_t*)0x7fff001fefdc = t508;
    *(uint8_t*)0x7fff001fefdb = t509;
    *(uint8_t*)0x7fff001fefda = t510;
    *(uint8_t*)0x7fff001fefd9 = t511;
    *(uint64_t*)0x7fff001fefd8 = v7982;

    // 0x14023c558: push rdi
    *(uint8_t*)0x7fff001fefd7 = t512;
    *(uint8_t*)0x7fff001fefd6 = t513;
    *(uint8_t*)0x7fff001fefd5 = t514;
    *(uint8_t*)0x7fff001fefd4 = t515;
    *(uint8_t*)0x7fff001fefd3 = t516;
    *(uint8_t*)0x7fff001fefd2 = t517;
    *(uint8_t*)0x7fff001fefd1 = t518;
    *(uint64_t*)0x7fff001fefd0 = v8014;

    // 0x14023c559: push rbp
    *(uint8_t*)0x7fff001fefcf = t519;
    *(uint8_t*)0x7fff001fefce = t520;
    *(uint8_t*)0x7fff001fefcd = t521;
    *(uint8_t*)0x7fff001fefcc = t522;
    *(uint8_t*)0x7fff001fefcb = t523;
    *(uint8_t*)0x7fff001fefca = t524;
    *(uint8_t*)0x7fff001fefc9 = t525;
    *(uint64_t*)0x7fff001fefc8 = v8004;

    // 0x14023c55a: push rbx
    *(uint8_t*)0x7fff001fefc7 = t526;
    *(uint8_t*)0x7fff001fefc6 = t527;
    *(uint8_t*)0x7fff001fefc5 = t528;
    *(uint8_t*)0x7fff001fefc4 = t529;
    *(uint8_t*)0x7fff001fefc3 = t530;
    *(uint8_t*)0x7fff001fefc2 = t531;
    *(uint8_t*)0x7fff001fefc1 = t532;
    *(uint64_t*)0x7fff001fefc0 = v8012;

    // 0x14023c55f: mov ebp, edx
    *(bytes<0>*)<sym> = t533;

    // 0x14023c561: mov ebx, r8d
    *(bytes<0>*)<sym> = t534;

    // 0x14023c5e7: call rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x23;
    *(uint8_t*)0x7fff001fef99 = 0xc5;
    *(uint64_t*)0x7fff001fef98 = 0x14023c5e9;

    // 0x7c1d2b8ab2707176: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t535;
    *(uint8_t*)0x7c1d2b8ab2707176 = t535;

    // 0x7c1d2b8ab2707178: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t536;
    *(uint8_t*)0x7c1d2b8ab2707176 = t536;

    // 0x7c1d2b8ab270717a: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t537;
    *(uint8_t*)0x7c1d2b8ab2707176 = t537;

    // 0x7c1d2b8ab270717c: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t538;
    *(uint8_t*)0x7c1d2b8ab2707176 = t538;

    // 0x7c1d2b8ab270717e: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t539;
    *(uint8_t*)0x7c1d2b8ab2707176 = t539;

    // 0x7c1d2b8ab2707180: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t540;
    *(uint8_t*)0x7c1d2b8ab2707176 = t540;

    // 0x7c1d2b8ab2707182: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t541;
    *(uint8_t*)0x7c1d2b8ab2707176 = t541;

    // 0x7c1d2b8ab2707184: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t542;
    *(uint8_t*)0x7c1d2b8ab2707176 = t542;

    // 0x7c1d2b8ab2707186: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t543;
    *(uint8_t*)0x7c1d2b8ab2707176 = t543;

    // 0x7c1d2b8ab2707188: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t544;
    *(uint8_t*)0x7c1d2b8ab2707176 = t544;

    // 0x7c1d2b8ab270718a: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t545;
    *(uint8_t*)0x7c1d2b8ab2707176 = t545;

    // 0x7c1d2b8ab270718c: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t546;
    *(uint8_t*)0x7c1d2b8ab2707176 = t546;

    // 0x7c1d2b8ab270718e: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t547;
    *(uint8_t*)0x7c1d2b8ab2707176 = t547;

    // 0x7c1d2b8ab2707190: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t548;
    *(uint8_t*)0x7c1d2b8ab2707176 = t548;

    // 0x7c1d2b8ab2707192: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t549;
    *(uint8_t*)0x7c1d2b8ab2707176 = t549;

    // 0x7c1d2b8ab2707194: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t550;
    *(uint8_t*)0x7c1d2b8ab2707176 = t550;

    // 0x7c1d2b8ab2707196: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t551;
    *(uint8_t*)0x7c1d2b8ab2707176 = t551;

    // 0x7c1d2b8ab2707198: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t552;
    *(uint8_t*)0x7c1d2b8ab2707176 = t552;

    // 0x7c1d2b8ab270719a: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t553;
    *(uint8_t*)0x7c1d2b8ab2707176 = t553;

    // 0x7c1d2b8ab270719c: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t554;
    *(uint8_t*)0x7c1d2b8ab2707176 = t554;

    // 0x7c1d2b8ab270719e: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t555;
    *(uint8_t*)0x7c1d2b8ab2707176 = t555;

    // 0x7c1d2b8ab27071a0: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t556;
    *(uint8_t*)0x7c1d2b8ab2707176 = t556;

    // 0x7c1d2b8ab27071a2: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t557;
    *(uint8_t*)0x7c1d2b8ab2707176 = t557;

    // 0x7c1d2b8ab27071a4: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t558;
    *(uint8_t*)0x7c1d2b8ab2707176 = t558;

    // 0x7c1d2b8ab27071a6: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t559;
    *(uint8_t*)0x7c1d2b8ab2707176 = t559;

    // 0x7c1d2b8ab27071a8: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t560;
    *(uint8_t*)0x7c1d2b8ab2707176 = t560;

    // 0x7c1d2b8ab27071aa: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t561;
    *(uint8_t*)0x7c1d2b8ab2707176 = t561;

    // 0x7c1d2b8ab27071ac: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t562;
    *(uint8_t*)0x7c1d2b8ab2707176 = t562;

    // 0x7c1d2b8ab27071ae: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t563;
    *(uint8_t*)0x7c1d2b8ab2707176 = t563;

    // 0x7c1d2b8ab27071b0: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t564;
    *(uint8_t*)0x7c1d2b8ab2707176 = t564;

    // 0x7c1d2b8ab27071b2: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t565;
    *(uint8_t*)0x7c1d2b8ab2707176 = t565;

    // 0x7c1d2b8ab27071b4: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t566;
    *(uint8_t*)0x7c1d2b8ab2707176 = t566;

    // 0x7c1d2b8ab27071b6: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t567;
    *(uint8_t*)0x7c1d2b8ab2707176 = t567;

    // 0x7c1d2b8ab27071b8: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t568;
    *(uint8_t*)0x7c1d2b8ab2707176 = t568;

    // 0x7c1d2b8ab27071ba: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t569;
    *(uint8_t*)0x7c1d2b8ab2707176 = t569;

    // 0x7c1d2b8ab27071bc: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t570;
    *(uint8_t*)0x7c1d2b8ab2707176 = t570;

    // 0x7c1d2b8ab27071be: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t571;
    *(uint8_t*)0x7c1d2b8ab2707176 = t571;

    // 0x7c1d2b8ab27071c0: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t572;
    *(uint8_t*)0x7c1d2b8ab2707176 = t572;

    // 0x7c1d2b8ab27071c2: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t573;
    *(uint8_t*)0x7c1d2b8ab2707176 = t573;

    // 0x7c1d2b8ab27071c4: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t574;
    *(uint8_t*)0x7c1d2b8ab2707176 = t574;

    // 0x7c1d2b8ab27071c6: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t575;
    *(uint8_t*)0x7c1d2b8ab2707176 = t575;

    // 0x7c1d2b8ab27071c8: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t576;
    *(uint8_t*)0x7c1d2b8ab2707176 = t576;

    // 0x7c1d2b8ab27071ca: add byte ptr [rax], al
    *(uint8_t*)0x7c1d2b8ab2707176 = t577;
    *(uint8_t*)0x7c1d2b8ab2707176 = t577;
```
