# Devirtualized pseudocode — chain bdll_1803e14cf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e14cf` |
| seed | `0x76650f7f9c4886d1` |
| insns_emulated | `4000` |
| expected_insns | `3897` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1802925e0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3620 |
| raw mem_writes | 2388 |
| stmts after lifting | 6008 |
| constant-only writes before fold | 4193 |
| constant-only writes after fold  | 4193 |
| byte-stores coalesced | 267 |
| stmts killed by DCE | 3187 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001feec0
   rcx = 0x7fff001feec0
   rdx = 0x0
   r12 = 0x5f996f23cae766f4
   r13 = 0x0
   rsp = 0x7fff001fee78
   rip = 0x1802925ea
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2054), 0x0)
    t2 = concat(extract<63:8>(v2247), 0x0)
    t3 = concat(extract<63:8>(v2247), 0x1)
    t4 = (v3383 - v3145)
    t5 = concat(extract<63:8>(v2054), 0x1)
    t6 = (v3396 - v3421)
    t7 = (v3436 + v3428)
    t8 = (v3421 + v3145)
    t9 = (v3450 + v3446)
   t10 = (v3618 ^ v3614)
   t11 = (v3620 * v3614)
   t12 = (v3631 >> 0x3c)
   t13 = (v3640 >> 0x20)
   t14 = (v3642 >> (zext<64>(extract<7:0>(v3633)) & 0x3f))
   t15 = (v3658 ^ v3656)
   t16 = (v3660 * v3656)
   t17 = (v3671 >> 0x3c)
   t18 = (v3691 >> 0x20)
   t19 = (v3693 >> (zext<64>(extract<7:0>(v3673)) & 0x3f))
   t20 = (v3649 ^ v3627)
   t21 = (v3707 * v3614)
   t22 = (v3700 ^ v3667)
   t23 = (v3718 * v3656)
   t24 = (v3725 ^ v3714)
   t25 = (v3736 + v3729)
   t26 = (v3748 ^ v3746)
   t27 = (v3750 * v3746)
   t28 = (v3761 >> 0x3c)
   t29 = (v3770 >> 0x20)
   t30 = (v3772 >> (zext<64>(extract<7:0>(v3763)) & 0x3f))
   t31 = (v3779 ^ v3757)
   t32 = (v3786 * v3746)
   t33 = (v3793 ^ v3714)
   t34 = (v3804 ^ v3797)
   t35 = (v3815 ^ v3813)
   t36 = (v3817 * v3813)
   t37 = (v3828 >> 0x3c)
   t38 = (v3837 >> 0x20)
   t39 = (v3839 >> (zext<64>(extract<7:0>(v3830)) & 0x3f))
   t40 = (v3846 ^ v3824)
   t41 = (v3853 * v3813)
   t42 = (v3860 ^ v3714)
   t43 = (v3871 ^ v3864)
   t44 = (v3873 | v3806)
   t45 = concat(0x0, ((v3892 == 1) ? 0x1 : 0x0))
   t46 = (v3898 ^ v3896)
   t47 = (v3900 * v3896)
   t48 = (v3911 >> 0x3c)
   t49 = (v3920 >> 0x20)
   t50 = (v3922 >> (zext<64>(extract<7:0>(v3913)) & 0x3f))
   t51 = (v3929 ^ v3907)
   t52 = (v3936 * v3896)
   t53 = (v3943 ^ v3714)
   t54 = concat(0x0, ((v3969 == 1) ? 0x1 : 0x0))
   t55 = (v4020 * v3106)
   t56 = (v4028 ^ v4026)
   t57 = (v4030 * v4026)
   t58 = (v4041 >> 0x3c)
   t59 = (v4050 >> 0x20)
   t60 = (v4052 >> (zext<64>(extract<7:0>(v4043)) & 0x3f))
   t61 = zext<?>(v4066)
   t62 = (v4067 * v3738)
   t63 = (v4059 ^ v4037)
   t64 = (v4078 * v4026)
   t65 = (v4091 ^ v4089)
   t66 = (v4093 * v4089)
   t67 = (v4104 >> 0x3c)
   t68 = (v4113 >> 0x20)
   t69 = (v4115 >> (zext<64>(extract<7:0>(v4106)) & 0x3f))
   t70 = (v4122 ^ v4100)
   t71 = (v4129 * v4089)
   t72 = (v4164 - v4074)
   t73 = (v4085 ^ v4136)
   t74 = (v4185 ^ v4178)
   t75 = concat(extract<63:8>(v3947), ((v4192 == 1) ? 0x1 : 0x0))
   t76 = (v4213 ^ v4211)
   t77 = (v4215 * v4211)
   t78 = (v4226 >> 0x3c)
   t79 = (v4235 >> 0x20)
   t80 = (v4237 >> (zext<64>(extract<7:0>(v4228)) & 0x3f))
   t81 = (v4244 ^ v4222)
   t82 = (v4255 * v4211)
   t83 = (v4262 ^ v4136)
   t84 = (v4273 ^ v4266)
   t85 = concat(extract<63:8>(v4222), ((v4280 == 1) ? 0x1 : 0x0))
   t86 = (v4301 ^ v4299)
   t87 = (v4303 * v4299)
   t88 = (v4314 >> 0x3c)
   t89 = (v4323 >> 0x20)
   t90 = (v4325 >> (zext<64>(extract<7:0>(v4316)) & 0x3f))
   t91 = (v4332 ^ v4310)
   t92 = (v4339 * v4299)
   t93 = (v4346 ^ v4136)
   t94 = (v4357 ^ v4350)
   t95 = concat(extract<63:8>(v3415), ((v4364 == 1) ? 0x1 : 0x0))
   t96 = (v4022 ^ v4383)
   t97 = (v4385 * v4383)
   t98 = (v4396 >> 0x3c)
   t99 = (v4405 >> 0x20)
  t100 = (v4407 >> (zext<64>(extract<7:0>(v4398)) & 0x3f))
  t101 = (v4414 ^ v4392)
  t102 = (v4425 * v4383)
  t103 = (v4432 ^ v4136)
  t104 = (v4174 + v4074)
  t105 = (v4462 - v4454)
  t106 = (v4472 + v4464)
  t107 = zext<?>(v4482)
  t108 = concat(extract<63:8>(v4483), (((v4280 == 1) ? 0x1 : 0x0) & ((v4192 == 1) ? 0x1 : 0x0)))
  t109 = concat(extract<63:8>(v4483), ((((v4280 == 1) ? 0x1 : 0x0) & ((v4192 == 1) ? 0x1 : 0x0)) & ((v4364 == 1) ? 0x1 : 0x0)))
  t110 = zext<?>(v4500)
  t111 = zext<?>(v4503)
  t112 = (v4474 * v4504)
  t113 = (v4522 + v4454)
  t114 = (v4651 - v4568)
  t115 = concat(extract<63:8>(v4074), 0x0)
  t116 = (v4975 - v4568)
  t117 = (v4977 - v4674)
  t118 = (v4997 ^ v4993)
  t119 = (v4999 * v4993)
  t120 = (v5010 >> 0x3c)
  t121 = (v5019 >> 0x20)
  t122 = (v5021 >> (zext<64>(extract<7:0>(v5012)) & 0x3f))
  t123 = (v5035 + v4985)
  t124 = (v5028 ^ v5006)
  t125 = (v5045 * v4993)
  t126 = (v5058 ^ v5056)
  t127 = (v5060 * v5056)
  t128 = (v5071 >> 0x3c)
  t129 = (v5080 >> 0x20)
  t130 = (v5082 >> (zext<64>(extract<7:0>(v5073)) & 0x3f))
  t131 = (v5089 ^ v5067)
  t132 = (v5096 * v5056)
  t133 = (v5142 + v4568)
  t134 = (v5152 - v5144)
  t135 = (v5103 ^ v5052)
  t136 = (v5202 ^ v5200)
  t137 = (v5204 * v5200)
  t138 = (v5215 >> 0x3c)
  t139 = (v5224 >> 0x20)
  t140 = (v5226 >> (zext<64>(extract<7:0>(v5217)) & 0x3f))
  t141 = (v5233 ^ v5211)
  t142 = (v5240 * v5200)
  t143 = (v5247 ^ v5052)
  t144 = concat(extract<63:8>(v4074), ((v5266 == 1) ? 0x1 : 0x0))
  t145 = (v5276 ^ v5274)
  t146 = (v5278 * v5274)
  t147 = (v5289 >> 0x3c)
  t148 = (v5298 >> 0x20)
  t149 = (v5300 >> (zext<64>(extract<7:0>(v5291)) & 0x3f))
  t150 = (v5307 ^ v5285)
  t151 = (v5314 * v5274)
  t152 = (v5321 ^ v5052)
  t153 = concat(0x0, ((v5340 == 1) ? 0x1 : 0x0))
  t154 = (v5350 ^ v5348)
  t155 = (v5352 * v5348)
  t156 = (v5363 >> 0x3c)
  t157 = (v5372 >> 0x20)
  t158 = (v5374 >> (zext<64>(extract<7:0>(v5365)) & 0x3f))
  t159 = (v5381 ^ v5359)
  t160 = (v5388 * v5348)
  t161 = (v5395 ^ v5052)
  t162 = (v5399 - v4568)
  t163 = (v5406 - v4674)
  t164 = (v5422 - v5175)
  t165 = (v5438 + v5430)
  t166 = (v5144 + v3028)
  t167 = (v5448 + v5175)
  t168 = concat(extract<63:8>(v4074), (((v5266 == 1) ? 0x1 : 0x0) & ((v5194 == 1) ? 0x1 : 0x0)))
  t169 = concat(extract<63:8>(v4074), ((((v5266 == 1) ? 0x1 : 0x0) & ((v5194 == 1) ? 0x1 : 0x0)) & ((v5340 == 1) ? 0x1 : 0x0)))
  t170 = zext<?>(v5479)
  t171 = zext<?>(v5482)
  t172 = (v5440 * v5483)
  t173 = (v5456 + v5490)
  t174 = (v5513 | v4275)
  t175 = (v4995 - v5528)
  t176 = concat(extract<63:8>(v5430), 0x0)
  t177 = (v5515 | v4187)
  t178 = concat(0xae524ea9bbbd46, ((v5552 == 0) ? 0x1 : 0x0))
  t179 = (v5562 | v5483)
  t180 = concat(0xae524ea9bbbd46, (((v5552 == 0) ? 0x1 : 0x0) & 0x14))
  t181 = zext<?>(v5617)
  t182 = (v5618 | v5564)
  t183 = (v5620 | v5598)
  t184 = (v5530 * v5627)
  t185 = (v5645 + v5528)
  t186 = concat(0x0, ((v4364 == 1) ? 0x1 : 0x0))
  t187 = concat(0x0, (((v4364 == 1) ? 0x1 : 0x0) & ((v4280 == 1) ? 0x1 : 0x0)))
  t188 = concat(0x0, ((((v4364 == 1) ? 0x1 : 0x0) & ((v4280 == 1) ? 0x1 : 0x0)) & ((v4192 == 1) ? 0x1 : 0x0)))
  t189 = zext<?>(v5694)
  t190 = zext<?>(v5699)
  t191 = zext<?>(v5714)
  t192 = concat(extract<63:8>(v4074), 0x1)
  t193 = zext<?>(v6043)
  t194 = concat(extract<63:8>(v6044), 0xb5)
  t195 = concat(0xa36c6bd24108ac, ((v5340 == 1) ? 0x1 : 0x0))
  t196 = concat(0xa36c6bd24108ac, (((v5340 == 1) ? 0x1 : 0x0) & ((v5266 == 1) ? 0x1 : 0x0)))
  t197 = concat(0xa36c6bd24108ac, ((((v5340 == 1) ? 0x1 : 0x0) & ((v5266 == 1) ? 0x1 : 0x0)) & ((v5194 == 1) ? 0x1 : 0x0)))
  t198 = zext<?>(v8433)
  t199 = zext<?>(v8438)
  t200 = zext<?>(v8446)
  t201 = (v8466 * v8447)
  t202 = (v8456 * v8447)
  t203 = (v8478 + v8400)
  t204 = ((v8474 + v8408) + zext<?>(v8486))
  t205 = (v8535 ^ v8543)
  t206 = (v8545 - v8552)
  t207 = (v8554 * v8562)
  t208 = (v8564 + v8552)
  t209 = (v8587 | v4504)
  t210 = (v8596 * v8600)
  t211 = (v8606 * v8602)
  t212 = (v8612 * v8602)
  t213 = (v8608 + v8600)
  t214 = (v8626 * v8600)
  t215 = (v8628 + v8614)
  t216 = (v8618 + v8642)
  t217 = (v8642 + v8600)
  t218 = (v8614 + v8685)
  t219 = (v8693 - v8656)
  t220 = (v8701 * v8562)
  t221 = (v8709 + v8654)
  t222 = (v8734 - v8736)
  t223 = (v8738 * v8562)
  t224 = (v8746 + v8736)
  t225 = (v8769 * v8675)
  t226 = (v8779 * v8775)
  t227 = (v8781 + v8675)
  t228 = (v8805 * v8775)
  t229 = (v8799 + v8812)
  t230 = (v8793 + v8824)
  t231 = (v8812 - v8824)
  t232 = (v8836 * v8562)
  t233 = (v8844 + v8828)
  t234 = (v8867 - v8869)
  t235 = (v8871 * v5627)
  t236 = (v8879 + v8869)
  t237 = (v8902 - v8904)
  t238 = (v8914 | v8771)
  t239 = (v8916 * v8906)
  t240 = (v8940 - v8936)
  t241 = (v8948 * v8562)
  t242 = (v8956 + v8936)
  t243 = (v8960 + v8904)
  t244 = (v9184 * v8482)
  t245 = (v9176 * v8482)
  t246 = (v9213 + v9160)
  t247 = ((v9209 + v9168) + zext<?>(v9219))
  t248 = concat(extract<63:8>(v9236), 0x0)
  t249 = (v21772 * v5564)
  t250 = (v21780 + v21762)
  t251 = (v21949 + v21947)
  t252 = (v21951 + 0x63e19)
  t253 = (v22863 * v22871)
  t254 = (v22855 * v22871)
  t255 = (v22877 + v22839)
  t256 = ((v22873 + v22847) + zext<?>(v22883))
  t257 = (v23058 + v4436)
  t258 = (v23060 * v4504)
  t259 = (v23086 + v23068)
  t260 = (v23113 * v23115)
  t261 = (v23123 * v23115)
  t262 = (v21947 + v23131)
  t263 = (v23131 - v23143)
  t264 = (v23157 + v23155)
  t265 = (v23159 * v5564)
  t266 = (v23117 + v23072)
  t267 = (v23171 + v23143)
  t268 = (v23179 + v23167)
  t269 = (v23195 + v23187)
  t270 = (v23197 + v21959)
  t271 = zext<?>(v23243)
  t272 = zext<?>(v23290)
  t273 = zext<?>(v23301)
  t274 = (v23517 * v23515)
  t275 = (v23523 >> 0x20)
  t276 = (v23532 >> 0x3c)
  t277 = (v23525 >> (zext<64>(extract<7:0>(v23534)) & 0x3f))
  t278 = (v23541 ^ v23519)
  t279 = (v23550 * v23515)
  t280 = (v23557 ^ v23248)
  t281 = (v23568 * v23561)
  t282 = (v23574 ^ v23570)
  t283 = extract<63:56>(v2059)
  t284 = extract<55:48>(v2059)
  t285 = extract<47:40>(v2059)
  t286 = extract<39:32>(v2059)
  t287 = extract<31:24>(v2059)
  t288 = extract<23:16>(v2059)
  t289 = extract<15:8>(v2059)
  t290 = extract<63:56>(v2050)
  t291 = extract<55:48>(v2050)
  t292 = extract<47:40>(v2050)
  t293 = extract<39:32>(v2050)
  t294 = extract<31:24>(v2050)
  t295 = extract<23:16>(v2050)
  t296 = extract<15:8>(v2050)
  t297 = extract<63:56>(v2056)
  t298 = extract<55:48>(v2056)
  t299 = extract<47:40>(v2056)
  t300 = extract<39:32>(v2056)
  t301 = extract<31:24>(v2056)
  t302 = extract<23:16>(v2056)
  t303 = extract<15:8>(v2056)
  t304 = extract<63:56>(v2048)
  t305 = extract<55:48>(v2048)
  t306 = extract<47:40>(v2048)
  t307 = extract<39:32>(v2048)
  t308 = extract<31:24>(v2048)
  t309 = extract<23:16>(v2048)
  t310 = extract<15:8>(v2048)
  t311 = extract<63:56>(v2049)
  t312 = extract<55:48>(v2049)
  t313 = extract<47:40>(v2049)
  t314 = extract<39:32>(v2049)
  t315 = extract<31:24>(v2049)
  t316 = extract<23:16>(v2049)
  t317 = extract<15:8>(v2049)
  t318 = extract<63:56>(v2055)
  t319 = extract<55:48>(v2055)
  t320 = extract<47:40>(v2055)
  t321 = extract<39:32>(v2055)
  t322 = extract<31:24>(v2055)
  t323 = extract<23:16>(v2055)
  t324 = extract<15:8>(v2055)
  t325 = extract<63:56>(v2054)
  t326 = extract<55:48>(v2054)
  t327 = extract<47:40>(v2054)
  t328 = extract<39:32>(v2054)
  t329 = extract<31:24>(v2054)
  t330 = extract<23:16>(v2054)
  t331 = extract<15:8>(v2054)
  t332 = extract<63:56>(v2051)
  t333 = extract<55:48>(v2051)
  t334 = extract<47:40>(v2051)
  t335 = extract<39:32>(v2051)
  t336 = extract<31:24>(v2051)
  t337 = extract<23:16>(v2051)
  t338 = extract<15:8>(v2051)
  t339 = extract<63:56>(v2247)
  t340 = extract<55:48>(v2247)
  t341 = extract<47:40>(v2247)
  t342 = extract<39:32>(v2247)
  t343 = extract<31:24>(v2247)
  t344 = extract<23:16>(v2247)
  t345 = extract<15:8>(v2247)
  t346 = extract<63:56>(v2058)
  t347 = extract<55:48>(v2058)
  t348 = extract<47:40>(v2058)
  t349 = extract<39:32>(v2058)
  t350 = extract<31:24>(v2058)
  t351 = extract<23:16>(v2058)
  t352 = extract<15:8>(v2058)
  t353 = extract<63:56>(v2053)
  t354 = extract<55:48>(v2053)
  t355 = extract<47:40>(v2053)
  t356 = extract<39:32>(v2053)
  t357 = extract<31:24>(v2053)
  t358 = extract<23:16>(v2053)
  t359 = extract<15:8>(v2053)
  t360 = extract<63:56>(v2057)
  t361 = extract<55:48>(v2057)
  t362 = extract<47:40>(v2057)
  t363 = extract<39:32>(v2057)
  t364 = extract<31:24>(v2057)
  t365 = extract<23:16>(v2057)
  t366 = extract<15:8>(v2057)
  t367 = extract<63:56>(v3041)
  t368 = extract<55:48>(v3041)
  t369 = extract<47:40>(v3041)
  t370 = extract<39:32>(v3041)
  t371 = extract<31:24>(v3041)
  t372 = extract<23:16>(v3041)
  t373 = extract<15:8>(v3041)
  t374 = extract<63:56>(v3080)
  t375 = extract<55:48>(v3080)
  t376 = extract<47:40>(v3080)
  t377 = extract<39:32>(v3080)
  t378 = extract<31:24>(v3080)
  t379 = extract<23:16>(v3080)
  t380 = extract<15:8>(v3080)
  t381 = extract<63:56>(v3106)
  t382 = extract<55:48>(v3106)
  t383 = extract<47:40>(v3106)
  t384 = extract<39:32>(v3106)
  t385 = extract<31:24>(v3106)
  t386 = extract<23:16>(v3106)
  t387 = extract<15:8>(v3106)
  t388 = extract<63:56>(v3119)
  t389 = extract<55:48>(v3119)
  t390 = extract<47:40>(v3119)
  t391 = extract<39:32>(v3119)
  t392 = extract<31:24>(v3119)
  t393 = extract<23:16>(v3119)
  t394 = extract<15:8>(v3119)
  t395 = extract<63:56>(v3132)
  t396 = extract<55:48>(v3132)
  t397 = extract<47:40>(v3132)
  t398 = extract<39:32>(v3132)
  t399 = extract<31:24>(v3132)
  t400 = extract<23:16>(v3132)
  t401 = extract<15:8>(v3132)
  t402 = extract<63:56>(v3145)
  t403 = extract<55:48>(v3145)
  t404 = extract<47:40>(v3145)
  t405 = extract<39:32>(v3145)
  t406 = extract<31:24>(v3145)
  t407 = extract<23:16>(v3145)
  t408 = extract<15:8>(v3145)
  t409 = (v3947 - v3954)
  t410 = (extract<31:0>(v4016) & extract<31:0>(v3894))
  t411 = extract<63:56>(v4187)
  t412 = extract<55:48>(v4187)
  t413 = extract<47:40>(v4187)
  t414 = extract<39:32>(v4187)
  t415 = extract<31:24>(v4187)
  t416 = extract<23:16>(v4187)
  t417 = extract<15:8>(v4187)
  t418 = extract<63:56>(v4275)
  t419 = extract<55:48>(v4275)
  t420 = extract<47:40>(v4275)
  t421 = extract<39:32>(v4275)
  t422 = extract<31:24>(v4275)
  t423 = extract<23:16>(v4275)
  t424 = extract<15:8>(v4275)
  t425 = extract<63:56>(v4359)
  t426 = extract<55:48>(v4359)
  t427 = extract<47:40>(v4359)
  t428 = extract<39:32>(v4359)
  t429 = extract<31:24>(v4359)
  t430 = extract<23:16>(v4359)
  t431 = extract<15:8>(v4359)
  t432 = extract<63:56>(v4436)
  t433 = extract<55:48>(v4436)
  t434 = extract<47:40>(v4436)
  t435 = extract<39:32>(v4436)
  t436 = extract<31:24>(v4436)
  t437 = extract<23:16>(v4436)
  t438 = extract<15:8>(v4436)
  t439 = extract<31:0>(v4293)
  t440 = ((((v4280 == 1) ? 0x1 : 0x0) & ((v4192 == 1) ? 0x1 : 0x0)) & ((v4364 == 1) ? 0x1 : 0x0))
  t441 = zext<?>(v4499)
  t442 = (v4500 & 0x1)
  t443 = extract<63:56>(v4504)
  t444 = extract<55:48>(v4504)
  t445 = extract<47:40>(v4504)
  t446 = extract<39:32>(v4504)
  t447 = extract<31:24>(v4503)
  t448 = extract<23:16>(v4503)
  t449 = extract<15:8>(v4503)
  t450 = (v5179 - v5186)
  t451 = (v5251 - v5258)
  t452 = (v5325 - v5332)
  t453 = ((((v5266 == 1) ? 0x1 : 0x0) & ((v5194 == 1) ? 0x1 : 0x0)) & ((v5340 == 1) ? 0x1 : 0x0))
  t454 = zext<?>(v5478)
  t455 = (v5479 & 0x1)
  t456 = extract<63:56>(v5494)
  t457 = extract<55:48>(v5494)
  t458 = extract<47:40>(v5494)
  t459 = extract<39:32>(v5494)
  t460 = extract<31:24>(v5494)
  t461 = extract<23:16>(v5494)
  t462 = extract<15:8>(v5494)
  t463 = extract<63:56>(v5564)
  t464 = extract<55:48>(v5564)
  t465 = extract<47:40>(v5564)
  t466 = extract<39:32>(v5564)
  t467 = extract<31:24>(v5564)
  t468 = extract<23:16>(v5564)
  t469 = extract<15:8>(v5564)
  t470 = (((v5552 == 0) ? 0x1 : 0x0) & 0x14)
  t471 = zext<?>(v5616)
  t472 = extract<63:56>(v5627)
  t473 = extract<55:48>(v5627)
  t474 = extract<47:40>(v5627)
  t475 = extract<39:32>(v5627)
  t476 = extract<31:24>(v5627)
  t477 = extract<23:16>(v5627)
  t478 = extract<15:8>(v5627)
  t479 = extract<63:56>(v5649)
  t480 = extract<55:48>(v5649)
  t481 = extract<47:40>(v5649)
  t482 = extract<39:32>(v5649)
  t483 = extract<31:24>(v5649)
  t484 = extract<23:16>(v5649)
  t485 = extract<15:8>(v5649)
  t486 = ((((v4364 == 1) ? 0x1 : 0x0) & ((v4280 == 1) ? 0x1 : 0x0)) & ((v4192 == 1) ? 0x1 : 0x0))
  t487 = zext<?>(v5693)
  t488 = (v5694 & 0x1)
  t489 = (0x1 | v5699)
  t490 = extract<63:56>(v5715)
  t491 = extract<55:48>(v5715)
  t492 = extract<47:40>(v5715)
  t493 = extract<39:32>(v5715)
  t494 = extract<31:24>(v5714)
  t495 = extract<23:16>(v5714)
  t496 = extract<15:8>(v5714)
  t497 = extract<31:0>(v6024)
  t498 = ((((v5340 == 1) ? 0x1 : 0x0) & ((v5266 == 1) ? 0x1 : 0x0)) & ((v5194 == 1) ? 0x1 : 0x0))
  t499 = zext<?>(v8432)
  t500 = (v8433 | 0x347402eb)
  t501 = (v8438 & 0x1)
  t502 = extract<63:56>(v8484)
  t503 = extract<55:48>(v8484)
  t504 = extract<47:40>(v8484)
  t505 = extract<39:32>(v8484)
  t506 = extract<31:24>(v8484)
  t507 = extract<23:16>(v8484)
  t508 = extract<15:8>(v8484)
  t509 = extract<63:56>(v8503)
  t510 = extract<55:48>(v8503)
  t511 = extract<47:40>(v8503)
  t512 = extract<39:32>(v8503)
  t513 = extract<31:24>(v8503)
  t514 = extract<23:16>(v8503)
  t515 = extract<15:8>(v8503)
  t516 = extract<63:56>(v8568)
  t517 = extract<55:48>(v8568)
  t518 = extract<47:40>(v8568)
  t519 = extract<39:32>(v8568)
  t520 = extract<31:24>(v8568)
  t521 = extract<23:16>(v8568)
  t522 = extract<15:8>(v8568)
  t523 = extract<63:56>(v8713)
  t524 = extract<55:48>(v8713)
  t525 = extract<47:40>(v8713)
  t526 = extract<39:32>(v8713)
  t527 = extract<31:24>(v8713)
  t528 = extract<23:16>(v8713)
  t529 = extract<15:8>(v8713)
  t530 = extract<63:56>(v8750)
  t531 = extract<55:48>(v8750)
  t532 = extract<47:40>(v8750)
  t533 = extract<39:32>(v8750)
  t534 = extract<31:24>(v8750)
  t535 = extract<23:16>(v8750)
  t536 = extract<15:8>(v8750)
  t537 = extract<63:56>(v8848)
  t538 = extract<55:48>(v8848)
  t539 = extract<47:40>(v8848)
  t540 = extract<39:32>(v8848)
  t541 = extract<31:24>(v8848)
  t542 = extract<23:16>(v8848)
  t543 = extract<15:8>(v8848)
  t544 = extract<63:56>(v8883)
  t545 = extract<55:48>(v8883)
  t546 = extract<47:40>(v8883)
  t547 = extract<39:32>(v8883)
  t548 = extract<31:24>(v8883)
  t549 = extract<23:16>(v8883)
  t550 = extract<15:8>(v8883)
  t551 = extract<63:56>(v8771)
  t552 = extract<55:48>(v8771)
  t553 = extract<47:40>(v8771)
  t554 = extract<39:32>(v8771)
  t555 = extract<31:24>(v8771)
  t556 = extract<23:16>(v8771)
  t557 = extract<15:8>(v8771)
  t558 = extract<63:56>(v8968)
  t559 = extract<55:48>(v8968)
  t560 = extract<47:40>(v8968)
  t561 = extract<39:32>(v8968)
  t562 = extract<31:24>(v8968)
  t563 = extract<23:16>(v8968)
  t564 = extract<15:8>(v8968)
  t565 = extract<63:56>(v8482)
  t566 = extract<55:48>(v8482)
  t567 = extract<47:40>(v8482)
  t568 = extract<39:32>(v8482)
  t569 = extract<31:24>(v8446)
  t570 = extract<23:16>(v8446)
  t571 = extract<15:8>(v8446)
  t572 = extract<63:56>(v9217)
  t573 = extract<55:48>(v9217)
  t574 = extract<47:40>(v9217)
  t575 = extract<39:32>(v9217)
  t576 = extract<31:24>(v9217)
  t577 = extract<23:16>(v9217)
  t578 = extract<15:8>(v9217)
  t579 = extract<63:56>(v9236)
  t580 = extract<55:48>(v9236)
  t581 = extract<47:40>(v9236)
  t582 = extract<39:32>(v9236)
  t583 = extract<31:24>(v9236)
  t584 = extract<23:16>(v9236)
  t585 = extract<15:8>(v9236)
  t586 = extract<63:56>(v21959)
  t587 = extract<55:48>(v21959)
  t588 = extract<47:40>(v21959)
  t589 = extract<39:32>(v21959)
  t590 = extract<31:24>(v21959)
  t591 = extract<23:16>(v21959)
  t592 = extract<15:8>(v21959)
  t593 = extract<63:56>(v21991)
  t594 = extract<55:48>(v21991)
  t595 = extract<47:40>(v21991)
  t596 = extract<39:32>(v21991)
  t597 = extract<31:24>(v21991)
  t598 = extract<23:16>(v21991)
  t599 = extract<15:8>(v21991)
  t600 = extract<63:56>(v22004)
  t601 = extract<55:48>(v22004)
  t602 = extract<47:40>(v22004)
  t603 = extract<39:32>(v22004)
  t604 = extract<31:24>(v22004)
  t605 = extract<23:16>(v22004)
  t606 = extract<15:8>(v22004)
  t607 = extract<63:56>(v22017)
  t608 = extract<55:48>(v22017)
  t609 = extract<47:40>(v22017)
  t610 = extract<39:32>(v22017)
  t611 = extract<31:24>(v22017)
  t612 = extract<23:16>(v22017)
  t613 = extract<15:8>(v22017)
  t614 = extract<63:56>(v22030)
  t615 = extract<55:48>(v22030)
  t616 = extract<47:40>(v22030)
  t617 = extract<39:32>(v22030)
  t618 = extract<31:24>(v22030)
  t619 = extract<23:16>(v22030)
  t620 = extract<15:8>(v22030)
  t621 = extract<63:56>(v22043)
  t622 = extract<55:48>(v22043)
  t623 = extract<47:40>(v22043)
  t624 = extract<39:32>(v22043)
  t625 = extract<31:24>(v22043)
  t626 = extract<23:16>(v22043)
  t627 = extract<15:8>(v22043)
  t628 = extract<63:56>(v22056)
  t629 = extract<55:48>(v22056)
  t630 = extract<47:40>(v22056)
  t631 = extract<39:32>(v22056)
  t632 = extract<31:24>(v22056)
  t633 = extract<23:16>(v22056)
  t634 = extract<15:8>(v22056)
  t635 = extract<63:56>(v22069)
  t636 = extract<55:48>(v22069)
  t637 = extract<47:40>(v22069)
  t638 = extract<39:32>(v22069)
  t639 = extract<31:24>(v22069)
  t640 = extract<23:16>(v22069)
  t641 = extract<15:8>(v22069)
  t642 = extract<63:56>(v22082)
  t643 = extract<55:48>(v22082)
  t644 = extract<47:40>(v22082)
  t645 = extract<39:32>(v22082)
  t646 = extract<31:24>(v22082)
  t647 = extract<23:16>(v22082)
  t648 = extract<15:8>(v22082)
  t649 = extract<63:56>(v22095)
  t650 = extract<55:48>(v22095)
  t651 = extract<47:40>(v22095)
  t652 = extract<39:32>(v22095)
  t653 = extract<31:24>(v22095)
  t654 = extract<23:16>(v22095)
  t655 = extract<15:8>(v22095)
  t656 = extract<63:56>(v22108)
  t657 = extract<55:48>(v22108)
  t658 = extract<47:40>(v22108)
  t659 = extract<39:32>(v22108)
  t660 = extract<31:24>(v22108)
  t661 = extract<23:16>(v22108)
  t662 = extract<15:8>(v22108)
  t663 = extract<63:56>(v22121)
  t664 = extract<55:48>(v22121)
  t665 = extract<47:40>(v22121)
  t666 = extract<39:32>(v22121)
  t667 = extract<31:24>(v22121)
  t668 = extract<23:16>(v22121)
  t669 = extract<15:8>(v22121)
  t670 = extract<63:56>(v21784)
  t671 = extract<55:48>(v21784)
  t672 = extract<47:40>(v21784)
  t673 = extract<39:32>(v21784)
  t674 = extract<31:24>(v21784)
  t675 = extract<23:16>(v21784)
  t676 = extract<15:8>(v21784)
  t677 = extract<63:56>(v22881)
  t678 = extract<55:48>(v22881)
  t679 = extract<47:40>(v22881)
  t680 = extract<39:32>(v22881)
  t681 = extract<31:24>(v22881)
  t682 = extract<23:16>(v22881)
  t683 = extract<15:8>(v22881)
  t684 = extract<63:56>(v22889)
  t685 = extract<55:48>(v22889)
  t686 = extract<47:40>(v22889)
  t687 = extract<39:32>(v22889)
  t688 = extract<31:24>(v22889)
  t689 = extract<23:16>(v22889)
  t690 = extract<15:8>(v22889)
  t691 = extract<63:56>(v23094)
  t692 = extract<55:48>(v23094)
  t693 = extract<47:40>(v23094)
  t694 = extract<39:32>(v23094)
  t695 = extract<31:24>(v23094)
  t696 = extract<23:16>(v23094)
  t697 = extract<15:8>(v23094)
  t698 = concat(v22020, v22021, v22022, v22023, v22024, v22025, v22026, v22027, v22007, v22008, v22009, v22010, v22011, v22012, v22013, v22014)
  t699 = concat(v22124, v22125, v22126, v22127, v22128, v22129, v22130, v22131, v22111, v22112, v22113, v22114, v22115, v22116, v22117, v22118)
  t700 = concat(v22909, v22910, v22911, v22912, v22913, v22914, v22915, v22916, v22898, v22899, v22900, v22901, v22902, v22903, v22904, v22905)
  t701 = extract<63:56>(v23264)
  t702 = extract<55:48>(v23264)
  t703 = extract<47:40>(v23264)
  t704 = extract<39:32>(v23264)
  t705 = extract<31:24>(v23264)
  t706 = extract<23:16>(v23264)
  t707 = extract<15:8>(v23264)
  t708 = extract<63:56>(v23268)
  t709 = extract<55:48>(v23268)
  t710 = extract<47:40>(v23268)
  t711 = extract<39:32>(v23268)
  t712 = extract<31:24>(v23268)
  t713 = extract<23:16>(v23268)
  t714 = extract<15:8>(v23268)
  t715 = extract<63:56>(v23288)
  t716 = extract<55:48>(v23288)
  t717 = extract<47:40>(v23288)
  t718 = extract<39:32>(v23288)
  t719 = extract<31:24>(v23288)
  t720 = extract<23:16>(v23288)
  t721 = extract<15:8>(v23288)
  t722 = extract<63:56>(v23284)
  t723 = extract<55:48>(v23284)
  t724 = extract<47:40>(v23284)
  t725 = extract<39:32>(v23284)
  t726 = extract<31:24>(v23284)
  t727 = extract<23:16>(v23284)
  t728 = extract<15:8>(v23284)
  t729 = extract<63:56>(v23241)
  t730 = extract<55:48>(v23241)
  t731 = extract<47:40>(v23241)
  t732 = extract<39:32>(v23241)
  t733 = extract<31:24>(v23241)
  t734 = extract<23:16>(v23241)
  t735 = extract<15:8>(v23241)
  t736 = extract<63:56>(v23276)
  t737 = extract<55:48>(v23276)
  t738 = extract<47:40>(v23276)
  t739 = extract<39:32>(v23276)
  t740 = extract<31:24>(v23276)
  t741 = extract<23:16>(v23276)
  t742 = extract<15:8>(v23276)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18014207e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806251a6: mov rbp, rsp
    rbp = v2783;

    // 0x1806251b0: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x1806251f6: setb r14b
    r14 = t1;

    // 0x180625215: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x18062522a: setb bl
    rbx = t2;

    // 0x18062523d: mov rax, rsi
    rax = v2805;

    // 0x18062524a: mov r8, r15
    r8 = v2905;

    // 0x18062525b: mov rsi, r8
    rsi = v2944;

    // 0x180625280: or bl, r10b
    rbx = t3;

    // 0x180625287: imul rdi, r10
    rdi = v2964;

    // 0x1806252ab: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1806252b6: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x1806252d7: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x1806252e3: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x1806252ef: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x1806252f8: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x180625307: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x180625316: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2058;

    // 0x18062533c: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180625369: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x180625393: mov rsi, r8
    rsi = v2944;

    // 0x1806253a6: imul rdi, r10
    rdi = v3259;

    // 0x1806253bd: mov rdi, r8
    rdi = v2944;

    // 0x1806253d0: imul r11, r10
    r11 = v3308;

    // 0x1806253f7: imul r11, r10
    r11 = v3355;

    // 0x180625401: mov r10, rcx
    r10 = v2942;

    // 0x180625408: sub r10, rbx
    r10 = t4;

    // 0x18062540b: or r14b, r13b
    r14 = t5;

    // 0x180625412: mov r13, r9
    r13 = v3411;

    // 0x180625415: imul r13, r10
    r13 = v3396;

    // 0x180625426: sub r10, r8
    r10 = t6;

    // 0x180625433: add r11, r10
    r11 = t7;

    // 0x180625436: imul r11, r9
    r11 = v3438;

    // 0x18062543a: add r8, rbx
    r8 = t8;

    // 0x18062543d: add r8, r11
    r8 = t9;

    // 0x180625457: mov r10, rcx
    r10 = v3486;

    // 0x18062546a: imul r11, r9
    r11 = v3506;

    // 0x18062549c: imul r10, r9
    r10 = v3575;

    // 0x1806254b7: mov rax, qword ptr [rbp - 0x148]
    rax = v3132;

    // 0x1806254be: mov r11, rax
    r11 = v3616;

    // 0x1806254c1: xor r11, r10
    r11 = t10;

    // 0x1806254c4: imul r11, r10
    r11 = t11;

    // 0x1806254c8: mov rcx, r11
    rcx = v3627;

    // 0x1806254cb: shr rcx, 0x3c
    rcx = t12;

    // 0x1806254cf: mov r9, r11
    r9 = v3627;

    // 0x1806254d2: shr r9, 0x20
    r9 = t13;

    // 0x1806254d6: shr r9, cl
    r9 = t14;

    // 0x1806254e3: mov r14, rax
    r14 = v3616;

    // 0x1806254e6: xor r14, rbx
    r14 = t15;

    // 0x1806254e9: imul r14, rbx
    r14 = t16;

    // 0x1806254ed: mov rcx, r14
    rcx = v3667;

    // 0x1806254f0: shr rcx, 0x3c
    rcx = t17;

    // 0x1806254fb: mov r12, r14
    r12 = v3667;

    // 0x1806254fe: shr r12, 0x20
    r12 = t18;

    // 0x180625502: shr r12, cl
    r12 = t19;

    // 0x180625505: xor r9, r11
    r9 = t20;

    // 0x180625508: imul r9, r10
    r9 = t21;

    // 0x18062550c: xor r12, r14
    r12 = t22;

    // 0x18062550f: imul r12, rbx
    r12 = t23;

    // 0x180625513: xor r12, r9
    r12 = t24;

    // 0x180625520: add r10, r12
    r10 = t25;

    // 0x18062552d: mov rbx, rax
    rbx = v3616;

    // 0x180625530: xor rbx, r11
    rbx = t26;

    // 0x180625533: imul rbx, r11
    rbx = t27;

    // 0x180625537: mov rcx, rbx
    rcx = v3757;

    // 0x18062553a: shr rcx, 0x3c
    rcx = t28;

    // 0x18062553e: mov r14, rbx
    r14 = v3757;

    // 0x180625541: shr r14, 0x20
    r14 = t29;

    // 0x180625545: shr r14, cl
    r14 = t30;

    // 0x180625548: xor r14, rbx
    r14 = t31;

    // 0x18062554b: imul r14, r11
    r14 = t32;

    // 0x18062554f: xor r14, r9
    r14 = t33;

    // 0x18062555c: xor r11, r14
    r11 = t34;

    // 0x180625569: mov r14, rax
    r14 = v3616;

    // 0x18062556c: xor r14, rbx
    r14 = t35;

    // 0x18062556f: imul r14, rbx
    r14 = t36;

    // 0x180625573: mov rcx, r14
    rcx = v3824;

    // 0x180625576: shr rcx, 0x3c
    rcx = t37;

    // 0x18062557a: mov r12, r14
    r12 = v3824;

    // 0x18062557d: shr r12, 0x20
    r12 = t38;

    // 0x180625581: shr r12, cl
    r12 = t39;

    // 0x180625584: xor r12, r14
    r12 = t40;

    // 0x180625587: imul r12, rbx
    r12 = t41;

    // 0x18062558b: xor r12, r9
    r12 = t42;

    // 0x180625598: xor rcx, r12
    rcx = t43;

    // 0x18062559d: or rcx, r11
    rcx = t44;

    // 0x1806255a0: sete bl
    rbx = t45;

    // 0x1806255ad: mov r14, rax
    r14 = v3616;

    // 0x1806255b0: xor r14, r11
    r14 = t46;

    // 0x1806255b3: imul r14, r11
    r14 = t47;

    // 0x1806255b7: mov rcx, r14
    rcx = v3907;

    // 0x1806255ba: shr rcx, 0x3c
    rcx = t48;

    // 0x1806255be: mov r12, r14
    r12 = v3907;

    // 0x1806255c1: shr r12, 0x20
    r12 = t49;

    // 0x1806255c5: shr r12, cl
    r12 = t50;

    // 0x1806255c8: xor r12, r14
    r12 = t51;

    // 0x1806255cb: imul r12, r11
    r12 = t52;

    // 0x1806255cf: xor r12, r9
    r12 = t53;

    // 0x1806255ec: mov rax, qword ptr [rcx + rdx]
    rax = v3020;

    // 0x1806255fe: mov rax, qword ptr [rcx + rsi]
    rax = v3020;

    // 0x180625613: mov rcx, qword ptr [rcx + rdi]
    rcx = v3020;

    // 0x18062561e: sete r14b
    r14 = t54;

    // 0x180625630: imul rdi, qword ptr [rbp - 0x30]
    rdi = t55;

    // 0x18062563f: mov rsi, rdi
    rsi = v4022;

    // 0x180625642: xor rsi, rdx
    rsi = t56;

    // 0x180625645: imul rsi, rdx
    rsi = t57;

    // 0x180625649: mov rcx, rsi
    rcx = v4037;

    // 0x18062564c: shr rcx, 0x3c
    rcx = t58;

    // 0x180625650: mov r9, rsi
    r9 = v4037;

    // 0x180625653: shr r9, 0x20
    r9 = t59;

    // 0x180625657: shr r9, cl
    r9 = t60;

    // 0x18062565a: and r14d, ebx
    r14 = t61;

    // 0x18062565d: imul r14, r10
    r14 = t62;

    // 0x180625661: xor r9, rsi
    r9 = t63;

    // 0x180625664: imul r9, rdx
    r9 = t64;

    // 0x180625672: mov r10, rdi
    r10 = v4022;

    // 0x180625675: xor r10, rdx
    r10 = t65;

    // 0x180625678: imul r10, rdx
    r10 = t66;

    // 0x18062567c: mov rcx, r10
    rcx = v4100;

    // 0x18062567f: shr rcx, 0x3c
    rcx = t67;

    // 0x180625683: mov rsi, r10
    rsi = v4100;

    // 0x180625686: shr rsi, 0x20
    rsi = t68;

    // 0x18062568a: shr rsi, cl
    rsi = t69;

    // 0x18062568d: xor rsi, r10
    rsi = t70;

    // 0x180625690: imul rsi, rdx
    rsi = t71;

    // 0x180625694: mov r15, qword ptr [rbp - 0x158]
    r15 = v2932;

    // 0x18062569e: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v2824;

    // 0x1806256b8: sub rdx, r14
    rdx = t72;

    // 0x1806256bb: imul rdx, rax
    rdx = v4166;

    // 0x1806256bf: xor r9, rsi
    r9 = t73;

    // 0x1806256cc: xor rax, r9
    rax = t74;

    // 0x1806256d6: sete r12b
    r12 = t75;

    // 0x1806256e8: mov r10, rdi
    r10 = v4022;

    // 0x1806256eb: xor r10, r9
    r10 = t76;

    // 0x1806256ee: imul r10, r9
    r10 = t77;

    // 0x1806256f2: mov rcx, r10
    rcx = v4222;

    // 0x1806256f5: shr rcx, 0x3c
    rcx = t78;

    // 0x1806256f9: mov r11, r10
    r11 = v4222;

    // 0x1806256fc: shr r11, 0x20
    r11 = t79;

    // 0x180625700: shr r11, cl
    r11 = t80;

    // 0x180625703: mov rax, qword ptr [rbp - 0x10]
    rax = v3145;

    // 0x18062570e: xor r11, r10
    r11 = t81;

    // 0x180625711: imul r11, r9
    r11 = t82;

    // 0x180625715: xor r11, rsi
    r11 = t83;

    // 0x180625722: xor rax, r11
    rax = t84;

    // 0x18062572c: sete r10b
    r10 = t85;

    // 0x18062573e: mov r9, rdi
    r9 = v4022;

    // 0x180625741: xor r9, rax
    r9 = t86;

    // 0x180625744: imul r9, rax
    r9 = t87;

    // 0x180625748: mov rcx, r9
    rcx = v4310;

    // 0x18062574b: shr rcx, 0x3c
    rcx = t88;

    // 0x18062574f: mov r11, r9
    r11 = v4310;

    // 0x180625752: shr r11, 0x20
    r11 = t89;

    // 0x180625756: shr r11, cl
    r11 = t90;

    // 0x180625759: xor r11, r9
    r11 = t91;

    // 0x18062575c: imul r11, rax
    r11 = t92;

    // 0x180625760: xor r11, rsi
    r11 = t93;

    // 0x18062576d: xor rax, r11
    rax = t94;

    // 0x180625774: sete r13b
    r13 = t95;

    // 0x180625786: xor rdi, rax
    rdi = t96;

    // 0x180625789: imul rdi, rax
    rdi = t97;

    // 0x18062578d: mov rcx, rdi
    rcx = v4392;

    // 0x180625790: shr rcx, 0x3c
    rcx = t98;

    // 0x180625794: mov r9, rdi
    r9 = v4392;

    // 0x180625797: shr r9, 0x20
    r9 = t99;

    // 0x18062579b: shr r9, cl
    r9 = t100;

    // 0x1806257ac: xor r9, rdi
    r9 = t101;

    // 0x1806257af: imul r9, rax
    r9 = t102;

    // 0x1806257b3: xor r9, rsi
    r9 = t103;

    // 0x1806257bd: add rdx, r14
    rdx = t104;

    // 0x1806257c0: mov rax, r9
    rax = v4436;

    // 0x1806257c3: sub rax, rdx
    rax = t105;

    // 0x1806257d0: add r11, rax
    r11 = t106;

    // 0x1806257d3: mov eax, r10d
    rax = t107;

    // 0x1806257d6: and al, r12b
    rax = t108;

    // 0x1806257d9: and al, r13b
    rax = t109;

    // 0x1806257dc: movzx eax, al
    rax = t110;

    // 0x1806257df: and eax, ebx
    rax = t111;

    // 0x1806257e8: imul r11, rax
    r11 = t112;

    // 0x1806257f6: mov rdi, rcx
    rdi = v4423;

    // 0x1806257f9: mov r8, rcx
    r8 = v4423;

    // 0x180625803: mov rcx, r8
    rcx = v4539;

    // 0x18062580a: mov rsi, r8
    rsi = v4539;

    // 0x180625814: add r11, rdx
    r11 = t113;

    // 0x180625828: mov r8, rdi
    r8 = v4528;

    // 0x18062582b: mov r9, rdi
    r9 = v4528;

    // 0x180625835: mov rcx, r8
    rcx = v4600;

    // 0x18062583c: mov rax, r8
    rax = v4600;

    // 0x180625863: sub r12, r11
    r12 = t114;

    // 0x180625870: imul r12, rcx
    r12 = v4653;

    // 0x180625889: mov r10, rdx
    r10 = v4702;

    // 0x18062589d: mov r8, r9
    r8 = v4591;

    // 0x1806258a0: mov rsi, r9
    rsi = v4591;

    // 0x1806258aa: mov rcx, rsi
    rcx = v4730;

    // 0x1806258b1: mov r9, rsi
    r9 = v4730;

    // 0x1806258d2: sete r14b
    r14 = t115;

    // 0x1806258e4: mov r9, r8
    r9 = v4719;

    // 0x1806258f2: mov rcx, r9
    rcx = v4815;

    // 0x1806258f9: mov rsi, r9
    rsi = v4815;

    // 0x18062593b: mov rsi, r8
    rsi = v4719;

    // 0x180625945: mov rcx, rsi
    rcx = v4917;

    // 0x18062594c: mov rdi, rsi
    rdi = v4917;

    // 0x180625967: mov rax, rdi
    rax = v4957;

    // 0x18062596a: sub rax, r11
    rax = t116;

    // 0x18062596d: sub rax, r12
    rax = t117;

    // 0x18062597a: mov r10, qword ptr [rbp - 0x188]
    r10 = v3041;

    // 0x180625981: mov rdx, r10
    rdx = v4995;

    // 0x180625984: xor rdx, r8
    rdx = t118;

    // 0x180625987: imul rdx, r8
    rdx = t119;

    // 0x18062598b: mov rcx, rdx
    rcx = v5006;

    // 0x18062598e: shr rcx, 0x3c
    rcx = t120;

    // 0x180625992: mov rsi, rdx
    rsi = v5006;

    // 0x180625995: shr rsi, 0x20
    rsi = t121;

    // 0x180625999: shr rsi, cl
    rsi = t122;

    // 0x1806259a6: add rdi, rax
    rdi = t123;

    // 0x1806259a9: xor rsi, rdx
    rsi = t124;

    // 0x1806259ac: imul rsi, r8
    rsi = t125;

    // 0x1806259ba: mov rdx, r10
    rdx = v4995;

    // 0x1806259bd: xor rdx, rax
    rdx = t126;

    // 0x1806259c0: imul rdx, rax
    rdx = t127;

    // 0x1806259c4: mov rcx, rdx
    rcx = v5067;

    // 0x1806259c7: shr rcx, 0x3c
    rcx = t128;

    // 0x1806259cb: mov r8, rdx
    r8 = v5067;

    // 0x1806259ce: shr r8, 0x20
    r8 = t129;

    // 0x1806259d2: shr r8, cl
    r8 = t130;

    // 0x1806259d5: xor r8, rdx
    r8 = t131;

    // 0x1806259d8: imul r8, rax
    r8 = t132;

    // 0x1806259f7: lea r13, [r12 + rdi]
    r13 = v4674;

    // 0x1806259fb: add r13, r11
    r13 = t133;

    // 0x180625a08: sub rax, r13
    rax = t134;

    // 0x180625a15: imul rax, rcx
    rax = v5154;

    // 0x180625a19: xor r8, rsi
    r8 = t135;

    // 0x180625a37: mov r8, r10
    r8 = v4995;

    // 0x180625a3a: xor r8, rdx
    r8 = t136;

    // 0x180625a3d: imul r8, rdx
    r8 = t137;

    // 0x180625a41: mov rcx, r8
    rcx = v5211;

    // 0x180625a44: shr rcx, 0x3c
    rcx = t138;

    // 0x180625a48: mov rbx, r8
    rbx = v5211;

    // 0x180625a4b: shr rbx, 0x20
    rbx = t139;

    // 0x180625a4f: shr rbx, cl
    rbx = t140;

    // 0x180625a52: xor rbx, r8
    rbx = t141;

    // 0x180625a55: imul rbx, rdx
    rbx = t142;

    // 0x180625a59: xor rbx, rsi
    rbx = t143;

    // 0x180625a69: sete r14b
    r14 = t144;

    // 0x180625a7e: mov r8, r10
    r8 = v4995;

    // 0x180625a81: xor r8, rdx
    r8 = t145;

    // 0x180625a84: imul r8, rdx
    r8 = t146;

    // 0x180625a88: mov rcx, r8
    rcx = v5285;

    // 0x180625a8b: shr rcx, 0x3c
    rcx = t147;

    // 0x180625a8f: mov rbx, r8
    rbx = v5285;

    // 0x180625a92: shr rbx, 0x20
    rbx = t148;

    // 0x180625a96: shr rbx, cl
    rbx = t149;

    // 0x180625a99: xor rbx, r8
    rbx = t150;

    // 0x180625a9c: imul rbx, rdx
    rbx = t151;

    // 0x180625aa0: xor rbx, rsi
    rbx = t152;

    // 0x180625ab0: sete r9b
    r9 = t153;

    // 0x180625ac5: mov r8, r10
    r8 = v4995;

    // 0x180625ac8: xor r8, rdx
    r8 = t154;

    // 0x180625acb: imul r8, rdx
    r8 = t155;

    // 0x180625acf: mov rcx, r8
    rcx = v5359;

    // 0x180625ad2: shr rcx, 0x3c
    rcx = t156;

    // 0x180625ad6: mov rbx, r8
    rbx = v5359;

    // 0x180625ad9: shr rbx, 0x20
    rbx = t157;

    // 0x180625add: shr rbx, cl
    rbx = t158;

    // 0x180625ae0: xor rbx, r8
    rbx = t159;

    // 0x180625ae3: imul rbx, rdx
    rbx = t160;

    // 0x180625ae7: xor rbx, rsi
    rbx = t161;

    // 0x180625aea: sub rbx, r11
    rbx = t162;

    // 0x180625aed: sub rbx, r12
    rbx = t163;

    // 0x180625af0: sub rbx, rdi
    rbx = v5414;

    // 0x180625af3: sub rbx, rax
    rbx = t164;

    // 0x180625b00: add rcx, rbx
    rcx = t165;

    // 0x180625b03: add r13, qword ptr [rbp - 0x1b8]
    r13 = t166;

    // 0x180625b0a: add r13, rax
    r13 = t167;

    // 0x180625b0d: and r14b, byte ptr [rbp - 0x40]
    r14 = t168;

    // 0x180625b11: and r14b, r9b
    r14 = t169;

    // 0x180625b14: movzx eax, r14b
    rax = t170;

    // 0x180625b18: and eax, r15d
    rax = t171;

    // 0x180625b1b: imul rcx, rax
    rcx = t172;

    // 0x180625b1f: add r13, rcx
    r13 = t173;

    // 0x180625b29: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4359;

    // 0x180625b2d: or rdx, qword ptr [rbp - 0x108]
    rdx = t174;

    // 0x180625b34: mov rsi, qword ptr [rbp - 0x158]
    rsi = v2932;

    // 0x180625b3f: mov r9, qword ptr [rbp - 0x118]
    r9 = v3988;

    // 0x180625b46: sub r10, r9
    r10 = t175;

    // 0x180625b49: mov bl, byte ptr [rbp - 0x68]
    rbx = t176;

    // 0x180625b4e: or rdx, qword ptr [rbp - 0x110]
    rdx = t177;

    // 0x180625b5f: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3537;

    // 0x180625b6a: setne dl
    rdx = t178;

    // 0x180625b6d: mov rdi, qword ptr [rbp - 0x128]
    rdi = v5162;

    // 0x180625b74: or rdi, rax
    rdi = t179;

    // 0x180625b7e: or dl, bl
    rdx = t178;

    // 0x180625b80: and dl, cl
    rdx = t180;

    // 0x180625b82: mov rax, qword ptr [rbp - 0x1a0]
    rax = v5109;

    // 0x180625b89: or rax, qword ptr [rbp - 0x1a8]
    rax = v4661;

    // 0x180625b97: movzx ecx, dl
    rcx = t181;

    // 0x180625b9a: or rcx, rdi
    rcx = t182;

    // 0x180625b9d: or rcx, rax
    rcx = t183;

    // 0x180625ba4: imul r10, rcx
    r10 = t184;

    // 0x180625ba8: add r10, r9
    r10 = t185;

    // 0x180625bb2: mov al, byte ptr [rbp - 0x48]
    rax = t186;

    // 0x180625bb5: and al, byte ptr [rbp - 0x50]
    rax = t187;

    // 0x180625bb8: and al, byte ptr [rbp - 0x60]
    rax = t188;

    // 0x180625bc0: movzx eax, al
    rax = t189;

    // 0x180625bc3: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2824;

    // 0x180625bca: and eax, edx
    rax = t190;

    // 0x180625bce: or edx, eax
    rdx = t191;

    // 0x180625bd0: mov rcx, rdx
    rcx = v5715;

    // 0x180625bd3: mov rsi, rdx
    rsi = v5715;

    // 0x180625bdd: mov r11, qword ptr [rbp - 0x70]
    r11 = v3054;

    // 0x180625bfd: mov rax, rcx
    rax = v5739;

    // 0x180625c03: mov r13, rax
    r13 = v5753;

    // 0x180625c06: add rdx, r10
    rdx = v5745;

    // 0x180625c09: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3067;

    // 0x180625c18: add r12, rdx
    r12 = v5760;

    // 0x180625c1b: add r13, r11
    r13 = v5737;

    // 0x180625c37: mov rdx, qword ptr [rbp - 0x150]
    rdx = v4702;

    // 0x180625c61: mov rax, rcx
    rax = v5739;

    // 0x180625c6e: add rdx, rdi
    rdx = v5858;

    // 0x180625c75: add rsi, rdx
    rsi = v5882;

    // 0x180625c7f: sub rax, r11
    rax = v5866;

    // 0x180625c86: sbb rsi, r10
    rsi = v5894;

    // 0x180625c90: mov r15, qword ptr [rbp - 0x38]
    r15 = v4719;

    // 0x180625cbf: seta r14b
    r14 = t192;

    // 0x180625cce: mov r11d, r14d
    r11 = t193;

    // 0x180625cd1: sub r11b, cl
    r11 = t194;

    // 0x180625d31: mov rbx, rax
    rbx = v6214;

    // 0x180625d34: xor rbx, r11
    rbx = v6216;

    // 0x180625d3b: mov rcx, rbx
    rcx = v6227;

    // 0x180625d42: mov r10, rbx
    r10 = v6227;

    // 0x180625d56: mov rdi, rax
    rdi = v6214;

    // 0x180625d59: xor rdi, rsi
    rdi = v6256;

    // 0x180625d60: mov rcx, rdi
    rcx = v6267;

    // 0x180625d67: mov rdx, rdi
    rdx = v6267;

    // 0x180625d9f: mov rdi, rax
    rdi = v6214;

    // 0x180625da2: xor rdi, rsi
    rdi = v6341;

    // 0x180625da9: mov rcx, rdi
    rcx = v6352;

    // 0x180625db0: mov r10, rdi
    r10 = v6352;

    // 0x180625de3: xor rax, rsi
    rax = v6415;

    // 0x180625dea: mov rcx, rax
    rcx = v6424;

    // 0x180625df1: mov rdi, rax
    rdi = v6424;

    // 0x180625e4d: seta r14b
    r14 = t192;

    // 0x180625ec2: mov r14, rdx
    r14 = v6796;

    // 0x180625ec5: xor r14, rbx
    r14 = v6798;

    // 0x180625ecc: mov rcx, r14
    rcx = v6809;

    // 0x180625ed3: mov r11, r14
    r11 = v6809;

    // 0x180625ee7: mov rdi, rdx
    rdi = v6796;

    // 0x180625eea: xor rdi, rsi
    rdi = v6838;

    // 0x180625ef1: mov rcx, rdi
    rcx = v6849;

    // 0x180625ef8: mov r10, rdi
    r10 = v6849;

    // 0x180625f2a: mov r11, rdx
    r11 = v6796;

    // 0x180625f2d: xor r11, rdi
    r11 = v6916;

    // 0x180625f34: mov rcx, r11
    rcx = v6927;

    // 0x180625f3b: mov rbx, r11
    rbx = v6927;

    // 0x180625f5c: or r11, rsi
    r11 = v6909;

    // 0x180625f69: xor rdx, rsi
    rdx = v6990;

    // 0x180625f70: mov rcx, rdx
    rcx = v6999;

    // 0x180625f77: mov rdi, rdx
    rdi = v6999;

    // 0x180625f98: or rcx, r11
    rcx = v6983;

    // 0x180626054: mov rdi, rax
    rdi = v7368;

    // 0x180626057: xor rdi, rsi
    rdi = v7370;

    // 0x18062605e: mov rcx, rdi
    rcx = v7381;

    // 0x180626065: mov rdx, rdi
    rdx = v7381;

    // 0x180626080: mov rdi, rax
    rdi = v7368;

    // 0x180626083: xor rdi, rsi
    rdi = v7421;

    // 0x18062608a: mov rcx, rdi
    rcx = v7432;

    // 0x180626091: mov r11, rdi
    r11 = v7432;

    // 0x1806260bc: mov rdi, rax
    rdi = v7368;

    // 0x1806260bf: xor rdi, rsi
    rdi = v7488;

    // 0x1806260c6: mov rcx, rdi
    rcx = v7499;

    // 0x1806260cd: mov rbx, rdi
    rbx = v7499;

    // 0x1806260f8: xor rax, rsi
    rax = v7555;

    // 0x1806260ff: mov rcx, rax
    rcx = v7564;

    // 0x180626106: mov rdi, rax
    rdi = v7564;

    // 0x180626110: or r11, r10
    r11 = v7481;

    // 0x18062612a: or rax, r11
    rax = v7593;

    // 0x1806261e2: mov r10, rax
    r10 = v7951;

    // 0x1806261e5: xor r10, rsi
    r10 = v7953;

    // 0x1806261ec: mov rcx, r10
    rcx = v7964;

    // 0x1806261f3: mov rdx, r10
    rdx = v7964;

    // 0x180626207: mov r8, rax
    r8 = v7951;

    // 0x18062620a: xor r8, rdi
    r8 = v7993;

    // 0x180626211: mov rcx, r8
    rcx = v8004;

    // 0x180626218: mov r11, r8
    r11 = v8004;

    // 0x180626250: mov rdi, rax
    rdi = v7951;

    // 0x180626253: xor rdi, rsi
    rdi = v8078;

    // 0x18062625a: mov rcx, rdi
    rcx = v8089;

    // 0x180626261: mov r8, rdi
    r8 = v8089;

    // 0x180626294: xor rax, rsi
    rax = v8152;

    // 0x18062629b: mov rcx, rax
    rcx = v8161;

    // 0x1806262a2: mov rdi, rax
    rdi = v8161;

    // 0x1806262a9: shr rdi, cl
    rdi = v8176;

    // 0x1806262f6: mov rdi, qword ptr [rbp - 0x158]
    rdi = v2932;

    // 0x180626344: add rax, qword ptr [rbp - 0x48]
    rax = v8353;

    // 0x180626348: adc rcx, qword ptr [rbp - 0x100]
    rcx = v8366;

    // 0x18062634f: mov rbx, qword ptr [rbp - 0x150]
    rbx = v5838;

    // 0x180626356: imul rcx, rbx
    rcx = v8382;

    // 0x18062635a: imul rax, rbx
    rax = v8374;

    // 0x18062635e: add r13, rax
    r13 = v8396;

    // 0x180626361: adc r12, rcx
    r12 = v8392;

    // 0x180626364: mov dl, byte ptr [rbp - 0xc8]
    rdx = t195;

    // 0x18062636a: and dl, byte ptr [rbp - 0xd0]
    rdx = t196;

    // 0x180626370: and dl, byte ptr [rbp - 0x40]
    rdx = t197;

    // 0x180626373: movzx esi, dl
    rsi = t198;

    // 0x180626376: mov rdx, rdi
    rdx = v8286;

    // 0x180626379: or esi, edx
    rsi = t199;

    // 0x18062637b: and esi, dword ptr [rbp - 0x28]
    rsi = t200;

    // 0x18062637e: mov rdi, qword ptr [rbp - 0x118]
    rdi = v5866;

    // 0x180626388: mov rax, qword ptr [rbp - 0x110]
    rax = v5894;

    // 0x180626392: imul rax, rsi
    rax = t201;

    // 0x180626396: imul rdi, rsi
    rdi = t202;

    // 0x18062639a: mov r14, rsi
    r14 = v8447;

    // 0x18062639d: add rdi, r13
    rdi = t203;

    // 0x1806263a7: adc rax, r12
    rax = t204;

    // 0x1806263be: mov rdi, rdx
    rdi = v8436;

    // 0x1806263ce: mov r11, qword ptr [rbp - 0x10]
    r11 = v3145;

    // 0x1806263d2: xor rcx, r11
    rcx = t205;

    // 0x1806263d5: mov rax, qword ptr [rbp - 0x88]
    rax = v3080;

    // 0x1806263dc: sub rcx, rax
    rcx = t206;

    // 0x1806263df: mov r12, qword ptr [rbp - 0x128]
    r12 = v5564;

    // 0x1806263e6: imul rcx, r12
    rcx = t207;

    // 0x1806263ea: add rcx, rax
    rcx = t208;

    // 0x1806263f4: mov rcx, qword ptr [rbp - 0x180]
    rcx = v4146;

    // 0x1806263fb: or rcx, qword ptr [rbp - 0x1b0]
    rcx = t209;

    // 0x180626402: mov rax, rcx
    rax = v8589;

    // 0x180626405: mov rdx, rcx
    rdx = v8589;

    // 0x180626408: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3106;

    // 0x18062640c: imul rax, rcx
    rax = t210;

    // 0x18062641a: imul r9, rax
    r9 = t211;

    // 0x180626428: imul r8, rax
    r8 = t212;

    // 0x18062642c: add r9, rcx
    r9 = t213;

    // 0x180626439: imul rax, rcx
    rax = t214;

    // 0x18062643d: add rax, r8
    rax = t215;

    // 0x180626440: mov rsi, qword ptr [rbp - 0x120]
    rsi = v5598;

    // 0x180626447: imul rax, rsi
    rax = v8632;

    // 0x18062644b: add r9, rax
    r9 = t216;

    // 0x18062644e: mov r15, r9
    r15 = v8646;

    // 0x180626451: add rax, rcx
    rax = t217;

    // 0x18062646b: mov r10, qword ptr [rbp - 0x80]
    r10 = v2905;

    // 0x180626475: add r8, r9
    r8 = t218;

    // 0x180626478: sub r8, rax
    r8 = t219;

    // 0x18062647b: imul r8, r12
    r8 = t220;

    // 0x18062647f: add r8, r15
    r8 = t221;

    // 0x180626489: mov r15, qword ptr [rbp - 0x148]
    r15 = v3132;

    // 0x180626490: mov rcx, r15
    rcx = v8732;

    // 0x180626493: mov r8, qword ptr [rbp - 0x90]
    r8 = v3119;

    // 0x18062649a: sub rcx, r8
    rcx = t222;

    // 0x18062649d: imul rcx, r12
    rcx = t223;

    // 0x1806264a1: add rcx, r8
    rcx = t224;

    // 0x1806264ab: mov rax, rdx
    rax = v8598;

    // 0x1806264ae: mov r8, rdx
    r8 = v8598;

    // 0x1806264b1: mov rcx, r10
    rcx = v8675;

    // 0x1806264b4: imul rax, r10
    rax = t225;

    // 0x1806264c2: imul rdx, rax
    rdx = t226;

    // 0x1806264c6: add rdx, r10
    rdx = t227;

    // 0x1806264c9: mov r10, rdx
    r10 = v8785;

    // 0x1806264cc: mov rdx, rcx
    rdx = v8773;

    // 0x1806264ea: imul rdx, rax
    rdx = t228;

    // 0x1806264ee: add rcx, rdx
    rcx = t229;

    // 0x1806264f1: imul rcx, rsi
    rcx = v8816;

    // 0x1806264f5: add r10, rcx
    r10 = t230;

    // 0x1806264f8: sub rdx, rcx
    rdx = t231;

    // 0x1806264fb: imul rdx, r12
    rdx = t232;

    // 0x1806264ff: add rdx, r10
    rdx = t233;

    // 0x180626509: mov rax, r15
    rax = v8732;

    // 0x18062650c: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3973;

    // 0x180626510: sub rax, rcx
    rax = t234;

    // 0x180626513: imul rax, qword ptr [rbp - 0x58]
    rax = t235;

    // 0x180626518: add rax, rcx
    rax = t236;

    // 0x180626522: mov rcx, r11
    rcx = v8543;

    // 0x180626525: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3212;

    // 0x18062652c: sub rcx, rdx
    rcx = t237;

    // 0x18062652f: mov rax, rsi
    rax = v8640;

    // 0x180626532: or rax, r8
    rax = t238;

    // 0x180626535: mov r15, r8
    r15 = v8771;

    // 0x18062653f: imul rax, rcx
    rax = t239;

    // 0x180626546: sub r9, rax
    r9 = t240;

    // 0x180626549: imul r9, r12
    r9 = t241;

    // 0x18062654d: add r9, rax
    r9 = t242;

    // 0x180626550: add r9, rdx
    r9 = t243;

    // 0x18062655a: mov r8, qword ptr [rbp - 0xe0]
    r8 = v5715;

    // 0x180626561: mov r9, r8
    r9 = v8987;

    // 0x180626564: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3147;

    // 0x180626587: mov rax, r9
    rax = v8993;

    // 0x18062658d: mov rcx, rax
    rcx = v9007;

    // 0x180626590: add rdx, rdi
    rdx = v8999;

    // 0x180626593: mov r12, r8
    r12 = v8987;

    // 0x180626596: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3160;

    // 0x1806265a5: add rsi, rdx
    rsi = v9014;

    // 0x1806265a8: add rcx, r13
    rcx = v8991;

    // 0x1806265b8: mov rax, qword ptr [rbp - 0x38]
    rax = v4719;

    // 0x1806265cd: mov r11, rax
    r11 = v9068;

    // 0x1806265d0: mov r10, rdx
    r10 = v9069;

    // 0x1806265d6: sub r11, r13
    r11 = v9073;

    // 0x1806265d9: sbb r10, r8
    r10 = v9077;

    // 0x1806265f4: mov rax, r9
    rax = v8993;

    // 0x1806265fa: add rdx, rdi
    rdx = v9103;

    // 0x180626601: add r12, rdx
    r12 = v9116;

    // 0x180626604: add r11, rax
    r11 = v9085;

    // 0x180626607: adc r10, r12
    r10 = v9093;

    // 0x18062660a: imul r10, rbx
    r10 = v9144;

    // 0x18062660e: imul r11, rbx
    r11 = v9136;

    // 0x180626612: add rcx, r11
    rcx = v9156;

    // 0x180626615: adc rsi, r10
    rsi = v9152;

    // 0x180626628: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3595;

    // 0x18062663b: imul r12, r14
    r12 = t244;

    // 0x18062663f: imul rax, r14
    rax = t245;

    // 0x180626643: add rax, rcx
    rax = t246;

    // 0x18062664d: adc r12, rsi
    r12 = t247;

    // 0x180626657: mov rax, r15
    rax = v8923;

    // 0x18062665a: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3173;

    // 0x180626688: add rcx, rsi
    rcx = v9257;

    // 0x180626692: sub rdx, rsi
    rdx = v9271;

    // 0x1806266d7: mov r11, rcx
    r11 = v9375;

    // 0x1806266e3: mov rcx, r14
    rcx = v9328;

    // 0x1806266f1: mov rsi, r10
    rsi = v9346;

    // 0x1806266f8: mov rcx, r15
    rcx = v9357;

    // 0x180626706: mov rcx, r11
    rcx = v9379;

    // 0x18062679d: mov rdi, rdx
    rdi = v9720;

    // 0x1806267a0: xor rdi, rsi
    rdi = v9722;

    // 0x1806267a7: mov rcx, rdi
    rcx = v9733;

    // 0x1806267ae: mov rax, rdi
    rax = v9733;

    // 0x1806267c2: mov r9, rdx
    r9 = v9720;

    // 0x1806267c5: xor r9, r8
    r9 = v9762;

    // 0x1806267cc: mov rcx, r9
    rcx = v9773;

    // 0x1806267d3: mov rbx, r9
    rbx = v9773;

    // 0x180626805: mov r8, rdx
    r8 = v9720;

    // 0x180626808: xor r8, rdi
    r8 = v9840;

    // 0x18062680f: mov rcx, r8
    rcx = v9851;

    // 0x180626816: mov r9, r8
    r9 = v9851;

    // 0x180626841: xor rdx, r8
    rdx = v9907;

    // 0x180626848: mov rcx, rdx
    rcx = v9916;

    // 0x18062684f: mov r9, rdx
    r9 = v9916;

    // 0x180626870: or rax, rsi
    rax = v9833;

    // 0x180626875: or rax, rdi
    rax = v9900;

    // 0x180626882: mov rax, r15
    rax = v9357;

    // 0x18062688d: mov rsi, r11
    rsi = v9379;

    // 0x180626894: mov rax, r14
    rax = v9328;

    // 0x18062689f: mov rax, r10
    rax = v9346;

    // 0x1806268ad: mov rcx, r15
    rcx = v9357;

    // 0x1806268b8: mov rdx, r11
    rdx = v9379;

    // 0x1806268bf: mov rcx, r14
    rcx = v9328;

    // 0x1806268cd: mov rcx, r10
    rcx = v9346;

    // 0x1806268fe: mov rsi, r15
    rsi = v9357;

    // 0x18062690c: mov rsi, r11
    rsi = v9379;

    // 0x180626913: mov r9, r14
    r9 = v9328;

    // 0x180626921: mov r9, r10
    r9 = v9346;

    // 0x18062696a: mov rdi, rdx
    rdi = v10404;

    // 0x18062696d: xor rdi, rsi
    rdi = v10406;

    // 0x180626974: mov rcx, rdi
    rcx = v10417;

    // 0x18062697b: mov rax, rdi
    rax = v10417;

    // 0x180626992: mov r8, rdx
    r8 = v10404;

    // 0x180626995: xor r8, rdi
    r8 = v10453;

    // 0x18062699c: mov rcx, r8
    rcx = v10464;

    // 0x1806269a3: mov r9, r8
    r9 = v10464;

    // 0x1806269d8: mov rdi, rdx
    rdi = v10404;

    // 0x1806269db: xor rdi, rsi
    rdi = v10531;

    // 0x1806269e2: mov rcx, rdi
    rcx = v10542;

    // 0x1806269e9: mov r8, rdi
    r8 = v10542;

    // 0x180626a1c: xor rdx, rsi
    rdx = v10605;

    // 0x180626a23: mov rcx, rdx
    rcx = v10614;

    // 0x180626a2a: mov rdi, rdx
    rdi = v10614;

    // 0x180626a43: mov rsi, rax
    rsi = v10663;

    // 0x180626a59: mov rdi, r11
    rdi = v9379;

    // 0x180626a5c: mov rcx, r11
    rcx = v9379;

    // 0x180626a63: mov r11, r15
    r11 = v9357;

    // 0x180626a78: mov rcx, r15
    rcx = v9357;

    // 0x180626a86: mov r8, rdi
    r8 = v10688;

    // 0x180626a91: mov rsi, r14
    rsi = v9328;

    // 0x180626a94: mov r15, r14
    r15 = v9328;

    // 0x180626a9b: mov rcx, r10
    rcx = v9346;

    // 0x180626aaa: mov r13, r11
    r13 = v10699;

    // 0x180626ab5: mov rdx, r14
    rdx = v9328;

    // 0x180626ace: setne r12b
    r12 = t248;

    // 0x180626aff: mov r8, rsi
    r8 = v10775;

    // 0x180626b46: mov rdi, rdx
    rdi = v11107;

    // 0x180626b49: xor rdi, rax
    rdi = v11109;

    // 0x180626b50: mov rcx, rdi
    rcx = v11120;

    // 0x180626b57: mov rsi, rdi
    rsi = v11120;

    // 0x180626b72: mov r9, rdx
    r9 = v11107;

    // 0x180626b75: xor r9, rdi
    r9 = v11160;

    // 0x180626b7c: mov rcx, r9
    rcx = v11171;

    // 0x180626b83: mov rax, r9
    rax = v11171;

    // 0x180626bb5: mov rdi, rdx
    rdi = v11107;

    // 0x180626bb8: xor rdi, rsi
    rdi = v11238;

    // 0x180626bbf: mov rcx, rdi
    rcx = v11249;

    // 0x180626bc6: mov r9, rdi
    r9 = v11249;

    // 0x180626bf8: xor rdx, rdi
    rdx = v11316;

    // 0x180626bff: mov rcx, rdx
    rcx = v11325;

    // 0x180626c06: mov rsi, rdx
    rsi = v11325;

    // 0x180626c2b: mov rax, qword ptr [rbp - 0xb8]
    rax = v10737;

    // 0x180626c41: mov rsi, rax
    rsi = v11417;

    // 0x180626cab: mov r8, rdx
    r8 = v11612;

    // 0x180626cae: xor r8, rdi
    r8 = v11614;

    // 0x180626cb5: mov rcx, r8
    rcx = v11625;

    // 0x180626cbc: mov rsi, r8
    rsi = v11625;

    // 0x180626cd0: mov r10, rdx
    r10 = v11612;

    // 0x180626cd3: xor r10, r9
    r10 = v11654;

    // 0x180626cda: mov rcx, r10
    rcx = v11665;

    // 0x180626ce1: mov rax, r10
    rax = v11665;

    // 0x180626d13: mov r8, rdx
    r8 = v11612;

    // 0x180626d16: xor r8, rsi
    r8 = v11732;

    // 0x180626d1d: mov rcx, r8
    rcx = v11743;

    // 0x180626d24: mov r9, r8
    r9 = v11743;

    // 0x180626d45: or rsi, rdi
    rsi = v11725;

    // 0x180626d52: xor rdx, rdi
    rdx = v11806;

    // 0x180626d59: mov rcx, rdx
    rcx = v11815;

    // 0x180626d60: mov r8, rdx
    r8 = v11815;

    // 0x180626d83: or rax, rsi
    rax = v11799;

    // 0x180626dae: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v9413;

    // 0x180626dba: mov r8, rdi
    r8 = v11955;

    // 0x180626dbd: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v9442;

    // 0x180626e23: mov rdx, rax
    rdx = v12134;

    // 0x180626e26: xor rdx, rdi
    rdx = v12136;

    // 0x180626e2d: mov rcx, rdx
    rcx = v12147;

    // 0x180626e34: mov rsi, rdx
    rsi = v12147;

    // 0x180626e4b: mov r9, rax
    r9 = v12134;

    // 0x180626e4e: xor r9, r8
    r9 = v12183;

    // 0x180626e55: mov rcx, r9
    rcx = v12194;

    // 0x180626e5c: mov rdx, r9
    rdx = v12194;

    // 0x180626e7e: mov r8, rax
    r8 = v12134;

    // 0x180626e81: xor r8, rdi
    r8 = v12245;

    // 0x180626e88: mov rcx, r8
    rcx = v12256;

    // 0x180626e8f: mov r9, r8
    r9 = v12256;

    // 0x180626ebd: or rsi, rcx
    rsi = v12287;

    // 0x180626eca: xor rax, rdi
    rax = v12328;

    // 0x180626ed1: mov rcx, rax
    rcx = v12337;

    // 0x180626ed8: mov r8, rax
    r8 = v12337;

    // 0x180626efb: or rax, rsi
    rax = v12321;

    // 0x180626f05: mov rax, qword ptr [rbp - 0xd8]
    rax = v8227;

    // 0x180626f19: mov r10, qword ptr [rbp - 0x10]
    r10 = v10699;

    // 0x180626f23: mov r11, qword ptr [rbp - 0x30]
    r11 = v9328;

    // 0x180626fbe: mov rdx, rax
    rdx = v12721;

    // 0x180626fc1: xor rdx, rdi
    rdx = v12723;

    // 0x180626fc8: mov rcx, rdx
    rcx = v12734;

    // 0x180626fcf: mov rsi, rdx
    rsi = v12734;

    // 0x180626fe6: mov r9, rax
    r9 = v12721;

    // 0x180626fe9: xor r9, r8
    r9 = v12770;

    // 0x180626ff0: mov rcx, r9
    rcx = v12781;

    // 0x180626ff7: mov rdx, r9
    rdx = v12781;

    // 0x180627019: mov r9, rax
    r9 = v12721;

    // 0x18062701c: xor r9, r8
    r9 = v12832;

    // 0x180627023: mov rcx, r9
    rcx = v12843;

    // 0x18062702a: mov rdi, r9
    rdi = v12843;

    // 0x18062705c: xor rax, rsi
    rax = v12910;

    // 0x180627063: mov rcx, rax
    rcx = v12919;

    // 0x18062706a: mov r8, rax
    r8 = v12919;

    // 0x1806270a6: mov rsi, r11
    rsi = v12458;

    // 0x1806270b0: mov rcx, r10
    rcx = v12447;

    // 0x1806270ba: mov r14, r10
    r14 = v12447;

    // 0x1806270c2: mov r15, r11
    r15 = v12458;

    // 0x180627141: mov rdi, rax
    rdi = v13270;

    // 0x180627144: xor rdi, rdx
    rdi = v13272;

    // 0x18062714b: mov rcx, rdi
    rcx = v13283;

    // 0x180627152: mov rsi, rdi
    rsi = v13283;

    // 0x18062716d: mov r8, rax
    r8 = v13270;

    // 0x180627170: xor r8, rdi
    r8 = v13323;

    // 0x180627177: mov rcx, r8
    rcx = v13334;

    // 0x18062717e: mov rdx, r8
    rdx = v13334;

    // 0x18062719c: mov r9, rax
    r9 = v13270;

    // 0x18062719f: xor r9, r8
    r9 = v13381;

    // 0x1806271a6: mov rcx, r9
    rcx = v13392;

    // 0x1806271ad: mov rdi, r9
    rdi = v13392;

    // 0x1806271df: xor rax, rsi
    rax = v13459;

    // 0x1806271e6: mov rcx, rax
    rcx = v13468;

    // 0x1806271ed: mov r8, rax
    r8 = v13468;

    // 0x180627229: mov rsi, r11
    rsi = v12458;

    // 0x180627235: mov r8, r10
    r8 = v12447;

    // 0x180627242: mov rax, r11
    rax = v12458;

    // 0x18062724e: mov rdi, r10
    rdi = v12447;

    // 0x180627281: mov rsi, r11
    rsi = v12458;

    // 0x1806272cb: mov rdi, rax
    rdi = v13827;

    // 0x1806272ce: xor rdi, rsi
    rdi = v13829;

    // 0x1806272d5: mov rcx, rdi
    rcx = v13840;

    // 0x1806272dc: mov rdx, rdi
    rdx = v13840;

    // 0x1806272e3: shr rdx, cl
    rdx = v13855;

    // 0x1806272f7: mov r8, rax
    r8 = v13827;

    // 0x1806272fa: xor r8, rsi
    r8 = v13880;

    // 0x180627301: mov rcx, r8
    rcx = v13891;

    // 0x180627308: mov rdi, r8
    rdi = v13891;

    // 0x180627326: mov r9, rax
    r9 = v13827;

    // 0x180627329: xor r9, r8
    r9 = v13938;

    // 0x180627330: mov rcx, r9
    rcx = v13949;

    // 0x180627337: mov rsi, r9
    rsi = v13949;

    // 0x180627362: xor rax, rdi
    rax = v14005;

    // 0x180627369: mov rcx, rax
    rcx = v14014;

    // 0x180627370: mov r8, rax
    r8 = v14014;

    // 0x180627387: or rcx, r10
    rcx = v13980;

    // 0x1806273a3: or rax, rcx
    rax = v14052;

    // 0x1806273ad: mov rsi, r15
    rsi = v13050;

    // 0x1806273b9: mov r8, r14
    r8 = v13039;

    // 0x1806273c6: mov rax, r15
    rax = v13050;

    // 0x1806273d2: mov rdi, r14
    rdi = v13039;

    // 0x180627405: mov rsi, r15
    rsi = v13050;

    // 0x18062740c: mov r10, r14
    r10 = v13039;

    // 0x180627452: mov rdx, rax
    rdx = v14387;

    // 0x180627455: xor rdx, rdi
    rdx = v14389;

    // 0x18062745c: mov rcx, rdx
    rcx = v14400;

    // 0x180627463: mov rsi, rdx
    rsi = v14400;

    // 0x18062747a: mov r9, rax
    r9 = v14387;

    // 0x18062747d: xor r9, r8
    r9 = v14436;

    // 0x180627484: mov rcx, r9
    rcx = v14447;

    // 0x18062748b: mov rdx, r9
    rdx = v14447;

    // 0x1806274ad: mov r9, rax
    r9 = v14387;

    // 0x1806274b0: xor r9, r8
    r9 = v14498;

    // 0x1806274b7: mov rcx, r9
    rcx = v14509;

    // 0x1806274be: mov rdi, r9
    rdi = v14509;

    // 0x1806274f0: xor rax, rsi
    rax = v14576;

    // 0x1806274f7: mov rcx, rax
    rcx = v14585;

    // 0x1806274fe: mov r8, rax
    r8 = v14585;

    // 0x180627537: mov rdx, qword ptr [rbp - 0x168]
    rdx = v9346;

    // 0x18062753e: mov rcx, rdx
    rcx = v14672;

    // 0x18062754b: mov r9, qword ptr [rbp - 0x28]
    r9 = v10688;

    // 0x18062754f: mov r8, r9
    r8 = v14692;

    // 0x18062755c: mov rax, rdx
    rax = v14672;

    // 0x18062755f: mov r11, rdx
    r11 = v14672;

    // 0x18062756c: mov rdx, r9
    rdx = v14692;

    // 0x18062756f: mov r12, r9
    r12 = v14692;

    // 0x1806275a0: mov rcx, r11
    rcx = v14721;

    // 0x1806275a7: mov r10, r12
    r10 = v14741;

    // 0x1806275f2: mov rdi, rax
    rdi = v14954;

    // 0x1806275f5: xor rdi, rsi
    rdi = v14956;

    // 0x1806275fc: mov rcx, rdi
    rcx = v14967;

    // 0x180627603: mov rdx, rdi
    rdx = v14967;

    // 0x18062761a: mov r8, rax
    r8 = v14954;

    // 0x18062761d: xor r8, rdi
    r8 = v15003;

    // 0x180627624: mov rcx, r8
    rcx = v15014;

    // 0x18062762b: mov r9, r8
    r9 = v15014;

    // 0x180627660: mov rdi, rax
    rdi = v14954;

    // 0x180627663: xor rdi, rsi
    rdi = v15081;

    // 0x18062766a: mov rcx, rdi
    rcx = v15092;

    // 0x180627671: mov r8, rdi
    r8 = v15092;

    // 0x1806276a4: xor rax, rsi
    rax = v15155;

    // 0x1806276ab: mov rcx, rax
    rcx = v15164;

    // 0x1806276b2: mov rdi, rax
    rdi = v15164;

    // 0x1806276ed: mov rbx, r11
    rbx = v14721;

    // 0x18062770a: mov r13, r12
    r13 = v14741;

    // 0x18062771d: mov r10, r15
    r10 = v13050;

    // 0x180627730: mov r12, r14
    r12 = v13039;

    // 0x18062777c: mov r10, rbx
    r10 = v15263;

    // 0x18062778e: mov rbx, r13
    rbx = v15299;

    // 0x1806277db: mov rsi, rdx
    rsi = v15626;

    // 0x1806277de: xor rsi, r9
    rsi = v15628;

    // 0x1806277e5: mov rcx, rsi
    rcx = v15639;

    // 0x1806277ec: mov r8, rsi
    r8 = v15639;

    // 0x180627803: mov r14, rdx
    r14 = v15626;

    // 0x180627806: xor r14, r11
    r14 = v15675;

    // 0x18062780d: mov rcx, r14
    rcx = v15686;

    // 0x180627814: mov rsi, r14
    rsi = v15686;

    // 0x18062784b: mov r9, rdx
    r9 = v15626;

    // 0x18062784e: xor r9, r8
    r9 = v15753;

    // 0x180627855: mov rcx, r9
    rcx = v15764;

    // 0x18062785c: mov r11, r9
    r11 = v15764;

    // 0x18062788f: xor rdx, r8
    rdx = v15827;

    // 0x180627896: mov rcx, rdx
    rcx = v15836;

    // 0x18062789d: mov r9, rdx
    r9 = v15836;

    // 0x1806278d3: mov r13, rbx
    r13 = v15514;

    // 0x1806278e3: mov r14, r10
    r14 = v15485;

    // 0x1806278f4: mov r10, rbx
    r10 = v15514;

    // 0x180627904: mov r13, r14
    r13 = v15946;

    // 0x180627993: mov r9, rdx
    r9 = v16218;

    // 0x180627996: xor r9, r8
    r9 = v16220;

    // 0x18062799d: mov rcx, r9
    rcx = v16231;

    // 0x1806279a4: mov rsi, r9
    rsi = v16231;

    // 0x1806279b8: mov r14, rdx
    r14 = v16218;

    // 0x1806279bb: xor r14, r11
    r14 = v16260;

    // 0x1806279c2: mov rcx, r14
    rcx = v16271;

    // 0x1806279c9: mov r15, r14
    r15 = v16271;

    // 0x180627a03: mov r9, rdx
    r9 = v16218;

    // 0x180627a06: xor r9, r8
    r9 = v16345;

    // 0x180627a0d: mov rcx, r9
    rcx = v16356;

    // 0x180627a14: mov r11, r9
    r11 = v16356;

    // 0x180627a47: xor rdx, r8
    rdx = v16419;

    // 0x180627a4e: mov rcx, rdx
    rcx = v16428;

    // 0x180627a55: mov r9, rdx
    r9 = v16428;

    // 0x180627b38: mov r9, rdx
    r9 = v16788;

    // 0x180627b3b: xor r9, rsi
    r9 = v16790;

    // 0x180627b42: mov rcx, r9
    rcx = v16801;

    // 0x180627b49: mov r8, r9
    r8 = v16801;

    // 0x180627b50: shr r8, cl
    r8 = v16816;

    // 0x180627b64: mov r11, rdx
    r11 = v16788;

    // 0x180627b67: xor r11, r9
    r11 = v16841;

    // 0x180627b6e: mov rcx, r11
    rcx = v16852;

    // 0x180627b75: mov rsi, r11
    rsi = v16852;

    // 0x180627b93: mov r14, rdx
    r14 = v16788;

    // 0x180627b96: xor r14, r11
    r14 = v16899;

    // 0x180627b9d: mov rcx, r14
    rcx = v16910;

    // 0x180627ba4: mov r9, r14
    r9 = v16910;

    // 0x180627bd6: xor rdx, r8
    rdx = v16977;

    // 0x180627bdd: mov rcx, rdx
    rcx = v16986;

    // 0x180627be4: mov r11, rdx
    r11 = v16986;

    // 0x180627beb: shr r11, cl
    r11 = v17001;

    // 0x180627c20: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6490;

    // 0x180627cbd: mov rsi, rdx
    rsi = v17328;

    // 0x180627cc0: xor rsi, rax
    rsi = v17330;

    // 0x180627cc7: mov rcx, rsi
    rcx = v17341;

    // 0x180627cce: mov rdi, rsi
    rdi = v17341;

    // 0x180627cd5: shr rdi, cl
    rdi = v17356;

    // 0x180627ce9: mov r8, rdx
    r8 = v17328;

    // 0x180627cec: xor r8, rax
    r8 = v17381;

    // 0x180627cf3: mov rcx, r8
    rcx = v17392;

    // 0x180627cfa: mov rsi, r8
    rsi = v17392;

    // 0x180627d18: mov r10, rdx
    r10 = v17328;

    // 0x180627d1b: xor r10, r9
    r10 = v17439;

    // 0x180627d22: mov rcx, r10
    rcx = v17450;

    // 0x180627d29: mov r8, r10
    r8 = v17450;

    // 0x180627d54: xor rdx, r9
    rdx = v17506;

    // 0x180627d5b: mov rcx, rdx
    rcx = v17515;

    // 0x180627d62: mov r10, rdx
    r10 = v17515;

    // 0x180627d90: mov r8, qword ptr [rbp - 0x78]
    r8 = v10008;

    // 0x180627d9a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10037;

    // 0x180627da3: mov r9, rdx
    r9 = v17601;

    // 0x180627da6: mov r14, qword ptr [rbp - 0x48]
    r14 = v10089;

    // 0x180627db7: mov r10, r8
    r10 = v17622;

    // 0x180627dc4: mov r9, qword ptr [rbp - 0xd0]
    r9 = v10118;

    // 0x180627dd4: mov r11, r9
    r11 = v17652;

    // 0x180627e15: mov rcx, qword ptr [rbp - 0x90]
    rcx = v10237;

    // 0x180627e39: mov r8, rdx
    r8 = v17816;

    // 0x180627e3c: xor r8, r10
    r8 = v17818;

    // 0x180627e43: mov rcx, r8
    rcx = v17829;

    // 0x180627e4a: mov r9, r8
    r9 = v17829;

    // 0x180627e61: mov rbx, rdx
    rbx = v17816;

    // 0x180627e64: xor rbx, r11
    rbx = v17865;

    // 0x180627e6b: mov rcx, rbx
    rcx = v17876;

    // 0x180627e72: mov r8, rbx
    r8 = v17876;

    // 0x180627ea7: mov r10, rdx
    r10 = v17816;

    // 0x180627eaa: xor r10, r9
    r10 = v17943;

    // 0x180627eb1: mov rcx, r10
    rcx = v17954;

    // 0x180627eb8: mov r11, r10
    r11 = v17954;

    // 0x180627eeb: xor rdx, r9
    rdx = v18017;

    // 0x180627ef2: mov rcx, rdx
    rcx = v18026;

    // 0x180627ef9: mov r10, rdx
    r10 = v18026;

    // 0x180627f27: mov r15, rdx
    r15 = v18098;

    // 0x180627f2a: mov r12, qword ptr [rbp - 0x28]
    r12 = v10688;

    // 0x180627f2e: mov rdx, r12
    rdx = v18107;

    // 0x180627f3a: mov r11, r13
    r11 = v15995;

    // 0x180627f47: mov rcx, r12
    rcx = v18107;

    // 0x180627f55: mov r8, r13
    r8 = v15995;

    // 0x180627fb7: mov rdx, r12
    rdx = v18262;

    // 0x180627fd5: mov r8, rdx
    r8 = v18381;

    // 0x180627fd8: xor r8, r10
    r8 = v18383;

    // 0x180627fdf: mov rcx, r8
    rcx = v18394;

    // 0x180627fe6: mov r9, r8
    r9 = v18394;

    // 0x180627ff3: mov r11, rdx
    r11 = v18381;

    // 0x180628000: xor r11, rbx
    r11 = v18432;

    // 0x180628007: mov rcx, r11
    rcx = v18441;

    // 0x18062800e: mov r8, r11
    r8 = v18441;

    // 0x180628046: mov r10, rdx
    r10 = v18381;

    // 0x180628049: xor r10, r9
    r10 = v18508;

    // 0x180628050: mov rcx, r10
    rcx = v18519;

    // 0x180628057: mov r11, r10
    r11 = v18519;

    // 0x18062808a: xor rdx, r9
    rdx = v18576;

    // 0x180628091: mov rcx, rdx
    rcx = v18591;

    // 0x180628098: mov r10, rdx
    r10 = v18591;

    // 0x1806280b1: mov rdx, rcx
    rdx = v18640;

    // 0x1806280c7: or rsi, rdi
    rsi = v17546;

    // 0x1806280d3: mov r13, qword ptr [rbp - 0xa8]
    r13 = v15236;

    // 0x1806280dd: mov r11, qword ptr [rbp - 0x38]
    r11 = v14100;

    // 0x1806280f4: or rsi, rax
    rsi = v17481;

    // 0x180628100: mov rax, rcx
    rax = v18740;

    // 0x180628115: mov rcx, r9
    rcx = v18703;

    // 0x180628120: mov r8, rax
    r8 = v18760;

    // 0x18062812b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v12407;

    // 0x180628140: mov rdx, qword ptr [rbp - 0x80]
    rdx = v11374;

    // 0x180628144: or rdx, qword ptr [rbp - 0x98]
    rdx = v11220;

    // 0x180628157: mov rcx, r15
    rcx = v18105;

    // 0x18062815f: mov r9, rsi
    r9 = v18812;

    // 0x180628170: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v16500;

    // 0x18062817d: mov r15, rsi
    r15 = v18913;

    // 0x180628185: or rdx, qword ptr [rbp - 0x88]
    rdx = v11298;

    // 0x180628190: mov r10, rsi
    r10 = v18954;

    // 0x180628193: mov r14, rcx
    r14 = v18867;

    // 0x1806281a3: mov rsi, qword ptr [rbp - 0x170]
    rsi = v12988;

    // 0x1806281aa: or rsi, qword ptr [rbp - 0x178]
    rsi = v12950;

    // 0x1806281c2: mov rdi, r10
    rdi = v18956;

    // 0x1806281cc: mov r10, r9
    r10 = v18884;

    // 0x1806281d1: mov r11, qword ptr [rbp - 0x78]
    r11 = v18696;

    // 0x1806281e9: or rsi, qword ptr [rbp - 0xf0]
    rsi = v12874;

    // 0x180628207: mov r13, qword ptr [rbp - 0x10]
    r13 = v18703;

    // 0x180628216: mov rbx, rsi
    rbx = v19096;

    // 0x180628219: mov r9, qword ptr [rbp - 0x198]
    r9 = v9993;

    // 0x18062822c: mov r10, r8
    r10 = v18798;

    // 0x180628236: mov rdx, r11
    rdx = v19030;

    // 0x18062823c: mov r8, qword ptr [rbp - 0x108]
    r8 = v7636;

    // 0x180628263: mov r11, rbx
    r11 = v19153;

    // 0x180628270: mov rdi, qword ptr [rbp - 0x68]
    rdi = v18742;

    // 0x1806282b8: mov r8, rcx
    r8 = v19419;

    // 0x1806282c2: mov rbx, rdi
    rbx = v19285;

    // 0x1806282e2: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7064;

    // 0x1806282f4: mov r8, qword ptr [rbp - 0x160]
    r8 = v18814;

    // 0x1806282fe: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v18956;

    // 0x18062830c: mov rdi, qword ptr [rbp - 0x30]
    rdi = v18798;

    // 0x180628332: mov rcx, qword ptr [rbp - 0x90]
    rcx = v18672;

    // 0x18062833c: mov rax, qword ptr [rbp - 0x78]
    rax = v18696;

    // 0x180628355: mov r10, qword ptr [rbp - 0xf0]
    r10 = v19224;

    // 0x18062835f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v15908;

    // 0x180628377: mov rsi, rax
    rsi = v19609;

    // 0x180628380: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v11885;

    // 0x180628387: mov rax, qword ptr [rbp - 0x40]
    rax = v12407;

    // 0x180628394: mov r12, qword ptr [rbp - 0x10]
    r12 = v18703;

    // 0x1806283a4: mov rcx, qword ptr [rbp - 0x98]
    rcx = v19153;

    // 0x1806283b0: mov r10, qword ptr [rbp - 0x130]
    r10 = v13537;

    // 0x1806283b7: or r10, qword ptr [rbp - 0x138]
    r10 = v13499;

    // 0x1806283d4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v19419;

    // 0x1806283fe: mov rdx, rcx
    rdx = v19844;

    // 0x180628451: mov rbx, r12
    rbx = v19789;

    // 0x18062847a: or r10, qword ptr [rbp - 0xf8]
    r10 = v13423;

    // 0x180628499: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v12429;

    // 0x1806284b3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v14100;

    // 0x1806284c6: mov rax, qword ptr [rbp - 0x1c0]
    rax = v17055;

    // 0x1806284cd: or rax, qword ptr [rbp - 0x1c8]
    rax = v17017;

    // 0x1806284d4: mov rcx, qword ptr [rbp - 0x108]
    rcx = v7636;

    // 0x1806284db: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v16500;

    // 0x1806284f3: mov rdi, qword ptr [rbp - 0x140]
    rdi = v18958;

    // 0x1806284fa: mov r14, qword ptr [rbp - 0x90]
    r14 = v18672;

    // 0x180628509: mov rbx, qword ptr [rbp - 0x78]
    rbx = v18696;

    // 0x180628510: mov r8, qword ptr [rbp - 0x68]
    r8 = v18742;

    // 0x180628568: or rax, qword ptr [rbp - 0x1d0]
    rax = v16941;

    // 0x18062857a: mov rax, qword ptr [rbp - 0xc0]
    rax = v17082;

    // 0x18062859b: mov rax, qword ptr [rbp - 0x60]
    rax = v14654;

    // 0x18062859f: or rax, qword ptr [rbp - 0x1d8]
    rax = v14616;

    // 0x1806285c8: mov rdi, qword ptr [rbp - 0x80]
    rdi = v19419;

    // 0x1806285fc: mov r12, qword ptr [rbp - 0x10]
    r12 = v20213;

    // 0x18062863b: mov rax, qword ptr [rbp - 0x60]
    rax = v20575;

    // 0x18062863f: or rax, qword ptr [rbp - 0x1e0]
    rax = v14540;

    // 0x18062864a: mov r9, rdi
    r9 = v20843;

    // 0x18062864d: mov r11, qword ptr [rbp - 0xc0]
    r11 = v17082;

    // 0x180628666: mov rax, qword ptr [rbp - 0x100]
    rax = v10717;

    // 0x18062866d: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v18956;

    // 0x18062867f: mov rax, qword ptr [rbp - 0xd8]
    rax = v20231;

    // 0x18062868e: mov r8, rax
    r8 = v20911;

    // 0x180628691: mov rdx, qword ptr [rbp - 0x90]
    rdx = v18672;

    // 0x18062869e: mov rax, qword ptr [rbp - 0x40]
    rax = v12407;

    // 0x1806286a8: mov rax, qword ptr [rbp - 0x38]
    rax = v14100;

    // 0x1806286be: mov r8, qword ptr [rbp - 0x170]
    r8 = v19520;

    // 0x1806286cf: mov rax, qword ptr [rbp - 0xa8]
    rax = v15236;

    // 0x1806286d6: mov rdi, r9
    rdi = v20845;

    // 0x1806286e4: mov rdx, qword ptr [rbp - 0x78]
    rdx = v18696;

    // 0x1806286ed: mov rdx, qword ptr [rbp - 0x68]
    rdx = v18742;

    // 0x180628732: mov rdx, qword ptr [rbp - 0x80]
    rdx = v19419;

    // 0x18062875d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v20213;

    // 0x180628775: mov r10, r9
    r10 = v20845;

    // 0x180628785: mov rcx, qword ptr [rbp - 0x100]
    rcx = v10717;

    // 0x18062878e: mov rdx, rax
    rdx = v21375;

    // 0x1806287ff: mov rcx, qword ptr [rbp - 0x30]
    rcx = v18798;

    // 0x180628805: mov r15, qword ptr [rbp - 0xf8]
    r15 = v20169;

    // 0x18062880f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v19153;

    // 0x18062881f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v12407;

    // 0x180628834: mov rcx, qword ptr [rbp - 0x38]
    rcx = v14100;

    // 0x18062884c: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v11885;

    // 0x180628876: add rcx, qword ptr [rbp - 0x1e8]
    rcx = v21744;

    // 0x18062887d: imul rcx, qword ptr [rbp - 0x120]
    rcx = v21748;

    // 0x180628885: mov rax, qword ptr [rbp - 0x1f0]
    rax = v9286;

    // 0x18062888c: add rax, rcx
    rax = v21756;

    // 0x18062888f: mov r14, qword ptr [rbp - 0x1f8]
    r14 = v9271;

    // 0x180628899: imul r14, qword ptr [rbp - 0x128]
    r14 = t249;

    // 0x1806288a1: add r14, rax
    r14 = t250;

    // 0x1806288a4: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5715;

    // 0x1806288ab: mov r9, rdi
    r9 = v21792;

    // 0x1806288ae: mov r11, qword ptr [rbp - 0x268]
    r11 = v3186;

    // 0x1806288cd: mov rax, rdi
    rax = v21798;

    // 0x1806288d3: mov rbx, rax
    rbx = v21808;

    // 0x1806288da: mov rax, rdi
    rax = v21798;

    // 0x1806288dd: add rdx, rsi
    rdx = v21815;

    // 0x1806288e0: mov rcx, qword ptr [rbp - 0x270]
    rcx = v3199;

    // 0x1806288ef: add r10, rdx
    r10 = v21821;

    // 0x1806288f2: add rbx, r11
    rbx = v21796;

    // 0x180628913: mov rsi, rax
    rsi = v21871;

    // 0x180628916: add rdx, rdi
    rdx = v21865;

    // 0x18062891d: add r9, rdx
    r9 = v21878;

    // 0x180628920: sub rax, r11
    rax = v21871;

    // 0x180628927: mov rax, r9
    rax = v21890;

    // 0x18062892a: sbb rax, rcx
    rax = v21917;

    // 0x180628944: mov rax, qword ptr [rbp - 0x248]
    rax = v5494;

    // 0x18062894b: add rax, r8
    rax = t251;

    // 0x18062894e: add rax, 0x63e19
    rax = t252;

    // 0x180628958: mov r11, qword ptr [rbp - 0x258]
    r11 = v2673;

    // 0x180628962: mov rax, qword ptr [rbp - 0x188]
    rax = v5649;

    // 0x18062896d: mov rax, qword ptr [rbp - 0x118]
    rax = v8484;

    // 0x180628978: mov rax, qword ptr [rbp - 0x110]
    rax = v8503;

    // 0x180628983: mov rax, qword ptr [rbp - 0x230]
    rax = v8568;

    // 0x18062898e: mov rax, qword ptr [rbp - 0x228]
    rax = v8713;

    // 0x180628999: mov rax, qword ptr [rbp - 0x220]
    rax = v8750;

    // 0x1806289a7: mov rax, qword ptr [rbp - 0x218]
    rax = v8848;

    // 0x1806289b5: mov rax, qword ptr [rbp - 0x148]
    rax = v8883;

    // 0x1806289c3: mov rax, qword ptr [rbp - 0x210]
    rax = v8968;

    // 0x1806289d1: mov rax, qword ptr [rbp - 0x208]
    rax = v9217;

    // 0x1806289df: mov rax, qword ptr [rbp - 0x200]
    rax = v9236;

    // 0x180628a3f: mov rcx, qword ptr [rbp - 0x198]
    rcx = v9993;

    // 0x180628a6c: and r14, rax
    r14 = v22300;

    // 0x180628a91: and rax, r14
    rax = v22349;

    // 0x180628ab5: and r13, rax
    r13 = v22398;

    // 0x180628ab8: mov rax, qword ptr [rbp - 0xd0]
    rax = v18956;

    // 0x180628ac8: mov rax, r15
    rax = v21609;

    // 0x180628acb: mov r14, r15
    r14 = v21609;

    // 0x180628ad1: mov r15, r13
    r15 = v22424;

    // 0x180628ae5: mov rdx, r15
    rdx = v22445;

    // 0x180628aeb: sbb r14, -1
    r14 = v22453;

    // 0x180628af9: mov rax, qword ptr [rbp - 0x30]
    rax = v18798;

    // 0x180628b0a: mov rax, qword ptr [rbp - 0x98]
    rax = v19153;

    // 0x180628b1e: mov rax, qword ptr [rbp - 0x40]
    rax = v12407;

    // 0x180628b28: mov rax, qword ptr [rbp - 0x60]
    rax = v20845;

    // 0x180628b49: mov rcx, qword ptr [rbp - 0x38]
    rcx = v14100;

    // 0x180628b60: and rcx, rax
    rcx = v22641;

    // 0x180628b7a: and r13, rcx
    r13 = v22674;

    // 0x180628b7d: mov rax, qword ptr [rbp - 0xb8]
    rax = v11885;

    // 0x180628b90: mov rax, r12
    rax = v22463;

    // 0x180628bc8: mov rax, rdx
    rax = v22479;

    // 0x180628bd8: add rax, qword ptr [rbp - 0x28]
    rax = v22788;

    // 0x180628bdc: adc r13, qword ptr [rbp - 0xe0]
    r13 = v22805;

    // 0x180628be3: mov rcx, qword ptr [rbp - 0x150]
    rcx = v5838;

    // 0x180628bea: imul r13, rcx
    r13 = v22821;

    // 0x180628bee: imul rax, rcx
    rax = v22813;

    // 0x180628bf2: add rbx, rax
    rbx = v22835;

    // 0x180628bf5: adc r10, r13
    r10 = v22831;

    // 0x180628bfe: mov rax, qword ptr [rbp - 0x238]
    rax = v8482;

    // 0x180628c05: imul r9, rax
    r9 = t253;

    // 0x180628c09: imul rsi, rax
    rsi = t254;

    // 0x180628c0d: add rsi, rbx
    rsi = t255;

    // 0x180628c10: adc r9, r10
    r9 = t256;

    // 0x180628c2b: mov rcx, qword ptr [rbp - 0x278]
    rcx = v4003;

    // 0x180628c35: mov r9, qword ptr [rbp - 0x120]
    r9 = v5598;

    // 0x180628c3c: imul rax, r9
    rax = v22923;

    // 0x180628c5b: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v3028;

    // 0x180628c62: mov rcx, rdi
    rcx = v22965;

    // 0x180628c75: imul rdx, qword ptr [rbp - 0x1a8]
    rdx = v22979;

    // 0x180628cac: add rax, rsi
    rax = v23031;

    // 0x180628cc0: add rax, qword ptr [rbp - 0x260]
    rax = t257;

    // 0x180628cc7: imul rax, qword ptr [rbp - 0x1b0]
    rax = t258;

    // 0x180628ccf: mov rdx, qword ptr [rbp - 0x280]
    rdx = v3093;

    // 0x180628cd6: mov rsi, rdi
    rsi = v22965;

    // 0x180628ce9: add rcx, rax
    rcx = t259;

    // 0x180628cfd: mov rsi, qword ptr [rbp - 0x180]
    rsi = v8771;

    // 0x180628d04: imul rax, rsi
    rax = t260;

    // 0x180628d19: imul rcx, rsi
    rcx = t261;

    // 0x180628d1d: add r8, rcx
    r8 = t262;

    // 0x180628d20: imul r8, r9
    r8 = v23135;

    // 0x180628d24: sub rcx, r8
    rcx = t263;

    // 0x180628d27: mov rsi, rcx
    rsi = v23147;

    // 0x180628d34: add rcx, rsi
    rcx = t264;

    // 0x180628d37: imul rcx, qword ptr [rbp - 0x128]
    rcx = t265;

    // 0x180628d3f: add rax, rdx
    rax = t266;

    // 0x180628d42: add rax, r8
    rax = t267;

    // 0x180628d45: add rax, rcx
    rax = t268;

    // 0x180628d52: add rcx, rax
    rcx = t269;

    // 0x180628d55: add rcx, qword ptr [rbp - 0x10]
    rcx = t270;

    // 0x180628d59: mov r12, r11
    r12 = v21978;

    // 0x180628d63: pop rbp
    rbp = v2057;

    // 0x1803f073e: mov rsp, r12
    rsp = v23213;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v21991;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = t271;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v22030;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v22043;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v22056;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v22082;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v22095;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = t272;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v21784;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t273;

    // 0x18000b73c: mov r14, r8
    r14 = v23248;

    // 0x18000b73f: mov rsi, rdx
    rsi = v23258;

    // 0x18000b742: mov rdi, rcx
    rdi = v23256;

    // 0x18000b74f: mov rdx, r8
    rdx = v23248;

    // 0x18000b752: imul rdx, rax
    rdx = t274;

    // 0x18000b756: mov r15, rdx
    r15 = v23519;

    // 0x18000b759: shr r15, 0x20
    r15 = t275;

    // 0x18000b75d: mov rcx, rdx
    rcx = v23519;

    // 0x18000b760: shr rcx, 0x3c
    rcx = t276;

    // 0x18000b764: shr r15, cl
    r15 = t277;

    // 0x18000b767: movabs r12, 0x5f996f23cae766f4
    r12 = 0x5f996f23cae766f4;

    // 0x18000b771: xor r15, rdx
    r15 = t278;

    // 0x18000b774: imul r15, rax
    r15 = t279;

    // 0x18000b778: xor r15, r8
    r15 = t280;

    // 0x18000b785: imul rax, r15
    rax = t281;

    // 0x18000b793: xor r8, rax
    r8 = t282;

    // 0x18000b796: xor r13d, r13d
    r13 = 0x0;

    // 0x18000b799: lea rbx, [rsp + 0x40]
    rbx = 0x7fff001feec0;

    // 0x18000b79e: mov rcx, rbx
    rcx = v23590;

    // 0x18000b7a3: call 0x1802925d0
    rsp = 0x7fff001fee78;

    // 0x1802925d0: mov rax, rcx
    rax = v23592;

    // 0x1802925d3: mov r9, rcx
    r9 = v23592;

    // 0x1802925d6: lea r10, [rip - 0x2925dd]
    r10 = 0x180000000;

    // 0x1802925dd: movzx edx, dl
    rdx = 0x0;

    // 0x1802925e0: movabs r11, 0x101010101010101
    r11 = 0x101010101010101;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t283;
    *(uint8_t*)0x7fff001fee4e = t284;
    *(uint8_t*)0x7fff001fee4d = t285;
    *(uint8_t*)0x7fff001fee4c = t286;
    *(uint8_t*)0x7fff001fee4b = t287;
    *(uint8_t*)0x7fff001fee4a = t288;
    *(uint8_t*)0x7fff001fee49 = t289;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t290;
    *(uint8_t*)0x7fff001fee7e = t291;
    *(uint8_t*)0x7fff001fee7d = t292;
    *(uint8_t*)0x7fff001fee7c = t293;
    *(uint8_t*)0x7fff001fee7b = t294;
    *(uint8_t*)0x7fff001fee7a = t295;
    *(uint8_t*)0x7fff001fee79 = t296;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t297;
    *(uint8_t*)0x7fff001fee26 = t298;
    *(uint8_t*)0x7fff001fee25 = t299;
    *(uint8_t*)0x7fff001fee24 = t300;
    *(uint8_t*)0x7fff001fee23 = t301;
    *(uint8_t*)0x7fff001fee22 = t302;
    *(uint8_t*)0x7fff001fee21 = t303;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t304;
    *(uint8_t*)0x7fff001feebe = t305;
    *(uint8_t*)0x7fff001feebd = t306;
    *(uint8_t*)0x7fff001feebc = t307;
    *(uint8_t*)0x7fff001feebb = t308;
    *(uint8_t*)0x7fff001feeba = t309;
    *(uint8_t*)0x7fff001feeb9 = t310;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t311;
    *(uint8_t*)0x7fff001feec6 = t312;
    *(uint8_t*)0x7fff001feec5 = t313;
    *(uint8_t*)0x7fff001feec4 = t314;
    *(uint8_t*)0x7fff001feec3 = t315;
    *(uint8_t*)0x7fff001feec2 = t316;
    *(uint8_t*)0x7fff001feec1 = t317;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t318;
    *(uint8_t*)0x7fff001feee6 = t319;
    *(uint8_t*)0x7fff001feee5 = t320;
    *(uint8_t*)0x7fff001feee4 = t321;
    *(uint8_t*)0x7fff001feee3 = t322;
    *(uint8_t*)0x7fff001feee2 = t323;
    *(uint8_t*)0x7fff001feee1 = t324;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t325;
    *(uint8_t*)0x7fff001feefe = t326;
    *(uint8_t*)0x7fff001feefd = t327;
    *(uint8_t*)0x7fff001feefc = t328;
    *(uint8_t*)0x7fff001feefb = t329;
    *(uint8_t*)0x7fff001feefa = t330;
    *(uint8_t*)0x7fff001feef9 = t331;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t332;
    *(uint8_t*)0x7fff001fef0e = t333;
    *(uint8_t*)0x7fff001fef0d = t334;
    *(uint8_t*)0x7fff001fef0c = t335;
    *(uint8_t*)0x7fff001fef0b = t336;
    *(uint8_t*)0x7fff001fef0a = t337;
    *(uint8_t*)0x7fff001fef09 = t338;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t339;
    *(uint8_t*)0x7fff001fef36 = t340;
    *(uint8_t*)0x7fff001fef35 = t341;
    *(uint8_t*)0x7fff001fef34 = t342;
    *(uint8_t*)0x7fff001fef33 = t343;
    *(uint8_t*)0x7fff001fef32 = t344;
    *(uint8_t*)0x7fff001fef31 = t345;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t346;
    *(uint8_t*)0x7fff001fef66 = t347;
    *(uint8_t*)0x7fff001fef65 = t348;
    *(uint8_t*)0x7fff001fef64 = t349;
    *(uint8_t*)0x7fff001fef63 = t350;
    *(uint8_t*)0x7fff001fef62 = t351;
    *(uint8_t*)0x7fff001fef61 = t352;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t353;
    *(uint8_t*)0x7fff001fef7e = t354;
    *(uint8_t*)0x7fff001fef7d = t355;
    *(uint8_t*)0x7fff001fef7c = t356;
    *(uint8_t*)0x7fff001fef7b = t357;
    *(uint8_t*)0x7fff001fef7a = t358;
    *(uint8_t*)0x7fff001fef79 = t359;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t360;
    *(uint8_t*)0x7fff001fefbe = t361;
    *(uint8_t*)0x7fff001fefbd = t362;
    *(uint8_t*)0x7fff001fefbc = t363;
    *(uint8_t*)0x7fff001fefbb = t364;
    *(uint8_t*)0x7fff001fefba = t365;
    *(uint8_t*)0x7fff001fefb9 = t366;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e14e6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18014208f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18014209d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1801420b2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1806251a5: push rbp
    *(uint8_t*)0x7fff001fee37 = t360;
    *(uint8_t*)0x7fff001fee36 = t361;
    *(uint8_t*)0x7fff001fee35 = t362;
    *(uint8_t*)0x7fff001fee34 = t363;
    *(uint8_t*)0x7fff001fee33 = t364;
    *(uint8_t*)0x7fff001fee32 = t365;
    *(uint8_t*)0x7fff001fee31 = t366;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806251c4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xc7cea36c13b66db4;

    // 0x1806251ca: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v2824;

    // 0x1806251dd: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xed94245a2a7ce9e;

    // 0x1806251f3: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x4d0a2ee1f1d4a1bf;

    // 0x180625206: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x4d0a2ee1f1d4a1c0;

    // 0x18062520f: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x1;

    // 0x180625227: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xc7cea36c13b66db3;

    // 0x1806252af: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = 0xfa;
    *(uint8_t*)0x7fff001fec7e = 0xc7;
    *(uint8_t*)0x7fff001fec7d = 0xe8;
    *(uint8_t*)0x7fff001fec7c = 0x43;
    *(uint8_t*)0x7fff001fec7b = 0x52;
    *(uint8_t*)0x7fff001fec7a = 0x14;
    *(uint8_t*)0x7fff001fec79 = 0xd6;
    *(uint64_t*)0x7fff001fec78 = v3028;

    // 0x1806252bb: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t367;
    *(uint8_t*)0x7fff001fecae = t368;
    *(uint8_t*)0x7fff001fecad = t369;
    *(uint8_t*)0x7fff001fecac = t370;
    *(uint8_t*)0x7fff001fecab = t371;
    *(uint8_t*)0x7fff001fecaa = t372;
    *(uint8_t*)0x7fff001feca9 = t373;
    *(uint64_t*)0x7fff001feca8 = v3041;

    // 0x1806252c7: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3054;

    // 0x1806252d0: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v3067;

    // 0x1806252dc: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t374;
    *(uint8_t*)0x7fff001fedae = t375;
    *(uint8_t*)0x7fff001fedad = t376;
    *(uint8_t*)0x7fff001fedac = t377;
    *(uint8_t*)0x7fff001fedab = t378;
    *(uint8_t*)0x7fff001fedaa = t379;
    *(uint8_t*)0x7fff001feda9 = t380;
    *(uint64_t*)0x7fff001feda8 = v3080;

    // 0x1806252e8: mov qword ptr [rbp - 0x280], rsi
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x1;
    *(uint8_t*)0x7fff001febb3 = 0x7f;
    *(uint8_t*)0x7fff001febb2 = 0xff;
    *(uint8_t*)0x7fff001febb1 = 0xb6;
    *(uint64_t*)0x7fff001febb0 = v3093;

    // 0x1806252f4: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t381;
    *(uint8_t*)0x7fff001fee06 = t382;
    *(uint8_t*)0x7fff001fee05 = t383;
    *(uint8_t*)0x7fff001fee04 = t384;
    *(uint8_t*)0x7fff001fee03 = t385;
    *(uint8_t*)0x7fff001fee02 = t386;
    *(uint8_t*)0x7fff001fee01 = t387;
    *(uint64_t*)0x7fff001fee00 = v3106;

    // 0x180625300: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t388;
    *(uint8_t*)0x7fff001feda6 = t389;
    *(uint8_t*)0x7fff001feda5 = t390;
    *(uint8_t*)0x7fff001feda4 = t391;
    *(uint8_t*)0x7fff001feda3 = t392;
    *(uint8_t*)0x7fff001feda2 = t393;
    *(uint8_t*)0x7fff001feda1 = t394;
    *(uint64_t*)0x7fff001feda0 = v3119;

    // 0x18062530f: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t395;
    *(uint8_t*)0x7fff001fecee = t396;
    *(uint8_t*)0x7fff001feced = t397;
    *(uint8_t*)0x7fff001fecec = t398;
    *(uint8_t*)0x7fff001feceb = t399;
    *(uint8_t*)0x7fff001fecea = t400;
    *(uint8_t*)0x7fff001fece9 = t401;
    *(uint64_t*)0x7fff001fece8 = v3132;

    // 0x180625326: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v3147;

    // 0x180625335: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v3160;

    // 0x180625344: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3173;

    // 0x180625353: mov qword ptr [rbp - 0x268], rsi
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v3186;

    // 0x180625362: mov qword ptr [rbp - 0x270], rsi
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v3199;

    // 0x180625371: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v3212;

    // 0x180625382: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001feba7 = 0xd8;
    *(uint8_t*)0x7fff001feba6 = 0x3f;
    *(uint8_t*)0x7fff001feba5 = 0xa7;
    *(uint8_t*)0x7fff001feba4 = 0xfd;
    *(uint8_t*)0x7fff001feba3 = 0x30;
    *(uint8_t*)0x7fff001feba2 = 0xd0;
    *(uint8_t*)0x7fff001feba1 = 0xda;
    *(uint64_t*)0x7fff001feba0 = v3020;

    // 0x180625404: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t402;
    *(uint8_t*)0x7fff001fee26 = t403;
    *(uint8_t*)0x7fff001fee25 = t404;
    *(uint8_t*)0x7fff001fee24 = t405;
    *(uint8_t*)0x7fff001fee23 = t406;
    *(uint8_t*)0x7fff001fee22 = t407;
    *(uint8_t*)0x7fff001fee21 = t408;
    *(uint64_t*)0x7fff001fee20 = v3145;

    // 0x18062544a: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0xe5;
    *(uint8_t*)0x7fff001fecde = 0x96;
    *(uint8_t*)0x7fff001fecdd = 0xea;
    *(uint8_t*)0x7fff001fecdc = 0xa4;
    *(uint8_t*)0x7fff001fecdb = 0x34;
    *(uint8_t*)0x7fff001fecda = 0x74;
    *(uint8_t*)0x7fff001fecd9 = 0x2;
    *(uint64_t*)0x7fff001fecd8 = v2932;

    // 0x180625471: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v2905;

    // 0x180625478: mov qword ptr [rbp - 0x120], rbx
    *(uint64_t*)0x7fff001fed10 = v3537;

    // 0x1806254a6: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v3595;

    // 0x1806254f4: mov qword ptr [rbp - 0x258], r12
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x7f;
    *(uint8_t*)0x7fff001febdc = 0xff;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x1f;
    *(uint8_t*)0x7fff001febd9 = 0xee;
    *(uint64_t*)0x7fff001febd8 = v2673;

    // 0x1806255df: cmp r12, rcx
    *(bytes<0>*)<sym> = t409;

    // 0x1806255f0: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3973;

    // 0x180625602: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v3988;

    // 0x180625617: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0xd8;
    *(uint8_t*)0x7fff001febbe = 0x3f;
    *(uint8_t*)0x7fff001febbd = 0xa7;
    *(uint8_t*)0x7fff001febbc = 0xfd;
    *(uint8_t*)0x7fff001febbb = 0x30;
    *(uint8_t*)0x7fff001febba = 0xd0;
    *(uint8_t*)0x7fff001febb9 = 0xda;
    *(uint64_t*)0x7fff001febb8 = v4003;

    // 0x18062565a: and r14d, ebx
    *(bytes<0>*)<sym> = t410;

    // 0x1806256a7: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v4146;

    // 0x1806256cf: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t411;
    *(uint8_t*)0x7fff001fed26 = t412;
    *(uint8_t*)0x7fff001fed25 = t413;
    *(uint8_t*)0x7fff001fed24 = t414;
    *(uint8_t*)0x7fff001fed23 = t415;
    *(uint8_t*)0x7fff001fed22 = t416;
    *(uint8_t*)0x7fff001fed21 = t417;
    *(uint64_t*)0x7fff001fed20 = v4187;

    // 0x180625725: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t418;
    *(uint8_t*)0x7fff001fed2e = t419;
    *(uint8_t*)0x7fff001fed2d = t420;
    *(uint8_t*)0x7fff001fed2c = t421;
    *(uint8_t*)0x7fff001fed2b = t422;
    *(uint8_t*)0x7fff001fed2a = t423;
    *(uint8_t*)0x7fff001fed29 = t424;
    *(uint64_t*)0x7fff001fed28 = v4275;

    // 0x180625770: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t425;
    *(uint8_t*)0x7fff001fedde = t426;
    *(uint8_t*)0x7fff001feddd = t427;
    *(uint8_t*)0x7fff001feddc = t428;
    *(uint8_t*)0x7fff001feddb = t429;
    *(uint8_t*)0x7fff001fedda = t430;
    *(uint8_t*)0x7fff001fedd9 = t431;
    *(uint64_t*)0x7fff001fedd8 = v4359;

    // 0x1806257b6: mov qword ptr [rbp - 0x260], r9
    *(uint8_t*)0x7fff001febd7 = t432;
    *(uint8_t*)0x7fff001febd6 = t433;
    *(uint8_t*)0x7fff001febd5 = t434;
    *(uint8_t*)0x7fff001febd4 = t435;
    *(uint8_t*)0x7fff001febd3 = t436;
    *(uint8_t*)0x7fff001febd2 = t437;
    *(uint8_t*)0x7fff001febd1 = t438;
    *(uint64_t*)0x7fff001febd0 = v4436;

    // 0x1806257d3: mov eax, r10d
    *(bytes<0>*)<sym> = t439;

    // 0x1806257dc: movzx eax, al
    *(bytes<0>*)<sym> = t440;
    *(bytes<0>*)<sym> = t441;

    // 0x1806257df: and eax, ebx
    *(bytes<0>*)<sym> = t442;

    // 0x1806257e1: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t443;
    *(uint8_t*)0x7fff001fec86 = t444;
    *(uint8_t*)0x7fff001fec85 = t445;
    *(uint8_t*)0x7fff001fec84 = t446;
    *(uint8_t*)0x7fff001fec83 = t447;
    *(uint8_t*)0x7fff001fec82 = t448;
    *(uint8_t*)0x7fff001fec81 = t449;
    *(uint64_t*)0x7fff001fec80 = v4504;

    // 0x180625869: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4661;

    // 0x180625883: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xebb6fba5504f7c74;

    // 0x18062588c: mov qword ptr [rbp - 0x150], rdx
    *(uint64_t*)0x7fff001fece0 = v4702;

    // 0x1806258cf: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x445e2db92c7cd47b;

    // 0x1806258e7: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4719;

    // 0x180625922: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x51b91b535e3410d3;

    // 0x18062592b: mov dword ptr [rbp - 0x100], edx
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x180625960: mov qword ptr [rbp - 0x250], rdi
    *(uint8_t*)0x7fff001febe7 = 0x4c;
    *(uint8_t*)0x7fff001febe6 = 0x92;
    *(uint8_t*)0x7fff001febe5 = 0xf;
    *(uint8_t*)0x7fff001febe4 = 0xce;
    *(uint8_t*)0x7fff001febe3 = 0x5b;
    *(uint8_t*)0x7fff001febe2 = 0x56;
    *(uint8_t*)0x7fff001febe1 = 0xcd;
    *(uint64_t*)0x7fff001febe0 = v4957;

    // 0x1806259e2: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v5109;

    // 0x180625a0e: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v5162;

    // 0x180625a26: cmp r8, rcx
    *(bytes<0>*)<sym> = t450;

    // 0x180625a66: cmp rbx, rcx
    *(bytes<0>*)<sym> = t451;

    // 0x180625aad: cmp rbx, rcx
    *(bytes<0>*)<sym> = t452;

    // 0x180625b14: movzx eax, r14b
    *(bytes<0>*)<sym> = t453;
    *(bytes<0>*)<sym> = t454;

    // 0x180625b18: and eax, r15d
    *(bytes<0>*)<sym> = t455;

    // 0x180625b22: mov qword ptr [rbp - 0x248], r13
    *(uint8_t*)0x7fff001febef = t456;
    *(uint8_t*)0x7fff001febee = t457;
    *(uint8_t*)0x7fff001febed = t458;
    *(uint8_t*)0x7fff001febec = t459;
    *(uint8_t*)0x7fff001febeb = t460;
    *(uint8_t*)0x7fff001febea = t461;
    *(uint8_t*)0x7fff001febe9 = t462;
    *(uint64_t*)0x7fff001febe8 = v5494;

    // 0x180625b77: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t463;
    *(uint8_t*)0x7fff001fed0e = t464;
    *(uint8_t*)0x7fff001fed0d = t465;
    *(uint8_t*)0x7fff001fed0c = t466;
    *(uint8_t*)0x7fff001fed0b = t467;
    *(uint8_t*)0x7fff001fed0a = t468;
    *(uint8_t*)0x7fff001fed09 = t469;
    *(uint64_t*)0x7fff001fed08 = v5564;

    // 0x180625b90: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5598;

    // 0x180625b97: movzx ecx, dl
    *(bytes<0>*)<sym> = t470;
    *(bytes<0>*)<sym> = t471;

    // 0x180625ba0: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t472;
    *(uint8_t*)0x7fff001fedde = t473;
    *(uint8_t*)0x7fff001feddd = t474;
    *(uint8_t*)0x7fff001feddc = t475;
    *(uint8_t*)0x7fff001feddb = t476;
    *(uint8_t*)0x7fff001fedda = t477;
    *(uint8_t*)0x7fff001fedd9 = t478;
    *(uint64_t*)0x7fff001fedd8 = v5627;

    // 0x180625bab: mov qword ptr [rbp - 0x188], r10
    *(uint8_t*)0x7fff001fecaf = t479;
    *(uint8_t*)0x7fff001fecae = t480;
    *(uint8_t*)0x7fff001fecad = t481;
    *(uint8_t*)0x7fff001fecac = t482;
    *(uint8_t*)0x7fff001fecab = t483;
    *(uint8_t*)0x7fff001fecaa = t484;
    *(uint8_t*)0x7fff001feca9 = t485;
    *(uint64_t*)0x7fff001feca8 = v5649;

    // 0x180625bc0: movzx eax, al
    *(bytes<0>*)<sym> = t486;
    *(bytes<0>*)<sym> = t487;

    // 0x180625bca: and eax, edx
    *(bytes<0>*)<sym> = t488;

    // 0x180625bce: or edx, eax
    *(bytes<0>*)<sym> = t489;

    // 0x180625bd6: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t490;
    *(uint8_t*)0x7fff001fed56 = t491;
    *(uint8_t*)0x7fff001fed55 = t492;
    *(uint8_t*)0x7fff001fed54 = t493;
    *(uint8_t*)0x7fff001fed53 = t494;
    *(uint8_t*)0x7fff001fed52 = t495;
    *(uint8_t*)0x7fff001fed51 = t496;
    *(uint64_t*)0x7fff001fed50 = v5715;

    // 0x180625c42: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5838;

    // 0x180625c67: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v5866;

    // 0x180625c78: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v5894;

    // 0x180625c82: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5913;

    // 0x180625c89: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v5932;

    // 0x180625cbc: cmp dl, r10b
    *(bytes<0>*)<sym> = 0x6;

    // 0x180625cc3: test r11b, 7
    *(bytes<0>*)<sym> = 0x2;

    // 0x180625cce: mov r11d, r14d
    *(bytes<0>*)<sym> = t497;

    // 0x180625cf1: cmp sil, dl
    *(bytes<0>*)<sym> = 0x3;

    // 0x180625cf7: test r11b, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x180625d05: test cl, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x180625d8c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180625dce: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180625e14: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180625e1a: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v6490;

    // 0x180625e4a: cmp cl, r11b
    *(bytes<0>*)<sym> = 0x6;

    // 0x180625e51: test cl, cl
    *(bytes<0>*)<sym> = 0x6;

    // 0x180625e82: cmp dl, sil
    *(bytes<0>*)<sym> = 0x4;

    // 0x180625e89: test bl, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x180625e95: test dl, dl
    *(bytes<0>*)<sym> = 0x4;

    // 0x180625fa3: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v7064;

    // 0x180625fde: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180625fe4: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626010: cmp r10b, dil
    *(bytes<0>*)<sym> = 0x2;

    // 0x180626017: test sil, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x180626025: test dl, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x180626135: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7636;

    // 0x18062616c: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626175: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806261a3: cmp cl, sil
    *(bytes<0>*)<sym> = 0x2;

    // 0x1806261aa: test bl, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x1806261b6: test cl, cl
    *(bytes<0>*)<sym> = 0x2;

    // 0x18062623d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18062627f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806262c5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806262cb: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v8227;

    // 0x1806262e5: mov qword ptr [rbp - 0x240], r9
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0xff;
    *(uint8_t*)0x7fff001febf2 = 0xff;
    *(uint8_t*)0x7fff001febf1 = 0xff;
    *(uint64_t*)0x7fff001febf0 = v8265;

    // 0x180626373: movzx esi, dl
    *(bytes<0>*)<sym> = t498;
    *(bytes<0>*)<sym> = t499;

    // 0x180626379: or esi, edx
    *(bytes<0>*)<sym> = t500;

    // 0x18062637b: and esi, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t501;

    // 0x1806263a0: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t502;
    *(uint8_t*)0x7fff001fed1e = t503;
    *(uint8_t*)0x7fff001fed1d = t504;
    *(uint8_t*)0x7fff001fed1c = t505;
    *(uint8_t*)0x7fff001fed1b = t506;
    *(uint8_t*)0x7fff001fed1a = t507;
    *(uint8_t*)0x7fff001fed19 = t508;
    *(uint64_t*)0x7fff001fed18 = v8484;

    // 0x1806263aa: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t509;
    *(uint8_t*)0x7fff001fed26 = t510;
    *(uint8_t*)0x7fff001fed25 = t511;
    *(uint8_t*)0x7fff001fed24 = t512;
    *(uint8_t*)0x7fff001fed23 = t513;
    *(uint8_t*)0x7fff001fed22 = t514;
    *(uint8_t*)0x7fff001fed21 = t515;
    *(uint64_t*)0x7fff001fed20 = v8503;

    // 0x1806263ed: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = t516;
    *(uint8_t*)0x7fff001fec06 = t517;
    *(uint8_t*)0x7fff001fec05 = t518;
    *(uint8_t*)0x7fff001fec04 = t519;
    *(uint8_t*)0x7fff001fec03 = t520;
    *(uint8_t*)0x7fff001fec02 = t521;
    *(uint8_t*)0x7fff001fec01 = t522;
    *(uint64_t*)0x7fff001fec00 = v8568;

    // 0x180626482: mov qword ptr [rbp - 0x228], r8
    *(uint8_t*)0x7fff001fec0f = t523;
    *(uint8_t*)0x7fff001fec0e = t524;
    *(uint8_t*)0x7fff001fec0d = t525;
    *(uint8_t*)0x7fff001fec0c = t526;
    *(uint8_t*)0x7fff001fec0b = t527;
    *(uint8_t*)0x7fff001fec0a = t528;
    *(uint8_t*)0x7fff001fec09 = t529;
    *(uint64_t*)0x7fff001fec08 = v8713;

    // 0x1806264a4: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = t530;
    *(uint8_t*)0x7fff001fec16 = t531;
    *(uint8_t*)0x7fff001fec15 = t532;
    *(uint8_t*)0x7fff001fec14 = t533;
    *(uint8_t*)0x7fff001fec13 = t534;
    *(uint8_t*)0x7fff001fec12 = t535;
    *(uint8_t*)0x7fff001fec11 = t536;
    *(uint64_t*)0x7fff001fec10 = v8750;

    // 0x180626502: mov qword ptr [rbp - 0x218], rdx
    *(uint8_t*)0x7fff001fec1f = t537;
    *(uint8_t*)0x7fff001fec1e = t538;
    *(uint8_t*)0x7fff001fec1d = t539;
    *(uint8_t*)0x7fff001fec1c = t540;
    *(uint8_t*)0x7fff001fec1b = t541;
    *(uint8_t*)0x7fff001fec1a = t542;
    *(uint8_t*)0x7fff001fec19 = t543;
    *(uint64_t*)0x7fff001fec18 = v8848;

    // 0x18062651b: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t544;
    *(uint8_t*)0x7fff001fecee = t545;
    *(uint8_t*)0x7fff001feced = t546;
    *(uint8_t*)0x7fff001fecec = t547;
    *(uint8_t*)0x7fff001feceb = t548;
    *(uint8_t*)0x7fff001fecea = t549;
    *(uint8_t*)0x7fff001fece9 = t550;
    *(uint64_t*)0x7fff001fece8 = v8883;

    // 0x180626538: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = t551;
    *(uint8_t*)0x7fff001fecb6 = t552;
    *(uint8_t*)0x7fff001fecb5 = t553;
    *(uint8_t*)0x7fff001fecb4 = t554;
    *(uint8_t*)0x7fff001fecb3 = t555;
    *(uint8_t*)0x7fff001fecb2 = t556;
    *(uint8_t*)0x7fff001fecb1 = t557;
    *(uint64_t*)0x7fff001fecb0 = v8771;

    // 0x180626553: mov qword ptr [rbp - 0x210], r9
    *(uint8_t*)0x7fff001fec27 = t558;
    *(uint8_t*)0x7fff001fec26 = t559;
    *(uint8_t*)0x7fff001fec25 = t560;
    *(uint8_t*)0x7fff001fec24 = t561;
    *(uint8_t*)0x7fff001fec23 = t562;
    *(uint8_t*)0x7fff001fec22 = t563;
    *(uint8_t*)0x7fff001fec21 = t564;
    *(uint64_t*)0x7fff001fec20 = v8968;

    // 0x180626634: mov qword ptr [rbp - 0x238], r14
    *(uint8_t*)0x7fff001febff = t565;
    *(uint8_t*)0x7fff001febfe = t566;
    *(uint8_t*)0x7fff001febfd = t567;
    *(uint8_t*)0x7fff001febfc = t568;
    *(uint8_t*)0x7fff001febfb = t569;
    *(uint8_t*)0x7fff001febfa = t570;
    *(uint8_t*)0x7fff001febf9 = t571;
    *(uint64_t*)0x7fff001febf8 = v8482;

    // 0x180626646: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = t572;
    *(uint8_t*)0x7fff001fec2e = t573;
    *(uint8_t*)0x7fff001fec2d = t574;
    *(uint8_t*)0x7fff001fec2c = t575;
    *(uint8_t*)0x7fff001fec2b = t576;
    *(uint8_t*)0x7fff001fec2a = t577;
    *(uint8_t*)0x7fff001fec29 = t578;
    *(uint64_t*)0x7fff001fec28 = v9217;

    // 0x180626650: mov qword ptr [rbp - 0x200], r12
    *(uint8_t*)0x7fff001fec37 = t579;
    *(uint8_t*)0x7fff001fec36 = t580;
    *(uint8_t*)0x7fff001fec35 = t581;
    *(uint8_t*)0x7fff001fec34 = t582;
    *(uint8_t*)0x7fff001fec33 = t583;
    *(uint8_t*)0x7fff001fec32 = t584;
    *(uint8_t*)0x7fff001fec31 = t585;
    *(uint64_t*)0x7fff001fec30 = v9236;

    // 0x180626681: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v9271;

    // 0x18062668b: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v9286;

    // 0x180626695: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v9305;

    // 0x1806266b1: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1806266ca: mov dword ptr [rbp - 0xa0], eax
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1806266ea: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v9413;

    // 0x1806266ff: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v9442;

    // 0x180626710: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626716: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626735: mov dword ptr [rbp - 0x40], edx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x180626745: mov dword ptr [rbp - 0xb0], r9d
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x18062675a: cmp cl, dil
    *(bytes<0>*)<sym> = 0x2;

    // 0x180626761: test sil, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x18062676f: test cl, cl
    *(bytes<0>*)<sym> = 0x2;

    // 0x18062687b: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v9993;

    // 0x180626889: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v10008;

    // 0x18062689b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10037;

    // 0x1806268b4: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10089;

    // 0x1806268c6: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v10118;

    // 0x1806268d8: cmp al, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x1806268df: test al, al
    *(bytes<0>*)<sym> = 0x1;

    // 0x180626905: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v10237;

    // 0x18062691a: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10266;

    // 0x180626928: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626932: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18062693e: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806269c5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806269cb: mov byte ptr [rbp - 0x20], bl
    *(uint8_t*)0x7fff001fee10 = 0x1;

    // 0x180626a07: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626a0e: mov byte ptr [rbp - 0x1f], r8b
    *(uint8_t*)0x7fff001fee11 = 0x1;

    // 0x180626a50: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626a56: mov byte ptr [rbp - 0x1e], dl
    *(uint8_t*)0x7fff001fee12 = 0x1;

    // 0x180626a71: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x9e;
    *(uint8_t*)0x7fff001fed32 = 0x7;
    *(uint8_t*)0x7fff001fed31 = 0x17;
    *(uint64_t*)0x7fff001fed30 = v10717;

    // 0x180626a7f: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v10737;

    // 0x180626a89: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v10688;

    // 0x180626aad: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v10699;

    // 0x180626abd: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0xd8;
    *(uint8_t*)0x7fff001fecce = 0x3f;
    *(uint8_t*)0x7fff001feccd = 0xa7;
    *(uint8_t*)0x7fff001feccc = 0xfd;
    *(uint8_t*)0x7fff001feccb = 0x30;
    *(uint8_t*)0x7fff001fecca = 0xd0;
    *(uint8_t*)0x7fff001fecc9 = 0xda;
    *(uint64_t*)0x7fff001fecc8 = v9346;

    // 0x180626ac4: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v9328;

    // 0x180626acc: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626ad6: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626b0a: cmp dl, bl
    *(bytes<0>*)<sym> = 0x5;

    // 0x180626b12: test al, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x180626b1c: test dl, dl
    *(bytes<0>*)<sym> = 0x5;

    // 0x180626ba4: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v11220;

    // 0x180626be7: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11298;

    // 0x180626c27: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v11374;

    // 0x180626c3e: cmp r15b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626c47: test r15b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626c6e: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626c76: cmp r14b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626c7e: test r14b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626d89: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v11885;

    // 0x180626da2: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626da9: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626dd4: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626de9: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626df2: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626f01: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12407;

    // 0x180626f12: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v12429;

    // 0x180626f46: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626f4d: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626f7b: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626f86: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180626f90: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627041: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v12874;

    // 0x180627081: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v12950;

    // 0x18062709f: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v12988;

    // 0x1806270cb: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806270d1: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806270fe: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627105: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627113: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806271c4: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v13423;

    // 0x180627204: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v13499;

    // 0x180627222: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v13537;

    // 0x180627259: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18062725f: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18062728c: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18062729e: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806272a4: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806273a9: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v14100;

    // 0x1806273dd: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806273e3: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627413: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627425: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18062742b: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806274d5: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v14540;

    // 0x180627515: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v14616;

    // 0x180627533: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v14654;

    // 0x180627576: test r8b, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x180627580: cmp dil, cl
    *(bytes<0>*)<sym> = 0x5;

    // 0x1806275ae: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x7;

    // 0x1806275b5: test r8b, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x1806275c3: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18062764d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627653: mov byte ptr [rbp - 0x1d], bl
    *(uint8_t*)0x7fff001fee13 = 0x1;

    // 0x18062768f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627696: mov byte ptr [rbp - 0x1c], r8b
    *(uint8_t*)0x7fff001fee14 = 0x1;

    // 0x1806276d5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806276db: mov byte ptr [rbp - 0x1b], al
    *(uint8_t*)0x7fff001fee15 = 0x1;

    // 0x1806276e0: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x9c;
    *(uint8_t*)0x7fff001fed8a = 0x8a;
    *(uint8_t*)0x7fff001fed89 = 0xa6;
    *(uint64_t*)0x7fff001fed88 = v15236;

    // 0x180627704: mov dword ptr [rbp - 0x140], eax
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x180627746: cmp sil, r8b
    *(bytes<0>*)<sym> = 0x2;

    // 0x18062774d: test r11b, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x180627775: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v15465;

    // 0x180627787: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v15494;

    // 0x180627795: test r9b, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x1806277a7: cmp dl, r15b
    *(bytes<0>*)<sym> = 0x3;

    // 0x1806277ad: test r11b, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x180627836: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18062783d: mov byte ptr [rbp - 0x1a], r14b
    *(uint8_t*)0x7fff001fee16 = 0x1;

    // 0x18062787a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627881: mov byte ptr [rbp - 0x19], r11b
    *(uint8_t*)0x7fff001fee17 = 0x1;

    // 0x1806278c1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806278c7: mov byte ptr [rbp - 0x18], cl
    *(uint8_t*)0x7fff001fee18 = 0x1;

    // 0x1806278cc: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x8f;
    *(uint8_t*)0x7fff001fed82 = 0x36;
    *(uint8_t*)0x7fff001fed81 = 0x92;
    *(uint64_t*)0x7fff001fed80 = v15908;

    // 0x18062790b: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627915: cmp r11b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627946: cmp r9b, r14b
    *(bytes<0>*)<sym> = 0x2;

    // 0x180627953: test r14b, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x180627961: test sil, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x1806279ee: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806279f5: mov byte ptr [rbp - 0x16], r14b
    *(uint8_t*)0x7fff001fee1a = 0x1;

    // 0x180627a32: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627a39: mov byte ptr [rbp - 0x17], r11b
    *(uint8_t*)0x7fff001fee19 = 0x1;

    // 0x180627a79: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627a7f: mov byte ptr [rbp - 0x15], cl
    *(uint8_t*)0x7fff001fee1b = 0x1;

    // 0x180627a84: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x83;
    *(uint8_t*)0x7fff001fed92 = 0xcc;
    *(uint8_t*)0x7fff001fed91 = 0xec;
    *(uint64_t*)0x7fff001fed90 = v16500;

    // 0x180627ab0: test dl, 7
    *(bytes<0>*)<sym> = 0x2;

    // 0x180627aba: cmp r11b, r9b
    *(bytes<0>*)<sym> = 0x6;

    // 0x180627aeb: cmp r8b, r14b
    *(bytes<0>*)<sym> = 0x3;

    // 0x180627af8: test r14b, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x180627b06: test r9b, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x180627bbb: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v16941;

    // 0x180627bfb: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v17017;

    // 0x180627c19: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v17055;

    // 0x180627c2d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x9e;
    *(uint8_t*)0x7fff001fed76 = 0x4a;
    *(uint8_t*)0x7fff001fed75 = 0xf4;
    *(uint8_t*)0x7fff001fed74 = 0x3c;
    *(uint8_t*)0x7fff001fed73 = 0xf4;
    *(uint8_t*)0x7fff001fed72 = 0x80;
    *(uint8_t*)0x7fff001fed71 = 0xf9;
    *(uint64_t*)0x7fff001fed70 = v17082;

    // 0x180627c4f: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627c56: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627c7d: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627c83: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627c8e: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627db4: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627dbd: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627deb: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627dfd: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627e03: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627e94: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627e9a: mov byte ptr [rbp - 0x12], bl
    *(uint8_t*)0x7fff001fee1e = 0x1;

    // 0x180627ed6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627edd: mov byte ptr [rbp - 0x14], r11b
    *(uint8_t*)0x7fff001fee1c = 0x1;

    // 0x180627f1c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180627f5f: cmp bl, dl
    *(bytes<0>*)<sym> = 0x7;

    // 0x180627f65: test r11b, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x180627f8f: cmp r9b, r14b
    *(bytes<0>*)<sym> = 0x4;

    // 0x180627f95: test r11b, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x180627fa3: test r8b, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x180628030: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180628075: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180628086: mov byte ptr [rbp - 0x13], r11b
    *(uint8_t*)0x7fff001fee1d = 0x1;

    // 0x1806280be: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806280c4: mov byte ptr [rbp - 0x11], cl
    *(uint8_t*)0x7fff001fee1f = 0x1;

    // 0x1806280cc: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x71;
    *(uint8_t*)0x7fff001feda2 = 0x34;
    *(uint8_t*)0x7fff001feda1 = 0x4e;
    *(uint64_t*)0x7fff001feda0 = v18672;

    // 0x1806280ee: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x9c;
    *(uint8_t*)0x7fff001fedba = 0x8a;
    *(uint8_t*)0x7fff001fedb9 = 0xa6;
    *(uint64_t*)0x7fff001fedb8 = v18696;

    // 0x1806280fc: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x9c;
    *(uint8_t*)0x7fff001fedca = 0x8a;
    *(uint8_t*)0x7fff001fedc9 = 0xa6;
    *(uint64_t*)0x7fff001fedc8 = v18742;

    // 0x18062810f: mov dword ptr [rbp - 0xe4], ecx
    *(uint8_t*)0x7fff001fed4f = 0x39;
    *(uint8_t*)0x7fff001fed4e = 0x15;
    *(uint8_t*)0x7fff001fed4d = 0x4c;
    *(uint32_t*)0x7fff001fed4c = 0x39154c02;

    // 0x180628118: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v18703;

    // 0x180628132: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v18814;

    // 0x18062816b: mov dword ptr [rbp - 4], ebx
    *(uint8_t*)0x7fff001fee2f = 0x9c;
    *(uint8_t*)0x7fff001fee2e = 0x8a;
    *(uint8_t*)0x7fff001fee2d = 0xa6;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint32_t*)0x7fff001fee2c = 0x9c8aa601;

    // 0x1806281b7: mov dword ptr [rbp - 0x88], r13d
    *(uint8_t*)0x7fff001fedab = 0x9c;
    *(uint8_t*)0x7fff001fedaa = 0x8a;
    *(uint8_t*)0x7fff001feda9 = 0xa6;
    *(uint32_t*)0x7fff001feda8 = 0x9c8aa601;

    // 0x1806281c5: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v18956;

    // 0x1806281fd: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x43;
    *(uint8_t*)0x7fff001fecf2 = 0xe0;
    *(uint8_t*)0x7fff001fecf1 = 0xa0;
    *(uint64_t*)0x7fff001fecf0 = v18958;

    // 0x18062822f: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v18798;

    // 0x18062824b: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0xc7;
    *(uint8_t*)0x7fff001fed42 = 0xad;
    *(uint8_t*)0x7fff001fed41 = 0x8c;
    *(uint64_t*)0x7fff001fed40 = v19224;

    // 0x180628266: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v19153;

    // 0x1806282ae: mov dword ptr [rbp - 0x28], r10d
    *(uint32_t*)0x7fff001fee08 = 0x9c8aa601;

    // 0x1806282bb: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0xc7;
    *(uint8_t*)0x7fff001fedb2 = 0xad;
    *(uint8_t*)0x7fff001fedb1 = 0x8c;
    *(uint64_t*)0x7fff001fedb0 = v19419;

    // 0x1806282ed: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v19520;

    // 0x180628369: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x8f;
    *(uint8_t*)0x7fff001fecba = 0x36;
    *(uint8_t*)0x7fff001fecb9 = 0x92;
    *(uint64_t*)0x7fff001fecb8 = v19673;

    // 0x180628390: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v19726;

    // 0x180628404: mov dword ptr [rbp - 0xc8], r11d
    *(uint8_t*)0x7fff001fed6b = 0xc7;
    *(uint8_t*)0x7fff001fed6a = 0xad;
    *(uint8_t*)0x7fff001fed69 = 0x8c;
    *(uint32_t*)0x7fff001fed68 = 0xc7ad8c01;

    // 0x18062843d: mov byte ptr [rbp - 0xe4], r14b
    *(uint8_t*)0x7fff001fed4c = 0x1;

    // 0x18062844a: mov dword ptr [rbp - 0x138], r9d
    *(uint8_t*)0x7fff001fecfb = 0x56;
    *(uint8_t*)0x7fff001fecfa = 0xe4;
    *(uint8_t*)0x7fff001fecf9 = 0x1e;
    *(uint32_t*)0x7fff001fecf8 = 0x56e41e01;

    // 0x180628490: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v20169;

    // 0x1806284a2: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v20213;

    // 0x1806284ac: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xb2;
    *(uint8_t*)0x7fff001fed5e = 0xa1;
    *(uint8_t*)0x7fff001fed5d = 0xe5;
    *(uint8_t*)0x7fff001fed5c = 0x27;
    *(uint8_t*)0x7fff001fed5b = 0x1a;
    *(uint8_t*)0x7fff001fed5a = 0xa8;
    *(uint8_t*)0x7fff001fed59 = 0x16;
    *(uint64_t*)0x7fff001fed58 = v20231;

    // 0x1806284c0: mov dword ptr [rbp - 0x160], edx
    *(uint8_t*)0x7fff001fecd3 = 0x1a;
    *(uint8_t*)0x7fff001fecd2 = 0xa8;
    *(uint8_t*)0x7fff001fecd1 = 0x16;
    *(uint32_t*)0x7fff001fecd0 = 0x1aa81609;

    // 0x1806285a6: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v20575;

    // 0x1806285be: mov dword ptr [rbp - 0x18c], r15d
    *(uint8_t*)0x7fff001feca7 = 0x43;
    *(uint8_t*)0x7fff001feca6 = 0xe0;
    *(uint8_t*)0x7fff001feca5 = 0xa0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint32_t*)0x7fff001feca4 = 0x43e0a001;

    // 0x180628778: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v20845;

    // 0x1806287a0: cmp cl, al
    *(bytes<0>*)<sym> = 0xff;

    // 0x1806287aa: cmp r8b, al
    *(bytes<0>*)<sym> = 0xff;

    // 0x1806287bf: cmp r12b, dil
    *(bytes<0>*)<sym> = 0xff;

    // 0x1806287c6: cmp bl, dil
    *(bytes<0>*)<sym> = 0xff;

    // 0x1806287de: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806287e9: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180628923: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v21898;

    // 0x18062892d: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v21919;

    // 0x180628954: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t586;
    *(uint8_t*)0x7fff001fee26 = t587;
    *(uint8_t*)0x7fff001fee25 = t588;
    *(uint8_t*)0x7fff001fee24 = t589;
    *(uint8_t*)0x7fff001fee23 = t590;
    *(uint8_t*)0x7fff001fee22 = t591;
    *(uint8_t*)0x7fff001fee21 = t592;
    *(uint64_t*)0x7fff001fee20 = v21959;

    // 0x18062895f: mov qword ptr [r11], rax
    *(uint8_t*)0x7fff001fee47 = t586;
    *(uint8_t*)0x7fff001fee46 = t587;
    *(uint8_t*)0x7fff001fee45 = t588;
    *(uint8_t*)0x7fff001fee44 = t589;
    *(uint8_t*)0x7fff001fee43 = t590;
    *(uint8_t*)0x7fff001fee42 = t591;
    *(uint8_t*)0x7fff001fee41 = t592;
    *(uint64_t*)0x7fff001fee40 = v21959;

    // 0x180628969: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t593;
    *(uint8_t*)0x7fff001fee4e = t594;
    *(uint8_t*)0x7fff001fee4d = t595;
    *(uint8_t*)0x7fff001fee4c = t596;
    *(uint8_t*)0x7fff001fee4b = t597;
    *(uint8_t*)0x7fff001fee4a = t598;
    *(uint8_t*)0x7fff001fee49 = t599;
    *(uint64_t*)0x7fff001fee48 = v21991;

    // 0x180628974: mov qword ptr [r11 + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = t600;
    *(uint8_t*)0x7fff001fee5e = t601;
    *(uint8_t*)0x7fff001fee5d = t602;
    *(uint8_t*)0x7fff001fee5c = t603;
    *(uint8_t*)0x7fff001fee5b = t604;
    *(uint8_t*)0x7fff001fee5a = t605;
    *(uint8_t*)0x7fff001fee59 = t606;
    *(uint64_t*)0x7fff001fee58 = v22004;

    // 0x18062897f: mov qword ptr [r11 + 0x20], rax
    *(uint8_t*)0x7fff001fee67 = t607;
    *(uint8_t*)0x7fff001fee66 = t608;
    *(uint8_t*)0x7fff001fee65 = t609;
    *(uint8_t*)0x7fff001fee64 = t610;
    *(uint8_t*)0x7fff001fee63 = t611;
    *(uint8_t*)0x7fff001fee62 = t612;
    *(uint8_t*)0x7fff001fee61 = t613;
    *(uint64_t*)0x7fff001fee60 = v22017;

    // 0x18062898a: mov qword ptr [r11 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t614;
    *(uint8_t*)0x7fff001fee7e = t615;
    *(uint8_t*)0x7fff001fee7d = t616;
    *(uint8_t*)0x7fff001fee7c = t617;
    *(uint8_t*)0x7fff001fee7b = t618;
    *(uint8_t*)0x7fff001fee7a = t619;
    *(uint8_t*)0x7fff001fee79 = t620;
    *(uint64_t*)0x7fff001fee78 = v22030;

    // 0x180628995: mov qword ptr [r11 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t621;
    *(uint8_t*)0x7fff001feebe = t622;
    *(uint8_t*)0x7fff001feebd = t623;
    *(uint8_t*)0x7fff001feebc = t624;
    *(uint8_t*)0x7fff001feebb = t625;
    *(uint8_t*)0x7fff001feeba = t626;
    *(uint8_t*)0x7fff001feeb9 = t627;
    *(uint64_t*)0x7fff001feeb8 = v22043;

    // 0x1806289a0: mov qword ptr [r11 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t628;
    *(uint8_t*)0x7fff001feec6 = t629;
    *(uint8_t*)0x7fff001feec5 = t630;
    *(uint8_t*)0x7fff001feec4 = t631;
    *(uint8_t*)0x7fff001feec3 = t632;
    *(uint8_t*)0x7fff001feec2 = t633;
    *(uint8_t*)0x7fff001feec1 = t634;
    *(uint64_t*)0x7fff001feec0 = v22056;

    // 0x1806289ae: mov qword ptr [r11 + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = t635;
    *(uint8_t*)0x7fff001fef06 = t636;
    *(uint8_t*)0x7fff001fef05 = t637;
    *(uint8_t*)0x7fff001fef04 = t638;
    *(uint8_t*)0x7fff001fef03 = t639;
    *(uint8_t*)0x7fff001fef02 = t640;
    *(uint8_t*)0x7fff001fef01 = t641;
    *(uint64_t*)0x7fff001fef00 = v22069;

    // 0x1806289bc: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t642;
    *(uint8_t*)0x7fff001fef36 = t643;
    *(uint8_t*)0x7fff001fef35 = t644;
    *(uint8_t*)0x7fff001fef34 = t645;
    *(uint8_t*)0x7fff001fef33 = t646;
    *(uint8_t*)0x7fff001fef32 = t647;
    *(uint8_t*)0x7fff001fef31 = t648;
    *(uint64_t*)0x7fff001fef30 = v22082;

    // 0x1806289ca: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t649;
    *(uint8_t*)0x7fff001fef66 = t650;
    *(uint8_t*)0x7fff001fef65 = t651;
    *(uint8_t*)0x7fff001fef64 = t652;
    *(uint8_t*)0x7fff001fef63 = t653;
    *(uint8_t*)0x7fff001fef62 = t654;
    *(uint8_t*)0x7fff001fef61 = t655;
    *(uint64_t*)0x7fff001fef60 = v22095;

    // 0x1806289d8: mov qword ptr [r11 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = t656;
    *(uint8_t*)0x7fff001fef86 = t657;
    *(uint8_t*)0x7fff001fef85 = t658;
    *(uint8_t*)0x7fff001fef84 = t659;
    *(uint8_t*)0x7fff001fef83 = t660;
    *(uint8_t*)0x7fff001fef82 = t661;
    *(uint8_t*)0x7fff001fef81 = t662;
    *(uint64_t*)0x7fff001fef80 = v22108;

    // 0x1806289e6: mov qword ptr [r11 + 0x148], rax
    *(uint8_t*)0x7fff001fef8f = t663;
    *(uint8_t*)0x7fff001fef8e = t664;
    *(uint8_t*)0x7fff001fef8d = t665;
    *(uint8_t*)0x7fff001fef8c = t666;
    *(uint8_t*)0x7fff001fef8b = t667;
    *(uint8_t*)0x7fff001fef8a = t668;
    *(uint8_t*)0x7fff001fef89 = t669;
    *(uint64_t*)0x7fff001fef88 = v22121;

    // 0x1806289ed: mov qword ptr [r11 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t670;
    *(uint8_t*)0x7fff001fefb6 = t671;
    *(uint8_t*)0x7fff001fefb5 = t672;
    *(uint8_t*)0x7fff001fefb4 = t673;
    *(uint8_t*)0x7fff001fefb3 = t674;
    *(uint8_t*)0x7fff001fefb2 = t675;
    *(uint8_t*)0x7fff001fefb1 = t676;
    *(uint64_t*)0x7fff001fefb0 = v21784;

    // 0x180628b8d: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180628b9f: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180628c13: mov qword ptr [r11 + 0x180], rsi
    *(uint8_t*)0x7fff001fefc7 = t677;
    *(uint8_t*)0x7fff001fefc6 = t678;
    *(uint8_t*)0x7fff001fefc5 = t679;
    *(uint8_t*)0x7fff001fefc4 = t680;
    *(uint8_t*)0x7fff001fefc3 = t681;
    *(uint8_t*)0x7fff001fefc2 = t682;
    *(uint8_t*)0x7fff001fefc1 = t683;
    *(uint64_t*)0x7fff001fefc0 = v22881;

    // 0x180628c1a: mov qword ptr [r11 + 0x188], r9
    *(uint8_t*)0x7fff001fefcf = t684;
    *(uint8_t*)0x7fff001fefce = t685;
    *(uint8_t*)0x7fff001fefcd = t686;
    *(uint8_t*)0x7fff001fefcc = t687;
    *(uint8_t*)0x7fff001fefcb = t688;
    *(uint8_t*)0x7fff001fefca = t689;
    *(uint8_t*)0x7fff001fefc9 = t690;
    *(uint64_t*)0x7fff001fefc8 = v22889;

    // 0x180628c43: mov qword ptr [r11 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v22937;

    // 0x180628caf: mov qword ptr [r11 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v23039;

    // 0x180628cec: mov qword ptr [r11 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t691;
    *(uint8_t*)0x7fff001fefee = t692;
    *(uint8_t*)0x7fff001fefed = t693;
    *(uint8_t*)0x7fff001fefec = t694;
    *(uint8_t*)0x7fff001fefeb = t695;
    *(uint8_t*)0x7fff001fefea = t696;
    *(uint8_t*)0x7fff001fefe9 = t697;
    *(uint64_t*)0x7fff001fefe8 = v23094;

    // 0x1803f0741: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x7;
    *(uint64_t*)0x7fff001fee38 = 0x1803f0746;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    *(bytes<0>*)<sym> = t698;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t699;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t700;

    // 0x1803f074e: call 0x18000b6fa
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x7;
    *(uint64_t*)0x7fff001feff8 = 0x1803f0753;

    // 0x18000b6fa: push r15
    *(uint8_t*)0x7fff001feff7 = t701;
    *(uint8_t*)0x7fff001feff6 = t702;
    *(uint8_t*)0x7fff001feff5 = t703;
    *(uint8_t*)0x7fff001feff4 = t704;
    *(uint8_t*)0x7fff001feff3 = t705;
    *(uint8_t*)0x7fff001feff2 = t706;
    *(uint8_t*)0x7fff001feff1 = t707;
    *(uint64_t*)0x7fff001feff0 = v23264;

    // 0x18000b6fc: push r14
    *(uint8_t*)0x7fff001fefef = t708;
    *(uint8_t*)0x7fff001fefee = t709;
    *(uint8_t*)0x7fff001fefed = t710;
    *(uint8_t*)0x7fff001fefec = t711;
    *(uint8_t*)0x7fff001fefeb = t712;
    *(uint8_t*)0x7fff001fefea = t713;
    *(uint8_t*)0x7fff001fefe9 = t714;
    *(uint64_t*)0x7fff001fefe8 = v23268;

    // 0x18000b6fe: push r13
    *(uint8_t*)0x7fff001fefe7 = t715;
    *(uint8_t*)0x7fff001fefe6 = t716;
    *(uint8_t*)0x7fff001fefe5 = t717;
    *(uint8_t*)0x7fff001fefe4 = t718;
    *(uint8_t*)0x7fff001fefe3 = t719;
    *(uint8_t*)0x7fff001fefe2 = t720;
    *(uint8_t*)0x7fff001fefe1 = t721;
    *(uint64_t*)0x7fff001fefe0 = v23288;

    // 0x18000b700: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v23278;

    // 0x18000b702: push rsi
    *(uint8_t*)0x7fff001fefd7 = t722;
    *(uint8_t*)0x7fff001fefd6 = t723;
    *(uint8_t*)0x7fff001fefd5 = t724;
    *(uint8_t*)0x7fff001fefd4 = t725;
    *(uint8_t*)0x7fff001fefd3 = t726;
    *(uint8_t*)0x7fff001fefd2 = t727;
    *(uint8_t*)0x7fff001fefd1 = t728;
    *(uint64_t*)0x7fff001fefd0 = v23284;

    // 0x18000b703: push rdi
    *(uint8_t*)0x7fff001fefcf = t729;
    *(uint8_t*)0x7fff001fefce = t730;
    *(uint8_t*)0x7fff001fefcd = t731;
    *(uint8_t*)0x7fff001fefcc = t732;
    *(uint8_t*)0x7fff001fefcb = t733;
    *(uint8_t*)0x7fff001fefca = t734;
    *(uint8_t*)0x7fff001fefc9 = t735;
    *(uint64_t*)0x7fff001fefc8 = v23241;

    // 0x18000b704: push rbx
    *(uint8_t*)0x7fff001fefc7 = t736;
    *(uint8_t*)0x7fff001fefc6 = t737;
    *(uint8_t*)0x7fff001fefc5 = t738;
    *(uint8_t*)0x7fff001fefc4 = t739;
    *(uint8_t*)0x7fff001fefc3 = t740;
    *(uint8_t*)0x7fff001fefc2 = t741;
    *(uint8_t*)0x7fff001fefc1 = t742;
    *(uint64_t*)0x7fff001fefc0 = v23276;

    // 0x18000b70c: movdqa xmmword ptr [rsp + 0x130], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18000b716: movdqa xmmword ptr [rsp + 0x120], xmm9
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

    // 0x18000b720: movdqa xmmword ptr [rsp + 0x110], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x18000b72a: movdqa xmmword ptr [rsp + 0x100], xmm7
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x18000b733: movdqa xmmword ptr [rsp + 0xf0], xmm6
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x18000b7a3: call 0x1802925d0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0x80;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0xb7;
    *(uint64_t*)0x7fff001fee78 = 0x18000b7a8;
```
